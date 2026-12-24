# Product Development Blueprint — Phase 02: Scope & PRD

**Version:** 0.1 | **Date:** 24 December 2026 | **Status:** Draft for approval

## 1. Product vision
A beginner-friendly, open-source, Markdown-first framework that guides founders and developers from business idea to maintainable software using AI coding tools, without a mandatory runtime.

## 2. Target users
- Non-technical founders: clarify requirements before generating code.
- Solo developers and students: follow a repeatable workflow.
- Small engineering teams: maintain shared specifications, context and quality gates.

## 3. Core problems and requirements
| ID | Requirement | Acceptance criterion |
|---|---|---|
| FR-01 | Idea validation | Template captures audience, problem, assumptions and validation evidence. |
| FR-02 | Product specification | PRD captures scope, user stories, acceptance criteria and exclusions. |
| FR-03 | Technical planning | Architecture template covers components, data, APIs, security and deployment decisions where applicable. |
| FR-04 | Agent instructions | Concise AGENTS.md template defines conventions, boundaries and verification commands. |
| FR-05 | Reusable skills | Three single-purpose skill templates: specification, implementation review, release readiness. |
| FR-06 | Execution tracking | Phase plan and progress log record tasks, blockers, evidence and approvals. |
| FR-07 | Quality and release | Checklist covers applicable tests, secrets, access control, deployment and rollback. |
| FR-08 | Documentation | Quickstart and one worked example explain the complete workflow. |
| FR-09 | Context efficiency | Instructions reference relevant documents on demand rather than loading everything. |

## 4. User workflow
```mermaid
flowchart TD
 A[Validate idea] --> B[Write PRD]
 B --> C[Approve architecture]
 C --> D[Plan tasks]
 D --> E[Implement with AI]
 E --> F{Checks pass?}
 F -->|No| E
 F -->|Yes| G[Release and maintain]
```

## 5. MVP boundaries
**In scope:** Markdown templates, root instructions, reusable SKILL.md files, progress tracking, testing and deployment checklists, quickstart, one example.

**Out of scope:** Mandatory CLI, hosted dashboard, database for the framework itself, RAG, paid APIs, automatic deployment, advanced orchestration and mandatory composite quality scores. Application projects may still require databases and runtimes.

## 6. Non-functional requirements
- No mandatory framework dependencies; files readable with a standard editor.
- Tool-independent core; document tool-specific discovery or setup where required.
- Git-friendly, editable, human-readable documents.
- Keep root instructions concise; 200 lines is a suggested ceiling, not a universal platform limit.
- No secrets in templates; no destructive actions or production deployment without authorization.
- Adapt quality gates to project risk and technology.

## 7. Success criteria and benchmark
Compare equivalent small application tasks with and without the blueprint, using the same model, tool, environment and acceptance tests. Repeat where practical and disclose sample size and order effects.

| Metric | Measurement |
|---|---|
| Time | Minutes to accepted implementation, including review and rework |
| Token use | Total reported input/output tokens, where available |
| Quality | Acceptance tests passed, defects and duplication using a consistent detector |
| Rework | Corrections and changed lines; 14-day churn only after observation period |
| Usability | Setup time and independent beginner completion |

Proposed pilot targets (not proven): setup within 15 minutes; all mandatory acceptance tests pass; evaluate whether time, tokens and rework improve without quality regression. Record negative results and missing telemetry. FEI and fixed duplication/churn thresholds remain experimental, not release gates.

## 8. Priority and deliverables
P0: idea validation, PRD, architecture, AGENTS.md, phase/progress templates, quality checklist, quickstart and example.
P1: three reusable skills and benchmark worksheet (included in MVP, after P0).
Future: optional scripts, adapters, automated metrics and dashboards.

## 9. Dependencies and risks
Git and a Markdown editor for normal use; AI coding tool and application-specific tooling for implementation and benchmarking. Skill discovery differs by tool. Templates can become burdensome; keep fields optional where irrelevant. Avoid claiming productivity gains before testing.

## 10. Phase 02 approval gate
- [x] Vision and target users defined
- [x] Functional and non-functional requirements drafted
- [x] MVP scope and exclusions defined
- [x] Acceptance criteria and benchmark drafted
- [ ] Founder approval

Next: Phase 03 — repository structure and system architecture. No implementation or GitHub changes performed.

## Basis
Phase 01 consolidated findings and the supplied technical research on specification-first development, progressive disclosure, AGENTS.md and quality measurement. Unverified numerical claims are not adopted as product guarantees.
