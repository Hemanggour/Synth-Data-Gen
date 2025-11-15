import math
from enum import Enum
from typing import List, Any
from pydantic import BaseModel

from app.services.llm_service import LLM
from app.generators.generator import generate_batch, generate_seeds
from app.utils.logger import setup_logger

logger = setup_logger(__name__)


async def generate_dataset(
    format_type: Enum,
    schema_model: BaseModel,
    use_case: str,
    domain: str,
    total_size: int,
    seed_count: int = 20,
    batch_size: int = 50,
):

    logger.info(
        f"Starting dataset generation - Total size: {total_size}, Batch size: {batch_size}, "
        f"Seed count: {seed_count}, Domain: {domain}, Use case: {use_case}"
    )
    
    # 1) Generate seeds
    logger.info(f"Generating {seed_count} seed examples...")
    try:
        seeds = await generate_seeds(
            llm=LLM,
            schema_model=schema_model,
            use_case=use_case,
            domain=domain,
            count=seed_count,
            format_type=format_type,
        )
        print("START")
        print(seeds)
        print("END")
        logger.info(f"Successfully generated {len(seeds.contents)} seed examples")
    except Exception as e:
        logger.error(f"Failed to generate seeds: {str(e)}")
        raise

    # 2) Batch generation
    batches = math.ceil(total_size / batch_size)
    all_samples: List[Any] = []

    logger.info(f"Starting batch generation - Total batches: {batches}, Batch size: {batch_size}")
    
    for i in range(batches):
        try:
            logger.debug(f"Generating batch {i+1}/{batches}")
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
            print("START")
            print(all_samples)
            print("END")
            logger.info(f"Completed batch {i+1}/{batches} - Generated {len(batch)} samples (Total: {len(all_samples)})")
            
        except Exception as e:
            logger.error(f"Error in batch {i+1}/{batches}: {str(e)}")
            raise

    final_count = min(len(all_samples), total_size)
    logger.info(f"Dataset generation complete. Generated {final_count} samples in total.")
    
    return all_samples[:total_size]   # final dataset
