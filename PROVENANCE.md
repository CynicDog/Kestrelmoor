# Provenance

## canon/

Imported unchanged from fuzzydocs (Apache-2.0), `fixtures/insurer`, at commit `2f41c61`:

| Here | There |
|---|---|
| `canon/WORLD.md`, `canon/STANDARDS.md`, `canon/WRITING.md` | `fixtures/insurer/WORLD.md`, `STANDARDS.md`, `WRITING.md` |
| `canon/facts.json` | `fixtures/insurer/world/facts.json` |
| `canon/registry/*` | `fixtures/insurer/world/registry/*` |
| `canon/glossary/business-terms.json` | `fixtures/insurer/glossary.test.json`: the 18-term test glossary of the corpus |
| `canon/glossary/enterprise-business-dictionary.json` | the built-in Enterprise Business Dictionary, `src/page/interface/terms/enterprise.js` and `enterprise/*.js`: 838 terms, English and Korean, written as data by `tools/import_dictionary.mjs` |

`canon/CHECKSUMS.sha256` holds each file's SHA-256 as imported. Paths inside the canon (for example
`tools/fixtures/insurer/simulate.mjs`) are fuzzydocs paths.

## branches/netherlands/

`source/marine-bordereau-2025.json` is fuzzydocs' `fixtures/insurer/world/samples/marine-bordereaux.json` at the same
commit: the branch's 229 certificates of 2025. Everything else in the branch book is made up by its generator
(`generate/seed.py`, `generate/history.py`), with fixed random seeds.

## docs/research/

Two research reports written for this repository in December 2026; each claim carries its source.
