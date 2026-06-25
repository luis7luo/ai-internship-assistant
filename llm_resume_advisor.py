from pydantic import BaseModel, Field

from llm_client import get_model_name, get_openai_client


class ApplicationAdvice(BaseModel):
    """Structured advice for a job application."""

    strengths: list[str] = Field(
        description=(
            "Resume evidence that matches the job requirements. "
            "Each item must be supported by the resume."
        )
    )

    gaps: list[str] = Field(
        description=(
            "Important job requirements that are missing or unclear "
            "in the resume. Do not claim that the candidate lacks a "
            "skill; only state that the resume does not clearly show it."
        )
    )

    resume_suggestions: list[str] = Field(
        description=(
            "Specific and honest suggestions for improving the resume "
            "for this job. Do not invent experience, skills or achievements."
        )
    )

    interview_focus: list[str] = Field(
        description=(
            "Topics the candidate should prepare to explain in an interview, "
            "based on the resume and job description."
        )
    )


def generate_application_advice(
    resume_text: str,
    job_description: str,
) -> dict:
    """Generate structured, evidence-based application advice."""
    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    client = get_openai_client()
    model_name = get_model_name()

    system_prompt = (
        "You are an internship application advisor. "
        "Compare the candidate's resume with the job description. "
        "Only use information supported by the provided resume and job "
        "description. Never invent skills, projects, responsibilities, "
        "metrics or achievements. "
        "If a requirement is not visible in the resume, say that the resume "
        "does not clearly demonstrate it. Do not assume the candidate cannot "
        "do it. "
        "Make every suggestion specific and actionable."
    )

    user_prompt = (
        "RESUME:\n"
        f"{resume_text}\n\n"
        "JOB DESCRIPTION:\n"
        f"{job_description}"
    )

    response = client.responses.parse(
        model=model_name,
        input=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
        text_format=ApplicationAdvice,
    )

    parsed_result = response.output_parsed

    if parsed_result is None:
        raise ValueError(
            "The model did not return structured application advice."
        )

    return parsed_result.model_dump()