SKILL_KEYWORDS = [
    "Python",
    "SQL",
    "Java",
    "JavaScript",
    "Git",
    "Excel",
    "Power BI",
    "Tableau",
    "Machine Learning",
    "Data Analysis",
    "Pandas",
    "NumPy",
    "Streamlit",
]


def find_skills(text: str) -> list[str]:
    """Return skills that appear in the provided text."""
    normalized_text = text.lower()

    found_skills = []

    for skill in SKILL_KEYWORDS:
        if skill.lower() in normalized_text:
            found_skills.append(skill)

    return found_skills


def calculate_skill_match_score(
    job_skills: list[str],
    matched_skills: list[str],
) -> int:
    """Calculate the percentage of required job skills found in the resume."""
    if not job_skills:
        return 0

    score = len(matched_skills) / len(job_skills) * 100

    return round(score)
