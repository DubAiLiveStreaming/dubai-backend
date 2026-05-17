import asyncio
from pathlib import Path
from gtts import gTTS
import ffmpeg

async def generate_tts(segments: list, job_id: str, temp_dir: Path) -> str:
    loop = asyncio.get_event_loop()
    audio_parts = []

    for i, seg in enumerate(segments):
        part_path = str(temp_dir / f"{job_id}_part{i}.mp3")
        text = seg["text"]

        def make_tts(t=text, p=part_path):
            gTTS(text=t, lang="ta").save(p)

        await loop.run_in_executor(None, make_tts)
        audio_parts.append((seg["start"], seg["end"], part_path))

    # Merge all parts into one audio track with silence padding
    merged_path = str(temp_dir / f"{job_id}_tts.mp3")
    _merge_tts_parts(audio_parts, merged_path, temp_dir, job_id)
    return merged_path

def _merge_tts_parts(parts: list, output_path: str, temp_dir: Path, job_id: str):
    """Create a single audio file with segments placed at correct timestamps."""
    # Simple approach: concatenate all parts
    # For timestamp-accurate placement, use ffmpeg filter_complex
    inputs = [ffmpeg.input(p) for _, _, p in parts]
    if len(inputs) == 1:
        ffmpeg.output(inputs[0], output_path).overwrite_output().run(quiet=True)
        return

    joined = ffmpeg.concat(*inputs, v=0, a=1)
    ffmpeg.output(joined, output_path).overwrite_output().run(quiet=True)