# AgentHub 项目上下文（唯一事实来源）

> 最后更新：Day 3（2026-07-23）

---

## 1. 项目概览

| 字段 | 值 |
|---|---|
| 项目代号 | AgentHub |
| 甲方 | 宏远制造集团 |
| 当前版本 | v0.0.3-day03（产线日报 + text_format） |
| 技术栈（累计） | Python 3.10+、python-dotenv 1.0.1、venv |

---

## 2. 目录结构（截至 Day 3）

新增：

```
agenthub/common/text_format.py
agenthub/scripts/production_report.py
playground/day03/
tools/verify_day03.sh
```

---

## 3. 已有模块清单

| 模块 | 路径 | 状态 | 引入日 |
|---|---|---|---|
| 文本格式化 | `agenthub/common/text_format.py` | ✅ | Day 3 |
| 产线日报 | `agenthub/scripts/production_report.py` | ✅ | Day 3 |
| 全链路验证 Day3 | `tools/verify_day03.sh` | ✅ | Day 3 |
| 员工入职（f-string） | `employee_onboard.py` v0.0.3 | ✅ 升级 | Day 2→3 |

---

## 4. 命令行脚本

| 脚本 | 调用方式 | 说明 |
|---|---|---|
| `welcome.py` | `python3 agenthub/scripts/welcome.py` | Day 1 欢迎 |
| `show_config.py` | `python3 agenthub/scripts/show_config.py` | Day 2 配置 |
| `employee_onboard.py` | `python3 agenthub/scripts/employee_onboard.py` | Day 2/3 入职 v0.0.3 |
| `production_report.py` | `python3 agenthub/scripts/production_report.py` | Day 3 产线日报 |

---

## 5. Python API（agenthub.common）

| 函数 | 模块 | 说明 |
|---|---|---|
| `format_welcome_line` | text_format | 欢迎卡行 |
| `format_production_summary` | text_format | 产量摘要 |
| `format_compare_result` | text_format | 比较预判 |
| （Day 2 API 不变） | env_loader / input_helper | 见 Day 2 |

---

## 6. 环境变量（新增 Day 3）

| 变量 | 默认值 | 说明 |
|---|---|---|
| WORKSHOP_NAME | 第三生产车间 | 非 Mock 时车间名 |
| TODAY_COUNT | 150 | 今日产量 |
| YESTERDAY_COUNT | 142 | 昨日产量 |
| TARGET_COUNT | 160 | 日目标 |
| WORK_HOURS | 8 | 工作小时 |

---

## 7. 业务数据（第三生产车间 Mock）

| 字段 | 值 |
|---|---|
| 今日产量 | 150 |
| 昨日产量 | 142 |
| 增量 | 8 |
| 日目标 | 160 |
| 完成率 | 93.8% |
