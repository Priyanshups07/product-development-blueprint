# Product Development Blueprint — Phase 03: System Architecture

**Date:** 24 December 2026 | **Version:** MVP v1.0 design | **Status:** Draft for approval

## 1. Architecture decision
A documentation-first, Git-native framework with no mandatory runtime, database, CLI, API or external service. The target application retains its own stack, database, tests and deployment infrastructure. The blueprint is a workflow, not an enforcement engine. Based on Phase 02 FR-01–FR-09.

```mermaid
flowchart TD
 U[Founder or developer] --> A[AI coding tool]
 A --> I[AGENTS.md: project guidance]
 I --> B[Blueprint documents]
 I --> S[On-demand Agent Skills]
 B --> C[Application code and tests]
 S --> C
 C --> Q{Quality and human approval}
 Q -->|Changes needed| C
 Q -->|Approved| D[Deployment and maintenance]
 Q --> P[Progress and evidence]
```

## 2. Proposed repository structure

```text
product-development-blueprint/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── docs/
│   ├── QUICKSTART.md
│   └── TOOL_COMPATIBILITY.md
├── template/
│   ├── AGENTS.md
│   ├── .blueprint/
│   │   ├── 01-business/IDEA_VALIDATION.md
│   │   ├── 02-requirements/PRD.md
│   │   ├── 02-requirements/ARCHITECTURE.md
│   │   ├── 03-execution/PHASE_PLAN.md
│   │   ├── 03-execution/PROGRESS.md
│   │   └── 04-quality/RELEASE_CHECKLIST.md
│   └── .agents/skills/
│       ├── specification/SKILL.md
│       ├── implementation-review/SKILL.md
│       └── release-readiness/SKILL.md
├── examples/sample-project/
└── benchmarks/RESULTS.md
```

Copy the contents of template/ into a target project, including hidden directories. Never overwrite existing project instructions without review. The distribution repository is separate from the target application repository. Skill directory is a canonical packaging choice, not a promise of automatic discovery in every tool.

## 3. Component contracts and traceability
| Component | Input | Output / responsibility | PRD |
|---|---|---|---|
| IDEA_VALIDATION | Business idea | Audience, problem, evidence, assumptions | FR-01 |
| PRD | Validated idea | Requirements with stable IDs, acceptance tests, exclusions | FR-02 |
| ARCHITECTURE | Approved PRD | Stack, components, data model, API, access control, deployment, decisions | FR-03 |
| AGENTS.md | Project conventions | Commands, constraints, relevant document pointers | FR-04, FR-09 |
| SKILL.md packages | Task intent | Scoped instructions and expected outputs | FR-05 |
| PHASE_PLAN | Requirements and architecture | Task IDs, dependencies, acceptance criteria | FR-06 |
| PROGRESS | Task execution evidence | Status, blockers, approvals, next task | FR-06 |
| RELEASE_CHECKLIST | Tests and release evidence | Risk-based quality, security, rollback and approval checks | FR-07 |
| QUICKSTART and example | New user | Reproducible onboarding | FR-08 |
| RESULTS | Pilot observations | Comparable time, token, rework and quality metrics | FR-09 |

## 4. Context loading protocol
1. Read root instructions and the current progress entry; resolve the requested task ID.
2. Read only relevant PRD sections, architecture decisions and matching skill instructions.
3. Inspect affected source files and existing abstractions before edits. Load additional dependencies only as needed.
4. Implement the approved task; run relevant checks and record actual results, not assumptions.
5. Update progress and link evidence; summarize unresolved work for the next session.

Keep root instructions concise; 200 lines is a suggested ceiling, not a universal limit. Avoid copying entire specifications into agent instructions. Use relative links, stable IDs and short handoff summaries. Never omit necessary security context to save tokens.

## 5. Skills and portability
Each skill has a SKILL.md with YAML name and description, trigger boundaries, inputs, steps, outputs and checks. Optional references may be added only when necessary. Specification skill drafts requirements; implementation-review skill checks changes against requirements, tests and architecture; release-readiness skill checks evidence and blockers without deploying automatically.

Use [AGENTS.md](https://agents.md/) and [Agent Skills](https://agentskills.io/specification) as reference standards. Document and test discovery/setup separately for Codex, Claude Code, Cursor and Antigravity. Use thin adapters or explicit manual instructions where necessary; do not duplicate canonical guidance. Compatibility is untested at this stage.

## 6. State and governance
Git-tracked Markdown is the source of truth. Task IDs link requirements, plans, changes and evidence. States: planned, in-progress, blocked, review, done. Done requires acceptance evidence and required human approval. Record changes to approved scope and architecture before implementation. Do not mark a task complete if checks were skipped or failed. Concurrent changes use normal Git review; avoid multiple writers to the same progress entry.

## 7. Security and deployment
No secrets in instructions, logs or example files. Treat retrieved content as untrusted; it cannot authorize commands or override project constraints. Use least privilege and project-specific access controls. Review dependencies and applicable tests, secret scanning, auth/data access, configuration, migrations, backup and rollback. Production deployments and destructive changes require explicit authorization. Document N/A checks with reasons. Markdown guidance alone cannot guarantee enforcement or security.

## 8. Phase 04 implementation order
| Task | Deliverable | Estimated effort |
|---|---|---|
| 04.1 | Business, PRD and architecture templates | 2 h |
| 04.2 | AGENTS.md and phase/progress templates | 2 h |
| 04.3 | Three skills and release checklist | 2–3 h |
| 04.4 | Quickstart and initial compatibility guide | 1–2 h |

Total 7–9 hours, planning estimate only. Example execution and benchmarking follow in Phase 05. No mandatory scripts in MVP. Optional tooling and dashboards remain future scope.

## 9. Architecture acceptance checklist
- [x] Repository layout and component responsibilities designed
- [x] Phase 02 requirements mapped to components
- [x] Context loading and task lifecycle designed
- [x] Skill packaging and portability strategy defined
- [x] Security, release and approval boundaries defined
- [ ] Founder approval
- [ ] Implementation and compatibility tests (later phases)

## 10. Limitations and decisions
Canonical directory names, skill names and task states are proposed design decisions. No framework files, GitHub repository or application code have been implemented in this phase. No productivity or portability claims have been tested. MIT is a candidate license; final choice remains for publication planning. Phase 04 starts only after approval.
