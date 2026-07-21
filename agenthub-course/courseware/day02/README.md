# Day 2：变量、类型与配置 —— 宏远员工入职系统 v0.0.2

> **课程编号**：D02  
> **所属阶段**：第 1-14 天 · Python 基础  
> **预计学时**：6 小时  
> **平台版本**：v0.0.2-day02

---

## 1. 【旁白解读】

各位讲师、各位同学，早上好！欢迎回到宏远制造集团的 AgentHub 交付现场。

**昨天（Day 1）我们做到了什么？** 我们一起搭建了 `agenthub-course` 完整目录脚手架，在终端运行了人生第一个 Python 程序 `playground/day01/01_hello_world.py`，并用 `playground/day01/03_employee_welcome.py` 打印了硬编码的「张晓梅」入职欢迎卡。更重要的是，我们交付了 AgentHub 平台第一个正式脚本 `agenthub/scripts/welcome.py`——运行后能看到 ASCII 横幅、宏远甲方信息（`COMPANY_NAME_CN = "宏远制造集团"`）以及 70 天学习路线预告。昨天的最后一行输出是：`✅ AgentHub 欢迎脚本执行成功！明天见，Day 2！`

**宏远今天提了什么新需求？** IT 部长刘芳在晨会上反馈：「欢迎卡上的员工姓名不能写死在代码里，人事专员要能现场输入；另外，公司名、默认部门等配置不要散落在各个脚本，要统一放在配置文件，方便以后切换测试环境和生产环境。」乙方项目经理王磊当场应下：**今天交付员工入职登记模块 v0.0.2**。

**今天写完代码后，平台会变成什么样？** 你将学会：

1. 创建 Python **虚拟环境** `.venv`，用 `pip install -r requirements.txt` 安装 `python-dotenv==1.0.1`；
2. 在项目根目录使用 **`.env` 文件** 管理 `MOCK_MODE`、`COMPANY_NAME_CN` 等配置；
3. 掌握 **四种基本数据类型** `int/float/str/bool` 与 **`input()` 交互输入**；
4. 交付平台脚本 `agenthub/scripts/show_config.py`（查看配置）和 `agenthub/scripts/employee_onboard.py`（入职登记，支持 Mock 降级）；
5. 用 `bash tools/verify_day02.sh` 一键跑通 **Day 1 回归 + Day 2 全链路** 验证。

请记住：Day 1 的 `welcome.py` **不要改名、不要删**，今天是在其旁边**新增**模块。所有类名、常量名与路径必须与 `docs/PROJECT_CONTEXT.md` 保持一致。

---

## 2. 【今日目标】

1. **创建并激活** Python 虚拟环境，成功安装 `requirements.txt` 中的依赖。
2. **配置** `.env` 文件，理解 `MOCK_MODE` 的含义与课堂默认值 `true`。
3. **使用** `int` / `float` / `str` / `bool` 与 `type()`，完成类型转换 `int()` / `float()` / `str()` / `bool()`。
4. **使用** `input()` 与 `safe_input()` 实现交互式员工信息录入。
5. **运行** `show_config.py` 与 `employee_onboard.py`，输出与课件预期一致。
6. **执行** `tools/verify_day02.sh`，8 项检查全部通过。

---

## 3. 【Jira 看板快照】

| 编号 | 类型 | 标题 | 验收标准 | 状态 |
|---|---|---|---|---|
| S-002 | Story | Python 变量、类型与 .env 配置 | venv 可用；.env 加载成功；入职脚本可 Mock/交互 | In Progress |
| T-002-01 | Task | 创建虚拟环境与安装依赖 | `pip list` 含 python-dotenv 1.0.1 | To Do |
| T-002-02 | Task | 实现 agenthub/common/env_loader.py | get_env / is_mock_mode 可用 | To Do |
| T-002-03 | Task | 实现 show_config.py | 打印 MOCK_MODE 与公司配置 | To Do |
| T-002-04 | Task | 实现 employee_onboard.py | Mock 与管道输入均通过 | To Do |
| T-002-05 | Task | playground/day02 四个练习 + 全链路脚本 | verify_day02.sh 8/8 通过 | To Do |

---

## 4. 【需求/设计文档】

### 4.1 需求变更单（宏远 IT 部 · 2026-07-22）

| 需求 ID | 描述 | 优先级 |
|---|---|---|
| REQ-D02-01 | 员工姓名、部门支持运行时输入，不得硬编码在业务逻辑中 | P0 |
| REQ-D02-02 | 公司名、默认部门等配置从 `.env` 读取 | P0 |
| REQ-D02-03 | 提供 MOCK_MODE，无键盘/API 时仍可演示 | P0 |
| REQ-D02-04 | Day 1 脚本 `welcome.py` 保持可运行（回归） | P0 |

### 4.2 架构设计（Day 2）

```mermaid
flowchart TB
    subgraph 配置层
        ENV[".env 文件"]
        EL[env_loader.py]
    end
    subgraph 脚本层
        SC[show_config.py]
        EO[employee_onboard.py]
    end
    subgraph 工具层
        IH[input_helper.py]
    end
    ENV --> EL
    EL --> SC
    EL --> EO
    IH --> EO
```

**设计说明**：

- `agenthub/common/` 存放可复用工具，Day 23 后端将直接 import。
- 脚本内先用 `sys.path` 引导（Day 2 专用），避免学员理解 `pip install -e .` 超纲。
- `MOCK_MODE=true` 时 `employee_onboard.py` 返回预置员工「王芳」，与 ADR-003 一致。

---

## 5. 【流程图/架构图/示意图】

### 5.1 虚拟环境工作流

```mermaid
flowchart LR
    A[python3 -m venv .venv] --> B[source .venv/bin/activate]
    B --> C[pip install -r requirements.txt]
    C --> D[python3 运行脚本]
    D --> E[deactivate 退出]
```

### 5.2 employee_onboard 执行序列

```mermaid
sequenceDiagram
    participant 用户
    participant employee_onboard.py
    participant env_loader
    participant .env

    employee_onboard.py->>env_loader: is_mock_mode()
    env_loader->>.env: load_dotenv
    .env-->>env_loader: MOCK_MODE=true/false
    alt MOCK_MODE=true
        employee_onboard.py-->>用户: 预置员工王芳
    else MOCK_MODE=false
        employee_onboard.py->>用户: safe_input 提示输入
        用户-->>employee_onboard.py: 姓名/部门/工号...
    end
    employee_onboard.py-->>用户: 打印欢迎卡
```

### 5.3 数据类型选型（宏远业务）

```mermaid
flowchart TD
    Q{什么数据?}
    Q -->|人数/编号| INT[int]
    Q -->|稼动率/温度| FLOAT[float]
    Q -->|名称/描述| STR[str]
    Q -->|是否/开关| BOOL[bool]
```

---

## 6. 【上午·知识讲解】

### 6.1 变量：带名字的储物盒

**类比**：变量像仓库货架上的标签，`employee_count = 8000` 表示贴「employee_count」标签的盒子里放着整数 8000。

```python
company_name = "宏远制造集团"
employee_count = 8000
is_active = True
```

**命名规范**：小写字母 + 下划线 `snake_case`；常量用 `UPPER_SNAKE_CASE`（Day 1 `welcome.py` 已使用）。

---

### 6.2 四种基本类型与 type()

| 类型 | 示例 | 宏远场景 |
|---|---|---|
| `int` | `8000` | 员工数、产量 |
| `float` | `96.5` | 稼动率、温度 |
| `str` | `"苏州"` | 公司名、部门 |
| `bool` | `True` | 设备在线、工单是否关闭 |

```python
print(type(8000))    # <class 'int'>
print(type("宏远"))  # <class 'str'>
```

---

### 6.3 类型转换

```python
count_str = "150"
count_int = int(count_str)
print(count_int + 8)  # 158

rate = 96.5
text = "稼动率 " + str(rate) + "%"
```

**常见报错**：`int("宏远")` → `ValueError`。

---

### 6.4 input() 与安全输入

```python
name = input("请输入姓名：")
print(type(name))  # 永远是 str
```

**企业扩展**：`safe_input()` 在管道/CI 下读 stdin，避免卡住。实现见 `agenthub/common/input_helper.py`。

---

### 6.5 虚拟环境与 pip

**为什么需要 venv？** 把 AgentHub 项目的依赖与系统 Python 隔离，避免版本冲突。

```bash
cd agenthub-course
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**Ubuntu 若报错 ensurepip**：`sudo apt install python3.12-venv`（版本号按本机调整）。

---

### 6.6 .env 与 python-dotenv

`.env` 文件存放配置，**不提交 Git**（已在 `.gitignore`）。模板见 `.env.example`：

```bash
cp .env.example .env
```

**MOCK_MODE**：`true` 时用预置数据；`false` 时走真实 `input()`。课堂默认 `true`。

---
## 7. 【下午·项目实战】

> 工作目录：`agenthub-course`。已激活 `.venv` 后再执行 Python 命令。

### 7.1 第一步：创建虚拟环境并安装依赖

```bash
cd agenthub-course
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

验证：

```bash
python3 -c "from dotenv import load_dotenv; print('dotenv OK')"
```

---

### 7.2 第二步：创建 `.gitignore` 与 `.env`

**路径**：`agenthub-course/.gitignore`

```
# Python 虚拟环境
.venv/
venv/

# 字节码缓存
__pycache__/
*.py[cod]
*$py.class

# 环境变量（含敏感信息，不提交仓库）
.env

# 测试与工具缓存
.pytest_cache/
.mypy_cache/

# 编辑器
.idea/
.vscode/
*.swp
```

**路径**：`agenthub-course/.env.example`（完整内容见仓库，复制为 `.env`）

```bash
cp .env.example .env
```

**逐段解析**：`.env` 被 git 忽略，避免 API Key 泄露；`.env.example` 提交仓库作为模板。

---

### 7.3 第三步：`agenthub/common/env_loader.py`

**完整代码**见仓库 `agenthub/common/env_loader.py`（课件与仓库一致，全量复制）。

**核心 API**：

| 函数 | 作用 |
|---|---|
| `get_project_root()` | 返回 agenthub-course 根路径 |
| `load_project_env()` | 加载 `.env` |
| `get_env(key, default)` | 读环境变量 |
| `is_mock_mode()` | 判断 MOCK_MODE 是否开启 |

**为什么用 `pathlib.Path`？** 比字符串拼接路径更跨平台；`parents[2]` 从当前文件位置反推项目根。

---

### 7.4 第四步：`agenthub/common/input_helper.py`

提供 `safe_input(prompt, default)`：

- 终端交互时等价于 `input()` + 默认值
- 管道输入时读 `stdin`，供 `verify_day02.sh` 自动化

---

### 7.5 第五步：`agenthub/scripts/show_config.py`

**运行**：

```bash
python3 agenthub/scripts/show_config.py
```

**预期关键输出**：

```
MOCK_MODE  ：开启（预置数据）
公司中文名 ：宏远制造集团
✅ 配置加载成功！
```

**路径引导（文件顶部，必须先于 import agenthub）**：

```python
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
```

**新手报错**：`ModuleNotFoundError: No module named 'agenthub'` → 检查是否把上述 5 行放在文件最前。

---

### 7.6 第六步：`agenthub/scripts/employee_onboard.py`

**Mock 模式运行**（`.env` 中 `MOCK_MODE=true`）：

```bash
python3 agenthub/scripts/employee_onboard.py
```

预期输出含：`姓名：王芳`、`数据来源：MOCK`、`✅ 入职登记完成！`

**交互模式**（临时关闭 Mock）：

```bash
MOCK_MODE=false python3 agenthub/scripts/employee_onboard.py
```

按提示输入姓名、部门等。

**管道自动化**：

```bash
printf '李雷\n生产制造部\nHY-2026-099\n2026-07-22\n' | MOCK_MODE=false python3 agenthub/scripts/employee_onboard.py
```

---

### 7.7 第七步：playground/day02 练习（01-04）

| 文件 | 主题 |
|---|---|
| `01_variables_types.py` | 四种类型与 type() |
| `02_input_demo.py` | input 与 safe_input |
| `03_type_convert.py` | int/float/str/bool 转换 |
| `04_employee_interactive.py` | Day 1 欢迎卡交互升级版 |

**与 Day 1 衔接**：`04_employee_interactive.py` 对应 `playground/day01/03_employee_welcome.py`，保留相同框线样式，新增输入。

---

### 7.8 第八步：全链路验证脚本

**路径**：`tools/verify_day02.sh`

```bash
bash tools/verify_day02.sh
```

脚本自动完成 8 步：Python 版本 → venv → pip → .env → Day1 回归 → Day2 练习 → Mock 模式 → 管道交互。

**预期最后一行**：

```
✅ Day 2 全链路验证 100% 通过
```

---

## 8. 【运行验证】

### 8.1 标准验证命令（按顺序）

```bash
cd agenthub-course
source .venv/bin/activate

python3 playground/day02/01_variables_types.py
python3 playground/day02/02_input_demo.py
python3 playground/day02/03_type_convert.py
python3 playground/day02/04_employee_interactive.py
python3 agenthub/scripts/show_config.py
python3 agenthub/scripts/employee_onboard.py
bash tools/verify_day02.sh
```

### 8.2 Day 1 回归（必须仍通过）

```bash
python3 agenthub/scripts/welcome.py
```

应仍看到 Day 1 横幅与 `✅ AgentHub 欢迎脚本执行成功！`

### 8.3 `01_variables_types.py` 预期输出（节选）

```
【整数 int】
  员工总数 employee_count = 8000
  类型 type() = <class 'int'>
...
【布尔 bool】
  设备在线 is_online = True
```

---

## 9. 【Git 操作实录】

```bash
git checkout -b feature/day02-variables-env
git add .
git commit -m "feat(day02): 变量类型、.env 配置与员工入职脚本 v0.0.2"
git push -u origin feature/day02-variables-env
```

**MR 标题**：`feat(day02): Day 2 - 变量、类型与 .env 配置`

**模拟评审 — 张工（架构师）**：

> `env_loader` 抽象合理，MOCK_MODE 与 ADR-003 对齐。`sys.path` 引导是 Day 2 权宜之计，Day 23 改标准包安装。Approve ✅

**模拟评审 — 刘芳（IT 部长）**：

> 入职脚本 Mock 模式适合培训室无网络场景，交互模式满足人事现场录入。Approve ✅

---

## 10. 【课堂笔记·思维导图】

```mermaid
mindmap
  root((Day2 变量与配置))
    环境
      venv虚拟环境
      pip安装依赖
      requirements.txt
    配置
      dotenv
      env文件
      MOCK_MODE
      env_loader
    类型
      int float str bool
      type函数
      类型转换
    输入
      input返回str
      safe_input
      管道测试
    交付
      show_config.py
      employee_onboard.py
      verify_day02.sh
```

---

## 11. 【常见问题 FAQ】

### Q1：`python3 -m venv .venv` 报 ensurepip is not available

**解法**：`sudo apt install python3.12-venv`（把 3.12 换成你的版本），删除 `.venv` 后重建。

### Q2：`ModuleNotFoundError: No module named 'dotenv'`

**解法**：未激活 venv 或未 pip install。执行 `source .venv/bin/activate && pip install -r requirements.txt`。

### Q3：`ModuleNotFoundError: No module named 'agenthub'`

**解法**：平台脚本顶部缺少 `sys.path` 引导 5 行；或不在 `agenthub-course` 目录运行。

### Q4：修改 `.env` 后配置未变

**解法**：确认修改的是项目根目录 `.env`；`load_dotenv(override=False)` 下系统环境变量优先，可 `export MOCK_MODE=false` 临时覆盖。

### Q5：`input()` 后程序像「卡住」

**解法**：正常，等待键盘输入。自动化测试用管道：`printf '姓名\n' | python3 script.py`。

### Q6：`TypeError: can only concatenate str (not "int") to str`

**解法**：用 `str()` 转换，复习 Day 1 + 今日 `03_type_convert.py`。

### Q7：Day 1 `welcome.py` 还要装 dotenv 吗？

**解法**：不需要。`welcome.py` 仍纯标准库；仅 Day 2 新脚本依赖 dotenv。

---

## 12. 【课后作业】

见 **`homework.md`**（5 题）与 **`homework_answer.md`**（完整代码）。

---

## 附录 A：Day 2 新增文件清单

| 路径 | 说明 |
|---|---|
| `.gitignore` | 忽略 .venv / .env |
| `.env.example` | 环境变量模板 |
| `agenthub/__init__.py` | 包标识 |
| `agenthub/common/env_loader.py` | 配置加载 |
| `agenthub/common/input_helper.py` | 安全输入 |
| `agenthub/common/bootstrap.py` | 路径引导（备用） |
| `agenthub/scripts/show_config.py` | 配置查看 |
| `agenthub/scripts/employee_onboard.py` | 入职登记 |
| `playground/day02/01-07` | 练习与作业参考 |
| `tools/verify_day02.sh` | 全链路验证 |

---

## 附录 B：与 Day 1 命名对照（禁止改名）

| Day 1 | Day 2 关系 |
|---|---|
| `COMPANY_NAME_CN` in welcome.py | 同步写入 .env，env_loader 读取 |
| `03_employee_welcome.py` | 升级为 `04_employee_interactive.py` |
| `welcome.py` | 保持不变，每日回归 |

---

## 附录 C：讲师自检清单

- [ ] 12 章节齐全，字数 ≥ 20000
- [ ] `bash tools/verify_day02.sh` 8/8 通过
- [ ] Day 1 四个脚本仍可通过
- [ ] 作业 05-07 可运行
- [ ] PROGRESS.md 与 4 个记忆文件已更新

**恭喜完成 Day 2！Day 3 将学习 f-string 与运算符，让字符串格式化更优雅。**

---

## 附录 D：下午实战「全量代码库」（必须逐字复制）

以下代码与仓库文件 **100% 一致**。讲师按顺序创建文件、粘贴、保存、运行。

### D.1 `agenthub/common/env_loader.py`（全量）

```python
"""
环境变量加载工具。

使用 python-dotenv 从项目根目录读取 .env 文件。
MOCK_MODE=true 时，业务脚本应返回预置数据，保证课堂无 Key 也能演示。

用法:
    from agenthub.common.env_loader import get_env, is_mock_mode, load_project_env
"""

import os
from pathlib import Path

from dotenv import load_dotenv


def get_project_root() -> Path:
    """
    返回 agenthub-course 项目根目录。

    本文件路径: agenthub/common/env_loader.py
    parents[0]=common, parents[1]=agenthub, parents[2]=agenthub-course
    """
    return Path(__file__).resolve().parents[2]


def load_project_env() -> bool:
    """
    加载项目根目录下的 .env 文件。

    Returns:
        bool: 是否成功找到并加载 .env（文件不存在时返回 False，不抛异常）
    """
    env_path = get_project_root() / ".env"
    # override=False：系统环境变量优先，便于 CI 注入
    return load_dotenv(dotenv_path=env_path, override=False)


def get_env(key: str, default: str = "") -> str:
    """
    读取环境变量；自动触发 .env 加载。

    Args:
        key: 变量名，如 MOCK_MODE
        default: 未设置时的默认值

    Returns:
        str: 环境变量值
    """
    load_project_env()
    value = os.getenv(key)
    if value is None:
        return default
    return value


def is_mock_mode() -> bool:
    """
    判断是否为 Mock 降级模式。

    MOCK_MODE 为 true/1/yes/on（不区分大小写）时返回 True。
    课堂默认 true，无 API Key 亦可完整演示。
    """
    raw = get_env("MOCK_MODE", "true").strip().lower()
    return raw in ("true", "1", "yes", "on")
```

**逐段解析**：

- `from dotenv import load_dotenv`：Day 2 首次使用第三方库，必须先 `pip install python-dotenv==1.0.1`。
- `get_project_root()`：用 `__file__` 定位当前模块路径，是 Python 项目找配置文件的通用技巧。
- `override=False`：若终端已 `export MOCK_MODE=false`，则优先用终端值，方便课堂临时切换而不用改文件。

---

### D.2 `agenthub/common/input_helper.py`（全量）

```python
"""
安全输入工具。

封装 input()，在非交互环境（管道、CI）下使用默认值，便于自动化测试。
"""

import sys


def safe_input(prompt: str, default: str = "") -> str:
    """
    获取用户输入；非 TTY 时从 stdin 读一行或使用默认值。

    Args:
        prompt: 显示给用户的提示文字
        default: 用户直接回车或 stdin 为空时的默认值

    Returns:
        str: 去掉首尾空白的输入结果
    """
    # isatty() 为 False 表示输入来自管道/重定向，而非真人键盘
    if not sys.stdin.isatty():
        line = sys.stdin.readline()
        if line:
            cleaned = line.strip()
            if cleaned:
                return cleaned
        return default

    typed = input(prompt).strip()
    if typed:
        return typed
    return default
```

**为什么需要 safe_input？** 普通 `input()` 在 `verify_day02.sh` 管道测试时会阻塞等待键盘。`sys.stdin.isatty()` 判断是否为真人终端：否 → 读管道第一行。

---

### D.3 `agenthub/scripts/show_config.py`（全量）

```python
"""
AgentHub 配置查看脚本。

演示从 .env 读取环境变量，并展示 MOCK_MODE 状态。

用法（在 agenthub-course 目录下，已激活虚拟环境）:
    python3 agenthub/scripts/show_config.py
"""

import sys
from pathlib import Path

# 必须先加入项目根目录，再 import agenthub（Day 2 尚未 pip install -e .）
_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.env_loader import get_env, get_project_root, is_mock_mode


def main() -> None:
    """打印当前加载的环境配置。"""
    root = get_project_root()
    mock = is_mock_mode()

    print("==================================================")
    print("  AgentHub 配置查看（Day 2）")
    print("==================================================")
    print("")
    print("  项目根目录：" + str(root))
    print("  MOCK_MODE  ：" + ("开启（预置数据）" if mock else "关闭（真实/交互）"))
    print("  APP_ENV    ：" + get_env("APP_ENV", "development"))
    print("  公司中文名 ：" + get_env("COMPANY_NAME_CN", "宏远制造集团"))
    print("  总部城市   ：" + get_env("HEADQUARTERS", "苏州"))
    print("  默认部门   ：" + get_env("DEFAULT_DEPARTMENT", "信息技术部"))
    print("")
    if mock:
        print("  提示：MOCK_MODE=true，业务脚本将使用预置员工数据。")
    else:
        print("  提示：MOCK_MODE=false，业务脚本将等待键盘输入。")
    print("")
    print("✅ 配置加载成功！")


if __name__ == "__main__":
    main()
```

---

### D.4 `agenthub/scripts/employee_onboard.py`（全量）

```python
"""
宏远制造集团 —— 员工入职登记脚本（Day 2 交付）。

功能：
  - 从 .env 读取公司名称、默认部门
  - MOCK_MODE=true 时使用预置员工信息
  - MOCK_MODE=false 时通过 input 交互录入

用法:
    python3 agenthub/scripts/employee_onboard.py

自动化测试（管道模拟输入）:
    printf '李雷\\n生产制造部\\n' | python3 agenthub/scripts/employee_onboard.py
"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.env_loader import get_env, is_mock_mode
from agenthub.common.input_helper import safe_input


def get_employee_data() -> dict:
    """
    获取员工入职信息。

    Mock 模式返回预置字典；否则通过 safe_input 交互采集。
    """
    company = get_env("COMPANY_NAME_CN", "宏远制造集团")
    default_dept = get_env("DEFAULT_DEPARTMENT", "信息技术部")

    if is_mock_mode():
        return {
            "company": company,
            "name": "王芳",
            "department": default_dept,
            "employee_id": "HY-2026-MOCK-001",
            "onboard_date": "2026-07-22",
            "source": "MOCK",
        }

    print("")
    print("【交互模式】请按提示输入员工信息（直接回车使用默认值）")
    print("")

    name = safe_input("  请输入姓名：", "新员工")
    department = safe_input("  请输入部门（默认 " + default_dept + "）：", default_dept)
    employee_id = safe_input("  请输入工号：", "HY-2026-NEW")
    onboard_date = safe_input("  请输入入职日期（YYYY-MM-DD）：", "2026-07-22")

    return {
        "company": company,
        "name": name,
        "department": department,
        "employee_id": employee_id,
        "onboard_date": onboard_date,
        "source": "INPUT",
    }


def print_welcome_card(data: dict) -> None:
    """根据员工数据打印入职欢迎卡。"""
    print("")
    print("╔════════════════════════════════════╗")
    print("║      " + data["company"] + " · 入职欢迎卡      ║")
    print("╠════════════════════════════════════╣")
    print("║  姓名：" + data["name"])
    print("║  部门：" + data["department"])
    print("║  工号：" + data["employee_id"])
    print("║  入职日期：" + data["onboard_date"])
    print("║  数据来源：" + data["source"])
    print("╠════════════════════════════════════╣")
    print("║  欢迎加入宏远，期待与你共创 AgentHub！ ║")
    print("╚════════════════════════════════════╝")


def main() -> None:
    """程序主入口。"""
    print("==================================================")
    print("  AgentHub 员工入职登记 v0.0.2-day02")
    print("==================================================")

    data = get_employee_data()
    print_welcome_card(data)

    print("")
    print("✅ 入职登记完成！")


if __name__ == "__main__":
    main()
```

**与 Day 1 对比**：Day 1 `03_employee_welcome.py` 写死 `employee_name = "张晓梅"`；本脚本 `get_employee_data()` 按 MOCK/INPUT 分支动态生成字典，再交给 `print_welcome_card()` 打印——这是「数据与展示分离」的雏形。

---

### D.5 `playground/day02/01_variables_types.py`（全量）

```python
"""
练习 01：变量与四种基本数据类型。

学习目标：
  - 理解变量赋值与 type()
  - 掌握 int / float / str / bool

运行:
    python3 playground/day02/01_variables_types.py
"""


def main() -> None:
    """演示宏远业务场景中的四种基本类型。"""
    employee_count = 8000
    ticket_id = 12001
    machine_rate = 96.5
    temperature = 36.8
    company_name = "宏远制造集团"
    department = "生产制造部"
    is_online = True
    is_shutdown = False

    print("=== 宏远数据类型演示 ===")
    print("")
    print("【整数 int】")
    print("  员工总数 employee_count =", employee_count)
    print("  类型 type() =", type(employee_count))
    print("")
    print("【浮点数 float】")
    print("  设备稼动率 machine_rate =", machine_rate)
    print("  类型 type() =", type(machine_rate))
    print("")
    print("【字符串 str】")
    print("  公司名称 company_name =", company_name)
    print("  类型 type() =", type(company_name))
    print("")
    print("【布尔 bool】")
    print("  设备在线 is_online =", is_online)
    print("  设备停机 is_shutdown =", is_shutdown)
    print("  类型 type() =", type(is_online))


if __name__ == "__main__":
    main()
```

---

### D.6 `playground/day02/02_input_demo.py`（全量）

```python
"""
练习 02：input() 用户输入。

学习目标：
  - 使用 input() 获取键盘输入（返回 str）
  - 理解输入永远是字符串

运行（交互）:
    python3 playground/day02/02_input_demo.py

运行（管道模拟，供自动化测试）:
    printf '张晓梅\\n' | python3 playground/day02/02_input_demo.py
"""

import sys


def safe_input(prompt: str, default: str = "") -> str:
    """安全输入：非 TTY 时读 stdin 或使用默认值。"""
    if not sys.stdin.isatty():
        line = sys.stdin.readline()
        if line and line.strip():
            return line.strip()
        return default
    typed = input(prompt).strip()
    return typed if typed else default


def main() -> None:
    """模拟宏远工单登记员录入工单标题。"""
    print("=== 宏远工单登记 ===")
    print("")

    operator = safe_input("请输入登记员姓名：", "默认登记员")
    title = safe_input("请输入工单标题：", "设备例行保养")

    print("")
    print("登记成功！")
    print("  登记员：" + operator)
    print("  工单标题：" + title)
    print("  标题类型：" + str(type(title)))


if __name__ == "__main__":
    main()
```

---

### D.7 `playground/day02/03_type_convert.py`（全量）

```python
"""
练习 03：类型转换 int() / float() / str() / bool()。

学习目标：
  - 在不同类型间显式转换
  - 理解转换失败会抛 ValueError

运行:
    python3 playground/day02/03_type_convert.py
"""


def main() -> None:
    """演示宏远产线数据采集中的类型转换。"""
    count_str = "150"
    rate_str = "98.6"
    flag_str = "1"

    count_int = int(count_str)
    rate_float = float(rate_str)
    flag_bool = bool(int(flag_str))

    print("=== 类型转换演示 ===")
    print("")
    print("原始字符串 count_str =", repr(count_str))
    print("转 int 后 =", count_int, "类型", type(count_int))
    print("")
    print("原始字符串 rate_str =", repr(rate_str))
    print("转 float 后 =", rate_float, "类型", type(rate_float))
    print("")
    print("原始字符串 flag_str =", repr(flag_str))
    print("转 bool 后 =", flag_bool, "类型", type(flag_bool))
    print("")

    summary = "今日产量 " + str(count_int) + " 件，稼动率 " + str(rate_float) + "%"
    print(summary)


if __name__ == "__main__":
    main()
```

---

### D.8 `playground/day02/04_employee_interactive.py`（全量）

```python
"""
练习 04：交互式员工欢迎卡（Day 1 练习 03 升级版）。

对比 Day 1：
  - Day 1 playground/day01/03_employee_welcome.py 使用硬编码变量
  - Day 2 本脚本通过 input 动态获取姓名与部门

运行（交互）:
    python3 playground/day02/04_employee_interactive.py

运行（管道）:
    printf '赵强\\n品质管理部\\n' | python3 playground/day02/04_employee_interactive.py
"""

import sys


def safe_input(prompt: str, default: str = "") -> str:
    """安全输入，支持管道测试。"""
    if not sys.stdin.isatty():
        line = sys.stdin.readline()
        if line and line.strip():
            return line.strip()
        return default
    typed = input(prompt).strip()
    return typed if typed else default


def main() -> None:
    """打印交互式入职欢迎卡。"""
    print("=== 宏远入职欢迎卡（交互版）===")
    print("")

    employee_name = safe_input("请输入员工姓名：", "张晓梅")
    department = safe_input("请输入所属部门：", "信息技术部")
    employee_id = "HY-2026-002"
    onboard_date = "2026-07-22"

    print("")
    print("╔════════════════════════════════════╗")
    print("║      宏远制造集团 · 入职欢迎卡      ║")
    print("╠════════════════════════════════════╣")
    print("║  姓名：" + employee_name)
    print("║  部门：" + department)
    print("║  工号：" + employee_id)
    print("║  入职日期：" + onboard_date)
    print("╠════════════════════════════════════╣")
    print("║  欢迎加入宏远，期待与你共创 AgentHub！ ║")
    print("╚════════════════════════════════════╝")


if __name__ == "__main__":
    main()
```

---

## 附录 E：`.env.example` 全量与字段说明

```
MOCK_MODE=true
COMPANY_NAME_CN=宏远制造集团
COMPANY_NAME_EN=Hongyuan Manufacturing Group
HEADQUARTERS=苏州
DEFAULT_DEPARTMENT=信息技术部
APP_ENV=development
```

| 变量 | 说明 | 与 Day 1 关系 |
|---|---|---|
| MOCK_MODE | Mock 降级开关 | 新引入，ADR-003 |
| COMPANY_NAME_CN | 公司中文名 | 同 welcome.py 常量 |
| COMPANY_NAME_EN | 公司英文名 | 同 welcome.py |
| HEADQUARTERS | 总部城市 | 同 welcome.py |
| DEFAULT_DEPARTMENT | 默认部门 | 新引入 |
| APP_ENV | 环境标识 | 新引入，Day 23 后端沿用 |

复制命令：`cp .env.example .env`

---

## 附录 F：全链路验证脚本说明（tools/verify_day02.sh）

本脚本共 **8 个检查点**，任何一步失败会以非零退出码终止，便于 CI 集成：

| 步骤 | 检查内容 | 失败常见原因 |
|---|---|---|
| 1/8 | Python ≥ 3.10 | 系统 Python 过旧 |
| 2/8 | 创建并激活 .venv | 未安装 python3-venv |
| 3/8 | pip install requirements | 网络或 pip 未升级 |
| 4/8 | .env 含 MOCK_MODE | 未 cp .env.example |
| 5/8 | Day 1 四脚本回归 | 误删 welcome.py |
| 6/8 | Day 2 playground | 语法错误或路径错误 |
| 7/8 | Mock 模式平台脚本 | env_loader 或 dotenv 问题 |
| 8/8 | 管道 + MOCK_MODE=false | safe_input 逻辑错误 |

**课堂收尾仪式**：全班一起运行 `bash tools/verify_day02.sh`，屏幕显示 `100% 通过` 再下课。

---

## 附录 G：Windows 讲师专项指南

| 操作 | Linux/macOS | Windows PowerShell |
|---|---|---|
| 激活 venv | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |
| 管道测试 | `printf 'a\nb\n' \| python3 script.py` | `'a','b' \| python script.py` 或手动交互 |
| 安装 venv 支持 | `apt install python3-venv` | 安装 Python 时勾选 venv |

PowerShell 执行策略若阻止激活脚本：`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

---

## 附录 H：Day 3 衔接预告

Day 3 将在今日基础上引入：

- **f-string**：`f"员工 {name} 入职"` 替代繁琐 `+ str()`
- **算术运算符**：`+ - * / // % **` 用于产量统计
- **比较运算符**：为 Day 4 的 `if` 分支做准备

请保持 `env_loader.py` 的 `get_env` / `is_mock_mode` 接口不变，后续模块将继续引用。

