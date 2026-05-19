import json

import streamlit as st

from app.api_client import FinOpsAPIClient
from app.config import BACKEND_URL
from app.i18n import t

client = FinOpsAPIClient(BACKEND_URL)

st.title(t("settings"))
st.markdown("---")

# -- Data Source
st.markdown(f"### {t('data_source')}")
data_source_map = {t("all"): "all", t("real_data"): "aws_live", t("dummy_data"): "dummy_seed"}
current_ds = st.session_state.get("app_data_source", "all")
selected_label = st.radio(
    t("data_to_display"),
    options=list(data_source_map.keys()),
    index=list(data_source_map.values()).index(current_ds) if current_ds in data_source_map.values() else 0,
    key="settings_data_source",
    horizontal=True,
)
st.session_state["app_data_source"] = data_source_map[selected_label]

st.markdown("---")

# -- Date Range
st.markdown(f"### {t('date_range')}")
current_days = st.session_state.get("app_days", 30)
days = st.slider(t("last_n_days"), min_value=7, max_value=180, value=current_days, key="settings_days")
st.session_state["app_days"] = days

st.markdown("---")

# -- AWS Data Fetch
st.markdown(f"### {t('aws_data_fetch')}")
if st.button(t("fetch_aws_btn"), use_container_width=False, type="primary"):
    with st.spinner(t("fetching_aws")):
        result = client.fetch_aws_data()
        if result and result.get("success"):
            data = result.get("data", {})
            st.success(
                t("fetch_success",
                  resources=data.get("resources_synced", 0),
                  costs=data.get("cost_records_synced", 0))
            )
        else:
            st.error(t("fetch_fail"))

st.markdown("---")

# -- Dummy Data Management
st.markdown(f"### {t('dummy_management')}")

tab1, tab2, tab3 = st.tabs([
    t("generate_dummy"),
    t("export_data"),
    t("import_data"),
])

with tab1:
    if st.button(t("generate_dummy"), key="gen_dummy", use_container_width=False, type="primary"):
        with st.spinner(t("loading_dummy")):
            result = client.seed_dummy_data()
            if result and result.get("success"):
                data = result.get("data", {})
                st.success(
                    t("fetch_success",
                      resources=data.get("resources_created", 0),
                      costs=data.get("cost_records_created", 0))
                )
            else:
                msg = ""
                if result:
                    msg = result.get("message", "")
                st.error(f"{t('dummy_load_fail')} {msg}")

with tab2:
    if st.button(t("export_data"), key="export_btn", use_container_width=False):
        with st.spinner("..."):
            export = client.export_data()
            if export:
                json_str = json.dumps(export, ensure_ascii=False, indent=2)
                st.download_button(
                    label="finops_data_export.json",
                    data=json_str,
                    file_name="finops_data_export.json",
                    mime="application/json",
                    key="download_json",
                )
            else:
                st.error(t("fetch_fail"))

with tab3:
    uploaded = st.file_uploader(t("select_file"), type=["json"], key="import_file")
    if uploaded is not None:
        if st.button(t("upload_btn"), key="import_btn", type="primary"):
            with st.spinner(t("loading_dummy")):
                result = client.import_data(uploaded.getvalue(), uploaded.name)
                if result and result.get("success"):
                    data = result.get("data", {})
                    st.success(
                        t("import_success",
                          resources=data.get("resources_imported", 0),
                          costs=data.get("cost_records_imported", 0))
                    )
                else:
                    st.error(t("import_fail"))

st.markdown("---")

# -- AWS Status
aws_status = client.get_aws_status()
if aws_status and aws_status.get("success") and aws_status.get("data"):
    sd = aws_status["data"]
    st.markdown("### AWS Status")
    s1, s2, s3 = st.columns(3)
    s1.metric(t("stat_resources"), sd.get("resource_count", 0))
    s2.metric("Cost Records", sd.get("cost_record_count", 0))
    last_sync = sd.get("last_sync")
    s3.metric("Last Sync", last_sync[:19].replace("T", " ") if last_sync else "-")
