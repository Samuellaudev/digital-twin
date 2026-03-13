from pathlib import Path

def load_personality(file_path: Path) -> str:
    if not file_path.exists():
        raise RuntimeError(f"Personality file not found: {file_path}")
    
    content = file_path.read_text(encoding="utf-8").strip()

    return content