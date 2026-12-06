from typing import Any, Tuple

MIN_CARACTERES = 30
MAX_CARACTERES = 15000


def ler_arquivo_txt(caminho_arquivo: str) -> Tuple[str, str]:
    """Le um arquivo .txt tentando UTF-8 e fallback para Latin-1."""
    for encoding in ("utf-8", "latin-1"):
        try:
            with open(caminho_arquivo, "r", encoding=encoding) as arquivo:
                return arquivo.read(), ""
        except UnicodeDecodeError:
            continue
        except FileNotFoundError:
            return "", "Erro: O arquivo enviado nao foi encontrado no servidor."
        except OSError as exc:
            return "", f"Erro ao ler o arquivo enviado: {exc}"

    return "", "Erro: Nao foi possivel decodificar o arquivo. Envie um .txt em UTF-8."


def extrair_e_validar_entrada(texto_colado: str, arquivo_txt: Any) -> Tuple[str, str]:
    """
    Extrai o conteudo do arquivo ou do campo de texto e aplica validacoes.
    Retorna uma tupla (texto_valido, mensagem_aviso_ou_erro).
    """
    conteudo = ""

    if arquivo_txt is not None:
        caminho = getattr(arquivo_txt, "name", str(arquivo_txt))
        if not caminho.lower().endswith(".txt"):
            return "", "Entrada invalida: apenas arquivos com extensao .txt sao aceitos."
        conteudo, erro = ler_arquivo_txt(caminho)
        if erro:
            return "", erro
    elif texto_colado:
        conteudo = texto_colado

    conteudo = conteudo.strip()

    if not conteudo:
        return "", "Entrada vazia: cole o texto da noticia ou envie um arquivo .txt antes de enviar."

    if len(conteudo) < MIN_CARACTERES:
        return (
            "",
            f"Texto muito curto ({len(conteudo)} caracteres). "
            f"Forneca uma noticia com pelo menos {MIN_CARACTERES} caracteres.",
        )

    aviso = ""
    if len(conteudo) > MAX_CARACTERES:
        conteudo = conteudo[:MAX_CARACTERES]
        aviso = (
            f"Aviso: O texto excedeu {MAX_CARACTERES} caracteres e foi truncado "
            "automaticamente para caber na janela de contexto do modelo.\n\n"
        )

    return conteudo, aviso
