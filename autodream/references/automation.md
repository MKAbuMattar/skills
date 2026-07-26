# Making AutoDream fire on its own

A skill only runs when something invokes it. Claude does not spontaneously
consolidate at session end, so "self-improving" needs a hook in
`settings.json`. Two honest options, neither magic.

## Option A — remind at session end (recommended first)

A `SessionEnd` hook cannot make Claude do work, because the session is already
over. What it *can* do is leave a note that the next session will see, or write
a marker file. The practical version is a `Stop` hook that prints a nudge when a
session has clearly done substantive work.

```json
{
  "hooks": {
    "Stop": [
      {
        "matcher": "*",
        "hooks": [
          {
            "type": "command",
            "command": "test -n \"$(git -C \"$CLAUDE_PROJECT_DIR\" status --porcelain 2>/dev/null)\" && echo 'Uncommitted work present — consider /autodream to capture what was learned.' || true"
          }
        ]
      }
    ]
  }
}
```

This is advisory only. It costs nothing and never blocks.

## Option B — consolidate before compaction (the useful one)

`PreCompact` fires while the session is still live and the transcript is still
in context — the one moment where harvesting is genuinely possible without the
user asking. This is the closest thing to real AutoDream behaviour.

Emit `hookSpecificOutput.additionalContext` rather than a bare string. Plain
stdout is surfaced as a log line and does not reliably reach the model; the
JSON form is the documented channel for injecting context, so it is the one
that actually changes behaviour.

```json
{
  "hooks": {
    "PreCompact": [
      {
        "matcher": "auto",
        "hooks": [
          {
            "type": "command",
            "command": "echo \"{\\\"hookSpecificOutput\\\":{\\\"hookEventName\\\":\\\"PreCompact\\\",\\\"additionalContext\\\":\\\"Auto-compaction is about to discard transcript detail. Before it does, run the autodream skill to harvest procedures, traps, decisions and user corrections from this session into memory.\\\"}}\" || true",
            "timeout": 5
          }
        ]
      }
    ]
  }
}
```

Matching `auto` targets automatic compaction (the case where knowledge is
otherwise silently lost) rather than a manual `/compact`. The `|| true` keeps a
failed hook from ever blocking compaction, and `timeout: 5` bounds it.

The quadruple backslashes are not a typo: the command is a JSON string that
must itself produce JSON on stdout, so every inner quote is escaped twice.
Verify with the snippet at the end of this file rather than by eye.

## Why not a cron job

A scheduled run has no session transcript to harvest from, so it can only do
Phase 2 (consolidate). That is legitimate but much less valuable — the decay
problem is real, but the *capture* problem is what actually loses knowledge. If
scheduling anyway, use the `schedule` skill and scope the prompt to
consolidation only, explicitly skipping harvest.

## Verify a hook took effect

```bash
# hooks are read at session start — a new session is required
python3 -c "import json;d=json.load(open('$HOME/.claude/settings.json'));print(json.dumps(d.get('hooks',{}),indent=2))"
```

Hook changes do not apply to the running session. Say so when adding one, or the
user will reasonably conclude it is broken.

## Caution

`settings.json` hooks execute shell on every matching event, for every project.
Keep the command trivial, always `|| true`-guarded, and never let it touch the
repo or the cluster. A hook that fails noisily on every stop is worse than no
hook.
