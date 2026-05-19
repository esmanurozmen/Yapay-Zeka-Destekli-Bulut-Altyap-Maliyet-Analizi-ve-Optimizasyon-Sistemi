import streamlit as st

from app.i18n import t

KPI_COLORS = [
    ("#2563EB", "rgba(37,99,235,0.08)"),
    ("#7C3AED", "rgba(124,58,237,0.08)"),
    ("#059669", "rgba(5,150,105,0.08)"),
    ("#D97706", "rgba(217,119,6,0.08)"),
]


def _kpi_card(label: str, value: str, border_color: str, bg: str):
    return f"""<div style="padding:18px 20px; border-radius:12px; border-left:4px solid {border_color};
    background: linear-gradient(135deg, {bg}, transparent);
    margin-bottom:8px;">
    <div style="font-size:13px; opacity:0.7; margin-bottom:4px;">{label}</div>
    <div style="font-size:24px; font-weight:700;">{value}</div>
    </div>"""


def render_kpi_cards(dashboard_data: dict):
    total_cost = dashboard_data.get("total_cost", 0)
    resource_count = dashboard_data.get("resource_count", 0)
    top_service = dashboard_data.get("top_service", "-")
    potential_saving = dashboard_data.get("potential_saving")

    saving_val = f"${float(potential_saving):,.2f}" if potential_saving is not None else t("awaiting_analysis")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(_kpi_card(t("total_cost"), f"${float(total_cost):,.2f}", *KPI_COLORS[0]), unsafe_allow_html=True)
    with col2:
        st.markdown(_kpi_card(t("resource_count"), str(resource_count), *KPI_COLORS[1]), unsafe_allow_html=True)
    with col3:
        st.markdown(_kpi_card(t("top_service"), top_service or "-", *KPI_COLORS[2]), unsafe_allow_html=True)
    with col4:
        st.markdown(_kpi_card(t("estimated_saving"), saving_val, *KPI_COLORS[3]), unsafe_allow_html=True)
