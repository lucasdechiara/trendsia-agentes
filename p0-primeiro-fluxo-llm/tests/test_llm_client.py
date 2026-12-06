import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock
import httpx
import openai

SRC_DIR = Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config import Settings
from llm_client import LLMService


def _settings_teste() -> Settings:
    return Settings(
        api_url="https://llm-internal.softex:9001/v1",
        model="qwen3.5:9b-q4_K_M",
        api_key="chave-teste",
        verify_ssl=False,
        timeout=60,
    )


def test_gerar_resumo_sucesso():
    mock_client = MagicMock()
    mock_response = SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content="- Manchete teste\n- Ponto 1"))]
    )
    mock_client.chat.completions.create.return_value = mock_response

    service = LLMService(_settings_teste(), client=mock_client)
    resultado = service.gerar_resumo("Texto completo da noticia para resumir com sucesso.")

    assert "Manchete teste" in resultado
    mock_client.chat.completions.create.assert_called_once()


def test_gerar_resumo_credencial_invalida():
    mock_client = MagicMock()
    req = httpx.Request("POST", "https://llm-internal.softex:9001/v1/chat/completions")
    resp = httpx.Response(401, request=req)
    mock_client.chat.completions.create.side_effect = openai.AuthenticationError(
        message="Unauthorized", response=resp, body=None
    )

    service = LLMService(_settings_teste(), client=mock_client)
    resultado = service.gerar_resumo("Texto completo da noticia para teste de autenticacao.")

    assert "Credencial invalida ou nao autorizada" in resultado


def test_gerar_resumo_modelo_indisponivel_404():
    mock_client = MagicMock()
    req = httpx.Request("POST", "https://llm-internal.softex:9001/v1/chat/completions")
    resp = httpx.Response(404, request=req)
    mock_client.chat.completions.create.side_effect = openai.NotFoundError(
        message="Model not found", response=resp, body=None
    )

    service = LLMService(_settings_teste(), client=mock_client)
    resultado = service.gerar_resumo("Texto completo da noticia para teste de modelo.")

    assert "Indisponibilidade do modelo (HTTP 404)" in resultado


def test_gerar_resumo_timeout():
    mock_client = MagicMock()
    req = httpx.Request("POST", "https://llm-internal.softex:9001/v1/chat/completions")
    mock_client.chat.completions.create.side_effect = openai.APITimeoutError(request=req)

    service = LLMService(_settings_teste(), client=mock_client)
    resultado = service.gerar_resumo("Texto completo da noticia para teste de timeout.")

    assert "Erro de Timeout" in resultado


def test_gerar_resumo_falha_comunicacao():
    mock_client = MagicMock()
    req = httpx.Request("POST", "https://llm-internal.softex:9001/v1/chat/completions")
    mock_client.chat.completions.create.side_effect = openai.APIConnectionError(request=req)

    service = LLMService(_settings_teste(), client=mock_client)
    resultado = service.gerar_resumo("Texto completo da noticia para teste de rede.")

    assert "Falha de comunicacao" in resultado
