"""Feature: upload validation on /parse + /strip (pure guards, no key/network).

Bad uploads must fail fast with 400/413 before the key gate / any model
call, instead of travelling into the vision chain and returning 500.
"""
import sys
import types

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient

import api

client = TestClient(api.app, raise_server_exceptions=False)
PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 32


def _no_key(monkeypatch):
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.setitem(sys.modules, "keys", types.ModuleType("keys"))


def test_validate_helper_pure():
    api._validate_upload_data("0_rx.png", PNG, api.PARSE_EXTENSIONS)  # ok, no raise
    with pytest.raises(HTTPException) as e:
        api._validate_upload_data("0_rx.exe", PNG, api.PARSE_EXTENSIONS)
    assert e.value.status_code == 400
    with pytest.raises(HTTPException) as e:
        api._validate_upload_data("0_rx.png", b"", api.PARSE_EXTENSIONS)
    assert e.value.status_code == 400


def test_parse_bad_extension_400_even_without_key(monkeypatch):
    _no_key(monkeypatch)
    r = client.post("/parse", files=[("files", ("rx.exe", PNG, "application/octet-stream"))])
    assert r.status_code == 400 and "Unsupported" in r.json()["detail"]


def test_parse_empty_file_400(monkeypatch):
    _no_key(monkeypatch)
    r = client.post("/parse", files=[("files", ("rx.png", b"", "image/png"))])
    assert r.status_code == 400


def test_parse_valid_png_without_key_is_503(monkeypatch):
    _no_key(monkeypatch)
    r = client.post("/parse", files=[("files", ("rx.png", PNG, "image/png"))])
    assert r.status_code == 503  # validation passed, key gate answers


def test_parse_too_many_files_413(monkeypatch):
    _no_key(monkeypatch)
    files = [("files", (f"rx{i}.png", PNG, "image/png")) for i in range(api.MAX_FILES_PER_REQUEST + 1)]
    assert client.post("/parse", files=files).status_code == 413


def test_parse_oversize_413(monkeypatch):
    _no_key(monkeypatch)
    monkeypatch.setattr(api, "MAX_UPLOAD_BYTES", 16)
    r = client.post("/parse", files=[("files", ("rx.png", PNG, "image/png"))])
    assert r.status_code == 413


def test_strip_bad_extension_and_empty_400(monkeypatch):
    _no_key(monkeypatch)
    r = client.post("/strip", files=[("file", ("doc.pdf", PNG, "application/pdf"))])
    assert r.status_code == 400  # PDFs are parse-only, strips are images
    r = client.post("/strip", files=[("file", ("strip.png", b"", "image/png"))])
    assert r.status_code == 400


def test_strip_valid_without_key_is_503(monkeypatch):
    _no_key(monkeypatch)
    r = client.post("/strip", files=[("file", ("strip.jpg", PNG, "image/jpeg"))])
    assert r.status_code == 503


def test_health_advertises_upload_limits():
    j = client.get("/health").json()
    assert j["deps"]["max_upload_bytes"] == api.MAX_UPLOAD_BYTES
    assert j["deps"]["max_files_per_request"] == api.MAX_FILES_PER_REQUEST
