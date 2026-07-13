# app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.character_routes import router
from app.core.config import settings

app = FastAPI(
    title="Story Generator API",
    version="1.0.0",
    description="An AI-powered story generator API built with FastAPI and Google Gemini."
)

# Build the list of allowed CORS origins.
# In production, FRONTEND_URL should be set to your Vercel domain (e.g., https://your-app.vercel.app).
# A wildcard ("*") is used as a fallback for local development.
allowed_origins = (
    ["*"]
    if settings.FRONTEND_URL == "*"
    else [settings.FRONTEND_URL, "http://localhost:5173", "http://127.0.0.1:5173"]
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    router,
    prefix="/api",
    tags=["characters"],
)


@app.get("/", tags=["health"])
def health_check():
    return {"status": "ok", "message": "Story Generator API is running."}
