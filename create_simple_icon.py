#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
创建简单的应用程序图标
"""

from PIL import Image, ImageDraw
import os

def create_simple_qr_icon():
    """创建简单的二维码图标"""
    print("创建简单的二维码图标...")
    
    # 创建64x64图标
    size = 64
    img = Image.new('RGB', (size, size), color='white')
    draw = ImageDraw.Draw(img)
    
    # 绘制二维码样式的简单图案
    # 三个定位标记
    marker_size = size // 4
    
    # 左上角
    draw.rectangle([(2, 2), (marker_size+2, marker_size+2)], fill='black')
    draw.rectangle([(4, 4), (marker_size, marker_size)], fill='white')
    draw.rectangle([(6, 6), (marker_size-2, marker_size-2)], fill='black')
    
    # 右上角
    draw.rectangle([(size-marker_size-2, 2), (size-2, marker_size+2)], fill='black')
    draw.rectangle([(size-marker_size, 4), (size-4, marker_size)], fill='white')
    draw.rectangle([(size-marker_size+2, 6), (size-6, marker_size-2)], fill='black')
    
    # 左下角
    draw.rectangle([(2, size-marker_size-2), (marker_size+2, size-2)], fill='black')
    draw.rectangle([(4, size-marker_size), (marker_size, size-4)], fill='white')
    draw.rectangle([(6, size-marker_size+2), (marker_size-2, size-6)], fill='black')
    
    # 保存为ICO和PNG
    try:
        # 保存为ICO（包含多个尺寸）
        img16 = img.resize((16, 16), Image.Resampling.LANCZOS)
        img32 = img.resize((32, 32), Image.Resampling.LANCZOS)
        img48 = img.resize((48, 48), Image.Resampling.LANCZOS)
        img64 = img.resize((64, 64), Image.Resampling.LANCZOS)
        
        img16.save('icon.ico', 'ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
        
        # 保存为PNG
        img.save('icon.png', 'PNG')
        
        print("✓ 图标已创建: icon.ico, icon.png")
        
        # 显示文件信息
        if os.path.exists('icon.ico'):
            ico_size = os.path.getsize('icon.ico')
            print(f"✓ ICO文件大小: {ico_size} 字节")
        
        if os.path.exists('icon.png'):
            png_size = os.path.getsize('icon.png')
            print(f"✓ PNG文件大小: {png_size} 字节")
        
        return True
        
    except Exception as e:
        print(f"✗ 保存图标失败: {e}")
        return False

def main():
    """主函数"""
    print("二维码生成器 - 图标创建")
    print("=" * 50)
    
    try:
        from PIL import Image, ImageDraw
        print("✓ PIL库可用")
    except ImportError:
        print("✗ PIL库不可用")
        print("请安装: pip install pillow")
        return 1
    
    # 创建图标
    if create_simple_qr_icon():
        print("\n✓ 图标创建成功")
    else:
        print("\n✗ 图标创建失败")
        # 尝试创建最基本的图标
        try:
            img = Image.new('RGB', (64, 64), color='#2196F3')
            img.save('icon.ico', 'ICO')
            print("✓ 已创建基本蓝色图标")
        except:
            print("✗ 无法创建任何图标")
            return 1
    
    print("\n" + "=" * 50)
    print("完成！")
    print("=" * 50)
    
    print("\n图标文件:")
    if os.path.exists('icon.ico'):
        print("  • icon.ico - Windows应用程序图标")
    if os.path.exists('icon.png'):
        print("  • icon.png - 通用图标文件")
    
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())