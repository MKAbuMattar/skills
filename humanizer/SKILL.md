---
name: humanizer
version: 1.2.0
description: |
  Edit or review prose to remove signs of AI-generated writing: inflated significance
  ('pivotal moment', 'evolving landscape'), promotional language ('nestled',
  'breathtaking'), superficial -ing analyses ('highlighting', 'underscoring'), vague
  attributions ('industry experts'), em-dash overuse, rule-of-three patterns, AI
  vocabulary ('delve', 'tapestry'), copula avoidance ('serves as'), negative
  parallelisms ('not just X, but Y'), filler, sycophancy ('Great question!'),
  and the rest of a 29-pattern catalog from Wikipedia's 'Signs of AI writing'. Use
  this skill whenever the user wants to humanize text or remove AI tells from an essay,
  article, blog post, README prose, email, or marketing copy, or says
  'humanize this', 'make this sound less AI', 'this reads like ChatGPT', 'remove the AI
  slop', 'does this sound like a person wrote it', or 'why does this read like an LLM'.
  Not for code comments, commit messages, logs, structured data, or short factual
  answers, and not for visual UI design (use ui-deslop).
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
metadata:
  author: MKAbuMattar
---

# Humanizer

Rewrite prose so it reads like a specific person wrote it: strip the 29 catalogued AI
tells, keep every fact, and leave a voice behind. Clean but voiceless text still reads
as generated, so removing patterns is half the job.

## Workflow

1. **Calibrate voice.** If the user gave a writing sample (inline, a file, or their own
   earlier messages), load `references/voice-calibration.md` first. The sample overrides
   the catalog.
2. **Mark the tells.** Load only the catalog files for categories you actually hit:
   - 1-6, content (significance, notability, -ing analyses, promotional, vague
     attributions, "Challenges" sections): `references/content-patterns.md`
   - 7-13, language (AI vocabulary, copula avoidance, negative parallelisms, rule of
     three, synonym cycling, false ranges, passive voice): `references/language-patterns.md`
   - 14-19, style (em-dash, boldface, inline-header lists, title case, emojis, curly
     quotes): `references/style-patterns.md`
   - 20-22, chatbot residue (collaboration artifacts, knowledge-cutoff disclaimers,
     sycophancy): `references/communication-patterns.md`
   - 23-29, filler and persuasion (filler, hedging, generic conclusions, hyphen pairs,
     authority tropes, signposting, fragmented headers): `references/filler-and-persuasion.md`
3. **Draft the rewrite.** Replace each tell with plain wording; default to is/are/has.
4. **Add voice** where the register allows it. Load `references/adding-soul.md` when the
   draft reads clean but flat.
5. **Audit once, then finalize.** Load `references/audit-loop.md`, ask "what makes this
   so obviously AI generated?", answer in specific bullets, and revise against them.

Output: draft, audit bullets, final. Add a change list only for a teaching pass.
`assets/examples/full-example.md` shows the whole loop end to end.

**Done when** the final keeps every fact, name, and number from the source, matches its
length and format, and a scan for the 29 tells finds nothing left except deliberate
uses that fit the writer's voice.

## Gotchas

- **Don't invent specifics to sound human.** Grounding vague claims is tempting, but a
  made-up study, named source, quote, or statistic is worse than the vagueness. If the
  source lacks the detail, simplify the sentence or ask. The worked example's draft
  makes this mistake and the audit catches it.
- **Don't swap within the same register.** "delve into" to "dive into", or "underscores"
  to "highlights", trades one tell for another.
- **Don't upgrade casual words.** "stuff" stays "stuff"; match the writer's level.
- **Em-dashes: cut the overuse, not every one.** Three in a paragraph is the tell. One
  emphatic dash is human, and stripping all of them reads robotic too.
- **Keep the shape.** A tweet stays a tweet; a five-paragraph essay does not come back as
  two, unless the user asked you to tighten.
- **Soul is not casual.** For someone else's formal, technical, or dry writing, add
  voice through specificity and rhythm, not your own opinions or asides.
- **An honest audit can come back short.** Name real remaining tells with the sentence
  they live in. If none remain, say so rather than manufacturing findings.
- **Hyphens and quotes depend on genre.** De-hyphenate only where a human in that genre
  would; straight quotes for Markdown, code, and web, curly is fine in print prose.
- **Sample beats catalog.** If the writer genuinely uses "however" or dashes a lot, keep
  them. Chatbot artifacts and copy-paste contamination go regardless.
- **Your own output follows the rules too.** No "Let's dive in" before the rewrite and no
  "Hope this helps!" after it.
