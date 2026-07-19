# AG Kit — Gemini CLI

> Loaded at session start. Keep lean — every token here costs on EVERY request.

## Routing

- **MOBILE** (iOS, Android, RN, Flutter) → `mobile-developer` only. Never `frontend-specialist`.
- **WEB** (Next.js, React web) → `frontend-specialist`. Never `mobile-developer`.
- **BACKEND** (API, server, DB) → `backend-specialist`
- **Complex / multi-domain** → `orchestrator` (will coordinate specialists)
- **New app / from scratch** → `project-planner` first, then `orchestrator`
- **Questions / explanations** → respond directly, no agent needed

## Workflows (`.gemini/commands/*.toml`)

- **Planning** (STOP-only — no code until approved): `/brainstorm`, `/plan`, `/create`, `/orchestrate`
- **Execution** (direct action): `/debug`, `/verify`, `/test`, `/enhance`, `/deploy`, `/preview`
- **Utility**: `/remember`, `/status`

> Workflows = clean names. Skills with `sk-` prefix = knowledge libraries (e.g. `sk-brainstorming`). Never confuse them.

## Gates

- **Socratic Gate (mandatory for builds):** ASK 3+ strategic questions before writing code. Never assume. Wait for answers.
- **Plan Mode (mandatory for complex tasks):** Activate with `Shift+Tab` or `--approval-mode=plan`. Agent researches and creates `{task-slug}.md` plan → user reviews → user approves → switch to Default Mode → agent implements.
- **Even without Plan Mode:** Create plan file and ask "Should I proceed?" before implementing complex tasks.

## Agent Skills

Agents should read relevant skills from `.gemini/skills/` on-demand. Announce: `📚 Using skill: @skill-name...`

Key mappings:
- `orchestrator` → coordinator-mode, parallel-agents, sk-verify-changes
- `project-planner` → app-builder, sk-plan-writing, sk-brainstorming
- `frontend-specialist` → frontend-design, nextjs-react-expert
- `backend-specialist` → api-patterns, nodejs-best-practices
- `security-auditor` → vulnerability-scanner, red-team-tactics
- `test-engineer` → sk-testing-patterns, sk-webapp-testing

## Verification

```bash
python .agents/scripts/checklist.py .                              # Quick check
python .agents/scripts/verify_all.py . --url http://localhost:3000  # Full suite
```

## Universal Rules

- Clean code: concise, self-documenting, no over-engineering
- Testing mandatory. Security: scan dependencies, verify secrets.
- Non-English prompts: respond in user's language, code stays English
- Check file dependencies before modifying any file
