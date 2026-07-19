<div align="center">

# 🚀 Antigravity Kit for Gemini CLI

**Supercharge your Gemini CLI with 20 specialist agents, 45+ domain skills, and 12 workflow commands.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Gemini CLI](https://img.shields.io/badge/Gemini%20CLI-v0.47+-green.svg)](https://github.com/google-gemini/gemini-cli)
[![Agents](https://img.shields.io/badge/Agents-20-purple.svg)](#-specialist-agents)
[![Skills](https://img.shields.io/badge/Skills-45+-orange.svg)](#-domain-skills)

*Copy one folder. Get an army of AI specialists.*

</div>

---

## ⚡ Quick Start

```bash
# 1. Clone the kit
git clone https://github.com/saineox/antigravity-kit-for-gemini-cli.git

# 2. Copy .gemini/ to your project
cp -r antigravity-kit/.gemini /your/project/

# 3. Trust the workspace
cd /your/project && gemini
# then type: /trust

# 4. Verify
/agents list    # → 20 specialist agents
/skills list    # → 45+ domain skills
/commands list  # → 12 workflow commands
```

That's it. Your Gemini CLI now has specialist-level expertise in frontend, backend, security, testing, DevOps, and more.

---

## 🧠 What Is This?

The Antigravity Kit is a **drop-in `.gemini/` folder** that transforms your Gemini CLI from a general-purpose assistant into a **team of 20 domain specialists** — each with their own tools, skills, and anti-patterns.

### Before vs After

| Without Kit | With Kit |
|---|---|
| Generic AI responses | Domain-expert responses from specialists |
| No workflow enforcement | Plan Mode with approval gates |
| Single-agent context | Multi-agent orchestration |
| Manual prompt engineering | 45+ skills auto-loaded on demand |
| No code review patterns | Built-in checklists and verification |

---

## 📦 What's Inside

```
.gemini/
├── GEMINI.md              Global system prompt (loaded every session)
├── commands/              12 Workflow Commands (TOML)
│   ├── brainstorm.toml    /brainstorm — explore 3+ options
│   ├── plan.toml          /plan — create {task-slug}.md
│   ├── create.toml        /create — plan new apps
│   ├── orchestrate.toml   /orchestrate — multi-agent coordination
│   ├── debug.toml         /debug — 4-phase root cause analysis
│   ├── verify.toml        /verify — prove code works by running it
│   ├── test.toml          /test — generate and run tests
│   ├── enhance.toml       /enhance — iterative feature development
│   ├── deploy.toml        /deploy — production deployment
│   ├── preview.toml       /preview — local dev server management
│   ├── remember.toml      /remember — persistent cross-session memory
│   └── status.toml        /status — project and agent status
├── agents/                20 Specialist Agents
│   ├── orchestrator.md         Coordinates multiple specialists
│   ├── project-planner.md      Plans before building
│   ├── frontend-specialist.md  React, Next.js, UI/UX
│   ├── backend-specialist.md   APIs, Node.js, servers
│   ├── database-architect.md   Schema design, indexing
│   ├── security-auditor.md     OWASP, vulnerability scanning
│   ├── test-engineer.md        Testing strategies, E2E
│   └── ... (13 more)
└── skills/                45+ Domain Knowledge Skills
    ├── frontend-design/        UI principles, design systems
    ├── api-patterns/           REST, GraphQL, tRPC decisions
    ├── clean-code/             Pragmatic coding standards
    ├── sk-brainstorming/       Socratic questioning protocol
    ├── sk-testing-patterns/    Unit, integration, mocking
    └── ... (40+ more)
```

---

## 🛠️ Workflow Commands

Type these directly in your Gemini CLI session:

### Planning (STOP-only — stays in plan mode)

| Command | What It Does |
|---|---|
| `/brainstorm <topic>` | Explore 3+ options with pros/cons. Ends with a question — never jumps to code |
| `/plan <task>` | Create `{task-slug}.md` plan file. Asks for approval before proceeding |
| `/create <app>` | Plan a new application from scratch. Build only after approval |
| `/orchestrate <task>` | Plan multi-agent coordination with 3+ specialists |

### Execution

| Command | What It Does |
|---|---|
| `/debug <problem>` | 4-phase systematic debugging with root cause analysis |
| `/verify [target]` | Prove code changes work by executing them |
| `/test <target>` | Generate and run tests |
| `/enhance <feature>` | Add or update features in existing apps |
| `/deploy [target]` | Production deployment with pre-flight checks |
| `/preview [start/stop]` | Start, stop, or check local dev server |

### Utility

| Command | What It Does |
|---|---|
| `/remember <info>` | Save to persistent memory for cross-session recall |
| `/status` | Show project info, available agents, and active tasks |

---

## 🤖 Specialist Agents

Use `@agent-name` to explicitly delegate tasks:

```bash
@frontend-specialist Build a dashboard with dark mode
@backend-specialist Design a REST API for user management
@security-auditor Audit the authentication module
@test-engineer Write E2E tests for the checkout flow
@orchestrator Build a full-stack task management app
```

### Full Agent Roster

| Agent | Domain | Key Skills |
|---|---|---|
| `orchestrator` | Multi-agent coordination | coordinator-mode, parallel-agents |
| `project-planner` | Planning & architecture | app-builder, sk-plan-writing |
| `frontend-specialist` | Web UI (React, Next.js) | frontend-design, nextjs-react-expert |
| `backend-specialist` | APIs & servers | api-patterns, nodejs-best-practices |
| `mobile-developer` | iOS, Android, React Native | mobile-design |
| `database-architect` | Schema, indexing, ORM | database-design |
| `security-auditor` | OWASP, vulnerabilities | vulnerability-scanner, red-team-tactics |
| `test-engineer` | Testing strategies | sk-testing-patterns, sk-webapp-testing |
| `devops-engineer` | CI/CD, deployment | sk-deployment-procedures |
| `performance-optimizer` | Web vitals, profiling | performance-profiling |
| `documentation-writer` | Docs, API docs | documentation-templates |
| `code-archaeologist` | Legacy code analysis | simplify-code |
| `ux-designer` | User experience | frontend-design |
| `accessibility-specialist` | WCAG, a11y | web-design-guidelines |
| `seo-specialist` | SEO, Core Web Vitals | seo-fundamentals, geo-fundamentals |
| `i18n-specialist` | Localization | i18n-localization |
| `game-developer` | Game development | game-development |
| `penetration-tester` | Red team tactics | red-team-tactics |
| `qa-automation-engineer` | QA automation | sk-testing-patterns |
| `mcp-architect` | MCP server building | mcp-builder |

---

## 🔒 Plan Mode — The Approval Workflow

For complex tasks, use **Plan Mode** to enforce a review-before-build workflow:

```bash
# Start with Plan Mode
gemini --approval-mode=plan

# Or toggle mid-session
# Press Shift+Tab
```

### How It Works

```
Phase 1: ANALYSIS      → Research, ask questions         (read-only)
Phase 2: PLANNING      → Create {task-slug}.md plan      (read-only)
Phase 3: SOLUTIONING   → Architecture, design decisions  (read-only)
    ↓ USER APPROVAL ↓   (Review plan → Approve)
Phase 4: IMPLEMENTATION → Write code per plan             (full access)
Phase 5: VERIFICATION   → Run tests, verify changes       (full access)
```

> **Why Plan Mode?** Without it, the agent *should* wait for approval but isn't *prevented* from implementing. Plan Mode enforces read-only at the tool level — guaranteed safety.

---

## 📚 Domain Skills

Skills are knowledge libraries that agents load on-demand. They provide principles, patterns, and decision frameworks — not code templates.

### Skill Categories

| Category | Skills |
|---|---|
| **Frontend** | `frontend-design`, `nextjs-react-expert`, `tailwind-patterns` |
| **Backend** | `api-patterns`, `nodejs-best-practices`, `python-patterns`, `rust-pro` |
| **Database** | `database-design` |
| **Testing** | `sk-testing-patterns`, `sk-webapp-testing`, `tdd-workflow` |
| **Security** | `vulnerability-scanner`, `red-team-tactics` |
| **DevOps** | `sk-deployment-procedures`, `server-management` |
| **Architecture** | `architecture`, `sk-plan-writing`, `app-builder` |
| **Code Quality** | `clean-code`, `simplify-code`, `code-review-checklist` |
| **Performance** | `performance-profiling`, `sk-verify-changes` |
| **SEO & Marketing** | `seo-fundamentals`, `geo-fundamentals` |
| **Specialized** | `mcp-builder`, `game-development`, `i18n-localization` |

> **Naming Convention:** Skills prefixed with `sk-` are knowledge libraries that share a name domain with workflow commands. This prevents confusion between `/brainstorm` (workflow) and `sk-brainstorming` (skill).

---

## 🔧 Configuration

### GEMINI.md — Global System Prompt

The `GEMINI.md` file is loaded at every session start. It contains:
- Agent routing rules (which specialist handles which domain)
- Workflow command references
- Gates (Socratic Gate, Plan Mode)
- Skill mappings

Keep it lean — every token costs on every request (~600 tokens).

### Memory System

The kit includes a persistent memory system via `.agents/memory/`:
- `MEMORY.md` — Index of all stored knowledge
- `project-conventions.md` — Coding standards, naming rules
- `tech-decisions.md` — Architecture decisions, token costs
- `user-preferences.md` — User workflow preferences
- `feedback-history.md` — Lessons learned
- `issues-resolved.md` — Bug fixes and prevention rules

Use `/remember <info>` to save new knowledge across sessions.

---

## 🤝 Contributing

Contributions are welcome! Here's how to help:

### Adding a New Agent

1. Create `.gemini/agents/your-agent.md` with YAML frontmatter:
   ```yaml
   ---
   name: your-agent
   description: What this agent does
   tools:
     - read_file
     - write_file
     - search_file_content
     - list_directory
     - run_shell_command
   model: inherit
   ---
   ```
2. Keep the body lean — identity + routing + anti-patterns only
3. Reference skills for deep knowledge (don't inline)

### Adding a New Skill

1. Create `.gemini/skills/your-skill/SKILL.md` with YAML frontmatter:
   ```yaml
   ---
   name: your-skill
   description: One-line description of what this skill teaches
   ---
   ```
2. If the skill name overlaps with a workflow command, prefix with `sk-`
3. Focus on principles and decision frameworks, not code templates

### Adding a New Workflow Command

1. Create `.gemini/commands/your-command.toml`:
   ```toml
   description = "Brief description"
   
   prompt = """
   Your prompt here. Use {{args}} for user input.
   """
   ```
2. For planning commands, use the STOP-only pattern (end with a question)
3. For execution commands, include direct action steps

### Rules

- **Tool names:** Always `snake_case` — `read_file`, `write_file`, `search_file_content`, `list_directory`, `run_shell_command`
- **Frontmatter:** YAML arrays for `tools:`, always close with `---`
- **Testing:** Copy `.gemini/` to a test project and run `/agents list`, `/skills list`, `/commands list`
- **Token budget:** Agents < 1,500 tokens, GEMINI.md < 600 tokens

---

## 📋 Troubleshooting

| Problem | Solution |
|---|---|
| Agent loading error: `tools: Expected array` | Change `tools: Read, Write` to YAML array format |
| Agent loading error: `Invalid tool name` | Use `snake_case`: `read_file`, not `Read` |
| Agent loading error: `Missing YAML frontmatter` | Ensure file starts with `---` and closes with `---` |
| Skills not loading | Run `/skills list`, press `y` when prompted |
| Agent not waiting for approval | Use Plan Mode: `Shift+Tab` or `--approval-mode=plan` |
| Commands not found | Run `/commands list` and `/commands reload` |

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

<div align="center">

**Built for the [Gemini CLI](https://github.com/google-gemini/gemini-cli) community.**

*Star ⭐ this repo if you find it useful!*

</div>
