---
id: E103-webgpt
question_id: E103
domain: simulation-evaluation
source: webgpt
title: 지배 비용 항이 다른 시나리오로 정책 효과를 일반화하는 조건
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-boards-20261128.md — 판별 지배 항과 변동성이 달라 한 판의 식을 옮기기 어려움
---
# E103 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E103 연구보고서 — 구조가 다른 시뮬레이션 사이의 스케줄링 정책 전이 검증

작성일: 2026-11-28. 연구 범위: 제조 작업 배정·순서 결정과 물류 배차·배송 결정, 확률적 이산사건 시뮬레이션(DES), 유한 실행 구간, 시나리오별 정책 비교 및 외적 타당성.

## 0. 결론과 근거 수준

**권고: 채택할 것은 특정 스케줄링 알고리즘이 아니라, 시나리오 단위 봉인 검증 + 판 내부 짝 비교 + 판 사이 이질성 및 최악 판 불확실성 + 배포 모집단 표준화라는 평가 계약이다.**

- [확립] 시뮬레이션 타당성은 사용 목적과 실험 조건에 종속된다. 여러 조건에서 통과하더라도 모든 조건에서 정확하다는 보장은 없다. Sargent (2013), Journal of Simulation 7, 12–24, https://doi.org/10.1057/jos.2012.20 ; 원문 https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf
- [직접 실험 근거] 그래프 기반 작업 순서 결정 정책은 학습하지 않은 더 큰 job-shop 인스턴스에서도 개선을 보였고, 운송 경로의 규모·공간 분포를 함께 바꾼 시험에서도 학습 방식에 따라 전이 성능이 달랐다. 그러나 두 연구 모두 특정 문제 정의와 비교 기준에 한정된다. Zhang et al. (2020), NeurIPS 33, https://papers.nips.cc/paper_files/paper/2020/file/11958dfee29b6709f48a9ba0387a2431-Paper.pdf ; Zhou et al. (2023), ICML, PMLR 202, https://proceedings.mlr.press/v202/zhou23o.html
- [확립된 통계 방법의 적용] 여러 집단의 효과를 합칠 때 평균의 신뢰구간과 새 집단 효과의 예측구간은 별개다. Higgins, Thompson & Spiegelhalter (2009), JRSS A 172(1), 137–159, https://doi.org/10.1111/j.1467-985X.2008.00552.x
- [일반적 실무를 응용한 제안] 학습·선택을 제외한 새 시나리오 전체에서 같은 정책과 기준 정책을 재시험한다. 한 시나리오를 통째로 빼는 internal-external validation은 임상 예측 연구에서 발전한 방법이며 여기서는 시뮬레이션 정책에 유추 적용한다. Steyerberg & Harrell (2016), Journal of Clinical Epidemiology 69, 245–247, https://pmc.ncbi.nlm.nih.gov/articles/PMC5578404/
- [미확립] 자동차 부품 조립망과 반도체 공정에서 같은 정책이 언제나 일정 비율의 비용 개선을 달성한다는 직접 증거: not found. 범용 전이 계수, 최소 필요 판 수의 보편 정답, TAKT의 독립 현장 검증 수치: not found. 따라서 보고서의 실험 문턱값은 제안이지 표준이나 실측값이 아니다.

### 0.1 조사 방법, 가정, 제한

일반 채팅의 웹 검색으로 scheduling policy generalization, cross-size/distribution VRP, semiconductor simulation testbed, dynamic VRPTW, common random numbers, internal-external validation, transportability, random-effects prediction interval, Bonferroni 등의 검색어를 교차 조사했다. 학술지·학회 원문, 저자 공개 원문, 공식 벤치마크 README와 기관 핸드북을 우선하였다. NeurIPS·ICML 논문 표와 통계/시뮬레이션 문헌의 PDF 페이지를 확인했다. 체계적 문헌고찰이나 메타분석 논문을 작성한 것은 아니며 검색 누락 가능성이 있다. 일부 원문 링크는 접근 제한 또는 캐시 오류가 있어 검색 색인에 나타난 저자 원문/공식 설명으로 보완하고 해당 제한을 표시했다.

가정: 정책 A와 현행 기준 B를 동일한 실행 가능 행동 공간에서 비교한다. 정책 결정은 온라인이며 미래 실제 사건과 난수는 제공하지 않는다. 시나리오란 단순히 seed가 다른 실행이 아니라 공정/물류 그래프, 자원, 처리능력, 도착·수요 과정, 제약 및 교란 법칙을 함께 고정한 구성이다. 같은 시나리오의 시드를 바꾸는 것은 구조 전이가 아니다. 프로젝트 내부 원자료·운영 모집단 빈도·검증용 실제 공장 데이터를 확보하지 못했으므로 수치 결과의 실제 적용을 주장하지 않는다. 아래 수식과 코드의 설계 상수는 연구자가 제안하거나 직접 계산한 값으로, 문헌 수치와 구분한다.

근거 표기: [확립] 수학적 항등식·문헌에 정립된 방법, [문헌 실험] 논문 조건 내 관찰, [실무/제안] E103에 적용할 권고, [논쟁/한계] 외삽 또는 가정에 따라 달라지는 주장. 모든 외부 출처 URL을 본문과 마지막 근거표에 직접 기재한다.

## 1. (a) 조작적 정의: 무엇을, 어느 단위에서, 어떤 정보로 판단하는가

### 1.1 정책과 판의 정의

[실무/제안] 판 s를 다음의 환경 명세로 보존한다.

$$
M_s=(G_s,\mathcal S_s,\mathcal A_s,P_s,O_s,\ell_s,H_s,\nu_s).
$$

G: 공정·운송 연결 그래프; S: 시스템 상태 공간; A: 실행 가능 행동 공간; P: 전이 법칙; O: 정책이 실제로 관측하는 정보 생성 법칙; ℓ: 비용 함수(비용 단위/사건 또는 비용 단위/시간); H: 평가 종료 시각(분, 초 또는 tick); ν: 초기 상태 및 외생 조건의 분포. 시나리오 s는 이 항목들의 버전으로 정의한다. 서로 다른 공장 크기라도 그래프와 관측·제약 의미가 같으면 규모 전이, 경로·선후행·용량·고장 법칙이 달라지면 구조/동역학 전이로 별도 표시한다.

정책 π는 결정시각 t의 가용 정보 I에서 실행 가능한 행동 a를 정한다.

$$
a_t\sim\pi_\theta(\cdot\mid I_{s,t}),\qquad
a_t\in A_s(I_{s,t}),\qquad
I_{s,t}=\sigma(X_s,o_0,\ldots,o_t,a_0,\ldots,a_{t-1}).
$$

θ는 동결 파라미터(무차원 또는 모델별 단위), X_s는 배포 전에 알 수 있는 구조 설명자, o_t는 시각 t까지의 관측. σ는 정보 집합이 생성하는 시그마 대수 표기이다. 정보가 완전하지 않을 경우 이력에 의존해도 된다. 정책 인터페이스가 달라지는 전이에서는 공통 의미를 가진 관측·행동 어댑터를 먼저 검증한다. 원 논문의 유관 사례: Zhang et al. (2020), §4.1의 가용 공정 선택 및 그래프 상태 https://papers.nips.cc/paper_files/paper/2020/file/11958dfee29b6709f48a9ba0387a2431-Paper.pdf ; ORTEC/EURO Meets NeurIPS (2022)의 순차 주문 공개 및 온라인 행동 제약 https://ortec.github.io/euro-neurips-vrp-2022/ .

| 항목 | 제조 결정 | 운송 결정 | 기록 단위/시점 |
|---|---|---|---|
| 행동 | 가용 설비에 대기 작업/lot 배정, 대기 | 차량과 운행 묶음 선택, 출발·보류 | 결정 기회 1건 |
| 가용 정보 | 현재 WIP, 설비 상태, 공개된 작지·공정 경로·예정 처리 시간·납기 | 현재 재고, 확정 수요, 도크 상태, 알려진 시간표·차량 상태·운행 가능 제약 | 결정 직전 snapshot |
| 금지 정보 | 실제 미래 고장·미공개 수요·실제 처리 시간 난수·사후 원인 라벨 | 미래 실제 주문·정체 난수·사후 최적 경로 | 미래 정보 접근 검사 |
| 결과 | 납기 지연, 생산량, WIP, 비용, 품질 | 정시율, 결품·정지, 비용, 위반 | 실행 전체 및 사전 정의한 집계 기간 |

위 표는 프로젝트용 인터페이스 제안이다. 근거: Zhang et al. (2020), 위 원문; Reijnen et al. (2026), Annals of Mathematics and Artificial Intelligence, https://doi.org/10.1007/s10472-026-10007-3 ; ORTEC 공식 환경 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

[주의] 정적 JSSP/VRP에서 처음부터 전체 주문과 처리시간이 주어지는 실험은 온라인 제어의 정보 제약을 충족하지 않는다. ORTEC은 미래 정보를 이용하는 hindsight oracle을 배포 가능한 정책에서 제외한다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart

### 1.2 표본 단위의 계층

| 계층 | 독립성/역할 | 잘못된 분모 |
|---|---|---|
| 의사결정 | 정책 행동을 기록하는 관측 행 | 결정 횟수를 독립 전이 표본으로 계산 |
| 작지/lot/배송/고장 | 실행 내부 결과 측정 | 같은 실행의 상호의존 주문을 독립 복제로 처리 |
| 시드 짝 (s,r) | 고정 판에서 A/B가 공유하는 외생 세계 1개 | 양 팔을 독립 관측 두 개로 계산 |
| 구조 시나리오 s | 새로운 구조로의 전이를 판정하는 기본 군집 | 동일 원본 판의 파라미터 미세 변형을 독립 공장으로 취급 |
| 시나리오 계열/원천 | 같은 그래프·생성기·원본 공장에서 파생된 판의 상위 군집 | 같은 원천을 train과 test로 분산 |

[실무/제안] 판 안에서 통계적 반복 단위는 독립 시드 짝이고, 새 판 모집단에 대한 반복 단위는 구조 판 또는 더 높은 원천 계열이다. 판마다 독립 시드를 써야 한다. 여러 판에서 외생 시계열까지 실제로 공유하면 판간 효과의 공분산도 보존한다. 반복 측정 단위가 다르다는 점과 군집 단위 검증 원리는 Clark (1990), Winter Simulation Conference (WSC), 367–371, https://informs-sim.org/wsc90papers/1990_0066.pdf ; Steyerberg & Harrell (2016), https://pmc.ncbi.nlm.nih.gov/articles/PMC5578404/ 에 근거한다. 행 수가 커져도 독립 구조 수가 늘지는 않는다(정의상).

### 1.3 결과 지표 및 분모

비용은 작을수록 좋고, 아래의 효과 D는 클수록 좋게 부호를 통일한다. 공정별 물리량은 별도 보고하고 비용 환산에는 고정한 환율·가격표·물리 단위를 사용한다.

$$
D_{sr}=Y_{sr}(B)-Y_{sr}(A),\quad
\Delta_s=E_r[D_{sr}\mid M_s].
$$

Y는 한 실행의 비용(비용 단위/run) 또는 일관되게 정의한 납기 지연(시간 단위/job), D와 Δ도 동일 단위다. 정책별 실행 길이가 다르면 총액과 단위 시간/고정 주문당 값을 구별한다. 절대 차이가 비교 가능하지 않을 때 아래 중 하나를 주지표로 미리 지정한다.

$$
R_s=100\frac{E[Y(B)]-E[Y(A)]}{E[Y(B)]},\qquad
\widetilde R_s=E\left[100\frac{Y(B)-Y(A)}{Y(B)}\right].
$$

단위는 %, 분모는 각각 기준 비용의 기댓값 또는 해당 시드 기준 비용이며 양수일 때만 정의한다. 둘은 일반적으로 다른 estimand다. 0 분모는 제외로 숨기지 말고 절대 차이와 0 발생 횟수를 기록한다. R_s의 구간은 짝을 통째로 재표집하거나 적합한 비율 추정 방법으로 계산한다.

$$
N_{sr}=\sum_j 1\{d_j\in[0,H_s]\},\qquad
OTIF_{sr}(a)=100\frac{\sum_j 1\{d_j\in[0,H_s],\,C_j(a)\le d_j,\,\text{완료수량}_j\ge q_j\}}{N_{sr}}.
$$

d_j: 납기(시간/tick), C_j: 완료 시각(미완료는 +∞), q_j: 주문량(개 또는 lot), N: 평가 구간 내 납기 도래 주문 수(개). 부분 납품은 분자에 넣지 않는다. OTIF 개선은 A−B, 단위 percentage points(pp), N=0이면 미정의. 정시율의 프로젝트 의미와 실제 고객 주문·수량 규약이 다를 경우 그 차이를 명시한다. 같은 외생 주문 묶음을 비교하는 것이 원칙이다. 정책이 주문 수락을 결정한다면 잠재 수요 기준 분모와 수락률을 함께 공개한다.

$$
C_{\max}=\max_j C_j,\quad T_j=(C_j-d_j)_+,\quad
\bar T=N^{-1}\sum_{j=1}^N T_j.
$$

C_max는 시각 0 기준 makespan(시간), T_j는 지각(시간), 평균 지각은 시간/job. 원 논문의 makespan 목표와 정의는 Zhang et al. (2020), §3, https://papers.nips.cc/paper_files/paper/2020/file/11958dfee29b6709f48a9ba0387a2431-Paper.pdf ; 아래의 유한 종료 장부는 프로젝트용 정의이다.

종료 H에서 완료된 주문만 지각 비용을 지급하는 방식은 미완료 주문의 이미 발생한 지각을 누락할 수 있다. [제안] 비교용 발생 장부는 종료까지의 지각 누적을 사용하거나 사전에 정한 공통 drain 구간을 적용한다.

$$
L_H(a)=\sum_{j:d_j\le H}q_j c_j[\min(C_j(a),H)-d_j]_+ .
$$

c_j: 비용/(수량·시간), q_j: 고정 주문 수량, C=∞이면 min(C,H)=H. 단위는 비용. 이는 종료까지 발생한 지각이며 향후 지각 비용까지 추정하는 것은 아니다. 이미 구간 이전에 늦은 주문의 이월 비용은 시작 경계에서 차감하는 별도 규약을 적용한다. 부분 완료를 허용하는 실제 계약에서는 주문 총수량 방식인지 남은 수량 적분 방식인지 별도 결정한다. 정책별 미완료 건수, 잔여 수량, 잔여 작업시간, 정지 비용, 안전/법규 위반을 별도 보고한다. 이 보정의 정확한 산업 표준 단가: not found. 사전 의도에 맞는 지표·검증 기준의 근거: Sargent (2013), https://doi.org/10.1057/jos.2012.20 .

## 2. (b) 시나리오 설명자, 효과 수정, leave-one-scenario-out 검증

### 2.1 구조 설명자의 사전 등록

[실무/제안] 모든 X는 정책 적용 이전에 정해진 물리·수요 입력 또는 공통 외생 데이터를 이용한다. 정책 결과로 생긴 실제 이용률·WIP·완료 주문은 효과 수정 설명자로 그대로 사용하지 않는다.

| 후보 설명자 X | 정의·단위 | 구조가 효과를 바꿀 수 있는 가설(검증 대상) |
|---|---|---|
| 작업/공급 구조 | 노드 수 V, 간선 수 E, E/[V(V−1)] (self-loop 제외 방향 그래프, 무차원), 최장 선후행 깊이(단계), 조립 fan-in(부품 종류 수), 재진입 공정 비율(재방문 작업단계/전체 단계) | 국소 우선순위와 네트워크 결품 비용의 순위가 달라질 수 있음 |
| 용량·부하 | 자원 m의 ρ_m=λE[Σ_{k∈route:m}p_k]/c_m, λ 작업/시간, p 시간/작업, c 병렬 자원 수; 최대 ρ_m, 병목 수 | 병목과 유휴 자원의 위치 변화로 효과 수정 |
| 변동 | 도착 간격 CV=SD/mean, 처리시간 CV, 외생 수요의 자기상관 및 계절성 | 미래 예측 가치 차이 |
| 납기·재고 | 여유시간/(명목 남은 처리시간), 재고/(예정 소비량/시간) (시간), 납기 규약 | 비용-정시율 trade-off 변화 |
| 운송 | 평균 거리(km), 비대칭 travel matrix, 자원 수, 용량/수요, 도크 수·서비스 시간(분) | 묶음 배송과 보류의 기회비용 |
| 고장 | 고장 위험률(1/시간), MTBF·MTTR(시간), 사전 정의한 원인 층·강도, 공통 충격 여부 | 회복 행동의 가용성·효과 변경 |
| 관측·행동 계약 | 센서 지연(초), 의사결정 주기(초), 행동 제약 버전, 계산 제한(벽시계 초/결정) | 동일 정책으로 실행 가능 여부 |

부하 ρ 식은 명목 평균 부하의 정의이며 재진입·배치·set-up·고장이 있는 전체 시스템의 실제 이용률이나 안정성 보장이 아니다. 설명자와 가설은 E103 설계안이다. 관련 자료가 실제로 제공하는 구조 차이: Kopp, Hassoun, Kalir & Mönch (2020), IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531, https://doi.org/10.1109/TSM.2020.3001933 ; Reijnen et al. (2026), https://link.springer.com/article/10.1007/s10472-026-10007-3 ; Uchoa et al. (2017), European Journal of Operational Research 257(3), 845–858, https://doi.org/10.1016/j.ejor.2016.08.012 .

### 2.2 배포 모집단과 희귀 고장 과표집

[확립된 표준화 원리의 응용] 배포 모집단 P*는 사용 예정 공장/판, 기간, 외생 수요와 고장 강도 분포를 포함한다. 테스트 분포 Q는 희귀 고장을 많이 주입하도록 설계할 수 있으나 Q의 단순 평균은 P*의 효과와 일치한다고 가정할 수 없다. 층 z=(구조 계열, 사전 지정 고장 조건 등)의 비중을 p_z^*라 하고, 각 층에서 독립 짝 평균을 구한다.

$$
\Delta^*=\sum_z p_z^*\Delta_z,\quad
\widehat\Delta^*=\sum_z p_z^*\bar D_z,\quad
\sum_z p_z^*=1,\quad
\widehat{Var}(\widehat\Delta^*)=\sum_z(p_z^*)^2s_z^2/n_z.
$$

p_z^*는 배포 단위 기준 비율(무차원), n_z는 해당 층의 독립 시드 짝 수, s_z는 짝 차이의 표본 SD(결과 단위). 마지막 식은 서로 독립인 층과 고정한 비중에서 성립한다. 같은 실행에 복수 고장이 들어가면 고장마다 독립 짝으로 세지 않고 실행/시드 군집으로 공분산을 반영한다. 비중도 추정한 경우 비중 추정 불확실성까지 포함한다. 표본 분포 비중 q_z가 알려지면 각 독립 단위에 w_z=p_z^*/q_z를 부여할 수 있다(양의 p*에 대해 q_z>0). 직접 층화 평균과 일치하도록 표본 설계에 맞춘다. 원 논문: Dahabreh, Petito, Robertson, Hernán & Steingrimsson (2020), Epidemiology 31(3), 334–344, https://doi.org/10.1097/EDE.0000000000001177 ; 저자 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9066547/ .

예: 테스트에서 고장 A와 B를 각각 절반씩 주입하되 배포상 비중을 0.99, 0.01로 가정한다면, 각 층 개선량의 배포 평균은 0.99Δ_A+0.01Δ_B이지 0.5Δ_A+0.5Δ_B가 아니다. 이 수치는 산술 예시이며 실제 빈도는 not found. 두 평균을 모두 보존하되 하나는 스트레스 균등평균, 다른 하나는 배포 가중평균으로 명명한다. 실제 비중이 없으면 임의로 채우지 말고 가중치 민감도 분석과 판별 결과만 제공한다.

연속 X로 일반화하면

$$
\Delta^*=\int m(x)\,dP^*(x),\quad
m(x)=E[D\mid X=x],\quad
w(x)=\frac{dP^*}{dQ}(x).
$$

D는 같은 외생 조건에서의 A/B 차이, m(x)는 조건부 효과(결과 단위), P*와 Q는 확률분포. 식별에는 동일한 정책·결과 정의, X를 조건으로 한 효과 전이 가능성, 목표 X가 시험 X에서 지지되는 조건(positivity/support)이 필요하다. 조건부 효과가 같다는 가정은 관측하지 않은 구조에는 자동으로 성립하지 않는다. Dahabreh et al. (2020), 위 원문. 시뮬레이터가 생성한 고장 라벨을 정책에 제공하는 행위와 평가 층화에만 쓰는 행위를 구분해야 한다.

### 2.3 짝 비교와 공유 기준판의 공분산

[확립] 공통 난수(CRN)는 차이의 분산을 줄일 수 있지만 반드시 줄이는 것은 아니다. Glasserman & Yao (1992), Management Science 38(6), 884–908, https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; Clark (1990), https://informs-sim.org/wsc90papers/1990_0066.pdf .

$$
\bar D_s=\frac1{n_s}\sum_{r=1}^{n_s}D_{sr},\qquad
s_s^2=\frac{\sum_r(D_{sr}-\bar D_s)^2}{n_s-1},\qquad
v_s=s_s^2/n_s.
$$

n_s는 독립 시드 짝 수(개), s_s^2는 효과 분산(결과 단위의 제곱), v_s는 평균 추정량 분산. 근사 정규인 독립 짝 차이에 대한 양측 구간:

$$
CI_s=\bar D_s\pm t_{1-\alpha/2,n_s-1}\sqrt{v_s}.
$$

$$
Var(Y_B-Y_A)=Var(Y_B)+Var(Y_A)-2Cov(Y_B,Y_A).
$$

같은 시드 숫자라도 정책이 난수 호출 순서를 바꾸면 의미상 같은 외생 사건이 보장되지 않는다. [실무/제안] 주문 도착·처리시간·교란을 외생 ID별로 별도 스트림에 배정하거나 사전에 생성해 공유한다. 고장 시간이 사용량에 종속되는 경우 동일 외생 수명 임계값을 공유하되 발생 시각 자체를 강제로 같게 하지 않는다. 다른 시드 짝의 독립성과 A/B 상관을 로그로 확인한다. 기준과 후보의 marginal distribution이 의도한 분포인지 먼저 확인한다.

기준 B를 A와 C의 비교에 재사용할 때 D_A=B−A, D_C=B−C이고 다음 항등식이 성립한다.

$$
Cov(D_A,D_C)=Var(B)-Cov(B,C)-Cov(A,B)+Cov(A,C).
$$

같은 기준 실행 ID를 복제 저장해도 정보가 추가되지 않는다. 동일 시드의 정책 벡터를 재표집하는 짝 bootstrap, 블록 모형 또는 다변량 공분산을 사용한다. 각 차이 자체의 표준오차는 해당 짝 차이로 구할 수 있지만, 차이를 모아 후보들을 선별·순위화하거나 여러 실험을 합칠 때 의존성을 처리한다. Dunnett (1955), Journal of the American Statistical Association 50, 1096–1121, https://doi.org/10.1080/01621459.1955.10501294 은 공통 대조군 비교의 고전 문헌이다. 고전 Dunnett의 오차 공분산 조건이 임의의 CRN 설계에서 자동 성립하지 않으므로 본 보고서는 NIST의 Bonferroni 또는 짝 벡터 기반 동시추론을 권고한다. https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm

[실무/제안] 필요 복제 수는 고정 판에 대한 초기 계획으로 n≈(z_(1−α/2)σ_D/h)^2를 사용한다. h는 원하는 신뢰구간 반폭, σ_D는 독립 예비 짝에서 얻은 SD(동일 단위), z는 표준정규 분위수. 적은 표본·꼬리가 긴 비용·여러 판 동시 판정이면 t 또는 군집 재표집으로 재검토하고 반복 중간 결과를 보고 유리할 때 정지하지 않는다. 보편 최소 시드 수: not found. 복제 수와 종료 조건의 근거: Averill M. Law (2020), WSC, https://ieeexplore.ieee.org/abstract/document/9383993 ; Clark (1990), 위 원문.

### 2.4 효과 수정 및 판간 이질성

[확립된 방법의 응용] 판별 추정량을 먼저 만들고, 그 판들의 효과를 분석하는 2단계 모형을 사용한다.

$$
\bar D_s\mid\delta_s\sim N(\delta_s,v_s),\qquad
\delta_s=\beta_0+\beta^TX_s+u_s,\qquad u_s\sim N(0,\tau^2).
$$

X_s는 사전 정의된 판 설명자 벡터, β_0는 기준 X에서의 효과, β_i는 설명자 단위당 효과 변화, u_s는 설명자로 설명되지 않는 판 효과, τ^2는 판간 분산(결과 단위 제곱). 같은 원천 판의 계열에는 추가 군집 항을 두거나 계열별로 분석한다. 정규성과 교환가능성은 가정이며, 다른 업종의 효과 분포를 무조건 하나로 묶는 것은 아니다.

동일 모형을 실행 원자료로 구현하는 예:

$$
Y_{sra}=\alpha_s+b_{sr}-a(\beta_0+\beta^TX_s+u_s)+\epsilon_{sra},
\quad a=0\ (B),\ 1\ (A).
$$

α_s는 판별 기준 수준, b_sr은 공유 외생 세계의 짝 효과, ε는 나머지 오차. a×X가 효과 수정이다. 팔별 이분산·CRN 공분산이 있는 경우 모형에 반영한다. 수정 효과는 서로 다른 판의 유의성 표시를 비교하는 것이 아니라 β 또는 사전 지정 대조 Δ_s−Δ_t로 직접 검정한다.

판 수 K, 고정효과 가중치 w_s=1/v_s에서:

$$
\hat\mu_F=\frac{\sum_sw_s\bar D_s}{\sum_sw_s},\quad
Q=\sum_sw_s(\bar D_s-\hat\mu_F)^2,\quad
I^2=\max(0,(Q-K+1)/Q)\times100\%.
$$

Q=0일 때 I²=0으로 약속한다. I²는 관측 이질성의 상대적 척도이지 개선되는 판 비율이 아니며 판 내 표준오차에 의존한다. 단위가 실제 개선량과 같은 τ(표준편차)와 판별 결과를 우선한다. 독립 판, 양의 v_s, 비교 가능한 효과가 전제다. DerSimonian–Laird 모멘트 예:

$$
\hat\tau^2_{DL}=\max\left(0,\frac{Q-(K-1)}{\sum_sw_s-\sum_sw_s^2/\sum_sw_s}\right),\quad
w_s^*=(v_s+\hat\tau^2)^{-1},\quad
\hat\mu_R=\frac{\sum_s w_s^*\bar D_s}{\sum_s w_s^*}.
$$

이는 쉽게 재현 가능한 보조 추정량이다. 실제 분석에서는 REML 추정과 HKSJ 조정 또는 명시적 prior의 Bayesian 민감도 분석을 검토한다. inverse-variance 평균은 배포 비중을 반영하는 평균이 아니다. K가 매우 작을 때 τ²=0 추정이나 Q 비유의로 동질성을 선언하지 않는다.

표준 참고: Deeks, Higgins, Altman, McKenzie & Veroniki (2024), Cochrane Handbook v6.5, Ch.10 §§10.10–10.11, https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10 ; Higgins, Thompson & Spiegelhalter (2009), https://doi.org/10.1111/j.1467-985X.2008.00552.x .

[한계] Cochrane 핸드북의 경험적 권고는 메타회귀 설명자 하나당 대략 10개 연구를 확보하라는 것이다. 이는 공장 수에 대한 법칙이 아니라 작은 K에서 복잡한 효과 수정 모형을 피해야 한다는 경고로 인용한다. 5개 판에서 여러 설명자를 동시에 회귀해 전이 법칙을 발견했다고 주장하지 않는다. 시드를 추가하는 것과 구조를 추가하는 것은 대체 관계가 아니다. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10

### 2.5 평균의 구간, 새로운 판의 예측구간, 최악 판

평균 효과 신뢰구간은 모집단 평균을 얼마나 정확히 알았는가에 답한다. 비슷한 새 판의 실제 효과를 예측하려면 판간 분산을 포함한다. 예를 들어 절편 모형의 단순 근사 예측구간:

$$
PI_{new}=\hat\mu\pm t_{0.975,K-1}\sqrt{\hat\tau^2+SE(\hat\mu)^2}.
$$

설명자 회귀의 경우 중앙은 x_new^Tβ_hat (절편 포함), 제곱근 안에는 τ²+x_new^T Var(β_hat)x_new를 사용하며 자유도와 보정은 추정법에 맞춘다. 이것은 새 판의 잠재 평균 효과의 구간이다. 새 판의 유한 시드 평균까지 예측하려면 예상 v_new를 추가한다. 양의 개선이 선호되므로 하한이 0 아래라면 평균이 양수여도 일부 새 판 악화를 배제할 수 없다. 작은 K, 비정규·다봉 구조, 비대표적 편의 표본, 설명자 외삽에서는 명목 95% 보장을 주장하지 않는다. Higgins et al. (2009), 위 DOI; Cochrane §10.10.4.3, 위 URL.

관측 대상이 고정한 K개 판이라면 동시 신뢰구간으로 최악 판을 판정한다.

$$
L_s=\bar D_s-t_{1-\alpha/(2K),n_s-1}\sqrt{v_s},\qquad
U_s=\bar D_s+t_{1-\alpha/(2K),n_s-1}\sqrt{v_s}.
$$

$$
\delta_{\min}=\min_{s=1}^K\delta_s,\qquad
CI_{\min}=[\min_s L_s,\min_s U_s].
$$

동시구간이 모든 δ_s를 포함할 때 min 역시 포함한다. 사전에 K개 효과만을 대상으로 정한 family이고 각 짝 t 구간의 전제가 충족되면 Bonferroni 합집합 부등식으로 전체 커버리지 ≥1−α이다. 여러 후보·지표까지 별도 확증한다면 family의 총 비교 수 g로 K를 대체하거나 사전 계층 검정을 설정한다. 하나의 all-pass 비열등성 주장에 대한 intersection-union test와 모든 판의 개별 효과를 동시에 보고하는 목적을 구별한다. NIST/SEMATECH e-Handbook, §7.4.7.3, https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm .

위 min은 시험한 판의 최악이지 관측하지 않은 모든 공장의 최악은 아니다. 설계 범위 내 위험을 평가하려면 위험 판의 추가 모집, 구조 설명자 지원범위 점검 및 예측구간을 병행한다. [제안] 단일 성능 평균 대신 고정 판 평균, 배포 가중평균, 판간 τ, 최악 판 동시구간, 새 판 PI를 각각 저장한다.

### 2.6 LOSO: 판을 통째로 제외하고 다시 실행

Steyerberg & Harrell (2016)은 다기관 예측에서 기관 단위를 제외하는 검증을 권한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC5578404/ . E103의 LOSO(leave-one-scenario-out) 프로토콜은 다음과 같이 적용한다.

1. 구조 계열 ID를 결정하고 개발 판 S_dev와 별도 최종 봉인 판 H를 미리 분리한다. 같은 생성기 원형, 공장 또는 변형 계열은 함께 배제(leave-one-family-out)한다.
2. 개발 판 각각 s에 대해 S_dev\{s}에서만 학습·하이퍼파라미터 탐색·레버 선택·특징 정규화·실패 기준을 정한다. 내부 튜닝도 판 단위 분할을 사용한다.
3. 제외한 s에서 정책을 고정한 채 동일한 기준 B, 사전 등록된 독립 시드 짝 및 성능 예산으로 실행한다. 그 판의 평가 결과를 학습·모델 선택에 다시 제공하지 않는다.
4. 판별 D, CI, 예측 효과 m(X_s)의 오차 및 순위, 제한 위반을 저장한다. LOSO fold의 학습 세트가 서로 겹치므로 fold 결과를 서로 독립인 학습 실험으로 간주하지 않는다. 고정 정책을 각 판에 직접 적용하는 시험과 fold마다 재학습하는 평가를 명확히 구분한다.
5. 개발 판 LOSO 결과를 토대로 단일 최종 정책을 동결한다. 마지막에만 봉인 판 H를 공개하고 제로샷을 시험한다. 추가 적응 정책은 별도 팔로 두며 적응 시드와 최종 시험 시드를 분리한다. H를 본 뒤 재튜닝하면 H는 개발 판이 되고 새로운 봉인 판이 필요하다.
6. 시간·GPU/CPU·탐색 폭·예측 정보의 공정성은 같은 운영 예산으로 비교한다. 실패·타임아웃은 결과에서 삭제하지 않는다. 환경을 완전히 알고 학습하는 oracle은 별도 상한/참고일 뿐 현행 정책의 배포 가능한 비교 상대가 아니다.

LOSO의 독립 원천 확보 자체가 통계적 전이 증명은 아니다. 새로운 판이 실제 배포 모집단과 유사해야 한다. 완전히 다른 행동 의미·비용 정의의 시스템은 효과를 직접 통합하지 말고 별도 계약으로 평가한다. 근거: Sargent (2013), https://doi.org/10.1057/jos.2012.20 ; Zhou et al. (2023), §5의 zero/few-shot 구별, https://proceedings.mlr.press/v202/zhou23o/zhou23o.pdf ; ORTEC quickstart, https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

## 3. (c) 보고된 수치와 전이 조건

### 3.1 제조 스케줄링 — 규모 전이의 긍정적 증거와 경계

Cong Zhang, Wen Song, Zhiguang Cao, Jie Zhang, Puay Siew Tan, Chi Xu (2020), Learning to Dispatch for Job Shop Scheduling via Deep Reinforcement Learning, NeurIPS 33, 1621–1632. 원문 §5, Table 2: https://papers.nips.cc/paper_files/paper/2020/file/11958dfee29b6709f48a9ba0387a2431-Paper.pdf .

[문헌 실험] 아래는 30×20 학습 정책과 전통 MOPNR(남은 작업단계 수가 많은 작업 우선)의 결과 중 두 가지를 발췌한 것이다. 각 시험 규모의 무작위 생성 인스턴스 100개 평균이며 n×m은 작업×기계 수다.

| 시험 규모 | MOPNR 평균 gap | 학습 정책 평균 gap | 기준 OR-Tools 최적해 반환 비율 | 학습 정책 평균 계산시간 |
|---|---:|---:|---:|---:|
| 50×20 | 33.7% | 22.1% | 48% | 4.872 s |
| 100×20 | 14.7% | 9.4% | 2% | 28.616 s |

Gap은 참조 해의 makespan 대비 초과 비율(%, 참조해가 양수), 통상 100(C_policy−C_ref)/C_ref이다. 원 연구가 생성 문제에는 시간 제한 3600초의 OR-Tools 해, 공개 문제에는 best-known solution을 썼다. 최적성이 확인되지 않은 해를 분모로 한 gap은 참 최적해와의 gap이라고 부르면 안 된다. 논문의 gap 차이는 각각 11.6pp 및 5.3pp이며, 비용 개선률과 다르다(표로부터 계산). 이러한 성능은 크기가 변해도 기존 선후행 제약 표현을 공유하는 표준 JSSP에서 관찰되었다. 동적 고장 및 다른 shop 구조에 대한 확장은 논문 자체에서 후속 과제로 남겨 두었다. 조건부 독립 판간 τ, 최악 판 동시구간 및 TAKT 실제 비용 효과: not found. 출처: 같은 원문 Table 2 및 §4.2, §5.

### 3.2 운송 — 크기와 공간 분포를 함께 바꾼 증거

Jianan Zhou, Yaoxin Wu, Wen Song, Zhiguang Cao, Jie Zhang (2023), Towards Omni-generalizable Neural Methods for Vehicle Routing Problems, ICML, PMLR 202:42769–42789. https://proceedings.mlr.press/v202/zhou23o.html ; 원문 https://proceedings.mlr.press/v202/zhou23o/zhou23o.pdf .

[문헌 실험] 학습 작업은 고객 수 50–200, 균일·가우시안 혼합 등 341개 작업 설정으로 구성되었다. 아래는 Table 2에서 두 크기·분포를 동시에 바꾼 CVRP 시험 발췌. 각 task 1,000 인스턴스, R=rotation, E=explosion의 분포; 기준 HGS는 휴리스틱 참조해. POMO는 저자들이 같은 다양화 설정으로 재학습한 비교군(별표가 붙은 기존 모델과 구별), Ours는 제안한 meta-training의 zero-shot, FS는 적응 단계를 1회 사용하는 설정이다.

| 시험(고객 수, 분포) | POMO gap | Ours zero-shot gap | Ours + FS gap |
|---|---:|---:|---:|
| 300, R | 5.30% | 3.79% | 3.59% |
| 300, E | 5.30% | 4.08% | 3.79% |
| 500, R | 9.48% | 6.41% | 5.34% |
| 500, E | 9.29% | 6.56% | 5.44% |
| 1,000, R | 22.44% | 14.73% | 10.26% |
| 1,000, E | 21.73% | 14.15% | 10.45% |

HGS 대비 경로 길이 초과율(%)이며 1,000개 시험 인스턴스의 평균. FS는 시험 데이터와 구분된 같은 target task의 추가 1,000 인스턴스에 적응한다(§5, inference setups). 숫자 전체는 Table 2 원문 https://proceedings.mlr.press/v202/zhou23o/zhou23o.pdf .

[해석] 단순 산술로 zero-shot의 gap 개선은 위 6개 task에서 1.22–7.71pp, 최악 zero-shot gap은 14.73%다. POMO 대비 모든 표시 task에서 낮더라도 HGS와 격차가 남는다. 학습 방식 및 추가 정보/계산에 따른 비교를 분리해야 한다. 이 표는 거리 기반 정적 CVRP이며 작업지시 납기·동적 수요·복수 부품 동시 충족을 모두 가진 자동차 생산망과 동일하지 않다. 발표 표에서 이 여섯 판 평균 차이의 짝 표준오차, τ 및 최악 판 신뢰구간을 산출할 충분한 원자료: not found. 이 평균 표만으로 전이의 95% 보장을 만들어서는 안 된다.

### 3.3 동적 운송 — 같은 팀도 정적·동적 순위가 달라지는 공개 평가

[문헌/대회 실험] EURO Meets NeurIPS 2022 Vehicle Routing Competition 공식 결과에는 새 hidden instance에 대한 정적·동적 평가가 함께 제시되었다. Kleopatra는 정적 2위, 동적 1위, OptiML은 정적 1위, 동적 3위였다. Quickstart에는 평가용 controller 및 HGS 기반 기준 정책이 있다. 출처: 주최자 공식 사이트 https://euro-neurips-vrp-2022.challenges.ortec.com/ ; 공식 결과/코드 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

이 순위는 서로 다른 조건에서 순위가 달라질 수 있다는 사례이지, 두 팀이 정확히 같은 변경 없는 정책을 썼다는 인과 증거는 아니다. 정적·동적 비용의 분모·수요 실현이 다르므로 양자의 절대 비용을 직접 나누어 전이 손실을 추정하지 않는다. 같은 후보 정책에 대한 숨겨진 판별 효과·공분산의 완전한 자료는 not found.

### 3.4 통계 방법의 수치와 신뢰 한계

| 수치 | 성격과 분모 | 적용 조건/한계 | 원문 URL |
|---|---|---|---|
| 95% CI/PI | 사전 정한 명목 반복 커버리지 | 실제 커버리지는 가정에 의존; 평균 CI≠새 판 PI | https://doi.org/10.1111/j.1467-985X.2008.00552.x |
| 설명자 하나당 약 10개 연구 | Cochrane 메타회귀 경험적 권고, 연구/설명자 | 판 개수에 대한 검정력 보장은 아님 | https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10 |
| 판당 최적 독립 시드 수 | not found | 짝 차이 분산, 목표 오차, 위반 희소성 및 비용에 따라 산출 | https://ieeexplore.ieee.org/abstract/document/9383993 |
| 자동차·반도체·다른 산업을 아우르는 보편 개선률/이질성 τ | not found | 공통 계약·독립 자료·실제 현장 검증 필요 | https://doi.org/10.1057/jos.2012.20 |

## 4. (d) 외부 공개 검증 자료

여기서 독립 파라미터화란 연구팀의 기존 판을 단순 복제하지 않고 외부 저자·기관이 명세한 구조와 데이터를 가져오는 것이다. 외부 benchmark도 동일 생성기에서 파생된 인스턴스는 계열상 독립 공장으로 간주하지 않는다. 데이터 다운로드 가능성, 라이선스, 실제 운영 타당성을 별개로 평가한다.

| 우선순위/자료 | 원천 및 구조 | 접근 조건 | 알려진 한계 |
|---|---|---|---|
| 제조 1: SMT2020 | Kopp, Hassoun, Kalir, Mönch (2020), IEEE TSM 33(4) 522–531. HVLM·LVHM 기본 모델과 각 engineering lot 확장 총 4개. 도구 독립 Excel·AutoSched AP 자료와 비교 출력. https://doi.org/10.1109/TSM.2020.3001933 ; 저자 공개 본문 https://www.researchgate.net/publication/342136212_SMT2020-A_Semiconductor_Manufacturing_Testbed | 논문상 공개 이용 가능; 데이터 배포 https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation 는 이번 접속 실패. 현재 실제 파일 획득 및 정확한 재배포/상업 라이선스: not found. | 실재 특정 fab의 완전한 재현을 의도하지 않은 정상상태용 모델. transient 조건·유한 종료는 별도 설계. 4개를 4개 독립 실제 fab로 세지 말 것. |
| 제조 2: TU/e Job Shop Scheduling Benchmark | Reijnen, Smit, Zhang, Wu, Bukhsh, Zhang (2026), Annals of Mathematics and Artificial Intelligence. JSP, FSP, FJSP, assembly, sequence-dependent setup, online arrival. https://doi.org/10.1007/s10472-026-10007-3 | 대학 데이터 안내 https://research.tue.nl/en/datasets/job-shop-scheduling-benchmark-environments-and-instances-for-lear/ ; 코드·데이터·생성기 https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; 저장소 MIT 표시, 제3자 문제 인스턴스별 원래 데이터 권리 확인 필요. | 모든 solver가 모든 구조에 적용되지는 않음. 표준 makespan과 실제 fab 비용은 다름; 고장·다품종 조립의 전체 현실성을 증명하지 않음. |
| 운송 1: ORTEC 2022 동적 VRPTW | EURO Meets NeurIPS 2022. 실제 도로 운행시간 행렬, 200–1000 고객, 시간창·수요·서비스시간, 1시간 epoch에 공개되는 주문. https://ortec.github.io/euro-neurips-vrp-2022/ | 실행 환경/기준/instances https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 코드 MIT, 인스턴스 CC BY-NC 4.0(비영리, 출처 표시 조건); https://creativecommons.org/licenses/by-nc/4.0/ | 실제 고객 기반에서 동적 주문을 표본 생성. 단일 depot 기반, 늦은 서비스 불허, 운행시간 최적화, 차량 수 자체에 실용 제약/목표 없음. 조립 BOM 동시 충족, 라인 정지 장부는 별도. |
| 운송 2: CVRPLIB X | Uchoa, Pecin, Pessoa, Poggi, Vidal, Subramanian (2017), EJOR 257(3), 845–858. 100개 핵심 인스턴스, 100–1000 고객, 확장 600개. depot·고객 배치·수요·평균 운행 규모 변화. https://doi.org/10.1016/j.ejor.2016.08.012 | https://galgos.inf.puc-rio.br/cvrplib/en/cvrp ; 공식 DIMACS 안내 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/capacitated-vrp ; 공개 목록은 확인, 직접 다운로드와 데이터 재배포 라이선스: not found. | 합성 유클리드 정적 CVRP, 시간창/고장/공장 상호 의존 없음. X와 같은 생성기의 확장은 진정한 외부 계열이 아님. |
| 운송 3: BonnTour | Blauth, Held, Müller, Schlomberg, Traub, Tröbst, Vygen의 시간 의존 운행시간 벤치마크, Universität Bonn 2024, v1.0. OSM과 Uber Movement 자료 기반. https://bonndata.uni-bonn.de/catalog/datasets/10.60507/FK2/X22BKR/ ; https://doi.org/10.60507/FK2/X22BKR | 공식 색인 CC BY-NC 4.0, 원천 ODbL/비영리 조건도 확인 필요. 본문 직접 재접속 실패, 자료 자체 다운로드는 미실시. | 시간 의존 도로 구조 검증에 적합. 제조 주문·운영 정책의 전이 검증을 직접 제공하지 않음. |

자료 수치·조건은 각 행의 링크에 근거한다. 실제 자동차 다공장 BOM/JIT/JIS, 도크, 운전자 법규와 시드별 비용·납기 결과까지 제공하는 독립 공개 종단 간 DES 데이터: not found. 공개 fab 자료에서 AMS 원인 라벨과 같은 조작의 경제적 해결 여부를 모든 고장군에서 재현할 수 있는 짝 데이터: not found.

### 4.1 단계별 벤치마크 수용 계약

[제안] 1단계 외부 파라미터를 현행 엔진에 넣어 원 저자가 정의한 기본 처리/제약/결과를 재현한다. 2단계 외부 평가기에 현재 정책과 후보를 같은 규약으로 연결한다. 3단계 외부 데이터의 허용 범위 안에서만 현실 특성을 추가하고 추가 파라미터의 출처/가정을 구분한다. 4단계 별도 독립 운영 로그를 확보하여 목적 KPI를 검증하기 전까지는 '벤치마크 전이'로만 표시한다. 근거: Sargent (2013), https://doi.org/10.1057/jos.2012.20 ; SMT2020 원문 §VI https://www.researchgate.net/publication/342136212_SMT2020-A_Semiconductor_Manufacturing_Testbed .

특히 SMT2020의 논문상 benchmark 출력은 구현 일치 확인에 쓸 수 있지만 실제 현장 정책 효과의 증명은 아니다. ORTEC의 비영리 데이터는 이용 조건을 확인하기 전 상업용 제품이나 공개 저장소에 데이터 자체를 복사하지 않는다. 본 보고서는 자료 URL만 기재한다.

## 5. (e) 재현 가능한 비교: 기준판, 봉인판, 이질성, 최악 판 불확실성

### 5.1 제품 수준 확증 실험 설계안

비교 대상 B는 현재 실제로 활성화된 정책과 그 설정을 봉인한 기준판이다. A는 후보 스케줄러, C는 간단한 강력한 대안(예: 제조 EDD/SPT, 운송에서는 현실적 replenishment/dispatch 기준). 후보가 기존 제약을 완화하여 이긴 것인지 정책이 이긴 것인지를 분리한다. 후보의 decision adapter, feature schema, 비용 장부, 계산 예산, 시드 외생 이벤트를 공통으로 고정한다.

시나리오 묶음은 (i) 공급망/설비 수만 바꾸는 규모 전이, (ii) 조립 fan-in·재진입·병목 위치를 바꾸는 구조 전이, (iii) 도착/고장·시간 의존 travel time을 바꾸는 분포 전이, (iv) 이들이 함께 바뀌는 복합 전이로 분리한다. 각 그룹 안에 여러 독립 구조 원천을 포함할 수 있다. 실제 판 선택·배포 비중·시드 개수는 not found; 아래의 파일 필드와 판정식은 실행 계획이다.

| 항목 | 사전 고정할 내용 |
|---|---|
| 배포 모집단 | 산업·공장 규모·수요 기간·위험층 비중의 정의, 빈도 출처와 버전, 제외 조건 |
| 구조/계열 | scenario_id, family_id, source_url, topology_hash, descriptor_version, data_license, initial_state_hash |
| 비교 | baseline_id/hash, candidate_id/hash, policy_version, environment_version, seed/event_stream_id, shared_baseline_run_id |
| 평가 규약 | 종료 시각, 초기화/워밍업 여부, terminal accounting, OTIF 분모, 고장 주입/실행 누락 처리, 계산 예산 |
| 결과 | B/A 원시 값, D, 단위, 분모, 상태, 실패/제약 위반 및 시간, 원자료 hash |
| 불확실성 | n_s, CI, 동시 L/U, τ와 구간, PI, 배포 가중치·출처, 민감도, LOSO/holdout 여부 |
| 재현 | 코드 hash, 라이브러리·엔진 버전, 무작위 스트림 생성 규약, 사전 등록 plan hash, 분석 버전 |

[제안] 사전 판정 계약: 비용 개선 방향을 양수로 통일해 최소 실질 개선 δ_0≥0, 판별 허용 손실 m_s≥0, 정시율 비열등성 여유 η≥0pp를 이해관계자가 지정한다. 고정 판 평균 또는 배포 가중 평균의 하한이 δ_0를 넘고, 모든 중요 판의 동시 하한 L_s>−m_s, 정시율 하한 >−η, 사전 정한 안전/법규 제약을 만족할 때 시험 집합에서 통과. 새 판 일반화 주장에는 별도 봉인판 통과와 지원범위/PI를 요구한다. 허용치 수치: not found(제품 계약으로 결정해야 함). 각 조건의 방향과 margin은 실행 전 고정한다. 안전 위반 0회 관측은 위반 확률 0의 증명이 아니므로 구조적 제약 검사 및 독립 위험 시험을 병행한다. 평균·예측 분리와 동시추론의 근거: https://doi.org/10.1111/j.1467-985X.2008.00552.x ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm .

### 5.2 본 조사에서 직접 실행한 최소 합성 DES

아래는 E103의 통계 및 구조 전이 판정 절차를 독립적으로 재현할 수 있게 연구자가 작성·실행한 소형 실험이다. 실제 공장/외부 benchmark 데이터를 실행한 결과가 아니다. 외부 정책의 개선율로 인용하지 말 것. 문헌 근거는 공통 난수 및 시나리오별 효과 분석의 방법에 한정된다: https://informs-sim.org/wsc90papers/1990_0066.pdf ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10 .

합성 상수는 전부 예시 설계. 시간 단위는 임의의 공통 time unit(TU)이며 분/초 실측에 대응하지 않는다. 120개 작업의 도착 및 전 공정 완료까지 drain한다. 한 설비는 한 작업만 처리하고 중단하지 않는다. 각 도착 간격은 지정 평균의 지수분포, 공정별 명목 처리시간은 설비 기준 시간×{0.5,1,2} 균등 선택, 실제시간은 명목 시간×Uniform(0.8,1.2), 납기=도착+여유 계수×명목 경로 총시간. 작업 유형은 지정 경로 목록에서 균등 선택. 시드 짝마다 데이터를 한 번 생성해 세 정책에 공유한다. 결정자는 실제시간 난수를 읽지 않고 현재 대기열, 공개된 명목 시간 및 납기만 읽는다. 동시에 발생한 이벤트를 모두 반영한 뒤 빈 기계를 배정한다.

| 판 | 경로(설비 번호) | 설비 기준시간(TU) | 평균 도착간격(TU) | 납기 계수 | 역할 |
|---|---|---|---:|---:|---|
| 1 | 0→1 | 5,8 | 10 | 1.8 | 개발/flow |
| 2 | 0→1; 1→0 | 8,5 | 9 | 1.6 | 개발/job-shop |
| 3 | 0→1→0; 1→0 | 5,6 | 11 | 1.8 | 개발/재진입 |
| 4 | 0→1→2; 2→1→0 | 4,8,4 | 10 | 2.0 | 개발/3설비 |
| 5 | 0→1→0→2; 2→0→1→2 | 7,5,6 | 13 | 1.4 | 설명용 봉인판/복합 재진입 |

기준 FIFO(현재 설비 대기열 도착 순), 후보 SPT(현재 공정의 가장 짧은 명목 시간), 참고 EDD(가장 빠른 납기). FIFO/SPT/EDD는 각 순위 동률에서 대기열 도착 시각→작업 ID→단계 ID 순서로 결정한다. 후보 SPT와 기준 FIFO는 코드를 작성할 때 정한 고정 규칙으로 별도 학습 없음. 5번은 설명용 held-out 역할로 모형 적합 요약에서 제외하며, 실제 독립 담당자가 봉인한 운영 사례는 아니다.

각 판 30개 독립 의사난수 seed pair, 총 150개 짝. 기준과 두 후보의 450개 실행을 수행했다. 주지표는 한 실행의 120개 작업당 평균 지각 TU/job. 아래 구간은 FIFO–SPT의 다섯 판만을 family로 한 95% 양측 동시 Bonferroni t 구간(각 판 df=29, α=0.05, K=5). EDD 열은 탐색적 점추정이고 동시 구간 또는 정책 선택 보장을 주장하지 않는다.

| 판 | FIFO 평균 | SPT 평균 | 개선 D | SE(D) | 동시 95% 하한 | 동시 95% 상한 | FIFO−EDD 평균(참고) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 32.896 | 20.069 | 12.827 | 2.117 | 6.991 | 18.663 | 3.199 |
| 2 | 56.061 | 34.303 | 21.758 | 3.590 | 11.862 | 31.654 | 3.634 |
| 3 | 16.971 | 11.406 | 5.565 | 1.237 | 2.156 | 8.974 | 3.844 |
| 4 | 29.326 | 17.101 | 12.225 | 2.070 | 6.518 | 17.931 | 3.882 |
| 5 (held-out) | 72.516 | 49.876 | 22.640 | 1.956 | 17.248 | 28.032 | 15.412 |

출처: 아래에 포함한 합성 코드 직접 실행 결과; 모두 TU/job, 반올림 3자리. 방법 참고 NIST https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm . 실제 표본의 부트스트랩/꼬리 적합성 진단은 미실시이며 t 근사이다.

### 5.3 이질성 계산 및 결과 해석

단순한 균등 판 가중 모멘트 추정 예를 사용한다. K개 판 평균 추정의 표본 분산에서 평균 판내 추정 분산을 빼고 0으로 절단한다(독립 판의 random-effect, 동일 평균 모형을 가정한 모멘트 추정; 위 DL/REML과 구별).

$$
\hat\mu=K^{-1}\sum_s\bar D_s,\quad
\hat\tau^2=\max(0,SD_s^2(\bar D_s)-K^{-1}\sum_s v_s).
$$

$$
SE_{fixed}(\hat\mu)=\frac{\sqrt{\sum_s v_s}}{K},\quad
SE_{RE}(\hat\mu)=\sqrt{\frac{\hat\tau^2+K^{-1}\sum_s v_s}{K}}.
$$

첫 SE는 지정한 고정 판의 균등평균, 두 번째는 가상 교환가능 판 모집단의 평균에 대한 근사이다. 위 PI 공식에 두 번째를 넣는다. 합성 구조들은 의도적으로 만든 것이므로 모집단 대표성과 정규 교환가능성이 검증되지 않았다. 따라서 PI는 계산 절차를 보여주는 모델 기반 예시이지 실제 배포 보장이 아니다.

| 결과 | 개발 4개 판(5번 제외) | 전체 5개 판(사후 기술) |
|---|---:|---:|
| 균등 평균 개선 TU/job | 13.094 | 15.003 |
| 관측 판평균 SD TU/job | 6.648 | 7.167 |
| 모멘트 τ² (TU/job)² | 38.393 | 45.967 |
| 고정 판 평균의 SE TU/job | 1.204 | 1.040 |
| 가상 판 평균의 근사 95% CI TU/job | [2.516, 23.671] | [6.104, 23.902] |
| 새 교환가능 판의 근사 95% PI TU/job | [−9.283, 35.471] | [−5.819, 35.825] |

출처: 직접 계산 코드; PI 방법 근거 https://doi.org/10.1111/j.1467-985X.2008.00552.x ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10 .

시험한 다섯 판 중 최악은 3번이다. 최악 판 평균의 동시 구간 [min L,min U]=[2.156,8.974] TU/job이며, 개발 평균 13.094만을 보고 새 판에서도 개선을 확정할 수는 없다. 개발 판으로만 계산한 새 판 PI가 0을 포함하고 있기 때문이다. held-out 5번의 관측 효과 22.640은 그 PI 안에 있다. 다만 예측구간 안에 한 판이 들어왔다는 사실이 커버리지의 검증은 아니다. 또한 시험 집합의 양의 동시 하한은 그 다섯 판 조건의 통계적 결과이지, 산업 전체 전이가 아니다. 이 예제는 실제 배포 조건에서 작지별 OTIF, 비용, 설비 고장, 안전 제약을 포함하지 않으므로 제품 승인 자체를 수행하지 않는다.

LOSO 적용 방법: 고정 SPT의 정책 자체는 학습할 것이 없다. 효과 예측 모형 검증의 경우 1–4 중 하나씩 빼고 나머지 3개 판의 균등평균을 예측값으로 쓰며 제외판 효과와 비교할 수 있다(아래 추가 코드). 개발 판이 적으므로 설명자 회귀를 적합하지 않는다. 실제 학습 정책은 §2.6 방식으로 매 fold 재학습해야 한다. 이 합성 사례에서는 별도의 학습·모델 선택 실험을 하지 않았다.

### 5.4 재현 코드(전체)

Python 3와 SciPy가 필요한 단일 스크립트. 외부 데이터와 네트워크 불필요. 아래 코드의 주요 계산을 이 채팅에서 실제 실행했다. Python과 SciPy의 세부 버전 차이 등으로 마지막 자릿수의 일치 여부는 별도 확인할 수 있다. 결과 표는 해당 실행에서 얻은 값이다. 마지막 LOSO 출력 부분은 위 평균을 재검증할 수 있도록 덧붙인 코드이다. 모든 파라미터는 합성 상수다.

~~~python
import random, heapq, math, statistics as st
from scipy.stats import t

# route, machine reference duration, interarrival mean, due allowance
S = [
    ([(0,1)], (5,8), 10, 1.8),
    ([(0,1),(1,0)], (8,5), 9, 1.6),
    ([(0,1,0),(1,0)], (5,6), 11, 1.8),
    ([(0,1,2),(2,1,0)], (4,8,4), 10, 2.0),
    ([(0,1,0,2),(2,0,1,2)], (7,5,6), 13, 1.4),
]
N = 120
R = 30

def make(s, r):
    routes,p,ia,k = S[s]
    g = random.Random(100000*(s+1)+r)
    a=0
    jobs=[]
    for j in range(N):
        a += g.expovariate(1/ia)
        route = g.choice(routes)
        nom = [g.choice((0.5,1,2))*p[m] for m in route]
        actual = [x*g.uniform(.8,1.2) for x in nom]
        d = a+k*sum(nom)
        jobs.append((a,route,nom,actual,d))
    return jobs

def run(jobs, policy):
    q = [[] for _ in range(
        1+max(m for _,route,_,_,_ in jobs for m in route)
    )]
    busy=[False]*len(q)
    done=[None]*len(jobs)
    ev=[(a,0,j,0) for j,(a,*_) in enumerate(jobs)]
    heapq.heapify(ev)
    while ev:
        now=ev[0][0]
        while ev and ev[0][0]==now:
            _,kind,j,i=heapq.heappop(ev)
            a,route,nom,actual,d=jobs[j]
            if kind==1:
                busy[route[i]]=False
                i+=1
                if i==len(route):
                    done[j]=now
                    continue
            q[route[i]].append((now,j,i))
        for m in range(len(q)):
            if busy[m] or not q[m]:
                continue
            def key(x):
                ready,j,i=x
                a,route,nom,actual,d=jobs[j]
                if policy=='FIFO':
                    return (ready,j,i)
                if policy=='SPT':
                    return (nom[i],ready,j,i)
                return (d,ready,j,i)
            x=min(q[m],key=key)
            q[m].remove(x)
            _,j,i=x
            busy[m]=True
            heapq.heappush(ev,(now+jobs[j][3][i],1,j,i))
    assert all(x is not None for x in done)
    return st.mean(max(0,c-job[4]) for c,job in zip(done,jobs))

rows=[]
for s in range(5):
    vals=[
        (run(j,'FIFO'),run(j,'SPT'),run(j,'EDD'))
        for r in range(R) for j in [make(s,r)]
    ]
    d=[b-p for b,p,e in vals]
    e=[b-e for b,p,e in vals]
    se=st.stdev(d)/math.sqrt(R)
    rows.append((st.mean(d),se))
    c=t.ppf(1-.05/(2*5),R-1)
    print(s+1,*(round(x,3) for x in [
        st.mean(v[0] for v in vals),
        st.mean(v[1] for v in vals),
        st.mean(d),se,st.mean(d)-c*se,
        st.mean(d)+c*se,st.mean(e)
    ]))

for rr in [rows[:4],rows]:
    y=[x[0] for x in rr]
    v=[x[1]**2 for x in rr]
    k=len(y)
    mu=st.mean(y)
    tau2=max(0,st.variance(y)-st.mean(v))
    se=math.sqrt(sum(v))/k
    se_re=math.sqrt((tau2+st.mean(v))/k)
    pi=t.ppf(.975,k-1)*math.sqrt(tau2+se_re**2)
    c=t.ppf(.975,k-1)
    print(k,mu,st.stdev(y),tau2,se,
          mu-c*se_re,mu+c*se_re,mu-pi,mu+pi)

# Auxiliary leave-one-development-scenario-out effect prediction.
dev=[x[0] for x in rows[:4]]
for s in range(len(dev)):
    pred=st.mean(dev[:s]+dev[s+1:])
    print('LOSO effect prediction',s+1,pred,dev[s],dev[s]-pred)

# Holdout prediction: fitted only on four development scenario means.
print('heldout',st.mean(dev),rows[4][0])
~~~

### 5.5 실제 외부 벤치마크에서 수행할 재현 시험

제조: TU/e 공개 환경을 별도 내려받아 README가 지원하는 dispatching rules를 기준으로 고정한다. JSP/FSP 계열 개발, assembly 또는 online FJSP 계열을 사전에 holdout으로 선정하되, 동일한 행동 정보로 후보가 실행 가능한지 먼저 확인한다. SMT2020을 확보할 수 있다면 서로 다른 HVLM/LVHM에서 FIFO/critical ratio 등 기준 정책과 후보를 비교하고 engineering lot 추가판을 같은 원천 계열로 묶는다. 공식 원천: https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; https://doi.org/10.1109/TSM.2020.3001933 .

운송: ORTEC quickstart의 README에 제시된 동적 및 정적 시험 명령은 아래와 같다. 사용 전에 비영리 데이터 라이선스와 실행 환경을 확인한다. 본 조사에서 해당 소프트웨어/원자료를 다운로드하거나 실행하지 않았으며 아래는 주최자 문서에 따른 재현 경로이다.

~~~sh
./install.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 --static -- ./run.sh
~~~

출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart . controller의 환경 seed와 실제 후보 호출을 고정한 래퍼를 추가하여 서로 다른 인스턴스 계열·수요 실현에서 짝 비교한다. 배포 후보에는 미래 실제 주문을 금지하고, 공개된 고객 기반의 확률 예측만 허용한다. 공식 기준의 greedy/lazy/random 중 사전 선택한 하나 또는 현행 운영 전략을 기준으로 쓰고, HGS 기반 후보의 계산 예산을 동일하게 설정한다. 정확한 실제 목표 판별 추정량과 CI: not found(실행 미수행).

### 5.6 어떤 결과가 제안 방법을 무효화하는가

[제안] 단순히 후보 정책을 기각하는 것과 검증 방법을 기각하는 것을 구분한다.

| 반증/실패 상황 | 해석과 후속 조치 |
|---|---|
| 봉인 판의 실제 효과 U_H<0 또는 사전 비열등성 손실 경계 아래임이 확인 | 범용 후보 우월성 주장 반증. 정책을 전역 채택하지 말고 적용 범위를 제한. |
| 최악 판 L_s≤−m_s, 또는 PI 하한이 정책 허용 손실 이하 | 통과 근거 부족. 효과 없음과 동일하지 않으며, 불확실성 감소 또는 조건부 적용 검토. |
| 중요한 고장층에서 안전 위반 또는 정시율 계약 실패 | 평균 비용 이득으로 덮지 않음. 안전 규약 및 행동 제약을 수정. |
| 봉인판이 훈련 X 지지범위를 벗어남 | 통계적 전이 가정을 적용할 근거 부족; 새 독립 자료 요구. |
| 외부 시뮬레이터의 기본 성능/제약 재현 실패 | 해당 엔진 간 효과 비교의 측정 타당성 실패. 정책 결론 이전에 구현을 검증. |
| 미래 정보 누출, shared baseline 복제를 독립 표본으로 처리, 고장층 가중치 사후 수정 | 해당 평가 설계의 유효성 무효; 실험 전체 재등록. |
| 충분한 독립 신규 판에서 사전 PI의 실제 커버리지가 명목 수준보다 체계적으로 낮음, 효과 수정 방향이 반복적으로 틀림 | 해당 효과 예측 모형의 전이 방법을 반증. 모형 구조·잔차·표본 대표성 재검토. |
| 같은 정책/정보/계약의 반복 실행이 허용 오차에서 재현되지 않음 | 구현 및 무작위 스트림 통제 실패. 효과 추정 자체를 보류. |

표의 판정은 E103 권고 기준이다. 근거: Sargent (2013), https://doi.org/10.1057/jos.2012.20 ; Higgins et al. (2009), https://doi.org/10.1111/j.1467-985X.2008.00552.x ; Dahabreh et al. (2020), https://doi.org/10.1097/EDE.0000000000001177 ; NIST https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm .

## 6. 정립된 결과, 일반적 실무 및 논쟁점의 종합

| 분류 | 결론 | 근거/조건 |
|---|---|---|
| 확립 | CRN에서 차이 분산은 공분산 항에 의존한다. | Glasserman & Yao, 1992, Management Science, https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf |
| 확립 | 동시 커버리지는 Bonferroni 방식으로 통제할 수 있다. | NIST https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; 각 개별 구간의 전제 필요. |
| 확립된 방법 | 연구/기관 군집을 통째로 뺀 internal-external CV, 효과 수정·목표 모집단 표준화 | Steyerberg & Harrell, 2016, JCE, https://pmc.ncbi.nlm.nih.gov/articles/PMC5578404/ ; Dahabreh et al., 2020, Epidemiology, https://doi.org/10.1097/EDE.0000000000001177 ; 제조/운송 적용은 유추. |
| 문헌 실험 | 특정 GNN/메타학습 정책이 구조·규모·분포 일부 변화에서 개선 | Zhang et al., NeurIPS 2020, https://proceedings.neurips.cc/paper/2020/hash/11958dfee29b6709f48a9ba0387a2431-Abstract.html ; Zhou et al., ICML 2023, https://proceedings.mlr.press/v202/zhou23o.html ; 산업 종단 간 보장 아님. |
| 실무/제안 | 원천 계열 단위 봉인, 공통 seed 이벤트, paired CI, 배포 평균과 stress 평균 분리, 최악 판 하한 | 위 방법을 E103 평가 계약으로 통합. 아직 제품 실행 검증 미수행. |
| 논쟁/한계 | 작은 K에서 τ²/PI 추정, 적합한 구조 설명자, random-effects 분포 형태, 임의 업종 전이 | Cochrane 2024 Ch.10, https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10 ; Higgins et al., 2009, https://doi.org/10.1111/j.1467-985X.2008.00552.x . |

## 7. 조사 한계 및 not found 장부

- 실험의 최소 판 수·최소 시드 수에 관한 분야 공통 강제 표준: not found. 정확도 및 통계 검정력 목표와 예산에 따라 사전 산출해야 한다.
- TAKT의 실제 물류/공장 원시 A/B 로그와 목표 배포 모집단 빈도: not found(이번 조사에는 제공되지 않음). 실제 개선률과 정책 채택 여부는 판정하지 않았다.
- 동일한 자동차 조립 공급망과 반도체 공장의 공통 정책을 고정하고 각각 독립적인 현실 DES/현장 결과, 공유 기준 공분산, 희귀 원인 빈도까지 공개한 직접 비교 연구: not found.
- 인용한 JSSP와 CVRP 논문에서 본 보고서가 요구하는 모든 판별 짝 원자료·동시 최악 효과 신뢰구간: not found. 공개 평균 표만으로 임의 CI를 생성하지 않았다.
- SMT2020·CVRPLIB의 데이터 자체의 명확한 재배포 및 상업적 사용 허가: not found. 공개 사용 가능하다는 논문 설명과 실제 라이선스 허가는 다르다.
- 일부 원문(DOI publisher, PMC, Cochrane 외 BMJ, dataset host)이 웹 재접속에서 CAPTCHA/403/429/캐시 오류를 반환했다. 확인 가능한 저자 원문, 출판기관 색인, 공식 README를 활용했으며 자료 다운로드·라이선스 원문 실사에는 한계가 있다.
- 합성 DES는 분석법 확인을 위해 실행했고 외부 benchmark 전체는 실행하지 않았다. 합성 held-out은 설명용이며 독립 담당자에 의한 실제 블라인드가 아니다. 고장·법규·조립 동시 충족·비용 장부·현장 측정 검증이 포함되지 않는다. 설명자 효과 수정 모형을 실제 적합할 구조 표본은 부족하다. 이 점은 의도적으로 숨기지 않는다.

## 8. 권고-근거 대응표(최종)

| ID | E103 채택 권고 | 근거 유형/판정 | 출처 URL(전체) |
|---|---|---|---|
| R01 | 정책 행동·의사결정 시점 정보·실행 가능 행동을 계약화 | 직접 스케줄링/동적 운송 문헌 | https://papers.nips.cc/paper_files/paper/2020/file/11958dfee29b6709f48a9ba0387a2431-Paper.pdf ; https://ortec.github.io/euro-neurips-vrp-2022/ |
| R02 | 구조 판·계열과 독립 시드 짝을 구별 | DES 통계 및 군집 검증의 응용 | https://informs-sim.org/wsc90papers/1990_0066.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5578404/ |
| R03 | 목적 KPI와 유한 종료 미완료 장부·제약을 동결 | 사용 목적별 V&V + 제안 수식 | https://doi.org/10.1057/jos.2012.20 ; https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf |
| R04 | 사전 구조 설명자 및 효과 수정 가설 등록 | 제조/운송 데이터 구조 + 메타회귀 방법 | https://doi.org/10.1109/TSM.2020.3001933 ; https://doi.org/10.1016/j.ejor.2016.08.012 ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10 |
| R05 | 배포 가중치와 희귀층 균등 스트레스 결과 분리 | transportability 방법의 응용 | https://doi.org/10.1097/EDE.0000000000001177 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9066547/ |
| R06 | 시드별 공통 외생 사건·양팔 차이를 기록 | 확립된 CRN 항등식과 조건 | https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; https://informs-sim.org/wsc90papers/1990_0066.pdf |
| R07 | 공유 기준판의 ID·공분산 보존, 여러 후보 동시추론 | 공통 대조군/다중 비교 근거 | https://doi.org/10.1080/01621459.1955.10501294 ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm |
| R08 | 독립 시드 수는 목표 구간폭·복제분산으로 사전 산출 | 시뮬레이션 출력 분석 | https://ieeexplore.ieee.org/abstract/document/9383993 ; https://informs-sim.org/wsc90papers/1990_0066.pdf |
| R09 | 고정 판 평균·판별 효과·τ·새 판 PI 분리 | random-effects 문헌 | https://doi.org/10.1111/j.1467-985X.2008.00552.x ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10 |
| R10 | 최악 판 동시 신뢰구간 및 최소 개선/비열등성 계약 | 확립된 동시 구간 + E103 판정 제안 | https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm |
| R11 | LOSO/leave-one-family-out + 최종 봉인판 | internal-external 방법 및 대회 독립 평가 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5578404/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| R12 | 제로샷과 적응 후 전이, 정보 및 계산 예산 구분 | 직접 문헌 실험 | https://proceedings.mlr.press/v202/zhou23o/zhou23o.pdf ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| R13 | 제조 공개 검증판으로 SMT2020/TU/e를 우선 검토 | 독립 외부 명세 및 구현 제공; 라이선스별 확인 | https://doi.org/10.1109/TSM.2020.3001933 ; https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation ; https://doi.org/10.1007/s10472-026-10007-3 ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances |
| R14 | 운송 외부 판에 ORTEC 동적, CVRPLIB X, BonnTour 사용 검토 | 각각 동적 주문, 구조 다양화, 시간 의존 교란; 라이선스 제한 준수 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.1016/j.ejor.2016.08.012 ; https://galgos.inf.puc-rio.br/cvrplib/en/cvrp ; https://doi.org/10.60507/FK2/X22BKR |
| R15 | 평균이 개선되어도 최악/봉인판이 실패하면 범용 채택 보류 | 이질성 및 사용 조건별 타당성 | https://doi.org/10.1111/j.1467-985X.2008.00552.x ; https://doi.org/10.1057/jos.2012.20 |
| R16 | 원자료 hash, 판정계약, 효과·분모·불확실성을 지식베이스에 보존 | V&V 문서화 및 통계 재현성의 응용 | https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10 |
