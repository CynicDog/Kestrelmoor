"""Kestrelmoor Life DAC's rows, table by table, in the model's order (docs/adr/0010). Each table draws from its own
random stream; the business tables follow one simulation: parties apply, applications are underwritten, policies
are issued and lived month by month (premiums collected, returned, lapsed, reinstated, claimed, surrendered,
matured) up to the business date, 30 November 2026.
"""

import hashlib
import json
from datetime import date, datetime, timedelta
from decimal import Decimal

import reference as R
from business_days import Calendar
from engine import BUS_DATE, FIRST_DAY, NEXT_DAY, add_months, day, moment, money, month_end, stream

LAST_DAY = date(2026, 12, 31)
WINDOW = {  # the first day each history table keeps (docs/adr/0010)
    "PREM_INST": date(2024, 1, 1), "COMM_LEDGER": date(2024, 1, 1), "CESS_SETTLEMENT": date(2024, 1, 1),
    "JOURNAL": date(2024, 1, 1), "ANNUITY_PMT": date(2024, 1, 1), "CONTACT_LOG": date(2024, 1, 1),
    "AUDIT_LOG": date(2024, 1, 1), "PII_ACCESS_LOG": date(2024, 1, 1), "login_event": date(2024, 1, 1),
    "UNIT_TXN": date(2023, 1, 1), "PTY_CHG_HIST": date(2019, 1, 1), "POL_STAT_HIST": date(2019, 1, 1),
    "POL_ALTERATION": date(2019, 1, 1), "LOAN_TXN": date(2019, 1, 1), "DOC_ISSUE": date(2019, 1, 1),
    "CLM_PAYMENT": date(2019, 1, 1), "VAL_SNAPSHOT": date(2025, 12, 1),
}
D = lambda s: date.fromisoformat(s) if s else None  # noqa: E731
FREQ_MONTHS = {"MO": 1, "QT": 3, "HY": 6, "AN": 12}
BIND_LIMIT = 1_500_000   # the lowest automatic binding limit of the life treaties (LFRI.TREATY)


class World:
    def __init__(self, sf, seed, rows_at):
        self.sf, self.seed, self.rows_at = sf, seed, rows_at
        self.cal = Calendar(FIRST_DAY, date(LAST_DAY.year + 1, 12, 31))   # a year past the table's, for timelines
        self.facts = {}
        self.planted = {}   # rows made to break a timeline on purpose (docs/adr/0010, invariant 9), by table

    def rng(self, name):
        return stream(self.seed, name)

    def n(self, key):
        return self.rows_at(key)

    # ------------------------------------------------------------------ LFREF
    def code_grp(self, codes):
        for g, (en, ko, _) in codes.items():
            yield [g, en, ko, "Y"]

    def code(self, codes):
        for g, (_, _, values) in codes.items():
            for i, (v, en, ko) in enumerate(values):
                yield [g, v, en, ko, i + 1, "Y"]

    def county(self):
        for code, name, province, nuts in R.COUNTIES:
            yield [code, name, province, nuts]

    def staff_user(self):
        r = self.rng("STAFF_USER")
        n = max(12, self.n("LFREF.STAFF_USER"))
        roles = ["UW"] * 12 + ["CA"] * 14 + ["CS"] * 30 + ["PA"] * 18 + ["FN"] * 8 + ["AC"] * 5 + ["CO"] * 4 + \
            ["SS"] * 7 + ["AD"] * 2
        depts = {"UW": "Underwriting", "CA": "Claims", "CS": "Customer Service", "PA": "Policy Administration",
                 "FN": "Finance", "AC": "Actuarial", "CO": "Compliance", "SS": "Sales Support", "AD": "IT"}
        self.users, self.users_by_role = [], {}
        for i in range(n):
            role = roles[i % len(roles)] if i >= 9 else list(depts)[i]
            uid = f"L{i + 1:05d}"
            g = r.random() < 0.5
            name = f"{r.choice(R.GIVEN_F if g else R.GIVEN_M)} {r.choice(R.FAMILY)}"
            stat = "LF" if r.random() < 0.06 else "LV" if r.random() < 0.03 else "AC"
            self.users.append(uid)
            self.users_by_role.setdefault(role, []).append(uid)
            yield [uid, name, depts[role], role, None,
                   f"{name.split()[0].lower()}.{uid.lower()}@kestrelmoor.example".replace("á", "a").replace("é", "e")
                   .replace("í", "i").replace("ó", "o").replace("ú", "u").replace(" ", ""),
                   stat, moment(r, day(r, date(2026, 10, 1), BUS_DATE)) if stat == "AC" else None,
                   datetime(2005, 1, 3) + timedelta(days=r.randint(0, 7000))]

    def user(self, r, role=None):
        pool = self.users_by_role.get(role) or self.users
        return r.choice(pool)

    def user_cred(self):
        r = self.rng("USER_CRED")
        for uid in self.users:
            salt = hashlib.sha256(f"{self.seed}{uid}".encode()).hexdigest()[:22]
            yield [uid, f"$argon2id$v=19$m=65536,t=3,p=4${salt}${hashlib.sha256(uid.encode()).hexdigest()[:43]}",
                   r.choice([0, 0, 0, 1, 2]), None, moment(r, day(r, date(2025, 6, 1), BUS_DATE))]

    def bus_day(self):
        r = self.rng("BUS_DAY")
        for d in self.cal.days:
            if d > LAST_DAY:
                break
            business = self.cal.is_business(d)
            hol = self.cal.holidays.get(d)
            stat = None
            if business and d <= BUS_DATE:
                stat = "CL"
            elif d == NEXT_DAY:
                stat = "OP"
            opened = datetime(d.year, d.month, d.day, 6, 30) if stat else None
            closed = datetime(d.year, d.month, d.day, 21, r.randint(0, 59)) if stat == "CL" else None
            yield [d, "Y" if hol else "N", hol, "N" if d not in self.cal.target_set else "Y", stat, opened, closed,
                   self.user(r, "SS") if stat == "CL" else None]

    def bus_parm(self):
        for code, name, value, unit, start, end, source in R.PARAMETERS:
            yield [code, D(start), D(end), name, money(value, 4), unit, source]

    def batch_run(self):
        r = self.rng("BATCH_RUN")
        jobs = ["COLLECTION_FILE", "RETURNS_POSTING", "LAPSE_CHECK", "UNIT_PRICING", "COMMISSION_CALC",
                "GL_INTERFACE", "DOC_PRINT", "REINSURANCE_BORDEREAU"]
        days = [d for d in self.cal.business if date(2011, 6, 1) <= d <= BUS_DATE]
        rid = 0
        for d in days:
            for job in jobs:
                rid += 1
                start = datetime(d.year, d.month, d.day, 19, 0) + timedelta(minutes=jobs.index(job) * 25 + r.randint(0, 9))
                failed = r.random() < 0.004
                yield [rid, job, d, start, start + timedelta(minutes=r.randint(2, 40)), "FL" if failed else "OK",
                       r.randint(100, 50_000) * max(1, int(self.sf * 10)) if not failed else None,
                       "SQL0911N The current transaction has been rolled back because of a deadlock or timeout."
                       if failed else None]

    # ------------------------------------------------------------------ LFPRD
    def product(self):
        self.products = {}
        for i, (code, name, fam, start, end, _) in enumerate(R.PRODUCTS, 1):
            basis, profit, lob, model, group, renew, levy, ages, terms, _, _ = R.FAMILIES[fam]
            if fam == "EN":
                profit = "WP"
            self.products[i] = dict(id=i, code=code, family=fam, start=D(start), end=D(end), ages=ages, terms=terms)
            yield [i, code, name, fam, basis, profit, lob, model, group, renew, levy, D(start), D(end),
                   "CL" if end else "SL", "EUR", ages[0], ages[1], 99 if terms == (None,) else min(ages[1] + max(t or 0 for t in terms), 85),
                   f"{name}: a {R.FAMILIES[fam][0]} product of the {fam} family.", datetime.combine(D(start), datetime.min.time())]

    def prod_ver(self):
        self.versions = {}
        vid = 0
        for pid, p in self.products.items():
            later = [D(x) for x in R.PRODUCTS[pid - 1][5]]
            starts = [p["start"]] + [x for x in later if x > p["start"] and (p["end"] is None or x <= p["end"])]
            for k, s in enumerate(starts):
                vid += 1
                e = starts[k + 1] - timedelta(days=1) if k + 1 < len(starts) else p["end"]
                unisex = s >= date(2012, 12, 21)
                self.versions[vid] = dict(id=vid, product=pid, start=s, end=e, unisex=unisex, no=k + 1)
                yield [vid, pid, k + 1, f"{p['code']} v{k + 1}", s, e, "Y" if unisex else "N",
                       money(0.035 - 0.002 * min(k, 5), 4), money(0.18 + 0.01 * k, 4), money(4 + k * 0.5),
                       "AC" if e is None or e >= BUS_DATE else "CL"]

    def version_at(self, pid, d):
        best = None
        for v in self.versions.values():
            if v["product"] == pid and v["start"] <= d and (v["end"] is None or d <= v["end"]):
                best = v
        return best

    def benefit(self):
        self.benefits = {}
        for i, (code, name, role, typ, basis, defer, surv, fams) in enumerate(R.BENEFITS, 1):
            self.benefits[code] = dict(id=i, code=code, role=role, typ=typ, families=fams.split())
            yield [i, code, name, role, typ, basis, defer, surv, None if typ != "IP" else 360,
                   "Y" if typ in ("DT", "SI", "IP") else "N", "Y" if code == "LIFE" else "N", name + "."]

    def prod_ben(self):
        self.ver_bens = {}
        for vid, v in self.versions.items():
            fam = self.products[v["product"]]["family"]
            codes = [c for c in R.BASIC[fam]] + [b["code"] for b in self.benefits.values()
                                                  if b["role"] == "RD" and fam in b["families"]]
            if self.products[v["product"]]["code"] == "SICH01":
                codes = ["SIC_CHILD"]
            self.ver_bens[vid] = codes
            for k, code in enumerate(codes):
                b = self.benefits[code]
                lo, hi = (R.FAMILIES[fam][10] or (None, None))
                yield [vid, b["id"], "Y" if b["role"] == "BS" else "N", money(lo) if lo else None,
                       money(hi * 3) if hi else None, money(hi / 4) if hi else None,
                       money(100) if code in ("SIC_ACC", "SIC_ADD", "TI") else None,
                       R.FAMILIES[fam][7][0], R.FAMILIES[fam][7][1], k + 1]

    @staticmethod
    def rate_per_unit(ver, ben_typ, gender, smoker, age, term, occ):
        """Monthly premium per 1,000 EUR (per 100 EUR of monthly benefit for income): the pricing basis the rate
        table and every policy's premium are made from."""
        base = {"DT": 0.028, "SI": 0.065, "PS": 0.012, "CB": 0.004, "IP": 0.9, "HC": 2.2, "TI": 0.004,
                "WP": 0.0, "AD": 0.006, "MT": 0.0, "AN": 0.0, "UV": 0.0}.get(ben_typ, 0.02)
        g = {"M": 1.15, "F": 0.85, "U": 1.0}[gender]
        s = 1.85 if smoker == "Y" else 1.0
        t = 1 + (term or 30) / 100
        o = {"1": 1.0, "2": 1.2, "3": 1.6, "4": 2.3}.get(occ or "1", 1.0) if ben_typ == "IP" else 1.0
        v = 1 - 0.015 * min(ver["no"] - 1, 4)
        return base * g * s * t * o * v * (1.083 ** (age - 30))

    def prem_rate(self):
        rid = 0
        for vid, v in self.versions.items():
            fam = self.products[v["product"]]["family"]
            if fam not in ("TA", "MP", "WL", "SI", "IP", "HC"):
                continue
            genders = ["U"] if v["unisex"] else ["M", "F"]
            terms = R.FAMILIES[fam][8]
            ages = range(R.FAMILIES[fam][7][0], R.FAMILIES[fam][7][1] + 1)
            for code in R.BASIC[fam][:1 if fam != "IP" else 5]:
                b = self.benefits[code]
                occs = ["1", "2", "3", "4"] if fam == "IP" else [None]
                for g in genders:
                    for smoker in ("N", "Y"):
                        for age in ages:
                            for term in terms:
                                for occ in occs:
                                    rid += 1
                                    rate = self.rate_per_unit(v, b["typ"], g, smoker, age, term, occ)
                                    yield [rid, vid, b["id"], g, smoker, age, term, term, occ, money(rate, 5)]

    def risk_table(self):
        self.risk_tables = [("MT05S", "Assured lives mortality, select", "MT", 2, 2005), ("MT05U", "Assured lives mortality, ultimate", "MT", 0, 2005),
                            ("MT13S", "Assured lives mortality, select", "MT", 2, 2013), ("MT13U", "Assured lives mortality, ultimate", "MT", 0, 2013),
                            ("MT21S", "Assured lives mortality, select", "MT", 2, 2021), ("MT21U", "Assured lives mortality, ultimate", "MT", 0, 2021),
                            ("SI10", "Specified illness incidence", "SI", 0, 2010), ("SI20", "Specified illness incidence", "SI", 0, 2020),
                            ("IP10", "Income protection inception", "IP", 0, 2010), ("IP20", "Income protection inception", "IP", 0, 2020),
                            ("IR15", "Income protection recovery", "IR", 0, 2015), ("IR22", "Income protection recovery", "IR", 0, 2022),
                            ("LG12", "Annuitant longevity", "LG", 0, 2012), ("LG23", "Annuitant longevity", "LG", 0, 2023)]
        for code, name, typ, sel, yr in self.risk_tables:
            yield [code, f"{name} {yr}", typ, sel, yr, "Company experience, smoothed; invented"]

    def risk_rate(self):
        for code, _, typ, sel, yr in self.risk_tables:
            genders = ["U"] if yr >= 2013 else ["M", "F"]
            lo, hi = (55, 110) if typ == "LG" else (18, 90)
            for age in range(lo, hi + 1):
                for g in genders:
                    for smoker in ("N", "Y"):
                        for dur in range(0, sel + 1):
                            q = 0.0004 * (1.095 ** (age - 30)) * {"M": 1.2, "F": 0.8, "U": 1}[g] * (1.8 if smoker == "Y" else 1)
                            q *= {"MT": 1, "SI": 1.6, "IP": 3.5, "IR": 400, "LG": 0.9}[typ] * (0.7 + 0.15 * dur if sel else 1)
                            yield [code, age, g, smoker, dur, money(min(q, 0.99), 8)]

    def uw_rule(self):
        rules = [("AG", "Entry age within the product's limits", "DC"), ("SA", "Sum assured above the non-medical limit", "EV"),
                 ("BM", "BMI above 32", "RF"), ("BM", "BMI above 40", "DC"), ("OC", "Occupation class 4", "RF"),
                 ("DQ", "Yes to a heart question", "RF"), ("DQ", "Yes to a cancer question", "RF"),
                 ("DQ", "Yes to a diabetes question", "RF"), ("DQ", "Waiting for a test", "RF"),
                 ("SM", "Nicotine in the last 12 months", "AC"), ("AC", "Under 2 units of alcohol a day", "AC"),
                 ("RI", "Sum assured above the automatic binding limit", "RF"), ("FN", "Cover above 25 times income", "EV")]
        rid = 0
        for k in range(44):
            typ, name, out = rules[k % len(rules)]
            rid += 1
            prod = None if k < len(rules) else (k % 34) + 1
            yield [rid, f"R{rid:03d}", name + ("" if prod is None else f" ({R.PRODUCTS[prod - 1][0]})"), prod, None, typ,
                   json.dumps({"rule": typ, "threshold": 32 if typ == "BM" else None}), out, k + 1, "Y",
                   date(2005, 3, 1) if k < 20 else date(2016, 1, 1), None]

    def sv_factor(self):
        for vid, v in self.versions.items():
            fam = self.products[v["product"]]["family"]
            if fam not in ("EN", "WL"):
                continue
            for term in ((10, 15, 20, 25) if fam == "EN" else (99,)):
                for pay in ((term,) if fam == "EN" else (10, 20, 99)):
                    for yr in range(1, min(term, 60) + 1):
                        rsv = 1000 * (yr / term) ** 1.15 if fam == "EN" else 12 * yr ** 1.08
                        yield [vid, term, pay, yr, money(rsv, 4), money(max(0, rsv * (0.65 + 0.3 * min(yr / 10, 1)) - (30 if yr < 3 else 0)), 4)]

    def bonus_rate(self):
        for vid, v in self.versions.items():
            if self.products[v["product"]]["family"] != "EN":
                continue
            for yr in range(v["start"].year, 2026):
                rv = max(0.005, 0.03 - 0.0012 * (yr - 2005))
                yield [vid, yr, money(rv, 4), money(0.08 + 0.01 * ((yr * 7) % 5), 4), date(yr + 1, 3, 31)]

    def fund(self):
        for code, name, typ, sri, amc, start, end in R.FUNDS:
            yield [code, name, typ, sri, money(amc, 3), D(start), D(end)]

    def fund_price(self):
        self.prices = {}
        for code, _, typ, _, _, start, end in R.FUNDS:
            r = self.rng("FUND_PRICE." + code)
            mu, sigma = R.FUND_DRIFT[typ]
            price = 1.0
            series = {}
            for d in self.cal.target:
                if d < D(start) or (end and d > D(end)) or d > BUS_DATE or not self.cal.is_business(d):
                    continue
                shock = 0.0
                if date(2008, 9, 15) <= d <= date(2009, 3, 9):
                    shock = -0.0025 * (sigma / 0.1)
                if date(2020, 2, 20) <= d <= date(2020, 3, 23):
                    shock = -0.006 * (sigma / 0.1)
                price *= 1 + mu / 252 + shock + r.gauss(0, sigma / 15.87)
                price = max(price, 0.05)
                suspended = typ == "PR" and code == "IPRO" and date(2020, 3, 18) <= d <= date(2020, 6, 30)
                series[d] = round(price, 6)
                yield [code, d, money(price, 6), "SU" if suspended else "PU"]
            self.prices[code] = series

    def price_on(self, fund, d):
        series = self.prices[fund]
        for k in range(10):
            p = series.get(d - timedelta(days=k))
            if p:
                return d - timedelta(days=k), p
        first = min(series)
        if d < first:
            return first, series[first]
        raise ValueError(f"{fund}: no price within ten days of {d}")

    def prod_doc(self):
        did = 0
        for vid, v in self.versions.items():
            p = self.products[v["product"]]
            kinds = ["PC", "KF", "TS"] + (["KD"] if p["family"] in ("SP", "PN", "EN") else []) + (["RP"] if p["family"] in ("SP", "PN") else [])
            for k in kinds:
                did += 1
                yield [did, vid, k, f"{R.PRODUCTS[v['product'] - 1][1]}: {k}", f"{p['code']}_v{v['no']}_{k}.pdf", v["start"], v["end"]]

    # ------------------------------------------------------------------ LFAGY, LFCOM
    def org_unit(self):
        self.org_units, self.branches = {}, {}
        rows = [(1, "HO0001", "Head Office", "HO", None, None, "DN")]
        divisions = [("DS", "Direct Sales"), ("BK", "Partnerships and Brokers"), ("DR", "Direct and Digital")]
        oid = 1
        for chnl, name in divisions:
            oid += 1
            div = oid
            rows.append((div, f"DV{div:04d}", name, "DV", 1, chnl, "DN"))
            for region, counties in (("East", ["DN", "KE", "MH", "WW", "LH"]), ("South", ["CO", "KY", "WD", "LK"]),
                                     ("West", ["G", "MO", "CE", "SO"]), ("Midlands and North", ["WH", "OY", "DL", "CN"])):
                oid += 1
                reg = oid
                rows.append((reg, f"RG{reg:04d}", f"{name}: {region}", "RG", div, chnl, counties[0]))
                for county in counties:
                    oid += 1
                    area = oid
                    rows.append((area, f"AR{area:04d}", f"{name}: {dict((c[0], c[1]) for c in R.COUNTIES)[county]}", "AR", reg, chnl, county))
                    for b in range(1 if chnl != "DS" else 2):
                        oid += 1
                        rows.append((oid, f"BR{oid:04d}", f"{dict((c[0], c[1]) for c in R.COUNTIES)[county]} {'team' if chnl != 'DS' else 'branch'} {b + 1}", "BR", area, chnl, county))
        r = self.rng("ORG_UNIT")
        for oid, code, name, lvl, parent, chnl, county in rows:
            opened = date(2005, 3, 1) if lvl != "BR" else day(r, date(2005, 3, 1), date(2018, 1, 1))
            closed = day(r, date(2015, 1, 1), date(2025, 6, 30)) if lvl == "BR" and r.random() < 0.08 else None
            self.org_units[oid] = dict(id=oid, level=lvl, channel=chnl, county=county, closed=closed)
            if lvl == "BR":
                self.branches.setdefault(chnl, []).append(oid)
            yield [oid, code, name, lvl, parent, chnl, county, opened, closed, "CL" if closed else "OP"]

    def intermediary(self):
        r = self.rng("INTERMEDIARY")
        n = max(19, self.n("LFAGY.INTERMEDIARY"))
        self.intermediaries = {}
        for i in range(1, n + 1):
            typ = "BK" if i == 1 else ("TA" if r.random() < 0.12 else "BF")
            name = "Kestrel Mercantile Bank plc" if typ == "BK" else f"{r.choice(R.FAMILY)} {r.choice(['Financial', 'Brokers', 'Insurance Brokers', 'Financial Planning', 'Wealth'])}{' Ltd' if r.random() < 0.6 else ''}"
            start = date(2010, 1, 1) if typ == "BK" else day(r, date(2005, 3, 1), date(2025, 6, 1))
            term = day(r, start + timedelta(days=400), BUS_DATE) if typ != "BK" and r.random() < 0.1 else None
            self.intermediaries[i] = dict(id=i, typ=typ, start=start, term=term)
            yield [i, f"I{i:05d}", name, typ, f"C{100000 + i * 37}", start, term,
                   "LV" if typ == "BK" else r.choice(["IN", "IN", "NI"]), "TM" if term else "AC"]

    def agent(self):
        r = self.rng("AGENT")
        n = max(42, self.n("LFAGY.AGENT"))
        self.agents = {}
        mix = [("EA", "DS"), ("TA", "TA"), ("BS", "BA"), ("BA", "BK"), ("TS", "DR")]
        weights = [22, 9, 24, 33, 9]
        bank_staff = [i for i, m in self.intermediaries.items() if m["typ"] == "BK"]
        brokers = [i for i, m in self.intermediaries.items() if m["typ"] == "BF"]
        tied = [i for i, m in self.intermediaries.items() if m["typ"] == "TA"] or brokers
        for i in range(1, n + 1):
            typ, chnl = r.choices(mix, weights)[0]
            intmed = {"BS": bank_staff[0], "BA": r.choice(brokers), "TA": r.choice(tied)}.get(typ)
            branches = self.branches["DS" if chnl in ("DS", "TA") else "BK" if chnl in ("BA", "BK") else "DR"]
            hire = day(r, date(2005, 3, 1), date(2026, 6, 1))
            term = day(r, hire + timedelta(days=200), BUS_DATE) if r.random() < 0.22 and hire < date(2025, 1, 1) else None
            qual = "SUP" if hire > date(2026, 1, 1) and r.random() < 0.6 else r.choice(["QFA", "QFA", "APA", "CFP"])
            self.agents[i] = dict(id=i, typ=typ, channel=chnl, intmed=intmed, branch=r.choice(branches), hire=hire, term=term)
            yield [i, f"A{i:06d}", f"{r.choice(R.GIVEN_M + R.GIVEN_F)} {r.choice(R.FAMILY)}", typ, intmed,
                   self.agents[i]["branch"], qual, None if qual == "SUP" else hire + timedelta(days=r.randint(-900, 200)),
                   hire, term, "TM" if term else "AC"]

    def agt_assign_hist(self):
        r = self.rng("AGT_ASSIGN_HIST")
        aid = 0
        for a in self.agents.values():
            moves = 1 + (r.random() < 0.45) + (r.random() < 0.15)
            start = a["hire"]
            for k in range(moves):
                aid += 1
                last = k == moves - 1
                end = (a["term"] if last else day(r, start + timedelta(days=90), min(BUS_DATE, start + timedelta(days=2500))))
                branch = a["branch"] if last else r.choice(self.branches["DS" if a["channel"] in ("DS", "TA") else "BK" if a["channel"] in ("BA", "BK") else "DR"])
                yield [aid, a["id"], branch, start, end, "JN" if k == 0 else r.choice(["TR", "PR", "RO"])]
                if end is None or end >= BUS_DATE:
                    break
                start = end + timedelta(days=1)

    def sales_target(self):
        r = self.rng("SALES_TARGET")
        tid = 0
        branches = [o for o in self.org_units.values() if o["level"] == "BR"]
        months = [date(2024, 1, 1)]
        while months[-1] < date(2026, 12, 1):
            months.append(add_months(months[-1], 1))
        cells = [(o, m) for o in branches for m in months if not (o["closed"] and m > o["closed"])]
        keep = min(1.0, self.n("LFAGY.SALES_TARGET") / max(1, len(cells)))
        for o, m in cells:
            if True:
                if r.random() > keep:
                    continue
                tid += 1
                nb = max(1, int(r.randint(8, 40) * max(self.sf * 10, 0.2)))
                yield [tid, o["id"], m, nb, money(nb * r.randint(900, 1600)), money(r.choice([85, 86, 87, 88]))]

    def comm_scale(self):
        sid = 0
        for pid, p in self.products.items():
            fam = p["family"]
            for chnl in ("DS", "TA", "BA", "BK", "DR", "CS"):
                if fam in ("GL", "GI") and chnl not in ("BK", "CS"):
                    continue
                for typ, frm, to, pct in (("IN", 1, 1, 0.0), ("RN", 2, 6, 3.0), ("TR", 1, None, 0.5)):
                    if typ == "TR" and fam not in ("SP", "PN"):
                        continue
                    if typ == "IN":
                        pct = {"TA": 110, "MP": 100, "WL": 90, "SI": 120, "IP": 130, "HC": 50, "SP": 4, "EN": 60,
                               "PN": 3, "AN": 1.5, "GL": 5, "GI": 5}[fam] * (0 if chnl in ("DS", "DR") else 1)
                    sid += 1
                    yield [sid, pid, chnl, typ, frm, to, money(pct, 4), 24 if typ == "IN" else None, p["start"], None]

    # ------------------------------------------------------------------ LFPTY
    def party(self):
        r = self.rng("PARTY")
        n = self.n("LFPTY.PARTY")
        self.parties = []
        for i in range(1, n + 1):
            org = r.random() < 0.02
            g = r.choice("MF") if not org else None
            if not org and r.random() < 0.003:
                g = "X"
            birth = None if org else day(r, date(1938, 1, 1), date(2006, 12, 31))
            occ = None if org else r.choice(R.ISCO)
            dead = (not org) and r.random() < 0.012
            p = dict(id=i, no=f"P{i:09d}", org=org, gender=g, birth=birth, occ=occ,
                     smoker="Y" if (not org and r.random() < 0.17) else "N", county=r.choices(list(R.COUNTY_WEIGHT), list(R.COUNTY_WEIGHT.values()))[0],
                     death=day(r, date(2008, 1, 1), BUS_DATE) if dead else None, vulnerable=r.random() < 0.04,
                     created=day(r, FIRST_DAY, date(2026, 11, 20)))
            self.parties.append(p)
            given = None if org else r.choice(R.GIVEN_F if g == "F" else R.GIVEN_M)
            family = None if org else r.choice(R.FAMILY)
            ppsn = f"{r.randint(1000000, 9999999)}{r.choice('ABCDEFGHJKLMNPQRSTVW')}{r.choice(['', 'A', 'W'])}"
            yield [i, p["no"], "O" if org else "P", None if org else r.choice({"M": ["MR"], "F": ["MS", "MRS"], "X": ["MX"]}[g] + (["DR"] if r.random() < 0.03 else [])),
                   given, family, f"{r.choice(R.ORG_WORDS)} {r.choice(R.ORG_KINDS)}" if org else None, birth,
                   g, None if org else hashlib.sha256(ppsn.encode()).hexdigest(), None if org else "*******" + ppsn[7:9].ljust(2, "A"),
                   "IE" if r.random() < 0.88 else r.choice(["GB", "PL", "LT", "FR", "DE", "IN", "BR", "NG", "US"]),
                   occ, None if org else R.OCC_CLASS.get(occ, "1"), None if org else p["smoker"],
                   None if org else r.choice(["SG", "MR", "MR", "MR", "CP", "SP", "DV", "WD"]),
                   None if org else r.choice("12345"), "Y" if p["vulnerable"] else "N",
                   "DC" if dead else ("CL" if r.random() < 0.02 else "AC"), p["death"], None, None,
                   "Y" if r.random() < 0.35 else "N", datetime.combine(p["created"], datetime.min.time()) + timedelta(hours=10),
                   datetime(2026, 1, 1) + timedelta(minutes=r.randint(0, 480_000))]

    def pty_addr(self):
        r = self.rng("PTY_ADDR")
        aid = 0
        for p in self.parties:
            for k in range(1 + (r.random() < 0.25) + (r.random() < 0.05)):
                aid += 1
                county = p["county"]
                eir = f"{R.ROUTING[county][:3]:<3} {r.choice('ACDEFHKNPRTVWXY')}{r.randint(0, 9)}{r.choice('ACDEFHKNPRTVWXY')}{r.randint(0, 9)}"
                start = p["created"] + timedelta(days=k * 900)
                end = start + timedelta(days=900) if k > 0 or r.random() < 0.0 else None
                yield [aid, p["id"], "HM" if k == 0 else r.choice(["CR", "WK", "HM"]), f"{r.randint(1, 140)} {r.choice(R.STREETS)}",
                       None if r.random() < 0.6 else f"{r.choice(R.ORG_WORDS)}town", r.choice(R.TOWNS.get(county, [dict((c[0], c[1]) for c in R.COUNTIES)[county] + " town"])),
                       county, eir[:8], "IE", "Y" if k == 0 else "N", min(start, BUS_DATE), None if k == 0 else (end if end and end < BUS_DATE else None),
                       datetime.combine(min(start, BUS_DATE), datetime.min.time())]

    def pty_contact(self):
        r = self.rng("PTY_CONTACT")
        cid = 0
        for p in self.parties:
            kinds = ["MB", "EM"] + (["HP"] if r.random() < 0.15 else [])
            for k in kinds:
                cid += 1
                val = f"+353 85 {r.randint(100, 999)} {r.randint(1000, 9999)}" if k in ("MB", "HP", "WP") else f"{p['no'].lower()}@mail.example"
                verified = r.random() < 0.7
                yield [cid, p["id"], k, val, "Y" if k in ("MB", "EM") else "N", "Y" if verified else "N",
                       moment(r, day(r, p["created"], BUS_DATE)) if verified else None,
                       datetime.combine(p["created"], datetime.min.time())]

    def pty_consent(self):
        r = self.rng("PTY_CONSENT")
        cid = 0
        for p in self.parties:
            for typ in ("HD", "TP", "ED", "MK") + (("RS",) if r.random() < 0.6 else ()):
                cid += 1
                given = r.random() < {"HD": 0.97, "TP": 0.9, "ED": 0.7, "MK": 0.35, "RS": 0.5}[typ]
                at = moment(r, p["created"])
                withdrawn = moment(r, day(r, p["created"], BUS_DATE)) if given and typ == "MK" and r.random() < 0.15 else None
                yield [cid, p["id"], typ, "Y" if given else "N", at, r.choice(["PA", "ES", "PH", "PT", "AP"]), None, withdrawn]

    def org_party(self):
        r = self.rng("ORG_PARTY")
        for p in self.parties:
            if p["org"]:
                yield [p["id"], f"{r.randint(100000, 799999)}", f"IE{r.randint(1000000, 9999999)}{r.choice('ABCDEFGHW')}",
                       r.choice(["62.01", "41.20", "47.73", "69.20", "86.23", "49.41", "10.71", "75.00"]), r.randint(5, 900),
                       day(r, date(1975, 1, 1), date(2022, 1, 1)), money(r.randint(300_000, 90_000_000))]

    def pty_relation(self):
        r = self.rng("PTY_RELATION")
        people = [p for p in self.parties if not p["org"]]
        orgs = [p for p in self.parties if p["org"]]
        n = self.n("LFPTY.PTY_RELATION")
        self.spouse = {}
        for rid in range(1, n + 1):
            a, b = r.sample(people, 2)
            typ = r.choices(["SP", "CH", "PA", "SB", "GD", "EM", "KP"], [40, 20, 10, 8, 2, 15, 5])[0]
            if typ in ("EM", "KP") and orgs:
                b = r.choice(orgs)
            if typ == "SP":
                self.spouse.setdefault(a["id"], b["id"])
            yield [rid, a["id"], b["id"], typ, datetime.combine(max(a["created"], b["created"]), datetime.min.time())]

    def pty_chg_hist(self):
        r = self.rng("PTY_CHG_HIST")
        n = self.n("LFPTY.PTY_CHG_HIST")
        cols = {"NM": "FAMILY_NM", "AD": "ADDR_LN1", "CT": "CONTACT_VAL", "OC": "OCC_CD", "ST": "MARITAL_CD", "CN": "MKTG_CNSNT_IND", "SM": "SMOKER_IND"}
        for hid in range(1, n + 1):
            p = r.choice(self.parties)
            typ = r.choice(list(cols))
            at = moment(r, day(r, max(WINDOW["PTY_CHG_HIST"], p["created"]), BUS_DATE))
            old, new = {"NM": (r.choice(R.FAMILY), r.choice(R.FAMILY)), "SM": ("Y", "N"), "CN": ("N", "Y"),
                        "ST": ("SG", "MR")}.get(typ, ("(previous)", "(new)"))
            yield [hid, at, p["id"], typ, cols[typ], old, new, r.choice(["PH", "PT", "AP", "AV", "LT", "BT"]),
                   None if r.random() < 0.3 else self.user(r, "CS")]

    # ------------------------------------------------------------------ LFNB and LFPOL: the simulation
    def simulate(self):
        """Every application and, where issued, its policy lived to the business date."""
        r = self.rng("SIMULATION")
        n_app = self.n("LFNB.APPLICATION")
        people = [p for p in self.parties if not p["org"] and p["birth"]]
        orgs = [p for p in self.parties if p["org"]]
        fams = list(R.FAMILY_WEIGHT)
        self.apps, self.policies = [], []
        years = list(range(2005, 2027))
        year_w = [0.6 + 0.07 * (y - 2005) for y in years]
        for i in range(1, n_app + 1):
            y = r.choices(years, year_w)[0]
            app_dt = day(r, date(y, 1, 1), date(y, 12, 31) if y < 2026 else BUS_DATE)
            fam = r.choices(fams, list(R.FAMILY_WEIGHT.values()))[0]
            prods = [p for p in self.products.values() if p["family"] == fam and p["start"] <= app_dt and (p["end"] is None or app_dt <= p["end"])]
            if not prods:
                fam = "TA"
                prods = [p for p in self.products.values() if p["family"] == "TA" and p["start"] <= app_dt]
                if not prods:
                    app_dt = date(2005, 3, 1) + timedelta(days=r.randint(0, 300))
                    prods = [self.products[1]]
            prod = r.choice(prods)
            ver = self.version_at(prod["id"], app_dt)
            lo, hi = R.FAMILIES[fam][7]
            def aged(p):
                return lo <= (app_dt - p["birth"]).days // 365 <= hi and (p["death"] is None or p["death"] > app_dt) and p["created"] <= app_dt + timedelta(days=30)
            group = fam in ("GL", "GI")
            if group and orgs:
                owner = r.choice(orgs)
                life1 = None
            else:
                owner = None
                for _ in range(30):
                    cand = r.choice(people)
                    if aged(cand):
                        owner = cand
                        break
                owner = owner or r.choice(people)
                life1 = owner
            joint = fam in ("TA", "MP") and r.random() < (0.45 if fam == "MP" else 0.2)
            life2 = None
            if joint:
                sp = self.spouse.get(owner["id"])
                life2 = self.parties[sp - 1] if sp and self.parties[sp - 1]["birth"] else r.choice(people)
            chnl = r.choices(["DS", "TA", "BA", "BK", "DR", "CS"], [22, 9, 24 if fam in ("MP", "SP") else 6, 33, 9 if fam in ("TA", "MP", "SP") else 2, 3 if group else 0])[0]
            if group:
                chnl = "CS" if r.random() < 0.6 else "BK"
            agents = [a for a in self.agents.values() if a["channel"] == chnl and a["hire"] <= app_dt and (a["term"] is None or a["term"] > app_dt)]
            agent = r.choice(agents) if agents else None
            intmed = agent["intmed"] if agent else None
            terms = R.FAMILIES[fam][8]
            term = r.choice(terms)
            age = (app_dt - life1["birth"]).days // 365 if life1 else 40
            if term and age + term > 80:
                term = max(5, 80 - age)
            freq = "SP" if prod["code"] in ("SPSP01", "PNPB01", "PNAR01") or fam == "AN" else r.choices(["MO", "QT", "HY", "AN"], [86, 3, 2, 9])[0]
            occ = life1["occ"] if life1 else None
            occ_class = R.OCC_CLASS.get(occ, "1")
            smoker = life1["smoker"] if life1 else "N"
            gender = "U" if ver["unisex"] else ((life1["gender"] if life1 and life1["gender"] in "MF" else "M"))
            # what is applied for: the basic benefit and riders
            bens = []
            basic_code = r.choice(R.BASIC[fam])
            if prod["code"] == "SICH01":
                basic_code = "SIC_CHILD"
            sa_range = R.FAMILIES[fam][10]
            prem_range = R.FAMILIES[fam][9]
            loan, loan_rt = None, None
            if fam in ("SP", "PN", "EN") and prem_range:
                modal = money(r.uniform(*prem_range) if freq != "SP" else 0)
                single = money(r.uniform(10_000, 400_000)) if freq == "SP" else None
                sa = money(r.uniform(*sa_range)) if sa_range else money(0)
                bens.append((basic_code, sa, modal if freq != "SP" else money(0)))
            elif fam == "AN":
                single = money(r.uniform(40_000, 600_000))
                bens.append((basic_code, money(float(single) * 0.052), money(0)))
                modal = None
            elif group:
                single = None
                members = r.randint(4, 120)
                sa = money(members * r.uniform(60_000, 140_000))
                modal = money(float(sa) / 1000 * 0.11)
                bens.append((basic_code, sa, modal))
            else:
                single = None
                sa = money(round(r.uniform(*sa_range) / 1000) * 1000)
                if fam in ("TA", "WL") and r.random() < 0.02:
                    sa = money(round(r.uniform(1_000_000, 3_000_000) / 10_000) * 10_000)
                if fam == "MP":
                    loan, loan_rt = sa, money(r.choice([2.95, 3.5, 4.1, 4.6, 5.2]) / 100, 4)
                typ = self.benefits[basic_code]["typ"]
                unit = 100 if typ == "IP" else 1000
                rate = self.rate_per_unit(ver, typ, gender, smoker, max(18, min(age, 90)), term, occ_class)
                prem = money(rate * float(sa) / unit * (1.35 if joint else 1) + 4)
                bens.append((basic_code, sa, prem))
                for code in self.ver_bens[ver["id"]]:
                    b = self.benefits[code]
                    if b["role"] == "RD" and r.random() < {"TI": 0.9, "WOP": 0.35, "SIC_ACC": 0.3, "PSI": 0.25, "CB": 0.3}.get(code, 0.08):
                        rsa = sa if code in ("TI", "SIC_ACC", "SIC_ADD") else money(float(sa) * 0.15)
                        bens.append((code, rsa, money(float(prem) * (0.08 if code != "SIC_ACC" else 0.45))))
                modal = money(sum(float(b[2]) for b in bens))
            # underwriting
            evid = (not group) and fam in ("TA", "MP", "WL", "SI", "IP") and (float(bens[0][1]) > (750_000 if age <= 40 else 500_000 if age <= 50 else 250_000 if age <= 60 else 100_000) or r.random() < 0.08)
            recent = (BUS_DATE - app_dt).days
            if recent < 7:
                status = r.choice(["RC", "UW"])
            elif recent < 30 and r.random() < 0.35:
                status = r.choice(["UW", "PE", "AC"])
            else:
                status = r.choices(["IS", "DC", "WD", "NT", "PP", "CO"], [86, 3.5, 4, 4, 1.5, 1])[0]
            decision = None
            loading = 0
            auto = (not evid) and r.random() < 0.72
            if status in ("IS", "AC", "CO"):
                decision = r.choices(["ST", "RT", "EX"], [84, 12, 4])[0]
                loading = r.choice([25, 50, 75, 100, 150]) if decision == "RT" else 0
            elif status in ("DC",):
                decision = "DC"
            elif status == "PP":
                decision = "PP"
            decided = app_dt + timedelta(days=(r.randint(0, 2) if auto else r.randint(5, 45)))
            issued = None
            if status in ("IS", "CO"):
                issued = min(decided + timedelta(days=r.randint(1, 14)), BUS_DATE)
            app = dict(id=i, no=f"KA{app_dt.year % 100:02d}{i:08d}"[:12], prod=prod, ver=ver, fam=fam, owner=owner, life1=life1,
                       life2=life2, chnl=chnl, agent=agent, intmed=intmed, dt=app_dt, term=term, freq=freq, modal=modal,
                       single=single, loan=loan, loan_rt=loan_rt, status=status, auto=auto, decided=decided if decision else None,
                       issued=issued, bens=bens, evid=evid, decision=decision, loading=loading, smoker=smoker, age=age,
                       joint=joint, group=group, gender=gender)
            self.apps.append(app)
            if issued:
                self.live(app, r)

    def live(self, app, r):
        """A policy issued, then lived month by month to the business date."""
        fam = app["fam"]
        issue = app["issued"]
        term = app["term"]
        expiry = add_months(issue, 12 * term) - timedelta(days=1) if term else None
        regular = app["freq"] != "SP" and app["modal"] is not None and float(app["modal"]) > 0
        coll_day = min(issue.day, 28)
        anchor = date(issue.year, issue.month, coll_day)
        if anchor < issue:
            anchor = add_months(anchor, 1)
        step = FREQ_MONTHS.get(app["freq"], 12)
        pol = dict(id=len(self.policies) + 1, app=app, fam=fam, issue=issue, commence=issue, expiry=expiry, term=term,
                   regular=regular, coll_day=coll_day, anchor=anchor, step=step, status="IF", events=[], lapse=None,
                   end=None, end_reason=None, reinstated=None, paid_to=None)
        pol["no"] = f"KL{issue.year % 100:02d}{pol['id']:08d}"
        self.policies.append(pol)
        pol["events"].append((datetime.combine(issue, datetime.min.time()) + timedelta(hours=9), None, "IF", "NB"))
        if app["status"] == "CO":
            end = issue + timedelta(days=r.randint(3, 29))
            if end <= BUS_DATE:
                self.finish(pol, end, "CO", "CO")
                return
        # month by month: death, lapse, surrender, holiday, paid-up, maturity
        d = issue
        months = 0
        life_age = app["age"]
        holiday_until = None
        while True:
            d = add_months(issue, months + 1)
            months += 1
            if d > BUS_DATE:
                break
            if expiry and d > expiry:
                self.finish(pol, expiry, "MT" if fam in ("EN", "SP") else "EX", "MT" if fam in ("EN", "SP") else "EX")
                return
            yr = months // 12 + 1
            age = life_age + months / 12
            q_death = 0.00004 * (1.09 ** (age - 30))
            if fam == "AN":
                q_death = 0.0006 * (1.1 ** (age - 70))
            if r.random() < q_death:
                self.finish(pol, d - timedelta(days=r.randint(0, 27)), "DC", "CL", claim="DT")
                return
            if fam in ("SI", "TA", "MP") and r.random() < q_death * (1.8 if fam == "SI" else 0.3):
                pol["events"].append(("claim_si", d))
                if fam == "SI" or r.random() < 0.6:
                    self.finish(pol, d, "DC", "CL", claim="SI")
                    return
            if fam == "IP" and r.random() < 0.0012:
                pol["events"].append(("claim_ip", d))
            if fam in ("WL", "EN", "TA") and r.random() < 0.0002:
                pol["events"].append(("claim_wp", d))
            if not regular:
                if fam in ("SP", "PN") and r.random() < (0.0045 if fam == "SP" else 0.0015):
                    self.finish(pol, d, "SR", "RQ", payout="FS" if fam == "SP" else "TF")
                    return
                continue
            lapse_p = {1: 0.0105, 2: 0.0085, 3: 0.0055}.get(yr, 0.0028)
            if fam in ("SP", "PN"):
                if r.random() < 0.0035:
                    self.finish(pol, d, "SR", "RQ", payout="FS" if fam == "SP" else "TF")
                    return
                if holiday_until is None and r.random() < 0.002:
                    holiday_until = add_months(d, r.choice([3, 6, 12]))
                    pol["events"].append((datetime.combine(d, datetime.min.time()) + timedelta(hours=10), "IF", "PH", "RQ"))
                    pol["status"] = "PH"
                if holiday_until and d >= holiday_until:
                    pol["events"].append((datetime.combine(d, datetime.min.time()) + timedelta(hours=10), "PH", "IF", "RQ"))
                    pol["status"] = "IF"
                    holiday_until = None
            if fam == "EN" and yr > 3 and r.random() < 0.002:
                pol["events"].append((datetime.combine(d, datetime.min.time()) + timedelta(hours=10), "IF", "PU", "PU"))
                pol["status"] = "PU"
                pol["paid_up"] = d
                regular = False
                pol["regular"] = "until"
                continue
            if holiday_until is None and months % step == 0 and r.random() < lapse_p * step:
                missed = add_months(anchor, months)   # an instalment's due date: unpaid, and the grace runs out
                lapse_day = missed + timedelta(days=31)
                if lapse_day > BUS_DATE:
                    pol["arrears"] = missed
                    break
                if r.random() < 0.09 and add_months(lapse_day, 3) <= BUS_DATE:
                    back = lapse_day + timedelta(days=r.randint(20, 300))
                    if back <= BUS_DATE:
                        pol["events"].append((datetime.combine(lapse_day, datetime.min.time()) + timedelta(hours=22), "IF", "LP", "NP"))
                        pol["events"].append((datetime.combine(back, datetime.min.time()) + timedelta(hours=11), "LP", "IF", "RI"))
                        pol["reinstated"] = (lapse_day, back, missed)
                        months = (back.year - issue.year) * 12 + back.month - issue.month
                        months += step - months % step if months % step else 0
                        continue
                pol["lapse"] = (missed, lapse_day)
                self.finish(pol, lapse_day, "LP", "NP")
                return
        pol["end"] = None

    def finish(self, pol, d, status, reason, claim=None, payout=None):
        prev = pol["status"]
        pol["status"], pol["end"], pol["end_reason"] = status, d, reason
        pol["claim"], pol["payout"] = claim, payout
        pol["events"].append((datetime.combine(d, datetime.min.time()) + timedelta(hours=15), prev, status, reason))

    # tables of the simulation
    def application(self):
        r = self.rng("APPLICATION")
        for a in self.apps:
            uw = self.user(r, "UW") if not a["auto"] and a["decided"] else None
            yield [a["id"], a["no"], a["prod"]["id"], a["ver"]["id"], a["owner"]["id"],
                   (a["life1"] or a["owner"])["id"], a["life2"]["id"] if a["life2"] else None,
                   "JF" if a["joint"] else "SL", a["agent"]["id"] if a["agent"] else None, a["intmed"], a["chnl"], a["dt"],
                   a["dt"] + timedelta(days=r.randint(0, 3)), a["term"], a["term"] if a["freq"] != "SP" else None,
                   a["freq"], "DD" if a["freq"] != "SP" else r.choice(["BT", "BT", "CQ"]),
                   a["modal"] if a["freq"] != "SP" else None, a["single"],
                   money((float(a["modal"] or 0) + float(a["single"] or 0)) * 0.01) if R.FAMILIES[a["fam"]][6] == "Y" and a["dt"] >= date(2009, 1, 1) else money(0),
                   "Y" if a["fam"] in ("TA", "SI", "IP", "PN") and r.random() < 0.4 else "N", a["loan"], a["loan_rt"],
                   a["status"], "Y" if a["auto"] else "N", uw, a["decided"], a["issued"],
                   datetime.combine(a["dt"], datetime.min.time()) + timedelta(hours=10, minutes=r.randint(0, 400)),
                   datetime.combine(a["decided"] or a["dt"], datetime.min.time()) + timedelta(hours=16)]

    def app_ben(self):
        bid = 0
        self.app_ben_ids = {}
        for a in self.apps:
            for k, (code, sa, prem) in enumerate(a["bens"]):
                bid += 1
                self.app_ben_ids[(a["id"], k)] = bid
                life = (a["life1"] or a["owner"])
                st = money(prem)
                loaded = money(float(prem) * (1 + a["loading"] / 100))
                yield [bid, a["id"], self.benefits[code]["id"], life["id"], sa, a["term"], st, loaded, money(a["loading"]),
                       money(0), "DC" if a["decision"] == "DC" else ("WD" if a["status"] in ("WD", "NT") else "AC")]

    def app_party(self):
        r = self.rng("APP_PARTY")
        pid = 0
        people = [p for p in self.parties if not p["org"]]
        for a in self.apps:
            roles = []
            if a["fam"] in ("TA", "WL", "SI") and r.random() < 0.25:
                roles.append(("BN", money(100)))
            if a["fam"] == "MP":
                roles.append(("AS", None))
            if a["fam"] == "WL" and r.random() < 0.5:
                roles += [("TR", None), ("TR", None)]
            for role, share in roles:
                pid += 1
                yield [pid, a["id"], (r.choice(people) if role != "AS" else self.parties[0])["id"] if role != "AS" else r.choice(people)["id"],
                       role, share, "Y" if role == "TR" else "N", datetime.combine(a["dt"], datetime.min.time())]

    def discl_question(self):
        for i, (section, text, fams) in enumerate(R.QUESTIONS, 1):
            yield [i, f"Q{i:03d}", section, text, None, fams, i, date(2005, 3, 1), None]

    def disclosure(self):
        r = self.rng("DISCLOSURE")
        did = 0
        icd = {0: "I21", 1: "C50", 2: "E11", 3: "I10", 4: "F32", 5: "M54", 6: "K70", 7: "J45", 8: "R69", 9: "S82"}
        for a in self.apps:
            if a["fam"] not in ("TA", "MP", "WL", "SI", "IP"):
                continue
            asked = [(i, q) for i, q in enumerate(R.QUESTIONS, 1) if a["fam"] in q[2].split(",")]
            lives = [x for x in (a["life1"], a["life2"]) if x]
            for life in lives:
                for qid, (section, _, _) in asked:
                    did += 1
                    yes = r.random() < (0.07 if section == "HL" else 0.15)
                    if qid == 11:
                        yes = life["smoker"] == "Y"
                    numeric = qid in (12, 13, 19)
                    k = qid - 1
                    yield [did, a["id"], life["id"], qid, None if numeric else ("Y" if yes else "N"),
                           f"{r.randint(0, 20)} units" if qid == 12 else (f"{r.randint(150, 195)} cm, {r.randint(48, 120)} kg" if qid == 13 else
                           (f"{r.randint(25, 150) * 1000} EUR" if qid == 19 else ("See the report attached" if yes else None))),
                           icd.get(k) if yes and section == "HL" else None,
                           day(r, a["dt"] - timedelta(days=1800), a["dt"]) if yes and section == "HL" else None,
                           r.choice(["Medication", "Surgery, recovered", "Monitored by GP"]) if yes and section == "HL" else None,
                           datetime.combine(a["dt"], datetime.min.time()) + timedelta(hours=11)]

    def med_evidence(self):
        r = self.rng("MED_EVIDENCE")
        eid = 0
        for a in self.apps:
            if not a["evid"]:
                continue
            for typ in r.sample(["GP", "PM", "BL", "EC", "MD", "TU", "FQ"], 1 + (r.random() < 0.1)):
                eid += 1
                rcvd = a["dt"] + timedelta(days=r.randint(5, 40))
                h = r.uniform(152, 196)
                yield [eid, a["id"], (a["life1"] or a["owner"])["id"], typ, r.choice(["Medical screening provider", "The applicant's GP", "Tele-interview team"]),
                       a["dt"] + timedelta(days=1), rcvd if rcvd <= BUS_DATE else None, money(h, 1) if typ == "PM" else None,
                       money(h * h / 10000 * r.uniform(19, 34), 1) if typ == "PM" else None, r.randint(105, 160) if typ == "PM" else None,
                       r.randint(65, 100) if typ == "PM" else None, ("Y" if a["smoker"] == "Y" else "N") if typ == "BL" else None,
                       r.choices(["NR", "AB", "IC", "OS"], [70, 15, 5, 10])[0], money(r.choice([0, 95, 150, 240, 320])),
                       datetime.combine(a["dt"], datetime.min.time())]

    def uw_decision(self):  # noqa: C901
        r = self.rng("UW_DECISION")
        did = 0
        for a in self.apps:
            if not a["decision"]:
                continue
            steps = [("AU", None)] if a["auto"] else ([("AU", "RF"), ("UW", None)] + ([("CM", None)] if a["evid"] and r.random() < 0.3 else []))
            if float(a["bens"][0][1]) > BIND_LIMIT and a["fam"] in ("TA", "MP", "WL", "SI", "GL"):
                steps = [("AU", "RF"), ("UW", None), ("RI", None)]   # above the automatic binding limit
            for k, (lvl, interim) in enumerate(steps, 1):
                did += 1
                final = k == len(steps)
                dec = a["decision"] if final else "PP"
                yield [did, a["id"], None, k, lvl, dec, money(a["loading"] if final and dec == "RT" else 0), money(0),
                       "M54" if final and dec == "EX" else None, "Back and spine conditions excluded" if final and dec == "EX" else None,
                       None if dec == "ST" else r.choice(["MD", "BM", "OC", "SM", "FH"]), "R001,R002" if lvl == "AU" else None,
                       None if lvl in ("AU", "RI") else self.user(r, "UW"),
                       datetime.combine(a["decided"], datetime.min.time()) + timedelta(hours=9 + k)]

    def ifrs17_group(self):
        r = self.rng("IFRS17_GROUP")
        self.groups = {}
        gid = 0
        for fam in R.FAMILIES:
            model = R.FAMILIES[fam][3]
            for yr in range(2005, 2027):
                if not any(p["family"] == fam and p["start"].year <= yr and (p["end"] is None or p["end"].year >= yr) for p in self.products.values()):
                    continue
                for grp in ("ON", "NS", "RM"):
                    gid += 1
                    self.groups[(fam, yr, grp)] = gid
                    yield [gid, f"{fam}-{yr}-{grp}", fam, yr, grp, model, date(yr, 1, 1),
                           money(0 if grp == "ON" else r.randint(50_000, 4_000_000) * max(self.sf * 10, 0.05)),
                           money(0.01 + 0.002 * ((yr * 13) % 15), 4) if model == "GMM" else None]

    def policy(self):
        r = self.rng("POLICY")
        for p in self.policies:
            a = p["app"]
            grp = "ON" if r.random() < 0.06 else ("NS" if r.random() < 0.62 else "RM")
            if a["fam"] in ("GL", "GI"):
                grp = "NS"
            p["group"] = self.groups.get((a["fam"], p["issue"].year, grp)) or self.groups[(a["fam"], max(y for (f, y, g) in self.groups if f == a["fam"]), grp)]
            p["onerous"] = grp == "ON"
            annual = money(float(a["modal"]) * 12 / FREQ_MONTHS[a["freq"]]) if p["regular"] else None
            yield [p["id"], p["no"], a["id"], a["prod"]["id"], a["ver"]["id"], a["owner"]["id"],
                   a["agent"]["id"] if a["agent"] else None, a["intmed"], a["chnl"], p["issue"], p["commence"], p["expiry"],
                   p["expiry"] if p["regular"] else None, p["term"], p["term"] if p["regular"] else None, a["freq"],
                   "DD" if p["regular"] else "BT", p["coll_day"] if p["regular"] else None,
                   a["modal"] if p["regular"] else None, annual, a["single"],
                   "Y" if a["fam"] in ("TA", "SI", "IP", "PN") and r.random() < 0.4 else "N",
                   add_months(p["issue"], 12 * ((BUS_DATE - p["issue"]).days // 365 + 1)) if p["status"] == "IF" and a["fam"] in ("TA", "SI", "IP") else None,
                   "Y" if a["fam"] == "MP" else "N", "Y" if a["fam"] == "WL" and r.random() < 0.5 else "N",
                   p["status"], [e for e in p["events"] if len(e) == 4][-1][0].date(),
                   p["paid_to"], p["group"], datetime.combine(p["issue"], datetime.min.time()) + timedelta(hours=9),
                   datetime(2026, 11, 30, 21, 0)]

    def pol_party(self):
        pid = 0
        r = self.rng("POL_PARTY")
        people = [p for p in self.parties if not p["org"]]
        for p in self.policies:
            a = p["app"]
            end = p["end"]
            roles = [("OW", a["owner"]), ("PY", a["owner"])]
            if a["life1"]:
                roles.append(("L1", a["life1"]))
            if a["life2"]:
                roles.append(("L2", a["life2"]))
            if a["fam"] in ("TA", "WL", "SI", "EN", "PN"):
                roles.append(("BN", r.choice(people)))
            if a["fam"] == "WL" and r.random() < 0.5:
                roles += [("TR", r.choice(people)), ("TR", r.choice(people))]
            for role, party in roles:
                pid += 1
                yield [pid, p["id"], party["id"], role, money(100) if role == "BN" else None, p["issue"], end]

    def pol_ben(self):
        bid = 0
        self.pol_bens = {}
        for p in self.policies:
            a = p["app"]
            for k, (code, sa, prem) in enumerate(a["bens"]):
                bid += 1
                life = (a["life1"] or a["owner"])
                cur = sa
                if a["fam"] == "MP" and p["term"]:
                    done = min(1.0, max(0, (BUS_DATE - p["issue"]).days / 365 / p["term"]))
                    cur = money(float(sa) * (1 - done ** 1.3))
                stat = {"IF": "IF", "PH": "IF", "PU": "IF", "DC": "CL", "MT": "EX", "EX": "EX"}.get(p["status"], "TM")
                b = dict(id=bid, policy=p, code=code, sa=sa, prem=prem, typ=self.benefits[code]["typ"])
                self.pol_bens.setdefault(p["id"], []).append(b)
                yield [bid, p["id"], self.benefits[code]["id"], life["id"], sa, cur, money(float(prem) * (1 + a["loading"] / 100)),
                       money(a["loading"]), money(0), "Back and spine conditions excluded" if a["decision"] == "EX" else None,
                       p["commence"], p["expiry"], stat, "N"]

    def pol_fund(self):
        r = self.rng("POL_FUND")
        self.pol_funds = {}
        open_funds = lambda d: [f for f in R.FUNDS if D(f[5]) <= d and f[6] is None and f[2] != "WP"]  # noqa: E731
        for p in self.policies:
            if p["fam"] not in ("SP", "PN"):
                continue
            funds = r.sample(open_funds(p["issue"]), r.choice([1, 1, 2, 2, 3]))
            shares = [100] if len(funds) == 1 else ([50, 50] if len(funds) == 2 else [40, 30, 30])
            self.pol_funds[p["id"]] = [(f[0], s) for f, s in zip(funds, shares)]
            for (code, share) in self.pol_funds[p["id"]]:
                yield [p["id"], code, p["issue"], None, money(share)]

    def unit_txn(self):
        r = self.rng("UNIT_TXN")
        tid = 0
        start = WINDOW["UNIT_TXN"]
        self.unit_values = {}
        for p in self.policies:
            funds = self.pol_funds.get(p["id"])
            if not funds:
                continue
            a = p["app"]
            holdings = {code: 0.0 for code, _ in funds}
            amc = {f[0]: f[4] / 100 for f in R.FUNDS}
            end = p["end"] or BUS_DATE
            m = 0
            d = p["issue"]
            single = float(a["single"] or 0)
            while d <= end and d <= BUS_DATE:
                paying = p["regular"] and (p["status"] not in ("PU",)) and not (p["lapse"] and d >= p["lapse"][0])
                amount = single if m == 0 and single else (float(a["modal"]) if paying and a["freq"] == "MO" else
                                                            float(a["modal"]) if paying and m % FREQ_MONTHS.get(a["freq"], 1) == 0 and a["freq"] != "SP" else 0)
                rows = []
                for code, share in funds:
                    pd, price = self.price_on(code, d)
                    if amount:
                        units = amount * share / 100 * 0.98 / price
                        holdings[code] += units
                        rows.append(("AL", code, units, price, amount * share / 100 * 0.98, pd))
                    charge_units = holdings[code] * amc[code] / 12
                    if charge_units > 0:
                        holdings[code] -= charge_units
                        rows.append(("MC", code, -charge_units, price, -charge_units * price, pd))
                for typ, code, units, price, amt, on in rows:
                    if on >= start:
                        tid += 1
                        yield [tid, on, p["id"], code, typ, money(units, 6), money(price, 6), money(amt)]
                m += 1
                d = add_months(p["issue"], m)
            if p["status"] in ("SR", "MT", "DC") and p["end"] and p["end"] >= start:
                for code in holdings:
                    if holdings[code] > 0:
                        pd, price = self.price_on(code, p["end"])
                        tid += 1
                        typ = {"SR": "SR", "MT": "MT", "DC": "DT"}[p["status"]]
                        yield [tid, pd, p["id"], code, typ, money(-holdings[code], 6), money(price, 6), money(-holdings[code] * price)]
                        holdings[code] = 0.0
            value = sum(holdings[c] * self.price_on(c, min(BUS_DATE, end))[1] for c in holdings)
            self.unit_values[p["id"]] = value

    def pol_bonus(self):
        r = self.rng("POL_BONUS")
        bid = 0
        for p in self.policies:
            if p["fam"] != "EN":
                continue
            sa = float(p["app"]["bens"][0][1])
            end = p["end"] or BUS_DATE
            for yr in range(p["issue"].year + 1, min(end.year, 2026) + 1):
                if date(yr, 3, 31) > end:
                    break
                bid += 1
                rt = max(0.005, 0.03 - 0.0012 * (yr - 1 - 2005))
                yield [bid, p["id"], yr - 1, "RV", money(rt, 4), money(sa * rt), date(yr, 3, 31)]
            if p["status"] in ("MT", "DC"):
                bid += 1
                yield [bid, p["id"], end.year, "TB", money(0.1, 4), money(sa * 0.1), end]

    def pol_stat_hist(self):
        r = self.rng("POL_STAT_HIST")
        hid = 0
        start = datetime.combine(WINDOW["POL_STAT_HIST"], datetime.min.time())
        for p in self.policies:
            for ev in p["events"]:
                if len(ev) != 4 or ev[0] < start:
                    continue
                at, frm, to, rsn = ev
                hid += 1
                yield [hid, at + timedelta(seconds=hid % 50), p["id"], frm, to, rsn,
                       None if rsn in ("NP", "NB", "EX", "MT") else self.user(r, "PA")]

    def pol_alteration(self):
        r = self.rng("POL_ALTERATION")
        n = self.n("LFPOL.POL_ALTERATION")
        start = WINDOW["POL_ALTERATION"]
        live = [p for p in self.policies if (p["end"] is None or p["end"] >= start)]
        kinds = {"CB": ("bank", "IE29KMOR********1234", "IE64KMOR********5678"), "CF": ("frequency", "AN", "MO"),
                 "IA": ("indexation", "N", "Y"), "ID": ("indexation", "Y", "N"), "RS": ("sum_assured", "250000", "300000"),
                 "AS": ("assigned", "N", "Y"), "AR": ("assigned", "Y", "N"), "BN": ("beneficiary", "P000000001", "P000000002"),
                 "FS": ("funds", "BAL1:100", "GLEQ:50,CASH:50"), "PH": ("premium_holiday", "N", "Y"), "CD": ("collection_day", "1", "15")}
        for aid in range(1, n + 1):
            p = r.choice(live)
            lo = max(start, p["issue"])
            hi = min(p["end"] or BUS_DATE, BUS_DATE)
            if hi < lo:
                hi = lo
            at = moment(r, day(r, lo, hi))
            typ = r.choice(list(kinds))
            field, before, after = kinds[typ]
            st = r.choices(["AP", "RJ", "WD", "RQ"], [86, 5, 5, 4])[0]
            done = at + timedelta(days=r.randint(0, 6), hours=r.randint(0, 6)) if st != "RQ" else None
            yield [aid, at, p["id"], typ, st, json.dumps({field: before}), json.dumps({field: after}),
                   done.date() if st == "AP" else None, r.choice(["PH", "PT", "AP", "AV", "LT", "BT"]),
                   self.user(r, "PA") if st != "RQ" else None, done]

    def pol_loan(self):
        r = self.rng("POL_LOAN")
        self.loans = []
        lid = 0
        for p in self.policies:
            if p["fam"] != "EN" or r.random() > 0.3:
                continue
            lid += 1
            loan_dt = day(r, p["issue"] + timedelta(days=1100), min(p["end"] or BUS_DATE, BUS_DATE)) if p["issue"] + timedelta(days=1100) < (p["end"] or BUS_DATE) else None
            if not loan_dt:
                lid -= 1
                continue
            sa = float(p["app"]["bens"][0][1])
            principal = money(sa * r.uniform(0.05, 0.25))
            rate = money(0.065 if loan_dt < date(2016, 1, 1) else 0.05, 4)
            closed = p["end"] if p["end"] and p["status"] != "PU" else (day(r, loan_dt, BUS_DATE) if r.random() < 0.4 else None)
            outst = money(0) if closed else money(float(principal) * r.uniform(0.3, 1))
            self.loans.append(dict(id=lid, policy=p, dt=loan_dt, principal=principal, rate=rate, closed=closed, outst=outst))
            yield [lid, f"LN{lid:08d}", p["id"], loan_dt, principal, rate, money(float(principal) * 1.6), outst,
                   money(float(outst) * float(rate) / 4), "RP" if closed and p["status"] not in ("SR", "DC") else ("OS" if closed else "OP"), closed]

    def loan_txn(self):
        r = self.rng("LOAN_TXN")
        tid = 0
        start = WINDOW["LOAN_TXN"]
        for loan in self.loans:
            bal = float(loan["principal"])
            d = loan["dt"]
            if d >= start:
                tid += 1
                yield [tid, moment(r, d), loan["id"], loan["policy"]["id"], "AD", money(bal), money(bal), money(0), money(bal)]
            end = loan["closed"] or BUS_DATE
            q = 1
            while True:
                d = add_months(loan["dt"], 3 * q)
                q += 1
                if d > end:
                    break
                interest = bal * float(loan["rate"]) / 4
                if d >= start:
                    tid += 1
                    yield [tid, moment(r, d), loan["id"], loan["policy"]["id"], "IC", money(interest), money(0), money(interest), money(bal + interest)]
                paid = interest + (bal * 0.05 if r.random() < 0.5 else 0)
                bal = bal + interest - paid
                if d >= start:
                    tid += 1
                    yield [tid, moment(r, d) + timedelta(hours=1), loan["id"], loan["policy"]["id"], "RP", money(paid),
                           money(paid - interest), money(interest), money(bal)]
            if loan["closed"] and loan["closed"] >= start:
                tid += 1
                yield [tid, moment(r, loan["closed"]), loan["id"], loan["policy"]["id"], "OF", money(bal), money(bal), money(0), money(0)]

    def surrender(self):
        r = self.rng("SURRENDER")
        sid = 0
        self.payouts = []
        for p in self.policies:
            kinds = []
            if p["status"] == "SR":
                kinds.append(p.get("payout") or "FS")
            if p["status"] == "CO":
                kinds.append("CO")
            if p["fam"] == "SP" and r.random() < 0.06 and (p["end"] or BUS_DATE) > p["issue"] + timedelta(days=400):
                kinds.append("PW")
            for k in kinds:
                sid += 1
                when = p["end"] if k != "PW" else day(r, p["issue"] + timedelta(days=380), min(p["end"] or BUS_DATE, BUS_DATE))
                value = self.unit_values.get(p["id"], 0) if k != "CO" else float(p["app"]["modal"] or p["app"]["single"] or 0)
                if k == "PW":
                    value = value * 0.2
                if p["fam"] == "EN":
                    value = float(p["app"]["bens"][0][1]) * 0.4
                gross = money(max(value, 50))
                charge = money(float(gross) * 0.03) if k in ("FS", "PW") and (when - p["issue"]).days < 5 * 365 else money(0)
                gain = money(max(0, float(gross) * 0.15)) if p["fam"] in ("SP",) and k in ("FS", "PW") else money(0)
                tax_rt = 0.41 if when < date(2026, 1, 1) else 0.38
                tax = money(float(gain) * tax_rt) if when >= date(2014, 1, 1) else money(0)
                net = money(float(gross) - float(charge) - float(tax))
                paid = when + timedelta(days=r.randint(2, 10))
                self.payouts.append(dict(id=sid, policy=p, kind=k, when=when, gross=gross, net=net, tax=tax))
                yield [sid, p["id"], k, when - timedelta(days=r.randint(1, 10)), when, gross, charge, money(0), gain, tax, net,
                       paid if paid <= BUS_DATE else None, p["app"]["owner"]["id"],
                       f"KLP{sid:012d}" if paid <= BUS_DATE else None, "PD" if paid <= BUS_DATE else "RQ"]

    def reinstatement(self):
        r = self.rng("REINSTATEMENT")
        rid = 0
        for p in self.policies:
            done = p.get("reinstated")
            if done:
                lapse_day, back, missed = done
                rid += 1
                months = max(1, (back.year - missed.year) * 12 + back.month - missed.month)
                yield [rid, p["id"], lapse_day, back - timedelta(days=r.randint(3, 15)), money(float(p["app"]["modal"]) * months),
                       money(float(p["app"]["modal"]) * months * 0.01), "Y" if months > 3 else "N", "AC", back, back,
                       self.user(r, "UW") if months > 3 else None]

    def doc_issue(self):
        r = self.rng("DOC_ISSUE")
        iid = 0
        start = WINDOW["DOC_ISSUE"]
        for p in self.policies:
            if p["issue"] >= start:
                iid += 1
                yield [iid, datetime.combine(p["issue"], datetime.min.time()) + timedelta(hours=20), p["id"], "SC",
                       r.choice(["PO", "EM", "PT"]), None, None]
            for yr in range(max(start.year, p["issue"].year + 1), 2027):
                d = date(yr, 3, 10)
                if d > BUS_DATE or (p["end"] and d > p["end"]):
                    break
                iid += 1
                kind = "PE" if p["fam"] == "PN" else ("BS" if p["fam"] in ("SP", "EN") else ("TC" if p["fam"] in ("IP",) else "BS"))
                yield [iid, datetime.combine(d, datetime.min.time()) + timedelta(hours=2, seconds=iid % 3600), p["id"], kind,
                       r.choice(["PO", "PT", "EM"]), None, None]
            if r.random() < 0.15:
                iid += 1
                d = day(r, max(start, p["issue"]), min(BUS_DATE, p["end"] or BUS_DATE))
                yield [iid, moment(r, d), p["id"], r.choice(["SV", "PC", "AS"]), r.choice(["EM", "PT"]), p["app"]["owner"]["id"],
                       self.user(r, "CS") if r.random() < 0.5 else None]

    def annuity(self):
        r = self.rng("ANNUITY")
        self.annuities = []
        for p in self.policies:
            if p["fam"] != "AN":
                continue
            a = p["app"]
            annual = float(a["bens"][0][1])
            typ = "JL" if a["prod"]["code"] == "ANJL01" else r.choice(["SL", "GT"])
            first = add_months(p["issue"], 1)
            self.annuities.append(dict(policy=p, annual=annual, first=first))
            yield [p["id"], typ, 5 if typ == "GT" else 0, money(r.choice([0, 0, 2, 3])), money(50) if typ == "JL" else None,
                   "MO", money(annual), a["single"], first, date(2026, r.randint(1, 11), 1) if p["status"] == "IF" else None]

    def annuity_pmt(self):
        r = self.rng("ANNUITY_PMT")
        pid = 0
        start = WINDOW["ANNUITY_PMT"]
        for an in self.annuities:
            p = an["policy"]
            m = 0
            while True:
                d = add_months(an["first"], m)
                m += 1
                if d > BUS_DATE or (p["end"] and d > p["end"]):
                    break
                if d < start:
                    continue
                pid += 1
                gross = an["annual"] / 12
                tax = gross * 0.2 if gross * 12 > 18_750 else 0
                usc = gross * 0.03
                yield [pid, d, p["id"], p["app"]["owner"]["id"], money(gross), money(tax), money(usc),
                       money(gross - money(tax).__float__() - money(usc).__float__()), f"KLA{pid:012d}", "ST"]

    def pol_pension(self):
        r = self.rng("POL_PENSION")
        orgs = [p for p in self.parties if p["org"]]
        for p in self.policies:
            if p["fam"] != "PN":
                continue
            code = p["app"]["prod"]["code"]
            typ = {"PNPP01": "PP", "PNPR01": "PR", "PNPB01": "PB", "PNEX01": "EX", "PNAR01": "AR"}[code]
            yield [p["id"], typ, r.choice([60, 65, 66, 68]), r.choice(orgs)["id"] if typ == "EX" and orgs else None,
                   f"SR{r.randint(100000, 999999)}" if typ in ("EX", "PP") else None, money(r.choice([5, 8, 10])) if typ == "EX" else None,
                   money(4 if (BUS_DATE - p["app"]["owner"]["birth"]).days // 365 < 71 else 5) if typ == "AR" else None]

    def scheme_member(self):
        r = self.rng("SCHEME_MEMBER")
        mid = 0
        people = [p for p in self.parties if not p["org"]]
        for p in self.policies:
            if p["fam"] not in ("GL", "GI"):
                continue
            for _ in range(r.randint(3, 15)):
                mid += 1
                salary = r.randint(28_000, 140_000)
                join = day(r, p["issue"], min(BUS_DATE, p["end"] or BUS_DATE))
                yield [mid, p["id"], r.choice(people)["id"], money(salary), money(salary * (4 if p["fam"] == "GL" else 0.75)),
                       join, day(r, join, BUS_DATE) if r.random() < 0.15 else None]

    # ------------------------------------------------------------------ LFBIL
    def pay_method(self):
        r = self.rng("PAY_METHOD")
        self.methods = {}
        mid = 0
        payers = {}
        for p in self.policies:
            if p["regular"]:
                payers.setdefault(p["app"]["owner"]["id"], []).append(p)
        for pid, pols in payers.items():
            mid += 1
            first = min(x["issue"] for x in pols)
            last_use = max((x["end"] or BUS_DATE) for x in pols)
            expired = (BUS_DATE - last_use).days > 36 * 30.4
            iban = f"IE{r.randint(10, 99)}KMOR{r.randint(900000, 999999)}{r.randint(10000000, 99999999)}"
            self.methods[pid] = mid
            yield [mid, pid, "DD", f"KML-{self.parties[pid - 1]['no']}-01", "IE84ZZZ362153" if first >= date(2014, 2, 1) else None,
                   iban[:4] + "*" * 14 + iban[-4:], hashlib.sha256(iban.encode()).hexdigest(), "KMORIE2D", None, None, None,
                   None, first - timedelta(days=r.randint(1, 10)), "RCUR", "EX" if expired else ("CN" if last_use < BUS_DATE and r.random() < 0.5 else "AC"),
                   min(last_use, BUS_DATE), datetime.combine(first, datetime.min.time())]
            if r.random() < 0.08:
                mid += 1
                yield [mid, pid, "CC", None, None, None, None, None, f"tok_{hashlib.sha256(f'{pid}c'.encode()).hexdigest()[:24]}",
                       f"{r.randint(1000, 9999)}", f"{r.randint(1, 12):02d}/{r.randint(27, 31)}", None, None, None, "AC",
                       day(r, date(2025, 1, 1), BUS_DATE), datetime.combine(first, datetime.min.time())]

    def instalments(self):
        """Every instalment due in the window, with how it was collected; and the collection runs they went in."""
        r = self.rng("PREM_INST")
        start = WINDOW["PREM_INST"]
        self.inst = []
        runs = {}
        iid = 0
        reasons = ["AM04", "AM04", "AM04", "AC04", "MD06", "MS02", "AC01", "MD01", "MS03", "AC06", "SL01"]
        for p in self.policies:
            if not p["regular"]:
                continue
            a = p["app"]
            step = p["step"]
            end = min((p["end"] or LAST_DAY), LAST_DAY)
            if p.get("paid_up"):
                end = p["paid_up"]
            holiday = [(e[0].date(), e[2]) for e in p["events"] if len(e) == 4 and "PH" in (e[1], e[2])]
            k = 0
            p["paid_to"] = None
            while True:
                due = add_months(p["anchor"], k * step)
                k += 1
                if due > end:
                    if p["paid_to"] is None:
                        p["paid_to"] = due
                    break
                levy = money(float(a["modal"]) * 0.01) if R.FAMILIES[p["fam"]][6] == "Y" else money(0)
                status, paid_amt, paid_dt, rsn, retry, run = "PD", a["modal"], None, None, 0, None
                settle = self.cal.settle_on(due)
                before = [x for x in holiday if x[0] <= due]
                on_holiday = bool(before) and before[-1][1] == "PH"
                if p["lapse"] and due >= p["lapse"][0]:
                    status, paid_amt, rsn, run = "RT", money(0), r.choice(reasons), settle
                elif p.get("arrears") and due >= p["arrears"]:
                    if settle <= BUS_DATE:
                        status, paid_amt, rsn, run = "RT", money(0), r.choice(reasons), settle
                    else:
                        status, paid_amt = "DU", money(0)
                elif p.get("reinstated") and p["reinstated"][2] <= due < p["reinstated"][1]:
                    status, paid_amt, rsn, run = "RT", money(0), r.choice(reasons), settle
                elif on_holiday:
                    status, paid_amt = "HL", money(0)
                elif settle > BUS_DATE:
                    status, paid_amt = "DU", money(0)
                elif due >= start and r.random() < 0.025:
                    retry = 1
                    second = self.cal.settle_on(due + timedelta(days=10))
                    rsn = r.choice(reasons)
                    if second <= BUS_DATE:
                        run, paid_dt = second, second
                    else:
                        status, paid_amt, run = "RT", money(0), settle
                else:
                    run, paid_dt = settle, settle
                arrears_paid = status == "RT" and p.get("reinstated") and p["reinstated"][2] <= due < p["reinstated"][1]
                past_holiday = status == "HL" and p["status"] != "PH"
                if status != "PD" and not arrears_paid and not past_holiday and p["paid_to"] is None:
                    p["paid_to"] = due   # the first instalment not paid (arrears paid at a reinstatement are)
                if due < start:
                    continue
                iid += 1
                inst = dict(id=iid, policy=p, no=k, due=due, amt=a["modal"], levy=levy, paid=paid_amt, paid_dt=paid_dt,
                            status=status, rsn=rsn, retry=retry, run=run)
                self.inst.append(inst)
                if run:
                    runs.setdefault(run, []).append(inst)
        # the collection runs: one a settlement day, its count and control sum its instalments'
        self.runs = {}
        for rid, d in enumerate(sorted(runs), 1):
            items = runs[d]
            ret = [x for x in items if x["status"] == "RT"]
            self.runs[d] = dict(id=rid, date=d, items=items)
            for x in items:
                x["run_id"] = rid
            self.runs[d]["row"] = [rid, d, d - timedelta(days=2 if d.weekday() > 1 else 4), f"KML{d:%Y%m%d}COLL{rid:04d}",
                                   f"KML_PAIN008_{d:%Y%m%d}.xml", len(items),
                                   money(sum(float(x["amt"]) for x in items)), len(ret), money(sum(float(x["amt"]) for x in ret)),
                                   "ST"]

    def coll_run(self):
        for d in sorted(self.runs):
            yield self.runs[d]["row"]

    def prem_inst(self):
        for x in self.inst:
            p = x["policy"]
            yield [x["id"], x["due"], p["id"], x["no"], self.methods.get(p["app"]["owner"]["id"]), x["amt"], x["levy"],
                   x["paid"], x["paid_dt"], x.get("run_id"), x["status"], x["rsn"], x["retry"],
                   datetime.combine(x["due"] - timedelta(days=5), datetime.min.time())]

    def online_payment(self):
        r = self.rng("ONLINE_PAYMENT")
        n = self.n("LFBIL.ONLINE_PAYMENT")
        unpaid = [x for x in self.inst if x["status"] in ("RT",)]
        for pid in range(1, n + 1):
            purpose = r.choices(["FP", "AR", "LR", "RN", "TP"], [30, 45, 5, 5, 15])[0]
            x = r.choice(unpaid) if purpose == "AR" and unpaid else None
            pol = x["policy"] if x else r.choice(self.policies)
            at = moment(r, day(r, max(date(2021, 1, 1), pol["issue"]), BUS_DATE))
            res = r.choices(["OK", "DN", "ER", "CN"], [88, 7, 2, 3])[0]
            yield [pid, pol["id"], x["id"] if x else None, pol["app"]["owner"]["id"], None, purpose,
                   x["amt"] if x else money(r.uniform(50, 2000)), "Y" if r.random() < 0.93 else "N",
                   f"psp_{hashlib.sha256(str(pid).encode()).hexdigest()[:20]}", f"{r.randint(100000, 999999)}" if res == "OK" else None,
                   res, None if res == "OK" else r.choice(["Card declined", "Authentication failed", "Timed out"]), at,
                   at + timedelta(seconds=r.randint(3, 40)) if res != "CN" else None]

    def prem_refund(self):
        r = self.rng("PREM_REFUND")
        rid = 0
        for p in self.policies:
            kind = "CO" if p["status"] == "CO" else ("DC" if p["status"] == "DC" and r.random() < 0.3 else ("OV" if r.random() < 0.004 else None))
            if not kind or not p["app"]["modal"]:
                continue
            rid += 1
            req = p["end"] or day(r, p["issue"], BUS_DATE)
            paid = req + timedelta(days=r.randint(2, 12))
            yield [rid, p["id"], kind, p["app"]["modal"], req, paid if paid <= BUS_DATE else None,
                   self.methods.get(p["app"]["owner"]["id"]), f"KLR{rid:012d}" if paid <= BUS_DATE else None,
                   "PD" if paid <= BUS_DATE else "RQ"]

    def arrears_notice(self):
        nid = 0
        r = self.rng("ARREARS_NOTICE")
        for x in self.inst:
            if x["status"] != "RT":
                continue
            p = x["policy"]
            grace = x["due"] + timedelta(days=30)
            lapsed = p["lapse"] and p["lapse"][0] == x["due"]
            seq = [("MP", 3), ("R1", 14), ("LW", 24)] + ([("LC", 32), ("RO", 60)] if lapsed else [])
            for typ, after in seq:
                sent = x["due"] + timedelta(days=after)
                if sent > BUS_DATE:
                    break
                nid += 1
                result = "LP" if typ in ("LC", "RO") else ("PD" if not lapsed and r.random() < 0.5 else "OP")
                yield [nid, p["id"], x["id"], typ, sent, r.choice(["PO", "EM", "SM"]), x["amt"], grace, result]
            if lapsed or not p["lapse"]:
                continue

    # ------------------------------------------------------------------ LFCLM
    def claims(self):
        r = self.rng("CLAIM")
        self.claim_list = []
        cid = 0
        for p in self.policies:
            kinds = []
            if p.get("claim") == "DT":
                kinds.append(("DT", p["end"]))
            if p.get("claim") == "SI":
                kinds.append(("SI", p["end"]))
            if p["status"] == "MT" and p["fam"] == "EN":
                kinds.append(("MT", p["end"]))
            for ev in p["events"]:
                if len(ev) == 2:
                    kinds.append({"claim_ip": ("IP", ev[1]), "claim_wp": ("WP", ev[1]), "claim_si": ("PS", ev[1])}[ev[0]])
            for typ, when in kinds:
                if typ == "PS" and any(k[0] == "SI" for k in kinds):
                    continue
                cid += 1
                notify = when + timedelta(days=r.randint(3, 60))
                if notify > BUS_DATE:
                    continue
                bens = self.pol_bens.get(p["id"], [])
                ben = next((b for b in bens if b["typ"] in {"DT": ("DT",), "SI": ("SI",), "PS": ("PS", "SI"), "IP": ("IP",),
                                                             "WP": ("WP",), "MT": ("MT",)}[typ]), bens[0] if bens else None)
                if ben is None:
                    continue
                claimed = float(ben["sa"]) if typ != "IP" else float(ben["sa"])
                age_days = (BUS_DATE - notify).days
                stat = r.choices(["PD", "CL", "DC"], [85, 8, 7])[0] if age_days > 120 else r.choice(["RG", "AS", "PI", "AP", "PD"])
                if typ == "IP" and stat == "PD":
                    stat = "PD" if age_days > 900 else "AP"
                declined = stat == "DC"
                remedy = None
                if declined and r.random() < 0.4:
                    remedy, declined, stat = r.choice(["PR", "FP"]), False, "PD"
                admit = 0 if declined or stat in ("RG", "AS", "PI") else claimed * (0.7 if remedy == "PR" else 1)
                cl = dict(id=cid, policy=p, typ=typ, when=when, notify=notify, stat=stat, admit=admit, claimed=claimed,
                          ben=ben, remedy=remedy)
                self.claim_list.append(cl)

    def claim(self):
        r = self.rng("CLAIM.rows")
        causes = {"DT": ["NE", "CV", "RS", "AC", "OT"], "SI": ["NE", "CV", "NV", "MS"], "PS": ["NE"], "IP": ["MH", "MS", "AC"],
                  "WP": ["MH", "MS"], "MT": [None]}
        icd = {"NE": "C34", "CV": "I21", "RS": "J44", "NV": "G35", "MH": "F32", "MS": "M54", "AC": "S72", "OT": "R99"}
        self.clm_paid = {}
        for c in self.claim_list:
            p = c["policy"]
            cause = r.choice(causes[c["typ"]])
            decided = c["notify"] + timedelta(days=r.randint(10, 90)) if c["stat"] in ("AP", "DC", "PD", "CL") else None
            decided = decided if decided and decided <= BUS_DATE else None
            paid = c["admit"] if c["stat"] in ("PD", "CL") and c["typ"] != "IP" else 0
            self.clm_paid[c["id"]] = (decided, paid)
            claimant = p["app"]["owner"] if c["typ"] != "DT" else next((x for x in [p["app"]["life2"]] if x), p["app"]["owner"])
            yield [c["id"], f"KC{c['notify'].year % 100:02d}{c['id']:08d}", p["id"], (p["app"]["life1"] or p["app"]["owner"])["id"],
                   claimant["id"], c["typ"], c["when"], c["notify"], r.choice(["PH", "EM", "PT", "AV"]), cause, icd.get(cause),
                   c["stat"], self.user(r, "CA"), money(c["claimed"]), money(c["admit"]), money(paid), c["remedy"], decided,
                   decided + timedelta(days=r.randint(5, 30)) if decided and c["stat"] in ("CL", "DC") and decided + timedelta(days=30) <= BUS_DATE else None,
                   datetime.combine(c["notify"], datetime.min.time()) + timedelta(hours=10), datetime(2026, 11, 30, 18, 0)]

    def clm_ben(self):
        bid = 0
        for c in self.claim_list:
            bid += 1
            yield [bid, c["id"], c["ben"]["id"], self.benefits[c["ben"]["code"]]["id"], money(c["claimed"]),
                   money(c["admit"] if c["stat"] not in ("RG",) else 0), money(c["admit"]),
                   "DC" if c["stat"] == "DC" else ("PA" if c["remedy"] == "PR" else ("AD" if c["admit"] else None)),
                   "NP" if c["stat"] == "DC" else None]

    def clm_doc(self):
        r = self.rng("CLM_DOC")
        did = 0
        need = {"DT": ["CF", "DC", "ID", "BK", "GP"], "SI": ["CF", "MR", "ID", "BK"], "PS": ["CF", "MR"], "IP": ["CF", "MR", "PS", "ID", "BK"],
                "WP": ["CF", "MR"], "MT": ["CF", "ID", "BK"]}
        for c in self.claim_list:
            for k in need[c["typ"]]:
                did += 1
                rcvd = moment(r, min(BUS_DATE, c["notify"] + timedelta(days=r.randint(0, 40))))
                stat = r.choices(["OK", "RC", "RJ", "MS"], [80, 8, 4, 8])[0]
                yield [did, c["id"], k, f"{c['id']}_{k}.pdf" if stat != "MS" else None, r.randint(40_000, 3_000_000) if stat != "MS" else None,
                       "application/pdf" if stat != "MS" else None, rcvd if stat != "MS" else None, stat,
                       rcvd + timedelta(days=2) if stat == "OK" else None]

    def clm_asmt(self):
        r = self.rng("CLM_ASMT")
        aid = 0
        for c in self.claim_list:
            steps = ["AU", "CA"] + (["SA"] if c["claimed"] > 200_000 else []) + (["CM"] if c["typ"] in ("SI", "IP") and r.random() < 0.5 else [])
            for k, lvl in enumerate(steps, 1):
                aid += 1
                at = datetime.combine(min(BUS_DATE, c["notify"] + timedelta(days=k * 7)), datetime.min.time()) + timedelta(hours=11)
                yield [aid, c["id"], k, lvl, "DC" if c["stat"] == "DC" and k == len(steps) else ("PI" if c["stat"] == "PI" else "AD"),
                       money(c["admit"]) if k == len(steps) else None, None, self.user(r, "CA") if lvl != "AU" else None, at]

    def clm_investigation(self):
        r = self.rng("CLM_INVESTIGATION")
        iid = 0
        for c in self.claim_list:
            if r.random() > 0.06:
                continue
            iid += 1
            req = c["notify"] + timedelta(days=r.randint(5, 30))
            done = req + timedelta(days=r.randint(15, 90))
            yield [iid, c["id"], r.choice(["MR", "FI", "SI", "IM"]), min(req, BUS_DATE), done if done <= BUS_DATE else None,
                   r.choice(["NF", "NF", "ND", "IC", "FR"]) if done <= BUS_DATE else None, "Claims investigation partner",
                   money(r.randint(300, 4000)), None]

    def clm_income(self):
        r = self.rng("CLM_INCOME")
        self.income = []
        for c in self.claim_list:
            if c["typ"] != "IP" or c["admit"] <= 0:
                continue
            defer = {"IP_04": 4, "IP_08": 8, "IP_13": 13, "IP_26": 26, "IP_52": 52}.get(c["ben"]["code"], 26)
            start = c["when"] + timedelta(weeks=defer)
            end = start + timedelta(days=r.randint(60, 2000))
            monthly = float(c["ben"]["sa"])
            self.income.append(dict(claim=c, start=start, end=end, monthly=monthly))
            yield [c["id"], start, end if end <= BUS_DATE else None, money(monthly), "Y" if r.random() < 0.15 else "N",
                   "Y" if r.random() < 0.3 else "N", add_months(BUS_DATE, 3) if end > BUS_DATE else None]

    def clm_payment(self):
        r = self.rng("CLM_PAYMENT")
        pid = 0
        start = WINDOW["CLM_PAYMENT"]
        self.claim_pays = []
        for c in self.claim_list:
            decided, paid = self.clm_paid[c["id"]]
            if paid and decided and decided >= start:
                pid += 1
                at = datetime.combine(min(BUS_DATE, decided + timedelta(days=r.randint(1, 8))), datetime.min.time()) + timedelta(hours=14)
                self.claim_pays.append((at.date(), c, paid))
                yield [pid, at, c["id"], c["policy"]["id"], "LS", c["policy"]["app"]["owner"]["id"], money(paid), money(0), money(paid),
                       None, None, "CT", f"KLC{pid:012d}", "ST"]
        for inc in self.income:
            c = inc["claim"]
            m = 0
            while True:
                d = add_months(inc["start"], m)
                m += 1
                if d > BUS_DATE or d > inc["end"]:
                    break
                if d < start:
                    continue
                pid += 1
                gross = inc["monthly"]
                tax = gross * 0.28
                self.claim_pays.append((d, c, gross))
                yield [pid, datetime.combine(d, datetime.min.time()) + timedelta(hours=14), c["id"], c["policy"]["id"], "IB",
                       c["policy"]["app"]["owner"]["id"], money(gross), money(tax), money(gross - money(tax).__float__()),
                       add_months(d, -1), d - timedelta(days=1), "CT", f"KLC{pid:012d}", "ST"]

    # ------------------------------------------------------------------ LFRI
    def reinsurer(self):
        for code, name, _, cqs, ctry in R.REINSURERS:
            lei = ("KM00" + "".join(ch for ch in name.upper() if ch.isalpha()))[:16]
            lei = (lei + "0" * 16)[:16] + f"{(sum(map(ord, code)) % 9000) + 1000}"
            yield [code, name, lei, cqs, ctry, "N" if code == "TULL" else "Y"]

    def treaty(self):
        self.treaties = []
        rows = []
        tid = 0
        for yr0, yr1 in ((2005, 2014), (2015, 2019), (2020, 2024), (2025, None)):
            for typ, basis, scope, ret, bind, qs in (("SP", "RP", "DT,SI,TI", 500_000, 2_500_000, None),
                                                    ("QS", "RP", "DT,SI,IP", None, 1_500_000, 50),
                                                    ("CA", "OT", "DT,AD", None, None, None)):
                tid += 1
                code = f"L{typ}-{yr0}"
                self.treaties.append(dict(id=tid, typ=typ, start=date(yr0, 1, 1), end=date(yr1, 12, 31) if yr1 else None, qs=qs))
                rows.append([tid, code, typ, basis, scope, money(ret) if ret else None, money(bind) if bind else None,
                             money(qs) if qs else None, date(yr0, 1, 1), date(yr1, 12, 31) if yr1 else None])
        for extra in range(18 - len(rows)):
            tid += 1
            yr0 = 2005 + extra * 3
            self.treaties.append(dict(id=tid, typ="QS", start=date(yr0, 1, 1), end=date(yr0 + 2, 12, 31), qs=30))
            rows.append([tid, f"LFAC-{yr0}", "QS", "RP", "IP", None, money(750_000), money(30), date(yr0, 1, 1), date(yr0 + 2, 12, 31)])
        yield from rows

    def treaty_share(self):
        shares = {"SP": [("WREN", 50, "Y"), ("HALV", 30, "N"), ("CAIR", 20, "N")], "QS": [("HALV", 60, "Y"), ("NORT", 40, "N")],
                  "CA": [("CAIR", 70, "Y"), ("VANT", 30, "N")]}
        n = 0
        for t in self.treaties:
            for code, pct, lead in shares[t["typ"]]:
                if t["typ"] == "SP" and code == "WREN" and t["start"].year < 2015:
                    code = "NORT"
                n += 1
                if n > 30:
                    return
                yield [t["id"], code, money(pct), lead]

    def treaty_at(self, typ, d):
        return next((t for t in self.treaties if t["typ"] == typ and t["start"] <= d and (t["end"] is None or d <= t["end"])), None)

    def cession(self):
        cid = 0
        self.cessions = []
        for p in self.policies:
            for b in self.pol_bens.get(p["id"], []):
                if b["typ"] not in ("DT", "SI", "TI", "IP"):
                    continue
                sa = float(b["sa"])
                parts = []
                if sa > 500_000 and b["typ"] != "IP":
                    t = self.treaty_at("SP", p["issue"])
                    if t:
                        parts.append((t, sa - 500_000, "N"))
                if p["issue"] >= date(2015, 1, 1) and b["typ"] in ("DT", "SI", "IP") and p["fam"] in ("TA", "MP", "SI", "IP"):
                    t = self.treaty_at("QS", p["issue"])
                    if t:
                        parts.append((t, min(sa, 500_000) * t["qs"] / 100, "N"))
                for t, ceded, fac in parts:
                    cid += 1
                    stat = "AC" if p["status"] in ("IF", "PH") else ("CL" if p["status"] == "DC" else "TM")
                    c = dict(id=cid, policy=p, ben=b, treaty=t, ceded=ceded, stat=stat)
                    self.cessions.append(c)
                    yield [cid, b["id"], p["id"], t["id"], p["issue"], money(sa), money(sa - ceded), money(ceded), fac, stat, p["end"]]

    def cess_settlement(self):
        sid = 0
        start = WINDOW["CESS_SETTLEMENT"]
        quarters = []
        q = date(2024, 3, 31)
        while q <= BUS_DATE:
            quarters.append(q)
            q = month_end(add_months(q, 3))
        for c in self.cessions:
            p = c["policy"]
            for qe in quarters:
                if qe < p["issue"] or (p["end"] and qe - timedelta(days=92) > p["end"]):
                    continue
                sid += 1
                prem = c["ceded"] / 1000 * 0.9 * 3 / 12 * (1 + (BUS_DATE - p["issue"]).days / 36500)
                rec = c["ceded"] if c["stat"] == "CL" and p["end"] and qe - timedelta(days=92) < p["end"] <= qe else 0
                comm = prem * 0.15 if c["treaty"]["typ"] == "QS" else 0
                yield [sid, qe, c["id"], c["treaty"]["id"], money(prem), money(comm), money(rec), money(prem - comm - rec), f"BDX-{qe:%Y%m}-{c['treaty']['id']:03d}"]

    # ------------------------------------------------------------------ LFACC, LFCOM ledgers
    def gl_account(self):
        for code, name, cls, line, bal in R.GL_ACCOUNTS:
            yield [code, name, cls, line, bal, "Y"]

    def comm_ledger(self):
        r = self.rng("COMM_LEDGER")
        lid = 0
        start = WINDOW["COMM_LEDGER"]
        self.stmts = {}
        rows = []
        pct_in = {"TA": 110, "MP": 100, "WL": 90, "SI": 120, "IP": 130, "HC": 50, "SP": 4, "EN": 60, "PN": 3, "AN": 1.5, "GL": 5, "GI": 5}
        for p in self.policies:
            a = p["app"]
            if not a["agent"] or a["chnl"] in ("DS", "DR"):
                continue
            payee = (a["agent"]["id"], a["intmed"])
            annual = float(a["modal"] or 0) * 12 / FREQ_MONTHS.get(a["freq"], 12) if p["regular"] else float(a["single"] or 0)
            def add(month, typ, entry, base, pct):
                nonlocal lid
                lid += 1
                amt = base * pct / 100
                key = (payee, month)
                self.stmts.setdefault(key, []).append(amt)
                rows.append([lid, month, payee[0], payee[1], p["id"], typ, entry, money(base), money(pct, 4), money(amt),
                             None, datetime.combine(month, datetime.min.time()) + timedelta(days=4, hours=6)])
            first = date(p["issue"].year, p["issue"].month, 1)
            if first >= start and first <= BUS_DATE:
                add(first, "IN", "PD", annual, pct_in[p["fam"]] if p["regular"] else pct_in[p["fam"]])
            if p["lapse"] and (p["lapse"][1] - p["issue"]).days < 24 * 30.4:
                m = date(p["lapse"][1].year, p["lapse"][1].month, 1)
                if start <= m <= BUS_DATE:
                    left = 1 - (p["lapse"][1] - p["issue"]).days / (24 * 30.4)
                    add(m, "IN", "CB", -annual * left, pct_in[p["fam"]])
            if p["regular"]:
                for yr in range(2, 7):
                    m = date(add_months(p["issue"], 12 * (yr - 1)).year, add_months(p["issue"], 12 * (yr - 1)).month, 1)
                    if m < start or m > BUS_DATE or (p["end"] and m > p["end"]):
                        continue
                    add(m, "RN", "PD", annual, 3)
            if p["fam"] in ("SP", "PN") and p["id"] in self.unit_values:
                for yr in range(2024, 2027):
                    m = date(yr, 6, 1)
                    if m > BUS_DATE or m < p["issue"] or (p["end"] and m > p["end"]):
                        continue
                    add(m, "TR", "PD", self.unit_values[p["id"]], 0.5)
        # statement numbers
        self.stmt_no = {}
        for k, key in enumerate(sorted(self.stmts, key=lambda x: (x[1], x[0][0], x[0][1] or 0)), 1):
            self.stmt_no[key] = f"CS{key[1]:%y%m}{k:06d}"
        for row in rows:
            row[10] = self.stmt_no[((row[2], row[3]), row[1])]
            yield row

    def comm_stmt(self):
        for (payee, month), amts in sorted(self.stmts.items(), key=lambda x: self.stmt_no[x[0]]):
            gross = sum(a for a in amts if a > 0)
            back = -sum(a for a in amts if a < 0)
            paid = month_end(month) + timedelta(days=10)
            done = paid <= BUS_DATE
            yield [self.stmt_no[(payee, month)], month, payee[1], payee[0], money(gross), money(back), money(gross - back),
                   paid if done else None, f"KLM{self.stmt_no[(payee, month)]}" if done else None, "PD" if done else "IS"]

    def journal(self):
        """The life systems' postings, as the subledgers send them to the ledger: collections by run and product
        family, claims, commission statements, payouts, reinsurance by treaty and quarter, annuities by month. Each
        journal balances."""
        lid = 0
        jno = 0
        start = WINDOW["JOURNAL"]
        rev = {"TA": "410100", "MP": "410100", "WL": "410100", "SI": "410100", "IP": "410100", "HC": "410100",
               "SP": "410200", "EN": "410200", "PN": "410200", "AN": "410300", "GL": "410400", "GI": "410400"}
        def post(d, src, ref, lines, pol=None, grp=None):
            nonlocal lid, jno
            if d < start or d > BUS_DATE:
                return
            jno += 1
            no = f"J{d:%y%m%d}{jno:07d}"[:14]
            total_dr = sum(x[1] for x in lines)
            total_cr = sum(x[2] for x in lines)
            assert abs(total_dr - total_cr) < 0.005, (src, ref, total_dr, total_cr)
            for k, (acct, dr, cr) in enumerate(lines, 1):
                lid += 1
                yield [lid, d, no, k, acct, money(dr), money(cr), src, ref, pol, grp, f"{d:%Y-%m}",
                       datetime.combine(d, datetime.min.time()) + timedelta(hours=22, minutes=k)]
        for d in sorted(self.runs):
            by_fam = {}
            for x in self.runs[d]["items"]:
                if x["status"] == "PD":
                    f = x["policy"]["fam"]
                    by_fam.setdefault(f, [0.0, 0.0])
                    by_fam[f][0] += float(x["amt"])
                    by_fam[f][1] += float(x["levy"])
            for fam, (amt, levy) in sorted(by_fam.items()):
                amt, levy = float(money(amt)), float(money(levy))
                yield from post(d, "BI", f"RUN{self.runs[d]['id']}-{fam}", [("110100", amt + levy, 0), (rev[fam], 0, amt)] + ([("240100", 0, levy)] if levy else []))
        for d, c, amt in self.claim_pays:
            acct = {"DT": "510100", "SI": "510200", "PS": "510200", "IP": "510300", "WP": "510300", "MT": "510400"}[c["typ"]]
            amt = float(money(amt))
            yield from post(d, "CL", f"CLM{c['id']}", [(acct, amt, 0), ("110200", 0, amt)], c["policy"]["id"], c["policy"].get("group"))
        for (payee, month), amts in sorted(self.stmts.items(), key=lambda x: self.stmt_no[x[0]]):
            net = float(money(sum(amts)))
            d = month_end(month) + timedelta(days=10)
            if net > 0:
                yield from post(d, "CM", self.stmt_no[(payee, month)], [("520100", net, 0), ("110200", 0, net)])
        for po in self.payouts:
            g, t, n_ = float(po["gross"]), float(po["tax"]), float(po["net"])
            charge = float(money(g - t - n_))
            lines = [("510400", g, 0), ("110200", 0, n_)] + ([("240200", 0, t)] if t else []) + ([("420100", 0, charge)] if charge else [])
            yield from post(po["when"], "SV", f"PAY{po['id']}", lines, po["policy"]["id"], po["policy"].get("group"))
        monthly = {}
        for an in self.annuities:
            p = an["policy"]
            m = 0
            while True:
                d = add_months(an["first"], m)
                m += 1
                if d > BUS_DATE or (p["end"] and d > p["end"]):
                    break
                if d >= start:
                    monthly[date(d.year, d.month, 1)] = monthly.get(date(d.year, d.month, 1), 0) + an["annual"] / 12
        for mth, amt in sorted(monthly.items()):
            amt = float(money(amt))
            yield from post(mth + timedelta(days=0), "AN", f"ANN{mth:%Y%m}", [("510500", amt, 0), ("110200", 0, amt)])

    def val_snapshot(self):
        r = self.rng("VAL_SNAPSHOT")
        sid = 0
        months = []
        m = date(2025, 12, 31)
        while m <= BUS_DATE:
            months.append(m)
            m = month_end(add_months(m, 1))
        for p in self.policies:
            for me in months:
                if p["issue"] > me or (p["end"] and p["end"] <= me):
                    continue
                sid += 1
                prem = float(p["app"]["modal"] or 0) * 12
                sa = float(p["app"]["bens"][0][1] or 0)
                fund = self.unit_values.get(p["id"], 0.0)
                bel = fund * 0.98 + sa * 0.004 - prem * 2.5
                ra = abs(bel) * 0.06 + sa * 0.0005
                if p["onerous"]:
                    csm, loss = 0.0, prem * 0.3 + 10
                else:
                    csm, loss = max(prem * 1.8 + fund * 0.02, 1.0), 0.0
                yield [sid, me, p["id"], p["group"], money(fund), money(fund * 0.97 if p["fam"] in ("SP", "PN") else (sa * 0.3 if p["fam"] == "EN" else 0)),
                       money(bel), money(ra), money(csm), money(loss)]

    # ------------------------------------------------------------------ LFSVC, LFAUD
    def contact_log(self):
        r = self.rng("CONTACT_LOG")
        n = self.n("LFSVC.CONTACT_LOG")
        for cid in range(1, n + 1):
            p = r.choice(self.policies)
            at = moment(r, day(r, max(WINDOW["CONTACT_LOG"], p["issue"]), BUS_DATE))
            chnl = r.choices(["PH", "EM", "WC", "PT", "AV", "LT", "AP"], [45, 20, 10, 12, 4, 5, 4])[0]
            yield [cid, at, p["app"]["owner"]["id"], p["id"], chnl, "IN" if r.random() < 0.8 else "OU",
                   r.choices(["BL", "CL", "AL", "SV", "TX", "PN", "BR", "CM", "GN"], [25, 10, 20, 15, 5, 8, 4, 3, 10])[0],
                   r.randint(60, 1500) if chnl == "PH" else None, r.choices(["RS", "FU", "TR", "CB"], [70, 15, 10, 5])[0],
                   self.user(r, "CS"), "Y" if p["app"]["owner"]["vulnerable"] and r.random() < 0.5 else "N", None]

    def complaint(self):
        """Acknowledged within 5 business days and answered within 40 (CMPL_ACK_BDY, CMPL_FINAL_BDY); a few planted
        late, and logged."""
        r = self.rng("COMPLAINT")
        n = self.n("LFSVC.COMPLAINT")
        late = self.planted.setdefault("LFSVC.COMPLAINT", [])
        for cid in range(1, n + 1):
            p = r.choice(self.policies)
            claim = next((c for c in self.claim_list if c["policy"] is p), None)
            recv = day(r, max(p["issue"], date(2015, 1, 1)), BUS_DATE)
            ack = self.cal.add_business(recv, r.randint(1, 5))
            final = self.cal.add_business(recv, r.randint(8, 40))
            if r.random() < 0.03:
                ack = self.cal.add_business(recv, r.randint(6, 9))
                late.append(cid)
            elif r.random() < 0.01:
                final = self.cal.add_business(recv, r.randint(41, 55))
                late.append(cid)
            open_ = final > BUS_DATE
            outcome = None if open_ else r.choices(["UP", "PU", "NU", "WD"], [30, 25, 40, 5])[0]
            fspo = (not open_) and outcome == "NU" and r.random() < 0.1
            yield [cid, f"CM{cid:08d}", p["app"]["owner"]["id"], p["id"], claim["id"] if claim and r.random() < 0.3 else None,
                   recv, r.choice(["PH", "EM", "LT", "PT"]), r.choice(["SL", "CL", "SV", "BL", "CH", "IN", "DP"]),
                   ack if ack <= BUS_DATE else None, None if open_ else final, outcome,
                   money(r.choice([50, 100, 250, 500])) if outcome in ("UP", "PU") else money(0),
                   f"FSPO-{recv.year}-{r.randint(1000, 9999)}" if fspo else None, "OM" if fspo else ("OP" if open_ else "CL"),
                   self.user(r, "CO")]

    def audit_log(self):
        r = self.rng("AUDIT_LOG")
        n = self.n("LFAUD.AUDIT_LOG")
        tables = [("LFPOL", "POLICY"), ("LFPTY", "PARTY"), ("LFCLM", "CLAIM"), ("LFBIL", "PAY_METHOD"), ("LFPOL", "POL_BEN"), ("LFNB", "APPLICATION")]
        for lid in range(1, n + 1):
            schema, table = r.choice(tables)
            act = r.choices(["R", "U", "C", "D", "X"], [55, 30, 10, 2, 3])[0]
            at = moment(r, day(r, WINDOW["AUDIT_LOG"], BUS_DATE), 7, 22)
            yield [lid, at, self.user(r), act, schema, table, str(r.randint(1, max(1, len(self.policies)))),
                   json.dumps({"POL_STAT_CD": "IF"}) if act in ("U", "D") else None,
                   json.dumps({"POL_STAT_CD": "PH"}) if act in ("U", "C") else None,
                   f"192.0.2.{r.randint(1, 254)}", f"s{hashlib.sha256(str(lid // 20).encode()).hexdigest()[:30]}"]

    def pii_access_log(self):
        r = self.rng("PII_ACCESS_LOG")
        n = self.n("LFAUD.PII_ACCESS_LOG")
        for aid in range(1, n + 1):
            p = r.choice(self.parties)
            yield [aid, moment(r, day(r, WINDOW["PII_ACCESS_LOG"], BUS_DATE), 7, 21), self.user(r), p["id"],
                   r.choices(["VW", "SR", "EX", "PR"], [70, 25, 3, 2])[0], r.choices(["CS", "UW", "CL", "AU", "DS", "FR", "AC"], [50, 15, 15, 5, 3, 2, 10])[0],
                   r.choice(["PTY001", "POL010", "CLM020", "BIL030"]), 1 if r.random() < 0.97 else r.randint(2, 500), f"192.0.2.{r.randint(1, 254)}"]

    def dsr_request(self):
        """Answered within a month of receipt, or three where extended (GDPR, Article 12(3)); a few planted late, and
        logged."""
        r = self.rng("DSR_REQUEST")
        n = self.n("LFAUD.DSR_REQUEST")
        late = self.planted.setdefault("LFAUD.DSR_REQUEST", [])
        for did in range(1, n + 1):
            recv = day(r, date(2018, 5, 25), BUS_DATE)
            ext = r.random() < 0.08
            due = add_months(recv, 3 if ext else 1)
            done = recv + timedelta(days=r.randint(3, (due - recv).days))
            if r.random() < 0.02:
                done = due + timedelta(days=r.randint(1, 12))
                late.append(did)
            yield [did, r.choice(self.parties)["id"], r.choices(["AC", "RE", "ER", "RS", "PO", "OB"], [60, 15, 12, 3, 5, 5])[0],
                   recv, due, "Y" if ext else "N", done if done <= BUS_DATE else None,
                   r.choice(["FU", "FU", "PF", "RF"]) if done <= BUS_DATE else None, self.user(r, "CO")]

    # ------------------------------------------------------------------ KMLDG01, the portal
    def online_account(self):
        r = self.rng("online_account")
        n = self.n("LFDIG.online_account")
        owners = list({p["app"]["owner"]["id"]: p["app"]["owner"] for p in self.policies if not p["app"]["owner"]["org"]}.values())
        r.shuffle(owners)
        self.accounts = []
        for aid, p in enumerate(owners[:n], 1):
            reg = datetime.combine(day(r, max(date(2018, 4, 1), p["created"]), BUS_DATE), datetime.min.time()) + timedelta(hours=r.randint(7, 22))
            stat = r.choices(["AC", "PE", "LK", "CL"], [90, 3, 2, 5])[0]
            self.accounts.append(dict(id=aid, party=p, reg=reg))
            yield [aid, p["no"], f"{p['no'].lower()}@mail.example", f"$argon2id$v=19$m=65536,t=3,p=4${hashlib.sha256(str(aid).encode()).hexdigest()[:22]}",
                   r.random() < 0.55, stat, reg, reg + timedelta(days=r.randint(0, 400)) if stat == "AC" else None,
                   0 if stat != "LK" else 5, reg + timedelta(days=500) if stat == "LK" else None,
                   reg + timedelta(days=300) if stat == "CL" else None]

    def login_event(self):
        r = self.rng("login_event")
        n = self.n("LFDIG.login_event")
        for eid in range(1, n + 1):
            a = r.choice(self.accounts)
            at = datetime.combine(day(r, max(WINDOW["login_event"], a["reg"].date()), BUS_DATE), datetime.min.time()) + timedelta(seconds=r.randint(0, 86399))
            yield [eid, at, a["id"] if r.random() < 0.97 else None, r.choices(["OK", "PW", "MF", "LK"], [88, 8, 3, 1])[0],
                   f"198.51.100.{r.randint(1, 254)}", r.choice(["Mozilla/5.0 (Windows NT 10.0)", "Mozilla/5.0 (iPhone)", "Kestrelmoor Life app/4.2 (Android)"]),
                   hashlib.sha256(f"d{a['id'] % 977}".encode()).hexdigest()]

    def web_session(self):
        r = self.rng("web_session")
        for k in range(self.n("LFDIG.web_session")):
            staff = r.random() < 0.1
            created = datetime(2026, 11, 30, 8) + timedelta(seconds=r.randint(0, 50_000))
            yield [hashlib.sha256(f"session{k}".encode()).hexdigest(), None if staff else r.choice(self.accounts)["id"],
                   self.user(r) if staff else None, created, created + timedelta(hours=8), created + timedelta(minutes=r.randint(1, 300)),
                   f"203.0.113.{r.randint(1, 254)}"]

    def id_check(self):
        r = self.rng("id_check")
        n = self.n("LFDIG.id_check")
        for cid in range(1, n + 1):
            a = r.choice(self.accounts)
            yield [cid, a["id"], a["party"]["no"], r.choice(["RG", "AP", "CL", "AL", "PW"]), r.choice(["DL", "BV", "OT", "OT"]),
                   f"idv_{hashlib.sha256(str(cid).encode()).hexdigest()[:16]}", r.choices(["PS", "FL", "RF"], [92, 6, 2])[0],
                   money(r.uniform(60, 100)), a["reg"] + timedelta(days=r.randint(0, 400))]

    def quote(self):
        r = self.rng("quote")
        n = self.n("LFDIG.quote")
        listed = [p for p in self.products.values() if p["family"] in ("TA", "MP", "SI", "IP", "SP") and p["end"] is None]
        apps_direct = [a for a in self.apps if a["chnl"] == "DR" and a["dt"] >= date(2018, 4, 1)]
        self.quotes = []
        for qid in range(1, n + 1):
            prod = r.choice(listed)
            a = r.choice(self.accounts) if r.random() < 0.45 else None
            created = datetime.combine(day(r, date(2025, 12, 1), BUS_DATE), datetime.min.time()) + timedelta(seconds=r.randint(25_000, 80_000))
            stat = r.choices(["CA", "SV", "AP", "EX"], [55, 25, 8, 12])[0]
            app = r.choice(apps_direct) if stat == "AP" and apps_direct else None
            self.quotes.append(dict(id=qid, prod=prod, created=created))
            yield [qid, f"Q{qid:09d}", a["id"] if a else None, prod["code"], day(r, date(1960, 1, 1), date(2005, 1, 1)), r.random() < 0.15,
                   prod["family"] in ("TA", "MP") and r.random() < 0.3, r.choice([10, 15, 20, 25, 30]) if prod["family"] != "IP" else None,
                   "MO", money(r.uniform(12, 180)), stat, r.choice([None, "search", "comparison", "bank", "social"]),
                   app["no"] if app else None, created, created + timedelta(days=365)]

    def quote_benefit(self):
        r = self.rng("quote_benefit")
        for q in self.quotes:
            vid = self.version_at(q["prod"]["id"], q["created"].date())["id"]
            codes = self.ver_bens[vid][:1] + [c for c in self.ver_bens[vid][1:] if r.random() < 0.3]
            for code in codes:
                yield [q["id"], code, money(r.choice([100_000, 200_000, 300_000, 500_000]) if self.benefits[code]["typ"] != "UV" else 0), money(r.uniform(2, 90))]

    def app_draft(self):
        r = self.rng("app_draft")
        n = self.n("LFDIG.app_draft")
        for did in range(1, n + 1):
            a = r.choice(self.accounts)
            q = r.choice(self.quotes)
            started = q["created"] + timedelta(minutes=r.randint(1, 60))
            step = r.choices(["AP", "HL", "CV", "PY", "SG", "SB", "EX"], [15, 20, 10, 10, 5, 30, 10])[0]
            submitted = started + timedelta(minutes=r.randint(10, 90)) if step == "SB" else None
            yield [did, a["id"], q["id"], q["prod"]["code"], step, None if step in ("SB", "EX") else json.dumps({"step": step}),
                   started, started + timedelta(minutes=r.randint(1, 80)), submitted, started + timedelta(days=7), None]

    def e_signature(self):
        r = self.rng("e_signature")
        n = self.n("LFDIG.e_signature")
        for sid in range(1, n + 1):
            a = r.choice(self.accounts)
            purpose = r.choice(["AP", "MN", "AL", "CL", "DC"])
            yield [sid, a["id"], purpose, f"{purpose}-{sid:010d}", hashlib.sha256(f"doc{sid}".encode()).hexdigest(),
                   r.choices(["SES", "AES", "QES"], [70, 28, 2])[0], True, f"198.51.100.{r.randint(1, 254)}",
                   a["reg"] + timedelta(days=r.randint(0, 600))]

    def inquiry(self):
        r = self.rng("inquiry")
        n = self.n("LFDIG.inquiry")
        for iid in range(1, n + 1):
            a = r.choice(self.accounts)
            at = a["reg"] + timedelta(days=r.randint(0, 900))
            stat = r.choices(["OP", "AN", "CL"], [5, 25, 70])[0]
            yield [iid, a["id"], r.choice(["BL", "CL", "AL", "SV", "TX", "PT", "OT"]), "A question about my policy",
                   "Could you tell me when my next premium is due?", stat, at,
                   at + timedelta(hours=r.randint(2, 70)) if stat != "OP" else None, self.user(r, "CS") if stat != "OP" else None,
                   "Your next premium is collected on the date shown in your schedule." if stat != "OP" else None]

    def notification(self):
        r = self.rng("notification")
        n = self.n("LFDIG.notification")
        for nid in range(1, n + 1):
            a = r.choice(self.accounts)
            sent = datetime.combine(day(r, date(2026, 9, 1), BUS_DATE), datetime.min.time()) + timedelta(hours=r.randint(7, 21))
            pols = [p for p in self.policies if p["app"]["owner"] is a["party"]]
            yield [nid, a["id"], r.choice(["PD", "PF", "CL", "DC", "AL", "SC"]), r.choice(["AP", "EM", "SM"]),
                   pols[0]["no"] if pols and r.random() < 0.8 else None, "An update on your policy", sent,
                   sent + timedelta(hours=r.randint(1, 48)) if r.random() < 0.6 else None]

    def notice(self):
        for k in range(1, self.n("LFDIG.notice") + 1):
            pub = datetime(2018, 4, 1) + timedelta(days=k * 75)
            yield [k, f"Notice {k}: service update", "Our phone lines open at 8.30 from Monday to Friday.", k % 13 == 0, pub,
                   pub + timedelta(days=60) if k % 4 else None]

    def faq(self):
        cats = ["BL", "CL", "AL", "SV", "TX", "PT", "OT"]
        for k in range(1, self.n("LFDIG.faq") + 1):
            yield [k, cats[k % len(cats)], f"Question {k}", "The answer, in plain words.", k, k % 17 != 0]

    def product_listing(self):
        listed = [p for p in self.products.values() if p["end"] is None and p["family"] not in ("GL", "GI", "AN", "EN")][:14]
        for k, p in enumerate(listed, 1):
            yield [k, p["code"], R.PRODUCTS[p["id"] - 1][1], f"{R.PRODUCTS[p['id'] - 1][1]}, from Kestrelmoor Life.",
                   p["ages"][0], p["ages"][1], money(9.5 + k), k, max(p["start"], date(2018, 4, 1)), None]

    def cookie_consent(self):
        r = self.rng("cookie_consent")
        for cid in range(1, self.n("LFDIG.cookie_consent") + 1):
            yield [cid, hashlib.sha256(f"v{cid}".encode()).hexdigest(), r.random() < 0.55, r.random() < 0.3,
                   r.choice(["2021.1", "2023.2", "2025.1"]),
                   datetime.combine(day(r, date(2021, 6, 1), BUS_DATE), datetime.min.time()) + timedelta(seconds=r.randint(0, 86399))]
