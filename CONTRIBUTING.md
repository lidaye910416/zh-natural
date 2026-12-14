# 参与 zh-natural 开发

## 分支模型

```
feature/xxx  --PR-->  develop  --release PR-->  main
```

| 分支 | 作用 | 谁能推 |
| --- | --- | --- |
| `main` | 已发布的稳定版 | 只能通过 PR（保护规则禁止直推） |
| `develop` | 集成分支，功能分支合到这里 | 可以直推 |
| `feature/*` | 单个功能的开发 | 可以直推 |

日常流程：

1. 从 `develop` 开一个功能分支：`git checkout develop && git checkout -b feature/xxx`
2. 在功能分支上开发、提交
3. 开 PR 合回 `develop`
4. 要发版时，从 `develop` 开 PR 合回 `main`，并打 tag

`main` 的保护规则要求走 PR，但 `required_approving_review_count` 是 0——单人维护时自己开 PR 自己合就行，
GitHub 不把作者自己的 review 计入审批数，要求 1 个审批会直接把仓库卡死。

## 提交信息

用中文写清楚「为什么」，不写「做了什么」——diff 本身已经说了做了什么。

```
fix(inject): 主循环改走 UserPromptSubmit，长会话里规则不再被稀释

output style 的正文只在会话启动时绑定一次。实测跑到第 40 轮时，
模型开始重新出现破折号当语气词和固定尾巴——规则还在上下文里，但权重不够了。
每轮提交时补打一遍同一份正文，毛病扣分从 21.4 回到 8.7。
```

前缀按改动类型选：`feat` / `fix` / `docs` / `chore` / `refactor`。

## 本地验证

改完必须实际跑一遍，不能只看代码：

```bash
# 语法检查
python3 -m py_compile scripts/inject_style.py

# 三种模式各跑一遍，确认输出符合预期
python3 scripts/inject_style.py --print | head -3     # 纯正文
python3 scripts/inject_style.py --inject | python3 -m json.tool   # UserPromptSubmit 的 JSON
python3 scripts/inject_style.py --subagent | python3 -m json.tool  # SubagentStart 的 JSON

# 插件清单合法性
claude plugin validate --strict .
```

行为级验证要真的开一个新会话，确认：

- 状态栏区域的 output style 提示还在（说明 `outputStyle` 设对了）
- 子 agent 的 transcript 初始上下文里有规则正文（说明 SubagentStart hook 生效）
- 连续发几轮消息，每轮都还带着规则（说明 UserPromptSubmit hook 生效）

`--print` 模式输出的是纯正文、不是 JSON，别拿它去喂 `json.tool`。

## 改规则正文的注意事项

`output-styles/zh-natural.md` 是规则的**唯一真源**，脚本和 hook 都从它读正文。

- 改 frontmatter 会影响 output style 本身：`description` 是会话里显示的那行提示，
  `keep-coding-instructions: true` 决定规则是不是跟代码指令合并（改成 false 规则就管不到代码里的对话）。
- 改完必须重启 Claude Code 才生效。output style 的正文在会话启动时绑定一次就固定了。
- 加了新规则要在 CHANGELOG 里说明它对应哪一类实测毛病，别只写「优化文风」。
- 硬规则每条对应一类归类出来的毛病，加规则时保持这个对应关系，否则以后没人知道该不该删。

## 目录说明

本仓库的**根就是 zh-natural 插件**——`.claude-plugin/plugin.json` 在根下，
`hooks/`、`output-styles/`、`scripts/` 也都在根下。市场清单 `.claude-plugin/marketplace.json`
另有一份，声明这个市场里有哪些插件（本仓库只有一个，source 是 `./`）。
