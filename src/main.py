#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桌面自动点击工具主入口"""

import tkinter as tk
from .ui import AutoClickerApp


def main():
    """主函数"""
    root = tk.Tk()
    app = AutoClickerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()