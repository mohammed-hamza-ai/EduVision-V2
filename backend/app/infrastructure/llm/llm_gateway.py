from dataclasses import dataclass

from google import genai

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
                    
                )
            )

            logger.info(
                "Response received from Gemini."
            )

            usage = response.usage_metadata

            if usage is not None:
                logger.info(
                    "Gemini token usage | "
                    "Input: %s | "
                    "Output: %s | "
                    "Thinking: %s | "
                    "Total: %s",
                    usage.prompt_token_count or 0,
                    usage.candidates_token_count or 0,
                    usage.thoughts_token_count or 0,
                    usage.total_token_count or 0,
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
                    
                )
            )

            logger.debug(
                "Text generated successfully."
            )

            usage = response.usage_metadata

            if usage is not None:
                logger.info(
                    "Gemini token usage | "
                    "Input: %s | "
                    "Output: %s | "
                    "Thinking: %s | "
                    "Total: %s",
                    usage.prompt_token_count or 0,
                    usage.candidates_token_count or 0,
                    usage.thoughts_token_count or 0,
                    usage.total_token_count or 0,
                )

            return response.text

        except Exception:

            logger.exception(
                "Gemini API Error"
            )

            raise