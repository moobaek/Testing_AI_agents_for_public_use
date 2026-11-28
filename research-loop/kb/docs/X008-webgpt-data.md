---
id: X008-webgpt-data
question_id: X008
domain: logistics
source: webgpt-data
title: 자가차량과 긴급 외부차량 혼합
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #8 — 상시 증차보다 부족 순간에만 외부 운송력을 구매하는 것이 경제적인지 비교할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X008 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X008 보완 연구 — 호출형 외부 운송의 경제성을 검증할 수 있는 공개 데이터와 재현 자산

- 조사일: 2026-11-28
- 대상: TAKT 자동차 인바운드 물류 시뮬레이션, 29대 보유 차량 + 유한 확률적 호출 대 상시 증차.
- 관점: 공개 인스턴스, 실제 시장 데이터, 오픈소스, 재현 패키지, 경쟁 대회 및 알려진 재현성 결함. 일반 조달 이론을 재조사하는 대신 검증 가능한 입력과 독립 판정기를 확보하는 데 집중한다.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob SHA 13bd7cb47028da8c126065d465d6d350cfbcc0d6). 기존 §4~8의 Schenker/TL 실증 수치, CATS, SINTEF, OR-Tools, DAT/SONAR/IRU, 손익분기·짝 비교 설계를 참고하되 그대로 반복하지 않는다.
- 방법: 일반 채팅의 웹 검색으로 논문, 공식 데이터 카탈로그, 저자 저장소, 대회 자료를 확인. Deep Research 미사용. 파일 다운로드/설치/알고리즘 실행까지 마쳤다는 의미는 아니다.
- 표기: [공개 확인] 저장소/메타데이터에서 접근 경로와 내용을 확인; [계산실험] 논문·대회의 결과; [실측 대리자료] 관측된 시장·교통 집계; [제안] TAKT 적용을 위한 신규 설계; [not found] 이번 조사에서 확인되지 않은 값. 공개 열람 가능, 재배포 가능, 상업적 이용 가능은 서로 다른 판정이다.

## 0. 요약과 채택 판정

**공개 데이터로 검증 가능한 것은 호출 정책의 물류적·계산적 타당성이다. 29대+호출이 실제 자동차 공장에서도 더 경제적인지는 아직 검증할 수 없다.**

가장 유용한 신규 발견은 다음 세 종류다.

1. Baller et al.(2020)의 부분 외주 VRP(VRPPO) 재현 데이터: 377개 텍스트 파일, CC0-1.0로 등록되어 있으며 자체/외부 및 부분 위탁의 비용·수량 대조에 쓸 수 있다. https://doi.org/10.34894/FYJJ9N ; https://research.vu.nl/en/datasets/replication-data-for-the-vehicle-routing-problem-with-partial-out/ ; https://b2find.eudat.eu/dataset/ee8ba54a-d6bf-5d6e-a1e8-15909d95bdfd
2. Huawei ICAPS 2021 DPDP: 공장 간 실제 업무에서 파생된 동적 픽업·배송 인스턴스와 Python/SimPy 시뮬레이터가 공개되어 있다. 153개 공장 노드, 64개 인스턴스, 제한 도크라는 점이 자동차 인바운드 엔진의 검증에 중요하다. 후속 재현 연구에서 도크를 사실상 무제한으로 완화하자 두 알고리즘의 점수가 95%, 88% 좋아졌다고 보고했다. 이것은 외부 차량에 무료 도크를 부여할 경우 얼마나 잘못된 승리가 가능할지 보여 주는 직접적인 재현성 경고다. https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://doi.org/10.1007/s12293-025-00462-6
3. Triantali, Skouri, Parsopoulos(2025)의 확률적 crowdshipping 공개 실험: 81개 가상 시나리오, 수락확률·일반/외부/긴급 차량 비용과 결과표를 제공한다. 시장 계수 자체는 이전할 수 없지만 거절과 유료 대체 처리의 기대비용 계산을 시험하기 좋다. https://doi.org/10.1080/23302674.2025.2450051 ; https://github.com/DimitraTriantali/Probabilistic-Crowdshipping-Model-for-Last-Mile-Delivery/tree/64a160ea27976dd15d6a9a6a4b97ac2e41ef3fc9

실제 시장의 독립 대조 자료로 미국 BTS의 DAT 운임 시계열, USDA의 냉장차 운임·공급부족 등급, 독일 Destatis 트럭 주행거리 지수, TIMOCOM 게시 화물/적재공간 비중을 찾았다. 이들로 가격과 시장 혼잡의 국면을 재현할 수는 있으나, 개별 긴급 운송의 수락·취소·도착시간·가용 대수의 결합분포는 얻을 수 없다. https://www.bts.gov/browse-statistical-products-and-data/info-gallery/truck-spot-rates-jan-2015-oct-2023 ; https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets ; https://www.destatis.de/EN/Service/EXSTAT/Datensaetze/truck-toll-mileage.html ; https://www.timocom.co.uk/services/transport-barometer?baid=1602241354133656%3A1

[제안] 검증은 정적 외주 산술 → 동적 주문/도크/차량 상태 → 확률적 거절·대체 조달 → 실제 시장 계수 → TAKT 원래 장부의 짝 비교라는 다섯 문으로 나눈다. 앞 문을 통과했다고 뒤 문을 통과한 것은 아니다. 최종 경제성은 판정 보류이며, 현실적인 시장 영역의 원자료가 없다면 합성 데이터로 채택 확정하지 않는다.

## 1. 증거 자산 지도와 우선순위

[제안] 기존 보고서의 질문을 데이터 관점으로 재구성한다. 아래 등급은 논문 우열이 아니라 TAKT의 재사용 순서이다.

| ID / 우선 | 자료 | 실재성/종류 | 확보할 수 있는 증거 | 확보할 수 없는 핵심 증거 | 출처 |
|---|---|---|---|---|---|
| D01 P0 | VRPPO | 정적 인스턴스 재현 | 위탁 비용, 수량 분할, 자체 차량 고정/변동비 | 실제 현지 수락/리드타임 | https://doi.org/10.34894/FYJJ9N |
| D02 P0 | ICAPS-DPDP | 산업 파생 인스턴스+시뮬레이터 | 동적 요청, 공장 간 물류, 도크, 적재, 배송 | 외부 시장 가격과 수락 | https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition |
| D03 P0 | 확률적 crowdshipping | 합성 인스턴스+해 | 확률, 비용, 거절 대응, 대체차 | 중량 FTL 계약 및 실측 | https://doi.org/10.1080/23302674.2025.2450051 |
| D04 P1 | PRIMA 2015/RinSim | 합성 데이터+코드+시뮬레이터 | 주문 긴급도, 동적 발생, 반복 재현 | 공장 시장 보정 | https://doi.org/10.5281/zenodo.27364 ; https://rinsim.rinde.nl/about/ |
| D05 P1 | EURO–NeurIPS VRP 2022 | 산업 파생 경로+온라인 대회 | 미래 정보 차단, epoch 평가, 공통 행렬 | FTL 호출 공급과 BOM | https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| D06 P1 | Jeong–Chae DPDP | 수정된 합성 주문 JSON | 동일 주문 경로, 시간창, 도착률 변동 | 현지 운임·실측 수락 | https://doi.org/10.17632/5h526jk8j9.1 |
| D07 P1 | Du et al. 2023 DPDP-LIFO | 산업 파생/합성 혼합 | 팔레트별 수량, LIFO, 도크·대조 해 | 조달 계약·운송사 실패 | https://github.com/123zhangzq/TRE2023DPDPLIFO |
| M01 P1 | USDA AMS | 공시 운임/가용 등급 | 혼잡과 가격의 집계 동시 변화 | 차량 대수 및 성공 확률 | https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr |
| M02 P1 | BTS DAT 시계열 | 공시 집계 | 역사적 가격 충격 | 실패 견적, 당일 배차 | https://www.bts.gov/browse-statistical-products-and-data/info-gallery/truck-spot-rates-jan-2015-oct-2023 |
| M03 P1 | TIMOCOM | 플랫폼 집계 | 유럽 화물/적재공간 게시 균형 | 중복 제거된 실제 유휴차와 수락률 | https://www.timocom.co.uk/services/transport-barometer?baid=1602241354133656%3A1 |
| M04 P2 | Destatis/Eurostat/FAF | 공식 통계 | 장거리 운송 활동, 품목별 OD 구조 | 공장별 비상 호출 | https://www.destatis.de/EN/Service/EXSTAT/Datensaetze/truck-toll-mileage.html ; https://ec.europa.eu/eurostat/web/transport/information-data/road-transport ; https://www.bts.gov/faf |
| G01 보류 | DB Schenker ALNS 원자료 | 논문/집계표만 확인 | 변환 규칙, 결과 비교 | 원시 견적·원 코드·완전 변환본 | https://doi.org/10.1016/j.ejdp.2022.100022 |
| G02 보류 | 미국 TL tender 연구 데이터 | 논문 실증, 기업 자료 | 수락 및 가격의 측정 정의 | 공개 건별 파일과 실패 이력 | https://doi.org/10.1287/trsc.2016.0677 ; https://doi.org/10.1177/10591478241277463 |

P0의 세 자료는 서로 대체되지 않는다. D01이 비용 산술, D02가 물리적 제약, D03이 수락 불확실성의 구조에 대응한다. 시장자료 M01~M04는 단위·지역·시장 종류가 다르므로 D03의 가상 확률을 실제 확률로 바꾸어 주지는 않는다.

## 2. 시드 논문과 변환 인스턴스 — 공개 범위를 다시 확인

### 2.1 Schenker FTL: 수치보다 재현의 조건

Veaceslav Ghilas, Ivo Hedtke, Joachim Weise, Tom Van Woensel (2022), Spot market versus full charter fleet: Decision support for full truck load tenders, EURO Journal on Decision Processes 10, 100022. 출판본 DOI https://doi.org/10.1016/j.ejdp.2022.100022 ; 저자 프리프린트 https://arxiv.org/abs/2110.15388 ; 대학 출판본 https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf . 사용자 지정 ScienceDirect 주소 https://www.sciencedirect.com/science/article/pii/S2193943822000115 은 직접 접근 403이었으나 대학 출판본에서 확인했다. 출판본 라이선스 CC BY-NC-ND; 이는 논문 배포 조건이지 기업 데이터/ALNS 코드의 재사용 허가가 아니다.

기존 보고서가 제시한 결과를 다시 증거 수준별로 분류한다.

| 비교 | 공개된 근거 | 재현 가능성 |
|---|---|---|
| 실제 고객 1 | 혼합 vs 전량 스폿 약 2% 절감, 두 월 | 표 7~9의 반올림 집계 비교만 가능 |
| 실제 고객 2 | 고수요 월 약 9% 절감; 평균/저수요 월 본문 7%/6% | 표의 반올림 집계로 재계산하면 일부 차이; 정확 원자료 not found |
| 변환 C | 평균 0.5% 절감, 자체 요청 약 5% | §5.1 변환 규칙으로 유사 실험 |
| 변환 R/RC | 평균 0.2% 절감, 자체 요청 약 2% | 개선이 작은 반례 |
| 비용 입력 | 전용 1.06 EUR/km, 스폿 거리구간 1.75/1.40/1.15 EUR/km | 저자 실험용 입력, 현재 긴급 시세 아님 |

출처: https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf §5.1~5.2, 표 4~9; 기존 상세 정리 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md . 원문이 이미 주어진 기간 화물에 대한 영업 입찰·장기 자원 혼합을 비교하고 외주 선택을 이론적 무한 공급으로 처리한 점을 명시한다. 9%를 TAKT의 생산 손실 포함 총비용 효과로 이전하지 않는다.

[제안] 원형 변환을 독립 데이터셋으로 저장할 때 아래 연산을 명세화한다(논문에 명시된 부분만).

$$
r_i=(i,i+N/2),\qquad i=1,\ldots,N/2,\qquad
d_{ij}'=\operatorname{round}(6d_{ij}).
$$

원 depot(0), 수요, 적재량, 서비스시간은 제거한다. 픽업 시작시간을 6배하고 해당 일 06:00–18:00 시간창을 붙인다. 픽업 시간창으로 배송 시간창을 구성한다고 서술되어 있으나 실제 변환 결과·정확한 모든 생성 코드·세부 경계 처리는 not found. 최소 운행거리 250 km/픽업이 있는 계획일을 적용한다. 원형 클래스와 변환 후 요청 수를 구분하고 변환 후 파일의 해시를 보존한다. 표 5 평균값과 비교하려면 클래스별 인스턴스 목록, 반올림 규칙, solver stopping rule 및 비용 구성을 일치시켜야 한다. https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf §5.1.

원본 확보: Gehring & Homberger (1999), EUROGEN99, A parallel hybrid evolutionary metaheuristic for the vehicle routing problem with time windows, SINTEF https://www.sintef.no/projectweb/top/vrptw/homberger-benchmark/ ; Li & Lim PDPTW https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ . 다운로드 ZIP 및 기존 해를 제공한다는 점은 기존 보고서 확인 내용이다. 원본별 명시적 재배포·상용 라이선스는 이번 조사에서 not found. 원형 확보와 새 변환 파일의 재배포는 분리한다.

[검증 한계] 위 변환은 원 용량과 서비스시간을 없애므로 TAKT에서 필요한 적재·도크·다품목 BOM 보존을 검증하지 못한다. 원문을 따라야 하는 재현 팔과 이를 보강한 새로운 TAKT 팔을 구분한다. DB Schenker 고객 원시 OD, 개별 운임, 전체 견적(거절 포함), 동일 ALNS 소스 및 완성된 변환본의 공개 파일 URL: **not found**. 원본 논문 공개와 재현 패키지 공개를 혼동하지 않는다.

### 2.2 Acocella–Caplice 리뷰 및 기업 자료의 재사용 상태

Angela Acocella, Chris Caplice (2023), Research on truckload transportation procurement: A review, framework, and future research agenda, Journal of Business Logistics 44, 228–256, https://doi.org/10.1111/jbl.12333 ; MIT 공개 PDF https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/5/2080/files/2023/04/jbl_2023_caplice_acocella_truckload_trans_procurement.pdf . Wiley 지정 주소의 직접 열기는 403이었으나 MIT 본문 및 출판사 색인에서 확인했다. 논문은 CC BY-NC-ND이며 문헌 리뷰이지 운송거래의 공개 패키지가 아니다.

| 자료 | 관측 규모/결과(원 보고서 대조 포함) | 공개 다운로드·라이선스 | 적용 제한 |
|---|---|---|---|
| Scott, Parker, Craighead (2017), Transportation Science 51(4), 1086–1101, Service Refusals in Supply Chains | 미국 화주 사례, 평균 스폿 운임 프리미엄 약 62% | https://doi.org/10.1287/trsc.2016.0677 ; 거래 로그 및 원 회귀 재현용 데이터 라이선스 not found | 실행 시 수락과 최종 서비스는 별개 |
| Acocella, Caplice, Sheffi (2020), Transportation Research Part E 142, 102073 | 평균 주간 주 운송사 수락 81.9%/68.5%, 시장 국면별 | https://doi.org/10.1016/j.tre.2020.102073 ; 원시 자료 not found | 미국 계약 tender, 분 단위 긴급 호출 아님 |
| Acocella, Caplice, Sheffi (2024 온라인), Great Expectations, Production and Operations Management | 2015~2019년 68화주, 395 계약 공급자, 정제 전 170만 건→318,466건, 250mile 초과 | https://doi.org/10.1177/10591478241277463 ; 기업 제공 TMC 데이터의 공개 파일/라이선스 not found | tender별 시각·가격·수락/거절 순서의 스키마는 유용하나 실제 다운로드는 미확인 |

세 수치의 공통 한계: 관측 대상은 일반 트럭로드 조달이다. 계약 수락률이 수락 후 법적으로 운행 가능한 차량의 도착률을 보장하지 않는다. 기업 자료에서 거절 후 백업/스폿으로 넘어가는 비용은 부정 사례이며, 호출이 언제나 값싸다는 근거가 아니다. 상세 결과는 기존 보고서 §5를 유지한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md

[추가 조사] 전략 입찰 전용 인스턴스는 Tobias Buer, Giselher Pankratz (2010), Solving a bi-objective winner determination problem in a transportation procurement auction, Logistics Research 2, 65–78, https://doi.org/10.1007/s12159-010-0031-8 ; https://www.bvl.de/en/lore/all-volumes--issues/volume-2/issue-2/solving-a-bi-objective-winner-determination-problem-in-a-transportation-procurement-auction 에서 인공 벤치마크와 비용/서비스 품질의 이목적 문제를 확인했다. 문제 크기는 현실 규모의 수백 계약·수천 bundle bid를 염두에 두며 작은 사례만 정확해법으로 합리적 시간 내 해결되었다. 정확한 공개 인스턴스 파일 수·생성기 다운로드·데이터 라이선스는 not found. CATS(이미 기존 보고서에 수록: https://www.cs.ubc.ca/~kevinlb/CATS/ )는 보조적 조합경매 시험에 남기되 실제 스폿 시장 데이터로 사용하지 않는다. 특정 화주가 낙찰받은 노선의 물량을 사는 전략 입찰과 지금 한 차량을 호출하는 실행 의사결정을 구분한다.

## 3. 새로 찾은 외주 벤치마크: 정적 비용과 수락 위험

### 3.1 D01: VRPPO — 부분 외주 정확해법 재현 자료

Annelieke C. Baller, Said Dabia, Wout E. H. Dullaert, Daniele Vigo (2020), The Vehicle Routing Problem with Partial Outsourcing, Transportation Science 54(4), 1034–1052, https://doi.org/10.1287/trsc.2019.0940 . 데이터 제작자 Dabia, Baller, Dullaert, Vigo, DataverseNL (2020), https://doi.org/10.34894/FYJJ9N .

| 항목 | 확인 결과 |
|---|---|
| 확보 방법 | DOI에서 DataverseNL 레코드의 파일 다운로드; 대학 기록 https://research.vu.nl/en/datasets/replication-data-for-the-vehicle-routing-problem-with-partial-out/ |
| 크기 | 377개 .txt 파일이라는 대학 기록; 논문은 최대 100 고객의 두 인스턴스 계열에서 시험 |
| 라이선스 | B2FIND에 CC0-1.0, 버전 1.0 명시: https://b2find.eudat.eu/dataset/ee8ba54a-d6bf-5d6e-a1e8-15909d95bdfd |
| 내용 | 자체 차량/공통 운송사에 한 고객의 물량 전체 또는 일부를 할당. 자체 고정·변동비+외주비 최소화, branch-price-and-cut 연구 |
| 재현 자산의 공백 | DOI 직접 접근은 캐시 실패, 개별 파일 내용·전체 바이트·정확한 solver 구현·실행 재현은 not found/미실행 |
| 알려진 결함/주의 | 데이터 자체의 구체 오류 보고 not found; 모델 범위가 정적 수량 배정이며 공장 시장의 수락/도착/법정 운전자 시간을 보장하지 않음 |

논문 설명 https://pubsonline.informs.org/doi/abs/10.1287/trsc.2019.0940?journalCode=trsc ; 대학 원문 메타데이터 https://cris.unibo.it/handle/11585/796604 . 377개 파일이 377개의 독립 시장표본이라는 의미는 아니다.

[제안] 수량 보존의 최소 검산은 다음과 같다. 고객/화물 i의 수요 q_i, 보유 차량 인도 수량 q_i^o, 외부 차량 인도 수량 q_i^x, 아직 미인도 수량 q_i^u를 같은 물량 단위로 기록한다.

$$
q_i=q_i^o+q_i^x+q_i^u,\quad q_i^o,q_i^x,q_i^u\ge0.
$$

정적 완전 서비스 인스턴스에서는 q_i^u=0이다. TAKT 유한 H에서는 미인도 물량이 0이라고 가정하지 말고 감사한다. 실제 배정 수량과 완료 수량을 별도 기록하여 외주 배정만으로 q_i^x가 증가하지 않도록 한다. 정적 모형의 비용 축소판은

$$
C_{\rm static}=\sum_{v} F_v z_v+\sum_{v,(i,j)} c_v d_{ij}x_{vij}+\sum_i g_i(q_i^x).
$$

z_v는 차량 사용 지표, d는 거리, c는 거리당 비용, g는 외주비 함수다. 이는 논문 목적함수의 구조를 이용한 독립 검산식이지 원문 정확해법의 전식을 옮긴 것이 아니다. TAKT에서는 이미 보유한 차량의 기간 고정비와 사용 여부 기반 비용이 다르면 그 차이를 보존한다.

D01의 채택 조건: 데이터 원본을 얻어 비용과 물량 보존, 자체만/외부만/혼합이라는 축소 조건의 해를 독립 재계산할 것. 원 논문이 허용하는 부분 위탁을 TAKT가 허용하지 않는 화물에 적용하지 않는다.

### 3.2 D03: 확률적 crowdshipping — 거절 후에도 수요를 보존하는 시험

Dimitra G. Triantali, Konstantina Skouri, Konstantinos E. Parsopoulos (2025), Probabilistic crowdshipping model for last-mile delivery, 논문 DOI https://doi.org/10.1080/23302674.2025.2450051 (출판 저널의 상세 권·호·쪽 이번 접근에서 not found; 출판사 논문 색인 및 저자 저장소 확인). 논문의 data availability가 가리키는 고정 커밋:
https://github.com/DimitraTriantali/Probabilistic-Crowdshipping-Model-for-Last-Mile-Delivery/tree/64a160ea27976dd15d6a9a6a4b97ac2e41ef3fc9 .

| 속성 | 확인 |
|---|---|
| 접근 | GitHub data/ 및 results/에서 다운로드, 고정 SHA를 사용할 수 있음 |
| 라이선스 | 저장소 MIT, README와 LICENSE 확인; 외부 유래 데이터가 있으면 별도 조건 점검 |
| 규모 | 81 시나리오 = 환적 노드 {0,1,2} × 고객 {10,15,20} × occasional driver {10,15,20} × 상시 차량 {1,2,3} |
| 입력 | 출발/도착 좌표, 고객 무게, 최대 적재량, 수락 확률, 운송수단, 최대 우회 거리. 고객 행의 prob와 운전자 행의 prob 의미가 다름 |
| 출력 | objective, 최적 또는 근사 상태, 결정변수, 상시/긴급/occasional 비용, CPLEX 실행시간 |
| 특별 민감도 | 0_10_10_1 사례의 수락 임계값과 외부/긴급 차량 요금 조합별 결과 |
| 코드 | 확인한 고정 커밋은 data, results, README, LICENSE를 제공. 원 최적화 및 ant-based 구현 소스 not found |
| 알려진 결함 | 명시적 데이터 오류 보고 not found. 생성된 시나리오, 라스트마일 소형 운송수단 및 긴급 자사 차량 대체라는 구조적 차이 |

출처: 위 고정 커밋 README 및 https://doi.org/10.1080/23302674.2025.2450051 . DOI 원문 직접 열기는 403으로, 논문 색인 및 저자 README로 확인한 범위만 보고한다. 원 논문의 긴급 차량은 당사 보유 대체 자원이라는 설정이므로 무료·무제한 스폿 공급으로 해석하지 않는다.

[제안: 독립 계산 예제] 고객이 해당 외부 배송을 허용할 확률을 u_i, 공급자가 받아들일 조건부 확률을 v_i, 그 뒤 시간 내 인도할 조건부 확률을 w_i라 하면

$$
p_i=P(A_i\cap B_i\cap D_i)=P(A_i)P(B_i\mid A_i)P(D_i\mid A_i,B_i)=u_iv_iw_i.
$$

독립을 가정하지 않는 연쇄 규칙으로 정의한다. 자동차에서는 고객 허용확률 대신 화물/공장 장비·계약 자격을 별도로 판정한다. README의 확률 필드를 바로 TAKT의 결합 성공률로 읽지 않는다. 단건 요청비 a, 성공 인보이스 s, 실패 후 남은 비용 h, 성공 후 잔여 지연비 d로 놓으면 다음 식은 재현용 축소 기대비용이다.

$$
E[C_i]=a+p_i(s+d)+(1-p_i)h.
$$

h에 실패 요청비가 이미 들어 있다면 a와 중복 청구하지 않는다. 실제 TAKT에서는 성공/실패에 따른 정지 및 마감 지각이 다른 주문과 결합하므로 이 단건 식은 단위 시험이지 전체 목표함수가 아니다. D03의 공개 결과와 동일 입력으로 계산을 대조하되 CPLEX 원 모델의 세부 비용 정의를 확인하기 전 정확값 일치를 주장하지 않는다.

## 4. 동적 산업 물류 대회 — 독립 시뮬레이터와 재현성 결함

### 4.1 D02: Huawei ICAPS 2021 DPDP

Jianye Hao, Jiawen Lu, Xijun Li, Xialiang Tong, Xiang Xiang, Mingxuan Yuan, Hankz Hankui Zhuo, Introduction to The Dynamic Pickup and Delivery Problem Benchmark – ICAPS 2021 Competition (2022, 대회 소개 원고; 정식 출판 권·호 not found). https://storage.googleapis.com/lacuna-pdfs-lunar-airport-385023/pdfs/87/03/8703ad7f95cd675646390a3956921465281adeaf490e049ab78d6fbbae63c0e6.pdf ; 공식 구현 https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; 대회 자료 https://competition.huaweicloud.com/information/1000041411/Winning . 후속 검증 논문 Markó Horváth, Tamás Kis (2025), Memetic Computing 17, 27, https://doi.org/10.1007/s12293-025-00462-6 에서 원본 데이터 수와 제약을 확인했다.

| 항목 | 내용 |
|---|---|
| 다운로드 | huawei-noah/xingtian 저장소의 simulator/dpdp_competition/benchmark, src, algorithm, main.py, readme.md |
| 코드 라이선스 | 루트 MIT: https://github.com/huawei-noah/xingtian ; benchmark 파일별 산업 데이터 재배포·상업 이용 허가 별도 명시 not found |
| 실행 안내 | Python >=3.6, SimPy, dpdp_competition 디렉터리에서 python main.py; Configs.py에서 인스턴스 선택 |
| 데이터 크기 | 153개 공장 노드, 64 인스턴스; 8 그룹 × 8 반복. 그룹별 차량/주문 아래 표 |
| 인터페이스 | 10분 모의시간마다 차량 상태·미배정 및 진행중 주문 JSON 입력, 알고리즘의 배차 결과 JSON을 검증한 뒤 진행 |
| 시간 제약 | 원 실행은 모든 주문 배송까지 진행, 알고리즘 벽시계 제한 10분 |
| 점수 | 차량 이동거리와 주문 지각의 가중합. 정확한 가중치 및 모든 항의 단위는 실행 전 evaluator.py에서 확인; 본문에서 미추출(not found) |
| 검증 범위 | 동적 배차, 위치 및 차량 적재 상태, 픽업/배송, 유한 도크, 시간/거리 |
| 검증 밖 | 자재 BOM, 공장 정지비, 기존 작지 OTIF, 유한 호라이즌 마감, 스폿 가격/거절/취소, 동일 자동차 운전자 법규 |

출처: 공식 README https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; Horváth & Kis(2025) §2 https://link.springer.com/article/10.1007/s12293-025-00462-6 . 대회 데이터의 원본 실제 업무와 공개 파생 공장 수는 구분한다. 원시 OEM 자동차 시장이라는 주장은 하지 않는다.

| 그룹 | 인스턴스 수 | 차량 | 주문 | 공장당 도크 |
|---|---:|---:|---:|---:|
| 1 | 8 | 5 | 50 | 6 |
| 2 | 8 | 5 | 100 | 6 |
| 3 | 8 | 20 | 300 | 6 |
| 4 | 8 | 20 | 500 | 6 |
| 5 | 8 | 50 | 1,000 | 6 |
| 6 | 8 | 50 | 2,000 | 6 |
| 7 | 8 | 100 | 3,000 | 6 |
| 8 | 8 | 100 | 4,000 | 6 |

출처: Horváth & Kis (2025) 표 1 https://doi.org/10.1007/s12293-025-00462-6 . TAKT 29대에 가깝다는 이유로 20/50대 인스턴스를 실제 Leipzig의 수요로 바꾸지는 않는다.

### 4.2 구체적인 실패 사례: 도크 수 변경, 실행기 기술 제약, 완료 시각

Horváth & Kis(2025) §4의 독립 재현은 원래 도크 6개를 가진 64 인스턴스와 도크 100개로 변경한 완화 문제에서 은/동메달 알고리즘을 비교하였다. 수정된 데이터에서 점수가 각각 95% 및 88% 더 좋았다고 보고했으며, 기존 Zhou et al.(2024)의 해당 두 알고리즘 집계와 변경본이 일치한다고 밝혔다. 차량 수가 5대로 도크 수보다 작은 그룹 1~2에서는 변경의 효과가 없었다. 이는 후속 저자들이 수행한 검증 결과이며 이 보고서에서 독립 재실행한 것은 아니다. https://link.springer.com/article/10.1007/s12293-025-00462-6

또한 은메달 알고리즘이 그룹 2의 8개 중 7개에서 시뮬레이터의 기술적 제약으로 실패하여, 후속 연구는 해당 사례의 simulate_environment.py 128~130행 제거를 공개했다. 금메달 알고리즘은 시간 제한에 따른 비결정성 때문에 정확 재현 대상으로 선택하지 않았다. 도크 완화와 이 기술 수정은 같은 종류의 변경이 아니며 둘 다 명시적으로 기록해야 한다. 원 대회 배송 완료 시점은 차량의 배송 공장 도착 기준으로 점수가 계산되는 반면, 비판 대상 논문의 수식은 하역 종료를 사용한다는 지적도 있다. https://link.springer.com/article/10.1007/s12293-025-00462-6 §3~4.

[제안] TAKT에서는 점수용 원 작지 완료와 별개로 입고 가능 시각을 반드시 실제 엔진의 하역/검수 후 재고 반영 이벤트에 맞춘다. 차량 v가 공장 f에서 점유하는 구간 [a_vf,b_vf)를 기록하고

$$
\sum_v \mathbf 1\{a_{vf}\le t<b_{vf}\}\le D_f(t)
$$

를 모든 틱에서 점검한다. D_f는 현행 엔진의 도크 수이며 외부 차량도 동일 합에 포함된다. ICAPS 도크 6이라는 수를 TAKT에 주입하라는 권고가 아니다.

회귀용 팔은 (a) 원본, (b) 도크 무제한 완화, (c) 도크 원상 복구, (d) 동일 도크에서 외부 차량을 한 대 추가한 파생 시나리오다. (b)는 결함 감지 진단에만 쓰며 실제 승패에서는 제외한다. 완료의 정의도 도착/하역/작지 완료를 별도 사건으로 검사한다. **공개 데이터 활용의 가장 중요한 교훈은 같은 코드나 같은 시드보다 같은 제약과 같은 평가기의 보존이다.**

### 4.3 D07: DPDP-LIFO 후속 재현 자료

J. Du, Z. Zhang, X. Wang, H. C. Lau (2023), A hierarchical optimization approach for dynamic pickup and delivery problem with LIFO constraints, Transportation Research Part E 175, 103131, https://doi.org/10.1016/j.tre.2023.103131 . 공개 저자 저장소 https://github.com/123zhangzq/TRE2023DPDPLIFO .

- ICAPS 2021에서 가져온 41개 인스턴스와 무작위 생성 16개, 총 57개를 제공한다는 README 확인. factory_info.csv, route_info.csv, ICAPS2021/, Random/, results/를 확보할 수 있다.
- 팔레트 표준화: README의 demand = q_standard + 0.5 q_small + 0.25 q_box. 단위는 표준 팔레트 환산량이다. 예시 1+0.5×2+0.25×1=2.25가 아니라, README 예시의 q_standard=1, q_small=2, q_box=1에서 **산술값 2.25**이다. 공개 README 검색 결과에 demand 1.75라고 표기되어 있으므로 실제 CSV 및 논문 원 수식을 대조하기 전 변환기에서 자동 신뢰하지 않는다. 이는 README 표의 잠재적 예시 불일치이지 모든 데이터 행에 오류가 있다는 주장은 아니다. 출처: https://github.com/123zhangzq/TRE2023DPDPLIFO .
- 라이선스: 확인한 저장소 목록에서 명시적 LICENSE not found; 공개 파일 다운로드가 상용·재배포 허가는 아님. solver 전체 소스 및 파일별 바이트 not found.
- 검증: 적재 수량과 순서, LIFO, 차량 배정의 계측 및 기존 해 비교. 미검증: 가격, 수락, 실제 OEM 부품 사용가능 시간. 본래 ICAPS 인스턴스 64개 전체와 동일 데이터로 계산하지 말고 선택된 41개라는 분모를 명시한다.

## 5. 동적 주문 및 온라인 의사결정의 재현 패키지

### 5.1 D04: RinSim / PRIMA 2015

Rinde R. S. van Lon, Tom Holvoet (2015), Towards systematic evaluation of multi-agent systems in large scale and dynamic logistics, PRIMA 2015, LNCS 9387, 248–264, https://doi.org/10.1007/978-3-319-25524-8_16 ; 저자본 https://lirias.kuleuven.be/bitstream/123456789/512404/1/van-Lon%2C-Holvoet-2015-Towards-systematic-evaluation-of-multi-agent-systems-in-large-scale-and-dynamic-logistics.pdf . 논문 참고문헌 9~13에 데이터와 실행코드의 고정 DOI가 있다.

| 자산 | 원본 접근 |
|---|---|
| 시나리오 데이터 | https://doi.org/10.5281/zenodo.27364 |
| 생성기 v1.0.0 | https://doi.org/10.5281/zenodo.27362 ; https://github.com/rinde/pdptw-dataset-generator |
| 논문 코드와 결과 | https://doi.org/10.5281/zenodo.27365 |
| RinSim v4.0.0 | https://doi.org/10.5281/zenodo.27360 ; https://github.com/rinde/RinSim |
| RinLog v2.0.0 | https://doi.org/10.5281/zenodo.27361 ; https://github.com/rinde/RinLog |

논문은 3가지 동적 수준 × 3가지 긴급도 × 3가지 규모 × 50 반복 = 1,350개 시나리오를 제공한다. 8시간, 규모 1/5/10에 대해 240/1,200/2,400 주문 및 10/50/100 차량, 긴급도 5/20/35분, dynamism 0.2/0.5/0.8이다. 10×10 km 평면, 차량 50 km/h 고정, 픽업·배송 서비스 각 5분, JSON 시나리오 시간 ms, 거리 km. 데이터 생성이 확률적이므로 dynamism은 목표 주변 ±0.01 bin으로 선택된다. 출처: van Lon & Holvoet (2015) §4.2 및 표 2, 위 저자본.

RinSim은 van Lon, Holvoet (2012), IEEE SASO, 231–232, https://doi.org/10.1109/SASO.2012.41 ; 공식 라이선스 Apache 2.0, https://rinsim.rinde.nl/about/ . RinLog도 Apache 2.0, https://github.com/rinde/RinLog . 시나리오 생성/긴급도 계측은 https://rinsim.rinde.nl/design/scenario-util/ 를 참고한다. Zenodo 개별 레코드 직접 접근에 실패했으므로 각 아카이브의 실제 다운로드 성공, 데이터 라이선스, 파일 크기와 생성기 릴리스별 LICENSE는 not found. 도구 코드의 Apache 라이선스를 데이터에 자동 적용하지 않는다.

검증 가능: 정해진 외생 주문 스트림의 반복, 긴급도/규모에 따른 배차 성능, 주문의 미래 노출 방지, 병렬 반복. 검증 불가: 트럭로드 시장, 장기 운행과 운전자 휴식, 공장 정지. 모델 자체의 명백한 데이터 오류 not found; 합성 좌표와 일정 속도가 현실 혼잡을 재현하지 못하고, 종료조건도 원 논문에서는 운영시간 이후 모든 차량의 복귀이므로 TAKT 고정 종료와 다르다. 원 데이터에서 호출 공급 스트림은 별도 생성해야 한다.

관련 재현 코드: van Lon, Ferrante, Turgut, Wenseleers, Vanden Berghe, Holvoet (2016), Measures of dynamism and urgency in logistics, EJOR 253(3), 614–624, https://doi.org/10.1016/j.ejor.2016.03.021 ; https://github.com/rinde/vanLon16-EJOR-code . README의 Java 7/Maven 의존성과 많은 PC에서 수행한 원 실험이라는 제약을 고려한다. 코드/데이터의 구체 라이선스와 전체 소요시간은 not found; 설치를 이 보고서에서 수행하지 않았다.

### 5.2 D05: EURO meets NeurIPS 2022 VRP

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, The EURO Meets NeurIPS 2022 Vehicle Routing Competition, Proceedings of NeurIPS 2022 Competitions Track, PMLR 220, 35–49 (PMLR 표기 2022), https://proceedings.mlr.press/v220/kool23a.html .

- 공식 대회 https://euro-neurips-vrp-2022.challenges.ortec.com/ (직접 접근 502였으나 검색 색인과 GitHub 공식 구현 확인), 공개 quickstart https://github.com/ortec/euro-neurips-vrp-2022-quickstart .
- 200~1,000 고객, 비유클리드 실도로 이동시간 행렬, 각 고객의 수요·서비스 시간·시간창. 동적 변형은 시간 경과에 따라 새 요청을 공개. 정확한 파일 전체 개수/바이트와 현재 모든 비공개 평가 인스턴스 공개 여부 not found. https://github.com/ortec/euro-neurips-vrp-2022/blob/main/index.html
- 코드 MIT, 인스턴스 CC BY-NC 4.0. 상업적 TAKT 제품에 인스턴스를 그대로 번들하지 않는다. 공식 저장소의 LICENSE와 README 참조. https://github.com/ortec/euro-neurips-vrp-2022-quickstart
- controller.py, environment.py, solver.py, baselines, instances, results, final_results.ipynb, 논문/슬라이드 제공. 대회 점수로부터 실제 공장 비용을 추정하지 않는다. 정적/동적 점수가 서로 다른 문제라는 사실과 리더보드의 숨은 평가 인스턴스 조건을 보존한다.
- 참가팀 OptiML 재현 코드: https://github.com/N-Wouda/Euro-NeurIPS-2022 . 대회 전체 2위, 정적 1위·동적 3위; 시나리오별 미래 주문 표본을 이용해 현재 출발/보류 결정하는 정책 및 benchmark_dynamic.py 제공. 해당 팀 저장소의 별도 라이선스/전체 파일 크기는 이번 확인에서 not found.
- 알려진 개별 데이터 오류 not found. 그러나 현재 공개 코드의 baseline score와 당시 hidden test 결과가 동일 분모/동일 입력인지 확인 없이 비교할 수 없다. VRPTW는 모든 고객의 단일 방문과 시간창을 다루며 자동차 입고에서 필요한 픽업-배송 페어, 도크·부품재고·콜아웃 계약은 확장 필요.

[제안] 원형의 controller/solver 분리를 TAKT의 독립 판정 구조에 이용한다. 각 시점 t에서 정책은 I_t(현재 관측 및 과거 정보)만 받고, 외생 수요/공급 실현 경로와 미래 가격은 평가기만 가진다. 동일 I_t와 정책 난수에서 서로 다른 미래만 교체했을 때 첫 행동이 동일해야 한다.

$$
I_t(\omega)=I_t(\omega')\Rightarrow \pi_t(I_t(\omega))=\pi_t(I_t(\omega')).
$$

이는 정보 누출의 단위 테스트다. 미래 요청 샘플을 사전 관측된 실제 미래 요청과 혼동하지 않는다.

### 5.3 D06: 국내 연구진의 동적 픽업·배송 데이터

Dongjin Jeong, Junjae Chae (2024), Problem data for Dynamic Pickup and Delivery Problem (DPDP), Mendeley Data v1, Korea Aerospace University, https://doi.org/10.17632/5h526jk8j9.1 ; https://data.mendeley.com/datasets/5h526jk8j9/1 . 논문 연결의 정확한 저널/권호 not found.

- Download All, CC BY 4.0, van Lon & Holvoet(2015) 데이터를 변환. 한 replication 폴더가 한 시나리오이고 360 주문 JSON. Timely ratio, Dynamism, Rep에 따라 구성. 전체 반복수 및 다운로드 파일 크기는 not found.
- currOrder, vehicleList, prevOrderList, vehicleScheduleList, vehicleLocation 필드를 제공한다. 저장소 설명은 연구 사용에 currOrder를 사용하도록 안내한다. 기존 vehicleScheduleList를 다른 정책의 정답이나 미래 정보로 사용하지 않는다.
- Within 주문은 요청 시각까지 도착, Timely 주문은 정확한 요청 시각에 도착이라는 데이터 정의가 서로 다르다. TAKT의 사용자 OTIF는 작지 납기까지 완료하는 지표다. 별도의 정확시각 서비스 목표를 원 장부에 몰래 추가하지 않는다.
- 명시적 오류 보고 not found; 원형은 합성/파생 데이터이며 시장 원자료가 아니다. https://data.mendeley.com/datasets/5h526jk8j9/1

## 6. 실제 시장 공개 데이터 — 가격과 공급 부족은 어느 정도 관측되는가

### 6.1 M01: USDA 냉장트럭 시장

USDA Agricultural Marketing Service, Agricultural Refrigerated Truck Quarterly Datasets, https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets ; 공식 Open Ag Transport Data https://agtransport.usda.gov/ . 최근 주 보기 https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr ; 분기 OD 요금 보기 https://agtransport.usda.gov/Truck/Quarterly-Refrigerated-Truck-Rates-by-Origin-Desti/qm5q-5r5f .

| 항목 | 확인된 메타데이터 |
|---|---|
| 확보 | USDA 포털 CSV/데이터 내보내기 및 XLSX 보고용 자료 링크; 분기 OD는 OData 연결 안내 |
| 크기 | 2026-11-19 갱신으로 색인된 최신 주 보기 85행 × 14열. 최신 주는 전체 데이터가 아니며 고정 다운로드 시점 필요 |
| 기간 | year 필드 설명 2000년부터 현재; 모든 지역·품목에 완전한 연속 행이 있는지는 not found |
| 변수 | date, region, origin, destination, distance(마일), commodity, weeklow, weekhigh, midpoint, rpm, availability 등 |
| 라이선스 | 공식 공공 접근 확인, 해당 보기의 개별 재배포 라이선스 문구 not found; 미국 정부 저작물 일반 규칙 https://www.usa.gov/government-works (제3자 자료 여부 별도 확인) |
| 알려진 커버리지/편향 | 모든 품목·기점의 출하량을 보고하지 않음, 48~53ft의 일반 적재량 기준, 일부 운송 형태/추가비 제외. 냉장 농산물 시장 |

출처: 위 USDA 공식 설명 및 포털 메타데이터. USDA 메인 데이터셋 페이지 직접 열기는 403이었고 검색 인덱스에서 상세 정의를 확인했다. 실제 CSV 전체를 다운로드해 통계를 재계산한 것은 아니다.

요금 필드의 명시된 정의:

$$
m=(r_{\rm low}+r_{\rm high})/2,\qquad rpm=m/d_{\rm mile}.
$$

m은 주간 최저/최고 운임의 중간값 USD/load이고 rpm은 USD/mile이다. 평균 낙찰 운임과 동일하다는 뜻은 아니다. 가용 등급 1=surplus, 2=slight surplus, 3=adequate, 4=slight shortage, 5=shortage. 출처 https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr ; https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets .

[제안] 이 자료는 가격과 부족 등급을 같은 시점의 OD/지역 자료로 결합하는 파서, 공급 부족 국면의 가격 스트레스 생성, 관측 누락 처리의 좋은 대조 자료다. 동일 region/commodity/week로 그룹을 정의하되 destination별 반복 가용 등급을 독립 차량 표본으로 세지 않는다. 단, 등급 4를 수락률 0.2 또는 가용 4대로 매핑하지 않는다. 그러한 보정의 분모와 실측 근거는 **not found**.

### 6.2 M02: BTS의 DAT 스폿 운임 시계열

Bureau of Transportation Statistics, Truck Spot Rates Jan 2015–Oct 2023, Transportation Statistics Annual Report Figure 4-21, DAT Freight Analytics (2024년 5월 기준), https://www.bts.gov/browse-statistical-products-and-data/info-gallery/truck-spot-rates-jan-2015-oct-2023 .

- 공식 페이지의 Excel 링크 F4-21-Truck-Spot-Rates-Jan-2015-Oct 2023.xlsx, 164.06 KB; 2015-01~2023-10. 다운로드 표시는 확인했다. 정확한 행 수, 관측 빈도/각 계열과 결측은 직접 파일을 읽기 전 not found.
- DAT 유래 자료라 정부 웹사이트에 게시되었다는 이유만으로 CC0를 부여하지 않는다. 제3자 데이터에 대한 별도 재배포 라이선스 not found.
- 알려진 메타데이터 결함: 확인한 페이지의 Figure 대체텍스트는 트럭 스폿 운임 제목과 달리 미시시피강 곡물 바지선 운임을 묘사한다. 실제 Excel 열/단위와 보고서 Figure 4-21을 검증해야 하며 대체텍스트를 데이터로 사용하지 않는다. https://www.bts.gov/browse-statistical-products-and-data/info-gallery/truck-spot-rates-jan-2015-oct-2023
- 실제 스폿 운임의 과거 변화 시나리오에 유용. 출발·도착별 긴급 견적, 모든 요청/거절, 동시에 공급 가능한 차, 견적의 유효기간 및 취소비는 not found.

[제안] 실제 파일의 한 일관된 계열 P_t를 선택하고 가격 충격을

$$
I_t=P_t/P_{\rm ref},\qquad r_t=\log(P_t/P_{t-1})
$$

로 만든다. P는 양의 동일 단위 운임, I는 무차원 비율, r은 로그 변화다. P_ref는 학습 기간 기준으로 고정한다. 지수가 1.2라는 것은 해당 계열의 기준 대비 20% 상승이지 TAKT 호출료나 계약 대비 프리미엄 20%라는 뜻이 아니다. USD/mile을 EUR/km로 바꾸려면 환율·거리 단위 및 포함 항목이 필요하며 장부 비용단위 환산 근거는 not found.

### 6.3 M03: TIMOCOM 유럽 운송 시장

TIMOCOM 공식 Transport Barometer https://www.timocom.co.uk/services/transport-barometer?baid=1602241354133656%3A1 ; 2026 Q3 보고 https://www.timocom.co.uk/blog/timocom-transport-barometer-report-q3-2026 ; 2026-07-15 보고 https://www.timocom.co.uk/company/newsroom/high-energy-prices-declining-truck-capacity-831374 .

확인 범위는 46개 국가의 국내외 노선에 대해 플랫폼에 게시된 화물과 차량 적재공간 제공의 비중이다. 2026 Q3 업체 보고는 유럽 화물 비중 78~84%, 차량 공간 게시 건수 전년 동기 대비 2.7% 감소, 전분기 대비 4.8% 증가라고 기술한다. 사업자 자체 집계이며 독립 검증된 시장 전수 데이터가 아니다.

$$
B=\frac{n_{\rm freight\ posts}}{n_{\rm freight\ posts}+n_{\rm vehicle\ space\ posts}}.
$$

B는 게시 비중의 해석용 정의다. 예컨대 B=0.84이면 게시물 구성상 84:16이라는 의미이지, 84%의 긴급 요청이 실패한다거나 16대의 차량이 호출 가능하다는 의미가 아니다. 업체의 개별 중복 제거 방식, 확정 차량 ID, 시장 커버리지, 실패한 매칭, 실제 도착분포와 벌크 원시 파일은 not found. 공개 자료를 웹/보고서로 열람할 수 있으나 기계 수집·재배포 허가 및 라이선스는 not found. 사용 가능 범위는 관측된 유럽 시장 국면의 보조 설명과 스트레스 방향뿐이다. 지역별 구체 차량 가용을 보정할 수 없다.

### 6.4 M04: 공공 수송 활동 데이터로 비교 지역과 수요를 점검

| 기관/자산 | 확보 방법·크기 | 라이선스 | 검증 범위 및 알려진 제한 |
|---|---|---|---|
| Destatis/BALM 독일 truck toll mileage | https://www.destatis.de/EN/Service/EXSTAT/Datensaetze/truck-toll-mileage.html ; GENESIS 42191-0001 월간, 42191-0010 지역 월간; 지역 계열 2008-01부터, 독일 전체 2005-01부터: https://www.destatis.de/EN/Themes/Economic-Sectors-Enterprises/Industry-Manufacturing/truck-toll-mileage-index-for-laender.html | Data Licence Germany 2.0, https://www.destatis.de/EN/Service/OpenData/opendata-einleitung.html | 지수는 4축 이상 차량의 통행료 대상 주행 활동, idle fleet/수락률 아님; 일간 실험 조정과 월간 공식 계열 직접 비교 주의 |
| Eurostat Road freight | https://ec.europa.eu/eurostat/web/transport/information-data/road-transport ; 예시 road_go_ta_dctg 2008–2025, 318,012셀(2026-07-30 갱신 표기) https://doi.org/10.2908/road_go_ta_dctg | 해당 표의 별도 라이선스 이번 확인 not found | ton, tkm, vehicle-km, 운행건수. 등록국 표본조사, 발표 지연; 차가 적재되지 않고 특정 공장 근처에 대기하는지 불명 |
| US BTS/FHWA Freight Analysis Framework 6 | https://www.bts.gov/faf ; 2022 기준 regional CSV 20 MB, state CSV 7 MB, 42 품목 | 공식 카탈로그 정부저작물 링크: https://catalog.data.gov/dataset/freight-analysis-framework | Spartanburg 주변의 OD/품목/운송수단 규모 점검. CFS 등에서 추정된 집계이며 화주 계약/차량 실시간 가용은 없음; 제약 https://www.bts.gov/faf/faqs |
| US Commodity Flow Survey | https://www.bts.gov/cfs ; 2022 PUMS 공개, 약 165,000 사업장 대상 조사 | 공개 파일의 구체 라이선스/행수 not found | 화물 품목, 중량, 가치, OD, 운송수단. 표본·범위와 FAF 차이; tender 가격/거절과 실제 호출 요청 아님 |
| Japan Mikawa 및 Korea Asan의 긴급 FTL | 지역별 개별 호출·견적·수락·노쇼·도착 로그의 공개 파일 | not found | 이번 검색에서 검증 가능한 원자료 not found; 통계가 없다는 일반적 단정은 아님 |

독일 연구 근거: Michael Cox, Jürgen Triebel, Stefan Linz, Claudia Fries, Luis Federico Flores, Andreas Lorenz, Daniel Ollech, Andreas Dietrich, Julian LeCrone, Karsten Webel (2020), Daily truck toll mileage index based on digital process data from Toll Collection System, WISTA 4/2020, https://www.destatis.de/EN/Methods/WISTAScientificJournal/Downloads/truck-toll-mileage-index-042020.html . 독일 지수는 산업 활동을 조기에 측정하는 데 이용되는 지표다. 유럽 교통량이 높다는 사실만으로 특정 공장 호출 성공률이 낮다고 주장하지 않는다.

### 6.5 상업 데이터와 공개 주장에 대한 별도 보류

DAT iQ·SONAR·IRU/Ti/Upply는 기존 보고서에 이미 수록되어 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md . 추가로 SONAR NTI 방법 안내 https://gosonar.com/national-truckload-index 는 현재 및 과거 지수 접근에 SONAR/API 고객 경로를 안내한다. 공개 전체 거래 파일·라이선스·비용 not found. 게시 운임 지수와 실제 긴급 차량 가용을 구분한다.

검색 중 유럽 스폿 요금 및 트럭 게시 데이터라고 주장하는 개인 업로더 자료 https://huggingface.co/datasets/k4cperg/european-road-freight-spot-rates 도 발견했다. 직접 열기 캐시 실패, 원시 제공자·관측/합성 여부·재배포 권한·중복 제거·실제 체결 여부를 확인할 수 없었으므로 신뢰된 증거 목록에서 제외한다. 표에 표시된 행 수나 운임도 본 보고서의 사실 근거로 사용하지 않는다. [not found] 검증된 출처와 라이선스. 단순히 공개 사이트에서 파일 이름이 검색되었다고 실제 시장 데이터로 채택하지 않는다는 판단이다.

## 7. 공개 자산을 사용한 2단계 조달 모델의 검증 명세

[제안] 기존 보고서 §3·7의 모형을 반복 설명하기보다는 어떤 입력을 어디에서 확보하고 어떤 시험으로 반증할지 연결한다. 기존 장부와 법규를 유지한다. 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md ; 사용자 프로젝트 00-PROJECT-BRIEF.md(내부, 공개 URL 없음). Leipzig H=24,780틱, 틱 30초, 약 8.604일. 기존 장부 및 정시율 수식:

$$
C_{\rm ledger}=C_{\rm stop}+C_{\rm late}^{\rm close}+C_{\rm own}+C_{\rm inv}+C_{\rm other}+C_{\rm call},\quad
C_{\rm stop}=\sum_{f,t}c_f I_{ft},
$$

$$
C_{\rm late}^{\rm close}=\sum_{j:T_j\le H}w_jq_j[T_j-d_j]_+,\qquad
OTIF=\frac{\#\{j:d_j\in[0,H],T_j\le d_j,\mathrm{closed}\}}{\#\{j:d_j\in[0,H]\}}.
$$

I는 현행 정지 지표, c는 비용/틱, j는 작지, q는 개수, d/T는 납기/완료 틱, w는 비용/(개·틱)이다. 종료 경계는 기존 엔진과 동일하게 구현한다. 외부 운송료는 신규 지출 계정이되 기존 중복 계정이 없도록 대사한다. 기존 지각 정의의 말기 미완료 비용 누락은 고정 장부를 바꾸지 않고 별도 감사한다.

### 7.1 소유/전용/스폿 데이터 분류와 관측 시점

| 유형 | 1단계 구매 | 2단계 실제로 알 수 있는 정보 | 데이터 원천 |
|---|---|---|---|
| Owned | 보유 수 N=29+k, 기간 고정비 F_H | 위치, 잔여 근무시간, 가동·정비·도크 상태 | 내부 차량/장부; D01 정적 비용 대조 |
| Dedicated charter/reserve | 계약 슬롯 M, 예약료 G, 최소 보장 및 SLA | 예약 요청, 응답, 계약상 가능 차량, 유효 가격/제약 | 실제 계약·배차 로그 not found; Schenker의 FCT는 비교 구조만 참고 |
| Spot | 시장 공급을 보유하지 않음 | 요청 시 알려진 조건, 받은 유효 견적; 수락·노쇼·도착은 미래 사건 | M01~03 집계 대리자료, D03 가상 확률; 현지 원자료 not found |

근거: Ghilas et al.(2022) https://doi.org/10.1016/j.ejdp.2022.100022 ; Acocella & Caplice(2023) https://doi.org/10.1111/jbl.12333 ; D01 https://doi.org/10.34894/FYJJ9N . 요청과 확정 수락을 별도 기록한다. Booking lead time = 희망 픽업−요청 발송, response delay = 확정/거절 응답−요청, physical lead time = 실제 재고 반영−요청. 견적 도착 시각, 견적 만료, 실제 청구, 화주/운송사 취소·타임아웃도 분리한다. 실제 계약의 취소 금액/분포는 not found. 요청 시에는 이미 알려진 견적, 기존 계약조건, 공시 시장자료만 사용한다.

### 7.2 확률적 재조달과 용량

$$
\min_{k,M,\pi}(29+k)F_H+G_H(M)+E_\omega[Q(N,M,\pi;\omega)]
$$

$$
Q=C_{\rm own,var}+C_{\rm stop}+C_{\rm late}^{\rm close}+C_{\rm inv}+C_{\rm other}+C_{\rm call}.
$$

N, M는 사전 결정, 정책 π는 시간별 관측에만 의존한다. 외부 시장 상태 ω에는 외생 충격과 가용 차종, 지역별 공급, 가격, 응답 및 취소가 포함된다. F_H는 기간 전체 고정 보유 비용/대, G_H는 예약료, 둘 다 동일 회계 단위. 실제 가용 K_z(t) 차량 슬롯은 유한하고 이미 다른 화물에 확정된 슬롯을 제외한다. 외부 차량 v의 실제 운행점유를 b_vzt라 하면

$$
\sum_{v\in z}b_{vzt}\le K_z(t)+M_z(t)
$$

에서 예약 슬롯과 시장 슬롯은 서로 배타적으로 등록한다. 같은 차량을 두 풀에 넣는 경우 이 합은 중복되어 무효다. 점유는 계약·배차/이동/서비스/계약 종료의 자원 정의에 따라 구간 전체를 차지하며 요청 시점에 바로 반환하지 않는다. 각 요청 r의 실제 입고 성공은

$$
Y_r=1\{A_r=1,\ X_r=0,\ t_{r,\rm usable}\le t_{r,\rm need},\ \text{physical feasible}\}.
$$

A는 수락, X는 수락 후 취소/노쇼, need는 요청 시점에 알려진 필요 기준(사후 실제 필요 시각도 별도 기록), usable은 실제 재고 반영. K_z, 지연·가격·수락의 결합분포를 D03 가상 입력으로 시험하되 M01~03의 집계 지표로 추정값을 꾸며내지 않는다. D02의 도크 제한 및 기존 차량 법규는 동일 적용. 유럽의 관련 기준: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231 . 타 판은 기존 제약의 정확한 버전을 유지하며 변경이 필요하면 별도 법규 검증 과제로 둔다.

### 7.3 가격을 지불할 수 있는 영역의 독립 계산

A=29+k 상시 소유, B=29+유한 외부 호출. 짝별 장부 차이:

$$
\Delta C_i=C_{B,i}-C_{A,i}=G+U_i-kF_H+\Delta V_i+\Delta S_i+\Delta L_i+\Delta O_i .
$$

U는 실제 콜아웃 및 실패·취소 비용, V 가동비, S 정지, L 기존 마감지각, O 기타. 이 식은 회계 항등식(제안)이다. 호출 수가 고정된 국소 시험에서 균일 가격 P가 청구 건수 A_bill에 곱해지는 경우

$$
P_{\max}=\frac{kF_H-G-E[U_{\rm other}+\Delta V+\Delta S+\Delta L+\Delta O]}{E[A_{\rm bill}]} .
$$

분모가 양수이고 정책/수락 확률이 가격에 따라 달라지지 않는 국소 계산만 해당한다. 그 외 각 가격에서 다시 시뮬레이션한다. 실제 P_max 및 현실적인 수락과 가격의 결합 경계: not found. D01/03으로 식의 비용·확률 산술을 검산할 수 있지만, Schenker의 €/km 또는 USDA USD/mile을 동일 TAKT 비용단위로 임의 변환하지 않는다.

## 8. 재현 패키지 제안: 동일한 엔진이 아니라 독립 판정으로 시작

### 8.1 단계별 입수와 실행

| 문 | 실행 자산 | 통과 조건 | 실패 시 해석 |
|---|---|---|---|
| V0 원본 | DOI/저장소 파일의 버전, SHA256, LICENSE, 원문 표 | 파일 해시·스키마·분모 확정; 미확인 라이선스는 격리 | 자료 채택 보류, 수치 추정 금지 |
| V1 정적 | D01 및 Schenker 변환 유사본 | 수량/비용 정확 대사, 알려진 해와 같은 제약에서 비교 | 외주 계정/수량 변환 결함 |
| V2 물리 | D02 원 benchmark/evaluator 및 D07 | 도크/적재/순서/차량 제약; 종료 차이는 분리 | 물리 모델이 잘못됨; 도크 100 진단은 채택 무효 |
| V3 확률 | D03의 81 시나리오, 가상 공급/취소 파생 | 실패 건 물량 보존, 청구/대체 자원 비용, 수락/실입고 분모 | 외부가 무료 또는 자동 성공하는 버그 |
| V4 온라인 | D04/D05/D06 | 정책이 미래 요청을 모름, 같은 요청 스트림, 독립 평가기 | 선택 편향 또는 RNG 소비 순서 문제 |
| V5 실측 | M01~04 대리 지표 + 실제 현지 로그 | 실측 지역/시간/차종별 현실 영역, 견적·실패·실제 입고 | 보정 불가: 현실 경제성 보류 |
| V6 TAKT | 29 및 29+k 기준판과 호출 팔 | 같은 기존 장부·수요·법규·도크·판정 계약 | 개선 없음 또는 불확실; 아래 반증 판정 |

V1~V4의 공개 파일은 독립 시험장에서 사용하고 기존 공장 판의 외생 수요를 덮어쓰지 않는다. V5의 관측 시장 지표를 그대로 생산 수요로 사용하는 것도 금지한다. 전체 공개 자산의 해시/실행 로그는 이번 조사에서 생성하지 않았으므로 위 표는 실행 계획이다.

### 8.2 매니페스트와 시험 데이터의 최소 요건

[제안] 향후 별도 구현 변경에서 원본/변환/실행/판정 아티팩트를 고정한다. 원본 접근 URL, DOI, 저자/버전, 다운로드 시각, 라이선스/사용 목적, sha256, 압축 파일 크기, 행 수, 누락/중복, 원본 필드 단위, 변환기 버전과 씨드, 원본 및 변환 스키마, 원 평가기/TAKT 평가기의 버전을 기록한다. 원 자료 라이선스가 확인되지 않으면 경로와 출처만 저장하고 파일 재배포는 하지 않는다.

추천 테스트 ID(신규 제안):

| ID | 입력 | 독립 기대 결과 |
|---|---|---|
| T01 | q=10, 외부 배정 10, 거절 | 실제 입고 0, 미인도 10; 작지 수요 불변 |
| T02 | 동일 차량 1대에 두 요청 동시 예약 | 하나만 점유 가능; 다른 요청 대기/거절 |
| T03 | 수락 후 취소, 취소비 발생 | 원 화물과 비용 보존, 재요청 ID 연결 |
| T04 | 원형 도크 6 vs 완화 도크 100 | 공개 후속 논문과 같은 유형의 비교; 평가기 다르면 일치 주장 금지 |
| T05 | 도착 t, 하역 t+δ | 도착만으로 재고 증가하지 않음 |
| T06 | 외부 차량 기사 잔여시간 부족 | 기존 법규에 따라 휴식 또는 거절, 위반 수 증가 금지 |
| T07 | 출발 뒤 H에서 미배송 | 운송 중 재고와 의무 유지, 마감 지각 누락 별도 감사 |
| T08 | 가격을 0/높은 값으로 변경, 실제 운행 경로 고정 | 비용 차이 = 인보이스 변화; 음의 운임이나 무료 실패는 의도적 진단만 |
| T09 | 0 외부 공급, 요청 비용·대기 효과도 0 | 29대 baseline과 외생 수요/물리/비용 동일 |
| T10 | H 이후 동일 상태 저장·복원 | 장부 및 외생 스트림의 재생 가능, 원 평가기 H 고정 |

위 숫자는 테스트용 임의 입력이다. 실제 시장 계수로 사용하지 않는다. D02/D03의 실패 대응 및 도크 사례와 직접 연결되는 구조 테스트의 근거: https://doi.org/10.1007/s12293-025-00462-6 ; https://github.com/DimitraTriantali/Probabilistic-Crowdshipping-Model-for-Last-Mile-Delivery/tree/64a160ea27976dd15d6a9a6a4b97ac2e41ef3fc9 .

### 8.3 현지 데이터 요청 명세와 분모 감사

공개 시장 자료가 제공하지 않는 필드는 실측 대상으로 남긴다. 아래 표는 신규 데이터 계약 제안이며 기존 보고서의 상세 로그 스키마를 축약하는 대신, 공개 데이터에서 채울 수 있는지 판정한다.

| 필드 집합 | 공개 자료로 채울 수 있는가 | 필요한 원본 |
|---|---|---|
| 화물의 ID, 요청·희망 픽업·필요 납품시각 | D02/D06의 시험용 주문만 가능 | OEM 화주/운송관리시스템의 모든 요청 |
| 견적 유효기간, 가격 유형, 화물 장비/계약 자격 | not found | carrier/broker firm quote와 계약 |
| 응답 없음·거절·가격 초과·취소 주체 | D03 가상 확률만 가능; TL 연구 논문은 구조만 | 모든 tender 시도와 운송사 응답 |
| 실제 차량 ID, 초기 위치, 잔여 운전시간, 예약 중 점유 | D02의 모의 차량 상태만 가능 | 차량/운송사 dispatch 및 운전자 적격성 |
| 실입고, 수량, 도크 대기, 미납품 | D02의 물리 흐름 시험; 실제 공장 not found | yard/dock/WMS 입고 및 실패 로그 |
| 견적가, 인보이스, 부대료, 취소료 | M01/M02 집계 가격, 실제 요청별 값 not found | 실제 지급/미지급 원장과 계약 |
| 외부 경쟁 수요, 실제 동시 가용 K_z(t) | M01 등급/M03 게시 비중뿐 | 시간·지역·장비별 중복 제거된 공급 및 이미 확정 슬롯 |
| 위기와 시장 상태의 상관 | 공개 자료에 두 사건을 결합한 현지 데이터 not found | 생산·재고 위기/외부 조달 시각의 공동 기록 |

[제안] 요청을 보내기 전의 적격 위기 수까지 기록하여 정책이 쉬운 화물만 골라 호출하는 선택 편향을 파악한다. 수락률과 유효도착률:

$$
\hat p_{\rm accept}=\frac{n_{\rm accepted}}{n_{\rm eligible\ tender}},\quad
\hat p_{\rm useful}=\frac{n_{\rm usable\ on\ time}}{n_{\rm valid\ request}},\quad
\hat p_{\rm cancel|accept}=\frac{n_{\rm carrier\ cancel}}{n_{\rm accepted}}.
$$

분모 0이면 NA. 응답 없음과 타임아웃은 원인별로 분리하되 유효 요청에서 제거하지 않는다. 요청 단위와 중복 재요청을 합친 shipment 단위를 따로 계산한다. 우측 검열된 요청은 종료 시점까지 확인된 상태와 아직 결과 불명인 상태를 구분한다. 성공 건만의 운임 분포는 거절된 경우의 미관측 견적을 대신하지 않는다. 신뢰구간 산출 시 같은 운송사·같은 시장 주간/위기의 상관을 고려하여 군집 단위로 재표집하는 것을 제안한다.

## 9. 동일 외생 수요의 29대 짝 비교 및 반증

기존 프로젝트의 29→40대 수치와 15짝 결과는 내부 잠정 측정이며 새 외부 호출 비교가 아니다. 기존 29대 기준판의 운영정책/작지/초기 상태/차량 운전자 제약/도크 및 장부를 고정한다. 구체 판정 계약 수치 마진은 not found. 출처: 사용자 지시, 내부 00-PROJECT-BRIEF.md, 기존 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md .

| 팔 | 차량 | 추가 입력 | 판정 용도 |
|---|---|---|---|
| A0 | 29 | 없음 | 고정 기준 |
| A_k | 29+k, k=1..11 제안 | 동일 기간 고정·가동비 | 상시 증차 비용/서비스 곡선 |
| B_K | 29 | 유한 스폿 K, 수락/지연/가격/실패 경로 | 현실 시장 입력이 있을 때만 채택 비교 |
| C_M | 29 | 예약 전용 M, 예약비와 호출료 | 계약 보장 범위의 별도 비교 |
| X | 29 | K=0/모두 거절 또는 즉시 확정 | 0 공급·낙관 진단 전용 |
| R | 같은 보유차 | D01/D02/D03 파생 입력의 축소 독립 시험 | 실제 판의 점수와 섞지 않음 |

비용 비교는 A_k의 추가 고정+가동비와 B/C의 실제 예약·호출·부대비를 동일 H 및 회계 단위로 처리한다. 예산을 같게 한 팔의 서비스 비교와 실제 총비용 우위 비교를 분리한다. 각 팔 외생 작지/수량/납기/공급·교통 충격의 해시가 같아야 한다. 비교 정책의 난수 소비 순서가 외생 수요를 바꾸지 않도록 외생 사건별 난수 스트림을 분리한다. 공개 대회에서 controller와 solver를 구분한 사례 https://github.com/ortec/euro-neurips-vrp-2022-quickstart 및 독립 평가기의 중요성을 확인한 사례 https://doi.org/10.1007/s12293-025-00462-6 를 설계 근거로 한다.

$$
D_i=C_{B,i}-C_{A_k,i},\quad \bar D=\frac{1}{n}\sum_iD_i,\quad
s_D^2=\frac{1}{n-1}\sum_i(D_i-\bar D)^2,
$$

$$
CI=\bar D\pm t_{1-\alpha/2,n-1}s_D/\sqrt{n}.
$$

독립적인 시드 짝 및 적절한 평균 차이 분포에서 쓰는 짝 t 구간; 다른 조건에서는 짝 단위 재표집을 검토한다. 출처: 기존 보고서의 WSC 통계 참고 https://informs-sim.org/wsc90papers/1990_0066.pdf ; https://www.informs-sim.org/wsc04papers/009.pdf . OTIF 차이는 %p, 기존 장부 차이는 비용 단위 및 사전 정의된 상대 변화로 보고한다. 동일 실험 시드에서 29+k, B_K, C_M 비교를 실시한다. 파라미터 선택에 사용한 학습 시드와 검증 시드를 분리한다.

종료 감사 지표로, 원래 장부에 포함시키지 않은 경과 미청구 지각

$$
C_{\rm accrued,open}(H)=\sum_{j\ {\rm open\ at}\ H}w_jq_j[H-d_j]_+
$$

및 기한 초과 미완료 작지·수량·운송 중 재고·확정 인보이스 의무·외부 실패를 출력한다. 이 식은 기존 마감 장부의 별도 감사이며 새로운 장부 채택이 아니다. 호출 정책이 늦은 작지를 실제로 완료해서 지각비가 증가하는 경우도 숨기지 않는다.

현실 영역 R_real은 현지 관측의 수락/가격/리드타임/동시 용량/취소의 결합 범위로 사전 고정한다. 실제 자료 없이 가상 0~1 수락률, 여러 유한 K와 상대가격을 스트레스 시험할 수 있으나 현실 영역으로 부르지 않는다. 다음은 판정:

- 채택 후보: 확인 시드에서 기존 비용 경계와 OTIF 마진을 동시에 통과하고, 우위 주장에는 적절한 비용 차이 신뢰구간이 0 아래이며, 새 법규 위반/blocked 작지/숨은 외부 실패 없음.
- 해당 영역 내 반증: 충분한 검증·불확실성 평가 후 모든 현실적 실현 가능 호출 정책의 비용/서비스 조건이 실패하거나 실제 운임·성공률이 손익분기 가능 영역 밖임을 보인다. 점 몇 개의 비유의 결과만으로 전 영역 기각하지 않는다.
- 보류: R_real 자체 미확정, 자료 검열/결측, 비용·서비스 차이 불확실 또는 샘플 부족.
- 즉시 시험 무효: 무한/무료 외부 용량, 도크 변경, 실패한 요청의 수요 제거, 법규 우회, 미래정보 유출, 비용 종료 밖 이동, 외생 수요 불일치.

| 이번 보고서의 실제 비교 결과 | 값 |
|---|---|
| A0 vs A_k 원시 동일 시나리오별 고정·변동비 | not found |
| 실제 현지 유한 시장 R_real | not found |
| A_k vs B_K/C_M 새 짝 비교 총비용·OTIF·CI | not found (실행하지 않음) |
| 채택/반증 | 보류; 공개 재현 자산으로 우선 V1~V4 수행 가능 |

## 10. 조사 한계와 재사용 결정

본 조사는 공개 페이지와 텍스트 원문·저자 저장소의 확인을 중심으로 수행했다. 원 Schenker, MIT 리뷰, PRIMA 논문 및 Horváth–Kis PDF는 텍스트를 읽었고 페이지 이미지 요청은 캐시 실패했다. 후속 도크 연구는 출판사 HTML 본문으로도 대조했다. Dataverse DOI와 Zenodo 일부 레코드, USDA 공식 사이트, Wiley/ScienceDirect, Taylor & Francis 등 직접 접근 제한을 각 절에 밝혔다. 원자료 바이너리 다운로드·행 검산·벤치마크 코드 실행·TAKT 시뮬레이션은 수행하지 않았다. 명시적 라이선스가 없는 자료를 상업 재사용 가능하다고 판정하지 않았다. 이 보고서의 매니페스트, 가상 테스트 숫자, 우선순위, 모델 검증 순서 및 반증 계약 적용 방식은 제안이며 사용자 승인된 구현 변경이 아니다.

특히 공개 자료 부재를 실측값 0으로 표현하지 않고 not found로 기록했다. 지역별 실제 긴급 용차의 수락, 취소, 응답, 차량 도착, 가용대수 및 운임이 동일 요청 키에 결합된 데이터는 다섯 판 모두 not found. 현실 시장 조달 조건을 확정할 수 없어 경제성 자체는 아직 판정 보류한다.

## 11. 이 관점에서 우리 사례가 달라지는 점 → 출처

| 우리 사례에 적용할 변경/권고 | 지지 근거 URL |
|---|---|
| 최초 구현은 377개 부분 외주 재현 데이터로 수량·비용 검산, 경제성 승인과 분리 | https://doi.org/10.34894/FYJJ9N ; https://doi.org/10.1287/trsc.2019.0940 |
| 공장 물류 외부 차량의 물리 검증은 ICAPS-DPDP 독립 평가기·64 인스턴스 활용, 도크 완화 금지 | https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://doi.org/10.1007/s12293-025-00462-6 |
| 거절·유료 대체 처리의 기대비용은 81개 확률적 외주 시나리오와 별도 민감도 자료로 시험 | https://doi.org/10.1080/23302674.2025.2450051 ; https://github.com/DimitraTriantali/Probabilistic-Crowdshipping-Model-for-Last-Mile-Delivery/tree/64a160ea27976dd15d6a9a6a4b97ac2e41ef3fc9 |
| 동적 수요 스트림, 미래정보 차단, 반복·독립 평가기 시험을 분리 | https://doi.org/10.5281/zenodo.27364 ; https://doi.org/10.17632/5h526jk8j9.1 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 운임과 시장 공급 부족의 집계 국면은 USDA/BTS/TIMOCOM으로 보조 검증, 실제 호출 확률/대수로 환산 금지 | https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets ; https://www.bts.gov/browse-statistical-products-and-data/info-gallery/truck-spot-rates-jan-2015-oct-2023 ; https://www.timocom.co.uk/services/transport-barometer?baid=1602241354133656%3A1 |
| Schenker 수치는 정적 입찰 벤치마크로만, 기업 tender 원자료가 없는 문제는 현지 수집으로 해결 | https://doi.org/10.1016/j.ejdp.2022.100022 ; https://doi.org/10.1111/jbl.12333 ; https://doi.org/10.1177/10591478241277463 |
| 29대+유한 호출 vs 29+k는 동일 수요·장부·법규·도크와 확인 시드로 비교; 현실 영역에 적격 개선점 없으면 기각, 데이터 없으면 보류 | https://doi.org/10.1007/s12293-025-00462-6 ; https://informs-sim.org/wsc90papers/1990_0066.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md |
