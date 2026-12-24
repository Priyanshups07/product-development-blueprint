# Phase 05 — Testing & Benchmarking

Status: local verification complete; comparative benchmark and live compatibility pending.

## Actual results
- Original MVP ZIP integrity: pass.
- Three canonical skill files: basic name and description checks passed (not full specification conformance).
- Blueprint initialization: `cp -R template/.` into a clean directory verified `AGENTS.md` and `.agents/skills/*/SKILL.md` layout.
- Antigravity: explicit reading of `AGENTS.md` and `.agents/skills/*/SKILL.md` verified; automatic discovery in a clean session remains pending.
- Worked example (`examples/sample-project/`): `task_list.py` and `test_task_list.py` restored; 7/7 Python unit tests passed (`Ran 7 tests in 0.000s`, `OK`).
- No independent AI-tool sessions, beginner trials or token telemetry collected.

## Test log
```text
test_add (test_task_list.Tests.test_add) ... ok
test_blank (test_task_list.Tests.test_blank) ... ok
test_complete (test_task_list.Tests.test_complete) ... ok
test_immutable (test_task_list.Tests.test_immutable) ... ok
test_invalid (test_task_list.Tests.test_invalid) ... ok
test_negative (test_task_list.Tests.test_negative) ... ok
test_remaining (test_task_list.Tests.test_remaining) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
```

## Comparative protocol
Use the same task-list specification and hidden acceptance tests in two clean workspaces. Baseline receives the specification only; treatment receives the same specification plus blueprint templates. Use the same tool, model, settings, machine and operator; alternate order and repeat at least three matched pairs per tool if practical. Record setup, implementation, review and rework time; input/output tokens where exposed; first-pass and final test results; defects and duplication using the same detector. Keep failed runs. Do not reuse solutions between conditions. Report medians, paired differences and sample size. Observe churn after 14 days only if applicable.

Savings = (baseline − treatment) / baseline × 100%, only for positive baseline and comparable measurements. No savings currently established.

## Remaining gates
- [ ] Codex live trial (unavailable in current environment)
- [ ] Claude Code live trial (unavailable in current environment)
- [ ] Cursor live trial (unavailable in current environment)
- [x] Antigravity live trial (explicit-read & init verified; clean-session auto-discovery pending)
- [ ] Independent beginner setup trial
- [ ] Matched comparative measurements (unavailable; see `benchmarks/RESULTS.md`)

The example is deliberately a small local Python task-list core, not a website. It exercises documentation and acceptance-test traceability but does not prove security, deployment readiness or productivity. No GitHub changes.
