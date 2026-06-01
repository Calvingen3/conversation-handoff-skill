# Session Health Rules

Use this reference to decide whether to suggest a conversation handoff.

## Suggest Handoff

Suggest handoff after the current small workflow completes when one or more signals appear:

- The conversation spans multiple unrelated tasks or projects.
- The user says the conversation is slow, confused, not replying, or less reliable.
- The conversation has been compacted, summarized, or resumed many times.
- The agent needs repeated historical lookup before answering ordinary follow-up questions.
- A phase has ended and the next user action is a new phase.
- The current context includes multiple workstreams that should not share assumptions.

## Do Not Interrupt

Do not suggest handoff while:

- Editing or generating a file.
- Running or waiting for a command.
- Operating a browser or desktop app.
- Migrating, deleting, renaming, or copying files.
- The user is waiting for a direct answer to a narrow question.
- The task would lose quality if stopped mid-step.

Finish the small workflow, report the result, then suggest handoff.

## Workstream Identification

Pick a workstream slug from the active task, not from the whole project.

Good examples:

- `zhaojun-docs`
- `guanghua-safety-system`
- `family-photo-cleanup`
- `video-script-draft`
- `checkout-browser-debugging`

Bad examples:

- `project`
- `handoff`
- `latest`
- `misc`
- `all-context`

If two unrelated workstreams are present, ask which one to hand off first:

```text
这个项目里现在至少有两个工作流：`invoice-cleanup` 和 `website-debugging`。你要先为哪一个生成 handoff？
```

## Final Response Requirement

After creating the handoff file, always output:

1. The exact file path.
2. A copy-ready new-conversation first message.

Do not only say that the file was created.

## Safety Notes

- Do not read or summarize every file under `handoff/`.
- Do not use the newest handoff by default. Use only the specific handoff path provided by the user.
- If the user has not specified a handoff path or workstream, list available workstream folders and ask which one to continue.
