from unittest.mock import patch

from session_utils import (
    SESSION_KEYS,
    clear_analysis_results,
    initialize_session_state,
)


def test_initialize_session_state() -> None:
    fake_session_state = {}

    with patch(
        "session_utils.st.session_state",
        fake_session_state,
    ):
        initialize_session_state()

    for key in SESSION_KEYS:
        assert key in fake_session_state
        assert fake_session_state[key] is None


def test_initialize_does_not_overwrite_existing_values() -> None:
    fake_session_state = {
        "analysis_result": {
            "skill_match_score": 75,
        }
    }

    with patch(
        "session_utils.st.session_state",
        fake_session_state,
    ):
        initialize_session_state()

    assert fake_session_state["analysis_result"] == {
        "skill_match_score": 75,
    }


def test_clear_analysis_results() -> None:
    fake_session_state = {
        key: {"existing": "value"}
        for key in SESSION_KEYS
    }

    with patch(
        "session_utils.st.session_state",
        fake_session_state,
    ):
        clear_analysis_results()

    for key in SESSION_KEYS:
        assert fake_session_state[key] is None


test_initialize_session_state()
test_initialize_does_not_overwrite_existing_values()
test_clear_analysis_results()

print("All session utility tests passed.")