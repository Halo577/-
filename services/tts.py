"""语音合成模块 - 基于 Edge TTS"""

import asyncio
import logging
import os
import time

import edge_tts

from config import DEFAULT_VOICE, OUTPUT_DIR, TTS_VOICES

logger = logging.getLogger(__name__)


def get_voice_choices() -> list[str]:
    """返回可用发音人列表（供 Gradio Dropdown 使用）。"""
    return list(TTS_VOICES.keys())


def text_to_speech(
    text: str, voice_label: str, rate: str = "+0%"
) -> tuple[str, str]:
    """
    将文字合成为语音文件。

    Parameters
    ----------
    text : str
        待合成的文字内容。
    voice_label : str
        发音人显示名称（对应 ``TTS_VOICES`` 的键）。
    rate : str
        语速，如 ``"+10%"`` 或 ``"-20%"``。

    Returns
    -------
    tuple[str, str]
        (输出文件路径, 状态消息)
    """
    if not text or not text.strip():
        return "", "请输入要合成的文字。"

    voice_id = TTS_VOICES.get(voice_label)
    if not voice_id:
        voice_id = TTS_VOICES.get(DEFAULT_VOICE, "zh-CN-XiaoxiaoNeural")

    filename = f"tts_{int(time.time())}.mp3"
    output_path = os.path.join(OUTPUT_DIR, filename)

    async def _synthesize():
        communicate = edge_tts.Communicate(text, voice_id, rate=rate)
        await communicate.save(output_path)

    asyncio.run(_synthesize())

    if os.path.exists(output_path):
        return output_path, f"合成完成：{filename}"
    return "", "合成失败，未生成文件。"
