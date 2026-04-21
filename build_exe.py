#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
构建可执行文件脚本
使用PyInstaller创建独立的可执行文件
"""

import os
import sys
import subprocess
import shutil

def check_pyinstaller():
    """检查PyInstaller是否安装"""
    try:
        import PyInstaller
        print("✓ PyInstaller 已安装")
        return True
    except ImportError:
        print("✗ PyInstaller 未安装")
        print("正在安装 PyInstaller...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("✓ PyInstaller 安装成功")
            return True
        except subprocess.CalledProcessError:
            print("✗ PyInstaller 安装失败")
            return False

def build_windows_exe():
    """构建Windows可执行文件"""
    print("\n构建Windows可执行文件...")
    
    # PyInstaller命令
    cmd = [
        "pyinstaller",
        "--onefile",           # 单文件
        "--windowed",          # 无控制台窗口
        "--name=QRCodeGenerator",  # 可执行文件名
        "--icon=icon.ico",     # 图标（如果存在）
        "--add-data=README.md;.",  # 包含README
        "--clean",             # 清理临时文件
        "qrcode_generator.py"
    ]
    
    # 如果图标不存在，移除图标参数
    if not os.path.exists("icon.ico"):
        cmd.remove("--icon=icon.ico")
        print("提示: icon.ico 未找到，使用默认图标")
    
    try:
        print(f"执行命令: {' '.join(cmd)}")
        subprocess.check_call(cmd)
        print("✓ Windows可执行文件构建成功")
        
        # 检查生成的文件
        exe_path = os.path.join("dist", "QRCodeGenerator.exe")
        if os.path.exists(exe_path):
            file_size = os.path.getsize(exe_path)
            print(f"✓ 可执行文件: {exe_path}")
            print(f"✓ 文件大小: {file_size / 1024 / 1024:.2f} MB")
            
            # 复制到项目根目录
            shutil.copy2(exe_path, "QRCodeGenerator.exe")
            print("✓ 已复制到项目根目录: QRCodeGenerator.exe")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ 构建失败: {e}")
        return False

def build_linux_exe():
    """构建Linux可执行文件"""
    print("\n构建Linux可执行文件...")
    
    # PyInstaller命令（Linux）
    cmd = [
        "pyinstaller",
        "--onefile",           # 单文件
        "--name=qrcode-generator",  # 可执行文件名
        "--add-data=README.md:.",  # 包含README
        "--clean",             # 清理临时文件
        "qrcode_generator.py"
    ]
    
    try:
        print(f"执行命令: {' '.join(cmd)}")
        subprocess.check_call(cmd)
        print("✓ Linux可执行文件构建成功")
        
        # 检查生成的文件
        exe_path = os.path.join("dist", "qrcode-generator")
        if os.path.exists(exe_path):
            file_size = os.path.getsize(exe_path)
            print(f"✓ 可执行文件: {exe_path}")
            print(f"✓ 文件大小: {file_size / 1024 / 1024:.2f} MB")
            
            # 添加执行权限
            os.chmod(exe_path, 0o755)
            print("✓ 已添加执行权限")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ 构建失败: {e}")
        return False

def create_zip_package():
    """创建ZIP发布包"""
    print("\n创建发布包...")
    
    import zipfile
    import datetime
    
    # 创建版本号
    version = "1.0.0"
    timestamp = datetime.datetime.now().strftime("%Y%m%d")
    
    # Windows包
    windows_zip = f"QRCodeGenerator_Windows_{version}_{timestamp}.zip"
    if os.path.exists("QRCodeGenerator.exe"):
        with zipfile.ZipFile(windows_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # 添加可执行文件
            zipf.write("QRCodeGenerator.exe", "QRCodeGenerator.exe")
            
            # 添加启动脚本
            if os.path.exists("start_qrcode_generator.bat"):
                zipf.write("start_qrcode_generator.bat", "start_qrcode_generator.bat")
            
            # 添加README
            if os.path.exists("README.md"):
                zipf.write("README.md", "README.md")
            
            # 添加requirements
            if os.path.exists("requirements.txt"):
                zipf.write("requirements.txt", "requirements.txt")
        
        print(f"✓ Windows发布包: {windows_zip}")
    
    # Linux包
    linux_zip = f"QRCodeGenerator_Linux_{version}_{timestamp}.zip"
    if os.path.exists(os.path.join("dist", "qrcode-generator")):
        with zipfile.ZipFile(linux_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # 添加可执行文件
            zipf.write(os.path.join("dist", "qrcode-generator"), "qrcode-generator")
            
            # 添加启动脚本
            if os.path.exists("start_qrcode_generator.sh"):
                zipf.write("start_qrcode_generator.sh", "start_qrcode_generator.sh")
            
            # 添加README
            if os.path.exists("README.md"):
                zipf.write("README.md", "README.md")
            
            # 添加requirements
            if os.path.exists("requirements.txt"):
                zipf.write("requirements.txt", "requirements.txt")
        
        print(f"✓ Linux发布包: {linux_zip}")
    
    # 源代码包
    source_zip = f"QRCodeGenerator_Source_{version}_{timestamp}.zip"
    source_files = [
        "qrcode_generator.py",
        "README.md",
        "requirements.txt",
        "start_qrcode_generator.bat",
        "start_qrcode_generator.sh",
        "test_qrcode.py",
        "build_exe.py"
    ]
    
    with zipfile.ZipFile(source_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for file in source_files:
            if os.path.exists(file):
                zipf.write(file, file)
    
    print(f"✓ 源代码包: {source_zip}")

def main():
    """主函数"""
    print("二维码生成器 - 构建工具")
    print("=" * 50)
    
    # 检查PyInstaller
    if not check_pyinstaller():
        print("请手动安装: pip install pyinstaller")
        return 1
    
    # 构建Windows可执行文件
    if sys.platform == "win32":
        build_windows_exe()
    else:
        print(f"当前平台: {sys.platform}，跳过Windows构建")
    
    # 构建Linux可执行文件
    if sys.platform.startswith("linux"):
        build_linux_exe()
    else:
        print(f"当前平台: {sys.platform}，跳过Linux构建")
    
    # 创建发布包
    create_zip_package()
    
    print("\n" + "=" * 50)
    print("构建完成！")
    print("=" * 50)
    
    # 清理建议
    print("\n清理构建文件:")
    print("  rm -rf build/ dist/ __pycache__/")
    print("  rm -f *.spec")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())