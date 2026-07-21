"""
作业 3：产量计算器。

运行: python3 playground/day02/05_production_calc.py
"""


def main() -> None:
    """计算今日与昨日产量增量。"""
    today_count = 150
    yesterday_count = 142
    delta = today_count - yesterday_count

    message = (
        "今日产量 "
        + str(today_count)
        + "，昨日 "
        + str(yesterday_count)
        + "，增量 "
        + str(delta)
    )
    print(message)


if __name__ == "__main__":
    main()
