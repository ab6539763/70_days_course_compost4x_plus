# AgentHub 70 天课程进度追踪

> 最后更新：2026-07-21（Day 1 完成）

---

## 总体进度

| 指标 | 状态 |
|---|---|
| 已完成天数 | 1 / 70 |
| 当前平台版本 | v0.0.1-day01 |
| 下一阶段里程碑 | Day 14：命令行 AI 工单助手 v0.1 |

---

## Day 1：走进 Python 世界 —— 宏远 AgentHub 项目启动日

**完成日期**：2026-07-21  
**分支**：`feature/day01-python-init` / `cursor/day01-python-init-49e0`

### 产出清单

| 类别 | 文件/目录 | 状态 |
|---|---|---|
| 课件 | `courseware/day01/README.md` | ✅ |
| 作业 | `courseware/day01/homework.md` | ✅ |
| 作业答案 | `courseware/day01/homework_answer.md` | ✅ |
| 练习 | `playground/day01/01_hello_world.py` | ✅ |
| 练习 | `playground/day01/02_company_banner.py` | ✅ |
| 练习 | `playground/day01/03_employee_welcome.py` | ✅ |
| 平台 | `agenthub/scripts/welcome.py` | ✅ |
| 记忆文件 | `docs/PROJECT_CONTEXT.md` 等 5 个 | ✅ |
| 依赖 | `requirements.txt` | ✅ |
| 部署占位 | `docker-compose.yml` | ✅ |

### 自检清单

- [x] 课件 12 个章节齐全，字数达标（≥20000 字）
- [x] 所有代码块可按顺序复制执行（已实际运行验证）
- [x] pytest 全部通过（第 23 天起适用 — N/A）
- [x] 无任何省略、占位、TODO
- [x] 与昨天的类名/接口/文件路径完全一致（Day 1 无前置）
- [x] 4 个记忆文件已更新（+ ADR.md）
- [x] 作业与答案文件已生成且答案可运行

### 运行验证记录

```bash
cd agenthub-course
python3 playground/day01/01_hello_world.py      # OK
python3 playground/day01/02_company_banner.py     # OK
python3 playground/day01/03_employee_welcome.py # OK
python3 agenthub/scripts/welcome.py             # OK
```

### 备注

- Day 1 未引入 pytest、FastAPI、LLM API
- `python-dotenv` 在 requirements.txt 占位，Day 2 安装使用

---

## 待完成

- [ ] Day 2：变量、数据类型、input() 与虚拟环境
- [ ] Day 3-70：按课程大纲继续
