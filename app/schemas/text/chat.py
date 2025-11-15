from pydantic import BaseModel, Field
from typing import Literal, List, Tuple


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    message: str


class ChatFormat(BaseModel):
    contents: List[List[ChatMessage]] = Field(description="List of conversations: [[role: str, message: str, ...], ...]")


class MultiTurnDialogue(BaseModel):
    contents: List[List[Tuple[str, str]]] = Field(description="List of conversations: [[(role: str, message: str, ...), ...], ...]")

