# Day 1：走进 Python 世界 —— 宏远 AgentHub 项目启动日

> **课程编号**：D01  
> **所属阶段**：第 1-14 天 · Python 基础  
> **预计学时**：6 小时（上午 3h 理论 + 下午 3h 实战）  
> **甲方背景**：宏远制造集团首期采购 AgentHub 平台，今日召开项目启动会

---

## 1. 【旁白解读】

各位讲师、各位同学，大家好！欢迎来到《零基础大模型应用开发》70 天训练营。我是本课程的「旁白导师」，接下来每一天我都会以企业项目真实节奏，带大家从零开始，最终交付一套可运行、可测试、可部署的 **AgentHub 企业级 Agent 平台**。

今天是 **Day 1**，是一切故事的起点。此时此刻，我们虚拟的甲方——**宏远制造集团**——刚刚在苏州总部召开了 AgentHub 项目启动会。这家拥有 8000 名员工的精密零部件制造企业，正面临数字化转型压力：工单堆积、知识散落在 PDF 里、客服重复回答同样的问题。集团 CIO 在启动会上说了一句话：「我们不需要一堆 PPT，我们需要能跑起来的系统。」

因此，这 70 天不是传统的「语法课」，而是一场 **真实企业项目交付之旅**。你们每一天写的代码，都会进入同一个仓库 `agenthub-course`，平台会随课程「生长」。今天结束时，你们将完成三件事：

第一，在工作区建立完整的项目目录脚手架，这是未来 69 天所有代码的「家」；  
第二，写出并运行人生第一个 Python 程序，在终端看到 `Hello, World!` 与宏远公司横幅；  
第三，交付 AgentHub 平台的第一个正式脚本 `agenthub/scripts/welcome.py`，模拟企业项目「首个可运行交付物」。

昨天我们还没有任何代码——因为课程今天才开始。但从明天（Day 2）起，每一天的旁白都会准确衔接前一天的文件名、类名与接口。今天你们只需要记住：**项目根目录叫 `agenthub-course`，甲方叫宏远制造集团，平台代号叫 AgentHub**。

请学员们打开终端，深呼吸，我们要像第一天入职的工程师一样：克隆仓库、建目录、写第一行代码、提交第一个 Git commit。所有命令和代码都可直接复制执行，无需自行填空。

---

## 2. 【今日目标】

完成今天的学习后，你将能够：

1. **说出** Python 解释器与 `.py` 源文件的关系，并在本机用 `python3 --version` 验证环境。
2. **创建** `agenthub-course` 完整目录结构（含 `courseware`、`agenthub`、`playground`、`docs`）。
3. **使用** `print()`、注释、单/双/三引号字符串、`\n` 与 `\t` 输出格式化文本。
4. **编写并运行** 3 个练习脚本 + 1 个 AgentHub 正式欢迎脚本，终端输出与课件预期一致。
5. **完成** 模拟 Git 提交流程，理解企业「分支 → commit → MR」的基本动作。
6. **独立完成** 5 道课后作业（含 2 道编码题），巩固今日语法。

---

## 3. 【Jira 看板快照】

### Sprint 1 · Day 1 当日任务

| 编号 | 类型 | 标题 | 验收标准 | 状态 |
|---|---|---|---|---|
| S-001 | Story | 宏远项目启动 — Python 初体验 | 目录就绪；脚本可运行；文档登记 | In Progress |
| T-001-01 | Task | 创建 agenthub-course 目录脚手架 | `tree` 可见 4 大顶层目录 | To Do → 今日完成 |
| T-001-02 | Task | playground/day01 三个练习脚本 | 三个 `.py` 均无报错运行 | To Do → 今日完成 |
| T-001-03 | Task | agenthub/scripts/welcome.py | 输出横幅 + 甲方信息 + 路线预告 | To Do → 今日完成 |
| T-001-04 | Task | 初始化 PROGRESS 与 4 个记忆文件 | 文件存在且内容非空 | To Do → 今日完成 |

### 今日 Definition of Done（完成的定义）

- [ ] 12 章节课件可阅读
- [ ] 所有 Python 脚本 `python3` 运行通过
- [ ] `PROGRESS.md` 登记 Day 1 自检结果
- [ ] 作业 `homework.md` 已布置，答案在 `homework_answer.md`

---

## 4. 【需求/设计文档】

### 4.1 立项会纪要（摘录）

**会议主题**：宏远制造集团 AgentHub 一期项目启动会  
**时间**：2026-07-21 09:00  
**参会**：宏远 CIO、IT 部长、智汇云链科技交付团队  

**决议摘要**：

1. 一期目标（Day 1-14）：交付命令行侧数据处理能力，为后续 AI 工单助手打基础。
2. 二期及以后按课件路线图分期，不在 Day 1 讨论技术细节。
3. 今日交付物：**项目脚手架 + 欢迎脚本**，作为 Git 仓库首次 commit。

### 4.2 PRD 片段（产品需求文档 · Day 1 范围）

| 需求 ID | 描述 | 优先级 |
|---|---|---|
| REQ-D01-01 | 系统应提供统一项目目录，便于后续模块扩展 | P0 |
| REQ-D01-02 | 运行欢迎脚本时，终端展示 AgentHub 品牌信息与宏远甲方信息 | P0 |
| REQ-D01-03 | 所有 Day 1 代码仅依赖 Python 标准库，无需 API Key | P0 |
| REQ-D01-04 | 提供练习题库，学员可独立验证 `print` 与字符串 | P1 |

### 4.3 架构设计说明

Day 1 不涉及微服务、数据库与网络。架构仅包含：

- **开发环境**：学员本机 Python 3.10+
- **应用形态**：命令行脚本（CLI）
- **配置**：无（Day 2 引入 `.env`）
- **部署**：无（Day 51 引入 Docker）

设计原则：**能复制粘贴跑通**，优先于「架构完美」。

---

## 5. 【流程图/架构图/示意图】

### 5.1 Day 1 学习流程

```mermaid
flowchart TD
    A[打开终端] --> B[确认 python3 版本]
    B --> C[进入 agenthub-course 目录]
    C --> D[创建目录结构]
    D --> E[编写 01_hello_world.py]
    E --> F[python3 运行验证]
    F --> G[编写 02 / 03 练习]
    G --> H[编写 welcome.py]
    H --> I[运行全部脚本比对输出]
    I --> J[Git commit 与 PROGRESS 登记]
    J --> K[完成作业]
```

### 5.2 AgentHub Day 1 交付物架构

```mermaid
flowchart LR
    subgraph 学员终端
        PY[python3 解释器]
    end
    subgraph agenthub-course
        PG[playground/day01/*.py]
        SCR[agenthub/scripts/welcome.py]
        DOC[docs/*.md]
    end
    PY --> PG
    PY --> SCR
    DOC -.文档.-> 讲师
```

### 5.3 宏远项目分期路线图（全课预览）

```mermaid
flowchart LR
    P1[Day1-14 Python基础] --> P2[Day15-24 Web对话]
    P2 --> P3[Day25-38 RAG知识库]
    P3 --> P4[Day39-50 多Agent]
    P4 --> P5[Day51-57 微调部署]
    P5 --> P6[Day58-70 毕业设计]
```

### 5.4 今日代码执行序列图

```mermaid
sequenceDiagram
    participant 讲师
    participant 终端
    participant Python解释器
    participant welcome.py

    讲师->>终端: cd agenthub-course
    讲师->>终端: python3 agenthub/scripts/welcome.py
    终端->>Python解释器: 加载并执行脚本
    Python解释器->>welcome.py: 调用 main()
    welcome.py-->>Python解释器: print 输出多段文本
    Python解释器-->>终端: 显示字符
    终端-->>讲师: 展示横幅与甲方信息
```

---

## 6. 【上午·知识讲解】

### 6.1 什么是 Python？为什么选它做大模型应用？

**生活化类比**：Python 像「乐高积木」——块数多、说明书友好、社区里有人已经搭好了「轮子」（库）。大模型时代，OpenAI SDK、LangChain、FastAPI 等主流工具都优先支持 Python。

**企业事实**：宏远 IT 部调研结论——内部数据分析脚本 70% 已用 Python；AgentHub 技术栈锁定 Python 3.10+。

**今日最小示例**：

创建文件 `playground/day01/demo_morning_01.py`（讲师可临时创建，不纳入仓库也可）：

```python
# 这是注释：解释器会忽略 # 后面的内容
print("宏远制造，你好！")
```

运行：

```bash
python3 playground/day01/demo_morning_01.py
```

预期输出：

```
宏远制造，你好！
```

**常见报错**：`python: command not found` → 请改用 `python3`；`No such file` → 检查是否在 `agenthub-course` 目录下。

---

### 6.2 终端与 Python 解释器

**生活化类比**：终端是「传话筒」，你对它说话（输入命令），它把话传给程序，再把结果念给你听（输出）。

| 命令 | 作用 | 示例输出 |
|---|---|---|
| `python3 --version` | 查看版本 | `Python 3.10.x` 或更高 |
| `pwd` | 当前路径 | `/home/xxx/agenthub-course` |
| `ls` | 列出文件 | `agenthub  courseware  docs ...` |
| `cd 子目录` | 进入目录 | 无输出表示成功 |

**版本要求**：必须 **3.10 及以上**。若版本过低，请参考 FAQ 升级。

---

### 6.3 print() 函数 —— 程序的「嘴巴」

语法：`print(内容)`

内容可以是：

- 字符串：`print("工单已创建")`
- 多个参数（用逗号分隔，自动加空格）：`print("工号", "HY-001")` — Day 2 详讲
- 空行：`print()` 输出换行

**示例 `demo_morning_02.py`**：

```python
print("=== 宏远工单系统 ===")
print("状态：待分配")
print("优先级：高")
print()
print("--- 分隔线 ---")
```

---

### 6.4 字符串与引号

| 写法 | 示例 | 说明 |
|---|---|---|
| 双引号 | `"苏州"` | 最常用 |
| 单引号 | `'苏州'` | 与双引号等价 |
| 三引号 | `"""多行\n文本"""` | 保留换行，适合横幅 |

**转义字符**（在字符串里写特殊效果）：

| 写法 | 效果 |
|---|---|
| `\n` | 换行 |
| `\t` | 制表符（对齐用） |
| `\\` | 输出一个反斜杠 |

**示例**：

```python
print("第一行\n第二行")
print("部门\t负责人")
```

---

### 6.5 注释：写给人类看的说明

```python
# 单行注释：宏远员工总数，Day 10 将从文件读取
print("8000")

# 下面这段暂时不用
# print("调试信息")
```

企业规范：**关键业务数字、为什么这样写**，用中文注释说明原因。

---

### 6.6 变量与字符串拼接（下午实战预习）

**类比**：变量像「贴了名字的储物盒」，盒子里放字符串。

```python
city = "苏州"
print("总部在" + city)
```

**注意**：数字不能直接与字符串 `+`，需 `str(8000)` — 今日若用到数字拼接，照抄 `str()` 即可。

---

### 6.7 函数与 `if __name__ == "__main__"`（照抄模板）

今天每个脚本都会看到：

```python
def main() -> None:
    """程序主逻辑写在这里。"""
    print("...")


if __name__ == "__main__":
    main()
```

**今天只需记住**：

- 把主要 `print` 写在 `main()` 里
- 文件末尾两行保证「直接运行这个文件时会执行 main」

Day 7 会拆开讲函数定义；今天 **照抄这个模板**，是企业项目的统一代码风格起点。

---
## 7. 【下午·项目实战】

> **重要**：以下所有路径均相对于 `agenthub-course` 根目录。请确保终端当前目录为 `agenthub-course`（用 `pwd` 检查）。

### 7.1 第一步：确认环境

在终端执行：

```bash
python3 --version
```

若显示 `Python 3.10` 或更高，继续。若报错，见第 11 节 FAQ。

---

### 7.2 第二步：创建目录结构（若你从零开始）

**说明**：若你从本仓库克隆，目录可能已存在，可跳过 `mkdir`，直接 `ls` 确认。

```bash
cd agenthub-course

mkdir -p docs
mkdir -p courseware/day01
mkdir -p playground/day01
mkdir -p agenthub/scripts
mkdir -p agenthub/backend agenthub/frontend agenthub/agents agenthub/rag agenthub/tests agenthub/deploy
```

**逐段解析**：

- `mkdir -p`：创建目录，`-p` 表示父目录不存在则一并创建，且已存在不报错。
- 为什么分这么多目录？—— 企业项目「一次建好骨架」，后续 69 天只往里填代码，避免后期搬家。

---

### 7.3 第三步：创建 `playground/day01/01_hello_world.py`

**完整文件路径**：`playground/day01/01_hello_world.py`

**完整代码**：

```python
"""
练习 01：Hello World —— 你的第一行 Python 代码。

学习目标：
  - 理解什么是 Python 脚本文件
  - 学会使用 print() 在终端输出文字

运行方式（在 agenthub-course 目录下）:
    python3 playground/day01/01_hello_world.py
"""


def main() -> None:
    """向终端打印欢迎语。"""
    # print 是 Python 内置函数，括号里放要显示的内容
    print("Hello, World!")
    print("你好，宏远制造！")
    print("欢迎来到《零基础大模型应用开发》70 天课程！")


if __name__ == "__main__":
    main()
```

**逐段解析**：

1. **文件第一行 `"""..."""`**：模块文档字符串（docstring），说明文件用途；不写也能运行，但企业规范要求每个文件都有。
2. **`def main() -> None:`**：定义名为 `main` 的函数；`-> None` 表示不返回值，今天可忽略类型含义。
3. **`if __name__ == "__main__":`**：仅在本文件被直接运行时调用 `main()`；被 import 时不会误执行。
4. **三个 `print`**：依次输出英文问候、中文业务问候、课程欢迎语。

**新手常见报错**：

| 报错 | 原因 | 解法 |
|---|---|---|
| `SyntaxError: invalid syntax` | 中文标点、漏引号 | 检查引号是否为英文 `"` |
| `IndentationError` | 缩进用了 Tab/空格混用 | `main` 内统一 4 空格 |
| 中文乱码 | 终端编码非 UTF-8 | Linux/macOS 一般无此问题；Windows 可 `chcp 65001` |

---

### 7.4 第四步：创建 `playground/day01/02_company_banner.py`

**完整文件路径**：`playground/day01/02_company_banner.py`

**完整代码**：

```python
"""
练习 02：公司横幅 —— 多行输出与转义字符。

学习目标：
  - 使用三引号书写多行字符串
  - 使用 \\n 换行、\\t 制表符控制排版

运行方式:
    python3 playground/day01/02_company_banner.py
"""


def main() -> None:
    """打印宏远制造集团的公司横幅。"""
    # 三引号字符串可以跨越多行，保留换行与空格
    company_intro = """
========================================
       宏远制造集团 · 公司简介
========================================
总部：苏州
规模：8000 名员工
行业：智能制造 / 精密零部件
使命：用智能技术赋能中国制造业
========================================
"""
    print(company_intro)

    # 使用 \\n 和 \\t 在同一行 print 中控制格式
    print("部门列表：")
    print("  1. 生产制造部\t—— 负责产线与品控")
    print("  2. 信息技术部\t—— 负责 AgentHub 建设")
    print("  3. 人力资源部\t—— 负责员工数据管理")
    print("")
    print("第 1 行\n第 2 行\n第 3 行")  # \\n 会被解释为换行


if __name__ == "__main__":
    main()
```

**逐段解析**：

1. **`company_intro = """..."""`**：把多行文本存进变量，再一次 `print` 输出 — 比写十个 `print` 更易维护。
2. **`\t`**：在终端产生较大空白，适合简易对齐；复杂表格 Day 8 用其他方式。
3. **`print("")`**：故意输出空行，分隔上下两块内容，提升可读性。

**换种写法会怎样？**

- 若用单引号 `'...'` 写多行 → `SyntaxError`，单引号字符串不能跨行（除非用 `\n`）。
- 若删掉三引号首尾换行 → 横幅上方会多一空行，属审美问题，不是错误。

---

### 7.5 第五步：创建 `playground/day01/03_employee_welcome.py`

**完整文件路径**：`playground/day01/03_employee_welcome.py`

**完整代码**：

```python
"""
练习 03：员工入职欢迎卡 —— 字符串拼接入门。

学习目标：
  - 使用 + 连接多个字符串
  - 理解为什么数字转文字需要 str()（Day 2 会深入讲类型）

运行方式:
    python3 playground/day01/03_employee_welcome.py
"""


def main() -> None:
    """为模拟新员工打印入职欢迎卡。"""
    # 以下"常量"今天先当作固定文本使用，Day 2 会改为 input 输入
    employee_name = "张晓梅"
    department = "信息技术部"
    employee_id = "HY-2026-001"
    onboard_date = "2026-07-21"

    print("╔════════════════════════════════════╗")
    print("║      宏远制造集团 · 入职欢迎卡      ║")
    print("╠════════════════════════════════════╣")
    # 字符串 + 拼接：把多段文字连成一行输出
    print("║  姓名：" + employee_name + "                      ║")
    print("║  部门：" + department + "                  ║")
    print("║  工号：" + employee_id + "                   ║")
    print("║  入职日期：" + onboard_date + "              ║")
    print("╠════════════════════════════════════╣")
    print("║  欢迎加入宏远，期待与你共创 AgentHub！ ║")
    print("╚════════════════════════════════════╝")


if __name__ == "__main__":
    main()
```

**逐段解析**：

1. **四个变量**：今天只存字符串；明天学 `input()` 可改为运行时输入。
2. **`"║  姓名：" + employee_name + "..."`**：拼接时每一段必须是字符串；若写 `+ 8000` 会 `TypeError`，需 `+ str(8000)`。
3. **框线字符 `╔═╗`**：直接当普通字符串输出，复制时注意不要改成全角符号。

---

### 7.6 第六步：创建 AgentHub 正式脚本 `agenthub/scripts/welcome.py`

**完整文件路径**：`agenthub/scripts/welcome.py`

**完整代码**：

```python
"""
AgentHub 项目启动欢迎脚本。

本脚本是宏远制造集团 AgentHub 平台的第一行"可运行代码"。
Day 1 仅使用 print 输出，不依赖任何第三方库。

用法（在 agenthub-course 目录下执行）:
    python3 agenthub/scripts/welcome.py
"""

# 宏远制造集团 —— 课程贯穿全线的虚构甲方信息
COMPANY_NAME_CN = "宏远制造集团"
COMPANY_NAME_EN = "Hongyuan Manufacturing Group"
EMPLOYEE_COUNT = 8000
HEADQUARTERS = "苏州"
INDUSTRY = "智能制造 / 精密零部件"
PROJECT_NAME = "AgentHub 企业级 AI 平台"


def print_banner() -> None:
    """
    打印 AgentHub 项目启动横幅。

    使用三引号字符串拼接多行文本，便于在终端呈现整齐的视觉效果。
    为什么不用多个 print？—— 多行内容放在一个字符串里更易维护边框对齐。
    """
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║     █████╗  ██████╗ ███████╗███╗   ██╗████████╗              ║
║    ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝              ║
║    ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║                 ║
║    ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║                 ║
║    ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║                 ║
║    ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝                 ║
║                        H U B                                 ║
║                                                              ║
║          智汇云链科技 · 企业级 Agent 平台 v0.0.1-day01        ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""
    print(banner)


def print_client_info() -> None:
    """
    打印甲方（宏远制造集团）基本信息。

    Day 1 数据硬编码在脚本中；Day 10 将改为从 JSON 文件读取。
    """
    print("【甲方信息】")
    print("  公司中文名：" + COMPANY_NAME_CN)
    print("  公司英文名：" + COMPANY_NAME_EN)
    print("  员工规模  ：" + str(EMPLOYEE_COUNT) + " 人")
    print("  总部城市  ：" + HEADQUARTERS)
    print("  所属行业  ：" + INDUSTRY)
    print("")


def print_project_info() -> None:
    """打印本期建设项目说明。"""
    print("【本期项目】")
    print("  项目名称：" + PROJECT_NAME)
    print("  建设方式：分期采购，按业务痛点迭代交付")
    print("  当前阶段：第 1 期 —— Python 基础与数据处理脚本")
    print("  今日里程碑：完成项目脚手架与首个可运行脚本")
    print("")


def print_next_steps() -> None:
    """打印后续学习路线预告，帮助讲师建立全局视野。"""
    print("【学习路线预告】")
    print("  Day 1-14  : Python 基础 → 命令行 AI 工单助手 v0.1")
    print("  Day 15-24 : Prompt/API/Web → AgentHub v0.5 Web 对话平台")
    print("  Day 25-38 : RAG → AgentHub v1.0 企业知识库问答")
    print("  Day 39-50 : Agent → AgentHub v2.0 多 Agent 智能办公")
    print("  Day 51-57 : 微调部署 → AgentHub v2.5 私有化全容器化")
    print("  Day 58-70 : 毕业设计 —— 宏远财报分析系统")
    print("")
    print("✅ AgentHub 欢迎脚本执行成功！明天见，Day 2！")


def main() -> None:
    """
    程序主入口。

    Python 约定：直接运行本文件时 __name__ 等于 "__main__"，
    此时调用 main()；被其他模块 import 时不会自动执行。
    Day 7 会详细讲解此机制，今天先照抄使用即可。
    """
    print_banner()
    print_client_info()
    print_project_info()
    print_next_steps()


if __name__ == "__main__":
    main()
```

**逐段解析**：

1. **顶部全大写常量**：`COMPANY_NAME_CN` 等 — 企业约定表示「配置项」，今天硬编码，Day 10 改读文件。
2. **拆成多个 `print_*` 函数**：单一 `main` 里堆 50 行 `print` 难维护；按「横幅 / 甲方 / 项目 / 路线」拆分，对应未来微服务边界思维。
3. **`str(EMPLOYEE_COUNT)`**：`EMPLOYEE_COUNT` 是整数，不能与 `" 人"` 直接拼接，必须转换 — 这是今日最重要的「类型」预习点。

---

### 7.7 第七步：创建全局 `requirements.txt`（占位）

**完整文件路径**：`requirements.txt`

**完整代码**：

```
# AgentHub 课程全局依赖
# 版本锁定，避免讲师环境漂移
# Day 1 仅占位 python-dotenv，Day 2 起实际使用

python-dotenv==1.0.1
```

**说明**：Day 1 **不需要** `pip install`，避免超纲。Day 2 讲解虚拟环境与 pip 时再安装。

---

### 7.8 第八步：创建 `docker-compose.yml`（占位）

**完整文件路径**：`docker-compose.yml`

**完整代码**：

```yaml
# AgentHub Docker Compose
# Day 1: 仅占位，第 51 天起逐步填充服务
# 用法（Day 51 之前无需执行）: docker compose up -d

version: "3.9"

services:
  # Day 51 将添加 vLLM、后端、前端等服务
  placeholder:
    image: alpine:3.19
    command: ["echo", "AgentHub Docker stack will be configured from Day 51"]
    profiles:
      - disabled
```

**说明**：`profiles: disabled` 表示日常 `docker compose up` 不会启动它，仅占位提醒未来部署路径。

---

## 8. 【运行验证】

在 `agenthub-course` 目录下**按顺序**执行：

```bash
python3 playground/day01/01_hello_world.py
python3 playground/day01/02_company_banner.py
python3 playground/day01/03_employee_welcome.py
python3 agenthub/scripts/welcome.py
```

### 8.1 预期输出：`01_hello_world.py`

```
Hello, World!
你好，宏远制造！
欢迎来到《零基础大模型应用开发》70 天课程！
```

### 8.2 预期输出：`02_company_banner.py`（节选）

```
========================================
       宏远制造集团 · 公司简介
========================================
总部：苏州
规模：8000 名员工
...
部门列表：
  1. 生产制造部	—— 负责产线与品控
  2. 信息技术部	—— 负责 AgentHub 建设
  3. 人力资源部	—— 负责员工数据管理

第 1 行
第 2 行
第 3 行
```

### 8.3 预期输出：`03_employee_welcome.py`（节选）

```
╔════════════════════════════════════╗
║      宏远制造集团 · 入职欢迎卡      ║
╠════════════════════════════════════╣
║  姓名：张晓梅                      ║
...
╚════════════════════════════════════╝
```

### 8.4 预期输出：`welcome.py`（节选）

```
╔══════════════════════════════════════════════════════════════╗
║     █████╗  ██████╗ ███████╗███╗   ██╗████████╗              ║
...
【甲方信息】
  公司中文名：宏远制造集团
  公司英文名：Hongyuan Manufacturing Group
  员工规模  ：8000 人
...
✅ AgentHub 欢迎脚本执行成功！明天见，Day 2！
```

**判定成功**：无 Traceback 报错；最后一行看到 ✅ 成功提示。

---

## 9. 【Git 操作实录】

### 9.1 今日分支

```bash
git checkout -b feature/day01-python-init
```

（仓库维护者使用：`cursor/day01-python-init-49e0`）

### 9.2 提交命令

```bash
git add .
git status
git commit -m "feat(day01): Python 初体验与 AgentHub 项目脚手架"
git push -u origin feature/day01-python-init
```

### 9.3 Commit Message 规范（全课适用）

```
类型(范围): 简短中文描述

类型：feat / fix / docs / chore / test
范围：day01、backend、rag 等
```

### 9.4 模拟 MR 描述

**标题**：`feat(day01): Day 1 - Python 初体验与项目脚手架`

**描述**：

- 新增 `agenthub-course` 目录结构
- 新增 playground/day01 三个练习脚本
- 新增 `agenthub/scripts/welcome.py`
- 新增记忆文件与 Day 1 课件

### 9.5 模拟评审意见

**张工（架构师）**：目录与 ADR-001 一致，欢迎脚本仅标准库，Approve。  
**李经理（产品）**：宏远背景信息准确，可作为统一业务上下文，Approve。

---

## 10. 【课堂笔记·思维导图】

```mermaid
mindmap
  root((Day 1 Python初体验))
    环境
      python3 --version
      终端 cd ls pwd
    语法
      print输出
      注释 hash
      字符串 单双三引号
      转义 n t
      变量与拼接
    项目
      agenthub-course结构
      playground练习
      welcome.py交付
    规范
      docstring
      main函数模板
      常量全大写
      Git commit
    甲方
      宏远制造集团
      AgentHub平台
      70天路线图
```

---

## 11. 【常见问题 FAQ】

### Q1：`python3: command not found`

**原因**：未安装 Python 或未加入 PATH。  
**解法**：

- Ubuntu/Debian：`sudo apt update && sudo apt install -y python3 python3-pip`
- macOS：安装 Xcode CLT 或 Homebrew 后 `brew install python@3.11`
- Windows：从 python.org 下载安装，勾选「Add to PATH」

### Q2：`SyntaxError: invalid character '：' (U+FF1A)`

**原因**：代码里用了中文全角冒号、引号。  
**解法**：全部改为英文半角符号 `:` `"` `'`。

### Q3：`TypeError: can only concatenate str (not "int") to str`

**原因**：整数直接与字符串 `+`。  
**解法**：`str(数字)`，如 `str(EMPLOYEE_COUNT)`。

### Q4：复制框线字符后边框错位

**原因**：编辑器把全角字符自动替换，或字体非等宽。  
**解法**：使用课件提供的原始字符；终端用等宽字体；轻微错位不影响 Day 1 验收。

### Q5：`IndentationError: unexpected indent`

**原因**：`def main` 下方应多 4 空格，混用 Tab。  
**解法**：统一 4 空格缩进；VS Code 右下角选「空格: 4」。

### Q6：运行路径错误 `can't open file`

**原因**：不在 `agenthub-course` 目录，或路径写错。  
**解法**：`cd` 到项目根再运行；路径区分大小写。

### Q7：需要安装 `requirements.txt` 吗？

**原因**：Day 1 未使用第三方库。  
**解法**：今天跳过 `pip install`；Day 2 再装。

---

## 12. 【课后作业】

作业题见同目录 **`homework.md`**（5 道题：2 概念 + 2 编码 + 1 扩展）。  
参考答案见 **`homework_answer.md`**（编码题为完整可运行代码）。

**今日作业提交物**：

1. 概念题笔记照片或 Markdown
2. `04_machine_plate.py`、`05_dept_header.py`、`06_my_welcome.py`
3. 三个新文件运行截图（或终端输出复制）

---

## 附录 A：Day 1 知识点与宏远业务映射

| 技术点 | 宏远业务场景 |
|---|---|
| `print` 输出 | 产线看板文本、工单状态提示 |
| 多行字符串 | 员工手册摘要、设备说明横幅 |
| 字符串拼接 | 工单标题：部门 + 日期 + 编号 |
| 项目脚手架 | IT 部统一代码仓库与交付规范 |
| welcome.py | 项目启动会 Demo「第一个可运行交付」 |

---

## 附录 B：讲师授课时间建议

| 时段 | 时长 | 内容 |
|---|---|---|
| 09:00-09:30 | 30min | 旁白、立项会、路线图 |
| 09:30-10:30 | 60min | 上午知识讲解 + 小 demo |
| 10:30-10:45 | 15min | 休息 |
| 10:45-12:00 | 75min | 练习 01-03 手把手 |
| 14:00-15:30 | 90min | welcome.py + 记忆文件说明 |
| 15:30-16:00 | 30min | 运行验证 + Git 实录 |
| 16:00-17:00 | 60min | 作业布置与答疑 |

---

## 附录 C：自检清单（讲师用）

完成今日所有内容后，请核对：

- [ ] 12 个章节齐全
- [ ] 四个脚本均可运行
- [ ] 无省略占位代码
- [ ] 作业与答案文件存在
- [ ] `PROGRESS.md` 已更新

**恭喜完成 Day 1！明天 Day 2 我们将学习变量、数据类型、`input()` 与虚拟环境，并开始读取 `.env` 配置。**

---

## 附录 D：Windows / macOS / Linux 环境差异说明

本课程默认在 **Linux 或 macOS 终端** 下演示命令。若学员使用 Windows，请对照下表替换命令，**Python 代码本身完全一致**，无需修改。

| 操作 | Linux / macOS | Windows (PowerShell) | Windows (CMD) |
|---|---|---|---|
| 查看版本 | `python3 --version` | `python --version` 或 `py -3 --version` | 同左 |
| 运行脚本 | `python3 path/to/file.py` | `python path\to\file.py` | 同左 |
| 列出文件 | `ls` | `dir` 或 `ls`（Win11+） | `dir` |
| 当前路径 | `pwd` | `pwd` 或 `cd` | `cd` |
| 创建目录 | `mkdir -p a/b` | `mkdir -Force a\b` | `mkdir a\b` |
| 切换目录 | `cd agenthub-course` | `cd agenthub-course` | 同左 |

**路径分隔符**：Python 字符串里推荐始终写正斜杠 `/`，如 `playground/day01/01_hello_world.py`，Windows 下 Python 同样能识别。

**编码问题**：若 Windows CMD 中文乱码，先执行 `chcp 65001` 切换到 UTF-8，或改用 Windows Terminal / VS Code 集成终端。

---

## 附录 E：逐行精读 `welcome.py`（带行号说明）

以下帮助讲师回答学员「这一行是干什么的」类问题。行号与仓库中 `agenthub/scripts/welcome.py` 一致。

| 行号区间 | 代码片段 | 精读说明 |
|---|---|---|
| 1-9 | 模块 docstring | 告诉维护者如何运行；IDE 悬停时可显示 |
| 11-17 | `COMPANY_NAME_CN = ...` | 模块级常量；全大写命名提示「勿在运行中修改」 |
| 20-40 | `print_banner` | 单一职责：只负责横幅；未来改 Logo 只动此函数 |
| 43-53 | `print_client_info` | 甲方信息块；`str(EMPLOYEE_COUNT)` 是今日类型课重点 |
| 56-63 | `print_project_info` | 项目范围说明；与立项会 PRD 文字保持一致 |
| 66-75 | `print_next_steps` | 学习路线图；帮助学员建立 70 天全局观 |
| 78-90 | `main` | 编排调用顺序；像指挥家依次调用各声部 |
| 93-94 | `if __name__` | 入口守卫；Day 7 会实验 import 时的区别 |

**课堂互动建议**：让学员故意删掉 `str()`，运行看 `TypeError`，再改回 —— 印象比听讲深 10 倍。

---

## 附录 F：宏远制造集团背景设定（全课统一引用）

为避免后续 69 天业务设定漂移，Day 1 锁定以下「虚构但自洽」的甲方档案，**所有课件不得与之矛盾**：

**公司全称**：宏远制造集团（Hongyuan Manufacturing Group）  
**成立时间**：1998 年  
**总部**：中国江苏省苏州市工业园区  
**员工规模**：约 8000 人  
**主营业务**：精密零部件、智能装备结构件、汽车与消费电子供应链  
**数字化现状**：

- ERP：用友 U8（虚构）
- 工单：日均 1200+ 张，30% 仍走纸质流转
- 知识库：设备手册 PDF 约 3.2 万份，检索困难
- 客服：重复问题占比 45%

**本期采购**：AgentHub 企业级 AI 平台，由智汇云链科技实施，分六期交付（对应课程六大阶段）。

**关键干系人（虚构）**：

| 角色 | 姓名 | 关注点 |
|---|---|---|
| CIO | 周建国 | 可落地、可审计、可私有化 |
| IT 部长 | 刘芳 | 与现有系统集成 |
| 生产总监 | 陈强 | 产线不停机、响应要快 |
| 项目经理 | 王磊（乙方） | 按期交付、文档齐全 |

学员无需背诵，但写作业时引用「宏远」「苏州」「8000 人」等应与上表一致。

---

## 附录 G：错误实验手册（建议课堂上演示）

以下实验**故意制造错误**，观察报错信息，训练自学能力。

### 实验 G-1：漏写引号

```python
print(Hello)
```

预期：`NameError: name 'Hello' is not defined` — Python 以为 `Hello` 是变量名。

### 实验 G-2：引号不匹配

```python
print("宏远制造')
```

预期：`SyntaxError` — 字符串未正确闭合。

### 实验 G-3：整数拼接

```python
print("员工数：" + 8000)
```

预期：`TypeError` — 必须用 `str(8000)`。

### 实验 G-4：错误缩进

```python
def main() -> None:
print("缩进错误")
```

预期：`IndentationError` — `print` 必须在 `def` 块内缩进。

每个实验演示后**改回正确代码**，避免带着错误结束课堂。

---

## 附录 H：与明日 Day 2 的衔接说明

Day 2 将在此基础上新增：

1. **虚拟环境** `python3 -m venv .venv` 与 `source .venv/bin/activate`
2. **`pip install -r requirements.txt`** 安装 `python-dotenv`
3. **`.env` 文件**与 `MOCK_MODE` 概念（仍不调用大模型 API）
4. **`input()`** 改造 `03_employee_welcome.py`，运行时输入员工姓名
5. **数据类型** `int` / `float` / `str` / `bool` 系统讲解

请确保今日 `welcome.py` 文件名、常量名 `COMPANY_NAME_CN`、路径 `agenthub/scripts/welcome.py` 不要自行改名，否则明日旁白与补丁代码会对不上。

今日你已迈出 AgentHub 交付第一步 —— **在终端看到属于自己的输出**。这是每一位工程师都记得住的瞬间。保存代码，提交 Git，我们明天见。
