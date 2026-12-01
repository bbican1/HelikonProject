from dataclasses import dataclass


@dataclass
class Verdict:
    ok: bool
    reason: str | None = None
