import json


def build_keyword_prompt(
    summary: str,
    text: str,
) -> str:
    """
    Builds the prompt for extracting
    educational keywords from a
    knowledge chunk.
    """

    prompt = {
        "system_role": (
            "You are EduVision, an AI educational assistant "
            "specialized in understanding and indexing "
            "educational textbook content."
        ),

        "use_case": (
            "The extracted keywords will be stored as part of "
            "EduVision's Retrieval-Augmented Generation (RAG) "
            "knowledge base to improve semantic retrieval "
            "and document indexing."
        ),

        "task": (
            "Extract the most important educational keywords "
            "from the provided textbook chunk."
        ),

        "instructions": [
            "Use both the summary and the original text.",
            "Extract only educationally meaningful keywords.",
            "Preserve the original terminology whenever possible.",
            "Do not invent new terminology.",
            "Prioritize technical terms, concepts, anatomical structures, algorithms, formulas, processes, diseases, programming constructs, and proper nouns.",
            "Exclude stop words, common verbs, adjectives, and filler words.",
            "Do not include duplicate keywords.",
            "Return between 5 and 15 keywords.",
            "Return keywords ordered from most important to least important.",
            "Do not include generic words."
            "Return only valid JSON."
            "Prefer domain-specific concepts."
        ],

        "input": {
            "summary": summary,
            "text": text,
        },

        "output": {
            "format": "json",
            "schema": {
                "keywords": [
                    "string"
                ]
            }
        },
    }

    return json.dumps(
        prompt,
        indent=4,
    )