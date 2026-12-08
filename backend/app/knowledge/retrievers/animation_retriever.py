from app.core.logger import (
    logger,
)
from app.infrastructure.video_search.animation_gateway import (
    AnimationGateway,
)
from app.knowledge.models.animation import (
    Animation,
)
from app.knowledge.models.retrieval_result import (
    RetrievalResult,
)
from uuid import UUID

from fastapi import HTTPException

from app.usage.usage_manager import (
    usage_manager,
)


class AnimationRetriever:
    """
    Retrieves educational
    animations using the
    animation gateway.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the animation
        retriever.
        """

        self.animation_gateway = (
            AnimationGateway()
        )

    def retrieve(
        self,
        knowledge: list[RetrievalResult],
        limit: int = 5,
    ) -> list[Animation]:
        """
        Retrieves relevant
        animations for the
        retrieved knowledge.
        """

        logger.info(
            "Retrieving animations..."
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
            "Animation search query: %s",
            search_query,
        )

        animations = (
            self.animation_gateway.search_videos(
                query=search_query,
                limit=limit,
            )
        )

        logger.info(
            "Retrieved %d animation(s).",
            len(
                animations,
            ),
        )

        return animations

    def search(
        self,
        query: str,
        limit: int = 5,
    ) -> list[Animation]:
        """
        Retrieves animations
        directly from the user's
        query.
        """

        logger.info(
            "Searching animations..."
        )

        animations = (
            self.animation_gateway.search_videos(
                query=query,
                limit=limit,
            )
        )

        logger.info(
            "Retrieved %d animation(s).",
            len(
                animations,
            ),
        )

        return animations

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
        Builds an educational
        animation search query.
        """

        query = " ".join(
            keywords[:8],
        )

        return (
            f"{query} "
            "animation "
            "3D "
            "explained "
            "educational"
        )