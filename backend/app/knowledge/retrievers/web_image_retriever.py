from app.core.logger import (
    logger,
)
from app.infrastructure.image_search.image_search_gateway import (
    ImageSearchGateway,
)
from app.knowledge.models.retrieval_result import (
    RetrievalResult,
)
from app.knowledge.models.web_image import (
    WebImage,
)


class WebImageRetriever:
    """
    Retrieves relevant web images
    using an internet image
    search provider.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the web image
        retriever.
        """

        self.image_search_gateway = (
            ImageSearchGateway()
        )

    def retrieve(
        self,
        knowledge: list[RetrievalResult],
        limit: int = 5,
    ) -> list[WebImage]:
        """
        Retrieves relevant web
        images for the retrieved
        knowledge.
        """

        logger.info(
            "Retrieving web images..."
        )

        keywords = (
            self._collect_keywords(
                knowledge,
            )
        )

        search_query = (
            self._build_search_query(
                keywords,
            )
        )

        logger.info(
            "Image search query: %s",
            search_query,
        )

        images = (
            self.image_search_gateway.search_images(
                query=search_query,
                limit=limit,
            )
        )

        logger.info(
            "Retrieved %d web image(s).",
            len(
                images,
            ),
        )

        return images
    
    
    def search(
        self,
        query: str,
        limit: int = 5,
    ) -> list[WebImage]:
        """
        Retrieves relevant web
        images directly from the
        user's query.
        """

        logger.info(
            "Searching web images..."
        )

        images = (
            self.image_search_gateway.search_images(
                query=query,
                limit=limit,
            )
        )

        logger.info(
            "Retrieved %d web image(s).",
            len(
                images,
            ),
        )

        return images

    def _collect_keywords(
        self,
        knowledge: list[RetrievalResult],
    ) -> list[str]:
        """
        Collects unique keywords
        from the retrieved
        knowledge.
        """

        keywords: list[str] = []

        for record in knowledge:

            keywords.extend(
                record.keywords,
            )

        return list(
            dict.fromkeys(
                keywords,
            )
        )

    def _build_search_query(
        self,
        keywords: list[str],
    ) -> str:
        """
        Builds an educational image
        search query from the
        retrieved keywords.
        """

        query = " ".join(
            keywords[:8],
        )

        return (
            f"{query} diagram illustration labeled educational"
        )