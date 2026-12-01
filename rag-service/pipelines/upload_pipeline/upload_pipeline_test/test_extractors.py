"""Standalone-Test nur fuer die Typ-Erkennung (detect.py), ohne Pipeline und Extraktoren."""

from __future__ import annotations

from pipelines.upload_pipeline.extractors.dispatcher import extract_text

import argparse
import sys
from pathlib import Path


def collect(paths: list[Path]) -> list[Path]:
    """Dateien direkt uebernehmen, Ordner rekursiv durchsuchen."""
    files: list[Path] = []
    for p in paths:
        if p.is_dir():
            files.extend(sorted(f for f in p.rglob("*") if f.is_file()))
        else:
            files.append(p)
    return files


def main() -> int:
    rag_service_dir = Path(__file__).resolve().parents[3]
    sys.path.insert(0, str(rag_service_dir))

    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(exist_ok=True)

    parser = argparse.ArgumentParser(description="Testet nur die Dateityp-Erkennung.")
    parser.add_argument("files", nargs="+", type=Path, help="Dateien oder Ordner")
    args = parser.parse_args()

    try:
        from pipelines.upload_pipeline.extractors.detect import (
            UnsupportedFileType,
            _sniff_mime,
            detect_type,
        )
    except Exception as exc:
        print(f"Importfehler: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2

    failed = 0
    for path in collect(args.files):
        mime = _sniff_mime(path)
        try:
            kind = detect_type(path)
            text = extract_text(kind, path)
            with open(f"{out_dir}/{path.name}.txt", 'w', encoding='utf-8') as file:
                file.write(text)
            print(f"OK    {path.name:<35} kind={kind:<6} mime={mime}")
        except UnsupportedFileType:
            failed += 1
            print(f"UNSUP {path.name:<35} kind=-      mime={mime}", file=sys.stderr)
        except Exception as exc:
            failed += 1
            print(f"FAIL  {path.name:<35} {type(exc).__name__}: {exc}", file=sys.stderr)

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())