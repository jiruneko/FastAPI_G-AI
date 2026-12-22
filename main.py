import os
from pathlib import Path

from fastapi import FastAPI
from openai import OpenAI
from dotenv import load_dotenv

ENV_PATH = Path(__file__).resolve().parent / ".env"

load_dotenv(ENV_PATH)

api_key = os.getenv("OPENAI_API_KEY")

if not api_key or not api_key.strip():
    raise RuntimeError(
        "OPENAI_API_KEY is not configured."
    )

app = FastAPI()
openai_client = OpenAI(api_key=api_key)


@app.get("/")
def root_controller():
    return {"status": "healthy"}


@app.get("/chat")
def chat_controller(prompt: str = "Inspire me"):
    response = openai_client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ]
    )
    return {
        "statement": response.choices[0].message.content
    }