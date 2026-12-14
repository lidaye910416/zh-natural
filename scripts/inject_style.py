#!/usr/bin/env python3
"""把中文文风规则注入上下文。

两个用法，共用同一份规则正文（output-styles/zh-natural.md）：

  --inject          UserPromptSubmit hook。每轮用户提交时注入一次。
                    output style 的正文只在会话启动时绑定一次，老进程补不上；
                    hook 每轮都触发，所以它是老会话和长驻进程唯一可靠的通道。

  --subagent        SubagentStart hook。把规则喂给子 agent
                    （output style 的正文只发主循环，子 agent 拿不到）。

  --print           只打印规则正文，供 --append-system-prompt-file 使用。
                    --bare 模式同时跳过 output style、hooks 和 CLAUDE.md，
                    只有 system prompt 追加这条路还能用。

什么都不传时按 --inject 走。
"""
from __future__ import annotations

import json
import os
import re
import sys

STYLE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "output-styles",
    "zh-natural.md",
)


def style_body() -> str:
    try:
        text = open(STYLE, encoding="utf-8").read()
    except OSError:
        return ""
    # 去掉 frontmatter，只留正文
    m = re.match(r"---\n.*?\n---\n", text, re.S)
    return (text[m.end():] if m else text).strip()


def main() -> None:
    mode = "inject"
    for arg in sys.argv[1:]:
        if arg in ("--inject", "--subagent", "--print"):
            mode = arg[2:]

    body = style_body()
    if not body:
        return

    if mode == "print":
        print(body)
        return

    event = "UserPromptSubmit" if mode == "inject" else "SubagentStart"
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": event,
            "additionalContext": body,
        }
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
