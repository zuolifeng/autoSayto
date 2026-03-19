#!/bin/bash
# 启动微信自动回复助手 (macOS)

echo "正在启动微信自动回复助手..."

# 激活虚拟环境（如果存在）
if [ -d "venv" ]; then
    source venv/bin/activate
    echo "✓ 已激活虚拟环境"
fi

# 检查 Python 路径（用于权限提示）
PYTHON_PATH=$(which python3)
echo "Python 路径：$PYTHON_PATH"

# 启动主程序
python3 main.py

# 保持窗口打开以便查看错误信息
if [ $? -ne 0 ]; then
    echo ""
    echo "程序运行出现错误，请检查以上输出信息"
    echo "按回车键退出..."
    read
fi