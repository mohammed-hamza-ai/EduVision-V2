from dataclasses import dataclass

from google import genai
from google.genai import types

from app.core.config import settings
from app.core.logger import logger


@dataclass
class LLMResponse:
    """
    Internal response returned by
    the language model gateway.
    """

    response: str
    model: str


class LLMGateway:
    """
    Handles all communication
    with the Gemini API.
    """

    def __init__(
        self,
    ) -> None:

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY,
        )

        self.model = settings.GEMINI_MODEL


    def generate_response(
        self,
        prompt: str,
    ) -> LLMResponse:
        """
        Sends a prompt to Gemini and
        returns the generated response.
        """

        try:

            logger.info(
                "Calling model: %s",
                self.model,
            )

            response = (
                self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.7,
                    ),
                )
            )

            logger.info(
                "Response received from Gemini."
            )

            return LLMResponse(
                response=response.text,
                model=self.model,
            )

        except Exception:

            logger.exception(
                "Gemini API Error"
            )

            raise


    def generate_text(
        self,
        prompt: str,
        temperature: float = 0.7,
    ) -> str:
        """
        Sends a prompt to Gemini and
        returns generated text.
        """

        try:

            logger.debug(
                "Calling model: %s",
                self.model,
            )

            response = (
                self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=temperature,
                    ),
                )
            )

            logger.debug(
                "Text generated successfully."
            )

            return response.text

        except Exception:

            logger.exception(
                "Gemini API Error"
            )

            raise