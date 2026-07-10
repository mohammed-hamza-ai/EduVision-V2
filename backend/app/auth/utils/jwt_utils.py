from datetime import (
    datetime,
    timedelta,
    UTC,
)

from jose import jwt
from jose import JWTError

from app.core.config import (
    settings,
)
from app.core.logger import (
    logger,
)
from uuid import UUID


class JWTUtils:
    """
    Creates and verifies
    JSON Web Tokens.
    """

    def create_access_token(
        self,
        user_id: str,
    ) -> str:
        """
        Creates a JWT access
        token for the user.
        """

        logger.info(
            "Creating access token."
        )

        expire = (
            datetime.now(
                UTC,
            )
            + timedelta(
                minutes=(
                    settings.JWT_EXPIRATION_MINUTES
                ),
            )
        )

        payload = {
            "sub": user_id,
            "exp": expire,
        }

        token = jwt.encode(
            payload,
            settings.JWT_SECRET,
            algorithm=(
                settings.JWT_ALGORITHM
            ),
        )

        logger.info(
            "Access token created."
        )

        return token

    def verify_access_token(
        self,
        token: str,
    ) -> dict:
        """
        Verifies a JWT access
        token.
        """

        logger.info(
            "Verifying access token."
        )

        payload = jwt.decode(
            token,
            settings.JWT_SECRET,
            algorithms=[
                settings.JWT_ALGORITHM,
            ],
        )

        logger.info(
            "Access token verified."
        )

        return payload
    
    

    def get_user_id(
        self,
        token: str,
    ) -> UUID:
        """
        Returns the authenticated
        user's ID.
        """

        payload = (
            self.verify_access_token(
                token,
            )
        )

        return UUID(
            payload["sub"],
        )