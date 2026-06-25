from skills import find_skills


EDUCATION_KEYWORDS = [
    "bachelor",
    "master",
    "degree",
    "diploma",
    "computer science student",
    "currently pursuing",
]

EXPERIENCE_KEYWORDS = [
    "experience",
    "internship",
    "years of",
    "previously worked",
]


def split_non_empty_lines(text: str) -> list[str]:
    """Split text into stripped, non-empty lines."""
    return [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]


def find_matching_lines(
    lines: list[str],
    keywords: list[str],
) -> list[str]:
    """Return lines containing at least one keyword."""
    matched_lines = []

    for line in lines:
        normalized_line = line.lower()

        if any(
            keyword.lower() in normalized_line
            for keyword in keywords
        ):
            matched_lines.append(line)

    return matched_lines


def extract_job_information(job_description: str) -> dict:
    """Extract basic structured information from a job description."""
    lines = split_non_empty_lines(job_description)

    job_title = lines[0] if lines else ""

    education_requirements = find_matching_lines(
        lines,
        EDUCATION_KEYWORDS,
    )

    experience_requirements = find_matching_lines(
        lines,
        EXPERIENCE_KEYWORDS,
    )

    return {
        "job_title": job_title,
        "skills": find_skills(job_description),
        "education_requirements": education_requirements,
        "experience_requirements": experience_requirements,
    }