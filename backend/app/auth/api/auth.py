from fastapi import (
    APIRouter,
)

from app.auth.models.google_login_request import (
    GoogleLoginRequest,
)
from app.auth.models.token_response import (
    TokenResponse,
)
from app.auth.services.auth_service import (
    AuthService,
)
from app.core.logger import (
    logger,
)

router = APIRouter(
    prefix="/auth",
    tags=[
        "Authentication",
    ],
)

auth_service = (
    AuthService()
)


@router.post(
    "/google",
    response_model=TokenResponse,
)
def google_login(
    request: GoogleLoginRequest,
) -> TokenResponse:
    """
    Authenticates a user using
    a Google ID token.
    """

    logger.info(
        "Authenticating user via Google."
    )

    user, token = (
        auth_service.authenticate(
            request.id_token,
        )
    )

    logger.info(
        "User %s authenticated.",
        user.email,
    )

    return TokenResponse(
        access_token=token,
        user=user,
    )