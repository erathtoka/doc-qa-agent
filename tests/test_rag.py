"""Unit tests for RAG retrieval (no network)."""

from pathlib import Path

import pytest

from rag import DocumentRAG


def test_rag_loads_sample_document() -> None:
    rag = DocumentRAG()
    assert len(rag.chunks) >= 3


def test_rag_search_finds_pricing_section() -> None:
    rag = DocumentRAG()
    chunks = rag.search("DocQA企业版多少钱")
    combined = "\n".join(chunks)
    assert "9999" in combined or "企业版" in combined


def test_rag_build_user_message_contains_question() -> None:
    rag = DocumentRAG()
    message, sources = rag.build_user_message("DocQA支持PDF吗")
    assert "DocQA支持PDF吗" in message
    assert len(sources) >= 1


def test_rag_missing_file(tmp_path: Path) -> None:
    missing = tmp_path / "missing.txt"
    with pytest.raises(FileNotFoundError):
        DocumentRAG(missing)


def test_rag_empty_file(tmp_path: Path) -> None:
    empty = tmp_path / "empty.txt"
    empty.write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="empty"):
        DocumentRAG(empty)
