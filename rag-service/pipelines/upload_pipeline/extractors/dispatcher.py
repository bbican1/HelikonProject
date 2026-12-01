from pathlib import Path
from typing import assert_never

from pipelines.upload_pipeline.extractors import ocr, pdf, plain, transcribe, docx
from pipelines.upload_pipeline.extractors.detect import Kind


def extract_text(kind: Kind, path: Path) -> str:
    match kind:
        case "image":
            return ocr.extract(path)
        case "pdf":
            return pdf.extract(path)
        case "docx":
            return docx.extract(path)
        case "text":
            return plain.extract(path)
        case "audio":
            return transcribe.extract(path)
        case _:
            assert_never(kind)