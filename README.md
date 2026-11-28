# Odia Transliterate

[![Tests](https://github.com/srinibashsamal/odiatranslit/actions/workflows/tests.yml/badge.svg)](https://github.com/srinibashsamal/odiatranslit/actions/workflows/tests.yml)
[![PyPI](https://img.shields.io/pypi/v/odiatranslit.svg)](https://pypi.org/project/odiatranslit/)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://pypi.org/project/odiatranslit/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-Source-black?logo=github)](https://github.com/srinibashsamal/odiatranslit)
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_red.svg)](https://odiatranslitor.streamlit.app/)
[![Last commit](https://img.shields.io/github/last-commit/srinibashsamal/odiatranslit)](https://github.com/srinibashsamal/odiatranslit/commits)

Convert [Odia](https://en.wikipedia.org/wiki/Odia_script) text to [Roman (Latin)](https://en.wikipedia.org/wiki/Latin_alphabet) script and back, in pure Python.

Supports four romanisation schemes, works in both directions, and can
round-trip text without any loss.

```python
>>> from odiatranslit import to_roman, from_roman
>>> to_roman("ଓଡ଼ିଆ ଭାଷା")
'ōṛiā bhāṣā'
>>> from_roman("namaskAra", "ITRANS")
'ନମସ୍କାର'
```

## Features

- **Two directions**: Odia → Roman with `to_roman`, Roman → Odia with `from_roman`
- **Four schemes**: ISO 15919, Hunterian, ITRANS and PRAHARAJA
- **Lossless round-trip** for ISO 15919, ITRANS and PRAHARAJA with `reversible=True`
- **Mixed text is safe**: English words, numbers and punctuation pass through untouched
- **Command-line tool** included
- **No dependencies**, fully type-hinted

## Installation

```bash
pip install odiatranslit
```

Requires Python 3.10 or later.

## Schemes

| Scheme                                                                 | Best for                                    | Example: ଓଡ଼ିଆ ଭାଷା | Reversible |
| ---------------------------------------------------------------------- | ------------------------------------------- | ------------------- | ---------- |
| [`ISO15919`](https://en.wikipedia.org/wiki/ISO_15919) (default)        | Academic writing, citations, catalogues     | `ōṛiā bhāṣā`        | Yes        |
| [`ITRANS`](https://en.wikipedia.org/wiki/ITRANS)                       | Typing Odia on an English keyboard          | `o.DiA bhAShA`      | Yes        |
| `PRAHARAJA`                                                            | Matching the Purnnachandra Odia Bhashakosha | `oṟḍ̠iā bhāshā`      | Yes        |
| [`Hunterian`](https://en.wikipedia.org/wiki/Hunterian_transliteration) | Names, places, URLs, search                 | `oria bhasha`       | No (lossy) |

### About PRAHARAJA

PRAHARAJA follows the romanisation used in [G. C. Praharaj](https://ova.gov.in/en/Author?aid=PlMW4XJubZU=)'s
_Pūrṇṇachandra Oṟḍ̠iā Bhāshākosha_ (Cuttack, 1931–1940), as published by
[Digital Dictionaries of South Asia](https://dsal.uchicago.edu/dictionaries/praharaj/).
The dictionary has no published key, so the letter table was derived from
its headwords.

| Odia      | ଯ   | ଶ   | ଷ   | ଞ   | ଁ   | ଂ   | ଳ   | ୃ   | ୈ   | ୌ   | ଡ଼  | ଢ଼  |
| --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PRAHARAJA | j̄   | ṡ   | sh  | n̄   | ñ   | ṁ   | ḻ   | ṛu  | a̲i̱  | a̲u̲  | ṟḍ̠  | ṟḍ̠ẖ |

## Usage

### Odia → Roman

```python
from odiatranslit import to_roman

to_roman("ଓଡ଼ିଆ")  # 'ōṛiā'
to_roman("ନମସ୍କାର", "Hunterian")  # 'namaskara'
to_roman("ନମସ୍କାର", "ITRANS")  # 'namaskAra'
```

### Roman → Odia

```python
from odiatranslit import from_roman

from_roman("namaskāra")  # 'ନମସ୍କାର'
from_roman("namaskAra", "ITRANS")  # 'ନମସ୍କାର'
from_roman("jesan", "Hunterian")  # 'ଜେସନ୍'
```

### One function for both directions

```python
from odiatranslit import transliterate

transliterate("ଓଡ଼ିଆ")  # 'ōṛiā'
transliterate("namaskAra", "ITRANS", reverse=True)  # 'ନମସ୍କାର'
```

### Scheme shortcuts

| Odia → Roman                                                                     | Roman → Odia           |
| -------------------------------------------------------------------------------- | ---------------------- |
| `to_iso15919(text, reversible=False)`                                            | `from_iso15919(text)`  |
| `to_itrans(text, reversible=False)`                                              | `from_itrans(text)`    |
| `to_praharaja(text, reversible=False, rra_style="dictionary", capitalize=False)` | `from_praharaja(text)` |
| `to_hunterian(text)`                                                             | `from_hunterian(text)` |

```python
from odiatranslit import to_itrans, from_itrans

to_itrans("ନମସ୍କାର")  # 'namaskAra'
from_itrans("namaskAra")  # 'ନମସ୍କାର'
```

### PRAHARAJA options

```python
from odiatranslit import to_praharaja, from_praharaja

to_praharaja("ଯମ")                          # 'j̄ama'
to_praharaja("ଯମ", capitalize=True)         # 'J̄ama'
to_praharaja("ଓଡ଼ିଆ")                        # 'oṟḍ̠iā'  (dictionary, default)
to_praharaja("ଓଡ଼ିଆ", rra_style="plain")     # 'orḍiā'
to_praharaja("ଓଡ଼ିଆ", rra_style="dot")       # 'oṛiā'
to_praharaja("ରଅଣୀ")                         # 'ra-aṇī'
from_praharaja("Gaṟḍ̠ẖāibā")                 # 'ଗଢ଼ାଇବା'
```

- `rra_style` sets how ଡ଼ / ଢ଼ are written: `"dictionary"` (`ṟḍ̠` / `ṟḍ̠ẖ`),
  `"plain"` (`rḍ` / `rḍh`) or `"dot"` (`ṛ` / `ṛh`). Only `"dictionary"`
  converts back exactly, so it is the only style allowed with `reversible=True`.
- `capitalize=True` capitalises the first letter of each line, as in the
  dictionary headwords. Output is lowercase by default.
- `from_praharaja` accepts both capitalised and lowercase input.

### Lossless round-trip

Pass `reversible=True` when you need to get the exact original text back.
Anything that could be misread is escaped.

```python
text = "ଜଗନ୍ନାଥ Puri"

roman = to_roman(text, "ITRANS", reversible=True)  # 'jagannAtha _{Puri_}'
assert from_roman(roman, "ITRANS") == text

roman = to_roman(text, "PRAHARAJA", reversible=True)    # 'jagannātha -{Puri-}'
assert from_roman(roman, "PRAHARAJA") == text
```

`reversible` works with ISO 15919, ITRANS and PRAHARAJA. Hunterian merges
several letters (for example ଣ, ଞ and ନ all become `n`), so it cannot be
reversed exactly.

### With pandas

```python
df["name_roman"] = df["name_odia"].map(to_hunterian)
```

## Command line

```bash
odiatranslit "ଓଡ଼ିଆ"                     # ōṛiā
odiatranslit "ନମସ୍କାର" -s Hunterian       # namaskara
odiatranslit -r "namaskAra" -s ITRANS    # ନମସ୍କାର
odiatranslit "ଯମ" -s PRAHARAJA --capitalize        # J̄ama
odiatranslit "ଓଡ଼ିଆ" -s PRAHARAJA --rra-style plain  # orḍiā
odiatranslit -i input.txt -o output.txt
echo "ଜଗନ୍ନାଥ" | odiatranslit
```

| Option            | Description                                                |
| ----------------- | ---------------------------------------------------------- |
| `text`            | Text to convert (reads from `-i` or stdin if omitted)      |
| `-s`, `--scheme`  | `ISO15919` (default), `Hunterian`, `ITRANS` or `PRAHARAJA` |
| `-r`, `--reverse` | Convert Roman → Odia                                       |
| `--reversible`    | Escape output so it converts back exactly                  |
| `--rra-style`     | PRAHARAJA only: `dictionary` (default), `plain` or `dot`   |
| `--capitalize`    | PRAHARAJA only: capitalise the first letter of each line   |
| `-i`, `--input`   | Read from a UTF-8 file                                     |
| `-o`, `--output`  | Write to a file instead of the screen                      |

## Notes

- Odia digits (୦–୯) become ASCII digits in Hunterian, and in ITRANS and
  PRAHARAJA unless `reversible=True`. ISO 15919 keeps them as they are.
- ଡ଼ and ଢ଼ have their own spellings: `ṛ`/`ṛh` (ISO), `.D`/`.Dh` (ITRANS),
  `ṟḍ̠`/`ṟḍ̠ẖ` (PRAHARAJA), `r`/`rh` (Hunterian).
- PRAHARAJA uses `-` as its separator. It always hyphenates `a` + `a`
  (ରଅଣୀ → `ra-aṇī`), as the dictionary does, and in reversible mode adds a
  hyphen wherever two letters could be misread. A hyphen inside a word is
  read as a boundary, so `Shaṭ-ka` decodes to ଷଟ୍କ.
- ITRANS also accepts common alternatives such as `aa` for `A` and `ii` for `I`.
- Hunterian decoding is best-effort. Where a spelling is shared, the most
  common Odia letter is chosen.

## Development

```bash
pip install -e ".[dev]"
pytest              # unit tests + docstring examples
ruff check .
mypy
```

## Project layout

```
odiatranslit/
├── odiatranslit/
│   ├── __init__.py      # public exports
│   ├── api.py           # public functions
│   ├── _engine.py       # internal encoder / decoder
│   ├── schemes.py       # letter tables for each scheme
│   ├── cli.py           # command-line tool
│   └── py.typed
├── tests/
│   ├── test_transliterate.py
│   └── test_praharaja.py
├── pyproject.toml
├── LICENSE
└── README.md
```

## Acknowledgements

- The letter tables and transliteration engine are adapted from
  [OpenOdia](https://github.com/soumendrak/openodia) (MIT License).
- The PRAHARAJA scheme is derived from G. C. Praharaj's _Purnnachandra Odia
  Bhashakosha_, as published by
  [Digital Dictionaries of South Asia](https://dsal.uchicago.edu/dictionaries/praharaj/),
  University of Chicago.

## Contributing

Bug reports and suggestions are welcome. Please
[open an issue](https://github.com/srinibashsamal/odiatranslit/issues)
with the input text, the scheme used, and the output you expected.

## License

MIT. See [LICENSE](LICENSE).
