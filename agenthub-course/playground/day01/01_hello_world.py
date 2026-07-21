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
