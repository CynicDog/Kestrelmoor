"""The shape of a table and a column in the life model, and how a column's flags are read."""

import re
from dataclasses import dataclass, field

FLAG = re.compile(r"\s*(pk|nn|uq|ref=\S+|lref=\S+|code=\S+|pii=\S+|def=(?:'[^']*'|CURRENT TIMESTAMP|\S+)|gen=.+)")
PII = {"personal", "special", "id", "bank", "secret"}


@dataclass
class Column:
    name: str
    type: str
    en: str
    ko: str
    note: str = ""
    pk: int = 0           # key sequence, 0 when not in the primary key
    nullable: bool = True
    unique: bool = False
    ref: str = ""         # SCHEMA.TABLE.COLUMN
    logical: bool = False  # a reference the application keeps, not declared
    code: str = ""
    pii: str = ""
    default: str = ""
    generated: str = ""


@dataclass
class Table:
    schema: str
    name: str
    en: str
    ko: str
    about: str
    kind: str
    rows: int
    columns: list = field(default_factory=list)
    part: tuple = ()      # (column, first month YYYY-MM, last month YYYY-MM)
    scale: str = "sf"
    database: str = ""
    dialect: str = ""

    @property
    def key(self):
        return f"{self.schema}.{self.name}"

    def column(self, name):
        return next((c for c in self.columns if c.name == name), None)


def column(spec):
    name, typ, en, ko, *rest = spec
    flags = rest[0] if rest else ""
    note = rest[1] if len(rest) > 1 else ""
    c = Column(name, typ, en, ko, note)
    pos = 0
    while pos < len(flags):
        m = FLAG.match(flags, pos)
        if not m:
            raise ValueError(f"{name}: cannot read the flags {flags[pos:]!r}")
        word = m.group(1)
        pos = m.end()
        if word == "pk":
            c.pk = -1
            c.nullable = False
        elif word == "nn":
            c.nullable = False
        elif word == "uq":
            c.unique = True
        elif word.startswith(("ref=", "lref=")):
            c.ref = word.split("=", 1)[1]
            c.logical = word.startswith("lref=")
        elif word.startswith("code="):
            c.code = word[5:]
        elif word.startswith("pii="):
            c.pii = word[4:]
            if c.pii not in PII:
                raise ValueError(f"{name}: unknown personal data class {c.pii}")
        elif word.startswith("def="):
            c.default = word[4:]
        elif word.startswith("gen="):
            c.generated = word[4:]
    return c


def T(schema, name, en, ko, about, kind, rows, columns, part=(), scale="sf"):
    cols = [column(spec) for spec in columns]
    seq = 0
    for c in cols:
        if c.pk:
            seq += 1
            c.pk = seq
    return Table(schema, name, en, ko, about, kind, rows, cols, part, scale)
