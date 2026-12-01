from pathlib import Path

from pipelines.upload_pipeline.config import PROCESSED
from pipelines.upload_pipeline.extractors import pdf, docx   # word.py = dein DOCX-Extractor
from pipelines.upload_pipeline.embedding import bge_m3, chunking
from pipelines.upload_pipeline.extractors import ocr, plain, transcribe
from pipelines.upload_pipeline.extractors.detect import detect_type
from pipelines.upload_pipeline.graph.state import PipelineState
from pipelines.upload_pipeline.security import poison_check
from pipelines.upload_pipeline.security.quarantine import quarantine
from pipelines.upload_pipeline.store import qdrant


def _save_text(doc_id: str, text: str) -> str:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    p = PROCESSED / f"{doc_id}.txt"
    p.write_text(text, encoding="utf-8")
    return str(p)


def _load_text(state: PipelineState) -> str:
    return Path(state["text_path"]).read_text(encoding="utf-8")


def detect_type_node(state: PipelineState) -> dict:
    return {"kind": detect_type(Path(state["path"])), "status": "processing"}


def ocr_node(state: PipelineState) -> dict:
    return {"text_path": _save_text(state["doc_id"], ocr.extract(Path(state["path"])))}


def transcribe_node(state: PipelineState) -> dict:
    return {"text_path": _save_text(state["doc_id"], transcribe.extract(Path(state["path"])))}


def read_text_node(state: PipelineState) -> dict:
    return {"text_path": _save_text(state["doc_id"], plain.extract(Path(state["path"])))}

_DOC_EXTRACTORS = {"pdf": pdf.extract, "docx": docx.extract}

def document_node(state: PipelineState) -> dict:
    text = _DOC_EXTRACTORS[state["kind"]](Path(state["path"]))
    return {"text_path": _save_text(state["doc_id"], text)}


def poison_check_node(state: PipelineState) -> dict:
    v = poison_check.check(_load_text(state))
    return {"verdict_ok": v.ok, "verdict_reason": v.reason}


def flag_node(state: PipelineState) -> dict:
    quarantine(Path(state["path"]), state["doc_id"], state.get("verdict_reason"))
    return {"status": "flagged"}


def embed_node(state: PipelineState) -> dict:
    chunks = chunking.chunk(_load_text(state))
    vectors = bge_m3.embed(chunks)
    qdrant.upsert("documents", state["doc_id"], chunks, vectors)
    return {"n_chunks": len(chunks)}


def finish_node(state: PipelineState) -> dict:
    return {"status": "done"}
