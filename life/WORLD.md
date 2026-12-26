# Kestrelmoor Life DAC

The life sister company of Kestrelmoor Insurance DAC, acquired in 2026 ([0009](../docs/adr/0009-kestrelmoor-life.md)).
Everything here is invented: the company, its people, customers, sellers, products, rates and every number
([0007](../docs/adr/0007-nothing-real.md)). The law it follows is real; where a rule below is the company's own
choice and not the law's, it says so.

## The company

| | |
|---|---|
| Legal name | Kestrelmoor Life DAC (a designated activity company under the Companies Act 2014) |
| Former name | Tullyvane Life Assurance DAC, founded 2005; renamed 1 November 2026 |
| Authorisation | Life assurance undertaking under the European Union (Insurance and Reinsurance) Regulations 2015, supervised by the Central Bank of Ireland |
| Owner | Kestrelmoor Holdings Limited (100%) since 30 September 2026, as is Kestrelmoor Insurance DAC |
| Registered office | 4 Gannet Quay, Dublin 2, with its sister company; operations and the contact centre in Limerick |
| Staff | about 1,150 users of its systems: underwriting, claims, customer service, finance and actuarial, IT, and the direct sales force's managers |
| Business date | 30 November 2026 closed; 1 December 2026 open (`LFREF.BUS_DAY`) |
| Reporting | IFRS 17: the general measurement model for protection and annuities, the variable fee approach for unit-linked and with-profits business, the premium allocation approach for one-year group schemes; Solvency II standard formula |
| Web and mail | kestrelmoor.example (RFC 2606 reserved domain) |

## What it sells

Twelve product families, 34 products since 2005, each in a Solvency II line of business (Delegated Regulation
(EU) 2015/35, Annex I, lines 29 to 32) and an IFRS 17 portfolio.

| Family | What | Solvency II | IFRS 17 | Open |
|---|---|---|---|---|
| TA Term assurance | level or convertible life cover, single or joint life, with specified illness and waiver riders | 32 Other life | GMM | yes |
| MP Mortgage protection | decreasing life cover a lender requires (Consumer Credit Act 1995, s. 126), assigned to the lender | 32 Other life | GMM | yes |
| WL Whole of life | guaranteed or reviewable cover for life, often written in trust to meet inheritance tax | 32 Other life | GMM | yes |
| SI Specified illness | stand-alone cover on diagnosis of a listed illness, with partial and children's benefits | 29 Health (similar to life) | GMM | yes |
| IP Income protection | a monthly income after a deferred period of 4 to 52 weeks, to retirement age, taxed through PAYE | 29 Health (similar to life) | GMM | yes |
| HC Hospital cash | a daily amount for nights in hospital | 29 Health (similar to life) | GMM | closed 2019 |
| SP Savings plan | regular or single premium unit-linked savings, 28 funds | 31 Unit-linked | VFA | yes |
| EN Endowment | with-profits savings with reversionary and terminal bonuses, policy loans | 30 With profits | VFA | closed 2012 |
| PN Pension | personal pensions, PRSAs, executive pensions, personal retirement bonds, ARFs, unit-linked | 31 Unit-linked | VFA | yes |
| AN Annuity | lifetime annuities bought at retirement, level or escalating, with a guarantee and a spouse's share | 32 Other life | GMM | yes |
| GL Group life | death-in-service cover for employers' schemes, renewed yearly | 32 Other life | PAA | yes |
| GI Group income protection | employers' income protection schemes, renewed yearly | 29 Health (similar to life) | PAA | yes |

Rates are unisex from 21 December 2012 (Court of Justice, C-236/09, *Test-Achats*); policies written before keep
their gendered rates. Rates differ by smoker status, age, term and, for income protection, occupation class 1 to 4.

## How it sells

| Channel | Who | Share of new policies 2026 |
|---|---|---:|
| DS Direct sales force | employed financial advisers in eight branches, paid salary and bonus | 22% |
| TA Tied agents | self-employed agents tied to the company, paid commission | 9% |
| BA Bancassurance | staff of Kestrel Mercantile Bank plc, selling mortgage protection and savings beside the bank's mortgages | 24% |
| BK Brokers | about 1,800 independent broker firms, by far the most for protection and pensions | 33% |
| DR Direct | the contact centre and the portal, for term and mortgage protection quoted online | 9% |
| CS Corporate schemes | group life and income protection through employee benefit consultants | 3% |

Every seller is qualified under the Central Bank's Minimum Competency Code (QFA, CFP or APA), or works supervised
until they are. The sales organisation is head office, three divisions by channel, regions, areas and branches, 180
units in all (`LFAGY.ORG_UNIT`). Commission is a percentage of the first year's premium, then of each premium, or a
trail on the fund; an initial commission is clawed back if the policy lapses within its clawback months.

## The policy's life

1. **Quote and application.** A seller or the portal quotes; the application names the policyholder, one or two
   lives assured, the payer, and any assignee or trustees, and is signed electronically (eIDAS: simple, advanced or
   qualified).
2. **Disclosure.** The Consumer Insurance Contracts Act 2019 requires the questions to be specific and in plain
   language; the applicant answers them, conditions are coded in ICD-10. No question asks for a genetic test or
   its result (Disability Act 2005, Part 4).
3. **Underwriting.** Rules accept most cases automatically within the non-medical limits; others go to an
   underwriter, the chief medical officer, or the reinsurer above its automatic binding limit. Evidence is a GP
   report, a nurse screening, blood tests, an ECG, a tele-interview or a financial questionnaire. Decisions:
   standard, loaded (a percentage or a per mille extra), with an exclusion, postponed, declined.
4. **Issue.** The policy (`KL`, the year and eight digits) starts; a cooling-off period follows, in which the
   policyholder may cancel and be refunded (Directive 2009/138/EC, Art. 186, allows 14 to 30 days; the company
   gives 30).
5. **Collection.** Premiums are collected monthly by SEPA direct debit on a day from 1 to 28 under the company's
   creditor identifier, the first as `FRST`, then `RCUR`; a mandate unused for 36 months expires. A returned debit
   carries its ISO 20022 reason (`AC04` account closed, `AM04` insufficient funds, `MD06` refund requested and
   others) and is tried once more. The 1% levy on life premiums (Stamp Duties Consolidation Act 1999, s. 124B) is
   added, except to pensions and reinsurance.
6. **Arrears and lapse.** A missed premium starts a grace period of 30 days (the company's rule), with a notice,
   a reminder and a warning; then the policy lapses, or for a with-profits policy with value becomes paid-up or
   takes an automatic loan. A lapsed policy can be reinstated within twelve months, the arrears paid and the health
   questions asked again.
7. **Servicing.** Alterations: bank, frequency, indexation each year (the company offers the consumer price
   index, at least 3% and at most 10%), sums assured, riders, ownership, assignment and its release, trusts,
   funds and switches, premium holidays, paid-up, conversion. Each is recorded before and after.
8. **Ending.** Expiry, maturity, death claim, surrender (a unit-linked or with-profits policy pays its value less
   any early encashment charge; investment policies pay **exit tax** on the gain: 41% to 2025, 38% in 2026, 35%
   from 1 January 2027), transfer of a pension, or lapse.

## Claims

Death, terminal illness, specified illness (partial and children's benefits), income protection, hospital cash,
waiver of premium, accidental death and maturity. A claim is notified, its documents collected (death certificate,
grant of probate, coroner's report, medical reports, payslips for income), assessed in steps, sometimes
investigated, and decided. Where a misstatement is found the remedy is proportionate (CICA 2019): the claim is paid
in full, in proportion to the premium that would have been charged, or on the terms that would have applied, and
the policy is avoided only for a fraudulent misstatement. Income claims pay monthly after the deferred period, with
income tax and USC deducted under PAYE, reviewed regularly and stepped down for a partial return to work.

## Annuities and pensions

An annuity in payment pays monthly or yearly, taxed under PAYE, while a certificate of existence is returned each
year. Approved retirement funds carry an imputed distribution each year: 4% from age 61, 5% from 71, 6% for funds
above €2 million (the company records the rate; the law sets it). Pensions record the normal retirement age, the
employer and its contribution, and Revenue's approval reference.

## Reinsurance

Protection is reinsured on each life, the old book through **Halvard Re SE** and **Cairnmore Re AG** (the sister
company's reinsurers) and, since 2015, **Wrenfield Life Re plc** as lead of the surplus treaty. Treaties: a quota
share of new protection business, a surplus treaty above a retention of €500,000 a life, and a catastrophe excess of
loss over all lives. Above each treaty's automatic binding limit the reinsurer underwrites the case first. Accounts
are settled quarterly.

## Finance and valuation

A life chart of 72 accounts, each with its IFRS 17 line. Contracts are grouped by portfolio (the product family),
annual cohort and profitability (onerous, no significant risk of becoming onerous, other: IFRS 17 paragraphs 14 to
24). Each month every policy is valued: unit fund, surrender value, best estimate liability, risk adjustment,
contractual service margin, loss component (`LFACC.VAL_SNAPSHOT`, one year kept).

## Customers and their rights

- Customers in vulnerable circumstances are flagged and handled with care (the Central Bank's Consumer
  Protection Regulations 2025, S.I. No. 81 of 2025, in force from 24 March 2026).
- Complaints are acknowledged within 5 business days, updated every 20 and answered within 40 (the timelines of the
  2012 Consumer Protection Code, kept by the company as its own rules); a customer who stays dissatisfied may go to
  the Financial Services and Pensions Ombudsman.
- Data subject requests are answered within a month, extendable by two more where complex (GDPR, Article 12(3)).
  Every look at a party's personal data by staff is logged with its purpose.
- The PPS number is never stored, only its hash and a masked form; account numbers are masked and hashed; card
  numbers are never seen, only the payment provider's token.

## Systems

| System | Database | What |
|---|---|---|
| Administration | `KMLIF01`, Db2 11.5 | thirteen schemas: `LFREF` reference and operations, `LFPTY` parties, `LFPRD` products, `LFAGY` distribution, `LFCOM` commission, `LFNB` new business, `LFPOL` policies, `LFBIL` billing, `LFCLM` claims, `LFRI` reinsurance, `LFACC` finance, `LFSVC` service, `LFAUD` audit |
| Portal and app | `KMLDG01`, PostgreSQL 16 | `lfdig`: online accounts, sign-ins, identity checks, quotes, application drafts, signatures, inquiries, notifications, cookie consents |
| Lakehouse | `KMBRZ01` | bronze copies `B_LF*` of every schema, change by change (planned) |

The two were built by different teams and look it: `POL_NO CHAR(12)` and `POL_STAT_CD` in Db2, `policy_no` and
`boolean` in PostgreSQL, the portal joined to the administration system only by numbers people read. The model and
the dictionary in English and Korean are [`model/`](model) and [`out/data-dictionary.md`](out/data-dictionary.md).

## Identifiers

| Identifier | Form | Example |
|---|---|---|
| Party | `P` and nine digits | `P004127730` |
| Application | `KA`, the year, eight digits | `KA2600418822` |
| Policy | `KL`, the year of issue, eight digits | `KL1900271456` |
| Claim | `KC`, the year, eight digits | `KC2600009311` |
| Seller | `A` and six digits | `A031207` |
| Staff user | `L` and five digits | `L00417` |
| SEPA creditor identifier | `IE`, check digits, `ZZZ`, a national number, invented | |
| Mandate reference (UMR) | `KML-`, the party number, a sequence | `KML-P004127730-02` |
| IBAN | ISO 13616, bank code `KMOR` as the sister company's, which no bank uses | |
| Reinsurer LEI | ISO 17442 with prefix `KM00`, which no issuer uses | |
| Email, phone | on `.example` domains; numbers from no real range | |
| IP address | the documentation ranges (RFC 5737, RFC 3849) | |

## Parameters

`LFREF.BUS_PARM` holds the values that change by date: the cooling-off days (30), the grace days (30), the
reinstatement months (12), the levy (1%), the exit tax rate (41%, 38% from 2026, 35% from 2027), the ARF imputed
distribution rates, the loan limit (90% of surrender value), the policy loan rate, the indexation floor and cap, the
complaint timelines, the non-medical limits by age, the retention.

## Scale

At scale factor 1, about 515,000 parties, 780,000 policies (465,000 in force on the business date), 11.5 million
instalments and 87 million rows in 101 tables; every table's rows at each scale are in [`out/scale.md`](out/scale.md),
the rules that hold at every scale in [0010](../docs/adr/0010-the-life-scale.md). `tools/life_generate.py` makes the rows,
one CSV file a table, and `tools/life_invariants.py` checks them against those rules.
