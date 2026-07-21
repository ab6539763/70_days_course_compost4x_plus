"""
练习 04：比较运算符。

学习目标：
  == != < > <= >=
  比较结果是 bool，为 Day 4 的 if 做准备

运行:
    python3 playground/day03/04_compare_ops.py
"""


def main() -> None:
    """演示产量比较，输出 True/False。"""
    today = 150
    yesterday = 142
    target = 160

    print("=== 产量比较（结果均为 bool）===")
    print(f"today == yesterday : {today == yesterday}")
    print(f"today != yesterday : {today != yesterday}")
    print(f"today > yesterday  : {today > yesterday}")
    print(f"today < target     : {today < target}")
    print(f"today >= 150       : {today >= 150}")
    print(f"today <= 160       : {today <= 160}")

    # 链式比较（Python 特色，今天先认识）
    print(f"142 < today < 160  : {142 < today < 160}")


if __name__ == "__main__":
    main()
