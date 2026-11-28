---
id: X019-webgpt-adjacent
question_id: X019
domain: simulation-evaluation
source: webgpt-adjacent
title: 객체 중심 물류 사건 계측
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #19 — 작지·트럭·하역 사건을 한 사건표에서 연결해 상류 배송 감소가 어느 대기에서 비롯됐는지 중복 없이 계측해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X019 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X019 보완 연구 보고서 — 물류 다객체 대기를 수량·상태·자원·인과 효과로 분리하는 이웃 분야의 방법과 2021–2026년 동향

- 조사 기준일: 2026-11-28.
- 판정: **OCEL 단독 도입보다 OCEL + 수량 사건 원장(QEL) + 상태 구간 + 명시적 차단 조건 + 독립 반복 평가를 조건부로 채택할 것을 권고한다.**
- 일반 조사본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X019/webgpt.md (master에서 읽음, blob SHA 9cc1ea13d4f74f5595ccc3e4f05ff28084a0c571). 일반 조사본이 설명한 OCEL 2.0 기본 스키마, OPerA 기본 정의, 초기 조달/항만 사례, 기본 seed-pair 분석의 재서술을 최소화하고, 추가 원문과 산업 간 전이 조건을 중심으로 조사했다.
- 자료의 성격: 동료심사 논문, 산업 표준, 공개 데이터 등록부, 구현 문서, 2026년 초판/preprint를 분리한다. 일반 채팅에서 직접 웹 검색했다. 검색 인덱스의 원문 발췌까지 확인한 자료와 전체 원문을 직접 열 수 있었던 자료를 구별한다. 체계적 전수 문헌고찰은 아니다.
- 시험의 범위: 새 결정론적 소형 합성판을 이 채팅에서 계산했다. 실제 TAKT 엔진을 계측하거나 변경·실행하지 않았으며, 실제 판에서의 진단 개선이나 비용 절감이 검증되었다는 주장은 하지 않는다.

## 0. 핵심 결론과 일반 조사 대비 변경 사항

질문은 두 가지다. (i) 트럭·도크·작지가 같은 사건을 공유할 때 수와 시간이 보존되는가? (ii) 그렇게 보존한 로그가 실제로 대기와 차단의 원인을 더 잘 식별하는가? 첫째는 자료 표현과 보존식의 문제이고, 둘째는 관측 가능성과 실험 설계의 문제다. OCEL은 첫째에 좋은 표현을 제공하지만 둘째는 추가 정보가 없다면 보장하지 못한다.

가장 직접적인 추가 근거는 Graves, Brockhoff, Koren, van der Aalst(2025)의 **Quantity-Related Process Mining(QRPM)**이다. 물류의 상호 교환 가능한 품목에 일련번호를 강제로 부여하지 않고 수량 상태와 객체 상태를 결합한다. 이 접근은 TAKT의 공장-품목 재고가 합산 계정이며 입고 후 개별 lot를 추적하지 않는다는 제약에 정확히 맞는다. 논문은 수량 변화의 표현과 발견 가능성을 시연했으나, 자동 수량 의존성 추정의 강건성을 아직 연구 과제로 남긴다. https://doi.org/10.1007/978-3-031-82225-4_25

두 번째는 Lashkevich 외(2024)의 Kronos 연구다. 대기를 여러 원인으로 분류할 수 있음을 보였지만 기록되지 않은 외부 요인이 우선순위 경합처럼 보이는 반례도 보고했다. 따라서 상태를 읽을 수 있는 시뮬레이터에서 통계적 추정으로 대체할 이유가 없다. https://doi.org/10.1016/j.is.2024.102434

세 번째는 2026년의 SA-OCPM 및 데이터 품질 연구다. 단순 활동 로그에서 품절·복구 같은 지속 상태를 명시적으로 다루는 방향은 유용하나, 상태 추정의 오류를 OCPM 자체의 성공으로 숨기면 안 된다. Berti, Kretzschmann, van der Aalst, 2026-11-27, 비동료심사 preprint: https://www.preprints.org/manuscript/202611.3002 ; Kabierski 외, 2026, Process Science: https://doi.org/10.1007/s44311-026-00043-x .

| 일반 조사본의 권고 | 이웃 분야에서 더해지는 변경 | 채택 판정 |
|---|---|---|
| 다객체 사건과 관계 | EPCIS의 수량/시각 계약 및 QRPM의 수량 상태 결합 | 계측 먼저 |
| OPerA 시간 분해 | 준비 상태 철회, FIFO 아닌 우선순위, 미관측 대기를 포함한 시간별 상태 분해 | 보존식과 unknown 필수 |
| 트럭·주문·도크 집계 분리 | 대기열 면적과 자원-시간 보존; 재고 부족과 생산 병목의 용어 분리 | 독립 검산 도입 |
| 항만·조달 사례 | 2026 항만의 실제 시간 경계 차이, 조달의 다객체 모니터링·공급망 모의 비교 | 외적 타당성 제한 |
| flat vs OC | 정보량을 일치시킨 관계형 flat 대조군과 상태 제거 ablation 추가 | 형식 효과와 계측 효과 구분 |
| 짝지은 seed 분석 | 공유 기준판과 시나리오 간 간섭, 실제 유병률/원인 분포, holdout 및 강건 요약 | 주장별 분모와 독립 단위 명시 |

위 표의 변경은 본 연구의 설계 권고이며, TAKT 실증 결과가 아니다. 근거: https://doi.org/10.1007/978-3-031-82225-4_25 ; https://doi.org/10.1016/j.is.2024.102434 ; https://doi.org/10.3390/logistics10020051 ; https://doi.org/10.1287/mnsc.2022.4583 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html .

### 0.1 프로젝트 전제와 불변 조건

내부 00-PROJECT-BRIEF.md(2026-11-28) 5–24행: 자동차 인바운드 물류 판, 30초/tick, Leipzig 24,780 tick, 배치의 모든 필요 부품 재고 조건, (plant,item)별 합산 재고, 주문 release/quantity/due, 기존 트럭 운행·휴식 제약, 비용 장부 및 OTIF, seed 짝 비교. 이 내부 자료의 공개 URL: **not found**. 내부 수치는 잠정 측정치다. 실제 엔진의 도크 ID, 배차 선택 guard의 코드 위치와 장부 정지 predicate는 이번 연구에서 확인하지 못했다(not found). 따라서 아래 구체적 훅 명칭과 수량, 소형판 일정, 평가 임계값은 구현 제안 또는 합성값이다.

기존 비용 장부(정지, 지각, 임금, 연료, 감가상각, 보유비 등), 지각의 현재 청구 조건, 법적 제한, 외부 수요 및 시뮬레이션 horizon을 수정하지 않는다. 현행 OTIF의 분모는 판 안에 due가 도래한 작지이며 마감하지 않은 작지를 분모에서 버리지 않는다. 재고 부족으로 시작 불능인 상태와 실제 장부 정지 항목이 일치하는지는 엔진의 기존 predicate를 기록하여 확인한다. 현행 장부의 잠재적 종료 미청구 결함을 고치는 실험은 이 연구의 로그 표현 비교와 별도 대안이다.

### 0.2 시드 자료 재확인

| 시드 | 확인 결과 | URL |
|---|---|---|
| Wil M. P. van der Aalst, 2023, Mathematics 11(12), 2691 | MDPI 직접 429; RWTH 저자 논문 PDF 본문 확인. 수렴/발산 문제의 기준 근거; 일반 보고서와 중복되므로 상세 반복하지 않음 | https://www.mdpi.com/2227-7390/11/12/2691 ; https://doi.org/10.3390/math11122691 ; https://publications.rwth-aachen.de/record/961617/files/961617.pdf |
| Benedikt Knopp, Nina Graves, 2023, Zenodo v1 | 원 레코드 직접 열기 성공. CPN 합성 컨테이너 로그; 35,761 사건, 14,013 객체, 사건 유형 14, 객체 유형 7 | https://zenodo.org/records/8289900 |
| Hanung Nindito Prasetyo 외, 2024, Data in Brief 57, 110906 | ScienceDirect 403, PMC 보안 화면; 출판사 검색 원문 발췌·PubMed 서지·공개 저자 사본 검색 내용 및 Mendeley 레코드 대조. 컨테이너 case의 다관점 데이터이지 OCEL ground truth는 아님 | https://www.sciencedirect.com/science/article/pii/S2352340924008692 ; https://doi.org/10.1016/j.dib.2024.110906 ; https://pubmed.ncbi.nlm.nih.gov/39328964/ ; https://data.mendeley.com/datasets/yvp2b4rtp3/2 |

## 1. 이웃 산업의 관측 계약: GS1, DCSA, 수량 기반 물류

### 1.1 GS1 EPCIS와 컨테이너 운송 표준

GS1 EPCIS 2.0(2022년 6월 ratified)에는 객체 관측, 집합, 거래, 변환, 연계 사건과 이벤트 발생시각(eventTime), 저장소 기록시각(recordTime)의 구분이 있다. 객체 추적과 수량 표현이 함께 가능하며, 기록시각은 물리 사건의 발생시각을 대체하지 않는다. 출처: GS1 AISBL, EPCIS Standard 2.0, https://ref.gs1.org/standards/epcis/ ; 공식 클래스 명세 https://ref.gs1.org/epcis/ObjectEvent ; https://ref.gs1.org/epcis/AggregationEvent .

DCSA Track & Trace의 별도 shipment/transport/equipment 사건 개념과 Port Call 2.0의 estimated/planned/actual timestamp 교환 역시 운송 물체, 운송 서비스 및 계획을 혼동하지 않기 위한 사례다. DCSA, 2024.Q1 Information Model 및 2026.Q1 Industry Blueprint: https://reference.dcsa.org/files/content/standards/guidelines/information-model-2024-q1/dcsa-information-model-2024-q1.pdf ; https://dcsa.org/standards/track-and-trace ; https://reference.dcsa.org/content/standards/industry-blueprint/current/industry-blueprint-vessel-journey ; https://reference.dcsa.org/content/standards/releases/port-call/v2/pc-v2-purpose-and-scope .

**전이:** TAKT는 표준의 국제 식별번호나 컨테이너 ID를 그대로 도입할 필요가 없다. 기존 도메인 ID를 유지하면서 사건의 관측 시각, 기록 시각, 정보 가용 시각, 계획 시각, 계획 개정 버전을 독립 열로 둔다. DCSA의 컨테이너 고유 ID는 실재 장비를 추적할 때만 유효하며, 합산 재고에서 소실된 부품 lot를 복구하는 방법은 아니다.

### 1.2 객체와 수량의 분리 — 식별성 계약

아래는 GS1/DCSA의 관측 구분 및 QRPM을 TAKT에 전이한 제안이다. 실제 관측되는 도메인 키에 run scope를 붙인다. 모든 시간은 tick이며 표시용 초는 30을 곱한다.

| 객체/사실 | 불변 식별자 | 추가로 관측할 내용 | 불허되는 추론 |
|---|---|---|---|
| truck | runId:truckId | 위치, 운행/휴식, 적재, 적합성, 다음 가용시각의 당시 추정 | 운휴를 전부 차량 부족으로 분류 |
| tour | runId:tourId | 버전, 실제 배정, 취소·재계획 시각 | 같은 경로 반복을 동일 투어로 병합 |
| stop | runId:tourId:stopInstanceId | 도착·요청·준비·할당·서비스·출발, 방문 목적 | 같은 공장 재방문을 하나로 결합 |
| dock 또는 dock pool | 실제 ID 또는 plant:poolId | 요청·용량·할당·점유·해제; 물리 ID가 없으면 pool만 | 가상의 개별 도크를 실제 관측이라고 주장 |
| order(작지) | runId:orderId | release, due, 수량, 후보/선택 여부, 생산 시작/완료, BOM 버전 | 계획 수령 대상과 실제 소비자 동일시 |
| plant-item stock account | runId:plantId:itemId | 초기고, 수량 전이, 예약이 실제 존재할 경우 예약 상태 | lotId, 가상 부품 일련번호, 근거 없는 개별 운송→소비 연결 |
| event | runId:eventId | eventType, tick, phase/sequence, 실제/계획, E2O 역할, 기록 가용시점 | 시간·활동명만으로 중복 제거 |
| quantity posting | eventId:account:leg 또는 실제 postingId | signed quantity, item, unit, source/destination | 한 입고 사건의 주문별 복제 합산 |

관계에는 event–object(역할), object–object(관계 유형), 실제 동적 할당의 유효 구간이 필요하다. 요청량/배분량은 계획이고, 실제 수량 변화는 posting이다. O2O 연결이 나중에 생겼다면 계획시점 데이터에 소급 삽입하지 않는다. 기준: https://doi.org/10.1007/978-3-031-82225-4_25 ; https://arxiv.org/abs/2403.01975 ; https://ref.gs1.org/epcis/ObjectEvent .

결정 시점 $d$의 사용 가능 집합을 다음처럼 정의한다(본 연구 계약).

$$ \mathcal I_d=\{x: \mathrm{availableAt}(x)\le d\}, \quad \hat y_d=f(\mathcal I_d,\theta_{train}). $$

$x$는 관측·계획 개정·속성·관계, $d$와 availableAt은 동일 engine clock상의 tick/phase, $\theta_{train}$은 학습·설정 버전이다. 실현된 입고·마감·oracle 및 후행 관계는 retrospective 영역에 둔다. recordedAt과 availableAt은 반드시 같지 않다. 두 로그가 관측 가능 시점까지 같고 이후만 다르면 같은 결정 특징을 출력해야 한다(미래 누설 시험). 공식 시각 의미와 전이의 근거: https://ref.gs1.org/epcis/ObjectEvent ; https://reference.dcsa.org/content/standards/industry-blueprint/current/industry-blueprint-vessel-journey .

### 1.3 QRPM: 이 연구에서 가장 중요한 신규 근거

Nina Graves, Tobias Brockhoff, István Koren, Wil M. P. van der Aalst, 2025(2024 ICPM Workshops), Lecture Notes in Business Information Processing 533, pp. 337–349, Extending Process Intelligence with Quantity-Related Process Mining. 공개 원문 Section 3–4 및 Conclusion 확인: https://doi.org/10.1007/978-3-031-82225-4_25 ; https://link.springer.com/chapter/10.1007/978-3-031-82225-4_25 .

이전 작업 Graves, Koren, Rafiei, van der Aalst, 2024(2023 workshop), From Identities to Quantities: Introducing Items and Decoupling Points to Object-Centric Process Mining, Process Mining Workshops LNBIP 503, pp. 462–474, 저자 preprint https://www.vdaalst.com/publications/p1465.pdf . 2025 후속 연구에서 수량 상태의 정의, 수량 원장 및 공개 Python 구현으로 이어진다. 해당 2024 원문의 전체 본문 직접 열기와 DOI 확인은 not found(후속 논문의 서지 및 저자 사본 검색 내용으로 확인).

QRPM에서 collection point(CP)는 개체의 정체성과 별개인 수량 집계 지점이다. item type별 signed counter와 사건의 수량 연산을 합하여 사건 이전 및 이후 quantity state를 복원하고, q-net은 객체 Petri net의 marking과 수량 상태를 결합한다. 이는 수량 상태를 표현하는 접근이지 모든 암묵적인 물량 제약을 자동 발견한다는 보장이 아니다. 공식 구현 및 데이터: https://github.com/rwth-pads/qrpm ; https://www.ocel-standard.org/tool-support/software/qrpm/ .

TAKT에서의 단순화된 적용식(원 논문의 기호를 프로젝트용으로 바꾼 정의):

$$ S_{p,i}(e^-)=S_{p,i}(0)+\sum_{e'\prec e}\sum_{\ell\in P(e',p,i)}q_\ell,\qquad
S_{p,i}(e^+)=S_{p,i}(e^-)+\sum_{\ell\in P(e,p,i)}q_\ell . $$

- $S_{p,i}$: 공장 $p$의 품목 $i$ 재고 [개, 또는 엔진에 선언된 품목 단위].
- $P(e,p,i)$: 이벤트 $e$에 속하는 유일 posting leg 집합; $q_\ell$ signed quantity. 소비·출고는 음수, 입고·생산은 양수. 같은 사건의 여러 관계는 posting을 추가하지 않는다.
- $e'\prec e$: 실제 엔진 commit 순서/phase; 서로 무관한 동시 사건에 가상의 원인 순서를 붙이지 않는다.
- 초기 재고 및 모든 관련 수량 변화가 있어야 식이 성립한다. 초기 상태나 변경 누락은 unknown/오류다.

물리적 재고와 운송 중 재고, 계획 예약 재고를 서로 다른 계정으로 둔다(실제 엔진에 존재하는 경우만). 한 내부 이동에서는 출발 계정의 감소와 도착 계정의 증가, 이동 중 계정의 증감을 보존한다. 생산 변환·폐기·외부 공급은 명시적인 boundary posting으로 처리한다. 서로 다른 품목 단위를 무차별 합산하지 않는다. 실제 제품 단위 변환을 모르는 경우 mass balance는 not found이며 count balance만 검증한다.

특히 공유 입고가 공장 재고를 증가시켰다는 사실과 그 입고의 어떤 개별 부품이 주문 A에 들어갔다는 주장은 다르다. 수량 배분을 수행한다면 가상의 회계 배분이라고 표시하고, 배분 합은 실제 입고량을 초과할 수 없도록 한다. 이 제한은 QRPM의 상호 교환 가능 item 전제에 맞으며 TAKT의 공개 실증은 not found.

## 2. 운영연구와 제조공학: 대기열 면적·동시 제약·병목

### 2.1 유한 horizon에서도 정확한 대기 보존식

John D. C. Little, 2011, Operations Research 59(3), 536–549, Little's Law as Viewed on Its 50th Anniversary, https://doi.org/10.1287/opre.1110.0940 ; Song-Hee Kim, Ward Whitt, 2013, Operations Research 61(4), 1030–1045, Statistical Analysis with Little's Law, https://doi.org/10.1287/opre.2013.1193 . 후자는 콜센터 데이터/시뮬레이션에서 유한 관측 구간의 경계 편향과 통계 추정을 다루었다. 이들은 최근 동향 이전의 수학적 기반으로 인용한다.

정차/요청 $j$의 대기 상태 구간 $I_j$를 $[0,H)$로 자르고, $I_j$가 여러 구간이면 그 합집합으로 정의한다. $Q(k)=\sum_j1(k\in I_j)$가 tick $k$의 대기열 크기라면

$$ \sum_{k=0}^{H-1}Q(k)=\sum_j|I_j| . $$

왼쪽은 시점별 queue area, 오른쪽은 객체별 대기합 [요청·tick]이며, 동일한 모집단과 경계를 쓰면 정수 tick에서 정확히 같아야 한다. 이는 이산 합의 순서를 교환한 항등식이다. $N$은 관측창과 대기가 교차하는 고유 요청 수, $\bar Q=H^{-1}\sum Q(k)$ [요청], $\bar W=N^{-1}\sum|I_j|$ [tick/요청], $\lambda^*=N/H$ [요청/tick]일 때 $\bar Q=\lambda^*\bar W$. $N$은 초기부터 남은 요청 및 종료 시 미완료를 포함하므로 새 도착률이나 정상상태 장기 Little's Law와 혼동하지 않는다. 완료 요청만의 평균 대기와 직접 곱하는 것은 금지한다. 분모 0이면 NA.

트럭 점유, 도크 점유, 대기열 면적도 각 자원 유형별로 따로 검산한다.

$$ U_D=\frac{\sum_{k=0}^{H-1} b_D(k)}{\sum_{k=0}^{H-1}c_D(k)},\qquad 0\le b_D(k)\le c_D(k). $$

$b_D(k)$ 점유 도크 수, $c_D(k)$ 그 tick에 설정된 서비스 가능 도크 수, 분자·분모는 도크·tick이다. 실제 점유 도크가 휴무가 되는 정책이 있다면 물리 슬롯 용량과 운영 가능 용량을 분리해 두 지표를 명명한다. 도크 대기 [truck·tick]와 도크 점유 [dock·tick]는 더해서 하나의 지표로 만들지 않는다. Kim–Whitt의 finite-window 주의점에서 유도한 본 연구 검산: https://doi.org/10.1287/opre.2013.1193 .

### 2.2 서비스 대기 원인 분류 — Kronos의 성공과 반례

Katsiaryna Lashkevich, Fredrik Milani, David Chapela-Campa, Ihar Suvorau, Marlon Dumas, 2024, Information Systems 126, 102434, Unveiling the causes of waiting time in business processes from event logs, https://doi.org/10.1016/j.is.2024.102434 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0306437924000929 . 출판사 직접 열기에는 제한이 있었으나 검색 결과의 저자 원문 상세 §3.2 및 실험 내용 확인.

그 논문의 분류는 묶음 대기, 자원 경합, 우선순위, 자원 불가용, 잔여/외부 요인이다. 5종 조합의 합성 로그 32개와 별도 수작업 ground truth 로그 5개를 평가했고, 후자에서 시간구간·원인 판정이 모두 일치했다고 보고한다. 다만 외부 요인의 명시적 표시가 없으면 우선순위 오탐이 생겼고, 자원 일정에 따라 의도하지 않은 묶음 행동이 나타나는 사례도 보고했다. 이는 원인 존재 여부의 주입만으로 각 원인의 지속시간 정답을 얻을 수 없음을 보여준다. 위 숫자의 적용 범위는 저자 실험이며 독립적인 자동차 공장 성능 수치가 아니다. URL 동일.

Muhammad Awais Ali, Fredrik Milani, Marlon Dumas, 2024 online/2025, Business & Information Systems Engineering 67, 191–208, Data-Driven Identification and Analysis of Waiting Times in Business Processes: A Systematic Literature Review, https://doi.org/10.1007/s12599-024-00868-5 ; https://aisel.aisnet.org/bise/vol67/iss2/4/ . 리뷰의 결론도 여러 원인을 통합하고 실제 데이터로 검증한 접근이 부족하다는 것이다.

| Kronos에서 얻은 분류 원리 | TAKT 관측 판정 제안 | 그대로 옮기면 안 되는 부분 |
|---|---|---|
| Batching | 투어 묶음 규칙의 필수 준비조건이 아직 거짓인지 | 동시에 실린 두 작지가 반드시 묶음 때문에 기다렸다고 판단 |
| Contention | 적합·합법·가용 후보가 다른 운송/도크 작업에 점유됨 | 선택된 한 차량의 바쁨을 전체 fleet 부족과 동일시 |
| Prioritization | 실제 eligible 후보 목록과 선택·거절 사유의 비교 | FIFO 위반 자체를 오류로 분류; TAKT에는 정당한 replenishment ranking 존재 |
| Unavailability | 운행법규상 휴식, 운영시간·정비, 폐쇄 자원 | 합법적 휴식을 정책 위반 또는 제거할 낭비로 분류 |
| Extraneous | 기록된 다른 제약 또는 unknown | 잔여 대기를 자재 부족으로 단정 |

분류 순서는 보고 편의를 위한 규칙이지 기계적인 원인 제거 효과의 우선순위가 아니다. 위 전이 근거: https://doi.org/10.1016/j.is.2024.102434 ; 내부 판의 실제 정책은 공개 URL not found.

### 2.3 비단조 준비와 동시 상태 — 집합 기반 보존형 분해

일반 보고서의 OPerA( Park, Adams, van der Aalst, 2022, ER, https://arxiv.org/abs/2204.10662 )가 선행 토큰의 준비시각을 이용한다면, 차량/도크의 가용성이나 재고가 이후 소진되는 상황에서는 최초 준비시각 하나로는 충분하지 않다. 예를 들어 재고가 $t=3$에 충분해졌다가 $t=4$에 다른 작업으로 감소하고 $t=6$에 다시 충분해질 수 있다. 이 수치는 합성 반례다.

대기 중인 요청 $j$의 제약 집합 $R_j(k)$를 tick별로 기록한다. 제약 유형은 MAT(자재 미준비), VEH(적합한 차량 모두 다른 일로 점유), DOCK(서비스 용량 경합), LEGAL(법규상 불가용), POLICY(선택 규칙/묶음/시간창으로 보류), OTHER, UNKNOWN 등이다. raw 노출 시간과 보존형 분해를 나눈다.

$$ W_{j,r}^{raw}=\sum_{k\in I_j}1(r\in R_j(k)),\qquad W_j=|I_j|. $$

$$ W_{j,S}=\sum_{k\in I_j}1(R_j(k)=S),\qquad \sum_{S\subseteq R}W_{j,S}=W_j. $$

$W_j$는 요청 대기 tick, $W_{j,r}^{raw}$는 해당 제약에 노출된 tick, $W_{j,S}$는 **동시에 참인 제약들의 정확한 조합**별 tick이다. 원인 없음/관측 부족을 구분하여 UNKNOWN을 명시한다. raw 합은 $W_j$보다 클 수 있다. 조합별 합은 항상 보존되어야 한다. 조합이 과다하면 보고만 압축하고 원래 mask를 보관한다. 선택적 분수 배분은 $W_{j,r}^{frac}=\sum_{k\in I_j, r\in R_j(k)}1/|R_j(k)|$로 가능하나 이는 회계적 배분이며 인과효과가 아니다. 각 평균 분모는 eligible 고유 요청 수 또는 해당 원인 노출 요청 수로 따로 명시한다.

단일 활동 occurrence $e$에 지속 준비가 보장되는 특수 경우, 필요한 객체/선행조건의 준비시각 $r_{ej}$, 시작 $s_e$, 끝 $c_e$로 다음을 정의한다. 이는 OPerA의 기본 시간 개념을 TAKT용으로 단순화한 식이다.

$$ Sync_e=\max_j r_{ej}-\min_j r_{ej},\quad Wait_e=s_e-\max_j r_{ej},\quad Service_e=c_e-s_e. $$
$$ Pool_{e,c}=\max_{j:\tau(j)=c}r_{ej}-\min_{j:\tau(j)=c}r_{ej}. $$

단위 tick/occurrence; $Pool_{e,c}$는 유형 $c$에서 2개 이상 실제 필수 객체가 있는 occurrence만 분모에 포함한 준비시각 범위(1개뿐인 경우 별도 구조적 0 또는 NA 계약), 유형 간 준비 차이는 유형별 최종 준비시각 간 lag로 별도 표기한다. 음수이면 잘못된 순서/관측, 준비가 철회되면 이 세 시각에 기초한 완전 분해를 사용하지 않고 $R_j(k)$를 쓴다. 출처: https://arxiv.org/abs/2204.10662 ; 추가 원인 분해 근거 https://doi.org/10.1016/j.is.2024.102434 . 구체적인 조합 보존식은 본 연구의 산술적 전이 정의다.

### 2.4 제조 병목과 차단: powertrain·Bosch·철강 사례

Xingjian Lai, Huanyi Shui, Daoxia Ding, Jun Ni, 2021, Journal of Manufacturing Systems 60, 662–675, Data-driven dynamic bottleneck detection in complex manufacturing systems. 복잡한 생산선 구조에 대한 동적 throughput 병목 탐지와 powertrain 조립선 클라우드 적용 사례를 보고했다. https://doi.org/10.1016/j.jmsy.2021.07.016 .

2022년 Bosch Portugal 제조 데이터 연구는 제품의 공정 종료시각만을 최소 정보로 활용하는 queue directed graph(QDG)와 Active Period 방법의 변형을 제안했다. 출판사 초록 및 Data availability에 따르면 검증 데이터는 기밀이라 공개되지 않는다. A data-driven model with minimal information for bottleneck detection - application at Bosch thermotechnology, 2022 online, https://doi.org/10.1080/17509653.2022.2116121 . 전체 저자 목록 및 본문 정량 결과는 이번 검색에서 not found이므로 추가 검증 전 인용 수치로 사용하지 않는다.

2023년 철강 carrier 생산 사례는 active period 및 utilization으로 병목을 찾고, backlog로 우선순위를 정하고, 설비/버퍼 상태로 원인을 진단한다. Data-driven analysis of dynamic bottlenecks in order-based value streams, Procedia CIRP 120, 183–188, https://doi.org/10.1016/j.procir.2023.08.033 . 저자 전체 목록 및 정량 개선은 이번 검색에서 not found. 이 두 사례는 공개 초록 수준 근거이며 실측 개선률을 옮기지 않는다.

**전이 판단:** 생산선 문헌의 upstream blockage(출력 버퍼 부족), downstream starvation(입력 부족), resource breakdown과 TAKT의 'blocked work order'는 같은 정의가 아니다. 따라서 다음 세 관측을 서로 바꾸지 않는다. (a) 부족 품목이 하나라도 있는 주문, (b) 그 tick에 실제 엔진이 생산 시작 후보로 삼았고 자재만으로 시작 불능인 작지, (c) 기존 장부의 정지 charge. 이웃 분야의 사례는 자원·버퍼 상태를 따로 계측할 이유이며 동일한 병목 정의를 채택할 이유는 아니다.

프로젝트용 분해:

$$ M_o(k)=1\{\exists i:S_{p,i}^{available}(k)<b_{o,i}(k)\}, $$
$$ B_o(k)=E_o(k)L_o(k)M_o(k). $$

$o$는 작지, $b_{o,i}$는 당해 배치의 BOM 수량, $S^{available}$은 엔진과 동일한 가용 재고 [개], $E_o$는 실제 선택/활성 생산 수요 guard, $L_o$는 해당 라인이 자재 이외 실제 필수조건을 충족하는지에 관한 guard, 각 indicator는 0/1이다. 정확한 실제 predicate는 엔진에서 확정해야 한다. 재고부족이더라도 $E_oL_o=0$이면 잠재 부족으로만 분류한다. 여러 제약이 동시에 불충족하면 raw mask로 남기고 이 식의 $B_o$가 0이라고 해서 부족 자체가 없다고 말하지 않는다. 판 종료까지 $T_o=\sum_{k<H} B_o(k)$ [order-tick per order]; blocked order는 $1(T_o>0)$. 기존 장부의 실제 charge와 별도로 산출하며 합계 일치를 무조건 가정하지 않는다. 수량 상태 근거 https://doi.org/10.1007/978-3-031-82225-4_25 ; 제조 상태 기반 병목 근거 https://doi.org/10.1016/j.jmsy.2021.07.016 .

## 3. 항만의 정량적 교훈: 다른 시계와 다른 분모

### 3.1 2026년 일본 항만 — 종료시각 정의의 불일치

Daigo Shiraishi, Wenru Zhang, Ryuichi Shibasaki, Yesim Elhan-Kayalar, 2026-02-18, Logistics 10(2), 51, Examining Container Terminal Efficiency with Diverse Data Sources: Vessel, Truck, and Container Turnaround Times in Japanese Terminals, https://doi.org/10.3390/logistics10020051 ; https://www.mdpi.com/2305-6290/10/2/51 .

일본 주요 터미널 5곳의 TOS, AIS, liner service 정보를 결합했다. 특히 §4.3에서 자료 제한 때문에 트럭의 화물 반출(outbound)과 반입(inbound) 소요시간을 다르게 정의했다. 반출은 gate-in~gate-out이고 반입은 gate-in~하역 완료이다. 트럭 시간은 3개 터미널(A1, B1, B2)에서 분석 가능했고, B1 반출에는 예약제가 적용되었다. 선박 기항, 시간대, 화물 흐름에 따른 시간 차이와 free-time 제도에 따른 컨테이너 체류시간 차이를 보고했다. 원문 보충자료에는 TOS 이벤트 기록의 합성 예시가 있다: https://www.mdpi.com/article/10.3390/logistics10020051/s1 . 출판사 상세 검색 내용으로 확인했으며 직접 열기 429; 구체적 터미널별 평균 숫자와 신뢰구간의 직접 검증은 not found.

이웃 분야의 정의 차이를 다음처럼 TAKT에 적용한다.

$$ T^{visit}_j=t_{depart,j}-t_{arrive,j},\quad
T^{pre}_j=t_{serviceStart,j}-t_{arrive,j},\quad
T^{post}_j=t_{depart,j}-t_{serviceEnd,j}. $$

서비스 시간이 하나의 연속구간이면 $T^{visit}=T^{pre}+T^{service}+T^{post}$. 단위 tick/visit. 픽업·배송·복합 방문·중도 취소 각각의 시작/끝 사건을 사전 고정하고, 완료되지 않은 방문의 체류시간은 $H$까지 관측한 하한 및 검열 표식을 함께 기록한다. 방문 회전시간을 주문 lead time이나 컨테이너 dwell time에 그대로 비교하지 않는다.

### 3.2 2026년 칠레 항만 — 흐름별 예측과 인과의 한계

Enzzo Ayala-Peña, Raimundo Vogel, Javier González-Salazar, Sebastián Muñoz-Herrera, Rosa G. González-Ramírez, Karol Suchan, 2026-07-29, Journal of Marine Science and Engineering 14(15), 1392, A Data-Driven Framework for Predicting Truck Turnaround Times in Maritime Terminals: Flow-Aware Models. https://doi.org/10.3390/jmse14151392 ; https://www.mdpi.com/2077-1312/14/15/1392 ; 기관 서지 https://investigadores.uandes.cl/es/publications/a-data-driven-framework-for-predicting-truck-turnaround-times-in-/ .

저자들은 칠레 터미널의 2017–2023년 export truck visits 754,568건, import truck visits 1,056,351건을 분석했다고 보고했다(분모는 트럭 방문이며 고유 차량 수 아님). 합계는 산술적으로 1,810,919 방문이다. 야드 배치, gate activity, 선박 서비스와의 상호작용, 내부 거리, 반복 운전자/장비 상호작용을 변수로 다루고 통합 모델과 흐름별 모델을 비교했다. 확인은 출판사 검색 원문 발췌와 기관 서지에 한정되며 직접 429; 세부 모델별 MAE와 효과 크기는 not found.

**전이:** 상류 픽업, 조립 배송, 허브 복귀, 합법 휴식, 빈 이동의 visit별 층화를 사전 등록한다. 한 방문을 여러 관련 주문의 독립 표본으로 쓰지 않는다. 설명 가능한 ML의 변수 중요도는 예측적 연관성일 뿐 특정 도크를 늘렸을 때 정지 비용이 줄어드는 인과 효과가 아니다.

### 3.3 중국 항만의 예약 정책과 분석-정책 분리

Reducing external container trucks' turnaround time in ports: A data-driven approach under truck appointment systems, 2022, Computers & Industrial Engineering 174, 108787, https://doi.org/10.1016/j.cie.2022.108787 . Shenzhen YT 스마트 gate 데이터를 이용해 시간대별 도착 대수와 총 회전시간의 불확실한 관계를 추정하고, 최악 조건의 회전시간·선호 도착시각 편차를 고려한 예약 quota 최적화를 제안했다. 논문은 수치 실험에서 기존 확률 최적화와 비교했으며, 현장 무작위 정책 도입 효과는 이번 조사에서 not found. 전체 저자명과 감소율은 확인되지 않아 not found.

이 연구가 시사하는 대안 팔은 정차 예약/시간창을 바꾸는 것이다. 그러나 외생 수요 tape를 바꾸지 않고 도착시각이 정책에 의해 내생적으로 변하는 것으로 모델링해야 한다. 지금 요구된 것은 로그의 진단 평가이므로 예약 최적화를 실제로 구현하지 않는다. 같은 판에서 도크 대기를 줄였더라도 작지 차단이나 기존 총비용이 개선되지 않을 수 있다.

### 3.4 데이터셋 시드의 재사용 — dwell과 truck wait의 분리

Prasetyo, Sarno, Wijaya, Budiraharjo, Waspada, Sungkono, 2024, Data in Brief 57, 110906. Table 1의 공개 검색 원문에 따르면 2021년 7–9월 자료에 사건 952,069건, container case 95,648개, 활동 20종이 기록되었다. 비율 952069/95648≈9.954는 case당 사건 행 평균이지 차량 방문 또는 독립 표본 수가 아니다. https://doi.org/10.1016/j.dib.2024.110906 ; https://lbeifits.wordpress.com/wp-content/uploads/2025/01/hanung-nindito-prasetyo-vol-57.pdf ; https://data.mendeley.com/datasets/yvp2b4rtp3/2 .

이 자료의 dwell 경계는 선박 하역에서 터미널 출문까지다. 세관·서류·stack 등 구간이 포함되므로 truck arrival~dock start와 다르다. 공유 사건의 실제 고유 ID, 트럭 및 도크 경합 ground truth, 재고 가용성과 작지 차단의 동시 관측은 not found. 단일 case dwell 시간 경계와 활동 누락 테스트에만 사용한다.

## 4. 조달·공급망: 다객체 정합성은 진단의 전제이지 성능 개선 자체가 아니다

### 4.1 객체 중심 operational problem graph(OPG)

Gyunam Park, Wil M. P. van der Aalst, 2024 online/2025, Computers in Industry 164, 104170, Operational process monitoring: An object-centric approach. 저자 원문 §7 및 Tables 2–4 확인: https://doi.org/10.1016/j.compind.2024.104170 ; https://www.vdaalst.com/publications/p1556.pdf .

연구는 제조/조달의 합성 SAP형 프로세스와 실제 대출 로그를 다룬다. 제조 예의 3개 월별 로그 × 4개 문제 상태(Table 2)는 표시된 12개 판정 모두 ground truth와 일치한다. P2P의 3개 로그 × 3개 문제 상태(Table 3)도 9개 판정이 일치한다. 이 21개 셀은 정해진 조건 조합이지 서로 독립적인 무작위 제조 실험 21회라는 뜻이 아니다. 실제 대출 로그 Table 4에서는 선행관계 APF→CA에 기존 방식 0.0001, 제안 방식 0.6690이 보고되어 서로 다른 객체의 관계 보존이 중요함을 보여준다. 다만 Table 4의 high flow time 행은 reality와 제안 방식의 ✓/✗가 불일치하는 것으로 검색된 표에 나타나는데, 본문은 모두 정확히 탐지했다고 서술한다. 이를 모순 가능성으로 남기고 원 PDF 표 이미지 조회 실패 때문에 정정하지 않는다. 자동차 물류에 대한 정확도 수치는 not found.

TAKT의 적용은 문제 그래프를 다음처럼 규칙별로 정의하는 것이다.

| rule | eligible denominator | 위반 정의 |
|---|---|---|
| service_without_grant | 도크 서비스 시작 고유 occurrence 수 | 실제 할당이나 용량 근거 없음 |
| stock_start_violation | 생산 시작 고유 occurrence 수 | 직전 실제 BOM 가용 재고 부족 |
| over_capacity | 가용 용량을 판정할 수 있는 pool·tick 수 | 실제 점유가 용량 초과 |
| transfer_mismatch | 검증 가능한 유일 transfer-item posting 집합 | 출발·이동·도착 수량 차이가 설명되지 않음 |
| decision_leakage | 재생 가능한 고유 dispatch decision 수 | 입력 availableAt이 decision tick/phase 이후 |
| legal_inconsistency | 기존 엔진의 운행/휴식 검증 대상 수 | 기존 판정 규칙 위반, 로깅이 위반을 숨김 |

각 규칙 $r$에 eligible 집합 $U_r$, 정상/위반/unknown 결과를 둔다. $V_r$는 확인된 위반 수, $K_r$는 확인된 정상 수, $X_r$는 불명 수로 정의하면

$$ v_r^{known}=\frac{V_r}{V_r+K_r},\quad coverage_r=\frac{V_r+K_r}{|U_r|},\quad
v_r^{min}=\frac{V_r}{|U_r|},\quad v_r^{max}=\frac{V_r+X_r}{|U_r|}. $$

분모 0이면 NA; 합성 검증에서 의도적인 오류의 정답과 일반 운영 로그의 위반 탐지 결과를 분리한다. 이는 OPG의 다양한 객체 조건을 프로젝트용 감사 규칙으로 전이한 정의다. URL: https://doi.org/10.1016/j.compind.2024.104170 ; https://doi.org/10.1007/978-3-031-82225-4_25 .

### 4.2 실제 건설 조달 — 단일 케이스 분석도 필요한 대조군

Mehrdad Agha Mohammad Ali Kermani, Mehrdad Maghsoudi, Elmira Darzi, 2024, IEEE Access 12, 134340–134354, Enhancing Procurement Performance in Project-Oriented Organizations: A Process Analysis Approach. https://doi.org/10.1109/ACCESS.2024.3462852 ; https://ieeexplore.ieee.org/document/10681331/ .

한 건설 조직의 ERP 자료에서 4.5개월간 분석한 사례 중 주 경로는 약 23.5%; credit 구매 주문 처리 평균 12.8 working days, workshop head의 문의 심사 11.6 working days, 비용 등록 7.8 working days라고 보고했다. 저자·초록은 출판사 및 공개 원문 검색 발췌로 확인했다. 활동별 분모의 세부 count, OCPM 대조군 및 정책 도입 후 개선률은 not found. 위 평균은 해당 조직의 활동 수행/관측 경계에 따른 업무일 단위이며 TAKT의 경과 tick으로 직접 환산할 수 없다.

**전이:** order-case 평탄화는 단일 주문 리드타임과 주문별 경로의 다양성에는 유용하다. 이를 대조군에서 제외하면 OCPM 효과를 과장한다. 다만 여러 주문을 처리하는 공용 작업의 실제 발생 횟수와 자원 부하를 이 케이스 수로 계산하지 않는다.

### 4.3 공급망 회복탄력성의 모의 비교 — 2025 ECMS

David Messal, Frank Schätter, Frank Morelli, Florian Haas, 2025, 39th ECMS Proceedings, Case-centric and object-centric process mining: a use case for supply chain resilience management. https://doi.org/10.7148/2025-0427 ; https://www.scs-europe.net/dlib/2025/2025-0427.html ; 원문 https://www.scs-europe.net/dlib/2025/ecms2025acceptedpapers/0427_simo_ecms2025_0030.pdf .

SCOR 기반의 **모의** order-to-cash에서 case-centric과 object-centric를 비교했다. Fig. 6의 객체 관점별 disruption cycle time 및 lead time to adapt는 sales order 73.07일/33.03일, sales order item 55.92일/21.98일, delivery item 55.89일/22.54일, customer invoice 67.16일/22.49일이다. 본문은 sales-order-item 관점에서 case-centric 분석 대비 disruption cycle time이 22일 낮게 측정되고 적응 리드타임은 6일 높게 측정되었다고 설명한다. 이는 동일 시뮬레이션의 측정 관점 변화이며 실제 정책의 22일 절감 효과라고 해석해서는 안 된다. 원문 PDF의 텍스트 및 표·그림 추출을 확인했지만 스크린샷 조회는 실패했다. 객체별 원시 분모 및 paired confidence interval은 not found.

전이: 작지-정차-투어의 KPI를 대시보드에서 모두 조회하되 하나의 공장 정지 비용이 관점별로 복제되어 더해지지 않도록 한다. 공급망 연쇄 그래프는 의심 경로를 생성하는 도구이며 조치의 효과 판정은 반사실 실험으로 넘긴다.

## 5. 최근 2021–2026 동향: 상태·품질·그래프·표준

### 5.1 상태 기반 OCPM과 수량 기반 OCPM의 결합

Alessandro Berti, Dina Kretzschmann, Wil M. P. van der Aalst, Making Operational States Explicit: A Unified Framework for State-Aware Object-Centric Process Mining, 2026-11-27 게시, Preprints.org v1(동료심사 전). https://www.preprints.org/manuscript/202611.3002 ; 2026-09-21 Zenodo 초기 등록 https://zenodo.org/records/22868555 ; 저자 사본 https://www.alessandroberti.it/new_papers/2026_Berti_States.pdf . 검색 인덱스의 저자 원문/초록과 저장소 설명을 확인했지만 해당 페이지 직접 열기는 cache miss. 9월 저장소 메타데이터의 creator는 두 명이고 11월 원문의 저자 표기는 세 명이므로 버전별 서지를 구분한다.

이 작업은 객체 속성에 숨어 있는 상태를 명시적인 상태 달력과 episode/transition으로 만들어 분석한다. 등록부 설명에 따르면 합성 재고 및 예지정비 시나리오의 규칙 기반 상태 계산은 독립 합성 reference와 일치했고, 자동 학습 상태에는 전이 가능성과 오탐의 제한이 있었다. 이 결과는 동료심사 전 저자 보고이지 실제 TAKT 또는 실물 생산선에 대한 검증이 아니다. 공개 도구 설명: https://ocel-standard.org/tool-support/software/flowvault/ .

**전이 설계:** $z_x(k)=f_\nu(A_x(k),R_x(k))$로 버전 $\nu$의 상태 함수를 정의하고 변동점 및 지속구간을 추출한다. stock account의 상태는 실제 재고 수량과 대상 수요/BOM의 관계로 계산한다. 하나의 품목에 여러 작지가 다른 수량을 요구하면 보편적인 'ready' 상태 대신 요청/작지에 상대적인 guard를 만든다. 예: 5개 보유는 4개 필요 주문에는 충분하고 7개 필요 주문에는 부족하다(합성 예). 상태 예측 ML은 직접 계측하지 못할 때만 후보로 사용하며 oracle 분류와 분리한다. 근거: https://www.preprints.org/manuscript/202611.3002 ; https://doi.org/10.1007/978-3-031-82225-4_25 .

### 5.2 객체 관계의 품질 평가가 새로운 병목

Maike Basmer, Martin Kabierski, Kristina Sahling, Agnieszka Patecka, Saimir Bala, Jan Mendling, 2025, ICPM 2024 Workshops, LNBIP 533, pp. 311–323: https://doi.org/10.1007/978-3-031-82225-4_23 . 후속 Martin Kabierski, Maike Basmer, Agnieszka Patecka, Kristina Sahling, Saimir Bala, 2026-06-10, Process Science 3, 15: https://doi.org/10.1007/s44311-026-00043-x . 후속 원문 직접 열어 확인. 고전적 사건 품질 이슈를 객체 관계까지 확장하고 실제 데이터 및 실무자 인터뷰로 분류를 평가했다. 이는 행 형식만 올바르다고 믿어서는 안 된다는 근거다.

Sareh Sadeghianasl, Moe Thandar Wynn, Robert Andrews, Wil M. P. van der Aalst, Jonghyeon Ko, 2026, Information Systems, 102766, Object-centric event-data imperfection patterns, https://doi.org/10.1016/j.is.2026.102766 . 출판사 상세 검색 내용에서는 객체 중심 데이터 불완전 패턴에 대해 실증 및 사용자 조사 검증을 보고한다. 특정 패턴별 정확도 수치는 not found.

본 연구의 품질 fault injection 항목: (1) receipt ID 복제, (2) 같은 tick의 다른 event 병합, (3) 누락된 E2O 한 개, (4) 실제로 없는 주문 관계 추가, (5) 재고 posting 하나 누락, (6) 준비 철회 이벤트 삭제, (7) 알려진 시각을 미래로 밀기, (8) legal rest를 dock wait로 잘못 태깅. 이들은 **로그 복제본**에서만 주입하여 원 실행의 비용/정책을 바꾸지 않는다. 정상 데이터에 대해 위반을 만들지 않고 알려진 결함을 감지하는지 결함별 confusion matrix를 낸다. 실제 오류율은 not found.

### 5.3 시간 지식 그래프로의 전이

Shahrzad Khayatbashi, Olaf Hartig, Amin Jalali, 2024 workshop/2025 출판, Business Process Management Workshops, 300–313, Transforming Object-Centric Event Logs to Temporal Event Knowledge Graphs. https://doi.org/10.1007/978-3-031-78666-2_23 ; https://arxiv.org/abs/2406.07596 ; 데이터 https://zenodo.org/records/10824628 .

OCEL 2.0에서 변화하는 객체 속성을 포함한 시간 사건 지식 그래프로 변환하는 방식을 제안했다. 공개 등록부에는 ContainerLogistics, OrderManagement, Procure-to-Payment의 Neo4j 5.12.0 dump가 있다. 데이터는 변환 산출물이지 TAKT 정답 레이블 데이터가 아니다. 이 접근을 거꾸로 그래프에 적용할 때 그래프를 원 사건 원장의 **뷰**로 취급한다. 원본 사건 ID, valid time, known time을 보존하고 관계 조회 경로가 여러 개라도 posting 또는 charge를 한 번만 집계한다. 도달 가능성/시간적 선후는 인과 식별의 충분조건이 아니다.

### 5.4 2026년 OCEL 2.1 변화에 대한 보수적 판단

공식 명세 검색 결과의 표지에는 2.1.0pre5, 2026-10-01로 표시된다. 기존 2.0 경로에서도 2.1 제목의 문서가 검색될 수 있다. 따라서 URL 문자열만 믿고 버전을 판정하지 않는다. Berti 외, RWTH PADS, OCEL 2.1 Specification (pre-release): https://www.ocel-standard.org/2.1/ocel20_specification.pdf ; https://ocel-standard.org/2.0/ocel20_specification.pdf . CSV 설명은 객체 참조와 관계·변화 속성을 담는 single-table serialization을 기술한다: https://www.ocel-standard.org/specification/formats/csv/ . 2.1 확정판/지원 도구별 완전 호환성은 이번 조사에서 not found. 직접 CSV 페이지 열기는 cache miss이며 검색된 공식 설명으로 확인.

**전이:** CSV라는 파일 형식 자체가 single-case flattening을 뜻하지 않는다. 객체 관계를 온전히 담은 CSV는 다객체 정보가 보존될 수 있다. 현재 TAKT 내부 교환 계약은 검증된 OCEL 2.0 JSON/SQLite 및 수량 sidecar로 고정하고, 2.1은 별도 round-trip 시험 후 평가한다. 명세 파일과 스키마의 hash 및 version을 저장한다. OCEL 2.0 서지: https://arxiv.org/abs/2403.01975 .

## 6. 공개 데이터·도구: 일반 조사본 이후 추가 후보와 시험 용도

| 자료 (저자/등록일/종류) | 확인된 범위 | 이 연구의 사용 방법과 금지 | URL |
|---|---|---|---|
| Knopp·Graves, 2023 v1 / 2026-01-26 v3, 합성 container logistics OCEL | v1 직접 확인, v3 등록부 검색 내용에서 JSON/SQLite/XML 파일 제공 및 35,761 사건·14,013 객체 설명 | CPN 기반 합류/분기, 버전별 변환 parity; 실제 공장 원인 분포 아님 | https://zenodo.org/records/8289900 ; https://zenodo.org/records/18373888 |
| Prasetyo 외, 2023 v1 / 2024-06-26 v2, Mendeley 실제 항만 | 컨테이너 단일 case의 다관점 dwell log | 시간 경계·누락·검열; shared event ground truth 없음 | https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; https://data.mendeley.com/datasets/yvp2b4rtp3/2 |
| Wei·Song·Ouyang·Cui, 2026-08-20, IoT-Enriched OCEL Dataset for the Cargo Pickup Process at a Major Chinese Port, Zenodo | 등록부 검색 발췌로 CargoPickup_IoT.sqlite와 TruckGPSRecord.csv, 센서 CSV 파일 목록 확인; 실제 레코드 직접 열기 cache miss | 동기/비동기 센서 관측 및 시간 가용성; stock-account/실제 차단 oracle은 not found | https://zenodo.org/records/22019684 |
| Alessandro Berti, 2026-08-28, State-Aware OCPM Evaluation Logs, Zenodo | 등록부에 inventory 46,256 사건/18,506 객체/10 객체 유형, maintenance 43,458 사건/3,578 객체/11 유형, 합성, OCEL 2.0 JSON | 상태 달력 및 readiness 철회/복구 검산 후보; 실제 발생분포 아님 | https://zenodo.org/records/22140119 ; https://ocel-standard.org/event-logs/simulations/state-aware-ocpm/ |
| Khayatbashi·Hartig·Jalali, 2024, temporal EKG dump, Zenodo | 물류·조달·주문 3종 변환 데이터 등록부 | 그래프 변환 round-trip·속성 valid time 시험 | https://zenodo.org/records/10824628 |
| QRPM 연구 공개 코드와 예제, Graves 외 2025 | 논문 §4 및 note에 Python 구현/데이터 링크 | 재고 CP별 signed posting, q-net 탐색, 수량 의존 검증 | https://github.com/rwth-pads/qrpm ; https://doi.org/10.1007/978-3-031-82225-4_25 |

데이터 등록부의 수량은 게시자가 보고한 metadata이며 여기서 전 파일을 다운로드해 재계산하지 않았다. 다운로드 가능 상태, 체크섬, 실제 객체 관계·누락률·단위와 ground truth 검증은 후속 시험에서 수행한다.

| 도구 | 용도 | 라이선스·한계 |
|---|---|---|
| QRPM, https://github.com/rwth-pads/qrpm | OCEL SQLite 수량 테이블 확장, collection point와 quantity net 분석 | 공개 구현; 실제 라이선스 파일 및 실행 환경은 not found(이 조사에서 설치하지 않음) |
| Kronos backend, https://github.com/AutomatedProcessImprovement/waiting-time-backend | 대기 원인 분해 독립 비교기 | 공개 README에 Apache-2.0 backend 표기; downstream CLI까지의 배포/라이선스는 별도 확인 필요 |
| PM4Py, https://github.com/process-intelligence-solutions/pm4py ; OCPA, https://github.com/ocpm/ocpa | 기존 일반 보고서의 OCEL 파서/발견 비교 기준 | 이번 연구에서 실제 버전 고정·실행 안 함 |
| FLOWVAULT, https://ocel-standard.org/tool-support/software/flowvault/ | 상태 기반 OCPM 브라우저 도구 | 공개 웹 앱 설명 확인, 소스 코드·라이선스·오프라인 배포 가능 여부 not found |
| rliable, https://github.com/google-research/rliable | 시나리오×반복 분포와 강건 요약·bootstrap | 원 논문 공개 구현; 동일 seed를 여러 팔/시나리오에서 재사용한 특수 구조는 자체 block resampling 필요 |

권장 작업 순서는 엔진의 독립 수량/상태 검산 → QRPM/PM4Py 호환 확인 → Kronos형 원인 추론 비교 → 상태 기반 뷰다. 원자료가 불완전하면 도구를 바꿔도 실제 물리 상태가 저절로 복구되지 않는다. 근거: https://doi.org/10.1016/j.is.2024.102434 ; https://doi.org/10.1007/978-3-031-82225-4_25 ; https://doi.org/10.1007/s44311-026-00043-x .

## 7. 소형 동시 사건 판 — 새 결정론적 반례의 계산 결과

### 7.1 시험 의도 및 실험 팔

일반 조사본의 단일 공유 사건 검산을 반복하는 데 그치지 않고, **자재 준비 철회, 도크 동시 해제·획득, 동일 재고를 기다리는 두 주문 중 실제로 선택된 하나만 차단, 정보량이 동일한 대조군**을 추가한다.

- F0: naive order-case flat; receipt를 작지별 복제, 동일 수량을 합산, release~receipt를 전부 차단으로 분류.
- F1: dedup flat; 원 eventId로 입고 중복 제거, 그러나 실제 선택/라인 상태 및 dock/stock 별도 관계를 잃은 주문 projection은 같은 추론을 유지한다.
- OC: 원 사건과 다객체 관계 + QRPM 수량 + 시간별 상태/실제 생산 후보 guard의 직접 조회.
- F2(설계 대조군): OC와 정보량이 동일한 정규 관계형 테이블 또는 충분한 속성을 보존한 flat projection들의 join. 동일 알고리즘이면 같은 값이 나와야 한다. F2는 아래에서 이론상 기대값을 명시하며 별도 구현/벤치마크는 미수행이다.
- F0/F1/OC는 새 합성 fixture에서 계산했다. **실제 engine instrumentation/OCEL 파일 serializer/PM4Py/Kronos 실행은 아니다.** 계측, 데이터 표현 및 상태 정보의 효과를 따로 평가하기 위한 예시다.

### 7.2 합성 입력 (실제 TAKT 관측값 아님)

시간 구간 $[0,13)$, tick=30초. 도크 D의 용량 1. T0는 시작부터 D를 점유 [0,4), T2의 정차 S2는 [4,6) 서비스, T1의 정차 S1은 [6,8) 서비스. S1은 tick 0에 도착하여 6에 서비스 시작. S2는 tick 4에 도착하여 같은 tick에 할당·시작. S1의 자재 준비 true는 [3,4), [6,13), false는 [0,3), [4,6). 따라서 중간 준비 철회가 있다.

생산 공장 P의 품목 X 초기 재고 0, tick 8 입고 12개, tick 8에 A 배치 시작 및 6개 소비, tick 10에 B 배치 시작 및 6개 소비. 두 작지의 release tick은 2, 각 6개. A는 [2,8) 실제 선택되어 라인 가용 상태이고 재고 부족, B는 그 사이 미선택; A는 [8,10) 생산 후 close, B는 [10,12) 생산 후 close. 공유 receipt의 A/B 관계는 합성 계획 수령 대상(planned recipient)이며 물질 lot 연결이 아니다. 기존 장부 비용률과 법적 제약 및 외부 수요에 대한 값은 이 추상 fixture에 입력하지 않았으므로 장부/OTIF 판정 결과는 not found.

| id | tick | 사건 | 객체/효과 |
|---|---:|---|---|
| e0 | 0 | arrive | T1,S1 |
| e1 | 3 | ready | S1 |
| e2 | 4 | not_ready | S1 |
| e3 | 4 | arrive | T2,S2 |
| e4 | 4 | release_dock | S0,D |
| e5 | 4 | service_start | S2,D |
| e6 | 6 | ready | S1 |
| e7 | 6 | release_dock | S2,D |
| e8 | 6 | service_start | S1,D |
| e9 | 8 | receipt | T1,S1,D,P:X,A,B; +12 |
| e10 | 8 | start_batch | P:X,A; -6 |
| e11 | 10 | start_batch | P:X,B; -6 |

위 12개는 검산 스크립트에 넣은 핵심 사건 목록이다. 전체 운영 로그의 모든 상태 전이는 아니다. 초기 T0 점유, S1 해제/출발, A/B release·close, 생산 후보와 라인 상태는 별도의 fixture 상태/구간 입력이다. e4/e5 및 e7/e8은 명시적 해제 후 할당 순서만 있고 e2/e3에 그와 무관한 인과 간선은 없다. 입고와 소비는 tick 8 내부의 알려진 순서를 보존한다.

### 7.3 계산과 분모

같은 입력을 사용해 이 채팅에서 JS의 정수 tick 순회와 eventId 집합/합계를 계산했다. A의 차단 정답 6, B의 0은 사전에 지정한 fixture 정답이다. 재계산에서는 $E_o,L_o,M_o$에 해당하는 합성 입력을 직접 사용했다. 알고리즘 일반화 또는 독립 엔진 oracle 검증을 주장하지 않는다.

| 지표 | 정답 | F0 | F1 | OC | F2 기대 |
|---|---:|---:|---:|---:|---:|
| 원 핵심 사건 수 | 12 | 주문투영 행 4 | 고유 사건 3(9개 미관측) | 12 | 12 |
| receipt 고유 사건 수 | 1 | 2행을 사건으로 오인 | 1 | 1 | 1 |
| 총 입고 X [개] | 12 | 24 | 12 | 12 | 12 |
| 최종 X 재고 [개] | 0 | 12(복제 입고 기준) | 0 | 0 | 0 |
| S1 대기 [tick/stop] | 6 | not observable | not observable | 6 | 6 |
| A 차단 [tick/order] | 6 | 6 | 6 | 6 | 6 |
| B 차단 [tick/order] | 0 | 6 | 6 | 0 | 0 |
| TP/FP/FN/TN [작지 수] | 1/0/0/1 | 1/1/0/0 | 1/1/0/0 | 1/0/0/1 | 기대 동일 |
| blocked F1 | 1(완전분류) | 2/3 | 2/3 | 1 | 1 |
| blocked duration MAE [tick/order] | 0 | 3 | 3 | 0 | 0 |

수렴: e9가 두 작지에 연결되어 주문 flat에 2행. 전체 핵심 12사건 중 주문 관련 고유 사건 3개, 원본이 관측되지 않은 9개, 중복 1개, 따라서 $12-9+1=4$행이다. 일반식 $F_c=\sum_e m_c(e)$이며 $m_c(e)=|\{o\in O_c:(e,o)\in R_{EO}\}|$. 같은 qualifier가 여러 개여도 고유 $(e,o)$를 한 번만 센다. 원 사건 수는 $|\{e\}|$이고 객체 참여 수는 별도다. 발산: e2와 e3가 같은 tick에 발생했어도 준비 철회가 다른 차량 도착의 원인이라는 증거는 없다. 또 truck/tour의 연속 정차가 주문 활동의 실제 직접 선후관계라는 의미도 아니다. 근거 https://doi.org/10.3390/math11122691 .

| S1 구간 상태 | tick 수 | 의미 |
|---|---:|---|
| MAT 및 DOCK 동시에 참 | 5 | [0,3), [4,6) |
| DOCK만 참 | 1 | [3,4) |
| MAT만 참 | 0 | 없음 |
| 총 raw MAT | 5 | 노출 시간 |
| 총 raw DOCK | 6 | 노출 시간 |
| raw 합 | 11 | 대기시간으로 합산하면 오류 |
| 조합 합/합집합 대기 | 6 | 180초 |
| 대기열 면적 | 6 | stop·tick; S1=6, S2=0 |
| 도크 점유 면적 | 8 | dock·tick; T0=4,T2=2,T1=2 |
| 도크 최대 동시 점유 | 1 | 반개구간 보존 |

$U_D=8/13\approx0.6154$ (capacity=1인 fixture의 13 tick 전체 분모). S1의 시간별 상태 기준 물량 준비 우선 exclusive 배분은 5 MAT + 1 DOCK, 반대로 도크 우선은 6 DOCK + 0 MAT가 된다. 양쪽 모두 시간은 보존하지만 causal claim은 다르다. 공존 mask를 원본으로 남겨야 하는 이유다.

실행 재현용 의사코드(정확히 같은 정수 구간·부호·참조를 쓰면 된다):

~~~python
H = 13
stops = [(0, 6), (4, 4)]  # [arrival, service_start)
dock = [(0, 4), (4, 6), (6, 8)]
ready = lambda k: (3 <= k < 4) or (k >= 6)
Q = [sum(a <= k < s for a, s in stops) for k in range(H)]
busy = [sum(a <= k < b for a, b in dock) for k in range(H)]
mat = {k for k in range(6) if not ready(k)}
doc = {k for k in range(6) if busy[k] == 1}
assert sum(Q) == 6 and sum(busy) == 8 and max(busy) == 1
assert (len(mat), len(doc), len(mat & doc), len(mat | doc)) == (5, 6, 5, 6)
receipt_rows = [('e9', 'A', 12), ('e9', 'B', 12)]
assert sum(q for _, _, q in receipt_rows) == 24
unique_receipts = {e: q for e, _, q in receipt_rows}
assert sum(unique_receipts.values()) == 12
assert sum(unique_receipts.values()) - 6 - 6 == 0
oracle = [6, 0]
flat = [6, 6]
# The selected-order and stock guard are fixture observations, not mined guesses.
stock = lambda k: 0 if k < 8 else (6 if k < 10 else 0)
selected = lambda o, k: o == 'A' and 2 <= k < 8
oc = [sum(selected(o, k) and stock(k) < 6 for k in range(H))
      for o in ('A', 'B')]
def mae(pred):
    return sum(abs(a-b) for a,b in zip(oracle,pred))/len(oracle)
assert oc == oracle and mae(flat) == 3 and mae(oc) == 0
~~~

이 코드는 앞서 실행한 JS의 핵심 계산을 Python으로 기술한 재현용 의사코드이며 Python으로 별도 실행했다고 주장하지 않는다. $F1=2TP/(2TP+FP+FN)$, MAE 분모는 이 fixture의 두 고유 작지. 두 주문은 동일 판 내에서 의존하므로 통계적 표본 수 n=2가 아니다. 이 사례의 독립 stochastic replication 수는 0이다. 시간 단위 30초는 내부 프로젝트 전제이며 공개 URL not found.

### 7.4 실제 반증 계획 및 정보 동일성 시험

**강한 대조군 F2가 OC와 동일 성능을 보이는 경우도 정상이다.** 관계형 SQL join으로 동일 정보를 보존한다면 OCPM이 정보 이론적으로 더 정확하다고 주장할 수 없다. F0/F1의 개선은 정보/계측 및 중복 처리의 차이이다. OC의 추가 이점은 관계 표현의 재사용성, 새로운 객체 관점 탐색 비용, 규칙의 유지보수성 등 별도 지표로 측정한다.

관측 불가능성 반례: 두 로그에서 작지 release 2, receipt 8, A 시작 8, B 시작 10이 동일하지만, 두 번째 세계에서는 관측하지 않은 다른 일로 라인이 [2,8) 동안 점유되어 있었다고 가정한다. 첫 세계의 A는 자재 때문에 6 tick 실제 차단, 둘째 세계에서는 자재가 충분해도 해당 구간에 시작 불능이므로 2.4절 정의상 0 tick. 순수 주문 사건 projection은 동일하므로 이 정보만으로 두 세계의 정답을 동시에 맞힐 수 없다. 이 반례는 별개의 합성 세계를 비교하는 식별성 설명이지 외부수요/법규/장부를 바꾼 정책 효과 실험이 아니다.

| 반증군 | 독립적으로 기록할 oracle | 기각 조건 |
|---|---|---|
| 공유 입고, 동시 다른 사건, 재방문 | 엔진 transition/quantity posting count | unique event/수량 차이 != 0 |
| 점유 해제/할당, dock capacity 변경 | 엔진 slot occupancy와 interval | 시간합/queue area 오차 != 0 tick 또는 허위 overcapacity |
| 준비 철회, 재고 재소진, 다품목 BOM | 엔진 상태 변화와 실제 start guard | 최초 준비시각만 써 실제 상태를 잘못 재현 |
| 적합 차량 없음 vs 모두 사용 중 vs 합법 휴식 | fleet eligibility mask와 선택/거절 로그 | 실제 경합과 자격/법규 문제 혼동 |
| 잠재 자재 부족, 미선택 주문, 라인 점유 | 실제 후보/라인/재고 predicate 및 기존 charge ledger | 실제 blocked 주문 또는 비용을 잘못 분류 |
| 정보 제거 ablation | 위와 동일한 동일 실행 oracle | 증거가 사라진 경우에도 무근거 확정 원인 출력 |
| 계측 ON/OFF | 수요 tape hash, legal 결과, ledger entryId, 최종 상태 hash, OTIF | 비간섭 실패 시 후속 비교 무효 |
| F1/F2/OC holdout | 판별 진단 차이와 compute cost | F1 대비 개선 없는 경우 진단 claim 기각/보류, F2 대비 우월성은 별도 실증 필요 |

동시 사건의 정확한 처리 순서는 engine의 정의에서 가져오고 새로운 tie-break가 동작에 영향을 주지 않게 한다. oracle은 정책 분석기가 추론에 사용하는 출력과 독립된 엔진 검사 또는 별도 테스트 fixture에서 읽는다. 검증 기준에서 unknown을 탈락으로 숨기지 않는다. 근거: https://doi.org/10.1016/j.is.2024.102434 ; https://doi.org/10.1007/s44311-026-00043-x ; https://doi.org/10.1007/978-3-031-82225-4_25 .

## 8. 경제학·의료통계·ML의 평가 설계 — 공유 기준판과 희귀 원인

### 8.1 단위 간 간섭: 플랫폼 경제학의 switchback

Iavor Bojinov, David Simchi-Levi, Jinglong Zhao, 2022 online/2023, Management Science 69(7), 3759–3777, Design and Analysis of Switchback Experiments, https://doi.org/10.1287/mnsc.2022.4583 . 차량 호출/시장 플랫폼의 시간 순환 실험에서 처치의 잔존 효과(carryover) 가정, 설계와 추론을 다룬다.

TAKT의 유사성은 하나의 차량을 주문 A에 할당하면 다른 주문 B의 가용성도 달라지고 이전 투어가 다음 tick의 재고·차량 상태에 남는다는 구조이다. 이는 프로젝트 모델의 논리적 귀결이며 실제 간섭 효과 크기는 not found. 서로 다른 주문을 독립적으로 처리한 것으로 간주한 A/B는 위험하다. 기본 비교 단위는 같은 외생 시나리오/seed block의 전체 판이다.

$$ Y_{j,k}(\pi_{0:k}) $$

$Y_{j,k}$는 seed block $j$의 tick $k$ 성과, $\pi_{0:k}$는 과거부터 현재까지 정책의 역사다. 시간순환 실험의 단순한 유한 carryover 가정 $Y_{j,k}(\pi_{0:k})=Y_{j,k}(\pi_{k-m:k})$에서 $m$은 잔존 길이 tick이다. TAKT의 재고와 장부 누적은 긴 잔존을 만들 수 있으므로 $m$의 실증값 없이 짧은 정책 교대 실험을 적용하지 않는다. 동일 초기 snapshot에서 전체 horizon으로 정책을 비교하는 것이 먼저다. branch 비교에서는 분기 후 외생 이벤트 tape와 RNG stream을 고정하되 내생 경로는 달라지는 것을 허용한다. 기존 장부/법규/외부 수요 불변.

### 8.2 의료 진단의 희귀 양성: precision의 배포 분포 의존

Juliet A. Usher-Smith, Stephen J. Sharp, Simon J. Griffin, 2016, BMJ 353:i3139, The spectrum effect in tests for risk prediction, screening, and diagnosis, https://doi.org/10.1136/bmj.i3139 . 최근 연구 이전의 기반으로, 대상 모집단의 심각도/특성 분포가 달라지면 민감도와 특이도 자체도 달라질 수 있음을 강조한다. 이 원리를 rare fault 과대표집에 적용한다.

$$ Se=\frac{TP}{TP+FN},\quad Sp=\frac{TN}{TN+FP},\quad p=P(Y=1), $$
$$ PPV(p)=\frac{Se\,p}{Se\,p+(1-Sp)(1-p)}. $$

$Y=1$은 사전 정의한 실제 blocked order 또는 실제 장애 원인(둘을 섞지 않음), $p$는 배포 모집단에서 해당 양성 비율, $Se,Sp$는 동일 배포 분포의 조건부 성능, PPV는 positive predictive value/precision이다. 분모 0이면 NA. 단순 Bayes 식이며 양성/음성 내 조건부 분포가 같다는 전이 조건이 필요하다.

가상의 계산 예: $Se=0.9, Sp=0.95$일 때, 균형 검증표본 $p=0.5$의 precision은 0.45/(0.45+0.025)=94.74%, 배포 $p=0.01$의 precision은 0.009/(0.009+0.0495)=15.38%. 이 숫자는 수식 설명용 가정이며 실측 TAKT 지표가 아니다. 따라서 희귀 원인 stress set의 macro F1 또는 precision을 운영 전체의 precision으로 홍보하지 않는다. 배포 비중 및 양성 내부의 난이도·고장 크기 분포가 없으면 not found. 임의의 균등 분포로 대체하지 않는다.

### 8.3 공유 기준판의 시간 변화: 적응형 임상 플랫폼 연구

Tyler Bonnett, Gail E. Potter, Lori E. Dodd, 2025, Clinical Trials 22(4), 471–481, Examining the bias-efficiency tradeoff from incorporation of nonconcurrent controls in platform trials: A simulation study example from the adaptive COVID-19 treatment trial, https://doi.org/10.1177/17407745251313928 ; https://pubmed.ncbi.nlm.nih.gov/39921419/ . 공통 대조군 및 서로 다른 시간에 수집된 control의 사용 문제를 모의 연구로 다룬다. 이웃 분야 원리: 표본을 재사용해도 새로운 독립 정보를 추가하는 것이 아니며 과거 baseline과 현재 treatment의 환경 차이가 교란될 수 있다. 이번 조사는 서지와 초록 확인 수준이며 임상 수치 결과는 not found.

TAKT에 적용하면 같은 baselineRunId의 재사용은 허용하되, 동일 engine/config/demand/seed snapshot의 완전한 짝인지 먼저 확인한다. 구버전 engine의 baseline을 최신 engine의 policy와 곧바로 빼지 않는다. baseline이 새 정책 대비 구버전 장부/수요라면 동일 조건으로 재실행하거나 별도 관측 비교로 표시한다.

모든 팔이 존재하는 block $j$의 metric vector $\mathbf Y_j=(Y_{Bj},Y_{Aj},Y_{Cj})$를 저장한다. 공통 baseline 대비 contrast $d_{Aj}=Y_{Aj}-Y_{Bj}$, $d_{Cj}=Y_{Cj}-Y_{Bj}$. 독립 block $j=1,\dots,n$에 대해 표본 공분산은

$$ \hat\Sigma_{AC}=\frac{1}{n-1}\sum_j(d_{Aj}-\bar d_A)(d_{Cj}-\bar d_C),\qquad
\widehat{\operatorname{Cov}}(\bar d_A,\bar d_C)=\hat\Sigma_{AC}/n. $$

단위는 해당 metric 단위의 제곱. 공통 기준판을 재표집할 때 A·C와 함께 같은 block index를 뽑는다. $d_A-d_C=Y_A-Y_C$의 구간은 공분산을 반영하여 구한다. missing arm이 있으면 동일 완전 block을 사용한 결과와 각 pair별 가능한 표본의 차이를 표기하고, 결측을 baseline 복제로 채우지 않는다. 이는 일반 보고서의 covariance 논리를 실제 공유 baseline 기록 방식으로 구체화한 제안이다.

### 8.4 강화학습 평가의 최근 근거 — robust aggregate와 seed uncertainty

Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron C. Courville, Marc Bellemare, 2021, NeurIPS 34, Deep Reinforcement Learning at the Edge of the Statistical Precipice. https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://arxiv.org/abs/2108.13264 ; 코드 https://github.com/google-research/rliable . 제한된 반복에서 단일 point estimate가 잘못된 결론을 줄 수 있음을 보여주고 구간·performance profile·interquartile mean(IQM) 및 stratified bootstrap을 제안했다.

TAKT의 효과분포 $d$에서 사전 정의한 가중치와 동일 단위/부호(양수 개선)를 쓴다. 예: 진단 MAE 감소 tick/order, OTIF 증가 percentage point, 장부 비용 절감 cost unit. 이를 한 무단위 평균으로 합치지 않는다.

$$ G(x)=\sum_h\pi_h P(d_h\ge x),\qquad
\widehat G(x)=\sum_h\pi_h n_h^{-1}\sum_j1(d_{hj}\ge x). $$

$G(x)$는 배포 strata의 효과가 임계값 $x$ 이상일 확률, $\pi_h$는 모집단 가중치, $n_h$는 독립 seed block 수. 동일 block에서 팔을 함께 재표집하고 필요시 strata 간 공분산을 보존한다. $x=0$은 개선 방향의 분포, $x=\delta$는 사전 정의한 의미 있는 개선 크기이다. 보조 강건 요약 IQM은 효과 분포의 25~75백분위 구간 평균: $2\int_{0.25}^{0.75}Q_d(u)du$, $Q_d$는 가중 효과 quantile. 극단적으로 나쁜 장애를 trimming으로 숨기지 않도록 최악 strata와 법규/blocked-order guardrail은 별도 유지한다. IQM을 기존 총비용 장부나 판정 계약의 대체지표로 쓰지 않는다.

rliable의 공개 코드는 고정 task 목록에 대한 run 재표집과 task까지 재표집하는 방식을 구분한다: https://github.com/google-research/rliable/blob/master/rliable/library.py . TAKT의 Leipzig, Skoda, Mikawa, Asan, Spartanburg는 임의 모집단에서 무작위로 뽑은 공장이 아니라 사전에 선택한 판이므로 임의 새 공장 전체에 외삽하기 위한 task bootstrap은 부적절할 수 있다. 같은 seed가 여러 시나리오에 공통 외생 realization을 제공하면 시나리오별 독립 resampling도 부적절하다.

### 8.5 배포 모집단과 주장별 분모

배포 모집단을 $h=(board,flowType,faultType,loadRegime,\dots)$로 먼저 정의한다. 층화 단위는 정책 변경 후의 사후 상태가 아니라 사전 외생 조건 또는 명시된 대상 모집단으로 고정한다. 배포 $\pi_h$를 측정하지 못했으면 scenario-specific와 균등 benchmark, rare-fault stress 결과만 분리하여 공개한다.

| 평가 주장 | 관측 분모 | 독립 sampling unit | 우선적인 uncertainty |
|---|---|---|---|
| 사건·수량 보존 | 유일 eventId/postingId | 결정론 fixture는 통계 반복 아님 | exact mismatch, 불명 항목 |
| 대기 시간 진단 | 고유 eligible 정차/요청, 동일 horizon | 동일 seed block | paired MAE 차이, block CI |
| 실제 차단 | 사전 정의 eligible 작지, unknown 포함 | 동일 seed block | confusion 합계, coverage, block CI |
| 희귀 고장 원인 | 해당 fault/negative 코호트 | 원인 층 내 seed block 또는 공통 외생 block | strata별 성능과 실제 배포 가중/감도 |
| 비용/OTIF 정책 효과 | 기존 ledger 및 due-in-horizon 주문 | sealed baseline과 treatment를 포함한 block | paired contrast, 다중성, 기존 판정 계약 |
| 새로운 공장으로 전이 | 별도 지정한 외부 판/실물 공장 | 실측 sampling frame 또는 독립 시나리오 추출 | 이번 연구에서 외부 표본 not found |

작지 분류의 unknown에 대해 전체 denominator를 숨기지 않는다. $N$ eligible, $a$ correct known, $u$ unknown이면 전체 accuracy의 가능한 범위는 $[a/N,(a+u)/N]$이다(unknown 정답을 전혀 모르는 경우). 자동으로 맞혔다고 간주하지 않는다. 클래스별 recall/precision도 unknown의 양성 여부에 대한 경계를 별도로 기록한다. 배포 비중의 불확실성은 여러 $\pi_h$ 가정에 대한 민감도 또는 독립 분포 추정 자료의 불확실성을 함께 분석한다.

사전 지정한 $m$개의 primary contrast에서 가족 오류를 관리할 방법의 하나로 각 구간의 오류를 $\alpha/m$으로 둘 수 있다(합집합 상계). 또는 block의 joint bootstrap 최대통계량을 사용하고 전제·버전을 기록한다. 작은 n에서 bootstrap의 실제 coverage를 보장하지 않으며 합성 fixture의 수천 tick을 독립 표본으로 이용하지 않는다. 어떤 방법이 모든 판에 최적인지, 요구 seed 수의 보편값은 not found. 방법 기반: https://doi.org/10.1287/mnsc.2022.4583 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://doi.org/10.1136/bmj.i3139 .

## 9. 적용 계획, 연구 주장 레코드, 불확실성의 한계

### 9.1 구현 순서와 채택 판정

A. 현재 엔진의 실제 객체 ID와 전이, 수량·장부 posting, legal/dispatch/line guard 훅을 찾아 read-only log를 추가한다. 엔진의 현행 실행 경로가 우선이며 문헌에 맞추려고 물리와 장부를 변경하지 않는다.

B. 7절 fixture와 추가 반례를 실제 test harness에서 실행한다. 동일 seed/외부수요/초기상태에 대해 계측 on/off의 기존 총비용, 장부 항목, OTIF, legal violations, 기존 blocked 지표, 상태 hash를 비교한다. 결정론적 integer tick과 count 보존은 오차 0을 요구하는 본 연구 제안이다. 부동소수점 수량이 있다면 엔진 정밀도와 허용오차를 먼저 고정한다.

C. OCEL 2.0 round-trip 및 quantity sidecar를 QRPM 계열 도구로 검증한다. 원본 ID와 signed quantity postings, 시간 상태 달력 및 source hash를 보존한다.

D. F0/F1/F2/OC, 그리고 상태 guard 하나씩 제거한 분석을 같은 실행 기록에 적용한다. 실제 oracle 접근권한과 tuning/test seed를 분리한다. F2 대비 개선이 없으면 정보 표현 자체의 정확도 우위는 주장하지 않는다. 다만 유지보수 비용·쿼리 시간 등의 별도 장점은 독립 시험 대상이다.

E. 고정 holdout block에서 blocked-duration MAE 감소와 클래스별 탐지 정확도, false positives, unknown coverage를 보고한다. 기존 판정 계약의 승인 기준에 합의하기 전 임의의 채택 수치로 결론 내리지 않는다. 이번 조사에서는 실제 최소 효과 크기 $\delta$ 및 표본 수는 not found.

F. 그 이후에만 실제 배차/도크/재고 정책 변경 후보를 평가한다. 실험 팔이 기존 장부·법규·외부 수요·기간을 변경하지 않는지 확인한다. 로그 형식의 비교로 총비용이나 OTIF가 낮아졌다고 주장하면 오히려 비간섭 또는 집계 결함이다.

### 9.2 지식베이스에 추가해야 할 주장 필드

| 필드 | 의미 |
|---|---|
| claimId, question, claimType | identity-conservation / diagnosis / predictive / policy-effect를 구분 |
| logSchemaVersion, quantityContractVersion, stateDefinitionVersion | 동일 이름 상태의 버전·실제 guard 코드 참조 |
| eventScope, entityRoles, validTime, availableTime | 사건의 물리적 의미와 관계의 시간 의미 |
| population, stratumWeightSource, unknownCoverage | 배포 분포, 희귀 원인 과대표집 여부, 미관측 분모 |
| independentUnit, seedBlockId, baselineRunId, sharedControlGroup | 공통 기준판/외생 stream의 의존성 |
| estimand, numerator, denominator, units, horizon | 주문 평균인지 tick 가중인지, 미완료 포함 여부 |
| contrastVector, multiplicityFamily, uncertaintyMethod | 여러 정책·시나리오 공통 구간 분석 |
| evidenceHash, sourcesURL, sourceVenueYear, evidenceLevel | 논문/표준/데이터/합성/실제 실행을 구분 |
| oracleProvenance, trainTestSplit, noLeakageResult | 추론 경로와 정답 생성 분리 |
| negativeControl, counterexample, guardrail, decision | 위반·보류·채택 및 실패를 함께 저장 |

이 스키마는 권고이며 외부 표준이 정한 필수 열이라는 뜻이 아니다. 근거: https://doi.org/10.1007/978-3-031-82225-4_25 ; https://doi.org/10.1007/s44311-026-00043-x ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html .

### 9.3 근거 수준과 공백

| 구분 | 현재 판정 |
|---|---|
| 확립: 다객체 관계·고유 ID와 수량 합의 대수적 보존 | 정의와 전제에 따라 검산 가능, OCEL/QRPM 문헌 근거 |
| 확립: 유한 horizon queue area 항등식, 조건부 확률, 공유 baseline 공분산 | 수학적 관계; 실제 로그가 정확하다는 보장은 없음 |
| 문헌 사례: 항만·조달·생산선 | 특정 경계와 데이터/모의 시나리오에서의 관측만 인정 |
| 일반 구현 권고: 상태 달력, bitemporal field, QEL sidecar | 전이의 타당성 높음, TAKT 실제 계측 미실행 |
| 가설: 진단 개선, 도크 정책이 정지 비용 감소, ML 상태 자동 탐색 | 실제 독립 holdout과 반사실 실험 필요 |
| 최근 동향: 2026 SA-OCPM 및 OCEL 2.1 | 비심사 초판·pre-release; 확정 표준/성능으로 인용 금지 |
| 실제 TAKT 소형판 instrumentation 및 F2 벤치마크 | not found / 미실행 |
| 실제 물류 차단 oracle이 있는 공개 다객체 로그 | not found |
| 동일 정보량에서 OCPM이 SQL flat보다 진단 정확도가 우월하다는 실증 | not found |
| 실제 재고 lot 계보의 복구 | not found; 금지된 가정 |
| 지연 시간과 비용의 인과 기여, 개선율·신뢰구간 | not found |
| 항만 자료의 원시 데이터·도구별 버전/속도/라이선스 전수 검증 | not found |
| 실제 배포 fault/board/load 가중치 및 최적 seed 수 | not found |

접근 한계: ScienceDirect 일부 403, MDPI 429, Zenodo 일부 및 Preprints.org cache miss, PDF 스크린샷 시도(RWTH 시드 논문, Park–van der Aalst, ECMS 원문) cache miss. 성공한 원문 텍스트/저자 사본 및 공식 레코드와 검색 인덱스의 출판사 발췌를 사용했으며, 확인하지 못한 표의 상세 수치나 저자명은 만들지 않았다. 이 보고서에서 제시한 소형판 결과는 실제 계산이지만 합성 상태 입력이 정답을 완전히 정의하므로 경험적 일반화 근거가 아니다. 소형판의 비용률·legal guard·실제 수요 tape를 구현하지 않았으며 실제 엔진에서의 비간섭은 추가 검증 대상이다.

## 10. 최종 권고 매핑 — 이 시각이 TAKT에 바꾸는 것

| ID | 이웃 분야·최근 동향이 바꾸는 것 | 근거 원문/공식 URL |
|---|---|---|
| A01 | OCEL과 QRPM식 수량 사건을 결합. 실제 plant-item 계정만 사용하고 lot 창작 금지 | https://doi.org/10.1007/978-3-031-82225-4_25 ; https://github.com/rwth-pads/qrpm |
| A02 | 발생/기록/가용/계획 시각 및 관계 유효시각 분리 | https://ref.gs1.org/epcis/ObjectEvent ; https://reference.dcsa.org/content/standards/industry-blueprint/current/industry-blueprint-vessel-journey ; https://arxiv.org/abs/2406.07596 |
| A03 | 차량·도크 점유와 요청별 대기를 queue area로 독립 검산 | https://doi.org/10.1287/opre.2013.1193 |
| A04 | 최초 readiness가 아닌 시간별 동시 제약 mask와 unknown을 보관 | https://doi.org/10.1016/j.is.2024.102434 ; https://doi.org/10.1007/s12599-024-00868-5 ; https://www.preprints.org/manuscript/202611.3002 |
| A05 | 병목/잠재 부족/실제 차단/기존 장부 정지를 분리하고 실제 guard를 확인 | https://doi.org/10.1016/j.jmsy.2021.07.016 ; https://doi.org/10.1007/978-3-031-82225-4_25 |
| A06 | 항만 사례처럼 시간의 시작·종료 및 방문 유형별 분모를 사전에 선언 | https://doi.org/10.3390/logistics10020051 ; https://doi.org/10.3390/jmse14151392 ; https://doi.org/10.1016/j.dib.2024.110906 |
| A07 | 조달/공급망 OPG의 교훈을 적용해 규칙별 eligible/unknown과 관계 보존을 검사 | https://doi.org/10.1016/j.compind.2024.104170 ; https://doi.org/10.1109/ACCESS.2024.3462852 ; https://doi.org/10.7148/2025-0427 |
| A08 | 공개 로그 테스트 세트를 확장: container v3, 실제 IoT 항만, 합성 재고 상태, temporal graph | https://zenodo.org/records/18373888 ; https://zenodo.org/records/22019684 ; https://zenodo.org/records/22140119 ; https://zenodo.org/records/10824628 |
| A09 | OCEL 2.0을 고정하고 2.1 pre-release는 별도 검증, 관계·수량·시각 결함 주입 | https://arxiv.org/abs/2403.01975 ; https://www.ocel-standard.org/2.1/ocel20_specification.pdf ; https://doi.org/10.1007/s44311-026-00043-x ; https://doi.org/10.1016/j.is.2026.102766 |
| A10 | 상태가 있는 OC와 없는 평탄화뿐 아니라 정보 동일 관계형 F2를 대조군으로 추가 | https://doi.org/10.3390/math11122691 ; https://doi.org/10.1016/j.is.2024.102434 ; https://doi.org/10.1007/978-3-031-82225-4_25 |
| A11 | 정책은 전체 판/seed block으로 비교, 개별 주문을 독립 처치로 보지 않고 간섭·잔존 효과 구분 | https://doi.org/10.1287/mnsc.2022.4583 |
| A12 | 희귀 원인의 과대표집을 운영 분포와 분리하고 precision의 배포 민감도를 분석 | https://doi.org/10.1136/bmj.i3139 |
| A13 | 공유 baseline의 재사용 의존성과 engine 버전 변화를 기록, paired joint contrasts 유지 | https://doi.org/10.1177/17407745251313928 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html |
| A14 | 판·시드별 분포와 interval, 보조 IQM/profile; 기존 비용·OTIF·법규·수요·blocked 계약은 별도 불변 | https://github.com/google-research/rliable ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://doi.org/10.1287/mnsc.2022.4583 |
