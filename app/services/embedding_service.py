import threading
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction


class EmbeddingService:
    """Generates normalized 384-d embeddings using ChromaDB's lightweight ONNX MiniLM model."""

    def __init__(self):
        self._model = None
        self._lock = threading.Lock()

    def _get_model(self) -> DefaultEmbeddingFunction:
        if self._model is None:
            with self._lock:
                if self._model is None:
                    self._model = DefaultEmbeddingFunction()
        return self._model

    def generate_embeddings(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []

        model = self._get_model()
        embeddings = model(texts)
        return [
            emb.tolist() if hasattr(emb, "tolist") else list(emb)
            for emb in embeddings
        ]


embedding_service = EmbeddingService()
