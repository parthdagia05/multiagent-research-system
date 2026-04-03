import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
GROQ_TEMPERATURE = 0.7
GROQ_MAX_TOKENS = 2048

SERPER_API_KEY = os.getenv("SERPER_API_KEY")
USE_SERPER = bool(SERPER_API_KEY)

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "output")


def get_llm():
    """create and return the groq LLM instance."""
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY not found. Set it in your .env file.\n"
            "Get your key at: https://console.groq.com/keys"
        )

    # configure litellm to retry on rate limits
    import litellm
    litellm.num_retries = 10
    litellm.request_timeout = 120

    from crewai import LLM

    return LLM(
        model=f"groq/{GROQ_MODEL}",
        temperature=GROQ_TEMPERATURE,
        max_tokens=GROQ_MAX_TOKENS,
        api_key=GROQ_API_KEY,
    )


def get_max_rpm():
    """return max requests per minute based on model tier."""
    return 10
