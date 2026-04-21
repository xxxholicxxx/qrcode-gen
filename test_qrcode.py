#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
二维码生成器测试脚本
测试核心功能是否正常工作
"""

import qrcode
from PIL import Image
import os
import sys

def test_qrcode_generation():
    """测试二维码生成功能"""
    print("测试二维码生成功能...")
    
    # 测试数据
    test_data = "https://example.com"
    
    try:
        # 创建二维码
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(test_data)
        qr.make(fit=True)
        
        # 生成图像
        img = qr.make_image(fill_color="black", back_color="white")
        
        # 保存测试图像
        test_filename = "test_qrcode.png"
        img.save(test_filename)
        
        # 验证文件存在
        if os.path.exists(test_filename):
            print(f"✓ 二维码生成成功: {test_filename}")
            
            # 检查文件大小
            file_size = os.path.getsize(test_filename)
            print(f"✓ 文件大小: {file_size} 字节")
            
            # 清理测试文件
            os.remove(test_filename)
            print("✓ 测试文件已清理")
        else:
            print("✗ 二维码文件未创建")
            return False
            
    except Exception as e:
        print(f"✗ 二维码生成失败: {e}")
        return False
    
    return True

def test_pil_import():
    """测试PIL导入"""
    print("\n测试PIL图像处理库...")
    try:
        # 创建一个测试图像
        test_img = Image.new('RGB', (100, 100), color='red')
        test_filename = "test_image.png"
        test_img.save(test_filename)
        
        if os.path.exists(test_filename):
            print("✓ PIL库工作正常")
            os.remove(test_filename)
            return True
        else:
            print("✗ PIL图像保存失败")
            return False
    except Exception as e:
        print(f"✗ PIL测试失败: {e}")
        return False

def test_dependencies():
    """测试所有依赖"""
    print("=" * 50)
    print("测试二维码生成器依赖")
    print("=" * 50)
    
    dependencies = [
        ("qrcode", "二维码生成库"),
        ("PIL", "图像处理库"),
        ("tkinter", "GUI库"),
    ]
    
    all_ok = True
    
    for module_name, description in dependencies:
        try:
            if module_name == "PIL":
                import PIL
                print(f"✓ {description} (PIL) 可用")
            elif module_name == "tkinter":
                import tkinter
                print(f"✓ {description} 可用")
            else:
                __import__(module_name)
                print(f"✓ {description} 可用")
        except ImportError as e:
            print(f"✗ {description} 不可用: {e}")
            all_ok = False
    
    return all_ok

def main():
    """主测试函数"""
    print("二维码生成器功能测试")
    print("=" * 50)
    
    # 测试依赖
    if not test_dependencies():
        print("\n✗ 依赖测试失败，请安装缺少的依赖")
        return 1
    
    # 测试二维码生成
    if not test_qrcode_generation():
        print("\n✗ 二维码生成测试失败")
        return 1
    
    # 测试PIL
    if not test_pil_import():
        print("\n✗ PIL测试失败")
        return 1
    
    print("\n" + "=" * 50)
    print("所有测试通过！ ✓")
    print("二维码生成器核心功能正常")
    print("=" * 50)
    
    # 提示如何运行GUI
    print("\n运行GUI应用程序:")
    print("  Windows: 双击 start_qrcode_generator.bat")
    print("  Linux:   ./start_qrcode_generator.sh")
    print("  或直接运行: python qrcode_generator.py")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())