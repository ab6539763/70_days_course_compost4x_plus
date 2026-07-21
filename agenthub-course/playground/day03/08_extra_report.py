"""作业 5：调用 text_format 模块。"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.text_format import format_compare_result, format_production_summary


def main() -> None:
    """打印自定义产量摘要与比较结果。"""
    summary = format_production_summary("测试车间", 200, 180, 220, 10)
    compare = format_compare_result(200, 180, 220)
    print(summary)
    print(compare)


if __name__ == "__main__":
    main()
