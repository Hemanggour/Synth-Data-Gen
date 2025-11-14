from app.schemas.text.chat import ChatFormat
from app.core.enums import TextFormat

from app.generators.pipeline import generate_dataset

import json

async def main():
    dataset = await generate_dataset(
        format_type=TextFormat.CHAT.value,
        schema_model=ChatFormat,
        use_case="chatbot customer replies",
        domain="e-commerce",
        total_size=200,
        seed_count=20,
        batch_size=50,
    )

    print(json.dumps([d.model_dump() for d in dataset], indent=2))


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
