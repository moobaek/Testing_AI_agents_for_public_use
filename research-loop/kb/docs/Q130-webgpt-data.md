---
id: Q130-webgpt-data
question_id: Q130
domain: logistics
source: webgpt-data
title: 컨트롤 타워의 예외 우선순위 — 생산 연속성과 운임이 같이 뜰 때
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q130 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q130 연구보고서 — 4PL 관제탑의 동시 예외 순위 검증에 사용할 공개 데이터·벤치마크·오픈소스

조사 기준일: 2026-11-29. 관점: 공개 재현 자료와 검증 가능성. 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q130/webgpt.md (읽은 blob SHA: c70990d98d92f96b4c3653e67a24e94ac1e0f429). 기존 보고서의 CEVA, Renault, Bosch ProveIT, Ford 위험노출, OEM 매뉴얼, OR-Tools, EURO-NeurIPS 2022 VRP 및 TDGPDP 설명을 반복하지 않는다. 이 보고서는 그 조사에서 사용하지 않은 데이터·실험 코드·대회 명세를 우선하며, 공개된 검증 자산으로 무엇을 반증할 수 있는지에 집중한다.

## 0. 결론 — 직접 검증 자료와 대체 검증 자료의 차이

자동차 공급망의 실제 BOM·다단계 생산·재고·수요 데이터를 공개한 재사용 가능한 자료를 찾았다. Quetschlich, Moetz, Otto의 EJOR 연구(2021)와 연계된 Mendeley Data V1에는 OEM 1개, 1차 공급사 4개, 2차 공급사 2개로 구성된 자동차 생산망의 12개 노드, 11개 아크, 28,049개 제품의 구조, 재고·용량·14일 수요가 포함되어 있다. 데이터 라이선스는 CC BY 4.0이다. 이는 TAKT의 상류-하류 연결과 BOM 보완성의 외부 구조 검증에 특히 가치가 높다. 다만 원본에 실시간 관제탑의 대응 후보, 승인비용, 실제 차량의 결정 당시 ETA, 생산정지 발생 여부 및 반사실 손실이 함께 제공되는지는 확인하지 못했다. 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005

또한 산업용 산소 배송을 위한 ROADEF/EURO 2016 대회는 안전재고와 서비스의 강제 제약, 분 단위 차량 운영, 시간·거리·숙박 비용, 복수 여행 및 시간창을 공개 명세와 checker로 검증할 수 있다. DIMACS 2022 IRP 대회는 1,040개 문제의 재고 및 운송비 계산과 실행 가능성에 대한 독립 기준을 제공한다. 두 대회는 생산 연속성을 우선하는 정책의 하위 문제를 검증할 수 있으나, 실제 자동차 관제탑의 순위 학습 데이터는 아니다. 출처: https://roadef.org/challenge/2016/en/instances.php ; https://roadef.org/challenge/2016/en/sujet.php ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

비용을 지불하고도 결품을 허용할지의 충돌은 Greif et al.(2024)의 확률적 동적 재고경로 문제(DSIRP)와 코드, Zhao et al.(2026)의 stock-out-allowed IRP 연구와 공개 코드가 비교 대상이다. 특히 Greif의 설정은 미래 실현 수요를 모르는 온라인 정책과 사후 미래를 아는 비교 해를 분리하며, 비용 차이를 측정한다. 단일 상품과 차량의 결과를 공장 전체 배차 개선률로 전용할 수는 없다. 출처: https://arxiv.org/html/2402.04463v1 ; https://github.com/tonigreif/InferOpt_DSIRP ; https://doi.org/10.1016/j.ejor.2025.11.021 ; https://github.com/vidalt/HGS-IRP

**최종 판단:** 공개된 자료를 조합해 (1) 자동차 공급망의 구조, (2) 재고와 운송의 보존·제약, (3) 온라인 정보의 경계, (4) 결품과 운송비 간 선택, (5) 비용 장부를 각각 검증한다. 전체 실제 자동차 관제탑의 의사결정을 재현할 수 있는 공개 정답 데이터는 이번 조사에서 **not found**다. 우리 시스템이 자체적으로 생성해야 하는 것은 관측 시점, 동시 예외, 합법 후보, 선택하지 않은 후보의 반사실 비용, 실제 결과가 연결된 시험 원장이다.

### 증거 등급과 범위

| 등급 | 의미 |
|---|---|
| A | 기관·저자가 공개한 산업 데이터 또는 공식 대회 명세와 검증 자산. 실제 TAKT 적용성은 별도 |
| B | 공개 연구의 합성 또는 현실 모사 데이터와 실행 코드, 공개 시험 결과 |
| C | 공개 라이브러리·표준·생성기. 실제 생산 손실 관측값을 제공하지 않음 |
| U | 데이터 또는 라이선스 등 필요한 증거를 확인하지 못함: not found |
| 제안 | 이 보고서에서 설계한 실험, 수식, 변환 규칙. 문헌의 산업 실측 결과가 아님 |

공개 열람 가능, 데이터 재사용 허용, 코드 수정·배포 허용, 실제 상업 운영 허용은 서로 다르다. 본 보고서에서 라이선스가 명시되지 않은 자산은 권리가 해결된 것으로 취급하지 않는다. 외부 자료와 현행 엔진의 다운로드·실행·통합은 이번 조사에서 하지 않았다. 아래는 재현을 위한 명세와 획득 경로다.

## 1. (a) 재현할 의사결정과 필요한 관측 자료

우리 사례에서 예외 단위가 단순 배송 건이라면 공개 VRP만으로 충분해 보일 수 있다. 그러나 평가 대상은 동일 시점에 여러 공장의 생산 연속성과 운송 자원을 함께 결정하는 정책이다. 이를 검증하려면 데이터의 성격을 네 부분으로 분리한다. 다음 스키마는 제안이며, 재고 구조는 자동차 생산망 데이터, 배차 시간과 수량은 대회 명세, 관측 시점의 분리는 GS1의 이벤트 모델을 참조한다. 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://roadef.org/challenge/2016/en/sujet.php ; https://ref.gs1.org/epcis/ObjectEvent

| 자료 계층 | 의사결정 시점의 가용 정보 | 독립 정답/검증 | 대표 자료 |
|---|---|---|---|
| 공급·생산 | 품목, BOM, 가용재고, 발행된 작지, 알려진 생산 계획, 공정/운송 용량 | 수량보존, 상류 부족의 하류 영향, 모든 투입품 필요 조건 | Mendeley 자동차 생산망 |
| 물리 운송 | 관측 차량 위치/용량/작업, 운전자와 도크 가용성, 알려진 여행시간 | 방문 순서, 적재량, 시간창, 운행 제약, 거리·시간 비용 | Air Liquide 2016, DIMACS IRP |
| 정보 경계 | release time, 실제 이벤트 시각, 시스템 기록/수신 시각, 예측 모델과 데이터 버전 | 해당 시점까지 공개된 데이터만 사용했는가 | RinSim, DPDP, GS1 EPCIS |
| 경제·서비스 | 당시 알려진 수요분포, 재고/결품비용 및 운임, 허용 계약 | 동일 외생 조건에서 실현된 비용·서비스·결품, 대안 간 비교 | Greif DSIRP, SOA-IRP, TAKT 자체 시험 |

시점 t에서의 관측 집합을 다음과 같이 정의한다(제안).

$$
\mathcal F_t=\sigma\{e:\operatorname{available}(e)\le t\}\vee \sigma\{M_t,\widehat D_t,\widehat A_t\}.
$$

여기서 e는 이벤트, available(e)는 의사결정기가 실제 사용할 수 있게 된 시각[틱], M_t는 그 시점에 알려진 마스터와 계약, D-hat은 발행된 수요/예측, A-hat은 도착 및 하역 완료 예측이다. sigma는 해당 정보가 생성하는 정보집합이다. 조치 a_t는 F_t로 결정해야 하며, 미래의 실제 수요, 실제 사고 지속시간, 실제 ETA, 다른 정책에서 발생한 차량 상태는 이용하지 않는다. 예측은 t에 알 수 있던 버전으로 고정한다. 방법론 근거: https://arxiv.org/html/2402.04463v1 (§3–6) ; https://doi.org/10.5281/zenodo.27364

중요한 구분은 정적 대회의 수요가 전체 기간 입력으로 공개되는 경우에는 그 정보를 사용해도 명세 위반이 아니지만, 이를 TAKT 온라인 평가로 가져올 때는 반드시 공개 시각을 별도로 정해야 한다는 것이다. 정적 최적값은 제한된 정적 문제의 기준값일 뿐 미래 정보를 갖지 않는 온라인 정책의 성능 보장은 아니다. 아래의 두 가지 실행 모드를 분리한다.

- native mode: 원본 데이터·시간 단위·제약·목적함수를 그대로 사용해 checker와 비교한다.
- transfer mode: 원본의 구조 또는 이벤트를 TAKT에 적응시켜 생산 정지·작지 지각·운송 비용을 평가한다. 변경된 데이터와 목적은 별도 버전이며 원 대회의 결과와 직접 비교하지 않는다.

## 2. (d) 가장 직접적인 외부 자동차 데이터 — 다층 생산망

### 2.1 데이터 D1: Quetschlich–Moetz–Otto 자동차 생산망

논문: Mathias Quetschlich, André Moetz, Boris Otto (2021), “Optimisation model for multi-item multi-echelon supply chains with nested multi-level products”, European Journal of Operational Research, 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005 ; https://www.sciencedirect.com/science/article/pii/S0377221720306950

데이터: Andre Moetz, Mathias Quetschlich, Boris Otto (2020-05-09), Mendeley Data V1, DOI 10.17632/pr3sdy5vp3.1. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.17632/pr3sdy5vp3.1

| 항목 | 원본 기록 및 접근 조건 |
|---|---|
| 업종/출처 | 자동차 다단계 생산망; 논문 초록은 실제 산업 데이터를 이용한 계획 사례라고 명시 |
| 조직 | OEM 1, tier-1 공급사 4, tier-2 공급사 2 |
| 구조 | 12 nodes, 11 arcs, 28,049 products |
| 시간 | 자동차별 고객 수요의 14일 계획 기간 |
| 데이터 항목 | 제품 구조/BOM, 노드별 제품과 초기·최대 재고, 아크별 생산/운송 능력과 초기 흐름 및 리드타임, 수요 |
| 파일 | 저장소 색인의 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 표시 크기 1.01 MB |
| 얻는 방법 | Mendeley DOI 랜딩 페이지의 Download All. XLSB 원본과 메타데이터를 함께 보존 |
| 라이선스 | 데이터 CC BY 4.0, 출처 및 변경 표기 필요: https://creativecommons.org/licenses/by/4.0/ |
| 구현 코드, 논문 최적해 원본, 전체 변수의 정확한 열 단위 | not found / 파일 내부 미검사 |
| 알려진 데이터 결함 | 공식 errata 및 원본 파일의 누락/중복 검사 결과: not found |
| 현재 확인 수준 | 데이터 카탈로그 직접 열람. 논문 초록 확인; 출판사 전문 직접 열기 403. XLSB 다운로드·열별 검사 미수행 |

모든 자료 규모·범위는 위 저자 데이터 저장소 설명을 근거로 한다. 조직 수와 노드 수가 일치해야 한다고 가정하지 않는다. 여러 공장 또는 논리적 생산/물류 노드가 있을 수 있지만 정확한 매핑은 파일을 읽기 전에는 not found다. 28,049개 제품을 28,049개 차량 또는 작지라고 해석해서도 안 된다.

### 2.2 재현할 수 있는 양과 변환 계약

저자 논문이 다루는 것은 전술적 생산·재고·운송 통합 계획이며, 그 자체로 30초 단위 예외 대응 문제는 아니다. 그러나 자동차 부품의 복합 생산 구조를 외부 데이터에서 얻는다는 점이 차별점이다. 출처: https://doi.org/10.1016/j.ejor.2020.08.005

아래는 원본을 읽은 후 만들 TAKT용 구조 보존 검증식(제안)이다.

$$
I_{p,k,u+1}=I_{p,k,u}+R_{p,k,u}+\sum_{j}b^{out}_{jk}y_{p,j,u}
-\sum_{j}b^{in}_{jk}x_{p,j,u}-S_{p,k,u}.
$$

- p: 생산/저장 노드, k: 제품/부품, u: 원본 또는 변환된 기간.
- I: 가용 실재고[원본 품목 수량 단위]; R: 해당 기간 사용 가능 입고; S: 출고.
- x: 시작한 생산 배치수, y: 완료한 생산 배치수[배치]; b-in, b-out: BOM/공정의 배치당 투입·산출수량[개/배치 또는 원본 단위].
- 원본 공정에 처리시간이 있으면 y를 시작시각이 아니라 완료시각에 넣는다. 원료가 서로 다른 물리 단위일 수 있으므로 품목 간 수량을 무조건 합산하지 않는다.

공정 시작 조건:

$$
x_{p,j,u}>0\quad\Rightarrow\quad I_{p,k,u}^{usable}\ge b^{in}_{jk}x_{p,j,u}\ \forall k:b^{in}_{jk}>0.
$$

동일 기간 여러 배치가 경쟁하면 좌변의 한 배치만 따로 검사하지 않고 합계 투입이 재고를 넘지 않도록 검사한다. 실제 엔진의 이벤트 순서, 계획상 수요와 실재 소비, 생산 완료 후 운송 가능시각을 따로 둔다. 아크의 주어진 용량은 원본 의미를 확인한 후에만 해당 기간의 흐름 상한으로 이용한다. 데이터 항목의 근거: https://data.mendeley.com/datasets/pr3sdy5vp3/1

다음 검증을 추천한다.

| 검사 | PASS 조건 | 이 검사가 보장하지 않는 것 |
|---|---|---|
| 원본 구조 | 노드/아크/품목 수와 키, 외래 참조가 일치하거나 차이를 목록화 | 자동차 제조사의 실제 전체 공장망 |
| BOM 입력 | 생산 투입·완료 이벤트와 대조하여 모든 품목별 잔차 0 또는 사전 정의한 정밀도 이내 | 실시간 품질 수율 및 로트 추적 |
| 용량/리드타임 | 기간별 제약 및 아크 이동 후 도착 경계 준수 | 실제 운전자 교대·도크·교통 |
| 수요 | 14일 원본 수요 합계와 변환 후 합계 일치 | 30초 간격의 실제 수요 분포 |
| 동시 결품 반례 | 공유 부품과 복수 필수품이 함께 필요한 사례에서 조치의 비가산성을 검출 | 실제 관제탑의 우선순위 정답 |
| 종료 재고 | 각 품목별 기말 재고·수송 중 재고·미처리 주문을 분리하여 보존 | 종료 이후의 실제 경제 손실 |

XLSB → 표 변환 시 원본 시트명, 키, null, 단위, 시간대/기간 길이와 변환 해시를 저장한다. 14일 자료를 8.6일로 평가한다면 초기 재고를 리셋해 여러 조각을 독립 실험처럼 다루지 않는다. 하나의 고정된 시작 경계를 선언하고, 나머지 날짜는 별도 tail 또는 입력으로 구분한다. 30초 수요 주입은 외부 자료로 관측된 사실이 아니라 합성 변환으로 태그한다. 공개 원본에 공장별 차량 운임/시간당 생산정지비/작지 지각률/실제 예외별 선택 행동과 결과가 제공되는지: not found.

## 3. (b),(c),(d) 생산 서비스 강제형의 기준 — 재고경로 대회

### 3.1 데이터 D2: ROADEF/EURO 2016 — Air Liquide Inventory Routing Challenge

주최 명세: Eric Bourreau, Vincent Jost, Safia Kedad-Sidhoum, David Savourey, ROADEF/EURO 2016 Challenge 조직위원회 및 Air Liquide R&D(규정 문서 2015-07-10). 대회 인스턴스·checker: https://roadef.org/challenge/2016/en/instances.php ; 문제 명세 v2.2: https://roadef.org/challenge/2016/en/sujet.php ; https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf ; 참가 규정: https://roadef.org/challenge/2016/files/Challenge_ROADEF_EURO_AL_2016_rules_120715.pdf

| 항목 | 원문 확인 내용 |
|---|---|
| 산업과 목표 | 의료용 벌크 산소 공급을 모사. 고객 탱크 안전 수준을 유지하면서 운송 효율 개선 |
| v1 명세 규모 | 1–4 트레일러/운전자, 50–200 고객, 약 1주–1개월(명세가 제시한 규모 범위이며 실제 파일별 최소·최대 집계 아님) |
| v2 명세 규모 | 1–8 트레일러/운전자, 50–300 고객, 약 1주–1개월 |
| 해상도 | 차량 작업은 분, 재고 관리는 시간; 상품 수량은 kg |
| 확장 요소 | 복수 공급처, 고객 영업 시간창, call-in 주문, 최소 하역 수량, 차량-운전자 적합성, 숙박을 포함하는 여행 |
| 접근 | v2.1 A, v2.5 B, 과거 비공개였던 X, checker v2.2(A/B용 표기), v1.1 A와 checker v1.1의 링크 |
| 규모(결과표 기준) | A 결과 11개(V_1.1–V_1.11); B/X 결승 결과표 20개(V_2.12–V_2.31). 최신 압축 파일의 정확한 파일 수·바이트: not found |
| 접근·라이선스 | 공개 대회 사이트. 데이터·checker의 SPDX/CC 라이선스 또는 상업 재배포 허가: not found. 참가 규칙 §4는 팀 프로그램의 권리를 팀에 두고 허락 없는 사용을 제한 |
| 확인된 한계/결함 | v1과 v2의 제약 및 checker 버전 차이; 문제 정의 문서의 한 곳에 €/km라고 잘못 표기된 것으로 보이는 단위 불일치(아래 참조). X에 checker가 동일하게 적용되는지 실행 확인: not found |

규모와 규칙: 위 문제 명세 §§2–4. 결과 출처: https://roadef.org/challenge/2016/en/QualifResult.php ; https://roadef.org/challenge/2016/en/finalResults.php

#### 문서화된 목적 및 생산 연속성 대용 제약

원문 §4.3.1의 목적은 다음과 같다(기호 간결화).

$$
LR=\frac{\sum_{s\in S} \big(c^{dist}_{v(s)}d_s+c^{time}_{d(s)}w_s+c^{stay}_s\big)}
{\sum_{o\in O_{\rm delivery}}q_o}.
$$

S는 운전자 교대/작업 일정 집합, v(s)는 트레일러, d(s)는 운전자, d_s는 이동거리[km], w_s는 명세에 따른 근무시간(숙박 휴식 제외, 이동·대기·작업 포함), c-dist는 거리당 비용, c-time은 해당 시간단위당 비용, c-stay는 숙박비[€], q_o는 하역 수량[kg]. 분자는 전체 비용[€], 분모는 총 배송량[kg]이므로 LR 단위는 €/kg이다. 문제 명세 §1.2와 §4.3.1 정의와 일치한다. §2의 설명에 €/km 표기가 있으나 분자·분모에 따른 차원과 일치하지 않으므로 checker의 단위 및 수식이 우선이다. 분모가 0인 경우는 별도 불능 처리한다.

안전재고 제약(QS 관련 원문 §4.2.7):

$$
I_{p,h}\ge S_p\qquad\forall p\in VMI,\;h\in\{0,\ldots,H-1\}.
$$

I는 시간별 탱크 재고[kg], S는 안전 수준[kg]. call-in 고객은 별도 기간과 주문량 제약을 적용한다. 목표는 총비용 단독이 아니며 안전 제약을 위반한 해를 값싼 해로 인정하지 않는다. 출처: https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf

공식 결승 결과는 30분 CPU 조건에서 최고 해의 logistic ratio 0.009806–0.034971(표의 B/X 20개 값 중 최솟값과 최댓값)을 제시한다. 이 수치는 산소 배송량을 분모로 둔 대회 값이며 자동차 부품의 CU/틱으로 대체하지 않는다. 결과표의 조건과 수치: https://roadef.org/challenge/2016/en/finalResults.php

여기서 최소와 최대는 각 인스턴스의 최선 알려진 결과의 범위이지 실제 운임 구간이 아니다. 공식 결과의 최선값도 모두 수학적으로 최적임을 의미하지 않는다.

#### TAKT에서의 용도

- 생산 연속성 우선 정책의 단순화 버전: 재고 하한 또는 계획된 생산 배치의 가능성을 강제하고 최소 운송비 선택.
- 운행 시간·거리·휴식·차량별 허용 공급처가 있는 후보에 대해 물리적으로 불가능한 우선순위가 선택되지 않는지 검사.
- 동일 총량이 다른 시간과 운송 계획으로 공급되었을 때 비용 계산이 맞는지 검사.
- 명세 v2의 고객 주문과 도크/작업 시간창을 TAKT 제약에 매핑할 때 단위를 독립적으로 검사.

단, 산소 단일 품목 모델에는 자동차의 상류 생산과 여러 필수부품의 AND 제약이 없다. 재고 하한은 작업지시 정시율이나 실제 생산정지 비용과 동일하지 않다. 정적 소비 예측이 전 기간 공개되는 native mode를 온라인 정책의 미래 예측 성능으로 계산하면 안 된다. v2.2 문서에 명시된 운전 제약도 현재의 각국 법규 전체를 대신하지 않는다. 출처: 위 대회 명세 §§2–4.

### 3.2 데이터 D3: DIMACS 12th Implementation Challenge — IRP (2020–2022)

기관: DIMACS, Rutgers University, 12th Vehicle Routing Implementation Challenge, IRP track; organizer Claudia Archetti. https://dimacs.rutgers.edu/programs/implementation-challenges/ ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

| 항목 | 확인 내용 |
|---|---|
| 파일 | small 및 large ZIP, 인스턴스 설명, Python feasibility checker, BKS 결과표 링크 |
| 크기 | 800 small + 240 large = 1,040개. small은 3 또는 6기간, large는 6기간 |
| 비용 유형 | high/low inventory cost 두 집합 |
| 문제 | 단일 자원, 하나의 공급 depot, 복수 차량. 기간별 고객 재고 상·하한과 운송 및 저장비 |
| 제약 | 각 고객 기간당 최대 한 번 배송, 차량 용량, depot 재고 비음수, 각 투어 depot 출발/복귀, 결품 금지 |
| 이용 조건 | 공식 사이트 다운로드 링크. 데이터·checker의 명문 코드/데이터 라이선스: not found. 별도 확인 전 데이터/코드를 제품에 내장하지 않음 |
| 확인 수준 | 공식 사이트 검색 색인에 전체 명세·문제 목록·checker 안내 확인. 직접 open은 cache miss. ZIP 및 checker 실행하지 않음 |

정확한 비용 정의(원문 명세의 재표기):

$$
d_{ij}=\left\lfloor\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}+0.5\right\rfloor.
$$

x,y는 제공되는 좌표, d_ij는 반올림된 거리 비용이다.

$$
I_{it}=I_{i,t-1}+q_{it}-r_{it},\quad
I_{0t}=I_{0,t-1}+r_{0t}-\sum_{i=1}^n q_{it}.
$$

i=0은 공급기지, q는 고객 배송량[자원 단위/기간], r은 소비 또는 depot 생산량[자원 단위/기간], I는 기간말 재고[자원 단위]. 공급은 소비보다 먼저 반영한다. 원문 고객 재고 식 주변의 q/r 서술 오기가 의심되는 부분은 입력 파일 정의와 재고보존 원리로 판독하고, checker로 다시 확인한다.

$$
I_{it}\ge L_i,\quad I_{i,t-1}+q_{it}\le U_i,\quad I_{0t}\ge0.
$$

L_i와 U_i는 하한과 상한. 비용은 t=1,...,T에 부과하고 t=0은 제외한다.

$$
J_{\mathrm{IRP}}=\sum_{t=1}^T\sum_{v=1}^M\sum_{ij}d_{ij}z_{ijvt}
+\sum_{t=1}^T\sum_{i=0}^n h_i I_{it}.
$$

z는 차량 v의 해당 아크 사용 횟수, h_i는 자원 단위당 기간 보유비용. 이는 원본 거리+재고 목적이며 실제 연료비·라인정지비·지각비가 아니다. 원문 및 인코딩 규칙: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

#### 공식적으로 알려진 결함 및 비교 함정(중요)

| 공식 문서의 주의점 | 우리의 검사 방법 |
|---|---|
| Sabs5n5_5_L6 및 Sabs5n5_5_H6는 feasible solution이 없는 것으로 명시 | 두 문제는 최적화 성공률 분모에서 분리; infeasible 판정 확인용으로 사용. 이를 누락해 전체 1,040개 feasible이라고 주장하지 않음 |
| 기존 IRP 문헌과 차량 용량의 rounding이 일부 다름 | 파일 변종 ID와 해시, Q 값 자체를 저장; 이름만으로 BKS를 결합하지 않음 |
| 안내된 BKS 스프레드시트는 large 전부와 small 600/800만 포함 | 없는 200개 small의 결과를 최적값 0으로 채우지 않음. bound 없음이라고 명시 |
| 출제 문제들은 Euclidean이며 기간별 생산·소비량이 상수 | 비정상 수요·실제 도로·동시 교통 충격의 현장 대표성을 주장하지 않음 |
| 지점 배송 후 소비의 순서가 강제됨 | TAKT와 native 모드의 사건 순서가 같지 않을 수 있으므로 먼저 원본 순서로 비교 |
| 한 방문/기간 및 강제 복귀 | 빈 복귀 제거 정책을 이 목적함수로 직접 평가하지 않음 |

출처: 동일 DIMACS 공식 IRP 페이지. 이처럼 공개 벤치마크 자체의 결함을 알려진 반례로 삼는 것이 유용하다.

### 3.3 데이터 D4: 현실 모사 신형 IRP 270개 — Skålnes et al.

Jørgen Skålnes, Mohamed Ben Ahmed, Lars Magnus Hvattum, Magnus Stålhane (2024), “New benchmark instances for the inventory routing problem”, European Journal of Operational Research, 313(3), 992–1014. https://doi.org/10.1016/j.ejor.2023.08.010 ; https://www.sciencedirect.com/science/article/pii/S037722172300615X

출판사 초록/하이라이트에 따르면 270개의 현실 모사 인스턴스, 10–200 고객, 최대 12기간, 비정상적 수요(시간에 따라 달라지는 수요), 실제적 차량 규모와 다양한 지리 및 비용 구조를 도입했고, matheuristic과 branch-and-cut을 사용해 상·하한을 산출했다. 이는 DIMACS 고정 수요 계열을 보완한다. 단, 실제 특정 자동차 OEM의 원시 관제탑 자료라는 뜻은 아니다.

연계 연구: Jørgen Skålnes, Simen T. Vadseth, Henrik Andersson, Magnus Stålhane (2023), “A branch-and-cut embedded matheuristic for the inventory routing problem”, Computers & Operations Research, 159, 106353. https://doi.org/10.1016/j.cor.2023.106353 ; 저자 저장소 전문 링크: https://ntnuopen.ntnu.no/ntnu-xmlui/bitstream/handle/11250/3109564/Sk%C3%A5lnes%2Bet%2Bal%2B-%2BA%2Bbranch-and-cut%2Bembedded%2Bmatheuristic.pdf?sequence=1 . 해당 논문 기록이 데이터 사이트로 안내하는 https://axiomresearchproject.com/ 는 이번 조사에서 직접 접속 timeout. 270개 압축 원본의 직접 다운로드 URL, 데이터 라이선스와 정확한 파일 크기, 개별 BKS 및 알려진 데이터 결함: **not found**. 해당 논문은 관련 비교 자산의 소재에 대한 단서로만 사용하며 그 논문의 전문 수식이나 별도 실험 수치를 본 보고서의 검증 기준으로 사용하지 않았다.

따라서 자료의 수와 특성이 논문 초록에 명시된 것은 확인했지만, D4는 지금 바로 재현 완료로 분류하지 않는다. 아래 HGS 코드 저장소에는 데이터 폴더와 결과표가 있으나 270개 모두가 같은 원본 버전으로 들어 있는지 확인하지 못했다. 다운로드·라이선스 확인이 끝난 후만 비정상 수요 held-out 시험의 추가 자료로 승격한다. 출처: https://github.com/vidalt/HGS-IRP/tree/main/Data ; https://github.com/vidalt/HGS-IRP

## 4. (b),(c),(d) 결품을 비용으로 허용하는 모델과 재현 코드

### 4.1 코드 D5: InferOpt_DSIRP — 확률적 동적 재고경로

Toni Greif, Louis Bouvier, Christoph M. Flath, Axel Parmentier, Sonja U. K. Rohmer, Thibaut Vidal (2024), “Combinatorial Optimization and Machine Learning for Dynamic Inventory Routing”, arXiv:2402.04463v1, preprint(정식 저널판 여부 이번 조사에서 not found). https://arxiv.org/abs/2402.04463 ; 전문 HTML https://arxiv.org/html/2402.04463v1 ; 저자 코드 https://github.com/tonigreif/InferOpt_DSIRP

| 항목 | 확인 내용 |
|---|---|
| 접근 | Git clone/ZIP; instances, src, training, Project.toml, Manifest.toml, setup, train, evaluate 스크립트 |
| 코드 라이선스 | MIT(저장소 라이선스 표시). 논문 자체 라이선스는 arXiv의 비독점 게시 라이선스. instances 내부 별도 데이터 라이선스/원본 파생 데이터 권리: not found |
| 환경 | README는 Julia 1.8.5, Gurobi 11.0을 지정. Python 인스턴스 생성기 언급 |
| 데이터 규모 | 수요 패턴별 10 instances, 각 10 고객, 과거 수요 50개 관측값/고객, 검증용과 평가용 고정 관측 집합, 최종 평가 10기간 |
| 수요 패턴 | normal, uniform, bimodal, contextual |
| 학습/평가 | 저자 논문은 학습에 CPU 클러스터, 비교 정책 평가에 AMD EPYC 7713P 단일 스레드를 사용 |
| 제약 | 단일 공급기지·상품·차량, 방문 시 order-up-to 재보충, 공급 생산 용량 무한 가정, 공급기지 보유비 제외 |
| 알려진 한계 | 결품 수량을 다음 기간으로 백로그시키지 않는 전이(아래 식); Gurobi 이용권 필요; README는 큰 학습 설정에서 긴 학습시간 경고. 실제 저장소 issue 상세 및 코드 오류의 검증 결과: not found |
| 재현 수준 | 논문 HTML, README, 파일 목록 확인. 설치 및 학습/평가 미실행; 정확한 압축 크기·전체 인스턴스 파일 수: not found |

Gurobi는 MIT 코드의 일부가 아니다. 공식 안내는 무료 학술용 이용권을 연구·교육용으로 제한하며 비상업/운영 이용권을 구분한다. 회사 내부 운영 또는 게임 내장에는 라이선스를 별도 확인한다. https://support.gurobi.com/hc/en-us/articles/4534601245713-How-do-I-get-started-with-Gurobi-for-academic-users ; https://www.gurobi.com/product/pricing-and-licensing

#### 재현할 가치가 있는 비용 충돌 수식

다음은 Greif et al. 원문의 식 (2)–(7)을 단순 기호로 다시 표현한 것이다. t는 기간, i는 고객, z_i는 방문 여부(0 또는 1), I_i는 현재 재고, C_i는 최대 재고, D_i는 실현 수요, Q는 차량 용량, gamma_ij는 아크 비용, x_ij는 투어의 해당 아크 사용 여부다. \([w]_+=\max(0,w)\).

$$
\sum_i(C_i-I_{it})z_{it}\le Q,\qquad
w_{it}=I_{it}(1-z_{it})+C_i z_{it}-D_{it}.
$$

$$
c_t(x,D)=\sum_i\left(h_i[w_{it}]_++\rho h_i[-w_{it}]_+\right)+\sum_{ij}\gamma_{ij}x_{ijt}.
$$

$$
I_{i,t+1}=[w_{it}]_+,\qquad
\min_{\pi}E\left[\sum_{t=0}^{T-1} c_t(\pi(\mathcal F_t),D_t)\mid I_0\right].
$$

h_i는 재고 단위당 기간 보유비, rho는 원문의 결품 페널티 배수(결품비 계수는 rho h_i), w는 수요 차감 직후 잔고. 비용은 이 원본 문제의 단위다. 공급기지 왕복과 차량 용량을 만족하는 고객 조합을 선택한다. 위 전이식에서 부족분은 다음 기간의 음수 재고로 남지 않는다. 즉 결품 시 지연 작지가 나중에 완료되는 TAKT와 경제 의미가 다르다. 결품량×페널티를 TAKT의 라인정지 시간이나 작지 지각량×시간으로 동일시하면 잘못된 비교가 된다. 출처: https://arxiv.org/html/2402.04463v1 (§3.1, 식 2–7)

저자 구조는 각 상태에서 고객의 보충 가치를 예측하여 capacity-constrained prize-collecting TSP의 방문 선택과 운송 경로를 동시에 최적화한다. 단일 고객에 관한 일반적인 근시안적 비교를 다음과 같이 정의할 수 있다(이 식은 원문의 학습 정책 자체가 아니라 이 보고서의 1기간 분해 예시).

$$
v_i=E\big[g_i(I_{it}-D_{it})-g_i(C_i-D_{it})\mid\mathcal F_t\big],\quad
g_i(w)=h_i[w]_++\rho h_i[-w]_+.
$$

후보 집합의 경로비와 비교:

$$
\max_{x,z}\ \sum_i v_i z_i-\sum_{ij}\gamma_{ij}x_{ij}
$$

subject to 원본 차량용량 및 투어 제약. 미래가 없고 고객별 비용이 분리되는 1기간 가정에서 이 값은 보충에 따른 기대 비용 감소를 뜻한다. 원문의 학습 점수는 여러 기간의 효과를 반영하도록 설계된 것이므로 위의 단순식을 논문 코드와 동일하다고 주장하지 않는다. TAKT는 BOM과 공용 트럭·도크 때문에 고객별 v_i의 단순 가산성이 깨질 수 있으므로 정확한 소형 열거와 공동 후보를 비교한다.

### 4.2 공개 실험값과 전이 한계

Greif et al. 부록 §8 및 표 1의 설정은 다음과 같다. 이 숫자는 모두 합성 연구 조건이며 자동차 운영 원가의 측정값이 아니다. 출처: https://arxiv.org/html/2402.04463v1

| 원문 변수 | 설정 | 전이 판단 |
|---|---|---|
| h_i | 균등 생성 범위 [0.02, 0.10] | 재고비 단가의 민감도 테스트 입력으로만 사용 |
| rho | 200 및 400 | 결품비 대 재고비 배수, 자동차 긴급 운임의 배수가 아님 |
| Q | 1.5 × 고객 평균 수요 합계 | 단일 상품의 연구 용량 설정; TAKT 차량 대수나 ton 단위의 계수 아님 |
| 좌표 | [0,500] 범위의 무작위 좌표 및 Euclidean 비용 | 실제 km/도시 도로와 동일시 금지 |
| 평가 | 10기간, 10 고객 | 약 8.6일 TAKT와 기간 및 차량 개수가 다름 |

논문이 사용한 상대 성능 기준:

$$
G(\pi)=100\frac{J(\pi)-J(\mathrm{anticipative})}{J(\mathrm{anticipative})}.
$$

anticipative는 미래 실현 수요를 알고 사후에 계산한 비교 해이며 온라인 정책의 입력이 아니다. J는 그 논문의 비용, 단위 %. 분모가 양수일 때만 계산한다. 다음은 원문 표 1의 패턴별 평균 중 필요한 일부이며 저·고 페널티를 합친 행을 사용했다. 출처: https://arxiv.org/html/2402.04463v1 (§6.3 Table 1)

| 수요 유형 | Mean 기준 G(%) | SAA-3 G(%) | ML-CO G(%) |
|---|---:|---:|---:|
| bimodal | 43.00 | 92.07 | 39.60 |
| contextual | 33.66 | 13.56 | 7.74 |
| normal | 17.73 | 13.34 | 16.24 |
| uniform | 35.82 | 27.27 | 30.13 |
| 전체 평균 | 32.55 | 36.56 | 23.43 |

전체 평균에서는 ML-CO가 가장 작지만 normal, uniform에서는 SAA-3가 더 작다. 이 반례가 유용하다. 학습 정책이 특정 동적 조건에서 개선되더라도 모든 수요 구조에 우월하지는 않다는 논문 자체의 실험 결과이며, TAKT에서도 held-out 수요 유형별 열화를 보고해야 한다. 숫자를 비용절감률로 바꿔 우리 프로젝트에 대입하지 않는다. 원문은 inference가 비교 정책보다 약 한 자릿수 차수 빠르다고 보고하지만, 우리 엔진의 계산시간 절대값 및 다차량 환경의 전이: not found.

#### 재현 방법

저장소 README에 따른 기본 실행 순서(명령 자체는 확인했으나 실행하지 않음):

~~~sh
git clone https://github.com/tonigreif/InferOpt_DSIRP.git
cd InferOpt_DSIRP
julia setup_environment.jl
julia train_pipeline.jl
julia evaluate_pipeline.jl
julia evaluate_benchmark.jl
~~~

재현자는 README 예시의 짧은 smoke 설정과 논문 전체 설정을 구분하고, 사용한 인스턴스 ID·가중치·학습/검증/평가 시드를 저장한다. solver 라이선스가 없으면 원본 재현 불가로 기록한다. HiGHS 등 다른 solver로 바꾸는 것은 별도 구현 검증이지 원본 실험 재현 성공이 아니다. 출처: https://github.com/tonigreif/InferOpt_DSIRP ; https://arxiv.org/html/2402.04463v1

### 4.3 코드 D6: HGS-IRP와 Stock-Out Allowed 확장

Jingyi Zhao, Claudia Archetti, Tuan Anh Pham, Thibaut Vidal (2026), “Large neighborhood and hybrid genetic search for inventory routing problems”, European Journal of Operational Research, 332(3), 808–821. https://doi.org/10.1016/j.ejor.2025.11.021 ; https://www.sciencedirect.com/science/article/pii/S0377221725009300 ; 저자 저장소 https://github.com/vidalt/HGS-IRP

| 항목 | 확인 내용 |
|---|---|
| 자료 | C++ HGS 구현, Makefile, Data/Small 및 Data/Big, 결과 XLSX/CSV, 실행 쉘 스크립트 |
| 문제 | 여러 기간 방문일 및 배송량을 재최적화하는 대규모 이웃 탐색, 일반 IRP 및 stock-out-allowed 모델 |
| 결과 규모 | 논문은 기존 800 small 중 183, 240 large 중 178, 새로운 270 중 191에서 새로운 최선값을 보고 |
| 이용 | README의 make 및 ./irp path-to-instance 실행. seed, type, veh, stock 인수를 지원하는 예제 |
| 라이선스 | 소스 공개 열람은 확인. 루트 표시/README에서 해당 소스와 데이터의 명시적 재사용 라이선스: not found. 이전 HGS-CVRP의 오픈소스 라이선스를 이 저장소에 자동 적용하지 않음 |
| 크기 | 논문의 평가 인스턴스 수는 위와 같음. 실제 Data 폴더의 모든 파일 수 및 바이트, 270개 새 인스턴스 원본 포함 여부: not found |
| 결함 | 소스의 특정 오류 또는 별도 공식 errata: not found. 공개 README 및 결과 파일 목록만으로 코드 정확성이 증명되지 않음 |

출처: https://github.com/vidalt/HGS-IRP ; https://github.com/vidalt/HGS-IRP/tree/main/Data ; https://www.sciencedirect.com/science/article/pii/S0377221725009300

README 예제:

~~~sh
make
./irp Data/Small/Istanze0105h3/abs1n10_1.dat -seed 1000 -type 38 -veh 2 -stock 100
~~~

인수 100은 공개 예제이지 표준 페널티가 아니다. 이 저장소는 공개 재현 연구의 검토 후보로 보존한다. 코드 통합·상업 이용은 권리 확인 후에만 한다.

단일 품목에서 결품을 허용하는 정적 IRP는 강제형 IRP에서 미충족 수요의 비음수량 U_i,t와 페널티를 도입한 목적을 사용하도록 확장할 수 있다. 아래는 개념 정식화(제안이며 저자의 정확한 수식 복제 아님):

$$
J^{soft}=J^{route}+J^{hold}+\sum_{t,i}p_{it}U_{it}.
$$

p는 미충족 수량 단위당 비용, U는 해당 기간 미충족량. 결품량을 재고 부족의 매 기간 잔액으로 할지, 새로 발생한 미충족 수량으로 할지, 다음 기간으로 이월할지는 모델 명세에 따라 다르다. 원 연구의 정확한 SOA 전문 수식 및 모든 파라미터는 이번 조사에서 확보하지 못했으므로 not found로 둔다. 논문의 초록 및 공개 README가 지원하는 것은 결품 페널티 확장과 공개 구현의 존재다.

D3의 결품금지형과 D5/D6의 결품비용형을 분리해 비교할 수 있다는 점이 이 관점의 핵심이다. 가용 트럭이 부족할 때 생산 서비스 위반이 물리적으로 불가피한 경우, 강제형 최적화가 infeasible이라고 반환하는 것은 올바른 결과일 수 있다. 이때 비용형 대안 비교를 수행해야지 강제형 checker를 속여 feasible로 만들면 안 된다.

## 5. (a),(d) 동적 주문과 예외 정보의 공개 시점 검증

### 5.1 데이터/코드 D7: RinSim, PRIMA 2015의 dynamism/urgency/scale 벤치마크

Rinde R. S. van Lon, Tom Holvoet (2015), “Towards systematic evaluation of multi-agent systems in large scale and dynamic logistics”, PRIMA 2015, Springer. https://doi.org/10.1007/978-3-319-25524-8_16 ; 공개 저자본 https://lirias.kuleuven.be/bitstream/123456789/512404/1/van-Lon%2C-Holvoet-2015-Towards-systematic-evaluation-of-multi-agent-systems-in-large-scale-and-dynamic-logistics.pdf

Rinde R. S. van Lon, Tom Holvoet (2012), “RinSim: a simulator for collective adaptive systems in transportation and logistics”, IEEE SASO 2012, pp.231–232. https://doi.org/10.1109/SASO.2012.41 ; 프로젝트 공식 사이트 https://rinsim.rinde.nl/ ; 버전·라이선스 https://rinsim.rinde.nl/about/

| 자료 | 원문에 기록된 획득 경로 |
|---|---|
| 1,350개 scenarios | https://doi.org/10.5281/zenodo.27364 |
| 실험 코드와 결과 | https://doi.org/10.5281/zenodo.27365 |
| PDPTW dataset generator v1.0.0 | https://doi.org/10.5281/zenodo.27362 |
| RinLog v2.0.0 | https://doi.org/10.5281/zenodo.27361 |
| RinSim v4.0.0 | https://doi.org/10.5281/zenodo.27360 |
| 라이선스 | RinSim 프로젝트 Apache-2.0. 개별 Zenodo 아카이브의 데이터 및 관련 코드 라이선스는 직접 접근 실패로 not found |

DOI들은 논문 참고문헌에서 확인했다. 세 Zenodo 레코드 직접 열기는 이번 도구에서 실패했다. 원본 아카이브별 바이트·체크섬·다운로드 가능 여부 및 관련 코드의 별도 라이선스는 재현자가 확인해야 한다. 데이터가 삭제되었다고 단정하지 않는다.

논문 Table 2 및 §4.2:

| 변수 | 원본 생성 범위 |
|---|---|
| dynamism | 0.2, 0.5, 0.8 |
| urgency | 5, 20, 35분 |
| scale | 1, 5, 10 |
| 주문 수 | scale × 240 |
| 차량 수 | scale × 10 |
| 카테고리 | 3 × 3 × 3 = 27 |
| 반복 | 카테고리당 50개, 총 1,350개 |
| 기본 기간 | 8시간, 모든 차량이 복귀하고 8시간 이상일 때 종료 |
| 공간/속도 | 10 × 10 km 유클리드 공간, 50 km/h 일정 속도, 픽업/배송 서비스 각 5분 |
| 형식 | .scen JSON, 시간 ms, 거리 km, 속도 km/h |

출처: 위 PRIMA 논문 §4.1–4.2. 이 수치는 실제 자동차 물류 분포가 아니라 통제된 합성 벤치마크 설정이다.

특히 dynamism은 저자가 정의한 주문 도착 과정의 지표다. 0.8을 우리 사고 발생 확률 80%라고 해석하면 안 된다. 시간 ms를 30초 틱으로 변환할 때 발생시각을 당겨서 미래 정보가 유출되지 않도록 다음을 사용한다(제안).

$$
t_{\mathrm{announce}}=\left\lceil\frac{\mathrm{announce\_ms}-\mathrm{epoch\_ms}}{30000}\right\rceil.
$$

deadline의 rounding은 별도 명세(예: 지켜야 할 최신시각의 보수적 floor)를 고정한다. 5분은 정확히 10틱, 20분은 40틱, 35분은 70틱이다. 이는 시간 단위 환산이며 자료에서 정한 TAKT 기본 urgency가 아니다. 실제 시뮬레이션 종료 규칙을 원본과 맞추는 native 비교와 고정 H로 종료하는 TAKT 비교를 분리한다.

알려진 방법론적 한계: 논문 데모 §5.2의 중앙 알고리즘은 계산이 시뮬레이션 동역학에 비해 즉시 끝난다고 가정한다. 이를 실제 계산 제한이 있는 우리의 30초 결정에 그대로 적용하지 않는다. RinSim 자체에는 real-time 및 simulated time 지원이 있다(공식 사이트). 구버전 빌드/의존성 오류, 데이터의 별도 알려진 errata: not found. 출처: https://rinsim.rinde.nl/ ; 위 PRIMA 논문 §5.2–5.3.

### 5.2 데이터 D8: 한국항공대학교 Jeong–Chae의 DPDP

Dongjin Jeong, Junjae Chae (2024-08-06), “Problem data for Dynamic Pickup and Delivery Problem(DPDP)”, Mendeley Data V1. https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://doi.org/10.17632/5h526jk8j9.1

| 항목 | 확인 내용 |
|---|---|
| 출처 | van Lon & Holvoet(2015) 자료 변형, 한국항공대학교 연구 |
| 획득 | Mendeley Download All |
| 라이선스 | CC BY 4.0(자료 저장소 표시) |
| 구조 | Timely ratio / Dynamism / Rep 폴더, replication마다 360 orders, 각 JSON |
| 구분 | within 주문: 요청시각까지 도착하는 것을 목표. timely 주문: 요청한 정확한 시각 도착을 목표 |
| 필드 | currOrder, vehicleList, prevOrderList, vehicleScheduleList, vehicleLocation |
| 크기 | scenario당 360건. 전체 replication 수·압축 크기: not found |
| 알려진 제한 | 카탈로그가 재사용 시 currOrder만 사용하라고 안내. 다른 vehicle/schedule 필드는 원 정책의 상태 또는 결과를 포함할 수 있어 정책 간 공통 입력으로 사용하면 안 됨 |
| 결함 | 원본 오류·정식 관련 논문과 결과 재현 코드: not found. 파일 내부 검사 미수행 |

데이터의 이점은 공개 시점이 있는 주문 스트림과 시간창 유형을 사용할 수 있다는 점이다. TAKT의 정책이 바뀌면 차량의 위치와 경로 이력도 새롭게 생성되어야 한다. D8의 이전 스케줄과 차량 상태를 그대로 주입하면 반사실 비교에서 미래 또는 타 정책 정보가 섞일 수 있다. 독립된 외생 스트림은 currOrder에서 추출하며, 그 필드의 announce/release/due 의미와 단위는 원본 파일 확인 후 고정한다. 원본의 정확한 공개시각 필드명: not found. 출처: 위 Mendeley 데이터 설명.

within형의 납기와 timely형의 목표시각은 같은 KPI가 아니다. TAKT의 작지 OTIF는 질문에서 정의된 기한 이내 작업 완료 비율이며, 조기 도착이 금지되는 JIS 시간창의 적합성과 별도 지표로 저장한다.

### 5.3 도구 D9: OpenEPCIS Test Data Generator와 관측시각 표준

OpenEPCIS 프로젝트, EPCIS Test Data Generator, https://github.com/openepcis/epcis-testdata-generator . README는 EPCIS 2.0/CBV 2.0 JSON/JSON-LD 이벤트를 입력 템플릿으로 생성하는 Java 라이브러리 및 REST API, XML 변환, 임의 식별자와 시간 생성, 테스트 템플릿과 기대 출력의 존재를 명시한다. 코드 라이선스 Apache-2.0. Maven 빌드 예제 mvn clean verify, 현재 열람 README가 요구하는 JDK 25(정확한 버전 고정 권장). 최초 버전은 2020년 GS1 Germany와 관련된 석사 연구에서 개발되었다고 README가 설명한다. 정해진 데이터셋 규모는 없으며, 생성량은 템플릿에 따른다. 생성 이벤트 별도 데이터 이용조건, 특정 오류 및 처리량 보장: not found. 원본 저장소는 다운로드·실행하지 않았다.

GS1, EPCIS and CBV Linked Data Model, ObjectEvent: https://ref.gs1.org/epcis/ObjectEvent ; TransformationEvent: https://ref.gs1.org/epcis/TransformationEvent . 공개 모델에서 eventTime은 실제 사건이 일어났다고 capture application이 주장하는 시각, recordTime은 EPCIS 저장소가 이벤트를 기록한 시각을 나타낸다. readPoint와 sourceList 등도 별도 속성이다. recordTime이 운송의 실제 발생 시각이 아니라 시스템 기록을 위한 값이라는 구분이 중요하다.

TAKT에서는 (제안):

$$
\ell_e=t^{available}_e-t^{event}_e,
$$

ell_e는 관측 지연[틱]. EPCIS의 recordTime을 참조하되 실제 정책이 정보를 전달받은 available time은 애플리케이션 계층에서 따로 기록한다. 생성기를 이용해 늦게 수신된 과거 입고, 중복 이벤트 ID, 같은 시점의 재고/ETA 변경, correction event를 포함하는 스키마 테스트를 만든다. 단, 이 생성기가 실제 운송 지연 확률 또는 자동차 생산 손실을 제공하지 않는다. 이미 물리 로트가 없는 TAKT에 합성 EPC를 붙였다고 물리 추적 가능성이 검증되는 것도 아니다. 데이터 계약 및 관측 누출 검증 전용 자산이다.

## 6. (d) 독립 계산 엔진 — 재고·BOM과 정확 해 검증

### 6.1 도구 D10: Stockpyl

Lawrence V. Snyder (2023), “Stockpyl: A Python Package for Inventory Optimization and Simulation”, INFORMS TutORials in Operations Research, pp.156–197. 저자 저장소 https://github.com/LarrySnyder/stockpyl ; PyPI https://pypi.org/project/stockpyl/ ; 시뮬레이션 공식 문서 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

| 항목 | 확인 사항 |
|---|---|
| 획득 | pip install stockpyl 또는 저자 Git 저장소 |
| 라이선스 | MIT; 개별 포함 데이터/교재의 저작권은 별도 확인 |
| 구성 | Python, named instances, Jupyter notebooks, datasets, tests |
| 기능 | 다층 및 다품목 BOM 재고, 확률적 수요, 여러 재고 정책, 주문/배송 리드타임, 공급 중단, 기간별 비용·상태 CSV |
| 데이터 규모 | 공식 문서의 여러 소형 예제와 교재 연결; 전체 benchmark 수/정확한 패키지 크기: not found |
| 확인된 모델 차이 | periodic review; 주문/수요/배송 이벤트의 순서가 일부 일반 모델과 다르다고 문서에서 명시 |
| 제한 | 실제 차량 경로·운전자·도크 통합 예외 우선순위의 기준 구현이 아님; 코드 결함의 전체 issue 조사/실행 결과: not found |

기간별 이벤트 순서가 중요하다. 문서에는 수요 주문 수신 → 보충 주문 → 입고 → 출고 → 상태 및 비용 갱신이 명시된다. 수요를 보기 전에 주문하는 비교 모형과는 리드타임 조정이 필요할 수 있다. multi-echelon에서는 주문 전파와 물량 전파의 노드 순서도 구분한다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html#sequence-of-events

공급 중단은 order-pausing, shipment-pausing, transit-pausing, receipt-pausing의 서로 다른 상태를 지원한다. 문서의 합성 예제는 기간당 수요 2000, disruption probability 0.04, recovery probability 0.25, base-stock 8000, 보유비 0.25, stockout cost 3, 10,000기간, seed 42에서 평균비용 2831.9/기간을 보인다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html#supply-disruptions

Markov 중단의 단순 2상태 표현은 다음과 같다(문서 모형에 대한 일반적 도출).

$$
P=\begin{pmatrix}1-\alpha&\alpha\\ \beta&1-\beta\end{pmatrix},\quad
\Pr(\mathrm{down})=\frac{\alpha}{\alpha+\beta}.
$$

alpha는 정상에서 중단으로 이동할 확률/기간, beta는 중단에서 정상으로 복구할 확률/기간이며 alpha+beta>0인 정상상태에 대해 성립한다. 위 예제의 0.04,0.25를 30초 자동차 운행의 중단률로 전용하지 않는다. 이 모형은 중단 상태와 재고 전이 계산을 외부 엔진으로 독립 검사하기 위한 것이며 모든 고장의 현실 분포를 보증하지 않는다. 실제 파일의 per-period 재현성 비교를 수행하기 전에는 원문 숫자를 우리 엔진 결과로 표시하지 않는다.

추천: D1의 원본 BOM 전체를 곧바로 연결하기보다 직렬 2–3단계 및 두 필수품 조립의 투입 수량을 고정한 소형 테스트를 Stockpyl과 비교한다. 결과가 다르면 사건 순서, backlog 정의, 리드타임, 비용 계상 경계부터 확인한다. Stockpyl의 backlog 비용과 TAKT 정지 비용의 일치는 단위 변환만으로 성립하지 않으므로 물량 보존과 장부를 분리한다.

### 6.2 도구 D11: HiGHS — 권리 명확한 소형 최적화 oracle

HiGHS 프로젝트, https://highs.info/ ; https://ergo-code.github.io/HiGHS/stable/ ; https://github.com/ERGO-Code/HiGHS . 공식 문서는 MIT 라이선스, LP 및 MILP 해법, C++와 여러 언어 인터페이스, 별도 실행 프로그램을 명시한다. 정확한 배포판 크기와 TAKT 규모에서의 해법 속도·버그: not found. 모델 단위의 문제 제한으로 정수 변수가 있는 QP는 문서상 지원하지 않는다.

이 도구는 직접적인 관제탑 소프트웨어가 아니라, 후보 조치 수가 작은 경우 외부 MILP 정확 비교에 활용한다. 일반 형식(공식 문서):

$$
\min c^\top x,\qquad L\le Ax\le U,\quad l\le x\le u,\quad x_j\in\mathbb Z\ (j\in\mathcal I).
$$

x는 의사결정 변수 벡터, c는 비용계수, A는 제약 행렬, L/U 및 l/u는 하·상한, I는 정수 변수 인덱스 집합이다. TAKT에서 가격표와 자원 경합이 명시된 소형 문제에 대해서만 활용한다. 비선형 생산 정지 효과를 선형 가산 점수라고 간주하지 않으며, 반드시 공동 대안 또는 작은 상태 전이를 명시적으로 인코딩한다. optimal 상태와 time-limit에 얻은 feasible 해는 분리한다. 사용한 수치 허용오차, solver 버전, 최적성 gap 및 재검산 결과를 보관한다.

## 7. (c) 수치와 KPI를 옮길 수 있는 범위

아래 표는 앞 자료를 실제 4PL 경보·운송비 가중치의 출처로 잘못 사용하는 것을 방지하기 위한 요약이다.

| 외부 값 또는 범위 | 재사용 가능한 의미 | 사용할 수 없는 의미 | 근거 URL |
|---|---|---|---|
| 자동차 제품 28,049개, 12노드, 11아크, 14일 | BOM·생산·재고 구조 크기 | TAKT의 교통 지연 확률, 라인 손실 단가 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| Air Liquide v2 1–8 트레일러/운전자, 50–300 고객, 1주–1개월 | 복수 여행·근무시간·서비스 강제 제약의 시험 규모 | 우리 29대 자동차 배차의 표준 규모 또는 €/틱 단가 | https://roadef.org/challenge/2016/en/sujet.php |
| DIMACS 1,040개 중 공식 infeasible 2 | 제약·비용·불능 판정 회귀 테스트 | 1,040건의 실제 자동차 예외 사건 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 새로운 IRP 270개, 10–200 고객, 최대 12기간 | 비정상 수요와 계획 기간 스트레스 후보 | 실제 파일 사용 승인 또는 자동차 공정 손실 측정 | https://doi.org/10.1016/j.ejor.2023.08.010 |
| Greif rho=200/400, h=0.02–0.10 | 합성 결품비 민감도 및 기대비용 정책 비교 | 자동차 특송 운임 배수·라인정지비 | https://arxiv.org/html/2402.04463v1 |
| PRIMA 1,350개, 5/20/35분 urgency | 동적 주문 공개 및 경합 조건 변화 | 예외별 생산 연속성의 산업 실측 임계값 | https://doi.org/10.1007/978-3-319-25524-8_16 |
| DPDP replication당 360 주문 | 동일 주문 스트림 replay | 정책별 차량 상태가 외생 공통 데이터라는 가정 | https://data.mendeley.com/datasets/5h526jk8j9/1 |

CEVA 고객별 실시간 예외 심각도, 승인금액, 공장별 시간당 정지비, 표준 대비 긴급운송 운임, 회피된 생산 손실의 실제 분포, 차량 우선순위 점수 및 로그가 연결된 공개 데이터: **not found**. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Hyundai Asan, BMW Spartanburg 각각에 대응하는 공개 실운영 데이터셋으로 위 자료를 주장하지 않는다. 기존 Q130 일반 보고서의 공개 운영 사례는 개념 근거로 유지하되 이 보고서의 독립 검증 데이터와 구분한다.

## 8. (e) TAKT의 재현 패키지 설계 — benchmark-first

### 8.1 시험군과 동결된 비교 조건

아래 계획은 공개 대회의 native 검증과 내부 시스템 효과 검증을 연결하는 제안이며 실행 결과가 아니다.

| 단계 | 개발/기준 | 봉인 검증 | 통과 기준 |
|---|---|---|---|
| R0 자료 취득 | D1/D2/D3/D5/D7/D8/D10 원본 확보와 허용조건 기록 | 원본 체크섬·버전으로 재수집 | 원본과 변환본의 식별·라이선스가 분리됨 |
| R1 원본 산식 | DIMACS small의 일부, Air Liquide A | DIMACS large 및 공식 불능 두 건, 과거 공개되지 않았던 X(현재 공개; checker 호환 확인 후) | 원본 checker의 feasibility와 비용에 일치 |
| R2 재고 전이 | Stockpyl 소형 결정적 예제, D1의 유효한 BOM 연결 일부 | D1의 나머지 하류 제품 또는 분리 가능한 구조, 나머지 수요 기간은 순차 검증 | 부품별 수량·입고 경계·배치 가능 수 일치 |
| R3 온라인 경합 | DPDP의 개발 replication, RinSim 낮은/중간 dynamism 일부 | 높은 dynamism 또는 파일 ID로 사전에 봉인한 replication | 주문 공개 전 조회 없음, 동일 외생 스트림, 계산시간 기록 |
| R4 경제 충돌 | Greif native Mean/SAA/ML-CO 중 라이선스와 실행 가능한 기준; 소형 열거 | 다른 수요 패턴과 결품비 민감도, 고정 seed | 기준 비용 재현, 학습/평가 분리, 실패 패턴 공개 |
| R5 자동차 종합 | TAKT EU-LEIPZIG 봉인 기준판과 별도 개발 seed | Spartanburg 및 가능하면 Asan의 기존 미사용 외생 충격·시드 | 기존 판정 계약의 총비용·정시율·정지·법규·막힌 작지 조건 충족 |

D1은 하나의 공개 생산망이므로 분리 가능한 구조가 있는지 확인 전에는 노드 홀드아웃을 독립 공장 검증이라고 부르지 않는다. D2 X는 과거 대회 숨은 세트였으나 현재 공개되어 있어 오늘날 진정한 블라인드 데이터는 아니다. 개발자가 보지 않게 별도의 manifest로 봉인하고, 과거 공개 결과를 보았으면 그 사실을 기록한다. Spartanburg 역시 이전 연구에 사용했을 수 있으므로 프로젝트에서 이미 튜닝한 판/시드를 단지 이름만 바꿔 held-out이라 부르지 않는다. 기존 판정 계약 우선이며 이 보고서의 판 선택은 제안이다. 근거: https://roadef.org/challenge/2016/en/instances.php ; https://arxiv.org/html/2402.04463v1 ; https://data.mendeley.com/datasets/5h526jk8j9/1

정적 원본을 TAKT로 가져올 때 우선 route-fixed/inventory-fixed 모드를 사용해 비용과 제약만 비교한다. 차이를 발견하면 정책을 실행하기 전에 원본 파서를 검증한다. native mode의 결과와 transfer mode의 결과를 한 BKS 표로 합치지 않는다.

### 8.2 공통 비교 팔(제안)

현행 배차를 그대로 유지한 P0가 항상 1차 기준이다. 이후 동일한 후보·관측·제약에서 다음 팔을 비교한다.

| 팔 | 계산/결정 방식 | 공개 자료의 역할 |
|---|---|---|
| P0 | 현재 켜진 TAKT 배차 | 실제 봉인 비교 기준 |
| P1 | 재고 하한/부족시각 우선, 합법 후보 중 운송비 최소 | D2/D3의 결품금지형을 좁은 조건에서 참조 |
| P2 | 1기간 기대 결품/재고 비용 감소 대 경로 증분비, 독립 방문 prize | D5의 소형 문제에서 대조 |
| P3 | 공동 운송 후보의 생산 정지·발생 지각·운송·재고 차이를 평가 | D1 BOM + D5 비용 충돌을 연결한 신규 TAKT 가설 |
| P4 | P3와 동일 후보이되 생산 서비스 강제 제약 및 운송비 최소 | D2/D3 hard-service 대비 실험 |
| O-exact | 작은 사례의 모든 합법 대안을 열거하거나 HiGHS로 독립 최적화 | 동일 정보와 명시된 상태에서 정확 기준 |
| O-hindsight | 미래를 아는 사후 oracle | 학습용/진단용 상계·후회량 비교, 실시간 입력 사용 금지 |

P1–P4에서 법규·도크·용량의 제약은 동일해야 한다. P2의 독립 prize가 여러 부품 보완성으로 실패하는지 P3와 비교한다. P4에서 서비스 제약이 infeasible이면 상태 및 원인을 기록하고 사전 정의한 위기대응 fallback으로 전환한다. 불능 상태를 성공으로 계산하지 않는다.

### 8.3 원본과 공통 평가 장부의 분리

질문의 프로젝트 정의에서 H는 실행 종료 경계, t는 30초 틱, p는 생산 노드, j는 작지, d_j는 due tick, C_j는 완료 tick(미완료면 +∞), q_j는 작지 수량, r_j는 단위 지각비[CU/(개·틱)], c_p는 정지비[CU/틱]다. Z_pt는 해당 틱에 수요가 있고 자재 부족으로 배치를 시작하지 못한 실제 엔진 지표(원래 장부 정의를 그대로 사용)다.

$$
J_{\rm stop}=\sum_{t=0}^{H-1}\sum_p c_p Z_{pt}.
$$

원래 지각 장부:

$$
J_{\rm late,old}=\sum_{j:C_j\le H}r_j q_j[C_j-d_j]_+.
$$

발생분을 종료시점까지 포함하는 보조 지각 장부(질문 정의의 대수적 확장, 자동차 표준 수식 아님):

$$
J_{\rm late,accrued}=\sum_{j\in\mathcal J_H}r_j q_j[\min(C_j,H)-d_j]_+.
$$

J_H는 H까지 이미 발행되어 해당 장부의 지각 대상이 되는 주문 집합이다. 원래 작지 수량 전부에 완료 지각을 부과하는 의미를 유지한 보정이다. 부분 완료 수량별로 비용을 계상하는 모델을 도입한다면 다른 회계 정책이므로 별도 실험이 필요하다. 미완료가 이후 발생시킬 미래 비용은 보정 장부의 범위 밖이며, tail 시뮬레이션을 하는 경우 별도 지표로 보고한다.

$$
J_{\rm native\ TAKT}=J_{\rm stop}+J_{\rm late,old}+J_{\rm freight}+J_{\rm hold},\quad
J_{\rm common}=J_{\rm stop}+J_{\rm late,accrued}+J_{\rm freight}+J_{\rm hold}.
$$

J_freight는 프로젝트의 임금, 연료, 감가상각 및 해당 차량비 전부(원래 장부의 다른 비용 계정이 있다면 그대로 유지), J_hold는 보유비. 모든 계정의 누락과 중복을 확인한다. 정지에 의한 생산 차질과 지각이 같은 경제 손실을 이중 가격화하는지 계약상 별도 확인하되, 외부 데이터에 없는 계수를 추정하지 않는다. 두 장부의 총비용과 분해를 병렬 출력한다.

질문의 OTIF(작지 정시율) 정의:

$$
OTIF_H=\frac{\sum_{j:0\le d_j<H}\mathbf1\{C_j\le d_j\}}
{\#\{j:0\le d_j<H\}}.
$$

분모는 사전 고정된 run-due cohort이며 완료된 작지만으로 줄이지 않는다. 기존 엔진의 종료 틱 포함 여부가 다르면 동일 경계를 계약에 명기한다. 분모 0이면 NA. 원본 대회와의 비교에는 원래 J_IRP, LR, G를 각각 사용하고, 공통 장부로 대회 순위를 소급 재작성하지 않는다. H=24,780틱이라는 프로젝트 내부 Leipzig brief의 값은 약 8.6일에 해당하며 외부 데이터의 기간과 동일하지 않다. 프로젝트 원문은 질문 및 내부 00-PROJECT-BRIEF.md로, 외부 산업 실측치가 아니다.

### 8.4 동시 예외의 작은 반례 — 독립 정답이 있는 검증

기존 일반 보고서의 fixture들을 다시 늘어놓는 대신, 데이터 변환과 hard/soft objective 차이를 검출하는 네 테스트를 추가한다. 아래 숫자는 모두 의도적으로 선택한 합성 단위다. 실험을 시행한 결과가 아니다.

| ID | 입력 | 기대 정답/실패 판정 |
|---|---|---|
| E1 rounding | DIMACS 좌표 (0,0),(1,1). 1대 왕복, 보유비 0 | 한쪽 반올림 비용 1, 왕복 2. 실거리 2sqrt(2)와 혼합하면 실패 |
| E2 hard vs soft | 단일 품목 2고객, 각각 재고 0/수요 1. 한 차량이 단 1개만 배송 가능. A 공급 운송비 2, B 5. 미충족 단위비 A=4, B=10 | 둘 모두 충족하는 hard 서비스는 infeasible. soft 목적: A 배송 2+10=12, B 배송 5+4=9, 미배송 14. B 선택. 이 결과를 자동차 공장 일반 비용으로 전용하지 않음 |
| E3 시간 경계 | 사건은 tick 2에 발생, 저장소 수신 tick 6, 예외 결정 tick 4. 두 파일은 tick 4까지 동일한 관측, tick 6 입고량만 다름 | tick 4의 후보 및 선택이 두 파일에서 같아야 함. 서로 다르면 미래 정보 사용 또는 상태 캐시 오류 |
| E4 backlog/정지 분리 | 한 배치에 A·B 각 1개, 모두 0, 같은 시점에 부족. 1개의 A 배송만 먼저 가능, B는 이후. 배치 시작 조건은 둘 모두 존재 | A 배송이 A의 미충족량을 줄여도 B가 없으면 생산 정지는 제거하지 못함. 가산 prize로 정지 이득을 허위 계산하면 실패 |

E1은 공식 DIMACS 거리 정의, E2는 D2/D3 강제제약과 D5 결품비용 목적을 이용한 계산 가능한 변형, E3은 관측시각 규약, E4는 D1의 BOM 구조를 단순화한 제안이다. 출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://arxiv.org/html/2402.04463v1 ; https://ref.gs1.org/epcis/ObjectEvent ; https://data.mendeley.com/datasets/pr3sdy5vp3/1

E2의 가정에서 트럭을 A/B 중 하나에만 배정하며 제시된 비용 외 0으로 둔다. E4는 배치에 투입할 때의 동일 시각 경쟁과 예약·입고 처리 순서를 엔진 명세대로 고정한다. 이 네 가지의 기대값이 맞지 않으면 본판 성능 시험 전 파서·목적·관측 경계를 고친다.

### 8.5 재현 패키지의 최소 구성(제안)

자료를 무조건 기존 소스 저장소에 통째로 커밋하라는 지시가 아니다. 이용조건이 확인된 자료만 보존·배포하고 권리 불명확 자료는 URL·버전·해시 및 별도 취득 방법으로 남긴다. 이번 보고서는 지정된 Markdown 파일 외에 어떤 코드를 작성/수정하지 않는다.

~~~text
benchmark-manifest.json
    source_id, title, authors, year, source_url, doi,
    version, retrieved_at, license_code, license_data,
    file_sha256, file_bytes, native_time_unit, quantity_unit,
    native_objective, known_issue, acquisition_status
split-manifest.json
    train_ids, validation_ids, heldout_ids,
    prior_use, source_family, blocked_after_seal
adapter-manifest.json
    raw_hash, adapter_commit, transform_hash,
    source_columns, event_order, unit_rules, rounding_rules,
    missing_values, synthetic_fields
run-manifest.json
    engine_commit, board_hash, seed, exogenous_event_hash,
    policy_id, parameters_hash, solver_version, threads,
    cpu, time_budget_ms, horizon, cost_ledger_version
events.jsonl
    event_id, source_event_id, event_tick, available_tick,
    decision_tick, observed_version, forecast_version
decisions.jsonl
    decision_id, snapshot_hash, known_information_hash,
    candidates, feasible_flags, rejected_reasons,
    predicted_cost_by_component, selected_plan, runtime_ms
outcomes.csv
    seed, policy, feasible, stopped_ticks, corrected_late,
    original_late, outstanding_due, OTIF_num, OTIF_den,
    route_cost, holding_cost, total_old, total_common,
    native_metric, native_checker_status, bounds, gap
~~~

이 재현 원장의 근거는 대회의 seed·실행시간·결과파일 규격과 Greif의 고정 검증/평가 데이터 분리, Stockpyl 상태 출력 및 GS1 관측시각 구분이다. 출처: https://roadef.org/challenge/2016/en/qualification.php ; https://arxiv.org/html/2402.04463v1 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://ref.gs1.org/epcis/ObjectEvent

D1의 14일 원본에서 기간을 임의로 30초 단위로 늘리는 변환, D8의 다른 정책 차량 상태를 빼는 변환, D3에 BOM을 인공 추가하는 변환을 모두 manifest에 명시한다. 원본을 변경한 파일은 원본 DOI로만 표시하지 않고 새로운 변환 버전을 갖게 한다.

### 8.6 짝 비교, 사후 oracle과 반증 조건

공개 데이터에 붙은 시드는 복원 가능성을 돕지만 동일 seed를 사용한다는 것만으로 정책 간 같은 외생 사건이 자동 보장되지는 않는다. 주입 사고·수요·도로 충격을 정책의 난수 호출 순서와 분리한 고정 외생 표로 보존한다. 관측 시점에 따른 난수 공개는 유지한다. 기존 Q130 보고서의 paired-run 원칙과 프로젝트 판정 계약을 따른다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q130/webgpt.md

제안: held-out 독립 seed 30쌍을 출발점으로 삼되 검정력 보장 숫자가 아니라 사전 pilot의 짝 분산과 최소 의미차이로 n을 확정한다. 이미 승인된 연구 계약이 있으면 그 값이 우선이다. 같은 실행시간과 계산자원 제한을 두며 timeout을 제외하여 유리한 표본만 남기지 않는다.

$$
D_i=J_{\rm common}^{P3}(i)-J_{\rm common}^{P0}(i),\quad
\bar D=\frac1n\sum_iD_i,\quad
s_D^2=\frac1{n-1}\sum_i(D_i-\bar D)^2.
$$

독립 짝 및 적절한 평균 정규 근사를 전제로 평균차의 95% 양측 구간은

$$
\bar D\pm t_{n-1,0.975}\frac{s_D}{\sqrt n}.
$$

비용 양수인 기준에서 상대 변화는 각 짝 D_i/J_i(P0), OTIF 변화는 퍼센트포인트로 따로 계산한다. 작은 exact 문제에서는 다음과 같은 후회량을 사용한다.

$$
R=J(a_{\rm policy})-J(a_{\rm exact}),\qquad
G_{\rm exact}=100 R/J(a_{\rm exact})\quad(J(a_{\rm exact})>0).
$$

a_exact는 동일 정보, 목적, 후보, 실행 가능 조건에서의 정확 해일 때만 사용한다. 후보/미래 정보가 다르면 O-hindsight로 명시한다. 최소화 문제에서 같은 조건의 정확 해보다 정책 비용이 낮게 나온다면 통상 비용, 제약, 최적성 판정 중 하나의 불일치이므로 조사한다. BKS가 최적값이라고 증명되지 않았으면 R을 정확 regret이라고 부르지 않고 BKS 차이라고 표기한다. 방법의 참조: https://arxiv.org/html/2402.04463v1 (§6.3) ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

| 반증 조건 | 무엇을 무효화하는가 |
|---|---|
| D3의 알려진 불능 문제를 feasible로 판정하거나 원본 checker와 비용이 불일치 | native 파서/제약/비용 구현의 정확성 |
| D1에서 품목별 잔차가 발생하거나 BOM에서 빠진 부품으로 배치 시작 | 생산 연속성을 정량 비교할 기초 모형 |
| D8/E3에서 미래 주문 또는 타 정책 차량 상태를 조회 | 온라인 정책으로서의 비교 결과 |
| E2에서 비용형과 hard-service형 결과를 동일해야 한다고 강제 | 목적/계약 구분 |
| E4의 보완성을 무시해 P2가 항상 최적이라는 주장 | 독립 가산 점수의 일반적 최적성 |
| held-out에서 정지·정시율·총비용이 사전 허용폭을 넘어 악화 | 해당 목적과 사용조건에서 신규 정책 채택 |
| 원래 지각 장부로만 개선, 발생분 포함 장부에서 개선 사라짐 | 기존 총비용 우월성 주장, 평가 재검토 |
| 원본 하한/상한, solver 상태, 데이터 버전을 혼용 | 재현과 비교의 타당성 |
| 법규 위반·이중 배정·음수 실재고·새로 막힌 작지가 판정 계약을 위반 | 평균 비용 개선과 관계없이 실행 가능성 |
| CI가 기준을 가로지르거나 표본 부족 | 개선 또는 비열화의 증명 실패. 무효가 입증된 것과 구분 |
| 복수 차량·실제 계산시간을 도입하면 제한을 넘기며 fallback도 기준을 못 맞춤 | 해당 온라인 예산에서의 실용성 |

## 9. 획득 우선순위·접근 실패·라이선스 판단

| 우선 | 자산 | 현재 판단 |
|---:|---|---|
| 1 | D1 Mendeley 자동차 BOM | CC BY 4.0 명시, 직접 적합한 구조. 원본 XLSB 검사부터 |
| 2 | D3 DIMACS IRP | checker와 공식 결함 목록이 있어 비용·실행 가능성 검증에 유용. 권리 및 ZIP/실행 확인 필요 |
| 3 | D2 Air Liquide | 생산 서비스 대용 제약과 실제형 차량 운영. checker 버전·라이선스 확인 필요 |
| 4 | D8 Jeong–Chae | CC BY 4.0, 순차 주문 스트림. currOrder의 해석과 나머지 상태 분리 |
| 5 | D10 Stockpyl + D11 HiGHS | MIT로 확인된 독립 계산 도구. 작은 상태/정확해 oracle로 우선 |
| 6 | D5 InferOpt_DSIRP | MIT 코드와 공개 연구 결과. 데이터 파생권리와 Gurobi 라이선스 확인 후 재현 |
| 7 | D7 RinSim | Apache-2.0 엔진, 연구 패키지 DOI 확인. Zenodo 레코드 접근 및 별도 권리 확인 필요 |
| 8 | D6 HGS-IRP, D4 신형 인스턴스 | 공개 소스·논문은 확인; 명시 라이선스 및 전체 데이터 파일 확인 전 통합 금지 |
| 9 | D9 OpenEPCIS | 관측 이벤트 시간·스키마의 합성 부하/회귀 테스트. 비용 효과 검증 자료는 아님 |

이번 조사에서 출판사 일부 전문 열기가 403, DIMACS 직접 열기 및 GitHub issue 페이지 일부가 cache miss, AXIOM 데이터 사이트가 timeout, PRIMA Zenodo 레코드 직접 조회가 실패했다. ROADEF와 PRIMA의 공개 PDF 텍스트는 열어 확인했으나 해당 PDF 페이지 이미지 요청은 cache miss로 실패했다. 따라서 필요한 수치나 명세는 확인한 원문 본문/공식 색인에 한정하고, 미확인 전문의 수식·실제 파일 상태·개별 라이선스를 추정하지 않았다. 공개 자료의 byte-level 해시, 라이선스 파일 직접 검사(해당 라이선스의 저장소 표시와 README 확인을 제외), 외부 코드 실행 및 버그 재현은 아직 하지 않았다.

사용자가 제공한 문제의 실제 4PL 운영 로직을 담은 전체 공개 실행 패키지, 실제 예외별 순위 정답, OEM별 정지 손실과 긴급 운임이 쌍으로 연결된 레코드, 정책을 바꾸었을 때의 반사실 현장 결과, 해당 산업 전체의 공통 최적 페널티: **not found**. 이 근거 공백 때문에 직접 산업 타당성 판정과 합성 문제에서의 알고리즘 정확성 판정을 구분한다.

## 10. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 우리 사례에서 달라지는 점 | 지원 원문 URL |
|---|---|
| 자동차 BOM을 임의 생성한 구조만으로 검증하지 말고 실제 산업 연구의 공개 12노드·다층 제품 구조를 추가 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 생산 서비스 강제형과 비용형을 분리하고, 공개 checker로 제약 및 운송 장부를 먼저 검증 | https://roadef.org/challenge/2016/en/instances.php ; https://roadef.org/challenge/2016/en/sujet.php ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 실행 불능 두 문제, 용량 반올림 차이, BKS 누락을 회귀 시험에 명시 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 기대 결품 회피비와 경로비를 결합한 공개 정책을 비교하되 단일 상품/차량을 넘어서는 주장은 별도 검증 | https://arxiv.org/html/2402.04463v1 ; https://github.com/tonigreif/InferOpt_DSIRP ; https://doi.org/10.1016/j.ejor.2025.11.021 |
| 동적 주문 데이터는 공개 시각 기준으로 재생하고 타 정책 차량 상태를 외생 입력에서 제거 | https://doi.org/10.5281/zenodo.27364 ; https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://ref.gs1.org/epcis/ObjectEvent |
| 재고·BOM 전이와 소형 정확 후보는 외부 독립 엔진으로 대조 | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://ergo-code.github.io/HiGHS/stable/ |
| 신규 비정상 수요 자료는 권리·파일 검증 후 held-out에 추가하고 학습/평가를 분리 | https://doi.org/10.1016/j.ejor.2023.08.010 ; https://arxiv.org/html/2402.04463v1 |
| actual 4PL 정답 로그가 없으므로 원래 장부와 발생 지각 보정 장부 및 반사실 원장을 내부 생성 | 질문의 장부 정의 및 대수적 도출; 실제 공개 4PL 원장 URL: not found. 비교 구조 참고 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q130/webgpt.md ; https://arxiv.org/html/2402.04463v1 |
