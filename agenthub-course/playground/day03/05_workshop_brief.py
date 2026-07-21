"""
练习 05：综合 —— 产线简报生成器。

学习目标：
  综合运用 f-string + 算术 + 比较

运行:
    python3 playground/day03/05_workshop_brief.py
"""


def main() -> None:
    """生成第三生产车间文字简报。"""
    workshop = "第三生产车间"
    today = 150
    yesterday = 142
    target = 160
    hours = 8

    delta = today - yesterday
    rate = today / target * 100
    per_hour = today // hours

    print("============================================")
    print(f"  {workshop} · 班后简报")
    print("============================================")
    print(f"  今日产量：{today} 件")
    print(f"  昨日产量：{yesterday} 件")
    print(f"  日增量  ：{delta} 件")
    print(f"  目标完成率：{rate:.1f}%")
    print(f"  时产（整除）：{per_hour} 件/小时")
    print(f"  是否超昨日：{today > yesterday}")
    print(f"  是否达目标：{today >= target}")
    print("============================================")


if __name__ == "__main__":
    main()
