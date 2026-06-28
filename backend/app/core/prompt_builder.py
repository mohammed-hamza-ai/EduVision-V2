class PromptBuilder:
    """
    Responsible for constructing the prompt sent to the LLM.
    """

    @staticmethod
    def build_prompt(user_message: str) -> str:
        """
        Constructs the prompt for the LLM.

        Args:
            user_message (str): The user's input.

        Returns:
            str: The final prompt.
        """

        return user_message