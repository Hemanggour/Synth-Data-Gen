from pydantic import BaseModel, Field
from typing import Literal, List, Tuple


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


class ChatFormat(BaseModel):
    messages: List[ChatMessage] = Field(..., min_items=2)


class MultiTurnDialogue(BaseModel):
    conversation: List[Tuple[str, str]]
