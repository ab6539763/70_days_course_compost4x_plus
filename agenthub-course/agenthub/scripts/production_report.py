"""
宏远制造集团 —— 第三生产车间日报脚本（Day 3 交付）。

使用 f-string 与算术/比较运算符生成产量日报。
MOCK_MODE=true 时使用预置产量数据。

用法:
    python3 agenthub/scripts/production_report.py
"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.env_loader import get_env, is_mock_mode
from agenthub.common.text_format import format_compare_result, format_production_summary


def get_production_data() -> dict:
    """
    获取产线产量数据。

    Mock 模式返回预置字典；非 Mock 时从环境变量读取（便于测试注入）。
    """
    if is_mock_mode():
        return {
            "workshop": "第三生产车间",
            "today_count": 150,
            "yesterday_count": 142,
            "target_count": 160,
            "work_hours": 8,
            "source": "MOCK",
        }

    # 非 Mock：从环境变量读取，课堂可用 export 注入
    return {
        "workshop": get_env("WORKSHOP_NAME", "第三生产车间"),
        "today_count": int(get_env("TODAY_COUNT", "150")),
        "yesterday_count": int(get_env("YESTERDAY_COUNT", "142")),
        "target_count": int(get_env("TARGET_COUNT", "160")),
        "work_hours": int(get_env("WORK_HOURS", "8")),
        "source": "ENV",
    }


def print_report(data: dict) -> None:
    """使用 f-string 打印格式化日报。"""
    workshop = data["workshop"]
    today = data["today_count"]
    yesterday = data["yesterday_count"]
    target = data["target_count"]
    hours = data["work_hours"]
    source = data["source"]

    company = get_env("COMPANY_NAME_CN", "宏远制造集团")

    print("==================================================")
    print(f"  {company} · 产线产量日报 v0.0.3-day03")
    print("==================================================")
    print("")
    print(f"  车间名称：{workshop}")
    print(f"  数据来源：{source}")
    print("")
    print("  --- 产量摘要 ---")
    print("  " + format_production_summary(workshop, today, yesterday, target, hours))
    print("")
    print("  --- 比较预判（Day 4 将用 if 处理）---")
    print("  " + format_compare_result(today, yesterday, target))
    print("")
    print(f"  算术演示：增量 = {today} - {yesterday} = {today - yesterday}")
    print(f"  算术演示：完成率 = {today}/{target}*100 = {today / target * 100:.2f}%")
    print(f"  整除演示：{today} // {hours} = {today // hours}（时产整数部分）")
    print(f"  取余演示：{today} % {hours} = {today % hours}（余数）")
    print("")
    print("✅ 产量日报生成成功！")


def main() -> None:
    """程序主入口。"""
    data = get_production_data()
    print_report(data)


if __name__ == "__main__":
    main()
