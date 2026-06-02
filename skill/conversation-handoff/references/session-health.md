# Session Health Rules

Use this reference to score whether the current conversation is reliable enough to continue, and whether a role-first handoff should happen before the next task.

## Output Format

Always output a health score before a user-requested handoff:

```text
Conversation Health: 58/100
状态：亚健康
建议：执行 role-first handoff
```

If the next task is known, or the check is triggered before a long task, also output:

```text
Next-task risk: High
原因：接下来是长链路/高复杂度任务，当前对话的角色混杂和历史压缩会增加误判成本。
```

If the user did not specify the next task, omit `Next-task risk`.

## Confirmation Gate

Health check is the first step. Handoff generation is a later step.

After outputting `Conversation Health` and any applicable `Next-task risk`, stop and ask the user whether to continue. Do not create the handoff file, choose the final primary role, or write files in the same response as the first health check.

Use a short confirmation prompt:

```text
是否继续生成 role-first handoff？
```

If the user says no, continue in the current conversation. If the user only asked for a health check, do not suggest that a file was created.

## Score Bands

- `80-100`: 健康。可以继续。
- `65-79`: 轻度衰减。小任务可以继续，大任务前建议评估。
- `45-64`: 亚健康。建议 handoff。
- `30-44`: 不健康。复杂任务前强烈建议 handoff。
- `0-29`: 高风险。不建议直接开始复杂任务。

## Observable Health Signals

Start from `100` and subtract only for visible signals:

- `-10`: Conversation is long enough that the agent must repeatedly summarize history before acting.
- `-15`: Conversation has been compacted, summarized, or resumed many times.
- `-20`: Multiple candidate long-term roles are mixed and the primary role is not obvious.
- `-15`: Ordinary follow-up questions require frequent lookup of early context.
- `-20`: The agent has recently misunderstood history, repeated already-confirmed questions, or carried the wrong task forward.
- `-20`: The user reports the conversation is slow, confused, not replying, or less reliable.
- `-10`: There are many old tool states, paths, or decisions that could be stale.

Clamp the final score to `0-100`.

## Task Sensitivity

When the next task is known, classify task sensitivity:

- `Low`: short answer, small clarification, one local check, or low-risk editing.
- `Medium`: moderate writing, targeted code change, multi-step troubleshooting, or a task relying on some earlier context.
- `High`: long task, multi-file modification, publish/deploy, migration, batch operation, long-form writing, complex design, or task relying heavily on early decisions, paths, sources, or tool states.

## Next-task Risk

Use health score and task sensitivity together:

- Health `80-100`: `Low`, unless task sensitivity is `High`, then `Medium`.
- Health `65-79`: `Low` for small tasks, `Medium` for medium tasks, `High` for high-sensitivity tasks.
- Health `45-64`: `Medium` for small tasks, `High` for medium or high-sensitivity tasks.
- Health `0-44`: `High` for any medium or high-sensitivity task.

## Suggest Handoff

Suggest handoff after the current small workflow completes when:

- Health is below `65/100`.
- Health is below `80/100` and the next task sensitivity is `High`.
- The user asks for handoff, context transfer, or a fresh conversation.
- The user reports slowness, confusion, repeated compaction, or unreliable replies.

When suggesting handoff, output the health report first and wait for confirmation before generating files.

## Do Not Interrupt

Do not suggest handoff while:

- Editing or generating a file.
- Running or waiting for a command.
- Operating a browser or desktop app.
- Migrating, deleting, renaming, or copying files.
- The user is waiting for a direct answer to a narrow question.
- The task would lose quality if stopped mid-step.

Finish the small workflow, report the result, then suggest handoff.

## Role Identification

Pick a primary role from the long-term purpose of the conversation, not from the most recent task.

Good role examples:

- `computer-admin`
- `writing-assistant`
- `agent-tooling-maintainer`
- `business-ops-helper`
- `browser-debugging-operator`

Bad role examples:

- `latest`
- `misc`
- `all-context`
- `last-task`
- `handoff`

If multiple candidate roles are present, ask which one should be primary, and allow the user to merge candidates.

## Final Response Requirement

After creating the handoff file, always output:

1. The exact file path.
2. The Conversation Health score.
3. `Next-task risk` only when applicable.
4. A copy-ready new-conversation first message.

Do not only say that the file was created.

## Safety Notes

- Do not read or summarize every file under `handoff/`.
- Do not choose a handoff by time. Use only the specific handoff path provided by the user.
- If the user has not specified a handoff path or primary role, list candidate roles and ask which one to continue or merge.
