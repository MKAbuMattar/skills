---
name: qa
version: 1.1.0
description: |
  Run an interactive QA session: the user describes bugs conversationally, you ask a few
  clarifying questions, read the codebase for domain language, decide whether to file one
  issue or break it down, and create durable, user-focused GitHub issues with
  `gh issue create`, free of internal file paths and line numbers. Use this skill whenever
  the user wants to do QA, report bugs, file issues, or walk through a list of problems,
  including phrases like "let's do a QA session", "I found a bug", "this is broken",
  "file this as an issue", "I have a few things to report", "this test is flaky", or
  "let's go through these one by one". Also use when the user is reviewing a deployed
  feature and wants defects tracked. Not for fixing the bug itself or writing test code.
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Write
  - Grep
  - Glob
  - Bash
  - Agent
  - AskUserQuestion
metadata:
  author: MKAbuMattar
  requirements: >-
    Requires `gh` CLI authenticated for the target repo.
---

# QA

Capture bugs into durable, user-focused GitHub issues, fast. The goal is an issue a
developer can read in 30 seconds, reproduce, and know when it is fixed. The skill captures
defects; it does not fix them.

## The session loop

Handle each issue as the user raises it and file as you go, so nothing is lost if the
session ends early.

1. **Listen, then clarify only what is missing.** Expected vs actual, steps to reproduce,
   consistent vs intermittent. Two or three short questions at most; if the report is
   already fileable, file it.
2. **Read the relevant area of the codebase for context**, not for a fix: the domain
   language (`UBIQUITOUS_LANGUAGE.md` if present), what the feature is meant to do, where
   the user-facing boundary is. A background search agent works well here if your client
   has one, so the conversation keeps moving.
3. **Decide single issue or breakdown.** Break down when the fix spans independent areas,
   different people could work on parts in parallel, or the user describes distinct
   failure modes. Keep one issue when every symptom comes from the same root behavior.
   When breaking down, prefer many thin issues, and create blockers first so
   `Blocked by #N` cites real numbers.
4. **File with `gh issue create --title "..." --body-file <filled.md>`**, filling
   `assets/templates/single-issue.template.md` or, per slice,
   `assets/templates/breakdown-subissue.template.md`. Don't ask for review first; the
   point of the session is speed.
5. **Print the URLs** with a one-line blocking summary, then ask "Next issue, or are we
   done?" Loop until done.

## Writing the issue

- **Lead with the end-to-end symptom**: what a user does and what they see. That is the
  check a fix will be judged against, so "What I expected" should be concrete enough to
  verify by running the steps.
- **Reproduction steps are required.** If you can't derive them, ask one targeted question.
- **Use the project's domain language.** "The sync service fails to apply the patch", not
  `applyPatch() throws on line 42`.

## Gotchas

- **No file paths, function names, or line numbers in issue bodies.** Issues outlive
  refactors; your codebase reading shapes the wording, it does not appear in the text.
- **Intermittent bugs need their conditions recorded**: how often, on what data or
  environment, since when. "Sometimes fails" with no conditions is unfileable.
- **A flaky test is a bug, not noise.** File it as a root-cause issue (what varies between
  passing and failing runs). Don't frame the fix as "add a retry" or "skip it"; if the
  reporter wants the test deleted, the issue records why.
- **A check the fix can edit is not a judge.** If the only evidence of the bug is a test,
  say what user-visible behavior the test stands for, so a fix that rewrites the test
  doesn't count as fixing the bug.
- **One separable problem per issue.** Mixed problems stall on whichever part is hardest.
- **Every `Blocked by` must reference a real issue number.**
- **Don't fix the bug.** If the user asks for a fix mid-session, finish filing, then treat
  the fix as separate work.
