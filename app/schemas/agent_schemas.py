from typing import Optional
from pydantic import BaseModel


class Source(BaseModel):
    section: str | None = None


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]


class chatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
