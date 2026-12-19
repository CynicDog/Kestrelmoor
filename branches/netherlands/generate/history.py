"""Kestrelmoor's Rotterdam marine cargo book, grown around the 2025 bordereau that generate/seed.py starts from.

The fuzzydocs world (fixtures/insurer/world/facts.json) gives the frame: marine cargo is written through brokers
at the Netherlands branch, the book runs from 2023, and 2025 had a fire in a container stack at a Rotterdam
terminal on 19 August and two general-average cases. Everything else here is made up, with its own fixed random
seed, so that the 2025 certificates and claims seed.py makes keep every value they had.

grow(certs, claims) returns the assureds, their open covers, every certificate and claim (the 2025 ones first,
unchanged but for the new columns), the claims' ledger, and the euro's exchange rates.

A few things are left in on purpose, because a report has to deal with them:
  - exchange rates on business days only (no weekends, no TARGET holidays);
  - a cover with no certificates (Kralingen's first, from 1 December 2025);
  - a certificate written three days after its cover expired;
  - a claim's RESERVE column that was never filled, while its ledger says the claim is closed.
"""
import random
from datetime import date, datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP

ASOF = date(2025, 12, 31)
CENT = Decimal("0.01")

GOODS = {  # HS code: goods, as the 2025 bordereau names them
    "0803": "Bananas, fresh", "0901": "Coffee", "2204": "Wine of fresh grapes",
    "3004": "Medicaments in measured doses", "6203": "Men's suits and trousers", "8418": "Refrigerators and freezers",
    "8471": "Computers and units thereof", "8517": "Telephone sets and network equipment",
    "8708": "Parts of motor vehicles", "9403": "Furniture",
}
SECTOR = {"0803": "Fresh produce", "0901": "Coffee and tea", "2204": "Wine and spirits", "3004": "Pharmaceuticals",
          "6203": "Apparel", "8418": "Appliances", "8471": "Electronics", "8517": "Electronics",
          "8708": "Automotive parts", "9403": "Furniture"}

# One euro assured for each HS code and broker, so that every 2025 certificate finds its cover; then the assureds
# whose covers are in dollars or sterling, and Kralingen's first. All names are made up.
EURO_ASSUREDS = {
    "0803": ["Vliethoek Fruit Import B.V.", "Maasoever Versgroep B.V.", "Brielse Rijperij B.V."],
    "0901": ["Koffiebranderij Van 't Haagje B.V.", "Kilbrittain Coffee Roasters Ltd", "Café Grenat Négoce SPRL"],
    "2204": ["Wijnkoperij De Kreek B.V.", "Glenmaddy Wine Merchants Ltd", "Weinhaus Ostermoor GmbH"],
    "3004": ["Pharmalaan Logistiek B.V.", "Gannetstone Pharma Distribution Ltd", "Hafenapotheke Nord GmbH"],
    "6203": ["Atelier Rijnmond Kleding B.V.", "Ballydonagh Tailoring Ltd", "Modehaus Elbbrücke GmbH"],
    "8418": ["Koelhuis Pernis Techniek B.V.", "Frostline Appliances Ireland Ltd", "Kühltechnik Vierlanden GmbH"],
    "8471": ["Datahaven Systems B.V.", "Corrigeen Computing Ltd", "Rechnerwerk Altona GmbH"],
    "8517": ["Netwerkhuis Schiebroek B.V.", "Lissadell Telecom Supplies Ltd", "Funktechnik Harburg GmbH"],
    "8708": ["Onderdelen Centrale Botlek B.V.", "Ardnacrusha Auto Parts Ltd", "Fahrzeugteile Wilhelmsburg GmbH"],
    "9403": ["Meubelhuis De Esch B.V.", "Inishbeg Furniture Ltd", "Möbelwerk Bergedorf GmbH"],
}
BROKER_ORDER = ["WAALHV", "DELFSH", "NMAAS"]
COUNTRY = {"B.V.": "NL", "Ltd": "IE", "GmbH": "DE", "SPRL": "BE"}
FOREIGN_ASSUREDS = [  # name, country, HS, currency, broker, port of loading
    ("Hudson Reach Trading Corp", "US", "8471", "USD", "WAALHV", "USNYC"),
    ("Bayonne Coffee Importers Inc", "US", "0901", "USD", "DELFSH", "USNYC"),
    ("Delmarva Medical Logistics Inc", "US", "3004", "USD", "NMAAS", "USNYC"),
    ("Lakeshore Drivetrain Supply Inc", "US", "8708", "USD", "WAALHV", "USNYC"),
    ("Thamesmead Wine Shippers Ltd", "GB", "2204", "GBP", "DELFSH", "GBFXT"),
    ("Mersey Quay Apparel Ltd", "GB", "6203", "GBP", "NMAAS", "GBFXT"),
]
NEWCOMER = ("Kralingse Plas Bloemen B.V.", "NL", "Cut flowers")  # Kralingen's first cover, no certificates yet

ROUTES = [("ZADUR", "NLRTM", 20), ("IEDUB", "NLRTM", 19), ("TRMER", "NLRTM", 16), ("CNSHA", "NLRTM", 15),
          ("SGSIN", "NLRTM", 15), ("USNYC", "NLRTM", 15), ("BRSSZ", "NLRTM", 13), ("KRPUS", "NLRTM", 12),
          ("DEHAM", "NLRTM", 12), ("INNSA", "NLRTM", 11), ("IEORK", "NLRTM", 10), ("IEDUB", "IEORK", 5),
          ("BRSSZ", "IEDUB", 5), ("TRMER", "DEHAM", 4), ("ZADUR", "DEHAM", 4), ("TRMER", "IEDUB", 4),
          ("ZADUR", "IEORK", 4), ("IEORK", "IEDUB", 4), ("KRPUS", "DEHAM", 3), ("SGSIN", "DEHAM", 3),
          ("USNYC", "IEORK", 3), ("CNSHA", "IEDUB", 2), ("INNSA", "IEORK", 2)]
INCOTERMS = ["FCA"] * 42 + ["DAP"] * 41 + ["CIF"] * 40 + ["CIP"] * 40 + ["FOB"] * 36 + ["EXW"] * 30
VESSELS = ["MV Kestrel Dawn", "MV Gannet Quay", "MV Maaskade", "MV Waalhaven Trader", "MV Brielle Spirit",
           "MV Lekhaven", "MV Merwe Express", "MV Kinsale Star", "MV Elbe Courier", "MV Santos Breeze"]
REMARKS = ["Fumigated before loading", "Shipper's load and count", "Temperature log attached",
           "Part shipment, 1 of 2", "Survey on arrival requested", "Lashing certificate on file"]
CAUSES = ["Water ingress", "Theft", "Reefer failure", "Container dropped", "Heavy weather", "Pilferage",
          "Shortage on delivery", "Wet damage", "Contamination"]
HANDLERS = ["JVDBERG", "MDEJONG", "SBAKKER", "PVISSER", "AOSHEA", "KDEVRIES", "LMURPHY"]
SUMS = [12900, 25500, 38600, 50800, 59400, 66800, 71900, 77700, 86400, 98200, 112600, 126300, 141500, 157400,
        171000, 188100, 214800, 254700, 301200, 358800, 446300, 562000, 801100, 1222700]  # the 2025 spread
YEAR_SIZE = {2023: 560, 2024: 640, 2025: 420}  # certificates made here; 2025 adds to the bordereau's 229
GROWTH = {2023: Decimal("0.93"), 2024: Decimal("0.97"), 2025: Decimal("1.00")}


def money(x):
    return Decimal(x).quantize(CENT, rounding=ROUND_HALF_UP)


def target_holidays(year):
    """The TARGET2 closing days: 1 January, Good Friday, Easter Monday, 1 May, 25 and 26 December."""
    a, b, c = year % 19, year // 100, year % 100
    d, e = b // 4, b % 4
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    m = (32 + 2 * e + 2 * i - h - k) % 7
    n = (a + 11 * h + 22 * m) // 451
    month = (h + m - 7 * n + 114) // 31
    day = (h + m - 7 * n + 114) % 31 + 1
    easter = date(year, month, day)
    return {date(year, 1, 1), easter - timedelta(days=2), easter + timedelta(days=1), date(year, 5, 1),
            date(year, 12, 25), date(year, 12, 26)}


def rates(rnd):
    out = []
    level = {"USD": 1.0666, "GBP": 0.8865}
    drift = {"USD": 0.00002, "GBP": -0.00002}
    sigma = {"USD": 0.0035, "GBP": 0.0022}
    closed = set().union(*(target_holidays(y) for y in (2023, 2024, 2025)))
    day = date(2023, 1, 2)
    while day <= ASOF:
        if day.weekday() < 5 and day not in closed:
            for cur in ("GBP", "USD"):
                level[cur] *= 1 + drift[cur] + rnd.gauss(0, sigma[cur])
                out.append({"RATE_DT": day.isoformat(), "CURRENCY_CD": cur,
                            "PER_EUR": f"{Decimal(level[cur]).quantize(Decimal('0.0001')):.6f}"})
        day += timedelta(days=1)
    return out


def grow(certs, claims):
    rnd = random.Random(20230101)

    # the assureds: euro ones first, one for each HS code and broker
    assureds, profile = [], {}
    n = 100
    for hs, names in EURO_ASSUREDS.items():
        for broker, name in zip(BROKER_ORDER, names):
            n += 1
            country = COUNTRY[name.split()[-1]]
            since = date(rnd.choice([2009, 2012, 2015, 2018, 2020, 2021, 2022]), rnd.randint(1, 12), 1)
            if broker == "NMAAS" and since < date(2021, 10, 1):
                since = date(2021, 10, 1)  # the broker was appointed on 30 September 2021
            assureds.append({"ASSURED_ID": n, "ASSURED_NM": name, "COUNTRY_CD": country, "SECTOR": SECTOR[hs],
                             "SINCE_DT": since.isoformat()})
            profile[n] = {"hs": hs, "broker": broker, "currency": "EUR", "pol": None,
                          "anniversary": rnd.choice([1, 1, 1, 1, 4, 7, 10])}
    for name, country, hs, currency, broker, pol in FOREIGN_ASSUREDS:
        n += 1
        assureds.append({"ASSURED_ID": n, "ASSURED_NM": name, "COUNTRY_CD": country, "SECTOR": SECTOR[hs],
                         "SINCE_DT": date(2022, rnd.choice([1, 4, 7]), 1).isoformat()})
        profile[n] = {"hs": hs, "broker": broker, "currency": currency, "pol": pol, "anniversary": 1}
    n += 1
    newcomer = n
    assureds.append({"ASSURED_ID": n, "ASSURED_NM": NEWCOMER[0], "COUNTRY_CD": NEWCOMER[1], "SECTOR": NEWCOMER[2],
                     "SINCE_DT": "2025-12-01"})
    leaver = next(aid for aid, p in profile.items() if p["currency"] == "GBP" and p["hs"] == "6203")
    # the sterling apparel assured did not renew in mid-2024
    profile[leaver]["anniversary"] = 7

    # the open covers: one a year for each assured, from its anniversary
    covers, in_force = [], {}
    count = {}
    for aid in sorted(profile):
        p = profile[aid]
        for year in (2022, 2023, 2024, 2025):
            start = date(year, p["anniversary"], 1)
            if start.year == 2022 and p["anniversary"] == 1:
                continue
            if aid == leaver and start >= date(2024, 7, 1):
                continue
            end = date(start.year + 1, start.month, 1) - timedelta(days=1)
            yy = start.year % 100
            count[yy] = count.get(yy, 0) + 1
            no = f"KMOC-{yy:02d}-{count[yy]:04d}"
            limit = {"EUR": 1500000, "USD": 1750000, "GBP": 1300000}[p["currency"]] * rnd.choice([1, 1, 2, 3])
            covers.append({"COVER_NO": no, "ASSURED_ID": aid, "BROKER_CD": p["broker"],
                           "INCEPTION_DT": start.isoformat(), "EXPIRY_DT": end.isoformat(),
                           "CURRENCY_CD": p["currency"], "CONVEYANCE_LIMIT": f"{limit:.2f}",
                           "DEDUCTIBLE": f"{rnd.choice([500, 1000, 1000, 2500, 5000]):.2f}",
                           "CONDITIONS": "Institute Cargo Clauses (A)" if rnd.random() < 0.9
                           else "Institute Cargo Clauses (C)"})
            in_force.setdefault(aid, []).append((start, end, no))
    count[25] += 1
    covers.append({"COVER_NO": f"KMOC-25-{count[25]:04d}", "ASSURED_ID": newcomer, "BROKER_CD": "KRALGN",
                   "INCEPTION_DT": "2025-12-01", "EXPIRY_DT": "2026-11-30", "CURRENCY_CD": "EUR",
                   "CONVEYANCE_LIMIT": "750000.00", "DEDUCTIBLE": "1000.00",
                   "CONDITIONS": "Institute Cargo Clauses (A)"})

    def cover_of(aid, day):
        for start, end, no in in_force.get(aid, []):
            if start <= day <= end:
                return no
        return None

    by_hs_broker = {(p["hs"], p["broker"]): aid for aid, p in profile.items() if p["currency"] == "EUR"}

    # the 2025 bordereau: each certificate under the cover of the euro assured for its goods and broker
    for c in certs:
        aid = by_hs_broker[(c["HS_CODE"], c["BROKER_CD"].strip())]
        c["COVER_NO"] = cover_of(aid, date.fromisoformat(c["SAILING_DT"]))
        c["CURRENCY_CD"] = "EUR"

    # more certificates: 2023, 2024, and the rest of 2025
    made = []
    euro = [aid for aid, p in profile.items() if p["currency"] == "EUR"]
    foreign = [aid for aid, p in profile.items() if p["currency"] != "EUR"]
    for year, size in YEAR_SIZE.items():
        for _ in range(size):
            aid = rnd.choice(foreign) if rnd.random() < 0.12 else rnd.choice(euro)
            day = date(year, 1, 1) + timedelta(days=rnd.randrange(365))
            if cover_of(aid, day) is None:
                continue
            made.append(certificate(rnd, aid, profile[aid], day, cover_of(aid, day)))

    # the world's 2025 events: the terminal fire, and two general-average cases
    fire = [certificate(rnd, aid, profile[aid], d, cover_of(aid, d), pod="NLRTM", big=True)
            for aid, d in ((rnd.choice(euro), date(2025, 8, 1) + timedelta(days=rnd.randrange(14))) for _ in range(9))]
    ga_merwe = [certificate(rnd, aid, profile[aid], d, cover_of(aid, d), vessel="MV Merwe Express")
                for aid, d in ((rnd.choice(euro), date(2025, 4, 1) + timedelta(days=rnd.randrange(11)))
                               for _ in range(6))]
    ga_lek = [certificate(rnd, aid, profile[aid], d, cover_of(aid, d), vessel="MV Lekhaven")
              for aid, d in ((rnd.choice(euro), date(2025, 5, 12) + timedelta(days=rnd.randrange(12)))
                             for _ in range(4))]
    made += fire + ga_merwe + ga_lek

    # one certificate written after its cover expired: the leaver's last shipment, still on the old cover
    late = certificate(rnd, leaver, profile[leaver], date(2024, 7, 3), [no for s, e, no in in_force[leaver]][-1])
    made.append(late)

    made.sort(key=lambda c: (c["SAILING_DT"], c["_aid"]))
    serial = {2023: 1000, 2024: 1000, 2025: 10000}
    for c in made:
        year = int(c["SAILING_DT"][:4])
        serial[year] += rnd.randint(2, 9)
        c["CERT_NO"] = f"KM-{year % 100:02d}-{serial[year]:05d}"

    # claims: the 2025 ones keep their numbers; new ones numbered by the year of loss
    for k in claims:
        k.update({"STATUS": None, "CLOSED_DT": None, "EVENT_CD": None})
    new_claims = []
    for c in made:
        if c in fire or c in ga_merwe or c in ga_lek:
            continue
        if rnd.random() < 0.035:
            new_claims.append(claim(rnd, c))
    new_claims += event(rnd, fire, "RTM-CONTAINER-FIRE", date(2025, 8, 19), date(2025, 8, 22),
                        "Fire in container stack at terminal", paid=money("3412500.00"), whole=True)
    new_claims += event(rnd, ga_merwe, "GA-MERWE-2025-04", date(2025, 4, 15), date(2025, 4, 18),
                        "General average contribution", reserve=money("554176.72"))
    new_claims += event(rnd, ga_lek, "GA-LEKHAVEN-2025-05", date(2025, 5, 26), date(2025, 6, 2),
                        "General average contribution", paid=money("274017.81"))
    new_claims = [k for k in new_claims if k["NOTIFIED_TS"][:10] <= ASOF.isoformat()]
    new_claims.sort(key=lambda k: (k["LOSS_DT"], k["NOTIFIED_TS"]))
    serial = {2023: 0, 2024: 0, 2025: len(claims)}
    for k in new_claims:
        year = int(k["LOSS_DT"][:4])
        serial[year] += 1
        k["CLAIM_NO"] = f"KMC-{year % 100:02d}-{serial[year]:04d}"

    # the ledger: reserves, payments, recoveries; the status and closing date follow from it
    movements = []
    for k in claims + new_claims:
        movements += ledger(rnd, k)
    # a claim row whose reserve was never keyed in, though its ledger is closed
    for k in new_claims:
        if k["STATUS"] == "C" and k["RESERVE"] == "0.00" and k["LOSS_DT"] < "2024-01-01":
            k["RESERVE"] = None
            break

    for c in made:
        del c["_aid"]
    order = list(certs[0].keys())
    every = certs + [{key: c[key] for key in order} for c in made]
    order = list(claims[0].keys())
    return assureds, covers, every, claims + [{key: k[key] for key in order} for k in new_claims], movements, \
        rates(rnd)


def certificate(rnd, aid, p, day, cover, pod=None, vessel=None, big=False):
    hs = p["hs"]
    if p["pol"]:
        pol, to = p["pol"], pod or "NLRTM"
    else:
        pol, to, _ = rnd.choices(ROUTES, weights=[w for *_, w in ROUTES])[0]
        to = pod or to
    year = day.year
    if big:
        si = Decimal(rnd.choice([446300, 562000, 801100]))
    else:
        si = (Decimal(rnd.choice(SUMS)) * GROWTH[year] * Decimal(rnd.uniform(0.85, 1.15))).quantize(Decimal("100"))
    rate = Decimal(rnd.randint(90, 250)) / Decimal(100000)
    return {"_aid": aid, "CERT_NO": None, "BROKER_CD": p["broker"], "SAILING_DT": day.isoformat(),
            "POL": pol, "POD": to, "HS_CODE": hs, "GOODS": GOODS[hs], "INCOTERM": rnd.choice(INCOTERMS),
            "SUM_INSURED": f"{si:.2f}", "RATE": f"{rate:.5f}", "PREMIUM": f"{money(si * rate):.2f}",
            "CONTAINERS": rnd.choice([1, 1, 2, 2, 3, 4, 6, 8, 12, 20, 40]),
            "VESSEL": vessel or (None if rnd.random() < 0.10 else rnd.choice(VESSELS)),
            "REMARK": rnd.choice(REMARKS) if rnd.random() < 0.04 else None,
            "COVER_NO": cover, "CURRENCY_CD": p["currency"]}


def notified(rnd, loss, days=None):
    return datetime.combine(loss, datetime.min.time()) + timedelta(
        days=rnd.randint(0, 9) if days is None else days, hours=rnd.randint(6, 20), minutes=rnd.randint(0, 59),
        seconds=rnd.randint(0, 59), microseconds=rnd.choice([0, 500000, 999999, rnd.randint(1, 999999)]))


def claim(rnd, c):
    loss = date.fromisoformat(c["SAILING_DT"]) + timedelta(days=rnd.randint(2, 75))
    si = Decimal(c["SUM_INSURED"])
    told = notified(rnd, loss)
    age = (ASOF - loss).days
    if age > 300 or rnd.random() < 0.55:
        paid, reserve = money(si * Decimal(rnd.uniform(0.005, 0.08))), Decimal("0.00")
    elif age < 30:
        paid, reserve = Decimal("0.00"), money(si * Decimal(rnd.uniform(0.01, 0.08)))
    else:
        paid, reserve = money(si * Decimal(rnd.uniform(0.005, 0.06))), money(si * Decimal(rnd.uniform(0.0, 0.04)))
    return {"CLAIM_NO": None, "CERT_NO": c["CERT_NO"], "LOSS_DT": loss.isoformat(),
            "NOTIFIED_TS": told.strftime("%Y-%m-%d %H:%M:%S.%f"), "CAUSE": rnd.choice(CAUSES),
            "PAID": f"{paid:.2f}", "RESERVE": f"{reserve:.2f}",
            "HANDLER": None if rnd.random() < 0.10 else rnd.choice(HANDLERS),
            "SURVEY_DAYS": rnd.randint(1, 60), "STATUS": None, "CLOSED_DT": None, "EVENT_CD": None}


def event(rnd, certs, code, loss, told, cause, paid=None, reserve=None, whole=False):
    """Claims of one event: the fire pays each certificate in full until the total is reached; a general average
    shares its contribution in proportion to the sums insured."""
    total = paid if paid is not None else reserve
    sums = [Decimal(c["SUM_INSURED"]) for c in certs]
    if whole:
        shares, left = [], total
        for s in sums:
            shares.append(min(s, left))
            left -= shares[-1]
    else:
        shares = [money(total * s / sum(sums)) for s in sums]
        shares[-1] += total - sum(shares)
    out = []
    for c, share in zip(certs, shares):
        if share <= 0:
            continue
        out.append({"CLAIM_NO": None, "CERT_NO": c["CERT_NO"], "LOSS_DT": loss.isoformat(),
                    "NOTIFIED_TS": notified(rnd, told, days=0).strftime("%Y-%m-%d %H:%M:%S.%f"), "CAUSE": cause,
                    "PAID": f"{share if paid is not None else Decimal('0.00'):.2f}",
                    "RESERVE": f"{share if reserve is not None else Decimal('0.00'):.2f}",
                    "HANDLER": rnd.choice(HANDLERS), "SURVEY_DAYS": rnd.randint(1, 20), "STATUS": None,
                    "CLOSED_DT": None, "EVENT_CD": code})
    return out


def ledger(rnd, k):
    """RES moves the case reserve (up or down), PAY is a payment, REC a recovery. The reserve's movements add up to
    the reserve still open; the payments to PAID. A claim with nothing left open is closed on its last movement."""
    told = date.fromisoformat(k["NOTIFIED_TS"][:10])
    paid = Decimal(k["PAID"] or "0")
    reserve = Decimal(k["RESERVE"] or "0")
    rows = []

    def add(day, kind, amount):
        rows.append({"CLAIM_NO": k["CLAIM_NO"], "SEQ": len(rows) + 1, "MOVEMENT_DT": min(day, max(ASOF, told)).isoformat(),
                     "KIND": kind, "AMOUNT": f"{amount:.2f}"})

    estimate = money((paid + reserve) * Decimal(rnd.uniform(0.8, 1.25))) or money(paid + reserve)
    add(told, "RES", estimate)
    outstanding = estimate
    day = told
    parts = rnd.choice([1, 1, 2, 3]) if paid > 0 else 0
    left = paid
    for i in range(parts):
        day = min(day + timedelta(days=rnd.randint(12, 120)), ASOF)
        amount = left if i == parts - 1 else money(paid * Decimal(rnd.uniform(0.2, 0.6)))
        left -= amount
        add(day, "PAY", amount)
        add(day, "RES", -min(amount, outstanding))
        outstanding -= min(amount, outstanding)
    if outstanding != reserve:
        day = min(day + timedelta(days=rnd.randint(5, 40)), ASOF) if parts else min(told + timedelta(days=30), ASOF)
        add(day, "RES", reserve - outstanding)
    if paid > 0 and k["CAUSE"] in ("Theft", "Pilferage") and reserve == 0 and rnd.random() < 0.3:
        add(min(day + timedelta(days=rnd.randint(30, 200)), ASOF), "REC", money(paid * Decimal(rnd.uniform(0.1, 0.4))))
    closed = reserve == 0
    k["STATUS"] = "C" if closed else "O"
    k["CLOSED_DT"] = max(r["MOVEMENT_DT"] for r in rows) if closed else None
    return rows
