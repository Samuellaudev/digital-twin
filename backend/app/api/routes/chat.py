import uuid

from fastapi import APIRouter, HTTPException

from app.core.config import PERSONALITY_FILE
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.openai_service import OpenAIChatService
from app.services.personality_service import load_personality

router = APIRouter()

personality = load_personality(PERSONALITY_FILE)
chat_service = OpenAIChatService()

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        session_id = request.session_id or str(uuid.uuid4())

        reply = chat_service.get_chat_response(
            system_prompt=personality,
            user_message=request.message,
        )

        return ChatResponse(
            response=reply, 
            session_id=session_id
        )
    
    except Exception:
        raise HTTPException(status_code=500, detail="Failed to generate response")