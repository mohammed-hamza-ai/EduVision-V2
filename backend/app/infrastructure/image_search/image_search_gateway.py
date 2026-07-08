from serpapi import GoogleSearch

from app.core.config import (
    settings,
)
from app.core.logger import (
    logger,
)
from app.knowledge.models.web_image import (
    WebImage,
)


class ImageSearchGateway:
    """
    Gateway responsible for
    retrieving web images using
    SerpAPI.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the image
        search gateway.
        """

        self.api_key = (
            settings.SERP_API_KEY
        )

    def search_images(
        self,
        query: str,
        limit: int = 5,
    ) -> list[WebImage]:
        """
        Searches Google Images
        using SerpAPI.
        """

        logger.info(
            "Searching web images for '%s'.",
            query,
        )

        search = GoogleSearch(
            {
                "engine": "google",
                "tbm": "isch",
                "q": query,
                "api_key": self.api_key,
            }
        )

        results = (
            search.get_dict()
        )

        images: list[
            WebImage
        ] = []

        for image in (
            results.get(
                "images_results",
                [],
            )[:limit]
        ):

            image_url = (
                image.get(
                    "original",
                )
                or image.get(
                    "thumbnail",
                )
                or ""
            )

            source_url = (
                image.get(
                    "link",
                )
                or image.get(
                    "source",
                )
                or ""
            )

            images.append(
                WebImage(
                    title=image.get(
                        "title",
                        "",
                    ),
                    image_url=image_url,
                    source_url=source_url,
                )
            )

        logger.info(
            "Retrieved %d web image(s).",
            len(
                images,
            ),
        )

        return images