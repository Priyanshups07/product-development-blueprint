# Quickstart
1. Copy the contents of `template/` into your project root, including hidden directories. Review conflicts before copying; never overwrite existing instructions blindly.
2. Fill idea validation and PRD; approve scope. Fill architecture and verification commands.
3. Create task IDs in phase plan and set the current task in progress.
4. Open your AI coding tool in the project. Follow [compatibility guidance](TOOL_COMPATIBILITY.md).
5. Prompt: “Read AGENTS.md and current progress. Execute only the approved current task, verify it and update progress.”
   - For **existing projects**, use an audit-first prompt: instruct the agent to integrate `template/` without overwriting existing files, analyze the codebase/architecture/bugs/security/missing requirements, generate `PROJECT_REVIEW.md` and `PLAN.md`, and wait for approval before modifying application code.
6. Review evidence and approve changes. Use release checklist before deployment.
No CLI or account is required by the blueprint itself. AI tool and application prerequisites are separate.
