import uuid
from datetime import datetime

from fastapi import APIRouter, HTTPException

from app.core.config import MAX_HISTORY_MESSAGES
from app.schemas.chat import ChatRequest, ChatResponse, Message
from app.services.openai_service import OpenAIChatService
from app.services.personality_service import prompt
from app.services.memory_service import load_conversation, save_conversation

router = APIRouter()
chat_service = OpenAIChatService()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        session_id = request.session_id or str(uuid.uuid4())

        conversation = load_conversation(session_id)
        trimmed_conversation = conversation[-MAX_HISTORY_MESSAGES:]

        messages: list[Message] = [Message(role="system", content=prompt())]

        for msg in trimmed_conversation:
            messages.append(Message(role=msg["role"], content=msg["content"]))

        messages.append(Message(role="user", content=request.message))

        assistant_reply = chat_service.get_chat_response(messages=messages)

        now = datetime.now().isoformat()
        conversation.extend([
            {"role": "user", "content": request.message, "timestamp": now},
            {"role": "assistant", "content": assistant_reply, "timestamp": now},
        ])

        save_conversation(session_id, conversation)

        return ChatResponse(response=assistant_reply, session_id=session_id)

    except Exception:
        raise HTTPException(status_code=500, detail="Failed to generate response")


@router.get("/conversation/{session_id}")
async def get_conversation(session_id: str):
    try:
        conversation = load_conversation(session_id)
        return {"session_id": session_id, "messages": conversation}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
