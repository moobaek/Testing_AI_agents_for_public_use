---
id: Q129-webgpt-data
question_id: Q129
domain: logistics
source: webgpt-data
title: 야드 · 도크 순서 시스템 — 슬롯 준수와 라인 커버 중 무엇이 먼저인가
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q129 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 야드·도크 하역 우선순위 — 공개 데이터와 독립 재현 시험

- 조사일: 2026-11-29
- 대상: TAKT 자동차 물류 이산사건 시뮬레이션, 30초/tick, 유한 지평 약 8.6일.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q129/webgpt.md (master, blob 15068f0f964154825dc15f51ae5cd396c71d3956). GitHub 플러그인으로 읽었다. 기존 보고서의 제품 기능·업체 사례·일반적인 우선순위 수식 설명은 반복하지 않고, 실제로 재사용할 수 있는 입력, 비교 결과, 독립 실행 수단에 집중한다. Wirth–Emde와 Yang 등의 데이터는 선행 보고서에 있으므로 라이선스 확인 및 사용 경계 보완에만 사용한다.
- 검색 범위: Zenodo, Mendeley Data, Harvard Dataverse, 미국 교통부 ROSA P 및 OIG, 논문 출판사와 저자 원문, GitHub, 공개 라이브러리 문서. Deep Research 미사용.
- 증거 표기: [공개 입력]은 데이터 제공자가 설명한 파일과 필드, [계산 결과]는 저자의 모형 결과, [현장 관측]은 실제 관측값, [제품 명세]는 공식 문서가 명시한 기능, [제안]은 TAKT에 맞춰 만든 시험 설계이다. 공개 입력과 실행 검증, 실제 현장 타당화는 서로 다르다. not found는 이번 조사에서 확인하지 못했다는 의미이며 존재하지 않는다는 증명이 아니다.

## 1. 요약 및 우선 채택할 증거

자동차 공장의 실제 예약 슬롯, 도착 시각, 도크 선택, 화물 품목·수량, 가용 재고, 라인 수요, 결품 정지, 작업 지시 기한을 하나의 키로 연결한 공개 실측 자료는 **not found**. INFORM의 북미 사례는 시스템 기능을 입증하는 제품 자료이지 알고리즘이나 검증용 원시데이터 공개가 아니다. https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America

하지만 문제를 분리하면 제3자가 반복 시험할 수 있는 데이터가 상당히 많다. 다음은 이번 보고서의 새로운 우선순위(추천 순서이지 현장 효과의 순위가 아니다).

| ID | 자원 | 공개 규모 | 가장 중요한 검증 | 권리 |
|---|---|---|---|---|
| D1 | Torbali & Alpan 단일 입·출고 도크 | 60 입력, 168h | 도착 시각과 화물별 기한, FCFS/EDD 및 재고 정책의 조건별 차이 | CC BY 4.0 |
| D2 | 동일 연구진 다중 도크 | 5 도크 규모, 입·출고 2~20개씩 | 동시 배정·부하·다중 큐와 화물 기한 | CC BY 4.0 |
| D3 | Tadumadze et al. ITWS | 500 합성 인스턴스, 760.3 kB | 인력·도크 결합과 가변 처리시간 | not found |
| D4 | Ojha & Erera XDTS-W | 640 인스턴스, CSV 1,920개, 9.7 MB | 화물 흐름과 목적지별 기한, 최적화 비교 | CC BY 4.0(NLM 메타데이터) |
| D5 | Melián-Bastista et al. CDSP/CDAP | 8~50대씩, 4~30 도크씩 | 적합 배정·흐름 밀도·용량 스트레스 | CC BY 4.0 |
| D6 | Goodchild 시애틀 실제 배송 관측 | 대표 표 423 관측 × 26 변수; 20일 | 관측 자료 처리 및 체류시간 분포 | CC0 1.0 |
| D7 | Wirth–Emde 공장 구내 트럭 | 54개, 721.5 kB | 복수 도크 방문·가중 지각 | CC BY 4.0(NLM 메타데이터) |
| D8 | Yang et al. SimHGS | 72 인스턴스, 코드와 raw 결과 | 불확실 도착, 독립 시나리오 평가 | MIT(저장소 명시) |

표 출처: D1 https://data.mendeley.com/datasets/bgbspn8bxm/1 ; D2 https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; D3 https://zenodo.org/records/1487845 및 https://explore.openaire.eu/search/dataset?pid=10.5281%2Fzenodo.1487845 ; D4 https://zenodo.org/records/13999430 및 https://datasetcatalog.nlm.nih.gov/dataset?q=0002175275 ; D5 https://data.mendeley.com/datasets/xv55vgdh79/1 및 https://data.mendeley.com/datasets/grr4c9wn2k/1 ; D6 https://doi.org/10.7910/DVN/UHYGAW ; D7 https://zenodo.org/records/5196634 및 https://datasetcatalog.nlm.nih.gov/dataset?q=0002268040 ; D8 https://github.com/INFORMSJoC/2025.1515 .

[제안] D1/D2로 온라인 선택과 화물 단위 지각 계산을 먼저 검증하고, D7로 구내 방문·이동, D4로 납기 연계, D3으로 공유 인력 제약을 각각 검증한다. D6은 실측 계측 파이프라인 시험에만 사용한다. 이후 TAKT의 BOM을 포함한 별도의 공개 가능한 합성 인스턴스를 만들어 외부 데이터에서 부족한 생산 정지 검증을 보완한다. 어느 자료도 실제 BMW·Škoda·Toyota·Hyundai의 정지 비용 감소율을 바로 제공하지 않는다.

## 2. (a) 비교할 결정과 데이터 계약

[제품 명세] INFORM은 예약과 실제 차량 도착 및 현장 가용 자원을 연동하며, Daimler Truck 사례에서는 지연, 자재 긴급성 및 대기비용을 고려한다. 우선순위 계수, 내부 커버리지 산식, 해당 선택 이벤트별 실제 입력/출력 로그: not found. 출처: https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America ; https://www.inform-software.com/en/success-stories/daimler-truck-yard-management .

[제안] 외부 파일을 공통 형식으로 정규화하되 의미를 보존한다. 도착 예약과 처리 완료 납기는 다르다. 공개 API에서 그 구분을 구현한 참고 사례로 DataDocks의 appointment 객체가 있다. 예약, 도착, 작업 시작, 완료, 출차 및 도크/야드 배정 필드를 제공한다. 이는 필드 명세이지 공개 실측 기록 또는 오픈소스 구현이 아니다. 이용은 해당 서비스의 접근 권한을 필요로 하며 원시 사례 다운로드, 표본 수 및 공개 데이터 라이선스는 not found. 출처: https://docs.datadocks.com/api/appointments/ .

| 정규화 컬럼(제안) | 단위·의미 | 자료에서 구할 수 있는 예 | 없을 때 |
|---|---|---|---|
| visit_id, vehicle_id, plant_id | 방문/차량/시설 키 | D1, D2의 truck ID(각 인스턴스 범위) | 글로벌 ID라고 가정 금지 |
| slot_lo, slot_hi, slot_created_at | tick, 예약 도착 시간창과 생성시각 | D7의 release/due는 유사하나 예약 아님 | null; 합성 슬롯은 별도 namespace |
| arrival, ready, eta_asof | tick | D1/D2의 arrival, D7 release | ready=arrival 가정은 명시 |
| eligible_doors, assigned_door | 집합 및 ID | D7의 방문 필요 행렬; D4의 지정 하역 도크 | 임의 할당 금지 |
| service_mode, predicted_service, actual_service | 인원 수, tick | D3의 모드별 처리시간, D4의 처리시간 | 추정 및 실측 분리 |
| cargo_id, destination, qty, due | 팔레트 또는 부품 수량, tick | D1/D2의 팔레트 명세; D4 shipment 흐름 | 없는 BOM 정보는 null |
| stock_by_item, BOM, planned_demand, released_orders | 개·작지·시각 | TAKT 내부 상태 | 외부 cross-dock stock으로 대체 금지 |
| begin, finish, goods_usable, exit | tick, 실제 이벤트 | 외부 입력은 대개 결과가 없음 | 별도 실행 결과 |
| choice_set, chosen, reason, policy_version | 선택 근거 및 버전 | TAKT 계측 | 없으면 반사실적 정책평가 불가 |
| known_at, provenance, synthetic_flag | tick, 출처, 합성 여부 | 어댑터가 붙임 | 알려진 시점 불분명하면 사용 제한 |

자료 필드 출처: D1/D2 https://data.mendeley.com/datasets/bgbspn8bxm/1 및 https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; D3 https://zenodo.org/records/1487845 ; D4 https://zenodo.org/records/13999430 ; D7 https://zenodo.org/records/5196634 . TAKT BOM 및 장부는 사용자 제공 문맥과 내부 00-PROJECT-BRIEF.md(공개 URL 없음).

선택 시점 t의 실행 가능한 트럭 집합을 \(Q_d(t)=\{i:a_i\le t,\ i\text{ 대기 중},\ E_{id}(t)=1\}\)로 둔다. \(a_i\): 등록 후 준비 시각(tick), \(E_{id}\): 자원·안전·호환 여부(0/1), \(d\): 빈 도크. 예약·실제 도착·화물 긴급도는 같은 후보 집합에서 비교한다. 실제 미래 도착 및 실제 미래 고장은 입력 파일에 있더라도 해당 시점 이전에 노출하지 않는다. 파일에 있는 모든 실제 미래를 볼 수 있는 정적 최적해는 온라인 정책이 아니라 사후 상한/하한 참고용이다.

## 3. (b–d) 공개 자료별 입수·재현 카드

### 3.1 D1 및 D2 — 도착과 화물 기한을 연결하는 공개 이벤트 입력

Bilge Torbali, Gülgün Alpan (2023), Mendeley Data v1: 단일 도크 데이터 DOI 10.17632/bgbspn8bxm.1, 다중 도크 데이터 DOI 10.17632/9dnrc6s3ck.1. 둘 다 CC BY 4.0. 데이터 제공자 설명과 다운로드 페이지를 직접 열었다. https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 . CC BY는 적절한 저작자·라이선스 표시, 변경 표시 등 조건하에 재사용/변형을 허용한다. https://creativecommons.org/licenses/by/4.0/

**D1**: 6개 교통 조합에 10개 Excel 입력씩, 총 60개, 각각 168시간. 입고·출고 트럭이 각 한 도크를 사용하며 데이터에는 세 테이블이 있다: inboundTrucks(ID, 도착 분), outboundTrucks(ID, 도착·기한 분, 목적지), pallets(ID, 원래 입고 트럭 ID, 기한, 목적지, 유형). **D2**: 동일 개념에 도크를 입·출고 각각 2, 5, 10, 15, 20개로 확대한다. 각 파일은 하나 또는 여러 인스턴스를 포함하므로 파일명과 instance ID를 별도로 보존해야 한다. 2개씩인 경우 제공 부하 H/M/L은 280/140/70 pallets/h, 5개씩인 경우 680/340/170, 큰 세 그룹의 H는 1,300/1,900/2,500 pallets/h이다. 전체 D2 인스턴스 수, 두 데이터의 ZIP 바이트 크기: not found(페이지의 동적 파일 목록은 도구에서 반환되지 않았다). 출처: 위 데이터 레코드.

연결 논문: Torbali & Alpan (2023), A multi-agent-based real-time truck scheduling model for cross-docking problems with single inbound and outbound doors, Supply Chain Analytics 3, 100028. https://doi.org/10.1016/j.sca.2023.100028 ; 저자 공개 논문 PDF https://www.anylogic.com/upload/iblock/1c1/czev7dz563oki9k6saibwevqmxdw5wye.pdf .

[확인된 방법] 입고 트럭의 대표 기한을 적재 팔레트 기한 중 최솟값으로 정의한다.

$$
d_i^{cargo}=\min_{\ell\in L_i}d_\ell,\quad
i^*_{EDD}(t)=\arg\min_{i\in Q_d(t)}d_i^{cargo}.
$$

\(L_i\): 트럭 i의 적재 팔레트 집합, \(d_\ell\): 팔레트 납기(분 또는 변환 후 tick). 논문의 SP(stock policy)는 **입고는 EDD, 출고는 임시 재고가 가장 많이 있는 목적지의 차량 선택**이다. 즉 SP를 라인 재고가 가장 적은 화물을 먼저 하역하는 방법으로 인용하면 틀린다. 공개 데이터의 납기는 라인의 재고 고갈 시점이 아니라 화물 전달 기한이다. 출처: 위 논문 §3.3.

[계산 결과] 논문 Table 10에서 발췌한 일부 결과, 조합당 입력 10개 평균. 각 행은 평균 재고(팔레트), 지각 팔레트 수(개), 팔레트 지연(분), 출고 충전율(%) 순이다. 숫자는 저자의 모형 결과이며 자동차 실측 아님.

| 입고–출고 | FCFS (재고/지각수/지연/충전율) | EDD | SP |
|---|---|---|---|
| H–H | 151 / 0 / 0 / 100% | 179 / 4 / 11 / 100% | 79 / 0 / 0 / 100% |
| M–H | 70 / 12 / 25 / 76% | 29 / 2 / 13 / 52% | 23 / 1 / 5 / 80% |
| L–H | 23 / 13 / 34 / 45% | 13 / 2 / 10 / 26% | 14 / 7 / 18 / 56% |
| L–L | 80 / 20 / 25 / 99% | 79 / 24 / 27 / 99% | 67 / 21 / 27 / 100% |

출처: 위 논문 Tables 7–11, §4. H/M/L은 각각 156/78/39 pallets/h(D1 데이터 설명). 표에서 산술적으로 M–H의 SP는 FCFS보다 지각 팔레트가 11개 적고 충전율이 4pp 높지만, L–H에서 EDD는 SP보다 지각 팔레트가 5개 적다. 단일 순위의 우월성을 기대하지 말아야 한다. L–L 지각 팔레트 수의 전체 차이 검정 p=0.442(Table 7); 귀무가설 미기각은 등가성 입증이 아니다. 수치의 95% CI와 실행별 원시 결과 파일은 not found.

**재현성 주의 — 공개 입력의 기간과 논문 결과의 분모가 다르다.** 입력 레코드는 168h를 명시하나 논문 §4.2는 정책/교통 조합별 워밍업 뒤 48h만 평가한다. M–H FCFS에서 재고 정상상태에 도달하지 못해 EDD 워밍업 값을 대신 사용했다. Table 5는 팔레트 납기를 도착+Uniform(60,1440)분, 출고 트럭 납기를 도착+Uniform(60,180)분으로 적었지만 주변 본문은 각각 24h, 3h를 언급한다. 두 설명의 관계를 실제 생성 파일로 확인하기 전 어느 쪽이 구현 진실이라고 단정하지 않는다. 원문 스크린샷은 조회 실패; 판독 가능한 텍스트와 표를 사용했다. §4.1–4.2, Table 5, 위 PDF 및 D1 DOI.

[제안] 168h는 20,160 TAKT tick, 48h는 5,760 tick이다. 입력 파일의 기한을 다시 생성하지 않는다. 원 논문과 같은 워밍업 종료/분모를 확인하는 모드와, 정책에 관계없이 동일 고정 시각·동일 코호트로 비교하는 모드를 분리한다. 논문 본문은 AnyLogic University 8.7.10에서 실행했다고 명시한다. 원본 AnyLogic 프로젝트 파일, C# 생성기, 정확한 실행별 워밍업 목록, 재배포 가능한 소스코드 라이선스: not found. 논문 CC BY와 데이터 CC BY를 실행 엔진 소스 라이선스로 오인하지 않는다.

입수 절차: 두 Mendeley 레코드의 Download All을 사용하고 v1과 원본 파일 해시를 기록한다. Excel의 세 탭을 인스턴스별로 파싱한다. 같은 팔레트 ID가 다른 인스턴스에서 재사용되더라도 충돌하지 않도록 (dataset_version, instance_id, pallet_id) 키를 사용한다. 분을 tick으로 변환할 때 0.5분 배수가 아니면 반올림 규칙을 명시하고 정확한 원본 시간을 보존한다. 이 데이터로 예약 준수 자체, 실제 BOM 정지, 자동차 실제 하역시간은 검증할 수 없다.

### 3.2 D3 — 인력과 도크 처리시간을 결합하는 ITWS

Giorgi Tadumadze, Nils Boysen, Simon Emde, Felix Weidinger (2019), Integrated truck and workforce scheduling to accelerate the unloading of trucks, European Journal of Operational Research 278(1), 343–362. https://doi.org/10.1016/j.ejor.2019.04.024 . 자료는 2018년 Zenodo에 공개되었으며, 데이터 버전 DOI https://doi.org/10.5281/zenodo.1487845 ; 제공자 메타데이터의 OpenAIRE 미러 https://explore.openaire.eu/search/dataset?pid=10.5281%2Fzenodo.1487845 .

[공개 입력] 합성 500개, 배포센터(DC)와 cross-dock(CD) 두 유형. DC ZIP 194.3 kB, CD ZIP 566.0 kB. 규모 XS/S/M/L은 입고 도크 5/15/25/50개, 입고 트럭 20/50/100/200대. CD에는 출고 트럭 5/15/25/50대가 추가된다. 제한 인력 시나리오의 총 인력은 도크 수와 같고 풍부 시나리오는 도크 수의 두 배다. 출처: https://zenodo.org/records/1487845 및 위 OpenAIRE 레코드.

주요 입력은 처리시간 행렬, 도착·납기 관련 벡터, 도킹과 준비/해제 시간, 가용 인력; CD 추가 입력은 도착 차량에서 출고 차량으로 가는 화물량과 이송시간이다.

[제안: 해당 데이터의 제약을 이용한 축약 표현]

$$
p_i=p_{i,k_i},\quad
\sum_{i:\,S_i\le t<C_i}k_i\le W(t),\quad C_i=S_i+p_i .
$$

\(k_i\): 선택 인력 수, \(p_{i,k_i}\): 해당 모드의 처리시간(tick), \(W\): 사용 가능한 총 인력(명), \(S_i,C_i\): 작업 시작 및 완료(tick). 실제 ITWS에서는 도킹 준비/해제 단계의 자원 요구가 다를 수 있으므로 위 제약은 전체 점유 동안 인력을 동일하게 유지하는 단순화다. 원 논문의 정확한 interval 제약과 목표는 https://doi.org/10.1016/j.ejor.2019.04.024 참조.

[계산 결과] 저자 초록은 고정 인력 대비 통합 계획이 총 흐름시간 및 정시성을 개선한다고 보고한다. 정량 개선의 전수 결과 및 공개 코드 라이선스 not found. 이것을 동일 인력과 서비스 시간을 고정한 '순서 변경 단독 효과'로 취급하지 않는다.

**확인된 메타데이터 결함 후보**: OpenAIRE에 복제된 설명에서 d_j가 a_j와 같은 arrival time으로 설명되어 있고, CD의 |O|가 inbound trucks로 적혀 있다. 문맥상 두 표기는 오기일 가능성이 있지만 파일 및 원 논문과 대조 전 자동 수정하지 않는다. 처리 모드 행렬의 0값도 무처리/불가능 모드 구분을 검증해야 한다. 실제 파일 결함은 이번에 확인하지 않았다. 출처: 위 OpenAIRE 레코드의 파일 형식 설명.

입수: Zenodo 레코드에서 ITWS_CD.zip(MD5 03447adae975703bbb0f1a02a635e7ed)과 ITWS_DC.zip(MD5 7639edda966e0b6bee884f4d0c5fec81)을 내려받는 경로가 표시된다. 라이선스 명칭은 not found(직접 열기 실패 및 DataCite API 접근 불가). Zenodo의 일반 기본값을 해당 파일에 적용해서는 안 된다. https://help.zenodo.org/docs/deposit/describe-records/licenses/ . 권리 확인 전 파일 재배포 및 상업적 활용 보류; 연구 보고서에는 공개 링크와 사실만 기록한다.

### 3.3 D4 — 화물 목적지별 마감과 인력 제약: XDTS-W

Ritesh Ojha, Alan Erera (2025, 온라인 2024), Cross-Dock Trailer Scheduling with Workforce Constraints: A Dynamic Discretization Discovery Approach, Transportation Science 59(1), 165–186. https://doi.org/10.1287/trsc.2023.0406 . 저자 원문 https://optimization-online.org/wp-content/uploads/2023/11/XCrossDock_DDD_Final.pdf ; 데이터 https://zenodo.org/records/13999430 ; DOI https://doi.org/10.5281/zenodo.13999430 .

[공개 입력] 640 인스턴스, 각각 세 CSV, 총 1,920개. LoadingDoor는 출고 도크별 납기와 벌점; Trailer_&_Processing은 트레일러와 지정 하역 도크 및 처리시간; Trailer_&_Shipment는 도착과 목적지 도크별 화물 건수. ZIP XDTS_TS_2024_Data_RO.zip 9.7 MB, MD5 7e14ee530b86260a270b45e5dcfb7b82. 미국 NLM 데이터 카탈로그가 권리를 CC BY 4.0으로 명시한다. https://datasetcatalog.nlm.nih.gov/dataset?q=0002175275 . Zenodo 직접 열기는 429 오류로 실패했으므로 다운로드 시 원본 Rights와 해시를 다시 확인한다.

[제안: 원 연구 목적의 단순화] 목적지 j로 보내야 할 화물의 최종 처리완료 \(C_j^{dest}\), 목표 \(D_j\), 벌점 \(w_j\)를 사용한다. 목적지의 모든 물량이 완료되어야 기한을 지킨 것으로 보는 단순 대응은

$$
C_j^{dest}=\max_{i:q_{ij}>0}C_{ij}^{transfer},\qquad
J^{dest}=\sum_j w_j[C_j^{dest}-D_j]_+ .
$$

\(q_{ij}\): 트레일러 i에서 목적지 j로 가는 shipment 수, \(C_{ij}^{transfer}\): 해당 화물이 이송 완료된 tick, \(w_j\): 비용/tick. 이는 목적지의 마지막 필수화물 완료에 관한 테스트 모델이지 논문 전체 제약의 전재가 아니다. TAKT에서는 배송 목적지의 모든 필수화물이 도착하는 조건을 BOM 배치 가능 조건으로 바꾸되, 다른 부품의 기존 재고 및 소비를 포함한다.

[계산 결과] 저자의 모형은 Atlanta LTL 터미널을 대표하는 최대 사례(180 트레일러, 하역 도크 44, 출고 도크 57)에서 전체 시간확장 정수계획보다 DDD의 계산 효율이 높았다고 보고한다. 저자 원문 §5.3은 64 유형×10 인스턴스, 인스턴스당 60분 제한을 명시한다. 따라서 공개 데이터로 알고리즘의 최적성 gap 및 규모 확장은 비교할 수 있지만, 30초 이벤트에서 매번 60분 계산하는 정책을 실시간 도입할 수 있다고 결론내릴 수 없다. 실제 적용 후 대기 절감률, 자동차 라인 정지 절감률, 원본 solver 코드와 인스턴스별 최적해의 별도 공개 파일: not found. 출처: 위 DOI, 저자 원문 §5.3.

재현성 한계: CSV에는 실제 사전 예약 슬롯과 변경 이력, 조립 소비율, 장부 정지비용은 명시되어 있지 않다. 인력 규모·작업 모드 등은 원문 실험 조건과 결합해야 한다. 파일 전체 다운로드 및 원문 표의 스크린샷 대조는 이번에 성공하지 않았다. 따라서 640개의 ID/키 무결성이나 수치 결함은 not found.

### 3.4 D5 — 도크 배정과 흐름 밀도를 독립적으로 바꾸는 합성 벤치마크

Belen Melián-Bastista, Francisco Ángel-Bello, J. Marcos Moreno Vega (2024), New benchmark instances for the Cross-Dock Door Assignment and Scheduling Problem, Mendeley Data v1. https://data.mendeley.com/datasets/xv55vgdh79/1 ; DOI https://doi.org/10.17632/xv55vgdh79.1 . 같은 계열의 CDAP: Melián-Bastista et al. (2023), https://data.mendeley.com/datasets/grr4c9wn2k/1 ; DOI https://doi.org/10.17632/grr4c9wn2k.1 . 도크 용량판: Melián-Batista, Moreno Vega, Ángel-Bello, Siverio-González (2025), https://data.mendeley.com/datasets/jvjs9rs3t8/1 ; DOI https://doi.org/10.17632/jvjs9rs3t8.1 . 세 자료 모두 제공자 명시 CC BY 4.0.

[공개 입력] 규모별 트럭 8/9/10/11/12/15/20/50대씩, 입·출고 도크 각각 4/5/6/7/10/30개 후보 규모, 흐름 행렬 밀도 25/35/50/75%, 도크 용량 여유 5/10/15/20/30%. CDSP의 화물량은 U[1,5] 팔레트, CDAP의 화물량은 U[10,50] 팔레트에서 생성한다. 인공 거리의 시작값도 CDSP 1, CDAP 8로 다르다. 따라서 두 자료의 팔레트 규모·거리 값을 동일 분포로 취급하지 않는다. 전체 ZIP 바이트 크기와 실제 파일 수, 단위가 실제 m인지에 대한 확인: not found. 모든 가능한 조합이 생성된 것으로 가정하지 않는다. 출처: 위 3개 Mendeley 데이터 설명.

[제안: 정규화 및 검산] 입고 i, 출고 j 사이 화물량 \(f_{ij}\) [팔레트], 도크 d,e 사이 거리 \(l_{de}\) [데이터 거리단위], 배정 변수 \(x_{id},y_{je}\in\{0,1\}\). 표준 배정 부분을 다음과 같이 검산한다.

$$
J^{move}=\sum_{i,j,d,e}f_{ij}l_{de}x_{id}y_{je},
\quad \sum_dx_{id}=1,\quad\sum_ey_{je}=1.
$$

용량이 기간 전체 처리량을 나타내는 경우 \(\sum_i\sum_j f_{ij}x_{id}\le K_d\). \(J^{move}\)의 단위는 팔레트×거리단위이며 운송비 단위가 아니다. 밀도 \(100\#\{(i,j):f_{ij}>0\}/(|I||J|)\) [%]. 파일 이름의 여유율은 데이터 생성 설정이며 도크 순간 점유율 또는 안전 재고율과 다르다.

입수: 각 DOI의 Download All 및 파일별 버전을 고정한다. 이 자료는 도크-목적지 할당, 제약 처리, 흐름-거리 계산과 과부하 입력 생성을 검증하기 적합하다. 실제 도착 이벤트, 예약 준수, 연속 도크 점유, 트럭 대기 및 조립 BOM까지 포함된 완전한 기록인지는 not found. 그러므로 CDAP/CDSP의 배정 목적을 그대로 온라인 야드 정책 점수로 쓰지 않는다.

### 3.5 D6 — 실제 트럭 체류 관측: 시애틀 Municipal Tower

Anne Goodchild (2019), Commercial Vehicle Delivery Activities in Seattle, WA, Harvard Dataverse V1. https://doi.org/10.7910/DVN/UHYGAW . 공식 교통자료 색인 https://trid.trb.org/View/1861054 . 관련 연구보고서 https://rosap.ntl.bts.gov/view/dot/55928 .

[현장 관측] 택배 보관함 설치 전후 총 20일 동안 건물 loading bay에서 배송 차량·체류시간·주차위치·소포 정보 등을 관찰했다. 대표 표는 26개 변수, 423행(관측 수이지 반드시 고유 트럭 수는 아님), 전체 원본 ZIP 909.6 kB. Dataverse는 CC0 1.0을 표시한다. https://creativecommons.org/publicdomain/zero/1.0/ . 입수는 DOI 페이지의 Original Format ZIP 또는 tabular archive 다운로드. 직접 DOI 열기는 캐시 오류였으나 저장소 검색 결과에 라이선스 및 표 크기가 명시되었다. 파일 직접 실행/관측치 누락률 계산은 미실시.

[제안] 도크 체류 데이터 ETL의 시간 단위, 날짜 경계, 누락값, 잘못된 음수 시간, 분포와 분위수, 관측 코호트의 pre/post 구분을 검증할 실제 데이터로만 활용한다. 단일 도심 건물 배송의 체류시간을 자동차 공장 하역 분포로 보정하는 것은 부적절하다. 시설 도착/하역 시작/완료를 모두 독립적으로 알 수 있는지 파일에서 확인하지 못했으며, 야드·공장 재고·라인 기한·정지 이벤트는 not found. 보관함 도입의 효과와 도크 순서 변경 효과도 별개다.

### 3.6 D7 및 D8 — 선행 보고서 자료의 보완

D7. Simon Emde (2021), Instance data for Scheduling Trucks on Factory Premises, Zenodo v1; Martin Wirth, Simon Emde (2018), Computers & Industrial Engineering 126, 175–186. https://doi.org/10.1016/j.cie.2018.09.023 ; https://doi.org/10.5281/zenodo.5196634 ; https://zenodo.org/records/5196634 . 선행 보고서의 not found였던 라이선스에 대해 NLM 공식 색인에 CC BY 4.0이 명시된 것을 확인했다. https://datasetcatalog.nlm.nih.gov/dataset?q=0002268040 . 54개 파일(721.5 kB); 직접 다운로드 화면 조회 실패로 원본 Rights 재확인은 필요하다. DoorDistance 첫 행/열은 출입구 더미이고, Processing 행렬의 1은 방문 필요이지 임의로 해당 도크를 선택할 수 있다는 뜻이 아니다. 시간 단위 및 거리→시간 변환의 정확한 계수, 원본 최적해와 실행 파일: not found. 이 자료는 동일 트럭의 여러 도크 방문 및 구내 이동을 확인할 때 사용한다. 총 가중 지각 \(\sum_iw_i[C_i-d_i]_+\)를 원 논문 정의에 맞춰 평가하되, 여기서 \(C_i\)는 트럭 작업 완료이지 TAKT 작지 완료가 아니다.

D8. Wei Yang, Yang Wang, Jin-Kao Hao, Ada Che, Abraham P. Punnen (2026, 저장소의 인용 연도), A Simheuristic for the Cross-Docking Scheduling Problem under Uncertain Truck Arrival Times, INFORMS Journal on Computing. 논문 DOI https://doi.org/10.1287/ijoc.2025.1515 , 코드 DOI https://doi.org/10.1287/ijoc.2025.1515.cd . 공개 MIT 저장소 https://github.com/INFORMSJoC/2025.1515 ; 개발판 https://github.com/yangwei-nwpu/SCDSP . 72개 인스턴스, C++ 구현·raw 결과·분석 파일. 저장소는 고정 순서 및 release time을 최적화하는 stochastic cross-docking 모형을 대상으로 하므로, 도착 후에만 선택하는 적응형 온라인 정책과 분리한다. 원본 바이트 크기, 실행별 결함 및 현장 검증 자료 not found. 새 구현은 보관된 논문 snapshot의 commit을 고정하고 결과 파일의 목적함수, 시나리오 수, 난수 생성 순서를 검산한다. 선행 보고서가 이미 설명한 방법을 그대로 다시 조사하지 않는다.

## 4. 추가 공개 도구·경쟁 및 비공개 자료와의 경계

### 4.1 SimPy — 독립 실행 가능한 큐 대조 엔진

Ontje Lünsdorf 등, SimPy, Python DES 라이브러리. MIT, 패키지 설치 가능. 4.1.2의 PyPI 소스 배포 410.1 kB, wheel 27.4 kB, Python >=3.8. https://pypi.org/project/simpy/ . 자원 설명 https://simpy.readthedocs.io/en/latest/topical_guides/resources.html ; API https://simpy.readthedocs.io/en/stable/api_reference/simpy.resources.html .

[확립: API] Resource는 제한 동시 자원, PriorityResource는 대기 요청의 작은 priority 숫자를 먼저 서비스, PreemptiveResource는 중단을 허용할 수 있다. 4.1.2의 PriorityRequest에 기록되는 우선순위는 요청 생성 시점에 부여되므로, 이후 커버리지가 변화하면 단순 PriorityResource 사용만으로 동적 재평가가 된다고 가정할 수 없다.

[제안] TAKT TypeScript 엔진과 별개로 Python의 작은 독립 도크 모형을 작성한다. 이벤트 시간 0부터 입력을 읽고, 도크 해제 시 이미 도착한 후보를 일괄 조회한 뒤 점수를 계산하는 방식으로 한다. 같은 틱에 도착과 해제가 함께 발생하면 공통 이벤트 순서를 명시한다. 진행 중 하역 선점은 기본 금지한다. 외부 데이터가 없는 임의 분포 생성기의 결과는 실제 관측이 아님을 태그한다. 사용법 예: python -m pip install simpy==4.1.2 . 실제 패키지 설치/코드 실행은 이번 조사에서 수행하지 않았다. 특정 자동차 벤치마크 구현 또는 알려진 해당 정책 오류: not found.

### 4.2 C2M2 공개 시각화 도구 — 실행 결과의 해석 확인

William Ferrell, Nathan N. Huynh, Alison Gaddy (2024), A Web-Based Tool for Cross Dock Trailer Scheduling, Center for Connected Multimodal Mobility, Clemson University, 기술보고서. https://rosap.ntl.bts.gov/view/dot/83802 . 보고서 2.02 MB, 공식 PDF https://rosap.ntl.bts.gov/view/dot/83802/dot_83802_DS1.pdf .

[제품/연구 명세] 연구진은 near-optimal 스케줄 결과를 브라우저에서 설정하고 시각화할 도구를 제작했다. 애니메이션은 현실의 수시간을 수분으로 축소하고 상대 순서와 시간을 유지하도록 설계했다. 따라서 애니메이션의 화면상 실시간을 실측 도크 점유시간으로 기록하면 안 된다. 공개 실행 페이지의 현재 작동 여부, 배포 코드의 명시적 오픈소스 라이선스, 별도 테스트 데이터 규모: not found. 논문/기술보고서 열람이 가능하다는 것과 코드 재배포 권리는 동일하지 않다. 용도는 TAKT UI의 도크 이벤트 및 Gantt 시각화 검산 참고까지.

### 4.3 정부 감사로 확인되는 관측 한계

US DOT Office of Inspector General (2018), Estimates Show Commercial Driver Detention Increases Crash Risks and Costs, but Current Data Limit Further Analysis, ST2018019. https://services.oig.dot.gov/library-item/36237 . 감사 결과는 당시 산업 전반의 정확한 detention 데이터가 부족했고 전자 기록으로 정상 하역 작업과 불필요한 기다림을 분리하기 어렵다고 지적한다. 이는 2026년에도 모든 데이터가 없다는 주장이나 특정 자동차 공장의 결품 효과가 아니다.

[제안] gate-to-gate 시간만 공개된 자료는 대기 및 도크 점유시간을 별도로 식별하지 못하는 것으로 표시한다. 다음 식에서 왼쪽만 관측하면 오른쪽 성분을 독립적으로 추정할 수 없다는 문제다.

$$
e_i-g_i=(a_i-g_i)+(S_i-a_i)+(C_i-S_i)+(e_i-C_i).
$$

\(g_i\): 게이트 도착, \(a_i\): 등록 완료/준비, \(S_i\): 작업 시작, \(C_i\): 작업 완료, \(e_i\): 출차(모두 tick). 현장 로그에서 구간 내 추가 작업이 있다면 별도 분해한다. 지표 이름을 dwell, queue wait, unload service로 구별한다.

### 4.4 자료 상태와 경쟁

| 후보 | 접근 및 권리 상태 | 채택 판단 |
|---|---|---|
| INFORM 북미 및 Daimler Truck 실제 로그 | 공개 기사; 예약/도착/재고/정지 연계 원시파일·라이선스·표본 not found | 성과 직접 재현 불가 |
| DataDocks API | 공개 명세; 서비스 권한 필요; 실제 익명 데이터·라이선스 not found | 이벤트 schema 참고만 |
| 자동차 OEM 이름별 직접 공개 원장 | Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg 각각 not found | 합성판을 실제 OEM 검증으로 표현 금지 |
| 공개 도크 우선순위 전용 경진대회 | 문제와 해법을 모두 공개하고 자동차 BOM/정지비용을 점수화하는 경쟁·리더보드 not found | 자체 공개 벤치마크 필요 |
| GitHub의 일반 도크 예약 데모 | 예: https://github.com/topics/dock-scheduling ; https://github.com/topics/yard-management | README의 홍보 성과는 검증된 결과 아님. 직접 실행 및 권리 검증하지 않은 프로젝트는 채택 후보에서 제외 |

공식 출처: https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America ; https://www.inform-software.com/en/success-stories/daimler-truck-yard-management ; https://docs.datadocks.com/api/appointments/ . 연구 발표나 경진대회 일반 스케줄링을 Q129 전용 데이터로 재분류하지 않는다. 검색어: truck appointment scheduling benchmark dataset, cross-dock trailer scheduling public instances, automotive inbound logistics truck unloading benchmark, gate-in gate-out timestamps public data, yard management open source, cross-dock scheduling competition, LKW-Terminvergabe. 검색 범위 내 결론이다.

## 5. (b) 데이터로 검증할 세 가지 모델과 단위

다음 수식은 공개 자료가 제공하는 입력을 이용하기 위한 TAKT용 제안이며 INFORM 내부 공식이 아니다.

### 5.1 시간 정보만 사용하는 비교

\(Q_d(t)\) 내에서 FCFS는 \((a_i,id_i)\) 최소, 슬롯 팔은 \((l_i,u_i,a_i,id_i)\) 최소로 선택한다(정시/조기/지연/미예약 후보의 처리 계약을 별도 고정). EDD는 \((d_i^{cargo},a_i,id_i)\) 최소를 선택한다. D1과 D7의 차이 때문에 cargo 납기와 트럭 방문 납기를 서로 대체하지 않는다.

$$
A_i=1\{l_i\le g_i\le u_i\},\quad
W_i=S_i-a_i,\quad P_i=C_i-S_i .
$$

\(l_i,u_i\): 계약상 게이트 슬롯의 하한/상한, \(g_i\): 실제 게이트 도착, \(W_i\): 준비 이후 대기, \(P_i\): 하역 점유. 예약 준수율은 관측된 예약 도착 중 \(A_i=1\)의 비율이며, 미도착과 예약 변경 이력을 별도 보고한다. 도크 시작 준수율은 다른 KPI다. D1/D2에는 실제 예약이 없으므로 슬롯 팔의 현장 성능 not found. 합성 슬롯 시험에서는 생성 seed, 허용오차, 조기/지연 분포를 고정하고 이를 현장 추정으로 쓰지 않는다. 데이터 근거: https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://zenodo.org/records/5196634 ; 필드 명세 참고 https://docs.datadocks.com/api/appointments/ .

### 5.2 화물 기한에서 라인 커버리지로 바꾸는 최소 어댑터

\(I_{pk}(t)\) [개]: 공장 p 품목 k 가용 재고. \(D_{pk}(t,h)\) [개]: 현재 수요와 h까지의 알려진 누적 배치 요구량, \(R_{pk}^{-i}(t,h)\) [개]: 평가 중인 트럭 i를 제외한 알려진 입고. 수요와 공급이 같은 틱이면 엔진 이벤트 순서를 사용한다.

$$
\tau_{pk}^{-i}(t)=\inf\{h\in[0,H]:D_{pk}(t,h)>I_{pk}(t)+R_{pk}^{-i}(t,h)\},
$$

$$
s_{id}(t)=\min_{(p,k):q_{ipk}>0}(t+\tau_{pk}^{-i}-\hat r_{ipk}),
$$

여기서 \(q_{ipk}\) [개]: 해당 트럭 적재량, \(\hat r_{ipk}\) [tick]: 지금 하역할 경우 예상 사용 가능 시각, H [tick]: 예측 지평. 부족 없음은 H 이후 검열로 기록한다. \(s_{id}\) 최소가 긴급. 해당 화물의 적재량이 아주 적거나 다른 필수 BOM 부품이 결품이면 이 점수만으로는 유효 배치를 식별하지 못한다.

배치 j의 필요량 \(b_{jpk}\) [개]에 대해

$$
F_j(I)=1\{\forall k: I_{pk}\ge b_{jpk}\}.
$$

\(F_j(I+q_i)-F_j(I)\)가 1이면 다른 시작조건이 만족될 때 해당 배치를 열 수 있다. 복수 후보·복수 배치에서는 재고 사용량과 완결성의 비가산성을 따로 확인한다. D4의 shipment→출고 기한 연결을 합성 BOM으로 확장하는 것은 가능하지만 원래 D4에 자동차 BOM이 있다고 말하지 않는다. 참고 데이터: https://zenodo.org/records/13999430 ; 개념 참고 https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US .

### 5.3 사후 최적해 및 온라인 정책을 구별하는 평가

[제안] \(J\)를 동일한 목적·제약에서 계산하는 오프라인 최적화의 feasible upper bound UB, lower bound LB에 대해

$$
g=100\frac{UB-LB}{UB}\quad(UB>0).
$$

UB=0에서 상대 gap은 NA로 두고 절대 차이 UB−LB를 보고한다. 음수 목적을 허용하는 다른 문제에는 이 분모를 무조건 적용하지 않는다. Ojha & Erera의 원문 §5.3도 양의 목적에 이 형태의 gap을 사용한다. https://optimization-online.org/wp-content/uploads/2023/11/XCrossDock_DDD_Final.pdf .

미래 전체를 이용한 오프라인 최적값을 온라인 정책이 달성하지 못했다는 사실만으로 버그로 분류하지 않는다. 작은 결정 문제는 동일 snapshot, 동일 허용 후보, 동일 비용경계에서 완전 열거하여 독립 oracle을 만든다. 최적화 문제에 정지 비용이 없으면 정지 비용의 gap은 산출할 수 없다.

## 6. (c) 전이 가능한 숫자와 그렇지 않은 숫자

| 수치 | 성격 | 전이 여부 |
|---|---|---|
| D1 39/78/156 pallets/h, 168h 입력 | 합성 실험 제공 부하 및 길이 | 직접 리플레이 가능; 실제 공장 도착률로 보정 금지 |
| D2 입·출고 2~20도크씩, H 280~2,500 pallets/h | 합성 다중 도크 규모 | 확장성 시험; 실제 TAKT 도크 수 변경 근거 아님 |
| D3 20~200 입고 트럭, 5~50 입고 도크 | 합성 정적 인스턴스 규모 | 인력/배정 시험 |
| D4 최대 180트레일러, 44/57 도크; 60분 계산 제한 | 저자 계산 사례와 시간예산 | 최적화의 계산 부하 시험; 온라인 SLA 아님 |
| D5 25~75% 흐름 밀도, 5~30% 용량 여유 | 합성 생성 조건 | 민감도 설계; 실제 창고 포화율 아님 |
| D6 423개 관측·20일 | 실제 도심 배송 관측의 표 크기 | ETL 시험; 공장 도크 서비스 분포 추정 불가 |
| INFORM 북미 도입 | 제품 자체 보고 | 선택 정책 전후 독립 raw 데이터, 효과 CI: not found |

각 수치 출처: https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; https://zenodo.org/records/1487845 ; https://doi.org/10.1287/trsc.2023.0406 및 https://optimization-online.org/wp-content/uploads/2023/11/XCrossDock_DDD_Final.pdf ; https://data.mendeley.com/datasets/xv55vgdh79/1 ; https://doi.org/10.7910/DVN/UHYGAW ; https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America .

라인 커버리지를 입력으로 하는 하역 우선순위가 평균 대기·생산 정지·작지 OTIF를 각각 얼마나 바꾸는지에 대한 보편 범위 not found. Torbali의 계산 결과는 비교 조건에 따라 EDD와 SP가 서로 다른 지표에서 이기는 사례로 재사용할 수 있다. 도크 규모와 KPI 개선률은 별도다.

## 7. (e) 재현성 패키지를 만드는 실험 계획

이 절은 전부 [제안]이며 기존 TAKT 구현의 변경 또는 실제 결과가 아니다.

### 7.1 원본 및 변환 매니페스트

원본 파일을 그대로 저장하는 raw 단계, 스키마 검증과 변환을 담당하는 adapter 단계, 실행 결과만 생성하는 runs 단계로 분리한다. 이번 요청은 보고서 파일 하나만 작성하는 것이므로 아래 경로는 실제 생성하지 않는다.

    evidence_manifest.json
      dataset_id, version_doi, source_url, retrieved_at
      license_id, license_url, original_filename, bytes, sha256
      parser_commit, schema_version, input_time_unit, tick_seconds
      rounding_rule, null_policy, synthetic_fields
      train_instance_ids, holdout_instance_ids
      engine_commit, solver_version, random_streams
      objective_definition, evaluation_window, limits

    fixtures/raw/<dataset>/<original_filename>
    fixtures/normalized/<dataset>/<instance_id>.json
    results/<engine>/<policy>/<instance_id>/<seed>/events.csv
    results/<engine>/<policy>/<instance_id>/<seed>/metrics.json
    validation/feasibility.csv
    validation/paired_differences.csv

공개 라이선스를 확인할 수 없는 자료는 manifest에 URL만 넣고 원본 복제본을 공개 저장소에 포함시키지 않는다. CC BY 데이터의 출처 및 변경사항, MIT 코드를 사용하는 경우 LICENSE 및 저작권 고지를 보존한다. 원본과 파생 자료를 분리한다. 라이선스 참조: https://creativecommons.org/licenses/by/4.0/ ; https://github.com/INFORMSJoC/2025.1515 ; https://help.zenodo.org/docs/deposit/describe-records/licenses/ .

### 7.2 단계별 벤치마크와 성공·실패 조건

| 단계 | 개발 입력 | 봉인 홀드아웃 | 기준 및 반증 |
|---|---|---|---|
| V0 독립 큐 | 손으로 검산 가능한 2~5대 | 별도 동시 사건·도크 비호환·복수 후보 fixture | TS vs SimPy 동일 이벤트 규약; 한 건의 불가능한 배정이나 물량 소실도 실패 |
| V1 화물 기한 | D1 각 조합의 파일명 정렬 앞 6개 | 각 조합 나머지 4개(실제 목록 확인 후 해시 고정) | FCFS/EDD 비교, D1 원 실험 재현 모드와 고정 코호트 모드 분리 |
| V2 다중 도크 | D2 2·5 도크 그룹 | D2 10도크 그룹; 15·20은 확장 별도 | 공유 도크 중복, 대기·서비스·화물 지각 보존 |
| V3 인력·목적지 | D3 XS, D4 XS/S의 사전 선언 ID | D3 S 및 D4 M/L 또는 원문 규모 그룹 | 제약 만족, 작은 문제 완전 열거 일치, 계산 시간 및 gap |
| V4 실제 로그 ETL | D6 앞선 관측 날짜 | 나머지 날짜, 보관함 설치 전후 구분 유지 | 잘못된 음수 시간·분모 및 중복 처리 확인; 성과 모형은 채택하지 않음 |
| V5 TAKT 합성 기작 | Leipzig 개발판 | Mladá Boleslav 판(동일 파라미터) | 기존 기준 대비 정지·그림자 장부·OTIF, 제약·미완료 악화 시 채택 금지 |

외부 근거: https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; https://zenodo.org/records/1487845 ; https://zenodo.org/records/13999430 ; https://doi.org/10.7910/DVN/UHYGAW ; https://simpy.readthedocs.io/en/stable/api_reference/simpy.resources.html . 파일명 정렬 분할은 새 설계로 실제 파일 목록과 원 논문 결과를 재현하기 위한 공식 train/test 분할이 아니다. 목록 파싱 후 어느 입력도 중복되지 않게 봉인한다. 데이터의 특정 파일이 확인되지 않으면 해당 단계의 실제 상태는 미실행으로 남긴다. D1 교통 조합별 결과가 상호 의존적인지 확인하지 않은 채 60개를 독립한 동일분포로 합치지 않는다.

### 7.3 공개 가능한 합성 테스트(손계산 oracle 포함)

한 도크, t=0부터 다른 차량이 점유하다 tick 4에 해제. A는 gate tick 0, B는 gate tick 2, 등록 지연 없음, A/B는 각 4tick 하역, 두 차량의 물량은 완료 즉시 사용 가능, 다른 물량 도착 없음. 예약 슬롯 A=[0,1], B=[0,1](B 지연). A는 X를, B는 Y를 운반. Y의 재고가 tick 9부터 부족하고 그 이전 사용 가능하면 정지 없음. X는 tick 20 전까지 충분하다. Y 수요는 tick 9부터 계속 있고 라인이 자유이며 나머지 BOM은 충분하다고 가정. 정지비용률 c [비용/tick].

| 순서 | 하역 시작/완료 | Y 부족(반개구간) | 평균 준비 후 대기 |
|---|---|---|---|
| FCFS/예약 동률 후 FCFS: A→B | A 4–8, B 8–12 | [9,12) = 3 tick | (4−0+8−2)/2=5tick |
| 커버리지: B→A | B 4–8, A 8–12 | 0 tick | (4−2+8−0)/2=5tick |

차이: \(\Delta J^{idle}=-3c\), 평균 도크 대기 차이 0, 게이트 슬롯 준수율 양 팔 동일 1/2. 이것은 특정 입력의 손계산이며 실측 평균 효과가 아니다. 도크 대기만 재면 이 개선을 놓친다.

추가 반증 fixture:

- B가 운반하는 Y 외에도 Z가 필수이고 Z는 tick 30까지 결품이다. B 우선만으로 해당 배치를 개시할 수 없다. 최소 커버리지 정책이 선택을 바꾸더라도 정지 감소를 주장하면 오류.
- 도크 두 개가 동시에 비고 한 트럭만 두 도크와 호환되며 다른 트럭은 한 도크만 가능하다. 동일 트럭 중복 선택 금지; 전체 동시 매칭의 독립 열거 확인.
- 예측 가용 시각보다 실제 검사/입고 완료가 늦어지는 입력, ETA 오류를 바꾼 입력. 실제 미래를 넣었을 때와 숨겼을 때 결과를 구분.
- 트레일러/트럭 분리가 있는 경우 도크 점유는 트레일러 작업 기준, 운전자의 대기와 임금은 운전자 상태 기준. 원 자료에 이러한 분리가 없으면 합성 태그.
- 처리량 0 또는 후보 경쟁 0인 입력에서 정책 차이가 나타나면 계측 또는 동시 이벤트 순서 오류 확인.

### 7.4 TAKT 실험 팔 및 고정할 조건

사용자 제공 조건: Leipzig 24,780 tick = 206.5h, 약 8.604일; 작지는 due cohort, 종결 지각과 틱별 정지, 트럭 실비/재고 비용. 내부 브리프의 이전 도크 대기 증가와 비용 비중은 잠정 수치로 이번 실험의 외부 보정 목표가 아니다.

B0 현재 스위치 ON 기준판, B1 FCFS, B2 예약 우선(실제 슬롯이 모델에 있을 때만), B3 최소 커버리지, B4 BOM/한계비용. D1에서 재현하는 EDD/SP는 별도의 cross-dock 비교 팔이며 TAKT의 B3로 이름만 바꾸지 않는다. 도크 수·하역 시간·인력·배차·차량 법규·초기 재고·수요 시나리오를 고정하고, D3에서 인력 모드를 바꾸는 팔은 다른 실험으로 둔다.

모든 정책은 동일 seed 쌍을 사용하지만 동일 seed라는 사실만으로 외생 사건이 같다고 단정하지 않는다. 난수는 scenario/entity/event 식별자에 안정적으로 매핑하고 원본 외생 입력 해시를 확인한다. 내생적인 차량 재도착을 강제로 맞추는 큐 리플레이는 전체 물류망 실험과 분리한다. 미리 지정한 개발/홀드아웃 및 주비교를 변경하면 새 홀드아웃이 필요하다.

### 7.5 종료 경계가 동일한 지표

[제안] \(T\)는 공통 종료 tick. 방문 코호트의 미시작 \(S_i=\infty\), 미종결 \(C_i=\infty\)를 기록한다. 단순 완료 차량 평균과 고정 코호트 누적 대기의 차이를 다음 지표로 확인한다.

$$
\bar W_T=\frac{\sum_{i:a_i<T}[\min(S_i,T)-a_i]_+}{|\{i:a_i<T\}|}.
$$

이는 종료 이후 기다릴 시간까지 포함하는 완전 대기시간이 아니라 T까지 누적 대기(tick/방문). 분모 0은 NA. 도크 대기, 서비스, gate-to-gate, 미완료 차량 및 최대/상위 분위 대기는 별도 기록한다.

$$
OTIF=100\frac{\sum_{j:0\le d_j<T}1\{C_j\le d_j\}}{|\{j:0\le d_j<T\}|}.
$$

여기서는 종료 tick 자체를 포함하지 않는 반개구간을 가정했다. 기존 엔진이 T를 포함하는 정의이면 기존 판정 계약을 따른다. \(d_j\): 작지 납기, \(C_j\): 실제 종결, 미종결은 분자에 포함하지 않는다. 지각비용률 \(v_j\) [비용/(tick·개)], 주문량 \(q_j\) [개]에 대해 기존 종결 시 부과 지각 항과 독립적인 발생 지각 그림자 항:

$$
L^{accr}=\sum_j v_jq_j[\min(C_j,T)-\max(0,d_j)]_+,\quad
J^*=J^{old}-L^{closed}+L^{accr}.
$$

실행 전에 종결된 작지는 제외하고 시작 전 발생 지각의 opening balance 및 경계 사건 순서를 맞춘다. 이 식은 사용자 장부의 대수적 확장이지 외부 OEM 실측 공식이 아니다. 이미 종결 장부와 발생 장부를 더해 중복 비용을 만들지 않는다. T 이후 미완료의 추가 지각은 포함하지 않으므로 열린 작지·잔여량을 보고한다. \(J^*\)는 장부 검증용 별도 지표로 원 엔진을 직접 수정하지 않는다.

### 7.6 통계·무효 조건 및 공개 재현 결과

짝지은 시드별 차이 \(D_s=Y_{candidate,s}-Y_{baseline,s}\). 시드가 통계 단위이며 각 tick 또는 팔레트가 독립 반복이 아니다.

$$
\bar D=\frac1n\sum_sD_s,\quad
CI_{95}=\bar D\pm t_{0.975,n-1}\frac{s_D}{\sqrt n}.
$$

\(s_D\): 시드별 차이의 표본 표준편차, n: 독립 짝 수. Averill M. Law (2023), Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas, Winter Simulation Conference, §6, https://www.informs-sim.org/wsc23papers/124.pdf (선행 보고서 통계 방법 유지). 한계값·표본수는 기존 판정 계약을 우선한다. 홀드아웃 선택은 이번 연구 제안이며 현재 레포의 실제 판 ID/시드 실행 가능 여부는 not found.

- A/A에서 입력/결과가 달라지거나 제약 위반, 미래 정보 누출, 재고 물량 소실/이중반영, 손계산 불일치가 발생하면 실험 자체 무효.
- V1 D1 재현에서 논문과 숫자가 다를 때 기간/워밍업/시드/처리시간 분포 및 KPI 분모를 먼저 확인한다. 확인 불가한 원본 코드나 종료 규칙이 있으면 exact reproduction not found로 표시한다. 독립 어댑터의 실패와 문헌 결과의 비재현을 구별한다.
- V3의 작은 사례에서 동일 목적의 완전 열거값보다 더 낮은 feasible objective가 나온다면 모델 또는 목적 계산이 잘못되었다. 계산 제한 내 최적해를 찾지 못한 것은 별도의 계산 성능 결과다.
- V5에서 경쟁 후보가 있는 홀드아웃의 정지비용 및 그림자 총비용이 오히려 증가하고 해당 차이 CI 하한이 0보다 크면 우선 하역의 개선 가설에 반대되는 증거다. 비용 차이 CI가 0을 포함하면 개선 미입증이지 효과 없음이 입증된 것은 아니다. 기존 OTIF 비열등 마진 및 신규 위반/blocked 작지 0의 계약을 만족하지 못하면 채택하지 않는다. 마진 수치는 사용자 계약에서 확인해야 하며 임의 숫자 not found.
- 대기 개선만으로 전체 공급망 개선을 채택하지 않는다. 하역 순서로 지각비용이 줄었는지, 단지 열린 작지를 늘려 지각부과를 회피한 것인지 구별한다.
- 공개 자료별로 raw 해시, split 목록, 환경, 정책별 선택 로그, 실행별 KPI, paired 차이, 실패 케이스를 같이 공개할 수 있어야 한다. 상업 비공개 데이터 없이 재현되는 범위와 실제 OEM 확인이 필요한 범위를 별도 레이블로 남긴다.

## 8. 작업 한계 및 미확인 목록

1. 위 데이터는 제공자 설명·공식 색인·논문 원문을 읽어 정리한 것이다. 파일 전체 다운로드, ZIP 해제, 개별 레코드 검사, 실제 해법 실행 및 TAKT 시뮬레이션 실행은 미수행. 알려진 문헌·메타데이터의 불일치와 예상 가능한 사용 한계를 적었으며, 원시파일의 결함이 없다고 보증하지 않는다.
2. Zenodo 3건의 직접 열기에서 cache miss/429가 발생했다. D4/D7의 권리는 NLM 공식 색인, 크기·형식은 제공자 검색 결과에 근거했다. D3의 라이선스는 not found; 기본값 추정 금지. Mendeley 페이지는 직접 읽었으나 동적 파일 목록이 표시되지 않아 D1/D2/D5의 byte 크기 및 일부 파일 개수는 not found. D6 Dataverse의 직접 DOI 열기도 실패하여 제공자 검색 결과 및 교통부 색인으로 확인했다.
3. Torbali 및 Ojha 저자 PDF의 텍스트는 열었지만 웹 스크린샷 조회는 cache miss로 실패했다. Torbali Table 10 수치는 판독 가능한 텍스트 표를 사용했으며, 그래프에서 눈대중으로 읽은 수치는 쓰지 않았다. 논문 원본의 시뮬레이션 코드, 실행별 결과 또는 생성기 공개 여부를 확인하지 못했다.
4. 예약 오차·화물별 실시간 line coverage·실제 yard dispatch 기록·현장 효과의 독립 전후 데이터·Q129 전용 경쟁은 not found. 업체 제품 설명은 기능 확인 범위로 한정한다.
5. 데이터의 라이선스와 소프트웨어 라이선스, 관측과 합성, 오프라인 정적 해법과 온라인 정책, cross-dock 출고 마감과 제조 작지 마감은 각각 별개다. 비용 계수 및 합성 슬롯 분포는 사용자 또는 실제 측정이 필요하다.
6. V0~V5 순서, 파일명 정렬 6/4 분할, 홀드아웃 판, 독립 SimPy 모형, 손계산 fixture는 사용자 지시가 없었던 세부 사항을 연구 설계로 선택한 것이다. 기존 프로그램의 실행 결과나 승인된 요구사항이 아니다. 이번 작업은 이 보고서 한 파일을 만드는 것으로 제한한다.

## 9. 우리 사례에서 달라지는 것 → 근거 URL

| 권고 | 근거 |
|---|---|
| 도크 정책의 외부 검증을 팔레트·납기·도착이 연결된 60개 입력에서 시작한다 | Torbali & Alpan D1 https://data.mendeley.com/datasets/bgbspn8bxm/1 ; 논문 https://doi.org/10.1016/j.sca.2023.100028 |
| 원 논문의 가변 워밍업 재현과 TAKT의 동일 고정 지평 평가를 분리한다 | https://www.anylogic.com/upload/iblock/1c1/czev7dz563oki9k6saibwevqmxdw5wye.pdf §4.2 |
| 다중 도크·복수 방문·인력 변경을 독립 시험하며 순서 효과와 자원 증설 효과를 섞지 않는다 | https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; https://doi.org/10.5281/zenodo.5196634 ; https://doi.org/10.1016/j.ejor.2019.04.024 |
| 목적지별 화물 기한과 BOM 완결성을 별도 검증하고 소형 정확해를 사용한다 | Ojha & Erera https://doi.org/10.1287/trsc.2023.0406 ; 데이터 https://doi.org/10.5281/zenodo.13999430 |
| 용량·흐름 밀도 스트레스용 합성 데이터와 현장 보정을 분리한다 | https://data.mendeley.com/datasets/xv55vgdh79/1 ; https://data.mendeley.com/datasets/jvjs9rs3t8/1 |
| 독립 큐 엔진으로 시간 경계와 우선순위 갱신을 검증한다 | https://simpy.readthedocs.io/en/stable/api_reference/simpy.resources.html ; https://pypi.org/project/simpy/ |
| 실제 관측 자료는 체류시간 ETL 검증에 활용하되 제조 결품 성과를 추정하지 않는다 | Goodchild https://doi.org/10.7910/DVN/UHYGAW ; US DOT OIG https://services.oig.dot.gov/library-item/36237 |
| 가용한 공개 재현 코드의 raw 결과·snapshot 보존을 따라 하고 미래정보 오라클과 온라인 정책을 구별한다 | https://github.com/INFORMSJoC/2025.1515 |
| 합성 개선을 실제 OEM 검증이라고 보고하지 않고, 예약/도크/화물/가용재고/라인 정지의 연결 로그를 자체 확보한다 | INFORM 제품 경계 https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America ; 이벤트 명세 https://docs.datadocks.com/api/appointments/ |
| 장부 편향과 고정 분모를 검사하고 홀드아웃 시드 쌍으로 채택 여부를 판단한다 | 내부 TAKT 장부(공개 URL 없음); Law 2023 https://www.informs-sim.org/wsc23papers/124.pdf |
