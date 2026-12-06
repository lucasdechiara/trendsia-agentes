import os
import sys
import requests
import urllib3
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env para o ambiente
load_dotenv()

# Suprime avisos de certificado SSL autoassinado no ambiente institucional
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def ler_entrada_usuario() -> str:
    """Captura o texto da notícia a partir de um arquivo .txt ou colado no terminal."""
    print("=== Resumidor de Notícias (P0 - Nível Básico) ===")
    print("Escolha como deseja fornecer a notícia:")
    print("1 - Ler de um arquivo .txt")
    print("2 - Colar o texto diretamente no terminal")
    opcao = input("Opção (1 ou 2): ").strip()

    if opcao == "1":
        caminho = input("Informe o caminho do arquivo .txt (ex: exemplos/noticia_exemplo.txt): ").strip()
        with open(caminho, "r", encoding="utf-8") as arquivo:
            return arquivo.read().strip()

    elif opcao == "2":
        print("\nCole o texto da notícia abaixo.")
        print("Quando terminar, pressione Enter, digite FIM em uma linha isolada e pressione Enter novamente:\n")
        linhas = []
        while True:
            linha = input()
            if linha.strip().upper() == "FIM":
                break
            linhas.append(linha)
        return "\n".join(linhas).strip()

    else:
        print("Opção inválida. Encerrando.")
        sys.exit(1)


def gerar_resumo(texto_noticia: str) -> str:
    """Envia a notícia para o LLM institucional e retorna o resumo estruturado."""
    api_url = os.getenv("LLM_API_URL", "https://llm-internal.softex:9001/v1/chat/completions")
    modelo = os.getenv("LLM_MODEL", "default")
    api_key = os.getenv("LLM_API_KEY", "")
    verify_ssl = os.getenv("VERIFY_SSL", "false").lower() == "true"

    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    prompt_sistema = (
        "Você é um analista objetivo especializado em sintetizar notícias. "
        "Resuma o texto fornecido em português seguindo exatamente esta estrutura:\n"
        "- Manchete em 1 linha\n"
        "- 3 pontos-chave (fatos e números principais)\n"
        "- Impacto ou contexto geral"
    )

    payload = {
        "model": modelo,
        "messages": [
            {"role": "system", "content": prompt_sistema},
            {"role": "user", "content": f"Resuma a seguinte notícia:\n\n{texto_noticia}"}
        ],
        "temperature": 0.3,
        "max_tokens": 500
    }

    response = requests.post(
        api_url,
        headers=headers,
        json=payload,
        verify=verify_ssl,
        timeout=60
    )
    response.raise_for_status()

    dados = response.json()
    return dados["choices"][0]["message"]["content"]


def main():
    noticia = ler_entrada_usuario()
    print("\nEnviando notícia para o LLM institucional...\n")
    resumo = gerar_resumo(noticia)
    print("=== RESUMO GERADO ===")
    print(resumo)


if __name__ == "__main__":
    main()