# AGY Engineering Template & Training Set

Structured engineering playbook, operating rules, backend reliability path, reusable task working record, and project starter scaffold.

## Why these files live here instead of loose in `~`

Leaving `AGY_*.md` and `.zip` files directly in `~` does **not** make new projects load them automatically:

1. **Discovery boundaries:** Antigravity CLI (`agy`) and Codex automatically look for `AGENTS.md` / `GEMINI.md` and `.agents/rules/*.md` / `.agents/skills/*/SKILL.md` walking up from the project working directory to the repository `.git` root. Files outside a project's `.git` root (or outside an isolated project workspace) are not loaded by default.
2. **File-size budget:** Antigravity caps each always-on rule file at `24,000` bytes (`24 KB`). [AGY_ENGINEERING_PLAYBOOK.md](AGY_ENGINEERING_PLAYBOOK.md) is `85,035` bytes, so it belongs in on-demand skill references rather than an inline rule file, while [AGY_PROJECT_RULES.md](AGY_PROJECT_RULES.md) (`3,972` bytes) fits comfortably as an always-on rule.
3. **Progressive disclosure:** Putting the playbook in `skills/agy-engineering/references/` keeps startup context small while giving the agent immediate access to the full methodology, backend reliability checklist, and worked examples when needed.

---

## Directory structure

```text
templates/agy-engineering/
├── README.md                              # This guide
├── BACKEND_PATH.md                        # Ordered backend engineering & training path
├── AGY_PROJECT_RULES.md                   # Canonical 7 operating rules (3.9 KB)
├── AGY_TASK_TEMPLATE.md                   # Canonical short user brief + working record A-G
├── AGY_ENGINEERING_PLAYBOOK.md            # Canonical full playbook (85 KB)
├── archive/
│   └── AGY_UNIVERSAL_TEMPLATE.zip         # Original archive preserved intact
├── skills/
│   └── agy-engineering/
│       ├── SKILL.md                       # Progressive-disclosure skill descriptor
│       └── references/                    # Symlinks to the canonical docs above
├── starter/                               # Self-contained root template for new projects
│   ├── AGENTS.md                          # Concise auto-discovered root instructions
│   ├── .agents/
│   │   ├── rules/agy-project-rules.md     # Auto-loaded rules
│   │   └── skills/agy-engineering/        # Self-contained skill + references
│   └── docs/templates/
│       ├── START_HERE.md                  # Milestone 0 kickoff prompt & checklist
│       └── TASK_TEMPLATE.md               # Working record A-G copy
└── scripts/
    ├── init-project.sh                    # Safe project initializer (--dry-run, --linked, --force)
    └── check.py                           # Validates links, parity, budgets, and init-project.sh
```

---

## How to start a new project ("follow the path")

### Option 1 — Self-contained project setup (Recommended)

Copies `AGENTS.md`, `.agents/rules/`, `.agents/skills/agy-engineering/`, and `docs/templates/` directly into your new project root so it works inside any `.git` repo, workspace sandbox, Antigravity session, or Codex session:

```bash
~/templates/agy-engineering/scripts/init-project.sh /path/to/new-project
```

Preview without writing anything:

```bash
~/templates/agy-engineering/scripts/init-project.sh --dry-run /path/to/new-project
```

Or copy manually without the script:

```bash
mkdir -p /path/to/new-project
cp -r ~/templates/agy-engineering/starter/. /path/to/new-project/
```

### Option 2 — Lightweight linked setup (`--linked`)

Copies `AGENTS.md`, `.agents/rules/agy-project-rules.md`, and `docs/templates/`, and creates `.agents/skills.json` pointing to `~/templates/agy-engineering/skills` (avoids storing the `85 KB` playbook inside every repo when the agent can read `~/templates`):

```bash
~/templates/agy-engineering/scripts/init-project.sh --linked /path/to/new-project
```

### Option 3 — Optional global skill registration (manual)

If you later want Antigravity to discover the `agy-engineering` skill globally without per-project `.agents/skills/`, add `~/templates/agy-engineering/skills` to `~/.gemini/config/skills.json`:

```json
{
  "entries": [
    { "path": "~/templates/agy-engineering/skills" }
  ]
}
```

Per-project `AGENTS.md` + `.agents/rules/agy-project-rules.md` from Option 1 or 2 is still recommended so project sandboxes and Codex sessions pick up the rules automatically at the repository root.

---

## Verification and Git remote usage

Run the template verification suite after any edit:

```bash
python3 /home/parth/templates/agy-engineering/scripts/check.py
```

To push the `templates/` repository to a Git remote:

```bash
cd /home/parth/templates
git remote add origin <your-repo-url>
git push -u origin main
```
