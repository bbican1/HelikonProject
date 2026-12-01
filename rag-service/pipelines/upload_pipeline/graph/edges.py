from pipelines.upload_pipeline.graph.state import PipelineState


def route_by_type(state: PipelineState) -> str:
    return state["kind"]


def route_by_verdict(state: PipelineState) -> str:
    return "ok" if state["verdict_ok"] else "nein"
