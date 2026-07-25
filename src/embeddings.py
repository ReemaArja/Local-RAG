from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    def __init__(self):
        print("Loading embedding model...")

        try:
            self.model = SentenceTransformer(
                "all-MiniLM-L6-v2"
            )
        except Exception as e:
            raise RuntimeError(f"Failed to load embedding model: {e}") from e

        print("Embedding model loaded.")

    def embed(self, text: str) -> list[float]:
        """Embed a single piece of text (e.g. a user query)."""

        embedding = self.model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embedding.tolist()

    def embed_batch(self, texts: list[str]):
        """
        Embed many chunks at once (e.g. during ingestion).

        Returns a numpy array of shape (len(texts), embedding_dim) so
        callers can zip() it with the original texts, same as before.
        Kept as a separate method (rather than looping embed()) so the
        underlying model can batch the encode call for speed.
        """

        return self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )


embedding_model = EmbeddingModel()