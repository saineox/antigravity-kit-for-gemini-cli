---
name: github-contribution
description: Step-by-step open-source contribution workflow. Atomic commits with per-commit README comparison tables, branch strategy, and PR creation. Use when preparing code for GitHub push or PR.
---

# GitHub Contribution Skill

> Systematic workflow for preparing, committing, and shipping code changes to GitHub.

## When to Use

- Pushing new features, skills, or agents to the kit repository
- Creating a contribution branch with atomic, reviewable commits
- Preparing a PR with per-commit comparison tables

## Branch Strategy

```bash
# Feature branch from current HEAD
git checkout -b feat/{feature-slug}

# Naming conventions:
# feat/   → new features, skills, agents, workflows
# fix/    → bug fixes, schema corrections
# refactor/ → restructuring without behavior change
# docs/   → documentation-only changes
```

## Atomic Commit Protocol

Each commit must be:
1. **Self-contained** — repo never breaks mid-sequence
2. **Independently reviewable** — makes sense without later commits
3. **Conventionally named** — `type(scope): description`

### Commit Types

| Type | Scope Examples | When |
|------|---------------|------|
| `feat(skills)` | add, enhance | New skill or major skill update |
| `feat(agents)` | add | New agent file |
| `feat(workflows)` | add, enhance | New or improved TOML workflow |
| `refactor(workflows)` | remove, merge | Consolidating or removing workflows |
| `refactor(gemini)` | update | GEMINI.md routing changes |
| `docs(readme)` | update | README, badges, progress tables |
| `fix(core)` | resolve | Schema validation or parser fixes |

### Commit Ordering Rules

1. **Dependencies first** — skills before agents that reference them
2. **Add before remove** — new unified workflow before deleting old split ones
3. **Code before docs** — README always last (needs final counts)
4. **Never break the repo** — each commit must pass CLI validation

## Per-Commit README Comparison Table

Every contribution branch's README update MUST include a progress table showing what changed per commit:

```markdown
## {Feature Name} Implementation Progress

| Commit Feature | Changed Assets | Before → After |
|----------------|----------------|----------------|
| `feat(skills): add {name}` | SKILL.md + refs | Skills: N → N+1 |
| `feat(agents): add {name}` | New agent | Agents: N → N+1 |
| `refactor: remove {old}` | DELETE files | Workflows: N → N-1 |
| `docs: update README` | README + badges | Final counts |
```

## PR Body Template

```markdown
## What Changed

### New
- [list new skills, agents, workflows]

### Improved
- [list enhanced existing components]

### Removed
- [list deprecated/merged components]

### Files Changed
N files changed, X insertions(+), Y deletions(-)

## Verification
- [ ] `gemini` CLI starts without errors
- [ ] All agents/skills/commands discoverable
- [ ] Workflows tested with sample inputs
```

## Auto-Improvement Capture

During any contribution session, if the agent discovers:
- A workaround for a CLI limitation
- A better pattern for skill/agent design
- A trap or pitfall not yet documented

Save it to: `.local_plans/upstream-improvements/{skill-name}-improvements.md`

This creates a backlog for future kit evolution.

## Workflow

```
1. Plan → /w-plan or /w-brainstorm → get approval
2. Branch → git checkout -b feat/{slug}
3. Execute → commit-by-commit, atomic, dependency-ordered
4. Verify → CLI loads, workflows work, tests pass
5. README → update with comparison table
6. Push → git push origin feat/{slug}
7. PR → create PR with template above
```
