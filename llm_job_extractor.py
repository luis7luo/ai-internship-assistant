from pydantic import BaseModel, Field

from llm_client import get_model_name, get_openai_client


class JobInformation(BaseModel):
    """Structured information extracted from a job description."""

    job_title: str = Field(
        description="The job title stated in the job description."
    )

    technical_skills: list[str] = Field(
        description=(
            "Normalized names of technical tools, programming languages, "
            "platforms, methods and technologies explicitly mentioned in the "
            "job description. Return concise skill names such as 'Python', "
            "'SQL', 'Excel' and 'Power BI'. Do not include phrases such as "
            "'experience with' or 'familiarity with'."
        )
    )

    soft_skills: list[str] = Field(
        description=(
            "Communication, teamwork and other non-technical skills."
        )
    )

    responsibilities: list[str] = Field(
        description="Main duties and responsibilities of the role."
    )

    education_requirements: list[str] = Field(
        description="Degree, major and education requirements."
    )

    experience_requirements: list[str] = Field(
        description=(
            "Requirements about prior employment, internships, industry "
            "experience or years of professional experience. Do not include "
            "experience using a technical skill or tool."
        )
    )

    keywords: list[str] = Field(
        description="Important keywords useful for resume tailoring."
    )


def extract_job_information_with_llm(
    job_description: str,
) -> dict:
    """Extract structured job information using an LLM."""
    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    client = get_openai_client()
    model_name = get_model_name()

    system_prompt = (
        "You extract structured information from internship job "
        "descriptions. Only include information supported by the "
        "provided text. Do not invent requirements. "
        "Technical experience such as 'experience with Python' or "
        "'familiarity with Power BI' belongs in technical_skills, "
        "not experience_requirements. The experience_requirements "
        "field is only for prior jobs, internships, industry experience "
        "or required years of professional experience. "
        "Avoid duplicating the same requirement across multiple fields. "
        "Normalize technical_skills into concise skill names. For example, "
        "return 'Python' instead of 'experience with Python', and return "
        "'Power BI' instead of 'familiarity with Power BI'."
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
                "content": job_description,
            },
        ],
        text_format=JobInformation,
    )

    parsed_result = response.output_parsed

    if parsed_result is None:
        raise ValueError(
            "The model did not return structured job information."
        )

    return parsed_result.model_dump()