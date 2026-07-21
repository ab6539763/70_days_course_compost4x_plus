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
