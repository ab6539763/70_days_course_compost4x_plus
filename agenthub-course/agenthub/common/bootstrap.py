"""
项目路径引导：将 agenthub-course 根目录加入 sys.path。

Day 2 尚未讲解包安装（pip install -e .），脚本通过此模块保证可导入 agenthub.*。
Day 23 引入 FastAPI 后会改为标准包布局。
"""

import sys
from pathlib import Path


def setup_path() -> Path:
    """
    把项目根目录插入 sys.path 最前。

    Returns:
        Path: agenthub-course 根目录
    """
    root = Path(__file__).resolve().parents[2]
    root_str = str(root)
    if root_str not in sys.path:
        sys.path.insert(0, root_str)
    return root
