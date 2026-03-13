import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(override=True)

BASE_DIR = Path(__file__).resolve().parents[2]
PERSONALITY_FILE = BASE_DIR / "me.txt"

MEMORY_DIR = BASE_DIR / "memory"
MEMORY_DIR.mkdir(exist_ok=True)

MAX_HISTORY_MESSAGES = 20

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
CORS_ORIGINS = [
  origin.strip()
  for origin in os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
  if origin.strip()
]