---
name: conversation-handoff
description: Use when moving long, slow, repeatedly resumed, repeatedly compacted, or mixed-workstream agent conversations into a fresh conversation; when the user asks for 整理交接, 交接文档, 上下文整理, 切新对话, 新会话, 续接新对话, 生成 handoff md, 生成上下文交接, or 把上下文带到新对话.
---

# Conversation Handoff

Use this skill to move from an overloaded conversation to a fresh agent conversation without losing the essential state of the active workstream.

## Core Rules

- Do not force a switch in the middle of an unfinished small workflow such as file editing, document generation, browser operation, data migration, or verification.
- Suggest handoff after a stage completes and before a new stage starts.
- Generate one handoff per workstream. If the current conversation contains unrelated workstreams, create separate handoff files.
- Never default to reading or summarizing every file under `handoff/`.
- Never tell a future agent to use the newest handoff automatically. The new conversation must read the specific handoff path provided by the user.
- Do not write secrets into the handoff: passwords, API keys, tokens, cookies, `.env` values, private keys, or browser/session credentials.
- Preserve technical identifiers, commands, file names, paths, logs, and error text exactly.

## When To Suggest A New Conversation

Read `references/session-health.md` when deciding whether the conversation is too long or too mixed.

If the user did not explicitly ask for handoff, suggest it only after a small workflow is complete:

```text
这个对话已经比较长了。建议当前小流程结束后切新对话。我可以先生成一份 conversation handoff md，让新对话直接接上。
```

If the user says no or continues working in the current conversation, continue normally and do not repeatedly remind them.

## Workflow

1. Identify the current workstream.
   - Use the user's stated task name when available.
   - Otherwise derive a concise lowercase hyphen slug from the current task, for example `zhaojun-docs`, `family-photo-cleanup`, or `video-script-draft`.
   - If multiple unrelated workstreams are active, ask which one to hand off first.
2. Confirm the project root.
   - Default to the current working directory.
   - If the current directory is not the project root, infer the nearest practical project folder and mention the assumption.
3. Create the output directory:

```text
handoff/<workstream-slug>/
```

4. Create the handoff file:

```text
handoff/<workstream-slug>/YYYY-MM-DD-<workstream-slug>-handoff.md
```

5. Use `references/handoff-template.md` as the required structure.
6. Keep `启动必读` to 800-1500 Chinese characters when possible.
7. Put history, old errors, optional background, and long file lists under `按需参考`.
8. Include the exact copy-ready new-conversation prompt at the end.
9. Run `scripts/check_handoff.py <handoff-file>` when local command execution is available.
10. Final response must include:
   - the generated handoff file path
   - the new-conversation first message in a fenced `text` block

## Required Handoff Contents

Always include:

- Handoff identity: workstream, source conversation if known, target continuation, project root, creation date, scope, and `Do not use for`.
- Current goal and current progress.
- Next action.
- Critical files and paths.
- User preferences and long-lived rules that affect continuation.
- Confirmed decisions.
- Current boundaries and what must not be mixed in.
- Risk and verification state.

Do not include:

- long raw chat logs
- temporary reasoning
- discarded approaches unless they prevent an obvious mistake
- secrets or private credentials
- unrelated tasks from other workstreams

## Portability

This skill is agent-neutral. `SKILL.md`, `references/`, and `scripts/` are the portable contract. Agent-specific metadata, if present, is optional.

Generated handoff files belong in the active project, not in the skill directory.

## Relationship To Memory

This skill creates short-term handoff files. It does not replace global instructions, long-term memory, or project knowledge bases.

If a user preference is broadly reusable, mention that it should be promoted to the agent's global instructions or memory, but do not edit those files unless the user explicitly asks.
