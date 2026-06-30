from app.conversation.models.message import Message

class PromptBuilder:
    """
    Responsible for constructing the prompt sent to the LLM.
    """

    @staticmethod
    def build_prompt(
        history: list[Message],
    ) -> str:
        """
        Constructs the prompt for the LLM
        from the conversation history.
        """

        prompt = (
            "You are EduVision, an AI educational assistant.\n\n"
            "Conversation:\n\n"
        )

        for message in history:

            role = message.role.value.capitalize()

            prompt += (
                f"{role}: {message.content}\n"
            )

        prompt += "\nAssistant:"

        return prompt
    