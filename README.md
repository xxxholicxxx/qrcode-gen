# 二维码生成器 - 跨平台GUI应用

一个简单易用的二维码生成器，支持Windows和Linux平台。

## 功能特性

- 🎨 简洁直观的图形用户界面
- 🔧 可自定义二维码参数：
  - 二维码版本 (1-40)
  - 错误纠正级别 (L/M/Q/H)
  - 二维码大小
  - 边框大小
- 💾 支持保存为多种图像格式 (PNG, JPEG)
- 📱 实时预览生成的二维码
- 🌐 支持文本、URL等各种内容
- 🖥️ 完全跨平台 (Windows/Linux)

## 系统要求

- Python 3.7 或更高版本
- 支持的操作系统：
  - Windows 7/8/10/11
  - Linux (Ubuntu, Fedora, CentOS等)

## 安装方法

### 1. 克隆或下载项目

```bash
git clone https://github.com/yourusername/qrcode-generator.git
cd qrcode-generator
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

或者手动安装：

```bash
pip install qrcode[pil] pillow
```

## 使用方法

### 运行应用程序

```bash
python qrcode_generator.py
```

或者使用启动脚本：

**Windows:**
```bash
start_qrcode_generator.bat
```

**Linux/Mac:**
```bash
./start_qrcode_generator.sh
```

### 使用步骤

1. 在文本框中输入要生成二维码的内容（文本、URL等）
2. 根据需要调整二维码参数：
   - **二维码版本**: 1-40，值越大容量越大
   - **错误纠正级别**: L(低)、M(中)、Q(高)、H(最高)
   - **二维码大小**: 控制每个模块的像素大小
   - **边框大小**: 二维码周围的空白边框
3. 点击"生成二维码"按钮
4. 预览生成的二维码
5. 点击"保存二维码"按钮保存到本地文件

## 项目结构

```
qrcode-generator/
├── qrcode_generator.py    # 主应用程序
├── requirements.txt       # Python依赖
├── start_qrcode_generator.bat  # Windows启动脚本
├── start_qrcode_generator.sh   # Linux启动脚本
├── README.md             # 说明文档
└── icon.ico              # 应用程序图标（可选）
```

## 技术细节

- **GUI框架**: Tkinter (Python标准库)
- **二维码生成**: qrcode库
- **图像处理**: Pillow (PIL)
- **跨平台**: 纯Python实现，无需额外编译

## 开发

### 运行测试

```bash
python -m pytest tests/
```

### 构建可执行文件

使用PyInstaller创建独立可执行文件：

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon=icon.ico qrcode_generator.py
```

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

## 截图

![应用程序界面](screenshot.png)

## 常见问题

### Q: 应用程序无法启动
A: 确保已安装所有依赖：`pip install qrcode[pil] pillow`

### Q: 生成的二维码无法扫描
A: 尝试降低二维码版本或增加错误纠正级别

### Q: 在Linux上字体显示异常
A: 确保系统已安装Tkinter支持：`sudo apt-get install python3-tk`

### Q: 如何更改界面语言？
A: 目前仅支持中文界面，但代码结构支持国际化扩展