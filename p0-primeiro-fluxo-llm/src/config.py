import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

# Carrega variaveis do .env local (se existir) sem sobrescrever variaveis ja definidas no Docker
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)


@dataclass(frozen=True)
class Settings:
    """Configuracoes centralizadas para integracao com o Devel LLM Portal."""

    api_url: str
    model: str
    api_key: str
    verify_ssl: bool
    timeout: int


def carregar_configuracoes() -> Settings:
    """Le e valida as variaveis de ambiente obrigatorias."""
    api_url = os.getenv("LLM_API_URL", "https://llm-internal.softex:9001/v1").strip()
    model = os.getenv("LLM_MODEL", "qwen3.5:9b-q4_K_M").strip()
    api_key = os.getenv("LLM_API_KEY", "anything").strip()
    verify_ssl = os.getenv("VERIFY_SSL", "false").strip().lower() == "true"

    timeout_str = os.getenv("LLM_TIMEOUT", "300").strip()
    try:
        timeout = int(timeout_str)
        if timeout <= 0:
            raise ValueError
    except ValueError:
        timeout = 300

    if not api_url:
        raise ValueError("A variavel LLM_API_URL nao pode estar vazia.")
    if not model:
        raise ValueError("A variavel LLM_MODEL nao pode estar vazia.")

    return Settings(
        api_url=api_url,
        model=model,
        api_key=api_key,
        verify_ssl=verify_ssl,
        timeout=timeout,
    )
