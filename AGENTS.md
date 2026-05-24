# AGENTS.md

## Cursor Cloud specific instructions

### Project overview

This is a Voice Information Recognition System (语音信息识别系统), a single-service Python application using Gradio for the web UI. It provides:
- **ASR** (Speech Recognition) via Faster-Whisper (offline, local model)
- **TTS** (Text-to-Speech) via Microsoft Edge TTS (requires internet)

### Running the app

```bash
python3 app.py
```

The app starts on `http://127.0.0.1:7860`. On first run, the Whisper `base` model (~150 MB) is auto-downloaded from `hf-mirror.com` and cached in `./models/`.

### Key caveats

- The entry point uses `inbrowser=True` which causes harmless dbus errors in headless environments — the server still runs fine.
- TTS requires outbound internet access to reach Microsoft Edge TTS servers.
- The `HF_ENDPOINT` env var defaults to `https://hf-mirror.com` for model downloads (set in `config.py`).
- There is no linter, formatter, or test framework configured in this project.
- Python 3.9+ is required; use `python3` (not `python`) as the command.

### Testing via API

You can test the Gradio app programmatically with `gradio_client`:

```python
from gradio_client import Client
client = Client('http://127.0.0.1:7860/')
# TTS test
result = client.predict('你好', '晓晓（女声，自然）', 0, api_name='/run_tts')
```
