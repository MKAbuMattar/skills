---
name: ui-deslop
version: 2.1.0
description: |
  Remove signs of AI-generated visual design from UIs. Use when building, reviewing, or
  reshaping any UI (web pages, dashboards, apps, decks, landing pages) to make it look
  intentional and human-designed instead of templated, or when the user says "this looks
  AI-generated", "looks like every SaaS site", "make it less generic", "de-slop this UI",
  or "audit the design". Detects and fixes the purple-gradient hero, glassmorphism
  overload, sparkle/emoji iconography, generic bento grids, cookie-cutter feature cards,
  fake depth via shadow stacking, hover-lift cards, colored left-border stripes, the
  universal fade-up entrance, centered-everything layouts, token/variant soup, and
  default-font/default-palette syndrome. Not for prose (use humanizer for AI-sounding
  text) and not for building a new design from scratch with no existing UI to audit.
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
  - AskUserQuestion
metadata:
  author: MKAbuMattar
---

# UI De-Slop

Find and remove the defaults that make an interface look generated, and replace them
with choices grounded in the actual product and content. This is the visual counterpart
of a prose humanizer: same idea, applied to layout, color, type, motion, and interaction.
It audits and corrects an existing UI (a screenshot, a live artifact, or code), including
one you just generated. For a fresh design from nothing, a generative design skill fits
better; use this catalog afterward to audit the result.

The diagnostic: if one sentence describing this design's color, type, and layout could
apply to any SaaS landing page, it is slop. The fix is never "make it fancier"; it is
"make it specific to this product."

## Guardrails: classify before you delete

Most de-slop damage comes from deleting things that only look decorative.

- **A separator is not a partial border.** A one-sided border is a tell on a card
  (pattern 15), but the same CSS draws dividers, heading underlines, table rules,
  timeline spines, blockquote bars, and keycap edges. Treat it as slop only when the
  element is a box (has background and radius).
- **A label carrying data is content.** `"Latest Resources"` above a heading is
  decoration; `"12 Posts · 4 Categories"` is information. Restyle it, keep it.
- **Transparent one-sided borders are usually state indicators.** `border-left: 2px
  solid transparent` that colors on active or hover is a selection affordance.
- **Some borders are shapes.** Transparent side borders plus a solid top is a CSS
  triangle; `border-right: 2px solid currentColor` is often a caret.
- **Form follows the real asset.** Before moving an image into a new slot, check its
  intrinsic aspect ratio; a 3:1 banner in a 1.7:1 slot crops or squashes.
- **Scoped styles don't reach children.** In Astro, Vue SFCs, and CSS Modules,
  "duplicate" style blocks can be legitimate. Check before consolidating.
- **Finish a sweep or revert it.** Restyling one of 60 instances of a shared value reads
  as a bug, not a decision.

## Visual patterns

Load `references/patterns.md` before classifying anything: each entry carries the tells,
why it reads as AI, the fix, and the caveats that separate slop from a deliberate choice.
The index alone is not enough to make those calls.

1. The Big Three Default Looks
2. Violet/Purple Gradient Everything
3. Glassmorphism Overload
4. Sparkle / Emoji Iconography
5. Bento Grid by Default
6. The Generic Feature Card × 3
7. Shadow Stacking / Fake Depth
8. Centered-Everything Hero
9. Default Font Pairing
10. Rounded-Pill Everything / Radius Soup
11. The "Get Started" / "Powering the Future of X" Copy Loop
12. Testimonial Carousel with 5 Stars
13. Uniform Section Rhythm
14. Hover-Lift and Hover-Scale on Cards
15. The Colored One-Sided Border Stripe
16. The Universal Fade-Up Entrance
17. The Eyebrow Chip Above Every Heading
18. Token / Variant Soup
19. Untouched Component-Library Defaults
20. Placeholder Content Shipped In Place
21. Accessibility Left On The Floor
22. Palette Sprawl / No Color Discipline

Patterns 1-13 are the classic generative defaults. Patterns 14-22 come from measured
audits of AI-generated pages and are the ones most often mistaken for load-bearing, so
run them past the guardrails. To locate any of them in code, load
`references/audit-recipes.md` for ready greps.

## Process

1. Find every instance and name the specific tell before changing it; no silent restyles.
2. Classify each as decorative or load-bearing. Objective local fixes go ahead. If the
   taste calls on a live design would change the scope materially, ask before
   restructuring.
3. Rewrite each section from the actual subject and content, and commit to at least one
   specific, justifiable risk rather than only subtracting.
4. Clean up: dead CSS, empty wrappers left by removed children, orphaned comments,
   unused classes.
5. Verify the build passes and the pattern is gone from source.
6. Ask once, "what makes this so obviously AI-generated?", list what remains, and revise.

**Done when** the design could not be swapped onto an unrelated product without looking
wrong, rhythm, radius, shadow, and motion vary with intent, copy names real things, and
every piece of information it started with is still there.

## Gotchas

- **A stale build lies.** A running dev server or old `dist/` can still serve removed
  markup. When someone says "it's still there", check whether they are looking at
  compiled output, and that the build actually finished: a killed build leaves a partial
  directory that greps as a false "0 hits".
- **Emoji in plain-text payloads are not UI.** Emails, logs, and commit messages are out
  of scope for pattern 4.
- **A centered title over a symmetric card grid is coherent.** Judge the hero, not every
  heading (pattern 8).
- **One family with real weight contrast can be a system.** Pattern 9 is about the
  specific default families, not the count of fonts.
- **Delete placeholder wiring, not just the flag.** A section disabled with `enable:
  false` still ships its component, data, and types (pattern 20).

## Output

1. Diagnostic list: patterns present (by number), with file:line evidence and counts,
   and which patterns were clean, so it reads as an audit rather than a list of
   complaints.
2. The revised design (code, artifact, or description).
3. The remaining-tells audit and the final revision after it.
4. What you deliberately did not change and why: load-bearing, out of scope, or a taste
   call that belongs to the owner.
5. Optional: the single boldest choice kept in, in one line.

Modeled on Wikipedia's "Signs of AI writing", applied to visual design. Patterns 14-22
draw on large-scale DOM and CSS audits of AI-generated sites and on applying this skill
to real codebases, where the cleanup and the classification turned out to be the real
work.
