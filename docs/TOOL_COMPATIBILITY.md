# Tool compatibility — preliminary
Canonical instructions: AGENTS.md. Canonical skills: .agents/skills/<name>/SKILL.md. Automatic discovery is not assumed.
| Tool | Documentation starting point | MVP fallback | Tested? |
|---|---|---|---|
| Codex | https://developers.openai.com/codex/ | Explicitly request reading AGENTS.md and matching skill | No |
| Claude Code | https://code.claude.com/docs/ | Explicitly request reading canonical files; review existing CLAUDE.md | No |
| Cursor | https://cursor.com/docs | Explicitly request reading canonical files; review existing rules | No |
| Antigravity | https://antigravity.google/ | Explicitly request reading canonical files; review existing rules | Live Integration Tested (audit-first trial; auto-discovery pending) |
Verify tool version, discovery and precedence before adding adapters. Never duplicate or overwrite existing instructions blindly. Standards: https://agents.md/ and https://agentskills.io/specification.
