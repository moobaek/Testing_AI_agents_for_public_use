---
id: X039-webgpt-adjacent
question_id: X039
domain: common-engine
source: webgpt-adjacent
title: 수치 해의 격자·시간 수렴 검증
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #16 — 실측값에 우연히 맞춘 모델과 수치 오차가 통제된 모델을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X039 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X039 연구 보고서 — 수치 검증과 실측 타당성의 분리: 이웃 분야의 방법과 2021–2026년 동향

조사일: 2026-11-28. Deep Research 미사용. 일반 채팅에서 공개 원출처를 검색·열람했다. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X039/webgpt.md (master, 읽은 blob SHA 19776d3241974374d9d52b86cae2a82236d34c2d)의 장절과 출처 목록, 특히 실제 수렴 사례·검증 매트릭스·판정 계약을 확인했다. 기존 NASA/ASME/MOOSE/FMI 일반론과 기존 V01–V14 시험 목록은 재작성하지 않는다. 여기서는 그 일반론이 다른 분야에서 어떻게 구현되고 실패하는지, 그리고 최근 연구가 추가하는 증거를 조사한다. NASA 두 seed는 질문이 명시하므로 예외적으로 재인용한다.

**근거 표기:** [확립] 수학적 정의·가정하의 정리·공식 문서 내용; [사례] 특정 논문이 실제로 보고한 결과, 보편화 금지; [권장] 문헌의 조건부 방법; [연구 중] 이론·실험 범위가 제한된 방법; [제안] 우리 엔진을 위한 새 판정/시험 설계. **not found**는 이번 조사에서 해당 수치·원자료·근거를 확인하지 못했음을 뜻하며 존재하지 않는다는 뜻은 아니다. 내부 자체 감사(65/100, 실측 피드백 4/10, 독립 실험 정확도 인정 없음)는 사용자 제공 현황으로서 논문 검증 결과가 아니다. 기존 제품의 코드, FMU 실행 로그, 실험 데이터는 이번 조사에서 실행·감사하지 않았다.

## 0. 요약: 일반 조사에 추가할 다섯 가지 관점

| 이웃 분야에서 확인한 문제 | 공통 엔진에 주는 새 요구 | 근거 |
|---|---|---|
| 의료기기는 코드 정확도, 보정 적합도, 실험, 실제 사용 목적의 계산 정확도를 다른 증거로 취급 | solver 전역 배지 대신 사용 목적·기하·옵션·QoI별 증거 패스포트 | FDA 2023, https://www.fda.gov/media/154985/download |
| 기후 모델에서 수치 오차를 줄이면 기존 관측 적합도가 오히려 악화될 수 있음 | 정련 중 계수 재보정 금지; 정련 전후 실측 RMSE 역전도 기록 | Wan et al. 2021, https://doi.org/10.5194/gmd-14-1921-2021 |
| 지구물리·최적제어에서 혼합 변수와 경계 때문에 차수가 다르게 나타남 | Jacobian·경계·플럭스·제어값을 분리하고 반이산 정확해 추가 | Walker et al. 2023, https://doi.org/10.1093/gji/ggad370 ; Lang & Schmitt 2023, https://doi.org/10.1007/s10957-022-02154-4 |
| 역문제에서 이산화 오차가 물성 추정치를 편향시키고 과신을 유발 | 계수 추정의 격자 민감도를 별도 진단; 수치 오차를 관측 잡음과 혼동하지 않음 | Poot et al. 2026, https://doi.org/10.1137/25M1765481 |
| 블랙박스 연성·OR·SciML은 해상도, 계산 비용, 샘플링 오차를 분리하려 함 | 고정밀 검증된 기준 → 비용 절감용 추정기 → 독립 최종 후보 재검증 | Kyllingstad et al. 2025, https://doi.org/10.1016/j.simpat.2025.103209 ; Van Barel & Vandewalle 2021, https://doi.org/10.1137/20M1347164 ; Bartolucci et al. 2023, https://papers.neurips.cc/paper_files/paper/2023/hash/dc35c593e61f6df62db541b976d09dcf-Abstract-Conference.html |

가장 큰 변화는 **실측에 잘 맞는 모델을 출발점으로 수치 정확도를 추정하지 않고, 수학적으로 검증된 모델을 출발점으로 실측 오차의 의미를 해석한다**는 것이다. 특히 기존 모델이 보정되어 있다면 더 작은 시간 간격에서 적합도가 나빠지는 현상을 코드 결함으로 자동 분류하지 않는다. 먼저 동결한 방정식의 수렴을 확인한다. 반대로 관측 적합도가 좋아져도 차수 검증 실패는 그대로 실패다. (근거: FDA, https://www.fda.gov/media/154985/download ; Wan et al., https://gmd.copernicus.org/articles/14/1921/2021/.)

## 1. 의료기기 규제과학: 정확도는 모델에 붙는 영구 등급이 아니라 사용 목적에 대한 증거다

### 1.1 2023년 FDA 최종 가이던스

미국 FDA CDRH, *Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions*, 2023년 11월, 최종 가이던스. 표 2(인쇄 p.21), 코드 검증 설명(p.22), Appendix 1을 중심으로 확인했다. 공식 페이지 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; 원문 https://www.fda.gov/media/154985/download . 비구속적 권고이며 물리·기전 기반 의료기기 모델에 관한 문서다. 공장에 그대로 적용되는 법규가 아니다.

[확립: 문서 내용] FDA는 질문(question of interest), 사용 맥락(context of use, COU), 모델이 결정에 미치는 영향과 결정 실패의 결과를 고려하여 신뢰성 목표를 정한다. 코드 검증에서는 실측이 아니라 해석해/MMS 및 기대 수렴율을 예로 든다. 동일 보정 자료에 대한 적합도는 별도 증거로 분류한다. 계산 검증은 검증 실험 조건뿐 아니라 실제 COU 계산에서도 필요할 수 있다. 출처: 위 가이던스 표 2와 §VI, Appendix 1.

[제안] 공장으로 옮긴 증거 연결 구조:

| 증거 성격 | 공통 엔진에 등록할 사례 | 그 증거만으로 인정하지 않을 것 |
|---|---|---|
| 코드 검증 | 특정 열전도 경계·적분기·재료 계면의 수학 시험 | 실제 제품의 열전달 성능 |
| 보정 적합도 | 석고 흡습 데이터에 맞춘 확산·흡착 계수 | 별도 조건의 예측 정확도 |
| 단품 실험 | 별도 접촉 열저항·펌프다운 실험 | 복합 장치의 전체 예측 |
| 복합 장치 실험 | 유동·건조·반응을 함께 갖춘 독립 실험 | 다른 위상·재료·공급 영역 |
| 실제 사용 계산 검증 | 특정 CAD 및 건조 종료 시점의 수치 오차 | 실제 합격률 |
| 모델 plausibility | 구성식 가정과 계수 출처·단위·유효 범위 | 오차 수치가 작다는 주장 |

각 항목은 FDA 분류를 공장에 대응시킨 설계 제안이다. 출처: https://www.fda.gov/media/154985/download . FDA가 공장용 합격 임계값이나 등급을 정했다는 의미는 아니다.

예를 들어 화면에서 공정 경향을 보여주는 모델과 온도 과상승을 방지하기 위해 실제 장비 설정을 추천하는 모델은 요구 증거가 달라야 한다. 동일 solver hash라도 전자는 계산 수렴 및 제한 표시를 통해 교육용으로 쓸 수 있지만 후자는 해당 조건의 수치·모델·측정 불확실성과 제약 여유를 검토하는 별도 결정 계약이 필요하다. 이는 사용 목적 및 모델 영향에 비례한 신뢰성 요구를 이전하는 제안이며 현재 승인된 사실은 아니다. 정량 위험 한도와 공장용 허용오차 [K], [Pa], [kg]는 **not found**. 근거: https://www.fda.gov/media/154985/download .

### 1.2 FDA의 공개 심장 전기생리 시험 세트(2023)

FDA CDRH OSEL, *Verification Test Problems for Cardiac Electrophysiology Modeling Software*, 2023-05-04, Regulatory Science Tool RST24CV03.01. https://cdrh-rst.fda.gov/verification-test-problems-cardiac-electrophysiology-modeling-software .

[사례] 1D/2D/3D monodomain, bidomain, bidomain-with-bath에 각각 시험을 제공하여 총 9개다. 시험마다 기하, 전도 특성, 세포 동역학, 초기·경계조건, 자극 전류(0), 해석해를 함께 준다. FDA 페이지는 Pathmanathan & Gray(2014, International Journal for Numerical Methods in Biomedical Engineering)의 Chaste 적용에서 해당 선형 유한요소의 기대율과 일치했다고 보고한다. 단, FDA 페이지 자체의 개별 회귀 기울기 및 원시 로그는 **not found**. 또한 2D/3D bath 일부 시험은 실질적으로 1D이므로 모든 3D 구현을 검증하지 못하며, 필요한 내부 항을 바꿀 수 없는 완전 블랙박스에도 그대로 적용하지 못한다. 근거: 같은 FDA 도구의 Testing, Limitations 절.

[제안] 우리 공개 검증 카탈로그도 시험 명세·계수·기하·경계·정확해·관측 위치·기대 차수·실행 방법을 한 묶음으로 배포한다. 블라인드 채널의 일정 단면 해를 임의 3D 표면 반응 검증으로 승격하지 않는 직접적인 선례다. 외부 FMU가 시험 forcing을 받을 수 없으면 제조해를 억지로 통과시킨 것으로 기록하지 않고, 공급자 증거 범위와 자체 블랙박스 기준해 비교를 구분한다. 심장 조직 전도도 등 해당 분야의 물성 수치는 공정 물성으로 이전하지 않는다.

## 2. 기후 모델: 고해상도가 실측 RMSE를 악화시킨 실제 반례

### 2.1 2021년 EAMv1의 시간축 귀속 실험

Hui Wan, Shixuan Zhang, Philip J. Rasch, Vincent E. Larson, Xubin Zeng, Huiping Yan (2021), *Quantifying and attributing time step sensitivities in present-day climate simulations conducted with EAMv1*, Geoscientific Model Development 14, 1921–1948. 원문 §3–4, 특히 Fig. 6–10 및 실험 설명: https://gmd.copernicus.org/articles/14/1921/2021/ ; DOI https://doi.org/10.5194/gmd-14-1921-2021 .

[사례] EAMv1의 약 1도 수평 해상도는 고정하고 주요 시간 간격을 1/6로 변경했다. 기본 결합 간격 30 min, 구름 미세·거시물리 서브스텝 5 min인 경우 30→5 min 및 5→5/6 min 등의 변경을 적용했다. 서브스텝만 줄이는 군, 다른 시간 간격만 줄이는 군을 분리한 것이 핵심이다. 10년 평균의 변화가 다음과 같이 보고되었다.

| 보고 지표 | 시간 간격 감소 후 변화(해당 모델의 결과) |
|---|---|
| 하부 대류권 및 일부 상층 온도 | 최대 약 0.5 K의 변화 |
| 상대습도 | 1–10% 감소로 보고 |
| 상부 대류권 구름 분율 | 10–20% 감소로 보고 |
| 아열대 구름 덮임·구름 복사 효과 | 공간 분포에서 20–50% 감소로 보고 |

출처: https://gmd.copernicus.org/articles/14/1921/2021/ (초록, §4.1). 논문 표기상의 %를 그대로 사용했으며 %p로 재해석하지 않았다. 이는 장기 평균 시간 간격 민감도이며 정확해에 대한 GCI 또는 확정된 관측 차수가 아니다. 저자는 일관·수렴적 시간 적분을 전제로, 기존 보정에서 수치 오차와 다른 오차가 보상되었던 가능성을 설명했다. 시간 간격 감소 후 기존 관측과의 일치가 악화되었고, 기존 수준의 기후 적합도를 회복하려면 재보정이 필요하다고 논의한다.

선행 연구 Hui Wan et al. (2020), *Improving Time Step Convergence in an Atmosphere Model With Simplified Physics: The Impacts of Closure Assumption and Process Coupling*, Journal of Advances in Modeling Earth Systems 12, https://doi.org/10.1029/2019MS001982 는 단순화 모델의 closure와 결합 방식 수정으로 짧은 수렴 시험의 개선을 연구했다. 2020년 연구는 기간 밖의 배경으로만 포함한다. 실제 CAM5에서 1800→1 s 물리 결합 시간 감소 시 온도 RMSE 기준 시간 차수 약 0.4(기대 1)라는 선행 관측은 Wan et al.의 이전 2015년 연구, *Short-term time step convergence in a climate model*, Journal of Advances in Modeling Earth Systems, https://pmc.ncbi.nlm.nih.gov/articles/PMC5016774/ 에 있다. 이 수치를 2021 EAMv1의 차수라고 오인하면 안 된다.

### 2.2 공장 적용: 단독 모듈 수렴과 전체 연성 수렴은 다르다

[제안] 열·유동·수분·반응 모듈의 내부 적분기를 바꾸지 않고 결합 주기만 줄이는 군, 특정 모듈 내부 스텝만 줄이는 군, 모두 줄이는 군을 실행한다. 서로 양립할 수 없는 독립 스텝 조건은 기록하고 비동기 결합 실험을 별도로 정의한다.

공간/시간 2축의 상호작용을 최소 비용으로 진단할 수 있도록 2×2 교차 대비를 정의한다(직접 유도):

$$
I_{ht}=Q(h,\Delta t)-Q(h/2,\Delta t)-Q(h,\Delta t/2)+Q(h/2,\Delta t/2).
$$

$Q$는 같은 물리 조건에서 얻은 관심 출력(QoI), 예를 들어 잔류 수분 [kg], 최고 온도 [K] 또는 압력 손실 [Pa]. $I_{ht}$의 단위도 같다. $Q=Q_*+C_h h^p+C_t\Delta t^q$인 가법 선도항에서는 이 대비가 0이다. $C_{ht}h^p\Delta t^q$가 있으면 그 기여는 $C_{ht}h^p\Delta t^q(1-2^{-p})(1-2^{-q})$가 된다. 작은 대비가 각각의 절대 오차가 작음을 뜻하지는 않는다. $h$ 대신 FMI 교환 간격 $H$ [s]를 넣어 동일한 진단을 사용할 수 있다.

이 식은 NASA의 독립 좌표 정련 및 Wan et al.의 성분별 시간축 실험 전략에서 도출한 프로젝트 진단이며 그 논문이 이 식을 공장 규격으로 정한 것은 아니다. 출처: https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://gmd.copernicus.org/articles/14/1921/2021/ .

[적용 한계] 어떤 경험 구성식이 애초에 특정 timestep 동안 평균화된 전이율이라면 $\Delta t\to0$으로 동일한 수학 문제를 푸는 것인지부터 확인한다. 예: 매 단계 잔량의 일정 비율 $f$를 제거하는 구현은 연속 1차 계수 $k$ [s⁻¹]가 아니라 $f$를 고정한 채 간격만 바꾸면 유효 계수 $k_{\rm eff}=-\ln(1-f)/\Delta t$ [s⁻¹]가 변한다. $0\le f<1$, 일정 비율 감쇠에서의 대수적 결과다. 연속 의도를 $k$로 명시한다면 스텝별 정확 전이율 $f(\Delta t)=1-e^{-k\Delta t}$를 사용한다. 모든 비선형 공정에 적용 가능한 공식은 아니다. 가정 및 구성식과 수치 알고리즘을 구별해야 하는 근거: https://doi.org/10.1029/2019MS001982 .

## 3. 최적제어·수치해석: 경계와 미분 출력은 본체 상태와 같은 차수라는 보장이 없다

### 3.1 2023년 정확한 반이산 해: 공간 오차가 시간 검증을 덮는 문제의 해법

Jens Lang, Bernhard A. Schmitt (2023), *Exact Discrete Solutions of Boundary Control Problems for the 1D Heat Equation*, Journal of Optimization Theory and Applications 196, 1106–1118. 공개 전문 §2, §3 및 Figs. 1–2: https://link.springer.com/article/10.1007/s10957-022-02154-4 ; DOI https://doi.org/10.1007/s10957-022-02154-4 .

[확립: 이 논문의 구성] 정규화된 1D 열 방정식과 Neumann/Robin 경계를 사용한다. 공간 유한차분으로 만들어진 ODE의 정확한 해를 행렬 고유값·고유벡터로 구하고, 연속 PDE의 공간 절단 오차가 없는 시간 적분 기준을 제공한다. 논문의 목적에는 상태뿐 아니라 수반 변수·제어의 정확해가 포함된다.

$$
Y_t=Y_{xx},\quad Y_x(0,t)=0,\quad \beta_0Y(1,t)+\beta_1Y_x(1,t)=u(t).
$$

논문의 정규화된 영역은 $x\in[0,1]$, $\beta_0,\beta_1\ge0$, 동시에 0은 아님. 셀 중심 $x_j=(j-\tfrac12)h$, $h=1/m$. 내부에서 $\dot y_j=(y_{j-1}-2y_j+y_{j+1})/h^2$. 경계 행의 계수는
$$
\theta_b=\frac{2\beta_1+3\beta_0h}{2\beta_1+\beta_0h},\qquad
\gamma_b=\frac{2}{(2\beta_1+\beta_0h)h}.
$$
따라서 $\dot y_1=(-y_1+y_2)/h^2$, $\dot y_m=(y_{m-1}-\theta_b y_m)/h^2+\gamma_b u(t)$. 정규화된 방정식에서 상수들은 무차원으로 해석한다. SI 단위로 복원한 실제 열확산계수 [m²/s]와 경계의 물성은 따로 지정해야 한다. 출처: 같은 논문 Eqs. 1–12.

[사례] §3은 공간점 250, 500개, 시간 스텝 수 $N=2^k$, $k=4,\dots,11$을 시험했다. 정준 4차 one-step Runge–Kutta의 시간변화 Dirichlet 경계 차수 저하를 관측했다. 완전 결합된 최적제어의 제어 근사에서는 1차로 저하된 반면 시험한 two-step Peer 방법은 2차였다. 주어진 제어값에서 상태·수반 계산의 Peer 방법은 이론적 4차에 상당히 가까웠다. Fig.1–2의 개별 원시 오차 수치는 논문에서 요청 시 제공한다고 표기되어 있으며 이번 조사에서 **not found**. 출처: https://link.springer.com/article/10.1007/s10957-022-02154-4 .

**이전할 것:** 기존 V04 확산 시험에 반이산 정확해를 추가한다. 시간 축에서 공간 격자 오차의 plateau를 보고 시간 적분이 실패했다고 판정하지 않도록 정확한 이산 공간 연산자의 해와 비교한다. 그런 다음 별도 공간 시험에서 연속해와 비교한다. 설정값 탐색에서는 상태가 수렴해도 수반 기울기 및 제어값이 수렴하지 않을 수 있으므로 이를 별도로 평가한다. 이 논문은 특정 선형 1D 방정식의 결과이므로 비선형 건조·흡착 또는 모든 BDF에 같은 차수를 요구하지 않는다.

### 3.2 2025년 weak stage order(WSO): 높은 명목 차수의 경계 실패와 수정

Abhijit Biswas, David I. Ketcheson, Steven Roberts, Benjamin Seibold, David Shirokoff (2025), *Explicit Runge–Kutta Methods that Alleviate Order Reduction*, SIAM Journal on Numerical Analysis 63(4), 1398–1426. 정식 출판 https://doi.org/10.1137/23M1606812 ; 공개 저자본 https://arxiv.org/html/2310.02817v2 ; 논문 재현 코드 https://github.com/abhibsws/High_WSO_ERK_Methods .

[사례] 저자본 §5.2–5.4의 시간변화 경계 시험에서 기존 명목 3·4·5차 RK는 선형 수송 문제의 상태 $u$에서 2차, 공간 미분 $u_x$에서 1차로 떨어졌다. 높은 WSO 방법들은 해당 선형 시험에서 상태의 원래 차수를 회복했다. 다만 WSO가 $q=p-1$인 경우 미분량은 한 차수 낮았다. 비선형 Burgers 시험에서는 기존 방법이 상태 2차·미분 1차, 높은 WSO 방법이 상태 3차 이상·미분 2차로 관측되었다. 선형에서의 이론적 보장이 비선형에 그대로 성립하지 않음을 저자가 명시했다. 같은 논문 Fig.1–2, §5 및 결론 참조.

재현에 적합한 공개 Burgers 시험(논문 Eq.29, 무차원):
$$
u_t+uu_x=0,\quad
u(x,0)=1+x,\quad u(0,t)=\frac1{1+t},
\quad u_{\rm exact}(x,t)=\frac{1+x}{1+t}.
$$
$x\in[0,1], t\in[0,0.8]$. $u_x=1/(1+t)$도 정확히 주어진다. 저자들은 CFL 0.9를 사용했다. 이 경우 정확해가 공간에 대해 선형이어서 시험의 1차 upwind 공간 차분 오차가 사라진다. 근거: https://arxiv.org/html/2310.02817v2 . 우리 단일 열·수분 모델과 동일한 방정식은 아니며 시간 경계 처리를 검증하는 방법으로만 전이한다.

[제안] 표면 열플럭스 $q''=-k\nabla T\cdot n$ [W/m²], 농도 확산 플럭스 $j''=-D\nabla c\cdot n$ [mol/(m²·s)]를 상태와 별도 QoI로 등록한다. $k$ [W/(m·K)], $D$ [m²/s], $c$ [mol/m³], $n$ 외향 단위 법선. 이 식은 각 등방성 선형 확산 구성식이 맞는 시험에 한한다. 경계에서 $T$ 자체의 오차가 작다고 플럭스 오차까지 작다고 판정하지 않는다. WSO 구현을 당장 자체 엔진에 추가하라는 뜻은 아니다. 먼저 실제 사용하는 적분기·경계에 이러한 현상이 존재하는지 검사한다. 실제 엔진에서 WSO의 효과·관측 차수는 **not found**.

### 3.3 불연속·계면에서 고차가 불가능하다는 주장도 지나치다

James Gabbard, Wim M. van Rees (2024), *A high-order finite difference method for moving immersed domain boundaries and material interfaces*, Journal of Computational Physics 507, 112979, https://doi.org/10.1016/j.jcp.2024.112979 ; MIT 저자 최종본 메타데이터/초록 https://dspace.mit.edu/entities/publication/544dd0e8-818f-4bce-8101-ef29c8812495 . [사례] 특수 계면 재구성으로 2D/3D 이동 경계 수송-확산의 확산 항 최대 6차, 수송 항 최대 3차 공간 정확도를 보고한다. 이는 설계한 특수 스킴의 수렴 성능이며 모든 전체 연성 문제에서 6차라는 뜻은 아니다. 상세 실험별 회귀값은 이번 보고서에서 확보하지 못했다: **not found**.

[제안] 서로 다른 물성의 접촉부, 증발 전선, 비매끄러운 CAD 모서리를 하나의 전역 보간으로 처리하지 않는 방법은 검토할 가치가 있다. 다만 현재 compact 모델에 고차 immersed method를 무조건 추가하는 것은 과잉이다. 계면이 없는 집중정수에는 해당 공간 스킴 자체가 N/A다. 우선 실제 공간 solver에서 계면 법칙·국소 노름·플럭스 검증을 수행한다. 근거: 위 연구와 https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html .

## 4. 지구물리: 제조해를 잔차와 Jacobian 검사로 분해하고 전체 실행 경로도 검증한다

Robert L. Walker, Matthew G. Knepley, Brad T. Aagaard, Charles A. Williams (2023), *Multiphysics modelling in PyLith: poroelasticity*, Geophysical Journal International 235(3), 2442–2475, https://doi.org/10.1093/gji/ggad370 ; 전문 https://academic.oup.com/gji/article/235/3/2442/7283140 . PyLith 4.2.0 개발자 문서, MMS 절 https://pylith.readthedocs.io/en/v4.2.0/developer/testing/mmstests.html .

[사례] §4는 다공질 매질의 연성 방정식을 제조해 및 전체 실행 벤치마크로 검증한다. 해의 유한요소 표현 가능성, 정확해 대입 잔차, Jacobian의 Taylor 검사, 수치 차분과 구현 Jacobian 비교를 별도 점검한다. 전체 시험은 Terzaghi 1D(2D 계산 영역), Mandel 2D 및 Cryer 3D 기준해를 포함한다. Terzaghi 시험에서 변위의 관측 공간 차수 2, 압력은 1이며 각각 선택한 혼합 요소의 기대율에 부합한다. 초기 충격성 하중은 첫 스텝에서 번짐을 일으켜 시간 오차를 크게 만든다. 출처: 논문 §4.1–4.2.1, Fig.7.

[제안] 자동 조립기의 함수 잔차를 $R(z)$, 해 벡터 $z$의 스케일된 섭동을 $v$라 하면
$$
B(\epsilon)=\|R(z+\epsilon v)-R(z)-\epsilon J(z)v\|,\qquad
J_{ij}=\frac{\partial R_i}{\partial z_j}.
$$
$R$가 충분히 매끄럽고 Jacobian이 올바르면 $B=O(\epsilon^2)$이다. 독립 차분 확인:
$$
J(z)v\approx\frac{R(z+\epsilon v)-R(z-\epsilon v)}{2\epsilon}.
$$
$\epsilon$은 무차원 섭동 크기, $v$는 $z$와 같은 물리 단위를 가진 방향 또는 사전에 무차원화된 방향. $B$의 단위는 잔차의 노름 정의에 따른다. 이질 단위를 섞을 때는 각 성분을 양의 기준 스케일로 나눈다. 유한정밀도 및 비매끄러운 분기 근처에서는 이차 Taylor 전개가 성립하지 않을 수 있으므로 섭동 구간을 사전 정의하고 바닥 도달 여부를 기록한다. PyLith 문서의 Taylor 테스트와 독립 차분 검사를 우리 잔차 함수에 맞추어 표현한 것이다. 근거: https://pylith.readthedocs.io/en/v4.2.0/developer/testing/mmstests.html .

이것은 공간 격자의 2차 수렴과 다른 검증이다. 예를 들어 열-수분 네트워크에서 잠열 도함수가 누락되거나 반응열의 부호가 잘못된 경우 Newton 반복이 느려질 수 있다. Jacobian 검사는 구현된 잔차의 미분 일치성을 검사할 뿐 잔차 자체의 물리적 부호가 옳음을 단독으로 증명하지는 못한다. 따라서 연속 명세에서 별도로 생성한 제조해 잔차 검사와 전체 경로 테스트도 유지한다. 프로젝트 제안의 근거: 위 PyLith 연구와 문서.

## 5. 통계·역문제: 실측과의 적합으로는 수치 오차를 보정 계수와 구분할 수 없다

### 5.1 수치 오차가 물리 계수로 흡수되는 방향

[확립: 선형화에 의한 직접 유도] 관측 벡터 $d$, 연속 모델 예측 $g(\theta)$, 이산 예측 $g_h(\theta)=g(\theta)+b_h(\theta)$, 계수 $\theta$를 정의한다. $b_h$는 수치 편향이며 각 성분은 대응 관측과 같은 단위다. 국소적으로 $d=g(\theta_*)+\varepsilon$라 가정하고, 가중 최소제곱으로 $\hat\theta_h$를 추정한다. $J=\partial g/\partial\theta$가 전열 계수 등 각 성분에 대한 민감도이고 $W$는 양의 정부호 가중 행렬일 때,
$$
\delta\theta_h=\hat\theta_h-\theta_*
\ \approx\ (J^\top WJ)^{-1}J^\top W(\varepsilon-b_h(\theta_*)).
$$
$J$가 전열 [K/(W/K)] 등 각 파라미터 단위에 맞는 미분을 가지며 $W$는 통상 역관측 공분산, 따라서 식의 결과는 각 계수와 같은 단위다. 국소 선형화, 충분한 식별성, 작은 편향·잡음, $J^\top WJ$ 가역 가정에 한한다. 정칙화·제약·비선형성이 크면 식을 수정해야 한다. 수치 편향이 민감도 공간과 정렬되고 잡음이 작다면 보정이 그 편향을 흡수할 수 있다. 문헌의 관련 사례: Poot et al. (2026), https://doi.org/10.1137/25M1765481 ; 공개 저자본 https://arxiv.org/html/2506.02815v1 .

**합성 예제(독자 유도, 실측 아님)**: $\dot y=-ky$, $y(0)=1$, 진짜 $k=1$ s⁻¹, 정확한 종단 관측 $d=e^{-1}$ at $t_f=1$ s. Euler $N=1/\Delta t$ 스텝에서 매 격자마다 계수를 맞추면
$$
(1-k_h\Delta t)^N=e^{-1},\qquad
k_h=\frac{1-e^{-\Delta t}}{\Delta t}.
$$
시간 간격은 초이며 지수의 $\Delta t$는 $k_*\Delta t$의 축약이다. 일반식은 $(1-e^{-k_*\Delta t})/\Delta t$. $k_h=k_*-\tfrac12 k_*^2\Delta t+O(\Delta t^2)$. 각 행의 종단 적합 오차는 대수적으로 0인데도 계수는 해상도에 따라 다르다. 다음 값은 이 보고서 작성 시 해당 닫힌 식을 계산한 결과이며 우리 엔진 실행이 아니다.

| $\Delta t$ [s] | 보정된 $k_h$ [s⁻¹] | 참계수와의 절대 차이 [s⁻¹] |
|---:|---:|---:|
| 0.5 | 0.78693868 | 0.21306132 |
| 0.25 | 0.88479687 | 0.11520313 |
| 0.125 | 0.94002478 | 0.05997522 |
| 0.0625 | 0.96939099 | 0.03060901 |
| 0.03125 | 0.98453650 | 0.01546350 |

이 실험을 수렴 시험이라 부르면 안 된다. 별도 식별성 진단으로는 가치가 있으나 수치 검증의 계수는 고정해야 한다. 반복해서 보정한 $k_h$의 수렴은 파라미터 추정의 해상도 민감도이지 고정된 방정식 코드의 관측 차수가 아니다. 관련 방법론 근거: https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://doi.org/10.5194/gmd-14-1921-2021 ; https://doi.org/10.1137/25M1765481 .

### 5.2 2024–2026년 확률적 수치해석의 실제 진전과 한계

Anne Poot, Pierre Kerfriden, Iuri Rocha, Frans van der Meer (2024), *A Bayesian approach to modeling finite element discretization error*, Statistics and Computing 34, 167, https://doi.org/10.1007/s11222-024-10463-z ; 공개 전문 https://link.springer.com/article/10.1007/s11222-024-10463-z .

[연구 중] 선형 타원형 PDE에서 미세 격자의 해에 prior를 두고 거친 격자 정보를 조건화한다. 서로 다른 prior covariance를 비교하며, 후방 공분산이 하중에 따른 실제 오차를 자동으로 나타내지 않는 문제를 분석한다. 고유값 재스케일링을 제안한다. 따라서 단순히 Bayesian 솔버를 사용하거나 오차 막대를 그리는 것만으로 수치 불확실성을 얻었다고 할 수 없다.

Daniel Sanz-Alonso, Nathan Waniorek (2024), *Analysis of a Computational Framework for Bayesian Inverse Problems: Ensemble Kalman Updates and MAP Estimators under Mesh Refinement*, SIAM/ASA Journal on Uncertainty Quantification 12(1), 30–68, https://doi.org/10.1137/23M1567035 . [확립: 논문의 범위] 선형-Gaussian 역문제에서 posterior 근사 오차를 이론적으로 다루고, 비선형 역문제의 ensemble Kalman/MAP 계산에 해당 프레임워크를 적용한다. 모든 공정 비선형 DAE에 대한 posterior 수렴률을 이 논문에서 직접 가져올 수 없다. 공개 초록·서지 확인 범위만 이용했으며 세부 상수의 전문 확인은 **not found**.

Anne Poot, Iuri Rocha, Pierre Kerfriden, Frans van der Meer (2026), *The Bayesian Finite Element Method in Inverse Problems: A Critical Comparison between Probabilistic Models for Discretization Error*, SIAM/ASA Journal on Uncertainty Quantification 14(2), 287–312, 2026-04-01 online. 정식 출판 https://doi.org/10.1137/25M1765481 ; 기관 서지 https://resolver.tudelft.nl/uuid:ecbd20f0-6202-40f0-be91-051b185b63d4 ; 2025년 저자본 전문 https://arxiv.org/html/2506.02815v1 ; 재현 코드 링크 https://gitlab.tudelft.nl/apoot1/probfem .

[사례] 두 합성 역문제(1D pullout 재료 추정 및 2D 3점 굽힘의 결함 위치 추정)에서 FEM 오차를 고려하지 않을 경우 파라미터 추정 편향과 과신이 발생했다. BFEM, random-mesh FEM, statistical FEM을 비교했고, 이 두 사례에서 BFEM이 일관된 개선을 보였다. statistical FEM에서 데이터에 의해 오차를 추정하는 방식은 충분한 자료를 필요로 했다. 실험이 합성 문제이므로 우리 실제 센서 데이터에서 같은 개선율이 보장되지는 않는다. 논문 원시 수치 전체 및 제조 공정에 대한 확률적 coverage 수치: **not found**.

### 5.3 엔진의 측정 모델 및 수치 오차 장부

[제안] 관측 공간에서 다음 부호를 명시한 모델을 사용한다.
$$
d=g_h(\theta)+\delta_{\rm num,h}(\theta)+\delta_{\rm model}(\theta)+\epsilon_{\rm obs},
\qquad
\delta_{\rm num,h}=g(\theta)-g_h(\theta).
$$
독립 Gaussian 근사를 별도로 정당화할 수 있을 때에만
$$
d\mid\theta\sim\mathcal N\left(g_h(\theta)+\mu_{\rm num,h}+\mu_{\rm model},
\Sigma_{\rm obs}+\Sigma_{\rm num,h}+\Sigma_{\rm model}\right).
$$
$\mu$는 대응 출력 단위, $\Sigma_{ij}$는 출력 단위 곱. 상관이 있으면 교차 공분산 항이 필요하다. 이 식은 설명용 확률 모형이지 GCI를 표준편차로 바꾸는 공식이 아니다. 관측 오차, 수치 편향, 모델 불일치를 식별할 충분한 정보가 없으면 각 공분산을 임의로 맞추지 않는다. 관련 근거: https://doi.org/10.1007/s11222-024-10463-z ; https://doi.org/10.1137/25M1765481 .

현재 내부 현황의 온도 1,202점과 석고 37점에 대해서는 센서 오차 공분산, 독립 반복 수, 데이터 원자료 및 모델 오차 prior가 이번 조사에서 **not found**. 따라서 우선 deterministic 수렴표와 측정/보정 분리를 도입하고, 확률적 오차 모형은 실제 별도 검증된 자료를 확보한 후 연구한다. 파라미터의 실제 물성 범위·사전분포·결과 coverage를 임의로 제시하지 않는다.

## 6. 해양·산업 시스템의 공동 시뮬레이션: 외부 solver가 블랙박스일 때

Lars T. Kyllingstad, Severin Sadjina, Stian Skjong (2025), *Error estimation and step size control with minimal subsystem interfaces*, Simulation Modelling Practice and Theory 145, 103209. https://doi.org/10.1016/j.simpat.2025.103209 ; 저자 공개본 https://arxiv.org/html/2406.17353 ; 기관 서지 https://www.sintef.no/en/publications/publication/10277881/ .

[권장] 이 논문은 rollback·내부 미분량·내부 상태를 제공하지 않는 subsystem에서도 가능한 연성 오차 추정법(NEPCE local input error, explicit predictor/corrector, ECCO)을 함께 비교하고 시간 스텝 제어 구현을 논의한다. 새로운 정리가 모든 블랙박스를 인증하는 것이 아니라 기존 추정법의 제약과 함정을 정리한 연구다. §2.5에서 큰 스텝에서 추정기가 오히려 오차를 작게 평가할 수 있고, 단위·크기가 다른 출력의 집계가 특정 신호를 덮으며, 국소 오차의 원인이 다른 연결부에 있을 수 있음을 지적한다. 근거: https://arxiv.org/html/2406.17353 .

기존 일반 보고서의 에너지 잔차에 더해 다음을 채택한다.

- [제안] 각 입력/출력 신호 $y_i$의 국소 추정 오차 $\hat e_i$를 사전 정의한 절대 허용오차 $A_i$ (신호와 동일 단위) 및 무차원 상대 허용오차 $R_i$로 정규화한다.
$$
z_i=\frac{|\hat e_i|}{A_i+R_i\max(|y_i|,s_i)},\qquad
\eta_{\rm RMS}=\sqrt{\frac1n\sum_{i=1}^n z_i^2},\quad
\eta_{\max}=\max_i z_i .
$$
여기서 $s_i\ge0$는 같은 단위의 고정 참조 스케일이며 분모 양수, $n$은 포함 신호 수이다. 논문 Eq.10–11의 스케일링 개념을 안정적인 분모와 최대 오류 게이트로 확장한 자체 제안이다. 예컨대 [Pa] 숫자 크기가 큰 압력 때문에 [kg/s] 유량의 허용 위반이 평균에 가려지지 않게 한다. $\eta_{\max}\le1$은 설정된 허용 기준 내라는 뜻이지 실제 전역 오차 상계라는 뜻이 아니다.
- [제안] 결합 $H$를 고정한 독립 캠페인에서 실제 기준해 오차와 추정기를 먼저 비교한다. 추정 오차가 작아질 때 실제 오차가 증가하는 구간이 발견되면 자동 적응 스텝의 적용 범위에서 제외한다.
- rollback 가능 여부, 직접 feedthrough, 이벤트 시각, 포트 변수·단위, solver 내부 tolerance의 가시성, 입력 외삽 차수 등 기능을 따로 기록한다. 가능하면 동일 $H$의 full-step과 two-half-step 비교; 불가능하면 저장 가능한 독립 초기 상태에서 전체 재실행한다. 이 또한 해 검증이지 code verification의 전체 대체가 아니다.

근거: 위 저자본 §2.3–3.3 https://arxiv.org/html/2406.17353 . 우리 FMU에서 최적 step-size controller gain, 최대 $H$ [s], 오류 계수 및 실제 계산 비용 개선율은 **not found**. 추정기를 통한 속도 개선은 독립 정확도 연구 이후에만 인정한다.

## 7. OR 및 확률 최적화: 정련에 드는 비용과 샘플링 오차를 분리

Andreas Van Barel, Stefan Vandewalle (2021), *MG/OPT and Multilevel Monte Carlo for Robust Optimization of PDEs*, SIAM Journal on Optimization 31(3), 1850–1876, https://doi.org/10.1137/20M1347164 . [사례] 서로 다른 PDE 격자 수준의 최적화와 확률 샘플 수준의 MLMC를 중첩해 세 시험에서 고비용 수준의 샘플 수·계산시간 감소를 관측했다. 성능 개선 배율은 본 조사에서 전문 원표를 확보하지 못해 **not found**.

Fabio Nobile, Tommaso Vanzan (2025), *Multilevel quadrature formulae for the optimal control of random PDEs*, Numerische Mathematik 157, 2291–2322, https://doi.org/10.1007/s00211-025-01505-3 ; 공개 전문 https://link.springer.com/article/10.1007/s00211-025-01505-3 . [연구 중/이론 범위] 비제약 선형-이차 최적제어에 대해 물리 이산화와 확률 적분 정확도를 분리한 계층을 분석한다. 논문 수치 사례에서는 표준 Monte Carlo sample-average approximation보다 개선된 계산 복잡도를 관측했다. 제약이 강한 임의 비선형 공장 모델의 최적해를 보장하는 것은 아니다.

[확립: 대수 항등식과 독립 샘플 가정] 확률 입력 $\xi$에 대해 동일 물리 모델·계수의 해상도 $\ell$별 QoI를 $Q_\ell(\xi)$라 한다. MLMC의 telescoping identity:
$$
\mathbb E[Q_L]=\mathbb E[Q_0]+\sum_{\ell=1}^{L}\mathbb E[Q_\ell-Q_{\ell-1}],
\qquad
\widehat Q=\sum_{\ell=0}^L\frac1{N_\ell}\sum_{i=1}^{N_\ell}Y_\ell^{(i)},
$$
$Y_0=Q_0$, $Y_\ell=Q_\ell-Q_{\ell-1}$ (한 쌍은 동일 $\xi$). 서로 다른 수준의 표본군 독립, 각 군 i.i.d., 유한 분산이면
$$
{\rm MSE}(\widehat Q;\mathbb E Q_*)=
(\mathbb E Q_L-\mathbb E Q_*)^2+\sum_{\ell=0}^L\frac{V_\ell}{N_\ell}.
$$
$V_\ell={\rm Var}(Y_\ell)$, 단위 [QoI²], $N_\ell$ 개수. 첫 항은 수치 편향 제곱, 두 번째는 샘플링 분산이다. 샘플을 무한히 늘려도 첫 항은 남는다. $C_\ell$이 수준당 평균 계산 비용 [s/sample]이고 분산 허용치 $\varepsilon_s^2$ [QoI²]가 주어지면 연속 근사 최적 배분
$$
N_\ell\approx\frac{\sum_j\sqrt{V_jC_j}}{\varepsilon_s^2}\sqrt{\frac{V_\ell}{C_\ell}}
$$
는 제약하 비용 최소화의 Lagrange 식이다. 실제 $N_\ell$은 정수, 최소 표본 및 $V_\ell$ 추정 오차를 고려한다. 기본 이론: Michael B. Giles (2015), *Multilevel Monte Carlo methods*, Acta Numerica 24, 259–328, https://doi.org/10.1017/S096249291500001X ; 최근 최적제어 적용 https://doi.org/10.1137/20M1347164 ; https://doi.org/10.1007/s00211-025-01505-3 . 2015년은 기초 근거이며 최근 성과로 분류하지 않는다.

[제안] 우리 공통 엔진이 수많은 재료 불확실성 또는 운전 조건에서 설정값 후보를 탐색한다면 검증된 동일 방정식의 거친 격자와 미세 격자 짝 차이를 활용할 수 있다. 다만 현재 단일 결정론적 진공 배기나 작은 열망에 MLMC를 도입할 필요는 없다. 다른 구성식의 compact/CFD 결과를 한 계층으로 쓸 때 telescoping은 대수적으로 가능하나 finest 모델이 연속 기준을 근사하는지, 차이 분산이 실제 감소하는지, 모델 형태 오차를 수치 오차로 오인하지 않았는지를 별도 검사해야 한다. 특히 문턱을 넘는지 여부처럼 불연속인 QoI는 차이 분산 감소가 느릴 수 있으므로 자동 적용 금지. 우리 엔진의 $\alpha$ (편향 수렴률), $\beta$ (차이 분산 수렴률), $\gamma$ (비용 증가율), 실행 비용, 수치 허용차는 **not found**. MLMC는 기존 독립 정련의 비용 절감 계층이지 검증 자체의 대체가 아니다.

## 8. 최적제어와 시변 설정: 최적화 종료와 forward solver 정확도를 분리

Andrew T. Miller, William W. Hager, Anil V. Rao (2021), *Mesh refinement method for solving optimal control problems with nonsmooth solutions using jump function approximations*, Optimal Control Applications and Methods 42, 1119–1140, https://doi.org/10.1002/oca.2719 . [사례] 직접 collocation에서 불연속 후보를 탐지하고 그 부근의 시간구간을 세분하는 방식으로 두 시험의 계산 효율을 개선했다. 출판사 전문 열람 제한으로 세부 수치 및 계수 **not found**; 저자 초록을 근거로 한 제한적 해석이다.

George V. Haman III, Anil V. Rao (2024), *Adaptive Mesh Refinement and Error Estimation Method for Optimal Control Using Direct Collocation*, arXiv:2410.07488, 공개 저자본 §4–5 https://arxiv.org/html/2410.07488v1 . [연구 중: 여기서는 확인한 2024 저자본 기준] collocation 제어를 보간한 뒤 각 구간을 정방향·역방향으로 적분하고 상태 차이를 이용해 정련한다. 매끄러운 곳은 다항식 차수, 변화가 큰 곳은 구간 길이를 조정한다. 정식 출판 세부 서지 및 원시 계산 로그는 이 조사에서 확정하지 않았다: **not found**.

[제안] 이 방법에서 공통 엔진으로 가져올 것은 제어 입력의 시간 이산화와 forward 적분 오차의 별도 확인이다. 다음 Bolza형 문제를 예시로 정의한다.
$$
\min_{u}\ J=\Phi(x(t_f))+\int_0^{t_f}L(x(t),u(t),t)\,dt,
\quad
\dot x=f(x,u,t;\theta),\quad g(x,u,t)\le0.
$$
$x$는 상태(K, kg, Pa 등), $u$는 시간변화 설정값(W, kg/s 등), $\Phi$ [목적 단위], $L$ [목적 단위/s], $g$ 각 제약 단위, $t_f$ [s]. 최적화가 수렴했다고 보고하더라도 제어 보간으로 생긴 구간 사이 제약 위반, 실제 forward 궤적 오차, 입력 표현의 변화에 따른 최적값 변화는 별도 점검한다. 출처: https://arxiv.org/html/2410.07488v1 ; https://doi.org/10.1007/s10957-022-02154-4 .

구체적인 독립 재평가 지표를 자체 정의한다.
$$
E_x=\max_{i,j}\frac{|x^{\rm fine}_{i}(t_j)-x^{\rm opt}_{i}(t_j)|}{s_i},
\quad
V_g=\max_{i,t\in[0,t_f]}\max(0,g_i(x^{\rm fine}(t),u(t),t)/b_i).
$$
$s_i>0$는 상태별 기준 단위, $b_i>0$는 제약별 기준 단위; 둘 다 고정된 정상화 스케일. $E_x,V_g$는 무차원이다. 실제 계산에서 연속 최대는 이벤트를 포함한 독립 검사 시점 및 가능한 극값 검출을 통해 근사하며, 유한 시점 샘플이 연속시간 제약 만족을 증명하지는 않는다. 같은 $u(t)$를 유지한 상태에서 forward solver만 세분하고, 그 후에 별도 제어망 정련 실험에서 $u$를 다시 최적화한다. 최적화 tolerance도 독립 축이다. 불연속 제어 구간에서는 이벤트 시점, 좌우 상태, 누적 사용 에너지, 최종값을 분리한다. 역방향 적분이 불안정한 확산·강성 모델에는 Haman & Rao의 방법을 그대로 강제하지 않는다. 안전한 정방향 재실행을 우선한다.

## 9. Scientific ML: 대리 모델의 격자 이동과 수치 정확도도 별개

Makoto Takamoto, Timothy Praditia, Raphael Leiteritz, Dan MacKinlay, Francesco Alesiani, Dirk Pflüger, Mathias Niepert (2022), *PDEBench: An Extensive Benchmark for Scientific Machine Learning*, NeurIPS 35 Datasets and Benchmarks, https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html ; 데이터 생성 및 학습 코드 https://github.com/pdebench/PDEBench .

Francesca Bartolucci, Emmanuel de Bézenac, Bogdan Raonic, Roberto Molinaro, Siddhartha Mishra, Rima Alaifari (2023), *Representation Equivalent Neural Operators: a Framework for Alias-free Operator Learning*, NeurIPS 36, https://papers.neurips.cc/paper_files/paper/2023/hash/dc35c593e61f6df62db541b976d09dcf-Abstract-Conference.html .

[사례/연구 중] PDEBench는 시간 의존 PDE의 여러 입력 조건·물성 및 기존 수치 솔버, FNO/U-Net/PINN 등의 비교를 위한 코드·데이터·평가 방식을 제공한다. ReNO 연구는 연속 연산자와 그 이산 표현 간 불일치인 operator aliasing을 문제로 정의하고 격자/표현 간 일관성을 분석한다. 따라서 여러 격자에서 실행 가능하다는 기능과 격자 변경 후 같은 연속 연산자를 표현한다는 성질은 구별해야 한다. 출처: 두 학회 공식 논문 페이지. 이들 학습 모델의 모든 문제별 수치 차수와 reference 데이터의 실측 신뢰도는 **not found**; 공개 학회 초록과 PDEBench 코드 저장소를 확인한 범위에 한한다.

[제안] 향후 우리 엔진이 학습된 축약모델을 붙일 경우 다음의 세 오차를 별도로 측정한다.
$$
\widehat Q_h-Q_*=(\widehat Q_h-Q_h^{\rm ref})+(Q_h^{\rm ref}-Q_*).
$$
동일 물리 모델에 대한 첫 항은 대리모델 오차, 둘째는 참조 수치 솔버 오차다. 실제 측정 $d$와는 $Q_*-d$를 별도로 더한다. 모든 항은 동일 출력 단위. 참조 해상도에서 학습한 모델의 격자 일관성 진단은 예를 들면
$$
A_{h,H}=\|R_{h\leftarrow H}\widehat Q_H-\widehat Q_h\|,
$$
$R$은 사전 정의된 restriction/projection, $H$는 여기서 공간 표현 격자이며 FMI의 $H$와 무관하다. 같은 연속 입력을 두 표현에서 제공하고, $R$의 오차 및 참조해 자체의 수렴을 확인한다. 작은 $A$는 일관성 진단이지 참해 정확성 증명이 아니다. 시간 누적 예측, 새로운 재료, 도메인 외 기하에서는 별도 시험을 요구한다. 이런 대리모델을 현재 65/100 엔진에서 반드시 도입할 필요는 없다. 근거: 위 PDEBench·ReNO 연구.

## 10. 필수 공식 최소 공통분모 및 최근 분야 사례의 해석

기존 보고서와 중복을 피하기 위해 NASA 공식은 다음 정도만 다시 기록한다. 두 seed URL의 직접 열람은 타임아웃했으나 검색 색인에 나타난 NASA 원문 본문(Verification Assessment, Grid Convergence, Richardson, VERIFY 예제)을 확인했다. 공개 출처: https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; 튜토리얼 관리 페이지 https://www.grc.nasa.gov/www/wind/valid/tutorial/tutorial.html (2021-02-10 갱신). NASA의 일반 개념은 새 발견이 아니라 인접 분야 비교의 기준선이다.

[확립/조건부] 제조해:
$$
\mathcal L(u_M;\theta)=f_M,\quad
u(0)=u_M(0),\quad \mathcal B u=\mathcal B u_M.
$$
부드러운 비자명한 해 $u_M$을 지정하고 연속식에서 독립적으로 source term을 생성한다. 실제 코드 경로를 사용하며 제조해의 단위·경계·재료를 고정한다. 실제 물리계의 강제항이라고 해석하지 않는다. FDA와 PyLith에 같은 원리가 구현되어 있다. https://www.fda.gov/media/154985/download ; https://pylith.readthedocs.io/en/v4.2.0/developer/testing/mmstests.html .

정련 축 $a$는 $h$ [m], $\Delta t$ [s] 또는 적절한 연성 간격 [s] 중 하나로 고정한다. $a_1<a_2<a_3$, $r=a_2/a_1=a_3/a_2>1$이고 $Q(a)=Q_*+Ca^p+o(a^p)$일 때
$$
p_{\rm obs}=\frac{\ln |(Q_3-Q_2)/(Q_2-Q_1)|}{\ln r},\quad
Q_{\rm ext}=Q_1+\frac{Q_1-Q_2}{r^{p_{\rm obs}}-1}.
$$
정확해가 있으면 $p=\ln(E_2/E_1)/\ln r$, $E_i=\|u_i-u_M\|$. $p$ 무차원, $C$의 단위 [QoI]/[a]^p, $Q$의 단위는 관심 출력 단위.
$$
{\rm GCI}_{12}=100 F_s\frac{|Q_1-Q_2|}{|Q_1|(r^{p_{\rm obs}}-1)}\ [\%].
$$
NASA의 권장 안전계수 $F_s=1.25$ (3개 이상 격자), $3.0$ (2개 격자)는 무차원 방법적 계수이며 2개 격자로는 $p_{\rm obs}$를 자체 추정할 수 없다. 2개인 경우 다른 근거의 $p$를 명시해야 한다. NASA 권장 최소 $r\ge1.1$은 무차원. $Q_1\approx0$이면 절대 GCI형 오차 $U=F_s|Q_1-Q_2|/(r^p-1)$ [QoI 단위] 또는 정당화된 고정 스케일을 쓴다. $p\le0$, 차이 0, 진동, 비점근 영역, 불연속 위치의 국소 값에서는 무조건 외삽하지 않는다. 정련의 수렴이 물리적 정확도를 의미하지 않는다. GCI는 조건부 추정량이지 일반적인 엄밀 상계나 확률적 신뢰구간이 아니다. 출처: https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html .

NASA의 공개 압력 회복률 예제 및 Fortran VERIFY 링크도 같은 페이지에 있다. 기존 보고서에 이미 수치 및 코드 설명이 있으므로 재기재하지 않는다. 이번에는 NASA 원본 Fortran 실행이나 파일 다운로드를 수행하지 않았다. 독립적으로 읽을 수 있는 최근 재현 자료는 다음 절에 추가한다.

### 10.1 불연속에서 차수의 정의부터 바뀌는 이유: 간단한 정량 반례

[확립: 자체 해석 예제] 참 계단 함수 $u(t)=A\,1_{t\ge\tau}$, 수치 결과 $u_h(t)=A\,1_{t\ge\tau_h}$, $A$는 상태 단위 [K] 등, $\tau$ [s]는 구간 내부의 사건. 정규화한 시간 평균 노름을 $E_p=(T^{-1}\int_0^T |u_h-u|^pdt)^{1/p}$로 정의하면
$$
E_1=|A|\frac{|\tau_h-\tau|}{T},\qquad
E_2=|A|\sqrt{\frac{|\tau_h-\tau|}{T}},\qquad
E_\infty=|A|\quad(\tau_h\ne\tau).
$$
만일 사건 시각 오차가 $O(\Delta t^q)$이면 $L_1$ 차수는 $q$, $L_2$ 차수는 $q/2$, $L_\infty$는 점프가 존재하는 한 감소하지 않을 수 있다. $T>0$ [s], 사건 시각이 모두 구간 내부, 동일 점프 크기라는 조건에서 정확한 결과다. 같은 현상을 이동하는 공간 계면에서도 측도의 변화를 통해 생각할 수 있다. 연속 상태가 매끄럽고 도함수만 점프하는 경우에는 이 공식을 그대로 적용하지 않는다. 개념적 문헌 근거: NASA Richardson의 불연속 경고 https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; Miller et al. 2021의 불연속 제어 정련 https://doi.org/10.1002/oca.2719 .

[제안] 밸브 유량 모드·스위치 등 실제 점프에는 사건 시각 [s]과 모드 순서를 별도 QoI로 저장한다. 고차 nominal scheme이 매끄러운 문제에서 이미 실패했다면 불연속을 이유로 면제하지 않는다. 매끄러운 문제에서는 기대 차수, 불연속 문제에서는 수학적으로 맞는 노름/사건 기준 및 절대 오차를 사전에 명시한다. 실제 구현에서 $\tau$의 정확한 root-finding 방식이나 차수는 **not found**.

### 10.2 2021–2026년 보고 결과 요약 (명목 차수/관측 차수/정량 민감도 구분)

| 출처(분야) | 실제 조건 | 수렴 또는 실패 보고 | 이전 금지 |
|---|---|---|---|
| Wan et al. 2021, GMD | EAMv1, 1° 공간, 주요 시간축 1/6 | 0.5 K 규모 평균 변화, 관측 적합 악화; 관측 차수는 not found | 기후 수치를 공장 온도 오차로 사용 |
| FDA 2023, RST | 심장 연성 PDE–ODE 9문제 | 선형 FE 기대율 일치(이전 연구 결과); 회귀값 not found | 단일 세포 또는 모든 3D 구현에 확장 |
| Walker et al. 2023, GJI | Terzaghi 혼합 FE | 변위 2차, 압력 1차; 초기 충격 시간 번짐 | 모든 상태 동일 차수 요구 |
| Lang & Schmitt 2023, JOTA | 1D 열 반이산; 시변 경계 제어; m=250/500 | 명목 4차 RK의 완전 결합 제어 약 1차, Peer 2차 | 모든 4차 적분기의 보편 결과로 읽기 |
| Gabbard & van Rees 2024, JCP | 특수 immersed FD, 2D/3D 이동 계면 | 확산 항 최대 6차, 수송 항 최대 3차 보고 | 일반 CAD 경계의 자동 고차 보증 |
| Biswas et al. 2025, SINUM | 선형 수송, CFL 0.9; 시변 Dirichlet | 기존 RK 상태 2차/미분 1차, 높은 WSO는 상태의 명목 차수 회복 | 비선형까지 선형 보장 일반화 |
| Biswas et al. 2025, SINUM | 비선형 Burgers | 기존 2/1차, 높은 WSO 상태 ≥3차/미분 2차 | 높은 nominal 차수가 모두 회복된다고 주장 |
| Poot et al. 2026, SIAM/ASA JUQ | 두 합성 역문제 | 거친 FEM의 계수 편향·과신; 보편 수치 차수 not found | BFEM이면 자동 물리 검증 통과 |

각 행의 원출처: https://doi.org/10.5194/gmd-14-1921-2021 ; https://cdrh-rst.fda.gov/verification-test-problems-cardiac-electrophysiology-modeling-software ; https://doi.org/10.1093/gji/ggad370 ; https://doi.org/10.1007/s10957-022-02154-4 ; https://doi.org/10.1016/j.jcp.2024.112979 ; https://doi.org/10.1137/23M1606812 ; https://arxiv.org/html/2310.02817v2 ; https://doi.org/10.1137/25M1765481 .

## 11. 추가 재현 시험: 같은 문제에 두 종류의 정확해를 둔다

다음 시험은 Lang & Schmitt의 반이산 열 방정식 구성(https://link.springer.com/article/10.1007/s10957-022-02154-4 , Eqs. 1–12)을 바탕으로 본 보고서가 자체 유도한 간단한 사례다. 이전 보고서의 일반 지수감쇠/Poisson/MMS와 다른 점은 공간 연산자를 정확히 고정한 시간 기준해와 연속 기준해를 동시에 제공한다는 것이다.

$$
u_t=\alpha u_{xx},\quad x\in[0,L],\quad
u_x(0,t)=0,\quad u(L,t)=0,\quad
u(x,0)=A\cos\left(\frac{\pi x}{2L}\right).
$$
$u$ [K]는 기준 온도에 대한 편차, $A$ [K], $\alpha$ [m²/s], $L$ [m]. 연속해:
$$
u(x,t)=A e^{-\alpha(\pi/2L)^2 t}\cos(\pi x/(2L)).
$$
$m\ge2$ 셀, $h=L/m$, $x_j=(j-1/2)h$, 균일 중심차분, Neumann 왼쪽 유령셀 $u_0=u_1$, Dirichlet 오른쪽 $u_{m+1}=-u_m$. 이 조건의 정확한 반이산 해는
$$
u_j^{sd}(t)=A e^{\lambda_h t}\cos(\pi x_j/(2L)),\qquad
\lambda_h=-\frac{4\alpha}{h^2}\sin^2\left(\frac{\pi}{4m}\right).
$$
$\lambda_h$ [s⁻¹]. 직접 대입으로 확인되는 고유모드다. 시간 시험은 동일 $\lambda_h$와 반이산 정확해를 고정한다. 공간 시험은 정확한 시간 진화 후 연속해를 비교한다.

합성 시험값 $L=1$ m, $\alpha=0.1$ m²/s, $A=1$ K, $t_f=1$ s. 이는 실제 재료 계수 범위가 아니라 스킴을 검사하기 위한 값이다. 공간 오차는 고유모드 진폭 오차 [K]이고, 동일 시점 노드별 $L_\infty$ 오차는 이 진폭 차이에 최대 노드 코사인을 곱한 값이다. 진폭 비교로 미세 격자마다 다른 관측 노드를 고르는 문제를 피한다.

| 공간 셀 m | h [m] | 정확한 반이산 진폭 [K] | 연속 진폭 대비 오차 [K] |
|---:|---:|---:|---:|
| 8 | 0.12500 | 0.7819625647 | 6.188341e-4 |
| 16 | 0.062500 | 0.7814985423 | 1.548118e-4 |
| 32 | 0.031250 | 0.7813824399 | 3.870939e-5 |
| 64 | 0.015625 | 0.7813534083 | 9.677750e-6 |
| 128 | 0.0078125 | 0.7813461500 | 2.419463e-6 |

시간 정련은 $m=32$ 고정. Backward Euler 진폭 갱신 인자 $1/(1-\lambda_h\Delta t)$, Crank–Nicolson 인자 $(1+\lambda_h\Delta t/2)/(1-\lambda_h\Delta t/2)$. 최종 진폭을 $e^{\lambda_h t_f}$와 비교한다.

| 시간 스텝 N | dt [s] | Backward Euler 오차 [K] | Crank–Nicolson 오차 [K] |
|---:|---:|---:|---:|
| 8 | 0.12500 | 2.917716e-3 | 1.527629e-5 |
| 16 | 0.062500 | 1.472285e-3 | 3.818691e-6 |
| 32 | 0.031250 | 7.395531e-4 | 9.546489e-7 |
| 64 | 0.015625 | 3.706359e-4 | 2.386607e-7 |
| 128 | 0.0078125 | 1.855337e-4 | 5.966510e-8 |

표는 본 보고서 작성 중 닫힌 갱신식을 직접 수치 계산했다. 공간 2차, 시간 각각 1차와 2차 경향을 확인할 수 있다. 실제 생산 solver의 측정 결과는 아니다. 다음 의존성 없는 Python은 같은 수치들을 재현한다. 실제 engine CI는 이 코드를 기준값 생성기로만 쓰고 생산 스킴의 정상 경로를 호출해야 한다.

~~~python
from math import pi, sin, exp, log

L, alpha, A, tf = 1.0, 0.1, 1.0, 1.0

def eigenvalue(m):
    h = L / m
    return -4 * alpha / h**2 * sin(pi / (4*m))**2

def space_error(m):
    lam = eigenvalue(m)
    lc = -alpha * (pi / (2*L))**2
    return abs(A * (exp(lam*tf) - exp(lc*tf)))

def time_error(n, m=32, scheme="BE"):
    lam = eigenvalue(m)
    z = lam * tf / n
    if scheme == "BE":
        factor = 1 / (1-z)
    elif scheme == "CN":
        factor = (1+z/2)/(1-z/2)
    else:
        raise ValueError(scheme)
    return abs(A * (factor**n - exp(lam*tf)))

def report(fn):
    prev = None
    for n in (8,16,32,64,128):
        e = fn(n)
        p = log(prev/e, 2) if prev is not None and e > 0 else None
        print(n, e, p)
        prev = e

report(space_error)
report(lambda n: time_error(n, scheme="BE"))
report(lambda n: time_error(n, scheme="CN"))
~~~

이 Python 블록 자체를 실행한 것은 아니며 표는 위 닫힌 식을 계산했다. 시변 Robin/Dirichlet 경계나 비선형성은 위 고유모드만으로 검증되지 않으므로 Lang & Schmitt 및 Biswas의 별도 비상수 경계 시험을 추가한다. 출처: https://doi.org/10.1007/s10957-022-02154-4 ; https://arxiv.org/html/2310.02817v2 .

## 12. 공개 자원: 기존 일반 조사 외에 추가할 수 있는 검증 도구

| 자료 | 사용 범위 | 공개 URL 및 한계 |
|---|---|---|
| FDA RST 2023 | 연성 PDE–ODE 시험 명세·해석해·차원별 적용범위 | https://cdrh-rst.fda.gov/verification-test-problems-cardiac-electrophysiology-modeling-software ; 심장 모델용 |
| PyLith MMS 4.2.0 | 잔차·Jacobian·차원별 제조해 및 전체 검증 구분 | https://pylith.readthedocs.io/en/v4.2.0/developer/testing/mmstests.html ; 수치 생산 경로에 맞게 포팅 |
| Lang–Schmitt | 고정 반이산 공간 연산자의 정확한 열 제어 해 | https://link.springer.com/article/10.1007/s10957-022-02154-4 ; 논문 원시 데이터는 요청 방식 |
| WSO RK | 시간변화 경계·미분량 차수 비교 | https://github.com/abhibsws/High_WSO_ERK_Methods ; https://arxiv.org/html/2310.02817v2 ; 실제 코드는 미실행 |
| Kyllingstad et al. | 최소 인터페이스 연성 오차 추정 및 적응 스텝 의사코드 | https://arxiv.org/html/2406.17353 ; 추정기 신뢰성 자체를 별도 검증해야 함 |
| Poot et al. | 확률적 이산화 오차와 계수 추정 비교 | https://arxiv.org/html/2506.02815v1 ; https://gitlab.tudelft.nl/apoot1/probfem (논문에서 공개 링크 확인, 저장소 실제 실행/접근 검증은 하지 않음) |
| PDEBench | 대리모델 비교와 데이터 생성 | https://github.com/pdebench/PDEBench ; 수치 benchmark가 실측 validation의 대체가 아님 |

다른 분야의 모델 자체를 가져오는 것보다 해당 분야에서 수학적 정답을 명시하고 오류를 나누는 시험 설계를 옮기는 편이 현재 목표에 더 부합한다. 위 자료들의 소프트웨어 라이선스 전체와 코드의 현재 버전 호환성·실행 성공은 이번 조사 범위에서 **not found**. 실제 통합 전에 별도로 확인한다.

## 13. 실행 계약에 추가할 항목: 기존 V01–V14의 확장으로 구현

[제안] 다음은 기존 일반 보고서의 manifest·게이트를 대체하지 않고 인접 분야 증거를 추가하는 사양이다.

| 추가 ID | 현재 엔진에 대응 | 고정한 것 | 측정/정련 | 기각·보류 조건 |
|---|---|---|---|---|
| A01-COU | 전체 모델 | 사용 목적, 결정 영향, 허용 QoI | 사용별 필요한 증거 | 범위 밖 적용 |
| A02-JAC | 접촉·잠열·흡착 연성 | 잔차 명세, 단위, 파라미터 | Taylor/중심차분 섭동 | 매끄러운 구간 차수 모순 |
| A03-SD | 열·수분 확산 | 공간 행렬 및 경계 | dt만, 정확 반이산 해 | 시간 오차 정체 원인 미해결 |
| A04-BC | 시변 공급·표면 반응 | 연속 시간 공급식·계면 법칙 | 상태/미분/플럭스, dt/h 별도 | 명목 차수만으로 통과 |
| A05-X | 다중 FMU/compact | 모든 계수 및 동일 입력 | h-dt-H 교차 대비, 스텝별 기여 | 해상도 축 상쇄 미해결 |
| A06-BIAS | 보정 과정 | 독립 입력, 계수 동결 캠페인 | 정련 후 별도 격자별 보정 진단 | 보정 적합도를 수렴 증거로 제출 |
| A07-EST | 블랙박스 FMU | 포트 및 허용 기준 | 오차 추정기 대비 고정 스텝 기준 | 실제 오류 증가 구간에서 추정 오류 감소 |
| A08-OPT | 목표온도·잔류 수분 후보 | 제어 입력 고정 | 독립 forward 재실행 및 제약 검사 | 후보 순위·제약 여유 불확정 |
| A09-ML | 향후 대리모델 | 연속 입력 및 참조 모델 | 격자 전이, 참조해 오차, 독립 실측 | reference error unknown, OOD |

근거: FDA 2023 https://www.fda.gov/media/154985/download ; PyLith https://pylith.readthedocs.io/en/v4.2.0/developer/testing/mmstests.html ; Lang–Schmitt https://doi.org/10.1007/s10957-022-02154-4 ; Biswas https://doi.org/10.1137/23M1606812 ; Wan https://doi.org/10.5194/gmd-14-1921-2021 ; Poot https://doi.org/10.1137/25M1765481 ; Kyllingstad https://doi.org/10.1016/j.simpat.2025.103209 ; Haman–Rao https://arxiv.org/html/2410.07488v1 ; ReNO https://papers.neurips.cc/paper_files/paper/2023/hash/dc35c593e61f6df62db541b976d09dcf-Abstract-Conference.html .

### 13.1 실제 판정 순서

1. **등록:** 모델 명세, 수치 스킴/경계 차수, 계수 함수, 기하·면 역할, 출력 단위, 비교 시점, 정련 비율 및 판정 목적을 잠근다. 물성의 상태 의존 함수는 고정하되 상수화하지 않는다.
2. **수학 코드 검증:** 정확 연속해 또는 MMS, 반이산 정확해, 잔차와 Jacobian 검사를 각각 사용한다. 집중정수 모델에는 공간축 없음(N/A), 공간 이산화의 축약 모델이라면 동일 연속식의 셀 수 정련, 본래 모델 가정의 변경이면 model-form 비교로 분류한다.
3. **해 검증:** 시간·공간·연성·반복·기하/출력 투영을 분리하고 상호작용을 확인한다. 코드에 명시되지 않은 차수는 승인하지 않는다. 관측 차수만 높고 절대 오차가 큰 것도 승인하지 않는다.
4. **검증 실패 규칙:** 매끄러운 제조해에서 예상 차수의 지속적 위배 또는 정확한 기준해 대비 수치 바닥 위 plateau가 발생하면 정확도 주장을 기각한다. 차수 저하가 경계 정칙성·불연속·혼합변수의 이론적 특성이라면 해당 문제에 대한 사전 계약과 문헌 근거로 따로 판정한다. 정확해와 독립적으로 확인된 수치 바닥 수준이면 차수 미확정으로 기록한다.
5. **보정 진단:** 수치 검증에 사용하는 계수는 계속 동결한다. 계수 식별 캠페인에서만 해상도에 따른 재추정치를 별도 기록한다. $\hat\theta_{h/2}-\hat\theta_h$가 크면 식별성 및 수치 편향을 조사하고 계수 신뢰성 승인 보류.
6. **독립 검증:** 보정에 쓰지 않은 실측으로 모델 출력의 오차와 적용 범위를 평가한다. 실제 측정의 불확실성과 독립 실험 승인 기준은 별도 작성한다.
7. **후보 결정:** 근사 solver와 적응 정련으로 탐색하되 결정 경계에 가까운 후보는 더 미세한 고정 설정에서 재평가한다. 필요 시 실측 기반 모델 불확실성까지 고려해 사용 목적별 승인 또는 미결 처리.

근거 및 적용 한계: NASA https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; FDA https://www.fda.gov/media/154985/download ; Poot https://doi.org/10.1137/25M1765481 ; Lang–Schmitt https://doi.org/10.1007/s10957-022-02154-4 . 위 순서는 프로젝트의 제안이지 법정 규격이나 실제 구현 결과가 아니다.

### 13.2 실패 진단에서 새로 구별할 상태

| 상태(제안) | 판정 이유 |
|---|---|
| BC_ORDER_REDUCTION | 명목 고차와 실제 시간변화 경계에서의 유효 차수가 다름; 분석 및 독립 시험 필요 |
| JACOBIAN_INCONSISTENT | 잔차와 도함수 일치 실패 |
| SPACE_FLOOR_IN_TIME_TEST | 연속 기준해 비교에서 공간 오차가 시간 정련을 가림; 반이산 기준 사용 |
| EVENT_NORM_MISMATCH | 사건 위치 오차와 점프 크기의 영향 구분 필요 |
| CALIBRATION_NUMERIC_CONFOUNDING | 해상도별 보정 계수 편향 또는 식별 불가 |
| ESTIMATOR_OUT_OF_RANGE | 실제 오류와 연성 추정기의 관계가 검증되지 않은 구간 |
| DECISION_ACCURACY_UNRESOLVED | 최적화 결과가 종료됐지만 실제 제약 여유가 미확정 |
| VALIDATION_NOT_ESTABLISHED | 별도 물리 실험 증거 부족, 수학 검증과 무관 |

이는 위 인접 분야의 실패 사례를 코드 상태로 옮긴 설계안이다. 수치 임계값, 스킴별 기대 차수 허용대역 및 상태 전이 규칙은 기존 보고서의 사전 계약에 연결하되 공급자 문서 및 독립 기준 시험을 근거로 결정한다. 보편 합격 허용대역은 **not found**.

## 14. 적용 우선순위·증거 한계

**먼저** 반이산 정확해와 경계/플럭스 시험, 잔차·Jacobian 검사, 고정 계수 수렴 캠페인과 보정 진단 분리를 추가한다. 이유는 공통 엔진이 이미 열·수분 및 연성 모듈을 제공한다는 의뢰인의 내부 현황이며 위 PyLith, Lang–Schmitt, Wan, Poot가 이 방향의 근거다. 임의 3D 배관은 별도의 기하·모델 검증을 요구하고, 엘보 간 상호작용이 없는 기존 구성식을 더 미세히 정련하는 것으로 물리 누락을 해결할 수 없다. 다음으로 블랙박스 오차 추정기를 평가하고 마지막에 확률적 역문제/MLMC/대리모델을 연구한다. 이 순서는 자체 제안이며 구현 투자 대비 수익률은 **not found**. 근거: https://doi.org/10.1093/gji/ggad370 ; https://doi.org/10.1007/s10957-022-02154-4 ; https://doi.org/10.5194/gmd-14-1921-2021 ; https://doi.org/10.1137/25M1765481 ; https://doi.org/10.1016/j.simpat.2025.103209 .

조사 한계와 결정을 명시한다. 2021–2026년의 의료 규제, 기후, 지구물리, 제어, 통계적 역문제, 공동 시뮬레이션, OR, scientific ML을 중심으로 선택했으며 경제학 독립 사례는 직접 이전에 필요한 최근 1차 근거를 확인하지 못해 **not found**로 남겼다. 2020 이전의 일부 문헌은 수학적 배경으로만 포함했다. FDA 최종 가이던스의 표와 코드 검증 페이지, FDA RST 본문, Wan 2021 전문, PyLith 논문/문서, Lang–Schmitt 전문, Biswas 저자본, Poot 2024 전문 및 2026 논문의 출판 서지와 2025 저자본, Kyllingstad 저자본, Nobile–Vanzan 전문, Haman–Rao 저자본, NeurIPS 공식 초록/저장소를 확인했다. NASA 두 주소의 직접 open은 타임아웃되어 검색 색인의 NASA 본문으로 확인했다. 출판사 유료/접근 제한 자료(Van Barel & Vandewalle, Miller et al., Sanz-Alonso & Waniorek 등)는 공개 초록 범위로만 사용했다. 경제학 및 특정 분야의 산업 현장 도입률, 논문 원자료 전체, 자체 엔진 수치 오류·실행 비용·검증 임계값, 실제 독립 물성 범위와 실험 정확도는 **not found**. 합성 표의 수치는 계산했으나 소스의 전체 재현 코드나 생산 엔진은 실행하지 않았다. 이 보고서로 자체 성숙도나 독립 실측 승인 상태가 바뀌지는 않는다.

## 15. 최종: 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 바꾸는 것 | 지원 근거 |
|---|---|
| 검증을 사용 목적·결정 위험·QoI·옵션별 증거로 분리 | https://www.fda.gov/media/154985/download ; https://cdrh-rst.fda.gov/verification-test-problems-cardiac-electrophysiology-modeling-software |
| 계수 동결 후 모듈·결합·시간 독립 정련, 실측 적합도 악화와 수치 수렴을 구별 | https://doi.org/10.5194/gmd-14-1921-2021 ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html |
| 제조해 외에 잔차·Jacobian·전체 경로 시험 추가 | https://doi.org/10.1093/gji/ggad370 ; https://pylith.readthedocs.io/en/v4.2.0/developer/testing/mmstests.html |
| 정확 반이산 기준으로 시간·공간 오차를 분리; 시변 경계의 차수 저하·플럭스 따로 검사 | https://doi.org/10.1007/s10957-022-02154-4 ; https://doi.org/10.1137/23M1606812 ; https://doi.org/10.1016/j.jcp.2024.112979 |
| 이산화 편향을 보정으로 은폐하지 않고 계수 추정 민감도를 별도 기록 | https://doi.org/10.1007/s11222-024-10463-z ; https://doi.org/10.1137/25M1765481 |
| FMU 연성 추정기를 먼저 검증하고 단위 정규화·오류 증가 구간 검사 | https://doi.org/10.1016/j.simpat.2025.103209 ; https://arxiv.org/html/2406.17353 |
| 최적화 종료와 forward 정확도를 분리하고 시변 제어를 독립 재실행 | https://doi.org/10.1002/oca.2719 ; https://arxiv.org/html/2410.07488v1 |
| 다중 해상도 샘플링의 비용·편향·분산을 각각 관리; 조건부로 사용 | https://doi.org/10.1137/20M1347164 ; https://doi.org/10.1007/s00211-025-01505-3 |
| 대리모델은 참조 수치 오차와 격자 일관성을 별도로 판정 | https://github.com/pdebench/PDEBench ; https://papers.neurips.cc/paper_files/paper/2023/hash/dc35c593e61f6df62db541b976d09dcf-Abstract-Conference.html |
