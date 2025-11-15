from typing import List, Optional
from pydantic import BaseModel


class InstructionStructure(BaseModel):
    instruction: str
    input: Optional[str] = None
    output: str

class InstructionFormat(BaseModel):
    contents: List[InstructionStructure]
