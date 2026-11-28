---
id: X021-webgpt
question_id: X021
domain: dispatch-loading
source: webgpt
title: 과부하에서의 수락 약속과 납기 여유
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #21 — 이미 지킬 수 없는 약속과 구할 수 있는 작지를 구분하되 미납을 숨겨 정시율을 올리는 편법을 막아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X021 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X021 연구 보고서 — 과부하 물류에서 여유시간 기반 온라인 수락·약정과 구제 가능한 작지의 분리

조사일: 2026-11-28. 범위: 온라인 처리량 최대화, 납기 약정, 비선점 운송, 다단계 생산·운송, 과부하 반례와 고정 장부 검증.

## 0. 결론 및 판정

**조건부 채택 권고: 내부 운송에 한해 '현재 납기 충족 가능성 판정 → 정시 후보군 선택 → 검증된 자원 예약을 수반하는 약정 → 유보 물량 재평가·후행 운송'을 도입할 가치가 있다. 외부 작지(작업 지시), 수량, 원래 납기, 법규, 원 장부는 그대로 둔다. 단순 음수 slack 제거 또는 EDF 대체만으로는 불충분하다.**

문헌상 보장과 TAKT에 대한 설계 제안은 구별한다.

- [확립] 양의 상대 여유시간을 가진 선점 가능 작업의 비가중 처리량 문제에는 실행 시작 시점 약정에도 경쟁비가 성립한다. 즉시 약정은 비가중 문제에서도 무제한 경쟁비라는 불가능성이 있다. 근거: Chen et al. (2020) https://link.springer.com/article/10.1007/s10107-020-01469-2 ; Eberle et al. (2020) https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 .
- [확립] 위 명제의 목적은 정시 작업 수이다. 운송비, 생산정지, 개별 작지의 수량 가중 지각비의 합과는 다른 목적이다. 같은 약정이라도 임의 가중치 또는 처리시간 가중치의 결과는 다르다. 근거: 위 두 논문 및 Schwiegelshohn & Schwiegelshohn (2019) https://arxiv.org/abs/1904.06150 .
- [설계 가설] 비선점 운송에서 slack은 불가능 후보를 빠르게 찾는 필터 및 재계획 우선순위이지 자원 충돌 없는 실행을 증명하는 인증서가 아니다. 구제 가능한 정시 집합은 실제 트랙터·트레일러·화물·도크·재고·휴식 제약을 만족하는 계획으로 증명해야 한다. 참고: Drexl (2021) https://link.springer.com/article/10.1007/s10100-020-00690-w ; OR-Tools https://developers.google.com/optimization/routing/pickup_delivery .
- [실험 결과: 본 보고서에서 작성한 소형 모형에 한함] 세 과부하 사례를 전 순열 탐색하여 최대 정시 작지 수를 각각 3/4, 2/3, 2/3으로 검산했다. EDF의 실패, 긴급 작지 유기의 위험, 미종결 지각비 누락을 구분할 수 있다. 상세 입력·결과·재현 코드: §7–8. 실제 TAKT 판의 개선 효과는 아직 검증되지 않았다.
- [not found] 제시된 제조 물류 판 전체(다품목 BOM, 다단계 운송, 트랙터·트레일러 독립, 도크, 운전자 휴식, 원 장부)에서 동일 제약 아래 유효한 보편적 경쟁비, 실제 OEM의 약정 slack 임계치, X021 대상 코드에 바로 적용 가능한 검증된 정책 및 동일 판의 실행 결과.

권고 단계는 **계측/소형 정답지 검증 먼저, 배차 그림자 평가 다음, 기존 판정 계약을 적용한 짝 실험 마지막**이다. 목표를 달성하지 못하면 정책을 채택하지 않는다.

## 1. 조사 범위, 원자료 및 가정

### 1.1 프로젝트 경계

프로젝트 제공 문서 00-PROJECT-BRIEF.md (2026-11-28, 내부 잠정 요약; 공개 URL: not found)에 따르면, Leipzig 기준판은 30초/틱, 24,780틱 = 8.604166…일이며, 허브·상류 부품 공장·조립 공장·트럭으로 구성된다. 작지에는 release tick, 수량, due tick이 있으며 필요한 전 부품이 있어야 배치가 시작된다. 평가에는 정지 비용, 종결 시 지각 비용, 차량·재고·통행 등의 비용이 포함된다. 이 숫자는 프로젝트 입력이지 출판 문헌의 실측값이 아니다.

본 연구에서는 논문에서 '거절'한 작업을 그대로 없애는 행위를 금한다. 정시 예약 후보에서 제외된 내부 운송은 별도의 미약정/유보 상태로 남겨야 하고, 그 운송이 영향을 주는 외부 작지는 기존 공급·생산·비용 규칙을 그대로 따르게 한다. 실험자가 임의로 외부 수요를 취소하거나 납기를 수정하지 않는다.

### 1.2 검색·검증 방법과 자료 한계

딥리서치를 사용하지 않았다. 제공된 DOI 3건의 출판사 페이지, Chen et al. 전문 HTML의 정리·증명, ESA 2020 출판사 페이지와 Bremen 대학 공개 저자 PDF의 정리·알고리즘 본문, 후속 연구와 저자 공개 자료, 공식 코드 및 벤치마크 문서를 직접 검색·열람했다. 추가 키워드: online throughput maximization, commitment upon admission/arrival, delta commitment, non-preemptive load maximization, overloaded EDF, Moore-Hodgson, dynamic pickup and delivery, trailer insertion, ICAPS DPDP.

SIAM D-over 저널 원문은 구독 제한으로 전문 열람하지 못했다. 출판사 초록, 저자 Koren의 NYU 1993 학위논문 목록 및 별도 공개 텍스트, 선행 1992 논문을 대조했다. D-over의 최종 출판본 전체 수식·의사코드 독립 확인: not found. ESA 저자 PDF 텍스트는 열렸으나 페이지 스크린샷은 cache miss였다. 따라서 표·그림의 시각적 원본 검증에는 제약이 있다. 검색 범위 안에서 못 찾은 것은 부존재를 의미하지 않는다. 이 보고서의 소형 실험은 독립적인 계산 모형이며 실제 게임 엔진을 실행한 것이 아니다.

### 1.3 근거 등급

| 표시 | 해석 |
|---|---|
| 확립 | 명시한 수학적 모델과 조건에서 논문 정리 또는 공식 자료로 확인 |
| 일반적 모델링/구현 관행 | 공개 벤치마크·공식 구현에서 확인되는 방법; 모든 OEM의 실제 관행이라는 뜻은 아님 |
| 논쟁/한계 | 전제·목적·데이터가 다른 결과 또는 공개 비판이 있는 결과 |
| 제안/자체 도출 | 여기서 만든 알고리즘, 수식, 반례 또는 실험; 인용 논문에서 TAKT에 대해 실증한 것이 아님 |
| not found | 요청 범위의 독립적 근거, 원문 또는 수치 미확보 |

## 2. 용어 및 수학적 경계

### 2.1 단일 서버 논문의 기호

작업 j는 도착 전에는 알려지지 않는다. r_j는 release time(실행 가능해지고 온라인 알고리즘에 공개되는 시점), d_j는 deadline, p_j는 처리시간이다. C_j는 완료시각, U_j=1[C_j>d_j]는 지각 여부(미완료 C_j=∞), w_j≥0은 작업 가치이다. 시간은 동일 단위(틱 또는 초), w_j는 무차원 가중치 또는 선언된 가치 단위이다.

$$
\ell_j=d_j-r_j-p_j,\qquad
s_j(t)=d_j-t-p_j^{rem}(t),\qquad
\varepsilon_j=\frac{d_j-r_j-p_j}{p_j}\quad(p_j>0).
$$

최초 실행 이전에는 p_j^{rem}(t)=p_j이다. 상대 여유시간 조건은 모든 대상 작업에 대해

$$
d_j-r_j\ge (1+\varepsilon)p_j,\qquad\varepsilon>0.
$$

여기서 \varepsilon은 무차원 하한이다. slack은 시간, slack ratio는 무차원이며 서로 바꿔 쓰지 않는다. 논문의 처리량은 \sum_j(1-U_j), 가중 처리량은 \sum_j w_j(1-U_j)이다. 유휴·정지·지각의 비용 합이 아니다. 출처: Chen, Eberle, Megow, Schewior, Stein, 2020, Mathematical Programming 183:215–247, §1, §6, https://link.springer.com/article/10.1007/s10107-020-01469-2 ; Eberle, Megow, Schewior, 2020, ESA 2020, Article 41, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 .

### 2.2 TAKT에 필요한 외부·내부 객체 분리 [제안]

| 객체 | 불변/가변 정보 |
|---|---|
| 외부 작지 e | id, r_e, 원래 d_e, q_e(개/배치 등 기존 단위), BOM, 공정, 원 장부 단가 a_e. 수락/유보 정책으로 변경 금지 |
| 내부 운송 요청 j | 요청 id, 재고 품목과 수량, 픽업/배송 지점, 공개·준비 시각, 의존 작지 집합, 목표 도착시각, 배차 상태 |
| 화물 f | id, 품목, 수량, 질량 kg, 체적 m³, 팔레트/적재공간, 위치, 적재·하역 제약 |
| 트랙터 v / 운전자 h | 위치, 가용 시각, 연결 트레일러, 운전·휴식 누계, 적합성, 운행 경로 |
| 트레일러 z | 위치, 연결 상태, 질량·부피·형상 한도, 적재 화물, 가용시각 |
| 정류장 k | 위치, 서비스 시간, 시간창, 도크, 선행 작업, 허용 조합 |

물류 요청과 외부 주문의 일대일 대응은 가정하지 않는다. 하나의 운송이 여러 작지를 살릴 수도 있고 여러 부품이 동시에 있어야 하나의 작지가 구제될 수도 있다. 프로젝트에 따르면 재고 입고 이후 lot identity가 없으므로 관계는 물리적 lot 추적이 아닌 수량 배분 장부로 취급한다. (내부 근거 00-PROJECT-BRIEF.md; 공개 URL not found.) 공개 모델 참고: Drexl, 2021, https://link.springer.com/article/10.1007/s10100-020-00690-w ; Hao et al., 2022, https://arxiv.org/abs/2202.01256 .

### 2.3 다단계 잔여시간과 도착·완료 여유 [자체 도출]

t는 의사결정 틱, x_t는 물리 상태, \mathcal I_t는 t까지 공개된 정보이다. 작지 e의 남은 공정 그래프 G_e(t)=(V_e,A_e)에서 각 단계 a의 소요시간 \tau_a≥0(틱)은 다음과 같이 분해 가능하다.

$$
\tau_a=\tau_a^{setup}+\tau_a^{service}+\tau_a^{move}
+\tau_a^{queue}+\tau_a^{rest}.
$$

예를 들면 빈 차 접근→접속/적재→이동→도크 대기→하역→생산 준비→나머지 생산이다. 서로 병렬인 활동을 단순 합산해서는 안 된다. 도크 대기·휴식은 자원 상태 및 순서에 따라 달라지며 중첩 가능한 경우 중복 계상하지 않는다. 단위는 전부 tick, 1 tick=30 s. 타임스탬프에서 실제 구간의 합을 구한다.

하한 L_e(t)는 남은 공정의 가능한 최소 지속시간이다. 예를 들어 물리적으로 반드시 거치는 선행 경로에 대해

$$
L_e^{CP}(t)=\max_{P\in\mathrm{paths}(G_e)}\sum_{a\in P}\underline{\tau}_a
$$

이며 \underline{\tau}_a는 검증된 낙관적 하한이다. 대체 공정 경로가 있다면 먼저 가능한 대안 전체에서 최소를 취해야 한다. 공유 자원의 충돌을 무시한 임계 경로라면 실제 완료시간의 하한일 뿐이다.

$$
\underline C_e(t)=t+L_e(t),\quad
s_e^{LB}(t)=d_e-\underline C_e(t).
$$

- s_e^{LB}<0: 주어진 모델·상태에서 정시 완료 불가능(하한이 참이라는 조건).
- s_e^{LB}≥0: 아직 배제할 수 없음. 정시 보장 아님.
- 검증된 실행 계획 \pi가 있으면 C_e(\pi|x_t)는 예측 완료시각, s_e^{plan}=d_e-C_e(\pi|x_t)는 계획 여유이다.
- 불확실성이 있으면 C_e(\pi,\omega)에서 시나리오별 결과를 따로 기록한다. 예를 들어 모든 선언된 \omega\in\Omega_t에서 정시인 조건, 또는 사전 지정 위험 수준을 만족하는 조건을 별도 시험한다. 임의 분포에 대한 확정 약정으로 해석하지 않는다.

내부 운송의 목표 도착시각 d_j^{int}는 예를 들어 영향받는 외부 작지의 잔여 하류 공정시간을 차감한 목표 시각으로 역산하되, 자원·BOM 동시성·대체 재고를 포함한 계획에서만 의미가 있다. d_e는 바꾸지 않는다. 여러 작지가 하나의 운송에 의존하면 기계적으로 최소 납기를 택해 전체 운송을 정시 불가능으로 간주하지 말고 작지별 정시 지표를 계산한다. 출처(모형 구성 참고): https://developers.google.com/optimization/scheduling/job_shop ; https://arxiv.org/abs/2202.01256 . 위 식은 본 보고서 자체 정의이다.

### 2.4 매 정류장 이후의 물리 실행 가능성 [제안]

선행 정류장 k의 서비스 시작 b_k, 종료 f_k=b_k+u_k, 도착 a_k, 서비스 시간창 [l_k,h_k] (시작 기준인지 종료 기준인지 명시), 이동시간 T_{kk'}로 놓는다.

$$
a_{k+1}\ge f_k+T_{k,k+1},\qquad
b_{k+1}\ge\max(a_{k+1},l_{k+1}),\qquad
b_k\le h_k.
$$

실제 도크 가용 시각을 b_k에 추가하고, 종착 제한이 종료시각 기준이면 f_k≤h_k로 변경한다. 픽업 종료 이전에 배송할 수 없으며, 환적 미지원인 경우 동일 화물·동일 운송 자원으로 추적한다. 트레일러를 떼어 놓아도 화물 위치와 주차 자원은 보존한다.

각 차원 m(kg, m³, 팔레트 수 등)에서 트레일러 z의 적재량은

$$
Q_{z,m,k}^{+}=Q_{z,m,k}^{-}+P_{z,m,k}-D_{z,m,k},\qquad
0\le Q_{z,m,k}^{+}\le K_{z,m}.
$$

P,D는 해당 정류장에서 실어 나르는 양/내리는 양, K는 구성품 용량. 단일 합계로 기하학적 배치, 축하중, 적층, LIFO가 보장되지 않는다. 별도 적재 검사 F_load(x,z,v,k)=true, 연결 호환성, 연결 중복 금지, 트랙터·운전자·트레일러·도크 자원 non-overlap, 인계·재고 보존, 모든 법규 검사를 통과해야 한다. 주행 구간뿐 아니라 적재 전후 및 분리·재연결에서도 검증한다.

EU 법규 예: Regulation (EC) No 561/2006, Arts. 6–8, 통합본 https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 . 4.5h 연속 주행, 기본 일일 주행 9h, 휴식 45분 등을 틱으로 환산하면 각각 540/1080/90이며 정규 일일 휴식 11h는 1320틱이다. 분할·연장·주간·격주 조건 및 예외가 있어 이 네 상수만으로 법률 준수를 인증할 수 없다. 본 비교에서는 각 판의 현행 법규 구현을 고정하며 별도의 법규 정확성 개선을 X021의 성과로 섞지 않는다. 비EU 판 법적 제약별 검증: not found.

근거(구현 패턴): Drexl, 2021, Central European Journal of Operations Research 29:1115–1162, https://link.springer.com/article/10.1007/s10100-020-00690-w (분리 가능한 트레일러, 접근 제한, 삽입 검사); Google OR-Tools https://developers.google.com/optimization/routing/pickup_delivery (픽업·배송 선후관계 및 차량 연결); https://developers.google.com/optimization/scheduling/job_shop (자원 중복 금지).

## 3. 온라인 약정의 의미와 실행 가능성 판정식

### 3.1 상태 분리

| 내부 상태 | 의미 | 외부 작지 처리 |
|---|---|---|
| candidate | 공개되었으나 미약정 | 기존 수요 유지 |
| deferred-rescuable | 정시 가능성이 남아 있으나 이번 자원 예약에는 포함되지 않음 | 재평가·aging, 수요 유지 |
| deferred-proven-late | 적어도 지정 작지 정시 달성 불가라는 인증 있음 | 지각 최소화 후행 처리, 다른 작지에 유효한지 검사 |
| unknown | 제한시간/부정확한 모델 때문에 결정 못 함 | 삭제 금지, 대체 후보·재계획 |
| committed | 선언된 가정에 맞는 자원 예약·계획 있음 | 원래 납기 유지 |
| in-transit | 물리 실행/적재가 시작됨 | 실제 상태 및 선행 약정 유지 |
| delivered | 내부 운송 완료 | 외부 작지는 실제 생산 종결로 판정 |

committed는 납기 약정이지 구매 주문의 생성/삭제가 아니다. 하나의 j에 연결된 일부 외부 작지만 정시 가능할 수 있다. 확정 계획 이후 도크 지연·장애가 생긴 경우 약정 실패를 별도 계측하고 즉시 재계획한다. 과거 약정을 소급 삭제하지 않는다. 상태 이름·코드는 자체 제안이다.

### 3.2 문헌의 약정 시점

a_j는 최초 실행 시각, c_j^{commit}는 약정 결정 시각이다. 논문의 \delta>0은 무차원이며, 초기 여유 하한 \varepsilon과 0<\delta<\varepsilon를 만족한다.

$$
t_j^{commit,last}=d_j-(1+\delta)p_j.
$$

이 식은 t=d_j-(1+\delta)p_j에서 시작하지 않은 작업에 \delta p_j의 여유가 남는다는 대수적 관계이다. Chen et al.과 Eberle et al.의 \delta 모델은 이 시점까지 수락/거절을 결정하는 정의이며 단순 점수표가 아니다. 모델상 약정 전 실행을 허용할 수 있는 \delta 모델과 처음 실행 시 약정하는 구현을 구별한다. 출처: https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://www.uni-bremen.de/fileadmin/user_upload/fachbereiche/fb3/infcon/CSLog/Publications/feberle/EberleMS_ESA2020.pdf .

| 모델 | 약정 순간 | 물류에서의 대응 [제안] |
|---|---|---|
| no commitment | 완료 전까지 확정 없음 | 미배차 계획 수정 가능; 적재 후 강제 취소 금지 |
| commitment upon arrival | c_j=r_j | 외부 주문 도착 즉시 차량 납기 보증; 권고하지 않음 |
| commitment upon admission | c_j=a_j | 실제 첫 비가역 운송 행동 전 자원 확인 |
| \delta-commitment | c_j≤d_j-(1+\delta)p_j | 위험 통보 및 예약 검토의 기한; 여유 부족 외부 수요 삭제 금지 |

TAKT에서는 보수적인 추정 잔여시간 \widehat R_e(t)와 별도 버퍼 b_e(t)≥0(틱)을 사용하여 검토 경보 t+\widehat R_e(t)+b_e(t)≥d_e를 설정할 수 있다. 아직 정시 가능한 긴급 작업은 b_e보다 여유가 작아도 정확한 계획 검사를 받는다. b_e=δ \widehat R_e는 실험용 후보이지 논문의 보장 전이가 아니다. 실측으로 보정된 δ 및 ETA 오차 분포: not found.

### 3.3 선점 단일 서버에서의 정확한 판정 [수학적 자체 도출]

t 현재 모두 준비되어 있고 서로 독립인 미완료 작업, 단일 속도 1 서버, 자원 변경 시간 없음, 선점 가능, 확정 p_j^{rem}를 가정한다. 이미 약정된 집합 A_t에 새 후보 j를 더했을 때, 모든 납기 D에 대해

$$
\sum_{i\in A_t\cup\{j\}:d_i\le D}p_i^{rem}(t)\le D-t.
$$

필요성: D 이전에 그 작업량을 처리해야 함. 충분성: 현재 준비된 작업을 납기 순서로 배열하면 각 접두 구간 종료시각이 납기 이하이다. 따라서 동일한 조건에서 이 테스트는 비선점 단일 서버에도 충분하다(모든 작업이 지금 준비되고 경로/셋업 의존이 없을 때만). 미래 release가 있으면 단순 접두식만으로는 부족하다.

확정된 미래 release r_i'=max(r_i,t) 및 선점 가능한 독립 작업에 대한 단일 서버 시간창 테스트:

$$
\forall [a,b)\subseteq[t,\infty):\quad
\sum_{i:r_i'\ge a,\ d_i\le b}p_i^{rem}\le b-a.
$$

각 작업의 전체 잔여 실행창이 [a,b) 안에 있는 작업량은 그 구간의 용량을 넘을 수 없다. EDF의 첫 납기 실패가 있었다면 그 납기에서 끝나는 EDF의 바쁜 구간을 취하여 이 필요조건 위배를 얻는 표준 논리로 충분성도 증명할 수 있다(독립, 임의 선점, 단일 속도, 정확한 시간). r_i'>d_i 또는 개별 p_i^{rem}>d_i-r_i'도 실패이다. 검사 후보 경계는 release와 deadline으로 줄일 수 있다. 근거(EDF의 선점 전제): Horn, 1974, Naval Research Logistics 21:177–185, https://doi.org/10.1002/nav.3800210113 ; Koren & Shasha, 1995, https://epubs.siam.org/doi/10.1137/S0097539792236882 . 수식 및 제한된 경우의 증명은 본 보고서 자체 정리이다.

m대 동일 독립 서버에서 우변을 m(b-a)로 바꾸면 필요조건이지만 작업의 순차 실행/비선점/할당 제약까지 만족한다는 충분조건이 아니다. 예: m=2, 같은 [0,3) 창에서 길이 2인 비선점 작업 3개는 총 6으로 용량 6을 만족하나 한 차량에 두 작업을 넣을 수 없어 모두 완료 불가. 더 단순하게, 차량 2대 중 한 대만 호환되는 작업이면 차량 전체 용량 검사는 잘못된 양성 결과를 낸다. (자체 반례.)

### 3.4 실제 다자원 비선점 약정 검사 [제안]

F(x_t,S,\Omega_t)=1 iff 선언된 계획 영역에서 이미 약정된 S의 모든 대상 정시 요구를 충족하는 실행 가능 계획 \pi가 존재한다. 확정적으로 알 수 있는 경계에서는 \Omega_t={\omega_0}. 강건판에서는 모든 선언 시나리오에서 같은 결정/허용된 recourse 정책으로 실행할 수 있는지 명시해야 한다. 이미 시작된 비선점 구간은 고정한다.

$$
\exists\pi:\quad
C_e(\pi,\omega)\le d_e\;(e\in S),
\quad \pi\in\mathcal F(x_t,\omega),\quad \forall\omega\in\Omega_t .
$$

F의 반환은 feasible(witness), infeasible(proof), unknown(timeout/상태누락)의 삼값이다. 모델이 실제 엔진의 부분집합(예: 제한된 삽입 후보)일 경우 그 후보에서 실패했다는 것은 전체 물리적 불가능 증명이 아니다. infeasible 판정은 완전 모델의 검증된 UNSAT 또는 신뢰 가능한 물리 하한으로 한정한다.

정시 후보 선택 자체는 다음 유한 최적화로 기술할 수 있다.

$$
K_t^*=\max_{\pi\in\mathcal F(x_t)}\sum_{e\in E_t}y_e,
\qquad y_e=1\Longleftrightarrow C_e(\pi)\le d_e,
\qquad y_e=1\;(e\in A_t).
$$

E_t는 이미 공개된 외부 작지 중 아직 완료되지 않고 평가 대상인 집합, A_t는 보호하는 기존 약정의 외부 정시 요구, y_e는 이진변수이다. 나머지 작지도 자원/재고/장부에 남긴다. \pi에는 모든 서비스 의무 또는 미완료 상태가 표현되어야 한다. 정시 목표가 같다면 기존 원 장부 비용 예상값, 긴급 작지 보존, 기아 방지 등을 사전에 정한 사전식 순서로 비교할 수 있다. 이 목적은 배차 후보 생성용이며 공식 최종 평가를 바꾸지 않는다.

시간 확장 정수 모형의 예: x_{jvt}∈{0,1}는 작업 j를 차량 v에서 틱 t에 시작함, 비선점 처리시간 p_{jv}가 고정일 때

$$
\sum_{j}\sum_{s:s\le t<s+p_{jv}}x_{jvs}\le 1,\quad
\sum_{v,s}x_{jvs}\le1.
$$

단일 운송의 출발·도착과 실제 공정 완료는 구분한다. 다정류장 운송에서는 시간·위치 의존 경로, 적재 상태, 자원 interval, 재고·생산 선행을 모두 추가해야 한다. CP-SAT의 interval/no-overlap 및 precedence 예제: https://developers.google.com/optimization/scheduling/job_shop ; 픽업-배송: https://developers.google.com/optimization/routing/pickup_delivery . Solver가 feasible 해를 반환하면 증인, 최적/불가능 인증 없으면 상·하한을 함께 남긴다. 목표값 하나만 기록해서는 안 된다.

## 4. 문헌의 경쟁비, 과부하 한계 및 비교

### 4.1 방향과 단위

최대화 문제에서 이 보고서는 \rho≥1을 사용한다.

$$
ALG(I)\ge OPT(I)/\rho,\quad
\rho=\sup_{I:OPT(I)>0}\frac{OPT(I)}{ALG(I)}.
$$

ALG=0, OPT>0이면 ∞. 무작위 알고리즘의 보장에서는 논문이 선언한 기댓값 및 적대자 모델을 따른다. 오래된 논문의 competitive factor f≤1은 역방향, ALG≥f OPT이다. f=1/4이면 \rho=4이지 0.25의 비용 절감률이나 정시율 25%라는 뜻이 아니다. O, Ω, Θ는 점근 상한, 하한, 양쪽 경계이며 수치 보증치로 바로 치환할 수 없다.

### 4.2 지정 논문과 후속·보완 근거

| 원문(저자·연도·학술지/학회) | 목적/전제 | 경쟁비 또는 결론 | 출처 |
|---|---|---|---|
| Lin Chen, Franziska Eberle, Nicole Megow, Kevin Schewior, Cliff Stein (2020), Mathematical Programming 183:215–247, Thm 1,5 | 단일 서버, 선점, 비가중, 0<ε≤1, 약정 없음 | Θ(1/ε), 결정적 알고리즘 최적 차수 | https://link.springer.com/article/10.1007/s10107-020-01469-2 |
| 동일, Thm 2 | 시작 시 약정 | O(1/ε²), region algorithm의 상한 | https://link.springer.com/article/10.1007/s10107-020-01469-2 |
| 동일, Thm 2 | 0<δ<ε, δ-약정 | O(ε/((ε−δ)δ²)) | https://link.springer.com/article/10.1007/s10107-020-01469-2 |
| 동일, Thm 6 | 도착 즉시 약정, 비가중, ε>0 | 무작위까지 유한 경쟁비 없음 | https://link.springer.com/article/10.1007/s10107-020-01469-2 |
| 동일, Thm 7 | 임의 가중치, δ>0, δ≤ε<1+δ | 결정적 알고리즘 유한 경쟁비 없음. 큰 여유로 전제가 바뀌는 경우 제외 | https://link.springer.com/article/10.1007/s10107-020-01469-2 |
| Franziska Eberle, Nicole Megow, Kevin Schewior (2020), 28th ESA, LIPIcs 173, Art. 41, Thm 1,2 | m대 동일 서버, 선점, 비가중, 알고리즘은 migration 불필요 | 시작 시 약정과 무약정 Θ(1/ε); δ-약정 O(1/(ε−δ)), δ≤ε/2일 때 Θ(1/ε) | https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 ; https://www.uni-bremen.de/fileadmin/user_upload/fachbereiche/fb3/infcon/CSLog/Publications/feberle/EberleMS_ESA2020.pdf |
| 동일 저자 (2023), ACM Transactions on Algorithms 19(1), Art. 10 | unrelated machines, 적격 서버별 상대 slack, 선점, 비가중 | 시작 시 약정 Θ(1/ε), δ-약정 O(1/(ε−δ)) | https://doi.org/10.1145/3569582 ; https://arxiv.org/abs/1912.10769 |
| Franziska Eberle (2024), STACS, Art. 32 | 선점, 임의 가중 처리량, unrelated machines, 약정 보장 없는 모델 | O(1/ε), 단일 서버 하한과 일치 | https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2024.32 |
| Yossi Azar, Inna Kalp-Shaltiel, Brendan Lucier, Ishai Menache, Joseph Naor, Jonathan Yaniv (2015), ACM EC | 선점, 가중 처리량, truthful mechanism; slackness s=d-window/p의 하한>1 | 충분히 큰 slack에서 사전 약정 가능; 모든 ε에 대한 보장 아님 | https://arxiv.org/abs/1507.00773 ; https://www.microsoft.com/en-us/research/publication/truthful-online-scheduling-with-commitments/ |
| Chris Schwiegelshohn, Uwe Schwiegelshohn (2019), arXiv:1904.06150 (열람본) | 동일 서버 m대, w_j=p_j, 0<ε≤1, 도착 즉시 약정, 비선점 | 상한 1+m((1+ε)/ε)^(1/m), m=1에서 2+1/ε; 선점 단일 서버는 (1+ε)/ε | https://arxiv.org/abs/1904.06150 |
| Samin Jamalabadi, Chris Schwiegelshohn, Uwe Schwiegelshohn (2020), SPAA pp.339–348 | 비선점 load maximization(처리량이 아니라 실행량), 도착 즉시 위치·시간 약정 | 거의 최적의 경쟁비 알고리즘; 구체 개선식은 이 표에서 인용하지 않음 | https://doi.org/10.1145/3350755.3400271 ; https://iris.uniroma1.it/handle/11573/1464508 |
| Gilad Koren, Dennis Shasha (1995), SIAM Journal on Computing 24(2):318–339, D-over | 과부하 단일 프로세서, 정시일 때만 가치 획득, 선점 | 최적 경쟁비 알고리즘. 비과부하 EDF는 모든 작업 정시 가능. 최종 전문 세부 not found | https://epubs.siam.org/doi/10.1137/S0097539792236882 ; 저자 학위논문 목록 https://cs.nyu.edu/dynamic/reports/?year=1993 |
| S. Baruah, G. Koren, D. Mao, B. Mishra, A. Raghunathan, L. Rosier, D. Shasha, F. Wang (1992), Real-Time Systems 4:125–144 (RTSS 1991 선행) | 선점 단일 프로세서, 균일 가치밀도 w=p, 임의 과부하 | TD1은 f=1/4의 타이트한 보장, 즉 ρ=4. D-over의 역사적 비교 기반 | https://doi.org/10.1007/BF00365406 ; https://profiles.wustl.edu/en/publications/on-the-competitiveness-of-on-line-real-time-task-scheduling/ ; 공개 원문 텍스트 https://www.academia.edu/127540491/On_the_competitiveness_of_on_line_real_time_task_scheduling |

D-over의 f=1/4 맥락: Koren의 NYU 학위논문 (1993) 공개 텍스트에는 D-over 분석과 코드(Chapter 3)가 존재한다: https://www.academia.edu/127540462/D_sup_over_an_optimal_on_line_scheduling_algorithm_for_overloaded_real_time_systems . 별도 UNC 학위논문에서도 과부하 구간 길이의 1/4 가치 보장으로 설명한다: https://www.cs.unc.edu/~anderson/diss/jeremydiss.pdf . 1995 최종 출판본 전문을 확인하지 못했으므로 D-over의 가중치/밀도별 모든 정리·상수와 세부 의사코드 재구성은 not found. 1/4은 균일 가치밀도 과부하 모델의 역사적 경계로만 사용하며 TAKT 정시율 하한으로 사용하지 않는다.

주의: 2020 ESA의 결과가 먼저 출판된 region algorithm의 O(1/ε²)를 개선한 것이지 두 논문이 모순되는 것은 아니다. 2023 저널은 unrelated machines로 확장한 결과이다. 2024 STACS의 가중 처리량 개선도 강제 약정의 불가능성을 뒤집는 것이 아니다. w=p라는 제한된 경우에는 즉시 약정도 가능하다는 점 때문에 “모든 가중 문제는 불가능하다”는 표현은 부정확하다.

### 4.3 알고리즘에서 가져올 수 있는 구조

**Region algorithm (Chen et al. §2, Thm 1–2).** 초기 여유를 검사하고, 실행 중 작업보다 충분히 작은 새 작업만 선점 후보로 고려하며, 중단된 작업을 위한 구간을 확보한다. 논문의 무약정 예시 매개변수는 α=1, β=ε/4, δ=ε/2; 시작 시 약정 α=4/ε, β=ε/8, δ=ε/2; δ-약정 α=8/δ, β=δ/4이다. α는 구간 확대, β는 크기 비의 문턱, δ는 최초 진입 여유를 조절한다. 문헌 의사코드와 증명: https://link.springer.com/article/10.1007/s10107-020-01469-2 . 트럭에 그대로 적용하지 않고, 기존 약정의 예약 시간을 잠식하는 신규 배차를 제한한다는 구조만 활용한다.

**Blocking algorithm (Eberle et al. ESA §2).** δ'=max(δ,ε/2), 시작 시 약정은 δ'=ε/2로 놓는다. 최초 진입에 d_j−t≥(1+δ')p_j가 요구된다. 새 작업은 기존 작업보다 충분히 작아야 하며, 처리 크기 계층별 차단구간으로 연속 수락을 제한한다. 예시 상수 γ=δ'/16, β=16/δ', 클래스 c는 γ p_j/2^(c+1)≤p_k<γ p_j/2^c. 기계별 작업 처리 순서는 SPT(shortest processing time). 최초 수락 후 scheduling interval은 [a_j,a_j+(1+δ')p_j), 차단구간은 논문의 업데이트 규칙으로 관리한다. 출처: https://www.uni-bremen.de/fileadmin/user_upload/fachbereiche/fb3/infcon/CSLog/Publications/feberle/EberleMS_ESA2020.pdf ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 . 트럭은 임의 시점 선점이 안 되므로 이 상수와 보장을 운송 정책에 이식하지 않는다.

**Moore-Hodgson (Moore, 1968; Cheriyan, Ravi, Skutella, 2021).** 모두 처음부터 가용한 단일 비선점 서버에서 EDD(납기 순서)로 정렬한 뒤 최초 지각 접두 구간의 최장 작업을 정시 집합 밖으로 옮겨, 나머지 정시 작업을 먼저, 유보된 작업을 뒤에 처리한다. 이 제한 모형에서는 최소 지각 작업 수/최대 정시 작업 수에 최적이다. 실제 후행 작업의 지각 합이나 트럭 경로비까지 최적인 것은 아니다. Moore, Management Science 15(1):102–109, https://doi.org/10.1287/mnsc.15.1.102 ; Cheriyan, Ravi, Skutella, Operations Research Letters 49(6):842–843, https://doi.org/10.1016/j.orl.2021.09.005 ; 원문 https://arxiv.org/abs/2104.06210 .

### 4.4 왜 선점 서버 보장을 비선점 트럭에 적용할 수 없는가

| 논문 가정 | TAKT 차이 |
|---|---|
| p_j가 알고리즘에게 알려진 고정 길이 | 현재 위치·정류장 순서·도크·휴식·생산 상태에 따라 소요시간 변화 |
| 실행 임의 중단 및 재개 | 주행/적재/하역 비선점, 화물 및 연결 상태 보존 필요 |
| 동일 또는 unrelated 서버별 처리시간 | 트랙터·운전자·트레일러·도크·공장 등 동시에 필요 |
| 작업 독립, 개별 마감 가치 | BOM 조합, 재고 공유, 외부 작지와 내부 운송 다대다 |
| 정시일 때만 가치 | 미완료·늦은 작업도 원 장부 비용과 생산 의무 존재 |
| 모든 작업에 ε 하한 | 실제 긴급 주문과 음수 slack 포함, 일괄 제외 불가 |

근거 모델: https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://arxiv.org/abs/1912.10769 ; https://arxiv.org/abs/2202.01256 ; https://link.springer.com/article/10.1007/s10100-020-00690-w . 결론은 본 보고서의 전제 비교이다. 현재 엔진의 전 제약에 대한 수학적 경쟁비: not found.

## 5. 재현 가능한 적대적 입력과 불가능성

### 5.1 즉시 약정의 파동(wave) 반례 — Chen et al. Thm 6

원 논문의 연속시간 생성식(§6.2.1): horizon 1, γ∈(0,1), k개 파동. i번째 파동은 n_i=2^i개의 작업을 동시에 공개한다.

$$
r_i=\gamma i/k,\quad d_i=1,\quad
p_i=(1-\gamma)/((1+\varepsilon)2^i).
$$

각 파동은 전체 부하가 (1−γ)/(1+ε)이므로 그 파동만은 실행 가능하고, 각 작업은 상대 slack 조건을 만족한다. 적대자는 어느 파동 뒤에서든 입력을 종료할 수 있다. 즉시 확정해야 하는 온라인 정책은 초기 파동을 지나치게 많이 받으면 이후 더 짧은 작업에 밀리고, 초기 파동을 너무 적게 받으면 조기 종료 입력에서 손해를 본다. 논문은 기대 수락량에 대한 부등식으로 임의 유한 경쟁비를 배제한다. 출처: https://link.springer.com/article/10.1007/s10107-020-01469-2 (Theorem 6, Lemma 10).

재현용 정수 예(본 보고서 변환): ε=1, γ=1/2, k=3, horizon=96틱. wave 1: r=16, d=96, p=12, n=2; wave 2: r=32, d=96, p=6, n=4; wave 3: r=48, d=96, p=3, n=8. 1개, 2개, 3개 파동까지 각각 별개 입력을 실행한다. 96은 예시의 정수화를 위해 선택한 값이다. 이 작은 세 입력만으로 논문의 무한 lower bound가 검증된 것은 아니며, 일반 생성식을 k와 시간 해상도를 증가시켜 시험한다. 외부 수요는 파동 안에서 사전에 고정하고 각 팔에서 동일하게 공개한다. 미래 wave를 보게 해서는 안 된다.

### 5.2 임의 가중치 δ-약정 반례 — Chen et al. Thm 7

같은 마감 d=1+ε, 첫 작업 r_1=0,p_1=1. 목표 경쟁비 c를 가정하고 각 단계의 가치 w_j=(c+1)^j를 빠르게 증가시킨다.

$$
r_{j+1}=d-(1+\delta)p_j,\quad
p_{j+1}=\frac{1+\delta}{1+\varepsilon}p_j,\quad
\sum_{j=1}^{n}p_j=\frac{1-\left(\frac{1+\delta}{1+\varepsilon}\right)^n}{1-\frac{1+\delta}{1+\varepsilon}}.
$$

유한 경쟁비를 유지하려면 새 고가치 작업을 받아야 하지만 전체 실행량이 납기 전 용량을 넘게 된다(δ≤ε<1+δ, δ>0; 엄밀한 경계는 논문 정리). 출처: https://link.springer.com/article/10.1007/s10107-020-01469-2 (Theorem 7). δ=ε의 경계는 p 비율이 1인 별도 경우로 취급하고 위 등비합의 분모가 0이 되면 합 n을 쓴다.

재현용 정수 예(자체 도출): ε=1/2, δ=1/8, c=2, 시간 배율 64. d=96; (r,p,w)=(0,64,3),(24,48,9),(42,36,27),(55.5,27,81). 마지막 release는 0.5틱이므로 2배 스케일 192로 변환: (0,128,3),(48,96,9),(84,72,27),(111,54,81). 각 접두 입력을 별도로 제공한다. 총 처리량 350>192. 동시 release/commit 기한의 경계에서는 약정 결정 후 다음 사건을 공개하는 적대적 순서를 명시한다. 이를 현실 OEM 가중치 분포라고 주장하지 않는다.

### 5.3 비선점 단일 트럭에 대한 자체 반례

임의 ε=1, 긴 운송 A의 p=2k+2, r=0, d=2p. 결정적 온라인 알고리즘이 A를 끝내려면 어떤 s≤d−p에서 시작해야 한다. 시작하지 않으면 A 단독 입력에 ALG=0, OPT=1이다. A가 시작하면 다음 작은 운송을 공개한다(i=0,…,k−1).

$$
r_i=s+1+2i,\quad p_i=1,\quad d_i=r_i+2.
$$

모두 양의 slack(ε=1)이 있으며, A가 끝나는 s+p 이전에 각각 납기가 온다. 실행 중 비선점 A를 끊을 수 없으면 ALG≤1. 오프라인은 A를 그 정시 집합에서 유보하고 작은 k개 모두를 각각 정시 처리할 수 있다. 따라서 OPT/ALG≥k. 동일한 ε만으로 임의 작업 크기의 비선점 비가중 온라인 문제의 유한 경쟁비를 일반 보장할 수 없다. 결정적 알고리즘의 초기 행동을 알고 구성한 적대적 입력이며 고정된 실험 horizon·작업 크기 범위에서 무한대가 나온다는 뜻은 아니다. 이 반례는 자체 증명이며 선점 논문을 인용하여 비선점 정리라고 주장한 것이 아니다. 관련 전제 문헌: https://link.springer.com/article/10.1007/s10107-020-01469-2 ; 비선점 w=p 특례 https://arxiv.org/abs/1904.06150 .

운송을 안전하게 중간 정류장에서 멈출 수 있으면 해당 정류장 단위로 새 인스턴스를 구성할 수 있지만 이동 중 선점으로 간주하지 않는다.

## 6. 적용 가능한 정책, 공개 구현 및 벤치마크

### 6.1 비교 정책 팔 [제안]

| 팔 | 규칙 | 검증 포인트 |
|---|---|---|
| P0 | 현재 sealed baseline, 변경 없음 | 실제 게임 기준 |
| P1 EDF | 지금 실행 가능한 작업 중 외부 납기/역산 도착 납기 가장 빠른 것 우선 | 납기 순서뿐; 이미 지각된 작업이 자원 독점할 수 있음 |
| P2 LSF/LLF | s^{plan} 또는 s^{LB} 중 사전 지정된 slack 오름차순; 원시 정책도 별도 기록 | 처리시간 반영; 음수 slack가 먼저 잡히는 역효과 및 잘못된 양수 여유 |
| P3 feasibility-filtered LSF | 참인 음수 하한만 정시 후보에서 제외, 다른 후보의 실제 예약 검사 | 불가능한 약정을 줄이나 정시 최대 집합 보장 없음 |
| P4 explicit deferral | 기존 약정 보호, 후보 정시 집합 최적화/검증 후 나머지 유보·후행 처리 | 최대 정시 수, 대체 가능성, 긴급 보존, 장부 전체 |
| P5 P4 + 예약 버퍼 | 짧은 대기 또는 여유 예약의 효과를 P4와 분리 | 미래 정보 없음, 긴급 구제 및 유휴 비용 |
| P6 oracle | 작은 인스턴스에서 전체 사건을 아는 최적 오프라인 | 온라인 비교의 분모; 배포 정책 아님 |
| X bad control | 의도적인 미처리·종결 누락/분모 조작 | 감사가 반드시 검출해야 할 음성 대조 |

전 팔에 동일한 route feasibility/법규 검사, 수요·품목·시간창, 정책 계산 예산, 운행 및 원 장부 비용 규칙을 적용한다. P2의 slack 정의를 실험 전 고정하고, 단순 음수 우선과 필터 정책을 혼동하지 않는다.

### 6.2 추천 온라인 절차 [자체 의사코드]

~~~text
on_event(t, state, released_internal, external_ledger):
  assert immutable_external_ids_quantities_release_due()
  update_actual_tractor_driver_trailer_freight_dock_inventory_state()
  freeze_started_nonpreemptive_segments()
  A = previous_valid_commitments
  for each pending external job e:
      LB = optimistic_remaining_critical_path(e, state)
      if t + LB > original_due[e]:
          flag proven_late_for_e      # not erase internal transport
      else:
          flag possible_or_unknown
  candidates = legal_route_insertions_and_production_plans()
  certify each candidate with stateful stop-by-stop validation
  select max on_time_external_count subject to protecting A
  break ties by predeclared rescue urgency / original ledger estimate
  if proof or witness unavailable:
      mark UNKNOWN; fallback to sealed legal baseline
  commit only when verified plan + resource reservation exist
  leave all other loads pending with reason, age, revisit time
  re-evaluate after release, pickup, delivery, resource change, time guard
  schedule late recovery whenever it does not break protected promises
  record actual external completion, original costs, open obligations
~~~

긴급 보호: 개별로 가능한 작업을 전부 동시에 보장할 수 없는 상황이 있으므로 다음 두 범주를 구별한다. (i) 최대 정시 집합 크기를 유지하면서 긴급 작업을 포함할 수 있는 대안이 존재하는데 정책이 아무 이유 없이 포기함; (ii) 긴급 작업을 포함하면 최대 정시 수 또는 다른 사전 약정과 충돌하는 진짜 trade-off. 작은 오라클에서 강제 y_e=1인 최적화와 비교한다. 긴급도 기준·비용 tie-break·허용 손해는 사전 등록하며 실험 이후 조정하지 않는다.

### 6.3 공개 소스와 실제 재현 경로

| 공개 자료 | 내용 및 실행 경로 | 한계 |
|---|---|---|
| Chen et al. (2020), Mathematical Programming | region algorithm, 정리·반례 생성식; §2와 §6 | 논문 저자 제공 실행 코드/테스트 저장소 not found. https://link.springer.com/article/10.1007/s10107-020-01469-2 |
| Eberle et al. (2020), ESA | blocking algorithm, 클래스/차단구간; 공개 저자 PDF | 저자 제공 독립 실행 패키지 not found. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 |
| Hao, Lu, Li, Tong, Xiang, Yuan, Zhuo (2022), arXiv:2202.01256, ICAPS 2021 DPDP competition 기술 문서 | 실제 산업 시나리오 기반 마스킹 자료와 동적 평가기, Python 예시. 저장소의 simulator/dpdp_competition 아래 main.py, main_algorithm.py, algorithm/algorithm_demo.py, benchmark/, src/utils/checker.py, evaluator.py. README의 python main.py로 시작. | 동질 차량 중심·TAKT 원 장부와 별개. 실환경 설치·실행은 이 보고서에서 하지 않음. https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition |
| Li & Lim benchmark, SINTEF TOP | pickup/delivery 쌍, 시간창, 정적 인스턴스와 알려진 해, 100~1000개 지점 규모의 계열 | 온라인 공개시각·새 납기 변환은 자체 파생 데이터셋으로 표기. 현재 목표는 차량 수 우선, 거리 차순이므로 TAKT 처리량 정답으로 쓰지 않음. https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ |
| Michael Drexl (2021), CEJOR | lorry–trailer 용량/시간창 삽입 가능성 검사, 특수 접근 제한, 벤치마크 생성 | 논문의 트레일러 모델은 TAKT 세미트레일러와 동일하다고 가정하지 않음. 해당 논문 전체 실행용 오픈소스 패키지 not found. https://link.springer.com/article/10.1007/s10100-020-00690-w |
| Google OR-Tools 공식 예제 | 픽업·배송, job-shop의 interval 및 precedence, 선택적 방문 페널티 | 최적 증명 없는 검색 결과는 증인/상한일 뿐. 방문 삭제는 내부 후보 선택만 모형화하고 외부 수요에는 금지. https://developers.google.com/optimization/routing/pickup_delivery ; https://developers.google.com/optimization/scheduling/job_shop ; https://developers.google.com/optimization/routing/penalties ; 소스 https://github.com/google/or-tools |

ICAPS-DPDP는 특히 가까운 자료다. Hao et al. 공개 보고서는 10분 주기로 상태를 받아 운송을 모두 완료할 때까지 재계획한다고 설명한다. Horváth & Kis의 2025 검증 연구에 따르면 대회 데이터는 153개 공장, 64 인스턴스, 도크의 제한·FCFS 대기, LIFO 제약을 포함한다. 단, 이 수치와 제약은 해당 벤치마크의 것이며 TAKT의 현장 파라미터가 아니다. 출처: https://arxiv.org/abs/2202.01256 ; https://link.springer.com/article/10.1007/s12293-025-00462-6 . 10분을 TAKT에서 변환하면 20틱이다. 대회 참가 코드 링크: https://competition.huaweicloud.com/information/1000041411/Winning (2025 논문에서 안내; 해당 포털의 각 우승팀 파일 다운로드 성공 여부 not found).

### 6.4 문헌에서 확인된 논쟁/재현 실패

Markó Horváth, Tamás Kis (2025), Memetic Computing 17, Art. 27, https://link.springer.com/article/10.1007/s12293-025-00462-6 은 Zhou et al. (2024)의 결과가 원 ICAPS-DPDP보다 도크 제약을 완화한 문제에서 얻어졌다고 분석·비판한다. 비판 논문은 벤치마크와 알고리즘을 재실행하여 제약 변경의 영향을 제시한다. 이는 해당 저자들의 명시적 검증 결과이지 본 보고서가 원 코드를 독립 실행하거나 Zhou 측의 답변을 확인했다는 뜻은 아니다. 후속 반론/정정 상태: not found. TAKT에 적용할 교훈은 서로 다른 제약을 사용한 정책 점수 비교를 금지하는 것이다. 도크·적재·수요·법규·시계·장부를 고정한다.

## 7. 원 장부와 미완료 처리: 숨은 거절 검출

### 7.1 원 장부 [프로젝트 입력]

H는 유한 실행 종료틱. E는 외부 작지 고정 집합. q_e는 작지 수량, a_e는 원 지각 단가(cost unit/(unit·tick)), C_e는 실제 종결틱(미종결 ∞). 식은 사용자 및 내부 프로젝트 자료에서 주어진 장부를 수식화한 것이다(00-PROJECT-BRIEF.md; 공개 URL not found).

$$
T_e^{orig}(H)=q_e a_e\,1[C_e\le H]\max(0,C_e-d_e).
$$

미종결에서는 ∞×0을 계산하지 않고 분기하여 0으로 처리한다. 공장 h의 I_h(t)는 기존 라인 정지 판정 indicator, b_h(t)는 정지 단가(cost unit/tick).

$$
L^{orig}(H)=\sum_{t=0}^{H-1}\sum_h b_h(t) I_h(t)
+\sum_{e:C_e\le H}q_ea_e\max(0,C_e-d_e)
+L^{truck}+L^{inventory}+L^{other}.
$$

I_h는 개별 운송의 실패 indicator가 아니라 원 엔진에서 판정하는 실제 라인 정지이다. 다른 운송이 같은 정지를 일으킬 수 있으므로 원 장부를 운송별로 중복 가산하지 않는다.

평가 코호트 E_H={e: 원 d_e가 실행 구간에 포함}, N_H=|E_H|. 경계 포함 규칙은 엔진 구현과 동일하게 고정한다(소형 예에서는 0≤d_e≤H).

$$
OTIF_H=\frac{\sum_{e\in E_H}1[C_e\le d_e,\ C_e\le H]}{N_H}.
$$

분모는 정시 약정 성공 수, 수락 수, 완료된 수가 아니라 원래 납기 대상 전체 작지 수이다. N_H=0이면 NA. 전체 주문 수, 도착 공개 수, 정시/지각 종결 수, 미종결 수, 미종결 기한 경과 수, 잔여 수량을 모두 기록한다. 분할 운송을 하여도 외부 작지 하나는 하나로 센다.

### 7.2 원 장부만으로 미종결 지각을 모두 청구할 수 없는 논리적 충돌

사용자는 원 장부 유지와 유보·미서비스 외부 주문 전부 청구를 함께 요구한다. 원 장부에는 종결 사건 전 지각비가 없으므로 H 시점 미종결의 지각비를 동일 장부에 추가하면 공식 평가 정의 자체를 바꾸게 된다. 이 보고서는 다음 세 층을 분리한다.

| 층 | 계산 | 채택 평가 |
|---|---|---|
| A 원 장부 | H에서 원 정의 그대로 | 필수, 원래 판정 계약 유지 |
| B 진단 보조 장부 | H까지 발생한 미종결 지각 하한 추가 | 별도 공개. 공식 대체 아님 |
| C 꼬리 실행 | 같은 외부 도착 코호트를 보존하고 H 이후 원 비용 규칙으로 모두 종결할 때까지 실행 | 명시된 대안 horizon의 보조 실험; 모든 유보/미서비스 주문을 실제 종결·청구 |

보조 장부의 지각 부채:

$$
B_H=\sum_{e:C_e>H}q_ea_e\max(0,H-d_e),\qquad
L^{diag}(H)=L^{orig}(H)+B_H.
$$

B_H는 기한을 넘긴 미종결 작지가 H 이후 종결할 때 부담하게 될 지각비의 하한이다(단가·원래 수량·납기 고정, 취소 불가). 미래 지각 증가·정지·연료 등의 전부를 평가하지 못하므로 완전 보정이 아니다. 나중에 종결할 때 원래의 지각비를 또 더한 뒤 이미 계상한 B_H를 중복 가산하지 않는다. 동등 표현은 \sum_e q_e a_e[\min(C_e,H)-d_e]_+ 이다(종결/미종결에 공통, C_e=∞면 min=H). 이 식은 원 장부의 대안이며 자체 도출이다.

C 꼬리 실행은 새로운 외부 도착을 H에서 차단한 명시적 drain arm이다. 모든 기존 작지·운송·생산 의무와 법규는 남긴다. 종료조건, 최대 관찰틱, 교착 검출, 미완료 실패를 사전에 정하고, 종료까지 완결되지 않으면 그 작지를 0 비용 성공으로 판정하지 않는다. 양 정책을 같은 drain 규칙으로 비교하며 H 이후 완료를 원 H-OTIF의 분자에 소급 추가하지 않는다. ICAPS benchmark의 전량 완료형 평가 사례: https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .

### 7.3 판정 지표

$$
K^\star=\max_{\pi\in\mathcal F}\sum_{e\in E_H}1[C_e(\pi)\le d_e],
\quad Gap=K^\star-K_\pi,
\quad RescueRatio=K_\pi/K^\star .
$$

K^\star=0이면 RescueRatio=NA. 오라클에 시간 제한이 있으면 K_L≤K^\star≤K_U를 기록하며, 실행 정책 결과는 K_L의 후보이다. 정시 최대화 오라클은 원 장부 최소화 오라클과 구분한다.

결정시점 긴급 구제 검사: 고정 약정과 이미 실행한 구간 하에서 e를 정시로 강제한 최적값 K^\star_{+e}(x_t), 강제하지 않은 K^\star(x_t)를 계산한다. 강제 문제가 feasible이고 K^\star_{+e}=K^\star이면 e를 포함하는 최대 정시 후보군이 존재한다. 이러한 긴급 작업을 배제하면 이유와 비용을 남긴다. 존재하지만 자원·비용·다른 긴급 작지와의 trade-off가 있는 경우 자동 실패로 분류하지 않고 판정 계약에 따라 평가한다.

약정 실패율 = 실제 납기 미충족 약정 수 / 약정 수(분모 0은 NA). 유보 구제율 = 한 번 이상 유보된 외부 작지 중 정시 종결 수 / 한 번 이상 유보된 외부 작지 수(내부 운송 유보만 있으면 명시한 연결 규칙으로 매핑; 중복 없이). 영구 미처리 비율 = 종료 후 drain cap에서도 미종결인 E_H 수 / N_H. aging은 최초 내부 요청 공개 이후 틱으로 기록하며 외부 납기 변경과 무관하다.

추가 계측: false-infeasible(불가능 판정했으나 같은 상태의 정확한 오라클에서 구제 가능), false-promise(약정했으나 동일 선언 조건에서 실행 증인이 없음), UNKNOWN 비율, 해 탐색 시간/timeout, 긴급 작지 abandonment, 도크 대기, 운행 및 트랙터/트레일러별 가용 시간. 모두 분자·분모·평가 시점과 외부 id를 함께 보존한다.

## 8. 실제 계산한 소형 과부하 정답지

### 8.1 공통 모형과 가정

이 절은 문헌에서 가져온 자동차 공장의 실측 데이터가 아니라 본 연구에서 설계한 최소 반례이다. 한 대의 공유 트럭, 단일 비선점 투어, 모든 투어의 접근·적재·이동·하역·다음 작업 준비가 고정 길이 p에 포함되고 종료 시 같은 준비 상태로 복귀한다. 원리 검증을 위해 각 외부 작지는 독립 라인 하나와 운송 하나에 일대일 대응하며 release 이후 수요가 존재하고 물자가 없어서 종결 시까지 그 라인이 정지한다. 하류 공정은 순간 완료하는 극한 모형이다. 실제 BOM 동시성과 생산 공정은 §9에서 별도 검증한다. 모든 적재와 법규는 이 작은 사례에서 충족한다고 가정(각 운행은 최대 12틱 안, 시작 전 완전 가용). 외부 q=a=1, 라인 정지 단가 1/tick, 운송 활동단가 1/tick, 재고·통행·고정 임금 등 차등항은 0으로 설정한다. 따라서 단순화된 원 장부는 다음과 같다.

$$
L^{toy}(H)=\sum_e[\min(C_e,H)-r_e]_+
+\sum_{e:C_e\le H}[C_e-d_e]_+
+\mathrm{busyTicks}(H).
$$

첫 항은 독립 라인의 정지 시간 합, 두 번째 종결 지각 비용, 세 번째 활동비이다. 모든 원 장부 항목을 일반 게임에서 0으로 만든다는 제안이 아니다. 실제 판에서 원 임금·연료·감가·재고 등을 그대로 계산한다. 소형 사례는 전 순열로 탐색하였다. 고정 처리시간·독립 작업·단일 트럭에서는 주어진 순서의 earliest-start 스케줄이 정시 작업 수 관점에서 불리하지 않으므로 전체 순열 탐색이 이 모형의 정확 오라클이다. release가 늦은 작업을 순서상 앞에 두는 것은 해당 release까지 의도적 유휴를 허용한다.

### 8.2 사례 A: earliest deadline과 least slack 모두 실패하는 과부하

H=12, 모든 release=0.

| 외부 작지 | r | p | d | 초기 slack d−r−p |
|---|---:|---:|---:|---:|
| A | 0 | 6 | 6 | 0 |
| B | 0 | 2 | 7 | 5 |
| C | 0 | 2 | 8 | 6 |
| D | 0 | 2 | 9 | 7 |

최대 정시 3: B,C,D를 0–6에 끝낼 수 있다. 4개를 모두 끝내려면 총 12틱을 최대 마감 9 이전에 소모해야 하므로 불가능하다. A를 정시 처리하려면 0–6을 전부 예약해야 해서 D를 제외한 다른 작업들까지 모두 정시인 계획은 만들 수 없다. A가 정시인 최대 정시 집합은 A와 C 또는 A와 D를 포함한 2개까지 가능(A 0–6, C 6–8, D 8–10은 D가 지각). 따라서 최대 3을 얻으려면 A의 정시 약정을 유보해야 한다. 그래도 A는 반드시 후행 운송한다.

| 정책 | 순서 / 종결틱 | 정시 | 정지 | 지각 | 활동 | 원 합계 | H=12 미종결 |
|---|---|---:|---:|---:|---:|---:|---:|
| EDF, 원시 LSF | A6,B8,C10,D12 | 1/4 | 36 | 6 | 12 | 54 | 0 |
| 명시적 유보(최대 집합) | B2,C4,D6,A12 | 3/4 | 24 | 6 | 12 | 42 | 0 |
| 나쁜 대조: A 영구 미서비스 | B2,C4,D6,A∞ | 3/4 | 24 | 0 | 6 | 30 | 1 |

정확한 LSF는 실행 가능 후보 중 음수 여유도 허용하며 같은 순서가 나온다. feasibility-filtered LSF는 A 후에 B의 정시 불가능을 알아차리고 C를 먼저 할 수 있어 원시 LSF보다 개선될 수 있지만 A를 먼저 선택하면 최대 3에 도달할 수 없다. C를 6–8, 그 후 B/D 중 후행 순서를 고르는 결과를 별도 팔로 검증한다.

합계 54→42 개선은 정지 감소 12에 의한 것으로, 외부 작업을 버리지 않았다. 42→30의 추가 감소는 오히려 A를 영구 미서비스한 나쁜 대조이다. 미종결 A의 지각 부채 6을 더해도 36이고 운송 활동비를 회피했으므로 보조 부채만으로 모든 부정행위를 판별할 수 없다. 미처리 주문 존재 자체와 실제 후행 종결을 함께 검사해야 한다. 수치 출처: §8.5 자체 재현 코드, 비교 개념 근거 Moore-Hodgson https://arxiv.org/abs/2104.06210 .

### 8.3 사례 A의 유한 horizon 함정

동일 입력에 H=9로 절단한다. 원 납기 코호트는 여전히 네 작지이다.

| 정책 | 정시 | H 내 종결 지각 | 정지 | 활동 | 원 합계 | 미종결 | 지각 부채 B_H | 진단 합계 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| EDF | 1/4 | 1 | 32 | 9 | 42 | C,D | 1 | 43 |
| 명시적 유보, A 진행 중 | 3/4 | 0 | 21 | 9 | 30 | A | 3 | 33 |
| A 미서비스 | 3/4 | 0 | 21 | 6 | 27 | A | 3 | 30 |

위 표의 정지항 계산에는 H 이후 종결은 들어가지 않는다. C의 d=8, H=9이므로 EDF 미종결 지각 부채 1; D는 d=9이므로 0. 유보 팔은 A가 H에서 아직 열려 있어 원 지각비 0이지만 부채 3이다. H=12까지 drain하면 앞 표의 54/42로 다시 돌아가며 A 영구 미서비스는 drain 실패다. **원 장부 점수만 좋은 것으로 채택하지 말아야 한다는 반례**이다. 수치: 자체 계산.

### 8.4 사례 B: 과도한 slack 문턱이 구제 가능한 긴급 작지를 버리는 경우

H=12, release=0. J=(p=2,d=2), B=(p=3,d=6), C=(p=3,d=7). 총 8>7이므로 정시 최대 2; J+B(또는 J+C)와 B+C 모두 정시 최대 집합에 해당한다. J는 slack 0이나 실행 가능하다.

| 정책 | 순서/종결 | 정시 | 정지 | 지각 | 활동 | 원 합계 |
|---|---|---:|---:|---:|---:|---:|
| EDF / 긴급 보호 최대집합 | J2,B5,C8 | 2/3 | 15 | 1 | 8 | 24 |
| 양의 여유만 우선 약정한 배치 후보(가령 δ=0.2, t=0에서 B+C 예약), J 후행 | B3,C6,J8 | 2/3 | 17 | 6 | 8 | 31 |

두 번째 정책은 t=0에서 예약하는 자체 휴리스틱이다. 실행 시작 시 δ 문턱을 다시 체크하는 ESA 알고리즘을 모사한 것이 아니다. δ=0.2는 시연용 임의 값이며 현장 권장 수치가 아니다. 이 사례에서 J를 정시 강제해도 K^\star_{+J}=K^\star=2이고 더 저렴한 해가 있다. 정시율만 보면 두 정책이 동일하지만 긴급 유기가 불필요하고 원 장부가 7 증가한다. 이 경우 정책의 구제 주장을 반증한다. 수치: 자체 계산; 문헌의 상대 slack 전제와 현실 긴급 작업 차이 https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 .

### 8.5 사례 C: 새 정보와 비선점 실행

H=12, A=(r=0,p=4,d=6), U=(1,2,3), B=(3,1,4). 총 7>6이므로 세 작지 모두 정시 불가. 오프라인은 [0,1) 기다린 뒤 U 1–3, B 3–4, A 4–8로 최대 2. 온라인은 t=0에서 A만 볼 수 있다.

| 정책 | 종결 | 정시 | 정지 | 지각 | 활동 | 원 합계 |
|---|---|---:|---:|---:|---:|---:|
| 즉시 출발 EDF/LSF (A 시작 후 비선점) | A4,U6,B7 | 1/3 | 13 | 6 | 7 | 26 |
| 1틱 제한 대기 휴리스틱, U/B가 도착하면 우선 실행, A 후행 | U3,B4,A8 | 2/3 | 11 | 2 | 7 | 20 |

두 번째는 A의 2틱 초기 여유를 사용해 1틱 기다리는 미약정 정책으로 이 입력에서는 오라클에 도달했다. 다른 입력에서 유휴로 손해가 생길 수 있다. A만 있는 대조 입력도 시험한다. 즉시 출발은 C_A=4, 1틱 대기는 C_A=5로 둘 다 정시지만 정지 비용 차이가 난다. 미래 정보를 읽어 A의 시작을 바꾸는 오프라인 해와 정책을 구별한다. 수치: 자체 계산.

### 8.6 독립 재현 코드 (Python 3 표준 라이브러리)

이 보고서의 계산은 JS에서 같은 식의 전 순열을 실제 실행하여 검산했다. 아래는 같은 계산을 재현하기 위한 Python 코드이며 Python으로 별도 실행 검증한 것은 아니다. 입력은 본 보고서가 만든 것으로 외부 데이터 URL은 not found. 외부 문헌 기반은 §4–5에 연결하였다.

~~~python
from itertools import permutations
from math import inf

cases = {
    "A": [("A",0,6,6),("B",0,2,7),("C",0,2,8),("D",0,2,9)],
    "B": [("J",0,2,2),("B",0,3,6),("C",0,3,7)],
    "C": [("A",0,4,6),("U",1,2,3),("B",3,1,4)],
}
plans = {
    "A": ["ABCD","BCDA","BCD"],
    "B": ["JBC","BCJ"],
    "C": ["AUB","UBA"],
}

def evaluate(jobs, seq, H):
    by_id = {j[0]:j for j in jobs}
    t, busy, C = 0, 0, {}
    for name in seq:
        _, r, p, d = by_id[name]
        start = max(t,r)
        t = start+p
        C[name] = t
        busy += max(0,min(H,t)-start)
    cohort = [j for j in jobs if 0 <= j[3] <= H]
    on = sum(C.get(j,inf) <= min(d,H) for j,r,p,d in cohort)
    stop = sum(max(0,min(C.get(j,inf),H)-r) for j,r,p,d in jobs)
    late = sum(max(0,C[j]-d) for j,r,p,d in jobs
               if j in C and C[j] <= H)
    debt = sum(max(0,H-d) for j,r,p,d in jobs if C.get(j,inf)>H)
    open_ids = [j for j,r,p,d in jobs if C.get(j,inf)>H]
    return dict(C=C,on=on,N=len(cohort),stop=stop,late=late,
                busy=busy,raw=stop+late+busy,debt=debt,
                open=open_ids)

def oracle(jobs,H,force_on=None):
    best = -1
    ids = [j[0] for j in jobs]
    due = {j:d for j,r,p,d in jobs}
    for seq in permutations(ids):
        s = evaluate(jobs,seq,H)
        if force_on and s["C"].get(force_on,inf)>min(H,due[force_on]):
            continue
        best = max(best,s["on"])
    return best

for case,jobs in cases.items():
    assert oracle(jobs,12) == {"A":3,"B":2,"C":2}[case]
    for plan in plans[case]:
        print(case,plan,evaluate(jobs,plan,12))
        if case=="A":
            print("truncated",evaluate(jobs,plan,9))
assert oracle(cases["A"],12,"A") == 2
assert oracle(cases["B"],12,"J") == 2
~~~

注意: evaluate의 계획 문자열은 사전 선언된 정책의 결과 순서이며 온라인 스케줄러 자체가 아니다. 사례 C에서 UBA는 첫 release까지 의도적으로 유휴한다. 실제 정책 구현에서는 미래 U/B가 있다는 사실을 읽을 수 없고, 조건부 1틱 대기 규칙을 코드로 고정해야 한다.

## 9. 다단계·정류장·자원 분리용 다음 정답지 [설계, 미실행]

다음 소형 물리 사례는 구현에서 매 정류장 재검증을 강제할 fixture이다. 시간/수량은 시연용 가정으로 실제 법적 적재 한도가 아니다.

| ID | 입력 및 기대값 | 분리 검증 |
|---|---|---|
| S1 적재 접두 위반 | 트레일러 용량 10단위. P_A +6, P_B +5, D_A −6, D_B −5. 첫 두 픽업 이후 11>10으로 불가능. 순서 P_A,D_A,P_B,D_B는 적재만 보면 가능 | 정류장별 용량, pickup-before-delivery, 최종 합계 0으로만 검사하지 않기 |
| S2 트레일러 병목 | 두 트랙터, 호환 트레일러 1대, full-load 독립 투어 2개 p=4,d=4,r=0. 적재 중 교체/공유 금지. 최대 1/2. 트레일러 하나 추가 시 2/2, 트랙터 하나만 추가 시 1/2 | 트레일러 가용성 병목 |
| S3 트랙터 병목 | 한 트랙터, 트레일러 2대, 위와 동일한 투어. 최대 1/2. 호환 트랙터 추가 시 2/2, 트레일러만 추가 시 1/2 | 견인/운전자 자원 |
| S4 도크 병목 | 운송 두 대 동시 도착 t=0, 도크 1개, 하역 2틱씩, d=2. 최대 1/2. 도크 2개로만 변경 시 2/2 | 차량 수 증가가 도크 용량을 늘리지 않음 |
| S5 BOM 동시성 | 작지 E의 A,B 부품 각 1 필요, 도착 후 1틱 생산, d=4. A 도착 1, B 도착 4이면 완료 5로 지각. 두 부품 모두 3까지 입고하면 4 정시 | 개별 운송 정시와 외부 작지 정시 구분 |
| S6 자원 상태·법적 휴식 | 연속 주행 539틱인 EU 기준 운전자, 다음 필수 연속 주행 2틱. 휴식 전에 두 틱 모두 주행하는 후보는 불가. 합법적 휴식·교대 등 실제 판이 허용한 방법으로만 재계획 | 운전자와 차량 상태 분리, 자원 교대 명시 |
| S7 정류장 지연 후 약정 재검증 | 도착 t=3, 계획 서비스 1, 다음 이동 2, 다음 서비스 1, d=7. 최초 계획 C=7. 도크에서 +1 지연되면 잔여 계획 C=8. 약정 실패/재계획 상태를 기록하고 원 d=7 유지 | 매 정류장 이후의 실제 상태 반영, 납기 변경 금지 |

S2–S4는 주어진 자원의 한도와 창으로 상한 증명, 하나 또는 두 개의 병렬 실행 증인으로 하한 증명이 즉시 가능한 최소 사례이다. S1·S5–S7은 논리적 테스트이며 최대 정시 집합의 대규모 계산 사례가 아니다. 실제 3차원 적재 및 축하중 계산의 공개 동등 엔진 정답지: not found. 근거 모델: https://link.springer.com/article/10.1007/s10100-020-00690-w ; https://arxiv.org/abs/2202.01256 ; https://developers.google.com/optimization/routing/pickup_delivery ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 .

자원 기여를 비교할 때는 제약을 제거해 얻은 수치를 실제 정책 개선과 혼동하지 않는다. 동일 시드·동일 외부 수요에서 트랙터 수, 트레일러 수, 도크 수, 화물 수량 중 하나씩 변화시키는 별도 민감도 팔을 둔다. 예를 들어 K^\star(v+1,z)-K^\star(v,z), K^\star(v,z+1)-K^\star(v,z)와 원 장부 차이를 각각 기록한다. 상호작용은 K(v+1,z+1)-K(v+1,z)-K(v,z+1)+K(v,z)로 구분한다. 실제 판에서 추가 자원 비용도 원 단가로 포함한다. 이는 인과 실험 설계 제안이며 OEM의 계수 추정값이 아니다.

## 10. TAKT 배포 전 반증 중심 실험 계약

### 10.1 1단계: 계측만 추가

기존 정책 출력을 바꾸지 않고 다음을 남긴다: t, 공개 정보 hash, 원 외부 작지 id/due/q, 트랙터·운전자·트레일러·화물 상태, 다음 정류장, 약정 집합, 잔여 하한/계획시간/버퍼/여유, candidate/deferred/committed, 이유 코드, 낙관 하한 근거, 검증 결과 및 시간, 실제 종결, 정지/지각 비용 발생 이벤트. 상태 저장·복원 시 동일 입력에 동일 결정을 재현하는지 확인한다. 프로젝트의 상태 복원 가능성은 내부 문서의 잠정 보고이며 독립 소프트웨어 검증은 not found.

### 10.2 2단계: 소형 고정 정답지와 그림자 비교

§5의 adversarial families, §8의 A/B/C, §9의 S1–S7을 작은 exact solver 또는 열거로 판정한다. baseline/P1–P5의 정책 실행 기록을 동일 오라클과 비교한다. 새 정책이 현행 디스패치에 영향을 주지 않는 그림자 모드에서 true/false feasibility와 급한 작지 구제 후보를 계측한다. exact solver는 time-limit에 도달하면 unknown, 최적 bound가 일치해야 maximum feasible cohort로 판정한다.

### 10.3 3단계: 전체 판 짝 실험

Leipzig 및 기타 판의 수요·차량·재고·경로·장부·제약·동일 시드를 먼저 봉인한다. 기존 사전 등록 판정 계약의 원 총비용 비열등/개선 기준, OTIF margin, 신규 법 위반 금지, 신규 blocked work order 금지를 유지한다. 수치 계약값은 제공 자료에 명시되지 않았으므로 not found이며 임의 설정하지 않는다. 동일 시드라도 정책이 RNG 호출순서를 바꿀 수 있으므로 수요·장애·외생 여행시간 등의 난수는 사건 id/독립 스트림으로 고정하는 방식을 권고한다. 실제 엔진이 제공하는 랜덤 스트림 구현은 not found.

시드 s에서 baseline 및 후보의 원 비용을 L_{0s},L_{1s}, 정시율을 O_{0s},O_{1s}라 두고

$$
\Delta L_s=L_{1s}-L_{0s},\qquad
\Delta O_s=O_{1s}-O_{0s}.
$$

비용의 상대차를 쓸 때는 L_{0s}>0인 경우 (L_{1s}-L_{0s})/L_{0s}로 정의한다. 평균 짝 차이, 시드별 분포와 불확실성 구간, 판별 결과를 함께 보고하며, 판/부하 구간/지각 코호트별 결과를 숨기지 않는다. 짝 비교의 원칙은 프로젝트 입력(00-PROJECT-BRIEF.md; 공개 URL not found)에 따른다. 합격 표본 수 및 통계적 margin은 사전 계약을 그대로 참조하며 이 보고서에서 새 수치를 결정하지 않는다.

부하 구간은 요청량 임의 배율만으로 정의하지 말고 오라클로 모두 정시 가능/일부만 가능/불가능을 구분한다. 일반 대형 판은 최적 증명 곤란 시 상·하한 및 미확정 상태를 공개한다. 동일 외부 수요의 정시 최대값을 이론적으로 보장할 수 없으면 '확인된 구제'와 '추정 구제'를 분리한다.

### 10.4 즉시 반증 조건

| 조건 | 판단 |
|---|---|
| 외부 id/q/d/r/BOM 변경 또는 원 정시율 분모 감소 | 실패, 다른 문제를 풀었음 |
| 미종결 주문 지각 누락만으로 비용 개선 | 정책 효과로 인정하지 않음 |
| 유보 후 재시도 없이 영구 미서비스 | 실패(원 의무 위반); B_H가 작아도 통과 금지 |
| 시간 초과를 물리적 infeasible로 라벨 | 실패, 가능성 오판 |
| 구제 가능한 긴급 작업을 포함하는 동등/우월 정시·비용 해가 있는데 무이유로 버림 | 실패, 사례 B와 같은 false negative |
| 약정이 기존 자원 예약·비선점·법규를 침해 | 실패 |
| 선점 허용/도크 무한/부품 요구 완화로만 개선 | 제약 변경 대안으로 분리, 본 정책 성과 아님 |
| 오라클보다 좋은 정시 수 | 오라클/단위/분모/시계/제약 오류를 조사 |
| 미래 release 또는 seed 결과를 정책에 노출 | 온라인 비교 무효 |
| 원 장부는 우수하지만 drain에서 비용 급증 또는 미종결 잔류 | 숨은 거절 의심, 별도 분석 후 미채택 |

**최종 판정**: Slack-aware admission은 과부하에서 약정 불가능·현재 경합으로 유보·구제 가능을 구분하는 구조로 유망하다. 구현 우선순위는 ① 정확한 하한과 정류장별 feasible witness ② 외부 작지 보존·종료 부채 감사 ③ 제한된 후보군 최적화와 기존 약정 보호 ④ 작은 오라클에서 반증 ⑤ 대형 판의 원 장부 짝 평가이다. 논문 경쟁비는 모델 외삽하지 않는다. 직접 게임 실행, δ 보정, 지역별 물류 수치의 검증된 개선률 및 특정 OEM의 약정 운영 규칙: not found.

## 11. 권고–근거 URL 대응표 (최종)

| 권고 ID | 채택할 구조 또는 검증 | 근거 유형 | 근거 URL (전문/공식 원문) |
|---|---|---|---|
| R1 | release/deadline/처리시간/여유·약정의 기호 분리 | 확립된 모델, 자체 물류 확장 | https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 |
| R2 | 도착 즉시 정시 보증하지 않고 실행 가능성·자원 예약 확인 후 내부 약정 | 선점 비가중 불가능성·가능성 정리, 제안 | https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://doi.org/10.1145/3569582 |
| R3 | slack 기반 초기 필터와 예약 버퍼, 음수 하한만 확정 불가능으로 판정 | 논문 여유 정의 및 자체 안전 필터 | https://www.uni-bremen.de/fileadmin/user_upload/fachbereiche/fb3/infcon/CSLog/Publications/feberle/EberleMS_ESA2020.pdf ; https://developers.google.com/optimization/scheduling/job_shop |
| R4 | EDF/LSF/명시 유보를 분리 비교, 정시 집합 오라클 사용 | EDF 전제, Moore-Hodgson 제한 모형, 자체 반례 | https://epubs.siam.org/doi/10.1137/S0097539792236882 ; https://doi.org/10.1002/nav.3800210113 ; https://doi.org/10.1287/mnsc.15.1.102 ; https://arxiv.org/abs/2104.06210 |
| R5 | 비선점·가중·다자원 문제에 선점 경쟁비 전이 금지 | 확립, 자체 비선점 반례 | https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://arxiv.org/abs/1904.06150 ; https://doi.org/10.1145/3350755.3400271 ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2024.32 |
| R6 | 약정 시점과 가중치 적대적 입력을 테스트 | 원 논문의 lower-bound 생성식, 정수 파생 입력 | https://link.springer.com/article/10.1007/s10107-020-01469-2 (§6) ; https://arxiv.org/abs/1507.00773 |
| R7 | 트랙터·트레일러·화물 및 매 정류장 적재/시간창 검사 | 모델·공식 구현, 소형 fixture | https://link.springer.com/article/10.1007/s10100-020-00690-w ; https://developers.google.com/optimization/routing/pickup_delivery ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |
| R8 | ICAPS 동적 실험기와 Li & Lim 정적 기하/시간창 레퍼런스 | 공개 데이터·코드 | https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ |
| R9 | 제약·데이터·목표를 동결하고 완화는 별도 팔로 표시 | 독립 재현 연구의 비판 및 자체 규칙 | https://link.springer.com/article/10.1007/s12293-025-00462-6 |
| R10 | 유보한 외부 주문도 끝까지 보존, 원 장부+별도 지각 부채+drain | 내부 장부의 자체 대수적 진단; 전량 완료 공개 선례 | 프로젝트 00-PROJECT-BRIEF.md (공개 URL not found); https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition |
| R11 | exact solver/전 순열로 최대 정시 수·긴급 강제 포함 검사 | 공개 solver 모델링 및 자체 계산 | https://developers.google.com/optimization/scheduling/job_shop ; https://developers.google.com/optimization/routing/penalties ; https://github.com/google/or-tools ; §8 자체 생성 데이터(외부 URL not found) |
| R12 | 원 장부·동일 수요·시드·법규 및 기존 판정 계약으로 전 판 평가 | 프로젝트 계약에 대한 적용 제안 | 프로젝트 00-PROJECT-BRIEF.md (공개 URL not found); https://link.springer.com/article/10.1007/s12293-025-00462-6 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |
