import httpx
import openai
from config import Settings

PROMPT_SISTEMA = (
    "Voce e um analista objetivo especializado em sintetizar noticias. "
    "Resuma o texto fornecido em portugues seguindo exatamente esta estrutura:\n"
    "- Manchete em 1 linha\n"
    "- 3 pontos-chave (fatos e numeros principais)\n"
    "- Impacto ou contexto geral"
)


class LLMService:
    """Cliente encapsulado para comunicacao resiliente com o LLM institucional."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.client = openai.OpenAI(
            base_url=settings.api_url,
            api_key=settings.api_key,
            http_client=httpx.Client(verify=settings.verify_ssl),
            timeout=settings.timeout,
        )

    def gerar_resumo(self, texto_noticia: str) -> str:
        """Envia a noticia ao endpoint institucional com tratamento robusto de falhas."""
        try:
            response = self.client.chat.completions.create(
                model=self.settings.model,
                messages=[
                    {"role": "system", "content": PROMPT_SISTEMA},
                    {"role": "user", "content": f"Resuma a seguinte noticia:\n\n{texto_noticia}"},
                ],
                temperature=0.3,
            )
            conteudo = response.choices[0].message.content
            if not conteudo or not conteudo.strip():
                return "Erro: O modelo retornou uma resposta vazia. Tente novamente."
            return conteudo.strip()

        except openai.APITimeoutError:
            return (
                f"Erro de Timeout ({self.settings.timeout}s): O modelo institucional demorou "
                "mais que o esperado para responder (comum na primeira execucao enquanto o "
                "modelo carrega na GPU). Aguarde um instante e tente novamente."
            )
        except openai.APIConnectionError:
            return (
                "Erro de Conexao: Nao foi possivel alcancar o servidor LLM institucional. "
                "Verifique se o container esta conectado a llm-network e se o horario "
                "agendado no Devel LLM Portal esta ativo."
            )
        except openai.APIStatusError as exc:
            return (
                f"Erro na API do LLM (HTTP {exc.status_code}): "
                "Verifique se o nome do modelo configurado em LLM_MODEL esta disponivel no portal."
            )
        except Exception as exc:
            return f"Erro inesperado ao processar o resumo: {exc}"
