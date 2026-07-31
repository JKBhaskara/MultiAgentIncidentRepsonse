import os

from dotenv import load_dotenv

load_dotenv()


def get_config() -> dict[str, str]:
    return {
        "openai_api_key": os.getenv("OPENAI_API_KEY", ""),
        "langgraph_api_key": os.getenv("LANGGRAPH_API_KEY", ""),
        "langgraph_url": os.getenv("LANGGRAPH_URL", ""),
        "model_name": os.getenv("MODEL_NAME", "gpt-4o-mini"),
    }
