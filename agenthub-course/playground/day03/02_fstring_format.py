"""
练习 02：f-string 格式说明符。

学习目标：
  - 控制小数位数 :.2f
  - 控制整数宽度 :04d
  - 百分比显示

运行:
    python3 playground/day03/02_fstring_format.py
"""


def main() -> None:
    """演示 f-string 格式化产线数据。"""
    machine_rate = 96.567
    ticket_id = 7
    completion = 0.9375

    # 保留 1 位小数
    print(f"设备稼动率：{machine_rate:.1f}%")

    # 保留 2 位小数
    print(f"设备稼动率（精确）：{machine_rate:.2f}%")

    # 整数补零到 4 位（工单编号常见格式）
    print(f"工单编号：HY-{ticket_id:04d}")

    # 百分比（先乘 100 再格式化）
    print(f"目标完成率：{completion * 100:.1f}%")


if __name__ == "__main__":
    main()
