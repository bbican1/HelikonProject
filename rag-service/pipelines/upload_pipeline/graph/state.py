from typing import Literal, TypedDict


class PipelineState(TypedDict, total=False):
    doc_id: str
    path: str
    kind: Literal["text", "image", "audio", "pdf", "docx"]
    text_path: str
    verdict_ok: bool
    verdict_reason: str | None
    status: Literal["processing", "flagged", "done", "failed"]
    n_chunks: int
    labels: list[str]
