# AgentHub 70 天课程进度追踪

> 最后更新：2026-07-22（Day 2 完成）

---

## 总体进度

| 指标 | 状态 |
|---|---|
| 已完成天数 | 2 / 70 |
| 当前平台版本 | v0.0.2-day02 |
| 下一阶段里程碑 | Day 14：命令行 AI 工单助手 v0.1 |

---

## Day 2：变量、类型与配置 —— 员工入职系统 v0.0.2

**完成日期**：2026-07-22  
**分支**：`cursor/day02-variables-env-49e0`

### 产出清单

| 类别 | 文件 | 状态 |
|---|---|---|
| 课件 | `courseware/day02/README.md`（≥24000 字） | ✅ |
| 作业 | `homework.md` / `homework_answer.md` | ✅ |
| 公共模块 | `agenthub/common/env_loader.py` | ✅ |
| 公共模块 | `agenthub/common/input_helper.py` | ✅ |
| 平台脚本 | `show_config.py` / `employee_onboard.py` | ✅ |
| 练习 | `playground/day02/01-07` | ✅ |
| 验证 | `tools/verify_day02.sh` | ✅ |
| 配置 | `.env.example` / `.gitignore` | ✅ |

### 自检清单

- [x] 课件 12 章节齐全，字数达标（24083 字）
- [x] 所有代码可按顺序复制执行
- [x] `bash tools/verify_day02.sh` 8/8 通过
- [x] Day 1 四个脚本回归通过
- [x] 作业 05-07 实测通过
- [x] 无省略、占位、TODO
- [x] 与 Day 1 命名一致（welcome.py、COMPANY_NAME_CN 等）
- [x] 记忆文件已更新

### 全链路验证

```
bash tools/verify_day02.sh
✅ Day 2 全链路验证 100% 通过
```

---

## Day 1（摘要）

见历史记录。`welcome.py` 仍纯标准库，每日回归。

---

## 待完成

- [ ] Day 3：f-string 与运算符
- [ ] Day 4-70
