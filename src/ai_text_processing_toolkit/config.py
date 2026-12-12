import os
from dotenv import load_dotenv


load_dotenv()


def get_config():
    model = os.getenv(key="LLM_MODEL")
    base_url = os.getenv(key="LLM_BASE_URL")
    api_key = os.getenv(key="LLM_API_KEY")
    app_api_key = os.getenv(key="APP_API_KEY")

    if not api_key:
        raise ValueError("API Key not found")
    if not model:
        raise ValueError("Model not found")
    if not base_url:
        raise ValueError("API Key not found")
    if not app_api_key:
        raise ValueError("App API Key not found")

    return {
        "api_key": api_key,
        "base_url": base_url,
        "model": model,
        "app_api_key": app_api_key,
    }
