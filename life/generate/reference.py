"""The life company's fixed data: counties, parameters, products and their versions, benefits, funds, the sales
organisation's shape, reinsurers and treaties, the chart of accounts, disclosure questions. Invented, except the law
cited and the counties of Ireland."""

from datetime import date

COUNTIES = [  # code, name, province, NUTS 3 (2021)
    ("CW", "Carlow", "L", "IE052"), ("DN", "Dublin", "L", "IE061"), ("KE", "Kildare", "L", "IE062"),
    ("KK", "Kilkenny", "L", "IE052"), ("LS", "Laois", "L", "IE063"), ("LD", "Longford", "L", "IE063"),
    ("LH", "Louth", "L", "IE062"), ("MH", "Meath", "L", "IE062"), ("OY", "Offaly", "L", "IE063"),
    ("WH", "Westmeath", "L", "IE063"), ("WX", "Wexford", "L", "IE052"), ("WW", "Wicklow", "L", "IE062"),
    ("CE", "Clare", "M", "IE051"), ("CO", "Cork", "M", "IE053"), ("KY", "Kerry", "M", "IE053"),
    ("LK", "Limerick", "M", "IE051"), ("TA", "Tipperary", "M", "IE051"), ("WD", "Waterford", "M", "IE052"),
    ("G", "Galway", "C", "IE042"), ("LM", "Leitrim", "C", "IE041"), ("MO", "Mayo", "C", "IE042"),
    ("RN", "Roscommon", "C", "IE042"), ("SO", "Sligo", "C", "IE041"),
    ("CN", "Cavan", "U", "IE041"), ("DL", "Donegal", "U", "IE041"), ("MN", "Monaghan", "U", "IE041"),
]
# how many of the company's customers live in each county, relative
COUNTY_WEIGHT = {"DN": 30, "CO": 12, "G": 5, "KE": 5, "LK": 6, "MH": 4, "WW": 3, "WX": 3, "TA": 3, "DL": 3, "KY": 3,
                 "LH": 3, "WD": 2, "CE": 2, "MO": 2, "KK": 2, "WH": 2, "OY": 1, "LS": 2, "SO": 1, "CN": 1, "RN": 1,
                 "MN": 1, "CW": 1, "LD": 1, "LM": 1}
TOWNS = {"DN": ["Dublin 2", "Dublin 4", "Dublin 6", "Dublin 8", "Dublin 15", "Swords", "Tallaght", "Dún Laoghaire"],
         "CO": ["Cork", "Ballincollig", "Mallow", "Midleton"], "G": ["Galway", "Tuam", "Loughrea"],
         "LK": ["Limerick", "Newcastle West"], "KE": ["Naas", "Newbridge", "Maynooth"]}
ROUTING = {"DN": "D0", "CO": "T12", "G": "H91", "LK": "V94", "KE": "W91", "MH": "C15", "WW": "A98", "WX": "Y35",
           "TA": "E91", "DL": "F92", "KY": "V92", "LH": "A91", "WD": "X91", "CE": "V95", "MO": "F23", "KK": "R95",
           "WH": "N37", "OY": "R35", "LS": "R32", "SO": "F91", "CN": "H12", "RN": "F42", "MN": "H18", "CW": "R93",
           "LD": "N39", "LM": "N41"}

GIVEN_M = ["Seán", "Conor", "Patrick", "Liam", "Darragh", "Ciarán", "Eoin", "Michael", "John", "David", "Brian",
           "Niall", "Cathal", "Rory", "Tomás", "Declan", "Fergal", "Shane", "Kevin", "Aidan", "Oisín", "Dónal"]
GIVEN_F = ["Aoife", "Siobhán", "Niamh", "Mary", "Ciara", "Sinéad", "Orla", "Gráinne", "Róisín", "Emma", "Sarah",
           "Clodagh", "Deirdre", "Áine", "Caoimhe", "Laura", "Fiona", "Méabh", "Éabha", "Louise", "Bríd", "Úna"]
FAMILY = ["Ó Briain", "Fennelly", "Garrihy", "Mulcahy", "Tierney", "Hanrahan", "Cunniffe", "Dolan", "Brophy",
          "Keogh", "Moriarty", "Scanlan", "Feeney", "Gallagher", "Kinsella", "Lalor", "Mac Gearailt", "Nolan",
          "Phelan", "Quigley", "Rafferty", "Sheehy", "Tuohy", "Whelan", "Ahearne", "Breslin", "Corrigan",
          "Delaney", "Egan", "Fitzpatrick", "Geraghty", "Hegarty", "Kehoe", "Larkin", "Madigan", "Noonan",
          "O'Dwyer", "Prendergast", "Rourke", "Sweeney"]
STREETS = ["Main Street", "Church Road", "Mill Lane", "Station Road", "Strand Road", "Abbey Street", "Green Park",
           "Oakfield", "Riverside Avenue", "Castle View", "Meadowbrook", "The Crescent", "Hazel Grove"]
ORG_WORDS = ["Lough", "Harbour", "Granite", "Fern", "Atlantic", "Midland", "Shannon", "Corrib", "Barrow", "Liffey"]
ORG_KINDS = ["Engineering Ltd", "Logistics DAC", "Dental Practice", "Software Ltd", "Builders Ltd", "Foods DAC",
             "Accountants", "Pharmacy Ltd", "Haulage Ltd", "Veterinary Clinic"]
ISCO = ["2211", "2221", "2341", "2411", "2512", "3313", "4110", "4120", "5120", "5223", "7112", "7126", "7231",
        "8322", "9112", "2611", "1120", "3221", "5412", "6111"]
OCC_CLASS = {"7112": "3", "7126": "3", "7231": "3", "8322": "3", "9112": "2", "6111": "4", "5412": "3"}

# code, parameter, value, unit, from, to, source
PARAMETERS = [
    ("COOLING_OFF_DAYS", "Cooling-off period", 30, "DAY", "2005-01-01", None, "Company rule; Directive 2009/138/EC, Art. 186, allows 14 to 30 days"),
    ("GRACE_DAYS", "Grace period for a missed premium", 30, "DAY", "2005-01-01", None, "Company rule"),
    ("REINST_MTHS", "Months a lapsed policy may be reinstated", 12, "MTH", "2005-01-01", None, "Company rule"),
    ("LEVY_PCT", "Life assurance levy on premiums", 1, "PCT", "2009-01-01", None, "Stamp Duties Consolidation Act 1999, s. 124B"),
    ("EXIT_TAX_RT", "Exit tax on the gain of an investment policy", 41, "PCT", "2014-01-01", "2025-12-31", "Taxes Consolidation Act 1997, s. 730F"),
    ("EXIT_TAX_RT", "Exit tax on the gain of an investment policy", 38, "PCT", "2026-01-01", "2026-12-31", "Finance Act 2025"),
    ("EXIT_TAX_RT", "Exit tax on the gain of an investment policy", 35, "PCT", "2027-01-01", None, "Budget 2027"),
    ("ARF_IMP_61_PCT", "ARF imputed distribution, ages 61 to 70", 4, "PCT", "2020-01-01", None, "As recorded since the 2020 system upgrade"),
    ("ARF_IMP_71_PCT", "ARF imputed distribution, from age 71", 5, "PCT", "2020-01-01", None, "As recorded since the 2020 system upgrade"),
    ("ARF_IMP_2M_PCT", "ARF imputed distribution, funds above 2 million EUR", 6, "PCT", "2020-01-01", None, "As recorded since the 2020 system upgrade"),
    ("LOAN_LIMIT_PCT", "Policy loan limit, of surrender value", 90, "PCT", "2005-01-01", None, "Company rule"),
    ("LOAN_INT_RT", "Policy loan interest rate", 6.5, "PCT", "2005-01-01", "2015-12-31", "Board decision"),
    ("LOAN_INT_RT", "Policy loan interest rate", 5.0, "PCT", "2016-01-01", None, "Board decision"),
    ("INDEX_FLOOR_PCT", "Indexation floor", 3, "PCT", "2005-01-01", None, "Company rule"),
    ("INDEX_CAP_PCT", "Indexation cap", 10, "PCT", "2005-01-01", None, "Company rule"),
    ("CMPL_ACK_BDY", "Complaint acknowledged within", 5, "BDY", "2005-01-01", None, "Company rule (the 2012 Consumer Protection Code's timeline)"),
    ("CMPL_UPDATE_BDY", "Complaint updated every", 20, "BDY", "2005-01-01", None, "Company rule (the 2012 Consumer Protection Code's timeline)"),
    ("CMPL_FINAL_BDY", "Complaint answered within", 40, "BDY", "2005-01-01", None, "Company rule (the 2012 Consumer Protection Code's timeline)"),
    ("DSR_DUE_MTH", "Data subject request answered within", 1, "MTH", "2018-05-25", None, "GDPR, Article 12(3)"),
    ("NONMED_LIMIT_40", "Non-medical limit, entry age up to 40", 750000, "EUR", "2005-01-01", None, "Company rule"),
    ("NONMED_LIMIT_50", "Non-medical limit, entry age 41 to 50", 500000, "EUR", "2005-01-01", None, "Company rule"),
    ("NONMED_LIMIT_60", "Non-medical limit, entry age 51 to 60", 250000, "EUR", "2005-01-01", None, "Company rule"),
    ("NONMED_LIMIT_99", "Non-medical limit, entry age above 60", 100000, "EUR", "2005-01-01", None, "Company rule"),
    ("RETENTION_EUR", "Retention a life", 500000, "EUR", "2005-01-01", None, "Board decision"),
    ("MANDATE_EXPIRY_MTH", "A SEPA mandate unused for this long expires", 36, "MTH", "2014-02-01", None, "SEPA Core Direct Debit Rulebook"),
    ("RETRY_CNT", "Times a returned debit is tried again", 1, "CNT", "2005-01-01", None, "Company rule"),
    ("CLAWBACK_MTHS", "Months over which initial commission is clawed back", 24, "MTH", "2005-01-01", None, "Company rule"),
    ("ANNUAL_STMT_MTH", "Month annual benefit statements are sent", 3, "MTH", "2005-01-01", None, "Company rule"),
    ("EXIST_CERT_MTHS", "Months between certificates of existence", 12, "MTH", "2005-01-01", None, "Company rule"),
    ("LATE_INT_RT", "Interest on a claim paid late", 4, "PCT", "2005-01-01", None, "Company rule"),
    ("SMOKER_LOAD_PCT", "Smoker rates over non-smoker", 85, "PCT", "2005-01-01", None, "Pricing basis"),
]

# family: (basis, profit, SII LoB, IFRS 17, group, renewable, levy, entry ages, terms, monthly premium EUR, SA EUR)
FAMILIES = {
    "TA": ("PR", "NP", "32", "GMM", "N", "N", "Y", (20, 60), (10, 15, 20, 25, 30, 35), None, (100_000, 1_000_000)),
    "MP": ("PR", "NP", "32", "GMM", "N", "N", "Y", (22, 55), (15, 20, 25, 30, 35), None, (150_000, 600_000)),
    "WL": ("PR", "NP", "32", "GMM", "N", "N", "Y", (35, 70), (None,), None, (20_000, 300_000)),
    "SI": ("PR", "NP", "29", "GMM", "N", "N", "Y", (20, 55), (10, 15, 20, 25), None, (25_000, 250_000)),
    "IP": ("PR", "NP", "29", "GMM", "N", "N", "Y", (20, 55), (None,), None, (1_000, 6_000)),
    "HC": ("PR", "NP", "29", "GMM", "N", "Y", "Y", (18, 60), (1,), None, (50, 200)),
    "SP": ("SV", "UL", "31", "VFA", "N", "N", "Y", (18, 65), (10, 15, 20), (100, 1_000), None),
    "EN": ("SV", "WP", "30", "VFA", "N", "N", "Y", (18, 55), (10, 15, 20, 25), (50, 400), (10_000, 100_000)),
    "PN": ("PN", "UL", "31", "VFA", "N", "N", "N", (20, 60), (None,), (150, 1_500), None),
    "AN": ("AN", "NP", "32", "GMM", "N", "N", "N", (60, 80), (None,), None, None),
    "GL": ("PR", "NP", "32", "PAA", "Y", "Y", "Y", (18, 65), (1,), None, None),
    "GI": ("PR", "NP", "29", "PAA", "Y", "Y", "Y", (18, 65), (1,), None, None),
}

# code, name, family, sale start, sale end, the starts of its later versions
PRODUCTS = [
    ("TALV01", "Level Term Life", "TA", "2005-03-01", None, ["2009-01-01", "2012-12-21", "2018-04-01", "2023-01-01"]),
    ("TACV01", "Convertible Term Life", "TA", "2005-03-01", None, ["2012-12-21", "2019-06-01"]),
    ("TAJL01", "Joint Life Term Cover", "TA", "2007-09-01", None, ["2012-12-21", "2021-03-01"]),
    ("TADL01", "Direct Term Life", "TA", "2016-05-01", None, ["2020-01-01", "2024-02-01"]),
    ("MPDC01", "Mortgage Protection", "MP", "2005-03-01", None, ["2012-12-21", "2017-09-01", "2022-05-01"]),
    ("MPBK01", "Mortgage Protection (bank)", "MP", "2010-01-01", None, ["2012-12-21", "2019-01-01", "2024-06-01"]),
    ("MPDD01", "Mortgage Protection Direct", "MP", "2019-03-01", None, ["2023-01-01"]),
    ("WLGU01", "Guaranteed Whole of Life", "WL", "2005-03-01", None, ["2012-12-21", "2020-01-01"]),
    ("WLRV01", "Reviewable Whole of Life", "WL", "2005-03-01", "2018-12-31", ["2012-12-21"]),
    ("WLIT01", "Inheritance Tax Plan", "WL", "2011-01-01", None, ["2012-12-21", "2022-01-01"]),
    ("SISA01", "Specified Illness Cover", "SI", "2005-03-01", None, ["2012-12-21", "2016-01-01", "2023-04-01"]),
    ("SICH01", "Children's Illness Cover", "SI", "2014-01-01", "2021-12-31", ["2017-01-01"]),
    ("SIPL01", "Specified Illness Plus", "SI", "2021-09-01", None, ["2024-09-01"]),
    ("IPST01", "Income Protection", "IP", "2005-03-01", None, ["2012-12-21", "2017-01-01", "2023-01-01"]),
    ("IPSE01", "Income Protection (self-employed)", "IP", "2012-01-01", None, ["2012-12-21", "2020-01-01"]),
    ("IPEX01", "Executive Income Protection", "IP", "2015-01-01", None, ["2021-01-01"]),
    ("HCSH01", "Hospital Cash Plan", "HC", "2006-01-01", "2019-06-30", ["2012-12-21"]),
    ("SPRG01", "Regular Savings Plan", "SP", "2005-03-01", None, ["2012-12-21", "2018-01-01", "2023-06-01"]),
    ("SPSP01", "Single Premium Investment Bond", "SP", "2005-03-01", None, ["2012-12-21", "2019-01-01"]),
    ("SPCH01", "Child Savings Plan", "SP", "2009-01-01", "2020-12-31", ["2012-12-21"]),
    ("SPDR01", "Online Savings Plan", "SP", "2020-02-01", None, ["2024-01-01"]),
    ("ENWP01", "With-Profits Endowment", "EN", "2005-03-01", "2012-12-20", ["2008-01-01"]),
    ("ENWL01", "With-Profits Whole of Life", "EN", "2005-03-01", "2012-12-20", []),
    ("PNPP01", "Personal Pension", "PN", "2005-03-01", None, ["2012-12-21", "2018-01-01", "2023-01-01"]),
    ("PNPR01", "PRSA", "PN", "2005-03-01", None, ["2012-12-21", "2021-01-01"]),
    ("PNPB01", "Personal Retirement Bond", "PN", "2006-01-01", None, ["2012-12-21"]),
    ("PNEX01", "Executive Pension", "PN", "2008-01-01", None, ["2012-12-21", "2019-01-01"]),
    ("PNAR01", "Approved Retirement Fund", "PN", "2007-01-01", None, ["2012-12-21", "2020-01-01"]),
    ("ANLF01", "Lifetime Annuity", "AN", "2005-03-01", None, ["2012-12-21", "2018-01-01", "2024-01-01"]),
    ("ANJL01", "Joint Life Annuity", "AN", "2009-01-01", None, ["2012-12-21", "2022-01-01"]),
    ("GLDS01", "Group Death in Service", "GL", "2008-01-01", None, ["2012-12-21", "2020-01-01"]),
    ("GLFX01", "Group Life (flexible)", "GL", "2018-01-01", None, []),
    ("GIIP01", "Group Income Protection", "GI", "2010-01-01", None, ["2012-12-21", "2021-01-01"]),
    ("GIRH01", "Group Income Protection with Rehabilitation", "GI", "2022-01-01", None, []),
]
# how often each family is applied for, relative
FAMILY_WEIGHT = {"TA": 23, "MP": 21, "WL": 4, "SI": 9, "IP": 7, "HC": 2, "SP": 9, "EN": 2, "PN": 13, "AN": 3,
                 "GL": 1.5, "GI": 1}

# code, name, role, type, basis, deferred weeks, survival days, families it belongs to
BENEFITS = [
    ("LIFE", "Life cover", "BS", "DT", "LS", None, None, "TA WL GL"),
    ("LIFE_DEC", "Decreasing life cover", "BS", "DT", "LS", None, None, "MP"),
    ("SIC", "Specified illness cover", "BS", "SI", "LS", None, 14, "SI"),
    ("SIC_CHILD", "Children's specified illness", "BS", "CB", "LS", None, 14, ""),
    ("IP_04", "Income protection, 4 weeks deferred", "BS", "IP", "IN", 4, None, "IP"),
    ("IP_08", "Income protection, 8 weeks deferred", "BS", "IP", "IN", 8, None, "IP"),
    ("IP_13", "Income protection, 13 weeks deferred", "BS", "IP", "IN", 13, None, "IP"),
    ("IP_26", "Income protection, 26 weeks deferred", "BS", "IP", "IN", 26, None, "IP GI"),
    ("IP_52", "Income protection, 52 weeks deferred", "BS", "IP", "IN", 52, None, "IP"),
    ("HCASH", "Hospital cash", "BS", "HC", "DY", None, None, "HC"),
    ("SAVE_UL", "Unit fund", "BS", "UV", "UV", None, None, "SP PN"),
    ("ENDOW_WP", "With-profits sum assured and bonuses", "BS", "MT", "LS", None, None, "EN"),
    ("ANN_LIFE", "Lifetime annuity", "BS", "AN", "IN", None, None, "AN"),
    ("TI", "Terminal illness", "RD", "TI", "LS", None, None, "TA MP WL"),
    ("SIC_ACC", "Accelerated specified illness", "RD", "SI", "LS", None, 14, "TA MP"),
    ("SIC_ADD", "Additional specified illness", "RD", "SI", "LS", None, 14, "TA"),
    ("PSI", "Partial specified illness", "RD", "PS", "LS", None, None, "SI TA"),
    ("CB", "Children's benefit", "RD", "CB", "LS", None, None, "SI TA"),
    ("WOP", "Waiver of premium", "RD", "WP", "IN", 26, None, "TA MP SI IP SP PN"),
    ("ACC_DEATH", "Accidental death", "RD", "AD", "LS", None, None, "TA"),
    ("HOSP_RD", "Hospital cash rider", "RD", "HC", "DY", None, None, "IP"),
    ("LIFE_PN", "Life cover with a pension", "RD", "DT", "LS", None, None, "PN"),
]
BASIC = {"TA": ["LIFE"], "MP": ["LIFE_DEC"], "WL": ["LIFE"], "SI": ["SIC"], "IP": ["IP_04", "IP_08", "IP_13", "IP_26", "IP_52"],
         "HC": ["HCASH"], "SP": ["SAVE_UL"], "EN": ["ENDOW_WP"], "PN": ["SAVE_UL"], "AN": ["ANN_LIFE"], "GL": ["LIFE"],
         "GI": ["IP_26"]}

# code, name, type, SRI, AMC %, launched, closed
FUNDS = [
    ("CASH", "Cash Fund", "CS", 1, 0.50, "2005-01-03", None), ("GBND", "Government Bond Fund", "BD", 2, 0.75, "2005-01-03", None),
    ("CBND", "Corporate Bond Fund", "BD", 3, 0.85, "2008-01-02", None), ("CAU1", "Cautious Managed Fund", "MX", 3, 1.00, "2005-01-03", None),
    ("BAL1", "Balanced Managed Fund", "MX", 4, 1.00, "2005-01-03", None), ("GRO1", "Growth Managed Fund", "MX", 5, 1.10, "2005-01-03", None),
    ("IREQ", "Irish Equity Fund", "EQ", 6, 1.25, "2005-01-03", None), ("EUEQ", "European Equity Fund", "EQ", 5, 1.20, "2005-01-03", None),
    ("GLEQ", "Global Equity Fund", "EQ", 5, 1.20, "2005-01-03", None), ("USEQ", "US Equity Fund", "EQ", 5, 1.20, "2010-01-04", None),
    ("EMEQ", "Emerging Markets Fund", "EQ", 6, 1.40, "2010-01-04", None), ("TECH", "Technology Fund", "EQ", 6, 1.40, "2018-01-02", None),
    ("ESGQ", "Sustainable Equity Fund", "EQ", 5, 1.10, "2020-01-02", None), ("GPRO", "Global Property Fund", "PR", 4, 1.30, "2005-01-03", None),
    ("IPRO", "Irish Property Fund", "PR", 5, 1.40, "2005-01-03", None), ("ABRT", "Absolute Return Fund", "AB", 4, 1.50, "2012-01-03", "2023-12-29"),
    ("MA03", "Multi-Asset 3", "MX", 3, 0.95, "2015-01-02", None), ("MA04", "Multi-Asset 4", "MX", 4, 0.95, "2015-01-02", None),
    ("MA05", "Multi-Asset 5", "MX", 5, 0.95, "2015-01-02", None), ("MA06", "Multi-Asset 6", "MX", 6, 0.95, "2015-01-02", None),
    ("IDX1", "Global Index Fund", "EQ", 5, 0.60, "2016-01-04", None), ("IDX2", "European Index Fund", "EQ", 5, 0.60, "2016-01-04", None),
    ("LIF1", "Lifestyle Fund 2030", "MX", 3, 0.90, "2010-01-04", None), ("LIF2", "Lifestyle Fund 2040", "MX", 4, 0.90, "2010-01-04", None),
    ("LIF3", "Lifestyle Fund 2050", "MX", 5, 0.90, "2018-01-02", None), ("PRE1", "Pre-Retirement Fund", "BD", 2, 0.80, "2005-01-03", None),
    ("ARF1", "ARF Income Fund", "MX", 3, 0.95, "2007-01-02", None), ("WPF1", "With-Profits Fund", "WP", 3, 1.00, "2005-01-03", None),
]
# expected yearly growth and volatility by fund type
FUND_DRIFT = {"CS": (0.005, 0.002), "BD": (0.02, 0.04), "MX": (0.045, 0.09), "EQ": (0.065, 0.16), "PR": (0.035, 0.11),
              "AB": (0.02, 0.06), "WP": (0.04, 0.05)}

REINSURERS = [  # code, name, LEI, CQS, country
    ("HALV", "Halvard Re SE", "KM00HALVARDRE0000038", 1, "DE"), ("CAIR", "Cairnmore Re AG", "KM00CAIRNMORE0000045", 2, "CH"),
    ("WREN", "Wrenfield Life Re plc", "KM00WRENFIELDLR0052", 2, "IE"), ("NORT", "Northcote Reinsurance Ltd", "KM00NORTHCOTE000061", 2, "GB"),
    ("VANT", "Vantaa Mutual Re", "KM00VANTAAMUTUAL078", 3, "FI"), ("TULL", "Tullyvane Captive Re DAC", "KM00TULLYVANECAP084", 3, "IE"),
]

GL_ACCOUNTS = [  # code, name, class, IFRS 17 line, normal balance
    ("110100", "Bank: collections account", "AS", "NA", "DR"), ("110200", "Bank: payments account", "AS", "NA", "DR"),
    ("120100", "Premiums receivable", "AS", "NA", "DR"), ("130100", "Reinsurance contract assets", "AS", "RI", "DR"),
    ("140100", "Unit-linked fund assets", "AS", "NA", "DR"), ("150100", "Policy loans", "AS", "NA", "DR"),
    ("210100", "Insurance contract liabilities: BEL", "LB", "IS", "CR"), ("210200", "Insurance contract liabilities: RA", "LB", "IS", "CR"),
    ("210300", "Insurance contract liabilities: CSM", "LB", "IS", "CR"), ("210400", "Loss component", "LB", "IS", "CR"),
    ("220100", "Claims payable", "LB", "NA", "CR"), ("230100", "Commission payable", "LB", "NA", "CR"),
    ("240100", "Life assurance levy payable", "LB", "NA", "CR"), ("240200", "Exit tax payable", "LB", "NA", "CR"),
    ("240300", "PAYE and USC payable", "LB", "NA", "CR"), ("250100", "Reinsurance payable", "LB", "RI", "CR"),
    ("260100", "Unit-linked liabilities", "LB", "NA", "CR"), ("270100", "Premium refunds payable", "LB", "NA", "CR"),
    ("310100", "Share capital", "EQ", "NA", "CR"), ("320100", "Retained earnings", "EQ", "NA", "CR"),
    ("410100", "Insurance revenue: protection", "IN", "IR", "CR"), ("410200", "Insurance revenue: savings and pensions", "IN", "IR", "CR"),
    ("410300", "Insurance revenue: annuities", "IN", "IR", "CR"), ("410400", "Insurance revenue: group schemes", "IN", "IR", "CR"),
    ("420100", "Fund management charges", "IN", "IR", "CR"), ("430100", "Investment income", "IN", "IF", "CR"),
    ("440100", "Reinsurance recoveries", "IN", "RI", "CR"), ("450100", "Policy loan interest", "IN", "IF", "CR"),
    ("510100", "Claims incurred: death", "EX", "IS", "DR"), ("510200", "Claims incurred: illness", "EX", "IS", "DR"),
    ("510300", "Claims incurred: income", "EX", "IS", "DR"), ("510400", "Maturities and surrenders", "EX", "IS", "DR"),
    ("510500", "Annuity payments", "EX", "IS", "DR"), ("520100", "Commission", "EX", "IS", "DR"),
    ("530100", "Reinsurance premiums", "EX", "RI", "DR"), ("540100", "Finance expense: insurance", "EX", "IF", "DR"),
]

QUESTIONS = [  # section, text, families asked
    ("HL", "In the last five years, have you had heart disease, a heart attack, angina or a stroke?", "TA,MP,WL,SI,IP"),
    ("HL", "Have you ever had cancer, a tumour, or a growth of any kind?", "TA,MP,WL,SI,IP"),
    ("HL", "Have you ever had diabetes, or raised blood sugar?", "TA,MP,WL,SI,IP"),
    ("HL", "In the last five years, have you had high blood pressure or raised cholesterol?", "TA,MP,WL,SI,IP"),
    ("HL", "Have you ever had a mental health condition for which you were treated or saw a specialist?", "TA,MP,SI,IP"),
    ("HL", "In the last five years, have you had back or neck pain that kept you off work for more than a week?", "IP"),
    ("HL", "Have you ever had a disorder of the kidneys, liver or pancreas?", "TA,MP,WL,SI,IP"),
    ("HL", "In the last five years, have you had asthma, bronchitis or another lung condition?", "TA,MP,SI,IP"),
    ("HL", "Are you waiting for a test, an operation, or the result of one?", "TA,MP,WL,SI,IP"),
    ("HL", "In the last two years, have you been off work for more than two weeks because of illness or injury?", "IP"),
    ("LS", "In the last 12 months, have you smoked or used nicotine in any form?", "TA,MP,WL,SI,IP,SP,PN"),
    ("LS", "How many units of alcohol do you drink in a typical week?", "TA,MP,WL,SI,IP"),
    ("LS", "What is your height and weight?", "TA,MP,WL,SI,IP"),
    ("LS", "In the last five years, have you used any drug not prescribed to you?", "TA,MP,SI,IP"),
    ("FH", "Has your father, mother, brother or sister had heart disease, a stroke or cancer before the age of 60?", "TA,MP,SI"),
    ("OC", "What is your occupation, and does it involve manual work?", "TA,MP,SI,IP"),
    ("OC", "Does your work involve heights over 10 metres, offshore work, or the armed forces?", "TA,MP,SI,IP"),
    ("TR", "In the next 12 months, will you live or travel outside Europe, North America or Australia for more than 30 days?", "TA,MP,WL,SI"),
    ("FN", "What is your annual income from your occupation?", "IP"),
    ("FN", "What life cover do you hold or are applying for with other insurers?", "TA,MP,WL"),
]
