---
id: Q131-webgpt-data
question_id: Q131
domain: logistics
source: webgpt-data
title: MMOG/LE 의 용량 계획 · 위기 관리 문항과 보고된 효과의 근거 수준
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q131 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q131 · MMOG/LE의 용량계획·위기관리: 공개 데이터 · 벤치마크 · 오픈소스 관점

- 조사 기준일: 2026-11-29
- 범위: MMOG/LE의 capacity planning 및 crisis/contingency management를 검증할 수 있는 공개 데이터, 벤치마크 인스턴스, 오픈소스 구현, 재현 패키지, 대회 자료
- 제외 원칙: 기존 research-loop/results/Q131/webgpt.md에 이미 정리된 일반 MMOG/LE 개요, 자동차 공급망 네트워크 데이터, Stockpyl·OR-Tools 설명은 반복하지 않는다. 그 파일에서 확인한 기준·수치와 연결되는 부분만 짧게 참조하고, 새로 추가되는 재사용 자료에 집중한다.
- 판정 원칙: 공개 접근 가능성, 오픈 라이선스, 원자료 공개, 실험 재현 가능성은 서로 다른 속성이다. 다운로드가 된다는 이유만으로 상업적 재사용 권리가 있다고 보지 않는다. 라이선스·파일 크기·표본 수가 출처에 없으면 추정하지 않고 **not found**로 표시한다.

## 1. 결론 요약

1. **MMOG/LE 효과를 직접 재현하는 공개 데이터셋은 not found.** AIAG가 제시하는 프리미엄 운송비 85% 감소 및 재고 최대 60% 감소를 MMOG/LE 평가점수, 기업별 전후 실적, 비교군, 기간, 운송량·매출 분모와 연결해 재분석할 수 있는 공개 원자료·코드·재현 패키지는 찾지 못했다. AIAG 발표자료와 QAD 사례는 관찰 사례이지 통제된 효과 추정치가 아니다. [S1][S2][S3][S4]

2. **가장 직접적인 운송·재고 통합 벤치마크는 ROADEF 2016과 Renault IRP다.** ROADEF는 재고·차량·운전자 제약을 함께 다루고, Renault는 71개 실제 산업용 다품목 재고경로 인스턴스와 해법을 공개한다. 다만 두 자료 모두 우리 시뮬레이터와 목적함수·산업·시간 해상도가 다르며, 데이터 라이선스가 명확하지 않다. [S5][S6][S7][S8][S9][S10][S11][S12]

3. **동적 배차 검증에는 ORTEC의 EURO/NeurIPS 2022 대회 자료가 유용하다.** 실제 운영에서 유래한 동적 차량경로 문제와 361개 인스턴스를 제공하지만, 데이터는 CC BY-NC 4.0이므로 상업 제품에 넣거나 재배포하는 용도로는 부적합하다. [S13][S14][S15]

4. **생산 용량계획은 자동차가 아닌 제조 데이터로 부분 검증할 수 있다.** 음료 생산의 92개 lot-sizing 인스턴스와 정제 포장 공정의 다단계 capacitated lot-sizing 데이터가 있다. 두 자료는 설비 용량·로트·재고·backorder의 제약식을 검증할 수 있지만, 공급업체·트럭·긴급운송·자동차 BOM 네트워크를 검증하지는 못한다. [S23][S24][S25][S26]

5. **위기 전파에는 일본 대지진 실증 재현자료와 GSCPI를 보조적으로 쓸 수 있다.** 전자는 공급망 연결망을 통한 충격 전파, 후자는 월별 글로벌 공급망 압력의 거시적 변화를 보여준다. 둘 다 30초 단위 차량 도착·라인 정지·프리미엄 운송비를 직접 검증하는 자료는 아니다. [S31][S32][S33][S34]

6. **공개 데이터로 확인할 수 있는 것은 방법의 구성요소이지 MMOG/LE의 절감 효과가 아니다.** 공개 벤치마크는 용량제약, 재고 균형, 운전자 제약, 동적 요청, 충격 전파의 정확성을 시험할 수 있다. MMOG/LE 도입으로 프리미엄 운송비가 평균 85% 줄거나 재고가 60% 줄어든다는 인과효과는 별도의 기업 패널·비교군·전후 원장 데이터 없이는 검증할 수 없다.

## 2. MMOG/LE 기준을 재사용 가능한 증거 문제로 바꾸기

### 2.1 기준이 요구하는 운영 능력

기존 일반 조사에서 확인한 V6 기준 중 이 보고서와 직접 연결되는 부분은 다음과 같다. 아래는 기준의 문구를 그대로 옮긴 것이 아니라, 공개 데이터로 검증할 수 있는 운영 능력으로 재표현한 것이다.

| 기준 영역 | 기준이 요구하는 운영 능력의 요지 | 공개 증거로 시험할 수 있는 부분 | 공개 데이터만으로 입증하기 어려운 부분 |
|---|---|---|---|
| 생산·용량계획: 3.2.2.1, 3.2.2.2 | 고객 수요·생산계획을 실제 설비·인력·자재·공급·물류 용량과 대조하고, 부족·변경을 관리하는 계획 절차 | 용량 부하, 병목, 생산 로트, 재고, backorder, 운송능력의 수학적 일관성 | 특정 회사가 계획을 실제로 실행했는지, 고객과 용량 부족을 언제 공유했는지 |
| 비상·위기관리: 2.5.1.1–2.5.2.2 | 위험 식별, 문서화된 비상계획, 책임·연락·대체 공급·복구 조치, 계획의 검토·시험 | 공급중단 시 재고 소진, 대체 공급, 경로 재설계, 복구시간, 서비스 손실 | 조직의 실제 연락·승인·에스컬레이션이 적시에 작동했는지 |
| 운송비·비효율 관리: 1.3.2.6 | 비정상 운송비와 물류 비효율을 식별하고 관리 | 표준 운송비 대비 긴급 운송의 추가비용, 긴급운송 빈도·수량 | 기업별 회계상 premium freight 분류가 서로 일치하는지 |
| 공급업체·고객 커뮤니케이션: 1.7.2.1–1.7.2.2, 6.9.1.1–6.9.1.2 | 수요·공급 변경, 위험, 대응계획을 관련 당사자에게 전달하고 확인 | 정보가 의사결정 전에 도착했는지, 정보 지연이 대응에 미친 영향 | 실제 메일·EDI·전화·승인 이력의 진위와 완전성 |

AIAG는 MMOG/LE를 자재관리 운영에 대한 평가·개선 가이드로 제공한다. 이 가이드가 특정 최적화 알고리즘, 특정 용량계획 수식, 또는 프리미엄 운송비 절감률을 보장하는 것은 아니다. 전체 평가 질문의 정확한 문구는 라이선스가 적용되는 가이드에서 확인해야 한다. [S1]

AIAG의 공개 혜택 자료에는 용량계획·위기대응과 관련된 기업 사례가 있지만, 이는 평가기준의 존재와 개선 사례를 보여주는 자료이지, 독립적으로 재현 가능한 표준 벤치마크가 아니다. [S2]

### 2.2 의사결정과 수량의 운영적 정의

MMOG/LE는 절차·운영체계 평가 기준이다. 시뮬레이터에서 검증하려면 그 기준을 실제로 선택할 수 있는 결정과 수량으로 바꿔야 한다.

**A. 용량계획 결정**

시점 \(t_0\)에서 계획 담당자가 기간 \(t\)마다 자원 \(r\)에 배정할 생산량 \(x_{i,t}\), 셋업 여부 \(y_{i,t}\), 외주·대체 생산량, 공급량, 운송 용량을 정하는 결정으로 정의한다.

- 계획 기간: shift/day/week 등 계획 단위와 시뮬레이터의 30초 tick을 분리한다.
- 생산 자원: 설비, 작업자, 라인, 금형, 포장, 창고, 도크, 공급업체, 트럭을 별도 자원으로 구분한다.
- 부하: 계획 생산량에 단위당 공정시간과 셋업시간을 곱해 산출한다.
- 가용 용량: 교대시간에서 계획 정비·비가동·휴식·기타 예약을 차감한다.
- 결정의 정보 컷오프: \(t_0\) 시점에 실제로 관측·수신된 수요예측, 주문, 재고, 확정 입고, 생산 캘린더, 설비 상태, 공급업체 확약만 허용한다.

**B. 위기관리 결정**

위기 이벤트가 관측된 시점 \(t_0\)에서 다음 중 무엇을 할지 선택하는 결정으로 정의한다.

- 안전재고·가용재고 배분
- 대체 공급업체·대체 공장·대체 생산라인 선택
- 트럭·운송경로·운송수단 변경
- 긴급운송 실행
- 생산순서·로트·작업지시 우선순위 변경
- 고객·공급업체 통보와 승인 요청
- 정상 공급으로 복귀하는 시점 및 조건 결정

위기 이벤트는 최소한 다음 필드를 가져야 한다.

| 필드 | 정의 |
|---|---|
| event_id | 위기 이벤트 고유 ID |
| affected_node / item | 영향받는 공급업체·공장·품목 |
| valid_from / valid_to | 사건이 실제로 영향을 미치는 시간 구간 |
| observed_at | 시뮬레이터 또는 담당자가 사건을 알게 된 시점 |
| severity | 공급량·용량·운송시간 등에 미치는 영향 |
| confidence | 정보의 확실성 |
| source | 공급업체 통보, 센서, 공공 지표 등 출처 |
| action_time | 실제 대응 조치가 선택·승인된 시점 |

핵심은 **valid time과 observed time을 구분하는 것**이다. 예를 들어 공급업체 장애가 10:00에 발생했더라도 담당자가 10:30에 통보받았다면 10:00부터 알고 있었던 것처럼 정책에 입력하면 안 된다. 모든 정책은 \(observed\_at \leq t_0\)인 정보만 사용해야 한다. 미래의 실제 수요, 실제 도착시간, 사후에 밝혀진 장애 원인은 의사결정 입력에서 제외한다.

### 2.3 표준적인 수량 정의와 식

아래 식은 MMOG/LE가 직접 규정하는 공식이 아니라, 공개 lot-sizing·inventory-routing 문헌과 시뮬레이터 검증을 위해 사용하는 운영 정의다. 용량제약 로트사이징은 Karimi, Fatemi Ghomi, Wilson(2003, *Omega* 31(5), 365–378)의 리뷰를, 재고경로 문제는 Coelho, Cordeau, Laporte(2014, *Transportation Science* 48(1), 1–19)의 분류를 참고한다. [S45][S46]

**용량 부하와 가동률**

\[
L_{r,t}=\sum_i p_{i,r}x_{i,t}+\sum_i s_{i,r}y_{i,t}
\]

\[
U_{r,t}=\frac{L_{r,t}}{C_{r,t}}, \qquad
G_{r,t}=\max(0,L_{r,t}-C_{r,t})
\]

- \(L_{r,t}\): 기간 \(t\)의 자원 \(r\) 부하, 분 또는 시간
- \(p_{i,r}\): 품목 \(i\) 한 단위의 자원 \(r\) 사용시간, 분/개
- \(x_{i,t}\): 기간 \(t\)의 생산량, 개
- \(s_{i,r}\): 품목 \(i\) 셋업에 필요한 자원시간, 분
- \(y_{i,t}\): 셋업 실행 여부, 0 또는 1
- \(C_{r,t}\): 계획 정비·휴식·비가동을 제외한 가용 용량, 분
- \(U_{r,t}\): 가동률, 무차원
- \(G_{r,t}\): 용량 초과분, 분

가용 용량은 단순히 설비의 명목 속도로 두지 않는다.

\[
C_{r,t}=\text{scheduled time}-\text{planned maintenance}
-\text{planned downtime}-\text{reserved time}
\]

**다품목 capacitated lot-sizing의 기본형**

\[
\min \sum_{i,t}
\left(h_i I_{i,t}+\pi_i B_{i,t}+f_i y_{i,t}\right)
\]

제약은 다음과 같이 둘 수 있다.

\[
I_{i,t}-B_{i,t}
=I_{i,t-1}-B_{i,t-1}+x_{i,t}-d_{i,t}
\]

\[
\sum_i p_{i,r}x_{i,t}+\sum_i s_{i,r}y_{i,t}
\leq C_{r,t}
\qquad \forall r,t
\]

\[
x_{i,t}\leq M_{i,t}y_{i,t}
\]

- \(I_{i,t}\): 기간 말 가용재고, 개
- \(B_{i,t}\): 기간 말 미납·backorder, 개
- \(d_{i,t}\): 독립 수요, 개
- \(x_{i,t}\): 생산량, 개
- \(h_i\): 단위·기간당 재고 보유비용, 통화/(개·기간)
- \(\pi_i\): 단위·기간당 backorder 비용, 통화/(개·기간)
- \(f_i\): 셋업 비용, 통화/회
- \(M_{i,t}\): 생산량 상한, 개

다단계 BOM에서는 하위 부품의 종속수요를 별도로 계산한다.

\[
d_{j,t}=d^{ind}_{j,t}+\sum_i b_{ji}x_{i,t}
\]

여기서 \(b_{ji}\)는 상위 품목 \(i\) 한 단위에 필요한 하위 부품 \(j\)의 수량이다. 이 제약이 있어야 조립 배치가 모든 필수 부품을 동시에 요구하는 상황을 표현할 수 있다.

**재고경로(Inventory Routing Problem, IRP)**

\[
I_{i,t}=I_{i,t-1}+\sum_v q_{v,i,t}-d_{i,t}
\]

\[
\sum_i w_iq_{v,i,t}\leq Q_v
\]

\[
\min
\left[
\sum_{r\in R}c_r z_r+
\sum_{i,t}h_iI_{i,t}+
\sum_{i,t}\pi_iB_{i,t}
\right]
\]

- \(q_{v,i,t}\): 차량 \(v\)가 기간 \(t\)에 고객·공장 \(i\)로 운송한 수량
- \(w_i\): 품목 \(i\)의 차량 적재공간·중량 환산계수
- \(Q_v\): 차량 \(v\)의 용량
- \(z_r\): 경로 \(r\) 사용 여부
- \(c_r\): 경로의 차량·정차·거리 비용
- \(h_i\): 재고비용
- \(\pi_i\): 결품·backorder 비용

실제 IRP에는 고객별 최대·최소 재고, 차량 적재 제약, 방문 시간창, 배송일, 운전자 근무시간 등이 추가된다. Coelho et al.의 리뷰는 IRP가 재고관리·차량경로·배송일정을 통합하는 문제임을 정리한다. [S46]

**위기 대응시간**

Simchi-Levi et al.(2015, *Interfaces* 45(5), 375–390)은 Ford 공급망을 대상으로 공급망 노드의 중단이 운영성과에 미치는 영향을 먼저 계산하고, 그 후 위험확률을 고려하는 risk-exposure 접근을 제시했다. 이 접근은 위기 발생확률을 정확히 모르는 경우에도 어떤 공급업체·부품이 운영에 치명적인지 우선순위를 정할 수 있다는 점에서 우리 시뮬레이터에 적합하다. [S47]

시뮬레이터에서는 다음 지표를 별도로 정의한다.

\[
TTS_i(t)=\sup\{\tau\geq0:
I_i(t)+A_i^{confirmed}(t,t+\tau)
\geq D_i^{forecast}(t,t+\tau)\}
\]

- \(TTS_i(t)\): 품목 \(i\)의 현재 재고와 확정 입고만으로 수요를 버틸 수 있는 시간
- \(I_i(t)\): 현재 사용 가능한 재고
- \(A_i^{confirmed}\): \(t\) 이후 해당 구간에 도착한다고 확정된 입고
- \(D_i^{forecast}\): 의사결정 시점에 이용 가능한 수요예측의 누적량

\[
TTR_i=t_{recovered,i}-t_{observed,i}
\]

- \(TTR_i\): 사건을 관측한 시점부터 사전에 정의한 정상 서비스 수준으로 복귀할 때까지의 시간
- \(t_{recovered}\): 사전에 정한 복구 조건을 충족한 첫 시점

정상 서비스 수준을 예를 들어 기준 생산량의 95%로 정할 수 있지만, 그 임계값은 MMOG/LE 표준값이 아니라 실험계약에서 사전 등록해야 하는 로컬 정의다. \(TTR>TTS\)이면 기존 재고와 확정 입고만으로는 복구 전에 공급이 끊길 수 있으므로, 대체 공급·긴급운송·생산 조정이 필요하다는 신호다.

**프리미엄 운송비와 재고**

MMOG/LE 공개 페이지는 프리미엄 운송비 절감률을 제시하지만, 공개된 표준 공식이나 모든 기업에 공통으로 적용되는 분류 규칙은 찾지 못했다. 따라서 시뮬레이터에서는 다음처럼 증분비용으로 정의하는 편이 비교 가능하다.

\[
PF_{cost}=\sum_{e\in expedited}
\max(0,C^{actual}_e-C^{standard}_{lane(e),qty(e)})
\]

\[
PF_{share}=\frac{PF_{cost}}{C_{freight,total}}
\]

- \(C^{actual}_e\): 긴급 운송 이벤트 \(e\)의 실제 운송비
- \(C^{standard}_{lane,qty}\): 같은 출발지·도착지·수량에 대한 표준 운송비
- \(PF_{cost}\): 표준 운송 대비 추가로 지출한 프리미엄 비용
- \(PF_{share}\): 전체 운송비 중 프리미엄 운송비 비중

재고는 원재료·재공·완제품·운송 중 재고를 분리해 시간가중 평균 금액으로 측정한다.

\[
AvgInvValue=\frac{\Delta t}{H}
\sum_{t=1}^{H}\sum_{p,i}I_{p,i,t}c_i
\]

- \(I_{p,i,t}\): 공장 \(p\)에서 시점 \(t\)의 품목 \(i\) 재고수량, 개
- \(c_i\): 품목 \(i\)의 단위 평가액, 통화/개
- \(\Delta t\): 한 tick의 시간, 시간 또는 초
- \(H\): 전체 평가기간, 동일한 시간단위

재고 감소가 운송 중 재고의 증가나 공급업체 보유 재고의 이전으로만 발생했는지 확인하려면 공장 재고만 보지 말고 공급망 전체의 원재료·재공·완제품·운송 중 재고를 함께 집계해야 한다.

## 3. 공개 벤치마크·데이터셋·대회

### 3.1 운송·재고 통합 벤치마크

#### 3.1.1 ROADEF/EURO Challenge 2016 — Inventory Routing

- **논문:** Absi, Cattaruzza, Feillet, Ogier, Semet(2020), “A Heuristic Branch-Cut-and-Price Algorithm for the ROADEF/EURO Challenge on Inventory Routing,” *Transportation Science* 54(2), 313–329. Su, Lü, Wang, Qi, Benlic(2020), “A Matheuristic Algorithm for the Inventory Routing Problem,” *Transportation Science* 54(2), 330–354. [S8][S9]
- **얻는 방법:** ROADEF 공식 2016 Challenge 페이지에서 인스턴스 A, B, X 및 문제 설명·대회 규칙을 다운로드한다. [S5][S6][S7]
- **규모:** 공식 페이지는 A/B/X 세트와 다운로드 링크를 제공한다. 출판 논문은 20개 challenge benchmark instance를 다룬다. A 세트와 X 세트의 전체 인스턴스 수는 공식 목록에서 명확히 확인하지 못했으므로 not found. 아카이브 바이트 크기도 not found. [S5][S8][S9]
- **라이선스:** 인스턴스 재사용·상업적 재배포에 대한 명시적 데이터 라이선스는 not found. 대회 규칙은 참가 코드와 대회 운영을 다루지만, 현재 일반적인 오픈 데이터 라이선스가 부여된 것으로 확인되지 않았다. 권리 확인 전에는 내부 연구용으로만 취급한다. [S7]
- **무엇을 검증하는가:** 단일 제품의 산업용 가스 배송에서 고객 탱크 재고, 고객별 소비예측, 배송량, 차량·트레일러, 운전자 근무, 운전·휴식 관련 제약, 배송 시간창을 함께 고려하는 재고경로 문제다. 차량 경로만이 아니라 고객 재고가 언제 바닥나는지와 배송량을 함께 결정한다. [S6][S8][S9]
- **무엇을 검증하지 못하는가:** 자동차 다품목 BOM, 조립라인의 all-components-at-once 배치 시작, 공급업체에서 부품공장으로 이어지는 다단계 생산 네트워크, 프리미엄 운송비의 별도 회계, 생산라인 정지비용은 직접 포함하지 않는다.
- **재현상 장점:** 대회에서 A/B/X 세트를 나누어 사용했고 X는 대회 당시 숨겨진 평가 세트였다. 지금은 공개 인스턴스 페이지에서 접근할 수 있으므로, X를 잠금 평가 세트로 두고 A/B로 모델을 조정하는 방식이 가능하다. 단, 현재 공개된 X를 개발자가 이미 열어봤다면 실험 등록 시점부터 다시 hold-out으로 취급해야 한다.
- **결함·이식 조건:** 단일 제품의 가스 분배이며, 자동차 다품목·다공장·다단계 생산과 다르다. 문제의 목적함수도 우리 장부의 총비용과 같지 않다. 30분 단위의 대회 실행 제한과 우리 what-if 2분 예산은 직접 비교할 수 없다. 파일 크기·데이터 라이선스는 not found.

#### 3.1.2 Renault continent-scale inventory-routing dataset

- **논문:** Bouvier et al.(2023), “Solving a Continent-Scale Inventory Routing Problem at Renault,” arXiv preprint 2209.00412. 저널·학회 출판본은 not found. [S10]
- **데이터:** Zenodo 인스턴스 패키지 71개, 약 83.2 MB; 해법 패키지 약 13.8 MB. 논문은 Renault의 실제 returnable packaging 네트워크에서 15개 안팎의 depot, 약 600개 고객, 30개 품목, 21일 계획기간을 다룬다. 정확한 고객·depot 수는 인스턴스별로 다르다. [S10][S11][S12]
- **얻는 방법:** 인스턴스는 Zenodo DOI 10.5281/zenodo.8177237, 해법은 10.5281/zenodo.8177271, 코드는 GitHub의 InventoryRoutingLNS.jl에서 받는다. [S11][S12][S13]
- **라이선스:** 코드 저장소는 MIT 라이선스를 표시한다. Zenodo 인스턴스·해법 레코드는 공개 다운로드가 가능하지만 명시적인 데이터 라이선스는 not found. 공개 접근을 재배포·상업 사용 권리로 해석하지 않는다. [S11][S12][S13]
- **무엇을 검증하는가:** 여러 품목의 재고, 초과재고·부족재고 비용, depot-to-customer 경로, 차량·정차·거리 비용을 동시에 다루는 대규모 산업용 IRP다. 우리 시뮬레이터의 재고·배송·차량 비용 간 trade-off를 시험하기에 가장 직접적인 공개 자료 중 하나다. [S10]
- **수치와 전이 조건:** 논문은 71개 실제 인스턴스에서 제안 LNS가 초기 local-search 기준보다 평균 37%, route-based matheuristic보다 평균 18% 낮은 비용을 보고한다. 논문에서 환산한 연간 절감액은 각각 약 €11.8M, €5.89M이다. 이는 Renault의 returnable packaging 문제와 해당 비용함수에서의 알고리즘 간 비교이지, MMOG/LE 도입에 따른 프리미엄 운송비·재고 감소율이 아니다. [S10]
- **계산 조건:** 논문 실험은 인스턴스당 최대 90분의 계산과 대규모 서버 자원을 사용한다. 논문에 보고된 장비는 32 CPU 코어와 약 189 GB RAM 수준이다. 우리 시뮬레이터의 2분 what-if 제한과 직접 비교할 수 없다. [S10]
- **결함·이식 조건:** 빈 포장재의 역물류가 중심이므로 부품 inbound와 방향·재고 흐름이 다르다. 자동차 조립의 BOM·라인 정지·생산 로트는 없다. 논문에서 사용한 solver 구성은 Gurobi에 의존하므로, 코드가 MIT라는 사실만으로 논문 수치 전체를 오픈소스 solver만으로 재현할 수 있다고 보장할 수 없다. 저장소의 Project.toml에는 Gurobi·HiGHS·Clp가 선언되어 있으나, HiGHS로 논문 결과를 동등하게 재현했다는 증거는 not found. [S10][S13]

#### 3.1.3 EURO Meets NeurIPS 2022 / ORTEC Vehicle Routing Competition

- **논문·대회:** Kool et al.(2023), “EURO Meets NeurIPS 2022: A Multi-disciplinary Challenge for Learning in Combinatorial Optimization,” *Proceedings of Machine Learning Research* 220. [S14]
- **데이터:** ORTEC quickstart 저장소의 Git tree 기준 361개 instance 텍스트 파일, 약 190.8 MB, 100개 solution 파일이 확인된다. 파일 수와 크기는 2026-11-29에 저장소 tree에서 직접 집계한 값이다. [S15][S16]
- **얻는 방법:** 대회 웹사이트와 GitHub quickstart 저장소에서 인스턴스·베이스라인·평가 코드를 받는다. [S14][S15]
- **라이선스:** 코드 저장소는 MIT, 인스턴스 데이터는 CC BY-NC 4.0으로 표시되어 있다. 데이터에 비상업 조건이 있으므로 상업용 TAKT 제품에 포함하거나 상업적 재배포를 하지 않는다. [S15][S16]
- **무엇을 검증하는가:** 실제 운영에서 유래한 차량경로 데이터, 시간창, 정적·동적 요청, 새 주문이 뒤늦게 공개되는 상황에서의 배차·경로결정. 동적 버전은 의사결정 시점에 보이는 요청만으로 경로를 갱신하는 정책을 검증하는 데 적합하다. [S14][S15]
- **무엇을 검증하지 못하는가:** 공장 재고, BOM, 생산능력, 결품·라인 정지, 공급업체 대체, 프리미엄 운송비를 포함한 통합 물류 장부는 아니다. 대회 점수는 차량경로 문제의 목적함수이며 우리 총비용 장부와 같지 않다.
- **결함·이식 조건:** 대회 데이터는 시간창·차량경로 검증에 유용하지만, 재고와 생산은 외부 모델로 연결해야 한다. CC BY-NC 4.0 조건 때문에 연구용 benchmark와 제품에 탑재할 데이터셋을 구분해야 한다.

#### 3.1.4 PyVRP — 오픈소스 차량경로 구현과 인스턴스 모음

- **논문:** Wouda, Lan, Kool(2024), “PyVRP: a high-performance VRP solver package,” *INFORMS Journal on Computing* 36(4). [S17]
- **코드:** PyVRP는 MIT 라이선스의 오픈소스 차량경로 solver다. [S18]
- **벤치마크 데이터:** PyVRP/Instances 저장소의 Git tree 기준 1,372개 .vrp 인스턴스, 1,372개 .sol 해법 파일, 전체 약 37.9 MB가 확인된다. 여러 CVRP·VRPTW 등 표준 문제군을 포함한다. [S19]
- **얻는 방법:** 패키지는 PyVRP GitHub 저장소와 문서에서 설치하고, 인스턴스·해법은 별도 Instances 저장소에서 받는다. [S18][S19]
- **라이선스:** solver와 Instances 저장소는 MIT 라이선스를 표시한다. 다만 각 원본 벤치마크 인스턴스의 개별 출처·권리까지 일괄적으로 MIT로 바뀌는 것은 아니므로 재배포 전 원본 provenance를 확인한다. [S18][S19]
- **무엇을 검증하는가:** 용량제약, 시간창, 여러 depot, 이종 차량, pickup/delivery 등 차량경로 최적화의 구성요소와 solver 품질. 공개 문서의 기능표로 지원 범위를 확인할 수 있다. [S18][S20]
- **중요한 한계:** 공개 오픈소스 기능표에서 운전자 EU/US hours-of-service와 복잡한 break planning은 Enterprise 기능으로 구분된다. 우리 모델의 540분 연속운전·90분 휴식·일일 운전한도·일일 휴식 규칙을 PyVRP OSS가 그대로 검증한다고 가정하면 안 된다. [S20]
- **무엇을 검증하지 못하는가:** 재고·BOM·생산능력·라인 정지·위기대응은 solver의 범위가 아니다. 시간의존 주행시간과 시뮬레이터의 30초 tick도 별도 adapter가 필요하다.

### 3.2 생산능력·lot-sizing 데이터

#### 3.2.1 Fruit-based beverage production lot-sizing dataset

- **논문:** Piñeros, Toscano, Ferreira, Morabito(2021), “Datasets for lot sizing and scheduling problems in the fruit-based beverage production process,” *Data in Brief* 35, 106810. [S24]
- **데이터:** 92개 인스턴스. 다섯 음료 제조기업의 생산계획 자료를 바탕으로 하며, 23개 기본 인스턴스와 69개 변형 인스턴스로 구성된다. 데이터는 준비 탱크와 충전 라인의 2단계 생산, 생산능력, 제품별 수요, 셋업·세척, 재고·backorder 비용을 다룬다. [S23][S24]
- **얻는 방법:** Mendeley Data의 DOI 10.17632/j2x3gbskfw.1에서 받는다. [S23]
- **라이선스:** CC BY 4.0. 파일 전체 크기는 랜딩 페이지에서 not found. [S23]
- **무엇을 검증하는가:** 설비별 용량, 제품별 로트 크기, 탱크와 충전라인 간 생산 연계, 셋업·세척시간, 재고와 backorder 비용을 갖는 생산계획 모델. 용량이 10% 감소하는 변형, 비용이 바뀌는 변형 등을 통해 capacity stress test를 만들 수 있다. [S24]
- **결함·이식 조건:** 자동차 inbound 공급망이 아니라 음료 생산이며, 실제 자동차 BOM·공급업체·트럭·도크·라인 정지비용이 없다. 92개 중 상당수는 원자료를 변형한 인스턴스이므로 독립 기업 92곳의 관측치로 해석하지 않는다. 일부 입력은 실제 회사에서 직접 측정된 값이 아니라 생성·변형된 값이다. [S24]

#### 3.2.2 Tablets manufacturing multi-level lot-sizing dataset

- **논문:** Simonis et al.(2023), “Data set for a multi-level, multi-product capacitated lot-sizing problem with linked lot sizes and backorders,” *Data in Brief* 49, 109440. 관련 공정 논문은 Simonis & Nickel(2023), “A simulation-optimization approach for a cyclic production scheme in a tablets packaging process,” *Computers & Industrial Engineering* 181, 109304. [S26][S27]
- **데이터:** Mendeley Data 버전 4의 설명은 9개 인스턴스와 11개 시트를 제공한다. 단일 단계 4개, 다단계 5개 인스턴스다. 원자료는 2018–2019년 제약 정제 생산·포장 공정에서 익명화된 자료다. 파일 크기는 랜딩 페이지에서 not found. [S25][S26]
- **얻는 방법:** Mendeley Data의 dataset ID wt4s58xwj3, version 4에서 다운로드한다. [S25]
- **라이선스:** 데이터셋은 CC BY 4.0으로 표시된다. 논문 본문 라이선스와 데이터셋 라이선스를 혼동하지 않는다. [S25][S26]
- **무엇을 검증하는가:** 다품목·다단계 생산, linked lot sizes, 생산능력, 재고, backorder, 셋업, 제품 간 공정 연결을 갖는 capacity-planning 모델. 생산용량 제약과 재고 균형식의 unit test에 적합하다. [S25][S26]
- **결함·이식 조건:** 익명화된 한 제약 제조기업의 공정 사례이지 자동차 OEM 여러 곳의 독립 표본이 아니다. 공급업체 납품·트럭·긴급운송·위기 이벤트가 없다. 데이터에 포함된 설비·공정의 범위를 넘어서 자동차 생산라인 일반에 대한 외적 타당성을 주장하지 않는다.

### 3.3 재고정책·수요예측 벤치마크와 오픈소스 환경

#### 3.3.1 InventoryBench

- **논문:** Baek, Fu, Ma, Peng(2026), “AI Agents for Inventory Control: Human-LLM-OR Complementarity,” arXiv preprint 2602.12631. 정식 저널 출판 정보는 not found. [S28]
- **데이터:** 1,320개 인스턴스: H&M 판매자료에서 만든 600개 real trajectory와 720개 synthetic trajectory. Git tree 기준 benchmark 폴더에 2,640개 CSV 파일, 약 0.32 MB가 확인된다. [S29][S30]
- **얻는 방법:** GitHub의 InventoryBench 저장소에서 benchmark CSV와 평가 문서를 받는다. [S29]
- **라이선스:** 코드 저장소는 MIT. 그러나 H&M에서 유래한 데이터에 대해 별도 데이터 라이선스나 원자료 재배포 허가가 명확히 표시되어 있지 않으므로 **데이터 라이선스 not found**로 취급한다. MIT 코드 라이선스를 데이터 라이선스로 확대 해석하지 않는다. [S29]
- **무엇을 검증하는가:** 단일 품목 재고정책에서 과거 수요 관측이 적고, lead time이 고정 또는 불확실하며, 수요 변화가 있는 경우의 재주문 의사결정. real set은 200개 H&M 품목과 3개 lead-time 조건의 조합으로 구성된다. synthetic set은 여러 수요 패턴·변형·난수 실현·lead-time·비용비율을 조합한다. [S28][S29]
- **정보 제약:** 초기 학습 이력은 다섯 주 관측치 수준이며, 평가기간은 논문에서 47주로 설명된다. 저장소의 상위 README에는 48 periods라고 적힌 부분이 있어 문서 간 불일치가 있다. 평가용 README와 논문을 기준으로 47주를 사용하되, 실제 CSV 행 수를 확인해 고정해야 한다. [S28][S29]
- **점수의 해석:** 논문은 정책 보상을 perfect-foresight 보상으로 정규화한다. 이는 재고정책 비교에는 유용하지만, 우리 시뮬레이터의 총비용·라인 정지·긴급운송비와 직접 비교할 수 있는 점수는 아니다. 음수 보상을 0으로 자르는 정규화는 매우 나쁜 정책 간 차이를 가릴 수 있다. [S28]
- **결함·이식 조건:** H&M 데이터는 주 50/52주에 판매가 관측되는 품목 등으로 필터링되며, 관측 판매를 수요의 대리변수로 취급한다. 이 선택은 재고부족으로 판매가 검열되는 상황을 충분히 대표하지 못할 수 있다. 단일 품목 재고문제이므로 다품목 BOM·생산·운송·공장 간 연결을 검증하지 못한다. [S28]

#### 3.3.2 OR-Gym

- **논문:** Hubbs et al.(2020), “OR-Gym: A Reinforcement Learning Library for Operations Research Problems,” arXiv preprint 2008.06319. 정식 학술지 출판본은 not found. [S21]
- **코드·라이선스:** GitHub 저장소의 package metadata는 MIT를 선언한다. 독립적인 industrial data package는 not found. [S22]
- **무엇을 검증하는가:** inventory-management 및 multi-echelon supply-chain 환경을 RL 정책의 공통 테스트베드로 제공한다. 재고·수요·lead time·backlog를 갖는 단순화된 공급망 제어 정책을 시험할 수 있다. [S21][S22]
- **결함·이식 조건:** 실제 자동차 BOM·공급업체 네트워크·트럭경로가 아닌 시뮬레이션 환경이다. 대표적인 inventory 환경은 단일 제품의 단순화된 구조이며, 공장 생산능력과 법정 운전자 휴식 규칙을 통합하지 않는다. 저장소는 오래된 Gym·Ray 버전에 의존하므로 현재 환경에 설치할 때 dependency pinning과 adapter 검증이 필요하다. [S22]
- **권고:** 우리 엔진의 기준 구현으로 바로 채택하기보다, 재고정책의 독립 baseline과 API·reward 정의를 비교하는 참고 구현으로 사용한다.

#### 3.3.3 M5 Forecasting Accuracy Competition

- **논문:** Makridakis, Spiliotis, Assimakopoulos(2022), “The M5 accuracy competition: Results, findings, and conclusions,” *International Journal of Forecasting* 38(4), 1346–1364. [S36]
- **데이터:** Kaggle의 5개 CSV, 약 450.47 MB. 10개 Walmart 매장, 3,049개 상품의 일별 판매 시계열과 계층집계로 총 42,840개 시계열을 구성한다. [S37][S36]
- **얻는 방법:** Kaggle M5 competition data 페이지에서 계정으로 접근하고 competition rules에 동의한다. [S37][S38]
- **라이선스:** CC BY 등 일반 오픈 데이터 라이선스가 아니라 Kaggle competition rules 적용. 대회 외 상업적 이용·재배포 권리는 별도로 확인해야 하며, 명시적 상업 재사용 허가 여부는 not found. [S37][S38]
- **검증 가능한 것:** 일별 수요예측과 계층형 SKU·매장 예측, 예측오차의 비교.
- **지표:** M5의 WRMSSE는 각 시계열의 RMSSE를 매출 기반 가중치로 합산한다.

\[
RMSSE_i=
\sqrt{
\frac{
\frac{1}{h}\sum_{t=n-h+1}^{n}(y_{i,t}-\hat y_{i,t})^2
}{
\frac{1}{n-1}\sum_{t=2}^{n}(y_{i,t}-y_{i,t-1})^2
}}
\]

\[
WRMSSE=\sum_i w_iRMSSE_i,\qquad \sum_iw_i=1
\]

여기서 \(y_{i,t}\)는 실제 판매량, \(\hat y_{i,t}\)는 예측량, \(h\)는 예측기간, \(w_i\)는 계층별 매출 기여를 반영한 가중치다. M5의 평가기간은 28일이다. [S36]
- **결함·이식 조건:** 소매 판매량은 자동차 부품의 독립 수요와 다르며, 재고·생산·공급업체·트럭·라인 정지 비용을 제공하지 않는다. 판매가 재고부족으로 검열되었는지 판단할 재고 원장이 없으므로 실제 잠재수요와 판매량이 다를 수 있다. M5의 예측오차 개선을 재고·프리미엄 운송비 절감률로 환산하지 않는다.

### 3.4 위기·공급망 충격 자료

#### 3.4.1 Great East Japan Earthquake replication package

- **논문:** Carvalho, Nirei, Saito, Tahbaz-Salehi(2021), “Supply Chain Disruptions: Evidence from the Great East Japan Earthquake,” *The Quarterly Journal of Economics* 136(2), 1255–1321. [S31]
- **재현 패키지:** Harvard Dataverse DOI 10.7910/DVN/9ACLSO에 코드·데이터 패키지가 공개되어 있다. 패키지 ZIP은 약 2.8 MB, README는 약 50.9 KB, 라이선스는 CC0 1.0으로 표시된다. [S32]
- **무엇을 검증하는가:** 일본 대지진이라는 외생적 충격이 기업 간 공급망 연결을 통해 downstream 생산·매출에 전파되는 경로를 재현하는 데 사용할 수 있다. 네트워크 충격의 전파와 공급업체 집중 위험을 시험하는 자료다. [S31][S32]
- **무엇을 검증하지 못하는가:** 실제 자동차 부품 트럭의 30초 단위 위치·도착시간, 프리미엄 운송비, 공장별 재고, 조립라인 정지, 대체 운송 경로를 직접 제공하지 않는다. 공개 설명에서 원시 기업 간 거래망 전체를 독립적으로 다시 만들 수 있는 데이터 스키마는 확인하지 못했다. **원시 firm-to-firm edge data의 공개 범위는 not found.**
- **전이 조건:** 일본의 단일 대형 지진 사건에서 확인한 네트워크 전파를 다른 국가·산업의 위기 분포로 그대로 옮기지 않는다. 충격 전파 구조를 검증하는 외부 사례로 사용한다.

#### 3.4.2 Global Supply Chain Pressure Index (GSCPI)

- **논문:** Benigno, di Giovanni, Groen, Noble(2022), “A New Barometer of Global Supply Chain Pressures,” Federal Reserve Bank of New York Staff Report No. 1017. [S33]
- **데이터:** 뉴욕연은이 월별 GSCPI 데이터와 다운로드 링크를 공개한다. 지수는 1997년부터의 월별 자료를 기반으로, 7개 주요 경제권의 27개 변수(운송비 및 제조업 공급망 관련 지표)를 주성분 방식으로 결합한다. 데이터 파일 크기와 전체 행 수는 공식 페이지에서 not found. [S33][S34]
- **라이선스:** 별도 CC 데이터 라이선스는 not found. 뉴욕연은 사이트의 이용약관이 적용되며, 출처표시·변경표시 등 조건을 확인한다. Staff Report PDF의 재배포 권리와 데이터 시계열의 이용 조건을 혼동하지 않는다. [S35]
- **무엇을 검증하는가:** 글로벌 공급망 압력이 높아진 기간을 외생적 시나리오의 시점·강도 후보로 삼는 것. 유럽·일본·한국·미국을 포함한 거시적 스트레스 상황의 배경 지표로 활용할 수 있다.
- **무엇을 검증하지 못하는가:** 월별 거시지수이므로 개별 공급업체의 실제 장애, 트럭 도착시간, 공장별 재고, 특정 부품의 shortage, 프리미엄 운송비를 제공하지 않는다. GSCPI 변화율을 30초 tick의 지연시간이나 긴급운송 발생확률로 직접 변환하지 않는다.

### 3.5 지역 화물 흐름 자료

#### 3.5.1 U.S. Commodity Flow Survey 2022 Public Use Microdata

- **출처:** U.S. Census Bureau 및 Bureau of Transportation Statistics의 2022 Commodity Flow Survey(PUMS). [S39][S40]
- **규모:** 공개 PUMS 데이터 파일은 약 680 MB로 안내된다. [S39]
- **얻는 방법:** Census CFS 2022 data 페이지에서 Public Use Microdata, codebook, user guide를 함께 받는다. [S39][S40]
- **라이선스:** 공개 사용 데이터이지만, 해당 페이지에서 별도의 CC 계열 라이선스 표기는 not found. 재배포·상업 사용 시 Census/BTS의 데이터 이용 조건을 별도로 확인한다.
- **검증 가능한 것:** 미국 내 상품 종류, 출발·도착 지역, 운송수단, 선적 중량·가치, 거리 구간 등 집계·표본 화물 특성. BMW Spartanburg 보드의 광역 화물흐름과 품목·운송수단 분포를 보조적으로 보정할 수 있다.
- **결함·이식 조건:** 5년 주기 조사이므로 8.6일 운영의 실시간 변동을 보여주지 않는다. 공개 사용 자료는 기밀 보호를 위해 식별정보가 제거·가공된다. 특정 자동차 공급업체의 실제 배송시간, 도크 대기, 운전자 근무, 재고, 프리미엄 운송비는 제공하지 않는다.

#### 3.5.2 Freight Analysis Framework 6 (FAF6)

- **출처:** BTS/FHWA의 FAF6 공식 데이터 페이지. [S41]
- **규모:** 공식 페이지에서 지역별 CSV 약 20 MB, 주별 CSV 약 7 MB로 안내한다. 2022년 기준의 화물 흐름과 42개 상품군을 제공한다. [S41]
- **얻는 방법:** BTS FAF 페이지에서 FAF6 데이터 파일과 설명자료를 다운로드한다. [S41]
- **라이선스:** 공개 다운로드는 가능하지만, 확인한 FAF6 페이지에서 별도의 오픈 라이선스 문구는 not found.
- **검증 가능한 것:** 미국 내 origin-destination 지역 간 상품군·운송수단별 화물 흐름을 광역 수요와 공급망 흐름의 사전 분포로 사용하는 것.
- **결함·이식 조건:** 지역 단위의 모델 추정 흐름이지 개별 트럭의 GPS·도착시각·공급업체 계약 데이터가 아니다. 2022년 기준자료를 30초 단위 배송 이벤트로 직접 변환할 수 없다. 미국 외 보드에는 직접 적용할 수 없다.

#### 3.5.3 Eurostat road freight transport

- **데이터셋:** road_go_ta_tott는 운송 유형·적재 상태별 도로화물 통계를, road_go_ta_dctg는 상품군·거리 구간별 도로화물 통계를 제공한다. [S42][S43]
- **규모:** road_go_ta_tott는 67,673개 데이터 셀, 37개 지역 단위, 1999–2025년 범위를 표시한다. road_go_ta_dctg는 318,012개 셀, 36개 지역 단위, 2008–2025년 범위를 표시한다. 파일 바이트 크기는 not found. [S42][S43]
- **얻는 방법:** Eurostat Data Browser 또는 공개 데이터 API에서 코드로 검색한다. [S42][S43]
- **라이선스:** Eurostat 통계 데이터는 출처표시 조건으로 무료 재사용이 가능하다. 다만 EU·EFTA·공식 후보국이 아닌 국가의 데이터는 상업적 재사용 제한이 있을 수 있다. Germany·Czechia 등 EU 회원국 데이터와 UK 등 비대상 국가 데이터를 구분한다. [S44]
- **검증 가능한 것:** 독일·체코 등 유럽 보드의 연간 도로화물량, tonne-km, vehicle-km, 상품군, 운송거리, 운송 유형을 광역 수준에서 보정하는 것.
- **결함·이식 조건:** 개별 차량의 경로·도착시각·실시간 혼잡·공장별 납품·재고 데이터가 아니다. 연간 집계이므로 30초 tick의 ETA 분포를 직접 추정할 수 없다. 일본 Mikawa·한국 Asan·미국 Spartanburg에는 지역 자료로 직접 대체할 수 없다.

## 4. 오픈소스·재현 패키지의 실제 재사용성 비교

| 자원 | 공개 코드 | 공개 데이터 | 라이선스 판단 | 우리 문제에 적합한 역할 | 핵심 한계 |
|---|---|---|---|---|---|
| InventoryRoutingLNS.jl | 있음, MIT | Renault 71 instances + solutions | 데이터 라이선스 not found | 다품목 재고경로 baseline | Gurobi 의존·역물류·긴 계산시간 |
| PyVRP | 있음, MIT | 1,372 VRP instances + solutions | 저장소 MIT, 원본별 provenance 확인 | 경로·시간창·차량용량 unit test | 재고·생산·HOS 일부는 OSS 범위 밖 |
| OR-Gym | 있음, MIT package metadata | 별도 산업 데이터 없음 | MIT package metadata | 재고정책·RL baseline | 오래된 dependency, 단순화된 환경 |
| InventoryBench | 있음, MIT | 1,320 single-item instances | H&M 데이터 라이선스 not found | 수요·재고정책 정보제약 실험 | 단일 품목, 47/48 기간 문서 불일치 |
| ORTEC quickstart | 있음, MIT | 361 VRP instances | 데이터 CC BY-NC 4.0 | 동적 배차·시간창 | 상업 재사용 제한, 재고·생산 없음 |
| ROADEF 2016 | 대회 논문·checker 정보 | A/B/X instances | 데이터 라이선스 not found | 재고·차량·운전자 제약 | 단일 제품·가스 배송 |
| Beverage / Tablets | 전용 solver 코드는 별도 확인 필요 | 있음 | CC BY 4.0 | 생산능력·lot-sizing 모델 검증 | 자동차 공급망·트럭 데이터 없음 |
| Carvalho replication | 코드·분석 스크립트 | 있음 | CC0 1.0 | 공급망 충격 전파 | 운영 이벤트·트럭·재고 없음 |

**중요한 구분**

- **오픈소스 solver**: PyVRP, OR-Gym, InventoryRoutingLNS.jl은 각각 경로·재고·재고경로 문제의 코드를 제공한다.
- **오픈 데이터**: PyVRP Instances, beverage, tablets, Carvalho 자료는 라이선스가 명시된 데이터가 있다. Renault·ROADEF·InventoryBench의 데이터 라이선스는 코드 라이선스와 별개로 확인해야 한다.
- **재현 가능한 결과**: 데이터와 코드가 모두 있어도 solver 버전, seed, 시간제한, 하드웨어, 상업 solver 의존성이 일치하지 않으면 논문 수치를 그대로 재현할 수 없다.
- **MMOG/LE 평가의 재현성**: MMOG/LE 점수와 premium freight·inventory before/after를 연결한 공개 기업 패널은 not found.

## 5. MMOG/LE의 보고된 절감 수치: 증거 강도와 전이 가능성

### 5.1 공개된 숫자

| 공개 출처 | 보고된 수치 | 자료의 성격 | 재현·인과추론에 부족한 정보 |
|---|---|---|---|
| AIAG MMOG/LE 페이지 | 프리미엄 운송비 85% 감소, 재고 최대 60% 감소 | 업계 혜택 주장 | 표본 수, 평균·중앙값 여부, 기간, 정의, 비교군, 원자료, 신뢰구간 not found |
| AIAG benefits 발표자료 — Gates 사례 | premium freight 지출이 2002년 약 $180,000에서 2008년 $25,000 미만으로 감소. 명목 금액 기준 감소율은 86.1% 초과 | 단일 기업 사례 | 운송량·매출·물가 조정, 다른 개선활동의 영향, 독립 감사 not found |
| AIAG benefits 발표자료 — Gates 사례 | 2001년 이후 재고 약 50% 감소, 같은 기간 매출 약 20% 증가 | 단일 기업 사례 | 재고 평가범위·기간 말 수치·재고 회전·서비스 수준·원자료 not found |
| AIAG benefits 발표자료 — Wixom 사례 | 재고 26% 감소, stock-to-sales ratio 3.8에서 2.8로 감소 | 단일 공장 사례 | 절대 재고량·기간·품목범위·비교군 not found |
| AIAG benefits 발표자료 — Fuzhou 사례 | 재고 50% 감소 | 단일 공장 사례 | 기준기간·금액·서비스 수준·원자료 not found |
| AIAG benefits 발표자료 — Tier 1 사례 | 원재료·완제품 재고 25–50% 감소 | 사례 요약 | 회사 수·표본·기간·분모·산출방식 not found |
| QAD automotive glass manufacturer 사례 | 원재료 재고 60% 감소, 월 구매주문 100건에서 5건으로 감소, inventory accuracy 99.98% | 단일 자동차 유리 제조업체 사례 | 시작·종료 시점, 재고 금액·수량, 다른 시스템·프로세스 변경, 독립 감사 not found |
| QAD MMOG/LE 소개 자료 | 고객 사례에서 재고 15–60% 감소 범위 제시 | 공급업체의 사례 요약 | 표본 수, 분포, 측정 정의, 비교군, 원자료 not found |

출처는 AIAG 공식 MMOG/LE 페이지, AIAG benefits 발표자료, QAD 사례·설명 페이지다. [S1][S2][S3][S4]

### 5.2 증거 강도 판정

**85% 프리미엄 운송비 감소**

- AIAG가 85% 수치를 공개적으로 제시한다는 사실은 확인된다. [S1]
- Gates 사례의 2002년 약 $180,000에서 2008년 $25,000 미만이라는 숫자는 계산상 86.1% 초과 감소와 일치한다. 그러나 이는 단일 기업의 명목 지출액 비교이며, 전체 출하량·매출·운송거리·표준 운송비 변화로 정규화한 수치가 아니다. [S2]
- 따라서 85%를 일반 기업의 평균 효과나 시뮬레이터의 기대 개선율로 사용하는 것은 근거가 부족하다.

**재고 15–60% 또는 최대 60% 감소**

- QAD의 자동차 유리 제조업체 사례는 원재료 재고 60% 감소를 보고한다. 하지만 시작·종료 기간과 재고 평가범위, 생산량·서비스 수준, 안전재고 정책이 공개되어 있지 않다. [S3]
- AIAG 발표자료의 Gates·Wixom·Fuzhou 사례도 재고 감소를 보고하지만, 기업·공장별 측정 정의가 같다는 증거가 없다. [S2]
- 재고 감소가 실제 공급망 전체의 재고 감소인지, 공장 원재료 재고를 공급업체·운송 중 재고로 이전한 것인지 판단할 공개 데이터가 없다.

**전체 판정: 사례 관찰로는 유의미하지만, 인과 효과 크기로는 약한 증거**

- 기업 사례는 특정 환경에서 큰 개선이 가능함을 보여준다.
- 그러나 MMOG/LE 채택 전후의 동일 기업 패널, 미채택 비교군, 동일 KPI 정의, 매출·생산량·운송량 정규화, confidence interval, 공개 원자료가 없다.
- QAD·AIAG는 평가·솔루션 제공 주체이므로 독립적 제3자 검증과 구분해야 한다.
- 공개된 숫자는 목표치·상한 시나리오·사례 참고값으로 사용할 수 있지만, 정책의 기대 효과로 입력하지 않는다.
- Renault의 37%·18% 절감은 실제 산업용 IRP 인스턴스에서 알고리즘 간 비용 차이를 측정한 것으로, MMOG/LE 채택 효과나 프리미엄 운송비 절감률이 아니다. [S10]

## 6. 우리 시뮬레이터에서의 재현 가능한 검증 설계

### 6.1 실험 목적

한 가지 방법을 다음 세 단계로 분리해서 검증한다.

1. **생산 용량계획:** 계획 부하·설비용량·로트·재고·backorder 제약을 올바르게 계산하는가?
2. **위기 대응:** 위기 정보를 실제로 알게 된 시점 이후에만 대체 공급·배차·생산 변경을 실행하는가?
3. **경제적 효과:** 프리미엄 운송비와 평균 재고가 감소하면서 라인 정지·지각·OTIF·법규 위반이 악화되지 않는가?

### 6.2 기준선과 비교 정책

- **Baseline:** 현재의 tour-bundle 배차 규칙과 replenishment ranking을 그대로 사용한다. 현재 정책의 파라미터·코드 버전·seed를 봉인한다.
- **Treatment:** 용량 부하를 계산하고, 공급망 재고·확정 입고·운송 가능 용량을 함께 고려해 생산·배차·긴급운송을 결정하는 정책이다. 위기 대응은 \(observed\_at\leq t_0\)인 정보만 사용한다.
- **Diagnostic upper bound:** 실제 미래 수요·도착·장애 복구시간을 아는 oracle 정책은 참고 상한으로만 계산한다. 실제 비교군으로 사용하지 않는다.
- **공정성:** baseline과 treatment는 같은 초기 상태, 같은 random seed, 같은 이벤트 스트림을 사용한다. 정책이 사용하는 정보 필드와 관측 시점도 동일하게 제한한다.

### 6.3 공개 벤치마크 단계

| 단계 | 개발·검증 데이터 | 평가 방법 | 통과 조건 |
|---|---|---|---|
| 생산 용량 | beverage 92 instances, tablets 9 instances | BOM·생산량·셋업·재고·backorder·용량 제약의 feasibility 및 objective 계산 | 모든 inventory balance와 resource capacity 제약을 만족하고, 공개 입력으로 재계산 가능한 결과를 남김 |
| 재고경로 | Renault 71 instances | 제공 인스턴스와 해법을 재현하고 route·inventory·shortage·excess cost를 분리 | 공개 해법과 비용 구성요소가 일치하거나 차이가 solver·시간제한으로 설명됨 |
| 운전자·재고 | ROADEF A/B, X 잠금 | A로 모델 개발, B로 조정, X는 잠금 평가 | X에서 운전자·차량·탱크·시간창 제약 위반이 없고 objective를 기록 |
| 동적 배차 | ORTEC 동적 VRP | 주문이 공개되는 시점 이후에만 경로 갱신 | 미래 주문을 사용하지 않고 대회 score·경로 feasibility를 재현 |
| 수요·재고정책 | InventoryBench, M5 | 수요예측과 단일 품목 재고정책을 별도 모듈로 비교 | forecasting metric과 inventory reward를 분리 보고 |
| 위기 전파 | Carvalho replication, GSCPI | 충격의 upstream/downstream 영향과 월별 거시 스트레스 시나리오를 재생 | 공개 자료의 재현 결과와 모델이 설명하는 영향 방향·경로를 구분해 기록 |

### 6.4 우리 시뮬레이터의 통합 held-out 테스트

**개발 구간**

- 개발·파라미터 조정은 Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan 보드에서 수행한다.
- 생산 용량 모듈은 beverage·tablets 자료에서 검증한 제약식과 단위 정의를 사용한다.
- 차량경로 모듈은 ROADEF·Renault·ORTEC에서 검증한 route, time-window, inventory-routing 구성요소를 사용한다.
- 외부 자료의 주·일 단위 시간간격을 우리 30초 tick으로 무리하게 확대하지 않는다. 계획은 shift/day bucket으로 두고, 실행·배차는 tick 단위로 처리한다.

**잠금 평가 구간**

- **Held-out board:** BMW Spartanburg 보드를 개발·파라미터 조정에서 제외한다.
- **Held-out event:** 개발 구간에 없던 조합의 Tier-1 공급중단 + 대체 공급·경로 지연 + 수요 변화 시나리오를 사전 등록한다.
- **외부 benchmark holdout:** ROADEF X 인스턴스를 파라미터 조정에 사용하지 않고 잠금 평가로 둔다.
- **기간:** 우리 기본 8.6일 horizon과 30초 tick을 유지한다. 외부 21일·47주·연간 데이터는 해당 모듈의 단위시험에만 사용한다.
- **반복:** 같은 seed의 baseline/treatment 쌍을 여러 번 실행한다. 초기에는 최소 30쌍을 screening 기준으로 삼고, pilot에서 얻은 paired-difference 분산으로 최종 표본 수를 다시 계산한다.

### 6.5 측정 지표

| 지표 | 정의 | 보고 단위 |
|---|---|---|
| Total cost | 기존 평가 장부의 모든 비용 합계 | 통화 또는 cost unit |
| Line-stoppage cost | 자재 부족으로 배치 시작이 불가능한 tick의 누적비용 | 통화 |
| Tardiness cost | 작업지시별 지각 tick × 수량 × 단위요율 | 통화 |
| Premium freight cost | 표준 운송비 대비 긴급운송의 추가비용 | 통화 |
| Premium freight share | premium freight / total freight spend | % |
| Average inventory value | 시간가중 평균 원재료·재공·완제품 재고금액 | 통화 |
| OTIF | due date가 평가기간 안에 있는 작업지시 중 due date까지 닫힌 비율 | % |
| TTS / TTR | 재고·확정 입고로 버틸 수 있는 시간 / 관측부터 복구까지 시간 | 시간 |
| Response latency | 위기 관측부터 실제 조치까지 시간 | 초 또는 tick |
| Legal violations | 운전·휴식 규칙 위반 횟수 | 건 |
| Blocked work orders | 평가 종료 시점에 새로 막혀 있는 작업지시 수 | 건 |

**중요한 평가 장부 수정**

현재 프로젝트 설명에는 작업지시가 run 종료까지 닫히지 않으면 이미 늦었더라도 지각비용이 0이 되는 문제가 기록되어 있다. 이 상태에서는 treatment가 지각 작업지시를 미완료 상태로 남겨 비용을 낮춰 보이게 할 수 있다. 다음 둘 중 하나를 실험 전에 고정해야 한다.

1. 평가기간 안에 due date가 도래한 작업지시가 모두 닫힐 때까지 시뮬레이션을 연장한다.
2. run 종료 시 미완료 작업지시에 누적 지각비용을 부과하고, 이후 close 시 중복 과금하지 않도록 한다.

이 수정 없이 계산한 tardiness cost와 total cost의 개선은 정책 개선의 증거로 인정하지 않는다.

### 6.6 통계 비교

각 seed pair \(j\)에 대해 다음 차이를 계산한다.

\[
D_j=Y^{treatment}_j-Y^{baseline}_j
\]

\[
\bar D=\frac{1}{n}\sum_{j=1}^{n}D_j,\qquad
SE(\bar D)=\frac{s_D}{\sqrt n}
\]

\[
95\%\,CI=
\bar D\pm t_{n-1,0.975}\frac{s_D}{\sqrt n}
\]

비용은 \(D<0\)이 개선, OTIF는 \(D>0\)이 개선이다. 절감률은 동일한 분모를 사용한다.

\[
Saving(\%)=
100\cdot\frac{C_{baseline}-C_{treatment}}{C_{baseline}}
\]

프리미엄 운송비·재고는 절대 비용만이 아니라 shipped quantity 또는 production volume으로 정규화한 값도 함께 보고한다. 총비용이 감소하더라도 라인 정지·OTIF·지각·법규 위반이 악화되면 성공으로 판정하지 않는다.

### 6.7 방법을 무효화하는 결과

다음 중 하나라도 나타나면 해당 방법은 현재 범위에서 실패한 것으로 판정한다.

1. **정보 누출:** 의사결정 시점 이후에 관측된 수요·도착·장애 정보를 사용한다.
2. **용량 모델 실패:** held-out 보드에서 실제 부하가 가용 용량을 넘는데도 계획이 feasible하다고 보고하거나, 용량 초과를 사전에 탐지하지 못해 라인 정지가 발생한다.
3. **위기 대응 지연:** 대체 공급·운송 조치가 TTS 이후에 도착하거나, \(TTR>TTS\)인데도 결품·라인 정지를 막지 못한다.
4. **비용 전가:** premium freight가 줄어든 대신 공급업체 재고·운송 중 재고·공장 재고·backorder가 증가한다.
5. **서비스 악화:** OTIF가 사전 등록한 비열등성 마진보다 더 나빠지거나, line-stoppage·tardiness·blocked work orders가 증가한다.
6. **법규 위반:** 운전자 연속운전·일일 운전·휴식 규칙 위반이 한 건이라도 새로 발생한다.
7. **종료시점 편향:** 미완료 late order를 비용에서 제외해 절감률이 발생한다.
8. **held-out 실패:** 개발 보드에서는 개선되지만 Spartanburg 또는 ROADEF X에서 개선이 사라지거나 역전된다.
9. **통계적 불확실성:** paired cost difference의 95% CI가 사전 등록한 개선 기준을 충족하지 못한다.

## 7. 자료별 최종 권고

- **생산 용량계획:** beverage 92 instances와 tablets 9 instances를 먼저 사용한다. 둘 다 CC BY 4.0이므로 데이터 재사용의 권리 측면이 비교적 명확하다. 단, 자동차 inbound 효과의 증거로 취급하지 않는다. [S23][S24][S25][S26]
- **재고·운송 통합:** Renault IRP와 ROADEF 2016을 사용한다. Renault 코드는 MIT지만 데이터 라이선스는 not found, ROADEF도 데이터 라이선스가 not found이므로 재배포·상업 탑재 전에 권리를 확인한다. [S5][S7][S10][S11][S13]
- **동적 배차:** ORTEC competition과 PyVRP를 이용한다. ORTEC 데이터는 비상업 조건, PyVRP OSS는 별도 운전자 휴식 제약이 부족하므로 두 자료를 보완적으로 쓴다. [S15][S16][S18][S20]
- **위기 전파:** Carvalho replication과 GSCPI를 사용하되, 위기 이벤트의 전파·거시적 스트레스만 보정한다. 트럭 ETA나 premium freight의 실제 분포로 직접 변환하지 않는다. [S31][S32][S33][S34]
- **수요예측:** InventoryBench와 M5는 forecasting/inventory policy의 독립 테스트로 사용한다. H&M·Walmart 데이터 라이선스와 판매량의 수요 대리변수 한계를 확인한다. [S28][S29][S36][S37][S38]
- **지역 화물흐름:** 미국 보드는 CFS/FAF6, 유럽 보드는 Eurostat를 보조자료로 쓴다. 일본·한국 보드에 대해 같은 수준의 공개 기업별·차량별 운영 데이터는 not found. [S39][S40][S41][S42][S43][S44]
- **MMOG/LE 절감 효과:** 공개 사례를 기대 개선율로 사용하지 않는다. 85%·60%는 재현 가능한 효과 추정치가 아니라 출처가 제한된 사례·혜택 주장으로 취급한다. [S1][S2][S3][S4]

## 8. 출처 목록

아래 URL은 본문에서 사용한 출처의 원문 또는 공식 데이터·코드 페이지다. 파일 수·바이트 크기를 GitHub tree에서 집계한 경우 해당 공개 API URL도 함께 적었다.

- [S1] AIAG, MMOG/LE Global Materials Management Operations Guideline: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline
- [S2] AIAG, MMOG/LE Benefits presentation PDF: https://www.aiag.org/docs/default-source/supply-chain/mmog-benefits-14.pdf?sfvrsn=0
- [S3] QAD, Automotive Glass Manufacturer case study: https://www.qad.com/case-studies/automotive-glass-manufacturer
- [S4] QAD, MMOG/LE version 5 and benefits discussion: https://www.qad.com/blog/2019/05/whats-new-with-mmogle-version-5
- [S5] ROADEF/EURO Challenge 2016, Instances: https://roadef.org/challenge/2016/en/instances.php
- [S6] ROADEF/EURO Challenge 2016, Problem description: https://roadef.org/challenge/2016/en/sujet.php
- [S7] ROADEF/EURO Challenge 2016, Rules PDF: https://roadef.org/challenge/2016/files/Challenge_ROADEF_EURO_AL_2016_rules_120715.pdf
- [S8] Absi, Cattaruzza, Feillet, Ogier, Semet (2020), “A Heuristic Branch-Cut-and-Price Algorithm for the ROADEF/EURO Challenge on Inventory Routing,” *Transportation Science*: https://doi.org/10.1287/trsc.2019.0961
- [S9] Su, Lü, Wang, Qi, Benlic (2020), “A Matheuristic Algorithm for the Inventory Routing Problem,” *Transportation Science*: https://doi.org/10.1287/trsc.2019.0930
- [S10] Bouvier et al. (2023), “Solving a Continent-Scale Inventory Routing Problem at Renault,” arXiv: https://arxiv.org/abs/2209.00412
- [S11] Renault inventory-routing instances, Zenodo DOI 10.5281/zenodo.8177237: https://zenodo.org/records/8177237
- [S12] Renault inventory-routing solutions, Zenodo DOI 10.5281/zenodo.8177271: https://zenodo.org/records/8177271
- [S13] InventoryRoutingLNS.jl code: https://github.com/LouisBouvier/InventoryRoutingLNS.jl
- [S14] Kool et al. (2023), “EURO Meets NeurIPS 2022: A Multi-disciplinary Challenge for Learning in Combinatorial Optimization,” *Proceedings of Machine Learning Research* 220: https://proceedings.mlr.press/v220/kool23a.html
- [S15] ORTEC EURO/NeurIPS VRP quickstart repository: https://github.com/ortec/euro-neurips-vrp-2022-quickstart
- [S16] ORTEC dataset licence file and repository tree: https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/instances/LICENSE ; https://api.github.com/repos/ortec/euro-neurips-vrp-2022-quickstart/git/trees/main?recursive=1
- [S17] Wouda, Lan, Kool (2024), PyVRP paper, *INFORMS Journal on Computing*: https://doi.org/10.1287/ijoc.2023.0473
- [S18] PyVRP source repository and MIT licence: https://github.com/PyVRP/PyVRP
- [S19] PyVRP benchmark instances repository and Git tree: https://github.com/PyVRP/Instances ; https://api.github.com/repos/PyVRP/Instances/git/trees/main?recursive=1
- [S20] PyVRP feature documentation: https://pyvrp.org/stable/not-for-publication/features.html
- [S21] Hubbs et al. (2020), “OR-Gym: A Reinforcement Learning Library for Operations Research Problems,” arXiv: https://arxiv.org/abs/2008.06319
- [S22] OR-Gym source and package metadata: https://github.com/hubbs5/or-gym ; https://github.com/hubbs5/or-gym/blob/master/setup.py
- [S23] Fruit-based beverage lot-sizing dataset, Mendeley Data DOI 10.17632/j2x3gbskfw.1: https://data.mendeley.com/datasets/j2x3gbskfw/1
- [S24] Piñeros, Toscano, Ferreira, Morabito (2021), *Data in Brief* 35, 106810: https://doi.org/10.1016/j.dib.2021.106810
- [S25] Tablets manufacturing dataset, Mendeley Data, dataset wt4s58xwj3 version 4: https://data.mendeley.com/datasets/wt4s58xwj3/4
- [S26] Simonis et al. (2023), “Data set for a multi-level, multi-product capacitated lot-sizing problem with linked lot sizes and backorders,” *Data in Brief* 49, 109440: https://doi.org/10.1016/j.dib.2023.109440
- [S27] Simonis & Nickel (2023), “A simulation-optimization approach for a cyclic production scheme in a tablets packaging process,” *Computers & Industrial Engineering* 181, 109304: https://doi.org/10.1016/j.cie.2023.109304
- [S28] Baek, Fu, Ma, Peng (2026), “AI Agents for Inventory Control: Human-LLM-OR Complementarity,” arXiv: https://arxiv.org/abs/2602.12631
- [S29] InventoryBench source repository, licence and benchmark data: https://github.com/TianyiPeng/InventoryBench
- [S30] InventoryBench Git tree for file count and size: https://api.github.com/repos/TianyiPeng/InventoryBench/git/trees/main?recursive=1
- [S31] Carvalho, Nirei, Saito, Tahbaz-Salehi (2021), “Supply Chain Disruptions: Evidence from the Great East Japan Earthquake,” *The Quarterly Journal of Economics* 136(2): https://doi.org/10.1093/qje/qjaa044
- [S32] Harvard Dataverse replication package, DOI 10.7910/DVN/9ACLSO: https://doi.org/10.7910/DVN/9ACLSO
- [S33] Benigno, di Giovanni, Groen, Noble (2022), “A New Barometer of Global Supply Chain Pressures,” FRBNY Staff Report 1017: https://www.newyorkfed.org/research/staff_reports/sr1017.html
- [S34] Global Supply Chain Pressure Index data page: https://www.newyorkfed.org/research/policy/gscpi
- [S35] New York Fed Terms of Use: https://www.newyorkfed.org/privacy/termsofuse
- [S36] Makridakis, Spiliotis, Assimakopoulos (2022), “The M5 accuracy competition: Results, findings, and conclusions,” *International Journal of Forecasting* 38(4): https://doi.org/10.1016/j.ijforecast.2021.11.013
- [S37] M5 Forecasting Accuracy competition data page: https://www.kaggle.com/competitions/m5-forecasting-accuracy/data
- [S38] M5 Forecasting Accuracy competition rules: https://www.kaggle.com/competitions/m5-forecasting-accuracy/rules
- [S39] U.S. Census Bureau, 2022 Commodity Flow Survey data: https://www.census.gov/programs-surveys/cfs/data/2022.html
- [S40] U.S. Census Bureau, CFS Public Use Microdata and documentation: https://www.census.gov/data/datasets/2022/econ/cfs/pums.html
- [S41] Bureau of Transportation Statistics, Freight Analysis Framework data: https://www.bts.gov/faf
- [S42] Eurostat, road freight by type of operation and loading status, road_go_ta_tott: https://ec.europa.eu/eurostat/databrowser/view/road_go_ta_tott/default/table
- [S43] Eurostat, road freight by type of goods and distance, road_go_ta_dctg: https://ec.europa.eu/eurostat/databrowser/view/road_go_ta_dctg/default/table
- [S44] Eurostat, reuse of statistical data: https://ec.europa.eu/eurostat/about-us/policies/copyright
- [S45] Karimi, Fatemi Ghomi, Wilson (2003), “The capacitated lot sizing problem: a review of models and algorithms,” *Omega* 31(5), 365–378: https://doi.org/10.1016/S0305-0483(03)00059-8
- [S46] Coelho, Cordeau, Laporte (2014), “Thirty Years of Inventory Routing,” *Transportation Science* 48(1), 1–19: https://doi.org/10.1287/trsc.2013.0472
- [S47] Simchi-Levi, Schmidt, Wei, Zhang, Combs, Ge, Gusikhin, Sanders, Zhang (2015), “Identifying Risks and Mitigating Disruptions in the Automotive Supply Chain,” *Interfaces* 45(5), 375–390: https://doi.org/10.1287/inte.2015.0804

## 9. 이 관점이 우리 프로젝트에 바꾸는 것

| 우리 프로젝트에 대한 권고 | 근거 출처 |
|---|---|
| 85%·60%를 정책 기대 개선율로 하드코딩하지 말고, AIAG/QAD의 사례 주장과 공개 원자료 부재를 별도로 기록한다. | AIAG MMOG/LE 페이지 https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; AIAG benefits PDF https://www.aiag.org/docs/default-source/supply-chain/mmog-benefits-14.pdf?sfvrsn=0 ; QAD case https://www.qad.com/case-studies/automotive-glass-manufacturer |
| 생산능력 모델은 beverage 92개·tablets 9개 데이터로 용량·로트·재고·backorder 제약을 먼저 검증한다. | https://data.mendeley.com/datasets/j2x3gbskfw/1 ; https://doi.org/10.1016/j.dib.2021.106810 ; https://data.mendeley.com/datasets/wt4s58xwj3/4 |
| 통합 재고·운송 정책은 Renault 71개 인스턴스와 ROADEF A/B/X로 검증하되, 데이터 라이선스가 확인될 때까지 재배포하지 않는다. | https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://roadef.org/challenge/2016/en/instances.php |
| 동적 배차는 ORTEC 데이터와 PyVRP로 시험하고, EU 운전자 휴식 규칙은 별도 제약 모듈로 검증한다. | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/PyVRP/PyVRP ; https://pyvrp.org/stable/not-for-publication/features.html |
| 위기 전파는 Carvalho 재현 패키지와 GSCPI로만 보조 검증하고, 이를 실제 30초 ETA·프리미엄 운송비 데이터로 간주하지 않는다. | https://doi.org/10.7910/DVN/9ACLSO ; https://www.newyorkfed.org/research/policy/gscpi |
| 미국·유럽 보드의 광역 화물흐름은 CFS/FAF6/Eurostat로 보정하되, 개별 공급업체·차량 도착 이벤트는 자체 시뮬레이터에서 생성·계측한다. | https://www.census.gov/programs-surveys/cfs/data/2022.html ; https://www.bts.gov/faf ; https://ec.europa.eu/eurostat/databrowser/view/road_go_ta_tott/default/table |
| Spartanburg를 held-out 보드로 잠그고, 같은 seed의 baseline/treatment를 비교한다. 정보 누출·법규 위반·라인 정지·OTIF 악화·종료시점 미완료 주문 편향 중 하나라도 발생하면 방법을 기각한다. | 위기 위험 평가 방법: https://doi.org/10.1287/inte.2015.0804 ; 재고경로 표준 분류: https://doi.org/10.1287/trsc.2013.0472 |
| MMOG/LE의 절감 효과를 입증하려면 향후 자체 로그에 MMOG 기준 충족 여부, 결정 시점 정보, 프리미엄 운송비, 재고, OTIF, 생산량, 비교군·seed를 함께 기록한다. 공개 자료만으로는 이 인과효과를 대체할 수 없다. | AIAG https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; Simchi-Levi et al. https://doi.org/10.1287/inte.2015.0804
