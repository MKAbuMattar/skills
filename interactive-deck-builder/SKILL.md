---
name: interactive-deck-builder
version: 2.1.0
description: |
  Build interactive HTML presentations on any topic: Three.js scenes per concept, dark
  theme with section accent colors, a modal CLI / REPL playback simulator, optional live
  data baked in from any source (CSV, JSON, API, SQL, kubectl, file scan, spreadsheet),
  fullscreen-scene toggle, keyboard navigation, build steps, and an auto-generated speaker
  guide. Topic-agnostic: sales pitches, conference talks, lectures, product demos,
  scientific visualizations, storytelling, training. Use whenever the user asks to create
  an interactive HTML deck, a slide framework with Three.js scenes, a browser presentation
  with games, animations, or live-data tiles, or to add a scene or section to a deck built
  this way, or says 'build me an interactive deck', 'make a fancy presentation', 'add a 3D
  animation to my slides', or 'browser presentation with games'. Not for PowerPoint,
  Keynote, Google Slides, or Markdown slide decks, and not for standalone Three.js work
  without a deck.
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

# Interactive Deck Builder

A framework for self-contained HTML presentations: one canvas, many Three.js scenes,
click-driven interactions per slide, a modal CLI / REPL playback simulator, a dark
accent-colored design system, and live-data tiles. The framework is generic; each deck is
specific. Start from the user's narrative, then pick metaphors, then build scenes. Ask for
the narrative before scaffolding scenes if the user hasn't given one.

This skill teaches the integration pattern (scene registry, slide-driven scene switch,
accent-color sync). Three.js fundamentals, slide-writing craft, and outline structure are
outside it.

## Required structure

```
<deck-name>/
├── index.html        # <section class="slide" data-section data-color [data-scene]> per slide
├── styles.css        # design system: --accent-*, .slide, .scene-slide, .fullscreen-scene
├── presentation.js   # slide controller, keyboard nav, build steps, scene wiring
├── scenes.js         # Three.js scenes, one per data-scene name, in the `scenes` map
├── demo.js           # CLI / REPL playback simulator (optional)
├── data/             # data shown on slides and fed to scenes (optional)
├── code-examples/    # snippets for slides and the demo simulator (optional)
├── README.md         # how to open + section map
├── OUTLINE.md        # section-by-section map
└── SPEAKER-GUIDE.md  # generated from <aside class="notes">
```

Serve with `python3 -m http.server 8765` from the parent directory and open
`http://localhost:8765/<deck-name>/`.

## Workflow

1. **Narrative beats.** Map the story to ~6-9 sections, one accent color each (teal, red,
   purple, amber, green, blue, cyan, rose, deep-purple). Colors mark mood, not topic: red
   for problem or alarm, green for fundamentals, blue for scale. No color twice in a row.
2. **Real data first, if the deck uses any**: `references/data-sources.md` for CSV, JSON,
   API, SQL, kubectl, and file-scan patterns; `scripts/discover-cluster.sh` is the
   shipped kubectl preset.
3. **Scaffold** with `bash scripts/new-deck.sh <topic>` or copy `assets/templates/`.
4. **Author slides** in `index.html` using the slide types in `references/slide-types.md`
   (title, big-statement, framework, code, divider, scene, recap, q-and-a). Speaker notes
   go inline in `<aside class="notes">`, so they show in the `S` panel and the guide.
5. **Build scenes.** The templates ship only two ambient scenes, `particles` (title) and
   `aurora` (dividers); every interactive scene is built per deck. Pick a concrete
   physical metaphor first (boxes filling a server, particles through gates, a
   force-directed graph relaxing); "a 3D representation of X" is not a scene yet. Keep
   each scene to one concept, roughly 150-300 lines. Recipes for ~12 patterns:
   `references/scene-recipes.md`. Factory contract, accent sync, raycasting, teardown:
   `references/threejs-scenes.md`.
6. **Wire each scene to its slide** (`data-scene`, controls, `refreshXxxUI()` fed by
   `setOnChange()`): `references/scene-wiring.md`.
7. **Demo simulator entries** in `demo.js` (optional): arrays of `{ say }` and
   `{ run, out, status }`, opened with `D`. Works for any CLI.
8. **Fullscreen toggle** on every scene slide: `references/fullscreen-scene-pattern.md`.
9. **Speaker guide**: `python3 scripts/extract-speaker-notes.py <deck-dir>` after any
   slide-content change.
10. **Done check**: open the deck in a browser and walk `references/qa-checklist.md`:
    every slide by arrow key, fullscreen on every scene, the `D` modal, distinct section
    colors, no console errors. A passing build proves nothing about the scenes. If the
    same item still fails after three rounds of fixes, stop and show the user what is
    broken.

## Available resources

- `assets/templates/index.html`: slide skeleton with UI frame, help, demo, notes, and
  overview overlays.
- `assets/templates/styles.css`: the design system and fullscreen overrides.
- `assets/templates/presentation.js`: slide controller, keyboard nav, build steps,
  per-deck wiring section.
- `assets/templates/scenes.js`: shared renderer, animation loop, scene registry, the two
  ambient scenes.
- `assets/templates/demo.js`: CLI / REPL playback simulator.
- `assets/examples/README.md`: example decks and how the patterns transfer to
  non-technical topics.
- `scripts/new-deck.sh`: scaffold a deck directory.
- `scripts/extract-speaker-notes.py`: generate `SPEAKER-GUIDE.md`.
- `scripts/discover-cluster.sh`: read-only kubectl data discovery.
- `references/design-system.md`: colors, typography, layout, components.
- `references/slide-types.md`: slide templates.
- `references/threejs-scenes.md`: scene factory contract and integration gotchas.
- `references/scene-recipes.md`: structural recipes for common scene patterns.
- `references/scene-wiring.md`: the slide, scene, and controller contract; build steps.
- `references/data-sources.md`: discovery patterns and freshness strategies.
- `references/fullscreen-scene-pattern.md`: toggle button and CSS overrides.
- `references/qa-checklist.md`: pre-talk verification list.

## Style choices

- Five bullets per slide at most; split beyond that.
- Visuals are Three.js, accent colors, and typography; no stock images, clip art, or
  emoji decoration.
- Dividers and big-statement slides stay still; not everything animates.
- The section accent carries through kicker text, progress bar, code-block borders, and
  the aurora gradient.
- Treat the templates as the source of truth: copy and extend rather than refactoring
  them speculatively.

## Gotchas

- **Scene-local vs world coordinates.** When a scene is offset (`scene.position.y = 3.5`),
  a target from `obj.getWorldPosition(wp)` needs `scene.worldToLocal(wp)` before a
  scene-local particle can aim at it, or particles miss by the offset and never arrive.
- **Fullscreen CSS needs `position: fixed` and grid `minmax(0, ...)`**, with `min-width:
  0; overflow: hidden` on grid children. `position: absolute` plus flex overflows the
  viewport on the right.
- **The canvas has `pointer-events: none`** so clicks reach the slides. Set it to `auto`
  only on slides that raycast, or nothing in the scene is clickable.
- **Call `scene.setColor(ACCENT[color])` on slide change**, or every aurora divider renders
  in the same color.
- **Build steps run before navigation**: `→` reveals the next bullet or highlights the
  next code line, and only advances once steps are exhausted. Track that in controller
  state, not in the scene.
- **Data discovery is read-only.** Whatever the source, run only reads while authoring;
  no apply, delete, `DROP`, or push.
- **Baked-in data leaks.** Keep credentials, internal hostnames, and real customer or
  employee names out of the deck unless they are already public.
