"""The generator's machinery: one random stream a table (seeded from the seed and the table's name, so a table's rows
do not change when another table's do), values made to fit each column's declared type, key pools for references,
and the writer, which checks every row against the model before it is written (types, lengths, not null, unique
keys, references) and fails on the first that does not hold.
"""

import csv
import random
import re
import zlib
from datetime import date, datetime, timedelta
from decimal import ROUND_HALF_EVEN, Decimal

BUS_DATE = date(2026, 11, 30)      # the business date: closed
NEXT_DAY = date(2026, 12, 1)       # the next business day: open
FIRST_DAY = date(2005, 1, 1)       # the company's first day


def stream(seed, name):
    return random.Random((seed << 32) ^ zlib.crc32(name.encode()))


def type_parts(typ):
    m = re.fullmatch(r"(\w+)(?:\((\d+)(?:,(\d+))?\))?", typ.replace(" ", ""))
    return m.group(1).upper(), int(m.group(2) or 0), int(m.group(3) or 0)


def day(rng, start, end):
    """A day from start to end, both included."""
    span = (end - start).days
    return start + timedelta(days=rng.randint(0, max(0, span)))


def moment(rng, d, start_hour=8, end_hour=19):
    return datetime(d.year, d.month, d.day, rng.randint(start_hour, end_hour - 1), rng.randint(0, 59),
                    rng.randint(0, 59))


def add_months(d, n):
    m = d.month - 1 + n
    y = d.year + m // 12
    m = m % 12 + 1
    last = [31, 29 if y % 4 == 0 and (y % 100 or y % 400 == 0) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return date(y, m, min(d.day, last))


def month_end(d):
    return add_months(date(d.year, d.month, 1), 1) - timedelta(days=1)


def money(x, scale=2):
    return Decimal(x).quantize(Decimal(1).scaleb(-scale), rounding=ROUND_HALF_EVEN)


class Model:
    """The model's tables, by key, with their columns' parsed types."""

    def __init__(self, tables):
        self.tables = {t.key.upper(): t for t in tables}
        self.order = [t.key.upper() for t in tables]

    def t(self, key):
        return self.tables[key.upper()]


class Writer:
    """Writes a table's rows as CSV (a header, then a row a line; a null empty) and checks each against the model."""

    def __init__(self, model, out, pools, codes):
        self.model = model
        self.codes = {group: {v for v, _, _ in values} for group, (_, _, values) in codes.items()}
        self.out = out
        self.pools = pools          # "SCHEMA.TABLE.COLUMN" -> list of values, for the columns referred to
        self.wanted = set()         # the columns some reference points at
        for t in model.tables.values():
            for c in t.columns:
                if c.ref:
                    self.wanted.add(c.ref.upper())
        self.counts = {}
        self.sets = {}

    def table(self, key, rows):
        t = self.model.t(key)
        columns = [c for c in t.columns if not c.generated]   # a generated column is the database's to fill
        names = [c.name for c in columns]
        keyed = [i for i, c in enumerate(columns) if c.pk]
        unique = [i for i, c in enumerate(columns) if c.unique]
        seen_pk, seen_uq = set(), {i: set() for i in unique}
        refs = [(i, c) for i, c in enumerate(columns) if c.ref]
        coded = [(i, c, self.codes[c.code]) for i, c in enumerate(columns) if c.code]
        keep = {i: self.pools.setdefault(f"{t.key}.{c.name}".upper(), [])
                for i, c in enumerate(columns) if f"{t.key}.{c.name}".upper() in self.wanted}
        ref_sets = {}
        own = f"{t.key}.".upper()
        later = [(i, c) for i, c in refs if c.ref.upper().startswith(own)]   # the table's own: checked at its end
        refs = [(i, c) for i, c in refs if not c.ref.upper().startswith(own)]
        held = {i: [] for i, _ in later}
        for i, c in refs:
            target = c.ref.upper()
            if target not in self.sets:
                self.sets[target] = set(self.pools.get(target, []))
            ref_sets[i] = self.sets[target]
        path = self.out / t.database / f"{t.schema}.{t.name}.csv"
        path.parent.mkdir(parents=True, exist_ok=True)
        n = 0
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(names)
            for row in rows:
                if isinstance(row, dict):
                    missing = set(names) - set(row)
                    if missing:
                        raise ValueError(f"{t.key}: no value for {sorted(missing)}")
                    row = [row[name] for name in names]
                if len(row) != len(names):
                    raise ValueError(f"{t.key}: {len(row)} values for {len(names)} columns ({', '.join(names)})")
                cells = [self.cell(t, c, v) for c, v in zip(columns, row)]
                pk = tuple(row[i] for i in keyed)
                if pk in seen_pk:
                    raise ValueError(f"{t.key}: key {pk} twice")
                seen_pk.add(pk)
                for i in unique:
                    if row[i] is not None:
                        if row[i] in seen_uq[i]:
                            raise ValueError(f"{t.key}.{names[i]}: {row[i]!r} twice")
                        seen_uq[i].add(row[i])
                for i, c, allowed in coded:
                    if row[i] is not None and row[i] not in allowed:
                        raise ValueError(f"{t.key}.{c.name}: {row[i]!r} is not a code of {c.code}")
                for i, c in refs:
                    if row[i] is not None and row[i] not in ref_sets[i]:
                        raise ValueError(f"{t.key}.{c.name}: {row[i]!r} is not in {c.ref}")
                for i, _ in later:
                    if row[i] is not None:
                        held[i].append(row[i])
                for i, pool in keep.items():
                    if row[i] is not None:
                        pool.append(row[i])
                w.writerow(cells)
                n += 1
        for i, c in later:
            have = set(self.pools.get(c.ref.upper(), []))
            stray = [v for v in held[i] if v not in have]
            if stray:
                raise ValueError(f"{t.key}.{c.name}: {stray[0]!r} is not in {c.ref}")
        for i in keep:
            self.sets.pop(f"{t.key}.{names[i]}".upper(), None)
        self.counts[t.key] = n
        return n

    @staticmethod
    def cell(t, c, v):
        where = f"{t.key}.{c.name}"
        if v is None:
            if not c.nullable:
                raise ValueError(f"{where}: null in a column that may not be")
            return ""
        if c.generated:
            raise ValueError(f"{where}: a generated column is given no value")
        kind, length, scale = type_parts(c.type)
        if kind in ("CHAR", "VARCHAR"):
            s = str(v)
            if len(s) > length:
                raise ValueError(f"{where}: {s!r} is longer than {c.type}")
            return s
        if kind in ("BIGINT", "INTEGER", "SMALLINT"):
            if not isinstance(v, int) or isinstance(v, bool):
                raise ValueError(f"{where}: {v!r} is no integer")
            top = {"BIGINT": 2 ** 63, "INTEGER": 2 ** 31, "SMALLINT": 2 ** 15}[kind]
            if not -top <= v < top:
                raise ValueError(f"{where}: {v} out of {kind}")
            return str(v)
        if kind in ("DECIMAL", "NUMERIC"):
            d = v if isinstance(v, Decimal) else Decimal(str(v))
            d = d.quantize(Decimal(1).scaleb(-scale), rounding=ROUND_HALF_EVEN)
            if len(d.as_tuple().digits) - (-d.as_tuple().exponent) > length - scale and abs(d) >= 1:
                raise ValueError(f"{where}: {d} does not fit {c.type}")
            return str(d)
        if kind == "DATE":
            if not isinstance(v, date) or isinstance(v, datetime):
                raise ValueError(f"{where}: {v!r} is no date")
            return v.isoformat()
        if kind in ("TIMESTAMP", "TIMESTAMPTZ"):
            if not isinstance(v, datetime):
                raise ValueError(f"{where}: {v!r} is no timestamp")
            return v.strftime("%Y-%m-%d %H:%M:%S") + ("+00" if kind == "TIMESTAMPTZ" else "")
        if kind == "BOOLEAN":
            if not isinstance(v, bool):
                raise ValueError(f"{where}: {v!r} is no boolean")
            return "true" if v else "false"
        if kind in ("JSONB", "INET"):
            return str(v)
        raise ValueError(f"{where}: no writer for {c.type}")
