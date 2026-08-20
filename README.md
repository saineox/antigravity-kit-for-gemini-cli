# 🚀 Antigravity Kit for Gemini CLI

> **Extreme-Performance AI agent framework** — 23 specialist agents, 59 skills, and 13 workflow commands for the [Gemini CLI](https://github.com/google-gemini/gemini-cli). Optimized for 10x speed and parallel orchestration.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Gemini CLI](https://img.shields.io/badge/Gemini%20CLI-v0.53+-brightgreen.svg)](https://github.com/google-gemini/gemini-cli)
[![Agents](https://img.shields.io/badge/Agents-23-orange.svg)](.gemini/agents/)
[![Skills](https://img.shields.io/badge/Skills-59-purple.svg)](.gemini/skills/)

---

## ⚡ The "10x Speed" Difference

This repository is a heavily optimized fork of the original Antigravity Kit. We have fundamentally re-architected the token usage and orchestration layer to achieve:

- **72% Lighter Global Context**: The `GEMINI.md` prompt is stripped to its absolute essentials (~176 tokens).
- **80% Lighter Agents**: Heavy agents like `backend-specialist` and `database-architect` have been compressed. Their encyclopedic knowledge is now deferred to "Skills" that only load on-demand.
- **Parallel Orchestration**: The `/w-orchestrate` workflow now features **Phase 2 Parallel Dispatch**, executing read-only tasks (audits, research, tests) simultaneously across multiple agents for massive speed gains.

*Acknowledgements: This project was inspired by and originally forked from the foundational Antigravity Kit. This repository represents a separate, performance-focused evolution.*

---

## SRE Skill Suite Implementation Progress

| Commit Feature | Added Assets | Impact on Base Kit |
|----------------|--------------|--------------------|
| `fix(core): resolve cli schema validation` | `gemini-cli-development` skill | Fixed TOML/YAML parsing & added dev guidelines |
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

## Workflow Quality & Auto-Review Implementation Progress

| Commit Feature | Changed Assets | Impact on Base Kit |
|----------------|----------------|---------------------|
| `feat(skills): add plan-review skill` | `plan-review` skill (`.agents/` + `.gemini/`) | 8-point checklist auto-reviews every plan before presenting to user |
| `docs(readme): fix badges and counts` | `README.md` badges | Corrected stale 20→22 agents, 45→56 skills, 14→16 commands |
| `docs(readme): add SRE agents and workflows` | `README.md` tables | Added `linux-infra-sre`, `openshift-sre` agents + SRE workflow section |
| `docs(readme): update architecture tree` | `README.md` architecture | Updated folder tree to show 16 commands, 22 agents, 56 skills |
| `docs(gemini-readme): fix counts and add SRE` | `.gemini/README.md` | Fixed 6 stale counts, added SRE workflow section + workflow sequence |
| `feat(gemini): add decision tree to GEMINI.md` | `.gemini/GEMINI.md` | Added "When to Use" decision tree + SRE workflow listing |
| `refactor(commands): thin pointer TOMLs` | `w-brainstorm`, `w-plan`, `w-create`, `w-orchestrate` | Converted 4 planning TOMLs to thin pointers → reduced token overhead |
| `feat(commands): add Next Step chaining` | All 11 non-terminal `w-*.toml` | Every workflow now ends with 🔗 Next suggesting the logical next step |
| `feat(commands): integrate plan-review + local_plans` | `w-plan`, `w-create`, `w-orchestrate` | Auto-review via plan-review skill + auto-save to `.local_plans/` |
| `docs(architecture): update counts + add entries` | `.agents/ARCHITECTURE.md` | Added `plan-review` skill, `linux-infra-sre`, `openshift-sre` entries |
| `docs(memory): record new conventions` | `.agents/memory/MEMORY.md` | Recorded plan-review, workflow chaining, `.local_plans` conventions |

---

## Unify360 & Unified Debug Implementation Progress

| # | Commit Feature | Changed Assets | Before → After |
|---|----------------|----------------|----------------|
| 1 | `feat(skills): add unify360-platform` | SKILL.md + 3 Tier 2 references | Skills: 57 → 58; Unify360 knowledge: none → full |
| 2 | `feat(skills): enhance gemini-cli-dev` | SKILL.md +4 sections | +@ import trap, subagent discovery, Socratic Gate, parallel execution rules |
| 3 | `feat(agents): add unify360-sre` | New agent file | Agents: 22 → 23; CGI platform coverage: none → full |
| 4 | `feat(workflows): add w-sre-debug` | New unified TOML | Auto-routing: none → P0-P3 priority domain detection |
| 5 | `refactor: remove split debug TOMLs` | DELETE `w-linux-debug` + `w-openshift-debug` | Workflows: 15 → 13; DRY violation: fixed |
| 6 | `feat: enhance w-remember` | TOML updated | Auto-improvement capture → `.local_plans/upstream-improvements/` |
| 7 | `refactor: expand GEMINI.md + add github-contribution skill` | GEMINI.md + new skill | 154 → 230 words; +Unify360 route, +speed rule, +contribution skill |
| 8 | `docs: update README` | README.md + badges | Final: 23 agents, 59 skills, 13 workflows |

---

## What is Antigravity Kit?

Antigravity Kit transforms your Gemini CLI into a **multi-agent development powerhouse**. Instead of a single AI assistant, you get a team of 23 specialists — each with domain expertise, isolated tool access, and on-demand knowledge loading.

### Key Features

| Feature | Description |
|---|---|
| 🤖 **23 specialist Agents** | Frontend, Backend, Security, DevOps, Mobile, Unify360, and more |
| 📚 **59 Domain Skills** | Architecture, API design, testing patterns, deployment — loaded on-demand |
| ⚡ **13 workflow Commands** | `/w-brainstorm`, `/w-plan`, `/w-debug`, `/w-sre-debug` and more |
| 🛡️ **Plan Gate** | Planning workflows STOP and wait for approval — no runaway code generation |
| 🧠 **Cross-Session Memory** | Persistent memory with auto-improvement capture across sessions |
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
| `/w-remember <info>` | Save to persistent memory OR capture kit improvement ideas |
| `/w-status` | Show project info, available agents, and active tasks |

### SRE/Infrastructure Workflows

| Command | What It Does |
|---|---|
| `/w-sre-debug <problem>` | Unified 5-phase diagnosis — auto-detects OpenShift, Linux/KVM, or Unify360 domain |

> 💡 **Why `w-` prefix?** It stands for **workflow**. Skills (loaded by agents automatically) have no prefix. This prevents confusion between "what to trigger" (workflows) and "what agents know" (skills).

### Workflow Sequence — How They Chain Together

Every workflow ends with a **🔗 Next** suggestion, guiding you through the natural development lifecycle. You don't need to memorize the order — each step tells you what comes next.

```
  ┌─────────────┐     ┌──────────┐     ┌────────────┐     ┌───────────┐     ┌──────────┐
  │  brainstorm  │ ──→ │   plan   │ ──→ │   create   │ ──→ │  verify   │ ──→ │  deploy  │
  │  Explore 3+  │     │  Write   │     │  Build it  │     │  Prove it │     │  Ship it │
  │  options     │     │  plan.md │     │            │     │  works    │     │          │
  └─────────────┘     └──────────┘     └────────────┘     └───────────┘     └──────────┘
                                             │                   ▲
                                             ▼                   │
                                       ┌────────────┐     ┌───────────┐
                                       │  enhance   │ ──→ │   test    │
                                       │  Add to    │     │  Run      │
                                       │  existing  │     │  tests    │
                                       └────────────┘     └───────────┘

  Something broke?                    Infrastructure?
  ┌──────────┐     ┌───────────┐      ┌───────────────┐     ┌───────────┐
  │  debug   │ ──→ │  verify   │      │  sre-debug    │ ──→ │  verify   │
  │  Find    │     │  Prove    │      │ Auto-detect:  │     │  Confirm  │
  │  root    │     │  fix      │      │ OCP/Linux/U360│     │  fix      │
  │  cause   │     │  works    │      └───────────────┘     └───────────┘
  └──────────┘     └───────────┘
```

**Example real-world session:**

```bash
# 1. Brainstorm approaches for authentication
/w-brainstorm authentication system
# → AI presents 3 options → You pick OAuth2

# 2. Create a detailed plan from the chosen direction
/w-plan oauth2 authentication
# → AI writes oauth2-auth.md plan → Auto-reviewed by plan-review skill → You approve

# 3. Build the application
/w-create oauth2 authentication
# → AI scaffolds the project per plan

# 4. Verify it works
/w-verify
# → AI runs tests, builds, checks endpoints

# 5. Ship it
/w-deploy production
```

### Next Step Chaining Validation

| TOML | Status | Chain |
|------|--------|-------|
| `w-brainstorm` | ✅ | → `/w-plan` |
| `w-plan` | ✅ | → `/w-create` or `/w-orchestrate` |
| `w-create` | ✅ | → `/w-verify` then `/w-deploy` |
| `w-orchestrate` | ✅ | → `/w-verify` then `/w-deploy` |
| `w-debug` | ✅ | → `/w-verify` or `/w-test` |
| `w-enhance` | ✅ | → `/w-verify` |
| `w-verify` | ✅ | → `/w-deploy` or `/w-debug` |
| `w-test` | ✅ | → `/w-deploy` |
| `w-deploy` | ✅ | → `/w-status` |
| `w-sre-debug` | ✅ | → `/w-verify` |
| `w-preview` | ⏭️ SKIP | Terminal |
| `w-remember` | ⏭️ SKIP | Terminal |
| `w-status` | ⏭️ SKIP | Terminal |

> 📝 **Plans are auto-saved** to `.local_plans/plans/{date}/{NNN}-{slug}.md` for future reference.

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
| `linux-infra-sre` | Linux, KVM, Satellite | kvm-linux-virtualization, redhat-satellite-lifecycle |
| `openshift-sre` | OpenShift Clusters | openshift-platform, openshift-gitops |
| `unify360-sre` | Unify360/AWX/RemoteCMD (CGI) | unify360-platform |
| ...and 10 more | | See [agents/](.gemini/agents/) |

---

## Architecture

```
your-project/
└── .gemini/                      ← Copy this folder to any project
    ├── GEMINI.md                  ← Global system prompt (~230 words)
    ├── commands/                  ← 13 workflow Commands (w-*.toml)
    │   ├── w-brainstorm.toml      ← /w-brainstorm (STOP-only)
    │   ├── w-plan.toml            ← /w-plan (STOP-only)
    │   ├── w-debug.toml           ← /w-debug (code debugging)
    │   ├── w-sre-debug.toml       ← /w-sre-debug (unified infra)
    │   └── ...
    ├── agents/                    ← 23 specialist Agents (@agent)
    │   ├── orchestrator.md
    │   ├── frontend-specialist.md
    │   ├── unify360-sre.md
    │   └── ...
    └── skills/                    ← 59 Knowledge Skills (on-demand)
        ├── unify360-platform/     ← 2-tier: SKILL.md + references/
        ├── frontend-design/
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
| **Global Context (`GEMINI.md`)** | ~628 tokens. Bloated with routing and verification rules. | **~230 words.** Lean routing + Unify360 + speed rules. | **64% less overhead** on *every single request*. |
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

### Merge & PR — Copy-Paste Commands

```bash
# Stage all changes
git add -A

# Commit with conventional commit message
git commit -m "feat(workflows): add plan-review, workflow chaining, and decision tree

- Add plan-review skill (8-point checklist auto-reviewer)
- Add Next Step chaining to all 11 non-terminal workflows
- Add workflow decision tree to GEMINI.md
- Convert 4 planning TOMLs to thin pointers
- Integrate .local_plans auto-save into plan/create/orchestrate
- Fix stale counts across README, .gemini/README, ARCHITECTURE, MEMORY
- Add SRE agents and workflows to all documentation tables"

# Push to remote
git push origin feat/workflow-quality-and-auto-review

# Create PR via GitHub CLI (optional)
gh pr create \
  --title "feat(workflows): add plan-review, workflow chaining, and decision tree" \
  --body "## What Changed

### New: Plan-Review Skill
- 8-point checklist auto-reviews plans before presenting to users
- Scoring rubric: 0-3 critical, 4-5 improvement needed, 6-7 good, 8 excellent
- Anti-pattern detection (kitchen sink, agent spam, vague verification)

### New: Workflow Sequence Chaining
- Every workflow now suggests the logical next step via 🔗 Next
- Natural development lifecycle: brainstorm → plan → create → verify → deploy

### New: Decision Tree in GEMINI.md
- Users can instantly see which workflow to use for their situation

### Improved: Thin Pointer TOMLs
- 4 planning TOMLs converted to thin pointers (reference .agents/workflows/*.md)
- Reduces token overhead per workflow invocation

### Fixed: Documentation Accuracy
- README badges: 22 agents, 56 skills, 16 commands
- SRE agents and workflows added to all tables
- ARCHITECTURE.md, MEMORY.md, .gemini/README.md all synced

### Files Changed
17 files changed, 135 insertions(+), 64 deletions(-)"
```

> 💡 **Don't have GitHub CLI?** Just push and open the PR from the GitHub web interface at `https://github.com/saineox/antigravity-kit-for-gemini-cli/pulls`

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
