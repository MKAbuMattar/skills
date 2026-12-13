---
name: linux-script-developer
version: 1.2.0
description: |
  Write production-ready Bash scripts with strict error handling (`set -euo pipefail`),
  validated argument parsing, colored user feedback, and cross-platform compatibility
  (Linux, macOS, Windows via Git Bash/WSL). Use this skill whenever the user asks for a
  `.sh` script, a shell script, a Bash one-liner installer, a CLI wrapper, or a
  file-batch processor, and for server and deployment automation generally: releasing or
  rolling back a build, restarting or health-checking a service, scheduled and cron jobs,
  log rotation, backup and restore, syncing files between machines, and bootstrapping a
  box. Includes casual phrasings like "write a script to ...", "automate this in bash",
  "a quick shell script for my server", or "make me a shell tool". Also use when
  reviewing or hardening an existing Bash script. Not for a script the user wants in
  another language.
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
metadata:
  author: MKAbuMattar
  requirements: >-
    Bash 4.0+ on Linux, macOS, or Windows (Git Bash, WSL, MSYS2). Generated scripts target
    the same range.
---

# Linux Script Developer

Production-ready Bash: strict mode, validated input, and scripts that run unchanged on
Linux, macOS, and Windows (Git Bash, WSL, MSYS2).

## Skeleton

Every new script has this shape. `main "$@"` at the bottom keeps logic out of top-level
code; the TTY check keeps ANSI codes out of pipes and CI logs.

```bash
#!/usr/bin/env bash
# <name> - <one-line description>
set -euo pipefail

readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly SCRIPT_NAME="$(basename "$0")"

if [ -t 1 ]; then
    RED='\033[0;31m'; GREEN='\033[0;32m'; YELLOW='\033[1;33m'; BLUE='\033[0;34m'; NC='\033[0m'
else
    RED=''; GREEN=''; YELLOW=''; BLUE=''; NC=''
fi

usage() {
    cat <<EOF
Usage: $SCRIPT_NAME [OPTIONS] <args>
EOF
    exit "${1:-0}"
}

main() {
    [ "$#" -ge 1 ] || { echo -e "${RED}Error: missing args${NC}" >&2; usage 1; }
    # logic here
}

main "$@"
```

When editing an existing script, match its conventions instead of reshaping it to this one.

## Workflow

1. Copy the closest template from `assets/templates/` and edit it:
   `script.template.sh` (single purpose), `cli-tool.template.sh` (subcommands such as
   init / build / deploy), `file-processor.template.sh` (batch over files).
   `assets/examples/scaffold-example.sh` is a complete worked script.
2. Load `references/patterns.md` when you need traps, getopts or long-option parsing,
   template substitution, while-read loops, or confirmation prompts.
3. Load `references/cross-platform.md` when the script must run on macOS or Windows too.
4. Load `references/anti-patterns.md` when reviewing or hardening an existing script.
5. Write man-page-style reference docs alongside the script, inline or as a sibling
   `<script>.md`, from `references/documentation.md`.
6. Done when `bash -n <script.sh>` is clean and `bash scripts/validate-script.sh
   <script.sh>` scores 90% or more. The validator checks shebang, strict mode, header
   comment, `usage`/`main`, quoted positional args, `eval`, user-home paths, TTY-guarded
   colors, GNU-only flags, and stderr use. Fix what it flags; after two rounds, report any
   remaining failure with the reason it is deliberate.

## Gotchas

- `#!/usr/bin/env bash`, not `#!/bin/bash`: `/bin/bash` on macOS is Bash 3.2. Stock macOS
  still resolves `env bash` to 3.2 unless Homebrew Bash is installed, so associative
  arrays, `mapfile`, and `${var,,}` break there. Say so in the docs when you use them.
- `set -e` is suspended inside anything tested by `if`, `while`, `&&`, or `||`, including
  every command in a function called that way. Check expected failures explicitly.
- `((count++))` returns status 1 when `count` is 0, so `set -e` kills the script on the
  first increment. Use `count=$((count + 1))`.
- `local x="$(cmd)"` hides the exit status of `cmd` behind that of `local`. Declare first,
  then assign: `local x; x="$(cmd)"`.
- Quote every expansion: `"$var"`, `"$@"`, `"${arr[@]}"`. Unquoted, a path with a space
  becomes several arguments.
- In-place `sed` has no flag spelling that works on both GNU and BSD: `sed -i'' -e` makes
  macOS write a `file-e` backup. Use `sed -i.bak -e '...' file && rm -f file.bak`.
- GNU-only: `grep -P`, `readlink -f`, `realpath`, `date -d`, `mktemp --suffix`,
  `xargs -r`, `find -printf`, `stat -c`. Use `grep -E`, `cd "$(dirname ...)" && pwd`,
  `wc -c <`, and `mktemp -t prefix.XXXXXX`.
- An option handler that logs an error but neither shifts nor exits loops forever on an
  unknown flag. Every `case` branch shifts or exits.
- Temp files and background processes need `trap 'cleanup' EXIT`. Use `${TMPDIR:-/tmp}`,
  never a hardcoded `/tmp` or `/home/<user>` path.
- Never `eval` or `bash -c` user input, because that is command injection; pass it as data
  (`printf '%s\n' "$input"`). Destructive steps (`rm -rf`, prod deploys) get a
  confirmation prompt with a `--yes`/`--force` bypass for non-interactive callers.
- Send diagnostics to stderr (`>&2`) so stdout stays parseable when piped.
