import os

from llm_client import get_model_name


def test_get_model_name() -> None:
    """Test that the model name is loaded from the environment."""
    original_model = os.getenv("OPENAI_MODEL")

    os.environ["OPENAI_MODEL"] = "test-model"

    result = get_model_name()

    assert result == "test-model"

    if original_model is None:
        del os.environ["OPENAI_MODEL"]
    else:
        os.environ["OPENAI_MODEL"] = original_model


test_get_model_name()

print("All LLM configuration tests passed.")