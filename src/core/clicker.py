#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""点击执行器核心逻辑"""

import pyautogui
import threading
import time
from typing import List, Tuple, Callable, Optional


class ClickExecutor:
    """点击执行器，负责执行循环点击任务"""
    
    def __init__(self, status_callback: Optional[Callable[[str], None]] = None):
        """
        初始化点击执行器
        
        Args:
            status_callback: 状态更新回调函数，参数为状态文本
        """
        self.is_running = False
        self.click_thread: Optional[threading.Thread] = None
        self.status_callback = status_callback
        
        # 配置 pyautogui
        pyautogui.FAILSAFE = True
    
    def start(self, configs: List[Tuple[int, int, float]], 
              update_callback: Optional[Callable[[int, int, int, float], None]] = None):
        """
        开始执行循环点击
        
        Args:
            configs: 配置列表，每个元素为 (x, y, interval)
            update_callback: 执行状态更新回调，参数为 (group_index, x, y, interval)
        
        Returns:
            bool: 是否成功启动
        """
        if not configs:
            return False
        
        if self.is_running:
            return False
        
        self.is_running = True
        self.click_thread = threading.Thread(
            target=self._click_loop, 
            args=(configs, update_callback), 
            daemon=True
        )
        self.click_thread.start()
        return True
    
    def stop(self):
        """停止执行"""
        self.is_running = False
        if self.click_thread and self.click_thread.is_alive():
            self.click_thread.join(timeout=1.0)
    
    def _click_loop(self, configs: List[Tuple[int, int, float]], 
                   update_callback: Optional[Callable[[int, int, int, float], None]] = None):
        """
        循环点击所有组（在独立线程中运行）
        
        Args:
            configs: 配置列表
            update_callback: 更新回调函数
        """
        try:
            while self.is_running:
                for i, (x, y, interval) in enumerate(configs):
                    if not self.is_running:
                        break
                    
                    # 调用更新回调
                    if update_callback:
                        update_callback(i, x, y, interval)
                    
                    # 移动到目标位置并点击
                    pyautogui.moveTo(x, y)
                    pyautogui.click(x, y)
                    
                    # 等待间隔时间（在等待过程中检查是否需要停止）
                    elapsed = 0
                    while elapsed < interval and self.is_running:
                        time.sleep(0.1)
                        elapsed += 0.1
                    
                    if not self.is_running:
                        break
                        
        except pyautogui.FailSafeException:
            # 鼠标移动到屏幕左上角触发了安全停止
            if self.status_callback:
                self.status_callback("安全停止触发")
            self.is_running = False
            raise
        except Exception as e:
            if self.status_callback:
                self.status_callback(f"执行失败: {str(e)}")
            self.is_running = False
            raise