# Security Policy

## Scope

This repository is a collection of Agent Skills: Markdown instructions plus a handful of
self-contained `bash` and `python3` helper scripts. There is no build, no runtime, and no
dependency manifest, so the attack surface is small. The concerns that do apply:

- **Malicious instructions** in a `SKILL.md` or `references/` file that could steer an agent
  into a harmful action. A skill is read as instructions by a model with tool access, so
  prompt-injection-style content is the highest-severity issue here, not a theoretical one.
- **Bundled scripts.** Anything under a skill's `scripts/` runs on a contributor's machine.
  A script that exfiltrates, deletes, or phones home is a real vulnerability.
- **Over-broad `allowed-tools`.** A skill declaring tools it does not need widens what an
  agent may do while it is loaded.
- **Leaked secrets** committed into skill content, which then ship verbatim to every
  installer.

## Supported versions

The latest state of `main` is supported. Individual skills carry their own `version`, but
older versions are not patched. Update before reporting.

## Reporting a vulnerability

**Do not open a public issue for a security problem.**

1. Preferred: **GitHub → Security → Report a vulnerability** (Private Vulnerability
   Reporting) on this repository.
2. Alternative: email **info@mkabumattar.com** with a description, the affected skill and
   file, and steps to reproduce.

You will get an acknowledgement within **5 business days**. Valid reports are fixed on `main`
and credited in `CHANGELOG.md` unless you ask to stay anonymous. Please allow reasonable time
to patch before public disclosure.

## Reporting a leaked secret

If you find a credential committed anywhere in this repo, report it privately as above and
treat it as live. Do not open a public issue naming it, and do not test whether it still
works.

## Out of scope

- Findings that require an already-compromised machine or a locally modified copy.
- Third-party services a skill documents. `xquik-x-data` describes the Xquik API, but issues
  in that service belong to its maintainers; report them upstream.
- The advisory fingerprint scanner reporting hits on `generic-by-design`'s own documentation.
  That skill deliberately contains example patterns, so those hits are expected, and the scan
  is advisory for exactly that reason.
- Prompts that make a model behave badly without any skill in this repo being involved.
