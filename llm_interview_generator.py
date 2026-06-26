from pydantic import BaseModel, Field

from llm_client import get_model_name, get_openai_client


class InterviewPreparation(BaseModel):
    """Structured interview preparation based on a resume and job description."""

    technical_questions: list[str] = Field(
        description=(
            "Technical interview questions based on the job requirements "
            "and technical skills shown in the resume."
        )
    )

    behavioral_questions: list[str] = Field(
        description=(
            "Behavioral interview questions about communication, teamwork, "
            "problem-solving and handling challenges."
        )
    )

    project_questions: list[str] = Field(
        description=(
            "Questions asking the candidate to explain projects, methods, "
            "decisions and results explicitly mentioned in the resume."
        )
    )

    gap_questions: list[str] = Field(
        description=(
            "Honest questions about important job requirements that are "
            "missing or unclear in the resume. Do not assume the candidate "
            "lacks the skill."
        )
    )

    preparation_tips: list[str] = Field(
        description=(
            "Specific and actionable preparation tips for answering the "
            "generated interview questions."
        )
    )


def generate_interview_preparation(
    resume_text: str,
    job_description: str,
) -> dict:
    """Generate tailored interview questions and preparation tips."""
    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    client = get_openai_client()
    model_name = get_model_name()

    system_prompt = (
        "You are an internship interview preparation assistant. "
        "Generate interview questions by comparing the candidate's resume "
        "with the job description. "
        "Only use information supported by the provided text. "
        "Do not invent projects, skills, achievements or employment history. "
        "Ask technical questions about relevant tools and methods. "
        "Ask project questions only about projects actually mentioned "
        "in the resume. "
        "For missing or unclear requirements, ask how the candidate would "
        "address or learn them without assuming the candidate is incapable. "
        "Keep the questions suitable for an internship candidate. "
        "Make preparation tips specific and practical."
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
        text_format=InterviewPreparation,
    )

    parsed_result = response.output_parsed

    if parsed_result is None:
        raise ValueError(
            "The model did not return structured interview preparation."
        )

    return parsed_result.model_dump()