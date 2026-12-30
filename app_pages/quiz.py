from __future__ import annotations

import math

import streamlit as st

from src.data_loader import get_chapter_list, get_exam_list, get_topic_list, load_quiz_bank
from src.ui_helpers import ensure_profile_shape, render_question_card

profile = ensure_profile_shape(st.session_state["profile"])
all_questions = load_quiz_bank()

if not all_questions:
    st.warning("Chưa tìm thấy ngân hàng câu hỏi trong `data/quiz_bank.json`.")
    st.stop()

# Mode & Layout selector
ctrl_col1, ctrl_col2 = st.columns([3, 2], vertical_alignment="center")
with ctrl_col1:
    quiz_mode = st.segmented_control(
        "Chế độ luyện tập",
        options=["Theo Chương", "Theo Dạng bài", "Theo Đề gốc", "Câu sai & Bookmark"],
        default="Theo Chương",
        key="quiz_mode",
        width="stretch",
    )
with ctrl_col2:
    view_mode = st.segmented_control(
        "Kiểu hiển thị",
        options=["Focus (1 câu)", "Danh sách (10 câu)"],
        default="Focus (1 câu)",
        key="quiz_view_mode",
        width="stretch",
    )

if not quiz_mode:
    quiz_mode = "Theo Chương"
if not view_mode:
    view_mode = "Focus (1 câu)"

# Build filtered question pool
filtered: list[dict] = []
pool_label = ""
quiz_answers = profile.get("quiz_answers", {})
wrong_ids = set(profile.get("wrong_ids", []))
wrong_streaks = profile.get("wrong_streaks", {})
bookmark_ids = set(profile.get("bookmarks", []))
is_review_mode = quiz_mode == "Câu sai & Bookmark"
review_answers = st.session_state.get("review_session_answers", {})

if quiz_mode == "Theo Chương":
    ch_list = get_chapter_list(all_questions)
    ch_map = {num: name for num, name in ch_list}
    f_col1, f_col2 = st.columns([3, 2])
    with f_col1:
        sel_ch = st.selectbox(
            "Chọn chương",
            options=[num for num, _ in ch_list],
            format_func=lambda n: ch_map.get(n, f"Chương {n}"),
            key="quiz_sel_ch",
        )
    with f_col2:
        status_filter = st.selectbox(
            "Lọc trạng thái",
            options=["Tất cả", "Chưa làm", "Làm sai", "Đã làm đúng"],
            key="quiz_ch_status_filter",
        )
    base = [q for q in all_questions if int(q.get("chapter", 0)) == sel_ch]
    if status_filter == "Chưa làm":
        filtered = [q for q in base if q["id"] not in quiz_answers]
    elif status_filter == "Làm sai":
        filtered = [q for q in base if q["id"] in wrong_ids]
    elif status_filter == "Đã làm đúng":
        filtered = [q for q in base if quiz_answers.get(q["id"], {}).get("is_correct") is True]
    else:
        filtered = base
    pool_label = f"ch_{sel_ch}_{status_filter}"

elif quiz_mode == "Theo Dạng bài":
    topic_list = get_topic_list(all_questions)
    if not topic_list:
        filtered = []
        pool_label = "topic_empty"
    else:
        topic_counts = dict(topic_list)
        f_col1, f_col2 = st.columns([3, 2])
        with f_col1:
            sel_topic = st.selectbox(
                "Chọn dạng bài",
                options=[t for t, _ in topic_list],
                format_func=lambda t: f"{t} ({topic_counts[t]} câu)",
                key="quiz_sel_topic",
            )
        with f_col2:
            status_filter = st.selectbox(
                "Lọc trạng thái",
                options=["Tất cả", "Chưa làm", "Làm sai", "Đã làm đúng"],
                key="quiz_topic_status_filter",
            )
        base = [q for q in all_questions if str(q.get("topic") or "").strip() == sel_topic]
        if status_filter == "Chưa làm":
            filtered = [q for q in base if q["id"] not in quiz_answers]
        elif status_filter == "Làm sai":
            filtered = [q for q in base if q["id"] in wrong_ids]
        elif status_filter == "Đã làm đúng":
            filtered = [q for q in base if quiz_answers.get(q["id"], {}).get("is_correct") is True]
        else:
            filtered = base
        pool_label = f"topic_{sel_topic}_{status_filter}"

elif quiz_mode == "Theo Đề gốc":
    exams = get_exam_list(all_questions)
    exam_counts = {e: sum(1 for q in all_questions if e in q.get("source_exams", [])) for e in exams}
    sel_exam = st.selectbox(
        "Chọn đề thi gốc",
        options=exams,
        format_func=lambda e: f"{e} ({exam_counts[e]} câu)",
        key="quiz_sel_exam",
    )
    filtered = [q for q in all_questions if sel_exam in q.get("source_exams", [])]
    pool_label = f"exam_{sel_exam}"

else:  # Câu sai & Bookmark
    rv_col1, rv_col2 = st.columns([3, 2], vertical_alignment="center")
    with rv_col1:
        review_filter = st.segmented_control(
            "Lọc danh sách ôn lại",
            options=["Cả hai", "Chỉ câu làm sai", "Chỉ câu đánh dấu sao"],
            default="Cả hai",
            key="quiz_review_filter",
        )
    with rv_col2:
        if st.button(
            "Bắt đầu vòng ôn mới",
            icon=":material/restart_alt:",
            key="btn_new_review_round",
            width="stretch",
        ):
            st.session_state["review_session_answers"] = {}
            st.session_state["wrong_streak_events"] = {}
            st.session_state["quiz_focus_idx"] = 0
            st.session_state["quiz_list_page"] = 1
            st.rerun()
    st.caption(
        "Chế độ ôn tập ẩn đáp án sẵn để bạn tự làm lại (không ảnh hưởng thống kê Trang chủ). "
        "Câu sai chỉ được xóa khỏi danh sách sau khi làm đúng **2 lần liên tục**."
    )
    if not review_filter:
        review_filter = "Cả hai"
    if review_filter == "Chỉ câu làm sai":
        filtered = [q for q in all_questions if q["id"] in wrong_ids]
    elif review_filter == "Chỉ câu đánh dấu sao":
        filtered = [q for q in all_questions if q["id"] in bookmark_ids]
    else:
        target_ids = wrong_ids | bookmark_ids
        filtered = [q for q in all_questions if q["id"] in target_ids]
    pool_label = f"review_{review_filter}"

# Optional quick search inside current pool
search_q = st.text_input(
    "Tìm nhanh nội dung câu hỏi (tùy chọn)",
    placeholder="Nhập từ khóa như RTT, ARP, OSPF, DHCP, subnet...",
    key="quiz_search_kw",
).strip().lower()
if search_q:
    filtered = [
        q
        for q in filtered
        if search_q in q.get("question_vi", "").lower()
        or search_q in q.get("explanation", "").lower()
        or any(search_q in str(v).lower() for v in q.get("options", {}).values())
    ]
    pool_label += f"_kw_{search_q}"

# Stats bar for current pool
total_pool = len(filtered)
if total_pool == 0:
    st.info("Không có câu hỏi nào phù hợp với bộ lọc hiện tại.", icon=":material/info:")
    st.stop()

if is_review_mode:
    done_in_pool = sum(1 for q in filtered if q["id"] in review_answers)
    correct_in_pool = sum(1 for q in filtered if review_answers.get(q["id"], {}).get("is_correct") is True)
    streak_one_cnt = sum(
        1 for q in filtered if q["id"] in wrong_ids and int(wrong_streaks.get(q["id"], 0)) == 1
    )
    st.progress(
        done_in_pool / total_pool,
        text=f"Vòng ôn này: {done_in_pool}/{total_pool} câu · Đúng {correct_in_pool} · Đang ở mốc 1/2: {streak_one_cnt} câu",
    )
else:
    done_in_pool = sum(1 for q in filtered if q["id"] in quiz_answers)
    correct_in_pool = sum(1 for q in filtered if quiz_answers.get(q["id"], {}).get("is_correct") is True)
    st.progress(
        done_in_pool / total_pool,
        text=f"Đang hiển thị {total_pool} câu · Đã làm {done_in_pool}/{total_pool} · Đúng {correct_in_pool} câu",
    )

# Reset cursor when pool changes
if st.session_state.get("quiz_last_pool") != pool_label:
    st.session_state["quiz_last_pool"] = pool_label
    st.session_state["quiz_focus_idx"] = 0
    st.session_state["quiz_list_page"] = 1

if view_mode == "Focus (1 câu)":
    idx = int(st.session_state.get("quiz_focus_idx", 0))
    idx = max(0, min(idx, total_pool - 1))
    st.session_state["quiz_focus_idx"] = idx

    # Prev / Next navigation bar
    nav_cols = st.columns([1, 2, 1], vertical_alignment="center")
    with nav_cols[0]:
        if st.button(
            "Câu trước",
            icon=":material/arrow_back:",
            disabled=(idx <= 0),
            key="focus_prev_top",
            width="stretch",
        ):
            st.session_state["quiz_focus_idx"] = idx - 1
            st.rerun()
    with nav_cols[1]:
        st.markdown(f"<div style='text-align:center;font-weight:600;'>Câu {idx + 1} / {total_pool}</div>", unsafe_allow_html=True)
    with nav_cols[2]:
        if st.button(
            "Câu sau",
            icon=":material/arrow_forward:",
            disabled=(idx >= total_pool - 1),
            key="focus_next_top",
            width="stretch",
        ):
            st.session_state["quiz_focus_idx"] = idx + 1
            st.rerun()

    # Render current question inside @st.fragment
    render_question_card(filtered[idx], key_prefix="focus", display_index=idx + 1, review_mode=is_review_mode)

    # Bottom Prev / Next for one-handed iPhone 15 use
    nav_cols_b = st.columns([1, 1])
    with nav_cols_b[0]:
        if st.button(
            "Câu trước",
            icon=":material/arrow_back:",
            disabled=(idx <= 0),
            key="focus_prev_bot",
            width="stretch",
        ):
            st.session_state["quiz_focus_idx"] = idx - 1
            st.rerun()
    with nav_cols_b[1]:
        if st.button(
            "Câu sau",
            icon=":material/arrow_forward:",
            disabled=(idx >= total_pool - 1),
            key="focus_next_bot",
            width="stretch",
        ):
            st.session_state["quiz_focus_idx"] = idx + 1
            st.rerun()

    # Collapsible quick jump grid
    with st.expander("Bảng nhảy câu nhanh (xanh: đúng · đỏ: sai · ★: bookmark)", expanded=False):
        cols_per_row = 8
        for row_start in range(0, total_pool, cols_per_row):
            row_items = filtered[row_start : row_start + cols_per_row]
            grid_cols = st.columns(cols_per_row)
            for offset, rq in enumerate(row_items):
                q_num = row_start + offset
                rid = rq["id"]
                star = "★" if rid in bookmark_ids else ""
                ans_source = review_answers if is_review_mode else quiz_answers
                if rid in ans_source:
                    mark = "✓" if ans_source[rid].get("is_correct") else "✗"
                else:
                    mark = ""
                label = f"{q_num + 1}{mark}{star}"
                btn_type = "primary" if q_num == idx else "secondary"
                if grid_cols[offset].button(label, key=f"jump_{pool_label}_{q_num}", type=btn_type, width="stretch"):
                    st.session_state["quiz_focus_idx"] = q_num
                    st.rerun()

else:
    # Paginated list view: 10 questions per page, each isolated in @st.fragment
    per_page = 10
    total_pages = math.ceil(total_pool / per_page)
    cur_page = int(st.session_state.get("quiz_list_page", 1))
    cur_page = max(1, min(cur_page, total_pages))

    pg_cols = st.columns([1, 2, 1], vertical_alignment="center")
    with pg_cols[0]:
        if st.button("Trang trước", icon=":material/chevron_left:", disabled=(cur_page <= 1), key="pg_prev", width="stretch"):
            st.session_state["quiz_list_page"] = cur_page - 1
            st.rerun()
    with pg_cols[1]:
        st.markdown(f"<div style='text-align:center;font-weight:600;'>Trang {cur_page} / {total_pages}</div>", unsafe_allow_html=True)
    with pg_cols[2]:
        if st.button("Trang sau", icon=":material/chevron_right:", disabled=(cur_page >= total_pages), key="pg_next", width="stretch"):
            st.session_state["quiz_list_page"] = cur_page + 1
            st.rerun()

    start_i = (cur_page - 1) * per_page
    end_i = min(start_i + per_page, total_pool)
    for abs_idx in range(start_i, end_i):
        render_question_card(
            filtered[abs_idx],
            key_prefix=f"list_p{cur_page}_{abs_idx}",
            display_index=abs_idx + 1,
            review_mode=is_review_mode,
        )
