# Release Notes — v0.1.0-alpha

Initial alpha release of **Product Development Blueprint**, a Markdown-first workflow for AI-assisted product development.

## What's Included
- **Template (`template/`)**: Canonical `AGENTS.md`, three `.agents/skills/<name>/SKILL.md` skills (`specification`, `implementation-review`, `release-readiness`), and `.blueprint/` lifecycle templates.
- **Documentation**: `README.md`, `docs/QUICKSTART.md`, `docs/TOOL_COMPATIBILITY.md`, `CONTRIBUTING.md`, and `CHANGELOG.md`.
- **License**: MIT License (`LICENSE`).
- **Worked Example (`examples/sample-project/`)**: Immutable Python `TaskList` core with 7/7 passing unit tests (`python3 -m unittest -v test_task_list.py`).

## Verification & Disclosed Limitations
- **Verified**: `template/` initialization (`cp -R template/.`), skill frontmatter (`name` and `description`), Antigravity explicit-read fallback, and 7/7 sample-project unit tests.
- **Unverified / Pending**:
  - Live-tool compatibility trials for **Codex**, **Claude Code**, and **Cursor**, as well as clean-session automatic skill discovery.
  - Independent beginner setup trial.
  - Matched comparative benchmarks and token telemetry (no productivity or token savings are claimed).
