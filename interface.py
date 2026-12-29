"""Tudo o que o jogo escreve e lê no terminal."""

from collections.abc import Container
from time import sleep

from rich.console import Console
from rich.text import Text

from palavras import normalizar
from partida import Situacao

TEMPO_PADRAO = 0.05
TEMPO_MAXIMO = 1.5
CORES = {
    Situacao.CERTA: "green",
    Situacao.FORA_DO_LUGAR: "yellow",
    Situacao.AUSENTE: "",
}


class Interface:
    def __init__(
        self, console: Console | None = None, tempo: float = TEMPO_PADRAO
    ) -> None:
        self.console = console or Console(highlight=False)
        self.tempo = tempo

    def digitar(self, mensagem: str, fim: str = "\n") -> None:
        """
        Escreve letra por letra. A marcação do rich ("[bold]") é interpretada
        antes, na mensagem inteira, para não aparecer na tela.
        """
        for letra in Text.from_markup(mensagem):
            self.console.print(letra, end="")
            sleep(self.tempo)
        self.console.print(end=fim)

    def perguntar(self, mensagem: str = "") -> str:
        """Escreve a mensagem e espera a resposta (ou só o Enter)."""
        self.digitar(mensagem, fim="")
        return self.console.input()

    def confirmar(self, pergunta: str) -> bool:
        """Pergunta de sim ou não: vale a primeira letra da resposta."""
        while True:
            resposta = normalizar(self.perguntar(f"{pergunta} \\[S/N] "))[:1]
            if resposta in ("S", "N"):
                return resposta == "S"
            self.digitar("Resposta inválida, tente novamente.")

    def pedir_palpite(self, mensagem: str, aceitas: Container[str]) -> str:
        """Pede uma palavra até receber uma das aceitas, já normalizada."""
        while True:
            palpite = normalizar(self.perguntar(mensagem))
            if palpite in aceitas:
                return palpite
            self.digitar("Palavra não identificada, tente novamente.")

    def mostrar_palpite(self, palpite: str, situacoes: list[Situacao]) -> None:
        letras = (
            f"[{CORES[situacao]}]{letra}[/]" if CORES[situacao] else letra
            for letra, situacao in zip(palpite, situacoes, strict=True)
        )
        self.digitar(" ".join(letras))

    def escolher_velocidade(self) -> None:
        """Troca o tempo entre as letras; Enter mantém o atual."""
        while True:
            entrada = self.perguntar(
                f"Digite a velocidade da escrita em segundos (padrão = {TEMPO_PADRAO}): "
            )
            try:
                tempo = ler_tempo(entrada)
            except ValueError as erro:
                self.digitar(str(erro))
                continue
            anterior, self.tempo = self.tempo, tempo
            self.digitar("Texto de exemplo")
            self.tempo = anterior
            if self.confirmar("Deseja manter nessa velocidade?"):
                self.tempo = tempo
                return


def ler_tempo(entrada: str) -> float:
    """Converte a resposta em segundos ou explica, no erro, o que há de errado."""
    entrada = entrada.replace(" ", "").replace(",", ".")
    if not entrada:
        return TEMPO_PADRAO
    try:
        tempo = float(entrada)
    except ValueError:
        raise ValueError("Tente novamente.") from None
    if tempo < 0:
        raise ValueError("Erro! Sua entrada não pode ser menor que 0.")
    if tempo >= TEMPO_MAXIMO:
        raise ValueError(
            f"Tá de sacanagem, né?! Escolha um valor menor que {TEMPO_MAXIMO}."
        )
    if tempo != tempo:  # "nan" não é maior nem menor que nada
        raise ValueError("Tente novamente.")
    return tempo
