from fastapi import Request
from fastapi.responses import JSONResponse


class EduVisionError(Exception):
    """
    Base exception for all EduVision application errors.
    """

    def __init__(
        self,
        message: str,
        status_code: int,
    ):
        super().__init__(message)
        self.status_code = status_code


async def eduvision_error_handler(
    request: Request,
    exc: EduVisionError,
):
    """
    Converts EduVision exceptions into HTTP responses.
    """

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": str(exc),
        },
    )