import streamlit as st


SESSION_KEYS = [
    "analysis_result",
    "application_advice",
    "cover_letter",
    "interview_preparation",
    "current_record_id",
    "active_resume_text",
    "active_job_description",
]


def initialize_session_state() -> None:
    """Initialize application session state values."""
    for key in SESSION_KEYS:
        if key not in st.session_state:
            st.session_state[key] = None


def clear_analysis_results() -> None:
    """Clear results generated from the previous analysis."""
    for key in SESSION_KEYS:
        st.session_state[key] = None