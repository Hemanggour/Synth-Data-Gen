import json
import random
from enum import Enum
from typing import List
from langchain.chat_models import BaseChatModel
from pydantic import BaseModel, ValidationError
from app.core.prompts import get_prompt


async def generate_seeds(
    llm: BaseChatModel,
    schema_model: BaseModel,
    use_case: str,
    domain: str,
    count: int,
    format_type: Enum = None
):
    if format_type is None:
        raise ValueError("format_type must be specified")
    
    prompt = get_prompt(format_type, True).format(
        count=count,
        use_case=use_case,
        domain=domain
    )

    structured_llm = llm.with_structured_output(schema_model)

    response = await structured_llm.ainvoke(prompt)
    return response


async def generate_batch(
    llm: BaseChatModel,
    schema_model: BaseModel,
    seeds: List,
    count: int,
    domain: str,
    use_case: str,
    format_type: Enum = None
):
    # pick random 3–5 seeds to feed into batch
    seed_subset = random.sample(seeds, min(5, len(seeds)))
    seed_text = json.dumps([s.model_dump() for s in seed_subset], indent=2)

    # choose correct prompt
    if format_type is None:
        raise ValueError("format_type must be specified")
    
    prompt = get_prompt(format_type, False).format(
        seed_examples=seed_text,
        count=count,
        use_case=use_case,
        domain=domain
    )

    structured_llm = llm.with_structured_output(schema_model)
    response = await structured_llm.ainvoke(prompt)

    # Validate outputs
    valid = []
    for item in response:
        try:
            valid.append(schema_model(**item.model_dump()))
        except ValidationError:
            pass

    return valid
