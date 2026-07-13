# app/main.py

from fastapi import FastAPI
from app.api.character_routes import router

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Story Generator API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    router,
    prefix="/api",
    tags=["characters"],
    )




@app.get("/")
def home():
    return {"message": "Story Generator API"}



