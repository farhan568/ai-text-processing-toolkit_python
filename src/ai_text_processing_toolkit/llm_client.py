from openai import OpenAI
from ai_text_processing_toolkit.config import get_config

config = get_config()

client = OpenAI(
    api_key=config["api_key"],
    base_url=config["base_url"],
)


def generate_response(prompt: str):
    print(f"Api key:{config['api_key']} ")
    response = client.chat.completions.create(
        model=config["model"], messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content or ""
