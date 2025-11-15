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
        total_size=100,
        seed_count=10,
        batch_size=25
    )

    result = json.dumps([d.model_dump() for d in dataset], indent=2)
    with open("output.json", "w") as f:
        f.write(result)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
