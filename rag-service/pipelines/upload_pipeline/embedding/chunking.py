def chunk(text: str, size: int = 1000, overlap: int = 150) -> list[str]:
    """Naives Zeichen-Chunking. TODO: satz-/absatzbasiert."""
    out, i = [], 0
    while i < len(text):
        out.append(text[i : i + size])
        i += size - overlap
    return out
