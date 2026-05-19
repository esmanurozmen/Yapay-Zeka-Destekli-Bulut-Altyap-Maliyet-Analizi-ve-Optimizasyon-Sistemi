import streamlit as st

from app.api_client import FinOpsAPIClient
from app.components.charts import render_cost_trend_chart, render_region_bar_chart, render_service_pie_chart
from app.components.kpi_cards import render_kpi_cards
from app.components.sidebar import get_filters
from app.config import BACKEND_URL
from app.i18n import t

client = FinOpsAPIClient(BACKEND_URL)
filters = get_filters()

st.title(t("dashboard_title"))
st.markdown("---")

response = client.get_dashboard_data(
    data_source=filters["data_source"],
    days=filters["days"],
)

if response and response.get("success") and response.get("data"):
    data = response["data"]

    render_kpi_cards(data)
    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        render_service_pie_chart(data.get("by_service", []))
    with col2:
        render_region_bar_chart(data.get("by_region"))

    render_cost_trend_chart(data.get("cost_trend", []))
else:
    st.warning(t("no_data_yet"))
