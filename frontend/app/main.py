import streamlit as st

st.set_page_config(
    page_title="FinOps AI Optimizer",
    page_icon="F",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if "app_lang" not in st.session_state:
    st.session_state["app_lang"] = "tr"
if "dark_mode" not in st.session_state:
    st.session_state["dark_mode"] = False

from app.components.header import render_header
from app.i18n import t

render_header()

pg = st.navigation(
    [
        st.Page("pages/0_Home.py", title=t("nav_home"), default=True),
        st.Page("pages/1_Dashboard.py", title=t("nav_dashboard")),
        st.Page("pages/2_Resource_Overview.py", title=t("nav_overview")),
        st.Page("pages/3_Resources.py", title=t("nav_resources")),
        st.Page("pages/4_AI_Analysis.py", title=t("nav_analysis")),
        st.Page("pages/5_Chatbot.py", title=t("nav_chat")),
        st.Page("pages/6_Cost_Forecast.py", title=t("nav_forecast")),
        st.Page("pages/7_Settings.py", title=t("nav_settings")),
    ]
)

pg.run()
