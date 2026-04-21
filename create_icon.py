#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
创建简单的应用程序图标
生成一个简单的二维码图标
"""

from PIL import Image, ImageDraw
import os

def create_qr_icon():
    """创建二维码图标"""
    print("创建应用程序图标...")
    
    # 图标尺寸
    sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    
    # 创建图标
    icon_images = []
    
    for size in sizes:
        # 创建新图像
        img = Image.new('RGB', size, color='white')
        draw = ImageDraw.Draw(img)
        
        # 绘制简单的二维码样式图案
        width, height = size
        
        # 绘制三个定位标记（类似二维码）
        marker_size = width // 4
        
        # 左上角定位标记
        draw.rectangle([(1, 1), (marker_size, marker_size)], fill='black')
        draw.rectangle([(3, 3), (marker_size-2, marker_size-2)], fill='white')
        draw.rectangle([(5, 5), (marker_size-4, marker_size-4)], fill='black')
        
        # 右上角定位标记
        draw.rectangle([(width-marker_size-1, 1), (width-1, marker_size)], fill='black')
        draw.rectangle([(width-marker_size+2, 3), (width-3, marker_size-2)], fill='white')
        draw.rectangle([(width-marker_size+4, 5), (width-5, marker_size-4)], fill='black')
        
        # 左下角定位标记
        draw.rectangle([(1, height-marker_size-1), (marker_size, height-1)], fill='black')
        draw.rectangle([(3, height-marker_size+2), (marker_size-2, height-3)], fill='white')
        draw.rectangle([(5, height-marker_size+4), (marker_size-4, height-5)], fill='black')
        
        # 添加一些数据模块
        module_size = width // 8
        for i in range(2, 6):
            for j in range(2, 6):
                if (i + j) % 2 == 0:
                    x = i * module_size
                    y = j * module_size
                    draw.rectangle([(x, y), (x+module_size-1, y+module_size-1)], fill='black')
        
        icon_images.append(img)
    
    # 保存为ICO文件
    try:
        # 保存为PNG（用于其他用途）
        icon_images[-1].save('icon.png', 'PNG')
        print("✓ 图标已保存为 icon.png")
        
        # 保存为ICO（Windows图标）
        icon_images[0].save('icon.ico', 'ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
        print("✓ 图标已保存为 icon.ico")
        
        # 显示图标信息
        ico_size = os.path.getsize('icon.ico')
        png_size = os.path.getsize('icon.png')
        print(f"✓ ICO文件大小: {ico_size} 字节")
        print(f"✓ PNG文件大小: {png_size} 字节")
        
        return True
        
    except Exception as e:
        print(f"✗ 保存图标失败: {e}")
        return False

def create_simple_icon():
    """创建更简单的图标（备用）"""
    print("\n创建简单备用图标...")
    
    # 创建一个更简单的图标
    img = Image.new('RGB', (64, 64), color='#2196F3')  # 蓝色背景
    draw = ImageDraw.Draw(img)
    
    # 绘制白色方块
    draw.rectangle([(12, 12), (52, 52)], fill='white')
    
    # 绘制黑色方块（类似二维码）
    draw.rectangle([(16, 16), (20, 20)], fill='black')
    draw.rectangle([(44, 16), (48, 20)], fill='black')
    draw.rectangle([(16, 44), (20, 48)], fill='black')
    
    # 保存
    img.save('icon_simple.ico', 'ICO')
    img.save('icon_simple.png', 'PNG')
    
    print("✓ 简单图标已创建: icon_simple.ico, icon_simple.png")
    
    return True

def main():
    """主函数"""
    print("二维码生成器 - 图标创建工具")
    print("=" * 50)
    
    try:
        from PIL import Image, ImageDraw
        print("✓ PIL库可用")
    except ImportError:
        print("✗ PIL库不可用，请安装: pip install pillow")
        return 1
    
    # 创建图标
    if create_qr_icon():
        print("\n✓ 二维码图标创建成功")
    else:
        print("\n✗ 二维码图标创建失败，尝试创建简单图标")
        create_simple_icon()
    
    print("\n" + "=" * 50)
    print("图标创建完成！")
    print("=" * 50)
    
    print("\n使用方法:")
    print("1. 应用程序会自动使用 icon.ico 作为窗口图标")
    print("2. 构建可执行文件时使用: --icon=icon.ico")
    print("3. 如果图标不存在，应用程序会使用默认图标")
    
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())