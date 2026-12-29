"""Regras do jogo, sem nada de tela."""

from collections import Counter
from dataclasses import dataclass, field
from enum import Enum

from palavras import normalizar

MAX_TENTATIVAS = 6


class Situacao(Enum):
    """Situação de uma letra do palpite."""

    CERTA = "certa"
    FORA_DO_LUGAR = "fora do lugar"
    AUSENTE = "ausente"


def avaliar(palpite: str, secreta: str) -> list[Situacao]:
    """
    Compara as duas palavras, já normalizadas. Cada letra da palavra secreta
    vale para uma só letra do palpite, e as que estão no lugar vêm primeiro.
    """
    sobras = Counter(s for p, s in zip(palpite, secreta, strict=True) if p != s)
    situacoes = []
    for letra, certa in zip(palpite, secreta, strict=True):
        if letra == certa:
            situacoes.append(Situacao.CERTA)
        elif sobras[letra]:
            sobras[letra] -= 1
            situacoes.append(Situacao.FORA_DO_LUGAR)
        else:
            situacoes.append(Situacao.AUSENTE)
    return situacoes


@dataclass
class Partida:
    """Uma palavra secreta e as tentativas de descobri-la."""

    palavra: str
    tentativas: int = 0
    acertou: bool = False

    @property
    def acabou(self) -> bool:
        return self.acertou or self.tentativas == MAX_TENTATIVAS

    def tentar(self, palpite: str) -> list[Situacao]:
        secreta = normalizar(self.palavra)
        self.tentativas += 1
        self.acertou = palpite == secreta
        return avaliar(palpite, secreta)


@dataclass
class Historico:
    """Partidas terminadas desde que o jogo foi aberto."""

    partidas: list[Partida] = field(default_factory=list)

    @property
    def placar(self) -> dict[str, int]:
        vitorias = sum(partida.acertou for partida in self.partidas)
        return {"Vitórias": vitorias, "Derrotas": len(self.partidas) - vitorias}
