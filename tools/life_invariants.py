"""Checks docs/adr/0010's invariants on the life company's generated rows, reading the CSV files as anyone would.

    python3 tools/life_invariants.py                     # life/data/sf0.01
    python3 tools/life_invariants.py --data /some/folder
    python3 tools/life_invariants.py --rerun             # also generates again and compares every file (invariant 10)

Prints a line an invariant with what it measured, and exits 1 if any fails.
"""

import argparse
import csv
import hashlib
import json
import subprocess
import sys
import tempfile
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "life" / "generate")]
from business_days import Calendar  # noqa: E402

BUS_DATE = date(2026, 11, 30)
WINDOW = date(2024, 1, 1)
GRACE = 30


def D(s):
    return date.fromisoformat(s[:10]) if s else None


def M(s):
    return Decimal(s) if s else Decimal(0)


def add_months(d, n):
    m = d.month - 1 + n
    y, m = d.year + m // 12, m % 12 + 1
    last = [31, 29 if y % 4 == 0 and (y % 100 or y % 400 == 0) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return date(y, m, min(d.day, last))


class Data:
    def __init__(self, root):
        self.root = root

    def __call__(self, key):
        db = "KMLDG01" if key.startswith("LFDIG") else "KMLIF01"
        with open(self.root / db / f"{key}.csv", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))


def check(data):  # noqa: C901 - one invariant a paragraph, in the ADR's order
    T = Data(data)
    results = []

    def say(n, ok, what):
        results.append(ok)
        print(f"{'ok  ' if ok else 'FAIL'} {n:>2}. {what}")

    policies = T("LFPOL.POLICY")
    pol = {p["POL_ID"]: p for p in policies}
    insts = T("LFBIL.PREM_INST")
    by_pol = defaultdict(list)
    for x in insts:
        by_pol[x["POL_ID"]].append(x)

    # 1. the schedule, and a status that agrees with it
    gaps, no_rows, early_lapse, paid_after, paid_to_wrong = [], [], [], [], []
    regular = [p for p in policies if p["PAY_FREQ_CD"] != "SP" and p["MODAL_PREM_AMT"]]
    step = {"MO": 1, "QT": 3, "HY": 6, "AN": 12}

    def schedule(p):
        """The due dates in the window a policy's commencement and collection day give, to its end."""
        start = D(p["COMMENCE_DT"])
        anchor = date(start.year, start.month, int(p["COLL_DAY"]))
        if anchor < start:
            anchor = add_months(anchor, 1)
        end = date(2026, 12, 31) if p["POL_STAT_CD"] in ("IF", "PH") else D(p["STAT_DT"])
        dues, k = [], 0
        while (d := add_months(anchor, k * step[p["PAY_FREQ_CD"]])) <= end:
            if d >= WINDOW:
                dues.append(d.isoformat())
            k += 1
        return dues
    hist_of = defaultdict(list)
    for h in T("LFPOL.POL_STAT_HIST"):
        hist_of[h["POL_ID"]].append(h)
    for p in regular:
        rows = sorted(by_pol.get(p["POL_ID"], []), key=lambda x: int(x["INST_NO"]))
        nos = [int(x["INST_NO"]) for x in rows]
        if nos and nos != list(range(nos[0], nos[0] + len(nos))):
            gaps.append(p["POL_NO"])
        if schedule(p) != [x["DUE_DT"] for x in rows]:
            no_rows.append(p["POL_NO"])
        if p["POL_STAT_CD"] == "LP" and D(p["STAT_DT"]) >= WINDOW + timedelta(days=62):
            unpaid = [x for x in rows if x["INST_STAT_CD"] == "RT" and D(x["DUE_DT"]) + timedelta(days=GRACE) < D(p["STAT_DT"])]
            if not unpaid:
                early_lapse.append(p["POL_NO"])
            if any(x["INST_STAT_CD"] == "PD" and D(x["DUE_DT"]) > D(p["STAT_DT"]) for x in rows):
                paid_after.append(p["POL_NO"])
        if p["POL_STAT_CD"] == "IF" and rows:
            back = [D(h["CHG_TS"]) for h in hist_of.get(p["POL_ID"], []) if h["STAT_RSN_CD"] == "RI"]
            first_unpaid = next((D(x["DUE_DT"]) for x in rows if x["INST_STAT_CD"] not in ("PD", "HL")
                                 and not (back and D(x["DUE_DT"]) < max(back))), None)
            if first_unpaid and first_unpaid != D(p["PAID_TO_DT"]):
                paid_to_wrong.append(p["POL_NO"])
    say(1, not (gaps or no_rows or early_lapse or paid_after or paid_to_wrong),
        f"schedules of {len(regular):,} regular-premium policies: {len(gaps)} with a gap, {len(no_rows)} apart from "
        f"their commencement and collection day, {len(early_lapse)} lapsed inside the grace, {len(paid_after)} paid after the lapse, "
        f"{len(paid_to_wrong)} paid-to dates apart from the schedule")

    # 2. persistency
    hist = defaultdict(list)
    for h in T("LFPOL.POL_STAT_HIST"):
        hist[h["POL_ID"]].append(h)

    def persisted(p, months):
        issue = D(p["ISSUE_DT"])
        at = add_months(issue, months)
        if at > BUS_DATE:
            return None
        end = D(p["STAT_DT"])
        if p["POL_STAT_CD"] in ("DC", "MT", "EX") and end <= at:
            return None                       # left by death or maturity: out of the count
        if p["POL_STAT_CD"] in ("LP", "SR", "CO") and end <= at:
            return False
        return True

    cohort = [p for p in regular if D(p["ISSUE_DT"]) >= date(2010, 1, 1)]
    rates = {}
    for months in (13, 25):
        seen = [x for x in (persisted(p, months) for p in cohort) if x is not None]
        rates[months] = sum(seen) / len(seen) if seen else 0
    lapses = [p for p in regular if p["POL_STAT_CD"] == "LP"]
    early = sum(1 for p in lapses if D(p["STAT_DT"]) <= add_months(D(p["ISSUE_DT"]), 36))
    share = early / len(lapses) if lapses else 0
    say(2, 0.85 <= rates[13] <= 0.90 and 0.76 <= rates[25] <= 0.82 and share >= 0.5,
        f"persistency {rates[13]:.1%} at 13 months, {rates[25]:.1%} at 25; {share:.0%} of {len(lapses):,} lapses in "
        f"the first three years")

    # 3. returns carry a reason; each run's count and control sum are its instalments'
    no_reason = sum(1 for x in insts if x["INST_STAT_CD"] == "RT" and not x["RETURN_RSN_CD"])
    in_run = defaultdict(list)
    for x in insts:
        if x["COLL_RUN_ID"]:
            in_run[x["COLL_RUN_ID"]].append(x)
    runs = T("LFBIL.COLL_RUN")
    off = 0
    for run in runs:
        xs = in_run.get(run["COLL_RUN_ID"], [])
        ret = [x for x in xs if x["INST_STAT_CD"] == "RT"]
        if (int(run["TXN_CNT"]), M(run["CTRL_SUM_AMT"]), int(run["RETURN_CNT"]), M(run["RETURN_AMT"])) != \
                (len(xs), sum((M(x["DUE_AMT"]) for x in xs), Decimal(0)), len(ret), sum((M(x["DUE_AMT"]) for x in ret), Decimal(0))):
            off += 1
    say(3, no_reason == 0 and off == 0,
        f"{sum(1 for x in insts if x['INST_STAT_CD'] == 'RT'):,} returned debits, {no_reason} with no reason; "
        f"{len(runs):,} collection runs, {off} whose count or control sum is not their instalments'")

    # 4. units never below zero, priced at the day's fund price
    prices = {(r["FUND_CD"], r["PRICE_DT"]): M(r["UNIT_PRICE"]) for r in T("LFPRD.FUND_PRICE")}
    txns = T("LFPOL.UNIT_TXN")
    unpriced = sum(1 for t in txns if prices.get((t["FUND_CD"], t["TXN_DT"])) != M(t["UNIT_PRICE"]))
    held, negative = defaultdict(Decimal), set()
    young = {k for k, p in pol.items() if D(p["ISSUE_DT"]) >= date(2023, 1, 1)}
    for t in sorted(txns, key=lambda t: (t["TXN_DT"], int(t["TXN_ID"]))):
        if t["POL_ID"] in young:
            k = (t["POL_ID"], t["FUND_CD"])
            held[k] += M(t["UNIT_CNT"])
            if held[k] < Decimal("-0.0001"):
                negative.add(k)
    say(4, unpriced == 0 and not negative,
        f"{len(txns):,} unit transactions, {unpriced} not at the day's price; {len(negative)} holdings below zero "
        f"(policies issued since the window opened)")

    # 5. above retention ceded; above the binding limit underwritten by the reinsurer
    btyp = {b["BEN_ID"]: b["BEN_TYP_CD"] for b in T("LFPRD.BENEFIT")}
    treaties = T("LFRI.TREATY")
    cess = defaultdict(list)
    for c in T("LFRI.CESSION"):
        cess[c["POL_BEN_ID"]].append(c)
    ri_apps = {d["APP_ID"] for d in T("LFNB.UW_DECISION") if d["DECISION_LVL_CD"] == "RI"}
    uncovered, unbound, above = 0, 0, 0
    for b in T("LFPOL.POL_BEN"):
        p = pol[b["POL_ID"]]
        typ, sa, issue = btyp[b["BEN_ID"]], M(b["SA_AMT"]), D(p["ISSUE_DT"])
        live = [t for t in treaties if typ in t["BEN_TYP_SCOPE"].split(",") and D(t["START_DT"]) <= issue
                and (not t["END_DT"] or issue <= D(t["END_DT"]))]
        for t in live:
            if t["RETENTION_AMT"] and sa > M(t["RETENTION_AMT"]):
                above += 1
                if not any(c["TREATY_ID"] == t["TREATY_ID"] and M(c["CEDED_AMT"]) == sa - M(t["RETENTION_AMT"])
                           for c in cess.get(b["POL_BEN_ID"], [])):
                    uncovered += 1
        limits = [M(t["BIND_LIMIT_AMT"]) for t in live if t["BIND_LIMIT_AMT"]]
        if limits and sa > min(limits) and p["APP_ID"] not in ri_apps and typ != "IP":
            unbound += 1
    say(5, uncovered == 0 and unbound == 0 and above > 0,
        f"{above} benefits above a treaty's retention, {uncovered} of them not ceded the excess; {unbound} above the "
        f"binding limit with no reinsurer's decision ({len(ri_apps)} applications decided by a reinsurer)")

    # 6. journals balance, and the month's postings tie to their sources
    jr = T("LFACC.JOURNAL")
    by_j = defaultdict(lambda: [Decimal(0), Decimal(0)])
    bi, cl = defaultdict(Decimal), defaultdict(Decimal)
    for l in jr:
        by_j[l["JRNL_NO"]][0] += M(l["DR_AMT"])
        by_j[l["JRNL_NO"]][1] += M(l["CR_AMT"])
        if l["JRNL_SRC_CD"] == "BI" and l["ACCT_CD"] == "110100":
            bi[l["PERIOD_CD"]] += M(l["DR_AMT"])
        if l["JRNL_SRC_CD"] == "CL":
            cl[l["PERIOD_CD"]] += M(l["DR_AMT"])
    unbalanced = sum(1 for dr, cr in by_j.values() if dr != cr)
    src_bi, src_cl = defaultdict(Decimal), defaultdict(Decimal)
    for x in insts:
        if x["INST_STAT_CD"] == "PD" and D(x["PAID_DT"]) >= WINDOW:
            src_bi[x["PAID_DT"][:7]] += M(x["PAID_AMT"]) + M(x["LEVY_AMT"])
    for c in T("LFCLM.CLM_PAYMENT"):
        if D(c["PAID_TS"]) >= WINDOW:
            src_cl[c["PAID_TS"][:7]] += M(c["GROSS_AMT"])
    untied = [m for m in sorted(set(bi) | set(src_bi)) if bi[m] != src_bi[m]] + \
             [m for m in sorted(set(cl) | set(src_cl)) if cl[m] != src_cl[m]]
    say(6, unbalanced == 0 and not untied,
        f"{len(by_j):,} journals, {unbalanced} not balanced; collections and claims tied month by month "
        f"({len(set(bi))} months), {len(untied)} months apart{': ' + ', '.join(untied[:4]) if untied else ''}")

    # 7. snapshots in their policy's group; onerous groups with a loss component and no CSM
    groups = {g["GRP_ID"]: g for g in T("LFACC.IFRS17_GROUP")}
    snaps = T("LFACC.VAL_SNAPSHOT")
    wrong_grp = sum(1 for s in snaps if s["GRP_ID"] != pol[s["POL_ID"]]["IFRS17_GRP_ID"])
    onerous = [s for s in snaps if groups[s["GRP_ID"]]["PROFIT_GRP_CD"] == "ON"]
    bad_on = sum(1 for s in onerous if M(s["CSM_AMT"]) != 0 or M(s["LOSS_COMP_AMT"]) <= 0)
    say(7, wrong_grp == 0 and bad_on == 0 and onerous,
        f"{len(snaps):,} snapshots, {wrong_grp} outside their policy's group; {len(onerous):,} in onerous groups, "
        f"{bad_on} with a CSM or no loss component")

    # 8. unisex rates since 21 December 2012; no genetic test; exit tax at the rate of the payout's day
    vers = {v["VER_ID"]: v for v in T("LFPRD.PROD_VER")}
    gendered = sum(1 for r in T("LFPRD.PREM_RATE")
                   if D(vers[r["VER_ID"]]["EFF_FROM_DT"]) >= date(2012, 12, 21) and r["RATE_GENDER_CD"] != "U")
    genetic = sum(1 for q in T("LFNB.DISCL_QUESTION") if "genetic" in q["QUESTION_TXT"].lower())
    params = [r for r in T("LFREF.BUS_PARM") if r["PARM_CD"] == "EXIT_TAX_RT"]

    def exit_rate(d):
        for r in params:
            if D(r["EFF_FROM_DT"]) <= d and (not r["EFF_TO_DT"] or d <= D(r["EFF_TO_DT"])):
                return M(r["PARM_VAL"]) / 100
        return Decimal(0)
    surr = T("LFPOL.SURRENDER")
    taxed_wrong = sum(1 for s in surr
                      if abs(M(s["EXIT_TAX_AMT"]) - (M(s["GAIN_AMT"]) * exit_rate(D(s["EFF_DT"]))).quantize(Decimal("0.01"))) > Decimal("0.01"))
    say(8, gendered == 0 and genetic == 0 and taxed_wrong == 0,
        f"{gendered} rates by gender since 21 December 2012; {genetic} questions on a genetic test; "
        f"{taxed_wrong} of {len(surr):,} payouts taxed at another rate")

    # 9. timelines, but for the planted ones
    planted = json.loads((data / "planted.json").read_text())
    cal = Calendar(date(2005, 1, 1), date(2027, 12, 31))

    def bdays(a, b):
        n, d = 0, a
        while d < b:
            d += timedelta(days=1)
            n += d in cal.business_set
        return n
    late_c = {c["CMPL_ID"] for c in T("LFSVC.COMPLAINT")
              if (c["ACK_DT"] and bdays(D(c["RECV_DT"]), D(c["ACK_DT"])) > 5)
              or (c["FINAL_RESP_DT"] and bdays(D(c["RECV_DT"]), D(c["FINAL_RESP_DT"])) > 40)}
    late_d = {d["DSR_ID"] for d in T("LFAUD.DSR_REQUEST") if d["DONE_DT"] and D(d["DONE_DT"]) > D(d["DUE_DT"])}
    pc = {str(i) for i in planted.get("LFSVC.COMPLAINT", [])}
    pd = {str(i) for i in planted.get("LFAUD.DSR_REQUEST", [])}
    stray_c, stray_d = late_c - pc, late_d - pd
    say(9, not stray_c and not stray_d and late_c,
        f"{len(late_c)} complaints and {len(late_d)} data subject requests late; {len(stray_c) + len(stray_d)} of "
        f"them not planted and logged")
    return all(results)


def digest(folder):
    h = hashlib.sha256()
    for f in sorted(folder.rglob("*")):
        if f.is_file():
            h.update(str(f.relative_to(folder)).encode())
            h.update(f.read_bytes())
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data", type=Path, default=ROOT / "life" / "data" / "sf0.01")
    ap.add_argument("--rerun", action="store_true")
    ap.add_argument("--sf", type=float, default=0.01)
    ap.add_argument("--seed", type=int, default=20261130)
    a = ap.parse_args()
    ok = check(a.data)
    if a.rerun:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, str(ROOT / "tools" / "life_generate.py"), "--sf", f"{a.sf:g}", "--seed",
                            str(a.seed), "--out", tmp], check=True, stdout=subprocess.DEVNULL)
            same = digest(a.data) == digest(Path(tmp))
        print(f"{'ok  ' if same else 'FAIL'} 10. generated again, the files are {'the same' if same else 'not the same'}"
              f" byte for byte")
        ok = ok and same
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
