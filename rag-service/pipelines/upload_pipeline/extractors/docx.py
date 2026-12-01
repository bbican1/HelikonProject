import io
from pathlib import Path

from docx import Document
from PIL import Image

from pipelines.upload_pipeline.extractors.ocr import ocr_image


def extract(path: Path) -> str:
    doc = Document(path)
    parts = [p.text for p in doc.paragraphs if p.text.strip()]
    for rel in doc.part.rels.values():
        if "image" in rel.reltype:
            ocr = ocr_image(Image.open(io.BytesIO(rel.target_part.blob)))
            if ocr:
                parts.append(ocr)
    return "\n\n".join(parts)