import json
from typing import List, Dict

from app.core.config import MEMORY_DIR

def load_conversation(session_id: str) -> List[Dict]:
    """Load conversation history from file"""
    file_path = MEMORY_DIR / f"{session_id}.json"

    if file_path.exists():
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    return []

def save_conversation(session_id: str, messages: List[Dict]):
    """Save conversation history to file"""
    file_path = MEMORY_DIR / f"{session_id}.json"

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2, ensure_ascii=False)