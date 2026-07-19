---
type: reference
created: 2026-07-06
updated: 2026-07-06
---

# Issues Resolved

> Complete log of bugs found and fixed during Gemini CLI integration. Read this first in a new session to avoid re-introducing old bugs.

## Issue 1: `tools: Expected array, received string`
- **Error:** `Validation failed: Agent Definition: (Local Agent) tools: Expected array, received string`
- **Root Cause:** tools field was a comma-separated string: `tools: Read, Grep, Glob`
- **Fix:** Changed to YAML array format in all 20 agents:
  ```yaml
  tools:
    - read_file
    - search_file_content
    - list_directory
  ```
- **Rule:** NEVER use `tools: Read, Grep` — always use YAML array

## Issue 2: `Invalid tool name` (tools.0, tools.1, etc.)
- **Error:** `tools.0: Invalid tool name` for every tool in the list
- **Root Cause:** PascalCase names (Read, Write, Grep, Glob, Bash) are not valid Gemini CLI tool names
- **Fix:** Mapped all to snake_case:
  - `Read` → `read_file`
  - `Write` + `Edit` → `write_file` (deduplicate)
  - `Grep` → `search_file_content`
  - `Glob` → `list_directory`
  - `Bash` + `Agent` → `run_shell_command` (deduplicate)
- **Rule:** ONLY use snake_case tool names in `.gemini/agents/*.md`

## Issue 3: `Missing mandatory YAML frontmatter`
- **Error:** `Invalid agent definition: Missing mandatory YAML frontmatter`
- **Root Cause:** Batch compression script removed `---` closing dividers from 9 agents (mistook them for decorative section dividers)
- **Fix:** Added closing `---` after `model: inherit` in all affected agents
- **Lesson:** Never batch-remove `---` lines — they may be frontmatter closers
- **Affected:** backend-specialist, database-architect, devops-engineer, documentation-writer, game-developer, penetration-tester, performance-optimizer, qa-automation-engineer, security-auditor, test-engineer

## Issue 4: No workflows in Gemini CLI
- **Error:** `/brainstorm`, `/plan`, `/orchestrate` commands not available in CLI
- **Root Cause:** `.gemini/workflows/` folder didn't exist. IDE uses `.agents/workflows/*.md` but Gemini CLI uses `.gemini/commands/*.toml` (TOML format, not markdown)
- **Fix:** Created 12 TOML commands in `.gemini/commands/`:
  - Planning (Plan Gate): brainstorm, plan, create, orchestrate
  - Execution: debug, verify, test, enhance, deploy, preview
  - Utility: remember, status
- **Rule:** Gemini CLI commands = TOML files, NOT markdown workflows

## Issue 5: CLI not staying in plan mode during /brainstorm
- **Error:** When using /brainstorm, CLI immediately starts building instead of staying in planning mode
- **Root Cause:** No plan-mode enforcement in command definitions. Instruction-based approval gates are unreliable alone.
- **Fix:** Plan Gate pattern — 4-layer enforcement:
  1. TOML prompt starts with `🔴 PLAN GATE ACTIVE` + rules
  2. Prompt references skill file that reinforces "no code"
  3. GEMINI.md global rules reference Plan Mode
  4. User can also enable native `--approval-mode=plan`
- **Rule:** Planning commands must always include Plan Gate in TOML prompt

## Issue 6: Token bloat in agents
- **Symptom:** Agents consuming 4,000-6,500 tokens each, slowing responses
- **Root Cause:** Design philosophy, detailed patterns, and reference tables inlined directly in agent bodies instead of referenced from skills
- **Fix:** Option B: Compiled Slim — compressed 60-82%:
  - Moved deep content to skill references
  - Added Quick Mode / Full Mode pattern
  - Used bullet shorthand instead of verbose tables
  - Deprecated redundant intelligent-routing skill
- **Results:** Frontend task: 8,098 → 1,718 tokens (79% reduction)
