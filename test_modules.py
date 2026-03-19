#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
模块测试脚本
用于测试各个功能模块是否正常工作
支持 Windows 和 macOS
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """测试依赖包导入"""
    print("=== 测试依赖包导入 ===")
    
    modules_to_test = [
        'cv2',
        'numpy',
        'PIL',
        'pytesseract',
        'pyautogui',
        'pyperclip',
        'dashscope',
        'tkinter'
    ]
    
    failed_modules = []
    
    for module in modules_to_test:
        try:
            __import__(module)
            print(f"✓ {module} 导入成功")
        except ImportError as e:
            print(f"✗ {module} 导入失败：{e}")
            failed_modules.append(module)
    
    if failed_modules:
        print(f"\n以下模块导入失败，请检查安装:")
        for module in failed_modules:
            print(f"  - {module}")
        return False
    
    print("所有依赖包导入测试通过!\n")
    return True

def test_custom_modules():
    """测试自定义模块"""
    print("=== 测试自定义模块 ===")
    
    try:
        from modules.config_manager import ConfigManager
        config = ConfigManager()
        print("✓ ConfigManager 模块加载成功")
        
        from modules.screen_reader import ScreenReader
        screen_reader = ScreenReader()
        print("✓ ScreenReader 模块加载成功")
        
        # 简单测试 OCR 功能（不需要 API 密钥）
        test_image = screen_reader.capture_region(0, 0, 100, 100)
        print("✓ 屏幕截图功能正常")
        
        from modules.wechat_controller import WeChatController
        controller = WeChatController()
        print("✓ WeChatController 模块加载成功")
        
        print("所有自定义模块测试通过!\n")
        return True
        
    except Exception as e:
        print(f"✗ 自定义模块测试失败：{e}")
        return False

def test_ai_module(api_key=None):
    """测试 AI 模块（需要 API 密钥）"""
    print("=== 测试 AI 模块 ===")
    
    if not api_key:
        print("跳过 AI 模块测试（未提供 API 密钥）")
        return True
    
    try:
        from modules.ai_processor import AIProcessor
        ai_processor = AIProcessor(api_key)
        
        # 测试简单对话
        response = ai_processor.process_message("你好")
        if response:
            print(f"✓ AI 模块工作正常，测试回复：{response[:50]}...")
            return True
        else:
            print("✗ AI 模块返回空响应")
            return False
            
    except Exception as e:
        print(f"✗ AI 模块测试失败：{e}")
        return False

def test_gui():
    """测试 GUI 界面"""
    print("=== 测试 GUI 界面 ===")
    
    try:
        import tkinter as tk
        from tkinter import messagebox
        
        # 创建测试窗口
        root = tk.Tk()
        root.withdraw()  # 隐藏主窗口
        
        # 显示测试消息
        messagebox.showinfo("测试", "GUI 测试成功！")
        root.destroy()
        
        print("✓ GUI 界面测试通过")
        return True
        
    except Exception as e:
        print(f"✗ GUI 测试失败：{e}")
        return False

def test_system_compatibility():
    """测试系统兼容性"""
    print("=== 系统兼容性测试 ===")
    
    import platform
    import sys
    
    print(f"操作系统：{platform.system()} {platform.release()}")
    print(f"Python 版本：{sys.version}")
    print(f"架构：{platform.machine()}")
    
    # Windows 特定检查
    if platform.system() == "Windows":
        try:
            import win32gui
            import win32con
            print("✓ Windows API 支持正常")
        except ImportError:
            print("⚠ Windows API 模块缺失，部分功能可能受限")
    
    # macOS 特定检查
    elif platform.system() == "Darwin":
        print("✓ macOS 系统检测到")
        
        # 检查 Tesseract 是否安装
        import shutil
        if shutil.which('tesseract'):
            print("✓ Tesseract OCR 已安装")
        else:
            print("⚠ Tesseract OCR 未安装，OCR 功能可能受限")
            print("  使用 Homebrew 安装：brew install tesseract")
        
        # 检查屏幕录制权限（macOS 10.14+）
        try:
            from PIL import ImageGrab
            # 尝试截图来检测权限
            img = ImageGrab.grab(bbox=(0, 0, 100, 100))
            if img.size == (100, 100):
                print("✓ 屏幕录制权限正常")
            else:
                print("⚠ 屏幕录制权限可能存在问题")
        except Exception as e:
            print(f"⚠ 屏幕录制权限检查失败：{e}")
            print("  请在 系统偏好设置 > 安全性与隐私 > 屏幕录制 中授权")
    
    print("系统兼容性检查完成\n")
    return True

def main():
    """主测试函数"""
    print("微信自动回复助手 - 模块测试")
    print("=" * 50)
    
    # 获取 API 密钥（可选）
    api_key = input("请输入通义千问 API 密钥进行完整测试（直接回车跳过 AI 测试）: ").strip()
    if not api_key:
        api_key = None
    
    print()
    
    # 执行各项测试
    tests = [
        ("依赖包导入测试", test_imports),
        ("自定义模块测试", test_custom_modules),
        ("AI 模块测试", lambda: test_ai_module(api_key)),
        ("GUI 界面测试", test_gui),
        ("系统兼容性测试", test_system_compatibility)
    ]
    
    passed_tests = 0
    total_tests = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed_tests += 1
        except Exception as e:
            print(f"✗ {test_name}执行异常：{e}")
        print()
    
    # 输出测试结果
    print("=" * 50)
    print(f"测试完成：{passed_tests}/{total_tests} 项测试通过")
    
    if passed_tests == total_tests:
        print("🎉 所有测试通过！程序可以正常使用")
    elif passed_tests >= total_tests - 1:
        print("✅ 基本功能正常，可以尝试运行主程序")
    else:
        print("❌ 存在较多问题，请检查安装和配置")
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()