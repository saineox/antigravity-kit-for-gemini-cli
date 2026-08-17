# Antigravity Kit — Gemini CLI Integration SOP

Welcome to the **Antigravity Kit** optimized specifically for **Gemini CLI**. This folder (`.gemini/`) is designed to be a complete, self-contained, copy-pasteable module that grants any project instant access to **56 domain-specific skills** and **22 specialized subagents**.

---

## 🚀 Standard Operating Procedure (SOP)

### Step 1: Copy-Paste the `.gemini/` Folder
To enable these skills and subagents in a new or existing repository, simply copy this `.gemini/` folder and paste it into the root directory of your target project:

```bash
# Example copy command
cp -r path/to/antigravity-kit/.gemini /your/target-project/
```

### Step 2: Establish Workspace Trust
Gemini CLI requires workspace trust to load and execute local skills, subagents, or scripts. You can establish trust in one of two ways:
* **Option A (Interactive):** Start your Gemini session and run the `/trust` command inside the terminal:
  ```bash
  gemini
  # inside session:
  /trust
  ```
* **Option B (Environment Variable):** Set the following environment variable globally or in your terminal session to trust all workspaces automatically:
  ```bash
  # Windows (PowerShell)
  $env:GEMINI_CLI_TRUST_WORKSPACE="true"
  
  # Linux / macOS
  export GEMINI_CLI_TRUST_WORKSPACE=true
  ```

### Step 3: Verify the Setup
To confirm that Gemini CLI has discovered and loaded the skills and subagents successfully, run:
```bash
# Verify subagents
gemini --skip-trust -p "/agents list"

# Verify skills
gemini --skip-trust -p "/skills list"
```
You should see all **22 Specialist Agents** and **56 Agent Skills** listed as enabled!

---

## 🏁 Plan Mode — The Approval Workflow

> **This is the recommended workflow for complex tasks (builds, refactors, new features).**

Gemini CLI has a built-in **Plan Mode** that enforces read-only behavior at the tool level. This is the key to the **4-Phase Workflow** used by the Antigravity Kit:

### How to Activate Plan Mode

| Method | Command/Action |
|---|---|
| **CLI flag** | `gemini --approval-mode=plan` |
| **In-session toggle** | Press `Shift+Tab` to cycle through modes |
| **Session command** | Type `/plan` during a session |

### The 4-Phase Workflow

```
Phase 1: ANALYSIS     → Research, ask questions       (Plan Mode — read-only)
Phase 2: PLANNING     → Create {task-slug}.md plan    (Plan Mode — read-only)
Phase 3: SOLUTIONING  → Architecture, design docs     (Plan Mode — read-only)
    ↓ USER APPROVAL ↓  (Review plan → Approve → Switch to Default Mode)
Phase 4: IMPLEMENTATION → Write code per plan          (Default Mode — full access)
Phase X: VERIFICATION  → Run verification scripts      (Default Mode)
```

### Recommended Workflow

1. **Start in Plan Mode:**
   ```bash
   gemini --approval-mode=plan
   ```
   Or press `Shift+Tab` after starting a session.

2. **Describe your task:**
   ```
   Build me an e-commerce site with cart functionality
   ```

3. **Agent will:**
   - Ask strategic questions (Socratic Gate)
   - Research your codebase
   - Create a `{task-slug}.md` plan file
   - Present the plan for review

4. **Review and approve** — edit the plan if needed.

5. **Switch to Default Mode** — press `Shift+Tab` again.

6. **Agent implements** the approved plan and runs verification scripts.

> ⚠️ **Without Plan Mode:** The agent may still create a plan, but enforcement is instruction-based (the agent *should* wait for approval but isn't *prevented* from implementing). Use Plan Mode for guaranteed approval gates.

---

## 🎯 How to Use Specialist Subagents

Subagents operate in an isolated context loop, allowing you to delegate complex tasks without bloating your primary session's history or hitting token limits.

### 1. Explicit Delegation (Recommended)
You can force Gemini CLI to route a task directly to a specific subagent by prefixing your prompt with the `@` symbol:
```bash
# Examples:
@backend-specialist Design a secure JWT login endpoint using Hono.
@database-architect Design the schema and indexing for our ecommerce cart.
@test-engineer Write Jest unit tests for the authentication middleware.
@security-auditor Perform an audit on src/routes/payments.js.
@orchestrator Build a full-stack task management app.
```

### 2. Automatic Delegation
If your prompt matches the specialty of one of the 20 specialist agents, the main Gemini CLI coordinator will automatically spin up the subagent and delegate the task to them behind the scenes.

### 3. Multi-Agent Orchestration
For complex tasks requiring multiple perspectives, use the `orchestrator` agent:
```bash
@orchestrator Review and improve the authentication system
```

The orchestrator will:
1. Check for an existing plan file
2. If missing → invoke `project-planner` first
3. Decompose the task into domain-specific subtasks
4. Invoke specialist agents (security-auditor, backend-specialist, etc.)
5. Synthesize results into a unified report

---

## ⚡ How to Use Agent Skills

Agent Skills provide procedural guidelines, best practices, and checklist patterns on demand.

### 1. Automatic Detection
Skills are configured with metadata descriptions that tell Gemini CLI when to trigger them. For example, if you ask:
> *"Review my code for performance and simplify it."*

Gemini CLI will automatically detect and suggest activating the `simplify-code` and `performance-profiling` skills.

### 2. Interactive Consent
For safety, before a skill is injected into the session, Gemini CLI will prompt you in the terminal:
```text
? Activate skill 'simplify-code'? (y/N)
```
Press `y` to approve. The skill's instructions will then be merged into the active context, allowing the agent to act with expert, domain-specific guidance.

---

## 🛠️ Workflow Commands

Workflow commands use a `w-` prefix (`.gemini/commands/*.toml`). They trigger action sequences. Skills (in `.gemini/skills/`) are knowledge libraries — never confuse them.

### Planning Workflows (STOP-only — no code until approved)
| Command | Description |
|---|---|
| `/w-brainstorm <topic>` | Brainstorm 3+ options. Ends with a question — no plan files |
| `/w-plan <task>` | Create {task-slug}.md plan file. Auto-reviewed by plan-review skill. No code |
| `/w-create <app>` | Plan new application. Build only after approval |
| `/w-orchestrate <task>` | Plan multi-agent coordination with 3+ agents |

### Execution Workflows (Direct action)
| Command | Description |
|---|---|
| `/w-debug <problem>` | 4-phase systematic debugging with root cause analysis |
| `/w-verify [target]` | Verify code changes by executing them |
| `/w-test <target>` | Generate and run tests |
| `/w-enhance <feature>` | Add or update features in existing app |
| `/w-deploy [target]` | Production deployment with pre-flight checks |
| `/w-preview [start/stop]` | Start, stop, or check local dev server |

### SRE/Infrastructure Workflows
| Command | Description |
|---|---|
| `/w-linux-debug <problem>` | 5-phase diagnosis for Linux/KVM/Satellite issues |
| `/w-openshift-debug <problem>` | 5-phase diagnosis for OpenShift clusters |

### Utility Workflows
| Command | Description |
|---|---|
| `/w-remember <info>` | Save to persistent memory for cross-session recall |
| `/w-status` | Show project info, available agents, commands, active tasks |

> 💡 **Tip:** All workflows use the `w-` prefix. Skills have no prefix. Run `/commands list` to see all.

### Workflow Sequence — How They Chain Together

Every workflow ends with a **🔗 Next** suggestion, guiding you through the natural development lifecycle:

```
  brainstorm ──→ plan ──→ create ──→ verify ──→ deploy
                           │                      ▲
                           ▼                      │
                        enhance ──→ test ─────────┘

  debug ──→ verify          linux-debug / openshift-debug ──→ verify
```

**Example session:**

```bash
/w-brainstorm authentication system      # Explore 3+ options
/w-plan oauth2 authentication            # Write plan.md (auto-reviewed)
/w-create oauth2 authentication          # Build per approved plan
/w-verify                                # Prove it works
/w-deploy production                     # Ship it
```

> 📝 **Plans are auto-saved** to `.local_plans/plans/{date}/{NNN}-{slug}.md` for future reference. The `plan-review` skill auto-reviews every plan using an 8-point checklist before presenting it.

---

## 🛠️ Built-in Gemini CLI Commands

* `/agents list` — Show all active local and system subagents.
* `/agents reload` — Refresh and reload the subagent configurations.
* `/skills list` — List all discovered agent skills.
* `/skills reload` — Scan and reload all skill files.
* `/trust` — Grants execution trust to the current workspace.
* `/commands list` — List all custom slash commands.
* `/commands reload` — Reload custom command definitions.
* `/memory show` — See all active instructions.
* `/init` — Generate a starter GEMINI.md template.

---

## 📂 Folder Structure Anatomy

```text
.gemini/
├── GEMINI.md       (Global system prompt — loaded at session start)
├── README.md       (This SOP document)
├── commands/    (16 Workflow Commands — /w-* namespace)
│   ├── w-brainstorm.toml   (/w-brainstorm — STOP-only)
│   ├── w-plan.toml         (/w-plan — STOP-only)
│   ├── w-create.toml       (/w-create — STOP-only)
│   ├── w-orchestrate.toml  (/w-orchestrate — STOP-only)
│   ├── w-debug.toml        (/w-debug — direct)
│   ├── w-linux-debug.toml  (/w-linux-debug — SRE)
│   ├── w-openshift-debug.toml (/w-openshift-debug — SRE)
│   ├── w-verify.toml       (/w-verify — direct)
│   ├── w-test.toml         (/w-test — direct)
│   ├── w-enhance.toml      (/w-enhance — direct)
│   ├── w-deploy.toml       (/w-deploy — direct)
│   ├── w-preview.toml      (/w-preview — direct)
│   ├── w-remember.toml     (/w-remember — utility)
│   └── w-status.toml       (/w-status — utility)
├── agents/         (22 Specialist Agents — @agent namespace)
│   ├── orchestrator.md, project-planner.md, frontend-specialist.md
│   ├── backend-specialist.md, database-architect.md, security-auditor.md
│   ├── linux-infra-sre.md, openshift-sre.md
│   └── ... (14 more specialists)
└── skills/         (56 Knowledge Skills — loaded on-demand)
    ├── coordinator-mode/, app-builder/, frontend-design/
    ├── plan-review/, plan-writing/, testing-patterns/
    └── ... (50 more skills)
```

---

## 🔧 Troubleshooting

### "The agent doesn't wait for my approval before building"
→ Use Plan Mode: press `Shift+Tab` or start with `gemini --approval-mode=plan`. This enforces read-only at the tool level.

### "Skills aren't being loaded"
→ Skills require consent. When prompted `? Activate skill 'X'? (y/N)`, press `y`. You can also run `/skills list` to verify they're discovered.

### "The orchestrator doesn't coordinate agents"
→ Verify agents are loaded with `/agents list`. Use `@orchestrator` prefix for explicit delegation.

### "Agent doesn't follow the Socratic Gate"
→ The `GEMINI.md` file must be present and loaded. Run `/memory show` to verify the rules are active.

---

## ⚙️ Key Files

| File | Purpose | Loaded When |
|---|---|---|
| `GEMINI.md` | Global rules: routing, gates, commands reference | Every session start |
| `commands/w-*.toml` | 16 Workflow commands (STOP-only for planning) | When invoked via `/w-*` |
| `agents/*.md` | 22 specialist agent definitions with tool isolation | When invoked via `@agent` |
| `skills/*/SKILL.md` | 56 domain knowledge skills (loaded on-demand) | When activated by agents |

---

## 📊 What Changed (Main → Current Branch)

> Quick comparison so you can see exactly what this branch adds over the original main.

### Counts

| Resource | Main Branch | This Branch | Delta |
|----------|-------------|-------------|-------|
| Agents | 20 | 22 | +2 (`linux-infra-sre`, `openshift-sre`) |
| Skills | 45 | 56 | +11 (SRE skills + `plan-review`) |
| Workflow Commands | 12 | 16 | +4 (`w-linux-debug`, `w-openshift-debug`, `w-brainstorm` renamed, `w-create` renamed) |

### Workflow Improvements

| Feature | Main Branch | This Branch |
|---------|-------------|-------------|
| **Command prefix** | Mixed (`/brainstorm`, `/plan`) | Consistent `w-` prefix (`/w-brainstorm`, `/w-plan`) |
| **Next Step guidance** | None — user guesses what to do next | Every workflow ends with 🔗 Next suggesting the logical next step |
| **Plan auto-review** | None — plans presented as-is | `plan-review` skill auto-reviews every plan with 8-point checklist |
| **Plan auto-save** | None — plans lost after session | Plans saved to `.local_plans/plans/{date}/{NNN}-{slug}.md` |
| **Decision tree** | None — user must know which workflow exists | `GEMINI.md` has "When to Use" section mapping intent → workflow |
| **TOML token usage** | Full inline instructions (~1000 tokens each) | Thin pointers referencing `.agents/workflows/*.md` (~500 tokens) |

### New SRE Capabilities

| Feature | Main Branch | This Branch |
|---------|-------------|-------------|
| **Linux debugging** | Not available | `/w-linux-debug` — 5-phase KVM/Satellite diagnosis |
| **OpenShift debugging** | Not available | `/w-openshift-debug` — 5-phase cluster diagnosis |
| **SRE agents** | Not available | `@linux-infra-sre`, `@openshift-sre` with domain routing |
| **SRE skills** | Not available | 10 specialized skills (KVM, Satellite, Tekton, ArgoCD, GPU, etc.) |

