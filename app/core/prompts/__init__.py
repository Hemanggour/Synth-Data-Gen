from enum import Enum
from app.core.prompts.batches import INSTRUCTION_BATCH_PROMPT, CHAT_BATCH_PROMPT
from app.core.prompts.seeds import INSTRUCTION_SEED_PROMPT, CHAT_SEED_PROMPT


def get_prompt(format_type: Enum, is_seed: bool) -> str:
    if format_type == "instruction":
        return INSTRUCTION_SEED_PROMPT if is_seed else INSTRUCTION_BATCH_PROMPT
    elif format_type == "chat":
        return CHAT_SEED_PROMPT if is_seed else CHAT_BATCH_PROMPT
    else:
        raise ValueError(f"Unsupported format type: {format_type}")
