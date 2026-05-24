"""项目配置"""

import os

# 项目根目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Whisper 模型：tiny / base / small / medium（越大越准但越慢）
WHISPER_MODEL = "base"

# 模型缓存目录（放在项目内，避免权限问题）
MODEL_DIR = os.path.join(BASE_DIR, "models")

# 默认识别语言，None 表示自动检测
DEFAULT_LANGUAGE = "zh"

# Hugging Face 镜像（国内网络推荐，解决 SSL/下载失败）
HF_ENDPOINT = os.environ.get("HF_ENDPOINT", "https://hf-mirror.com")
os.environ.setdefault("HF_ENDPOINT", HF_ENDPOINT)

# Edge TTS 中文语音列表
TTS_VOICES = {
    "晓晓（女声，自然）": "zh-CN-XiaoxiaoNeural",
    "云希（男声，自然）": "zh-CN-YunxiNeural",
    "云扬（男声，新闻）": "zh-CN-YunyangNeural",
    "晓伊（女声，温柔）": "zh-CN-XiaoyiNeural",
    "云健（男声，体育）": "zh-CN-YunjianNeural",
}

DEFAULT_VOICE = "晓晓（女声，自然）"

# 输出与临时目录
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
TEMP_DIR = os.path.join(BASE_DIR, "temp")

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)
