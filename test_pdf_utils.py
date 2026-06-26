from io import BytesIO

from pypdf import PdfReader

from pdf_utils import build_application_pdf


def create_analysis_result() -> dict:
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
                "Analyze business datasets",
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


def test_build_basic_pdf() -> None:
    pdf_bytes = build_application_pdf(
        analysis_result=create_analysis_result(),
    )

    assert isinstance(pdf_bytes, bytes)
    assert pdf_bytes.startswith(b"%PDF")
    assert len(pdf_bytes) > 1000

    reader = PdfReader(BytesIO(pdf_bytes))

    assert len(reader.pages) >= 1

    extracted_text = "\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    assert "AI Internship Application Report" in extracted_text
    assert "Data Analyst Intern" in extracted_text
    assert "Skill match score" in extracted_text


def test_build_complete_pdf() -> None:
    application_advice = {
        "strengths": [
            "Python experience is demonstrated.",
        ],
        "gaps": [
            "SQL is not clearly demonstrated.",
        ],
        "resume_suggestions": [
            "Add SQL evidence if accurate.",
        ],
        "interview_focus": [
            "Explain the data analysis project.",
        ],
    }

    cover_letter = {
        "subject": "Application for Data Analyst Intern",
        "greeting": "Dear Hiring Manager,",
        "opening_paragraph": "I am applying for the role.",
        "body_paragraphs": [
            "My project experience is relevant.",
            "My background matches the role.",
        ],
        "closing_paragraph": (
            "Thank you for your consideration."
        ),
        "sign_off": "Sincerely,\nYutong Luo",
    }

    interview_preparation = {
        "technical_questions": [
            "How would you clean missing data?",
        ],
        "behavioral_questions": [
            "Describe a challenge.",
        ],
        "project_questions": [
            "Explain your project.",
        ],
        "gap_questions": [
            "What SQL experience do you have?",
        ],
        "preparation_tips": [
            "Prepare a two-minute project summary.",
        ],
    }

    pdf_bytes = build_application_pdf(
        analysis_result=create_analysis_result(),
        application_advice=application_advice,
        cover_letter=cover_letter,
        interview_preparation=interview_preparation,
    )

    reader = PdfReader(BytesIO(pdf_bytes))

    assert len(reader.pages) >= 3

    extracted_text = "\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    assert "AI Application Advice" in extracted_text
    assert "Tailored Cover Letter" in extracted_text
    assert "Interview Preparation" in extracted_text
    assert "Dear Hiring Manager" in extracted_text
    assert "How would you clean missing data?" in extracted_text


test_build_basic_pdf()
test_build_complete_pdf()

print("All PDF utility tests passed.")