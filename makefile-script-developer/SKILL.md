---
name: makefile-script-developer
version: 1.1.0
description: |
  Write production-ready GNU Makefiles with strict shell mode (`SHELL := /bin/bash` +
  `.SHELLFLAGS := -euo pipefail -c`), validated multi-environment configuration via
  `$(filter ...)`, pre-flight check targets (`check-tools`, `check-env`), structured
  logging with timestamps, confirmation gates for destructive ops, layered `.env`
  includes, platform detection, and self-documenting help. Use this skill whenever the
  user asks to write a Makefile, harden an existing one, add a target, build a
  deploy/release pipeline, automate Terraform/Helm/Kubernetes/Docker/build workflows, or
  expose tasks as `make <target>`, including casual phrasings like "write a Makefile",
  "add a make target", "automate this in make", "give me a build pipeline", or "clean up
  the Makefile". Also use when reviewing an existing Makefile for safety, error handling,
  or organization issues.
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
    GNU Make 3.82+ on Linux, macOS, or Windows (WSL/MSYS2/Git Bash); stock macOS ships
    3.81, so use Homebrew `gmake` there. Generated Makefiles assume `bash` is available
    and set `SHELL := /bin/bash` so recipes get `pipefail`, `[[ ]]`, and arrays.
---

# Makefile Script Developer

Production-ready GNU Makefiles: strict shell, parse-time validated inputs, logging, and
confirmation gates on anything destructive.

## Skeleton

Every new Makefile has this header. Strict shell flags stop a failed step inside a
pipeline or a `;`-joined line from passing silently; `help` as the default goal makes bare
`make` safe to type.

```makefile
SHELL         := /bin/bash
.SHELLFLAGS   := -euo pipefail -c
.DEFAULT_GOAL := help
.DELETE_ON_ERROR:
MAKEFLAGS     += --warn-undefined-variables --no-print-directory

# ---- Configuration --------------------------------------------------
ALLOWED_ENVS := dev staging prod
ENV          ?= dev
ifeq (,$(filter $(ENV),$(ALLOWED_ENVS)))
$(error ENV must be one of: $(ALLOWED_ENVS))
endif

TIMESTAMP := $(shell date +"%Y-%m-%d_%H-%M-%S")
LOG_DIR   := logs/$(ENV)

# ---- Pre-flight -----------------------------------------------------
.PHONY: check-tools
check-tools:
	@command -v terraform >/dev/null 2>&1 || { echo "terraform not installed"; exit 1; }
	@echo "Tools verified"

# ---- Help -----------------------------------------------------------
.PHONY: help
help:  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	  awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'
```

When editing an existing Makefile, keep its structure and naming. Adding the strict header
to an old file can make previously passing recipes fail, so run its main targets after.

## Workflow

1. Copy the closest template from `assets/templates/`: `simple.mk.template` (lint /
   build / test), `infrastructure.mk.template` (Terraform multi-env with logging, state
   backup, rollback), `helm-deploy.mk.template` (install / upgrade / rollback /
   uninstall with timing), `chart-package.mk.template` (lint / package / push to OCI),
   `binary-build.mk.template` (cross-platform binary build).
   `assets/examples/terraform-multi-env.mk` is a complete worked file.
2. Load references for the case at hand:
   - `references/patterns.md`: logging macros, `foreach` arg expansion, `$(eval CMD=...)`
     per-recipe variables, `define` bodies, layered `-include`.
   - `references/multi-env.md`: dev/staging/prod, multi-instance, multi-region, or
     multi-layer setups, per-env plan files, instance discovery from `envs/*.env`.
   - `references/helm-kubectl-terraform.md`: wrapping Helm, kubectl, or Terraform
     (upgrade flags, stuck-release recovery, state backup, S3-compatible backends).
   - `references/help-target.md`: auto-extracted, grouped, or hybrid `help` targets.
   - `references/cross-platform.md`: macOS or Windows alongside Linux.
   - `references/anti-patterns.md`: reviewing or hardening an existing Makefile.
3. Done when `make -n <main targets>` parses cleanly and
   `bash scripts/validate-makefile.sh <Makefile>` scores 90% or more (strict shell,
   `.PHONY`, help, env validation, TAB indentation, `$$` in recipes, `$(MAKE)`,
   confirmation gates, portable `sed -i`, `:=` hygiene, pre-flight target). Fix what it
   flags; after two rounds, report any remaining failure with the reason.

## Gotchas

- Recipes are TAB-indented. Spaces give `*** missing separator. Stop.`
- `.SHELLFLAGS` arrived in GNU Make 3.82. Stock macOS `make` is 3.81 and silently
  ignores it, so recipes run without `-euo pipefail`. Use `gmake`, or start critical
  recipes with `set -euo pipefail;`.
- `$VAR` in a recipe is expanded by Make, usually to empty. Use `$$VAR` for shell
  variables and `$(VAR)` for Make variables.
- With `-e` in `.SHELLFLAGS`, `cmd; rc=$$?` never reaches the assignment when `cmd`
  fails. Capture with `cmd || rc=$$?`.
- Each logical recipe line is a separate shell: a bare `cd dir` on its own line does not
  carry to the next. Use `cd dir && cmd` or `$(MAKE) -C dir`.
- Declare every non-file target `.PHONY`; a stray file named `deploy` or `clean`
  otherwise makes Make report it up to date and skip it.
- Use `:=` by default. `=` re-expands on every reference, so `TIMESTAMP = $(shell date)`
  changes mid-run; keep `=` for values that depend on a later `$(eval CMD=...)`.
- `$(shell ...)` in an assignment runs at parse time, before any target, even for
  `make help`. Never put side effects there.
- Validate enum inputs at parse time with `$(filter ...)` + `$(error ...)`; a recipe
  check runs only after prerequisites have already started.
- Destructive targets (`destroy`, `uninstall`, `purge`) get a `read -p` gate whose
  confirmation string includes the target environment (`destroy-$(ENV)`), with an
  explicit `CI=true` bypass. A plain `sleep` or `[y/N]` gets typed through by habit.
- Secrets: prefix the line with `@`, read them from env vars or a secrets file, pass
  them with `--password-stdin`, and never `echo` them. A Make variable holding a secret
  is printed whenever the recipe line is echoed.
- `$(MAKE)`, not `make`, for sub-invocations, so `-n`, `-j`, and `MAKEFLAGS` propagate.
- `make -j` races targets that share a log or temp file. Mark ordered workflows
  `.NOTPARALLEL:` or give each target its own paths.
- `sed -i` has no spelling that works on both GNU and BSD except a backup suffix:
  `sed -i.bak -e '...' f && rm -f f.bak`.
