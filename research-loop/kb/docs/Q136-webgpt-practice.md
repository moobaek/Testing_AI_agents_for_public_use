---
id: Q136-webgpt-practice
question_id: Q136
domain: logistics
source: webgpt-practice
title: 보완성이 있는 온라인 자원 배분 — 원쌍대 알고리즘과 공정성
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q136 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q136 연구 보고서 — 현장 실무 · 표준 · 벤더 관점
## 상호보완적 자원의 온라인 배분, 공정성 제약, primal-dual/bid-price와 실시간 트럭 배차

조사 기준일: 2026-11-29  
대상: 자동차 인바운드 물류 시뮬레이션. 허브·상류 부품 공장·조립 공장·트럭을 연결하고, 30초 틱 및 약 8.6일 유한 실행 기간에서 조립 정지 비용, 작지 지각 비용, 운송비와 재고비를 계산하는 시스템.

---

## 0. 조사 범위, 앞선 보고서와의 차이, 결론

### 0.1 앞선 일반 조사와의 차이

먼저 master 브랜치의 research-loop/results/Q136/webgpt.md를 읽었다. 그 보고서는 온라인 packing/LP, bid-price, dual mirror descent, hypergraph matching, ATO, 경쟁비·regret 정리, 공정성 이론, EURO NeurIPS VRP 대회, OR-Tools, NYC TLC 데이터 등을 이미 다뤘다.

이번 보고서는 그 이론을 다시 증명하거나 같은 벤치마크를 반복하지 않는다. 초점은 다음으로 제한한다.

1. 자동차 제조·물류 현장에서 실제로 교환하는 계획·호출·출하 정보와 표준.
2. 제조운영 KPI 및 물류 프로세스 지침이 규정하는 것과 규정하지 않는 것.
3. 공개된 배차 솔버와 벤더 문서에 실제로 노출된 제약·목표·온라인 재계획 기능.
4. 현장 운영의 숫자와 공개 자료에서 숫자를 찾을 수 없는 항목.
5. 이 기능을 TAKT에 가져올 때 필요한 커스텀 조립 묶음·공정성 계층과 재현 가능한 반증 시험.

앞선 보고서가 다룬 학술적 경쟁비와 regret의 상세 정리는 여기서 재수록하지 않는다. 이번 관점에서 확인한 표준·벤더 문서에는 자동차 인바운드 트럭 배차에 대한 primal-dual 경쟁비 보장이 나타나지 않았다.

### 0.2 핵심 결론

**현장 적용 권고는 기존 경로 생성기 위에 조립 묶음 평가기, 자원별 희소성 가격, 공장별 서비스 부족 보정기를 얹는 하이브리드 방식이다.** 공개 벤더 구현만으로 완성되는 문제는 아니다.

- 표준은 자재관리 프로세스, 제조운영 인터페이스, KPI 정의, 공급망 이벤트, 운전자 운행·휴식 한계를 다룬다. 표준이 온라인 truck dispatch의 primal-dual 알고리즘이나 competitive ratio를 지정한다는 근거는 찾지 못했다. ISO 22400-2: https://www.iso.org/standard/54497.html ; IEC 62264-1: https://www.iso.org/standard/57308.html ; IEC 62264-3: https://www.iso.org/standard/67480.html
- 자동차 자재관리에서는 납품 일정, JIT 호출, 출하 통지, 생산·자재 계획, 공급자와 고객 간 정보 교환이 중요하다. AIAG의 MMOG/LE는 자동차 공급망의 materials management/logistics 평가 프레임워크다. 공개 페이지: https://www.aiag.org/supply-chain-management/mmog-le
- 공개 배차 엔진 VROOM은 차량별 다차원 용량, 작업 우선순위, 시간창, 기술/차량 적합성, 운전자 휴식, pickup-delivery shipment를 입력으로 받는다. 그러나 여러 부품이 모두 도착해야 한 조립 배치가 시작되는 cross-item all-or-none bundle을 직접 표현하는 기능은 API에서 확인하지 못했다. 문서: https://github.com/VROOM-Project/vroom/blob/master/README.md ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md
- Timefold의 공개 vehicle-routing quickstart는 용량과 시간창을 hard constraint로 두고, 미배정 작업 최소화와 주행시간 최소화를 계층형 점수로 다룬다. 신규 방문 하나를 기존 경로에 삽입할 위치를 추천하는 기능도 있지만 Enterprise 기능이다. 문서: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md
- VROOM의 task priority와 Timefold의 vendor가 언급하는 fairness는 같은 개념이 아니다. 작업 우선순위는 그룹별 최소 서비스 수준을 보장하지 않는다. Timefold Field Service Routing 페이지는 fairness 지원을 주장하지만, 그 페이지에서 공정성 수식·보장·가중치 범위를 찾지 못했다. https://app.timefold.ai/models/field-service-routing/v1
- TAKT에서 필요한 핵심 추가 기능은 개별 품목의 점수를 합하는 것이 아니라 **조립 가능한 전체 묶음의 정지·지각 비용 변화를 평가하는 것**이다. 공정성은 공장별 수요 대비 정시 서비스 부족으로 정의하는 것이 가장 직접적이다. 이는 본 보고서의 설계 권고이지 산업 표준의 정의는 아니다.

### 0.3 조사 한계와 근거 등급

이 보고서는 Deep Research를 사용하지 않았다. 공개 GitHub 저장소 검색 및 원문 코드·API·라이선스 파일, 공개 표준 메타데이터와 공식 표준·벤더 URL을 중심으로 조사했다. 이 실행 환경에서 일반 검색엔진 결과 페이지와 일부 유료 표준 전문을 직접 열람할 수 없었으므로, 공식 표준의 조항별 전문이나 비공개 벤더 알고리즘을 읽었다고 주장하지 않는다. 직접 확인할 수 없는 내용은 not found로 표시한다.

근거 등급:

- **확립된 표준/법규**: 공식 표준·법령의 공개 서지 또는 공개 조항에 적힌 내용. 유료 표준의 세부 조항은 별도 표시한다.
- **공개 구현 사실**: 벤더/프로젝트의 README, API 명세, 공개 코드에 명시된 입력·제약·출력.
- **통상적 운영 패턴**: 제조사 또는 업계 단체가 설명한 JIT, Kanban, milk-run, EDI 등의 프로세스. 모든 OEM이 동일하게 운영한다는 뜻은 아니다.
- **벤더 주장**: 벤더가 제품 소개에서 주장한 기능·속도. 독립 실험으로 검증된 성능과 구분한다.
- **설계 권고**: TAKT에 맞춘 수식·시험 설계. 외부 산업 표준이나 발표된 보장으로 오인하지 않는다.
- **not found**: 공개적으로 확인 가능한 근거를 찾지 못했다는 뜻이다. 현장에 존재하지 않는다는 증명은 아니다.

---

## 1. (a) 운영적 정의: 무엇을 배정하고, 결정 시점에 무엇을 아는가

### 1.1 배정 대상은 단일 부품이 아니라 실행 가능한 운송 계획이다

현장 배차에서 의사결정 대상은 단순히 “트럭 v에 작업 j를 배정”하는 한 개의 이진 변수로 끝나지 않는다. 공개 VRP API들이 차량, 작업, shipment, 위치, 용량, 작업 시간, 차량 근무시간, 휴식, 기술 적합성, 시작·종료 위치를 별도 객체로 받는 이유도 실행 가능한 route가 여러 요소의 결합이기 때문이다. VROOM API의 입력 객체: https://github.com/VROOM-Project/vroom/blob/master/docs/API.md

TAKT에서는 하나의 후보 계획 a를 다음 요소의 묶음으로 정의하는 것이 적절하다.

- 사용할 트럭과 각 트럭의 출발 시각·현재 위치.
- 방문할 공급자·허브·공장과 방문 순서.
- 품목별 상차·하차 수량.
- 공급자 출하 가능 시각, 조립 공장 도착/하역 가능 시간창.
- 차량 용량, 품목 호환성, 적재 상태.
- 도크 점유 시간과 하역 시간.
- 운전·휴식 시계와 법규상 허용되는 운행.
- 기존에 약속한 작업, 이미 예약한 재고·도크·차량 시간.
- 필요한 경우, 서로 다른 트럭의 투어 여러 개를 함께 묶은 조립 완료 계획.

마지막 항목이 중요하다. 두 공급자에서 부품을 가져와야 하나의 조립 배치를 시작할 수 있다면, 운송 계획 a는 단일 truck tour가 아니라 두 개 이상의 tour를 함께 선택하는 joint plan일 수 있다. 각 트럭의 작업을 독립적으로 평가하면 조립에 필요한 상호보완성이 사라진다.

### 1.2 정보 경계: online decision은 현재 관측된 정보만 사용한다

결정 이벤트 시각을 t라 하자. 실제 배차를 다시 평가할 수 있는 이벤트는 작지 release, 트럭의 작업 완료/가용화, 납품 완료, 도크 가용성 변화, ETA 지연, 생산계획 변경, 신규 긴급 호출 등이다. 매 30초 틱마다 모든 트럭의 전체 경로를 무조건 다시 푸는 방식은 필수 조건이 아니다. 공개 구현은 신규 방문이 들어왔을 때 기존 계획에서 삽입 위치를 추천하거나, 새 요청을 포함한 전체 route를 다시 최적화하는 형태를 제공한다. Timefold 신규 방문 추천: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md ; VROOM의 신규 요청·변경 대응 설명: https://github.com/VROOM-Project/vroom/blob/master/README.md

결정 시점에 사용할 수 있는 정보는 다음과 같이 구분한다.

| 정보 | 결정 시점 사용 | 구체적 내용 |
|---|---|---|
| 현재 확정된 작지 | 가능 | release, due, 수량, 제품/BOM, 현재 완료량 |
| 현재 재고와 예약량 | 가능 | 공장·품목별 재고, 이미 다른 작지에 예약한 양 |
| 현재 생산 상태 | 가능 | 라인 가용 여부, 배치 시작 가능 시각, 계획 소비 |
| 현재 차량 상태 | 가능 | 위치, 적재, 목적지, 잔여 근무/운전/휴식, 기존 약속 |
| 공급자 출하 가능 정보 | 가능 | 확정 출하시간, 준비 완료, 수량 |
| 도크 정보 | 가능 | 예약, 처리용량, 시간창, 예상 하역시간 |
| 교통/ETA | 가능 | 결정 시점까지 받은 관측 및 고정된 예측 버전 |
| 이미 공지된 수요계획 | 조건부 가능 | 공개·확정된 forecast와 아직 실현되지 않은 random demand를 분리 |
| 시뮬레이터 내부 미래 난수 | 불가 | 아직 발생하지 않은 고장, 지연, 주문 release의 실제 시각 |
| 사후 최적 경로 | 불가 | 미래 실현값을 모두 아는 offline oracle의 결과 |

정보 집합을 F_t, 관측 상태를 S_t, 현재 실행 가능한 후보 집합을 A(S_t), 선택 계획을 a_t라 하면 다음을 만족해야 한다.

$$
a_t=\\pi(S_t),\\qquad a_t\\in A(S_t),\\qquad a_t\\text{는 }F_t\\text{-가측}.
$$

이는 이 보고서의 정보 경계 정의다. 미래 난수나 실제 미래 ETA를 후보 평가에 넣으면 online 정책이 아니라 사후 최적화가 된다.

### 1.3 조립 묶음의 운영 정의

공장 p의 작지 j에 필요한 품목 집합을 I_j, 품목 i의 배치당 필요량을 b_ij, 현재 사용 가능한 재고를 I_pi(t), 후보 운송계획 a가 시각 s까지 도착시킬 수량을 q_api(s)라 하자.

시각 s에 조립 배치 하나를 시작할 수 있는 완전성 조건은 다음과 같다.

$$
K_j(s,a)=
\\mathbf 1\\left[
\\forall i\\in I_j:
I_{p(j)i}(t)+q_{api}(s)-R_{pji}(s)\\ge b_{ij}
\\right].
$$

R_pji(s)는 시각 s까지 이미 다른 작지에 예약된 품목 i의 수량이다. 후보 a의 입고량을 중복 계산하지 않도록 재고에서 예약량을 차감해야 한다.

공유 재고 경쟁이 없고 여러 작지의 배치 유형이 고정된 단순 조건에서는 잠재 시작 배치 수를 다음과 같이 쓸 수 있다.

$$
M_j(I)=
\\min_{i\\in I_j}
\\left\\lfloor\\frac{I_{p(j)i}}{b_{ij}}\\right\\rfloor.
$$

운송 계획 a가 늘리는 시작 가능 배치 수는

$$
\\Delta M_j(a)=M_j(I+q_a)-M_j(I).
$$

이 수식은 BOM의 필요량에서 유도한 운영 정의이지, 표준 문서의 정식이다. 실제 모델에서는 due, 생산라인 점유, 배치 크기, 여러 작지 간 공유재고, 도착 시각과 생산 완료 시각을 포함해야 한다.

예를 들어 한 배치에 A 1개와 B 1개가 필요하고 둘 다 현재 0개라면 A만 도착하거나 B만 도착하는 경우 시작 가능 배치 수는 0이다. 두 부품이 모두 도착해야 1이 된다. 따라서 개별 부품의 가치를 단순 합산하는 방식은 결합 가치를 놓칠 수 있다.

### 1.4 공정성의 운영적 정의

공정성은 최소 두 가지 서로 다른 문제로 나눠야 한다.

1. **공장 서비스 공정성**: 규모와 수요가 다른 공장들 사이에서 due 주문의 정시 서비스와 정지 노출이 한쪽으로 쏠리지 않게 한다.
2. **운전자/운송사 공정성**: 운전시간, 업무시간, 계약 물량, 배정 빈도 등이 특정 기사나 운송사에 과도하게 몰리지 않게 한다.

두 목표는 동일하지 않다. 운송사별 동일 배정은 공장별 OTIF를 보장하지 않고, 공장별 OTIF를 맞춘다고 기사 근무시간이 공정해지는 것도 아니다. 이번 보고서에서는 TAKT의 비용 장부와 생산 정지에 직접 연결되는 **공장별 서비스 공정성**을 주 대상으로 삼는다.

공장 p의 평가 코호트 D_p를 사전에 고정한 due 주문 집합이라 하면

$$
OTIF_p=
\\frac{\\sum_{j\\in D_p}\\mathbf 1[C_j\\le d_j]}
{|D_p|}.
$$

C_j는 완료 시각, d_j는 due 시각이다. 분모가 0이면 NA로 처리한다. 사용자 시스템의 전체 OTIF와 공장별 OTIF의 분모 정의를 혼용하지 않는다. 이 식은 TAKT 평가를 위한 명시적 정의이며 ISO 22400-2가 이 식을 그대로 규정한다고 주장하지 않는다.

공정성 목표는 계약/SLA가 있으면 그 하한을 사용한다.

$$
OTIF_p\\ge\\tau_p.
$$

계약 목표가 없다면 훈련판 기준선에서 도출한 연구용 목표를 사전 등록할 수 있지만, 이를 실제 OEM 계약 기준이라고 부르면 안 된다. 공장별 목표 OTIF, 공급자별 공정성 할당량, OEM의 허용 서비스 격차 수치: **not found**.

---

## 2. 현장 운영 패턴과 표준: 실제로 관리하는 것은 무엇인가

### 2.1 JIT, Kanban, milk-run은 운송 알고리즘이 아니라 운영 체계다

Toyota의 공식 TPS 설명은 Just-in-Time과 Jidoka를 생산시스템의 핵심 원리로 설명한다. Just-in-Time은 필요한 것을 필요한 때에 필요한 양만큼 공급하는 방향의 생산·자재 흐름 원리다. Toyota 공식 설명: https://global.toyota/en/company/vision-and-philosophy/production-system/

이 원리에서 배차 시뮬레이터가 가져올 수 있는 것은 “무조건 빨리 보내기”가 아니라 생산 소비 시각과 보충 시각을 함께 보는 것이다. 너무 일찍 도착하면 재고·보관·도크 비용이 늘고, 너무 늦으면 생산 정지·지각 위험이 커진다. 단, Toyota 공식 TPS 설명은 TAKT와 같은 다공장 트럭 배차의 가격 알고리즘이나 정량적 최적 간격을 제공하지 않는다.

Milk-run은 한 차량이 정해진 경로에서 여러 공급자/수요처를 순회하는 물류 패턴으로 설명된다. Lean Enterprise Institute의 용어 설명: https://www.lean.org/lexicon-terms/milk-run/ . 이 패턴은 정기 회차, 다중 정차, 소량 집하·배송, 고정된 운행 리듬을 모델링할 때 유용하다. 하지만 실제 OEM의 milk-run 회차 간격, 평균 적재율, 공장별 도크 대기시간, 트럭별 빈차 비율을 공개된 표준 수치로 일반화할 근거는 찾지 못했다.

따라서 TAKT에서는 다음을 분리해야 한다.

- 반복 운행이 계약·생산 리듬에 묶인 milk-run 투어.
- 신규 긴급 작지에 반응하는 spot/exception dispatch.
- 기존 route에 새 정차지를 삽입하는 incremental re-optimization.
- 조립 완성에 필요한 여러 차량의 공동 계획.

모든 작업을 단일 최적화 호출에 넣을 수는 있지만, 계획 고정 정도와 변경 비용이 서로 다르다.

### 2.2 AIAG MMOG/LE: 자동차 자재관리·물류 프로세스 평가

AIAG는 MMOG/LE(Materials Management Operations Guideline / Logistics Evaluation)를 자동차 공급망의 자재관리 및 물류 프로세스 평가 프레임워크로 제공한다. 공식 안내: https://www.aiag.org/supply-chain-management/mmog-le

TAKT 관점에서 MMOG/LE가 유용한 이유는 알고리즘보다 운영 관리체계를 먼저 점검하게 해 주기 때문이다.

- 수요·납품 일정의 관리.
- 공급자 및 고객과의 자재정보 교환.
- 재고·생산·운송·수령 업무의 책임과 통제.
- 물류 성과를 측정하고 개선하는 프로세스.

다만 공개된 안내 페이지에서 실시간 트럭 배차의 목적함수, bid price, fairness index, competitive ratio, 공장별 OTIF 하한 공식은 찾지 못했다. MMOG/LE의 최신 세부 판본, 평가 질문 전체, 질문별 점수 임계값, 특정 OEM의 합격점: **not found**. 유료/회원 전용 자료의 내용을 읽었다고 가정하지 않는다.

### 2.3 ISO 22400-2: KPI 정의의 형식은 참고하되 OTIF 공식을 자동으로 대입하지 않는다

ISO 22400-2는 제조운영관리 KPI의 정의·설명 표준이다. 공식 표준 페이지: https://www.iso.org/standard/54497.html . 공개 서지 설명은 KPI의 formula, 관련 요소, time behaviour, unit/dimension, 사용자 그룹, 생산 방법론 등을 다룬다고 설명한다. 서지 메타데이터: https://github.com/relaton/relaton-data-iso/blob/v2/data/iso-22400-2-2014.yaml

TAKT에서 가져올 실무 원칙:

- KPI마다 이름만 저장하지 말고 분자, 분모, 단위, 집계 기간, 시간 경계, 데이터 출처를 명시한다.
- 공장별 OTIF, 전체 OTIF, 수량 가중 정시율, 정지 노출률을 서로 다른 KPI로 둔다.
- due 시각이 실행 종료 직전인 작지, 실행 종료 시 미완료인 작지, 분모가 0인 공장을 명시적으로 처리한다.
- 정지 비용과 지각 비용이 같은 경제적 손실을 중복 계상하는지 회계 정의를 검토한다.

ISO 22400-2가 TAKT의 work-order OTIF 분모를 “실행 기간 내 due 작지”로 정의한다거나, 미완료 주문의 지각비용을 어떻게 처리하라고 정한다는 근거는 찾지 못했다. 2014년 판본 및 2017년 amendment 이후의 2026년 현재 최신 상태: **not found**.

### 2.4 IEC 62264 / ISA-95: 계획·제조운영·제어 계층의 정보 경계를 잡는다

IEC 62264-1:2013은 제조운영관리 Level 3와 기업 Level 4 사이의 인터페이스 내용 및 관련 트랜잭션을 설명한다. 공식 표준 페이지: https://www.iso.org/standard/57308.html . IEC 62264-3:2016은 제조운영관리 활동 모델을 정의하며 기업의 Level 4 계획·물류 기능과 Level 2 공정 제어 기능 사이의 제조운영 활동을 다룬다. 공식 표준 페이지: https://www.iso.org/standard/67480.html ; 공개 서지 설명: https://github.com/relaton/relaton-data-iso/blob/v2/data/iec-62264-3-2016.yaml

TAKT에 대한 적용:

- ERP/계획 계층: 수요, 작지, due, 장기 생산계획, 공급자 일정.
- 제조운영 계층: 생산 dispatch, 재고·자재 상태, 작업 실행, 물류 상태.
- 제어/설비 계층: 설비·라인의 실제 상태와 인터록.

트럭 배차 솔버는 현재 재고·생산·도크 상태를 받아 의사결정을 내려야 하지만, 설비의 실시간 인터록을 임의로 우회해서는 안 된다. IEC 62264는 계층 간 정보 모델링의 기준으로 쓸 수 있지만, 특정 online routing heuristic이나 primal-dual 가격 갱신을 규정하는 표준은 아니다. 표준 전문의 세부 객체·속성·적합성 요구사항은 공개 범위에서 전부 확인하지 못했으며, 세부 조항: **not found**.

### 2.5 EDI와 EPCIS: 온라인 배차가 소비할 입력 이벤트

자동차 공급망에서 UN/EDIFACT 계열의 메시지는 계획과 실행 정보를 교환하는 데 사용된다.

| 메시지 | 의미 | 배차 시스템에 제공할 수 있는 정보 | 원문 |
|---|---|---|---|
| DELFOR | Delivery schedule message | 납품 일정·예상 수요 | https://service.unece.org/trade/untdid/d96a/trmd/delfor_c.htm |
| DELJIT | Delivery just-in-time message | JIT 호출·정확한 납품 요청 | https://service.unece.org/trade/untdid/d96a/trmd/deljit_c.htm |
| DESADV | Despatch advice message | 출하 통지·배송 내용 | https://service.unece.org/trade/untdid/d96a/trmd/desadv_c.htm |

위 URL은 UN/EDIFACT D.96A 메시지 설명이다. 실제 고객·공급자 간 적용 버전, 파트너별 subset, mandatory segment 및 VDA 매핑은 별도 구현 계약에 따른다. 현재 TAKT가 사용하는 EDI 버전이나 실제 메시지 mapping: **not found**.

GS1 EPCIS 2.0은 공급망에서 제품·물류 이벤트를 기록하고 공유하기 위한 이벤트 데이터 표준이다. 공식 표준 참조: https://ref.gs1.org/standards/epcis/2.0.0/ . 배차 시스템은 입고·출하·이동·위치·상태 변경 이벤트를 수신해 S_t를 갱신할 수 있다. EPCIS 자체가 어떤 트럭을 선택할지 계산하거나 fairness를 보장하는 것은 아니다.

실무적 결론은 분명하다. 계획·JIT 호출·출하 통지·실제 이벤트가 데이터 인터페이스를 통해 들어오고, 그 다음 배차 엔진이 실행 가능한 후보를 계산한다. 메시지 표준을 배차 알고리즘으로 오해하면 안 된다.

### 2.6 VDA, VDI, SEMI, ASTM, SAE의 관련성 판정

| 기관/문서군 | 이 문제와의 관계 | 이번 조사 결과 |
|---|---|---|
| VDA | 자동차 생산·물류·EDI 표준 및 권고를 찾을 가치가 높음 | VDA 4905/4913의 최신 공식 규격 전문·판본·세부 필드: **not found**. VDA 공식 포털: https://www.vda.de/en |
| VDI | 생산물류·물류 성과 측정·공장 내 물류 설계 관련 지침이 있을 수 있음 | 공장 간 온라인 트럭 배차의 primal-dual 또는 fairness 표준: **not found**. VDI 지침 포털: https://www.vdi.de/richtlinien |
| SEMI | 반도체 공장 내부의 장비·캐리어·웨이퍼 이동과 자동화에 중요 | 자동차 공급자-공장 간 도로 트럭 dispatch에 대한 직접 표준: **not found**. SEMI 표준 포털: https://www.semi.org/en/standards |
| ASTM | 운송·재료·시험 등 일부 인터페이스가 간접적으로 관련될 수 있음 | 조립 묶음 기반 온라인 트럭 배차/공정성 규칙: **not found**. 표준 포털: https://www.astm.org/standards.html |
| SAE | 차량·상용차·운전자·통신 관련 규격이 간접적으로 관련될 수 있음 | 자동차 부품 인바운드 배차의 bid-price 또는 fairness 표준: **not found**. 표준 포털: https://www.sae.org/standards |
| ISO/IEC | 제조운영 데이터, KPI, 계층 간 인터페이스, 도로교통 안전/운영 관련 관리체계 | 데이터·프로세스·KPI 기준은 유용하지만, 특정 배차 최적화 알고리즘은 찾지 못함 |

특히 SEMI의 fab 내부 캐리어/웨이퍼 제어와 공장 밖 도로 트럭 운송을 혼동하지 않는다. SEMI 표준은 반도체 제조설비와 material handling automation에 적합한 범위가 많지만, 이 보고서의 자동차 inbound truck fleet allocation을 직접 규정한다고 볼 근거는 찾지 못했다.

VDA 4905/4913은 자동차 EDI 현장에서 자주 언급되는 번호지만, 이번 공개 조사에서 최신 공식 원문·revision·파트너별 필드 정의를 확보하지 못했다. 따라서 VDA 번호와 UN/EDIFACT 메시지명을 무조건 1:1로 동일시하지 않는다. 실제 적용 시 OEM/공급자 계약의 공식 VDA/ODETTE 규격을 확인해야 한다.

---

## 3. (b) 표준·현장 도구가 사용하는 배차 방법

### 3.1 통상적 방법의 계층

현장 운영을 모델링할 때는 다음 네 계층을 구분하는 것이 현실적이다.

1. **계획·호출 계층**: 장기 납품 일정, JIT 호출, milk-run 회차, 공급자 출하 준비.
2. **route planning 계층**: 트럭, 적재량, 시간창, 방문 순서, 휴식, 도크와 운송비를 고려해 경로를 생성.
3. **실행 중 재계획 계층**: 지연·신규 작업·차량 가용화가 발생하면 기존 route에 삽입하거나 경로를 다시 계산.
4. **생산/조립 가치 계층**: 도착한 부품이 실제로 어떤 조립 배치를 시작하게 하는지 계산하고, 공장별 서비스 부족을 반영.

공개 VROOM과 Timefold 문서는 주로 2·3번을 구체적으로 보여준다. BOM 기반 조립 완료의 결합 가치와 공장별 서비스 fairness는 TAKT에서 별도로 구현해야 한다.

### 3.2 route feasibility: 용량, 시간창, pickup-delivery

VROOM API는 차량 용량을 여러 정수 차원의 배열로 표현할 수 있다. 예를 들어 개수, 중량, 부피를 각 차원으로 둘 수 있다. 각 route step에서 적재량이 해당 차량 용량을 넘으면 안 된다. VROOM API의 capacity restrictions: https://github.com/VROOM-Project/vroom/blob/master/docs/API.md

차량 v의 route 순서를 k=1,...,n이라 하고, 각 단계의 적재량을 L_vk, pickup을 P_vk, delivery를 D_vk, 차량 용량을 Q_v라 하면

$$
L_{v,k}=L_{v,k-1}+P_{v,k}-D_{v,k},
$$

$$
0\\le L_{v,k}\\le Q_v.
$$

다차원 용량이면 각 차원 m에 대해 같은 제약을 적용한다.

시간창은 API마다 의미가 다르므로 주의해야 한다.

- VROOM의 time window는 작업의 서비스 시작 시각이 허용 구간 안에 있어야 한다. 서비스 종료는 시간창 끝을 넘어갈 수 있다. 시간창 양 끝은 inclusive이며, API 시간 단위는 초, 거리 단위는 m이다. 출처: https://github.com/VROOM-Project/vroom/blob/master/docs/API.md
- Timefold의 공개 vehicle-routing quickstart는 작업이 max end time 이후에 끝나면 hard constraint 위반으로 처리한다. 출처: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/src/main/java/org/acme/vehiclerouting/solver/VehicleRoutePlanConstraintProvider.java

따라서 공장 도크가 17:00에 닫히고 하역에 30분이 걸리는 상황에서 “서비스 시작만 17:00 전이면 된다”와 “하역 완료가 17:00 전이어야 한다”는 서로 다른 모델이다. TAKT의 도크 의미에 맞게 선택해야 한다.

pickup-delivery shipment는 pickup과 delivery를 같은 route에서 수행하고 pickup이 먼저 오도록 모델링할 수 있다. VROOM은 shipment 객체를 제공한다. 이번 보고서는 앞선 일반 조사에서 이미 다룬 OR-Tools 구현과 벤치마크를 반복하지 않는다. VROOM API: https://github.com/VROOM-Project/vroom/blob/master/docs/API.md

### 3.3 공개 배차 엔진 VROOM의 실무적 특징

VROOM은 C++20으로 작성된 오픈소스 route optimization engine이며, README는 여러 routing problem을 빠르게 푼다고 설명한다. 저자들이 제시한 지원 문제 유형은 TSP, CVRP, VRPTW, MDHVRPTW, PDPTW다. 출처: https://github.com/VROOM-Project/vroom/blob/master/README.md

공개 API에서 확인되는 입력:

| 입력/제약 | VROOM 표현 | TAKT 적용 |
|---|---|---|
| 차량 | vehicles | 트럭 ID, 시작/종료, profile |
| 작업 | jobs | 공급자 pickup, 공장 delivery, 단일 방문 |
| pickup-delivery | shipments | 같은 route의 pickup과 delivery |
| 품목/적재 | delivery, pickup, amount, capacity 배열 | 품목 수, 중량, 부피 등 다차원 |
| 작업 시간 | service, setup | 상차·하차·방문 처리시간 |
| 시간창 | time_windows, vehicle time_window | 공급자 출하창, 도크창, 근무시간 |
| 적합성 | skills | 품목·차량·시설 호환성 |
| 작업 우선순위 | priority 0–100 | 긴급도/서비스 등급 |
| 기사 휴식 | breaks | 정해진 휴식창과 휴식시간 |
| 비용 | fixed, per_hour, per_task_hour, per_km | 차량 사용·주행·작업 비용 |
| 운행 한계 | max_tasks, max_travel_time, max_distance | 경로·업무 한계 |

출처: https://github.com/VROOM-Project/vroom/blob/master/docs/API.md

VROOM의 priority는 0~100의 작업별 우선순위 입력이다. 이것은 공장별 최소 OTIF나 max-min fairness를 보장하는 제약이 아니다. 한 공장에 높은 priority를 준다고 다른 공장의 최소 서비스 수준이 보장되는 것은 아니다.

VROOM은 plan mode도 제공한다. 이 모드에서는 예상 route를 입력으로 받고 입력된 제약을 soft constraint로 취급하여 시간 위반을 최소화하고 위반을 보고한다. 따라서 이 모드는 이미 실행 중인 경로의 ETA·위반 진단에 유용할 수 있지만, 법규·물리 제약을 hard로 유지해야 하는 실제 실행 승인에 그대로 사용하면 안 된다. 출처: https://github.com/VROOM-Project/vroom/blob/master/docs/API.md

VROOM README는 새 요청과 변화에 빠르게 반응하기 위한 용도를 설명하고, 최적화가 밀리초 단위라고 주장한다. 그러나 README에서 문제 크기, 하드웨어, 입력 밀도, 품질 대비 정확 최적값, worst-case latency를 확인하지 못했다. 따라서 “밀리초”는 벤더/프로젝트의 일반 성능 주장이지 TAKT의 30초 틱에서 보장되는 실행시간이 아니다. 출처: https://github.com/VROOM-Project/vroom/blob/master/README.md

#### VROOM이 직접 해결하지 않는 것

- 여러 부품이 모두 도착해야 조립 배치가 시작되는 all-or-none kit.
- 서로 다른 트럭 여러 대가 각기 다른 공급자에서 부품을 가져와야 완성되는 joint bundle.
- 공장별 OTIF 하한, 최대 서비스 격차, starvation debt.
- 정지비용과 미완료 작지의 누적 지각비용을 같은 반사실적 rollout으로 계산하는 TAKT 전용 장부.
- 차량·도크·재고의 예약이 공장 생산계획과 함께 변화하는 전체 네트워크의 물리 상태 전이.

위 항목을 API에서 직접 표현하는 기능은 찾지 못했다. 따라서 VROOM은 route feasibility와 후보 경로 생성의 기반으로 검토할 수 있지만, 전체 TAKT 정책을 그대로 대체하는 엔진으로 보기는 어렵다.

### 3.4 Timefold의 제약 점수와 기존 경로 삽입 추천

Timefold Solver는 Java/Kotlin 기반의 제약 최적화 솔버다. 공식 README는 Vehicle Routing, Employee Rostering, Maintenance Scheduling, Task Assignment 등의 계획 문제를 지원한다고 설명한다. Community Edition은 Apache-2.0, Enterprise Edition은 상용 라이선스가 필요한 비공개 제품이다. 출처: https://github.com/TimefoldAI/timefold-solver/blob/main/README.md

공개 Vehicle Routing quickstart의 제약은 다음과 같다.

| 제약 | 수준 | 공개 예제의 정의 |
|---|---|---|
| Vehicle capacity | Hard | 차량 route에 배정된 방문의 총 demand가 차량 용량을 넘지 않음 |
| Service finished after max end time | Hard | 작업 서비스가 최대 종료시각을 지나 끝나면 안 됨 |
| Maximize visits assigned | Medium | 가능한 많은 방문을 차량에 배정 |
| Minimize travel time | Soft | 전체 차량의 주행시간 최소화 |

출처: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md ; 제약 코드: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/src/main/java/org/acme/vehiclerouting/solver/VehicleRoutePlanConstraintProvider.java

이 구조는 현장 적용에 중요한 구분을 제공한다. 법규·용량·도크 완료시간은 hard로 두고, 가능한 작업 수와 주행시간은 medium/soft 목표로 둘 수 있다. 다만 점수 계층은 실무적으로 유용한 제약 모델링 방식이지 primal-dual 알고리즘이나 competitive guarantee가 아니다.

Timefold quickstart는 신규 방문 하나를 이미 존재하는 route plan 어디에 넣는 것이 좋은지 추천하는 endpoint를 제공한다. 후보 위치별 score difference를 반환하고, 미배정 상태를 남기는 선택도 가능하다. 추천 endpoint는 Enterprise 기능이며 Community Edition에서는 501 Not Implemented를 반환한다. 출처: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md ; endpoint 구현: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/src/main/java/org/acme/vehiclerouting/rest/VehicleRoutePlanRecommendationResource.java

이 기능은 실시간 dispatch의 “신규 작업 하나를 기존 계획에 삽입”하는 사례로 유용하다. 하지만 다중 트럭이 함께 수행해야 하는 조립 묶음을 한 번에 추천하는 기능이나, 여러 공장의 fairness 하한을 보장하는 공개 수식은 확인하지 못했다.

Timefold Field Service Routing 모델 페이지는 priorities, skills, fairness 등을 지원한다고 설명한다. 그러나 해당 페이지에서 fairness 정의, 그룹 분모, hard/soft 방식, 수학적 보장, 숫자 범위는 **not found**. 이 기능은 서비스 차량 배정의 벤더 참고 사례이지 자동차 부품 inbound에 대한 검증 결과는 아니다. 출처: https://app.timefold.ai/models/field-service-routing/v1

### 3.5 Primal-dual/bid-price를 실무에 넣는 방식

표준이나 공개 route API에서 bid-price가 직접 노출되는 사례는 찾지 못했다. 실무 구현은 LP relaxation 또는 별도 pricing model에서 자원별 shadow price를 계산하고, route 후보의 비용/가치에 반영하는 구조가 현실적이다.

후보 계획 a의 반사실적 비용 변화를

$$
\\Delta C_t(a)=C_{t:H}(\\text{do }a)-C_{t:H}(\\text{hold})
$$

로 정의한다. 같은 현재 상태와 같은 외생 입력 tape를 사용해야 한다. 후보 계획의 가치(비용 절감)는

$$
V_t(a)=-\\Delta C_t(a).
$$

r은 트럭-시간-위치 슬롯, 도크-시간 슬롯, 공급자 pickup 슬롯, 재고 예약 등 자원 유형이다. A_ra는 계획 a가 자원 r을 사용하는 양, λ_rt는 해당 자원의 희소성 가격이다. S_pa는 계획 a가 공장 p에 추가하는 비중복 정시 서비스 기여, θ_pt는 공장별 서비스 부족 가격이다.

$$
Score_t(a)=
V_t(a)
-\\sum_r\\lambda_{r,t}A_{r,a}
+\\sum_p\\theta_{p,t}S_{p,a}.
$$

각 항은 CU 단위로 환산한다. λ는 CU/자원 단위, θ는 CU/서비스 단위다. λ와 θ는 내부 후보 순위 계산에 사용하는 가격이며, 실제 비용 장부에 별도 비용으로 다시 더하면 안 된다.

planning relaxation의 예는 다음과 같다.

$$
\\max_{z_a\\in[0,1]}\\sum_a V_a z_a
$$

subject to

$$
\\sum_a A_{r,a}z_a\\le B_r,\\quad
\\sum_a S_{p,a}z_a\\ge L_p,\\quad
\\sum_{a\\in A_e}z_a\\le1.
$$

z_a는 후보 선택 변수, B_r는 자원 용량, L_p는 공장별 최소 서비스 기여다. λ_r는 자원 용량 제약의 dual price, θ_p는 서비스 하한 제약의 dual multiplier다. 실행에서는 route와 truck의 정수성 때문에 LP 결과를 그대로 dispatch하면 안 되며, 실제 후보의 정수 feasibility check가 필요하다.

Gurobi의 linear constraint attribute Pi는 선형 제약의 dual value를 제공하지만 convex continuous model에서 계산되는 값이다. 혼합정수 모델의 정수 해에 대한 dual price가 곧바로 제공되는 것은 아니다. 실무에서는 LP relaxation의 dual, 고정된 정수해 주변의 별도 pricing LP, 또는 rolling-horizon LP를 가격 근사로 사용할 수 있다. 이 값은 정수 route 문제의 최적 온라인 bid price라는 보장이 아니다. Gurobi 공식 문서: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html#pi

온라인 가격 업데이트를 직접 구현한다면 예를 들어

$$
\\lambda_{r,t+1}=
[\\lambda_{r,t}+\\eta_r(u_{r,t}-\\bar u_{r,t})]_+,
$$

$$
\\theta_{p,t+1}=
[\\theta_{p,t}+\\eta_p(g_{p,t}-s_{p,t})]_+.
$$

u_rt는 자원 r의 실제/예약 사용량, bar u_rt는 해당 기간의 목표 사용량, g_pt는 공장 p에 대해 그 시점까지 필요한 목표 서비스 기여, s_pt는 실제 기여다. 가격은 희소 자원 사용이 목표를 초과하면 오르고, 서비스 부족이 누적되면 해당 공장의 기여를 더 높게 평가한다.

이 업데이트 식은 TAKT에 맞춘 제안이다. 재사용 차량, 차량 위치, 상류-하류 의존성, 유한기간 장부, 정수 bundle을 포함한 모델에 대해 공개된 산업 표준의 보장이라고 주장하지 않는다.

### 3.6 fairness는 priority와 구분해서 구현한다

공장별 서비스 공정성을 적용하는 선택지는 두 가지다.

**Hard floor**: 실제 계약/SLA로 정당화되는 경우 공장 p의 정시율이 τ_p 이상이 되도록 제약한다.

$$
OTIF_p\\ge\\tau_p.
$$

**Soft service debt**: 계약상 하한이 없거나 실시간으로 완전 충족이 어려운 경우, 공장별 부족분을 누적해 후보 점수에 반영한다.

$$
D_p(t)=
[\\tau_pN_p(t)-O_p(t)]_+.
$$

N_p(t)는 공장 p의 평가 대상 due 주문 수, O_p(t)는 정시 완료 주문 수다. 작은 분모에 따른 변동이 크므로 최소 주문 수, 이동 집계창, NA 규칙을 함께 고정한다.

VROOM의 priority 0–100은 task priority이며, Timefold의 공개 quickstart는 visits assigned와 travel time을 점수로 다룬다. 이 둘을 공장별 fairness floor로 해석하면 안 된다. VROOM API: https://github.com/VROOM-Project/vroom/blob/master/docs/API.md ; Timefold constraints: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md

### 3.7 산업 현장 적용의 경쟁비·보장

이번에 확인한 공개 표준·벤더 자료에서 다음은 **not found**였다.

- 자동차 인바운드 truck dispatch에서 bundle complementarity와 공장별 fairness를 동시에 고려한 competitive ratio.
- VROOM의 모든 크기/입력에 대한 근사비 또는 worst-case 품질 보장.
- Timefold 공개 quickstart의 competitive ratio 또는 최적성 gap 보장.
- SAP/Blue Yonder/Oracle 계열 TMS의 공개 primal-dual 증명, bid-price 업데이트 식, 공장별 fairness 정리.
- 실제 OEM에서 동일한 목적함수와 평가기간으로 검증한 절감률/OTIF 개선의 일반화 가능한 수치.

VROOM의 “milliseconds”는 속도 주장이지 근사 최적성 보장이 아니다. Timefold의 hard/medium/soft score는 제약 우선순위를 나타내지 경쟁비를 나타내지 않는다. 앞선 Q136 일반 보고서의 이론적 정리는 각자의 가정 아래에서만 참고한다. 그 정리를 실무 TMS의 보장으로 옮겨 말하지 않는다.

---

## 4. (c) 공개된 수치와 TAKT로의 전이 조건

### 4.1 운전자 운행·휴식 법규: 실제 hard constraint

TAKT 내부 프로젝트 브리프는 EU driving-time/rest rule을 틱 단위로 모델링한다고 설명한다. 30초 틱을 시간으로 환산하면 다음과 같다.

| 프로젝트 내부 값 | 30초 틱 환산 | 시간 환산 | EU 규정과의 대응 |
|---|---:|---:|---|
| 연속 운전 540 ticks | 540 | 270분 = 4.5시간 | 4.5시간 운전 후 휴식 |
| 일일 운전 1,080 ticks | 1,080 | 540분 = 9시간 | 기본 일일 운전 한도 |
| 휴식 90 ticks | 90 | 45분 | 최소 휴식 |
| 일일 휴식 1,320 ticks | 1,320 | 660분 = 11시간 | 정규 일일 휴식 |

EU Regulation (EC) No 561/2006은 4.5시간 운전 후 45분 휴식, 일일 운전시간 기본 9시간(주 2회 10시간까지 연장), 주간 56시간, 연속 2주 90시간 등의 규칙을 둔다. daily rest의 기본 규칙도 포함한다. 공식 법령: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02006R0561-20240522

이 숫자는 비용을 줄이기 위해 가격으로 완화할 항목이 아니다. 법규와 차량의 물리적 운행 한계는 hard feasibility gate로 둬야 한다. 실제 차량 종류·총중량·운송 형태·예외 조항이 법 적용 범위에 들어가는지는 별도 확인해야 한다.

미국 Spartanburg 모티브 보드에 EU 규칙을 그대로 적용하면 안 된다. 미국 property-carrying commercial motor vehicle에 적용되는 FMCSA 49 CFR §395.3은 일반적으로 10시간 연속 off-duty 후 최대 11시간 운전, 14시간 on-duty window, 8시간 누적 운전 후 30분 break, 7/8일 기간의 60/70시간 제한을 규정한다. 적용 범위와 예외는 차량 및 운송 조건에 따라 확인해야 한다. 공식 규정: https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-395/section-395.3

일본 Mikawa 및 한국 Asan 보드의 실제 운전자 근로·운행 규칙을 이 보고서에서 검증하지 못했다. 일본·한국의 구체적인 적용 조항과 TAKT 틱 환산: **not found**. 따라서 보드별 관할 법규 profile을 분리하고, EU profile을 모든 지역에 공통 적용하지 않는 것을 권고한다.

### 4.2 공개 route API의 숫자

| 수치 | 공개 구현의 의미 | 산업 표준으로 오해하면 안 되는 점 | 출처 |
|---|---|---|---|
| VROOM priority 0–100 | 작업별 priority 입력 범위 | 공장별 fairness 범위나 SLA가 아님 | https://github.com/VROOM-Project/vroom/blob/master/docs/API.md |
| VROOM speed_factor (0, 5] | 차량 이동시간 scaling 입력 범위 | 실제 차량 속도·법정 제한의 산업 범위가 아님 | https://github.com/VROOM-Project/vroom/blob/master/docs/API.md |
| VROOM time unit seconds | API의 시간 입력/출력 단위 | TAKT 30초 tick과 자동 호환되는 것은 아님 | https://github.com/VROOM-Project/vroom/blob/master/docs/API.md |
| VROOM distance unit meters | API 거리 단위 | 내부 비용 단위 CU와 별도 환산 필요 | https://github.com/VROOM-Project/vroom/blob/master/docs/API.md |
| VROOM vehicle capacity | 다차원 정수 배열 | 차량별 실제 중량/부피/적재 한도는 차량 데이터 필요 | https://github.com/VROOM-Project/vroom/blob/master/docs/API.md |
| Timefold hard/medium/soft | 제약 우선순위 계층 | 숫자 경쟁비나 성능 범위가 아님 | https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md |

### 4.3 현장 수치 중 공개 근거를 찾지 못한 항목

| 현장 수치 | 결과 | 주의 |
|---|---|---|
| 자동차 OEM의 보편적 OTIF 목표 95%, 98%, 99% 등 | **not found** | 계약·공장·부품 중요도별 SLA를 확인해야 함 |
| OEM 공장 간 공정성 허용 격차 | **not found** | 공장별 목표를 임의로 동일하게 둘 근거 없음 |
| 자동차 milk-run의 보편적 회차 간격 | **not found** | 생산 takt, 거리, 공급자, 도크에 따라 다름 |
| 공급자 truck fill rate의 보편적 목표 범위 | **not found** | 수치로 고정하지 말 것 |
| 실무 truck utilization의 보편적 목표 범위 | **not found** | 적재율과 차량 시간 가동률을 구분 |
| TMS의 primal-dual/bid-price 계산주기 | **not found** | 공개 제품 소개는 내부 알고리즘을 공개하지 않음 |
| OEM 인바운드 배차의 fairness multiplier 범위 | **not found** | TAKT 훈련판에서만 튜닝 |
| 공장별 line-stop 비용의 실제 화폐 단위/범위 | **not found** | 내부 비용 계수의 출처 확인 필요 |
| 공개 vendor case study의 bundle-aware OTIF·정지비용 개선폭 | **not found** | 다른 목적함수의 ROI 숫자를 TAKT에 이전하지 말 것 |

### 4.4 공개 벤더 성능 숫자의 전이 조건

VROOM README는 밀리초 단위의 경로 최적화를 주장하지만, 해당 README에서 문제 규모, 하드웨어, 데이터 분포, 최적값 대비 gap을 찾지 못했다. 따라서 TAKT의 트럭 수·공장 수·작업 수에서 같은 실행시간을 보장하지 않는다. 출처: https://github.com/VROOM-Project/vroom/blob/master/README.md

Timefold quickstart는 신규 방문 추천 기능을 설명하지만, 공개 quickstart에서 추천 계산의 고정 wall-clock SLA나 자동차 물류의 처리량 숫자를 찾지 못했다. Enterprise 추천 기능과 공개 Community 기능도 구분해야 한다. 출처: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md

---

## 5. (d) 공개 데이터, 벤치마크, 오픈소스 구현과 이용 조건

### 5.1 공개 데이터와 벤치마크

| 자료 | 문제/데이터 | 공개 접근 | 이용 조건 | TAKT로의 전이 한계 |
|---|---|---|---|---|
| Li & Lim PDPTW benchmark | pickup-and-delivery with time windows | 문서 및 benchmark 정보: https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/documentation/ | 데이터 재배포·상업적 이용 라이선스: **not found** | 정적 pickup/delivery와 시간창 검증에 유용하나, BOM 기반 조립 완료·생산 정지·다중 공장 비용 장부 없음 |
| VROOM 내부 기능 테스트 | 논문 벤치마크, custom random instances, real-life instances | 테스트 범주 설명: https://github.com/VROOM-Project/vroom/blob/master/README.md | 각 실제 데이터셋의 공개 여부·라이선스: **not found** | 실제 데이터로 테스트한다는 사실은 공개되어도 원자료를 내려받아 재현할 수 있다는 뜻은 아님 |
| VROOM demo | route optimization API/데모 | https://map.vroom-project.org/ ; https://github.com/VROOM-Project/vroom/wiki/Demo-server | 데모 사용 조건은 서비스 페이지 확인 필요 | route feasibility와 입력 스키마를 빠르게 확인; TAKT의 조립·회계 데이터 아님 |
| Timefold vehicle-routing quickstart | 차량·방문·용량·시간창의 샘플 모델 | https://github.com/TimefoldAI/timefold-quickstarts/tree/stable/use-cases/vehicle-routing | solver Community Edition은 Apache-2.0; Enterprise 기능은 상용 라이선스 | 신규 방문 삽입과 제약 점수 구조 참고; OEM 데이터셋은 아님 |
| TAKT와 동일한 OEM 주문·BOM·도크·트럭 위치·정지/지각 원장 | 산업 실데이터 | **not found** | **not found** | 내부 시뮬레이터 및 승인된 OEM 데이터 없이는 산업 실증 불가 |

Li & Lim benchmark는 pickup-delivery/time-window routing의 하위 문제 검증용으로 쓸 수 있다. 그러나 데이터의 명시적 재배포·상업적 사용 라이선스를 확인하지 못했으므로, 제품에 benchmark 원자료를 포함하거나 상업적으로 재배포하지 않는다. 데이터셋 이용 조건: **not found**.

VROOM README는 기능 테스트가 학술 벤치마크, 자체 생성 random instance, real-life instance를 사용한다고 설명한다. 그러나 해당 README만으로 모든 real-life dataset의 다운로드 경로·라이선스·실험 로그가 공개되었다고 볼 수 없다. 출처: https://github.com/VROOM-Project/vroom/blob/master/README.md

### 5.2 공개 구현과 라이선스

| 구현 | 기능 | 라이선스/접근 | 적합한 역할 | 부족한 점 |
|---|---|---|---|---|
| VROOM | VRP, CVRP, VRPTW, multi-depot heterogeneous VRPTW, PDPTW; 다차원 용량·시간창·기술·priority·break | BSD 2-Clause; https://github.com/VROOM-Project/vroom/blob/master/LICENSE | route 후보 생성, 기존 계획의 재계산, ETA/시간창 검증 | 다중 트럭 조립 bundle, plant-level fairness, TAKT 비용 장부는 별도 |
| Timefold Solver Community Edition | 제약 기반 최적화, route planning, hard/medium/soft score | Apache-2.0; https://github.com/TimefoldAI/timefold-solver/blob/main/README.md | 복잡한 제약 모델, 점수 분해, route assignment | 공개 quickstart의 추천 endpoint는 Enterprise 기능; fairness의 상세 수식은 공개 페이지에서 not found |
| Timefold Solver Enterprise | Community 기능 외 상용 기능 | 상용 라이선스 필요; https://github.com/TimefoldAI/timefold-solver/blob/main/README.md | 신규 작업의 추천 삽입 기능 검토 | 가격·계약·실제 성능은 별도 확인; TAKT의 전체 조립/원장 모델 검증 아님 |

VROOM의 공개 citation 정보는 다음과 같다.

Coupey, Julien; Nicod, Jean-Marc; Varnier, Christophe (2024), *Vroom v1.14, Vehicle Routing Open-source Optimization Machine*, manual, Verso, Besançon.  
URL: https://github.com/VROOM-Project/vroom/blob/master/README.md

VROOM Premium API는 추가 지원 및 개선된 이동시간 데이터 제공을 제품 소개에서 설명한다. API 서비스와 자체 호스팅 오픈소스 엔진의 비용·운영 조건은 구분해야 한다. https://verso-optim.com/api/

### 5.3 상용 TMS 벤더 문서에서 확인할 항목

대표적인 상용 TMS 제품 페이지:

- SAP Transportation Management: https://www.sap.com/products/scm/transportation-logistics/transportation-management.html
- Blue Yonder Transportation Management: https://blueyonder.com/solutions/transportation-management
- Oracle Transportation Management: https://www.oracle.com/scm/logistics/transportation-management/

이 제품 페이지들은 상용 TMS를 검토할 때의 진입점이다. 공개 제품 소개만으로 내부 최적화 알고리즘이 primal-dual인지, bid-price를 계산하는지, 어떤 fairness 지표를 쓰는지, bundle complementarity를 어떻게 처리하는지 확인할 수 없다. 해당 벤더들의 알고리즘 수식, dual-price API, 경쟁비, 자동차 inbound BOM 완성 사례의 상세 수치: **not found**.

상용 TMS 도입 검토에서는 제품 설명의 “optimization”, “AI”, “real-time” 표현만으로 판단하지 말고 다음을 RFP/PoC에서 확인해야 한다.

1. 계획 고정 구간과 실시간 변경 허용 범위.
2. 차량·도크·공급자·공장별 시간창과 법규 hard constraint.
3. shipment와 다중 트럭 공동 bundle 표현.
4. 작업 우선순위와 공장별 fairness의 구분.
5. route 삽입 추천의 wall-clock latency 및 fallback.
6. 비용 목적함수의 구성요소와 각 요소의 단위.
7. LP dual 또는 bid-price를 외부로 제공하는지.
8. 후보 미배정, 부분 계획, 불가능한 fairness target을 어떻게 보고하는지.
9. 실제 OEM data로 검증한 성능 수치의 분모·기간·비교 기준.
10. 데이터·API·모델·사용 로그의 소유권과 재사용 권리.

공개 벤더 자료에서 위 항목을 모두 만족하는 단일 제품: **not found**.

---

## 6. (e) TAKT 재현 시험 설계

### 6.1 시험 질문과 가설

시험 질문은 “primal-dual을 도입하면 좋아지는가?”처럼 넓게 잡지 않는다. 세 단계로 나눈다.

- H1: 개별 부품 점수 대신 조립 완성 묶음의 do-vs-hold 비용 차이를 평가하면 현재 정책이 놓치는 생산 시작 가능성을 더 잘 포착하는가?
- H2: 자원별 희소성 가격 λ를 추가하면 동일한 조립 가치 평가에서 truck-time, dock-time, supplier slot의 사용이 더 효율적으로 바뀌는가?
- H3: 공장별 서비스 부족 가격 θ 또는 hard service floor를 추가하면 한 공장의 서비스 개선이 다른 공장의 장기 기아로 이어지는 것을 줄이는가?

각 단계는 독립적으로 비교한다. H1이 실패했는데 H2/H3를 추가해 전체 점수만 좋아졌다고 주장하면 안 된다.

### 6.2 Baseline과 비교 팔

**Baseline A0**는 현재 활성화된 tour-bundle rule과 replenishment ranking을 그대로 사용한다. 현재 운영 설정의 빈 복귀/머무름, 트럭 수, 비용률, 후보 생성, 운전자 법규를 바꾸지 않는다.

| 팔 | 정책 | 무엇을 검증하는가 |
|---|---|---|
| A0 | 현재 tour bundle + replenishment ranking | 봉인 기준선 |
| A1 | A0의 후보 생성·실행 제약을 유지하고, 조립 완성 묶음의 do-vs-hold 비용 차이로 후보를 순위화 | bundle-aware value의 단독 효과 |
| A2 | A1 + truck-time/dock-time/supplier-slot의 LP 기반 bid-price | 자원 희소성 가격의 추가 효과 |
| A3 | A2 + 공장별 서비스 부족 θ 또는 사전 합의된 OTIF hard floor | 공장 서비스 공정성의 추가 효과 |
| A4 | A3 + 차량 위치·미래 재사용 가치 | 차량 순환/위치 가치의 추가 효과 |
| O-small | 작은 결정론적 네트워크의 exact enumeration 또는 정수 최적화 | 모델과 후보 점수의 검증용 oracle |

VROOM은 A1~A4에서 route feasibility 후보를 만드는 구현 후보로 사용할 수 있다. 다만 VROOM 자체가 bundle-aware objective와 fairness를 해결한다고 가정하지 않는다. VROOM API: https://github.com/VROOM-Project/vroom/blob/master/docs/API.md

### 6.3 held-out case

기존 보드 중 어느 하나를 held-out으로 부르기 전에 해당 보드의 과거 튜닝·시드 사용 이력을 확인해야 한다. 이미 파라미터를 조정한 판은 엄밀한 hold-out이 아니다.

권고하는 최종 held-out은 다음과 같다.

- 기존 보드의 하나를 복제하되 공급자-공장 연결, BOM 조합, 운송시간 행렬, 도크 수용량, 차량 시작 위치를 바꾼 새로운 topology variant를 만든다.
- 훈련·검증에 사용하지 않은 시드와 외생 입력 tape를 봉인한다.
- 후보 bundle 크기와 부족 부품 수를 훈련판과 다르게 구성한다.
- 현장 법규는 해당 지역의 정확한 운전자 프로필을 사용한다. 미국 모티브 보드에 EU 규칙을 그대로 복사하지 않는다.
- held-out 결과를 본 뒤 fairness target, λ, θ, 후보 생성 규칙을 수정하지 않는다.

새로운 topology variant를 만들 수 없다면 기존 판 중 과거 정책 튜닝에 사용하지 않은 판을 선택하고, 그 이력을 기록한다. 미사용 판을 확인하지 않고 특정 OEM 모티브 판을 held-out이라고 단정하는 것은 금지한다.

### 6.4 결정론적 unit test

모든 수치는 시험 설계용 예시이며 실제 OEM 관측값이 아니다.

| ID | 초기 상태/사건 | 기대 결과 | 실패 시 의미 |
|---|---|---|---|
| U1 | 한 배치에 A 1개+B 1개 필요, A/B 재고 0, 각 단독 후보와 joint bundle 후보 제공 | A 단독·B 단독은 배치 시작 0, 공동 도착은 배치 시작 1 | 상호보완성 누락 |
| U2 | 작지 두 개가 동일한 A 재고 1개를 필요 | A를 두 작지에 중복 예약하지 않음 | 재고/가치 이중계상 |
| U3 | 상류 부품 공장에 먼저 입고된 뒤 생산·운송을 거쳐 조립 공장에 도착해야 함 | 상류 입고 즉시 조립 공장 재고가 증가하지 않음 | 인과 순서 오류 |
| U4 | 트럭 한 대가 겹치는 시간에 두 투어를 수행할 수 없음 | 두 계획을 동시에 승인하지 않음 | 차량 시간 중복 |
| U5 | 도크 용량 1, 같은 시간에 하역 2건 | 하나만 승인하거나 시간 재배치 | 도크 용량 오류 |
| U6 | 한 작업의 서비스 시작은 시간창 안이지만 종료는 도크 마감 이후 | TAKT의 도크 의미에 맞게 hard 위반 판정 | 시간창 의미 불일치 |
| U7 | 한 공장만 서비스 목표 미달, 다른 조건 동일 | fairness θ가 부족 공장의 서비스 기여를 더 높게 평가 | fairness 부호 오류 |
| U8 | 미래 외생 난수만 바꾸고 현재까지 관측된 상태는 동일 | 현재 행동이 동일 | 미래 정보 누출 |
| U9 | fairness target이 물리적으로 달성 불가능 | 불법 운행·중복 예약 없이 불가능 원인 보고 | fairness가 hard feasibility를 우회 |
| U10 | 동일 조립 주문을 해결하는 두 후보를 동시 선택 | joint plan 평가에서 중복 절감 제거 | 비용 절감 중복 |
| U11 | 계측 로그만 추가하고 정책·난수·물리 이벤트는 유지 | baseline의 event/ledger 결과 hash 동일 | 계측이 실행을 바꿈 |

### 6.5 비용 및 서비스 평가

TAKT의 비용 장부를 동일하게 유지하되, 실행 종료 시 미완료 due 작지가 close-only 지각 장부에서 0으로 남는 문제가 있는지 별도로 확인한다. 본 시험의 주 비용은 기존 장부와 누적 지각 노출을 병렬로 계산한다. 기존 장부의 수정은 배차 정책 변경과 분리해 승인한다.

정지 비용:

$$
C_{idle}=\\sum_{t=0}^{H-1}\\sum_p c_p^{idle}B_p(t).
$$

close-only 지각 비용:

$$
C_{late,closed}=\\sum_{j:C_j\\le H}u_jq_j[C_j-d_j]_+.
$$

종료 시점까지 누적된 지각 노출을 보조적으로 계산한다.

$$
C_{late,accrued}(H)=
\\sum_{j:r_j\\le H}
u_jq_j[\\min(C_j,H)-d_j]_+.
$$

여기서 u_j는 CU/(제품·tick), q_j는 제품 수량, C_j는 완료 tick, d_j는 due tick이다. 미완료 작지는 종료시각 H까지의 지각 노출을 반영한다. 이 식은 미래 완료 시각을 예측하는 값이 아니라 실행 종료까지 발생한 지각 노출이다.

평가 지표:

| 지표 | 정의 |
|---|---|
| 전체 비용 | 기존 비용 장부 전체 항목의 합 |
| 누적 지각 노출 | 종료시점 미완료 due 작지의 누적 지각을 포함한 보조 장부 |
| 전체 OTIF | 기존 분모 정의에 따른 전체 정시율 |
| 공장별 OTIF | 각 공장 due 코호트의 정시율 |
| 공정성 | 최소 공장별 OTIF, 서비스 부족 합, 최대 대기시간, p95 대기시간 |
| 생산 영향 | 정지 틱, 시작된 배치 수, 부족 부품별 정지 원인 |
| 차량 영향 | 적재/빈차 시간, 총 주행, 도크 대기, 위치별 가용 차량 |
| 실행 안정성 | 신규 법규·물리 위반, 신규 blocked work orders |
| 계산 성능 | 후보 수, p50/p95/p99/max wall-clock, timeout, fallback 비율 |

### 6.6 paired seed와 동일 계산 예산

각 arm은 같은 초기 상태와 같은 외생 난수 tape를 사용한다. seed 정수만 동일하게 주는 것으로 충분하지 않을 수 있으므로, 수요 release·교통·고장 등 외생 난수는 entity/event ID와 시각으로 keying하거나 외생 tape를 사전에 생성한다. 정책별 후보 탐색 및 tie-break 난수는 외생 난수와 분리한다.

두 정책의 계산 예산도 같게 한다. A1이 긴 rollout을 무제한 수행하고 A0가 즉시 점수만 계산하면 공정한 비교가 아니다. 예산 내 결과가 없으면 사전 지정한 safe fallback을 실행하고, fallback 비율을 별도 지표로 공개한다.

실시간 허용 wall-clock budget, 후보 최대 수, 재계산 cadence, route lock horizon: **not found**. 실제 운영 환경에서 측정해 시험 전에 동결해야 한다.

### 6.7 기존 판정 계약을 우선하고, 임계값을 사후 조정하지 않는다

프로젝트 내부 브리프에는 상대 비용 bound, OTIF margin, 신규 법규 위반 없음, 신규 blocked work orders 없음 등의 판정 계약이 있다고 되어 있다. 구체적인 수치 bound는 이 보고서에서 확인하지 못했다. 사용자 제공 전제의 판정 계약을 우선하며 새 숫자를 임의로 대체하지 않는다.

주 비교는 A1 대 A0, A2 대 A1, A3 대 A2로 순차 진행한다. 주 지표와 신뢰구간은 seed pair 단위로 계산한다. seed별 상대 비용 차이는 기준 비용이 양수일 때

$$
d_s^C=
\\frac{C_s^{arm}-C_s^{A0}}{C_s^{A0}}.
$$

정시율 차이는 percentage point로 보고한다.

$$
d_s^O=100(OTIF_s^{arm}-OTIF_s^{A0}).
$$

공장별 fairness는 전체 평균에 묻히지 않도록 min OTIF와 서비스 부족 합을 별도 표시한다. 한 공장의 OTIF 개선이 다른 공장의 큰 악화로 발생한 경우 전체 OTIF만으로 통과시키지 않는다.

### 6.8 이 방법을 무효화하거나 채택하지 않을 결과

다음 결과 중 하나라도 발생하면 해당 기능의 채택을 중단하거나 보류한다.

1. U1에서 공동 bundle의 배치 시작 가능량이 단독 부품 점수와 동일하게 계산된다. bundle-aware value 구현을 기각한다.
2. U2/U10에서 재고·정지 절감·서비스 기여가 중복 계산된다. 후보 평가기를 기각한다.
3. U3/U4/U5/U6에서 물리적 인과, 트럭 시간, 도크 용량, 완료시간 의미가 잘못 계산된다. route feasibility 계층을 기각한다.
4. U8에서 미래 난수 변경만으로 현재 행동이 바뀐다. 실험 전체를 무효 처리한다.
5. A1이 A0 대비 조립 시작 가능량·정지 노출·누적 지각 노출을 개선하지 못한다. bundle-aware value의 실무 가치를 재검토한다.
6. A2가 A1보다 나아지지 않거나 λ가 작은 상태 변화에도 불안정하게 발산한다. dual price 계층을 제거하거나 재설계한다.
7. A3가 A2보다 공장별 최소 OTIF/서비스 부족을 개선하지 못하거나, 특정 공장에 과도한 서비스 희생을 유발한다. fairness 계층을 기각 또는 보류한다.
8. held-out topology에서 비용·OTIF·fairness가 판정 계약을 통과하지 못한다. 일반화 주장을 기각한다.
9. 신규 법규 위반, 음수 재고, 중복 차량·도크 예약, 신규 blocked work order가 발생한다. 배포를 금지한다.
10. 계산 예산을 넘겨 fallback이 대부분의 결정을 대신한다. real-time 적용 주장을 기각한다.
11. 기존 close-only 지각 비용만 좋아지고 누적 지각 노출은 나빠진다. 종료 회계 결함을 이용한 개선으로 보고 채택하지 않는다.

---

## 7. TAKT에 대한 최종 권고

### 7.1 권고 아키텍처

**1단계 — 운영 데이터와 KPI 계약**

- ISO 22400-2의 KPI 정의 방식에 맞춰 분자·분모·단위·집계기간·시간 경계·데이터 출처를 문서화한다.
- IEC 62264 관점에서 계획, 제조운영, 제어의 정보 경계를 분리한다.
- DELFOR/DELJIT/DESADV 또는 해당 OEM이 사용하는 VDA/ODETTE subset을 통해 계획·호출·출하 이벤트를 수집한다.
- 공급망 이벤트와 실제 재고·도크 상태의 timestamp와 version을 기록한다.

근거: https://www.iso.org/standard/54497.html ; https://www.iso.org/standard/57308.html ; https://www.iso.org/standard/67480.html ; https://service.unece.org/trade/untdid/d96a/trmd/delfor_c.htm ; https://service.unece.org/trade/untdid/d96a/trmd/deljit_c.htm ; https://service.unece.org/trade/untdid/d96a/trmd/desadv_c.htm

**2단계 — 기존 route generator 유지**

- VROOM 같은 공개 route engine을 후보 생성과 feasibility 검증의 기반으로 평가한다.
- 기존 tour bundle 생성기와 비교해 route 후보 누락·시간창 의미·법규를 검증한다.
- plan mode처럼 제약을 soft로 바꾸는 기능은 ETA/진단에 한정하고 실제 dispatch 승인은 hard feasibility를 별도로 통과시킨다.

근거: https://github.com/VROOM-Project/vroom/blob/master/README.md ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md

**3단계 — 조립 완성 묶음 평가기**

- BOM을 기준으로 어떤 부품 조합이 실제 배치 시작을 가능하게 하는지 계산한다.
- 단일 truck tour와 다중 truck joint bundle을 모두 후보로 생성할 수 있게 한다.
- 동일 작지·동일 생산 정지 구간의 비용 절감을 중복 계상하지 않는다.
- do-vs-hold 비용 차이는 같은 현재 상태·외생 tape에서 비교한다.

근거: TAKT의 사용자 제공 운영 정의 및 Toyota JIT 원리: https://global.toyota/en/company/vision-and-philosophy/production-system/

**4단계 — 희소성 가격과 공장별 서비스 부족**

- λ는 truck-time-space, dock-time, supplier slot 등 자원별로 분리한다.
- 하나의 평균 truck-tick 가격을 모든 상황에 적용하지 않는다.
- θ는 공장별 서비스 부족에 대응하도록 정의한다.
- 계약상 hard service floor와 연구용 soft fairness debt를 구분한다.
- LP dual은 가격 근사로 사용하고 정수 route의 실행 가능성을 재검증한다.

근거: Gurobi dual attribute 설명: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html#pi ; Timefold의 hard/medium/soft 제약 예: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/src/main/java/org/acme/vehiclerouting/solver/VehicleRoutePlanConstraintProvider.java

**5단계 — 이벤트 기반 재계획과 safe fallback**

- 신규 작지, 차량 가용화, 지연, 도크 변경, 생산 정지 위험 등에서만 재계획을 호출한다.
- 현재 실행 중인 작업과 가까운 시간의 약속은 고정하거나 변경 비용을 둔다.
- 계산 예산 내에 안전한 결과가 없으면 기준 정책으로 fallback한다.
- 실행 승인 전에 차량·도크·재고 예약을 원자적으로 갱신한다.

근거: VROOM의 변경/신규 요청 대응 설명: https://github.com/VROOM-Project/vroom/blob/master/README.md ; Timefold의 신규 방문 삽입 추천: https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md

### 7.2 최종 판단

현장 관점에서 primal-dual/bid-price를 도입하는 것은 가능하지만, 이를 “자동차 업계 표준 배차 알고리즘”이라고 부를 근거는 없다. 공개 현장 도구는 route feasibility, 용량, 시간창, pickup-delivery, 우선순위, 경로 재계산, 제약 점수 등을 제공한다. 조립 BOM 완성, 생산 정지·지각 비용, 공장별 서비스 공정성은 별도의 도메인 계층으로 모델링해야 한다.

TAKT의 가장 합리적인 순서는 다음이다.

1. 먼저 조립 완성 묶음의 비용 가치가 올바른지 검증한다.
2. 그 다음 자원별 dual price를 추가해 A1 대비 개선 여부를 본다.
3. 마지막으로 공장별 service debt/fairness를 추가한다.
4. 실제 hold-out에서 기존 판정 계약과 법규·물리 제약을 통과하지 못하면 채택하지 않는다.

복잡한 primal-dual 알고리즘 자체가 목적이 아니다. 조립 묶음이 실제로 정지를 줄이고, 희소성 가격이 그 개선을 더 잘 배분하며, 공정성 보정이 공장 간 서비스 쏠림을 줄이는지를 차례로 증명해야 한다.

---

## 8. 결론 요약: 이 관점이 TAKT에 바꾸는 것

| 이 관점이 TAKT에 바꾸는 것 | 권고 | 근거 URL |
|---|---|---|
| KPI 계약 | OTIF·정지율·서비스 부족마다 분자/분모/단위/시간창을 고정 | https://www.iso.org/standard/54497.html |
| 생산운영 인터페이스 | 계획·제조운영·제어 상태를 구분하고 dispatch 입력을 표준화 | https://www.iso.org/standard/57308.html ; https://www.iso.org/standard/67480.html |
| 자재관리 프로세스 | MMOG/LE를 알고리즘이 아닌 자동차 자재관리 프로세스 평가 기준으로 활용 | https://www.aiag.org/supply-chain-management/mmog-le |
| JIT·milk-run | 반복 회차와 긴급 재배차를 분리하고 생산 소비 시각과 도착 시각을 함께 평가 | https://global.toyota/en/company/vision-and-philosophy/production-system/ ; https://www.lean.org/lexicon-terms/milk-run/ |
| EDI/이벤트 | 납품 일정·JIT 호출·출하 통지·실제 이벤트를 구분 | https://service.unece.org/trade/untdid/d96a/trmd/delfor_c.htm ; https://service.unece.org/trade/untdid/d96a/trmd/deljit_c.htm ; https://service.unece.org/trade/untdid/d96a/trmd/desadv_c.htm ; https://ref.gs1.org/standards/epcis/2.0.0/ |
| route engine | VROOM을 route 후보·용량·시간창·pickup-delivery 검증에 검토하되 bundle/fairness는 별도 | https://github.com/VROOM-Project/vroom/blob/master/README.md ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md |
| 기존 route 삽입 | Timefold 추천 기능을 온라인 작업 삽입의 참고 구현으로 검토하되 Enterprise 조건을 분리 | https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md |
| dual price | LP relaxation의 dual을 자원별 가격 근사로 사용하고 정수 route의 실행 가능성을 재검증 | https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html#pi |
| 공정성 | task priority와 공장별 최소 서비스/서비스 부족 debt를 구분 | https://app.timefold.ai/models/field-service-routing/v1 |
| 운전자 법규 | EU·미국·기타 지역의 운행/휴식 profile을 분리하고 hard constraint로 유지 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02006R0561-20240522 ; https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-395/section-395.3 |
| 벤치마크 | Li & Lim PDPTW로 route subproblem을 검증하되 산업 BOM/원장 데이터로 오인하지 않음 | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/documentation/ |
| 채택 기준 | A0→A1→A2→A3 순서로 paired seed와 held-out topology에서 단계별 반증 시험 | 위 VROOM·Timefold 문서 및 내부 판정 계약 |

---

## 9. 주요 참고자료

### 표준·법규·산업 단체

- International Organization for Standardization (2014), ISO 22400-2, *Automation systems and integration — Key performance indicators (KPIs) for manufacturing operations management — Part 2: Definitions and descriptions*. https://www.iso.org/standard/54497.html
- International Electrotechnical Commission (2013), IEC 62264-1, *Enterprise-control system integration — Part 1: Models and terminology*. https://www.iso.org/standard/57308.html
- International Electrotechnical Commission (2016), IEC 62264-3, *Enterprise-control system integration — Part 3: Activity models of manufacturing operations management*. https://www.iso.org/standard/67480.html
- AIAG, *Materials Management Operations Guideline / Logistics Evaluation (MMOG/LE)*. https://www.aiag.org/supply-chain-management/mmog-le
- Toyota Motor Corporation, *Toyota Production System*. https://global.toyota/en/company/vision-and-philosophy/production-system/
- Lean Enterprise Institute, *Milk Run*. https://www.lean.org/lexicon-terms/milk-run/
- UNECE UN/EDIFACT D.96A, DELFOR. https://service.unece.org/trade/untdid/d96a/trmd/delfor_c.htm
- UNECE UN/EDIFACT D.96A, DELJIT. https://service.unece.org/trade/untdid/d96a/trmd/deljit_c.htm
- UNECE UN/EDIFACT D.96A, DESADV. https://service.unece.org/trade/untdid/d96a/trmd/desadv_c.htm
- GS1, EPCIS and Core Business Vocabulary 2.0. https://ref.gs1.org/standards/epcis/2.0.0/
- European Union, Regulation (EC) No 561/2006, consolidated text. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02006R0561-20240522
- United States, 49 CFR §395.3, Driving of commercial motor vehicles. https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-395/section-395.3
- SEMI Standards. https://www.semi.org/en/standards
- VDA. https://www.vda.de/en
- VDI Guidelines. https://www.vdi.de/richtlinien
- ASTM Standards. https://www.astm.org/standards.html
- SAE Standards. https://www.sae.org/standards

### 공개 벤더·구현 자료

- VROOM Project, README and project description. https://github.com/VROOM-Project/vroom/blob/master/README.md
- VROOM Project, API documentation. https://github.com/VROOM-Project/vroom/blob/master/docs/API.md
- VROOM Project, BSD 2-Clause license. https://github.com/VROOM-Project/vroom/blob/master/LICENSE
- Coupey, Julien; Nicod, Jean-Marc; Varnier, Christophe (2024), *Vroom v1.14, Vehicle Routing Open-source Optimization Machine*, manual, Verso. https://github.com/VROOM-Project/vroom/blob/master/README.md
- TimefoldAI, Timefold Solver README and licensing description. https://github.com/TimefoldAI/timefold-solver/blob/main/README.md
- TimefoldAI, Vehicle Routing quickstart. https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md
- TimefoldAI, Vehicle Routing constraint provider. https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/src/main/java/org/acme/vehiclerouting/solver/VehicleRoutePlanConstraintProvider.java
- TimefoldAI, Vehicle Routing recommendation endpoint. https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/src/main/java/org/acme/vehiclerouting/rest/VehicleRoutePlanRecommendationResource.java
- TimefoldAI, Field Service Routing model. https://app.timefold.ai/models/field-service-routing/v1
- Gurobi Optimization, Linear Constraint Attribute Pi. https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html#pi
- SAP Transportation Management. https://www.sap.com/products/scm/transportation-logistics/transportation-management.html
- Blue Yonder Transportation Management. https://blueyonder.com/solutions/transportation-management
- Oracle Transportation Management. https://www.oracle.com/scm/logistics/transportation-management/

### 공개 데이터

- SINTEF, Li & Lim Pickup and Delivery Problem with Time Windows benchmark documentation. https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/documentation/

### 확인하지 못한 자료

- VDA 4905/4913 최신 공식 원문, 판본, 상세 message field: **not found**.
- 공장별 OTIF/SLA 목표 및 fairness threshold: **not found**.
- 자동차 OEM의 bundle-aware primal-dual truck dispatch 성능 수치와 경쟁비: **not found**.
- 상용 TMS의 dual-price API 및 fairness 수식: **not found**.
- 일본·한국의 이번 시뮬레이션 차량에 적용할 구체적 운행·휴식 규칙: **not found**.
- Li & Lim benchmark의 상업적 재배포 라이선스: **not found**.
- TAKT와 동일한 공개 OEM BOM·작지·도크·트럭 위치·정지/지각 원장 데이터: **not found**.
