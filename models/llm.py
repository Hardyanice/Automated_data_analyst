import json
import os
from typing import Any

import cohere
from dotenv import load_dotenv


load_dotenv()

COHERE_MODEL = "command-a-plus-05-2026"


def get_cohere_client() -> cohere.ClientV2:
    """
    Get and return Cohere client instance.

    """
    api_key = os.getenv("COHERE_API_KEY")

    if not api_key:
        raise ValueError(
            "COHERE_API_KEY is not set. "
            "Add it to the .env file."
        )

    return cohere.ClientV2(api_key=api_key)


def extract_text(response: Any) -> str:
    """
    Extract text from Cohere response.

    """
    for item in response.message.content:
        if getattr(item, "type", None) != "text":
            continue

        text = getattr(item, "text", None)

        if text is not None:
            return text

    raise ValueError(
        "Cohere response did not contain a text response."
    )


def chat(
        messages: list[dict[str, str]],
        response_format: dict[str, Any] | None = None,
) -> str:

    """
    Send a chat request to Cohere and return the response text.

    """
    client = get_cohere_client()

    kwargs = {
        "model": COHERE_MODEL,
        "messages": messages,
    }

    if response_format is not None:
        kwargs["response_format"] = response_format

    response = client.chat(**kwargs)

    return extract_text(response)

def chat_json(
        messages: list[dict[str, str]],
        schema: dict[str, Any],
)-> dict[str, Any]:
    """
    Send a Json request to Cohere and parse the response.

    """
    text = chat(
        messages=messages,
        response_format={
            "type": "json_object",
            "schema": schema,
        },
    )
    return json.loads(text)