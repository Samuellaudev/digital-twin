from typing import Literal, cast

from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from pydantic import BaseModel

from app.core.config import OPENAI_API_KEY, OPENAI_MODEL
from app.schemas.chat import Message

class OpenAIChatService:
    def __init__(self) -> None:
        if not OPENAI_API_KEY:
            raise RuntimeError("OPENAI_API_KEY is not set")

        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.model = OPENAI_MODEL

    def get_chat_response(self, messages: list[Message]) -> str:
        formatted_messages = cast(
            list[ChatCompletionMessageParam],
            [
                {
                    "role": message.role, 
                    "content": message.content
                }
                for message in messages
            ],
        )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=formatted_messages,
        )

        content = response.choices[0].message.content

        if not content:
            raise RuntimeError("Model returned empty content")

        return content