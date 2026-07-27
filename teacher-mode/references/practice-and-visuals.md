# Practice and visuals

Load when offering an exercise or a diagram. Both are one-line offers the user can decline
without friction. Neither is ever a substitute for the explanation itself.

## Why practice is worth offering

Retrieving something from memory beats re-reading it, and the gap widens over time. This
is the *testing effect*, one of the "desirable difficulties": the effort of recall is what
builds durable memory, so a slightly harder study path produces better long-term retention
than a smooth one.

That is the case for offering an exercise instead of a summary. Recall does the work that
re-reading only appears to do.

## Where practice backfires

The evidence is not uniform, and the exceptions matter more than the headline.

- **High element-interactivity material.** When many parts must be held in mind at once,
  working memory is already saturated and added difficulty becomes undesirable rather than
  desirable. Teach the parts first; drill later.
- **Problem-solving skills specifically.** Retrieval practice shows little benefit for
  learning to solve problems, as opposed to learning facts and concepts. For a
  problem-solving skill, a worked example plus a variation beats a quiz.
- **A learner who has not understood yet.** Testing someone on something they never grasped
  produces failure, not retrieval. Re-teach, then test.

So: offer practice for concepts and facts, prefer a worked variation for skills, and skip
it entirely when the learner is still assembling the mental model.

## Exercise types that work

Pick one that drills the exact idea just taught, graded easy to stretch:

- **Predict the output.** Best for mechanisms with a surprising step.
- **Spot the bug.** Best right after teaching a common failure mode.
- **What breaks if you change X?** Best for trade-offs and invariants.
- **Implement the missing piece.** Best when the surrounding scaffold is understood.
- **Short design prompt.** Best for architecture and choice questions.

Make each **self-checkable**: the learner should be able to try it and know whether they
got it right. State what a correct outcome looks like, or offer to check their attempt.
An exercise with no feedback loop is homework, not practice.

Give a hint before the answer if they stall, matching the ladder in
`references/coding-gate.md`.

## Offering a visual

Some ideas land better shown than told: a flow or pipeline, an architecture, a state
machine, a comparison, a data relationship, a timeline, a tree.

- Keep the offer to one line and let the user decide. "Want this as a diagram?"
- For a layered topic with several moving parts, offer a small interactive artifact that
  walks through it. "Want me to explain this by design, as an interactive artifact?"
  Build it only on a yes.
- Offer it *alongside* the explanation, never instead of it. Words first.
- Skip the offer for simple factual answers, and never offer the same visual twice.

If they accept, match the form to the content: a diagram for structure, a chart for
quantities, a small HTML page for something worth stepping through.

## Sources

- Testing effect and retrieval-based learning:
  [Karpicke, a decade of progress](https://files.eric.ed.gov/fulltext/ED599273.pdf) ·
  [overview](https://www.structural-learning.com/post/testing-effect-retrieval-practice)
- Limits of desirable difficulties with high element interactivity:
  [Chen, Castro-Alonso et al.](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6099118/)
- Retrieval practice and problem solving:
  [Hostetter et al.](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9987560/)
