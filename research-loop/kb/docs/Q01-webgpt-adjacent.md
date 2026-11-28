---
id: Q01-webgpt-adjacent
question_id: Q01
domain: logistics
source: webgpt-adjacent
title: 차가 하차지에 머물 때 상하차 자리 혼잡 — 빈 복귀를 없애도 가용 차가 안 느는 이유
origin: 복귀 선택 실험(v1305) — 빈 복귀 점유 24.56%p 가 사라졌는데 가용 0대 틱은 90.35% → 90.16%, 상하차 자리 대기 약 1.7배
---
# Q01 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공차를 없앤 뒤에도 차가 부족하고 도크가 붐비는 이유: 이웃 산업의 제어·운영·경제학 관점

조사 기준일: 2026-11-29. 범위: 2021–2026년 연구를 중심으로, 필요한 고전 이론만 보조적으로 사용한다. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q01/webgpt.md 를 먼저 GitHub에서 읽었다. 기존 보고서의 Toyota 사례, Meyer–Amberg, Wirth–Emde, Kingman·Whitt, Powell 계열 ADP, Roser 계열 active-period, BMW Spartanburg 사례 및 일반적인 계측 제안은 재서술하지 않고, 그 결론을 바꾸거나 구체화하는 새로운 자료와 판정법을 중심으로 조사했다.

## 0. 요약 및 판정

이번 관점에서 가장 중요한 발견은 공차 비용을 줄이는 정책, 운송 요청을 많이 처리하는 정책, 그리고 최종 제품의 납기를 지키는 정책이 서로 다른 최적화 문제라는 점이다. 이 차이는 공차 운송의 경제학, 항만의 도착량 제어, 승차 공유의 차량 재배치, 제조업의 병목 연구에서 각각 다른 형태로 나타난다.

- **강한 근거:** 공차는 시장의 방향별 수요 불균형·검색 마찰·제약에 의해 발생한다. 강제 복귀 삭제는 그중 하나만 제거하는 조치다. Yang (2024), World Bank Working Paper 10775: https://documents1.worldbank.org/curated/en/099308205162416769/pdf/IDU13a832572156cb144151a0da19bc635c5cd88.pdf
- **강한 조건부 근거:** 도착 시간을 조절하는 것과 물리적 처리 용량을 늘리는 것은 다른 레버다. 호주 벌크항의 DES에서는 처리량 수준에 따라 유리한 혼잡 완화책이 달랐다. Neagoe et al. (2021): https://doi.org/10.1016/j.simpat.2021.102362
- **반례를 포함한 근거:** 최근접 배차는 언제나 나쁜 것이 아니다. 저활용 승차 공유 차량에서는 일부 복잡한 매칭보다 최근접이 유리했다. 재배치의 이득과 공차 비용 역시 부하 수준에 의존한다. Ackermann & Rieck (2023): https://doi.org/10.1016/j.ejtl.2023.100109
- **새로운 자동차 직접 근거:** 2026년 JIT 밀크런 연구는 고정 경로를 전부 폐지하지 않고도, 겹치는 경로와 긴급운송을 생산 순서 변경에 대한 유연성으로 활용한다. Baals, Emde & Jabali (2026): https://doi.org/10.1287/trsc.2025.0189
- **방법론적 근거:** 병목은 대기열, 자원 상태, 또는 둘의 결합을 이용해 찾을 수 있으며 어느 한 지표도 모든 구조에 적합하지 않다. Skoogh et al. (2023): https://doi.org/10.1080/21693277.2023.2283031

**TAKT 판정:** 빈 복귀 제거를 되돌려야 한다거나 무조건 채택해야 한다는 결론은 모두 유보한다. 가설은 '빈 복귀 제거 → 운송 기회 증가 → 도크와 상류 흐름에 부하 재배분 → 조립의 동시 부품 가용성 개선은 제한'이다. 경쟁 가설은 실제 차량 부족의 지속, 화물 준비의 지연, 도크 서비스 시간 구성 변화, 짧고 잦은 상류 작업의 선택 편향, 종료 경계의 작업 누락이다. 원시 이벤트 로그와 자원별 개입 결과 없이 어느 가설이 맞는지 판단할 수 없다.

## 1. 내부 관측을 이웃 산업의 공통 문제로 다시 표현

프로젝트 자료(내부 잠정 계측, 외부 산업 통계 아님): EU-LEIPZIG, 트럭 29대, 동일 시드 15짝, 24,780틱/판, 1틱=30초. 한 판은 206.5시간이다. 기존 일반 조사 및 프로젝트 00-PROJECT-BRIEF.md와 사용자 제공 조건에 근거한다. 기존 조사 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q01/webgpt.md

| 관측 | 기존 → 변경 또는 변화 | 해석상 주의 |
|---|---:|---|
| 강제 빈 복귀 차량시간 비율 | 24.56% → 거의 0% | 모든 공차 거리·시간이 0이라는 뜻 아님 |
| 유휴 트럭 0대인 틱 비율 | 90.35% → 90.16% | 차량별 평균 가동률과 다름 |
| trips | +18% | 동일한 방문·운송 단위인지 확인 필요 |
| 상하차 도크 대기 | 약 1.7배 | 총 대기인지 방문별 평균인지 확인 필요 |
| 상류 납품 | +26%~+172% | 공장별 기준 분모가 다를 수 있음 |
| 조립 납품 | +9%~+10% | 납품 횟수는 완성 작지 수와 다름 |
| 정시율 | +3.06%p [2.07, 4.11] | 내부 잠정 구간 |
| 총비용 | +3.27% [-2.31, 8.82] | 방향 미확정; 내부 잠정 구간 |

마지막 두 구간의 산정법은 이번 조사에서 재검증하지 않았다. 외부 논문의 결과와 혼합하여 신뢰구간을 해석하지 않는다.

### 1.1 유한 용량 순환망의 관점 (본 보고서의 모델화)

트럭은 반복 사용되는 유한 자원이다. 차량 수를 N, 시간 범위를 T, 각 차량의 상태별 점유시간을 H_k라 하면 동일한 차량 집합이 전 구간에 존재할 때 다음은 정의에 따른 항등식이다.

$$
\sum_k H_k=NT,\qquad f_k=H_k/(NT).
$$

상태 k는 적재 주행, 강제 공차 복귀, 기타 공차, 도크 접근/대기, 실제 하역·상차, 화물 준비 대기, 법정 휴식, 유휴, 기타로 배타적으로 나눈다. H_k의 단위는 차량·시간 또는 차량·틱이다. 법정 휴식과 동시 대기처럼 겹칠 수 있는 사유는 별도 플래그로 둔다. 합이 1이 되지 않으면 계측부터 수정한다.

예를 들어 같은 총 차량시간 분모를 사용한 경우, 강제 복귀 감소분은 약 0.2456 × 29 × 206.5 = 1,471 차량·시간/판이다. 이는 실제 회수된 생산적 시간 측정값이 아니라 내부 잠정 비율을 그대로 대입한 조건부 산술 예시다. 나머지 상태별 증가분의 합이 이를 상쇄해야 한다. 동일 시드에서 분모가 달라지면 각 짝의 원시 시간으로 다시 계산한다.

또 다른 중요한 분해: 도크 대기 합 W_tot = 방문 수 V × 방문당 평균 대기 w. 1.7배가 전체 대기시간의 비율이고 도크 방문 수가 trips와 정확히 같은 비율(1.18)로 늘었다면, 방문당 대기의 비율은 1.7/1.18 ≈ 1.44다. 단순히 방문 수가 많아졌다는 설명만으로는 부족하다. 그러나 1.7배가 이미 평균 대기이거나 한 trip에 여러 도크 방문이 포함되면 이 계산은 성립하지 않는다. **원자료에서 지표 정의를 우선 확인**한다.

정시율·정지비용의 최종 대상이 조립이라는 점 때문에 운송 방문 수를 생산성으로 사용하는 것도 피한다. 다음 세 가지를 동시에 분리한다: 운송량(부품 단위·팔레트·톤), 이동량(차량·km 및 적재 톤·km), 조립의 유효 산출(배치 수, 주문 수·수량, 정지 틱). 공식 통계도 거리·운송량·거리 가중 운송량을 구분한다. Eurostat, Road transport statistics: https://ec.europa.eu/eurostat/web/transport/information-data/road-transport

## 2. (a) 화물 경제학과 자동차 JIT: 공차 자체가 목표가 되어서는 안 된다

### 2.1 공차 발생 원인의 분해: 2024–2026년 근거

Ron Yang (2024), Geographic Imbalance, Search Frictions, and Regulation: Causes of Empty Miles in Freight Trucking, World Bank Policy Research Working Paper 10775. 40년, 27개국에 걸친 기존 실증 추정치의 메타분석에서 평균 공차 거리 비율을 29%로 보고했다. 제시한 세 가지 원인은 지역별 수요 불균형, 검색·매칭 비용, 규제 장벽이다. 작업 논문이며 개별 OEM 차량군에 대한 실험은 아니다. 원문: https://documents1.worldbank.org/curated/en/099308205162416769/pdf/IDU13a832572156cb144151a0da19bc635c5cd88.pdf

Eurostat, Road freight transport by journey characteristics, 2026년 9월 갱신(2025년 자료): EU 공차 차량·km의 비중 21.8%, 국내 운송 26.0%, 국제 운송 12.9%. 운송 전반의 국가 조사 통계로서 공차 복귀 시간 비중과 다르다. 원문(표·공차 운행 절): https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=2755167207567350 ; 통계 데이터베이스: https://ec.europa.eu/eurostat/databrowser/view/ROAD_GO_TA_TOTT/default/table?lang=en

Dario Farren, Ricardo Giesen, Luis Ignacio Rizzi (2024), The economics of empty trips, Economics of Transportation 39, 100361. 양 지역 사이의 과점 모형에서는 사업자 분절과 이질성이 공차를 유발할 수 있고 공차의 외부비용으로 인해 사적 균형과 사회적 최적이 달라진다. 시장 균형 모델이지 중앙 통제 OEM에 대한 직접 실증은 아니다. https://doi.org/10.1016/j.ecotra.2024.100361

**우리 판에 옮길 것:** 강제 복귀를 없애더라도 지역·노드의 방향별 운송 수요는 불균형일 수 있다. 어떤 공차는 미래 중요 작업을 위한 합리적 위치 이동일 수 있다. 따라서 '공차 제로'를 강제 제약으로 두지 말고 이동의 기회비용을 평가한다. 반면 운송사 경쟁, 계약 가격, 국가별 공차율을 직접 정책 파라미터로 옮기는 것은 부적절하다.

이를 수량 보존으로 확인할 수 있다. i 노드의 차량 재고 n_i(t), 적재 이동 완료/출발 건수 L_ji,L_ij, 공차 이동 완료/출발 건수 E_ji,E_ij를 한 집계 구간에 대해 정의하면,

$$
n_i(t+\Delta)-n_i(t)=\sum_j(L_{ji}^{arr}+E_{ji}^{arr})-\sum_j(L_{ij}^{dep}+E_{ij}^{dep}).
$$

단위는 대. 외부 차량 투입·회수는 없고 주행 중 차량은 별도 상태로 센다. 출발과 도착 시간의 차이를 보존한다. 방향별 유입-유출 불균형이 지속되는데 공차 재배치까지 금지하면 차량 재고 감소 또는 작업 미처리가 발생할 수 있다. 이는 위 논문의 통계에서 추정한 값이 아니라 보존식에 의한 결론이다.

### 2.2 자동차 밀크런 최근 연구는 유연성과 동기화를 함께 모델링한다

Baller, Fontaine, Minner & Lai (2022), Optimizing automotive inbound logistics: A mixed-integer linear programming approach, Transportation Research Part E 163, 102734. 독일 자동차 공장 570개 공급자, 3,927 SKU의 계획 사례에서 입고 처리 능력, 저장 능력, 운송 방식, 공차 용기 회수, 수요 및 순환재고 제약을 동시에 모델링했다. 기존 계획 대비 모형상 총비용 33.86%, CO2 74.66% 감소를 보고한다. 이는 복수 계획 결정의 결합 효과이며 강제 허브 복귀 제거만의 효과나 현장 A/B 측정치가 아니다. https://doi.org/10.1016/j.tre.2022.102734

Baals, Emde & Jabali (2026), Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates, Transportation Science 60(4), 652–674, 온라인 2026-05-22. 생산 순서 변경에 따라 OEM의 납품 기한이 바뀌는 문제를 2단계 확률계획으로 다룬다. 사전에 고정된 순회 경로에 화물을 배정하고, 변경이 밝혀지면 도착시각 조정·긴급 운송으로 보완한다. 현실적 시험 데이터에서 70개 인스턴스 중 62개를 제안 해법으로 최적해까지 풀었다. 이 결과는 해결능력의 지표이지 정시율 62/70이라는 뜻이 아니다. 경로 겹침과 긴급 배송의 유용성을 제시한다. https://doi.org/10.1287/trsc.2025.0189

이 모델의 요지를 우리 식으로 단순화하면(논문의 원식을 옮긴 것이 아닌 TAKT용 구조),

$$
\min_x \left\{ C_{\rm plan}(x)+\mathbb E_\omega\left[\min_{y\in\mathcal Y(x,\omega)} C_{\rm recourse}(x,y;\omega)\right]\right\}.
$$

x는 평시 운송 묶음·방향·수용량 예약, y는 관측 이후 수정 배차, ω는 수요·준비·도크 처리시간 시나리오, 비용은 판의 장부 단위. 의사결정 당시 미래를 알 수 없다는 비선견성 조건을 지킨다. 기존 계획을 폐기할 필요는 없고, 조립행에 필요한 운송 기회(용량·시간창)를 남기면서 상류행에 재사용할 수 있다.

| 운송 방식 | 장점 가설 | 제약 및 실험 구분 |
|---|---|---|
| 허브 왕복 | 계획·차량 회수·용기 회수의 규칙성 | 빈 복귀 비용, 중앙 출발 제한 |
| 개방 경로 | 종료점에서 복귀할 의무 완화 | 다음 차수의 위치 및 차량 회수 별도 |
| 삼각·백홀 연계 | 반대 방향 또는 제3노드 화물 연결 | 장비·시간·수량·품목 호환성 |
| 연속 배차 | 완료 위치를 다음 의사결정 초기 상태로 사용 | 공간 불균형·도크 부하를 내생화 |
| 정기+유연 혼합 | 조립 예약 기회 보존, 남는 기회 재사용 | 예약 위반·긴급비용을 함께 계산 |

표는 기존 일반 조사의 정의에 Yang 및 Baals et al.의 새 시각을 덧붙인 설계 대안이며 산업 전반의 실측 서열이 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q01/webgpt.md ; https://doi.org/10.1287/trsc.2025.0189

**not found:** Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg에서 동일한 차량 수·수요·도크 구성으로 closed/open/triangular/continuous dispatch를 각각 비교한 2021–2026 공개 현장 실험 중 공차 km와 도크 대기시간을 한꺼번에 제시한 자료. 따라서 정확한 외부 대응 수치나 공장별 목표값은 제안하지 않는다. Baller의 계획 개선율 및 Eurostat의 공차율로 우리 24.6%p를 보정하지 않는다.

## 3. (b) 항만과 창고의 도착량 제어: 교통 체증을 다른 위치로 옮기지 않는 법

### 3.1 최근 근거: 예약제와 시설 증설의 상대 효과

| 연구, 연도, 발표처 | 증거·결과 | 적용 제한 |
|---|---|---|
| Mihai Neagoe, Hans-Henrik Hvolby, Mohammad Sadegh Taskhiri, Paul Turner, 2021, Simulation Modelling Practice and Theory 112:102362 | 호주 벌크항의 위치 데이터 기반 DES. 낮은 활용 수준에서는 예약 및 통합 계근, 높은 처리량에서는 시설 확장의 효과가 나타남. 예약제가 여러 시나리오에서 경쟁력 있었음 | 실제 운영 데이터 기반 모의실험, 모든 항만·공장에 공통인 효과율은 아님. https://doi.org/10.1016/j.simpat.2021.102362 |
| Shichao Sun, Yong Zheng, Yao Dong, Na Li, Zhihong Jin, Qing Yu, 2022, Computers & Industrial Engineering 174:108787 | 중국 선전 YT항 게이트 데이터에서 시간창 도착량과 체류시간의 불확실한 비선형 관계를 학습하고 강건 최적화로 시간창 쿼터를 산정 | 경험적 관계 및 시뮬레이션 평가; 인과효과의 무작위 실험은 아님. https://doi.org/10.1016/j.cie.2022.108787 |
| Cuijie Diao, Huiyun Yang, Zhihong Jin, 2024, MARLOG 13(1) | 작업유형별 도착량-체류 관계를 Gaussian process로 학습, 쿼터 최적화. 저자 결과에서 기존 방법 대비 총비용 5.13% 감소 | 항만 모형 결과; 자동차 도크 효과 크기로 전용 금지. https://apc.aast.edu/ojs/index.php/MARLOG/article/view/MARLOG.2024.13.1.57/0 |
| Daniil Baldouski, Miklós Krész, Balázs Dávid, 2025, Central European Journal of Operations Research 33:791–818 | 주차장, 게이트, 내부도로, 도크의 용량·순서를 통합한 MILP와 rolling horizon. Koper항 자료 기반 모의 인스턴스 평가 | 실제 시행 후 효과 측정이 아니라 모의 인스턴스; 항만의 선석·하역 작업은 자동차와 다름. https://doi.org/10.1007/s10100-025-00976-x |
| Maria D. Gracia, Julio Mar-Ortiz, Manuel Vargas, 2025, Mathematics 13(3):503 | 예약 연구의 결정론·확률론·혼합 모형 및 정확·휴리스틱 해법 정리 | 리뷰이며 단일 적용 효과를 입증하는 연구 아님. https://doi.org/10.3390/math13030503 |
| Fatima Bouyahia, Sara Belaqziz, Youssef Meliani, Saâd Lissane Elhaq, Jaouad Boukachour, 2025, Sustainability 17(13):5740 | Casablanca항 자료 적용 모형에서 최대 대기열 62% 감소, 희망시간에서 조정된 차량 7.8% 보고 | 모형 평가 결과; 실제 도크 증설이나 현장 RCT 효과 아님. https://doi.org/10.3390/su17135740 |

핵심 발전은 평균 도착률을 가정한 단순 예약제가 아니라 시간별 도착 분포, 작업유형, 복수 자원, 예측 오차를 고려하는 예약·재예약이다. 표의 각 수치는 해당 연구 조건에서만 성립한다. 특히 대기열 최대 길이의 감소율과 평균 차량 대기시간 감소율은 다르다.

### 3.2 대기열 증가는 도착률만으로 설명되지 않는다: 유한 시간의 workload 보존

기존 조사에서 단일/다중 대기행렬의 정상상태 근사를 다뤘으므로 이번에는 유한 기간의 관측식으로 전환한다. 노드 j의 대기 또는 작업 중인 전체 도크 작업잔량 B_j(t)를 서버·분으로 계측한다. 구간 Δ에서 새 작업이 요구하는 서비스시간 A_j^w와 실제 사용한 작업시간 S_j^w가 있다면(취소·재작업 시 별도 증감),

$$
B_j(t+\Delta)=B_j(t)+A_j^w(t,t+\Delta)-S_j^w(t,t+\Delta).
$$

$$
S_j^w(t,t+\Delta)\le \int_t^{t+\Delta} c_j(u)\,du .
$$

c_j(u)는 그 시각 가용 도크 서버 수(대 또는 문), 시간 단위가 분이면 우변은 서버·분. 작업량은 도착 시 알려진 예상량과 사후 실측량을 따로 보존한다. 예측값으로 구성한 잔량은 회계 검산용 실제 잔량과 구별한다.

제어에 쓸 부하 지표(본 보고서 정의):

$$
r_{j,h}=\frac{\sum_{v\in \mathcal A_{j,h}}\widehat s_{vj}+\widehat B_j(h)}{\int_h^{h+\Delta} c_j(u)\,du}.
$$

분자는 예정 작업과 기존 잔량의 서버·분, 분모는 해당 창 처리 가능 서버·분. 분모가 0이면 비율 대신 폐쇄 상태로 보고한다. r>1은 해당 가정 아래 예정 창 내 전부 소화할 수 없음을 뜻하며, r<1도 비동시 도착·작업 호환성·인력 제한 때문에 무대기를 보장하지 않는다. 1이라는 경계는 산술적 용량 경계이지 경험적 권장 활용률이 아니다. 통합 예약과 처리 용량 제약의 근거: https://doi.org/10.1007/s10100-025-00976-x

**병목 전이의 네 가지 가능한 양상:** (1) 평균 방문률 증가, (2) 시간대의 도착 집중, (3) 평균 서비스 요구량 증가, (4) 가용 도크 또는 작업자·장비 수 감소. 1.7배 대기만으로 어느 양상인지 판정할 수 없다. 가령 같은 수의 차량 방문이라도 화물 혼합과 하역시간이 다르면 필요한 서버·분이 달라진다. 반대로 차량 방문 횟수가 늘어도 적재량과 작업시간이 더 작아지면 도크 부하가 줄 수 있다. 이는 위 보존식과 서비스시간 정의에 의한 조건부 추론이다.

### 3.3 예약 쿼터가 아니라 도크 예상 점유시간을 직접 제어

2025년 Baldouski et al.의 전체 시설 제약 모형을 참고하여, 다음과 같이 TAKT에 적용하는 것을 제안한다(저자 공식 그대로가 아닌 근거를 옮긴 설계).

- 창 h마다 상차·하차 방향, 화물 종류, 도크 적합성별 작업량을 예약한다. 한 차량에 연속 복수 작업이 있다면 모두 예약 부담에 반영한다.
- 차량 배차 시 예상 도착시각, 잔여 도크 작업, 예정 입차량, 화물 준비 예상시각을 입력으로 사용한다.
- 예상 시각이 변하면 미확정 예약을 다시 계획하고, 확정 가까운 예약은 잠근다.
- 슬롯 대기를 출발지·야드로 옮겼을 뿐인지 판단하려면 원래 출발 가능시각부터 실제 처리 종료까지 전체 시간을 계산한다. 도크 앞에서만 측정하면 겉으로 개선된 것처럼 보일 수 있다.
- 정시 위험이 큰 긴급 화물에는 예외 허용, 그러나 전체 장부와 다른 작지에 미치는 영향을 함께 기록한다.

비교 목적함수는 아래처럼 두되 실제 비용은 기존 장부에서 계산하고 이 식의 항을 진단 또는 근사점수로만 사용할 수 있다.

$$
\min\sum_{v,j}(a W_{vj}+b|t_{vj}^{slot}-t_{vj}^{preferred}|)+C_{\rm stoppage}+C_{\rm transport}.
$$

W는 차량별 전체 대기(분), a,b는 비용단위/분, t는 분. 동일한 차량 임금·정지비용을 기존 장부와 중복 합산하지 않는다. 슬롯 길이는 15·30·60분(각 30·60·120틱)을 **실험 후보**로 두되 서비스 분포와 예측 오차에 맞춰 선택한다. 자동차 표준 슬롯 폭 또는 85% 같은 공통 목표 활용률: **not found**. 예약제를 사용하지 않는 대조군도 유지한다. 근거: https://doi.org/10.1016/j.cie.2022.108787 ; https://doi.org/10.1007/s10100-025-00976-x

### 3.4 Detention의 2024 실무 통계와 시뮬레이터 계측

American Transportation Research Institute (ATRI), 2024-09-10, Costs and Consequences of Truck Driver Detention: A Comprehensive Analysis의 공식 발표. 2023년에 운전자 응답 기준 정차 중 39.3%가 2시간을 초과하는 detention, 업종별 연 117~209시간의 detention을 보고한다. 냉장 차량 운전자의 비율은 56.2%로 업종 차이도 있었다. 원문 발표: https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; 보고서 등록 페이지(입력 양식으로 전문 다운로드 제한): https://truckingresearch.org/2024/09/costs-and-consequences-of-truck-driver-detention-a-comprehensive-analysis/

FMCSA는 과거의 체류 측정에서 정상 상하차와 비정상 지연을 분리하지 못한 것을 자료 공백으로 명시한다. 공식 연구 설명: https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations

2시간은 미국 상업운송의 관행적 문턱이지, TAKT의 도크 서비스시간 기본값·자동차 전용 SLA·법정 휴식이 아니다. 시뮬레이터로 환산하면 240틱이다. 산업조사 간 차이는 분모·표본·정의가 다를 수 있어 시계열 악화로 단정하지 않는다.

우리 로그 정의: t_gate, t_queue, t_service_start, t_service_end, t_exit. t_exit−t_gate를 현장 체류, t_service_start−t_queue를 해당 큐 대기, t_service_end−t_service_start를 서비스시간으로 정의한다. 초과 체류 지표 max(0,t_exit−t_gate−240틱)를 보조적으로 계산할 수 있지만 물리적 도크 대기와 이름을 구분한다. 화물 미준비·게이트 대기·법정 휴식을 별도 원인으로 표시한다. 최신 미국 측정 결과를 비용률로 직수입하지 않는다.

## 4. (c) 차량 군집화: 승차 공유, 버스, 교통 제어가 주는 반례와 레버

### 4.1 최근접 배차는 조건부로 좋은 정책이다

Christian Ackermann & Julia Rieck (2023), A novel repositioning approach and analysis for dynamic ride-hailing problems, EURO Journal on Transportation and Logistics 12, 100109. 가변 수요, 차량 위치, 서비스 허용대기, 차량 크기별 시뮬레이션 비교에서 부족확률 기반 재배치가 대부분의 시험 설정에서 기존 재배치법보다 유리했다. 그러나 저활용 설정에서는 단순 최근접 배차가 매칭 기반 배차보다 좋은 경우도 많았다. 재배치가 항상 경제적인 것은 아니다. 원문: https://www.econstor.eu/bitstream/10419/325185/1/1886639256.pdf ; https://doi.org/10.1016/j.ejtl.2023.100109

논문의 식 (7)은 일정 시간창과 지역에서 예상 수요 d(건), 가용 차량 s(대)에 대한 포아송 부족확률이다(차량 한 대당 한 요청으로 해석하는 예측 근사).

$$
P_{\rm short}=P(D>s)=1-e^{-d}\sum_{k=0}^{s}\frac{d^k}{k!},\quad D\sim{\rm Poisson}(d).
$$

논문의 재배치 주기 실험은 15·30·60분이다. 15분 대신 60분일 때 제안법의 재배치 비용은 약 25% 감소했지만 허용대기가 짧은 조건에서 서비스 요청 수는 2~3% 줄었다. 이 수치는 승객 요청 환경의 비용/서비스 절충이며 자동차에 그대로 적용하지 않는다. 같은 원문, 6.3절.

**옮길 것:** (i) 미래 요청의 공간 분포, (ii) 이미 도착 예정인 차량을 공급에 포함, (iii) 재배치 비용과 기대 편익을 비교, (iv) 정책 주기 민감도. **옮기지 않을 것:** 승객 호출이 포아송이라는 가정, 승객의 최대 대기시간, 승객 수락률을 조립 정시율과 동일시하는 것. TAKT의 부품 준비는 주문·배치·BOM·생산 순서에 의존할 수 있으므로 Poisson 근사 전에 과산포 및 시간적 상관을 점검한다.

보완된 부족 위험은 다음처럼 예측 시나리오로 계산하는 것을 제안한다.

$$
\widehat p_{i,h}=\frac1M\sum_{\omega=1}^{M}{\bf1}\{D_{i,h}^{\omega}>S_{i,h}^{\omega}\}.
$$

D는 해당 시간창에 필요한 호환 차량·작업 수, S는 실행 가능한 차량 공급 수(단일 차량의 연속 작업 처리 가능성까지 고려한 동등 단위), M은 관측 시점에 이용 가능한 조건부 시나리오 수. 대수를 세기 어려우면 양쪽을 차량·분으로 바꾼다. 미래의 정확한 시드 전개를 읽어 운영 알고리즘에 제공하면 안 된다.

### 4.2 차량 위치 가치와 중앙 배차의 최근 발전

| 연구 | 새로운 요소 | 적용판정 |
|---|---|---|
| Bing Shi, Yiming Xia, Shuai Xu, Yikai Luo (2024), Engineering Applications of Artificial Intelligence 132:107954 | RL로 차량 가치를 평가하고 유휴 차량의 지역 재배치를 가상 주문으로 매칭 | 후보 행동에 '현재 위치 유지'와 '빈 재배치'를 넣는 발상은 직접 유용. 승객 가격 결정/VCG는 사내 차량에 필요하지 않음. https://doi.org/10.1016/j.engappai.2024.107954 |
| Chang Gao, Xi Lin, Fang He, Xindi Tang (2024), Transportation Research Part E 188:103600 | 매칭·재배치의 결합을 두 계층의 경량 모델과 라그랑주 완화로 접근 | 기존 순위 계산기와 시간창·재배치 모듈을 분리하기 좋은 근거. 승객 목적함수 자체는 부적합. https://doi.org/10.1016/j.tre.2024.103600 |
| Jiahui Sun, Haiming Jin, Zhaoxing Yang, Lu Su (2024), IEEE TKDE 36(7):3348–3362 | 장기 효율·공정성·예산 제약하에서 배차와 운전자 위치 이동을 결합한 학습 | 상류/조립 간 서비스 부족 위험에 제약을 두는 발상은 유용. 사람 간 공정성 기준과 부품 중요도를 동일시하지 않음. https://doi.org/10.1109/TKDE.2023.3348491 |
| Jun Zhang, Lu Hu, Yan Li, Weiyao Xu, Yangsheng Jiang (2024), Transportation Research Part C 161:104524 | 승차 공유 운영과 교통 혼잡의 상호작용을 시뮬레이션 최적화에 포함 | 배차의 결과가 도크 대기시간을 바꾸므로 이동 비용표를 고정하지 않는 것이 중요. 도로 혼잡 모델을 도크에 그대로 적용하지 않음. https://doi.org/10.1016/j.trc.2024.104524 |

여기서 핵심은 학습을 먼저 구현하는 것이 아니라, 현재 작업의 가치와 종료 위치의 가치를 분리해서 측정 가능하게 만드는 것이다.

TAKT용 제안: 상태 s=(차량별 위치·가용시각·잔여 운전가능시간, 도크별 예상 점유, 화물 준비, 재고/BOM, 작지 기한), 후보 행동 a=(화물 배정, 대기, 목적지 재배치, 예약 변경). 비용 최소화형의 제한적 look-ahead는

$$
a^*(s)=\arg\min_{a\in\mathcal A_{\rm feasible}(s)}
\{c(s,a)+\mathbb E[\widehat V(s')\mid s,a]\}.
$$

c와 V는 같은 비용 단위. V는 잔여 구간의 예상 정지·지각·운송·재고 비용 등으로 정의한다. V=0인 기준군, 노드·시간별 부족 위험만 반영한 군, 짧은 복원 모의실험을 쓰는 군, 학습 가치함수 군 순으로 비교한다. 공식은 일반 비용 최소화형 가치함수 구성에 근거한 우리 적용식이며 위 논문들의 구현 복제는 아니다.

특히 BOM 결합으로 두 화물을 개별 전달할 때는 가치가 낮지만 같이 도착하면 높을 수 있다. 조립점 j의 부품 재고 I_jk와 배치 요구 b_jk>0로 정의한 단순 가용 배치수

$$
F_j(t)=\min_{k:b_{jk}>0}\left\lfloor \frac{I_{jk}(t)}{b_{jk}}\right\rfloor
$$

는 재고만 고려한 상한(제품 종류·수요·라인·예약은 별도)이다. 한 납품 후의 ΔF_j와 단기 계획기간 내 부족시간 감소를 후보 점수의 진단값으로 계산한다. 부품 하나의 ΔF=0이 무가치라는 뜻은 아니다. 짝을 이룬 구성품과 미래 작업을 놓치기 때문이다. 재고가 단일 수량인 현재 모델에서는 소비 가능한 실제 물량을 추적하고 물리적 lot 추적을 주장하지 않는다. 근거/관련 모델: https://doi.org/10.1287/trsc.2025.0189 ; https://doi.org/10.1016/j.tre.2024.103600

### 4.3 군집화는 측정해야 하는 현상이지 예정된 결론이 아니다

Chen, Zhang, Lo & Liu (2022), Does bus bunching happen inevitably: The counteraction between link and stop headway deviations?, Transportation Research Part C 143, 103828. 중국 두 버스노선 관측에서 bunching 발생률이 5%까지 낮은 조건을 보고하고, 구간·정류장 간 시간편차가 상쇄될 수 있음을 분석한다. 모형의 필연적 군집화 가정에 대한 실증 반례다. https://doi.org/10.1016/j.trc.2022.103828

Olvera-Toscano, Ríos-Solís, Ríos-Mercado & Sánchez Nigenda (2023), Holding times to maintain quasi-regular headways and reduce real-time bus bunching, Public Transport 15. Monterrey BRT 모의실험에서 최적화 없는 경우 대비 bunching 45% 감소, 일부 시나리오에서 승객 대기 30% 감소를 보고했다. 현장 실험이 아닌 모의 결과. https://doi.org/10.1007/s12469-023-00326-7

버스는 경로·배차간격·승객 수요 피드백이 있는 순차 서비스이고 우리 트럭은 자유 경로의 화물 운송이므로 같은 동역학을 가정할 수 없다. **옮길 것은 도착간격 편차 및 제어된 홀딩의 개념뿐**이다. 트럭의 경우 도크 j에서 도착 순서 t_1,...,t_n에 대해 h_m=t_m−t_{m−1}(분), CV_h=sd(h)/mean(h), h가 짧은 도착 비율을 보고한다. 짧음의 문턱은 각 도크 실제 서비스분포 및 동시 처리 수에 맞춰 설정한다. 시간창별 도착량, 순간적인 동시 예약량, 도크 대기 p95와 함께 본다. h=0은 같은 틱의 도착으로 보존하며 CV가 정의되지 않는 경우 별도 표기한다.

### 4.4 제어공학: 국소 압력과 네트워크 상위 제어

Tsitsokas, Kouvelas & Geroliminis (2023), Two-layer adaptive signal control framework for large-scale dynamically-congested networks: Combining efficient Max Pressure with Perimeter Control, Transportation Research Part C 152, 104128. 교통 신호의 국소 압력 제어를 구역 진입 제어와 결합하여 유한 공간 혼잡 및 동적 경로 변경을 모의실험에 포함한다. https://doi.org/10.1016/j.trc.2023.104128

Zoabi & Haddad (2024), Max-Pressure Control utilizing Total Movement Delay, IFAC-PapersOnLine 58(10), 206–212. 큐 길이 기반 대신 움직임의 총 지연을 피드백으로 사용하는 신호 제어를 비교한다. https://doi.org/10.1016/j.ifacol.2024.07.341

**TAKT용 단순화:** 도크마다 하역 대기부하(서버·분)가 일정 범위를 넘으면 해당 도크 신규 배차를 억제하고, 조립 부족 위험 및 차량 위치 부족을 함께 보고 예외를 허용한다. 물리적인 통과압력 법칙을 자동차 부품 수량에 대입하지 않는다. 정규화된 후보 점수 예시:

$$
g(v,\ell)=\widehat{\Delta C}_{\rm hold-do}-c_{\rm move}
-\sum_j \pi_j\widehat{s}_{j\ell}+\Phi_{\rm end}(v,\ell).
$$

각 항은 비용단위. π_j는 도크 혼잡의 대용 가격(비용단위/서버·분), s는 추가 도크 점유 분, Φ는 종료 위치의 미래 편익. ΔC는 기존 축약 장부를 이용해 정의하되 c_move와 중복이 없는 비용 범위를 택한다. 슬롯의 예약부하가 증가하면 π를 높이고 감소하면 낮추는 피드백을 별도 시험한다. 계수의 공통 외부 값과 안정성 보장: **not found**. 신호제어의 정상상태 최대처리량 정리를 이 유한기간 BOM 시스템에 전용할 수 없다. 과도한 홀딩과 임계화로 조립에 필요한 화물까지 막을 수 있으므로 홀딩 없는 기준군과 비교하고 긴급 예외·최대 보류시간은 사전 결정한다.

## 5. (d) Drop-and-hook: 병목을 없애는 것이 아니라 점유 자원을 분리

Alex Carroll, Troy Egar, Thomas Koch, Elenna R. Dugundji (2024), Drop Trailer Forecasting in Volatile Networks, Procedia Computer Science 238, 503–510. 팔레트 제조사의 변동성 큰 네트워크에서 필요한 드롭 트레일러 수요 예측을 Gradient Boosted Trees로 연구했다. 향후 트레일러 자산 배분 및 재고 최적화를 위한 예측 단계이며, 도입 후 실측 절감률을 입증한 논문으로 해석하면 안 된다. https://doi.org/10.1016/j.procs.2024.06.053 ; MIT CTL 원저자 자료: https://ctl.mit.edu/publications/drop-trailer-forecasting-volatile-networks

이는 기존 보고서의 BMW 트레일러 야드 사례에 중요한 제약을 추가한다. 트랙터/운전자의 시간 절감이 트레일러 수요 증가, 야드 주차 공간과 작업량으로 바뀔 수 있다. 따라서 트랙터가 해방되었다는 이유만으로 화물이 조립에 사용 가능하다고 판정하면 안 된다. 공장 야드 도착에서 도크 하역 완료까지는 여전히 운송 중 또는 사용 불가 재고다. BMW 사례 원문에 대한 기존 조사는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q01/webgpt.md 참조.

### 5.1 유한 기간의 별도 자원 제약

본 보고서의 모델 설계안:

- Tractor/Driver: 주행, 연결·분리, 법정 휴식, 공차 재배치.
- Trailer: empty available, loading, loaded ready, moving, loaded yard, unloading, empty yard, unavailable. 연결 상태와 독립적으로 추적.
- Yard slot: trailer를 수용하는 유한 공간. 공차·적재 트레일러별 필요 공간을 기록.
- Dock/handler: 호환 도크·인력·야드 이동 장비의 공동 가용성.
- Cargo: 트레일러의 적재량과 품목, 하역 완료 시 사용가능 재고로 전환.

트레일러는 새로 생성·소멸하지 않으며 모든 상태의 개수 합은 보유 총량과 같아야 한다.

$$
N_{\rm trailer}=\sum_i N_{{\rm yard},i}(t)+N_{\rm moving}(t)+N_{\rm service}(t)+N_{\rm other}(t).
$$

$$
0\le N_{{\rm yard},i}(t)\le K_i.
$$

각 항과 K_i는 대(또는 주차 면); 중복 상태를 금지한다. 트랙터가 출발할 때 연결할 트레일러가 존재하고 호환되어야 한다. 야드 만차 시 drop을 차단하거나 외부 대기를 기록한다. 버퍼 용량이 무한하다고 가정하지 않는다.

### 5.2 풀 크기 산정: 평균 체류량과 부족확률의 차이

Little 법칙(기존 일반 조사에 포함된 기준 문헌: https://doi.org/10.1287/opre.9.3.383 )을 풀 안의 트레일러 흐름에 제한적으로 이용할 수 있다.

$$
\overline N_{\rm dwell}=\lambda_{\rm drop}\overline W_{\rm trailer}.
$$

λ는 트레일러 드롭 건/일, W는 풀에서 점유한 평균 일수, 결과는 평균 점유 대수. 예컨대 하루 40대가 내려지고 평균 0.5일 체류한다는 **가상 입력**이라면 평균 20대가 점유된다. 이 값은 필요한 전체 보유 대수, 최대 야드 점유, 안전재고 또는 실제 BMW 기준이 아니다. 주행 중인 트레일러를 추가해야 하며 분포의 꼬리와 초기/종료 경계를 고려한다.

모의실험에서 시간별 부족위험을 추정하고 적절한 용량을 탐색한다.

$$
\min_{N,K}\ c_{\rm trailer} N+c_{\rm yard}K+\mathbb E[C_{\rm shortage}+C_{\rm remaining\ dwell}+C_{\rm logistics}]
$$

각 비용은 동일 기간 단위이며 N은 트레일러 대수, K는 주차 면수(노드별로 확장 가능). 각 항의 중복 비용 방지와 유지비 포함 여부를 규정한다. 예측 기반 트레일러 자원 관리의 최근 근거는 Carroll et al.이다. https://doi.org/10.1016/j.procs.2024.06.053

**무엇을 먼저 비교하는가:** 라이브 상하차, 무한 트레일러/무한 야드(성능 상한만), 유한 트레일러/유한 야드, 현장 이동 장비 제한까지 추가한 군을 구별한다. 유한 군은 실제 자산 원가를 부과한다. 운전자 대기가 줄어도 도크의 적재된 트레일러 대기, 하역까지의 화물 지연, 조립 정지 비용이 증가하면 성공이 아니다. 적절한 트레일러:트랙터 비율, 드롭·훅 소요시간의 2021–2026 자동차 OEM 공통 실측 범위, 공장별 야드 버퍼 크기: **not found**. 기존 보고서에 있는 개별 운송사 과거 기준을 신규 자동차 표준으로 채택하지 않는다.

## 6. (e) 병목의 실제 위치를 찾는 계측: 제조업·통계·프로세스 마이닝

### 6.1 2023년 체계적 검토가 보여주는 방법의 적용 조건

Skoogh, Thürer, Subramaniyan, Matta & Roser (2023), Throughput bottleneck detection in manufacturing: a systematic review of the literature on methods and operationalization modes, Production & Manufacturing Research 11(1), 2283031. 총 14개 병목 검출법을 큐 상태, 프로세스 상태, 결합 상태에 따라 분류하고 Gemba, DES, 데이터 과학 세 구현 방식으로 정리한다. 특히 운송·작업자 등 다른 제약 자원까지 확대하는 문제가 연구 과제로 남아 있다. https://doi.org/10.1080/21693277.2023.2283031 ; https://research.chalmers.se/en/publication/538741

기존 일반 조사가 추천한 uninterrupted active period는 상태 정의가 명확할 때 유효한 후보이며, 이번에는 대기·starvation·blocking 정보를 동시에 취하는 혼합 판정을 제안한다. 큐 길이는 작업 단위가 다르면 비교가 어려우며 유한 버퍼가 차면 추가 큐가 관측되지 않는 문제가 있다. 상류/하류를 따라 막힘의 방향을 읽는 turning-point 방식 역시 조립 BOM처럼 다중 선행 분기·합류가 있는 망에서는 단일 직렬 라인의 규칙을 그대로 적용할 수 없다. 해당 리뷰 4절 및 적용 조건: https://doi.org/10.1080/21693277.2023.2283031

다음 표는 해당 방법론에서 영감을 받아 TAKT가 직접 구현할 진단 규칙으로, 이미 확인된 진단 결과가 아니다.

| 자원/가설 | 지지 신호 | 반증 또는 대안 신호 |
|---|---|---|
| 차량의 실효 부족 | 합법·호환·준비 완료 화물이 대기하고 도크에 실행가능 잔여 용량 존재 | 트럭이 대부분 도크 대기, +트럭에도 조립 개선 없음 |
| 도크의 실효 부족 | 화물·차량 모두 준비되었으나 호환 도크/인력이 점유되어 대기, 누적 작업량 증가 | 도크 유휴가 많고 화물 준비가 늦음; 다른 도크군 호환성 점검 |
| 화물 준비 부족 | 차량과 도크가 가용하나 원점 화물 미준비/조립 부품 동시부족 | 화물은 준비되었지만 배차/도크 기회가 없음 |
| 위치·할당 불균형 | 특정 지역에 차와 운송이 몰리며 다른 지역의 준비된 긴급 화물이 남음 | 경로별 수요와 준비량을 통제한 뒤 편향 사라짐 |
| 결합 병목 | 차량과 도크 단독 개선은 작으나 동시 개선에서 유효 산출이 증가 | 개선이 모두 작으면 다른 제약 또는 목적함수 민감도를 재검토 |

비고: 순간 신호는 병목 후보이지 인과 판정이 아니다. 동일한 관측이 복수 원인으로 발생할 수 있다. 실제 병목의 최종 정의는 추가 용량이 **의도한 성과**를 바꾸는지로 정한다.

### 6.2 객체 중심 이벤트 로그(OCEL 2.0)

RWTH Aachen의 Berti, Koren, Adams 등(2023-10-16), OCEL 2.0 Specification. 이벤트를 하나의 주문 case로만 기록하는 대신 복수 객체와 역할 있는 관계, 변경되는 객체 속성을 표현한다. JSON/SQLite/XML 교환 형식 지원. 규격 개요: https://www.ocel-standard.org/specification/overview/ ; https://www.ocel-standard.org/

Benedikt Knopp & Nina Graves (2023), Container Logistics Object-centric Event Log, Zenodo. CPN-Tools로 만든 공개 합성 물류 로그로, 주문·운송 문서·트럭·컨테이너·취급단위 및 자원 관계와 운송 예약 흐름을 포함한다. v1 기준 35,761 이벤트, 14,013 객체, 이벤트 유형 14, 객체 유형 7. 원시 현장 데이터가 아니라서 외부 현실 검증에 사용하지 않고 파서/분석기의 테스트로 사용한다. https://zenodo.org/records/8289900 ; 전체 버전 DOI: https://doi.org/10.5281/zenodo.8289899

우리의 최소 로그 설계(구현 제안):

| 로그/객체 | 키 또는 필드 | 검출에 이용 |
|---|---|---|
| event | run, seed, arm, tick, event_seq, event_id, activity | 같은 틱 내 순서, 재현, 짝 비교 |
| vehicle | truck_id, location, state, next_free_tick, legal_hours, compatible_load | 실효 가용성과 위치 |
| shipment / dispatch | candidate_id, origin, destination, item, qty, release_tick, ready_tick, chosen/rejected, reason | 수요-준비-배차의 분해 |
| dock_visit | visit_id, truck/trailer_id, dock_group, service_type, gate/queue/start/end/exit ticks | 체류 및 서비스시간 |
| dock_state | dock_id, capacity, worker/handler_available, busy/free, blocking_reason | 호환 서버별 작업량 |
| work_order / BOM | order_id, plant, due_tick, required_qty, available_qty, shortage_set, batch_start/end | 최종 결핍과 생산 |
| inventory | plant_id, item_id, old/new qty, quantity_delta, related_event | 수량 보존 및 가용 시점 |
| decision | decision_id, feasible_candidates, score_terms, predicted_arrival, reservation, chosen/rejected 이유 | 배차 편향·반사실 후보 |
| trailer/yard (추가군) | trailer_id, tractor_id, yard_id, occupancy, drop/hook events | 분리 자원 제약 |

이벤트 예: unload_completed 이벤트는 트럭, 운송 건, 도크, 재고 위치 객체를 관계로 연결하고 하역된 수량을 기록한다. batch_blocked 이벤트는 작지·조립점·부족한 BOM 항목과 연결한다. 현재 재고 구조에 없는 물리적 lot ID를 생성해 추적한 것으로 취급하지 않고, 수량 배분의 추정·귀속은 별도 qualifier를 사용한다. OCEL은 형식 표준이며 원인-결과를 자동으로 보증하는 도구가 아니다.

### 6.3 유한 판에서 대기 합계를 정확히 검산하기

정상상태 Little 근사를 무조건 쓰기보다 다음 유한 구간 항등식을 사용한다(대기열의 지시함수 면적 정의에서 직접 유도).

$$
\sum_{t=0}^{T-1}Q_j(t)=
\sum_{v\in\mathcal V_j}
[\min(T,b_v)-\max(0,a_v)]_+.
$$

Q_j(t)는 각 틱의 대기 차량(대), a_v는 큐 진입, b_v는 큐 이탈 틱, 아직 이탈하지 않은 방문은 b_v=T로 절단, 판 시작 전에 진입한 방문도 포함. 합의 단위는 차량·틱이다. tick은 반열린 구간 [t,t+1)으로 정하고 이탈은 첫 미포함 틱으로 통일한다. 큐에서 서비스·취소·다른 큐 이동 중 무엇으로 나갔는지 구별한다. 마지막에 대기 중인 차량을 빼면 혼잡을 과소평가한다.

도크의 실제 사용률도 가용량을 분모로 쓴다.

$$
U_j=\frac{\sum_t busy_j(t)}{\sum_t capacity_j(t)}.
$$

물리적 문 기준과 실제 인력/장비 가용 기준을 둘 다 보존한다. 설비가 비어 있지만 작업할 수 없는 시간을 유휴 서비스 가능으로 세지 않는다.

차량의 zero-idle 지표와 구별하여 준비된 화물이 있고도 합법·호환 차량이 없는 시간을 별도 집계한다. 예시:

$$
G_{\rm truck}=\sum_{i,t}{\bf1}\{ready_i(t)>0,\ eligibleVehicle_i(t)=0\}.
$$

단위 노드·틱. 이는 차량 결핍의 후보 노출시간이며 차량이 도크 점유로 빠졌는지는 추가 원인 플래그를 읽는다. 반대로 차량/도크는 가용하나 release된 화물이 준비되지 않은 시간, 차량/화물은 준비됐지만 도크가 없는 시간도 기록한다. 동시 결핍은 다중 플래그를 모두 남긴다. 비용 귀속에는 명시적인 규칙 없이 각각의 노출시간을 합산하지 않는다.

### 6.4 상류의 운송이 조립에 기여했는가: 교차분해

공장마다 다음 표의 전/후 절대값과 비율을 계산한다. 투입 수요가 다르면 동일한 분모(예: 사전 정해진 주문 수량)를 사용해 비교한다.

| 분해 | 단위 및 분모 |
|---|---|
| 운송 작업 생성 → 준비 → 픽업 → 납품 | 건 또는 품목별 수량, 생성/준비 시각 코호트 분리 |
| 납품 후 즉시 증가한 가용 배치 ΔF | 배치/납품, 0도 포함 |
| 납품 전후 부품 부족 조합 | shortage-set 별 노출 틱 및 수요 틱 |
| 준비→픽업·픽업→하역 완료·하역→소비 | 구간별 분, p50/p90/p95 및 절단 중인 수 |
| 목적지별 truck-hour/부품·수량 | 차량·시간/단위, 적재 품목별 구분 |
| 최종 유효 산출 | 완성 배치/판, 정시 작지/기한 도래 작지 |

추가 상류 운송이 실제 조립 부족을 해소했는지 여부를 판단하려면 여러 선행 부품이 동시에 도착하는 경우를 따로 분석한다. 1건만 삭제해 보는 반사실 결과가 0이어도 여러 화물의 조합 편익은 0이 아닐 수 있다. 이 보완성은 우리 BOM 가용 식에서 직접 도출된다. 따라서 작업별 값을 단순 합산해서 판 전체 편익으로 단정하지 않는다. JIT 불확실성 및 생산순서 기반 운송 계획의 참조: https://doi.org/10.1287/trsc.2025.0189

## 7. 검증 설계: 병목을 주장하기 위한 최소 증거

### 7.1 계측이 행동을 바꾸지 않는지 먼저 확인

같은 시드, 같은 설정으로 새 계측을 끄고 켠 두 판의 핵심 이벤트 해시, 주문 종료 및 비용 장부가 동일해야 한다. 로그는 관측용이고 배차 후보 순서나 RNG 호출 순서를 바꾸면 안 된다. 복원 분기 시에는 초기 상태 및 향후 외생 랜덤 입력을 고정한다. 이것은 프로젝트 검증 계약에 맞춘 제안이며 아직 수행한 실험 결과가 아니다.

### 7.2 단독 개입에서 상호작용 실험으로

기존 보고서는 트럭·도크·준비 단독 개입을 권고했다. 이번에는 실제 병목이 결합되어 단독 완화 효과가 작을 가능성에 대비하여 최소 2×2 요인 실험과 동등 처리용량의 예약군을 추가한다.

| 팔 | 바뀌는 요소 | 주의 |
|---|---|---|
| A | 기존 강제 복귀 | 봉인 기준판 |
| B | 복귀 제거 | 현재 변경판 |
| C | B + 차량 한 대 | 합법 운전·비용 제약 유지 |
| D | B + 진단된 도크군 처리용량 증가 | 장소·자원·증가량 사전 명세 |
| E | B + 차량과 도크 동시 증가 | 보완성 검출 |
| F | B + 도크 예약/홀딩만 | 문·인력·서비스 능력 불변 |
| G | B + 화물 준비 지연 완화 | 원인별 상한 실험; 물질 생성 금지 |
| H | B + 종료 위치/조립 위험 점수 | 같은 차량·도크 수 |
| I | B + 조립행 슬롯 확보/겹치는 정기 경로 | 예약 예외, 타 주문 비용 포함 |
| J | B + 유한 drop-and-hook | 추가 트레일러·야드·작업 비용 포함 |

한 번에 다 하지 말고 A/B 계측→C/D/E/F→G/H/I→J 순서를 권장한다. 29대의 +1대는 약 3.45%의 차량대수 증가라는 실험 해상도이지 권장 산업 표준이 아니다. 특정 도크군은 예비 시드에서 계측 결과로 결정하고 평가 시드에서는 미리 고정한다. 임의로 유리한 노드를 고른 뒤 동일 데이터에서 확증하지 않는다. 도크가 닫힌 시간과 다른 자원에 묶인 경우를 구분한다.

목적변수 Y를 조립 완성 수 또는 부호를 맞춘 비용 편익으로 두고, 차량과 도크의 보완성은 다음 상호작용으로 진단한다.

$$
I_{TD}=Y_E-Y_C-Y_D+Y_B.
$$

단위는 Y와 동일. 양의 값이면 이 척도·이 크기의 개입에서 두 레버의 동시 편익이 단독 편익 합보다 큼을 뜻한다. 이는 모든 용량 수준에서의 전역 병목 증명은 아니다. Y를 비용으로 정의하면 부호의 해석을 반대로 하거나 Y=-C를 사용한다. 예약군 F와 증설군 D의 차이는 수요 집중 완화 대 물리 처리능력 변화의 비교다. 근거: https://doi.org/10.1016/j.simpat.2021.102362 ; https://doi.org/10.1080/21693277.2023.2283031

### 7.3 통계 단위는 틱·트럭이 아니라 독립적인 짝의 시드

Averill M. Law (2023), Statistical analysis of simulation output data, Proceedings of the 2023 Winter Simulation Conference(유한 종료형과 비종료형, 시스템 비교를 설명): https://www.informs-sim.org/wsc23papers/124.pdf ; Gordon M. Clark (1990), Use of common random numbers in comparing alternatives, WSC, https://doi.org/10.1109/WSC.1990.129543 . 고전 CRN은 기준 방법론이며 이번에 새로 발명한 기법이 아니다.

각 시드 r에서 D_r=Y_{B,r}−Y_{A,r}, n개의 독립 짝에 대해

$$
\bar D=\frac1n\sum_r D_r,\quad
s_D^2=\frac1{n-1}\sum_r(D_r-\bar D)^2,
\quad CI=\bar D\pm t_{n-1,1-\alpha/2}\frac{s_D}{\sqrt n}.
$$

정시율 차이는 %p, 비용 차이는 장부 단위 또는 각 짝의 기준값으로 나눈 상대변화율(%), 산출은 배치/판. t 구간은 독립 짝과 충분한 차이 분포 근사를 조건으로 한다. 분모가 0인 비율은 정의되지 않는다. 24,780틱을 독립 표본으로 간주하지 않고 15짝을 15개의 분석 단위로 취급한다. 신뢰구간이 0을 포함한다고 효과가 0으로 입증된 것은 아니다. 다수 팔을 비교하는 경우 1차 평가지표와 비교 대비를 사전 등록하고 나머지는 탐색으로 분리한다. 랜덤 수요/고장/생산의 스트림을 객체 또는 외생 사건별로 나누어 같은 시드지만 호출 순서가 달라져 비교성이 훼손되는지를 점검한다. paired seed 차이값 분포와 상호작용 구간도 보고한다.

정시율/정지비용/운송비/재고·트레일러 원가를 각각 보고하고 기존 판정 계약(법 위반, 차단 작지 등)을 그대로 지킨다. 비용 장부의 미완료 작지 무지각 문제는 별도 Q에서 다루되, 여기서는 정책 검증의 교란 방지로만 사용한다. 미완료 작지 i의 종료시점까지 누적 지각 노출을 수량×틱으로 계산하여 함께 제시한다.

$$
L_{\rm open}(T)=\sum_{i:\,d_i\le T,\ i\ {\rm open}}q_i[T-d_i]_+.
$$

공식 비용에 더할지는 별도 결정으로 남긴다. 같은 이유로 방문별 평균 대기, 완성 작지의 지각 평균을 계산할 때 끝까지 미완료인 대상을 제거하지 말고 절단 수와 노출을 명시한다. 유한 구간을 늘리는 것은 새로운 연구 조건이며 기존 8.6일 장부와 혼합하지 않는다.

## 8. 2021–2026년 이웃 분야 발전의 시간축과 근거 수준

| 시기 | 새롭게 강화된 발상 | 우리 판의 변화 |
|---|---|---|
| 2021 | 항만 DES로 도착 제어와 시설 개선을 부하 수준별로 비교 | 슬롯 제어와 도크 증설을 별도 시험. https://doi.org/10.1016/j.simpat.2021.102362 |
| 2022 | 실제 자동차 입고·재고·운송방식 통합 계획; 항만 게이트 실측을 이용한 쿼터 학습 | 운송 스코어의 도크 용량·화물 믹스 내생화. https://doi.org/10.1016/j.tre.2022.102734 ; https://doi.org/10.1016/j.cie.2022.108787 |
| 2023 | 재배치 부족확률·비용 절충, 병목 검출 14종 정리, 객체 중심 로그 | 최근접의 조건부 유지, 결핍 지도, 자원-작지 관계 기록. https://doi.org/10.1016/j.ejtl.2023.100109 ; https://doi.org/10.1080/21693277.2023.2283031 ; https://www.ocel-standard.org/ |
| 2024 | 공차 경제학의 마찰 구분, 차량 가치/매칭 결합, 트레일러 수요 예측, detention 실무 통계 | 공차 제로 목표 폐기, 차량/트레일러 분리, 서비스시간과 체류 분리. https://doi.org/10.1016/j.ecotra.2024.100361 ; https://doi.org/10.1016/j.engappai.2024.107954 ; https://doi.org/10.1016/j.procs.2024.06.053 ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ |
| 2025 | 게이트-주차장-내부도로-도크를 통합 예약, 동적 슬롯 개선 | 도크 앞의 대기 감소만으로 성과 판정하지 않음. https://doi.org/10.1007/s10100-025-00976-x ; https://doi.org/10.3390/su17135740 |
| 2026 | 생산순서 불확실성을 가진 자동차 정기 밀크런의 확률계획; 최신 공차 통계 | 정기+연속 배차 혼합 대안, 공차 거리와 복귀시간 구분. https://doi.org/10.1287/trsc.2025.0189 ; https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=2755167207567350 |

확립된 사실과 주장의 수준은 다음처럼 구분한다. 자원·시간 보존 및 유한 구간 면적 항등식은 정의에 의한 결과다. Eurostat은 관측 통계, ATRI는 산업 응답 자료, Yang은 메타분석을 포함한 정책 작업 논문이다. 항만·버스·승차 공유의 대부분의 개선율은 시뮬레이션 또는 데이터 기반 계산 연구이며, 자동차 공장에 대한 현장 인과 실증이 아니다. 제조 병목 리뷰와 OCEL은 분석 방법의 근거이지 정책 효과의 근거가 아니다. 2026년 JIT 연구는 실제 자동차의 문제 구조에 직접 가깝지만 우리가 가진 연속 배차 및 유한 도크 큐를 그대로 실험한 것은 아니다.

조사 한계: 일반 웹 검색으로 공개 원문, 기관 저장소, 초록, 공식 발표를 확인했다. ScienceDirect·일부 Wiley·MDPI·ATRI 및 학술지 페이지는 접근 제한(403/429/캐시 실패 또는 신청 양식)으로 전문을 모두 열람하지 못했다. 접근 가능한 출판사 제공 초록·검색 색인과 기관 저장소에 근거한 항목은 해당 범위의 주장만 사용했으며 검증되지 않은 세부 수치를 인용하지 않았다. 특히 Neagoe·Sun·Baller·Carroll 등은 접근 가능한 초록/공개 발췌에 한정했다. 2026년 Baals et al.은 출판사 초록 및 서지, Ackermann & Rieck은 공개 원문, Yang은 공개 원문, Baldouski et al.은 공개 출판사 본문을 확인했다. Eurostat과 Ackermann PDF는 페이지 이미지 열람도 시도했으나 캐시 오류가 발생해 제공된 텍스트로 확인했다. 문헌 검색은 체계적 전수조사가 아니며 미발견은 부재의 증명이 아니다. 원시 TAKT 이벤트 로그나 코드는 읽거나 실행하지 않았다. 앞서 제안한 슬롯 폭, 실험 팔, 목적함수·계수·분모 및 계측 형식은 연구자의 설계 제안이며 채택 판정 또는 외부 산업 표준이 아니다.

## 9. 이 관점이 우리 사례에 바꾸는 것 — 최종 권고 대 근거

| 우리 사례에서 바꿀 것 | 근거 URL |
|---|---|
| **P0.** 강제 복귀와 필요한 공차 재배치를 별도로 정의하고 방향별 차량 보존·결핍을 검산한다. | https://documents1.worldbank.org/curated/en/099308205162416769/pdf/IDU13a832572156cb144151a0da19bc635c5cd88.pdf ; https://doi.org/10.1016/j.ecotra.2024.100361 |
| **P0.** 1.7배의 분모를 검증하고 도크별 작업량, 시간창별 도착 집중, 호환 용량, 완결되지 않은 대기를 계측한다. | https://doi.org/10.1016/j.cie.2022.108787 ; https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations |
| **P0.** 트럭·도크·화물 준비·작지의 다중 객체 이벤트 로그를 남겨 후보 병목을 구분한다. | https://doi.org/10.1080/21693277.2023.2283031 ; https://www.ocel-standard.org/ ; https://zenodo.org/records/8289900 |
| **P1.** +트럭, +도크, 동시 개선의 상호작용과 용량 불변 도착 제어를 비교한다. | https://doi.org/10.1016/j.simpat.2021.102362 ; https://doi.org/10.1007/s10100-025-00976-x |
| **P1.** 최근접 배차를 기준군으로 보존하고 미래 부족확률·재배치 비용·도크 압력을 반영한 배차와 경쟁시킨다. | https://doi.org/10.1016/j.ejtl.2023.100109 ; https://doi.org/10.1016/j.engappai.2024.107954 ; https://doi.org/10.1016/j.trc.2023.104128 |
| **P1.** 조립에 중요한 운송 기회를 보호하는 정기+유연 혼합 및 긴급 예외를 실험한다. | https://doi.org/10.1287/trsc.2025.0189 ; https://doi.org/10.1016/j.tre.2022.102734 |
| **P2.** 트랙터가 실제 도크에 묶여 있는 것이 확인되면 유한 트레일러 풀·야드·하역 인력의 별도 자원 모형을 시험한다. | https://doi.org/10.1016/j.procs.2024.06.053 ; https://ctl.mit.edu/publications/drop-trailer-forecasting-volatile-networks |
| **판정.** 독립 시드 짝별 차이·상호작용 구간, 조립 성과, 종료 미완료 노출, 전체 비용과 법적 제약을 보고한다. | https://www.informs-sim.org/wsc23papers/124.pdf ; https://doi.org/10.1109/WSC.1990.129543 |
