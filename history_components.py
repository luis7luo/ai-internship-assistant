import streamlit as st

from database import (
    delete_analysis_record,
    get_analysis_record,
    list_analysis_records,
)
from session_utils import clear_analysis_results


def format_history_label(record: dict) -> str:
    """Create a readable label for one history record."""
    created_at = record["created_at"].replace(
        "T",
        " ",
    )

    return (
        f'{record["job_title"]} | '
        f'{record["skill_match_score"]}% | '
        f"{created_at}"
    )


def load_history_record(record_id: int) -> bool:
    """Load one database record into Streamlit session state."""
    record = get_analysis_record(record_id)

    if record is None:
        return False

    st.session_state.analysis_result = (
        record["analysis_result"]
    )

    st.session_state.application_advice = (
        record["application_advice"]
    )

    st.session_state.cover_letter = (
        record["cover_letter"]
    )

    st.session_state.interview_preparation = (
        record["interview_preparation"]
    )

    st.session_state.current_record_id = (
        record["id"]
    )

    st.session_state.active_resume_text = (
        record["resume_text"]
    )

    st.session_state.active_job_description = (
        record["job_description"]
    )

    return True


def display_history_sidebar() -> None:
    """Display application history controls in the sidebar."""
    st.sidebar.header("Application History")

    records = list_analysis_records()

    if not records:
        st.sidebar.info(
            "No saved application analyses yet."
        )
        return

    records_by_id = {
        record["id"]: record
        for record in records
    }

    record_ids = list(records_by_id.keys())

    selected_record_id = st.sidebar.selectbox(
        label="Select a saved analysis",
        options=record_ids,
        format_func=lambda record_id: (
            format_history_label(
                records_by_id[record_id]
            )
        ),
    )

    load_column, delete_column = (
        st.sidebar.columns(2)
    )

    with load_column:
        load_button = st.button(
            "Load",
            key="load_history_record",
            use_container_width=True,
        )

    with delete_column:
        delete_button = st.button(
            "Delete",
            key="delete_history_record",
            use_container_width=True,
        )

    if load_button:
        loaded = load_history_record(
            selected_record_id
        )

        if loaded:
            st.rerun()
        else:
            st.sidebar.error(
                "The selected record could not be found."
            )

    if delete_button:
        delete_analysis_record(
            selected_record_id
        )

        if (
            st.session_state.current_record_id
            == selected_record_id
        ):
            clear_analysis_results()

        st.rerun()

    st.sidebar.caption(
        f"{len(records)} saved record(s)"
    )