#!/usr/bin/env python3
"""Validate generated role-first conversation handoff Markdown files."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = [
    "# Conversation Handoff",
    "## Handoff Identity",
    "## 新对话使用方式",
    "## 启动必读",
    "### 主 role",
    "### 用户长期偏好",
    "### 常用路径、资料源和工具",
    "### 稳定工作流程",
    "### 关键经验和避坑",
    "### 当前任务状态",
    "### 当前边界",
    "## 按需参考",
    "### 经验卡片",
    "### 偏离项/不要带入",
    "## 建议新对话开场 Prompt",
]

REQUIRED_IDENTITY_MARKERS = [
    "- Primary role:",
    "- Role description:",
    "- Target continuation:",
    "- Do not use for:",
]

SECRET_PATTERNS = [
    r"(?i)\bapi[_-]?key\b\s*[:=]",
    r"(?i)\btokens?\b\s*[:=]",
    r"(?i)\bcookies?\b\s*[:=]",
    r"(?i)\bpassword\b\s*[:=]",
    r"(?i)\bprivate[ _-]?key\b\s*[:=]",
    r"(?i)\bsecret\b\s*[:=]",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    r"(?m)^\.env\b",
]

UNSAFE_INSTRUCTIONS = [
    r"(?i)read\s+all\s+.*handoff",
    r"(?i)summarize\s+all\s+.*handoff",
    r"(?i)(newest|latest|most recent)\s+handoff",
    r"读取\s*handoff/\s*目录下\s*所有",
    r"总结\s*handoff/\s*目录下\s*所有",
    r"最新\s*handoff",
]

CLAUSE_DELIMITERS = "。！？；;."

NEGATION_PREFIX_RE = re.compile(
    r"(?i)(?:^|\b)(?:do\s+not|don't|never|not|must\s+not)\b[^.\n。！？]{0,40}$"
    r"|(?:^|[。！？；;\s])(?:不要|不得|禁止|不能|请勿|不应)[^.\n。！？]{0,40}$"
)


def heading_level(heading: str) -> int:
    return len(heading) - len(heading.lstrip("#"))


def heading_match(text: str, heading: str, start: int = 0) -> re.Match[str] | None:
    pattern = re.compile(rf"^{re.escape(heading)}[ \t]*$", re.MULTILINE)
    return pattern.search(text, start)


def has_heading(text: str, heading: str) -> bool:
    return heading_match(text, heading) is not None


def section_after_heading(text: str, heading: str) -> str:
    match = heading_match(text, heading)
    if match is None:
        return ""

    level = heading_level(heading)
    next_heading = re.search(
        rf"^#{{1,{level}}}\s+.+[ \t]*$",
        text[match.end() :],
        re.MULTILINE,
    )
    if next_heading is None:
        return text[match.end() :]
    return text[match.end() : match.end() + next_heading.start()]


def line_is_negated_before_match(line: str, match_start: int) -> bool:
    prefix = line[:match_start]
    last_delimiter = max(prefix.rfind(delimiter) for delimiter in CLAUSE_DELIMITERS)
    clause_prefix = prefix[last_delimiter + 1 :]
    return NEGATION_PREFIX_RE.search(clause_prefix) is not None


def unsafe_instruction_found(text: str, pattern: str) -> bool:
    regex = re.compile(pattern)
    for line in text.splitlines():
        for match in regex.finditer(line):
            if not line_is_negated_before_match(line, match.start()):
                return True
    return False


def check(path: Path, max_startup_chars: int) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    for section in REQUIRED_SECTIONS:
        if not has_heading(text, section):
            errors.append(f"missing required section: {section}")

    for marker in REQUIRED_IDENTITY_MARKERS:
        if marker not in text:
            errors.append(f"missing handoff identity marker: {marker}")

    placeholders = sorted(set(re.findall(r"\{\{[^}]+\}\}", text)))
    if placeholders:
        errors.append("unreplaced template variables: " + ", ".join(placeholders))

    for pattern in SECRET_PATTERNS:
        if re.search(pattern, text):
            errors.append(f"possible secret pattern found: {pattern}")

    for pattern in UNSAFE_INSTRUCTIONS:
        if unsafe_instruction_found(text, pattern):
            errors.append(f"unsafe handoff instruction found: {pattern}")

    startup = section_after_heading(text, "## 启动必读").strip()
    if startup and len(startup) > max_startup_chars:
        errors.append(
            f"启动必读 is too long: {len(startup)} chars > {max_startup_chars}"
        )

    prompt = section_after_heading(text, "## 建议新对话开场 Prompt").strip()
    if not prompt:
        errors.append("new-conversation prompt must not be empty")
    if "只读取“启动必读”部分" not in prompt:
        errors.append("new-conversation prompt must tell the next agent to read 启动必读 first")
    if "primary role" not in prompt:
        errors.append("new-conversation prompt must explicitly mention primary role")
    if "不要读取 handoff/ 目录下其他 role" not in prompt:
        errors.append("new-conversation prompt must forbid reading other handoff roles")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("handoff_file", type=Path)
    parser.add_argument("--max-startup-chars", type=int, default=2600)
    args = parser.parse_args()

    if not args.handoff_file.is_file():
        print(f"ERROR: file not found: {args.handoff_file}", file=sys.stderr)
        return 2

    errors = check(args.handoff_file, args.max_startup_chars)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("PASS handoff validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
