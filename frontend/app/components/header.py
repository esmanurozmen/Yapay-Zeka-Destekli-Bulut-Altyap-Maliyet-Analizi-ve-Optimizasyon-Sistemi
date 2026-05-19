import streamlit as st

DARK_CSS = """
<style>
    /* Main background - same tone as sidebar */
    .stApp, [data-testid="stAppViewContainer"],
    [data-testid="stAppViewBlockContainer"],
    .main, .main .block-container {
        background-color: #1A2332 !important;
        color: #E2E8F0 !important;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1E3050 0%, #1A2332 100%) !important;
        border-right: 1px solid #2D4A6F !important;
    }
    [data-testid="stSidebar"] * { color: #CBD5E1 !important; }
    [data-testid="stSidebar"] > div:first-child {
        background: linear-gradient(180deg, #1E3050 0%, #1A2332 100%) !important;
    }
    header[data-testid="stHeader"] { background-color: #1A2332 !important; }

    /* Text colors */
    .stMarkdown p, .stMarkdown li, .stMarkdown h1, .stMarkdown h2,
    .stMarkdown h3, .stMarkdown h4, .stMarkdown h5, .stMarkdown h6,
    .stMarkdown span, .stMarkdown strong, .stMarkdown em { color: #E2E8F0 !important; }
    [data-testid="stMetricValue"] { color: #E2E8F0 !important; }
    [data-testid="stMetricLabel"] p { color: #94A3B8 !important; }

    /* Expander */
    div[data-testid="stExpander"] {
        background-color: #1E293B !important;
        border: 1px solid #334155 !important;
        border-radius: 10px !important;
    }
    div[data-testid="stExpander"] summary span p { color: #E2E8F0 !important; }
    .stSelectbox label, .stRadio label, .stSlider label { color: #CBD5E1 !important; }
    .stAlert > div { color: #E2E8F0 !important; }

    /* Chat messages */
    div[data-testid="stChatMessage"] {
        background-color: #1E2D3D !important;
        border: 1px solid #2D4A6F !important;
        border-radius: 10px !important;
    }
    div[data-testid="stChatMessage"] p { color: #E2E8F0 !important; }

    /* Chat input - no white bar */
    .stChatInputContainer,
    [data-testid="stChatInput"],
    .stChatInputContainer > div {
        background-color: #1A2332 !important;
        border-color: transparent !important;
    }
    .stChatInputContainer textarea {
        background-color: #1E2D3D !important;
        color: #E2E8F0 !important;
        border: 1px solid #2D4A6F !important;
        border-radius: 20px !important;
    }
    .stChatInputContainer textarea:focus {
        border-color: #60A5FA !important;
    }
    .stChatInputContainer {
        border-radius: 20px !important;
    }
    .stChatInputContainer > div {
        border-radius: 20px !important;
    }
    /* Remove any white bottom bar from chat */
    [data-testid="stBottom"],
    [data-testid="stBottom"] > div,
    .stChatFloatingInputContainer,
    [data-testid="stChatInput"] > div {
        background-color: #1A2332 !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { border-bottom-color: #334155 !important; }
    .stTabs [data-baseweb="tab-list"] button { color: #94A3B8 !important; }
    .stTabs [data-baseweb="tab-list"] button[aria-selected="true"] {
        color: #60A5FA !important;
        border-bottom-color: #60A5FA !important;
    }
    hr { border-color: #334155 !important; }
    .stDataFrame { background-color: #1E293B !important; border-radius: 10px !important; }

    /* Sidebar nav dark */
    [data-testid="stSidebarNav"] li a {
        padding: 10px 14px !important;
        border-radius: 8px !important;
        transition: all 0.2s ease !important;
        margin: 2px 6px !important;
        color: #CBD5E1 !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        letter-spacing: 0.01em !important;
    }
    [data-testid="stSidebarNav"] li a:hover {
        background: linear-gradient(90deg, rgba(96,165,250,0.18), rgba(96,165,250,0.04)) !important;
        box-shadow: 0 2px 8px rgba(96,165,250,0.1) !important;
        transform: translateX(2px);
    }
    [data-testid="stSidebarNav"] li a[aria-current="page"] {
        background: linear-gradient(90deg, rgba(96,165,250,0.25), rgba(96,165,250,0.08)) !important;
        border-left: 3px solid #60A5FA !important;
        font-weight: 600 !important;
        color: #93C5FD !important;
    }

    /* Buttons */
    .stButton > button[kind="primary"],
    .stButton > button[data-testid="stBaseButton-primary"] {
        background: linear-gradient(135deg, #2563EB, #3B82F6) !important;
        border: none !important;
        color: #FFFFFF !important;
    }
    .stButton > button {
        background-color: #1E2D3D !important;
        border: 1px solid #2D4A6F !important;
        color: #E2E8F0 !important;
        border-radius: 8px !important;
    }
    .stButton > button:hover {
        background-color: #2D4A6F !important;
        border-color: #60A5FA !important;
        color: #FFFFFF !important;
    }
    .stButton > button p, .stButton > button span {
        color: inherit !important;
    }
    /* Download button */
    .stDownloadButton > button {
        background-color: #1E2D3D !important;
        border: 1px solid #2D4A6F !important;
        color: #E2E8F0 !important;
        border-radius: 8px !important;
    }
    .stDownloadButton > button:hover {
        background-color: #2D4A6F !important;
        border-color: #60A5FA !important;
    }
    /* File uploader */
    [data-testid="stFileUploader"] {
        background-color: #1E2D3D !important;
        border-radius: 10px !important;
    }
    [data-testid="stFileUploader"] label { color: #CBD5E1 !important; }
    [data-testid="stFileUploader"] button {
        background-color: #2D4A6F !important;
        color: #E2E8F0 !important;
        border-color: #3D5A8F !important;
    }
    /* Radio buttons */
    .stRadio > div { color: #CBD5E1 !important; }
    .stRadio [data-testid="stMarkdownContainer"] p { color: #CBD5E1 !important; }
    /* Slider */
    .stSlider [data-testid="stTickBarMin"], .stSlider [data-testid="stTickBarMax"] { color: #94A3B8 !important; }

    /* Metric cards */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #1E2D3D, #1A2332) !important;
        border: 1px solid #2D4A6F !important;
        border-radius: 10px !important;
        padding: 12px 16px !important;
    }

    /* Selectbox & inputs */
    .stSelectbox > div > div, .stTextInput > div > div > input {
        background-color: #1E2D3D !important;
        border-color: #2D4A6F !important;
        color: #E2E8F0 !important;
    }

    /* Caption text */
    .stCaption, [data-testid="stCaptionContainer"] p { color: #94A3B8 !important; }
</style>
"""

LIGHT_CSS = """
<style>
    /* Sidebar - distinctly darker */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #D6E4F7 0%, #E2ECF8 100%) !important;
        border-right: 1px solid #B8CDE8 !important;
    }
    [data-testid="stSidebar"] > div:first-child {
        background: linear-gradient(180deg, #D6E4F7 0%, #E2ECF8 100%) !important;
    }

    /* Sidebar nav light */
    [data-testid="stSidebarNav"] li a {
        padding: 10px 14px !important;
        border-radius: 8px !important;
        transition: all 0.2s ease !important;
        margin: 2px 6px !important;
        color: #1E293B !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        letter-spacing: 0.01em !important;
    }
    [data-testid="stSidebarNav"] li a:hover {
        background: rgba(37,99,235,0.18) !important;
        box-shadow: 0 2px 10px rgba(37, 99, 235, 0.12) !important;
        transform: translateX(2px);
        color: #1E40AF !important;
    }
    [data-testid="stSidebarNav"] li a[aria-current="page"] {
        background: rgba(37,99,235,0.22) !important;
        border-left: 3px solid #2563EB !important;
        font-weight: 600 !important;
        color: #1E40AF !important;
        box-shadow: 0 2px 8px rgba(37, 99, 235, 0.1) !important;
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #F8FAFC, #EFF6FF) !important;
        border: 1px solid #DBEAFE !important;
        border-radius: 10px !important;
        padding: 12px 16px !important;
    }
    [data-testid="stMetricValue"] { color: #1E293B !important; }
    [data-testid="stMetricLabel"] p { color: #64748B !important; }

    /* Buttons */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #2563EB, #3B82F6) !important;
        border: none !important;
        color: white !important;
    }
    .stButton > button {
        border-radius: 8px !important;
    }

    /* Expander */
    div[data-testid="stExpander"] {
        border: 1px solid #E2E8F0 !important;
        border-radius: 10px !important;
    }

    /* Chat input rounded */
    .stChatInputContainer textarea {
        border-radius: 20px !important;
    }
    .stChatInputContainer, .stChatInputContainer > div {
        border-radius: 20px !important;
    }
</style>
"""


def render_header():
    if "app_lang" not in st.session_state:
        st.session_state["app_lang"] = "tr"
    if "dark_mode" not in st.session_state:
        st.session_state["dark_mode"] = False

    is_dark = st.session_state["dark_mode"]

    if is_dark:
        st.markdown(DARK_CSS, unsafe_allow_html=True)
    else:
        st.markdown(LIGHT_CSS, unsafe_allow_html=True)

    lang = st.session_state["app_lang"]
    theme_label = "Light" if is_dark else "Dark"

    spacer, lang_col, theme_col = st.columns([8, 1, 1])

    with lang_col:
        lang_options = ["TR", "EN"]
        current_idx = 0 if lang == "tr" else 1
        selected = st.selectbox(
            "lang", lang_options, index=current_idx,
            key="header_lang_select", label_visibility="collapsed",
        )
        new_lang = "tr" if selected == "TR" else "en"
        if new_lang != st.session_state["app_lang"]:
            st.session_state["app_lang"] = new_lang
            st.rerun()

    with theme_col:
        if st.button(theme_label, key="theme_toggle", use_container_width=True):
            st.session_state["dark_mode"] = not is_dark
            st.rerun()
