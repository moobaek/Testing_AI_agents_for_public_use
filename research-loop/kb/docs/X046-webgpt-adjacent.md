---
id: X046-webgpt-adjacent
question_id: X046
domain: manufacturing-processes
source: webgpt-adjacent
title: 식품 열처리 냉점과 누적 치사율
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #23 — 안전 한계가 있는 제조 공정에서 평균 온도만으로 충분한 처리가 됐다고 판단하는 오류를 검증하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X046 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X046 보완 연구 — 이동하거나 불확실한 냉점: 관측기, 경로 추적, 위험 기반 모델 신뢰성, 최근의 축약 모델

- 조사일: 2026-11-28 (한국 시각)
- 조사 관점: 인접 분야의 문제 해결 방식과 2021~2026년의 발전을 식품 열처리 시뮬레이션에 전이할 수 있는지 검토.
- 비교 대상: 기존 총론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X046/webgpt.md (master에서 GitHub 플러그인으로 읽음; blob SHA 6aefe9272c4b12b831e122546e8fa2f4b903d146).
- 전제: TAKT의 작업물 단위 공정 시뮬레이터에는 물리 시간, 열교환 네트워크, 외부 솔버 연결 및 상태 저장/복구가 있다. 식품 모듈의 독립 실험 정확도는 아직 입증되지 않았다고 간주한다. 특정 생산 설비, 제품 배합, 대상 미생물, 관할 및 승인된 예정공정은 주어지지 않았다.
- 범위: 배치형 용기 열처리를 중심으로, 연속 처리의 물질 추적을 인접 문제로 비교한다. 실제 살균 레시피, 살균 조건 추천, 공정 변경 승인 또는 출하 판정은 작성하지 않는다.
- 표기: [확립] 물리·수학 법칙이나 명시된 규정, [관행/지침] 분야별 지침 및 방법, [조건부] 연구가 특정 실험/수치모델에 대해 보고한 결과, [제안] TAKT에 대한 본 보고서의 설계·시험 제안, [not found] 이번 조사에서 근거를 확인하지 못함. 논문 결과에 대한 직접적인 논쟁이 확인되지 않는 경우 억지로 찬반 문헌을 만들지 않고, 일반화의 제약을 명시한다.

## 0. 총론과 달라지는 결론

기존 총론은 제품 온도와 설비 온도의 분리, 전도 및 대류, 순간 최저온도와 최소 누적 F, D/z 계수의 범위, 독립 온도이력 검증, 미국 식품 규정의 경계를 이미 상세히 다루었다. 이번에는 그 모델을 **어떤 정보로 관측하고, 어느 범위에서 신뢰하고, 신뢰가 부족할 때 시스템이 무엇을 하지 않아야 하는가**에 집중한다.

| 인접 분야 | 해결하는 유사 문제 | TAKT에 전이할 핵심 | 전이 금지 |
|---|---|---|---|
| 배터리 전기·열 모델 | 표면 센서로 내부의 관측 불가능한 온도 추정 | 저차 분포 모델 + 상태 관측기 + 별도 내부 센서 검증 | 전지에서 얻은 열계수·오차·내부 발열식을 식품에 대입 |
| 제약 동결건조 | 설비와 여러 바이알 사이의 비균일한 전달 | 설비–용기–내용물 계층 결합, 센서 위치별 모델 | 건조 종료 판단 및 품질 한계를 식품의 미생물 기준으로 대체 |
| 의약품 연속생산 | 머무는 시간과 처리 이력이 다른 물질 추적 | 경로·체류시간 분포, 물질 계보, 이탈 구간 추적 | 평균 체류시간을 모든 입자의 체류시간으로 간주 |
| 의료 열치료 및 의료기기 V&V | 공간적 열량과 누적 효과, 모델 증거의 적합성 | 공간 정합, 독립 비교계측, 용도별 모델 신뢰성 | 조직 손상량을 식품 미생물 사멸량으로 치환하거나 의료기기 지침을 식품 법규로 적용 |
| 통계·ML | 새로운 로트에서 일방향 예측오차, 모집단 이동 | 계층 모델, 교환가능 런 단위 보정, 보정 실패 시 보류 | 평균 보장이나 확률 보장을 모든 개별 제품의 안전 보장으로 해석 |
| 수치해석·운용과학·제어 | 빠른 모델과 고정밀 모델 사이의 오차, 위험 제약하의 후보 선택 | 관심 출력 중심 축약, 범위 밖 차단, 경제성과 권한 분리 | 수치해석끼리 일치한 결과를 현장 승인으로 승격 |

근거: Li et al. (2024), https://doi.org/10.1016/j.jpowsour.2024.234701 ; Jiang et al. (2022), https://doi.org/10.1038/s41598-022-16073-x ; ICH Q13 (2022), https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; FDA CDRH (2023), https://www.fda.gov/media/154985/download ; Angelopoulos et al. (2024), https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; Sleeman & Yano (2022), https://doi.org/10.1016/j.cma.2021.114206 ; Wabersich & Zeilinger (2021), https://doi.org/10.1016/j.automatica.2021.109597 . 표의 전이 판단은 본 보고서의 제안이다.

핵심 추가사항은 다음 세 가지다. 첫째, 불확실한 냉점을 단일 점 추정이 아닌 **관측과 양립 가능한 상태들의 집합**으로 다룬다. 둘째, 정확도를 말할 때 열모델의 물리 오차, 축약 오차, 계측 오차, 통계적 보정 오차 및 생물학적 모델 오차를 분리한다. 셋째, 검증 결과를 특정 사용 맥락에만 귀속시키고 공정 승인 권한을 부여하는 상태 전이를 만들지 않는다.

## 1. 상태 관측 문제: 배터리·제약의 기술을 식품에 옮기기

### 1.1 배터리 내부 온도 관측 — 표면 센서만으로 무엇을 알 수 있는가

[조건부] Shen Li, Anisha N. Patel, Cheng Zhang, Tazdin Amietszajew, Niall Kirkaldy, Gregory J. Offer, Monica Marinescu (2024), Journal of Power Sources 611, 234701, 「Internal temperature estimation for lithium-ion batteries through distributed equivalent circuit network model」. 21700 원통형 LG M50T 전지를 대상으로 분포형 전기·열 네트워크를 구성하고 내부 열전대와 외부 온도계로 비교 검증하였다. 기존 두 노드 모델은 내부 열구배가 커지는 조건에서 부정확해졌다. 논문 본문 및 Fig. 4–5: 일정 방전 1C/2C에서 보고한 중심–표면 차이는 각각 약 4 K/13 K이며, 분포 모델의 중심온도 RMSE는 각각 0.25 K/0.79 K이다. 이 값은 해당 시험의 전지 온도 차이 및 시계열 RMSE이지 최악 오차나 식품의 허용오차가 아니다. 공개 PDF 원문과 Fig. 5 페이지를 확인하였다. 원시 수치는 저자 요청 제공이라고 명시되어 있다.
- https://doi.org/10.1016/j.jpowsour.2024.234701
- https://pure.coventry.ac.uk/ws/portalfiles/portal/94810489/Amietszajew2024VoR.pdf

[조건부] Shubham Sharad Bhoir, Guillaume Thenaisie, Claudio Brivio, Mario Paolone (2024), Journal of Energy Storage 97(A), 112754. 내부 thermistor를 설치한 NMC 전지에서 임피던스 위상 기반 내부 온도 추정과 표면 온도계를 비교했다. 시험한 열·전기 부하에서 보고한 최대 오차는 표면 센서 12.2 K, 추정 방법 2.2 K였다. 저자들은 노화 전지 및 열폭주 영역의 검증이 추가로 필요하다고 밝힌다. https://doi.org/10.1016/j.est.2024.112754

전지의 내부 과열은 식품의 미가열과 위험 방향이 반대다. 그러나 외부에서 쉽게 읽을 수 있는 센서가 내부 극값을 대신할 수 없으며, 상태 추정은 독립적인 내부 측정을 요구한다는 구조는 같다. [제안] TAKT에서는 저차 열네트워크를 유지하되, 내부를 하나의 중심온도로 고정하지 않는다. 외부 온도 및 열량을 쓰는 관측기, 독립 검증용 내부 센서, 물리 공간 모델을 분리한다. 열원·용기·제품 노드 각각에 고유 물성/위치/불확실성을 두고 부품 ID와 연결한다. 배터리 모듈과 공통 관측기 API는 재사용 가능하지만 열원 항과 위험 출력은 달라야 한다.

### 1.2 공통 상태 공간과 물리 모델의 최소 인터페이스

[확립: 보존식의 표준 형태] 전도·대류 온도장을 다음 형태로 축약할 수 있다. 단상·일정 물성, 이동속도 벡터가 알려졌거나 별도로 풀리는 경우를 가정한다.

$$
\rho c_p(\partial_t T+\mathbf v\cdot\nabla T)
=\nabla\cdot(k\nabla T)+q''',\qquad
-k\nabla T\cdot\mathbf n=h(T_s-T_r).
$$

고체에서 v=0. 시간 t [s], 위치 [m], T 및 T_s(표면), T_r(해당 위치의 열매체) [K 또는 °C], ρ [kg/m³], c_p [J/(kg K)], k [W/(m K)], v [m/s], q''' [W/m³], h [W/(m² K)], n은 외향 단위 법선. 물성·밀도가 변화하면 엔탈피 및 질량 보존을 사용해야 한다. 열방정식 및 경계의 구체적 사례는 Alhusni & Krishnan (2025), ACS Omega 10(37), 43252–43263, https://doi.org/10.1021/acsomega.5c07256 . 전체 지배식의 도출과 유동 모델은 총론 §2에 있고 여기서는 반복하지 않는다.

[제안] 열교환 네트워크의 시간스텝 식을 상태 추정과 연결한다.

$$
\begin{aligned}
C_i\dot T_i&=\sum_jG_{ij}(T_j-T_i)+Q_i,\\
x_{k+1}&=f_{\Delta t}(x_k,u_k;\theta)+w_k,\\
y_k&=g(x_k,u_k;\theta)+b_k+v_k.
\end{aligned}
$$

C_i [J/K]는 구역 열용량, G_ij [W/K]는 구역 사이의 전도·열교환 컨덕턴스, Q_i [W]는 경계·열원·이류에 따른 순 열유입(내부 교환을 중복 계산하지 않음). k는 이산 시간 색인이고 Δt [s]는 실제 물리 시간스텝이며 위의 열전도율 k와 다르다. x는 각 구역 T, 필요시 유동 상태 및 경로별 누적량; u는 실제 계측된 열매체온도·전력·증기 또는 온수 엔탈피유량·교반 상태 등 단위가 있는 입력 벡터; θ는 형상/열계수/센서 응답 특성; w는 모델 오차; y는 가용 센서값; b는 편향; v는 측정잡음이다. 센서가 온도라면 y,b,v의 단위는 K 또는 °C의 차이(K)이다. 벡터 상태의 각 성분별 단위와 오차 단위는 명시적으로 등록한다.

여기서 t 시점의 정보는 측정 시각뿐 아니라 시스템에 **도착한 시각**으로 제한한다.

$$
\mathcal I_t=\{u_j,y_j,\mathrm{metadata}_j:\ t^{\rm arrived}_j\le t\}.
$$

제어 명령과 실측 작동값, 예측과 사후 스무딩, 실시간 예측과 오프라인 정답을 구별한다. 이상이 의심되어 계측 이후 모델이 갱신되더라도 과거에 발생한 물질의 누적 상태를 사후 추정치로 자동 덮어쓰지 않는다. 이 식은 배터리의 관측기 구조에서 옮긴 TAKT용 제안이다. 근거: https://pure.coventry.ac.uk/ws/portalfiles/portal/94810489/Amietszajew2024VoR.pdf

### 1.3 관측가능성과 센서 배치: 관측기 사용 여부를 판정하는 시험

[확립: 선형 시스템의 수학] 국소 선형화 x_{k+1}=Ax_k+Bu_k, y_k=Hx_k에서 상태 차원이 n이면 관측가능성 행렬은

$$
\mathcal O=\begin{bmatrix}H\\ HA\\ \vdots\\ HA^{n-1}\end{bmatrix}.
$$

rank(O)=n은 일정한 A,H인 무잡음 선형 모형에서 초기 상태가 구별될 조건이다. 비선형·변동 모델에서는 이를 국소 진단으로만 사용한다. 서로 다른 물리 단위의 상태를 동일하게 비교할 때 스케일을 명시한다. 센서 배치가 희소하거나 관측가능성 행렬이 나쁘게 조건화되면 잡음이 작은 상황에서도 상태 추정이 불안정할 수 있다. 이 진단은 선형대수적 유도이며, 개별 식품의 냉점이 관측된다는 실증 주장이 아니다.

[제안] 상태를 추정하는 칼만 계열 관측기는 센서 실측을 이용하여 갱신할 수 있다.

$$
\hat x_k^+=\hat x_k^-+
K_k(y_k-H_k\hat x_k^-),\qquad
K_k=P_k^-H_k^\top(H_kP_k^-H_k^\top+R_k)^{-1}.
$$

P는 상태 오차 공분산, R은 계측 오차 공분산이며 각 성분 단위의 곱으로 표현한다. K는 상태 단위/관측 단위. 국소 선형화 또는 선형 모델의 대표식이며, 가우스 분포·정확한 공분산 등의 가정이 깨진 경우 확률적 안전 보장을 제공하지 않는다. P가 작다는 사실만으로 모델 구조가 맞다는 증거가 되지 않는다. Li et al.의 분포 모델과 칼만 필터 응용: https://doi.org/10.1016/j.jpowsour.2024.234701

더 직접적인 문제는 서로 다른 상태·모수가 같은 설비 센서 이력을 만들어 내지만 내부 냉점은 다를 수 있다는 것이다. [제안] 일치 가능한 상태 집합을 구성한다.

$$
\mathcal X_k=\{x_k:\exists x_0,\theta,w_{0:k-1},b,v
\ \text{such that model, prior bounds and observations agree}\}.
$$

경계 범위·물성·센서 편향·수치오차를 포함한 집합을 사전에 정의한다. 냉점과 누적량에 관한 출력 Q가 X_k에서 크게 달라지면, 후보 센서를 늘리거나 모델의 사용범위를 좁힌다. 빈 집합은 관측·물리·오차 가정의 충돌을 뜻하므로 실패/근거 부족으로 보고한다. 단순히 최적 적합 하나를 남기고 나머지 가능한 상태를 버리지 않는다. 배터리에서 검증된 내부 센서 비교법을 전이하지만, 이 집합의 포함성이 특정 식품에 대해 입증된 적은 없다: not found.

센서 선택 목적함수의 예(공학 제안):

$$
S^*=\arg\min_{S\subseteq\mathcal S,\ C(S)\le B}
\sup_{y\in\mathcal Y_{\rm test}}
\left[\sup_{x\in\mathcal X(y;S)}Q(x)-\inf_{x\in\mathcal X(y;S)}Q(x)\right].
$$

S는 설치 또는 검증에 사용하는 센서 집합, C(S) [비용 단위]는 설치·계측비, B는 허용 예산, Q는 최저 경로 F [min] 또는 제품온도 [K]. Y_test는 사전 지정한 계측 시나리오. 이는 값이 비슷하게 보이는 서로 다른 내부 상태를 구별할 센서를 고르는 설계이지, 식품의 규제 센서 수를 정하는 규칙이 아니다. 보편적인 냉점 센서 개수와 위치의 최적해: not found.

### 1.4 제약 동결건조에서 배운 것 — 온도계가 제품 상태를 교란할 수 있다

[조건부] Xiaofan Jiang, Petr Kazarin, Michael D. Sinanis, Ahmad Darwish, Nithin Raghunathan, Alina Alexeenko, Dimitrios Peroulis (2022), Scientific Reports 12, 12010. 바이알 외부의 유연한 무선 다점 온도센서와 다중물리 모델을 결합하여 내부 온도 분포를 재구성하였다. 저자들은 일반 침습 열전대가 동결·건조 거동을 바꿀 수 있다는 문제를 출발점으로 삼았다. 논문 공개 본문 및 보충자료 링크: https://www.nature.com/articles/s41598-022-16073-x

[조건부] Matej Zadravec et al. (2025), European Journal of Pharmaceutics and Biopharmaceutics 208, 114662. 설비 규모 3D CFD와 바이알 규모 1D 열·물질전달 모델을 결합한다. 챔버 유동과 각 바이알의 승화 및 국소 압력이 상호 영향을 주는 모델이며, 제품온도는 위치에 따라 달라진다. https://doi.org/10.1016/j.ejpb.2025.114662

[제안] 이미 있는 공통 물리 엔진을 다음과 같이 계층화한다.

| 해석 계층 | 역할 | 따로 저장해야 하는 검증 자료 |
|---|---|---|
| 설비(레토르트) | 매체 열분포, 공급 유량·에너지, 적재별 경계 | 설비 내 위치별 계측, 실제 공급 이력 |
| 용기 | 형상·두께, 접촉, 면별 전달, 배치 방향 | CAD/치수/재질, 경계온도 또는 전달 추정 자료 |
| 제품 | 내부 열확산·대류·상태 변화 | 독립 다점 제품온도 이력, 교정 기록 |
| 미생물 | 특정 대상/기질의 반응량 | 내열성 데이터, 검증된 모델 범위 |
| 관측기 | 계측 채널에서 잠재 열상태 및 불확실성 추정 | 입력 센서와 평가 센서의 분리, 위치·시간 기록 |

바이알의 건조 물성·압력 및 식품의 열침투는 서로 다르다. 옮기는 것은 계층 간 보존형 연결과 독립 검증 구조다. 관측용 프로브가 유동이나 접촉을 바꾸는 경우 센서 삽입의 효과를 평가한다. FDA 식품 가이드와 CFIA의 5.9 절에서도 냉점 시험 및 프로브 교란에 관한 고려를 찾을 수 있다. https://www.fda.gov/guide-inspections-low-acid-canned-food-22 ; https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies?wbdisable=true

## 2. 누적 효과와 물질 경로: 제약 연속생산·의료 열치료와의 비교

### 2.1 ICH Q13: 시간별 물질 계보를 관리한다

[관행/지침] ICH의 Continuous Manufacturing of Drug Substances and Drug Products Q13은 2022-11-16 Step 4 채택, FDA의 Q13 최종 지침은 2023년 3월 공개이다. Q13 §3.1.2는 시작·정지·외란 등 과도 상황에서 물질의 체류시간 분포(RTD)를 이용해 공정 동특성을 이해하고, 조성·물성·설비별로 물질 추적과 샘플링·분리 전략을 검토하도록 설명한다. 적용 대상은 의약품 연속생산이다.
- https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf
- https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products

[확립: 확률분포 정의 및 유도] 정상적 흐름에서 보존적인 추적물질 펄스의 출구 질량유량 m_tr(τ) [kg/s]를 측정했다고 가정하면 체류시간 밀도는

$$
E(\tau)=\frac{\dot m_{\mathrm{tr}}(\tau)}{\int_0^\infty\dot m_{\mathrm{tr}}(s)ds},\quad
\int_0^\infty E(\tau)d\tau=1,\quad
\bar\tau=\int_0^\infty\tau E(\tau)d\tau.
$$

E [1/s], τ [s], 평균 체류시간 [s]; 분모는 회수된 추적물질 질량 [kg]. 전량 회수 여부, 측정 종료 시 잔류분, 센서 지연 및 정상성은 따로 확인해야 한다. 회수된 분량을 정규화했다는 사실이 미회수 물질의 체류시간까지 알려 주지 않는다.

시간 불변·선형 보존적 혼합이라면 추적물질 농도 출구 이력의 대표적 합성곱은

$$
c_{\rm out}(t)=\int_0^\infty E(\tau)c_{\rm in}(t-\tau)d\tau .
$$

입출구 농도 [kg/m³]는 같은 기준을 사용한다. 정상 유량 등 위의 가정이 성립하지 않을 경우 이 식을 그대로 사용하지 않는다. 이 정의와 응용의 근거는 ICH Q13 §3.1.2 및 Annex II §2.5이며 합성곱은 선형 시간불변 가정 아래의 수학적 표현이다. RTD만으로 온도-반응 이력이 완전히 정해지는 것은 아니다.

[제안] 공정단계마다 물질 경로 ID와 체류시간을 계승한다. 고정 고형물에서는 공간 구역 ID를, 유동 제품에서는 물질 집단 또는 경로 ID를 보존한다. 평균 체류시간 또는 설비의 평균 F를 각 입자에 복사하지 않는다. 흐름이 변하면 E도 바뀔 수 있고, 온도와 체류시간은 서로 상관될 수 있다. 연속 공정의 경우 조기 통과 경로와 열경계의 상관을 추적해야 한다. 배치형 레토르트에서는 외부 유체의 RTD가 제품 안의 입자 궤적을 나타내지 않으므로 직접 전용 불가. 특정 TAKT 제품의 실측 입자 RTD와 온도 경로의 결합분포: not found.

### 2.2 누적 열량은 온도장의 함수 — 의료 영상의 위치 정합 문제

[조건부] Olaf Dietrich, Sergio Lentini, Osman Öcal, Pierre Bour, Thibaut L. Faller, Valéry Ozenne, Jens Ricke, Max Seidensticker (2024), European Radiology Experimental 8, 92. 한천 팬텀 9회 실험에서 25개 단면의 MRI 온도 영상(2초 간격)과 광섬유 센서 온도를 비교하였다. 센서 끝의 원래 지정 voxel에서 보고한 RMS 온도차의 중앙값 범위는 1.4–3.4 K, 인접 voxel 중 실측에 가장 가까운 것을 사후 선택했을 때는 0.5–0.9 K였다. https://doi.org/10.1186/s41747-024-00479-5 ; 공개 원문 및 온도이력 도표 https://link.springer.com/article/10.1186/s41747-024-00479-5

[제안] 이 결과에서 옮겨야 하는 것은 사후 위치 재선택이 평가를 바꾼다는 점이다. 실제 제품 센서 좌표, 시뮬레이션 좌표 변환, 해상도, 위치 오차를 봉인한다. 온도곡선을 가장 잘 맞추는 다른 위치를 찾아 독립 냉점 검증 성적을 개선하지 않는다. 위치 정합을 탐색하는 자료와 위치가 고정된 최종 평가 자료를 분리한다. 온도장 추정의 보정이 공간 전체의 실제 위험 출력을 직접 검증한 것은 아니다.

### 2.3 D/z/F와 최소 누적량 — 다른 분야의 열량 정의를 혼합하지 않는다

[확립/조건부] FDA의 Sterilizing Symbols (D, Z, F), ITG No.7, 1972-01-09는 등온 로그선형 사멸에서 D의 정의, 온도 의존성과 열침투를 함께 평가하는 원리를 설명한다. FDA가 공개한 IFT의 2000년 보고서는 과학적 검토 자료이며 FDA 정책 그 자체가 아니다(보고서 소개 페이지 확인). 출처:
- https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f
- https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf
- https://www.fda.gov/food/chemical-contaminants-pesticides/safe-practices-food-processes

로그선형 사멸 근사와 공통 대상 균/기질에 대해서만,

$$
D(T)=D_{\rm ref}\,10^{(T_{\rm ref}-T)/z},\quad
F_p=\int_0^{t_f}10^{(T_p(t)-T_{\rm ref})/z}dt,\quad
L_p=\frac{F_p}{D_{\rm ref}}=\log_{10}(N_0/N_f).
$$

D_ref [min]는 기준온도 T_ref에서 생존수가 1/10이 되는 등온 시간; z [K]는 D가 1/10로 감소하는 온도차; t [min]은 실제 물리시간; F_p [min]은 경로 p의 기준온도 등가 시간; L_p [무차원 log10 감소량]; N_0,N_f는 같은 단위(CFU/g 또는 CFU/mL 등)로 측정한 생존 농도. T_p는 위치가 아닌 물질 경로의 온도일 수 있다. 식은 FDA 정의에서의 수학적 도출이다. 제품의 생존수는 열이력만으로 측정된 것이 아니다.

의료의 열치료 모델은 조직의 열손상과 관계되는 다른 생물학적 모델이며, 식품의 D/z를 대신할 수 없다. MRI 연구가 검증한 것은 온도 비교이지 식품 사멸이 아니다. https://doi.org/10.1186/s41747-024-00479-5

최소 누적량을 관심 출력으로 설정한다.

$$
Q_F=\inf_{p\in\mathcal P}F_p,\qquad
F_{\rm env}=\int_0^{t_f}10^{(\inf_{p\in\mathcal P}T_p(t)-T_{\rm ref})/z}dt\le Q_F.
$$

이는 동일한 양의 z, 동일 기준온도, 공통 적분 구간의 경우의 수학적 부등식이다. 순간 최소를 이어 붙인 경로는 실제 물질 경로일 필요가 없다. 특히 측정된 몇 지점의 최소는 전체 최소의 하한이 아니다. 물질·생물학적 계수가 위치에 따라 다르면 최소화 대상은 온도가 아니라 실제 국소 사멸률 또는 누적 감소량이어야 한다. [제안] Q_F의 관측가능성과 검증 가능한 범위를 별도 명세한다.

## 3. 모델 축약: 수치해석의 오차를 실측 오차와 혼동하지 않기

### 3.1 2022년 관심 출력 중심 모델 축약 연구

[조건부] Michael K. Sleeman, Masayuki Yano (2022), Computer Methods in Applied Mechanics and Engineering 388, 114206. 시간 의존 비선형 PDE에 대해 reduced basis, hyperreduction, dual-weighted residual(DWR)을 결합하여 관심 출력의 오차를 제어하는 방법을 연구했다. 공동·익형 주위 유동의 수치 사례에서 출력 오차 0.5% 미만 및 두 자릿수 이상의 계산 가속을 보고한다. 이것은 유동의 수치 벤치마크이지 식품 열침투·미생물 검증 결과가 아니다. https://doi.org/10.1016/j.cma.2021.114206

[제안] 물리 모델 M \dot x=A x+B u+g(x,u)에서 대표 상태 x≈V a를 사용하고, 축약 기저 V를 선택한다.

$$
V^\top M V\dot a=V^\top A V a+V^\top B u+V^\top g(Va,u).
$$

x는 온도 상태 [K] 등, M은 열용량 행렬 [J/K](열 상태에 해당하는 경우), A는 열전달 행렬 [W/K], Bu와 g는 열원 [W]. V는 동일 단위로 스케일링한 열 상태에 대한 무차원 기저, a는 저차 좌표 [K]. 비선형·혼합 단위 상태에서는 단위 정규화를 별도로 정의한다.

관심 출력의 예는 모든 온도 노드의 L2 오차가 아니라 Q_F 또는 공간별 최저온도다. DWR 개념을 차용한 일반적인 일차 오차 표현은

$$
\delta Q\approx\sum_{k}\lambda_k^\top r_k,\qquad
r_k=x^{\rm ROM}_{k+1}-f_{\rm HF}(x^{\rm ROM}_k,u_k).
$$

r_k는 고정밀 모형에 대한 상태 잔차(상태 단위), λ_k는 출력 Q 단위/상태 단위의 민감도 가중치이다. Q가 F라면 결과 [min]. 잔차의 부호 정의에 맞게 λ를 정의해야 한다. 최소값의 위치가 바뀌는 경우 Q의 미분이 불연속적일 수 있으므로 하나의 adjoint로 항상 충분하다고 가정하지 않는다. 여러 후보 경로를 별도 평가하거나 보수적 상계로 전환한다. 이 식은 DWR 연구에서 착안한 설명용 설계이며 식품 모델에 대해 인증된 오차 평가기가 아니다.

[제안] 다음의 오차 분해를 기록한다.

$$
\hat Q_{\rm ROM}-Q_{\rm obs}
=(\hat Q_{\rm ROM}-\hat Q_{\rm HF})
+(\hat Q_{\rm HF}-Q_{\rm obs}).
$$

Q는 같은 위치·경로·시간·단위를 가진 출력, HF는 고정밀 모델, ROM은 축약 모델, obs는 독립 관측에서 계산한 출력이다. 첫 항은 축약 오차, 둘째 항은 고정밀 모델의 물리·경계·계측 등의 복합 오차. 첫 항이 작다고 둘째 항이 작은 것은 아니다. 실제 전체 최소 Q를 직접 관측하지 못한 경우 Q_obs는 검증 센서의 출력이라고 제한한다. 두 모델 모두 관측보다 높은 F를 낼 수 있다는 것이 가장 중요한 실패 모드다.

### 3.2 2025~2026년 실제 공정과의 연결 사례

| 연구(연도/학술지) | 관측·보고된 결과 | 전이/한계 | 출처 |
|---|---|---|---|
| Weifu Wang & Guoqiang Zhang, 2026, Processes 14(10), 1539 | 수소 생산용 산업 열교환기 DCS에서 물리 제약과 시간 가변 총괄 열전달계수 U를 이용한 저차 추정. 잡음과 가변 부하를 다룸 | 열교환계수 갱신, 비물리적 파라미터 차단, 갱신 롤백은 전이 가능. 준정상 열교환기 결과를 비정상 식품 내부 극값 검증으로 전이 불가. 저자도 장기 열화 라벨 부족을 명시 | https://doi.org/10.3390/pr14101539 |
| Yuichiro Gomi, Shoichi Inaba, Isamu Mukai, 2026, Journal of Food Engineering 407, 112830 | 15종 포장제품의 실험 온도 이력으로 Ball, Hayakawa, 1D APNS, 2D APNS 비교 | 제어·모델 축약 연구의 식품 직접 대응 사례. 비교 결과의 상세 원표와 원자료는 not found(초록 확인, 원문 접근 제한). 새 제품의 성능 보장으로 해석 불가 | https://doi.org/10.1016/j.jfoodeng.2025.112830 |
| Jacobo G. Baldonedo, Miguel Míguez-Coto, Enrique Casarejos, José R. Fernández, 2026, Journal of Food Engineering 418, 113118 (11월호) | 식품 열처리 외란에 대한 계산 연구에서 POD 축약 모델이 full finite-element 결과 대비 대략 10배 계산 가속을 보고 | 실시간 후보 평가용 저차화 가능성. 저차–고정밀 일치만으로 독립 제품온도 검증 및 실제 이탈 공정 승인 아님. 실제 운전 교정법의 구현·추천은 본 연구 범위 밖. 독립 이동 냉점 실측 근거는 확인하지 못함 | https://doi.org/10.1016/j.jfoodeng.2026.113118 |

위의 최근 논문은 출판사 검색 인덱스의 초록 및 노출된 본문을 확인한 결과다. 2026년 11월 논문은 최신 직접 관련 후보로 분류하지만, 상세 검증표까지 직접 열리지 않았으므로 보편적 규칙을 채택하지 않는다.

[제안] 공통 엔진의 성능 시험에서는 (i) 보존형 열네트워크, (ii) 파라미터 식별을 포함한 관측기, (iii) 출력 중심 ROM, (iv) 독립 고정밀 PDE 모델을 분리한다. 모델의 동일한 경계 입력·해상도·출력 조건에서 계산시간 비율 t_HF/t_ROM(무차원)을 측정하고, 최저 누적량의 오차와 같이 보고한다. TAKT에서의 실제 가속률 및 정확도: not found/미실행.

## 4. 통계학과 예측미생물학 — 계수의 범위가 곧 적용 범위다

### 4.1 최근 연구는 단일 대표 D/z보다 변동의 구조를 중시한다

| 연구 및 근거 수준 | 데이터 규모·범위 및 주요 결과 | 사용 제한 및 전이 |
|---|---|---|
| Giannakourou, Saltaouras, Stoforos (2021), Journal of Food Science 86(6), 2172–2193 [수치 실험] https://doi.org/10.1111/1750-3841.15770 | 가정한 D/z에서 모의 생존 데이터를 만들고 ±2.5% 또는 ±5%의 오류를 넣어 추정치와 공동 95% CI를 평가 | 파라미터 식별용 시험 설계와 공분산 기록으로 전이. 모의 데이터는 실측 계수가 아니다 |
| Yadwinder Singh Rana, Long Chen, Yang Jiao, Lynn M. Johnson, Abigail B. Snyder (2024), Food Microbiology 121, 104515 [메타분석] https://doi.org/10.1016/j.fm.2024.104515 | 저수분 식품 27개 연구, 평균 D값 782개. Salmonella의 기질별 반응표면 적합 R²는 반죽형 0.90, 분말형 0.48로 보고 | 식품 물성·수분활성·구조·측정법에 따라 모집단을 나눈다. 모델 적합 R²는 신규 제품의 예측오차가 아님 |
| Soundarya T. Karamcheti, Gale Brightwell, Phil Bremer, Matthew R. Schofield (2025), Food Microbiology 128, 104731 [계층 베이즈 메타분석] https://doi.org/10.1016/j.fm.2025.104731 | Listeria spp. 액상 배지 27개 논문, 76개 균주, D값 476개. 분석 범위 55–70 °C, pH 3–8. 연구 간 변동이 균주 간 변동보다 크게 추정됨 | 연구·균주 효과를 별도 계층으로 표현. 다른 균종, 고형/저수분 제품, 온도·pH 외삽에 전용 금지. 보충자료 공개라고 명시되지만 해당 원자료 다운로드는 하지 않음 |
| Hiroki Abe & Susumu Kawasaki (2026), International Journal of Food Microbiology 444, 111446 [ML 실험] https://doi.org/10.1016/j.ijfoodmicro.2025.111446 | C. jejuni 38 균주의 55 °C 데이터에 수정 Weibull 모델과 유전체 특징을 사용. leave-one-out 검증 RMSE 0.83 log 감소량. 679개 유전체로 변동을 추정 | 단봉 분포를 가정하지 않는 모델링의 근거. 다른 종·기질·가열 이력으로 전용 금지. 유전체 기반 추정이 실제 배치의 사멸을 인증하지 않음 |

보조 서지 및 공개 초록: https://pubmed.ncbi.nlm.nih.gov/34056729/ ; https://pubmed.ncbi.nlm.nih.gov/38637077/ ; https://pubmed.ncbi.nlm.nih.gov/39952750/ ; https://pubmed.ncbi.nlm.nih.gov/40974773/ .

계수의 실측 수치 자체는 기존 총론 §3.2의 범위표를 재사용한다. 여기서 새로 확인한 2025년 계층 연구의 원문 수치별 D/z 사후분포 및 신뢰/신용구간 표: not found(공개 초록과 보충자료의 존재까지 확인했으나 해당 원표는 확보하지 못함). 위 표의 온도와 pH 범위는 논문의 분석 범위이지 운전 조건이나 안전 요건이 아니다. 새로운 대상 제품에 대해 독립 측정된 D/z의 수치 범위: not found.

### 4.2 모델의 계층화와 식별 가능성

[제안] 통계학의 mixed effects를 다음과 같이 연결한다. 아래는 Karamcheti 등의 논문 원식을 재현하는 것이 아니라, 그 문제 설정에서 착안한 모수 레지스트리의 예다.

$$
\log_{10}(D_i/{\rm min})=
\beta_0+\beta_T(T_i-T_*)+\boldsymbol\beta^\top m_i
+a_{\rm strain(i)}+b_{\rm study(i)}+\epsilon_i .
$$

D_i [min], log 항 무차원; β_T [1/K]이고 고전 D/z 조건에서는 β_T=-1/z; m_i는 pH, 수분활성 등 정의된 기질 공변량(각 차원과 단위를 따로 등록), β는 각 단위의 역수; a와 b는 각각 균주·연구별 무차원 변동; ε는 실험/모형 잔차. 데이터가 충분하면 균주별 기울기나 상관 구조도 고려할 수 있다. 균주, 제품 및 실험법의 변동을 고정 계수 하나의 측정오차로 섞지 않는다. 연구 근거: https://doi.org/10.1016/j.fm.2025.104731 ; https://doi.org/10.1016/j.fm.2024.104515

모수를 적합하는 방법과 별개로 어떤 모수가 식별되는지 확인해야 한다. [확립: 국소 선형화의 수학적 도출] 실험의 관측 예측 g(θ)에 대해 J_{ij}=∂g_i/∂θ_j, 계측 오차 공분산 Σ_y를 사용하면 정보 행렬의 대표 형태는 I=JᵀΣ_y^{-1}J이다. J의 열이 거의 선형 종속이면 모수들의 개별 추정이 불안정할 수 있다. 서로 다른 D_ref와 z가 동일한 온도 구간의 곡선을 잘 맞출 수 있다는 점을 시험한다. 2021년 연구의 공동 신뢰영역 및 가상 데이터 비교가 이 문제에 대응한다. https://doi.org/10.1111/1750-3841.15770

[제안] 모수 레지스트리에 다음 항목을 필수화한다: organism/strain, matrix, measurement method, temperature and pH/aw domain, parameter covariance or joint draws, sample ID, fitted versus independently measured, provenance URL, non-isothermal validity, model family, detection/quantification limit. 결측 모수는 임의 기본값을 채우지 않는다. 계층 모형의 모수 추정치는 독립 측정이 아니라 추정값이라고 표시한다.

[조건부/논쟁] 여러 종을 하나의 계수식으로 합칠 수 있는가? van Lieverloo, Bijlaart, Wells-Bennik, Den Besten, Zwietering (2021), Microbial Risk Analysis 19, 100174는 식품 환경 변수 보정 후 여러 영양세균의 열사멸 동특성 유사성을 분석했다. https://doi.org/10.1016/j.mran.2021.100174 . 이는 특정 변수의 설명력을 검토할 근거이지 모든 균주의 물리·생물학적 차이를 무시하라는 의미가 아니다. 2024년 저수분 메타분석 및 2026년 균주 변동 연구가 보여 주는 데이터별 성능 차이와 함께 고려해야 한다. 보편 D/z를 정당화하는 원문: not found.

### 4.3 통계적 보정 — conformal prediction과 위험 제어

[확립: 조건부 수학적 보장] Anastasios Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster (2024), ICLR, 「Conformal Risk Control」은 교환가능한 표본의 유계·단조 손실에 대해 미래 표본의 기대 손실을 제어하는 보정을 제안한다. 원문 §1.1과 식 (4)를 확인하였다. https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

[제안] 전체 온도이력의 과대예측을 측정 런 단위 하나의 점수로 만든다. r은 독립적으로 수집한 검증용 배치, j는 사전 지정한 측정 위치, k는 사전 지정한 시간 격자이다.

$$
s_r=\max_{j,k}(\hat T_{rjk}-T^{\rm obs}_{rjk}),\qquad
q=s_{(\lceil(n+1)(1-\alpha)\rceil)} .
$$

n은 보정 런 수(센서 수 또는 시간 샘플 수가 아니다), α는 공학 예측 보정에 사전 지정한 미포함 확률(무차원), s와 q는 K. 순위가 n을 넘으면 q=+∞로 두어 유효한 유한 하한을 제시하지 않는다. 보정 모델을 고정하고 런 단위 점수가 교환가능하면 다음 런의 등록된 센서·시간격자에 대한 동시 하한 T_L=hat T−max(0,q)의 주변적 포함성을 평가할 수 있다. 센서 오차·시간 및 위치 정합은 독립적으로 포함해야 하며, 미계측 공간의 진짜 최저온도를 보장하지 않는다.

직접 F에 대해 보정하는 경우 s_r=max_j(F_pred,rj−F_obs,rj) [min]으로 대체할 수 있다. 온도 기반 보정과 F 기반 보정 중 사전에 하나의 판정 규칙 또는 다중 비교 보정 방식을 선택한다. 동일 보정 데이터로 모델과 보정값을 모두 선택하지 않는다.

일반 conformal risk control의 손실 L_i(λ)∈[0,B]는 λ 증가에 따라 감소한다고 가정한다.

$$
\hat R_n(\lambda)=\frac1n\sum_{i=1}^nL_i(\lambda),\quad
\hat\lambda=\inf\left\{\lambda:
\frac{n}{n+1}\hat R_n(\lambda)+\frac{B}{n+1}\le\alpha\right\}.
$$

논문의 교환가능성, 단조성, 적절한 최댓값·위험 달성 가능성 등 정리 조건 하에 E[L_{n+1}(hat λ)]≤α이다. L과 B,α의 단위는 선택한 손실의 단위이며, 지시손실은 무차원, n은 런 수. 적용 예로 공학적 하한이 독립 센서에서 계산한 Q_obs보다 큰 사건의 지시손실을 고려할 수 있다. 위험 달성이 불가능하면 자동 보류한다. **기대 손실 제어는 개별 로트, 새 기질, 미계측 공간의 안전 보장이 아니다.** 이 통계 결과를 실제 공정의 허용 미생물 위험이나 규제 기준으로 설정하지 않는다.

배치 내 시계열을 임의로 섞어서 표본 수를 늘리거나, 같은 제품에서 연속 측정한 샘플들을 서로 독립인 n으로 세는 것은 금지한다. 제품/용기/설비 변동이 있을 때는 교환가능성이 성립하는지를 새로 평가한다. 실제 TAKT 데이터에서 교환가능성 및 위험 보정 성능: not found.

## 5. 운용과학 및 제어 — 빠른 계산보다 보류·범위 관리가 우선

[조건부] Kim Peter Wabersich & Melanie N. Zeilinger (2021), Automatica, 109597, predictive safety filter는 학습 제어기의 제안이 제약을 침해하지 않도록 별도 예측 제어 문제에서 검사·수정하는 구조다. https://doi.org/10.1016/j.automatica.2021.109597 . 같은 저자들의 2023 IEEE Transactions on Automatic Control 68(5), 2638–2651 연구는 모델 가정의 오차로 필터의 이론 보장이 깨질 수 있음을 다루며 복구 메커니즘을 제안한다. https://doi.org/10.1109/TAC.2022.3175628 . 이론적 제약 만족과 실제 물리 대상의 안전 인증은 구별되어야 한다.

[제안] 식품 모듈에는 현장 제어기가 아닌 **연구 후보 평가 필터**를 둔다. 물리 모델로 후보 u의 경제성을 평가하더라도, 그 후보의 유효성을 별도 상태로 먼저 평가한다.

$$
\mathcal U_{\rm eval}=\{u\in\mathcal U_{\rm declared}:
\operatorname{DomainOK}(u,\Theta,\mathcal I_t),\
\operatorname{EvidenceOK}(\mathrm{COU}),\
\operatorname{DataOK}(\mathcal I_t)\}.
$$

$$
J_{\rm sim}(u)=c_E E(u)+c_t t(u)+c_Q\,\ell_Q(u).
$$

u는 선언된 가상 실험 후보 벡터; U_eval은 연구 평가 가능한 후보의 집합; Θ는 입증된 물성·경계·오차 집합; COU는 모델 사용 맥락; E [kWh], t [h], ℓ_Q는 무차원 또는 정의된 품질 손실량, c_E [비용/kWh], c_t [비용/h], c_Q [비용/품질 손실 단위]. E를 계측 전력 P[W]와 초 시간의 적분으로 얻으면 E=∫P dt_s/(3.6×10^6) kWh. 열량과 전력을 중복 집계하지 않는다.

이 목적함수는 비용과 시간 및 가상 품질 손실의 비교를 위한 제안이지 실제 안전 제약의 대체가 아니다. 공정 승인 여부를 J_sim에 가중치로 넣지 않는다. 불확실한 냉점 또는 누락된 자료는 비용이 낮더라도 통과로 바꾸지 않는다. 목적함수 평가가 가능한 것과 조업 지시를 생성할 수 있는 것은 별개이다. 실제 조업에서는 승인된 외부 절차 및 규제에 따르는 권한자가 결정한다. 21 CFR 113.83 및 113.89: https://www.law.cornell.edu/cfr/text/21/113.83 ; https://www.law.cornell.edu/cfr/text/21/113.89 .

[제안] 상태별 처리:

| 상황 | 연구 시뮬레이터의 응답 | 하지 않아야 할 일 |
|---|---|---|
| 유효 범위, 필요한 입력 및 독립 검증 충족 | 공학적 예측·비용·신뢰범위 표시 | 실측 대신 제품 안전을 단정 |
| 중요 계측 누락, 유동·형상 변화, 신뢰 범위 이탈 | OUT_OF_DOMAIN 또는 INSUFFICIENT_EVIDENCE | 가장 유사한 레시피를 자동 승인 |
| 특정 검증 런에서 치사량 과대평가 | ENGINEERING_TEST_FAIL, 재식별 및 재검증 필요 | 오차 평균으로 통과 처리 |
| 실제 공정 이탈 또는 승인 요청 | 외부 권한자 검토 필요 상태만 표시 | 시뮬레이션 기반 가동 연장/재처리/출하 지시 |

외부 권한자의 결정 레코드가 별도 시스템에서 전달되는 경우에만 그 출처를 표시한다. 시뮬레이터의 점수로 권한 상태를 직접 변경하지 않는다.

## 6. 최근 실측 근거와 공개 자료: 총론에서 쓰지 않은 검증 후보

### 6.1 다점 열침투 및 시간 가변 열계수에 관한 2025년 자료

[조건부] Curtis H. Stowe, Sneh Punia Bangar, William S. Whiteside, Ronald L. Thomas, Sohan Birla (2025), Journal of Food Process Engineering 48(4), e70101, 「Effects of Semi-Rigid Plastic Trays Geometry on Heat Penetration in a Retort Process as Demonstrated via Heat Mapping」. 비슷한 부피의 원형·삼각형·타원형·직사각형 트레이에 식품 모사물을 채우고 트레이당 7개 열전대로 시간별 온도를 기록했다. 연구의 회전수는 6 rpm이었다. Table 3의 위치별 평균 온도 시간표(°F)를 검색 색인에서 확인했다. 예를 들어 삼각형 트레이의 위치별 최소 순위는 시간에 따라 바뀐다(초기 위치 7, 6분 위치 5, 마지막 표 시각 위치 7). 이는 공개 표의 순위를 직접 비교한 결과일 뿐이며, 실제 이동 물질이나 전체 공간의 최소 누적 F를 추적한 증거는 아니다. 표는 평균값이므로 개별 반복실험의 불확실성을 재구성할 수 없다. 이 자료는 새 벤치마크 후보로 매우 유용하다. https://doi.org/10.1111/jfpe.70101 ; https://onlinelibrary.wiley.com/doi/full/10.1111/jfpe.70101

[조건부] Hussain Albattah Alhusni & Suresh Krishnan (2025), ACS Omega 10(37), 43252–43263, 「Time-Dependent Heat Transfer Coefficients of Standard Cans during Pasteurization」. 330 mL 포도주스 캔과 수조의 온도이력 비교 실험 및 330/500/1000 mL의 수치 해석이다. 18°Brix 주스에서 평균 점도 0.0032 Pa·s를 보고한다. Table 3의 60 °C 가열 수치해석에서 1000 mL 캔 외부 측면과 바닥의 시간평균 열전달계수 예시는 각각 약 781, 2391 W/(m² K)이다(이는 독립 실측 h가 아니라 CFD에서 계산한 값). Fig. 3의 중심온도 비교는 저자가 최대 약 ±2% 차이라고 보고하며, 사용한 열전대/기록장치의 불확실성은 ±2 °C라고 설명한다. 이 오차의 퍼센트 분모는 원문 지표 정의를 별도 확인해야 하므로 자체 허용오차로 쓰지 않는다. 평균 h 경계조건만 사용한 계산이 완전 결합 수조 모델보다 더 빠른 가열 및 큰 누적 치사량을 예측했다는 비교가 중요하다. 직접 검증은 중심의 가열 이력이며 냉점 전체 실측 검증으로 확대할 수 없다. https://doi.org/10.1021/acsomega.5c07256 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12461314/ .

[수학적 도출/제안] 열전달계수는 다음과 같은 관측·계산 정의를 가진다.

$$
h_{\rm eff}(t)=\frac{\bar q''(t)}{T_{\rm wall}(t)-T_{\rm bulk}(t)},\qquad
\bar q''=\frac1A\int_A q''(\mathbf x,t)dA.
$$

q'' [W/m²], 면적 A [m²], 온도차 [K], h_eff [W/(m² K)]. 분자·분모의 방향 및 내·외벽 정의를 일치시킨다. ΔT가 작으면 비율이 불안정하고, 시간평균 h와 시간별 열유속의 평균은 일반적으로 같지 않다. 구역별 h의 독립 계측 불확실성과 해당 제품의 전용 가능 범위: not found. CFD 산출 h를 물성 실측값으로 승격하지 않는다. 위의 연구 및 2026년 열교환기 연구에서 착안한 계수 정의/갱신 경계: https://doi.org/10.1021/acsomega.5c07256 ; https://doi.org/10.3390/pr14101539

### 6.2 공개 데이터의 이용 가능성과 용도

| ID | 자료(원문 URL) | 확인한 내용 및 데이터 형태 | 적합한 평가 및 미확보 항목 |
|---|---|---|---|
| A1 | Li et al., 2024 https://pure.coventry.ac.uk/ws/portalfiles/portal/94810489/Amietszajew2024VoR.pdf | Fig. 4–5의 중심/표면 실측·예측 온도 그래프; 공개 PDF 및 그림 확인 | 배터리 관측기 및 내부/표면 분리의 공통 엔진 시험. 식품 계수 금지. 원시 CSV는 요청 제공, 미확보 |
| A2 | Jiang et al., 2022 https://www.nature.com/articles/s41598-022-16073-x | 동결건조 다점 온도 계측과 모델 공개 본문, 보충자료 링크 | 계측 위치 및 경계 연결의 공통 시험. 식품 사멸 자료 아님 |
| A3 | Dietrich et al., 2024 https://link.springer.com/article/10.1186/s41747-024-00479-5 | 광섬유 센서와 MRI의 시계열 비교, 공개 본문 | 시간/공간 정합 및 사후 최적 위치 선택 편향 시험. 개별 원시 배열 not found |
| A4 | Stowe et al., 2025 https://onlinelibrary.wiley.com/doi/full/10.1111/jfpe.70101 | Table 3, 4개 형상에 대한 위치별 평균 온도 표의 검색 노출 자료 | 여러 위치의 순서 교차·형상 민감도 평가. 개별 런, 완전한 경계 이력, 진짜 물질 경로 원자료 not found |
| A5 | Alhusni & Krishnan, 2025 https://pmc.ncbi.nlm.nih.gov/articles/PMC12461314/ | Fig. 3 중심온도 이력 비교, Table 1 물성, Table 3 CFD 열계수, 공개 원문 색인 | 고정 h와 시간 가변 경계의 비교. 전체 냉점 실측 및 원시 센서 데이터 not found |
| A6 | Karamcheti et al., 2025 https://doi.org/10.1016/j.fm.2025.104731 | 보충자료에 분석 데이터가 있다고 저자 명시 | 기질/균주/연구별 계층 추정 및 연구단위 분할 후보. 보충 원자료 미다운로드 |
| A7 | Gomi et al., 2026 https://doi.org/10.1016/j.jfoodeng.2025.112830 | 15종 제품 이력 비교 논문 초록 확인 | 기존 식품 열침투 모델 간 비교. 원표/CSV/독립 예측 분할 not found |
| A8 | USDA ARS ComBase https://combase.ars.usda.gov/ ; https://apps.ars.usda.gov/pmip/combase | 환경조건, 미생물 성장·생존 데이터의 탐색 및 다운로드 안내 | 독립 반응 계수 후보 및 조건 메타데이터. 온도 이력과 제품의 실제 냉점 경로가 짝을 이루는 자료는 not found. 이번 조사에서 개별 레코드 추출하지 않음 |

[제안] A4는 위치별 평균 온도 자료의 재현/진단으로 먼저 사용하되 실제 배치별 독립 예측 검증으로 계산하지 않는다. A5의 중심온도 자료는 중심에 대한 검증만 의미하며 냉점을 인증하지 않는다. A1–A3의 타산업 데이터를 식품 생물학 시험과 분리한다. A6/A8의 생물학 자료를 A4/A5의 열침투 자료와 단순 결합하여 동일 제품·균주의 종합 검증이라고 표시하지 않는다.

원표의 °F를 °C로 환산할 때 T_C=(T_F−32)×5/9, 온도차는 ΔT_C=ΔT_F×5/9이다. 사진/그래프를 수치화할 때 시간축, 좌표, 실측·예측 선의 구분 및 픽셀 오차를 저장하고, 그래프에서 읽은 값을 원자료라고 표현하지 않는다. 이 보고서에서는 수치화 작업을 실행하지 않았다.

## 7. 의료기기 V&V의 신뢰성 계약: 사용 맥락별 검증으로 바꾸기

### 7.1 2023년 FDA CDRH 지침에서 옮길 방법

[관행/지침] FDA CDRH, 2023-11-17, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions. 물리·기전 모델을 이용하는 의료기기 규제 제출에서 질문, 사용 맥락(Context of Use, COU), 모델 영향과 결정 결과의 위험, 사전 증거 계획, 적절성 평가를 연계하는 비구속적 지침이다. 순수 ML 모델은 적용 범위가 아니다. 원문 PDF §V 및 VI, 도표 페이지를 직접 확인했다.
- https://www.fda.gov/media/154985/download
- https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions
- ASME V&V 40에 대한 FDA의 인정 정보: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=38534

[제안] COU를 아래처럼 구체화하고 모델 신뢰성 판정을 사용 목적에 귀속시킨다. 숫자로 위험 등급을 곱하거나 가상의 규제 위험 기준을 만들지 않는다.

| COU | 필요한 검증 증거 | 범위 밖 |
|---|---|---|
| 교육용 온도·에너지 동향 시각화 | 에너지 보존, 수학 검증, 단위/상태 복원 | 안전·승인 판단 |
| 센서 배치 또는 독립 검증 시험 설계 | 실측 위치와 모델의 정합, 물성 식별, 비교 후보 검토 | 실험을 대신한다는 주장 |
| 지정 형상/제품의 열이력 연구 | 독립 런 및 경계, 모델 오차, 열유동 범위, 사전 판정 계약 | 다른 제품으로 외삽 |
| 특정 대상 미생물의 계산적 반응량 연구 | 앞 단계 + 별도의 적절한 반응 데이터, 공동 모수 불확실성 | 실제 생존의 보증 |
| 예정공정 승인, 변경, 공정 이탈 평가, 제품 출하 | 외부 적격 전문가와 해당 관할의 실제 절차 | 시뮬레이터 단독 권한 |

FDA의 의료기기 지침은 식품법규가 아니다. 식품의 실제 권한 경계는 다음의 미국 저산성 밀폐 식품 규정에서 확인한다.

[확립: 규정] 21 CFR 113.83은 적격 전문자가 중요 인자와 상업 생산 변동을 고려하여 예정공정을 설정하도록 요구하며, 필요한 경우 열사멸 자료, 열침투에 근거한 계산 및 접종 용기 등 과학적 방법을 활용하도록 한다. 21 CFR 113.89는 예정공정 미충족 또는 중요 인자 이탈 시 별도 평가·기록 등의 조치를 규정한다. FDA에 예정공정을 제출하는 행위와 승인 개념도 구분한다(21 CFR 108.35). https://www.law.cornell.edu/cfr/text/21/113.83 ; https://www.law.cornell.edu/cfr/text/21/113.89 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35

[관행/지침] CFIA의 Heat-penetration studies는 위치 선정과 반복시험의 필요성, 실제 생산에서 예상되는 불리한 조건, 프로브에 의한 교란 등을 다루는 캐나다 지침이다. 국가 및 제품에 따라 실제 법적 적용은 다르다. https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies?wbdisable=true

이 지침들에서 공통으로 옮길 수 있는 것은 증거의 추적성·적용범위·독립 비교의 중요성이다. 어떤 지침도 본 TAKT 모델을 인증하지 않았다. 특정 TAKT 제품의 공정 권한자, 적용 법규의 상세 분류, 예정공정 문서 및 승인된 운전 범위: not found.

### 7.2 공학적 예측 기각 계약 — 비대칭 오차와 상한

[제안] 하나의 예측을 승인하는 대신 독립 런을 단위로 실패를 찾는다. 모델·경계 입력·센서 위치·미생물 파라미터 선택·계산 구간을 사전 봉인한다. 검증용 내부 센서는 예측 입력에 넣지 않는다. 실시간 관측기를 평가할 경우 외부 센서만 사용한 예측/필터링과 실제 내부 센서를 비교한다. 적합이나 보정에 쓰인 런과 독립 평가 런은 구별한다.

각 런 r, 검증 센서 j에 대해

$$
e_{rjk}=\hat T_{rjk}-T^{\rm obs}_{rjk},
\quad RMSE_{rj}=\sqrt{\frac{\sum_k e_{rjk}^2}{n_{rj}}},
\quad M_{rj,+}=\max(0,\max_k e_{rjk}).
$$

n_rj는 유효 매칭 샘플 수, e/RMSE/M_+는 K. 측정 시각·센서 응답·좌표 정합이 사전에 지정돼야 한다. 모든 평가 시각에 대해 예측과 실측을 동일한 T_ref,z 및 적분 구간으로 적산한 뒤 F_pred, F_obs를 비교한다.

$$
d_{rj}=F^{\rm pred}_{rj}-F^{\rm obs}_{rj},\quad
\operatorname{FAIL}\ \Longleftarrow\ \exists r,j:\ d_{rj}>U_{rj}^{\rm diff}.
$$

d와 U_diff [min]; U_diff는 비교 대상의 계측·수치화·시간·적분 등에 대한 사전 정의된 비교 불확실성. 순수 생물학 계수의 불확실성과 구조적 모델 오류는 따로 보고하며, 실패를 피하려고 사후에 U_diff를 늘리지 않는다. 이 식은 총론의 기각 규칙을 런·공간별로 강화한 공학 제안이며, FDA의 허용치라고 주장하지 않는다.

더 강한 모델 적절성 평가에서는 단순히 d≤U_diff인 것이 아니라 사전 공학 허용 상한 δ_eng [min]보다 과대평가의 불확실성 상계가 작음을 입증하도록 한다. 예를 들어 비교 오차의 적절한 상계가 U_diff인 경우

$$
d_{rj}+U_{rj}^{\rm diff}\le\delta_{\rm eng}
$$

를 별도 근거 충족 기준으로 검토한다. 둘 사이 구간은 근거 부족이다. δ_eng를 규제 허용오차라고 해석하지 않는다. 보편적인 FDA/CFIA 허용 F 과대오차, 공통 RMSE 임계값, 허용 α, 최소 보정 런 수: not found. 이 수치들은 검증 용도와 위험을 정한 뒤 독립 시험 계약에서 정하고, 실제 식품 안전 기준은 외부 권한자의 영역이다.

[수학적 도출] 공간·경로별 예측 온도에 대해 전 평가 구간에서 |T_pred−T_true|≤ε_T가 입증되고 z>0가 동일하다면

$$
10^{-\epsilon_T/z}F_{\rm true}\le F_{\rm pred}\le10^{\epsilon_T/z}F_{\rm true}.
$$

이는 지수 치사율의 단조성으로부터 유도된다. 단순 RMSE만으로 ε_T 같은 균일 상한을 얻을 수 없다. 특정 검증 센서에 대해 입증된 상한을 전체 공간에 전이할 수도 없다. 경로가 같은지, 시간 구간 및 계수의 동일성 여부를 검증한다. 한 위치의 F가 관측보다 적게 예측된 사실도 모든 다른 위치에 대한 보수성을 보장하지 않는다. FDA D/z/F 정의: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f

최종 상태는 다음 중 하나만 반환한다: ENGINEERING_PASS_FOR_DECLARED_COU, ENGINEERING_TEST_FAIL, INSUFFICIENT_EVIDENCE, OUT_OF_DOMAIN. 별도의 외부 process_authority_reference는 판정 함수의 출력이 아니다.

### 7.3 희소 표본에서 실패가 없었다는 결과의 해석

[확립: 이항 모델의 수학적 도출] 사전 정의된 독립·동일분포 런 n개에서 과대예측 실패가 한 번도 발생하지 않았다고 가정하면, 실패확률 p에서 그러한 사건의 확률은 (1−p)^n이다. 한쪽 신뢰수준 1−α에서 이 상황의 정확한 이항 상한은

$$
p_U=1-\alpha^{1/n}.
$$

p, p_U, α는 무차원, n은 독립 런 수. n=0에서는 정의하지 않는다. 이는 시행을 독립 베르누이로 가정한 산술 결과이며 미계측 공간·새로운 배합·공정 이탈 등 다른 모집단으로 확장되지 않는다. 실패 0회는 실패확률 0이라는 증거가 아니다. 본 공학 시험에서는 보정된 하한의 검증 실패에 적용할 수 있으나, 이 p를 식품으로 인한 위해 발생률이나 허용 위험으로 해석해서는 안 된다. 실제 TAKT의 독립 런과 실패 수: not found.

### 7.4 테스트 매트릭스

| 시험 ID | 독립 변수/시험 구간 | 판정 대상 | 실패 시 조치 |
|---|---|---|---|
| E01 | 동일한 열모델·입력에서 스텝 및 공간 해상도 변경 | 보존, 센서별 T 및 F, 최소 경로 출력 수렴 | 수치 해상도 개선 |
| E02 | 동일 설비 경계, 서로 다른 용기 위치/형상 | 센서별 온도이력, 공간 순서 교차 | 설비와 제품 모델 구분 재검토 |
| E03 | 봉인된 배치, 외부 센서만 관측기에 제공 | 독립 내부 센서에 대한 예측 | 센서 추가 또는 적용범위 축소 |
| E04 | 독립 제품·로트/실험 연구 단위 분리 | 계층 모델의 새 그룹 예측 | 외삽 차단 또는 별도 모델 |
| E05 | 같은 경계와 좌표의 ROM/HF/실측 3자 비교 | 축약 오차와 물리 오차의 별도 판정 | 축약 기저 또는 고정밀 모델 교체 |
| E06 | 시간 지연·누락·센서 편향·위치오차 시나리오 | 데이터 도착 시각 제한, 공학적 불확실성 | INSUFFICIENT_EVIDENCE |
| E07 | 가상 물질 경로 순서 교차 및 혼합 | 최소 누적량, 물질 경로 계승 | 단일 중심 모델 차단 |
| E08 | 평가 런별 F의 양의 오차 | 사전 U_diff와 비교 | 한 중요 런이라도 초과하면 FAIL |
| E09 | 별도 미생물 자료와 적용범위 점검 | 계수의 기질/균주/온도 의존, 열검증과 구분 | 생물학 결과 UNKNOWN |
| E10 | 외란 및 범위 밖 입력, 계산 오버런 | 보류·추적성·권한 분리 | 실제 운전 지시를 반환하지 않음 |
| E11 | 저장/복구 후 시간순서대로 이어 계산 | 누적 F, 물질 경로, 관측기 상태 및 버전 복원 | 결과 무효 |
| E12 | 모든 공학 시험이 통과한 가상 사례 | 공정 승인 상태와 독립 | 승인 자동 변경이면 시스템 테스트 실패 |

E01–E12는 이번 연구의 설계 제안이며 실행한 실적이 아니다. 공학 판정의 출발점은 FDA 의료기기 위험 기반 검증 절차와 식품의 권한 분리이다. https://www.fda.gov/media/154985/download ; https://www.law.cornell.edu/cfr/text/21/113.83 ; https://www.law.cornell.edu/cfr/text/21/113.89

## 8. 2021~2026 연구 변화의 요약과 구현 순서

| 시기 | 관찰한 변화 | 이 조사에서의 해석 |
|---|---|---|
| 2021 | 동적 열이력의 파라미터 식별 설계, 예측 안전 필터 | 좋은 적합이 모수 식별이나 실제 안전을 뜻하지 않는다. https://doi.org/10.1111/1750-3841.15770 ; https://doi.org/10.1016/j.automatica.2021.109597 |
| 2022 | 제약 다점 온도 센싱, ICH Q13 채택, 관심 출력 오차 중심 ROM | 상태·경로·관심 출력 중심의 공통 계약이 가능하다. https://doi.org/10.1038/s41598-022-16073-x ; https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; https://doi.org/10.1016/j.cma.2021.114206 |
| 2023 | 의료기기 모델 신뢰성 최종 지침 및 안전 필터의 가정 위반 연구 | 용도별 증거와 범위 위반 처리의 필요성. https://www.fda.gov/media/154985/download ; https://doi.org/10.1109/TAC.2022.3175628 |
| 2024 | 분포형 전지 관측기, 공간 정합된 MRI 온도계, conformal risk control, 식품 기질별 메타분석 | 잠재 내부 상태, 평가 분모, 신뢰 범위 및 모집단 변화를 함께 다룬다. https://doi.org/10.1016/j.jpowsour.2024.234701 ; https://doi.org/10.1186/s41747-024-00479-5 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://doi.org/10.1016/j.fm.2024.104515 |
| 2025 | 3D–1D 제약 디지털 트윈, 제품 다점 열침투, 시간가변 열계수, Listeria 계층모형 | 설비/제품/균주에 대한 검증 증거를 분리하고 공간 차이를 유지. https://doi.org/10.1016/j.ejpb.2025.114662 ; https://doi.org/10.1111/jfpe.70101 ; https://doi.org/10.1021/acsomega.5c07256 ; https://doi.org/10.1016/j.fm.2025.104731 |
| 2026 | 산업 열교환기의 적응형 ROM, 균주 변동 ML, 식품 열침투의 직접 모델 비교 및 POD 연구 | 계산 효율화와 조건별 변동을 다루는 연구는 진전. 실제 식품의 독립 최저 경로 검증 및 규제 승격은 별개의 증거가 필요. https://doi.org/10.3390/pr14101539 ; https://doi.org/10.1016/j.ijfoodmicro.2025.111446 ; https://doi.org/10.1016/j.jfoodeng.2025.112830 ; https://doi.org/10.1016/j.jfoodeng.2026.113118 |

[제안] 공통 물리 엔진에서 지금 추가할 것은 새로운 식품용 복잡한 CFD 구현 자체보다 공통 검증·관측·범위 관리 계약이다.

- P0: ModelContextOfUse, EvidenceRegistry, SensorObservation(계측/도착 시각/좌표), ExternalAuthorityReference를 정의. 시뮬레이터가 권한 상태를 쓰지 못하도록 시험.
- P1: 분포 열노드·경로 추적과 계산 적산을 기존 열교환 엔진 위에 구현. 독립 센서 입력 마스크와 저장/복구를 시험.
- P2: A4/A5의 공개 자료를 정확한 출처와 자료 유형으로 재구성. 독립 실험 자료가 확보되지 않았으면 재현·진단 수준까지만 판정.
- P3: 봉인 배치의 다점 독립 열이력, 모수 공분산, ROM/HF/실측 비교를 추가하고 과대평가 기각 및 근거 부족 상태를 구현.
- P4: 충분한 독립 배치가 있을 때만 통계 보정 및 유효범위 검증. 별도로 생물학적 반응 자료를 등록.
- P5: 실제 제품의 승인·공정 이탈 평가·출하는 관할 규정에 따른 외부 전문가 권한으로 유지. 본 연구는 그 단계를 자동화하지 않는다.

각 단계는 데이터가 없으면 진행 수준을 올리지 않는다. 식품에 실제로 필요한 재료·열계수·생물학 계수, 온도이력, 검증 기준을 산업별 어댑터가 소유한다. 관측기/통계 보정/모델 위험 평가 방식은 공통화한다.

## 9. 조사 한계와 not found 목록

- 총론 webgpt.md는 실제로 읽고 기존 출처 목록 및 절 제목을 추출했다. 정의와 법규를 유지하는 데 필요한 최소 중복은 의도적이며, 신규 근거와 설계 전이 중심으로 작성했다.
- FDA의 첫 번째 시드는 직접 열어 확인했다. 두 번째 IFT/FDA PDF는 원래 주소 및 대체 주소 모두 크기 제한(약 13.96 MB)으로 이번 호출에서 본문 열기 실패. FDA 공식 소개 페이지의 보고서 목록과 검색된 표지(2000년 개정본)로 발행 성격을 확인했다. 이 보고서에서 확인하지 못한 원문 표·개별 계수는 인용하지 않았다. 해당 PDF의 스크린샷 확인: not found/접근 실패. 총론에 이미 적힌 상세 내용이 이번에 재검증되었다고 주장하지 않는다.
- FDA 의료기기 지침, ICH Q13, 배터리 논문, conformal 논문의 PDF 원문과 관련 페이지의 스크린샷을 열어 확인했다. Nature 및 Springer의 동결건조와 MRI 논문 본문, CFIA 및 CFR 문서, FDA 안내 페이지도 직접 확인했다.
- Wiley, Elsevier, ACS, PMC, PubMed의 일부 직접 페이지는 403/자동접근 확인/캐시 오류로 열리지 않았다. Stowe 및 Alhusni의 원표와 연구 세부는 출판사/PMC 검색 색인에서 노출된 실제 본문·표를 읽어 사용하였다. 기타 접근 제한 논문은 초록 범위로 한정했다. 최근 문헌 검색은 체계적 문헌고찰의 전수 검색이 아니며, 2026년 연구의 상세 결과가 모두 확인된 것은 아니다.
- 모든 제품·균주에 적용되는 열침투/내열성 계수 범위: not found. 새 제품에 대한 독립 계수 측정 자료: not found. 최근 메타분석의 전체 수치별 D/z 사후분포 원표: not found. 실제 이동하는 최저 사멸 물질 경로를 전체 공간에서 직접 측정한 공개 데이터: not found. 동일 배치에 대한 설비 유틸리티–공간 제품온도–실제 생존수–권한자 평가까지 완비된 공개 원자료: not found.
- 2025/2026년 연구의 저차화 가속이나 적합 정확도를 TAKT의 실증 성과로 인용하지 않았다. TAKT의 현행 모델 독립 실행/정확도/시간 측정: not found/미실행. 디지타이즈 및 모델 훈련·실험, 코드 변경은 하지 않았다.
- 딥리서치는 사용하지 않았다. 미국 저산성 밀폐 식품 규정의 경계를 중심으로 삼았으며 타국 실제 승인 제도의 상세 비교는 범위 밖이다. 의료기기 및 제약 지침은 방법론 참고로만 사용하였다.

## 10. 최종 표 — 이웃 분야·최근 동향 관점이 우리 사례에서 바꾸는 것

| ID | 권고 및 변화 | 뒷받침하는 원문 URL |
|---|---|---|
| A-R01 | 외부 계측과 내부 냉점 사이에 분포형 상태 관측기를 추가하고 내부 센서는 독립 정답으로 보존 | https://doi.org/10.1016/j.jpowsour.2024.234701 ; https://doi.org/10.1016/j.est.2024.112754 |
| A-R02 | 설비–용기–제품의 계층 결합 및 프로브 교란·공간 정합 시험 | https://doi.org/10.1038/s41598-022-16073-x ; https://doi.org/10.1016/j.ejpb.2025.114662 ; https://doi.org/10.1186/s41747-024-00479-5 |
| A-R03 | 물질 경로 및 체류 이력을 단계 간 전달, 평균 체류시간으로 최소 경로 대체 금지 | https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf |
| A-R04 | 열이력의 F 적산과 대상 균주의 사멸 모델을 구분, D/z의 출처 및 유효범위 유지 | https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f ; https://www.fda.gov/food/chemical-contaminants-pesticides/safe-practices-food-processes |
| A-R05 | 온도 평균 오차 대신 최소 경로 출력 중심의 축약 오차, ROM/HF/실측의 분리 | https://doi.org/10.1016/j.cma.2021.114206 ; https://doi.org/10.1016/j.jfoodeng.2026.113118 |
| A-R06 | 시간·공간 변동 열계수 및 포장 형상 시험을 새 벤치마크로 사용 | https://doi.org/10.1021/acsomega.5c07256 ; https://doi.org/10.1111/jfpe.70101 ; https://doi.org/10.1016/j.jfoodeng.2025.112830 ; https://doi.org/10.3390/pr14101539 |
| A-R07 | 모수 식별 및 공동 불확실성, 기질/균주/연구 계층 분리 | https://doi.org/10.1111/1750-3841.15770 ; https://doi.org/10.1016/j.fm.2024.104515 ; https://doi.org/10.1016/j.fm.2025.104731 ; https://doi.org/10.1016/j.ijfoodmicro.2025.111446 |
| A-R08 | 생물학 자료의 개별 레코드 및 실측/적합 출처 추적 | https://combase.ars.usda.gov/ ; https://apps.ars.usda.gov/pmip/combase |
| A-R09 | 런 단위 일방향 예측 보정과 교환가능성 확인, 범위 밖이면 보류 | https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf |
| A-R10 | 경제성 평가 이전에 연구용 모델의 적용범위·증거를 검사, 실제 제어/조업 명령 차단 | https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1109/TAC.2022.3175628 ; https://www.law.cornell.edu/cfr/text/21/113.89 |
| A-R11 | COU별 신뢰성 증거, 독립 실측·일방향 F 오차 기각·근거 부족 상태 | https://www.fda.gov/media/154985/download ; https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies?wbdisable=true |
| A-R12 | 공학 시험 통과가 실제 예정공정, 변경, 이탈 및 출하 승인으로 전이되지 않게 함 | https://www.law.cornell.edu/cfr/text/21/113.83 ; https://www.law.cornell.edu/cfr/text/21/113.89 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35 |
