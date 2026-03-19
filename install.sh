#!/bin/bash
# 微信自动回复助手安装脚本 (macOS)

echo "========================================"
echo "微信自动回复助手安装程序 (macOS)"
echo "========================================"

# 检查 Python 是否已安装
if ! command -v python3 &> /dev/null; then
    echo "错误：未检测到 Python 3，请先安装 Python 3.8+"
    echo "可以使用 Homebrew 安装：brew install python@3"
    exit 1
fi

echo "✓ Python环境检查通过：$(python3 --version)"

# 检查 Homebrew 是否已安装
if ! command -v brew &> /dev/null; then
    echo "警告：未检测到 Homebrew"
    echo "建议安装 Homebrew 以方便管理依赖："
    echo "/bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
else
    echo "✓ Homebrew 已安装"
fi

# 创建虚拟环境
echo ""
echo "正在创建虚拟环境..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "警告：创建虚拟环境失败，将继续使用系统 Python环境"
else
    echo "✓ 虚拟环境创建成功"
    source venv/bin/activate
fi

# 升级 pip
echo ""
echo "正在升级 pip..."
python3 -m pip install --upgrade pip

# 安装依赖包
echo ""
echo "正在安装依赖包..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "警告：部分依赖包安装失败，请手动检查"
fi

# 检查并安装 Tesseract OCR
echo ""
echo "是否需要使用 Homebrew 安装 Tesseract OCR？(推荐) (y/n)"
read -p "> " install_tesseract

if [ "$install_tesseract" = "y" ] || [ "$install_tesseract" = "Y" ]; then
    if command -v brew &> /dev/null; then
        echo "正在安装 Tesseract OCR..."
        brew install tesseract
        brew install tesseract-lang  # 安装多语言支持
        
        if [ $? -eq 0 ]; then
            echo "✓ Tesseract OCR 安装成功"
        else
            echo "警告：Tesseract 安装失败，请手动安装"
        fi
    else
        echo "错误：Homebrew 未安装，无法自动安装 Tesseract"
        echo "请访问 https://formulae.brew.sh/formula/tesseract 查看手动安装方法"
    fi
fi

# 权限提示
echo ""
echo "========================================"
echo "macOS 权限配置重要提示"
echo "========================================"
echo ""
echo "为了让程序正常工作，您需要授予以下权限："
echo ""
echo "1. 辅助功能权限（必需）"
echo "   - 打开 系统偏好设置 > 安全性与隐私"
echo "   - 选择 隐私 > 辅助功能"
echo "   - 添加 Python 或 终端 到允许列表"
echo ""
echo "2. 屏幕录制权限（推荐）"
echo "   - 打开 系统偏好设置 > 安全性与隐私"
echo "   - 选择 隐私 > 屏幕录制"
echo "   - 添加 Python 或 终端 到允许列表"
echo ""
echo "3. 找到 Python 路径（用于授权）"
echo "   - 在终端运行：which python3"
echo "   - 将返回的路径添加到上述权限列表中"
echo ""
echo "========================================"
echo "安装完成！"
echo "========================================"
echo ""
echo "使用说明："
echo "1. 运行 ./start_app.sh 启动程序"
echo "2. 首次使用需要配置 API 密钥"
echo "3. 在微信中打开对话窗口"
echo "4. 设置正确的屏幕坐标参数"
echo "5. 点击"开始监控"即可"
echo ""
echo "注意事项："
echo "- 确保微信窗口不会被其他窗口遮挡"
echo "- 不要移动微信窗口位置"
echo "- 修改权限后需要重启程序才能生效"
echo ""