#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""点击组配置模型"""

import tkinter as tk
from tkinter import ttk, messagebox
import pyautogui


class ClickGroup:
    """点击组配置"""
    
    def __init__(self, parent_frame, group_index, on_add_new, on_remove=None):
        """
        初始化点击组
        
        Args:
            parent_frame: 父容器框架
            group_index: 组索引
            on_add_new: 新增组的回调函数
            on_remove: 删除组的回调函数（可选）
        """
        self.group_index = group_index
        self.frame = ttk.LabelFrame(
            parent_frame,
            text=f"组 {group_index + 1}",
            padding="12",
            relief=tk.RIDGE,
            borderwidth=2
        )
        self.frame.pack(side=tk.LEFT, padx=8, pady=5, fill=tk.Y)
        
        # 配置样式
        style = ttk.Style()
        style.configure('Group.TLabelFrame', background='white')
        style.configure('GroupButton.TButton', padding=(8, 6))
        style.configure('GroupLabel.TLabel', font=('Arial', 9, 'bold'))
        
        # 坐标变量
        self.x = tk.IntVar(value=0)
        self.y = tk.IntVar(value=0)
        self.interval = tk.DoubleVar(value=1.0)
        
        # 选点按钮
        self.select_btn = ttk.Button(
            self.frame, 
            text=f"📍 选点", 
            command=lambda: self.select_coordinates(parent_frame.winfo_toplevel()),
            style='GroupButton.TButton',
            width=15
        )
        self.select_btn.pack(pady=(0, 8))
        
        # 坐标显示区域
        coord_container = ttk.Frame(self.frame)
        coord_container.pack(pady=(0, 8))
        
        coord_title = ttk.Label(
            coord_container,
            text="坐标:",
            style='GroupLabel.TLabel',
            foreground='#7f8c8d'
        )
        coord_title.pack()
        
        self.coord_label = ttk.Label(
            coord_container, 
            text="未选择", 
            foreground="#e74c3c",
            font=('Arial', 10, 'bold'),
            width=14,
            relief=tk.SUNKEN,
            background='#f8f9fa',
            padding=(5, 3)
        )
        self.coord_label.pack(pady=(3, 0))
        
        # 间隔时间输入区域
        interval_container = ttk.Frame(self.frame)
        interval_container.pack(pady=(0, 8))
        
        interval_title = ttk.Label(
            interval_container,
            text="间隔时间:",
            style='GroupLabel.TLabel',
            foreground='#7f8c8d'
        )
        interval_title.pack()
        
        self.interval_entry = ttk.Entry(
            interval_container, 
            textvariable=self.interval, 
            width=12,
            font=('Arial', 10),
            justify=tk.CENTER
        )
        self.interval_entry.pack(pady=(3, 0))
        
        interval_unit = ttk.Label(
            interval_container,
            text="秒",
            font=('Arial', 9),
            foreground='#95a5a6'
        )
        interval_unit.pack()
        
        # 新增按钮（只在最后一组显示）
        self.add_btn = None
        if on_add_new:
            self.add_btn = ttk.Button(
                self.frame, 
                text="➕ 新增组", 
                command=on_add_new,
                style='GroupButton.TButton',
                width=15
            )
    
    def select_coordinates(self, parent_window):
        """选择屏幕坐标"""
        # 创建倒计时窗口
        countdown_window = tk.Toplevel(parent_window)
        countdown_window.title(f"选择坐标 - 组{self.group_index+1}")
        countdown_window.geometry("450x280")
        countdown_window.attributes('-topmost', True)
        countdown_window.resizable(False, False)
        
        # 设置窗口背景色
        countdown_window.configure(bg='#ecf0f1')
        
        # 居中显示
        countdown_window.update_idletasks()
        x = (countdown_window.winfo_screenwidth() // 2) - (450 // 2)
        y = (countdown_window.winfo_screenheight() // 2) - (280 // 2)
        countdown_window.geometry(f"450x280+{x}+{y}")
        
        # 主容器
        main_frame = tk.Frame(countdown_window, bg='#ecf0f1')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # 图标/提示
        icon_label = tk.Label(
            main_frame,
            text="🎯",
            font=("Arial", 32),
            bg='#ecf0f1'
        )
        icon_label.pack(pady=(0, 15))
        
        # 说明文字
        info_label = tk.Label(
            main_frame, 
            text="请将鼠标移动到目标位置",
            font=("Arial", 14, "bold"),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        info_label.pack(pady=(0, 5))
        
        hint_label = tk.Label(
            main_frame,
            text="倒计时结束后将自动捕获坐标",
            font=("Arial", 11),
            bg='#ecf0f1',
            fg='#7f8c8d'
        )
        hint_label.pack(pady=(0, 20))
        
        # 倒计时显示区域
        countdown_frame = tk.Frame(main_frame, bg='#2c3e50', relief=tk.RAISED, bd=2)
        countdown_frame.pack(pady=(0, 20))
        
        countdown_label = tk.Label(
            countdown_frame, 
            text="5", 
            font=("Arial", 48, "bold"), 
            fg="#e74c3c",
            bg="#2c3e50",
            width=3,
            height=1
        )
        countdown_label.pack(padx=20, pady=15)
        
        # 按钮容器
        button_frame = tk.Frame(main_frame, bg='#ecf0f1')
        button_frame.pack()
        
        cancel_btn = ttk.Button(
            button_frame, 
            text="❌ 取消", 
            command=countdown_window.destroy,
            width=15
        )
        cancel_btn.pack()
        
        # 倒计时
        def countdown(remaining):
            if remaining > 0:
                countdown_label.config(text=str(remaining))
                countdown_window.after(1000, lambda: countdown(remaining - 1))
            else:
                # 捕获当前鼠标位置
                x, y = pyautogui.position()
                self.x.set(x)
                self.y.set(y)
                self.coord_label.config(text=f"({x}, {y})", foreground="#27ae60")
                countdown_window.destroy()
                messagebox.showinfo(
                    "成功", 
                    f"组{self.group_index+1}已选择坐标: ({x}, {y})"
                )
        
        countdown(5)
    
    def get_config(self):
        """
        获取配置
        
        Returns:
            tuple: (x, y, interval) 坐标和间隔时间
        """
        return (self.x.get(), self.y.get(), self.interval.get())
    
    def is_valid(self):
        """
        检查配置是否有效
        
        Returns:
            bool: 配置是否有效
        """
        x, y, interval = self.get_config()
        return x >= 0 and y >= 0 and interval > 0
    
    def destroy(self):
        """销毁组件"""
        self.frame.destroy()