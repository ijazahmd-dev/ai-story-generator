from google import genai
from google.genai import types
from google.genai import errors as genai_errors

from app.core.config import settings


client = genai.Client(
    api_key=settings.GEMINI_API_KEY,
    http_options=types.HttpOptions(timeout=30000)
)


def generate_story(name: str, details: str) -> str:

    prompt = f"""
    You are a creative storyteller.

    Character Name:
    {name}

    Character Details:
    {details}

    Write an engaging story about this character.

    Requirements:
    - 4 to 5 sentences
    - Family friendly
    - No bullet points
    - Story format only
    """

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )
    return response.text