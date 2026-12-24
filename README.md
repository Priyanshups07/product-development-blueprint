<div align="center">

# Product Development Blueprint

**From an idea to a structured software project — with your AI coding editor.**

![Release](https://img.shields.io/badge/release-v0.1.0--alpha-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Format](https://img.shields.io/badge/format-Markdown-lightgrey)

[Step-by-step guide](#step-by-step-user-guide) · [What is inside](#what-is-inside) · [Compatibility](#ai-editor-compatibility) · [Quickstart](docs/QUICKSTART.md) · [Contribute](CONTRIBUTING.md)

</div>

## What is it?

A lightweight, open-source framework for planning, building, reviewing, and releasing software with AI coding agents. It gives your agent shared project instructions, requirements, reusable skills, and a progress log. It is not a website generator, CLI, or replacement for your editor.

```mermaid
flowchart LR
    A[1. Integrate] --> B[2. Analyze]
    B --> C[3. PROJECT_REVIEW.md]
    C --> D[4. PLAN.md]
    D --> E[5. Build in phases]
    E --> F[6. Test & track]
    F -->|Fix issues| E
    F --> G[7. Final review & deploy]
```

| Instead of | Use the Blueprint to |
| --- | --- |
| Repeating project context every session | Keep decisions and progress in project files |
| Asking AI to build everything at once | Approve small, testable phases and tasks |
| Guessing whether a feature is complete | Record acceptance checks and evidence |

---

## Step-by-step user guide

This walkthrough uses a **generic portfolio website** (`my-portfolio/`, with Home, About, Projects, and Contact sections) as an example.

**Prerequisites:** A project folder and an AI coding editor. No runtime, package installation, or API key is required by the Blueprint itself.

### Stage 1: Download or one-prompt integration

**What to do:**
Choose one option:
- **Option A — One-prompt integration (recommended for existing projects):** Open your project folder in your AI coding editor and paste the prompt below.
- **Option B — Manual download:** [Download the alpha release](https://github.com/Priyanshups07/product-development-blueprint/releases/tag/v0.1.0-alpha) (or `git clone https://github.com/Priyanshups07/product-development-blueprint.git`), then copy the **contents** of `template/` (including hidden folders `.blueprint/` and `.agents/`) into your project root. Never overwrite existing rules or source code blindly.

**Ready-to-copy prompt (Option A):**
> Integrate the Product Development Blueprint from `https://github.com/Priyanshups07/product-development-blueprint` into this project without overwriting existing files, rules, or configuration. Read `AGENTS.md` and `.agents/skills/implementation-review/SKILL.md`, then confirm the files are in place.

**Expected output:**
`AGENTS.md`, `.blueprint/`, and `.agents/` are added to `my-portfolio/` alongside your existing files, with no existing code or config overwritten.

**Next step:**
Proceed to [Stage 2: Existing project analysis](#stage-2-existing-project-analysis).

---

### Stage 2: Existing project analysis

**What to do:**
Ask your AI agent to inspect your codebase (or your initial project idea if starting fresh) before writing any application code.

**Ready-to-copy prompt:**
> Read `AGENTS.md` and `.agents/skills/implementation-review/SKILL.md`. Analyze the existing `my-portfolio/` codebase, architecture, bugs, security risks, and missing requirements. Generate `PROJECT_REVIEW.md` with evidence-based findings and `PLAN.md` with prioritized, phase-wise actionable checkboxes. Wait for my approval before modifying any application code.

*(Starting from scratch? Replace the analysis sentence with: "I want a personal portfolio website with Home, About, Projects, and Contact sections. Prepare `PROJECT_REVIEW.md` or initial requirements and `PLAN.md` with phase-wise checkboxes. Wait for my approval before coding.")*

**Expected output:**
The agent inspects your files and creates `PROJECT_REVIEW.md` and `PLAN.md` without editing your application code.

**Next step:**
Proceed to [Stage 3: Reviewing PROJECT_REVIEW.md](#stage-3-reviewing-project_reviewmd).

---

### Stage 3: Reviewing `PROJECT_REVIEW.md`

**What to do:**
Open `PROJECT_REVIEW.md` and check that the findings match your actual project (for example: missing mobile navigation, broken contact form validation, or accessibility gaps). Ask the agent to clarify or correct anything that looks wrong.

**Ready-to-copy prompt:**
> I reviewed `PROJECT_REVIEW.md`. Please update the findings to [add/remove/clarify item, e.g., "prioritize mobile responsiveness and keyboard navigation"]. Do not edit application code yet.

**Expected output:**
`PROJECT_REVIEW.md` reflects your priorities and accurately captures the current state of `my-portfolio/`.

**Next step:**
Proceed to [Stage 4: Reviewing and approving PLAN.md](#stage-4-reviewing-and-approving-planmd).

---

### Stage 4: Reviewing and approving `PLAN.md`

**What to do:**
Open `PLAN.md` and review the proposed phases (e.g., Phase 1: Layout & Navigation, Phase 2: Projects Grid, Phase 3: Contact Form, Phase 4: Accessibility & Verification). Approve only the first phase or task you want built.

**Ready-to-copy prompt:**
> `PLAN.md` looks good. I approve Phase 1 only. Do not start Phase 2 until I review Phase 1.

**Expected output:**
The agent acknowledges the approved scope and locks in Phase 1 as the active work.

**Next step:**
Proceed to [Stage 5: Phase-wise implementation](#stage-5-phase-wise-implementation).

---

### Stage 5: Phase-wise implementation

**What to do:**
Have the agent implement only the approved phase, keeping changes small and focused.

**Ready-to-copy prompt:**
> Read `AGENTS.md` and `.blueprint/03-execution/PROGRESS.md`. Implement only the approved Phase 1 tasks in `PLAN.md`, then stop and summarize what changed.

**Expected output:**
Only Phase 1 files (such as the responsive header, Home, and About sections) are created or updated.

**Next step:**
Proceed to [Stage 6: Testing, bug fixing, and progress tracking](#stage-6-testing-bug-fixing-and-progress-tracking).

---

### Stage 6: Testing, bug fixing, and progress tracking

**What to do:**
Ask the agent to run checks (tests, linter, build, or manual verification steps), fix any issues found, and record evidence in `.blueprint/03-execution/PROGRESS.md` and `PLAN.md`.

**Ready-to-copy prompt:**
> Run all applicable checks for Phase 1, fix any bugs found, and update `.blueprint/03-execution/PROGRESS.md` and `PLAN.md` checkboxes with test evidence and any blockers. Wait for my approval before starting Phase 2.

**Expected output:**
Check results are reported, bugs are resolved, `PLAN.md` checkboxes are updated, and `PROGRESS.md` logs what passed.

**Next step:**
Repeat Stages 5–6 for each remaining phase, then proceed to [Stage 7: Final review and deployment approval](#stage-7-final-review-and-deployment-approval).

---

### Stage 7: Final review and deployment approval

**What to do:**
Once all phases are complete, ask the agent to run a final release-readiness check against `.blueprint/04-quality/RELEASE_CHECKLIST.md` before you deploy.

**Ready-to-copy prompt:**
> Read `.agents/skills/release-readiness/SKILL.md` and `.blueprint/04-quality/RELEASE_CHECKLIST.md`. Perform a final review of `my-portfolio/`, verify all checks pass, and summarize deployment readiness and rollback steps. Wait for my final deployment approval.

**Expected output:**
A clear release-readiness summary with verified checks, known limitations, and a deployment/rollback plan. You give the final go-ahead to deploy.

**Next step:**
Deploy your project using your preferred hosting workflow.

---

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

The three skills help draft requirements, review implementation, and assess release readiness. They do not automatically deploy software. Read relevant files as needed rather than loading the entire repository for every task.

## AI editor compatibility

| Editor | Alpha verification |
| --- | --- |
| Antigravity | Live Integration Tested (audit-first trial); automatic skill discovery pending |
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

This checks the example, not every possible application or editor. Comparative benchmarking, automatic skill discovery, and cross-editor trials (Codex, Cursor, Claude Code) are pending. No percentage savings or production-readiness guarantees are claimed. See [benchmark results](benchmarks/RESULTS.md).

## Troubleshooting

| Problem | What to do |
| --- | --- |
| Hidden folders missing | Enable hidden files and copy `.blueprint/` and `.agents/` from `template/` |
| Agent ignores instructions | Explicitly request `AGENTS.md` and the relevant `.agents/skills/<name>/SKILL.md` |
| Existing instructions conflict | Review and merge manually; do not overwrite |
| Agent skips testing | Request actual check results and update `.blueprint/03-execution/PROGRESS.md` |

## Contributing and license

Read [CONTRIBUTING.md](CONTRIBUTING.md), [Quickstart](docs/QUICKSTART.md), and [release notes](RELEASE_NOTES.md). Report reproducible issues and include your editor version and test evidence. Licensed under [MIT](LICENSE).
