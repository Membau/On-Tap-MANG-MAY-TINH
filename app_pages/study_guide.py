from __future__ import annotations

import streamlit as st

from src.data_loader import (
    load_chapter_markdown,
    load_chapters_index,
    parse_chapter_sections,
)
from src.ui_helpers import ensure_profile_shape, render_section_checkbox

profile = ensure_profile_shape(st.session_state["profile"])
chapters_index = load_chapters_index()

if not chapters_index:
    st.warning("Chưa tìm thấy dữ liệu tài liệu ôn tập trong `content/chapters/index.json`.")
    st.stop()

chapter_options = {ch["id"]: f"Chương {ch['number']}: {ch['title']}" for ch in chapters_index}
selected_id = st.selectbox(
    "Chọn chương cần ôn tập",
    options=list(chapter_options.keys()),
    format_func=lambda cid: chapter_options[cid],
    key="study_selected_chapter",
)

selected_ch = next(ch for ch in chapters_index if ch["id"] == selected_id)
md_text = load_chapter_markdown(selected_ch["file"])
sections = parse_chapter_sections(md_text)

# Chapter progress bar
done_set = set(profile.get("study_done", {}).get(selected_id, []))
done_count = sum(1 for s in sections if s["id"] in done_set)
total_count = len(sections)

meta_col, search_col = st.columns([3, 2], vertical_alignment="center")
with meta_col:
    st.caption(selected_ch.get("subtitle", ""))
    st.progress(
        done_count / total_count if total_count else 0.0,
        text=f"Tiến độ chương: {done_count}/{total_count} mục đã ôn xong",
    )
with search_col:
    keyword = st.text_input(
        "Tìm nhanh từ khóa / công thức trong chương",
        placeholder="VD: TCP, RTT, Dijkstra, CIDR, NAT, CRC...",
        key="study_search_kw",
    ).strip().lower()

if keyword:
    filtered_sections = [
        s for s in sections if keyword in s["title"].lower() or keyword in s["content"].lower()
    ]
    st.caption(f"Tìm thấy **{len(filtered_sections)}/{len(sections)}** mục khớp từ khóa `{keyword}`.")
else:
    filtered_sections = sections

if not filtered_sections:
    st.info("Không tìm thấy mục nào khớp từ khóa. Thử tìm bằng thuật ngữ tiếng Anh hoặc xóa bộ lọc.")
else:
    for sec in filtered_sections:
        with st.container(border=True):
            st.markdown(f"## {sec['title']}")
            st.markdown(sec["content"])
            st.divider()
            render_section_checkbox(selected_id, sec["id"], sec["title"])
