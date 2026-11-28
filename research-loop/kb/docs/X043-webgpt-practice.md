---
id: X043-webgpt-practice
question_id: X043
domain: semiconductor-processes
source: webgpt-practice
title: 웨이퍼·패키지 열변형 이력
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #20 — 열 이력을 반영한 변형 예측이 없으면 후공정의 이송·정렬 실패를 물리적으로 설명하기 어렵다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X043 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X043 현장 적용 보고서 — 웨이퍼·패키지 열사이클 휨의 계측, 물성 조달, 장비 인수 및 축약 모델 검증

조사 기준일: 2026-11-28. 대상: TAKT 전공정 박막/웨이퍼 및 후공정 다이 어태치, 몰딩, 경화, 캐리어 분리, 검사·이송에 걸친 열기계 상태 변화. 생산 레시피나 장비 모델명이 제공되지 않았으므로 실제 공장 승인값을 대신 정하지 않는다.

## 0. 기존 조사와 차별화 및 결론

기존 일반 조사 원문을 master에서 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X043/webgpt.md (blob 877d95c26227d26ad3ba6c1f811ceb0b6fc60d0b). 기존의 NASA CLT, Timoshenko, Stoney, Chen·Ozaki 등의 문헌 목록과 수치표를 재수록하지 않는다. 이번 보고서는 표준 발행기관, 산업체 발표, 공급사 사양과 상용 해석 문서로 연구 라이브러리의 실제 인수 조건을 추가한다. 수식은 이 조건과 연결되는 최소 핵심만 적는다.

표기: [표준] 발행 문서의 정의·범위 또는 명시 조건(법적 강제와 동일하지 않음), [현장 사례] 산업체가 보고한 개별 시험, [벤더] 제품의 공개 사양/대표값(독립 검증 아님), [조건부] 전이·식별·적용에 제약이 있는 주장, [제안] TAKT의 구현 및 승인 계약(사용자가 승인한 현행 규칙 아님), [계산] 공개 수치로부터 본 보고서가 계산한 결과. not found는 이번 조사에서 확보하지 못했다는 뜻이다. 시장 전체의 보급률을 보여 주는 자료는 not found.

**핵심 권고 [제안]: 계측 모드가 명시된 자유 적층판 + 온도 의존 고유변형률 + 소수 Maxwell 분기를 채택하되, 공정별 인수 기준을 별도 객체로 둔다.** SEMI의 웨이퍼 중심면 휨, JEITA/JEDEC의 패키지 접합면 휨, 장비의 실제 접촉 및 통과 한계는 서로 다른 문제이다. 세 가지를 단일 "warpage_limit_mm"로 통합하지 않는다. 모델의 해가 수학적으로 정상이어도 실제 관측량을 재현하거나 다음 장비를 통과하지 못하면 해당 용도의 승인 불가이다. 근거: https://store-us.semi.org/products/mf139000-semi-mf1390-test-method-for-measuring-bow-and-warp-on-silicon-wafers-by-automated-noncontact-scanning ; https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf ; https://doc.comsol.com/6.4/doc/com.comsol.help.sme/sme_ug_theory.06.029.html ; https://www.ers-gmbh.com/advanced-packaging/warpage-adjustment/wat .

### 0.1 제공된 시드의 검증

| 시드 | 검증 결과 및 이번 조사의 사용 |
|---|---|
| Pallavi Praful, Chris Bailey, Frontiers in Electronics 5 (2024 권호, 2025 공개), Warpage in wafer-level packaging: a review of causes, modelling, and mitigation strategies | 본문 접근. 표준과 산업 사례의 탐색 방향 확인. 종설의 일반 범위·경험칙을 본 보고서의 새로운 공급사 인증값으로 사용하지 않는다. https://www.frontiersin.org/journals/electronics/articles/10.3389/felec.2024.1515860/full |
| Meng-Kai Shih, Yu-Hao Liu, Calvin Lee, C. P. Hung (ASE와 대학 협업), Materials 16(12), 4291 (2023) | PMC 직접 접속은 CAPTCHA. 출판사 검색에 노출된 본문과 PubMed 서지 확인. 실온 패키지 형상 검증과 방열판 하중을 가한 보드 열사이클 신뢰성 시험의 목적 차이를 확인. 연속 자유 휨 데이터로 오인 금지. https://pmc.ncbi.nlm.nih.gov/articles/PMC10304058/ ; https://www.mdpi.com/1996-1944/16/12/4291 ; https://pubmed.ncbi.nlm.nih.gov/37374473/ |

## 1. 표준: 제품에 무엇을 측정하고 무엇을 합격시킬 것인가

### 1.1 규격 선택표

| 표준/발행기관·판 | 공개 확인한 범위 | TAKT 적용 | 원문/공식 URL |
|---|---|---|---|
| SEMI MF1390-0218 (2023 재승인), Silicon Materials & Process Control | 양면 비접촉 스캔, 중력·시험력 보정, 직경 50 mm 이상·두께 약 100 µm 이상, 자유 상태의 중심면 bow/warp | 전공정 및 박막 전후 계측 관측 연산자. 얇은 다이·접합면 높이에는 자동 전이 금지 | https://store-us.semi.org/products/mf139000-semi-mf1390-test-method-for-measuring-bow-and-warp-on-silicon-wafers-by-automated-noncontact-scanning |
| SEMI M1, M20, M59, MF1530 | MF1390이 각각 polished Si 사양, 좌표계, 용어, 두께·평탄도·두께 변동 관련 문서로 인용 | 적용 판을 계약에 고정; 두께와 좌표 별도 입력. M1 치수별 최신 허용 수치 및 각 전문 not found | 위 MF1390 공식 URL |
| JEDEC JESD22-B112C, 2023-11 | SMT 리플로우 온도 조건에서 IC 패키지 몸체의 형상 편차 측정 | 상온 검사만으로 전체 고온 휨을 대체 금지. 공식 JEDEC 웹 접근 차단, 공개 미리보기 및 유통사 범위만 확인, 전문 조항 not found | https://img.antpedia.com/standard/files/pdfs_ora/20231212/JEDEC%20JESD22-B112C-2023.pdf ; https://standards.globalspec.com/std/14647106/ ; https://avadocuments2026.com/preview/jedec-jesd22-b112c-2023.pdf |
| JEITA ED-7306 (2007-03), Technical Standardization Committee on Semiconductor Device Package | BGA/FBGA/FLGA의 측정 및 허용 휨. 스택형은 허용량 배분 전제가 성립하지 않아 범위 밖 | 접합 영역 ROI·부호·피치/볼 높이별 판정 구현. 일본어 정본 우선, 영어 공개판과 JSA 유효 상태 확인 | https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf ; https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JEITA+ED-7306&language=en |
| IPC-9641 (2013-06), Printed Board Coplanarity Subcommittee | 리플로우 중 인쇄회로기판 관심 영역 평탄도 지침; 실온 bare PCB bow/twist 검사와 별개 | 패키지와 PCB를 각각 모델링하고 같은 접합 위치에서 상대 높이 평가. 공개 범위/목차만, 최신 개정 여부 및 전문 not found | https://www.ipc.org/TOC/IPC-9641.pdf |
| JEDEC SPP-024, IPC-7095, IPC/JEDEC J-STD-020 | 계측 벤더의 관련 표준 목록에서 각각 BGA 리플로우 평탄도 요구, BGA 설계/조립, 수분·리플로우 분류 문서로 확인 | 발주 제품의 적용 판·피치별 기준을 별도 확보. SPP-024의 최신 전문 및 수치 not found | https://akrometrix.com/downloads/ |

[조건부] SEMI MF1390의 두께 하한은 계측법 적용성이지 제조 허용 두께나 로봇 파손 한계가 아니다. SEMI의 2015 문서 5893 초안은 MF657의 뒷면 기준과 MF1390의 중심면 기준 차이를 설명하지만 채택 표준으로 인용하면 안 된다. https://downloads.semi.org/web/wstdsbal.nsf/de4d7939711aeedf8825753e0078317f/2e9c9b25d56f36a588257edf007f4c4a/%24FILE/5893.pdf . VDA, VDI, SAE의 본 문제에 직접 대응하는 웨이퍼/패키지 고온 휨 지배식·보편 합격 규격 not found. 번호를 추정하여 등록하지 않는다.

### 1.2 표준에서 실제로 관측할 양: 계측 어댑터

[제안/정의] 위·아래 면을 동일 좌표계에 변환한 높이 z_top(x,y), z_bottom(x,y) [m]에서 중심면 m=(z_top+z_bottom)/2, 두께 h=z_top-z_bottom [m]를 계산한다. 선택한 ROI의 기준면 P(x,y)=a+bx+cy를 제거한 중심면 높이 u=m-P에서 내부 지표 W=max(u)-min(u) [m] 및 중앙부의 부호 있는 bow를 만든다. 양면 동시 스캔과 구속 보정을 별도 수행해야 MF1390에 근접한다. 실제 MF1390의 세부 기준면 알고리즘은 구매 전문으로 확인해야 하며, 위 구현을 표준 적합 인증이라고 부르지 않는다. https://store-us.semi.org/products/mf139000-semi-mf1390-test-method-for-measuring-bow-and-warp-on-silicon-wafers-by-automated-noncontact-scanning .

[표준] JEITA ED-7306 §3에서는 단자 위치에 맞춰 ROI를 지정한다. standoff 0.1 mm 초과인 BGA 등은 가장 바깥 볼 중심선의 영역, 그 이하인 FLGA 등은 가장자리 여백을 제외한 기판면(권고 여백 0.2 mm). 기준면은 최소제곱, 부호는 대각선 편차에서 구한다. https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf .

[유도/구현] JEITA 표현을 엔진에 매핑할 식:

$$
P=\arg\min_{a,b,c}\sum_{j\in ROI}(z_j-a-bx_j-cy_j)^2,\quad u_j=z_j-P(x_j,y_j)
$$
$$
s_J=\operatorname{sgn}(AB_{\max}+AB_{\min}+CD_{\max}+CD_{\min}),\quad W_J=s_J(\max_j u_j-\min_j u_j).
$$

대각선 AB, CD의 최대·최소 편차는 각각 해당 대각선 양 끝점을 연결한 기준선 대비 높이 [m]이며, u의 전체 ROI 극값과 다른 계산이다. JEITA의 위쪽이 볼록한 패키지 방향을 양(+)으로 맞춘다. 부호 합이 불확실하거나 0일 때에는 unsigned PV를 보존하고 sign ambiguous로 표시한다. 0을 곱해 비평탄한 시편의 휨을 0으로 만들지 않는다. 출처 §3.2–3.5 https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf .

[현장 사례] 계측 공급사 Neil Hubble, Charly Olson (Akrometrix, IPC APEX EXPO 2018)은 3S Warpage(형상이 전이 상태인지 구별하는 부호 판정)를 사용했다. 논문 Eq.1–2는 2차 곡면의 x²,y² 계수를 사용하고 신호강도 25% 경계를 둔다. 이는 공급사 사례의 방법이지 JEITA 대각선 방식과 같은 지표가 아니다. 원시 형상에서 saddle/twist를 검출하면 스칼라 부호만으로 인수하지 않는다. https://akrometrix.com/wp-content/uploads/2018/10/Effects-of-Temperature-Uniformity-on-Package-Warpage-External.pdf .

### 1.3 실무용 최소 인수 수치: 접합 품질과 취급을 분리

JEITA의 표 1에서 선택한 예시를 µm 단위로 변환했다. [표준/조건부] 실제 적용 시 정본 전체, 패키지 종류, 볼 피치와 높이의 조합 및 고객 승인 규격을 확인한다. 출처: https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf §6 Table 1–2 (PDF 원 표 이미지 확인).

| 형식 | pitch [mm] | ball height 또는 용융 paste 두께 [µm] | 허용 휨 절댓값 [µm] |
|---|---:|---:|---:|
| BGA/FBGA | 0.4 | 200 | 100 |
| BGA/FBGA | 0.5 | 250 | 110 |
| BGA/FBGA | 0.8 | 350 또는 400 | 170 |
| BGA/FBGA | 1.0 | 500 | 220 |
| BGA/FBGA | 1.27 | 600 | 250 |
| FLGA | 0.5 | 100 | 100 |
| FLGA | 0.8 | 130 | 130 |

[표준의 근거/조건부] JEITA 해설의 BGA 배분은 평판 가정하의 접합 불량이 없는 높이차 중 80%를 패키지, 나머지 20%를 PCB·페이스트 변동에 배정한 것이다. FLGA의 접근은 다르며 스택형 PoP에 BGA 배분을 이전하지 않는다. 따라서 수율, 허용 높이차, 로봇 통과 간격을 각각 다른 제한으로 관리한다. https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf .

[제안] 같은 보드 좌표로 변환한 패키지 접합면 높이 w_p 및 보드 land 높이 w_b와 조립 위치 변환 R(강체 변환)을 사용하여 각 단자 j의 간격 g_j(t)=z_p,j(R,t)-z_b,j(t) [m]를 계산한다. g_span=max_j g_j-min_j g_j [m]. 실제 접합의 허용 [g_min,j,g_max,j]는 솔더량, 용융 상태, 하중 등 검증된 조립 조건이 있어야 한다. 휨 수치만으로 opens/bridges를 확정하지 말 것. 근거: https://www.ipc.org/TOC/IPC-9641.pdf ; https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf . TAKT 패키지별 joint gap 한계와 실측 joint 형상 not found.

## 2. 공정 직전 계측과 공급사 장비의 실제 범위

### 2.1 공정 이력 제출물

[제안] 각 공정 전후에 다음 계측을 요청한다. 물성 근거와 계측 레시피를 연결할 뿐, 모든 생산 웨이퍼에서 열사이클을 반복 측정할 것을 요구하는 것은 아니다.

| 시점 | 직전 필요한 데이터 | 직후 측정·보존 | 실무 근거 |
|---|---|---|---|
| 박막 증착/레지스트 코팅/베이크 | 웨이퍼 ID, 앞뒤 방향, 결정 방향, substrate 두께 지도, 증착 전 곡률, 실제 온도, 이전 film stress 이력 | 막 두께 및 곡률 변화량; 독립 쿠폰에서 응력–온도; 노광/척 구속 상태 별도 | https://www.nist.gov/laboratories/tools-instruments/nanofab-tool-toho-technology-flx-2320-stress-measurement-tool ; https://tohotechnology.com/products/flx-series/ |
| 그라인딩·다이싱 | 자유 높이 지도, 남길 층/제거 두께, 테이프와 캐리어 자세 | 제거 뒤 형상 및 지지 해제 뒤 곡률; 파손·이송 실패 기록 | https://www.sentronics-metrology.com/products/automation/ ; https://store-us.semi.org/products/mf139000-semi-mf1390-test-method-for-measuring-bow-and-warp-on-silicon-wafers-by-automated-noncontact-scanning |
| 다이 어태치/언더필 | die/substrate 치수, adhesive lot·유효기간, 실제 bondline thickness, 접합 온도·시간·경화 이력 | 공정별 변화량, 경화도, 휨 및 잔류량, 접착층 상태 | https://next.henkel-adhesives.com/ca/en/products/compounds-for-electronics/central-pdp.html/loctite-eccobond-fp4526/SAP_IB-68798.html ; https://store.astm.org/e2160-23.html |
| 몰딩/PMC | EMC grade/lot, die 배열 및 mold cap, 온도 구배, 몰드/압력·지지·해제, 수분 이력 | in-mold 및 자유 상태 구분, DMA/TMA/DSC 쿠폰, release 전후 높이 | https://www.microsi.com/applications-solutions/5g-automotive/molding-compounds/ ; https://akrometrix.com/wp-content/uploads/2016/02/FEA-Tuning-with-Shadow-Moire-Data.pdf |
| 캐리어 분리/휨 조정 | 접착층, carrier 두께/재질, 현재 자유 또는 고정 형상 | 해제 후 형상, 열조정 시간–온도, 다음 장비용 인수 상태 | https://www.ers-gmbh.com/advanced-packaging/warpage-adjustment/wat ; https://www.semi.org/sites/semi.org/files/2024-10/Brewer-SEMI.pdf |
| 리플로우/검사/핸들링 | 접합면 또는 중심면 명시, lot·열사이클 횟수, sample actual T, 장비 접촉점 | 전체 열이력 및 잔류 곡률, gap, 취급 결과 | https://akrometrix.com/axp-3/ ; https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf ; https://www.wafer-handling.com/aligner.html |

무응력 온도 T_sf는 온도계로 직접 측정하는 값이 아니다. [제안] lot별 경화·겔화·증착·접합 활성화 정보와 자유 쿠폰을 통해 참조 형상/초기 응력 추정 범위를 설정한다. 평탄 온도 T_flat(관측 곡률 0), 공급사 경화 조건 T_cure, 기준 시험 온도 T_ref, 해석 응력 기준 T_sf를 별개 필드로 관리한다. 한 시점의 곡률로 층별 응력을 유일하게 역산하지 못한다는 것은 힘·모멘트 적분에서 정보가 손실되는 수학적 결과이다(§4). Cookson 사례의 몰딩온도 무휨 가정 및 경화수축에 의한 보정은 https://akrometrix.com/wp-content/uploads/2016/02/FEA-Tuning-with-Shadow-Moire-Data.pdf 에 제시된다. 실제 TAKT lot의 T_sf·초기 응력·격자 방향·경화도 not found.

### 2.2 구매 가능한 계측기: 분해능과 정확도를 혼동하지 말 것

| 공급사/기관 | 공개 사양 | 적용상 주의 | 출처 |
|---|---|---|---|
| Toho FLX-2320-S | 최대 200 mm scan, 실온~500°C(옵션 −65°C), 막응력 1–4,000 MPa, 반복성 1.3 MPa, 반경 2 m~33 km, 정확도 표기 2.5% 또는 1 MPa 중 큰 값 미만 | 막응력 범위는 725 µm 기판, 10,000 Å(1 µm) 막의 조건. 모든 막두께에서 동일한 응력 정밀도가 아니다 | https://tohotechnology.com/industries/metrology/flx-series/ |
| NIST NanoFab FLX-2320 | 75/100/150/200 mm wafer, 최대 1 mm 기판두께, scan 6 s, 반복성 및 분해능 각각 1 MPa, 실온~500°C | 기관의 실제 장비 사양, Toho 다른 모델 사양과 동일하다고 가정하지 않음 | https://www.nist.gov/laboratories/tools-instruments/nanofab-tool-toho-technology-flx-2320-stress-measurement-tool |
| Toho FLX-3300-T | 200–300 mm, 실온~500°C, 옵션 −65°C, 응력 1–3,500 MPa | 기판/막 두께 교정 및 온도 조건별 MSA 필요 | https://tohotechnology.com/products/flx-series/ |
| Akrometrix TherMoiré AXP 3 | 최대 sample 400×400 mm, 170만 변위점 취득 2 s 미만, 양쪽 IR heater, DIC 옵션 | FOV, 샘플 크기, grating 및 광학 설정 별도 확인. 2024 브로슈어와 웹의 크기 표기가 달라 해당 장비 리비전 확인. 픽셀 수나 측정 시간은 온도 안정화 시간·절대 정확도 아님 | https://akrometrix.com/axp-3/ |
| Akrometrix sub-room 모듈 | 최저 −55°C, 신뢰성 열사이클 모사, 업체가 200×200 mm viewing field 및 CRE6 대비 reflow 가열/균일성 한계를 명시 | 상온 하부 시험과 고온 리플로우 모드 동일 취급 금지 | https://akrometrix.com/modules/ |

[계산] FLX의 반경 사양을 곡률 절댓값으로 변환하면 1/33000≈3.03×10^-5 m^-1에서 1/2=0.5 m^-1이다. 이는 곡률 측정 범위이며 최소 검출 곡률 정확도가 아니다. 위 Toho 출처에서 유도. 스캔 소요보다 짧은 이벤트에 대해서는 측정 시간과 실제 열이력을 함께 기록한다. 동일 ROI를 여러 번 측정해 repeatability와 재장착 효과를 분리하는 MSA(측정 시스템 분석)는 [제안]이다.

### 2.3 표준 시험 프로파일과 양산 프로파일

JEITA ED-7306 §4–5의 운영 조건 중 이번 모델 검증에 직접 필요한 항목은 다음과 같다. [표준] 조건당 시편 최소 3개, 전처리 후 권고 5시간 이내, 재측정 목적의 반복 열사이클은 재현성 확인 없이는 금지. 측정은 기판면에서 수행하고, 볼 제거 시 추가 리플로우로 이력을 바꾸지 않도록 한다. 실온→용융점→peak→응고점→냉각 후 실온의 순서를 확보하며 SAC305의 표준 참고온도 220°C, 제품별 peak는 공급사 권고에 따른다. 장비 조정 시 몰드면과 기판면 온도차를 되도록 10°C 미만으로 관리한다. 출처(§4, §5.2, Fig.6): https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf .

[조건부] 계측 시 온도 유지, overshoot 방지 등을 우선할 수 있어 실제 생산 레시피를 그대로 복제하지 않는 표준 시험과 실제 생산 예측을 분리해야 한다. Hubble·Olson의 실험에서는 온도 균일성 변화와 함께 ramp/hold도 달라지며, 서로 다른 두 PBGA에서 반대 방향의 변화가 관측되었다. 원인 전부를 단일 ΔT로 귀속할 수 없다. https://akrometrix.com/wp-content/uploads/2018/10/Effects-of-Temperature-Uniformity-on-Package-Warpage-External.pdf .

[제안] library에 qualification_profile과 production_profile을 별개 저장. 실제 표면 온도 T_top(t), T_bottom(t), 측정 시각 t, 온도센서 위치와 부착법, heating/cooling/hold branch, 열사이클 횟수를 필수화한다. 단일 oven setpoint만 있는 실험은 시간 완화 계수 검증용으로 승격하지 않는다. 위 두 표준 및 사례를 근거로 한 TAKT 계약이다.

## 3. 독립 물성: 표준 시험으로 구매·계측할 항목

### 3.1 재료실험과 계수 등록

| 표준 (ASTM 공식 공개 설명에서 확인) | 관측값 및 실제 범위 | 모델 입력/제약 | URL |
|---|---|---|---|
| ASTM E831-25, TMA | 선팽창계수, −120~900°C의 시험법 범위; 권고 하한 5 µm/(m·°C), 더 작은 CTE는 정확도·정밀도 저하 | α(T), 경화 상태·방향·probe force·온도 범위 기록. 저팽창 Si/유리의 별도 측정법 또는 교정 필요 | https://store.astm.org/standards/e831 |
| ASTM E1640-23, DMA Tg | 탄성률 0.5 MPa~100 GPa의 시험 적용 범위; 저장탄성률 변화에 기반한 Tg 지정, 방법별 차이 존재 | Tg_method, frequency, ramp, specimen, E'(T) 및 loss 자료 연결 | https://store.astm.org/standards/e1640 |
| ASTM D4065-20, DMA 물성 보고 | 주파수 0.01~1000 Hz, −140°C~연화 영역 중심, E'·E''의 온도·주파수 의존 관측 | Prony 분기와 이동인자의 적합 입력. 범위 전체에서 특정 EMC가 선형 점탄성이라는 보증 아님 | https://store.astm.org/d4065-20.html |
| ASTM E2160-23, DSC 반응열 | 25~600°C 시험법 범위, 열경화 재료의 반응열 및 진행도 평가 | cure fraction, 잔류 발열량. onset만으로 공정 온도 정하지 않음 | https://store.astm.org/e2160-23.html |

[제안/정의] 동일 시편 조건의 TMA 길이 변화 L(T) [m]와 최초 길이 L0 [m]에서 구간 평균 CTE를 α_bar=(L(T2)-L(T1))/(L0(T2-T1)) [K^-1]로 계산한다. 열변형률 기준 L0가 같은 데이터에서 미분하면 α(T)=(1/L0)dL/dT. 진정한 순간 CTE (1/L)dL/dT와는 작은 변형률 범위에서 근사적으로 같다. CTE 데이터의 ppm/°C는 10^-6 K^-1. E831 시험법 하한보다 작은 값을 자동 삭제하지 말고 시험법 불확도를 추가한다. 근거 https://store.astm.org/standards/e831 .

[제안/정의] DSC로 완전 미경화 동일 batch의 총 반응열 ΔH_tot와 시편 잔류 반응열 ΔH_rem [J/g, 같은 질량 분모]를 얻으면 단일 발열 반응·동일 완전경화 기준에서 q=1-ΔH_rem/ΔH_tot [0–1]. 다중 반응 또는 baseline·열분해가 얽히면 모델의 단순 q 해석 보류. 이 계산은 E2160 공개 설명의 진행도 개념에 대한 구현 제안이다. https://store.astm.org/e2160-23.html . q(t)와 실제 수축 ε_cure(q)의 독립 상관은 별도 측정 필요; 아래 공개 벤더 TDS에서 경화수축 전체 곡선 not found.

[제안] 탄성률 데이터 타입을 명시한다: tensile Young E, flexural modulus, DMA storage E', shear G', relaxation G(t) 등. GPa로 단위를 통일하는 것과 서로 다른 물성의 의미를 통일하는 것은 별개다. ASTM D4065와 E1640을 근거로 시편 형상, 모드, 주파수·온도·변형률 진폭, 전처리, lot, 방향, 불확도, 시험소, source URL, revision을 저장한다. 공개 공급사 일반값은 prior; 독립 시험 원수치 및 시험보고서는 measured; FEA나 곡률에서 역추정한 수치는 inverse로 분류한다. https://store.astm.org/d4065-20.html ; https://store.astm.org/standards/e1640 .

### 3.2 실제 판매 재료의 물성: grade에 따른 차이

아래 수치는 모두 [벤더] 대표값이다. 공개 페이지의 작성연도 및 시험 세부 조건은 명시되지 않은 경우 not found(확인일 2026-11-28). 25°C 저장탄성률 표기와 굽힘탄성률은 다른 측정량이다.

| 제품/업체 | Tg [°C] | α1/α2 [ppm/K] | 탄성률 [GPa] 및 유형 | 명시 경화·비고 | 원문 |
|---|---:|---:|---|---|---|
| Shin-Etsu MicroSi KMC-184 EMC | 165 | 16/74 | 11.278 flexural | gel time 18 s; 조건 not found | https://www.microsi.com/applications-solutions/5g-automotive/molding-compounds/ |
| KMC-260 EMC | 170 | 9/35 | 24.026 flexural | gel time 16 s; 조건 not found | https://www.microsi.com/applications-solutions/5g-automotive/molding-compounds/ |
| KMC-289 EMC | 140 | 11/45 | 23.536 flexural | gel time 16 s; 조건 not found | https://www.microsi.com/applications-solutions/kmc-289/ |
| Henkel LOCTITE ECCOBOND UF 8830S | 118 | 25/100 | 11.5 DMA E' at 25°C | 제품의 260°C 리플로우 안정성 주장; τ, 주파수 not found | https://next.henkel-adhesives.com/us/en/products/compounds-for-electronics/central-pdp.html/loctite-eccobond-uf-8830s/SAP_IB-108897.html |
| Henkel UF 3812 | 131 | 48/175 | 3.004 DMA E' at 25°C | 130°C, 10 min | https://next.henkel-adhesives.com/us/en/products/compounds-for-electronics/central-pdp.html/loctite-eccobond-uf-3812/114388IB.html |
| Henkel FP4526 | 133 | 33/101 | 8.5 flexural | 165°C, 15 min | https://next.henkel-adhesives.com/ca/en/products/compounds-for-electronics/central-pdp.html/loctite-eccobond-fp4526/SAP_IB-68798.html |
| LINQSOL EMC-9070/SF/P, Krayden 유통사 공개값 | 모두 126 | 각각 8/30, 13/45, 11/39 (TMA) | 각각 26/21/23 flexural at 25°C | 175°C gel 35/40/24 s, mold shrinkage 각각 <0.2/<0.3/<0.3% (시험 정의 not found) | https://www.krayden.com/products/linqsol-emc-9070 |

[계산] KMC 세 grade에서 α2/α1은 각각 4.63, 3.89, 4.09이다. 이는 위 명목 CTE의 비로서 열변형률이나 warpage 자체가 4배라는 뜻이 아니다. 각 등급 E·α·Tg의 결합이 중요하다. 동일 Henkel E1216M의 공개 의료용 자료와 현재 제품 페이지는 Tg를 각각 125°C 및 115°C로 기재한다. 출처 https://dm.henkel-dam.com/is/content/henkel/lt-5892-brochure-materials-medical-electronics ; https://next.henkel-adhesives.com/us/en/products/compounds-for-electronics/central-pdp.html/loctite-eccobond-e-1216m/BP000000404827.html . 차이의 원인(측정법, 제품 변경, 자료 리비전) not found. 공급사에 확인하기 전 서로 다른 자료의 E/α/Tg를 조합하지 않는다.

[조건부] 온도 의존 CTE의 두 구간은 구간 평균 또는 대표값일 수 있으며 α(T)의 전이 형상, E∞·E0, Poisson ν(T), 전체 Prony τ와 강성 분율, WLF 계수, gel conversion 및 경화수축 부호/측정 기준, 실제 lot 허용 공차 및 고온 반복시험에서의 변화는 위 제품별 공개 페이지에서 not found. 이를 가지고 즉시 생산용 점탄성 모델을 인증할 수 없다. 해당 제품의 독립 원시 DMA/TMA/DSC 자료 및 쿠폰 시험을 확보한다. 모델 입력에 TDS의 추천 cure 온도를 곧바로 무응력 온도로 사용하지 않는다.

### 3.3 레시피 예시의 열변형률 계산 — 독립 재료 검증이 아님

[계산/가정] UF 3812의 명목 α1=48, α2=175 ppm/K, Tg=131°C를 상수 구간값으로 간주하고 25→250°C를 가정한다(250°C는 예시 온도이지 해당 재료의 공급사 승인 공정이 아님). 같은 초기 길이를 기준으로:

$$
\Delta\epsilon^{th}=48\times10^{-6}(131-25)+175\times10^{-6}(250-131)=0.025913.
$$

약 2.5913%의 자유 선팽창을 산출한다. 25°C의 α1만 사용한 단순 선형식은 0.0108(1.08%)으로 차이는 0.015113이다. 구간값 외삽이 포함된 산술 예시이며 실제 자유 변형 측정 결과, 접착층 응력, 패키지 휨 또는 허용 온도라고 해석할 수 없다. E(T)·q·τ·기하 및 온도 창을 추가해야 한다. 입력 출처 https://next.henkel-adhesives.com/us/en/products/compounds-for-electronics/central-pdp.html/loctite-eccobond-uf-3812/114388IB.html . 정량 예측에서 Tg 양쪽 단일값 사용을 금지할 근거는 Cookson의 전이구간 비교(§6)에도 있다.

## 4. 최소 계산 모델과 상용 해석기 사이의 계약

### 4.1 지배식의 실무 입력 의미

기존 일반 조사의 전체 유도를 반복하지 않고 상용 해석기가 요구하는 데이터와 대응시킨다. [확립/유도] 완전 접착, 작은 기울기, 평면응력인 적층판, 기준면 변형률 ε0와 곡률 κ, 층별 고유변형률 ε_i* 및 강성 Q_i를 사용한다. 정의/평형의 출처는 기존 보고서의 CLT 절 및 상용 layered shell 예제와 일치하는 형태다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X043/webgpt.md ; https://www.comsol.com/model/thermal-expansion-of-a-laminated-composite-shell-67281 .

$$
e_i=\epsilon_0+z\kappa-\epsilon_i^*,\quad
d\epsilon_i^*=\alpha_i(T_i,q_i)dT_i+d\epsilon_i^{cure}+d\epsilon_i^{birth}+d\epsilon_i^{other},
$$
$$
\sigma_i=Q_i e_i,\quad N=\sum_i\int_{z_{i-1}}^{z_i}\sigma_i dz,\quad M=\sum_i\int_{z_{i-1}}^{z_i}z\sigma_i dz.
$$

ε0,e,ε*는 무차원 3벡터(εx,εy,γxy), z [m], κ [m^-1], σ [Pa], Q [Pa], α [K^-1], q [1], N [N/m], M [N] 단위 폭 기준. z는 위층 방향, κ=-w,xx 등 기존 보고서의 규약 유지. 자유판은 N=M=0. 외력/모멘트는 지지 모델에서 별도 부여.

$$
\begin{bmatrix} A&B\\B&D\end{bmatrix}
\begin{bmatrix}\epsilon_0\\\kappa\end{bmatrix}
=\begin{bmatrix}N_{ext}+N^*\\M_{ext}+M^*\end{bmatrix},
\quad (A,B,D)=\sum_i\int Q_i(1,z,z^2)dz
$$
$$
(N^*,M^*)=\sum_i\int Q_i\epsilon_i^*(1,z)dz,\quad
\kappa=(D-BA^{-1}B)^{-1}[M_{ext}+M^*-BA^{-1}(N_{ext}+N^*)].
$$

A [N/m], B [N], D [N·m]. 온도 구배를 허용하려면 T_i(z,t)와 물성을 적분점별로 준다. 무응력 기준은 접합 활성 시점의 자연 길이/형상 또는 초기 고유변형률로 설정한다. ε_birth와 T_sf의 동일 효과 중복 금지. 위 식은 균일 자유판에 대한 모델 구현 식이며 SEMI 또는 JEITA가 이 지배식을 의무화했다는 주장이 아니다. 출처 https://www.comsol.com/model/thermal-expansion-of-a-laminated-composite-shell-67281 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X043/webgpt.md .

[제안] 초기 곡률만 맞는 수많은 ε_i* 분포가 존재하므로 독립 시험으로 층별 열팽창, 완화, 접착 활성 이력을 구속한다. 기판 가열→정지→냉각→지지 해제 시 같은 T에 복귀하더라도 모든 내부상태를 유지한다.

### 4.2 점탄성: 데이터와 상용 솔버의 정의가 같은지 확인

COMSOL 6.4의 Linear Viscoelasticity 이론 문서와 ANSYS Mechanical APDL v251 재료 적합 문서에서 직접 확인한 [벤더] 모델: generalized Maxwell/Prony, 시간-온도 이동, 실험자료에서 분기계수 적합. ANSYS는 전단/체적 Prony를 구별하고 온도별 표 또는 shift function을 지원한다. COMSOL은 관심 주파수 범위에 따른 분기 축약과 별도 내부변수도 설명한다. https://doc.comsol.com/6.4/doc/com.comsol.help.sme/sme_ug_theory.06.029.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/ans_mat/selectmatmodel.html .

[확립/모델 정의] 전단 완화함수, reduced time:

$$
G(\xi)=G_\infty+\sum_{m=1}^{p}G_m e^{-\xi/\tau_m},\qquad
\xi=\int_0^t du/a_T(T(u)),\quad
G_0=G_\infty+\sum_mG_m.
$$

G [Pa], τ_m [s], ξ [s], p 분기수, a_T [1]. 순간강성 G0와 장기강성 G∞를 구분. 무차원 분기 g_m=G_m/G0, 0≤Σg_m≤1, τ_m>0. η_m=G_mτ_m [Pa·s]는 Maxwell 요소의 등가 점도이지 액상 수지의 도포 점도와 동일하지 않다. 공급사 해석 입력 정의와 변환을 확인한다. 근거 https://doc.comsol.com/6.4/doc/com.comsol.help.sme/sme_ug_theory.06.029.html .

$$
G'(\omega)=G_\infty+\sum G_m\frac{\omega^2\tau_m^2}{1+\omega^2\tau_m^2},\qquad
G''(\omega)=\sum G_m\frac{\omega\tau_m}{1+\omega^2\tau_m^2}.
$$

ω=2πf [rad/s], f [Hz]. 위 관계로 쿠폰 주파수 자료를 적합. E'만 있는 경우 동일 E/G 분기 비율을 가정하려면 일정 ν 등 조건을 검증한다. 실제 재료의 전단·체적 완화가 다르면 3D 점탄성의 평면응력 일관 축약을 사용한다. 출처 위 COMSOL 및 ANSYS 문서.

$$
\log_{10} a_T=-C_1(T-T_{ref})/(C_2+T-T_{ref}).
$$

C1 [1], C2 [K], T_ref [K]. COMSOL은 Tg 기준 많은 고분자에 대한 근사로 C1=17.4, C2=51.6 K를 소개하나 재료별 실험으로 맞춰야 하며 T<T_ref−C2에서 유효하지 않다. 이를 EMC나 UF의 보편 초기값으로 인증 금지. 곡선 이동이 성립하지 않는 cure 진행 중에는 온도/경화별 별도 구성법이 필요하다. 출처 위 COMSOL 문서.

[제안/증분] 고정 경화상태·일정 분기강성으로 근사한 적분점에서

$$
s_m^{n+1}=r_m s_m^n+b_m Q_m(e^{n+1}-e^n),\quad
r_m=e^{-x_m},\ b_m=(1-r_m)/x_m,\ x_m=\Delta\xi/\tau_m.
$$

s_m [Pa], Q_m [Pa]. x_m→0에서 b_m→1. 증분 응력의 Q_alg=Q∞+Σb_mQ_m를 ABD에 대입하고 과거 분기 응력을 잔류 힘·모멘트 항에 넣는다. 과거 e,s_m, 온도, q, 층 형상·활성시간을 snapshot한다. 해당 업데이트는 기존 일반 조사의 축약식이며 상용 제품 자체의 내부 구현과 동일하다는 주장이 아니다. 새 층 생성/제거 및 q 변화 시 자연형상과 내부응력의 보존/변환을 검증한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X043/webgpt.md ; https://doc.comsol.com/6.4/doc/com.comsol.help.sme/sme_ug_theory.06.029.html .

### 4.3 축약 후보 선택

| 후보 [제안] | 허용되는 상황 | 탈락/승격 |
|---|---|---|
| M0 탄성 ABD, α(T) | 공정 사이 고정 적층·가역적 휨 | 히스테리시스·잔류 부호 실패 시 M1 |
| M1 시간의존 ABD, 실측 Prony의 축약 | 고정 경화 재료, 쿠폰 마스터커브의 적용 시간·온도 안 | 온도–시간 이동 실패, first-cycle 물성 변화 시 M2 |
| M2 경화·형성·해제 이력 및 점탄성 | molding/UF/cure, 상태 변수 및 독립 수축 측정 보유 | 독립 물성 부족이면 연구 시나리오, 승인 보류 |
| 구역화 ABD 또는 layered shell | 패턴 die, 비균일 온도, 국소 곡률·saddle | 실제 접촉·큰 변형·박리·솔더 소성에 shell/3D FE 검증 |

근거 상용 기능과 사례: https://doc.comsol.com/6.4/doc/com.comsol.help.sme/sme_ug_theory.06.029.html ; https://www.comsol.com/model/thermal-expansion-of-a-laminated-composite-shell-67281 ; https://www.comsol.com/model/thermal-warpage-of-pcb-152001 ; https://akrometrix.com/wp-content/uploads/2016/02/FEA-Tuning-with-Shadow-Moire-Data.pdf . 분기 수와 model selection 임계는 문헌의 보편 상수가 아니다. 관심 공정 시간과 오차 예산으로 축약한다. 독립적으로 통과한 TAKT의 분기 수 not found.

## 5. 실제 이송 장비·휨 교정 장비의 운영 한계

### 5.1 벤더별 사양: 현장에서 하나의 휨 허용값이 성립하지 않는 이유

| 장비 [벤더] | 명시 wafer/조건 | 공급사 명시 휨 값 | 해석/제한 | URL |
|---|---|---|---|---|
| wafer-handling.com VG-200/300 | backside vacuum grip | ≤0.5 mm | 일반 vacuum 방식 예시 | https://www.wafer-handling.com/aligner.html |
| VGE-200/300 | exclusion zone contact, vacuum spinning | ≤0.25 mm | 같은 업체의 접촉방식 차이 | https://www.wafer-handling.com/aligner.html |
| CVP-200/300 | edge grip centering, vacuum spinning | <2 mm | 다른 기구적 경계 | https://www.wafer-handling.com/aligner.html |
| HYB-200/300 또는 EGP-200/300 | 고휨 대응 정렬 | <8 mm | 공급사 사양, 임의 형상·두께의 보증 아님 | https://www.wafer-handling.com/aligner.html |
| ERS WAT200/300/330 (자동 warpage adjust tool) | FOWLP 200 또는 300/330 mm; station별 −10~260°C | 최대 입력 ±7 mm; 대표 출력 <500 µm | 열적 형상 조정 공정이 별도 존재. 입력 허용과 출력 대표값, 보증 상한은 서로 다름 | https://www.ers-gmbh.com/advanced-packaging/warpage-adjustment/wat |

[조건부] wafer-handling.com과 ERS의 공개 페이지에서 공통 ROI·기준면·부호·wafer 두께·자세별 한계 정의 및 독립 공정 능력 자료는 not found. 숫자를 직접 비교해 장비 성능 순위를 단정하지 않는다. 특히 ±7 mm를 PV 14 mm로 자동 변환하지 않는다. Sentronics는 얇은/테이프/접합 웨이퍼 및 high-warpage 응용에 edge clamp 등 다른 핸들링 구성을 설명한다. https://www.sentronics-metrology.com/products/automation/ . Brewer Science의 SEMI EMG 발표(2024-10-16)는 재구성 웨이퍼 handling의 휨 제어와 접착을 구분한다. https://www.semi.org/sites/semi.org/files/2024-10/Brewer-SEMI.pdf . 문서 PDF 그림의 텍스트 발췌로 확인, 상세 정량 시험은 not found.

### 5.2 운영 계약 [제안]

장비 명세를 equipment_acceptance_profile로 등록한다. 필드: equipment_id, model/revision, part class, allowed diameter/thickness, measurement definition, ROI, support/pose, temperature, warp_bound, contact/seal condition, actual clearance map, uncertainty, approval owner, source_url. 설비 모델마다 별도 기준; 출처의 불명확한 정의는 unknown. 기준값 없는 경우 unknown을 pass로 해석하지 않는다.

장비 이송 경로 s에서 signed distance d(x,y,s,t) [m]를 계산하여

$$
d_{\min}=\min_{(x,y),s,t}d(x,y,s,t),\qquad
d_{\min}^{L}=\widehat d_{\min}-U_{\rm geometry}-U_{\rm pose}-U_{\rm model}.
$$

U들은 각각 동일 단위의 보수적 오차 한계이며 독립 정규분포의 표준편차 합이라는 뜻이 아니다. g_req [m]가 실제 승인 요구 간격일 때 d_min^L≥g_req이면 기하학적 간격 gate만 통과. vacuum seal, chuck flattening force, 접촉응력·파손, 가속·진동, 로봇 위치 오류는 별도 조건. 장비 허용 휨과 실제 최소 간격을 모두 충족해야 한다. 위 수식은 [제안]이며 벤더가 제공한 내부 충돌 알고리즘 아님. 장비 적용 근거 https://www.wafer-handling.com/aligner.html ; https://www.ers-gmbh.com/advanced-packaging/warpage-adjustment/wat .

[계산/가상 예시] 동일 정의의 측정량이라고 가정할 때 휨 0.6 mm는 VG 0.5 mm 기준을 초과하나 CVP 2 mm 기준 안이다. 실제 해당 wafer가 CVP에서 안전하다는 결론은 아님(접촉·형상·정의 미확인). 기준 출처 위 wafer-handling.com. TAKT 장비별 clearance CAD·허용 하중·승인된 불확도·실제 취급 실패율 not found.

## 6. 새로운 실무 시험·FE 참조 사례

### 6.1 Hubble & Olson, Akrometrix, IPC APEX EXPO 2018

논문: Neil Hubble, Charly Olson, Effects of Temperature Uniformity on Package Warpage (2018, IPC APEX Expo), https://akrometrix.com/wp-content/uploads/2018/10/Effects-of-Temperature-Uniformity-on-Package-Warpage-External.pdf .

[현장 사례] Table 1의 두 PBGA: 27×27×1.7 mm, substrate 0.3 mm, ball 지름 0.5 mm/pitch 0.8 mm; 35×35×1.7 mm, substrate 0.4 mm, ball 지름 0.6 mm/pitch 1.0 mm. 각 시험의 9개 시편, fresh sample, 볼 없는 상태 및 quartz 지지, shadow moiré. 프로파일 명칭 Δ5°C, Δ20°C는 전체 구간의 고정 차이가 아니다. peak에서 실제 차이는 전자 3–7°C, 후자 최대 24°C. 업체 고객 비밀로 내부 상세 적층·재료는 공개하지 않았다.

| 공개 자료 위치 | 관측/활용 | 한계 |
|---|---|---|
| Fig.2–3 | 상하면 T(t), heating/cooling 시간이 다른 조건 | 시간 이력 추출 후보. 페이지 screenshot 성공 |
| Fig.4–5, 7–8 | 개별 시편 signed 3S warpage 가열/냉각 | 그래프 축 및 전이 상태를 보존해 수치화해야 함 |
| Fig.6,9 | 평균 coplanarity 크기, 27 mm/35 mm 두 조건 비교 | 부호 있는 곡률이 아님. 그림 수치 직접 추출은 not found |
| Fig.10 | DIC 기반 몰드/기판 표면 유효 CTE | 적층 표면 변형에서 얻은 유효값, 순수 원재료 독립 CTE 아님 |
| Fig.13–20 | lateral heating과 기울기 | 별도 지지·접촉 상태의 검증 |

[조건부] 논문 결론은 열 불균일성이 두 PBGA에 서로 반대 방향으로 작용했다는 것이다. 크기, die 면적, 기판두께가 함께 다르므로 27/35 mm를 동일 물성의 thickness-only holdout으로 쓰면 안 된다. 또 ramp 차이가 섞여 있어 pure temperature-gradient 계수를 식별했다고 할 수 없다.

[그림 발췌에 의한 대략적 범위] 공개 PDF의 검색 렌더링이 Fig.6,9 peak 평균 coplanarity를 27 mm에서 약 260/350 µm(Δ5/Δ20), 35 mm에서 약 430/345 µm로 나타낸다. 이는 원수치나 직접 보정한 digitization이 아니다(해당 그림 페이지 screenshot 요청은 cache miss). 35 mm Fig.7–8에서 첫 실온 양의 휨이 마지막 실온 음의 휨으로 바뀌는 예가 나타난다. 정밀 값과 표준 JEITA 부호/ROI로 환산: not found. 본 수치는 시험 설계용 정성·규모 후보, 오차 계산의 ground truth로 사용 금지. 출처는 동일 논문 Fig.4–9. 실제 3S 및 JEITA warpage의 동등성 입증도 not found.

### 6.2 Cookson Electronics Semiconductor Products, ICEPT 2006 산업 발표

Zhao Baozong, Vivek Pai, Chinnu Brahateeswaran, Hu Guojun, Spencer Chew, Neephing Chin, FEA Simulation and In-situ Warpage Monitoring of Laminated Package Molded with Green EMC Using Shadow Morie System (2006, ICEPT), 공급사 호스팅 공개 본문: https://akrometrix.com/wp-content/uploads/2016/02/FEA-Tuning-with-Shadow-Moire-Data.pdf .

[현장 사례] ANSYS, TherMorie PS400/CoolMorie로 −55~260°C에서 비교. 다음은 Table 1의 모델 재구성에 필요한 형상 중 일부이다(단위 mm).

| 형식 | 전체 panel/package | body | die | substrate t | die t | mold cap | die attach t |
|---|---|---|---|---:|---:|---:|---:|
| PBGA | 35×35 | 30×30 | 9×9 | 0.36 | 0.33 | 1.17 | 0.03 |
| W-CSP BGA | 10×12.5 | 10×12.5 | 9.318×9.492 | 0.29 | 0.28 | 0.52 | 0.025 |
| PoP BGA | 14×14 | 9.5×9.5 | 6.66×6.75 | 0.30 | 0.10 | 0.27 | 0.025 |

PBGA Fig.3–5는 FE와 실측의 전체 방향 변화가 맞아도 실측 크기를 FE가 과소평가하는 사례이다. 특히 Tg 부근에서 재료의 CTE·E가 약 30°C 구간에 걸쳐 바뀌지만 단순화 모델은 이를 급변으로 표현했다. Fig.6의 die 유무와 EMC 변경 사례는 형상 및 grade를 함께 바꿀 때의 전이 실패 가능성을 보여 준다. Fig.8은 W-CSP의 panel/package 비교, Fig.10은 PoP의 FE 물성 sweep; PoP 실온 FE에서 CTE 20% 증가 시 65→35 µm 감소한 예는 해당 설계의 계산이지 실측 보편 규칙이 아니다. 전체 독립 E(T), α(T), cure shrinkage, 정확한 응력 기준 및 실행 가능한 ANSYS deck not found. PDF 텍스트와 그림 설명 접근, 그림 screenshot cache miss. 이를 실제 정량 holdout 통과로 쓰지 않는다.

### 6.3 상용 모델 파일 후보 및 산업 신뢰성 참조

| 참조 | 공개 제공 범위 | TAKT 용도와 한계 | URL |
|---|---|---|---|
| COMSOL Application ID 67281, Thermal Expansion of a Laminated Composite Shell | 층별 물성·열원 위치와 응력/형상, layered shell 기능 예제, 모델 다운로드 안내 | 온도 구배 및 공간 형상의 FE 기준. 실제 특정 패키지 생산 실측 아님 | https://www.comsol.com/model/thermal-expansion-of-a-laminated-composite-shell-67281 |
| COMSOL Application ID 152001, Thermal Warpage of PCB | FR-4/Cu/resin 적층의 리플로우 휨·잔류응력, 점탄성 물성 출처 명시 | 잔류응력과 보드 관측 어댑터의 FE 대조 후보. PCB→wafer 전이 금지 | https://www.comsol.com/model/thermal-warpage-of-pcb-152001 |
| Shih, Liu, Lee, Hung, Materials 16,4291 (2023), ASE/대학 | 40×40 mm package, §2.1 substrate 1.2 mm, die 15.5×15.5×0.78 mm, UF 25 µm; -40~125°C 보드 cycle, ramp/dwell 15/15 min, 40 N 압축 | 이미 일반 조사에서 사용. 이번에는 board 하중에 따른 검증 경계 확인. §3.1 본문 die footprint 표기가 §2.1과 상충해 FE 재구성 전 도면/원자료 확인 필요 | https://www.mdpi.com/1996-1944/16/12/4291 |

COMSOL 사이트에서 예제 및 다운로드 안내까지 확인했다. 실제 모델 파일 다운로드·실행·라이선스 검증은 하지 않았다. 위 사례의 solver 버전·mesh 수렴·시간스텝·초기 상태·reference temperature 설정을 맞춘 비교는 not found. 기존 공통 엔진의 Modelica/FMI 연계 능력과 COMSOL/ANSYS 실행 연계를 동일한 기능으로 간주하지 않는다. 외부 solver 커넥터는 별도 검증한다.

## 7. 실무 인수용 가열 적합 및 숨긴 냉각/두께 검증

### 7.1 즉시 가능한 작은 재현성 계산: JEITA 예제의 무이력 모델 반증

[표준 예시/계산] ED-7306 §7.3 Fig.7의 익명 데이터시트 예시 xxxxAVG에서 가열의 동일 온도 값을 그대로 반환하는 온도-only piecewise linear 보간 모델 M0을 적합했다고 가정(가열 knot에서 정확히 일치하는 기본선). 원 그림 표를 screenshot으로 확인했다. 출처 https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf . 이는 공개 표준의 예시 수치이지 시편·물성·제조이력이 공개된 독립 실험이 아니다.

| 숨긴 것으로 취급한 냉각 온도 [°C] | 가열값으로 예측 [µm] | Fig.7 냉각값 [µm] | 예측−관측 [µm] |
|---:|---:|---:|---:|
| 220 | -55.7 | -47.0 | -8.7 |
| 150 | -46.0 | -33.8 | -12.2 |
| 25 | -17.8 | -18.3 | +0.5 |

$$
RMSE_{\rm cool}=\sqrt{(8.7^2+12.2^2+0.5^2)/3}=8.66\ {\rm \mu m}.
$$

$$
\Delta W_{\rm res,obs}=W_{\rm after}(25)-W_{\rm before}(25)=-0.5\ {\rm \mu m},\quad
\Delta W_{\rm res,pred}=0.
$$

H_W(220)=+8.7 µm, H_W(150)=+12.2 µm, H_W(25)=−0.5 µm. H_W=W_cool−W_heat, 단위 µm. 분모 3은 숨긴 냉각 3점 수이다. 가열 knot 오차가 0인 기본선도 냉각에서 다를 수 있다. 불확도와 기하가 없어 실제 곡률 RMSE나 통계 유의성을 주장할 수 없으며 8.66 µm가 합격/불합격이라고 판정할 수도 없다. 단지 branch 저장과 검증 계산의 단위시험 fixture이다. 데이터 split은 보고서를 작성하며 선택했고 본 계산은 retrospective 예시이지 제3자가 봉인한 blind 시험은 아니다.

### 7.2 실제 실측 holdout의 확보 순서 [제안]

1. P01: 동일 grade·lot으로 제조된 연속 Si/film 또는 Si/EMC 쿠폰과 reference wafer. 기준 두께 h0 및 두께 variants h1,h2를 독립 측정한다. 기판·막의 개별 두께, lateral size, 자유/지지 상태, 접착·경화 이력을 공정별로 등록. SEMI 적용 두께 아래는 별도 비접촉 방법의 검증이 먼저다.
2. P02: ASTM E831/D4065/E2160 시험 결과로 α(T), E',E'', shift, cure heat 등을 맞춘다. 경화수축·완화는 같은 재료 쿠폰에서 직접 시험. 벤더 대표값을 초기 탐색에만 쓴다. 가열 데이터에 맞춘 결과가 독립 계수 범위를 벗어나면 파라미터 식별 실패로 표시.
3. P03: JEITA와 같은 first-cycle 계측과 실제 공정 계측을 구분. 각 조건당 최소 3개를 출발점으로 하고(표준 시험 조건, 실제 통계 설계에 필요한 표본수는 not found), t·T_top·T_bottom·signed shape·raw ROI 좌표를 동기화한다. 재측정/반복 열사이클에 fresh 시편과 같은 ID를 붙이지 않는다.
4. P04: 동일 lot 기준 두께의 첫 가열과 독립 물성만 학습. 냉각/hold/잔류 형상과 다른 두께·다른 ramp를 별도 관리자가 봉인. FEA 비교도 동일 geometry, boundary, material law, heating profile, 측정 연산자를 사용. 다른 두께는 측정 치수만 바꾸고 θ를 재적합하지 않는다.
5. P05: Hubble의 그림은 digitizable 후보, Cookson의 기하표는 FE 구조 후보. 필요한 원시 좌표·원파일은 업체/저자에 문의. 동일 제품 및 동일 물성에 대한 독립 공개 두께×가열·냉각 전체 세트 not found. 따라서 이들로 물리 모델을 완전히 적합하고 blind thickness test까지 완료했다는 주장은 하지 않는다.

근거 URL: https://store-us.semi.org/products/mf139000-semi-mf1390-test-method-for-measuring-bow-and-warp-on-silicon-wafers-by-automated-noncontact-scanning ; https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf ; https://store.astm.org/standards/e831 ; https://store.astm.org/d4065-20.html ; https://store.astm.org/e2160-23.html ; https://akrometrix.com/wp-content/uploads/2018/10/Effects-of-Temperature-Uniformity-on-Package-Warpage-External.pdf ; https://akrometrix.com/wp-content/uploads/2016/02/FEA-Tuning-with-Shadow-Moire-Data.pdf .

실제 적합은 다음처럼 최소 변수로 한다. θ는 독립 측정 범위 Ω 안의 초기 고유변형률 조합 및 확인된 물성의 작은 보정으로 제한.

$$
\hat\theta=\arg\min_{\theta\in\Omega}\left\{\frac{1}{n_h}\sum_{j\in H}\sum_{a=x,y,xy}
\left[\frac{\hat\kappa_{ja}-\kappa_{ja}^{obs}}{u_{ja}}\right]^2+\lambda\|\Lambda^{-1}(\theta-\theta_{ind})\|^2\right\}.
$$

H는 첫 가열 측정점, n_h=|H|, u_ja>0 곡률 표준불확도 [m^-1], Λ 독립 계수의 단위별 허용 스케일, λ [1]는 사전 정한 정규화 강도, θ_ind 독립 계측값. 3성분이 없으면 있는 성분만 목적함수에 사용하고 누락은 not observed로 표기. 곡률 대신 signed height의 경우 동일 ROI에서 m 단위의 관측연산자로 바꾼다. 이 목적함수는 제안이며 산업 표준이 요구한 적합식이 아니다. ANSYS의 실험자료 기반 적합 근거 https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/ans_mat/selectmatmodel.html .

### 7.3 통과/기각 — 공정 운영 목적별로 엄격히 분리

| 지표 [제안] | 정의 및 분모 | 기각 또는 보류 |
|---|---|---|
| 곡률 오차 | RMSE_κ,a = sqrt(Σ_(j∈test)(κhat_ja−κobs_ja)^2/n_test) [m^-1], n_test는 해당 성분 유효점 수 | 사전 ε_κ 초과 시 해당 운영창 기각 |
| 측정량 일치 | max_j abs(What_j−Wobs_j) [m] 또는 높이장 공간 RMSE, 같은 ROI·측정면·기준평면 | 정의가 다른 경우 점수 자체를 not comparable |
| 부호 | 관측 |κ|>Uκ 또는 |W|>UW인 구간에서 sign 일치; 모호한 지표는 ambiguity | 명확한 관측의 반대 부호 또는 안전 구간에서의 부호 불확실은 기각/보류 |
| 히스테리시스 | H_κ(T)=κ_cool(T)−κ_heat(T) [m^-1]; 공통 T구간 적분 A_H=∫|H_κ|dT [K/m] | loop의 부호·역전 위치·크기 또는 냉각 오차가 사전 한계 벗어나면 기각 |
| 잔류 | Δκ_res=κ_after(T0,t_wait)−κ_before(T0) [m^-1], 동일 자세·ROI·온도, t_wait [s] 기록 | 시간이 지나면 초기화되는 모델·잘못된 잔류 부호 기각 |
| 두께 variant | 각 시편별 위 지표 및 curvature ordering, n_test 분모를 두께별 분리 | 두께 변화만의 효과를 틀리면 해당 geometry 범위 미승인 |
| 접합면 기준 | max_t(|W_J(t)|+U_W)≤L_JEITA(pitch,height,package) [m] 또는 고객 승인 사양 | 명시 적용 범위·조건 미충족은 unknown; 실제 위험을 안전 예측하면 기각 |
| 장비 취급 | §5.2 d_min^L와 g_req; false-safe = #(실제 위험인데 안전으로 판정)/#(실제 위험) | 한 건이라도 false-safe이면 해당 장비용 모델 기각. 위험 실측 수 0이면 비율 not found |
| 시간 및 공간 수렴 | solver 시간 substep 반분/mesh refinement 후 지표의 변화량 [m 또는 m^-1] | 허용 수치오차 초과, saddle/twist 놓침, 접촉 전제 위반 시 상위 모델 |

ε_κ, ε_W, H 루프 허용량, 잔류곡률 허용오차, 수치오차 예산, 실제 g_req는 해당 제품·설비 MSA 및 안전/생산 계약에서 미리 정해야 한다. TAKT의 확정값 not found. 자료가 없으면 미검증을 승인하지 않는다. 근거: JEITA의 시험 및 pitch 기준 https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf ; 온도 균일성·shape 사례 https://akrometrix.com/wp-content/uploads/2018/10/Effects-of-Temperature-Uniformity-on-Package-Warpage-External.pdf ; 장비 한계 https://www.ers-gmbh.com/advanced-packaging/warpage-adjustment/wat ; shell 참조 https://www.comsol.com/model/thermal-expansion-of-a-laminated-composite-shell-67281 .

## 8. 실무와 학술 방법 간 간극, 결정과 남은 일

| 쟁점 | 확립/관행/조건부 구분 | 우리 결정 [제안] |
|---|---|---|
| 표준이 지배식을 정하는가 | [표준] SEMI/JEITA는 관측 절차 및 적용 조건 중심. [벤더] FEA가 Prony 등을 지원. 어느 표준도 본 조사의 6×6 축약 구현을 인증하지 않음 | 관측 어댑터와 물리 solver를 분리. https://store-us.semi.org/products/mf139000-semi-mf1390-test-method-for-measuring-bow-and-warp-on-silicon-wafers-by-automated-noncontact-scanning ; https://doc.comsol.com/6.4/doc/com.comsol.help.sme/sme_ug_theory.06.029.html |
| Tg 단일값 | [확립/조건부] ASTM은 측정방법별 Tg 차이를 설명. [벤더] E1216M 공개값 상충 | 방법·리비전 명시, DMA/TMA curve 우선. https://store.astm.org/standards/e1640 ; https://next.henkel-adhesives.com/us/en/products/compounds-for-electronics/central-pdp.html/loctite-eccobond-e-1216m/BP000000404827.html ; https://dm.henkel-dam.com/is/content/henkel/lt-5892-brochure-materials-medical-electronics |
| 경화수축을 언제 추가할 것인가 | [조건부] Cookson은 이를 고려한 보정을 설명하지만 동일 모델의 T_sf와 수축을 독립 식별한 공개 원시값 없음 | M0/M1/M2 중 독립 물성 및 holdout 개선으로 선택. https://akrometrix.com/wp-content/uploads/2016/02/FEA-Tuning-with-Shadow-Moire-Data.pdf |
| 온도만 입력하면 되는가 | [현장 사례] 서로 다른 온도 균일성·프로파일에서 서로 다른 형상 | 상·하면 온도·시간 저장; 단일 온도 모델을 생산용 기본으로 자동 승인 금지. https://akrometrix.com/wp-content/uploads/2018/10/Effects-of-Temperature-Uniformity-on-Package-Warpage-External.pdf |
| 휨과 handling의 관계 | [벤더] 장비별 nominal handling 범위 다름. 물리적 clearance/접촉과 제조 수율은 별개 | 장비별 인수 계약. https://www.wafer-handling.com/aligner.html ; https://www.ers-gmbh.com/advanced-packaging/warpage-adjustment/wat |
| FE와 일치하면 합격인가 | [현장 사례] Cookson의 방향 일치와 크기 차이, seed ASE 연구의 제한된 warpage 확인 | 모델-to-model 검증과 model-to-test validation 분리. https://akrometrix.com/wp-content/uploads/2016/02/FEA-Tuning-with-Shadow-Moire-Data.pdf ; https://www.mdpi.com/1996-1944/16/12/4291 |

[제안] 공통 엔진의 기존 CAD→영역/면 역할→모델 결합→저장/복원 흐름에서 material_history, metrology_recipe, equipment_acceptance_profile, validation_case를 별개 객체로 추가한다. 출력은 κ tensor, signed/unsigned metric별 표, raw 또는 생성 높이장, residual, validity envelope, next-tool disposition(pass/fail/unknown), 근거와 모델 버전. 경화된 수지, 실제 접착, 물리적 구속, 솔더 phase change 등 상태를 단일 재료 ID로 덮어쓰지 않는다. 실제 TAKT 코드·성능을 이번 조사에서 수정하거나 측정한 것은 아니다.

### 8.1 미확보 항목과 조사 접근 한계

- 공개 JEITA 정본의 영어판 텍스트 및 핵심 표·Fig.6–7 screenshot 확인. 일본어 원본 조항 비교 not found. SEMI·ASTM은 발행기관의 공개 범위 확인, 유료 전문 미열람. JEDEC 공식 도메인 접근 차단, 공개 미리보기 범위만; IPC는 공식 공개 범위 및 목차 확인(스크린샷 cache miss).
- Akrometrix 산업 논문 공개 텍스트와 그림 설명 및 온도 프로파일 screenshot 확인. 일부 그림 페이지 screenshot 실패. 정확한 좌표 디지털화 및 자체 FE 실행 not found.
- 실제 판매 grade의 CTE, Tg, 대표 탄성률과 일부 경화조건 확보. 그러나 모든 계수의 독립 시험 원시파일, lot별 통계, 온도 전역 ν(T), 경화 이력에 따른 Prony/수축 및 무응력 초기 상태 not found.
- 완전 공개된 동일 재료·lot의 실측 가열/냉각/두께 variant/형상/독립 물성/시간 정보 및 실제 장비 허용 clearance를 모두 가진 검증 세트 not found. §7.1 표준 예시만 계산했으며 CLT-Maxwell의 실제 가열 적합과 숨긴 냉각·두께 검증은 미실행. 물리 모델 채택 후보이지 생산 인증이 아니다.
- 벤더 제품 페이지의 마케팅/명목 사양은 독립 검증과 구별. 표준 시험 범위, 벤더 취급 범위, 열기계 모델의 물리 적용 범위 및 해당 공장 승인 한계를 혼동하지 않는다.

출처는 각 절과 표에 표시했다. 판단 임계와 인수 구조, 간격 보수 합성 방식, 등급 선정 및 train/test는 본 보고서의 설계 결정으로 사용자 승인 전이다.

## 9. 최종 권고 — 현장 실무 관점이 우리 경우에 바꾸는 것

| ID | 우리 경우의 변경 | 근거 URL |
|---|---|---|
| X043-P01 | 양면 중심면 자유 웨이퍼, 패키지 접합면, 장비 자세의 관측 어댑터 분리 | https://store-us.semi.org/products/mf139000-semi-mf1390-test-method-for-measuring-bow-and-warp-on-silicon-wafers-by-automated-noncontact-scanning ; https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf |
| X043-P02 | 피치·볼 높이·패키지 종류에 따른 접합 허용량과 PCB 상대 높이 등록, PoP 무단 전이 금지 | https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf ; https://www.ipc.org/TOC/IPC-9641.pdf |
| X043-P03 | first-cycle, 전처리, 실제 제품 T(t)와 가열/냉각 branch를 계측 레시피로 고정 | https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf ; https://akrometrix.com/wp-content/uploads/2018/10/Effects-of-Temperature-Uniformity-on-Package-Warpage-External.pdf |
| X043-P04 | 박막 전후 laser curvature와 패키지 full-field moiré를 별개 계측 프로필로 관리 | https://www.nist.gov/laboratories/tools-instruments/nanofab-tool-toho-technology-flx-2320-stress-measurement-tool ; https://akrometrix.com/axp-3/ |
| X043-P05 | α(T), DMA, Tg, DSC의 시험법·grade·lot·단위·불확도 및 독립 물성 구분 | https://store.astm.org/standards/e831 ; https://store.astm.org/d4065-20.html ; https://store.astm.org/standards/e1640 ; https://store.astm.org/e2160-23.html |
| X043-P06 | 공급사 명목 TDS는 prior로만, cure·Tg·T_sf·E'와 E를 분리 | https://www.microsi.com/applications-solutions/5g-automotive/molding-compounds/ ; https://next.henkel-adhesives.com/us/en/products/compounds-for-electronics/central-pdp.html/loctite-eccobond-uf-3812/114388IB.html ; https://akrometrix.com/wp-content/uploads/2016/02/FEA-Tuning-with-Shadow-Moire-Data.pdf |
| X043-P07 | ABD-Maxwell 상태 보존, 상용 shear/bulk/shift convention 일치 및 관심시간대 분기축약 | https://doc.comsol.com/6.4/doc/com.comsol.help.sme/sme_ug_theory.06.029.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/ans_mat/selectmatmodel.html |
| X043-P08 | 장비별 허용 범위, 휨 조정 공정과 실제 gap/접촉 조건을 별도 gate로 구현 | https://www.wafer-handling.com/aligner.html ; https://www.ers-gmbh.com/advanced-packaging/warpage-adjustment/wat |
| X043-P09 | 산업체 공개 가열/냉각 곡선·FE 형상 재구성; 실측·FE·역추정 별도 판정 | https://akrometrix.com/wp-content/uploads/2018/10/Effects-of-Temperature-Uniformity-on-Package-Warpage-External.pdf ; https://akrometrix.com/wp-content/uploads/2016/02/FEA-Tuning-with-Shadow-Moire-Data.pdf ; https://www.comsol.com/model/thermal-warpage-of-pcb-152001 |
| X043-P10 | 독립 두께 및 냉각 holdout, 부호·히스테리시스·clearance false-safe 기각, 미확보 시 생산 승인 금지 | https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf ; https://akrometrix.com/wp-content/uploads/2018/10/Effects-of-Temperature-Uniformity-on-Package-Warpage-External.pdf ; https://www.comsol.com/model/thermal-expansion-of-a-laminated-composite-shell-67281 ; https://www.wafer-handling.com/aligner.html |
