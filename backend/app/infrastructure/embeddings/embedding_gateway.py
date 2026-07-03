from app.infrastructure.embeddings.bge_embedding_provider import (
    BGEEmbeddingProvider,
)


class EmbeddingGateway:
    """
    Gateway for generating text embeddings.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the embedding provider.
        """

        self.provider = (
            BGEEmbeddingProvider()
        )

    def generate_embedding(
        self,
        text: str,
    ) -> list[float]:
        """
        Generates an embedding for
        the supplied text.
        """

        return self.provider.generate_embedding(
            text
        )