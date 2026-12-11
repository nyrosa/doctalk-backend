
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chat import router as chat_router
from app.api.documents import router as documents_router
from app.config import settings


app = FastAPI(
    title="DocuTalk API",
    description="Chat with your documents using RAG",
    version="1.0.0"
)

allowed_origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
if settings.CORS_ORIGINS:
    allowed_origins.extend(
        origin.strip()
        for origin in settings.CORS_ORIGINS.split(",")
        if origin.strip()
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_origin_regex=r"^https://[a-zA-Z0-9.-]+\.vercel\.app$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "Welcome to DocuTalk API!"
    }


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "application": "DocuTalk"
    }


app.include_router(documents_router)
app.include_router(chat_router)
