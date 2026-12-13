---
name: information-architecture
version: 1.1.0
description: |
  Plan what to build and in what order: write an `INFORMATION_ARCHITECTURE.md` (site map,
  navigation, content hierarchy, user flows, URL strategy, naming, component reuse) and a
  phased `PLAN.md` (phases by impact/effort/risk, vertical-slice tasks, dependencies,
  estimates, Why/How/Impact/Effort per task), or a flat `TASKS.md` for a small feature.
  Use this skill whenever the user wants to plan a product, feature, app, or site before
  building, design site structure or navigation, map user flows, organize content, or
  phase work, with phrases like "plan the IA", "map the structure", "break this into
  tasks", "give me a roadmap", "phase out the work", "create an enhancement plan", or
  "what should I build first". Also use to revise an existing IA or plan document. Not for
  stress-testing an idea in one report (use deep-discovery), not for resolving a plan's
  open decisions through live Q&A (use plan-interview), and not for finding refactors in
  existing code (use architecture-audit).
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Agent
  - AskUserQuestion
metadata:
  author: MKAbuMattar
---

# Information Architecture

Plan the structure and the execution of something about to be built. Two artifacts:
`INFORMATION_ARCHITECTURE.md` (the structural skeleton) and `PLAN.md` (phases, vertical-slice
tasks, dependencies, estimates). Done means a builder can pick up the first task without
asking what it means, and the IA extends the code that already exists instead of ignoring it.

## When to use

- Plan a product, feature, app, or site before building.
- Map navigation, content hierarchy, user flows, or URL strategy.
- A roadmap, an enhancement plan, or "what should I build first".
- "Break it into phases / tasks I can pick up one at a time".

## Output paths

Save both documents under `<feature-slug>/` at the repo root:

```
<feature-slug>/
├── INFORMATION_ARCHITECTURE.md    # structure: sitemap, nav, flows, conventions
└── PLAN.md                         # execution: phases -> tasks -> sub-tasks
```

If the repo already has a convention (`.design/<slug>/`, `.plan/<slug>/`, `docs/specs/<slug>/`),
use it; a parallel directory splits the project's planning docs in two.

### `TASKS.md` instead of `PLAN.md` (lightweight mode)

For a small feature (one page, one dialog, a focused refactor), write a flat `TASKS.md` from
`assets/templates/TASKS.template.md`. Same vertical-slice rules and reuse tags (`Reuses` /
`Modifies` / `New component`), same five sections (Foundation, Core UI, Interactions &
States, Responsive & Polish, Review), no phase numbering, no Detailed Task Breakdown. Promote
to `PLAN.md` once it passes ~10 tasks or needs estimates and dependency tracking.

## Workflow

1. **Get the brief.** Look for one (`*BRIEF*.md`, `*SPEC*.md`, the feature folder's
   `README`). If there is none, ask for one paragraph: what, for whom, what success looks
   like. This is not the interview.
2. **Discover the codebase before designing.** Routing, nav components, layout shells,
   pages, naming conventions, content models, dependencies, package manager. Classify each
   relevant piece as reuse, modify, or create. On a large repo a background search subagent
   keeps the file dumps out of your context; on a small one, read directly. Load
   `references/discovery.md` for the checklist and package-manager detection.
3. **Interview lightly, with a recommendation on every question.** 4-6 short questions on
   structure (top user goals by frequency, max nav depth, growing vs. fixed content, user
   types, the "80% page", URL conventions), each with your proposed answer so the user can
   accept or push back. The user's job is to react, not to design.
4. **Write `INFORMATION_ARCHITECTURE.md`** from
   `assets/templates/INFORMATION_ARCHITECTURE.template.md`: site map, navigation model
   (primary, secondary, utility, mobile), content hierarchy, user flows, naming conventions,
   component reuse map, content growth plan, URL strategy.
5. **Phase by impact x effort x risk.** Default set for a large scope: Quick Wins, Core
   Feature Upgrades, Advanced Capabilities, Code Quality & Maintainability, Accessibility &
   Polish. Small features get two or three phases. Load `references/phasing.md` to choose.
6. **Slice tasks.** Load `references/task-slicing.md` for the slice rules, sub-tasks,
   dependency marking, ordering, and task naming.
7. **Write `PLAN.md`** from `assets/templates/PLAN.template.md`: overview paragraph, phases
   with `### TODO` checklists, and a Detailed Task Breakdown section per TODO (Why, How,
   Impact, Effort). A task whose Why and Impact you cannot write is not ready to plan; send
   it back to the user.
8. **Hand off.** List the five highest-impact items and ask: "Want me to start on the first
   one, or revise the plan?"

## Available resources

- `assets/templates/INFORMATION_ARCHITECTURE.template.md`: IA doc skeleton.
- `assets/templates/PLAN.template.md`: phased plan skeleton.
- `assets/templates/TASKS.template.md`: flat list for small features.
- `assets/examples/team-knowledge-base/`: worked IA + PLAN pair for a medium feature.
- `assets/examples/small-dialog/`: worked TASKS.md for a small feature.
- `references/discovery.md`: load at step 2 (codebase checklist, package-manager table).
- `references/phasing.md`: load at step 5 (phase shapes and how to pick).
- `references/task-slicing.md`: load at step 6 (slice rules, dependencies, task format).

## Gotchas

- **Existing structure wins.** If the project has a routing layout, nav component, or
  content model, the IA extends it. A clean-slate design that ignores it gets thrown away
  at the first task.
- **Vertical slices, not layers.** "Build HTML", "add CSS", "wire JS" as three tasks gives
  three things nobody can verify alone. One task is one shippable piece of behavior.
- **No "set up the project" tasks.** A layout shell or tokens file is a real foundation
  task; "init the repo" or "configure the linter" is not. The first slice that needs the
  linter installs it.
- **Sub-tasks go one level deep.** Wanting a second level means the parent is two tasks.
- **Phase by impact x effort x risk, not by area.** "All auth in Phase 1" is wrong when half
  of it is a quick win and half is a risky rewrite.
- **One word per concept.** "Project" and "Workspace" cannot both name the same thing. The
  Naming Conventions table is the contract.
- **Mark `Blocked by` honestly.** Only when B cannot be built or verified without A.
  Preference-ordering marked as a blocker kills parallelism; independent tasks say "None".
- **Use the project's package manager in every command.** The lockfile decides: a
  `uv.lock` repo gets `uv add`, never `pip install`; a `pnpm-lock.yaml` repo gets
  `pnpm add`. With no lockfile, ask once.
- **Five phases for a one-page feature is padding.** It misstates the scope; use two or
  three, or `TASKS.md`.
