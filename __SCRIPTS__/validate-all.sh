#!/usr/bin/env bash
#
# validate-all.sh — gate for every skill in the repo.
#
# Runs the spec validator over each skill directory and syntax-checks every
# bundled shell script. This is the single source of truth shared by the
# pre-commit hook and CI, so the two can never drift apart.
#
# Validating all 23 skills takes well under a second, which is why this makes
# no attempt to work out which skills a commit touched. Whole-repo is cheaper
# than the bookkeeping needed to avoid it.
#
# Usage:
#     __SCRIPTS__/validate-all.sh            # validate everything
#     __SCRIPTS__/validate-all.sh --quiet    # only report failures
#
# Runs from any working directory; it resolves the repo root from its own path.
#
# Exit codes:
#   0 — every skill scored 100% and every script parses
#   1 — at least one skill scored below 100%, or a script failed to parse

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

VALIDATOR="skill-builder/scripts/validate-skill.sh"
QUIET="${1:-}"

if [[ ! -x "$VALIDATOR" && ! -f "$VALIDATOR" ]]; then
  echo "error: validator not found at $VALIDATOR" >&2
  exit 1
fi

if [[ -t 1 ]]; then
  RED=$'\033[0;31m'; GREEN=$'\033[0;32m'; NC=$'\033[0m'
else
  RED=''; GREEN=''; NC=''
fi

failed=()
count=0

for dir in */; do
  dir="${dir%/}"
  [[ -f "$dir/SKILL.md" ]] || continue
  count=$((count + 1))

  output="$(bash "$VALIDATOR" "./$dir" 2>&1 || true)"
  score="$(printf '%s' "$output" | grep -oE 'Score: [0-9]+%' | head -1)"

  if [[ "$score" == "Score: 100%" ]]; then
    [[ "$QUIET" == "--quiet" ]] || printf '%-32s %s\n' "$dir" "${GREEN}${score}${NC}"
  else
    printf '%-32s %s\n' "$dir" "${RED}${score:-no score}${NC}"
    printf '%s\n' "$output" | grep '^✗' | sed 's/^/      /'
    failed+=("$dir")
  fi
done

if [[ "$count" -eq 0 ]]; then
  echo "${RED}error:${NC} no skill directories found — is this the repo root?" >&2
  exit 1
fi

# Bundled scripts must at least parse. A skill shipping a broken script is a
# broken skill, and the spec validator does not look inside scripts/.
script_errors=0
while IFS= read -r script; do
  if ! bash -n "$script" 2>/dev/null; then
    printf '%-32s %s\n' "${script}" "${RED}bash syntax error${NC}"
    bash -n "$script" 2>&1 | sed 's/^/      /' || true
    script_errors=$((script_errors + 1))
  fi
done < <(find . -name '*.sh' -not -path './.git/*' | sort)

echo "---"
if [[ "${#failed[@]}" -eq 0 && "$script_errors" -eq 0 ]]; then
  echo "${GREEN}all ${count} skills at 100%, all shell scripts parse${NC}"
  exit 0
fi

echo "${RED}${#failed[@]} of ${count} skills below 100%, ${script_errors} script(s) with syntax errors${NC}"
[[ "${#failed[@]}" -gt 0 ]] && printf '  %s\n' "${failed[@]}"
exit 1
