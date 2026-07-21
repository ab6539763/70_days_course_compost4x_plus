"""
练习 06（作业）：个人化 AgentHub 欢迎脚本。

运行: python3 playground/day01/06_my_welcome.py
"""


def main() -> None:
    """打印带讲师信息的欢迎信息。"""
    instructor_name = "王老师"
    today = "2026-07-21"

    print("==================================================")
    print("  AgentHub · 70 天学习之旅")
    print("==================================================")
    print("")
    print("  讲师姓名：" + instructor_name)
    print("  今日日期：" + today)
    print("  甲方单位：宏远制造集团")
    print("  项目名称：AgentHub 企业级 AI 平台")
    print("")
    print("  我的期待：")
    print("  从零开始，70 天后能独立交付企业级 AI 应用！")
    print("")
    print("  加油！Day 1 完成！")
    print("==================================================")


if __name__ == "__main__":
    main()
