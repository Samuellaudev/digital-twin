import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(override=True)

BASE_DIR = Path(__file__).resolve().parents[2]

USE_S3 = os.getenv("USE_S3", "false").lower() == "true"
S3_BUCKET = os.getenv("S3_BUCKET", "")

MEMORY_DIR = BASE_DIR / "memory"
if not USE_S3:
    MEMORY_DIR.mkdir(exist_ok=True)

MAX_HISTORY_MESSAGES = 20

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
CORS_ORIGINS = [
  origin.strip()
  for origin in os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
  if origin.strip()
]