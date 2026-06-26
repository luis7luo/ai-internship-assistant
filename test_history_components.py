from history_components import format_history_label


def test_format_history_label() -> None:
    record = {
        "id": 1,
        "created_at": "2026-06-26T17:30:00",
        "job_title": "Data Analyst Intern",
        "extraction_method": "llm",
        "skill_match_score": 75,
    }

    label = format_history_label(record)

    assert "Data Analyst Intern" in label
    assert "75%" in label
    assert "2026-06-26 17:30:00" in label


test_format_history_label()

print("All history component tests passed.")