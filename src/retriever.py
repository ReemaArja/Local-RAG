import json

import numpy as np

from config import DATABASE_PATH
from embeddings import embedding_model
from vector_store import VectorStore


class Retriever:

    def __init__(self):

        # Reuses the same DATABASE_PATH as ingest.py instead of
        # recomputing base_dir / "database" / "rag.db" independently,
        # so the two never drift apart.
        self.embedding_model = embedding_model

        # تحميل جميع الوثائق مرة واحدة
        self.documents = []

        store = VectorStore(str(DATABASE_PATH))

        try:
            rows = store.get_all_documents()
        finally:
            # All documents are loaded into memory right below, so the
            # connection isn't needed for the lifetime of the Retriever.
            store.close()

        for _, text, source, embedding in rows:
            self.documents.append(
                (
                    text,
                    source,
                    np.array(json.loads(embedding))
                )
            )

    @staticmethod
    def cosine_similarity(a, b):

        return np.dot(a, b) / (
            np.linalg.norm(a) * np.linalg.norm(b)
        )

    def search(self, query: str, top_k: int = 3):

        query_embedding = np.array(
            self.embedding_model.embed(query)
        )

        scores = []

        for text, source, embedding in self.documents:

            similarity = self.cosine_similarity(
                query_embedding,
                embedding
            )

            scores.append(
                (
                    similarity,
                    text,
                    source
                )
            )

        scores.sort(
            key=lambda x: x[0],
            reverse=True
        )

        return scores[:top_k]