---
name: unify360-platform
description: >
  Unify360 (AWX/Tower) enterprise automation platform. Ansible playbook development,
  shell script execution, and RemoteCMD JSON template authoring for cross-platform
  automation. Triggers on Unify360, U360, AWX syntax, RemoteCMD, RCMD, Tower upload,
  ghost cache, Rundeck, CGI automation.
---

# Unify360 Platform Skill

> Enterprise automation platform skill for AWX/Tower-based infrastructure automation.

## Routing Table (Tier 1 → Tier 2)

| Signal Keywords | Load Reference |
|---|---|
| playbook, vars, set_fact, when, register, yum, GPG, parser crash | `references/ansible-awx-guidelines.md` |
| shell, bash, CRLF, sudo, systemctl, falconctl, staging, parallel | `references/shell-execution.md` |
| RemoteCMD, JSON template, CommandLine, Script, RCMD_FilesToUpload | `references/remotecmd-templates.md` |
| Cross-domain / multiple of the above | Load 2+ references as needed |

## 2-Tier Loading Protocol

1. This SKILL.md is **Tier 1** — always load first.
2. Use the routing table to identify the correct **Tier 2** reference.
3. Load EXACTLY 1 Tier 2 reference unless cross-domain (then 2+).
4. MUST state which reference was loaded and why.
5. NEVER load Tier 2 "just in case."

---

## Core Platform Rules (Always Active)

### 1. The Global `vars:` Block Crash
Unify360's strict parser crashes on playbook-level `vars:` blocks when combined with complex Jinja.
**FIX**: Always use `ansible.builtin.set_fact` as the first task instead.

### 2. Ghost Error Cache Bug (CRITICAL)
AWX aggressively caches syntax errors by filename. Fixing and re-uploading the same filename gets rejected from cache.
**FIX**: Always bump the filename version (`_v2.yml`, `_v3.yml`) after any syntax fix.

### 3. Register Everything
Unify360's UI hooks into task output. Missing `register:` causes unstable execution traces.
**FIX**: Add `register: u360_[task_name]` to EVERY task, even if the variable is never referenced.

### 4. U360-SELF-CLEAN Header
Windows-developed scripts contain CRLF (`\r\n`) that crash Bash on Linux targets.
**FIX**: Prepend the self-cleaning wrapper to ALL shell scripts:
```bash
#!/bin/bash # c
# U360-SELF-CLEAN # c
exec bash <(cat "$0" | tr -d $'\r' | awk '/^# U360-REAL-SCRIPT-MARKER$/{found=1;next} found') # c
# U360-REAL-SCRIPT-MARKER
```

### 5. SUDO_CMD Pattern
AWX executes under non-root accounts. Direct privileged commands fail silently.
**FIX**: Dynamically detect UID and set `$SUDO_CMD`:
```bash
SUDO_CMD=""
if [ "$(id -u)" -ne 0 ]; then
   if command -v sudo &>/dev/null; then SUDO_CMD="sudo"; fi
fi
```

### 6. JSON Escaping in RemoteCMD Templates
Inline scripts in `content` fields need strict escaping: `\"`, `\\`, `\n`. No `\r`.

### 7. Cross-Platform Parity
Every RemoteCMD template must support both Linux (bash) and Windows (PowerShell) side-by-side in `CommandLine` and `Script` arrays.

---

## Unify360 vs. Standard Ansible vs. OpenShift Ansible

> ⚠️ This table prevents the most dangerous misapplication — treating Unify360 as standard Ansible.

| Aspect | Standard Ansible | OpenShift Ansible | Unify360 Ansible |
|---|---|---|---|
| `vars:` block | ✅ Normal use | ✅ Normal use | ❌ FORBIDDEN (use `set_fact`) |
| Jinja pipes in `when:` | ✅ Works | ✅ Works | ❌ CRASH (must quote or avoid) |
| `register:` on tasks | Optional | Optional | 🔴 MANDATORY on every task |
| Filename after fix | Same name OK | Same name OK | ❌ Must version-bump (`_v2`, `_v3`) |
| Module for local RPMs | `ansible.builtin.package` | `ansible.builtin.package` | ❌ Use `ansible.builtin.yum` + `disable_gpg_check` |
| String concat `~` in Jinja | Works with `default()` | Works with `default()` | ❌ Pre-calculate in `set_fact` |
| Shell scripts from Windows | Works if LF | Works if LF | 🔴 MUST include U360-SELF-CLEAN header |
| Privileged commands | Root assumed | Root assumed | 🔴 MUST use SUDO_CMD pattern |

---

## Production Safety

- Default mode: **READ-ONLY**
- Never upload playbooks without filename version bump
- Never execute AWX job templates without approval
- Always separate observed facts from assumptions
- Always require rollback plan before any mutation
- Always register every task output

---

## Skill Files

- **Tier 2 References** (load on-demand from `references/` subdirectory):
  - `ansible-awx-guidelines.md` — 6 parser trap patterns with ❌/✅ examples
  - `shell-execution.md` — CRLF, SUDO, pager, staging, parallelization patterns
  - `remotecmd-templates.md` — JSON schema, escaping, cross-platform boilerplate
