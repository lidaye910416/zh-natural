# zh-natural 修改说明

本文件记录 zh-natural 插件的版本变化。

插件版本：`0.2.0`　　日期：2026-12-14

---

## v0.2.0

### 一、这次做了什么

两件事：

1. **拆成独立仓库**。此前 zh-natural 挂在 `jasonlee-plugins` 市场里，跟 prompt-polish 共用一个仓库。市场名与插件 id 都变了，详见下面的「迁移」。
2. **加 `UserPromptSubmit` 注入**。规则正文原来只靠 output style 绑定一次，长会话里会被稀释。现在多一条每轮触发的注入通道，`inject_style.py` 也随之区分 `--inject` / `--subagent` / `--print` 三种模式。

### 二、迁移

市场名从 `jasonlee-plugins` 变成 `zh-natural`，插件 id 从 `zh-natural@jasonlee-plugins`
变成 `zh-natural@zh-natural`：

```bash
claude plugin uninstall zh-natural@jasonlee-plugins
claude plugin marketplace add lidaye910416/zh-natural
claude plugin install zh-natural@zh-natural
```

`~/.claude/settings.json` 里的 `outputStyle` 值不变（`zh-natural:zh-natural` 不含市场名）。

### 三、为什么拆

zh-natural 和 prompt-polish 没有代码关系。prompt-polish 把提示词改写成产物，
zh-natural 约束中文文风，运行时、用户场景、维护节奏全不重叠。挤在一个仓库里
只会让找代码的人多翻一层。

### 四、目录结构变了

插件根从 `plugins/zh-natural/` 挪到仓库根，`.claude-plugin/plugin.json`、
`hooks/`、`output-styles/`、`scripts/` 都直接放在仓库根下。

---

## v0.1.0

### 一、这次做了什么

首个版本。用 output style 约束 Claude Code 的中文文风。

### 二、实现上确认过的外部事实

- output style 是 Claude Code 2.1.337 里唯一同时进 system prompt、进 user turn、
  每轮还提醒一次的内置机制
- output style 的正文只发给主循环，Task / Workflow 起的子 agent 拿不到，得靠 hook 补

### 三、规则正文的依据

对 193 条真实中文回复归类后，最密的六类毛病是：破折号当语气词（44%）、过度结构化
（64%）、中文黑话（26%）、分号连用（24%）、固定尾巴（17%）、半角标点（17%）。

同类内容的平均毛病扣分从 301.9 降到 9.0。
