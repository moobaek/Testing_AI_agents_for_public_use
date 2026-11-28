---
id: S103-webgpt-adjacent
question_id: S103
domain: semiconductor-processes
source: webgpt-adjacent
title: 노광량과 초점 오차에 따른 선폭 허용창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DUV_LITHOGRAPHY 행의 공정 모델·실측 연결 한계
---
# S103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 초점–노광량 행렬의 선폭 축약 모델: 이웃 분야의 검증·실험설계·제어 방법과 2021–2026년 동향

조사일: 2026-11-29. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S103/webgpt.md 를 GitHub에서 직접 읽었다. 기존 보고서의 광학 모델 유도와 전통적인 KrF/ArF FEM 문헌을 재조사하는 대신, 동일한 문제 구조(입력 조합 → 치수 관측량 → 유효성 검증 → 규격 만족 영역)를 갖는 다른 제조 분야, 통계학, 운영연구, 제어, ML, 최근 광학 공정의 사례에 초점을 맞춘다. 일반 웹 검색으로 원문, 초록, 공개 표준, 데이터 카탈로그를 확인했다. Deep Research는 쓰지 않았다.

## 1. 결론과 증거의 층위

**제안:** 기존 S103의 6계수 역노광량–초점 Bossung 응답면을 우선 유지한다. 이번 조사에서 추가할 것은 또 하나의 보편적인 선폭 방정식이 아니라, (i) 독립 교정과 계수 식별, (ii) 영역 내 모델 오차와 측정 오차의 구분, (iii) 공정창 경계 중심의 실험설계, (iv) 실제 제어 가능한 공정창, (v) 보류된 실제 실험에서의 검증, (vi) 모델의 사용 목적별 승인이다. 근거: NIST DOE https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd446.htm ; Karandikar et al. (2022), https://doi.org/10.1016/j.mfglet.2022.09.001 ; Geremia et al. (2024), https://doi.org/10.1016/j.ejpb.2023.12.008 ; NASA (2024), https://standards.nasa.gov/node/263 .

증거 표시: **확립**은 수학적 정의·결과 또는 직접 확인한 규범적 표준, **실측**은 특정 장비·재료·조건에서 보고된 물리 측정, **실무/방법**은 공학적 관행 또는 개발·검증 방법, **연구/계산**은 특정 논문의 계산·시뮬레이션 성과, **제안**은 이 프로젝트의 설계로 아직 검증하지 않은 것이다. 서로 치환하지 않는다. 측정값과 그래프 판독값도 구분한다.

가정: 대상 출력은 DUV 투영 노광 후 정해진 PEB와 현상을 거친 레지스트의 ADI critical dimension(CD), 단위 nm. 식각 후 AEI와 혼동하지 않는다. 양의 초점 부호, CD 측정 높이 및 패턴 종류는 실험마다 등록한다. 레티클 CD, 피치, 파장, NA, 조명, 재료, 장비, 레시피가 다른 경우 같은 회귀계수를 무조건 재사용하지 않는다. 2021–2026년 사례의 출판/발표 시점을 표기하며 일부 고전 통계 방법은 전이의 기초로만 사용한다.

이번 조사에서 **동일 산업용 DUV 장비의 실제 dose, focus, pitch, NA, CD 및 개별 측정 불확도까지 연결된 새로운 완전한 원시 FEM 데이터와 독립 계수표: not found**. 공개 PBO 레이저 노광과 패키징 RDL, DMD 투영 노광은 유사 실측 사례이지 대체 DUV 자료가 아니다. AM Bench는 검증 패키지의 형식과 불확도 사례, LithoBench와 LithoSim은 계산 참조 데이터다.

## 2. (a) 공정 경계와 실제 입력: 레이저 제조·계측 분야의 전이

### 2.1 설정값이 아니라 재료에 도달한 입력을 기록

Ho Yeung (2023), ASM Handbook Vol. 24A, *Methodologies and Implementation of Laser Powder Bed Fusion Process Control*, DOI https://doi.org/10.31399/asm.hb.v24A.a0006955 ; NIST 공개 레코드 https://www.nist.gov/publications/methodologies-and-implementation-laser-powder-bed-fusion-process-control . **실무/방법**: 레이저 적층제조의 실제 출력·위치·초점과 공정 제어를 다룬다. 제조기의 명령과 실제 전달 에너지 및 공간적 경계가 일치한다고 가정하지 않고 각각 관리하는 방법을 차용한다. 금속 용융 자체의 방정식은 DUV로 전이하지 않는다.

**제안: S103의 최소 측정 계약** (기존 일반 조사와 호환하되 실제 입력 채널을 분리한다).

| 입력/출력 | 기호·단위 | 측정/독립 교정 | 유효성 조건 |
|---|---|---|---|
| dose | E, mJ/cm² | 웨이퍼 면 에너지 센서, 노광 로그 및 교정 gain/offset | 레시피 설정 E_cmd와 실제 E 구분 |
| irradiance | q(t), mW/cm² | 시간 동기화된 실제 광량 또는 검증된 평균치 | 적산 시간은 해당 필드의 실제 노광 시간 |
| focus | F, nm | 웨이퍼 높이·스테이지 z·focus monitor의 기준면 교정 | 부호, 영점, field 위치, 시간 기록 |
| pitch | p, nm | 레티클 기하, 축소 배율, 마스크 또는 참조 치수 측정 | 웨이퍼 스케일의 line-space 반복 주기 |
| numerical aperture | NA, 무차원 | 장비의 pupil/광학 설정과 독립 광학 교정 | NA=n sinθ, n은 이미지측 굴절률, θ는 최대 수렴 반각 |
| wavelength | λ, nm | 광원 사양과 파장 교정 | 진공 파장 정의 및 광원 종류 |
| linewidth | C, nm | 동일 CD-SEM 또는 프로파일 계측법, C=x_R−x_L | 좌우 경계 좌표, 높이, edge algorithm, 시편과 위치 |
| 재료 상태 | recipe ID, 막 두께 nm, 온도 및 시간 | 코팅·soft bake·PEB·현상 로그 | ADI CD와 노광 직후 잠상 및 AEI를 분리 |

측정 항목 정의의 기본 출처: 기존 S103 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S103/webgpt.md ; ASML의 광학 정의 https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion ; 장비 교정과 실제 제어를 분리하는 인접 제조 방법 https://doi.org/10.31399/asm.hb.v24A.a0006955 . 모든 항목을 독립 센서가 실제로 제공하는지 프로젝트에서 확인하지 않았다. 실제 장비 교정 성적서, 센서 불확도 및 동기화 오차: not found.

**정의/제안:** 시간 단계 k의 실제 노광량은

$$
E_{k+1}=E_k+q_k\Delta t_k,\qquad E=\int_0^{t_{\rm exp}}q(t)\,dt .
$$

q의 단위 mW/cm²=mJ/(s·cm²), Δt 및 t_exp는 s, E는 mJ/cm². 장비의 총 광원 에너지를 웨이퍼 면 dose라고 부르지 않는다. 물리 시간이 노광 이벤트보다 길게 분할되면 이벤트 경계에 맞추어 부분 단계만 적산한다. CD는 현상 종료 시 산출하도록 기존 상태 인터페이스를 유지하고, 실물 실험의 처리 순서와 맞춘다. 이는 시뮬레이터 구현 제안이다.

### 2.2 같은 총 dose와 평균 focus라도 이력에 따라 달라질 수 있다

**유도/제안:** normalized aerial image를 I(x,F) (무차원), 공간 좌표 x와 초점 F를 nm로 두면, 단순한 광량 적산 가정 아래

$$
A(x)=\int q(t) I(x,F(t))\,dt,\quad
\bar F_q={1\over E}\int q(t)F(t)\,dt,\quad
s_F^2={1\over E}\int q(t)(F(t)-\bar F_q)^2dt .
$$

A는 mJ/cm², 평균 F는 nm, 분산 s_F²는 nm². I가 평균 근방에서 두 번 미분 가능하고 고차항이 작다면 Taylor 전개에 의해

$$
A(x)/E\approx I(x,\bar F_q)+\tfrac12 I_{FF}(x,\bar F_q)s_F^2 .
$$

따라서 같은 E와 평균 F라도 변동 폭이 다르면 동일 CD를 보장하지 않는다. 이는 위 가정의 수학적 결과이지 화학 증폭 레지스트의 시간 응답 전체를 설명하는 식이 아니다. threshold optical model의 기존 근거는 S103 일반 조사; 유사 문제에서 시간·스캔 전략까지 함께 데이터화한 사례는 NIST AM Bench https://doi.org/10.18434/mds2-2716 및 https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance .

현재 6계수 응답면은 일정 초점의 정적 FEM으로 제한한다. F(t)가 큰 폭으로 변하거나 복수 노광·상호의존 화학 반응이 있는 경우에는 별도 실험 없이는 평균 F만 넣지 않는다. 동적 DUV의 CD 쌍 데이터: not found. 저장 복원으로 dose 누적이 정확히 재현됨을 확인하는 것은 코드 검증이며 실물 정확도 검증이 아니다.

## 3. (b) 광학 스케일, 실제 공정창, 제어가 있는 공정창

### 3.1 기본 광학 근사와 최근 마스크리스 사례

**확립/근사:** 기존 보고서의 광학식은 길이의 스케일을 설명한다.

$$
R=k_1{\lambda\over NA},\qquad DOF_{\rm approx}=k_2{\lambda\over NA^2}.
$$

R, λ, DOF는 같은 길이 단위(nm 등), NA 및 k1,k2는 무차원. R을 최소 CD 또는 half-pitch 중 무엇으로 정의했는지 기록한다. DOF는 본 보고서에서는 허용 초점의 전체 폭을 쓰되, 원 논문이 반폭을 쓰면 명시하여 환산한다. 이 식만으로 특정 패턴의 실제 선폭 C(E,F,p)이나 수율을 계산하지 않는다. 근거: ASML https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion ; 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S103/webgpt.md .

**최근 실측 보고:** Yuan-Yuan Zhao, Xiao-Wen Huang, Ling-Na Peng, Jing-Tao Chen, Xuan-Ming Duan (2026), *Optics & Laser Technology*, 203 Part E, 115940. https://doi.org/10.1016/j.optlastec.2026.115940 ; 출판사 preview https://www.sciencedirect.com/science/article/pii/S0030399226012910 . DMD projection lithography에서 astigmatism을 이용하여 초점 위치를 교정하고, 실험 Bossung 및 광학/threshold 계산을 결합하는 사례다. 초록에 NA=0.35 및 0.5, 목표 feature 500/800/1000 nm, DOF 약 1/2.5/4 µm, 실험 유효계수 k1=0.61, k2=0.59가 제시된다. 정확한 각 feature-NA 대응 및 λ, DOF 폭 정의, CD 점별 원시표와 계측 불확도는 전문 접근 제한(403) 때문에 **not found**. 이 계수들을 DUV 기본값으로 옮기지 않는다. 전이 대상은 초점 참조의 독립 측정과 광학 모델–실험 Bossung 비교 절차다.

### 3.2 화학·제약 공정의 design space와 recourse

Geremia, Bezzo, Ierapetritou (2024), *European Journal of Pharmaceutics and Biopharmaceutics* 194, 159–169. https://doi.org/10.1016/j.ejpb.2023.12.008 ; https://pubmed.ncbi.nlm.nih.gov/38110160/ . **연구/계산:** 단일 단위공정 및 연결된 제약 제조 공정의 설계공간에서 외란 발생 후 제어 조정을 허용하는 방법을 비교한다. 두 시뮬레이션 사례에 관한 결과이며, DUV 실험 성과는 아니다.

**제안:** x=(E,F)는 명목 공정점, z는 외란(실제 focus bias, dose drift, 재료 변동 등), u는 허용 조작, Y(x,z,u)=(C, 기타 관측량), g_j(Y)≤0은 j번째 제품·장비 제약이다. CD 제약의 경우 g_1=L−C 및 g_2=C−U, 단위 nm. D는 모델 검증 영역, Z는 사전 정의된 외란집합, U_act는 허용 조정 집합이다. 그러면

$$
W_{\rm fixed}=\{x\in D:\ \forall z\in Z,\ g_j(Y(x,z,0))\le0\ \forall j\},
$$
$$
W_{\rm recourse}=\{x\in D:\ \forall z\in Z,\ \exists u\in U_{\rm act},\
g_j(Y(x,z,u))\le0\ \forall j\}.
$$

0∈U_act이고 다른 조건이 동일하면 W_fixed⊆W_recourse이다. 수학적 포함관계이지 실물의 창 확장량이 아니다. 두 번째 정의는 외란을 알고 각 외란별 최선 조작을 허용하는 이상적 상한이다. 실제 운영은 관측 가능한 센서, 지연, 액추에이터 포화 및 조정 순서를 고려한 인과적 정책만 허용해야 한다. 실제 DUV의 제어 제약 및 외란 자료: not found.

정적 측정 창은 W_CD={(E,F)∈D : L≤C(E,F)≤U, print_ok=1}로 정의한다. 주어진 E에서 F_max−F_min=DOF (nm); 주어진 F에서 E_max−E_min을 (E_max+E_min)/2로 나누어 100을 곱한 것을 EL (%)로 정의할 수 있다. 비연결 영역을 이어 붙이지 않는다. 공정창을 비교할 때 EL을 고정한 DOF와 DOF를 고정한 EL을 함께 기록한다. 이 정의와 비교 방법은 기존 S103의 공정창 정의와 호환되는 프로젝트 제안이다.

### 3.3 계측기의 operable design region은 공정창과 별개

ICH Q14 (2023-11-01 채택), *Analytical Procedure Development*, §5 robustness and analytical procedure parameter ranges. https://database.ich.org/sites/default/files/ICH_Q14_Guideline_2023_1116_1.pdf ; FDA 2024 지침 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development . PDF §5 페이지 확인. **확립/가이드라인:** 분석 방법 자체의 강건성을 사전에 평가하며, multivariate DoE로 method operable design region을 설정하는 접근을 제공한다. 이는 제약 분야의 규범이지 반도체 표준이라는 뜻은 아니다.

**제안:** 제품 허용영역 W, 모델 검증영역 D_model, 계측기의 유효영역 D_meas를 분리한다. 실측 기준을 신뢰할 수 있는 영역 D_meas 안에서만 실물 검증을 승인한다. CD-SEM의 edge threshold, 측정 높이 및 시편 preparation 등은 측정 정의에 속하며, 노광 모델 계수에 감춰서 조정하지 않는다. 허용 CD를 벗어났지만 실제로 인쇄된 점, 인쇄 실패점, 계측 불능점, 모델 적용영역 밖의 점은 다른 상태를 갖는다. 근거: 위 ICH Q14 및 NASA STD 7009B https://standards.nasa.gov/node/263 .

## 4. (b,c) 통계학의 축약 모델: 적은 계수, 독립 측정, 적합도 분해

### 4.1 기존 모델을 유지하고 비교 후보를 사전 지정

**제안:** 기존 보고서의 기본 모델을 다음처럼 그대로 사용한다.

$$
d=1-E_0/E,\quad f=(F-F_0)/F_s,
$$
$$
m_B(E,F)=a_{00}+a_{10}d+a_{20}d^2+a_{01}f+a_{02}f^2+a_{12}df^2 .
$$

E>0, F_s>0. E 및 E0는 mJ/cm²; F, F0, Fs는 nm. d,f는 무차원, 모든 a의 단위 nm. F0, E0, Fs는 참조점 및 스케일이며 실험 버전별로 고정한다. 독립 측정으로 확보된 물리상수와 회귀 응답면의 유효계수를 혼동하지 않는다. 출처: 기존 S103 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S103/webgpt.md .

비교 후보는 일반 이차 RSM:

$$
m_Q=b_0+b_1d+b_2f+b_{11}d^2+b_{22}f^2+b_{12}df .
$$

NIST/SEMATECH e-Handbook, *Response Surface Designs*: https://www.itl.nist.gov/div898/handbook/pri/section5/pri5314.htm . b도 nm. m_Q의 df와 m_B의 df²가 다른 상호작용을 나타내므로 어느 것이 더 좋은지는 동일 보류 실험에서 결정한다. 피치별 별도 응답면을 먼저 사용한다. 데이터 부족 상황에서 무리하게 pitch/NA에 대한 다항식을 추가하거나 NN으로 바꾸지 않는다.

### 4.2 pure error와 lack of fit 분해

NIST/SEMATECH e-Handbook, *Lack of Fit*, https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd446.htm . **확립:** 반복 측정이 있을 때 모델 형태의 부족 적합과 실험 내 변동을 분리할 수 있다. m개의 서로 다른 설계점 i에 n_i 반복, N=Σ_i n_i, 관측 y_ij(nm), 그룹 평균 ȳ_i, 적합치 m̂_i, 유효 회귀 자유모수 r을 둔다.

$$
SS_{\rm PE}=\sum_{i=1}^m\sum_{j=1}^{n_i}(y_{ij}-\bar y_i)^2,
\quad SS_{\rm LOF}=\sum_{i=1}^m n_i(\bar y_i-\hat m_i)^2.
$$
$$
F_{\rm LOF}={SS_{\rm LOF}/(m-r)\over SS_{\rm PE}/(N-m)} .
$$

SS는 nm², F 통계량은 무차원. m>r, N>m, 독립 정규 등분산 오차와 해당 선형 회귀 가정 아래 F 분포 자유도 (m−r,N−m). 반복이 같은 사진의 픽셀인 경우 독립 웨이퍼 반복으로 간주하지 않는다. 웨이퍼·로트 블록, 이분산 및 공간 상관은 별도 처리한다. 기각하지 못한 것만으로 물리적 타당성을 증명하지 않는다.

**전이:** 기존 모델의 학습 RMSE가 좋아도 실제 반복의 오차 수준을 초과하는 구조적 잔차가 있는지 먼저 검사한다. 동일 dose/focus 위치의 반복과 새로운 웨이퍼의 반복은 다른 목적을 갖는다. 실제 S103의 SS_PE, SS_LOF, r 및 유효 독립 반복수: not found.

### 4.3 계수 식별과 독립 센서 교정

Brynjarsdóttir & O'Hagan (2014), *Inverse Problems* 30, 114007, https://doi.org/10.1088/0266-5611/30/11/114007 . 고전적 기준 문헌으로, 모델 불일치를 무시한 교정과 물리 파라미터 해석의 식별 문제를 다룬다. 최근 다충실도 연구는 §6에서 논한다.

**제안/유도:** E=g_E E_cmd+b_E, F=g_F F_cmd+b_F, C_obs=m_B(E,F)+b_C+ε. g_E,g_F 무차원; b_E mJ/cm², b_F nm, b_C·ε nm. a00과 b_C는 합만 관측될 수 있고 F0와 b_F는 차만 나타날 수 있다. 그러므로 독립 dose 센서, focus reference 및 CD 표준시편 교정 없이 CD 회귀만으로 모두 물리적으로 식별했다고 주장하지 않는다.

중심의 독립 유한차분 확인:

$$
S_E={C(E_0+h_E,F_0)-C(E_0-h_E,F_0)\over2h_E},
\quad K_F={C(E_0,F_0+h_F)-2C(E_0,F_0)+C(E_0,F_0-h_F)\over h_F^2}.
$$

S_E: nm/(mJ/cm²), K_F: nm/nm², h_E: mJ/cm², h_F: nm. 기존 모델을 미분하면 중심에서 a10=E0·∂C/∂E, a02=Fs²·(∂²C/∂F²)/2. 서로 다른 dose에서 K_F를 얻으면 a12를 점검할 수 있다. 위 식은 모델에 대한 국소 검증 절차이지 공개 실측 계수표가 아니다. 차분 간격에 따른 절단오차와 계측 불확도를 평가한다. 동일 학습 데이터로 추정한 회귀계수를 또 독립 확인이라고 부르지 않는다.

설계행렬 X_i=(1,d_i,d_i²,f_i,f_i²,d_i f_i²). CD 측정 표준불확도 u_i(nm)를 알면 W=diag(1/u_i²), 정보행렬 XᵀWX. rank=6인지 확인한다. 행렬이 정칙이고 가중회귀의 가정이 성립할 때 â=(XᵀWX)^−1XᵀWy. D-optimal 선택을 할 경우 단위와 스케일에 의존하는 점을 명시하고, 동일 사전 정규화에서 log det(XᵀW*X) 최대화(W*=diag[(u_ref/u_i)^2], 무차원)를 비교한다. u_ref는 고정 참조 불확도 nm. dose가 두 수준뿐이면 1,d,d² 세 열이 선형 종속이어서 m_B의 세 계수를 독립 추정하지 못한다. 이 점은 공개 FEM 행을 통째로 holdout할 때 특히 중요하다.

독립 측정 S_E, K_F, a00…a12의 장비별 공개 신뢰범위, 독립 sensor gain/offset 및 공분산: **not found**. 새로운 공정에 기본 계수를 넣어 실제값처럼 보여주지 않는다.

## 5. (c,d) 이웃 광학 제조의 실제 측정과 수치의 전이 한계

### 5.1 2024년 PBO 패키징용 laser direct imaging

Siyang Liu, Mayukh Nandy, Yanze Wu, Hongbin Yu (2024), IMAPS 발표 *Patterning Fine Pitch L/S on Photosensitive PBO Using Laser Direct Imaging for High-Density Interconnect Applications*. 공개 슬라이드 https://imapsource.org/article/128396.pdf . DUV 투영 광학과는 다른 재료 및 장비지만, 실제 dose–defocus에 따라 출력 linewidth를 측정한 동일한 문제 구조다. 공개 PDF의 텍스트와 추출된 도표를 확인했다. 도표의 직접 스크린샷 호출은 cache miss로 실패하여 픽셀 단위 정밀 판독은 하지 못했다.

| 항목 | 발표 조건·값 | 위치와 의미 |
|---|---|---|
| 재료 | HD8820 PBO, 현상 후 약 2.7 µm | slide 19 |
| 준비·노광 | 9000 rpm/60 s, 120°C/180 s, 405 nm 레이저 | slide 19 |
| 현상 | AZ 300 MIF, 85 s | slide 19 |
| 독립 기준 | 670 nm 레이저로 표면 기준 zero 설정, 양의 방향은 아래 | slide 20 |
| 별도 노광 예시 | dose 100–140 mJ/cm², 5 간격; defocus −6…+6, 2 간격 | slide 20, slide 26의 그래프와 다른 dose 조건 |
| 실측 FEM 유사 그래프 | nominal 5 µm L/S, dose 150,155,160 mJ/cm², defocus −6…+6, 2 간격 | slide 26, 1:1 L/S라면 nominal pitch 10 µm |
| defocus 영향 | 발표자는 linewidth 변화가 5% 미만이라고 요약 | slide 26, 정확한 분모·집계법 not found |
| 다른 단면 예시 | top 4.8 µm, bottom 3.2 µm | slide 25, overdevelopment 사례; FEM 점으로 혼합 금지 |

각 행의 출처: https://imapsource.org/article/128396.pdf (slides 19,20,25,26).

slide 26의 웹 추출 그래프에서 F=0의 폭은 E=150,155,160에 대해 각각 약 5.35,5.40,5.54 µm로 보인다. **그림 판독 후보/미검증**이며 원시표나 출판 저자의 수치 표기가 아니다. CD 축의 범위 약 5.2–5.8, defocus 축의 물리 단위는 직접 확인하지 못했다. 폭을 µm로 가정하면 중앙 차분 S_E≈(5.54−5.35)×1000/(160−150)=19 nm/(mJ/cm²), a10≈155×19=2945 nm이다. 이는 전이 계산을 보여주는 조건부 예시일 뿐 독립 측정 계수로 등록할 수 없다. 원시 표, 축의 정밀 확인, 장비 NA, CD 측정법과 calibration uncertainty: **not found**. 원자료 위치: https://imapsource.org/article/128396.pdf slide 26.

전이: 참조 focus를 별도 측정하고 실제 폭을 가지고 교정하는 구조. 비전이: PBO의 UV 감광 및 현상 민감도, 405 nm 레이저, µm 수준 해상도 및 회귀계수 자체. 같은 공정의 top/bottom CD가 다를 수 있다는 관찰은 관측 정의의 중요성을 보여준다.

### 5.2 2026년 fan-out wafer-level packaging RDL

Jung Won Lee et al. (2026), *Microelectronics* 2(1), 3. https://doi.org/10.3390/microelectronics2010003 ; https://www.mdpi.com/3042-5344/2/1/3 . 검색 노출 원문과 그림/실험 조건을 확인했으나 출판사 전문 직접 열기는 429로 제한되었다.

**실측 보고:** broadband 300–500 nm, dose 90–300 mJ/cm², focus offset ±5 µm, soft bake 90–130°C 및 60–180 s를 탐색한다. Figure 4–6에서 조건 A–H 및 패턴 치수, Figure 6에서 space와 width의 측정이 나타난다. 목표 2.0±0.5 µm의 line/space 조건(±25%, n=8 표기)이 사용된다. 이 ±0.5 µm는 공정 목표·판정 폭이지 계측기의 표준불확도가 아니다. Figure 7의 두께 측정기 resolution 10 nm 역시 linewidth uncertainty가 아니다. 실제 조건별 완전한 (E,F,p,NA,CD,u_CD) 원시표, 개별 표본의 측정 불확도 및 공정창의 계수 범위: **not found**. 근거 및 위치: 위 DOI, Figures 4–7.

전이: bake와 현상 등 상태 변수는 단순 회귀계수의 변화로 숨기지 말고 실험 레시피 ID에 넣으며, 다른 bake 조건을 포함한 일반화는 별도로 검증한다. 비전이: 광원 및 resist/패키징 조건에 의존하는 수치 범위.

### 5.3 계수·측정 조건 등록 판단

| 사례 | 공개 계수/관측 범위 | 측정 조건/출처 | 독립 계수로서의 평가 |
|---|---|---|---|
| Zhao et al. 2026 DMD | k1=0.61, k2=0.59; DOF 약 1–4 µm (세 목표 feature) | NA 0.35/0.5, 광학 초점 교정, https://doi.org/10.1016/j.optlastec.2026.115940 | 특정 장비의 유효계수; DUV 전이 불가; 원시표·불확도 not found |
| Liu et al. 2024 PBO | dose 150–160 mJ/cm², defocus 변화의 폭 영향 <5% 보고 | 405 nm, 5 µm L/S, https://imapsource.org/article/128396.pdf slide 26 | 실제 측정 범위이나 계수·정확한 분모 not found |
| Lee et al. 2026 RDL | dose 90–300 mJ/cm², focus ±5 µm | broadband, bake 변화, https://doi.org/10.3390/microelectronics2010003 | 탐색 영역이지 검증된 모델의 유효영역 아님 |
| 산업용 DUV a00…a12 | not found | 기존 자료는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S103/webgpt.md | 다른 장비에서 얻은 값으로 대체 금지 |

**제안: 적용영역 제한.** 훈련점의 좌표 범위에 있다는 사실만으로 공정 모델이 유효하다고 승인하지 않는다. 레시피와 계측 정의가 일치하고, 실제 인쇄되는 영역이며, 검증된 격자/보간 영역 안에 있고, 사전 설정 오차 기준을 만족한 경우에만 유효하다. no-print나 bridged를 음수 CD를 0으로 clipping한 결과로 치환하지 않는다. 알려진 인쇄 실패는 null CD와 상태값으로, 미검증 영역은 prediction unavailable로 표시한다. 대규모 defocus 및 레시피 변경에 대한 일반화 한계: not found. 방법론: NASA STD 7009B https://standards.nasa.gov/node/263 .

## 6. 적층제조의 검증 데이터 패키지와 다충실도 모델 (2022–2025)

### 6.1 실제 독립 치수와 불확도를 공개한 NIST AM Bench

Jordan S. Weaver, David Deisenroth, Sergey Mekhontsev, Brandon M. Lane, Lyle E. Levine, Ho Yeung (2024), *Integrating Materials and Manufacturing Innovation* 13, 363–379. https://doi.org/10.1007/s40192-024-00355-5 ; NIST PDF https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=957295 ; 공개 HTML https://pmc.ncbi.nlm.nih.gov/articles/PMC11187816/ . 원문 Table 4와 Table 7의 측정 수치와 불확도 텍스트를 확인했다(스크린샷 요청 cache miss). **실측:** IN718 bare plate, 7 조건, 조건당 3회, laser power P, scan speed v, beam diameter D4σ를 입력으로 단면 melt-pool width와 depth를 비교한다.

| Case | P (W) | v (mm/s) | D4σ (µm) | 평균 폭 (µm) | 폭 U, k=2 (µm) | 평균 깊이 (µm) | 깊이 U, k=2 (µm) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 285 | 960 | 67 | 136.3 | 6.2 | 139.7 | 14.1 |
| 1.1 | 285 | 960 | 49 | 106.2 | 5.5 | 227.2 | 22.9 |
| 1.2 | 285 | 960 | 82 | 141.7 | 6.0 | 102.4 | 10.4 |
| 2.1 | 285 | 1200 | 67 | 112.9 | 4.9 | 109.7 | 11.2 |
| 2.2 | 285 | 800 | 67 | 156.1 | 7.7 | 176.5 | 17.9 |

출처: https://doi.org/10.1007/s40192-024-00355-5 Table 4. Table 7의 case 0 폭에 대한 combined standard uncertainty 3.09 µm, expanded uncertainty 6.17 µm (k=2). U는 확장불확도이며 반복 관측치의 단순 표준편차와 동일하지 않다. 측정 장비의 resolution 하나만 불확도라고 쓰지 않고 여러 성분을 합치는 예다.

이 연구의 volumetric energy density 식의 한 형태는 VED_σ=P/(vσ²), σ=D4σ/4. P=J/s, v=mm/s, σ=mm일 때 VED=J/mm³. 보고서에서는 이 파라미터가 melt-pool depth와 관계를 보이나 width와는 일관된 관계를 보이지 않는다는 점이 중요하다. 여러 scan track과 pad에서는 열축적도 문제다. 출처: 동일 논문, https://pmc.ncbi.nlm.nih.gov/articles/PMC11187816/ . DUV의 dose를 이 식으로 변환하는 것이 아니라, 같은 스칼라 에너지 값으로 서로 다른 상태 변화를 대표할 수 있는지 독립 확인하는 교훈을 가져온다.

### 6.2 원시 파일과 검증 방식

NIST AM Bench는 다음 링크로 challenge 및 물리 측정 자료를 제공한다. 표의 실제 데이터 배포 URL은 논문과 공식 카탈로그를 확인한 것이며 이번 조사에서 바이너리 XLSX/TIFF를 내려받아 계산한 것은 아니다.

| 원시 자료 또는 메타데이터 | 위치 |
|---|---|
| 2022 melt-pool cross section 및 측정 결과 | https://doi.org/10.18434/mds2-2718 |
| 공식 카탈로그 | https://data.nist.gov/od/id/mds2-2718 |
| README | https://data.nist.gov/od/ds/mds2-2718/2718_README.txt |
| 측정 결과 XLSX (배포 위치) | https://data.nist.gov/od/ds/ark:/88434/mds2-2718/AMB2022-718-SH1-MeltPool_Cross-Section_Measurement_Results.xlsx |
| 실제 단면 TIFF 예 | https://data.nist.gov/od/ds/ark:/88434/mds2-2718/Single_Track_Cross_Sections/AMB2022-718-SH1-BP1-P3-L1.2-1.tif |
| scan history 자료 | https://doi.org/10.18434/mds2-2716 |
| challenge 문제와 측정 참조 | https://www.nist.gov/ambench/am-bench-2022-measurements-and-challenge-problems |
| challenge 결과 | https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results |
| 2025 관련 data 안내 | https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance ; https://doi.org/10.18434/mds2-3707 |

전이: 재료, 입력 이력, 측정 이미지, 독립 uncertainty budget, 정답 테이블, blind challenge의 제출·평가 구분을 연구 라이브러리의 필수 필드로 삼는다. 비전이: 금속의 용융 폭·깊이 계수 및 µm 오차 범위. S103에서 동일 수준의 실제 DUV 데이터 패키지: not found.

### 6.3 Multi-fidelity surrogate

Menon, Mondal, Basak (2022), *Materials* 15(8), 2902, https://doi.org/10.3390/ma15082902 ; 공개 초록 https://pubmed.ncbi.nlm.nih.gov/35454595/ . **연구/계산:** laser directed energy deposition의 Eagar–Tsai 해석 모델과 Netfabb finite-element 계산을 GP 기반 multi-fidelity surrogate로 결합하여 melt-pool depth의 공정창을 만든다. 공개 초록으로 확인했으며 전문 직접 접근 제약으로 상세 학습/실측 오차 수치는 인용하지 않는다.

**제안:** 저비용 모델 m_B, 상세 optical/resist simulation C_H 및 실물 C_M을 구분한다.

$$
C_H(x)=\rho m_B(x)+\delta_H(x),\quad C_M(x)=C_H(x)+\delta_M(x)+\epsilon .
$$

ρ 무차원, 모든 C, δ, ε는 nm. δ_H는 저·고충실도 계산 차이, δ_M은 상세 계산과 실물의 차이, ε는 측정 오차. 데이터가 충분할 때만 각각 식별한다. GP 잔차의 예측 평균과 잠재분산은

$$
\mu_\delta(x_*)=k_*^T(K+\Sigma_\epsilon)^{-1}r,\quad
s_\delta^2(x_*)=k(x_*,x_*)-k_*^T(K+\Sigma_\epsilon)^{-1}k_* .
$$

r은 잔차 벡터(nm), K 및 k_*는 covariance(nm²), Σε 측정 covariance(nm²), s²는 nm². 모델 가정이 맞을 때의 예측 불확도이며 실물 정확도 보장이 아니다. 서로 같은 원본 데이터에서 파생된 점을 독립 정보처럼 합산하지 않는다. 기존 m_B 대비 복잡한 모델의 우월성은 동일 held-out 실제 데이터에서 입증해야 한다. S103 실측 기반 multi-fidelity 비교 성과: not found. 식별 문제 근거 https://doi.org/10.1088/0266-5611/30/11/114007 .

## 7. 운영연구와 ML의 2021–2026년 발전: 경계 학습과 안전한 선택

### 7.1 절삭 안정성 지도를 이용한 경계 중심 실험설계 (2022)

Karandikar, Chaudhuri, Smith, Schmitz, Willcox (2022), *Manufacturing Letters* 34, 87–92, https://doi.org/10.1016/j.mfglet.2022.09.001 ; 공개 저자본 https://mtrc.utk.edu/wp-content/uploads/sites/45/2022/10/Entropy-Sigma.pdf . p.89 Eq. 1–3과 Table 1을 확인했다. **연구/계산:** 절삭의 안정/불안정 경계 근처에서 GP의 분류 불확실성과 σ를 곱한 acquisition을 사용한다.

| 계산 반복 수 | Entropy-Sigma 정확도 (%) | EFF (%) | LHS (%) |
|---|---:|---:|---:|
| 50 | 92.23 | 93.65 | 87.32 |
| 100 | 95.60 | 94.66 | 91.10 |
| 200 | 97.57 | 97.52 | 94.00 |

출처: 위 논문 Table 1. 분모는 참조 격자의 분류점 수이며 **계산 안정성 지도**에 대한 정확도다. LHS는 100 반복의 평균으로 제시된다. 실제 제조 수율, DUV CD RMSE 및 미래 장비 정확도로 해석하지 않는다.

**제안:** DUV에 맞게 양측 CD 경계를 둔다. GP에서 C|x∼N(μ,s²), L,U는 하한/상한 nm, Φ는 표준정규 CDF. s>0일 때

$$
p_1=\Phi((L-\mu)/s),\quad p_3=1-\Phi((U-\mu)/s),\quad p_2=1-p_1-p_3,
$$
$$
H=-\sum_{j=1}^3p_j\ln p_j,\qquad
x_{\rm next}=\arg\max_{x\in D_{\rm safe}}\frac{H(x)s_{\rm epi}(x)}{c_{\rm test}(x)}.
$$

p_j 무차원, H는 natural logarithm의 entropy(nat; 0 ln 0=0), s_epi는 모델 epistemic uncertainty nm, c_test는 양의 실험 비용(예: 장비 분). acquisition 단위 nm·nat/분. D_safe는 실제 장비 한계와 실험 승인으로 제한된 영역이다. 실제 no-print는 별도의 상태 분류로 다룬다. 균일 격자와 순차 DOE를 같은 실험수 또는 비용 예산으로 비교하고, 독립 경계 확인 실험을 남긴다. GP 분산이 낮다는 이유만으로 위험한 영역을 탐색하지 않는다. 구체적인 DUV 실험 절약률: not found.

### 7.2 불확도 구간의 외부 교정과 conformal prediction

Angelopoulos & Bates (2021 arXiv; 2023), *Foundations and Trends in Machine Learning* 16(4), 494–591. https://arxiv.org/abs/2107.07511 ; https://doi.org/10.1561/2200000101 . **확립:** exchangeability 등 조건에서 split conformal은 marginal prediction coverage를 유한 표본으로 교정한다. 모든 입력점의 조건부 coverage나 공정 drift 안전성을 보장하는 것은 아니다.

**제안/식:** 학습에 쓰지 않은 n_cal개의 교정 관측값에 대해 r_i=|C_i−m̂(x_i)| (nm). r_(k)는 오름차순 k번째 값이고

$$
k=\lceil(n_{\rm cal}+1)(1-\alpha)\rceil,\quad
q=r_{(k)},\quad I(x)=[\hat m(x)-q,\hat m(x)+q].
$$

α는 허용 marginal miscoverage(무차원), q는 nm. k>n_cal이면 유한 구간을 만들 수 없으므로 q=∞로 둔다. 95% 목표에서 유한 q를 얻으려면 n_cal≥19 (식에서 유도)이며 이것은 충분한 공정 검증 표본수라는 뜻이 아니다. 같은 웨이퍼의 다수 field를 exchangeable 독립 단위라고 자동 가정하지 않는다. 목적에 맞는 wafer/lot 단위 교정을 설계한다. 입력이 적응적으로 선택되거나 재료가 변경되면 별도 재교정과 검증이 필요하다.

Stanton, Maddox, Wilson (2023), *AISTATS*, PMLR 206, 959–986, https://proceedings.mlr.press/v206/stanton23a.html . PDF p.3 확인. **연구:** Bayesian optimization에 conformal prediction을 적용한다. Zhang, Park, Simeone (2024), *IEEE Journal of Selected Topics in Signal Processing*, https://doi.org/10.1109/JSTSP.2024.3422825 ; 공개 연구기관 레코드 https://kclpure.kcl.ac.uk/portal/en/publications/bayesian-optimization-with-formal-safety-guarantees-via-online-co/ . 온라인 conformal을 안전 제약 BO와 결합하되 제어된 비영(0이 아닌) 위반률을 허용하는 설정이다. 절대 위반 불가한 장비 안전 제약을 대체할 수 없다.

전이: 기하학적으로 예측된 W_CD와 별도로 I(x)⊆[L,U]인 불확도 포함 창을 운영 후보로 관리한다. 비전이: 임의의 실측 변동과 out-of-distribution 조건까지 자동 안전하다는 주장. DUV에서 이 접근의 실제 coverage·비용 절감 결과: not found.

### 7.3 대규모 lithography AI 벤치마크의 성격

Zheng, Yang, Zhu, Yu, Wong (2023), *NeurIPS 36*, LithoBench, https://papers.nips.cc/paper/2023/hash/604b9fa9e1c16284e6517d923cf9ff20-Abstract-Datasets_and_Benchmarks.html . **계산 데이터:** 120,000개 이상 layout tiles와 계산 리소그래피/ILT 벤치마크. He, Wang, Wang, Wu, He, Yu, Yu, Geng (2025), *NeurIPS 38*, LithoSim, https://papers.nips.cc/paper_files/paper/2025/hash/e6f1c64aa72e867b6dc54e87d1d196c8-Abstract-Datasets_and_Benchmarks_Track.html ; https://dw-hongquan.github.io/LithoSim ; 공개 데이터 https://huggingface.co/datasets/grandiflorum/LithoSim . 400만 개 이상 계산 입출력 쌍, 다양한 조명/마스크/OPC/공정창 등을 다루는 계산 참조 데이터라고 보고한다.

**전이:** 고충실도 참조 계산에 대한 빠른 근사 검증, geometry 단위 테스트, 모델 형식 비교. **비전이:** 데이터 크기 또는 계산 참조에 대한 정합이 독립 실물 CD 정확도나 계측 추적성을 보장한다는 해석. 각 장비의 실제 도달 dose/focus와 CD-SEM 원시 uncertainty를 연결한 실측 자료로서는 **not found**. 데이터셋 전체를 내려받아 실행하거나 학습을 재현하지 않았다.

### 7.4 비용과 제어의 목적함수를 따로 둔다

**제안:** 공정 레버 선택은 모델 검증 이후의 별도 결정이다. c_E=노광량 단위당 비용(원/(mJ/cm²)), c_T=시간당 비용(원/s), t(x)=처리시간(s), c_S=폐기/재작업 단위당 기대 비용(원), p_bad(x)=제품 단위 불량확률(무차원)이라 두면 예를 들어

$$
\min_{x\in D_{\rm approved}} c_E E+c_Tt(x)+c_S p_{\rm bad}(x)
\quad {\rm s.t.}\quad
\Pr\{L\le C(x,z)\le U,\ {\rm print\_ok}=1\}\ge1-\beta .
$$

각 항은 동일 웨이퍼 또는 lot 기준 원, β는 사전 승인 실패 위험. 스캔 영역과 생산 단위가 다르면 비용 환산 및 불량확률 분모를 일치시킨다. 이 목적함수는 경제학·제약 최적화의 구조를 차용한 것이며 비용이나 β의 실제 수치는 not found. 근거: 제약 공정의 recourse https://doi.org/10.1016/j.ejpb.2023.12.008 ; 불확도 최적화 https://proceedings.mlr.press/v206/stanton23a.html . 창 경계의 정확성과 경제적 운영점의 효용을 따로 평가한다.

## 8. (e) held-out 검증 설계: 재현 시험과 실제 블라인드 시험 구분

### 8.1 시험 단계와 입력 이력

**제안**: 아래는 실제 결과가 아니라 시험 실행 명세이다. NIST AM Bench의 측정·challenge 분리(https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results), NASA의 intended-use 기반 검증(https://standards.nasa.gov/node/263)에서 차용했다.

| 단계 | 입력 | 관측/판정 | 한계 |
|---|---|---|---|
| H0 코드 | 인위적 일정 q와 F; 동일 조건에서 시간 분할 및 저장 복원 | 적산 E, CD 값의 동일성, event 경계 | 실측 타당성 아님 |
| H1 공개 이웃 분야 | PBO slide 26의 F=+2 열 보류, 나머지 세 dose 수준을 학습; 좌표/단위 확인 후 실행 | 실측 또는 검증된 그림 판독 CD와 예측의 차이 | 이미 공개된 결과라 진정한 블라인드 아님; 원시값·u_CD not found |
| H2 DUV 정적 | 훈련과 별개 wafer/lot, 사전 고정 E,F,p,NA, 레시피 | ADI CD 및 print state | 실제 교정 및 데이터 확보 전 미실행 |
| H3 DUV 동적 | 총 E 동일, 일정 F와 ±h 변동 F의 짝 | CD의 차이 및 불확도 | 동일 평균 초점 가정의 검증; 실측 이력 not found |

H1에서 가운데 dose 행을 통째로 보류하면 남은 두 dose로 6계수 모델의 d²까지 식별할 수 없다. 대신 전체 focus 열을 보류하고 3 dose 수준을 유지하며 rank를 실제로 점검한다. 도표 데이터가 정확하지 않으면 H1은 수치 승인하지 않는다. 참조: https://imapsource.org/article/128396.pdf slide 26. 그림 판독의 불확도를 CD 계측 불확도와 별도 항으로 둔다.

### 8.2 H2의 재현 가능한 구체 예시

기존 S103에 이미 소개된 Robertson et al. (2002), SPIE 4690, https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf 의 248 nm KrF, NA=0.63, pitch 338 nm, nominal linewidth 130 nm의 조건을 재현 후보로만 사용한다. 새 조사에서는 이 고전 FEM 자체를 재정리하지 않는다. 원 논문의 실측치가 아래 검증점에 있다는 뜻이 아니다.

**사전 등록할 시험 명세(모든 수치는 제안):**

- 고정: λ=248 nm, NA=0.63, p=338 nm, nominal CD=130 nm, 실제 확보한 동일 마스크 및 UV113/AR2 레시피/PEB/현상 조건. E0=15.5 mJ/cm², F0=300 nm, Fs=200 nm를 정규화 기준 예시로 둔다. 초점의 실제 기준·부호는 해당 장비 교정으로 확인한다.
- 훈련: E={14.5,15.5,16.5} mJ/cm² × F={100,300,500} nm 격자와 반복 측정. 9개의 서로 다른 설계점에서 rank≥6 및 반복으로 lack of fit을 검사한다. 독립 dose/focus calibration, 측정법 uncertainty budget을 확보한 뒤 계수 추정.
- 별도의 교정 웨이퍼: 중심차분으로 S_E와 K_F 확인, 필요하면 잔차 구간을 교정. 이 웨이퍼는 학습, test와 분리하고 교환 가능성을 따로 평가.
- **블라인드 holdout:** E={14.75,15.25,15.75,16.25} mJ/cm² × F={150,250,350,450} nm. 웨이퍼 3장에 16점씩 총 48 field 관측 계획. 같은 wafer 내 관측이 독립이라고 가정하지 않는다. 무작위화/블로킹, field 위치와 실제 입력 로그를 사전 고정한다.
- 입력 이력 예: q=10 mW/cm² 일정한 *가상* 노광에서 E=15.75 mJ/cm²까지 t=1.575 s, F=350 nm 일정. 현상 완료 시 CD 출력. 실제 장비의 q(t), F(t), pulse/scanning 이력은 측정해야 하며 현재 not found. 가상 입력은 H0 코드 검증에만 사용.
- 예측: m_B의 a와 메타데이터를 freeze, 모든 보류 점의 예측 CD(nm) 또는 unavailable/print-state와 불확도를 해시·버전과 함께 기록. 측정 담당자는 결과를 감춘 채 reference CD와 uncertainty를 수집. 이후 일괄 비교. 새로운 독립 웨이퍼와 입력 로그는 아직 확보되지 않았고 **실행 결과: not found**.

### 8.3 수치 오차, 분모, 불량 판정 및 불확도

예측값 Ĉ_i, 실측 C_i, 사전 등록된 유효 CD 쌍의 수 N. 단위는 nm.

$$
e_i=\hat C_i-C_i,\quad
MAE={1\over N}\sum_i|e_i|,\quad
RMSE=\sqrt{{1\over N}\sum_i e_i^2},\quad
Bias={1\over N}\sum_i e_i .
$$

max error=max_i|e_i| (nm). N을 실제 성공적으로 인쇄·측정된 쌍으로 제한했다면 계획 수 N_plan, 인쇄 실패, 계측 불능, 모델 unavailable 수를 동시에 표시한다. 불편한 점을 빼서 RMSE만 좋게 만들지 않는다.

공정창 분류에서 FP=예측 pass이면서 실제 fail인 수. FPR_fail=FP/N_actual_fail(실제 fail이 분모), bad recommendation rate=FP/N_predicted_pass(예측 pass가 분모). 분모가 0이면 not applicable, 0%라고 표시하지 않는다. coverage=구간이 존재하고 그 안에 실제 CD가 포함된 수/유효 구간-실측 쌍 수. use coverage=예측을 낸 수/N_plan. 동일 EL에서의 DOF 차이는 nm, 동일 DOF에서의 EL 차이는 percentage points. 위 지표는 프로젝트 제안 정의이며 분류와 치수 오차를 별도로 판정한다.

불확도 전파의 일차 근사:

$$
u_{\rm pred}^2=J_a\Sigma_aJ_a^T+J_x\Sigma_xJ_x^T+u_{\rm discrep}^2,
\quad u_{\rm cmp}^2=u_{\rm pred}^2+u_{\rm ref}^2-2\,{\rm Cov}(\hat C,C_{\rm ref}) .
$$

J는 CD의 해당 계수 또는 입력 민감도, Σ는 공분산(해당 단위의 곱), u는 표준불확도 nm, covariance는 nm². 선형 근사, 모델 불일치 성분과 교정 오차 등의 중복 계상 방지 및 필요한 교차공분산을 고려한다. 예측과 reference가 공통 calibration에 의존하지 않음을 확인한 경우에만 마지막 covariance=0으로 둔다. 실제 S103의 성분별 u 및 상관은 not found. AM Bench 불확도 예시 https://doi.org/10.1007/s40192-024-00355-5 ; 적합성 결정 원리 JCGM 106:2012 https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf .

### 8.4 결과를 보기 전에 허용치를 정하는 법

제품의 설계 목표 C0 및 실제 허용 [L,U]가 먼저 있어야 한다. B=min(C0−L,U−C0), 단위 nm. 모델에 배정하는 비율 η를 결정하고 T_model=ηB로 정한다. 예를 들어 가상의 C0=130 nm, ±10% 규격이면 B=13 nm, η=0.25 선택 시 T_model=3.25 nm. 이것은 산업의 합의 수치가 아니라 **예시로 결정한 시험 예산**이다. 실제 제품 규격, downstream sensitivity, 손실 및 모델 몫: not found.

사전 판정 계약 예: 보류 시험의 RMSE≤3.25 nm와 max|e_i|≤3.25 nm를 함께 요구한다. 비교의 불확도까지 여유에 넣으려면 별도 보수적 조건 |e_i|+k u_cmp,i≤T_model을 적용한다(k는 coverage factor, 예시 2, 자동 95% 보장 아님). 어떤 판정 규칙을 쓸지는 시험 전 선택하고 나중에 완화하지 않는다. reference 불확도 자체가 예산을 소진하면 측정법을 개선하거나 사용 목적을 재협의한다. 이 방법의 근거: JCGM 106 https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf ; NASA https://standards.nasa.gov/node/263 .

FP=0 조건을 추가하더라도 미래 FP 확률이 0이라는 보장은 없다. **유도:** n개의 독립 Bernoulli 시험에서 사건 0건, 단측 1−γ 신뢰상한은 p_U=1−γ^(1/n) (P(0건)=(1−p)^n). γ=0.05, n=48이면 상한 약 6.05%; p_U≤1%이려면 독립 시험 n≥299. 실제 48 field의 독립성은 성립한다고 볼 수 없으므로 이 계산을 그대로 적용하지 않는다. lot/wafer 그룹의 위험 분모와 독립성, 필요 표본수를 먼저 설계한다. 이는 수학 예시이며 제조기에서 측정된 실패율이 아니다.

## 9. 2024–2026 항공우주 모델 신뢰성 지침의 전이

NASA (2024), NASA-STD-7009B, *Standard for Models and Simulations*, https://standards.nasa.gov/node/263 ; 공개 원문 https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf . **확립된 표준:** 모델·시뮬레이션의 신뢰성 관리, verification/validation과 intended use를 구분하여 판단하는 체계. NASA handbook B (2026-02-03 표기), https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; 공식 제공 PDF https://standards.nasa.gov/system/files/tmp/NASA-HDBK-7009B_Final%2002-03-2026.pdf . 주의: 공식 페이지의 active 표기 및 해당 PDF 내부 p.148의 DRAFT 표기가 공존함을 확인했다. 따라서 handbook의 내부 버전 상태를 확정적으로 단정하지 않고, 현행 STD-7009B를 주요 근거로 둔다.

**제안: 라이브러리의 상태를 한 줄짜리 verified로 통합하지 않는다.**

| 상태 | 요구 증거 | 승인 범위 |
|---|---|---|
| implemented | 코드 및 단위, 시간 단계, 저장복원 검산 | 구현·재현 가능 |
| numerically_compared | 고충실도 계산 참조와 비교 | 계산 근사의 정확성만 |
| calibrated | 실제 측정과 계수, 조건 및 오차 | 데이터 내 교정 |
| validated_static | 독립 실물 정적 FEM 사전 판정 통과 | 지정 recipe/domain |
| validated_dynamic | 독립 입력 이력 및 결과 검증 | 해당 이력 범위 |
| approved_decision_use | 사용 목적별 규격, 오차·위험 예산, 제어기 제약과 경제 기준 | 해당 의사결정 목적 |
| suspended | 장비·재료 변경, drift, 검증영역 밖 | 재측정 필요 |

각 레코드에는 measured input 및 commanded input, 관측량과 측정 정의·단위, recipe ID, 재료/장비/광학 조건, 원시 측정과 센서 calibration, 계수 출처(독립 물성/유효 회귀/가정), model version, support region, validation split, intended use, acceptance rule, error/uncertainty budget, 원자료 URL 및 해시, 실패 상태와 재검증 사유를 저장한다. 새 레시피나 drift 발생 시 기존 모델 정확도의 자동 승계를 금지한다. 이는 프로젝트 설계 제안이다.

## 10. 2021–2026년 동향의 종합 및 남은 한계

| 발전 | 근거가 지지하는 수준 | 아직 지지하지 않는 주장 |
|---|---|---|
| 2022 경계 중심 active learning | 절삭 계산지도에서 참조 격자 분류 개선 | DUV 실험수 절약 보장 |
| 2022 다충실도 GP | L-DED 계산 모델 결합 | DUV 물성/실물 검증 대체 |
| 2023–2025 lithography AI data | 대규모 계산 레퍼런스와 geometry 검증 | 독립 실측 CD accuracy |
| 2023–2024 conformal/안전 BO | 조건부 가정하의 marginal risk 및 최적화 방법 | 절대 무위반 및 OOD 보장 |
| 2024 AM Bench | 실제 치수·불확도와 원자료 검증 패키지 | 금속 용융계수 전이 |
| 2024–2026 PBO/RDL/DMD | 이웃 광학의 dose–focus–치수 관계 | 현대 DUV 보편 계수 |
| 2024–2026 NASA | 목적별 신뢰성 분리 | 모든 레시피의 정확성 승인 |

근거: 각 항목의 원문은 §§3–9 및 마지막 표에 명시되어 있다.

확인하지 못한 것: ① 동일 산업용 DUV 장비의 독립 계수 범위와 실제 입력–출력 원시 표 및 계측 불확도, ② 이웃 광학 사례의 완전한 FEM CSV, ③ DMD/RDL 전문과 PBO 그림의 정밀 판독, ④ 실제 제약·경제비용·공정 위험 허용치, ⑤ 실제 held-out 성능 및 동적 focus 이력 검증: 모두 **not found** 또는 미실행이다. 일부 PDF 스크린샷 및 출판사 전문 접근이 실패했고 AM Bench 바이너리 자료와 LithoSim 전체 데이터는 다운로드·재현하지 않았다. 특히 PBO 그림에서 얻은 수치는 판독 후보일 뿐 채택할 수 없다.

채택 순서(제안): 기존 m_B 및 단위/영역 계약 → 독립 dose/focus/CD 교정 → 반복 DOE 및 rank 검사 → 공개 데이터의 코드 재현 → 실제 독립 holdout → 계측 불확도와 경계 오차를 반영한 공정창 → 별도 제어·경제 정책 승인. 모델 고도화는 독립 오류 분석에서 필요성이 밝혀질 때만 선택한다.

## 11. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 근거 URL |
|---|---|
| 명령값과 실제 입력 이력·focus reference를 구분 | https://doi.org/10.31399/asm.hb.v24A.a0006955 ; https://imapsource.org/article/128396.pdf |
| 6계수 우선, 비교 RSM 및 독립 반복·식별성 검사 | https://www.itl.nist.gov/div898/handbook/pri/section5/pri5314.htm ; https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd446.htm ; https://doi.org/10.1088/0266-5611/30/11/114007 |
| 광학 유효계수와 실제 창의 차이, bake 등 레시피별 영역 제한 | https://doi.org/10.1016/j.optlastec.2026.115940 ; https://doi.org/10.3390/microelectronics2010003 |
| 정적 창과 실제 조정 가능한 창 및 계측 영역을 분리 | https://doi.org/10.1016/j.ejpb.2023.12.008 ; https://database.ich.org/sites/default/files/ICH_Q14_Guideline_2023_1116_1.pdf |
| 고·저충실도 계산과 물리실험을 별도 증거 층으로 저장 | https://doi.org/10.3390/ma15082902 ; https://papers.nips.cc/paper_files/paper/2025/hash/e6f1c64aa72e867b6dc54e87d1d196c8-Abstract-Datasets_and_Benchmarks_Track.html |
| 경계 불확실성이 큰 점을 추가 측정, 비용 대비 비교 | https://doi.org/10.1016/j.mfglet.2022.09.001 |
| prediction interval을 실측으로 별도 교정, 위반 불가 제약 유지 | https://doi.org/10.1561/2200000101 ; https://proceedings.mlr.press/v206/stanton23a.html ; https://doi.org/10.1109/JSTSP.2024.3422825 |
| 실제 입력·측정 원시 이미지·치수·uncertainty budget을 함께 보관 | https://doi.org/10.1007/s40192-024-00355-5 ; https://doi.org/10.18434/mds2-2718 ; https://doi.org/10.18434/mds2-2716 |
| 독립 wafer/lot holdout, 허용치 사전 고정, 코드/실측/사용 승인 분리 | https://standards.nasa.gov/node/263 ; https://www.nist.gov/ambench/am-bench-2022-measurements-and-challenge-problems ; https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf |
