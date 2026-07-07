from enum import (
    Enum,
)


class ProcessingStatus(
    Enum,
):
    """
    Represents the current
    processing state of a
    document.
    """

    UPLOADED = (
        "uploaded"
    )

    PROCESSING = (
        "processing"
    )

    READY = (
        "ready"
    )

    FAILED = (
        "failed"
    )