"""Tests for the PRAHARAJA scheme (Purnnachandra Odia Bhashakosha)."""

from __future__ import annotations

import unicodedata

import pytest

from odiatranslit import (
    from_praharaja,
    from_roman,
    to_praharaja,
    to_roman,
    transliterate,
)
from odiatranslit.cli import main

# Headwords as spelled in the dictionary.
HEADWORDS: list[tuple[str, str]] = [
    ("କ୍ଷେତ ଉଜାଡ଼ିବା", "Ksheta ujāṟḍ̠ibā"),
    ("ଗଢ଼ାଇବା", "Gaṟḍ̠ẖāibā"),
    ("ଓଡ଼ଙ୍ଗଳ", "Oṟḍ̠aṅgaḻa"),
    ("ଇଅଁଳା", "Iañḻā"),
    ("କଇଁଚ", "Kaiñcha"),
    ("କଷ୍ଟାର୍ଥତା", "Kashṭārthatā"),
    ("ଶକଟାହ୍ୱା", "Ṡakaṭāhwā"),
    ("ଶାସନ", "Ṡāsana"),
    ("ସମ୍ମାନ", "Sammāna"),
    ("ରଅଣୀ", "Ra-aṇī"),
    ("ରଇଜଳା", "Raijaḻā"),
    ("ୟାକୁ", "Yāku"),
    ("ଡଅଁର", "Ḍa-añra"),
    ("ଢମଣା", "Ḍhamaṇā"),
    ("ଅଞ୍ଜଳି", "An̄jaḻi"),
    ("ଋଷିପଞ୍ଚମୀ", "Ṛushipan̄chamī"),
    ("ଅଁଟଁ", "Añṭañ"),
    ("ଘର", "Ghara"),
    ("ଛେଳି", "Chheḻi"),
    ("ଝିଅ", "Jhia"),
    ("ଠାକୁର", "Ṭhākura"),
    ("ଯମ", "J̄ama"),
    ("କୃଷ୍ଣ", "Kṛushṇa"),
    ("ଦୁଃଖ", "Duḥkha"),
    ("ଚୈତନ୍ୟ", "Cha̲i̱tanya"),
    ("ଗୌର", "Ga̲u̲ra"),
    ("ସଂକାଶ", "Saṁkāṡa"),
]


def nfc(text: str) -> str:
    return unicodedata.normalize("NFC", text)


@pytest.mark.parametrize(("odia", "roman"), HEADWORDS)
def test_matches_dictionary_headwords(odia: str, roman: str) -> None:
    assert to_praharaja(odia, capitalize=True) == nfc(roman)


@pytest.mark.parametrize(("odia", "roman"), HEADWORDS)
def test_decodes_dictionary_headwords(odia: str, roman: str) -> None:
    assert from_praharaja(roman) == nfc(odia)
    assert from_praharaja(nfc(roman).lower()) == nfc(odia)


def test_default_is_lowercase() -> None:
    assert to_praharaja("ଯମ") == nfc("j̄ama")


def test_capitalize_each_line() -> None:
    assert to_praharaja("ଘର\nଯମ", capitalize=True) == nfc("Ghara\nJ̄ama")


@pytest.mark.parametrize(
    ("style", "expected"),
    [("dictionary", "oṟḍ̠iā"), ("plain", "orḍiā"), ("dot", "oṛiā")],
)
def test_rra_styles(style: str, expected: str) -> None:
    assert to_praharaja("ଓଡ଼ିଆ", rra_style=style) == nfc(expected)


def test_rha_styles() -> None:
    assert to_praharaja("ଗଢ଼ା", rra_style="plain") == nfc("garḍhā")
    assert to_praharaja("ଗଢ଼ା", rra_style="dot") == nfc("gaṛhā")


def test_hyphen_between_a_and_a() -> None:
    assert to_praharaja("ଅଅ") == "a-a"
    assert to_praharaja("କଇ") == "kai"


def test_hyphen_inside_word_is_a_boundary() -> None:
    assert from_praharaja("Shaṭ-ka") == "ଷଟ୍କ"


def test_digits() -> None:
    assert to_praharaja("୧୨") == "12"
    assert to_praharaja("୧୨", reversible=True) == "୧୨"


@pytest.mark.parametrize(
    "text",
    [
        "ସ୍ହ",
        "କ୍ହ",
        "ଚ୍ହ",
        "ଡ୍ହ",
        "ଅଅ",
        "ଜଗନ୍ନାଥ",
        "well-known ଘର -- x",
        "Hello ଗୌର!\nଯମ",
        "୧୨୩",
        "ଋଷିପଞ୍ଚମୀ ଓଡ଼ଙ୍ଗଳ ଗଢ଼ାଇବା",
    ],
)
def test_reversible_round_trip(text: str) -> None:
    encoded = to_praharaja(text, reversible=True)
    assert from_praharaja(encoded) == nfc(text)


def test_reversible_round_trip_with_capitalize() -> None:
    encoded = to_praharaja("ଯମ ଶାସନ", reversible=True, capitalize=True)
    assert from_praharaja(encoded) == "ଯମ ଶାସନ"


def test_generic_api_matches_shortcuts() -> None:
    assert to_roman("ଶାସନ", "PRAHARAJA") == to_praharaja("ଶାସନ")
    assert from_roman("ṡāsana", "PRAHARAJA") == from_praharaja("ṡāsana")
    assert transliterate("ଯମ", "PRAHARAJA", capitalize=True) == nfc("J̄ama")
    assert transliterate("ṡāsana", "PRAHARAJA", reverse=True) == "ଶାସନ"


def test_invalid_options() -> None:
    with pytest.raises(ValueError):
        to_roman("ଓଡ଼ିଆ", "ISO15919", rra_style="plain")
    with pytest.raises(ValueError):
        to_roman("ଓଡ଼ିଆ", "ITRANS", capitalize=True)
    with pytest.raises(ValueError):
        to_praharaja("ଓଡ଼ିଆ", reversible=True, rra_style="dot")
    with pytest.raises(ValueError):
        to_praharaja("ଓଡ଼ିଆ", rra_style="bold")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        transliterate("x", "PRAHARAJA", reverse=True, capitalize=True)


def test_other_schemes_unchanged() -> None:
    assert to_roman("ଓଡ଼ିଆ") == "ōṛiā"
    assert to_roman("କଅ", "ITRANS", reversible=True) == "ka_a"
    assert to_roman("ନମସ୍କାର", "Hunterian") == "namaskara"


def test_cli(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["ଯମ", "-s", "PRAHARAJA", "--capitalize"]) == 0
    assert capsys.readouterr().out == nfc("J̄ama") + "\n"

    assert main(["ଓଡ଼ିଆ", "-s", "PRAHARAJA", "--rra-style", "plain"]) == 0
    assert capsys.readouterr().out == nfc("orḍiā") + "\n"

    assert main(["-r", "Ṡāsana", "-s", "PRAHARAJA"]) == 0
    assert capsys.readouterr().out == "ଶାସନ\n"


@pytest.mark.parametrize(
    "argv",
    [
        ["x", "--capitalize"],
        ["x", "-s", "PRAHARAJA", "-r", "--capitalize"],
        ["x", "-s", "PRAHARAJA", "--reversible", "--rra-style", "dot"],
    ],
)
def test_cli_rejects_bad_options(argv: list[str]) -> None:
    with pytest.raises(SystemExit):
        main(argv)
