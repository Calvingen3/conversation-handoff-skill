# Claude Adapter

## Install

If your Claude environment supports local skills, copy:

```text
skill/conversation-handoff/
```

into the local skills directory used by that environment.

If local skills are not supported, add `skill/conversation-handoff/SKILL.md` to the project instructions and keep the `references/` and `scripts/` files available in the project.

## Long-task Preflight

The skill can score health when it is invoked, but installing it alone may not make every long task trigger a health check. Add a lightweight global or project instruction if you want automatic checks before long tasks.

## Notes

- Treat `SKILL.md` as the entrypoint.
- Load `references/session-health.md` only when deciding whether to suggest a new conversation.
- Load `references/handoff-template.md` only when generating the handoff file.
- Run `scripts/check_handoff.py` when local command execution is available.
