from openai import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    RateLimitError,
)

from llm_client import get_model_name, get_openai_client


def test_openai_connection() -> None:
    """Send a minimal request to verify the OpenAI API connection."""
    client = get_openai_client()
    model_name = get_model_name()

    print(f"Using model: {model_name}")
    print("Sending request...")

    try:
        response = client.responses.create(
            model=model_name,
            input=(
                "Reply with exactly this sentence: "
                "OpenAI API connection successful."
            ),
            max_output_tokens=50,
        )

        print("Model response:")
        print(response.output_text)

    except AuthenticationError:
        print(
            "Authentication failed. "
            "Check whether OPENAI_API_KEY is correct."
        )

    except RateLimitError:
        print(
            "The request was rate-limited or the API account "
            "does not currently have sufficient quota."
        )

    except APIConnectionError:
        print(
            "Could not connect to the OpenAI API. "
            "Check your internet connection."
        )

    except APIStatusError as error:
        print(
            f"OpenAI API returned status code "
            f"{error.status_code}."
        )
        print(error.message)


test_openai_connection()