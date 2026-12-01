import shutil
from pathlib import Path

from pipelines.upload_pipeline.config import QUARANTINE


def quarantine(path: Path, doc_id: str, reason: str | None) -> Path:
    QUARANTINE.mkdir(parents=True, exist_ok=True)
    target = QUARANTINE / f"{doc_id}_{path.name}"
    shutil.copy2(path, target)
    (QUARANTINE / f"{doc_id}.reason.txt").write_text(reason or "", encoding="utf-8")
    return target
