@echo off
:: 启动微信自动回复助手

echo 正在启动微信自动回复助手...

:: 激活虚拟环境（如果存在）
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
    echo ✓ 已激活虚拟环境
)

:: 启动主程序
python main.py

:: 保持窗口打开以便查看错误信息
if %errorlevel% neq 0 (
    echo.
    echo 程序运行出现错误，请检查以上输出信息
    echo 按任意键退出...
    pause >nul
)