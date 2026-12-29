"""Lista de palavras do jogo."""

from pathlib import Path

from unidecode import unidecode

TAMANHO = 5
ARQUIVO = Path(__file__).with_name("br-utf8.txt")


def normalizar(texto: str) -> str:
    """Tira acentos e espaços e deixa tudo em maiúsculas."""
    return unidecode(texto).replace(" ", "").upper()


def carregar_palavras(arquivo: Path = ARQUIVO) -> list[str]:
    """Palavras do arquivo que têm o tamanho usado no jogo, em maiúsculas."""
    with arquivo.open(encoding="utf-8") as linhas:
        palavras = (linha.strip().upper() for linha in linhas)
        return [
            palavra
            for palavra in palavras
            if len(palavra) == TAMANHO == len(normalizar(palavra)) and palavra.isalpha()
        ]
