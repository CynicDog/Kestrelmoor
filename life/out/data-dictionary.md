# Kestrelmoor Life DAC: data dictionary

Written by `tools/life_model.py` from `life/model`. Every table of the administration system (KMLIF01, Db2) and the portal (KMLDG01, PostgreSQL), each column in English and Korean, its key, what it refers to, its code list and whether it holds personal data. Rows are at scale factor 1 ([scale.md](scale.md)). A reference in *italics* is kept by the application, not declared.

101 tables, 994 columns, 172 references, 138 code lists.

| Database | Schema | What | 한글 | Tables | Rows at SF 1 |
|---|---|---|---|---:|---:|
| KMLIF01 | [`LFREF`](#lfref) | Reference and operations | 기준정보·운영 | 8 | 42,218 |
| KMLIF01 | [`LFPTY`](#lfpty) | Parties | 고객 | 7 | 5,904,800 |
| KMLIF01 | [`LFPRD`](#lfprd) | Products, rates and funds | 상품·요율·펀드 | 13 | 406,394 |
| KMLIF01 | [`LFAGY`](#lfagy) | Distribution | 판매조직 | 5 | 24,680 |
| KMLIF01 | [`LFCOM`](#lfcom) | Commission | 수수료 | 3 | 3,742,760 |
| KMLIF01 | [`LFNB`](#lfnb) | New business and underwriting | 청약·인수심사 | 7 | 10,565,046 |
| KMLIF01 | [`LFPOL`](#lfpol) | Policies and servicing | 계약·보전 | 17 | 23,577,900 |
| KMLIF01 | [`LFBIL`](#lfbil) | Billing | 수납 | 6 | 14,079,480 |
| KMLIF01 | [`LFCLM`](#lfclm) | Claims | 보험금 | 7 | 1,489,200 |
| KMLIF01 | [`LFRI`](#lfri) | Reinsurance | 재보험 | 5 | 3,420,054 |
| KMLIF01 | [`LFACC`](#lfacc) | Finance and valuation | 회계·계리 | 4 | 11,300,862 |
| KMLIF01 | [`LFSVC`](#lfsvc) | Customer service | 고객서비스 | 2 | 2,109,400 |
| KMLIF01 | [`LFAUD`](#lfaud) | Audit and data protection | 감사·개인정보 | 3 | 4,602,300 |
| KMLDG01 | [`LFDIG`](#lfdig) | Portal and app | 디지털채널 | 14 | 7,835,114 |

## LFREF

Reference and operations (기준정보·운영).

### `LFREF.CODE_GRP`: Code Group (코드그룹)

The groups the codes of every coded column belong to.

Reference; 138 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `CODE_GRP_CD` | 코드그룹코드 | VARCHAR(20) | no | PK |  |  |  |  |
| `CODE_GRP_NM` | 코드그룹명 | VARCHAR(100) | no |  |  |  |  |  |
| `CODE_GRP_NM_KO` | 코드그룹한글명 | VARCHAR(100) | no |  |  |  |  |  |
| `ACTV_IND` | 사용여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'Y'. |

### `LFREF.CODE`: Code (공통코드)

Each code of a group, its English and Korean names.

Reference; 687 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `CODE_GRP_CD` | 코드그룹코드 | VARCHAR(20) | no | PK | `LFREF.CODE_GRP.CODE_GRP_CD` |  |  |  |
| `CODE_VAL` | 코드값 | VARCHAR(4) | no | PK |  |  |  |  |
| `CODE_NM` | 코드명 | VARCHAR(100) | no |  |  |  |  |  |
| `CODE_NM_KO` | 코드한글명 | VARCHAR(100) | no |  |  |  |  |  |
| `SORT_SEQ` | 정렬순서 | SMALLINT | no |  |  |  |  | Default 0. |
| `ACTV_IND` | 사용여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'Y'. |

### `LFREF.COUNTY`: County (카운티)

The counties of Ireland, their province and NUTS 3 region.

Reference; 26 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `COUNTY_CD` | 카운티코드 | CHAR(2) | no | PK |  |  |  |  |
| `COUNTY_NM` | 카운티명 | VARCHAR(30) | no |  |  |  |  |  |
| `PROVINCE_CD` | 지방코드 | CHAR(1) | no |  |  | [PROVINCE](#code-province) |  |  |
| `NUTS3_CD` | NUTS3 지역코드 | CHAR(5) | no |  |  |  |  | Eurostat NUTS 2021, e.g. IE061 Dublin |

### `LFREF.STAFF_USER`: Staff User (시스템사용자)

Staff who work in the system: underwriters, assessors, customer service, finance.

Master; 1,150 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `USER_ID` | 사용자ID | VARCHAR(10) | no | PK |  |  |  | L and five digits |
| `USER_NM` | 사용자명 | VARCHAR(80) | no |  |  |  | personal |  |
| `DEPT_NM` | 부서명 | VARCHAR(80) |  |  |  |  |  |  |
| `ROLE_CD` | 역할코드 | CHAR(2) | no |  |  | [ROLE](#code-role) |  |  |
| `ORG_UNIT_ID` | 소속조직ID | INTEGER |  |  | `LFAGY.ORG_UNIT.ORG_UNIT_ID` |  |  |  |
| `EMAIL_ADDR` | 이메일 | VARCHAR(120) |  |  |  |  | personal | on kestrelmoor.example |
| `USER_STAT_CD` | 사용자상태 | CHAR(2) | no |  |  | [USER_STAT](#code-user_stat) |  | Default 'AC'. |
| `LAST_LOGIN_TS` | 최종로그인일시 | TIMESTAMP |  |  |  |  |  |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFREF.USER_CRED`: User Credential (사용자인증정보)

Password hashes and lock-outs of staff sign-in.

Master; 1,150 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `USER_ID` | 사용자ID | VARCHAR(10) | no | PK | `LFREF.STAFF_USER.USER_ID` |  |  |  |
| `PWD_HASH` | 비밀번호해시 | VARCHAR(200) | no |  |  |  | secret | Argon2id PHC string |
| `FAIL_CNT` | 연속실패횟수 | SMALLINT | no |  |  |  |  | Default 0. |
| `LOCK_UNTIL_TS` | 잠금해제일시 | TIMESTAMP |  |  |  |  |  |  |
| `PWD_CHG_TS` | 비밀번호변경일시 | TIMESTAMP | no |  |  |  |  |  |

### `LFREF.BUS_DAY`: Business Day (영업일)

The calendar: Irish bank holidays, TARGET2 days (when SEPA collections settle) and the business day open in the system, only ever one.

Reference; 8,036 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `BUS_DT` | 영업일자 | DATE | no | PK |  |  |  |  |
| `BANK_HOL_IND` | 공휴일여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  |  |
| `HOL_NM` | 공휴일명 | VARCHAR(60) |  |  |  |  |  |  |
| `TARGET_DAY_IND` | TARGET2 결제일여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | SEPA debits settle on TARGET2 days, which differ from Irish bank holidays |
| `DAY_STAT_CD` | 영업상태 | CHAR(2) |  |  |  | [DAY_STAT](#code-day_stat) |  |  |
| `OPEN_TS` | 개시일시 | TIMESTAMP |  |  |  |  |  |  |
| `CLOSE_TS` | 마감일시 | TIMESTAMP |  |  |  |  |  |  |
| `CLOSE_USER_ID` | 마감처리자 | VARCHAR(10) |  |  | `LFREF.STAFF_USER.USER_ID` |  |  |  |

### `LFREF.BUS_PARM`: Business Parameter (업무파라미터)

Values that policy sets and changes by date: the cooling-off period, the grace period, the levy, the exit tax rate, loan limits.

Reference; 31 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `PARM_CD` | 파라미터코드 | VARCHAR(30) | no | PK |  |  |  |  |
| `EFF_FROM_DT` | 적용시작일 | DATE | no | PK |  |  |  |  |
| `EFF_TO_DT` | 적용종료일 | DATE |  |  |  |  |  |  |
| `PARM_NM` | 파라미터명 | VARCHAR(100) | no |  |  |  |  |  |
| `PARM_VAL` | 값 | DECIMAL(18,4) | no |  |  |  |  |  |
| `UNIT_CD` | 단위 | VARCHAR(3) | no |  |  | [UNIT](#code-unit) |  |  |
| `SRC_TXT` | 근거 | VARCHAR(300) |  |  |  |  |  | the law or the board decision it follows |

### `LFREF.BATCH_RUN`: Batch Run (배치실행이력)

Each run of the nightly and month-end jobs: collections, lapses, indexation, unit pricing, valuation.

Log; 31,000 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `RUN_ID` | 실행ID | BIGINT | no | PK |  |  |  |  |
| `JOB_NM` | 작업명 | VARCHAR(60) | no |  |  |  |  |  |
| `BUS_DT` | 기준일자 | DATE | no |  | `LFREF.BUS_DAY.BUS_DT` |  |  |  |
| `START_TS` | 시작일시 | TIMESTAMP | no |  |  |  |  |  |
| `END_TS` | 종료일시 | TIMESTAMP |  |  |  |  |  |  |
| `RUN_STAT_CD` | 실행상태 | CHAR(2) | no |  |  | [RUN_STAT](#code-run_stat) |  |  |
| `ROW_CNT` | 처리건수 | BIGINT |  |  |  |  |  |  |
| `ERR_TXT` | 오류메시지 | VARCHAR(1000) |  |  |  |  |  |  |


## LFPTY

Parties (고객).

### `LFPTY.PARTY`: Party (고객)

Every person and organisation the company deals with: policyholders, lives assured, payers, beneficiaries, trustees, employers.

Master; 515,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `PTY_ID` | 고객ID | BIGINT | no | PK |  |  |  |  |
| `PTY_NO` | 고객번호 | CHAR(10) | no | UQ |  |  |  | P and nine digits |
| `PTY_TYP_CD` | 고객구분 | CHAR(1) | no |  |  | [PTY_TYP](#code-pty_typ) |  |  |
| `TTL_CD` | 호칭 | VARCHAR(3) |  |  |  | [TTL](#code-ttl) |  |  |
| `GIVEN_NM` | 이름 | VARCHAR(60) |  |  |  |  | personal |  |
| `FAMILY_NM` | 성 | VARCHAR(60) |  |  |  |  | personal |  |
| `ORG_NM` | 법인명 | VARCHAR(160) |  |  |  |  |  |  |
| `BIRTH_DT` | 생년월일 | DATE |  |  |  |  | personal |  |
| `GENDER_CD` | 성별 | CHAR(1) |  |  |  | [GENDER](#code-gender) | personal |  |
| `PPSN_HASH` | PPS번호해시 | CHAR(64) |  |  |  |  | id | SHA-256 of the Personal Public Service Number; the number itself is not kept |
| `PPSN_MASK` | PPS번호마스킹 | CHAR(9) |  |  |  |  | id | seven stars and the check letters |
| `NATNLTY_CD` | 국적코드 | CHAR(2) |  |  |  |  |  | ISO 3166-1 alpha-2 Default 'IE'. |
| `OCC_CD` | 직업코드 | CHAR(4) |  |  |  |  |  | ISCO-08 unit group |
| `OCC_CLASS_CD` | 직업등급 | CHAR(1) |  |  |  | [OCC_CLASS](#code-occ_class) |  |  |
| `SMOKER_IND` | 흡연여부 | CHAR(1) |  |  |  | [IND](#code-ind) | special | smoked or used nicotine in the last 12 months |
| `MARITAL_CD` | 혼인상태 | CHAR(2) |  |  |  | [MARITAL](#code-marital) | personal |  |
| `INCOME_BAND_CD` | 소득구간 | CHAR(1) |  |  |  | [INCOME_BAND](#code-income_band) | personal |  |
| `VULN_IND` | 취약고객여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | the Consumer Protection Regulations' customer in vulnerable circumstances Default 'N'. |
| `PTY_STAT_CD` | 고객상태 | CHAR(2) | no |  |  | [PTY_STAT](#code-pty_stat) |  | Default 'AC'. |
| `DEATH_DT` | 사망일자 | DATE |  |  |  |  | personal |  |
| `ACQ_CHNL_CD` | 유입채널 | CHAR(2) |  |  |  | [CHNL](#code-chnl) |  |  |
| `FIRST_POL_DT` | 최초계약일 | DATE |  |  |  |  |  |  |
| `MKTG_CNSNT_IND` | 마케팅동의여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |
| `UPD_TS` | 수정일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFPTY.PTY_ADDR`: Party Address (고객주소)

Home, work and correspondence addresses, with history.

Master; 690,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `ADDR_ID` | 주소ID | BIGINT | no | PK |  |  |  |  |
| `PTY_ID` | 고객ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `ADDR_TYP_CD` | 주소구분 | CHAR(2) | no |  |  | [ADDR_TYP](#code-addr_typ) |  |  |
| `ADDR_LN1` | 주소1 | VARCHAR(80) | no |  |  |  | personal |  |
| `ADDR_LN2` | 주소2 | VARCHAR(80) |  |  |  |  | personal |  |
| `TOWN_NM` | 도시명 | VARCHAR(40) |  |  |  |  | personal |  |
| `COUNTY_CD` | 카운티코드 | CHAR(2) |  |  | `LFREF.COUNTY.COUNTY_CD` |  |  |  |
| `EIRCODE` | 에어코드 | CHAR(8) |  |  |  |  | personal | routing key, a space and the unique identifier |
| `CTRY_CD` | 국가코드 | CHAR(2) | no |  |  |  |  | Default 'IE'. |
| `PRIM_IND` | 대표주소여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `VALID_FROM_DT` | 유효시작일 | DATE | no |  |  |  |  |  |
| `VALID_TO_DT` | 유효종료일 | DATE |  |  |  |  |  |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFPTY.PTY_CONTACT`: Party Contact (고객연락처)

Mobile, phone and email contacts.

Master; 1,080,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `CONTACT_ID` | 연락처ID | BIGINT | no | PK |  |  |  |  |
| `PTY_ID` | 고객ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `CONTACT_TYP_CD` | 연락처구분 | CHAR(2) | no |  |  | [CONTACT_TYP](#code-contact_typ) |  |  |
| `CONTACT_VAL` | 연락처값 | VARCHAR(120) | no |  |  |  | personal | emails on .example domains; numbers from no real range |
| `PRIM_IND` | 대표연락처여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `VERIFIED_IND` | 인증여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `VERIFIED_TS` | 인증일시 | TIMESTAMP |  |  |  |  |  |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFPTY.PTY_CONSENT`: Party Consent (고객동의)

Consents given and withdrawn: health data, sharing, electronic documents, marketing.

Master; 1,850,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `CONSENT_ID` | 동의ID | BIGINT | no | PK |  |  |  |  |
| `PTY_ID` | 고객ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `CONSENT_TYP_CD` | 동의유형 | CHAR(2) | no |  |  | [CONSENT_TYP](#code-consent_typ) |  |  |
| `CONSENT_IND` | 동의여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  |  |
| `CONSENT_TS` | 동의일시 | TIMESTAMP | no |  |  |  |  |  |
| `CAPTURE_CHNL_CD` | 수집채널 | CHAR(2) |  |  |  | [CAPTURE_CHNL](#code-capture_chnl) |  |  |
| `EXPIRY_DT` | 만료일 | DATE |  |  |  |  |  |  |
| `WITHDRAWN_TS` | 철회일시 | TIMESTAMP |  |  |  |  |  |  |

### `LFPTY.ORG_PARTY`: Organisation Party (법인고객상세)

Employers of group schemes and owners of key person cover.

Master; 9,800 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `PTY_ID` | 고객ID | BIGINT | no | PK | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `CRO_NO` | 법인등록번호 | VARCHAR(8) |  |  |  |  |  | invented, in the CRO's form |
| `VAT_NO` | 부가세번호 | VARCHAR(12) |  |  |  |  |  |  |
| `NACE_CD` | 업종코드 | VARCHAR(5) |  |  |  |  |  | NACE Rev. 2 class |
| `EMPLOYEE_CNT` | 종업원수 | INTEGER |  |  |  |  |  |  |
| `FOUNDED_DT` | 설립일 | DATE |  |  |  |  |  |  |
| `TURNOVER_AMT` | 연매출액 | DECIMAL(15,2) |  |  |  |  |  |  |

### `LFPTY.PTY_RELATION`: Party Relation (고객관계)

Family, guardianship and employment relations between parties.

Master; 410,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `REL_ID` | 관계ID | BIGINT | no | PK |  |  |  |  |
| `PTY_ID` | 고객ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `REL_PTY_ID` | 관계고객ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `REL_TYP_CD` | 관계유형 | CHAR(2) | no |  |  | [REL_TYP](#code-rel_typ) |  |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFPTY.PTY_CHG_HIST`: Party Change History (고객정보변경이력)

Each change to a party's details, before and after.

History; 1,350,000 rows at SF 1; partitioned by month on `CHG_TS`, 2019-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `HIST_ID` | 이력ID | BIGINT | no | PK |  |  |  |  |
| `CHG_TS` | 변경일시 | TIMESTAMP | no | PK |  |  |  |  |
| `PTY_ID` | 고객ID | BIGINT | no |  | *`LFPTY.PARTY.PTY_ID`* |  |  |  |
| `CHG_TYP_CD` | 변경유형 | CHAR(2) | no |  |  | [CHG_TYP](#code-chg_typ) |  |  |
| `COL_NM` | 변경항목 | VARCHAR(30) |  |  |  |  |  |  |
| `OLD_VAL` | 변경전값 | VARCHAR(500) |  |  |  |  | personal |  |
| `NEW_VAL` | 변경후값 | VARCHAR(500) |  |  |  |  | personal |  |
| `CHG_CHNL_CD` | 변경채널 | CHAR(2) |  |  |  | [CHG_CHNL](#code-chg_chnl) |  |  |
| `CHG_USER_ID` | 변경자 | VARCHAR(10) |  |  | *`LFREF.STAFF_USER.USER_ID`* |  |  |  |


## LFPRD

Products, rates and funds (상품·요율·펀드).

### `LFPRD.PRODUCT`: Product (보험상품)

Every product sold since 2005, open or closed to new business.

Reference; 34 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `PROD_ID` | 상품ID | INTEGER | no | PK |  |  |  |  |
| `PROD_CD` | 상품코드 | CHAR(6) | no | UQ |  |  |  |  |
| `PROD_NM` | 상품명 | VARCHAR(120) | no |  |  |  |  |  |
| `PROD_FAMILY_CD` | 상품군 | CHAR(2) | no |  |  | [PROD_FAMILY](#code-prod_family) |  |  |
| `PROD_BASIS_CD` | 상품유형 | CHAR(2) | no |  |  | [PROD_BASIS](#code-prod_basis) |  |  |
| `PROFIT_CD` | 배당구분 | CHAR(2) | no |  |  | [PROFIT](#code-profit) |  |  |
| `SII_LOB_CD` | SII 사업라인 | CHAR(2) | no |  |  | [SII_LOB](#code-sii_lob) |  |  |
| `IFRS17_MODEL_CD` | IFRS17 측정모형 | CHAR(3) | no |  |  | [IFRS17_MODEL](#code-ifrs17_model) |  |  |
| `GROUP_IND` | 단체여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `RENEWABLE_IND` | 갱신형여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `LEVY_IND` | 생명보험 부담금 대상여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | 1% levy on premiums (Stamp Duties Consolidation Act 1999, s. 124B); pensions are outside it |
| `SALE_START_DT` | 판매개시일 | DATE | no |  |  |  |  |  |
| `SALE_END_DT` | 판매종료일 | DATE |  |  |  |  |  |  |
| `PROD_STAT_CD` | 상품상태 | CHAR(2) | no |  |  | [PROD_STAT](#code-prod_stat) |  |  |
| `CURR_CD` | 통화코드 | CHAR(3) | no |  |  |  |  | Default 'EUR'. |
| `MIN_ENTRY_AGE` | 최소가입연령 | SMALLINT |  |  |  |  |  |  |
| `MAX_ENTRY_AGE` | 최대가입연령 | SMALLINT |  |  |  |  |  |  |
| `MAX_EXPIRY_AGE` | 최대만기연령 | SMALLINT |  |  |  |  |  |  |
| `DESC_TXT` | 상품설명 | VARCHAR(1000) |  |  |  |  |  |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFPRD.PROD_VER`: Product Version (상품버전)

Each revision of a product's rates and conditions; the versions from 21 December 2012 are unisex.

Reference; 96 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `VER_ID` | 상품버전ID | INTEGER | no | PK |  |  |  |  |
| `PROD_ID` | 상품ID | INTEGER | no |  | `LFPRD.PRODUCT.PROD_ID` |  |  |  |
| `VER_NO` | 버전번호 | SMALLINT | no |  |  |  |  |  |
| `VER_NM` | 버전명 | VARCHAR(60) |  |  |  |  |  |  |
| `EFF_FROM_DT` | 적용시작일 | DATE | no |  |  |  |  |  |
| `EFF_TO_DT` | 적용종료일 | DATE |  |  |  |  |  |  |
| `UNISEX_IND` | 남녀공통요율여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Y from 21 December 2012 (Court of Justice, C-236/09, Test-Achats) |
| `VAL_INT_RT` | 평가이율 | DECIMAL(6,4) |  |  |  |  |  |  |
| `EXP_LOAD_RT` | 사업비부가율 | DECIMAL(6,4) |  |  |  |  |  |  |
| `POL_FEE_AMT` | 월 계약관리비 | DECIMAL(9,2) |  |  |  |  |  |  |
| `VER_STAT_CD` | 버전상태 | CHAR(2) | no |  |  | [VER_STAT](#code-ver_stat) |  |  |

### `LFPRD.BENEFIT`: Benefit (담보)

Basic benefits and riders: death, terminal illness, specified illness, income, hospital cash, waiver, maturity, annuity.

Reference; 58 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `BEN_ID` | 담보ID | INTEGER | no | PK |  |  |  |  |
| `BEN_CD` | 담보코드 | VARCHAR(12) | no | UQ |  |  |  |  |
| `BEN_NM` | 담보명 | VARCHAR(120) | no |  |  |  |  |  |
| `BEN_ROLE_CD` | 담보구분 | CHAR(2) | no |  |  | [BEN_ROLE](#code-ben_role) |  |  |
| `BEN_TYP_CD` | 급부유형 | CHAR(2) | no |  |  | [BEN_TYP](#code-ben_typ) |  |  |
| `BEN_BASIS_CD` | 급부산정기준 | CHAR(2) | no |  |  | [BEN_BASIS](#code-ben_basis) |  |  |
| `DEFER_WEEKS` | 대기기간(주) | SMALLINT |  |  |  |  |  | income protection: 4, 8, 13, 26 or 52 |
| `SURVIVAL_DAYS` | 생존기간(일) | SMALLINT |  |  |  |  |  | specified illness: 14 |
| `MAX_PAY_CNT` | 최대지급횟수 | INTEGER |  |  |  |  |  |  |
| `INDEX_OPT_IND` | 물가연동옵션여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `CONVERT_OPT_IND` | 전환옵션여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `DESC_TXT` | 담보설명 | VARCHAR(500) |  |  |  |  |  |  |

### `LFPRD.PROD_BEN`: Product Benefit (상품담보구성)

The benefits each version offers, with their limits.

Reference; 420 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `VER_ID` | 상품버전ID | INTEGER | no | PK | `LFPRD.PROD_VER.VER_ID` |  |  |  |
| `BEN_ID` | 담보ID | INTEGER | no | PK | `LFPRD.BENEFIT.BEN_ID` |  |  |  |
| `MAND_IND` | 필수여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  |  |
| `MIN_SA_AMT` | 최소가입금액 | DECIMAL(13,2) |  |  |  |  |  |  |
| `MAX_SA_AMT` | 최대가입금액 | DECIMAL(13,2) |  |  |  |  |  |  |
| `DFLT_SA_AMT` | 기본가입금액 | DECIMAL(13,2) |  |  |  |  |  |  |
| `MAX_SA_PCT` | 주계약 대비 최대비율 | DECIMAL(5,2) |  |  |  |  |  | a rider's cap, e.g. specified illness at most the life cover |
| `MIN_ENTRY_AGE` | 최소가입연령 | SMALLINT |  |  |  |  |  |  |
| `MAX_ENTRY_AGE` | 최대가입연령 | SMALLINT |  |  |  |  |  |  |
| `SORT_SEQ` | 정렬순서 | SMALLINT |  |  |  |  |  |  |

### `LFPRD.PREM_RATE`: Premium Rate (보험료율)

Monthly premium per 1,000 EUR of sum assured (per 100 EUR of monthly benefit for income protection), by version, benefit, gender, smoker status, age, term and occupation class.

Reference; 262,000 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `RATE_ID` | 요율ID | BIGINT | no | PK |  |  |  |  |
| `VER_ID` | 상품버전ID | INTEGER | no |  | `LFPRD.PROD_VER.VER_ID` |  |  |  |
| `BEN_ID` | 담보ID | INTEGER | no |  | `LFPRD.BENEFIT.BEN_ID` |  |  |  |
| `RATE_GENDER_CD` | 요율성별 | CHAR(1) | no |  |  | [RATE_GENDER](#code-rate_gender) |  |  |
| `SMOKER_IND` | 흡연여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  |  |
| `ENTRY_AGE` | 가입연령 | SMALLINT | no |  |  |  |  |  |
| `TERM_YRS` | 보험기간(년) | SMALLINT |  |  |  |  |  | empty for whole of life |
| `PAY_TERM_YRS` | 납입기간(년) | SMALLINT |  |  |  |  |  |  |
| `OCC_CLASS_CD` | 직업등급 | CHAR(1) |  |  |  | [OCC_CLASS](#code-occ_class) |  |  |
| `RATE_PER_UNIT` | 단위당 보험료 | DECIMAL(11,5) | no |  |  |  |  |  |

### `LFPRD.RISK_TABLE`: Risk Table (위험률표)

The company's own experience tables of mortality, illness incidence, disability and annuitant longevity.

Reference; 14 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `TABLE_CD` | 위험률표코드 | VARCHAR(12) | no | PK |  |  |  |  |
| `TABLE_NM` | 위험률표명 | VARCHAR(100) | no |  |  |  |  |  |
| `RISK_TYP_CD` | 위험유형 | CHAR(2) | no |  |  | [RISK_TYP](#code-risk_typ) |  |  |
| `SELECT_YRS` | 선택기간(년) | SMALLINT | no |  |  |  |  | Default 0. |
| `BASIS_YR` | 기준연도 | SMALLINT | no |  |  |  |  |  |
| `SRC_TXT` | 출처 | VARCHAR(300) |  |  |  |  |  |  |

### `LFPRD.RISK_RATE`: Risk Rate (위험률)

Each table's rate by age, gender, smoker status and duration.

Reference; 9,200 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `TABLE_CD` | 위험률표코드 | VARCHAR(12) | no | PK | `LFPRD.RISK_TABLE.TABLE_CD` |  |  |  |
| `AGE` | 연령 | SMALLINT | no | PK |  |  |  |  |
| `RATE_GENDER_CD` | 요율성별 | CHAR(1) | no | PK |  | [RATE_GENDER](#code-rate_gender) |  |  |
| `SMOKER_IND` | 흡연여부 | CHAR(1) | no | PK |  | [IND](#code-ind) |  |  |
| `DUR_YR` | 경과연수 | SMALLINT | no | PK |  |  |  | 0 to the select period; its last is ultimate |
| `RATE_VAL` | 위험률 | DECIMAL(10,8) | no |  |  |  |  |  |

### `LFPRD.UW_RULE`: Underwriting Rule (인수심사규칙)

The rules automatic underwriting applies: age, non-medical limits, BMI, occupation, answers, the reinsurer's binding limit; genetic test results are never asked for (Disability Act 2005, Part 4).

Reference; 44 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `RULE_ID` | 규칙ID | INTEGER | no | PK |  |  |  |  |
| `RULE_CD` | 규칙코드 | VARCHAR(12) | no | UQ |  |  |  |  |
| `RULE_NM` | 규칙명 | VARCHAR(120) | no |  |  |  |  |  |
| `PROD_ID` | 상품ID | INTEGER |  |  | `LFPRD.PRODUCT.PROD_ID` |  |  | empty: every product |
| `BEN_ID` | 담보ID | INTEGER |  |  | `LFPRD.BENEFIT.BEN_ID` |  |  |  |
| `RULE_TYP_CD` | 규칙유형 | CHAR(2) | no |  |  | [RULE_TYP](#code-rule_typ) |  |  |
| `COND_TXT` | 조건 | VARCHAR(1000) | no |  |  |  |  | a JSON object, read with Db2's JSON functions |
| `OUTCOME_CD` | 결과 | CHAR(2) | no |  |  | [RULE_OUTCOME](#code-rule_outcome) |  |  |
| `PRIORITY_SEQ` | 우선순위 | SMALLINT | no |  |  |  |  |  |
| `ACTV_IND` | 사용여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'Y'. |
| `EFF_FROM_DT` | 적용시작일 | DATE | no |  |  |  |  |  |
| `EFF_TO_DT` | 적용종료일 | DATE |  |  |  |  |  |  |

### `LFPRD.SV_FACTOR`: Surrender Value Factor (해약환급금계수)

Reserve and surrender value per 1,000 EUR of sum assured, by version, term and policy year: the with-profits and whole of life book.

Reference; 14,000 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `VER_ID` | 상품버전ID | INTEGER | no | PK | `LFPRD.PROD_VER.VER_ID` |  |  |  |
| `TERM_YRS` | 보험기간(년) | SMALLINT | no | PK |  |  |  | 99 for whole of life |
| `PAY_TERM_YRS` | 납입기간(년) | SMALLINT | no | PK |  |  |  |  |
| `POL_YR` | 경과연도 | SMALLINT | no | PK |  |  |  |  |
| `RSV_FACTOR` | 준비금계수 | DECIMAL(9,4) | no |  |  |  |  |  |
| `SV_FACTOR` | 해약환급금계수 | DECIMAL(9,4) | no |  |  |  |  |  |

### `LFPRD.BONUS_RATE`: Bonus Rate (배당률)

The reversionary and terminal bonus rates declared each year for the with-profits versions.

Reference; 120 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `VER_ID` | 상품버전ID | INTEGER | no | PK | `LFPRD.PROD_VER.VER_ID` |  |  |  |
| `BONUS_YR` | 배당연도 | SMALLINT | no | PK |  |  |  |  |
| `RV_RT` | 연례배당률 | DECIMAL(6,4) | no |  |  |  |  |  |
| `TB_RT` | 종료배당률 | DECIMAL(6,4) | no |  |  |  |  |  |
| `DECLARED_DT` | 공시일 | DATE | no |  |  |  |  |  |

### `LFPRD.FUND`: Fund (펀드)

The unit-linked funds savings and pensions invest in, with their risk class and charge.

Reference; 28 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `FUND_CD` | 펀드코드 | CHAR(4) | no | PK |  |  |  |  |
| `FUND_NM` | 펀드명 | VARCHAR(80) | no |  |  |  |  |  |
| `FUND_TYP_CD` | 펀드유형 | CHAR(2) | no |  |  | [FUND_TYP](#code-fund_typ) |  |  |
| `RISK_CLASS` | 위험등급 | SMALLINT | no |  |  |  |  | PRIIPs SRI, 1 to 7 |
| `AMC_PCT` | 연간운용보수율 | DECIMAL(5,3) | no |  |  |  |  |  |
| `LAUNCH_DT` | 설정일 | DATE | no |  |  |  |  |  |
| `CLOSE_DT` | 폐지일 | DATE |  |  |  |  |  |  |

### `LFPRD.FUND_PRICE`: Fund Price (펀드기준가)

Each fund's unit price on each business day; a property fund can be suspended.

Reference; 120,000 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `FUND_CD` | 펀드코드 | CHAR(4) | no | PK | `LFPRD.FUND.FUND_CD` |  |  |  |
| `PRICE_DT` | 기준일 | DATE | no | PK |  |  |  |  |
| `UNIT_PRICE` | 기준가 | DECIMAL(12,6) | no |  |  |  |  |  |
| `PRICE_STAT_CD` | 기준가상태 | CHAR(2) | no |  |  | [PRICE_STAT](#code-price_stat) |  |  |

### `LFPRD.PROD_DOC`: Product Document (상품공시문서)

Policy conditions, key features, PRIIPs key information documents and projections of each version.

Reference; 380 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `DOC_ID` | 문서ID | INTEGER | no | PK |  |  |  |  |
| `VER_ID` | 상품버전ID | INTEGER | no |  | `LFPRD.PROD_VER.VER_ID` |  |  |  |
| `DOC_TYP_CD` | 문서유형 | CHAR(2) | no |  |  | [PROD_DOC_TYP](#code-prod_doc_typ) |  |  |
| `DOC_TITLE` | 문서제목 | VARCHAR(200) | no |  |  |  |  |  |
| `FILE_NM` | 파일명 | VARCHAR(120) | no |  |  |  |  |  |
| `PUBL_DT` | 게시일 | DATE | no |  |  |  |  |  |
| `RETIRE_DT` | 게시종료일 | DATE |  |  |  |  |  |  |


## LFAGY

Distribution (판매조직).

### `LFAGY.ORG_UNIT`: Organisation Unit (영업조직)

The sales organisation: head office, divisions by channel, regions, areas, branches and teams.

Reference; 180 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `ORG_UNIT_ID` | 조직ID | INTEGER | no | PK |  |  |  |  |
| `ORG_UNIT_CD` | 조직코드 | CHAR(6) | no | UQ |  |  |  |  |
| `ORG_UNIT_NM` | 조직명 | VARCHAR(80) | no |  |  |  |  |  |
| `ORG_LVL_CD` | 조직레벨 | CHAR(2) | no |  |  | [ORG_LVL](#code-org_lvl) |  |  |
| `PARENT_ORG_UNIT_ID` | 상위조직ID | INTEGER |  |  | `LFAGY.ORG_UNIT.ORG_UNIT_ID` |  |  |  |
| `CHNL_CD` | 채널 | CHAR(2) |  |  |  | [CHNL](#code-chnl) |  |  |
| `COUNTY_CD` | 카운티코드 | CHAR(2) |  |  | `LFREF.COUNTY.COUNTY_CD` |  |  |  |
| `OPEN_DT` | 개설일 | DATE | no |  |  |  |  |  |
| `CLOSE_DT` | 폐쇄일 | DATE |  |  |  |  |  |  |
| `OPEN_STAT_CD` | 운영상태 | CHAR(2) | no |  |  | [OPEN_STAT](#code-open_stat) |  |  |

### `LFAGY.INTERMEDIARY`: Intermediary (중개기관)

Broker firms, the bank partner and tied agencies the company holds an agency with.

Master; 1,900 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `INTMED_ID` | 중개기관ID | INTEGER | no | PK |  |  |  |  |
| `INTMED_CD` | 중개기관코드 | CHAR(6) | no | UQ |  |  |  |  |
| `INTMED_NM` | 중개기관명 | VARCHAR(120) | no |  |  |  |  |  |
| `INTMED_TYP_CD` | 중개기관유형 | CHAR(2) | no |  |  | [INTMED_TYP](#code-intmed_typ) |  |  |
| `CBI_REF` | 감독기관 등록번호 | VARCHAR(12) |  |  |  |  |  | invented, in the form C and digits |
| `AGENCY_DT` | 위탁계약일 | DATE | no |  |  |  |  |  |
| `TERM_DT` | 위탁해지일 | DATE |  |  |  |  |  |  |
| `COMM_BASIS_CD` | 수수료지급방식 | CHAR(2) | no |  |  | [COMM_BASIS](#code-comm_basis) |  |  |
| `PARTNER_STAT_CD` | 제휴상태 | CHAR(2) | no |  |  | [PARTNER_STAT](#code-partner_stat) |  |  |

### `LFAGY.AGENT`: Seller (판매인)

Employed advisers, tied agents, bank staff, broker advisers and telesales staff, each qualified under the Minimum Competency Code.

Master; 4,200 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `AGT_ID` | 판매인ID | INTEGER | no | PK |  |  |  |  |
| `AGT_CD` | 판매인코드 | CHAR(7) | no | UQ |  |  |  | A and six digits |
| `AGT_NM` | 판매인명 | VARCHAR(80) | no |  |  |  | personal |  |
| `AGT_TYP_CD` | 판매인유형 | CHAR(2) | no |  |  | [AGT_TYP](#code-agt_typ) |  |  |
| `INTMED_ID` | 중개기관ID | INTEGER |  |  | `LFAGY.INTERMEDIARY.INTMED_ID` |  |  |  |
| `ORG_UNIT_ID` | 소속조직ID | INTEGER | no |  | `LFAGY.ORG_UNIT.ORG_UNIT_ID` |  |  |  |
| `QUAL_CD` | 자격 | CHAR(3) | no |  |  | [QUAL](#code-qual) |  |  |
| `QUAL_DT` | 자격취득일 | DATE |  |  |  |  |  |  |
| `HIRE_DT` | 위촉일 | DATE | no |  |  |  |  |  |
| `TERM_DT` | 해촉일 | DATE |  |  |  |  |  |  |
| `PARTNER_STAT_CD` | 상태 | CHAR(2) | no |  |  | [PARTNER_STAT](#code-partner_stat) |  |  |

### `LFAGY.AGT_ASSIGN_HIST`: Seller Assignment History (판매인소속이력)

Where each seller sat in the organisation, and when.

History; 6,900 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `ASSIGN_ID` | 소속이력ID | BIGINT | no | PK |  |  |  |  |
| `AGT_ID` | 판매인ID | INTEGER | no |  | `LFAGY.AGENT.AGT_ID` |  |  |  |
| `ORG_UNIT_ID` | 조직ID | INTEGER | no |  | `LFAGY.ORG_UNIT.ORG_UNIT_ID` |  |  |  |
| `FROM_DT` | 시작일 | DATE | no |  |  |  |  |  |
| `TO_DT` | 종료일 | DATE |  |  |  |  |  |  |
| `MOVE_RSN_CD` | 변경사유 | CHAR(2) | no |  |  | [MOVE_RSN](#code-move_rsn) |  |  |

### `LFAGY.SALES_TARGET`: Sales Target (영업목표)

Monthly targets of each branch: new policies, annual premium equivalent and 13-month persistency.

Transaction; 11,500 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `TARGET_ID` | 목표ID | BIGINT | no | PK |  |  |  |  |
| `ORG_UNIT_ID` | 조직ID | INTEGER | no |  | `LFAGY.ORG_UNIT.ORG_UNIT_ID` |  |  |  |
| `TARGET_MTH_DT` | 목표월 | DATE | no |  |  |  |  | the first day of the month |
| `NB_CNT_TGT` | 신계약건수 목표 | INTEGER | no |  |  |  |  |  |
| `APE_TGT_AMT` | 연환산보험료 목표 | DECIMAL(13,2) | no |  |  |  |  | regular annual premium plus a tenth of single premium |
| `PERSIST13_TGT_PCT` | 13회차 유지율 목표 | DECIMAL(5,2) |  |  |  |  |  |  |


## LFCOM

Commission (수수료).

### `LFCOM.COMM_SCALE`: Commission Scale (수수료율)

Commission by product, channel, type and policy year, with the months over which an initial commission is clawed back.

Reference; 760 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `SCALE_ID` | 수수료율ID | INTEGER | no | PK |  |  |  |  |
| `PROD_ID` | 상품ID | INTEGER | no |  | `LFPRD.PRODUCT.PROD_ID` |  |  |  |
| `CHNL_CD` | 채널 | CHAR(2) | no |  |  | [CHNL](#code-chnl) |  |  |
| `COMM_TYP_CD` | 수수료유형 | CHAR(2) | no |  |  | [COMM_TYP](#code-comm_typ) |  |  |
| `POL_YR_FROM` | 적용경과연도(시작) | SMALLINT | no |  |  |  |  |  |
| `POL_YR_TO` | 적용경과연도(끝) | SMALLINT |  |  |  |  |  |  |
| `COMM_PCT` | 수수료율 | DECIMAL(7,4) | no |  |  |  |  | of the first year's premium, of each premium, or of the fund a year for trail |
| `CLAWBACK_MTHS` | 환수기간(개월) | SMALLINT |  |  |  |  |  |  |
| `EFF_FROM_DT` | 적용시작일 | DATE | no |  |  |  |  |  |
| `EFF_TO_DT` | 적용종료일 | DATE |  |  |  |  |  |  |

### `LFCOM.COMM_STMT`: Commission Statement (수수료명세서)

The monthly statement of each intermediary and seller: gross commission, clawbacks and what was paid.

Transaction; 142,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `STMT_NO` | 명세서번호 | CHAR(12) | no | PK |  |  |  |  |
| `SETL_MTH_DT` | 정산월 | DATE | no |  |  |  |  |  |
| `INTMED_ID` | 중개기관ID | INTEGER |  |  | `LFAGY.INTERMEDIARY.INTMED_ID` |  |  |  |
| `AGT_ID` | 판매인ID | INTEGER |  |  | `LFAGY.AGENT.AGT_ID` |  |  |  |
| `GROSS_AMT` | 총수수료 | DECIMAL(13,2) | no |  |  |  |  |  |
| `CLAWBACK_AMT` | 환수액 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `NET_AMT` | 지급액 | DECIMAL(13,2) | no |  |  |  |  | commission is exempt from VAT |
| `PAID_DT` | 지급일 | DATE |  |  |  |  |  |  |
| `PMT_REF` | 지급참조번호 | VARCHAR(35) |  |  |  |  |  | the credit transfer's end-to-end identifier |
| `STMT_STAT_CD` | 명세서상태 | CHAR(2) | no |  |  | [STMT_STAT](#code-stmt_stat) |  |  |

### `LFCOM.COMM_LEDGER`: Commission Ledger (수수료원장)

Each commission line by seller, policy and month: calculated, confirmed, paid and clawed back.

History; 3,600,000 rows at SF 1; partitioned by month on `SETL_MTH_DT`, 2024-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `LEDGER_ID` | 원장ID | BIGINT | no | PK |  |  |  |  |
| `SETL_MTH_DT` | 정산월 | DATE | no | PK |  |  |  |  |
| `AGT_ID` | 판매인ID | INTEGER |  |  | *`LFAGY.AGENT.AGT_ID`* |  |  |  |
| `INTMED_ID` | 중개기관ID | INTEGER |  |  | *`LFAGY.INTERMEDIARY.INTMED_ID`* |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `COMM_TYP_CD` | 수수료유형 | CHAR(2) | no |  |  | [COMM_TYP](#code-comm_typ) |  |  |
| `ENTRY_TYP_CD` | 원장구분 | CHAR(2) | no |  |  | [COMM_ENTRY](#code-comm_entry) |  |  |
| `BASE_AMT` | 기준금액 | DECIMAL(13,2) | no |  |  |  |  | premium or fund value it is computed on |
| `COMM_PCT` | 수수료율 | DECIMAL(7,4) | no |  |  |  |  |  |
| `COMM_AMT` | 수수료 | DECIMAL(13,2) | no |  |  |  |  | negative for a clawback |
| `STMT_NO` | 명세서번호 | CHAR(12) |  |  | *`LFCOM.COMM_STMT.STMT_NO`* |  |  |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |


## LFNB

New business and underwriting (청약·인수심사).

### `LFNB.APPLICATION`: Application (청약)

Each application: who, what cover, how paid, and how far underwriting has gone; joint-life and mortgage protection details.

Transaction; 905,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `APP_ID` | 청약ID | BIGINT | no | PK |  |  |  |  |
| `APP_NO` | 청약번호 | CHAR(12) | no | UQ |  |  |  | KA, the year and eight digits |
| `PROD_ID` | 상품ID | INTEGER | no |  | `LFPRD.PRODUCT.PROD_ID` |  |  |  |
| `VER_ID` | 상품버전ID | INTEGER | no |  | `LFPRD.PROD_VER.VER_ID` |  |  |  |
| `OWNER_PTY_ID` | 계약자ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `LIFE1_PTY_ID` | 주피보험자ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `LIFE2_PTY_ID` | 종피보험자ID | BIGINT |  |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `COVER_BASIS_CD` | 피보험자구성 | CHAR(2) | no |  |  | [COVER_BASIS](#code-cover_basis) |  |  |
| `AGT_ID` | 판매인ID | INTEGER |  |  | `LFAGY.AGENT.AGT_ID` |  |  |  |
| `INTMED_ID` | 중개기관ID | INTEGER |  |  | `LFAGY.INTERMEDIARY.INTMED_ID` |  |  |  |
| `CHNL_CD` | 채널 | CHAR(2) | no |  |  | [CHNL](#code-chnl) |  |  |
| `APP_DT` | 청약일 | DATE | no |  |  |  |  |  |
| `SIGN_DT` | 서명일 | DATE |  |  |  |  |  |  |
| `TERM_YRS` | 보험기간(년) | SMALLINT |  |  |  |  |  |  |
| `PAY_TERM_YRS` | 납입기간(년) | SMALLINT |  |  |  |  |  |  |
| `PAY_FREQ_CD` | 납입주기 | CHAR(2) | no |  |  | [PAY_FREQ](#code-pay_freq) |  |  |
| `PAY_MTHD_CD` | 납입방법 | CHAR(2) | no |  |  | [PAY_MTHD](#code-pay_mthd) |  |  |
| `MODAL_PREM_AMT` | 회차보험료 | DECIMAL(11,2) |  |  |  |  |  |  |
| `SINGLE_PREM_AMT` | 일시납보험료 | DECIMAL(13,2) |  |  |  |  |  |  |
| `LEVY_AMT` | 부담금 | DECIMAL(9,2) | no |  |  |  |  | Default 0. |
| `INDEX_IND` | 물가연동여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `LOAN_AMT` | 대출금액 | DECIMAL(13,2) |  |  |  |  |  | mortgage protection |
| `LOAN_INT_RT` | 대출금리 | DECIMAL(6,4) |  |  |  |  |  | the rate the decreasing cover is set to follow |
| `APP_STAT_CD` | 청약상태 | CHAR(2) | no |  |  | [APP_STAT](#code-app_stat) |  |  |
| `AUTO_UW_IND` | 자동심사여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `UW_USER_ID` | 심사자ID | VARCHAR(10) |  |  | `LFREF.STAFF_USER.USER_ID` |  |  |  |
| `DECISION_DT` | 결정일 | DATE |  |  |  |  |  |  |
| `ISSUE_DT` | 계약성립일 | DATE |  |  |  |  |  |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |
| `UPD_TS` | 수정일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFNB.APP_BEN`: Applied Benefit (청약담보)

Each benefit applied for: whose life, the sum assured, the premium, and the terms offered.

Transaction; 2,150,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `APP_BEN_ID` | 청약담보ID | BIGINT | no | PK |  |  |  |  |
| `APP_ID` | 청약ID | BIGINT | no |  | `LFNB.APPLICATION.APP_ID` |  |  |  |
| `BEN_ID` | 담보ID | INTEGER | no |  | `LFPRD.BENEFIT.BEN_ID` |  |  |  |
| `LIFE_PTY_ID` | 피보험자ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `SA_AMT` | 가입금액 | DECIMAL(13,2) | no |  |  |  |  | or the monthly benefit |
| `TERM_YRS` | 보험기간(년) | SMALLINT |  |  |  |  |  |  |
| `STD_PREM_AMT` | 표준보험료 | DECIMAL(11,2) | no |  |  |  |  |  |
| `MODAL_PREM_AMT` | 회차보험료 | DECIMAL(11,2) | no |  |  |  |  |  |
| `LOADING_PCT` | 할증률 | DECIMAL(6,2) | no |  |  |  |  | Default 0. |
| `PER_MILLE_AMT` | 천분율 특별보험료 | DECIMAL(7,2) | no |  |  |  |  | a flat extra per 1,000 EUR assured, a year Default 0. |
| `APP_BEN_STAT_CD` | 청약담보상태 | CHAR(2) | no |  |  | [APP_BEN_STAT](#code-app_ben_stat) |  |  |

### `LFNB.APP_PARTY`: Application Party (청약관계자)

Beneficiaries, assignees, trustees and payers named on an application; they move to the policy when it is issued.

Transaction; 380,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `APP_PTY_ID` | 청약관계자ID | BIGINT | no | PK |  |  |  |  |
| `APP_ID` | 청약ID | BIGINT | no |  | `LFNB.APPLICATION.APP_ID` |  |  |  |
| `PTY_ID` | 고객ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `ROLE_CD` | 역할 | CHAR(2) | no |  |  | [APP_ROLE](#code-app_role) |  |  |
| `SHARE_PCT` | 지분율 | DECIMAL(5,2) |  |  |  |  |  |  |
| `TRUST_IND` | 신탁여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFNB.DISCL_QUESTION`: Disclosure Question (고지질문)

The application's questions, as the Consumer Insurance Contracts Act 2019 requires them asked: specific, in plain language.

Reference; 46 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `QUESTION_ID` | 질문ID | INTEGER | no | PK |  |  |  |  |
| `QUESTION_CD` | 질문코드 | VARCHAR(10) | no | UQ |  |  |  |  |
| `SECTION_CD` | 고지영역 | CHAR(2) | no |  |  | [DISCL_SECTION](#code-discl_section) |  |  |
| `QUESTION_TXT` | 질문 | VARCHAR(1000) | no |  |  |  |  |  |
| `HELP_TXT` | 안내문 | VARCHAR(1000) |  |  |  |  |  |  |
| `FAMILY_SCOPE` | 적용상품군 | VARCHAR(40) | no |  |  |  |  | family codes, comma-separated |
| `SORT_SEQ` | 정렬순서 | SMALLINT | no |  |  |  |  |  |
| `EFF_FROM_DT` | 적용시작일 | DATE | no |  |  |  |  |  |
| `EFF_TO_DT` | 적용종료일 | DATE |  |  |  |  |  |  |

### `LFNB.DISCLOSURE`: Disclosure (고지)

Each answer a life assured gave, the condition coded in ICD-10.

Transaction; 5,900,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `DISCL_ID` | 고지ID | BIGINT | no | PK |  |  |  |  |
| `APP_ID` | 청약ID | BIGINT | no |  | `LFNB.APPLICATION.APP_ID` |  |  |  |
| `LIFE_PTY_ID` | 피보험자ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `QUESTION_ID` | 질문ID | INTEGER | no |  | `LFNB.DISCL_QUESTION.QUESTION_ID` |  |  |  |
| `ANSWER_IND` | 답변 | CHAR(1) |  |  |  | [IND](#code-ind) | special |  |
| `ANSWER_TXT` | 답변내용 | VARCHAR(500) |  |  |  |  | special |  |
| `ICD10_CD` | ICD-10 코드 | VARCHAR(7) |  |  |  |  | special |  |
| `DIAG_DT` | 진단일 | DATE |  |  |  |  | special |  |
| `TREATMENT_TXT` | 치료내용 | VARCHAR(500) |  |  |  |  | special |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFNB.MED_EVIDENCE`: Medical Evidence (심사자료)

GP reports, nurse screenings, blood profiles, ECGs, tele-interviews and financial questionnaires asked for and received.

Transaction; 210,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `EVID_ID` | 심사자료ID | BIGINT | no | PK |  |  |  |  |
| `APP_ID` | 청약ID | BIGINT | no |  | `LFNB.APPLICATION.APP_ID` |  |  |  |
| `LIFE_PTY_ID` | 피보험자ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `EVID_TYP_CD` | 자료유형 | CHAR(2) | no |  |  | [EVID_TYP](#code-evid_typ) |  |  |
| `PROVIDER_NM` | 제공기관 | VARCHAR(80) |  |  |  |  |  |  |
| `REQ_DT` | 요청일 | DATE | no |  |  |  |  |  |
| `RCVD_DT` | 회신일 | DATE |  |  |  |  |  |  |
| `HEIGHT_CM` | 신장(cm) | DECIMAL(5,1) |  |  |  |  | special |  |
| `WEIGHT_KG` | 체중(kg) | DECIMAL(5,1) |  |  |  |  | special |  |
| `BMI` | BMI | DECIMAL(5,2) |  |  |  |  | special | Generated: `DECIMAL(WEIGHT_KG / ((HEIGHT_CM / 100) * (HEIGHT_CM / 100)), 5, 2)`. |
| `SYS_BP` | 수축기혈압 | SMALLINT |  |  |  |  | special |  |
| `DIA_BP` | 이완기혈압 | SMALLINT |  |  |  |  | special |  |
| `COTININE_IND` | 코티닌 양성여부 | CHAR(1) |  |  |  | [IND](#code-ind) | special |  |
| `EVID_RESULT_CD` | 결과 | CHAR(2) | no |  |  | [EVID_RESULT](#code-evid_result) |  |  |
| `FEE_AMT` | 검사비 | DECIMAL(9,2) |  |  |  |  |  |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFNB.UW_DECISION`: Underwriting Decision (인수심사결정)

Each decision on an application or one of its benefits, automatic or by an underwriter, the medical officer or a reinsurer.

Transaction; 1,020,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `DECISION_ID` | 결정ID | BIGINT | no | PK |  |  |  |  |
| `APP_ID` | 청약ID | BIGINT | no |  | `LFNB.APPLICATION.APP_ID` |  |  |  |
| `APP_BEN_ID` | 청약담보ID | BIGINT |  |  | `LFNB.APP_BEN.APP_BEN_ID` |  |  | empty: the decision is on the whole application |
| `DECISION_SEQ` | 결정순번 | SMALLINT | no |  |  |  |  |  |
| `DECISION_LVL_CD` | 결정단계 | CHAR(2) | no |  |  | [DECISION_LVL](#code-decision_lvl) |  |  |
| `DECISION_CD` | 결정 | CHAR(2) | no |  |  | [UW_DECISION](#code-uw_decision) |  |  |
| `LOADING_PCT` | 할증률 | DECIMAL(6,2) | no |  |  |  |  | Default 0. |
| `PER_MILLE_AMT` | 천분율 특별보험료 | DECIMAL(7,2) | no |  |  |  |  | Default 0. |
| `EXCL_ICD10_CD` | 부담보 질병코드 | VARCHAR(7) |  |  |  |  | special |  |
| `EXCL_TXT` | 부담보 문구 | VARCHAR(500) |  |  |  |  | special |  |
| `UW_RSN_CD` | 사유 | CHAR(2) |  |  |  | [UW_RSN](#code-uw_rsn) |  |  |
| `RULE_LIST` | 적용규칙 | VARCHAR(200) |  |  |  |  |  | rule codes, comma-separated |
| `UW_USER_ID` | 심사자ID | VARCHAR(10) |  |  | `LFREF.STAFF_USER.USER_ID` |  |  |  |
| `DECISION_TS` | 결정일시 | TIMESTAMP | no |  |  |  |  |  |


## LFPOL

Policies and servicing (계약·보전).

### `LFPOL.POLICY`: Policy (보험계약)

Each policy issued: product, owner, dates, premium, status, and its IFRS 17 group.

Master; 780,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `POL_ID` | 계약ID | BIGINT | no | PK |  |  |  |  |
| `POL_NO` | 증권번호 | CHAR(12) | no | UQ |  |  |  | KL, the year of issue and eight digits |
| `APP_ID` | 청약ID | BIGINT | no | UQ | `LFNB.APPLICATION.APP_ID` |  |  |  |
| `PROD_ID` | 상품ID | INTEGER | no |  | `LFPRD.PRODUCT.PROD_ID` |  |  |  |
| `VER_ID` | 상품버전ID | INTEGER | no |  | `LFPRD.PROD_VER.VER_ID` |  |  |  |
| `OWNER_PTY_ID` | 계약자ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `AGT_ID` | 관리판매인ID | INTEGER |  |  | `LFAGY.AGENT.AGT_ID` |  |  |  |
| `INTMED_ID` | 중개기관ID | INTEGER |  |  | `LFAGY.INTERMEDIARY.INTMED_ID` |  |  |  |
| `CHNL_CD` | 채널 | CHAR(2) | no |  |  | [CHNL](#code-chnl) |  |  |
| `ISSUE_DT` | 계약일 | DATE | no |  |  |  |  |  |
| `COMMENCE_DT` | 책임개시일 | DATE | no |  |  |  |  |  |
| `EXPIRY_DT` | 만기일 | DATE |  |  |  |  |  | empty for whole of life |
| `PAY_END_DT` | 납입만료일 | DATE |  |  |  |  |  |  |
| `TERM_YRS` | 보험기간(년) | SMALLINT |  |  |  |  |  |  |
| `PAY_TERM_YRS` | 납입기간(년) | SMALLINT |  |  |  |  |  |  |
| `PAY_FREQ_CD` | 납입주기 | CHAR(2) | no |  |  | [PAY_FREQ](#code-pay_freq) |  |  |
| `PAY_MTHD_CD` | 납입방법 | CHAR(2) | no |  |  | [PAY_MTHD](#code-pay_mthd) |  |  |
| `COLL_DAY` | 이체일 | SMALLINT |  |  |  |  |  | 1 to 28 |
| `MODAL_PREM_AMT` | 회차보험료 | DECIMAL(11,2) |  |  |  |  |  |  |
| `ANNUAL_PREM_AMT` | 연환산보험료 | DECIMAL(13,2) |  |  |  |  |  |  |
| `SINGLE_PREM_AMT` | 일시납보험료 | DECIMAL(13,2) |  |  |  |  |  |  |
| `INDEX_IND` | 물가연동여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `NEXT_INDEX_DT` | 다음 물가연동일 | DATE |  |  |  |  |  |  |
| `ASSIGNED_IND` | 질권설정여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `TRUST_IND` | 신탁여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `POL_STAT_CD` | 계약상태 | CHAR(2) | no |  |  | [POL_STAT](#code-pol_stat) |  |  |
| `STAT_DT` | 상태변경일 | DATE | no |  |  |  |  |  |
| `PAID_TO_DT` | 납입완료기일 | DATE |  |  |  |  |  |  |
| `IFRS17_GRP_ID` | IFRS17 계약집합ID | INTEGER |  |  | `LFACC.IFRS17_GROUP.GRP_ID` |  |  |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |
| `UPD_TS` | 수정일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFPOL.POL_PARTY`: Policy Party (계약관계자)

Policyholders, lives assured, payers, beneficiaries, trustees, assignees and attorneys of each policy, with dates.

Master; 2,250,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `POL_PTY_ID` | 계약관계자ID | BIGINT | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `PTY_ID` | 고객ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `ROLE_CD` | 역할 | CHAR(2) | no |  |  | [POL_ROLE](#code-pol_role) |  |  |
| `SHARE_PCT` | 지분율 | DECIMAL(5,2) |  |  |  |  |  |  |
| `FROM_DT` | 시작일 | DATE | no |  |  |  |  |  |
| `TO_DT` | 종료일 | DATE |  |  |  |  |  |  |

### `LFPOL.POL_BEN`: Policy Benefit (계약담보)

Each benefit of a policy: whose life, the sum assured then and now (mortgage cover decreases), the premium, the terms.

Master; 1,900,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `POL_BEN_ID` | 계약담보ID | BIGINT | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `BEN_ID` | 담보ID | INTEGER | no |  | `LFPRD.BENEFIT.BEN_ID` |  |  |  |
| `LIFE_PTY_ID` | 피보험자ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `SA_AMT` | 가입금액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `CURR_SA_AMT` | 현재가입금액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `MODAL_PREM_AMT` | 회차보험료 | DECIMAL(11,2) | no |  |  |  |  |  |
| `LOADING_PCT` | 할증률 | DECIMAL(6,2) | no |  |  |  |  | Default 0. |
| `PER_MILLE_AMT` | 천분율 특별보험료 | DECIMAL(7,2) | no |  |  |  |  | Default 0. |
| `EXCL_TXT` | 부담보 문구 | VARCHAR(500) |  |  |  |  | special |  |
| `COMMENCE_DT` | 개시일 | DATE | no |  |  |  |  |  |
| `EXPIRY_DT` | 만기일 | DATE |  |  |  |  |  |  |
| `BEN_STAT_CD` | 담보상태 | CHAR(2) | no |  |  | [BEN_STAT](#code-ben_stat) |  |  |
| `RI_IND` | 출재여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |

### `LFPOL.POL_FUND`: Policy Fund Allocation (펀드배분)

How a unit-linked policy's premiums are split across funds, over time.

Master; 260,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `POL_ID` | 계약ID | BIGINT | no | PK | `LFPOL.POLICY.POL_ID` |  |  |  |
| `FUND_CD` | 펀드코드 | CHAR(4) | no | PK | `LFPRD.FUND.FUND_CD` |  |  |  |
| `FROM_DT` | 시작일 | DATE | no | PK |  |  |  |  |
| `TO_DT` | 종료일 | DATE |  |  |  |  |  |  |
| `ALLOC_PCT` | 배분율 | DECIMAL(5,2) | no |  |  |  |  |  |

### `LFPOL.UNIT_TXN`: Unit Transaction (적립금거래)

Units bought and sold in each fund: premium allocations, switches, charges, withdrawals, claims, loyalty bonuses.

History; 11,800,000 rows at SF 1; partitioned by month on `TXN_DT`, 2023-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `TXN_ID` | 거래ID | BIGINT | no | PK |  |  |  |  |
| `TXN_DT` | 거래일 | DATE | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `FUND_CD` | 펀드코드 | CHAR(4) | no |  | *`LFPRD.FUND.FUND_CD`* |  |  |  |
| `TXN_TYP_CD` | 거래유형 | CHAR(2) | no |  |  | [UNIT_TXN_TYP](#code-unit_txn_typ) |  |  |
| `UNIT_CNT` | 좌수 | DECIMAL(18,6) | no |  |  |  |  | negative when units are cancelled |
| `UNIT_PRICE` | 기준가 | DECIMAL(12,6) | no |  |  |  |  |  |
| `TXN_AMT` | 거래금액 | DECIMAL(13,2) | no |  |  |  |  |  |

### `LFPOL.POL_BONUS`: Policy Bonus (계약배당)

Reversionary bonuses added to each with-profits policy year by year, and terminal bonuses at a claim.

History; 520,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `BONUS_ID` | 배당ID | BIGINT | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `BONUS_YR` | 배당연도 | SMALLINT | no |  |  |  |  |  |
| `BONUS_TYP_CD` | 배당유형 | CHAR(2) | no |  |  | [BONUS_TYP](#code-bonus_typ) |  |  |
| `BONUS_RT` | 배당률 | DECIMAL(6,4) | no |  |  |  |  |  |
| `BONUS_AMT` | 배당금액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `DECLARED_DT` | 공시일 | DATE | no |  |  |  |  |  |

### `LFPOL.POL_STAT_HIST`: Policy Status History (계약상태이력)

Every change of a policy's status: issued, lapsed, reinstated, surrendered, claimed, matured.

History; 1,280,000 rows at SF 1; partitioned by month on `CHG_TS`, 2019-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `HIST_ID` | 이력ID | BIGINT | no | PK |  |  |  |  |
| `CHG_TS` | 변경일시 | TIMESTAMP | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `FROM_STAT_CD` | 변경전상태 | CHAR(2) |  |  |  | [POL_STAT](#code-pol_stat) |  |  |
| `TO_STAT_CD` | 변경후상태 | CHAR(2) | no |  |  | [POL_STAT](#code-pol_stat) |  |  |
| `STAT_RSN_CD` | 변경사유 | CHAR(2) | no |  |  | [STAT_RSN](#code-stat_rsn) |  |  |
| `CHG_USER_ID` | 처리자 | VARCHAR(10) |  |  | *`LFREF.STAFF_USER.USER_ID`* |  |  |  |

### `LFPOL.POL_ALTERATION`: Policy Alteration (계약변경)

Each alteration asked for and made: bank, frequency, indexation, sums assured, riders, ownership, assignment, trusts, funds, paid-up, conversion; before and after as JSON.

History; 690,000 rows at SF 1; partitioned by month on `REQ_TS`, 2019-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `ALT_ID` | 변경ID | BIGINT | no | PK |  |  |  |  |
| `REQ_TS` | 접수일시 | TIMESTAMP | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `ALT_TYP_CD` | 변경유형 | CHAR(2) | no |  |  | [ALT_TYP](#code-alt_typ) |  |  |
| `ALT_STAT_CD` | 처리상태 | CHAR(2) | no |  |  | [ALT_STAT](#code-alt_stat) |  |  |
| `BEFORE_TXT` | 변경전값 | VARCHAR(2000) |  |  |  |  | personal |  |
| `AFTER_TXT` | 변경후값 | VARCHAR(2000) |  |  |  |  | personal |  |
| `EFF_DT` | 적용일 | DATE |  |  |  |  |  |  |
| `CHG_CHNL_CD` | 접수채널 | CHAR(2) |  |  |  | [CHG_CHNL](#code-chg_chnl) |  |  |
| `PROC_USER_ID` | 처리자 | VARCHAR(10) |  |  | *`LFREF.STAFF_USER.USER_ID`* |  |  |  |
| `DONE_TS` | 처리완료일시 | TIMESTAMP |  |  |  |  |  |  |

### `LFPOL.POL_LOAN`: Policy Loan (약관대출)

Loans against the surrender value of the closed with-profits whole of life and endowment book.

Master; 6,400 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `LOAN_ID` | 대출ID | BIGINT | no | PK |  |  |  |  |
| `LOAN_NO` | 대출번호 | CHAR(10) | no | UQ |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `LOAN_DT` | 대출일 | DATE | no |  |  |  |  |  |
| `PRINCIPAL_AMT` | 대출원금 | DECIMAL(13,2) | no |  |  |  |  |  |
| `INT_RT` | 대출이율 | DECIMAL(6,4) | no |  |  |  |  |  |
| `MAX_LOAN_AMT` | 대출한도 | DECIMAL(13,2) | no |  |  |  |  |  |
| `OUTST_AMT` | 대출잔액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `ACCR_INT_AMT` | 미수이자 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `LOAN_STAT_CD` | 대출상태 | CHAR(2) | no |  |  | [LOAN_STAT](#code-loan_stat) |  |  |
| `CLOSE_DT` | 종결일 | DATE |  |  |  |  |  |  |

### `LFPOL.LOAN_TXN`: Loan Transaction (대출거래)

Advances, repayments, interest charged and paid, and offsets of each loan.

History; 74,000 rows at SF 1; partitioned by month on `TXN_TS`, 2019-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `TXN_ID` | 거래ID | BIGINT | no | PK |  |  |  |  |
| `TXN_TS` | 거래일시 | TIMESTAMP | no | PK |  |  |  |  |
| `LOAN_ID` | 대출ID | BIGINT | no |  | *`LFPOL.POL_LOAN.LOAN_ID`* |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `TXN_TYP_CD` | 거래유형 | CHAR(2) | no |  |  | [LOAN_TXN_TYP](#code-loan_txn_typ) |  |  |
| `TXN_AMT` | 거래금액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `PRIN_AMT` | 원금 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `INT_AMT` | 이자 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `BAL_AMT` | 거래후잔액 | DECIMAL(13,2) | no |  |  |  |  |  |

### `LFPOL.SURRENDER`: Payout (해지·인출)

Full surrenders, partial withdrawals, cooling-off cancellations and pension transfers: the value, the charge, loans offset, exit tax, what was paid.

Transaction; 165,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `SURR_ID` | 해지ID | BIGINT | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `SURR_TYP_CD` | 해지유형 | CHAR(2) | no |  |  | [SURR_TYP](#code-surr_typ) |  |  |
| `REQ_DT` | 신청일 | DATE | no |  |  |  |  |  |
| `EFF_DT` | 해지일 | DATE | no |  |  |  |  |  |
| `GROSS_AMT` | 환급금 | DECIMAL(13,2) | no |  |  |  |  |  |
| `SURR_CHG_AMT` | 해지공제 | DECIMAL(11,2) | no |  |  |  |  | Default 0. |
| `LOAN_OFFSET_AMT` | 대출상계액 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `GAIN_AMT` | 과세대상 이익 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `EXIT_TAX_AMT` | 원천징수세액 | DECIMAL(11,2) | no |  |  |  |  | on the gain of an investment policy, at the rate in force (BUS_PARM EXIT_TAX_RT) Default 0. |
| `NET_PAID_AMT` | 실지급액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `PAID_DT` | 지급일 | DATE |  |  |  |  |  |  |
| `PAYEE_PTY_ID` | 수령인ID | BIGINT |  |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `PMT_REF` | 지급참조번호 | VARCHAR(35) |  |  |  |  |  |  |
| `SURR_STAT_CD` | 처리상태 | CHAR(2) | no |  |  | [SURR_STAT](#code-surr_stat) |  |  |

### `LFPOL.REINSTATEMENT`: Reinstatement (부활)

Lapsed policies brought back: the arrears and interest paid, underwriting asked again.

Transaction; 11,500 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `REINST_ID` | 부활ID | BIGINT | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `LAPSE_DT` | 실효일 | DATE | no |  |  |  |  |  |
| `REQ_DT` | 신청일 | DATE | no |  |  |  |  |  |
| `ARREARS_AMT` | 미납보험료 | DECIMAL(11,2) | no |  |  |  |  |  |
| `INT_AMT` | 연체이자 | DECIMAL(9,2) | no |  |  |  |  | Default 0. |
| `UW_REQ_IND` | 재심사여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  |  |
| `DECISION_CD` | 결정 | CHAR(2) |  |  |  | [REINST_DECISION](#code-reinst_decision) |  |  |
| `DECISION_DT` | 결정일 | DATE |  |  |  |  |  |  |
| `REINST_DT` | 부활일 | DATE |  |  |  |  |  |  |
| `UW_USER_ID` | 심사자ID | VARCHAR(10) |  |  | `LFREF.STAFF_USER.USER_ID` |  |  |  |

### `LFPOL.DOC_ISSUE`: Document Issue (문서발급이력)

Schedules, annual benefit statements, tax relief and premium certificates, value quotations and pension statements sent.

History; 2,900,000 rows at SF 1; partitioned by month on `ISSUE_TS`, 2019-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `ISSUE_ID` | 발급ID | BIGINT | no | PK |  |  |  |  |
| `ISSUE_TS` | 발급일시 | TIMESTAMP | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `DOC_TYP_CD` | 문서유형 | CHAR(2) | no |  |  | [DOC_ISSUE_TYP](#code-doc_issue_typ) |  |  |
| `DELIVERY_CHNL_CD` | 발송채널 | CHAR(2) | no |  |  | [DELIVERY_CHNL](#code-delivery_chnl) |  |  |
| `REQ_PTY_ID` | 요청고객ID | BIGINT |  |  | *`LFPTY.PARTY.PTY_ID`* |  |  |  |
| `USER_ID` | 발급자 | VARCHAR(10) |  |  | *`LFREF.STAFF_USER.USER_ID`* |  |  |  |

### `LFPOL.ANNUITY`: Annuity (연금지급계약)

The terms of each annuity in payment: basis, guarantee, escalation, spouse's share, and the last certificate of existence.

Master; 21,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `POL_ID` | 계약ID | BIGINT | no | PK | `LFPOL.POLICY.POL_ID` |  |  |  |
| `ANNUITY_TYP_CD` | 연금형태 | CHAR(2) | no |  |  | [ANNUITY_TYP](#code-annuity_typ) |  |  |
| `GUAR_YRS` | 보증기간(년) | SMALLINT | no |  |  |  |  | Default 0. |
| `ESCAL_PCT` | 체증률 | DECIMAL(5,2) | no |  |  |  |  | Default 0. |
| `SPOUSE_PCT` | 배우자 승계율 | DECIMAL(5,2) |  |  |  |  |  |  |
| `PAY_FREQ_CD` | 지급주기 | CHAR(2) | no |  |  | [PAY_FREQ](#code-pay_freq) |  |  |
| `ANNUAL_AMT` | 연간연금액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `PURCHASE_AMT` | 일시납 매입액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `FIRST_PAY_DT` | 최초지급일 | DATE | no |  |  |  |  |  |
| `EXIST_CERT_DT` | 최근 생존확인일 | DATE |  |  |  |  |  |  |

### `LFPOL.ANNUITY_PMT`: Annuity Payment (연금지급)

Each annuity paid: gross, income tax and Universal Social Charge deducted under PAYE, net.

History; 760,000 rows at SF 1; partitioned by month on `PAY_DT`, 2024-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `PMT_ID` | 지급ID | BIGINT | no | PK |  |  |  |  |
| `PAY_DT` | 지급일 | DATE | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `PAYEE_PTY_ID` | 수령인ID | BIGINT | no |  | *`LFPTY.PARTY.PTY_ID`* |  |  |  |
| `GROSS_AMT` | 연금액 | DECIMAL(11,2) | no |  |  |  |  |  |
| `TAX_AMT` | 소득세 | DECIMAL(11,2) | no |  |  |  |  | Default 0. |
| `USC_AMT` | USC | DECIMAL(11,2) | no |  |  |  |  | Default 0. |
| `NET_AMT` | 실지급액 | DECIMAL(11,2) | no |  |  |  |  |  |
| `PMT_REF` | 지급참조번호 | VARCHAR(35) |  |  |  |  |  |  |
| `PMT_STAT_CD` | 송금상태 | CHAR(2) | no |  |  | [PMT_STAT](#code-pmt_stat) |  |  |

### `LFPOL.POL_PENSION`: Pension Arrangement (연금계약정보)

Personal pensions, PRSAs, retirement bonds, executive pensions and ARFs: retirement age, employer, Revenue reference, imputed distribution.

Master; 96,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `POL_ID` | 계약ID | BIGINT | no | PK | `LFPOL.POLICY.POL_ID` |  |  |  |
| `SCHEME_TYP_CD` | 연금유형 | CHAR(2) | no |  |  | [SCHEME_TYP](#code-scheme_typ) |  |  |
| `RETIRE_AGE` | 정상퇴직연령 | SMALLINT | no |  |  |  |  |  |
| `EMPLOYER_PTY_ID` | 고용주ID | BIGINT |  |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `REVENUE_REF` | 국세청 승인번호 | VARCHAR(12) |  |  |  |  |  | invented, SR and digits |
| `EMPLOYER_CONTRIB_PCT` | 고용주 부담률 | DECIMAL(5,2) |  |  |  |  |  |  |
| `IMP_DIST_PCT` | 의제인출률 | DECIMAL(5,2) |  |  |  |  |  | ARFs: 4% at 61 to 70, 5% from 71, 6% above 2 million EUR |

### `LFPOL.SCHEME_MEMBER`: Scheme Member (단체가입자)

The members of each group life and group income protection scheme, with salary and cover.

Master; 64,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `MEMBER_ID` | 가입자ID | BIGINT | no | PK |  |  |  |  |
| `POL_ID` | 단체계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `PTY_ID` | 가입자 고객ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `SALARY_AMT` | 연봉 | DECIMAL(13,2) |  |  |  |  | personal |  |
| `SA_AMT` | 가입금액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `JOIN_DT` | 가입일 | DATE | no |  |  |  |  |  |
| `LEAVE_DT` | 탈퇴일 | DATE |  |  |  |  |  |  |


## LFBIL

Billing (수납).

### `LFBIL.PAY_METHOD`: Payment Method (결제수단)

SEPA direct debit mandates and card tokens: the mandate reference, creditor identifier, the account masked and hashed.

Master; 610,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `METHOD_ID` | 결제수단ID | BIGINT | no | PK |  |  |  |  |
| `PTY_ID` | 납입자ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `METHOD_TYP_CD` | 결제수단유형 | CHAR(2) | no |  |  | [METHOD_TYP](#code-method_typ) |  |  |
| `UMR` | 위임참조번호 | VARCHAR(35) |  |  |  |  |  | SEPA, up to 35 characters; unique among mandates, empty for a card |
| `CREDITOR_ID` | SEPA 수취인ID | VARCHAR(18) |  |  |  |  |  | the company's, IE, check digits, ZZZ and a national number; invented |
| `IBAN_MASK` | 계좌번호마스킹 | VARCHAR(34) |  |  |  |  | bank |  |
| `IBAN_HASH` | 계좌번호해시 | CHAR(64) |  |  |  |  | bank |  |
| `BIC` | BIC | VARCHAR(11) |  |  |  |  |  |  |
| `CARD_TOKEN` | 카드토큰 | VARCHAR(64) |  |  |  |  | bank | the payment provider's; no card number is kept |
| `CARD_LAST4` | 카드 끝 4자리 | CHAR(4) |  |  |  |  | bank |  |
| `CARD_EXPIRY` | 카드 유효기간 | CHAR(5) |  |  |  |  |  | MM/YY |
| `HOLDER_NM` | 예금주 | VARCHAR(80) |  |  |  |  | personal |  |
| `SIGN_DT` | 위임서명일 | DATE |  |  |  |  |  |  |
| `SEQ_TYP_CD` | 다음 순서유형 | VARCHAR(4) |  |  |  | [SEQ_TYP](#code-seq_typ) |  |  |
| `METHOD_STAT_CD` | 결제수단상태 | CHAR(2) | no |  |  | [METHOD_STAT](#code-method_stat) |  |  |
| `LAST_USED_DT` | 최종사용일 | DATE |  |  |  |  |  | a mandate unused for 36 months expires |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFBIL.COLL_RUN`: Collection Run (출금파일)

Each SEPA direct debit file sent to the bank (pain.008): its message identifier, count, control sum and what came back.

Transaction; 1,480 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `COLL_RUN_ID` | 출금파일ID | BIGINT | no | PK |  |  |  |  |
| `SETTLE_DT` | 결제일 | DATE | no |  | `LFREF.BUS_DAY.BUS_DT` |  |  |  |
| `SUBMIT_DT` | 전송일 | DATE | no |  |  |  |  |  |
| `MSG_ID` | 메시지ID | VARCHAR(35) | no | UQ |  |  |  |  |
| `FILE_NM` | 파일명 | VARCHAR(80) | no |  |  |  |  |  |
| `TXN_CNT` | 건수 | INTEGER | no |  |  |  |  |  |
| `CTRL_SUM_AMT` | 합계금액 | DECIMAL(15,2) | no |  |  |  |  |  |
| `RETURN_CNT` | 반환건수 | INTEGER | no |  |  |  |  | Default 0. |
| `RETURN_AMT` | 반환금액 | DECIMAL(15,2) | no |  |  |  |  | Default 0. |
| `COLL_RUN_STAT_CD` | 파일상태 | CHAR(2) | no |  |  | [COLL_RUN_STAT](#code-coll_run_stat) |  |  |

### `LFBIL.PREM_INST`: Premium Instalment (보험료회차)

Every instalment of every policy by due date: paid, unpaid, returned with its ISO 20022 reason, waived, on holiday; the largest table.

History; 12,600,000 rows at SF 1; partitioned by month on `DUE_DT`, 2024-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `INST_ID` | 회차ID | BIGINT | no | PK |  |  |  |  |
| `DUE_DT` | 납입기일 | DATE | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `INST_NO` | 회차 | SMALLINT | no |  |  |  |  | counted from the first premium |
| `METHOD_ID` | 결제수단ID | BIGINT |  |  | *`LFBIL.PAY_METHOD.METHOD_ID`* |  |  |  |
| `DUE_AMT` | 청구금액 | DECIMAL(11,2) | no |  |  |  |  |  |
| `LEVY_AMT` | 부담금 | DECIMAL(9,2) | no |  |  |  |  | Default 0. |
| `PAID_AMT` | 수납금액 | DECIMAL(11,2) | no |  |  |  |  | Default 0. |
| `PAID_DT` | 수납일 | DATE |  |  |  |  |  |  |
| `COLL_RUN_ID` | 출금파일ID | BIGINT |  |  | *`LFBIL.COLL_RUN.COLL_RUN_ID`* |  |  |  |
| `INST_STAT_CD` | 회차상태 | CHAR(2) | no |  |  | [INST_STAT](#code-inst_stat) |  |  |
| `RETURN_RSN_CD` | 반환사유 | VARCHAR(4) |  |  |  | [RETURN_RSN](#code-return_rsn) |  |  |
| `RETRY_CNT` | 재청구횟수 | SMALLINT | no |  |  |  |  | Default 0. |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFBIL.ONLINE_PAYMENT`: Online Payment (온라인결제)

Card payments made on the portal and app: first premiums, arrears, loan repayments, reinstatements, top-ups; strong customer authentication under PSD2.

Transaction; 310,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `PMT_TXN_ID` | 결제거래ID | BIGINT | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT |  |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `INST_ID` | 회차ID | BIGINT |  |  | *`LFBIL.PREM_INST.INST_ID`* |  |  |  |
| `PTY_ID` | 결제자ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `METHOD_ID` | 결제수단ID | BIGINT |  |  | `LFBIL.PAY_METHOD.METHOD_ID` |  |  |  |
| `PMT_PURPOSE_CD` | 결제목적 | CHAR(2) | no |  |  | [PMT_PURPOSE](#code-pmt_purpose) |  |  |
| `PMT_AMT` | 결제금액 | DECIMAL(11,2) | no |  |  |  |  |  |
| `SCA_IND` | 강화인증여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  |  |
| `PSP_REF` | 결제대행 참조번호 | VARCHAR(40) |  |  |  |  |  |  |
| `AUTH_CD` | 승인번호 | VARCHAR(12) |  |  |  |  |  |  |
| `PMT_RESULT_CD` | 결제결과 | CHAR(2) | no |  |  | [PMT_RESULT](#code-pmt_result) |  |  |
| `FAIL_TXT` | 실패사유 | VARCHAR(200) |  |  |  |  |  |  |
| `REQ_TS` | 요청일시 | TIMESTAMP | no |  |  |  |  |  |
| `DONE_TS` | 완료일시 | TIMESTAMP |  |  |  |  |  |  |

### `LFBIL.PREM_REFUND`: Premium Refund (보험료환급)

Premiums given back: cooling-off, overpayment, after a death, duplicates.

Transaction; 38,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `REFUND_ID` | 환급ID | BIGINT | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `REFUND_TYP_CD` | 환급유형 | CHAR(2) | no |  |  | [REFUND_TYP](#code-refund_typ) |  |  |
| `REFUND_AMT` | 환급액 | DECIMAL(11,2) | no |  |  |  |  |  |
| `REQ_DT` | 신청일 | DATE | no |  |  |  |  |  |
| `PAID_DT` | 지급일 | DATE |  |  |  |  |  |  |
| `METHOD_ID` | 결제수단ID | BIGINT |  |  | `LFBIL.PAY_METHOD.METHOD_ID` |  |  |  |
| `PMT_REF` | 지급참조번호 | VARCHAR(35) |  |  |  |  |  |  |
| `REFUND_STAT_CD` | 환급상태 | CHAR(2) | no |  |  | [REFUND_STAT](#code-refund_stat) |  |  |

### `LFBIL.ARREARS_NOTICE`: Arrears Notice (미납안내)

Missed-payment notices, reminders, lapse warnings before the grace period ends, lapse confirmations and reinstatement offers.

Transaction; 520,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `NOTICE_ID` | 안내ID | BIGINT | no | PK |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `INST_ID` | 회차ID | BIGINT |  |  | *`LFBIL.PREM_INST.INST_ID`* |  |  |  |
| `NOTICE_TYP_CD` | 안내유형 | CHAR(2) | no |  |  | [NOTICE_TYP](#code-notice_typ) |  |  |
| `SENT_DT` | 발송일 | DATE | no |  |  |  |  |  |
| `DELIVERY_CHNL_CD` | 발송채널 | CHAR(2) | no |  |  | [DELIVERY_CHNL](#code-delivery_chnl) |  |  |
| `OUTST_AMT` | 미납금액 | DECIMAL(11,2) | no |  |  |  |  |  |
| `GRACE_END_DT` | 유예기간 만료일 | DATE |  |  |  |  |  |  |
| `NOTICE_RESULT_CD` | 결과 | CHAR(2) | no |  |  | [NOTICE_RESULT](#code-notice_result) |  |  |


## LFCLM

Claims (보험금).

### `LFCLM.CLAIM`: Claim (보험금청구)

Each claim: death, terminal illness, specified illness, income, hospital cash, waiver, maturity; the cause in ICD-10, the decision, the remedy for non-disclosure.

Transaction; 96,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `CLM_ID` | 청구ID | BIGINT | no | PK |  |  |  |  |
| `CLM_NO` | 청구번호 | CHAR(12) | no | UQ |  |  |  | KC, the year and eight digits |
| `POL_ID` | 계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `LIFE_PTY_ID` | 피보험자ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `CLAIMANT_PTY_ID` | 청구인ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `CLM_TYP_CD` | 청구유형 | CHAR(2) | no |  |  | [CLM_TYP](#code-clm_typ) |  |  |
| `EVENT_DT` | 사고일 | DATE | no |  |  |  |  | the death, the diagnosis, the first day off work |
| `NOTIFY_DT` | 접수일 | DATE | no |  |  |  |  |  |
| `NOTIFY_CHNL_CD` | 접수채널 | CHAR(2) |  |  |  | [CONTACT_CHNL](#code-contact_chnl) |  |  |
| `CAUSE_CD` | 원인군 | CHAR(2) |  |  |  | [CAUSE](#code-cause) | special |  |
| `ICD10_CD` | ICD-10 코드 | VARCHAR(7) |  |  |  |  | special |  |
| `CLM_STAT_CD` | 청구상태 | CHAR(2) | no |  |  | [CLM_STAT](#code-clm_stat) |  |  |
| `ADJ_USER_ID` | 담당심사자ID | VARCHAR(10) |  |  | `LFREF.STAFF_USER.USER_ID` |  |  |  |
| `CLAIMED_AMT` | 청구금액 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `ADMIT_AMT` | 지급결정액 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `PAID_AMT` | 지급액 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `REMEDY_CD` | 구제조치 | CHAR(2) |  |  |  | [REMEDY](#code-remedy) |  |  |
| `DECISION_DT` | 결정일 | DATE |  |  |  |  |  |  |
| `CLOSE_DT` | 종결일 | DATE |  |  |  |  |  |  |
| `CRT_TS` | 생성일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |
| `UPD_TS` | 수정일시 | TIMESTAMP | no |  |  |  |  | Default CURRENT TIMESTAMP. |

### `LFCLM.CLM_BEN`: Claim Benefit (청구담보)

Each benefit a claim is made under: claimed, assessed and admitted, and why not.

Transaction; 104,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `CLM_BEN_ID` | 청구담보ID | BIGINT | no | PK |  |  |  |  |
| `CLM_ID` | 청구ID | BIGINT | no |  | `LFCLM.CLAIM.CLM_ID` |  |  |  |
| `POL_BEN_ID` | 계약담보ID | BIGINT | no |  | `LFPOL.POL_BEN.POL_BEN_ID` |  |  |  |
| `BEN_ID` | 담보ID | INTEGER | no |  | `LFPRD.BENEFIT.BEN_ID` |  |  |  |
| `CLAIMED_AMT` | 청구금액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `ASSESSED_AMT` | 사정금액 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `ADMIT_AMT` | 지급결정액 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `LIABILITY_CD` | 면부책 | CHAR(2) |  |  |  | [LIABILITY](#code-liability) |  |  |
| `DECLINE_RSN_CD` | 부지급사유 | CHAR(2) |  |  |  | [DECLINE_RSN](#code-decline_rsn) |  |  |

### `LFCLM.CLM_DOC`: Claim Document (청구서류)

The documents a claim needs and got: death certificates, grants of probate, coroners' reports, medical reports, payslips.

Transaction; 430,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `DOC_ID` | 서류ID | BIGINT | no | PK |  |  |  |  |
| `CLM_ID` | 청구ID | BIGINT | no |  | `LFCLM.CLAIM.CLM_ID` |  |  |  |
| `DOC_TYP_CD` | 서류유형 | CHAR(2) | no |  |  | [CLM_DOC_TYP](#code-clm_doc_typ) |  |  |
| `FILE_NM` | 파일명 | VARCHAR(120) |  |  |  |  |  |  |
| `FILE_BYTES` | 파일크기 | INTEGER |  |  |  |  |  |  |
| `MIME_TYP` | 파일형식 | VARCHAR(40) |  |  |  |  |  |  |
| `RCVD_TS` | 접수일시 | TIMESTAMP |  |  |  |  |  |  |
| `VERIFY_STAT_CD` | 확인상태 | CHAR(2) | no |  |  | [VERIFY_STAT](#code-verify_stat) |  |  |
| `VERIFIED_TS` | 확인일시 | TIMESTAMP |  |  |  |  |  |  |

### `LFCLM.CLM_ASMT`: Claim Assessment (보험금심사)

Each step of assessment: automated checks, assessors, the medical officer, the reinsurer.

Transaction; 150,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `ASMT_ID` | 심사ID | BIGINT | no | PK |  |  |  |  |
| `CLM_ID` | 청구ID | BIGINT | no |  | `LFCLM.CLAIM.CLM_ID` |  |  |  |
| `ASMT_SEQ` | 심사순번 | SMALLINT | no |  |  |  |  |  |
| `ASMT_LVL_CD` | 심사단계 | CHAR(2) | no |  |  | [ASMT_LVL](#code-asmt_lvl) |  |  |
| `ASMT_RESULT_CD` | 심사결과 | CHAR(2) | no |  |  | [ASMT_RESULT](#code-asmt_result) |  |  |
| `ASMT_AMT` | 사정금액 | DECIMAL(13,2) |  |  |  |  |  |  |
| `NOTE_TXT` | 심사의견 | VARCHAR(1000) |  |  |  |  | special |  |
| `ASMT_USER_ID` | 심사자ID | VARCHAR(10) |  |  | `LFREF.STAFF_USER.USER_ID` |  |  |  |
| `ASMT_TS` | 심사일시 | TIMESTAMP | no |  |  |  |  |  |

### `LFCLM.CLM_INVESTIGATION`: Claim Investigation (보험금조사)

Medical records reviews, field and special investigations, independent medical examinations.

Transaction; 5,200 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `INV_ID` | 조사ID | BIGINT | no | PK |  |  |  |  |
| `CLM_ID` | 청구ID | BIGINT | no |  | `LFCLM.CLAIM.CLM_ID` |  |  |  |
| `INV_TYP_CD` | 조사유형 | CHAR(2) | no |  |  | [INV_TYP](#code-inv_typ) |  |  |
| `REQ_DT` | 의뢰일 | DATE | no |  |  |  |  |  |
| `DONE_DT` | 완료일 | DATE |  |  |  |  |  |  |
| `INV_FINDING_CD` | 조사결과 | CHAR(2) |  |  |  | [INV_FINDING](#code-inv_finding) |  |  |
| `INVESTIGATOR_NM` | 조사기관 | VARCHAR(80) |  |  |  |  |  |  |
| `COST_AMT` | 조사비용 | DECIMAL(11,2) |  |  |  |  |  |  |
| `NOTE_TXT` | 조사내용 | VARCHAR(1000) |  |  |  |  | special |  |

### `LFCLM.CLM_INCOME`: Income Claim (소득보장 지급계획)

Income protection claims in payment: the monthly benefit, when it started and ends, rehabilitation, the next review.

Master; 14,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `CLM_ID` | 청구ID | BIGINT | no | PK | `LFCLM.CLAIM.CLM_ID` |  |  |  |
| `BEN_START_DT` | 지급개시일 | DATE | no |  |  |  |  | after the deferred period |
| `BEN_END_DT` | 지급종료일 | DATE |  |  |  |  |  |  |
| `MONTHLY_AMT` | 월지급액 | DECIMAL(11,2) | no |  |  |  |  |  |
| `PROPORTIONATE_IND` | 부분복귀 비례지급여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `REHAB_IND` | 재활지원여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `NEXT_REVIEW_DT` | 다음 재심사일 | DATE |  |  |  |  |  |  |

### `LFCLM.CLM_PAYMENT`: Claim Payment (보험금지급)

Every payment of a claim: lump sums, monthly income instalments taxed under PAYE, interest for late settlement, reversals.

History; 690,000 rows at SF 1; partitioned by month on `PAID_TS`, 2019-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `PMT_ID` | 지급ID | BIGINT | no | PK |  |  |  |  |
| `PAID_TS` | 지급일시 | TIMESTAMP | no | PK |  |  |  |  |
| `CLM_ID` | 청구ID | BIGINT | no |  | *`LFCLM.CLAIM.CLM_ID`* |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `CLM_PMT_TYP_CD` | 지급유형 | CHAR(2) | no |  |  | [CLM_PMT_TYP](#code-clm_pmt_typ) |  |  |
| `PAYEE_PTY_ID` | 수령인ID | BIGINT | no |  | *`LFPTY.PARTY.PTY_ID`* |  |  |  |
| `GROSS_AMT` | 지급액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `TAX_AMT` | 원천세 | DECIMAL(11,2) | no |  |  |  |  | Default 0. |
| `NET_AMT` | 실지급액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `PERIOD_FROM_DT` | 지급대상 시작일 | DATE |  |  |  |  |  |  |
| `PERIOD_TO_DT` | 지급대상 종료일 | DATE |  |  |  |  |  |  |
| `PMT_MTHD_CD` | 지급방법 | CHAR(2) | no |  |  | [PMT_MTHD](#code-pmt_mthd) |  |  |
| `PMT_REF` | 지급참조번호 | VARCHAR(35) |  |  |  |  |  | pain.001 end-to-end identifier |
| `PMT_STAT_CD` | 송금상태 | CHAR(2) | no |  |  | [PMT_STAT](#code-pmt_stat) |  |  |


## LFRI

Reinsurance (재보험).

### `LFRI.REINSURER`: Reinsurer (재보험사)

The reinsurers the company cedes to, with their credit quality step.

Reference; 6 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `REINS_CD` | 재보험사코드 | CHAR(4) | no | PK |  |  |  |  |
| `REINS_NM` | 재보험사명 | VARCHAR(80) | no |  |  |  |  |  |
| `LEI` | LEI | CHAR(20) | no | UQ |  |  |  | ISO 17442, issuer prefix KM00 (owned by nobody) |
| `CQS` | 신용등급단계 | SMALLINT | no |  |  |  |  | Solvency II, 0 to 6 |
| `CTRY_CD` | 국가코드 | CHAR(2) | no |  |  |  |  |  |
| `ACTV_IND` | 거래여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'Y'. |

### `LFRI.TREATY`: Treaty (재보험특약)

Quota share, surplus and catastrophe treaties: retention, automatic binding limit, basis, period.

Reference; 18 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `TREATY_ID` | 특약ID | INTEGER | no | PK |  |  |  |  |
| `TREATY_CD` | 특약코드 | VARCHAR(12) | no | UQ |  |  |  | e.g. LSP-2026 |
| `TREATY_TYP_CD` | 특약유형 | CHAR(2) | no |  |  | [TREATY_TYP](#code-treaty_typ) |  |  |
| `REIN_BASIS_CD` | 출재방식 | CHAR(2) | no |  |  | [REIN_BASIS](#code-rein_basis) |  |  |
| `BEN_TYP_SCOPE` | 대상 급부유형 | VARCHAR(40) | no |  |  |  |  | benefit type codes, comma-separated |
| `RETENTION_AMT` | 보유한도 | DECIMAL(13,2) |  |  |  |  |  |  |
| `BIND_LIMIT_AMT` | 자동인수한도 | DECIMAL(13,2) |  |  |  |  |  |  |
| `QS_PCT` | 출재비율 | DECIMAL(5,2) |  |  |  |  |  |  |
| `START_DT` | 개시일 | DATE | no |  |  |  |  |  |
| `END_DT` | 종료일 | DATE |  |  |  |  |  |  |

### `LFRI.TREATY_SHARE`: Treaty Share (특약 참여비율)

Each reinsurer's share of each treaty.

Reference; 30 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `TREATY_ID` | 특약ID | INTEGER | no | PK | `LFRI.TREATY.TREATY_ID` |  |  |  |
| `REINS_CD` | 재보험사코드 | CHAR(4) | no | PK | `LFRI.REINSURER.REINS_CD` |  |  |  |
| `SHARE_PCT` | 참여비율 | DECIMAL(5,2) | no |  |  |  |  |  |
| `LEAD_IND` | 간사여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |

### `LFRI.CESSION`: Cession (출재)

Each policy benefit ceded: under which treaty, what was kept and what ceded, facultative or not.

Master; 340,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `CESS_ID` | 출재ID | BIGINT | no | PK |  |  |  |  |
| `POL_BEN_ID` | 계약담보ID | BIGINT | no |  | `LFPOL.POL_BEN.POL_BEN_ID` |  |  |  |
| `POL_ID` | 계약ID | BIGINT | no |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `TREATY_ID` | 특약ID | INTEGER | no |  | `LFRI.TREATY.TREATY_ID` |  |  |  |
| `CESS_DT` | 출재일 | DATE | no |  |  |  |  |  |
| `SA_AMT` | 가입금액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `RETAINED_AMT` | 보유금액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `CEDED_AMT` | 출재금액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `FAC_IND` | 임의출재여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `CESS_STAT_CD` | 출재상태 | CHAR(2) | no |  |  | [CESS_STAT](#code-cess_stat) |  |  |
| `END_DT` | 종료일 | DATE |  |  |  |  |  |  |

### `LFRI.CESS_SETTLEMENT`: Cession Settlement (출재정산)

Each cession's quarterly account: reinsurance premium, commission, claim recoveries, balance.

History; 3,080,000 rows at SF 1; partitioned by month on `SETL_MTH_DT`, 2024-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `SETL_ID` | 정산ID | BIGINT | no | PK |  |  |  |  |
| `SETL_MTH_DT` | 정산월 | DATE | no | PK |  |  |  | the last month of the quarter |
| `CESS_ID` | 출재ID | BIGINT | no |  | *`LFRI.CESSION.CESS_ID`* |  |  |  |
| `TREATY_ID` | 특약ID | INTEGER | no |  | *`LFRI.TREATY.TREATY_ID`* |  |  |  |
| `RI_PREM_AMT` | 출재보험료 | DECIMAL(13,2) | no |  |  |  |  |  |
| `RI_COMM_AMT` | 출재수수료 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `RECOVERY_AMT` | 재보험금 회수액 | DECIMAL(13,2) | no |  |  |  |  | Default 0. |
| `BAL_AMT` | 정산잔액 | DECIMAL(13,2) | no |  |  |  |  |  |
| `STMT_REF` | 정산서번호 | VARCHAR(20) |  |  |  |  |  |  |


## LFACC

Finance and valuation (회계·계리).

### `LFACC.GL_ACCOUNT`: General Ledger Account (계정과목)

The life company's chart of accounts and each account's IFRS 17 line.

Reference; 72 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `ACCT_CD` | 계정코드 | CHAR(6) | no | PK |  |  |  |  |
| `ACCT_NM` | 계정명 | VARCHAR(100) | no |  |  |  |  |  |
| `ACCT_CLASS_CD` | 계정분류 | CHAR(2) | no |  |  | [ACCT_CLASS](#code-acct_class) |  |  |
| `IFRS17_LINE_CD` | IFRS17 표시항목 | CHAR(2) | no |  |  | [IFRS17_LINE](#code-ifrs17_line) |  |  |
| `NORMAL_BAL_CD` | 정상잔액 | CHAR(2) | no |  |  | [DR_CR](#code-dr_cr) |  |  |
| `ACTV_IND` | 사용여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'Y'. |

### `LFACC.IFRS17_GROUP`: IFRS 17 Group of Contracts (IFRS17 계약집합)

Portfolio, annual cohort and profitability group (paragraphs 14 to 24), with the measurement model and the locked-in rate.

Reference; 790 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `GRP_ID` | 계약집합ID | INTEGER | no | PK |  |  |  |  |
| `GRP_CD` | 계약집합코드 | VARCHAR(20) | no | UQ |  |  |  | portfolio, cohort and profitability, e.g. TA-2024-NS |
| `PORTFOLIO_CD` | 포트폴리오 | CHAR(2) | no |  |  | [PROD_FAMILY](#code-prod_family) |  |  |
| `COHORT_YR` | 발행연도 | SMALLINT | no |  |  |  |  |  |
| `PROFIT_GRP_CD` | 수익성 집합 | CHAR(2) | no |  |  | [PROFIT_GRP](#code-profit_grp) |  |  |
| `IFRS17_MODEL_CD` | 측정모형 | CHAR(3) | no |  |  | [IFRS17_MODEL](#code-ifrs17_model) |  |  |
| `INIT_RECOG_DT` | 최초인식일 | DATE | no |  |  |  |  |  |
| `INIT_CSM_AMT` | 최초 CSM | DECIMAL(15,2) |  |  |  |  |  |  |
| `LOCKED_RT` | 최초인식 할인율 | DECIMAL(6,4) |  |  |  |  |  |  |

### `LFACC.JOURNAL`: Journal Line (회계분개)

Every journal line the life systems post: collections, claims, commission, reinsurance, payouts, loans, unit funds, annuities, valuation.

History; 5,800,000 rows at SF 1; partitioned by month on `ENTRY_DT`, 2024-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `LINE_ID` | 분개라인ID | BIGINT | no | PK |  |  |  |  |
| `ENTRY_DT` | 전표일자 | DATE | no | PK |  |  |  |  |
| `JRNL_NO` | 전표번호 | CHAR(14) | no |  |  |  |  |  |
| `LINE_SEQ` | 라인순번 | SMALLINT | no |  |  |  |  |  |
| `ACCT_CD` | 계정코드 | CHAR(6) | no |  | *`LFACC.GL_ACCOUNT.ACCT_CD`* |  |  |  |
| `DR_AMT` | 차변금액 | DECIMAL(15,2) | no |  |  |  |  | Default 0. |
| `CR_AMT` | 대변금액 | DECIMAL(15,2) | no |  |  |  |  | Default 0. |
| `JRNL_SRC_CD` | 분개원천 | CHAR(2) | no |  |  | [JRNL_SRC](#code-jrnl_src) |  |  |
| `SRC_REF` | 원천참조 | VARCHAR(30) |  |  |  |  |  |  |
| `POL_ID` | 계약ID | BIGINT |  |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `GRP_ID` | 계약집합ID | INTEGER |  |  | *`LFACC.IFRS17_GROUP.GRP_ID`* |  |  |  |
| `PERIOD_CD` | 회계기간 | CHAR(7) | no |  |  |  |  | YYYY-MM |
| `POSTED_TS` | 전기일시 | TIMESTAMP | no |  |  |  |  |  |

### `LFACC.VAL_SNAPSHOT`: Valuation Snapshot (책임준비금스냅샷)

Each policy at each month end: unit fund, surrender value, best estimate liability, risk adjustment, contractual service margin, loss component.

History; 5,500,000 rows at SF 1; partitioned by month on `SNAP_DT`, 2025-12 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `SNAP_ID` | 스냅샷ID | BIGINT | no | PK |  |  |  |  |
| `SNAP_DT` | 평가일 | DATE | no | PK |  |  |  | the last day of the month |
| `POL_ID` | 계약ID | BIGINT | no |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `GRP_ID` | 계약집합ID | INTEGER | no |  | *`LFACC.IFRS17_GROUP.GRP_ID`* |  |  |  |
| `UNIT_FUND_AMT` | 적립금 | DECIMAL(15,2) | no |  |  |  |  | Default 0. |
| `SV_AMT` | 해약환급금 | DECIMAL(15,2) | no |  |  |  |  | Default 0. |
| `BEL_AMT` | 최선추정부채 | DECIMAL(15,2) | no |  |  |  |  |  |
| `RA_AMT` | 위험조정 | DECIMAL(15,2) | no |  |  |  |  |  |
| `CSM_AMT` | 보험계약마진 | DECIMAL(15,2) | no |  |  |  |  | Default 0. |
| `LOSS_COMP_AMT` | 손실요소 | DECIMAL(15,2) | no |  |  |  |  | Default 0. |


## LFSVC

Customer service (고객서비스).

### `LFSVC.CONTACT_LOG`: Contact Log (고객상담이력)

Every call, email, chat, portal message, adviser visit and letter, with the topic and its outcome.

History; 2,100,000 rows at SF 1; partitioned by month on `CONTACT_TS`, 2024-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `CONTACT_ID` | 상담ID | BIGINT | no | PK |  |  |  |  |
| `CONTACT_TS` | 상담일시 | TIMESTAMP | no | PK |  |  |  |  |
| `PTY_ID` | 고객ID | BIGINT |  |  | *`LFPTY.PARTY.PTY_ID`* |  |  |  |
| `POL_ID` | 계약ID | BIGINT |  |  | *`LFPOL.POLICY.POL_ID`* |  |  |  |
| `CONTACT_CHNL_CD` | 상담채널 | CHAR(2) | no |  |  | [CONTACT_CHNL](#code-contact_chnl) |  |  |
| `DIRECTION_CD` | 방향 | CHAR(2) | no |  |  | [DIRECTION](#code-direction) |  |  |
| `TOPIC_CD` | 상담주제 | CHAR(2) | no |  |  | [TOPIC](#code-topic) |  |  |
| `DURATION_SEC` | 통화시간(초) | INTEGER |  |  |  |  |  |  |
| `CONTACT_RESULT_CD` | 상담결과 | CHAR(2) | no |  |  | [CONTACT_RESULT](#code-contact_result) |  |  |
| `USER_ID` | 상담자 | VARCHAR(10) |  |  | *`LFREF.STAFF_USER.USER_ID`* |  |  |  |
| `VULN_IND` | 취약상황 확인여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | Default 'N'. |
| `NOTE_TXT` | 상담메모 | VARCHAR(1000) |  |  |  |  | personal |  |

### `LFSVC.COMPLAINT`: Complaint (민원)

Complaints received, acknowledged and answered, and those taken to the Financial Services and Pensions Ombudsman.

Transaction; 9,400 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `CMPL_ID` | 민원ID | BIGINT | no | PK |  |  |  |  |
| `CMPL_NO` | 민원번호 | CHAR(10) | no | UQ |  |  |  |  |
| `PTY_ID` | 고객ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `POL_ID` | 계약ID | BIGINT |  |  | `LFPOL.POLICY.POL_ID` |  |  |  |
| `CLM_ID` | 청구ID | BIGINT |  |  | `LFCLM.CLAIM.CLM_ID` |  |  |  |
| `RECV_DT` | 접수일 | DATE | no |  |  |  |  |  |
| `CONTACT_CHNL_CD` | 접수채널 | CHAR(2) | no |  |  | [CONTACT_CHNL](#code-contact_chnl) |  |  |
| `CMPL_CAT_CD` | 민원유형 | CHAR(2) | no |  |  | [CMPL_CAT](#code-cmpl_cat) |  |  |
| `ACK_DT` | 접수확인일 | DATE |  |  |  |  |  |  |
| `FINAL_RESP_DT` | 최종회신일 | DATE |  |  |  |  |  |  |
| `CMPL_OUTCOME_CD` | 처리결과 | CHAR(2) |  |  |  | [CMPL_OUTCOME](#code-cmpl_outcome) |  |  |
| `REDRESS_AMT` | 보상금액 | DECIMAL(11,2) | no |  |  |  |  | Default 0. |
| `FSPO_REF` | 옴부즈만 사건번호 | VARCHAR(16) |  |  |  |  |  |  |
| `CMPL_STAT_CD` | 민원상태 | CHAR(2) | no |  |  | [CMPL_STAT](#code-cmpl_stat) |  |  |
| `HANDLER_USER_ID` | 담당자ID | VARCHAR(10) |  |  | `LFREF.STAFF_USER.USER_ID` |  |  |  |


## LFAUD

Audit and data protection (감사·개인정보).

### `LFAUD.AUDIT_LOG`: Audit Log (감사로그)

Changes and reads of business data in the system, before and after as JSON.

Log; 2,700,000 rows at SF 1; partitioned by month on `LOG_TS`, 2024-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `LOG_ID` | 로그ID | BIGINT | no | PK |  |  |  |  |
| `LOG_TS` | 로그일시 | TIMESTAMP | no | PK |  |  |  |  |
| `USER_ID` | 사용자ID | VARCHAR(10) | no |  | *`LFREF.STAFF_USER.USER_ID`* |  |  |  |
| `AUDIT_ACTION_CD` | 행위 | CHAR(1) | no |  |  | [AUDIT_ACTION](#code-audit_action) |  |  |
| `OBJ_SCHEMA` | 대상스키마 | VARCHAR(8) | no |  |  |  |  |  |
| `OBJ_TABLE` | 대상테이블 | VARCHAR(30) | no |  |  |  |  |  |
| `OBJ_KEY` | 대상키 | VARCHAR(60) | no |  |  |  |  |  |
| `BEFORE_TXT` | 변경전값 | VARCHAR(4000) |  |  |  |  | personal |  |
| `AFTER_TXT` | 변경후값 | VARCHAR(4000) |  |  |  |  | personal |  |
| `CLIENT_IP` | 접속IP | VARCHAR(45) |  |  |  |  |  | addresses from the documentation ranges |
| `SESSION_ID` | 세션ID | VARCHAR(40) |  |  |  |  |  |  |

### `LFAUD.PII_ACCESS_LOG`: Personal Data Access Log (개인정보접근기록)

Each time staff viewed, searched, exported or printed a party's personal data, and why.

Log; 1,900,000 rows at SF 1; partitioned by month on `ACCESS_TS`, 2024-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `ACCESS_ID` | 접근ID | BIGINT | no | PK |  |  |  |  |
| `ACCESS_TS` | 접근일시 | TIMESTAMP | no | PK |  |  |  |  |
| `USER_ID` | 사용자ID | VARCHAR(10) | no |  | *`LFREF.STAFF_USER.USER_ID`* |  |  |  |
| `PTY_ID` | 고객ID | BIGINT |  |  | *`LFPTY.PARTY.PTY_ID`* |  |  |  |
| `ACCESS_TYP_CD` | 접근유형 | CHAR(2) | no |  |  | [ACCESS_TYP](#code-access_typ) |  |  |
| `ACCESS_PURPOSE_CD` | 접근목적 | CHAR(2) | no |  |  | [ACCESS_PURPOSE](#code-access_purpose) |  |  |
| `SCREEN_CD` | 화면코드 | VARCHAR(12) |  |  |  |  |  |  |
| `ROW_CNT` | 조회건수 | INTEGER | no |  |  |  |  | Default 1. |
| `CLIENT_IP` | 접속IP | VARCHAR(45) |  |  |  |  |  |  |

### `LFAUD.DSR_REQUEST`: Data Subject Request (정보주체 요청)

GDPR requests: access, rectification, erasure, restriction, portability, objection; due within a month (Article 12(3)).

Transaction; 2,300 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `DSR_ID` | 요청ID | BIGINT | no | PK |  |  |  |  |
| `PTY_ID` | 고객ID | BIGINT | no |  | `LFPTY.PARTY.PTY_ID` |  |  |  |
| `DSR_TYP_CD` | 요청유형 | CHAR(2) | no |  |  | [DSR_TYP](#code-dsr_typ) |  |  |
| `RECV_DT` | 접수일 | DATE | no |  |  |  |  |  |
| `DUE_DT` | 처리기한 | DATE | no |  |  |  |  |  |
| `EXTENDED_IND` | 기한연장여부 | CHAR(1) | no |  |  | [IND](#code-ind) |  | by two further months, where complex Default 'N'. |
| `DONE_DT` | 처리일 | DATE |  |  |  |  |  |  |
| `DSR_OUTCOME_CD` | 처리결과 | CHAR(2) |  |  |  | [DSR_OUTCOME](#code-dsr_outcome) |  |  |
| `HANDLER_USER_ID` | 담당자ID | VARCHAR(10) |  |  | `LFREF.STAFF_USER.USER_ID` |  |  |  |


## LFDIG

Portal and app (디지털채널).

### `LFDIG.online_account`: Online Account (온라인회원)

Portal and app sign-in accounts, one per customer.

Master; 240,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `account_id` | 회원ID | bigint | no | PK |  |  |  |  |
| `party_no` | 고객번호 | char(10) | no | UQ | *`LFPTY.PARTY.PTY_NO`* |  |  |  |
| `login_name` | 로그인ID | varchar(120) | no | UQ |  |  | personal | an email address on .example |
| `pwd_hash` | 비밀번호해시 | varchar(200) | no |  |  |  | secret | Argon2id PHC string |
| `mfa_enrolled` | 2차인증 등록여부 | boolean | no |  |  |  |  | Default false. |
| `account_status` | 회원상태 | char(2) | no |  |  | [ACCOUNT_STAT](#code-account_stat) |  |  |
| `registered_at` | 가입일시 | timestamptz | no |  |  |  |  |  |
| `last_login_at` | 최종로그인일시 | timestamptz |  |  |  |  |  |  |
| `failed_count` | 연속실패횟수 | smallint | no |  |  |  |  | Default 0. |
| `locked_until` | 잠금해제일시 | timestamptz |  |  |  |  |  |  |
| `closed_at` | 탈퇴일시 | timestamptz |  |  |  |  |  |  |

### `LFDIG.login_event`: Login Event (로그인이력)

Each sign-in attempt and its result.

Log; 2,400,000 rows at SF 1; partitioned by month on `occurred_at`, 2024-01 to 2026-12.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `event_id` | 이력ID | bigint | no | PK |  |  |  |  |
| `occurred_at` | 발생일시 | timestamptz | no | PK |  |  |  |  |
| `account_id` | 회원ID | bigint |  |  | *`LFDIG.online_account.account_id`* |  |  |  |
| `login_result` | 로그인결과 | char(2) | no |  |  | [LOGIN_RESULT](#code-login_result) |  |  |
| `client_ip` | 접속IP | inet |  |  |  |  |  | documentation ranges only |
| `user_agent` | 브라우저정보 | varchar(300) |  |  |  |  |  |  |
| `device_hash` | 기기해시 | char(64) |  |  |  |  |  |  |

### `LFDIG.web_session`: Web Session (웹세션)

Live sessions of customers and staff; the cookie's token is never stored, only its hash.

Transaction; 3,000 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `token_hash` | 토큰해시 | char(64) | no | PK |  |  | secret |  |
| `account_id` | 회원ID | bigint |  |  | `LFDIG.online_account.account_id` |  |  |  |
| `staff_user_id` | 직원ID | varchar(10) |  |  | *`LFREF.STAFF_USER.USER_ID`* |  |  |  |
| `created_at` | 생성일시 | timestamptz | no |  |  |  |  |  |
| `expires_at` | 만료일시 | timestamptz | no |  |  |  |  |  |
| `last_seen_at` | 최종활동일시 | timestamptz | no |  |  |  |  |  |
| `client_ip` | 접속IP | inet |  |  |  |  |  |  |

### `LFDIG.id_check`: Identity Check (본인확인이력)

Identity checks at registration, application, claim, alteration and password reset.

Log; 360,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `check_id` | 확인ID | bigint | no | PK |  |  |  |  |
| `account_id` | 회원ID | bigint |  |  | `LFDIG.online_account.account_id` |  |  |  |
| `party_no` | 고객번호 | char(10) |  |  | *`LFPTY.PARTY.PTY_NO`* |  |  |  |
| `purpose` | 목적 | char(2) | no |  |  | [IDV_PURPOSE](#code-idv_purpose) |  |  |
| `method` | 방법 | char(2) | no |  |  | [IDV_METHOD](#code-idv_method) |  |  |
| `provider_ref` | 인증기관 참조번호 | varchar(40) |  |  |  |  |  |  |
| `result` | 결과 | char(2) | no |  |  | [IDV_RESULT](#code-idv_result) |  |  |
| `score` | 일치점수 | numeric(5,2) |  |  |  |  |  |  |
| `checked_at` | 확인일시 | timestamptz | no |  |  |  |  |  |

### `LFDIG.quote`: Quote (보험료설계)

Each quote calculated online, saved or applied for; kept for twelve months.

Transaction; 620,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `quote_id` | 설계ID | bigint | no | PK |  |  |  |  |
| `quote_ref` | 설계번호 | char(10) | no | UQ |  |  |  |  |
| `account_id` | 회원ID | bigint |  |  | `LFDIG.online_account.account_id` |  |  | empty for a visitor not signed in |
| `product_code` | 상품코드 | char(6) | no |  | *`LFPRD.PRODUCT.PROD_CD`* |  |  |  |
| `birth_date` | 생년월일 | date | no |  |  |  | personal |  |
| `smoker` | 흡연여부 | boolean | no |  |  |  | special |  |
| `joint_life` | 연생여부 | boolean | no |  |  |  |  | Default false. |
| `term_years` | 보험기간(년) | smallint |  |  |  |  |  |  |
| `pay_frequency` | 납입주기 | char(2) | no |  |  | [PAY_FREQ](#code-pay_freq) |  |  |
| `monthly_premium` | 월보험료 | numeric(11,2) | no |  |  |  |  |  |
| `quote_status` | 설계상태 | char(2) | no |  |  | [QUOTE_STAT](#code-quote_stat) |  |  |
| `utm_source` | 유입경로 | varchar(40) |  |  |  |  |  |  |
| `app_no` | 청약번호 | char(12) |  |  | *`LFNB.APPLICATION.APP_NO`* |  |  |  |
| `created_at` | 설계일시 | timestamptz | no |  |  |  |  |  |
| `expires_at` | 만료일시 | timestamptz | no |  |  |  |  |  |

### `LFDIG.quote_benefit`: Quote Benefit (보험료설계담보)

Each benefit in a quote, its cover and premium.

Transaction; 1,300,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `quote_id` | 설계ID | bigint | no | PK | `LFDIG.quote.quote_id` |  |  |  |
| `benefit_code` | 담보코드 | varchar(12) | no | PK | *`LFPRD.BENEFIT.BEN_CD`* |  |  |  |
| `sum_assured` | 가입금액 | numeric(13,2) | no |  |  |  |  |  |
| `monthly_premium` | 월보험료 | numeric(11,2) | no |  |  |  |  |  |

### `LFDIG.app_draft`: Application Draft (온라인청약진행)

An online application as it is filled in; its answers are wiped when it is submitted or after seven days.

Transaction; 170,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `draft_id` | 진행ID | bigint | no | PK |  |  |  |  |
| `account_id` | 회원ID | bigint | no |  | `LFDIG.online_account.account_id` |  |  |  |
| `quote_id` | 설계ID | bigint |  |  | `LFDIG.quote.quote_id` |  |  |  |
| `product_code` | 상품코드 | char(6) | no |  | *`LFPRD.PRODUCT.PROD_CD`* |  |  |  |
| `step` | 단계 | char(2) | no |  |  | [DRAFT_STEP](#code-draft_step) |  |  |
| `answers` | 입력값 | jsonb |  |  |  |  | special |  |
| `started_at` | 시작일시 | timestamptz | no |  |  |  |  |  |
| `updated_at` | 수정일시 | timestamptz | no |  |  |  |  |  |
| `submitted_at` | 제출일시 | timestamptz |  |  |  |  |  |  |
| `expires_at` | 만료일시 | timestamptz | no |  |  |  |  |  |
| `app_no` | 청약번호 | char(12) |  |  | *`LFNB.APPLICATION.APP_NO`* |  |  |  |

### `LFDIG.e_signature`: Electronic Signature (전자서명)

Signatures on applications, mandates, alterations, claims and declarations: the document's hash and the eIDAS level.

Log; 690,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `signature_id` | 서명ID | bigint | no | PK |  |  |  |  |
| `account_id` | 회원ID | bigint | no |  | `LFDIG.online_account.account_id` |  |  |  |
| `purpose` | 목적 | char(2) | no |  |  | [SIGN_PURPOSE](#code-sign_purpose) |  |  |
| `document_ref` | 문서참조 | varchar(40) | no |  |  |  |  |  |
| `document_hash` | 문서해시 | char(64) | no |  |  |  |  | SHA-256 of the signed PDF |
| `signature_level` | 서명수준 | char(3) | no |  |  | [SIGN_LEVEL](#code-sign_level) |  |  |
| `otp_verified` | OTP 확인여부 | boolean | no |  |  |  |  |  |
| `client_ip` | 접속IP | inet |  |  |  |  |  |  |
| `signed_at` | 서명일시 | timestamptz | no |  |  |  |  |  |

### `LFDIG.inquiry`: Inquiry (1:1문의)

Questions customers sent through the portal, and the answers.

Transaction; 52,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `inquiry_id` | 문의ID | bigint | no | PK |  |  |  |  |
| `account_id` | 회원ID | bigint | no |  | `LFDIG.online_account.account_id` |  |  |  |
| `category` | 문의유형 | char(2) | no |  |  | [INQ_CAT](#code-inq_cat) |  |  |
| `subject` | 제목 | varchar(200) | no |  |  |  |  |  |
| `body` | 내용 | varchar(4000) | no |  |  |  | personal |  |
| `status` | 상태 | char(2) | no |  |  | [INQ_STAT](#code-inq_stat) |  |  |
| `created_at` | 접수일시 | timestamptz | no |  |  |  |  |  |
| `answered_at` | 답변일시 | timestamptz |  |  |  |  |  |  |
| `answered_by` | 답변자 | varchar(10) |  |  | *`LFREF.STAFF_USER.USER_ID`* |  |  |  |
| `answer` | 답변 | varchar(4000) |  |  |  |  | personal |  |

### `LFDIG.notification`: Notification (알림)

What was sent to each customer: payments due and failed, claim updates, documents, alterations, security; kept for 90 days.

Log; 900,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `notification_id` | 알림ID | bigint | no | PK |  |  |  |  |
| `account_id` | 회원ID | bigint | no |  | `LFDIG.online_account.account_id` |  |  |  |
| `notif_type` | 알림유형 | char(2) | no |  |  | [NOTIF_TYP](#code-notif_typ) |  |  |
| `channel` | 발송채널 | char(2) | no |  |  | [DELIVERY_CHNL](#code-delivery_chnl) |  |  |
| `policy_no` | 증권번호 | char(12) |  |  | *`LFPOL.POLICY.POL_NO`* |  |  |  |
| `title` | 제목 | varchar(200) | no |  |  |  |  |  |
| `sent_at` | 발송일시 | timestamptz | no |  |  |  |  |  |
| `read_at` | 확인일시 | timestamptz |  |  |  |  |  |  |

### `LFDIG.notice`: Notice (공지사항)

Notices on the portal.

Reference; 40 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `notice_id` | 공지ID | integer | no | PK |  |  |  |  |
| `title` | 제목 | varchar(200) | no |  |  |  |  |  |
| `body` | 내용 | varchar(4000) | no |  |  |  |  |  |
| `pinned` | 상단고정 | boolean | no |  |  |  |  | Default false. |
| `published_at` | 게시일시 | timestamptz | no |  |  |  |  |  |
| `retired_at` | 게시종료일시 | timestamptz |  |  |  |  |  |  |

### `LFDIG.faq`: Frequently Asked Question (자주묻는질문)

The help centre's questions and answers.

Reference; 60 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `faq_id` | FAQ ID | integer | no | PK |  |  |  |  |
| `category` | 분류 | char(2) | no |  |  | [INQ_CAT](#code-inq_cat) |  |  |
| `question` | 질문 | varchar(500) | no |  |  |  |  |  |
| `answer` | 답변 | varchar(4000) | no |  |  |  |  |  |
| `sort_order` | 정렬순서 | smallint | no |  |  |  |  |  |
| `active` | 사용여부 | boolean | no |  |  |  |  | Default true. |

### `LFDIG.product_listing`: Product Listing (온라인상품전시)

The products sold online and what the site says of them.

Reference; 14 rows at SF 1 (fixed).

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `listing_id` | 전시ID | integer | no | PK |  |  |  |  |
| `product_code` | 상품코드 | char(6) | no | UQ | *`LFPRD.PRODUCT.PROD_CD`* |  |  |  |
| `headline` | 제목 | varchar(200) | no |  |  |  |  |  |
| `summary` | 요약 | varchar(1000) | no |  |  |  |  |  |
| `min_age` | 최소가입연령 | smallint | no |  |  |  |  |  |
| `max_age` | 최대가입연령 | smallint | no |  |  |  |  |  |
| `from_premium` | 최저보험료 | numeric(9,2) |  |  |  |  |  |  |
| `sort_order` | 정렬순서 | smallint | no |  |  |  |  |  |
| `listed_from` | 전시시작일 | date | no |  |  |  |  |  |
| `listed_to` | 전시종료일 | date |  |  |  |  |  |  |

### `LFDIG.cookie_consent`: Cookie Consent (쿠키동의)

Visitors' choices on analytics and marketing cookies (ePrivacy Regulations 2011, S.I. No. 336 of 2011).

Log; 1,100,000 rows at SF 1.

| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |
|---|---|---|---|---|---|---|---|---|
| `consent_id` | 동의ID | bigint | no | PK |  |  |  |  |
| `visitor_hash` | 방문자해시 | char(64) | no |  |  |  |  |  |
| `analytics` | 분석 쿠키 | boolean | no |  |  |  |  |  |
| `marketing` | 마케팅 쿠키 | boolean | no |  |  |  |  |  |
| `policy_version` | 쿠키정책 버전 | varchar(10) | no |  |  |  |  |  |
| `consented_at` | 동의일시 | timestamptz | no |  |  |  |  |  |

## Code lists

### <a id="code-ind"></a>IND: Indicator (여부)

`Y` Yes (예), `N` No (아니요)

### <a id="code-role"></a>ROLE: Staff Role (직무역할)

`UW` Underwriter (인수심사자), `CA` Claims assessor (보험금심사자), `CS` Customer service (고객상담), `PA` Policy administration (계약관리), `FN` Finance (재무), `AC` Actuarial (계리), `CO` Compliance (준법감시), `SS` Sales support (영업지원), `AD` System administrator (시스템관리자)

### <a id="code-user_stat"></a>USER_STAT: Staff User Status (사용자상태)

`AC` Active (재직), `LV` On leave (휴직), `LF` Left (퇴직)

### <a id="code-day_stat"></a>DAY_STAT: Business Day Status (영업일상태)

`OP` Open (영업중), `CL` Closed (마감)

### <a id="code-run_stat"></a>RUN_STAT: Batch Run Status (배치실행상태)

`OK` Succeeded (성공), `FL` Failed (실패), `RN` Running (실행중)

### <a id="code-unit"></a>UNIT: Unit (단위)

`PCT` Percent (퍼센트), `DAY` Days (일), `BDY` Business days (영업일), `MTH` Months (개월), `YR` Years (년), `EUR` Euro (유로), `CNT` Count (건)

### <a id="code-province"></a>PROVINCE: Province (지방)

`L` Leinster (렌스터), `M` Munster (먼스터), `C` Connacht (코노트), `U` Ulster (part of) (얼스터(일부))

### <a id="code-pty_typ"></a>PTY_TYP: Party Type (고객구분)

`P` Person (개인), `O` Organisation (법인)

### <a id="code-ttl"></a>TTL: Title (호칭)

`MR` Mr (Mr), `MRS` Mrs (Mrs), `MS` Ms (Ms), `MX` Mx (Mx), `DR` Dr (Dr)

### <a id="code-gender"></a>GENDER: Gender (성별)

`M` Male (남), `F` Female (여), `X` Not specified (미지정)

### <a id="code-rate_gender"></a>RATE_GENDER: Rating Gender (요율성별)

`M` Male (policies before 21 December 2012) (남(2012-12-21 이전 계약)), `F` Female (policies before 21 December 2012) (여(2012-12-21 이전 계약)), `U` Unisex (남녀공통)

### <a id="code-marital"></a>MARITAL: Marital Status (혼인상태)

`SG` Single (미혼), `MR` Married (기혼), `CP` Civil partnership (시민동반자), `SP` Separated (별거), `DV` Divorced (이혼), `WD` Widowed (사별)

### <a id="code-income_band"></a>INCOME_BAND: Income Band (소득구간)

`1` Under 30,000 EUR (3만 유로 미만), `2` 30,000 to 50,000 EUR (3만~5만 유로), `3` 50,000 to 80,000 EUR (5만~8만 유로), `4` 80,000 to 120,000 EUR (8만~12만 유로), `5` Over 120,000 EUR (12만 유로 초과)

### <a id="code-occ_class"></a>OCC_CLASS: Occupation Class (직업등급)

`1` Professional and office (사무·전문직), `2` Light manual (경작업), `3` Skilled manual (숙련 현장직), `4` Heavy manual or hazardous (중작업·위험직)

### <a id="code-pty_stat"></a>PTY_STAT: Party Status (고객상태)

`AC` Active (정상), `DM` Dormant (휴면), `DC` Deceased (사망), `CL` Closed (거래종료)

### <a id="code-chnl"></a>CHNL: Sales Channel (판매채널)

`DS` Direct sales force (전속영업), `TA` Tied agent (전속대리점), `BA` Bancassurance (방카슈랑스), `BK` Broker (중개사), `DR` Direct (phone and web) (다이렉트), `CS` Corporate schemes (단체)

### <a id="code-addr_typ"></a>ADDR_TYP: Address Type (주소구분)

`HM` Home (자택), `WK` Work (직장), `CR` Correspondence (우편물수령지)

### <a id="code-contact_typ"></a>CONTACT_TYP: Contact Type (연락처구분)

`MB` Mobile (휴대전화), `HP` Home phone (자택전화), `WP` Work phone (직장전화), `EM` Email (이메일)

### <a id="code-consent_typ"></a>CONSENT_TYP: Consent Type (동의유형)

`HD` Processing of health data (GDPR Article 9) (건강정보 처리(GDPR 제9조)), `TP` Sharing with reinsurers and medical providers (재보험사·의료기관 제공), `ED` Documents by electronic means (전자문서 수신), `MK` Marketing (마케팅 활용), `RS` Research and analytics (통계·분석 활용)

### <a id="code-capture_chnl"></a>CAPTURE_CHNL: Capture Channel (수집채널)

`PA` Paper form (서면), `ES` Electronic signature (전자서명), `PH` Recorded call (녹취), `PT` Customer portal (고객포털), `AP` Mobile app (모바일앱)

### <a id="code-rel_typ"></a>REL_TYP: Relationship Type (관계유형)

`SP` Spouse or civil partner (배우자), `CH` Child (자녀), `PA` Parent (부모), `SB` Sibling (형제자매), `GD` Guardian (후견인), `EM` Employer (고용주), `KP` Key person (핵심인력)

### <a id="code-chg_typ"></a>CHG_TYP: Party Change Type (고객정보변경유형)

`NM` Name (성명), `AD` Address (주소), `CT` Contact (연락처), `OC` Occupation (직업), `ST` Status (상태), `CN` Consent (동의), `SM` Smoker status (흡연여부)

### <a id="code-chg_chnl"></a>CHG_CHNL: Change Channel (변경채널)

`PH` Phone (전화), `PT` Customer portal (고객포털), `AP` Mobile app (모바일앱), `AV` Adviser (판매인), `LT` Letter (서신), `BT` Batch (배치)

### <a id="code-prod_family"></a>PROD_FAMILY: Product Family (상품군)

`TA` Term assurance (정기보험), `MP` Mortgage protection (주택담보대출 보장보험), `WL` Whole of life (종신보험), `SI` Specified illness (중대질병보험), `IP` Income protection (소득보장보험), `HC` Hospital cash (입원일당보험), `SP` Savings plan (unit-linked) (적립형 저축(변액)), `EN` Endowment (with-profits) (양로보험(유배당)), `PN` Pension (연금저축), `AN` Annuity (즉시연금), `GL` Group life (단체 사망보험), `GI` Group income protection (단체 소득보장보험)

### <a id="code-prod_basis"></a>PROD_BASIS: Product Basis (상품유형)

`PR` Protection (보장성), `SV` Savings and investment (저축성), `PN` Pension (연금), `AN` Annuity (연금지급)

### <a id="code-profit"></a>PROFIT: Profit Participation (배당구분)

`NP` Non-profit (무배당), `WP` With-profits (유배당), `UL` Unit-linked (변액)

### <a id="code-sii_lob"></a>SII_LOB: Solvency II Line of Business (life) (Solvency II 생명 사업라인)

`29` Health insurance (similar to life) (건강보험(생명유사)), `30` Insurance with profit participation (유배당보험), `31` Index-linked and unit-linked insurance (지수연계·변액보험), `32` Other life insurance (기타 생명보험)

### <a id="code-ifrs17_model"></a>IFRS17_MODEL: IFRS 17 Measurement Model (IFRS17 측정모형)

`GMM` General measurement model (일반모형), `VFA` Variable fee approach (변동수수료접근법), `PAA` Premium allocation approach (보험료배분접근법)

### <a id="code-prod_stat"></a>PROD_STAT: Product Status (상품상태)

`SL` On sale (판매중), `CL` Closed to new business (판매중지), `DV` In development (개발중)

### <a id="code-ver_stat"></a>VER_STAT: Version Status (버전상태)

`AC` In force (적용중), `CL` Closed (종료)

### <a id="code-ben_role"></a>BEN_ROLE: Benefit Role (담보구분)

`BS` Basic benefit (주계약), `RD` Rider (특약)

### <a id="code-ben_typ"></a>BEN_TYP: Benefit Type (급부유형)

`DT` Death (사망), `TI` Terminal illness (말기질환), `SI` Specified illness (중대질병), `PS` Partial specified illness (부분 중대질병), `CB` Children's benefit (자녀 보장), `IP` Income replacement (소득보장), `HC` Hospital cash (입원일당), `WP` Waiver of premium (납입면제), `AD` Accidental death (재해사망), `MT` Maturity (만기), `AN` Annuity (연금), `UV` Value on death (unit-linked) (사망 시 적립금)

### <a id="code-ben_basis"></a>BEN_BASIS: Benefit Basis (급부산정기준)

`LS` Lump sum (일시금), `IN` Monthly income (월지급), `DY` Daily amount (일당), `UV` Unit value (적립금)

### <a id="code-risk_typ"></a>RISK_TYP: Risk Type (위험유형)

`MT` Mortality (사망률), `SI` Specified illness incidence (중대질병 발생률), `IP` Disability inception (장해 발생률), `IR` Disability recovery (장해 회복률), `LG` Annuitant mortality (연금 생존자 사망률)

### <a id="code-rule_typ"></a>RULE_TYP: Underwriting Rule Type (인수규칙유형)

`AG` Age (연령), `SA` Sum assured limit (가입금액 한도), `BM` Body mass index (BMI), `OC` Occupation (직업), `DQ` Disclosure answer (고지 답변), `SM` Smoker status (흡연), `AC` Aggregate cover (non-medical limit) (누적가입액(무진단 한도)), `RI` Reinsurer's automatic binding limit (재보험 자동인수한도), `FN` Financial underwriting (재정심사)

### <a id="code-rule_outcome"></a>RULE_OUTCOME: Rule Outcome (규칙결과)

`AC` Accept (승낙), `RF` Refer to an underwriter (심사자 이관), `EV` Call for evidence (추가서류 요청), `DC` Decline (거절)

### <a id="code-fund_typ"></a>FUND_TYP: Fund Type (펀드유형)

`CS` Cash (현금성), `BD` Bond (채권형), `MX` Managed (mixed) (혼합형), `EQ` Equity (주식형), `PR` Property (부동산형), `AB` Absolute return (절대수익형), `WP` With-profits (유배당)

### <a id="code-price_stat"></a>PRICE_STAT: Price Status (기준가상태)

`PU` Published (공시), `PR` Provisional (잠정), `SU` Dealing suspended (거래정지)

### <a id="code-prod_doc_typ"></a>PROD_DOC_TYP: Product Document Type (상품문서유형)

`PC` Policy conditions (약관), `KF` Key features (상품요약서), `KD` Key information document (PRIIPs) (핵심정보문서(PRIIPs)), `RP` Statement of reasonable projection (예상수익 설명서), `TS` Terms summary (주요내용 요약)

### <a id="code-org_lvl"></a>ORG_LVL: Organisation Level (조직레벨)

`HO` Head office (본사), `DV` Division (사업부), `RG` Region (지역본부), `AR` Area (지역단), `BR` Branch or team (지점·팀)

### <a id="code-open_stat"></a>OPEN_STAT: Open Status (운영상태)

`OP` Open (운영), `CL` Closed (폐쇄)

### <a id="code-intmed_typ"></a>INTMED_TYP: Intermediary Type (중개기관유형)

`BF` Broker firm (중개법인), `BK` Bank partner (제휴은행), `TA` Tied agency (전속대리점)

### <a id="code-comm_basis"></a>COMM_BASIS: Commission Basis (수수료지급방식)

`IN` Indemnity (advanced, clawed back) (선지급(환수조건)), `NI` Non-indemnity (earned as received) (수납시 지급), `LV` Level (균등)

### <a id="code-partner_stat"></a>PARTNER_STAT: Partner Status (제휴상태)

`AC` Active (정상), `SU` Suspended (정지), `TM` Terminated (해촉)

### <a id="code-agt_typ"></a>AGT_TYP: Seller Type (판매인유형)

`EA` Employed adviser (전속 재무설계 직원), `TA` Tied agent (전속대리점 판매인), `BS` Bank staff (은행 판매직원), `BA` Broker adviser (중개사 판매인), `TS` Telesales (전화판매)

### <a id="code-qual"></a>QUAL: Qualification (자격)

`QFA` Qualified Financial Adviser (QFA), `CFP` Certified Financial Planner (CFP), `APA` Accredited Product Adviser (APA), `SUP` Supervised (not yet qualified) (감독하 판매(자격취득 전))

### <a id="code-move_rsn"></a>MOVE_RSN: Move Reason (소속변경사유)

`JN` Joined (위촉), `PR` Promotion (승진), `TR` Transfer (이동), `RO` Reorganisation (조직개편), `RJ` Rejoined (재위촉)

### <a id="code-comm_typ"></a>COMM_TYP: Commission Type (수수료유형)

`IN` Initial (초년도), `RN` Renewal (계속), `TR` Trail (fund-based) (적립금 기준 계속), `PB` Persistency bonus (유지보너스), `SP` Single premium (일시납)

### <a id="code-comm_entry"></a>COMM_ENTRY: Commission Entry Type (수수료원장구분)

`CA` Calculated (계산), `CF` Confirmed (확정), `PD` Paid (지급), `CB` Clawed back (환수)

### <a id="code-stmt_stat"></a>STMT_STAT: Statement Status (명세서상태)

`DR` Draft (작성), `IS` Issued (발행), `PD` Paid (지급완료)

### <a id="code-cover_basis"></a>COVER_BASIS: Cover Basis (피보험자구성)

`SL` Single life (단생), `JF` Joint life, first death (연생(선사망)), `DL` Dual life (개별 2인)

### <a id="code-pay_freq"></a>PAY_FREQ: Payment Frequency (납입주기)

`MO` Monthly (월납), `QT` Quarterly (3개월납), `HY` Half-yearly (6개월납), `AN` Annually (연납), `SP` Single premium (일시납)

### <a id="code-pay_mthd"></a>PAY_MTHD: Payment Method (납입방법)

`DD` SEPA direct debit (SEPA 자동이체), `CC` Card (카드), `BT` Bank transfer (계좌송금), `PR` Payroll deduction (급여공제), `CQ` Cheque (수표)

### <a id="code-app_stat"></a>APP_STAT: Application Status (청약상태)

`RC` Received (접수), `UW` In underwriting (심사중), `PE` Pending evidence (서류대기), `AC` Accepted (승낙), `CO` Counter-offer made (조건부 승낙 제시), `DC` Declined (거절), `PP` Postponed (연기), `WD` Withdrawn (철회), `NT` Not taken up (미성립), `IS` Issued (계약성립)

### <a id="code-app_ben_stat"></a>APP_BEN_STAT: Applied Benefit Status (청약담보상태)

`AC` Accepted as applied (청약대로 승낙), `MD` Accepted with terms (조건부 승낙), `DC` Declined (거절), `WD` Withdrawn (철회)

### <a id="code-app_role"></a>APP_ROLE: Application Party Role (청약관계자역할)

`BN` Beneficiary (수익자), `AS` Assignee (lender) (질권자(대출기관)), `TR` Trustee (수탁자), `PY` Premium payer (납입자)

### <a id="code-discl_section"></a>DISCL_SECTION: Disclosure Section (고지영역)

`HL` Health (건강), `LS` Lifestyle (생활습관), `FH` Family history (가족력), `OC` Occupation (직업), `TR` Travel and residence (여행·거주), `FN` Financial (재정)

### <a id="code-evid_typ"></a>EVID_TYP: Medical Evidence Type (심사자료유형)

`GP` GP report (주치의 소견서), `PM` Nurse screening (간호사 방문검진), `BL` Blood profile (혈액검사), `EC` ECG (심전도), `MD` Medical examination (의사 진단), `TU` Tele-underwriting interview (전화심사), `FQ` Financial questionnaire (재정질문서)

### <a id="code-evid_result"></a>EVID_RESULT: Evidence Result (심사자료결과)

`NR` Normal (정상), `AB` Abnormal (이상), `IC` Inconclusive (판정불가), `OS` Outstanding (미회신)

### <a id="code-decision_lvl"></a>DECISION_LVL: Decision Level (결정단계)

`AU` Automatic (자동심사), `UW` Underwriter (심사자), `SU` Senior underwriter (선임심사자), `CM` Chief Medical Officer (의적심사), `RI` Reinsurer (facultative) (재보험사(임의))

### <a id="code-uw_decision"></a>UW_DECISION: Underwriting Decision (인수결정)

`ST` Standard (표준체), `RT` Rated (할증), `EX` Exclusion (부담보), `PP` Postponed (연기), `DC` Declined (거절)

### <a id="code-uw_rsn"></a>UW_RSN: Underwriting Reason (인수사유)

`MD` Medical history (병력), `BM` Body mass index (BMI), `OC` Occupation (직업), `PU` Hazardous pursuits (위험취미), `TR` Travel or residence (여행·거주), `FN` Financial (재정), `FH` Family history (가족력), `SM` Smoking (흡연), `AG` Age or limits (연령·한도)

### <a id="code-pol_stat"></a>POL_STAT: Policy Status (계약상태)

`IF` In force (정상), `PH` Premium holiday (납입유예), `PU` Paid-up (납입중지(감액완납)), `LP` Lapsed (실효), `SR` Surrendered (해지), `CO` Cancelled in cooling-off (청약철회), `MT` Matured (만기), `DC` Ended by death claim (사망소멸), `EX` Expired (기간만료), `CV` Converted (전환)

### <a id="code-stat_rsn"></a>STAT_RSN: Status Reason (상태변경사유)

`NB` New business (신계약), `NP` Non-payment (미납), `RQ` Customer request (고객요청), `CL` Claim (보험금), `MT` Maturity (만기), `EX` End of term (기간만료), `CO` Cooling-off (청약철회), `CV` Conversion option (전환특약), `RI` Reinstated (부활), `PU` Made paid-up (감액완납)

### <a id="code-pol_role"></a>POL_ROLE: Policy Party Role (계약관계자역할)

`OW` Policyholder (계약자), `L1` Life assured (주피보험자), `L2` Second life assured (종피보험자), `PY` Premium payer (납입자), `BN` Beneficiary (수익자), `TR` Trustee (수탁자), `AS` Assignee (질권자), `AT` Attorney (대리인)

### <a id="code-ben_stat"></a>BEN_STAT: Benefit Status (담보상태)

`IF` In force (유지), `TM` Terminated (소멸), `CL` Claimed (지급완료), `EX` Expired (만료)

### <a id="code-unit_txn_typ"></a>UNIT_TXN_TYP: Unit Transaction Type (적립금거래유형)

`AL` Premium allocation (보험료 투입), `SI` Switch in (펀드변경 입), `SO` Switch out (펀드변경 출), `PF` Policy fee (계약관리비용), `RC` Risk benefit charge (위험보험료), `MC` Fund management charge (펀드운용보수), `WD` Partial withdrawal (중도인출), `SR` Full surrender (해지), `DT` Death (사망), `MT` Maturity (만기), `LB` Loyalty bonus (장기유지보너스)

### <a id="code-bonus_typ"></a>BONUS_TYP: Bonus Type (배당유형)

`RV` Reversionary (annual) (연례 배당), `TB` Terminal (종료 배당)

### <a id="code-alt_typ"></a>ALT_TYP: Alteration Type (계약변경유형)

`CB` Change of bank mandate (납입계좌 변경), `CF` Change of frequency (납입주기 변경), `CD` Change of collection day (이체일 변경), `IA` Indexation accepted (물가연동 증액 수락), `ID` Indexation declined (물가연동 증액 거절), `RS` Sum assured reduced (감액), `IS` Sum assured increased (증액), `RR` Rider removed (특약 해지), `RA` Rider added (특약 부가), `CO` Change of ownership (계약자 변경), `AS` Assignment (질권설정), `AR` Assignment released (질권해지), `BN` Beneficiary or trust change (수익자·신탁 변경), `FS` Fund switch (펀드변경), `PU` Made paid-up (감액완납), `PH` Premium holiday (납입유예), `CV` Conversion option exercised (전환특약 행사), `RD` Redirection of future premiums (향후 보험료 배분 변경)

### <a id="code-alt_stat"></a>ALT_STAT: Alteration Status (변경처리상태)

`RQ` Requested (접수), `AP` Applied (처리완료), `RJ` Rejected (반려), `WD` Withdrawn (취소)

### <a id="code-loan_stat"></a>LOAN_STAT: Policy Loan Status (약관대출상태)

`OP` Open (대출중), `RP` Repaid (상환완료), `OS` Offset at claim or surrender (지급액 상계)

### <a id="code-loan_txn_typ"></a>LOAN_TXN_TYP: Loan Transaction Type (대출거래유형)

`AD` Advance (대출실행), `RP` Repayment (원금상환), `IC` Interest charged (이자발생), `IP` Interest paid (이자납입), `OF` Offset (상계)

### <a id="code-surr_typ"></a>SURR_TYP: Payout Type (해지·인출유형)

`FS` Full surrender (해지), `PW` Partial withdrawal (중도인출), `CO` Cooling-off cancellation (청약철회), `TF` Transfer out (pension) (타사 이전(연금)), `LV` Lapse with a value (실효 환급)

### <a id="code-surr_stat"></a>SURR_STAT: Payout Status (지급처리상태)

`RQ` Requested (접수), `PD` Paid (지급), `CN` Cancelled (취소)

### <a id="code-reinst_decision"></a>REINST_DECISION: Reinstatement Decision (부활결정)

`AC` Accepted (승낙), `RT` Accepted with rating (할증 승낙), `DC` Declined (거절)

### <a id="code-doc_issue_typ"></a>DOC_ISSUE_TYP: Issued Document Type (발급문서유형)

`SC` Policy schedule (보험증권), `BS` Annual benefit statement (연간 보장내역서), `TC` Tax relief certificate (세금공제 증명서), `PC` Premium payment certificate (납입증명서), `SV` Surrender value quotation (해약환급금 안내서), `AS` Assignment acknowledgement (질권설정 확인서), `PE` Pension statement (연금 적립 명세서)

### <a id="code-delivery_chnl"></a>DELIVERY_CHNL: Delivery Channel (발송채널)

`PO` Post (우편), `EM` Email (이메일), `PT` Customer portal (고객포털), `SM` SMS (문자), `AP` App notification (앱 알림)

### <a id="code-annuity_typ"></a>ANNUITY_TYP: Annuity Type (연금형태)

`SL` Single life (단생), `JL` Joint life (부부형), `GT` Guaranteed period (보증기간부)

### <a id="code-scheme_typ"></a>SCHEME_TYP: Pension Arrangement (연금유형)

`PP` Personal pension (개인연금), `PR` PRSA (PRSA), `PB` Personal retirement bond (퇴직연금 이전계좌), `EX` Executive pension (임원연금), `AR` Approved retirement fund (승인 은퇴펀드(ARF))

### <a id="code-method_typ"></a>METHOD_TYP: Payment Method Type (결제수단유형)

`DD` SEPA direct debit mandate (SEPA 자동이체 위임), `CC` Card token (카드 토큰)

### <a id="code-seq_typ"></a>SEQ_TYP: SEPA Sequence Type (pain.008) (SEPA 순서유형)

`FRST` First (최초), `RCUR` Recurrent (반복), `FNAL` Final (최종), `OOFF` One-off (1회)

### <a id="code-method_stat"></a>METHOD_STAT: Payment Method Status (결제수단상태)

`AC` Active (사용), `CN` Cancelled (해지), `EX` Expired (36 months unused) (만료(36개월 미사용)), `SU` Suspended (정지)

### <a id="code-inst_stat"></a>INST_STAT: Instalment Status (회차상태)

`DU` Due (청구), `PD` Paid (수납), `UP` Unpaid (미납), `RT` Returned (반환), `WV` Waived (waiver of premium) (납입면제), `HL` Premium holiday (납입유예), `CN` Cancelled (취소)

### <a id="code-return_rsn"></a>RETURN_RSN: Return Reason (ISO 20022) (반환사유(ISO 20022))

`AC01` Incorrect account number (계좌번호 오류), `AC04` Closed account (해지계좌), `AC06` Blocked account (거래정지 계좌), `AM04` Insufficient funds (잔액부족), `MD01` No mandate (위임 없음), `MD06` Refund requested by the payer (납입자 환불요청), `MS02` Refused by the payer (납입자 거부), `MS03` Reason not specified (사유 미기재), `SL01` Service of the payer's bank (납입자 은행 서비스)

### <a id="code-coll_run_stat"></a>COLL_RUN_STAT: Collection Run Status (출금파일상태)

`SB` Submitted (전송), `ST` Settled (정산), `RJ` Rejected (거부)

### <a id="code-pmt_purpose"></a>PMT_PURPOSE: Payment Purpose (결제목적)

`FP` First premium (초회보험료), `AR` Arrears (미납보험료), `LR` Loan repayment (대출상환), `RN` Reinstatement (부활), `TP` Top-up (추가납입)

### <a id="code-pmt_result"></a>PMT_RESULT: Payment Result (결제결과)

`OK` Approved (승인), `DN` Declined (거절), `ER` Error (오류), `CN` Abandoned (중단)

### <a id="code-refund_typ"></a>REFUND_TYP: Refund Type (환급유형)

`CO` Cooling-off (청약철회), `OV` Overpayment (과납), `DC` Premiums after death (사망 후 납입분), `DP` Duplicate payment (이중납입)

### <a id="code-refund_stat"></a>REFUND_STAT: Refund Status (환급상태)

`RQ` Requested (접수), `PD` Paid (지급), `CN` Cancelled (취소)

### <a id="code-notice_typ"></a>NOTICE_TYP: Arrears Notice Type (미납안내유형)

`MP` Missed payment (미납 안내), `R1` Reminder (납입 독촉), `LW` Lapse warning (실효 예고), `LC` Lapse confirmation (실효 통지), `RO` Reinstatement offer (부활 안내)

### <a id="code-notice_result"></a>NOTICE_RESULT: Notice Result (안내결과)

`PD` Paid after notice (납입), `LP` Lapsed (실효), `OP` Open (진행중)

### <a id="code-clm_typ"></a>CLM_TYP: Claim Type (청구유형)

`DT` Death (사망), `TI` Terminal illness (말기질환), `SI` Specified illness (중대질병), `PS` Partial specified illness (부분 중대질병), `CB` Children's benefit (자녀 보장), `IP` Income protection (소득보장), `HC` Hospital cash (입원일당), `WP` Waiver of premium (납입면제), `AD` Accidental death (재해사망), `MT` Maturity (만기)

### <a id="code-clm_stat"></a>CLM_STAT: Claim Status (청구상태)

`RG` Registered (접수), `AS` Assessing (심사중), `PI` Pending information (서류보완), `AP` Admitted (지급결정), `DC` Declined (부지급), `PD` Paid (지급완료), `CL` Closed (종결), `RO` Reopened (재개), `WD` Withdrawn (취하)

### <a id="code-cause"></a>CAUSE: Cause Group (ICD-10 chapter) (원인군(ICD-10 대분류))

`NE` Neoplasms (C00-D48) (신생물), `CV` Circulatory (I00-I99) (순환계), `RS` Respiratory (J00-J99) (호흡계), `NV` Nervous system (G00-G99) (신경계), `MH` Mental and behavioural (F00-F99) (정신·행동), `MS` Musculoskeletal (M00-M99) (근골격계), `AC` External causes and injury (S00-Y98) (외인·손상), `OT` Other (기타)

### <a id="code-liability"></a>LIABILITY: Liability (면부책)

`AD` Admitted (지급), `PA` Partly admitted (일부지급), `DC` Declined (부지급), `EX` Excluded (면책)

### <a id="code-decline_rsn"></a>DECLINE_RSN: Decline Reason (부지급사유)

`NP` Non-disclosure or misrepresentation (고지의무 위반), `EX` Exclusion applies (면책사항), `SP` Survival period not met (생존기간 미충족), `DF` Definition not met (지급기준 미충족), `DP` Deferred period not served (대기기간 미경과), `LP` Policy not in force (계약 효력 없음), `FR` Fraud (사기)

### <a id="code-remedy"></a>REMEDY: Remedy (Consumer Insurance Contracts Act 2019) (구제조치(소비자보험계약법 2019))

`FP` Paid in full (전액지급), `PR` Proportionate reduction (비례감액), `AV` Avoided (fraudulent) (계약해제(사기)), `NA` Not applicable (해당없음)

### <a id="code-clm_doc_typ"></a>CLM_DOC_TYP: Claim Document Type (청구서류유형)

`CF` Claim form (청구서), `DC` Death certificate (사망진단서), `MR` Medical report (의무기록), `AP` Attending physician's statement (주치의 소견서), `ID` Proof of identity (신분증명), `GP` Grant of probate or administration (유언검인·상속관리 증서), `CR` Coroner's report (검시관 보고서), `PS` Payslips and earnings (급여명세), `HD` Hospital discharge (퇴원확인서), `BK` Bank details (계좌정보)

### <a id="code-verify_stat"></a>VERIFY_STAT: Verification Status (확인상태)

`RC` Received (접수), `OK` Verified (확인), `RJ` Rejected (반려), `MS` Missing (미제출)

### <a id="code-asmt_lvl"></a>ASMT_LVL: Assessment Level (심사단계)

`AU` Automated (자동심사), `CA` Claims assessor (심사자), `SA` Senior assessor (선임심사자), `CM` Chief Medical Officer (의적심사), `RI` Reinsurer referral (재보험사 협의)

### <a id="code-asmt_result"></a>ASMT_RESULT: Assessment Result (심사결과)

`AD` Admit (지급), `PI` Information needed (서류보완), `DC` Decline (부지급), `RF` Refer (상위이관)

### <a id="code-inv_typ"></a>INV_TYP: Investigation Type (조사유형)

`MR` Medical records review (의무기록 조사), `FI` Field investigation (현장조사), `SI` Special investigation (특별조사), `IM` Independent medical examination (독립 의료심사)

### <a id="code-inv_finding"></a>INV_FINDING: Investigation Finding (조사결과)

`NF` Nothing found (이상없음), `ND` Non-disclosure found (고지위반 확인), `FR` Fraud suspected (사기의심), `IC` Inconclusive (판단불가)

### <a id="code-clm_pmt_typ"></a>CLM_PMT_TYP: Claim Payment Type (보험금지급유형)

`LS` Lump sum (일시금), `IB` Income benefit instalment (소득보장 정기지급), `IN` Interest on late settlement (지연이자), `RV` Reversal (환수)

### <a id="code-pmt_mthd"></a>PMT_MTHD: Payout Method (지급방법)

`CT` SEPA credit transfer (SEPA 송금), `CQ` Cheque (수표), `OF` Offset (상계)

### <a id="code-pmt_stat"></a>PMT_STAT: Payout Status (송금상태)

`IS` Issued (지급지시), `ST` Settled (지급완료), `RT` Returned (반송), `CN` Cancelled (취소)

### <a id="code-treaty_typ"></a>TREATY_TYP: Treaty Type (특약유형)

`QS` Quota share (비례(QS)), `SP` Surplus (초과액), `CA` Catastrophe excess of loss (거대재해 초과손해)

### <a id="code-rein_basis"></a>REIN_BASIS: Reinsurance Basis (출재방식)

`RP` Risk premium (위험보험료), `OT` Original terms (원보험조건)

### <a id="code-cess_stat"></a>CESS_STAT: Cession Status (출재상태)

`AC` Active (유지), `TM` Terminated (종료), `CL` Claimed (회수)

### <a id="code-acct_class"></a>ACCT_CLASS: Account Class (계정분류)

`AS` Asset (자산), `LB` Liability (부채), `EQ` Equity (자본), `IN` Income (수익), `EX` Expense (비용)

### <a id="code-ifrs17_line"></a>IFRS17_LINE: IFRS 17 Line (IFRS17 표시항목)

`IR` Insurance revenue (보험수익), `IS` Insurance service expenses (보험서비스비용), `RI` Reinsurance contracts held (보유재보험), `IF` Insurance finance income or expenses (보험금융손익), `NA` Not an IFRS 17 line (해당없음)

### <a id="code-dr_cr"></a>DR_CR: Debit or Credit (차대구분)

`DR` Debit (차변), `CR` Credit (대변)

### <a id="code-profit_grp"></a>PROFIT_GRP: Profitability Group (IFRS 17, paragraph 16) (수익성 집합(IFRS17 문단16))

`ON` Onerous at initial recognition (손실부담), `NS` No significant possibility of becoming onerous (손실부담 가능성 유의적이지 않음), `RM` Remaining (기타)

### <a id="code-jrnl_src"></a>JRNL_SRC: Journal Source (분개원천)

`BI` Billing (수납), `CL` Claims (보험금), `CM` Commission (수수료), `RI` Reinsurance (재보험), `SV` Surrenders and payouts (해지·인출), `LN` Policy loans (약관대출), `UL` Unit funds (적립금), `AN` Annuities (연금지급), `AC` Actuarial valuation (계리평가)

### <a id="code-contact_chnl"></a>CONTACT_CHNL: Contact Channel (상담채널)

`PH` Phone (전화), `EM` Email (이메일), `WC` Web chat (채팅), `PT` Customer portal (고객포털), `AV` Adviser (판매인), `LT` Letter (서신), `AP` Mobile app (모바일앱)

### <a id="code-direction"></a>DIRECTION: Direction (방향)

`IN` Inbound (인바운드), `OU` Outbound (아웃바운드)

### <a id="code-topic"></a>TOPIC: Contact Topic (상담주제)

`BL` Billing (수납), `CL` Claims (보험금), `AL` Alterations (계약변경), `SV` Values and surrender (환급금·해지), `TX` Tax certificates (세금 증명), `PN` Pensions (연금), `BR` Bereavement (사망 안내), `CM` Complaint (민원), `GN` General (일반)

### <a id="code-contact_result"></a>CONTACT_RESULT: Contact Result (상담결과)

`RS` Resolved (해결), `FU` Follow-up (후속처리), `TR` Transferred (이관), `CB` Callback (콜백)

### <a id="code-cmpl_cat"></a>CMPL_CAT: Complaint Category (민원유형)

`SL` Sales and advice (판매·권유), `CL` Claim decision (보험금 결정), `SV` Service and delay (서비스·지연), `BL` Billing (수납), `CH` Charges (비용), `IN` Investment performance (투자성과), `DP` Data protection (개인정보)

### <a id="code-cmpl_outcome"></a>CMPL_OUTCOME: Complaint Outcome (민원결과)

`UP` Upheld (수용), `PU` Partly upheld (일부수용), `NU` Not upheld (불수용), `WD` Withdrawn (취하)

### <a id="code-cmpl_stat"></a>CMPL_STAT: Complaint Status (민원상태)

`OP` Open (처리중), `CL` Closed (종결), `OM` With the Ombudsman (옴부즈만 진행)

### <a id="code-audit_action"></a>AUDIT_ACTION: Audit Action (감사행위)

`C` Create (생성), `R` Read (조회), `U` Update (수정), `D` Delete (삭제), `X` Export (반출)

### <a id="code-access_typ"></a>ACCESS_TYP: Access Type (접근유형)

`VW` View (조회), `SR` Search (검색), `EX` Export (다운로드), `PR` Print (출력)

### <a id="code-access_purpose"></a>ACCESS_PURPOSE: Access Purpose (접근목적)

`CS` Customer service (고객상담), `UW` Underwriting (인수심사), `CL` Claims (보험금), `AU` Audit (감사), `DS` Data subject request (정보주체 요청), `FR` Fraud prevention (사기방지), `AC` Actuarial (계리)

### <a id="code-dsr_typ"></a>DSR_TYP: Data Subject Request Type (GDPR) (정보주체 요청유형(GDPR))

`AC` Access (Article 15) (열람(제15조)), `RE` Rectification (Article 16) (정정(제16조)), `ER` Erasure (Article 17) (삭제(제17조)), `RS` Restriction (Article 18) (처리제한(제18조)), `PO` Portability (Article 20) (이동(제20조)), `OB` Objection (Article 21) (반대(제21조))

### <a id="code-dsr_outcome"></a>DSR_OUTCOME: Request Outcome (요청처리결과)

`FU` Fulfilled (이행), `PF` Partly fulfilled (일부이행), `RF` Refused under an exemption (예외사유 거부), `WD` Withdrawn (취하)

### <a id="code-account_stat"></a>ACCOUNT_STAT: Online Account Status (온라인회원상태)

`AC` Active (정상), `PE` Pending verification (인증대기), `LK` Locked (잠김), `CL` Closed (탈퇴)

### <a id="code-login_result"></a>LOGIN_RESULT: Login Result (로그인결과)

`OK` Signed in (성공), `PW` Wrong password (비밀번호 오류), `MF` Second factor failed (2차인증 실패), `LK` Account locked (계정잠김)

### <a id="code-idv_method"></a>IDV_METHOD: Identity Check Method (본인확인방법)

`DL` Document and liveness (신분증·얼굴인증), `BV` Bank account verification (계좌인증), `OT` One-time passcode (일회용 비밀번호)

### <a id="code-idv_purpose"></a>IDV_PURPOSE: Identity Check Purpose (본인확인목적)

`RG` Registration (회원가입), `AP` Application (청약), `CL` Claim (청구), `AL` Alteration (계약변경), `PW` Password reset (비밀번호 재설정)

### <a id="code-idv_result"></a>IDV_RESULT: Identity Check Result (본인확인결과)

`PS` Passed (통과), `FL` Failed (실패), `RF` Referred (수동확인)

### <a id="code-quote_stat"></a>QUOTE_STAT: Quote Status (설계상태)

`CA` Calculated (계산), `SV` Saved (저장), `AP` Applied for (청약연결), `EX` Expired (만료)

### <a id="code-draft_step"></a>DRAFT_STEP: Application Draft Step (온라인청약단계)

`AP` Applicant (가입자정보), `HL` Health questions (건강고지), `CV` Cover and beneficiaries (보장·수익자), `PY` Payment mandate (자동이체 위임), `SG` Signature (서명), `SB` Submitted (제출), `EX` Expired (만료)

### <a id="code-sign_purpose"></a>SIGN_PURPOSE: Signature Purpose (서명목적)

`AP` Application (청약), `MN` Direct debit mandate (자동이체 위임), `AL` Alteration (계약변경), `CL` Claim (청구), `DC` Declaration (확인서)

### <a id="code-sign_level"></a>SIGN_LEVEL: Electronic Signature Level (eIDAS) (전자서명 수준(eIDAS))

`SES` Simple (단순), `AES` Advanced (고급), `QES` Qualified (적격)

### <a id="code-inq_cat"></a>INQ_CAT: Inquiry Category (문의유형)

`BL` Billing (수납), `CL` Claims (보험금), `AL` Alterations (계약변경), `SV` Values (환급금), `TX` Tax (세금), `PT` Portal (포털 이용), `OT` Other (기타)

### <a id="code-inq_stat"></a>INQ_STAT: Inquiry Status (문의상태)

`OP` Open (접수), `AN` Answered (답변완료), `CL` Closed (종결)

### <a id="code-notif_typ"></a>NOTIF_TYP: Notification Type (알림유형)

`PD` Payment due (납입예정), `PF` Payment failed (출금실패), `CL` Claim update (청구진행), `DC` Document available (문서도착), `AL` Alteration done (변경완료), `SC` Security (보안)
