@echo off
:: 微信自动回复助手安装脚本 (Windows)

echo ========================================
echo 微信自动回复助手安装程序
echo ========================================

:: 检查Python是否已安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误：未检测到Python，请先安装Python 3.8+
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✓ Python环境检查通过

:: 创建虚拟环境
echo 正在创建虚拟环境...
python -m venv venv
if %errorlevel% neq 0 (
    echo 警告：创建虚拟环境失败，将继续使用系统Python环境
) else (
    echo ✓ 虚拟环境创建成功
    call venv\Scripts\activate.bat
)

:: 升级pip
echo 正在升级pip...
python -m pip install --upgrade pip

:: 安装依赖包
echo 正在安装依赖包...
pip install -r requirements.txt

:: 检查安装结果
if %errorlevel% neq 0 (
    echo 警告：部分依赖包安装失败，请手动检查
)

:: 安装Tesseract OCR（可选但推荐）
echo.
echo 是否需要安装Tesseract OCR？(y/n)
set /p install_tesseract=
if /i "%install_tesseract%"=="y" (
    echo 正在下载Tesseract安装包...
    powershell -Command "Invoke-WebRequest -Uri 'https://digi.bib.uni-mannheim.de/tesseract/tesseract-ocr-w64-setup-5.3.0.20221222.exe' -OutFile 'tesseract_installer.exe'"
    echo 请运行下载的安装程序，安装时记得勾选中文语言包
    echo 安装完成后按任意键继续...
    pause
)

echo.
echo ========================================
echo 安装完成！
echo ========================================
echo 使用说明：
echo 1. 运行 start_app.bat 启动程序
echo 2. 首次使用需要配置API密钥
echo 3. 在微信中打开对话窗口
echo 4. 设置正确的屏幕坐标参数
echo 5. 点击"开始监控"即可
echo.
echo 注意事项：
echo - 确保微信窗口不会被其他窗口遮挡
echo - 建议关闭微信的"消息提醒"功能避免干扰
echo - 不要移动微信窗口位置
echo.
pause