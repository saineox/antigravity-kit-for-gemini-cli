# 🚀 Antigravity Kit for Gemini CLI

> **Extreme-Performance AI agent framework** — 20 specialist agents, 45 skills, and 12 workflow commands for the [Gemini CLI](https://github.com/google-gemini/gemini-cli). Optimized for 10x speed and parallel orchestration.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Gemini CLI](https://img.shields.io/badge/Gemini%20CLI-v0.53+-brightgreen.svg)](https://github.com/google-gemini/gemini-cli)
[![Agents](https://img.shields.io/badge/Agents-20-orange.svg)](.gemini/agents/)
[![Skills](https://img.shields.io/badge/Skills-45-purple.svg)](.gemini/skills/)

---

## ⚡ The "10x Speed" Difference

This repository is a heavily optimized fork of the original Antigravity Kit. We have fundamentally re-architected the token usage and orchestration layer to achieve:

- **72% Lighter Global Context**: The `GEMINI.md` prompt is stripped to its absolute essentials (~176 tokens).
- **80% Lighter Agents**: Heavy agents like `backend-specialist` and `database-architect` have been compressed. Their encyclopedic knowledge is now deferred to "Skills" that only load on-demand.
- **Parallel Orchestration**: The `/w-orchestrate` workflow now features **Phase 2 Parallel Dispatch**, executing read-only tasks (audits, research, tests) simultaneously across multiple agents for massive speed gains.

*Acknowledgements: This project was inspired by and originally forked from the foundational Antigravity Kit. This repository represents a separate, performance-focused evolution.*

This repository is a heavily optimized fork of the original Antigravity Kit. We have fundamentally re-architected the token usage and orchestration layer to achieve:

- **72% Lighter Global Context**: The `GEMINI.md` prompt is stripped to its absolute essentials (~176 tokens).
- **80% Lighter Agents**: Heavy agents like `backend-specialist` and `database-architect` have been compressed. Their encyclopedic knowledge is now deferred to "Skills" that only load on-demand.
- **Parallel Orchestration**: The `/w-orchestrate` workflow now features **Phase 2 Parallel Dispatch**, executing read-only tasks (audits, research, tests) simultaneously across multiple agents for massive speed gains.

*Acknowledgements: This project was inspired by and originally forked from the foundational Antigravity Kit. This repository represents a separate, performance-focused evolution.*

---

## SRE Skill Suite Implementation Progress

| Commit Feature | Added Assets | Impact on Base Kit |
|----------------|--------------|--------------------|
| `feat(workflows): add w-linux-debug` | `w-linux-debug` workflow | 5-phase debug workflow for Linux infra |
| `feat(agents): add linux-infra-sre` | `linux-infra-sre` agent | Intelligent routing for Linux domains |
| `feat(skills): add linux-virtualization-correlator` | `linux-virtualization-correlator` | Cross-layer KVM <-> Satellite correlation |
| `feat(skills): add redhat-satellite-lifecycle` | `redhat-satellite-lifecycle` + 4 references | Adds Satellite patching/registration diagnostics |
| `feat(skills): add kvm-linux-virtualization` | `kvm-linux-virtualization` + 5 references | Adds KVM/libvirt VM diagnostics |
| `feat(workflows): add w-openshift-debug` | `w-openshift-debug` workflow | 5-phase debug workflow for OpenShift |
| `feat(agents): add openshift-sre` | `openshift-sre` agent | Intelligent routing across 6 OpenShift domains |
| `feat(skills): add cicd-architecture` | `cicd-architecture` | Adds multi-domain cross-system correlation |
| `feat(skills): add jenkins-pipeline` | `jenkins-pipeline` + 6 references | Adds Jenkins on OpenShift diagnostics |
| `feat(skills): add openshift-tekton` | `openshift-tekton` + 5 references | Adds Tekton pipeline engineering |
| `feat(skills): add openshift-ansible` | `openshift-ansible` + 3 references | Adds AAP/AWX playbook diagnostics |
| `feat(skills): add openshift-gitops` | `openshift-gitops` + 3 references | Adds ArgoCD/GitOps diagnostics |
| `feat(skills): add openshift-gpu` | `openshift-gpu` + 4 references | Adds NVIDIA GPU Operator domain |
| `feat(skills): add openshift-platform` | `openshift-platform` + 4 references | Zero overlap; adds OpenShift core diagnostics |

---

## What is Antigravity Kit?

Antigravity Kit transforms your Gemini CLI into a **multi-agent development powerhouse**. Instead of a single AI assistant, you get a team of 20 specialists — each with domain expertise, isolated tool access, and on-demand knowledge loading.

### Key Features

| Feature | Description |
|---|---|
| 🤖 **20 Specialist Agents** | Frontend, Backend, Security, DevOps, Mobile, Database, and more |
| 📚 **45 Domain Skills** | Architecture, API design, testing patterns, deployment — loaded on-demand |
| ⚡ **12 Workflow Commands** | `/w-brainstorm`, `/w-plan`, `/w-debug`, `/w-test` and more |
| 🛡️ **Plan Gate** | Planning workflows STOP and wait for approval — no runaway code generation |
| 🧠 **Cross-Session Memory** | Persistent memory system remembers decisions across sessions |
| 📊 **Parallel Dispatch** | `orchestrator` dispatches read-heavy tasks in parallel for 2-4x speedups |

---

## Quick Start

### 1. Install Gemini CLI

```bash
npm install -g @anthropic-ai/gemini-cli
```

### 2. Copy the Kit to Your Project

```bash
# Clone this repo
git clone https://github.com/saineox/antigravity-kit-for-gemini-cli.git

# Copy .gemini/ folder to your project
cp -r antigravity-kit-for-gemini-cli/.gemini/ your-project/.gemini/
```


```bash
npm install -g @anthropic-ai/gemini-cli
```

### 2. Copy the Kit to Your Project

```bash
# Clone this repo
git clone https://github.com/saineox/antigravity-kit-for-gemini-cli.git

# Copy .gemini/ folder to your project
cp -r antigravity-kit-for-gemini-cli/.gemini/ your-project/.gemini/
```

### 3. Start Using

```bash
cd your-project
gemini

# Try a workflow
/w-brainstorm authentication system
/w-plan user dashboard
/w-debug API returning 500
```

---

## Workflow Commands

All workflows use the `w-` prefix to distinguish them from skills. Type `/w-` and tab-complete.

### Planning Workflows (STOP-only — waits for your approval)

| Command | What It Does |
|---|---|
| `/w-brainstorm <topic>` | Brainstorm 3+ options with pros/cons. Ends with a question. |
| `/w-plan <task>` | Create a `{task-slug}.md` plan file. No code until approved. |
| `/w-create <app>` | Plan a new application from scratch. Build after approval. |
| `/w-orchestrate <task>` | Coordinate 3+ agents for complex multi-domain tasks. |

### Execution Workflows (Direct action)

| Command | What It Does |
|---|---|
| `/w-debug <problem>` | 4-phase systematic debugging with root cause analysis |
| `/w-verify [target]` | Verify code changes by executing them |
| `/w-test <target>` | Generate and run tests |
| `/w-enhance <feature>` | Add or update features in existing app |
| `/w-deploy [target]` | Production deployment with pre-flight checks |
| `/w-preview [start/stop]` | Start, stop, or check local dev server |

### Utility Workflows

| Command | What It Does |
|---|---|
| `/w-remember <info>` | Save to persistent memory for cross-session recall |
| `/w-status` | Show project info, available agents, and active tasks |

> 💡 **Why `w-` prefix?** It stands for **workflow**. Skills (loaded by agents automatically) have no prefix. This prevents confusion between "what to trigger" (workflows) and "what agents know" (skills).

---

## Agents

Agents are specialists invoked with `@agent-name`. Each has isolated tool access and domain expertise.

| Agent | Domain | Key Skills |
|---|---|---|
| `orchestrator` | Multi-agent coordination | coordinator-mode, parallel-agents |
| `project-planner` | Project planning & scaffolding | app-builder, plan-writing |
| `frontend-specialist` | Web UI & React/Next.js | frontend-design, nextjs-react-expert |
| `backend-specialist` | APIs & server architecture | api-patterns, nodejs-best-practices |
| `security-auditor` | Vulnerability analysis | vulnerability-scanner, red-team-tactics |
| `database-architect` | Schema & query design | database-design |
| `test-engineer` | Testing strategy | testing-patterns, webapp-testing |
| `devops-engineer` | CI/CD & infrastructure | deployment-procedures, server-management |
| `mobile-developer` | iOS/Android/Flutter | mobile-design |
| `performance-optimizer` | Profiling & optimization | performance-profiling |
| ...and 10 more | | See [agents/](.gemini/agents/) |

---

## Architecture

```
your-project/
└── .gemini/                      ← Copy this folder to any project
    ├── GEMINI.md                  ← Global system prompt (~600 tokens)
    ├── commands/                  ← 12 Workflow Commands (w-*.toml)
    │   ├── w-brainstorm.toml      ← /w-brainstorm (STOP-only)
    │   ├── w-plan.toml            ← /w-plan (STOP-only)
    │   ├── w-debug.toml           ← /w-debug (direct)
    │   └── ...
    ├── agents/                    ← 20 Specialist Agents (@agent)
    │   ├── orchestrator.md
    │   ├── frontend-specialist.md
    │   └── ...
    └── skills/                    ← 45 Knowledge Skills (on-demand)
        ├── frontend-design/
        ├── api-patterns/
        └── ...
```

### Workflow vs Skill — The Key Distinction

| | Workflow (`w-*`) | Skill (no prefix) |
|---|---|---|
| **What** | Action trigger — a sequence of steps | Knowledge library — principles & patterns |
| **How** | User types `/w-brainstorm` | Agent loads `brainstorming/SKILL.md` |
| **Location** | `.gemini/commands/w-*.toml` | `.gemini/skills/*/SKILL.md` |
| **Example** | `/w-brainstorm auth` triggers brainstorm flow | `brainstorming` skill provides Socratic questioning patterns |

---

## Optimization Changelog (Original vs. Fork)

This repository is built for extreme performance. Below is a comparison of the architectural changes we made to the original kit to achieve a 10x speedup:

| System Component | Original Architecture | Optimized Architecture | The Impact |
|------------------|-----------------------|------------------------|------------|
| **Global Context (`GEMINI.md`)** | ~628 tokens. Bloated with routing and verification rules. | **~176 tokens.** Lean. Rules deferred to specific workflows. | **72% less overhead** on *every single request*. |
| **Agent Knowledge (Top 5 Heaviest)** | ~1,500 - 2,165 tokens each. Encyclopedic instructions stored inline. | **~350 - 500 tokens each.** Lean identities. Heavy knowledge loaded via Skills *on-demand*. | **60-80% lighter**; much faster initial response times. |
| **Orchestration Execution** | Sequential execution only. | **Phase 2 Parallel Dispatch** for read-heavy tasks (audits, research). | **2-4x speedup** on complex, multi-agent tasks. |

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Quick Contribution Guide

1. **Fork** this repository
2. **Create a branch**: `git checkout -b feature/my-feature`
3. **Make changes** and test with `gemini /commands list`
4. **Commit**: `git commit -m "feat: description"`
5. **Push**: `git push origin feature/my-feature`
6. **Open a Pull Request**

### Adding a New Workflow

Create a TOML file in `.gemini/commands/`:
```toml
# w-my-workflow.toml
description = "What this workflow does"

prompt = """
Your workflow instructions here.
Topic: {{args}}
"""
```

### Adding a New Agent

Create a markdown file in `.gemini/agents/`:
```markdown
---
name: my-agent
description: What this agent specializes in
tools:
  - read_file
  - write_file
  - search_file_content
model: inherit
---

# Agent identity and instructions here
```

---

## License

[MIT](LICENSE) — use it anywhere, modify freely, contributions welcome.

---

## Credits

Built with ❤️ by [Saineox](https://github.com/saineox) for the Gemini CLI community.
