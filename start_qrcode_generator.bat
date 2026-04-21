@echo off
chcp 65001 >nul
echo ========================================
echo   二维码生成器 - 跨平台GUI应用
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.7或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 检查依赖是否安装
echo 检查依赖安装...
python -c "import qrcode" >nul 2>&1
if errorlevel 1 (
    echo 正在安装依赖...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo 依赖安装失败，请手动运行: pip install qrcode[pil] pillow
        pause
        exit /b 1
    )
)

REM 运行应用程序
echo.
echo 启动二维码生成器...
echo.
python qrcode_generator.py

if errorlevel 1 (
    echo.
    echo 应用程序启动失败
    pause
)