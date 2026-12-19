# 0007. Nothing real: no real person's or company's values, anywhere, checked on every commit

Status: accepted, 2026-12-19; a rule that does not bend

## Decision

Everything in Kestrelmoor is invented: the company, its people, customers, brokers, reinsurers, systems and every
number. No real person's or real company's private values may appear in its files, its commit messages or its
commit identities. Real laws, regulators, standards, places and public reference data (UN/LOCODE, HS codes, ISO
currencies) are named as they are. Identifiers follow the canon's rules: valid under their standards, owned by
nobody (LEI prefix `KM00`, bank codes `KMOR` and `KMRB`, `.example` domains).

## How it is enforced

- `tools/guard.py`, run by the hooks in `.githooks` (`git config core.hooksPath .githooks`) and by CI:
  - public rules: no e-mail address outside the reserved `.example` domains, no absolute home-directory path, and
    commits signed only with noreply addresses;
  - private patterns: the very values to keep out, one regular expression a line, kept **outside** the repository
    in `~/.config/kestrelmoor/guard.txt` (CI reads them from the secret `KESTRELMOOR_GUARD`). A contributor without
    the file cannot commit.
- A finding names the file, the line and the rule, never the matched value.
- `--history` checks every commit's message and identity; CI runs it on every push.
