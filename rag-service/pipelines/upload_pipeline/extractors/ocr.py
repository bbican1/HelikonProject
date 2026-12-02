from pathlib import Path

import pytesseract
from PIL import Image, ImageOps
from pytesseract import Output

MIN_SIDE = 120
MIN_CONF = 55
MIN_LETTERS = 8


def _is_word(w: str) -> bool:
    w = w.strip()
    if len(w) < 2 and not w.isalnum():
        return False
    alnum = sum(c.isalnum() for c in w)

    if len(w) == 1 and not w.isdigit():
        return False
    return alnum >= 1 and (alnum / len(w)) >= 0.5


def _prepare_image(image: Image.Image) -> Image.Image:

    rgb = image.convert("RGB")
    w, h = rgb.size

    if max(w, h) < 1200:
        scale = min(3.0, 1200 / max(w, h))
        rgb = rgb.resize(
            (max(1, int(w * scale)), max(1, int(h * scale))),
            Image.Resampling.LANCZOS,
        )
    gray = ImageOps.grayscale(rgb)
    return ImageOps.autocontrast(gray, cutoff=1)


def ocr_image(image: Image.Image) -> str:
    if min(image.size) < MIN_SIDE:
        return ""

    prepared = _prepare_image(image)

    data = pytesseract.image_to_data(
        prepared,
        lang="deu+eng",
        config="--psm 6",
        output_type=Output.DICT,
    )

    kept_words: list[str] = []
    for raw_text, raw_conf in zip(data["text"], data["conf"]):
        word = raw_text.strip()
        if not word:
            continue
        try:
            conf = float(raw_conf)
        except (ValueError, TypeError):
            continue


        required_conf = MIN_CONF if len(word) >= 4 else MIN_CONF + 12
        if conf >= required_conf and _is_word(word):
            kept_words.append(word)

    text = " ".join(kept_words)
    if sum(ch.isalpha() for ch in text) < MIN_LETTERS:
        return ""
    return text


def extract(path: Path) -> str:
    with Image.open(path) as img:
        return ocr_image(img)