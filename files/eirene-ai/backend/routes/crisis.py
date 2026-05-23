from fastapi import APIRouter, Depends
from pydantic import BaseModel
from services.crisis_service import is_crisis, get_crisis_resources
from middleware.auth import get_current_user

router = APIRouter()


class CrisisCheckRequest(BaseModel):
    text: str


@router.post("/crisis-check")
async def crisis_check(req: CrisisCheckRequest, user: dict = Depends(get_current_user)):
    detected = is_crisis(req.text)
    return {
        "crisis_detected": detected,
        "resources": get_crisis_resources() if detected else []
    }
