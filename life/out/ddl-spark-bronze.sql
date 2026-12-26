-- Written by tools/life_model.py from life/model. Do not edit: change the model and run it again.

-- The lakehouse bronze copies of KMLIF01 and KMLDG01 (docs/adr/0003): one schema B_<source schema>
-- per source schema in KMBRZ01, append-only, each row with the change it came in (_cdc_op I, U or D),
-- when, in which batch, and the day it was loaded, by which the table is partitioned.

CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFREF;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFPTY;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFPRD;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFAGY;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFCOM;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFNB;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFPOL;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFBIL;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFCLM;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFRI;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFACC;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFSVC;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFAUD;
CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_LFDIG;

CREATE TABLE KMBRZ01.B_LFREF.CODE_GRP (
  CODE_GRP_CD    VARCHAR(20)  COMMENT 'Code Group Code',
  CODE_GRP_NM    VARCHAR(100) COMMENT 'Code Group Name',
  CODE_GRP_NM_KO VARCHAR(100) COMMENT 'Code Group Korean Name',
  ACTV_IND       CHAR(1)      COMMENT 'Active Indicator',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Code Group';

CREATE TABLE KMBRZ01.B_LFREF.CODE (
  CODE_GRP_CD VARCHAR(20)  COMMENT 'Code Group Code',
  CODE_VAL    VARCHAR(4)   COMMENT 'Code Value',
  CODE_NM     VARCHAR(100) COMMENT 'Code Name',
  CODE_NM_KO  VARCHAR(100) COMMENT 'Code Korean Name',
  SORT_SEQ    SMALLINT     COMMENT 'Sort Sequence',
  ACTV_IND    CHAR(1)      COMMENT 'Active Indicator',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Code';

CREATE TABLE KMBRZ01.B_LFREF.COUNTY (
  COUNTY_CD   CHAR(2)     COMMENT 'County Code',
  COUNTY_NM   VARCHAR(30) COMMENT 'County Name',
  PROVINCE_CD CHAR(1)     COMMENT 'Province Code',
  NUTS3_CD    CHAR(5)     COMMENT 'NUTS 3 Region Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'County';

CREATE TABLE KMBRZ01.B_LFREF.STAFF_USER (
  USER_ID       VARCHAR(10)  COMMENT 'User Identifier',
  USER_NM       VARCHAR(80)  COMMENT 'User Name',
  DEPT_NM       VARCHAR(80)  COMMENT 'Department Name',
  ROLE_CD       CHAR(2)      COMMENT 'Role Code',
  ORG_UNIT_ID   INT          COMMENT 'Organisation Unit Identifier',
  EMAIL_ADDR    VARCHAR(120) COMMENT 'Email Address',
  USER_STAT_CD  CHAR(2)      COMMENT 'User Status Code',
  LAST_LOGIN_TS TIMESTAMP    COMMENT 'Last Login Timestamp',
  CRT_TS        TIMESTAMP    COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Staff User';

CREATE TABLE KMBRZ01.B_LFREF.USER_CRED (
  USER_ID       VARCHAR(10)  COMMENT 'User Identifier',
  PWD_HASH      VARCHAR(200) COMMENT 'Password Hash',
  FAIL_CNT      SMALLINT     COMMENT 'Failed Sign-in Count',
  LOCK_UNTIL_TS TIMESTAMP    COMMENT 'Locked Until Timestamp',
  PWD_CHG_TS    TIMESTAMP    COMMENT 'Password Changed Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'User Credential';

CREATE TABLE KMBRZ01.B_LFREF.BUS_DAY (
  BUS_DT         DATE        COMMENT 'Business Date',
  BANK_HOL_IND   CHAR(1)     COMMENT 'Bank Holiday Indicator',
  HOL_NM         VARCHAR(60) COMMENT 'Holiday Name',
  TARGET_DAY_IND CHAR(1)     COMMENT 'TARGET2 Day Indicator',
  DAY_STAT_CD    CHAR(2)     COMMENT 'Day Status Code',
  OPEN_TS        TIMESTAMP   COMMENT 'Opened Timestamp',
  CLOSE_TS       TIMESTAMP   COMMENT 'Closed Timestamp',
  CLOSE_USER_ID  VARCHAR(10) COMMENT 'Closed By User',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Business Day';

CREATE TABLE KMBRZ01.B_LFREF.BUS_PARM (
  PARM_CD     VARCHAR(30)   COMMENT 'Parameter Code',
  EFF_FROM_DT DATE          COMMENT 'Effective From Date',
  EFF_TO_DT   DATE          COMMENT 'Effective To Date',
  PARM_NM     VARCHAR(100)  COMMENT 'Parameter Name',
  PARM_VAL    DECIMAL(18,4) COMMENT 'Parameter Value',
  UNIT_CD     VARCHAR(3)    COMMENT 'Unit Code',
  SRC_TXT     VARCHAR(300)  COMMENT 'Source Text',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Business Parameter';

CREATE TABLE KMBRZ01.B_LFREF.BATCH_RUN (
  RUN_ID      BIGINT        COMMENT 'Run Identifier',
  JOB_NM      VARCHAR(60)   COMMENT 'Job Name',
  BUS_DT      DATE          COMMENT 'Business Date',
  START_TS    TIMESTAMP     COMMENT 'Started Timestamp',
  END_TS      TIMESTAMP     COMMENT 'Ended Timestamp',
  RUN_STAT_CD CHAR(2)       COMMENT 'Run Status Code',
  ROW_CNT     BIGINT        COMMENT 'Row Count',
  ERR_TXT     VARCHAR(1000) COMMENT 'Error Text',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Batch Run';

CREATE TABLE KMBRZ01.B_LFPTY.PARTY (
  PTY_ID         BIGINT       COMMENT 'Party Identifier',
  PTY_NO         CHAR(10)     COMMENT 'Party Number',
  PTY_TYP_CD     CHAR(1)      COMMENT 'Party Type Code',
  TTL_CD         VARCHAR(3)   COMMENT 'Title Code',
  GIVEN_NM       VARCHAR(60)  COMMENT 'Given Name',
  FAMILY_NM      VARCHAR(60)  COMMENT 'Family Name',
  ORG_NM         VARCHAR(160) COMMENT 'Organisation Name',
  BIRTH_DT       DATE         COMMENT 'Birth Date',
  GENDER_CD      CHAR(1)      COMMENT 'Gender Code',
  PPSN_HASH      CHAR(64)     COMMENT 'PPS Number Hash',
  PPSN_MASK      CHAR(9)      COMMENT 'PPS Number Masked',
  NATNLTY_CD     CHAR(2)      COMMENT 'Nationality Code',
  OCC_CD         CHAR(4)      COMMENT 'Occupation Code',
  OCC_CLASS_CD   CHAR(1)      COMMENT 'Occupation Class Code',
  SMOKER_IND     CHAR(1)      COMMENT 'Smoker Indicator',
  MARITAL_CD     CHAR(2)      COMMENT 'Marital Status Code',
  INCOME_BAND_CD CHAR(1)      COMMENT 'Income Band Code',
  VULN_IND       CHAR(1)      COMMENT 'Vulnerable Customer Indicator',
  PTY_STAT_CD    CHAR(2)      COMMENT 'Party Status Code',
  DEATH_DT       DATE         COMMENT 'Death Date',
  ACQ_CHNL_CD    CHAR(2)      COMMENT 'Acquisition Channel Code',
  FIRST_POL_DT   DATE         COMMENT 'First Policy Date',
  MKTG_CNSNT_IND CHAR(1)      COMMENT 'Marketing Consent Indicator',
  CRT_TS         TIMESTAMP    COMMENT 'Created Timestamp',
  UPD_TS         TIMESTAMP    COMMENT 'Updated Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Party';

CREATE TABLE KMBRZ01.B_LFPTY.PTY_ADDR (
  ADDR_ID       BIGINT      COMMENT 'Address Identifier',
  PTY_ID        BIGINT      COMMENT 'Party Identifier',
  ADDR_TYP_CD   CHAR(2)     COMMENT 'Address Type Code',
  ADDR_LN1      VARCHAR(80) COMMENT 'Address Line 1',
  ADDR_LN2      VARCHAR(80) COMMENT 'Address Line 2',
  TOWN_NM       VARCHAR(40) COMMENT 'Town Name',
  COUNTY_CD     CHAR(2)     COMMENT 'County Code',
  EIRCODE       CHAR(8)     COMMENT 'Eircode',
  CTRY_CD       CHAR(2)     COMMENT 'Country Code',
  PRIM_IND      CHAR(1)     COMMENT 'Primary Indicator',
  VALID_FROM_DT DATE        COMMENT 'Valid From Date',
  VALID_TO_DT   DATE        COMMENT 'Valid To Date',
  CRT_TS        TIMESTAMP   COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Party Address';

CREATE TABLE KMBRZ01.B_LFPTY.PTY_CONTACT (
  CONTACT_ID     BIGINT       COMMENT 'Contact Identifier',
  PTY_ID         BIGINT       COMMENT 'Party Identifier',
  CONTACT_TYP_CD CHAR(2)      COMMENT 'Contact Type Code',
  CONTACT_VAL    VARCHAR(120) COMMENT 'Contact Value',
  PRIM_IND       CHAR(1)      COMMENT 'Primary Indicator',
  VERIFIED_IND   CHAR(1)      COMMENT 'Verified Indicator',
  VERIFIED_TS    TIMESTAMP    COMMENT 'Verified Timestamp',
  CRT_TS         TIMESTAMP    COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Party Contact';

CREATE TABLE KMBRZ01.B_LFPTY.PTY_CONSENT (
  CONSENT_ID      BIGINT    COMMENT 'Consent Identifier',
  PTY_ID          BIGINT    COMMENT 'Party Identifier',
  CONSENT_TYP_CD  CHAR(2)   COMMENT 'Consent Type Code',
  CONSENT_IND     CHAR(1)   COMMENT 'Consent Indicator',
  CONSENT_TS      TIMESTAMP COMMENT 'Consent Timestamp',
  CAPTURE_CHNL_CD CHAR(2)   COMMENT 'Capture Channel Code',
  EXPIRY_DT       DATE      COMMENT 'Expiry Date',
  WITHDRAWN_TS    TIMESTAMP COMMENT 'Withdrawn Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Party Consent';

CREATE TABLE KMBRZ01.B_LFPTY.ORG_PARTY (
  PTY_ID       BIGINT        COMMENT 'Party Identifier',
  CRO_NO       VARCHAR(8)    COMMENT 'Company Registration Number',
  VAT_NO       VARCHAR(12)   COMMENT 'VAT Number',
  NACE_CD      VARCHAR(5)    COMMENT 'NACE Code',
  EMPLOYEE_CNT INT           COMMENT 'Employee Count',
  FOUNDED_DT   DATE          COMMENT 'Founded Date',
  TURNOVER_AMT DECIMAL(15,2) COMMENT 'Turnover Amount',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Organisation Party';

CREATE TABLE KMBRZ01.B_LFPTY.PTY_RELATION (
  REL_ID     BIGINT    COMMENT 'Relation Identifier',
  PTY_ID     BIGINT    COMMENT 'Party Identifier',
  REL_PTY_ID BIGINT    COMMENT 'Related Party Identifier',
  REL_TYP_CD CHAR(2)   COMMENT 'Relation Type Code',
  CRT_TS     TIMESTAMP COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Party Relation';

CREATE TABLE KMBRZ01.B_LFPTY.PTY_CHG_HIST (
  HIST_ID     BIGINT       COMMENT 'History Identifier',
  CHG_TS      TIMESTAMP    COMMENT 'Change Timestamp',
  PTY_ID      BIGINT       COMMENT 'Party Identifier',
  CHG_TYP_CD  CHAR(2)      COMMENT 'Change Type Code',
  COL_NM      VARCHAR(30)  COMMENT 'Column Name',
  OLD_VAL     VARCHAR(500) COMMENT 'Old Value',
  NEW_VAL     VARCHAR(500) COMMENT 'New Value',
  CHG_CHNL_CD CHAR(2)      COMMENT 'Change Channel Code',
  CHG_USER_ID VARCHAR(10)  COMMENT 'Changed By User',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Party Change History';

CREATE TABLE KMBRZ01.B_LFPRD.PRODUCT (
  PROD_ID         INT           COMMENT 'Product Identifier',
  PROD_CD         CHAR(6)       COMMENT 'Product Code',
  PROD_NM         VARCHAR(120)  COMMENT 'Product Name',
  PROD_FAMILY_CD  CHAR(2)       COMMENT 'Product Family Code',
  PROD_BASIS_CD   CHAR(2)       COMMENT 'Product Basis Code',
  PROFIT_CD       CHAR(2)       COMMENT 'Profit Participation Code',
  SII_LOB_CD      CHAR(2)       COMMENT 'Solvency II Line of Business Code',
  IFRS17_MODEL_CD CHAR(3)       COMMENT 'IFRS 17 Measurement Model Code',
  GROUP_IND       CHAR(1)       COMMENT 'Group Scheme Indicator',
  RENEWABLE_IND   CHAR(1)       COMMENT 'Renewable Indicator',
  LEVY_IND        CHAR(1)       COMMENT 'Life Levy Indicator',
  SALE_START_DT   DATE          COMMENT 'Sale Start Date',
  SALE_END_DT     DATE          COMMENT 'Sale End Date',
  PROD_STAT_CD    CHAR(2)       COMMENT 'Product Status Code',
  CURR_CD         CHAR(3)       COMMENT 'Currency Code',
  MIN_ENTRY_AGE   SMALLINT      COMMENT 'Minimum Entry Age',
  MAX_ENTRY_AGE   SMALLINT      COMMENT 'Maximum Entry Age',
  MAX_EXPIRY_AGE  SMALLINT      COMMENT 'Maximum Expiry Age',
  DESC_TXT        VARCHAR(1000) COMMENT 'Description',
  CRT_TS          TIMESTAMP     COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Product';

CREATE TABLE KMBRZ01.B_LFPRD.PROD_VER (
  VER_ID      INT          COMMENT 'Version Identifier',
  PROD_ID     INT          COMMENT 'Product Identifier',
  VER_NO      SMALLINT     COMMENT 'Version Number',
  VER_NM      VARCHAR(60)  COMMENT 'Version Name',
  EFF_FROM_DT DATE         COMMENT 'Effective From Date',
  EFF_TO_DT   DATE         COMMENT 'Effective To Date',
  UNISEX_IND  CHAR(1)      COMMENT 'Unisex Rates Indicator',
  VAL_INT_RT  DECIMAL(6,4) COMMENT 'Valuation Interest Rate',
  EXP_LOAD_RT DECIMAL(6,4) COMMENT 'Expense Loading Rate',
  POL_FEE_AMT DECIMAL(9,2) COMMENT 'Monthly Policy Fee Amount',
  VER_STAT_CD CHAR(2)      COMMENT 'Version Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Product Version';

CREATE TABLE KMBRZ01.B_LFPRD.BENEFIT (
  BEN_ID          INT          COMMENT 'Benefit Identifier',
  BEN_CD          VARCHAR(12)  COMMENT 'Benefit Code',
  BEN_NM          VARCHAR(120) COMMENT 'Benefit Name',
  BEN_ROLE_CD     CHAR(2)      COMMENT 'Benefit Role Code',
  BEN_TYP_CD      CHAR(2)      COMMENT 'Benefit Type Code',
  BEN_BASIS_CD    CHAR(2)      COMMENT 'Benefit Basis Code',
  DEFER_WEEKS     SMALLINT     COMMENT 'Deferred Period Weeks',
  SURVIVAL_DAYS   SMALLINT     COMMENT 'Survival Period Days',
  MAX_PAY_CNT     INT          COMMENT 'Maximum Payment Count',
  INDEX_OPT_IND   CHAR(1)      COMMENT 'Indexation Option Indicator',
  CONVERT_OPT_IND CHAR(1)      COMMENT 'Conversion Option Indicator',
  DESC_TXT        VARCHAR(500) COMMENT 'Description',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Benefit';

CREATE TABLE KMBRZ01.B_LFPRD.PROD_BEN (
  VER_ID        INT           COMMENT 'Version Identifier',
  BEN_ID        INT           COMMENT 'Benefit Identifier',
  MAND_IND      CHAR(1)       COMMENT 'Mandatory Indicator',
  MIN_SA_AMT    DECIMAL(13,2) COMMENT 'Minimum Sum Assured Amount',
  MAX_SA_AMT    DECIMAL(13,2) COMMENT 'Maximum Sum Assured Amount',
  DFLT_SA_AMT   DECIMAL(13,2) COMMENT 'Default Sum Assured Amount',
  MAX_SA_PCT    DECIMAL(5,2)  COMMENT 'Maximum Percent of Basic Cover',
  MIN_ENTRY_AGE SMALLINT      COMMENT 'Minimum Entry Age',
  MAX_ENTRY_AGE SMALLINT      COMMENT 'Maximum Entry Age',
  SORT_SEQ      SMALLINT      COMMENT 'Sort Sequence',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Product Benefit';

CREATE TABLE KMBRZ01.B_LFPRD.PREM_RATE (
  RATE_ID        BIGINT        COMMENT 'Rate Identifier',
  VER_ID         INT           COMMENT 'Version Identifier',
  BEN_ID         INT           COMMENT 'Benefit Identifier',
  RATE_GENDER_CD CHAR(1)       COMMENT 'Rating Gender Code',
  SMOKER_IND     CHAR(1)       COMMENT 'Smoker Indicator',
  ENTRY_AGE      SMALLINT      COMMENT 'Entry Age',
  TERM_YRS       SMALLINT      COMMENT 'Term Years',
  PAY_TERM_YRS   SMALLINT      COMMENT 'Premium Term Years',
  OCC_CLASS_CD   CHAR(1)       COMMENT 'Occupation Class Code',
  RATE_PER_UNIT  DECIMAL(11,5) COMMENT 'Rate per Unit',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Premium Rate';

CREATE TABLE KMBRZ01.B_LFPRD.RISK_TABLE (
  TABLE_CD    VARCHAR(12)  COMMENT 'Table Code',
  TABLE_NM    VARCHAR(100) COMMENT 'Table Name',
  RISK_TYP_CD CHAR(2)      COMMENT 'Risk Type Code',
  SELECT_YRS  SMALLINT     COMMENT 'Select Period Years',
  BASIS_YR    SMALLINT     COMMENT 'Basis Year',
  SRC_TXT     VARCHAR(300) COMMENT 'Source Text',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Risk Table';

CREATE TABLE KMBRZ01.B_LFPRD.RISK_RATE (
  TABLE_CD       VARCHAR(12)   COMMENT 'Table Code',
  AGE            SMALLINT      COMMENT 'Age',
  RATE_GENDER_CD CHAR(1)       COMMENT 'Rating Gender Code',
  SMOKER_IND     CHAR(1)       COMMENT 'Smoker Indicator',
  DUR_YR         SMALLINT      COMMENT 'Duration Year',
  RATE_VAL       DECIMAL(10,8) COMMENT 'Rate Value',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Risk Rate';

CREATE TABLE KMBRZ01.B_LFPRD.UW_RULE (
  RULE_ID      INT           COMMENT 'Rule Identifier',
  RULE_CD      VARCHAR(12)   COMMENT 'Rule Code',
  RULE_NM      VARCHAR(120)  COMMENT 'Rule Name',
  PROD_ID      INT           COMMENT 'Product Identifier',
  BEN_ID       INT           COMMENT 'Benefit Identifier',
  RULE_TYP_CD  CHAR(2)       COMMENT 'Rule Type Code',
  COND_TXT     VARCHAR(1000) COMMENT 'Condition Text',
  OUTCOME_CD   CHAR(2)       COMMENT 'Outcome Code',
  PRIORITY_SEQ SMALLINT      COMMENT 'Priority Sequence',
  ACTV_IND     CHAR(1)       COMMENT 'Active Indicator',
  EFF_FROM_DT  DATE          COMMENT 'Effective From Date',
  EFF_TO_DT    DATE          COMMENT 'Effective To Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Underwriting Rule';

CREATE TABLE KMBRZ01.B_LFPRD.SV_FACTOR (
  VER_ID       INT          COMMENT 'Version Identifier',
  TERM_YRS     SMALLINT     COMMENT 'Term Years',
  PAY_TERM_YRS SMALLINT     COMMENT 'Premium Term Years',
  POL_YR       SMALLINT     COMMENT 'Policy Year',
  RSV_FACTOR   DECIMAL(9,4) COMMENT 'Reserve Factor',
  SV_FACTOR    DECIMAL(9,4) COMMENT 'Surrender Value Factor',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Surrender Value Factor';

CREATE TABLE KMBRZ01.B_LFPRD.BONUS_RATE (
  VER_ID      INT          COMMENT 'Version Identifier',
  BONUS_YR    SMALLINT     COMMENT 'Bonus Year',
  RV_RT       DECIMAL(6,4) COMMENT 'Reversionary Bonus Rate',
  TB_RT       DECIMAL(6,4) COMMENT 'Terminal Bonus Rate',
  DECLARED_DT DATE         COMMENT 'Declared Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Bonus Rate';

CREATE TABLE KMBRZ01.B_LFPRD.FUND (
  FUND_CD     CHAR(4)      COMMENT 'Fund Code',
  FUND_NM     VARCHAR(80)  COMMENT 'Fund Name',
  FUND_TYP_CD CHAR(2)      COMMENT 'Fund Type Code',
  RISK_CLASS  SMALLINT     COMMENT 'Summary Risk Indicator',
  AMC_PCT     DECIMAL(5,3) COMMENT 'Annual Management Charge Percent',
  LAUNCH_DT   DATE         COMMENT 'Launch Date',
  CLOSE_DT    DATE         COMMENT 'Close Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Fund';

CREATE TABLE KMBRZ01.B_LFPRD.FUND_PRICE (
  FUND_CD       CHAR(4)       COMMENT 'Fund Code',
  PRICE_DT      DATE          COMMENT 'Price Date',
  UNIT_PRICE    DECIMAL(12,6) COMMENT 'Unit Price',
  PRICE_STAT_CD CHAR(2)       COMMENT 'Price Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Fund Price';

CREATE TABLE KMBRZ01.B_LFPRD.PROD_DOC (
  DOC_ID     INT          COMMENT 'Document Identifier',
  VER_ID     INT          COMMENT 'Version Identifier',
  DOC_TYP_CD CHAR(2)      COMMENT 'Document Type Code',
  DOC_TITLE  VARCHAR(200) COMMENT 'Document Title',
  FILE_NM    VARCHAR(120) COMMENT 'File Name',
  PUBL_DT    DATE         COMMENT 'Published Date',
  RETIRE_DT  DATE         COMMENT 'Retired Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Product Document';

CREATE TABLE KMBRZ01.B_LFAGY.ORG_UNIT (
  ORG_UNIT_ID        INT         COMMENT 'Organisation Unit Identifier',
  ORG_UNIT_CD        CHAR(6)     COMMENT 'Organisation Unit Code',
  ORG_UNIT_NM        VARCHAR(80) COMMENT 'Organisation Unit Name',
  ORG_LVL_CD         CHAR(2)     COMMENT 'Organisation Level Code',
  PARENT_ORG_UNIT_ID INT         COMMENT 'Parent Organisation Unit Identifier',
  CHNL_CD            CHAR(2)     COMMENT 'Channel Code',
  COUNTY_CD          CHAR(2)     COMMENT 'County Code',
  OPEN_DT            DATE        COMMENT 'Opened Date',
  CLOSE_DT           DATE        COMMENT 'Closed Date',
  OPEN_STAT_CD       CHAR(2)     COMMENT 'Open Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Organisation Unit';

CREATE TABLE KMBRZ01.B_LFAGY.INTERMEDIARY (
  INTMED_ID       INT          COMMENT 'Intermediary Identifier',
  INTMED_CD       CHAR(6)      COMMENT 'Intermediary Code',
  INTMED_NM       VARCHAR(120) COMMENT 'Intermediary Name',
  INTMED_TYP_CD   CHAR(2)      COMMENT 'Intermediary Type Code',
  CBI_REF         VARCHAR(12)  COMMENT 'Regulator Reference Number',
  AGENCY_DT       DATE         COMMENT 'Agency Start Date',
  TERM_DT         DATE         COMMENT 'Agency End Date',
  COMM_BASIS_CD   CHAR(2)      COMMENT 'Commission Basis Code',
  PARTNER_STAT_CD CHAR(2)      COMMENT 'Partner Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Intermediary';

CREATE TABLE KMBRZ01.B_LFAGY.AGENT (
  AGT_ID          INT         COMMENT 'Seller Identifier',
  AGT_CD          CHAR(7)     COMMENT 'Seller Code',
  AGT_NM          VARCHAR(80) COMMENT 'Seller Name',
  AGT_TYP_CD      CHAR(2)     COMMENT 'Seller Type Code',
  INTMED_ID       INT         COMMENT 'Intermediary Identifier',
  ORG_UNIT_ID     INT         COMMENT 'Organisation Unit Identifier',
  QUAL_CD         CHAR(3)     COMMENT 'Qualification Code',
  QUAL_DT         DATE        COMMENT 'Qualified Date',
  HIRE_DT         DATE        COMMENT 'Appointed Date',
  TERM_DT         DATE        COMMENT 'Terminated Date',
  PARTNER_STAT_CD CHAR(2)     COMMENT 'Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Seller';

CREATE TABLE KMBRZ01.B_LFAGY.AGT_ASSIGN_HIST (
  ASSIGN_ID   BIGINT  COMMENT 'Assignment Identifier',
  AGT_ID      INT     COMMENT 'Seller Identifier',
  ORG_UNIT_ID INT     COMMENT 'Organisation Unit Identifier',
  FROM_DT     DATE    COMMENT 'From Date',
  TO_DT       DATE    COMMENT 'To Date',
  MOVE_RSN_CD CHAR(2) COMMENT 'Move Reason Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Seller Assignment History';

CREATE TABLE KMBRZ01.B_LFAGY.SALES_TARGET (
  TARGET_ID         BIGINT        COMMENT 'Target Identifier',
  ORG_UNIT_ID       INT           COMMENT 'Organisation Unit Identifier',
  TARGET_MTH_DT     DATE          COMMENT 'Target Month',
  NB_CNT_TGT        INT           COMMENT 'New Policies Target',
  APE_TGT_AMT       DECIMAL(13,2) COMMENT 'Annual Premium Equivalent Target',
  PERSIST13_TGT_PCT DECIMAL(5,2)  COMMENT '13-Month Persistency Target Percent',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Sales Target';

CREATE TABLE KMBRZ01.B_LFCOM.COMM_SCALE (
  SCALE_ID      INT          COMMENT 'Scale Identifier',
  PROD_ID       INT          COMMENT 'Product Identifier',
  CHNL_CD       CHAR(2)      COMMENT 'Channel Code',
  COMM_TYP_CD   CHAR(2)      COMMENT 'Commission Type Code',
  POL_YR_FROM   SMALLINT     COMMENT 'Policy Year From',
  POL_YR_TO     SMALLINT     COMMENT 'Policy Year To',
  COMM_PCT      DECIMAL(7,4) COMMENT 'Commission Percent',
  CLAWBACK_MTHS SMALLINT     COMMENT 'Clawback Months',
  EFF_FROM_DT   DATE         COMMENT 'Effective From Date',
  EFF_TO_DT     DATE         COMMENT 'Effective To Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Commission Scale';

CREATE TABLE KMBRZ01.B_LFCOM.COMM_STMT (
  STMT_NO      CHAR(12)      COMMENT 'Statement Number',
  SETL_MTH_DT  DATE          COMMENT 'Settlement Month',
  INTMED_ID    INT           COMMENT 'Intermediary Identifier',
  AGT_ID       INT           COMMENT 'Seller Identifier',
  GROSS_AMT    DECIMAL(13,2) COMMENT 'Gross Commission Amount',
  CLAWBACK_AMT DECIMAL(13,2) COMMENT 'Clawback Amount',
  NET_AMT      DECIMAL(13,2) COMMENT 'Net Amount',
  PAID_DT      DATE          COMMENT 'Paid Date',
  PMT_REF      VARCHAR(35)   COMMENT 'Payment Reference',
  STMT_STAT_CD CHAR(2)       COMMENT 'Statement Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Commission Statement';

CREATE TABLE KMBRZ01.B_LFCOM.COMM_LEDGER (
  LEDGER_ID    BIGINT        COMMENT 'Ledger Identifier',
  SETL_MTH_DT  DATE          COMMENT 'Settlement Month',
  AGT_ID       INT           COMMENT 'Seller Identifier',
  INTMED_ID    INT           COMMENT 'Intermediary Identifier',
  POL_ID       BIGINT        COMMENT 'Policy Identifier',
  COMM_TYP_CD  CHAR(2)       COMMENT 'Commission Type Code',
  ENTRY_TYP_CD CHAR(2)       COMMENT 'Entry Type Code',
  BASE_AMT     DECIMAL(13,2) COMMENT 'Base Amount',
  COMM_PCT     DECIMAL(7,4)  COMMENT 'Commission Percent',
  COMM_AMT     DECIMAL(13,2) COMMENT 'Commission Amount',
  STMT_NO      CHAR(12)      COMMENT 'Statement Number',
  CRT_TS       TIMESTAMP     COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Commission Ledger';

CREATE TABLE KMBRZ01.B_LFNB.APPLICATION (
  APP_ID          BIGINT        COMMENT 'Application Identifier',
  APP_NO          CHAR(12)      COMMENT 'Application Number',
  PROD_ID         INT           COMMENT 'Product Identifier',
  VER_ID          INT           COMMENT 'Version Identifier',
  OWNER_PTY_ID    BIGINT        COMMENT 'Policyholder Party Identifier',
  LIFE1_PTY_ID    BIGINT        COMMENT 'First Life Assured Party Identifier',
  LIFE2_PTY_ID    BIGINT        COMMENT 'Second Life Assured Party Identifier',
  COVER_BASIS_CD  CHAR(2)       COMMENT 'Cover Basis Code',
  AGT_ID          INT           COMMENT 'Seller Identifier',
  INTMED_ID       INT           COMMENT 'Intermediary Identifier',
  CHNL_CD         CHAR(2)       COMMENT 'Channel Code',
  APP_DT          DATE          COMMENT 'Application Date',
  SIGN_DT         DATE          COMMENT 'Signed Date',
  TERM_YRS        SMALLINT      COMMENT 'Term Years',
  PAY_TERM_YRS    SMALLINT      COMMENT 'Premium Term Years',
  PAY_FREQ_CD     CHAR(2)       COMMENT 'Payment Frequency Code',
  PAY_MTHD_CD     CHAR(2)       COMMENT 'Payment Method Code',
  MODAL_PREM_AMT  DECIMAL(11,2) COMMENT 'Modal Premium Amount',
  SINGLE_PREM_AMT DECIMAL(13,2) COMMENT 'Single Premium Amount',
  LEVY_AMT        DECIMAL(9,2)  COMMENT 'Life Levy Amount',
  INDEX_IND       CHAR(1)       COMMENT 'Indexation Indicator',
  LOAN_AMT        DECIMAL(13,2) COMMENT 'Mortgage Loan Amount',
  LOAN_INT_RT     DECIMAL(6,4)  COMMENT 'Mortgage Interest Rate',
  APP_STAT_CD     CHAR(2)       COMMENT 'Application Status Code',
  AUTO_UW_IND     CHAR(1)       COMMENT 'Automatic Underwriting Indicator',
  UW_USER_ID      VARCHAR(10)   COMMENT 'Underwriter User Identifier',
  DECISION_DT     DATE          COMMENT 'Decision Date',
  ISSUE_DT        DATE          COMMENT 'Issued Date',
  CRT_TS          TIMESTAMP     COMMENT 'Created Timestamp',
  UPD_TS          TIMESTAMP     COMMENT 'Updated Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Application';

CREATE TABLE KMBRZ01.B_LFNB.APP_BEN (
  APP_BEN_ID      BIGINT        COMMENT 'Applied Benefit Identifier',
  APP_ID          BIGINT        COMMENT 'Application Identifier',
  BEN_ID          INT           COMMENT 'Benefit Identifier',
  LIFE_PTY_ID     BIGINT        COMMENT 'Life Assured Party Identifier',
  SA_AMT          DECIMAL(13,2) COMMENT 'Sum Assured Amount',
  TERM_YRS        SMALLINT      COMMENT 'Term Years',
  STD_PREM_AMT    DECIMAL(11,2) COMMENT 'Standard Premium Amount',
  MODAL_PREM_AMT  DECIMAL(11,2) COMMENT 'Modal Premium Amount',
  LOADING_PCT     DECIMAL(6,2)  COMMENT 'Loading Percent',
  PER_MILLE_AMT   DECIMAL(7,2)  COMMENT 'Per Mille Extra Amount',
  APP_BEN_STAT_CD CHAR(2)       COMMENT 'Applied Benefit Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Applied Benefit';

CREATE TABLE KMBRZ01.B_LFNB.APP_PARTY (
  APP_PTY_ID BIGINT       COMMENT 'Application Party Identifier',
  APP_ID     BIGINT       COMMENT 'Application Identifier',
  PTY_ID     BIGINT       COMMENT 'Party Identifier',
  ROLE_CD    CHAR(2)      COMMENT 'Role Code',
  SHARE_PCT  DECIMAL(5,2) COMMENT 'Share Percent',
  TRUST_IND  CHAR(1)      COMMENT 'Written in Trust Indicator',
  CRT_TS     TIMESTAMP    COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Application Party';

CREATE TABLE KMBRZ01.B_LFNB.DISCL_QUESTION (
  QUESTION_ID  INT           COMMENT 'Question Identifier',
  QUESTION_CD  VARCHAR(10)   COMMENT 'Question Code',
  SECTION_CD   CHAR(2)       COMMENT 'Section Code',
  QUESTION_TXT VARCHAR(1000) COMMENT 'Question Text',
  HELP_TXT     VARCHAR(1000) COMMENT 'Help Text',
  FAMILY_SCOPE VARCHAR(40)   COMMENT 'Product Families Asked',
  SORT_SEQ     SMALLINT      COMMENT 'Sort Sequence',
  EFF_FROM_DT  DATE          COMMENT 'Effective From Date',
  EFF_TO_DT    DATE          COMMENT 'Effective To Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Disclosure Question';

CREATE TABLE KMBRZ01.B_LFNB.DISCLOSURE (
  DISCL_ID      BIGINT       COMMENT 'Disclosure Identifier',
  APP_ID        BIGINT       COMMENT 'Application Identifier',
  LIFE_PTY_ID   BIGINT       COMMENT 'Life Assured Party Identifier',
  QUESTION_ID   INT          COMMENT 'Question Identifier',
  ANSWER_IND    CHAR(1)      COMMENT 'Answer Indicator',
  ANSWER_TXT    VARCHAR(500) COMMENT 'Answer Text',
  ICD10_CD      VARCHAR(7)   COMMENT 'ICD-10 Code',
  DIAG_DT       DATE         COMMENT 'Diagnosed Date',
  TREATMENT_TXT VARCHAR(500) COMMENT 'Treatment Text',
  CRT_TS        TIMESTAMP    COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Disclosure';

CREATE TABLE KMBRZ01.B_LFNB.MED_EVIDENCE (
  EVID_ID        BIGINT       COMMENT 'Evidence Identifier',
  APP_ID         BIGINT       COMMENT 'Application Identifier',
  LIFE_PTY_ID    BIGINT       COMMENT 'Life Assured Party Identifier',
  EVID_TYP_CD    CHAR(2)      COMMENT 'Evidence Type Code',
  PROVIDER_NM    VARCHAR(80)  COMMENT 'Provider Name',
  REQ_DT         DATE         COMMENT 'Requested Date',
  RCVD_DT        DATE         COMMENT 'Received Date',
  HEIGHT_CM      DECIMAL(5,1) COMMENT 'Height Centimetres',
  WEIGHT_KG      DECIMAL(5,1) COMMENT 'Weight Kilograms',
  BMI            DECIMAL(5,2) COMMENT 'Body Mass Index',
  SYS_BP         SMALLINT     COMMENT 'Systolic Blood Pressure',
  DIA_BP         SMALLINT     COMMENT 'Diastolic Blood Pressure',
  COTININE_IND   CHAR(1)      COMMENT 'Cotinine Positive Indicator',
  EVID_RESULT_CD CHAR(2)      COMMENT 'Evidence Result Code',
  FEE_AMT        DECIMAL(9,2) COMMENT 'Fee Amount',
  CRT_TS         TIMESTAMP    COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Medical Evidence';

CREATE TABLE KMBRZ01.B_LFNB.UW_DECISION (
  DECISION_ID     BIGINT       COMMENT 'Decision Identifier',
  APP_ID          BIGINT       COMMENT 'Application Identifier',
  APP_BEN_ID      BIGINT       COMMENT 'Applied Benefit Identifier',
  DECISION_SEQ    SMALLINT     COMMENT 'Decision Sequence',
  DECISION_LVL_CD CHAR(2)      COMMENT 'Decision Level Code',
  DECISION_CD     CHAR(2)      COMMENT 'Decision Code',
  LOADING_PCT     DECIMAL(6,2) COMMENT 'Loading Percent',
  PER_MILLE_AMT   DECIMAL(7,2) COMMENT 'Per Mille Extra Amount',
  EXCL_ICD10_CD   VARCHAR(7)   COMMENT 'Excluded Condition ICD-10 Code',
  EXCL_TXT        VARCHAR(500) COMMENT 'Exclusion Text',
  UW_RSN_CD       CHAR(2)      COMMENT 'Reason Code',
  RULE_LIST       VARCHAR(200) COMMENT 'Rules Applied',
  UW_USER_ID      VARCHAR(10)  COMMENT 'Underwriter User Identifier',
  DECISION_TS     TIMESTAMP    COMMENT 'Decision Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Underwriting Decision';

CREATE TABLE KMBRZ01.B_LFPOL.POLICY (
  POL_ID          BIGINT        COMMENT 'Policy Identifier',
  POL_NO          CHAR(12)      COMMENT 'Policy Number',
  APP_ID          BIGINT        COMMENT 'Application Identifier',
  PROD_ID         INT           COMMENT 'Product Identifier',
  VER_ID          INT           COMMENT 'Version Identifier',
  OWNER_PTY_ID    BIGINT        COMMENT 'Policyholder Party Identifier',
  AGT_ID          INT           COMMENT 'Servicing Seller Identifier',
  INTMED_ID       INT           COMMENT 'Intermediary Identifier',
  CHNL_CD         CHAR(2)       COMMENT 'Channel Code',
  ISSUE_DT        DATE          COMMENT 'Issued Date',
  COMMENCE_DT     DATE          COMMENT 'Commencement Date',
  EXPIRY_DT       DATE          COMMENT 'Expiry Date',
  PAY_END_DT      DATE          COMMENT 'Premium End Date',
  TERM_YRS        SMALLINT      COMMENT 'Term Years',
  PAY_TERM_YRS    SMALLINT      COMMENT 'Premium Term Years',
  PAY_FREQ_CD     CHAR(2)       COMMENT 'Payment Frequency Code',
  PAY_MTHD_CD     CHAR(2)       COMMENT 'Payment Method Code',
  COLL_DAY        SMALLINT      COMMENT 'Collection Day',
  MODAL_PREM_AMT  DECIMAL(11,2) COMMENT 'Modal Premium Amount',
  ANNUAL_PREM_AMT DECIMAL(13,2) COMMENT 'Annual Premium Amount',
  SINGLE_PREM_AMT DECIMAL(13,2) COMMENT 'Single Premium Amount',
  INDEX_IND       CHAR(1)       COMMENT 'Indexation Indicator',
  NEXT_INDEX_DT   DATE          COMMENT 'Next Indexation Date',
  ASSIGNED_IND    CHAR(1)       COMMENT 'Assigned Indicator',
  TRUST_IND       CHAR(1)       COMMENT 'Written in Trust Indicator',
  POL_STAT_CD     CHAR(2)       COMMENT 'Policy Status Code',
  STAT_DT         DATE          COMMENT 'Status Date',
  PAID_TO_DT      DATE          COMMENT 'Paid-to Date',
  IFRS17_GRP_ID   INT           COMMENT 'IFRS 17 Group Identifier',
  CRT_TS          TIMESTAMP     COMMENT 'Created Timestamp',
  UPD_TS          TIMESTAMP     COMMENT 'Updated Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Policy';

CREATE TABLE KMBRZ01.B_LFPOL.POL_PARTY (
  POL_PTY_ID BIGINT       COMMENT 'Policy Party Identifier',
  POL_ID     BIGINT       COMMENT 'Policy Identifier',
  PTY_ID     BIGINT       COMMENT 'Party Identifier',
  ROLE_CD    CHAR(2)      COMMENT 'Role Code',
  SHARE_PCT  DECIMAL(5,2) COMMENT 'Share Percent',
  FROM_DT    DATE         COMMENT 'From Date',
  TO_DT      DATE         COMMENT 'To Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Policy Party';

CREATE TABLE KMBRZ01.B_LFPOL.POL_BEN (
  POL_BEN_ID     BIGINT        COMMENT 'Policy Benefit Identifier',
  POL_ID         BIGINT        COMMENT 'Policy Identifier',
  BEN_ID         INT           COMMENT 'Benefit Identifier',
  LIFE_PTY_ID    BIGINT        COMMENT 'Life Assured Party Identifier',
  SA_AMT         DECIMAL(13,2) COMMENT 'Sum Assured Amount',
  CURR_SA_AMT    DECIMAL(13,2) COMMENT 'Current Sum Assured Amount',
  MODAL_PREM_AMT DECIMAL(11,2) COMMENT 'Modal Premium Amount',
  LOADING_PCT    DECIMAL(6,2)  COMMENT 'Loading Percent',
  PER_MILLE_AMT  DECIMAL(7,2)  COMMENT 'Per Mille Extra Amount',
  EXCL_TXT       VARCHAR(500)  COMMENT 'Exclusion Text',
  COMMENCE_DT    DATE          COMMENT 'Commencement Date',
  EXPIRY_DT      DATE          COMMENT 'Expiry Date',
  BEN_STAT_CD    CHAR(2)       COMMENT 'Benefit Status Code',
  RI_IND         CHAR(1)       COMMENT 'Reinsured Indicator',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Policy Benefit';

CREATE TABLE KMBRZ01.B_LFPOL.POL_FUND (
  POL_ID    BIGINT       COMMENT 'Policy Identifier',
  FUND_CD   CHAR(4)      COMMENT 'Fund Code',
  FROM_DT   DATE         COMMENT 'From Date',
  TO_DT     DATE         COMMENT 'To Date',
  ALLOC_PCT DECIMAL(5,2) COMMENT 'Allocation Percent',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Policy Fund Allocation';

CREATE TABLE KMBRZ01.B_LFPOL.UNIT_TXN (
  TXN_ID     BIGINT        COMMENT 'Transaction Identifier',
  TXN_DT     DATE          COMMENT 'Transaction Date',
  POL_ID     BIGINT        COMMENT 'Policy Identifier',
  FUND_CD    CHAR(4)       COMMENT 'Fund Code',
  TXN_TYP_CD CHAR(2)       COMMENT 'Transaction Type Code',
  UNIT_CNT   DECIMAL(18,6) COMMENT 'Units',
  UNIT_PRICE DECIMAL(12,6) COMMENT 'Unit Price',
  TXN_AMT    DECIMAL(13,2) COMMENT 'Transaction Amount',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Unit Transaction';

CREATE TABLE KMBRZ01.B_LFPOL.POL_BONUS (
  BONUS_ID     BIGINT        COMMENT 'Bonus Identifier',
  POL_ID       BIGINT        COMMENT 'Policy Identifier',
  BONUS_YR     SMALLINT      COMMENT 'Bonus Year',
  BONUS_TYP_CD CHAR(2)       COMMENT 'Bonus Type Code',
  BONUS_RT     DECIMAL(6,4)  COMMENT 'Bonus Rate',
  BONUS_AMT    DECIMAL(13,2) COMMENT 'Bonus Amount',
  DECLARED_DT  DATE          COMMENT 'Declared Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Policy Bonus';

CREATE TABLE KMBRZ01.B_LFPOL.POL_STAT_HIST (
  HIST_ID      BIGINT      COMMENT 'History Identifier',
  CHG_TS       TIMESTAMP   COMMENT 'Change Timestamp',
  POL_ID       BIGINT      COMMENT 'Policy Identifier',
  FROM_STAT_CD CHAR(2)     COMMENT 'From Status Code',
  TO_STAT_CD   CHAR(2)     COMMENT 'To Status Code',
  STAT_RSN_CD  CHAR(2)     COMMENT 'Status Reason Code',
  CHG_USER_ID  VARCHAR(10) COMMENT 'Changed By User',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Policy Status History';

CREATE TABLE KMBRZ01.B_LFPOL.POL_ALTERATION (
  ALT_ID       BIGINT        COMMENT 'Alteration Identifier',
  REQ_TS       TIMESTAMP     COMMENT 'Requested Timestamp',
  POL_ID       BIGINT        COMMENT 'Policy Identifier',
  ALT_TYP_CD   CHAR(2)       COMMENT 'Alteration Type Code',
  ALT_STAT_CD  CHAR(2)       COMMENT 'Alteration Status Code',
  BEFORE_TXT   VARCHAR(2000) COMMENT 'Before Text',
  AFTER_TXT    VARCHAR(2000) COMMENT 'After Text',
  EFF_DT       DATE          COMMENT 'Effective Date',
  CHG_CHNL_CD  CHAR(2)       COMMENT 'Change Channel Code',
  PROC_USER_ID VARCHAR(10)   COMMENT 'Processed By User',
  DONE_TS      TIMESTAMP     COMMENT 'Done Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Policy Alteration';

CREATE TABLE KMBRZ01.B_LFPOL.POL_LOAN (
  LOAN_ID       BIGINT        COMMENT 'Loan Identifier',
  LOAN_NO       CHAR(10)      COMMENT 'Loan Number',
  POL_ID        BIGINT        COMMENT 'Policy Identifier',
  LOAN_DT       DATE          COMMENT 'Loan Date',
  PRINCIPAL_AMT DECIMAL(13,2) COMMENT 'Principal Amount',
  INT_RT        DECIMAL(6,4)  COMMENT 'Interest Rate',
  MAX_LOAN_AMT  DECIMAL(13,2) COMMENT 'Maximum Loan Amount',
  OUTST_AMT     DECIMAL(13,2) COMMENT 'Outstanding Amount',
  ACCR_INT_AMT  DECIMAL(13,2) COMMENT 'Accrued Interest Amount',
  LOAN_STAT_CD  CHAR(2)       COMMENT 'Loan Status Code',
  CLOSE_DT      DATE          COMMENT 'Closed Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Policy Loan';

CREATE TABLE KMBRZ01.B_LFPOL.LOAN_TXN (
  TXN_ID     BIGINT        COMMENT 'Transaction Identifier',
  TXN_TS     TIMESTAMP     COMMENT 'Transaction Timestamp',
  LOAN_ID    BIGINT        COMMENT 'Loan Identifier',
  POL_ID     BIGINT        COMMENT 'Policy Identifier',
  TXN_TYP_CD CHAR(2)       COMMENT 'Transaction Type Code',
  TXN_AMT    DECIMAL(13,2) COMMENT 'Transaction Amount',
  PRIN_AMT   DECIMAL(13,2) COMMENT 'Principal Amount',
  INT_AMT    DECIMAL(13,2) COMMENT 'Interest Amount',
  BAL_AMT    DECIMAL(13,2) COMMENT 'Balance Amount',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Loan Transaction';

CREATE TABLE KMBRZ01.B_LFPOL.SURRENDER (
  SURR_ID         BIGINT        COMMENT 'Payout Identifier',
  POL_ID          BIGINT        COMMENT 'Policy Identifier',
  SURR_TYP_CD     CHAR(2)       COMMENT 'Payout Type Code',
  REQ_DT          DATE          COMMENT 'Requested Date',
  EFF_DT          DATE          COMMENT 'Effective Date',
  GROSS_AMT       DECIMAL(13,2) COMMENT 'Gross Value Amount',
  SURR_CHG_AMT    DECIMAL(11,2) COMMENT 'Early Encashment Charge Amount',
  LOAN_OFFSET_AMT DECIMAL(13,2) COMMENT 'Loan Offset Amount',
  GAIN_AMT        DECIMAL(13,2) COMMENT 'Gain Amount',
  EXIT_TAX_AMT    DECIMAL(11,2) COMMENT 'Exit Tax Amount',
  NET_PAID_AMT    DECIMAL(13,2) COMMENT 'Net Paid Amount',
  PAID_DT         DATE          COMMENT 'Paid Date',
  PAYEE_PTY_ID    BIGINT        COMMENT 'Payee Party Identifier',
  PMT_REF         VARCHAR(35)   COMMENT 'Payment Reference',
  SURR_STAT_CD    CHAR(2)       COMMENT 'Payout Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Payout';

CREATE TABLE KMBRZ01.B_LFPOL.REINSTATEMENT (
  REINST_ID   BIGINT        COMMENT 'Reinstatement Identifier',
  POL_ID      BIGINT        COMMENT 'Policy Identifier',
  LAPSE_DT    DATE          COMMENT 'Lapsed Date',
  REQ_DT      DATE          COMMENT 'Requested Date',
  ARREARS_AMT DECIMAL(11,2) COMMENT 'Arrears Amount',
  INT_AMT     DECIMAL(9,2)  COMMENT 'Interest Amount',
  UW_REQ_IND  CHAR(1)       COMMENT 'Underwriting Required Indicator',
  DECISION_CD CHAR(2)       COMMENT 'Decision Code',
  DECISION_DT DATE          COMMENT 'Decision Date',
  REINST_DT   DATE          COMMENT 'Reinstated Date',
  UW_USER_ID  VARCHAR(10)   COMMENT 'Underwriter User Identifier',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Reinstatement';

CREATE TABLE KMBRZ01.B_LFPOL.DOC_ISSUE (
  ISSUE_ID         BIGINT      COMMENT 'Issue Identifier',
  ISSUE_TS         TIMESTAMP   COMMENT 'Issued Timestamp',
  POL_ID           BIGINT      COMMENT 'Policy Identifier',
  DOC_TYP_CD       CHAR(2)     COMMENT 'Document Type Code',
  DELIVERY_CHNL_CD CHAR(2)     COMMENT 'Delivery Channel Code',
  REQ_PTY_ID       BIGINT      COMMENT 'Requested By Party Identifier',
  USER_ID          VARCHAR(10) COMMENT 'Issued By User',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Document Issue';

CREATE TABLE KMBRZ01.B_LFPOL.ANNUITY (
  POL_ID         BIGINT        COMMENT 'Policy Identifier',
  ANNUITY_TYP_CD CHAR(2)       COMMENT 'Annuity Type Code',
  GUAR_YRS       SMALLINT      COMMENT 'Guaranteed Years',
  ESCAL_PCT      DECIMAL(5,2)  COMMENT 'Escalation Percent',
  SPOUSE_PCT     DECIMAL(5,2)  COMMENT 'Spouse''s Percent',
  PAY_FREQ_CD    CHAR(2)       COMMENT 'Payment Frequency Code',
  ANNUAL_AMT     DECIMAL(13,2) COMMENT 'Annual Amount',
  PURCHASE_AMT   DECIMAL(13,2) COMMENT 'Purchase Price Amount',
  FIRST_PAY_DT   DATE          COMMENT 'First Payment Date',
  EXIST_CERT_DT  DATE          COMMENT 'Last Certificate of Existence Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Annuity';

CREATE TABLE KMBRZ01.B_LFPOL.ANNUITY_PMT (
  PMT_ID       BIGINT        COMMENT 'Payment Identifier',
  PAY_DT       DATE          COMMENT 'Payment Date',
  POL_ID       BIGINT        COMMENT 'Policy Identifier',
  PAYEE_PTY_ID BIGINT        COMMENT 'Payee Party Identifier',
  GROSS_AMT    DECIMAL(11,2) COMMENT 'Gross Amount',
  TAX_AMT      DECIMAL(11,2) COMMENT 'Income Tax Amount',
  USC_AMT      DECIMAL(11,2) COMMENT 'Universal Social Charge Amount',
  NET_AMT      DECIMAL(11,2) COMMENT 'Net Amount',
  PMT_REF      VARCHAR(35)   COMMENT 'Payment Reference',
  PMT_STAT_CD  CHAR(2)       COMMENT 'Payment Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Annuity Payment';

CREATE TABLE KMBRZ01.B_LFPOL.POL_PENSION (
  POL_ID               BIGINT       COMMENT 'Policy Identifier',
  SCHEME_TYP_CD        CHAR(2)      COMMENT 'Arrangement Type Code',
  RETIRE_AGE           SMALLINT     COMMENT 'Normal Retirement Age',
  EMPLOYER_PTY_ID      BIGINT       COMMENT 'Employer Party Identifier',
  REVENUE_REF          VARCHAR(12)  COMMENT 'Revenue Approval Reference',
  EMPLOYER_CONTRIB_PCT DECIMAL(5,2) COMMENT 'Employer Contribution Percent',
  IMP_DIST_PCT         DECIMAL(5,2) COMMENT 'Imputed Distribution Percent',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Pension Arrangement';

CREATE TABLE KMBRZ01.B_LFPOL.SCHEME_MEMBER (
  MEMBER_ID  BIGINT        COMMENT 'Member Identifier',
  POL_ID     BIGINT        COMMENT 'Scheme Policy Identifier',
  PTY_ID     BIGINT        COMMENT 'Member Party Identifier',
  SALARY_AMT DECIMAL(13,2) COMMENT 'Salary Amount',
  SA_AMT     DECIMAL(13,2) COMMENT 'Sum Assured Amount',
  JOIN_DT    DATE          COMMENT 'Joined Date',
  LEAVE_DT   DATE          COMMENT 'Left Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Scheme Member';

CREATE TABLE KMBRZ01.B_LFBIL.PAY_METHOD (
  METHOD_ID      BIGINT      COMMENT 'Payment Method Identifier',
  PTY_ID         BIGINT      COMMENT 'Payer Party Identifier',
  METHOD_TYP_CD  CHAR(2)     COMMENT 'Payment Method Type Code',
  UMR            VARCHAR(35) COMMENT 'Unique Mandate Reference',
  CREDITOR_ID    VARCHAR(18) COMMENT 'SEPA Creditor Identifier',
  IBAN_MASK      VARCHAR(34) COMMENT 'IBAN Masked',
  IBAN_HASH      CHAR(64)    COMMENT 'IBAN Hash',
  BIC            VARCHAR(11) COMMENT 'BIC',
  CARD_TOKEN     VARCHAR(64) COMMENT 'Card Token',
  CARD_LAST4     CHAR(4)     COMMENT 'Card Last Four Digits',
  CARD_EXPIRY    CHAR(5)     COMMENT 'Card Expiry',
  HOLDER_NM      VARCHAR(80) COMMENT 'Account Holder Name',
  SIGN_DT        DATE        COMMENT 'Mandate Signed Date',
  SEQ_TYP_CD     VARCHAR(4)  COMMENT 'Next Sequence Type Code',
  METHOD_STAT_CD CHAR(2)     COMMENT 'Payment Method Status Code',
  LAST_USED_DT   DATE        COMMENT 'Last Used Date',
  CRT_TS         TIMESTAMP   COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Payment Method';

CREATE TABLE KMBRZ01.B_LFBIL.COLL_RUN (
  COLL_RUN_ID      BIGINT        COMMENT 'Collection Run Identifier',
  SETTLE_DT        DATE          COMMENT 'Settlement Date',
  SUBMIT_DT        DATE          COMMENT 'Submitted Date',
  MSG_ID           VARCHAR(35)   COMMENT 'Message Identifier',
  FILE_NM          VARCHAR(80)   COMMENT 'File Name',
  TXN_CNT          INT           COMMENT 'Transaction Count',
  CTRL_SUM_AMT     DECIMAL(15,2) COMMENT 'Control Sum Amount',
  RETURN_CNT       INT           COMMENT 'Returned Count',
  RETURN_AMT       DECIMAL(15,2) COMMENT 'Returned Amount',
  COLL_RUN_STAT_CD CHAR(2)       COMMENT 'Collection Run Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Collection Run';

CREATE TABLE KMBRZ01.B_LFBIL.PREM_INST (
  INST_ID       BIGINT        COMMENT 'Instalment Identifier',
  DUE_DT        DATE          COMMENT 'Due Date',
  POL_ID        BIGINT        COMMENT 'Policy Identifier',
  INST_NO       SMALLINT      COMMENT 'Instalment Number',
  METHOD_ID     BIGINT        COMMENT 'Payment Method Identifier',
  DUE_AMT       DECIMAL(11,2) COMMENT 'Due Amount',
  LEVY_AMT      DECIMAL(9,2)  COMMENT 'Life Levy Amount',
  PAID_AMT      DECIMAL(11,2) COMMENT 'Paid Amount',
  PAID_DT       DATE          COMMENT 'Paid Date',
  COLL_RUN_ID   BIGINT        COMMENT 'Collection Run Identifier',
  INST_STAT_CD  CHAR(2)       COMMENT 'Instalment Status Code',
  RETURN_RSN_CD VARCHAR(4)    COMMENT 'Return Reason Code',
  RETRY_CNT     SMALLINT      COMMENT 'Retry Count',
  CRT_TS        TIMESTAMP     COMMENT 'Created Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Premium Instalment';

CREATE TABLE KMBRZ01.B_LFBIL.ONLINE_PAYMENT (
  PMT_TXN_ID     BIGINT        COMMENT 'Payment Transaction Identifier',
  POL_ID         BIGINT        COMMENT 'Policy Identifier',
  INST_ID        BIGINT        COMMENT 'Instalment Identifier',
  PTY_ID         BIGINT        COMMENT 'Payer Party Identifier',
  METHOD_ID      BIGINT        COMMENT 'Payment Method Identifier',
  PMT_PURPOSE_CD CHAR(2)       COMMENT 'Payment Purpose Code',
  PMT_AMT        DECIMAL(11,2) COMMENT 'Payment Amount',
  SCA_IND        CHAR(1)       COMMENT 'Strong Customer Authentication Indicator',
  PSP_REF        VARCHAR(40)   COMMENT 'Payment Provider Reference',
  AUTH_CD        VARCHAR(12)   COMMENT 'Authorisation Code',
  PMT_RESULT_CD  CHAR(2)       COMMENT 'Payment Result Code',
  FAIL_TXT       VARCHAR(200)  COMMENT 'Failure Text',
  REQ_TS         TIMESTAMP     COMMENT 'Requested Timestamp',
  DONE_TS        TIMESTAMP     COMMENT 'Done Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Online Payment';

CREATE TABLE KMBRZ01.B_LFBIL.PREM_REFUND (
  REFUND_ID      BIGINT        COMMENT 'Refund Identifier',
  POL_ID         BIGINT        COMMENT 'Policy Identifier',
  REFUND_TYP_CD  CHAR(2)       COMMENT 'Refund Type Code',
  REFUND_AMT     DECIMAL(11,2) COMMENT 'Refund Amount',
  REQ_DT         DATE          COMMENT 'Requested Date',
  PAID_DT        DATE          COMMENT 'Paid Date',
  METHOD_ID      BIGINT        COMMENT 'Payment Method Identifier',
  PMT_REF        VARCHAR(35)   COMMENT 'Payment Reference',
  REFUND_STAT_CD CHAR(2)       COMMENT 'Refund Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Premium Refund';

CREATE TABLE KMBRZ01.B_LFBIL.ARREARS_NOTICE (
  NOTICE_ID        BIGINT        COMMENT 'Notice Identifier',
  POL_ID           BIGINT        COMMENT 'Policy Identifier',
  INST_ID          BIGINT        COMMENT 'Instalment Identifier',
  NOTICE_TYP_CD    CHAR(2)       COMMENT 'Notice Type Code',
  SENT_DT          DATE          COMMENT 'Sent Date',
  DELIVERY_CHNL_CD CHAR(2)       COMMENT 'Delivery Channel Code',
  OUTST_AMT        DECIMAL(11,2) COMMENT 'Outstanding Amount',
  GRACE_END_DT     DATE          COMMENT 'Grace Period End Date',
  NOTICE_RESULT_CD CHAR(2)       COMMENT 'Notice Result Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Arrears Notice';

CREATE TABLE KMBRZ01.B_LFCLM.CLAIM (
  CLM_ID          BIGINT        COMMENT 'Claim Identifier',
  CLM_NO          CHAR(12)      COMMENT 'Claim Number',
  POL_ID          BIGINT        COMMENT 'Policy Identifier',
  LIFE_PTY_ID     BIGINT        COMMENT 'Life Assured Party Identifier',
  CLAIMANT_PTY_ID BIGINT        COMMENT 'Claimant Party Identifier',
  CLM_TYP_CD      CHAR(2)       COMMENT 'Claim Type Code',
  EVENT_DT        DATE          COMMENT 'Event Date',
  NOTIFY_DT       DATE          COMMENT 'Notified Date',
  NOTIFY_CHNL_CD  CHAR(2)       COMMENT 'Notified Channel Code',
  CAUSE_CD        CHAR(2)       COMMENT 'Cause Group Code',
  ICD10_CD        VARCHAR(7)    COMMENT 'ICD-10 Code',
  CLM_STAT_CD     CHAR(2)       COMMENT 'Claim Status Code',
  ADJ_USER_ID     VARCHAR(10)   COMMENT 'Assessor User Identifier',
  CLAIMED_AMT     DECIMAL(13,2) COMMENT 'Claimed Amount',
  ADMIT_AMT       DECIMAL(13,2) COMMENT 'Admitted Amount',
  PAID_AMT        DECIMAL(13,2) COMMENT 'Paid Amount',
  REMEDY_CD       CHAR(2)       COMMENT 'Remedy Code',
  DECISION_DT     DATE          COMMENT 'Decision Date',
  CLOSE_DT        DATE          COMMENT 'Closed Date',
  CRT_TS          TIMESTAMP     COMMENT 'Created Timestamp',
  UPD_TS          TIMESTAMP     COMMENT 'Updated Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Claim';

CREATE TABLE KMBRZ01.B_LFCLM.CLM_BEN (
  CLM_BEN_ID     BIGINT        COMMENT 'Claim Benefit Identifier',
  CLM_ID         BIGINT        COMMENT 'Claim Identifier',
  POL_BEN_ID     BIGINT        COMMENT 'Policy Benefit Identifier',
  BEN_ID         INT           COMMENT 'Benefit Identifier',
  CLAIMED_AMT    DECIMAL(13,2) COMMENT 'Claimed Amount',
  ASSESSED_AMT   DECIMAL(13,2) COMMENT 'Assessed Amount',
  ADMIT_AMT      DECIMAL(13,2) COMMENT 'Admitted Amount',
  LIABILITY_CD   CHAR(2)       COMMENT 'Liability Code',
  DECLINE_RSN_CD CHAR(2)       COMMENT 'Decline Reason Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Claim Benefit';

CREATE TABLE KMBRZ01.B_LFCLM.CLM_DOC (
  DOC_ID         BIGINT       COMMENT 'Document Identifier',
  CLM_ID         BIGINT       COMMENT 'Claim Identifier',
  DOC_TYP_CD     CHAR(2)      COMMENT 'Document Type Code',
  FILE_NM        VARCHAR(120) COMMENT 'File Name',
  FILE_BYTES     INT          COMMENT 'File Size Bytes',
  MIME_TYP       VARCHAR(40)  COMMENT 'Media Type',
  RCVD_TS        TIMESTAMP    COMMENT 'Received Timestamp',
  VERIFY_STAT_CD CHAR(2)      COMMENT 'Verification Status Code',
  VERIFIED_TS    TIMESTAMP    COMMENT 'Verified Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Claim Document';

CREATE TABLE KMBRZ01.B_LFCLM.CLM_ASMT (
  ASMT_ID        BIGINT        COMMENT 'Assessment Identifier',
  CLM_ID         BIGINT        COMMENT 'Claim Identifier',
  ASMT_SEQ       SMALLINT      COMMENT 'Assessment Sequence',
  ASMT_LVL_CD    CHAR(2)       COMMENT 'Assessment Level Code',
  ASMT_RESULT_CD CHAR(2)       COMMENT 'Assessment Result Code',
  ASMT_AMT       DECIMAL(13,2) COMMENT 'Assessed Amount',
  NOTE_TXT       VARCHAR(1000) COMMENT 'Note Text',
  ASMT_USER_ID   VARCHAR(10)   COMMENT 'Assessor User Identifier',
  ASMT_TS        TIMESTAMP     COMMENT 'Assessment Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Claim Assessment';

CREATE TABLE KMBRZ01.B_LFCLM.CLM_INVESTIGATION (
  INV_ID          BIGINT        COMMENT 'Investigation Identifier',
  CLM_ID          BIGINT        COMMENT 'Claim Identifier',
  INV_TYP_CD      CHAR(2)       COMMENT 'Investigation Type Code',
  REQ_DT          DATE          COMMENT 'Requested Date',
  DONE_DT         DATE          COMMENT 'Done Date',
  INV_FINDING_CD  CHAR(2)       COMMENT 'Finding Code',
  INVESTIGATOR_NM VARCHAR(80)   COMMENT 'Investigator Name',
  COST_AMT        DECIMAL(11,2) COMMENT 'Cost Amount',
  NOTE_TXT        VARCHAR(1000) COMMENT 'Note Text',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Claim Investigation';

CREATE TABLE KMBRZ01.B_LFCLM.CLM_INCOME (
  CLM_ID            BIGINT        COMMENT 'Claim Identifier',
  BEN_START_DT      DATE          COMMENT 'Benefit Start Date',
  BEN_END_DT        DATE          COMMENT 'Benefit End Date',
  MONTHLY_AMT       DECIMAL(11,2) COMMENT 'Monthly Benefit Amount',
  PROPORTIONATE_IND CHAR(1)       COMMENT 'Proportionate Benefit Indicator',
  REHAB_IND         CHAR(1)       COMMENT 'Rehabilitation Indicator',
  NEXT_REVIEW_DT    DATE          COMMENT 'Next Review Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Income Claim';

CREATE TABLE KMBRZ01.B_LFCLM.CLM_PAYMENT (
  PMT_ID         BIGINT        COMMENT 'Payment Identifier',
  PAID_TS        TIMESTAMP     COMMENT 'Paid Timestamp',
  CLM_ID         BIGINT        COMMENT 'Claim Identifier',
  POL_ID         BIGINT        COMMENT 'Policy Identifier',
  CLM_PMT_TYP_CD CHAR(2)       COMMENT 'Claim Payment Type Code',
  PAYEE_PTY_ID   BIGINT        COMMENT 'Payee Party Identifier',
  GROSS_AMT      DECIMAL(13,2) COMMENT 'Gross Amount',
  TAX_AMT        DECIMAL(11,2) COMMENT 'Tax Amount',
  NET_AMT        DECIMAL(13,2) COMMENT 'Net Amount',
  PERIOD_FROM_DT DATE          COMMENT 'Period From Date',
  PERIOD_TO_DT   DATE          COMMENT 'Period To Date',
  PMT_MTHD_CD    CHAR(2)       COMMENT 'Payout Method Code',
  PMT_REF        VARCHAR(35)   COMMENT 'Payment Reference',
  PMT_STAT_CD    CHAR(2)       COMMENT 'Payout Status Code',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Claim Payment';

CREATE TABLE KMBRZ01.B_LFRI.REINSURER (
  REINS_CD CHAR(4)     COMMENT 'Reinsurer Code',
  REINS_NM VARCHAR(80) COMMENT 'Reinsurer Name',
  LEI      CHAR(20)    COMMENT 'Legal Entity Identifier',
  CQS      SMALLINT    COMMENT 'Credit Quality Step',
  CTRY_CD  CHAR(2)     COMMENT 'Country Code',
  ACTV_IND CHAR(1)     COMMENT 'Active Indicator',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Reinsurer';

CREATE TABLE KMBRZ01.B_LFRI.TREATY (
  TREATY_ID      INT           COMMENT 'Treaty Identifier',
  TREATY_CD      VARCHAR(12)   COMMENT 'Treaty Code',
  TREATY_TYP_CD  CHAR(2)       COMMENT 'Treaty Type Code',
  REIN_BASIS_CD  CHAR(2)       COMMENT 'Reinsurance Basis Code',
  BEN_TYP_SCOPE  VARCHAR(40)   COMMENT 'Benefit Types Covered',
  RETENTION_AMT  DECIMAL(13,2) COMMENT 'Retention Amount',
  BIND_LIMIT_AMT DECIMAL(13,2) COMMENT 'Automatic Binding Limit Amount',
  QS_PCT         DECIMAL(5,2)  COMMENT 'Quota Share Percent',
  START_DT       DATE          COMMENT 'Start Date',
  END_DT         DATE          COMMENT 'End Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Treaty';

CREATE TABLE KMBRZ01.B_LFRI.TREATY_SHARE (
  TREATY_ID INT          COMMENT 'Treaty Identifier',
  REINS_CD  CHAR(4)      COMMENT 'Reinsurer Code',
  SHARE_PCT DECIMAL(5,2) COMMENT 'Share Percent',
  LEAD_IND  CHAR(1)      COMMENT 'Lead Reinsurer Indicator',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Treaty Share';

CREATE TABLE KMBRZ01.B_LFRI.CESSION (
  CESS_ID      BIGINT        COMMENT 'Cession Identifier',
  POL_BEN_ID   BIGINT        COMMENT 'Policy Benefit Identifier',
  POL_ID       BIGINT        COMMENT 'Policy Identifier',
  TREATY_ID    INT           COMMENT 'Treaty Identifier',
  CESS_DT      DATE          COMMENT 'Ceded Date',
  SA_AMT       DECIMAL(13,2) COMMENT 'Sum Assured Amount',
  RETAINED_AMT DECIMAL(13,2) COMMENT 'Retained Amount',
  CEDED_AMT    DECIMAL(13,2) COMMENT 'Ceded Amount',
  FAC_IND      CHAR(1)       COMMENT 'Facultative Indicator',
  CESS_STAT_CD CHAR(2)       COMMENT 'Cession Status Code',
  END_DT       DATE          COMMENT 'End Date',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Cession';

CREATE TABLE KMBRZ01.B_LFRI.CESS_SETTLEMENT (
  SETL_ID      BIGINT        COMMENT 'Settlement Identifier',
  SETL_MTH_DT  DATE          COMMENT 'Settlement Month',
  CESS_ID      BIGINT        COMMENT 'Cession Identifier',
  TREATY_ID    INT           COMMENT 'Treaty Identifier',
  RI_PREM_AMT  DECIMAL(13,2) COMMENT 'Reinsurance Premium Amount',
  RI_COMM_AMT  DECIMAL(13,2) COMMENT 'Reinsurance Commission Amount',
  RECOVERY_AMT DECIMAL(13,2) COMMENT 'Claim Recovery Amount',
  BAL_AMT      DECIMAL(13,2) COMMENT 'Balance Amount',
  STMT_REF     VARCHAR(20)   COMMENT 'Statement Reference',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Cession Settlement';

CREATE TABLE KMBRZ01.B_LFACC.GL_ACCOUNT (
  ACCT_CD        CHAR(6)      COMMENT 'Account Code',
  ACCT_NM        VARCHAR(100) COMMENT 'Account Name',
  ACCT_CLASS_CD  CHAR(2)      COMMENT 'Account Class Code',
  IFRS17_LINE_CD CHAR(2)      COMMENT 'IFRS 17 Line Code',
  NORMAL_BAL_CD  CHAR(2)      COMMENT 'Normal Balance Code',
  ACTV_IND       CHAR(1)      COMMENT 'Active Indicator',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'General Ledger Account';

CREATE TABLE KMBRZ01.B_LFACC.IFRS17_GROUP (
  GRP_ID          INT           COMMENT 'Group Identifier',
  GRP_CD          VARCHAR(20)   COMMENT 'Group Code',
  PORTFOLIO_CD    CHAR(2)       COMMENT 'Portfolio Code',
  COHORT_YR       SMALLINT      COMMENT 'Cohort Year',
  PROFIT_GRP_CD   CHAR(2)       COMMENT 'Profitability Group Code',
  IFRS17_MODEL_CD CHAR(3)       COMMENT 'Measurement Model Code',
  INIT_RECOG_DT   DATE          COMMENT 'Initial Recognition Date',
  INIT_CSM_AMT    DECIMAL(15,2) COMMENT 'Initial CSM Amount',
  LOCKED_RT       DECIMAL(6,4)  COMMENT 'Locked-in Discount Rate',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'IFRS 17 Group of Contracts';

CREATE TABLE KMBRZ01.B_LFACC.JOURNAL (
  LINE_ID     BIGINT        COMMENT 'Line Identifier',
  ENTRY_DT    DATE          COMMENT 'Entry Date',
  JRNL_NO     CHAR(14)      COMMENT 'Journal Number',
  LINE_SEQ    SMALLINT      COMMENT 'Line Sequence',
  ACCT_CD     CHAR(6)       COMMENT 'Account Code',
  DR_AMT      DECIMAL(15,2) COMMENT 'Debit Amount',
  CR_AMT      DECIMAL(15,2) COMMENT 'Credit Amount',
  JRNL_SRC_CD CHAR(2)       COMMENT 'Journal Source Code',
  SRC_REF     VARCHAR(30)   COMMENT 'Source Reference',
  POL_ID      BIGINT        COMMENT 'Policy Identifier',
  GRP_ID      INT           COMMENT 'IFRS 17 Group Identifier',
  PERIOD_CD   CHAR(7)       COMMENT 'Accounting Period',
  POSTED_TS   TIMESTAMP     COMMENT 'Posted Timestamp',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Journal Line';

CREATE TABLE KMBRZ01.B_LFACC.VAL_SNAPSHOT (
  SNAP_ID       BIGINT        COMMENT 'Snapshot Identifier',
  SNAP_DT       DATE          COMMENT 'Snapshot Date',
  POL_ID        BIGINT        COMMENT 'Policy Identifier',
  GRP_ID        INT           COMMENT 'IFRS 17 Group Identifier',
  UNIT_FUND_AMT DECIMAL(15,2) COMMENT 'Unit Fund Amount',
  SV_AMT        DECIMAL(15,2) COMMENT 'Surrender Value Amount',
  BEL_AMT       DECIMAL(15,2) COMMENT 'Best Estimate Liability Amount',
  RA_AMT        DECIMAL(15,2) COMMENT 'Risk Adjustment Amount',
  CSM_AMT       DECIMAL(15,2) COMMENT 'Contractual Service Margin Amount',
  LOSS_COMP_AMT DECIMAL(15,2) COMMENT 'Loss Component Amount',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Valuation Snapshot';

CREATE TABLE KMBRZ01.B_LFSVC.CONTACT_LOG (
  CONTACT_ID        BIGINT        COMMENT 'Contact Identifier',
  CONTACT_TS        TIMESTAMP     COMMENT 'Contact Timestamp',
  PTY_ID            BIGINT        COMMENT 'Party Identifier',
  POL_ID            BIGINT        COMMENT 'Policy Identifier',
  CONTACT_CHNL_CD   CHAR(2)       COMMENT 'Contact Channel Code',
  DIRECTION_CD      CHAR(2)       COMMENT 'Direction Code',
  TOPIC_CD          CHAR(2)       COMMENT 'Topic Code',
  DURATION_SEC      INT           COMMENT 'Duration Seconds',
  CONTACT_RESULT_CD CHAR(2)       COMMENT 'Contact Result Code',
  USER_ID           VARCHAR(10)   COMMENT 'Handled By User',
  VULN_IND          CHAR(1)       COMMENT 'Vulnerability Noted Indicator',
  NOTE_TXT          VARCHAR(1000) COMMENT 'Note Text',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Contact Log';

CREATE TABLE KMBRZ01.B_LFSVC.COMPLAINT (
  CMPL_ID         BIGINT        COMMENT 'Complaint Identifier',
  CMPL_NO         CHAR(10)      COMMENT 'Complaint Number',
  PTY_ID          BIGINT        COMMENT 'Party Identifier',
  POL_ID          BIGINT        COMMENT 'Policy Identifier',
  CLM_ID          BIGINT        COMMENT 'Claim Identifier',
  RECV_DT         DATE          COMMENT 'Received Date',
  CONTACT_CHNL_CD CHAR(2)       COMMENT 'Received Channel Code',
  CMPL_CAT_CD     CHAR(2)       COMMENT 'Complaint Category Code',
  ACK_DT          DATE          COMMENT 'Acknowledged Date',
  FINAL_RESP_DT   DATE          COMMENT 'Final Response Date',
  CMPL_OUTCOME_CD CHAR(2)       COMMENT 'Complaint Outcome Code',
  REDRESS_AMT     DECIMAL(11,2) COMMENT 'Redress Amount',
  FSPO_REF        VARCHAR(16)   COMMENT 'Ombudsman Reference',
  CMPL_STAT_CD    CHAR(2)       COMMENT 'Complaint Status Code',
  HANDLER_USER_ID VARCHAR(10)   COMMENT 'Handler User Identifier',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Complaint';

CREATE TABLE KMBRZ01.B_LFAUD.AUDIT_LOG (
  LOG_ID          BIGINT        COMMENT 'Log Identifier',
  LOG_TS          TIMESTAMP     COMMENT 'Log Timestamp',
  USER_ID         VARCHAR(10)   COMMENT 'User Identifier',
  AUDIT_ACTION_CD CHAR(1)       COMMENT 'Action Code',
  OBJ_SCHEMA      VARCHAR(8)    COMMENT 'Object Schema',
  OBJ_TABLE       VARCHAR(30)   COMMENT 'Object Table',
  OBJ_KEY         VARCHAR(60)   COMMENT 'Object Key',
  BEFORE_TXT      VARCHAR(4000) COMMENT 'Before Text',
  AFTER_TXT       VARCHAR(4000) COMMENT 'After Text',
  CLIENT_IP       VARCHAR(45)   COMMENT 'Client Address',
  SESSION_ID      VARCHAR(40)   COMMENT 'Session Identifier',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Audit Log';

CREATE TABLE KMBRZ01.B_LFAUD.PII_ACCESS_LOG (
  ACCESS_ID         BIGINT      COMMENT 'Access Identifier',
  ACCESS_TS         TIMESTAMP   COMMENT 'Access Timestamp',
  USER_ID           VARCHAR(10) COMMENT 'User Identifier',
  PTY_ID            BIGINT      COMMENT 'Party Identifier',
  ACCESS_TYP_CD     CHAR(2)     COMMENT 'Access Type Code',
  ACCESS_PURPOSE_CD CHAR(2)     COMMENT 'Access Purpose Code',
  SCREEN_CD         VARCHAR(12) COMMENT 'Screen Code',
  ROW_CNT           INT         COMMENT 'Row Count',
  CLIENT_IP         VARCHAR(45) COMMENT 'Client Address',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Personal Data Access Log';

CREATE TABLE KMBRZ01.B_LFAUD.DSR_REQUEST (
  DSR_ID          BIGINT      COMMENT 'Request Identifier',
  PTY_ID          BIGINT      COMMENT 'Party Identifier',
  DSR_TYP_CD      CHAR(2)     COMMENT 'Request Type Code',
  RECV_DT         DATE        COMMENT 'Received Date',
  DUE_DT          DATE        COMMENT 'Due Date',
  EXTENDED_IND    CHAR(1)     COMMENT 'Extended Indicator',
  DONE_DT         DATE        COMMENT 'Done Date',
  DSR_OUTCOME_CD  CHAR(2)     COMMENT 'Request Outcome Code',
  HANDLER_USER_ID VARCHAR(10) COMMENT 'Handler User Identifier',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Data Subject Request';

CREATE TABLE KMBRZ01.B_LFDIG.online_account (
  account_id     BIGINT       COMMENT 'Account Identifier',
  party_no       CHAR(10)     COMMENT 'Party Number',
  login_name     VARCHAR(120) COMMENT 'Login Name',
  pwd_hash       VARCHAR(200) COMMENT 'Password Hash',
  mfa_enrolled   BOOLEAN      COMMENT 'Second Factor Enrolled',
  account_status CHAR(2)      COMMENT 'Account Status',
  registered_at  TIMESTAMP    COMMENT 'Registered At',
  last_login_at  TIMESTAMP    COMMENT 'Last Login At',
  failed_count   SMALLINT     COMMENT 'Failed Sign-in Count',
  locked_until   TIMESTAMP    COMMENT 'Locked Until',
  closed_at      TIMESTAMP    COMMENT 'Closed At',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Online Account';

CREATE TABLE KMBRZ01.B_LFDIG.login_event (
  event_id     BIGINT       COMMENT 'Event Identifier',
  occurred_at  TIMESTAMP    COMMENT 'Occurred At',
  account_id   BIGINT       COMMENT 'Account Identifier',
  login_result CHAR(2)      COMMENT 'Login Result',
  client_ip    STRING       COMMENT 'Client Address',
  user_agent   VARCHAR(300) COMMENT 'User Agent',
  device_hash  CHAR(64)     COMMENT 'Device Hash',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Login Event';

CREATE TABLE KMBRZ01.B_LFDIG.web_session (
  token_hash    CHAR(64)    COMMENT 'Token Hash',
  account_id    BIGINT      COMMENT 'Account Identifier',
  staff_user_id VARCHAR(10) COMMENT 'Staff User Identifier',
  created_at    TIMESTAMP   COMMENT 'Created At',
  expires_at    TIMESTAMP   COMMENT 'Expires At',
  last_seen_at  TIMESTAMP   COMMENT 'Last Seen At',
  client_ip     STRING      COMMENT 'Client Address',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Web Session';

CREATE TABLE KMBRZ01.B_LFDIG.id_check (
  check_id     BIGINT       COMMENT 'Check Identifier',
  account_id   BIGINT       COMMENT 'Account Identifier',
  party_no     CHAR(10)     COMMENT 'Party Number',
  purpose      CHAR(2)      COMMENT 'Purpose',
  method       CHAR(2)      COMMENT 'Method',
  provider_ref VARCHAR(40)  COMMENT 'Provider Reference',
  result       CHAR(2)      COMMENT 'Result',
  score        DECIMAL(5,2) COMMENT 'Match Score',
  checked_at   TIMESTAMP    COMMENT 'Checked At',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Identity Check';

CREATE TABLE KMBRZ01.B_LFDIG.quote (
  quote_id        BIGINT        COMMENT 'Quote Identifier',
  quote_ref       CHAR(10)      COMMENT 'Quote Reference',
  account_id      BIGINT        COMMENT 'Account Identifier',
  product_code    CHAR(6)       COMMENT 'Product Code',
  birth_date      DATE          COMMENT 'Birth Date',
  smoker          BOOLEAN       COMMENT 'Smoker',
  joint_life      BOOLEAN       COMMENT 'Joint Life',
  term_years      SMALLINT      COMMENT 'Term Years',
  pay_frequency   CHAR(2)       COMMENT 'Payment Frequency',
  monthly_premium DECIMAL(11,2) COMMENT 'Monthly Premium',
  quote_status    CHAR(2)       COMMENT 'Quote Status',
  utm_source      VARCHAR(40)   COMMENT 'Campaign Source',
  app_no          CHAR(12)      COMMENT 'Application Number',
  created_at      TIMESTAMP     COMMENT 'Created At',
  expires_at      TIMESTAMP     COMMENT 'Expires At',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Quote';

CREATE TABLE KMBRZ01.B_LFDIG.quote_benefit (
  quote_id        BIGINT        COMMENT 'Quote Identifier',
  benefit_code    VARCHAR(12)   COMMENT 'Benefit Code',
  sum_assured     DECIMAL(13,2) COMMENT 'Sum Assured',
  monthly_premium DECIMAL(11,2) COMMENT 'Monthly Premium',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Quote Benefit';

CREATE TABLE KMBRZ01.B_LFDIG.app_draft (
  draft_id     BIGINT    COMMENT 'Draft Identifier',
  account_id   BIGINT    COMMENT 'Account Identifier',
  quote_id     BIGINT    COMMENT 'Quote Identifier',
  product_code CHAR(6)   COMMENT 'Product Code',
  step         CHAR(2)   COMMENT 'Step',
  answers      STRING    COMMENT 'Answers',
  started_at   TIMESTAMP COMMENT 'Started At',
  updated_at   TIMESTAMP COMMENT 'Updated At',
  submitted_at TIMESTAMP COMMENT 'Submitted At',
  expires_at   TIMESTAMP COMMENT 'Expires At',
  app_no       CHAR(12)  COMMENT 'Application Number',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Application Draft';

CREATE TABLE KMBRZ01.B_LFDIG.e_signature (
  signature_id    BIGINT      COMMENT 'Signature Identifier',
  account_id      BIGINT      COMMENT 'Account Identifier',
  purpose         CHAR(2)     COMMENT 'Purpose',
  document_ref    VARCHAR(40) COMMENT 'Document Reference',
  document_hash   CHAR(64)    COMMENT 'Document Hash',
  signature_level CHAR(3)     COMMENT 'Signature Level',
  otp_verified    BOOLEAN     COMMENT 'One-time Passcode Verified',
  client_ip       STRING      COMMENT 'Client Address',
  signed_at       TIMESTAMP   COMMENT 'Signed At',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Electronic Signature';

CREATE TABLE KMBRZ01.B_LFDIG.inquiry (
  inquiry_id  BIGINT        COMMENT 'Inquiry Identifier',
  account_id  BIGINT        COMMENT 'Account Identifier',
  category    CHAR(2)       COMMENT 'Category',
  subject     VARCHAR(200)  COMMENT 'Subject',
  body        VARCHAR(4000) COMMENT 'Body',
  status      CHAR(2)       COMMENT 'Status',
  created_at  TIMESTAMP     COMMENT 'Created At',
  answered_at TIMESTAMP     COMMENT 'Answered At',
  answered_by VARCHAR(10)   COMMENT 'Answered By',
  answer      VARCHAR(4000) COMMENT 'Answer',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Inquiry';

CREATE TABLE KMBRZ01.B_LFDIG.notification (
  notification_id BIGINT       COMMENT 'Notification Identifier',
  account_id      BIGINT       COMMENT 'Account Identifier',
  notif_type      CHAR(2)      COMMENT 'Notification Type',
  channel         CHAR(2)      COMMENT 'Channel',
  policy_no       CHAR(12)     COMMENT 'Policy Number',
  title           VARCHAR(200) COMMENT 'Title',
  sent_at         TIMESTAMP    COMMENT 'Sent At',
  read_at         TIMESTAMP    COMMENT 'Read At',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Notification';

CREATE TABLE KMBRZ01.B_LFDIG.notice (
  notice_id    INT           COMMENT 'Notice Identifier',
  title        VARCHAR(200)  COMMENT 'Title',
  body         VARCHAR(4000) COMMENT 'Body',
  pinned       BOOLEAN       COMMENT 'Pinned',
  published_at TIMESTAMP     COMMENT 'Published At',
  retired_at   TIMESTAMP     COMMENT 'Retired At',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Notice';

CREATE TABLE KMBRZ01.B_LFDIG.faq (
  faq_id     INT           COMMENT 'Question Identifier',
  category   CHAR(2)       COMMENT 'Category',
  question   VARCHAR(500)  COMMENT 'Question',
  answer     VARCHAR(4000) COMMENT 'Answer',
  sort_order SMALLINT      COMMENT 'Sort Order',
  active     BOOLEAN       COMMENT 'Active',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Frequently Asked Question';

CREATE TABLE KMBRZ01.B_LFDIG.product_listing (
  listing_id   INT           COMMENT 'Listing Identifier',
  product_code CHAR(6)       COMMENT 'Product Code',
  headline     VARCHAR(200)  COMMENT 'Headline',
  summary      VARCHAR(1000) COMMENT 'Summary',
  min_age      SMALLINT      COMMENT 'Minimum Age',
  max_age      SMALLINT      COMMENT 'Maximum Age',
  from_premium DECIMAL(9,2)  COMMENT 'Premium From',
  sort_order   SMALLINT      COMMENT 'Sort Order',
  listed_from  DATE          COMMENT 'Listed From',
  listed_to    DATE          COMMENT 'Listed To',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Product Listing';

CREATE TABLE KMBRZ01.B_LFDIG.cookie_consent (
  consent_id     BIGINT      COMMENT 'Consent Identifier',
  visitor_hash   CHAR(64)    COMMENT 'Visitor Hash',
  analytics      BOOLEAN     COMMENT 'Analytics Cookies',
  marketing      BOOLEAN     COMMENT 'Marketing Cookies',
  policy_version VARCHAR(10) COMMENT 'Cookie Policy Version',
  consented_at   TIMESTAMP   COMMENT 'Consented At',
  _cdc_op   STRING    COMMENT 'I, U or D',
  _cdc_ts   TIMESTAMP COMMENT 'When the change was made at the source',
  _batch_id BIGINT    COMMENT 'The load batch',
  _load_dt  DATE      COMMENT 'The day it was loaded'
) USING delta PARTITIONED BY (_load_dt) COMMENT 'Cookie Consent';
