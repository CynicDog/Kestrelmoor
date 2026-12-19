# 0006. The marine book: today's branch tables are a teaching cut; stage 1 grows them to the canon

Status: accepted, 2026-12-19

## Context

`branches/netherlands` holds the Rotterdam branch's marine cargo book for 2023 to 2025: 37 assureds, 121 open
covers, 1,851 certificates, 94 claims and their ledger, built around the 2025 bordereau sample of the canon. For
2025 it has 657 certificates and about €0.2m of premium. The canon's marine portfolio for 2025 has 1,385 policies,
€17,800,000 gross written premium and claims incurred of €11,163,774.

## Decision

- In Kestrelmoor a marine **policy** is an open cover or a single-voyage policy; a **certificate** is a declaration
  of one shipment under an open cover. The canon's 1,385 policies are covers, and the certificates under them are
  many more.
- Today's tables are declared the marine book's **teaching cut** (the Lite scale): every row keeps its keys and
  values, and `tools/check_estate.py` proves they rebuild byte for byte.
- Stage 1 grows the 2025 marine book to the canon at scale factor 1 (1,385 policies, €17.8m, the claims the facts
  imply), and the earlier years in proportion, keeping the teaching cut as its subset.
- The branch keeps its own keys and codes (claim `KMC-25-0001` in `CHAR(12)`, status `O`/`C`), different from the
  claims system's (`KM-MAR-2025-000123`, `OP`/`CL`/`RO`). The difference is real integration work, mapped in silver,
  not an error to remove.
