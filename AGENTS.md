# AGENTS.md

## Cursor Cloud specific instructions

### Overview

This is a lightweight Python Voice Information Recognition System (语音信息识别系统) with ASR (speech-to-text via Faster-Whisper) and TTS (text-to-speech via Edge TTS), served through a Gradio web UI on port 7860.

### Running the application

```bash
python3 app.py
```

The app starts at `http://127.0.0.1:7860`. The `inbrowser=True` flag will attempt to open Chromium and produce harmless dbus errors in the terminal on headless environments — these can be ignored.

### Key caveats

- **Whisper model download**: On first launch, the ASR module downloads the Whisper `base` model (~150 MB) from `hf-mirror.com`. This is cached in `models/` directory. If the download fails, set `HF_ENDPOINT=https://huggingface.co` as a fallback.
- **TTS requires internet**: Edge TTS calls Microsoft's cloud API. It will not work without network access.
- **No database**: The app is stateless with no DB dependency.
- **No lint/test tooling**: The repository has no configured linter, formatter, or test framework. Validate by running `python3 -c "import app"` for import checks.

### Testing via Gradio API

```python
from gradio_client import Client
client = Client('http://127.0.0.1:7860')

# TTS test
result = client.predict('你好', '晓晓（女声，自然）', 0, api_name='/run_tts')

# ASR test (requires an audio file)
result = client.predict('path/to/audio.wav', 'zh', api_name='/run_asr')
```
