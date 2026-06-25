import streamlit as st

from analysis import analyze_application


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
        result = analyze_application(
        resume_text,
        job_description,
    )

        st.success("Analysis completed.")

        st.subheader("Analysis Results")

        if not result["job_skills"]:
            st.warning(
                "No recognized skills were found in the job description. "
                "The current rule-based skill list may be limited."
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