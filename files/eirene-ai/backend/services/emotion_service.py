from openai import AsyncOpenAI
import os, json

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

EMOTIONS = ["happy", "sad", "anxious", "angry", "lonely", "burnout", "neutral"]


async def analyze_emotion(text: str) -> dict:
    """
    Use GPT-4 to classify emotion from user message.
    Returns: { emotion: str, score: float, reasoning: str }
    """
    prompt = f"""Analyze the emotional tone of this message and respond ONLY with valid JSON.

Message: "{text}"

Respond with exactly this JSON structure:
{{
  "emotion": "<one of: happy, sad, anxious, angry, lonely, burnout, neutral>",
  "score": <confidence 0.0-1.0>,
  "reasoning": "<one sentence explanation>"
}}"""

    try:
        response = await client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=150
        )
        raw = response.choices[0].message.content.strip()
        data = json.loads(raw)
        if data.get("emotion") not in EMOTIONS:
            data["emotion"] = "neutral"
        return data
    except Exception:
        return {"emotion": "neutral", "score": 0.5, "reasoning": "Analysis unavailable"}


async def analyze_journal(content: str) -> dict:
    """
    Analyze a journal entry and return wellness scores + insights.
    Returns: { positivity_score, stress_score, insights: [3 strings], affirmation: str }
    """
    prompt = f"""You are a compassionate wellness analyst. Analyze this journal entry.
Respond ONLY with valid JSON — no markdown, no backticks.

Journal: "{content}"

JSON structure:
{{
  "positivity_score": <integer 0-100>,
  "stress_score": <integer 0-100>,
  "insights": ["<insight 1>", "<insight 2>", "<insight 3>"],
  "affirmation": "<one warm, personalized motivational sentence>"
}}"""

    try:
        response = await client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4,
            max_tokens=400
        )
        raw = response.choices[0].message.content.strip()
        return json.loads(raw)
    except Exception:
        return {
            "positivity_score": 50,
            "stress_score": 50,
            "insights": ["Unable to analyze at this time.", "Please try again later.", "Your feelings are valid."],
            "affirmation": "You are doing your best, and that is enough."
        }
