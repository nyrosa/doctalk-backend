
from fastapi import FastAPI

from app.api.chat import router as chat_router

from app.api.documents import router as documents_router

from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="DocuTalk API",
    description="Chat with your documents using RAG",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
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
