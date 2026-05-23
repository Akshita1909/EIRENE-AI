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




