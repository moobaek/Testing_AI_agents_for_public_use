---
id: Q129-webgpt-critic
question_id: Q129
domain: logistics
source: webgpt-critic
title: 야드 · 도크 순서 시스템 — 슬롯 준수와 라인 커버 중 무엇이 먼저인가
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q129 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q129 · 반대 증거 · 실패 사례
## 야드·도크 시퀀싱: 슬롯 준수, 도착시간, 적재물의 라인 커버리지는 언제 실패하는가

조사 기준일: 2026-11-29

## 0. 조사 범위와 결론

이 보고서는 기존 research-loop/results/Q129/webgpt.md의 일반 조사·표준 방법 설명을 반복하지 않는다. 그 파일에서 사용하지 않은 공개 연구와 현장 보고서를 중심으로, 예약·도착·적재물 우선순위가 실제 대기·하역·생산 성과로 이어지지 않는 조건, 반대 결과, 데이터·검증의 공백을 조사한다.

**요약 판단**

1. INFORM SYNCROSUPPLY의 공개 자료에서 확인되는 입력은 예약 슬롯, 현재/예상 도착시간, 램프·하역장 이용률, 가용 인력, 개별 적재물 우선순위다. 제품 자료는 긴급한 병목 자재를 우선할 수 있다고 설명한다. 그러나 **라인 커버리지(재고가 몇 시간 버티는지), 시간당 부족량, BOM 완성 가능성, 우선순위 가중치·임계값·정확한 재정렬 규칙은 not found**다. [INFORM 북미 자동차 제조사 사례](https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America), [SYNCROSUPPLY 제품 설명](https://www.inform-software.com/en/software/syncrosupply), [Coca-Cola HBC 사례 PDF](https://www.inform-software.com/fileadmin/user_upload/INFORM_software_brochures/Case_Study_Coca-Cola_HBC.pdf)
2. 예약제의 효과는 확립된 보편 법칙이 아니다. 로스앤젤레스·롱비치 현장 연구는 예약제가 게이트 대기열을 줄였다는 증거를 찾지 못했고, Port Botany는 장기간의 종합 정책 아래 공공도로 혼잡을 줄였지만 2011~2021년 트럭 회전시간 개선은 4.7%였으며 슬롯 예약량과 회전시간의 관계는 통계적으로 유의하지 않았다. [Giuliano & O’Brien (2007)](https://doi.org/10.1016/j.trd.2007.06.004), [Castalia/TfNSW PBLIS 성과 CBA (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf)
3. 우선순위가 높은 화물을 먼저 처리하면 그 화물의 대기는 줄어도 낮은 우선순위 화물에 대기가 전가될 수 있다. 미국 농무부가 정리한 LA 항만 사례에서는 높은 우선순위 컨테이너를 스택 상단에 배치해 해당 트럭의 대기를 없앴지만, 낮은 우선순위 컨테이너는 더 오래 기다렸다. 총 대기시간이나 전체 공급망 비용이 줄었다는 수치는 보고되지 않았다. [Ramezani & Carr (2022), USDA-AMS 보고서](https://www.researchgate.net/publication/362545136_Integrating_Terminal_Gate_Appointment_Systems_at_the_Port_of_Los_Angeles_Report_Prepared_for_USDA-AMS_USDA_Cooperative_Agreement_No_21-TMTSD-CA-0004_August_5_2022)
4. 표준 예약·대기열 모델은 시간대별 도착률과 서비스 용량을 잘못 가정하면 순위가 뒤집힌다. 현장 데이터에서는 도착 간격이 지수분포라는 가정이 부적합했던 사례가 있고, 서류 오류·점심 휴무·첫 운송을 선호하는 기사 행동·기상·공유된 실시간 혼잡정보에 대한 동시 반응이 큐를 좌우했다. [Lam, Park & Pruitt (2007)](https://www.metrans.org/assets/research/AR%2005-01%20Final%20Report.pdf), [Huynh et al. (2011)](https://doi.org/10.3141/2222-07), [Sharif, Huynh & Vidal (2011)](https://doi.org/10.1016/j.retrec.2011.06.004)
5. 항만 예약 시스템의 결과를 자동차 공장으로 직접 옮길 수 없다. 공개 문헌은 게이트·야드·운송회사 하위문제를 자주 분리하며, 생산라인의 다중 부품 동시 충족, 하역 이후 자재가 실제 사용 가능해지는 시점, 라인 정지·작지 지각 비용을 함께 평가한 공개 실증은 이번 조사에서 not found다. [Lange, Nellen & Jahn (2022)](https://tore.tuhh.de/dspace-cris-server/api/core/bitstreams/dfd68ebf-95c2-48b0-8aa4-ef804b7001aa/content)

### 근거 등급

- **현장·장기 관측:** 실제 터미널에서 수집한 설문, 트럭 이동·회전시간, 정책 성과. 다만 정책 묶음, 교통량 변화, 시간대, 데이터 정의가 섞여 인과효과를 단정할 수 없는 경우가 많다.
- **공식 운영 보고서:** 정부·항만·공공기관 보고서. 운영 규칙과 실제 KPI를 파악하는 데 유용하지만, 원자료·통제군이 공개되지 않는 경우가 있다.
- **시뮬레이션·최적화:** 알고리즘이 어떤 가정에서 작동하는지 보여준다. 현실의 개선율로 읽으면 안 된다.
- **공급업체 사례:** 제품 기능과 고객 사례의 설명으로는 유용하지만, 독립적인 인과 검증과 같은 증거는 아니다.

---

## 1. 제품 자료에서 실제로 확인되는 입력과 확인되지 않는 입력

### 1.1 INFORM SYNCROSUPPLY의 공개 설명

북미 자동차 제조사 사례는 사우스캐롤라이나의 자동차 제조사를 대상으로 트럭·트레일러 이동을 최적화하고, 트레일러 야드 운영을 통해 트럭 도착과 실제 하역을 분리했다고 설명한다. 공급업체는 예약 슬롯, 현재 도착시간, 램프 이용률, 가용 인력, 개별 적재물 우선순위 등 수천 개 요소를 고려해 트럭 이동·하역 순서를 재구성한다고 설명한다. 그러나 북미 사례 페이지는 대기·혼잡이 크게 감소했다고만 서술하며, 전후 시간, 비율, 표본 수, 관측 기간, 비교군, 신뢰구간을 제시하지 않는다. OEM 이름도 공개하지 않는다. [북미 자동차 제조사 사례](https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America)

제품 설명은 ETA 계산, GPS 기반 위치정보, 도착·출발 및 적재 준비 상태, 적재장·램프, 트레일러 야드, 운송 우선순위와 자원 배정을 기능으로 제시한다. 즉, 이 제품을 단순한 “예약시간 우선” 또는 “선착순” 알고리즘으로 설명하는 것은 부정확하다. 공개 자료상으로는 실시간 자원·상태를 반영하는 야드/도크 운영 시스템에 가깝다. [SYNCROSUPPLY 제품 설명](https://www.inform-software.com/en/software/syncrosupply)

### 1.2 입력별 확인 수준

| 입력 후보 | 공개 자료에서 확인되는 내용 | 공개되지 않은 핵심 | 반대 관점의 위험 |
|---|---|---|---|
| 예약 슬롯 | 예약된 시간 슬롯을 사용하며, 실제/예상 도착시간과 함께 운영 | 조기·지각 허용폭, 취소·노쇼 정의, 슬롯 준수 점수, 가중치, 예약 미준수 시 우선권 | 슬롯이 있다는 사실만으로 실제 도크 우선권이 생기지 않는다. 슬롯 준수는 터미널 자체 지연의 영향을 받는다. |
| 도착시간 | 현재 도착시간, ETA, GPS 위치·도착 예측을 사용 | ETA 오차의 MAE/P90, 예측 시점, 갱신 주기, 실제 도착과 예측 도착의 결합 방식 | ETA가 틀리거나 다수 차량이 같은 정보를 보고 동시에 출발하면 도착 파동이 생길 수 있다. |
| 적재물 우선순위 | 개별 적재물 우선순위, 긴급한 병목 자재를 고려한다는 설명 | 공장 생산계획·재고·BOM 연계, 시간당 라인 커버리지, 부족 임박 시간, 적재량이 배치를 완성하는지, 점수식 | “긴급 부품이 실린 트럭”과 “하역하면 실제 생산 배치를 시작할 수 있는 트럭”은 다르다. |
| 램프·인력·장비 | 램프 이용률, 가용 인력, 하역장·트레일러 야드 등 | 도크-화물 호환 제약의 세부 모델, 인력별 처리율, 장비 고장 처리 | 우선순위보다 도크·인력·야드 이동 용량이 병목이면 순위만 바꿔도 성과가 없다. |
| 하역 준비·트레일러 상태 | 적재 준비 상태, 트레일러 이동, 트럭과 하역의 분리 | 준비 완료의 검증 규칙, 품질검사·내부운반 이후 사용 가능 시점 | 트럭이 도착한 시각과 자재가 생산라인에서 사용 가능한 시각을 혼동할 수 있다. |

**판정:** 슬롯과 도착시간은 공개된 제품 입력이다. 개별 적재물의 우선순위도 공개되어 있다. 그러나 **“라인 커버리지”가 실제로 입력되는지, 입력된다면 어떤 계산으로 우선순위에 반영되는지는 not found**다. “긴급한 병목 자재”라는 제품 표현을 “현재 재고 ÷ 평균 소비량” 또는 “라인 정지까지 남은 시간”을 계산한다는 증거로 해석하면 안 된다. [INFORM 북미 사례](https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America), [제품 설명](https://www.inform-software.com/en/software/syncrosupply)

### 1.3 결정의 경계: 게이트 진입과 실제 하역 순서는 같은 결정이 아니다

북미 자동차 사례는 트레일러 야드를 통해 트럭 도착과 하역을 분리한다고 설명한다. 따라서 운영상 최소 세 가지 결정을 분리해야 한다.

1. **게이트·야드 진입:** 예약 슬롯, 실제 도착, ETA, 야드 혼잡, 입장 가능 용량.
2. **트레일러·야드 이동:** 어느 트레일러를 먼저 도크로 옮길지, 야드 트랙터·운전자·이동 경로가 가능한지.
3. **도크 하역 시작:** 도크 호환성, 작업자·지게차, 화물 준비, 하역시간, 내부 이송 가능 여부.

트럭의 게이트 도착순위가 트레일러 하역순위와 같다고 가정하면 트레일러를 야드에 내려놓고 트럭을 먼저 보내는 운영을 모델링하지 못한다. 반대로 트레일러를 옮길 수 있어도 도크·작업자가 없으면 실제 하역은 시작되지 않는다. 제품 사례가 이 두 작업을 분리한다고 설명하므로, TAKT에서도 게이트 대기, 야드 이동 대기, 도크 대기, 하역시간을 별도 이벤트로 기록해야 한다. [INFORM 북미 자동차 제조사 사례](https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America)

### 1.4 TAKT에서 사용할 수 있는 운영 정의

아래 정의는 INFORM의 비공개 구현을 추정한 것이 아니라, TAKT에서 정책을 반증 가능하게 시험하기 위한 **운영화 제안**이다.

결정 시각을 \(t\), 후보 트럭/트레일러를 \(i\), 예약 시작시각을 \(s_i\), 실제 게이트 도착시각을 \(a_i\), 시각 \(t\)에서 계산한 ETA를 \(\hat a_i(t)\)라 한다.

예약 준수는 터미널별 허용폭을 별도로 선언해 정의한다.

\[
A_i^{gate}(t)=
\mathbf{1}\{s_i-g_i^- \le a_i \le s_i+g_i^+\}
\]

- \(g_i^-\): 조기 도착 허용폭(초 또는 틱)
- \(g_i^+\): 지각 허용폭(초 또는 틱)
- \(A_i^{gate}=1\): 게이트 도착이 슬롯 허용구간 안에 있음

다음 지표는 서로 대체할 수 없다.

\[
A_i^{dock}=\mathbf{1}\{u_i^{start}\in[s_i-g_i^-,s_i+g_i^+]\}
\]

\[
A_i^{complete}=\mathbf{1}\{u_i^{end}\le s_i+g_i^+\}
\]

여기서 \(u_i^{start}\), \(u_i^{end}\)는 각각 하역 시작·종료 시각이다. 게이트에 제시간에 도착한 것, 도크 하역이 슬롯 안에 시작된 것, 하역이 슬롯 안에 끝난 것은 서로 다른 지표다. Port Botany는 슬롯 종료 후 30분 이내 도착을 late arrival, 그보다 늦은 도착을 no-show로 구분하고, 조기 도착·취소·운영자 미서비스에 별도 규칙을 둔다. 다른 항만은 30분·45분·1시간 등 다른 창을 사용하므로 보편적인 grace period는 없다. [Castalia/TfNSW PBLIS CBA (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf), [Ramezani & Carr (2022)](https://www.researchgate.net/publication/362545136_Integrating_Terminal_Gate_Appointment_Systems_at_the_Port_of_Los_Angeles_Report_Prepared_for_USDA-AMS_USDA_Cooperative_Agreement_No_21-TMTSD-CA-0004_August_5_2022)

ETA 오차는 다음처럼 정의한다.

\[
e_i(t)=a_i-\hat a_i(t)
\]

단위는 분 또는 틱이다. 예측 성능은 예측 시점별로 따로 보고한다.

\[
MAE(h)=\frac{1}{n_h}\sum_{i=1}^{n_h}|a_i-\hat a_i(a_i-h)|
\]

여기서 \(h\)는 실제 도착 전 예측 리드타임이다. ETA를 결정 입력으로 쓴다면 MAE 하나만 제시하지 말고 P50/P90 절대오차와 지각·조기 방향 편향도 기록해야 한다. INFORM의 공개 자료에서 ETA 정확도 수치는 not found다. [INFORM 제품 설명](https://www.inform-software.com/en/software/syncrosupply)

공장용 라인 커버리지는 단순 재고 커버리지와 구분한다.

\[
C_{pk}(t)=\frac{I_{pk}(t)}{\bar d_{pk}(t)}
\]

- \(I_{pk}(t)\): 공장 \(p\), 품목 \(k\)의 사용 가능한 재고(개)
- \(\bar d_{pk}(t)\): 평균 소비율(개/시간)
- \(C_{pk}(t)\): 단순 재고 커버리지(시간)

이 식은 소비율이 일정하고, 미래 확정 입고가 없으며, 재고가 즉시 사용 가능하다는 단순 가정에서만 유효하다. 보다 현실적인 부족 임박 시간은 다음과 같이 정의할 수 있다.

\[
T_{pk}^{short}(t)=
\inf\left\{\tau\ge0:
I_{pk}(t)+R_{pk}^{firm}(t,t+\tau)
-D_{pk}(t,t+\tau)\le0
\right\}
\]

- \(R_{pk}^{firm}\): 시각 \(t+\tau\)까지 사용 가능하다고 확인된 입고량(개)
- \(D_{pk}\): 같은 기간의 계획 소비량(개)
- \(T_{pk}^{short}\): 현재 시각에서 부족 발생까지 남은 시간(시간 또는 틱)

적재물 \(i\)의 우선순위를 가장 긴급한 품목의 부족시간만으로 정하면, 트럭에 든 수량이 실제 배치를 시작하기에 부족하거나 다른 필수 부품이 없어도 높은 우선순위를 받는다. TAKT에서는 “부족 임박”과 “해당 적재물을 하역하면 배치에 필요한 전체 부품 조건이 충족되는가”를 별도 특징으로 기록해야 한다. 이 주의는 TAKT의 배치 시작 규칙, 즉 모든 필수 구성품이 있어야 배치를 시작한다는 프로젝트 조건에서 나온다.

결정 시각 \(t\)에 사용 가능한 정보는 그 시각까지 시스템에 들어온 정보로 한정한다. 미래 실제 도착시각, 이후의 실제 하역시간, 아직 관측하지 못한 재고·생산소비를 점수 계산에 넣으면 미래정보 누출이다. 매 도크 해제 또는 야드 이동 자원 해제 시각에 후보 집합, 각 입력의 시각표시, 선택된 후보, 제외 이유를 저장하는 것이 재현성의 최소 조건이다.

---

## 2. 표준 방법과 숨은 가정

### 2.1 정적·동적 트럭 예약 시스템(TAS)

**공통 관행:** 정적 TAS(STAS)는 운영자가 시간대별 입장 슬롯·할당량을 공지하고 운송회사가 선호 시간대를 선택하게 한다. 동적 TAS(DTAS)는 현재 예약·대기 상태로 예상 대기시간을 갱신해 선택을 지원한다. Gang Chen, Kannan Govindan, Zhong-Zhen Yang, Tsan-Ming Choi & Liping Jiang (2013), “Terminal appointment system design by non-stationary M(t)/E_k/c(t) queueing model and genetic algorithm”, *International Journal of Production Economics*, 146(2), 694–703, DOI: https://doi.org/10.1016/j.ijpe.2013.09.001. [논문 초록·서지](https://www.sciencedirect.com/science/article/abs/pii/S0925527313003824)

이 논문이 사용하는 큐 모델의 기본 구조는 다음과 같다.

\[
M(t)/E_k/c(t)
\]

- \(M(t)\): 시간에 따라 도착률 \(\lambda(t)\)이 변하는 Poisson 도착 과정
- \(E_k\): Erlang-\(k\) 서비스시간 분포
- \(c(t)\): 시각 \(t\)에 운영 중인 병렬 서비스 창구 수
- \(S\): 서비스시간, \(E[S]=k/\mu\)로 두는 매개변수화
- \(\rho(t)=\lambda(t)E[S]/c(t)\): 근사 이용률

정적 TAS에서는 유전 알고리즘으로 시간대별 예약 할당량을 정하고, 목적은 트럭 도착을 최소한으로 조정하면서 대기열을 일정 수준 아래로 줄이는 것이다. 동적 TAS는 기존 예약을 바탕으로 실시간 대기시간을 제시해 운송회사의 선택 유연성을 높인다. [Chen et al. (2013)](https://doi.org/10.1016/j.ijpe.2013.09.001)

**실패 조건**

- 과거의 “원래 도착 선호 패턴”을 입력으로 사용하는 정적 모델은 예약제 도입 이후 데이터가 바뀌면 원래 선호를 더 이상 관측하지 못한다. 논문은 이 점을 STAS의 한계로 명시한다.
- 시간대별 도착률과 가용 창구 수가 바뀌는 시스템에 정상상태 큐 모델을 적용하면 피크·교대·점심·마감시간을 놓친다.
- 앞선 연구의 독립적인 차선별 \(M(t)/M(t)/1\) 가정은 운전자가 짧은 차선을 선택하는 실제 행동과 맞지 않을 수 있다. Chen 등은 이를 하나의 다중 서버 큐로 보는 편이 더 타당하다고 지적한다.
- 지수 서비스시간 가정에 실증 근거가 없다는 점도 해당 논문이 선행 모델의 한계로 지적한다.
- 도착 간격 분포는 터미널·시간대별로 다를 수 있으므로, 한 항만에서 맞춘 큐 모델을 다른 공장에 그대로 옮길 수 없다. [Chen et al. (2013)](https://doi.org/10.1016/j.ijpe.2013.09.001), [Lam, Park & Pruitt (2007)](https://www.metrans.org/assets/research/AR%2005-01%20Final%20Report.pdf)

### 2.2 시간대별 입장 상한과 노쇼 시나리오를 포함한 강건 예약

Nathan Huynh & C. Michael Walton (2005), *Methodologies for Reducing Truck Turn Time at Marine Container Terminals*, Southwest Region University Transportation Center, Research Report 167830-1. 공개 보고서: https://rosap.ntl.bts.gov/view/dot/29635

이 연구는 야드 구역 \(z\), 시간창 \(w\), 노쇼 시나리오 \(s\)별로 허용할 트럭 수 \(x_{zws}\)와 크레인 수 \(c_{wz}\)를 고려한다. 보고서의 기본 목적은 시나리오 확률 \(p_s\)를 가중해 허용 가능한 트럭 수를 최대화하는 것이다.

\[
\max \sum_s p_s \sum_z\sum_w x_{zws}
\]

제약의 핵심은 평균 트럭 회전시간 \(y=f(x,c)\)가 목표 \(T\)를 넘지 않도록 하는 것이다.

\[
y=f(x,c)\le T,\qquad
\sum_s p_s=1,\qquad x_{zws}\ge0
\]

여기서 \(p_s\)는 시나리오 확률, \(x_{zws}\)는 구역·시간창·노쇼 시나리오별 허용 트럭 수(대), \(c_{wz}\)는 크레인 수(대), \(T\)와 \(y\)는 분 단위 평균 회전시간이다. 이 목적은 공장 생산라인의 정지비용이 아니라 항만의 평균 트럭 회전시간과 장비 이용률에 맞춰져 있다. [Huynh & Walton (2005)](https://rosap.ntl.bts.gov/view/dot/29635)

**반대 결과:** 보고서는 도착을 평탄화하는 것이 항상 좋은 것은 아니라고 보인다. 입장 상한을 너무 낮추면 야드 크레인 이용률이 떨어지고 트럭 회전시간이 오히려 증가할 수 있다. 보고서의 특정 Barbours Cut 사례에서는 노쇼 가정이 5%, 15%, 25%일 때 최적 입장 상한이 각각 약 8, 10, 13대로 달라지는 시나리오 결과가 제시된다. 이는 특정 항만·구역·관측자료·목표 회전시간에 맞춘 결과이지, 자동차 공장의 슬롯당 권장 대수가 아니다. [Huynh & Walton (2005)](https://rosap.ntl.bts.gov/view/dot/29635)

이 연구의 핵심 경고는 예약 상한이 용량을 조절하는 수단이지, 그 자체로 생산성 향상을 보장하는 레버가 아니라는 점이다. 도크·지게차·야드 트랙터·작업자 용량이 충분하지 않으면 도착만 평탄화해도 병목은 다른 곳에 남는다.

### 2.3 개별 예약과 블록 예약

Nathan Huynh (2009), “Reducing Truck Turn Times at Marine Terminals with Appointment Scheduling”, *Transportation Research Record*, 2100(1), 47–57. DOI: https://doi.org/10.3141/2100-06

이 연구는 개별 예약(IAS)과 블록 예약(BAS)을 시뮬레이션으로 비교했다. 공개된 후속 기술 보고서 요약에 따르면, 예약제가 없는 터미널에서 개별 예약을 적절히 간격 배치하면 내부 야드 회전시간을 약 44% 줄이고 야드 크레인 이용률을 높이는 결과가 나왔다. 적절한 간격이 있으면 워크인·노쇼·최대 1시간 지각이 있어도 효과가 유지되는 시뮬레이션 결과도 보고됐다. 이것은 **시뮬레이션 결과**이지 실제 자동차 공장에서 관측한 44% 개선이 아니다. [Huynh (2009)](https://doi.org/10.3141/2100-06), [Port Trucking Final Report (2013), Huynh 연구 요약](https://maryrbrooks.ca/wp-content/uploads/2013/04/T8080-120172-Port-Trucking-Final-Report-28-Mar-2013.pdf)

이 결과는 “예약 시스템은 무조건 실패한다”는 주장에 대한 반대 증거다. 그러나 결과가 성립한 조건은 예약 간격, 야드 크레인 활용, 특정 터미널 운영조건이다. 논문은 TAKT의 다중 부품 동시 충족, 자재 사용 가능 시점, 라인 정지비용을 평가하지 않는다. 따라서 44%를 자동차 공장의 도크·생산 KPI에 적용할 근거는 not found다.

### 2.4 ETA·실시간 혼잡정보를 이용한 동적 재정렬

Omor Sharif, Nathan Huynh & Jose M. Vidal (2011), “Application of El Farol model for managing marine terminal gate congestion”, *Research in Transportation Economics*, 32(1), 81–89. DOI: https://doi.org/10.1016/j.retrec.2011.06.004

이 연구는 게이트 웹캠 등 실시간 혼잡정보를 운송회사들이 동시에 보고 반응하는 상황을 분석한다. 모두가 “지금 대기열이 짧다”고 판단해 동시에 트럭을 출발시키고, 대기열이 길어지면 모두 출발을 멈추면 도착 파동이 반복되는 이른바 whip-lash 효과가 생길 수 있다. 연구는 단순히 현재 큐를 보여주는 것보다 예상 대기시간을 예측하는 전략이 필요하다고 설명한다. 다만 이 결과는 에이전트 기반 시뮬레이션이다. [Sharif, Huynh & Vidal (2011)](https://doi.org/10.1016/j.retrec.2011.06.004)

**TAKT에 대한 의미:** ETA나 현재 대기열을 실시간 입력으로 넣는 것은 합리적이지만, 동일한 규칙을 모든 트럭·운송회사에 적용하면 동시 반응이 생길 수 있다. ETA 예측과 예약 갱신을 사용할 때는 도착률의 변동성·군집화와 예측 오차를 함께 측정해야 한다.

### 2.5 지연·노쇼를 고려한 예측-반응형 재예약

Bowei Xu, Xiaoyan Liu, Junjun Li, Yongsheng Yang, Junfeng Wu, Yi Shen & Ye Zhou (2022), “Dynamic Appointment Rescheduling of Trucks under Uncertainty of Arrival Time”, *Journal of Marine Science and Engineering*, 10(5), 695, DOI: https://doi.org/10.3390/jmse10050695. 이 연구는 도착시간 불확실성 아래에서 예약을 재조정하는 시뮬레이션 모델을 제시한다. 이 모델은 30분 전 재확인, 시간창별 허용량, 조기·지각 트럭의 재배정 규칙을 다루지만, 저자들은 **예약했으나 아예 도착하지 않는 트럭(no-show)은 모델링하지 않았다**고 한계를 밝힌다. 또한 첫 번째·마지막 시간창의 조기·지각 처리에는 경계 제약이 있다. [논문 원문](https://www.mdpi.com/2077-1312/10/5/695)

이는 중요한 실패 경계다. 지각한 차량을 다른 슬롯으로 옮기는 문제와 끝내 나타나지 않는 차량을 처리하는 문제는 다르다. 노쇼를 지각의 극단값으로만 모델링하면 슬롯 용량을 과대·과소 배정할 수 있다. 재예약 규칙은 노쇼, 취소, 워크인, 마지막 시간창, 작업자 교대, 도크 장애를 별도 사건으로 모델링해야 한다.

---

## 3. 반대 증거와 현장 실패 사례

### 3.1 로스앤젤레스·롱비치: 예약제 도입만으로 게이트 대기열이 줄지 않았다

Genevieve Giuliano & Thomas O’Brien (2007), “Reducing Port-Related Truck Emissions: The Terminal Gate Appointment System at the Ports of Los Angeles and Long Beach”, *Transportation Research Part D: Transport and Environment*, 12(7), 460–473. DOI: https://doi.org/10.1016/j.trd.2007.06.004

METRANS 최종 보고서: https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf

이 연구는 2004~2005년 LA·롱비치 항만 예약제의 현장 운영과 운송회사 반응을 조사했다. 예약제는 실제 입장 우선권이나 별도 예약 대기열을 보장하지 않았고, 예약 차량도 일반 차량과 같은 단일 대기열에서 기다리는 경우가 많았다. 터미널 내부 작업의 우선순위가 바뀌지 않으면 예약을 했다는 사실만으로 컨테이너가 준비되거나 게이트·야드 처리량이 늘어나지 않았다. [Giuliano & O’Brien (2007)](https://doi.org/10.1016/j.trd.2007.06.004), [METRANS 보고서](https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf)

보고서에서 조사한 운송회사들의 예약 이용률과 준수율은 넓게 달랐다.

- 회사별 전체 트랜잭션 중 예약 비율은 평균 약 42%, 범위는 1~90%였다.
- 예약을 실제 이용한 비율은 평균 약 63%, 범위는 6~100%였다.
- 예약제가 실제 턴타임을 줄였다고 명확히 응답한 회사는 없었다. 조사 응답 다수는 효과가 없다고 했고, 일부는 약간의 효과만 보고했다.
- 예약 트랜잭션의 평균 시간과 비예약 트랜잭션의 평균 시간을 비교한 수치도 보고되지만, 화물 종류·시간대·터미널 혼잡·예약 선택 편향을 통제한 무작위 비교가 아니다.
- 터미널 지연, 도로 혼잡, 화주 준비 지연이 예약시간 미준수의 원인으로 제시됐다. 즉, 지각을 운송회사 책임으로만 돌리기 어렵다.

이 결과를 “예약제는 효과가 없다”는 보편적 증명으로 과장해서는 안 된다. 저자들의 핵심 결론은 해당 현장·당시 구현에서 예약제가 게이트 대기열을 줄였다는 실증 증거를 찾지 못했다는 것이다. 표본·관측 설계의 한계도 있다. 다만 슬롯 준수율만 높이면 대기가 줄어든다는 가정에는 직접적인 반대 증거다. [METRANS 보고서](https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf)

### 3.2 Port Botany: 강한 제도 패키지는 공공도로 혼잡을 줄였지만, 슬롯 예약량과 터미널 회전시간은 연결되지 않았다

Castalia Strategic Advisors (2022), *Cost-Benefit Analysis of Port Botany Landside Improvement Strategy (PBLIS) Performance*, 보고서 대상 Transport for NSW. 공개 PDF: https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf

PBLIS는 단순 예약 앱이 아니다. 최소 시간당 슬롯 제공, 24시간 운영 유도, 조기·지각·노쇼에 대한 운송회사 벌칙, 터미널 운영자의 취소·미서비스·회전시간 초과에 대한 상호 벌칙, 조기 차량 대기 장소인 Truck Marshalling Area(TMA), 도로 서비스 라인과 주차 규제를 함께 도입했다. [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf)

이 제도는 예약 준수의 정의도 명시한다.

- 슬롯 종료 후 30분 이내 도착은 late arrival로 분류한다.
- 슬롯 종료 후 30분을 초과하면 no-show로 분류할 수 있다.
- 조기 도착 차량이 터미널에서 거절되면 운송회사에 벌칙이 부과될 수 있다.
- 운송회사가 슬롯 종료 24시간 전보다 늦게 취소하면 조건에 따라 비용이 발생한다.
- 터미널은 시간당 최소 54개 슬롯을 제공해야 한다.
- 터미널이 적용 회전시간 기준을 넘기면 15분마다 운송회사에 벌칙을 지급하는 상호 책임 구조가 있다. [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf)

그런데 장기 성과는 단순한 “슬롯이 많을수록 회전시간이 줄어든다”는 설명과 다르다.

- 평균 트럭 회전시간(TTT)은 2011년 32.1분에서 2021년 30.6분으로 약 4.7% 개선됐다.
- 회전시간은 2011~2016년 감소한 뒤 2016~2020년 다시 증가했다.
- 슬롯 예약량과 TTT의 관계는 보고서 Figure 3.12에서 통계적으로 유의하지 않은 것으로 표시됐다.
- 컨테이너/트럭 비율은 2011년 이후 거의 바뀌지 않아 이 지표에서 개선이 없었다.
- 보고서는 PBLIS의 가장 큰 편익을 항만 주변 도로의 교통 혼잡·배출 감소, 특히 TMA와 서비스 라인 집행의 효과로 평가한다. 터미널 내부 운영효율(TTT)의 편익은 물질적으로 크지 않을 가능성이 있다고 판단한다.
- 벌칙 기준보다 회전시간이 낮은 관측이 많아, 벌칙 자체가 개선을 유발했다고 보기 어렵다고 보고서는 설명한다.

따라서 초기 도입기의 “약 30% 회전시간 개선” 보도와 2011~2021년 장기 평균 4.7% 개선은 서로 다른 기간·비교 기준이다. 전자를 장기적으로 지속된 슬롯 알고리즘 효과로 인용하면 안 된다. PBLIS의 편익-비용비율이 2~3이라는 결론도 주로 공공도로 혼잡·배출 감소 등 전체 정책 패키지의 가치이지, 도크 시퀀싱 하나의 성과가 아니다. [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf)

**TAKT에 대한 반대 증거:** 슬롯 준수와 도착량은 도크·하역 생산성을 대변하지 않는다. 예약 시스템이 공장 바깥 대기를 줄여도 도크 대기, 하역 완료, 재고 사용 가능, 라인 정지 비용이 개선되지 않을 수 있다.

### 3.3 LA 항만의 적재물 우선순위: 높은 순위의 대기를 없애도 총대기는 줄지 않을 수 있다

S. Ramezani & C. Carr (2022), *Integrating Terminal Gate Appointment Systems at the Port of Los Angeles*, USDA-AMS Cooperative Agreement No. 21-TMTSD-CA-0004 보고서. 공개 자료: https://www.researchgate.net/publication/362545136_Integrating_Terminal_Gate_Appointment_Systems_at_the_Port_of_Los_Angeles_Report_Prepared_for_USDA-AMS_USDA_Cooperative_Agreement_No_21-TMTSD-CA-0004_August_5_2022

이 보고서는 일부 터미널이 높은 우선순위 컨테이너를 스택 상단에 배치해 해당 컨테이너를 픽업하는 트럭이 대기하지 않도록 하는 사례를 설명한다. 반면 낮은 우선순위 컨테이너는 스택 아래쪽에 있어 더 오래 기다릴 수 있다. 이 방식은 높은 우선순위 화물의 서비스 수준을 개선하지만, 전체 트럭 대기시간이 줄었다는 수치가 제시되지는 않는다. 보고서는 해당 운영 방식이 추가 개선과 시험을 필요로 한다고 설명한다. [Ramezani & Carr (2022)](https://www.researchgate.net/publication/362545136_Integrating_Terminal_Gate_Appointment_Systems_at_the_Port_of_Los_Angeles_Report_Prepared_for_USDA-AMS_USDA_Cooperative_Agreement_No_21-TMTSD-CA-0004_August_5_2022)

같은 보고서는 1시간 예약 창을 벗어나거나 노쇼한 운송회사에 65달러 벌칙을 적용한 방식이 일관되게 집행되지 않았고, 화주·터미널 등 운송회사 외부 원인으로 지각할 수 있다는 공정성 문제 때문에 효과가 제한됐다고 설명한다. 반면 컨테이너가 실제로 하역·반출 준비가 된 뒤 트럭 픽업을 예약하도록 알림을 제공하는 “push” 방식은 해당 보고서의 관찰에서 짧은 턴타임과 연결됐다. 다만 공개 보고서는 이 사례의 전체 개선 폭을 수치로 제시하지 않는다. [Ramezani & Carr (2022)](https://www.researchgate.net/publication/362545136_Integrating_Terminal_Gate_Appointment_Systems_at_the_Port_of_Los_Angeles_Report_Prepared_for_USDA-AMS_USDA_Cooperative_Agreement_No_21-TMTSD-CA-0004_August_5_2022)

**TAKT에 대한 의미:** 적재물 우선순위가 특정 부품의 커버리지만 반영하면 다른 부품·도크·작업자·내부 운반의 병목을 무시할 수 있다. 높은 우선순위 트럭의 대기시간이 줄었다는 것만으로 시스템 전체의 라인 정지·지각 비용이 줄었다고 결론 내리면 안 된다.

### 3.4 문서·거래 예외: 도착순위보다 게이트 처리의 예외가 더 큰 원인일 수 있다

I. Motono, M. Furuichi, T. Ninomiya, S. Suzuki & M. Fuse (2016), “Insightful observations on trailer queues at landside container terminal gates: what generates congestion at the gates?”, *Research in Transportation Business & Management*, 19, 118–131. DOI: https://doi.org/10.1016/j.rtbm.2016.04.001

일본 항만의 현장 연구는 잘못되거나 불완전한 서류 등 “improper documentation transactions(IDTs)”이 게이트 처리시간을 늘리는 예외 원인임을 분석했다. 나고야 사례에서 IDT 비율은 약 12.7%였고, 문서 문제가 있는 거래의 처리시간은 204.5초, 정상 거래는 165.4초로 보고됐다. 이는 예약 준수·도착시간·적재물 긴급도만으로는 설명되지 않는 처리시간 차이다. [Motono et al. (2016)](https://doi.org/10.1016/j.rtbm.2016.04.001)

**실패 조건:** 예약시간에 도착해도 운송장·입고정보·검사·화물식별이 준비되지 않으면 도크를 점유하거나 다음 작업으로 넘어가지 못한다. 따라서 예외 서류, 화물 준비 완료, 품목·수량 불일치, 안전·품질 검사 상태는 적어도 별도 상태로 기록해야 한다.

### 3.5 실제 대기 원인은 게이트 용량만이 아니다

Nathan Huynh, Frank Harder, Daniel Smith, Omor Sharif & Quyen Pham (2011), “Truck Delays at Seaports: Assessment Using Terminal Webcams”, *Transportation Research Record*, 2222(1), 54–62. DOI: https://doi.org/10.3141/2222-07

웹캠으로 트럭 대기·처리시간을 관찰한 연구는 게이트 용량 외에도 기사들이 하루 첫 운송을 일찍 시작하려는 행동, 터미널의 점심 휴무, 문제 거래(trouble transactions), 시간대·요일별 도착 변동, 악천후를 지연 원인으로 제시한다. 즉, 도착시간만 바꾸는 규칙은 휴무·문서 예외·기사의 운행전략을 해결하지 못한다. [Huynh et al. (2011)](https://doi.org/10.3141/2222-07)

### 3.6 실시간 큐 정보의 역효과: 모두가 같은 신호를 보면 도착 파동이 생긴다

Sharif, Huynh & Vidal (2011)의 에이전트 기반 연구는 모든 운송회사가 “대기열이 짧을 때 출발, 길 때 보류”라는 동일한 반응을 하면 도착 파동이 반복될 수 있음을 보인다. 이 논문은 예측 대기시간을 사용한 반응 규칙이 혼잡을 줄일 수 있다고 시뮬레이션으로 보였지만, 현장에 자동으로 적용되는 개선율을 보고한 것은 아니다. [Sharif et al. (2011)](https://doi.org/10.1016/j.retrec.2011.06.004)

**TAKT에 대한 의미:** ETA와 현재 야드 혼잡도를 모든 차량에 동일하게 노출하고 동일한 임계값으로 출발·대기를 결정하면 도착이 동기화될 수 있다. 단순 반응형 규칙과 예측형 규칙을 분리해 시험해야 한다.

---

## 4. 데이터가 보여주는 모델 가정의 실패

### 4.1 도착 간격을 지수분포로 가정하는 문제

S.F. Lam, J. Park & C. Pruitt (2007), *An Accurate Monitoring of Truck Waiting and Flow Times at a Terminal in the Los Angeles/Long Beach Ports*, METRANS Project AR 05-01 Final Report. 공개 PDF: https://www.metrans.org/assets/research/AR%2005-01%20Final%20Report.pdf

이 보고서는 LA/LB 항만 터미널에서 디지털 이미지로 트럭의 대기·흐름시간을 관찰했다. 보고서가 분석한 표본에서 도착 간격은 지수분포 가정과 잘 맞지 않았으며, 로그정규·감마 계열이 더 나은 적합 후보로 제시됐다. 보고서는 표본과 관측시간의 한계를 설명하므로, 이 분포를 모든 터미널의 정답으로 일반화해서는 안 된다. [Lam et al. (2007)](https://www.metrans.org/assets/research/AR%2005-01%20Final%20Report.pdf)

이 보고서의 한 관측 구간에서는 평균 게이트 대기시간 약 9분, 터미널 내부 흐름시간 약 31분, 전체 회전시간 약 40분이 제시된다. 90백분위는 각각 약 20분, 71분, 88분으로 평균보다 긴 꼬리가 있었다. 관측 구간이 제한되면 완결된 회전시간 표본만 남아 결과가 짧아질 수 있다는 점도 보고서가 주의한다. [Lam et al. (2007)](https://www.metrans.org/assets/research/AR%2005-01%20Final%20Report.pdf)

따라서 평균 대기시간 하나만으로 도크 우선순위를 평가하면 긴 꼬리, 시간대별 군집, 하역 이후의 내부 처리시간을 놓친다. TAKT에서는 평균뿐 아니라 P50/P90/P95, 최대값, 30초 틱 단위의 누적 대기, 라인 정지 틱을 함께 기록하는 편이 타당하다.

### 4.2 문헌이 최적화하는 시스템 경계가 좁다

Ann-Kathrin Lange, Nicole Nellen & Carlos Jahn (2022), “Truck Appointment Systems – How Can They Be Improved and What Are Their Limits?”, *Proceedings of the Hamburg International Conference of Logistics (HICL)*, Vol. 33, *Changing Tides*. 공개 원문은 CC-BY-SA 4.0으로 제공된다. https://tore.tuhh.de/dspace-cris-server/api/core/bitstreams/dfd68ebf-95c2-48b0-8aa4-ef804b7001aa/content

이 구조적 문헌검토는 136개 연구를 분류했다. 저자들은 많은 연구가 항만 전체나 모든 이해관계자 대신 개별 하위문제만 다룬다고 결론 내렸다. 문헌에서 터미널과 운송회사를 함께 고려한 비율은 약 15%, 다른 이해관계자까지 포함한 연구는 약 4%로 보고된다. 검증 방식에서도 실제 운영자료와 비교한 연구는 약 37%, 수치 실험은 약 45%, 시뮬레이션은 약 7%로 분류된다. 분류 기준은 중복 언급이 가능하므로 비율을 상호배타적인 모집단 비율로 해석해서는 안 된다. [Lange et al. (2022)](https://tore.tuhh.de/dspace-cris-server/api/core/bitstreams/dfd68ebf-95c2-48b0-8aa4-ef804b7001aa/content)

이 연구는 코로나19와 국제 분쟁으로 선박 지연, 너무 이른 컨테이너 반입, 야드 점유 증가, 재취급(reshuffle), 게이트·터미널 대기가 함께 증가한 사례도 설명한다. 즉, 슬롯과 ETA만으로는 외부 공급망 교란과 야드 저장공간·재취급을 해결할 수 없다. [Lange et al. (2022)](https://tore.tuhh.de/dspace-cris-server/api/core/bitstreams/dfd68ebf-95c2-48b0-8aa4-ef804b7001aa/content)

### 4.3 연구의 긍정 결과와 부정 결과가 갈리는 이유

Chen et al. (2013)은 밴쿠버 예약 시스템의 성공 사례와 LA/LB의 효과 미확인 결과를 함께 인용하며, 현장별 예약 운영 지침이 다르다는 점을 강조한다. Huynh (2009)는 적절한 개별 예약 간격을 갖춘 시뮬레이션에서 개선을 보였지만, Giuliano & O’Brien (2007)은 현장 예약제에서 게이트 대기 감소 증거를 찾지 못했다. [Chen et al. (2013)](https://doi.org/10.1016/j.ijpe.2013.09.001), [Huynh (2009)](https://doi.org/10.3141/2100-06), [Giuliano & O’Brien (2007)](https://doi.org/10.1016/j.trd.2007.06.004)

이 차이는 예약 알고리즘 하나의 우열로 정리할 수 없다. 슬롯 상한, 도착 준수, 터미널 내부 자원, 예약 차량의 실제 우선권, 운송회사와 터미널의 상호 책임, 대기시간 측정 경계, 자료 품질이 다르다.

---

## 5. 숫자 비교: 서로 다른 지표를 같은 효과로 오인하지 말 것

| 사례 | 보고된 수치 | 증거 유형 | 해석 및 이전 한계 |
|---|---:|---|---|
| INFORM 북미 자동차 제조사 | 대기·혼잡이 크게 줄었다는 정성 서술 | 공급업체 사례 | 전후 분·%, 표본, 기간, 기준선, 통제군 not found. |
| INFORM Coca-Cola HBC Austria | 게이트-투-게이트 시간 45% 단축, 정시 완료율 85% | 공급업체 사례 PDF | 기준선 절대분, 측정기간, 표본, 분산, 독립 검증 not found. 음료 제조·물류 사례이며 자동차 라인 커버리지의 증거가 아님. [사례 PDF](https://www.inform-software.com/fileadmin/user_upload/INFORM_software_brochures/Case_Study_Coca-Cola_HBC.pdf) |
| LA/LB 예약제 조사 | 회사별 예약 이용률 1~90%, 평균 약 42%; 예약 이행률(예약을 실제 이용한 비율) 평균 약 63%, 범위 6~100% | 현장 설문·운영자료 | 예약 이용과 슬롯 준수 자체가 낮거나 편차가 큼. 예약제가 게이트 대기열을 줄였다는 증거를 찾지 못함. [Giuliano & O’Brien (2007)](https://doi.org/10.1016/j.trd.2007.06.004) |
| Vancouver 예약 시스템 관련 조사 | 예약 준수율 85~95%로 보고된 자료가 있으나 취소 포함; 실제 예약 이행은 약 50~70%로 보고 | 공개 컨퍼런스 보고서의 2차 인용 | 예약 준수·예약 완료·정시 도착을 같은 지표로 보면 안 됨. [Davies (2013), Container Terminal Reservation Systems: Design and Performance](https://dtci.ca/wp-content/uploads/2011/10/Container-Reservation-Systems-2013-Davies-Final.pdf) |
| Port Botany PBLIS | 2011년 32.1분 → 2021년 30.6분, 약 4.7% 개선 | 장기 정부 CBA | 2011~2021 장기 비교. 슬롯 예약량과 TTT의 관계는 통계적으로 유의하지 않음. 도로 혼잡 편익과 터미널 TTT 편익을 분리해야 함. [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf) |
| Huynh (2009) 개별 예약 | 내부 야드 회전시간 약 44% 개선 | 시뮬레이션 | 적절한 간격·특정 터미널 모델. 실제 자동차 공장 실증이 아님. [Huynh (2009)](https://doi.org/10.3141/2100-06) |
| Huynh & Walton (2005) | 노쇼 5/15/25% 시나리오에 따라 최적 슬롯 상한이 달라짐 | 항만 시뮬레이션·최적화 | 특정 Barbours Cut 자료·구역·용량 조건에 한정. 보편적 예약 상한이 아님. [보고서](https://rosap.ntl.bts.gov/view/dot/29635) |
| S. Namboothiri & A. L. Erera (2008), “Planning local container drayage operations given a port access appointment system”, *Transportation Research Part E: Logistics and Transportation Review*, 44(2), 185–202 | 접근 용량 30% 증가 시 차량 생산성 10~24% 개선; 나쁜 슬롯 선택은 처리 고객 수를 최대 4% 줄일 수 있음 | 정수계획 기반 수치 실험 | 용량·운송회사 경로계획의 수치 실험이지 현장 개입 효과가 아님. [TRID 서지·초록](https://trid.trb.org/View/849023) |
| Port of LA 우선 스택 | 높은 우선순위 컨테이너의 대기는 제거될 수 있으나 낮은 우선순위 컨테이너 대기는 증가 | 정부 보고서의 운영 사례 | 총대기·총비용의 개선 수치는 not found. 우선순위는 대기 분배를 바꿀 수 있음. [Ramezani & Carr (2022)](https://www.researchgate.net/publication/362545136_Integrating_Terminal_Gate_Appointment_Systems_at_the_Port_of_Los_Angeles_Report_Prepared_for_USDA-AMS_USDA_Cooperative_Agreement_No_21-TMTSD-CA-0004_August_5_2022) |
| Nagoya 항만 서류 예외 | IDT 약 12.7%; 처리시간 204.5초 대 165.4초 | 현장 연구 | 문서 예외가 서비스시간을 늘리는 사례. 예약·라인 긴급도만으로 설명할 수 없음. [Motono et al. (2016)](https://doi.org/10.1016/j.rtbm.2016.04.001) |

**중요한 비교 규칙:** 게이트-투-게이트, 게이트 대기, 야드 회전, 도크 대기, 하역시간, 자재 사용 가능까지 걸린 시간은 서로 다른 분모·경계다. 평균 45% 단축과 OTIF 개선, 라인 정지 감소는 같은 의미가 아니다.

---

## 6. 반대 결론이 성립하는 조건

예약·시퀀싱이 효과를 낼 수 없다는 뜻은 아니다. 공개 사례를 종합하면 다음 조건이 갖춰질 때 긍정 결과가 나올 가능성이 높다.

1. **슬롯이 실제 처리 용량과 연결됨:** 시간대별 슬롯 수가 도크·게이트·작업자·야드 이동 용량과 맞아야 한다. 상한을 지나치게 낮추면 크레인·도크가 놀고 트럭 회전시간이 증가할 수 있다. [Huynh & Walton (2005)](https://rosap.ntl.bts.gov/view/dot/29635)
2. **양쪽 당사자에게 책임이 있음:** Port Botany는 운송회사뿐 아니라 터미널 운영자에게도 서비스 지연·슬롯 취소·미서비스 책임을 부과했다. LA/LB의 단순 예약제와 달리 슬롯을 실제 운영 약속으로 만드는 장치가 있었다. 다만 장기 TTT 개선과 슬롯 예약량 사이의 유의한 관계는 확인되지 않았다. [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf)
3. **화물 준비 완료와 예약을 연결함:** 컨테이너·트레일러가 실제 준비된 뒤 픽업·하역 예약을 할 수 있으면, 준비되지 않은 화물을 위해 트럭이 일찍 오는 문제를 줄일 수 있다. [Ramezani & Carr (2022)](https://www.researchgate.net/publication/362545136_Integrating_Terminal_Gate_Appointment_Systems_at_the_Port_of_Los_Angeles_Report_Prepared_for_USDA-AMS_USDA_Cooperative_Agreement_No_21-TMTSD-CA-0004_August_5_2022)
4. **시간대별 도착·서비스 분포가 맞음:** 비정상 도착률, 실제 서비스시간 분포, 교대·휴무·문서 예외를 모델에 넣어야 한다. [Chen et al. (2013)](https://doi.org/10.1016/j.ijpe.2013.09.001), [Lam et al. (2007)](https://www.metrans.org/assets/research/AR%2005-01%20Final%20Report.pdf)
5. **동적 재예약이 노쇼·워크인·마지막 슬롯을 처리함:** 지각만 처리하는 모델은 노쇼와 취소를 제대로 처리하지 못한다. [Xu et al. (2022)](https://www.mdpi.com/2077-1312/10/5/695)
6. **성과지표가 시스템 경계를 포함함:** 항만 바깥 대기, 내부 대기, 재취급, 실제 하역, 자재 사용 가능시각까지 함께 측정해야 한다. PBLIS처럼 공공도로 혼잡을 줄인 정책이 터미널 내부 회전시간 개선과는 다른 편익을 낼 수 있다. [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf)

Port Botany의 초기 성과와 장기 평가가 다른 이유를 단일 알고리즘의 성능 저하로 단정할 수는 없다. 도입 초기의 기준선, 교통량, 24/7 운영 전환, TMA, 벌칙·서비스 기준, 상업적 인센티브가 함께 바뀌었기 때문이다. 장기 CBA는 단순 전후 비교만으로 인과를 주장하기 어렵다고 명시한다. [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf)

---

## 7. 공개 데이터·벤치마크·오픈소스 구현

### 7.1 공개 데이터와 보고서

| 자료 | 접근 가능 범위 | 이용 조건·한계 | TAKT에서 쓸 수 있는 용도 |
|---|---|---|---|
| METRANS AR 05-01, Lam et al. (2007) | 공개 PDF, 관측 방법과 게이트 대기·흐름·회전시간 분포 | 원본 이미지·트럭별 원자료 CSV는 not found. 한 항만·한정된 관측시간. | 도착 간격·서비스시간 분포의 지수분포 가정 반증, P50/P90 기준선. [PDF](https://www.metrans.org/assets/research/AR%2005-01%20Final%20Report.pdf) |
| METRANS AR 04-06, Giuliano & O’Brien | 공개 PDF, 예약 이용률·운송회사 설문·현장 운영 비교 | 트럭별 원시 이벤트 데이터 not found. 조사·표본 범위 제한. | 예약 이용·준수와 효과가 별개라는 스트레스 시나리오. [PDF](https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf) |
| Huynh & Walton (2005), SWUTC 보고서 | 공개 보고서, Barbours Cut 터미널 사례와 시뮬레이션 입력·시나리오 | 원시 개별 트럭 CSV는 not found. 2003년 특정 터미널 조건. | 노쇼 5/15/25% 민감도 시나리오, 슬롯 상한과 크레인 이용률의 상충관계. [보고서](https://rosap.ntl.bts.gov/view/dot/29635) |
| Philip Davies (2013), *Container Terminal Reservation Systems: Design and Performance*, 5th International Urban Freight Conference, Long Beach, California | 공개 PDF, 여러 항만의 예약 창·준수·운영자 설문·사례 비교 | 보고서의 원자료·라이선스 조건 not found. 일부 수치는 다른 기관 보고서의 2차 인용. | 슬롯 준수·취소·실제 이행의 구분, 외부 대기시간 측정. [PDF](https://dtci.ca/wp-content/uploads/2011/10/Container-Reservation-Systems-2013-Davies-Final.pdf) |
| Castalia/TfNSW PBLIS CBA (2022) | 공개 PDF, 2011~2021 성과 시계열·슬롯·TTT·벌칙·정책 구성 | 원시 OPS/CEOS 데이터 다운로드 not found. 보고서 내 장기 집계·평가. | 슬롯 수와 회전시간의 관계가 유의하지 않을 수 있는 장기 holdout 참고. [PDF](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf) |
| Port of Los Angeles Port Optimizer / Daily Performance | 일별 예약 booked/fulfilled 성과를 터미널별·전체로 공개; Control Tower 등록은 일반 사용자에게 열려 있다고 안내 | 예약 fulfilled는 정시 도착과 동일하지 않음. 상세 트럭 회전시간은 등록이 필요하며, 트럭별 공개 원자료·재사용 라이선스는 not found. | 예약 완료율과 실제 정시 도착을 분리하는 데이터 모델. [Port Optimizer](https://www.portoflosangeles.org/business/supply-chain/port-optimizer) |

Port of LA의 일별 booked-versus-fulfilled 성과는 예약 시스템 운영을 관찰할 수 있는 공개 집계자료다. 그러나 “fulfilled”는 예약이 이행됐다는 상태이며, 공개 페이지에 트럭별 실제 게이트 도착시각과 슬롯시각이 모두 제공되는 것은 아니다. 따라서 이를 그대로 slot-adherence 정답 레이블로 사용하면 안 된다. [Port Optimizer](https://www.portoflosangeles.org/business/supply-chain/port-optimizer)

### 7.2 공개 소스 코드

| 저장소 | 라이선스·상태 | 구현 범위 | TAKT 적합성·주의 |
|---|---|---|---|
| [spartalab/port-simulation](https://github.com/spartalab/port-simulation) | MIT License | MAPS: 트럭·선박·야드 장비가 있는 일반 항만 시뮬레이션. 저장소 README는 v0.1 Beta 및 합성 입력을 설명. | 항만 이벤트·자원 대기 구조를 참고할 수 있지만, 자동차 생산라인·라인 커버리지 기반 도크 우선순위의 검증된 구현은 아님. [LICENSE](https://github.com/spartalab/port-simulation/blob/main/LICENSE) |
| [GBarbo/stochastic-scheduling-cross-docking](https://github.com/GBarbo/stochastic-scheduling-cross-docking) | MIT License | OR-Tools CP-SAT 기반 크로스도킹 스케줄러. README가 설명하는 현재 구현은 결정론적 모델이며, 저장소 이름과 달리 확률적 모델은 향후 작업으로 남아 있음. | 도크·작업 시퀀싱의 결정론적 기준 구현으로 참고 가능. 실제 운영자료·확률적 ETA 검증은 not found. [LICENSE](https://github.com/GBarbo/stochastic-scheduling-cross-docking/blob/main/LICENSE) |
| [do-ryan/container-terminal-truck-scheduling-mip](https://github.com/do-ryan/container-terminal-truck-scheduling-mip) | 기본 브랜치에서 LICENSE 파일 not found | MIP/CP 기반 트럭·터미널 스케줄링 실험 코드로 설명됨. Gurobi/CPLEX 등 상용 솔버 의존 가능. | 공개 저장소라는 이유만으로 재사용 권리가 생기지 않는다. 라이선스 확인 전 코드 복제·배포 금지. |
| [j-d-b/tas-server](https://github.com/j-d-b/tas-server) | 기본 브랜치에서 LICENSE 파일 not found | 트럭 예약 시스템 서버/API 코드. 최적화 우선순위 알고리즘 구현은 not found. | API 구조 참고만 가능. 라이선스 확인 전 재사용 금지. |

INFORM SYNCROSUPPLY의 소스 코드, 학습 데이터, 우선순위 가중치, 알고리즘의 재현 가능한 벤치마크는 not found다. 위 오픈소스는 구조·기준 정책을 비교하는 재료이지 INFORM과 동등한 구현이나 자동차 공장 검증 데이터가 아니다.

---

## 8. TAKT에서 재현할 반증 실험

### 8.1 가설을 분리한다

하나의 결합 점수만 시험하면 어떤 입력이 효과를 냈는지 알 수 없다. 다음 정책을 별도 팔로 비교한다.

- **B0 기준선:** 현재 TAKT의 야드·도크 순서 규칙을 그대로 사용한다.
- **B1 선착순:** 실제 게이트 도착시각 기준 FCFS.
- **B2 슬롯 우선:** 사전에 선언한 조기·지각 허용창 안에 도착한 차량을 우선한다. 취소·노쇼는 별도 상태로 처리한다.
- **B3 ETA 우선:** 결정 시각에 계산된 ETA를 사용한다. 미래 실제 도착시각을 사용하지 않는다.
- **B4 부족 임박 우선:** \(T_{pk}^{short}\)가 짧은 품목을 실은 적재물을 우선하되, 해당 적재물의 수량이 배치 시작 조건을 충족하는지 별도 기록한다.
- **B5 결합 정책:** B2~B4를 결합한다. 가중치·동률 처리·제외 조건은 학습판에서만 정하고 holdout 전에 고정한다.

각 정책은 같은 트럭 수, 도크 수, 인력, 하역시간 분포, 경로, 운전·휴식 규칙, 재고·생산계획을 사용한다. 도크 우선순위만 바꿔야 한다.

### 8.2 결정 시점 로그

각 도크 해제 또는 야드 이동 자원 해제 이벤트마다 다음을 저장한다.

| 필드 | 저장 내용 |
|---|---|
| 결정 식별자 | 판, 시드, 틱, 도크·야드 자원, 후보 집합 |
| 예약 | 예약 슬롯, 슬롯 생성시각, 취소시각, 조기·지각 허용창 |
| 도착 | ETA 예측값·예측 생성시각, 실제 게이트 도착시각, ETA 오차 |
| 적재물 | 품목, 수량, 목적 공장, 생산 배치 요구량, 하역 준비 상태 |
| 생산 영향 | 품목별 재고, 계획 소비, 확정 입고, 부족 임박 시간, 배치 시작 가능 여부 |
| 자원 | 도크 호환성, 작업자·지게차·야드 트랙터 가용성, 예상 하역시간 |
| 정책 결정 | 선택된 트럭/트레일러, 점수 구성요소, 선택 이유, 제외된 후보와 이유 |
| 실제 결과 | 야드 진입, 도크 도착, 하역 시작·종료, 자재 사용 가능시각, 배치 시작, 라인 정지·지각 |

30초 틱으로 시뮬레이션을 진행하더라도, 결정 이벤트가 발생하지 않은 틱에 가짜 재정렬을 기록하지 않는다. 정책의 의사결정 시점과 정보 가용 시점을 분리해야 한다.

### 8.3 기준판과 holdout

- **학습·정책 선택:** EU-LEIPZIG 보드의 사전 지정 시드 집합에서 B1~B5의 파라미터를 고른다.
- **Holdout:** Skoda Mladá Boleslav 보드 전체와 학습에 사용하지 않은 시드를 봉인한다. holdout 결과를 보고 가중치·슬롯 허용창·우선순위를 다시 조정하지 않는다.
- 각 실행은 프로젝트 기준과 동일하게 24,780틱(약 8.6일), 1틱=30초로 한다.
- 모든 팔은 같은 시드를 짝지어 실행한다. 트럭·도크·작업자·법규 위반 여부는 동일 조건으로 유지한다.
- 기존 판정 계약의 상대 총비용 한계와 OTIF 비열등성 마진을 사용한다. 이 계약의 실제 수치가 현재 조사 요청에 제공되지 않았으므로 임의의 수치를 만들지 않는다(not found).

### 8.4 스트레스 조건

다음은 자동차 공장의 실측 분포라고 주장하는 값이 아니라, 공개 항만 연구에서 사용된 시나리오를 참고해 강건성을 확인하는 **시험 설정**이다.

- 노쇼율: 5%, 15%, 25%. Huynh & Walton (2005)의 항만 시뮬레이션 시나리오를 가져온 것이며 자동차 공장의 실측 노쇼율은 not found다. [보고서](https://rosap.ntl.bts.gov/view/dot/29635)
- 지각: 0분, 30분, 60분. Huynh (2009)의 항만 시뮬레이션에서 최대 1시간 지각을 다룬 조건을 참고한다. [논문](https://doi.org/10.3141/2100-06)
- ETA 오차: 프로젝트에서 실제 수집한 오차 분포를 우선 사용한다. 실측이 없으면 임의의 정확도 수치를 가정하지 않고, 예측 오차를 별도 파라미터로 스윕한다.
- 자원 부하: 정상, 도크·작업자 부족, 야드 이동 자원 부족, 하역시간 꼬리 증가를 분리한다.
- 적재물 상태: 모든 필수 부품을 충족하는 화물, 일부 품목만 긴급한 화물, 수량 부족 화물, 하역 후 내부 이송·검사로 즉시 사용 불가능한 화물을 구분한다.

### 8.5 평가 지표

주 평가값은 TAKT의 기존 장부를 유지한다.

\[
C_{total}=C_{stop}+C_{late}+C_{truck}+C_{inventory}+C_{other}
\]

OTIF는 요청된 정의대로 run 안에 due인 작업지시 중 due date까지 닫힌 비율로 계산한다. 여기에 원인 분석용 보조지표를 추가한다.

- 게이트 대기시간 P50/P90
- 야드 이동 대기시간 P50/P90
- 도크 대기시간 P50/P90
- 하역시간 및 자재 사용 가능까지의 시간
- 도크·작업자·야드 트랙터 이용률
- 하역 재취급·재배치 횟수
- 라인 정지 틱, 정지 비용
- 마감일 내 완료 작업지시 수, 마감일 이후 완료 작업지시 수
- run 종료 시 미완료 작업지시 수와 경과 지각시간

마지막 보조지표가 필요한 이유는 현재 프로젝트 장부에서 지각비용이 작업지시 종료 시점에 한 번 부과되므로, run 종료까지 닫히지 않은 작업지시의 누적 지각이 총비용에서 빠질 수 있기 때문이다. 기존 장부를 바꾸지는 말고, 미완료 작업지시의 누적 지각과 backlog를 별도 보고해 정책이 늦은 주문을 더 많이 남기는 방식으로 비용을 낮춰 보이는지 확인한다.

### 8.6 판정과 무효화 조건

시드 쌍 \(s\)마다 다음 차이를 계산한다.

\[
d_s=C_{policy,s}-C_{B0,s}
\]

\[
\bar d=\frac{1}{n}\sum_{s=1}^{n}d_s
\]

짝지어진 차이의 95% 신뢰구간을 보고한다. 기존 판정 계약의 비용 한계와 OTIF 마진을 사전에 적용한다.

**방법을 무효화하거나 채택을 거부할 조건**

1. B2(슬롯 우선)가 예약 준수율만 높이고 총비용·라인 정지·OTIF를 개선하지 못한다.
2. B3(ETA 우선)의 효과가 예측 오차가 작고 노쇼가 없는 조건에서만 나타나며, holdout에서 사라진다.
3. B4(부족 임박 우선)가 높은 우선순위 적재물을 골랐지만 실제로 배치를 시작하지 못한다. 특히 다른 필수 부품이 없어 배치가 시작되지 않는 경우가 반복되면 “라인 커버리지” 점수는 실제 생산가치를 대변하지 못한다.
4. B5 결합 정책이 게이트·도크 대기만 줄이고 라인 정지비용·지각비용·총비용을 개선하지 못한다.
5. holdout 보드에서 효과 방향이 반대로 바뀌거나 기존 판정 계약의 OTIF 마진을 위반한다.
6. 같은 결정 시점의 후보 적재물에 대해 save/restore 분기 실험으로 구한 실제 한계비용 절감과 우선순위 점수의 순위 상관이 양수가 아니거나, 상위 우선순위가 무작위·FCFS보다 더 낮은 한계비용 절감을 보인다.

총비용 차이의 신뢰구간이 0을 포함하면 “개선이 입증됐다”고 하지 않고 inconclusive로 판정한다. 신뢰구간 전체가 0보다 크면 비용이 증가한 것이므로 정책을 기각한다. 비용이 낮아져도 OTIF가 사전 등록한 비열등성 마진을 넘게 악화되면 기각한다.

### 8.7 가장 중요한 반증 질문

이 방법의 성공을 “예약시간을 잘 지켰다” 또는 “트럭이 빨리 게이트를 통과했다”로 정의하지 않는다.

**실제 검증 질문은 다음 하나다.**

> 결정 시점에 선택한 트럭/트레일러를 먼저 하역했을 때, 동일한 상태에서 다른 후보를 선택했을 경우보다 run 전체의 정지·지각·운송·재고 비용이 실제로 낮아지고, OTIF가 악화되지 않는가?

이 질문에 대한 답이 holdout에서도 유지되지 않으면, 슬롯 준수·도착시간·라인 커버리지 점수는 TAKT의 목적함수에 맞는 하역 우선순위 방법이라고 할 수 없다.

---

## 9. 증거 수준별 최종 판정

### 확립된 사실

- 슬롯 예약과 슬롯 준수는 서로 다른 상태이며, 예약 완료·정시 도착·하역 시작·하역 완료를 구분해야 한다. Port Botany와 Vancouver 자료에서 각기 다른 시간창·취소·노쇼 정의가 사용된다. [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf), [Davies (2013)](https://dtci.ca/wp-content/uploads/2011/10/Container-Reservation-Systems-2013-Davies-Final.pdf)
- 예약제 성과는 현장별로 다르다. LA/LB는 게이트 대기 감소 증거를 찾지 못했고, Port Botany는 정책 패키지로 도로 혼잡을 줄였지만 장기 TTT 개선은 4.7%였으며 슬롯 예약량과 TTT 관계는 유의하지 않았다. [Giuliano & O’Brien (2007)](https://doi.org/10.1016/j.trd.2007.06.004), [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf)
- 도착·서비스 분포, 예외 거래, 작업시간, 운영시간, 장비 용량이 대기열에 영향을 준다. [Lam et al. (2007)](https://www.metrans.org/assets/research/AR%2005-01%20Final%20Report.pdf), [Huynh et al. (2011)](https://doi.org/10.3141/2222-07), [Motono et al. (2016)](https://doi.org/10.1016/j.rtbm.2016.04.001)

### 논쟁 중이거나 조건부인 주장

- 동적 ETA·예약 재조정이 모든 현장에서 대기를 줄인다는 주장.
- 예약 슬롯 준수율이 도크 처리량·생산라인 정시율을 대변한다는 주장.
- 우선순위 화물의 대기시간 감소가 시스템 전체 비용 감소를 뜻한다는 주장.
- 실시간 혼잡정보를 공유하면 트럭 도착이 안정화된다는 주장.
- 항만 게이트·야드 연구에서 얻은 수치가 자동차 공장의 다중 부품 배치·라인 정지 문제에 그대로 적용된다는 주장.

### not found

- INFORM SYNCROSUPPLY의 공개 우선순위 가중치·알고리즘·코드.
- INFORM 북미 자동차 제조사 사례의 전후 수치, 표본, 관측기간, 신뢰구간, 독립 평가.
- INFORM의 라인 커버리지 산식, 재고·BOM·생산계획 연동의 공개 증거.
- 자동차 공장의 실제 트럭별 ETA·예약·적재물·도크·하역·라인 정지 원자료 공개 데이터.
- 라인 커버리지 기반 도크 우선순위를 검증하는 공개 벤치마크.
- 위 항만·크로스도킹 오픈소스 구현에서 TAKT의 OTIF·라인 정지 장부까지 검증한 결과.

---

## 10. 우리 사례에 대한 최종 권고 → 근거

| 권고 | 우리 사례에서 바꿀 점 | 근거 출처 |
|---|---|---|
| 예약 준수와 도착시간을 분리 | 예약 슬롯, ETA, 실제 게이트 도착, 도크 하역 시작·완료를 별도 필드로 기록한다. 슬롯 준수율을 하역 성과로 사용하지 않는다. | [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf), [Davies](https://dtci.ca/wp-content/uploads/2011/10/Container-Reservation-Systems-2013-Davies-Final.pdf) |
| 트럭·트레일러·도크 결정을 분리 | 트럭 게이트 진입, 야드 트레일러 이동, 도크 하역 시작을 별도 이벤트로 모델링한다. | [INFORM 북미 자동차 사례](https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America) |
| 라인 커버리지를 검증 가설로 취급 | INFORM의 공개 산식이라고 주장하지 않는다. TAKT에서 부족 임박 시간과 배치 완성 가능성을 별도 변수로 시험한다. | [INFORM 제품 설명](https://www.inform-software.com/en/software/syncrosupply), [Lange et al. (2022)](https://tore.tuhh.de/dspace-cris-server/api/core/bitstreams/dfd68ebf-95c2-48b0-8aa4-ef804b7001aa/content) |
| 슬롯 상한을 고정값으로 만들지 않음 | 노쇼·지각 시나리오와 도크·작업자 이용률을 함께 스윕한다. 너무 낮은 상한이 장비를 놀게 하는지 확인한다. | [Huynh & Walton (2005)](https://rosap.ntl.bts.gov/view/dot/29635) |
| 큐 모델의 분포를 실제 로그로 검증 | 지수분포·정상상태를 기본값으로 가정하지 않고 시간대별 도착·서비스 분포와 P90을 검증한다. | [Chen et al. (2013)](https://doi.org/10.1016/j.ijpe.2013.09.001), [Lam et al. (2007)](https://www.metrans.org/assets/research/AR%2005-01%20Final%20Report.pdf) |
| 우선순위가 대기만 재분배하는지 확인 | 고우선순위 트럭의 대기 감소뿐 아니라 전체 트럭 대기, 라인 정지, 지각, 총비용을 평가한다. | [Ramezani & Carr (2022)](https://www.researchgate.net/publication/362545136_Integrating_Terminal_Gate_Appointment_Systems_at_the_Port_of_Los_Angeles_Report_Prepared_for_USDA-AMS_USDA_Cooperative_Agreement_No_21-TMTSD-CA-0004_August_5_2022) |
| 공급망 전체의 책임·용량을 함께 본다 | 운송회사만 지각 책임을 지게 하지 말고, 도크 미서비스·터미널 지연·슬롯 취소도 기록한다. | [Castalia/TfNSW (2022)](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Castalia_PBLIS_Cost_Benefit_Analysis_2022.pdf), [Giuliano & O’Brien (2007)](https://doi.org/10.1016/j.trd.2007.06.004) |
| 보드·시드를 분리한 holdout을 사용 | Leipzig에서 정책을 선택하고 Mladá Boleslav 및 미사용 시드에서 효과 방향이 유지되는지 검증한다. | [Lange et al. (2022)](https://tore.tuhh.de/dspace-cris-server/api/core/bitstreams/dfd68ebf-95c2-48b0-8aa4-ef804b7001aa/content) |

**최종 결론:** 슬롯 준수와 도착시간은 운영 제약·예측 정보이고, 라인 커버리지는 공장 생산 우선순위의 후보 정보다. 어느 하나도 그 자체로 최적 하역순위를 보장하지 않는다. TAKT에서 이 방법을 채택할 근거는 “대기시간이 줄었다”가 아니라, 사전에 정한 holdout 보드·시드에서 라인 정지와 지각을 포함한 총비용이 실제로 낮아지고 OTIF가 유지된다는 재현 결과여야 한다.
