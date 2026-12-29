"""Gravação do histórico em JSON."""

import json
from dataclasses import asdict
from itertools import count
from pathlib import Path

from partida import Historico

NOME = "historico_letrimax"


def caminho_livre(pasta: Path) -> Path:
    """Primeiro nome ainda não usado, para nunca apagar um histórico antigo."""
    caminho = pasta / f"{NOME}.json"
    for numero in count(1):
        if not caminho.exists():
            break
        caminho = pasta / f"{NOME}_{numero}.json"
    return caminho


def salvar(historico: Historico, pasta: Path = Path()) -> Path:
    """Grava o placar e as partidas e devolve o arquivo criado."""
    caminho = caminho_livre(pasta)
    dados = [historico.placar, *(asdict(partida) for partida in historico.partidas)]
    caminho.write_text(
        json.dumps(dados, ensure_ascii=False, indent=4), encoding="utf-8"
    )
    return caminho
