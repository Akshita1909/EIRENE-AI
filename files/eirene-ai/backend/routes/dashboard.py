from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from datetime import datetime, timedelta
from collections import Counter

from utils.database import get_db, Message
from middleware.auth import get_current_user

router = APIRouter()


@router.get("/dashboard")
async def get_dashboard(user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    since = datetime.utcnow() - timedelta(days=7)
    result = await db.execute(
        select(Message)
        .where(Message.user_id == user["uid"], Message.role == "user", Message.created_at >= since)
        .order_by(Message.created_at)
    )
    messages = result.scalars().all()

    # 7-day trend
    daily = {}
    for m in messages:
        day = m.created_at.strftime("%a")
        if day not in daily:
            daily[day] = {"day": day, "positivity": [], "stress": []}
        score = (m.emotion_score or 0.5) * 100
        if m.emotion in ["happy"]:
            daily[day]["positivity"].append(score)
        elif m.emotion in ["sad", "anxious", "angry", "lonely", "burnout"]:
            daily[day]["stress"].append(score)

    trend = [
        {
            "day": v["day"],
            "positivity": round(sum(v["positivity"]) / max(len(v["positivity"]), 1), 1),
            "stress":     round(sum(v["stress"])     / max(len(v["stress"]), 1),     1),
        }
        for v in daily.values()
    ]

    # Emotion distribution
    emotion_counts = Counter(m.emotion for m in messages if m.emotion)
    distribution = [{"name": k, "value": v} for k, v in emotion_counts.items()]

    return {
        "trend": trend,
        "distribution": distribution,
        "total_messages": len(messages),
        "dominant_emotion": emotion_counts.most_common(1)[0][0] if emotion_counts else "neutral"
    }
