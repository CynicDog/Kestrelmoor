#!/usr/bin/env python3
"""Kestrelmoor Life DAC's model, checked and written out (docs/adr/0009, 0010).

    python3 tools/life_model.py           # check the model, then write life/out
    python3 tools/life_model.py --check   # check the model and that life/out is what it writes

The model is life/model: the code lists (codes.py), the administration system KMLIF01 on Db2 (admin.py), the portal
KMLDG01 on PostgreSQL (digital.py) and the words its Db2 names are built from (words.py). From it:

    life/out/tables.json              every table and column, in English and Korean, with keys, references, codes
    life/out/codes.json               every code list
    life/out/ddl-db2-kmlif01.sql      KMLIF01: schemas, tables, keys, monthly range partitions, indexes, comments
    life/out/ddl-postgresql-kmldg01.sql   KMLDG01: the same, with its monthly partitions created
    life/out/ddl-spark-bronze.sql     the lakehouse bronze copies, KMBRZ01.B_<schema>
    life/out/rows-db2-codes.sql       LFREF.CODE_GRP and LFREF.CODE filled from codes.py
    life/out/schema.csv               the catalogue, as canon/registry/schema-syscat.csv lays it out
    life/out/sensitive.csv            the personal data columns, as canon/registry/sensitive.csv lays them out
    life/out/data-dictionary.md       the dictionary
    life/out/scale.md                 rows and an estimate of size at each scale factor
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "life" / "model"))

import admin  # noqa: E402
import digital  # noqa: E402
from codes import CODES  # noqa: E402
from words import WORDS  # noqa: E402

OUT = ROOT / "life" / "out"
DATABASES = {"KMLIF01": ("Db2", admin.TABLES), "KMLDG01": ("PostgreSQL", digital.TABLES)}
SCALES = [0.01, 0.1, 1, 10]
HEAD = "-- Written by tools/life_model.py from life/model. Do not edit: change the model and run it again.\n"

TABLES = []
for db, (dialect, tables) in DATABASES.items():
    for t in tables:
        t.database, t.dialect = db, dialect
        TABLES.append(t)
BY_KEY = {t.key.upper(): t for t in TABLES}
CODE_GROUPS = sum(len(v[2]) for v in CODES.values())
BY_KEY["LFREF.CODE_GRP"].rows = len(CODES)
BY_KEY["LFREF.CODE"].rows = CODE_GROUPS


# ------------------------------------------------------------------ checks

def type_parts(typ):
    m = re.fullmatch(r"(\w+)(?:\((\d+)(?:,(\d+))?\))?", typ.replace(" ", ""))
    return m.group(1).upper(), int(m.group(2) or 0), int(m.group(3) or 0)


def resolve(ref):
    schema, table, col = ref.split(".")
    t = BY_KEY.get(f"{schema}.{table}".upper())
    return t, (t.column(col) if t else None)


def check():
    problems = []
    seen = set()
    estate = json.loads((ROOT / "estate" / "estate.json").read_text())
    homes = {s["schema"].upper(): db["database"] for db in estate["databases"] for s in db["schemas"]}
    used = set()
    for t in TABLES:
        where = f"{t.database}.{t.key}"
        if t.key.upper() in seen:
            problems.append(f"{where}: two tables of this name")
        seen.add(t.key.upper())
        if homes.get(t.schema.upper()) != t.database:
            problems.append(f"{where}: schema {t.schema} is not in estate/estate.json under {t.database}")
        if t.kind not in ("reference", "master", "transaction", "history", "log"):
            problems.append(f"{where}: unknown kind {t.kind}")
        if not re.search(r"[가-힣]", t.ko):
            problems.append(f"{where}: no Korean name")
        names = [c.name for c in t.columns]
        if len(set(names)) != len(names):
            problems.append(f"{where}: a column name twice")
        if not any(c.pk for c in t.columns):
            problems.append(f"{where}: no primary key")
        if t.part:
            pc = t.column(t.part[0])
            if not pc or not pc.pk:
                problems.append(f"{where}: partitioned on {t.part[0]}, which is not in the primary key")
            elif type_parts(pc.type)[0] not in ("DATE", "TIMESTAMP", "TIMESTAMPTZ"):
                problems.append(f"{where}: partitioned on {pc.name}, not a date or a timestamp")
        for c in t.columns:
            cw = f"{where}.{c.name}"
            if t.dialect == "Db2":
                if c.name != c.name.upper() or len(c.name) > 30:
                    problems.append(f"{cw}: a Db2 name is upper case, at most 30 characters")
                for word in c.name.split("_"):
                    base = re.sub(r"\d+$", "", word)
                    if base and base not in WORDS:
                        problems.append(f"{cw}: '{base}' is not in life/model/words.py")
            elif not re.fullmatch(r"[a-z][a-z0-9_]*", c.name):
                problems.append(f"{cw}: a PostgreSQL name is lower case")
            if c.unique and c.nullable:
                problems.append(f"{cw}: unique but nullable, which Db2 refuses (SQL0542N)")
            if not c.ko or not c.en:
                problems.append(f"{cw}: no English or no Korean name")
            if c.code:
                used.add(c.code)
                if c.code not in CODES:
                    problems.append(f"{cw}: no code list {c.code}")
                else:
                    kind, length, _ = type_parts(c.type)
                    longest = max(len(v[0]) for v in CODES[c.code][2])
                    if kind not in ("CHAR", "VARCHAR") or length < longest:
                        problems.append(f"{cw}: {c.type} cannot hold the codes of {c.code}")
            if c.ref:
                target_t, target_c = resolve(c.ref)
                if not target_c:
                    problems.append(f"{cw}: refers to {c.ref}, which is not in the model")
                    continue
                single_pk = target_c.pk and sum(1 for x in target_t.columns if x.pk) == 1
                # a partitioned table's key is (identifier, partition column); its identifier alone is unique
                part_id = c.logical and target_t.part and target_c.pk == 1
                if not (single_pk or target_c.unique or part_id):
                    problems.append(f"{cw}: refers to {c.ref}, neither its key nor unique")
                if type_parts(c.type)[:2] != type_parts(target_c.type)[:2]:
                    problems.append(f"{cw}: {c.type} refers to {c.ref} of {target_c.type}")
                if not c.logical and target_t.database != t.database:
                    problems.append(f"{cw}: a declared reference cannot cross into {target_t.database}")
                if not c.logical and (t.part or target_t.part):
                    problems.append(f"{cw}: a partitioned table's references are kept by the application (lref)")
    for group in CODES:
        if group not in used and group not in ("IND",):
            problems.append(f"codes.py {group}: no column uses it")
    for word in WORDS:
        if not any(word in (re.sub(r"\d+$", "", w) for w in c.name.split("_"))
                   for t in TABLES if t.dialect == "Db2" for c in t.columns):
            problems.append(f"words.py {word}: no column uses it")
    return problems


# ------------------------------------------------------------------ writers

def sql_text(s):
    return "'" + s.replace("'", "''") + "'"


def months(first, last):
    y, m = map(int, first.split("-"))
    ly, lm = map(int, last.split("-"))
    while (y, m) <= (ly, lm):
        yield y, m
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def month_end(y, m):
    return (date(y + (m == 12), m % 12 + 1, 1) - date.resolution).isoformat()


def pad(rows):
    widths = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    return [" ".join(v.ljust(w) for v, w in zip(r, widths)).rstrip() for r in rows]


def column_lines(t, pg=False, spark=False):
    rows = []
    for c in t.columns:
        typ = c.type
        if spark:
            typ = spark_type(c.type)
        bits = []
        if c.generated and not spark:
            bits.append(f"GENERATED ALWAYS AS ({c.generated})")
        if not c.nullable and not spark:
            bits.append("NOT NULL")
        if c.default and not spark and not c.generated:
            bits.append(f"DEFAULT {c.default}")
        if spark:
            bits.append(f"COMMENT {sql_text(c.en)}")
        rows.append(["  " + c.name, typ, " ".join(bits)])
    return pad(rows)


def spark_type(typ):
    kind, length, scale = type_parts(typ)
    return {
        "BIGINT": "BIGINT", "INTEGER": "INT", "SMALLINT": "SMALLINT", "DATE": "DATE", "TIMESTAMP": "TIMESTAMP",
        "TIMESTAMPTZ": "TIMESTAMP", "BOOLEAN": "BOOLEAN", "JSONB": "STRING", "INET": "STRING",
        "CHAR": f"CHAR({length})", "VARCHAR": f"VARCHAR({length})",
        "DECIMAL": f"DECIMAL({length},{scale})", "NUMERIC": f"DECIMAL({length},{scale})",
    }[kind]


def constraints(t, name_of):
    keys = sorted((c for c in t.columns if c.pk), key=lambda c: c.pk)
    out = [f"  CONSTRAINT {name_of('PK_' + t.name)} PRIMARY KEY ({', '.join(c.name for c in keys)})"]
    for c in t.columns:
        if c.unique and not c.pk:
            out.append(f"  CONSTRAINT {name_of('UQ_' + t.name + '_' + c.name)} UNIQUE ({c.name})")
    return out


def indexes(t, qualified, name_of):
    out = []
    for c in t.columns:
        if c.ref and c.pk != 1 and not c.unique:
            out.append(f"CREATE INDEX {name_of('IX_' + t.name + '_' + c.name)} ON {qualified} ({c.name});")
    return out


def foreign_keys(t, qualified, name_of, schema_of):
    out = []
    for c in t.columns:
        if c.ref and not c.logical:
            target_t, target_c = resolve(c.ref)
            out.append(f"ALTER TABLE {qualified} ADD CONSTRAINT {name_of('FK_' + t.name + '_' + c.name)} "
                       f"FOREIGN KEY ({c.name}) REFERENCES {schema_of(target_t)}.{target_t.name} ({target_c.name});")
    return out


def ddl_db2():
    tables = [t for t in TABLES if t.database == "KMLIF01"]
    out = [HEAD, "-- KMLIF01, Kestrelmoor Life DAC's administration system, on Db2 11.5. The large history tables are",
           "-- partitioned by month; their references are kept by the application, so they load in bulk.", ""]
    for schema in dict.fromkeys(t.schema for t in tables):
        out.append(f"CREATE SCHEMA {schema};")
    same = lambda n: n  # noqa: E731
    fks, comments, idx = [], [], []
    for t in tables:
        q = f"{t.schema}.{t.name}"
        out += ["", f"CREATE TABLE {q} ("]
        body = column_lines(t) + constraints(t, same)
        out += [line + ("," if i < len(body) - 1 else "") for i, line in enumerate(body)]
        if t.part:
            col, first, last = t.part
            ts = t.column(col).type == "TIMESTAMP"
            start = f"{first}-01" + ("-00.00.00" if ts else "")
            end = month_end(*map(int, last.split("-"))) + ("-23.59.59.999999" if ts else "")
            out.append(f") PARTITION BY RANGE ({col}) (STARTING FROM ('{start}') ENDING AT ('{end}') EVERY (1 MONTH));")
        else:
            out.append(");")
        idx += indexes(t, q, same)
        fks += foreign_keys(t, q, same, lambda x: x.schema)
        comments.append(f"COMMENT ON TABLE {q} IS {sql_text(t.en + ': ' + t.about)};")
        comments += [f"COMMENT ON COLUMN {q}.{c.name} IS {sql_text(c.en)};" for c in t.columns]
    return "\n".join(out + [""] + idx + [""] + fks + [""] + comments) + "\n"


def ddl_postgresql():
    tables = [t for t in TABLES if t.database == "KMLDG01"]
    out = [HEAD, "-- KMLDG01, Kestrelmoor Life DAC's customer portal and app, on PostgreSQL 16 or later.", ""]
    for schema in dict.fromkeys(t.schema.lower() for t in tables):
        out.append(f"CREATE SCHEMA {schema};")
    low = lambda n: n.lower()  # noqa: E731
    fks, comments, idx, parts = [], [], [], []
    for t in tables:
        q = f"{t.schema.lower()}.{t.name}"
        out += ["", f"CREATE TABLE {q} ("]
        body = column_lines(t, pg=True) + constraints(t, low)
        out += [line + ("," if i < len(body) - 1 else "") for i, line in enumerate(body)]
        if t.part:
            col, first, last = t.part
            out.append(f") PARTITION BY RANGE ({col});")
            for y, m in months(first, last):
                ny, nm = (y + 1, 1) if m == 12 else (y, m + 1)
                parts.append(f"CREATE TABLE {q}_y{y}m{m:02d} PARTITION OF {q} "
                             f"FOR VALUES FROM ('{y}-{m:02d}-01') TO ('{ny}-{nm:02d}-01');")
            parts.append(f"CREATE TABLE {q}_default PARTITION OF {q} DEFAULT;")
        else:
            out.append(");")
        idx += indexes(t, q, low)
        fks += foreign_keys(t, q, low, lambda x: x.schema.lower())
        comments.append(f"COMMENT ON TABLE {q} IS {sql_text(t.en + ': ' + t.about)};")
        comments += [f"COMMENT ON COLUMN {q}.{c.name} IS {sql_text(c.en)};" for c in t.columns]
    return "\n".join(out + [""] + parts + [""] + idx + [""] + fks + [""] + comments) + "\n"


def ddl_spark():
    out = [HEAD, "-- The lakehouse bronze copies of KMLIF01 and KMLDG01 (docs/adr/0003): one schema B_<source schema>",
           "-- per source schema in KMBRZ01, append-only, each row with the change it came in (_cdc_op I, U or D),",
           "-- when, in which batch, and the day it was loaded, by which the table is partitioned.", ""]
    for schema in dict.fromkeys(t.schema for t in TABLES):
        out.append(f"CREATE SCHEMA IF NOT EXISTS KMBRZ01.B_{schema};")
    for t in TABLES:
        out += ["", f"CREATE TABLE KMBRZ01.B_{t.schema}.{t.name} ("]
        body = column_lines(t, spark=True) + pad([
            ["  _cdc_op", "STRING", "COMMENT 'I, U or D'"],
            ["  _cdc_ts", "TIMESTAMP", "COMMENT 'When the change was made at the source'"],
            ["  _batch_id", "BIGINT", "COMMENT 'The load batch'"],
            ["  _load_dt", "DATE", "COMMENT 'The day it was loaded'"]])
        out += [line + ("," if i < len(body) - 1 else "") for i, line in enumerate(body)]
        out.append(f") USING delta PARTITIONED BY (_load_dt) COMMENT {sql_text(t.en)};")
    return "\n".join(out) + "\n"


def rows_codes():
    out = [HEAD, "-- LFREF.CODE_GRP and LFREF.CODE: every code list of life/model/codes.py.", ""]
    for group, (en, ko, codes) in CODES.items():
        out.append(f"INSERT INTO LFREF.CODE_GRP (CODE_GRP_CD, CODE_GRP_NM, CODE_GRP_NM_KO, ACTV_IND) VALUES "
                   f"({sql_text(group)}, {sql_text(en)}, {sql_text(ko)}, 'Y');")
    for group, (_, _, codes) in CODES.items():
        values = ",\n  ".join(f"({sql_text(group)}, {sql_text(v)}, {sql_text(en)}, {sql_text(ko)}, {i + 1}, 'Y')"
                              for i, (v, en, ko) in enumerate(codes))
        out.append(f"INSERT INTO LFREF.CODE (CODE_GRP_CD, CODE_VAL, CODE_NM, CODE_NM_KO, SORT_SEQ, ACTV_IND) VALUES\n"
                   f"  {values};")
    return "\n".join(out) + "\n"


def schema_csv():
    lines = ["SERVER,TABSCHEMA,TABNAME,COLNAME,TYPENAME,LENGTH,SCALE,REMARKS,KEYSEQ"]
    for t in TABLES:
        for c in t.columns:
            kind, length, scale = type_parts(c.type)
            lines.append(",".join([t.database, t.schema if t.dialect == "Db2" else t.schema.lower(), t.name, c.name,
                                   kind, str(length or ""), str(scale or "") if kind in ("DECIMAL", "NUMERIC") else "",
                                   c.en, str(c.pk or "")]))
    return "\n".join(lines) + "\n"


MASK = [  # how a personal data column is masked, in the canon's words (canon/registry/sensitive.csv)
    (r"(^|_)(GIVEN_NM|FAMILY_NM|USER_NM|AGT_NM|HOLDER_NM)$", "NAME"),
    (r"BIRTH", "DOB"), (r"(EMAIL|login_name)", "EMAIL"), (r"CONTACT_VAL", "PHONE"),
    (r"(ADDR|TOWN|EIRCODE)", "ADDRESS"), (r"GENDER", "GENDER"), (r"(SALARY|INCOME)", "SALARY"),
    (r"PPSN", "PPSN"),
]


def sensitive_csv():
    lines = ["server,catalog,schema,table,column,enc_type,rule"]
    for t in TABLES:
        for c in t.columns:
            if not c.pii:
                continue
            enc = {"special": "HEALTH", "id": "PPSN", "bank": "ACCOUNT", "secret": "SECRET"}.get(c.pii, "FREETEXT")
            if c.pii == "personal":
                enc = next((e for pat, e in MASK if re.search(pat, c.name)), "FREETEXT")
            rule = "never copied downstream" if c.pii == "secret" else ""
            lines.append(",".join([t.database, "", t.schema if t.dialect == "Db2" else t.schema.lower(), t.name,
                                   c.name, enc, rule]))
    return "\n".join(lines) + "\n"


def tables_json():
    def col(c):
        d = {"name": c.name, "type": c.type, "en": c.en, "ko": c.ko, "nullable": c.nullable}
        for key, value in [("key_seq", c.pk), ("unique", c.unique), ("references", c.ref),
                           ("reference_kept_by_application", c.logical and bool(c.ref)), ("code_list", c.code),
                           ("personal_data", c.pii), ("default", c.default), ("generated", c.generated),
                           ("note", c.note)]:
            if value:
                d[key] = value
        return d
    return json.dumps([{
        "database": t.database, "dialect": t.dialect, "schema": t.schema, "table": t.name, "en": t.en, "ko": t.ko,
        "about": t.about, "kind": t.kind, "rows_sf1": t.rows, "scale": t.scale,
        **({"partition": {"column": t.part[0], "first_month": t.part[1], "last_month": t.part[2]}} if t.part else {}),
        "columns": [col(c) for c in t.columns]} for t in TABLES], ensure_ascii=False, indent=1) + "\n"


def codes_json():
    return json.dumps({g: {"en": en, "ko": ko, "codes": [{"code": v, "en": e, "ko": k} for v, e, k in codes]}
                       for g, (en, ko, codes) in CODES.items()}, ensure_ascii=False, indent=1) + "\n"


SCHEMAS = {
    "LFREF": ("Reference and operations", "기준정보·운영"), "LFPTY": ("Parties", "고객"),
    "LFPRD": ("Products, rates and funds", "상품·요율·펀드"), "LFAGY": ("Distribution", "판매조직"),
    "LFCOM": ("Commission", "수수료"), "LFNB": ("New business and underwriting", "청약·인수심사"),
    "LFPOL": ("Policies and servicing", "계약·보전"), "LFBIL": ("Billing", "수납"), "LFCLM": ("Claims", "보험금"),
    "LFRI": ("Reinsurance", "재보험"), "LFACC": ("Finance and valuation", "회계·계리"),
    "LFSVC": ("Customer service", "고객서비스"), "LFAUD": ("Audit and data protection", "감사·개인정보"),
    "LFDIG": ("Portal and app", "디지털채널"),
}


def data_dictionary():
    out = ["# Kestrelmoor Life DAC: data dictionary", "",
           "Written by `tools/life_model.py` from `life/model`. Every table of the administration system (KMLIF01, "
           "Db2) and the portal (KMLDG01, PostgreSQL), each column in English and Korean, its key, what it refers "
           "to, its code list and whether it holds personal data. Rows are at scale factor 1 "
           "([scale.md](scale.md)). A reference in *italics* is kept by the application, not declared.", "",
           f"{len(TABLES)} tables, {sum(len(t.columns) for t in TABLES)} columns, "
           f"{sum(1 for t in TABLES for c in t.columns if c.ref)} references, {len(CODES)} code lists.", "",
           "| Database | Schema | What | 한글 | Tables | Rows at SF 1 |", "|---|---|---|---|---:|---:|"]
    for schema, (en, ko) in SCHEMAS.items():
        ts = [t for t in TABLES if t.schema == schema]
        out.append(f"| {ts[0].database} | [`{schema}`](#{schema.lower()}) | {en} | {ko} | {len(ts)} | "
                   f"{sum(t.rows for t in ts):,} |")
    for schema, (en, ko) in SCHEMAS.items():
        out += ["", f"## {schema}", "", f"{en} ({ko}).", ""]
        for t in (t for t in TABLES if t.schema == schema):
            out += [f"### `{t.schema}.{t.name}`: {t.en} ({t.ko})", "", t.about + ".", "",
                    f"{t.kind.capitalize()}; {t.rows:,} rows at SF 1" + (" (fixed)" if t.scale == "fixed" else "")
                    + (f"; partitioned by month on `{t.part[0]}`, {t.part[1]} to {t.part[2]}" if t.part else "")
                    + ".", "",
                    "| Column | 한글 | Type | Null | Key | Refers to | Codes | Personal | Note |",
                    "|---|---|---|---|---|---|---|---|---|"]
            for c in t.columns:
                key = ("PK" if c.pk else "") + (" UQ" if c.unique else "")
                ref = (f"*`{c.ref}`*" if c.logical else f"`{c.ref}`") if c.ref else ""
                note = c.note + (f" Generated: `{c.generated}`." if c.generated else "") + \
                    (f" Default {c.default}." if c.default else "")
                out.append(f"| `{c.name}` | {c.ko} | {c.type} | {'' if c.nullable else 'no'} | {key.strip()} | "
                           f"{ref} | {f'[{c.code}](#code-{c.code.lower()})' if c.code else ''} | {c.pii} | "
                           f"{note.strip()} |")
            out.append("")
    out += ["## Code lists", ""]
    for group, (en, ko, codes) in CODES.items():
        out += [f"### <a id=\"code-{group.lower()}\"></a>{group}: {en} ({ko})", "",
                ", ".join(f"`{v}` {e} ({k})" for v, e, k in codes), ""]
    return "\n".join(out).rstrip() + "\n"


WIDTH = {"BIGINT": 8, "INTEGER": 4, "SMALLINT": 2, "DATE": 4, "TIMESTAMP": 10, "TIMESTAMPTZ": 8, "BOOLEAN": 1,
         "JSONB": 400, "INET": 7}


def row_bytes(t):
    total = 24
    for c in t.columns:
        kind, length, _ = type_parts(c.type)
        if kind in WIDTH:
            total += WIDTH[kind]
        elif kind == "CHAR":
            total += length
        elif kind == "VARCHAR":
            total += 2 + min(length, max(4, round(length * 0.3)))
        else:
            total += length // 2 + 1
    return total


def rows_at(t, sf):
    return t.rows if t.scale == "fixed" else max(1, round(t.rows * sf))


def size(n):
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024 or unit == "TB":
            return f"{n:,.0f} {unit}" if unit == "B" else f"{n:,.1f} {unit}"
        n /= 1024


def scale_md():
    head = " | ".join(f"SF {sf:g}" for sf in SCALES)
    out = ["# Kestrelmoor Life DAC: rows and size by scale factor", "",
           "Written by `tools/life_model.py`. A table of kind `fixed` (reference data, the calendar, collection "
           "runs) has the same rows at every scale; every other table grows with the scale factor (docs/adr/0010). "
           "Sizes are an estimate from the declared types (a varchar three tenths full, indexes a third more), "
           "not a measurement.", "",
           f"| | {head} |", "|---|" + "---:|" * len(SCALES)]
    out.append("| Rows | " + " | ".join(f"{sum(rows_at(t, sf) for t in TABLES):,}" for sf in SCALES) + " |")
    out.append("| Size | " + " | ".join(size(sum(rows_at(t, sf) * row_bytes(t) for t in TABLES) * 4 / 3)
                                       for sf in SCALES) + " |")
    out += ["", "## By table, largest first", "", f"| Table | 한글 | Kind | Partitioned | {head} | Size at SF 1 |",
            "|---|---|---|---|" + "---:|" * (len(SCALES) + 1)]
    for t in sorted(TABLES, key=lambda t: -t.rows * row_bytes(t)):
        out.append(f"| `{t.schema}.{t.name}` | {t.ko} | {t.kind if t.scale == 'sf' else 'fixed'} | "
                   f"{t.part[0] + ', ' + t.part[1] + ' to ' + t.part[2] if t.part else ''} | "
                   + " | ".join(f"{rows_at(t, sf):,}" for sf in SCALES)
                   + f" | {size(t.rows * row_bytes(t) * 4 / 3)} |")
    return "\n".join(out) + "\n"


FILES = {
    "tables.json": tables_json, "codes.json": codes_json, "ddl-db2-kmlif01.sql": ddl_db2,
    "ddl-postgresql-kmldg01.sql": ddl_postgresql, "ddl-spark-bronze.sql": ddl_spark,
    "rows-db2-codes.sql": rows_codes, "schema.csv": schema_csv, "sensitive.csv": sensitive_csv,
    "data-dictionary.md": data_dictionary, "scale.md": scale_md,
}


def main():
    problems = check()
    stale = []
    if not problems:
        for name, write in FILES.items():
            text = write()
            path = OUT / name
            if "--check" in sys.argv:
                if not path.is_file() or path.read_text(encoding="utf-8") != text:
                    stale.append(f"life/out/{name}: differs from what tools/life_model.py writes")
            else:
                OUT.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
    for p in problems + stale:
        print("life:", p, file=sys.stderr)
    if problems or stale:
        print(f"life: {len(problems) + len(stale)} problem(s)")
        return 1
    print(f"life: {len(TABLES)} tables, {sum(len(t.columns) for t in TABLES)} columns, {len(CODES)} code lists "
          f"({CODE_GROUPS} codes); {sum(t.rows for t in TABLES):,} rows at SF 1; "
          + ("life/out as written" if "--check" in sys.argv else "life/out written"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
