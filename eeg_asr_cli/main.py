import sys
import io

# 强制设置标准输出编码为UTF-8，解决编码错误
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

import argparse
from core.config import init_config, load_config
from core.audio_input import read_audio_file, record_microphone_stream
from core.api_adapter import process_stream


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        prog="asrcli",
        description="脑电实验室语音转写工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="使用方法:\n  asrcli init  初始化API配置\n  asrcli run   启动语音转写，默认用麦克风，加--file可以处理本地音频文件"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="子命令")
    
    # init命令
    init_parser = subparsers.add_parser("init", help="初始化API配置")
    
    # run命令
    run_parser = subparsers.add_parser("run", help="启动语音转写")
    run_parser.add_argument("--file", type=str, help="本地音频文件路径")
    
    args = parser.parse_args()
    
    if args.command == "init":
        init_config()
    elif args.command == "run":
        try:
            config = load_config()
            
            if args.file:
                audio_stream = read_audio_file(args.file)
            else:
                audio_stream = record_microphone_stream()
            
            # 处理音频流
            if audio_stream:
                process_stream(audio_stream, config)
        except Exception as e:
            print(str(e))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
