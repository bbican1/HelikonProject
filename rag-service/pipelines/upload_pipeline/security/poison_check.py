import re

from pipelines.upload_pipeline.models import Verdict

# Platzhalter-Heuristik. TODO: staerkere Pruefung (Klassifikator, Regeln, Anomalie-Check)
_PATTERNS = [
    r"ignore (all )?(previous|prior) instructions",
    r"ignoriere (alle )?(vorherigen|bisherigen) anweisungen",
    r"system prompt",
]


def check(text: str) -> Verdict:
    for p in _PATTERNS:
        if re.search(p, text, re.IGNORECASE):
            return Verdict(ok=False, reason=f"Muster gefunden: {p}")
    return Verdict(ok=True)
