# 0011. Three levels of business: 대분류, 중분류, 소분류

Status: accepted, 2026-12-26

## Context

Catalogs, grants, ownership and reports all need to say which part of the business a table belongs to. The estate
(0003) names every schema uniquely, but a database says where data is kept, not what it is about: one database holds
the finance schemas, another the lakehouse's gold marts for every department, and the same business (claims, say)
has a source schema, a bronze copy and a gold mart in three databases.

## Decision

- The business is classified in three levels, kept in `estate/business.json`:
  - **division** (대분류): non-life insurance, life insurance, finance and actuarial, corporate services, data and IT,
    risk, security and audit;
  - **domain** (중분류): a business such as claims, marine cargo or actuarial;
  - **subject** (소분류): a group of tables within a domain, such as reserves, payments and recoveries.
- A schema maps to a domain. Every schema of the estate belongs to exactly one domain, whatever its database: the
  domain, not the database, says what a schema is about. A domain holds its source schemas and their bronze, silver
  and gold copies (claims: `CLM`, `B_CLM`, `G_CLM`, `claims_mart`; actuarial: `ACT`, `G_ACT`).
- Every table the repository defines is in exactly one subject of its schema's domain. A planned schema's tables get
  their subjects when the stage that builds them lands.
- Each level has a code, an English name and a Korean name. Codes are unique across all three levels.

`tools/check_estate.py` proves every schema in one domain and every table in one subject.

## Consequences

Grants and ownership can be given at any level (a division, a domain, a subject) and read down to schemas and
tables. A new schema must name its domain when it is added to the estate; a new table its subject.
