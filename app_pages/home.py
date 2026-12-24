from __future__ import annotations

import streamlit as st

from src.data_loader import (
    count_study_progress,
    get_chapter_list,
    load_chapters_index,
    load_quiz_bank,
)
from src.ui_helpers import ensure_profile_shape

profile = ensure_profile_shape(st.session_state["profile"])
chapters_index = load_chapters_index()
questions = load_quiz_bank()

st.markdown(
    "Chào mừng đến với không gian ôn thi **Mạng Máy Tính (CO3093 - ĐH Bách Khoa TPHCM)**. "
    "Tiến độ đọc tài liệu và làm Quiz được tự động lưu khi bạn thao tác."
)

# Compute KPIs
study_done_cnt, study_total_cnt = count_study_progress(profile, chapters_index)
quiz_answers: dict = profile.get("quiz_answers", {})
valid_ids = {q["id"] for q in questions}
answered_entries = {qid: v for qid, v in quiz_answers.items() if qid in valid_ids and isinstance(v, dict)}
answered_cnt = len(answered_entries)
correct_cnt = sum(1 for v in answered_entries.values() if v.get("is_correct"))
accuracy = (correct_cnt / answered_cnt * 100.0) if answered_cnt else 0.0
wrong_cnt = len([qid for qid in profile.get("wrong_ids", []) if qid in valid_ids])
bookmark_cnt = len([qid for qid in profile.get("bookmarks", []) if qid in valid_ids])

kpi_cols = st.columns(4)
with kpi_cols[0]:
    pct_study = int(study_done_cnt / study_total_cnt * 100) if study_total_cnt else 0
    st.metric(
        "Tiến độ lý thuyết",
        f"{study_done_cnt}/{study_total_cnt} mục",
        delta=f"{pct_study}% hoàn thành",
        border=True,
    )
with kpi_cols[1]:
    st.metric(
        "Quiz đã làm",
        f"{answered_cnt}/{len(questions)} câu",
        delta=f"{int(answered_cnt / len(questions) * 100) if questions else 0}% ngân hàng",
        border=True,
    )
with kpi_cols[2]:
    st.metric(
        "Độ chính xác",
        f"{accuracy:.1f}%",
        delta=f"{correct_cnt} câu đúng",
        border=True,
    )
with kpi_cols[3]:
    st.metric(
        "Cần ôn lại",
        f"{wrong_cnt} sai · {bookmark_cnt} sao",
        delta="Đồng bộ Gist" if st.session_state.get("sync_status") == "synced" else "Chế độ Local",
        border=True,
    )

st.divider()

# Per-chapter progress overview
left_col, right_col = st.columns(2)

with left_col:
    st.subheader(":material/menu_book: Tiến độ tài liệu ôn tập")
    if not chapters_index:
        st.info("Chưa có dữ liệu chương lý thuyết.")
    else:
        for ch in chapters_index:
            ch_id = ch["id"]
            secs = ch.get("sections", [])
            done_set = set(profile.get("study_done", {}).get(ch_id, []))
            done_n = sum(1 for s in secs if s["id"] in done_set)
            total_n = max(len(secs), 1)
            ratio = done_n / total_n
            st.markdown(f"**Chương {ch['number']}: {ch['title']}** ({done_n}/{len(secs)} mục)")
            st.progress(ratio)

with right_col:
    st.subheader(":material/quiz: Tiến độ Quiz theo chương")
    ch_list = get_chapter_list(questions)
    if not ch_list:
        st.info("Chưa có dữ liệu câu hỏi Quiz.")
    else:
        for ch_num, ch_name in ch_list:
            ch_qs = [q for q in questions if int(q.get("chapter", 0)) == ch_num]
            ch_done = [q for q in ch_qs if q["id"] in answered_entries]
            ch_correct = sum(1 for q in ch_done if answered_entries[q["id"]].get("is_correct"))
            ratio = len(ch_done) / len(ch_qs) if ch_qs else 0.0
            acc_txt = f"{ch_correct}/{len(ch_done)} đúng" if ch_done else "Chưa làm"
            st.markdown(f"**{ch_name}** — {len(ch_done)}/{len(ch_qs)} câu ({acc_txt})")
            st.progress(ratio)

st.divider()
st.subheader(":material/tips_and_updates: Gợi ý ôn thi nhanh")
st.markdown(
    """
- **Mới bắt đầu?** Vào mục **Tài liệu ôn tập** để đọc chi tiết từ Chương 1 → Chương 7 (tích vào *Đã ôn xong* từng mục để theo dõi).
- **Luyện đề:** Vào mục **Luyện Quiz** — chọn **Focus Mode (1 câu/lần)** để làm mượt trên iPhone 15 không bị giật/reload trang.
- **Tối ưu điểm số:** Trước ngày thi, lọc mục **Câu sai & Bookmark** để cày lại các câu bẫy và câu hay nhầm!
"""
)
