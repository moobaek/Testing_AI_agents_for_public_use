---
id: X027-webgpt-adjacent
question_id: X027
domain: logistics
source: webgpt-adjacent
title: 장부 재고와 실물 재고의 불일치
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #3 — 실물 재고와 화면에 보이는 재고를 분리하면 데이터 오류가 실제 결품으로 이어지는 과정을 검증할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X027 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X027 연구 보고서 — 불완전한 재고 기록 아래 보충을 어떻게 제어할 것인가: 이웃 분야와 2021–2026년 동향

조사 기준일: 2026-11-28. 기존 총론: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X027/webgpt.md . master의 해당 파일을 GitHub 플러그인으로 읽었다(읽은 blob SHA: 4ebf01e803a1b86e5bda0c15ca012e951e2e5d91). 이번 보고서는 기존 총론을 대체하지 않고, 그 총론의 재고오차·실사·EPCIS·봉인 실험 논의를 다른 분야에서 얻은 근거로 보강한다. 일반 웹 검색으로 출판사, 대학 저장소, 정부 감사 및 표준기관 자료를 확인했다. Deep Research는 사용하지 않았다.

## 0. 요약 — 이 시각이 추가하는 판단

**실물 재고를 보존한다는 제약 아래에서도 관측 기록의 불확실성은 남는다. 보충의 제어 상태는 ERP 수량 하나가 아니라, 현재 관측 가능한 정보에서 추정한 재고의 분포와 아직 설명되지 않은 거래 사건의 집합이어야 한다. 감사의 목적은 오차를 최대한 많이 발견하는 것이 아니라 물리적 부족과 미래 비용을 줄이는 데 가치 있는 정보를 얻는 것이다.**

| 이웃 분야 | 이번 시각에서 얻은 변경점 | 근거 |
|---|---|---|
| 2025년 재고 운영연구 | 실제 물리 손실과 거래 기록 오류를 분리해야 한다. 거래 오류가 있으면 단순 현재 수량 또는 소수 요약값만으로 추정하기 어려워질 수 있다. | https://doi.org/10.1287/msom.2023.0274 |
| 다품목 순차 의사결정 | 실사 자원과 보충 운송의 공동 제약을 고려한다. 기록오차 최소화와 서비스·비용 최적화는 일치하지 않을 수 있다. | https://doi.org/10.1016/j.ejor.2024.09.033 |
| 제어·신호처리 | 늦게 도착한 관측은 과거 상태를 수정하고 현재까지 다시 추정하는 방식으로 처리한다. | https://doi.org/10.1016/j.jfranklin.2022.10.050 |
| 군수·의약품 | 정정 후 높은 보고 정확도를 독립적인 실물 확인의 대체 지표로 삼지 않는다. | https://www.oversight.gov/sites/default/files/documents/reports/2025-05/DODIG-2025-100_Redacted_Final_SECURE.pdf ; https://doi.org/10.1016/j.rcsop.2024.100516 |
| 통계·기계학습 | 위험 기반 실사와 대표성을 갖춘 평가용 실사를 분리하고, 최적화한 대리 지표를 독립적인 물리 지표로 검증한다. | https://proceedings.mlr.press/v139/kossen21a.html ; https://proceedings.mlr.press/v202/gao23h.html |
| 스트리밍 시스템·표준 | 기록 도착 순서와 물리 사건 순서를 구분하고, 멱등 처리·정정·이력 재생을 별개로 시험한다. | https://kafka.apache.org/design/ ; https://ref.gs1.org/standards/epcis/2.0.1/artefacts |

**증거의 등급:** 아래에서 '확립'은 수학적 항등식·표준 명세·해당 연구가 확립한 조건부 결과를 뜻한다. '실증'은 해당 자료의 특정 모집단에서 관측한 결과다. '관행'은 공식 지침 또는 시스템 구현 방식이며 최적성 증명이 아니다. '제안'은 TAKT에 적용하기 위한 별도 설계 및 유도식으로, 현장 검증을 아직 받지 않았다. 'not found'는 이번 검색·접근 범위에서 확인되지 않았다는 뜻이지 존재하지 않는다는 증명이 아니다.

**범위:** 사용자 제공 조건 및 프로젝트 내부 00-PROJECT-BRIEF.md에 따르면 TAKT는 자동차 부품의 공장 간 이동, 배치 소비 및 작업 지시를 모사한다. 1틱=30초, Leipzig 판 24,780틱(약 8.6일), 실물 재고는 현재 장소·품목 단위 수량이다. 조립은 모든 BOM 부품을 동시에 필요로 한다. 판의 명칭은 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Hyundai Asan, BMW Spartanburg를 참조하지만 해당 OEM의 실측 오류율을 제공받은 것은 아니다. 내부 자료 자체의 공개 URL은 not found; 기존 총론의 프로젝트 전제는 위 GitHub URL을 참조한다.

## 1. 2021–2026년 운영연구: '실물 손실'과 '거래 오류'를 구분하면 문제가 바뀐다

### 1.1. 출발점 세 자료의 재확인 및 총론과의 차이

| 시드 자료 | 확인한 내용 | 이번 보고서의 취급 |
|---|---|---|
| Nicole DeHoratius, Ananth Raman (2008), Management Science 54(4), 627–641, Inventory Record Inaccuracy: An Empirical Analysis | 약 37만 재고 레코드, 37개 점포, 단일 소매업체, 약 65% 부정확 | 오래된 실증 기준선. 메시지 누락률이 아님. https://ideas.repec.org/a/inm/ormnsc/v54y2008i4p627-641.html ; https://doi.org/10.1287/mnsc.1070.0789 |
| Nicole DeHoratius, Adam J. Mersereau, Linus Schrage (2008), Manufacturing & Service Operations Management 10(2), 257–277, Retail Inventory Management When Records Are Inaccurate | 불완전 기록에서 실제 재고 분포를 이용한 관리 | 확률 상태의 출발점. https://pubsonline.informs.org/doi/10.1287/msom.1070.0203 |
| GS1, EPCIS 2.0.0 (2022) | 사건의 발생과 기록 시간, 캡처 및 질의, 오류 선언 등 | 이번에는 2.0.1 및 의료·식품·스트리밍의 구현 교훈에 초점. https://ref.gs1.org/standards/epcis/2.0.0/ |

기존 보고서는 실사 우선순위, 소매 IRI, 자동차 WIP 연구, EPCIS 스키마, 베이지안 필터와 단일 부품 합성 반례를 이미 제공한다. 따라서 아래 신규 근거의 핵심은 IRI 자체의 존재를 다시 주장하는 것이 아니라, **어떤 상태를 유지해야 하고, 어느 정보의 가치가 크며, 어떤 수치로 정책을 채택하면 안 되는가**이다.

### 1.2. 2025: 두 종류의 오류를 명시적으로 구분한 연구

Naveed Chehrazi (2025), Inventory Systems with Record Inaccuracy: Transaction Errors vs. Unobservable Loss, Manufacturing & Service Operations Management 27(4), 1183–1204. https://doi.org/10.1287/msom.2023.0274

이 논문은 연속시간 소매 모형에서 실제 재고 손실과 거래 기록상의 오류를 구분한다. 관측되지 않는 물리 손실과 달리 거래 오류는 기록 과정 자체를 교란한다. 논문은 해당 모형의 재보충 임계 구조를 분석하는 한편 거래 오류의 정보 구조로 인한 계산 난점을 다루며, 동적 필트레이션에 의한 근사를 제시한다. 확인 범위: 출판사 서지·초록. 전체 증명의 독립 재검산은 not found.

TAKT로의 전이(제안):

- 물리 손실을 숨은 외생 수요로 간주하는 소매 모형을 그대로 가져오지 않는다. 이번 문제에서는 물리 손실률을 0으로 놓고, 수량 보존은 유지하며 거래 관측 채널만 변화시킨다.
- 동일 장부 수량이라도 미확인 입고 목록, 마지막 실사 시각, 입고 메시지의 도착 여부 및 출하 확인이 다르면 물리 재고의 사후분포가 달라진다.
- 현재 장부와 오차의 평균만으로 충분통계량이 된다고 가정하지 않는다. 미해결 사건 집합, 시각, 물류 연결관계가 추가 상태다.
- 원 논문의 임계 정책 최적성을 다품목·BOM·공유 차량·유한기간의 자동차 공장망으로 옮길 수는 없다. 본 문제에서 최적 임계값 및 최적 감사 빈도는 not found.

즉, 거래 오류율을 실물 손실률로 대체하는 것은 잘못된 모델링이다. 예를 들어 실제 10개 입고 후 기록만 누락되면 장부가 10개 부족하지만 실물은 줄지 않는다. 같은 입고를 두 번 장부에 반영하면 실물과 무관하게 장부 과대가 된다. 이 부호는 보존식으로 직접 확인할 수 있다.

### 1.3. 2025: 공동 최적 보충과 실사에서 임계값의 한계

Naveed Chehrazi (2025, 온라인 2024), Exact Characterization of the Jointly Optimal Restocking and Auditing Policy in Inventory Systems with Record Inaccuracy, Mathematics of Operations Research 50(1), 656–710. https://doi.org/10.1287/moor.2022.0145

저자는 관측되지 않는 물리 손실이 있는 단일품목 재고 시스템에서 할인된 장기 비용에 대한 공동 최적 보충·감사 구조를 분석한다. 해당 가정에서 보충은 임계값 구조이지만 공동 최적 감사 정책은 일반적인 단순 임계값 구조가 아니다. 출판사 초록 기준이며, TAKT와 동일한 지평 또는 오류 모형에서의 증명이 아니다.

TAKT에 옮길 것은 감사 횟수나 논문의 수치가 아니라 의사결정 구조다. 오차가 커 보이는 품목이 항상 우선 감사 대상은 아니다. 감사 결과가 다음 배차를 바꿀 수 있는지, 감사 완료 뒤에도 필요한 시간에 부품을 도착시킬 수 있는지, 감사하지 않아도 확실히 보충할 것인지가 더 중요하다. 따라서 보충 여부를 변경하지 않는 실사는 당장 부족을 줄이는 정보 가치가 낮을 수 있다(본 보고서 유도, §4).

### 1.4. 2025: 다품목 실사 자원 배분의 모의 실험

Fabian Akkerman, Dennis Prak, Martijn Mes (2025), Dynamic Reordering and Inspection for the Multi-Item Inventory Record Inaccuracy Problem, European Journal of Operational Research 321(2), 428–444. https://doi.org/10.1016/j.ejor.2024.09.033 ; https://research.utwente.nl/en/publications/dynamic-reordering-and-inspection-for-the-multi-item-inventory-re/

이 연구는 다품목의 실사 자원 제약, 이질적 품목, 보충과 실사 공동 의사결정을 다룬다. 신경망 기반 및 휴리스틱 방식으로 후보를 평가하고 제한된 검사 자원을 배분한다. 물리 손실을 포함하는 소매 모형이므로 오류율의 직접 전이는 금지한다. 아래 수치는 저자의 2025년 학위논문 제2장 표 2.4, 2.5의 실험 설정 및 결과를 대조한 것이다. 실제 소매 매장의 측정치가 아니다. 출처: https://ris.utwente.nl/ws/portalfiles/portal/484875566/akkerman_phd_thesis_ml_sequential_decisions_logistics.pdf

| 표 2.4의 비교 팔 | 비용(연구의 비용 단위/일/품목) |
|---|---:|
| 기록 부정확성이 없는 비교 기준 NIRI | 18.8 |
| 보이지 않는 손실을 무시하고 실사하지 않는 IGIRI | 36.7 |
| 기록오차에 대응하지만 실사하지 않는 NIAR | 29.5 |
| 정적 실사 SRI | 31.3 |
| 동적 실사 DRI | 28.7 |
| 선형 근사 동적 실사 DRIlinear | 30.1 |

공개 표의 반올림 수치로 직접 계산하면 DRI는 SRI 대비 (31.3−28.7)/31.3=8.3%, IGIRI 대비 (36.7−28.7)/36.7=21.8%, NIAR 대비 (29.5−28.7)/29.5=2.7% 낮다. 연구 소개의 절감률을 비교 기준 없이 인용하지 않는다. IGIRI는 NIRI보다 약 95.2% 높다. 표의 반올림 때문에 원자료 기반 수치와 작은 차이가 가능하다. 연구는 장기간 모의 운영을 비교하며, 8.6일짜리 TAKT 판의 효과가 아니다.

같은 학위논문 표 2.5의 이질적 품목 설정에서 DRI의 평균 기록오차 3.2, 충족률 92.2%, 비용 34.1과 DRIlinear의 평균 기록오차 2.3, 충족률 89.9%, 비용 42.2가 보고된다. 기록오차가 더 작은 팔이 서비스 및 비용에서 열등한 예다. 이 결과는 독립 현장 실증이 아니며 표 안에서의 조건부 비교로 읽어야 한다. 표 2.4의 DRI 실사 간격 예는 A품목 약 5.76일, B품목 약 10일, C품목 실사 없음이다. SRI는 A품목 약 5.26일, B/C 실사 없음이다. 이러한 간격은 연구 정책의 결과이지 산업 표준이 아니다. 출처: 위 학위논문 표 2.4–2.5.

**전이:** 품목 가격이나 ABC 등급만으로 감사 우선순위를 매기면 안 된다. 저가의 구성품도 없으면 전체 조립을 막을 수 있다는 것은 TAKT의 BOM 제약에서 직접 따르는 사실이다. 동적 우선순위는 품목의 장부오차와 조립 정지 한계비용, 대체 운송, 실사 소요시간 및 결합 부족 위험을 함께 반영해야 한다. DRI의 학습된 모형, 절감률 및 실사 주기 자체는 전이하지 않는다.

## 2. 제어·분산시스템: 관측시각, 기록시각과 지금 아는 상태

### 2.1. 상태 및 시간의 계약

기존 총론의 물리/장부 분리를 유지하되 다음 시간 의미를 분리한다. EPCIS는 발생시각과 저장소 기록시각을 규정하지만, 배차기가 실제로 관측한 시각은 응용 계층에서 따로 보존해야 한다. 근거: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://nightlies.apache.org/flink/flink-docs-master/docs/concepts/time/

| 기호/필드 | 의미 | 권한 |
|---|---|---|
| X_ni(t) | 장소 n, 품목 i의 물리 재고[개] | 실물 엔진·독립 판정기 |
| U_ei(t) | 운송 링크 e의 물리 이동 중 수량[개] | 실물 엔진 |
| B_ni(t) | t까지 처리된 기록에 의한 장부 재고[개] | 기록 원장 |
| τ_e | 실물 엔진의 실제 사건 시각[틱] | 숨은 정답, 정책 직접 접근 금지 |
| eventTime | 캡처 응용이 주장하는 사건 발생시각[UTC 오프셋 포함] | 사건 관측 |
| recordTime | EPCIS 저장소의 기록시각 | 저장소 |
| availableAt | 배차기가 조회·수신하여 실제로 사용 가능해진 시각[틱] | 프로젝트 확장; EPCIS 표준 필드 아님 |
| Y_k | 실사 결과[개], 실사 범위 및 컷오프 τ_k와 함께 저장 | 관측 |
| I_t | t까지 가용한 모든 관측·계획 및 과거 행동 | 정책 입력 |
| π_t | 물리 재고 및 미해결 사건의 조건부 확률분포 | 추정기 |

기록 저장 시각과 사용 가능 시각은 다른 시스템에서 같지 않을 수 있다. 이벤트에 찍힌 시간이 과거라 해도 아직 도착하지 않았으면 당시 정책이 읽을 수 없다. 동일 틱 안에 여러 사건이 있다면 기존 엔진의 순서를 고정하고 순번으로 의사결정 컷오프를 표현한다. 이는 프로젝트 설계 제안이다.

$$
\mathcal I_t=\sigma(B_0,\{m_e:a_e\le t\},\{Y_k:a_k\le t\},
\text{가용한 작업계획, 발송 확인, 과거 행동})
$$

$$
u_t=\mu_t(\mathcal I_t),\qquad
\pi_t(z)=P(Z_t=z\mid\mathcal I_t).
$$

Z_t는 현재 물리 재고·운송 상태와 미해결 사건을 포함한다. 미래의 정정 결과나 실물 정답을 배차 입력에 포함하지 않는다.

### 2.2. 정보의 신선도는 정확도와 다르다

Roy D. Yates, Yin Sun, D. Richard Brown III, Sanjit K. Kaul, Eytan Modiano, Sennur Ulukus (2021), Age of Information: An Introduction and Survey, IEEE Journal on Selected Areas in Communications 39(5). https://doi.org/10.1109/JSAC.2021.3065072

Age of Information(AoI)은 관측자가 알고 있는 가장 최신 상태 업데이트가 생성된 시점으로부터 지난 시간을 측정한다. 다음은 TAKT용 표기다.

$$
\Delta_s(t)=t-\max_{m:\,a_m\le t,\,s_m=s}\tau_m^{\rm asserted}.
$$

s는 출처 또는 센서 흐름이고, τ는 관측 메시지의 주장 생성/관측시각을 틱으로 정규화한 값이다. 이 값은 신선도의 지표이지 누락 사건 수 또는 오차량의 추정치는 아니다. 예를 들어 최신 입고 한 건이 잘 수신되어도 그 이전 입고가 누락될 수 있다. 새 시각만 찍힌 중복 메시지로 정보를 신선하게 보이게 해서도 안 된다.

제안: 출처별 최신 관측 나이, 마지막 검증된 실사 나이, 미확인 출하의 나이, 알려진 메시지 순번의 공백을 별개로 표시한다. 초기 데이터가 없으면 AoI를 0으로 설정하지 말고 미관측으로 둔다. 실제 OEM의 타당한 AoI 임계값은 not found.

### 2.3. 늦은 관측의 처리: 고정 지연 평활화와 재생

Zorzi와 Yi의 연구(저자 순서: Y. Yi, M. Zorzi, 2023), Robust Fixed-Lag Smoothing, Journal of the Franklin Institute 360(1), 458–483. https://doi.org/10.1016/j.jfranklin.2022.10.050

강건한 고정 지연 평활화는 최근 과거 상태를 나중의 관측까지 이용하여 추정하고, 모형 불확실성에도 대응하는 제어·신호처리의 접근이다. 이를 이산 재고로 옮길 때 연속·선형 모형의 최적성이나 공분산 식을 그대로 적용하지 않는다. 필요한 것은 최근 과거 사건에 대한 관측 우도를 적용하고 현재까지의 제약된 상태경로를 다시 평가하는 구조다.

다음은 TAKT의 제안 유도식이다. 사건시각 τ에 관한 늦은 관측 y가 a≥τ에 도착했다면, 직전까지의 경로 분포에 대해

$$
P(z_{0:a}\mid\mathcal I_{a^-},y)=
\frac{g(y\mid z_\tau,\mathcal I_{a^-})P(z_{0:a}\mid\mathcal I_{a^-})}
{\sum_{w_{0:a}} g(y\mid w_\tau,\mathcal I_{a^-})P(w_{0:a}\mid\mathcal I_{a^-})}.
$$

$$
\pi_a(z)=\sum_{z_{0:a}:z_a=z}P(z_{0:a}\mid\mathcal I_a).
$$

위 우도는 관측이 실제로 해당 과거 상태만을 조건으로 생성되는 경우의 표기다. 거래 오류 간 상관이 있다면 미해결 메시지와 오류 상태를 포함한 Z를 조건으로 삼는다. 현재 물리에 같은 입고를 한 번 더 더하지 않는다. 실제로 과거에 했던 배차를 소급 변경하지도 않는다. 수정할 것은 추정·기록 이력이며, 이후 결정만 새 추정을 사용한다.

실무 구현 후보: 최근 L틱의 제약된 입자/정수 상태, 더 오래된 사건용 체크포인트, 같은 틱 결정 컷오프, 원본 관측 append-only 저장. L은 측정된 지연 분포와 저장·계산 비용으로 정한다. L보다 늦은 사건을 물리적으로 없는 것으로 폐기하면 안 된다. 과거 체크포인트부터 현재까지 재생하거나 미결 대사 상태로 남긴다. L의 추천 수치 및 TAKT 연산 시간은 not found. 근거: 위 평활화 연구와 https://nightlies.apache.org/flink/flink-docs-master/docs/dev/datastream/operators/windows/ .

### 2.4. 누락과 지연은 즉시 구별할 수 없다

**제안 및 확률 항등식:** 독립 출하·하역 관측으로 실물 입고가 있었다는 사실은 알지만 입고 기록을 아직 못 받았다고 하자. 영구 누락 확률 p_m, 누락되지 않은 기록의 지연 D의 누적분포 F_D(d), 경과시간 d≥0이라고 하면

$$
P(\text{시각 }d\text{까지 기록 없음}\mid\text{실물 입고})
=p_m+(1-p_m)[1-F_D(d)].
$$

$$
P(\text{영구 누락}\mid\text{시각 }d\text{까지 기록 없음, 실물 입고})
=\frac{p_m}{p_m+(1-p_m)[1-F_D(d)]}.
$$

p_m은 무차원 확률, D와 d는 틱이다. 시뮬레이션 지평 T 이후 도착한 기록은 T에서 볼 때 우측 검열된 지연일 수 있다. 별도 관측 종료나 실제 원천 대사가 없으면 영구 누락과 긴 지연의 혼합은 식별하기 어렵다. 이 식은 Chehrazi의 거래 오류와 물리 상태 분리 문제(https://doi.org/10.1287/msom.2023.0274 )를 이 프로젝트의 수신 지연 모형으로 변형한 자체 유도다. OEM의 p_m, F_D, 수신 지연의 꼬리 및 교대별 상관 계수는 not found.

## 3. 잠재 재고의 균형, 베이지안 실사, 데이터 대사

### 3.1. 물리 제약과 장부의 관측 모형

본 절은 기존 총론의 수지를 반복 증명하지 않고, 지연된 다중 관측에서 필요한 제약을 보강한다. 수량 보존은 예측 정확도 점수가 아니라 강제 조건이다. n 장소, e 운송 링크, i 품목, t 틱, R 실제 하역, L 실제 적재, P 생산 산출, C 실제 소비, G 외부 공급, W 외부 유출을 모두 개/틱으로 둔다.

$$
X_{ni,t+1}=X_{ni,t}+\sum_e R_{eni,t}-\sum_e L_{nei,t}
+P_{ni,t}-C_{ni,t}+G_{ni,t}-W_{ni,t},
$$

$$
U_{ei,t+1}=U_{ei,t}+\sum_n L_{nei,t}-\sum_n R_{eni,t}.
$$

$$
M_{i,t+1}-M_{i,t}=\sum_n(P_{ni,t}-C_{ni,t}+G_{ni,t}-W_{ni,t}),
\quad M_{i,t}=\sum_nX_{ni,t}+\sum_eU_{ei,t}.
$$

이것은 지정된 물리 전이에서의 정확한 항등식이다. 품목 간 변환은 BOM으로 처리하고 다른 품목 수량을 그대로 합산해 보존이라 부르지 않는다. 장부 조정이나 관측 오류는 우변에 들어가지 않는다.

$$
B_{ni,t+1}=B_{ni,t}+\sum_{m:\,k_m=t}\delta_m+J_{ni,t},
\quad E_{ni,t}=B_{ni,t}-X_{ni,t}.
$$

δ_m은 적용된 부호 있는 거래 수량[개], J는 장부 조정[개], k_m은 적용 틱. 입고 메시지 누락은 E 감소, 중복 반영은 E 증가를 만든다. 실제 출고·생산 기록이 정상이라도 서로 다른 기간의 오류가 상쇄될 수 있으므로 E=0이 메시지 무결성을 증명하지 않는다. 제안의 근거: https://doi.org/10.1287/msom.2023.0274 ; https://ref.gs1.org/standards/epcis/2.0.0/ .

### 3.2. 실사 업데이트와 미확인 입고 사례

상태 예측과 베이지안 업데이트의 유도식은 다음과 같다.

$$
\bar\pi_{t+1}(z')=\sum_z T(z'\mid z,u_t)\pi_t(z),\quad
\pi_{t+1}(z')=\frac{g(y_{t+1}\mid z',u_t)\bar\pi_{t+1}(z')}
{\sum_v g(y_{t+1}\mid v,u_t)\bar\pi_{t+1}(v)}.
$$

T는 정규화된 상태전이 커널, g는 관측 우도다. 정확 실사는 g(y|x)=1{x=y}, 오류 있는 실사는 검증된 조건부 오차모형을 사용한다. 과거 컷오프에 대한 실사라면 §2.3과 같이 처리한다. 근거: 기존 시드 https://pubsonline.informs.org/doi/10.1287/msom.1070.0203 및 신규 https://doi.org/10.1287/msom.2023.0274 .

예시(모두 설명용 가정, 산업 계수가 아님): H=1이면 예정된 수량 q가 이미 실물에 도착, H=0이면 아직 미도착. 출하·리드타임 정보에서 θ=P(H=1)=0.8, 영구 누락 확률 p_m=0.1, 누락되지 않은 기록의 F_D(d)=0.75라고 가정한다. 미도착일 때 잘못된 입고 메시지는 발생하지 않는다고 단순화한다. 현재 기록이 없는 사건 N에 대해

$$
P(N\mid H=1)=1-(1-p_m)F_D(d)=0.325,
\quad P(N\mid H=0)=1,
$$

$$
P(H=1\mid N)=\frac{0.8(0.325)}{0.8(0.325)+0.2}
=\frac{0.26}{0.46}\approx0.5652.
$$

독립된 추가 관측 Y가 입고됨을 지지하며 P(Y|H=1)=0.9, P(Y|H=0)=0.1이면(조건부 독립 가정)

$$
P(H=1\mid N,Y)=\frac{0.26(0.9)}{0.26(0.9)+0.2(0.1)}
\approx0.9213.
$$

즉 기록이 없다는 사실만으로 실물도 없다고 단정하지 않는다. 반대로 수신 성공이 정확한 실물 수량을 증명하지도 않는다. 독립 확인이 실제로는 같은 시스템의 파생 기록이면 독립 우도를 두 번 곱하지 않는다. 이 예의 θ, p_m, F_D, 실사 우도에 대한 현장 근거는 not found.

### 3.3. 상태 추정에서 물리적 실현 가능성을 강제

제안: 상태추정의 입자 또는 경로에 아래 조건을 부여한다.

$$
\mathcal F=\{z:\ X_{ni}\ge0,\ U_{ei}\ge0,\ 
\text{품목별 수지 및 허용된 생산·운송 전이 충족}\}.
$$

독립 SKU별로 얻은 주변분포의 조합 중 F에 속하지 않는 상태는 물리적으로 불가능하다. 예를 들어 같은 차량에서 두 곳으로 분할된 부품은 이동 중 수량과 하역량의 합에 제약을 받는다. 입자 필터 또는 제약된 이산 시나리오의 후보 경로를 사용한다. 하나의 사건에 연결된 여러 SKU의 오류는 결합 상태로 유지하는 편이 타당하다.

다만 모든 불일치를 수치 보정으로 없애려고 해서는 안 된다. 분포의 지지집합이 비면 관측 우도·사건 연계·누락 가설이 틀렸는지 조사해야지 물리 원장의 수량을 생성해서 맞추면 안 된다. 기록의 오차를 추정하는 것과 실제 수량을 정정하는 것은 다른 작업이다. 이는 거래 오류 및 강건한 추정의 원리에서 도출한 설계안이다. 근거: https://doi.org/10.1287/msom.2023.0274 ; https://doi.org/10.1016/j.jfranklin.2022.10.050 .

## 4. 경제학·제어: 예상 부족 비용과 정보 가치로 행동을 선택한다

### 4.1. 단일 부품 부족의 한계 비용

보호기간 내 수요 D, 현재 가용 실물 X, 해당 기간에 실제 사용 가능할 기존 예정 입고 A, 신규 보충 q를 개 단위로 두자. 조건부 기대 부족량은

$$
S(q)=E[(D-X-A-q)^+\mid\mathcal I_t].
$$

단가 c_s[비용/부족 개]가 주어진 단순 선형 비용 모델에서 예상 부족비용은 c_s S(q)이다. 정수 단위로 한 개 보충이 더 도착한다면

$$
S(q)-S(q+1)=P(D-X-A>q\mid\mathcal I_t).
$$

이것은 정수 양의 부분 함수에서의 항등식이다. 부족 위험이 높은 만큼 한 단위의 기대 부족비용 감소가 크다. 그러나 조립 부품의 개수와 작업지시 지각 비용의 선형 대응은 일반적으로 성립하지 않는다. 이 계산은 후보 선별에만 쓸 수 있다. 문헌 연결: https://doi.org/10.1287/msom.2023.0274 ; https://doi.org/10.1287/moor.2022.0145 .

### 4.2. 조립의 결합 위험과 물리적 비용

작지 j의 BOM 필요량 b_ji[개]와 결정시점 이후 해당 배치 시각에서의 사용 가능 예상 실물 Z_i=X_i+A_i+q_i−C_i^{\rm earlier}를 둔다. 라인이 가용하고 수요가 있는 조건에서

$$
p_{\rm stop,j}(u)=1-P(\bigcap_{i\in BOM_j}\{Z_i\ge b_{ji}\}\mid\mathcal I_t,u).
$$

부품별 주변확률의 곱은 독립일 때만 결합확률과 같다. 같은 트럭이나 입고 묶음에 포함된 부품은 상관을 허용한다. 확률 표본 k의 가중치 w_k로 계산한다면

$$
p_{\rm stop,j}(u)=\sum_k w_k\,\mathbf1\{\exists i:Z_{ik}<b_{ji}\},\quad\sum_kw_k=1.
$$

아래는 TAKT 사용자 정의 원장의 표현이며 문헌의 표준 비용식이라는 의미가 아니다.

$$
C_{\rm stop}=\sum_{n,t}c_n\mathbf1\{\text{수요 있음, 원장 정의에 따른 자재 부족 정지}\}.
$$

c_n은 비용/공장·틱, 30초당 요율이다. 요율이 초당이라면 단위 변환을 한다. 각 품목 부족의 비용을 독립적으로 더해 같은 라인의 정지 한 틱을 여러 번 계상하지 않는다.

$$
C_{\rm late}=\sum_{j:C_j\le T} r_j Q_j(C_j-d_j)^+.
$$

C_j는 실제 작업 완료 틱(미완료는 ∞), d_j는 납기 틱, Q_j는 작지 수량[생산 단위], r_j는 비용/(생산 단위·틱). 기존 계약에서는 종료된 작지만 비용을 낸다. 따라서 미완료를 방치하면 지각비용이 작게 나타날 수 있다. 이 문제를 숨기지 않기 위해 병렬 진단량

$$
C_{\rm late,accrued}=\sum_j r_jQ_j(\min(C_j,T)-d_j)^+
$$

을 함께 계산하되, 현재 승인된 비용 원장을 임의로 교체하지 않는다. 종료 시점까지의 누적 지각만 나타내며 미래 실제 완료까지의 비용은 아니다. 프로젝트 전제: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X027/webgpt.md .

배차 후보 u의 기대 한계 가치는

$$
V(u)=E[J(u_{\rm hold})-J(u)\mid\mathcal I_t],
$$

$$
J(u)=C_{\rm stop}+C_{\rm late}+C_{\rm truck}+C_{\rm hold}+C_{\rm audit}
$$

로 비교하는 것을 제안한다. 감사비용은 향후 도입한다면 별도 계정으로 측정한다. 공통 외생 시나리오에서 두 행동의 결과를 비교하고, 실행 가능성·기사 운행 제약·도크·다른 배차의 기회비용을 반영한다. 단순 위험을 차량 틱으로 나눈 값은 후보 탐색에 쓸 수 있으나 전역 최적성은 not found.

### 4.3. 실사의 기대 정보 가치(EVSI)와 시간 제약

실사에 따라 행동을 변경할 수 있는 이상적인 한 단계 모델에서, 행동집합 A, 미래 비용 L, 감사 관측 Y, 현재 정보 I라 하면

$$
EVSI=\min_{u\in A}E[L(u,Z)\mid I]
-E_{Y\mid I}\left[\min_{u\in A}E[L(u,Z)\mid I,Y]\right].
$$

정보를 무시할 수 있고 행동집합과 지평이 같다면 이상적인 EVSI≥0이다. 이는 관측을 받은 뒤에도 기존 최선 행동을 유지할 수 있기 때문이다. 이 값은 오차의 개수와 같지 않으며 비용 단위다.

실사 비용 c_a, 완료까지 τ_a틱이 걸리면 실제 비교는 지금 행동하는 최선 정책과 실사를 시작한 뒤 결과 가용 시점에 행동을 바꿀 수 있는 정책의 미래 비용 차이로 계산한다. 그 미래 비용에 기다리는 동안 발생한 정지, 이동 기회 상실 등을 포함한다. 지연 비용을 중복 공제하지 않는다.

$$
V_{\rm audit}=
\min_{\mu\in\mathcal U_{\rm no\,audit}} E[J_\mu\mid I_t]
-\min_{\mu\in\mathcal U_{\rm audit}} E[J_\mu\mid I_t].
$$

두 번째 J에 실제 감사비용을 포함한다. 즉시 정확한 실사는 상한 비교 팔이고 실사 자원의 실제 비용·불확실성은 별도 계측한다. 실사 결과가 도착할 때 이미 납기가 지나거나 필요한 트럭이 떠났다면 정보 가치가 작거나 순가치가 음수일 수 있다. 위 식은 경제적 가치의 자체 유도이며, 다음 연구가 공동 실사·보충의 구조적 근거다. https://doi.org/10.1287/moor.2022.0145 ; https://doi.org/10.1016/j.ejor.2024.09.033 .

### 4.4. 강건 제어의 전이: 추정된 오류 분포를 맹신하지 않기

Mathijs Schuurmans, Alexander Katriniok, Chris Meissen, H. Eric Tseng, Panagiotis Patrinos (2023), Safe and risk-averse autonomous driving via distributionally robust model predictive control, Artificial Intelligence, article 103920. https://doi.org/10.1016/j.artint.2023.103920

이 분야의 연구는 불확실한 전이 모형에 대하여 위험 회피와 제약을 갖춘 모델 예측 제어를 다룬다. 자동차 주행 제어의 안전 증명이 부품 운송 배차로 넘어오는 것은 아니다. 전이할 것은 오류 분포 자체가 불확실할 때 하나의 추정치를 확정값으로 사용하지 않는 원리다.

TAKT 제안: 관측 오류·수요·도착 지연에 대한 가설 집합 P를 만들어, 예를 들면

$$
\min_{u\in\mathcal U_{\rm feasible}}\sup_{P\in\mathcal P}E_P[J(u)]
$$

또는 중요 작지에 대한

$$
\sup_{P\in\mathcal P} P(\text{물리 부족 발생}\mid \mathcal I_t,u)\le\epsilon
$$

을 후보 비교 기준으로 사용할 수 있다. ε 및 P의 범위는 사용자 승인 및 현장 보정이 필요한 정책 파라미터다. 데이터가 없으면 현실적인 확률 보장이라고 홍보할 수 없다. 보수성으로 과잉 보충·트럭 부족을 일으키는지도 확인한다. 실제 오류 분포, 신뢰 가능한 ambiguity set, ε 및 최적 보수성 수준은 not found.

## 5. 산업별 최근 실증: 어떤 오차와 감사율이 실제로 관측됐는가

### 5.1. 서로 다른 분모를 섞지 않는 수치 표

| 분야·자료 | 연도·측정 범위 | 확인한 수치 | TAKT로의 전이 한계 |
|---|---|---|---|
| 소매, DeHoratius & Raman, Management Science | 2008, 단일 소매업체 37개 점포 약 37만 레코드 | 약 65% 레코드 부정확 | 실사 시점의 단면 비율. 사건당 누락·중복률로 쓰지 않음. https://doi.org/10.1287/mnsc.1070.0789 |
| 소매 다품목 연구, Akkerman 등 EJOR 및 학위논문 | 2025, 장기 모의 운영 | 특정 실험에서 DRI A품목 실사 간격 5.76일, B품목 10일, C 미실사 | 실제 감사율이 아닌 모형 정책 결과. 8.6일 판으로 그대로 옮기지 않음. https://doi.org/10.1016/j.ejor.2024.09.033 ; https://ris.utwente.nl/ws/portalfiles/portal/484875566/akkerman_phd_thesis_ml_sequential_decisions_logistics.pdf |
| 군수 부품, 미국 국방부 감찰관 | 2025 보고서, 9척의 FY2024 보고 및 별도 현물 조사 | 정정 후 자체 보고 평균 99.9%; 별도 현물 882개 line item 중 93 불일치, 89.5% 정확 | 다른 시점·표본, 물리 손실과 기록 오류 혼합. 현물 독립 검증의 중요성. https://www.oversight.gov/sites/default/files/documents/reports/2025-05/DODIG-2025-100_Redacted_Final_SECURE.pdf |
| 병원 약품 조제기, Rhodes 등 Hospital Pharmacy | 2022, 18개월, 8대, 64,040회 조제 | 불일치 1,000조제당 11→7; 카세트 오류는 변경 후 약 28/1,000조제 | 거래 단위 비율. 전후 비교의 인과 한계, 새 오류 모드 확인. https://doi.org/10.1177/00185787211061380 |
| 면역글로불린 기록, Pinfield 등 Exploratory Research in Clinical and Social Pharmacy | 2024, 전후 각 3개월 | 부정확/누락 국가 기록 66/279(23.7%)→31/286(10.8%), 평균 업로드 지연 82.5→30일 | 보고 거래의 지표. 물리 재고오차율 아님. https://doi.org/10.1016/j.rcsop.2024.100516 |
| 식품 추적성 모의 회수훈련, FDA | 2026, 15개 자발 참여 기업, 6개 공급망 | 모든 중요 추적 사건에 적절한 추적 로트 코드가 연결된 비율 40%, 코드 출처 완전 제공 27% | 훈련의 데이터 요소 완전성, 물리 부족이나 입고 오류율 아님. https://www.fda.gov/media/192993/download?attachment= |

### 5.2. 2025년 군수 부품 감사: 보고상 정확도와 실물의 간극

미 국방부 감찰관(DoD OIG), DODIG-2025-100, 2025-05-14. https://www.oversight.gov/sites/default/files/documents/reports/2025-05/DODIG-2025-100_Redacted_Final_SECURE.pdf

해당 감사에서는 내부 재고 조사와 차이 조정을 거친 보고 정확도가 평균 99.9%였지만 별도의 현물 검증은 89.5%였다. 감사 대상 선박에서 100건씩 선정한 표본 중 접근 불가능한 18건을 제외한 882건을 확인했고 93건에 차이가 있었다. 그중 48건은 장부에 수량이 있지만 현물 수량이 0이어서 자동 재주문이 일어나지 않는 문제와 관련된다. 표본 전체에 대한 직접 계산은 48/882≈5.44%이다. 이 값은 감사 표본의 사례 비율이며 해군 전체 또는 자동차 부품의 모수 추정치로 주장하지 않는다. 선박별 조사 정확도는 83–95% 범위였다. 보고서는 정기적 물리 재고조사와 월별 보고 체계를 설명한다. 선박별 정확한 SKU 실사 주기나 작업당 비용은 not found.

이 사례를 해석할 때 두 정확도를 같은 시각·동일 물품의 전후 차이로 빼면 안 된다. 또한 부정행위의 증거로 단정하지 않는다. 중요한 것은 높은 정정 후 보고 정확도만으로 실제 가용성을 보장하지 못한다는 점이다. 군수 수리 부품은 부족의 운영상 중요성이 큰 부품이라는 점에서 소매보다 자동차 조립과 유사하다. 그러나 수요가 간헐적이며 물리 분실, 배치 위치, 기록 오류 등이 함께 존재할 수 있다.

**TAKT 전이 제안:** 운영 원장의 정확도, 정정 직후 정확도, 독립 현물 표본에서의 정확도, 장부 양수·실물 0 비율을 별개의 지표로 유지한다. 기준판의 판정기만 실제 X를 읽도록 한다. 특히 phantom stockout의 보충 동결을 독립 시험한다. 참고 문헌: 위 OIG 보고서 및 https://doi.org/10.1287/msom.2023.0274 .

### 5.3. 2022–2024년 병원 약품: 기록 방식 개선이 다른 오류를 만들 수 있다

Rhodes, McCarthy, Scott (2022; 온라인 2021), Hospital Pharmacy 57(4), 526–531. https://doi.org/10.1177/00185787211061380 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9310305/

자동 조제 캐비닛의 변경 전후 준실험은 일부 불일치 빈도의 감소와 다른 종류의 오류 발생을 함께 보고한다. 총 거래량 및 오류 종류의 분모를 반드시 명시해야 한다. TAKT에서는 바코드·이중 확인이 하나의 오류 형태를 줄였더라도 잘못된 SKU 연결, 수량 단위 환산, 분할입고 오탐 중복 제거가 늘어나는지 별도로 시험해야 한다. 연구의 효과 크기를 자동차로 가져오지 않는다.

Alice Pinfield, Kit Lai, Shelley Jones (2024), Exploratory Research in Clinical and Social Pharmacy 16, 100516. https://doi.org/10.1016/j.rcsop.2024.100516 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11472113/ ; https://pubmed.ncbi.nlm.nih.gov/39403418/

병원 인간 정상 면역글로불린 관련 기록 프로세스 개선 전후에 국가 데이터베이스 기록의 누락·부정확과 업로드 지연이 감소했고 월별 재고 순환실사를 사용했다. 설명되지 않은 재고 조정이 전후 3건에서 0건으로 보고됐지만 작은 건수이고 전체 실사 수 대비 오류율로 바꾸지 않는다. 전후 비무작위 관측으로 인과 효과와 장기 일반화를 보장할 수 없다. 특히 수십 일의 국가 데이터베이스 업로드 지연은 30초 단위 자동차 배차용의 실시간 하역 기록 지연과 다르다.

**TAKT 전이 제안:** 바코드 또는 데이터 파이프라인 개편은 정확도 한 항목이 아니라 사건당 중복/누락, 기록 지연, 잘못된 품목 연결 및 실사 조정의 변화로 평가한다. 오류를 줄인 시스템이 실제 배차 기한에 충분히 빠른지도 검사한다. 실제 자동차 현장의 입고 사건별 중복·누락률과 오류별 상관, 실사 정확도 및 비용은 not found.

### 5.4. 2026년 식품 추적성: 이벤트 스키마 준수와 연결 완전성은 다르다

FDA, Traceability Readiness Tabletop Exercises, 2026-06-10 공개 보고서. https://www.fda.gov/media/192993/download?attachment= ; 제도 배경 https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods .

2026년 3월 9일~4월 1일에 실시한 자발적 참여 훈련은 공급망 여러 단계의 기록을 요구하고, 24시간 제출 상황을 모의했다. 많은 참여자가 제출 시간에 대응했지만, 로트 코드 및 출처 정보를 사건 전체에 걸쳐 연결하는 완전성에는 한계가 있었다. 보고서의 40%, 27%는 훈련의 데이터 완전성 지표이지 물리 수량을 센 결과가 아니다. 참여 기업 규모가 작고 자발적이어서 전체 식품 업계의 평균으로 일반화하지 않는다. 기술 도입만으로 상대 회사와의 데이터 연결을 해결했다고 가정하지 않는다.

TAKT는 기존에 입고 이후 실제 로트 ID를 보존하지 않는 수량 기반 엔진이다. 따라서 모든 부품에 일련번호를 도입할 것을 권하지 않는다. 대신 배송/운송/하역 행위와 품목·수량·분할 단위를 연계할 최소 업무 사건 키를 기록 계층에 보존한다. 식품 회수 시스템의 로트 추적 의무나 법적 시간 요건을 자동차 판의 보충 기한으로 이식하지 않는다.

### 5.5. 우리 현장에서 수집해야 할 분모

제안 지표(각각 개별 모집단을 명시):

$$
IRI_{\rm count}=\frac{\sum_{k=1}^{N_c}\mathbf1\{B_k\ne Y_k\}}{N_c},
\quad
IRI_{\rm phantom}=\frac{\sum_{k=1}^{N_c}\mathbf1\{B_k>0,Y_k=0\}}{N_c}.
$$

N_c는 같은 컷오프에서 대조 가능한 독립 실사 행 수다. Y_k 자체에 오차가 있을 수 있으므로 검증 실사라면 그 방식도 기록한다.

$$
p_{\rm miss}(h)=
\frac{\#\{\text{독립 확인된 실제 입고 중 }h\text{까지 미수신}\}}
{\#\{\text{독립 확인된 실제 입고}\}},
$$

$$
p_{\rm dup}=\frac{\#\{\text{실제 입고 사건 중 복수 기록이 확인된 사건}\}}
{\#\{\text{독립 확인된 실제 입고}\}}.
$$

h는 사전 정의한 관측 창[틱]; 영구 누락률이 아니라 h까지의 미수신률이다. 중복 메시지 건수/수신 메시지 건수와도 다른 지표다. 각각의 SKU, 공장, 도크, 교대 및 오류 형태별 분자·분모를 저장한다. 실사 빈도는 실사 건수/(품목-장소·일), 또는 일정 기간 내 1회 이상 확인된 품목-장소의 비율로 따로 측정한다. 오류 발견을 위해 선택된 표본과 평가용 표본을 섞지 않는다. 근거: https://www.oversight.gov/sites/default/files/documents/reports/2025-05/DODIG-2025-100_Redacted_Final_SECURE.pdf ; https://proceedings.mlr.press/v139/kossen21a.html ; https://doi.org/10.1016/j.rcsop.2024.100516 .

## 6. EPCIS, 메시지 처리, 공개 데이터: 스키마는 물리 사실의 증명서가 아니다

### 6.1. 표준의 최근 버전과 의료 공급망의 구현 교훈

2022년 EPCIS 2.0.0의 사건 시간·기록 시간·오류 선언 의미를 확인했다. GS1 표준 아카이브에는 2025-07-01의 2.0.1이 등재되어 있다. 2.0.1 artefacts는 JSON Schema, JSON-LD context, SHACL, XML Schema, API 정의 등 표준 검증용 자료를 제공한다. 2.0.0에서 2.0.1의 전체 변경 목록을 독립적으로 검사한 결과는 not found. 출처: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/standards/epcis/archive ; https://ref.gs1.org/standards/epcis/2.0.1/artefacts ; https://ref.gs1.org/docs/epcis/2.0.1/examples/ .

의약품 분야 GS1 US의 DSCSA 적용 지침 R1.3(2022)은 출하 데이터의 취소/정정과 error declaration을 다루며, 당시 해당 정정 방식의 보편적 채택을 전제할 수 없음을 설명한다. FDA의 DSCSA pilot program 역시 선택된 실증 프로젝트를 소개하지만 참여가 규제 준수의 인증은 아니고 민감한 거래 정보가 공개되지 않을 수 있다. 출처: https://documents.gs1us.org/adobe/assets/deliver/urn%3Aaaid%3Aaem%3A98200fef-69f9-4b9a-a7e3-8062f55f3dd7/Applying-GS1-System-of-Standards-for-DSCSA-and-Serialized-Interoperable-Traceability-R1-3.pdf ; https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/dscsa-pilot-project-program .

| 필드/구조 | 적용 제안 |
|---|---|
| eventTime, eventTimeZoneOffset | 캡처 응용이 주장한 사건 시간과 시간대; 실물 엔진 truth와 구별 |
| recordTime | 저장소가 기록한 시간. 캡처에서 제공된 값을 신뢰해 재사용하는 필드가 아님 |
| eventID | 사건 식별, 재전송 대사. 오류 선언이 같은 원래 eventID를 사용할 수 있는 예외를 별도 처리 |
| ObjectEvent, quantityList (epcClass, quantity, uom), action, bizStep | 품목/수량 및 업무 맥락 표현. OBSERVE 사건 모두를 재고 증분으로 처리하지 않음 |
| readPoint, bizLocation, sourceList/destinationList, bizTransactionList | 하역 지점·업무 장소·운송 및 거래 연결. 실제 제공·필수 여부는 사건/프로파일에 따라 확인 |
| errorDeclaration, correctiveEventIDs | 원래 사건에 대한 오류 선언 및 정정 참조. 별도 실물 이동을 만들어서는 안 됨 |
| availableAt, physicalTruthId, receiptBusinessKey, payloadHash | TAKT 내부의 응용·실험 필드. 표준 필드라고 주장하지 않음; physicalTruthId는 판정 전용 |

eventID는 표준상 선택적이므로 도입 프로파일에서 필수화할지 정한다. 정상 재전송과 같은 업무 사건이 다른 ID로 잘못 발행된 경우를 분리한다. 출하/수령 수량이 서로 다를 수도 있고 정상 분할 하역일 수도 있으므로 단순히 같거나 다르다는 이유만으로 중복 삭제하지 않는다. 정정 및 원천 대조의 검토 흐름이 필요하다. 근거: 위 EPCIS 표준 및 GS1 US 지침.

### 6.2. 분산 이벤트 처리: Kafka와 Flink에서 얻는 검사 항목

Apache Kafka 공식 설계 문서 https://kafka.apache.org/design/ 는 메시지 전달 의미와 정확히 한 번 처리의 경계를 구분한다. 재전송될 수 있는 메시지를 소비하는 응용의 외부 효과까지 정확히 한 번 처리하려면 상태/출력과 소비 진행상태의 연계가 필요하다. 특정 메시지 브로커 사용 자체가 ERP의 입고 1회 반영을 보장하지 않는다.

Apache Flink 공식 개발 문서 https://nightlies.apache.org/flink/flink-docs-master/docs/concepts/time/ ; https://nightlies.apache.org/flink/flink-docs-master/docs/dev/datastream/operators/windows/ 는 사건시간과 처리시간, watermark, 늦은 데이터의 처리 경계를 설명한다. master 문서는 버전이 바뀔 수 있으므로 실행 도입 시 릴리스 버전을 별도 고정해야 한다. watermark는 사건시간 진행의 처리상 추정/신호이지 실제 세계에 더 오래된 사건이 없다는 물리 증명은 아니다. 윈도우의 허용 지연 이후 데이터도 재고 대사에서는 별도 오류 처리로 보내야 한다.

위 개념은 2021년 이전에도 존재했다. 최신 문서에 나타난 현재 구현 관행을 차용하는 것이며 새로운 2021–2026년 발명이라고 주장하지 않는다.

TAKT 제안:

1. 원본 메시지 및 정정 레코드는 불변 이력에 저장하고, 장부 투영은 재계산 가능하게 한다.
2. 동일 ID·동일 의미의 재전송은 업무 효과를 한 번만 발생시킨다. 같은 ID에 오류 선언이 붙는 정상 예외를 무시하지 않는다.
3. 다른 ID의 중복은 수량, 하역 범위, 배송/거래 키, 분할 번호로 대사한다. 확정되지 않은 사건을 자동 삭제하지 않는다.
4. 이벤트 처리 기록과 장부 갱신의 원자성 및 재시작 후 재처리를 시험한다.
5. 정정 후 장부 해시가 같아도 과거 배차기에 보였던 정보와 당시 정책의 결과는 변경하지 않는다.
6. 측정 범위는 물리 상태가 바뀌었는지, 단지 장부를 읽는 시점이 달라졌는지 구별한다.

### 6.3. 공개 데이터·다운로드 후보와 재현 가능성

| 자료 | 접근 경로·내용 | 사용 가능 범위 / 한계 |
|---|---|---|
| EPCIS 2.0.1 공식 artefacts 및 예제 | https://ref.gs1.org/standards/epcis/2.0.1/artefacts ; https://ref.gs1.org/docs/epcis/2.0.1/examples/ | 공개 스키마·예제. 문법, 정정, 수량 단위 처리 fixture에 적합. 실제 독립 감사 레코드 아님 |
| DoD OIG 2025 부품 감사 | https://www.oversight.gov/sites/default/files/documents/reports/2025-05/DODIG-2025-100_Redacted_Final_SECURE.pdf | 공개 PDF, 수치와 사례. 882건 전체의 독립 행 단위 원본 및 사건시각 쌍 not found |
| FDA food traceability exercises 2026 | https://www.fda.gov/media/192993/download?attachment= ; https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods | 보고서 및 기록 요소의 공개 지침. 제공된 예제 스프레드시트 후보 https://www.fda.gov/media/181946/download?attachment= 는 이번 접근에서 파일 내용을 확인하지 못했음. 실제 물리-장부 실사 데이터 아님 |
| OCEL inventory management | https://www.ocel-standard.org/event-logs/simulations/invent_manag/ ; 다운로드 후보 https://zenodo.org/records/21868194 | 생성된 재고 관리 데이터·사건 로그 설명; 물품 입출고의 연계와 다중 객체 replay 시험 후보. 동일 생성기에서 파생한 수량은 독립 실사 truth가 아님. Zenodo 파일 내용 재확인 not found |
| OCEL logistics | https://www.ocel-standard.org/event-logs/simulations/logistics/ | 모의 물류 로그 설명에 35,761 events, 14,013 objects가 기재됨. 트럭·처리단위 연결 및 이벤트 변형 시험 후보. 실제 장부 오류의 분포가 아님 |
| Alessandro Berti / RWTH PADS, 2026-01-22 공개 Zenodo 데이터, v2 | https://zenodo.org/records/18334009 ; https://doi.org/10.5281/zenodo.18334009 | 공개 레코드에 transfer order 등 샘플 파일이 등재됨(4_transfer_order.zip). 업무 객체 연결 시험 후보. 원시 실사 대응 여부 not found; 파일 다운로드 후 정합성 검증 미실시 |
| 병원 기록 연구 | https://doi.org/10.1016/j.rcsop.2024.100516 ; https://doi.org/10.1177/00185787211061380 | 공개 집계와 논문 서지. 실물-장부 쌍·원천 사건·기록시각을 갖춘 완전한 공개 행 자료 not found |

**확인 결과:** 공개 이벤트 형식, 생성 로그, 감사 보고서와 다운로드 목록은 찾았다. 하지만 2021–2026년 실제 자동차 부품 공급망의 같은 장소·품목·컷오프에서 독립적으로 측정한 실물 수량과 사전 장부 수량, 대응 입고 ID, 발생/기록 시각을 모두 제공하는 검증된 원시 공개 데이터는 **not found**. 다른 산업에서도 이번에 확인한 자료 중 이러한 조건을 모두 충족한 공개 실사 행 데이터는 not found. 링크된 합성 로그를 산업 오류율 보정의 근거로 사용하면 안 된다.

향후 수집(제안): 독립 auditId, event business key, plant, sku, UOM, countStart/End, physical cut-off, book snapshot version, before/after quantity, count method, audit probability, reason, actual shipment/receipt association, eventTime, recordTime, availableAt, correction time을 기록한다. 민감 정보는 가명화한다. 같은 스캔이 실사와 ERP 양쪽의 근거라면 독립 검증이 아님을 표시한다. 근거: EPCIS artefacts, OIG 2025 감사, Kossen 등 2021 active testing(https://proceedings.mlr.press/v139/kossen21a.html).

## 7. 통계·기계학습: 위험 기반 감사와 평가를 분리한다

### 7.1. Active testing: 위험으로 골라 센 표본은 전체 대표가 아니다

Jannik Kossen, Sebastian Farquhar, Yarin Gal, Tom Rainforth (2021), Active Testing: Sample-Efficient Model Evaluation, ICML, PMLR 139, 5753–5763. https://proceedings.mlr.press/v139/kossen21a.html

이 연구는 모델 평가용 라벨 수집을 효율화하고 능동 선택에서 생기는 편향을 다루는 접근을 제안한다. 학습용 active learning과 평가용 active testing은 목적이 다르다. 자동차 재고 실사로 옮길 것은 중요도가 높은 오류를 찾아 행동을 개선하는 조사와 전체 오류 수준을 추정하는 평가가 서로 다른 표본 설계라는 점이다.

예를 들어 N개의 품목-장소-시각 평가 행 중 포함 여부 I_k, 알려진 포함확률 p_k>0, 독립 실사로 확인한 불일치 z_k∈{0,1}에 대해 다음 Horvitz–Thompson 형태의 직접 유도식을 쓸 수 있다.

$$
\hat\theta=\frac1N\sum_{k=1}^N\frac{I_kz_k}{p_k},
\quad E[I_k/p_k]=1.
$$

고정된 유한 모집단과 올바른 포함확률에서 E[θ̂]=(1/N)Σz_k다. 이 식은 위 논문의 모든 순차 샘플링 추정기를 그대로 옮긴 것이 아니다. 비복원 적응 표본에서는 실제 포함확률 계산과 분산 추정이 더 복잡하다. p_k=0인 집단을 영구히 배제하면 이 설계로 그 집단의 오차율을 식별할 수 없다.

운영 팔은 비용을 낮출 만한 품목을 위험 기반으로 감사하고, 평가 팔은 미리 정한 확률 표본을 사용한다. 평가용 실사 결과를 정책 입력으로 유출하지 않는다. 현장에서 같은 실사가 운영에 반영돼야 하는 상황이라면 별도 홀드아웃 또는 시험 설계를 명시한다. 표본 선택률, 비응답, 잘못된 실사, 동일 도크/품목/시드 내 상관을 기록한다. TAKT에 필요한 표본수 및 유효 감사 비용은 not found.

### 7.2. 2022–2025년 재고 강화학습과 공통 난수 기반 후보 탐색

Joren Gijsbrechts, Robert N. Boute, Jan A. Van Mieghem, Dennis J. Zhang (2022), Can Deep Reinforcement Learning Improve Inventory Management? Performance on Lost Sales, Dual-Sourcing, and Multi-Echelon Problems, Manufacturing & Service Operations Management 24(3), 1349–1368. https://doi.org/10.1287/msom.2021.1064

연구는 여러 재고 문제에 대한 심층 강화학습의 수치 성능을 비교한다. 그 실험의 정상상태/수요/정보 가정은 본 수량 보존형 IRI 및 유한시간 자동차 운송과 다르다. 큰 신경망을 사용한다는 이유만으로 관측되지 않은 상태를 알아낼 수 없고, 물리 truth를 입력한 학습 모델의 점수는 실현 가능한 배차 정책의 점수가 아니다.

Temizöz, Imdahl, Dijkman, Lamghari-Idrissi, van Jaarsveld (2025), Deep Controlled Learning for Inventory Control, European Journal of Operational Research 324(1), 104–117. https://doi.org/10.1016/j.ejor.2025.01.026

이 연구는 후보 제어의 시뮬레이션 비교에서 공통 난수와 순차적인 후보 축소를 이용하는 접근을 다룬다. 본 사례에서 재사용할 부분은 동일한 현재 belief에서 여러 실사·배차 후보를 짧은 rollout으로 비교하고 명백히 낮은 가치의 후보를 줄이는 방식이다. 자동차 판에서 동일한 최적성 격차 또는 시간 절감은 not found.

추천 순서: 먼저 멱등 장부, 미확인 사건 대사, 단순 확률 추정과 물리 위험 기반 휴리스틱을 기준으로 검증한다. 이후 복잡한 학습 정책은 동일 정보집합 및 동일 비교 계약으로 평가한다. 학습이나 후보 탐색에 쓴 시드와 최종 판정 시드는 분리한다.

### 7.3. Reward overoptimization: 보기 좋은 장부를 보상하면 안 된다

Leo Gao, John Schulman, Jacob Hilton (2023), Scaling Laws for Neural Language Models' Reward Model Overoptimization, ICML, PMLR 202, 10835–10866. https://proceedings.mlr.press/v202/gao23h.html

이 연구는 언어모델에서 대리 보상에 대한 최적화가 목표 보상과 달라질 수 있는 실험을 제시한다. 자동차 재고에 같은 스케일링 법칙이 성립한다는 증거는 없다. 전이하는 것은 **대리 지표를 독립 목표와 분리해 검증한다**는 원리다.

장부 가용성만을 점수로 두면 중복 수신한 입고가 높게 평가될 수 있다. 이는 정책이 악의적으로 조작했다는 뜻이 아니라 정보 구조와 지표 정의에서 생기는 역전이다. 실제 부족 S를 낮추는 정책이 장부 coverage R을 높이는 정책과 일치하지 않는 반례를 §8에서 보인다.

$$
R_c-R_b>0,\qquad S_c-S_b>0
$$

이면 후보의 보고 가용성은 향상되고 실제 부족은 악화된다(부족은 작을수록 좋음). 이 경우 실제 부족 불악화 계약에 의해 후보를 기각한다. 상기 부등식은 본 프로젝트의 채택 규칙 제안이며 ML 논문에서 증명한 물류 결과가 아니다.

## 8. 봉인 trace 시험 — 고정 물리 replay와 폐루프 비교를 구분

### 8.1. 두 단계의 실험

**A. 고정 trace 재생(검증 계획):** 기존 판의 실물 입고·적재·소비·생산 사건과 시각, 수량, 순서 및 상태 해시를 변경 불가 자료로 봉인한다. 관측만 정상/지연/중복/누락으로 변형한 별도 manifest를 생성한다. 배차 행동도 기존 값으로 고정하여 물리 결과와 비용이 정확히 동일한지 검사한다. 이 단계에서 정책이 보충 결정을 변경하지 않으므로 개선된 물리 부족을 증명할 수 없다.

**B. 폐루프 정책 비교(검증 계획):** 같은 초기 조건, 독립 외생 사건 및 관측 오류 생성 규칙을 사용하고, 정책이 바꾸는 내생 배차와 도착은 다시 계산한다. 입고·출하 사건별 안정된 키와 독립 난수 스트림을 사용하여 공통 난수의 의미를 유지한다. 정책이 만든 신규 사건에 기존 기준판의 동일 난수를 무조건 붙이지 않는다. 실제 물리 궤적 차이를 허용하면서 수지 제약을 엄격히 유지한다. 기존 총론에 이미 있는 절차를 유지하며, DCL의 후보 비교 설계와 대조했다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X027/webgpt.md ; https://doi.org/10.1016/j.ejor.2025.01.026 .

| 새로 강조할 변형 | 검증 조건 |
|---|---|
| 같은 물리 입고를 다른 두 ID로 전송 | 물리량 불변; 정상 분할 하역과 구별 |
| 과거 입고가 실사 컷오프 이후 도착 | 과거 관측만 갱신; 물리 이동 없음; 이미 포함된 수량을 재적용하지 않음 |
| 최신 사건은 정상인데 오래된 사건만 누락 | AoI 양호 여부와 실제 미결 사건 수는 별도 |
| 차량 한 대에 묶인 여러 SKU의 관측 손실 | 결합 오류; 독립 주변분포의 곱으로 과신하지 않음 |
| 메시지 도착이 판 종료 후 | 현 시점 미수신을 영구 누락으로 단정하지 않음 |
| 기록 갱신 직후 소비 응용 재시작 | 멱등 replay로 물리량·장부의 중복 효과 방지 |
| 감사 후보의 위험 선택과 평가 무작위 선택 분리 | 추정 대상 및 포함확률이 다름 |
| 장부 coverage 개선/실제 shortage 악화 | 결정론적 역전 반례에서 기각 |

설계 근거: https://doi.org/10.1287/msom.2023.0274 ; https://doi.org/10.1016/j.jfranklin.2022.10.050 ; https://kafka.apache.org/design/ ; https://proceedings.mlr.press/v139/kossen21a.html .

### 8.2. 실제 계산한 신규 2부품 BOM 반례

기존 총론의 단일품목 반례와 별개로, 이번에는 A와 B 모두 있어야 배치가 시작되는 6틱 결정론적 소형 fixture를 직접 계산했다. 아래 값은 합성 시험이며 OEM의 오류율도, 실제 TAKT 판 실행 결과도 아니다.

초기 공장 A=6, B=0; 공급원 A=10, B=10; 이미 발송된 외생 이동 중 재고 A=9, B=4. 매 틱마다 배치 기회 하나가 생기며 A 1개, B 2개가 동시에 필요하다. 부족하여 시작하지 못한 배치 기회는 이 예제에서 이월하지 않는다. 실제 작업 지시의 잔량 이월·OTIF·차량 원장은 구현하지 않았다. 차량은 틱당 보충 한 건, 다음 틱 도착 가능; 부족 판정 시 B부터 2개, 그렇지 않고 A가 부족하면 A 1개를 공급원에서 출발시킨다. 마지막 틱에는 출발하지 않는다.

| 외생 사건 ID | 실제 입고 틱 | 품목 | 수량 | 기록 도착 틱 | 오류 |
|---|---:|---|---:|---|---|
| rA1 | 1 | A | 6 | 4 | 3틱 지연 |
| rB1 | 1 | B | 4 | 1, 1 | 중복 |
| rA2 | 2 | A | 3 | 없음 | 누락 |

봉인 manifest의 JSON 표현(키 정렬, 구분자 공백 없음, UTF-8)을 해시한 값:
SHA-256 87e8018b8b2d5af46474948e9951bcdb7c5100d7d04c8f7ec23e30de122cbbb8.

    ext = [('rA1',1,'A',6,[4]),('rB1',1,'B',4,[1,1]),
           ('rA2',2,'A',3,[])]
    manifest = {
      'initial_plant': {'A':6,'B':0},
      'initial_supplier': {'A':10,'B':10},
      'initial_external_in_transit': {'A':9,'B':4},
      'demand_per_tick': {'A':1,'B':2},
      'horizon':6, 'lead_ticks':1, 'fixed_receipts':ext
    }
    # Python: hashlib.sha256(json.dumps(manifest, sort_keys=True,
    # separators=(',',':')).encode()).hexdigest()

비교 팔 O는 매 결정 시각 완전 실사로 보충 판단용 view를 실물과 같게 만드는 oracle이다. 비용·시간 0이라는 이상적 정보 상한 팔이며 실행 가능한 현장 추천 정책은 아니다. 팔 N은 입고 중복을 포함한 원시 장부를 신뢰한다. 두 팔 모두 물리 소비는 실제 수량이 충분할 때만 실행하고 소비 기록은 정상이다. 추가 보충의 입고 기록도 정상이다. 두 팔의 원시 장부는 별도로 갱신한다. 따라서 아래 '보고 가용성'은 각 팔의 **운영 판단에 사용한 view**의 충족률이며 oracle 팔의 원시 장부를 비교한 수치는 아니다.

| 틱 | O 실물/판단 (A,B) | O 출발 | O 배치 성공 | N 실물(A,B) | N 판단 장부(A,B) | N 출발 | N 배치 성공 |
|---:|---|---|---:|---|---|---|---:|
| 1 | (12,4) | — | 1 | (12,4) | (6,8) | — | 1 |
| 2 | (14,2) | — | 1 | (14,2) | (5,6) | — | 1 |
| 3 | (13,0) | B 2 | 0 | (13,0) | (4,4) | — | 0 |
| 4 | (13,2) | — | 1 | (13,0) | (10,4) | — | 0 |
| 5 | (12,0) | B 2 | 0 | (13,0) | (10,4) | — | 0 |
| 6 | (12,2) | — | 1 | (13,0) | (10,4) | — | 0 |

| 지표 | O | N | N−O |
|---|---:|---:|---:|
| 운영판에 표시된 배치 가용성 | 4/6 | 6/6 | +2/6 |
| 실물 배치 가용성 | 4/6 | 2/6 | −2/6 |
| 실물 부족 틱 | 2 | 4 | +2 |
| 소비 A | 4 | 2 | −2 |
| 소비 B | 8 | 4 | −4 |
| 보충 출발 건수 | 2 | 0 | −2 |
| 종료 공급원(A,B) | (10,6) | (10,10) | (0,+4) |
| 종료 공장(A,B) | (11,0) | (13,0) | (+2,0) |
| 종료 이동 중(A,B) | (0,0) | (0,0) | (0,0) |

검산: 초기 A 총량 25, B 총량 14. O의 A=10+11+4=25, B=6+0+8=14; N의 A=10+13+2=25, B=10+0+4=14. 매 틱·품목별 수지를 확인했다. N의 장부상 판단 가용성은 향상되지만 실물 부족은 2틱 더 길다. 동일 공장의 자재 부족 정지 단가를 c라고 하면 이 fixture의 정지 비용 차이는 +2c이다. 트럭 비용, 작업 지시 지각 및 OTIF는 이 fixture에서 산출하지 않았으므로 총비용 우열은 not found.

재현 의사코드:

    for arm in ['oracle', 'naive']:
        X = copy(initial_plant)
        B = copy(initial_plant)
        supplier = copy(initial_supplier)
        transit = copy(initial_external_in_transit)
        scheduled = {}
        used = {'A':0,'B':0}
        for t in range(1,7):
            # 이전 틱의 신규 보충 도착 (정상 기록)
            for i,q in scheduled.items():
                X[i]+=q; B[i]+=q; transit[i]-=q
            scheduled = {}
            for id,physical_tick,i,q,record_ticks in ext:
                if physical_tick == t:
                    X[i]+=q; transit[i]-=q
                for r in record_ticks:
                    if r == t: B[i]+=q
            v = copy(X if arm=='oracle' else B)
            reported = v['A']>=1 and v['B']>=2
            feasible = X['A']>=1 and X['B']>=2
            if t<6:
                for i,q in [('B',2),('A',1)]:
                    if v[i]<q and supplier[i]>=q:
                        supplier[i]-=q; transit[i]+=q
                        scheduled[i]=q
                        break
            if feasible:
                for i,q in [('A',1),('B',2)]:
                    X[i]-=q; B[i]-=q; used[i]+=q
            for i,total in [('A',25),('B',14)]:
                assert supplier[i]+X[i]+transit[i]+used[i]==total
            save(arm,t,v,reported,feasible,X,B,supplier,transit)

**판정:** N은 보고 가용성을 높이고 실제 부족을 악화시키는 결정론적 반례에서 탈락이다. O를 실제 정책으로 채택하자는 뜻은 아니다. 이 시험은 운영 지표의 역전을 보여주는 검사이며, 특정 추정기의 최적성이나 실제 현장 효과의 증거가 아니다. 실물 truth를 사용하는 O는 평가용 상한으로만 유지한다. 실제 TAKT 기준판의 봉인 trace가 제공되지 않아 A단계 고정 replay와 전체 24,780틱 폐루프 비교는 수행하지 못했다.

### 8.3. 독립적인 평가 지표와 짝 실험

고정 평가 기회 집합 K에 대해

$$
Coverage_{\rm reported}=
|K|^{-1}\sum_{(j,t)\in K}\mathbf1\{\forall i:v_{ni,t}\ge b_{ji}\},
$$

$$
Coverage_{\rm physical}=
|K|^{-1}\sum_{(j,t)\in K}\mathbf1\{\forall i:X^a_{ni,t}\ge b_{ji}\}.
$$

v는 정책에게 보이는 운영 view, X^a는 실제 가용 실물이다. 같은 K에서 비교한다. 실제 라인 가용 기회가 정책에 따라 내생적으로 달라진다면 그 분모와 분자를 별도로 보고하고, 고정 계획 수요 집합에 대한 지표와 혼동하지 않는다.

$$
OTIF(T)=\frac{\#\{j:0\le d_j\le T,\ C_j\le d_j\}}
{\#\{j:0\le d_j\le T\}}.
$$

이는 사용자 정의다. 미완료 작지 C_j=∞, 분모가 0이면 NA. 장부 커버리지를 OTIF라고 부르지 않는다. 물리 부족 틱, 지각 발생량, 아직 열려 있는 지각 작지, 새 blocked work order, 운행 법규 위반과 기존 비용 원장을 함께 보고한다.

추정기의 확률 점수는 예측 부족확률 p_k, 물리 부족 여부 o_k∈{0,1}, 평가 건수 N에 대해

$$
Brier=\frac1N\sum_{k=1}^N(p_k-o_k)^2
$$

로 계산할 수 있다. 잘 보정된 예측과 실제 부족 감소는 별개의 합격 조건이다. 평가 라벨을 선택할 때 §7.1의 대표성 문제를 고려한다.

동일 시드 짝 s에서 D_s=S_{cand,s}−S_{base,s}, S는 실제 부족 틱이다. 독립 시드 짝의 표준오차는 s_D/√n이며 단측 상한 U=mean(D)+t_{1−α,n−1}s_D/√n을 사용하는 방식은 차이 분포와 표본 조건을 만족할 때 적용한다. 물리 부족 불악화 마진 m은 사전등록한다. U≤m이면 해당 기준을 통과하고, 실제 악화가 확인되면 기각, 불확실하여 통과하지 못하면 보류한다. 유의하지 않은 악화는 동등성의 증거가 아니다. 기존 계약의 신규 blocked work order 불허 및 법적 제약은 별도 하드 조건으로 남긴다. paired CI 근거: https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; 정책 후보 비교의 최근 근거 https://doi.org/10.1016/j.ejor.2025.01.026 .

통계 판정에서 전체 24,780틱을 독립 반복 수로 사용하지 않는다. 시드 짝을 독립 단위로 하고, 보드별 오류 유형과 강도를 사전 고정한다. 마진, 표본수, 실제 시드별 결과는 not found. 합성 fixture의 보고/실물 역전은 통계 검정 없이 정확히 계산되는 반례이므로 정책의 최소 회귀 검사로 활용한다.

## 9. 전이 판정과 2021–2026년 발전의 의미

| 시기 | 실제로 발전·확인된 것 | TAKT에 가져오지 말아야 할 것 |
|---|---|---|
| 2021 | AoI 체계화, active testing을 통한 평가용 라벨 선택 연구 | 최신 타임스탬프가 곧 기록 무결성이라는 가정; 평가 편향 미보정 |
| 2022 | EPCIS 2.0; 재고 강화학습 비교; 병원 기록 프로세스 준실험 | 통신 프로토콜만으로 실물 이동을 확정하거나 완전관측 학습기를 배차에 사용 |
| 2023 | 강건한 고정 지연 평활화, 분포 강건 MPC, 대리 보상 과최적화 실험 | 연속 제어의 최적성/안전성 증명 또는 언어모델의 스케일링 법칙 |
| 2024 | 실사·보충 공동 최적 정책 연구 온라인 발표, 병원 기록 지연 개선 | 특정 소매 감사 임계값, 병원 지연 일수를 그대로 사용 |
| 2025 | 거래 오류와 실제 물리 손실 분리, 다품목 동적 검사 및 후보 학습, 독립 군수 감사, EPCIS 2.0.1 | 소매 모의 비용절감률, 군수 실사 정확도를 자동차 사건 오류 확률로 사용 |
| 2026 | FDA 공급망 추적성 훈련 및 공개 로그 후보 | 식품 로트 필드 완전성 수치를 실물 가용성이나 자동차 누락률로 대체 |

출처(시기 순): https://doi.org/10.1109/JSAC.2021.3065072 ; https://proceedings.mlr.press/v139/kossen21a.html ; https://ref.gs1.org/standards/epcis/2.0.0/ ; https://doi.org/10.1287/msom.2021.1064 ; https://doi.org/10.1177/00185787211061380 ; https://doi.org/10.1016/j.jfranklin.2022.10.050 ; https://doi.org/10.1016/j.artint.2023.103920 ; https://proceedings.mlr.press/v202/gao23h.html ; https://doi.org/10.1287/moor.2022.0145 ; https://doi.org/10.1016/j.rcsop.2024.100516 ; https://doi.org/10.1287/msom.2023.0274 ; https://doi.org/10.1016/j.ejor.2024.09.033 ; https://doi.org/10.1016/j.ejor.2025.01.026 ; https://www.oversight.gov/sites/default/files/documents/reports/2025-05/DODIG-2025-100_Redacted_Final_SECURE.pdf ; https://ref.gs1.org/standards/epcis/archive ; https://www.fda.gov/media/192993/download?attachment= ; https://zenodo.org/records/18334009 .

**확립된 것:** 보존 항등식, 조건부 확률의 갱신, 특정 조건 아래 정보 가치의 비음수성, 메시지와 실물 사건을 구분하는 EPCIS 의미, 해당 실증의 관측 수치.

**조건부인 것:** 소매 임계 보충 정책 및 비임계 감사 구조의 증명 범위, 다품목 동적 실사의 성능, 평활화·강건 MPC·강화학습의 수치 성능, 전후 병원 개선의 원인 해석.

**관행인 것:** 실사·대사·멱등 처리, 정정 이력, 업무 사건 키, 시간 경계의 명시적 처리. 도구 또는 표준 도입 자체가 실물 정확성을 증명하는 것은 아니다.

**제안인 것:** 오류형태를 분리한 관측 채널, 미결 사건과 제약된 belief, 결합 BOM 위험과 실사의 기대 정보 가치, 독립 감사 표본, 보고/실물 역전 기각 계약.

**not found:** 각 명명된 자동차 공장의 사건별 오류율, 지연·중복·누락의 결합분포, 독립 공개 원시 실사 쌍, 실사 시간·비용·오류 모형, 최적 감사 주기 및 안전재고, 실제 TAKT 판에서의 개선 폭, 전체 시드 짝 결과. 원문 접근은 출판사 초록·서지 및 공개 대학/정부 문서 중심이다. 일부 PDF의 텍스트는 확인했지만 페이지 이미지 조회가 실패했고, 일부 논문 전체의 접근이 제한되어 정리의 증명과 데이터 재분석까지 확인하지 못했다. 공개 데이터 목록은 파일 단위 다운로드 가능성 또는 소개를 확인한 것이며 모든 ZIP·스프레드시트를 직접 내려받아 검증하지 않았다. 본문 유도식은 이를 보완하는 설계안이지 원 논문의 정리와 동일하다는 주장이 아니다. 위 소형 fixture는 실행했으나 실제 TAKT 기준판의 trace나 코드로 실행하지 못했다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 지원 출처

| 권고 및 변경점 | 근거 URL |
|---|---|
| 물리 손실률 0을 유지하고 거래 오류와 미확인 사건을 별도 추정 | https://doi.org/10.1287/msom.2023.0274 |
| 늦은 관측은 과거 belief 갱신·현재까지 재생; AoI와 무결성 분리 | https://doi.org/10.1016/j.jfranklin.2022.10.050 ; https://doi.org/10.1109/JSAC.2021.3065072 |
| 감사는 오차량이 아니라 결합 BOM 부족·배차 변경 가능성·기대 정보가치로 선정 | https://doi.org/10.1287/moor.2022.0145 ; https://doi.org/10.1016/j.ejor.2024.09.033 |
| 미검증 오류분포로 최적화하지 않고 복수 오류 시나리오에서 강건성 평가 | https://doi.org/10.1016/j.artint.2023.103920 |
| 정정 후 보고 정확도와 독립 현물 정확도를 구분하고 다른 산업 오류율의 직접 전이를 금지 | https://www.oversight.gov/sites/default/files/documents/reports/2025-05/DODIG-2025-100_Redacted_Final_SECURE.pdf ; https://doi.org/10.1016/j.rcsop.2024.100516 |
| EPCIS 버전 고정, 업무 사건 멱등성·정정·늦은 메시지 재생·재시작 검증 | https://ref.gs1.org/standards/epcis/2.0.1/artefacts ; https://kafka.apache.org/design/ ; https://nightlies.apache.org/flink/flink-docs-master/docs/concepts/time/ |
| 위험 기반 감사와 대표 평가용 감사의 분리, 비교 팔 공통 난수·홀드아웃 | https://proceedings.mlr.press/v139/kossen21a.html ; https://doi.org/10.1016/j.ejor.2025.01.026 |
| 보고 coverage가 좋아져도 실물 부족이 악화되는 정책 기각; 2부품 fixture 회귀 검사 | 본 보고서 §8.2 합성 계산; 대리 보상과 실제 목표 분리의 근거 https://proceedings.mlr.press/v202/gao23h.html ; 독립 군수 감사 https://www.oversight.gov/sites/default/files/documents/reports/2025-05/DODIG-2025-100_Redacted_Final_SECURE.pdf |
