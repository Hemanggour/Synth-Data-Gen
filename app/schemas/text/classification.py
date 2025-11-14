from pydantic import BaseModel


class ClassificationFormat(BaseModel):
    text: str
    label: str


class ClassificationNumericFormat(BaseModel):
    text: str
    label: int
