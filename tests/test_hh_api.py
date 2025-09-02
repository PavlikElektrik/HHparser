import pytest
import requests
from src.hh_api import HHApi


class DummyResponse:
    def __init__(self, status_code=200, json_data=None):
        self.status_code = status_code
        self._json = json_data or {}

    def json(self):
        return self._json


def test_connect_ok(monkeypatch):
    def fake_get(url, headers=None):
        assert "User-Agent" in headers
        return DummyResponse(200)

    monkeypatch.setattr(requests, "get", fake_get)

    api = HHApi()
    api._connect()  # не должно упасть


def test_connect_fail(monkeypatch):
    def fake_get(url, headers=None):
        return DummyResponse(403)

    monkeypatch.setattr(requests, "get", fake_get)

    api = HHApi()
    with pytest.raises(ConnectionError):
        api._connect()


def test_get_vacancies(monkeypatch):
    def fake_get(url, headers=None, params=None):
        if "status" in url:
            return DummyResponse(200)
        return DummyResponse(200, {"items": [{"id": "1"}, {"id": "2"}]})

    monkeypatch.setattr(requests, "get", fake_get)

    api = HHApi()
    items = api.get_vacancies("Python", per_page=2, page=0)
    assert isinstance(items, list)
    assert len(items) == 2
    assert items[0]["id"] == "1"


def test_get_all_pages(monkeypatch):
    call_count = {"n": 0}

    def fake_get(url, headers=None, params=None):
        if "status" in url:
            return DummyResponse(200)
        call_count["n"] += 1
        return DummyResponse(200, {"items": [{"id": str(call_count["n"])}]})

    monkeypatch.setattr(requests, "get", fake_get)

    api = HHApi()
    items = api.get_all_pages("Python", per_page=1, max_pages=3)
    assert len(items) == 3
    assert items[0]["id"] == "1"
    assert items[1]["id"] == "2"
    assert items[2]["id"] == "3"
