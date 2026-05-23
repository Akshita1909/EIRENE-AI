from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
import uuid, json, os
from openai import AsyncOpenAI

from utils.database import get_db, Message, User
from utils.chroma import store_message_embedding, retrieve_relevant_memories
from middleware.auth import get_current_user
from services.crisis_service import is_crisis, get_crisis_resources
from services.emotion_service import analyze_emotion

router = APIRouter()
client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """You are Eirene, a warm, emotionally intelligent AI wellness companion.
Your role is to provide empathetic, supportive conversation — not medical advice.
Always validate feelings before offering perspective. Use the user's name when known.
Keep responses concise (3–5 sentences) unless the user needs more depth.
If the user seems distressed, gently acknowledge their pain before anything else.
Never dismiss emotions. Never give advice that could cause harm."""


class ChatRequest(BaseModel):
    message: str
    conversation_id: str | None = None


async def build_system_prompt(user_id: str, query: str, emotion: str) -> str:
    memories = retrieve_relevant_memories(user_id, query, n_results=4)
    memory_context = "\n".join(memories) if memories else "No prior context available."
    emotion_instruction = {
        "sad":     "The user seems sad. Lead with warmth and validation.",
        "anxious": "The user seems anxious. Use a calm, grounding tone.",
        "angry":   "The user seems frustrated. Acknowledge their feelings without judgment.",
        "lonely":  "The user feels lonely. Express genuine care and presence.",
        "burnout": "The user is experiencing burnout. Be gentle and avoid pressure.",
        "happy":   "The user is in a positive mood. Match their energy warmly.",
    }.get(emotion, "Respond with empathy and care.")

    return f"""{SYSTEM_PROMPT}

Current emotional state detected: {emotion}
Instruction: {emotion_instruction}

Relevant past context (semantic memory):
{memory_context}"""


@router.post("/chat")
async def chat_stream(
    req: ChatRequest,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    user_id = user["uid"]
    message = req.message.strip()

    # 1. Crisis check — halt everything if triggered
    if is_crisis(message):
        snippet = message[:100]
        crisis_id = str(uuid.uuid4())
        # Log crisis event
        from utils.database import CrisisEvent
        db.add(CrisisEvent(id=crisis_id, user_id=user_id, message_snippet=snippet))
        await db.commit()
        return {
            "crisis": True,
            "resources": get_crisis_resources(),
            "message": "We noticed something in your message that concerns us. Please reach out to a support line."
        }

    # 2. Analyze emotion
    emotion_data = await analyze_emotion(message)
    emotion = emotion_data.get("emotion", "neutral")
    emotion_score = emotion_data.get("score", 0.5)

    # 3. Save user message to DB
    msg_id = str(uuid.uuid4())
    db.add(Message(
        id=msg_id, user_id=user_id, role="user",
        content=message, emotion=emotion, emotion_score=emotion_score
    ))
    await db.commit()

    # 4. Store embedding in ChromaDB
    store_message_embedding(msg_id, user_id, message, "user")

    # 5. Build system prompt with memory
    system = await build_system_prompt(user_id, message, emotion)

    # 6. Fetch recent DB messages for context window
    result = await db.execute(
        select(Message)
        .where(Message.user_id == user_id)
        .order_by(desc(Message.created_at))
        .limit(10)
    )
    recent = list(reversed(result.scalars().all()))
    history = [{"role": m.role, "content": m.content} for m in recent]

    # 7. Stream GPT-4 response
    async def generate():
        collected = []
        try:
            stream = await client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "system", "content": system}] + history,
                stream=True,
                temperature=0.7,
                max_tokens=500
            )
            async for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                collected.append(delta)
                yield f"data: {json.dumps({'token': delta, 'emotion': emotion})}\n\n"

            # Save assistant reply
            full_reply = "".join(collected)
            reply_id = str(uuid.uuid4())
            async with AsyncSession(db.bind) as s:
                s.add(Message(id=reply_id, user_id=user_id, role="assistant", content=full_reply))
                await s.commit()
            store_message_embedding(reply_id, user_id, full_reply, "assistant")
            yield f"data: {json.dumps({'done': True})}\n\n"

        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")
