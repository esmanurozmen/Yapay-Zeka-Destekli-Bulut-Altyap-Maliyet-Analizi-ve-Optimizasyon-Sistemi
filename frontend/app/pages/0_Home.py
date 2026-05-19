import streamlit as st

from app.api_client import FinOpsAPIClient
from app.config import BACKEND_URL
from app.i18n import t

client = FinOpsAPIClient(BACKEND_URL)

st.markdown(f"# {t('app_title')}")
st.markdown(f"**{t('app_subtitle')}**")
st.markdown("---")

# -- Quick Stats
st.markdown(f"### {t('landing_quick_stats')}")
s1, s2, s3, s4 = st.columns(4)

res_resp = client.get_resources(data_source="all")
res_count = res_resp["data"]["total"] if res_resp and res_resp.get("success") and res_resp.get("data") else 0

dash_resp = client.get_dashboard_data(data_source="all", days=30)
total_cost = 0
if dash_resp and dash_resp.get("success") and dash_resp.get("data"):
    total_cost = float(dash_resp["data"].get("total_cost", 0))

hist_resp = client.get_analysis_history(limit=100)
analysis_count = 0
if hist_resp and hist_resp.get("success") and hist_resp.get("data"):
    analysis_count = hist_resp["data"].get("total", 0)

sess_resp = client.get_chat_sessions(limit=100)
session_count = 0
if sess_resp and sess_resp.get("success") and sess_resp.get("data"):
    session_count = sess_resp["data"].get("total", 0)

s1.metric(t("stat_resources"), res_count)
s2.metric(t("stat_cost"), f"${total_cost:,.2f}")
s3.metric(t("stat_analyses"), analysis_count)
s4.metric(t("stat_sessions"), session_count)

st.markdown("---")

# -- About (card style)
st.markdown(
    f"""<div style="padding:24px; border-radius:12px;
    background: linear-gradient(135deg, rgba(37,99,235,0.06), rgba(124,58,237,0.04));
    border: 1px solid rgba(37,99,235,0.15);
    margin-bottom:24px;">
    <h3 style="margin:0 0 12px 0;">{t('landing_about_title')}</h3>
    <p style="margin:0; line-height:1.7; opacity:0.9;">{t('landing_about_text')}</p>
    </div>""",
    unsafe_allow_html=True,
)

# -- Features
st.markdown(f"### {t('landing_features_title')}")
f1, f2 = st.columns(2)

with f1:
    st.markdown(
        f"""<div style="padding:20px; border-radius:10px; border-left:4px solid #2563EB;
        background: linear-gradient(135deg, rgba(37,99,235,0.08), rgba(37,99,235,0.02));
        margin-bottom:16px;">
        <h4 style="margin:0 0 8px 0;">{t('feature_dashboard')}</h4>
        <p style="margin:0; opacity:0.85;">{t('feature_dashboard_desc')}</p>
        </div>""",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""<div style="padding:20px; border-radius:10px; border-left:4px solid #7C3AED;
        background: linear-gradient(135deg, rgba(124,58,237,0.08), rgba(124,58,237,0.02));
        margin-bottom:16px;">
        <h4 style="margin:0 0 8px 0;">{t('feature_chat')}</h4>
        <p style="margin:0; opacity:0.85;">{t('feature_chat_desc')}</p>
        </div>""",
        unsafe_allow_html=True,
    )

with f2:
    st.markdown(
        f"""<div style="padding:20px; border-radius:10px; border-left:4px solid #059669;
        background: linear-gradient(135deg, rgba(5,150,105,0.08), rgba(5,150,105,0.02));
        margin-bottom:16px;">
        <h4 style="margin:0 0 8px 0;">{t('feature_analysis')}</h4>
        <p style="margin:0; opacity:0.85;">{t('feature_analysis_desc')}</p>
        </div>""",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""<div style="padding:20px; border-radius:10px; border-left:4px solid #D97706;
        background: linear-gradient(135deg, rgba(217,119,6,0.08), rgba(217,119,6,0.02));
        margin-bottom:16px;">
        <h4 style="margin:0 0 8px 0;">{t('feature_forecast')}</h4>
        <p style="margin:0; opacity:0.85;">{t('feature_forecast_desc')}</p>
        </div>""",
        unsafe_allow_html=True,
    )
