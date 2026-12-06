import sys
from pathlib import Path
import gradio as gr

# Garante que os modulos irmaos em src/ sejam encontrados independente do diretorio de execucao
SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config import carregar_configuracoes
from input_handler import extrair_e_validar_entrada
from llm_client import LLMService

settings = carregar_configuracoes()
llm_service = LLMService(settings)


def processar_noticia(texto_colado: str, arquivo_txt) -> str:
    """Orquestra a validacao da entrada e a chamada ao servico LLM."""
    texto_valido, feedback = extrair_e_validar_entrada(texto_colado, arquivo_txt)

    # Se texto_valido estiver vazio, feedback contem a mensagem de erro de validacao
    if not texto_valido:
        return feedback

    resumo = llm_service.gerar_resumo(texto_valido)
    return f"{feedback}{resumo}"


interface = gr.Interface(
    fn=processar_noticia,
    inputs=[
        gr.Textbox(
            lines=10,
            label="Cole o texto da noticia aqui",
            placeholder="Cole a materia completa (minimo 30 caracteres)...",
        ),
        gr.File(label="Ou envie um arquivo .txt", file_types=[".txt"]),
    ],
    outputs=gr.Textbox(lines=14, label="Resumo Estruturado / Diagnostico"),
    title="Resumidor de Noticias — TrendsIA (P0 - Nivel Intermediario)",
    description=(
        "Cole o texto de uma noticia ou envie um arquivo .txt para gerar um resumo "
        "estruturado via LLM institucional com validacao de entrada e tratamento de falhas."
    ),
)

if __name__ == "__main__":
    interface.launch(
        server_name="0.0.0.0",
        server_port=8080,
    )
