---
id: X015-webgpt-practice
question_id: X015
domain: dispatch-loading
source: webgpt-practice
title: 의사결정 손실 중심 예측 교정
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #15 — 도착시각 예측 오차를 줄이는 것과 실제 더 좋은 배차를 고르는 것이 같은 목표인지 따로 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X015 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X015 연구보고서 — 결정 지향 예측의 현장 적용: 배차, 적재, 운영 표준 및 벤더

조사일: 2026-11-28 (KST). 대상: TAKT 자동차 부품 인바운드 지역 물류 판. 일반 채팅의 웹 검색과 GitHub 조회로 수행. Deep Research 미사용.

## 0. 요약 및 기존 보고서와의 차이

**현장 관점 결론: 가능성이 있고 실험할 이유가 충분하지만, 현장 배차에서 SPO+ 자체가 기존 예측 손실보다 우수하다는 직접적인 공개 실증은 not found.** 기업은 이미 예측과 공동 최적화, 위험을 반영한 평가함수, 실제 운영 지표에 따른 실험을 결합한다. 그러나 ETA 정확도 개선, 경로 최적화 도입 효과, 결정 지향 감독학습(SPO)의 순수 효과를 혼동하면 안 된다.

기존 일반 보고서의 전체 내용을 GitHub에서 조회했다(blob SHA 6709bb1e470957af023b0fe92b9519497e84dcba). 그 보고서는 SPO+ 이론, SPO-tree, PyEPO, PredOpt, Warcraft 등 및 합성 두 경로의 재현을 다루고 있다. 따라서 여기서는 그 내용을 반복하지 않고 운영 인터페이스, 데이터 시점, 기업 사례, 물리 제약의 실무 해석, 실제 산업 데이터, 운영 검증 계약을 중심으로 다룬다. 요청된 SPO 수식은 현장 인터페이스를 이해하는 데 필요한 최소 범위에서 원 출처와 함께 제시한다.
기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md
과제: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/prompts/X015.md

| 구분 | 이번 조사 판정 | 근거 |
|---|---|---|
| 예측 모델과 배차 최적화기를 분리하고 연결 | [운영사례] DoorDash와 Uber에서 확인 | https://careersatdoordash.com/blog/using-ml-and-optimization-to-solve-doordashs-dispatch-problem/ ; https://www.uber.com/us/en/blog/deepeta-how-uber-predicts-arrival-times/ |
| 예측 손실에 업무상 비대칭을 반영 | [운영사례] DoorDash ETA의 비대칭 MSE | https://careersatdoordash.com/blog/improving-eta-prediction-accuracy-for-long-tail-events/ |
| 적재·운행·정차 제약을 분리하고 매 정차 뒤 재검사 | [공식 지침/법규, 벤더 기능] 적재 감소 시 축 과부하 가능 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://developers.google.com/maps/documentation/route-optimization/concepts/load-demands-limits |
| 운송 데이터의 예정/실제 단계 구분 | [OEM 실행 가이드] VW VDA 메시지 체계 | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf |
| 실무 배차에서 예측 정확도 불변/악화 + regret 감소의 통제 비교 | [미확인] not found | 위 기업 문서들은 해당 비교를 공개하지 않음 |
| 실제 TAKT 29대 신규 학습 및 시험 결과 | [미실행] not found | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md |
| 이 보고서의 신규 직접 시험 | [합성 단위 시험] 29×29 공동배정, 표준 손실 대 regret 학습, 분포 변화 반례 | §7 코드와 출력, 실제 게임 결과 아님 |

표기: [정리] 수학적 성질; [규정] 적용 범위가 있는 법규; [표준/지침] 공개 표준 또는 가이드의 확인된 내용; [벤더 기능] 제공자의 문서에 명시된 기능; [운영사례] 제공자가 발표한 현장 경험·수치; [제안] TAKT 적용을 위한 본 보고서의 설계; [합성] 직접 구성한 시험; [미확인] not found. 벤더 발표는 독립적인 인과 검증으로 격상하지 않는다. 표준 전문을 구매하지 않았으므로 공개 초록/미리보기 범위를 넘는 조항은 주장하지 않는다.

## 1. 현장 데이터: 예측 시점에 무엇을 알고 있는가

### 1.1 자동차 공급망의 메시지와 실제 사건

Volkswagen Konzernlogistik, 2023, Change Management Logistics Service Provider EDI 2023, p. 8 및 관련 프로세스 도표는 다음과 같이 운송 메시지를 배치한다. 이것은 특정 OEM의 공개 구현 가이드이며 모든 제조사의 같은 구현을 보장하지 않는다.
원문: https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf

| 단계 | 메시지 | 작성 주체 | TAKT의 시점과 용도(제안) |
|---|---|---|---|
| 수요 예고 | VDA 4984 Delivery schedule | VW | 공개된 품목·필요량·납기 계획만 입력 |
| 출하 계획 | VDA 4933 T1 Transport order | 공급사 | 수송 요청, 예정 화물·적재 단위, 후보 생성 |
| 실제 출하 | VDA 4987 Delivery Note | 공급사 | 해당 사건이 공개된 이후의 현재 적재, 앞선 배차의 사후 라벨 |
| 운송 진행 | VDA 4945 Transport status report | 운송업체 | 실제 구간/운송 수단 및 상태, 수신 이후의 재배차 |
| 입고 확인 | Reception | VW | 물리적 입고 확인, 이전 배차 결과 라벨 |

이 가이드의 cross-dock 예시는 출하, 운송업체 수거, cross-dock 도착, 입고, 출고, 재수거, 최종 납품, 최종 입고를 별개 사건으로 놓는다. 따라서 운송 완료와 공장 사용 가능 재고 시점을 하나의 timestamp로 덮어쓰지 않는 것을 추천한다. 메시지에서 TLU(Transport Loading Unit) 식별과 구간 및 운송수단 정보가 구별된다. 출처: 위 VW 가이드 p. 7–8.

GS1 EPCIS 2.0.0(2022) 및 ObjectEvent 데이터 모델에는 eventTime(사건 발생 시점), recordTime(저장소 기록 시점), errorDeclaration(이전 사건의 오류 선언), readPoint(읽기 지점) 등이 있다. recordTime은 사건 자체의 의미가 아니라 저장소의 관리 시각이다. 이를 우리 엔진에서 발생 시각과 관측 가능 시각을 나누는 참고로 사용한다. 다만 기록시각만으로 모든 다운스트림 시스템에 실제 공개되었다고 단정하지 않는다.
https://ref.gs1.org/standards/epcis/2.0.0/
https://ref.gs1.org/epcis/ObjectEvent

[벤더 기능] Microsoft Azure Machine Learning의 point-in-time join 문서는 source_delay와 temporal_join_lookback을 별도로 관리한다. Azure Databricks 문서도 관측 시점 이전의 최근 값에 결합하도록 안내한다. 미래의 완료 후 값이 훈련 데이터로 새어 들어가면 운영 정확도를 과대평가할 수 있기 때문이다. 두 문서의 기준 시각을 TAKT에서는 라벨 완료 시각이 아니라 **배차를 선택하는 순간**으로 설정한다.
https://learn.microsoft.com/en-us/azure/machine-learning/offline-retrieval-point-in-time-join-concepts?view=azureml-api-2
https://learn.microsoft.com/en-us/azure/databricks/machine-learning/feature-store/time-series

[제안] 각 사건 e에 발생 t_e, 기록 t_r, 실제 의사결정 서비스에 도달한 t_p, 정정 버전 v를 저장한다. 결정 시각 t의 정보 집합은 다음과 같다.

$$
\mathcal F_t=\{e:t_p(e)\le t,\;t_e(e)\le t\}
\cup \{\text{미리 공표된 계획 }p:t_p(p)\le t\}.
$$

시간 단위는 tick(30초). 미래 계획의 예정 시각은 t 이후일 수 있으나 미래 실제 사건은 불가하다. 동일 ID의 정정은 해당 시점까지 공개된 최신 버전만 선택한다. 데이터 저장소의 현재 최신값으로 과거 상태를 다시 생성하지 않는다. 원리 근거: 위 EPCIS 및 Microsoft 문서. TAKT 스키마 자체는 제안이다.

### 1.2 실무 스키마 계약

| 개체 | 결정 시점 특성(입력) | 후일 확정되는 라벨/진단 |
|---|---|---|
| 트랙터 | ID, 위치, 공차 축중·휠베이스·커플러 위치, 가용성 | 실제 점유 종료, 연료·운행/정차 tick |
| 트레일러 | 별도 ID, 연결상태, 자체 중량·축군·적재구획·공간·고정점, 현재 화물 | 정차별 하중, 실제 점유·연결 시간 |
| 운전자 | 별도 ID, 공개된 근무/주행/휴식 타이머 | 실제 휴게·가용 시각·위반 |
| 화물/작지 | 수송 ID, 품목, 수량·단위, 포장 크기/중량, 공개된 수거/납기 | 수거/입고·공장 사용 가능 시점, 작지 닫힘 |
| 정차/도크 | ID, 예약창, 현 대기열, 알려진 처리율, 이용 가능 도크 | 도착, 작업 시작, 작업 완료, 출발 |
| 생산 | 공개 재고·BOM·작지·라인 가용 상태 | 정지 비용, 지각 비용, 실제 미래 생산 이벤트 |
| 계획 | 시점, 후보 ID, 정차 순서, 결속/적재 검증, 보류 가능 여부, 예상 시간 | 실제 후보별 시간과 비용, regret, 검열표시 |

근거 및 인터페이스 참고: https://developers.google.com/maps/documentation/route-optimization/route-plan ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/7f5549480717417695a507434980c980.html?locale=en-US ; https://ref.gs1.org/epcis/ObjectEvent . 위 필드가 모든 VDA 메시지에 실제 포함된다고 주장하는 것은 아니다.

[제안] 누출 검증을 학습 전 실행한다. (a) 미래 사건의 값을 변경해도 현재 특성 hash가 그대로인지, (b) 정정이 뒤늦게 도착한 레코드를 과거 입력에서 배제하는지, (c) 예정 시간과 실제 시간을 서로 다른 컬럼으로 보존하는지, (d) seed 및 oracle 결과, 미래 난수 상태가 feature에 포함되지 않는지 확인한다. 학습 그룹은 seed/run 단위, 실제 평가 시에도 동일한 as-of join 코드를 사용한다. 감독학습을 위해 사후 라벨을 만들 수는 있지만 모델 입력으로 노출하지 않는다. 근거: 위 Microsoft 시점 결합 문서; https://committee.iso.org/standard/35736.html .

## 2. 현장 TMS와 물리·법률: 학습이 바꿀 수 없는 것

### 2.1 벤더의 기능 비교

| 벤더/기술 | 확인된 실무 기능 | 우리 적용 시 함정 |
|---|---|---|
| SAP S/4HANA TM, 2025 FPS01(2026-02), Definition of Combination Resources | 트랙터+수동 차량 자원을 고정 결합으로 묶고 조합 수준에서 VSR 최적화. 고정 결합과 변경 가능한 조합을 구분 | 트랙터와 트레일러를 단일 영구 ID로 합치지 않는다. 현 엔진에서 교환 불가면 실험 중 허용하지 않는다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/7f5549480717417695a507434980c980.html?locale=en-US |
| SAP APO 7.0 Vehicle Resource | 용량에 최대 8개 차원·단위 사용 가능, 중량·부피는 기본 정의. 교대에 따른 가용성 및 finite planning 설정 | kg, m³, 개수 등 단위를 맞추고 법정 축중은 별도 검증한다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175205/c024732a-c275-4f8b-8870-f38d59baa62e.html |
| Google Route Optimization API | shipment/vehicle/visit 분리, loadDemands/loadLimits, 차량 제한, 시간창, 휴게, 비용, 누락 penalty, 정차 서비스시간 | 적재 타입 키가 일치해야 용량 차감된다. 의무 배송과 누락 가능 배송을 혼동하면 비용을 줄이는 대신 수요가 사라진다. https://developers.google.com/maps/documentation/route-optimization/concepts/load-demands-limits ; https://developers.google.com/maps/documentation/route-optimization/parameter-list |
| HERE Tour Planning API | 다차량·용량·시간창·수거배송; 복잡한 조건에는 계산시간 증가 | 데이터 제공자가 같은 결과나 최적성 증명을 보장한다고 간주하지 않는다. 문서상의 동기 제한은 250 jobs, 35 vehicle types(차량 대수가 아님). https://docs.here.com/tour-planning/docs/quick-start |
| Google OR-Tools Routing | 용량·시간창·자원·누락 방문 등의 VRP를 제공; 큰 문제에서 좋은 근사해만 반환될 수 있음 | 같은 solver 버전·시간 제한·fallback·feasible mask를 고정한다. https://developers.google.com/optimization/routing |

이 문서들은 감독학습 손실을 SPO+로 최적화한다는 증거가 아니다. API 비용항목이 TAKT 원 장부를 그대로 구현한다는 증거도 not found. 벤더는 실무 모델의 구조와 경계의 참고이며, 엔진 교체 제안이 아니다.

Google Time Windows 문서에서 정차 timeWindows는 서비스 시작에 적용되며, 서비스 종료가 정차 시간창을 넘는 경우도 가능하되 차량·전역 운행 범위를 지켜야 한다. TAKT 도크가 하역 종료까지 포함하는 약속이라면 같은 필드를 그대로 매핑하지 말아야 한다. https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows

[제안] 정차 k의 시간 식은

$$
a_k=d_{k-1}+\tau_{k-1,k},\quad
b_k=\max(a_k,e_k,u_k),\quad d_k=b_k+h_k .
$$

a=도착, b=작업 시작, d=출발, tau=이동시간, e=창의 개시, u=도크 실제 가용 시각, h=서비스시간(모두 tick). 추가 휴게·연결 작업은 해당 실제 사건에 따라 중복 없이 더한다. 시작 제한이면 b_k≤l_k, 완료 제한이면 d_k≤l_k. 계획 시 u, tau는 예측 또는 예약 기반이고 실제 운행에서는 다시 평가한다. 운영에서 필요한 시간 모델과 결정 학습 점수는 별개이다.
근거: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows .

### 2.2 매 정차 뒤 적재 재검증: 실무 안전 근거

UK Driver and Vehicle Standards Agency의 공식 안내(2023년 공개)에서는 부분 수거/하역이 전체 중량, 개별 축중, 결속과 안정성에 미치는 영향을 고려하라고 설명한다. 짐을 내리면 총중량은 감소하지만 하중 분포가 바뀌어 개별 축이 과부하될 수 있다(diminishing load effect). 영국 가이드를 독일·한국·미국의 법 자체로 간주하지 않는다.
https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics

IMO/ILO/UNECE 공동 CTU Code는 비강제적 글로벌 적재/취급 실무 지침이다. 이 지침의 지위와 적용 범위는 UNECE 공식 소개에서 확인했다. 현지 구속력 있는 규정과 혼동하지 않는다.
https://unece.org/transport/documents/standards/ctu-code

EU Directive 96/53/EC Annex I의 2019-08-14 통합문에는 일부 5·6축 차량조합의 40 t 등 차량구성에 따른 총중량 및 축중 조건이 있다. 이는 해당 통합문 예시이지 2026년 모든 지역과 모든 차량의 적용 상한이 아니다. 기존 엔진의 지역·차량별 법률 버전을 동결하고 새로운 규정 반영은 별도 변경 실험으로 취급한다. 현재 TAKT 차량별 실제 제원 및 인증 플레이트: not found.
https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A01996L0053-20190814

[정리/제안] 하중 계산의 간단한 정적 검산 예. 반트레일러 kingpin 위치를 x=0, 뒤 축군의 등가 지지점 x=L로 놓고, 공차와 화물의 모든 구성요소 i에 질량 m_i[kg], 위치 x_i[m]가 주어진다고 가정한다. 힘을 중력가속도 g로 나눈 kg-equivalent로 표현하면

$$
M=\sum_i m_i,\quad A=\frac{\sum_i m_i x_i}{L},\quad K=M-A.
$$

A=트레일러 축군에 전달되는 등가질량, K=kingpin 수직하중. 트랙터 공차 앞/뒤 축중 F_0,R_0, 휠베이스 B[m], 앞축에서 fifth wheel까지 거리 f[m]이면

$$
F=F_0+K(1-f/B),\quad R=R_0+Kf/B .
$$

따라서 F+R+A=F_0+R_0+M. 힘 단위 N이 필요한 경우 각 항에 g를 곱한다. 이는 정적 평면 두 지지점 자유물체의 힘과 모멘트 평형에서 직접 도출한 단위시험용 근사다. 다축 내 분담, 제동·횡가속, 측면 무게중심, 실제 suspension, 타이어, 킹핀 및 차체 허용하중, 결속을 대체하지 않는다. OEM별 실제 축분배 인증 및 변형계수: not found. 정차별 검사 필요성의 근거는 위 DVSA 가이드이다.

**검증 케이스 L-01 [합성, 실제 법적 한도가 아님]**: L=8m, 트레일러 공차 6000kg@4m, 앞쪽 화물 8000kg@2m, 뒤쪽 화물 4000kg@10m(축 뒤 오버행), 트랙터 F_0=4500kg, R_0=3000kg, B=4m, f=3.6m. 시험용 뒤축 최대값 10500kg으로 임의 설정한다.

| 상태 | 트레일러 질량 kg | K kg | A kg | F kg | R kg | 조합 총질량 kg | 판정(뒤축 한도만) |
|---|---:|---:|---:|---:|---:|---:|---|
| 최초 | 18000 | 8000 | 10000 | 5300 | 10200 | 25500 | 통과 |
| 뒤 화물 4000kg 하역 | 14000 | 9000 | 5000 | 5400 | 11100 | 21500 | 실패 |

이는 직접 산술 계산한 경계 사례로, 실제 트레일러에 해당 오버행·적재가 허용됨을 전제하지 않는다. 최초 전체 제약을 통과했다는 주장도 아니다. 목적은 총중량 감소만 보고 feasible이라고 판단하는 버그를 검출하는 것이다. 실제 차량의 3D 적재, 축별 하중, 구조·결속 검사기의 회귀 케이스로 사용하되 엔진 제원을 입력하면 다시 계산해야 한다.

추가 시험: L-02 같은 트레일러를 다른 트랙터에 연결(공차축중과 fifth wheel 위치를 갱신); L-03 부분 배송으로 적재 고정 지지 제거(결속 재검사 필요); L-04 상차 후 허용중량 초과(즉시 거부); L-05 부피는 맞으나 개별 화물 치수/호환 불가(거부); L-06 도크가 바뀐 후 화물 선상차·후하차 규칙 위반(거부). 이는 제안된 검증 사례이며 실차 데이터는 not found. 근거: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://developers.google.com/maps/documentation/route-optimization/concepts/load-demands-limits ; SAP 결합자원 문서(§2.1).

### 2.3 운전자와 공용 도크: 강제 제약

Regulation (EC) No 561/2006, 통합문 2024-12-31, Art. 6–8: 일반 일일 운전 9시간, 주 2회 최대 10시간 연장, 주 56시간, 연속 2주 90시간, 4.5시간 운전 후 45분 휴게(일반 규칙에서 15+30분 분할 가능). 정규 일일 휴식은 11시간(Art. 4 정의; 단축 등 별도 조건 존재). https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231

TAKT 내부 브리프 기준 단순화된 타이머와 시간 변환은 각각 540/1080/90/1320 tick(30초/tick). 기존 29대 실험에서는 이 기존 모델을 유지한다. 실차 적용 전 전체 법적 예외와 주간 누적, 다른 업무 및 자격을 감사해야 한다. 도크 대기 또는 하역을 무조건 휴게로 적산하지 않는다. 법 준수 여부를 학습된 값이나 배송 가치로 상쇄하지 않는다.
내부: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md
법령: 위 EUR-Lex.

Google OR-Tools Resource Constraints 공개 예제는 4대 차량, 2개 공용 상하차 도크, 상하차 점유시간 각각 5분을 설정한다. 예제 출력에서 차량 1·3이 t=0, 차량 0·2가 t=5에 출발하는 결과와 총 경로시간 90분을 제시한다. 이는 벤더의 예제이지 자동차 공장의 통상 도크 능력 또는 실제 도입 성과가 아니다. https://developers.google.com/optimization/routing/cvrptw_resources

[제안] 도크 g의 시각 u마다

$$
\sum_{j} I_{gj}(u)w_j\le D_g(u)
$$

I=후보 j가 g를 u에 점유하는지(0/1), w=후보 선택 여부, D=가용 도크 수. 동일 트랙터·운전자·트레일러·화물 역시 중복사용 금지. 예제 두 도크를 게임에 이식하지 않고 기존 도크 능력을 입력으로 사용한다. 도크 예약 충돌은 학습 손실이 아닌 공동 실행 가능 집합 S의 속성이다.

## 3. 기업은 무엇을 최적화하고 무엇을 측정하는가

### 3.1 DoorDash DeepRed: 예측을 붙이는 것만으로 결정 개선이 보장되지 않는다

Alex Weinstein(2021-08-17), DoorDash Engineering, Using ML and Optimization to Solve DoorDash’s Dispatch Problem.
https://careersatdoordash.com/blog/using-ml-and-optimization-to-solve-doordashs-dispatch-problem/

[운영사례] DeepRed는 현재 배달원과 주문을 조합해 제안을 만들고, 주문 준비시간·이동시간·수락 확률 등의 ML 예측을 최적화층에 공급한다. 주차 및 수거 단계는 별도 모델로 계산하며, 즉시 배차와 지연 사이의 선택도 고려한다. 회사는 예측 드리프트, 최적화 파라미터의 과적합, 복합 경로에서 예측 변동 누적을 문제로 보고하고 경로 복잡성 관련 위험 페널티와 시뮬레이션/실험을 사용한다. 예측 정확도의 증가가 전체 최적화 출력의 개선으로 이어지지 않는 경우를 명시적으로 경고한다.

TAKT 전이: 공장 수요가 생겼다고 바로 가장 가까운 트럭을 보내는 것이 최선이라고 가정하지 않는다. 상류 공장과 조립 공장의 재고, 다음 화물, 트레일러, 보류 선택을 한 번에 고려한다. 다만 DoorDash의 음식 준비/배달원 수락을 자동차 공장의 생산 제약으로 그대로 복제하지 않는다. DeepRed의 regret/MAE 동시 통제 표, 모델 지정오류별 효과 크기, 동일 비용 최적화기에서 SPO+ 대 MSE 결과: not found.

### 3.2 비대칭 ETA 손실: 실제 업무 효용을 반영하는 더 단순한 대조군

Dawn Lu, Pratik Parekh(2021-04-28), DoorDash Engineering, Improving ETA Prediction Accuracy for Long-tail Events.
https://careersatdoordash.com/blog/improving-eta-prediction-accuracy-for-long-tail-events/

[운영사례] 고객에게 표시하는 ETA의 긴 지연 꼬리를 개선하기 위해 실시간 특성, 꼬리 관련 특성, 비대칭 MSE를 함께 적용했다. 2주 production shadowing 뒤 무작위 실험으로 확인한 long-tail ETA accuracy 개선은 10%라고 보고하며 평균 견적은 일정하게 유지했다고 한다. 세부 분모, 정확한 오차 기준, 각 변경 요소의 단독 효과, regret, 배차 최적해 대비 비용, 산업 제조 데이터에 전이되는 크기: not found. 따라서 이 수치는 DFL의 regret 개선율이 아니다.

[제안] 우리 쪽에서는 실제 시간이 예측보다 긴 경우를 위험하게 보는 다음 독립 대조군을 만들 수 있다. 다음 수식은 문서에서 설명한 비대칭 제곱손실을 우리 부호 관례로 직접 적은 것이며 공개 그림의 원 기호를 전사한 것은 아니다.

$$
e=T-\hat T,\qquad L_{\rm asym}=\alpha(e_+)^2+(1-\alpha)((-e)_+)^2,\quad 0<\alpha<1 .
$$

e,T 단위 tick, e_+=max(e,0); alpha는 과소예측 가중, 손실 단위 tick². 과소예측과 과대예측의 같은 크기 오차에 대한 비율은 alpha/(1-alpha). alpha=0.5이면 MSE의 상수배이다. alpha는 검증 시드에서만 정하며 고객 ETA 개선 논문에서 TAKT에 적합한 alpha 숫자는 not found. 비대칭 손실은 목적함수의 입력 정확도를 업무 중요도에 맞추지만, 다차량·도크 제약과 최적화 regret을 직접 미분하는 SPO+와 다르다.

### 3.3 Uber: ETA의 생산 기준은 정확도·지연·범용성

Tanmay Binaykiya, Xinyu Hu, Olcay Cirit 외(2022-02-10), Uber Engineering, DeepETA.
https://www.uber.com/us/en/blog/deepeta-how-uber-predicts-arrival-times/

[운영사례] 도로 그래프 및 실시간 교통 기반 ETA에 ML 잔차 보정을 붙이는 구조로, 요청 위치/시간·교통·요청 유형을 입력한다. Uber는 MAE와 수 밀리초 내 응답 및 전역 범용성을 요구했고 7개 신경망 구조를 검토했다. 최종 모델의 전 세계 4륜 ETA 운영 적용을 보고한다. 이는 일반 예측 정확도와 서비스 지연을 개선하려는 실무 사례이지 SPO 우위를 입증하지 않는다. 정확한 MAE 감소량과 같은 조건의 배차 regret 표: not found.

Uber의 Marketplace Matching 안내는 개별 요청을 즉시 최인접 운전자에게 보내는 대신 짧은 배치 단위의 매칭을 설명한다. 동일한 ETA를 사용해도 공동 결정 방식에 따라 전체 대기시간이 달라질 수 있다는 현장 동기를 준다. 정확한 대기시간 개선율 및 최적화기 고정 실험: not found.
https://www.uber.com/us/en/marketplace/matching/

[제안] TAKT의 T_base=현 도로/시간표 추정, r_theta=잔차, T_hat=T_base+r_theta로 구성한 시간 예측기는 음의 시간 금지 및 관측 가능성 검사를 거친다. SLA/휴게 확인에 쓰는 물리적 시간 head와 비용/우선순위 head를 분리한다. 후자를 DFL로 학습하더라도 전자를 무의미하게 바꾸지 않는다. 이는 기존 엔진을 보존하면서 변경을 격리하기 위한 설계다.

### 3.4 UPS ORION: 알고리즘의 현장 이행과 경제 성과

Chuck Holland, Jack Levis, Ranganath S. Nuggehalli, Robert Santilli, Jeff Winters(팀), INFORMS 2016 Franz Edelman Award; Peter Horner(2016-06-06), OR/MS Today.
https://www.informs.org/Recognizing-Excellence/Award-Recipients/UPS-2016-Edelman
https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/Success-Stories-Promos/Success-Stories-Edelman/UPS
https://pubsonline.informs.org/do/10.1287/orms.2016.03.10/full/

[운영사례] 초기 실험실 알고리즘은 현장에서 적용하기 어려웠고, 운전자 피드백과 장기간 현장 시험을 거쳤다고 INFORMS는 기록한다. 당시의 ORION은 사전 할당된 소포의 방문순서를 최적화하는 부분이 중심이었다. 아래 수치는 당시 INFORMS 자료가 인용한 회사의 성과/전망이다.

| 측정 | 발표 수치 | 해석 |
|---|---:|---|
| 2015-12 사용 운전자 | 35,000명 이상 / 전체 계획 55,000명 | 도입 규모 |
| 2015-12까지 누적 절감 | 3억 2,000만 달러 이상 | 보고된 누적 금액 |
| 완전 도입 비용 추정 | 2억 5,000만 달러 | 시스템 구축·배포 |
| 완전 도입 연간 기대 절감 | 3억~4억 달러 | 전망치, 실현값과 구별 |
| 완전 도입 연간 운행거리/연료 절감 전망 | 1억 mile, 1,000만 gallon | 미국 전체 규모 추정 |

출처: https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/Success-Stories-Promos/Success-Stories-Edelman/UPS ; https://ez.informs.org/News-Room/INFORMS-Releases/Awards-Releases/INFORMS-R-Awards-UPS-its-2016-Edelman-Prize-The-leading-award-in-Analytics-and-Operations-Research .
동일 MAE/MSE와 SPO 훈련 비교, 제조업 작지 비용, 운행당 regret, 29대와 같은 표준 계산량의 비교: not found. UPS의 절감율을 게임의 기대 개선율로 쓰지 않는다.

### 3.5 현장 수치의 사용법과 결정 지향 학습의 빈칸

| 증거 | 예측 정확도 | 결정/운영 효과 | 모델 지정오류/전이 실패 |
|---|---|---|---|
| DoorDash long-tail ETA | +10% (회사 정의, 정확한 분모 not found) | 매우 늦은 주문 빈도 감소 보고; 크기 not found | shadowing 2주; SPO 대조 아님 |
| DoorDash DeepRed | 정량 not found | 예측·최적화 결합, 보류, 시뮬레이터 및 실험 | 파라미터 과적합·변동 누적, 정량 not found |
| Uber DeepETA | MAE 개선 보고, 정확한 크기 not found | ETA 운영 적용, 배차 regret not found | 범용성 요구, 모델 지정오류 수치 not found |
| UPS ORION | MAE not found | 위 연간 절감 전망 및 누적 성과 | 실험실 모델의 현장 적용 문제를 명시, 비교 수치 not found |
| 실제 자동차 인바운드에서 SPO/SPO-tree 대 일반 MSE | not found | not found | not found |

출처: https://careersatdoordash.com/blog/improving-eta-prediction-accuracy-for-long-tail-events/ ; https://careersatdoordash.com/blog/using-ml-and-optimization-to-solve-doordashs-dispatch-problem/ ; https://www.uber.com/us/en/blog/deepeta-how-uber-predicts-arrival-times/ ; https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/Success-Stories-Promos/Success-Stories-Edelman/UPS .

[판정] 산업 문서는 의사결정 성능과 현장 실행의 중요성을 지지한다. 그러나 “예측 정확도 불변 또는 악화에도 SPO+가 실차 dispatch의 비용을 개선했다”는 질문에 대해 통제된 산업 수치는 발견하지 못했다. 원논문의 합성 실험은 별도의 증거 수준이며 기존 일반 보고서의 수치·표를 참조한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md

## 4. 현장 배차 인터페이스에 SPO를 끼우는 정확한 방법

### 4.1 목적함수와 라벨

[제안] 입력은 §1의 as-of 특징 x_i. 행동 집합은 현재 가능한 트랙터·트레일러·운전자·화물·정차·시간창·보류 조합에서 만들며 기존 물리와 법적 검증을 통과해야 한다. 후보 j가 선택되면 w_j=1. 동시에 여러 차량이 같은 화물·도크를 사용할 수 없도록 공동 제약을 구성한다. 비용을 최소화하는 표준 형태를 사용한다.

$$
S_i=\{w\in\{0,1\}^d:A_iw\le b_i,\ \text{기존 모든 hard constraints 충족}\}.
$$

실제 비용계수 c_i와 예측값 \hat c_i의 성분은 동일 비용 단위. j의 실제 운송점유 시간은 T_ij=t_{available,ij}-t_{dispatch,i}[tick]. 도착·작업 시작·작업 종료·다음 배차 가용은 서로 다른 사건이다. 평가창 종료까지 끝나지 않은 후보는 검열로 표시한다. 실제 관측값만으로 미실행 후보 결과를 알 수 없으므로 시뮬레이터의 동일 snapshot 및 외생 trace에서 후보별 반사실 라벨을 생성한다. 관측된 실행만 남기면 데이터 수집 정책의 선택편향이 있다는 점을 별도로 감사한다.

프로젝트의 전체 장부를 C_full, 정지+지각 축약 장부를 C_sl이라 하면 보류 a_0 대비 가치

$$
V_{ij}=C_{sl}(s_i,a_0;\omega,H_i,\pi_0)-C_{sl}(s_i,a_j;\omega,H_i,\pi_0),\qquad
c_{ij}=K_{ij}-V_{ij}.
$$

s_i=고정 결정 상태, omega=동일 외생 시나리오, H_i=사전에 정한 평가창, pi_0=공통 후속 정책, K=추가 운송/기타 비용(같은 단위). K는 단순 운송비만 포함하는 축약 예이며 최종 경제평가는 기존 전체 장부를 사용한다. 전체 장부 증분을 직접 라벨로 쓸 경우 K를 다시 더하지 않는다. 현재 점유 시간과 예상 생산 손실은 각각 별도의 설명변수/라벨로 보존한다. 물리적 도착의 보장과 학습 점수는 다르다.

내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md .
인터페이스 참고: https://careersatdoordash.com/blog/using-ml-and-optimization-to-solve-doordashs-dispatch-problem/ ; https://developers.google.com/maps/documentation/route-optimization/route-plan .

### 4.2 최소한의 수학적 정의와 구현 접점(지정 원논문 확인)

Adam N. Elmachtoub, Paul Grigas(2022), Management Science 68(1), 9–26, Smart “Predict, then Optimize”.
https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 ; https://arxiv.org/abs/1710.08005
Adam N. Elmachtoub, Jason Cheuk Nam Liang, Ryan McNellis(2020), ICML, PMLR 119, 2858–2867.
https://proceedings.mlr.press/v119/elmachtoub20a.html

[정리] 동일하고 예측 비용에 의존하지 않는 비공집합 실행 가능 집합 S, 유한 최적값을 전제로 z*(c)=min_{w in S} c^T w, w*(c)=argmin으로부터 실제 regret

$$
\ell_{\rm SPO}^{oracle}(\hat c,c)=c^\top w^*(\hat c)-z^*(c)\ge 0 .
$$

동률에서는 미리 정한 oracle tie-break를 사용한다. 원래 SPO의 최악 동률 정의는 예측 최적해 집합 W*(hat c) 위에서 max_{w in W*} c^T w − z*(c)이다. 정확한 oracle을 얻지 못하면 상·하한 또는 제한 후보 regret으로 명시한다.

w_c=w*(c), w_h=w*(hat c). hat c^T(w_h−w_c)≤0이므로

$$
c^\top(w_h-w_c)\le(c-2\hat c)^\top(w_h-w_c)
\le\max_{w\in S}(c-2\hat c)^\top(w-w_c).
$$

따라서 볼록 대리손실과 부분기울기는

$$
L_{\rm SPO+}=-z^*(2\hat c-c)+2\hat c^\top w_c-z^*(c),\qquad
g_{\hat c}=2(w_c-w^*(2\hat c-c)).
$$

이때 학습 중 뒤의 oracle은 변환된 계수에 음수가 나올 수 있으므로 음수 비용을 처리 못 하는 경로 알고리즘을 그대로 사용하지 않는다. 시간 자체가 음수라는 뜻이 아니다. 선형계수 기반 목적에서의 상계이며 신경망 파라미터 전체에 볼록성이나 실제 비용의 개선을 보장하지 않는다. 자세한 정리와 수치 실험은 기존 webgpt.md에 있다.
근거: https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md .

[정리/제안] 설명 가능한 단순 SPO-tree: 동일 S를 공유하는 리프 I에서 sum_i[c_i^T w−z*(c_i)]를 최소화하면 w*(평균 c_i)로 리프 결정을 구할 수 있다. 후보 분할의 좌우 리프 regret 합이 최소인 임계값을 고른다. S_i가 상태마다 다르면 이 공동 리프 유도식을 그대로 적용하지 말고 각 S_i에서 동일 predictor의 계수로 oracle 평가해야 한다. 현장 화면에서는 트리 분기 이유, 예측계수, feasible mask, 탈락 원인을 함께 제시한다. 원논문: https://proceedings.mlr.press/v119/elmachtoub20a.html . 현장 배차원에게 SPO-tree가 유의하게 더 이해하기 쉽다는 정량 사용자 연구: not found.

### 4.3 비선형 생산손실과 공유자원

[제안] 본 연구에서 가장 위험한 근사는 화물별 가치를 단순 합산하는 것이다. 두 부품이 동시에 있어야 배치가 열리는 공장은 단일 납품의 가치가 0일 수 있어도 공동 납품 가치가 양수일 수 있다. 반대로 각 후보가 같은 생산 중단을 절감한다고 예측하면 이중 계산한다. 이는 기존 프로젝트에서 문제제기된 보완재 구조에서 나오는 논리적 귀결이다.
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md

후보 조합을 하나의 joint action a로 만들고 one-hot w에 대해 실제 비용 J(a)를 계수로 두면 제한 후보집합에선 선형 목적 표현이 가능하다. 또는 쌍 상호작용 b_jk를 사용하여

$$
\min_w\sum_j c_jw_j+\sum_{j<k}b_{jk}y_{jk},\qquad
y_{jk}\le w_j,\ y_{jk}\le w_k,\ y_{jk}\ge w_j+w_k-1,\quad y_{jk}\in\{0,1\}.
$$

계수 b는 공동 수행 증분에서 독립 증분을 뺀 값(비용 단위). higher-order와 동적 피드백을 전부 설명하지 못한다. 실제 시간 예측이 시간창/법적 제약 자체를 바꾸면 fixed S를 전제로 하는 SPO+를 무비판 적용할 수 없다. 운영 시간 head는 물리적이고 보수적인 계획에 사용하며, feasible mask 및 실제 실행 안전 검사 후 동일 fallback을 적용한다. 이와 별도로 joint action의 cost label을 쓰거나 최적화 문제의 제약 예측 오류를 다루는 연구를 명시적으로 선택한다.

벤더 근거: https://developers.google.com/optimization/routing/cvrptw_resources ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows . 원 수학 경계: https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 . 제조 인바운드에 보편적인 상호작용 계수 범위/정확한 안전 보수치: not found.

## 5. 공개 데이터와 열린 실무형 검증 코드

### 5.1 Amazon Last Mile Routing Research Challenge: 실제 현장 데이터를 이용한 고정 평가

Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek(2022), Transportation Science, 2021 Amazon Last Mile Routing Research Challenge: Data Set.
https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173
https://registry.opendata.aws/amazon-last-mile-challenges/
https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md
https://routingchallenge.mit.edu/about-the-challenge/

| 항목 | 공개 내용 | 활용과 제한 |
|---|---|---|
| 경로 수 | 총 9,184개, 학습 6,112개, 평가 3,072개 | 공식 split 유지. 지역 단위 전이는 추가 명시적 시험 |
| 원천 | 2018년 미국 5개 대도시에서 실제 수행한 배송 경로 | 위치는 익명화·변형됨, 독일 자동차 공장 지도 아님 |
| 평가 분포 | 평가 경로는 high perceived quality만 | 무작위 IID 분할로 해석하지 않음 |
| 평가 경로 평균 | 141.9 stops, 237.5 packages, 17.7 time-window packages, 총 8.0h, 이동 3.4h, 서비스 4.6h | Table 3의 3,072개 평가 경로 평균; 트럭 29대 판의 파라미터로 복사 금지 |
| 데이터 필드 | 출발일·시간, 차량 부피용량 cm³, 정차 위치/구역, 포장 치수 cm, 예정 서비스시간 s, 시간창 | as-of 관측 가능성 별도 검증 |
| 시간 행렬 | 정차 간 역사적 평균 이동시간(s) | 개별 대안 행동의 같은 날 실현 시간과 동일하지 않음 |
| 라벨/평가 | 실제 방문순서, 경로 품질, proposed sequence, feasibility 및 build/apply 시간 | 운전자 경로 모방의 점수는 경제 regret이나 공장 정지 비용이 아님 |
| 라이선스 | CC BY-NC 4.0 | 상업적 사용 권리 별도 확인, 원본 데이터를 게임에 재배포하지 않음 |

출처: https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 (Table 3 포함); https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md .

공식 안내의 다운로드 경로는 위 AWS Registry에서 확인 가능. AWS CLI 예:
~~~sh
aws s3 sync --no-sign-request s3://amazon-last-mile-challenges/almrrc2021/ ./almrrc2021/
~~~
명령 출처: https://www.math.uwaterloo.ca/tsp/amz/data.html . 이번 조사에서는 실제 데이터 내려받기/전체 학습을 실행하지 않았다.

[제안] 이 자료로는 route ID 단위 고정 split에서 정차 순서, 시간창, 계획 서비스시간, 추론 latency의 파이프라인 테스트를 할 수 있다. 다만 경로 품질 등 미래 실제 결과를 예측 입력에서 제거한다. 행렬이 역사적 평균으로 제공되므로 모든 후보의 독립 관측 정답이라고 볼 수 없다. 집계의 cutoff가 의사결정 당시인지 확정할 수 없는 경우 운영 누출 없는 ETA 검증이라고 주장하지 않는다. 트랙터/트레일러 교환·축중·동시 도크·부품 BOM·생산비용·29대 다차량 정책 비교에 필요한 완전한 데이터: not found.

### 5.2 DIMACS 도로 최단경로: 최적화기 단위 검증

9th DIMACS Implementation Challenge – Shortest Paths, 공식 다운로드 페이지. USA 도로 그래프 12종에 거리 및 transit time 버전, 동일 좌표, 합성 생성기, solver, 성능 측정 스크립트가 있다. 예를 들어 USA 전체 23,947,347 nodes, 58,333,344 arcs(공식 페이지 수치). 원본은 일부 고속도로·교량 누락 등 오류가 있어 실제 경로와 달라질 수 있다고 공식 경고한다. 별도 명시가 없는 자료는 public domain으로 제공한다고 설명한다.
https://www.diag.uniroma1.it/challenge9/download.shtml
관련 학술 기록: The Shortest Path Problem: Ninth DIMACS Implementation Challenge, AMS/DIMACS volume 74, https://doi.org/10.1090/DIMACS/074 .

[제안] NYC 등 작은 도로 그래프부터 선택해 그래프 hash, arc 순서 및 단위, OD 목록, 후보 집합, solver 버전을 동결한다. 거리와 시간 그래프를 혼동하지 않는다. 이 자료는 고정 도로 최단경로 입력으로 좋으나 시점별 실제 변화 라벨과 결정시점 교통 feature가 없는 고정 그래프다. 시간 변화 시나리오를 생성하면 synthetic이라고 명시하고 seed 전체를 분리한다. 공식 대회 shortest-path 프로토콜과 ML 감독학습 train/test는 다르다. 공개된 실운행 시간 기반 SPO 학습 고정 분할(해당 DIMACS 원본에 포함된 것): not found.

### 5.3 열린 구현의 실무적 배치

| 자원 | 역할 | 검증 한계 |
|---|---|---|
| OR-Tools routing/resource constraint 예제 | 도크 점유·시간창·차량경로 실행 가능성 단위시험 | 근사 최적해 가능, 학습 손실은 별개. https://developers.google.com/optimization/routing ; https://developers.google.com/optimization/routing/cvrptw_resources |
| MIT-CAVE rc-cli | Amazon 공개 challenge의 데이터 구조와 평가 파이프라인 | 실제 순서 모방과 비용 regret 구분. https://github.com/MIT-CAVE/rc-cli |
| DIMACS Challenge 9 | 그래프 최단경로 solver 검산 및 성능 벤치 | 실제 다차량 제약·시계열 ETA 라벨 부족. https://www.diag.uniroma1.it/challenge9/download.shtml |
| PyEPO / SPOTree | 연구용 SPO+ 및 트리 참고 구현(기존 보고서에 이미 상세) | 현장 배차 플랫폼이 아님. https://github.com/khalil-research/PyEPO ; https://github.com/rtm2130/SPOTree |

공개 API 또는 코드가 존재하는 것과 직접 테스트한 것은 구분한다. 라이브 상용 API에는 호출하지 않았다. 프로젝트의 기존 solver를 교체하거나 공개 벤치마크의 점수로 실제 장부 개선을 대신하지 않는다.

## 6. 운영 표준과 승인 계약: 문서가 정하는 것과 정하지 않는 것

| 표준/지침(발행 주체/연도) | 확인한 적용 범위 | 우리 연구로 번역한 요구(제안) |
|---|---|---|
| ISO/IEC 25012:2008, SQuaRE Data quality model | 구조화 데이터의 품질 모형, 요구/측정/평가를 수립하는 데 사용 | 단위/누락/완전성/시간 정합성 검사; 특정 SPO threshold를 표준으로 주장하지 않음. https://committee.iso.org/standard/35736.html |
| ISO/IEC 23894:2023, AI risk management guidance | AI 관련 위험을 조직의 프로세스에 통합하는 지침 | 모델 버전, 위험, guardrail, rollback, 담당자 기록. https://www.iso.org/standard/77304.html |
| ISO/IEC TR 24029-1:2021 | 신경망 강건성 평가 방법 개요; 검증·테스트·훈련/validation/test의 구분 | 분포 변화, 최적화 제약 변경에 대한 시험을 별도로 한다. https://www.iso.org/standard/77609.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec%3Atr%3A24029%3A1%3Aed-1%3Av1%3Aen |
| GS1 EPCIS 2.0.0, 2022 | 물류 사건의 표준화된 추적/기록 시점 | as-of 사건·정정·수신시각 관리. https://ref.gs1.org/standards/epcis/2.0.0/ |
| Volkswagen/VDA EDI 2023 | 자동차 OEM 운송계획·실제 출하·운송 상태·수령 연결 | 계획/실제 분리, 적재 단위/운송 구간 ID. https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf |
| EU 561/2006, 96/53/EC 및 DVSA 지침 | 운행·휴식·중량·축하중·안전한 적재 | 기존 판의 적용 지역 법률/판정 버전 동결; 물리 검사 우선. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A01996L0053-20190814 ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |

ISO/IEC, VDA, VDI, SEMI, ASTM, SAE 등에서 **자동차 인바운드 배차의 SPO+ 손실, DFL regret 합격값, 일반 MAE와 비교한 최소 개선율, 동일 seed/29대 판의 필수 계산예산**을 규정하는 공개 표준: not found. 관련성이 확인되지 않은 표준 번호를 채우지 않는다. VDA 자체 규격 전문 및 별도 지역 운송법령에 대한 전수 감사를 수행하지 않았다. 표준에서 직접 요구하는 사항과 본 보고서의 내부 운영 설계를 구분한다.

## 7. 직접 수행한 소형 공동배정 시험: 왜 동일한 예측 오차가 결정을 대변하지 않는가

**주의: 실제 TAKT 엔진이 아닌 직접 만든 합성 QA 테스트다.** 기존 일반 보고서의 두 경로/얕은 트리 실험과 달리 공동자원 충돌을 갖는 29×29 배정을 대상으로 했다. 동일한 최적화기가 공유 자원 배정을 강제할 때, 결정에 무관한 행별 비용 오프셋이 MSE를 지배할 수 있음을 분리해 시험한다. 외부 문헌 수치가 아니라 아래 생성식 및 실행 결과이며, 합성 29개 개체를 실제 29대 트럭 검증이라 칭하지 않는다. 수학적 동기는 SPO 원문: https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 .

[합성 설정] 각 seed에서 29개 자원과 29개 작업, 각 자원은 한 작업, 각 작업은 한 자원에 배정. 약 15% 후보를 무작위 차단하되 대각선은 항상 가능. d_ij,z_i,q_ij는 독립 Uniform(0,1), z_i는 자원별 공통 속성. 관측 x_ij=d_ij+z_i. 다음은 임의 비용단위의 라벨과 제한된 예측 모델이다.

$$
c_{ij}=10+k d_{ij}+30z_i+5q_{ij},\qquad
\hat c_{ij}=10+\beta x_{ij}+5q_{ij}.
$$

k=5가 train/val/test, k=25가 미리 구성한 별도 분포 변화 시나리오. 실제 비용모형은 z와 d의 계수가 다른데 모델에는 합성 특성 x만 들어가므로 misspecified이다. 모든 자원에 정확히 한 작업을 배정하기 때문에 sum_i z_i는 배정 목적에 영향을 주지 않으나 일반 회귀오차에 영향을 준다. 후보 mask, optimizer, 평가 가능한 coefficient grid는 모두 동일. 가중치 beta∈{0,0.5,...,35}의 71개를 탐색해 각 훈련 목적(MAE, MSE, 직접 regret)의 평균 최소를 선택하고 동률은 낮은 beta를 택한다. 이 DFL 팔은 유한 그리드의 실제 SPO-oracle 손실 최소화이지 SPO+ gradient training은 아니다.

| 집합 | seed | 개수 | 비고 |
|---|---|---:|---|
| train | 150100–150139 | 40 | 모든 후보 beta 평가 |
| val | 150200–150219 | 20 | 학습 후 확인만, 튜닝 없음 |
| test | 150300–150329 | 30 | 미관측 seed |
| shift | 150400–150429 | 30 | 별도 k=25, 재학습 없음 |

같은 환경에서 Python NumPy/SciPy linear_sum_assignment를 사용해 실행했다. MSE와 MAE가 oracle을 요구하지 않지만 이번 시험에서는 공통 계산표의 각 후보에 대해 예측 최적 및 실제 최적 배정을 모두 계산했다. 같은 71개 후보×40개 seed의 공통 표에서 비교하여 계산 탐색범위를 맞췄다. 별도 팔별 실제 운영 wall-clock/solver SLA 검증으로 간주하지 않는다.

| 집합 | 팔 | beta | MAE (비용/가능 성분) | MSE (비용²/가능 성분) | regret (비용/배정) | 선택비용 (비용/배정) | 상대 regret |
|---|---|---:|---:|---:|---:|---:|---:|
| val | MAE/MSE | 17.5 | 4.12153 | 25.60129 | 9.38912 | 778.35103 | 1.22101% |
| val | DFL | 5 | 12.48467 | 207.80835 | 0 | 768.96192 | 0% |
| test | MAE/MSE | 17.5 | 4.14633 | 25.76462 | 8.34315 | 766.63596 | 1.10025% |
| test | DFL | 5 | 12.17141 | 199.29137 | 0 | 758.29282 | 0% |
| shift | MAE/MSE | 17.5 | 10.15834 | 120.75598 | 1.39114 | 838.47756 | 0.16619% |
| shift | DFL | 5 | 22.82548 | 605.90558 | 34.07479 | 871.16121 | 4.07064% |

표는 seed마다 가능 성분에 대해 MAE/MSE를 구한 뒤 seed 평균한 값이다. regret은 한 29자원 공동배정의 실제 총비용−동일 mask의 실제 최적 총비용. 상대 regret=100×sum_seed regret/sum_seed oracle_cost이며 양의 비용인 이 합성 예에서만 사용. 검증/시험 정답 최적 비용 평균은 각각 768.96192, 758.29282, 837.08641이다. 직접 산출한 결과이며, 외부 운송 실측이 아니다.

재현 코드(실제로 사용한 계산과 동일, 반올림만 출력 형식):
~~~python
import numpy as np
from scipy.optimize import linear_sum_assignment

B = np.arange(0, 35.01, .5)
def make(seed, k=5):
    r = np.random.default_rng(seed)
    d = r.random((29,29))
    z = r.random((29,1))
    q = r.random((29,29))
    m = r.random((29,29)) > .15
    np.fill_diagonal(m, True)
    return d+z, q, 10+k*d+30*z+5*q, m

def opt(c,m):
    return linear_sum_assignment(np.where(m,c,np.inf))

def calc(data,b):
    x,q,c,m = data
    p = 10+b*x+5*q
    i,j = opt(p,m)
    oi,oj = opt(c,m)
    return (np.mean(abs(p[m]-c[m])),
            np.mean((p[m]-c[m])**2),
            c[i,j].sum()-c[oi,oj].sum(),
            c[i,j].sum(),c[oi,oj].sum())

tr = [make(s) for s in range(150100,150140)]
va = [make(s) for s in range(150200,150220)]
te = [make(s) for s in range(150300,150330)]
sh = [make(s,25) for s in range(150400,150430)]
a = np.array([[calc(d,b) for d in tr] for b in B]).mean(1)
sel = {n:B[np.argmin(a[:,j])]
       for j,n in enumerate(['MAE','MSE','DFL'])}
print(sel)
for n,ds in [('val',va),('test',te),('shift',sh)]:
    for arm,b in sel.items():
        m=np.array([calc(d,b) for d in ds])
        print(n,arm,m.mean(0),100*m[:,2].sum()/m[:,4].sum())
~~~

[판정] 이 합성 시험은 원분포에서 MAE/MSE가 크게 악화되어도 regret이 사라지는 경우와 지정된 shift에서 DFL이 오히려 악화되는 경우를 함께 재현했다. 원분포의 0 regret은 구조적으로 설계된 예(행별 상수는 배정에 무관)이며 현장 성과의 기대치가 아니다. 모든 작업이 배정되는 일회성 문제라 기존 장부, 도크 점유, 운행시간, 실제 OTIF, 장시간 재배차가 없다. 새로운 seed에 대한 일반화의 반례일 뿐 실제 자동차 산업에서의 전이 실패율은 not found.

## 8. 실제 29대 판의 운영형 실험 발주서

### 8.1 고정 조건과 미실행 상태

[내부 자료] Leipzig 24,780 tick, 30초/tick, 약 8.6일; 29대 기준판과 기존 비용·정시율·법적 제약·외생 수요 유지. 기존 자료는 15짝 빈 복귀 비교에서 정시율 상승과 비용 방향 불확실성을 지적한다. 그 비교는 DFL 실험이 아니다. 내부 첨부 00-PROJECT-BRIEF.md(2026-11-28, 잠정 측정) 및
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

실제 29대 게임 실행기, 후보 전체 라벨, 현행 solver 실행환경, 확정 seed manifest, 원래 판정 계약의 수치 세부값은 이번 조사에서 확보하지 못했다. 기존 일반 보고서도 실제 실행을 NOT RUN으로 표시했다. 기존 문서를 읽었다는 사실이 엔진을 실행할 수 있음을 뜻하지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md .
따라서 실제 MAE/MSE와 DFL 학습 및 29대 paired run을 했다고 주장하지 않는다. 아래는 실제 엔진에서 수행할 계약이며 새 숫자로 기존 실험 계획을 덮어쓰지 않는다.

### 8.2 비교 팔과 계산량

| 팔 | 예측/훈련 | 실행 조건 |
|---|---|---|
| P0 | 현재 사용 규칙 | 현행 기준; 학습 목적 효과의 통제 대조군 아님 |
| P1/P2 | 일반 MAE/MSE 감독학습 | D1과 동일 데이터, 특징, 모델 용량, optimizer |
| P3 | 비대칭 MSE | 같은 데이터와 모델, validation에서 가중치 선정, 동일 optimizer |
| D1 | SPO+ 비용계수 head | 동일 optimizer, 같은 후보·제약·계산량 한도 |
| D2 | SPO-tree | 동일 깊이와 최소 leaf 크기의 일반 CART 대조 |
| U | 실제 후보 비용 oracle | 평가 전용, 추론 모델 입력 금지 |

P3는 DoorDash의 실무형 손실을 바탕으로 한 추가 대조군이지 DFL이 아니다. https://careersatdoordash.com/blog/improving-eta-prediction-accuracy-for-long-tail-events/ . D1/D2 원리: https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v119/elmachtoub20a.html .

[제안] 기존 일반 보고서의 train 100 / validation 30 / test 70 seed 예시를 그대로 사전등록 초안으로 참조한다. 번호와 표본수는 승인이 필요한 예시이며 실제 사용 seed와 충돌 검사 후 잠근다. 기존 확정 시드/판정 계약 우선. 모델 학습·전처리·튜닝에서 test seed 금지. 전체 run 단위 분리. paired replay의 외생 수요/사건 키와 seed를 동결하고 행동에 따른 내생 혼잡을 강제로 동일하게 만들지 않는다.
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md

공통 훈련 budget에 oracle 라벨 생성, 추가 solver 호출, 학습 및 하이퍼파라미터 탐색 시간을 기록한다. 추론 budget은 후보생성, 예측, 최적화, 검증, fallback을 모두 합산한다. 벤더의 공개 시간 제한을 참고할 수 있으나 그대로 채택하지 않는다. Google Route Optimization API의 공개 timeout 표는 9–32 shipments and vehicles 구간에서 제약 난이도별 5/10/20초, 33–100 구간에서 15/30/60초를 권고한다. 설정 가능한 서버 timeout 1–1800초와 특정 옵션에서 최대 3600초도 설명한다. 이 수치의 대상은 벤더 API 요청 크기이지 TAKT 29대가 사용할 budget이 아니다. 현재 우리 판의 결정 wall-clock 제한: not found. https://developers.google.com/maps/documentation/route-optimization/timeouts

[제안] 실제 엔진에서는 동일 hard cap, 동일 solver version/options/threads, 후보 수 cap, timeout fallback, tie-break 및 동일한 데이터 접근성을 고정한다. 서로 다른 알고리즘의 CPU·GPU wall time과 oracle 호출 수는 별도 측정한다. 평균만 아니라 p50/p95/p99와 timeout 비율, fallback 비율을 보고한다. 지연을 크게 만드는 팔에 추가 계산 시간을 주어 승리를 만들지 않는다.

### 8.3 현장 단계별 승인

DoorDash의 운영 자료는 오프라인 시뮬레이션으로 변화를 탐색하고 이어 실제 실험으로 전체 사업 지표를 측정한다고 밝히며, ETA 모델에서 2주간 shadowing을 실시한 사례가 있다. TAKT의 경우 실제 트럭이 아니라 시뮬레이션에서 다음 단계를 제안한다. 실제 차량으로 배포했다는 의미가 아니다.
https://careersatdoordash.com/blog/using-ml-and-optimization-to-solve-doordashs-dispatch-problem/ ; https://careersatdoordash.com/blog/improving-eta-prediction-accuracy-for-long-tail-events/

| 단계 | 입력/검증 | 통과 조건(제안; 기존 계약 우선) |
|---|---|---|
| G0 계약 봉인 | 엔진 hash, 기존 판정 계약, 29대, 지평, 비용표, 수요/법규/후보/solver 버전 | 모두 재현 가능; 미확보 항목 not found면 승인 대기 |
| G1 로그 검증 | VDA/EPCIS 유사 사건 ID, as-of 조회, 재현 snapshot | 누출, 단위, 자원 중복 및 정차별 물리 위반 검사 |
| G2 shadow | 기존 정책 그대로 운행하며 P/D 후보만 비교 기록 | 행동이 바뀌지 않음, 데이터 가용성, 지연, 후보 커버리지 확인 |
| G3 학습 | train/val에서만 라벨 생성·모델 선택 | 사후 label과 특징 분리, oracle quality/검열 기록 |
| G4 frozen decision replay | 공통 test 상태에서 공동 후보·정답 평가 | regret 감소 여부, MAE/MSE, infeasible 후보 및 timeout 보고 |
| G5 paired closed loop | 같은 unseen test seed의 29대 모든 팔 | 기존 전체 비용·서비스·법규·차단 계약 모두 판정 |
| G6 transfer/rollback | 별도 혼잡/지역/제약 stress, 기존 정책 복귀 | 악화 및 out-of-distribution을 표시, 필요 시 이전 정책 유지 |

참고: https://www.iso.org/standard/77304.html ; https://www.iso.org/standard/77609.html ; https://careersatdoordash.com/blog/using-ml-and-optimization-to-solve-doordashs-dispatch-problem/ .

### 8.4 고정 장부와 검증 지표

기존 엔진 기준 식. H=종료 tick, I_pt=기존 자재 부족 정지 표시, α_p=단위 정지비(비용/tick), Q_o=작지 수량, β_o=지각 단가(비용/(tick·수량)), d_o=납기, f_o=실제 닫힘 tick.

$$
C_{\rm stop}=\sum_{p,t<H}\alpha_p I_{pt},\quad
C_{\rm late}=\sum_{o:f_o\le H}\beta_o Q_o\max(0,f_o-d_o),\quad
C_{\rm full}=C_{\rm stop}+C_{\rm late}+C_{\rm wage}+C_{\rm fuel}+C_{\rm depreciation}+C_{\rm inventory}+C_{\rm other}.
$$

경계 tick과 실제 조건·단가는 기존 구현을 우선한다. 프로젝트 OTIF는 분모가 해당 run 안에 due인 작지 수이며 분자는 그중 제때 닫힌 작지 수이다. 일반 배송 수량 OTIF와 혼용하지 않는다.

$$
OTIF=\frac{\#\{o:d_o\in[0,H],\ f_o\le d_o,\ o\ {\rm closed}\}}{\#\{o:d_o\in[0,H]\}}.
$$

분모 0은 NA. 미완료/연체 작지 수 및 잔량, 검열을 따로 공개한다. 기존 종료 시 미완료 작지의 지각비가 0이라는 내부 문제제기가 있으므로 진단 A_H=sum_{open,d_o≤H}β_o Q_o(H−d_o)를 기록하되 기존 C_full에 합산하지 않는다. 대안 장부는 별도 명시적 팔. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

| 지표 | 정의/분모 | 단위 |
|---|---|---|
| MAE/MSE | 라벨 존재 후보 M개에 대해 Σabs(y−ŷ)/M, Σ(y−ŷ)²/M; 결정별·seed별 집계 분리 | tick 또는 비용 / 각각 제곱 |
| 후보 regret | 실제 선택 J(a)−동일 feasible 후보에서 최소 J; 공통 상태별, seed마다 결정 수로 평균 | 비용/결정 |
| 전체 비용 차 | seed별 D_s=C_D,s−C_P,s; 상대차 100 D_s/C_P,s (양의 분모) | 비용, % |
| 정시율 차 | 100(OTIF_D,s−OTIF_P,s) | %p |
| 물리/법 위반 | 실행된 정차/구간별 위반 건수, 위반 차량수와 분모(전체 검사 건수) | 건 및 비율 |
| 차단/미완료 | 기존 차단 작지 및 종료 시 overdue open count/잔량 | 작지 수/품목 수량 |
| 점유 및 도크 대기 | 트랙터/트레일러/운전자별 tick, 도크 작업시작−도착 시간 | tick, 분 |
| latency/timeout | 결정 시각에서 실행 가능 결정 제출까지 wall-clock; 초과 건수/전체 결정 | ms 또는 s, % |

측정 정의는 프로젝트 계약을 바탕으로 한 본 보고서의 운영 제안이며, 벤더의 SLA나 국제 표준에서 정한 합격 수치가 아니다. 공통 비용 정의와 regret 근거: 위 내부 장부 문서; https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 . 현장 측정 단계 참고: https://careersatdoordash.com/blog/using-ml-and-optimization-to-solve-doordashs-dispatch-problem/ .

[제안] seed 단위 paired 차의 평균과 사전 지정 신뢰구간으로 분석한다. run 내부 정차를 독립 표본처럼 취급하지 않는다. 기존 비용 허용한계와 OTIF margin, 신규 법규 위반 및 신규 차단 작지 조건을 모두 유지한다. 가설의 엄격한 채택 조건은 regret 감소, 고정 장부 개선, 기존 서비스 guardrail 통과의 교집합. 세 조건 중 하나라도 입증하지 못하면 도입하지 않는다. 신뢰구간이 0을 포함하는 것은 우위 미입증, 명확히 악화는 반증으로 구분한다. 합성 결과나 vendor 비용 전망을 대신 사용하지 않는다. 별도로 스트레스 결과가 나쁘면 배포 범위를 제한하거나 기준 정책으로 복귀한다.

### 8.5 실제 29대 결과 기록(미실행)

| 결과 | P1 MAE | P2 MSE | P3 비대칭 | D1 SPO+ | D2 SPO-tree |
|---|---|---|---|---|---|
| 실제 훈련/검증/시험 seed·라벨 | not found | not found | not found | not found | not found |
| 시간/가치 MAE/MSE | not found | not found | not found | not found | not found |
| 공통 상태 regret | not found | not found | not found | not found | not found |
| 기존 장부 및 구성 비용 | not found | not found | not found | not found | not found |
| OTIF/차단/미완료 | not found | not found | not found | not found | not found |
| 정차별 물리·법규 위반 | not found | not found | not found | not found | not found |
| 실제 학습 및 배차 계산 예산 | not found | not found | not found | not found | not found |

§7의 합성 실험은 이 표를 채우지 못한다. 실제 판에 대한 결과는 현재 미검증. 내부 상태 확인 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md .

## 9. 결론, 근거의 한계 및 권고 매핑

이번 관점은 “예측 후 최적화”에 새로운 손실만 달면 현장에 적용된다는 가정을 반박한다. 먼저 예정/실제/수신 사건을 분리하고, 운송 자원과 물리·법적 제약을 결정과 독립적으로 관리하며, 예측 정확도, 의사결정 regret, 원래 장부와 서비스, 계산시간을 모두 검증해야 한다. 실제 회사들의 사례는 이러한 설계의 필요성을 뒷받침하지만 SPO+의 실차 우위를 계량 입증하지 않는다. 합성 공동배정은 가능성과 전이 실패 모두를 보여준다. 그러므로 TAKT에는 도입 결정이 아니라 계측 및 통제 실험을 권고한다.

제한 및 연구자가 임의로 선택한 사항: 산업 사례는 운영사 자체 발표 및 INFORMS 자료이며 독립 동일조건 DFL 시험이 아니다. 표준 전문 미확보, VDI/SEMI/ASTM/SAE의 직접 관련 SPO 요구는 not found. VW PDF의 공개 추출 텍스트(해당 페이지 표)를 읽었으나 스크린샷 조회는 cache miss로 실패했다. 공식 AWS·DIMACS 페이지와 코드 문서는 확인했지만 전체 자료를 다운받거나 재현 학습하지 않았다. §2 적재 예시의 치수/한도와 §7의 생성식, seed, grid, 분포 변화는 신규 합성 가정이며 승인된 차량 제원이 아니다. 실제 29대 엔진·원시 라벨·판정 계약의 세부 수치를 확보하지 못해 운영 실험 미실행. 기존 report와 공통 문서를 우선하고 독자적인 제안은 분리했다. Deep Research 사용하지 않았다.

| ID | 이번 현장 관점이 TAKT에서 바꾸는 것 | 근거 URL |
|---|---|---|
| P01 | 수요 계획·출하·진행·입고를 분리하며 event/record/published time 기반 as-of 특징 생성 | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://ref.gs1.org/epcis/ObjectEvent ; https://learn.microsoft.com/en-us/azure/machine-learning/offline-retrieval-point-in-time-join-concepts?view=azureml-api-2 |
| P02 | 트랙터/트레일러/화물 ID와 결합 구분, 매 정차마다 축중·결속·적재 재검증 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/7f5549480717417695a507434980c980.html?locale=en-US ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| P03 | 도크/운전자/시간창 공동 제약을 고정하고 법적 제한을 학습 점수로 상쇄 금지 | https://developers.google.com/optimization/routing/cvrptw_resources ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |
| P04 | 물리적 ETA head를 유지하고 비용 head에만 SPO+/SPO-tree 적용을 우선 실험; 비대칭 MSE도 대조 | https://www.uber.com/us/en/blog/deepeta-how-uber-predicts-arrival-times/ ; https://careersatdoordash.com/blog/improving-eta-prediction-accuracy-for-long-tail-events/ ; https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v119/elmachtoub20a.html |
| P05 | 공동 배차와 보류를 비교, 경로 위험 및 도크 충돌은 숨기지 않고 동일 실행기에서 처리 | https://careersatdoordash.com/blog/using-ml-and-optimization-to-solve-doordashs-dispatch-problem/ ; https://www.uber.com/us/en/marketplace/matching/ |
| P06 | 실제 배송 자료/도로 그래프/solver 예제는 별도 회귀시험으로 사용, 장부 평가와 분리 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://github.com/MIT-CAVE/rc-cli ; https://www.diag.uniroma1.it/challenge9/download.shtml ; https://developers.google.com/optimization/routing/cvrptw_resources |
| P07 | shadow→동결 replay→paired closed-loop→stress 및 rollback; latency·timeout도 검증 | https://careersatdoordash.com/blog/using-ml-and-optimization-to-solve-doordashs-dispatch-problem/ ; https://developers.google.com/maps/documentation/route-optimization/timeouts ; https://www.iso.org/standard/77304.html ; https://www.iso.org/standard/77609.html |
| P08 | 전체 장부·외생 수요·물리/법률 제약·차량수 유지, regret·비용·서비스 중 하나라도 실패하면 미채택 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md |
