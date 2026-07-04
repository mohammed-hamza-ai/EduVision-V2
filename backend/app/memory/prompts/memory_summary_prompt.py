def build_memory_summary_prompt(
    memory: str,
) -> str:
    """
    Builds the prompt for
    memory summarization.
    """

    return f"""
You are creating a long-term memory for an AI educational assistant.

Summarize the interaction below so it can be retrieved and understood in future conversations.

Focus on:
- The user's question or request.
- The key information provided by the assistant.
- Important concepts, decisions, or conclusions.
- Preserve important technical terms.

Guidelines:
- Write one concise paragraph.
- Do not include greetings or filler.
- Do not invent information.
- Keep the summary factual.
- Maximum 100 words.

Interaction:

{memory}

Summary:
"""