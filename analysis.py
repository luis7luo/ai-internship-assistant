from job_extractor import extract_job_information
from skills import calculate_skill_match_score, find_skills
from llm_job_extractor import extract_job_information_with_llm

def analyze_application(
    resume_text: str,
    job_description: str,
    extraction_method: str = "rule",
) -> dict:
    """Analyze a resume against a job description."""
    if extraction_method == "llm":
        job_information = extract_job_information_with_llm(
            job_description
        )
        job_skills = job_information["technical_skills"]

    elif extraction_method == "rule":
        job_information = extract_job_information(
            job_description
        )
        job_skills = job_information["skills"]

    else:
        raise ValueError(
            "Unsupported extraction method. Use 'rule' or 'llm'."
        )

    resume_skills = find_skills(resume_text)

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    skill_match_score = calculate_skill_match_score(
        job_skills,
        matched_skills,
    )

    return {
        "extraction_method": extraction_method,
        "job_information": job_information,
        "job_skills": job_skills,
        "resume_skills": resume_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_score": skill_match_score,
    }