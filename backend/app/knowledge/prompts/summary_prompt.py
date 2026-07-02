import json


def build_summary_prompt(
    chunk: str,
) -> str:
    """
    Builds the prompt for generating
    a concise educational summary of
    a knowledge chunk.
    """

    prompt = {
        "system_role": (
            "You are EduVision, an AI educational assistant "
            "specialized in understanding and summarizing "
            "educational textbook content."
        ),
        
        "version": "1.0",
        
        "use_case": (
            "The generated summary will be stored as part of "
            "EduVision's Retrieval-Augmented Generation (RAG) "
            "knowledge base. The summary should maximize "
            "semantic retrieval while preserving important "
            "educational information."
        ),

        "task": (
            "Generate a concise summary of the provided "
            "textbook chunk."
        ),

        "instructions": [
            "Summarize only the educational content.",
            "Preserve important definitions, facts, concepts, and technical terminology.",
            "Ignore advertisements, promotional text, website navigation, page numbers, and other irrelevant content.",
            "Do not introduce information that is not present in the source text.",
            "Do not make assumptions or infer missing information.",
            "Write in clear, formal academic English.",
            "Keep the summary between 3 and 5 sentences.",
            "Retain names of important entities, processes, algorithms, formulas, or biological structures when present.",
            "Ensure the summary is self-contained and understandable without additional context."
            "Do not replace technical terminology with simpler language."
            "If a definition is present, preserve it accurately."
            "Assume this summary will be used for semantic retrieval in a Retrieval-Augmented Generation (RAG) system."
            "Use the original terminology whenever possible. Do not replace terms with synonyms unless necessary for clarity."
        ],

        "input": {
            "text": chunk
        },

        "output": {
            "format": "plain_text",
            "field": "summary"
        }
    }

    return json.dumps(
        prompt,
        indent=4,
    )