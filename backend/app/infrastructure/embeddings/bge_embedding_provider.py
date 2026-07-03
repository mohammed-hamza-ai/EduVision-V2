from sentence_transformers import (
    SentenceTransformer,
)

from app.core.config import (
    settings,
)

from app.core.logger import logger

EMBEDDING_MODEL = "BAAI/bge-base-en-v1.5"

class BGEEmbeddingProvider:
    """
    Generates dense embeddings using
    the BAAI embedding model.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the embedding model.
        """

        logger.info(
            "Loading BGE embedding model..."
        )

        self.model = (
            SentenceTransformer(
                settings.EMBEDDING_MODEL
            )
        )

        logger.info(
            "BGE embedding model loaded."
        )

    def generate_embedding(
        self,
        text: str,
    ) -> list[float]:
        """
        Generates an embedding for
        the supplied text.
        """

        embedding = (
            self.model.encode(
                text,
                normalize_embeddings=True,
            )
        )

        return embedding.tolist()