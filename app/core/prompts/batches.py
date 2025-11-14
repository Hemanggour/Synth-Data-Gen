INSTRUCTION_BATCH_PROMPT = """
You are generating synthetic instruction fine-tuning data.

Use-case: "{use_case}"
Domain: "{domain}"

Use these seed examples as inspiration to produce diverse variations:
{seed_examples}

Now generate {count} new high-quality samples.

Guidelines:
- All samples must be unique and human-like
- Do NOT repeat any seed content
- Ensure diversity in phrasing, complexity, and style
- Stay fully relevant to the use-case and domain
- No explanations or metadata—only the structured output

Return ONLY the structured data requested by the system.
"""

CHAT_BATCH_PROMPT = """
You are generating synthetic multi-turn chat conversations.

Use-case: "{use_case}"
Domain: "{domain}"

Use these seed conversations as inspiration for diversity:
{seed_examples}

Generate {count} new conversation samples.

Guidelines:
- 2 to 6 messages per conversation
- Natural, human-like flow
- Highly diverse user queries and assistant replies
- Do NOT repeat seed content
- Stay within the domain and use-case
- No explanations or metadata—only the structured output

Return ONLY the structured data requested by the system.
"""
