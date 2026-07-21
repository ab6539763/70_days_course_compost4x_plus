"""
练习 03：类型转换 int() / float() / str() / bool()。

学习目标：
  - 在不同类型间显式转换
  - 理解转换失败会抛 ValueError

运行:
    python3 playground/day02/03_type_convert.py
"""


def main() -> None:
    """演示宏远产线数据采集中的类型转换。"""
    # 从表单读到的都是字符串，计算前需转数字
    count_str = "150"
    rate_str = "98.6"
    flag_str = "1"

    count_int = int(count_str)
    rate_float = float(rate_str)
    flag_bool = bool(int(flag_str))

    print("=== 类型转换演示 ===")
    print("")
    print("原始字符串 count_str =", repr(count_str))
    print("转 int 后 =", count_int, "类型", type(count_int))
    print("")
    print("原始字符串 rate_str =", repr(rate_str))
    print("转 float 后 =", rate_float, "类型", type(rate_float))
    print("")
    print("原始字符串 flag_str =", repr(flag_str))
    print("转 bool 后 =", flag_bool, "类型", type(flag_bool))
    print("")

    # 拼接输出仍需 str()
    summary = "今日产量 " + str(count_int) + " 件，稼动率 " + str(rate_float) + "%"
    print(summary)
    print("")

    # 错误示范（注释掉，学员可自行取消注释观察报错）
    # int("宏远")  # ValueError: invalid literal for int()


if __name__ == "__main__":
    main()
