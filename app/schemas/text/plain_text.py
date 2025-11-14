from pydantic import BaseModel


class PlainTextFormat(BaseModel):
    text: str
