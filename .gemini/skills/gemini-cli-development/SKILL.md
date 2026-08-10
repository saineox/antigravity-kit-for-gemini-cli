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
