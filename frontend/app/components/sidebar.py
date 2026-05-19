import streamlit as st


def get_filters() -> dict:
    return {
        "data_source": st.session_state.get("app_data_source", "all"),
        "days": st.session_state.get("app_days", 30),
    }
