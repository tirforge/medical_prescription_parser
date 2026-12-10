"""Regression tests for upload filename sanitisation (no API key/network)."""
from api import _safe_upload_name


def test_traversal_is_stripped_to_basename():
    assert _safe_upload_name("../../evil.png", 0) == "0_evil.png"
    assert _safe_upload_name("..\\\\..\\\\evil.png", 1) == "1_evil.png"
    assert _safe_upload_name("/etc/passwd", 2) == "2_passwd"
    assert _safe_upload_name("C:\\\\tmp\\\\rx.jpg", 3) == "3_rx.jpg"


def test_duplicates_get_unique_names_and_unsafe_chars_replaced():
    assert _safe_upload_name("rx 1.png", 0) != _safe_upload_name("rx 1.png", 1)
    assert _safe_upload_name("my rx!.png", 0) == "0_my_rx_.png"
    assert _safe_upload_name("", 0) == "0_upload.png"
    assert _safe_upload_name("...", 0) == "0_upload.png"
    assert _safe_upload_name(".hidden.png", 0) == "0_hidden.png"


def test_long_stems_are_capped():
    out = _safe_upload_name("a" * 200 + ".png", 0)
    assert out.startswith("0_") and out.endswith(".png") and len(out) <= 70
