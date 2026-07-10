from app.auth.utils.google_auth import (
    GoogleAuth,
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
from app.users.services.user_manager import (
    UserManager,
)


class AuthService:
    """
    Handles user
    authentication.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the
        authentication service.
        """

        self.google_auth = (
            GoogleAuth()
        )

        self.jwt_utils = (
            JWTUtils()
        )

        self.user_manager = (
            UserManager()
        )

    def authenticate(
        self,
        id_token: str,
    ) -> tuple[
        User,
        str,
    ]:
        """
        Authenticates a user
        using a Google ID
        token.
        """

        logger.info(
            "Authenticating user."
        )

        profile = (
            self.google_auth.verify_token(
                id_token,
            )
        )

        user = (
            self.user_manager.get_user_by_email(
                profile["email"],
            )
        )

        if user is None:

            logger.info(
                "Creating new user."
            )

            user = User(
                name=profile["name"],
                email=profile["email"],
            )

            user = (
                self.user_manager.create_user(
                    user,
                )
            )

        token = (
            self.jwt_utils.create_access_token(
                str(
                    user.user_id,
                )
            )
        )

        logger.info(
            "Authentication successful."
        )

        return (
            user,
            token,
        )
        
        
    def get_user_by_email(
        self,
        email: str,
    ) -> User | None:
        """
        Retrieves a user by
        email address.
        """

        for user in (
            self.users.values()
        ):

            if (
                user.email
                == email
            ):

                return user

        return None