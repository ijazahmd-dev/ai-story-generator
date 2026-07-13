from google import genai
from google.genai import types
from google.genai import errors

from app.core.config import settings


client = genai.Client(
    api_key=settings.GEMINI_API_KEY,
    http_options=types.HttpOptions(timeout=15000)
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

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )
        return response.text
    except errors.APIError as e:
        print(f"API Error generating story: {e}")
        return "The storyteller is currently unavailable due to high network demand or quota limits. Please try again shortly."
    except Exception as e:
        print(f"Error generating story: {e}")
        return "An unexpected error occurred while generating the tale. Please check the logs."