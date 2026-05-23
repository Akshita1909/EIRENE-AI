# 🌸 Eirene AI — Emotional Wellness Companion

> An emotionally intelligent AI companion that listens, remembers, and adapts.

---

## Architecture

```
┌─────────────────────┐     ┌──────────────────────────┐
│   Next.js Frontend  │────▶│   FastAPI Backend         │
│   (Vercel)          │     │   (Railway)               │
│                     │     │                           │
│  • Auth (Firebase)  │     │  • GPT-4 Streaming       │
│  • Chat UI          │     │  • Emotion Analysis       │
│  • Journal          │     │  • Crisis Detection       │
│  • Dashboard        │     │  • ChromaDB Memory        │
└─────────────────────┘     └──────────┬───────────────┘
                                        │
                            ┌───────────▼───────────────┐
                            │  PostgreSQL (Neon/Railway) │
                            │  ChromaDB (Vector Store)   │
                            └───────────────────────────┘
```

---

## Tech Stack

| Layer      | Technology                          |
|------------|-------------------------------------|
| Frontend   | Next.js 14, TypeScript, Tailwind CSS, Framer Motion |
| Backend    | FastAPI (Python 3.12), SQLAlchemy (async) |
| AI         | OpenAI GPT-4, ChromaDB vector memory |
| Auth       | Firebase Authentication, Google OAuth |
| Database   | PostgreSQL                          |
| Deployment | Vercel (frontend) + Railway (backend) |

---

## Setup — Local Development

### 1. Clone & install

```bash
git clone https://github.com/Akshita1909/eirene-ai
cd eirene-ai
```

### 2. Backend

```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your keys
uvicorn main:app --reload --port 8000
```

### 3. Frontend

```bash
cd frontend
npm install
cp .env.example .env.local   # fill in your keys
npm run dev
```

### 4. Docker (easiest)

```bash
cp backend/.env.example .env
docker-compose up --build
```

---

## Environment Variables

### Backend (`backend/.env`)
```
OPENAI_API_KEY=sk-...
DATABASE_URL=postgresql+asyncpg://user:password@localhost/eirene
FIREBASE_SERVICE_ACCOUNT_JSON={"type":"service_account",...}
CHROMA_PERSIST_DIR=./chroma_data
```

### Frontend (`frontend/.env.local`)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_FIREBASE_API_KEY=...
NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=...
NEXT_PUBLIC_FIREBASE_PROJECT_ID=...
```

---

## Deployment

### Backend → Railway
1. Connect your GitHub repo to Railway
2. Set root directory to `/backend`
3. Add all env vars from `.env.example`
4. Deploy — Railway auto-detects the Dockerfile

### Frontend → Vercel
1. Import repo to Vercel
2. Set root directory to `/frontend`
3. Add all `NEXT_PUBLIC_*` env vars
4. Deploy

---

## Key Features

### 🧠 Vector Memory (ChromaDB)
Every message is stored as a vector embedding. When you send a new message,
Eirene retrieves the 5 most semantically similar past messages and injects them
as context — creating genuine long-term memory.

### 🛡️ Crisis Detection
12 regex patterns detect crisis language before the message ever reaches GPT-4.
If triggered: AI response is halted, a modal appears with real Indian crisis
helplines, and the event is logged (never the harmful content).

### 📊 Emotion Classification
Every user message is classified into one of 6 emotions by GPT-4 with a
confidence score. These are stored with timestamps and power the dashboard charts.

### 📔 Journal Analysis
GPT-4 returns structured JSON: positivity score (0–100), stress score (0–100),
3 emotional insights, and a personalized affirmation — all displayed with
animated SVG score rings.

---

## Responsible AI Notes

- Crisis detection runs BEFORE any GPT-4 call — harmful content never processed
- No medical advice is given — Eirene is a companion, not a therapist
- All emotional data is stored encrypted and tied to authenticated user only
- Users can delete all their data from the Settings page

---

**Built by Akshita Jangi** | [LinkedIn](https://linkedin.com/in/akshita-679980249) | [GitHub](https://github.com/Akshita1909)
