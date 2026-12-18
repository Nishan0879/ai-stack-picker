"""Fast checks that run offline with the test model. Run: pytest -q"""
from fastapi.testclient import TestClient

from app.main import app
from app.search import search_notes

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"ok": True}


def test_ask_returns_the_answer_shape():
    r = client.post("/ask", json={"question": "How long do refunds take?"})
    assert r.status_code == 200
    body = r.json()
    assert set(body) == {"answer", "sources", "confident"}


def test_empty_question_is_rejected():
    assert client.post("/ask", json={"question": ""}).status_code == 422


def test_search_finds_the_right_note():
    assert search_notes("refund days")[0]["name"] == "refunds"


def test_mcp_server_tools():
    import asyncio

    from mcp_server import server

    names = [t.name for t in asyncio.run(server.list_tools())]
    assert {"list_notes", "read_note"} <= set(names)
