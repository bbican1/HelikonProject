from __future__ import annotations

from dotenv import load_dotenv

from pipelines.upload_pipeline.embedding.ollama_embedder import OllamaEmbedder
from pipelines.upload_pipeline.embedding.chunking import chunk

import argparse
import math
import sys
import time
from pathlib import Path

def cosine_similarity(vec1: list[float], vec2: list[float]) -> float:

    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(a * a for a in vec1))
    norm2 = math.sqrt(sum(b * b for b in vec2))
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot_product / (norm1 * norm2)


def main() -> int:
    load_dotenv()
    path = Path(__file__).resolve().parent
    sys.path.insert(0, str(path.parents[2]))

    parser = argparse.ArgumentParser(description="Testet Chunking + Embedding auf extrahierten Texten.")
    parser.add_argument("inputs", nargs="*", type=Path, default=[path / "output"],
                        help=".txt-Dateien oder Ordner (Standard: output/)")
    parser.add_argument("--size", type=int, default=1000)
    parser.add_argument("--overlap", type=int, default=150)
    parser.add_argument("--query", help="Suchfrage: zeigt die ähnlichsten Chunks")
    parser.add_argument("--top", type=int, default=3)
    args = parser.parse_args()

    files: list[Path] = []
    for p in args.inputs:
        files.extend(sorted(p.glob("*.txt")) if p.is_dir() else [p])

    if not files:
        print("Keine .txt-Dateien gefunden. Erst test_extractors ausführen.", file=sys.stderr)
        return 2
    embedder = OllamaEmbedder()
    print(f"Modell: {embedder.model}  size={args.size} overlap={args.overlap}\n")

    index: list[tuple[str,str, list[float]]] = []
    failed = 0
    for path in files:
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            print(f"SKIP  {path.name:<45} leerer Text (kein Embedding)")
            continue
        try:
            chunks = chunk(text, size=args.size, overlap=args.overlap)
            t0 = time.perf_counter()
            vectors = embedder.embed(chunks)
            dt = time.perf_counter() - t0

            assert len(vectors) == len(chunks), "Anzahl Vektoren != Anzahl Chunks"
            assert all(len(v) == embedder.dim for v in vectors), "Dimension passt nicht"

            print(f"OK    {path.name:<45} chars={len(text):<7} chunks={len(chunks):<4} "
                  f"dim={embedder.dim} {dt:.1f}s")
            if args.query:
                index.extend((path.name, c, v) for c, v in zip(chunks, vectors))
        except Exception as exc:
            failed += 1
            print(f"FAIL  {path.name:<45} {type(exc).__name__}: {exc}", file=sys.stderr)

    if args.query and index:
        q = embedder.embed([args.query])[0]
        ranked = sorted(index, key=lambda t: cosine_similarity(q, t[2]), reverse=True)[: args.top]
        print(f"\nTop {args.top} für: {args.query!r}")
        for name, chunk_text, vec in ranked:
            print(f"  {cosine_similarity(q, vec):.3f}  {name}: {chunk_text[:120]!r}")

    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())