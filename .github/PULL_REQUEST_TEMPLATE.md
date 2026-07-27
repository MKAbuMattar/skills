<!-- What does this change, and why? One or two lines. -->

## Summary

## Checklist

- [ ] `bash __SCRIPTS__/validate-all.sh` passes (every skill at 100%, every `.sh` parses)
- [ ] `uv run __SCRIPTS__/check-frontmatter.py` passes
- [ ] Loaded the skill in a real client and ran a real task — there is no build step, so this is the only test that means anything
- [ ] `SKILL.md` is under 200 lines; anything longer moved to `references/` **with an explicit load trigger**
- [ ] The `description` reads as a trigger (the phrasings a user types), not a summary
- [ ] New skill: scaffolded with `new-skill.sh`, `name` matches the directory, ships its own MIT `LICENSE`
- [ ] No org names, internal hostnames, absolute home paths, or real vendor stacks asserted as "ours"
- [ ] Third-party service dependency (if any) declared in `metadata.requirements`, with the real author kept in `metadata.author`
- [ ] Version bumped and `CHANGELOG.md` updated if content changed materially
- [ ] Conventional-commit messages, no `Co-Authored-By` / AI-assistant trailer
