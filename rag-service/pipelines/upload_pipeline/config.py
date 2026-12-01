from pathlib import Path

DATA_DIR = Path("data")
INCOMING = DATA_DIR / "incoming"
PROCESSED = DATA_DIR / "processed"      # extrahierte Texte: <doc_id>.txt
QUARANTINE = DATA_DIR / "quarantine"    # geflaggte Dateien
CHECKPOINT_DB = DATA_DIR / "checkpoints.sqlite"

MAX_LABEL_ATTEMPTS = 2
ALLOWED_LABELS = {"mathematik", "informatik", "recht", "organisation", "sonstiges"}  # Beispiel-Taxonomie
