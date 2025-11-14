from typing import Optional
from pydantic import BaseModel


class InstructionFormat(BaseModel):
    instruction: str
    input: Optional[str] = None
    output: str
