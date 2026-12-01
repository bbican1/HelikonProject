import io
from pathlib import Path

try:
    from pymupdf import fitz
except ImportError:
    import pymupdf as fitz
from PIL import Image

from pipelines.upload_pipeline.extractors.ocr import ocr_image

MIN_TEXT_CHARS = 50   


def extract(path: Path) -> str:
    parts: list[str] = []
    with fitz.open(path) as doc:
        for page in doc:
            text = page.get_text().strip()
            if len(text) < MIN_TEXT_CHARS:
                pix = page.get_pixmap(dpi=300)
                img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                parts.append(ocr_image(img))
                continue
            parts.append(text)
            for xref, *_ in page.get_images(full=True):
                data = doc.extract_image(xref)["image"]
                ocr = ocr_image(Image.open(io.BytesIO(data)))
                if ocr:
                    parts.append(ocr)
    return "\n\n".join(p for p in parts if p)