# Day 3 课后作业

---

## 一、概念题（2 道）

### 1. f-string 中 `{rate:.2f}` 的 `:.2f` 是什么意思？宏远稼动率 96.567 输出成什么？

### 2. `//` 和 `/` 对整数 150 和 8 做运算，结果分别是什么类型、什么值？

---

## 二、编码题（2 道）

### 3. 工单标题格式化

新建 `playground/day03/06_ticket_title.py`，用 f-string 输出：

```
[HY-0007] 第三生产车间 · 设备例行保养（优先级：高）
```

变量：`ticket_id=7`，`workshop="第三生产车间"`，`title="设备例行保养"`，`priority="高"`

### 4. 产量达标预判

新建 `playground/day03/07_target_check.py`，给定 `today=150`，`target=160`，用比较运算符打印三行 bool 结果（不用 if）。

---

## 三、项目扩展题（1 道）

### 5. 扩展 production_report

在 `playground/day03/` 新建 `08_extra_report.py`，调用 `agenthub.common.text_format.format_production_summary`，传入自定义参数并 print；再 print 一行 `format_compare_result` 的结果。

---

## 检查清单

- [ ] 06/07/08 三个脚本均可运行
- [ ] 08 能正确 import text_format
