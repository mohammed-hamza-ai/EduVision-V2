from pydantic import (
    BaseModel,
)


class GoogleLoginRequest(
    BaseModel,
):
    """
    Request containing the
    Google ID token.
    """

    id_token: str