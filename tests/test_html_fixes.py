"""Regression guards for rx-prescription-app.html inline-script bugs."""
from pathlib import Path

HTML = (Path(__file__).parent.parent / "rx-prescription-app.html").read_text(encoding="utf-8")


def test_inline_handler_functions_are_published_globally():
    # renderLive() emits onclick="fixSpelling(i)" / onchange="scanStrip(i)";
    # both live inside the IIFE, so they must be assigned to window or the
    # buttons throw ReferenceError when clicked.
    assert "window.fixSpelling = fixSpelling" in HTML
    assert "window.scanStrip = scanStrip" in HTML


def test_csv_export_quotes_cells():
    assert "function csvCell(v)" in HTML
    assert "r.map(csvCell).join(',')" in HTML
    # the old unescaped join must not come back
    assert "return r.join(',')" not in HTML


def test_upload_hint_matches_server_limits():
    # UI copy must not promise types the API now rejects on /strip etc.
    assert 'accept="image/*,.pdf"' in HTML
