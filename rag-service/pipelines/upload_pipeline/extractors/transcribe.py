from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def _model():
    from faster_whisper import WhisperModel
    return WhisperModel("small", device="cpu", compute_type="int8")


def extract(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Datei nicht gefunden: {path}")
    segments, _ = _model().transcribe(str(path), beam_size=5, vad_filter=True)
    return " ".join(s.text.strip() for s in segments)