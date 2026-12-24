# Product Development Blueprint — Phase 01
**Research finalization | 24 December 2026 | v1.0 candidate | Awaiting approval**

## Decision
Proceed to scope and PRD only after approval. Build a founder-first, Markdown-native kit with no mandatory runtime. This is a research synthesis, not evidence that the kit works. Companion documents: `research.md`, `report.md` (original baseline, retained unchanged).

## Method
Reviewed both original reports and the supplied technical research (`Pasted text(1).txt`). Rechecked selected primary sources below. This is a targeted narrative review, not a systematic review. Prior repository snapshots and other historical findings in the companion reports were not independently refreshed in this pass.

## Evidence register
| Finding | Classification | Implication |
|---|---|---|
| 66% near-correct AI frustration; 45% more time-consuming debugging (SO 2025; 31,476 question respondents) | Survey | Explicit acceptance tests and review |
| GitClear 2026: 623 million analyzed changes; duplication +81%, copy/paste +41%, error masking +47%, two-week churn +15%, cross-file calls −35%, refactoring moves −70% | Observational repository metrics | Reuse existing modules, review diffs, track rework; association is not proof of AI causality |
| Legacy maintenance activity −74% versus 2022 (GitClear) | Observational proxy | Track maintenance; not a 74% decline in overall maintainability |
| METR 2025: 16 experienced developers, 246 tasks, 19% longer with AI | Randomized trial in specific setting | Measure total completion time; do not generalize to current models |
| DORA 2024: 25% higher AI adoption associated with estimated 7.2% lower delivery stability and 7.5% higher documentation quality | Association | Keep release gates; not a causal estimate |
| Agent Skills: metadata, instructions, resources loaded progressively; under 500 lines recommended for SKILL.md | Standard guidance | Small, on-demand skill packages |

## Corrections and exclusions
| Supplied claim | Disposition |
|---|---|
| 34.1% commit growth, 5–15% retained output, 8–10× duplicate blocks | Exclude from headline evidence until exact baseline and source definitions are reconciled |
| 92% adoption, 51% daily usage, SWE-bench 4.4% to 69.1% | Exclude pending exact samples and comparable benchmark versions |
| 4,241 CWE instances in 7,703 files and language-specific rates | Not independently rechecked in this pass; do not equate weakness instances with vulnerable files or infer language causality |
| 10–20% capital budget and 20–40% software estate debt | Exclude pending source and population confirmation |
| 65–80% token overhead reduction and up to 80% API savings | Untested hypotheses; no savings promise |
| AGENTS.md under 200 lines / ~1,000 tokens | Optional editorial target, not universal constraint or reliable token conversion |
| Claude version-specific precedence and Antigravity runtime limits | Recheck in Phase 3 against current official docs; no universal compatibility promise |
| FEI, CDR <3%, CTER >4, CCR <5%, FSC >80% | Experimental proposals, not industry readiness gates. FEI divides by churn and is undefined at zero churn; CTER may reward wasteful task tokens. Defer composite metrics. |
| Spec-first workflow prevents all unapproved changes | Hypothesis; requires review and verification |

## Four core problems and scope
1. Planning: unclear business intent and acceptance criteria. Use idea validation, PRD and scope decisions.
2. Context: repeated instructions and unnecessary context. Use concise AGENTS.md, progress records and on-demand skills.
3. Quality: duplication, rework, security and architectural drift. Use architecture notes, existing-module checks, test evidence and human review.
4. Delivery: incomplete release and maintenance preparation. Use deployment, rollback, migration and maintenance checklists.

Target users: solo founders, small businesses and developers using AI coding tools. Existing alternatives: [Spec Kit](https://github.com/github/spec-kit) for specification workflows; [Superpowers](https://github.com/obra/superpowers) for engineering skills; [BMAD](https://github.com/bmad-code-org/BMAD-METHOD) for broader lifecycle workflows; [Agent Skills](https://agentskills.io/specification) and [AGENTS.md](https://agents.md/) as reusable standards. Differentiation is a hypothesis: lower onboarding burden and explicit business-to-release traceability. No claim of unique functionality or market demand.

## MVP boundary
Essential: one quickstart, idea validation and PRD templates, architecture notes, root agent instructions, phase/progress checklist, testing/security/release checklist, three focused reusable skills and one worked example. Skills proposed: plan, implement, verify. Optional scripts only if justified. Defer RAG, dashboards, custom CLI, token proxy, composite scoring and automated deployment. No implementation in Phase 01.

## Validation protocol (Phase 05)
Use matched small app tasks with identical acceptance tests and initial repositories. Compare normal AI-assisted workflow against blueprint-assisted workflow using same tool/model/version and settings; alternate order or use independent participants to reduce learning effects. Include setup, prompting, review, fixes and verification in elapsed time. Record actual input/output tokens where exposed, actual billed cost where available, test pass rate, first-pass acceptance, rework time, security findings and onboarding time. Track 14-day churn only after the observation window; report missing metrics as unavailable. Do not compare subscription fees with marginal API charges as if equivalent. Report per-run results, medians and limitations; small pilot is exploratory. Proposed decision rule: retain the kit if quality is not worse and median end-to-end time improves, or if quality improves at an acceptable time cost agreed before the trial. No tested results yet.

## Roadmap and gate
| Phase | Deliverable | Status |
|---|---|---|
| 1 Research | Evidence register, corrections, problem statements | Prepared; approval pending |
| 2 Scope | Objectives, PRD, acceptance criteria | Not started |
| 3 Architecture | Repository layout, workflow, tool compatibility | Not started |
| 4 MVP | Markdown templates, skills, checklists | Not started |
| 5 Validation | Example, benchmark, refinements | Not started |
| 6 Documentation | README, beginner guide, license decision | Not started |
| 7 Publication | GitHub release and feedback | Not started |

## Primary references rechecked 24 Dec 2026
- [Stack Overflow Developer Survey — AI (2025)](https://survey.stackoverflow.co/2025/ai)
- [GitClear — The Maintainability Gap (2026)](https://www.gitclear.com/the_ai_code_quality_maintainability_gap)
- [METR / Becker et al. (July 2025)](https://arxiv.org/abs/2507.09089)
- [Google Cloud — DORA report (2024)](https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report)
- [Agent Skills specification (living standard)](https://agentskills.io/specification) — progressive disclosure guidance retrieved via indexed mirror; confirm current official text during architecture.

## Approval checklist
- [x] Read both research inputs and companion report.
- [x] Recheck selected central evidence.
- [x] Separate unsupported claims and hypotheses.
- [x] Propose four problems, MVP boundary and validation method.
- [ ] Owner approves research and scope direction.
- [ ] Begin Phase 02 only after approval.

Limitations: no new user interviews, compatibility tests, benchmark, or repository modifications. Unrechecked claims are excluded from the final evidence register, not declared false. Scope and metrics are recommendations pending approval.
