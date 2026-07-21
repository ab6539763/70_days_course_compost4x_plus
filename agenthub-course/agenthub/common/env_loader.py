"""
环境变量加载工具。

使用 python-dotenv 从项目根目录读取 .env 文件。
MOCK_MODE=true 时，业务脚本应返回预置数据，保证课堂无 Key 也能演示。

用法:
    from agenthub.common.env_loader import get_env, is_mock_mode, load_project_env
"""

import os
from pathlib import Path

from dotenv import load_dotenv


def get_project_root() -> Path:
    """
    返回 agenthub-course 项目根目录。

    本文件路径: agenthub/common/env_loader.py
    parents[0]=common, parents[1]=agenthub, parents[2]=agenthub-course
    """
    return Path(__file__).resolve().parents[2]


def load_project_env() -> bool:
    """
    加载项目根目录下的 .env 文件。

    Returns:
        bool: 是否成功找到并加载 .env（文件不存在时返回 False，不抛异常）
    """
    env_path = get_project_root() / ".env"
    # override=False：系统环境变量优先，便于 CI 注入
    return load_dotenv(dotenv_path=env_path, override=False)


def get_env(key: str, default: str = "") -> str:
    """
    读取环境变量；自动触发 .env 加载。

    Args:
        key: 变量名，如 MOCK_MODE
        default: 未设置时的默认值

    Returns:
        str: 环境变量值
    """
    load_project_env()
    value = os.getenv(key)
    if value is None:
        return default
    return value


def is_mock_mode() -> bool:
    """
    判断是否为 Mock 降级模式。

    MOCK_MODE 为 true/1/yes/on（不区分大小写）时返回 True。
  课堂默认 true，无 API Key 亦可完整演示。
    """
    raw = get_env("MOCK_MODE", "true").strip().lower()
    return raw in ("true", "1", "yes", "on")
