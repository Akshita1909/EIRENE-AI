Tech Stack Summary
LayerTechnologyFrontendNext.js 14, TypeScript, Tailwind CSS, Framer MotionBackendFastAPI, Python 3.11, asyncpgDatabasePostgreSQL 15, Prisma ORMAuthFirebase Authentication, Google OAuthAIOpenAI GPT-4 Turbo (streaming)Vector DBChromaDB (conversation memory)ChartsRechartsFrontend hostingVercelBackend hostingRailway

Eirene — named after the Greek goddess of peace.

Eirene AI — Mental Wellness Companion

AI-powered mental wellness platform with mood tracking, journaling, crisis detection, and GPT-4 streaming chat.


Architecture Diagram
┌─────────────────────────────────────────────────────────────────────────────┐
│                              EIRENE AI SYSTEM                               │
│                                                                             │
│  ┌──────────────────────────────┐    ┌──────────────────────────────────┐  │
│  │         FRONTEND             │    │            BACKEND               │  │
│  │      (Next.js 14 / Vercel)   │    │        (FastAPI / Railway)       │  │
│  │                              │    │                                  │  │
│  │  ┌────────┐  ┌────────────┐  │    │  ┌──────────┐  ┌─────────────┐  │  │
│  │  │Landing │  │ Auth Page  │  │    │  │/api/chat │  │/api/journal │  │  │
│  │  │  Page  │  │(Firebase)  │  │    │  │(stream)  │  │(AI summary) │  │  │
│  │  └────────┘  └────────────┘  │    │  └──────────┘  └─────────────┘  │  │
│  │  ┌────────┐  ┌────────────┐  │◄──►│  ┌──────────┐  ┌─────────────┐  │  │
│  │  │  Chat  │  │  Journal   │  │    │  │/api/     │  │/api/crisis  │  │  │
│  │  │  Page  │  │   Page     │  │    │  │dashboard │  │   -check    │  │  │
│  │  └────────┘  └────────────┘  │    │  └──────────┘  └─────────────┘  │  │
│  │  ┌────────┐  ┌────────────┐  │    │  ┌──────────────────────────┐   │  │
│  │  │  Dash  │  │ Settings   │  │    │  │   /api/analyze-emotion   │   │  │
│  │  │  board │  │   Page     │  │    │  └──────────────────────────┘   │  │
│  │  └────────┘  └────────────┘  │    └──────────────────────────────────┘  │
│  └──────────────────────────────┘                    │                     │
│                                                      │                     │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                         EXTERNAL SERVICES                           │   │
│  │                                                                     │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────┐  ┌───────────┐  │   │
│  │  │   Firebase   │  │   OpenAI     │  │ChromaDB  │  │PostgreSQL │  │   │
│  │  │    Auth      │  │  GPT-4 API   │  │(vectors) │  │(Railway)  │  │   │
│  │  │  Google SSO  │  │  Streaming   │  │  memory  │  │  Prisma   │  │   │
│  │  └──────────────┘  └──────────────┘  └──────────┘  └───────────┘  │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘

Data Flow:
User Message → Crisis Check → Emotion Analysis → ChromaDB context retrieval
             → GPT-4 stream (mood-adapted system prompt) → Store to PostgreSQL
             → Display with typing animation
<img width="1440" height="1382" alt="image" src="https://github.com/user-attachments/assets/91d65b47-107d-4d0b-ac69-228875673c22" />
<img width="1440" height="1372" alt="image" src="https://github.com/user-attachments/assets/35d64664-fe05-44d4-b2f1-a17d02b2f48e" />
<img width="1292" height="1160" alt="image" src="https://github.com/user-attachments/assets/cd142c9c-fb44-4b2e-9b91-8933f60b62cf" />
<img width="1292" height="1512" alt="image" src="https://github.com/user-attachments/assets/b29551dc-5022-46f6-9980-20f3fbfb5728" />
<img width="1292" height="1270" alt="image" src="https://github.com/user-attachments/assets/eac05611-8186-4e00-ac98-fdfba523d1c3" />
<img width="1292" height="1512" alt="image" src="https://github.com/user-attachments/assets/652d5fe7-b78a-42c5-97c9-6447628b45a8" />

Folder Structure
/eirene-ai
├── README.md
├── .env.example
├── docker-compose.yml
│
├── /frontend                          # Next.js 14 App
│   ├── package.json
│   ├── next.config.ts
│   ├── tailwind.config.ts
│   ├── tsconfig.json
│   │
│   ├── /app                           # App Router
│   │   ├── layout.tsx                 # Root layout (dark theme, fonts)
│   │   ├── page.tsx                   # Landing page
│   │   ├── /auth
│   │   │   └── page.tsx               # Login/signup (Firebase)
│   │   ├── /chat
│   │   │   └── page.tsx               # AI chat interface
│   │   ├── /journal
│   │   │   └── page.tsx               # Journal entry + AI analysis
│   │   ├── /dashboard
│   │   │   └── page.tsx               # Analytics & charts
│   │   └── /settings
│   │       └── page.tsx               # Profile + preferences
│   │
│   ├── /components
│   │   ├── /ui
│   │   │   ├── GlassCard.tsx          # Glassmorphism card component
│   │   │   ├── FloatingOrb.tsx        # Animated purple orb
│   │   │   ├── SkeletonLoader.tsx     # Skeleton loading states
│   │   │   └── CrisisModal.tsx        # Emergency resources modal
│   │   ├── /chat
│   │   │   ├── ChatWindow.tsx         # Main chat container
│   │   │   ├── MessageBubble.tsx      # Individual message + emotion tag
│   │   │   ├── TypingIndicator.tsx    # Animated streaming indicator
│   │   │   └── ChatInput.tsx          # Input with emoji support
│   │   ├── /dashboard
│   │   │   ├── MoodTrendChart.tsx     # Recharts line chart (7-day)
│   │   │   ├── EmotionPieChart.tsx    # Recharts pie chart
│   │   │   └── MoodHeatmap.tsx        # Day × hour heatmap
│   │   ├── /journal
│   │   │   ├── JournalEditor.tsx      # Rich text entry area
│   │   │   └── AnalysisCard.tsx       # Score rings + insights
│   │   └── /layout
│   │       ├── Sidebar.tsx            # Navigation sidebar
│   │       └── TopBar.tsx             # Page header bar
│   │
│   ├── /hooks
│   │   ├── useAuth.ts                 # Firebase auth state hook
│   │   ├── useChat.ts                 # Chat state + streaming hook
│   │   ├── useDashboard.ts            # Dashboard data fetching
│   │   └── useJournal.ts              # Journal CRUD + analysis
│   │
│   ├── /lib
│   │   ├── firebase.ts                # Firebase app init
│   │   ├── auth.ts                    # Auth helpers (Google, email)
│   │   └── api.ts                     # Axios instance + interceptors
│   │
│   ├── /services
│   │   ├── chatService.ts             # Streaming chat API calls
│   │   ├── journalService.ts          # Journal API calls
│   │   └── dashboardService.ts        # Analytics API calls
│   │
│   └── /types
│       ├── chat.ts                    # Message, Emotion, Session types
│       ├── journal.ts                 # JournalEntry, Analysis types
│       └── user.ts                    # User, UserProfile types
│
├── /backend                           # FastAPI Python
│   ├── main.py                        # FastAPI app entry + CORS
│   ├── requirements.txt
│   │
│   ├── /routes
│   │   ├── chat.py                    # POST /api/chat (streaming)
│   │   ├── emotion.py                 # POST /api/analyze-emotion
│   │   ├── journal.py                 # POST /api/journal
│   │   ├── dashboard.py               # GET  /api/dashboard
│   │   └── crisis.py                  # POST /api/crisis-check
│   │
│   ├── /services
│   │   ├── openai_service.py          # GPT-4 streaming + prompts
│   │   ├── emotion_service.py         # Sentiment classification
│   │   ├── chroma_service.py          # ChromaDB read/write
│   │   ├── crisis_service.py          # Keyword detection + logging
│   │   └── journal_service.py         # Journal AI analysis
│   │
│   ├── /models
│   │   ├── user.py                    # Pydantic user schemas
│   │   ├── message.py                 # Message + emotion schemas
│   │   ├── journal.py                 # Journal entry schemas
│   │   └── crisis.py                  # Crisis event schemas
│   │
│   └── /utils
│       ├── db.py                      # PostgreSQL connection (asyncpg)
│       ├── auth.py                    # Firebase token verification
│       └── prompts.py                 # System prompt templates
│
└── /database
    ├── schema.sql                     # Full PostgreSQL schema
    └── seed.sql                       # Sample data for dev

Database Schema
sql-- schema.sql

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Users
CREATE TABLE users (
  id          UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  email       TEXT UNIQUE NOT NULL,
  name        TEXT,
  avatar_url  TEXT,
  created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Chat messages
CREATE TABLE messages (
  id              UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  user_id         UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  role            TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
  content         TEXT NOT NULL,
  emotion         TEXT CHECK (emotion IN ('happy','sad','anxious','angry','lonely','burnout','neutral')),
  emotion_score   FLOAT CHECK (emotion_score BETWEEN 0 AND 1),
  created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Journal entries
CREATE TABLE journal_entries (
  id                UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  user_id           UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  content           TEXT NOT NULL,
  positivity_score  INT CHECK (positivity_score BETWEEN 0 AND 100),
  stress_score      INT CHECK (stress_score BETWEEN 0 AND 100),
  insights          JSONB,   -- ["insight1", "insight2", "insight3"]
  affirmation       TEXT,
  created_at        TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Crisis events (never stores AI response)
CREATE TABLE crisis_events (
  id               UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  user_id          UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  message_snippet  TEXT NOT NULL,  -- First 100 chars only
  timestamp        TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  resolved         BOOLEAN DEFAULT FALSE
);

-- Indexes for performance
CREATE INDEX idx_messages_user_created ON messages(user_id, created_at DESC);
CREATE INDEX idx_journal_user_created  ON journal_entries(user_id, created_at DESC);
CREATE INDEX idx_crisis_user           ON crisis_events(user_id, timestamp DESC);

API Routes
POST  /api/chat              Stream GPT-4 response with ChromaDB memory
POST  /api/analyze-emotion   Return emotion label + confidence score
POST  /api/journal           Save entry + return AI analysis (scores + insights)
GET   /api/dashboard         Return 7-day emotion trend + distribution data
POST  /api/crisis-check      Check message for crisis keywords; log if flagged
POST /api/chat — Request / Response
json// Request
{
  "message": "I've been feeling really overwhelmed lately",
  "user_id": "uuid",
  "session_id": "uuid"
}

// Response (SSE stream)
data: {"token": "I", "done": false}
data: {"token": " hear", "done": false}
data: {"token": " you", "done": false}
data: {"done": true, "emotion": "anxious", "emotion_score": 0.87}
POST /api/journal — Response
json{
  "entry_id": "uuid",
  "positivity_score": 78,
  "stress_score": 36,
  "insights": [
    "You demonstrated effective coping skill transfer under pressure.",
    "External validation was received with healthy self-awareness.",
    "Anticipatory anxiety resolved constructively."
  ],
  "affirmation": "You showed up, you prepared, and you delivered. That's growth."
}

Environment Variables
bash# .env.example

# ── Frontend (Next.js) ───────────────────────────────────────────
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_FIREBASE_API_KEY=your_firebase_api_key
NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=your-app.firebaseapp.com
NEXT_PUBLIC_FIREBASE_PROJECT_ID=your-project-id
NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=your-app.appspot.com
NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=your_sender_id
NEXT_PUBLIC_FIREBASE_APP_ID=your_app_id

# ── Backend (FastAPI) ────────────────────────────────────────────
OPENAI_API_KEY=sk-...
DATABASE_URL=postgresql://user:password@localhost:5432/eirene_db
FIREBASE_SERVICE_ACCOUNT_JSON={"type":"service_account",...}

# ChromaDB
CHROMA_HOST=localhost
CHROMA_PORT=8001
CHROMA_COLLECTION_NAME=eirene_messages

# Security
SECRET_KEY=your-256-bit-random-secret
ALLOWED_ORIGINS=http://localhost:3000,https://your-vercel-app.vercel.app

# ── Deployment ───────────────────────────────────────────────────
# Vercel: set NEXT_PUBLIC_* vars in Vercel dashboard
# Railway: set backend vars in Railway environment settings

Setup Instructions
Prerequisites

Node.js 20+
Python 3.11+
PostgreSQL 15+
Docker (recommended for ChromaDB)

1. Clone & Install
bashgit clone https://github.com/your-org/eirene-ai.git
cd eirene-ai

# Frontend
cd frontend && npm install

# Backend
cd ../backend && pip install -r requirements.txt
2. Start ChromaDB
bashdocker run -p 8001:8000 chromadb/chroma
3. Database Setup
bash# Create DB
createdb eirene_db

# Apply schema
psql eirene_db < database/schema.sql

# Optional: seed with sample data
psql eirene_db < database/seed.sql
4. Configure Environment
bashcp .env.example .env
# Fill in all values in .env
5. Run Locally
bash# Terminal 1 — Backend
cd backend
uvicorn main:app --reload --port 8000

# Terminal 2 — Frontend
cd frontend
npm run dev
Open http://localhost:3000

Key Implementation Notes
Streaming Chat (GPT-4)
python# backend/services/openai_service.py
async def stream_chat(message: str, context: list[str], emotion: str):
    system_prompt = build_mood_prompt(emotion)  # adapts to detected emotion
    messages = [{"role": "system", "content": system_prompt}]
    messages += [{"role": "user", "content": c} for c in context[-10:]]
    messages.append({"role": "user", "content": message})

    async for chunk in await openai.chat.completions.create(
        model="gpt-4-turbo-preview",
        messages=messages,
        stream=True,
        max_tokens=600,
    ):
        if chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content
Crisis Detection
python# backend/services/crisis_service.py
CRISIS_KEYWORDS = [
    "suicide", "kill myself", "self-harm", "hurt myself",
    "end my life", "don't want to be here", "can't go on",
    "want to die", "no reason to live"
]

def check_crisis(message: str) -> bool:
    lower = message.lower()
    return any(kw in lower for kw in CRISIS_KEYWORDS)
    # If True: log to crisis_events, return emergency resources, DO NOT generate AI response
ChromaDB Memory
python# backend/services/chroma_service.py
# Store last 50 messages as embeddings per user
# On each chat request: retrieve top-5 semantically similar past messages
# Include in GPT-4 context for persistent memory across sessions





