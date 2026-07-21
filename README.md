# AgentHub 70 天零基础大模型应用开发课程

企业项目驱动式课程仓库，同步构建 **AgentHub** 企业级 Agent 平台。

## 快速开始（Day 2）

```bash
cd agenthub-course
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # 首次需要
python3 agenthub/scripts/employee_onboard.py
bash tools/verify_day02.sh         # 全链路验证
```

## 目录结构

- `courseware/` — 70 天课件（`day01` … `day70`）
- `agenthub/` — AgentHub 平台主代码（随课程生长）
- `playground/` — 每日独立练习
- `docs/` — 项目记忆文件与 ADR

## 进度

见 [PROGRESS.md](agenthub-course/PROGRESS.md)（当前：**Day 2 / 70 完成**）

## 甲方背景

虚构客户「宏远制造集团」—— 8000 人制造业企业，分期采购 AgentHub 平台。
