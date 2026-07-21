"""作业 4：产量达标比较。"""


def main() -> None:
    """打印比较结果。"""
    today = 150
    target = 160
    print(f"today > target : {today > target}")
    print(f"today < target : {today < target}")
    print(f"today == target: {today == target}")


if __name__ == "__main__":
    main()
