from pydantic import (
    BaseModel,
)

from app.knowledge.models.animation import (
    Animation,
)


class AnimationResponse(
    BaseModel,
):
    """
    Response containing the
    retrieved educational
    animations.
    """

    animations: list[
        Animation
    ]