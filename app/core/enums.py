from enum import Enum


class TextFormat(Enum):
    """Supported formats for text fine-tuning."""
    PLAIN_TEXT = "plain_text"
    INSTRUCTION = "instruction"
    CHAT = "chat"
    PROMPT_COMPLETION = "prompt_completion"
    CLASSIFICATION = "classification"
    CLASSIFICATION_NUMERIC = "classification_numeric"
    MULTI_TURN = "multi_turn"


class Provider(Enum):
    """Which LLM backend to use."""
    OPENAI = "openai"
    GEMINI = "gemini"
    ANTHROPIC = "anthropic"
    MISTRAL = "mistral"
    LOCAL = "local"


class OutputFileFormat(Enum):
    """How datasets are exported to user."""
    TXT = "txt"
    JSON = "json"
    JSONL = "jsonl"
    ZIP = "zip"
