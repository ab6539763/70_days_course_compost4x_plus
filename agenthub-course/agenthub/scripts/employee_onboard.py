"""
宏远制造集团 —— 员工入职登记脚本（Day 2 交付）。

功能：
  - 从 .env 读取公司名称、默认部门
  - MOCK_MODE=true 时使用预置员工信息
  - MOCK_MODE=false 时通过 input 交互录入

用法:
    python3 agenthub/scripts/employee_onboard.py

自动化测试（管道模拟输入）:
    printf '李雷\\n生产制造部\\n' | python3 agenthub/scripts/employee_onboard.py
"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.env_loader import get_env, is_mock_mode
from agenthub.common.input_helper import safe_input


def get_employee_data() -> dict:
    """
    获取员工入职信息。

    Mock 模式返回预置字典；否则通过 safe_input 交互采集。
    """
    company = get_env("COMPANY_NAME_CN", "宏远制造集团")
    default_dept = get_env("DEFAULT_DEPARTMENT", "信息技术部")

    if is_mock_mode():
        # 课堂演示用固定数据，保证无键盘也能跑通
        return {
            "company": company,
            "name": "王芳",
            "department": default_dept,
            "employee_id": "HY-2026-MOCK-001",
            "onboard_date": "2026-07-22",
            "source": "MOCK",
        }

    print("")
    print("【交互模式】请按提示输入员工信息（直接回车使用默认值）")
    print("")

    name = safe_input("  请输入姓名：", "新员工")
    department = safe_input(f"  请输入部门（默认 {default_dept}）：", default_dept)
    employee_id = safe_input("  请输入工号：", "HY-2026-NEW")
    onboard_date = safe_input("  请输入入职日期（YYYY-MM-DD）：", "2026-07-22")

    return {
        "company": company,
        "name": name,
        "department": department,
        "employee_id": employee_id,
        "onboard_date": onboard_date,
        "source": "INPUT",
    }


def print_welcome_card(data: dict) -> None:
    """根据员工数据打印入职欢迎卡（Day 3 改用 f-string）。"""
    company = data["company"]
    print("")
    print("╔════════════════════════════════════╗")
    print(f"║      {company} · 入职欢迎卡      ║")
    print("╠════════════════════════════════════╣")
    print(f"║  姓名：{data['name']}")
    print(f"║  部门：{data['department']}")
    print(f"║  工号：{data['employee_id']}")
    print(f"║  入职日期：{data['onboard_date']}")
    print(f"║  数据来源：{data['source']}")
    print("╠════════════════════════════════════╣")
    print("║  欢迎加入宏远，期待与你共创 AgentHub！ ║")
    print("╚════════════════════════════════════╝")


def main() -> None:
    """程序主入口。"""
    print("==================================================")
    print("  AgentHub 员工入职登记 v0.0.3-day03")
    print("==================================================")

    data = get_employee_data()
    print_welcome_card(data)

    print("")
    print("✅ 入职登记完成！")


if __name__ == "__main__":
    main()
