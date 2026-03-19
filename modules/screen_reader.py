#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
屏幕读取模块
负责截取屏幕区域和OCR文字识别
支持 Windows 和 macOS
"""

import cv2
import numpy as np
from PIL import Image
import pytesseract
from paddleocr import PaddleOCR
import pyautogui
import platform
import subprocess
import shutil

class ScreenReader:
    def __init__(self):
        self.system = platform.system()
        
        # 初始化PaddleOCR（中文效果更好）
        self.ocr = PaddleOCR(use_angle_cls=True, lang='ch')
        
        # 根据平台设置Tesseract路径
        if self.system == 'Windows':
            pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
        elif self.system == 'Darwin':
            # macOS: 优先使用 Homebrew 安装路径
            brew_path = '/opt/homebrew/bin/tesseract'
            brew_path_intel = '/usr/local/bin/tesseract'
            if shutil.which('tesseract'):
                pytesseract.pytesseract.tesseract_cmd = shutil.which('tesseract')
            elif shutil.which(brew_path):
                pytesseract.pytesseract.tesseract_cmd = brew_path
            elif shutil.which(brew_path_intel):
                pytesseract.pytesseract.tesseract_cmd = brew_path_intel
        
    def capture_region(self, x, y, width, height):
        """
        截取指定屏幕区域
        Args:
            x, y: 左上角坐标
            width, height: 区域尺寸
        Returns:
            PIL Image对象
        """
        try:
            if self.system == 'Darwin':
                # macOS: 使用 screencapture 命令（更可靠）
                return self._capture_region_macos(x, y, width, height)
            else:
                # Windows: 使用PIL ImageGrab
                from PIL import ImageGrab
                screenshot = ImageGrab.grab(bbox=(x, y, x + width, y + height))
                return screenshot
        except Exception as e:
            print(f"截图失败: {e}")
            # 备用方法：使用pyautogui（跨平台）
            screenshot = pyautogui.screenshot(region=(x, y, width, height))
            return screenshot
            
    def _capture_region_macos(self, x, y, width, height):
        """
        macOS专用截图方法，使用系统screencapture命令
        """
        import tempfile
        tmp_file = tempfile.mktemp(suffix='.png')
        try:
            # screencapture -R x,y,w,h 截取指定区域
            subprocess.run(
                ['screencapture', '-R', f'{x},{y},{width},{height}', '-x', tmp_file],
                check=True, capture_output=True
            )
            screenshot = Image.open(tmp_file)
            # 复制到内存中，以便删除临时文件
            screenshot = screenshot.copy()
            return screenshot
        finally:
            import os
            if os.path.exists(tmp_file):
                os.remove(tmp_file)
            
    def extract_text_tesseract(self, image):
        """
        使用Tesseract进行OCR识别
        """
        try:
            # 转换为灰度图
            if image.mode != 'L':
                gray_image = image.convert('L')
            else:
                gray_image = image
                
            # OCR识别
            text = pytesseract.image_to_string(gray_image, lang='chi_sim+eng')
            return text.strip()
        except Exception as e:
            print(f"Tesseract识别失败: {e}")
            return ""
            
    def extract_text_paddle(self, image):
        """
        使用PaddleOCR进行OCR识别
        """
        try:
            # 转换为numpy数组
            img_array = np.array(image)
            
            # PaddleOCR识别
            result = self.ocr.ocr(img_array, cls=True)
            
            # 提取文本
            text_lines = []
            if result and result[0]:
                for line in result[0]:
                    text_lines.append(line[1][0])
                    
            return '\n'.join(text_lines)
        except Exception as e:
            print(f"PaddleOCR识别失败: {e}")
            return ""
            
    def extract_text(self, image, method='paddle'):
        """
        OCR文字识别主函数
        Args:
            image: PIL Image对象
            method: 'paddle' 或 'tesseract'
        Returns:
            识别出的文字内容
        """
        if method == 'paddle':
            text = self.extract_text_paddle(image)
            if not text:  # 如果PaddleOCR失败，回退到Tesseract
                text = self.extract_text_tesseract(image)
        else:
            text = self.extract_text_tesseract(image)
            if not text:  # 如果Tesseract失败，回退到PaddleOCR
                text = self.extract_text_paddle(image)
                
        return text
        
    def preprocess_image(self, image):
        """
        图像预处理，提高OCR识别准确率
        """
        # 转换为OpenCV格式
        opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # 转换为灰度图
        gray = cv2.cvtColor(opencv_image, cv2.COLOR_BGR2GRAY)
        
        # 降噪
        denoised = cv2.fastNlMeansDenoising(gray)
        
        # 二值化
        _, binary = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # 转换回PIL格式
        processed_image = Image.fromarray(binary)
        
        return processed_image
        
    def find_wechat_window(self):
        """
        自动查找微信窗口位置（简化版）
        实际应用中可能需要更复杂的窗口识别逻辑
        """
        try:
            # 查找屏幕上的微信图标或特征
            wechat_location = pyautogui.locateOnScreen('wechat_icon.png', confidence=0.8)
            if wechat_location:
                return {
                    'x': wechat_location.left,
                    'y': wechat_location.top,
                    'width': wechat_location.width,
                    'height': wechat_location.height
                }
        except:
            pass
            
        # 默认返回常见位置
        return {
            'x': 100,
            'y': 100,
            'width': 400,
            'height': 600
        }