import streamlit as st


st.set_page_config(
    page_title="AI Internship Application Assistant",
    page_icon="📄",
    layout="wide",
)

st.title("AI Internship Application Assistant")
st.write("Analyze your resume against an internship job description.")

st.subheader("1. Resume")
resume_text = st.text_area(
    label="Paste your resume text",
    placeholder="Paste your resume here...",
    height=250,
)

st.subheader("2. Job Description")
job_description = st.text_area(
    label="Paste the internship job description",
    placeholder="Paste the job description here...",
    height=250,
)

analyze_button = st.button("Analyze Application", type="primary")

if analyze_button:
    if not resume_text.strip():
        st.error("Please enter your resume text.")
    elif not job_description.strip():
        st.error("Please enter the job description.")
    else:
        st.success("Inputs received successfully.")
        st.write("Resume length:", len(resume_text), "characters")
        st.write("Job description length:", len(job_description), "characters")