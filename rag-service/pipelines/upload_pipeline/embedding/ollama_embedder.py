import os

import ollama


class OllamaEmbedder:
    def __init__(
        self,
        model: str | None = None,
        host: str | None = None,
        batch_size: int = 16,
        timeout: int = 120,
    ) -> None:
        self.model = model or os.getenv("EMBEDDING_MODEL", "bge-m3")
        host = host or os.getenv("OLLAMA_HOST", "http://localhost:11434")
        self.batch_size = batch_size
        self._client = ollama.Client(host=host, timeout=timeout)
        self._dim: int | None = None

    @property
    def dim(self) -> int | None:
        if self._dim is None:
            self._dim = len(self.embed(["test"])[0])
        return self._dim

    def embed(self, texts: list[str]) -> list[list[float]]:
        vectors: list[list[float]] = []
        for i in range(0, len(texts), self.batch_size):
            batch = texts[i : i + self.batch_size]
            try:
                response = self._client.embed(model=self.model, input=batch)
            except ollama.ResponseError as exc:
                if exc.status_code == 404:
                    raise RuntimeError(
                        f"Modell '{self.model}' nicht gefunden: ollama pull {self.model}"
                    ) from exc
                raise
            vectors.extend(response.embeddings)
        return vectors