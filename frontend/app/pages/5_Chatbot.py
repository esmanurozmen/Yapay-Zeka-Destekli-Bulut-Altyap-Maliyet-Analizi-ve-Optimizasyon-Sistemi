import uuid

import streamlit as st

from app.api_client import FinOpsAPIClient
from app.config import BACKEND_URL
from app.i18n import t

client = FinOpsAPIClient(BACKEND_URL)

if "chat_session_id" not in st.session_state:
    st.session_state.chat_session_id = str(uuid.uuid4())
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []

# -- Past sessions in sidebar
st.sidebar.markdown("---")
st.sidebar.markdown(f"### {t('past_sessions')}")

sessions_resp = client.get_chat_sessions(limit=10)
if sessions_resp and sessions_resp.get("success") and sessions_resp.get("data"):
    sessions = sessions_resp["data"].get("sessions", [])
    if sessions:
        for s in sessions:
            sid = s.get("session_id", "")
            sid_keysafe = sid.replace("-", "")
            preview = s.get("preview", "...")
            msg_count = s.get("message_count", 0)
            started = s.get("started_at", "")[:16].replace("T", " ")
            is_current = sid == st.session_state.chat_session_id

            # Wider secondary column (~30%) so “Sil” is always visible (narrow [5,1]
            # sidebars sometimes clip to zero perceived width).
            col_main, col_del = st.sidebar.columns([7, 3])

            if is_current:
                with col_main:
                    st.markdown(
                        f"""<div style="padding:8px 10px; border-radius:6px; border-left:3px solid #2563EB;
                        background:rgba(37,99,235,0.1); margin-bottom:6px; font-size:0.85em;box-sizing:border-box;">
                        <div style="opacity:0.7;">{started} — {msg_count} msg</div>
                        <div style="font-weight:600;">{preview or '...'}</div>
                        </div>""",
                        unsafe_allow_html=True,
                    )
            else:
                with col_main:
                    load_label = (
                        f"{started} | "
                        f"{preview[:30] + '...' if preview and len(preview) > 30 else preview or '...'}"
                    )
                    if st.button(
                        load_label,
                        key=f"load_{sid_keysafe}",
                        use_container_width=True,
                    ):
                        st.session_state.chat_session_id = sid
                        hist = client.get_chat_history(sid)
                        if hist and hist.get("success") and hist.get("data"):
                            msgs = hist["data"].get("messages", [])
                            st.session_state.chat_messages = [
                                {"role": m["role"], "content": m["content"]} for m in msgs
                            ]
                        else:
                            st.session_state.chat_messages = []
                        st.rerun()

            with col_del:
                if st.button(
                    t("delete_chat_btn"),
                    key=f"del_{sid_keysafe}",
                    help=t("delete_chat_help"),
                    use_container_width=True,
                    type="secondary",
                ):
                    resp = client.delete_chat_session(sid)
                    if resp and resp.get("success"):
                        if sid == st.session_state.chat_session_id:
                            st.session_state.chat_session_id = str(uuid.uuid4())
                            st.session_state.chat_messages = []
                        st.rerun()
                    else:
                        st.toast(t("chat_delete_fail"), icon="⚠️")

    else:
        st.sidebar.caption(t("no_sessions"))

# -- Main area
st.title(t("chat_title"))
st.markdown(t("chat_desc"))
st.markdown("---")

col1, col2 = st.columns([1, 5])
with col1:
    if st.button(t("new_chat"), use_container_width=True):
        st.session_state.chat_session_id = str(uuid.uuid4())
        st.session_state.chat_messages = []
        st.rerun()

for msg in st.session_state.chat_messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input(t("chat_input"))

if user_input:
    st.session_state.chat_messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner(t("thinking")):
            response = client.send_chat_message(
                session_id=st.session_state.chat_session_id,
                message=user_input,
            )

        if response and response.get("success") and response.get("data"):
            ai_content = response["data"]["content"]
            st.markdown(ai_content)
            st.session_state.chat_messages.append({"role": "assistant", "content": ai_content})
        else:
            error_msg = t("chat_error")
            st.error(error_msg)
            st.session_state.chat_messages.append({"role": "assistant", "content": error_msg})
