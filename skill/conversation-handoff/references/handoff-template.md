# Handoff Template

Use this template for every `conversation-handoff` output.

The handoff file must be written to:

```text
handoff/{{PRIMARY_ROLE_SLUG}}/{{DATE}}-{{PRIMARY_ROLE_SLUG}}-handoff.md
```

Do not combine unrelated roles. Do not tell the next conversation to read all files under `handoff/`. Do not tell the next conversation to choose a handoff by time.

Do not include secrets, `.env` values, tokens, cookies, private keys, or browser/session credentials.

## Template

````markdown
# Conversation Handoff

## Handoff Identity

- Primary role: {{PRIMARY_ROLE_SLUG}}
- Role description: {{ROLE_DESCRIPTION}}
- Source conversation: {{SOURCE_CONVERSATION_OR_UNKNOWN}}
- Target continuation: new conversation for {{PRIMARY_ROLE_SLUG}} only
- Project root: {{PROJECT_ROOT}}
- Created at: {{DATE}}
- Scope: {{ROLE_SCOPE}}
- Do not use for: {{DEVIATION_ROLES_OR_TOPICS}}

## 新对话使用方式

在同一个项目目录里新建目标 agent 对话，然后发送本文末尾的“建议新对话开场 Prompt”。

## 启动必读

### 主 role

{{PRIMARY_ROLE_SUMMARY}}

### 用户长期偏好

{{LONG_TERM_USER_PREFERENCES}}

### 常用路径、资料源和工具

{{COMMON_PATHS_SOURCES_AND_TOOLS}}

### 稳定工作流程

{{STABLE_WORKFLOWS}}

### 关键经验和避坑

{{KEY_LESSONS_AND_PITFALLS}}

### 当前任务状态

{{CURRENT_TASK_STATE}}

### 当前边界

{{CURRENT_BOUNDARIES}}

## 按需参考

### 经验卡片

{{EXPERIENCE_CARDS}}

### 已完成事项索引

{{COMPLETED_WORK_INDEX}}

### 资料源索引

{{SOURCE_INDEX}}

### 工具和环境状态

{{TOOL_AND_ENVIRONMENT_STATE}}

### 错误、卡点和解决办法

{{ERRORS_BLOCKERS_AND_FIXES}}

### 偏离项/不要带入

{{DEVIATIONS_DO_NOT_CARRY_OVER}}

### 未验证事项和风险

{{RISKS_AND_UNVERIFIED_ITEMS}}

## 建议新对话开场 Prompt

```text
请接手当前项目中的 {{PRIMARY_ROLE_SLUG}} role。

先读取这个文件：
handoff/{{PRIMARY_ROLE_SLUG}}/{{DATE}}-{{PRIMARY_ROLE_SLUG}}-handoff.md

只读取“启动必读”部分，不要默认展开“按需参考”。只有当任务需要查历史原因、旧错误、资料来源、工具状态或决策依据时，再读取“按需参考”。

本新对话只延续 {{PRIMARY_ROLE_SLUG}} 这个 primary role，不要读取 handoff/ 目录下其他 role 或 workstream 文件，也不要把偏离项混入本对话。
```
````

## Experience Card Format

Each experience card should use this shape:

```text
- 场景：...
  有效做法：...
  避坑：...
  相关路径/命令/资料源：...
  验证状态：已验证 / 部分验证 / 未验证 / 可能过期
```

## Length Rule

Keep `启动必读` focused. Target 1200-2200 Chinese characters. If it exceeds 2600 Chinese characters, move details to `按需参考`.

## Replacement Rule

Replace all `{{...}}` template variables before delivering a handoff file. If a value is unknown, write `未知` and briefly explain why.
