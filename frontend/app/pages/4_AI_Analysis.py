import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from app.api_client import FinOpsAPIClient
from app.components.sidebar import get_filters
from app.config import BACKEND_URL
from app.i18n import t

client = FinOpsAPIClient(BACKEND_URL)
filters = get_filters()

st.title(t("analysis_title"))
st.markdown(t("analysis_desc"))
st.markdown("---")

include_dummy = filters["data_source"] in ("all", "dummy_seed")

CATEGORY_COLORS = {
    "unused_resource": "#EF4444",
    "rightsizing": "#3B82F6",
    "storage_optimization": "#F59E0B",
    "reservation": "#8B5CF6",
}

CATEGORY_LABELS = {
    "unused_resource": lambda: t("category_unused"),
    "rightsizing": lambda: t("category_rightsizing"),
    "storage_optimization": lambda: t("category_storage"),
    "reservation": lambda: t("category_reservation"),
}

CONFIDENCE_INFO = {
    "high": {"color": "#22C55E", "label": lambda: t("confidence_high")},
    "medium": {"color": "#F59E0B", "label": lambda: t("confidence_medium")},
    "low": {"color": "#EF4444", "label": lambda: t("confidence_low")},
}


def _a_card(label, value, color, bg):
    return f"""<div style="padding:16px 18px; border-radius:12px; border-left:4px solid {color};
    background: linear-gradient(135deg, {bg}, transparent); margin-bottom:8px;">
    <div style="font-size:12px; opacity:0.7; margin-bottom:4px;">{label}</div>
    <div style="font-size:22px; font-weight:700;">{value}</div>
    </div>"""


def _render_analysis_results(recs: list[dict], summary: str | None = None, total_saving: float = 0):
    confidence_counts = {}
    for r in recs:
        c = r.get("confidence", "medium")
        confidence_counts[c] = confidence_counts.get(c, 0) + 1
    high_count = confidence_counts.get("high", 0)

    k1, k2, k3 = st.columns(3)
    with k1:
        st.markdown(_a_card(t("total_saving"), f"${total_saving:,.2f}/ay", "#059669", "rgba(5,150,105,0.08)"), unsafe_allow_html=True)
    with k2:
        st.markdown(_a_card(t("rec_count_label"), str(len(recs)), "#2563EB", "rgba(37,99,235,0.08)"), unsafe_allow_html=True)
    with k3:
        st.markdown(_a_card(t("confidence_high"), f"{high_count}/{len(recs)}", "#7C3AED", "rgba(124,58,237,0.08)"), unsafe_allow_html=True)

    st.markdown("---")

    # -- Charts row
    if recs:
        ch1, ch2 = st.columns(2)

        with ch1:
            cat_savings = {}
            for r in recs:
                cat = r.get("category", "general")
                cat_label = CATEGORY_LABELS.get(cat, lambda: t("category_general"))()
                cat_savings[cat_label] = cat_savings.get(cat_label, 0) + float(r.get("estimated_monthly_saving", 0))

            if cat_savings:
                fig_cat = px.pie(
                    names=list(cat_savings.keys()),
                    values=list(cat_savings.values()),
                    title=t("saving_by_category"),
                    hole=0.45,
                    color_discrete_sequence=["#EF4444", "#3B82F6", "#F59E0B", "#8B5CF6", "#6B7280"],
                )
                fig_cat.update_traces(textposition="inside", textinfo="percent+label")
                fig_cat.update_layout(margin=dict(t=50, b=10, l=10, r=10), plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
                st.plotly_chart(fig_cat, use_container_width=True)

        with ch2:
            top_recs = sorted(recs, key=lambda x: float(x.get("estimated_monthly_saving", 0)), reverse=True)[:10]
            if top_recs:
                res_ids = [r.get("resource_id", "?")[:20] for r in top_recs]
                savings = [float(r.get("estimated_monthly_saving", 0)) for r in top_recs]
                cats = [r.get("category", "general") for r in top_recs]
                colors = [CATEGORY_COLORS.get(c, "#6B7280") for c in cats]

                fig_bar = go.Figure(go.Bar(
                    x=savings,
                    y=res_ids,
                    orientation="h",
                    marker_color=colors,
                    text=[f"${s:,.1f}" for s in savings],
                    textposition="outside",
                ))
                fig_bar.update_layout(
                    title=t("saving_by_resource"),
                    xaxis_title="$/ay",
                    yaxis=dict(autorange="reversed"),
                    margin=dict(t=50, b=10, l=10, r=10),
                    height=400,
                    plot_bgcolor="rgba(0,0,0,0)",
                    paper_bgcolor="rgba(0,0,0,0)",
                )
                st.plotly_chart(fig_bar, use_container_width=True)

    # -- Summary
    if summary:
        st.markdown(f"### {t('summary_label')}")
        st.info(summary)

    st.markdown("---")

    # -- Recommendation cards
    if not recs:
        st.info(t("no_recommendation"))
        return

    st.markdown(f"### {t('recommendations_label', count=len(recs))}")

    for i, rec in enumerate(recs, 1):
        saving = float(rec.get("estimated_monthly_saving", 0))
        confidence = rec.get("confidence", "medium")
        category = rec.get("category", "general")

        cat_color = CATEGORY_COLORS.get(category, "#6B7280")
        cat_label = CATEGORY_LABELS.get(category, lambda: t("category_general"))()
        conf_info = CONFIDENCE_INFO.get(confidence, CONFIDENCE_INFO["medium"])
        conf_color = conf_info["color"]
        conf_label = conf_info["label"]()

        st.markdown(
            f"""<div style="padding:16px; border-radius:8px; border-left:5px solid {cat_color};
            background: linear-gradient(135deg, {cat_color}10, {cat_color}05);
            margin-bottom:12px;">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;">
                <span style="font-weight:600; font-size:1.05em;">
                    {t('recommendation')} #{i} -- {cat_label}
                </span>
                <span>
                    <span style="background:{cat_color}; color:white; padding:2px 10px; border-radius:12px; font-size:0.85em; margin-right:6px;">
                        ${saving:,.1f}/ay
                    </span>
                    <span style="background:{conf_color}; color:white; padding:2px 10px; border-radius:12px; font-size:0.85em;">
                        {conf_label}
                    </span>
                </span>
            </div>
            </div>""",
            unsafe_allow_html=True,
        )

        with st.expander(f"{t('details')} -- {rec.get('resource_id', '')}", expanded=i <= 3):
            if rec.get("resource_id"):
                st.markdown(f"**{t('resource_label')}** `{rec['resource_id']}` ({rec.get('resource_type', '')})")
            if rec.get("current_config"):
                st.markdown(f"**{t('current_status')}** {rec['current_config']}")
            if rec.get("suggested_config"):
                st.markdown(f"**{t('suggested')}** {rec['suggested_config']}")
            if rec.get("explanation"):
                st.markdown(f"**{t('explanation')}** {rec['explanation']}")


# -- Run Analysis button
col1, col2 = st.columns([1, 3])
with col1:
    run_btn = st.button(t("run_analysis_btn"), use_container_width=True, type="primary")
with col2:
    st.caption(t("analysis_note"))

if run_btn:
    with st.spinner(t("analyzing")):
        result = client.run_analysis(include_dummy=include_dummy)

    if result and result.get("success") and result.get("data"):
        data = result["data"]
        st.success(t("analysis_complete"))
        _render_analysis_results(
            data.get("recommendations", []),
            data.get("summary"),
            float(data.get("total_potential_saving", 0)),
        )
    elif result and result.get("detail"):
        st.error(result["detail"])
    else:
        st.error(t("analysis_timeout"))

st.markdown("---")

# -- Past analyses
st.markdown(f"### {t('past_analyses')}")

history_response = client.get_analysis_history(limit=20)
if history_response and history_response.get("success") and history_response.get("data"):
    analyses = history_response["data"].get("analyses", [])
    if analyses:
        for a in analyses:
            saving = float(a.get("total_potential_saving", 0))
            rec_count = a.get("recommendation_count", 0)
            created = a.get("created_at", "")[:19].replace("T", " ")
            ds_raw = a.get("data_source", "-")
            if ds_raw == "aws_live":
                ds_label = t("real_label")
            elif ds_raw == "all":
                ds_label = t("all_label")
            else:
                ds_label = t("dummy_label")
            analysis_id = a.get("id", "")

            with st.expander(
                f"{created}  |  {t('recommendation_count', count=rec_count)}  |  "
                f"${saving:,.2f}/ay  |  "
                f"{a.get('model_used', '-')}  |  {ds_label}",
                expanded=False,
            ):
                detail_resp = client.get_analysis_detail(str(analysis_id))
                if detail_resp and detail_resp.get("success") and detail_resp.get("data"):
                    detail = detail_resp["data"]
                    _render_analysis_results(
                        detail.get("recommendations", []),
                        detail.get("summary"),
                        float(detail.get("total_potential_saving", 0)),
                    )
                else:
                    st.warning(t("detail_load_fail"))
    else:
        st.info(t("no_history"))
else:
    st.info(t("history_load_fail"))
