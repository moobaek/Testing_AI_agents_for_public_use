---
id: S111-webgpt-adjacent
question_id: S111
domain: semiconductor-processes
source: webgpt-adjacent
title: 평탄화 제거율과 슬러리 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CMP 행의 공정 모델·실측 연결 한계
---
# S111 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S111 연구보고서 — 이웃 분야와 2021–2026년 동향에서 가져오는 CMP 축약 모델의 식별·공간화·검증 방법

조사일: 2026-11-29. 일반 웹 검색 및 공개 원문/공식 문서 조사. Deep Research 미사용.

## 0. 범위와 핵심 판정

기존 일반 조사 보고서인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S111/webgpt.md (읽은 blob SHA 38364ee977cf7732ed065b29e7afc8ed721d5727)를 GitHub 플러그인으로 읽었다. 기존 보고서는 Preston형 제거율, 유량 포화 후보, Cu 실측표, 시간상수·질량수지, CMP 공간 프로파일, 유량 적산 및 검증 계획을 이미 다룬다. 이 문서는 이를 다시 조사하거나 기존 판정을 덮어쓰지 않는다. 그 대신 광학 정밀 연마, 기계 윤활, 절삭·연삭, 약동학·시스템 생물학, 통계·제어·최적화, 의료·항공우주 시뮬레이션 신뢰성 및 최근 CMP 가상계측의 접근을 검토한다. 아래 추가 문헌은 기존 보고서에 수록되지 않은 자료를 우선했다.

**결론: 기존 축약식은 유지하되, (1) 공급량과 접촉부 가용도를 별도로 식별하고, (2) 공간 제거를 저차원 영향행렬로 일반화하고, (3) 압력·속도·유량의 상호작용을 반증하는 교정 시험을 설계하며, (4) 출력별 검증 범위와 사전 판정 계약을 자산화하라.** 특정 CMP 장비의 경험계수를 광학 유리·베어링·연삭에서 빌려오는 것은 기각한다. 최근 ML은 물리모델을 대체하기보다 독립 관측·드리프트 감시 및 잔차 추정에 제한적으로 활용한다. 근거: 광학 연마의 영향함수 https://doi.org/10.1364/AO.476547 ; 공급 부족 시 윤활체제 변화 https://doi.org/10.1016/j.triboint.2025.110940 ; 최소 식별 실험설계 https://www.nature.com/articles/s41540-023-00325-1 ; 생산 CMP 가상계측 https://link.springer.com/article/10.1007/s10845-025-02753-8 ; NASA의 검증 영역 관리 https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .

| 이웃 분야 | 유사 문제 | 전이할 것 | 전이 금지 |
|---|---|---|---|
| 광학 CCOS/IBF | 제거 위치와 제거량의 예측·역설계 | 측정한 단위 영향함수, 비음수 체류시간, 좌표와 경계 마스크 | 이온빔 제거 기작, 유리 연마 계수 |
| 구름 베어링 EHL | 공급 부족, 유체막, 재충전 | 독립 tracer/유체막 관측, 공급-수요 비, 체제 구분 | EHL 막 두께 식이나 마찰계수로 웨이퍼 제거율 계산 |
| 연삭 MQL | 노즐 공급량과 가공점 실제 유입량의 차이 | 공급 효율 측정, 냉각/윤활/소비 분리 | 절삭 깊이·최적 냉각제 농도·유량 직접 복사 |
| 약동학·통계 | 숨은 상태의 계수 식별 | profile likelihood, 최소 정보성 실험 | 생체 반응계수나 표본 수 복사 |
| 통계적 학습·공정 제어 | 센서 이력으로 출력·불확도 예측 | 시간순 검증, 잔차 학습, 재교정 | SHAP 인과해석, 임의 외삽 |
| 항공우주·의료 V&V | 시뮬레이션을 의사결정 근거로 사용 | 용도별 신뢰성, 사전 합격 계약, 출력별 검증 영역 | 규제 적합성을 주장하거나 단일 점수로 정확도 인증 |

표는 본 보고서의 전이 판단이다. 문헌 근거: https://doi.org/10.37188/lam.2024.021 ; https://doi.org/10.3901/JME.2024.03.203 ; https://doi.org/10.3390/app132111664 ; https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1214/23-AOS2276 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-in-medical-device-submissions .

### 0.1 증거 표기 및 전제

- [확립] 정의·수학적 관계 또는 특정 연구에서 보고된 관측. 특정 실험에서 확립되었다고 하여 다른 산업에 일반화하지 않는다.
- [관행] 해당 분야에서 사용하는 접근, 법칙이나 공통 규격이라는 뜻이 아니다.
- [조건부/논쟁] 가정·장비·재료에 의존하거나 서로 다른 원인이 관측에 얽힌 주장.
- [제안] 이번 문서의 전이 설계, 도출식 및 합격 규칙. 출처는 접근법의 근거이며 식이 그 논문에 그대로 제시되었다는 뜻이 아니다.
- not found = 이번 공개 웹 조사에서 요구 수준의 근거를 확인하지 못했다는 뜻. 자료가 존재하지 않는다는 선언이 아니다.

단일 blanket 막, 회전식 CMP, 물리시간 초 단위, 실측 가능한 레시피 이력, 고정된 막/슬러리/패드 조합을 시작점으로 가정한다. 기존 공장 맵에 CMP가 이미 구현되었다고 가정하지 않는다. 장비, 실제 운전 한계, 제품 두께 공차 및 비용 단가는 제공되지 않아 기호로 둔다. 공통 엔진은 물리시간, 단위, 상태 저장과 복원을 관리한다는 프로젝트 전제에 맞추되, 이번 조사는 코드를 실행하거나 실제 계측을 수행한 것이 아니다.

## 1. (a) 공정 경계: 다른 산업은 무엇을 별도로 계측하는가

### 1.1 광학 정밀 연마: 제거 영향함수와 재료의 독립 시험

T. Suratwala, J. Ross, R. Steele, G. Tham, L. Wong, F. Wolfs, S. Defisher, R. Bechtold, M. Rinkus, C. Mah (2023), Understanding the tool influence function during sub-aperture belt-on-wheel glass polishing, Applied Optics 62(1), 91–101. 저널 https://doi.org/10.1364/AO.476547 ; 저자 원고 https://www.osti.gov/servlets/purl/2203635 .

[확립/특정 실험] 융합 실리카의 부분 개구 연마에서 공구의 누적 사용 시간, 체류시간, 누름 변위, 벨트 속도, 휠 탄성률과 반경을 별도 조절하여 정지 위치의 제거 형상을 관측했다. Table 1은 시험 입력을, Fig. 2는 실측 3차원 연마 흔적과 단면을, Fig. 7은 제거 체적률과 흔적 크기를, Fig. 9는 하중-변위 관계를 제시한다. 표면은 Zygo NewView 8300의 coherence scanning interferometry로 측정했다. 휠은 별도의 Nanovea CB500 하중-변위 시험으로 기계 특성을 평가했다. 논문의 데이터 이용 문구에 따르면 원시 데이터는 공개되지 않았다. URL: https://www.osti.gov/servlets/purl/2203635 ; https://opg.optica.org/ao/abstract.cfm?uri=ao-62-1-91 .

[제안] 우리 공정에서도 압력, 속도, 제거량을 한 식에 동시에 맞추기 전에 압력 전달함수와 유체 상태의 교정 시험을 별도로 설계한다. 헤드 설정값의 단위를 Pa로 바꾸는 것만으로 실제 접촉압 분포의 계측이 되지 않는다. 광학 분야에서의 하중-변위 시험을 따르는 경우에도 막/패드의 다공성과 변형 및 실제 접촉면적을 확인해야 한다. 단일 탄성체 Hertz 접촉을 웨이퍼 전면 접촉에 그대로 적용하지 않는다. 출처: 위 원고 §3.3 및 Table 1, Fig. 9, https://www.osti.gov/servlets/purl/2203635 .

### 1.2 윤활·연삭: 공급 노즐과 실제 접촉점은 다르다

[확립/특정 실험] Jin Xuyang, Li Xinming, Liu Yao, Yang Ping, Guo Feng, Gao Junbin (2024), Observation of Lubricant Replenishment under Cyclic Loading, Journal of Mechanical Engineering 60(3), 203–213. 볼-디스크 광학 유막 장치로 반복 하중에서 재충전 현상을 연구했다. 하중 이력에 따른 상태 차이와 계면장력·모세관 효과에 의한 재충전이 보고되었다. 논문 https://doi.org/10.3901/JME.2024.03.203 ; 저널 https://qikan.cmes.org/jxgcxb/EN/10.3901/JME.2024.03.203 .

[조건부] Weihua Ni, Zishan Ding, Jian Sun (2023), Analysis of Grinding Flow Field under Minimum Quantity Lubrication Condition, Applied Sciences 13(21), 11664. 회전 연삭숫돌 주변 유동이 가공부로의 냉각제 유입을 방해할 수 있으며 압축기체를 사용하는 최소량 윤활(MQL)에서 전달 조건을 분석했다. 즉 노즐 명령 유량만으로 접촉점의 가용량을 규정하지 않는다. CMP의 수계 슬러리, 패드 홈, 웨이퍼 접촉은 연삭숫돌의 기체/액적 전달과 같지 않다. URL: https://doi.org/10.3390/app132111664 .

[제안] 물류·소모품 장부와 물리 경계를 다음과 같이 분리한다.

| 경계/측정 | 기호(단위) | 독립 확인 방식 | 전이 근거 |
|---|---|---|---|
| 헤드→패드 | F(t) [N], P=F/A [Pa], A [m²], 국소 p(x,t) [Pa] | 교정 하중 센서, 웨이퍼 면적, 존별 load-transfer 시험, 링 힘·접촉 이력 분리 | https://www.osti.gov/servlets/purl/2203635 |
| 패드–웨이퍼 운동 | v(x,t) [m/s], 각속도 [rad/s], 축 위치 [m] | 엔코더 실속도와 CAD/실측 축 좌표로 상대속도, 시간 동기화 | https://doi.org/10.1364/AO.476547 |
| 노즐 공급 | Q_in [m³/s], B [m³/wafer] | 별도 채취 질량/밀도/시간 또는 교정 유량 적산계. 예비 공급과 실제 연마 구분 | https://doi.org/10.3390/app132111664 ; https://doi.org/10.3901/JME.2024.03.203 |
| 접촉부 전달 | Q_e [m³/s], η=Q_e/Q_in [-] (Q_in>0), a [-] | 비반응 tracer, 시간 분해 광학 관측 또는 검증된 별도 계측. 출구 회수와 잔류량 기록 | https://doi.org/10.1016/j.triboint.2025.110940 |
| 실제 체류시간 | χ∈{0,1}, T_c=∫χdt [s] | 접촉 시작/종료·중단·endpoint 이벤트를 장비 점유와 구분 | https://doi.org/10.37188/lam.2024.021 |
| 제거량 및 공간 형상 | D_j=h_pre,j−h_post,j [nm], j=위치 index | 같은 위치 전후 계측, 실제 좌표/마스크/측정법, 불확도와 반복 ID | https://link.springer.com/article/10.1007/s10845-025-02753-8 |
| 소모품 상태 | pad_id, dresser_id, 사용시간 [s] 또는 실제 누적 작업량 | 교체·컨디셔닝 시점, 마모의 독립 관측 | https://doi.org/10.1364/AO.476547 ; https://link.springer.com/article/10.1007/s10845-025-02753-8 |

이는 센서 구입 규격이 아닌 설계 계약이다. 각 대상 장비의 센서 정밀도·교정 성적서·압력맵 측정 불확도 수치: not found.

## 2. (b) Compact model에 전이할 지배식

### 2.1 Preston과 Archard형 마모의 차원상 유사성

[제안/수학적 비교] 기존 보고서의 기준식 r=K_Ppvf(Q_e)를 유지한다. 기계적 마모에서 하중×미끄럼거리/경도 꼴과 Preston식의 차원상 비교를 하면 다음과 같은 분해를 상상할 수 있다. 고전 Archard 원논문: J. F. Archard (1953), Contact and Rubbing of Flat Surfaces, Journal of Applied Physics 24, 981–988, https://doi.org/10.1063/1.1721448 (역사적 서지·표준형 비교용; 이 원문 전문은 이번 조사에서 별도 열람하지 않았다).

$$
V_{\rm wear}=k_w FL/H,\quad
r_{\rm wear}=\frac{1}{A}\frac{dV_{\rm wear}}{dt}=\frac{k_w}{H}pv.
$$

V_wear [m³], k_w [-] (특정 마모 체제의 경험계수), F [N], L [m], H [Pa] (경도), A [m²], p=F/A [Pa], v=dL/dt [m/s], r_wear [m/s]. 두 번째 식은 A,F,H,k_w를 일정한 구간에서 가정한 대수적 도출이다. K_P의 차원은 Pa⁻¹로 k_w/H와 일치한다. 그러나 산화, 용해, 연마입자와 패드의 공동작용이 있는 CMP에서 K_P=k_w/H가 성립한다고 주장하지 않는다. 유리 연마의 수정 Preston 경험식 자체도 공구 탄성률의 영향이 별도로 필요했다는 실험적 근거가 있다: https://doi.org/10.1364/AO.476547 .

이웃 분야에서 독립 측정할 수 있는 H, 탄성률 E, 실제 하중은 CMP K_P의 대용값이 아니라 별도 입력과 원인 후보이다. CMP 재료·패드별 k_w→K_P 변환 계수의 공개 검증: not found.

### 2.2 공급 부족을 Q만의 함수로 보지 않는 체제 지표

Lingtong Sun, Wenzhong Wang, Yuxin Zhou, He Liang (2025), Study on the EHL behavior and mechanism under quantitative supply conditions, Tribology International 212, 110940. 원저널 https://doi.org/10.1016/j.triboint.2025.110940 ; 동일 제목 및 저자 사전 공개 서지 https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5227094 . [확립/특정 실험] 볼-링 정량 공급 시험에서 최대 12.5 m/s까지 유막 변화를 연구했고 일정 공급에서 속도 증가에 따른 충분 공급→부족 공급 전이와 유막 감소를 보고했다. 이 값은 베어링 시험 속도 상한이지 CMP 속도 상한이 아니다. 정확한 체제 전이점과 공급량별 원표, 계측 불확도: 이번 조사에서 전문 열기 및 수치 확인에 이르지 못하여 not found.

[제안] 기존 f(Q_e)=Q_e/(Q_e+Q_50)는 고정 운동조건에서의 1차 후보로 두되, 공급 요구량이 운동 및 접촉 면적에 비례한다는 가설을 반증한다. 단순 이동 접촉면의 유효 폭 w [m], 운반 속도 u [m/s], 기준 유체막 두께 l_ref [m]로

$$
Q_{\rm demand}=w u l_{\rm ref}\quad[\mathrm{m^3/s}],\qquad
S=\frac{Q_e}{Q_{\rm demand}},\qquad f_S=\frac{S}{S+S_{50}}.
$$

S,S_50 [-]; S_50>0은 이 후보식의 반응 절반 지점. u는 유체 운반의 유효 속도이며 Preston식의 미끄럼속도 v와 동일할 필요가 없다. w,l_ref는 독립적으로 결정한 접촉부 공급 규모의 대표치. Q_demand가 0이면 S를 계산하지 않고 접촉·공급 상태를 별도 판정한다. 가정: Q_e≥0이고 단일 주 유입 경로, 온도·막·패드·화학 체제를 고정한다. 공급-수요의 무차원화는 본 보고서의 모델 후보이며 EHL 원논문이 이 CMP 식을 입증했다는 뜻이 아니다. 근거: https://doi.org/10.1016/j.triboint.2025.110940 ; https://doi.org/10.3901/JME.2024.03.203 .

고정 Q에서 속도가 증가할 때 공급이 상대적으로 부족해지는 가설을 기존 q-only 포화식과 비교할 수 있다. 단, 반응이 온도나 배출 흐름, 마모 상태에 의해 감소하는 경우 f_S만으로는 충분하지 않다. 공급 부족 시 마찰 증가가 곧 제거량 증가 또는 감소를 의미하는 것도 아니다. Soichiro Abe, Takefumi Otsu, Go Nakano, Hiroshi Shiomi (2024), Study on lubrication film formation and shear properties in MAC under starved conditions, Proceedings of Mechanical Engineering Congress, Japan, J113p-04: 완전 부족 조건에서 유막이 감소했지만 시험 동안 마모가 생기지 않은 사례를 보고했다. 발표 조건의 전단응력 약 18 MPa는 CMP 공정압이나 제거계수가 아니다. https://doi.org/10.1299/jsmemecj.2024.J113p-04 .

### 2.3 공급 체류·전환의 동역학: 같은 총량도 다른 결과일 수 있다

[제안/도출] 기존 보고서의 가용도 a를 유지하되 단일 시간상수라는 가정을 독립 tracer 응답으로 검증한다. 일정 유입 구간에서

$$
a_{n+1}=f(S_n)+(a_n-f(S_n))e^{-\Delta t_n/\tau},
$$

$$
I_{a,n}=f(S_n)\Delta t_n+(a_n-f(S_n))\tau(1-e^{-\Delta t_n/\tau}).
$$

a,f [-], τ [s], Δt_n [s], I_a [s]. 구간 내 p,v,f,χ가 일정하다고 가정할 때 제거 두께와 공급량은

$$
\Delta h_n=\chi_n K_{P,\infty}p_nv_n I_{a,n}\quad[\mathrm m],\qquad
B_{n+1}=B_n+Q_{{in},n}\Delta t_n\quad[\mathrm{m^3}].
$$

층 두께에 도달하면 이벤트 분할, 다음 층 검증 계수가 없으면 중단한다. 접촉이 없더라도 공급이 계속되면 B는 증가하고 a도 변화할 수 있다. 소비 적산에 a 또는 η를 곱하지 않는다. Q_in에서 Q_e로의 지연이나 재순환이 크면 유입 이력·tracer 상태를 따로 저장한다. 근거(시간 의존 제거 및 반복 하중에 따른 재충전의 유사 사례): Jiong Zhang, Hao Wang (2021), International Journal of Mechanical Sciences 211, 106795, https://doi.org/10.1016/j.ijmecsci.2021.106795 ; https://doi.org/10.3901/JME.2024.03.203 .

[제안] 단일 완전혼합 상태의 타당성을 독립 관측한다. 유효 접촉체적 V_e [m³]와 보존 tracer 농도 c(t) [kg/m³]를 정의하고 같은 유량이 들어오고 나가는 이상 혼합 구역을 가정하면

$$
V_e\dot c=Q_e(c_{\rm in}-c),\quad
c(t)=c_{\rm in}+(c_0-c_{\rm in})e^{-tQ_e/V_e}.
$$

유량 0인 경우 교체가 없다고 가정한다. τ_tr=V_e/Q_e [s]. inlet/outlet tracer에서 직접 관측된 τ_tr와 연마 반응이 회복되는 τ는 같은 물리량이 아니다. 이를 혼동하면 반응 지연과 유체 지연을 합쳐서 잘못된 계수를 얻게 된다. tracer가 반응하지 않고 유로를 대표하는지 별도 확인하고, 필요할 경우 실제 응답 커널 또는 두 상태를 비교한다. CMP 해당 계수의 독립 공개 수치: not found. 공급 체제 독립 측정 유사 근거: https://doi.org/10.3901/JME.2024.03.203 ; https://doi.org/10.1016/j.triboint.2025.110940 .

## 3. 광학 산업의 공간 제거 모델과 역문제: 2021–2025년 진전

### 3.1 영향함수(TIF)에서 영향행렬로

[관행] 컴퓨터 제어 광학 표면가공(CCOS)에서 단위 체류시간의 제거 형상을 Tool Influence Function(TIF)으로 계측하고 목표 제거 맵을 구현할 체류시간을 계산한다. 공간 병진 불변과 선형 누적을 전제로 컨볼루션을 사용할 수 있고, 시간에 따라 제거율이 변하면 그 가정이 깨진다. Zhang & Wang (2021), https://doi.org/10.1016/j.ijmecsci.2021.106795 ; Tianyi Wang, Xiaolong Ke, Lei Huang et al. (2024), A comprehensive review of dwell time optimization methods in computer-controlled optical surfacing, Light: Advanced Manufacturing 5, article 21, https://doi.org/10.37188/lam.2024.021 .

[제안] CMP에서 공간 관측이 준비되면 공장 엔진에 연마 면적을 독립 구역 i=1,…,N으로, 압력 레버 또는 구동모드 k=1,…,M으로 나타내는 영향행렬을 등록한다.

$$
D_i=\sum_{k=1}^{M} G_{ik}t_k,\quad G_{ik}\ [\mathrm{nm/s}],\quad t_k\ [\mathrm{s}].
$$

D_i [nm]는 i번째 영역 제거 두께, G_ik는 교정한 단위 시간당 제거 응답. t_k는 모드 k의 실제 적용시간이며 동시에 겹칠 수 있는 압력 존의 시간이라면 서로 다른 독립 누적 체류로 중복 계산하지 않는다. 실제 CMP의 동시 존 입력에는 기준점 주위

$$
r_i(t)\simeq r_{i,0}+\sum_k J_{ik}\,(P_k(t)-P_{k,0}),\qquad J_{ik}=\partial r_i/\partial P_k
$$

를 대신 사용한다. r_i [nm/s], P_k [Pa], J_ik [nm/(s·Pa)], 기준 P_k,0 [Pa]. 서로 다른 존의 영향이 중첩될 수 있으므로 대각 행렬을 선험적으로 확정하지 않는다. 교정된 국소 선형화 범위에서만 사용하고 음의 제거율을 허용하지 않는 제약 및 실패 표식을 둔다. 모델의 전체 행렬은 CMP 실측에서 식별해야 한다.

평균 제거량은 영역면적 A_i [m²]와 가중치 w_i=A_i/ΣA_i를 적용한 D_bar=Σw_i D_i. 계측 점만 있다면 동일 점의 프로토콜 가중치를 적용하고 이를 전면 면적 평균으로 인증하지 않는다. 균일한 맵에서 평균이 동일해도 edge error는 다를 수 있다. 제거 체적=10⁻⁹ΣA_i D_i [m³]. 근거: https://doi.org/10.37188/lam.2024.021 ; 실제 CMP 공간 예측 사례 https://link.springer.com/article/10.1007/s10845-025-02753-8 .

### 3.2 OR·제어 관점의 목표 두께 및 슬러리 절약

[제안] 영향행렬이 독립 교정된 경우에만 다음의 제한 최적화를 사용할 수 있다.

$$
\min_{\mathbf t\ge0}\|\mathbf W(\mathbf G\mathbf t-\mathbf D^*)\|_2^2+
\lambda_t\mathbf1^\top\mathbf t+\lambda_s\|\mathbf L\mathbf t\|_2^2,
\quad \mathbf q^\top\mathbf t\le B_{\max}.
$$

D* [nm] 목표 제거량, G [nm/s], t [s], W는 무차원 가중행렬, L은 무차원 차분 연산자, λ_t [nm²/s], λ_s [nm²/s²], q [mL/s] 각 모드 실제 공급유량, B_max [mL] 웨이퍼당 허용 공급량. 각 t의 상·하한과 허용 조합, 장비 충돌/압력 제약, 남은 막 두께를 별도 등록한다. 동적 가용도가 있거나 G가 시간 의존이면 선형 최적화로 정확한 해를 얻는다고 주장하지 않고, 동적 전방 모델로 재평가한다. W와 λ는 사용 목적에서 정한 정책이며 문헌의 최적값을 복사하지 않는다.

관련 발전: Wang et al. (2024) 종설은 비음수·평활성·잔차와 총 체류시간 등을 공통 역문제 목적에 포함한다. https://doi.org/10.37188/lam.2024.021 . Tianyi Wang, Lei Huang, Xiaolong Ke, Yingnan Ma, Yiming Zhang, Ryan Luu, Vipender Negi, Corey Austin, Heejoo Choi, Hyukmo Kang, Daewook Kim, Mourad Idir (2025), CUDO: closed-form universal dwell-time optimization for computer-controlled optical surfacing, Optics Express 33(24), 50201–50214, https://doi.org/10.1364/OE.577940 ; https://pubmed.ncbi.nlm.nih.gov/41414539 . CUDO 저자들은 함수/행렬 형식 체류시간에 대한 통합 해법과 계산 효율을 보고했다. 이 주장은 원논문 초록 수준으로 확인했고 CMP의 비선형·제약·소모품 상태 문제에 그대로 적용된다는 뜻은 아니다.

### 3.3 공개 코드/재현 자료: 무엇을 시험할 수 있는가

Tianyi Wang (2022), TWANG006/RIFTA v1.0, Zenodo software archive, https://doi.org/10.5281/zenodo.6245946 ; https://github.com/TWANG006/RIFTA . 원 논문 Wang, Huang, Kang et al. (2020), Scientific Reports 10, 8135, https://doi.org/10.1038/s41598-020-64923-3 (최근 범위 이전이지만 2022년 재현 소프트웨어의 근거).

[확립/공개 접근] 저장소는 Python/MATLAB, data 디렉터리 및 MIT 라이선스를 표시한다. README의 measured TIF 입력 Xtif,Ytif,Ztif와 desired removal map Zd, clear aperture와 dwell grid는 공간 모델의 인터페이스 설계에 적합하다. 2022년 고정 버전 ZIP과 체크섬도 Zenodo에 공개되어 있다. 자료의 위치: https://github.com/TWANG006/RIFTA/tree/main/data ; https://zenodo.org/records/6245946 (TWANG006/RIFTA-v1.0.zip). 다만 ZIP 다운로드·실행과 각 내부 배열의 실험 provenance 확인은 수행하지 않았다. CMP 하중×유량 스윕의 원시 두께 맵이 아니라 광학 가공의 연산 재현 후보이다. CMP 계수와 유량 모델을 이 코드로 검증했다는 주장 금지.

## 4. (c) 수치 계수 및 유효범위: 산업 간 전이의 한계

### 4.1 공개 수치가 실제로 뜻하는 것

| 자료 및 조건 | 관측/시험 범위 | CMP에 가져올 수 있는 부분 | 출처 |
|---|---|---|---|
| Suratwala et al., 2023, 융합 실리카·CeO₂ 벨트 | Table 1: belt use 0–60 min; dwell 2, 5, 8, 12 s; 변위 100, 200, 300 µm; 상대속도 0.29, 0.73, 1.17 m/s; 휠 E=8.3,15.1,24.9 MPa (각 Series의 개별 sweep) | 시간을 입력과 상태로 분리, 별도 load-displacement 교정 | https://www.osti.gov/servlets/purl/2203635 |
| 동일 연구 | 15 min 정도의 벨트 사용 후 제거률 안정화; 고정 CeO₂ 벨트 체적 제거율 30–60 mm³/h | 소모품 초기 안정화와 마모 상태를 시험해야 한다는 근거 | https://doi.org/10.1364/AO.476547 |
| Sun et al., 2025, 볼-링 EHL 정량 공급 | 최대 12.5 m/s까지 속도 연구, 특정 임계속도 이후 유막 감소. 정확한 임계값 및 유량별 계수 not found | 공급 체제 전이를 확인할 실험구조 | https://doi.org/10.1016/j.triboint.2025.110940 |
| Abe et al., 2024, MAC 오일 | 부족 윤활에서 15 s 이후 전단응력 약 18 MPa; 시험 중 마모 없음 보고 | 유체막/마찰을 제거량의 직접 대리변수로 간주하지 않기 | https://doi.org/10.1299/jsmemecj.2024.J113p-04 |
| Ni et al., 2023, MQL 연삭 | 노즐 전달 유동의 분석. 원문 전체 수치와 불확도 not found | 공급 효율을 노즐/회전/형상에 종속된 보정량으로 관리 | https://doi.org/10.3390/app132111664 |
| 우리 CMP의 K_P,∞, Q50, S50, V_e, η, τ, J_ik | 이웃 산업에서 측정되고 웨이퍼 공정에도 독립 전이됨을 입증한 범위: not found | 해당 레시피의 교정/검증 없이는 미확정 | 위 각 자료; 기존 CMP 원표는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S111/webgpt.md |

광학 연구의 30–60 mm³/h는 국소 공구의 제거 **체적률**이다. 웨이퍼 평균 nm/min으로 변환하려면 실제 제거면적과 프로파일이 필요하다. 예를 들어 단위 변환만 하면 1 mm³/h=10⁻⁹/3600 m³/s이고, 면적으로 나누어야 m/s가 된다. 웨이퍼 면적을 임의 대입해 CMP 제거율처럼 사용하지 않는다. 마찬가지로 E [MPa]는 탄성률이고 P [Pa]는 접촉 압력이며 서로 대체하지 않는다. 원천: https://www.osti.gov/servlets/purl/2203635 .

### 4.2 식별가능성으로 모델 선택: 시스템 생물학 2021–2024

Franz-Georg Wieland, Adrian L. Hauber, Marcus Rosenblatt, Christian Tönsing, Jens Timmer (2021), On structural and practical identifiability, Current Opinion in Systems Biology 25, 60–69, https://doi.org/10.1016/j.coisb.2021.03.005 ; https://arxiv.org/abs/2102.05100 . [확립/방법론] 구조적 식별과 관측 노이즈·실험 설계에 의존하는 실용적 식별을 구분한다. 이 연구는 비선형 ODE에서 국소 Fisher information만으로 실용적 식별을 판단하는 한계 및 profile likelihood를 논의한다.

Jana L. Gevertz, Irina Kareva (2024), Minimally sufficient experimental design using identifiability analysis, npj Systems Biology and Applications 10, article 2, https://www.nature.com/articles/s41540-023-00325-1 . 원문 Fig. 3의 절차, Fig. 4–8의 실험설계 비교 및 Methods를 확인했다. [확립/사례] 약동학/약력학 모형에서 모델로 가상 관측을 생성한 뒤 시간점을 줄여도 목표 계수가 식별되는지 점검했다. 특정한 1회 관측이나 타이밍에 민감한 소수 관측은 불충분했다. 동일한 시간점 개수나 종양 모델의 계수를 CMP에 옮기지는 않는다.

[제안] CMP 모형의 파라미터 벡터 θ=(log(K_P/K_ref),log(Q50/Q_ref),log(τ/τ_ref), …)처럼 기준값으로 나눈 로그 좌표를 사용한다. 각 ref는 해당 단위의 양수 고정값. 독립 교정 웨이퍼 i의 제거 관측 D_i [nm] 및 모형 예측 μ_i(θ) [nm], 표준불확도 σ_i [nm]에 대해 독립 정규 관측이라는 가정이면

$$
-2\ell(\theta)=\sum_i[(D_i-\mu_i(\theta))/\sigma_i]^2+\mathrm{constant},
\qquad
PL_j(z)=\min_{\theta:\theta_j=z}[-2\ell(\theta)].
$$

상관이 있는 경우 위 잔차제곱합 대신 잔차 벡터 e와 공분산 Σ [nm²]를 사용한 eᵀΣ⁻¹e (고정 Σ의 정규모형)를 사용한다. tracer 잔차는 해당 계측 단위의 공분산으로 별도 정규화하고 단위가 다른 수치를 직접 더하지 않는다. PL의 최적점 차이가 사전에 정한 likelihood-ratio 기준을 양쪽에서 넘는지 검토한다. 정규적인 일차원 profile의 점근적 95% 기준은 χ²_1의 0.95 분위수 약 3.84라는 통계적 기준이며 소표본·경계·비정규에서는 그대로 적용하지 않고 모형 기반 bootstrap 등을 별도 평가한다. 근거: Gevertz & Kareva Methods 및 profile likelihood 그림 https://www.nature.com/articles/s41540-023-00325-1 ; Wieland et al. https://doi.org/10.1016/j.coisb.2021.03.005 .

이 후보식이 왜 유용한가? r=Kpv ηQ/(ηQ+Q50)에서 η와 Q50을 같은 양의 상수배로 바꾸어도 결과가 같다. 따라서 제거율만으로 이 둘을 고유하게 분리할 수 없다. η가 별도 계측되지 않았다면 Q50/η 한 개의 apparent 계수만 등록한다. 또 저유량 극한에서는 Kpη/Q50의 조합이 주로 관측되므로 포화 구간과 중간 구간을 추가해야 한다. 이들은 식에서 바로 유도한 식별성 결과이지 새 CMP 실험 결과가 아니다.

### 4.3 실제 실험 설계 제안 — 정보량 기준으로 단계적 선택

[제안] 실험 후보 u=(P,v,Q,sequence,age)마다 표준화한 민감도 행렬 A_ij=(1/σ_i)∂μ_i/∂θ_j를 계산한다. A의 원소는 θ가 무차원일 때 무차원이고 F=AᵀA도 무차원이다. 실험비 c(u) [원 또는 실험시간 s]를 사전에 정의한다. 국소 D-optimal 성격의 선택 예:

$$
\max_{E:\sum_{u\in E}c(u)\le C}
\log\det(F_E+\epsilon I).
$$

C는 실험 예산과 동일 단위, ε>0 무차원 수치 정규화. 정규화가 비식별을 가릴 수 있으므로 rank·고윳값과 profile likelihood를 별도 확인한다. 이 식은 OR 실험선택의 제안이지 약동학 논문에 동일 CMP 최적화가 있다는 주장이 아니다. 최소 실험 수를 고정하지 않고, 잡음 가정과 예상 파라미터 범위를 바꿔도 계수의 구간 및 목표 출력이 안정되는지를 기준으로 한다. 근거: https://www.nature.com/articles/s41540-023-00325-1 ; https://doi.org/10.1016/j.coisb.2021.03.005 .

| 후보 실험 (실제 수준은 장비 소유자 지정) | 고정/변경 | 어떤 가설을 깨는가 |
|---|---|---|
| 독립 계측 | 교정 하중, 엔코더, 노즐 Q, tracer step | Kp가 잘못된 입력 단위나 유량 전달을 대신 설명하는 문제 |
| iso-Pv | P1v1=P2v2, P1≠P2, v1≠v2; Q와 상태 고정 | 단순 Preston 곱의 충분성 |
| 교차 supply sweep | 안전 범위 내 낮음/중간/충분 공급 × 둘 이상의 v, P | f(Q) 단독 가설과 S=Q_e/Q_demand 가설 구분 |
| 공급 상승·하강 전환 | 같은 총량과 다른 순서; 동일 P,v 및 초기 준비 | 정적 포화식 대 동적 상태 모델 |
| 소모품 상태 블록 | 같은 레시피, 서로 다른 사전 정의 pad age 또는 conditioning 상태 | 시간에 무관한 Kp 가설 |
| 공간 영향 | 독립 존 perturbation, 동일 측정 위치 | 평균 제거와 실제 맵의 차이, J_ik의 비대각 영향 |

시험표는 권장 구성이지 실측 범위나 필수 반복 수가 아니다. 무작위화 가능한 실행 순서를 pad/lot/day 블록 안에서 섞고, 안전·공정 제약을 우선한다. 같은 실험 장비에서 사용된 웨이퍼를 교정·최종검증 양쪽에 넣지 않는다. 공정수준 반복수는 σ 및 목표 검증 구간에 따라 정하며 not found. 실험설계의 근거: https://www.nature.com/articles/s41540-023-00325-1 ; https://doi.org/10.1364/AO.476547 ; https://doi.org/10.1016/j.triboint.2025.110940 .

## 5. 최근 ML·제어·통계의 변화 (2021–2026)

### 5.1 가상계측은 실측을 대체하는 물리 실험인가?

Haoshu Cai, Jianshe Feng, Qibo Yang, Fei Li, Xiang Li, Jay Lee (2021), Reference-based Virtual Metrology method with uncertainty evaluation for Material Removal Rate prediction based on Gaussian Process Regression, International Journal of Advanced Manufacturing Technology 116, 1199–1211, https://doi.org/10.1007/s00170-021-07427-2 . 저자 공개 초록 https://www.researchgate.net/publication/352813480_Reference-based_Virtual_Metrology_method_with_uncertainty_evaluation_for_Material_Removal_Rate_prediction_based_on_Gaussian_Process_Regression . 센서 trace 유사성을 MMD로 평가하고 시간 정보를 이용해 reference를 선택한 뒤 GPR 예측구간을 제공하는 연구다. 전체 원시 데이터·불확도 계약·SI 환산은 이번 조사에서 확인하지 못했다. [조건부] 예측구간을 제공한다는 사실이 해당 구간의 새 레시피 coverage를 보증하지 않는다.

Morten Breidung, Tom Rothe, Andre Lauff, Peter Thieme, Jan Langer, Manuel Günther, Harald Kuhn (온라인 2025-12-08, 2026 권호), Process data-driven machine learning for non-uniformity prediction and virtual metrology in chemical mechanical planarization, Journal of Intelligent Manufacturing 37, 4865–4882, https://link.springer.com/article/10.1007/s10845-025-02753-8 ; 정정 https://doi.org/10.1007/s10845-026-02872-w . [확립/특정 연구] 300 mm 산화막 CMP의 생산 자료 13,675개 wafer run, 13개월, 두 CMP 장비 및 17개 계측 위치를 대상으로 했다. Fig. 3은 80:20 시간순 분리와 nested CV, Fig. 4는 측정 위치와 영역, Fig. 9–10은 공간 MRR 예측, Table 4는 17개 위치 모형의 성능을 다룬다. 원시 데이터는 Infineon의 기밀 생산 자료라 공개할 수 없다고 Data Availability에 명시한다. 저자가 보고한 11개 특징(제품 보정계수 포함)의 평균 R²=0.86±0.03, 40개 특징에서는 0.88±0.03이다. 해당 수치는 모델 성능이지 계측기 오차나 독립 물리계수 측정 범위가 아니다. 출처: 위 Springer 원문 Dataset overview, Model performances, Data Availability.

이 결과가 주는 전이는 시간순 holdout, 제품별 보정과 소모품 정보, 영역별 관측, 단순 기준 모델과 비교하는 절차이다. 제품 보정변수의 정확도가 성능을 좌우하므로 새 제품에 무조건 외삽하지 않는다. SHAP의 특징 중요도는 조건부 예측 설명이지 압력/유량 조작의 인과 효과로 해석하지 않는다. 근거: 위 논문 Fig. 11(c) 및 SHAP 절.

[제안] 가상계측의 값은 prediction 채널에 저장하고 실제 두께계의 measurement 채널과 구분한다. VM이 예측한 D를 물리 모델에 학습시킨 뒤 같은 VM으로 평가하는 순환 검증을 금지한다. 실제 전후 막 두께와 유량 적산이 있어야 독립 비교로 인정한다. 예측 모형의 경우 R²와 절대오차를 함께 기록한다.

$$
R^2=1-\frac{\sum_i(y_i-\hat y_i)^2}{\sum_i(y_i-\bar y)^2}.
$$

y_i,ŷ_i [nm/s 또는 nm/min, 한 시험에서 동일], N은 평가 웨이퍼 수(위치별 모델은 동일 위치에서 N개의 웨이퍼), y_bar=(Σ_i y_i)/N. 분모가 0이면 정의하지 않는다. R²는 무차원이며 음수가 가능하다. RMSE [y와 같은 단위]가 모델 사용 목적의 허용오차를 만족하는지는 별도로 판정한다. 근거: https://link.springer.com/article/10.1007/s10845-025-02753-8 .

### 5.2 하이브리드 화학공정 모델의 2026년 흐름

Lorenzo Rossi, Fabrizio Bezzo, Massimiliano Barolo (2026), HyMech: AI-driven framework for physics-informed discovery of interpretable hybrid models, Computers & Chemical Engineering 210, 109634, https://doi.org/10.1016/j.compchemeng.2026.109634 . [조건부/최근 연구] 제한된 관측과 기존 기작식에서 해석 가능한 보정식을 탐색하는 접근이 제안되었다. 출판사 초록 및 서지 확인, 전문 열기는 403으로 실패했다. 실제 CMP 검증·실시간 지연·보정계수 범위·원시 데이터: not found.

[제안] 충분한 독립 데이터가 모인 경우에만 다음 bounded residual 모형을 비교한다.

$$
r=r_{\rm phys}\exp(g_\phi(z)),\quad |g_\phi(z)|\le g_{\max},
$$

r_phys [m/s]는 교정한 기본 모델, z는 표준화한 상태·센서·소모품 특징(무차원), g_φ와 g_max [-]는 보정 및 사전 제한. 양수 r_phys에 대해 제거율 양수와 상·하한을 보존하는 대수적 성질이 있다. r_phys=0이면 이 승수 모델은 새로운 비기계적 제거항을 만들지 못하므로 실제 화학 용해가 있으면 별도의 검증된 항을 추가해야 한다. 슬러리 소비량 적분은 보정하지 않는다. 규격 밖 입력에서 보정기를 동작시키지 않고 OUT_OF_DOMAIN. 잔차 모델의 장점은 별도 시간/lot holdout에서 기본 모델보다 개선되었을 때만 인정한다. 근거: https://doi.org/10.1016/j.compchemeng.2026.109634 ; https://link.springer.com/article/10.1007/s10845-025-02753-8 .

### 5.3 예측구간의 통계: 교환가능성과 drift

Rina Foygel Barber, Emmanuel J. Candès, Aaditya Ramdas, Ryan J. Tibshirani (2023), Conformal prediction beyond exchangeability, Annals of Statistics 51(2), 816–845, https://doi.org/10.1214/23-AOS2276 ; 저자 공개 초록 https://arxiv.org/abs/2202.13415 . [확립/통계적 전제] 통상 conformal coverage는 교환가능성에 의존한다. 이 연구는 시간적 분포 이동 등에 대한 가중·무작위화 접근을 연구하고 전력 및 선거 예측 사례를 제시했다. 분포 이동에 무조건 coverage가 보장된다는 의미는 아니다.

[제안] 별도 교정·학습을 완료한 뒤 동일 검증대상 분포의 calibration wafer i=1,…,m으로 s_i=|D_i−Dhat_i| [nm]를 정의한다. 점수 교환가능성 조건 아래 split conformal의 기본 예측구간:

$$
k=\lceil(m+1)(1-\alpha)\rceil,\quad
c=s_{(k)},\quad [\widehat D-c,\widehat D+c].
$$

α [-]는 목표 미포함 비율, s_(k) [nm]는 정렬 점수의 k번째 값이며 k>m인 경우 유한 구간을 보장할 수 없으므로 +∞로 취급한다. 예를 들어 α=0.05라면 유한 순서통계량이 가능하려면 m≥19라는 산술 조건을 얻는다. 이는 19개면 CMP 검증에 충분하다는 주장과 다르다. 새 웨이퍼 coverage의 모집단 단위는 wafer이지 wafer의 측정 픽셀이 아니다. 다중 위치 동시 coverage가 목적이면 s_i=max_j|D_ij−Dhat_ij|를 미리 정할 수 있다. 서로 다른 pad age·lot·tool·시간대 drift가 있으면 교환가능성을 점검하고 시간/그룹별 독립 평가를 실시한다. 근거: https://doi.org/10.1214/23-AOS2276 .

예측구간의 폭과 공정 허용오차는 별개다. 넓은 구간으로 coverage를 얻어도 그 결과를 실제 제어 결정에 사용할 정도로 정밀하다는 의미는 아니다. 이 점은 §6의 용도별 계약으로 판정한다.

## 6. (d) 공개 관측자료·맵 감사와 그 한계

기존 보고서에서 이미 분석한 MIT Cu 유량표, PHM 2016, Yi/Cho/Wang 그림을 다시 나열하지 않는다. 아래는 추가 탐색에서 확보한 자료 또는 공개성에 대한 증거이다.

| 자료 | 공개된 것 및 원표·그림 위치 | 계측 및 불확도 | CMP 요구 충족 |
|---|---|---|---|
| Suratwala et al. (2023), Applied Optics | 저자 PDF Table 1 실험 입력, Fig. 2 실측 TIF 형상/lineout, Fig. 7 제거 체적률 및 직경, Fig. 9 하중-변위 https://www.osti.gov/servlets/purl/2203635 | Zygo NewView 8300, Nanovea CB500; 전체 원시 맵·좌표별 교정 불확도 not found. 원시 자료 비공개 https://opg.optica.org/ao/abstract.cfm?uri=ao-62-1-91 | 비CMP. 공간 연산 및 독립 탄성시험 참고만 |
| RIFTA (2022), Zenodo v1.0 | ZIP 및 체크섬 https://zenodo.org/records/6245946 ; 코드/data 디렉터리 https://github.com/TWANG006/RIFTA/tree/main/data | 각 배열 계측기와 uncertainty, 본 조사에서 ZIP 내용 실행/검증 not found | 비CMP. 계산 검증/입력 인터페이스 후보 |
| Jin et al. (2024), JME | 볼-디스크 반복 하중 optical film 관측, 저널 원문 페이지 https://qikan.cmes.org/jxgcxb/EN/10.3901/JME.2024.03.203 | 완전 원시 시간표·불확도·정확한 그림 번호 not found | 유체막/하중 이력 방법만. 제거 두께 아님 |
| Sun et al. (2025), Tribology International | 정량 oil supply 및 속도 전이, 출판사 초록 https://doi.org/10.1016/j.triboint.2025.110940 | 원표 및 장비 불확도 not found | 비CMP |
| Breidung et al. (2025/2026), JIM | Fig. 4 측정 위치, Fig. 9–10 실측 대 예측 MRR, Table 4 성능. https://link.springer.com/article/10.1007/s10845-025-02753-8 | spectroscopic reflectometry, 17개 선택 위치; raw data 기밀. 계측기 uncertainty 원표 not found | CMP 실제 관측에 근접하나 하중·유량 sweep 원시 전후 두께 맵 공개 아님 |
| Cai et al. (2021), IJAMT | MMD-GPR 가상계측 연구 초록 https://doi.org/10.1007/s00170-021-07427-2 | SI 단위의 물리계수 및 원시 두께 맵·계측 불확도 not found | 보조 예측 비교에 한정 |

**판정:** 새로운 공개 자료에서도 동일 wafer ID의 원시 2D 전후 두께 맵, 독립 계측한 pressure×flow sweep, 입력 시간 이력 및 장비 불확도를 모두 포함한 데이터셋은 not found. 광학 가공 코드가 공개되었다고 해서 반도체 원시 데이터의 결손이 해소된 것은 아니다. 가상계측 예측 오차와 계측기 불확도를 섞지 않는다.

### 6.1 항공우주·의료 분야의 데이터 증거 계약

FDA (2023), Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, final guidance, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-in-medical-device-submissions ; 전문 https://www.fda.gov/media/154985/download . [공식 지침] physics-based/mechanistic 모델의 용도와 모델 위험에 비례하여 신뢰성 근거를 계획·평가한다. §V와 §VI는 사전에 정한 용도/위험/근거 및 수행 후 평가를 구분하고, 이미 존재하는 비교 자료를 사용하는 경우 해당 용도에 적합한지 따로 검토한다. 의료 규제의 문서이며 CMP 규격이 아니고 standalone ML에 대한 규제 검증 절차로 인용하지 않는다.

NASA Office of the Chief Engineer (2024), NASA-STD-7009B, Standard for Models and Simulations, 2024-03-05, https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; 전문 https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf . [공식 표준/전이] M&S 43은 수용 기준의 기록, M&S 45–46은 데이터·지원 소프트웨어와 단위/좌표 관리, M&S 18은 검증 영역, M&S 32는 한계·가정·미충족 기준의 명시와 연결된다. 2026-02-03 companion NASA-HDBK-7009B가 공개되었다. https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 . 공장 어댑터의 전이 목표는 이 표준을 충족한다고 인증받는 것이 아니라 유사한 증거 구조를 갖추는 것이다.

[제안] 각 output의 use_domain을 별도로 관리한다.

| 용도 | 일차 출력 | 필요한 별도 검증 | 허용 범위 밖 처리 |
|---|---|---|---|
| 공장 소모품 재고 | mL/wafer 및 prime 소비 | 독립 적산계·경계 배부 | 제거 모델 실패와 독립적으로 소비 장부 기록, 유량 불확도 플래그 |
| 평균 제거/가공시간 예측 | nm/wafer, s | 동일 막·pad의 새로운 wafer, 입력 이력 및 전후 두께 | extrapolation flag, 신뢰성 승격 금지 |
| 공간 균일도 | 위치별 nm 및 WIWNU | 실제 전후 공간맵·좌표·edge mask | 평균 검증을 공간 검증으로 승격 금지 |
| 신규 setpoint 자동 추천 | 목표 두께 마진, 소비·품질 | 실제 perturbation과 미래 블라인드 실험, 위험 평가 | 추천 거부 또는 인간 승인/추가 시험 |

구현 가능한 영역 D_code와 실제 실측으로 검증된 D_val(output,recipe,version)는 별개이다. 공정 안전 영역 D_safe는 장비 소유자가 별도 제공해야 하며 모델이 스스로 학습한 범위가 아니다. 실제 D_safe 수치 not found. NASA 2024 M&S 13–14, 18, 32 및 FDA 2023 COU가 설계 근거다. 위 공식 URL 참조.

## 7. (e) Held-out 검증: 이웃 분야에서 얻은 반증 실험

### 7.1 순서를 뒤집어 공급 상태를 식별하는 미래 검증

[제안] 기존 보고서의 절대 유량 사례를 반복하지 않고, 새 장비의 independently measured supply states를 사용한 교차 이력 검증을 설계한다. 실제 저유량 Q_L과 충분 공급 Q_H [m³/s], 각각의 정상 가용도 f_L,f_H는 교정 실험에서 확정한다. Q_L<Q_H이고, f_H>f_L이라고 가정한다. 공급 부족에서 고유량 냉각 반례가 있는 조합은 제외하거나 별도 모델로 등록한다. 실제 값 및 안전 범위: not found. 실험 입력은 아래와 같이 사전에 잠근다.

| 군 | 0≤t<T | T≤t<2T | 공통 조건 |
|---|---|---|---|
| A | Q_L | Q_H | χ=1, P=P0, v=v0, 동일 초기 a0 |
| B | Q_H | Q_L | χ=1, P=P0, v=v0, 동일 초기 a0 |

T [s]는 예비 교정에서 tracer 및 제거 반응을 측정한 뒤 정한 구간 길이이며 결과 개봉 전 동결한다. T≈τ인 조건은 정보성 후보이지 실제 CMP 시간 규격은 아니다. P0 [Pa], v0 [m/s]는 이미 교정된 동일 안전조건; a0는 별도의 준비·tracer protocol로 결정한다. 실제 센서 이력을 평가 입력으로 보존한다. 노즐의 실제 총공급량이 일정 명령과 다르면 명목식이 아니라 실측 적분값을 예측에 넣는다. 실험 출처의 유사 구조: https://doi.org/10.3901/JME.2024.03.203 ; https://doi.org/10.1016/j.ijmecsci.2021.106795 ; https://www.nature.com/articles/s41540-023-00325-1 .

[도출] 명목 일정 입력이라면 두 군의 총 슬러리 부피는 B_A=B_B=(Q_L+Q_H)T [m³/wafer] 또는 10⁶배 한 mL/wafer이다. 정적 포화식은 두 군에서 D_A=D_B를 예측한다. 동적 1차 모형은 z=e^(-T/τ)라고 둘 때 최종 상태차

$$
a_A(2T)-a_B(2T)=(f_H-f_L)(1-z)^2,
$$

$$
D_A-D_B=-10^9 K_{P,\infty}P_0v_0\,\tau(f_H-f_L)(1-z)^2\quad[\mathrm{nm}]
$$

를 예측한다. 두 번째 식은 τ da/dt=f−a를 적분하고 두 군의 ∫fdt와 a0가 같음을 사용한 도출이다. 이 단순 모델에서 고유량 후 저유량인 B군이 최종 제거를 더 많이 할 수 있지만, 실제 장비 결과는 아니다. 종료 시까지의 접촉만 계산하므로 연마가 이어지는 경우 이후 상태를 계속 적분해야 한다. 초기 상태가 다르거나 P,v가 변하면 위 닫힌식을 그대로 사용하지 않고 구간 적분으로 평가한다. 이처럼 관측에서 정적/동적 모델의 차이를 직접 반증할 수 있다.

교정되지 않은 실험용 산술 예시: f_L=0.25, f_H=0.75, T=τ, K_P P0v0=1 nm/s, τ=10 s라 가정하면 D_A−D_B≈−2.0 nm이다. 수치는 단지 계산 단위·부호를 확인하기 위해 만든 값이며 문헌 계수 또는 실제 CMP 범위가 아니다. 이 예의 약 2 nm 차이가 현장 계측으로 분리 가능한지도 알려져 있지 않다. 실제 데이터와 합격 판정: not found.

### 7.2 검증 단위, 오차, 사전 허용 기준

[제안] A/B군을 같은 pad-age 블록에서 독립 wafer pair로 실행하며, 각 pair마다 입력을 동결하고 실제 막 두께는 별도 평가자가 보관한다. 각 wafer i에 대해 D_i [nm], B_i [mL], 제거 맵 D_ij [nm] (필요할 때), 공정 종료까지의 예측값을 기록한다.

$$
e_{D,i}=\hat D_i-D_i,\quad e_{B,i}=\hat B_i-B_i,
$$

$$
e_{\Delta,i}=(\hat D_{A,i}-\hat D_{B,i})-(D_{A,i}-D_{B,i})\quad[\mathrm{nm}],
$$

$$
RMSE_D=\sqrt{\sum_{i=1}^{N_w}e_{D,i}^2/N_w},\quad
RMSE_B=\sqrt{\sum_{i=1}^{N_w}e_{B,i}^2/N_w},\quad
\overline e_\Delta=\sum_{i=1}^{N_{\rm pair}}e_{\Delta,i}/N_{\rm pair}.
$$

N_w는 독립 웨이퍼 수, N_pair는 독립 짝 수. RMSE_D [nm], RMSE_B [mL], 평균 contrast 오차 [nm]. 짝의 두 측정량에 공통 오차가 있을 수 있으므로 차이의 표준불확도 u²(D_A−D_B)=u_A²+u_B²−2cov(D_A,D_B), 단위 nm². 공통 측정기 바이어스가 모두 제거되었다고 가정하지 않는다. 공간 오차는 고정 마스크에서 RMSE_map=√(Σ_j w_j(Dhat_ij−D_ij)²) [nm], Σw_j=1이다. 여러 위치를 여러 독립 wafer로 세지 않는다. 정의·불확도 전파는 수학적 계약, 실험 및 판정 설계의 근거: https://www.fda.gov/media/154985/download ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://doi.org/10.1214/23-AOS2276 .

사전 계약은 다음을 포함한다.

1. 사용 목적에 맞춰 T_D [nm], T_B [mL], T_Δ [nm]의 최대 허용오차를 소유자가 정하고, 제품 규격의 공차와 모델 오차 예산을 혼동하지 않는다. 실제 공장 숫자 not found. 물리 검증과 비용 판단의 허용치도 독립.
2. 새 결과 개봉 전 coefficient_version, 모델식, 검증 대상 장비·막·pad, 실제 입력·초기 상태, 측정 방법·마스크, 계측/입력/파라미터/수치 오차 산정법, 최소 검출 가능한 contrast 및 반복수 계획을 동결한다.
3. 개별 웨이퍼의 합격을 주장하는 경우 사전 설정한 확장 오차 U와 함께 |e|+U≤T인 경우 pass, |e|−U>T이면 fail, 그 사이 inconclusive로 둔다. U와 T는 같은 단위. 이는 기존 보고서의 guard band를 용도별 계약에 연결한 정책 제안이지 FDA나 NASA가 이 부등식을 CMP에 강제한다는 의미가 아니다.
4. 집단 평균 또는 순서 효과를 평가한다면 짝 수준의 신뢰구간을 사전 정의하고 [-T_Δ,T_Δ] 안에 완전히 들어오는지 보는 동등성 계약을 사용할 수 있다. 평균이 0과 유의하게 다르지 않다는 것만으로 동등성을 인정하지 않는다. 정적 대 동적 모형의 분리에는 각각의 사전 예측과 실제 ΔD를 대조하고 예측 불확도와 최소 실용 차이를 고려한다. 개별 wafer 판정과 집단 평균을 바꾸어 쓰지 않는다.
5. 모델에 맞도록 허용치를 늘리지 않는다. 실패 후 재학습은 새 버전으로 남기고, 다음 독립 검증 블록으로 보낸다. 유효한 독립 결과가 없으면 not found 또는 unvalidated.

계약의 전이 근거: FDA 2023 §V 단계 4–9 https://www.fda.gov/media/154985/download ; NASA 2024 §4.1.1.5 [M&S 43] 및 §4.2.5 [M&S 18] https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf . 이 계약은 실제 검증 결과가 아니며 이 글에서 어느 모델의 held-out 합격도 확정하지 않는다.

## 8. 경제·제어 관점: 수량 절약과 물리 정확도를 구분

[제안] 실제 제조 시뮬레이터의 CMP 레시피 비교는 물리 검증을 통과한 뒤 다음과 같이 한다.

$$
C(u)=c_s B(u)+c_t T_c(u)+c_{\rm waste}W(u)+c_{\rm rework}\Pr(\mathrm{rework}\mid u).
$$

u는 레시피/제어 이력, B [mL/wafer], c_s [원/mL], T_c [s/wafer], c_t [원/s], W [kg/wafer] 폐기물, c_waste [원/kg], c_rework [원/재작업 wafer], 확률 [-]. 식은 비용 항목 예이며 실제 슬러리 단가, 재작업 확률, 중복 비용 규칙은 not found. 비용계수는 물리계수와 별도 식별한다. 폐액에서 회수되는 액체·희석수·반응생성물을 어떻게 배부할지는 명시된 장부 경계에 종속되며, 총 공급량을 반응 소진량으로 간주하지 않는다.

목표를 예컨대 P(최종 두께가 승인된 범위 안)≥1−β, 소비량 한계, 승인된 운전 영역으로 제약하고 그 안에서 비용을 줄이는 제안은 광학 연마의 총 체류시간과 정확도 다목적 접근 및 MQL 공급 감소의 문제의식과 유사하다. 근거: https://doi.org/10.37188/lam.2024.021 ; https://doi.org/10.3390/app132111664 . β는 사용 목적의 위험허용수준이며 임의 숫자를 부여하지 않는다. 학습 모델의 평균오차가 작다는 것만으로 현장 불량확률을 검증했다고 주장하지 않는다. 제어기에는 검증된 레시피 후보에 한하여 불확도와 안전 포락선을 전달하고 검증되지 않은 extrapolation의 최적값은 자동 적용하지 않는다. 신뢰성 근거: https://www.fda.gov/media/154985/download ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .

## 9. 최근 동향과 TAKT 적용 순서

| 연도 | 추가 자료·발전 | 전이 판정 |
|---|---|---|
| 2021 | Zhang & Wang의 time-variant TIF, Wieland et al.의 실용 식별성, Cai et al.의 reference GPR | 시간 이력·독립 식별·예측 불확도. https://doi.org/10.1016/j.ijmecsci.2021.106795 ; https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1007/s00170-021-07427-2 |
| 2022 | RIFTA 재현 소프트웨어 고정 버전 | 공간 연산 검증에 우선, CMP 물리 검증 아님. https://doi.org/10.5281/zenodo.6245946 |
| 2023 | 광학 연마의 공구 마모·탄성 계측, MQL, drift conformal 및 FDA 최종 지침 | 독립 소모품 상태·공급 경계·용도별 판정. https://doi.org/10.1364/AO.476547 ; https://doi.org/10.3390/app132111664 ; https://doi.org/10.1214/23-AOS2276 ; https://www.fda.gov/media/154985/download |
| 2024 | 반복 하중 재충전, 최소 정보성 실험, CCOS 역문제 종설, NASA 표준 B | 전환 시험·실험예산·공간 제어·검증범위. https://doi.org/10.3901/JME.2024.03.203 ; https://www.nature.com/articles/s41540-023-00325-1 ; https://doi.org/10.37188/lam.2024.021 ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| 2025 | 정량 공급 EHL, CUDO, 생산 CMP 공간 VM 온라인 발행 | 체제 변화, 공간 계산 속도, 시간순 holdout. https://doi.org/10.1016/j.triboint.2025.110940 ; https://doi.org/10.1364/OE.577940 ; https://link.springer.com/article/10.1007/s10845-025-02753-8 |
| 2026 | 생산 CMP VM 정정/권호, 해석 가능한 하이브리드 HyMech, NASA companion handbook B | 데이터 공개 제한 확인, 잔차 모델 후보, 검증 근거 관리. https://doi.org/10.1007/s10845-026-02872-w ; https://doi.org/10.1016/j.compchemeng.2026.109634 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 |

[제안] 구현 우선순위는 다음과 같다. 첫 단계는 기본 Preston+실제 공급 적산 및 단위/복원 시험; 다음 단계는 독립 센서·tracer 계측을 바탕으로 q-only와 공급-수요·동적 모델을 구분하는 시험; 세 번째는 출력별 검증 범위 및 사전 contract를 등록한 신규 wafer 검증; 네 번째는 실제 공간 계측 확보 시 저차원 영향행렬; 마지막으로만 잔차 학습과 제한 최적화. 비용 절약과 throughput은 검증된 물리 출력 위에서 계산한다. 데이터가 없는 상태에서 모델 기능의 복잡성을 늘리는 것을 정확도 승격으로 계산하지 않는다.

공통 엔진에 추가할 계약 필드 예: model_version; coefficient_source_type (direct_measurement / independent_calibration / literature_analogy / assumed); observed_quantity와 단위; source_url, original_table_figure, source_hash; calibration_group_id; holdout_group_id; applicable_material_recipe; validated_domain_by_output; input_pedigree; uncertainty_model; predeclared_tolerance; model_risk; verdict; unresolved_reason. 이 필드명 및 우선순위는 본 보고서의 연구상 선택이다. 근거: NASA M&S 43,45–46,18,32 https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; FDA 2023 https://www.fda.gov/media/154985/download .

## 10. 접근 한계와 남은 일

- GitHub의 기존 일반 보고서 전문을 읽고 본문의 출처 목록과 주제 구성을 확인했다. 기존 조사와 같은 수치·문헌의 재열거는 피했다.
- 공개 전문으로 확인한 핵심 자료: Suratwala 저자 PDF(텍스트·표·그림 캡션), Gevertz & Kareva의 본문, 광학 CCOS 종설, Breidung et al. 최신 원문 및 정정 안내, NASA 표준, FDA 전문, RIFTA 공개 저장소/Zenodo. FDA와 NASA PDF의 스크린샷도 확인했다. LLNL PDF 스크린샷은 cache miss로 실패했으므로 그림의 실제 픽셀을 판독한 것이 아니라 본문·표·캡션을 확인한 것으로 기록한다.
- 일부 ScienceDirect, MDPI, PubMed 원문 열기가 403/429/CAPTCHA로 실패했다. Zhang & Wang, Sun, Ni, HyMech, Cai 등은 확인된 출판사 공개 초록/서지 또는 저자 공개 서지의 범위만 사용했다. 해당 자료의 원시 표, 교정 불확도, 전이 계수 또는 상세 알고리즘을 확인했다고 주장하지 않는다. Archard 고전 원문은 역사적 차원 비교를 위한 서지이며 전문 직접 확인은 미실시. 이번 조사는 체계적 문헌고찰의 완전성을 보장하지 않는다.
- RIFTA의 공개 ZIP 및 저장소 data 경로는 확인했으나 다운로드와 코드 실행, 배열 provenance는 확인하지 않았다. 2025/2026 CMP VM 데이터는 생산 기밀이다. 새 CMP raw pressure×flow sweep maps, 독립 Q50·S50·η·τ 및 zone J, 실제 측정 불확도, 실제 새 검증 결과: not found.
- 기존 모델, 데이터·공정 레시피 및 소유자 판정이 미제공이므로 공급-수요 무차원화, 광학 영향행렬, 실험 우선순위, guard band와 비용 목적을 연구 제안으로 선택했다. 실제 장비 안전범위나 사용자 최종 결정을 대신하지 않는다. 위 제안식은 구현 및 실측 검증을 아직 거치지 않았다.

## 11. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것과 출처 URL

| ID | 바뀌는 것 | 근거 URL(전체) |
|---|---|---|
| S111-A01 | 헤드 하중·국소 접촉 전달과 제거 형상, pad-age를 독립 계측 | https://doi.org/10.1364/AO.476547 ; https://www.osti.gov/servlets/purl/2203635 |
| S111-A02 | 총 유량 적산과 실제 접촉부 공급/체제 분리, q-only 가설을 반증 | https://doi.org/10.1016/j.triboint.2025.110940 ; https://doi.org/10.3901/JME.2024.03.203 ; https://doi.org/10.3390/app132111664 |
| S111-A03 | 고정 공간 계수부터 영향행렬로 확장, 시간 불변 가정을 확인 | https://doi.org/10.1016/j.ijmecsci.2021.106795 ; https://doi.org/10.37188/lam.2024.021 ; https://doi.org/10.5281/zenodo.6245946 |
| S111-A04 | 독립 계수와 조합 계수를 구분하고 profile likelihood로 최소 교정시험 설계 | https://doi.org/10.1016/j.coisb.2021.03.005 ; https://www.nature.com/articles/s41540-023-00325-1 |
| S111-A05 | 실제 wafer 시간순 holdout·그룹별 검증; VM은 독립 실측 대체물로 쓰지 않음 | https://doi.org/10.1007/s00170-021-07427-2 ; https://link.springer.com/article/10.1007/s10845-025-02753-8 |
| S111-A06 | drift와 예측구간 coverage를 점검하고 제한된 잔차 학습만 비교 | https://doi.org/10.1214/23-AOS2276 ; https://doi.org/10.1016/j.compchemeng.2026.109634 |
| S111-A07 | 동일 공급량 역순 실험에서 정적/동적 응답을 독립 비교; tolerance를 결과보다 먼저 확정 | https://doi.org/10.3901/JME.2024.03.203 ; https://www.nature.com/articles/s41540-023-00325-1 ; https://www.fda.gov/media/154985/download |
| S111-A08 | 평균 제거·공간 맵·소비별 검증 범위를 분리하고 한계/결손을 공개 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; https://www.fda.gov/media/154985/download |
| S111-A09 | 실제 검증 영역 안에서만 체류시간·슬러리 비용의 제약 최적화를 실행 | https://doi.org/10.37188/lam.2024.021 ; https://doi.org/10.1364/OE.577940 ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
