import json
import random
from enum import Enum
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
        domain=domain,
    )

    structured_llm = llm.with_structured_output(schema_model)

    response = await structured_llm.ainvoke(prompt)
    return response


async def generate_batch(
    llm: BaseChatModel,
    schema_model: BaseModel,
    seeds: BaseModel,  # This is now a Pydantic model with 'contents' field
    count: int,
    domain: str,
    use_case: str,
    format_type: Enum = None
):
    # Get the seed examples from the model's contents
    seed_examples = seeds.contents
    # pick random 3-5 seeds to feed into batch
    seed_subset = random.sample(seed_examples, min(5, len(seed_examples)))
    # Convert to dict for JSON serialization
    seed_text = json.dumps(seed_subset, indent=2, default=lambda x: x.model_dump() if hasattr(x, 'model_dump') else str(x))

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

    # Validate and process outputs
    valid = []
    
    # Debug: Print the raw response structure
    print("\nDEBUG - Raw response structure:")
    print(f"Type: {type(response)}")
    if hasattr(response, '__dict__'):
        print(f"Response attributes: {response.__dict__.keys()}")
    
    try:
        # Get the contents from the response
        if hasattr(response, 'contents'):
            # If response has contents attribute, use it
            response_contents = response.contents
            if not isinstance(response_contents, list):
                response_contents = [response_contents]
        else:
            # Otherwise, treat the entire response as the content
            response_contents = [response]
            
        print(f"\nDEBUG - Found {len(response_contents)} response items")
        
        for i, item in enumerate(response_contents, 1):
            print(f"\nDEBUG - Processing item {i}:")
            print(f"Item type: {type(item)}")
            
            try:
                # Handle different response formats
                if isinstance(item, list):
                    print("Processing as list of messages")
                    # Convert list of ChatMessage objects to the right format
                    chat_messages = []
                    for msg in item:
                        if hasattr(msg, 'role') and hasattr(msg, 'message'):
                            chat_messages.append({"role": msg.role, "message": msg.message})
                        elif isinstance(msg, dict) and 'role' in msg and 'message' in msg:
                            chat_messages.append(msg)
                    
                    if chat_messages:
                        valid_item = schema_model(contents=[chat_messages])
                        valid.append(valid_item)
                        print(f"Added {len(chat_messages)} messages to valid items")
                    
                elif hasattr(item, 'model_dump'):
                    print("Processing as Pydantic model")
                    item_dict = item.model_dump()
                    if 'contents' in item_dict:
                        valid_item = schema_model(**item_dict)
                        valid.append(valid_item)
                        print("Added Pydantic model to valid items")
                    
                elif isinstance(item, dict):
                    print("Processing as dictionary")
                    if 'contents' in item:
                        valid_item = schema_model(**item)
                        valid.append(valid_item)
                        print("Added dictionary with contents to valid items")
                
                print(f"Current valid items count: {len(valid)}")
                
            except (ValidationError, Exception) as e:
                print(f"Error processing item {i}: {str(e)}")
                print(f"Problematic item: {item}")
                continue
                
    except Exception as e:
        print(f"Unexpected error processing response: {str(e)}")
        import traceback
        traceback.print_exc()

    return valid
