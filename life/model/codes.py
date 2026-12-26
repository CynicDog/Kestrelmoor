"""The code lists of Kestrelmoor Life DAC's systems: every coded column names one of these groups (`code=`).

Each group: its English name, its Korean name, and its codes, each (value, English name, Korean name). The values are
the life systems' own; where the non-life systems code the same thing differently (policy status, channel, claim
status), the difference is kept: it is mapped in silver, as the Netherlands branch's codes are (docs/adr/0006).
Codes taken from a public standard say so in the group's name (ISO 20022 return reasons, SEPA sequence types,
Solvency II lines of business, IFRS 17 measurement models).
"""

CODES = {
    # ---- reference and operations
    "IND": ("Indicator", "여부", [
        ("Y", "Yes", "예"), ("N", "No", "아니요")]),
    "ROLE": ("Staff Role", "직무역할", [
        ("UW", "Underwriter", "인수심사자"), ("CA", "Claims assessor", "보험금심사자"),
        ("CS", "Customer service", "고객상담"), ("PA", "Policy administration", "계약관리"),
        ("FN", "Finance", "재무"), ("AC", "Actuarial", "계리"), ("CO", "Compliance", "준법감시"),
        ("SS", "Sales support", "영업지원"), ("AD", "System administrator", "시스템관리자")]),
    "USER_STAT": ("Staff User Status", "사용자상태", [
        ("AC", "Active", "재직"), ("LV", "On leave", "휴직"), ("LF", "Left", "퇴직")]),
    "DAY_STAT": ("Business Day Status", "영업일상태", [
        ("OP", "Open", "영업중"), ("CL", "Closed", "마감")]),
    "RUN_STAT": ("Batch Run Status", "배치실행상태", [
        ("OK", "Succeeded", "성공"), ("FL", "Failed", "실패"), ("RN", "Running", "실행중")]),
    "UNIT": ("Unit", "단위", [
        ("PCT", "Percent", "퍼센트"), ("DAY", "Days", "일"), ("BDY", "Business days", "영업일"),
        ("MTH", "Months", "개월"), ("YR", "Years", "년"), ("EUR", "Euro", "유로"), ("CNT", "Count", "건")]),
    "PROVINCE": ("Province", "지방", [
        ("L", "Leinster", "렌스터"), ("M", "Munster", "먼스터"), ("C", "Connacht", "코노트"),
        ("U", "Ulster (part of)", "얼스터(일부)")]),

    # ---- parties
    "PTY_TYP": ("Party Type", "고객구분", [
        ("P", "Person", "개인"), ("O", "Organisation", "법인")]),
    "TTL": ("Title", "호칭", [
        ("MR", "Mr", "Mr"), ("MRS", "Mrs", "Mrs"), ("MS", "Ms", "Ms"), ("MX", "Mx", "Mx"), ("DR", "Dr", "Dr")]),
    "GENDER": ("Gender", "성별", [
        ("M", "Male", "남"), ("F", "Female", "여"), ("X", "Not specified", "미지정")]),
    "RATE_GENDER": ("Rating Gender", "요율성별", [
        ("M", "Male (policies before 21 December 2012)", "남(2012-12-21 이전 계약)"),
        ("F", "Female (policies before 21 December 2012)", "여(2012-12-21 이전 계약)"),
        ("U", "Unisex", "남녀공통")]),
    "MARITAL": ("Marital Status", "혼인상태", [
        ("SG", "Single", "미혼"), ("MR", "Married", "기혼"), ("CP", "Civil partnership", "시민동반자"),
        ("SP", "Separated", "별거"), ("DV", "Divorced", "이혼"), ("WD", "Widowed", "사별")]),
    "INCOME_BAND": ("Income Band", "소득구간", [
        ("1", "Under 30,000 EUR", "3만 유로 미만"), ("2", "30,000 to 50,000 EUR", "3만~5만 유로"),
        ("3", "50,000 to 80,000 EUR", "5만~8만 유로"), ("4", "80,000 to 120,000 EUR", "8만~12만 유로"),
        ("5", "Over 120,000 EUR", "12만 유로 초과")]),
    "OCC_CLASS": ("Occupation Class", "직업등급", [
        ("1", "Professional and office", "사무·전문직"), ("2", "Light manual", "경작업"),
        ("3", "Skilled manual", "숙련 현장직"), ("4", "Heavy manual or hazardous", "중작업·위험직")]),
    "PTY_STAT": ("Party Status", "고객상태", [
        ("AC", "Active", "정상"), ("DM", "Dormant", "휴면"), ("DC", "Deceased", "사망"), ("CL", "Closed", "거래종료")]),
    "CHNL": ("Sales Channel", "판매채널", [
        ("DS", "Direct sales force", "전속영업"), ("TA", "Tied agent", "전속대리점"),
        ("BA", "Bancassurance", "방카슈랑스"), ("BK", "Broker", "중개사"), ("DR", "Direct (phone and web)", "다이렉트"),
        ("CS", "Corporate schemes", "단체")]),
    "ADDR_TYP": ("Address Type", "주소구분", [
        ("HM", "Home", "자택"), ("WK", "Work", "직장"), ("CR", "Correspondence", "우편물수령지")]),
    "CONTACT_TYP": ("Contact Type", "연락처구분", [
        ("MB", "Mobile", "휴대전화"), ("HP", "Home phone", "자택전화"), ("WP", "Work phone", "직장전화"),
        ("EM", "Email", "이메일")]),
    "CONSENT_TYP": ("Consent Type", "동의유형", [
        ("HD", "Processing of health data (GDPR Article 9)", "건강정보 처리(GDPR 제9조)"),
        ("TP", "Sharing with reinsurers and medical providers", "재보험사·의료기관 제공"),
        ("ED", "Documents by electronic means", "전자문서 수신"),
        ("MK", "Marketing", "마케팅 활용"), ("RS", "Research and analytics", "통계·분석 활용")]),
    "CAPTURE_CHNL": ("Capture Channel", "수집채널", [
        ("PA", "Paper form", "서면"), ("ES", "Electronic signature", "전자서명"), ("PH", "Recorded call", "녹취"),
        ("PT", "Customer portal", "고객포털"), ("AP", "Mobile app", "모바일앱")]),
    "REL_TYP": ("Relationship Type", "관계유형", [
        ("SP", "Spouse or civil partner", "배우자"), ("CH", "Child", "자녀"), ("PA", "Parent", "부모"),
        ("SB", "Sibling", "형제자매"), ("GD", "Guardian", "후견인"), ("EM", "Employer", "고용주"),
        ("KP", "Key person", "핵심인력")]),
    "CHG_TYP": ("Party Change Type", "고객정보변경유형", [
        ("NM", "Name", "성명"), ("AD", "Address", "주소"), ("CT", "Contact", "연락처"),
        ("OC", "Occupation", "직업"), ("ST", "Status", "상태"), ("CN", "Consent", "동의"),
        ("SM", "Smoker status", "흡연여부")]),
    "CHG_CHNL": ("Change Channel", "변경채널", [
        ("PH", "Phone", "전화"), ("PT", "Customer portal", "고객포털"), ("AP", "Mobile app", "모바일앱"),
        ("AV", "Adviser", "판매인"), ("LT", "Letter", "서신"), ("BT", "Batch", "배치")]),

    # ---- products
    "PROD_FAMILY": ("Product Family", "상품군", [
        ("TA", "Term assurance", "정기보험"), ("MP", "Mortgage protection", "주택담보대출 보장보험"),
        ("WL", "Whole of life", "종신보험"), ("SI", "Specified illness", "중대질병보험"),
        ("IP", "Income protection", "소득보장보험"), ("HC", "Hospital cash", "입원일당보험"),
        ("SP", "Savings plan (unit-linked)", "적립형 저축(변액)"), ("EN", "Endowment (with-profits)", "양로보험(유배당)"),
        ("PN", "Pension", "연금저축"), ("AN", "Annuity", "즉시연금"), ("GL", "Group life", "단체 사망보험"),
        ("GI", "Group income protection", "단체 소득보장보험")]),
    "PROD_BASIS": ("Product Basis", "상품유형", [
        ("PR", "Protection", "보장성"), ("SV", "Savings and investment", "저축성"), ("PN", "Pension", "연금"),
        ("AN", "Annuity", "연금지급")]),
    "PROFIT": ("Profit Participation", "배당구분", [
        ("NP", "Non-profit", "무배당"), ("WP", "With-profits", "유배당"), ("UL", "Unit-linked", "변액")]),
    "SII_LOB": ("Solvency II Line of Business (life)", "Solvency II 생명 사업라인", [
        ("29", "Health insurance (similar to life)", "건강보험(생명유사)"),
        ("30", "Insurance with profit participation", "유배당보험"),
        ("31", "Index-linked and unit-linked insurance", "지수연계·변액보험"),
        ("32", "Other life insurance", "기타 생명보험")]),
    "IFRS17_MODEL": ("IFRS 17 Measurement Model", "IFRS17 측정모형", [
        ("GMM", "General measurement model", "일반모형"), ("VFA", "Variable fee approach", "변동수수료접근법"),
        ("PAA", "Premium allocation approach", "보험료배분접근법")]),
    "PROD_STAT": ("Product Status", "상품상태", [
        ("SL", "On sale", "판매중"), ("CL", "Closed to new business", "판매중지"), ("DV", "In development", "개발중")]),
    "VER_STAT": ("Version Status", "버전상태", [
        ("AC", "In force", "적용중"), ("CL", "Closed", "종료")]),
    "BEN_ROLE": ("Benefit Role", "담보구분", [
        ("BS", "Basic benefit", "주계약"), ("RD", "Rider", "특약")]),
    "BEN_TYP": ("Benefit Type", "급부유형", [
        ("DT", "Death", "사망"), ("TI", "Terminal illness", "말기질환"), ("SI", "Specified illness", "중대질병"),
        ("PS", "Partial specified illness", "부분 중대질병"), ("CB", "Children's benefit", "자녀 보장"),
        ("IP", "Income replacement", "소득보장"), ("HC", "Hospital cash", "입원일당"),
        ("WP", "Waiver of premium", "납입면제"), ("AD", "Accidental death", "재해사망"),
        ("MT", "Maturity", "만기"), ("AN", "Annuity", "연금"), ("UV", "Value on death (unit-linked)", "사망 시 적립금")]),
    "BEN_BASIS": ("Benefit Basis", "급부산정기준", [
        ("LS", "Lump sum", "일시금"), ("IN", "Monthly income", "월지급"), ("DY", "Daily amount", "일당"),
        ("UV", "Unit value", "적립금")]),
    "RISK_TYP": ("Risk Type", "위험유형", [
        ("MT", "Mortality", "사망률"), ("SI", "Specified illness incidence", "중대질병 발생률"),
        ("IP", "Disability inception", "장해 발생률"), ("IR", "Disability recovery", "장해 회복률"),
        ("LG", "Annuitant mortality", "연금 생존자 사망률")]),
    "RULE_TYP": ("Underwriting Rule Type", "인수규칙유형", [
        ("AG", "Age", "연령"), ("SA", "Sum assured limit", "가입금액 한도"), ("BM", "Body mass index", "BMI"),
        ("OC", "Occupation", "직업"), ("DQ", "Disclosure answer", "고지 답변"), ("SM", "Smoker status", "흡연"),
        ("AC", "Aggregate cover (non-medical limit)", "누적가입액(무진단 한도)"),
        ("RI", "Reinsurer's automatic binding limit", "재보험 자동인수한도"),
        ("FN", "Financial underwriting", "재정심사")]),
    "RULE_OUTCOME": ("Rule Outcome", "규칙결과", [
        ("AC", "Accept", "승낙"), ("RF", "Refer to an underwriter", "심사자 이관"),
        ("EV", "Call for evidence", "추가서류 요청"), ("DC", "Decline", "거절")]),
    "FUND_TYP": ("Fund Type", "펀드유형", [
        ("CS", "Cash", "현금성"), ("BD", "Bond", "채권형"), ("MX", "Managed (mixed)", "혼합형"),
        ("EQ", "Equity", "주식형"), ("PR", "Property", "부동산형"), ("AB", "Absolute return", "절대수익형"),
        ("WP", "With-profits", "유배당")]),
    "PRICE_STAT": ("Price Status", "기준가상태", [
        ("PU", "Published", "공시"), ("PR", "Provisional", "잠정"),
        ("SU", "Dealing suspended", "거래정지")]),
    "PROD_DOC_TYP": ("Product Document Type", "상품문서유형", [
        ("PC", "Policy conditions", "약관"), ("KF", "Key features", "상품요약서"),
        ("KD", "Key information document (PRIIPs)", "핵심정보문서(PRIIPs)"),
        ("RP", "Statement of reasonable projection", "예상수익 설명서"), ("TS", "Terms summary", "주요내용 요약")]),

    # ---- distribution and commission
    "ORG_LVL": ("Organisation Level", "조직레벨", [
        ("HO", "Head office", "본사"), ("DV", "Division", "사업부"), ("RG", "Region", "지역본부"),
        ("AR", "Area", "지역단"), ("BR", "Branch or team", "지점·팀")]),
    "OPEN_STAT": ("Open Status", "운영상태", [
        ("OP", "Open", "운영"), ("CL", "Closed", "폐쇄")]),
    "INTMED_TYP": ("Intermediary Type", "중개기관유형", [
        ("BF", "Broker firm", "중개법인"), ("BK", "Bank partner", "제휴은행"), ("TA", "Tied agency", "전속대리점")]),
    "COMM_BASIS": ("Commission Basis", "수수료지급방식", [
        ("IN", "Indemnity (advanced, clawed back)", "선지급(환수조건)"),
        ("NI", "Non-indemnity (earned as received)", "수납시 지급"), ("LV", "Level", "균등")]),
    "PARTNER_STAT": ("Partner Status", "제휴상태", [
        ("AC", "Active", "정상"), ("SU", "Suspended", "정지"), ("TM", "Terminated", "해촉")]),
    "AGT_TYP": ("Seller Type", "판매인유형", [
        ("EA", "Employed adviser", "전속 재무설계 직원"), ("TA", "Tied agent", "전속대리점 판매인"),
        ("BS", "Bank staff", "은행 판매직원"), ("BA", "Broker adviser", "중개사 판매인"),
        ("TS", "Telesales", "전화판매")]),
    "QUAL": ("Qualification", "자격", [
        ("QFA", "Qualified Financial Adviser", "QFA"), ("CFP", "Certified Financial Planner", "CFP"),
        ("APA", "Accredited Product Adviser", "APA"), ("SUP", "Supervised (not yet qualified)", "감독하 판매(자격취득 전)")]),
    "MOVE_RSN": ("Move Reason", "소속변경사유", [
        ("JN", "Joined", "위촉"), ("PR", "Promotion", "승진"), ("TR", "Transfer", "이동"),
        ("RO", "Reorganisation", "조직개편"), ("RJ", "Rejoined", "재위촉")]),
    "COMM_TYP": ("Commission Type", "수수료유형", [
        ("IN", "Initial", "초년도"), ("RN", "Renewal", "계속"), ("TR", "Trail (fund-based)", "적립금 기준 계속"),
        ("PB", "Persistency bonus", "유지보너스"), ("SP", "Single premium", "일시납")]),
    "COMM_ENTRY": ("Commission Entry Type", "수수료원장구분", [
        ("CA", "Calculated", "계산"), ("CF", "Confirmed", "확정"), ("PD", "Paid", "지급"),
        ("CB", "Clawed back", "환수")]),
    "STMT_STAT": ("Statement Status", "명세서상태", [
        ("DR", "Draft", "작성"), ("IS", "Issued", "발행"), ("PD", "Paid", "지급완료")]),

    # ---- new business and underwriting
    "COVER_BASIS": ("Cover Basis", "피보험자구성", [
        ("SL", "Single life", "단생"), ("JF", "Joint life, first death", "연생(선사망)"),
        ("DL", "Dual life", "개별 2인")]),
    "PAY_FREQ": ("Payment Frequency", "납입주기", [
        ("MO", "Monthly", "월납"), ("QT", "Quarterly", "3개월납"), ("HY", "Half-yearly", "6개월납"),
        ("AN", "Annually", "연납"), ("SP", "Single premium", "일시납")]),
    "PAY_MTHD": ("Payment Method", "납입방법", [
        ("DD", "SEPA direct debit", "SEPA 자동이체"), ("CC", "Card", "카드"), ("BT", "Bank transfer", "계좌송금"),
        ("PR", "Payroll deduction", "급여공제"), ("CQ", "Cheque", "수표")]),
    "APP_STAT": ("Application Status", "청약상태", [
        ("RC", "Received", "접수"), ("UW", "In underwriting", "심사중"), ("PE", "Pending evidence", "서류대기"),
        ("AC", "Accepted", "승낙"), ("CO", "Counter-offer made", "조건부 승낙 제시"), ("DC", "Declined", "거절"),
        ("PP", "Postponed", "연기"), ("WD", "Withdrawn", "철회"), ("NT", "Not taken up", "미성립"),
        ("IS", "Issued", "계약성립")]),
    "APP_BEN_STAT": ("Applied Benefit Status", "청약담보상태", [
        ("AC", "Accepted as applied", "청약대로 승낙"), ("MD", "Accepted with terms", "조건부 승낙"),
        ("DC", "Declined", "거절"), ("WD", "Withdrawn", "철회")]),
    "APP_ROLE": ("Application Party Role", "청약관계자역할", [
        ("BN", "Beneficiary", "수익자"), ("AS", "Assignee (lender)", "질권자(대출기관)"),
        ("TR", "Trustee", "수탁자"), ("PY", "Premium payer", "납입자")]),
    "DISCL_SECTION": ("Disclosure Section", "고지영역", [
        ("HL", "Health", "건강"), ("LS", "Lifestyle", "생활습관"), ("FH", "Family history", "가족력"),
        ("OC", "Occupation", "직업"), ("TR", "Travel and residence", "여행·거주"), ("FN", "Financial", "재정")]),
    "EVID_TYP": ("Medical Evidence Type", "심사자료유형", [
        ("GP", "GP report", "주치의 소견서"), ("PM", "Nurse screening", "간호사 방문검진"),
        ("BL", "Blood profile", "혈액검사"), ("EC", "ECG", "심전도"), ("MD", "Medical examination", "의사 진단"),
        ("TU", "Tele-underwriting interview", "전화심사"), ("FQ", "Financial questionnaire", "재정질문서")]),
    "EVID_RESULT": ("Evidence Result", "심사자료결과", [
        ("NR", "Normal", "정상"), ("AB", "Abnormal", "이상"), ("IC", "Inconclusive", "판정불가"),
        ("OS", "Outstanding", "미회신")]),
    "DECISION_LVL": ("Decision Level", "결정단계", [
        ("AU", "Automatic", "자동심사"), ("UW", "Underwriter", "심사자"), ("SU", "Senior underwriter", "선임심사자"),
        ("CM", "Chief Medical Officer", "의적심사"), ("RI", "Reinsurer (facultative)", "재보험사(임의)")]),
    "UW_DECISION": ("Underwriting Decision", "인수결정", [
        ("ST", "Standard", "표준체"), ("RT", "Rated", "할증"), ("EX", "Exclusion", "부담보"),
        ("PP", "Postponed", "연기"), ("DC", "Declined", "거절")]),
    "UW_RSN": ("Underwriting Reason", "인수사유", [
        ("MD", "Medical history", "병력"), ("BM", "Body mass index", "BMI"), ("OC", "Occupation", "직업"),
        ("PU", "Hazardous pursuits", "위험취미"), ("TR", "Travel or residence", "여행·거주"),
        ("FN", "Financial", "재정"), ("FH", "Family history", "가족력"), ("SM", "Smoking", "흡연"),
        ("AG", "Age or limits", "연령·한도")]),

    # ---- policies
    "POL_STAT": ("Policy Status", "계약상태", [
        ("IF", "In force", "정상"), ("PH", "Premium holiday", "납입유예"), ("PU", "Paid-up", "납입중지(감액완납)"),
        ("LP", "Lapsed", "실효"), ("SR", "Surrendered", "해지"), ("CO", "Cancelled in cooling-off", "청약철회"),
        ("MT", "Matured", "만기"), ("DC", "Ended by death claim", "사망소멸"), ("EX", "Expired", "기간만료"),
        ("CV", "Converted", "전환")]),
    "STAT_RSN": ("Status Reason", "상태변경사유", [
        ("NB", "New business", "신계약"), ("NP", "Non-payment", "미납"), ("RQ", "Customer request", "고객요청"),
        ("CL", "Claim", "보험금"), ("MT", "Maturity", "만기"), ("EX", "End of term", "기간만료"),
        ("CO", "Cooling-off", "청약철회"), ("CV", "Conversion option", "전환특약"), ("RI", "Reinstated", "부활"),
        ("PU", "Made paid-up", "감액완납")]),
    "POL_ROLE": ("Policy Party Role", "계약관계자역할", [
        ("OW", "Policyholder", "계약자"), ("L1", "Life assured", "주피보험자"), ("L2", "Second life assured", "종피보험자"),
        ("PY", "Premium payer", "납입자"), ("BN", "Beneficiary", "수익자"), ("TR", "Trustee", "수탁자"),
        ("AS", "Assignee", "질권자"), ("AT", "Attorney", "대리인")]),
    "BEN_STAT": ("Benefit Status", "담보상태", [
        ("IF", "In force", "유지"), ("TM", "Terminated", "소멸"), ("CL", "Claimed", "지급완료"),
        ("EX", "Expired", "만료")]),
    "UNIT_TXN_TYP": ("Unit Transaction Type", "적립금거래유형", [
        ("AL", "Premium allocation", "보험료 투입"), ("SI", "Switch in", "펀드변경 입"), ("SO", "Switch out", "펀드변경 출"),
        ("PF", "Policy fee", "계약관리비용"), ("RC", "Risk benefit charge", "위험보험료"),
        ("MC", "Fund management charge", "펀드운용보수"), ("WD", "Partial withdrawal", "중도인출"),
        ("SR", "Full surrender", "해지"), ("DT", "Death", "사망"), ("MT", "Maturity", "만기"),
        ("LB", "Loyalty bonus", "장기유지보너스")]),
    "BONUS_TYP": ("Bonus Type", "배당유형", [
        ("RV", "Reversionary (annual)", "연례 배당"), ("TB", "Terminal", "종료 배당")]),
    "ALT_TYP": ("Alteration Type", "계약변경유형", [
        ("CB", "Change of bank mandate", "납입계좌 변경"), ("CF", "Change of frequency", "납입주기 변경"),
        ("CD", "Change of collection day", "이체일 변경"), ("IA", "Indexation accepted", "물가연동 증액 수락"),
        ("ID", "Indexation declined", "물가연동 증액 거절"), ("RS", "Sum assured reduced", "감액"),
        ("IS", "Sum assured increased", "증액"), ("RR", "Rider removed", "특약 해지"), ("RA", "Rider added", "특약 부가"),
        ("CO", "Change of ownership", "계약자 변경"), ("AS", "Assignment", "질권설정"),
        ("AR", "Assignment released", "질권해지"), ("BN", "Beneficiary or trust change", "수익자·신탁 변경"),
        ("FS", "Fund switch", "펀드변경"), ("PU", "Made paid-up", "감액완납"), ("PH", "Premium holiday", "납입유예"),
        ("CV", "Conversion option exercised", "전환특약 행사"), ("RD", "Redirection of future premiums", "향후 보험료 배분 변경")]),
    "ALT_STAT": ("Alteration Status", "변경처리상태", [
        ("RQ", "Requested", "접수"), ("AP", "Applied", "처리완료"), ("RJ", "Rejected", "반려"),
        ("WD", "Withdrawn", "취소")]),
    "LOAN_STAT": ("Policy Loan Status", "약관대출상태", [
        ("OP", "Open", "대출중"), ("RP", "Repaid", "상환완료"), ("OS", "Offset at claim or surrender", "지급액 상계")]),
    "LOAN_TXN_TYP": ("Loan Transaction Type", "대출거래유형", [
        ("AD", "Advance", "대출실행"), ("RP", "Repayment", "원금상환"), ("IC", "Interest charged", "이자발생"),
        ("IP", "Interest paid", "이자납입"), ("OF", "Offset", "상계")]),
    "SURR_TYP": ("Payout Type", "해지·인출유형", [
        ("FS", "Full surrender", "해지"), ("PW", "Partial withdrawal", "중도인출"),
        ("CO", "Cooling-off cancellation", "청약철회"), ("TF", "Transfer out (pension)", "타사 이전(연금)"),
        ("LV", "Lapse with a value", "실효 환급")]),
    "SURR_STAT": ("Payout Status", "지급처리상태", [
        ("RQ", "Requested", "접수"), ("PD", "Paid", "지급"), ("CN", "Cancelled", "취소")]),
    "REINST_DECISION": ("Reinstatement Decision", "부활결정", [
        ("AC", "Accepted", "승낙"), ("RT", "Accepted with rating", "할증 승낙"), ("DC", "Declined", "거절")]),
    "DOC_ISSUE_TYP": ("Issued Document Type", "발급문서유형", [
        ("SC", "Policy schedule", "보험증권"), ("BS", "Annual benefit statement", "연간 보장내역서"),
        ("TC", "Tax relief certificate", "세금공제 증명서"), ("PC", "Premium payment certificate", "납입증명서"),
        ("SV", "Surrender value quotation", "해약환급금 안내서"), ("AS", "Assignment acknowledgement", "질권설정 확인서"),
        ("PE", "Pension statement", "연금 적립 명세서")]),
    "DELIVERY_CHNL": ("Delivery Channel", "발송채널", [
        ("PO", "Post", "우편"), ("EM", "Email", "이메일"), ("PT", "Customer portal", "고객포털"),
        ("SM", "SMS", "문자"), ("AP", "App notification", "앱 알림")]),
    "ANNUITY_TYP": ("Annuity Type", "연금형태", [
        ("SL", "Single life", "단생"), ("JL", "Joint life", "부부형"), ("GT", "Guaranteed period", "보증기간부")]),
    "SCHEME_TYP": ("Pension Arrangement", "연금유형", [
        ("PP", "Personal pension", "개인연금"), ("PR", "PRSA", "PRSA"), ("PB", "Personal retirement bond", "퇴직연금 이전계좌"),
        ("EX", "Executive pension", "임원연금"), ("AR", "Approved retirement fund", "승인 은퇴펀드(ARF)")]),

    # ---- billing
    "METHOD_TYP": ("Payment Method Type", "결제수단유형", [
        ("DD", "SEPA direct debit mandate", "SEPA 자동이체 위임"), ("CC", "Card token", "카드 토큰")]),
    "SEQ_TYP": ("SEPA Sequence Type (pain.008)", "SEPA 순서유형", [
        ("FRST", "First", "최초"), ("RCUR", "Recurrent", "반복"), ("FNAL", "Final", "최종"), ("OOFF", "One-off", "1회")]),
    "METHOD_STAT": ("Payment Method Status", "결제수단상태", [
        ("AC", "Active", "사용"), ("CN", "Cancelled", "해지"), ("EX", "Expired (36 months unused)", "만료(36개월 미사용)"),
        ("SU", "Suspended", "정지")]),
    "INST_STAT": ("Instalment Status", "회차상태", [
        ("DU", "Due", "청구"), ("PD", "Paid", "수납"), ("UP", "Unpaid", "미납"), ("RT", "Returned", "반환"),
        ("WV", "Waived (waiver of premium)", "납입면제"), ("HL", "Premium holiday", "납입유예"), ("CN", "Cancelled", "취소")]),
    "RETURN_RSN": ("Return Reason (ISO 20022)", "반환사유(ISO 20022)", [
        ("AC01", "Incorrect account number", "계좌번호 오류"), ("AC04", "Closed account", "해지계좌"),
        ("AC06", "Blocked account", "거래정지 계좌"), ("AM04", "Insufficient funds", "잔액부족"),
        ("MD01", "No mandate", "위임 없음"), ("MD06", "Refund requested by the payer", "납입자 환불요청"),
        ("MS02", "Refused by the payer", "납입자 거부"), ("MS03", "Reason not specified", "사유 미기재"),
        ("SL01", "Service of the payer's bank", "납입자 은행 서비스")]),
    "COLL_RUN_STAT": ("Collection Run Status", "출금파일상태", [
        ("SB", "Submitted", "전송"), ("ST", "Settled", "정산"), ("RJ", "Rejected", "거부")]),
    "PMT_PURPOSE": ("Payment Purpose", "결제목적", [
        ("FP", "First premium", "초회보험료"), ("AR", "Arrears", "미납보험료"), ("LR", "Loan repayment", "대출상환"),
        ("RN", "Reinstatement", "부활"), ("TP", "Top-up", "추가납입")]),
    "PMT_RESULT": ("Payment Result", "결제결과", [
        ("OK", "Approved", "승인"), ("DN", "Declined", "거절"), ("ER", "Error", "오류"), ("CN", "Abandoned", "중단")]),
    "REFUND_TYP": ("Refund Type", "환급유형", [
        ("CO", "Cooling-off", "청약철회"), ("OV", "Overpayment", "과납"), ("DC", "Premiums after death", "사망 후 납입분"),
        ("DP", "Duplicate payment", "이중납입")]),
    "REFUND_STAT": ("Refund Status", "환급상태", [
        ("RQ", "Requested", "접수"), ("PD", "Paid", "지급"), ("CN", "Cancelled", "취소")]),
    "NOTICE_TYP": ("Arrears Notice Type", "미납안내유형", [
        ("MP", "Missed payment", "미납 안내"), ("R1", "Reminder", "납입 독촉"), ("LW", "Lapse warning", "실효 예고"),
        ("LC", "Lapse confirmation", "실효 통지"), ("RO", "Reinstatement offer", "부활 안내")]),
    "NOTICE_RESULT": ("Notice Result", "안내결과", [
        ("PD", "Paid after notice", "납입"), ("LP", "Lapsed", "실효"), ("OP", "Open", "진행중")]),

    # ---- claims
    "CLM_TYP": ("Claim Type", "청구유형", [
        ("DT", "Death", "사망"), ("TI", "Terminal illness", "말기질환"), ("SI", "Specified illness", "중대질병"),
        ("PS", "Partial specified illness", "부분 중대질병"), ("CB", "Children's benefit", "자녀 보장"),
        ("IP", "Income protection", "소득보장"), ("HC", "Hospital cash", "입원일당"), ("WP", "Waiver of premium", "납입면제"),
        ("AD", "Accidental death", "재해사망"), ("MT", "Maturity", "만기")]),
    "CLM_STAT": ("Claim Status", "청구상태", [
        ("RG", "Registered", "접수"), ("AS", "Assessing", "심사중"), ("PI", "Pending information", "서류보완"),
        ("AP", "Admitted", "지급결정"), ("DC", "Declined", "부지급"), ("PD", "Paid", "지급완료"),
        ("CL", "Closed", "종결"), ("RO", "Reopened", "재개"), ("WD", "Withdrawn", "취하")]),
    "CAUSE": ("Cause Group (ICD-10 chapter)", "원인군(ICD-10 대분류)", [
        ("NE", "Neoplasms (C00-D48)", "신생물"), ("CV", "Circulatory (I00-I99)", "순환계"),
        ("RS", "Respiratory (J00-J99)", "호흡계"), ("NV", "Nervous system (G00-G99)", "신경계"),
        ("MH", "Mental and behavioural (F00-F99)", "정신·행동"), ("MS", "Musculoskeletal (M00-M99)", "근골격계"),
        ("AC", "External causes and injury (S00-Y98)", "외인·손상"), ("OT", "Other", "기타")]),
    "LIABILITY": ("Liability", "면부책", [
        ("AD", "Admitted", "지급"), ("PA", "Partly admitted", "일부지급"), ("DC", "Declined", "부지급"),
        ("EX", "Excluded", "면책")]),
    "DECLINE_RSN": ("Decline Reason", "부지급사유", [
        ("NP", "Non-disclosure or misrepresentation", "고지의무 위반"), ("EX", "Exclusion applies", "면책사항"),
        ("SP", "Survival period not met", "생존기간 미충족"), ("DF", "Definition not met", "지급기준 미충족"),
        ("DP", "Deferred period not served", "대기기간 미경과"), ("LP", "Policy not in force", "계약 효력 없음"),
        ("FR", "Fraud", "사기")]),
    "REMEDY": ("Remedy (Consumer Insurance Contracts Act 2019)", "구제조치(소비자보험계약법 2019)", [
        ("FP", "Paid in full", "전액지급"), ("PR", "Proportionate reduction", "비례감액"),
        ("AV", "Avoided (fraudulent)", "계약해제(사기)"), ("NA", "Not applicable", "해당없음")]),
    "CLM_DOC_TYP": ("Claim Document Type", "청구서류유형", [
        ("CF", "Claim form", "청구서"), ("DC", "Death certificate", "사망진단서"), ("MR", "Medical report", "의무기록"),
        ("AP", "Attending physician's statement", "주치의 소견서"), ("ID", "Proof of identity", "신분증명"),
        ("GP", "Grant of probate or administration", "유언검인·상속관리 증서"), ("CR", "Coroner's report", "검시관 보고서"),
        ("PS", "Payslips and earnings", "급여명세"), ("HD", "Hospital discharge", "퇴원확인서"), ("BK", "Bank details", "계좌정보")]),
    "VERIFY_STAT": ("Verification Status", "확인상태", [
        ("RC", "Received", "접수"), ("OK", "Verified", "확인"), ("RJ", "Rejected", "반려"), ("MS", "Missing", "미제출")]),
    "ASMT_LVL": ("Assessment Level", "심사단계", [
        ("AU", "Automated", "자동심사"), ("CA", "Claims assessor", "심사자"), ("SA", "Senior assessor", "선임심사자"),
        ("CM", "Chief Medical Officer", "의적심사"), ("RI", "Reinsurer referral", "재보험사 협의")]),
    "ASMT_RESULT": ("Assessment Result", "심사결과", [
        ("AD", "Admit", "지급"), ("PI", "Information needed", "서류보완"), ("DC", "Decline", "부지급"),
        ("RF", "Refer", "상위이관")]),
    "INV_TYP": ("Investigation Type", "조사유형", [
        ("MR", "Medical records review", "의무기록 조사"), ("FI", "Field investigation", "현장조사"),
        ("SI", "Special investigation", "특별조사"), ("IM", "Independent medical examination", "독립 의료심사")]),
    "INV_FINDING": ("Investigation Finding", "조사결과", [
        ("NF", "Nothing found", "이상없음"), ("ND", "Non-disclosure found", "고지위반 확인"),
        ("FR", "Fraud suspected", "사기의심"), ("IC", "Inconclusive", "판단불가")]),
    "CLM_PMT_TYP": ("Claim Payment Type", "보험금지급유형", [
        ("LS", "Lump sum", "일시금"), ("IB", "Income benefit instalment", "소득보장 정기지급"),
        ("IN", "Interest on late settlement", "지연이자"), ("RV", "Reversal", "환수")]),
    "PMT_MTHD": ("Payout Method", "지급방법", [
        ("CT", "SEPA credit transfer", "SEPA 송금"), ("CQ", "Cheque", "수표"), ("OF", "Offset", "상계")]),
    "PMT_STAT": ("Payout Status", "송금상태", [
        ("IS", "Issued", "지급지시"), ("ST", "Settled", "지급완료"), ("RT", "Returned", "반송"), ("CN", "Cancelled", "취소")]),

    # ---- reinsurance
    "TREATY_TYP": ("Treaty Type", "특약유형", [
        ("QS", "Quota share", "비례(QS)"), ("SP", "Surplus", "초과액"), ("CA", "Catastrophe excess of loss", "거대재해 초과손해")]),
    "REIN_BASIS": ("Reinsurance Basis", "출재방식", [
        ("RP", "Risk premium", "위험보험료"), ("OT", "Original terms", "원보험조건")]),
    "CESS_STAT": ("Cession Status", "출재상태", [
        ("AC", "Active", "유지"), ("TM", "Terminated", "종료"), ("CL", "Claimed", "회수")]),

    # ---- finance
    "ACCT_CLASS": ("Account Class", "계정분류", [
        ("AS", "Asset", "자산"), ("LB", "Liability", "부채"), ("EQ", "Equity", "자본"), ("IN", "Income", "수익"),
        ("EX", "Expense", "비용")]),
    "IFRS17_LINE": ("IFRS 17 Line", "IFRS17 표시항목", [
        ("IR", "Insurance revenue", "보험수익"), ("IS", "Insurance service expenses", "보험서비스비용"),
        ("RI", "Reinsurance contracts held", "보유재보험"), ("IF", "Insurance finance income or expenses", "보험금융손익"),
        ("NA", "Not an IFRS 17 line", "해당없음")]),
    "DR_CR": ("Debit or Credit", "차대구분", [
        ("DR", "Debit", "차변"), ("CR", "Credit", "대변")]),
    "PROFIT_GRP": ("Profitability Group (IFRS 17, paragraph 16)", "수익성 집합(IFRS17 문단16)", [
        ("ON", "Onerous at initial recognition", "손실부담"),
        ("NS", "No significant possibility of becoming onerous", "손실부담 가능성 유의적이지 않음"),
        ("RM", "Remaining", "기타")]),
    "JRNL_SRC": ("Journal Source", "분개원천", [
        ("BI", "Billing", "수납"), ("CL", "Claims", "보험금"), ("CM", "Commission", "수수료"),
        ("RI", "Reinsurance", "재보험"), ("SV", "Surrenders and payouts", "해지·인출"), ("LN", "Policy loans", "약관대출"),
        ("UL", "Unit funds", "적립금"), ("AN", "Annuities", "연금지급"), ("AC", "Actuarial valuation", "계리평가")]),

    # ---- service and audit
    "CONTACT_CHNL": ("Contact Channel", "상담채널", [
        ("PH", "Phone", "전화"), ("EM", "Email", "이메일"), ("WC", "Web chat", "채팅"), ("PT", "Customer portal", "고객포털"),
        ("AV", "Adviser", "판매인"), ("LT", "Letter", "서신"), ("AP", "Mobile app", "모바일앱")]),
    "DIRECTION": ("Direction", "방향", [
        ("IN", "Inbound", "인바운드"), ("OU", "Outbound", "아웃바운드")]),
    "TOPIC": ("Contact Topic", "상담주제", [
        ("BL", "Billing", "수납"), ("CL", "Claims", "보험금"), ("AL", "Alterations", "계약변경"),
        ("SV", "Values and surrender", "환급금·해지"), ("TX", "Tax certificates", "세금 증명"), ("PN", "Pensions", "연금"),
        ("BR", "Bereavement", "사망 안내"), ("CM", "Complaint", "민원"), ("GN", "General", "일반")]),
    "CONTACT_RESULT": ("Contact Result", "상담결과", [
        ("RS", "Resolved", "해결"), ("FU", "Follow-up", "후속처리"), ("TR", "Transferred", "이관"),
        ("CB", "Callback", "콜백")]),
    "CMPL_CAT": ("Complaint Category", "민원유형", [
        ("SL", "Sales and advice", "판매·권유"), ("CL", "Claim decision", "보험금 결정"), ("SV", "Service and delay", "서비스·지연"),
        ("BL", "Billing", "수납"), ("CH", "Charges", "비용"), ("IN", "Investment performance", "투자성과"),
        ("DP", "Data protection", "개인정보")]),
    "CMPL_OUTCOME": ("Complaint Outcome", "민원결과", [
        ("UP", "Upheld", "수용"), ("PU", "Partly upheld", "일부수용"), ("NU", "Not upheld", "불수용"), ("WD", "Withdrawn", "취하")]),
    "CMPL_STAT": ("Complaint Status", "민원상태", [
        ("OP", "Open", "처리중"), ("CL", "Closed", "종결"), ("OM", "With the Ombudsman", "옴부즈만 진행")]),
    "AUDIT_ACTION": ("Audit Action", "감사행위", [
        ("C", "Create", "생성"), ("R", "Read", "조회"), ("U", "Update", "수정"), ("D", "Delete", "삭제"), ("X", "Export", "반출")]),
    "ACCESS_TYP": ("Access Type", "접근유형", [
        ("VW", "View", "조회"), ("SR", "Search", "검색"), ("EX", "Export", "다운로드"), ("PR", "Print", "출력")]),
    "ACCESS_PURPOSE": ("Access Purpose", "접근목적", [
        ("CS", "Customer service", "고객상담"), ("UW", "Underwriting", "인수심사"), ("CL", "Claims", "보험금"),
        ("AU", "Audit", "감사"), ("DS", "Data subject request", "정보주체 요청"), ("FR", "Fraud prevention", "사기방지"),
        ("AC", "Actuarial", "계리")]),
    "DSR_TYP": ("Data Subject Request Type (GDPR)", "정보주체 요청유형(GDPR)", [
        ("AC", "Access (Article 15)", "열람(제15조)"), ("RE", "Rectification (Article 16)", "정정(제16조)"),
        ("ER", "Erasure (Article 17)", "삭제(제17조)"), ("RS", "Restriction (Article 18)", "처리제한(제18조)"),
        ("PO", "Portability (Article 20)", "이동(제20조)"), ("OB", "Objection (Article 21)", "반대(제21조)")]),
    "DSR_OUTCOME": ("Request Outcome", "요청처리결과", [
        ("FU", "Fulfilled", "이행"), ("PF", "Partly fulfilled", "일부이행"), ("RF", "Refused under an exemption", "예외사유 거부"),
        ("WD", "Withdrawn", "취하")]),

    # ---- the digital channel (KMLDG01)
    "ACCOUNT_STAT": ("Online Account Status", "온라인회원상태", [
        ("AC", "Active", "정상"), ("PE", "Pending verification", "인증대기"), ("LK", "Locked", "잠김"), ("CL", "Closed", "탈퇴")]),
    "LOGIN_RESULT": ("Login Result", "로그인결과", [
        ("OK", "Signed in", "성공"), ("PW", "Wrong password", "비밀번호 오류"), ("MF", "Second factor failed", "2차인증 실패"),
        ("LK", "Account locked", "계정잠김")]),
    "IDV_METHOD": ("Identity Check Method", "본인확인방법", [
        ("DL", "Document and liveness", "신분증·얼굴인증"), ("BV", "Bank account verification", "계좌인증"),
        ("OT", "One-time passcode", "일회용 비밀번호")]),
    "IDV_PURPOSE": ("Identity Check Purpose", "본인확인목적", [
        ("RG", "Registration", "회원가입"), ("AP", "Application", "청약"), ("CL", "Claim", "청구"),
        ("AL", "Alteration", "계약변경"), ("PW", "Password reset", "비밀번호 재설정")]),
    "IDV_RESULT": ("Identity Check Result", "본인확인결과", [
        ("PS", "Passed", "통과"), ("FL", "Failed", "실패"), ("RF", "Referred", "수동확인")]),
    "QUOTE_STAT": ("Quote Status", "설계상태", [
        ("CA", "Calculated", "계산"), ("SV", "Saved", "저장"), ("AP", "Applied for", "청약연결"), ("EX", "Expired", "만료")]),
    "DRAFT_STEP": ("Application Draft Step", "온라인청약단계", [
        ("AP", "Applicant", "가입자정보"), ("HL", "Health questions", "건강고지"), ("CV", "Cover and beneficiaries", "보장·수익자"),
        ("PY", "Payment mandate", "자동이체 위임"), ("SG", "Signature", "서명"), ("SB", "Submitted", "제출"),
        ("EX", "Expired", "만료")]),
    "SIGN_PURPOSE": ("Signature Purpose", "서명목적", [
        ("AP", "Application", "청약"), ("MN", "Direct debit mandate", "자동이체 위임"), ("AL", "Alteration", "계약변경"),
        ("CL", "Claim", "청구"), ("DC", "Declaration", "확인서")]),
    "SIGN_LEVEL": ("Electronic Signature Level (eIDAS)", "전자서명 수준(eIDAS)", [
        ("SES", "Simple", "단순"), ("AES", "Advanced", "고급"), ("QES", "Qualified", "적격")]),
    "INQ_CAT": ("Inquiry Category", "문의유형", [
        ("BL", "Billing", "수납"), ("CL", "Claims", "보험금"), ("AL", "Alterations", "계약변경"), ("SV", "Values", "환급금"),
        ("TX", "Tax", "세금"), ("PT", "Portal", "포털 이용"), ("OT", "Other", "기타")]),
    "INQ_STAT": ("Inquiry Status", "문의상태", [
        ("OP", "Open", "접수"), ("AN", "Answered", "답변완료"), ("CL", "Closed", "종결")]),
    "NOTIF_TYP": ("Notification Type", "알림유형", [
        ("PD", "Payment due", "납입예정"), ("PF", "Payment failed", "출금실패"), ("CL", "Claim update", "청구진행"),
        ("DC", "Document available", "문서도착"), ("AL", "Alteration done", "변경완료"), ("SC", "Security", "보안")]),
}
