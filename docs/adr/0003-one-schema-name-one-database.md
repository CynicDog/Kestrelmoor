# 0003. One schema name, one database: `DATABASE.SCHEMA`

Status: accepted, 2026-12-19; in the world, effective 1 February 2026

## Context

The 2025 estate has seven servers. Most schema names already name one place (`PAS`, `CLM`, `gl`, `ifrs17`), but
some are generic (`LARCH01.core`, `KMDW01.silver`, `KMDW01.gold`) and the branch's marine database is
`KESTREL.KM`, off the `KM<code>01` pattern. Lineage, grants, catalogs and text-to-SQL all suffer when a schema name
needs its database to be understood.

## Decision

- Every schema name is unique across all databases, compared without case. A schema name alone identifies its
  database; every object has the three-part name `DATABASE.SCHEMA.OBJECT`.
- Databases are named `KM<two to four letters>01`; `LARCH01` keeps its programme's name.
- This maps one to one onto Unity Catalog (`catalog.schema.table`) and Snowflake (`database.schema.object`): a
  Kestrelmoor database is a catalog, or a Snowflake database, of the same name.
- The lakehouse has one database per layer (`KMBRZ01` bronze, `KMSLV01` silver, `KMGLD01` gold), so that grants alone
  keep analysts out of bronze. Bronze schemas are `B_<source schema>`; silver `S_*`; gold `G_*`.
- The rule holds within an environment. Non-production copies suffix the database only (`KMGLD01_DEV.G_CLM`), or
  live in another metastore or account.
- Renames: `LARCH01.core`, `billing`, `migration` → `LCORE`, `LBILL`, `LMIG`; `KESTREL.KM` → `KMMAR01.MAR`;
  `KMDW01.silver` → `KMSLV01.S_RV`; `KMDW01.gold` → `KMGLD01.G_CONF`. Every other 2025 schema keeps its name.

`estate/estate.json` holds the estate under the rule; `tools/check_estate.py` proves every name unique and every
2025 schema mapped.

## Consequences

The Netherlands branch's tables keep their names inside `KMMAR01.MAR`. The 2025 documents and SQL keep the old names
(0002). New schemas must pick a name no database uses.
