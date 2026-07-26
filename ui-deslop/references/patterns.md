# Visual patterns — the 22 AI design tells

Full catalogue. Each entry: **the tells** (what to look for), **problem** (why it
reads as AI), **fix** (what to do instead). `SKILL.md` carries the one-line index;
this file carries the detail.


## 1. The Big Three Default Looks

**The tells:** Warm cream background (~#F4F1EA) + high-contrast serif + terracotta accent
(~#D97757). Or: near-black background + single acid-green/vermilion accent glowing on
dark cards. Or: broadsheet layout — hairline rules, zero border-radius, dense newspaper
columns. Adjacent defaults: shadcn-gray + Tailwind-blue, and permanent dark mode with
medium-grey body text plus all-caps section labels.

**Problem:** These clusters are what most current models reach for by default, regardless
of the brief. They're not wrong aesthetically, they're wrong because they're unconditional
— the same output would appear for a fintech app, a bakery site, and a developer tool.

**Fix:** Only use one of these if the brief actually calls for it. Otherwise derive the
palette and type from the subject's own world — its materials, its competitors, its
actual users — not from "what looks clean."

## 2. Violet/Purple Gradient Everything

**The tells:** `linear-gradient(135deg, #6366f1, #8b5cf6, #ec4899)` or similar indigo→purple→pink
sweeps on hero backgrounds, buttons, text (`background-clip: text`), and icon badges. Often
paired with a blurred glowing "orb" floating behind the hero copy. A specific lavender-purple
also leaks in from image-generation prompts.

**Problem:** This exact gradient family is the single most recognizable AI-generated-startup
tell in 2024–2026. It reads as "this product doesn't have an identity yet."

**Fix:** Pick a palette that argues for itself — 4–6 named hex values tied to the subject,
not a default indigo-to-pink sweep. If a gradient is genuinely right for this brief, make
it asymmetric, off-axis, or two colors instead of three, and justify why.

**Also hunt the glow, not just the gradient:** absolutely-positioned `rounded-full` divs
with `blur-2xl/3xl` and a translucent accent fill are the same tell wearing a different
hat — including the hover variant (`-inset-2 … blur-xl opacity-0 group-hover:opacity-100`)
that halos a card on hover.

## 3. Glassmorphism Overload

**The tells:** `backdrop-filter: blur()` + semi-transparent white/dark panels + thin white
border-on-border, stacked on every card, nav bar, and modal in the same design.

**Problem:** Frosted glass is a real technique that works as one signature move. Applied
to everything, it flattens hierarchy — nothing looks more important than anything else
because everything has the same translucent treatment.

**Fix:** Reserve glass for surfaces that genuinely float *over* content: modals, overlays,
a sticky bar, a floating popover, a floating action button. Everything static gets a solid
fill and a real border. A useful test: if the element never has content sliding beneath it,
it has no reason to be translucent.

## 4. Sparkle / Emoji Iconography

**The tells:** ✨ next to headlines, 🚀 for "launch" or "fast," 💡 for "ideas," a
generic sparkle/star SVG icon on "AI-powered" badges, checkmark ✅ bullet lists, emoji
used as sidebar/nav icons.

**Problem:** These are the visual equivalent of "delve" and "unlock the power of" —
they signal enthusiasm instead of communicating anything.

**Fix:** Cut them. If an icon is load-bearing (represents a real feature), use a
purpose-built icon from a real icon set, sized and weighted to match the type scale.
If it's decorative, delete it. (Emoji inside plain-text payloads — emails, logs, commit
messages — are not UI; leave those alone.)

## 5. Bento Grid by Default

**The tells:** A grid of 4–8 uneven rounded rectangles, each holding one feature icon,
one bold word, and one gray sentence, tiled to fill a section regardless of whether
those features have any actual relationship to each other.

**Problem:** Bento grids encode "here are some things" — they only carry information
when the size/position of each cell reflects real weight or grouping. Most AI-generated
ones are just a feature list wearing a grid costume.

**Fix:** Only use a bento layout if the sizing is doing real work (the biggest cell is
the actual flagship feature). Otherwise a plain list, a table, or a single-column
sequence is more honest — and question whether a grid is needed at all.

## 6. The Generic Feature Card × 3

**The tells:** Icon in a colored circle, bold three-word title, one gray sentence below it,
repeated exactly three times side-by-side ("Fast", "Secure", "Scalable" energy) with
identical card chrome (same radius, same shadow, same padding) each time. Often accompanied
by a numbered "1, 2, 3" step sequence and a stat-banner row.

**Problem:** Rule-of-three is as much a tell in layout as it is in writing. Three
identical cards signal "I needed to fill this section" rather than "these are the three
things that actually differentiate this product."

**Fix:** Let the number of items match the actual content — two if there are two real
differentiators, five if there are five. Vary emphasis: the most important one can be
bigger, first, or styled differently instead of matching its siblings exactly.

## 7. Shadow Stacking / Fake Depth

**The tells:** Every card has the same soft `box-shadow: 0 4px 20px rgba(0,0,0,0.1)`,
applied uniformly whether or not the element needs to look "raised." Buttons get a
shadow, cards get a shadow, even flat section dividers get a shadow. Sibling tell: a flat
1px gray border on literally every card. Or a large colored glow shadow
(`0 12px 32px <accent>/18%`) that turns depth into atmosphere.

**Problem:** Depth stops meaning anything when everything has it. It's decorative
padding for a design that hasn't decided what's actually elevated.

**Fix:** Reserve shadow for genuine z-axis relationships — a modal over a page, a
dropdown over a list. Flatten everything else. Prefer whitespace and background shift as
your primary separators; treat elevation as the last resort, not the first.

## 8. Centered-Everything Hero

**The tells:** Center-aligned eyebrow label → center-aligned H1 → center-aligned
subhead → center-aligned button row → center-aligned trio of logos, stacked vertically,
on every single page of the site including ones with asymmetric or data-heavy content.

**Problem:** Perfect center alignment is the layout equivalent of a monotone sentence
rhythm — safe, symmetric, and instantly recognizable as "I didn't make a layout decision,
I used the template's."

**Fix:** Let content asymmetry exist. A hero with a real screenshot, chart, or artifact
next to the copy (not below it, not centered under it) usually reads as more considered
than another stacked-and-centered block.

**Caveat:** a centered *title over a symmetric card grid* (an archive or listing page) is
coherent, not slop. Judge the hero, not every heading on the site. And if the only
available "artifact" is a decorative stock banner, an asymmetric layout just showcases
generic art — fix the asset or leave the layout alone.

## 9. Default Font Pairing

**The tells:** Inter, Geist, Poppins, Roboto, Montserrat, or DM Sans for everything
(headings and body, no contrast) — together these account for the overwhelming majority of
AI-generated frontend output. Or the inverse: an oversized "characterful" display serif
(Fraunces, Instrument Serif, Space Grotesk) paired with Inter on every unrelated project.
Micro-tell: exactly one italicized serif word dropped into an otherwise-sans hero headline.

**Problem:** Not a bad pairing in isolation — it's a bad pairing because it's the same
pairing every AI-generated site reaches for, independent of subject matter.

**Fix:** Pick a display face and body face deliberately chosen for this brief's
personality — a fintech dashboard and a bakery site should not converge on the same
two fonts. Set an actual type scale (×1.25 for apps, ×1.333 for editorial), body text
≥16px, and measure of 60–80 characters, with intentional weights and letter-spacing.

**Note:** one family used across headings and body with real *weight* contrast can be a
deliberate system, not a tell. The tell is the specific default family, not the count.

## 10. Rounded-Pill Everything / Radius Soup

**The tells:** `border-radius: 9999px` on every button, badge, input, and nav item,
with no flat-cornered elements anywhere to contrast against. The inverse failure is just
as common: six or seven radius values (`sm`, `md`, `lg`, `xl`, `2xl`, `3xl`, `full`)
scattered with no rule, including a lone pillowy `rounded-3xl` outlier.

**Problem:** Uniform maximum rounding removes a whole axis of hierarchy. Random variety
removes it too, and adds noise. Sharp vs. round can mean something — but only if the
mapping is consistent.

**Fix:** Define a radius axis and apply it: e.g. metadata labels square, actions pill,
surfaces one shared value. Two or three radii used *meaningfully* beats seven used at random.

## 11. The "Get Started" / "Powering the Future of X" Copy Loop

**The tells:** Hero headline structured as "The future of [category]" or "Powering
[abstract noun] for [audience]." Primary CTA always says "Get Started" or "Try it Free."
Section headers like "Why choose us" and "Everything you need."

**Problem:** This is the humanizer's territory bleeding into UI — inflated, vague copy
sits inside the slop layout and reinforces it. Words are design material; vague words
are a tell just like a vague layout.

**Fix:** Write the actual thing the product does, named the way its own users would
name it. CTA text should be the specific verb for the specific action ("Import your
CSV," not "Get Started").

## 12. Testimonial Carousel with 5 Stars

**The tells:** Auto-rotating carousel of 3 anonymous-feeling quote cards, each with a
circular headshot (often an obvious stock/AI-generated face), a name + "CEO, Company,"
and five gold stars, regardless of whether the product has real reviews yet.

**Problem:** Manufactured social proof is a content-slop pattern wearing a UI. If the
testimonials aren't real and sourced, the component itself is a tell.

**Fix:** If there's no real social proof yet, don't fake the component — cut the
section entirely rather than filling it with placeholder credibility.

## 13. Uniform Section Rhythm

**The tells:** Every section on the page is the same height, same padding, same
"eyebrow → heading → body → visual" internal structure, endlessly repeated down a
long scrolling page. Often punctuated by the *same* decorative divider between every
single section.

**Problem:** Same issue as uniform sentence length in writing — technically fine,
but it reads as assembled rather than composed. Nothing on the page tells the reader
what's actually important.

**Fix:** Vary section rhythm on purpose, and let the rhythm carry meaning: give the most
important section the most air, and the least important the least. Keep spacing ordered —
internal component spacing < between-component < between-section, on a consistent 8pt
grid. If sections already alternate background, repeated divider bars are redundant
ornament; delete them.

## 14. Hover-Lift and Hover-Scale on Cards

**The tells:** Every card does `transform: translateY(-2px…-8px)` and/or `scale(1.02…1.15)`
on hover, usually with a shadow that inflates at the same time (`shadow-lg` →
`shadow-2xl`), plus a nested icon that scales independently. Images inside cards get
`hover:scale-[1.03]`.

**Problem:** This is the default "make it feel interactive" reflex. When every card lifts,
tilts, zooms, and glows, none of it communicates anything — and a whole grid of them
shimmers as the cursor crosses the page. It also fights reduced-motion preferences and
causes layout shimmer on nested transforms.

**Fix:** Pick one restrained hover cue and use it consistently — a border-color change, a
background tint, or an underline. Keep transforms for elements where motion carries meaning
(a draggable item, a dismissible toast). If you keep motion, respect
`prefers-reduced-motion` and don't stack a lift *and* a scale *and* a shadow on the same
element.

## 15. The Colored One-Sided Border Stripe

**The tells:** A 3–4px colored (usually purple, blue, or gradient) stripe on the left edge
of a card, callout, or list item — `border-left: 4px solid <accent>` — while the other
three sides have no border or a hairline.

**Problem:** Independently identified as one of the most reliable AI-generated tells. It's
a stand-in for hierarchy: the stripe implies "this is important" without the layout doing
any actual work.

**Fix:** Either commit to a full border, or drop the border and signal importance with
type weight, size, background, or position. If a left rule genuinely fits the design
language (an editorial pull-quote, a blame/diff gutter), keep it as a deliberate,
*singular* device — not on every callout variant.

**Before cutting, re-read GUARDRAILS:** one-sided borders are also how dividers, heading
underlines, timeline spines, keycap edges, active-state indicators, and CSS triangles are
built. The tell is specifically *a colored stripe on a box*.

## 16. The Universal Fade-Up Entrance

**The tells:** `opacity: 0` + `translateY(16–24px)` + `ease-in-out`, applied on scroll or
load to every section, card, and heading, often with a staggered `animation-delay`. It
appears in the large majority of AI-generated landing pages.

**Problem:** It's the motion equivalent of Inter — the statistically safest choice, applied
unconditionally. Everything arrives the same way, so the arrival means nothing, and long
pages turn into a conveyor belt.

**Fix:** Animate deliberately and sparingly: one hero element, or nothing. If content is
already visible on load, it does not need to fade in. Match easing to intent (fast-out for
dismissal, gentle-in for arrival) rather than `ease-in-out` everywhere, and always provide
a `prefers-reduced-motion` path.

## 17. The Eyebrow Chip Above Every Heading

**The tells:** A small pill/badge sitting directly above the H1 or every section H2 —
uppercase, letter-spaced, often with a tiny generic icon — reading things like
"Portfolio & Showcase", "About Me", "Our Features", "Latest Resources". The badge is
positioned immediately above the heading it duplicates.

**Problem:** It's a label that labels a label. The heading below it already says what the
section is, so the chip adds chrome and a second competing typographic voice without
adding information.

**Fix:** Delete it where it merely restates the heading. Keep it only where it carries
information the heading doesn't (a status, a count, a category, a version). If you keep
one, make it a single consistent device site-wide rather than a per-section variant.

## 18. Token / Variant Soup

**The tells:** One conceptual component implemented as five near-identical class strings
that differ only in arbitrary values — `border-accent/10`, `/15`, `/20`, `/30` — or
`px-4 py-1.5` in one place and `px-3 py-1` in another for the same label. Ad-hoc
one-off hex values living beside design tokens.

**Problem:** This is the visual equivalent of inconsistent sentence rhythm: nothing is
*wrong*, but the surface reads as assembled by many hands (or none). It also makes any
future restyle a search-and-replace archaeology project.

**Fix:** Collapse duplicates to one definition per component and reference tokens, not
literals. Count your distinct values for a given property; if there are more than three
without a reason, you have soup. Sweep every instance — a half-migrated token is worse
than the original inconsistency.

## 19. Untouched Component-Library Defaults

**The tells:** `rounded-2xl shadow-lg p-6` cards straight from shadcn/ui, a rounded Lucide
icon centered above every heading, default `Card`/`Badge`/`Button` chrome with no
adjustment, default Tailwind palette names (`blue-500`, `gray-100`) rather than semantic
tokens.

**Problem:** Component libraries are excellent starting points and terrible identities.
Their defaults are explicitly designed to be copy-pasted — which is exactly why AI reaches
for them, and exactly why they read as anonymous.

**Fix:** Keep the library's behavior and accessibility; replace its skin. Set your own
radius, spacing, border, and color decisions at the theme layer so every component inherits
your identity instead of the library's.

## 20. Placeholder Content Shipped In Place

**The tells:** Lorem ipsum in a testimonial, "Marvin McKinney / Web Designer" style faker
names, stock avatar files, `image.png` placeholders, sections toggled off with
`enable: false` but still wired into the page.

**Problem:** Fake content is slop even when it's invisible: it bloats the codebase, gets
indexed if the flag flips, and signals that the section exists to fill a template rather
than to say something.

**Fix:** Delete the placeholder *and* its wiring (component, data file, schema, types) —
not just the flag. If the section will matter later, it can be re-added when there is real
content for it.

## 21. Accessibility Left On The Floor

**The tells:** Grey-on-grey body text in dark themes failing contrast; text laid directly
over busy images with no overlay; hover-only affordances with no focus state; motion with
no `prefers-reduced-motion` path; icon-only buttons with no accessible name.

**Problem:** Generated UIs optimize for the screenshot, and contrast/focus/motion
preferences don't show up in a screenshot. It's the most common way "it looked great"
becomes "it's unusable."

**Fix:** Check contrast numerically (APCA: `Lc` ≥75 body text, ≥45 large/bold, ≥30 non-text
UI; or WCAG AA as a floor). Give every interactive element a visible focus style. Add a
semi-transparent scrim behind text over imagery. Never rely on hover alone.

## 22. Palette Sprawl / No Color Discipline

**The tells:** Five or more hues in play; a third accent introduced for one component's
state; pure `#ffffff` and `#000000` backgrounds; semantic colors (success green, error red)
colliding with brand accents that use the same hue.

**Problem:** Without a budget, every new component invents a color, and the palette stops
being an identity.

**Fix:** Cap it: roughly 3 hues, distributed ~60% dominant / 30% neutral / 10% accent.
Tint your neutrals instead of using pure black/white. If a semantic color already owns a
hue (green = correct), don't spend the brand accent on the same signal — resolve the
collision deliberately.

