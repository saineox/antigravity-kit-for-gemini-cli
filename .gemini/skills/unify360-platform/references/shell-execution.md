# Unify360 Shell Execution Guidelines (Tier 2 Reference)

> Load this reference when the issue involves: shell, bash, CRLF, sudo, systemctl, falconctl, staging, parallel.

## 1. The CRLF Line-Ending Crash

**Problem**: Windows-developed scripts contain `\r\n` that crash Bash with `syntax error near unexpected token $'{\r'`.

**Fix**: Prepend the U360-SELF-CLEAN header:

```bash
#!/bin/bash # c
# U360-SELF-CLEAN # c
exec bash <(cat "$0" | tr -d $'\r' | awk '/^# U360-REAL-SCRIPT-MARKER$/{found=1;next} found') # c
# U360-REAL-SCRIPT-MARKER

# --- YOUR REAL SCRIPT STARTS HERE ---
```

## 2. Privilege Awareness & SUDO-Aware Shells

**Problem**: AWX tasks run under non-root accounts. Privileged commands fail silently.

**Fix**: Dynamic SUDO_CMD detection:

```bash
SUDO_CMD=""
if [ "$(id -u)" -ne 0 ]; then
   if command -v sudo &>/dev/null; then
      SUDO_CMD="sudo"
   fi
fi

# Usage (safe for both root and non-root):
if [ -f "$BIN" ] || $SUDO_CMD [ -f "$BIN" ] 2>/dev/null; then
   active_cid=$($SUDO_CMD /opt/CrowdStrike/falconctl -g --cid 2>/dev/null | sed -n 's/.*cid="\([^"]*\)".*/\1/p' | sed 's/\.$//' | xargs)
fi
```

## 3. Terminal Pagination Freezes

**Problem**: `systemctl status` invokes a pager (`less`) that freezes AWX jobs indefinitely.

**Fix**: Override globally and explicitly:

```bash
# Export globally at script start:
export SYSTEMD_PAGER=cat

# Append explicitly:
systemctl status falcon-sensor.service --no-pager
```

## 4. Trailing Period Outputs in `falconctl`

**Problem**: CrowdStrike `falconctl -g` outputs values with trailing periods outside quotes (e.g., `aph="142.101.119.10".`).

**Fix**: Extract strictly inside quotes and strip trailing period:

```bash
ACTIVE_APH=$(/opt/CrowdStrike/falconctl -g --aph 2>/dev/null | sed -n 's/.*aph="\([^"]*\)".*/\1/p' | sed 's/\.$//' | xargs)
ACTIVE_APD=$(/opt/CrowdStrike/falconctl -g --apd 2>/dev/null | awk -F'=' '/apd/{print $2}' | sed 's/\.$//' | xargs)
```

## 5. Staging Folder Isolation & Exit Traps

**Problem**: Interrupted scripts leave temp files in `/tmp`.

**Fix**: PID-isolated staging with trap cleanup:

```bash
tmp_dir="/tmp/cs_staging_$$"
mkdir -p "$tmp_dir"

cleanup() {
   tput cnorm 2>/dev/null || true
   rm -rf "$tmp_dir"
}
trap cleanup EXIT SIGINT SIGTERM
```

## 6. Concurrency / Parallelization in Diagnostics

**Problem**: Sequential endpoint probes take 1.5+ minutes on timeouts.

**Fix**: Background subshells with `wait`:

```bash
for i in "${!TARGETS[@]}"; do
   run_check "$i" "${TARGETS[$i]}" &
done
wait
```
