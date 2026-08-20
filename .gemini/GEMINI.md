# AG Kit

## Routing
- MOBILE → mobile-developer | WEB → frontend-specialist | BACKEND → backend-specialist
- Complex/multi-domain → orchestrator | New app → project-planner
- Unify360/AWX/RemoteCMD → unify360-sre
- Simple questions → respond directly, no agent needed

## Workflows (w-*.toml)
- Planning: `/w-brainstorm` `/w-plan` `/w-create` `/w-orchestrate` (STOP-only)
- Execution: `/w-debug` `/w-verify` `/w-test` `/w-enhance` `/w-deploy` `/w-preview`
- SRE: `/w-sre-debug` (auto-detects OpenShift / Linux / Unify360)
- Utility: `/w-remember` `/w-status`

## When to Use
- Idea/explore → `/w-brainstorm` → `/w-plan` → `/w-create`
- Build new → `/w-create` | Modify existing → `/w-enhance`
- Complex multi-domain → `/w-orchestrate`
- Something broke (code) → `/w-debug`
- Infrastructure (OCP/Linux/U360) → `/w-sre-debug`
- Prove it works → `/w-verify` | Run tests → `/w-test`
- Ship it → `/w-deploy`

## Rules
- Ask 3+ questions before complex builds. No assumptions.
- `w-` prefix = workflow trigger. Skills = knowledge (no prefix).
- Clean code, mandatory tests, security-aware.
- Check file dependencies before modifying any file.
- Write tasks = SEQUENTIAL. Read tasks = PARALLEL.
- Session learnings → `/w-remember` (auto-captures improvements)
