from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
import uuid, json

from utils.database import get_db, JournalEntry
from middleware.auth import get_current_user
from services.emotion_service import analyze_journal

router = APIRouter()


class JournalRequest(BaseModel):
    content: str


@router.post("/journal")
async def save_journal(req: JournalRequest, user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    analysis = await analyze_journal(req.content)
    entry = JournalEntry(
        id=str(uuid.uuid4()),
        user_id=user["uid"],
        content=req.content,
        positivity_score=analysis.get("positivity_score", 50),
        stress_score=analysis.get("stress_score", 50),
        insights=json.dumps(analysis.get("insights", [])),
        affirmation=analysis.get("affirmation", "")
    )
    db.add(entry)
    await db.commit()
    return {"success": True, "analysis": analysis}


@router.get("/journal")
async def get_journals(user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select, desc
    result = await db.execute(
        select(JournalEntry)
        .where(JournalEntry.user_id == user["uid"])
        .order_by(desc(JournalEntry.created_at))
        .limit(30)
    )
    entries = result.scalars().all()
    return [
        {
            "id": e.id,
            "content": e.content[:200] + "..." if len(e.content) > 200 else e.content,
            "positivity_score": e.positivity_score,
            "stress_score": e.stress_score,
            "insights": json.loads(e.insights or "[]"),
            "affirmation": e.affirmation,
            "created_at": e.created_at.isoformat()
        }
        for e in entries
    ]
