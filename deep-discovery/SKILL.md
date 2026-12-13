---
name: deep-discovery
version: 1.1.0
description: |
  Stress-test an idea, design, architecture, plan, strategy, product, business idea,
  trading system, patch, or skill/plugin proposal with a 100-question self-interrogation,
  and hand back one synthesis: top issues, top strengths, recommended changes, an honest
  bottom line. Use whenever the user wants deep discovery, idea interrogation,
  hole-poking, pre-commitment review, a plan vetted, or a 100-question dive, with phrases
  like "poke holes in this", "stress test this design", "find the weaknesses", "is this
  idea any good", "before I commit, vet this", "what could go wrong", or "brainstorm this
  from scratch". The user gets a report, not a conversation. Not for a live
  one-question-at-a-time walk through a plan's decisions (use plan-interview), not for
  writing a site map or phased build plan (use information-architecture), and not for
  finding shallow modules and refactors in an existing codebase (use architecture-audit).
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

# Deep Discovery

Exhaustively explore a topic before anyone commits to it: 100 sequential questions, each
built on the previous answer, then a synthesis. The user sees the synthesis, not the
questions. Done means the deliverable below is filled in for the topic's domain, with every
claim traceable to something in the topic or flagged as an assumption.

## When to use

- Before committing to a design, architecture, plan, or migration.
- Before approving a non-trivial patch, branch, or pull request.
- Before launching a product, business plan, go-to-market motion, or pricing model.
- Before deploying a trading strategy or anything with money at risk.
- Before publishing a skill, plugin, MCP server, or agent integration.
- Debugging, when root causes need exhaustive exploration.

Skip it for trivial fixes, routine work, or anything whose answer fits in one sentence. Its
cost is justified by high-cost or hard-to-reverse decisions.

## Deliverable

```
Topic: [what we're exploring]
Mode: [evaluation | exploration | comparison]
Domain pattern: [software architecture | code review | skill/plugin creation | business/product | trading/financial | general]
Questions asked: 100

Top 10 critical issues found
Top 10 strengths
Recommended changes (with rationale)
Revised proposal (if the original needs significant changes)
Honest bottom line: one paragraph, no sugar-coating
```

Match the shape to the domain: a code review ends in an approve/request-changes verdict with
file references, a trading run in P&L and risk, a business run in a revised go-to-market and
existential risks. Each pattern file names its own deliverable.

## Workflow

1. **Preflight.** Identify the topic, the available context, the focus, and the starting
   point. If any is too ambiguous to interrogate usefully, ask at most three clarifying
   questions first.
2. **Pick the mode.** Evaluation: interrogate an existing proposal. Exploration: build
   toward a complete proposal from scratch. Comparison: a full pass per option (2-3), then
   compare.
3. **Pick the domain pattern.** Open `references/question-patterns.md` (the router), then
   load only the closest file:
   - System, API, data, infra design: `references/software-architecture.md`
   - Patch, branch, pull request: `references/code-review.md`
   - Agent skill, plugin, MCP server, integration: `references/skill-and-plugin-creation.md`
   - Business, product, go-to-market: `references/business-product.md`
   - Trading, financial, market strategy: `references/trading-financial.md`
   - Genuinely cross-domain: `references/general-pattern.md`
4. **Run the 100 questions** in your own reasoning or a scratch file; they are working
   material, not output. Q1 is "What is the goal, and how do we get there?" Each question
   follows from the previous answer, because a thread of answers is what reaches the
   non-obvious flaws a checklist misses.

   | Phase                      | Questions | Focus                                                    |
   | -------------------------- | --------- | -------------------------------------------------------- |
   | Foundation                 | Q1-Q10    | Goal, constraints, assumptions, what makes this unique   |
   | Mechanics                  | Q11-Q30   | How it works, components, data flow, dependencies        |
   | Stress testing             | Q31-Q50   | Edge cases, failure modes, what breaks first             |
   | Competitive / alternatives | Q51-Q65   | What exists, what's different, what's the real edge      |
   | Feasibility                | Q66-Q80   | Can this actually be built/done, what are the blockers   |
   | Refinement                 | Q81-Q90   | Improvements, optimizations, what was missed             |
   | Synthesis                  | Q91-Q100  | Final architecture, honest assessment, actionable output |

5. **Present the synthesis** in the deliverable shape. Show the raw Q&A only if asked.

`assets/examples/full-example.md` shows a complete run.

## Available resources

- `references/question-patterns.md`: domain router; read first.
- `references/software-architecture.md`: system, API, data, infra design.
- `references/code-review.md`: patch, branch, pull request review.
- `references/skill-and-plugin-creation.md`: agent skill, plugin, MCP server, integration.
- `references/business-product.md`: strategy, product, go-to-market, pricing.
- `references/trading-financial.md`: trading systems, financial strategies, market edges.
- `references/general-pattern.md`: fallback for genuinely cross-domain topics.
- `assets/examples/full-example.md`: worked run on a sample proposal.

## Gotchas

- **The value is past Q50.** A 30-question pass surfaces the obvious problems and is just a
  review. Run all 100 unless the user asks for a shorter run.
- **Follow the thread, and the pain.** If Q23 finds a flaw, Q24 explores it. Spend 3-5
  questions on each revealed problem; the first crack is usually the surface of a deeper one.
- **Revisit Q1-Q10 around Q50.** The early answers were guesses. Ask of each "is that
  actually true?" This is where most missed flaws are.
- **Go concrete.** "How much latency at 100x load?" beats "is latency a concern?" "What
  happens when the database is down?" beats "what if a dependency fails?"
- **A quiet Q50 means go more concrete, not invent a flaw.** If nothing is breaking, ask
  sharper questions. Never manufacture issues to fill the top-10; list fewer and say so.
- **Do not invent facts or constraints.** Unknowns go to preflight questions or are flagged
  as gaps in the synthesis.
- **Comparison mode is a full 100 per option,** not 50 each. Each option gets the full
  interrogation before the comparison.
- **Stop at Q100.** A run that wants to keep going had unfocused early questions; propose a
  fresh discovery on the new sub-topic instead.
- **General is for cross-domain topics, not indecision.** If two patterns fit, the router's
  disambiguation picks by deliverable.
- **Honest beats diplomatic.** A softened bottom line defeats the purpose of the run.
