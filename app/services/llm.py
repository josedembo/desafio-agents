from llama_index.llms.openai_like import OpenAILike
from typing import Literal
from dotenv import load_dotenv
from app.core.config import settings

load_dotenv()

ProviderName = Literal["groq", "gemini", "together", "ollama", "openrouter"]

PROVIDER_CONFIGS: dict[str, dict] = {
    "groq": {
        "api_base": settings.LLM_BASE_URL,
        "api_key_env": "LLM_API_KEY",
        "default_model": settings.LLM_MODEL,
        "is_chat_model": True,
        "is_function_calling_model": True,
    },
    "gemini": {
        "api_base": settings.LLM_BASE_URL,
        "api_key_env": "LLM_API_KEY",
        "default_model": settings.LLM_MODEL,
        "is_chat_model": True,
        "is_function_calling_model": True,
    },
    "ollama": {
        "api_base": settings.LLM_BASE_URL,
        "api_key_env": "LLM_API_KEY",
        "default_model": settings.LLM_MODEL,
        "is_chat_model": True,
        "is_function_calling_model": True,
    },
    "default": {
        "api_base": settings.LLM_BASE_URL,
        "api_key_env": "LLM_API_KEY",
        "default_model": settings.LLM_MODEL,
        "is_chat_model": True,
        "is_function_calling_model": True,
    },
}


def get_llm_with_provider(
    provider: ProviderName,
    model: str | None = None,
    temperature: float = 0.1,
    max_tokens: int = 2048,
    **kwargs,
) -> OpenAILike:
    """
    Instancia um OpenAILike para o provedor escolhido.
    Sobrescreve model e quaisquer kwargs extras.
    """
    import os

    try:
        config = PROVIDER_CONFIGS[provider]
    except KeyError as e:
        print("O provedor fornecido não está configurado, usando provedor default")
        config = PROVIDER_CONFIGS["default"]

    api_key = (
        os.environ.get(config["api_key_env"], "no-key") 
        if config["api_key_env"]
        else "no-key"
    )

    return OpenAILike(
        model=model or config["default_model"],
        api_base=config["api_base"],
        api_key=api_key,
        is_chat_model=config["is_chat_model"],
        is_function_calling_model=config["is_function_calling_model"],
        temperature=temperature,
        max_tokens=max_tokens,
        **kwargs,
    )
