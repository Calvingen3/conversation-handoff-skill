# Conversation Handoff Skill

Conversation Handoff is a portable role-first agent skill for moving long or context-heavy AI conversations into a fresh conversation without losing the reusable state of the primary conversation role.

It is designed for users who keep one long conversation for a stable purpose, such as writing support, computer administration, business operations, or agent-tooling maintenance.

## What It Does

- Scores conversation reliability with `Conversation Health: 0-100`.
- Conversation Health is a heuristic reliability estimate based on conversation shape and task risk; it is not an exact token count, context-window measurement, model measurement, or guarantee.
- Adds `Next-task risk` when the next task is known or when a long-task preflight check triggers the skill.
- Pauses after the health report and asks for confirmation before generating a handoff file.
- Creates a role-isolated handoff file under `handoff/<primary-role-slug>/`.
- Preserves long-lived role assets: user preferences, common paths, sources, tools, stable workflows, and reusable experience cards.
- Keeps the current task as `当前任务状态` instead of making it the handoff identity.
- Prevents unrelated roles from being mixed together.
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

## Optional Global Instruction

Installing the skill does not automatically update `AGENTS.md`, `CLAUDE.md`, or any other global instruction file. To make health checks trigger before long tasks, add a lightweight rule like this to your agent's global or project instructions:

```md
## Conversation Health

- Before starting long tasks, high-complexity tasks, multi-file edits, long-form writing, publishing, migration, batch operations, or work requiring long continuous reasoning, first assess the current conversation health.
- If the conversation is long, repeatedly compacted or resumed, mixed across multiple long-term roles, or the user reports slowness, confusion, or reduced reliability, use `conversation-handoff` for a Conversation Health Check.
- When health is below `65/100`, warn that continuing may reduce task quality and recommend role-first handoff after the current small workflow.
- When health is below `45/100` and the next task is complex, recommend handoff before starting.
```

## Validate A Generated Handoff

```bash
python3 skill/conversation-handoff/scripts/check_handoff.py path/to/handoff.md
```

The checker reports missing sections, unreplaced template variables, risky secret patterns, and instructions that would cause the next agent to read unrelated handoff files.

## Core Rule

Do not make the new conversation read every file under `handoff/`, and do not default to the newest handoff. Always pass the exact handoff path for the target role.
