#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信自动回复助手
功能：读取微信对话内容 -> AI 处理 -> 自动回复
支持 Windows 和 macOS
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import json
import os
import platform
from datetime import datetime

# 核心功能模块
from modules.screen_reader import ScreenReader
from modules.ai_processor import AIProcessor
from modules.wechat_controller import WeChatController
from modules.config_manager import ConfigManager


class WeChatAutoReplyApp:
    def __init__(self):
        self.system = platform.system()
        
        self.root = tk.Tk()
        self.root.title("微信自动回复助手")
        self.root.geometry("800x600")
        
        # 初始化配置管理器
        self.config = ConfigManager()
        
        # 初始化核心模块
        self.screen_reader = ScreenReader()
        self.ai_processor = AIProcessor(self.config.get('api_key'))
        self.wechat_controller = WeChatController()
        
        # 运行状态
        self.is_running = False
        self.monitor_thread = None
        
        self.setup_ui()
        
    def setup_ui(self):
        """设置用户界面"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 系统信息提示
        info_frame = ttk.Frame(main_frame)
        info_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        system_info = f"当前系统：{self.system}"
        ttk.Label(info_frame, text=system_info, foreground="blue").pack(side=tk.LEFT)
        
        if self.system == 'Darwin':
            ttk.Label(info_frame, text=" | macOS 模式", foreground="green").pack(side=tk.LEFT, padx=(10, 0))
            ttk.Label(info_frame, text="（需要辅助功能权限）", foreground="orange").pack(side=tk.LEFT, padx=(5, 0))
        else:
            ttk.Label(info_frame, text=" | Windows 模式", foreground="green").pack(side=tk.LEFT, padx=(10, 0))
        
        # 配置区域
        config_frame = ttk.LabelFrame(main_frame, text="配置设置", padding="10")
        config_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # API 密钥设置
        ttk.Label(config_frame, text="通义千问 API Key:").grid(row=0, column=0, sticky=tk.W)
        self.api_key_var = tk.StringVar(value=self.config.get('api_key', ''))
        api_key_entry = ttk.Entry(config_frame, textvariable=self.api_key_var, width=50, show="*")
        api_key_entry.grid(row=0, column=1, padx=(10, 0))
        
        # 监控区域坐标设置
        ttk.Label(config_frame, text="微信窗口坐标:").grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        coord_frame = ttk.Frame(config_frame)
        coord_frame.grid(row=1, column=1, padx=(10, 0), pady=(10, 0))
        
        ttk.Label(coord_frame, text="X:").grid(row=0, column=0)
        self.x_var = tk.StringVar(value=str(self.config.get('wechat_x', 100)))
        ttk.Entry(coord_frame, textvariable=self.x_var, width=10).grid(row=0, column=1, padx=(5, 0))
        
        ttk.Label(coord_frame, text="Y:").grid(row=0, column=2, padx=(10, 0))
        self.y_var = tk.StringVar(value=str(self.config.get('wechat_y', 100)))
        ttk.Entry(coord_frame, textvariable=self.y_var, width=10).grid(row=0, column=3, padx=(5, 0))
        
        ttk.Label(coord_frame, text="宽度:").grid(row=0, column=4, padx=(10, 0))
        self.width_var = tk.StringVar(value=str(self.config.get('wechat_width', 400)))
        ttk.Entry(coord_frame, textvariable=self.width_var, width=10).grid(row=0, column=5, padx=(5, 0))
        
        ttk.Label(coord_frame, text="高度:").grid(row=0, column=6, padx=(10, 0))
        self.height_var = tk.StringVar(value=str(self.config.get('wechat_height', 600)))
        ttk.Entry(coord_frame, textvariable=self.height_var, width=10).grid(row=0, column=7, padx=(5, 0))
        
        # 控制按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=(0, 10))
        
        self.start_btn = ttk.Button(button_frame, text="开始监控", command=self.toggle_monitoring)
        self.start_btn.grid(row=0, column=0, padx=(0, 10))
        
        ttk.Button(button_frame, text="测试连接", command=self.test_connection).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(button_frame, text="保存配置", command=self.save_config).grid(row=0, column=2)
        
        if self.system == 'Darwin':
            ttk.Button(button_frame, text="macOS 权限说明", command=self.show_macos_permissions).grid(row=0, column=3, padx=(10, 0))
        
        # 日志显示区域
        log_frame = ttk.LabelFrame(main_frame, text="运行日志", padding="10")
        log_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        self.log_text = tk.Text(log_frame, height=20, width=80)
        scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # 状态栏
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
    def show_macos_permissions(self):
        """显示 macOS 权限说明"""
        msg = """macOS 权限配置说明

1. 辅助功能权限（必需）
   - 打开 系统偏好设置 > 安全性与隐私
   - 选择 隐私 > 辅助功能
   - 添加 Python 或 终端 到允许列表

2. 屏幕录制权限（推荐）
   - 打开 系统偏好设置 > 安全性与隐私
   - 选择 隐私 > 屏幕录制
   - 添加 Python 或 终端 到允许列表

3. 如果使用的是 Python，需要找到 Python 解释器路径
   - 在终端运行：which python3
   - 将返回的路径添加到权限列表中

4. 修改权限后需要重启程序才能生效

如遇到问题，请查看 README.md 中的详细说明。"""
        messagebox.showinfo("macOS 权限说明", msg)
        
    def log_message(self, message):
        """添加日志消息"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        
    def save_config(self):
        """保存配置"""
        config_data = {
            'api_key': self.api_key_var.get(),
            'wechat_x': int(self.x_var.get()),
            'wechat_y': int(self.y_var.get()),
            'wechat_width': int(self.width_var.get()),
            'wechat_height': int(self.height_var.get())
        }
        self.config.save(config_data)
        self.log_message("配置已保存")
        
    def test_connection(self):
        """测试 API 连接"""
        api_key = self.api_key_var.get()
        if not api_key:
            messagebox.showerror("错误", "请先输入 API Key")
            return
            
        try:
            self.ai_processor.update_api_key(api_key)
            response = self.ai_processor.process_message("你好")
            self.log_message(f"API 连接测试成功：{response}")
            messagebox.showinfo("成功", "API 连接正常")
        except Exception as e:
            self.log_message(f"API 连接失败：{str(e)}")
            messagebox.showerror("错误", f"API 连接失败：{str(e)}")
            
    def toggle_monitoring(self):
        """切换监控状态"""
        if not self.is_running:
            # 开始监控
            if not self.api_key_var.get():
                messagebox.showerror("错误", "请先配置 API Key")
                return
                
            self.save_config()  # 保存当前配置
            self.is_running = True
            self.start_btn.config(text="停止监控")
            self.status_var.set("正在监控...")
            self.log_message("开始监控微信对话")
            
            # 启动监控线程
            self.monitor_thread = threading.Thread(target=self.monitor_loop, daemon=True)
            self.monitor_thread.start()
        else:
            # 停止监控
            self.is_running = False
            self.start_btn.config(text="开始监控")
            self.status_var.set("已停止")
            self.log_message("停止监控")
            
    def monitor_loop(self):
        """监控循环"""
        last_content = ""
        
        while self.is_running:
            try:
                # 获取微信对话区域坐标
                x = int(self.x_var.get())
                y = int(self.y_var.get())
                width = int(self.width_var.get())
                height = int(self.height_var.get())
                
                # 截取屏幕区域
                screen_content = self.screen_reader.capture_region(x, y, width, height)
                
                # OCR 识别文本
                current_content = self.screen_reader.extract_text(screen_content)
                
                # 检查是否有新内容
                if current_content != last_content and current_content.strip():
                    self.log_message(f"检测到新消息：{current_content[:50]}...")
                    
                    # AI 处理
                    ai_response = self.ai_processor.process_message(current_content)
                    self.log_message(f"AI 回复：{ai_response}")
                    
                    # 发送回复
                    self.wechat_controller.send_message(ai_response)
                    self.log_message("回复已发送")
                    
                    last_content = current_content
                    
                time.sleep(2)  # 每 2 秒检查一次
                
            except Exception as e:
                self.log_message(f"监控出错：{str(e)}")
                time.sleep(5)  # 出错后等待 5 秒再继续
                
    def run(self):
        """运行应用"""
        self.log_message("微信自动回复助手启动")
        self.root.mainloop()

if __name__ == "__main__":
    app = WeChatAutoReplyApp()
    app.run()