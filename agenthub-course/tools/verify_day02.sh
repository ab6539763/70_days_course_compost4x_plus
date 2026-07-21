#!/usr/bin/env bash
# Day 2 全链路验证脚本
# 用法（在 agenthub-course 目录下）: bash tools/verify_day02.sh

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "=========================================="
echo "  AgentHub Day 2 全链路验证"
echo "=========================================="
echo ""

# 1. Python 版本
echo "[1/8] 检查 Python 版本..."
python3 --version
PY_MINOR=$(python3 -c 'import sys; print(sys.version_info.minor)')
PY_MAJOR=$(python3 -c 'import sys; print(sys.version_info.major)')
if [ "$PY_MAJOR" -lt 3 ] || { [ "$PY_MAJOR" -eq 3 ] && [ "$PY_MINOR" -lt 10 ]; }; then
  echo "FAIL: 需要 Python 3.10+"
  exit 1
fi
echo "OK"
echo ""

# 2. 虚拟环境
echo "[2/8] 创建/激活虚拟环境..."
if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
echo "OK: $(which python3)"
echo ""

# 3. 安装依赖
echo "[3/8] pip install -r requirements.txt ..."
pip install -q -r requirements.txt
python3 -c "import dotenv; print('OK: python-dotenv', dotenv.__version__ if hasattr(dotenv,'__version__') else 'loaded')"
echo ""

# 4. .env 文件
echo "[4/8] 检查 .env ..."
if [ ! -f ".env" ]; then
  cp .env.example .env
  echo "已从 .env.example 复制 .env"
fi
grep -q "MOCK_MODE" .env && echo "OK: .env 含 MOCK_MODE"
echo ""

# 5. Day 1 回归
echo "[5/8] Day 1 脚本回归..."
python3 playground/day01/01_hello_world.py > /dev/null
python3 playground/day01/02_company_banner.py > /dev/null
python3 playground/day01/03_employee_welcome.py > /dev/null
python3 agenthub/scripts/welcome.py > /dev/null
echo "OK: Day 1 全部通过"
echo ""

# 6. Day 2 playground
echo "[6/8] Day 2 playground 练习..."
python3 playground/day02/01_variables_types.py > /dev/null
python3 playground/day02/03_type_convert.py > /dev/null
printf '测试员\n设备检修\n' | python3 playground/day02/02_input_demo.py > /dev/null
printf '赵强\n品质部\n' | python3 playground/day02/04_employee_interactive.py > /dev/null
echo "OK: playground/day02 全部通过"
echo ""

# 7. Day 2 平台脚本 MOCK_MODE=true
echo "[7/8] 平台脚本 MOCK_MODE=true ..."
export MOCK_MODE=true
python3 agenthub/scripts/show_config.py | grep -q "配置加载成功"
python3 agenthub/scripts/employee_onboard.py | grep -q "入职登记完成"
echo "OK"
echo ""

# 8. 平台脚本管道交互 MOCK_MODE=false
echo "[8/8] 平台脚本 MOCK_MODE=false + 管道输入 ..."
export MOCK_MODE=false
printf '李雷\n生产制造部\nHY-2026-099\n2026-07-22\n' | python3 agenthub/scripts/employee_onboard.py | grep -q "李雷"
echo "OK"
echo ""

echo "=========================================="
echo "  ✅ Day 2 全链路验证 100% 通过"
echo "=========================================="
