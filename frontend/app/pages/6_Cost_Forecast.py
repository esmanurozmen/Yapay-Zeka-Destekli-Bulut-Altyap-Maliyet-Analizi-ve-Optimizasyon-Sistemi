import calendar
from datetime import date, timedelta

import plotly.graph_objects as go
import streamlit as st

from app.api_client import FinOpsAPIClient
from app.components.sidebar import get_filters
from app.config import BACKEND_URL
from app.i18n import t

client = FinOpsAPIClient(BACKEND_URL)
filters = get_filters()

st.title(t("forecast_title"))
st.markdown(t("forecast_desc"))
st.markdown("---")

today = date.today()
first_of_month = today.replace(day=1)
days_in_month = calendar.monthrange(today.year, today.month)[1]
last_of_month = today.replace(day=days_in_month)
days_elapsed = (today - first_of_month).days + 1
days_remaining = days_in_month - days_elapsed

response = client.get_cost_trend(data_source=filters["data_source"], days=days_elapsed)

if not (response and response.get("success") and response.get("data")):
    st.warning(t("no_cost_data_forecast"))
    st.stop()

trend = response["data"].get("trend", [])
if not trend:
    st.warning(t("no_cost_data_forecast"))
    st.stop()

actual_dates = []
actual_amounts = []
for item in trend:
    d = item.get("date", "")
    a = float(item.get("amount", 0))
    actual_dates.append(d)
    actual_amounts.append(a)

total_spent = sum(actual_amounts)
daily_avg = total_spent / max(len(actual_amounts), 1)
projected_total = total_spent + (daily_avg * days_remaining)

def _fc_card(label, value, color, bg):
    return f"""<div style="padding:16px 18px; border-radius:12px; border-left:4px solid {color};
    background: linear-gradient(135deg, {bg}, transparent); margin-bottom:8px;">
    <div style="font-size:12px; opacity:0.7; margin-bottom:4px;">{label}</div>
    <div style="font-size:22px; font-weight:700;">{value}</div>
    </div>"""

k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    st.markdown(_fc_card(t("current_month_spend"), f"${total_spent:,.2f}", "#2563EB", "rgba(37,99,235,0.08)"), unsafe_allow_html=True)
with k2:
    st.markdown(_fc_card(t("daily_avg"), f"${daily_avg:,.2f}", "#7C3AED", "rgba(124,58,237,0.08)"), unsafe_allow_html=True)
with k3:
    st.markdown(_fc_card(t("projected_month_end"), f"${projected_total:,.2f}", "#D97706", "rgba(217,119,6,0.08)"), unsafe_allow_html=True)
with k4:
    st.markdown(_fc_card(t("days_elapsed"), str(days_elapsed), "#059669", "rgba(5,150,105,0.08)"), unsafe_allow_html=True)
with k5:
    st.markdown(_fc_card(t("days_remaining"), str(days_remaining), "#DC2626", "rgba(220,38,38,0.08)"), unsafe_allow_html=True)

st.markdown("---")

# -- Forecast chart
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=actual_dates,
    y=actual_amounts,
    mode="lines+markers",
    name=t("actual_label"),
    line=dict(color="#2563EB", width=3),
    marker=dict(size=6),
    fill="tozeroy",
    fillcolor="rgba(37, 99, 235, 0.1)",
))

if days_remaining > 0:
    forecast_dates = []
    forecast_amounts = []

    last_actual_date = actual_dates[-1] if actual_dates else str(today)
    start = date.fromisoformat(last_actual_date)

    forecast_dates.append(str(start))
    forecast_amounts.append(actual_amounts[-1] if actual_amounts else daily_avg)

    for i in range(1, days_remaining + 1):
        d = start + timedelta(days=i)
        if d <= last_of_month:
            forecast_dates.append(str(d))
            forecast_amounts.append(daily_avg)

    fig.add_trace(go.Scatter(
        x=forecast_dates,
        y=forecast_amounts,
        mode="lines+markers",
        name=t("projected_label"),
        line=dict(color="#F59E0B", width=3, dash="dash"),
        marker=dict(size=5, symbol="diamond"),
        fill="tozeroy",
        fillcolor="rgba(245, 158, 11, 0.08)",
    ))

cumulative_actual = []
running = 0
for a in actual_amounts:
    running += a
    cumulative_actual.append(running)

cumulative_forecast = []
running_f = total_spent
forecast_dates_cum = []
if days_remaining > 0:
    last_actual_date = actual_dates[-1] if actual_dates else str(today)
    start = date.fromisoformat(last_actual_date)
    for i in range(1, days_remaining + 1):
        d = start + timedelta(days=i)
        if d <= last_of_month:
            running_f += daily_avg
            forecast_dates_cum.append(str(d))
            cumulative_forecast.append(running_f)

fig.update_layout(
    title=t("forecast_chart_title"),
    xaxis_title=t("date"),
    yaxis_title=t("cost_usd"),
    hovermode="x unified",
    margin=dict(t=60, b=20, l=20, r=20),
    height=450,
    legend=dict(orientation="h", y=-0.15),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
)
st.plotly_chart(fig, use_container_width=True)

# -- Cumulative chart
fig2 = go.Figure()
fig2.add_trace(go.Scatter(
    x=actual_dates,
    y=cumulative_actual,
    mode="lines+markers",
    name=t("actual_label"),
    line=dict(color="#2563EB", width=3),
    fill="tozeroy",
    fillcolor="rgba(37, 99, 235, 0.1)",
))

if forecast_dates_cum:
    full_cum_dates = [actual_dates[-1]] + forecast_dates_cum
    full_cum_values = [total_spent] + cumulative_forecast
    fig2.add_trace(go.Scatter(
        x=full_cum_dates,
        y=full_cum_values,
        mode="lines+markers",
        name=t("projected_label"),
        line=dict(color="#F59E0B", width=3, dash="dash"),
        fill="tozeroy",
        fillcolor="rgba(245, 158, 11, 0.08)",
    ))

    fig2.add_hline(
        y=projected_total,
        line_dash="dot",
        line_color="#EF4444",
        annotation_text=f"${projected_total:,.2f}",
        annotation_position="top left",
    )

fig2.update_layout(
    title=f"{t('forecast_comparison')} -- {t('month_end_estimate')}",
    xaxis_title=t("date"),
    yaxis_title=f"{t('total_cost')} (USD)",
    hovermode="x unified",
    margin=dict(t=60, b=20, l=20, r=20),
    height=450,
    legend=dict(orientation="h", y=-0.15),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
)
st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

st.markdown(
    f"""<div style="padding:20px; border-radius:10px; border-left:5px solid #F59E0B;
    background: linear-gradient(135deg, rgba(245,158,11,0.08), rgba(245,158,11,0.02));">
    <p style="margin:0; font-size:1.1em;">
        <strong>{t('if_continues')}:</strong> {t('month_end_estimate')} = <strong>${projected_total:,.2f}</strong>
    </p>
    <p style="margin:8px 0 0 0; opacity:0.8; font-size:0.9em;">{t('forecast_note')}</p>
    </div>""",
    unsafe_allow_html=True,
)
