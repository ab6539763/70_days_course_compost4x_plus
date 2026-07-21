# AgentHub 模拟 Jira 看板

> 格式：Epic → Story → Task  
> 状态：To Do / In Progress / Done  
> 最后更新：Day 1

---

## Epic E-001: Python 基础与宏远数据处理脚本（第 1-14 天）

**目标**：为宏远制造集团交付命令行 AI 工单助手 v0.1  
**状态**：In Progress  
**迭代**：Sprint 1（Day 1-7）

---

### Story S-001: 项目启动与环境认知

| 字段 | 值 |
|---|---|
| Story 编号 | S-001 |
| 标题 | 宏远项目启动 —— Python 初体验 |
| 故事点 | 3 |
| 迭代 | Sprint 1 |
| 状态 | Done |
| 验收标准 | 1) 目录结构创建完成 2) 能运行 hello 脚本 3) welcome.py 输出正确 |

#### Task T-001-01: 创建 agenthub-course 目录脚手架

| 字段 | 值 |
|---|---|
| 状态 | Done |
| 负责人 | 讲师（按课件操作） |
| 描述 | 创建 courseware、agenthub、playground、docs 等目录 |

#### Task T-001-02: 编写 playground/day01 练习脚本

| 字段 | 值 |
|---|---|
| 状态 | Done |
| 描述 | hello_world、company_banner、employee_welcome 三个练习 |

#### Task T-001-03: 编写 agenthub/scripts/welcome.py

| 字段 | 值 |
|---|---|
| 状态 | Done |
| 描述 | AgentHub 项目启动欢迎脚本，输出宏远甲方信息 |

#### Task T-001-04: 初始化记忆文件与 PROGRESS.md

| 字段 | 值 |
|---|---|
| 状态 | Done |
| 描述 | PROJECT_CONTEXT、GLOSSARY、BACKLOG、GIT_LOG、ADR |

---

### Story S-002: Python 变量与输入输出

| 字段 | 值 |
|---|---|
| Story 编号 | S-002 |
| 标题 | 变量、类型、.env 与员工入职 v0.0.2 |
| 故事点 | 5 |
| 迭代 | Sprint 1 |
| 状态 | Done |
| 验收标准 | venv 可用；env_loader 可用；verify_day02.sh 8/8 通过 |

#### Task T-002-01 ~ T-002-05

| Task | 状态 | 描述 |
|---|---|---|
| T-002-01 虚拟环境与 pip | Done | .venv + python-dotenv |
| T-002-02 env_loader.py | Done | get_env / is_mock_mode |
| T-002-03 show_config.py | Done | 配置查看 |
| T-002-04 employee_onboard.py | Done | Mock + 交互入职 |
| T-002-05 verify_day02.sh | Done | 全链路 8 项检查 |

### Story S-003: f-string 与产线日报

| 字段 | 值 |
|---|---|
| Story 编号 | S-003 |
| 标题 | f-string、运算符与产线日报 v0.0.3 |
| 故事点 | 5 |
| 状态 | Done |
| 验收标准 | verify_day03.sh 10/10 |

### Story S-004: if 分支（Day 4 预告）

| 字段 | 值 |
|---|---|
| Story 编号 | S-004 |
| 状态 | To Do |

---

> 最后更新：Day 3

> 最后更新：Day 2

## Epic E-002: Web 对话平台（第 15-24 天）

**状态**：To Do

---

## Epic E-003: 企业知识库 RAG（第 25-38 天）

**状态**：To Do

---

## Epic E-004: 多 Agent 智能办公（第 39-50 天）

**状态**：To Do

---

## Epic E-005: 微调与容器化部署（第 51-57 天）

**状态**：To Do

---

## Epic E-006: 毕业设计（第 58-70 天）

**状态**：To Do
