@echo off
:: 运行模块测试脚本

echo ========================================
echo 微信自动回复助手 - 模块测试
echo ========================================

:: 激活虚拟环境（如果存在）
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
    echo ✓ 已激活虚拟环境
)

echo 正在运行测试...
echo.

python test_modules.py

echo.
echo 测试完成！
pause