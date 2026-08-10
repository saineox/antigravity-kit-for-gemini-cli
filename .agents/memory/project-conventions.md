---
type: project
created: 2026-05-25
updated: 2026-07-06
---

# Project Conventions

## Git Workflow
- Always create a new dedicated branch for major code changes
- Branch name format: `feature/[task-slug]` or `fix/[bug-slug]`

## Dual-Format Architecture
- `.agents/` → Antigravity IDE version (workspace rules, skills, workflows as .md)
- `.gemini/` → Gemini CLI version (agents, skills, commands as .toml)
- Both share the same skill content but different formats
- IDE uses `.agents/workflows/*.md` — CLI uses `.gemini/commands/*.toml`

## Gemini CLI Agent Format (CRITICAL)
- Agent files: `.gemini/agents/*.md`
- YAML frontmatter MUST have opening AND closing `---`
- `tools:` MUST be a YAML array, NOT comma-separated string
- Tool names MUST be snake_case: `read_file`, `write_file`, `search_file_content`, `list_directory`, `run_shell_command`
- PascalCase names (Read, Write, Edit, Grep, Glob, Bash) cause `Invalid tool name` errors
- `Edit` + `Write` both → `write_file` (deduplicate)
- `Bash` + `Agent` both → `run_shell_command` (deduplicate)
- Required fields: `name`, `description`, `tools` (array), `model`

## Gemini CLI Commands Format (w- prefix)
- Commands: `.gemini/commands/*.toml`
- Subdirectory `-` creates `/w-command` namespace (colon is auto-generated)
- **w-* = workflow** (action trigger). Skills = knowledge (no prefix).
- Format: `description = "..."` + `prompt = """..."""` + `{{args}}` placeholder
- File name = command name (-brainstorm.toml → `/brainstorm`)
- Run `/commands list` to verify, `/commands reload` after edits

## Workflow vs Skill Distinction (CRITICAL)
- **Workflow** (sk-*): WHAT TO DO — sequence of steps, action trigger, orchestration
- **Skill** (no prefix): HOW TO THINK — principles, patterns, reference material
- A workflow TRIGGERS actions. A skill INFORMS decisions.
- Example: `/brainstorm` (workflow) ≠ `brainstorming/SKILL.md` (skill)
- The `-` namespace eliminates confusion completely

## STOP-Only Prompt Design (Planning Workflows)
- Planning workflows (/brainstorm, /plan, /create, /orchestrate) use STOP-only design
- Prompt ends with a QUESTION to the user — model cannot proceed past it
- No forward references to implementation or code in planning prompts
- Brainstorm ONLY brainstorms — plan creation is a separate `/plan` command
- Root cause of plan mode escape: listing all phases primes model to complete them all

## Token Optimization Rules
- GEMINI.md must stay under 600 tokens — loads on EVERY request
- Quick Mode / Full Mode pattern: agents work without skills for simple tasks
- Agents reference skills via paths, don't inline deep content
- Bullet shorthand over verbose markdown tables
- `intelligent-routing` skill is DEPRECATED — routing in GEMINI.md

## Agent-Skill Boundary
- Agents = lean identity + decision framework + quality checklist
- Skills = deep knowledge loaded on-demand
- Design philosophy, detailed patterns, reference tables → SKILLS
- Identity, routing, anti-patterns summary, checklists → AGENTS
