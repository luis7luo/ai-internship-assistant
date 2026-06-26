from pathlib import Path
from tempfile import TemporaryDirectory

from database import (
    create_analysis_record,
    delete_analysis_record,
    get_analysis_record,
    initialize_database,
    list_analysis_records,
    update_analysis_record,
)


def create_sample_analysis() -> dict:
    return {
        "extraction_method": "llm",
        "job_information": {
            "job_title": "Data Analyst Intern",
            "technical_skills": [
                "Python",
                "SQL",
            ],
            "soft_skills": [
                "Communication",
            ],
            "responsibilities": [
                "Analyze datasets",
            ],
            "education_requirements": [
                "Bachelor's degree",
            ],
            "experience_requirements": [],
            "keywords": [
                "analytics",
            ],
        },
        "job_skills": [
            "Python",
            "SQL",
        ],
        "resume_skills": [
            "Python",
        ],
        "matched_skills": [
            "Python",
        ],
        "missing_skills": [
            "SQL",
        ],
        "skill_match_score": 50,
    }


def test_database_history() -> None:
    with TemporaryDirectory() as temporary_directory:
        database_path = (
            Path(temporary_directory)
            / "test_history.db"
        )

        initialize_database(database_path)

        record_id = create_analysis_record(
            resume_text="Python project experience",
            job_description="Python and SQL required",
            analysis_result=create_sample_analysis(),
            database_path=database_path,
        )

        assert record_id > 0

        records = list_analysis_records(
            database_path
        )

        assert len(records) == 1
        assert records[0]["job_title"] == (
            "Data Analyst Intern"
        )
        assert records[0]["skill_match_score"] == 50

        record = get_analysis_record(
            record_id,
            database_path,
        )

        assert record is not None
        assert record["resume_text"] == (
            "Python project experience"
        )
        assert (
            record["analysis_result"][
                "skill_match_score"
            ]
            == 50
        )

        cover_letter = {
            "subject": "Application",
            "greeting": "Dear Hiring Manager,",
            "opening_paragraph": "I am applying.",
            "body_paragraphs": [
                "My experience is relevant."
            ],
            "closing_paragraph": "Thank you.",
            "sign_off": "Sincerely",
        }

        update_analysis_record(
            record_id=record_id,
            cover_letter=cover_letter,
            database_path=database_path,
        )

        updated_record = get_analysis_record(
            record_id,
            database_path,
        )

        assert updated_record is not None
        assert updated_record["cover_letter"] == (
            cover_letter
        )

        delete_analysis_record(
            record_id,
            database_path,
        )

        assert (
            get_analysis_record(
                record_id,
                database_path,
            )
            is None
        )


test_database_history()

print("All database tests passed.")