from pathlib import Path

import pytesseract
from PIL import Image

MIN_SIDE = 100

def ocr_image(image: Image.Image) -> str:
    if min(image.size) < MIN_SIDE:
        return ""
    return pytesseract.image_to_string(image.convert("RGB"), lang="deu+eng").strip()


def extract(path: Path) -> str:
    with Image.open(path) as img:
        return ocr_image(img)

