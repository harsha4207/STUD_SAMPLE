import httpx
from fastapi import APIRouter
from pydantic import BaseModel

from app.core.config import get_settings

router = APIRouter()
settings = get_settings()


class LearnRequest(BaseModel):
    topic: str
    context: str | None = None


class LearnResponse(BaseModel):
    summary_50: str
    key_points: list[str]
    expected_questions: list[str]
    micro_mcq: dict
    eli5: str


@router.post("/generate", response_model=LearnResponse)
async def generate(payload: LearnRequest):
    url = f"{settings.n8n_base_url.rstrip('/')}/webhook/learn-agentx"
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.post(url, json={"prompt": payload.topic, "context": payload.context})
            response.raise_for_status()
            data = response.json()
    except Exception:
        data = {
            "summary_50": settings.learn_agent_fallback,
            "key_points": ["Review STUDX_FULL_DOC"],
            "expected_questions": ["Explain QR signature flow"],
            "micro_mcq": {
                "question": "What secures STUDX QR?",
                "options": ["HMAC", "RSA"],
                "answer": "HMAC"
            },
            "eli5": "We mix students and sign codes so attendance stays honest.",
        }
    return LearnResponse(**data)
