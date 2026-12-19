# 0002. The world grows forward in time: additions are dated after 31 December 2025

Status: accepted, 2026-12-19

## Context

The 2025 documents describe a company: its systems, channels, people and events. New systems (an evidence layer,
a distribution platform, the lakehouse split into layers) and new channels would contradict them if they were placed
in 2025.

## Decision

Anything Kestrelmoor adds that a 2025 document could contradict is dated on or after 1 January 2026, and arrives the
way a real company's changes arrive: a project, a go-live, a migration, a renamed system. The world's clock runs
forward from the canon (as Wide World Importers' daily simulation does); history before 2026 is not rewritten.
Additions that no 2025 document speaks of (for example the Netherlands branch's ledger of claim movements) may
reach back, provided they agree with the facts.

## Consequences

The naming standard (0003) takes effect on 1 February 2026; the 2025 documents keep the names that were true then,
and the rename map in `estate/estate.json` links the two.
