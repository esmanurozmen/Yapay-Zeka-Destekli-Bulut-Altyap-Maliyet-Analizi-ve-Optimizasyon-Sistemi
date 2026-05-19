import streamlit as st
import plotly.express as px

from app.api_client import FinOpsAPIClient
from app.components.sidebar import get_filters
from app.config import BACKEND_URL
from app.i18n import t

client = FinOpsAPIClient(BACKEND_URL)
filters = get_filters()

st.title(t("resource_overview_title"))
st.markdown(t("resource_overview_desc"))
st.markdown("---")

response = client.get_resources(data_source=filters["data_source"])

if not (response and response.get("success") and response.get("data")):
    st.warning(t("no_resource_data"))
    st.stop()

resources = response["data"].get("resources", [])
total = response["data"].get("total", 0)

if not resources:
    st.info(t("no_matching_resource"))
    st.stop()

_TYPE_COLORS = [
    ("#2563EB", "rgba(37,99,235,0.08)"),
    ("#7C3AED", "rgba(124,58,237,0.08)"),
    ("#059669", "rgba(5,150,105,0.08)"),
    ("#D97706", "rgba(217,119,6,0.08)"),
    ("#DC2626", "rgba(220,38,38,0.08)"),
]

def _type_card(label, value, color, bg):
    return f"""<div style="padding:16px 18px; border-radius:12px; border-left:4px solid {color};
    background: linear-gradient(135deg, {bg}, transparent); text-align:center;">
    <div style="font-size:12px; opacity:0.7; margin-bottom:4px;">{label}</div>
    <div style="font-size:28px; font-weight:700;">{value}</div>
    </div>"""

type_counts = {}
for r in resources:
    rtype = r["resource_type"].upper()
    type_counts[rtype] = type_counts.get(rtype, 0) + 1

items = list(type_counts.items())
items.append((t("total_label"), total))
cols = st.columns(len(items))
for i, (rtype, count) in enumerate(items):
    c, bg = _TYPE_COLORS[i % len(_TYPE_COLORS)]
    with cols[i]:
        st.markdown(_type_card(rtype, count, c, bg), unsafe_allow_html=True)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    fig_type = px.pie(
        names=list(type_counts.keys()),
        values=list(type_counts.values()),
        title=t("resource_type_dist"),
        hole=0.45,
        color_discrete_sequence=["#2563EB", "#7C3AED", "#059669", "#D97706", "#DC2626", "#0891B2"],
    )
    fig_type.update_traces(textposition="inside", textinfo="percent+label+value")
    fig_type.update_layout(margin=dict(t=50, b=10, l=10, r=10), legend=dict(orientation="h", y=-0.15), plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_type, use_container_width=True)

with col2:
    status_counts = {}
    for r in resources:
        s = r.get("status", "unknown")
        status_counts[s] = status_counts.get(s, 0) + 1

    status_colors = {"running": "#2ecc71", "stopped": "#e74c3c", "available": "#3498db", "in-use": "#f39c12"}
    colors = [status_colors.get(s, "#95a5a6") for s in status_counts.keys()]

    fig_status = px.pie(
        names=list(status_counts.keys()),
        values=list(status_counts.values()),
        title=t("resource_status_dist"),
        hole=0.45,
        color_discrete_sequence=colors,
    )
    fig_status.update_traces(textposition="inside", textinfo="percent+label+value")
    fig_status.update_layout(margin=dict(t=50, b=10, l=10, r=10), legend=dict(orientation="h", y=-0.15), plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_status, use_container_width=True)

st.markdown("---")

col3, col4 = st.columns(2)

with col3:
    region_counts = {}
    for r in resources:
        reg = r.get("region") or "Unknown"
        region_counts[reg] = region_counts.get(reg, 0) + 1

    fig_region = px.bar(
        x=list(region_counts.keys()),
        y=list(region_counts.values()),
        title=t("region_resource_dist"),
        labels={"x": t("aws_region"), "y": t("resource_count_label")},
        color=list(region_counts.values()),
        color_continuous_scale=[[0, "#93C5FD"], [0.5, "#2563EB"], [1, "#1E3A8A"]],
        text=list(region_counts.values()),
    )
    fig_region.update_traces(textposition="outside")
    fig_region.update_layout(showlegend=False, coloraxis_showscale=False, margin=dict(t=50, b=10, l=10, r=10), plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_region, use_container_width=True)

with col4:
    ds_counts = {}
    for r in resources:
        ds = t("real_aws") if r.get("data_source") == "aws_live" else t("dummy")
        ds_counts[ds] = ds_counts.get(ds, 0) + 1

    fig_ds = px.pie(
        names=list(ds_counts.keys()),
        values=list(ds_counts.values()),
        title=t("data_source_dist"),
        hole=0.45,
        color_discrete_map={t("real_aws"): "#27ae60", t("dummy"): "#e67e22"},
    )
    fig_ds.update_traces(textposition="inside", textinfo="percent+label+value")
    fig_ds.update_layout(margin=dict(t=50, b=10, l=10, r=10), legend=dict(orientation="h", y=-0.15), plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_ds, use_container_width=True)

st.markdown("---")

st.subheader(t("service_details"))
tabs = st.tabs([f"{rtype} ({c})" for rtype, c in type_counts.items()])

for tab, (rtype, _) in zip(tabs, type_counts.items()):
    with tab:
        type_resources = [r for r in resources if r["resource_type"].upper() == rtype]
        for res in type_resources:
            details = res.get("details") or {}
            status = res.get("status", "unknown")
            ds_tag = "AWS" if res.get("data_source") == "aws_live" else "Dummy"

            with st.expander(f"{res.get('name', res['resource_id'])} -- {status} | {ds_tag}", expanded=False):
                c1, c2, c3 = st.columns(3)
                c1.markdown(f"**{t('id_label')}** `{res['resource_id']}`")
                c2.markdown(f"**{t('region_label')}** {res.get('region', '-')}")
                c3.markdown(f"**{t('status_label')}** {status}")

                if rtype == "EC2":
                    mc1, mc2, mc3 = st.columns(3)
                    mc1.metric(t("instance_type"), details.get("instance_type", "-"))
                    mc2.metric(t("platform"), details.get("platform", "-"))
                    mc3.metric(t("vpc"), details.get("vpc_id", "-")[:20])
                elif rtype == "S3":
                    mc1, mc2, mc3 = st.columns(3)
                    size_gb = (details.get("size_bytes", 0) or 0) / (1024**3)
                    mc1.metric(t("size"), f"{size_gb:.2f} GB")
                    mc2.metric(t("object_count"), f"{details.get('object_count', 0):,}")
                    mc3.metric(t("storage_class"), details.get("storage_class", "-"))
                elif rtype == "RDS":
                    mc1, mc2, mc3, mc4 = st.columns(4)
                    mc1.metric(t("engine"), details.get("engine", "-"))
                    mc2.metric(t("class_label"), details.get("instance_class", "-"))
                    mc3.metric(t("storage"), f"{details.get('storage_gb', 0)} GB")
                    mc4.metric(t("multi_az"), t("yes") if details.get("multi_az") else t("no"))
                elif rtype == "EBS":
                    mc1, mc2, mc3, mc4 = st.columns(4)
                    mc1.metric(t("type_label"), details.get("volume_type", "-"))
                    mc2.metric(t("size"), f"{details.get('size_gb', 0)} GB")
                    mc3.metric(t("iops"), str(details.get("iops", "-")))
                    att = details.get("attached_to")
                    mc4.metric(t("attached"), att[:16] + "..." if att and len(att) > 16 else (att or t("not_attached")))

st.markdown("---")
st.subheader(t("quick_detection"))

warnings = []
for r in resources:
    details = r.get("details") or {}
    rtype = r["resource_type"]
    if rtype == "ec2" and r.get("status") == "stopped":
        warnings.append(t("ec2_stopped_warning", name=r.get("name", r["resource_id"])))
    if rtype == "ebs" and r.get("status") == "available" and not details.get("attached_to"):
        warnings.append(t("ebs_unattached_warning", name=r.get("name", r["resource_id"]),
                           vtype=details.get("volume_type", ""), size=details.get("size_gb", 0)))
    if rtype == "s3" and details.get("size_bytes", 0) == 0 and details.get("object_count", 0) == 0:
        warnings.append(t("s3_empty_warning", name=r.get("name", r["resource_id"])))

if warnings:
    for w in warnings:
        st.warning(w)
    st.info(t("warnings_found", count=len(warnings)))
else:
    st.success(t("no_waste_detected"))
