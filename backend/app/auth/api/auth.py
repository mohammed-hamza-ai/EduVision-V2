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
from fastapi import (
    APIRouter,
    HTTPException,
    status,
)
from google.auth.exceptions import TransportError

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

    try:
        user, token = (
            auth_service.authenticate(
                request.id_token,
            )
        )

    except TransportError:
        logger.exception(
            "Google authentication service unavailable."
        )
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google authentication is temporarily unavailable.",
        )

    except ValueError:
        logger.warning(
            "Invalid Google ID token."
        )
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired Google ID token.",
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