"""Input-guard regressions: malformed JSON must 400, never 500 (no network)."""
from fastapi.testclient import TestClient

import api
from rxnorm import score_genuineness

client = TestClient(api.app, raise_server_exceptions=False)


def test_chat_non_string_question_is_400_not_500():
    for body in ({"question": 123}, {"question": ["x"]}, {"question": None}, {}):
        r = client.post("/chat", json=body)
        assert r.status_code == 400, (body, r.text)


def test_chat_non_string_or_bad_mode_is_400():
    assert client.post("/chat", json={"question": "hi", "mode": 5}).status_code == 400
    assert client.post("/chat", json={"question": "hi", "mode": "wizard"}).status_code == 400


def test_chat_overlong_question_is_400():
    assert client.post("/chat", json={"question": "x" * 1001}).status_code == 400


def test_chat_valid_shape_without_key_is_503(monkeypatch):
    # guards pass, then the key gate answers — proves no 500 on the happy shape
    import sys, types
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.setitem(sys.modules, "keys", types.ModuleType("keys"))
    r = client.post("/chat", json={"question": "What is Dolo 650 for?"})
    assert r.status_code == 503


def test_verify_overlong_name_is_422():
    assert client.get("/verify", params={"name": "x" * 121}).status_code == 422
    assert client.get("/verify", params={"name": "Dolo 650"}).status_code == 200


def test_correct_overlong_name_is_422():
    assert client.post("/correct", json={"name": "x" * 121}).status_code == 422


def test_rxnorm_autocorrected_status_is_not_scored_as_not_found():
    check = {"status": "Verified — auto-corrected from 'Dolo 65O'", "manufacturer": "Micro Labs Ltd", "pack_size": "strip"}
    sig = score_genuineness(check, {"rxcui": "123", "matched_name": "Acetaminophen"})
    texts = " ".join(t for _, t in sig["signals"])
    assert "auto-corrected" in texts.lower()
    assert "NOT in Indian registry" not in texts
    assert sig["score"] >= 3
