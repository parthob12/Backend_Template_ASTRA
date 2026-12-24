#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE_EOF'
Usage: init-project.sh [--linked] [--dry-run] [--force] <target-dir>

Bootstrap a new or existing project directory with the AGY engineering
rules, orchestrator workflow, starter AGENTS.md, WORK.md, task template,
and engineering/frontend skills.

Options:
  --linked    Write .agents/skills.json pointing to ~/templates/agy-engineering/skills
              instead of copying the full skill references into the project.
  --dry-run   Show files that would be created without modifying the filesystem.
  --force     Overwrite existing template files at the destination.
  -h, --help  Show this help message and exit.
USAGE_EOF
}

mode="standalone"
dry_run=0
force=0
target_dir=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --linked)
      mode="linked"
      shift
      ;;
    --dry-run)
      dry_run=1
      shift
      ;;
    --force)
      force=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    -*)
      echo "Error: unknown option '$1'" >&2
      usage >&2
      exit 2
      ;;
    *)
      if [[ -n "$target_dir" ]]; then
        echo "Error: unexpected extra argument '$1'" >&2
        usage >&2
        exit 2
      fi
      target_dir="$1"
      shift
      ;;
  esac
done

if [[ -z "$target_dir" ]]; then
  echo "Error: missing required <target-dir>" >&2
  usage >&2
  exit 2
fi

if [[ -e "$target_dir" && ! -d "$target_dir" ]]; then
  echo "Error: target '$target_dir' exists and is not a directory" >&2
  exit 1
fi

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
template_root="$(cd -- "$script_dir/.." && pwd)"
starter_dir="$template_root/starter"

if [[ ! -d "$starter_dir" ]]; then
  echo "Error: starter directory not found at '$starter_dir'" >&2
  exit 1
fi

if [[ "$mode" == "standalone" ]]; then
  planned_files=(
    "AGENTS.md"
    "ORCHESTRATOR.md"
    "PRODUCTION_CODE_QUALITY.md"
    "WORK.md"
    ".agents/rules/agy-project-rules.md"
    ".agents/skills/agy-engineering/SKILL.md"
    ".agents/skills/agy-engineering/references/AGY_ENGINEERING_PLAYBOOK.md"
    ".agents/skills/agy-engineering/references/AGY_PROJECT_RULES.md"
    ".agents/skills/agy-engineering/references/AGY_TASK_TEMPLATE.md"
    ".agents/skills/agy-engineering/references/BACKEND_PATH.md"
    ".agents/skills/frontend-engineering/SKILL.md"
    "docs/templates/START_HERE.md"
    "docs/templates/TASK_TEMPLATE.md"
  )
else
  planned_files=(
    "AGENTS.md"
    "ORCHESTRATOR.md"
    "PRODUCTION_CODE_QUALITY.md"
    "WORK.md"
    ".agents/rules/agy-project-rules.md"
    ".agents/skills.json"
    "docs/templates/START_HERE.md"
    "docs/templates/TASK_TEMPLATE.md"
  )
fi

conflicts=()
if [[ -d "$target_dir" && "$force" -eq 0 ]]; then
  for rel in "${planned_files[@]}"; do
    if [[ -e "$target_dir/$rel" ]]; then
      conflicts+=("$rel")
    fi
  done
fi

if [[ ${#conflicts[@]} -gt 0 ]]; then
  echo "Error: refusing to overwrite existing files in '$target_dir' (pass --force to overwrite):" >&2
  for rel in "${conflicts[@]}"; do
    echo "  - $rel" >&2
  done
  exit 1
fi

if [[ "$dry_run" -eq 1 ]]; then
  echo "[dry-run] Mode: $mode"
  echo "[dry-run] Target: $target_dir"
  for rel in "${planned_files[@]}"; do
    echo "[dry-run] Would write $target_dir/$rel"
  done
  exit 0
fi

mkdir -p \
  "$target_dir/.agents/rules" \
  "$target_dir/docs/templates"

cp "$starter_dir/AGENTS.md" "$target_dir/AGENTS.md"
cp "$starter_dir/ORCHESTRATOR.md" "$target_dir/ORCHESTRATOR.md"
cp "$starter_dir/PRODUCTION_CODE_QUALITY.md" "$target_dir/PRODUCTION_CODE_QUALITY.md"
cp "$starter_dir/WORK.md" "$target_dir/WORK.md"
cp "$starter_dir/.agents/rules/agy-project-rules.md" "$target_dir/.agents/rules/agy-project-rules.md"
cp "$starter_dir/docs/templates/TASK_TEMPLATE.md" "$target_dir/docs/templates/TASK_TEMPLATE.md"

if [[ "$mode" == "standalone" ]]; then
  mkdir -p "$target_dir/.agents/skills/agy-engineering/references"
  mkdir -p "$target_dir/.agents/skills/frontend-engineering"
  cp "$starter_dir/.agents/skills/agy-engineering/SKILL.md" \
     "$target_dir/.agents/skills/agy-engineering/SKILL.md"
  cp "$starter_dir/.agents/skills/agy-engineering/references/AGY_ENGINEERING_PLAYBOOK.md" \
     "$target_dir/.agents/skills/agy-engineering/references/AGY_ENGINEERING_PLAYBOOK.md"
  cp "$starter_dir/.agents/skills/agy-engineering/references/AGY_PROJECT_RULES.md" \
     "$target_dir/.agents/skills/agy-engineering/references/AGY_PROJECT_RULES.md"
  cp "$starter_dir/.agents/skills/agy-engineering/references/AGY_TASK_TEMPLATE.md" \
     "$target_dir/.agents/skills/agy-engineering/references/AGY_TASK_TEMPLATE.md"
  cp "$starter_dir/.agents/skills/agy-engineering/references/BACKEND_PATH.md" \
     "$target_dir/.agents/skills/agy-engineering/references/BACKEND_PATH.md"
  cp "$starter_dir/.agents/skills/frontend-engineering/SKILL.md" \
     "$target_dir/.agents/skills/frontend-engineering/SKILL.md"
  cp "$starter_dir/docs/templates/START_HERE.md" "$target_dir/docs/templates/START_HERE.md"
else
  cat > "$target_dir/.agents/skills.json" <<'SKILLS_EOF'
{
  "entries": [
    {
      "path": "~/templates/agy-engineering/skills"
    }
  ]
}
SKILLS_EOF
  cat > "$target_dir/docs/templates/START_HERE.md" <<'START_EOF'
# New Project Kickoff & Backend Path

This project uses the **AGY Engineering Template** (linked via `.agents/skills.json`).

## Files in this setup

| File | Location | Purpose |
|---|---|---|
| [AGENTS.md](../../AGENTS.md) | Project root | Root discovery file read automatically by coding agents |
| [ORCHESTRATOR.md](../../ORCHESTRATOR.md) | Project root | Multi-agent orchestration workflow and handoff rules |
| [WORK.md](../../WORK.md) | Project root | Active task plan, wave ownership, and status checkpoints |
| [agy-project-rules.md](../../.agents/rules/agy-project-rules.md) | Project `.agents/rules/` | The 7 standing operating rules (always active) |
| [skills.json](../../.agents/skills.json) | Project `.agents/` | Links `~/templates/agy-engineering/skills` (`agy-engineering` + `frontend-engineering`) |
| [TASK_TEMPLATE.md](TASK_TEMPLATE.md) | Project `docs/templates/` | Reusable Working Record (`A`–`G`) and short user request template |
| Shared training set | `~/templates/agy-engineering/` | `BACKEND_PATH.md` and `AGY_ENGINEERING_PLAYBOOK.md` |

## First prompt when starting a new backend project

```text
Apply .agents/rules/agy-project-rules.md and the agy-engineering skill.

Start Milestone 0 using ~/templates/agy-engineering/BACKEND_PATH.md and Working Record A–C in docs/templates/TASK_TEMPLATE.md:
1. Inspect the workspace and establish the single thinnest end-to-end journey.
2. State Goal, Done when, Main risk, and Verification before editing.
3. Build one working vertical slice through the real entry point with one invalid-input check.
4. Update AGENTS.md with real entry points and verification commands, then report evidence.
```
START_EOF
fi

echo "Initialized AGY engineering template ($mode mode) in: $target_dir"
for rel in "${planned_files[@]}"; do
  echo "  - $rel"
done
