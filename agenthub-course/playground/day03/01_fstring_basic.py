"""
练习 01：f-string 基础。

学习目标：
  - 使用 f"..." 在字符串中嵌入变量
  - 对比 Day 2 的 + str() 拼接写法

运行:
    python3 playground/day03/01_fstring_basic.py
"""


def main() -> None:
    """演示 f-string 基础用法。"""
    company = "宏远制造集团"
    workshop = "第三生产车间"
    employee_name = "张晓梅"

    # Day 2 写法（仍正确，但繁琐）
    old_style = "欢迎 " + employee_name + " 加入 " + company
    print("【Day 2 拼接】", old_style)

    # Day 3 推荐写法
    new_style = f"欢迎 {employee_name} 加入 {company} 的 {workshop}"
    print("【Day 3 f-string】", new_style)

    # 表达式可直接写在花括号内
    today = 150
    yesterday = 142
    print(f"今日 {today} 件，昨日 {yesterday} 件，增量 {today - yesterday}")


if __name__ == "__main__":
    main()
