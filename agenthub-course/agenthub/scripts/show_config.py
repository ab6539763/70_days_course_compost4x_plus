"""
AgentHub 配置查看脚本。

演示从 .env 读取环境变量，并展示 MOCK_MODE 状态。

用法（在 agenthub-course 目录下，已激活虚拟环境）:
    python3 agenthub/scripts/show_config.py
"""

import sys
from pathlib import Path

# 必须先加入项目根目录，再 import agenthub（Day 2 尚未 pip install -e .）
_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from agenthub.common.env_loader import get_env, get_project_root, is_mock_mode


def main() -> None:
    """打印当前加载的环境配置。"""
    root = get_project_root()
    mock = is_mock_mode()

    print("==================================================")
    print("  AgentHub 配置查看（Day 2）")
    print("==================================================")
    print("")
    print("  项目根目录：" + str(root))
    print("  MOCK_MODE  ：" + ("开启（预置数据）" if mock else "关闭（真实/交互）"))
    print("  APP_ENV    ：" + get_env("APP_ENV", "development"))
    print("  公司中文名 ：" + get_env("COMPANY_NAME_CN", "宏远制造集团"))
    print("  总部城市   ：" + get_env("HEADQUARTERS", "苏州"))
    print("  默认部门   ：" + get_env("DEFAULT_DEPARTMENT", "信息技术部"))
    print("")
    if mock:
        print("  提示：MOCK_MODE=true，业务脚本将使用预置员工数据。")
    else:
        print("  提示：MOCK_MODE=false，业务脚本将等待键盘输入。")
    print("")
    print("✅ 配置加载成功！")


if __name__ == "__main__":
    main()
