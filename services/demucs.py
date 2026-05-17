import os
from pathlib import Path

TEMP_DIR = Path(os.getenv("TEMP_DIR", "/tmp/dubai"))


async def separate_voice_bgm(audio_path: str, job_id: str = None) -> dict:
    """
    BYPASSED: Returns original audio as vocals.
    No external API calls. 100% reliable.
    BGM separation will be added in v2 (GPU server).
    """
    print(f"[Demucs] Bypassed — using original audio directly")
    return {
        "vocals": audio_path,   # use full audio for STT
        "bgm":    None,         # no BGM separation (not needed for MVP)
    }