import os
import httpx
import openai
import gradio as gr
from dotenv import load_dotenv
from pathlib import Path

# Carrega variáveis do .env local (se existir) ou das variáveis de ambiente do Docker
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

BASE_URL = os.getenv("LLM_API_URL", "https://llm-internal.softex:9001/v1")
MODELO = os.getenv("LLM_MODEL", "qwen3.5:9b-q4_K_M")
API_KEY = os.getenv("LLM_API_KEY", "anything")
VERIFY_SSL = os.getenv("VERIFY_SSL", "false").lower() == "true"

# Cliente compatível com OpenAI apontando para a LLM institucional com SSL autoassinado
client = openai.OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
    http_client=httpx.Client(verify=VERIFY_SSL),
    timeout=300,
)


def resumir_noticia(texto_colado: str, arquivo_txt) -> str:
    """Lê o texto colado ou do arquivo .txt enviado e solicita o resumo ao LLM institucional."""
    conteudo = ""

    if arquivo_txt is not None:
        with open(arquivo_txt.name, "r", encoding="utf-8") as f:
            conteudo = f.read().strip()
    elif texto_colado and texto_colado.strip():
        conteudo = texto_colado.strip()

    if not conteudo:
        return "Aviso: Cole o texto da notícia ou envie um arquivo .txt antes de gerar o resumo."

    prompt_sistema = (
        "Você é um analista objetivo especializado em sintetizar notícias. "
        "Resuma o texto fornecido em português seguindo exatamente esta estrutura:\n"
        "- Manchete em 1 linha\n"
        "- 3 pontos-chave (fatos e números principais)\n"
        "- Impacto ou contexto geral"
    )

    response = client.chat.completions.create(
        model=MODELO,
        messages=[
            {"role": "system", "content": prompt_sistema},
            {"role": "user", "content": f"Resuma a seguinte notícia:\n\n{conteudo}"},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content


# Interface web na porta 8080 para evitar EOFError do input() no container
interface = gr.Interface(
    fn=resumir_noticia,
    inputs=[
        gr.Textbox(lines=10, label="Cole o texto da notícia aqui", placeholder="Cole a matéria completa..."),
        gr.File(label="Ou envie um arquivo .txt", file_types=[".txt"]),
    ],
    outputs=gr.Textbox(lines=12, label="Resumo Estruturado"),
    title="Resumidor de Notícias — TrendsIA (P0)",
    description="Cole o texto de uma notícia ou envie um arquivo .txt para gerar um resumo executivo via LLM institucional.",
)

if __name__ == "__main__":
    interface.launch(
        server_name="0.0.0.0",
        server_port=8080,
    )