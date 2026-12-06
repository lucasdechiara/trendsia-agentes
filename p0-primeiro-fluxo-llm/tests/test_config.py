import sys
from pathlib import Path
import pytest

SRC_DIR = Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config import carregar_configuracoes


def test_carregar_configuracoes_validas(monkeypatch):
    monkeypatch.setenv("LLM_API_URL", "https://llm-internal.softex:9001/v1")
    monkeypatch.setenv("LLM_MODEL", "qwen3.5:9b-q4_K_M")
    monkeypatch.setenv("LLM_API_KEY", "anything")
    monkeypatch.setenv("VERIFY_SSL", "false")
    monkeypatch.setenv("LLM_TIMEOUT", "180")

    cfg = carregar_configuracoes(carregar_env=False)

    assert cfg.api_url == "https://llm-internal.softex:9001/v1"
    assert cfg.model == "qwen3.5:9b-q4_K_M"
    assert cfg.api_key == "anything"
    assert cfg.verify_ssl is False
    assert cfg.timeout == 180


def test_erro_credencial_ausente(monkeypatch):
    monkeypatch.setenv("LLM_API_URL", "https://llm-internal.softex:9001/v1")
    monkeypatch.setenv("LLM_MODEL", "qwen3.5:9b-q4_K_M")
    monkeypatch.delenv("LLM_API_KEY", raising=False)

    with pytest.raises(ValueError, match="Credencial ausente"):
        carregar_configuracoes(carregar_env=False)


def test_erro_url_invalida(monkeypatch):
    monkeypatch.setenv("LLM_API_URL", "servidor-sem-protocolo:9001")
    monkeypatch.setenv("LLM_MODEL", "qwen3.5:9b-q4_K_M")
    monkeypatch.setenv("LLM_API_KEY", "anything")

    with pytest.raises(ValueError, match="Configuracao de acesso invalida"):
        carregar_configuracoes(carregar_env=False)


def test_erro_modelo_vazio(monkeypatch):
    monkeypatch.setenv("LLM_API_URL", "https://llm-internal.softex:9001/v1")
    monkeypatch.setenv("LLM_MODEL", "   ")
    monkeypatch.setenv("LLM_API_KEY", "anything")

    with pytest.raises(ValueError, match="LLM_MODEL"):
        carregar_configuracoes(carregar_env=False)


def test_fallback_timeout_invalido(monkeypatch):
    monkeypatch.setenv("LLM_API_URL", "https://llm-internal.softex:9001/v1")
    monkeypatch.setenv("LLM_MODEL", "qwen3.5:9b-q4_K_M")
    monkeypatch.setenv("LLM_API_KEY", "anything")
    monkeypatch.setenv("LLM_TIMEOUT", "nao-numerico")

    cfg = carregar_configuracoes(carregar_env=False)
    assert cfg.timeout == 300
