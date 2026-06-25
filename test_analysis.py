from analysis import analyze_application


def test_analyze_application_partial_match() -> None:
    resume_text = "Experience with Python, SQL and Git."
    job_description = "Required: Python, SQL, Excel and Power BI."

    result = analyze_application(
        resume_text,
        job_description,
    )

    assert result["job_skills"] == [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
    ]
    assert result["resume_skills"] == [
        "Python",
        "SQL",
        "Git",
    ]
    assert result["matched_skills"] == [
        "Python",
        "SQL",
    ]
    assert result["missing_skills"] == [
        "Excel",
        "Power BI",
    ]
    assert result["skill_match_score"] == 50


def test_analyze_application_without_known_job_skills() -> None:
    resume_text = "Computer Science student."
    job_description = "We need a motivated and responsible intern."

    result = analyze_application(
        resume_text,
        job_description,
    )

    assert result["job_skills"] == []
    assert result["matched_skills"] == []
    assert result["missing_skills"] == []
    assert result["skill_match_score"] == 0


test_analyze_application_partial_match()
test_analyze_application_without_known_job_skills()

print("All application analysis tests passed.")