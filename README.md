# Kestrelmoor

A made-up non-life insurer, built to be explored the way a real one is: its source systems, its data warehouse and
catalog, its monthly close, its audits, and the questions people ask of its data. Everything is invented: the company,
its people, customers, brokers and every number (see [Nothing real](docs/adr/0007-nothing-real.md)).

**Kestrelmoor Insurance DAC** is an Irish non-life insurer in Dublin, with a claims centre in Cork and a
**Netherlands branch in Rotterdam** that writes marine cargo through brokers. In 2025 it wrote €309.8m of gross
premium across five portfolios (private motor, household, commercial property, SME liability, marine cargo) on
about 400,000 policies, with 617 staff. Its legacy policy system is being replaced by a new platform (Project Larch),
its claims, finance and HR systems each have their own databases, and its books balance: IFRS 17, Solvency II and a
general ledger whose trial balance nets to zero.

Since 30 September 2026 it has a sister company: **Kestrelmoor Life DAC**, an Irish life assurer bought by the same
holding company ([0009](docs/adr/0009-kestrelmoor-life.md)). It sells term, mortgage protection, whole of life,
specified illness, income protection, savings, pensions, annuities and group schemes through its own advisers, tied
agents, a bank partner, brokers and the web, and its systems keep history to 2005: about 780,000 policies and 89
million rows at scale factor 1, in a Db2 administration system and a PostgreSQL portal, documented column by column
in English and Korean ([`life/`](life/WORLD.md)).

## Where it is going

The aim is a world big and honest enough for data warehousing, BI, AI and text-to-SQL work:

- **Enterprise-modelled databases** under one naming standard: every schema name is unique across all databases
  (`DATABASE.SCHEMA`), so it maps onto Unity Catalog and Snowflake without translation.
- **Kimball marts** over a **Data Vault** silver layer in a medallion lakehouse, with a **data catalog** across every
  layer: a bilingual business glossary (English and Korean), owners, domains, lineage, classifications, contracts.
- **Departments that run the books**: accounting, finance, actuarial, underwriting, claims, reinsurance and
  distribution, each owning steps of a monthly close that reconciles.
- **Evidence an auditor can test**: controls, access and change logs, reconciliations, a data-quality register, the
  DORA register, and exercises shaped like real inspections.
- **Thick volumes** from a scale factor: keyed, parallel, reproducible generation; a clock that advances day by day
  with change-data-capture batches; planted defects, each logged; invariants that hold at every scale.

The research behind this, with sources, is in [docs/research](docs/research): how sample companies, benchmarks and
synthetic-data methods are built and what text-to-SQL needs ([Fictional enterprise worlds at
scale](docs/research/Fictional%20enterprise%20worlds%20at%20scale.md)), and what supervisors and auditors require of an
insurer's books and systems, in the EU, Ireland, the Netherlands, Korea and elsewhere ([Insurer bookkeeping and
audit rules](docs/research/Insurer%20bookkeeping%20and%20audit%20rules.md)).

## Build order

| Stage | What | Done when |
|---|---|---|
| **0. Canon and rules** | the canon imported unchanged, the estate under the naming standard, the decisions, the guard | every schema name unique; every 2025 schema mapped; canon as imported; branch book rebuilds |
| **0b. The life company** | the life company's charter, model, DDL for Db2, PostgreSQL and Spark, dictionary and scale table ([0009](docs/adr/0009-kestrelmoor-life.md), [0010](docs/adr/0010-the-life-scale.md)) | the model holds together; its outputs rebuild; the DDL loads in Db2 11.5, PostgreSQL 16 and Spark 4.2 |
| **0c. The life company's rows** (this commit) | the life company's generator, every table at any scale factor, one CSV file a table; the ten invariants of [0010](docs/adr/0010-the-life-scale.md) checked on its files | the invariants hold at SF 0.01 and a rerun gives the same files byte for byte |
| 1. Generator core | keyed generation for every source system at any scale factor; the marine book grown to the canon | SF 1 reproduces the 2025 facts; reruns byte-identical; invariants at SF 0.01 and 10 |
| 2. Lakehouse and Kimball | bronze, Data Vault silver, gold conformed dimensions and the first facts | gold totals equal the generator's |
| 3. Clock and close | daily CDC batches, the monthly close by department, planted defects and control failures | twelve closes in a row reconcile |
| 4. Catalog and semantics | the bilingual glossary, metric and semantic views, lineage, contracts | every gold column tied to a term |
| 5. Documents | documents generated from rows, each figure checked | no unchecked figure |
| 6. Text-to-SQL suite | verified question/SQL pairs in several dialects, ambiguous and held-out sets | a public dev set; a private test set |

## What is here

| Path | What |
|---|---|
| [`canon/`](canon) | the 2025 world as imported, never edited here ([0001](docs/adr/0001-scale-factor-1-is-the-canon.md)): the charter `WORLD.md`, house rules for documents `STANDARDS.md` and `WRITING.md`, the 2025 figures `facts.json`, the registry of systems, tables, columns, relations and sensitive columns `registry/`, the business dictionary `glossary/` (838 terms in English and Korean, with definitions, formulas, sources and the Korean 공통표준 mapping; and the corpus's 18-term test glossary) |
| [`estate/estate.json`](estate/estate.json) | the estate under the naming standard: 18 databases and 83 schemas, each kept, renamed, acquired or planned ([0003](docs/adr/0003-one-schema-name-one-database.md)) |
| [`estate/business.json`](estate/business.json) | the business in three levels: 6 divisions (대분류), 33 domains (중분류) and 53 subjects (소분류); every schema in one domain, whatever its database, and every table defined here in one subject ([0011](docs/adr/0011-three-levels-of-business.md)) |
| [`life/`](life) | Kestrelmoor Life DAC: its charter `WORLD.md`; its model `model/` (code lists, the Db2 administration system, the PostgreSQL portal, the words names are built from); and `out/`, written from it: DDL for Db2, PostgreSQL and the Spark bronze layer, the code rows, the catalogue and sensitive columns in the registry's layout, the data dictionary in English and Korean, and rows and size at each scale factor |
| [`branches/netherlands/`](branches/netherlands) | the Rotterdam branch's marine cargo book, 2023–2025: brokers, ports, assureds, open covers, certificates, claims and their ledger, exchange rates; its generator and its output for Db2 and Spark ([0006](docs/adr/0006-the-marine-book-and-its-volume.md)) |
| [`docs/adr/`](docs/adr) | the decisions |
| [`docs/research/`](docs/research) | the two research reports |
| [`tools/`](tools) | `check_estate.py` (stage 0's tests), `life_model.py` (checks the life model and writes `life/out`), `life_generate.py` and `life_invariants.py` (the life company's rows, and the invariants they keep) and `guard.py` (the rule that nothing real gets in) |

## Running

```sh
python3 branches/netherlands/generate/seed.py   # the branch book, into branches/netherlands/out
python3 tools/life_model.py                     # the life model checked, then life/out written
python3 tools/check_estate.py                   # canon unchanged, names unique, registry mapped, book and life rebuild
python3 tools/life_generate.py                  # the life company's rows at SF 0.01, into life/data/sf0.01
python3 tools/life_invariants.py --rerun        # 0010's ten invariants on them, and a rerun byte for byte
```

The branch book loads into Db2 (`out/ddl-db2.sql`, `out/rows-db2.sql`; schema `KM` today, `KMMAR01.MAR` under the
standard) and into Spark (`out/ddl-spark.sql`, `out/rows-spark.sql`). Its Db2 database is meant to be created under
Oracle compatibility (`DB2_COMPATIBILITY_VECTOR=ORA`), where `''` is `NULL` and a `DATE` holds a time.

The life company's DDL loads into Db2 (`life/out/ddl-db2-kmlif01.sql`, then `rows-db2-codes.sql`), PostgreSQL
(`ddl-postgresql-kmldg01.sql`) and Spark with Delta (`ddl-spark-bronze.sql`, under a `KMBRZ01` catalog). Its rows
come with the generator (stage 1).

## Contributing

Every commit is checked so that nothing real enters ([0007](docs/adr/0007-nothing-real.md)):

```sh
git config core.hooksPath .githooks
git config user.email "<id>+<login>@users.noreply.github.com"   # commits carry a noreply address
mkdir -p ~/.config/kestrelmoor && $EDITOR ~/.config/kestrelmoor/guard.txt
```

`guard.txt` lists, one regular expression a line, the real names, handles, addresses and company names that must
never appear. It stays outside the repository; CI reads the same list from the `KESTRELMOOR_GUARD` secret.

## Licence

Apache License 2.0, as the corpus it comes from. See `PROVENANCE.md`.
