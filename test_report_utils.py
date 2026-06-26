from report_utils import build_application_report, format_list_section


def test_format_list_section() -> None:
    result = format_list_section(
        "Skills",
        ["Python", "SQL"],
    )

    assert "Skills" in result
    assert "1. Python" in result
    assert "2. SQL" in result


def test_format_empty_list_section() -> None:
    result = format_list_section(
        "Experience Requirements",
        [],
    )

    assert "None" in result


def test_build_rule_based_report() -> None:
    analysis_result = {
        "extraction_method": "rule",
        "job_information": {
            "job_title": "Data Analyst Intern",
            "skills": ["Python", "SQL"],
            "education_requirements": ["Bachelor's degree"],
            "experience_requirements": [],
        },
        "job_skills": ["Python", "SQL"],
        "resume_skills": ["Python"],
        "matched_skills": ["Python"],
        "missing_skills": ["SQL"],
        "skill_match_score": 50,
    }

    report = build_application_report(analysis_result)

    assert "Data Analyst Intern" in report
    assert "Skill match score: 50%" in report
    assert "1. Python" in report
    assert "1. SQL" in report
    assert "AI APPLICATION ADVICE" not in report


def test_build_complete_llm_report() -> None:
    analysis_result = {
        "extraction_method": "llm",
        "job_information": {
            "job_title": "Data Analyst Intern",
            "technical_skills": ["Python", "SQL"],
            "soft_skills": ["Communication"],
            "responsibilities": ["Analyze datasets"],
            "education_requirements": ["Bachelor's degree"],
            "experience_requirements": [],
            "keywords": ["analytics"],
        },
        "job_skills": ["Python", "SQL"],
        "resume_skills": ["Python"],
        "matched_skills": ["Python"],
        "missing_skills": ["SQL"],
        "skill_match_score": 50,
    }

    application_advice = {
        "strengths": ["Python experience"],
        "gaps": ["SQL is not clearly demonstrated"],
        "resume_suggestions": ["Add SQL evidence if accurate"],
        "interview_focus": ["Explain the data project"],
    }

    cover_letter = {
        "subject": "Application for Data Analyst Intern",
        "greeting": "Dear Hiring Manager,",
        "opening_paragraph": "I am applying for the role.",
        "body_paragraphs": [
            "My project experience is relevant.",
            "My technical background matches the role.",
        ],
        "closing_paragraph": "Thank you for your consideration.",
        "sign_off": "Sincerely,\nYutong Luo",
    }

    interview_preparation = {
        "technical_questions": ["How would you clean missing data?"],
        "behavioral_questions": ["Describe a challenge."],
        "project_questions": ["Explain your project."],
        "gap_questions": ["What SQL experience do you have?"],
        "preparation_tips": ["Prepare a two-minute project summary."],
    }

    report = build_application_report(
        analysis_result=analysis_result,
        application_advice=application_advice,
        cover_letter=cover_letter,
        interview_preparation=interview_preparation,
    )

    assert "AI APPLICATION ADVICE" in report
    assert "TAILORED COVER LETTER" in report
    assert "INTERVIEW PREPARATION" in report
    assert "Dear Hiring Manager," in report
    assert "How would you clean missing data?" in report


test_format_list_section()
test_format_empty_list_section()
test_build_rule_based_report()
test_build_complete_llm_report()

print("All report utility tests passed.")