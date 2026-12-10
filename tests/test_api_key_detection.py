"""Keys.py/.env key detection for /health (no network, no real keys)."""
import sys
import types

import api


def test_env_key_detected(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "dummy-value-for-test")
    assert api._api_key_configured() is True
    assert api._deps()["google_api_key"] is True


def test_keys_py_detected_when_env_empty(monkeypatch):
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    fake = types.ModuleType("keys")
    fake.GOOGLE_API_KEY = "dummy-from-keys-py"
    monkeypatch.setitem(sys.modules, "keys", fake)
    assert api._api_key_configured() is True


def test_no_key_anywhere(monkeypatch):
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.setitem(sys.modules, "keys", types.ModuleType("keys"))
    # module without the attribute -> ImportError path -> False, never raises
    if hasattr(sys.modules["keys"], "GOOGLE_API_KEY"):
        del sys.modules["keys"].GOOGLE_API_KEY
    assert api._api_key_configured() is False
