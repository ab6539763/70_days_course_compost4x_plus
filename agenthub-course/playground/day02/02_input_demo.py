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
    """
    安全输入：非 TTY 时读 stdin 或使用默认值。

    Day 2 在练习中内联此函数；Day 3 起统一使用 agenthub.common.input_helper。
    """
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
