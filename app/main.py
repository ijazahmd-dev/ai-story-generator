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
# You can now put multiple URLs in FRONTEND_URL separated by commas.
if settings.FRONTEND_URL == "*":
    allowed_origins = ["*"]
else:
    allowed_origins = [url.strip() for url in settings.FRONTEND_URL.split(",") if url.strip()]
    allowed_origins.extend(["http://localhost:5173", "http://127.0.0.1:5173"])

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
