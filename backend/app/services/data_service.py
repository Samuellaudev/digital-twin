from pathlib import Path
import json

from pypdf import PdfReader

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

try:
    reader = PdfReader(DATA_DIR / "linkedin.pdf")
    linkedin = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            linkedin += text
except FileNotFoundError:
    linkedin = "LinkedIn profile not available"

with open(DATA_DIR / "facts.json", encoding="utf-8") as f:
    facts = json.load(f)

with open(DATA_DIR / "style.txt", encoding="utf-8") as f:
    style = f.read()

with open(DATA_DIR / "summary.txt", encoding="utf-8") as f:
    summary = f.read()
