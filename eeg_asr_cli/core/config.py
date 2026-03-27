import os
import configparser

def init_config():
    """初始化配置"""
    print("欢迎使用脑电实验室语音转写工具！")
    print("请选择语音转写服务商：")
    print("1. 火山云")
    print("2. 阿里云")
    print("3. 腾讯云")
    
    while True:
        choice = input("请输入选项编号：")
        if choice == "1":
            provider = "volcengine"
            break
        elif choice == "2":
            provider = "aliyun"
            break
        elif choice == "3":
            provider = "tencent"
            break
        else:
            print("输入有误，请重新输入")
    
    api_key = input("请输入API密钥：")
    
    # 获取用户主目录
    home_dir = os.path.expanduser("~")
    config_path = os.path.join(home_dir, ".eeg_asr_config.ini")
    
    # 创建配置文件
    config = configparser.ConfigParser()
    config["DEFAULT"] = {
        "provider": provider,
        "api_key": api_key
    }
    
    with open(config_path, "w") as f:
        config.write(f)
    
    print("配置已保存到用户主目录下的 .eeg_asr_config.ini 文件")

def load_config():
    """加载配置"""
    # 获取用户主目录
    home_dir = os.path.expanduser("~")
    config_path = os.path.join(home_dir, ".eeg_asr_config.ini")
    
    if not os.path.exists(config_path):
        raise Exception("请先运行`asrcli init`初始化你的API配置")
    
    config = configparser.ConfigParser()
    config.read(config_path)
    
    return {
        "provider": config["DEFAULT"]["provider"],
        "api_key": config["DEFAULT"]["api_key"]
    }
