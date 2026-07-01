"""Day 2: FastAPI HTTP service for chat."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import requests

from deepseek_client import DeepSeekClient

app = FastAPI(title="doc-qa-agent", version="0.2.0")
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

    try:
        answer = client.ask(question)
    except requests.HTTPError as e:
        raise HTTPException(
            status_code=502,
            detail=f"DeepSeek API error: {e.response.status_code}",
        ) from e
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Network error: {e}") from e

    return ChatResponse(answer=answer)
