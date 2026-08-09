---
type: reference
created: 2026-06-30
updated: 2026-07-06
---

# Technical Decisions

## Gemini CLI Valid Tool Names
| Snake Case (Valid) | Maps From (Invalid) |
|---|---|
| `read_file` | `Read` |
| `write_file` | `Write`, `Edit` |
| `search_file_content` | `Grep` |
| `list_directory` | `Glob` |
| `run_shell_command` | `Bash`, `Agent` |

## Token Cost Baseline (After 10x Optimization)
| Component | Tokens | Before | Reduction |
|---|---|---|---|
| GEMINI.md | ~585 | 1,529 | 62% |
| orchestrator | ~1,223 | 4,579 | 73% |
| frontend-specialist | ~1,203 | 6,569 | 82% |
| project-planner | ~1,064 | 4,052 | 74% |
| mobile-developer | ~835 | 3,323 | 75% |

## Key Scenario Costs
| Scenario | Tokens |
|---|---|
| Simple question | ~585 |
| Frontend task | ~1,788 |
| Parallel dispatch (3 agents) | ~5,884 |

## Custom Commands (w- Prefix)
| Category | Commands | STOP-only? |
|---|---|---|
| Planning | `/w-brainstorm`, `/w-plan`, `/w-create`, `/w-orchestrate` | ✅ YES |
| Execution | `/w-debug`, `/w-verify`, `/w-test`, `/w-enhance`, `/w-deploy`, `/w-preview` | ❌ No |
| Utility | `/w-remember`, `/w-status` | ❌ No |

- Location: `.gemini/commands/w-*.toml`
- `w-` prefix = workflow (action trigger). Skills = knowledge (no prefix).
- Verify: `/commands list` in Gemini CLI

## Plan Mode Mechanism
- Native: `--approval-mode=plan` or `Shift+Tab` in Gemini CLI
- Instruction-based gates ("wait for approval") are UNRELIABLE alone
- Plan Gate in TOML prompt reinforces: 4-layer defense
- Agent must create `{task-slug}.md` and present plan before implementing

## Optimization Architecture (Option B: Compiled Slim)
- Compressed all agents 60-82%
- Moved design philosophy from agent bodies to skill references
- Added Quick Mode / Full Mode pattern to 4 major agents
- Deprecated `intelligent-routing` skill (redundant with GEMINI.md routing)
- Skills folder content: 45 skills, ~62K tokens total, UNCHANGED

## Kit Inventory
- 20 agents in `.gemini/agents/` (@agent namespace)
- 45 skills in `.gemini/skills/` (knowledge — no namespace)
- 12 workflows in `.gemini/commands/w-` (-* namespace)
- 1 GEMINI.md global prompt (~585 tokens)
- 1 README.md SOP document
