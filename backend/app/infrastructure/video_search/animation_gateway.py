import requests

from app.core.config import (
    settings,
)
from app.core.logger import (
    logger,
)
from app.knowledge.models.animation import (
    Animation,
)


class AnimationGateway:
    """
    Gateway responsible for
    retrieving educational
    animations from YouTube.
    """

    BASE_URL = (
        "https://www.googleapis.com/"
        "youtube/v3/search"
    )

    def __init__(
        self,
    ) -> None:
        """
        Initializes the animation
        gateway.
        """

        self.api_key = (
            settings.YOUTUBE_API_KEY
        )

    def search_videos(
        self,
        query: str,
        limit: int = 5,
    ) -> list[Animation]:
        """
        Searches YouTube for
        educational animations.
        """

        logger.info(
            "Searching YouTube for '%s'.",
            query,
        )

        params = {
            "part": "snippet",
            "q": (
                f"{query} "
                "animation "
                "3D "
                "educational"
            ),
            "type": "video",
            "maxResults": limit,
            "key": self.api_key,
        }

        response = requests.get(
            self.BASE_URL,
            params=params,
            timeout=10,
        )

        response.raise_for_status()

        results = (
            response.json()
        )

        animations: list[
            Animation
        ] = []

        for item in (
            results.get(
                "items",
                [],
            )
        ):

            video_id = (
                item["id"][
                    "videoId"
                ]
            )

            snippet = (
                item[
                    "snippet"
                ]
            )

            animations.append(
                Animation(
                    title=snippet.get(
                        "title",
                        "",
                    ),
                    video_id=video_id,
                    video_url=(
                        "https://www.youtube.com/watch?v="
                        f"{video_id}"
                    ),
                    thumbnail_url=(
                        snippet
                        .get(
                            "thumbnails",
                            {},
                        )
                        .get(
                            "high",
                            {},
                        )
                        .get(
                            "url",
                            "",
                        )
                    ),
                    channel_name=(
                        snippet.get(
                            "channelTitle",
                            "",
                        )
                    ),
                )
            )

        logger.info(
            "Retrieved %d animation(s).",
            len(
                animations,
            ),
        )

        return animations