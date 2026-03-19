# 微信自动回复助手

一个基于 OCR 识别和 AI 处理的微信自动回复工具，能够实时监控微信对话内容并智能回复。

**支持平台**: Windows 7/8/10/11 | macOS 10.14+

## 功能特点

- 🤖 **智能 AI 回复**：集成通义千问大模型，提供智能对话回复
- 👁️ **OCR 文字识别**：支持 PaddleOCR 和 Tesseract 双引擎识别
- ⚡ **实时监控**：持续监控微信对话区域变化
- 🎯 **精准定位**：可自定义微信窗口坐标区域
- 💾 **配置管理**：完整的配置保存和管理功能
- 🖥️ **友好界面**：直观的图形用户界面
- 🔒 **安全保障**：支持紧急停止和安全防护
- 🍎 **跨平台支持**：Windows 和 macOS 全功能支持

## 技术架构

```
wechat_auto_reply/
├── main.py                 # 主程序入口
├── requirements.txt        # 依赖包列表
├── install.bat            # Windows安装脚本
├── install.sh             # macOS 安装脚本
├── start_app.bat          # Windows 启动脚本
├── start_app.sh           # macOS 启动脚本
└── modules/               # 功能模块
    ├── screen_reader.py    # 屏幕读取模块 (跨平台)
    ├── ai_processor.py     # AI 处理模块
    ├── wechat_controller.py # 微信控制模块 (跨平台)
    └── config_manager.py   # 配置管理模块
```

## 安装指南

### 系统要求

#### Windows
- Windows 7/8/10/11
- Python 3.8+
- 至少 4GB 内存

#### macOS
- macOS 10.14 (Mojave) 或更高版本
- Python 3.8+
- 至少 4GB 内存

### 快速安装

#### Windows安装

1. **下载源码**
   ```bash
   git clone git@github.com:zuolifeng/autoSayto.git
   cd autoSayto/wechat_auto_reply
   ```

2. **运行安装脚本**
   ```cmd
   install.bat
   ```

3. **安装 Tesseract OCR（可选但推荐）**
   - 下载地址：https://github.com/UB-Mannheim/tesseract/wiki
   - 安装时记得勾选中文语言包

#### macOS 安装

1. **下载源码**
   ```bash
   git clone git@github.com:zuolifeng/autoSayto.git
   cd autoSayto/wechat_auto_reply
   ```

2. **运行安装脚本**
   ```bash
   ./install.sh
   ```

3. **配置权限**（重要！）
   
   程序需要以下 macOS 权限：
   
   **辅助功能权限**（必需）：
   - 打开 系统偏好设置 > 安全性与隐私 > 隐私 > 辅助功能
   - 点击 "+" 添加 Python 或终端
   
   **屏幕录制权限**（推荐）：
   - 打开 系统偏好设置 > 安全性与隐私 > 隐私 > 屏幕录制
   - 点击 "+" 添加 Python 或终端
   
   **查找 Python 路径**（用于授权）：
   ```bash
   which python3
   # 将返回的路径添加到上述权限列表中
   ```

4. **安装 Tesseract OCR**（可选但推荐）
   ```bash
   brew install tesseract
   brew install tesseract-lang  # 多语言支持
   ```

### 获取 API 密钥

- 访问阿里云控制台申请通义千问 API 密钥
- 地址：https://dashscope.console.aliyun.com/

## 使用说明

### 基本使用流程

#### Windows

1. **启动程序**
   ```
   start_app.bat
   ```

2. **配置参数**
   - 输入通义千问 API 密钥
   - 设置微信窗口坐标（可通过测试功能获取）
   - 调整监控参数

3. **开始监控**
   - 点击"开始监控"按钮
   - 程序将自动检测微信对话内容
   - AI 处理后自动发送回复

#### macOS

1. **启动程序**
   ```bash
   ./start_app.sh
   ```

2. **配置参数**
   - 输入通义千问 API 密钥
   - 设置微信窗口坐标
   - 调整监控参数

3. **开始监控**
   - 点击"开始监控"按钮
   - 程序将自动检测微信对话内容
   - AI 处理后自动发送回复

### 参数配置

| 参数 | 说明 | 示例值 |
|------|------|--------|
| API 密钥 | 通义千问 API 访问密钥 | sk-xxxxxxxxxx |
| 微信 X 坐标 | 微信窗口左上角 X 坐标 | 100 |
| 微信 Y 坐标 | 微信窗口左上角 Y 坐标 | 100 |
| 宽度 | 监控区域宽度 | 400 |
| 高度 | 监控区域高度 | 600 |

### 获取微信窗口坐标

#### Windows 方法
1. 使用 QQ 截图或微信截图工具
2. 将鼠标移到微信对话窗口左上角
3. 查看显示的坐标值

#### macOS 方法
1. 打开预览程序
2. 选择 文件 > 截屏 > 矩形选区
3. 或直接使用第三方工具如 Monosnap

### 平台差异说明

| 功能 | Windows | macOS |
|------|---------|-------|
| 窗口激活 | win32gui | AppleScript |
| 粘贴快捷键 | Ctrl+V | Command+V |
| 截图方式 | ImageGrab | screencapture |
| Tesseract 路径 | C:\Program Files\... | /usr/local/bin/tesseract |

## 功能详解

### 屏幕识别模块
- 支持多种 OCR 引擎切换
- 图像预处理优化识别效果
- 实时屏幕区域捕获
- **跨平台截图**: Windows 使用 ImageGrab，macOS 使用 screencapture

### AI 处理模块
- 基于通义千问大模型
- 支持对话历史记忆
- 可自定义回复风格

### 微信控制模块
- 剪贴板方式发送消息（推荐）
- 直接输入方式备选
- 窗口激活和焦点控制
- **跨平台支持**: Windows 使用 win32gui，macOS 使用 AppleScript

## 安全注意事项

⚠️ **重要提醒**：
- 本工具仅供个人学习研究使用
- 请遵守微信使用条款和相关法律法规
- 避免高频次自动回复以免账号风险
- 建议在测试账号上先行验证

### 安全特性
- 紧急停止机制（鼠标移至左上角）
- 操作间隔控制防封号
- 日志记录便于问题追踪
- 配置备份和恢复功能

## 故障排除

### 常见问题

#### Q: OCR 识别不准确怎么办？
A: 
- 调整微信窗口大小和字体设置
- 确保监控区域清晰无遮挡
- 尝试切换 OCR 引擎
- 调整图像预处理参数

#### Q: 无法发送消息？
A:
- **Windows**: 检查微信窗口是否处于前台
- **macOS**: 检查辅助功能权限是否已授予
- 确认剪贴板权限
- 尝试重启微信和程序

#### Q: API 调用失败？
A:
- 检查网络连接
- 验证 API 密钥有效性
- 确认阿里云账户余额
- 查看 API 调用频率限制

#### Q: macOS 提示权限不足？
A:
1. 打开 系统偏好设置 > 安全性与隐私
2. 选择 隐私 > 辅助功能
3. 找到 Python 或终端，确保已勾选
4. 如果未找到，点击"+"手动添加
5. 重启程序

#### Q: macOS 截图失败或黑屏？
A:
1. 检查屏幕录制权限是否已授予
2. 打开 系统偏好设置 > 安全性与隐私 > 隐私 > 屏幕录制
3. 添加 Python 或终端到允许列表
4. 重启程序

### 调试方法

1. 启用调试模式查看详细日志
2. 使用测试功能逐一验证各模块
3. 检查系统权限和防火墙设置
4. 查看程序目录下的日志文件

## 开发说明

### 项目结构
```
modules/
├── screen_reader.py    # 屏幕 OCR 识别（跨平台）
├── ai_processor.py     # AI 对话处理  
├── wechat_controller.py # 微信自动化控制（跨平台）
└── config_manager.py   # 配置文件管理
```

### 平台适配层

代码中使用了 `platform.system()` 来检测操作系统：
- Windows: 返回 "Windows"
- macOS: 返回 "Darwin"

根据平台选择不同的实现方式：
- Windows: 使用 pywin32、ImageGrab、Ctrl 键
- macOS: 使用 AppleScript、screencapture、Command 键

### 扩展开发
- 可替换其他大模型 API
- 支持更多 OCR 引擎接入
- 可添加插件化功能扩展
- 支持多账号同时监控

## 更新日志

### v1.1.0 (2024-01-18)
- ✅ 新增 macOS 支持
- ✅ 跨平台屏幕截图功能
- ✅ AppleScript 窗口激活
- ✅ macOS 权限配置向导
- ✅ 改进 Tesseract 路径检测

### v1.0.0 (2024-01-15)
- 初始版本发布
- 基础 OCR 识别功能
- 通义千问 API 集成
- 图形界面开发完成

## 免责声明

本软件为个人学习研究项目，使用者需自行承担使用风险。作者不对因使用本软件造成的任何损失负责。请合理合法使用，遵守相关服务条款。

## 许可证

MIT License

---

## 社区与支持

如有问题或建议，请：
1. 提交 Issue: https://github.com/zuolifeng/autoSayto/issues
2. 查看文档：https://github.com/zuolifeng/autoSayto
3. 加入讨论：GitHub Discussions

## 贡献

欢迎提交 Pull Request！贡献前请：
1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request
