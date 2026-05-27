"""语音合成模块 - 基于 Edge TTS"""

import asyncio
import logging
import os
import time

import edge_tts

from config import OUTPUT_DIR, TTS_VOICES

logger = logging.getLogger(__name__)


def get_voice_choices() -> list[str]:
    """返回可用发音人名称列表（供 Gradio Dropdown 使用）。"""
    return list(TTS_VOICES.keys())


def text_to_speech(
    text: str, voice_label: str, rate: str = "+0%"
) -> tuple[str, str]:
    """将文字合成语音，返回 (音频文件路径, 状态信息)。"""
    if not text or not text.strip():
        raise ValueError("请输入要合成的文字")

    voice_id = TTS_VOICES.get(voice_label)
    if not voice_id:
        raise ValueError(f"未知的发音人：{voice_label}")

    filename = f"tts_{int(time.time())}.mp3"
    output_path = os.path.join(OUTPUT_DIR, filename)

    async def _synthesize():
        communicate = edge_tts.Communicate(text.strip(), voice_id, rate=rate)
        await communicate.save(output_path)

    asyncio.run(_synthesize())

    if not os.path.exists(output_path):
        raise RuntimeError("合成失败：输出文件未生成")

    return output_path, f"合成成功：{voice_label}，语速 {rate}"
