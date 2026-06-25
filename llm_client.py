import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


def get_openai_client() -> OpenAI:
    """Create an OpenAI client using the API key from environment variables."""
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY is missing. "
            "Please add it to your .env file."
        )

    return OpenAI(api_key=api_key)


def get_model_name() -> str:
    """Return the configured OpenAI model name."""
    model_name = os.getenv("OPENAI_MODEL")

    if not model_name:
        raise ValueError(
            "OPENAI_MODEL is missing. "
            "Please add it to your .env file."
        )

    return model_name