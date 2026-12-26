"""Generates Kestrelmoor Life's rows at a scale factor, as CSV a table (life/data/SF/DATABASE/SCHEMA.TABLE.csv).

    python3 tools/life_generate.py                 # SF 0.01, seed 20261130
    python3 tools/life_generate.py --sf 0.1 --seed 7 --out /some/folder

The same scale factor and seed give the same files, byte for byte. Every row is checked against life/model before
it is written: its types and lengths, not null, keys and unique columns, codes, and references (declared and
logical). The rules of the world are in life/generate/world.py; docs/adr/0010 says what holds.
"""

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "life" / "model"), str(ROOT / "life" / "generate")]

import life_model as L  # noqa: E402
from codes import CODES  # noqa: E402
from engine import Model, Writer  # noqa: E402
from world import World  # noqa: E402

# the order the tables are made in: each reads what an earlier one left in the world
STEPS = """
LFREF.CODE_GRP LFREF.CODE LFREF.COUNTY LFREF.STAFF_USER LFREF.USER_CRED LFREF.BUS_DAY LFREF.BUS_PARM LFREF.BATCH_RUN
LFPRD.PRODUCT LFPRD.PROD_VER LFPRD.BENEFIT LFPRD.PROD_BEN LFPRD.PREM_RATE LFPRD.RISK_TABLE LFPRD.RISK_RATE
LFPRD.UW_RULE LFPRD.SV_FACTOR LFPRD.BONUS_RATE LFPRD.FUND LFPRD.FUND_PRICE LFPRD.PROD_DOC
LFAGY.ORG_UNIT LFAGY.INTERMEDIARY LFAGY.AGENT LFAGY.AGT_ASSIGN_HIST LFAGY.SALES_TARGET LFCOM.COMM_SCALE
LFPTY.PARTY LFPTY.PTY_ADDR LFPTY.PTY_CONTACT LFPTY.PTY_CONSENT LFPTY.ORG_PARTY LFPTY.PTY_RELATION LFPTY.PTY_CHG_HIST
:simulate :instalments
LFNB.APPLICATION LFNB.APP_BEN LFNB.APP_PARTY LFNB.DISCL_QUESTION LFNB.DISCLOSURE LFNB.MED_EVIDENCE LFNB.UW_DECISION
LFACC.IFRS17_GROUP LFACC.GL_ACCOUNT
LFPOL.POLICY LFPOL.POL_PARTY LFPOL.POL_BEN LFPOL.POL_FUND LFPOL.UNIT_TXN LFPOL.POL_BONUS LFPOL.POL_STAT_HIST
LFPOL.POL_ALTERATION LFPOL.POL_LOAN LFPOL.LOAN_TXN LFPOL.SURRENDER LFPOL.REINSTATEMENT LFPOL.DOC_ISSUE
LFPOL.ANNUITY LFPOL.ANNUITY_PMT LFPOL.POL_PENSION LFPOL.SCHEME_MEMBER
LFBIL.PAY_METHOD LFBIL.COLL_RUN LFBIL.PREM_INST LFBIL.ONLINE_PAYMENT LFBIL.PREM_REFUND LFBIL.ARREARS_NOTICE
:claims LFCLM.CLAIM LFCLM.CLM_BEN LFCLM.CLM_DOC LFCLM.CLM_ASMT LFCLM.CLM_INVESTIGATION LFCLM.CLM_INCOME LFCLM.CLM_PAYMENT
LFRI.REINSURER LFRI.TREATY LFRI.TREATY_SHARE LFRI.CESSION LFRI.CESS_SETTLEMENT
LFCOM.COMM_LEDGER LFCOM.COMM_STMT LFACC.JOURNAL LFACC.VAL_SNAPSHOT
LFSVC.CONTACT_LOG LFSVC.COMPLAINT LFAUD.AUDIT_LOG LFAUD.PII_ACCESS_LOG LFAUD.DSR_REQUEST
LFDIG.online_account LFDIG.login_event LFDIG.web_session LFDIG.id_check LFDIG.quote LFDIG.quote_benefit
LFDIG.app_draft LFDIG.e_signature LFDIG.inquiry LFDIG.notification LFDIG.notice LFDIG.faq LFDIG.product_listing
LFDIG.cookie_consent
""".split()


def write_order(model):
    """The tables, each after every table it refers to (a table referring to itself is checked at its end)."""
    deps = {k: {c.ref.rsplit(".", 1)[0].upper() for c in t.columns if c.ref} - {k} for k, t in model.tables.items()}
    done, order = set(), []
    while len(order) < len(deps):
        ready = [k for k in model.order if k not in done and deps[k] <= done]
        if not ready:
            raise ValueError(f"references go round: {sorted(set(deps) - done)}")
        for k in ready:
            done.add(k)
            order.append(k)
    return order


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sf", type=float, default=0.01)
    ap.add_argument("--seed", type=int, default=20261130)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    out = a.out or ROOT / "life" / "data" / f"sf{a.sf:g}"
    model = Model(L.TABLES)
    missing = set(model.order) - {s.upper() for s in STEPS if not s.startswith(":")}
    if missing:
        raise SystemExit(f"no step makes {sorted(missing)}")
    world = World(a.sf, a.seed, lambda key: L.rows_at(L.BY_KEY[key.upper()], a.sf))
    started = time.time()
    rows = {}
    for step in STEPS:
        if step.startswith(":"):
            getattr(world, step[1:])()
            continue
        name = step.split(".", 1)[1].lower()
        made = getattr(world, name)(CODES) if name in ("code_grp", "code") else getattr(world, name)()
        rows[step.upper()] = list(made)
    writer = Writer(model, out, {}, CODES)
    total = 0
    for key in write_order(model):
        total += writer.table(key, rows.pop(key))
    planted = {k: v for k, v in world.planted.items() if v}
    (out / "planted.json").write_text(json.dumps(planted, indent=1) + "\n")
    print(f"life SF {a.sf:g}, seed {a.seed}: {len(writer.counts)} tables, {total:,} rows in {time.time() - started:.0f}s "
          f"-> {out}")


if __name__ == "__main__":
    main()
