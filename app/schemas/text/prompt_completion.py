from pydantic import BaseModel


class PromptCompletionFormat(BaseModel):
    prompt: str
    completion: str
