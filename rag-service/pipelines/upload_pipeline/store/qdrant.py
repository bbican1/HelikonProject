from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
from qdrant_client.http.models import VectorParams, Distance
from uuid import uuid5, NAMESPACE_URL

client = QdrantClient(url="http://localhost:6333")

def create_collection(collection: str, dim: int) -> None:
    if not client.collection_exists(collection):
        client.create_collection(
            collection_name=collection,
            vectors_config=VectorParams(size=dim, distance=Distance.COSINE),

        )

def upsert(collection: str, doc_id: str, chunks: list[str], vectors: list[list[float]]) -> None:
    points = [
        PointStruct(
            id=str(uuid5(NAMESPACE_URL, f"{doc_id}:{i}")),
            vector=vec,
            payload={"doc_id": doc_id, "chunk_index": i, "text": chunk},
        )
        for i, (chunk, vec) in enumerate(zip(chunks, vectors))
    ]
    client.upsert(
        collection_name=collection,
        wait=True,
        points=points
    )

def query(collection: str, query_vector: list[float], limit: int = 5) -> list[dict]:
    response = client.query_points(
        collection_name=collection,
        query_vector=query_vector,
        with_payload=False,
    ).points

    return response

def search_labels(text: str, limit: int = 5) -> list[str]:
    # TODO: aehnliche, bereits vergebene Labels aus der Collection "labels"
    return []


def write_labels(doc_id: str, labels: list[str]) -> None:
    # TODO: in Collection "labels" schreiben
    raise NotImplementedError
