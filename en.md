<div align="center">

# LETRIMAX

_A Wordle-inspired word guessing game for the terminal._

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white)
[![License MIT](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)

🇺🇸 English | [🇧🇷 Português](README.md)

</div>

## About

The goal is to discover a **secret 5-letter word** in up to **6 attempts**. After each attempt, the game uses colors to show which letters are correct and where:

- 🟩 **Green**: right letter in the right place
- 🟨 **Yellow**: right letter in the wrong place
- ⬜ **No color**: the letter is not in the word

The words and the interface are in Portuguese.

![A round of LETRIMAX in the terminal, with four attempts and colored letters](docs/capa.webp)

## Features

- Secret 5-letter word, in Portuguese, with up to 6 attempts.
- Colored letters to show correct ones and wrong positions.
- Text typing speed of your choice.
- Score at the end of each round.

## Installation

### Requirements

- Python 3.13 or later
- `uv` (or `pip`)

> [!NOTE]
> The word list (`br-utf8.txt`) must be in the same folder as `main.py`. It has few five-letter words. If you know a better source, please open an [issue](https://github.com/davi-furtado/LETRIMAX/issues).

### Steps

```bash
git clone https://github.com/davi-furtado/LETRIMAX.git
cd LETRIMAX
uv sync
```

Or with `pip`:

```bash
pip install rich unidecode
```

## Usage

Start the game with `uv run main.py` or, if you installed with `pip`, `python main.py`. Then:

1. Choose the typing speed.
2. Type valid 5-letter words until you get it right or run out of attempts.
3. See your score at the end of each round.

## Reference

FEOFILOFF, Paulo. _br-utf8.txt – Lista de palavras do português brasileiro_. São Paulo: Instituto de Matemática e Estatística da Universidade de São Paulo, 2025. [Available here](https://www.ime.usp.br/~pf/dicios). Accessed: Aug. 9, 2025.

## Development

The whole game is in `main.py`, and the words come from `br-utf8.txt`. The dependencies are listed in `pyproject.toml`: [rich](https://github.com/Textualize/rich), for the colors, and [unidecode](https://pypi.org/project/Unidecode/), to ignore accents.

## Release history

There are no published releases yet. Every change is in the [commit history](https://github.com/davi-furtado/LETRIMAX/commits/main).

## Contributing

Found a bug or have an idea? Open an [issue](https://github.com/davi-furtado/LETRIMAX/issues). To send a change:

1. [Fork](https://github.com/davi-furtado/LETRIMAX/fork) the repository.
2. Create a branch: `git checkout -b my-change`.
3. Commit your change: `git commit -m "Describe the change"`.
4. Push the branch: `git push origin my-change`.
5. Open a pull request.

## Authors

- [Davi Reis Furtado](https://github.com/davi-furtado)

## License

Distributed under the MIT license. See the [LICENSE](LICENSE) file.
