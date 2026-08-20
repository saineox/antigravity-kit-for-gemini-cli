---
name: gemini-cli-development
description: Strict validation rules and schema constraints for building Gemini CLI agents, workflows, and skills. Read this before creating new commands or agents.
---

# Gemini CLI Development Guidelines

You are an expert in developing extensions for the official `gemini-cli`. When building or modifying agents (`.gemini/agents/*.md`), workflows (`.gemini/commands/*.toml`), or skills (`.gemini/skills/*`), you MUST adhere to the strict schema validation rules enforced by the CLI.

## 1. Agent Files (`.gemini/agents/*.md`)

Agent files define the persona, system prompt, and tools for a specific agent.

### Strict YAML Frontmatter
The Gemini CLI strictly validates the YAML frontmatter of agent files. It will throw an error (`Unrecognized key(s) in object`) if you include unsupported keys.

**Supported Keys Only:**
- `name` (string)
- `description` (string)
- `tools` (YAML array of strings, snake_case)
- `model` (string, e.g., `inherit` or `gemini-1.5-pro`)

**FORBIDDEN Keys:**
- `skills` (Do NOT place custom keys in the frontmatter)

**How to reference skills:**
Instead of putting `skills` in the YAML frontmatter, place them directly inside the markdown body (e.g., under a `## Available Skills` heading) so the agent can read them without failing the CLI parser.

### Valid Example:
```markdown
---
name: my-agent
description: A helpful agent
tools:
  - read_file
  - write_file
model: inherit
---

# My Agent

## Available Skills
- some-skill-1
- some-skill-2
```

## 2. Command/Workflow Files (`.gemini/commands/*.toml`)

Workflow files trigger specific task flows using the `/` command in the CLI.

### Strict TOML Schema
The Gemini CLI command loader expects a flat TOML file with specific root-level keys. It does NOT support nested tables (like `[command]` or `[command.prompt]`).

**Supported Keys:**
- `description` (string)
- `prompt` (multiline string)

**FORBIDDEN Syntax:**
- `[command]` blocks
- `[command.prompt]` blocks
- `name = ...` (Usually the filename without `.toml` is used as the command name, so a top-level `name` is sometimes omitted/rejected depending on the version. Stick to flat `description` and `prompt`).

### Valid Example:
```toml
description = "My command description"

prompt = """
Your command prompt goes here.
Use {{args}} to capture user input.
"""
```

## 3. Skill Files (`.gemini/skills/*/SKILL.md`)

Skills are not natively parsed by the Gemini CLI core binary; they are a convention of the Antigravity Kit.
- They must have a YAML frontmatter with `name` and `description`.
- They are read manually by the agent using `read_file` when the agent is instructed to load them.
- Avoid exceeding 500 lines. Use a `references/` subdirectory for deeper knowledge.

## Common Pitfalls to Avoid
1. **Adding custom keys to Agent YAML**: This breaks the CLI instantly on startup.
2. **Using TOML tables in commands**: This causes the `[FileCommandLoader]` to skip the file with validation errors.
3. **CamelCase Tools**: The CLI strictly requires `snake_case` for tool names (e.g., `run_shell_command`, not `RunShellCommand`).

## 4. The "@" Import Trap in GEMINI.md

The Gemini CLI's **Memory Import Processor (Memport)** parses the `@` prefix at the beginning of a line as a *file import directive*. Writing `@mobile-developer` in `GEMINI.md` causes an `ENOENT: no such file or directory` crash because it looks for a file in the `.gemini/` root — not in `.gemini/agents/`.

**Resolution**: Agents are auto-discovered. Never manually import them with `@` in `GEMINI.md`.

| Context | `@agent-name` | Result |
|---------|---------------|--------|
| In `GEMINI.md` body | `@mobile-developer` | ❌ ENOENT crash |
| In `GEMINI.md` body | `mobile-developer` (plain text) | ✅ Safe reference |
| In interactive chat | `@mobile-developer` | ✅ Valid invocation |

## 5. Subagent Discovery & Architecture

The Gemini CLI auto-discovers subagents from these directories:
- **Project-Level**: `<project>/.gemini/agents/<name>.md`
- **User-Level (Global)**: `~/.gemini/agents/<name>.md`

Required YAML frontmatter fields: `name`, `description`, `tools` (array), `model`.
Optional: `kind: local`, `max_turns`.

Invocation: prefix your chat prompt with `@<agent-name>`.
Automated delegation: the CLI auto-invokes if the prompt matches the agent's `description`.

## 6. Socratic Gate for Multi-Agent Workflows

When executing complex or multi-agent automation workflows:
1. **Orchestrator delegation**: Invoke the `orchestrator` master agent.
2. **Socratic discovery**: Always ask at least 3 discovery questions regarding trade-offs, edge cases, and user preferences before spawning subagents or writing code.
3. **Sequential execution for writes**: Do not execute multiple file-modifying subagents in parallel to prevent write collisions or race conditions.

## 7. Parallel Execution Rules (Speed Optimization)

The Gemini CLI processes tool calls with specific concurrency constraints:

### What CAN Run in Parallel (Read-Only)
- `read_file` from different files
- `search_file_content` across different directories
- `list_directory` on different paths
- Agent invocations that only READ (audit, review, analysis)

### What MUST Run Sequentially (Write Operations)
- `write_file` to ANY file
- Agent invocations that MODIFY files
- Multiple agents writing to the same directory

### Speed Optimization Protocol
1. **Batch read requests** — read multiple files in a single turn
2. **Use `search_file_content`** instead of reading full files when looking for patterns
3. **Load skills lazily** — only when the routing table indicates need
4. **Prefer Tier 1 SKILL.md** — avoid loading Tier 2 references unless necessary
5. **Orchestrator dispatch**: PARALLEL for read-only tasks, SEQUENTIAL for writes
