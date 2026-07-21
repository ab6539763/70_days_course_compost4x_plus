"""
练习 03：算术运算符。

学习目标：
  + - * / // % **

运行:
    python3 playground/day03/03_arithmetic_ops.py
"""


def main() -> None:
    """演示宏远产量统计中的算术运算。"""
    today = 150
    yesterday = 142
    target = 160
    hours = 8

    print("=== 宏远第三车间 · 算术运算 ===")
    print(f"加法 today + 10 = {today + 10}")
    print(f"减法 today - yesterday = {today - yesterday}")
    print(f"乘法 today * 2 = {today * 2}")
    print(f"除法 today / target = {today / target}")
    print(f"整除 today // hours = {today // hours}（时产整数）")
    print(f"取余 today % hours = {today % hours}（余数）")
    print(f"幂运算 2 ** 3 = {2 ** 3}")

    # 平均完成率（浮点除法）
    avg_needed = target / hours
    print(f"每小时需完成（目标/工时）= {avg_needed:.2f} 件")


if __name__ == "__main__":
    main()
