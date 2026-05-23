from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import uuid, json

from utils.database import get_db, Message, JournalEntry, CrisisEvent
from middleware.auth import get_current_user
from services.emotion_service import analyze_emotion

router = APIRouter()


class EmotionRequest(BaseModel):
    text: str


@router.post("/analyze-emotion")
async def analyze(req: EmotionRequest, user: dict = Depends(get_current_user)):
    result = await analyze_emotion(req.text)
    return result
