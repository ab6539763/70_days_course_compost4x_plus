"""
作业 4：从 .env 读取公司名并问候。

运行: python3 playground/day02/06_env_greeting.py
"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.env_loader import get_env


def main() -> None:
    """打印基于环境变量的问候语。"""
    company = get_env("COMPANY_NAME_CN", "宏远制造集团")
    print("您好，欢迎加入【" + company + "】！")


if __name__ == "__main__":
    main()
