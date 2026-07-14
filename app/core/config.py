from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SUPABASE_URL: str
    SUPABASE_KEY: str
    GEMINI_API_KEY: str
    GROQ_API_KEY: str
    # Frontend URL used to configure CORS — set this to your Vercel URL in production
    FRONTEND_URL: str = Field(default="*")
    # Gemini model to use for generation
    GEMINI_MODEL: str = Field(default="gemini-2.0-flash")

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "ignore"}


settings = Settings()