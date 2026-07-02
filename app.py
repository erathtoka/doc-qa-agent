"""Day 2: FastAPI HTTP service. Day 4: RAG endpoint."""

import logging
from functools import lru_cache

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from deepseek_client import DeepSeekClient
from prompts import RAG_SYSTEM_PROMPT
from rag import DocumentRAG

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(title="doc-qa-agent", version="0.4.0")
client = DeepSeekClient()


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1, description="User question")


class ChatResponse(BaseModel):
    answer: str


class RagChatResponse(BaseModel):
    answer: str
    sources: list[str] = Field(default_factory=list, description="Retrieved doc chunks")


@lru_cache
def get_rag() -> DocumentRAG:
    return DocumentRAG()


def _call_deepseek(question: str) -> str:
    try:
        return client.ask(question)
    except requests.HTTPError as e:
        logger.warning("chat failed: deepseek status=%s", e.response.status_code)
        raise HTTPException(
            status_code=502,
            detail=f"DeepSeek API error: {e.response.status_code}",
        ) from e
    except requests.RequestException as e:
        logger.warning("chat failed: network error=%s", e)
        raise HTTPException(status_code=502, detail=f"Network error: {e}") from e


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat_api(body: ChatRequest) -> ChatResponse:
    question = body.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="question cannot be empty")

    logger.info("chat request: question_len=%d", len(question))
    answer = _call_deepseek(question)
    logger.info("chat success: answer_len=%d", len(answer))
    return ChatResponse(answer=answer)


@app.post("/chat/rag", response_model=RagChatResponse)
def chat_rag_api(body: ChatRequest) -> RagChatResponse:
    question = body.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="question cannot be empty")

    logger.info("rag request: question_len=%d", len(question))

    try:
        rag = get_rag()
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e)) from e
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e

    user_message, sources = rag.build_user_message(question)

    try:
        answer = client.ask_with_messages(user_message, RAG_SYSTEM_PROMPT)
    except requests.HTTPError as e:
        logger.warning("rag failed: deepseek status=%s", e.response.status_code)
        raise HTTPException(
            status_code=502,
            detail=f"DeepSeek API error: {e.response.status_code}",
        ) from e
    except requests.RequestException as e:
        logger.warning("rag failed: network error=%s", e)
        raise HTTPException(status_code=502, detail=f"Network error: {e}") from e

    logger.info("rag success: answer_len=%d sources=%d", len(answer), len(sources))
    return RagChatResponse(answer=answer, sources=sources)
