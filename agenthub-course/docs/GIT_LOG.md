# 模拟 GitLab 提交与 MR 记录

---

## Day 3（2026-07-23）

### 分支

`feature/day03-fstring-operators` / `cursor/day03-fstring-operators-49e0`

### Commit

`feat(day03): f-string、运算符与产线日报 v0.0.3`

### MR

`feat(day03): Day 3 - f-string 与运算符`

**张工**：比较结果预埋 if，text_format 可复用。Approve ✅  
**陈强**：日报字段满足车间 KPI。Approve ✅

---

## Day 2（2026-07-22）

### 分支

```
feature/day02-variables-env
```

（仓库实际分支：`cursor/day02-variables-env-49e0`）

### Commit

```
feat(day02): 变量类型、.env 配置与员工入职脚本 v0.0.2
```

### MR 标题

`feat(day02): Day 2 - 变量、类型与 .env 配置`

### 评审意见

**张工**：env_loader 与 MOCK_MODE 符合 ADR-003；sys.path 引导为 Day 2 过渡方案。Approve ✅  
**刘芳**：入职脚本 Mock/交互双模式满足培训与现场录入。Approve ✅

---

## Day 1（2026-07-21）

### 分支

```
feature/day01-python-init
```

（仓库实际分支：`cursor/day01-python-init-49e0`）

### Commit 记录

| 顺序 | Commit Message | 说明 |
|---|---|---|
| 1 | `chore: initialize agenthub-course directory structure` | 创建目录脚手架与记忆文件 |
| 2 | `feat(day01): add playground exercises and welcome script` | Day 1 练习与 AgentHub 欢迎脚本 |
| 3 | `docs(day01): add day01 courseware, homework and progress` | 第 1 天完整课件与作业 |

### Merge Request

| 字段 | 值 |
|---|---|
| MR 标题 | `feat(day01): Day 1 - Python 初体验与项目脚手架` |
| 源分支 | `feature/day01-python-init` |
| 目标分支 | `main` |
| 状态 | 待评审 |

### 模拟评审意见

**Reviewer（张工 · 架构师）**：

> LGTM。目录结构与 ADR-001 一致。`welcome.py` 仅用 `print`，符合 Day 1 不超纲要求。建议 Day 2 把 `python-dotenv` 真正用起来。  
> **结论**：Approve ✅

**Reviewer（李经理 · 产品经理）**：

> 欢迎脚本里的宏远公司信息准确，可作为后续所有业务的统一背景。  
> **结论**：Approve ✅
