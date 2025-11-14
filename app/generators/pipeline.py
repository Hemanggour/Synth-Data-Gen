import math
from enum import Enum
from pydantic import BaseModel

from app.services.llm_service import LLM
from app.generators.generator import generate_batch, generate_seeds


async def generate_dataset(
    format_type: Enum,
    schema_model: BaseModel,
    use_case: str,
    domain: str,
    total_size: int,
    seed_count: int = 20,
    batch_size: int = 50,
):

    # 1) Generate seeds
    seeds = await generate_seeds(
        llm=LLM,
        schema_model=schema_model,
        use_case=use_case,
        domain=domain,
        count=seed_count,
        format_type=format_type,
    )

    # 2) Batch generation
    batches = math.ceil(total_size / batch_size)

    all_samples = []

    for i in range(batches):
        batch = await generate_batch(
            llm=LLM,
            schema_model=schema_model,
            seeds=seeds,
            count=batch_size,
            domain=domain,
            use_case=use_case,
            format_type=format_type
        )
        all_samples.extend(batch)

    return all_samples[:total_size]   # final dataset
