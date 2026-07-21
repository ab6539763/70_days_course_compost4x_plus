# 课程知识点索引 (Glossary)

> 按天记录已教授知识点。  
> 最后更新：Day 2

---

## Day 1（略，见上文 G001-G021）

---

## Day 2：变量、类型与 .env 配置

### 概念

| 编号 | 知识点 | 一句话解释 | 首次出现 |
|---|---|---|---|
| G022 | 虚拟环境 venv | 隔离项目依赖的独立 Python 环境 | Day 2 |
| G023 | pip | Python 包安装工具 | Day 2 |
| G024 | requirements.txt | 锁定依赖及版本的清单文件 | Day 2 |
| G025 | int 整数 | 无小数点的数字 | Day 2 |
| G026 | float 浮点数 | 带小数点的数字 | Day 2 |
| G027 | bool 布尔 | True / False | Day 2 |
| G028 | type() | 查看变量类型 | Day 2 |
| G029 | int() / float() / str() / bool() | 显式类型转换 | Day 2 |
| G030 | input() | 从键盘读取字符串 | Day 2 |
| G031 | safe_input() | 支持管道/默认值的输入封装 | Day 2 |
| G032 | .env 文件 | 存放环境变量配置的文本文件 | Day 2 |
| G033 | python-dotenv | 读取 .env 的第三方库 | Day 2 |
| G034 | MOCK_MODE | Mock 降级开关环境变量 | Day 2 |
| G035 | os.getenv | 读取环境变量（标准库） | Day 2 |
| G036 | pathlib.Path | 面向对象的路径操作 | Day 2 |
| G037 | sys.path | Python 模块搜索路径列表 | Day 2 |
| G038 | sys.stdin.isatty() | 判断是否为交互终端 | Day 2 |
| G039 | dict 字典（预告） | 键值对容器，Day 2 照抄使用 | Day 2 照抄 |
| G040 | 数据与展示分离 | 先组装 dict 再 print | Day 2 |

### 命令清单（新增）

| 命令 | 作用 |
|---|---|
| `python3 -m venv .venv` | 创建虚拟环境 |
| `source .venv/bin/activate` | 激活虚拟环境（Linux/macOS） |
| `pip install -r requirements.txt` | 安装依赖 |
| `cp .env.example .env` | 复制环境变量模板 |
| `bash tools/verify_day02.sh` | Day 2 全链路验证 |

### 未教授（后续天引入）

- f-string（Day 3）
- 条件语句 if（Day 4）
- 循环 for/while（Day 5-6）
- 函数 def 深入（Day 7）
- 列表与字典深入（Day 8-9）
