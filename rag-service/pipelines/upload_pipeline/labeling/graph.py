"""Label-Agent als Subgraph: propose -> validate -> (refine -> validate) -> write."""
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from pipelines.upload_pipeline.config import ALLOWED_LABELS, MAX_LABEL_ATTEMPTS, PROCESSED
from pipelines.upload_pipeline.store import qdrant


class LabelState(TypedDict, total=False):
    doc_id: str
    labels: list[str]       # gemeinsamer Key mit dem Hauptgraph
    candidates: list[str]
    attempts: int
    valid: bool


def propose(state: LabelState) -> dict:
    text = (PROCESSED / f"{state['doc_id']}.txt").read_text(encoding="utf-8")
    similar = qdrant.search_labels(text[:2000])
    # TODO: LLM-Aufruf (Ollama) mit JSON-Schema, nutzt `similar` als Kontext
    return {"candidates": similar[:3], "attempts": state.get("attempts", 0) + 1}


def validate(state: LabelState) -> dict:
    cands = [c for c in state.get("candidates", []) if c in ALLOWED_LABELS]
    return {"valid": bool(cands), "candidates": cands}


def route_after_validate(state: LabelState) -> str:
    if state["valid"]:
        return "write"
    return "refine" if state["attempts"] < MAX_LABEL_ATTEMPTS else "give_up"


def refine(state: LabelState) -> dict:
    # TODO: LLM erneut mit Fehlerhinweis (nur erlaubte Labels) aufrufen
    return {"attempts": state["attempts"] + 1, "candidates": []}


def write(state: LabelState) -> dict:
    qdrant.write_labels(state["doc_id"], state["candidates"])
    return {"labels": state["candidates"]}


def give_up(state: LabelState) -> dict:
    return {"labels": []}


def build_label_graph():
    g = StateGraph(LabelState)
    for name, fn in [("propose", propose), ("validate", validate), ("refine", refine),
                     ("write", write), ("give_up", give_up)]:
        g.add_node(name, fn)
    g.add_edge(START, "propose")
    g.add_edge("propose", "validate")
    g.add_conditional_edges("validate", route_after_validate,
                            {"write": "write", "refine": "refine", "give_up": "give_up"})
    g.add_edge("refine", "validate")
    g.add_edge("write", END)
    g.add_edge("give_up", END)
    return g.compile()
