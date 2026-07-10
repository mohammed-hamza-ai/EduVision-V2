from fastapi import (
    Depends,
    HTTPException,
    status,
)
from fastapi.security import (
    OAuth2PasswordBearer,
)

from app.auth.utils.jwt_utils import (
    JWTUtils,
)
from app.core.logger import (
    logger,
)
from app.users.models.user import (
    User,
)
from app.users.user_store import (
    user_manager,
)

oauth2_scheme = (
    OAuth2PasswordBearer(
        tokenUrl="/auth/google",
    )
)


jwt_utils = (
    JWTUtils()
)


def get_current_user(
    token: str = Depends(
        oauth2_scheme,
    ),
) -> User:
    """
    Returns the currently
    authenticated user.
    """

    logger.info(
        "Authenticating request."
    )

    try:

        user_id = (
            jwt_utils.get_user_id(
                token,
            )
        )

        user = (
            user_manager.get_user(
                user_id,
            )
        )

        if user is None:

            logger.warning(
                "Authenticated user not found."
            )

            raise HTTPException(
                status_code=(
                    status.HTTP_401_UNAUTHORIZED
                ),
                detail=(
                    "Invalid authentication credentials."
                ),
            )

        logger.info(
            "Authenticated user: %s",
            user.email,
        )

        return user

    except Exception:

        logger.warning(
            "Authentication failed."
        )

        raise HTTPException(
            status_code=(
                status.HTTP_401_UNAUTHORIZED
            ),
            detail=(
                "Invalid authentication credentials."
            ),
        )