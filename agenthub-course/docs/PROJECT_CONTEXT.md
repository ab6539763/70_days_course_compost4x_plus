# AgentHub 项目上下文（唯一事实来源）

> 最后更新：Day 1（2026-07-21）  
> 维护规则：每天课程结束后同步更新，后续课件以此文件为准。

---

## 1. 项目概览

| 字段 | 值 |
|---|---|
| 项目代号 | AgentHub |
| 甲方 | 宏远制造集团（8000 人制造业） |
| 当前版本 | v0.0.1-day01（脚手架 + 欢迎脚本） |
| 课程阶段 | 第 1-14 天：Python 基础与数据处理脚本 |
| 技术栈（累计） | Python 3.10+ |

---

## 2. 目录结构（截至 Day 1）

```
agenthub-course/
├── PROGRESS.md
├── requirements.txt
├── docker-compose.yml
├── docs/
│   ├── PROJECT_CONTEXT.md   # 本文件
│   ├── GLOSSARY.md
│   ├── BACKLOG.md
│   ├── GIT_LOG.md
│   └── ADR.md
├── courseware/day01/ ... day70/
├── agenthub/
│   ├── backend/             # 空目录占位（第 23 天起填充）
│   ├── frontend/            # 空目录占位（第 15 天起填充）
│   ├── agents/              # 空目录占位（第 39 天起填充）
│   ├── rag/                 # 空目录占位（第 25 天起填充）
│   ├── tests/               # 空目录占位（第 23 天起填充）
│   ├── deploy/              # 空目录占位（第 51 天起填充）
│   └── scripts/
│       └── welcome.py       # Day 1：项目启动欢迎脚本
└── playground/day01/ ... day70/
```

---

## 3. 已有模块清单

| 模块 | 路径 | 状态 | 引入日 |
|---|---|---|---|
| 项目欢迎脚本 | `agenthub/scripts/welcome.py` | ✅ 已实现 | Day 1 |
| 后端 API | `agenthub/backend/` | 📁 占位 | 第 23 天 |
| 前端 Web | `agenthub/frontend/` | 📁 占位 | 第 15 天 |
| RAG 知识库 | `agenthub/rag/` | 📁 占位 | 第 25 天 |
| Agent 编排 | `agenthub/agents/` | 📁 占位 | 第 39 天 |

---

## 4. 接口清单

截至 Day 1：**无 HTTP 接口**（尚未引入 FastAPI）。

### 4.1 命令行脚本

| 脚本 | 调用方式 | 说明 |
|---|---|---|
| `welcome.py` | `python agenthub/scripts/welcome.py` | 打印 AgentHub 项目启动信息与宏远甲方介绍 |

---

## 5. 数据库表结构

截至 Day 1：**无数据库**（第 20 天起引入 SQLite）。

---

## 6. 环境变量（累计）

| 变量 | 默认值 | 引入日 | 说明 |
|---|---|---|---|
| （暂无） | — | — | Day 2 起引入 `MOCK_MODE` 等 |

---

## 7. 依赖版本（requirements.txt）

| 包名 | 版本 | 引入日 |
|---|---|---|
| python-dotenv | 1.0.1 | Day 1（占位，Day 2 实际使用） |

---

## 8. 业务数据（宏远制造集团）

Day 1 使用的静态演示数据（硬编码在脚本中）：

| 字段 | 示例值 |
|---|---|
| 公司名称 | 宏远制造集团 |
| 公司英文名 | Hongyuan Manufacturing Group |
| 员工规模 | 8000 |
| 总部城市 | 苏州 |
| 行业 | 智能制造 / 精密零部件 |
| 本期项目 | AgentHub 企业级 AI 平台（分期建设） |

---

## 9. 命名约定（自 Day 1 起生效）

- Python 文件：`snake_case.py`
- 函数名：`snake_case`
- 常量：`UPPER_SNAKE_CASE`
- 类名（第 6 天起）：`PascalCase`
- Git 分支：`feature/dayXX-简短描述`（课程模拟）/ `cursor/xxx-49e0`（仓库实际）
