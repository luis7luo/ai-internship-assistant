import streamlit as st

from skills import calculate_skill_match_score, find_skills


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
        job_skills = find_skills(job_description)
        resume_skills = find_skills(resume_text)

        matched_skills = [
            skill for skill in job_skills if skill in resume_skills
        ]

        missing_skills = [
            skill for skill in job_skills if skill not in resume_skills
        ]

        skill_match_score = calculate_skill_match_score(
            job_skills,
            matched_skills,
        )

        st.success("Analysis completed.")

        st.subheader("Analysis Results")

        if not job_skills:
            st.warning(
                "No recognized skills were found in the job description. "
                "The current rule-based skill list may be limited."
            )
        else:
            st.metric(
                label="Skill Match Score",
                value=f"{skill_match_score}%",
            )

            st.write("Skills required by the job:")
            st.write(job_skills)

            st.write("Matched skills:")
            st.write(matched_skills)

            st.write("Missing skills:")
            st.write(missing_skills)