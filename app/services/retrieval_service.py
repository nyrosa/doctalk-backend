
from app.services.embedding_service import embedding_service
from app.services.vector_store import vector_store


class RetrievalService:

    def retrieve(
        self,
        question: str,
        top_k: int = 3
    ) -> list[dict]:

        # 1. Convert user question into an embedding
        query_embedding = embedding_service.generate_embeddings(
            [question]
        )[0]

        # 2. Search ChromaDB
        results = vector_store.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        # 3. Extract retrieved information
        retrieved_chunks = []

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]
        ids = results["ids"][0]

        for i in range(len(documents)):

            retrieved_chunks.append({
                "id": ids[i],
                "text": documents[i],
                "metadata": metadatas[i],
                "distance": distances[i]
            })

        return retrieved_chunks


retrieval_service = RetrievalService()
