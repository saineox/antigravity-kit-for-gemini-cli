---
type: user
created: 2026-06-30
updated: 2026-07-06
---

# User Preferences

## Development Environment
- OS: Windows 10/11
- Shell: PowerShell
- Editor: Antigravity IDE (primary), also uses Gemini CLI directly
- Kit: AG Kit (antigravity-gemini-kit)
- Tests via: copies `.gemini/` folder to target project, runs `gemini` CLI

## Workflow Style
- Copies `.gemini/` folder to new projects to enable AG Kit
- Tests changes by running `gemini` CLI in real target projects
- Values portability — kit must work when copied to any project
- Prefers `/brainstorm` → plan → approve → implement cycle
- Uses Plan Mode for complex tasks

## Communication Style
- Prefers concise, actionable responses — no filler
- Values expert-level critique ("10x better", "think deeper", "act as a critic")
- Appreciates efficiency — fast results, minimal token waste
- Provides error logs directly for debugging
- Wants memory updated at end of sessions for clean fresh starts

## Decision Patterns
- Asks for brainstorm → picks option → expects execution
- Values before/after measurements (token counts, file sizes)
- Wants root cause analysis, not surface-level fixes
- Expects batch operations when fixing multiple similar files
