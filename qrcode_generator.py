#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
二维码生成器 - 跨平台GUI应用
支持Windows和Linux平台
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import qrcode
from PIL import Image, ImageTk
import os
import sys
from datetime import datetime


class QRCodeGenerator:
    """二维码生成器主类"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("二维码生成器 - 跨平台版")
        self.root.geometry("800x600")
        self.root.minsize(600, 500)
        
        # 设置窗口图标（如果有）
        try:
            self.root.iconbitmap(default='icon.ico')
        except:
            pass
        
        # 初始化变量
        self.qr_image = None
        self.current_qr_data = ""
        
        # 默认设置
        self.version_var = tk.StringVar(value="6")
        self.error_correction_var = tk.StringVar(value="M (中)")
        self.box_size_var = tk.StringVar(value="10")
        self.border_var = tk.StringVar(value="4")
        
        # 创建GUI
        self.setup_ui()
        
        # 设置窗口关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def setup_ui(self):
        """设置用户界面"""
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # 输入区域
        ttk.Label(main_frame, text="输入文本或URL:", font=("Arial", 11, "bold")).grid(
            row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # 创建文本输入框和滚动条
        text_frame = ttk.Frame(main_frame)
        text_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        text_frame.columnconfigure(0, weight=1)
        
        self.text_input = tk.Text(text_frame, height=8, width=60, font=("Arial", 10))
        self.text_input.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        text_scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=self.text_input.yview)
        text_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.text_input.configure(yscrollcommand=text_scrollbar.set)
        
        # 设置默认文本
        self.text_input.insert("1.0", "https://example.com")
        
        # 按钮区域
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        button_frame.columnconfigure(2, weight=1)
        
        # 生成按钮
        generate_btn = ttk.Button(button_frame, text="生成二维码", command=self.generate_qr_code,
                                  style="Accent.TButton")
        generate_btn.grid(row=0, column=0, padx=(0, 5), sticky=tk.E)
        
        # 设置按钮
        settings_btn = ttk.Button(button_frame, text="设置", command=self.open_settings)
        settings_btn.grid(row=0, column=1, padx=5)
        
        # 保存按钮
        save_btn = ttk.Button(button_frame, text="保存二维码", command=self.save_qr_code)
        save_btn.grid(row=0, column=2, padx=(5, 0), sticky=tk.W)
        
        # 二维码显示区域
        display_frame = ttk.LabelFrame(main_frame, text="二维码预览", padding="10")
        display_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        display_frame.columnconfigure(0, weight=1)
        display_frame.rowconfigure(0, weight=1)
        
        # 创建画布显示二维码
        self.canvas = tk.Canvas(display_frame, bg="white", relief=tk.SUNKEN, borderwidth=1)
        self.canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 状态栏
        self.status_bar = ttk.Label(main_frame, text="就绪", relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def generate_qr_code(self):
        """生成二维码"""
        # 获取输入文本
        text = self.text_input.get("1.0", tk.END).strip()
        
        if not text:
            messagebox.showwarning("输入为空", "请输入要生成二维码的文本或URL")
            return
        
        # 获取参数
        try:
            version = int(self.version_var.get())
            box_size = int(self.box_size_var.get())
            border = int(self.border_var.get())
            
            # 获取错误纠正级别
            error_correction_text = self.error_correction_var.get()
            error_correction_map = {
                "L (低)": qrcode.constants.ERROR_CORRECT_L,
                "M (中)": qrcode.constants.ERROR_CORRECT_M,
                "Q (高)": qrcode.constants.ERROR_CORRECT_Q,
                "H (最高)": qrcode.constants.ERROR_CORRECT_H
            }
            error_correction = error_correction_map.get(error_correction_text, qrcode.constants.ERROR_CORRECT_M)
            
        except ValueError:
            messagebox.showerror("参数错误", "请检查输入参数是否有效")
            return
        
        # 生成二维码
        try:
            qr = qrcode.QRCode(
                version=version,
                error_correction=error_correction,
                box_size=box_size,
                border=border,
            )
            qr.add_data(text)
            qr.make(fit=True)
            
            # 创建二维码图像
            img = qr.make_image(fill_color="black", back_color="white")
            self.qr_image = img
            self.current_qr_data = text
            
            # 在画布上显示
            self.display_qr_code(img)
            
            # 更新状态
            self.status_bar.config(text=f"二维码已生成 - 数据长度: {len(text)} 字符")
            
        except Exception as e:
            messagebox.showerror("生成错误", f"生成二维码时出错:\n{str(e)}")
            self.status_bar.config(text="生成失败")
    
    def display_qr_code(self, img):
        """在画布上显示二维码"""
        # 清空画布
        self.canvas.delete("all")
        
        # 调整图像大小以适应画布
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width <= 1 or canvas_height <= 1:
            canvas_width = 400
            canvas_height = 400
        
        # 调整图像大小
        img_resized = img.resize((min(canvas_width, canvas_height), 
                                 min(canvas_width, canvas_height)), Image.Resampling.LANCZOS)
        
        # 转换为PhotoImage
        self.photo_img = ImageTk.PhotoImage(img_resized)
        
        # 计算居中位置
        x = (canvas_width - self.photo_img.width()) // 2
        y = (canvas_height - self.photo_img.height()) // 2
        
        # 在画布上显示
        self.canvas.create_image(x, y, anchor=tk.NW, image=self.photo_img)
        
        # 添加边框
        self.canvas.create_rectangle(x, y, 
                                    x + self.photo_img.width(), 
                                    y + self.photo_img.height(),
                                    outline="gray", width=1)
    
    def save_qr_code(self):
        """保存二维码到文件"""
        if self.qr_image is None:
            messagebox.showwarning("无二维码", "请先生成二维码")
            return
        
        # 获取保存路径
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        default_filename = f"qrcode_{timestamp}.png"
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG 图像", "*.png"),
                ("JPEG 图像", "*.jpg;*.jpeg"),
                ("所有文件", "*.*")
            ],
            initialfile=default_filename
        )
        
        if file_path:
            try:
                # 保存图像
                self.qr_image.save(file_path)
                messagebox.showinfo("保存成功", f"二维码已保存到:\n{file_path}")
                self.status_bar.config(text=f"已保存: {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("保存失败", f"保存文件时出错:\n{str(e)}")
                self.status_bar.config(text="保存失败")
    
    def open_settings(self):
        """打开设置窗口"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("二维码设置")
        settings_window.geometry("500x400")
        settings_window.resizable(False, False)
        settings_window.transient(self.root)
        settings_window.grab_set()
        
        # 设置窗口图标
        try:
            settings_window.iconbitmap(default='icon.ico')
        except:
            pass
        
        # 创建设置界面
        settings_frame = ttk.Frame(settings_window, padding="20")
        settings_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        settings_window.columnconfigure(0, weight=1)
        settings_window.rowconfigure(0, weight=1)
        settings_frame.columnconfigure(1, weight=1)
        
        # 标题
        ttk.Label(settings_frame, text="二维码高级设置", font=("Arial", 14, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(0, 20), sticky=tk.W)
        
        # 二维码版本
        ttk.Label(settings_frame, text="二维码版本:").grid(row=1, column=0, sticky=tk.W, pady=(0, 10))
        version_combo = ttk.Combobox(settings_frame, textvariable=self.version_var, 
                                     values=[str(i) for i in range(1, 41)], width=15)
        version_combo.grid(row=1, column=1, sticky=tk.W, pady=(0, 10))
        ttk.Label(settings_frame, text="(1-40, 值越大容量越大)", font=("Arial", 9)).grid(
            row=1, column=2, sticky=tk.W, pady=(0, 10), padx=(5, 0))
        
        # 错误纠正级别
        ttk.Label(settings_frame, text="错误纠正级别:").grid(row=2, column=0, sticky=tk.W, pady=(0, 10))
        error_combo = ttk.Combobox(settings_frame, textvariable=self.error_correction_var,
                                   values=["L (低)", "M (中)", "Q (高)", "H (最高)"], width=15)
        error_combo.grid(row=2, column=1, sticky=tk.W, pady=(0, 10))
        
        # 二维码大小
        ttk.Label(settings_frame, text="模块大小:").grid(row=3, column=0, sticky=tk.W, pady=(0, 10))
        box_size_spin = ttk.Spinbox(settings_frame, from_=1, to=50, textvariable=self.box_size_var, width=15)
        box_size_spin.grid(row=3, column=1, sticky=tk.W, pady=(0, 10))
        ttk.Label(settings_frame, text="像素", font=("Arial", 9)).grid(
            row=3, column=2, sticky=tk.W, pady=(0, 10), padx=(5, 0))
        
        # 边框大小
        ttk.Label(settings_frame, text="边框大小:").grid(row=4, column=0, sticky=tk.W, pady=(0, 10))
        border_spin = ttk.Spinbox(settings_frame, from_=1, to=20, textvariable=self.border_var, width=15)
        border_spin.grid(row=4, column=1, sticky=tk.W, pady=(0, 10))
        ttk.Label(settings_frame, text="模块", font=("Arial", 9)).grid(
            row=4, column=2, sticky=tk.W, pady=(0, 10), padx=(5, 0))
        
        # 分隔线
        ttk.Separator(settings_frame, orient=tk.HORIZONTAL).grid(
            row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=20)
        
        # 按钮区域
        button_frame = ttk.Frame(settings_frame)
        button_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        
        # 确定按钮
        ok_btn = ttk.Button(button_frame, text="确定", command=settings_window.destroy,
                            style="Accent.TButton")
        ok_btn.grid(row=0, column=0, padx=(0, 5))
        
        # 取消按钮
        cancel_btn = ttk.Button(button_frame, text="取消", command=settings_window.destroy)
        cancel_btn.grid(row=0, column=1, padx=(5, 0))
        
        # 默认值按钮
        default_btn = ttk.Button(button_frame, text="恢复默认", command=self.restore_default_settings)
        default_btn.grid(row=0, column=2, padx=(10, 0))
        
        # 居中窗口
        settings_window.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - settings_window.winfo_width()) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - settings_window.winfo_height()) // 2
        settings_window.geometry(f"+{x}+{y}")
    
    def restore_default_settings(self):
        """恢复默认设置"""
        self.version_var.set("6")
        self.error_correction_var.set("M (中)")
        self.box_size_var.set("10")
        self.border_var.set("4")
        self.status_bar.config(text="设置已恢复为默认值")
    
    def on_closing(self):
        """窗口关闭事件"""
        if messagebox.askokcancel("退出", "确定要退出二维码生成器吗？"):
            self.root.destroy()
    
    def run(self):
        """运行应用程序"""
        self.root.mainloop()


def main():
    """主函数"""
    # 创建主窗口
    root = tk.Tk()
    
    # 设置主题（如果可用）
    try:
        root.tk.call("source", "azure.tcl")
        root.tk.call("set_theme", "dark")
    except:
        pass
    
    # 创建应用程序
    app = QRCodeGenerator(root)
    
    # 运行应用程序
    app.run()


if __name__ == "__main__":
    main()