"""
安全输入工具。

封装 input()，在非交互环境（管道、CI）下使用默认值，便于自动化测试。
"""

import sys


def safe_input(prompt: str, default: str = "") -> str:
    """
    获取用户输入；非 TTY 时从 stdin 读一行或使用默认值。

    Args:
        prompt: 显示给用户的提示文字
        default: 用户直接回车或 stdin 为空时的默认值

    Returns:
        str: 去掉首尾空白的输入结果
    """
    # isatty() 为 False 表示输入来自管道/重定向，而非真人键盘
    if not sys.stdin.isatty():
        line = sys.stdin.readline()
        if line:
            cleaned = line.strip()
            if cleaned:
                return cleaned
        return default

    typed = input(prompt).strip()
    if typed:
        return typed
    return default
