import streamlit as st


from database import update_analysis_record
from llm_cover_letter import generate_cover_letter
from llm_interview_generator import generate_interview_preparation
from pdf_utils import build_application_pdf
from report_utils import build_application_report


def display_analysis_summary(result: dict) -> None:
    """Display the basic application analysis results."""
    st.success("Analysis completed.")
    st.subheader("Analysis Results")

    st.caption(
        f'Extraction method: {result["extraction_method"]}'
    )

    job_information = result["job_information"]

    st.write(
        "Detected job title:",
        job_information["job_title"] or "Not detected",
    )

    if not result["job_skills"]:
        st.warning(
            "No recognized skills were found in the job description. "
            "The current extraction method may not have detected any skills."
        )
    else:
        st.metric(
            label="Skill Match Score",
            value=f'{result["skill_match_score"]}%',
        )

        st.write("Skills required by the job:")
        st.write(result["job_skills"])

        st.write("Skills found in the resume:")
        st.write(result["resume_skills"])

        st.write("Matched skills:")
        st.write(result["matched_skills"])

        st.write("Missing skills:")
        st.write(result["missing_skills"])

    st.write("Education requirements:")
    st.write(
        job_information["education_requirements"]
    )

    st.write("Experience requirements:")
    st.write(
        job_information["experience_requirements"]
    )


def display_application_advice() -> None:
    """Display saved AI application advice."""
    application_advice = (
        st.session_state.application_advice
    )

    if application_advice is None:
        return

    st.subheader("AI Application Advice")

    st.write("Strengths:")
    st.write(application_advice["strengths"])

    st.write("Gaps:")
    st.write(application_advice["gaps"])

    st.write("Resume suggestions:")
    st.write(
        application_advice["resume_suggestions"]
    )

    st.write("Interview focus:")
    st.write(
        application_advice["interview_focus"]
    )


def display_cover_letter(
    resume_text: str,
    job_description: str,
) -> None:
    """Generate and display a tailored cover letter."""
    st.subheader("Tailored Cover Letter")

    if st.button(
        "Generate Cover Letter",
        key="generate_cover_letter_button",
    ):
        try:
            with st.spinner(
                "Generating cover letter..."
            ):
                cover_letter = generate_cover_letter(
                    resume_text,
                    job_description,
                )

            st.session_state.cover_letter = (
                cover_letter
            )

            record_id = (
                st.session_state.current_record_id
            )

            if record_id is not None:
                update_analysis_record(
                    record_id=record_id,
                    application_advice=(
                        st.session_state.application_advice
                    ),
                    cover_letter=cover_letter,
                    interview_preparation=(
                        st.session_state.interview_preparation
                    ),
                )

        except Exception as error:
            st.error(
                f"Cover letter generation failed: {error}"
            )

    cover_letter = st.session_state.cover_letter

    if cover_letter is None:
        return

    st.write("Subject:")
    st.write(cover_letter["subject"])

    st.write(cover_letter["greeting"])
    st.write(
        cover_letter["opening_paragraph"]
    )

    for paragraph in cover_letter[
        "body_paragraphs"
    ]:
        st.write(paragraph)

    st.write(
        cover_letter["closing_paragraph"]
    )
    st.text(cover_letter["sign_off"])


def display_interview_preparation(
    resume_text: str,
    job_description: str,
) -> None:
    """Generate and display interview preparation."""
    st.subheader("Interview Preparation")

    if st.button(
        "Generate Interview Questions",
        key="generate_interview_button",
    ):
        try:
            with st.spinner(
                "Generating interview questions..."
            ):
                interview_preparation = (
                    generate_interview_preparation(
                        resume_text,
                        job_description,
                    )
                )

            st.session_state.interview_preparation = (
                interview_preparation
            )

            record_id = (
                st.session_state.current_record_id
            )

            if record_id is not None:
                update_analysis_record(
                    record_id=record_id,
                    application_advice=(
                        st.session_state.application_advice
                    ),
                    cover_letter=(
                        st.session_state.cover_letter
                    ),
                    interview_preparation=(
                        interview_preparation
                    ),
                )

        except Exception as error:
            st.error(
                f"Interview question generation failed: {error}"
            )

    interview_preparation = (
        st.session_state.interview_preparation
    )

    if interview_preparation is None:
        return

    st.write("Technical questions:")
    st.write(
        interview_preparation[
            "technical_questions"
        ]
    )

    st.write("Behavioral questions:")
    st.write(
        interview_preparation[
            "behavioral_questions"
        ]
    )

    st.write("Project questions:")
    st.write(
        interview_preparation[
            "project_questions"
        ]
    )

    st.write("Gap questions:")
    st.write(
        interview_preparation[
            "gap_questions"
        ]
    )

    st.write("Preparation tips:")
    st.write(
        interview_preparation[
            "preparation_tips"
        ]
    )


def display_llm_results(
    result: dict,
    resume_text: str,
    job_description: str,
) -> None:
    """Display results and actions available in LLM mode."""
    job_information = result["job_information"]

    st.write("Soft skills:")
    st.write(job_information["soft_skills"])

    st.write("Responsibilities:")
    st.write(job_information["responsibilities"])

    st.write("Keywords:")
    st.write(job_information["keywords"])

    display_application_advice()

    display_cover_letter(
        resume_text,
        job_description,
    )

    display_interview_preparation(
        resume_text,
        job_description,
    )


def display_export_buttons(result: dict) -> None:
    """Display TXT and PDF report download buttons."""
    st.divider()
    st.subheader("Export Report")

    application_advice = (
        st.session_state.application_advice
    )
    cover_letter = st.session_state.cover_letter
    interview_preparation = (
        st.session_state.interview_preparation
    )

    report_text = build_application_report(
        analysis_result=result,
        application_advice=application_advice,
        cover_letter=cover_letter,
        interview_preparation=interview_preparation,
    )

    pdf_bytes = build_application_pdf(
        analysis_result=result,
        application_advice=application_advice,
        cover_letter=cover_letter,
        interview_preparation=interview_preparation,
    )

    txt_column, pdf_column = st.columns(2)

    with txt_column:
        st.download_button(
            label="Download Full Report as TXT",
            data=report_text,
            file_name=(
                "application_analysis_report.txt"
            ),
            mime="text/plain",
            use_container_width=True,
        )

    with pdf_column:
        st.download_button(
            label="Download Full Report as PDF",
            data=pdf_bytes,
            file_name=(
                "application_analysis_report.pdf"
            ),
            mime="application/pdf",
            use_container_width=True,
        )


def display_results(
    result: dict,
    resume_text: str,
    job_description: str,
) -> None:
    """Display all available application results."""
    display_analysis_summary(result)

    if result["extraction_method"] == "llm":
        display_llm_results(
            result,
            resume_text,
            job_description,
        )

    display_export_buttons(result)