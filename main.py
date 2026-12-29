"""LETRIMAX: descubra a palavra secreta de 5 letras em até 6 tentativas."""

import sys
from random import shuffle

from historico import salvar
from interface import Interface
from palavras import ARQUIVO, TAMANHO, carregar_palavras, normalizar
from partida import MAX_TENTATIVAS, Historico, Partida


def apresentar(tela: Interface) -> None:
    tela.digitar(
        f"Seja bem-vindo ao jogo [bold]LETRIMAX[/]! Você terá [bold]{MAX_TENTATIVAS}[/] "
        "chances para adivinhar a [bold]PALAVRA SECRETA[/], "
        f"que tem [bold]{TAMANHO}[/] letras."
    )
    tela.digitar(
        "A cada palavra digitada você verá sua palavra novamente, "
        "mas algumas letras estarão pintadas.\n"
        "[green]C A[/] [bold]U[/] [yellow]S A[/]"
    )
    tela.perguntar(
        "No exemplo anterior, o [bold]C[/] e o primeiro [bold]A[/] "
        "estão na palavra e na posição correta, pois estão na cor verde.\n"
        "As letras [bold]S[/] e o outro [bold]A[/] estão na posição errada, "
        "mas estão na palavra.\n"
        "E a letra [bold]U[/] não está na palavra."
    )
    tela.digitar("[green]C A M A S[/]\nNesse caso, a palavra foi descoberta.")
    tela.perguntar("Já vou avisando, parece simples, mas não é.")


def jogar(tela: Interface, palavra: str, aceitas: set[str]) -> Partida:
    partida = Partida(palavra)
    while not partida.acabou:
        numero = partida.tentativas + 1
        palpite = tela.pedir_palpite(f"{numero}/{MAX_TENTATIVAS} - ", aceitas)
        tela.mostrar_palpite(palpite, partida.tentar(palpite))

    if partida.acertou:
        tela.digitar(f"Você acertou a [bold]PALAVRA SECRETA[/]! [bold]{palavra}[/]")
    else:
        tela.digitar(
            "Suas tentativas acabaram.\n"
            f"A [bold]PALAVRA SECRETA[/] era [bold]{palavra}[/]"
        )
    return partida


def jogar_partidas(tela: Interface, palavras: list[str]) -> Historico:
    """Joga até o usuário parar, sem repetir palavra enquanto houver outras."""
    historico = Historico()
    aceitas = {normalizar(palavra) for palavra in palavras}
    sorteio: list[str] = []

    while True:
        if not sorteio:
            if historico.partidas:
                tela.digitar("Infelizmente as palavras acabaram.")
                if not tela.confirmar("Deseja reiniciar o jogo?"):
                    return historico
            sorteio = palavras.copy()
            shuffle(sorteio)

        historico.partidas.append(jogar(tela, sorteio.pop(), aceitas))

        if tela.confirmar("Quer ver seu placar?"):
            for nome, total in historico.placar.items():
                tela.digitar(f"{nome}: {total}")
        tela.digitar("")
        if not tela.confirmar("Quer jogar mais uma vez?"):
            return historico


def main() -> int:
    tela = Interface()
    try:
        palavras = carregar_palavras()
    except FileNotFoundError:
        tela.digitar(
            f'Erro: verifique se o arquivo "{ARQUIVO.name}" '
            "está na mesma pasta que o programa."
        )
        return 1

    try:
        apresentar(tela)
        tela.escolher_velocidade()
        tela.perguntar("\nAperte enter para começar ")
        historico = jogar_partidas(tela, palavras)
        if tela.confirmar("Quer salvar o histórico do jogo em um arquivo .json?"):
            tela.digitar(f"Histórico salvo em [bold]{salvar(historico)}[/].")
        tela.digitar("\nObrigado por ter jogado [bold]LETRIMAX[/]!")
    except (KeyboardInterrupt, EOFError):
        tela.console.print("\nAté a próxima!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
