#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI处理器模块
负责调用通义千问API处理对话内容
"""

import dashscope
from http import HTTPStatus
import json
import time

class AIProcessor:
    def __init__(self, api_key=None):
        self.api_key = api_key
        if api_key:
            dashscope.api_key = api_key
            
        # 对话历史记录
        self.conversation_history = []
        
    def update_api_key(self, api_key):
        """更新API密钥"""
        self.api_key = api_key
        dashscope.api_key = api_key
        
    def process_message(self, message, max_retries=3):
        """
        处理消息并获取AI回复
        Args:
            message: 用户输入的消息
            max_retries: 最大重试次数
        Returns:
            AI回复内容
        """
        if not self.api_key:
            return "错误：未配置API密钥"
            
        # 构建对话历史
        messages = self._build_conversation(message)
        
        for attempt in range(max_retries):
            try:
                # 调用通义千问API
                response = dashscope.Generation.call(
                    model='qwen-plus',
                    messages=messages,
                    result_format='message'
                )
                
                if response.status_code == HTTPStatus.OK:
                    ai_reply = response.output.choices[0].message.content
                    # 保存对话历史
                    self._save_conversation(message, ai_reply)
                    return ai_reply
                else:
                    error_msg = f"API调用失败: {response.code} - {response.message}"
                    if attempt < max_retries - 1:
                        time.sleep(2 ** attempt)  # 指数退避
                        continue
                    return f"处理失败: {error_msg}"
                    
            except Exception as e:
                error_msg = f"网络错误: {str(e)}"
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)
                    continue
                return f"处理异常: {error_msg}"
                
        return "处理超时，请稍后重试"
        
    def _build_conversation(self, user_message):
        """
        构建对话上下文
        """
        # 系统提示词
        system_prompt = {
            "role": "system",
            "content": "你是一个智能助手，请以友好、专业的语气回复用户消息。回复要简洁明了，符合中文表达习惯。"
        }
        
        messages = [system_prompt]
        
        # 添加最近的对话历史（限制在10轮以内）
        recent_history = self.conversation_history[-10:] if len(self.conversation_history) > 10 else self.conversation_history
        
        for user_msg, ai_msg in recent_history:
            messages.append({"role": "user", "content": user_msg})
            messages.append({"role": "assistant", "content": ai_msg})
            
        # 添加当前用户消息
        messages.append({"role": "user", "content": user_message})
        
        return messages
        
    def _save_conversation(self, user_message, ai_message):
        """
        保存对话记录
        """
        self.conversation_history.append((user_message, ai_message))
        
        # 限制历史记录长度
        if len(self.conversation_history) > 20:
            self.conversation_history = self.conversation_history[-20:]
            
    def clear_history(self):
        """
        清空对话历史
        """
        self.conversation_history.clear()
        
    def get_history_summary(self):
        """
        获取对话历史摘要
        """
        return f"当前会话包含 {len(self.conversation_history)} 轮对话"
        
    def set_custom_prompt(self, prompt):
        """
        设置自定义系统提示词
        """
        self.custom_prompt = prompt
        
    def smart_reply(self, message):
        """
        智能回复模式 - 根据消息类型调整回复策略
        """
        # 简单的关键词匹配
        keywords = {
            '问候': ['你好', '您好', 'hello', 'hi'],
            '感谢': ['谢谢', '感谢', 'thank'],
            '询问': ['什么', '怎么', '如何', '为什么']
        }
        
        message_lower = message.lower()
        
        # 根据关键词调整回复风格
        if any(keyword in message_lower for keyword in keywords['问候']):
            return self.process_message(f"请以友好的方式回应这个问候：{message}")
        elif any(keyword in message_lower for keyword in keywords['感谢']):
            return self.process_message(f"请礼貌地回应这个感谢：{message}")
        else:
            return self.process_message(message)