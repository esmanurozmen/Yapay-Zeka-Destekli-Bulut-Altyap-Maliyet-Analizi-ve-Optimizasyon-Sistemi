import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from app.i18n import t

CHART_COLORS = [
    "#2563EB", "#7C3AED", "#059669", "#D97706", "#DC2626",
    "#0891B2", "#4F46E5", "#16A34A", "#CA8A04", "#E11D48",
]

CHART_LAYOUT = dict(
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(size=12),
    margin=dict(t=50, b=20, l=20, r=20),
)


def render_service_pie_chart(by_service: list[dict]):
    if not by_service:
        st.info(t("no_service_data"))
        return

    labels = [s["service_name"] for s in by_service]
    values = [float(s["total_amount"]) for s in by_service]

    fig = px.pie(
        names=labels,
        values=values,
        title=t("service_cost_dist"),
        hole=0.45,
        color_discrete_sequence=CHART_COLORS,
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    fig.update_layout(
        **CHART_LAYOUT,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.2),
    )
    st.plotly_chart(fig, use_container_width=True)


def render_cost_trend_chart(trend_data: list[dict]):
    if not trend_data:
        st.info(t("no_trend_data"))
        return

    dates = [item["date"] for item in trend_data]
    amounts = [float(item["amount"]) for item in trend_data]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates,
        y=amounts,
        mode="lines+markers",
        name=t("daily_cost"),
        line=dict(width=2, color="#2563EB"),
        marker=dict(size=4, color="#2563EB"),
        fill="tozeroy",
        fillcolor="rgba(37,99,235,0.1)",
    ))
    fig.update_layout(
        **CHART_LAYOUT,
        title=t("daily_cost_trend"),
        xaxis_title=t("date"),
        yaxis_title=t("cost_usd"),
        hovermode="x unified",
    )
    st.plotly_chart(fig, use_container_width=True)


def render_region_bar_chart(by_region: list[dict] | None):
    if not by_region:
        st.info(t("no_region_data"))
        return

    regions = [r["region"] for r in by_region]
    amounts = [float(r["total_amount"]) for r in by_region]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=regions,
        y=amounts,
        marker=dict(
            color=amounts,
            colorscale=[[0, "#93C5FD"], [0.5, "#2563EB"], [1, "#1E3A8A"]],
            line=dict(width=0),
        ),
    ))
    fig.update_layout(
        **CHART_LAYOUT,
        title=t("region_cost_dist"),
        xaxis_title=t("region"),
        yaxis_title=t("cost_usd"),
        showlegend=False,
    )
    st.plotly_chart(fig, use_container_width=True)
