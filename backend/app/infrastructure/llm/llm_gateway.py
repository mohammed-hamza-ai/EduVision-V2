from google import genai
from google.genai import types
from app.core.logger import logger
from app.conversation.schemas.chat import ChatResponse
from app.core.config import settings


class LLMGateway:
    """
    Handles all communication with the Gemini API.
    """

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = settings.GEMINI_MODEL

    def generate_response(self, prompt: str) -> ChatResponse:
        """
        Sends a prompt to Gemini and returns the generated response.
        """

        try:
            logger.info(f"Calling model: {self.model}")

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.7,
                ),
            )

            logger.info("Response received from Gemini.")

            return ChatResponse(
                response=response.text,
                model=self.model,
            )

        except Exception:
            logger.exception("Gemini API Error")
            raise