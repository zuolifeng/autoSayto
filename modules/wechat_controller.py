#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信控制器模块
负责模拟用户操作发送消息
支持 Windows 和 macOS
"""

import pyautogui
import time
import pyperclip
import platform
import subprocess

class WeChatController:
    def __init__(self):
        self.system = platform.system()
        
        # 设置 pyautogui 的安全措施
        pyautogui.FAILSAFE = True  # 鼠标移到左上角可紧急停止
        pyautogui.PAUSE = 0.5      # 操作间隔时间
        
    def send_message(self, message, input_method='clipboard'):
        """
        发送消息到微信
        Args:
            message: 要发送的消息内容
            input_method: 输入方式 ('clipboard' 或 'typing')
        """
        try:
            if input_method == 'clipboard':
                self._send_via_clipboard(message)
            else:
                self._send_via_typing(message)
                
            self._press_enter()
            return True
        except Exception as e:
            print(f"发送消息失败：{e}")
            return False
            
    def _send_via_clipboard(self, message):
        """
        通过剪贴板发送消息（推荐方式）
        """
        # 保存当前剪贴板内容
        original_clipboard = pyperclip.paste()
        
        try:
            # 将消息复制到剪贴板
            pyperclip.copy(message)
            
            # 确保微信窗口处于激活状态
            self._activate_wechat()
            
            # 根据平台使用不同的粘贴快捷键
            if self.system == 'Darwin':
                pyautogui.hotkey('command', 'v')
            else:
                pyautogui.hotkey('ctrl', 'v')
            
            # 恢复原始剪贴板内容
            time.sleep(0.1)
            pyperclip.copy(original_clipboard)
            
        except Exception as e:
            # 确保恢复剪贴板
            pyperclip.copy(original_clipboard)
            raise e
            
    def _send_via_typing(self, message):
        """
        通过直接输入发送消息
        注意：对于中文和特殊字符可能有问题
        """
        # 确保微信窗口处于激活状态
        self._activate_wechat()
        
        # 直接输入文本
        pyautogui.typewrite(message, interval=0.05)
        
    def _press_enter(self):
        """
        按回车键发送消息
        """
        time.sleep(0.2)
        pyautogui.press('enter')
        
    def _activate_wechat(self):
        """
        激活微信窗口
        """
        if self.system == 'Darwin':
            # macOS: 使用 AppleScript 激活微信
            self._activate_wechat_macos()
        else:
            # Windows: 使用 win32gui 或备用方案
            self._activate_wechat_windows()
            
    def _activate_wechat_macos(self):
        """
        macOS: 使用 AppleScript 激活微信窗口
        """
        try:
            # 尝试使用 AppleScript 激活微信
            applescript = '''
            tell application "System Events"
                if exists (processes where name is "WeChat") then
                    set frontmost of processes where name is "WeChat" to true
                else if exists (processes where name is "微信") then
                    set frontmost of processes where name is "微信" to true
                end if
            end tell
            '''
            subprocess.run(['osascript', '-e', applescript], check=True, capture_output=True)
            time.sleep(0.5)
        except subprocess.CalledProcessError as e:
            print(f"AppleScript 激活失败：{e}")
            # 备用方案：尝试使用 Spotlight 打开微信
            try:
                subprocess.run(['open', '-a', 'WeChat'], check=True, capture_output=True)
                time.sleep(1)
            except:
                # 最后方案：点击屏幕某个位置
                pyautogui.click(x=100, y=100)
        except Exception as e:
            print(f"macOS 激活微信异常：{e}")
            pyautogui.click(x=100, y=100)
            
    def _activate_wechat_windows(self):
        """
        Windows: 使用 win32gui 激活微信窗口
        """
        try:
            import win32gui
            import win32con
            
            # 查找微信窗口
            hwnd = win32gui.FindWindow(None, "微信")
            if hwnd:
                # 恢复窗口（如果最小化）
                if win32gui.IsIconic(hwnd):
                    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
                # 激活窗口
                win32gui.SetForegroundWindow(hwnd)
                time.sleep(0.5)
                return
                
        except ImportError:
            # win32gui 不可用时的备选方案
            pass
        except Exception:
            pass
            
        # 备用方案：通过快捷键激活微信
        try:
            # 假设微信在任务栏的第一个位置
            pyautogui.hotkey('win', '1')
            time.sleep(1)
        except:
            # 方法 3：移动鼠标到大概位置点击
            pyautogui.click(x=100, y=100)
            
    def click_send_button(self):
        """
        点击发送按钮（备用方法）
        """
        try:
            # 查找发送按钮图片
            send_button = pyautogui.locateOnScreen('send_button.png', confidence=0.8)
            if send_button:
                center = pyautogui.center(send_button)
                pyautogui.click(center)
                return True
        except:
            pass
        return False
        
    def find_chat_input_area(self):
        """
        查找聊天输入区域
        返回输入框的大致坐标
        """
        try:
            # 查找输入框特征图片
            input_box = pyautogui.locateOnScreen('input_box.png', confidence=0.7)
            if input_box:
                return pyautogui.center(input_box)
        except:
            pass
            
        # 默认返回常见位置（需要根据实际调整）
        return (400, 700)
        
    def test_input_area(self):
        """
        测试能否正确找到输入区域
        """
        try:
            input_pos = self.find_chat_input_area()
            pyautogui.click(input_pos)
            time.sleep(0.5)
            pyautogui.typewrite("测试消息", interval=0.1)
            time.sleep(1)
            pyautogui.press('backspace', presses=4)  # 删除测试文字
            return True
        except Exception as e:
            print(f"测试输入区域失败：{e}")
            return False
            
    def set_custom_coordinates(self, x, y):
        """
        设置自定义的微信窗口坐标
        """
        self.custom_x = x
        self.custom_y = y
        
    def get_mouse_position(self):
        """
        获取当前鼠标位置（用于调试）
        """
        return pyautogui.position()
        
    def move_to_chat_area(self):
        """
        移动鼠标到聊天区域
        """
        chat_pos = self.find_chat_input_area()
        pyautogui.moveTo(chat_pos)
        
    def get_screen_size(self):
        """
        获取屏幕尺寸（用于调试）
        """
        return pyautogui.size()