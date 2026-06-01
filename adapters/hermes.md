# Hermes Adapter

## Install

If Hermes supports local skills, copy:

```text
skill/conversation-handoff/
```

into the Hermes local skills directory.

If local skills are not supported, use `skill/conversation-handoff/SKILL.md` as the instruction source and keep `references/` available for on-demand loading.

## Notes

- Keep handoff generation project-local.
- Do not read all `handoff/` files or default to the newest handoff.
- Validate generated handoff files with `scripts/check_handoff.py` when command execution is available.
