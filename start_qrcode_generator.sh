#!/bin/bash

# 二维码生成器 - 跨平台GUI应用
# Linux启动脚本

echo "========================================"
echo "  二维码生成器 - 跨平台GUI应用"
echo "========================================"
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3，请先安装Python 3.7或更高版本"
    echo "Ubuntu/Debian: sudo apt-get install python3"
    echo "Fedora: sudo dnf install python3"
    echo "Arch: sudo pacman -S python"
    exit 1
fi

# 检查依赖是否安装
echo "检查依赖安装..."
python3 -c "import qrcode" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "正在安装依赖..."
    
    # 检查pip是否安装
    if ! command -v pip3 &> /dev/null; then
        echo "安装pip..."
        if command -v apt-get &> /dev/null; then
            sudo apt-get install -y python3-pip
        elif command -v dnf &> /dev/null; then
            sudo dnf install -y python3-pip
        elif command -v pacman &> /dev/null; then
            sudo pacman -S python-pip
        else
            echo "请手动安装pip3"
            exit 1
        fi
    fi
    
    # 安装依赖
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "依赖安装失败，请手动运行: pip3 install qrcode[pil] pillow"
        exit 1
    fi
fi

# 检查Tkinter支持（Linux上需要）
echo "检查Tkinter支持..."
python3 -c "import tkinter" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "警告: Tkinter未安装，GUI可能无法正常工作"
    echo "安装Tkinter:"
    echo "  Ubuntu/Debian: sudo apt-get install python3-tk"
    echo "  Fedora: sudo dnf install python3-tkinter"
    echo "  Arch: sudo pacman -S tk"
    echo ""
    read -p "是否继续? (y/n): " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# 运行应用程序
echo ""
echo "启动二维码生成器..."
echo ""
python3 qrcode_generator.py

if [ $? -ne 0 ]; then
    echo ""
    echo "应用程序启动失败"
fi