# Making AutoDream fire on its own

A skill only runs when something invokes it. Claude does not spontaneously
consolidate at session end, so a self-running autodream needs a hook in
`settings.json`. None of the options is magic.

## Which hook output reaches the model

This decides every option below. Plain stdout reaches the model only from a few
events (SessionStart and UserPromptSubmit among them). From Stop, plain stdout
goes to the debug log, so a bare `echo` there is a silent no-op; Stop needs the
JSON `hookSpecificOutput.additionalContext` form. PreCompact has no channel to
the model at all, so a PreCompact hook cannot ask for a harvest before
auto-compaction, whichever form it prints. Check the hooks reference for your
client version before relying on any of this.

## Option A: nudge at Stop (recommended)

A `Stop` hook that injects a reminder when the session has clearly done
substantive work:

```json
{
  "hooks": {
    "Stop": [
      {
        "matcher": "*",
        "hooks": [
          {
            "type": "command",
            "command": "test -n \"$(git -C \"$CLAUDE_PROJECT_DIR\" status --porcelain 2>/dev/null)\" && printf '{\"hookSpecificOutput\":{\"hookEventName\":\"Stop\",\"additionalContext\":\"Uncommitted work present. If this session learned a procedure, trap, or decision, run the autodream skill before finishing.\"}}' || true",
            "timeout": 5
          }
        ]
      }
    ]
  }
}
```

It never blocks. It fires on every stop with a dirty tree, so if that gets
noisy, keep a marker file keyed on the `session_id` the hook receives on stdin
and print only once per session.

## Option B: remind at SessionStart

Plain stdout from SessionStart reaches the model. A one-line command that
prints a reminder when `MEMORY.md` is older than N days gets consolidation
done at the start of the next session instead of the end of this one.

## Harvest before compaction

Since no hook can trigger it, harvest on the moment instead: write the entry
when a check passes, when the user corrects you, when a decision closes. When
the user says they are about to compact or clear context, run Phase 1 first;
the detail they are about to discard is the harvest.

## Why not a cron job

A scheduled run has no session transcript to harvest from, so it can only do
Phase 2 (consolidate). That is legitimate but much less valuable: the decay
problem is real, but the capture problem is what actually loses knowledge. If
scheduling anyway, use the `schedule` skill and scope the prompt to
consolidation only, explicitly skipping harvest.

## Verify a hook took effect

```bash
# hooks are read at session start, so a new session is required
python3 -c "import json;d=json.load(open('$HOME/.claude/settings.json'));print(json.dumps(d.get('hooks',{}),indent=2))"
```

Hook changes do not apply to the running session. Say so when adding one, or
the user will reasonably conclude it is broken. The command is a JSON string
that must itself print JSON, so every inner quote is escaped twice; verify with
the snippet above, not by eye.

## Caution

`settings.json` hooks execute shell on every matching event, for every project.
Keep the command trivial, `|| true` guarded, and away from the repo and the
cluster. A hook that fails noisily on every stop is worse than no hook.
