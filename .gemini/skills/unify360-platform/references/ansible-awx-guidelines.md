# Unify360 Ansible/AWX Development Guidelines (Tier 2 Reference)

> Load this reference when the issue involves: playbook, vars, set_fact, when, register, yum, GPG, parser crash.

## 🔴 The "Syntax Invalid" Pre-Flight Parser Traps

### 1. The Global `vars:` Block Crash
**Problem**: AWX chokes on playbooks with a global `vars:` block combined with complex Jinja blocks.
**Fix**: Never use top-level `vars:`. Use `ansible.builtin.set_fact` as the first task.

```yaml
# ❌ BAD:
---
- name: Example Playbook
  hosts: all
  vars:
    my_var: "value"

# ✅ GOOD:
---
- name: Example Playbook
  hosts: all
  tasks:
    - name: Set Default Variables
      ansible.builtin.set_fact:
        my_var: "value"
```

### 2. Unquoted Jinja Pipes (`|`) in Conditionals
**Problem**: The `|` is a reserved YAML character. Inline Jinja pipes in `when`/`failed_when` without quotes crash the linter.
**Fix**: Eliminate the pipe or heavily quote the clause.

```yaml
# ❌ BAD (Crashes AWX):
when: dcenter | upper == 'DDC'
failed_when: install.rc != 0 and 'already installed' not in install.stdout | lower

# ✅ GOOD (Safe for AWX):
when: dcenter == 'DDC' or dcenter == 'ddc'
failed_when: "install.rc != 0 and 'already installed' not in install.stdout"
```

### 3. Missing `register:` Statements
**Problem**: Unify360's UI hooks into task output. Missing `register:` destabilizes the execution trace.
**Fix**: Add `register: u360_[task_name]` to EVERY task.

### 4. Overloaded String Concatenation (`~`) in Jinja
**Problem**: Multiple `~` mixed with `| default()` inside `format()` causes parser ambiguity in older Jinja.
**Fix**: Pre-calculate complex strings in a `set_fact` block before injecting into `msg:` or banner fields.

### 5. The "Ghost Error" Cache Bug (CRITICAL!)
**Problem**: AWX caches syntax errors by filename. Fixed code with the same filename gets rejected from cache.
**Fix**: Always bump the filename (`_v2.yml`, `_v3.yml`) to force fresh parsing.

### 6. GPG Signature Check Failures for Local RPMs
**Problem**: `ansible.builtin.package` can't bypass GPG checks for local `.rpm` files.
**Fix**: Use `ansible.builtin.yum` with `disable_gpg_check: yes`.

```yaml
# ❌ BAD (Crashes AWX on local files without key):
- name: Install Sensor
  ansible.builtin.package:
    name: "{{ local_rpm_path }}"
    state: present

# ✅ GOOD (Safe for AWX on all hosts):
- name: Install Sensor (RedHat)
  ansible.builtin.yum:
    name: "{{ local_rpm_path }}"
    state: present
    disable_gpg_check: yes
  when: "ansible_os_family == 'RedHat'"
```
