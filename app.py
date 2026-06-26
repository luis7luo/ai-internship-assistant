import streamlit as st

from analysis import analyze_application
from database import (
    create_analysis_record,
    initialize_database,
)
from file_utils import extract_resume_text
from history_components import display_history_sidebar
from llm_resume_advisor import generate_application_advice
from session_utils import (
    clear_analysis_results,
    initialize_session_state,
)
from ui_components import display_results


st.set_page_config(
    page_title="AI Internship Application Assistant",
    page_icon="📄",
    layout="wide",
)

initialize_session_state()
initialize_database()
display_history_sidebar()

st.title("AI Internship Application Assistant")
st.write(
    "Analyze your resume against an internship job description."
)


st.subheader("1. Resume")

resume_input_method = st.radio(
    label="Choose how to provide your resume",
    options=[
        "Paste text",
        "Upload resume file",
    ],
    horizontal=True,
)

resume_text = ""

if resume_input_method == "Paste text":
    resume_text = st.text_area(
        label="Paste your resume text",
        placeholder="Paste your resume here...",
        height=250,
    )

else:
    uploaded_resume = st.file_uploader(
        label="Upload your resume",
        type=["txt", "docx", "pdf"],
    )

    if uploaded_resume is not None:
        try:
            resume_text = extract_resume_text(
                uploaded_resume
            )

            st.success(
                "Resume file loaded successfully."
            )

            with st.expander(
                "Preview extracted resume text"
            ):
                st.text(resume_text)

        except ValueError as error:
            st.error(str(error))


st.subheader("2. Job Description")

job_description = st.text_area(
    label="Paste the internship job description",
    placeholder="Paste the job description here...",
    height=250,
)


extraction_method_label = st.radio(
    label="Choose job extraction method",
    options=[
        "Rule-based extraction",
        "LLM extraction",
    ],
    horizontal=True,
)

extraction_method = (
    "llm"
    if extraction_method_label == "LLM extraction"
    else "rule"
)


analyze_button = st.button(
    "Analyze Application",
    type="primary",
)


if analyze_button:
    if not resume_text.strip():
        st.error(
            "Please enter your resume text."
        )

    elif not job_description.strip():
        st.error(
            "Please enter the job description."
        )

    else:
        clear_analysis_results()

        try:
            with st.spinner(
                "Analyzing application..."
            ):
                result = analyze_application(
                    resume_text,
                    job_description,
                    extraction_method=extraction_method,
                )

            st.session_state.analysis_result = (
                result
            )

            st.session_state.active_resume_text = (
                resume_text
            )

            st.session_state.active_job_description = (
                job_description
            )

            if extraction_method == "llm":
                with st.spinner(
                    "Generating personalized advice..."
                ):
                    application_advice = (
                        generate_application_advice(
                            resume_text,
                            job_description,
                        )
                    )

                st.session_state.application_advice = (
                    application_advice
                )

            record_id = create_analysis_record(
                resume_text=resume_text,
                job_description=job_description,
                analysis_result=result,
                application_advice=(
                    st.session_state.application_advice
                ),
            )

            st.session_state.current_record_id = (
                record_id
            )

        except Exception as error:
            st.error(
                f"Application analysis failed: {error}"
            )


result = st.session_state.analysis_result

if result is not None:
    active_resume_text = (
        st.session_state.active_resume_text
        or resume_text
    )

    active_job_description = (
        st.session_state.active_job_description
        or job_description
    )

    display_results(
        result=result,
        resume_text=active_resume_text,
        job_description=active_job_description,
    )