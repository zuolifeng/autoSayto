#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置管理模块
负责读取和保存应用配置
"""

import json
import os
from pathlib import Path

class ConfigManager:
    def __init__(self, config_file='config.json'):
        self.config_file = config_file
        self.config = self.load()
        
    def load(self):
        """
        加载配置文件
        """
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                # 返回默认配置
                return self.get_default_config()
        except Exception as e:
            print(f"加载配置失败: {e}")
            return self.get_default_config()
            
    def save(self, config_data=None):
        """
        保存配置到文件
        """
        try:
            if config_data is not None:
                self.config = config_data
                
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存配置失败: {e}")
            return False
            
    def get(self, key, default=None):
        """
        获取配置项
        """
        return self.config.get(key, default)
        
    def set(self, key, value):
        """
        设置配置项
        """
        self.config[key] = value
        
    def get_default_config(self):
        """
        获取默认配置
        """
        return {
            'api_key': '',
            'wechat_x': 100,
            'wechat_y': 100,
            'wechat_width': 400,
            'wechat_height': 600,
            'ocr_method': 'paddle',  # 'paddle' 或 'tesseract'
            'check_interval': 2,     # 检查间隔（秒）
            'max_history': 20,       # 最大对话历史数
            'auto_start': False,     # 是否自动启动监控
            'debug_mode': False      # 调试模式
        }
        
    def update(self, updates):
        """
        批量更新配置
        """
        self.config.update(updates)
        
    def reset_to_default(self):
        """
        重置为默认配置
        """
        self.config = self.get_default_config()
        self.save()
        
    def backup_config(self, backup_file='config_backup.json'):
        """
        备份配置文件
        """
        try:
            with open(backup_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"备份配置失败: {e}")
            return False
            
    def restore_from_backup(self, backup_file='config_backup.json'):
        """
        从备份恢复配置
        """
        try:
            if os.path.exists(backup_file):
                with open(backup_file, 'r', encoding='utf-8') as f:
                    backup_config = json.load(f)
                self.config = backup_config
                self.save()
                return True
            return False
        except Exception as e:
            print(f"恢复配置失败: {e}")
            return False
            
    def validate_config(self):
        """
        验证配置的有效性
        """
        required_keys = ['api_key', 'wechat_x', 'wechat_y', 'wechat_width', 'wechat_height']
        missing_keys = [key for key in required_keys if key not in self.config]
        
        if missing_keys:
            return False, f"缺少必要配置项: {missing_keys}"
            
        # 验证数值范围
        validations = [
            (isinstance(self.config['wechat_x'], int) and self.config['wechat_x'] >= 0, "wechat_x必须是非负整数"),
            (isinstance(self.config['wechat_y'], int) and self.config['wechat_y'] >= 0, "wechat_y必须是非负整数"),
            (isinstance(self.config['wechat_width'], int) and self.config['wechat_width'] > 0, "wechat_width必须是正整数"),
            (isinstance(self.config['wechat_height'], int) and self.config['wechat_height'] > 0, "wechat_height必须是正整数")
        ]
        
        for is_valid, error_msg in validations:
            if not is_valid:
                return False, error_msg
                
        return True, "配置有效"