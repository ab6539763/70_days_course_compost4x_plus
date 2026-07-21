"""
作业 5：带手机号的入职登记。

Mock:
  python3 playground/day02/07_custom_onboard.py

管道:
  printf '李雷\n生产部\nHY-001\n2026-07-22\n13900001111\n' | MOCK_MODE=false python3 playground/day02/07_custom_onboard.py
"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.env_loader import get_env, is_mock_mode
from agenthub.common.input_helper import safe_input


def main() -> None:
    """打印含手机号的欢迎卡。"""
    company = get_env("COMPANY_NAME_CN", "宏远制造集团")

    if is_mock_mode():
        name = "王芳"
        department = get_env("DEFAULT_DEPARTMENT", "信息技术部")
        employee_id = "HY-MOCK-007"
        onboard_date = "2026-07-22"
        phone = "13800000000"
    else:
        name = safe_input("姓名：", "新员工")
        department = safe_input("部门：", "信息技术部")
        employee_id = safe_input("工号：", "HY-NEW")
        onboard_date = safe_input("入职日期：", "2026-07-22")
        phone = safe_input("手机号：", "13800000000")

    print("")
    print("╔════════════════════════════════════╗")
    print("║  " + company + " · 入职欢迎卡")
    print("╠════════════════════════════════════╣")
    print("║  姓名：" + name)
    print("║  部门：" + department)
    print("║  工号：" + employee_id)
    print("║  入职：" + onboard_date)
    print("║  手机：" + phone)
    print("╚════════════════════════════════════╝")


if __name__ == "__main__":
    main()
