#!/usr/bin/env bash
# Day 3 全链路验证脚本（含 Day 1-2 回归）
# 用法: bash tools/verify_day03.sh

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "=========================================="
echo "  AgentHub Day 3 全链路验证"
echo "=========================================="
echo ""

echo "[1/10] 检查 Python 版本..."
python3 --version
PY_MINOR=$(python3 -c 'import sys; print(sys.version_info.minor)')
PY_MAJOR=$(python3 -c 'import sys; print(sys.version_info.major)')
if [ "$PY_MAJOR" -lt 3 ] || { [ "$PY_MAJOR" -eq 3 ] && [ "$PY_MINOR" -lt 10 ]; }; then
  echo "FAIL: 需要 Python 3.10+"
  exit 1
fi
echo "OK"
echo ""

echo "[2/10] 虚拟环境..."
if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
echo "OK: $(which python3)"
echo ""

echo "[3/10] pip install..."
pip install -q -r requirements.txt
echo "OK"
echo ""

echo "[4/10] 检查 .env ..."
if [ ! -f ".env" ]; then
  cp .env.example .env
fi
grep -q "MOCK_MODE" .env && echo "OK"
echo ""

echo "[5/10] Day 1 回归..."
python3 playground/day01/01_hello_world.py > /dev/null
python3 playground/day01/02_company_banner.py > /dev/null
python3 playground/day01/03_employee_welcome.py > /dev/null
python3 agenthub/scripts/welcome.py > /dev/null
echo "OK"
echo ""

echo "[6/10] Day 2 回归..."
python3 playground/day02/01_variables_types.py > /dev/null
python3 playground/day02/03_type_convert.py > /dev/null
export MOCK_MODE=true
python3 agenthub/scripts/show_config.py | grep -q "配置加载成功"
python3 agenthub/scripts/employee_onboard.py | grep -q "入职登记完成"
echo "OK"
echo ""

echo "[7/10] Day 3 playground..."
python3 playground/day03/01_fstring_basic.py > /dev/null
python3 playground/day03/02_fstring_format.py > /dev/null
python3 playground/day03/03_arithmetic_ops.py > /dev/null
python3 playground/day03/04_compare_ops.py > /dev/null
python3 playground/day03/05_workshop_brief.py > /dev/null
echo "OK"
echo ""

echo "[8/10] Day 3 production_report.py (MOCK)..."
export MOCK_MODE=true
python3 agenthub/scripts/production_report.py | grep -q "产量日报生成成功"
python3 agenthub/scripts/production_report.py | grep -q "第三生产车间"
echo "OK"
echo ""

echo "[9/10] production_report.py (ENV 注入)..."
export MOCK_MODE=false
export TODAY_COUNT=180
export YESTERDAY_COUNT=160
export TARGET_COUNT=200
python3 agenthub/scripts/production_report.py | grep -q "180"
echo "OK"
echo ""

echo "[10/10] employee_onboard f-string 回归..."
export MOCK_MODE=true
python3 agenthub/scripts/employee_onboard.py | grep -q "王芳"
printf '李雷\n生产部\nHY-001\n2026-07-23\n' | MOCK_MODE=false python3 agenthub/scripts/employee_onboard.py | grep -q "李雷"
echo "OK"
echo ""

echo "=========================================="
echo "  ✅ Day 3 全链路验证 100% 通过"
echo "=========================================="
