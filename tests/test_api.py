"""API tests with mocked DeepSeek calls (no API key required)."""

from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient


def test_health(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_chat_validation_empty_string(client: TestClient) -> None:
    response = client.post("/chat", json={"question": ""})
    assert response.status_code == 422


def test_chat_validation_missing_field(client: TestClient) -> None:
    response = client.post("/chat", json={})
    assert response.status_code == 422


def test_chat_rejects_whitespace_only(client: TestClient) -> None:
    response = client.post("/chat", json={"question": "   "})
    assert response.status_code == 400
    assert "empty" in response.json()["detail"].lower()


@patch("app.client.ask", return_value="这是模拟回答")
def test_chat_success(mock_ask, client: TestClient) -> None:
    response = client.post("/chat", json={"question": "你好"})
    assert response.status_code == 200
    assert response.json()["answer"] == "这是模拟回答"
    mock_ask.assert_called_once()


@patch("app.client.ask_with_messages", return_value="企业版 9999 元/年")
def test_chat_rag_success(mock_ask, client: TestClient) -> None:
    response = client.post("/chat/rag", json={"question": "DocQA企业版多少钱"})
    assert response.status_code == 200
    data = response.json()
    assert data["answer"] == "企业版 9999 元/年"
    assert isinstance(data["sources"], list)
    assert len(data["sources"]) >= 1
    assert any("9999" in source or "定价" in source for source in data["sources"])


@patch("app.get_rag", side_effect=FileNotFoundError("document not found: sample.txt"))
def test_chat_rag_document_missing(mock_get_rag, client: TestClient) -> None:
    response = client.post("/chat/rag", json={"question": "测试"})
    assert response.status_code == 404


@patch("app.get_rag", side_effect=ValueError("document is empty"))
def test_chat_rag_document_empty(mock_get_rag, client: TestClient) -> None:
    response = client.post("/chat/rag", json={"question": "测试"})
    assert response.status_code == 400
    assert "empty" in response.json()["detail"].lower()
