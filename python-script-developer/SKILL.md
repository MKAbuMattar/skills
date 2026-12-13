---
name: python-script-developer
version: 1.1.0
description: |
  Write production-ready Python CLI tools, automation scripts, and batch file processors
  with type hints, structured `logging` (never `print` for diagnostics), `argparse`
  interfaces, `pathlib` for filesystem work, specific exception handling, and
  cross-platform support (Linux, macOS, Windows). Use this skill whenever the user asks to
  create a Python script, `.py` utility, CLI tool, automation, batch processor, or data
  pipeline, including casual phrasings like "write a python script that ...", "automate
  this in python", "I need a small tool", "a quick py script to parse this", or "give me
  a one-off processor". Also use when reviewing or hardening an existing Python script.
  Not for a library package, a web service, or a notebook.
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
    Python 3.9+ on Linux, macOS, or Windows. Generated scripts target the same range.
---

# Python Script Developer

Production-ready Python scripts: type-hinted, logged, argparsed, `pathlib` throughout, and
specific exceptions mapped to exit codes.

## Skeleton

Every new script has this shape. `main()` returns the exit code so it can be tested and
imported; only the guard calls `sys.exit`.

```python
#!/usr/bin/env python3
"""<one-line description>."""
from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

SCRIPT_DIR = Path(__file__).resolve().parent


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path, help="Input file path")
    p.add_argument("-o", "--output", type=Path, help="Output file path")
    p.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    if args.verbose:
        logger.setLevel(logging.DEBUG)
    try:
        # logic here
        return 0
    except FileNotFoundError as e:
        logger.error("File not found: %s", e)
        return 1
    except KeyboardInterrupt:
        return 130
    except Exception:
        logger.exception("Unexpected error")
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

The opinionated choices, each for a reason: `logging` for diagnostics so they can be
silenced and stay off stdout, and `print` only for the script's real output; `argparse`
over raw `sys.argv`; `pathlib.Path` over `os.path` and string-joined paths; a specific
exception per failure mode, each mapped to its own exit code (1 generic, 2 bad input,
3 permission, 130 interrupted). When editing an existing script, match its conventions.

## Workflow

1. If the script needs third-party packages, pick the installer: a lockfile in the repo
   decides (`uv.lock`, `poetry.lock`, `Pipfile.lock`, `pdm.lock`, `environment.yml`);
   otherwise a preference saved in memory; otherwise ask once and save the answer.
   `references/package-managers.md` has the commands and the PEP 723 inline-dependency
   header, the default for a standalone script.
2. Copy the closest template from `assets/templates/`: `script.template.py` (single
   purpose), `cli-tool.template.py` (subcommands), `file-processor.template.py` (batch,
   parallel, progress). `assets/examples/csv-analyzer.py` is a complete worked script.
3. Load `references/patterns.md` for custom exceptions, dataclass validation, subcommands,
   logging setup, atomic writes, progress bars, and config from env.
4. Load `references/cross-platform.md` when the script must run on Windows or macOS too.
5. Load `references/anti-patterns.md` when reviewing or hardening an existing script.
6. Write man-page-style reference docs, inline or as a sibling `<script>.md`, from
   `references/documentation.md`.
7. Done when `python3 scripts/validate-script.py <script.py>` scores 90% or more. It
   AST-parses the file and checks shebang, docstrings, type hints, main guard, logging,
   pathlib, argparse, and exception handling. Fix what it flags; after two rounds, report
   any remaining failure with the reason it is deliberate.

## Gotchas

- `from __future__ import annotations` makes `int | None` legal in annotations on 3.9,
  but not at runtime: a type alias, `isinstance`, or `cast` with `X | Y` raises
  `TypeError` before 3.10. Use `Optional` / `Union` there.
- `open()` and `read_text()` default to the locale encoding, which is cp1252 on many
  Windows machines. Pass `encoding="utf-8"` every time.
- Writing CSV without `newline=""` gives `\r\r\n` line endings on Windows.
- `KeyboardInterrupt` is not an `Exception`; catch it on its own and return 130. A bare
  `except:` also swallows it and `SystemExit`.
- Atomic write: write a temp file beside the target, then `tmp.replace(target)`. A temp
  file in `/tmp` can be on another filesystem, where the rename fails.
- `subprocess.run([...], check=True)` with an argument list. `shell=True` or `os.system`
  with user-controlled input is command injection.
- `signal.SIGHUP` does not exist on Windows; guard with `hasattr(signal, "SIGHUP")`.
- Log with `%` args (`logger.info("got %s", x)`), not f-strings, so filtered levels skip
  the formatting.
- `logging.basicConfig` does nothing once the root logger has handlers, which happens
  if anything calls a module-level `logging.info()` first. Pass `force=True` to reset.
- Use `shutil.which("git")` to find executables; it resolves `git.exe` on Windows.
