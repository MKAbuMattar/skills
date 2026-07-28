# Roadmap

Paced improvements to the collection. Each increment lands as its own conventional commit,
must pass `bash __SCRIPTS__/validate-all.sh`, and gets a `CHANGELOG.md` entry.

Scope is the skills, the tooling that checks them, and the docs. Ordered by what the last
few sessions actually exposed, not by what would be nice to have.

| # | Increment | Status |
|---|---|---|
| 1 | **Validation gate + CI** — nothing enforced the "every skill scores 100%" rule; two PRs merged with zero checks and one skill reached `main` at 92%. | ✅ done |
| 2 | **Frontmatter contract check** — the spec validator never checked `version`, `compatibility`, or `allowed-tools`, so the contract in `AGENTS.md` was documentation only. | ✅ done |
| 3 | **Community health files** — contributing guide, code of conduct, security policy, PR template, issue forms. | ✅ done |
| 4 | **Description eval harness** — scores each description against per-skill fixtures and reports where a skill loses to a sibling. Found two real defects on first run: `linux-script-developer` ranking 7th on its own canonical use case, and `humanizer` having no boundary against visual design. | ✅ done |
| 4b | **Fixtures for the remaining 15 skills** — the harness covers 8. The uncovered ones are lower collision risk, but `deep-discovery` vs `plan-interview` and `information-architecture` vs `architecture-audit` are near-miss pairs worth testing. | planned |
| 5 | **Reference load-trigger lint** — the validator checks that every `references/*.md` is *mentioned*, not that it has an actual load trigger. A bare "see `references/x.md`" passes today and the agent never loads it. | planned |
| 6 | **`allowed-tools` accuracy check** — currently hand-maintained and unverifiable. Cross-check the declared tools against what the body actually instructs, and flag a skill declaring `Bash` it never uses. | planned |
| 7 | **Body-size warning band** — the gate is pass/fail at the spec limit. A skill drifting from 150 to 195 lines gets no signal until it fails. Warn in the 80–100% band. | planned |
| 8 | **Per-skill `CHANGELOG` discipline** — skills carry a `version` but bumps are not enforced against content changes. CI could flag a materially changed `SKILL.md` with an unchanged version. | planned |
| 9 | **Contributor guidance on vendor skills** — `xquik-x-data` is the first third-party service skill. `CONTRIBUTING.md` now sets requirements, but whether such skills belong here long-term is still an open editorial question. | open question |
| 10 | **Investigate the intermittent validator result** — one run reported `gitops-pipeline-developer` at 92% for a reference file that is demonstrably mentioned twice. Not reproducible in 30 runs. CI is now the place it would resurface. | watching |

## Rejected on purpose

- **A `.claude-plugin/` manifest.** This is a flat skills collection; adding one changes how
  every skill installs.
- **A package manifest.** Scripts are `bash` plus PEP 723 Python run through `uv`. Adding
  `package.json` or `pyproject.toml` would make the repo a project instead of a collection.
- **Making the fingerprint scan blocking.** It cannot tell a real leak from a skill that
  legitimately names vendors, and `generic-by-design`'s own docs are full of the latter. A
  gate that cries wolf teaches people to pass `--no-verify`.
- **Changed-file-only validation.** The full sweep takes under a second, and whole-repo
  cannot miss a skill broken from a distance when shared tooling changes.
