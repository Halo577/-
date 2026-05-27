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
        logger.info("正在加载 Whisper 模型：%s …", WHISPER_MODEL)
        _model = WhisperModel(
            WHISPER_MODEL,
            device="cpu",
            compute_type="int8",
            download_root=MODEL_DIR,
        )
        return True, f"Whisper {WHISPER_MODEL} 模型已就绪"
    except Exception as exc:
        logger.exception("模型加载失败")
        return False, f"模型加载失败：{exc}"


def transcribe_audio(
    audio_path: str, language: str | None = None
) -> tuple[str, str]:
    """识别音频文件，返回 (识别文本, 检测到的语言代码)。"""
    global _model
    if _model is None:
        ok, msg = preload_model()
        if not ok:
            raise RuntimeError(msg)

    lang_arg = language if language else None
    segments, info = _model.transcribe(audio_path, language=lang_arg, beam_size=5)
    text = "".join(seg.text for seg in segments).strip()
    detected_lang = info.language if info else ""
    return text, detected_lang
