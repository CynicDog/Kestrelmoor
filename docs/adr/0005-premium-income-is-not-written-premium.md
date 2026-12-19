# 0005. 수입보험료 is premium income, not written premium

Status: accepted, 2026-12-19

## Context

The canon's test glossary (`canon/glossary/business-terms.json`) lists "Written Premium" among the synonyms of
수입보험료. The fuzzydocs built-in dictionary gives "written premium" to Gross Written Premium (원수보험료). A
dictionary in which one synonym names two concepts breaks its own rule: one concept, one name.

## Decision

- 원수보험료 is Gross Written Premium, and keeps the synonym "Written Premium".
- 수입보험료 is premium income: premium recognised in the period. Its English synonym is "Premium Income"; "Written
  Premium" is not one of its synonyms.
- The Enterprise Business Dictionary (`canon/glossary/enterprise-business-dictionary.json`) has no term
  수입보험료, but its Korean note on Gross Written Premium calls Solvency II's written premium 수입보험료. Kestrelmoor
  writes 원수보험료 there.
- The canon files stay as imported (0001). Kestrelmoor's own glossary, built in stage 4, applies this decision, and
  the change is listed there against the canon.
