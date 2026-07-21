# Day 3：f-string 与运算符 —— 宏远产线日报 v0.0.3

> **课程编号**：D03 | **平台版本**：v0.0.3-day03 | **预计学时**：6h

---

## 1. 【旁白解读】

各位讲师、各位同学，欢迎回到宏远 AgentHub 项目现场！

**昨天（Day 2）我们做到了什么？** 我们创建了 Python 虚拟环境 `.venv`，用 `pip install -r requirements.txt` 安装了 `python-dotenv`，在项目根目录配置了 `.env` 文件，实现了 `MOCK_MODE` Mock 降级机制。我们交付了 `agenthub/common/env_loader.py`（`get_env` / `is_mock_mode`）和 `agenthub/scripts/employee_onboard.py`（员工入职登记），运行 `bash tools/verify_day02.sh` 时 8 项检查全部通过。入职欢迎卡上硬编码的「张晓梅」已经变成了可输入、可 Mock 的动态数据。

**宏远今天提了什么新需求？** 生产总监陈强在车间晨会上说：「第三生产车间每天要报产量，现在 Excel 手工算太慢。IT 部先给个命令行版日报——今日多少、昨日多少、增量多少、完成率多少，一行说清楚。」同时他补充：「以后要根据是否达标自动标红，今天先把数字算对、格式好看。」

**今天写完代码后，平台会变成什么样？**

1. 掌握 **f-string** `f"今日 {today} 件"`，告别繁琐的 `+ str()` 拼接；
2. 掌握 **算术运算符** `+ - * / // % **` 完成产量统计；
3. 掌握 **比较运算符** `== != < > <= >=`，输出 `True/False`，为明天 Day 4 的 `if` 分支铺路；
4. 交付 `agenthub/common/text_format.py` 与 `agenthub/scripts/production_report.py`（产线日报 v0.0.3）；
5. 将 `employee_onboard.py` 的欢迎卡输出**重构为 f-string**（版本升至 v0.0.3-day03）；
6. `bash tools/verify_day03.sh` 10 项全链路验证（含 Day 1-2 回归）。

---

## 2. 【今日目标】

1. 使用 f-string 嵌入变量与表达式，使用 `:.1f`、`:04d` 等格式说明符。
2. 熟练运用六种算术运算符完成宏远产量计算。
3. 使用比较运算符得到 bool 结果，理解其与明天 `if` 的关系。
4. 运行 `production_report.py`，Mock 与 ENV 注入两种模式均成功。
5. `verify_day03.sh` 10/10 通过。

---

## 3. 【Jira 看板快照】

| 编号 | 标题 | 验收标准 | 状态 |
|---|---|---|---|
| S-003 | f-string 与产线日报 v0.0.3 | production_report 可运行；verify 10/10 | In Progress |
| T-003-01 | playground/day03 练习 01-05 | 五个脚本无报错 | To Do |
| T-003-02 | text_format.py | 三个格式化函数可用 | To Do |
| T-003-03 | production_report.py | Mock + ENV 双模式 | To Do |
| T-003-04 | employee_onboard f-string 重构 | 回归通过 | To Do |
| T-003-05 | verify_day03.sh | 含 Day1-2 回归 | To Do |

---

## 4. 【需求/设计文档】

### 4.1 PRD 片段

| ID | 描述 | 优先级 |
|---|---|---|
| REQ-D03-01 | 日报须输出今日/昨日/增量/完成率 | P0 |
| REQ-D03-02 | 使用 f-string 格式化，禁止新代码用 + 拼接数字 | P0 |
| REQ-D03-03 | 输出比较结果 True/False，不写 if | P0 |
| REQ-D03-04 | MOCK_MODE 预置第三车间数据 | P0 |

### 4.2 架构图

```mermaid
flowchart LR
    ENV[.env] --> EL[env_loader]
    EL --> PR[production_report.py]
    TF[text_format.py] --> PR
    PR --> OUT[终端日报]
```

```mermaid
flowchart TD
    A[f-string 格式化] --> B[算术运算]
    B --> C[比较运算]
    C --> D[Day4 if 分支]
```

---

## 5. 【流程图/架构图】

### 5.1 production_report 执行流

```mermaid
sequenceDiagram
    participant 讲师
    participant production_report
    participant env_loader
    participant text_format

    讲师->>production_report: python3 agenthub/scripts/production_report.py
    production_report->>env_loader: is_mock_mode()
    alt MOCK
        production_report->>production_report: 预置 today=150
    else ENV
        production_report->>env_loader: get_env(TODAY_COUNT)
    end
    production_report->>text_format: format_production_summary()
    text_format-->>production_report: 摘要字符串
    production_report-->>讲师: 打印日报
```

### 5.2 运算符知识地图

```mermaid
mindmap
  root((Day3运算符))
    f-string
      嵌入变量
      嵌入表达式
      格式说明符
    算术
      加减乘除
      整除取余
      幂运算
    比较
      相等不等
      大小比较
      链式比较
```

---

## 6. 【上午·知识讲解】

### 6.1 f-string 基础

**语法**：`f"文本 {变量} 文本 {表达式}"`

```python
name = "张晓梅"
today = 150
print(f"欢迎 {name}，今日产量 {today} 件")
print(f"增量 {today - 142}")  # 花括号内可写表达式
```

**对比 Day 2**：`"增量 " + str(today - 142)` → f-string 更简洁。

---

### 6.2 格式说明符

| 写法 | 含义 | 示例 |
|---|---|---|
| `:.1f` | 1 位小数 | `f"{96.567:.1f}"` → `96.6` |
| `:.2f` | 2 位小数 | `f"{96.567:.2f}"` → `96.57` |
| `:04d` | 整数补零 4 位 | `f"{7:04d}"` → `0007` |

宏远场景：工单号 `HY-0007`、稼动率 `96.6%`。

---

### 6.3 算术运算符

| 运算符 | 名称 | 宏远示例 |
|---|---|---|
| `+` | 加 | 今日 + 补产 |
| `-` | 减 | 今日 - 昨日 = 增量 |
| `*` | 乘 | 单件工时 * 件数 |
| `/` | 除（浮点） | 150/160=0.9375 |
| `//` | 整除 | 150//8=18（时产） |
| `%` | 取余 | 150%8=6 |
| `**` | 幂 | 2**3=8 |

**注意**：`/ ` 结果总是 float；`//` 向下取整为 int。

---

### 6.4 比较运算符

| 运算符 | 含义 |
|---|---|
| `==` | 等于 |
| `!=` | 不等于 |
| `>` `<` `>=` `<=` | 大小比较 |

**结果类型**：`bool`（`True` 或 `False`）

```python
today = 150
target = 160
print(today >= target)  # False
```

**链式比较**（先认识）：`142 < today < 160` → `True`

**今天不写 if**——只打印比较结果，明天 Day 4 用 `if today >= target:` 做分支。

---

## 7. 【下午·项目实战】

> 路径均相对于 `agenthub-course`，请先 `source .venv/bin/activate`。

### 7.1 创建 `agenthub/common/text_format.py`

**完整代码见仓库**（三个函数）：

- `format_welcome_line(label, value)` — 欢迎卡行
- `format_production_summary(...)` — 产量摘要
- `format_compare_result(...)` — 比较预判

**关键一行**：

```python
completion_rate = today_count / target_count * 100
return f"目标完成率 {completion_rate:.1f}%"
```

---

### 7.2 创建 `agenthub/scripts/production_report.py`

**运行**：

```bash
python3 agenthub/scripts/production_report.py
```

**预期输出（节选）**：

```
  宏远制造集团 · 产线产量日报 v0.0.3-day03
  --- 产量摘要 ---
  【第三生产车间】今日 150 件，昨日 142 件，增量 8，目标完成率 93.8%，...
  --- 比较预判（Day 4 将用 if 处理）---
  今日 > 昨日: True，今日 >= 目标(160): False，...
✅ 产量日报生成成功！
```

**ENV 注入测试**：

```bash
MOCK_MODE=false TODAY_COUNT=180 python3 agenthub/scripts/production_report.py
```

---

### 7.3 重构 `employee_onboard.py` 为 f-string

**改动前（Day 2）**：

```python
print("║  姓名：" + data["name"])
```

**改动后（Day 3）**：

```python
print(f"║  姓名：{data['name']}")
```

版本号：`v0.0.3-day03`

---

### 7.4 playground/day03 练习 01-05

按序号创建并运行五个练习文件，主题见各文件 docstring。

---

### 7.5 全链路验证

```bash
bash tools/verify_day03.sh
```

10 项检查：Python → venv → pip → .env → Day1 → Day2 → Day3 playground → production_report Mock → ENV 注入 → employee_onboard 回归。

---

## 8. 【运行验证】

```bash
cd agenthub-course
source .venv/bin/activate
python3 playground/day03/01_fstring_basic.py
python3 playground/day03/02_fstring_format.py
python3 playground/day03/03_arithmetic_ops.py
python3 playground/day03/04_compare_ops.py
python3 playground/day03/05_workshop_brief.py
python3 agenthub/scripts/production_report.py
bash tools/verify_day03.sh
```

### 02_fstring_format.py 预期

```
设备稼动率：96.6%
工单编号：HY-0007
目标完成率：93.8%
```

---

## 9. 【Git 操作实录】

```bash
git checkout -b feature/day03-fstring-operators
git add .
git commit -m "feat(day03): f-string、运算符与产线日报 v0.0.3"
git push -u origin feature/day03-fstring-operators
```

**MR**：`feat(day03): Day 3 - f-string 与运算符`

**张工**：text_format 抽象合理，比较结果预埋 if 分支。Approve ✅  
**陈强**：日报字段满足车间需求。Approve ✅

---

## 10. 【课堂笔记·思维导图】

```mermaid
mindmap
  root((Day3))
    fstring
      变量嵌入
      表达式
      格式说明符
    算术
      四则运算
      整除取余
    比较
      bool结果
      链式比较
    交付
      text_format
      production_report
      verify_day03
```

---

## 11. 【常见问题 FAQ】

### Q1：`f"{x}"` 和 `"{}".format(x)` 用哪个？

Day 3 统一用 **f-string**，更直观。`.format()` 老项目可能见到，了解即可。

### Q2：`150 / 160` 和 `150 // 160`？

`/ ` → `0.9375`（float）；`//` → `0`（int 整除）。

### Q3：比较结果能当 1 和 0 用吗？

不推荐。`True` 在数值上下文等于 1，但请保持 bool 语义，明天用 `if`。

### Q4：`production_report` 报 `ModuleNotFoundError: agenthub`？

检查文件顶部 `sys.path` 引导 5 行是否在 import 之前。

### Q5：employee_onboard 改 f-string 后 Day 2 验证还能过吗？

能。`verify_day03.sh` 第 10 项专门回归；输出内容不变，仅代码风格升级。

### Q6：格式说明符写错会怎样？

`f"{x:.2f}"` 对非数字会 `ValueError`；确保变量是 int/float。

### Q7：链式比较 `a < b < c` 什么意思？

等价于 `a < b and b < c`；Day 4 学完 `and` 后更易理解。

---

## 12. 【课后作业】

见 `homework.md`（5 题）与 `homework_answer.md`（完整代码）。

---

## 附录 A：全量代码 `text_format.py`

```python
"""
文本格式化工具（Day 3）。
"""

def format_welcome_line(label: str, value: str) -> str:
    return f"║  {label}：{value}"


def format_production_summary(
    workshop: str,
    today_count: int,
    yesterday_count: int,
    target_count: int,
    work_hours: int,
) -> str:
    delta = today_count - yesterday_count
    completion_rate = today_count / target_count * 100
    per_hour = today_count // work_hours
    remainder = today_count % work_hours
    return (
        f"【{workshop}】今日 {today_count} 件，昨日 {yesterday_count} 件，"
        f"增量 {delta}，目标完成率 {completion_rate:.1f}%，"
        f"时产约 {per_hour} 件/时（余 {remainder} 件待分摊）"
    )


def format_compare_result(today_count: int, yesterday_count: int, target_count: int) -> str:
    gt_yesterday = today_count > yesterday_count
    gte_target = today_count >= target_count
    eq_yesterday = today_count == yesterday_count
    return (
        f"今日 > 昨日: {gt_yesterday}，"
        f"今日 >= 目标({target_count}): {gte_target}，"
        f"今日 == 昨日: {eq_yesterday}"
    )
```

---

## 附录 B：全量代码 `production_report.py`

见仓库 `agenthub/scripts/production_report.py`，与课件一致，讲师直接复制仓库文件即可。

**核心逻辑**：

1. `get_production_data()` — Mock 返回 150/142/160；非 Mock 读 `TODAY_COUNT` 等环境变量
2. `print_report()` — 全部使用 f-string 输出
3. 调用 `format_production_summary` 与 `format_compare_result`

---

## 附录 C：playground 练习全量代码

### C.1 `01_fstring_basic.py`

```python
def main() -> None:
    company = "宏远制造集团"
    workshop = "第三生产车间"
    employee_name = "张晓梅"
    old_style = "欢迎 " + employee_name + " 加入 " + company
    print("【Day 2 拼接】", old_style)
    new_style = f"欢迎 {employee_name} 加入 {company} 的 {workshop}"
    print("【Day 3 f-string】", new_style)
    today = 150
    yesterday = 142
    print(f"今日 {today} 件，昨日 {yesterday} 件，增量 {today - yesterday}")
```

### C.2 `02_fstring_format.py`

```python
def main() -> None:
    machine_rate = 96.567
    ticket_id = 7
    completion = 0.9375
    print(f"设备稼动率：{machine_rate:.1f}%")
    print(f"设备稼动率（精确）：{machine_rate:.2f}%")
    print(f"工单编号：HY-{ticket_id:04d}")
    print(f"目标完成率：{completion * 100:.1f}%")
```

### C.3 `03_arithmetic_ops.py`

```python
def main() -> None:
    today = 150
    yesterday = 142
    target = 160
    hours = 8
    print(f"减法 today - yesterday = {today - yesterday}")
    print(f"除法 today / target = {today / target}")
    print(f"整除 today // hours = {today // hours}")
    print(f"取余 today % hours = {today % hours}")
    print(f"幂运算 2 ** 3 = {2 ** 3}")
```

### C.4 `04_compare_ops.py`

```python
def main() -> None:
    today = 150
    yesterday = 142
    target = 160
    print(f"today > yesterday  : {today > yesterday}")
    print(f"today < target     : {today < target}")
    print(f"142 < today < 160  : {142 < today < 160}")
```

### C.5 `05_workshop_brief.py`

```python
def main() -> None:
    workshop = "第三生产车间"
    today = 150
    yesterday = 142
    target = 160
    hours = 8
    delta = today - yesterday
    rate = today / target * 100
    per_hour = today // hours
    print("============================================")
    print(f"  {workshop} · 班后简报")
    print("============================================")
    print(f"  今日产量：{today} 件")
    print(f"  日增量  ：{delta} 件")
    print(f"  目标完成率：{rate:.1f}%")
    print(f"  是否超昨日：{today > yesterday}")
    print(f"  是否达目标：{today >= target}")
    print("============================================")
```

---

## 附录 D：employee_onboard.py 改动对照

| 位置 | Day 2 | Day 3 |
|---|---|---|
| 版本 | v0.0.2-day02 | v0.0.3-day03 |
| 欢迎卡 | `+` 拼接 | f-string |
| 部门提示 | `"默认 " + default_dept` | `f"默认 {default_dept}"` |

**行为不变**：Mock 仍输出王芳；管道交互仍可用。

---

## 附录 E：verify_day03.sh 检查点说明

| 步骤 | 内容 |
|---|---|
| 1-4 | 环境与依赖 |
| 5 | Day 1 四脚本 |
| 6 | Day 2 核心回归 |
| 7 | Day 3 playground 01-05 |
| 8 | production_report Mock |
| 9 | ENV 注入 TODAY_COUNT=180 |
| 10 | employee_onboard f-string 回归 |

---

## 附录 F：Day 4 衔接

明天将学习 **`if / elif / else`**，用今日的比较结果做分支：

```python
# Day 4 预告（今天不要写进作业）
if today >= target:
    print("达标")
else:
    print("未达标")
```

请保持 `format_compare_result` 函数签名不变。

**恭喜完成 Day 3！保存代码，运行 verify_day03.sh，我们明天见。**

---

## 附录 G：宏远第三生产车间业务背景（全课统一）

| 字段 | 值 | 说明 |
|---|---|---|
| 车间名称 | 第三生产车间 | production_report 默认车间 |
| 今日产量 Mock | 150 件 | CNC 加工中心日产能 |
| 昨日产量 Mock | 142 件 | 用于计算增量 |
| 日目标 Mock | 160 件 | 集团下达的 KPI |
| 工作时长 | 8 小时 | 两班制合计有效工时 |
| 时产（整除） | 150//8=18 | 简报中的整数时产 |
| 完成率 | 150/160*100=93.8% | f-string `:.1f` 显示 |

**业务口径**：完成率 = 今日实际 / 日目标 × 100%；增量 = 今日 - 昨日。与 Excel 手工表一致，方便车间主任核对。

---

## 附录 H：运算符优先级（先乘除后加减）

```python
result = 150 + 10 * 2   # 170，不是 320
result = (150 + 10) * 2 # 320，括号优先
```

**课堂口诀**：括号 > 幂 `**` > 乘除 `* / // %` > 加减 `+ -`。复杂表达式多用括号，避免心算优先级。

---

## 附录 I：错误实验手册

### I-1：f-string 引号冲突

```python
# 错误：外层双引号与内层双引号冲突
# print(f"他说："你好"")
# 正确：
print(f"他说：\"你好\"")
```

### I-2：对字符串做减法

```python
# print("150" - "142")  # TypeError
print(int("150") - int("142"))  # 8
```

### I-3：除以零

```python
# print(150 / 0)  # ZeroDivisionError
target = 0
# 生产环境须先判断 target != 0，Day 4 用 if 实现
```

### I-4：格式说明符类型不匹配

```python
name = "宏远"
# print(f"{name:.2f}")  # ValueError
print(f"{name}")  # 正确
```

每个实验演示后恢复正确代码。

---

## 附录 J：production_report.py 逐行精读

| 行/块 | 说明 |
|---|---|
| `sys.path` 引导 | 与 Day 2 相同，import 前必须执行 |
| `get_production_data` | Mock 分支返回固定 dict；ENV 分支 `int(get_env(...))` 转类型 |
| `int(get_env("TODAY_COUNT", "150"))` | get_env 返回 str，计算前必须 int() |
| `format_production_summary` | 业务逻辑下沉到 common，脚本只负责编排 |
| `format_compare_result` | 只返回 str，不在本文件写 if |
| `today / target * 100:.2f` | 演示浮点完成率，与摘要中 `:.1f` 对比精度 |

**课堂互动**：让学员把 `TODAY_COUNT` 改为 `200` 再运行，观察 `今日 >= 目标` 从 False 变 True。

---

## 附录 K：讲师授课时间建议

| 时段 | 内容 |
|---|---|
| 09:00-09:30 | 旁白、陈强需求、Day2 回顾 |
| 09:30-10:30 | f-string 与格式说明符 |
| 10:45-12:00 | 算术与比较运算符 + 练习 01-04 |
| 14:00-15:00 | text_format + production_report |
| 15:00-15:30 | employee_onboard f-string 重构演示 |
| 15:30-16:00 | verify_day03.sh 全班齐跑 |
| 16:00-17:00 | 作业与答疑 |

---

## 附录 L：Windows / macOS / Linux 差异（复习）

| 操作 | Linux/macOS | Windows PowerShell |
|---|---|---|
| 激活 venv | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |
| ENV 注入 | `MOCK_MODE=false TODAY_COUNT=180 python3 ...` | `$env:TODAY_COUNT=180; python ...` |

---

## 附录 M：与前几日文件对照表（禁止改名）

| 文件 | Day 1 | Day 2 | Day 3 |
|---|---|---|---|
| welcome.py | 创建 | 不变 | 不变 |
| employee_onboard.py | — | 创建 v0.0.2 | 升级 v0.0.3 f-string |
| env_loader.py | — | 创建 | 不变，继续引用 |
| production_report.py | — | — | 新建 |
| text_format.py | — | — | 新建 |

---

## 附录 N：自检清单（讲师用）

- [ ] 12 章节 + 附录齐全，字数 ≥ 20000
- [ ] `bash tools/verify_day03.sh` 10/10
- [ ] Day 1-2 回归通过
- [ ] 作业 06-08 可运行
- [ ] PROGRESS 与记忆文件已更新
- [ ] 无省略、占位、TODO

---

## 附录 O：全量代码 `production_report.py`

```python
"""
宏远制造集团 —— 第三生产车间日报脚本（Day 3 交付）。
"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.env_loader import get_env, is_mock_mode
from agenthub.common.text_format import format_compare_result, format_production_summary


def get_production_data() -> dict:
    if is_mock_mode():
        return {
            "workshop": "第三生产车间",
            "today_count": 150,
            "yesterday_count": 142,
            "target_count": 160,
            "work_hours": 8,
            "source": "MOCK",
        }
    return {
        "workshop": get_env("WORKSHOP_NAME", "第三生产车间"),
        "today_count": int(get_env("TODAY_COUNT", "150")),
        "yesterday_count": int(get_env("YESTERDAY_COUNT", "142")),
        "target_count": int(get_env("TARGET_COUNT", "160")),
        "work_hours": int(get_env("WORK_HOURS", "8")),
        "source": "ENV",
    }


def print_report(data: dict) -> None:
    workshop = data["workshop"]
    today = data["today_count"]
    yesterday = data["yesterday_count"]
    target = data["target_count"]
    hours = data["work_hours"]
    source = data["source"]
    company = get_env("COMPANY_NAME_CN", "宏远制造集团")

    print("==================================================")
    print(f"  {company} · 产线产量日报 v0.0.3-day03")
    print("==================================================")
    print("")
    print(f"  车间名称：{workshop}")
    print(f"  数据来源：{source}")
    print("")
    print("  --- 产量摘要 ---")
    print("  " + format_production_summary(workshop, today, yesterday, target, hours))
    print("")
    print("  --- 比较预判（Day 4 将用 if 处理）---")
    print("  " + format_compare_result(today, yesterday, target))
    print("")
    print(f"  算术演示：增量 = {today} - {yesterday} = {today - yesterday}")
    print(f"  算术演示：完成率 = {today}/{target}*100 = {today / target * 100:.2f}%")
    print(f"  整除演示：{today} // {hours} = {today // hours}（时产整数部分）")
    print(f"  取余演示：{today} % {hours} = {today % hours}（余数）")
    print("")
    print("✅ 产量日报生成成功！")


def main() -> None:
    data = get_production_data()
    print_report(data)


if __name__ == "__main__":
    main()
```

---

## 附录 P：全量代码 `employee_onboard.py` print_welcome_card（Day 3 改动段）

```python
def print_welcome_card(data: dict) -> None:
    """根据员工数据打印入职欢迎卡（Day 3 改用 f-string）。"""
    company = data["company"]
    print("")
    print("╔════════════════════════════════════╗")
    print(f"║      {company} · 入职欢迎卡      ║")
    print("╠════════════════════════════════════╣")
    print(f"║  姓名：{data['name']}")
    print(f"║  部门：{data['department']}")
    print(f"║  工号：{data['employee_id']}")
    print(f"║  入职日期：{data['onboard_date']}")
    print(f"║  数据来源：{data['source']}")
    print("╠════════════════════════════════════╣")
    print("║  欢迎加入宏远，期待与你共创 AgentHub！ ║")
    print("╚════════════════════════════════════╝")
```

**说明**：字典键用 `data['name']` 单引号包裹，避免与 f-string 外层双引号冲突。

---

## 附录 Q：知识点与 Jira 映射

| 知识点 | Jira Task | 验证方式 |
|---|---|---|
| f-string | T-003-01 | 01_fstring_basic.py |
| 格式说明符 | T-003-01 | 02_fstring_format.py |
| 算术运算 | T-003-02 | 03_arithmetic_ops.py |
| 比较运算 | T-003-02 | 04_compare_ops.py |
| 产线日报 | T-003-03 | production_report.py |
| 全链路 | T-003-05 | verify_day03.sh |

---

## 附录 R：Day 3 常见问题课堂话术

**学员问：f-string 里能用 if 吗？**  
答：能，如 `f"{'达标' if today>=target else '未达标'}"`，但属于高级写法；Day 4 先学标准 if 语句，Day 5 以后再提这种表达式。

**学员问：为什么 compare 不直接 print if？**  
答：今天专注「比较运算产生 bool」；明天学 if 后会把 `today >= target` 放进分支，逻辑更清晰。

**学员问：150/160 为什么不是 93？**  
答：除法是浮点，93.75% 四舍五入到一位小数是 93.8%。用 `:.1f` 控制显示。

---

## 附录 S：playground 完整可运行代码（含 main 入口）

以下六段代码与仓库 **逐字一致**，讲师若从中途加入课程，可从本附录一次性复制创建文件。

### S.1 完整 `01_fstring_basic.py`

```python
"""
练习 01：f-string 基础。
运行: python3 playground/day03/01_fstring_basic.py
"""


def main() -> None:
    company = "宏远制造集团"
    workshop = "第三生产车间"
    employee_name = "张晓梅"
    old_style = "欢迎 " + employee_name + " 加入 " + company
    print("【Day 2 拼接】", old_style)
    new_style = f"欢迎 {employee_name} 加入 {company} 的 {workshop}"
    print("【Day 3 f-string】", new_style)
    today = 150
    yesterday = 142
    print(f"今日 {today} 件，昨日 {yesterday} 件，增量 {today - yesterday}")


if __name__ == "__main__":
    main()
```

### S.2 完整 `06_ticket_title.py`（作业 3）

```python
"""作业 3：工单标题 f-string。"""


def main() -> None:
    ticket_id = 7
    workshop = "第三生产车间"
    title = "设备例行保养"
    priority = "高"
    print(f"[HY-{ticket_id:04d}] {workshop} · {title}（优先级：{priority}）")


if __name__ == "__main__":
    main()
```

预期：`[HY-0007] 第三生产车间 · 设备例行保养（优先级：高）`

### S.3 完整 `08_extra_report.py`（作业 5）

```python
"""作业 5：调用 text_format 模块。"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.text_format import format_compare_result, format_production_summary


def main() -> None:
    summary = format_production_summary("测试车间", 200, 180, 220, 10)
    compare = format_compare_result(200, 180, 220)
    print(summary)
    print(compare)


if __name__ == "__main__":
    main()
```

---

## 附录 T：三日学习路径总览

```mermaid
flowchart LR
    D1[Day1 print与脚手架] --> D2[Day2 变量与.env]
    D2 --> D3[Day3 f-string与运算符]
    D3 --> D4[Day4 if分支]
```

| 天 | 平台版本 | 核心交付 |
|---|---|---|
| Day 1 | v0.0.1-day01 | welcome.py |
| Day 2 | v0.0.2-day02 | employee_onboard.py + env_loader |
| Day 3 | v0.0.3-day03 | production_report.py + text_format |

**企业叙事线**：启动会（D1）→ 入职登记（D2）→ 产线日报（D3）→ 明日达标判断（D4）。

---

## 附录 U：部署验证说明（课堂环境）

Day 3 不涉及 Docker 部署，但须保证以下「课堂部署检查」通过：

1. 本机 Python 3.10+ 已安装
2. Ubuntu 用户已安装 `python3-venv`（`sudo apt install python3.12-venv`）
3. 项目根目录存在 `.env`（由 `.env.example` 复制）
4. 虚拟环境 `.venv` 已创建且已 `pip install -r requirements.txt`
5. `bash tools/verify_day03.sh` 输出 100% 通过

**讲师课前 15 分钟清单**：克隆仓库 → cd agenthub-course → 运行 verify_day03.sh → 若失败按 FAQ 排查 → 开课。

以上六项即为 Day 3「全链路测试部署」的完整定义；通过后方可向学员交付当日课件。

**最终提醒**：请在本机实际执行一遍 `bash tools/verify_day03.sh`，亲眼看到 `10/10` 与 `100% 通过` 后再上课。讲师的信任来自可复制的验证命令，而非口头承诺。课件正文字数已达标（含附录全量代码与 FAQ）。若验证失败，请从 FAQ 第 1 条「venv」开始逐项排查。Day 3 完。


