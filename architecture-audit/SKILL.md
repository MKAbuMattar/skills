---
name: architecture-audit
version: 1.1.0
description: |
  Audit an existing codebase for shallow modules: interfaces nearly as complex as their
  implementation, one concept smeared across many tiny files, pure functions extracted
  "for testability" while bugs hide in how they are called, and modules leaking across
  fake seams. Surface them as deepening candidates, apply the deletion test, walk the
  picked one's design with the user, and optionally compare several interface designs.
  Use whenever the user wants to improve the architecture of code that already exists,
  find refactoring opportunities, consolidate tightly-coupled modules, or make code more
  testable, with phrases like "where can we refactor", "find architecture friction",
  "this code feels over-abstracted", "too many tiny files", "help me deepen modules", or
  "audit my codebase". Not for greenfield design or a build plan (use
  information-architecture), stress-testing a proposal (use deep-discovery), resolving a
  written plan's decisions (use plan-interview), or reviewing one PR (use qa).
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
  - Agent
  - AskUserQuestion
metadata:
  author: MKAbuMattar
---

# Architecture audit

Find architectural friction in existing code and propose deepening opportunities: refactors
that turn shallow modules into deep ones by moving their seams. The aim is testability,
locality, and navigability for humans and agents. Done means a numbered list of candidates
that each survived the deletion test, and, for any candidate the user picks, a resolved
design.

## When to use

- Audit a codebase, find refactor opportunities, consolidate coupled modules, or identify
  shallow abstractions.
- Organically grown code that is harder to navigate or change than it should be.
- Unit tests on extracted pure functions pass while the real flow breaks.
- High coverage that says nothing about whether the real flow works.

Skip it for formatting or linting (use pre-commit-setup).

## The vocabulary is the point

Use the terms in `references/language.md` exactly, and avoid "component", "service", "API",
and "boundary". Those mean different things to different readers and invite re-litigation;
consistent terms make audits comparable across modules and sessions.

Eight terms: **Module**, **Interface**, **Implementation**, **Depth**, **Seam**,
**Adapter**, **Leverage**, **Locality**. Three principles: the **deletion test**, **the
interface is the test surface**, and **one adapter means a hypothetical seam, two mean a
real one**.

## Workflow

1. **Read the optional context.** A domain glossary (`CONTEXT.md`, `GLOSSARY.md`) and ADRs
   (`docs/adr/`, `architecture/decisions/`) name the good seams and record decisions not to
   re-litigate. Continue without them if absent. Load `references/optional-context.md`.
2. **Explore for friction**, sequenced by friction signal rather than path order. On a wide
   codebase, a read-only search subagent keeps the scan out of your context; on a small one,
   read directly. Load `references/exploration.md` for the signals and anti-signals.
3. **Apply the deletion test** to every shallow-looking module: if deleting it makes
   complexity vanish, it was a pass-through; if complexity reappears across N callers, it
   earns its keep.
4. **Present a numbered list of candidates**, about 5-10, in the format of
   `assets/templates/deepening-candidate.md`: files, problem, deletion test, solution
   sketch, dependency category, benefits (locality, leverage, tests), risks. Domain
   vocabulary for what the module is; `language.md` vocabulary for its shape. No interfaces
   yet. Ask which to explore.
5. **Walk the picked candidate's design tree** with the user, one decision at a time:
   constraints, dependencies, what sits behind the seam, which tests survive. The
   plan-interview skill fits here. Load `references/deepening.md` for dependency categories
   and testing strategy.
6. **Optionally design the interface several ways** when the design space is open and the
   user wants to compare. Load `references/interface-design.md`.
7. **Update the project's docs as decisions land.** Add new concepts to the glossary; when
   the user rejects a candidate for a load-bearing reason, offer to record an ADR so future
   audits don't re-suggest it.

## Available resources

- `references/language.md`: the eight terms, three principles, their relationships, and
  the framings this skill rejects.
- `references/exploration.md`: friction signals (shallow modules, scattered concepts, leaks
  across non-seams, testability theater, single-adapter ports), anti-signals, sequencing.
- `references/deepening.md`: four dependency categories (in-process, local-substitutable,
  remote-but-owned, true-external), how each is tested across the seam, "replace, don't
  layer".
- `references/interface-design.md`: comparing radically different interface designs
  ("Design It Twice"), with or without parallel subagents.
- `references/optional-context.md`: using glossaries and ADRs, adding terms, recording
  rejections as ADRs.
- `assets/templates/deepening-candidate.md`: per-candidate format.
- `assets/examples/full-example.md`: worked audit from exploration to resolved refactor.

## Gotchas

- **"Looks shallow" is a hunch; the deletion test is the check.** Run it before proposing.
- **Depth is leverage, not line count.** "Long implementation behind a short signature" is
  the popular framing and it rewards padding. Ask how much behavior a caller gets per unit
  of interface learned.
- **The interface is more than the signature.** Invariants, ordering, error modes,
  configuration, performance. A "small" interface hiding a 12-step ordering rule is not
  small.
- **One adapter is not a seam.** A port with a single implementation adds indirection.
  Real seams have two adapters, typically production and test.
- **Internal seams stay internal.** A deep module may have private seams its own tests use;
  they must not leak into the external interface. Tests are not callers.
- **Don't propose tests that reach past the interface.** Needing to means the module is
  the wrong shape.
- **Replace tests, don't layer them.** After deepening, old unit tests on the shallow
  modules are waste; delete them and test at the new interface.
- **No interfaces in the candidate list.** It is a menu. Designing early collapses it into
  one branch before the user picks.
- **Pure-function extraction is often testability theater.** If the bugs live in how
  callers compose the functions, their unit tests catch nothing. Look for it explicitly.
- **Long files and repeated lines are not friction by themselves.** A 2,000-line file with
  one tight interface is fine; three similar lines beat a premature abstraction.
- **ADR conflicts only when the pain is real.** Mention a contradicted ADR only if current
  friction warrants reopening it; don't enumerate every refactor an ADR forbids.
- **Read ADRs before exploring** so you don't re-suggest what a past session rejected.
- **No code during the audit.** The deliverable is a refactor proposal, not a partial
  implementation.
