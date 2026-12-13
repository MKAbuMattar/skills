---
name: generic-by-design
version: 1.1.0
description: |
  Scrub a skill, template, README, slide deck, or code repo for organization-specific
  fingerprints and replace them with generic placeholders, role names, or multi-option
  lists: internal cloud regions, vendor SaaS asserted as "our stack", cloud service
  abbreviations, vendor URLs, fork-source and concept-author attributions, org names,
  absolute home paths, "our setup uses X" claims, and real-looking scale numbers. Use
  whenever the user says "generic-by-design okay", "scrub the proprietary refs", "mask the
  org leaks", "make this generic", "anonymize this template", "check for fingerprints",
  "is this safe to open-source", or wants content lifted from a private repo made
  shareable. Ships a wordlist-driven scanner, a keep-vs-mask decision matrix, and
  placeholder conventions. Not for rewriting git history (use git filter-repo), and not
  for building or structuring a skill (use skill-builder).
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
---

# Generic by Design

Find organization-specific fingerprints in an artifact, decide which are leaks and which are
legitimate, and mask the leaks. Done means anyone can install, fork, or read the artifact
without learning the original author's stack, history, or environment, and the artifact
still works.

## When to use

- The user says "generic-by-design okay", the canonical trigger.
- Content lifted from a private repo needs to become shareable.
- A skill or library is about to be published and "nothing internal should leak".
- A scaffolded template carries hardcoded values from the original cloud, vendor, or org.
- An adapted skill still credits the source author.

Skip it for content that genuinely needs the proprietary references (internal runbooks for
one environment).

## This skill is generic by design too

Its markdown describes patterns by shape (`<vendor-saas>`, `<cloud-region>`,
`<source-author>`) and uses synthetic names (Acme, FrontEdge, Cumulus, PayLink, Bastion).
Concrete patterns live only in the scanner's wordlists, [`scripts/data/*.txt`](scripts/data/),
the way a spell checker keeps a dictionary file.

Scanning this skill itself reports ~27 markdown hits. All are teaching content: quoted
example shapes ("we use X"), synthetic placeholders (`ab-north-4`, `Bastion`, `Acme`),
RFC-reserved IPs, and the scanner's own regexes. The triage rule: keep a hit whose context
is "here is what to look for", mask one whose context is "this is what we use".

## Fingerprint categories

Shapes and canonical replacements: `references/pattern-catalog.md`.

| Category                          | Example shape                                          | Generic replacement                              |
| --------------------------------- | ------------------------------------------------------ | ------------------------------------------------ |
| Internal cloud region             | `<two-letter>-<direction>-<digit>` hardcoded           | `<region>` or rotate to a non-author region      |
| Vendor SaaS as user's stack       | `"We use <vendor-saas>"`, `"runs on <vendor-cdn>"`     | role name + multi-option list                    |
| Cloud-vendor service abbreviation | 2-3-letter cloud-specific abbreviation in user's stack | generic role (`container registry`, `K8s`, ...)  |
| Hardcoded vendor URL              | `<host>.<vendor-domain>.<tld>/<your-org>/...`          | `registry.example.com/<your-org>/...`            |
| Source-skill author attribution   | `"the <author>'s recipe"`, `<author>/<repo>` upstream  | drop entirely or use a descriptive label         |
| Concept-author attribution        | `"<author>'s <concept>"`                               | drop the author; keep the concept name           |
| Org / company name                | unique word identifying the user's org                 | `<your-org>` / `acme`                            |
| Internal filesystem path          | `/home/<user>/Work/<repo>/...`                         | drop, or use relative path                       |
| Stack-specific assertion          | `"Our setup: <vendor-cloud> X + Y + Z"`                | role names + `<Cloud Provider>` placeholder      |
| Hardcoded scale / fingerprint     | unusual specific numbers (`92 pods`, `7 replicas`)     | drop, use `<N>`, or rotate to round numbers      |

## Workflow

1. **Get an explicit target path**: a file, a skill directory, or a repo.
2. **Scan before editing.** `bash scripts/scan-fingerprints.sh <path>` reports hits by
   category with line numbers. Editing blind misses the structural hits (regions, URLs,
   paths) a read-through skips.
3. **Triage every hit as leak or legitimate**, with a one-line reason for each kept hit.
   Load `references/decision-matrix.md` for the keep-vs-mask rules and
   `references/edge-cases.md` when a hit is a citation, a number, a region, a fixture, or a
   comment.
4. **Replace** using the canonical shapes in `references/replacement-conventions.md`
   (`<placeholder>`, `example.com`, `<your-org>`). Global replace where one leak repeats
   identically; targeted edits where context varies.
5. **Final check, then report.** Done when a re-scan shows only hits you kept with a reason,
   and the artifact's own validator (skill validator, `terraform validate`, linter, tests)
   still passes. If the validator breaks, fix the rename that broke it and rerun; after
   three failed rounds, stop and report what is still broken. Report the hit count, the
   categories, what was masked, and what was kept and why.

## Customizing the scanner

Each wordlist is plain text, one pattern per line, `#` for comments. Every category ships a
committed `*.txt.example` with synthetic placeholders; copy it to `.txt` and edit. Details:
[`scripts/data/README.md`](scripts/data/README.md).

```bash
cd scripts/data && for f in *.txt.example; do cp -n "$f" "${f%.example}"; done
```

- `vendor-saas.txt`: branded SaaS (payments, SMS, CDN, ingress, observability, ...).
- `cloud-abbreviations.txt`: vendor-specific cloud service codes.
- `source-authors.txt`: handles you forked from.
- `concept-authors.txt`: book-author surnames whose work you cite.
- `org-names.txt`: your org and internal codenames.

The populated `.txt` files are gitignored because they name the orgs being masked. Five of
the ten categories need a wordlist; without one the scanner reports them `skipped` and
withholds the clean verdict rather than printing a false all-clear. The other five use
structural regexes and always run.

## Available resources

- `references/pattern-catalog.md`: pattern shapes, synthetic examples, canonical fixes.
- `references/decision-matrix.md`: keep-vs-mask tree across the four contexts (inclusive
  list, illustrative example, stack assertion, subject of the artifact).
- `references/replacement-conventions.md`: placeholder names, RFC-2606 domains, RFC-5737
  IPs, generic role names, multi-option list format.
- `references/edge-cases.md`: concept authors, standard names that stay, self-references,
  numbers, region asymmetry, comments, git history, test fixtures, visual assets.
- `assets/examples/before-after.md`: synthetic before/after for each leak shape.
- `scripts/scan-fingerprints.sh`: wordlist + structural scanner; exit 1 when it finds
  likely leaks.
- `scripts/data/*.txt.example`: committed wordlist templates.

## Gotchas

- **Inclusive lists are not leaks.** A multi-provider list of supported targets is generic.
  The leak is picking one and asserting "we use X". "e.g., A, B, C" is illustrative; keep it.
- **The scanner flags; you decide.** It will hit legitimate uses. The judgment lives in
  triage, in the conversation, so do not add inline ignore comments to the artifact.
- **Renames must land in every file.** Renaming a JS variable but not the matching CSS class
  or config key breaks the artifact. The final validator run is what catches it.
- **The subject stays.** A skill about vendor X names X everywhere. Mask only the
  user-specific details inside the topic: account IDs, regions, webhook hosts.
- **Concept names stay, concept authors go.** Specs, RFCs, and patterns are public
  vocabulary. "`<author>`'s `<concept>`" becomes "`<concept>`". A pointer to a specific book
  or paper is a citation and usually stays.
- **Fork-source attributions always go.** "Adapted from `<upstream>/<repo>`" is unearned
  credit once the artifact is under the current author's name.
- **Real-looking numbers leak scale; defaults do not.** `22 namespaces, 92 pods` fingerprints
  a cluster; use `<N>` or round numbers. Port 8080 or a 30s timeout is a default; keep it.
- **Region asymmetry.** The textbook "don't hardcode this" region may stay in teaching
  text. A region matching the author's actual cloud leaks even as an anti-pattern.
- **Use the reserved shapes.** `example.com`/`.org`/`.net` (RFC-2606) and RFC-5737 IPs.
  A realistic fake URL for a real vendor just moves the leak.
- **Trigger phrases in a skill description are not stack assertions.** Keep them; broaden
  only if every phrase names the same single vendor.
- **Escape placeholders in HTML.** `<placeholder>` is a tag there; write
  `&lt;placeholder&gt;`.
- **Images leak too.** Screenshots and diagrams show hostnames, dashboards, and names the
  scanner cannot read. Ask the user to check each visual asset.
- **Keep this skill's own markdown abstract.** Concrete vendor or author names belong in
  `scripts/data/*.txt`, never in its prose.
