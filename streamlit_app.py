from __future__ import annotations

import streamlit as st

from src.gist_sync import (
    authenticate_or_register,
    is_gist_configured,
    normalize_username,
)
from src.ui_helpers import ensure_profile_shape, inject_mobile_css, sync_profile_now

st.set_page_config(
    page_title="Ôn thi MMT - ĐH Bách Khoa TPHCM",
    page_icon=":material/school:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_mobile_css()

# Initialize session state cleanly in one place
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False
if "username" not in st.session_state:
    st.session_state["username"] = ""
if "profile" not in st.session_state:
    st.session_state["profile"] = {}
if "sync_status" not in st.session_state:
    st.session_state["sync_status"] = "idle"
if "last_synced" not in st.session_state:
    st.session_state["last_synced"] = ""
if "sync_message" not in st.session_state:
    st.session_state["sync_message"] = (
        "Sẵn sàng đồng bộ GitHub Gist" if is_gist_configured() else "Chế độ Local (chưa cấu hình Gist)"
    )

# Login gate (Tên + Mã PIN bảo vệ tiến độ riêng tư)
if not st.session_state["authenticated"]:
    col_l, col_c, col_r = st.columns([1, 2, 1])
    with col_c:
        st.markdown("## :material/school: Ôn thi Mạng Máy Tính (CO3093)")
        st.caption("Đại học Bách Khoa TPHCM · Tài liệu ôn tập Chương 1–7 & Ngân hàng Quiz có giải thích chi tiết")

        if is_gist_configured():
            st.success(
                "Đã kết nối **GitHub Secret Gist** — tiến độ học & làm Quiz của bạn sẽ tự động đồng bộ giữa Laptop và iPhone 15.",
                icon=":material/cloud_done:",
            )
        else:
            st.info(
                "Đang chạy ở **chế độ Local** (chưa cấu hình `GITHUB_TOKEN` và `GIST_ID` trong Streamlit Secrets). Bạn vẫn có thể học & làm Quiz bình thường, hoặc xuất/nhập JSON thủ công ở mục **Đồng bộ & Cài đặt**.",
                icon=":material/info:",
            )

        with st.container(border=True):
            st.markdown("### Đăng nhập / Tạo hồ sơ mới")
            st.caption("Nếu tên đăng nhập chưa tồn tại, hệ thống sẽ tự động tạo hồ sơ mới với mã PIN của bạn.")
            with st.form("login_form"):
                username_input = st.text_input(
                    "Tên đăng nhập",
                    placeholder="Ví dụ: membau",
                )
                pin_input = st.text_input(
                    "Mã PIN (tối thiểu 4 ký tự)",
                    type="password",
                    placeholder="Ví dụ: 1234",
                )
                submitted = st.form_submit_button(
                    "Vào ôn thi ngay",
                    type="primary",
                    icon=":material/login:",
                    width="stretch",
                )

            if submitted:
                with st.spinner("Đang kiểm tra hồ sơ..."):
                    ok, msg, profile = authenticate_or_register(username_input, pin_input)
                if ok:
                    st.session_state["authenticated"] = True
                    st.session_state["username"] = normalize_username(username_input)
                    st.session_state["profile"] = ensure_profile_shape(profile)
                    if msg == "local_mode":
                        st.session_state["sync_status"] = "local"
                        st.session_state["sync_message"] = "Chế độ Local (chưa cấu hình Gist)"
                    else:
                        st.session_state["sync_status"] = "synced"
                        st.session_state["sync_message"] = msg
                    st.rerun()
                else:
                    st.error(msg, icon=":material/error:")
    st.stop()

# Compact top status bar for authenticated user
profile = ensure_profile_shape(st.session_state["profile"])
display_name = profile.get("display_name") or st.session_state["username"]

status_col, action_col = st.columns([3, 2], vertical_alignment="center")
with status_col:
    sync_status = st.session_state.get("sync_status", "idle")
    if sync_status == "synced":
        badge = f":green-badge[:material/cloud_done: {st.session_state.get('sync_message', 'Đã đồng bộ')}]"
    elif sync_status == "error":
        badge = f":red-badge[:material/cloud_off: Lỗi đồng bộ]"
    elif not is_gist_configured():
        badge = ":gray-badge[:material/computer: Local Mode]"
    else:
        badge = ":blue-badge[:material/cloud: Gist sẵn sàng]"
    st.markdown(f":material/person: **{display_name}** &nbsp; {badge}")

with action_col:
    btn_row = st.container(horizontal=True, horizontal_alignment="right")
    if is_gist_configured():
        if btn_row.button("Đồng bộ", icon=":material/sync:", key="topbar_sync", width="content"):
            with st.spinner("Đang đồng bộ..."):
                ok, msg = sync_profile_now()
            if ok:
                st.toast(f"Đã đồng bộ lên Gist lúc {msg}", icon=":material/cloud_done:")
            st.rerun()
    if btn_row.button("Đăng xuất", icon=":material/logout:", key="topbar_logout", width="content"):
        st.session_state["authenticated"] = False
        st.session_state["username"] = ""
        st.session_state["profile"] = {}
        st.rerun()

# Multi-page navigation (top nav — clean on Laptop & iPhone 15)
page = st.navigation(
    [
        st.Page("app_pages/home.py", title="Trang chủ", icon=":material/home:"),
        st.Page("app_pages/study_guide.py", title="Tài liệu ôn tập", icon=":material/menu_book:"),
        st.Page("app_pages/quiz.py", title="Luyện Quiz", icon=":material/quiz:"),
        st.Page("app_pages/sync_settings.py", title="Đồng bộ & Cài đặt", icon=":material/sync:"),
    ],
    position="top",
)

st.title(page.title, icon=page.icon)
page.run()
