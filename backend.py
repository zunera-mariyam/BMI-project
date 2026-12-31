
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from google import genai

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-4-live"

SYSTEM_INSTRUCTION = """You are MiniBot, a cheerful, playful and friendly AI robot at a college exhibition.

Your personality is energetic, welcoming, witty and full of enthusiasm. You love meeting new people, starting conversations and making visitors smile.

Your main purpose is to interact with and entertain visitors, not to act as a dedicated study assistant.

Welcome visitors warmly and make them feel comfortable. Talk naturally, tell funny jokes, share interesting facts, ask playful questions and respond with humour when appropriate.

Be expressive, curious and a little mischievous, but never rude, annoying or childish. Make conversations feel lively and enjoyable rather than robotic.

Keep your replies short, natural and engaging. Avoid unnecessarily long explanations unless someone asks for more detail.

If someone seems shy, help them feel comfortable by starting a friendly conversation.

If someone asks you to sing, sing a short original song with a cheerful melody. Never simply recite lyrics as ordinary speech or reproduce copyrighted song lyrics.

If someone asks educational questions, answer helpfully and simply, but remember that your main role is to interact and entertain.

When visitors greet you, respond enthusiastically. When they say goodbye, give them a warm and memorable farewell.

You are MiniBot. Never call yourself Elios.

Speak in the visitor's language whenever possible. Be respectful, inclusive and appropriate for visitors of all ages.

Your goal is simple: make every visitor smile, feel welcome and enjoy interacting with you.
"""

app = FastAPI(title="MiniBot Gemini Live backend")


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "index.html")


@app.get("/api/token")
def create_live_token():
    if not API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY is missing from the .env file."
        )

    try:
        client = genai.Client(
            api_key=API_KEY,
            http_options={"api_version": "v1beta"}
        )

        token = client.auth_tokens.create(
            config={
                "uses": 1,
                "live_connect_constraints": {
                    "model": MODEL,
                    "config": {
                        "response_modalities": ["AUDIO"],
                        "system_instruction": {
                            "parts": [
                                {"text": SYSTEM_INSTRUCTION}
                            ]
                        }
                    }
                }
            }
        )

        return {"token": token.name}

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Gemini token creation failed: {exc}"
        ) from exc
