# AgentHub 项目上下文（唯一事实来源）

> 最后更新：Day 2（2026-07-22）  
> 维护规则：每天课程结束后同步更新，后续课件以此文件为准。

---

## 1. 项目概览

| 字段 | 值 |
|---|---|
| 项目代号 | AgentHub |
| 甲方 | 宏远制造集团（8000 人制造业） |
| 当前版本 | v0.0.2-day02（配置模块 + 员工入职登记） |
| 课程阶段 | 第 1-14 天：Python 基础与数据处理脚本 |
| 技术栈（累计） | Python 3.10+、python-dotenv 1.0.1、venv |

---

## 2. 目录结构（截至 Day 2）

```
agenthub-course/
├── PROGRESS.md
├── requirements.txt
├── docker-compose.yml
├── .env.example
├── .gitignore
├── tools/
│   └── verify_day02.sh
├── docs/
├── courseware/day01/ ... day70/
├── agenthub/
│   ├── __init__.py
│   ├── common/
│   │   ├── __init__.py
│   │   ├── env_loader.py      # Day 2：.env 加载
│   │   ├── input_helper.py    # Day 2：safe_input
│   │   └── bootstrap.py       # Day 2：路径引导（备用）
│   ├── scripts/
│   │   ├── welcome.py         # Day 1
│   │   ├── show_config.py     # Day 2
│   │   └── employee_onboard.py # Day 2
│   ├── backend/               # 占位
│   ├── frontend/              # 占位
│   ├── agents/                # 占位
│   ├── rag/                   # 占位
│   ├── tests/                 # 占位
│   └── deploy/                # 占位
└── playground/day01/ ... day70/
```

---

## 3. 已有模块清单

| 模块 | 路径 | 状态 | 引入日 |
|---|---|---|---|
| 项目欢迎脚本 | `agenthub/scripts/welcome.py` | ✅ | Day 1 |
| 环境配置加载 | `agenthub/common/env_loader.py` | ✅ | Day 2 |
| 安全输入 | `agenthub/common/input_helper.py` | ✅ | Day 2 |
| 配置查看脚本 | `agenthub/scripts/show_config.py` | ✅ | Day 2 |
| 员工入职登记 | `agenthub/scripts/employee_onboard.py` | ✅ | Day 2 |
| 全链路验证 | `tools/verify_day02.sh` | ✅ | Day 2 |

---

## 4. 接口清单

### 4.1 命令行脚本

| 脚本 | 调用方式 | 说明 |
|---|---|---|
| `welcome.py` | `python3 agenthub/scripts/welcome.py` | Day 1 欢迎横幅（纯标准库） |
| `show_config.py` | `python3 agenthub/scripts/show_config.py` | 查看 .env 配置与 MOCK_MODE |
| `employee_onboard.py` | `python3 agenthub/scripts/employee_onboard.py` | 员工入职登记（Mock/交互） |

### 4.2 Python API（agenthub.common）

| 函数 | 模块 | 说明 |
|---|---|---|
| `get_project_root()` | env_loader | 返回 agenthub-course 根路径 |
| `load_project_env()` | env_loader | 加载 .env |
| `get_env(key, default)` | env_loader | 读取环境变量 |
| `is_mock_mode()` | env_loader | 判断是否 Mock 模式 |
| `safe_input(prompt, default)` | input_helper | 安全输入（支持管道） |

---

## 5. 数据库表结构

截至 Day 2：**无数据库**（第 20 天起引入 SQLite）。

---

## 6. 环境变量（累计）

| 变量 | 默认值 | 引入日 | 说明 |
|---|---|---|---|
| MOCK_MODE | true | Day 2 | Mock 降级，true 时用预置数据 |
| COMPANY_NAME_CN | 宏远制造集团 | Day 2 | 与 welcome.py 一致 |
| COMPANY_NAME_EN | Hongyuan Manufacturing Group | Day 2 | 公司英文名 |
| HEADQUARTERS | 苏州 | Day 2 | 总部城市 |
| DEFAULT_DEPARTMENT | 信息技术部 | Day 2 | 入职默认部门 |
| APP_ENV | development | Day 2 | 环境标识 |

---

## 7. 依赖版本（requirements.txt）

| 包名 | 版本 | 引入日 |
|---|---|---|
| python-dotenv | 1.0.1 | Day 1 占位，Day 2 使用 |

---

## 8. 业务数据（宏远制造集团）

| 字段 | 值 | 来源 |
|---|---|---|
| 公司名称 | 宏远制造集团 | .env / welcome.py |
| Mock 员工姓名 | 王芳 | employee_onboard.py |
| Mock 工号 | HY-2026-MOCK-001 | employee_onboard.py |

---

## 9. 命名约定

- Python 文件：`snake_case.py`
- 函数名：`snake_case`
- 常量：`UPPER_SNAKE_CASE`
- 环境变量：`UPPER_SNAKE_CASE`
- Git 分支：`feature/dayXX-描述` / `cursor/xxx-49e0`
