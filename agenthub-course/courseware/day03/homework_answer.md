# Day 3 课后作业参考答案

---

## 一、概念题

### 1. `:.2f`

表示以**浮点数**格式输出，**保留 2 位小数**。`96.567` 格式化为 `96.57`（四舍五入）。

### 2. `//` vs `/`

- `150 / 8` → `18.75`，类型 `float`
- `150 // 8` → `18`，类型 `int`（向下取整）

---

## 二、编码题

### 3. `06_ticket_title.py`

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

### 4. `07_target_check.py`

```python
"""作业 4：产量达标比较。"""


def main() -> None:
    today = 150
    target = 160
    print(f"today > target : {today > target}")
    print(f"today < target : {today < target}")
    print(f"today == target: {today == target}")


if __name__ == "__main__":
    main()
```

---

## 三、项目扩展题

### 5. `08_extra_report.py`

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
