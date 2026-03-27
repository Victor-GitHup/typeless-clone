import os
import pyaudio
from pydub import AudioSegment
import io

def read_audio_file(file_path):
    """读取本地音频文件并转换为流式数据"""
    if not os.path.exists(file_path):
        print("找不到你输入的音频文件，请检查路径")
        return
    
    try:
        # 加载音频文件
        audio = AudioSegment.from_file(file_path)
        
        # 转换为16kHz、16bit、单声道
        audio = audio.set_frame_rate(16000)
        audio = audio.set_sample_width(2)  # 16bit
        audio = audio.set_channels(1)      # 单声道
        
        # 计算200ms的音频长度（16kHz * 0.2s = 3200 samples）
        segment_duration = 200  # 毫秒
        
        # 切分音频并返回迭代器
        for i in range(0, len(audio), segment_duration):
            segment = audio[i:i+segment_duration]
            # 转换为字节流
            buffer = io.BytesIO()
            segment.export(buffer, format="wav")
            buffer.seek(0)
            # 跳过WAV文件头，只返回音频数据
            # WAV文件头通常是44字节
            audio_data = buffer.read()[44:]
            yield audio_data
    except Exception as e:
        print(f"处理音频文件时出错：{str(e)}")
        return

def record_microphone_stream():
    """从麦克风实时采集音频"""
    # 音频参数
    FORMAT = pyaudio.paInt16  # 16bit
    CHANNELS = 1              # 单声道
    RATE = 16000              # 16kHz
    CHUNK = int(RATE * 0.2)   # 200ms的音频数据量
    
    p = pyaudio.PyAudio()
    
    try:
        # 打开音频流
        stream = p.open(
            format=FORMAT,
            channels=CHANNELS,
            rate=RATE,
            input=True,
            frames_per_buffer=CHUNK
        )
        
        while True:
            # 读取音频数据
            data = stream.read(CHUNK)
            yield data
    except Exception as e:
        print(f"录音时出错：{str(e)}")
    finally:
        # 关闭音频流
        if 'stream' in locals():
            stream.stop_stream()
            stream.close()
        p.terminate()
