import streamlit as st
import pandas as pd

from app.api_client import FinOpsAPIClient
from app.components.sidebar import get_filters
from app.config import BACKEND_URL
from app.i18n import t

client = FinOpsAPIClient(BACKEND_URL)
filters = get_filters()

st.title(t("resources_title"))
st.markdown("---")

all_label = t("all")
resource_types = [all_label, "ec2", "s3", "rds", "ebs"]
selected_type = st.selectbox(t("resource_type_filter"), resource_types, index=0)

rt_filter = None if selected_type == all_label else selected_type

response = client.get_resources(data_source=filters["data_source"], resource_type=rt_filter)

if response and response.get("success") and response.get("data"):
    data = response["data"]
    resources = data.get("resources", [])
    total = data.get("total", 0)

    st.markdown(f"**{t('total_resources_found', count=total)}**")

    if resources:
        df = pd.DataFrame(resources)
        display_cols = ["resource_id", "resource_type", "name", "region", "status", "data_source"]
        available_cols = [c for c in display_cols if c in df.columns]
        st.dataframe(df[available_cols], use_container_width=True, hide_index=True)

        st.markdown("---")
        st.markdown(f"### {t('resource_detail')}")
        resource_names = [f"{r['resource_type']} | {r['name']} ({r['resource_id']})" for r in resources]
        selected_idx = st.selectbox(t("select_resource"), range(len(resource_names)), format_func=lambda i: resource_names[i])

        if selected_idx is not None:
            res = resources[selected_idx]
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**{t('resource_id')}** `{res['resource_id']}`")
                st.markdown(f"**{t('type')}** {res['resource_type']}")
                st.markdown(f"**{t('name')}** {res.get('name', '-')}")
                st.markdown(f"**{t('region_label')}** {res.get('region', '-')}")
            with col2:
                st.markdown(f"**{t('status')}** {res.get('status', '-')}")
                st.markdown(f"**{t('data_source_label')}** {res.get('data_source', '-')}")
            if res.get("details"):
                st.markdown(f"**{t('details')}**")
                st.json(res["details"])
    else:
        st.info(t("no_matching_resource"))
else:
    st.warning(t("no_resources_found"))
