---
id: Q137-webgpt
question_id: Q137
domain: logistics
source: webgpt
title: 매트릭스 · 유연 생산의 부품 공급 동기화(2019 – 2026)
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q137 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q137 연구보고서 — 매트릭스·유연 생산의 자재 공급 및 부품 공급 동기화: AGV·견인차 스케줄링, 지표, 실험 근거 (2019–2026)

조사 기준일: 2026-11-28. 대상은 매트릭스 생산 시스템(matrix manufacturing system, MMS), 혼류 조립, 유연 생산라인에서의 부품 공급, AGV/AMR 및 견인차(tugger/tow train) 운송, 생산-운송 동기화이다. 2019~2026년 연구를 중심으로 하되, 방법의 기원이 되는 이전 논문은 별도 표시한다. 조사 방법은 일반 웹 검색으로 영문 논문 제목, 관련 용어, 독일·중국·폴란드·네덜란드 연구기관 및 공개 코드·데이터를 교차 탐색하고, 출판사와 연구기관 원문/초록/저장소를 열어 확인하는 서술형 근거 조사이다. 체계적 문헌고찰(PRISMA)이나 전수 조사는 아니다. 원문 PDF, 출판사에서 색인된 본문, 초록만 확인한 문헌을 구별한다. 수치의 분모가 다르면 합산하거나 평균하지 않는다. 확인하지 못한 내용은 **not found**로 기록한다.

## 0. 결론 및 판정

**우선 채택할 것은 AGV 전용 최적화 알고리즘 자체가 아니라, 생산의 모든 필요 부품이 갖춰지는 시점을 중심으로 운송의 가치를 판단하는 동기화 모델이다.** 단일 부품의 재고 부족률, 차량 이용률, 단독 운송 시간보다 다음 배치 착수 가능 여부와 그 배치를 지연시키는 부품 집합을 먼저 추적한다. 후보 운송의 조합을 만들고, 동일 상태에서 실행/보류를 비교하는 축약 장부 기반 점수와 재고 수지 검사를 결합한다. 이는 본 보고서의 설계 제안이며 실제 공장 간 트럭망에서 검증된 효과가 아니다. 근거: Filz et al. (2019), https://doi.org/10.1016/j.procir.2019.03.242 ; Liang et al. (2025), https://doi.org/10.1080/00207543.2024.2363435 ; Erdogan et al. (2026), https://doi.org/10.1016/j.ejor.2026.06.038 .

핵심 근거는 다음과 같다.

| 판정 | 확인 내용 | 의미와 출처 |
|---|---|---|
| 직접 관련 모의실험 | 9개 작업장 MMS에서 고정 견인차의 생산 이용률 44%, 제품별 바구니 50%, 가변 AGV 54%. 물류 이용률은 각각 86.7%, 50.0%, 46.8%. | 물류 이용률만 높인다고 생산이 개선되는 것은 아님을 보여 주는 사례. Filz et al. (2019), https://doi.org/10.1016/j.procir.2019.03.242 |
| 직접 관련 알고리즘 | AGV 시간 여유를 이용한 공급 시점 최적화에서 즉시 실행 대비 조기 실행 벌점 89.44% 감소, Gurobi 최적해 대비 0.01% 이내라고 저자 보고. | 조기 공급 벌점에 관한 결과이지 생산 정지나 총비용의 개선율이 아니다. Li et al. (2026), https://doi.org/10.1016/j.cor.2025.107340 |
| 인접 운영 연구 | 생산 일정·AGV 공급 통합 모델에서 이중 수준 탐색의 목적값이 제한된 비교 실험에서 Gurobi 결과보다 19.28% 개선됐다고 보고. | 정확한 최적해보다 더 좋은 해라는 뜻이 아니며, 통합/순차 정책 효과와도 구별해야 함. Liang et al. (2025), https://doi.org/10.1080/00207543.2024.2363435 |
| 인접 운영 연구 | 배터리 제조 사례 기반 조립·제품 이동·자재 공급 통합의 평균 makespan 22% 감소(현행 방식 대비). | 생산과 자재가 동시에 준비되어야 한다는 제약의 실용적 근거. Erdogan et al. (2026), https://doi.org/10.1016/j.ejor.2026.06.038 |
| 전술 계획 연구 | 74개 최적해가 확인된 작은 MMS 설계 인스턴스에서 순차 계획 대비 통합 계획 관련 비용 평균 2.76% 감소. | 설비 배치와 공급방식의 상호의존성 근거. 실시간 배차 개선율로 해석 금지. Schumacher et al. (2026), https://doi.org/10.1080/00207543.2026.2644564 |
| 미확인 | 우리 8.6일 공장 간 판에서 동일한 장부·정시율·차량 제약으로 측정한 외부 논문의 직접 개선율 및 보편적인 동기화 합격 임계값 | **not found**. 자체 홀드아웃으로 검증 필요. |

### 0.1 근거 등급

- 확립된 모델 구성: 재고 수지, 생산 선행 제약, 차량의 픽업-배송 선행 및 용량 제약, 납기 대비 조기/지각의 양의 부분, 짝 차이 통계. 수식 자체의 논리와 특정 정책의 우월성은 별개다. 참고: https://doi.org/10.1287/trsc.1050.0135 ; https://developers.google.com/optimization/routing/pickup_delivery ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm .
- 문헌에서 확인된 관행 및 사례: 고정주기 견인차, 슈퍼마켓, 재고 기반 공급, 키팅, 가변 AGV, 계획-실행 재스케줄링. 이들은 상황별로 적합성을 비교하는 선택지다. 참고: https://doi.org/10.1016/j.procir.2019.03.242 ; https://doi.org/10.1155/2020/2939272 ; https://doi.org/10.1007/978-3-662-62962-8_10 .
- 조건부/논쟁 가능: AGV가 견인차보다 항상 우수하다, JIT가 모든 불확실성 아래서 가능하다, 통합 스케줄링이 항상 경제적이다, 휴리스틱이 모든 경우 정확해를 이긴다. 위 결론은 근거 부족이며 본 보고서는 채택하지 않는다.
- 우리 판에서의 구체적인 점수, 시간창, 실험 시드와 합격 조건은 아래에 새로 제안한다. 문헌에서 도출된 보편값이 아니다.

## 1. 연구 대상과 우리 시뮬레이터의 경계

### 1.1 MMS와 전통적인 혼류 라인의 차이

매트릭스 생산에서 제품은 가변 순서로 독립적인 작업장들을 방문할 수 있으므로 같은 부품의 사용 위치와 시점이 확정되지 않을 수 있다. 순서가 확정된 혼류 라인에서는 생산 계획과 BOM으로 공급요구 시점을 계산하기 상대적으로 쉽다. Filz, Gerberding, Herrmann, Thiede (2019), Procedia CIRP 81, 1004–1009, 특히 §2–4: https://ris.utwente.nl/ws/portalfiles/portal/189570523/10.1016_j.procir.2019.03.242.pdf . Ranke, Bauernhansl (2021), Advances in Automotive Production Technology – Theory and Application: https://doi.org/10.1007/978-3-662-62962-8_10 .

| 구분 | 공장 내부 MMS/유연라인 | 우리 공장 간 판 | 전이 판단 |
|---|---|---|---|
| 공급 대상 | 작업장, 공정 모듈, 조립 라인 | 공급자·상류 부품공장·조립공장 | 생산 시작의 필요 부품 집합이라는 공통 구조 |
| 운송 자원 | AGV/AMR, 견인차 | 도로 트럭 | 용량·배차·도착 제약은 전이 가능, 차량 물리 파라미터는 별개 |
| 생산 경로 | 대체 작업장 및 가변 순서 가능 | 기존 판의 공장·BOM·작지 경로 | 실제 대체가 가능한 공정만 모델링; 임의의 공장 전환 금지 |
| 시간 | 논문별 초·분 단위 | 30초/틱, 약 8.6일 | 논문의 시간 단위를 변환할 수 있으나 계수는 다시 측정 |
| 제약 | 경로 교차, 충돌, 충전, 작업장 공간 등 | 도크, 운전자 근무·휴식, 공급자 재고, 도로 이동 등 | 실제 엔진의 제약 검사기를 유지 |
| 목적 | 재고, 거리, 서비스 지각, makespan 등 | 정지·지각·차량·재고 등의 총 장부, 정시율 | 원 논문 목적함수를 그대로 경제적 판정에 쓰지 않음 |

왼쪽 열의 근거는 Filz et al. (2019) https://doi.org/10.1016/j.procir.2019.03.242 ; Zou et al. (2021) https://doi.org/10.1016/j.asoc.2020.106945 ; Sperling et al. (2023) https://doi.org/10.1109/ACCESS.2023.3308216 . 오른쪽 열은 사용자 제공 조건 및 내부 문서 00-PROJECT-BRIEF.md (2026-11-28)의 내용을 정리한 것이며 외부 공개 URL은 **not found**. 실제 BMW·Škoda·Toyota·Hyundai 공장의 경로, 차량 규모, 비용 단가를 외부 실측으로 확인했다는 뜻은 아니다.

내부 참고치(잠정): Leipzig 판 24,780틱, 정지 비용 약 54%, 지각 비용 약 32%의 총비용 구성, 공장·품목별 집계 재고로 로트 식별 없음. 기존 빈 복귀 제거 비교 15짝에서 정시율 +3.06%p [2.07, 4.11], 총비용 +3.27% [-2.31, 8.82]로 방향 불확실. 내부 브리프의 수치일 뿐 독립 검증값은 아니다. 출처: 00-PROJECT-BRIEF.md, §§2–3; 외부 URL **not found**. 이 연구에서는 기존 판의 토폴로지와 장부를 고정한 상태에서 공급 동기화 정책의 증분 효과를 분리한다.

### 1.2 (a) 운영상의 결정 및 결정 시점 정보

공급 동기화는 단순한 '도착시각이 납기와 일치하는 비율'이 아니다. 여기서는 **예정된 생산 배치의 필요한 부품과 필요 수량 전부를, 유효한 사용 위치에서, 생산 가능 시점에 준비하면서 조기 보유와 늦은 공급의 손실을 함께 줄이는 결정**으로 정의한다. 공급 위치·수량·시간의 불확실성과 다차원적인 공급 적합성 문제를 다룬 근거: Ranke & Bauernhansl (2021), https://doi.org/10.1007/978-3-662-62962-8_10 ; Kalinowski et al. (2025), https://doi.org/10.1016/j.ifacol.2025.11.884 . 이 문장의 구체적 수식화는 본 보고서의 운영 정의다.

의사결정 시점 t에서의 상태 및 관측 경계를 다음처럼 고정한다.

| 항목 | 결정에 허용할 정보 | 금지할 정보 |
|---|---|---|
| 생산 | 이미 공개된 작지의 release, due, 수량, BOM, 공정 선행관계, 현재 작업장 상태·잔여 처리시간 | 아직 생성되지 않은 수요의 실제 값, 미래 고장 시각 |
| 재고 | 현재 실재고, 이미 확정된 출고 예약·적재, 관측 가능한 도착 예정 수량 | 도착하지 않은 재고를 현재 가용 재고로 처리 |
| 차량 | 위치, 적재품목/수량, 예정 경로, 가능 운행·휴식, 도크 예약, 관측된 혼잡 | 미래 난수로부터 실제 도착시간을 미리 읽기 |
| 예측 | 시점 t까지 얻은 ETA 분포, 수요 예보, 예정된 생산 순서, 통행시간 모델 | 홀드아웃 실행 결과 및 비공개 RNG 상태로 정책 선택 |
| 실행 결정 | 차량, 품목·수량, 출발 시점, 공급자/목적지, 정차 순서, 실행/보류, 확정 계획 중 미동결 구간 | 이미 실행 중인 적재·하역을 불가능한 방식으로 취소하거나 차량 제약 무시 |

위 정보 계약은 연구 제안이다. ERP의 사전 요구와 실시간 수요를 분리하는 문헌 사례: Smart Cyber-Physical Manufacturing: Extended and Real-Time Optimization of Logistics Resources in Matrix Production (2019), Applied Sciences 9(7), 1287, https://doi.org/10.3390/app9071287 ; Liang et al. (2025), https://doi.org/10.1080/00207543.2024.2363435 .

정책은 비예견적(non-anticipative)이어야 한다. 수식으로는 정보집합 $\mathcal F_t$에 대하여 $a_t=\pi(\mathcal F_t)$이고, 미래 외생 난수의 실제 실현값은 $\mathcal F_t$에 포함하지 않는다. 상태 스냅숏에 RNG 상태가 저장되더라도 평가용 재현과 정책이 볼 수 있는 예측을 구별한다. 예측 확률모형으로 계산하는 것은 허용하되 참값을 이용한 최적 행동은 오라클 상한선에서만 평가한다.

## 2. (b) 대표 방법과 수식

다음 모델은 여러 논문의 문제구조를 우리 판에 맞게 재정식화한 것이다. 논문의 수식을 문자 그대로 옮긴 것이 아니다. 별도로 원 논문 고유의 목표 및 검증 범위를 표시한다.

### 2.1 기호 및 차원

| 기호 | 정의 | 단위 |
|---|---|---|
| $t,H,L$ | 현재 시점, 판 종료 시점, 재계획 탐색 길이 | 틱 |
| $\Delta$ | 틱 길이 | 30초/틱 |
| $p,i,b,j,v$ | 공장/작업장, 품목, 배치, 작지, 차량 식별자 | 없음 |
| $B_b$ | 배치 생산 수량 | 제품 개 |
| $a_{bi}$ | 제품 1개당 필요 품목 i의 수량 | 부품 개/제품 개 |
| $r_{bi}=a_{bi}B_b$ | 배치 b의 필요 품목 i 수량 | 부품 개 |
| $I_{pi}(t)$ | 실재고(가용재고는 예약 차감 후 별도 산출) | 부품 개 |
| $D_{pi}(t),U_{pi}(t),P_{pi}(t)$ | 입고, 출고, 생산완료에 따른 재고 증가 | 부품 개/틱 |
| $x_{bt}$ | 배치 b가 시점 t에 시작하면 1 | 이진 |
| $S_b,C_b$ | 배치 시작/완료 | 틱 |
| $d_j,R_j,q_j$ | 작지 납기, 공개/릴리스 시점, 작지 수량 | 틱, 틱, 제품 개 |
| $c_p^{stop},k_j$ | 자재 정지 비용률, 작지 지각 단가 | 비용/공장-틱, 비용/(제품 개·틱) |
| $A_{bi}$ | 고정된 장부상 수량 배분으로 필요수량 확보가 되는 시점 | 틱 |
| $\widehat A_{bi}$ | 결정 시점에 예측한 확보 시점 | 틱 |
| $[z]_+$ | $\max(z,0)$ | z와 동일 |

재고 수지가 이산 틱 이벤트 순서와 일치하도록 실제 입고/소비 정의를 엔진에서 확정한다. 시간은 내부 정수 틱으로 유지하고, 외부 시간 보고에만 $\Delta$를 곱한다.

### 2.2 자재 수지 및 모든 필요 부품 제약 (AND-join)

$$
I_{pi}(t+1)=I_{pi}(t)+D_{pi}(t)+P_{pi}(t)-U_{pi}(t)-\sum_{b:p(b)=p}r_{bi}x_{bt}
$$

$$
I_{pi}(t+1)\ge0,\qquad \sum_t x_{bt}\le1 .
$$

같은 틱에 입고가 생산착수 이전에 처리되는 엔진이라면 입고를 시작 전 재고에 포함하고, 반대라면 다음 틱부터 사용 가능하도록 한다. 동일 틱 내 여러 시작을 허용하면 그 합계가 재고를 초과하지 않게 검사한다. 재고를 로트로 추적하지 않는 판이라도 수량 예약을 중복 차감하지 않으면 구현 가능하다. 생산 시작 전 가용량 $\widetilde I_{pi}(t)$에 대해

$$
Ready_b(t)=\prod_{i:r_{bi}>0}\mathbf 1\{\widetilde I_{p(b)i}(t)\ge r_{bi}\},
\quad Start_b(t)\le Ready_b(t).
$$

추가로 작지 release, 선행 공정 완료, 설비 가용성, 생산 순서 제약이 만족되어야 실제로 착수할 수 있다. 공급 동기화 관점에서 한 부품만 배송해도 다른 필수 부품이 부족하면 즉시 착수하지 못한다. 이는 AND 조건의 논리적 귀결이다. 다만 선행 부품을 미리 공급해 두면 미래 손실이 감소할 수 있으므로 한 건의 운송을 영구히 무가치하다고 판정하지 않는다.

연구 근거: 생산과 공급의 결합을 명시한 Liang, Zhou, Jiang (2025), IJPR 63(3), 882–903, https://doi.org/10.1080/00207543.2024.2363435 ; Erdogan, Dang, Mohammadi, Adan (2026), EJOR, https://doi.org/10.1016/j.ejor.2026.06.038 . 위 수지·배치 AND 식은 우리 엔진의 배치 시작 의미에 따른 재정식화다.

현재 또는 고정된 배치 예약 순서를 사용해 경쟁 재고를 서로 배분하면, 물량이 계속 예약되어 다른 배치에 재할당되지 않는 범위에서 전체 준비 시점을 다음처럼 표현할 수 있다.

$$
A_b=\max_{i:r_{bi}>0}A_{bi},\qquad S_b\ge\max(A_b,S_b^0).
$$

$S_b^0$는 자재가 충분하다고 가정했을 때의 계획 착수/설비·선행 제약 충족 시각이다. $A_{bi}$가 무한대인 미충족 부품이 있으면 $A_b$도 무한대다. $S_b^0$가 실제 스케줄의 변경으로 변할 수 있으므로 결정 전에 동결한 기준과 사후 실측을 분리한다. 동일 배치를 다른 생산 장소로 바꿀 수 있는 경우에는 장소별로 $A_b$를 따로 계산한다.

### 2.3 역방향 스케줄링: 납기에서 필요한 공급 시점으로

작지 j의 공정 DAG를 $G_j=(O_j,E_j)$라 하고 각 작업 o의 처리시간을 $p_o$ (틱), 간선 o→u의 예상 운송/대기 시간을 $\ell_{ou}$ (틱)로 둔다. 단말 작업의 필요 완료시각은 작지 납기 $d_j$, 내부 작업은 후속 작업의 필요 시작시각에서 역산한다.

$$
LF_o=\begin{cases}d_j & \text{terminal}\\
\min_{u:(o,u)\in E_j}(LS_u-\ell_{ou}) & \text{otherwise},\end{cases}
\qquad LS_o=LF_o-p_o .
$$

이는 고정 경로, 추정 처리시간 및 자원 충돌을 일단 무시한 필요시각 계산이다. 설비와 도크의 실제 자원 경쟁, 캘린더를 역방향으로 검사하지 않으면 타당한 일정이 보장되지 않는다. 여유가 음수인 작업을 검출하고 예상 납기 지각과 연결하는 데 쓰는 것이 적절하다.

부품 i의 배치 b 공급 목표 $n_{bi}$를 해당 작업의 계획 착수시점 또는 위의 $LS_o$에 기반해 정한다. $\widehat L_{bi}$가 공급자 준비, 픽업 대기, 도로 이동, 하역의 합이고 $h_{bi}$가 불확실성 완충이면 가장 늦은 목표 출발시각

$$
D^{latest}_{bi}=n_{bi}-\widehat L_{bi}-h_{bi}.
$$

예측 ETA에 대한 슬랙은

$$
\sigma_{bi}=n_{bi}-\widehat A_{bi},\qquad
\sigma_b=n_b-\max_i\widehat A_{bi}.
$$

양수는 예정 필요시각보다 먼저 갖춰질 전망, 음수는 늦을 전망이다. $h_{bi}$는 공개된 훈련 구간의 예측오차 분포에서 얻는다. 외부의 고정 안전 여유값은 **not found**. 우리 판에서는 $Q_{1-\epsilon}$ 분위수 방식의 보정 및 $h=0$ 대조군을 제안한다. 참조: Kalinowski, Krenczyk, Jarzyńska (2025), IFAC-PapersOnLine 59(24), 317–321, 역방향 스케줄링 및 DES를 이용한 부품 생산-주조립 연계, https://doi.org/10.1016/j.ifacol.2025.11.884 ; Li et al. (2026), https://doi.org/10.1016/j.cor.2025.107340 . 논문에서 우리 공장의 틱 단위 수식 및 완충값이 직접 검증된 것은 아니다.

### 2.4 견인차의 JIT 공급 스케줄링

생산 순서가 알려진 혼류라인에 대해 품목 i의 누적 수요 $F_i(t)=\sum_{\tau\le t}d_i^{use}(\tau)$, 누적 배송 $R_i(t)=\sum_{r:A_r\le t}q_{ri}$를 정의하면

$$
I_i(t)=I_i(0)+R_i(t)-F_i(t),\quad 0\le I_i(t)\le \overline I_i .
$$

$q_{ri}$는 운행 r이 적재·배송하는 품목 i 수량, $A_r$는 배송 완료 틱, $\overline I_i$는 해당 저장공간에 따른 상한이다. 용기 크기와 무게가 다르면 용량 제약은 단순 부품 개수 대신 팔레트·부피·질량 단위로 설정한다. 예를 들어

$$
\sum_i w_i q_{ri}\le Q_v^w,\quad
\sum_i u_i q_{ri}\le Q_v^{vol}.
$$

$w_i,u_i$는 부품 단위당 질량/부피, $Q_v^w,Q_v^{vol}$은 차량별 한계다. 고정된 라인 수요에서는 재고가 0 미만이 되는 첫 예정 시각을 공급 마감으로 삼아 묶음과 출발을 결정할 수 있다.

Peng, Zeng, Han, Xia (2020), Discrete Dynamics in Nature and Society, article 2939272, https://doi.org/10.1155/2020/2939272 에서는 우선 견인차 수 최소화, 다음 재고 수준 최소화의 두 목표를 사용한다. 큰 문제에 부족시점을 계산하는 휴리스틱을 사용하고 주기 배송과 비교했다. Xia, Zhang, Gao, Yang, Peng (2023), Sustainability 15(19), 14567, https://doi.org/10.3390/su151914567 은 단일 견인차의 적재·출발·경로·재고비를 함께 고려한다. 참고 기원: Emde & Gendreau (2017), European Journal of Operational Research 260(1), 255–267, https://doi.org/10.1016/j.ejor.2016.12.012 (범위 이전 연구).

우리 장부에 옮길 때는 차량 대수를 우선 최소화하는 사전식 목적을 그대로 쓰지 않는다. 대수가 고정된 비교에서는 생산 손실 감소와 차량 자체비용을 함께 계산해야 하며, 미확정 생산 순서는 시점 t의 예측 수요로만 계산한다. 재고 부족 금지는 deterministic 소형 오라클에서는 유용하지만, 실제 확률적 환경에서는 불가능한 서비스 요구로 모든 해를 배제하지 않도록 자재 정지와 지각을 장부로 계측한다.

### 2.5 AGV/트럭의 픽업·배송 및 시간창 (PDPTW)

차량 v의 운송 요청 r은 $(o_r,dest_r,q_r,e_r,l_r)$, 즉 출발 위치, 도착 위치, 적재량, 서비스 가능 시작, 목표 마감이다. 방문 노드 i에서 서비스 시작 $T_i$, 서비스시간 $h_i$, 이동시간 $\tau_{ij}$, 선택 간선 $y_{ijv}\in\{0,1\}$, 큰 상수 M을 두면 기본 선후관계는

$$
T_j\ge T_i+h_i+\tau_{ij}-M(1-y_{ijv}),\quad
T_{drop(r)}\ge T_{pick(r)}+h_{pick(r)}.
$$

픽업과 배송의 차량은 동일해야 한다(환적을 허용하는 모델이면 환적을 별도 제약). 각 요청의 픽업/배송 방문, 차량별 흐름 보존, 적재량 갱신과 $0\le L_v(t)\le Q_v$를 명시한다. 경로 중 적재/하역 위치의 서비스 시간과 도크 용량을 검사한다. 법적·안전 시간창은 하드 제약으로, 생산에 대한 희망 시각은 필요시 소프트 제약으로 분리한다.

$$
E_r=[n_r-A_r]_+,\qquad T_r^{late}=[A_r-n_r]_+ .
$$

$A_r$는 사용 가능 입고 완료 시점, $n_r$는 예정 공급 목표다. 흔히 비교할 수 있는 다목적 형태는

$$
\min \sum_{v,i,j}c_{ijv}y_{ijv}
       +\sum_r(\alpha_r E_r+\beta_r T_r^{late})
       +\sum_v f_v z_v .
$$

$c_{ijv}$는 비용, $\alpha_r,\beta_r$는 비용/틱(수량비례라면 요청량까지 포함), $f_v$는 활성 차량 비용, $z_v$는 활성 여부다. 이 식은 JIT·PDPTW 목적의 예시이며 특정 논문 식 번호의 전재가 아니다.

표준적 PDPTW의 기초 근거: Røpke & Pisinger (2006), Transportation Science 40(4), 455–472, https://doi.org/10.1287/trsc.1050.0135 ; Google OR-Tools 공식 픽업-배송 예제 https://developers.google.com/optimization/routing/pickup_delivery . 범위 내 MMS 논문: Zou, Pan, Taşgetiren (2021), Applied Soft Computing, 106945, 다구획 AGV의 이동·서비스·차량비 최소화, https://doi.org/10.1016/j.asoc.2020.106945 ; Zou, Pan, Wang (2021), Knowledge-Based Systems 218, 106881, 서비스 만족과 배송비 다목적 MILP, https://doi.org/10.1016/j.knosys.2021.106881 ; Zou et al. (2022), Knowledge-Based Systems, 108334, 에너지·대수·고객 만족, https://doi.org/10.1016/j.knosys.2022.108334 .

위 목적함수는 물류 요청만을 점수화하므로, 여러 부품이 함께 필요하고 상류 생산이 하류를 결정하는 우리 문제에서는 여전히 불충분하다. 이 한계가 2.7절의 장부 기반 평가를 추가하는 이유다.

### 2.6 시간 여유(FTS)와 ALNS

고정 운행 순서 $(0,1,\ldots,m)$, 서비스 가능 창 $[e_k,l_k]$, 이동시간 $\tau_{k,k+1}$, 서비스시간 $h_k$가 주어졌다고 가정한다. 아래는 시간창만 고려한 간단한 전후방 전파식이다.

$$
ES_0=\max(t,e_0),\quad
ES_{k+1}=\max(e_{k+1},ES_k+h_k+\tau_{k,k+1}),
$$
$$
LS_m=l_m,\quad
LS_k=\min(l_k,LS_{k+1}-h_k-\tau_{k,k+1}),\quad
F_k=LS_k-ES_k .
$$

$F_k$ (틱)는 해당 위치에서 앞당긴 일정과 가장 늦은 가능 일정 사이의 여유다. $F_k<0$이면 해당 조건으로는 창을 충족할 수 없다. 재고·차량 용량·도크·휴식이 시간에 따라 변하면 위 식만으로는 충분하지 않아 실제 타당성 검사가 필요하다.

Li, Wu, Wang, Li (2026), Computers & Operations Research 187, 107340, https://doi.org/10.1016/j.cor.2025.107340 은 forward time slack과 backward time tightening을 이용하는 SES(slack-aware execution strategy)를 ALNS와 결합했다. 목적은 이동 거리, 조기 실행 벌점, AGV 이용 관련 항의 가중합이다. 본 보고서는 저자들이 보고한 성과를 이용하되, 위 전파식은 기본 시간창의 독립 재정식화이며 논문 고유 SES의 전체 상세식·재고 타당성 증명·코드는 **not found**(출판사에서 확인 가능한 본문 일부만 이용).

ALNS의 기본 동작은 초기 가능해를 만든 뒤 일부 요청/구간을 제거(destroy), 재삽입(repair)하고 목적값과 수용규칙에 따라 갱신하는 것이다. 연산자 성과를 반영한 적응 가중치의 한 가지 구현은

$$
w_k^{new}=(1-\rho)w_k^{old}+\rho\,\frac{s_k}{n_k},
\quad P(k)=\frac{w_k}{\sum_h w_h}
$$

이며 $n_k>0$일 때만 업데이트하고 미사용 연산자는 유지한다. $s_k$는 해당 연산자의 점수 합, $n_k$는 사용 횟수, $\rho\in[0,1]$은 제안하는 적응률이다. 원 논문과 구현에 따라 보상·업데이트 정의가 다르다. Røpke & Pisinger (2006), https://doi.org/10.1287/trsc.1050.0135 ; Wouda & Lan (2023), Journal of Open Source Software 8(81), 5028, https://doi.org/10.21105/joss.05028 ; 코드 https://github.com/N-Wouda/ALNS .

우리 판의 후보 연산자(제안): 동일 조립 배치의 부족품 묶음 제거/삽입, 예상 정지 비용이 큰 배치의 공급 작업 당김, 미래 재고를 과도하게 앞당긴 공급 늦춤, 차량 간 경로 이동, 기존 정차에 부족품 추가, 불필요한 빈 복귀 대신 가능 위치에서 보류/다음 운행. 도크 혼잡 및 운전자 휴식 제약에 대한 엔진의 독립 타당성 판정이 필요하다. ALNS가 반복 개선을 보장하거나 실제 경제 비용을 낮추는 것은 사전 가정하지 않는다.

### 2.7 우리 판의 장부와 직접 결합하는 생산-운송 동시 평가

정지 비용을 실제 엔진의 정지 사유(자재 부족)를 사용해

$$
J_{stop}=\sum_{p}\sum_{t=0}^{H-1}c_p^{stop}\,
  \mathbf 1\{\text{demand, line available, material shortage at }(p,t)\}
$$

로 적는다. 실제 계측에서는 가동 중, 수리 중, 수요 없음, 자재 부족 등 원인 구분 및 중복 집계를 먼저 확인한다. 기존 엔진 장부의 정의를 수정하자는 의미가 아니라 그 의미를 검증하는 제안이다.

현재 작지 종료 시 일회 지각 비용은

$$
J_{late}^{close}=\sum_{j:C_j\le H}k_jq_j[C_j-d_j]_+ .
$$

미완료 작지를 비용 0으로 처리하는 종료 편향이 사용자 조건상 존재할 수 있다. 비교용 누적 지각 하한(정의 제안)은 다음과 같다. 미완료이면 $C_j=+\infty$로 둔다.

$$
J_{late}^{accrued}(H)=\sum_{j:R_j\le H}k_jq_j[\min(C_j,H)-d_j]_+ .
$$

이는 종료까지 실제로 쌓인 지각 틱×수량 단가로, 종료 후의 미래 최종 지각비를 추정한 값이 아니다. 동일하게 완료된 작지에는 기존 장부와 같은 비용이 부과되고, 종료 시 미완료인 기한 초과 작지에도 종료까지의 비용을 부과한다. 작지 수량 전체가 종료 시 확정되는 기존 모델을 따른다. 부분납품별 지각 비용 정의가 필요한 경우 별도 규약을 세운다.

$$
J_{other}=J_{wage}+J_{fuel}+J_{depr}+J_{holding}+J_{other\ existing}.
$$
$$
J^{corrected}=J_{stop}+J_{late}^{accrued}+J_{other}.
$$

기존 장부는 삭제하거나 조용히 바꾸지 않고, 두 평가열 $J^{old},J^{corrected}$ 및 미완료 수량을 나란히 기록한다. 비용 자체의 회계적 단가가 실제 제조사와 같다는 외부 근거는 **not found**. 이 보정식은 주어진 비용 정의에서 대수적으로 도출되며 논문에서 채택된 산업 표준이라는 주장이 아니다.

결정 시점 상태 $s_t$에서 가능한 후보계획 a와 동일한 보류 비교계획 $a_0$를, 동일 예측 시나리오 $\xi_\ell$ 아래 각각 길이 L까지 모의하여

$$
\widehat V_t(a)=\frac{1}{m}\sum_{\ell=1}^{m}
\left[\widehat J(s_t,a_0,\xi_\ell;L)-\widehat J(s_t,a,\xi_\ell;L)\right].
$$

여기서 $\widehat J$는 정지+누적 지각 축약 장부 또는 총 장부로 사전 고정하고, 보류 대안은 현행 정책의 안전하고 실행 가능한 대체 행동을 정의한다. 실제 미래 난수는 사용 금지. L 끝 이후의 영향은 미반영일 수 있으므로 별도 잔여작지·미충족 수량을 기록하고, 여러 L에서 순위 안정성을 훈련판에서 검증한다.

복수 후보의 상호작용을

$$
\Gamma(a,b)=V(a\cup b)-V(a)-V(b)
$$

로 계측한다. $\Gamma>0$이면 보완, $\Gamma<0$이면 경합/대체 가능성을 의심한다. 같은 공장 도크나 차량을 동시에 쓰는 불가능한 조합은 비교에서 제거한다. 단순 수식 예: 한 배치에 A·B 각 1개가 필요하며 양쪽 0개, 다음 틱에 둘 다 필요한 경우, 단독 공급은 배치를 열지 못하지만 두 건이 같이 도착하면 착수 가능하다. 이 예는 외부 통계가 아니라 AND-join의 구성 반례다.

상류 물량은 실제 부품 생산과 이동을 통해서만 하류에 도달한다. 상류 배송의 가치가 하류 정지 회피로 나타날 수 있으므로 직접 목적지의 재고만 보는 점수는 이를 놓칠 수 있다. 반대로 동일 하류 정지 절감액을 여러 상류 요청에 각각 더하면 중복이다. 따라서 최종 후보 묶음은 한 개의 분기 실행 결과로 평가한다. 내부 브리프에는 저장/복원과 copy-on-write 분기 기능이 있으나 전역 연계 때문에 일찍 갈라지는 문제가 기록돼 있다. 이에 따라 축약 모델의 순위 보존을 먼저 검증한다. 외부 구조적 근거는 https://doi.org/10.1016/j.ifacol.2025.11.884 ; https://doi.org/10.1016/j.ejor.2026.06.038 ; https://doi.org/10.1080/00207543.2024.2363435 .

### 2.8 다른 계획 계층과 알고리즘 비교

| 방법 | 주된 결정 | 장점/한계 | 원 논문 |
|---|---|---|---|
| 고정주기 견인차 / 재고 신호 | 주기, 투어 적재, 정차 | 명확한 수요·고정 흐름에서는 단순; 순서 변경·경로 경합에 취약할 수 있음 | Peng et al. (2020), https://doi.org/10.1155/2020/2939272 |
| 순차 JIT·역방향 계획 | 필요 시점 산출 후 운송 할당 | 기준 정책·마감 계산의 설명성이 좋음; 자원 경쟁에서 일정 충돌 | Kalinowski et al. (2025), https://doi.org/10.1016/j.ifacol.2025.11.884 |
| 다구획 AGV MILP / iterated greedy | 운행 묶음 및 다구획 적재 | 수량·시각 제약 표현; 공장 간 하류 생산 효과는 확장 필요 | Zou et al. (2021), https://doi.org/10.1016/j.asoc.2020.106945 |
| 통합 MILP | 생산 배정·순서, 자재 배송 | 작은 결정론적 판의 검증 오라클; 규모 및 예측 불확실성 한계 | Liang et al. (2025), https://doi.org/10.1080/00207543.2024.2363435 |
| VNS/ALNS | 생산·운송 일정 반복 개선 | 대규모 가능해 탐색; 최적성 보장하지 않음 | Liang et al. (2025), https://doi.org/10.1080/00207543.2024.2363435 ; Li et al. (2026), https://doi.org/10.1016/j.cor.2025.107340 |
| matheuristic | 휴리스틱 후보+선형계획 | 조립·제품이동·자재공급 결합 가능 | Erdogan et al. (2026), https://doi.org/10.1016/j.ejor.2026.06.038 |
| 전술 MIP/GA | 설비 배치와 직접/간접 공급방식 | 중기 설계의 비용 trade-off; 실시간 운송 일정과 다른 문제 | Schumacher et al. (2026), https://doi.org/10.1080/00207543.2026.2644564 |

권고 순서는 ① 정보 누출 없는 마감·슬랙 계산, ② 부족 부품 집합/운송 조합의 계측, ③ 작은 MILP/완전탐색 검증, ④ 축약 분기 가치 순위, ⑤ 필요시 ALNS 확대이다. 학습형 정책이나 새 차량 물리모델은 1차 검증에 필수 아님.

## 3. 동기화 지표와 분모

공급 동기화의 국제적으로 통일된 단일 지표 및 동일 임계값은 이번 조사에서 **not found**. Ranke & Bauernhansl (2021)은 공급 동기성(synchrony of supply)을 10개 평가 기준 중 하나로 다루고 1–5점 평가를 사용하나, 우리 장부에 적용할 보편적인 시간 기반 KPI는 제공하지 않는다(문헌·전문가 논의에 의한 평가, 실측 확률이 아님). 원문 https://publica-rest.fraunhofer.de/server/api/core/bitstreams/02a9817b-0f26-4b75-9ae3-0b80809e772a/content ; https://doi.org/10.1007/978-3-662-62962-8_10 .

따라서 아래를 우리 판의 재현 가능한 KPI 명세로 제안한다. 시간창 및 조기/지각과 생산 일정 통합의 문헌적 동기: https://doi.org/10.1016/j.cor.2025.107340 ; https://doi.org/10.1155/2020/2939272 ; https://doi.org/10.1080/00207543.2024.2363435 . 아래 표의 정확한 분모·검열 규칙·집합 정의는 연구 제안이다.

| 지표 | 정의 | 단위/분모 및 주의 |
|---|---|---|
| 작지 기준 정시율(프로젝트 OTIF) | $100\sum_{j\in\mathcal J_H}1\{C_j\le d_j\}/|\mathcal J_H|$ | %, $\mathcal J_H=\{j:0\le d_j\le H\}$; 미완료는 실패, 작지 건수 기준. 부분납품 의미는 내부 정의 확인. |
| 배치 재료 준비율 | $100\sum_{b\in\mathcal B_H}1\{A_b\le n_b\}/|\mathcal B_H|$ | %, 필요시각이 판 안인 미리 고정한 배치 집합; 필요시각 기준으로 집계. 시작된 배치만 분모로 삼지 않음. |
| 양측 시간창 공급률 | $100\sum_{r\in\mathcal R_H}1\{n_r-e_r\le A_r\le n_r+l_r\}/|\mathcal R_H|$ | %, 확정된 목표 공급요청 기준, $e_r,l_r$는 허용 조기/지각 틱, 미완료 실패. |
| 자재 정지 노출 | $\sum_{pt}1\{\text{material-starved and otherwise ready}\}\Delta/60$ | 공장-분. 병렬공장 합계라 판의 시간보다 클 수 있음. |
| 자재 정지율 | $\sum_{pt}1\{\text{starved and otherwise ready}\}/\sum_{pt}1\{\text{demand and line available}\}$ | 분모는 생산 시도 기회 공장-틱. 백분율 보고 시 ×100. |
| 전체 준비 지연 | $[A_b-n_b]_+$ | 틱 또는 분, 미완료는 종료까지 하한 $[\min(A_b,H)-n_b]_+$와 미완료 건수 별도. |
| 부품 확보 시각 산포 | $\max_i A_{bi}-\min_i A_{bi}$ | 틱, 모두 확보된 배치에서만 계산하고 검열 건수도 보고. 작을수록 반드시 좋지는 않음(기존 적정재고 포함). |
| 조기 보유 노출 | $\sum_{b,i}r_{bi}[n_b-A_{bi}]_+$ | 부품-틱, 수량 예약이 명시된 경우의 근사; 실제 재고 보유비와 중복 가산 금지. |
| 물류 작업 납기 지각 | $\sum_r q_r[\min(A_r,H)-n_r]_+$ | 요청 물량-틱. 실제 주문 납기와 다름. |
| 잔여 지각/미완료 | $\sum_{j\in\mathcal J_H:C_j>H}q_j$ 및 $J_{late}^{accrued}-J_{late}^{close}$ | 제품 개 및 비용; 종료 편향 진단. |
| 차량 이용률 | $\sum_v \text{busyTicks}_v/\sum_v\text{availableTicks}_v$ | %, busy와 available의 포함 범위(도크 대기/휴식/운행) 명시. 별도 loaded/empty/wait/rest 비율. |
| 완료시간(makespan) | $\max_{j\in\mathcal J}C_j-\min_{j\in\mathcal J}R_j$ | 틱; 동일 유한 작업 집합 완전 완료 시 사용. 미완료 판에 계산하면 검열값임을 명시. |
| 순위 일치율 | $\sum_{d}\sum_{a<b}1\{\operatorname{sign}\widehat\Delta J_{d,ab}=\operatorname{sign}\Delta J^{full}_{d,ab}\}/\sum_d N_d$ | %, 두 후보 비교쌍(동점 규칙 사전 고정), $N_d$는 비교 가능한 후보쌍 수. 축약 모델 검증용. |

추가 규칙:

1. 빈 분모는 0%가 아니라 NA로 보고한다. 필요시각/요청 집합은 정책에 따라 유리하게 변경하지 않는다. 외생 작지 ID가 공통이면 동일 코호트, 내생 배치 경로가 달라 공통 ID가 없으면 배치 KPI의 차이가 구성 변화도 반영한다는 점을 명시한다.
2. $n_b$는 후보 실행 뒤 유리한 방향으로 옮겨 적지 않는다. 같은 결정 시점에서 미리 기록한 기준 생산 스케줄 또는 납기 역산 기준을 사용한다. 실행 결과 발생한 실제 착수 시점을 별도 열로 둔다.
3. 집계 재고뿐인 우리 판에서는 A_{bi}를 실제 물리 로트 입고시각이라고 부르면 안 된다. FIFO 등 봉인된 수량 배분 규칙으로 배치별 필요수량의 가용 시점을 만들고, 최초 재고·예약·입고·소비·공장 자체 생산을 수지로 맞춘다. 관찰이 불가능하면 준비시각 산포는 NA로 두고 실제 정지와 배치 착수 지표를 사용한다.
4. 의도적으로 재고를 먼저 쌓아 둔 뒤 모든 부품이 준비된 경우 부품 확보시각 산포가 커도 생산에는 유리할 수 있다. 동기화 성공은 시간 산포 단독 최소화가 아니다. 동일 장부와 재고·정지·정시율의 균형으로 판단한다.

## 4. (c) 발표 수치와 전이 조건

### 4.1 핵심 직접 문헌: Filz et al. (2019)

Marc-André Filz, Johann Gerberding, Christoph Herrmann, Sebastian Thiede. Analyzing different material supply strategies in matrix-structured manufacturing systems. Procedia CIRP 81 (52nd CIRP CMS), 1004–1009. 원문 §4, Fig. 6, Tables 2–4. https://doi.org/10.1016/j.procir.2019.03.242 ; 저자기관 공개 PDF https://ris.utwente.nl/ws/portalfiles/portal/189570523/10.1016_j.procir.2019.03.242.pdf .

| 공급 방식 | 생산설비 이용률 | 산출량(개) | 제품 P1 평균 리드타임(분) | P2 평균 리드타임(분) | 물류 이용률 |
|---|---:|---:|---:|---:|---:|
| 재료공급 제약 미포함 목표 | 59.6% | 16,377 | 80.48 | 68.95 | 100% (논문 표의 목표값) |
| 고정 견인차 | 44% | 11,316 | 118.81 | 101.06 | 86.7% |
| 제품별 바구니 | 50% | 13,704 | 97.83 | 84.35 | 50.0% |
| 가변 AGV | 54% | 14,981 | 84.84 | 72.72 | 46.8% |

9개 작업장, 동시 존재 제품 최대 9개, AnyLogic 기반 사례다. 견인차 대비 AGV 산출량 차이는 $(14981-11316)/11316=32.39\%$ (본 보고서 재계산)이며 목표 대비 AGV 산출량 부족은 논문 보고 8.52%. 고정/가변 할당·경로와 슈퍼마켓 위치가 동시에 달라진 비교다. 이 실험은 순수 배차 알고리즘의 효과나 동일 비용·차량 대수 조건의 인과적 효과를 분리하지 않는다. 실제 산업 개선율로 해석 금지. 출처: 위 논문 Tables 2–4 및 Fig. 6.

### 4.2 보완 문헌 수치

| 저자·연도·venue | 보고 수치/범위와 비교 기준 | 조건 및 전이 한계 | 출처 URL |
|---|---|---|---|
| Peng, Zeng, Han, Xia (2020), Discrete Dynamics in Nature and Society | 견인차 용량 3, 4, 5의 실험; JIT 방식 재고가 주기 배송보다 낮음. 일관된 % 개선 수치 **not found**. | 고정 생산주기와 초기 각 품목 1용기 조건의 사례. 우리 판의 용량 단위·수요 변동과 같지 않음. | https://doi.org/10.1155/2020/2939272 |
| Baller, Hage, Fontaine, Spinler (2020), International Journal of Production Economics 107489 | 9개 공급 정책 사용 시 비교 기준의 96.64%, 4개 정책 99.51%; 유연한 라인측 공간으로 최대 7.54% 비용 절감, 확장안은 수작업 계획 대비 6.88% 절감. | 혼류라인의 공급방식·공간·인원 선택 문제. 실시간 트럭 배차 아님. 출판사 하이라이트 확인. | https://doi.org/10.1016/j.ijpe.2019.09.010 |
| Zou, Pan, Taşgetiren (2021), Applied Soft Computing 106945 | 중국 전자장비 업체 사례 기반 110개 생성 인스턴스, 고객 수 10–50 (10 간격, 크기별 22개 중 2개 조정용). 정량 개선율 **not found**. | 다구획 AGV 비용 최적화, 독립 테스트 인스턴스 구분이 유용. | https://doi.org/10.1016/j.asoc.2020.106945 |
| Müllerklein, Fontaine, Ostermeier (2022), Computers & Industrial Engineering 170, 108288 | 평준화 생산 스케줄 접근 대비 비용 최대 18% 감소. | 자동차 1차 공급업체 사례, 생산순서와 공급정책 동시 선택. 최대치이지 평균이 아님. | https://doi.org/10.1016/j.cie.2022.108288 |
| Sperling, Schulz, Enke, Giebels, Furmans (2023), IEEE Access 11, 94992–95007 | 산업 기반 구성의 이동거리 최소/중앙/최대 2/65/340m; 문헌 구성은 4/56/480m. 72개 구성(산업 30, 문헌 42). | AGV 배치·물류 토폴로지 표본의 거리이지 트럭의 실제 거리/시간값 아님. | https://doi.org/10.1109/ACCESS.2023.3308216 ; https://publikationen.bibliothek.kit.edu/1000161985/151305349 |
| Liang, Zhou, Jiang (2025; 온라인 2024), IJPR 63(3), 882–903 | 이중수준 휴리스틱 목적값 19.28% 개선(Gurobi로 얻은 비교해 대비). 주문량 50–1,000개, 제품 사이클타임 8–15(본문 실험범위, 단위 직접 재확인 not found), 금형 변경 <1800초, 기준 D0 및 D1–D18. | 중국 공조 압축기 제조업체 사례; 여러 유연 흐름라인이 AGV 공유. 생산-공급 순차/통합도 비교하지만 위 19.28%는 알고리즘 비교치. 정확한 순차 대비 통합 개선율은 이번 접근에서 **not found**. | https://doi.org/10.1080/00207543.2024.2363435 |
| Kalinowski, Krenczyk, Jarzyńska (2025), IFAC-PapersOnLine 59(24), 317–321 | 작업장 최소 수 산정 후 AGV 수 최적화. 지연 및 idle 감소 보고; 정확한 수치 **not found**. | 부품 생산 하위시스템-주조립 연결, DES 및 역방향 일정. 직접적인 구조 관련성 높음. 초록 확인. | https://doi.org/10.1016/j.ifacol.2025.11.884 |
| Li, Wu, Wang, Li (2026), Computers & Operations Research 187, 107340 | 즉시 실행(IES) 대비 조기 실행 벌점 89.44% 감소, Gurobi 최적해와 0.01% 이내. | 시간창·용량 타당성을 유지하는 SES 평가; 전체 비용 또는 납기/정지 개선율 아님. 출판사 색인된 서론과 초록 확인, 전체 표 및 seed 자료 **not found**. | https://doi.org/10.1016/j.cor.2025.107340 |
| Schumacher, Weckenborg, Graupner, Spengler (2026), IJPR 64(18), 7684–7710 | 3×3 소형 MMS 74개 최적해 기준 통합 관련비용 2.76% 평균 감소. 순차 비용 100%를 기준으로 자재 공급 항목 38.68%→35.53%, 3.15%p 감소; 직접 공급 추가 전환 평균 8.6%의 자재. | 전술 설계; 4×4에서 MIP 한계, GA 도입. 실험당/방법당 기본 계산 한도 7200초. 실제 차량 간섭은 상세 운영에서 별도 해결. | https://doi.org/10.1080/00207543.2026.2644564 |
| Erdogan, Dang, Mohammadi, Adan (2026 온라인 7월 2일), European Journal of Operational Research (in press) | 평균 makespan 22% 감소(현행 방식 대비). | 배터리 제조 실사례 기반 계산 실험, 제품 AGV와 재료 AMR 구분, 여러 작업 수·라인 수·차량 수 비교. 전체 장부 효과 미확인. | https://doi.org/10.1016/j.ejor.2026.06.038 ; https://research.tue.nl/en/publications/a-matheuristic-for-integrated-scheduling-of-manufacturing-assembl/ |

주의: 2025~2026 논문 일부는 출판사의 웹 색인에 노출된 본문 또는 저자기관 초록에 의존한다. 원문에 접근이 차단된 논문에서는 초록에서 확인되지 않는 세부 수식, 표, 분산, 표본수, 계산 장비를 추정하지 않았다. 위에서 2025 Liang의 사이클타임 수치 8–15는 원문 색인 본문에 있지만 그 문장에 단위가 명시되지 않아 **단위의 직접 재확인 not found**; 우리 판 환산에 쓰지 않는다.

### 4.3 직접 전이 가능한 수치와 직접 전이 불가 수치

| 항목 | 판정 |
|---|---|
| 알고리즘의 목적 함수 감소율 89.44%, 19.28%, 22%, 2.76%, 최대 18% | 서로 다른 분모·목표·문제. 합쳐서 개선 범위를 만들 수 없다. 각 논문 URL은 4.2절. |
| 생산 이용률 44–54%, 물류 이용률 46.8–86.7% | Filz 논문 한 사례의 공급방식별 범위로만 사용. https://doi.org/10.1016/j.procir.2019.03.242 |
| 공장 내부 AGV 거리 2–340m(산업 표본) | 공장 간 운송에는 물리적 전이 불가. https://doi.org/10.1109/ACCESS.2023.3308216 |
| 실제 독일·한국·일본·미국 자동차 공장 간 공급 동기화 정지 비용/지각비 단가와 ETA 분포 | **not found**. 실제 판의 입력·운행 실적에서 산출 필요. |
| 공장 간 트럭 네트워크에서의 단일 보편 slack, buffer 또는 차량 대수 기준 | **not found**. 훈련판에서 보정하고 홀드아웃에서 검증. |
| 30초 틱에서 그대로 적용할 인플랜트 AGV의 서비스 시간·안전 여유 | **not found**. 짧은 구간이 틱보다 짧으면 이벤트 순서 및 올림 편향 점검. |

Ranke & Bauernhansl (2021)의 평가 방법은 10개 요구조건과 1–5점 평가를 비교하고 요구보다 우수한 초과 점수가 다른 실패를 보상하지 않도록 설계되었다. 전문 논의 기반의 적합성 평가이며 정시 공급 실측률이 아니다. 접근한 저자본의 표·본문 수치에 해석상 불일치가 있어 개별 전략의 정확한 백분율 순위는 이 보고서에서 채택하지 않는다. https://publica-rest.fraunhofer.de/server/api/core/bitstreams/02a9817b-0f26-4b75-9ae3-0b80809e772a/content .

## 5. (d) 공개 데이터·벤치마크·오픈소스

| 자료 | 접근 및 이용 조건 | 재현 범위/누락 | 원 URL |
|---|---|---|---|
| Sperling et al. (2023), Classified AGV Material Flow and Layout Data Set | 논문 원문 공개 CC BY 4.0. 연구는 72개 CSV 구성, 거리/운송/빈 이동 행렬, 작업·정차 지점 목록을 설명. 실제 CSV 아카이브의 개별 다운로드 링크와 데이터 자체의 별도 재배포 라이선스는 **not found**. DOI 페이지의 부록 확인 필요. | 토폴로지·이동 수요 벤치마크에 적합. 작지별 BOM, 시간별 입고, 개별 이벤트 장부는 **not found**. | https://doi.org/10.1109/ACCESS.2023.3308216 ; https://publikationen.bibliothek.kit.edu/en/1000161985 ; https://publikationen.bibliothek.kit.edu/1000161985/151305349 |
| Liang et al. (2025) | 공개 논문; 출판사 페이지 Data availability에서 본문 및 보충파일에 자료 존재, supplemental Word 파일 표시. 해당 파일 바이트 및 별도 데이터 라이선스는 미검증. | D0–D18 등 소형/대형 비교 재구성 후보. 우리 판의 장부는 추가 필요. | https://doi.org/10.1080/00207543.2024.2363435 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2024.2363435 |
| Schumacher et al. (2026) | 논문 CC BY 4.0; 연구 데이터는 저자 요청 시 제공한다고 명시. 바로 다운로드하는 원시 인스턴스·코드 **not found**. | 전술 공급계획의 재현 후보; 실시간 교통 이벤트 없음. | https://doi.org/10.1080/00207543.2026.2644564 |
| Erdogan et al. (2026) | 출판사 하이라이트에서 실사례 데이터 제공 명시; 별도 다운로드 URL, 재배포 라이선스, 코드 **not found**. | 제조 조립/제품 운송/재료 공급 통합 일정. | https://doi.org/10.1016/j.ejor.2026.06.038 |
| Filz et al. (2019) | 저자기관 PDF CC BY-NC-ND 3.0. AnyLogic 모델/Excel 입력의 공개 배포본 및 라이선스 **not found**. | 보고된 비교표/시스템 구조 확인 가능, 정확한 완전 실행 재현 불가. | https://ris.utwente.nl/ws/portalfiles/portal/189570523/10.1016_j.procir.2019.03.242.pdf ; https://doi.org/10.1016/j.procir.2019.03.242 |
| Li et al. (2026) / Zou et al. (2021) | 논문은 벤치마크 사용 또는 생성 설명. 저자 공개 원 인스턴스/전체 SES/IG 구현 및 라이선스 **not found**. | 표준 비교해를 얻기 위한 후속 확보 대상. | https://doi.org/10.1016/j.cor.2025.107340 ; https://doi.org/10.1016/j.asoc.2020.106945 |
| TU/e Job Shop Scheduling Benchmark, Reijnen, Smit, Zhang, Wu, Bukhsh, Zhang (2026), Annals of Mathematics and Artificial Intelligence | 공개 GitHub 코드/데이터, 저장소 LICENSE 파일 존재; 구체적 라이선스 본문은 이번 조사에서 **not found**. 배포 전 확인. | JSP, FJSP, 조립 선행 및 온라인 도착 변형, MILP/CP-SAT/dispatch/GA/DRL. 우리 물류와 BOM 수량·차량 제약을 추가해야 함. | https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; https://doi.org/10.1007/s10472-026-10007-3 |
| Lei-Kun/FJSP-benchmarks | 공개 저장소 MIT 표시; 원 데이터별 제3자 조건은 별도 확인. 관련 논문 Lei et al. (2022), Expert Systems with Applications 205, 117796. | 기계 배정/선행·스케줄러의 기본 동작 검증; 물류는 별개. | https://github.com/Lei-Kun/FJSP-benchmarks ; https://doi.org/10.1016/j.eswa.2022.117796 |
| N-Wouda/ALNS | MIT 소프트웨어, 논문 CC BY 4.0. Python 일반 ALNS 구현. | 우리 문제의 초기해, destroy/repair, 장부 목적은 직접 구현해야 함. | https://github.com/N-Wouda/ALNS ; https://doi.org/10.21105/joss.05028 |
| Google OR-Tools | Apache 2.0 코드, 공식 픽업·배송 예제 공개. | 픽업-배송의 동일 차량·선행관계 등 소형 검증용. 공장 재고 AND 조건은 직접 작성. | https://github.com/google/or-tools/blob/stable/LICENSE ; https://developers.google.com/optimization/routing/pickup_delivery |

권고하는 데이터 3층: (1) 작은 합성 완전탐색 케이스로 재고·결정 동작 정확성, (2) 공개 FJSP/AGV 자료로 하위 스케줄링·토폴로지 스트레스 시험, (3) 실제 우리 판의 고정 입력으로 정책 성능 검증. 외부 벤치마크의 거리와 주문 수치를 합성 테스트의 입력으로 변환할 경우 '원 데이터'와 '우리 확장 데이터'를 파일 및 메타데이터에서 구분한다. 우리 5개 지역 판에 대응하는 공개 산업 원본 이벤트 로그는 **not found**.

## 6. (e) 우리 판의 재현 실험 및 반증 조건

아래는 실험을 실제 수행한 결과가 아니라 재현 가능한 사전등록 설계 제안이다. 사용자가 준 동일 시드 짝 비교, 유한 판 길이, 정지/지각 장부를 그대로 활용한다. 문헌은 설계 동기를 제공하며 제안한 설정값 자체를 검증한 출처는 아니다.

### 6.1 후보군과 기준판

| 팔 | 정책 | 검증 목적 |
|---|---|---|
| B0 (기준판) | 현재 배포된 tour bundle + replenishment 순위, 실제 사용 중인 빈 복귀/머무름 모드 고정 | 현행 대비 총 효과 |
| B1 | B0와 동일, 계측만 추가 | instrumentation이 동작을 바꾸지 않는지 |
| B2 | 기존 후보·차량·타당성 검사 유지, 부품별 최소 slack/예상 부족시각 순위 | 단일 시각 휴리스틱의 값 |
| B3 | B2와 동일, AND-join 배치 부족품 집합을 묶어 가능한 운행 후보 생성 | 보완 부품 결합의 증분 효과 |
| B4 | B3 후보를 축약 분기 장부의 실행/보류 차이로 순위화(미확정 계획 재평가) | 실질 장부를 반영하는 순위 개선 효과 |
| B5 (후속) | B4와 동일, 고정 계산 예산 내 ALNS 조합/시간 조정 | 더 큰 탐색의 추가 가치 |
| O (소형 오라클) | 완전탐색 또는 MILP/CP-SAT, 결정 시점에 공개된 정보만으로 가능한 후보 최적화 | 제약 위반/순위 및 최적성 간극 진단 |
| O+ (별도) | 참 미래를 아는 완전정보 오라클 | 정보 가치의 낙관 상한선. 운영 후보와 공정한 경쟁으로 간주하지 않음. |

기존 판의 baseline이 강제 빈 복귀인지 머무름인지 확인할 코드는 이번 연구에서 열지 않았다. 두 모드를 임의 변경하지 않고 배포된 설정을 manifest에 기입한다. B2~B4에서는 차량 대수 및 비용을 같게 하고 B3부터 새로운 후보 조합 생성만 허용한다. B4의 비교에는 B3 후보 생성과 B4 순위만 바뀌는 고정 후보 실험도 수행한다. B5는 B4가 합격한 뒤 시행해 알고리즘 복잡도 증가를 정당화한다. 관련 모델 근거: https://doi.org/10.1016/j.cor.2025.107340 ; https://doi.org/10.1080/00207543.2024.2363435 ; https://doi.org/10.1016/j.ifacol.2025.11.884 .

### 6.2 단위 실험: 작은 반례의 정답지

값들은 문헌 수치가 아닌 합성 예제 정의다.

| 케이스 | 설정 | 기대 동작 및 실패 조건 |
|---|---|---|
| U1 AND-join | 조립 1개에 A,B 각 1개, 초기 0개. A 단독 도착 틱 2, B 단독 틱 3. 배치 필요 틱 2. | 틱 2에는 착수 불가, 두 재고가 모두 존재하는 틱 3 이후 가능. 단독 공급만으로 착수하면 실패. |
| U2 수량 경쟁 | 재고 A=1, 동일 시점 두 배치에 각 A=1 필요 | 두 배치를 동시에 ready/실행 가능한 것으로 예약하면 실패. 수지에서 한 개만 소비 허용. |
| U3 상류 연결 | 공급자 원자재 → 상류 부품 생산 2틱 → 운송 3틱 → 조립. | 하류에 운송/생산 완료 전에 재고를 선반영하거나, 같은 정지 절감액을 중복 가산하면 실패. |
| U4 종료 지각 | 두 정책, 동일 $H=10,d=5,q=2,k=1$. P는 $C=9$, Q는 종료 시 미완료. | 기존 지각비 P=8, Q=0; 누적 지각 P=8, Q=10. 미완료를 정시로 세거나 누적 지각이 0이면 실패. |
| U5 도크/운전자 | 동일 시점 동일 도크의 용량을 초과하는 두 운행 또는 허용 운전시간을 초과하는 계획 | 후보 거부/대기 및 독립 합법성 검사. |
| U6 보완 조합 | A만 도착하면 이후 부족 B 때문에 정지 동일, B만 도착해도 동일. 두 건은 배치 착수. | 축약/실제 분기 모두에서 결합 후보의 정지 절감이 나타나는지 검사. |
| U7 관측 누출 | 시점 t 이전 상태와 공개 예측 동일, t 이후 숨긴 미래 실현값만 바꿈 | 같은 정책 난수와 결정 상태에서 동일 행동. 다르면 정보 누출. |
| U8 no-op | 기존 정책과 같은 시드/입력, 추가 계측 활성화 | 행동·이벤트·장부 해시가 일치. 불일치하면 성능 실험 보류. |
| U9 마지막 틱 및 동시에 입고 | 동일 틱에 입고·배치시작·작지완료 발생 | 엔진의 사전 정의 이벤트 순서에 일치; 한 틱 중복 정지/지각 부과 금지. |

U1·U3·U6은 생산-자재-이동 결합 구조와 관련된 설계 검증이다. 외부 근거: https://doi.org/10.1016/j.ejor.2026.06.038 ; https://doi.org/10.1080/00207543.2024.2363435 . U4의 정답은 사용자 제공 장부의 산술 결과다.

### 6.3 판과 시드의 사전 분리

제안하는 기본 분할(기존 공식 판정 계약이 있다면 우선 적용): 개발/튜닝은 EU-LEIPZIG 판의 고정된 기존 설정 및 별도 공개 훈련 시드 1001–1015, 사전 검증은 동일 판의 독립 시드 2001–2015. 최종 홀드아웃은 SKODA Mlada Boleslav 모델 판을 사용하고 시드 3001–3030을 새로 지정한다. 위 정수는 제안한 재현용 ID이지 현재 레포에서 실제로 사용 가능함을 확인한 값은 아니다. 기존 seed API에 맞게 충돌하지 않는 ID로 고정해야 한다. Leipzig 설정 및 Škoda 판이 없거나 이미 튜닝에 사용됐다면, 그 사실을 공개하고 가장 가까운 미사용 판(Mikawa, Asan, Spartanburg 중 하나)을 **결과를 열기 전에** 확정한다.

홀드아웃은 개발자가 이미 알고 있는 판의 과거 결과와 완전히 독립적이라고 단정할 수 없으므로 '이번 정책의 튜닝에 사용하지 않은 판 설정+새 시드'를 최소 조건으로 한다. 필요 시 나머지 판은 사전 등록한 별도 강건성 검증으로 남겨둔다. 각 판은 원래 설정의 수요·도로·작지·비용·운전자 제약·도크를 그대로 유지한다. 비교 길이는 동일 판 내 동일 H, Leipzig 예시 H=24,780틱. 새 수요를 끝까지 처리하도록 drain하면 원 실험의 시간 지평을 바꾸므로 별도 보조 실험으로만 둔다.

예측/재계획 지평은 물류 이동·상류 생산-하류 도달 시간 분포를 훈련판에서 추정해 선정한다. 한 가지 민감도 설계(제안): 120, 480, 1440틱(1h, 4h, 12h)을 후보로 하고, 장거리 경로의 영향이 대부분 누락되면 상류-하류 누적 리드타임의 공개 예측 분위수까지 확장한다. 이 1/4/12시간은 시험 격자이지 문헌 권고값이 아니다. 결정 간격은 현재 배차 이벤트를 그대로 쓰며, 후보 수 및 계산 예산은 B2~B5에서 공정하게 고정한다. 정책별 튜닝 예산과 타임아웃 횟수도 공개한다.

### 6.4 실행 기록 및 의사코드

다음 manifest와 결과 파일은 우리 엔진에 구현할 때의 제안이며 이번 커밋에서는 보고서 외 파일을 생성하지 않는다.

~~~yaml
experiment: Q137-sync
engine_commit: REQUIRED
board_hash: REQUIRED
policy_config_hash: REQUIRED
ledger_version: REQUIRED
tick_seconds: 30
horizon_ticks: BOARD_DEFAULT
baseline_policy: DEPLOYED_AND_FROZEN
candidate_policy: B2_B3_B4
rng_version: REQUIRED
event_order_version: REQUIRED
train_seed_ids: [1001..1015]
validation_seed_ids: [2001..2015]
heldout_seed_ids: [3001..3030]
heldout_board: SKODA
decision_time_budget_ms: FREEZE_BEFORE_TEST
candidate_generation_budget: FREEZE_BEFORE_TEST
primary_cost: corrected
secondary_cost: original
~~~

~~~text
for each board and seed in sealed_manifest:
    initialize identical exogenous input schedule and starting state
    for arm in [B0,B1,B2,B3,B4]:
        restore initial state; reset policy RNG
        while t < H:
            observe only information available at t
            if dispatch decision is due:
                freeze relevant batch need times and reservation snapshot
                generate feasible candidate tours with unchanged legal validator
                compute per-part need time, ETA, slack, AND-ready time
                if arm permits bundles: group compatible shortage requests
                if arm uses branching:
                    use forecast scenarios only, shared across candidate branches
                    compare execute vs feasible baseline/hold over L
                    check shortlist and terminal open-work diagnostics
                choose best feasible action within time budget
                on timeout use frozen baseline fallback and log
            advance engine using agreed event order
            log decisions, arrivals, quantity allocations, starts, closures, shortages
        compute original and accrued tardiness ledgers, total cost, OTIF
        export all due orders including unfinished and all legal violations
    compare paired arm outcomes within board and seed
~~~

난수 스트림 분리 (제안): 수요·공급·운송 방해·설비 이벤트는 객체 ID 및 이벤트 의미에 매핑한 외생 난수로 봉인한다. 정책 탐색용 RNG는 별도 스트림이다. 같은 숫자 seed만 사용하고 호출 순서에 의존하면 분기 시 서로 다른 외생 사건이 대응할 수 있다. 가능한 사건의 동일 인덱스 매핑과 공통 입력 로그를 보관하여 짝 비교 의미를 확보한다. 기준 근거: NIST/SEMATECH Engineering Statistics Handbook 7.3.1.1, https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; Arizona State University Todd Pavlic의 simulation output analysis 자료 https://tpavlic.github.io/asu-simulating-stochastic-systems/output_analysis/output_analyzer/output_analyzer.html .

결정 로그 최소 필드: board_id, seed, tick, policy, candidate_id, vehicle_id, route, part_id, quantity, batch_id 또는 수량배분 ID, need_tick, ETA, slack, feasibility_reason, predicted_delta_stop/late/other, chosen_action, runtime, fallback, actual_arrival, actual_start, actual_close, blocked_reason. 시뮬레이션 시점 이후 정보를 결정 당시 로그로 소급 덮어쓰지 않는다. 배분 규칙과 장부 버전 해시도 저장한다.

### 6.5 짝 통계 및 판정 계약

각 독립 seed 짝 s에 대하여 (B0 대비 후보 P)

$$
d_s^C=100\frac{J_s^{P}-J_s^{B0}}{J_s^{B0}},\qquad
d_s^O=OTIF_s^{P}-OTIF_s^{B0}.
$$

$J_s$는 누적 지각 보정 총비용(주지표), 기존 총비용은 병기한다. $J^{B0}=0$이면 비율은 NA 및 절대 차이를 보고하고 그 짝을 조용히 제외하지 않는다. $OTIF$는 %로 표기하며 차이의 단위는 %p. 아래를 판별로 계산한다.

$$
\bar d=\frac1n\sum_s d_s,\quad
s_d^2=\frac{\sum_s(d_s-\bar d)^2}{n-1},\quad
CI_{95\%}=\bar d\pm t_{0.975,n-1}\frac{s_d}{\sqrt n}.
$$

NIST 7.3.1.1의 짝 차이 및 t 통계에 기반한다. https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm . 신뢰구간은 독립적인 seed 짝 및 적절한 차이 분포 조건에서 해석한다. 치우침/이상치가 심하면 짝 단위 부트스트랩 또는 짝 분포를 보조 보고하며, 사후 유리한 검정으로 바꾸지 않는다. 틱 수나 주문 수를 독립 표본 수로 부풀리지 않는다. 여러 후보를 같은 홀드아웃에서 반복 선택하지 않고 훈련·검증 단계에서 최종 후보 하나를 봉인한다. 이차 KPI는 탐색적이라 표시하거나 동시 추론이면 사전 다중비교 규칙을 명시한다.

제안하는 엄격한 신규 정책 채택 판정(기존 판정 계약의 비용/정시율 마진이 존재하면 그 계약을 결과 열기 전에 적용):

| 항목 | 제안 합격 조건 |
|---|---|
| 총비용(보정 장부) | 홀드아웃 짝 상대차의 95% CI 상한 < 0% (비용 우월성) |
| 정시율 | 95% CI 하한 ≥ 0%p (정시율 비열화가 아닌 엄격 무악화 판정; 필요시 사전 계약된 비열등 마진으로 교체) |
| 제약 | 신규 법 위반·음수 재고·불가능 도크/차량 할당 0건, 신규 blocked work order 0건(공통 외생 작지 ID별 비교) |
| 종료 편향 | 기존/보정 장부 순위, 종료 미완료/지각 수량, 기존/보정 비용 차이 보고. 미완료를 늘려서만 얻은 절감은 거부. |
| 메커니즘 | U1–U9 모두 통과. B4 vs B3에서 후보 조합과 축약 점수의 개별 증분을 확인. |
| 실행성 | 실제 의사결정 시간 예산 내 실행 가능, 예산 초과시 합법적 fallback. 타임아웃률·p50/p95/p99를 보고. 허용 예산은 사전 고정. |

위 조건의 0%/0%p는 본 연구자가 정한 보수적 제안이며 외부 산업 표준이 아니다. 이미 사용자 승인 판정 계약의 허용 비용 차이 $\delta_C$와 허용 정시율 손실 $\delta_O$가 있다면 각각 상한 $\le\delta_C$, 하한 $\ge-\delta_O$로 대체하되 결과 확인 후 수정하지 않는다. $d_s$의 평균은 짝별 상대차 평균이며 총비용 합의 비율과 같지 않을 수 있으므로 둘을 별도 보고한다.

### 6.6 무엇이 이 방법을 무효화하는가

1. **구현 자체 반증:** U1–U9 실패, 비예견성 위반, 중복 예약, 음수 재고, 법적 제약 위반이면 알고리즘 성과에 관계없이 무효.
2. **축약 모델 반증:** 봉인된 결정 스냅숏에서 축약 장부가 실제 장기 분기 장부와 체계적으로 반대 순위를 보이거나, 더 좋은 후보가 충분히 생성됐는데 계속 틀린 후보를 선택한다면 축약 점수 가설을 기각한다. 동점 허용 오차 및 최소 순위 일치율은 훈련판에서 수치 계약으로 사전 확정한다; 외부 합격률 기준 **not found**.
3. **경제적 반증:** 홀드아웃 총비용의 95% CI 하한이 0보다 크거나 정시율 차이 CI 상한이 사전 하한보다 낮으면 해당 성능 가설의 반대 방향에 대한 근거가 된다. 합격 기준을 넘지 못하되 CI가 넓어 0을 포함하는 경우는 '미입증/판정보류'로 분류하며 실패 증명과 구별한다.
4. **전이 반증:** Leipzig 훈련 성공에도 다른 판에서 합격 계약을 충족하지 못하면 그 다른 판으로의 일반화는 미입증이다. 원래 논문의 타당성을 부정하는 것은 아니다.
5. **장부 반증:** 종료 미완료량을 늘리거나 비용을 다음 구간으로 미루는 전략에서만 기존 장부가 개선되고 보정 후 개선이 사라지면 기존 점수에 의한 채택 근거를 무효화한다.
6. **계산 반증:** 탐색이 고정 예산을 반복적으로 넘겨 fallback만 사용하거나 동기화 조합의 가치가 단순 B2에 비해 검증되지 않으면 B4/B5 확대의 실용적 근거가 없다.

### 6.7 예상 결과 해석과 후속 구현

가설 H1: 자재 준비율 상승 및 자재 정지 감소가 나타날 수 있다. H2: 조기 공급 지연 및 재고 비용 감소가 나타날 수 있다. H3: 상류 공급의 잠재 가치를 하류 장부를 통해 찾아낼 수 있다. 반면 도크 대기나 차량 자체비용 상승 때문에 총비용은 증가할 수 있다. 이는 **가설**이며 이번 채팅에서 시뮬레이터를 실행하지 않았으므로 숫자 개선 예측은 **not found**. 과거 연구의 생산-공급 통합 및 서로 다른 서비스 지표 결과는 방향성의 동기일 뿐이다. https://doi.org/10.1016/j.procir.2019.03.242 ; https://doi.org/10.1080/00207543.2024.2363435 ; https://doi.org/10.1016/j.cor.2025.107340 .

실행 순서는 계측 B1 → 합성 U1~U9 → 기존 후보 재순위 B2 → 조합 B3 → 축약 평가 B4 → 홀드아웃 → 조건부 B5. 상류와 하류를 아우르는 운송 결정의 가치 정의를 우선 검증하고, 정책 선택 후에 차량 대수 최적화나 생산 계획 변경을 별도 요인 실험으로 시행한다. 그렇게 해야 기존 판의 dispatch, fleet, route, 생산 계획 중 어느 결정이 성능 차이를 만들었는지 식별할 수 있다.

## 7. 문헌별 접근 상태 및 근거 한계

| 문헌 | 확인 수준 및 서지 |
|---|---|
| Filz, Gerberding, Herrmann, Thiede (2019) | 저자기관 공개 PDF 본문/표를 확인. Procedia CIRP 81:1004–1009. https://doi.org/10.1016/j.procir.2019.03.242 ; https://ris.utwente.nl/ws/portalfiles/portal/189570523/10.1016_j.procir.2019.03.242.pdf |
| Ranke, Bauernhansl (2021) | Fraunhofer 공개 저자본 본문, 평가 방법, 표 및 결론 확인. Springer Vieweg 편저 수록. https://doi.org/10.1007/978-3-662-62962-8_10 ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/02a9817b-0f26-4b75-9ae3-0b80809e772a/content |
| Peng, Zeng, Han, Xia (2020) | 출판사 색인 본문 §5·§6 일부 및 결과 확인; 직접 열기 403. Discrete Dynamics in Nature and Society 2939272. https://doi.org/10.1155/2020/2939272 ; https://onlinelibrary.wiley.com/doi/10.1155/2020/2939272 |
| Schmidtke, Rettmann, Behrendt (2021) | HICSS-54 공식 학회 기록 확인. 자동차 참조 시나리오의 분산 공급·동적 경로 모델; 구체 수치 **not found**. https://aisel.aisnet.org/hicss-54/da/manufacturing_and_logistics/4/ |
| Zou, Pan, Taşgetiren (2021) | 출판사 색인 초록/실험설정 확인. Applied Soft Computing 106945. https://doi.org/10.1016/j.asoc.2020.106945 |
| Zou, Pan, Wang (2021) | 출판사 초록 확인. Knowledge-Based Systems 218:106881. https://doi.org/10.1016/j.knosys.2021.106881 |
| Zou, Pan, Wang, Miao, Peng (2022) | 출판사 초록 확인. Knowledge-Based Systems 108334. https://doi.org/10.1016/j.knosys.2022.108334 |
| Baller, Hage, Fontaine, Spinler (2020) | 출판사 초록/하이라이트 확인. IJPE 107489. https://doi.org/10.1016/j.ijpe.2019.09.010 |
| Müllerklein, Fontaine, Ostermeier (2022) | 출판사 초록/하이라이트 확인. Computers & Industrial Engineering 170:108288. https://doi.org/10.1016/j.cie.2022.108288 |
| Xia, Zhang, Gao, Yang, Peng (2023) | 출판사 색인 초록 확인, 직접 열기 429. Sustainability 15(19):14567. https://doi.org/10.3390/su151914567 |
| Sperling, Schulz, Enke, Giebels, Furmans (2023) | KIT 원문 PDF의 데이터 구성 및 분석 절 확인. IEEE Access 11:94992–95007. https://doi.org/10.1109/ACCESS.2023.3308216 ; https://publikationen.bibliothek.kit.edu/1000161985/151305349 |
| Liang, Zhou, Jiang (2025) | 출판사 색인 본문, 실험설정, 결론, 보충자료 설명 확인. IJPR 63(3):882–903. https://doi.org/10.1080/00207543.2024.2363435 |
| Kalinowski, Krenczyk, Jarzyńska (2025) | 출판사 초록·저자기관 기록 확인, 직접 본문 403. IFAC-PapersOnLine 59(24):317–321. https://doi.org/10.1016/j.ifacol.2025.11.884 |
| Li, Wu, Wang, Li (2026) | 출판사 색인 서론·초록·기여 및 숫자 확인, 전체 본문 직접 접근 403. Computers & Operations Research 187:107340. https://doi.org/10.1016/j.cor.2025.107340 ; https://www.sciencedirect.com/science/article/pii/S0305054825003697 |
| Schumacher, Weckenborg, Graupner, Spengler (2026) | 출판사 색인 본문 실험·결론 확인, 직접 본문 403. IJPR 64(18):7684–7710. https://doi.org/10.1080/00207543.2026.2644564 |
| Erdogan, Dang, Mohammadi, Adan (2026) | 출판사 초록 및 TU/e 공식 연구기록 열람. EJOR in press, 온라인 2026-07-02. https://doi.org/10.1016/j.ejor.2026.06.038 ; https://research.tue.nl/en/publications/a-matheuristic-for-integrated-scheduling-of-manufacturing-assembl/ |
| Røpke, Pisinger (2006, 방법 기원) | DTU 연구기록 및 출판사 초록 확인. Transportation Science 40(4):455–472. https://doi.org/10.1287/trsc.1050.0135 |
| Wouda, Lan (2023) | JOSS 논문 기록과 공개 저장소 확인. JOSS 8(81):5028. https://doi.org/10.21105/joss.05028 ; https://github.com/N-Wouda/ALNS |

한계: 원문 PDF의 시각적 페이지 확인을 시도했으나 웹 도구의 캐시 오류로 화면 캡처를 얻지 못한 파일이 있다. 숫자는 텍스트에서 직접 읽을 수 있는 표 및 본문에 한정했다. 일부 출판사 페이지의 접근 차단으로 전 논문의 전문 및 원시 실험 로그를 확인할 수 없었으며, 공개 라이선스가 논문 자체에만 적용되는 경우 데이터 재배포를 허용한다고 가정하지 않았다. 원 논문이 제시한 모델과 본 보고서가 도출한 수식을 분리했다. 실험 시드, 홀드아웃 판, 계산 한도 후보, 판정의 엄격한 마진은 별도 제안으로 선택한 것이며 기존 레포의 실제 코드·설정·실행 결과를 확인하지 않았다. 본 조사 범위에서는 해당 자동차 공장들의 독립 공개 검증 자료와 통일된 공급 동기화 KPI 합격 한계는 **not found**.

## 8. 최종 권고 → 근거 URL

| 우리 판에 대한 권고 | 직접 또는 방법론 근거 |
|---|---|
| 부품별 점수 대신 배치 전체 필요 부품 준비 및 상류-하류 생산 선행을 계측 | https://doi.org/10.1016/j.procir.2019.03.242 ; https://doi.org/10.1016/j.ejor.2026.06.038 |
| 납기에서 필요시각을 역산하고 ETA/slack을 현재 관측 정보로 갱신 | https://doi.org/10.1016/j.ifacol.2025.11.884 ; https://doi.org/10.1016/j.cor.2025.107340 |
| 주기 공급과 JIT/조합 공급을 대조하고 조기 공급 비용 및 실제 생산 정지를 분리 | https://doi.org/10.1155/2020/2939272 ; https://doi.org/10.1016/j.procir.2019.03.242 |
| 작은 통합 MILP/완전탐색으로 정답지 확보 후 축약 장부, 조건부 ALNS | https://doi.org/10.1080/00207543.2024.2363435 ; https://doi.org/10.1287/trsc.1050.0135 ; https://doi.org/10.21105/joss.05028 |
| 실행/보류 분기의 경제 가치를 비교하되 미완료 누적 지각 및 종료 잔여를 병기 | 사용자 장부 정의의 대수적 귀결(외부 직접 검증 **not found**); 생산-공급 결합의 배경 https://doi.org/10.1016/j.ejor.2026.06.038 |
| 별도 공개 토폴로지·스케줄러 검증 및 미사용 판/시드의 짝 통계 | https://doi.org/10.1109/ACCESS.2023.3308216 ; https://doi.org/10.1007/s10472-026-10007-3 ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm |
