# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-11-28

### Added

- `PRAHARAJA` romanisation scheme, based on the spelling used in
  G. C. Praharaj's _Purnnachandra Odia Bhashakosha_ (Cuttack, 1931–1940), as
  published by [Digital Dictionaries of South Asia](https://dsal.uchicago.edu/dictionaries/praharaj/).
  The letter table was derived from the dictionary's headwords, for example
  ଯ → `j̄`, ଶ → `ṡ`, ଷ → `sh`, ଞ → `n̄`, ଁ → `ñ`, ଂ → `ṁ`, ଳ → `ḻ`,
  ୃ → `ṛu`, ୈ → `a̲i̱`, ୌ → `a̲u̲`, ଡ଼ → `ṟḍ̠` and ଢ଼ → `ṟḍ̠ẖ`.
- Scheme shortcuts `to_praharaja()` and `from_praharaja()`.
- `rra_style` option for PRAHARAJA that sets how ଡ଼ / ଢ଼ are written:
  `"dictionary"` (`ṟḍ̠` / `ṟḍ̠ẖ`, default), `"plain"` (`rḍ` / `rḍh`) or
  `"dot"` (`ṛ` / `ṛh`).
- `capitalize` option for PRAHARAJA that capitalises the first letter of each
  line, as in the dictionary headwords. Output is lowercase by default.
- `reversible=True` support for PRAHARAJA, using `-` as the separator and
  `-{...-}` to quote non-Odia text.
- `--rra-style` and `--capitalize` command-line options.
- `RRA_STYLES` and the `RraStyle` type are now exported.
- Tests for PRAHARAJA in `tests/test_praharaja.py`, checked against
  dictionary headwords.

### Changed

- `to_roman()` and `transliterate()` accept the new `rra_style` and
  `capitalize` keyword arguments. Existing calls are unaffected.

### Notes

- PRAHARAJA always hyphenates `a` + `a` (ରଅଣୀ → `ra-aṇī`), as the dictionary
  does.
- `from_praharaja()` accepts both capitalised and lowercase input.
- Only the default `rra_style="dictionary"` converts back exactly, so
  `"plain"` and `"dot"` cannot be used with `reversible=True`.
- ଌ, ୠ, ୡ, ଵ and ଽ were not found in the dictionary. They use `ḷu`, `ṝu`,
  `ḹu`, `v` and `'` to stay consistent with the rest of the scheme.

## [0.1.0] - 2026-11-17

First public release.

### Added

- `to_roman()` and `from_roman()` for converting Odia to Roman script and back.
- Three romanisation schemes: ISO 15919 (default), Hunterian and ITRANS.
- `transliterate()` to convert in either direction with one function
  (`reverse=True` for Roman → Odia).
- Scheme shortcuts: `to_iso15919()`, `from_iso15919()`, `to_hunterian()`,
  `from_hunterian()`, `to_itrans()` and `from_itrans()`.
- `reversible=True` option for an exact round-trip in ISO 15919 and ITRANS.
  Ambiguous letter pairs get a separator (`:` or `_`) and non-Odia text is
  quoted as `:{...:}` or `_{..._}`.
- Mixed-language text support: English words, numbers and punctuation pass
  through unchanged.
- Odia digit handling: kept in ISO 15919, converted to ASCII in Hunterian and
  in ITRANS (unless `reversible=True`).
- Common ITRANS alternative spellings such as `aa`, `ii`, `uu` and `R^i`.
- `odiatranslit` command-line tool with `--scheme`, `--reverse`,
  `--reversible`, `--input` and `--output` options.
- Type hints throughout, with a `py.typed` marker.
- Example scripts in `examples/` and a test suite in `tests/`.

### Notes

- Hunterian is lossy by design (for example ଣ, ଞ and ନ all become `n`), so
  converting it back to Odia is best-effort.
- The letter tables and transliteration engine are adapted from
  [OpenOdia](https://github.com/soumendrak/openodia) (MIT License).

[Unreleased]: https://github.com/srinibashsamal/odiatranslit/compare/v0.1.1...HEAD
[0.1.1]: https://github.com/srinibashsamal/odiatranslit/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/srinibashsamal/odiatranslit/releases/tag/v0.1.0
