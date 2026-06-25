from skills import calculate_skill_match_score, find_skills


def analyze_application(
    resume_text: str,
    job_description: str,
) -> dict:
    """Analyze skill matches between a resume and a job description."""
    job_skills = find_skills(job_description)
    resume_skills = find_skills(resume_text)

    matched_skills = [
        skill for skill in job_skills if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills if skill not in resume_skills
    ]

    skill_match_score = calculate_skill_match_score(
        job_skills,
        matched_skills,
    )

    return {
        "job_skills": job_skills,
        "resume_skills": resume_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_score": skill_match_score,
    }