# Handoff Template

Use this template for every `conversation-handoff` output.

The handoff file must be written to:

```text
handoff/{{WORKSTREAM_SLUG}}/{{DATE}}-{{WORKSTREAM_SLUG}}-handoff.md
```

Do not combine unrelated workstreams. Do not tell the next conversation to read all files under `handoff/`.

Do not include secrets, `.env` values, tokens, cookies, private keys, or browser/session credentials.

## Template

````markdown
# Conversation Handoff

## Handoff Identity

- Workstream: {{WORKSTREAM_SLUG}}
- Source conversation: {{SOURCE_CONVERSATION_OR_UNKNOWN}}
- Target continuation: new conversation for {{WORKSTREAM_SLUG}} only
- Project root: {{PROJECT_ROOT}}
- Created at: {{DATE}}
- Scope: {{WORKSTREAM_SCOPE}}
- Do not use for: {{UNRELATED_WORKSTREAMS}}

## 新对话使用方式

在同一个项目目录里新建目标 agent 对话，然后发送本文末尾的“建议新对话开场 Prompt”。

## 启动必读

### 当前目标

{{CURRENT_GOAL}}

### 当前进度

{{CURRENT_PROGRESS}}

### 下一步

{{NEXT_ACTION}}

### 必须知道的文件和路径

{{CRITICAL_FILES_AND_PATHS}}

### 用户关键偏好

{{USER_PREFERENCES}}

### 重要结论

{{CONFIRMED_DECISIONS}}

### 当前边界

{{BOUNDARIES}}

## 按需参考

### 旧会话信息

{{SOURCE_CONVERSATION_DETAILS}}

只写简短来源标识或必要背景，不粘贴长 raw chat logs。

### 已完成事项

{{COMPLETED_WORK}}

### 关键决策

{{DECISION_HISTORY}}

### 工具和环境状态

{{TOOL_AND_ENVIRONMENT_STATE}}

### 错误、卡点和解决办法

{{ERRORS_AND_FIXES}}

### 相关文件清单

{{RELATED_FILES}}

### 可检索关键词

{{SEARCH_KEYWORDS}}

### 不要带入的内容

{{DO_NOT_CARRY_OVER}}

### 未验证事项和风险

{{RISKS_AND_UNVERIFIED_ITEMS}}

## 建议新对话开场 Prompt

```text
请接手当前项目中的 {{WORKSTREAM_SLUG}} 工作流。

先读取这个文件：
handoff/{{WORKSTREAM_SLUG}}/{{DATE}}-{{WORKSTREAM_SLUG}}-handoff.md

只读取“启动必读”部分，不要默认展开“按需参考”。只有当任务需要查历史原因、旧错误、文件来源或决策依据时，再读取“按需参考”。

本新对话只延续 {{WORKSTREAM_SLUG}} 工作流，不要读取 handoff/ 目录下其他工作流文件，也不要把其他不相关任务上下文混入本对话。
```
````

## Length Rule

Keep `启动必读` focused. Target 800-1500 Chinese characters. If more context is useful but not required for the next first action, move it to `按需参考`.

## Replacement Rule

Replace all `{{...}}` template variables before delivering a handoff file. If a value is unknown, write `未知` and briefly explain why.
