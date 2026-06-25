from job_extractor import (
    extract_job_information,
    find_matching_lines,
    split_non_empty_lines,
)


def test_split_non_empty_lines() -> None:
    text = """
    Data Analyst Intern

    Python and SQL required.
    """

    result = split_non_empty_lines(text)

    assert result == [
        "Data Analyst Intern",
        "Python and SQL required.",
    ]


def test_find_matching_lines() -> None:
    lines = [
        "Bachelor's degree is preferred.",
        "Strong communication skills.",
        "Previous internship experience is helpful.",
    ]

    result = find_matching_lines(
        lines,
        ["degree", "internship"],
    )

    assert result == [
        "Bachelor's degree is preferred.",
        "Previous internship experience is helpful.",
    ]


def test_extract_job_information() -> None:
    job_description = """
    Data Analyst Intern

    We are looking for a Computer Science student.
    Required skills: Python, SQL, Excel and Power BI.
    Bachelor's degree or currently pursuing a related degree.
    Previous internship experience is preferred.
    """

    result = extract_job_information(job_description)

    assert result["job_title"] == "Data Analyst Intern"

    assert result["skills"] == [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
    ]

    assert result["education_requirements"] == [
        "We are looking for a Computer Science student.",
        "Bachelor's degree or currently pursuing a related degree.",
    ]

    assert result["experience_requirements"] == [
        "Previous internship experience is preferred.",
    ]


def test_extract_empty_job_description() -> None:
    result = extract_job_information("")

    assert result == {
        "job_title": "",
        "skills": [],
        "education_requirements": [],
        "experience_requirements": [],
    }


test_split_non_empty_lines()
test_find_matching_lines()
test_extract_job_information()
test_extract_empty_job_description()

print("All job extraction tests passed.")