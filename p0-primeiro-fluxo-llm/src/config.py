import os
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse
from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    """Configuracoes centralizadas para integracao com o Devel LLM Portal."""

    api_url: str
    model: str
    api_key: str
    verify_ssl: bool
    timeout: int


def _validar_url(url: str) -> bool:
    """Verifica se a URL possui esquema http/https e host valido."""
    parsed = urlparse(url)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def carregar_configuracoes(carregar_env: bool = True) -> Settings:
    """Le e valida estritamente as variaveis de ambiente obrigatorias."""
    if carregar_env:
        env_path = Path(__file__).resolve().parent.parent / ".env"
        load_dotenv(dotenv_path=env_path)

    api_url = os.getenv("LLM_API_URL", "https://llm-internal.softex:9001/v1").strip()
    model = os.getenv("LLM_MODEL", "qwen3.5:9b-q4_K_M").strip()
    api_key = os.getenv("LLM_API_KEY", "").strip()
    verify_ssl = os.getenv("VERIFY_SSL", "false").strip().lower() == "true"

    if not api_url or not _validar_url(api_url):
        raise ValueError(
            "Configuracao de acesso invalida ou ausente: "
            "LLM_API_URL deve ser uma URL valida iniciando com http:// ou https://."
        )

    if not model:
        raise ValueError("Configuracao invalida: a variavel LLM_MODEL nao pode estar vazia.")

    if not api_key:
        raise ValueError(
            "Credencial ausente: defina a variavel LLM_API_KEY antes de executar a aplicacao."
        )

    timeout_str = os.getenv("LLM_TIMEOUT", "300").strip()
    try:
        timeout = int(timeout_str)
        if timeout <= 0:
            raise ValueError
    except ValueError:
        timeout = 300

    return Settings(
        api_url=api_url,
        model=model,
        api_key=api_key,
        verify_ssl=verify_ssl,
        timeout=timeout,
    )
