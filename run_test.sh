#!/bin/bash
# 运行模块测试脚本 (macOS)

echo "========================================"
echo "微信自动回复助手 - 模块测试"
echo "========================================"

# 激活虚拟环境（如果存在）
if [ -d "venv" ]; then
    source venv/bin/activate
    echo "✓ 已激活虚拟环境"
fi

echo "正在运行测试..."
echo ""

python3 test_modules.py

echo ""
echo "测试完成！