from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from contextlib import asynccontextmanager
import uvicorn

from routes import chat, emotion, journal, dashboard, crisis
from utils.database import init_db
from utils.chroma import init_chroma


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    init_chroma()
    yield

app = FastAPI(
    title="Eirene AI API",
    description="Emotionally intelligent AI wellness companion backend",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router,      prefix="/api", tags=["chat"])
app.include_router(emotion.router,   prefix="/api", tags=["emotion"])
app.include_router(journal.router,   prefix="/api", tags=["journal"])
app.include_router(dashboard.router, prefix="/api", tags=["dashboard"])
app.include_router(crisis.router,    prefix="/api", tags=["crisis"])


@app.get("/")
async def root():
    return {"status": "Eirene AI is running", "version": "1.0.0"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
