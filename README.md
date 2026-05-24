# 语音信息识别系统

一个轻量级的语音处理小项目，包含 **语音识别（ASR）** 和 **语音合成（TTS）** 两大功能，提供 Web 图形界面，开箱即用。

## 功能特性

| 模块 | 说明 | 技术方案 |
|------|------|----------|
| 语音识别 | 上传音频或麦克风录音，转为文字 | Faster-Whisper（本地离线） |
| 语音合成 | 输入文字，生成朗读音频 | Edge TTS（微软语音，需联网） |

## 环境要求

- Python 3.9+
- Windows / macOS / Linux
- 首次运行会自动下载 Whisper 模型（约 150 MB，`base` 模型）

## 快速开始

### 1. 创建虚拟环境（推荐）

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 启动应用

```bash
python app.py
```

浏览器 `http://127.0.0.1:7860`。

## 使用说明

### 语音识别

1. 切换到「语音识别」标签页
2. 上传 `.wav` / `.mp3` 等音频文件，或点击麦克风图标录音
3. 选择识别语言（默认中文）
4. 点击「开始识别」，结果将显示在右侧文本框

### 语音合成

1. 切换到「语音合成」标签页
2. 输入要朗读的文字
3. 选择发音人和语速
4. 点击「开始合成」，生成后可在线播放或下载

## 项目结构

```
语音识别/
├── app.py              # 主程序（Gradio 界面）
├── config.py           # 配置文件
├── requirements.txt    # 依赖列表
├── services/
│   ├── asr.py          # 语音识别模块
│   └── tts.py          # 语音合成模块
└── outputs/            # 合成音频输出目录（自动创建）
```

## 配置说明

编辑 `config.py` 可调整：

- `WHISPER_MODEL`：识别模型大小（`tiny` / `base` / `small` / `medium`）
- `TTS_VOICES`：可选发音人列表
- `DEFAULT_LANGUAGE`：默认识别语言

## 常见问题

**Q: 拖入音频后显示错误？**  
A: 首次使用需联网下载 Whisper 模型。若出现 SSL/下载失败，项目已默认使用 `hf-mirror.com` 镜像；也可手动设置环境变量 `HF_ENDPOINT=https://hf-mirror.com` 后重启。

**Q: 首次识别很慢？**  
A: 首次运行需下载 Whisper 模型，之后会缓存到本地，速度会明显提升。

**Q: 语音合成失败？**  
A: Edge TTS 需要网络连接，请检查是否能访问微软服务。

**Q: 麦克风无法使用？**  
A: 请确保浏览器已授予麦克风权限；也可改用上传音频文件的方式。