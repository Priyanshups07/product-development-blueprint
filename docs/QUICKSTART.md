# Quickstart Guide

A beginner-friendly, step-by-step walkthrough using a **generic portfolio website** (`my-portfolio/`) as an example. No CLI, runtime, or API key is required by the Blueprint itself.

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

---

## Stage 1: Download or one-prompt integration

**What to do:**
- **Option A (one-prompt integration):** Open `my-portfolio/` in your AI coding editor and paste the prompt below.
- **Option B (manual download):** [Download the alpha release](https://github.com/Priyanshups07/product-development-blueprint/releases/tag/v0.1.0-alpha) (or clone `https://github.com/Priyanshups07/product-development-blueprint.git`) and copy the **contents** of `template/` (including hidden folders `.blueprint/` and `.agents/`) into `my-portfolio/`. Never overwrite existing files blindly.

**Ready-to-copy prompt (Option A):**
> Integrate the Product Development Blueprint from `https://github.com/Priyanshups07/product-development-blueprint` into this project without overwriting existing files, rules, or configuration. Read `AGENTS.md` and `.agents/skills/implementation-review/SKILL.md`, then confirm the files are in place.

**Expected output:**
`AGENTS.md`, `.blueprint/`, and `.agents/` are added to `my-portfolio/` without altering existing code or config.

**Next step:**
Move to [Stage 2: Existing project analysis](#stage-2-existing-project-analysis).

---

## Stage 2: Existing project analysis

**What to do:**
Have the agent audit your existing codebase (or your initial idea if starting from scratch) before writing any application code.

**Ready-to-copy prompt:**
> Read `AGENTS.md` and `.agents/skills/implementation-review/SKILL.md`. Analyze the existing `my-portfolio/` codebase, architecture, bugs, security risks, and missing requirements. Generate `PROJECT_REVIEW.md` with evidence-based findings and `PLAN.md` with prioritized, phase-wise actionable checkboxes. Wait for my approval before modifying any application code.

**Expected output:**
`PROJECT_REVIEW.md` and `PLAN.md` are created in your project root. No application code is modified.

**Next step:**
Move to [Stage 3: Reviewing PROJECT_REVIEW.md](#stage-3-reviewing-project_reviewmd).

---

## Stage 3: Reviewing `PROJECT_REVIEW.md`

**What to do:**
Open `PROJECT_REVIEW.md` and verify the findings (e.g., missing mobile navigation, contact form validation, or accessibility gaps). Ask the agent to adjust anything that is inaccurate or out of priority.

**Ready-to-copy prompt:**
> I reviewed `PROJECT_REVIEW.md`. Please update the findings to [add/remove/clarify item, e.g., "prioritize mobile responsiveness and keyboard navigation"]. Do not edit application code yet.

**Expected output:**
`PROJECT_REVIEW.md` is updated to match your priorities.

**Next step:**
Move to [Stage 4: Reviewing and approving PLAN.md](#stage-4-reviewing-and-approving-planmd).

---

## Stage 4: Reviewing and approving `PLAN.md`

**What to do:**
Open `PLAN.md` and review the phase-wise tasks (e.g., Phase 1: Layout & Navigation, Phase 2: Projects Grid, Phase 3: Contact Form, Phase 4: Verification). Approve only the first phase.

**Ready-to-copy prompt:**
> `PLAN.md` looks good. I approve Phase 1 only. Do not start Phase 2 until I review Phase 1.

**Expected output:**
The agent confirms Phase 1 is approved and waits for your implementation prompt.

**Next step:**
Move to [Stage 5: Phase-wise implementation](#stage-5-phase-wise-implementation).

---

## Stage 5: Phase-wise implementation

**What to do:**
Instruct the agent to build only the approved phase.

**Ready-to-copy prompt:**
> Read `AGENTS.md` and `.blueprint/03-execution/PROGRESS.md`. Implement only the approved Phase 1 tasks in `PLAN.md`, then stop and summarize what changed.

**Expected output:**
Only Phase 1 files (such as the responsive header, Home, and About sections) are created or updated.

**Next step:**
Move to [Stage 6: Testing, bug fixing, and progress tracking](#stage-6-testing-bug-fixing-and-progress-tracking).

---

## Stage 6: Testing, bug fixing, and progress tracking

**What to do:**
Ask the agent to run checks, fix any bugs, and record evidence in `.blueprint/03-execution/PROGRESS.md` and `PLAN.md`.

**Ready-to-copy prompt:**
> Run all applicable checks for Phase 1, fix any bugs found, and update `.blueprint/03-execution/PROGRESS.md` and `PLAN.md` checkboxes with test evidence and any blockers. Wait for my approval before starting Phase 2.

**Expected output:**
Checks are run, bugs are fixed, `PLAN.md` checkboxes are checked off, and `PROGRESS.md` records the evidence.

**Next step:**
Repeat Stages 5–6 for each remaining phase, then move to [Stage 7: Final review and deployment approval](#stage-7-final-review-and-deployment-approval).

---

## Stage 7: Final review and deployment approval

**What to do:**
Run a final release-readiness review against `.blueprint/04-quality/RELEASE_CHECKLIST.md` before deploying.

**Ready-to-copy prompt:**
> Read `.agents/skills/release-readiness/SKILL.md` and `.blueprint/04-quality/RELEASE_CHECKLIST.md`. Perform a final review of `my-portfolio/`, verify all checks pass, and summarize deployment readiness and rollback steps. Wait for my final deployment approval.

**Expected output:**
A release-readiness summary with verified checks, known limitations, and a deployment/rollback plan. You give the final go-ahead to deploy.

**Next step:**
Deploy your project using your preferred hosting workflow. See [TOOL_COMPATIBILITY.md](TOOL_COMPATIBILITY.md) for editor-specific notes or return to [README.md](../README.md).
