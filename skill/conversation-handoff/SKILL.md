---
name: conversation-handoff
description: Use when moving long, slow, repeatedly resumed, repeatedly compacted, or mixed-role agent conversations into a fresh conversation; when checking conversation health before a long task; or when the user asks for 整理交接, 交接文档, 上下文整理, 切新对话, 新会话, 续接新对话, 生成 handoff md, 生成上下文交接, or 把上下文带到新对话.
---

# Conversation Handoff

Use this skill to move from an overloaded conversation to a fresh agent conversation without losing the long-lived state of the primary conversation role.

## Core Rules

- Default to role-first handoff. Preserve the primary conversation role, not only the most recent task.
- Do not force a switch in the middle of an unfinished small workflow such as file editing, document generation, browser operation, data migration, or verification.
- Suggest handoff after a stage completes and before a new stage starts.
- If multiple candidate roles appear, ask the user to choose the primary role or merge candidates before generating the handoff.
- Treat the most recent task as `当前任务状态`, not as the handoff identity.
- Never default to reading or summarizing every file under `handoff/`.
- Never tell a future agent to choose a handoff by time. The new conversation must read the specific handoff path provided by the user.
- Do not write secrets into the handoff: passwords, API keys, tokens, cookies, `.env` values, private keys, or browser/session credentials.
- Preserve technical identifiers, commands, file names, paths, logs, and error text exactly.

## Conversation Health Check

Read `references/session-health.md` before generating a handoff or when the user asks whether the current conversation is too long, slow, confused, or risky.

Always output `Conversation Health: N/100` before a user-requested handoff. This score is a reliability risk estimate, not a token counter or exact model-performance measurement.

If the user has named the next task, or if a long-task preflight check triggered this skill, also output `Next-task risk: Low|Medium|High` with a short reason.

If the user did not name the next task, omit `Next-task risk`.

## Health Check Gate

Do not create the handoff file in the same response as the first health check.

After outputting `Conversation Health` and any applicable `Next-task risk`, stop and ask the user whether to continue:

```text
是否继续生成 role-first handoff？
```

Only continue to role selection and handoff generation after the user confirms. If the user only asked to check health, answer with the health report and do not proceed.

## Role Selection

1. Identify candidate long-term roles.
   - Use repeated task categories, recurring paths, recurring tools, recurring sources, stable user preferences, and reusable lessons.
   - Do not choose a role only because it was the most recent task.
2. If one role is clearly primary, proceed.
3. If multiple roles are plausible, ask the user to choose or merge roles:

```text
我识别到这个对话可能有几个候选长期用途：

1. computer-admin：管理电脑、安装/卸载软件、排查浏览器和远程控制问题
2. agent-tooling-maintainer：安装、审核、优化、发布 skills 和 agent 工作流
3. writing-assistant：文书、剧本、内容写作辅助

你希望这个 handoff 以哪个作为主 role？
也可以选择合并，例如把 1 和 2 合并成 `computer-and-agent-tooling-admin`。
其他未选内容我会放进“偏离项/不要带入”，不作为新对话主上下文。
```

4. Only merge roles after the user confirms the merge.
5. Put unselected roles under `偏离项/不要带入`; do not expand them as main context.

## Workflow

1. Run Conversation Health Check.
2. Stop and ask whether to continue with role-first handoff generation.
3. Continue only after the user confirms.
4. Identify or confirm the primary role.
5. Confirm the project root.
   - Default to the current working directory.
   - If the current directory is not the project root, infer the nearest practical project folder and mention the assumption.
6. Create the output directory:

```text
handoff/<primary-role-slug>/
```

7. Create the handoff file:

```text
handoff/<primary-role-slug>/YYYY-MM-DD-<primary-role-slug>-handoff.md
```

8. Use `references/handoff-template.md` as the required structure.
9. Keep `启动必读` focused on the primary role. Target 1200-2200 Chinese characters and keep detailed history under `按需参考`.
10. Include reusable `经验卡片`, not raw chat logs.
11. Include the exact copy-ready new-conversation prompt at the end.
12. Run `scripts/check_handoff.py <handoff-file>` when local command execution is available.
13. Final response must include:
   - the generated handoff file path
   - the Conversation Health score
   - `Next-task risk` only when applicable
   - the new-conversation first message in a fenced `text` block

## Required Handoff Contents

Always include:

- Handoff identity: primary role, role description, source conversation if known, target continuation, project root, creation date, scope, and `Do not use for`.
- Primary role responsibilities.
- User long-term preferences that affect this role.
- Common paths, sources, tools, repos, and local references used by this role.
- Stable workflows.
- Key lessons and pitfalls.
- Current task state.
- Experience cards.
- Deviation roles or topics that must not be carried into the next conversation.
- Risk and verification state.

Do not include:

- long raw chat logs
- temporary reasoning
- discarded approaches unless they prevent an obvious mistake
- secrets or private credentials
- unrelated roles as main context

## Portability

This skill is agent-neutral. `SKILL.md`, `references/`, and `scripts/` are the portable contract. Agent-specific metadata, if present, is optional.

Generated handoff files belong in the active project, not in the skill directory.

## Relationship To Global Instructions

This skill creates short-term role handoff files. It does not replace global instructions, long-term memory, or project knowledge bases.

Installing this skill does not automatically update global instruction files such as `AGENTS.md` or `CLAUDE.md`. To make long-task preflight health checks stable, add a lightweight trigger rule to the agent's global or project instructions.

If a user preference is broadly reusable, mention that it should be promoted to the agent's global instructions or memory, but do not edit those files unless the user explicitly asks.
