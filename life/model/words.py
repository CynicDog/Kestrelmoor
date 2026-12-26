"""The words KMLIF01's Db2 names are built from (a name is words joined by `_`; a word ending in digits, as LIFE1
or ICD10, is its word and a number). An abbreviation maps to what it stands for; a whole English word maps to ''.
tools/life_model.py refuses a Db2 column with a word not here, and a word here that no column uses.

Class words end a name and say what it holds: ID surrogate key, NO a number people read, CD a code, IND a Y/N
indicator, DT date, TS timestamp, AMT an amount in euro, PCT a percentage, RT a rate, NM name, TXT text, CNT a
count, SEQ an order, YR/YRS years.
"""

ABBREVIATIONS = {
    "ACCR": "accrued", "ACCT": "account", "ACK": "acknowledged", "ACQ": "acquisition", "ACTV": "active",
    "ADDR": "address", "ADJ": "adjuster (assessor)", "ALLOC": "allocation", "ALT": "alteration",
    "AMC": "annual management charge", "AMT": "amount", "APE": "annual premium equivalent", "APP": "application",
    "ASMT": "assessment", "AGT": "agent (seller)", "AUTH": "authorisation", "BAL": "balance",
    "BEL": "best estimate liability", "BEN": "benefit", "BIC": "business identifier code (ISO 9362)",
    "BMI": "body mass index", "BP": "blood pressure", "BUS": "business", "CAT": "category",
    "CBI": "Central Bank of Ireland", "CD": "code", "CESS": "cession", "CHG": "change", "CHNL": "channel",
    "CLM": "claim", "CM": "centimetres", "CMPL": "complaint", "CNSNT": "consent", "CNT": "count",
    "COLL": "collection", "COL": "column", "COMM": "commission", "COMP": "component", "COND": "condition",
    "CONTRIB": "contribution", "CQS": "credit quality step", "CR": "credit", "CRO": "Companies Registration Office",
    "CRT": "created", "CSM": "contractual service margin", "CTRL": "control", "CTRY": "country", "CURR": "currency",
    "DEPT": "department", "DESC": "description", "DFLT": "default", "DIA": "diastolic", "DIAG": "diagnosed",
    "DISCL": "disclosure", "DIST": "distribution", "DOC": "document", "DR": "debit", "DSR": "data subject request",
    "DT": "date", "DUR": "duration", "EFF": "effective", "ERR": "error", "ESCAL": "escalation", "EVID": "evidence",
    "EXCL": "exclusion", "EXP": "expense", "FAC": "facultative", "FREQ": "frequency",
    "FSPO": "Financial Services and Pensions Ombudsman", "GRP": "group", "GUAR": "guaranteed", "HIST": "history",
    "HOL": "holiday", "IBAN": "international bank account number (ISO 13616)", "ICD": "International Classification of Diseases",
    "ID": "identifier", "IFRS": "International Financial Reporting Standard",
    "IMP": "imputed", "IND": "indicator", "INIT": "initial", "INST": "instalment", "INT": "interest",
    "INTMED": "intermediary", "INV": "investigation", "IP": "internet protocol address", "JRNL": "journal",
    "KG": "kilograms", "KO": "Korean", "LEI": "legal entity identifier (ISO 17442)", "LN": "line",
    "LOB": "line of business", "LVL": "level", "MAND": "mandatory", "MILLE": "thousand (per mille)",
    "MIME": "media type", "MKTG": "marketing", "MSG": "message", "MTH": "month", "MTHD": "method", "MTHS": "months",
    "NACE": "statistical classification of economic activities (NACE Rev. 2)", "NATNLTY": "nationality",
    "NB": "new business", "NM": "name", "NO": "number", "NUTS": "nomenclature of territorial units for statistics",
    "OBJ": "object", "OCC": "occupation", "OPT": "option", "ORG": "organisation", "OUTST": "outstanding",
    "PARM": "parameter", "PCT": "percent", "PERSIST": "persistency", "PMT": "payment", "POL": "policy",
    "PPSN": "Personal Public Service Number", "PREM": "premium", "PRIM": "primary", "PRIN": "principal",
    "PROC": "processed", "PROD": "product", "PSP": "payment service provider", "PTY": "party", "PUBL": "published",
    "PWD": "password", "QS": "quota share", "QUAL": "qualification", "RA": "risk adjustment", "RCVD": "received",
    "RECOG": "recognition", "RECV": "received", "REF": "reference", "REHAB": "rehabilitation", "REIN": "reinsurance",
    "REINS": "reinsurer", "REINST": "reinstatement", "REL": "relation", "REQ": "requested", "RESP": "response",
    "RI": "reinsurance", "RSN": "reason", "RSV": "reserve", "RT": "rate", "RV": "reversionary",
    "SA": "sum assured", "SCA": "strong customer authentication", "SEC": "seconds", "SEQ": "sequence",
    "SETL": "settlement", "SII": "Solvency II", "SNAP": "snapshot", "SRC": "source", "STAT": "status",
    "STD": "standard", "STMT": "statement", "SURR": "surrender", "SV": "surrender value", "SYS": "systolic",
    "TB": "terminal bonus", "TGT": "target", "TS": "timestamp", "TTL": "title", "TXN": "transaction", "TXT": "text",
    "TYP": "type", "UMR": "unique mandate reference", "UPD": "updated", "USC": "Universal Social Charge",
    "UW": "underwriting", "VAL": "value", "VAT": "value added tax", "VER": "version", "VULN": "vulnerable",
    "YR": "year", "YRS": "years",
}

WHOLE = """ACCESS ACTION ADMIT AFTER AGE AGENCY ANNUAL ANNUITY ANSWER ARREARS ASSESSED ASSIGN ASSIGNED AUDIT AUTO
BAND BANK BASE BASIS BEFORE BIND BIRTH BONUS BYTES CAPTURE CARD CAUSE CEDED CERT CLAIMANT CLAIMED CLASS CLAWBACK
CLIENT CLOSE CODE COHORT COMMENCE CONSENT CONTACT CONVERT COST COTININE COUNTY COVER CREDITOR DAY DAYS DEATH DECISION
DECLARED DECLINE DEFER DELIVERY DIRECTION DONE DUE DURATION EIRCODE EMAIL EMPLOYEE EMPLOYER END ENTRY EVENT EXIST
EXIT EXPIRY EXTENDED FACTOR FAIL FAMILY FEE FILE FINAL FINDING FIRST FOUNDED FROM FUND GAIN GENDER GIVEN GRACE GROSS
GROUP HANDLER HASH HEIGHT HELP HIRE HOLDER INCOME INDEX INVESTIGATOR ISSUE JOB JOIN KEY LAPSE LAST LAUNCH LEAD LEAVE
LEDGER LEVY LIABILITY LIFE LIMIT LINE LIST LOAD LOADING LOAN LOCK LOCKED LOG LOGIN LOSS MARITAL MASK MAX MEMBER METHOD
MIN MODAL MODEL MONTHLY MOVE NET NEW NEXT NORMAL NOTE NOTICE NOTIFY OFFSET OLD OPEN OUTCOME OWNER PAID PARENT PARTNER
PAY PAYEE PER PERIOD PORTFOLIO POSTED PRICE PRINCIPAL PRIORITY PROFIT PROPORTIONATE PROVIDER PROVINCE PURCHASE
PURPOSE QUESTION RATE RECOVERY REDRESS REFUND REMEDY RENEWABLE RESULT RETAINED RETENTION RETIRE RETRY RETURN REVENUE
REVIEW RISK ROLE ROW RULE RUN SALARY SALE SCALE SCHEMA SCHEME SCOPE SCREEN SECTION SELECT SENT SESSION SETTLE SHARE
SIGN SINGLE SMOKER SORT SPOUSE START SUBMIT SUM SURVIVAL TABLE TARGET TAX TERM TITLE TO TOKEN TOPIC TOWN TREATMENT
TREATY TRUST TURNOVER UNISEX UNIT UNTIL USED USER VALID VERIFIED VERIFY WEEKS WEIGHT WITHDRAWN""".split()

WORDS = {**ABBREVIATIONS, **{w: "" for w in WHOLE}}
