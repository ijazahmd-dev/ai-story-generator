import logging
from google import genai
from google.genai import types
from google.genai import errors as genai_errors
from groq import Groq

from app.core.config import settings

logger = logging.getLogger(__name__)

# Initialize Gemini Client
client = genai.Client(
    api_key=settings.GEMINI_API_KEY,
    http_options=types.HttpOptions()
)

# Initialize Groq Client
groq_client = Groq(api_key=settings.GROQ_API_KEY)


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

    # ATTEMPT 1: Gemini API
    try:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt
        )
        return response.text
    except Exception as e:
        logger.warning(f"Gemini API failed with error: {e}. Falling back to Groq.")

    # ATTEMPT 2: Groq Fallback (llama-3.3-70b-versatile)
    try:
        completion = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=1,
            max_completion_tokens=1024,
            top_p=1,
            stream=False,
            stop=None,
        )
        return completion.choices[0].message.content
    except Exception as groq_e:
        logger.error(f"Groq API fallback also failed: {groq_e}")
        raise Exception("Both primary (Gemini) and fallback (Groq) story generators failed.") from groq_e