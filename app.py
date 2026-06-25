import streamlit as st

from analysis import analyze_application
from file_utils import extract_resume_text
from llm_resume_advisor import generate_application_advice

st.set_page_config(
    page_title="AI Internship Application Assistant",
    page_icon="📄",
    layout="wide",
)

st.title("AI Internship Application Assistant")
st.write("Analyze your resume against an internship job description.")

st.subheader("1. Resume")

resume_input_method = st.radio(
    label="Choose how to provide your resume",
    options=["Paste text", "Upload resume file"],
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
            resume_text = extract_resume_text(uploaded_resume)
            st.success("Resume file loaded successfully.")

            with st.expander("Preview extracted resume text"):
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

analyze_button = st.button("Analyze Application", type="primary")

if analyze_button:
    if not resume_text.strip():
        st.error("Please enter your resume text.")

    elif not job_description.strip():
        st.error("Please enter the job description.")

    else:
        with st.spinner("Analyzing application..."):
            result = analyze_application(
                resume_text,
                job_description,
                extraction_method=extraction_method,
            )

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
    st.write(job_information["education_requirements"])

    st.write("Experience requirements:")
    st.write(job_information["experience_requirements"])

    if result["extraction_method"] == "llm":
        st.write("Soft skills:")
        st.write(job_information["soft_skills"])

        st.write("Responsibilities:")
        st.write(job_information["responsibilities"])

        st.write("Keywords:")
        st.write(job_information["keywords"])

        st.subheader("AI Application Advice")

        with st.spinner("Generating personalized advice..."):
            application_advice = generate_application_advice(
                resume_text,
                job_description,
            )

        st.write("Strengths:")
        st.write(application_advice["strengths"])

        st.write("Gaps:")
        st.write(application_advice["gaps"])

        st.write("Resume suggestions:")
        st.write(application_advice["resume_suggestions"])

        st.write("Interview focus:")
        st.write(application_advice["interview_focus"])