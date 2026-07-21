# Day 2 课后作业参考答案

---

## 一、概念题参考答案

### 1. input() 与类型转换

`input()` 的设计目标是接收用户键盘敲入的**文本**，因此返回值类型固定为 `str`，即使学员输入 `150`，程序拿到的是字符串 `"150"` 而非整数。

在宏远工单系统中若要对「产量」做加法，必须先 `int(产量字符串)` 或 `float(...)` 转成数字类型，否则会触发 `TypeError`（字符串不能与整数用 `+` 做数学加法）。

### 2. MOCK_MODE 的作用

`MOCK_MODE=true` 时，业务脚本使用**预置数据**而非真实 API 或强制键盘输入，保证：

- 课堂无 LLM API Key 也能演示完整流程
- CI/自动化脚本无需人工交互
- 讲师断网时仍可授课

课堂建议默认 `true`，待学员理解交互逻辑后，再演示改为 `false` 的真实输入场景。

---

## 二、编码题参考答案

### 3. `05_production_calc.py`

```python
"""
作业 3：产量计算器。

运行: python3 playground/day02/05_production_calc.py
"""


def main() -> None:
    """计算今日与昨日产量增量。"""
    today_count = 150
    yesterday_count = 142
    delta = today_count - yesterday_count

    message = (
        "今日产量 "
        + str(today_count)
        + "，昨日 "
        + str(yesterday_count)
        + "，增量 "
        + str(delta)
    )
    print(message)


if __name__ == "__main__":
    main()
```

### 4. `06_env_greeting.py`

```python
"""
作业 4：从 .env 读取公司名并问候。

运行: python3 playground/day02/06_env_greeting.py
"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.env_loader import get_env


def main() -> None:
    """打印基于环境变量的问候语。"""
    company = get_env("COMPANY_NAME_CN", "宏远制造集团")
    print("您好，欢迎加入【" + company + "】！")


if __name__ == "__main__":
    main()
```

---

## 三、项目扩展题参考答案

### 5. `07_custom_onboard.py`

```python
"""
作业 5：带手机号的入职登记。

Mock:
  python3 playground/day02/07_custom_onboard.py

管道:
  printf '李雷\\n生产部\\nHY-001\\n2026-07-22\\n13900001111\\n' | MOCK_MODE=false python3 playground/day02/07_custom_onboard.py
"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.env_loader import get_env, is_mock_mode
from agenthub.common.input_helper import safe_input


def main() -> None:
    """打印含手机号的欢迎卡。"""
    company = get_env("COMPANY_NAME_CN", "宏远制造集团")

    if is_mock_mode():
        name = "王芳"
        department = get_env("DEFAULT_DEPARTMENT", "信息技术部")
        employee_id = "HY-MOCK-007"
        onboard_date = "2026-07-22"
        phone = "13800000000"
    else:
        name = safe_input("姓名：", "新员工")
        department = safe_input("部门：", "信息技术部")
        employee_id = safe_input("工号：", "HY-NEW")
        onboard_date = safe_input("入职日期：", "2026-07-22")
        phone = safe_input("手机号：", "13800000000")

    print("")
    print("╔════════════════════════════════════╗")
    print("║  " + company + " · 入职欢迎卡")
    print("╠════════════════════════════════════╣")
    print("║  姓名：" + name)
    print("║  部门：" + department)
    print("║  工号：" + employee_id)
    print("║  入职：" + onboard_date)
    print("║  手机：" + phone)
    print("╚════════════════════════════════════╝")


if __name__ == "__main__":
    main()
```
