# Kestrelmoor Life DAC: rows and size by scale factor

Written by `tools/life_model.py`. A table of kind `fixed` (reference data, the calendar, collection runs) has the same rows at every scale; every other table grows with the scale factor (docs/adr/0010). Sizes are an estimate from the declared types (a varchar three tenths full, indexes a third more), not a measurement.

| | SF 0.01 | SF 0.1 | SF 1 | SF 10 |
|---|---:|---:|---:|---:|
| Rows | 1,339,283 | 9,317,548 | 89,100,208 | 886,926,808 |
| Size | 290.6 MB | 2.5 GB | 24.2 GB | 241.6 GB |

## By table, largest first

| Table | 한글 | Kind | Partitioned | SF 0.01 | SF 0.1 | SF 1 | SF 10 | Size at SF 1 |
|---|---|---|---|---:|---:|---:|---:|---:|
| `LFAUD.AUDIT_LOG` | 감사로그 | log | LOG_TS, 2024-01 to 2026-12 | 27,000 | 270,000 | 2,700,000 | 27,000,000 | 8.4 GB |
| `LFNB.DISCLOSURE` | 고지 | transaction |  | 59,000 | 590,000 | 5,900,000 | 59,000,000 | 2.8 GB |
| `LFBIL.PREM_INST` | 보험료회차 | history | DUE_DT, 2024-01 to 2026-12 | 126,000 | 1,260,000 | 12,600,000 | 126,000,000 | 1.6 GB |
| `LFPOL.POL_ALTERATION` | 계약변경 | history | REQ_TS, 2019-01 to 2026-12 | 6,900 | 69,000 | 690,000 | 6,900,000 | 1.1 GB |
| `LFPOL.UNIT_TXN` | 적립금거래 | history | TXN_DT, 2023-01 to 2026-12 | 118,000 | 1,180,000 | 11,800,000 | 118,000,000 | 1.1 GB |
| `LFSVC.CONTACT_LOG` | 고객상담이력 | history | CONTACT_TS, 2024-01 to 2026-12 | 21,000 | 210,000 | 2,100,000 | 21,000,000 | 1,012.0 MB |
| `LFACC.JOURNAL` | 회계분개 | history | ENTRY_DT, 2024-01 to 2026-12 | 58,000 | 580,000 | 5,800,000 | 58,000,000 | 855.5 MB |
| `LFACC.VAL_SNAPSHOT` | 책임준비금스냅샷 | history | SNAP_DT, 2025-12 to 2026-12 | 55,000 | 550,000 | 5,500,000 | 55,000,000 | 671.4 MB |
| `LFDIG.login_event` | 로그인이력 | log | occurred_at, 2024-01 to 2026-12 | 24,000 | 240,000 | 2,400,000 | 24,000,000 | 650.0 MB |
| `LFPTY.PTY_CHG_HIST` | 고객정보변경이력 | history | CHG_TS, 2019-01 to 2026-12 | 13,500 | 135,000 | 1,350,000 | 13,500,000 | 643.7 MB |
| `LFPOL.POL_BEN` | 계약담보 | master |  | 19,000 | 190,000 | 1,900,000 | 19,000,000 | 587.1 MB |
| `LFCOM.COMM_LEDGER` | 수수료원장 | history | SETL_MTH_DT, 2024-01 to 2026-12 | 36,000 | 360,000 | 3,600,000 | 36,000,000 | 439.5 MB |
| `LFNB.UW_DECISION` | 인수심사결정 | transaction |  | 10,200 | 102,000 | 1,020,000 | 10,200,000 | 389.1 MB |
| `LFRI.CESS_SETTLEMENT` | 출재정산 | history | SETL_MTH_DT, 2024-01 to 2026-12 | 30,800 | 308,000 | 3,080,000 | 30,800,000 | 329.0 MB |
| `LFPOL.DOC_ISSUE` | 문서발급이력 | history | ISSUE_TS, 2019-01 to 2026-12 | 29,000 | 290,000 | 2,900,000 | 29,000,000 | 250.8 MB |
| `LFNB.APP_BEN` | 청약담보 | transaction |  | 21,500 | 215,000 | 2,150,000 | 21,500,000 | 226.9 MB |
| `LFAUD.PII_ACCESS_LOG` | 개인정보접근기록 | log | ACCESS_TS, 2024-01 to 2026-12 | 19,000 | 190,000 | 1,900,000 | 19,000,000 | 207.8 MB |
| `LFNB.APPLICATION` | 청약 | transaction |  | 9,050 | 90,500 | 905,000 | 9,050,000 | 196.8 MB |
| `LFPOL.POL_PARTY` | 계약관계자 | master |  | 22,500 | 225,000 | 2,250,000 | 22,500,000 | 174.5 MB |
| `LFBIL.PAY_METHOD` | 결제수단 | master |  | 6,100 | 61,000 | 610,000 | 6,100,000 | 174.5 MB |
| `LFPTY.PARTY` | 고객 | master |  | 5,150 | 51,500 | 515,000 | 5,150,000 | 170.9 MB |
| `LFDIG.inquiry` | 1:1문의 | transaction |  | 520 | 5,200 | 52,000 | 520,000 | 167.4 MB |
| `LFPOL.POLICY` | 보험계약 | master |  | 7,800 | 78,000 | 780,000 | 7,800,000 | 163.7 MB |
| `LFPTY.PTY_CONSENT` | 고객동의 | master |  | 18,500 | 185,000 | 1,850,000 | 18,500,000 | 162.3 MB |
| `LFDIG.cookie_consent` | 쿠키동의 | log |  | 11,000 | 110,000 | 1,100,000 | 11,000,000 | 156.7 MB |
| `LFDIG.notification` | 알림 | log |  | 9,000 | 90,000 | 900,000 | 9,000,000 | 153.4 MB |
| `LFPTY.PTY_CONTACT` | 고객연락처 | master |  | 10,800 | 108,000 | 1,080,000 | 10,800,000 | 140.1 MB |
| `LFPTY.PTY_ADDR` | 고객주소 | master |  | 6,900 | 69,000 | 690,000 | 6,900,000 | 122.0 MB |
| `LFDIG.e_signature` | 전자서명 | log |  | 6,900 | 69,000 | 690,000 | 6,900,000 | 122.0 MB |
| `LFDIG.app_draft` | 온라인청약진행 | transaction |  | 1,700 | 17,000 | 170,000 | 1,700,000 | 108.1 MB |
| `LFPOL.POL_STAT_HIST` | 계약상태이력 | history | CHG_TS, 2019-01 to 2026-12 | 12,800 | 128,000 | 1,280,000 | 12,800,000 | 100.9 MB |
| `LFCLM.CLM_PAYMENT` | 보험금지급 | history | PAID_TS, 2019-01 to 2026-12 | 6,900 | 69,000 | 690,000 | 6,900,000 | 98.3 MB |
| `LFDIG.quote` | 보험료설계 | transaction |  | 6,200 | 62,000 | 620,000 | 6,200,000 | 91.5 MB |
| `LFPOL.ANNUITY_PMT` | 연금지급 | history | PAY_DT, 2024-01 to 2026-12 | 7,600 | 76,000 | 760,000 | 7,600,000 | 87.0 MB |
| `LFDIG.quote_benefit` | 보험료설계담보 | transaction |  | 13,000 | 130,000 | 1,300,000 | 13,000,000 | 84.3 MB |
| `LFCLM.CLM_ASMT` | 보험금심사 | transaction |  | 1,500 | 15,000 | 150,000 | 1,500,000 | 70.8 MB |
| `LFBIL.ONLINE_PAYMENT` | 온라인결제 | transaction |  | 3,100 | 31,000 | 310,000 | 3,100,000 | 69.8 MB |
| `LFCLM.CLM_DOC` | 청구서류 | transaction |  | 4,300 | 43,000 | 430,000 | 4,300,000 | 65.6 MB |
| `LFDIG.online_account` | 온라인회원 | master |  | 2,400 | 24,000 | 240,000 | 2,400,000 | 54.6 MB |
| `LFBIL.ARREARS_NOTICE` | 미납안내 | transaction |  | 5,200 | 52,000 | 520,000 | 5,200,000 | 45.0 MB |
| `LFPOL.POL_BONUS` | 계약배당 | history |  | 5,200 | 52,000 | 520,000 | 5,200,000 | 39.0 MB |
| `LFDIG.id_check` | 본인확인이력 | log |  | 3,600 | 36,000 | 360,000 | 3,600,000 | 37.1 MB |
| `LFRI.CESSION` | 출재 | master |  | 3,400 | 34,000 | 340,000 | 3,400,000 | 36.3 MB |
| `LFPTY.PTY_RELATION` | 고객관계 | master |  | 4,100 | 41,000 | 410,000 | 4,100,000 | 31.3 MB |
| `LFNB.APP_PARTY` | 청약관계자 | transaction |  | 3,800 | 38,000 | 380,000 | 3,800,000 | 30.9 MB |
| `LFNB.MED_EVIDENCE` | 심사자료 | transaction |  | 2,100 | 21,000 | 210,000 | 2,100,000 | 30.7 MB |
| `LFPOL.SURRENDER` | 해지·인출 | transaction |  | 1,650 | 16,500 | 165,000 | 1,650,000 | 24.3 MB |
| `LFPRD.PREM_RATE` | 보험료율 | fixed |  | 262,000 | 262,000 | 262,000 | 262,000 | 18.3 MB |
| `LFCLM.CLAIM` | 보험금청구 | transaction |  | 960 | 9,600 | 96,000 | 960,000 | 17.9 MB |
| `LFCOM.COMM_STMT` | 수수료명세서 | transaction |  | 1,420 | 14,200 | 142,000 | 1,420,000 | 15.7 MB |
| `LFPOL.POL_FUND` | 펀드배분 | master |  | 2,600 | 26,000 | 260,000 | 2,600,000 | 15.5 MB |
| `LFREF.BATCH_RUN` | 배치실행이력 | fixed |  | 31,000 | 31,000 | 31,000 | 31,000 | 15.3 MB |
| `LFCLM.CLM_BEN` | 청구담보 | transaction |  | 1,040 | 10,400 | 104,000 | 1,040,000 | 10.2 MB |
| `LFPOL.LOAN_TXN` | 대출거래 | history | TXN_TS, 2019-01 to 2026-12 | 740 | 7,400 | 74,000 | 740,000 | 8.3 MB |
| `LFPOL.POL_PENSION` | 연금계약정보 | master |  | 960 | 9,600 | 96,000 | 960,000 | 6.8 MB |
| `LFPRD.FUND_PRICE` | 펀드기준가 | fixed |  | 120,000 | 120,000 | 120,000 | 120,000 | 6.3 MB |
| `LFPOL.SCHEME_MEMBER` | 단체가입자 | master |  | 640 | 6,400 | 64,000 | 640,000 | 5.7 MB |
| `LFBIL.PREM_REFUND` | 보험료환급 | transaction |  | 380 | 3,800 | 38,000 | 380,000 | 3.8 MB |
| `LFCLM.CLM_INVESTIGATION` | 보험금조사 | transaction |  | 52 | 520 | 5,200 | 52,000 | 2.6 MB |
| `LFPOL.ANNUITY` | 연금지급계약 | master |  | 210 | 2,100 | 21,000 | 210,000 | 1.8 MB |
| `LFSVC.COMPLAINT` | 민원 | transaction |  | 94 | 940 | 9,400 | 94,000 | 1.3 MB |
| `LFPOL.REINSTATEMENT` | 부활 | transaction |  | 115 | 1,150 | 11,500 | 115,000 | 1.1 MB |
| `LFCLM.CLM_INCOME` | 소득보장 지급계획 | master |  | 140 | 1,400 | 14,000 | 140,000 | 947.9 KB |
| `LFPTY.ORG_PARTY` | 법인고객상세 | master |  | 98 | 980 | 9,800 | 98,000 | 842.2 KB |
| `LFREF.BUS_DAY` | 영업일 | fixed |  | 8,036 | 8,036 | 8,036 | 8,036 | 816.2 KB |
| `LFAGY.SALES_TARGET` | 영업목표 | transaction |  | 115 | 1,150 | 11,500 | 115,000 | 808.6 KB |
| `LFPRD.SV_FACTOR` | 해약환급금계수 | fixed |  | 14,000 | 14,000 | 14,000 | 14,000 | 802.1 KB |
| `LFPOL.POL_LOAN` | 약관대출 | master |  | 64 | 640 | 6,400 | 64,000 | 766.7 KB |
| `LFDIG.web_session` | 웹세션 | fixed |  | 3,000 | 3,000 | 3,000 | 3,000 | 519.5 KB |
| `LFPRD.RISK_RATE` | 위험률 | fixed |  | 9,200 | 9,200 | 9,200 | 9,200 | 503.1 KB |
| `LFAGY.AGENT` | 판매인 | master |  | 42 | 420 | 4,200 | 42,000 | 481.2 KB |
| `LFAGY.AGT_ASSIGN_HIST` | 판매인소속이력 | history |  | 69 | 690 | 6,900 | 69,000 | 449.2 KB |
| `LFAGY.INTERMEDIARY` | 중개기관 | master |  | 19 | 190 | 1,900 | 19,000 | 227.6 KB |
| `LFREF.STAFF_USER` | 시스템사용자 | master |  | 12 | 115 | 1,150 | 11,500 | 221.6 KB |
| `LFBIL.COLL_RUN` | 출금파일 | fixed |  | 1,480 | 1,480 | 1,480 | 1,480 | 200.4 KB |
| `LFAUD.DSR_REQUEST` | 정보주체 요청 | transaction |  | 23 | 230 | 2,300 | 23,000 | 188.7 KB |
| `LFREF.USER_CRED` | 사용자인증정보 | master |  | 12 | 115 | 1,150 | 11,500 | 170.7 KB |
| `LFDIG.faq` | 자주묻는질문 | fixed |  | 60 | 60 | 60 | 60 | 108.4 KB |
| `LFREF.CODE` | 공통코드 | fixed |  | 687 | 687 | 687 | 687 | 93.9 KB |
| `LFPRD.PROD_DOC` | 상품공시문서 | fixed |  | 380 | 380 | 380 | 380 | 70.3 KB |
| `LFDIG.notice` | 공지사항 | fixed |  | 40 | 40 | 40 | 40 | 68.2 KB |
| `LFACC.IFRS17_GROUP` | IFRS17 계약집합 | fixed |  | 790 | 790 | 790 | 790 | 62.7 KB |
| `LFCOM.COMM_SCALE` | 수수료율 | fixed |  | 760 | 760 | 760 | 760 | 53.4 KB |
| `LFNB.DISCL_QUESTION` | 고지질문 | fixed |  | 46 | 46 | 46 | 46 | 39.8 KB |
| `LFPRD.PROD_BEN` | 상품담보구성 | fixed |  | 420 | 420 | 420 | 420 | 34.5 KB |
| `LFPRD.UW_RULE` | 인수심사규칙 | fixed |  | 44 | 44 | 44 | 44 | 22.7 KB |
| `LFAGY.ORG_UNIT` | 영업조직 | fixed |  | 180 | 180 | 180 | 180 | 18.8 KB |
| `LFPRD.PRODUCT` | 보험상품 | fixed |  | 34 | 34 | 34 | 34 | 18.5 KB |
| `LFPRD.BENEFIT` | 담보 | fixed |  | 58 | 58 | 58 | 58 | 18.1 KB |
| `LFREF.CODE_GRP` | 코드그룹 | fixed |  | 138 | 138 | 138 | 138 | 17.4 KB |
| `LFPRD.PROD_VER` | 상품버전 | fixed |  | 96 | 96 | 96 | 96 | 9.8 KB |
| `LFDIG.product_listing` | 온라인상품전시 | fixed |  | 14 | 14 | 14 | 14 | 7.6 KB |
| `LFREF.BUS_PARM` | 업무파라미터 | fixed |  | 31 | 31 | 31 | 31 | 7.3 KB |
| `LFPRD.BONUS_RATE` | 배당률 | fixed |  | 120 | 120 | 120 | 120 | 6.6 KB |
| `LFACC.GL_ACCOUNT` | 계정과목 | fixed |  | 72 | 72 | 72 | 72 | 6.5 KB |
| `LFPRD.RISK_TABLE` | 위험률표 | fixed |  | 14 | 14 | 14 | 14 | 2.9 KB |
| `LFPRD.FUND` | 펀드 | fixed |  | 28 | 28 | 28 | 28 | 2.5 KB |
| `LFRI.TREATY` | 재보험특약 | fixed |  | 18 | 18 | 18 | 18 | 1.8 KB |
| `LFREF.COUNTY` | 카운티 | fixed |  | 26 | 26 | 26 | 26 | 1.5 KB |
| `LFRI.TREATY_SHARE` | 특약 참여비율 | fixed |  | 30 | 30 | 30 | 30 | 1.4 KB |
| `LFRI.REINSURER` | 재보험사 | fixed |  | 6 | 6 | 6 | 6 | 632 B |
