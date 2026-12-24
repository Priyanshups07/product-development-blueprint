<div align="center">

# Product Development Blueprint

**From an idea to a structured software project — with your AI coding editor.**

![Release](https://img.shields.io/badge/release-v0.1.0--alpha-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Format](https://img.shields.io/badge/format-Markdown-lightgrey)

[Quick start](#quick-start) · [Portfolio example](#example-build-a-portfolio-website) · [Compatibility](#ai-editor-compatibility) · [Contribute](CONTRIBUTING.md)

</div>

## What is it?

A lightweight, open-source framework for planning, building, reviewing and releasing software with AI coding agents. It gives your agent a shared set of project instructions, requirements, reusable skills and a progress log. It is not a website generator, CLI or replacement for your editor.

```mermaid
flowchart LR
    A[Idea] --> B[Requirements]
    B --> C[Architecture]
    C --> D[Build in phases]
    D --> E[Test and review]
    E --> F[Release approval]
    E -->|Fix issues| D
```

| Instead of | Use the Blueprint to |
| --- | --- |
| Repeating project context every session | Keep decisions and progress in project files |
| Asking AI to build everything at once | Approve small, testable tasks |
| Guessing whether a feature is complete | Record acceptance checks and evidence |

These are design goals, not measured productivity gains.

## Quick start

**Requirements:** a project folder and an AI coding editor. Git is optional for manual download. The Blueprint itself requires no runtime, package installation or API key. Your application may have its own prerequisites.

### 1. Download

- [Download the alpha release](https://github.com/Priyanshups07/product-development-blueprint/releases/tag/v0.1.0-alpha) (choose the source ZIP), then extract it.
- Or clone with Git:

```bash
git clone https://github.com/Priyanshups07/product-development-blueprint.git
```

### 2. Integrate into your project

Open the downloaded `template/` folder. Copy its **contents**, including hidden directories, into your application root — not the whole Blueprint repository.

```text
my-portfolio/
├── AGENTS.md
├── .blueprint/
├── .agents/
└── your application files
```

On macOS Finder, press Command + Shift + . to reveal hidden files. On Windows Explorer, enable Hidden items.

For a new empty project, a macOS/Linux terminal alternative (run from the cloned Blueprint root):

```bash
mkdir -p ../my-portfolio
cp -R template/. ../my-portfolio/
```

**Existing project?** Review and merge conflicting files manually, especially AGENTS.md and editor-specific instructions. Do not overwrite existing rules, source code or configuration. Commit existing work first if using Git. Ask the agent to audit the current architecture before proposing changes.

### 3. Open your project in your AI editor

Open `my-portfolio/`, not the downloaded Blueprint repository. Paste this starter prompt:

> Read AGENTS.md and initialize the Blueprint for my project. Ask for missing requirements, inspect existing code if present, and prepare idea validation, PRD, architecture and a phase plan. Wait for my approval before writing application code.

If the editor does not discover skills automatically, explicitly ask it to read the relevant `.agents/skills/<name>/SKILL.md` file.

### 4. Approve, build and resume

Review the proposed requirements, architecture and tasks. Approve one task at a time. Then use:

> Read AGENTS.md and the current progress. Implement only the approved task, run applicable checks, and update PROGRESS.md with evidence and blockers.

For a new session, use the same prompt after approving the next task. Review the release checklist before approving deployment.

### 5. One-prompt integration for existing projects

For an existing codebase, use an audit-first workflow before making any code changes:

```mermaid
flowchart LR
    A["Copy repository URL & prompt"] --> B["Paste into AI code editor"]
    B --> C["Integrate Blueprint safely"]
    C --> D["Analyze existing codebase"]
    D --> E["Generate PROJECT_REVIEW.md"]
    E --> F["Generate PLAN.md"]
    F --> G["Wait for user approval"]
    G --> H["Start phase-wise improvements"]
```

Copy and paste this prompt into your AI coding editor:

> Integrate the Product Development Blueprint from `https://github.com/Priyanshups07/product-development-blueprint` into this existing project without overwriting existing files, rules, or configuration. Read `AGENTS.md` and `.agents/skills/implementation-review/SKILL.md`. Analyze the existing codebase, architecture, bugs, security risks, and missing requirements. Generate `PROJECT_REVIEW.md` with evidence-based findings and `PLAN.md` with prioritized, phase-wise actionable checkboxes. Wait for my approval before modifying any application code.

## Example: build a portfolio website

Imagine you want a personal website with Home, About, Projects and Contact sections. This is an illustrative walkthrough, not a bundled or tested website.

| Phase | Example output |
| --- | --- |
| Idea validation | Audience: recruiters and potential clients; goal: showcase work |
| PRD | Responsive layout, project cards, accessible navigation and contact link |
| Architecture | Propose HTML, CSS and minimal JavaScript; confirm with user |
| Task plan | T-01 layout; T-02 projects; T-03 contact; T-04 verification |
| Build & review | Implement approved tasks; verify mobile layout, links and keyboard navigation |
| Release | Review checks, hosting plan and rollback approach; obtain approval |

Example initial prompt:

> I want a personal portfolio website for recruiters and clients, with Home, About, Projects and Contact sections. Use the Blueprint to prepare the requirements and development plan. Keep it simple, responsive and accessible. Do not code until I approve the plan.

## What is inside?

```text
template/
├── AGENTS.md                         # Project instructions
├── .blueprint/
│   ├── 01-business/IDEA_VALIDATION.md
│   ├── 02-requirements/PRD.md
│   ├── 02-requirements/ARCHITECTURE.md
│   ├── 03-execution/PHASE_PLAN.md
│   ├── 03-execution/PROGRESS.md
│   └── 04-quality/RELEASE_CHECKLIST.md
└── .agents/skills/
    ├── specification/SKILL.md
    ├── implementation-review/SKILL.md
    └── release-readiness/SKILL.md
```

The three skills help draft requirements, review implementation and assess release readiness. They do not automatically deploy software. Read relevant files as needed rather than loading the entire repository for every task.

## AI editor compatibility

| Editor | Alpha verification |
| --- | --- |
| Antigravity | Explicit-read and initialization reported verified; clean-session discovery pending |
| Codex | Live trial pending |
| Claude Code | Live trial pending |
| Cursor | Live trial pending |

Use explicit file-reading instructions when automatic discovery is unavailable. See [compatibility guide](docs/TOOL_COMPATIBILITY.md).

## Testing and limitations

The included [Python task-list example](examples/sample-project/) has seven unit tests. To run them, use Python 3 from the repository root:

```bash
cd examples/sample-project
python3 -m unittest -v test_task_list.py
```

This checks the example, not every possible application or editor. Independent beginner trials, cross-editor trials and matched time/token benchmarks are pending. No percentage savings or production-readiness guarantees are claimed. See [benchmark results](benchmarks/RESULTS.md).

## Troubleshooting

| Problem | What to do |
| --- | --- |
| Hidden folders missing | Enable hidden files and copy them from template/ |
| Agent ignores instructions | Explicitly request AGENTS.md and the relevant skill |
| Existing instructions conflict | Review and merge; do not overwrite |
| Agent skips testing | Request actual check results and update PROGRESS.md |

## Contributing and license

Read [CONTRIBUTING.md](CONTRIBUTING.md), [Quickstart](docs/QUICKSTART.md) and [release notes](RELEASE_NOTES.md). Report reproducible issues and include your editor version and test evidence. Licensed under [MIT](LICENSE).
