#!/bin/bash
# 安装依赖脚本 - 自动创建和使用虚拟环境

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${SCRIPT_DIR}/venv"

echo "📦 开始安装依赖包..."
echo ""

# 检查Python是否可用
if ! command -v python3 >/dev/null 2>&1; then
    echo "❌ 错误: 未找到 python3 命令"
    echo "请先安装 Python 3"
    exit 1
fi

echo "✅ 找到 Python: $(python3 --version)"
echo ""

# 检查是否存在虚拟环境
if [ -d "$VENV_DIR" ]; then
    echo "📁 发现现有虚拟环境: $VENV_DIR"
    echo "   使用现有虚拟环境..."
else
    echo "📁 创建新的虚拟环境: $VENV_DIR"
    python3 -m venv "$VENV_DIR"
    echo "✅ 虚拟环境创建完成"
fi

# 激活虚拟环境
echo ""
echo "🔄 激活虚拟环境..."
source "$VENV_DIR/bin/activate"

# 检查pip是否可用
if ! command -v pip >/dev/null 2>&1; then
    echo "❌ 错误: 虚拟环境中未找到 pip"
    echo "正在尝试升级 pip..."
    python3 -m ensurepip --upgrade || python3 -m pip install --upgrade pip
fi

echo "✅ 使用 pip: $(pip --version)"
echo ""

# 升级pip（推荐）
echo "⬆️  升级 pip..."
pip install --upgrade pip >/dev/null 2>&1 || true
echo ""

# 读取requirements.txt并安装
if [ -f "${SCRIPT_DIR}/requirements.txt" ]; then
    echo "📋 从 requirements.txt 安装依赖..."
    pip install -r "${SCRIPT_DIR}/requirements.txt"
    echo ""
else
    echo "⚠️  警告: 未找到 requirements.txt，安装必需的依赖包..."
    pip install pyautogui pillow pyobjc-framework-Quartz pyobjc-framework-ApplicationServices
    echo ""
fi

# 验证安装
echo "🔍 验证依赖安装..."
if python3 -c "import pyautogui; import PIL" 2>/dev/null; then
    echo "✅ 依赖验证成功！"
else
    echo "⚠️  警告: 某些依赖可能未正确安装"
    echo "尝试重新安装..."
    pip install --force-reinstall pyautogui pillow pyobjc-framework-Quartz pyobjc-framework-ApplicationServices
fi

# 停用虚拟环境（脚本结束时自动停用）
deactivate

echo ""
echo "✅ 依赖安装完成！"
echo ""
echo "📋 虚拟环境位置: $VENV_DIR"
echo ""
echo "💡 提示:"
echo "   1. 虚拟环境已创建在: venv/"
echo "   2. 现在可以运行 ./build_mac_app.sh 构建应用包"
echo "   3. 应用包会自动使用此虚拟环境"
echo ""
echo "💡 手动激活虚拟环境:"
echo "   source venv/bin/activate"