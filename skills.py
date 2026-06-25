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