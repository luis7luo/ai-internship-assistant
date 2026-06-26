from pydantic import BaseModel, Field

from llm_client import get_model_name, get_openai_client


class CoverLetter(BaseModel):
    """Structured cover letter generated from a resume and job description."""

    subject: str = Field(
        description=(
            "A concise application subject line containing the job title."
        )
    )

    greeting: str = Field(
        description=(
            "A professional greeting. Use 'Dear Hiring Manager,' "
            "when no recipient name is provided."
        )
    )

    opening_paragraph: str = Field(
        description=(
            "A concise opening stating the role being applied for "
            "and the candidate's relevant background."
        )
    )

    body_paragraphs: list[str] = Field(
        description=(
            "Two concise paragraphs connecting evidence from the resume "
            "to important job requirements."
        )
    )

    closing_paragraph: str = Field(
        description=(
            "A professional closing that expresses interest in discussing "
            "the application without making unsupported claims."
        )
    )

    sign_off: str = Field(
        description=(
            "A professional sign-off using the candidate name found "
            "in the resume."
        )
    )


def generate_cover_letter(
    resume_text: str,
    job_description: str,
) -> dict:
    """Generate an honest, tailored and structured cover letter."""
    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    client = get_openai_client()
    model_name = get_model_name()

    system_prompt = (
        "You are a professional internship cover letter writer. "
        "Create a concise and tailored cover letter using only information "
        "supported by the provided resume and job description. "
        "Never invent skills, employment, projects, achievements, metrics, "
        "company knowledge or personal motivations. "
        "Do not claim the candidate has a missing skill. "
        "Focus on the strongest relevant evidence from the resume. "
        "Use a professional but natural tone. "
        "Avoid clichés, exaggerated praise and repeated information. "
        "Keep the complete letter approximately 250 to 350 words."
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
        text_format=CoverLetter,
    )

    parsed_result = response.output_parsed

    if parsed_result is None:
        raise ValueError(
            "The model did not return a structured cover letter."
        )

    return parsed_result.model_dump()