from app.core.config import settings


def is_admin(email: str) -> bool:
    """
    Checks whether an email belongs
    to an administrator.
    """

    return (
        email.strip().lower()
        in settings.ADMIN_EMAILS
    )