# OpenClaw Adapter

## Install

If OpenClaw supports local skills, copy:

```text
skill/conversation-handoff/
```

into the configured local skills directory.

If it does not, attach or reference `skill/conversation-handoff/SKILL.md` as an instruction document, and keep `references/` available next to it.

## Long-task Preflight

The skill can score health when it is invoked, but installing it alone may not make every long task trigger a health check. Add a lightweight global or project instruction if you want automatic checks before long tasks.

## Notes

- Do not rely on `agents/openai.yaml`; it is OpenAI/Codex UI metadata.
- The portable contract is `SKILL.md`, `references/`, and `scripts/check_handoff.py`.
- Generated handoff files belong in the active project under `handoff/<primary-role-slug>/`.
