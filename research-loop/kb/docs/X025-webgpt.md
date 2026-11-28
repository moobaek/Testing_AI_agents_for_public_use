---
id: X025-webgpt
question_id: X025
domain: logistics
source: webgpt
title: 광역 운송시간의 상관과 꼬리 위험
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #1 — 같은 도로망을 쓰는 차량들이 동시에 늦어지는 위험을 과소평가하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X025 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X025 연구 보고서 — 밀크런 통행시간의 시공간 공동충격과 신뢰도 검증

- 조사일: 2026-11-28
- 대상: TAKT 자동차 부품 조달 물류 이산사건 시뮬레이터
- 질문: 링크별 독립 통행시간 추출 대신 출발시각에 조건부인 주변분포와 도로 회랑의 공동충격을 어떻게 표현하고, 보류한 혼잡일로 검증할 것인가?
- 조사 방식: 일반 채팅에서 웹 검색 및 공개 원문 열람. Deep Research 미사용. 미국 연방 규정, FHWA 원자료 설명·성과보고서, 호주 공식 기술연구, 학술논문, 데이터 제공기관의 스키마 및 라우팅 API 문서를 교차 확인했다.
- 근거 상태: [확립] 규정·수학적 정의 또는 직접 관측된 해당 표본의 결과; [관행/방법] 출처가 제시하는 모델링·측정 방법; [제안] TAKT에 맞춰 본 보고서가 설계한 모형·검정·구현 규약; [한계] 확인되지 않았거나 표본 밖으로 일반화할 수 없는 사항. 'not found'는 이번 조사에서 찾거나 검증하지 못한 증거이며, 세계 어디에도 존재하지 않는다는 뜻은 아니다.

## 0. 결론 및 채택 의견

**권고: 출발시각·도로 등급별 조건부 분위수 + 판 전체/회랑/링크에 걸친 지속적인 공통인자 + 독립 잔차를 사용하는 통행시간 모형을 도입하되, 실제 혼잡일 재생을 먼저 정답 대용으로 확보하라. 독립 추출은 삭제하지 말고 동일 주변분포를 갖는 대조군으로 유지한다.**

| 질문 | 결론 | 근거 및 지위 |
|---|---|---|
| 링크를 독립적으로 추출해도 되는가? | 일반 가정으로 채택하면 안 된다. 실제 도로에서 시공간 의존이 관측되었다. 다만 모든 링크의 상관이 양수인 것은 아니다. | Guo 등(2020), https://www.nature.com/articles/s41598-020-68810-9 ; Ermagun 등(2017), https://doi.org/10.1371/journal.pone.0176853 |
| 상관계수 하나로 충분한가? | 아니오. 시간대, 방향, 거리, 도로 종류, 우회 가능성, 공통 교통 상태에 따라 달라지므로 조건화가 필요하다. | ATAP(2022), https://www.atap.gov.au/sites/default/files/documents/november-2022-atap-road-reliability-measurment-research-report_arrb-correction.pdf |
| TTTR은 상관계수인가? | 아니오. 95분위 통행시간/50분위 통행시간이다. 지연 폭의 척도이지 동시 발생 확률의 척도가 아니다. | 23 CFR §§490.611–613, https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-F |
| Amazon 행렬로 공동충격을 학습할 수 있는가? | 행렬은 역사적 실현시간의 평균이며 실제 한 운행의 각 구간 진입·퇴출 시계열이 아니다. 경로 계획에는 사용 가능하나 혼잡일 동시 지연 정답으로 사용할 수 없다. | Merchán 등(2022 온라인), https://doi.org/10.1287/trsc.2022.1173 ; https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md |
| 해외 계수를 그대로 이식할 수 있는가? | 구조와 지표 정의만 우선 이식. 독일·체코·일본·한국·미국 각 판의 계수는 현지 자료로 별도 추정. | ATAP(2022) 및 FHWA(2019 관측), https://ops.fhwa.dot.gov/publications/fhwahop20073/ch2.htm ; 현지 보정은 본 보고서 제안 |
| 바로 채택 판정이 가능한가? | 모형 설계는 가능하지만 현지 실측, 보류일 재생 및 사전 허용오차 판정은 미수행. 실측 검증 완료로 표시하면 안 된다. | 본 보고서의 조사 범위와 한계 |

[가정] 사용자 제공 설정: 1틱=30초, Leipzig 기준 한 판 24,780틱(약 8.6일, 프로젝트 브리프 00-PROJECT-BRIEF.md), 허브·상류 부품 공장·조립 공장, 유한 지평, 동일 시드 짝비교. 판은 실제 지리에서 영감을 얻은 모형이지 현지 교통 실측을 이미 반영했다는 의미가 아니다. 기존 장부는 정지 비용, 종료 시 작지 지각 비용, 운전·연료·감가·재고 비용을 포함한다. 본 연구는 장부를 바꾸지 않고 교통 입력의 타당성을 먼저 검사하는 설계 연구다. 공개 원문에 없는 현지 수치를 창작하지 않는다. 프로젝트 사실의 출처는 사용자 제공 맥락과 내부 프로젝트 브리프이며 공개 URL: not found.

## 1. 무엇을 관측할 것인가: 출발시각의 정보, 링크, 회랑, 도착

### 1.1 상태와 경계

[확립] 통행시간은 두 지점 간 이동에 걸리는 시간이며, 실제 이동과 교통신호·혼잡 등에 의해 도로 위에서 정지한 시간도 포함한다. GPS, 검지기, 번호판 매칭 등으로 측정할 수 있다. FHWA, Does Travel Time Reliability Matter? (FHWA-HOP-19-062), https://ops.fhwa.dot.gov/publications/fhwahop19062/whatis.htm .

[제안] 밀크런의 도로 링크는 방향이 있는 물리 도로 구간이다. 공장 i→공장 j의 OD(출발지–도착지) 간선은 여러 도로 링크의 합성 경로일 수 있으므로 이를 동일 개념으로 두지 않는다. 회랑(corridor)은 방향·공간·병목을 공유하는 도로 링크의 집합이다. 물류 차량의 공장 간 여행과 공장의 도크/게이트 서비스 이벤트를 분리한다. 회랑 중첩은 실제 도로 링크/병목 중첩으로 결정하며 단순히 두 OD의 끝점이 같다는 이유만으로 동일한 충격을 부여하지 않는다. 근거: Guo, Wallace & Kaut(2019), INFORMS Journal on Computing 31(4):654–670, https://doi.org/10.1287/ijoc.2019.0906 ; FHWA 통행시간 측정 정의 위 URL.

| 기호/필드 | 정의 | 단위/주의점 |
|---|---|---|
| e, c | 방향 도로 링크 ID, 회랑/병목 ID | 네트워크 버전 포함 |
| L_e | 도로 링크 길이 | km 또는 m, 통일 |
| t | 진입시각, 절대 물리 시간 | UTC 초; 현지 날짜·시각·요일 별도 |
| d, h(t), b(t) | 현지 날짜, 시간대 구분, 물리 시간 슬롯 | 시간대는 현지시각, 슬롯은 UTC 연속축 |
| T_e(t) | t에 링크 진입한 차량의 실현 도로 통행시간 | 초 |
| T_e^ref | 별도 정의한 기준(예: 자유류) 시간 | 초, 산정 근거 보존 |
| D_e(t) | T_e(t)-T_e^ref, 도로 지연 | 초, 음수 허용 여부 명시; 양의 초과만 쓰면 max(0,D_e) |
| M_ij | 계획/예측 OD 통행시간 행렬 | 초; 실현 T와 분리 |
| P_ij | OD별 후보 방향 링크 경로 | 링크 ID 순서 |
| X_e(t) | 시간대·요일·차종·도로 등급·알려진 날씨/공사/교통 상태 등 | 출발 당시 이용 가능 여부와 관측시각 명시 |
| I_t | 정책이 시각 t에 알 수 있는 정보집합 | 미래 실현값 제외 |
| A_j | 차량이 공장 j에 도착한 시각 | 초 또는 틱; 게이트/도크/하역완료를 별도 필드 |
| W_j, S_j, B_j | 도크 등 대기, 서비스, 별도 운전자 휴식시간 | 초; 중복 집계 금지 |
| N_j | 납품 약속 시각(도로 도착 또는 수령완료 기준 중 사전 지정) | 초/틱 |
| D_c(d,b) | 회랑의 지연 관측량 | 초/km 또는 초, 정의에 따라 구분 |

회랑 지연의 계측 예(제안): 동일 날짜·슬롯의 관측 평균 링크 통행시간을 Y_e,d,b라 하고, 방향 회랑 내 중복되지 않는 구간의 길이를 이용하여

$$
D_c(d,b)=\frac{\sum_{e\in c}(Y_{e,d,b}-T_e^{ref})}{\sum_{e\in c}L_e}
$$

로 정의할 수 있다(초/km). 분자는 도로 구간별 평균의 합이며 실제 한 차량이 연속 주행한 실현 회랑 지연과는 다르다. 해당 슬롯에 결측 링크가 있으면 공통 관측 구간에 대한 별도 커버리지 또는 결측 처리를 보고한다. 회랑 전체 차량 실현 지연은 GPS 경로 재구성으로 별도 측정한다. FHWA의 관측/기준시간 구분 및 길이당 지연 개념을 참조한 제안: https://ops.fhwa.dot.gov/publications/fhwahop20073/appendix_a.htm .

### 1.2 출발 정보와 미래 실현값의 분리

[제안] 차량의 의사결정 당시 계획은 조건부 분포를 사용한다.

$$
\widehat{F}_{e,t}(x)=\Pr(T_e(t)\le x\mid \mathcal I_t),\qquad
Q_{e,t}(p)=\inf\{x:\widehat{F}_{e,t}(x)\ge p\}.
$$

계획 ETA에는 Q(0.5), Q(0.9), Q(0.95) 등 목적에 따라 선택한 분위수를 기록한다. 실제 실행기는 동일한 교통 세계에서 t에 맞는 실현시간을 제공한다. 보류일의 미래 혼잡 정보는 실행기만 읽을 수 있고 배차에는 그때까지 관측된 정보만 준다. 해당 미래를 완전히 아는 oracle은 진단 상한 비교군으로만 표기한다. 교통 상황을 모르는 정책, 현재 상황 관측 정책, 단기 예측 정책은 각각 다른 정보 계약으로 비교한다. Guo 등(2019)의 시나리오·출발시간에 따른 목적함수 평가 방법이 배경이다: https://work.michalkaut.net/papers_etc/GuoEtAl2019.pdf .

### 1.3 연속 경로의 시간 재귀

[확립/제안] 출발시각을 반영한 링크 주행 모델에서는 뒤 링크가 앞 링크 통과에 의해 결정되는 시각에서 평가되어야 한다. 경로 P=(e_1,...,e_m), 최초 출발 t_0에 대해

$$
t_k=t_{k-1}+T_{e_k}(t_{k-1}),\qquad
T_P(t_0)=t_m-t_0.
$$

공장 방문 k 이후 다음 출발시각은 도로 도착시각에 대기·서비스·별도 휴식을 더한 값이다.

$$
t^{dep}_{k+1}=A_k+W_k+S_k+B_k.
$$

휴식이 도크 대기와 실제로 동시에 충족되는 경우에는 이벤트의 합집합 시간을 사용하여 이중 가산하지 않는다. 차량 유형·운행 규칙은 판의 기존 법적 제약으로 처리한다. Guo 등(2019)의 경로 평가에서는 고객 간 출발시간, 해당 시나리오의 속도, 취급/대기시간에 따라 이후 시간을 갱신한다. https://doi.org/10.1287/ijoc.2019.0906 . 시간 의존 VRP의 별도 기초문헌: S. Ichoua, M. Gendreau, J.-Y. Potvin(2003), Vehicle dispatching with time-dependent travel times, European Journal of Operational Research 144:379–396, https://doi.org/10.1016/S0377-2217(02)00147-9 (Guo 등의 참고문헌에 수록; 본 보고서에서는 원문 미확인).

[제안] 짧은 링크에 진입시각 고정 T를 쓰는 MVP와, 긴 링크에 속도장을 적분하는 방식을 구분한다. 후자의 시간은 다음 식으로 정의한다(속도 m/s, 길이 m).

$$
T_e(t)=\inf\left\{s\ge 0:\int_t^{t+s}v_e(u)\,du\ge L_e\right\}.
$$

양의 동일 속도장을 공유할 때 순서 보존(FIFO)이 성립한다. 진입시각별 독립적으로 바꾼 여행시간 표에서 t+T_e(t)가 감소하면 단일 차선 통로를 추월하는 것과 같은 인공 현상이 발생할 수 있으므로 필요 시 FIFO를 강제하고 재검증한다. 다차선 개별 차량 추월까지 일률적으로 금지한다는 뜻은 아니다. 30초 이벤트 엔진에서는 내부 실수초를 누적한 뒤 도착 이벤트에 올림을 적용하는 방법을 권고하며, 매 짧은 링크를 독립적으로 올림할 때 발생하는 누적 편향을 피한다. 이는 본 보고서의 구현 선택이다.

## 2. 수학적 모형 — 조건부 분위수와 공통인자 샘플링

### 2.1 독립 추출의 정확한 의미와 오류의 방향

[확립: 수학적 항등식] 고정된 경로와 외생적으로 고정한 각 링크 진입시각에서 X_i=T_ei(t_i)라고 하면

$$
\operatorname{Var}\left(\sum_i X_i\right)
=\sum_i\sigma_i^2+2\sum_{i<j}\rho_{ij}\sigma_i\sigma_j .
$$

양의 공분산이 우세하면 독립모형은 경로 합의 분산을 작게 만든다. 실제 배차는 진입시각이 확률적으로 이동하므로 이 식을 동적 경로에 대한 고정계수 계산기로 쓰지 말고 시나리오 재귀 실행으로 검증한다. ATAP(2022), Road Reliability Measurement – Research Report, §3.2/부록 A4에서 링크 간 상관을 이용하는 경로 변동성 모델을 분석한다. https://www.atap.gov.au/sites/default/files/documents/november-2022-atap-road-reliability-measurment-research-report_arrb-correction.pdf .

[수학적 예시, 실측치 아님] 두 트럭의 지각사건 L_1,L_2가 각각 5%의 확률이라 가정하면 독립일 때 공동 지각은 0.05×0.05=0.0025(0.25%)이다. 같은 사건이 두 트럭에 완전히 공유된다면 공동 지각은 0.05(5%)로 20배가 된다. 단, 적어도 한 대가 지각할 확률은 반대로 독립 9.75%, 완전 공유 5%이다. 따라서 모든 종류의 위험을 독립이 무조건 과소추정한다고 주장할 수 없다. 실제로 필요한 것은 필요한 부품들이 함께 늦는 사건, 동시 부족, 최대 지연, 그리고 공장별 정지 비용 등 운영 목적에 맞는 공동분포다. 위 숫자는 확률식으로 도출한 반례이지 TAKT·FHWA의 관측값이 아니다. 개념적 배경: https://doi.org/10.1287/ijoc.2019.0906 ; https://doi.org/10.1371/journal.pone.0176853 .

### 2.2 주변분포: 조건부 분위수 회귀

[확립] Roger Koenker & Gilbert Bassett Jr.(1978), Regression Quantiles, Econometrica 46(1):33–50, https://doi.org/10.2307/1913643 ; 저자 논문 사본 https://people.eecs.berkeley.edu/~jordan/sail/readings/koenker-bassett.pdf . Roger Koenker & Kevin F. Hallock(2001), Quantile Regression, Journal of Economic Perspectives 15(4):143–156, https://doi.org/10.1257/jep.15.4.143 . 분위수는 평균과 달리 조건부 분포의 꼬리를 직접 겨냥하는 통계량이다.

[제안] 교통량, 시간대, 방향, 요일/휴일, 차량 종류, 도로 종류, 관측된 사건 또는 날씨, 거리 등을 입력으로 하여 링크별 조건부 분위수 함수 Q_e(p|x)를 적합한다. 데이터가 얇으면 지역×도로 등급×시간대의 계층적 공유를 이용하고, 링크별 편차는 보정한다. 첫 MVP는 비모수 셀별 경험분위수/규제화된 선형 분위수 회귀로 충분히 시작할 수 있으며, 데이터가 검증되지 않은 상태에서 신경망의 복잡성을 늘리지 않는다.

$$
Q_e(p\mid x)=\inf\{y:F_e(y\mid x)\ge p\},\quad 0<p<1,
$$
$$
\hat\beta_p=\arg\min_\beta\sum_n w_n\ell_p(y_n-x_n^\top\beta),\quad
\ell_p(u)=u(p-\mathbf1\{u<0\}).
$$

기호: y_n은 실측 통행시간[초], x_n은 조건 벡터, w_n은 사전에 정의한 품질/가중치(무차원), p는 분위수 수준, β_p는 회귀계수, u는 잔차[초]. 통행시간의 양성을 위해 log(T/T_ref) 등 무차원 로그비에 적합하고 역변환할 수도 있다. 자유류 T_ref를 물리적 최솟값으로 간주하는 것은 별도 근거 없이는 금지한다.

- 경험분포를 보유하면 가장 간단한 역누적분포 표를 사용한다.
- 제안 분위수 격자: 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95, 0.99. 이는 관측된 교통 수치가 아닌 시작 설계다. 데이터 부족 시 꼬리 분위수는 not found/insufficient로 표기하고 경험 범위를 벗어난 수치는 검증된 것으로 보지 않는다.
- Q(p) 단조 증가를 강제한다. 분위수 간 교차는 정렬/단조 적합 후 별도 보류 검증한다. 표를 보간하더라도 꼬리 지지집합, 상·하한, 결측과 폐쇄를 명시한다.
- 조건 입력의 관측시각(as-of)을 보존한다. 동시간대의 모든 링크 상태를 알고 있다고 가정하여 미래 값을 사용하는 데이터 누출을 피한다.
- 평균 통행시간이 있는 행렬만으로는 분산과 Q_0.95가 식별되지 않는다.

교통 응용 예(방법, 본 보고서는 저널 초록까지 확인): Linchao Li, Bin Ran, Jiasong Zhu, Bowen Du(2020), Coupled application of deep learning model and quantile regression for travel time and its interval estimation using data in different dimensions, Applied Soft Computing 93:106387, https://doi.org/10.1016/j.asoc.2020.106387 . 이 논문이 TAKT의 최적 알고리즘이나 계수 범위를 확정하는 것은 아니다.

### 2.3 시공간 공동충격: 최소 차원 공통인자 Gaussian copula

[관행/근거] Guo, Wallace & Kaut(2019)의 연구는 시간과 공간에 의존하는 링크 속도의 시나리오를 만들어 차량 경로 목적을 평가한다. 수만 변수의 고차원 상관행렬을 임의 구성하는 어려움, 일부 관계만 이용한 시나리오 생성, 평가 안정성을 다룬다. https://doi.org/10.1287/ijoc.2019.0906 ; 저자 공개 본문 https://work.michalkaut.net/papers_etc/GuoEtAl2019.pdf . 해당 논문의 copula 기반 시나리오가 아래 TAKT 인자식 그 자체라는 주장은 하지 않는다.

[제안: 명시적 구성] 같은 날짜, 회랑, 시간 슬롯을 사용하는 모든 트럭이 같은 잠재 교통장을 읽도록 한다. 서로 독립인 표준정규 혁신으로 구성한 일별 인자 G_d, 회랑별 지속 인자 F_c,b, 링크별 지속 인자 H_e,b를 두고, (추가로 필요하면 상류/도시 공통인자를 확장) 다음과 같이 구성한다.

$$
G_d\sim N(0,1),\qquad
F_{c,b}=\phi_cF_{c,b-1}+\sqrt{1-\phi_c^2}\,\eta_{c,b},
$$
$$
H_{e,b}=\psi_eH_{e,b-1}+\sqrt{1-\psi_e^2}\,\xi_{e,b}.
$$

F,H는 정상 초기값 N(0,1), 혁신 η,ξ는 서로 독립 표준정규. |φ_c|,|ψ_e|<1인 정상 AR(1) 형태를 우선 제안한다. 실제 데이터로 느린/빠른 충격 또는 계절 상태가 필요한지 판단한다.

$$
Z_{e,b}=a_eG_{d(b)}+\sum_c\lambda_{ec}F_{c,b}
+\sqrt{1-a_e^2-\sum_c\lambda_{ec}^2}\,H_{e,b}
$$
$$
a_e^2+\sum_c\lambda_{ec}^2\le1,\qquad
U_{e,b}=\Phi(Z_{e,b}),\qquad T_e(t)=Q_e(U_{e,b(t)}\mid X_e(t)).
$$

- G는 판/지역 공통의 일별 환경, F는 회랑 수준의 병목, H는 회랑으로 설명되지 않는 링크 고유 변동이다. 모두 무차원이며 Φ는 표준정규 CDF다.
- a_e와 λ_ec는 무차원 적재량. 링크-회랑 그래프가 연결된 경우에만 λ를 허용한다. 회랑별 충격을 독립 가정하는 최소형이며 회랑끼리 의존하는 잔차가 관측되면 지역 인자·추가 공동인자로 확장한다.
- a_e, λ_ec, φ_c, ψ_e의 시간대/지역/도로별 실제 수치: not found(대상 판 실측 미확보).
- 이 구성에서는 정해진 e,b에서 Z가 표준정규이고 U가 균일분포이므로 고정 조건의 주변분포를 유지한다. 다만 실현 교통을 이미 관측한 정책이 선택한 진입시각은 내생적일 수 있으므로 실제 표본의 주변분포는 별도 검증한다.
- 도로를 공유한 두 차량이 같은 슬롯에 들어갈 경우 공통 교통시간을 받는 것이 이 MVP의 의도다. 실제 차량 간 차이는 필요 시 차량·통과별 잔차를 추가하고 기존 잔차 분산을 재분배한다. 독립 차량 잔차를 무제한 더해서 목표 주변분포를 훼손하지 않는다.
- 실제 도로에 동일한 날짜·슬롯·링크 지연 상태가 한 번만 존재해야 한다. 트럭별로 F를 새로 뽑아서는 안 된다. 회랑을 여러 번 통과한 경우에도 시간 슬롯에 해당하는 지속 인자를 읽는다.

서로 다른 링크 e,f에 대해 같은 날짜, 시간 간격 k≥0일 때 고정 적재량 아래에서

$$
\operatorname{Cov}(Z_{e,b},Z_{f,b+k})
=a_ea_f+\sum_c\lambda_{ec}\lambda_{fc}\phi_c^k.
$$

같은 링크라면 추가로 (1-a_e²-Σλ_ec²)ψ_e^k를 더한다. 날짜가 다르고 G를 독립으로 설정하면 일별 항은 사라진다. 인자 적재량은 같은 방향 공통 지연에서 양수일 수 있고 우회로의 음의 잔차 의존이 확인되면 부호 또는 추가 인자를 검토한다. 잠재정규 상관과 실제 통행시간 Pearson 상관은 일반적으로 다르다. 이 수식은 위 가정으로부터 계산한 공분산이지 문헌의 수치 추정 결과가 아니다. 모형의 인자 표현은 PSD 상관 구조를 구성한다. 배경: https://doi.org/10.1287/ijoc.2019.0906 ; https://doi.org/10.1371/journal.pone.0176853 .

[대안: 데이터 기반 보류일 재생] 같은 날짜·회랑·시간대의 벡터를 통째로 추출하거나, 연속된 날짜 블록을 추출해 관측된 링크들에 동시 적용한다. 개별 링크나 시간 슬롯을 따로 섞지 않는다. 이동 시간대를 유지할 수 있고, 경험적으로 관측된 극단 사건을 보존할 수 있다. 단, 표본에 없던 사건 및 관측되지 않은 링크로의 일반화는 검증되지 않는다. 블록 재표본화 방법의 근거: H. R. Künsch(1989), The Jackknife and the Bootstrap for General Stationary Observations, Annals of Statistics 17(3):1217–1241, https://doi.org/10.1214/aos/1176347265 . 적용할 블록 길이 및 일별 비정상성 처리는 TAKT 연구 설계다.

### 2.4 Gaussian 꼬리 한계, 사건 혼합과 t-copula

[확립/방법] 두 성분의 비퇴화 Gaussian copula는 상위 꼬리의 점근적 의존계수가 0이다. 반면 자유도 ν의 t-copula는 양의 상관만이 아니라 공동 스케일 변동으로 극단 동시 발생을 표현할 수 있다. 상위 꼬리의존계수 정의 및 이변량 t-copula 식은

$$
\lambda_U=\lim_{u\uparrow1}\Pr(U_2>u\mid U_1>u),
$$
$$
\lambda_U^{t}=2\,t_{\nu+1}\left(-\sqrt{\frac{(\nu+1)(1-\rho)}{1+\rho}}\right).
$$

여기서 t_{ν+1}은 자유도 ν+1인 Student t CDF, ρ는 copula의 상관 모수(−1<ρ<1)다. 근거: Stefano Demarta & Alexander J. McNeil(2005), The t Copula and Related Copulas, International Statistical Review 73(1):111–129, https://doi.org/10.1111/j.1751-5823.2005.tb00254.x . 저널 초록 및 서지 확인, 직접 원문 열기 403 제한이 있었음.

[제안] Gaussian 모형이 보류일의 95/99분위 동시 초과를 재현하지 못하면 t-copula 또는 명시적 사건 상태(사고, 공사, 기상, 통행 차단)의 지속시간과 영향 구간을 학습한다. t-copula 샘플링의 예는 공동 W~χ²_ν에 대해 Z/√(W/ν)를 생성하고 t_ν CDF로 변환하는 것이다. 같은 날짜/회랑 사건 그룹에 W를 공유하는 범위를 명시한다. 이 경우 ρ=0만으로 독립 대조군을 만들 수 없으므로 독립 대조군은 별도의 균일 난수/독립 스케일을 사용한다. t-copula의 자유도나 사고 발생률을 근거 없이 선택하지 않는다. 보류 결과 없이 Gaussian, t, 사건 혼합 중 최종 승자를 지정할 수 없다. 공통사건을 이미 Q에 포함한 경우 다시 동일 사건 지연을 단순 가산하면 이중 반영될 수 있다. 사건 조건부 분포와 혼합 비율을 명시적으로 결합해야 한다.

### 2.5 추정 절차와 식별성

[제안] 학습 데이터의 날짜별 동시 관측 벡터를 만든 뒤 시간대/요일/차종의 주변분포를 먼저 적합하고 잔차 의존을 추정한다. 모델링 선택 근거: Guo 등(2020)의 시공간 상관/편상관 분석 https://www.nature.com/articles/s41598-020-68810-9 ; Ermagun 등(2017)의 시간 추세 제거 https://doi.org/10.1371/journal.pone.0176853 ; Guo 등(2019)의 시나리오 생성 https://doi.org/10.1287/ijoc.2019.0906 .

1. 방향별 지도 매칭, UTC/현지시각 정규화, 데이터 버전·관측 유형·차종과 커버리지 기록.
2. 날짜를 먼저 train/validation/test로 나눈다. 동일 날짜의 링크를 랜덤 분할하면 안 된다.
3. 학습 셀의 경험 CDF 또는 분위수 모형을 적합한다. 잠재 분위수 잔차 u=F_e(y|x), z=Φ⁻¹(u)를 산출한다. 동률/이산 자료에는 중간순위 또는 랜덤화 PIT를 사용하고 0,1 수치 특이점을 처리한다. 검증 데이터로 CDF를 재적합하지 않는다.
4. 동시에 관측된 날짜·슬롯에서 z의 링크 간 상관, 거리별 상관, 방향·도로 종류별 상관 및 시차 상관을 추정한다. 공통 출퇴근 주기가 설명한 상관과 이를 제거한 잔차 상관을 별도 보고한다.
5. 적재량/AR 계수를 제한된 최대우도, 공분산 최소제곱 또는 요인분석으로 적합한다. 표본수에 맞게 수축 정규화와 공유 계수를 사용한다. 단일 TTTR이나 평균 행렬에서 ρ, φ를 역산하지 않는다.
6. PIT, 상관, 상위 초과 동시성, 실제 여행시간과 OD 여행시간 분포를 학습 외 데이터로 점검한다. 공간/시간 일부만 관측되는 데이터는 추정 가능한 관계를 명시하고 결측을 0으로 바꾸지 않는다.

[제안] 식별성 주의: 같은 상관을 설명하는 복수의 적재량 조합이 존재할 수 있다. 회랑은 지도/병목 관계를 통해 고정하고 적재량 부호·스케일과 인자 분산을 규약으로 고정한다. 요인 모수를 물리적으로 유일한 원인이라고 해석하지 않는다.

## 3. TTTR과 신뢰도 지표 — 무엇을 맞춰야 하는가

### 3.1 미국 연방 규정의 정확한 정의

[확립] FHWA의 Truck Travel Time Reliability(TTTR)는 23 CFR Part 490 Subpart F §§490.609, 490.611, 490.613에 의해 정의된다. 단위는 무차원이다. 방향이 있는 Interstate 보고 구간 s에 대해 연간 15분 단위 평균 트럭 통행시간을 아래 시간 그룹에 나눠 계산한다. 근거: https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-F ; 사용자 seed 1 https://www.fhwa.dot.gov/policyinformation/pubs/traffic-data-applications-highlights/traffic-data-for-performance-management.cfm .

| 그룹 i | 현지 시각 | 해당 날짜 |
|---|---|---|
| AM | 06:00–10:00 | 월~금 |
| Midday | 10:00–16:00 | 월~금 |
| PM | 16:00–20:00 | 월~금 |
| Weekend | 06:00–20:00 | 토·일 |
| Overnight | 20:00–다음날 06:00 | 모든 날 |

$$
R_{s,i}=\frac{Q_{0.95}(Y_{s,i})}{Q_{0.50}(Y_{s,i})},
\qquad TTTR_s=\max_i R_{s,i},
$$
$$
TTTR_{\text{Index}}=\frac{\sum_{s=1}^{n} L_s TTTR_s}{\sum_{s=1}^{n}L_s}.
$$

Y_{s,i}는 해당 연간 구간-시간 그룹의 15분 평균 트럭 통행시간 관측치[초], L_s는 보고 구간 길이(미국 규정은 mile), n은 보고 구간 수. §490.613은 최대 TTTR을 소수 둘째자리, 길이를 0.001 mile, 최종 지수를 소수 둘째자리로 계산하도록 정한다. 트럭 자료가 비었으면 규정에 따라 같은 시간대 all-vehicle 관측 통행시간으로 대체한다(§490.609(c)); 이는 공식 집계 규정이며 TAKT의 트럭 고유 교통 모수 추정에서 이를 실제 트럭 표본처럼 취급해서는 안 된다. 대체 여부를 표시한다. 이 지수는 최악 시간대의 변동성을 길이 가중한 정책 지표이며 전 도로 차량 전체의 개별 실현시간 95분위를 하나의 50분위로 나눈 값이 아니다.

### 3.2 TTTR, LOTTR, PTI, BI, TTI의 구분

[확립] 다음 지표들은 FHWA의 서로 다른 자료에 등장하며 분모 및 집계 기준이 다르다. 출처: https://www.fhwa.dot.gov/policyinformation/pubs/traffic-data-applications-highlights/traffic-data-for-performance-management.cfm ; https://ops.fhwa.dot.gov/publications/tt_reliability/ttr_report.htm ; https://ops.fhwa.dot.gov/publications/fhwahop20073/appendix_a.htm .

| 지표 | 식 | 분모와 용도 |
|---|---|---|
| TTTR | Q95/Q50 | 트럭 중앙값; 꼬리/평상시 |
| LOTTR | Q80/Q50 | all-vehicle 중앙값; FHWA는 규정 시간대 모두 1.50 미만인 구간을 reliable로 분류하는 별도 제도 |
| PTI | Q95/T_ref | 자유류/기준 통행시간 |
| BI | 100×(Q95−E[T])/E[T] % | 평균 통행시간 대비 추가 여유 |
| TTI | E[T_peak]/T_ref | 첨두 평균시간과 자유류 비교 |
| On-time road arrival | Σ1(A_j≤N_j)/n | 납품 약속 시각이 정해진 해당 도착 사건의 수 |
| 공동 지각 확률 | Σ1(A_i>N_i, A_j>N_j)/n_pairs | 사전 지정한 동시 위험 대상 쌍/그룹 기회 수 |

사용자 seed 2: FHWA Freight Performance Measure Primer, Chapter 4, https://ops.fhwa.dot.gov/Publications/fhwahop16089/chp4.htm . 이 문서는 트럭 신뢰도와 계획 시간의 관계를 설명하지만 중앙값–95분위 간격과 PTI 표현을 가까이 배치한다. 정확한 PTI 분모는 별도 FHWA 공식 지표 정의와 위 규정을 우선 적용한다. 95분위 도로 예산은 해당 조건부 분포에 대한 확률적 의미이며 모든 작지의 95% 정시 완결을 보장하지 않는다.

[수학적 예시/한계] 만일 T가 정확히 로그정규라고 가정한다면 R=Q95/Q50=exp(1.6448536σ), 따라서 σ=log(R)/1.6448536, log 중앙값이 위치모수다. 이는 로그정규 분포의 표준정규 분위수에서 유도되는 식이며 실제 도로가 로그정규라는 주장 또는 현지 σ 추정이 아니다. TTTR만으로 로그정규 여부나 다른 분위수, φ, ρ, 사건 지속시간을 식별하지 못한다. 본 보고서는 임의의 분포를 고정하지 않는 조건부 분위수를 우선한다.

### 3.3 구간 지표와 경로 지표를 혼합하지 않는 규칙

[제안] 실제 출발시각별 경로 전체 통행시간 표본을 재귀 계산하여 Q95/Q50를 별도 route reliability ratio로 보고한다. 구간 TTTR의 평균 또는 구간 Q95를 단순 합산하는 것으로 경로 Q95를 대체하지 않는다. NPMRDS 공식 통계는 15분 평균의 분포이지 개별 차량별 통행시간 분포가 아니다. 30초 시뮬레이터의 개별 여행 및 FHWA 비교용 15분 집계를 각각 저장한다. 원자료의 측정 단위에 맞게 가상 자료를 집계한 후 비교한다. 근거: https://ops.fhwa.dot.gov/publications/fhwahop20028/index.htm ; https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-F ; ATAP(2022) 경로 변동성 연구 URL은 §2.1 참조.

## 4. 실측 근거: 시간대·도로 등급·의존성

### 4.1 미국 FHWA: 2018년 NHS 트럭 신뢰도

[확립: 해당 표본] FHWA/FTA, 25th Edition Status of the Nation’s Highways, Bridges, and Transit: Conditions and Performance, Report to Congress, Chapter 4, Exhibits 4-12 및 4-13 (2018 관측), https://www.fhwa.dot.gov/policy/25cpr/pdf/CP25_Full_Report.pdf . 원문 본문과 표의 수치를 읽었다. 분모는 해당 시간대 NHS TMC(보고 구간)의 총 도로 길이이며 비율은 정수 %로 반올림되어 합이 정확히 100%가 아닐 수 있다.

| 2018 미국 NHS 트럭, 현지 시간 | Q95/Q50 <1.25 | 1.25≤Q95/Q50<1.50 | Q95/Q50≥1.50 |
|---|---:|---:|---:|
| 평일 06–10 | 42% | 20% | 38% |
| 평일 10–16 | 43% | 18% | 38% |
| 평일 16–20 | 41% | 19% | 40% |
| 주말 06–20 | 44% | 20% | 36% |
| 매일 20–06 | 43% | 25% | 32% |

비교용 all-vehicle 지표는 Q80/Q50다(같은 보고서 Exhibit 4-12).

| 2018 미국 NHS 전체 차량 | <1.25 | 1.25~<1.50 | ≥1.50 |
|---|---:|---:|---:|
| 평일 06–10 | 83% | 14% | 3% |
| 평일 10–16 | 83% | 14% | 3% |
| 평일 16–20 | 79% | 16% | 5% |
| 주말 06–20 | 80% | 17% | 4% |

[해석] 이 수치는 저녁 첨두 및 야간 등 시간대의 차이를 시사한다. 그러나 Q95와 Q80이라는 다른 분위수로 측정했기 때문에 두 표의 차이를 차량 종류의 순수한 인과효과로 해석하면 안 된다. NHS 전체 도로 분석의 시간대별 ratio와 Interstate만의 법정 TTTR 최대값 길이 가중 지수도 다르다. 2018 역사적 자료이지 2026 현황이 아니다. 2018 미국 자료를 Spartanburg 특정 회랑의 현재 TTTR로 인용하지 않는다.

### 4.2 미국 FHWA: 도로 등급별 차이

FHWA Freight Mobility Trends Report 2019, Section 2, Table 6 및 Figures 23, 29, 31, https://ops.fhwa.dot.gov/publications/fhwahop20073/ch2.htm ; 집계 방법 https://ops.fhwa.dot.gov/publications/fhwahop20073/appendix_a.htm .

| 연도 | 전국 TTI | 전국 PTI | 전국 TRI | BI(%) |
|---|---:|---:|---:|---:|
| 2017 | 1.17 | 1.61 | 1.19 | 30 |
| 2018 | 1.17 | 1.62 | 1.20 | 31 |
| 2019 | 1.17 | 1.61 | 1.19 | 30 |

TRI는 해당 FMT 보고서의 집계 지표로 법정 TTTR Index와 동일한 집계로 단정하지 않는다. FMT는 도로 종류별로 도시/농촌을 구분하며 Figure 29와 Figure 31에서 NHS 간선도로(arterials)의 불신뢰도가 freeway/Interstate보다 높게 나타난다(농촌에서 차이가 작음). 도로 등급별 정확한 수치 표: not found(이번 조사에서 해당 그래프의 정확한 수치표를 확인하지 못했으므로 눈금으로 추정하지 않음). 이는 링크 주변분포의 분리 필요성을 보여주는 근거이지 도로 등급마다 동일 상관계수를 쓰라는 근거가 아니다.

### 4.3 호주 퍼스: 링크 통행시간의 직접 상관

[확립: 해당 표본] Australian Transport Assessment and Planning Guidelines, Transport and Infrastructure Council, Road Reliability Measurement – Research Report, November 2022 정정본, Appendix A3.1/A4.2 (pp.84, 95–100 전후), https://www.atap.gov.au/sites/default/files/documents/november-2022-atap-road-reliability-measurment-research-report_arrb-correction.pdf .

| 항목 | 원문 보고 내용 |
|---|---|
| 지역/기간 | 퍼스 도시권, 2018년 8–11월 4개월 |
| 필터 후 링크 | 947개, 합계 1,076 km |
| 분해능 | 05–21시, 15분 |
| 도로/방향 | 양방향 간선도로, 접근제한 고속도로 및 freeway |
| 간선도로 링크 상관 | 부록 사례의 서술상 약 0.4 |
| freeway 링크 상관 | 동일 부록 사례에서 1에 더 가까운 양의 상관 |
| 시간대/방향 차이 | 제시된 두 간선 inbound 사례에서 AM peak가 높고 PM peak가 낮음; outbound는 상대적으로 시간대 차이가 겹침 |
| 보정 | 도로 종류, 방향, AM/interpeak/PM/off-peak 조합별 변동성 모형 비교 |

이 수치는 원문의 직접 관측 요약이지 전체 퍼스 네트워크의 평균 상관계수나 공통인자 적재량이 아니다. 1에 가깝다는 서술을 정확히 1로 입력하지 않는다. 야간 전체, 대상 국가별 트럭 전용 상관, 동일 길이·시간 슬롯 조건의 신뢰구간은 not found. 보고서는 경로 표준편차를 링크 표준편차와 상관 구조로 조합하고 상관-거리 모형을 비교한다. 이 데이터에서 비교한 후보 모형의 적합 결과는 선형-log 형태가 단순 지수 형태보다 양호했으나 타 지역에 대한 유일한 최적 함수는 아니다.

### 4.4 중국 청두 / 미국 캘리포니아: 속도 상관의 시간적 지속

[확립: 해당 표본] Feng Guo, Xin Gu, Zhaoxia Guo, Yucheng Dong, Stein W. Wallace(2020), Understanding the marginal distributions and correlations of link travel speeds in road networks, Scientific Reports 10:11821, https://doi.org/10.1038/s41598-020-68810-9 ; 본문 https://www.nature.com/articles/s41598-020-68810-9 .

| 항목 | 청두 도시망 | 캘리포니아 freeway |
|---|---:|---:|
| 방향 링크 수 | 5,943 | 438 |
| 일수 | 110 | 102 (주말/휴일 제외) |
| 속도 집계 시간 | 2분 | 5분 |
| 데이터 | GPS 택시 표본 | 검지기 속도 |
| 정규분포로 적합된 속도 변수 비율 | 93.81% | 57.68% |
| 바로 다음 기간의 유의한 양의 시간 상관 비율 | 시간대별 91.78–97.75% | 99.99% 초과 |

정규 적합 비율은 연구의 후보 분포 적합 검정 결과이며 통행시간의 정규분포 채택 근거가 아니다. 마지막 행은 상관계수 r 자체가 아니라 유의한 양의 상관으로 분류된 변수 쌍의 비중이다. 속도와 통행시간은 역관계의 비선형 변환이므로 상관의 수치 이식도 부적절하다. 연구는 시간/공간 거리 증가에 따른 상관 약화 및 일부 첨두시간의 지속 차이를 관측했다. 계측 분해능 차이 때문에 동일한 시차 k를 같은 물리시간으로 보면 안 된다. 출처는 상기 논문의 Results 및 Methods.

### 4.5 음의 관계와 조건에 따른 방향 차이

[확립: 해당 표본] Alireza Ermagun, Shashi Chatterjee, David Levinson(2017), Using temporal detrending to observe the spatial correlation of traffic, PLOS ONE 12(5):e0176853, https://doi.org/10.1371/journal.pone.0176853 . 미국 Minneapolis–St. Paul의 140 freeway 링크를 대상으로 시간/주간/시스템 추세를 제거하여 분석했다. 평행 대체 경로의 음의 상관은 혼잡 첨두에 강화되었고, 상·하류 연속 링크에서 양의 상관이 관측되었다. 이 연구에서 다룬 교통 변수 및 추세 제거 방식은 퍼스의 통행시간 Pearson 값과 동일하지 않다. 모든 회랑을 무조건 하나의 양의 공통인자로 묶는 방식을 반대하는 근거다.

[추가 근거] Piotr Rachtan, He Huang, Song Gao(2013), Spatiotemporal Link Speed Correlations: Empirical Study, Transportation Research Record 2390, https://doi.org/10.3141/2390-04 . Los Angeles I-10 속도 자료에서 거리, 시차, 혼잡을 설명변수로 분석. 5분 검지기 속도, 오전/낮/오후 비교와 별도 구간 교차검증을 실시하였다. 저자 사본 https://people.umass.edu/sgao/TRB_13-0598_TRR_final.pdf (검색에서 원문 초록 확인). 해당 연구의 다른 freeway 구간 교차검증이 성공했다고 해도 국가 간 계수 이전을 보장하지 않는다.

### 4.6 모형 연구의 실용성 및 해석 한계

Zhaoxia Guo, Stein W. Wallace, Michal Kaut(2019), Vehicle Routing with Space- and Time-Correlated Stochastic Travel Times: Evaluating the Objective Function, INFORMS Journal on Computing 31(4):654–670. https://doi.org/10.1287/ijoc.2019.0906 ; 저자 공개 원문 https://work.michalkaut.net/papers_etc/GuoEtAl2019.pdf .

해당 연구의 가장 큰 예제는 142 노드, 418 도로 링크, 60 시간 구간의 25,080 확률변수를 다룬다. 또 특정 64 고객·9 차량 문제에서 15개 시나리오로 목적함수 평가 안정성 1%를 얻었다고 보고한다. 그 수치를 TAKT에서 15 시드면 충분하다는 표본수 근거로 사용하는 것은 금지한다. 목적함수 안정성과 희귀 공동 지각 사건의 검정력은 다른 문제다.

### 4.7 국가 간 이전 가능 범위

[종합] FHWA, ATAP, 중국/미국 링크 연구가 뒷받침하는 공통 사실은 교통 변동과 시공간 의존이 존재하며 조건별로 달라진다는 점이다. 아래의 대상 판별 실제 계수 표는 공개 보정용 자료의 확인 범위를 별도 표시했다.

| 대상 판 | 이전 가능한 것 | 현지 실측 보정 계수/검증 |
|---|---|---|
| 독일 Leipzig/Regensburg | 링크·회랑 구조, 시간대별 분위수 및 공통인자 방식 | 지역별 트럭 Q95/Q50, 조건부 상관, φ, 혼잡일 공동 지각: not found |
| 체코 Mladá Boleslav | 동일 구조; 현지 도로·교통 정보 연결 | 동일 현지 계수: not found |
| 일본 Mikawa | 동일 구조; 현지 요일·시간대·도로 종류 | 동일 현지 계수: not found |
| 한국 Asan | 동일 구조; 표준 링크/콘존 및 시간대 연결 | 동일 현지 계수: not found |
| 미국 Spartanburg | FHWA 지표 정의와 미국 관측은 외부 비교 근거 | 대상 공장 공급 경로별 트럭 계수와 정답 재생 데이터: not found |

[제안] 현지 도로 분류(접근제한, 교차로 밀도, 차종 규제, 주요 병목), 캘린더(현지 시각, 주말·휴일, 공장 교대), 날씨, 사고/공사 및 교통 정책을 매핑하여 재추정한다. 미국 Interstate를 독일 Autobahn 전체나 일본·한국 모든 고속도로와 수치적으로 동일한 집단이라 보지 않는다. 국가·도로·시간대 차이는 가정된 계수 표가 아니라 검증할 가설이다. 출처: 위 §4.1–4.5 및 아래 각국 데이터 제공기관.

## 5. 공개 자료 — 계획 행렬, 집계 관측, 실현 궤적을 분리

### 5.1 FHWA NPMRDS와 Freight Mobility Trends

[확립] FHWA-HOP-20-028, The National Performance Management Research Data Set (NPMRDS) and Application for Work Zone Performance Measurement, September 2020, https://ops.fhwa.dot.gov/publications/fhwahop20028/index.htm . 자료는 익명 probe 기반 차량별 관측을 TMC(방향 구간)별 평균 통행시간/속도로 집계한다. 5분, 15분, 1시간 집계가 가능하며 truck/passenger/all 차량 구분이 있다. 원자료 접근은 정부기관/관련 조직 대상 라이선스 및 계정에 따르며 일반 익명 사용자가 자유롭게 모든 원시 이력을 다운로드할 수 있다고 단정할 수 없다. RITIS, Get Access, https://ritis.org/access ; FHWA 성과측정 포털 https://ops.fhwa.dot.gov/perf_measurement/ .

FHWA 공개 성과보고서와 FMT의 시각화는 링크/지역 지표의 외부 비교에 이용할 수 있다. FHWA Freight Mobility Trends 사용 설명 https://ops-dr.fhwa.dot.gov/freight/freight_analysis/mobility_trends/instructions.htm 에는 시각화 데이터 내보내기와 지표가 소개된다. NPMRDS 전체의 차량 ID별 연속 GPS 궤적, 개별 납품 약속시각 및 공장 도크 수령은 이 자료에 포함된다고 확인되지 않았다. 따라서 TMC 평균 교통장 replay와 개별 트럭 궤적 replay를 구분한다.

### 5.2 Amazon Last Mile Routing Research Challenge: seed 3 확인

Registry of Open Data on AWS, 2021 Amazon Last Mile Routing Research Challenge Dataset, https://registry.opendata.aws/amazon-last-mile-challenges/ . 원 데이터 설명: Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek(2022 온라인 공개, Transportation Science 58(1):8–11), https://doi.org/10.1287/trsc.2022.1173 . MIT CAVE 데이터 구조 문서: https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md .

- 2018년 미국 5개 도시권의 실제 배송 노선 9,184개(학습 6,112, 평가 3,072).
- route_data.json에 노선 날짜, 출발 UTC, 정차 위치와 차량 적재용량, 노선 평가 등.
- actual_sequences.json에 실제 방문 순서. 위치는 익명화·변형되었으며 stop ID는 노선 안에서의 고유 식별자다.
- travel_times.json의 값은 해당 정차점 사이의 배송 위치 조합들에 대해 역사적으로 실현된 통행시간의 평균(초)이다. 이는 과거 관측을 기반으로 구성된 OD 계획 입력이지 그 노선·그 시점의 실현 통과 시간 열이 아니다.
- package_data.json에 시간창(UTC), 계획 서비스 시간(초), 학습 데이터의 배송 상태 등의 필드가 있다.
- 개별 정차점 도착·출발시각 및 연속 GPS 궤적, 동일 물리 링크별 공통 충격의 원 관측값: 공개 스키마에서 not found.
- 실제 방문 순서와 평균 행렬을 합하여 만든 ETA는 추정치다. 이를 실측 실제 정차시간으로 라벨링하거나 재생 검증 정답으로 쓰지 않는다.
- 라이선스는 CC BY-NC 4.0. 연구 자료 열람은 가능하나 상용 시뮬레이션에 재배포/활용 가능하다고 가정해서는 안 된다. https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt .

공개 다운로드 방법은 AWS 등록 페이지의 리소스 안내 및 원문을 참조한다. AWS CLI 예:

    aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/almrrc2021/
    aws s3 sync --no-sign-request s3://amazon-last-mile-challenges/almrrc2021/ ./almrrc2021/

이번 조사에서 이 버킷을 전체 다운로드하거나 실제 자료를 분석하지는 않았다. 행렬 형식과 정차순서/시간창에 대한 단위 테스트 및 노선 생성 벤치마크에 유용하지만, 자동차 공장의 중·대형 트럭 혼잡 상관을 보정할 자료로는 불충분하다. 근거는 상기 등록 페이지와 저자 논문/데이터 스키마다.

### 5.3 접근 가능한 라우팅 행렬 — OSRM

Open Source Routing Machine, API documentation v5.24.0, https://project-osrm.org/docs/v5.24.0/api/ .

Table API는 제공 좌표 쌍의 가장 빠른 경로에 대한 duration[초] 및 선택적 distance[m]를 반환한다. Route API는 경로 형상, 구간 주석 등도 반환할 수 있다. 기본 라우팅 프로파일은 정적으로 결정되며 표준 프로파일 자체가 모든 화물차 제한을 만족한다고 간주하면 안 된다.

[제안] 공장 OD의 계획 행렬 M_ij와 경로 P_ij를 지도 버전, 차량 제약, 라우터 프로파일, 조회 시점과 함께 고정한다. 도로 링크에 대한 공통인자 충격은 실제 주행 경로를 통해 집계한다. 행렬이 특정 시간 교통 입력을 사용한 경우에는 그 시점과 출처를 함께 기록하여 혼잡을 이중 계상하지 않는다. API의 null/미연결/직선거리 fallback을 명시적으로 구분하고 fallback 값은 실제 주행 정답으로 쓰지 않는다. 대상 판별 실측 경로와 운행제약 확인: not found.

### 5.4 동시 교통장/실현 궤적 자료와 국가별 공개 후보

| 출처 | 공개/접근 형태, 확인한 자료 | 적합한 사용 | 한계 및 원문 URL |
|---|---|---|---|
| Caltrans PeMS (미국) | 검지기 기반 역사 속도, 교통량 등; 일반 역사 분석 계정 신청 안내 | 시간 동기화된 도로 속도, 상관/지속성 재생 시험 | 차량 단위 트럭 도착은 아님; https://dot.ca.gov/programs/traffic-operations/mpr/pems-source ; https://pems.dot.ca.gov/ |
| FHWA NGSIM (미국) | 영상에서 전사된 실현 차량 궤적, 0.1초 위치, 일부 도로 구역, CSV/JSON 등 | 짧은 국소 링크 및 실제 통과 시간 검증 | 제한 장소·기간. 8.6일 밀크런의 전국 장거리 운행이 아님; https://catalog.data.gov/dataset/next-generation-simulation-ngsim-vehicle-trajectories-and-supporting-data ; https://data.transportation.gov/Automobiles/Next-Generation-Simulation-NGSIM-Vehicle-Trajector/8ect-6jqj/data |
| BayernInfo/Mobilithek (독일) | 바이에른 정체·공사 보고, 센서 현재 속도/교통량 제공 안내 | Regensburg 관련 관측 채널 후보 및 앞으로의 수집 | Leipzig 포함 동일 기간 과거 트럭 궤적/회랑 공동 지연: not found; https://www.bayerninfo.de/en/about-bayerninfo-1/data-offer/private-transport-data |
| ŘSD/NDIC (체코) | 국가 교통안전정보/이벤트 카탈로그, 스냅숏 및 SPARQL 안내 | 사고/공사 등 공통 사건의 위치·시각 후보 | 사건 자료가 전 구간 실현 통행시간은 아님; https://data.gov.cz/dataset?iri=https%3A%2F%2Fdata.gov.cz%2Fzdroj%2Fdatov%C3%A9-sady%2F65993390%2F1087749998 |
| ŘSD/NDIC TPEG2-TFP pilot (체코) | 5분 실시간 평균속도/지연/품질 feed, 토큰 필요라는 기술 설명 | 수집 후 혼잡장 구축 후보 | 이번 원문 open은 실패, 검색된 공식 기술 설명까지만 확인. Mladá Boleslav의 완전한 역사 파일: not found; https://tpeg.dopravniinfo.cz/technical/sources/tpeg2-tfp |
| MLIT 道路データビューア (일본) | ETC2.0 링크/조사 구간 일별 15분, 시간대 등 뷰어 선택지 | Mikawa 관련 시간대별 링크 자료 탐색 후보 | JS 기반 뷰어 직접 내보내기 및 일반 사용자의 과거 트럭 원궤적 다운로드 미검증; https://view.xroad.mlit.go.jp/ |
| 국토교통부 교통소통정보 (한국) | 고속도로·국도 센서 기반 실시간 평균 속도, JSON/XML | Asan 주변 링크 속도 수집 후보 | 과거 날짜별 공동 자료 다운로드 가능 범위는 별도 확인 필요; https://www.data.go.kr/data/15040463/openapi.do |
| 한국도로공사 콘존 구간 평균속도 (한국) | 공공데이터포털에 집계일자/시, 콘존ID·방향·속도 CSV 자료 안내 | 동기화된 고속도로 구간 과거 평균속도 후보 | 개별 트럭 실현 궤적/공장 진입 도로 불포함 여부 별도 확인, 세부 다운로드 미수행; https://www.data.go.kr/data/1774/linkedData.do ; https://data.ex.co.kr/portal/fdwn/view?type=VDS&num=C6&requestfrom=dataset |

[판정] 데이터 우선순위는 ① 현지 플릿의 GPS/진입·도착 시각·약속시각과 시간별 교통 상태의 결합, ② 동기화된 현지 구간 관측 교통장, ③ 외부 지역 공개 교통장/국소 실현 궤적(방법 검증), ④ 평균 OD 행렬(계획 구조/형식 검증)이다. 이는 본 보고서의 데이터 설계 제안이다. 전 세계 다섯 판의 동일 형식 트럭 궤적과 수령 완료 시각을 포함한 공개 paired 데이터: not found.

## 6. 검증 설계 — 혼잡일 보류 재생 및 독립모형 기각

### 6.1 질문과 검증 대상 사전등록

[제안] 목표는 상관계수의 통계적 유의성만 보이는 것이 아니라, 운용상 중요한 공동 지각 확률을 독립모형이 허용오차 이상 과소평가하는지 판정하는 것이다. 두 층을 분리한다. (i) 도로 모형의 관측 적합성과 보류일 확률 검증, (ii) TAKT 정책에 대한 정지 비용/정시율 등 의사결정 효과. 후자가 개선되어도 전자의 물리 검증을 생략할 수 없다. 배경: https://doi.org/10.1287/ijoc.2019.0906 ; https://doi.org/10.1198/016214506000001437 .

| 팔 | 설정 | 목적 |
|---|---|---|
| D | 기존 결정론적 기준 통행시간 | 기존 판과 호환 여부 진단 |
| I | 시간대 조건부 Q + 링크/시간별 독립 U | 독립 공동충격 대조군 |
| F | I와 동일 Q + 시공간 Gaussian 공통인자 | 1차 후보 |
| F+ | 동일 Q + t-copula 또는 별도 사건 모형 | 극단 공동 지연 실패 시 2차 후보 |
| R | 보류일의 동일 날짜·시간별 관측 벡터를 그대로 적용 | 실측 교통장 재생 기준 |
| O | 미래 교통을 알고 행동하는 별도 oracle | 정보 가치 진단에만 사용, 배차 성능으로 채택 금지 |

I와 F는 동일 조건 변수, 평균/분위수 모형, 동일 지도, 동일 표본에서 추정한다. 공통인자의 효과만 비교할 때 I에는 같은 링크·같은 슬롯에서 읽을 공통적인 도로 상태를 유지하면서 다른 링크/슬롯 간 독립으로 정의하는 대조군을 우선한다. 기존 엔진이 통과마다 독립적으로 뽑는 경우는 I_visit라는 추가 진단팔로 명시한다. 이 두 정의를 섞으면 상관 효과와 차량별 잔차 효과가 뒤섞인다. 필요 시 시간만 유지/공간만 유지하는 중간 팔을 추가하여 기여를 분리한다.

### 6.2 날짜 단위 분할과 혼잡일 재생

[제안] 학습·검증·최종 보류를 날짜 또는 연속 주간 블록으로 나눈다. 날짜는 사전등록 시 고정하고 실제 값이 아닌 ID/해시로 기록한다.

- 학습: Q, λ, φ 등 추정. 지역·차종·도로·시간대별 관측 수와 결측을 기록.
- 검증: 모델 종류, 계층적 공유, 시간 슬롯 폭, 인자 수, 꼬리 처리, 허용오차/보정 규칙 확정. 이때 최종 보류일 결과를 열지 않는다.
- 최종 보류: 평상일 전체 대표 표본과 혼잡일 층을 각각 구성. 혼잡일 정의는 학습에서 확정한 회랑 속도/통행시간 기준 또는 독립적으로 제공된 사건 기록을 이용한다. 관측된 혼잡도를 기준으로 사후 층화하는 경우 실제 운영 예측 성능과 별도로 표시한다. 모든 날짜의 발생률을 대표하는 점수와 조건부 스트레스 점수를 혼합하지 않는다.
- 8.6일 판 replay는 가능하면 연속된 기간 전체를 보존한다. 짧은 자료만 있으면 실제 날짜 재생 가능한 길이만 검증하며 서로 무관한 날을 연결해 연속 교통장이라고 부르지 않는다.
- 날짜별 동기화된 링크 시간장으로 경로의 실제 진입시각을 갱신하며 재생한다. 보류일의 실제 배차가 있는 경우 실제 경로/실제 출발/실제 대기 기록으로 먼저 고정 재생한다. 정책 변경에 따른 반사실 경로에는 충분한 링크 커버리지가 있을 때만 관측 교통장을 외생적으로 적용한다.

이 절차는 교통 시공간 시나리오 연구 https://work.michalkaut.net/papers_etc/GuoEtAl2019.pdf 및 의존 관측 재표본화의 Künsch(1989), https://doi.org/10.1214/aos/1176347265 를 응용한 프로젝트용 제안이다. 보류 혼잡일의 실제 수, 최적 블록 길이, 지역별 커버리지: not found.

### 6.3 공동 지각의 정의와 분모 고정

[제안] 도로 도착 기준인지 자재 사용 가능 시점인지 고정한다. 각 보류 날짜 d, 기회 g(사전 고정한 동일 공장·교대·회랑에 대한 필수 부품 운송 묶음 또는 트럭 쌍)에 대해 약속 도착시각 N_{dgk}, 실현 도착시각 A_{dgk}를 사용한다.

$$
L_{dgk}=\mathbf1\{A_{dgk}>N_{dgk}\},\quad
J_{dg}=\mathbf1\{\sum_{k\in g}L_{dgk}\ge m_g\}.
$$

쌍의 공동 지각은 |g|=2,m_g=2인 특수 경우다. 그룹의 최소 m_g는 조립 위험과 연결된 사건으로 사전 정의한다. 누락된 운행이나 관측 종료 후 도착하는 운행을 어떻게 취급할지 고정한다. 약속 시각이 관측 구간 내에 있고 그 시각까지 도착하지 않았다면 지각 사건으로 판정할 수 있다. 약속 시각 자체가 관측 끝 이후이면 미평가로 분리한다. 이미 지각한 사건을 분석에서 제외하지 않는다.

$$
\hat p_R=\frac{\sum_d\sum_{g=1}^{G_d} w_{dg}J^R_{dg}}
{\sum_d\sum_{g=1}^{G_d}w_{dg}}.
$$

M∈{I,F,F+}에 대해 조건에 일치하는 S개의 시나리오를 각 기회에서 실행한다.

$$
\hat p^M_{dg}=\frac{1}{S}\sum_{s=1}^S J^M_{dg,s},\qquad
\hat p_M=\frac{\sum_{d,g}w_{dg}\hat p^M_{dg}}{\sum_{d,g}w_{dg}}.
$$

w=1이면 기회 수 가중이다. 날짜 균등 가중을 쓰려면 날짜마다 1/G_d를 지정하고 고정한다. 품목/공장 비용 가중을 함께 보고할 경우 별도 이름으로 구분한다. R이 실제 도착 관측이 아니라 집계 교통장 재생이라면 p_R는 관측 proxy 기반 확률이며 실제 플릿 정답이라고 부르지 않는다.

[확립: 수학] 조건부 독립인 두 사건의 확률은 p_1(x)p_2(x)이다. 그러나 공통 시간/날짜 조건에 대해 평균한 E[p_1(X)p_2(X)]는 E[p_1(X)]E[p_2(X)]와 일반적으로 다르다. 따라서 I의 비교 예측은 같은 조건과 동일 도로/경로 실행 과정에서 계산해야 한다. 원시 지각 플래그의 무조건부 독립식과 I 모형을 혼동하지 않는다. 또한 같은 밀크런의 연속 정차는 교통 링크가 독립이어도 앞선 지연 때문에 도착 지각끼리 의존하므로 납품 사건 독립과 링크 충격 독립을 구분한다.

### 6.4 사전 허용오차와 기각 계약

[제안] 허용오차 δ_abs(확률 차, 예를 들어 0.01은 1%p를 의미함), 상대 허용오차 δ_rel, 신뢰수준, 대상 그룹, 결측·다중비교 처리 및 평가 날짜를 최종 보류일을 보기 전에 등록한다. δ의 실제 허용값은 안전재고·품절과 정지 위험의 사업 기준에 따라 프로젝트 소유자가 정해야 한다. 문헌에서 TAKT에 그대로 적용할 보편적 수치: not found. 숫자 예시 0.01은 단위 설명이지 사전 계약값을 확정하는 것이 아니다.

$$
\Delta_I=\hat p_R-\hat p_I,\qquad
\Delta_F=\hat p_R-\hat p_F.
$$

단측 검정의 관심 가설:

$$
H_0:\ p_R-p_I\le\delta_{\rm abs},\qquad
H_1:\ p_R-p_I>\delta_{\rm abs}.
$$

- 독립모형 기각: 날짜/연속일 블록 기반 단측 하한 LCB(Δ_I)가 δ_abs보다 크면 기각. 상대 계약을 쓸 경우 p_R>0일 때 (p_R−p_I)/p_R의 하한을 별도 계산한다. p_R=0이거나 희귀 표본이 너무 적으면 상대 판정 보류.
- 후보 F의 통과: 동일 보류 자료에서 공동 지각 위험 과소추정의 단측 상한 UCB(Δ_F)가 δ_abs 이하라는 것을 확인한다. 대칭적 정확도를 원하면 두 방향 허용오차(또는 등가성 검정)를 별도로 계약한다. 기각되지 않았다는 사실을 적합성 통과로 쓰지 않는다.
- I의 신뢰구간이 넓으면 판정 불가. 더 많은 날짜 또는 독립 블록이 필요하다는 결론이지 I가 정답이라는 결론이 아니다.
- F가 통과하지 않으면 F+ 또는 replay 기반 모형을 검토한다. 최종 보류 세트로 모델을 다시 맞춘 뒤 그 세트에서 통과를 주장하지 않는다. 새로운 독립 보류일을 확보한다.
- 드문 교통 붕괴 사건은 일 단위로 같이 발생할 수 있으므로 링크·기회들을 iid 관측으로 취급하여 지나치게 좁은 구간을 만들지 않는다. 동일 날짜 안의 모든 그룹과 짝 시나리오를 블록으로 함께 재표본화한다. 시뮬레이션 Monte Carlo 오차가 무시하기 어려우면 외부 날짜 블록 재표본화와 내부 시나리오 재표본화/반복을 함께 수행한다.
- 유의수준 0.05 단측 등은 사용 가능한 사전 설계 선택지이며 이번 연구에서 사용자 계약을 대신 확정하지 않았다. 주 지표 하나를 정하고 복수 회랑/시간대의 검정 시 가족별 오류 보정 또는 탐색용 구분을 사전등록한다.

블록 기반 불확실성 추정의 일반 배경: H. R. Künsch(1989), Annals of Statistics, https://doi.org/10.1214/aos/1176347265 . 확률 예측 품질 평가는 T. Gneiting & A. E. Raftery(2007), Strictly Proper Scoring Rules, Prediction, and Estimation, Journal of the American Statistical Association 102(477):359–378, https://doi.org/10.1198/016214506000001437 . 여기의 허용오차를 포함한 기각/채택 계약은 기존 교통 표준이 아니라 TAKT 제안이다.

### 6.5 공동 꼬리 이외의 검증 지표

[제안] 단 하나의 상관계수, 평균 RMSE 또는 TTTR만 맞추고 완료로 선언하지 않는다.

| 층 | 지표/정확한 정의 | 검사 목적 |
|---|---|---|
| 주변분포 | coverage(p)=Σ1(y≤Q(p))/n; pinball loss 평균 | 0.50, 0.90, 0.95 등 조건부 분위수 검증 |
| 링크 신뢰도 | Q95/Q50; 별도 PTI, BI | 공식 관측 집계 단위에 맞춤 |
| 공간/시간 | Pearson/Spearman 잔차 상관 및 시차별 곡선 | 회랑·방향·거리·시차에 따른 의존 |
| 극단 동시성 | Σ1(u_e>q,u_f>q)/n_joint ; 조건부 초과 P(u_f>q\mid u_e>q) | q=0.9/0.95 등 사전 지정, 표본 수 보고 |
| 경로 | Q50/Q95와 늦음 확률, 실제/모의 ECDF | 연속 링크·출발시각 재귀 결과 |
| 공동 지각 | Δ_M, CI, Brier score | 운영에 중요한 공동 사건 확률 |
| 최대 동시 지각 | 날짜/교대별 max 동시 지각 차량 수, 지각 묶음 수 분포 | 다수 차량 공통 정체 |
| 결측/품질 | 동시 관측 쌍 수, 트럭 원측정 비율, 미매칭 링크 비율 | 계수 추정 신뢰성 |

이 표의 q는 평가용 설계 수준이며 관측치 추정이 아니다. Brier score는

$$
BS_M=\frac{\sum_{d,g}w_{dg}(\hat p^M_{dg}-J^R_{dg})^2}
{\sum_{d,g}w_{dg}}.
$$

낮을수록 우수하나 낮은 전체 BS가 혼잡일의 희귀 사건 과소추정을 숨길 수 있으므로 단측 과소추정 계약과 함께 사용한다. 확률 점수 배경: Gneiting & Raftery(2007), https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf . 분위수 점수 배경: Koenker & Bassett(1978), https://doi.org/10.2307/1913643 .

## 7. TAKT 구현 및 실험 규약

### 7.1 최소 데이터 계약

[제안] 설정·관측·시나리오·실행 로그를 별도 테이블로 관리한다. 아래는 새 구현의 스키마 초안이며 기존 저장소의 실제 파일이나 함수 명세를 조사한 결과가 아니다.

| 테이블 | 필수 필드 |
|---|---|
| road_link | board_id, network_version, directed_link_id, length_m, road_class, direction, corridor_memberships, truck_profile_id, reference_time_s |
| od_path | origin, destination, path_id, link_ids_ordered, planned_matrix_version, planned_duration_s, valid_from |
| traffic_observation | source, local_date, utc_interval_start, interval_s, directed_link_id, vehicle_class, observed_time_s, speed, sample_count_if_known, quality, imputed_flag, aggregation_kind |
| marginal_model | region, link/class, conditional_features, quantile_grid, fit_window, model_version, sample_count, valid_range |
| dependence_model | corridor_id, factor_id, factor_loading, phi, residual_loading, residual_phi, slot_s, calibrated_range, method, model_version |
| scenario_manifest | board, scenario_id, calendar_anchor, day/block_ids, seed_namespace, traffic_model_version, weather/event_version, observed_mask, fit/test_split_hash |
| trip_event | scenario_id, truck_id, trip_id, stop_id, link_id, departure_tick, arrival_tick, planned_time_s, realized_time_s, corridor_id, traffic_slot, known_information_version |
| delivery_event | promised_tick, gate_arrival_tick, dock_start_tick, unload_complete_tick, material_available_tick, deadline_id, quantity, observed_or_proxy |
| validation_contract | primary_endpoint, joint_group_definition, sample_weights, holdout_ids/hash, delta_abs, delta_rel, confidence_level, block_size, missing_policy, failure_rule |

차량별 기하 경로가 없는 추상 판에서는 OD 간선의 회랑 적재량을 별도 surrogate로 둘 수 있다. 그러나 물리 링크 경로가 확인되기 전에는 지역/OD 공통충격 모형으로만 명명하고 도로 수준의 검증이라고 부르지 않는다.

### 7.2 시간 슬롯 및 난수 재현

[제안] 30초 엔진이라고 해서 30초마다 새로운 독립적인 교통충격을 추출하지 않는다. 우선 학습 자료가 제공하는 5분(10틱) 또는 15분(30틱) 슬롯의 관측 분해능을 보존한다. FHWA NPMRDS의 분해능 참고: https://ops.fhwa.dot.gov/publications/fhwahop20028/index.htm . 두 슬롯은 시작 후보이며 TAKT 최적값은 not found. 실제 데이터에서 슬롯 폭·지속 모수를 선택한다.

    world = freeze(board, traffic_model_version, calendar, seed)
    for b in ordered_traffic_slots:
        make_or_restore_day_factor(world, local_date(b))
        update_corridor_factors_once(world, b)
        update_link_residuals_once(world, b)
    for each truck departure/road entry:
        path = route_from_information_available_now()
        for e in path:
            X = public_or_simulated_context_available_for_model(e, actual_entry_time)
            U = world.uniform_for_link_and_time(e, actual_entry_time)
            travel_seconds = conditional_quantile(e, X, U)
            actual_entry_time += travel_seconds
        emit_arrival_event_at_tick(ceil(actual_entry_time / 30))
        apply_dock_and_inventory_events_separately()

실제 미래 입력은 world에만 존재하게 하고 정책은 I_t만 읽는다. 속도장 방식에서는 시간 경계에서 남은 거리 적분을 계속한다. 난수는 다음과 같이 안정적 키로 생성한다(구체 RNG 구현은 프로젝트 선택).

    common_factor_rng = keyed(seed, board, scenario, corridor_id, slot, "corridor")
    link_factor_rng   = keyed(seed, board, scenario, link_id, slot, "link")
    day_factor_rng    = keyed(seed, board, scenario, day_id, "day")
    independent_rng  = keyed(seed, board, scenario, link_id, slot, "independent")

기존 이벤트 순서에 의존하는 하나의 전역 RNG를 각 이동 이벤트에서 소비하면 다른 배차 정책이 난수 호출 수를 바꾸어 공통 도로 세계를 잃을 수 있다. 정책끼리 동일한 외생 교통장을 참조하도록 설계하고 수요·고장·도크 등의 난수 스트림도 분리한다. 같은 seed의 재실행, 다른 이벤트 순서, save/restore에서 일관된 도로 세계를 읽는지 테스트한다.

[방법 근거] Paul Glasserman & David D. Yao(1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6):884–908, https://doi.org/10.1287/mnsc.38.6.884 . CRN은 짝 차이의 분산 감소를 목표로 하는 방법이다. Var(X−Y)=Var(X)+Var(Y)−2Cov(X,Y)이므로 분산 감소가 자동 보장되지는 않는다. 같은 시드를 설정하는 것만으로 의미가 대응되는 공동 환경이 확보된다는 주장도 아니다. 안정적 키 구현은 본 보고서 제안이다.

### 7.3 8.6일 유한 지평과 비용 장부

[프로젝트 설정 및 제안] 비용은 교통 지연 자체의 단일 함수가 아니다. 공동 지연은 상류와 조립 재고 부족, 배차 자원 경쟁, 도크 도착 집중으로 영향을 전달할 수 있으므로 엔진 전체를 짝비교한다. 인과 기작은 TAKT 구조에 대한 가설이며 현재 판에서의 정량 결과는 not found.

사용자 제공 장부의 형식을 적으면

$$
C_{\rm stop}=\sum_{p,t}c_p^{stop}\,\mathbf1\{\text{수요 존재, 자재 부족으로 배치 시작 불가}\},
$$
$$
C_{\rm late}^{close}=\sum_{o:C_o\le H}
r_o q_o\max(0,C_o-d_o),
$$
$$
C_{\rm total}=C_{\rm stop}+C_{\rm late}^{close}+C_{\rm wage}
+C_{\rm fuel}+C_{\rm depreciation}+C_{\rm inventory}+\cdots .
$$

H는 판 종료 틱, C_o 작지 종료 틱, d_o 납기 틱, q_o 수량, r_o 수량·틱당 지각 단가, c_p^{stop} 공장·틱당 정지 단가. 미종결 작지는 C_o=∞로 정의한다. 이 식들은 주어진 프로젝트 정의를 수식화한 것이며 공개 표준 장부의 공식이라는 뜻이 아니다.

$$
OTIF=\frac{\sum_{o:d_o\in[0,H]}\mathbf1\{C_o\le d_o\}}
{\#\{o:d_o\in[0,H]\}}.
$$

이것은 사용자 정의 작지 정시완결률이며 도로 트럭 정시 도착률이나 FHWA TTTR과 별개다. 내부 브리프상 종료 미결 작지의 지각 비용이 0이 되는 의심 결함이 있다. 공동혼잡을 검증하면서 종료 미결 작업의 지각비용 왜곡에 따른 정책 순위 역전을 교통 모형의 효과로 오인하지 말아야 한다. 정책 실험에는 아래 진단 보조 장부를 권고한다.

$$
C_{\rm late}^{accrued}(H)=
\sum_{o:d_o\le H}r_o q_o
\max(0,\min(C_o,H)-d_o).
$$

이는 H까지 누적된 지각량이며 종료 후 미래 지각 비용이나 완결까지의 총 지각을 추정하는 식은 아니다. 기존 장부를 이번 변경에서 몰래 대체하지 않는다. 작지 정의·부분 완결 여부에 맞춰 후속 별도 장부 연구에서 판정한다. 사용자 제공 내부 브리프 00-PROJECT-BRIEF.md 및 사용자 맥락, 공개 원문 URL: not found. 수식은 해당 비용 정의에서 유도한 진단 제안이다.

### 7.4 교통모형과 배차정책을 교차 실험

[제안] 기존 dispatch A와 후보 B를 I와 F 등 동일 교통 모델별로 비교한다. 먼저 dispatch를 고정하여 교통모형 검증을 마치고, 그 다음 2×2 교차 실험을 실행한다. 세계 시나리오 s를 공유하여

$$
D^M_s=C(B,M,s)-C(A,M,s),\qquad
\Gamma_s=D^F_s-D^I_s
$$

를 기록한다. D는 동일 교통모형에서 정책 효과, Γ는 공동충격 반영에 따른 정책 효과의 변화다. 평균·짝 신뢰구간과 OTIF 차, 동시 자재부족, 정지 지속시간, 종료 미결/지각 작지 수, 트럭 가동률·운전시간 위반, 도크 대기, 비용 구성별 분해를 제시한다. 정책이 다른 시간에 링크에 진입하여 실제 T가 달라지는 것은 공정한 결과이며 강제로 같은 이동시간을 주는 것이 CRN의 목적이 아니다.

현지 교통 자료가 없으면 외부에서 얻은 관측 교통장을 구조 검증용으로 적용하고, 가정한 인자 강도별 스트레스 실험은 synthetic sensitivity라고 표시한다. 스트레스 범위 수치와 허용오차는 실제 계수 추정과 구분한다. 독립 모델보다 상관모델이 반드시 비용을 증가 또는 감소시킨다는 주장은 하지 않는다.

## 8. 작업 순서와 완료 조건

| 단계 | 산출물 | 판정 조건 |
|---|---|---|
| P0 | 계획 행렬/실측 관측/실현 궤적 스키마 분리, 데이터 출처 기록 | 단위·방향·도로 구간·차종·시각·결측 정책 검증 |
| P1 | 고정 dispatch에서 I 및 관측 R 구현 | 기존 결정론 모드 회귀 테스트, 데이터 replay 일치, 시간대별 Q50/Q95 검사 |
| P2 | 공통인자 F와 짝 시나리오 manifest | 같은 회랑/슬롯 공유, 다른 시드 다양성, PSD 및 주변분포 단위 테스트 |
| P3 | 보류일 공동 지각 검증, 필요시 F+ | 사전 허용오차·신뢰구간 기준, 교통 데이터 층별 검증 |
| P4 | 고정된 교통 세계 위 정책 A/B 비교 | 기존 판정 계약의 비용/정시율/법적 위반/미결 작지 조건 및 별도 공동 위험 지표 |
| P5 | 지역별 승인 | 독일/체코/일본/한국/미국 판마다 현지 커버리지·실측 판정; 실패/미검증은 명시 |

단위/통합 테스트 제안:

1. λ=a=ψ=0이고 회랑 인자를 끄면 서로 다른 링크/슬롯의 독립 대조군과 일치한다(같은 물리 링크·슬롯의 세계를 공유하는 정의는 유지).
2. 하나의 공통인자만 남기면 정해진 링크/슬롯의 U가 동일 방향으로 움직이는지를 확인한다. 물리 시간이 같은 회랑 다수 트럭을 재생하는 테스트를 둔다.
3. 주변분포의 Q50/Q95는 I/F에서 같도록 검정하되, 실현 동적 진입시간 분포는 달라질 수 있음을 따로 검사한다.
4. 시간 슬롯 경계, 현지 일광절약시간/자정, 도로 진입 직전/직후, 긴 링크, 폐쇄/재개 및 경로 없음에 대한 시계·상태 처리 검증.
5. 같은 시드, 같은 초기 상태, 동일 외생 세계에서 이벤트 실행 순서 변경 또는 저장/복원 후 교통 입력이 일치하는지 확인.
6. 실제 교통 자료의 시간 범위 바깥을 요청하면 silently 재사용하지 않고 미지원 표시. 미관측 링크에서 surrogate 사용 시 모델 검증의 커버리지 별도 보고.
7. 계획 행렬의 평균값을 실현 정답처럼 사용하려는 데이터 결합을 스키마로 거부.
8. toy example에서 독립/공통 충격의 공동 확률 차이를 확인하고 지각 기준과 약속시각의 경계 조건을 시험.

이 항목들은 구현 및 사전등록 판정 제안이다. 외부 문헌이 TAKT 구현을 이미 시험한 것은 아니다.

## 9. 증거 수준, 조사 한계 및 not found 목록

| 항목 | 판정 |
|---|---|
| 공식 TTTR, 시간대, 집계 | 확립; CFR/FHWA 확인 |
| 도로별/시차별 상관 존재 | 해당 호주·중국·미국 표본에서 확립 |
| 모든 링크가 양의 관계 | 기각할 수 있는 사례 존재; 음의 관계 관측 |
| 공통인자 Gaussian 모형이 가장 정확 | 미확립; 본 연구 MVP 제안, 꼬리 실패 가능 |
| 실제 트럭 지연의 보편적 주변분포 | not found; 서로 다른 도로와 상태에 동일 분포를 강제하지 않음 |
| Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg 각각의 실제 트럭 TTTR 분포·상관·AR 계수 | not found |
| 산업별/국가별 공통충격 모수 직접 이식의 검증 | not found |
| 2019 FHWA 도로 등급별 그래프의 정확한 숫자 표 | not found; 정성적 비교만 사용 |
| Amazon 실제 GPS 궤적/정차별 도착·출발 timestamp | 공개 스키마에서 not found |
| NPMRDS 모든 원자료의 익명 무제한 다운로드 | not found; 계정 및 계약 요구 확인 |
| 자동차 공급자–부품 공장–조립 공장의 paired 실제 공동 지각/정지비용 공개 자료 | not found |
| 허용오차 δ, 충분한 보류 날짜 수, t-copula ν, 회랑 factor loading·지속시간의 권고 실측 수치 | not found; 계약 및 검증 데이터로 결정 |
| 프로젝트에서의 모형 구현/보류일 replay/기각 실험 결과 | not found; 이번 연구는 설계·원문 조사, 코드 실행/데이터 다운로드/실제 계수 추정 미수행 |

원문 열람 범위: FHWA seed 2개와 AWS seed, CFR, Nature Scientific Reports, PLOS ONE, Guo 등 2019 저자 공개 PDF 본문, ATAP 2022 PDF 본문, FHWA Report to Congress 표 텍스트, FHWA FMT 본문 및 방법, Amazon 저널 논문과 데이터 구조, OSRM API 문서 등 확인. PDF 스크린샷 요청도 했으나 Guo/ATAP/FHWA PDF에 대한 이미지 추출은 캐시 오류로 실패하여 웹에서 반환된 본문 및 표 텍스트에 근거했다. 눈금에서 추정한 숫자는 사용하지 않았다. 일부 논문(예: Demarta/McNeil, Koenker/Hallock, Li 등)은 저널 접근 제한으로 공개 초록/서지·검색에 반환된 텍스트 또는 별도 공개 사본 범위만 활용했다. 현지 자료 제공 후보는 공개 설명까지 확인했으나 로그인·API 호출·파일 다운로드·지리 커버리지 실검증은 하지 않았다.

## 10. 주요 원문 목록

| ID | 저자/기관 · 연도 · 저널/보고서 | URL |
|---|---|---|
| S01 | US eCFR, 23 CFR Part 490 Subpart F, §§490.609–613 | https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-F |
| S02 | FHWA Office of Highway Policy Information, Traffic Data for Performance Management | https://www.fhwa.dot.gov/policyinformation/pubs/traffic-data-applications-highlights/traffic-data-for-performance-management.cfm |
| S03 | FHWA, Freight Performance Measure Primer, Chapter 4, FHWA-HOP-16-089 | https://ops.fhwa.dot.gov/Publications/fhwahop16089/chp4.htm |
| S04 | FHWA/FTA, Conditions and Performance, 25th ed., Chapter 4, Exhibits 4-12/13 (2018 data) | https://www.fhwa.dot.gov/policy/25cpr/pdf/CP25_Full_Report.pdf |
| S05 | FHWA, Freight Mobility Trends Report 2019, Section 2 | https://ops.fhwa.dot.gov/publications/fhwahop20073/ch2.htm |
| S06 | FHWA, Freight Mobility Trends Report 2019, Appendix A | https://ops.fhwa.dot.gov/publications/fhwahop20073/appendix_a.htm |
| S07 | FHWA, Travel Time Reliability: Making It There On Time, All The Time | https://ops.fhwa.dot.gov/publications/tt_reliability/ttr_report.htm |
| S08 | FHWA, NPMRDS and Application for Work Zone Performance Measurement (2020), FHWA-HOP-20-028 | https://ops.fhwa.dot.gov/publications/fhwahop20028/index.htm |
| S09 | RITIS, Get Access | https://ritis.org/access |
| S10 | Z. Guo, S. W. Wallace, M. Kaut (2019), INFORMS Journal on Computing 31(4):654–670 | https://doi.org/10.1287/ijoc.2019.0906 ; https://work.michalkaut.net/papers_etc/GuoEtAl2019.pdf |
| S11 | F. Guo, X. Gu, Z. Guo, Y. Dong, S. W. Wallace (2020), Scientific Reports 10:11821 | https://doi.org/10.1038/s41598-020-68810-9 ; https://www.nature.com/articles/s41598-020-68810-9 |
| S12 | A. Ermagun, S. Chatterjee, D. Levinson (2017), PLOS ONE 12(5):e0176853 | https://doi.org/10.1371/journal.pone.0176853 |
| S13 | ATAP / Transport and Infrastructure Council (2022), Road Reliability Measurement – Research Report, corrected | https://www.atap.gov.au/sites/default/files/documents/november-2022-atap-road-reliability-measurment-research-report_arrb-correction.pdf |
| S14 | P. Rachtan, H. Huang, S. Gao (2013), Transportation Research Record 2390 | https://doi.org/10.3141/2390-04 |
| S15 | R. Koenker, G. Bassett Jr. (1978), Econometrica 46(1):33–50 | https://doi.org/10.2307/1913643 ; https://people.eecs.berkeley.edu/~jordan/sail/readings/koenker-bassett.pdf |
| S16 | R. Koenker, K. F. Hallock (2001), Journal of Economic Perspectives 15(4):143–156 | https://doi.org/10.1257/jep.15.4.143 |
| S17 | L. Li, B. Ran, J. Zhu, B. Du (2020), Applied Soft Computing 93:106387 | https://doi.org/10.1016/j.asoc.2020.106387 |
| S18 | S. Demarta, A. J. McNeil (2005), International Statistical Review 73(1):111–129 | https://doi.org/10.1111/j.1751-5823.2005.tb00254.x |
| S19 | D. Merchán et al. (2022 online), Transportation Science 58(1):8–11 | https://doi.org/10.1287/trsc.2022.1173 ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md |
| S20 | OSRM, API documentation v5.24.0 | https://project-osrm.org/docs/v5.24.0/api/ |
| S21 | H. R. Künsch (1989), Annals of Statistics 17(3):1217–1241 | https://doi.org/10.1214/aos/1176347265 |
| S22 | T. Gneiting, A. E. Raftery (2007), Journal of the American Statistical Association 102(477):359–378 | https://doi.org/10.1198/016214506000001437 ; https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf |
| S23 | P. Glasserman, D. D. Yao (1992), Management Science 38(6):884–908 | https://doi.org/10.1287/mnsc.38.6.884 |
| S24 | Caltrans PeMS, 공식 데이터 안내 | https://dot.ca.gov/programs/traffic-operations/mpr/pems-source ; https://pems.dot.ca.gov/ |
| S25 | FHWA NGSIM, 공식 궤적 자료 | https://catalog.data.gov/dataset/next-generation-simulation-ngsim-vehicle-trajectories-and-supporting-data |
| S26 | FHWA, Does Travel Time Reliability Matter?, 측정 정의 | https://ops.fhwa.dot.gov/publications/fhwahop19062/whatis.htm |

## 11. 최종 권고 ↔ 직접 지원 근거

| TAKT에 대한 권고 | 지원 원문 URL |
|---|---|
| 출발시각별 도로 링크, OD 경로, 도크/서비스 경계를 분리하고 실현 진입시각으로 다음 링크를 계산 | https://doi.org/10.1287/ijoc.2019.0906 ; https://ops.fhwa.dot.gov/publications/fhwahop19062/whatis.htm |
| 시간대·도로 등급·차종별 조건부 Q를 사용하고 TTTR은 Q95/Q50 및 별도 규정 집계로 보고 | https://doi.org/10.2307/1913643 ; https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-F ; https://ops.fhwa.dot.gov/publications/fhwahop20073/ch2.htm |
| 동일 회랑/시간대에 공동 지속 충격을 부여하되 음의 대체경로 관계 및 꼬리 의존을 검사 | https://www.nature.com/articles/s41598-020-68810-9 ; https://doi.org/10.1371/journal.pone.0176853 ; https://www.atap.gov.au/sites/default/files/documents/november-2022-atap-road-reliability-measurment-research-report_arrb-correction.pdf ; https://doi.org/10.1111/j.1751-5823.2005.tb00254.x |
| FHWA 집계 자료, OSRM/Amazon 계획 행렬, 실제 차량 궤적을 구분 | https://ops.fhwa.dot.gov/publications/fhwahop20028/index.htm ; https://ritis.org/access ; https://doi.org/10.1287/trsc.2022.1173 ; https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md ; https://project-osrm.org/docs/v5.24.0/api/ ; https://catalog.data.gov/dataset/next-generation-simulation-ngsim-vehicle-trajectories-and-supporting-data |
| 현지 날짜·회랑 단위로 보류 혼잡일 재생 및 사전 허용오차 기반 공동 지각 과소추정 기각 | https://doi.org/10.1287/ijoc.2019.0906 ; https://doi.org/10.1214/aos/1176347265 ; https://doi.org/10.1198/016214506000001437 (허용오차 및 구체 판정 규약은 TAKT 제안) |
| 동일 외생 교통장으로 정책 짝비교; 국가별 추정/승인, 종료 미결 장부를 별도 진단 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1038/s41598-020-68810-9 ; 프로젝트 내부 브리프 00-PROJECT-BRIEF.md (공개 URL: not found) |
