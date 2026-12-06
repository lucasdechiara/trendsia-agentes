import sys
from pathlib import Path
from types import SimpleNamespace

SRC_DIR = Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from input_handler import MAX_CARACTERES, extrair_e_validar_entrada


def test_rejeita_entrada_vazia():
    texto, msg = extrair_e_validar_entrada("   ", None)
    assert texto == ""
    assert "Entrada vazia" in msg


def test_rejeita_texto_muito_curto():
    texto, msg = extrair_e_validar_entrada("Noticia curta demais.", None)
    assert texto == ""
    assert "Texto muito curto" in msg


def test_aceita_texto_valido():
    entrada = "A" * 50
    texto, msg = extrair_e_validar_entrada(entrada, None)
    assert texto == entrada
    assert msg == ""


def test_trunca_texto_acima_do_limite():
    entrada = "B" * (MAX_CARACTERES + 500)
    texto, msg = extrair_e_validar_entrada(entrada, None)
    assert len(texto) == MAX_CARACTERES
    assert "truncado automaticamente" in msg


def test_leitura_arquivo_txt_valido(tmp_path):
    arquivo = tmp_path / "materia.txt"
    conteudo_original = "O mercado de tecnologia apresentou crescimento expressivo no ultimo trimestre."
    arquivo.write_text(conteudo_original, encoding="utf-8")

    fake_upload = SimpleNamespace(name=str(arquivo))
    texto, msg = extrair_e_validar_entrada("", fake_upload)

    assert texto == conteudo_original
    assert msg == ""


def test_rejeita_extensao_nao_txt(tmp_path):
    arquivo = tmp_path / "documento.pdf"
    arquivo.write_text("Conteudo qualquer com mais de trinta caracteres.", encoding="utf-8")

    fake_upload = SimpleNamespace(name=str(arquivo))
    texto, msg = extrair_e_validar_entrada("", fake_upload)

    assert texto == ""
    assert "apenas arquivos com extensao .txt" in msg
