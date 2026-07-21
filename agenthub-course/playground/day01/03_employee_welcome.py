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
    # 以下"常量"今天先当作固定文本使用，Day 2 会改为变量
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
