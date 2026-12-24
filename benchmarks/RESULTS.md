# Benchmark & Live-Tool Results

Compare matched tasks with and without blueprint, same tool/model, environment and acceptance tests. Record missing telemetry as unavailable.

## Live-Tool & Local Verification Runs
| Run | Condition | Tool/version/model | Task | Minutes | Input/output tokens | Tests passed/total | Defects | Rework | Duplication | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | Blueprint (`template/`) | Antigravity (explicit read) | `examples/sample-project` task-list core & audit-first live integration trial | Unavailable | Unavailable | 7/7 | 0 | 0 | None observed | `cp -R template/.` init and audit-first integration verified; `AGENTS.md` and 3 `SKILL.md` files read explicitly; `python3 -m unittest -v test_task_list.py` passed (`0.000s`). |
| R-02 | Baseline (no blueprint) | Antigravity | Task-list core | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Not run; single-session environment cannot provide independent matched baseline/treatment operator timing. |
| R-03 | Blueprint | Codex | Task-list core | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable in current environment (no Codex CLI/session). |
| R-04 | Blueprint | Claude Code | Task-list core | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable in current environment (no Claude Code CLI/session). |
| R-05 | Blueprint | Cursor | Task-list core | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable | Unavailable in current environment (no Cursor IDE/session). |

## Summary & Compatibility Notes
- **Verified**: Blueprint initialization (`template/`), canonical `AGENTS.md` and `.agents/skills/<name>/SKILL.md` frontmatter, and `examples/sample-project/` (7/7 Python unit tests passing).
- **Compatibility Issues**: Automatic skill/instruction discovery in clean sessions for `Codex`, `Claude Code`, `Cursor`, and `Antigravity` has not been independently tested; explicit file-reading fallback was used in Antigravity.
- **Unavailable / Pending**: Matched comparative pairs (baseline vs. treatment), token telemetry, independent beginner setup trial, and 14-day churn observation. No productivity or token savings are established.
