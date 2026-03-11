"""
models.py
---------
Pydantic request/response schemas for the API.
FastAPI uses these to validate input and serialize output automatically.
"""

from pydantic import BaseModel


class AskRequest(BaseModel):
    """Incoming request body for POST /ask."""
    question: str
    prompt_version: str = "v1"


class AskResponse(BaseModel):
    """Outgoing response for POST /ask."""
    question: str
    intent: str
    answer: str
    is_fallback: bool = False
    response_time_seconds: float = 0.0
