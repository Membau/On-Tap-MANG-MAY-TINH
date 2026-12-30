from __future__ import annotations

import hashlib
import json
import secrets
from datetime import datetime, timezone
from typing import Any

import requests
import streamlit as st

GIST_FILENAME = "mmt_progress.json"
GITHUB_API_BASE = "https://api.github.com"


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def _local_clock_str() -> str:
    return datetime.now().strftime("%H:%M:%S")


def _get_secret(key: str) -> str:
    try:
        val = st.secrets.get(key, "")
        return str(val).strip()
    except Exception:
        return ""


def get_gist_credentials() -> tuple[str, str]:
    """Return (github_token, gist_id) from st.secrets, or empty strings if unset."""
    return _get_secret("GITHUB_TOKEN"), _get_secret("GIST_ID")


def is_gist_configured() -> bool:
    """Return True when both GITHUB_TOKEN and GIST_ID look configured."""
    token, gist_id = get_gist_credentials()
    if not token or not gist_id:
        return False
    if "your_token" in token.lower() or "your_secret_gist_id" in gist_id.lower():
        return False
    return True


def normalize_username(username: str) -> str:
    return " ".join(username.strip().lower().split())


def hash_pin(pin: str, salt: str) -> str:
    payload = f"{salt}:{pin}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def empty_user_profile(display_name: str, pin: str) -> dict[str, Any]:
    salt = secrets.token_hex(16)
    return {
        "display_name": display_name.strip(),
        "salt": salt,
        "pin_hash": hash_pin(pin, salt),
        "updated_at": _utc_now_iso(),
        "study_done": {},
        "quiz_answers": {},
        "bookmarks": [],
        "wrong_ids": [],
        "wrong_streaks": {},
    }


def _headers(token: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def fetch_all_profiles(token: str | None = None, gist_id: str | None = None) -> tuple[bool, dict[str, Any], str]:
    """Fetch full users dict from GitHub Secret Gist.

    Returns (ok, data_dict, error_message).
    data_dict always has shape {"users": {...}}.
    """
    if token is None or gist_id is None:
        token, gist_id = get_gist_credentials()
    if not token or not gist_id:
        return False, {"users": {}}, "Chưa cấu hình GITHUB_TOKEN / GIST_ID."

    url = f"{GITHUB_API_BASE}/gists/{gist_id}"
    try:
        resp = requests.get(url, headers=_headers(token), timeout=10)
    except requests.RequestException as exc:
        return False, {"users": {}}, f"Lỗi kết nối GitHub API: {exc}"

    if resp.status_code != 200:
        return False, {"users": {}}, f"GitHub API trả về HTTP {resp.status_code}: {resp.text[:200]}"

    try:
        payload = resp.json()
        files = payload.get("files", {})
        if GIST_FILENAME not in files:
            return True, {"users": {}}, ""
        file_obj = files[GIST_FILENAME]
        raw = file_obj.get("content", "")
        if file_obj.get("truncated") and file_obj.get("raw_url"):
            raw_resp = requests.get(file_obj["raw_url"], headers=_headers(token), timeout=10)
            if raw_resp.status_code == 200:
                raw = raw_resp.text
        parsed = json.loads(raw) if raw.strip() else {"users": {}}
        if not isinstance(parsed, dict) or not isinstance(parsed.get("users"), dict):
            return True, {"users": {}}, ""
        return True, parsed, ""
    except (ValueError, KeyError, requests.RequestException) as exc:
        return False, {"users": {}}, f"Không đọc được dữ liệu Gist: {exc}"


def _patch_all_profiles(
    data: dict[str, Any],
    token: str | None = None,
    gist_id: str | None = None,
) -> tuple[bool, str]:
    if token is None or gist_id is None:
        token, gist_id = get_gist_credentials()
    if not token or not gist_id:
        return False, "Chưa cấu hình GITHUB_TOKEN / GIST_ID."

    url = f"{GITHUB_API_BASE}/gists/{gist_id}"
    body = {
        "files": {
            GIST_FILENAME: {
                "content": json.dumps(data, ensure_ascii=False, indent=2),
            }
        }
    }
    try:
        resp = requests.patch(url, headers=_headers(token), json=body, timeout=12)
    except requests.RequestException as exc:
        return False, f"Lỗi mạng khi lưu Gist: {exc}"

    if resp.status_code != 200:
        return False, f"Lưu Gist thất bại (HTTP {resp.status_code}): {resp.text[:200]}"
    return True, _local_clock_str()


def authenticate_or_register(
    username: str,
    pin: str,
    token: str | None = None,
    gist_id: str | None = None,
) -> tuple[bool, str, dict[str, Any]]:
    """Authenticate an existing user or register a new user.

    Returns (ok, message, profile_dict).
    If Gist is not configured, falls back cleanly to a local session profile.
    """
    norm_user = normalize_username(username)
    if not norm_user:
        return False, "Vui lòng nhập tên đăng nhập.", {}
    if len(pin.strip()) < 4:
        return False, "Mã PIN phải có ít nhất 4 ký tự.", {}
    clean_pin = pin.strip()

    configured = bool(token and gist_id) or is_gist_configured()
    if not configured:
        local_profile = empty_user_profile(username, clean_pin)
        return True, "local_mode", local_profile

    ok, data, err = fetch_all_profiles(token=token, gist_id=gist_id)
    if not ok:
        return False, err, {}

    users = data.setdefault("users", {})
    if norm_user in users:
        existing = users[norm_user]
        salt = existing.get("salt", "")
        expected_hash = existing.get("pin_hash", "")
        if hash_pin(clean_pin, salt) != expected_hash:
            return False, "Sai mã PIN cho tên đăng nhập này.", {}
        # Ensure all keys exist for older profiles
        existing.setdefault("display_name", username.strip())
        existing.setdefault("study_done", {})
        existing.setdefault("quiz_answers", {})
        existing.setdefault("bookmarks", [])
        existing.setdefault("wrong_ids", [])
        existing.setdefault("wrong_streaks", {})
        return True, "Đã đăng nhập và đồng bộ từ GitHub Gist!", existing

    new_profile = empty_user_profile(username, clean_pin)
    users[norm_user] = new_profile
    saved, save_msg = _patch_all_profiles(data, token=token, gist_id=gist_id)
    if not saved:
        return False, f"Không thể tạo hồ sơ trên Gist: {save_msg}", {}
    return True, f"Đã tạo hồ sơ mới và lưu lên GitHub Gist ({save_msg}).", new_profile


def save_user_profile(
    username: str,
    profile: dict[str, Any],
    token: str | None = None,
    gist_id: str | None = None,
) -> tuple[bool, str]:
    """Safely merge only this user's profile into the Gist so other users are untouched."""
    norm_user = normalize_username(username)
    if not norm_user:
        return False, "Tên đăng nhập không hợp lệ."

    configured = bool(token and gist_id) or is_gist_configured()
    if not configured:
        return False, "Chế độ Local (chưa cấu hình GitHub Gist)."

    ok, data, err = fetch_all_profiles(token=token, gist_id=gist_id)
    if not ok:
        return False, err

    profile_copy = dict(profile)
    profile_copy["updated_at"] = _utc_now_iso()
    data.setdefault("users", {})[norm_user] = profile_copy
    return _patch_all_profiles(data, token=token, gist_id=gist_id)


def reload_user_profile(
    username: str,
    token: str | None = None,
    gist_id: str | None = None,
) -> tuple[bool, dict[str, Any], str]:
    """Fetch the latest version of a single user's profile from GitHub Gist."""
    norm_user = normalize_username(username)
    ok, data, err = fetch_all_profiles(token=token, gist_id=gist_id)
    if not ok:
        return False, {}, err
    profile = data.get("users", {}).get(norm_user)
    if not profile:
        return False, {}, "Không tìm thấy hồ sơ trên Gist."
    profile.setdefault("study_done", {})
    profile.setdefault("quiz_answers", {})
    profile.setdefault("bookmarks", [])
    profile.setdefault("wrong_ids", [])
    profile.setdefault("wrong_streaks", {})
    return True, profile, _local_clock_str()


def export_profile_json(profile: dict[str, Any]) -> str:
    """Export study & quiz progress (excluding salt/pin_hash) to portable JSON string."""
    exportable = {
        "display_name": profile.get("display_name", ""),
        "exported_at": _utc_now_iso(),
        "study_done": profile.get("study_done", {}),
        "quiz_answers": profile.get("quiz_answers", {}),
        "bookmarks": profile.get("bookmarks", []),
        "wrong_ids": profile.get("wrong_ids", []),
        "wrong_streaks": profile.get("wrong_streaks", {}),
    }
    return json.dumps(exportable, ensure_ascii=False, indent=2)


def import_profile_json(raw: str) -> dict[str, Any]:
    """Parse an exported progress JSON string and validate expected keys."""
    parsed = json.loads(raw)
    if not isinstance(parsed, dict):
        raise ValueError("File JSON không hợp lệ.")
    study_done = parsed.get("study_done", {})
    quiz_answers = parsed.get("quiz_answers", {})
    bookmarks = parsed.get("bookmarks", [])
    wrong_ids = parsed.get("wrong_ids", [])
    wrong_streaks = parsed.get("wrong_streaks", {})
    if not isinstance(study_done, dict) or not isinstance(quiz_answers, dict):
        raise ValueError("Cấu trúc study_done hoặc quiz_answers không hợp lệ.")
    if not isinstance(bookmarks, list) or not isinstance(wrong_ids, list):
        raise ValueError("Cấu trúc bookmarks hoặc wrong_ids không hợp lệ.")
    if not isinstance(wrong_streaks, dict):
        raise ValueError("Cấu trúc wrong_streaks không hợp lệ.")
    norm_wrong_ids = list(dict.fromkeys(str(x) for x in wrong_ids))
    wrong_id_set = set(norm_wrong_ids)
    norm_streaks: dict[str, int] = {}
    for k, v in wrong_streaks.items():
        sk = str(k)
        if sk in wrong_id_set:
            try:
                norm_streaks[sk] = max(0, int(v))
            except (TypeError, ValueError):
                norm_streaks[sk] = 0
    return {
        "study_done": study_done,
        "quiz_answers": quiz_answers,
        "bookmarks": list(dict.fromkeys(str(x) for x in bookmarks)),
        "wrong_ids": norm_wrong_ids,
        "wrong_streaks": norm_streaks,
    }
