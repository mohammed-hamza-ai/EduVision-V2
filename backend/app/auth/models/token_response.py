from pydantic import (
    BaseModel,
)

from app.users.models.user import (
    User,
)


class TokenResponse(
    BaseModel,
):
    """
    Response returned after
    successful authentication.
    """

    access_token: str

    token_type: str = (
        "bearer"
    )

    user: User