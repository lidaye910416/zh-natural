# zh-natural

让 Claude Code 的中文回复更自然。

## 装上有什么变化

- **主循环**：每轮回复都受一份中文文风规则约束 —— 破折号限一处、分号不连用、加粗不超过两处、不挂「风险：无」那种尾巴、中文黑话换正常说法。
- **子 agent**：Task / Workflow 起的子 agent 同样收到这份规则（靠 SubagentStart hook 补齐，output style 的正文只发主循环）。

规则正文覆盖的毛病来自对 193 条真实中文回复的归类：破折号当语气词（44%）、过度结构化（64%）、中文黑话（26%）、分号连用（24%）、固定尾巴（17%）、半角标点（17%）。

## 安装

```bash
claude plugin marketplace add lidaye910416/zh-natural
claude plugin install zh-natural@zh-natural
```

再在 `~/.claude/settings.json` 里启用：

```json
{
  "outputStyle": "zh-natural:zh-natural",
  "language": "简体中文"
}
```

`outputStyle` 的值是 `<插件名>:<样式名>`，拆仓前后都是 `zh-natural:zh-natural`，不用改。

## 组成

| 文件 | 作用 |
| --- | --- |
| `output-styles/zh-natural.md` | 文风规则正文。4 个好句子做正例，10 条硬规则，一道发出去前的自查 |
| `hooks/hooks.json` | UserPromptSubmit 与 SubagentStart 两个 hook，把同一份规则喂给主循环和子 agent |
| `scripts/inject_style.py` | 读规则正文并以 `additionalContext` 形式输出。纯本地文本，不调模型 |

### 三个 hook 入口

| 入口 | 触发时机 | 解决什么 |
| --- | --- | --- |
| output style | 会话启动时绑定 | 主循环的规则正文。绑定一次就不再变 |
| `UserPromptSubmit` hook | 每轮用户提交 | 长会话里规则被稀释后的补打。老进程和常驻进程只有这条路能拿到规则 |
| `SubagentStart` hook | 子 agent 启动 | output style 的正文只发主循环，子 agent 拿不到 |

`inject_style.py` 支持三种模式：`--inject`（默认）、`--subagent`、`--print`（只打印正文，供 `--append-system-prompt-file` 用）。

## 已知边界

- `outputStyle` 只影响主循环。子 agent 靠 hook 补，但 hook 只在子 agent 启动那一刻注入一次。
- `--bare` 模式下 output style 不加载，规则完全失效。
- 规则是软约束。同一类毛病在同一个会话里仍可能出现，要看整体分布而不是单条。
- 规则只管「我跟你说的话」。commit message、代码注释、命令行、文件内容不受影响。

## 从旧市场迁移

2026-12-14 之前，zh-natural 挂在 `jasonlee-plugins` 市场里（和 prompt-polish 同一个市场）。拆成独立仓库后市场名变成 `zh-natural`，插件 id 也跟着变：

```bash
# 先卸载旧的，再装新的（顺序反了卸载会找不到）
claude plugin uninstall zh-natural@jasonlee-plugins
claude plugin marketplace add lidaye910416/zh-natural
claude plugin install zh-natural@zh-natural
```

`~/.claude/settings.json` 里的 `outputStyle` 值不用改（`zh-natural:zh-natural` 不含市场名）。

## 改规则

编辑 `output-styles/zh-natural.md` 即可，改完重启 Claude Code。

## 参与开发

分支模型是 `main` + `develop`：

```
feature/xxx  --PR-->  develop  --release PR-->  main
```

`main` 是已发布版本，只接受来自 `develop` 的 PR，禁止直推。提交规范、验证命令、
以及改规则正文时的注意事项，看 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可

[MIT](LICENSE)
