# Names: Pia Bhunia and Sujata Regmi
import os
from openai import OpenAI
from dotenv import load_dotenv

from prompts import SYSTEM_PROMPT

# Load environment variables
load_dotenv()

# Connect to OpenRouter
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# Use OpenRouter's free model router
MODEL = "openrouter/free"


def get_tutor_response(user_input, conversation_history):

    # Create conversation messages
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    # Include previous messages
    messages.extend(conversation_history)

    # Add current student question
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Send request to OpenRouter
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.5
    )

    # Extract AI response
    answer = response.choices[0].message.content

    # Retrieve token usage
    usage = response.usage

    token_info = {
        "input_tokens": usage.prompt_tokens,
        "output_tokens": usage.completion_tokens,
        "total_tokens": usage.total_tokens
    }

    return answer, token_info