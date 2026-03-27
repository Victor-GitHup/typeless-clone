#!/usr/bin/env python3
"""
打包脚本 - 使用PyInstaller将项目打包成单文件可执行程序
"""

import os
import sys
import subprocess
import platform


def get_output_name():
    """根据操作系统获取输出文件名"""
    system = platform.system()
    if system == "Windows":
        return "asrcli.exe"
    elif system == "Darwin":
        return "asrcli"
    else:
        return "asrcli"


def build():
    """执行打包"""
    print("开始打包...")
    
    # 获取当前目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    main_script = os.path.join(current_dir, "main.py")
    
    # 构建PyInstaller命令
    cmd = [
        "pyinstaller",
        "--onefile",  # 打包成单文件
        "--name", get_output_name(),
        "--clean",  # 清理临时文件
        "--noconfirm",  # 不确认直接覆盖
        main_script
    ]
    
    print(f"执行命令: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("打包成功！")
        print(f"输出文件: dist/{get_output_name()}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"打包失败: {e}")
        print(f"错误输出: {e.stderr}")
        return False


if __name__ == "__main__":
    success = build()
    sys.exit(0 if success else 1)
