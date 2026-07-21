"""
练习 01：变量与四种基本数据类型。

学习目标：
  - 理解变量赋值与 type()
  - 掌握 int / float / str / bool

运行:
    python3 playground/day02/01_variables_types.py
"""


def main() -> None:
    """演示宏远业务场景中的四种基本类型。"""
    # int：整数，如员工数量、工单编号
    employee_count = 8000
    ticket_id = 12001

    # float：浮点数，如设备稼动率、温度
    machine_rate = 96.5
    temperature = 36.8

    # str：字符串，如公司名、部门名
    company_name = "宏远制造集团"
    department = "生产制造部"

    # bool：布尔值，仅 True / False，如设备是否在线
    is_online = True
    is_shutdown = False

    print("=== 宏远数据类型演示 ===")
    print("")
    print("【整数 int】")
    print("  员工总数 employee_count =", employee_count)
    print("  类型 type() =", type(employee_count))
    print("")
    print("【浮点数 float】")
    print("  设备稼动率 machine_rate =", machine_rate)
    print("  类型 type() =", type(machine_rate))
    print("")
    print("【字符串 str】")
    print("  公司名称 company_name =", company_name)
    print("  类型 type() =", type(company_name))
    print("")
    print("【布尔 bool】")
    print("  设备在线 is_online =", is_online)
    print("  设备停机 is_shutdown =", is_shutdown)
    print("  类型 type() =", type(is_online))


if __name__ == "__main__":
    main()
