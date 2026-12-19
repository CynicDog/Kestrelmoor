#!/usr/bin/env python3
"""Kestrelmoor Insurance DAC's Netherlands branch (Rotterdam), marine cargo, 2023 to 2025.

Kestrelmoor is the made-up insurer of the fuzzydocs corpus (see canon/WORLD.md). The 2025 certificates this starts from
are its marine bordereau (source/marine-bordereau-2025.json, a copy of fuzzydocs'
fixtures/insurer/world/samples/marine-bordereaux.json); the brokers, ports, vessels, claims and remarks around
them are made up here, with a fixed random seed, so that every run writes the same rows. generate/history.py
grows the book around them: the assureds and their open covers, the 2023 and 2024 certificates and claims, more
of 2025, the claims' ledger of reserves, payments and recoveries, and the euro's exchange rates.

    python3 branches/netherlands/generate/seed.py [--source path/to/marine-bordereau.json] [--out DIR]

writes DIR/ddl-db2.sql and DIR/rows-db2.sql (Db2, schema KM), DIR/ddl-spark.sql and DIR/rows-spark.sql (the
same tables and rows for Spark) and DIR/schema.csv (the column types, as SYSCAT.COLUMNS lists them). DIR is
branches/netherlands/out/ unless given.
"""
import argparse
import json
import random
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SOURCE = HERE / "source" / "marine-bordereau-2025.json"

BROKERS = [  # code (CHAR(6): one is five letters, so it is padded), name, city, commission, appointed
    ("WAALHV", "Waalhaven Cargo Verzekeringen B.V.", "Rotterdam", "12.50", "2019-04-01"),
    ("DELFSH", "Delfshaven Makelaardij B.V.", "Rotterdam", "15.00", "2017-01-15"),
    ("NMAAS", "Nieuwe Maas Assuradeuren B.V.", "Schiedam", "13.75", "2021-09-30"),
    ("KRALGN", "Kralingen Assurantiën B.V.", "Rotterdam", "10.00", "2025-11-03"),  # no certificates yet
]
BROKER_OF = {name: code for code, name, *_ in BROKERS}

PORTS = [
    ("NLRTM", "Rotterdam", "NL"), ("DEHAM", "Hamburg", "DE"), ("IEDUB", "Dublin", "IE"), ("IEORK", "Cork", "IE"),
    ("BRSSZ", "Santos", "BR"), ("CNSHA", "Shanghai", "CN"), ("INNSA", "Nhava Sheva", "IN"), ("KRPUS", "Busan", "KR"),
    ("SGSIN", "Singapore", "SG"), ("TRMER", "Mersin", "TR"), ("USNYC", "New York", "US"), ("ZADUR", "Durban", "ZA"),
    ("NLAMS", "Amsterdam", "NL"),  # a port no certificate sails from
    ("GBFXT", "Felixstowe", "GB"),
]

VESSELS = ["MV Kestrel Dawn", "MV Gannet Quay", "MV Maaskade", "MV Waalhaven Trader", "MV Brielle Spirit",
           "MV Lekhaven", "MV Merwe Express"]
REMARKS = ["Transhipment at Algeciras", "Survey at 50% discharge", r"Docs on \\kmfs01\marine\2025",
           "Reefer set to 13 °C", "Bananas – ripening room in Rotterdam", "Co-insurance 20% with Kralingen",
           "Crème de cassis, 40 pallets", "Held_at_customs"]
CAUSES = ["Water ingress", "Theft", "Reefer failure", "Container dropped", "Heavy weather", "Pilferage",
          "General average"]
HANDLERS = ["JVDBERG", "MDEJONG", "SBAKKER", "PVISSER"]  # CHAR(8): each shorter, so padded


def q(value, spark=False):
    """A string constant as each engine writes it: Spark reads a backslash as an escape, so it is doubled there."""
    if value is None:
        return "NULL"
    if isinstance(value, (int,)):
        return str(value)
    text = str(value).replace("'", "''")
    return "'" + (text.replace("\\", "\\\\") if spark else text) + "'"


def rows():
    rnd = random.Random(20251231)
    months = json.loads(SOURCE.read_text(encoding="utf-8"))
    certs = []
    for month in sorted(months):
        for r in months[month]:
            containers = rnd.choice([1, 1, 2, 2, 3, 4, 6, 8, 12, 20, 40])
            certs.append({
                "CERT_NO": r["certificate"].replace("KM-MAR-CERT-", "KM-"),
                "BROKER_CD": BROKER_OF[r["broker"]],
                "SAILING_DT": r["sailing"],
                "POL": r["from"], "POD": r["to"],
                "HS_CODE": r["hs"],
                "GOODS": r["goods"],
                "INCOTERM": r["incoterm"],
                "SUM_INSURED": f'{r["sumInsured"]:.2f}',
                "RATE": f'{r["rate"]:.5f}',
                "PREMIUM": f'{r["premium"]:.2f}',
                "CONTAINERS": containers,
                "VESSEL": None if rnd.random() < 0.12 else rnd.choice(VESSELS),
                "REMARK": None,
            })
    certs.sort(key=lambda c: (c["SAILING_DT"], c["CERT_NO"]))
    # a few certificates carry what the caveats are about
    for i, remark in enumerate(REMARKS):
        certs[7 + i * 23]["REMARK"] = remark
    for i in (3, 41, 88, 150):
        certs[i]["REMARK"] = ""  # an empty string, not NULL
    certs[60]["CONTAINERS"] = 180  # a block booking: 180 * 180 is past a SMALLINT
    certs[61]["CONTAINERS"] = 220
    certs[200]["CONTAINERS"] = 0  # a certificate for breakbulk: no containers
    for i in (12, 97, 133):  # keyed in from a broker's spreadsheet, a blank after the name
        certs[i]["VESSEL"] = "MV Maaskade "

    claims = []
    picked = rnd.sample(range(len(certs)), 32)
    for n, i in enumerate(sorted(picked)):
        c = certs[i]
        sailed = date.fromisoformat(c["SAILING_DT"])
        loss = sailed + timedelta(days=rnd.randint(2, 75))
        notified = datetime.combine(loss, datetime.min.time()) + timedelta(
            days=rnd.randint(0, 9), hours=rnd.randint(6, 20), minutes=rnd.randint(0, 59), seconds=rnd.randint(0, 59),
            microseconds=rnd.choice([0, 500000, 999999, rnd.randint(1, 999999)]))
        si = float(c["SUM_INSURED"])
        paid = round(si * rnd.uniform(0.002, 0.05), 2)
        claims.append({
            "CLAIM_NO": f"KMC-25-{n + 1:04d}",
            "CERT_NO": c["CERT_NO"],
            "LOSS_DT": loss.isoformat(),
            "NOTIFIED_TS": notified.strftime("%Y-%m-%d %H:%M:%S.%f"),
            "CAUSE": rnd.choice(CAUSES),
            "PAID": f"{paid:.2f}",
            "RESERVE": None if rnd.random() < 0.3 else f"{round(si * rnd.uniform(0.0, 0.03), 2):.2f}",
            "HANDLER": None if rnd.random() < 0.15 else rnd.choice(HANDLERS),
            "SURVEY_DAYS": rnd.randint(1, 60),
        })
    # a second claim on one certificate: a lookup of "the" claim of a certificate finds two rows there
    twice = dict(claims[-1])
    twice["CLAIM_NO"] = f"KMC-25-{len(claims) + 1:04d}"
    twice["CAUSE"] = "Pilferage" if twice["CAUSE"] != "Pilferage" else "Theft"
    twice["PAID"] = "1250.00"
    claims.append(twice)
    return certs, claims


DDL = """CREATE TABLE BROKER (
  BROKER_CD      CHAR(6)      NOT NULL PRIMARY KEY,
  BROKER_NM      VARCHAR(60)  NOT NULL,
  CITY           VARCHAR(30),
  COMMISSION_PCT DECIMAL(5,2),
  APPOINTED_DT   DATE
);
CREATE TABLE PORT (
  LOCODE     CHAR(5)     NOT NULL PRIMARY KEY,
  PORT_NM    VARCHAR(40) NOT NULL,
  COUNTRY_CD CHAR(2)     NOT NULL
);
CREATE TABLE CERTIFICATE (
  CERT_NO     VARCHAR(24)   NOT NULL PRIMARY KEY,
  BROKER_CD   CHAR(6)       NOT NULL,
  SAILING_DT  DATE          NOT NULL,
  POL         CHAR(5),
  POD         CHAR(5),
  HS_CODE     CHAR(4),
  GOODS       VARCHAR(60),
  INCOTERM    CHAR(3),
  SUM_INSURED DECIMAL(13,2),
  RATE        DECIMAL(9,5),
  PREMIUM     DECIMAL(11,2),
  CONTAINERS  SMALLINT,
  VESSEL      VARCHAR(40),
  REMARK      VARCHAR(80),
  COVER_NO    VARCHAR(16),
  CURRENCY_CD CHAR(3)
);
CREATE TABLE CLAIM (
  CLAIM_NO    CHAR(12)      NOT NULL PRIMARY KEY,
  CERT_NO     VARCHAR(24)   NOT NULL,
  LOSS_DT     DATE          NOT NULL,
  NOTIFIED_TS TIMESTAMP(6)  NOT NULL,
  CAUSE       VARCHAR(40),
  PAID        DECIMAL(13,2),
  RESERVE     DECIMAL(13,2),
  HANDLER     CHAR(8),
  SURVEY_DAYS SMALLINT,
  STATUS      CHAR(1),
  CLOSED_DT   DATE,
  EVENT_CD    VARCHAR(24)
);
CREATE TABLE ASSURED (
  ASSURED_ID  INTEGER      NOT NULL PRIMARY KEY,
  ASSURED_NM  VARCHAR(80)  NOT NULL,
  COUNTRY_CD  CHAR(2)      NOT NULL,
  SECTOR      VARCHAR(40),
  SINCE_DT    DATE
);
CREATE TABLE OPEN_COVER (
  COVER_NO         VARCHAR(16)   NOT NULL PRIMARY KEY,
  ASSURED_ID       INTEGER       NOT NULL,
  BROKER_CD        CHAR(6)       NOT NULL,
  INCEPTION_DT     DATE          NOT NULL,
  EXPIRY_DT        DATE          NOT NULL,
  CURRENCY_CD      CHAR(3)       NOT NULL,
  CONVEYANCE_LIMIT DECIMAL(15,2),
  DEDUCTIBLE       DECIMAL(11,2),
  CONDITIONS       VARCHAR(40)
);
CREATE TABLE CLAIM_MOVEMENT (
  CLAIM_NO    CHAR(12)      NOT NULL,
  SEQ         SMALLINT      NOT NULL,
  MOVEMENT_DT DATE          NOT NULL,
  KIND        CHAR(3)       NOT NULL,
  AMOUNT      DECIMAL(13,2) NOT NULL,
  PRIMARY KEY (CLAIM_NO, SEQ)
);
CREATE TABLE FX_RATE (
  RATE_DT     DATE          NOT NULL,
  CURRENCY_CD CHAR(3)       NOT NULL,
  PER_EUR     DECIMAL(11,6) NOT NULL,
  PRIMARY KEY (RATE_DT, CURRENCY_CD)
);
"""

TYPED = {  # how a value is written in an INSERT: dates and timestamps as typed literals in both engines
    "APPOINTED_DT": "DATE", "SAILING_DT": "DATE", "LOSS_DT": "DATE", "NOTIFIED_TS": "TIMESTAMP",
    "CLOSED_DT": "DATE", "SINCE_DT": "DATE", "INCEPTION_DT": "DATE", "EXPIRY_DT": "DATE", "MOVEMENT_DT": "DATE",
    "RATE_DT": "DATE",
}


def literal(column, value, spark=False):
    if value is None or (spark and value == ""):
        return "NULL"  # the Db2 database is created under ORA, where '' is NULL: a copy of its rows holds NULL
    if column in TYPED:
        return f"{TYPED[column]} '{value}'"
    if column in ("SUM_INSURED", "RATE", "PREMIUM", "PAID", "RESERVE", "COMMISSION_PCT", "CONVEYANCE_LIMIT",
                  "DEDUCTIBLE", "AMOUNT", "PER_EUR"):
        return str(value)
    return q(value, spark)


def inserts(table, records, columns, spark=False, per=100):
    out = []
    for k in range(0, len(records), per):
        chunk = records[k:k + per]
        values = ",\n  ".join("(" + ", ".join(literal(c, r[c], spark) for c in columns) + ")" for r in chunk)
        out.append(f"INSERT INTO {table} ({', '.join(columns)}) VALUES\n  {values};")
    return "\n".join(out) + "\n"


def schema_csv():
    """The tables' column types as Db2's SYSCAT.COLUMNS lists them (SERVER, SCHEMA, TABLE, COLNAME, TYPENAME, LENGTH, SCALE)."""
    import re
    out = ["SERVER,SCHEMA,TABLE,COLNAME,TYPENAME,LENGTH,SCALE"]
    for table, body in re.findall(r"CREATE TABLE (\w+) \((.*?)\n\);", DDL, re.S):
        for line in body.strip().splitlines():
            if line.strip().startswith("PRIMARY KEY"):
                continue
            name, kind = line.split()[:2]
            m = re.match(r"(\w+)(?:\((\d+)(?:,(\d+))?\))?", kind)
            typename = {"DECIMAL": "DECIMAL", "TIMESTAMP": "TIMESTAMP"}.get(m.group(1), m.group(1))
            length = m.group(2) or {"SMALLINT": "2", "INTEGER": "4", "DATE": "4", "TIMESTAMP": "10"}.get(typename, "")
            out.append(f"KESTREL,KM,{table},{name},{typename},{length},{m.group(3) or '0'}")
    return "\n".join(out) + "\n"


def spark_ddl():
    """The Db2 DDL for Spark (DATE as TIMESTAMP, INTEGER as INT), less PRIMARY KEY, which Spark's own catalog refuses
    (UNSUPPORTED_FEATURE.TABLE_OPERATION), and stored as parquet."""
    import re
    out = []
    for table, body in re.findall(r"CREATE TABLE (\w+) \((.*?)\n\);", DDL, re.S):
        lines = [line for line in body.strip("\n").splitlines() if not line.strip().startswith("PRIMARY KEY")]
        lines = [line.replace(" PRIMARY KEY", "").replace("TIMESTAMP(6) ", "TIMESTAMP    ").rstrip(",") for line in lines]
        # under Oracle compatibility a Db2 DATE is a timestamp to the second, so Spark holds it as a TIMESTAMP
        lines = [re.sub(r"\bINTEGER\b", "INT", re.sub(r"\bDATE\b", "TIMESTAMP", line)) for line in lines]
        out.append(f"CREATE TABLE {table} (\n" + ",\n".join(lines) + "\n) USING parquet;")
    head = ("-- The Db2 DDL (ddl-db2.sql) for Spark, read as a Db2 database under Oracle compatibility reads it (a DATE is\n"
            "-- a TIMESTAMP), less PRIMARY KEY, which Spark's own catalog refuses (UNSUPPORTED_FEATURE.TABLE_OPERATION),\n"
            "-- and stored as parquet. Written by branches/netherlands/generate/seed.py\n")
    return head + "\n".join(out) + "\n"


def main():
    global SOURCE
    args = argparse.ArgumentParser(description="Write Kestrelmoor's Netherlands branch book as Db2 and Spark SQL.")
    args.add_argument("--source", type=Path, default=SOURCE, help="the 2025 marine bordereau (JSON)")
    args.add_argument("--out", type=Path, default=HERE / "out", help="where the files go (default branches/netherlands/out/)")
    a = args.parse_args()
    SOURCE = a.source
    certs, claims = rows()
    brokers = [dict(zip(["BROKER_CD", "BROKER_NM", "CITY", "COMMISSION_PCT", "APPOINTED_DT"], b)) for b in BROKERS]
    ports = [dict(zip(["LOCODE", "PORT_NM", "COUNTRY_CD"], p)) for p in PORTS]
    import history
    assureds, covers, certs, claims, movements, rates = history.grow(certs, claims)
    tables = {"BROKER": brokers, "PORT": ports, "ASSURED": assureds, "OPEN_COVER": covers, "CERTIFICATE": certs,
              "CLAIM": claims, "CLAIM_MOVEMENT": movements, "FX_RATE": rates}
    def body(spark):
        return "".join(inserts(name, recs, list(recs[0].keys()), spark) for name, recs in tables.items())
    seed = a.out
    seed.mkdir(parents=True, exist_ok=True)
    (seed / "ddl-db2.sql").write_text(DDL, encoding="utf-8")
    (seed / "ddl-spark.sql").write_text(spark_ddl(), encoding="utf-8")
    head = "-- Kestrelmoor Insurance DAC, Netherlands branch (made up): written by branches/netherlands/generate/seed.py\n"
    (seed / "rows-db2.sql").write_text(head + body(False), encoding="utf-8")
    (seed / "rows-spark.sql").write_text(
        head + "-- The same rows as Db2 holds them: '' written NULL (the Db2 database is created under ORA, where '' is NULL),\n"
        "-- and a backslash in a string constant doubled, as Spark reads it as an escape\n" + body(True),
        encoding="utf-8")
    (seed / "schema.csv").write_text(schema_csv(), encoding="utf-8")
    print(", ".join(f"{name.lower()} {len(recs)}" for name, recs in tables.items()))


if __name__ == "__main__":
    main()
