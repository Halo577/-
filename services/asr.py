"""语音识别模块 - 基于 Faster-Whisper"""

import logging

from faster_whisper import WhisperModel

from config import MODEL_DIR, WHISPER_MODEL

logger = logging.getLogger(__name__)

_model: WhisperModel | None = None


def preload_model() -> tuple[bool, str]:
    """预加载 Whisper 模型，返回 (是否成功, 状态信息)。"""
    global _model
    try:
        _model = WhisperModel(
            WHISPER_MODEL,
            device="cpu",
            compute_type="int8",
            download_root=MODEL_DIR,
        )
        return True, f"Whisper-{WHISPER_MODEL} 已就绪"
    except Exception as exc:
        logger.exception("模型加载失败")
        return False, f"模型加载失败：{exc}"


def transcribe_audio(
    audio_path: str, *, language: str | None = None
) -> tuple[str, str]:
    """
    识别音频文件，返回 (识别文本, 检测到的语言代码)。

    Parameters
    ----------
    audio_path : str
        音频文件路径（wav / mp3 等 soundfile 支持的格式）。
    language : str | None
        指定语言代码（如 ``"zh"``），``None`` 时自动检测。
    """
    global _model
    if _model is None:
        ok, msg = preload_model()
        if not ok:
            raise RuntimeError(msg)

    segments, info = _model.transcribe(
        audio_path,
        language=language or None,
        beam_size=5,
        vad_filter=True,
    )

    text = "".join(seg.text for seg in segments)
    detected = info.language if info else ""
    return text.strip(), detected
