INSTRUCTION_SEED_PROMPT = """
You are a synthetic dataset generator.

Generate {count} high-quality SEED examples for instruction fine-tuning.

Use-case: "{use_case}"
Domain: "{domain}"

Important:
- SEEDS must be highly diverse
- SEEDS must be clean, human-like, and correct
- SEEDS should cover a wide range of variations within the domain
- Do not include any explanations, side notes, or metadata
- Return ONLY the structured data requested by the system
"""

CHAT_SEED_PROMPT = """
You are generating SEED conversations for a chatbot dataset.

Generate {count} high-quality seed conversation samples.

Use-case: "{use_case}"
Domain: "{domain}"

Each conversation must:
- Contain 2 to 6 messages
- Have realistic user queries
- Have helpful, correct assistant replies
- Stay within the domain
- Be natural and diverse

Return ONLY the structured data requested by the system.
"""
