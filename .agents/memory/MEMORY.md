# Memory Index

## User
- [user] OS: Windows 10/11, Shell: PowerShell, Editor: Antigravity IDE → user-preferences.md
- [user] Uses AG Kit across multiple projects (copies .gemini/ folder to new projects) → user-preferences.md
- [user] Values token efficiency and fast parallel agenting → user-preferences.md
- [user] Prefers concise, actionable responses → user-preferences.md

## Project
- [project] AG Kit is dual-format: `.agents/` for IDE, `.gemini/` for Gemini CLI → project-conventions.md
- [project] Always create new dedicated branch for major code changes → project-conventions.md
- [project] This repo is an extreme-performance fork of the original Antigravity Kit → project-conventions.md
- [project] Gemini CLI agents use snake_case tool names (read_file, not Read) → project-conventions.md
- [project] Agent frontmatter: must have opening + closing `---`, YAML array tools → project-conventions.md
- [project] GEMINI.md must stay lean (<200 tokens) — loads on every request → project-conventions.md
- [project] Agents use Quick Mode / Full Mode pattern — load skills on-demand → project-conventions.md
- [project] intelligent-routing skill is DEPRECATED (routing built into GEMINI.md) → project-conventions.md
- [project] Gemini CLI workflows use `w-` prefix: `/w-brainstorm`, `/w-plan`, etc. → project-conventions.md
- [project] `w-` = workflow (action trigger). Skills = knowledge (no prefix). Never confuse → project-conventions.md
- [project] Planning workflows use STOP-only prompts — end with question, no forward references → project-conventions.md

## Reference
- [reference] Gemini CLI valid tools: read_file, write_file, search_file_content, list_directory, run_shell_command → tech-decisions.md
- [reference] Plan Mode: Shift+Tab or --approval-mode=plan (native Gemini CLI) → tech-decisions.md
- [reference] Custom commands: .gemini/commands/*.toml, clean names, {{args}} placeholder → tech-decisions.md
- [reference] 12 workflows (4 STOP-only + 6 execution + 2 utility), 20 agents, 45 skills → tech-decisions.md
- [reference] 7 skills renamed with sk- prefix to avoid workflow name confusion → tech-decisions.md
- [reference] Token baseline: GEMINI.md ~585, orchestrator ~1223, frontend ~1203 → tech-decisions.md
- [reference] SRE Skill Suite v4.0: 2-Tier loading model (Tier 1 index, Tier 2 refs) saves 50-80% tokens. Includes OpenShift, KVM, Satellite. → tech-decisions.md

## Feedback
- [feedback] Critical analysis ("10x better") is valued — user wants expert-level critique → feedback-history.md
- [feedback] User tests kit by copying to other projects — portability matters → feedback-history.md
- [feedback] Always verify fixes with real CLI execution — don't assume things work → feedback-history.md

## Issues Resolved (for new session context)
- [resolved] tools: string → YAML array (Gemini CLI validation error) → issues-resolved.md
- [resolved] PascalCase → snake_case tool names (Invalid tool name error) → issues-resolved.md
- [resolved] Missing closing `---` in 9 agents (frontmatter parse error) → issues-resolved.md
- [resolved] No .gemini/workflows/ folder → created .gemini/commands/*.toml instead → issues-resolved.md
- [resolved] CLI not staying in plan mode → STOP-only prompt design (removed forward refs) → issues-resolved.md
- [resolved] Token bloat in agents → 62-82% compression via Option B: Compiled Slim → issues-resolved.md
- [resolved] Workflow/skill confusion → w- prefix on all TOML workflow commands → issues-resolved.md
