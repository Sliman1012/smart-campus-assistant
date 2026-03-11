"""
routes.py
---------
FastAPI route handlers (endpoints).
Business logic lives in ai.py — this file only handles HTTP concerns:
request validation, error mapping, and response construction.
"""

import anthropic
from fastapi import APIRouter, HTTPException
from models import AskRequest, AskResponse
from ai import classify_intent, generate_answer

router = APIRouter()


@router.post("/ask", response_model=AskResponse)
async def ask(request: AskRequest):
    """
    Main endpoint. Accepts a student question and returns an AI-generated answer.

    Flow:
        1. Validate input.
        2. Classify intent (lecturer_info, exam_info, etc.).
        3. Generate answer using campus data.
        4. Return structured response with fallback flag.
    """
    print(f">>> REQUEST RECEIVED: {request.question!r} version={request.prompt_version!r}", flush=True)
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    try:
        intent = classify_intent(question)
        answer, is_fallback, response_time = generate_answer(question, request.prompt_version)
    except anthropic.AuthenticationError:
        raise HTTPException(status_code=401, detail="Invalid API key.")
    except anthropic.RateLimitError:
        raise HTTPException(status_code=429, detail="Rate limit reached. Try again later.")
    except anthropic.APIError as e:
        raise HTTPException(status_code=502, detail=f"AI service error: {str(e)}")

    return AskResponse(question=question, intent=intent, answer=answer, is_fallback=is_fallback, response_time_seconds=response_time)


@router.get("/health")
async def health():
    """Health check — returns 200 OK if the server is running."""
    return {"status": "ok"}
