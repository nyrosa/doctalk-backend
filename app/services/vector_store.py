
import chromadb

from app.config import settings


class VectorStore:

    def __init__(self):

        # Create a persistent ChromaDB database
        self.client = chromadb.PersistentClient(
            path=settings.CHROMA_DB_PATH
        )

        # Create or access our document collection
        self.collection = self.client.get_or_create_collection(
            name="docutalk_documents",
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(
        self,
        chunks: list[str],
        embeddings: list[list[float]],
        document_id: str,
        filename: str
    ):

        ids = [
            f"{document_id}_{i}"
            for i in range(len(chunks))
        ]

        metadatas = [
            {
                "document_id": document_id,
                "filename": filename,
                "chunk_index": i
            }
            for i in range(len(chunks))
        ]

        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=chunks,
            metadatas=metadatas
        )

        return len(ids)


vector_store = VectorStore()
