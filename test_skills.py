from skills import calculate_skill_match_score, find_skills


def test_find_skills() -> None:
    text = "Experience with Python, SQL and Power BI."

    result = find_skills(text)

    assert result == ["Python", "SQL", "Power BI"]


def test_calculate_skill_match_score() -> None:
    job_skills = ["Python", "SQL", "Excel", "Power BI"]
    matched_skills = ["Python", "SQL"]

    result = calculate_skill_match_score(job_skills, matched_skills)

    assert result == 50


test_find_skills()
test_calculate_skill_match_score()

print("All skill tests passed.")