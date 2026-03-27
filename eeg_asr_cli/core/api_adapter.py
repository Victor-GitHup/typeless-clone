import requests
import json

def process_stream(audio_stream, config):
    """处理音频流并调用语音识别API"""
    provider = config.get("provider")
    
    if provider == "volcengine":
        return _process_volcengine_stream(audio_stream, config)
    elif provider == "aliyun":
        # 预留阿里云适配
        print("阿里云适配暂未实现")
        return
    elif provider == "tencent":
        # 预留腾讯云适配
        print("腾讯云适配暂未实现")
        return
    else:
        print("未知的服务商，请检查配置")
        return

def _process_volcengine_stream(audio_stream, config):
    """处理火山云流式语音识别"""
    api_key = config.get("api_key")
    
    # 火山云流式语音识别API地址（示例，实际请根据官方文档调整）
    url = "https://openspeech.bytedance.com/api/v1/streaming/asr"
    
    # 请求头
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # 初始化请求参数
    params = {
        "app_id": "your_app_id",  # 需要根据实际情况设置
        "audio": {
            "format": "pcm",
            "sample_rate": 16000,
            "channel": 1
        },
        "asr": {
            "model": "your_model",  # 需要根据实际情况设置
            "language": "zh"
        }
    }
    
    try:
        # 创建流式请求
        with requests.post(url, headers=headers, json=params, stream=True) as response:
            if response.status_code != 200:
                print("API请求失败，请检查网络或配置")
                return
            
            # 处理流式响应
            for chunk in response.iter_content(chunk_size=1024):
                if chunk:
                    try:
                        # 解析响应数据
                        data = json.loads(chunk.decode('utf-8'))
                        
                        # 检查是否是最终识别结果
                        if data.get("type") == "final":
                            text = data.get("text", "")
                            if text:
                                print(text)
                    except json.JSONDecodeError:
                        # 忽略解析错误
                        pass
    except requests.RequestException as e:
        if "401" in str(e):
            print("API密钥错误，请检查你的配置")
        else:
            print(f"API调用失败：{str(e)}")
    
    # 发送音频数据（这里需要根据火山云API的实际要求调整）
    # 注意：实际实现中，可能需要使用websocket或其他方式发送流式数据
    # 这里仅作为示例，具体实现需要参考火山云官方文档
    for audio_chunk in audio_stream:
        if not audio_chunk:
            break
        # 这里需要将音频数据发送到API
        # 实际实现中，可能需要使用websocket或分块上传
