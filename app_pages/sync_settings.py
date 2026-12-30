from __future__ import annotations

import streamlit as st

from src.gist_sync import (
    export_profile_json,
    import_profile_json,
    is_gist_configured,
    reload_user_profile,
)
from src.ui_helpers import ensure_profile_shape, sync_profile_now

profile = ensure_profile_shape(st.session_state["profile"])
username = st.session_state.get("username", "")

st.subheader(":material/cloud_sync: Trạng thái GitHub Secret Gist")
if is_gist_configured():
    st.success(
        f"Đã cấu hình GitHub Secret Gist cho tài khoản **{username}**. "
        "Mọi đáp án, Bookmark và tiến độ ôn chương đều tự động lưu lên Gist.",
        icon=":material/verified:",
    )
    if st.session_state.get("last_synced"):
        st.caption(f"Lần đồng bộ gần nhất: **{st.session_state['last_synced']}**")

    c1, c2 = st.columns(2)
    with c1:
        if st.button("Đẩy tiến độ lên Gist ngay", icon=":material/cloud_upload:", type="primary", width="stretch"):
            with st.spinner("Đang lưu lên Gist..."):
                ok, msg = sync_profile_now()
            if ok:
                st.success(f"Đã đẩy tiến độ thành công lúc {msg}!")
            else:
                st.error(msg)
    with c2:
        if st.button("Tải tiến độ mới nhất từ Gist", icon=":material/cloud_download:", width="stretch"):
            with st.spinner("Đang tải từ Gist..."):
                ok, remote_profile, msg = reload_user_profile(username)
            if ok:
                st.session_state["profile"] = ensure_profile_shape(remote_profile)
                st.session_state["sync_status"] = "synced"
                st.session_state["last_synced"] = msg
                st.session_state["sync_message"] = f"Đã tải mới lúc {msg}"
                st.success(f"Đã tải dữ liệu mới nhất lúc {msg}!")
                st.rerun()
            else:
                st.error(msg)
else:
    st.info(
        "Hiện chưa phát hiện `GITHUB_TOKEN` và `GIST_ID` trong `.streamlit/secrets.toml` (hoặc Streamlit Cloud Secrets). "
        "App đang chạy ở **chế độ Local**. Xem hướng dẫn trong `README.md` để bật đồng bộ tự động giữa Laptop và iPhone 15.",
        icon=":material/info:",
    )

st.divider()
st.subheader(":material/download: Sao lưu / Khôi phục JSON thủ công")
st.caption("Dùng làm bản sao lưu dự phòng khi không có mạng hoặc chuyển đổi thiết bị nhanh.")

json_backup = export_profile_json(profile)
st.download_button(
    "Tải file sao lưu tiến độ (.json)",
    data=json_backup.encode("utf-8"),
    file_name=f"mmt_progress_{username or 'local'}.json",
    mime="application/json",
    icon=":material/file_download:",
    width="content",
)

uploaded = st.file_uploader(
    "Khôi phục từ file JSON đã xuất",
    type=["json"],
    key="restore_json_uploader",
)
if uploaded is not None:
    if st.button("Áp dụng dữ liệu từ file JSON", icon=":material/upload:", type="primary"):
        try:
            raw = uploaded.read().decode("utf-8")
            imported = import_profile_json(raw)
            profile["study_done"] = imported["study_done"]
            profile["quiz_answers"] = imported["quiz_answers"]
            profile["bookmarks"] = imported["bookmarks"]
            profile["wrong_ids"] = imported["wrong_ids"]
            profile["wrong_streaks"] = imported["wrong_streaks"]
            sync_profile_now(force_silent=True)
            st.success("Đã khôi phục tiến độ thành công!")
            st.rerun()
        except Exception as exc:
            st.error(f"Không đọc được file JSON: {exc}")

st.divider()
st.subheader(":material/delete_sweep: Đặt lại tiến độ")
with st.expander("Mở khu vực đặt lại dữ liệu (Cẩn thận!)"):
    confirm_study = st.checkbox("Tôi muốn xóa toàn bộ dấu tích 'Đã ôn xong' lý thuyết", key="confirm_reset_study")
    if st.button("Xóa tiến độ lý thuyết", disabled=not confirm_study, icon=":material/restart_alt:"):
        profile["study_done"] = {}
        sync_profile_now(force_silent=True)
        st.success("Đã đặt lại tiến độ lý thuyết.")
        st.rerun()

    confirm_quiz = st.checkbox("Tôi muốn xóa toàn bộ lịch sử làm Quiz, câu sai và Bookmark", key="confirm_reset_quiz")
    if st.button("Xóa tiến độ Quiz", disabled=not confirm_quiz, icon=":material/delete_forever:"):
        profile["quiz_answers"] = {}
        profile["wrong_ids"] = []
        profile["wrong_streaks"] = {}
        profile["bookmarks"] = []
        st.session_state.pop("review_session_answers", None)
        st.session_state.pop("wrong_streak_events", None)
        sync_profile_now(force_silent=True)
        st.success("Đã đặt lại tiến độ Quiz.")
        st.rerun()
