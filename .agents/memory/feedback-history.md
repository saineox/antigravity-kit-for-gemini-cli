---
type: feedback
created: 2026-06-30
updated: 2026-07-06
---

# Feedback History

## What Works Well
- Expert-level critical analysis — "act as a critic" approach
- Token efficiency analysis with before/after measurements
- Batch fixes across multiple files via PowerShell scripts
- Structured brainstorm artifacts with numbered options and effort estimates
- TOML commands with Plan Gate pattern for enforcing plan mode
- Comprehensive memory updates at end of sessions

## What To Avoid
- Surface-level fixes — user wants root cause analysis, not band-aids
- Assuming things work — user tests in real CLI and reports actual errors
- Verbose re-summaries — get to the point, show evidence
- PascalCase tool names in Gemini CLI agents (caused 3 rounds of errors)
- Regex-based fixes that silently fail — use line-by-line processing instead
- Treating `---` dividers and frontmatter closers the same (batch compression bug)

## Key Lessons Learned
- Always verify with real CLI execution, not just regex checks
- PowerShell `-replace` with `(?m)` multiline is unreliable — use line-by-line parsing
- Check frontmatter within the `---...---` block only — body text has false positives
- Gemini CLI is stricter than IDE about YAML validation — test early
