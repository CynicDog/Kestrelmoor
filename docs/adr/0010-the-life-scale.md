# 0010. The life company's scale, time window and invariants

Status: accepted, 2026-12-26

## Context

The life company (0009) is generated, as the rest of the world is, from a scale factor. Its tables differ by
orders of magnitude: 34 products, 780,000 policies, 12.6 million instalments. Its history is long; the queries
people ask of it are of the last few years.

## Decision

- **Scale factor 1 is the company as it stands on its business date, 30 November 2026** (the next business day,
  1 December 2026, is open): about 515,000 parties, 780,000 policies issued since 2005 of which about 465,000 in
  force, and 87 million rows in all across 101 tables. `life/out/scale.md` gives every table's rows at SF 0.01, 0.1,
  1 and 10, and an estimate of its size.
- A table is **fixed** or it **scales**. Reference data (products, versions, benefits, rates, risk tables, funds and
  prices, codes, the calendar, parameters, the organisation, reinsurers and treaties, the chart of accounts, IFRS 17
  groups, collection runs) is the same at every scale; everything about parties, policies and money scales linearly.
- **Windows.** Master tables keep everything since 2005. The large history tables keep a window, range-partitioned
  by month: instalments, commission, reinsurance settlements, journal lines, annuity payments, contacts and the
  audit and access logs from January 2024; unit transactions from January 2023; policy, party and loan history,
  alterations, documents and claim payments from January 2019; valuation snapshots from December 2025. Each window
  runs to December 2026, one month past the business date.
- **References.** Between master and transaction tables they are declared foreign keys; into and out of a
  partitioned table they are kept by the application (`lref` in the model), so the bulk loads run, and the
  generator's checks hold them instead. A reference from the portal into KMLIF01 is always by a number people read
  (party, policy, application, product), never by a key.
- **Invariants the generator must keep at every scale**, and test:
  1. every policy has a schedule of instalments from its commencement to its paid-to date or its end, and its
     status agrees with them (lapsed only after the grace period of an unpaid instalment);
  2. 13-month persistency of regular-premium policies is 85 to 90 per cent, 25-month 76 to 82, and lapses fall in
     the first three years;
  3. a returned direct debit carries an ISO 20022 reason; every collection run's count and control sum equal its
     instalments';
  4. the units of a policy's fund never go below zero, and every unit transaction prices at that day's fund price;
  5. sums assured above a treaty's retention are ceded, and above the automatic binding limit were underwritten by
     the reinsurer;
  6. every journal balances, debit equal to credit, and the month's postings tie to their source tables;
  7. a policy's monthly valuation snapshot belongs to its IFRS 17 group, and an onerous group has a loss component
     and no contractual service margin;
  8. no rate from 21 December 2012 differs by gender; no question asks for a genetic test; exit tax is taken at the
     rate in force on the payout's date;
  9. a complaint's acknowledgement and final response, and a data subject request's answer, keep the timelines
     `life/WORLD.md` gives, except the ones planted late and logged;
  10. reruns are byte-identical for a seed and a scale factor.

## Consequences

At SF 1 the life company is about 26 GB in the database, enough to make partition pruning, statistics and the
choice of join show; SF 0.01 (1.1 million rows, 80 MB as CSV, made in about 20 seconds) runs on a laptop and in CI.

The rows are made by `tools/life_generate.py`, a random stream a table from the seed and the table's name, every row
checked against the model as it is written (types, not null, keys, codes, references); `tools/life_invariants.py`
tests the ten invariants above on the files, as any reader of them would. The rows declared in the model are what the
generator makes: exact for a fixed table, measured at SF 0.1 for the rest. The journal posts collections by run and
product family, as a subledger sends them, so it grows more slowly than the scale factor.
