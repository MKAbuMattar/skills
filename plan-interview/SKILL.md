---
name: plan-interview
version: 1.1.0
description: |
  Interview the user one question at a time, branch by branch, until every open decision
  in their plan or design is resolved. Each question carries a recommended answer and a
  short why; anything the codebase can answer is read, not asked. Use whenever the user
  wants to talk a plan through before building, resolve open decisions, walk a design
  tree, or align on a spec, with phrases like "grill me on this", "interview me about
  this plan", "walk me through the decisions", "help me clarify this design", "what am I
  missing", or "ask me questions until it's clear". The user answers every question; the
  output is a resolved decision list. Not for a one-shot written stress-test report with
  no back-and-forth (use deep-discovery), not for producing a site map or phased task plan
  (use information-architecture), and not for reviewing an existing diff (use qa).
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Write
  - Grep
  - Glob
  - AskUserQuestion
metadata:
  author: MKAbuMattar
---

# Plan Interview

An interactive interview that resolves a plan's decisions one at a time. Every question comes
with your recommended answer and why, so the user reacts instead of designing from scratch.
Done means no open branches remain (or the user calls stop) and the user has confirmed the
summary of resolved decisions.

## When to use

- The user pasted a plan, design doc, RFC, or PR description and wants it resolved before
  implementation.
- "Grill me", "interview me", "walk me through this", "find the gaps in this plan".
- You are about to implement something non-trivial and the spec leaves obvious branches
  open (auth model, error semantics, rollout).

Skip it for trivial work where the answer is obvious.

## How this differs from deep-discovery

Deep-discovery is a self-dialogue: 100 internal questions, one written synthesis, no
round-trips. Plan-interview is live: one question, the user's answer, the next question. If
the user wants a report without being asked anything, that is deep-discovery.

## Workflow

The loop order matters: reading code before asking avoids wasted turns, and dependency order
keeps later questions from being invalidated by earlier answers.

1. **Read everything they gave you** (plan, doc, RFC, branch, prior conversation) and list
   every decision it answers and every one it leaves open, including ones it never mentions
   (error semantics, rollout, rollback, observability, auth boundaries).
2. **Build a decision tree**: open, resolved, blocked-by, and premises the user already
   stated. Load `references/decision-tree.md` for the format and update rules.
3. **Resolve what the code can answer.** Current behavior, schemas, versions, flags, and
   conventions come from reading, not asking. Load `references/codebase-first.md` for the
   ask-vs-read split.
4. **Ask the open question that unblocks the most.** One question per turn, in the shape
   below. Load `references/question-patterns.md` for question shapes and pushing back on
   vague answers.
5. **Update the tree after each answer.** Resolve it, unblock dependents, kill questions the
   answer made moot, add branches it revealed.
6. **Repeat until the tree is empty,** then print the summary and confirm it.

## Question shape

```
**Q[n]: <single question, framed as a choice or concrete decision>**

**My recommendation:** <concrete answer>

**Why:** <one or two sentences of rationale>

<optional: trade-off, alternative, or what this unblocks downstream>
```

When done:

```
**Plan resolved.** Open decisions: 0. Summary:
- <decision 1> -> <chosen answer>
- <decision 2> -> <chosen answer>
```

## Available resources

- `references/question-patterns.md`: good question shapes, the recommendation pattern,
  trade-off phrasing, pushing back on vague answers.
- `references/decision-tree.md`: tracking branches and dependencies, picking the next
  question, updating after an answer, what to do when the tree gets too big.
- `references/codebase-first.md`: "could the code answer this?" before asking.
- `assets/examples/full-example.md`: worked interview on a sample plan.

## Gotchas

- **One question per turn, even when three are related.** The first answer usually reshapes
  the other two, and a multi-question dump gets partial answers.
- **"It depends" is not a recommendation.** Pick one and justify it; the user can say no.
  If you cannot recommend, the question is too abstract; drill down until you can.
- **Read, then ask the choice.** "What's the error format?" wastes a turn the code could
  answer. "v2 routes use `{error: {code, message}}`; match it?" carries the reading in the
  premise.
- **Dependency order, not document order.** The artifact's order is rarely the order in
  which decisions block each other.
- **Never ask a question whose premise the last answer killed.** Update the tree first.
- **Vague answers are not resolved.** "Handle errors gracefully" needs a follow-up: "retry
  once and surface, or fail closed and alert?"
- **Do not re-ask resolved decisions or stated premises** in different words. Check the tree.
- **Over ~15 open decisions means the plan is too vague** for one session. Offer to resolve
  one branch first or split the interview.
- **"That's enough, let's build" is a stop.** Summarize what is resolved, flag what is still
  open, and exit without a "one more thing".
- **Stop when the tree is empty.** The goal is shared understanding, not question count.
- **No code while the interview is open.** The deliverable is a resolved plan, not a
  partial implementation.
