from typing import Literal, Optional

from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=4000)
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    session_id: str

class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str