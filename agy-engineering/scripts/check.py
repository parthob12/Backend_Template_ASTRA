"""Verify links, file parity, rule size budgets, skill frontmatter, and init-project.sh."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

TEMPLATE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_ROOT = TEMPLATE_DIR.parent
STARTER_DIR = TEMPLATE_DIR / "starter"
SKILLS_DIR = TEMPLATE_DIR / "skills" / "agy-engineering"
FRONTEND_SKILLS_DIR = TEMPLATE_DIR / "skills" / "frontend-engineering"
INIT_SCRIPT = TEMPLATE_DIR / "scripts" / "init-project.sh"

RULE_BYTE_LIMIT = 24_000


def check_markdown_links(root: Path, files: list[Path], errors: list[str]) -> None:
    """Validate relative markdown links outside fenced code blocks."""
    for path in files:
        if not path.is_file():
            errors.append(f"Missing markdown file: {path.relative_to(root)}")
            continue
        text = path.read_text(encoding="utf-8")
        prose = re.sub(r"(?ms)^```.*?^```[^\n]*", "", text)
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", prose):
            url = urlsplit(target.strip("<>"))
            if url.scheme or url.netloc or not url.path:
                continue
            resolved = (path.parent / unquote(url.path)).resolve()
            if not resolved.exists():
                errors.append(
                    f"{path.relative_to(root)}: broken relative link '{target}'"
                )


def check_parity(errors: list[str]) -> None:
    """Verify canonical files match starter copies, skill references, and archive."""
    pairs = [
        (
            TEMPLATE_DIR / "AGY_PROJECT_RULES.md",
            STARTER_DIR / ".agents" / "rules" / "agy-project-rules.md",
        ),
        (
            TEMPLATE_DIR / "AGY_PROJECT_RULES.md",
            STARTER_DIR / ".agents" / "skills" / "agy-engineering" / "references" / "AGY_PROJECT_RULES.md",
        ),
        (
            TEMPLATE_DIR / "AGY_TASK_TEMPLATE.md",
            STARTER_DIR / "docs" / "templates" / "TASK_TEMPLATE.md",
        ),
        (
            TEMPLATE_DIR / "AGY_TASK_TEMPLATE.md",
            STARTER_DIR / ".agents" / "skills" / "agy-engineering" / "references" / "AGY_TASK_TEMPLATE.md",
        ),
        (
            TEMPLATE_DIR / "AGY_ENGINEERING_PLAYBOOK.md",
            STARTER_DIR / ".agents" / "skills" / "agy-engineering" / "references" / "AGY_ENGINEERING_PLAYBOOK.md",
        ),
        (
            TEMPLATE_DIR / "BACKEND_PATH.md",
            STARTER_DIR / ".agents" / "skills" / "agy-engineering" / "references" / "BACKEND_PATH.md",
        ),
        (
            SKILLS_DIR / "SKILL.md",
            STARTER_DIR / ".agents" / "skills" / "agy-engineering" / "SKILL.md",
        ),
        (
            FRONTEND_SKILLS_DIR / "SKILL.md",
            STARTER_DIR / ".agents" / "skills" / "frontend-engineering" / "SKILL.md",
        ),
        (
            TEMPLATES_ROOT / "ORCHESTRATOR.md",
            STARTER_DIR / "ORCHESTRATOR.md",
        ),
        (
            TEMPLATES_ROOT / "PRODUCTION_CODE_QUALITY.md",
            STARTER_DIR / "PRODUCTION_CODE_QUALITY.md",
        ),
    ]
    for src, dst in pairs:
        if not src.is_file() or not dst.is_file():
            errors.append(f"Parity file missing: {src} or {dst}")
            continue
        if src.read_bytes() != dst.read_bytes():
            errors.append(f"Drift detected between {src} and {dst}")

    for name in (
        "AGY_ENGINEERING_PLAYBOOK.md",
        "AGY_PROJECT_RULES.md",
        "AGY_TASK_TEMPLATE.md",
        "BACKEND_PATH.md",
    ):
        ref_path = SKILLS_DIR / "references" / name
        if not ref_path.is_file():
            errors.append(f"Missing skill reference: {ref_path}")
        elif ref_path.read_bytes() != (TEMPLATE_DIR / name).read_bytes():
            errors.append(f"Skill reference mismatch for {name}")

    zip_path = TEMPLATE_DIR / "archive" / "AGY_UNIVERSAL_TEMPLATE.zip"
    if not zip_path.is_file():
        errors.append(f"Missing archive: {zip_path}")
    else:
        with zipfile.ZipFile(zip_path) as zf:
            for name in (
                "AGY_ENGINEERING_PLAYBOOK.md",
                "AGY_PROJECT_RULES.md",
                "AGY_TASK_TEMPLATE.md",
            ):
                if zf.read(name) != (TEMPLATE_DIR / name).read_bytes():
                    errors.append(f"Archive member mismatch: {name}")


def check_budgets_and_frontmatter(errors: list[str]) -> None:
    """Verify rule byte caps and SKILL.md YAML frontmatter."""
    for rule_path in (
        STARTER_DIR / "AGENTS.md",
        STARTER_DIR / ".agents" / "rules" / "agy-project-rules.md",
    ):
        size = rule_path.stat().st_size
        if size > RULE_BYTE_LIMIT:
            errors.append(
                f"{rule_path.relative_to(TEMPLATE_DIR)}: {size} bytes exceeds {RULE_BYTE_LIMIT}"
            )
        print(f"Rule budget: {rule_path.relative_to(TEMPLATE_DIR)} = {size}/{RULE_BYTE_LIMIT} bytes")

    skill_targets = (
        (SKILLS_DIR / "SKILL.md", "agy-engineering"),
        (STARTER_DIR / ".agents" / "skills" / "agy-engineering" / "SKILL.md", "agy-engineering"),
        (FRONTEND_SKILLS_DIR / "SKILL.md", "frontend-engineering"),
        (STARTER_DIR / ".agents" / "skills" / "frontend-engineering" / "SKILL.md", "frontend-engineering"),
    )
    for skill_path, expected_name in skill_targets:
        text = skill_path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append(f"{skill_path}: missing YAML frontmatter")
            continue
        end = text.find("\n---\n", 4)
        if end == -1:
            errors.append(f"{skill_path}: unterminated YAML frontmatter")
            continue
        fm = text[4:end]
        if not re.search(rf"^name:\s*{re.escape(expected_name)}\s*$", fm, re.M):
            errors.append(f"{skill_path}: missing or unexpected 'name' field")
        if not re.search(r"^description:\s*\S+", fm, re.M):
            errors.append(f"{skill_path}: missing 'description' field")


def check_init_script(errors: list[str]) -> None:
    """Test init-project.sh standalone, dry-run, conflict refusal, force, and linked modes."""
    if not os.access(INIT_SCRIPT, os.X_OK):
        errors.append(f"{INIT_SCRIPT} is not executable")
        return

    help_res = subprocess.run(
        [str(INIT_SCRIPT), "--help"], capture_output=True, text=True, check=False
    )
    if help_res.returncode != 0:
        errors.append(f"init-project.sh --help exited {help_res.returncode}")

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)

        dry_dir = tmp_path / "dry-app"
        dry_res = subprocess.run(
            [str(INIT_SCRIPT), "--dry-run", str(dry_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        if dry_res.returncode != 0 or dry_dir.exists():
            errors.append(f"--dry-run failed or created files: {dry_res.stderr}")

        app_dir = tmp_path / "standalone-app"
        init_res = subprocess.run(
            [str(INIT_SCRIPT), str(app_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        if init_res.returncode != 0:
            errors.append(f"standalone init failed: {init_res.stderr}")
            return

        initialized_md = list(app_dir.rglob("*.md"))
        check_markdown_links(app_dir, initialized_md, errors)

        sentinel = "# Custom project notes\n"
        (app_dir / "AGENTS.md").write_text(sentinel, encoding="utf-8")
        conflict_res = subprocess.run(
            [str(INIT_SCRIPT), str(app_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        if conflict_res.returncode == 0:
            errors.append("Expected non-zero exit on existing files without --force")
        if (app_dir / "AGENTS.md").read_text(encoding="utf-8") != sentinel:
            errors.append("Conflict run modified existing AGENTS.md")

        force_res = subprocess.run(
            [str(INIT_SCRIPT), "--force", str(app_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        if force_res.returncode != 0:
            errors.append(f"--force init failed: {force_res.stderr}")

        linked_dir = tmp_path / "linked-app"
        linked_res = subprocess.run(
            [str(INIT_SCRIPT), "--linked", str(linked_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        if linked_res.returncode != 0:
            errors.append(f"--linked init failed: {linked_res.stderr}")
            return

        skills_json = linked_dir / ".agents" / "skills.json"
        if not skills_json.is_file():
            errors.append("--linked mode did not create .agents/skills.json")
        else:
            parsed = json.loads(skills_json.read_text(encoding="utf-8"))
            if parsed != {"entries": [{"path": "~/templates/agy-engineering/skills"}]}:
                errors.append(f"Unexpected skills.json content: {parsed}")
        if (linked_dir / ".agents" / "skills").exists():
            errors.append("--linked mode unexpectedly copied .agents/skills")
        check_markdown_links(linked_dir, list(linked_dir.rglob("*.md")), errors)


def main() -> int:
    errors: list[str] = []
    md_files = [
        TEMPLATES_ROOT / "README.md",
        TEMPLATE_DIR / "README.md",
        TEMPLATE_DIR / "BACKEND_PATH.md",
        TEMPLATE_DIR / "AGY_PROJECT_RULES.md",
        TEMPLATE_DIR / "AGY_TASK_TEMPLATE.md",
        TEMPLATE_DIR / "AGY_ENGINEERING_PLAYBOOK.md",
        SKILLS_DIR / "SKILL.md",
        FRONTEND_SKILLS_DIR / "SKILL.md",
        TEMPLATES_ROOT / "ORCHESTRATOR.md",
        TEMPLATES_ROOT / "PRODUCTION_CODE_QUALITY.md",
        *sorted(STARTER_DIR.rglob("*.md")),
    ]
    check_markdown_links(TEMPLATES_ROOT, md_files, errors)
    check_parity(errors)
    check_budgets_and_frontmatter(errors)
    check_init_script(errors)

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("All template links, parity, budgets, frontmatter, and init-project.sh checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
