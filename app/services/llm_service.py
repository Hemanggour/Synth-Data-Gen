from langchain.chat_models import init_chat_model

from app.core.config import settings


def get_llm(provider: str = settings.LLM_PROVIDER, model: str = settings.LLM_MODEL, **kwargs):
    llm = init_chat_model(
        model=model,
        model_provider=provider,
        **kwargs
    )
    return llm


LLM = get_llm()
