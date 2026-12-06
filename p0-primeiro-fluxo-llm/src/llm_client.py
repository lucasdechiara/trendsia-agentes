import logging
import time
import httpx
import openai
from config import Settings

logger = logging.getLogger(__name__)

PROMPT_SISTEMA = (
    "Voce e um analista objetivo especializado em sintetizar noticias. "
    "Resuma o texto fornecido em portugues seguindo exatamente esta estrutura:\n"
    "- Manchete em 1 linha\n"
    "- 3 pontos-chave (fatos e numeros principais)\n"
    "- Impacto ou contexto geral"
)


class LLMService:
    """Cliente encapsulado para comunicacao resiliente e observavel com o LLM institucional."""

    def __init__(self, settings: Settings, client: openai.OpenAI | None = None) -> None:
        self.settings = settings
        self.client = client or openai.OpenAI(
            base_url=settings.api_url,
            api_key=settings.api_key,
            http_client=httpx.Client(verify=settings.verify_ssl),
            timeout=settings.timeout,
        )

    def gerar_resumo(self, texto_noticia: str) -> str:
        """Envia a noticia ao endpoint institucional com tratamento robusto de falhas e logs."""
        inicio = time.perf_counter()
        logger.info(
            "Enviando requisicao ao LLM | modelo=%s | caracteres=%d",
            self.settings.model,
            len(texto_noticia),
        )

        try:
            response = self.client.chat.completions.create(
                model=self.settings.model,
                messages=[
                    {"role": "system", "content": PROMPT_SISTEMA},
                    {"role": "user", "content": f"Resuma a seguinte noticia:\n\n{texto_noticia}"},
                ],
                temperature=0.3,
            )
            duracao = time.perf_counter() - inicio
            conteudo = response.choices[0].message.content

            if not conteudo or not conteudo.strip():
                logger.warning("LLM retornou resposta vazia apos %.2fs", duracao)
                return "Erro: O modelo retornou uma resposta vazia. Tente novamente."

            logger.info("Resumo gerado com sucesso em %.2fs", duracao)
            return conteudo.strip()

        except openai.AuthenticationError:
            logger.error("Falha de autenticacao (401/403) ao acessar o LLM.")
            return (
                "Credencial invalida ou nao autorizada: "
                "verifique o valor configurado em LLM_API_KEY."
            )
        except openai.NotFoundError:
            logger.error("Modelo ou endpoint nao encontrado (404): %s", self.settings.model)
            return (
                f"Indisponibilidade do modelo (HTTP 404): o modelo '{self.settings.model}' "
                "nao foi encontrado no servidor configurado em LLM_API_URL."
            )
        except openai.APITimeoutError:
            logger.error("Timeout apos %ds aguardando resposta do LLM.", self.settings.timeout)
            return (
                f"Erro de Timeout ({self.settings.timeout}s): O modelo institucional demorou "
                "mais que o esperado para responder (comum na primeira execucao enquanto o "
                "modelo carrega na GPU). Aguarde um instante e tente novamente."
            )
        except openai.APIConnectionError:
            logger.error("Falha de conexao com o servidor LLM: %s", self.settings.api_url)
            return (
                "Falha de comunicacao: Nao foi possivel alcancar o servidor LLM institucional. "
                "Verifique se o container esta conectado a llm-network e se o horario "
                "agendado no Devel LLM Portal esta ativo."
            )
        except openai.APIStatusError as exc:
            logger.error("Erro HTTP %s retornado pela API do LLM.", exc.status_code)
            return (
                f"Indisponibilidade do servico LLM (HTTP {exc.status_code}): "
                "O servidor retornou um erro interno. Tente novamente em instantes."
            )
        except Exception as exc:
            logger.exception("Erro inesperado durante chamada ao LLM.")
            return f"Erro inesperado ao processar o resumo: {exc}"
