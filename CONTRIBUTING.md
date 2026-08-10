# Contributing to Antigravity Kit

Thank you for your interest in contributing! This guide will help you get started.

## Getting Started

1. **Fork** the repository on GitHub
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/saineox/antigravity-kit-for-gemini-cli.git
   ```
3. **Test** by copying `.gemini/` to a test project and running `gemini`

## What Can You Contribute?

### 🤖 New Agents
- Create `.gemini/agents/your-agent.md`
- Must include YAML frontmatter with `name`, `description`, `tools` (array), `model`
- Use `snake_case` for tool names: `read_file`, `write_file`, `search_file_content`, `list_directory`, `run_shell_command`

### 📚 New Skills
- Create `.gemini/skills/your-skill/SKILL.md`
- Include YAML frontmatter with `name` and `description`
- Skills are knowledge libraries — principles, patterns, reference material

### ⚡ New Workflows
- Create `.gemini/commands/w-your-workflow.toml`
- **Always** use the `w-` prefix to distinguish from skills
- For planning workflows, use the STOP-only prompt pattern (see existing examples)

### 🐛 Bug Fixes
- Check `.agents/memory/issues-resolved.md` for known issues
- Test your fix by running `gemini /commands list` and verifying output

## Commit Convention

Use [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: Add new database-architect agent
fix: Correct tool name in security-auditor
docs: Update README workflow examples
refactor: Compress frontend-specialist agent body
```

## Rules

1. **Tool names must be snake_case**: `read_file`, not `Read` or `ReadFile`
2. **YAML frontmatter must close properly**: `---` on opening AND closing lines
3. **Tools must be YAML arrays**, not comma-separated strings:
   ```yaml
   # ✅ Correct
   tools:
     - read_file
     - write_file
   
   # ❌ Wrong
   tools: read_file, write_file
   ```
4. **Workflows use `w-` prefix**: `w-brainstorm.toml`, not `brainstorm.toml`
5. **GEMINI.md must stay under 600 tokens** — it loads on every request
6. **Test before submitting**: Copy `.gemini/` to a fresh project and verify with `gemini /commands list`

## Pull Request Process

1. Create a feature branch: `git checkout -b feat/my-change`
2. Make your changes
3. Test in a real Gemini CLI session
4. Commit with conventional commit message
5. Push and open a PR against `main`
6. Describe what you changed and why

## Questions?

Open an issue on GitHub or start a discussion.
