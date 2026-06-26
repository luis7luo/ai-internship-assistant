import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional


DEFAULT_DATABASE_PATH = Path("application_history.db")


def get_connection(
    database_path: Path | str = DEFAULT_DATABASE_PATH,
) -> sqlite3.Connection:
    """Create and return a SQLite database connection."""
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database(
    database_path: Path | str = DEFAULT_DATABASE_PATH,
) -> None:
    """Create the analysis history table if it does not exist."""
    with get_connection(database_path) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS analysis_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                job_title TEXT NOT NULL,
                resume_text TEXT NOT NULL,
                job_description TEXT NOT NULL,
                extraction_method TEXT NOT NULL,
                skill_match_score INTEGER NOT NULL,
                analysis_result TEXT NOT NULL,
                application_advice TEXT,
                cover_letter TEXT,
                interview_preparation TEXT
            )
            """
        )


def serialize_optional_dict(
    value: Optional[dict],
) -> Optional[str]:
    """Convert an optional dictionary to JSON text."""
    if value is None:
        return None

    return json.dumps(
        value,
        ensure_ascii=False,
    )


def deserialize_optional_dict(
    value: Optional[str],
) -> Optional[dict]:
    """Convert optional JSON text back to a dictionary."""
    if value is None:
        return None

    return json.loads(value)


def create_analysis_record(
    resume_text: str,
    job_description: str,
    analysis_result: dict,
    application_advice: Optional[dict] = None,
    cover_letter: Optional[dict] = None,
    interview_preparation: Optional[dict] = None,
    database_path: Path | str = DEFAULT_DATABASE_PATH,
) -> int:
    """Save a new application analysis and return its record ID."""
    job_information = analysis_result["job_information"]

    job_title = (
        job_information.get("job_title")
        or "Untitled Position"
    )

    created_at = datetime.now().isoformat(
        timespec="seconds"
    )

    with get_connection(database_path) as connection:
        cursor = connection.execute(
            """
            INSERT INTO analysis_history (
                created_at,
                job_title,
                resume_text,
                job_description,
                extraction_method,
                skill_match_score,
                analysis_result,
                application_advice,
                cover_letter,
                interview_preparation
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                created_at,
                job_title,
                resume_text,
                job_description,
                analysis_result["extraction_method"],
                analysis_result["skill_match_score"],
                json.dumps(
                    analysis_result,
                    ensure_ascii=False,
                ),
                serialize_optional_dict(
                    application_advice
                ),
                serialize_optional_dict(
                    cover_letter
                ),
                serialize_optional_dict(
                    interview_preparation
                ),
            ),
        )

        return int(cursor.lastrowid)


def update_analysis_record(
    record_id: int,
    application_advice: Optional[dict] = None,
    cover_letter: Optional[dict] = None,
    interview_preparation: Optional[dict] = None,
    database_path: Path | str = DEFAULT_DATABASE_PATH,
) -> None:
    """Update generated AI content for an existing record."""
    with get_connection(database_path) as connection:
        connection.execute(
            """
            UPDATE analysis_history
            SET
                application_advice = ?,
                cover_letter = ?,
                interview_preparation = ?
            WHERE id = ?
            """,
            (
                serialize_optional_dict(
                    application_advice
                ),
                serialize_optional_dict(
                    cover_letter
                ),
                serialize_optional_dict(
                    interview_preparation
                ),
                record_id,
            ),
        )


def list_analysis_records(
    database_path: Path | str = DEFAULT_DATABASE_PATH,
) -> list[dict]:
    """Return history records from newest to oldest."""
    with get_connection(database_path) as connection:
        rows = connection.execute(
            """
            SELECT
                id,
                created_at,
                job_title,
                extraction_method,
                skill_match_score
            FROM analysis_history
            ORDER BY id DESC
            """
        ).fetchall()

    return [
        dict(row)
        for row in rows
    ]


def get_analysis_record(
    record_id: int,
    database_path: Path | str = DEFAULT_DATABASE_PATH,
) -> Optional[dict]:
    """Return one complete history record."""
    with get_connection(database_path) as connection:
        row = connection.execute(
            """
            SELECT *
            FROM analysis_history
            WHERE id = ?
            """,
            (record_id,),
        ).fetchone()

    if row is None:
        return None

    record = dict(row)

    record["analysis_result"] = json.loads(
        record["analysis_result"]
    )

    record["application_advice"] = (
        deserialize_optional_dict(
            record["application_advice"]
        )
    )

    record["cover_letter"] = (
        deserialize_optional_dict(
            record["cover_letter"]
        )
    )

    record["interview_preparation"] = (
        deserialize_optional_dict(
            record["interview_preparation"]
        )
    )

    return record


def delete_analysis_record(
    record_id: int,
    database_path: Path | str = DEFAULT_DATABASE_PATH,
) -> None:
    """Delete one history record."""
    with get_connection(database_path) as connection:
        connection.execute(
            """
            DELETE FROM analysis_history
            WHERE id = ?
            """,
            (record_id,),
        )