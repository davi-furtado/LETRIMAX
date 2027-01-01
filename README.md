<div align="center">

# LETRIMAX

_Jogo de adivinhação de palavras inspirado no Wordle, no terminal._

<img src="docs/icons/python.svg" width="48" height="48" alt="Python" title="Python" />
<img src="docs/icons/json.svg" width="48" height="48" alt="JSON" title="JSON" />

[![Licença MIT](docs/icons/licenca-mit.svg)](LICENSE)

🇧🇷 Português | [🇺🇸 English](en.md)

</div>

## Sobre

O objetivo do jogo é descobrir a **palavra secreta de 5 letras** em até **6 tentativas**. A cada tentativa, o jogo mostra quais letras estão corretas e em qual posição, utilizando cores para facilitar a visualização:

- 🟩 **Verde**: letra correta na posição correta
- 🟨 **Amarelo**: letra correta na posição errada
- ⬜ **Sem cor**: letra não está na palavra

![Rodada do LETRIMAX no terminal, com quatro tentativas e as letras coloridas](docs/capa.webp)

## Funcionalidades

- Palavra secreta de 5 letras, em português, com até 6 tentativas.
- Letras coloridas para mostrar acertos e posições erradas.
- Velocidade de digitação do texto à sua escolha.
- Placar ao final de cada rodada.

## Instalação

### Requisitos

- Python 3.13 ou mais novo
- `uv` (ou `pip`)

> [!NOTE]
> A lista de palavras (`br-utf8.txt`) precisa ficar na mesma pasta do `main.py`. Ela tem poucas palavras de cinco letras. Se você conhece uma fonte melhor, por favor, abra uma [issue](https://github.com/davi-furtado/LETRIMAX/issues).

### Passo a passo

```bash
git clone https://github.com/davi-furtado/LETRIMAX.git
cd LETRIMAX
uv sync
```

Ou com o `pip`:

```bash
pip install rich unidecode
```

### Com Docker

Em vez dos passos acima, com o [Docker](https://docs.docker.com/get-started/get-docker/) instalado, rode na pasta do projeto:

```bash
docker build -t letrimax .
docker run -it --name letrimax letrimax
```

O `-it` é necessário, porque o jogo é controlado pelo teclado. Para jogar de novo, use `docker start -ai letrimax`. O histórico salvo fica dentro do contêiner: copie-o com `docker cp letrimax:/app/historico_letrimax.json .`.

## Como usar

Inicie o jogo com `uv run main.py` ou, se instalou com o `pip`, `python main.py`. Depois:

1. Escolha a velocidade de digitação.
2. Digite palavras de 5 letras válidas até acertar ou acabar as tentativas.
3. Veja seu placar ao final de cada rodada.

## Referência

FEOFILOFF, Paulo. _br-utf8.txt – Lista de palavras do português brasileiro_. São Paulo: Instituto de Matemática e Estatística da Universidade de São Paulo, 2025. [Disponível aqui](https://www.ime.usp.br/~pf/dicios). Acesso em: 09 ago. 2025.

## Desenvolvimento

Rode os testes com `uv run pytest` e formate o código com `uv run black .`.

As dependências ficam em `pyproject.toml`: [rich](https://github.com/Textualize/rich), para as cores, e [unidecode](https://pypi.org/project/Unidecode/), para ignorar os acentos.

### Estrutura

Gerada com o [PyleTree](https://github.com/davi-furtado/pyletree) (`pyletree -git -d -n -i "docs/icons/*"`); os comentários foram acrescentados à mão:

```text
LETRIMAX/
├── docs/
│   ├── icons/    # imagens deste README e os links delas
│   └── capa.webp
├── tests/        # testes automáticos
│   └── test_letrimax.py
├── .dockerignore
├── .editorconfig
├── .gitattributes
├── .gitignore
├── br-utf8.txt   # lista de palavras
├── Dockerfile    # imagem Docker
├── en.md         # este README em inglês
├── historico.py  # gravação do histórico em JSON
├── interface.py  # tudo o que o jogo escreve e lê no terminal
├── LICENSE
├── main.py       # apresentação, partidas e perguntas ao jogador
├── palavras.py   # leitura da lista e retirada dos acentos
├── partida.py    # regras: comparação das letras, tentativas e placar
├── pyproject.toml
├── README.md
└── uv.lock
```

## Histórico de versões

Ainda não há versões publicadas. Todas as mudanças estão no [histórico de commits](https://github.com/davi-furtado/LETRIMAX/commits/main).

## Como contribuir

Encontrou um erro ou tem uma ideia? Abra uma [issue](https://github.com/davi-furtado/LETRIMAX/issues). Para enviar uma mudança:

1. Faça um [fork](https://github.com/davi-furtado/LETRIMAX/fork) do repositório.
2. Crie um branch: `git checkout -b minha-mudanca`.
3. Faça o commit: `git commit -m "Descreva a mudança"`.
4. Envie o branch: `git push origin minha-mudanca`.
5. Abra um pull request.

## Autores

- [Davi Reis Furtado](https://github.com/davi-furtado)

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE).
