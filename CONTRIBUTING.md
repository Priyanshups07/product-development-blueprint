# Contributing to Product Development Blueprint

Thank you for contributing to the Product Development Blueprint.

## Scope & Principles
- Keep the blueprint Markdown-first with no mandatory runtime dependencies.
- Preserve canonical paths: `AGENTS.md`, `.agents/skills/<name>/SKILL.md`, and `.blueprint/`.
- Do not add tool-specific adapter files unless verified against official documentation and live-tested.

## Making Changes
1. **Templates & Skills**: Ensure every skill in `template/.agents/skills/<name>/SKILL.md` has valid YAML frontmatter (`name` and `description`) matching its directory name.
2. **Documentation**: Keep `README.md`, `docs/QUICKSTART.md`, and `docs/TOOL_COMPATIBILITY.md` accurate and aligned with observed behavior.
3. **Benchmarks & Examples**: Record only verified, reproducible results in `benchmarks/RESULTS.md` and `phase-05-testing-benchmarking.md`. Do not fabricate telemetry or savings claims.

## Submitting Changes
- Open a pull request with a clear summary of what changed and how it was verified.
- Include test or static-check output for any template, skill, or example changes.
