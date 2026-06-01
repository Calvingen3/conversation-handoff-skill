# Conversation Handoff Skill

Conversation Handoff is a portable agent skill for moving long or context-heavy AI conversations into a fresh conversation without losing the essential state of the active workstream.

It is designed for agents that can read local Markdown instructions, including Codex, Claude, OpenClaw, Hermes, and similar coding or automation agents.

## What It Does

- Creates a workstream-isolated handoff file under `handoff/<workstream-slug>/`.
- Keeps the new conversation lightweight by separating `启动必读` from `按需参考`.
- Prevents unrelated workstreams from being mixed together.
- Produces a copy-ready first message for the new conversation.
- Includes a dependency-free validation script for generated handoff files.

## Repository Layout

```text
conversation-handoff-skill/
  skill/
    conversation-handoff/
      SKILL.md
      agents/
        openai.yaml
      references/
        handoff-template.md
        session-health.md
      scripts/
        check_handoff.py
  adapters/
    codex.md
    claude.md
    openclaw.md
    hermes.md
  README.md
  LICENSE
```

## Install

Copy `skill/conversation-handoff/` into the skills directory used by your agent.

For Codex:

```bash
mkdir -p "$HOME/.codex/skills"
cp -R skill/conversation-handoff "$HOME/.codex/skills/"
```

For other agents, see `adapters/`.

If your agent does not support a skills directory, attach or reference `skill/conversation-handoff/SKILL.md` as the instruction file, and let it load files under `references/` only when needed.

## Validate A Generated Handoff

```bash
python3 skill/conversation-handoff/scripts/check_handoff.py path/to/handoff.md
```

The checker reports missing sections, unreplaced template variables, risky secret patterns, and instructions that would cause the next agent to read unrelated handoff files.

## Core Rule

Do not make the new conversation read every file under `handoff/`, and do not default to the newest handoff. Always pass the exact handoff path for the target workstream.
