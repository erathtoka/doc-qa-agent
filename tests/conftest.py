"""Pytest fixtures."""

import sys
from pathlib import Path

# 让 tests/ 能 import app、rag 等项目根目录模块
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pytest
from fastapi.testclient import TestClient

from app import app, get_rag


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture(autouse=True)
def clear_rag_cache() -> None:
    """Avoid stale DocumentRAG between tests."""
    get_rag.cache_clear()
    yield
    get_rag.cache_clear()
