"""Day 2: FastAPI HTTP service. Day 3: system prompt + logging."""

import logging

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from deepseek_client import DeepSeekClient

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(title="doc-qa-agent", version="0.3.0")
client = DeepSeekClient()


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1, description="User question")


class ChatResponse(BaseModel):
    answer: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat_api(body: ChatRequest) -> ChatResponse:
    question = body.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="question cannot be empty")

    logger.info("chat request: question_len=%d", len(question))

    try:
        answer = client.ask(question)
    except requests.HTTPError as e:
        logger.warning("chat failed: deepseek status=%s", e.response.status_code)
        raise HTTPException(
            status_code=502,
            detail=f"DeepSeek API error: {e.response.status_code}",
        ) from e
    except requests.RequestException as e:
        logger.warning("chat failed: network error=%s", e)
        raise HTTPException(status_code=502, detail=f"Network error: {e}") from e

    logger.info("chat success: answer_len=%d", len(answer))
    return ChatResponse(answer=answer)
