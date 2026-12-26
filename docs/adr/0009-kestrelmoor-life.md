# 0009. Kestrelmoor Life DAC: a life sister company, acquired in 2026

Status: accepted, 2026-12-26

## Context

The world is a non-life insurer: annual policies, five portfolios, the premium allocation approach. Life assurance
holds the domain a non-life book cannot show: policies that run for decades, underwriting with medical evidence and
disclosures, monthly premiums collected by SEPA direct debit and returned with reason codes, persistency, unit funds
priced daily, with-profits bonuses, surrender values and policy loans, annuities in payment, pensions with their tax
rules, claims paid as a lump sum or as an income, reinsurance on each life, and IFRS 17's general model with a
contractual service margin. A life company's volumes are of another order: one policy carries hundreds of
instalments.

Kestrelmoor Insurance DAC is authorised for non-life only. Under Solvency II a life undertaking is authorised
separately, so life cover belongs to a sister company.

## Decision

- **Kestrelmoor Life DAC**, an Irish life assurance undertaking in Dublin, is a second subsidiary of Kestrelmoor
  Holdings Limited (the canon's owner of Kestrelmoor Insurance DAC). It was **Tullyvane Life Assurance DAC**, a
  closed-to-growth Irish life company founded in 2005; the holding company agreed to buy it in April 2026, the
  Central Bank approved the change of control, the purchase **completed on 30 September 2026** and the company took
  its new name on 1 November 2026. Its charter is [`life/WORLD.md`](../../life/WORLD.md).
- It came with its own systems, which keep their own design: the administration system **KMLIF01** (Db2, thirteen
  `LF*` schemas, upper-case abbreviated names) and the customer portal **KMLDG01** (PostgreSQL, schema `LFDIG`,
  lower-case whole words), built by different teams. They were renamed into the naming standard (0003) at
  completion; `estate/estate.json` marks them `acquired`, and their bronze copies (`KMBRZ01.B_LF*`) `planned`.
- Its systems hold history back to 2005: the acquired company's own past, which no 2025 document speaks of, so it may
  reach back (0002). Nothing of it changes a 2025 fact of Kestrelmoor Insurance DAC: the canon stays as imported
  (0001), and the life company's figures are reported separately, never inside the 2025 non-life facts.
- The model, every table and column in English and Korean with keys, references, code lists and personal data
  classes, is [`life/model`](../../life/model); `tools/life_model.py` checks it and writes the DDL for Db2, PostgreSQL
  and Spark, the code rows, the catalogue, the dictionary and the scale table into `life/out`.
  `tools/check_estate.py` fails when `life/out` is not what the model writes.
- The domain's design takes inspiration from the open demo of a Korean life insurer `jazzlian/lifeins_demo`
  (BSD-3-Clause): its breadth of domains, its scale and its kind of invariants. Nothing is copied; the company, its
  products, law, codes, identifiers and names are Irish and invented (`PROVENANCE.md`).

## Consequences

- The group has two undertakings, two sets of books and one lakehouse; group-level reporting (two IFRS 17
  approaches, two solvency calculations) becomes real work in gold.
- The acquisition is a migration story of its own: party matching across the two companies, a portal that knows
  customers only by party number, codes that differ from the non-life systems' (policy status `IF`/`LP`/`SR` beside
  `ACT`/`CNX`), all mapped in silver, never removed.
- Data is generated in a later commit (0010 fixes its scale and its rules); this one fixes the design.
