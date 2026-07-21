# Day 2 课后作业

> 请先 `cd agenthub-course` 并 `source .venv/bin/activate`（Windows: `.venv\Scripts\activate`）

---

## 一、概念题（2 道）

### 1. 为什么 `input()` 的返回值永远是 `str`？宏远工单系统里若要把用户输入的「产量」做加法，必须先做什么？

### 2. 解释 `MOCK_MODE=true` 在 AgentHub 项目中的作用。课堂演示时为什么建议默认开启？

---

## 二、编码题（2 道）

### 3. 产量计算器

在 `playground/day02/` 新建 `05_production_calc.py`：

- 用变量存储今日产量 `150`（int）和昨日产量 `142`（int）
- 计算增量并 `print` 输出：`今日产量 150，昨日 142，增量 8`
- 必须使用 `str()` 拼接，不使用 f-string

### 4. 环境变量问候

在 `playground/day02/` 新建 `06_env_greeting.py`：

- 使用与平台相同的路径技巧导入 `agenthub.common.env_loader`
- 读取 `COMPANY_NAME_CN` 并打印：`您好，欢迎加入【宏远制造集团】！`（公司名来自 .env）

---

## 三、项目扩展题（1 道）

### 5. 扩展入职脚本

复制 `agenthub/scripts/employee_onboard.py` 的思路，在 `playground/day02/` 新建 `07_custom_onboard.py`：

1. 支持 `MOCK_MODE=false` 时多问一项「手机号」
2. Mock 模式手机号固定为 `13800000000`
3. 欢迎卡中打印手机号
4. 提供管道测试命令注释

---

## 提交检查清单

- [ ] 概念题已书写
- [ ] `05_production_calc.py` 输出正确
- [ ] `06_env_greeting.py` 能读取 .env
- [ ] `07_custom_onboard.py` Mock 与管道模式均可运行
