"""
Quick test script to verify the Gemini API key is working.
Run from the project root with: .venv/bin/python tests/test_gemini.py
"""

import os
import sys
from dotenv import load_dotenv

# Load .env from project root
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("❌ ERROR: GEMINI_API_KEY not found in .env file!")
    sys.exit(1)

print(f"✅ API Key loaded: {api_key[:8]}...")

# Try multiple models in order of preference
models_to_try = [
    "gemini-2.0-flash-lite",
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash",
    "gemini-2.0-flash-001",
]

from google import genai

client = genai.Client(api_key=api_key)

for model in models_to_try:
    print(f"\n🔄 Testing model: {model} ...")
    try:
        response = client.models.generate_content(
            model=model,
            contents="Write a single sentence story about a hero."
        )
        print(f"✅ SUCCESS with {model}!")
        print(f"📝 Response: {response.text.strip()}")
        print(f"\n💡 RECOMMENDATION: Set GEMINI_MODEL={model} in your .env file.")
        sys.exit(0)
    except Exception as e:
        error_str = str(e)
        if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str:
            print(f"⚠️  QUOTA EXCEEDED for {model} — trying next model...")
        elif "404" in error_str or "NOT_FOUND" in error_str:
            print(f"⚠️  Model {model} not available for this key — trying next...")
        else:
            print(f"❌ UNEXPECTED ERROR with {model}:")
            print(f"   {type(e).__name__}: {error_str[:200]}")

print("\n❌ ALL MODELS FAILED. Please check your API key or wait for quota to reset.")
sys.exit(1)
