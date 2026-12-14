## 改了什么

## 为什么

## 怎么验证

- [ ] `python3 -m py_compile scripts/inject_style.py` 通过
- [ ] 三种模式（`--print` / `--inject` / `--subagent`）各跑过一遍，输出符合预期
- [ ] `claude plugin validate --strict .` 通过
- [ ] 开新会话确认 output style、子 agent 注入、每轮注入三条通道都生效

Closes #
