from google.auth.transport.requests import Request
from google.oauth2 import id_token

from app.core.config import (
    settings,
)
from app.core.logger import (
    logger,
)


class GoogleAuth:
    """
    Verifies Google ID tokens.
    """

    def verify_token(
        self,
        token: str,
    ) -> dict:
        """
        Verifies a Google ID
        token and returns the
        authenticated user's
        information.
        """

        logger.info(
            "Verifying Google ID token."
        )

        payload = (
            id_token.verify_oauth2_token(
                token,
                Request(),
                settings.GOOGLE_CLIENT_ID,
            )
        )

        if payload.get("email_verified") is not True:
            raise ValueError("Google email is not verified.")

        if not payload.get("sub"):
            raise ValueError("Missing Google user ID.")

        if not payload.get("email"):
            raise ValueError("Missing email address.")

        logger.info(
            "Google ID token verified "
            "for %s.",
            payload.get(
                "email",
            ),
        )

        return {
            "name": payload.get(
                "name",
            ),
            "email": payload.get(
                "email",
            ),
            "picture": payload.get(
                "picture",
            ),
            "google_id": payload.get(
                "sub",
            ),
        }