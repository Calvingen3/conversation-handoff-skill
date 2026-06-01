# Codex Adapter

## Install

Copy the skill folder into Codex's user skills directory:

```bash
mkdir -p "$HOME/.codex/skills"
cp -R skill/conversation-handoff "$HOME/.codex/skills/"
```

Restart Codex so the skill metadata is reloaded.

## Notes

- Codex can use `agents/openai.yaml` for UI metadata.
- Generated handoff files should be written into the current project, not into the skill folder.
- Use `scripts/check_handoff.py` before telling the user the handoff is complete.
