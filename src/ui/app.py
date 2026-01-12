#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""自动点击工具主应用界面"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import List

from ..models import ClickGroup
from ..core import ClickExecutor


class AutoClickerApp:
    """自动点击工具主应用"""
    
    def __init__(self, root: tk.Tk):
        """
        初始化应用
        
        Args:
            root: Tkinter 根窗口
        """
        self.root = root
        self.root.title("桌面自动点击工具 - 多组循环")
        self.root.geometry("900x650")
        self.root.resizable(True, True)
        
        # 设置窗口最小尺寸 - 确保有足够空间显示底部按钮
        self.root.minsize(700, 600)
        
        # 配置样式
        self._configure_style()
        
        # 存储所有点击组
        self.click_groups: List[ClickGroup] = []
        
        # 点击执行器
        self.executor = ClickExecutor()
        
        # 绑定 ESC 键退出
        self.root.bind('<Escape>', lambda e: self.quit_app())
        
        # 配置窗口关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)
        
        self._create_widgets()
        # 初始创建第一组
        self.add_new_group()
    
    def _configure_style(self):
        """配置界面样式"""
        style = ttk.Style()
        
        # 尝试使用现代主题
        try:
            style.theme_use('clam')  # 使用clam主题，在macOS上更美观
        except:
            pass
        
        # 配置按钮样式
        style.configure('Title.TLabel', 
                       font=('Arial', 18, 'bold'),
                       foreground='#2c3e50')
        
        style.configure('Info.TLabel',
                       font=('Arial', 10),
                       foreground='#7f8c8d')
        
        style.configure('Status.TLabel',
                       font=('Arial', 11, 'bold'))
        
        style.configure('Action.TButton',
                       font=('Arial', 12, 'bold'),
                       padding=(20, 10))
        
        style.map('Action.TButton',
                 foreground=[('active', 'white'), ('!active', 'white')],
                 background=[('active', '#27ae60'), ('!active', '#2ecc71')])
    
    def _create_widgets(self):
        """创建界面组件"""
        # 主容器
        main_container = ttk.Frame(self.root, padding="15")
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # 标题区域
        header_frame = ttk.Frame(main_container)
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        title_label = ttk.Label(
            header_frame, 
            text="🎯 桌面自动点击工具", 
            style='Title.TLabel'
        )
        title_label.pack(anchor=tk.W)
        
        subtitle_label = ttk.Label(
            header_frame,
            text="多组循环点击配置",
            style='Info.TLabel'
        )
        subtitle_label.pack(anchor=tk.W, pady=(5, 0))
        
        # 说明文字
        info_label = ttk.Label(
            main_container, 
            text="💡 提示：从左往右依次配置每组，每组包含选点按钮、坐标显示、间隔时间设置",
            style='Info.TLabel',
            wraplength=850
        )
        info_label.pack(pady=(0, 15))
        
        # 配置组区域标签
        config_label = ttk.Label(
            main_container,
            text="📋 点击配置组",
            font=('Arial', 12, 'bold'),
            foreground='#34495e'
        )
        config_label.pack(anchor=tk.W, pady=(0, 8))
        
        # 可滚动区域用于显示所有组
        groups_frame_container = ttk.LabelFrame(
            main_container,
            padding="10",
            relief=tk.SOLID,
            borderwidth=1
        )
        # 确保可滚动区域不会占用全部空间，为底部按钮留出足够空间（约150像素）
        groups_frame_container.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # 创建Canvas和Scrollbar用于水平滚动
        canvas = tk.Canvas(
            groups_frame_container, 
            highlightthickness=0,
            bg='#f8f9fa',
            relief=tk.FLAT
        )
        scrollbar = ttk.Scrollbar(
            groups_frame_container, 
            orient="horizontal", 
            command=canvas.xview
        )
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(xscrollcommand=scrollbar.set)
        
        canvas.pack(side="top", fill="both", expand=True, padx=5, pady=5)
        scrollbar.pack(side="bottom", fill="x", padx=5)
        
        self.groups_frame = scrollable_frame
        
        # 控制按钮区域 - 确保始终在底部可见，使用固定高度
        control_frame = ttk.Frame(main_container)
        control_frame.pack(fill=tk.X, pady=(15, 0))
        
        # 按钮容器 - 左侧放置开始按钮
        button_container = ttk.Frame(control_frame)
        button_container.pack(side=tk.LEFT, anchor=tk.W)
        
        self.start_btn = ttk.Button(
            button_container, 
            text="▶ 开始执行", 
            command=self.start_clicking,
            style='Action.TButton',
            width=20
        )
        self.start_btn.pack(side=tk.LEFT)
        
        # 状态显示区域 - 中间显示状态
        status_container = ttk.Frame(control_frame)
        status_container.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(30, 20))
        
        status_title = ttk.Label(
            status_container,
            text="状态:",
            font=('Arial', 10, 'bold'),
            foreground='#7f8c8d'
        )
        status_title.pack(side=tk.LEFT, padx=(0, 8))
        
        self.status_label = ttk.Label(
            status_container, 
            text="未开始", 
            style='Status.TLabel',
            foreground="#95a5a6"
        )
        self.status_label.pack(side=tk.LEFT)
        
        # 底部提示信息 - 右侧显示
        footer_label = ttk.Label(
            control_frame,
            text="💡 按 ESC 键可退出程序",
            style='Info.TLabel',
            font=('Arial', 9),
            foreground='#7f8c8d'
        )
        footer_label.pack(side=tk.RIGHT, anchor=tk.E)
    
    def add_new_group(self):
        """新增一组点击配置"""
        group_index = len(self.click_groups)
        
        # 隐藏上一组的"新增"按钮（如果存在）
        if self.click_groups:
            last_group = self.click_groups[-1]
            if last_group.add_btn:
                last_group.add_btn.pack_forget()
        
        # 创建新组
        new_group = ClickGroup(
            self.groups_frame, 
            group_index, 
            on_add_new=self.add_new_group
        )
        self.click_groups.append(new_group)
        
        # 显示新增按钮
        if new_group.add_btn:
            new_group.add_btn.pack(pady=5)
        
        # 更新canvas滚动区域
        self.groups_frame.update_idletasks()
        self.root.update_idletasks()
    
    def start_clicking(self):
        """开始执行所有组的循环点击"""
        # 收集所有有效的配置
        configs = []
        for i, group in enumerate(self.click_groups):
            if not group.is_valid():
                messagebox.showerror(
                    "错误", 
                    f"组{i+1}配置无效！\n请确保已选择坐标且间隔时间大于0"
                )
                return
            configs.append(group.get_config())
        
        if not configs:
            messagebox.showerror("错误", "请至少添加一组点击配置")
            return
        
        # 停止之前的执行（如果有）
        self.executor.stop()
        
        # 更新 UI 状态
        self.start_btn.config(state=tk.DISABLED, text="⏸ 执行中...")
        self.status_label.config(text="正在执行循环点击...", foreground="#27ae60")
        
        # 定义状态更新回调
        def update_status(group_idx, x, y, interval):
            """更新执行状态"""
            self.root.after(0, lambda: self.status_label.config(
                text=f"执行组{group_idx+1} | 坐标: ({x}, {y}) | 间隔: {interval}秒",
                foreground="#27ae60"
            ))
        
        # 定义错误处理回调
        def handle_error(message):
            """处理错误"""
            self.root.after(0, lambda: self._handle_executor_error(message))
        
        # 设置执行器回调
        self.executor.status_callback = handle_error
        
        # 开始执行
        success = self.executor.start(configs, update_status)
        
        if not success:
            messagebox.showerror("错误", "启动失败，请检查配置")
            self.stop_clicking()
    
    def _handle_executor_error(self, message: str):
        """处理执行器错误"""
        if "安全停止" in message:
            messagebox.showinfo("安全停止", "鼠标移动到屏幕左上角，已自动停止点击")
            self.quit_app()
        else:
            messagebox.showerror("错误", message)
            self.stop_clicking()
    
    def stop_clicking(self):
        """停止点击"""
        self.executor.stop()
        self.start_btn.config(state=tk.NORMAL, text="▶ 开始执行")
        self.status_label.config(text="已停止", foreground="#95a5a6")
    
    def quit_app(self):
        """退出程序"""
        # 如果正在点击，先停止
        if self.executor.is_running:
            self.executor.stop()
        # 退出程序
        self.root.quit()
        self.root.destroy()