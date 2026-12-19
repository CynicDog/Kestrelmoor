# 0001. Scale factor 1 is the 2025 canon, and the canon is never edited here

Status: accepted, 2026-12-19

## Context

Kestrelmoor began as the enterprise corpus of fuzzydocs (`fixtures/insurer`, imported at commit `2f41c61`, see
`PROVENANCE.md`). Its documents quote `facts.json`, which a simulator writes and a checker holds every document to.
Growing the world to enterprise size must not leave the documents quoting figures the data no longer gives.

## Decision

- `canon/` is the world as imported: the charter (`WORLD.md`, `STANDARDS.md`, `WRITING.md`), the 2025 facts
  (`facts.json`), the registry of systems and columns (`registry/`) and the business dictionary
  (`glossary/`: the Enterprise Business Dictionary's 838 terms, and the corpus's test glossary). Its files are kept byte for byte; `canon/CHECKSUMS.sha256` and
  `tools/check_estate.py` fail any edit.
- Scale factor 1 is the company those facts describe: €309,757,588 gross written premium in 2025, five portfolios,
  617 staff. Whatever generator Kestrelmoor gets reproduces them to the cent at SF 1. Other scale factors keep the
  same shapes and invariants at other sizes.
- A correction to the canon is a decision recorded here first, then made in fuzzydocs and imported again.

## Consequences

Every later piece (lakehouse, catalog, documents, question/SQL pairs) can be checked against one answer key.
Decisions that amend the canon's reading (0004, 0005) live beside it, not inside it.
