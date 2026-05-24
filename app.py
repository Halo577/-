"""语音信息识别系统 - 主入口"""

import gradio as gr

from config import DEFAULT_VOICE
from services.asr import preload_model, transcribe_audio
from services.tts import get_voice_choices, text_to_speech

APP_TITLE = "语音信息识别系统"
APP_DESC = "支持 **语音识别（ASR）** 与 **语音合成（TTS）**，适用于语音转文字、文字朗读等场景。"

LANG_LABELS = {"zh": "中文", "en": "英文", "ja": "日语", "ko": "韩语"}


def run_asr(audio, language):
    try:
        if audio is None:
            return "请先上传音频文件或使用麦克风录制。", ""

        text, lang = transcribe_audio(audio, language=language or None)
        if lang:
            lang_label = LANG_LABELS.get(lang, lang)
            info = f"检测语言：{lang_label}"
        else:
            info = ""
        return text, info
    except Exception as exc:
        return f"识别失败：{exc}", ""


def run_tts(text, voice, speed):
    try:
        rate = f"{int(speed):+d}%"
        path, msg = text_to_speech(text, voice, rate)
        return path, msg
    except Exception as exc:
        return None, f"合成失败：{exc}"


def build_ui() -> gr.Blocks:
    ok, model_status = preload_model()
    status_line = f"**模型状态**：{model_status}" if ok else f"**模型状态**：⚠️ {model_status}"

    with gr.Blocks(title=APP_TITLE) as demo:
        gr.Markdown(f"# {APP_TITLE}")
        gr.Markdown(APP_DESC)
        gr.Markdown(status_line)

        with gr.Tabs():
            with gr.Tab("语音识别"):
                gr.Markdown(
                    "支持拖入或上传 **WAV、MP3、M4A、FLAC** 等常见格式；"
                    "也可使用麦克风录制后识别。"
                )
                with gr.Row():
                    with gr.Column(scale=1):
                        asr_audio = gr.Audio(
                            label="音频输入",
                            sources=["upload", "microphone"],
                            type="filepath",
                            format="wav",
                        )
                        asr_lang = gr.Dropdown(
                            label="识别语言",
                            choices=[
                                ("自动检测", ""),
                                ("中文", "zh"),
                                ("英文", "en"),
                                ("日语", "ja"),
                                ("韩语", "ko"),
                            ],
                            value="zh",
                        )
                        asr_btn = gr.Button("开始识别", variant="primary")
                    with gr.Column(scale=1):
                        asr_result = gr.Textbox(
                            label="识别结果",
                            lines=8,
                            placeholder="识别文字将显示在这里…",
                        )
                        asr_info = gr.Textbox(label="识别信息", interactive=False)

                asr_btn.click(
                    fn=run_asr,
                    inputs=[asr_audio, asr_lang],
                    outputs=[asr_result, asr_info],
                    show_progress="full",
                )

            with gr.Tab("语音合成"):
                gr.Markdown("输入文字，选择发音人和语速，系统将生成朗读音频。")
                with gr.Row():
                    with gr.Column(scale=1):
                        tts_text = gr.Textbox(
                            label="待合成文字",
                            lines=8,
                            placeholder="请输入要朗读的文字…",
                            value="你好，欢迎使用语音信息识别系统。",
                        )
                        tts_voice = gr.Dropdown(
                            label="发音人",
                            choices=get_voice_choices(),
                            value=DEFAULT_VOICE,
                        )
                        tts_speed = gr.Slider(
                            label="语速",
                            minimum=-50,
                            maximum=50,
                            step=5,
                            value=0,
                            info="负值减慢，正值加快",
                        )
                        tts_btn = gr.Button("开始合成", variant="primary")
                    with gr.Column(scale=1):
                        tts_audio = gr.Audio(label="合成音频", type="filepath")
                        tts_status = gr.Textbox(label="合成状态", interactive=False)

                tts_btn.click(
                    fn=run_tts,
                    inputs=[tts_text, tts_voice, tts_speed],
                    outputs=[tts_audio, tts_status],
                    show_progress="full",
                )

        gr.Markdown(
            "---\n"
            "**技术说明**：语音识别基于 Faster-Whisper 本地模型；"
            "语音合成基于 Microsoft Edge TTS（需联网）。"
        )

    return demo


if __name__ == "__main__":
    app = build_ui()
    app.launch(server_name="127.0.0.1", server_port=7860, inbrowser=True)
