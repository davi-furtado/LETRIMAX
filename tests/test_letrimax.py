import io
import json

import pytest
from rich.console import Console

import main
from historico import salvar
from interface import Interface, ler_tempo
from palavras import ARQUIVO, carregar_palavras, normalizar
from partida import Historico, Partida, Situacao, avaliar

C, F, A = Situacao.CERTA, Situacao.FORA_DO_LUGAR, Situacao.AUSENTE


@pytest.fixture
def tela(monkeypatch):
    """Interface sem espera, que lê as respostas de `tela.respostas`."""
    console = Console(file=io.StringIO(), highlight=False, width=200)
    interface = Interface(console, tempo=0)
    interface.respostas = []
    monkeypatch.setattr(console, "input", lambda: interface.respostas.pop(0))
    return interface


def escrito(tela):
    return tela.console.file.getvalue()


@pytest.mark.parametrize(
    ("palpite", "secreta", "esperado"),
    [
        ("CAMAS", "CAMAS", [C, C, C, C, C]),
        ("CAUSA", "CAMAS", [C, C, A, F, F]),
        # só há um A na palavra secreta, e ele já está no lugar
        ("ARARA", "TERRA", [A, F, A, C, C]),
        ("LLAMA", "CALOR", [F, A, F, A, A]),
    ],
)
def test_avaliar(palpite, secreta, esperado):
    assert avaliar(palpite, secreta) == esperado


def test_partida_acaba_no_acerto_ou_na_sexta_tentativa():
    partida = Partida("LIMÃO")
    partida.tentar("LIMAO")
    assert partida.acertou and partida.acabou

    partida = Partida("LIMÃO")
    for _ in range(6):
        assert not partida.acabou
        partida.tentar("CAMAS")
    assert partida.acabou and not partida.acertou


def test_marcacao_nao_aparece_na_tela(tela):
    tela.digitar("Jogo [bold]LETRIMAX[/]\nem [green]duas[/] linhas")
    assert escrito(tela) == "Jogo LETRIMAX\nem duas linhas\n"


def test_cores_chegam_ao_terminal():
    console = Console(
        file=io.StringIO(), force_terminal=True, color_system="standard", _environ={}
    )
    Interface(console, tempo=0).mostrar_palpite("CAUSA", [C, C, A, F, F])
    saida = console.file.getvalue()
    assert "\x1b[32mC\x1b[0m" in saida
    assert "\x1b[33mS\x1b[0m" in saida


def test_palpite_maior_que_cinco_letras_e_recusado(tela):
    tela.respostas = ["camaspqr", "cãmas"]
    assert tela.pedir_palpite("1/6 - ", {"CAMAS"}) == "CAMAS"
    assert "Palavra não identificada" in escrito(tela)


def test_confirmar_mostra_as_opcoes_e_repete(tela):
    tela.respostas = ["", "talvez", " sim"]
    assert tela.confirmar("Continuar?")
    assert escrito(tela).count("Continuar? [S/N] ") == 3


@pytest.mark.parametrize(("entrada", "tempo"), [("", 0.05), ("0,1", 0.1), ("0", 0)])
def test_ler_tempo(entrada, tempo):
    assert ler_tempo(entrada) == tempo


@pytest.mark.parametrize("entrada", ["abc", "-1", "1.5", "nan", "inf"])
def test_ler_tempo_recusa(entrada):
    with pytest.raises(ValueError):
        ler_tempo(entrada)


def test_velocidade_recusada_volta_a_perguntar(tela):
    tela.respostas = ["0.001", "n", "0", "s"]
    tela.escolher_velocidade()
    assert tela.tempo == 0
    assert tela.respostas == []


def test_lista_de_palavras():
    palavras = carregar_palavras()
    assert len(palavras) > 1000
    assert all(len(normalizar(palavra)) == 5 for palavra in palavras)
    assert ARQUIVO.is_absolute()


def test_historico_nao_sobrescreve(tmp_path):
    historico = Historico([Partida("LIMÃO", 2, True), Partida("CAMAS", 6, False)])
    primeiro, segundo = salvar(historico, tmp_path), salvar(historico, tmp_path)
    assert (primeiro.name, segundo.name) == (
        "historico_letrimax.json",
        "historico_letrimax_1.json",
    )
    assert json.loads(primeiro.read_text(encoding="utf-8")) == [
        {"Vitórias": 1, "Derrotas": 1},
        {"palavra": "LIMÃO", "tentativas": 2, "acertou": True},
        {"palavra": "CAMAS", "tentativas": 6, "acertou": False},
    ]


def test_jogo_inteiro(tela, monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(main, "Interface", lambda: tela)
    monkeypatch.setattr(main, "carregar_palavras", lambda: ["LIMÃO"])
    tela.respostas = ["", "", "0", "s", "", "limao", "s", "s", "s"]
    # acerta, vê o placar, joga de novo e reinicia as palavras, que acabaram
    tela.respostas += ["limão", "n", "n", "s"]
    assert main.main() == 0
    assert tela.respostas == []
    assert "Vitórias: 1" in escrito(tela)
    assert "[bold]" not in escrito(tela)
    dados = json.loads((tmp_path / "historico_letrimax.json").read_text("utf-8"))
    assert dados[0] == {"Vitórias": 2, "Derrotas": 0}


def test_ctrl_c_sai_sem_erro(tela, monkeypatch):
    def interromper():
        raise KeyboardInterrupt

    monkeypatch.setattr(main, "Interface", lambda: tela)
    monkeypatch.setattr(tela.console, "input", interromper)
    assert main.main() == 0
    assert "Até a próxima!" in escrito(tela)
