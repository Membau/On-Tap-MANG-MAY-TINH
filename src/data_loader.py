from __future__ import annotations

import json
import random
import re
from pathlib import Path
from typing import Any

import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
CHAPTERS_DIR = BASE_DIR / "content" / "chapters"
QUIZ_BANK_PATH = BASE_DIR / "data" / "quiz_bank.json"


@st.cache_data(ttl="1h")
def load_chapters_index() -> list[dict[str, Any]]:
    index_path = CHAPTERS_DIR / "index.json"
    if not index_path.exists():
        return []
    return json.loads(index_path.read_text(encoding="utf-8"))


@st.cache_data(ttl="1h")
def load_chapter_markdown(rel_file: str) -> str:
    full_path = CHAPTERS_DIR / rel_file
    if not full_path.exists():
        return ""
    return full_path.read_text(encoding="utf-8")


@st.cache_data(ttl="1h")
def parse_chapter_sections(md_text: str) -> list[dict[str, str]]:
    """Split a chapter Markdown document by top-level `## ` headings.

    Returns list of {"id": "sec_1", "title": "...", "content": "..."}.
    """
    if not md_text.strip():
        return []

    pattern = re.compile(r"^##\s+(.+)$", re.MULTILINE)
    matches = list(pattern.finditer(md_text))
    sections: list[dict[str, str]] = []

    if not matches:
        return [{"id": "sec_1", "title": "Nội dung chương", "content": md_text.strip()}]

    intro = md_text[: matches[0].start()].strip()
    if intro:
        # Remove single H1 header from intro if redundant
        intro_clean = re.sub(r"^#\s+.+\n*", "", intro).strip()
        if intro_clean:
            sections.append({"id": "sec_0", "title": "Tổng quan chương", "content": intro_clean})

    for idx, match in enumerate(matches, start=1):
        title = match.group(1).strip()
        start = match.end()
        end = matches[idx].start() if idx < len(matches) else len(md_text)
        body = md_text[start:end].strip()
        sections.append({"id": f"sec_{idx}", "title": title, "content": body})

    return sections


@st.cache_data(ttl="1h")
def load_quiz_bank() -> list[dict[str, Any]]:
    if not QUIZ_BANK_PATH.exists():
        return []
    data = json.loads(QUIZ_BANK_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        return []
    return data


@st.cache_data(ttl="1h")
def get_chapter_list(questions: list[dict[str, Any]]) -> list[tuple[int, str]]:
    seen: dict[int, str] = {}
    for q in questions:
        ch = int(q.get("chapter", 0))
        name = str(q.get("chapter_name", f"Chương {ch}"))
        if ch not in seen:
            seen[ch] = name
    return sorted(seen.items(), key=lambda x: x[0])


@st.cache_data(ttl="1h")
def get_exam_list(questions: list[dict[str, Any]]) -> list[str]:
    exams: set[str] = set()
    for q in questions:
        for exam in q.get("source_exams", []):
            exams.add(str(exam))
    return sorted(exams)


@st.cache_data(ttl="1h")
def get_topic_list(questions: list[dict[str, Any]]) -> list[tuple[str, int]]:
    counts: dict[str, int] = {}
    for q in questions:
        topic = str(q.get("topic") or "").strip()
        if topic:
            counts[topic] = counts.get(topic, 0) + 1
    return sorted(counts.items(), key=lambda x: x[0])


HCMUT_EXAM_MATRIX: dict[int, int] = {
    1: 7,
    2: 7,
    3: 15,
    4: 15,
    5: 11,
    6: 1,
    7: 4,
}


def generate_hcmut_mock_exam(questions: list[dict[str, Any]], seed: int | None = None) -> list[str]:
    """Sample a 60-question mock exam matching the HCMUT CO3093 final exam matrix.

    Draws strictly from original HCMUT exam questions (excludes 'Bộ 100 câu Chuyên đề').
    """
    rng = random.Random(seed)
    by_chapter: dict[int, list[str]] = {}
    for q in questions:
        if q.get("source_group") == "Bộ 100 câu Chuyên đề":
            continue
        ch = int(q.get("chapter", 0))
        by_chapter.setdefault(ch, []).append(str(q["id"]))

    selected_ids: list[str] = []
    for ch, target_cnt in HCMUT_EXAM_MATRIX.items():
        pool = by_chapter.get(ch, [])
        if pool:
            selected_ids.extend(rng.sample(pool, min(target_cnt, len(pool))))

    rng.shuffle(selected_ids)
    return selected_ids


def count_study_progress(profile: dict[str, Any], chapters_index: list[dict[str, Any]]) -> tuple[int, int]:
    """Return (done_sections, total_sections) across all chapters."""
    study_done = profile.get("study_done", {})
    total = 0
    done = 0
    for ch in chapters_index:
        ch_id = ch["id"]
        sec_ids = [s["id"] for s in ch.get("sections", [])]
        total += len(sec_ids)
        done_set = set(study_done.get(ch_id, []))
        done += sum(1 for sid in sec_ids if sid in done_set)
    return done, total
