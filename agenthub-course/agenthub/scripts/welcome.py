"""
AgentHub 项目启动欢迎脚本。

本脚本是宏远制造集团 AgentHub 平台的第一行"可运行代码"。
Day 1 仅使用 print 输出，不依赖任何第三方库。

用法（在 agenthub-course 目录下执行）:
    python3 agenthub/scripts/welcome.py
"""

# 宏远制造集团 —— 课程贯穿全线的虚构甲方信息
COMPANY_NAME_CN = "宏远制造集团"
COMPANY_NAME_EN = "Hongyuan Manufacturing Group"
EMPLOYEE_COUNT = 8000
HEADQUARTERS = "苏州"
INDUSTRY = "智能制造 / 精密零部件"
PROJECT_NAME = "AgentHub 企业级 AI 平台"


def print_banner() -> None:
    """
    打印 AgentHub 项目启动横幅。

    使用三引号字符串拼接多行文本，便于在终端呈现整齐的视觉效果。
    为什么不用多个 print？—— 多行内容放在一个字符串里更易维护边框对齐。
    """
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║     █████╗  ██████╗ ███████╗███╗   ██╗████████╗              ║
║    ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝              ║
║    ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║                 ║
║    ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║                 ║
║    ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║                 ║
║    ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝                 ║
║                        H U B                                 ║
║                                                              ║
║          智汇云链科技 · 企业级 Agent 平台 v0.0.1-day01        ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""
    print(banner)


def print_client_info() -> None:
    """
    打印甲方（宏远制造集团）基本信息。

    Day 1 数据硬编码在脚本中；Day 10 将改为从 JSON 文件读取。
    """
    print("【甲方信息】")
    print("  公司中文名：" + COMPANY_NAME_CN)
    print("  公司英文名：" + COMPANY_NAME_EN)
    print("  员工规模  ：" + str(EMPLOYEE_COUNT) + " 人")
    print("  总部城市  ：" + HEADQUARTERS)
    print("  所属行业  ：" + INDUSTRY)
    print("")


def print_project_info() -> None:
    """打印本期建设项目说明。"""
    print("【本期项目】")
    print("  项目名称：" + PROJECT_NAME)
    print("  建设方式：分期采购，按业务痛点迭代交付")
    print("  当前阶段：第 1 期 —— Python 基础与数据处理脚本")
    print("  今日里程碑：完成项目脚手架与首个可运行脚本")
    print("")


def print_next_steps() -> None:
    """打印后续学习路线预告，帮助讲师建立全局视野。"""
    print("【学习路线预告】")
    print("  Day 1-14  : Python 基础 → 命令行 AI 工单助手 v0.1")
    print("  Day 15-24 : Prompt/API/Web → AgentHub v0.5 Web 对话平台")
    print("  Day 25-38 : RAG → AgentHub v1.0 企业知识库问答")
    print("  Day 39-50 : Agent → AgentHub v2.0 多 Agent 智能办公")
    print("  Day 51-57 : 微调部署 → AgentHub v2.5 私有化全容器化")
    print("  Day 58-70 : 毕业设计 —— 宏远财报分析系统")
    print("")
    print("✅ AgentHub 欢迎脚本执行成功！明天见，Day 2！")


def main() -> None:
    """
    程序主入口。

    Python 约定：直接运行本文件时 __name__ 等于 "__main__"，
    此时调用 main()；被其他模块 import 时不会自动执行。
  Day 7 会详细讲解此机制，今天先照抄使用即可。
    """
    print_banner()
    print_client_info()
    print_project_info()
    print_next_steps()


# 以下两行是 Python 脚本的"标准结尾"，每天写可执行脚本都会看到
if __name__ == "__main__":
    main()
