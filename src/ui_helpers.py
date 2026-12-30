from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import streamlit as st

from src.gist_sync import is_gist_configured, save_user_profile

BASE_DIR = Path(__file__).resolve().parent.parent
WRONG_CLEAR_STREAK = 2


def inject_mobile_css() -> None:
    """Apply minimal targeted CSS to prevent iPhone 15 pull-to-refresh and improve touch targets."""
    st.html(
        """
        <style>
        /* Chặn thao tác vuốt xuống làm tải lại trang (pull-to-refresh) trên Safari iPhone 15 */
        html,
        body,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        .main,
        section.main {
            overscroll-behavior-y: none !important;
            -webkit-overflow-scrolling: touch;
        }

        /* Vùng bấm tối thiểu 44px cho ngón tay trên điện thoại */
        button[kind="primary"],
        button[kind="secondary"],
        button[kind="tertiary"] {
            min-height: 44px !important;
        }

        [data-testid="stRadio"] label {
            min-height: 44px;
            display: flex;
            align-items: center;
            padding: 8px 12px;
            border: 1px solid #E2E8F0;
            border-radius: 10px;
            margin-bottom: 8px;
            background-color: #FFFFFF;
            transition: background-color 0.15s ease, border-color 0.15s ease;
        }

        [data-testid="stRadio"] label:hover {
            background-color: #F4F7FB;
            border-color: #005BAC;
        }

        /* Tối ưu padding trên màn hình điện thoại nhỏ */
        @media (max-width: 640px) {
            [data-testid="stMainBlockContainer"] {
                padding-left: 0.9rem !important;
                padding-right: 0.9rem !important;
                padding-top: 1.1rem !important;
                padding-bottom: 3rem !important;
            }
            h1 {
                font-size: 1.55rem !important;
            }
            h2 {
                font-size: 1.25rem !important;
            }
        }

        /* Thanh cuộn ngang gọn cho bảng Markdown trên mobile */
        [data-testid="stMarkdownContainer"] table {
            display: block;
            overflow-x: auto;
            white-space: nowrap;
            -webkit-overflow-scrolling: touch;
        }
        </style>
        """
    )


def ensure_profile_shape(profile: dict[str, Any]) -> dict[str, Any]:
    profile.setdefault("display_name", "")
    profile.setdefault("study_done", {})
    profile.setdefault("quiz_answers", {})
    profile.setdefault("bookmarks", [])
    profile.setdefault("wrong_ids", [])
    profile.setdefault("wrong_streaks", {})
    return profile


def sync_profile_now(force_silent: bool = False) -> tuple[bool, str]:
    """Push current user's profile to GitHub Secret Gist and update sync status."""
    username = st.session_state.get("username", "")
    profile = st.session_state.get("profile")
    if not username or not isinstance(profile, dict):
        return False, "Chưa đăng nhập."

    if not is_gist_configured():
        st.session_state["sync_status"] = "local"
        st.session_state["sync_message"] = "Chế độ Local (chưa cấu hình Gist Secrets)"
        return False, st.session_state["sync_message"]

    ok, msg = save_user_profile(username, profile)
    if ok:
        st.session_state["sync_status"] = "synced"
        st.session_state["last_synced"] = msg
        st.session_state["sync_message"] = f"Đã đồng bộ lúc {msg}"
    else:
        st.session_state["sync_status"] = "error"
        st.session_state["sync_message"] = f"Lỗi đồng bộ: {msg}"
        if not force_silent:
            st.toast(st.session_state["sync_message"], icon=":material/cloud_off:")
    return ok, msg


def record_quiz_answer(
    q: dict[str, Any],
    selected: str,
    review_mode: bool = False,
    session_key: str | None = None,
) -> None:
    """Save answer in profile, update wrong_ids/wrong_streaks (2 consecutive correct clears), and auto-sync to Gist."""
    profile = ensure_profile_shape(st.session_state["profile"])
    qid = q["id"]
    correct = str(q["correct_answer"]).strip().upper()
    sel = selected.strip().upper()
    is_correct = sel == correct

    profile["quiz_answers"][qid] = {
        "selected": sel,
        "is_correct": is_correct,
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
    }

    wrong_ids: list[str] = profile["wrong_ids"]
    wrong_streaks: dict[str, int] = profile["wrong_streaks"]
    was_in_wrong = qid in wrong_ids
    cleared_wrong = False

    if is_correct:
        if was_in_wrong:
            new_streak = int(wrong_streaks.get(qid, 0)) + 1
            if new_streak >= WRONG_CLEAR_STREAK:
                wrong_ids.remove(qid)
                wrong_streaks.pop(qid, None)
                cleared_wrong = True
            else:
                wrong_streaks[qid] = new_streak
        else:
            wrong_streaks.pop(qid, None)
            new_streak = 0
    else:
        if qid not in wrong_ids:
            wrong_ids.append(qid)
        wrong_streaks[qid] = 0
        new_streak = 0

    st.session_state.setdefault("wrong_streak_events", {})[qid] = {
        "was_in_wrong": was_in_wrong,
        "streak_after": new_streak,
        "cleared_wrong": cleared_wrong,
        "is_correct": is_correct,
    }

    effective_session_key = session_key or ("review_session_answers" if review_mode else None)
    if effective_session_key:
        st.session_state.setdefault(effective_session_key, {})[qid] = {
            "selected": sel,
            "is_correct": is_correct,
        }

    sync_profile_now(force_silent=True)


def clear_quiz_answer(qid: str) -> None:
    profile = ensure_profile_shape(st.session_state["profile"])
    profile["quiz_answers"].pop(qid, None)
    st.session_state.get("wrong_streak_events", {}).pop(qid, None)
    sync_profile_now(force_silent=True)


def clear_session_answer(qid: str, session_key: str = "review_session_answers") -> None:
    """Clear only a temporary session answer (review or mock exam) without touching stats or streaks."""
    st.session_state.get(session_key, {}).pop(qid, None)
    st.session_state.get("wrong_streak_events", {}).pop(qid, None)


def clear_review_answer(qid: str) -> None:
    """Clear only the temporary review-session answer so the user can retry without touching stats or streaks."""
    clear_session_answer(qid, "review_session_answers")


def toggle_bookmark(qid: str) -> None:
    profile = ensure_profile_shape(st.session_state["profile"])
    bookmarks: list[str] = profile["bookmarks"]
    if qid in bookmarks:
        bookmarks.remove(qid)
    else:
        bookmarks.append(qid)
    sync_profile_now(force_silent=True)


@st.fragment
def render_question_card(
    q: dict[str, Any],
    key_prefix: str = "q",
    display_index: int | None = None,
    review_mode: bool = False,
    session_key: str | None = None,
) -> None:
    """Render a single question card inside @st.fragment for zero-jump iPhone 15 feedback."""
    profile = ensure_profile_shape(st.session_state["profile"])
    qid = q["id"]
    effective_session_key = session_key or ("review_session_answers" if review_mode else None)
    if effective_session_key:
        ans_entry = st.session_state.get(effective_session_key, {}).get(qid)
    else:
        ans_entry = profile["quiz_answers"].get(qid)
    selected_so_far = ans_entry.get("selected") if isinstance(ans_entry, dict) else None
    is_bookmarked = qid in profile["bookmarks"]
    in_wrong = qid in profile["wrong_ids"]
    streak = int(profile.get("wrong_streaks", {}).get(qid, 0))
    event = st.session_state.get("wrong_streak_events", {}).get(qid)
    options: dict[str, str] = q.get("options", {})
    option_keys = [k for k in ("A", "B", "C", "D", "E") if k in options and options[k]]
    correct_key = str(q.get("correct_answer", "")).strip().upper()
    answer_source = str(q.get("answer_source", "Giảng viên giải"))

    with st.container(border=True):
        # Header row
        head_cols = st.columns([5, 1], vertical_alignment="center")
        with head_cols[0]:
            label_num = f"Câu {display_index}" if display_index is not None else qid
            badge_src = (
                ":green-badge[:material/verified: Đáp án đề gốc]"
                if "đề gốc" in answer_source.lower()
                else ":blue-badge[:material/school: Giảng viên giải]"
            )
            topic = str(q.get("topic") or "").strip()
            topic_badge = f" :violet-badge[{topic}]" if topic else ""
            if in_wrong:
                streak_badge = f" :orange-badge[:material/replay: Ôn sai {streak}/{WRONG_CLEAR_STREAK}]"
            elif event and event.get("cleared_wrong"):
                streak_badge = f" :green-badge[:material/verified: Đã vượt qua {WRONG_CLEAR_STREAK}/{WRONG_CLEAR_STREAK}]"
            else:
                streak_badge = ""
            st.markdown(
                f"**{label_num}** · :gray-badge[Ch.{q.get('chapter', '?')}]{topic_badge} {badge_src}{streak_badge}"
            )
            exams = q.get("source_exams", [])
            if exams:
                st.caption(f":material/description: Nguồn: {', '.join(exams)}")
        with head_cols[1]:
            bm_icon = ":material/star:" if is_bookmarked else ":material/star_border:"
            bm_help = "Bỏ đánh dấu sao" if is_bookmarked else "Đánh dấu sao để ôn lại"
            if is_bookmarked:
                st.button(
                    "Đã lưu",
                    icon=bm_icon,
                    key=f"{key_prefix}_bm_{qid}",
                    help=bm_help,
                    type="primary",
                    width="stretch",
                    on_click=toggle_bookmark,
                    args=(qid,),
                )
            else:
                st.button(
                    "Lưu",
                    icon=bm_icon,
                    key=f"{key_prefix}_bm_{qid}",
                    help=bm_help,
                    type="secondary",
                    width="stretch",
                    on_click=toggle_bookmark,
                    args=(qid,),
                )

        st.markdown(q.get("question_vi", ""))

        # Optional diagram image
        img_rel = q.get("image")
        if img_rel:
            img_path = BASE_DIR / img_rel
            if img_path.exists():
                st.image(
                    str(img_path),
                    alt=f"Sơ đồ minh họa cho {qid}",
                    width="stretch",
                )

        # Options as touch-friendly vertical buttons (instant reveal via on_click inside @st.fragment)
        if selected_so_far is None:
            for opt_key in option_keys:
                opt_text = options[opt_key]
                st.button(
                    f"**{opt_key}.** {opt_text}",
                    key=f"{key_prefix}_opt_{qid}_{opt_key}",
                    width="stretch",
                    on_click=record_quiz_answer,
                    args=(q, opt_key, review_mode, effective_session_key),
                )
        else:
            # Show locked visual summary of choices with clear markers
            for opt_key in option_keys:
                opt_text = options[opt_key]
                if opt_key == correct_key:
                    st.success(f"**{opt_key}.** {opt_text}", icon=":material/check_circle:")
                elif opt_key == selected_so_far and opt_key != correct_key:
                    st.error(f"**{opt_key}.** {opt_text} *(Bạn chọn)*", icon=":material/cancel:")
                else:
                    st.container(border=True).markdown(f"**{opt_key}.** {opt_text}")

            # Result banner
            if selected_so_far == correct_key:
                st.success(
                    f"**Chính xác!** Đáp án đúng là **{correct_key}** ({answer_source}).",
                    icon=":material/task_alt:",
                )
            else:
                st.error(
                    f"**Chưa đúng!** Bạn chọn **{selected_so_far}**, đáp án đúng là **{correct_key}** ({answer_source}).",
                    icon=":material/error:",
                )

            # Wrong-question consecutive streak progress banner
            if event and event.get("cleared_wrong"):
                st.success(
                    f"Xuất sắc! Bạn đã làm đúng **{WRONG_CLEAR_STREAK}/{WRONG_CLEAR_STREAK} lần liên tục** — câu này đã được xóa khỏi danh sách câu sai.",
                    icon=":material/verified:",
                )
            elif in_wrong and selected_so_far == correct_key:
                remaining = max(0, WRONG_CLEAR_STREAK - streak)
                st.info(
                    f"Đúng lần **{streak}/{WRONG_CLEAR_STREAK}**! Cần làm đúng thêm **{remaining} lần liên tục** nữa để xóa khỏi danh sách câu sai.",
                    icon=":material/trending_up:",
                )
            elif in_wrong and selected_so_far != correct_key:
                st.warning(
                    f"Chuỗi đúng liên tục đã đặt lại về **0/{WRONG_CLEAR_STREAK}**. Cần làm đúng **{WRONG_CLEAR_STREAK} lần liên tục** để xóa khỏi danh sách câu sai.",
                    icon=":material/restart_alt:",
                )

            # Source key warning if applicable
            if q.get("key_warning"):
                st.warning(
                    f"**Lưu ý về đáp án đề gốc:** {q['key_warning']}",
                    icon=":material/warning:",
                )

            # Detailed per-option explanation
            with st.container(border=True):
                st.markdown(":material/psychology: **Giải thích chi tiết từng phương án**")
                st.markdown(q.get("explanation", "Đang cập nhật giải thích."))

            action_cols = st.columns([2, 3], vertical_alignment="center")
            with action_cols[0]:
                if effective_session_key:
                    retry_label = (
                        f"Ôn lại lần tiếp ({WRONG_CLEAR_STREAK}/{WRONG_CLEAR_STREAK})"
                        if review_mode and in_wrong and streak == 1
                        else "Thử lại câu này"
                    )
                    st.button(
                        retry_label,
                        icon=":material/refresh:",
                        key=f"{key_prefix}_retry_{qid}",
                        width="stretch",
                        on_click=clear_session_answer,
                        args=(qid, effective_session_key),
                    )
                else:
                    st.button(
                        "Làm lại câu này",
                        icon=":material/refresh:",
                        key=f"{key_prefix}_retry_{qid}",
                        width="stretch",
                        on_click=clear_quiz_answer,
                        args=(qid,),
                    )
            with action_cols[1]:
                sync_msg = st.session_state.get("sync_message", "")
                if sync_msg:
                    st.caption(f":material/cloud_done: {sync_msg}")


@st.fragment
def render_section_checkbox(chapter_id: str, section_id: str, section_title: str) -> None:
    """Fragment-isolated checkbox to mark a study guide section completed & auto-sync."""
    profile = ensure_profile_shape(st.session_state["profile"])
    study_done: dict[str, list[str]] = profile["study_done"]
    ch_list = study_done.setdefault(chapter_id, [])
    currently_done = section_id in ch_list

    new_val = st.checkbox(
        f"Đã ôn xong: {section_title}",
        value=currently_done,
        key=f"chk_study_{chapter_id}_{section_id}",
    )
    if new_val != currently_done:
        if new_val and section_id not in ch_list:
            ch_list.append(section_id)
        elif not new_val and section_id in ch_list:
            ch_list.remove(section_id)
        ok, msg = sync_profile_now(force_silent=True)
        if ok:
            st.caption(f":material/cloud_done: Đã lưu tiến độ lúc {msg}")
        elif not is_gist_configured():
            st.caption(":material/computer: Đã lưu tạm trên phiên làm việc Local")
        else:
            st.caption(f":material/cloud_off: {msg}")
