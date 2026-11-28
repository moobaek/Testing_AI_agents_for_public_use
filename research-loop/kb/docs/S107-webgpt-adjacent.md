---
id: S107-webgpt-adjacent
question_id: S107
domain: semiconductor-processes
source: webgpt-adjacent
title: 스퍼터 증착의 막 두께 분포와 전력 소모
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PVD 행의 공정 모델·실측 연결 한계
---
# S107 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S107 연구보고서 — 스퍼터 박막 두께 지도: 이웃 산업의 영향함수, 수송 축약, 식별 가능한 보정과 2021–2026년 검증 방법

조사일: 2026-11-29 (한국 시간). 조사 범위: 2021–2026년에 공개된 광학·방사광 시설의 코팅, 로봇 도장, 이온빔 가공, 입자 수송, 축약모델, 제조 가상 계측, 실험설계·통계적 검증 및 고신뢰 산업의 모델 승인 절차. Deep Research는 사용하지 않았다.

## 0. 기존 조사와의 관계 및 결론

먼저 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S107/webgpt.md (읽은 blob SHA 15e53676aab39c7cd19417bcceedef2552b26759)를 확인하였다. 그 보고서는 유한 면원 LOS, 침식 지도, 직접/산란 수송 분리, Keller–Simmons 경험식, 각도·수율·압력-거리 계수, 기존 D1–D5 실험 지도, H1–H4 검증 계획과 GUM/ASME 불확도를 이미 다룬다. 이를 다시 조사 목록으로 복제하지 않고, 새 근거로 무엇이 달라지는지 평가한다. 예외적으로 그 보고서가 원문 접근에 실패하여 후보로만 남긴 Bian 등(2026)의 논문은 이번에 공개 PDF 본문과 수치표를 확보했기 때문에 재검토한다.

**최우선 권고: 물리적으로 정규화된 직접/충돌 후 수송행렬과, 실제 정지 증착으로 측정한 영향함수 기반 대체 모델을 나란히 구현하되 하나의 통합 검증 계약으로 경쟁시킨다.** 방사광 광학 코팅 분야에서는 실제 정지 증착의 공간 응답을 측정한 다음 이동 속도/노출시간으로 원하는 두께를 합성한다. 원자로 입자 수송에서는 무충돌 성분과 충돌 성분을 서로 다른 수치 정밀도로 계산하는 방식이 연구되고 있다. 제조 가상 계측에서는 17점 두께의 공개 데이터가 생겼지만 장비·좌표·단위의 익명화 때문에 물리 검증과 예측 검증을 분리해야 한다. 각각의 원전: https://doi.org/10.1107/S1600577523003697 ; https://doi.org/10.1016/j.jcp.2024.113253 ; https://doi.org/10.5281/zenodo.16881338 .

이번 조사의 가장 직접적인 추가 증거는 Bian, Han, Deng, Gao, Zhang, Yang(2026, Scientific Reports, article in press, 2026-11-17 공개)의 49점 정규화 두께 지도이다. Al/Ar, 8 kW, 0.7 Pa, 145 s 조건에서 자기장 구성만 바꾼 두 사례에 단일 보정 폭을 재사용했다. 그러나 거리 변경 사례에는 다른 폭을 사용했고, 절대 두께 검증은 아니다. https://doi.org/10.1038/s41598-026-78632-w ; https://www.nature.com/articles/s41598-026-78632-w_reference.pdf .

| 질문 | 이웃 분야로부터의 새로운 답 | 판정 |
|---|---|---|
| (a) 무엇을 계측할 것인가 | 명목 레시피와 실제 노출 이력뿐 아니라 정지 증착 응답, 위치·속도 및 마스크를 독립 계측 | ESRF 광학 코팅의 실험 선례; 스퍼터 어댑터 설계에 직접 이전 가능 https://doi.org/10.1107/S1600577523003697 |
| (b) 어떤 축약식인가 | 무충돌/충돌 후 수송의 질량 보존형 행렬 + 별도의 실측 전체 영향함수; 움직임은 시간적 합성 | 입자 수송의 구조 이전; 계수 이전은 금지 https://doi.org/10.1016/j.jcp.2024.113253 ; https://doi.org/10.1107/S1600577523003697 |
| (c) 어떤 계수와 범위인가 | 정지 응답의 폭/절대율, 소스 공간 분포 및 독립 검증 오차를 장비별로 저장; 최근 Gaussian 폭은 역추정값 | 물리계수와 경험계수 분리 https://doi.org/10.1038/s41598-026-78632-w |
| (d) 어떤 공개 데이터인가 | 49점 Al 지도와 17점 산업 PVD CSV는 서로 보완; 광학 선형 단면도 활용 | 전자는 상대 형상 검증, 후자는 통계 예측, 광학은 이동/마스크 모듈 검증 https://www.nature.com/articles/s41598-026-78632-w_reference.pdf ; https://zenodo.org/records/16881338 ; https://doi.org/10.1107/S1600577523003697 |
| (e) 검증을 어떻게 할 것인가 | 조건 단위 봉인, 독립 실험계수, 위험도별 판정, 웨이퍼 단위 오차구간 | 제안; 아직 실제 실행·승인하지 않음 https://standards.nasa.gov/node/263 ; https://doi.org/10.1561/2200000101 |

### 0.1 가정과 근거 수준

- [확립] 보존법칙, 수학적 정의 또는 명시된 조건에서 관측한 실험 결과.
- [통상] 해당 이웃 분야에서 문헌상 사용하는 방법. 산업 전체의 법적 의무나 보편 정확도를 뜻하지 않는다.
- [조건부/논쟁] 경험식 선택, 모델 간 우열, 외삽 가능성, 불완전한 식별과 불확도에 관련한 판단.
- [제안] 본 공통 물리 엔진에 대한 새 설계·시험. 문헌 실험 결과와 분리한다.
- [not found] 이번 공개 자료 조사에서 확인하지 못함. 실제 부재를 단정하지 않는다.

우선 대상은 평면 기판 위의 증착 두께, 비반응성 Ar와 금속 타깃, 일정하거나 기록된 전력, 재현 가능한 타깃·기판 배치이다. 광학 코팅의 반응성 증착, 곡면, 제거 가공은 비교용이며 반도체 레시피에 그대로 이식하지 않는다. 공장 시뮬레이터의 상위 틱이 아니라 공정 내부의 초 단위 시간과 셔터 이벤트로 적분한다. 엔진의 공통 좌표계·단위·상태 복원·검증 관리와 공정별 어댑터를 분리한다(사용자 제공 02-COMMON-ENGINE-BRIEF.md, 내부 설계 문맥). 공정의 실제 합격 허용치와 설비 교정 자료는 not found.

## 1. (a) 이웃 분야의 공정 경계: 입력 이력과 정지 응답을 독립 계측

### 1.1 방사광 광학 부품 — 움직이는 기판의 증착을 정지 응답에서 예측

Patrice Bras, Christian Morawe, Sylvain Labouré, François Perrin, Amparo Vivo, Raymond Barrett(2023), X-ray mirrors with sub-nanometre figure errors obtained by differential deposition of thin WSi2 films, Journal of Synchrotron Radiation 30, 708–716. ESRF의 원 논문: https://doi.org/10.1107/S1600577523003697 ; https://journals.iucr.org/s/issues/2023/04/00/ye5032/ .

[확립: 해당 실험] §2의 DC WSi2 증착은 200 W, 타깃 전력밀도 0.9 W/cm², 거리 92 mm, 공정압 0.1 Pa, 베이스압 10^-5 Pa 조건이며 정지 중심률 0.32 nm/s를 사용하였다. §3.2/Fig.6의 2 및 24 mm 개구에서 정지 증착 프로파일의 FWHM은 각각 2.6 및 25 mm였다. XRR 공간 샘플링 간격은 각각 0.5 및 2 mm이다. 이는 마스크 개구가 실제 공간 응답 폭과 같다고 단정할 수 없음을 보여준다. 위 원문 §§2–3과 Fig.6 참조.

[통상/이전 가능] 정지 증착을 먼저 하여 중심 속도 R과 상대 공간 함수 f를 얻고, 별도의 이동 증착에서 실제 모터 속도로 적분한다. 원 논문 Eq.(1)의 관계를 엔진에 맞게 쓰면:

$$
h(x_s)=\int_{-S}^{S}\frac{R f(x_m-x_s)}{v(x_m)}\,dx_m.
$$

- x_s, x_m [mm]: 기판 좌표, 이동 스테이지 좌표; S [mm]: 스캔 범위.
- R [nm/s]: 지정 조건에서 정지 중심 증착률; f [무차원]: 중심값으로 정규화한 정지 응답.
- v [mm/s]: 경로상의 실제 양의 속도. 역주행·정지·셔터는 위치 적분 대신 시간 적분으로 처리.
- h [nm]: 증착 두께. R·dx/v의 단위가 nm이다.

원식: https://doi.org/10.1107/S1600577523003697 . 이 모델은 압력·전력·타깃이 바뀌지 않는 동안 정지 응답을 합성하는 조건부 모델이다. 공정별 이동 경로를 실제 제어 이력으로 입력한다는 점이 기존 S107의 정적 LOS 구현에 추가할 가치다.

[한계] ESRF 결과 중 300 mm 거울의 표면 형상 RMS 3.87→0.19 nm (일부 에지 제외 시 0.14 nm)는 막 두께의 예측 RMSE가 아니다. 매몰 계면에서의 광학 효과 등 계측 해석 문제를 저자가 논의하였다. 기판 위치 정확도 약 0.1–0.2 mm, XRR 위치 약 0.1 mm 등도 두께 불확도 자체가 아니다. 막 두께 점별 표준불확도와 전체 구동 로그 공개 데이터는 not found. https://journals.iucr.org/s/issues/2023/04/00/ye5032/ .

### 1.2 계측 계약 — 레시피가 아니라 입력·전달·출력의 실측 연결

[제안] 기존 S107에 이미 정한 거리/압력/전력/시간 단위를 유지하고, 이웃 코팅 및 로봇 가공에서 관찰된 독립 응답과 경로 계측을 추가한다.

| 입력·출력 | 단위 / 계측 정의 | 새로 필요한 필드 / 이전 근거 |
|---|---|---|
| 타깃–기판 거리 | d [m], 실제 노출면의 기준 수직 거리; 경사/마모는 위치별 L [m] | 타깃 면·기판 면의 좌표 및 법선, 위치오차·평행도, 마스크 위치. 단순 홀더 간격과 구별 https://doi.org/10.1107/S1600577523003697 |
| 압력 | p(t) [Pa], 공정 중 절대압; 별도 베이스압 | 센서 식별자, 원래 단위, 교정, 가스 종류 및 온도, 실제 읽음값과 설정값. 동일 압력이라도 공간 응답을 다시 확인 https://doi.org/10.3390/coatings11050599 |
| 전력 | P(t) [W], DC 실제 V(t)I(t)의 크기 또는 순전달 전력과 정의 | 각 타깃 채널의 전압·전류·전력, 제어방식, 펄스와 평균시간, 전력밀도는 활성면적 [m²] 명시. 공개 명목값과 실측 로그 구분 https://doi.org/10.1038/s41598-026-78632-w ; https://doi.org/10.1107/S1600577523003697 |
| 증착시간 | t_dep=∫g(t)dt [s], g∈[0,1]은 노출/셔터 상태 | 모터 엔코더 각도·좌표·속도, 실제 셔터 이벤트, 점화/프리스퍼터, 정지 구간. 스테이지와 소스/자석 중 무엇이 회전하는지 구별 https://doi.org/10.3390/coatings11050599 ; https://doi.org/10.1038/s41598-026-78632-w |
| 정지 응답 | F(x,y) [nm/s], 일정 시간 증착의 두께 변화/노출 초 | 마스크·기판 종류·타깃 수명·입력 조건 및 반복 기록, 절대율 R과 모양 f 별도 보관 https://doi.org/10.1107/S1600577523003697 |
| 최종 두께 | h(x,y) [nm], 초기 두께 차감, 좌표별 반복 및 계측법 | XRR/분광 타원계/단차계의 교정과 측정 모델, 점 좌표, 엣지 제외, 반복 wafer ID, 정규화 분모 https://doi.org/10.1038/s41598-026-78632-w ; https://doi.org/10.1107/S1600577523003697 |
| 소스 독립 관측 | q(s) [m^-2] 정규화 소스 분포, 별도 질량방출 [kg/s] | 침식 지도·방향성 검출기·Hall 자기장 지도를 서로 다른 관측량으로 등록. 자기장→소스는 추정 모델임 https://doi.org/10.1038/s41598-026-78632-w |

실제 공정의 전력·압력·위치 계측 불확도, 누적 노출 시간의 동기화 오차 및 타깃 마모별 정지 응답 원시 시계열을 한꺼번에 공개한 데이터: not found. 위 표는 확보할 계측 항목이지 장비가 이미 존재한다는 주장이 아니다.

## 2. (b) 이웃 분야의 축약 수송 모형 — 무충돌과 충돌 후의 계산비용을 분리

### 2.1 원자로/방사선 수송: 같은 입자가 아니라 같은 방정식 구조

Krotz, Hauck, McClarren(2024), A hybrid Monte Carlo and discrete ordinates method for time-dependent radiation transport, Journal of Computational Physics 514, 113253. https://doi.org/10.1016/j.jcp.2024.113253 ; 저자 공개본 https://arxiv.org/abs/2312.04217 . Whewell, McClarren, Hauck, Shin(2023), Nuclear Science and Engineering, https://doi.org/10.1080/00295639.2022.2154119 ; Whewell, McClarren(2026), Nuclear Science and Engineering, https://doi.org/10.1080/00295639.2025.2489778 .

[확립: 수치 연구 범위] 이 계열은 무충돌 성분을 더 직접적으로 표현하고 충돌 성분을 다른 방법/격자로 풀거나 재매핑하는 하이브리드 전략을 연구한다. 해당 연구의 수치 벤치마크에서 얻은 계산비용 절감이 금속 원자의 실제 가스 수송 시간이나 정확도를 보증하는 것은 아니다. 스퍼터에서 동일한 가속률을 확인한 자료: not found.

[제안된 유도] 배경 기체와의 선형 충돌을 가정한 입자 분포 f(x,v,t) [atom m^-3 (m/s)^-3], 위치 x [m], 속도 v [m/s], 시간 t [s], 소스 Q [f/s]를 두자.

$$
\partial_t f+\mathbf v\cdot\nabla_x f=Q+\mathcal C f,
$$

$$
\mathcal C f(\mathbf v)=
\int W(\mathbf v'\to\mathbf v)f(\mathbf v')\,d^3v'
-\nu(\mathbf v) f(\mathbf v),\qquad
\nu(\mathbf v)=\int W(\mathbf v\to\mathbf v')\,d^3v'.
$$

W는 속도공간 전이율 밀도 [s^-1 (m/s)^-3], ν [s^-1]는 총 충돌률이다. 탄성 산란 등 입자수가 보존되는 충돌에 한정하였다. 흡수·이온화·화학반응이 존재하면 해당 채널을 별도로 추가해야 한다. 무충돌 분포 f_b와 한 번 이상 충돌한 f_c의 분해 f=f_b+f_c에서:

$$
(\partial_t+\mathbf v\cdot\nabla)f_b=Q-\nu f_b,
$$

$$
(\partial_t+\mathbf v\cdot\nabla)f_c=\mathcal C f_c+
\int W(\mathbf v'\to\mathbf v)f_b(\mathbf v')\,d^3v'.
$$

두 식을 합하면 원래 수송식으로 돌아온다. 무충돌 경로의 생존률은 B=exp(-∫ν dt)이다. 공간 균일한 정지 배경가스와 고정 유효 전충돌 단면적의 특수 근사에서는 ν≈|v|pσ/(k_B T_g)로 두어 기존 S107의 exp(-L/λ)와 연결한다. 실제 배경 열운동과 충돌 에너지 의존성은 상대속도로 평균해야 한다. 기판의 도달 원자 플럭스는 기판 외향법선 n에 대해

$$
J_N=\int_{\mathbf v\cdot\mathbf n<0}
|\mathbf v\cdot\mathbf n| f\,d^3v
\quad[\mathrm{atom\,m^{-2}\,s^{-1}}].
$$

이 수식은 위 수송 구조를 금속 원자 문제에 적용한 본 보고서의 유도이지 위 방사선 논문에 있는 스퍼터 계수의 인용이 아니다. 물리적 구조의 참고: https://doi.org/10.1016/j.jcp.2024.113253 . 핵분열·광자 상호작용·중성자 산란 단면적·에너지 그룹을 금속–Ar 계수로 전용하지 않는다. 동일 장비의 에너지·각도 분해 충돌률 원시 측정: not found.

### 2.2 온라인 시뮬레이션에 필요한 것은 입자 하나하나가 아니라 보존형 전달행렬

[제안] 타깃 패치 i의 총 방출 질량률 s_i [kg/s], 기판 셀 j의 면적 A_j [m²], 충돌 유형별 도달 확률 행렬 B_ji, C_ji [무차원]을 둔다. B는 무충돌로 직접 도달, C는 1회 이상 기체 충돌 후 도달이다. 벽/마스크/타깃 재도달 손실을 각각 l_i^wall, l_i^mask, l_i^target 등으로 기록한다. 반사나 재방출을 따로 추적할 때만 추가 채널로 계산한다.

$$
B_{ji},C_{ji},l_i^\ell\ge0,\qquad
\sum_j(B_{ji}+C_{ji})+\sum_\ell l_i^\ell=1.
$$

$$
\Delta m_{j,k}=\Delta t_k g_k S_{jk}
\sum_i(B_{ji,k}+C_{ji,k})s_{i,k},
$$

$$
h_{j,k+1}=h_{j,k}+10^9\frac{\Delta m_{j,k}}{\rho_{f,jk}A_j}\quad[\mathrm{nm}].
$$

S∈[0,1]은 부착 확률, ρ_f [kg/m³]는 증착된 층의 밀도, Δt [s]이다. 재스퍼터링을 무시한 식이며, 부착되지 않은 질량 (1-S)분은 손실/재수송 원장으로 별도 기록한다. 기존 막에서 제거되는 질량이 있으면 음의 순증착률과 질량 원장을 명시한다. 셔터 닫힘이 방출 자체를 멈추는지, 웨이퍼만 가리는지 구별하고 후자에서는 마스크 손실로 보낸다. 상기 식과 보존 제약은 직접 유도한 구현 사양이다.

오프라인 고충실 수송에서 최초 충돌 발생 여부와 마지막 도달면을 기록해 B/C를 각각 추정하고, 온라인에서는 질량률만 행렬곱한다. 원자로 수송에서 분리 계산한 발상: https://doi.org/10.1016/j.jcp.2024.113253 ; https://doi.org/10.1080/00295639.2025.2489778 .

| 상태 | 빠른 경로 | 정밀/대체 경로 |
|---|---|---|
| 충돌 낮음, 형상 단순 | 기존 LOS 적분 B; C 생략 여부는 목표량 오차로 판단 | 오프라인 MC로 C가 작음을 확인 |
| 충돌/거리 변경 | 독립 보정한 B/C 전달행렬 | 수송 MC의 압력·온도·거리별 샘플, 검증 후 보간 |
| 같은 장비 고정 운전 | 실측 전체 영향함수 F | 동일 조건의 물리 모델과 병행 비교 |
| 비대칭·마스크·부분 회전 | 2D 좌표 및 자세 이력; 1D 평균만 사용하지 않음 | 실제 2D 맵/마스크 모델 |
| 검증 밖의 화학·고전력·가스 | out-of-domain | 별도 플라즈마/반응/이온 수송 모델 |

[제안] 압력/거리/전력 등을 표본점 z_l에서만 계산했다면 검증된 셀 안에서

$$
T(z)=\sum_l w_l(z)T(z_l),\quad w_l\ge0,\quad \sum_l w_l=1.
$$

여기서 T는 B,C, 손실 채널을 합친 확률 행렬이다. 볼록 결합은 보존식과 비음수성을 유지한다(대수적으로 각 열 합을 취하면 1). 그러나 실제 물리의 비선형성을 재현한다는 보증은 없으므로 보간 내부도 별도 검증한다. 일반 SVD를 무조건 잘라 쓰면 음수나 열 합 위반이 생길 수 있다. 양의 원형 행렬 조합 또는 보존 제약을 걸고, 절대 두께뿐 아니라 에지 잔차를 점검한다.

축약모델의 학습과 구조 제약의 최근 참고: Kramer, Peherstorfer, Willcox(2024), Annual Review of Fluid Mechanics 56, 521–548, https://doi.org/10.1146/annurev-fluid-121021-025220 ; Sawant, Kramer, Peherstorfer(2023), Computer Methods in Applied Mechanics and Engineering, https://doi.org/10.1016/j.cma.2022.115836 . 이 문헌의 특정 안정화 계수나 성능 수치를 우리 공정에 옮기지 않는다. 스퍼터링 전달행렬의 적정 랭크·표본 수·보간 오차 범위: not found.

## 3. (b,c) 광학 코팅·로봇 도장·이온빔 가공: 영향함수와 제어 역문제

### 3.1 실측 전체 영향함수 모델을 물리 모델의 경쟁자로 둔다

[제안] 기판 위치 x [m], 시각별 상대 자세 변환 T(t), 상태 벡터 z(t)=(p,P,d,타깃 상태,가스 등), 정지 증착률 F(x;z) [nm/s]라면

$$
h_j(t_f)=h_j(0)+\int_0^{t_f}g(t)F(T(t)x_j;z(t))\,dt.
$$

이산시간 구현:

$$
h_j^{k+1}=h_j^k+g_k\Delta t_k F(T_kx_j;z_k).
$$

자세 T의 좌표변환 방향은 기판 고정 좌표→소스 좌표로 명시한다. 시각별 전체 F가 이미 무충돌·산란·부착·밀도 등을 포함해 측정된 값이라면 다시 exp(-L/λ), S 또는 밀도 환산을 곱하지 않는다. 측정된 F를 기하 변경에 적용하려면 그 변경을 포함한 F(z) 테이블이 필요하다. 근거: Bras 등(2023), https://doi.org/10.1107/S1600577523003697 .

Huang, Jiang, Yao, Zhang, Wang, Qi(2021), Controlling Film Thickness Distribution by Magnetron Sputtering with Rotation and Revolution, Coatings 11, 599. https://doi.org/10.3390/coatings11050599 ; 공개 본문 https://www.mdpi.com/2079-6412/11/5/599 ; 저자 공개본 https://www.researchgate.net/publication/351725106_Controlling_Film_Thickness_Distribution_by_Magnetron_Sputtering_with_Rotation_and_Revolution .

[해당 연구] X선 다층막을 위해 빠른 입자와 느린 입자의 모델을 행성 운동 장치와 결합하고 실험을 통한 역추정 후 회전·공전 속도 곡선을 제어한다. Table 1: W 50 W/327 V, Si 150 W/436 V, Ar 약 2 mTorr(0.266 Pa), 20 sccm, 타깃–기판 거리 120.5 mm, 공전 반경 340 mm. Fig.6은 서로 다른 공전 속도 조합의 반경별 주기 두께를 보여준다(15 mm 지점 기준 정규화). Fig.9는 계산한 공전 속도 제어곡선이며, 저자는 최종 XRR 두께 오차 1% 미만을 보고했다. 정확한 원시 좌표·절대 두께·시간 동기화 이력·두께 측정의 합성 표준불확도는 not found. 해당 수치를 평면 웨이퍼의 단일 금속막 예측 정확도로 인용하지 않는다. 출처: 위 논문 §§3–4 및 Table 1, Fig.6/9.

Table 2의 W/Si 방출 각도 계수 0.7/0.6, 확산 계수 표기값 0.8/0.7은 최종 프로파일을 이용한 역추정이다. 표에 운동량 산란 단면적 5.1×10^-22 및 6.2×10^-22 mm²로 인쇄되어 있으나 단위·수치의 독립 확인이 되지 않았다. 이를 m²로 임의 수정하거나 물리 상수로 등록하지 않는다. 확산 계수의 실제 SI 물성으로서의 해석, 공분산과 독립 직접측정: not found. 근거 https://doi.org/10.3390/coatings11050599 (Table 2). 이 사례가 보여주는 것은 시간·공간 노출을 최적화하는 방법이지 여러 역추정 계수의 물리적 참값이 아니다.

### 3.2 다른 산업에서 동일 문제를 푸는 방법

Gleeson 등(2022), IEEE Transactions on Automation Science and Engineering 19, 1380–1391, https://doi.org/10.1109/TASE.2022.3156803 ; 공개본 https://research.chalmers.se/publication/529186/file/529186_Fulltext.pdf . 로봇 도장의 단일 시험 스트로크로부터 공간 도포 응답을 보간하고 표면 기하와 경로 최적화에 연결한다. §V와 Fig.6에서 실제 도포 폭·모양을 사용하며 단순 이상적 분포만으로 처리하지 않는다. 도료 액적의 분무·충돌·젖음 물성은 원자 수송으로 옮길 수 없다.

Kim, Lee, Kwon(2023), Journal of The Korea Society of Computer and Information 28, 209–216, https://doi.org/10.9708/jksci.2023.28.02.209 ; https://journal.kci.go.kr/jksci/archive/articleView?artiId=ART002934631 . 도장 거리와 속도 조건에서 얻은 실측 분포의 변환에 기반한 두께 추정과 인공신경망을 비교한 국내 연구이다. 현장에서는 복잡한 학습기보다 측정된 공간 응답과 기하 변환을 검증하는 것이 유용할 수 있다는 방법론적 선례이지 스퍼터에서 ANN보다 항상 좋다는 근거가 아니다.

Chen 등(2024), Journal of Manufacturing Processes 131, 1046–1060, https://doi.org/10.1016/j.jmapro.2024.09.081 . 열분사에서 거리·각도·속도에 의존하는 코팅 분포를 다룬다(공개 초록 확인). 열분사 입자 응고·열전달·충돌의 수치 계수는 이전하지 않는다. 세부 계수 표 및 스퍼터 적용 성능: not found.

Majhi 등(2024), Journal of Synchrotron Radiation 31, 706–715, https://doi.org/10.1107/S1600577524004594 ; https://journals.iucr.org/s/issues/2024/04/00/xl5032/ . 이온빔 표면 형상 가공은 실제 도구 영향함수(tool influence function)와 체류시간의 합성으로 제거량을 계산한다. Ji 등(2025), Optics Express, https://doi.org/10.1364/OE.578361 는 공간 주파수를 고려한 dwell-time 계산을 연구하였다. 제거량과 증착량은 부호가 다르고 이온빔 제거 수율은 스퍼터 도달 효율과 다르지만, 보정된 공간 응답으로 양의 체류시간을 결정하는 역문제는 이전할 수 있다.

### 3.3 제어·운영연구: 역문제를 푸는 동시에 모델의 빈틈을 악용하지 못하게 한다

[제안] 검증된 위치/노출 조건 l에서 측정 또는 계산한 F_jl [nm/s]를 만들고 각 조건의 노출 시간 u_l [s]를 결정 변수로 둔다. 원하는 두께 h*_j [nm], 이전 두께 h^0_j [nm], 목표 오차 가중치 w_j=A_j/∑A_j, 정규화 시간 행렬 D에 대해:

$$
\min_{u\ge0}\ 
\sum_jw_j\left(h_j^0+\sum_l F_{jl}u_l-h_j^*\right)^2+
\lambda\|Du\|_2^2
$$

$$
\sum_lu_l\le T_\max,\qquad u_l\le u_{l,\max}.
$$

첫 항 [nm²], D가 무차원 차분행렬이면 λ [nm²/s²], T_max [s]. 제한된 회전/속도/가감속/전력 및 셔터 지연을 실제 실행 제약으로 추가한다. 필요하면 총 에너지 E=∑_l P_l u_l [J]에 예산을 두고, 두께 오차와 시간을 별도 목적함수로 Pareto 비교한다. 이 식은 optical dwell-time 및 도장 경로의 전이를 고려한 새 설계이지 특정 논문의 그대로인 목적식은 아니다. 참고 https://doi.org/10.1109/TASE.2022.3156803 ; https://doi.org/10.1107/S1600577524004594 ; https://doi.org/10.1364/OE.578361 .

F의 열들이 거의 같으면 서로 다른 dwell 조합이 같은 두께를 만든다. SVD F=UΣV^T의 작은 특이값에 대응하는 공간 패턴은 작은 계측 잡음에 민감하다. 선형 비제약 역해의 해당 성분은 1/σ_i로 증폭되는 것이 대수적 이유다. 양수 제약·시간 평활화·실행 경로 제약 및 독립 측정으로 해결한다. 고주파 두께 변화를 만들기 어려운 경우 목표치를 낮추거나 별도 마스크/소스를 선택한다. 모델 파라미터 자체를 최적화의 자유변수로 두어 목표를 맞춘 것처럼 만들지 않는다.

불확도 범위에 대해 예를 들어 각 모델 후보 F^(b)와 동일한 u에서 가장 큰 목표 오차를 최소화하는 강건 설계를 할 수 있다. 단, 모델 후보 집합이 실제 장비의 운전 변동을 포함한다는 증거가 있어야 하며 이것을 신뢰수준이라고 부르지 않는다. 실제 원가·품질 손실률, 타깃 수명별 소비비, 최적화 제약의 산업 공통값: not found.

## 4. (c,d) 2026년 추가 핵심 원전 — Bian 등의 49점 데이터와 유효 커널

Guodong Bian, Bo Han, Bin Deng, Feifei Gao, Xinhao Zhang, Wenming Yang(2026), Scientific Reports, DOI https://doi.org/10.1038/s41598-026-78632-w . 공개 article-in-press PDF https://www.nature.com/articles/s41598-026-78632-w_reference.pdf . 기존 일반 조사에서는 원문 미확보 후보였으나 이번에 본문, Table 1–2, Appendix Tables 3–6을 읽었다. 이 자료를 기존 보고서의 중복 인용으로 보지 않고 접근 실패 해소로 분리한다.

### 4.1 기존 침식 입력 대신 자기장 기반 소스와 하나의 전체 확산폭

[조건부] 저자는 타깃면의 수평 자기장 성분 B_H를 소스의 공간 가중치를 만드는 대리 변수로 사용한다. 회전하는 자석의 공간 분포를 시간적으로 적분하며, 기판 자체의 회전으로 혼동하면 안 된다. 본 연구에서 쓸 수 있는 정규화 표현은 q(s,t)=B_H(s,t)/∫_At B_H(s,t)dA_t [m^-2]이다. 실제 소스 질량률은 별도 보정해야 한다. 논문 Eq.(7), Fig.6–7 참조. 독립 자기장 구성에서 시뮬레이션과 측정 자기장의 RMSE가 1.54 mT이고 최대 상대 차이 4.7%라는 저자 결과는 자기장 검증이지 두께 검증이 아니다. https://www.nature.com/articles/s41598-026-78632-w_reference.pdf .

논문의 Eq.(9),(11)을 기판면 내 좌표 x 및 투영 중심 s_π [m]로 다시 쓰면:

$$
K_G(x\mid s_\pi)=\frac{1}{2\pi\sigma^2}
\exp\left(-\frac{\|x-s_\pi\|^2}{2\sigma^2}\right),
\quad K_G[\mathrm{m^{-2}}],
$$

$$
T_{ji}^{G}=\int_{A_j}K_G(x\mid s_{\pi,i})\,dA,\qquad
\sum_j T_{ji}^{G}\le1 .
$$

무한 평면 전체에서 적분은 1이나 실제 유한 웨이퍼는 일부만 받는다. σ [m]는 방출각도와 기체수송의 복합 효과를 대변하는 경험 폭이다. 이 식은 산란된 성분만이 아니라 전체 도달분포의 모델이다. 기존 S107의 충돌 이후 조건부 커널 C와 같은 뜻으로 결합하여 LOS까지 중복 계산하지 않는다. 또한 유한 기판에 맞춰 합을 강제로 1로 정규화하면 장외 손실을 숨긴다. 출처: 위 PDF Eq.(9)–(11).

[조건부/논쟁] 논문의 Gaussian과 cosine 대안은 같은 장비에서 비교한 서로 다른 간략 기술이다. 기존 일반 조사처럼 각도 분포·가림·실제 전충돌 단면적·산란 후 재도달을 보존적으로 분리한 LOS 모델 전체를 상대 후보로 평가한 것은 아니다. 그러므로 이번 연구의 Gaussian 우세를 모든 저압/고압 장비에서 cosine 방출이 틀렸다는 주장으로 확대할 수 없다. 저자 역시 일반적 부적절성을 주장하지 않는다. https://doi.org/10.1038/s41598-026-78632-w .

### 4.2 공개 실험 입력과 계수

| 항목 | 저자 보고 값과 조건 | 데이터의 의미 |
|---|---|---|
| 재료/가스 | Al 99.99%, Ar 99.999% | 네 케이스 공통 |
| 전력·압력 | 8 kW, 0.7 Pa | 명목 유지 조건, 실제 V/I/p 로그 not found |
| 동작·시간 | 자석 회전 60 rpm, 기판 실온, 145 s, 증착률 약 17 Å/s=1.7 nm/s | 명목 rate × time 약 246.5 nm(산술 규모 추정일 뿐 각 위치의 실제 절대 두께 아님) |
| 기판·거리 | 8인치 기판, Case 1–3 58.5 mm, Case 4 53.5 mm | 거리 외삽 분리 |
| σ | Case 1로 최소제곱 보정 47.6 mm; Case 2–3 재사용; Case 4 53.2 mm | 47.6–53.2 mm는 두 경험 폭의 범위이지 독립 측정된 물리적 평균자유행로가 아님 |
| 자기장 | 타깃면 수평 성분의 분포, Fig.7 | 해당 구성별 원시 격자 및 CAD/magnet 배치 파일 not found |
| 반복·계측 | 케이스당 증착 3회, 각 위치 두께 계측 30회, J.A. Woollam M-2000D 분광 타원계 | 저자 보고 측정 불확도 <0.02 Å (=0.002 nm); coverage factor, 절대 교정 및 전체 모델 불확도, 원시 반복별 두께 not found |

출처: https://www.nature.com/articles/s41598-026-78632-w_reference.pdf , magnetic field validation / experimental deposition conditions / calibration of effective transport parameter 절. 모든 단위 변환은 본 보고서의 산술이다. 특히 저자의 작은 계측 불확도를 전체 공정 정확도나 웨이퍼 간 재현성으로 대체하지 않는다.

### 4.3 공개 반경 및 2D 표의 위치와 재분류

- Table 1: 반경 0, 31.36, 62.76, 94.08 mm의 평균; 각 반경 점수 1, 8, 16, 24 (총 49).
- Appendix Tables 3, 4, 5, 6: Cases 1–4의 49점별 좌표, 실측·Gaussian·cosine 정규화 예측 및 상대 오차. 좌표 열은 표의 단위를 확인한 뒤 SI로 변환한다(수치 9.408과 본문 외곽 반경 94.08 mm의 배율 10 일치 점검 필요).
- Fig.7: 자기장 지도. Fig.8: 계산과 실측 지도. Fig.9: 잔차 분포. Table 2: 성능 비교.
- 각 케이스의 실측값은 그 케이스의 최대 실측 두께로 정규화. 절대 두께와 총 증착률의 검증은 아니다.
- 원시 측정 파일과 반복별 절대값은 공개 다운로드가 아니라 Data availability 절의 저자 요청 대상이다. 공개 수치표와 원시 로그를 구별한다.

출처: https://www.nature.com/articles/s41598-026-78632-w_reference.pdf (본문, Appendix 및 Data availability).

Table 2에서 추출한 비교(수치는 저자 계산; 새 재실행이 아님):

| Case | Gaussian 반경 평균 MAPE (%) / RMSE / 최대 상대오차 (%) | Gaussian 전체 49점 MAPE (%) / RMSE / 최대 상대오차 (%) | cosine 전체 49점 MAPE (%) / RMSE / 최대 상대오차 (%) |
|---|---|---|---|
| 1 (보정) | 0.67 / 0.0089 / 1.38 | 0.65 / 0.0081 / 1.57 | 1.37 / 0.0266 / 10.01 |
| 2 (동일 d, 폭 고정) | 0.67 / 0.0093 / 1.79 | 0.76 / 0.0089 / 1.99 | 2.45 / 0.0278 / 5.65 |
| 3 (동일 d, 폭 고정) | 0.51 / 0.0058 / 0.93 | 0.52 / 0.0063 / 1.23 | 2.24 / 0.0290 / 9.99 |
| 4 (d 변경, 폭 변경) | 0.74 / 0.0095 / 1.56 | 0.96 / 0.0128 / 2.36 | 3.08 / 0.0508 / 17.9 |

출처: 위 PDF Table 2. RMSE는 정규화 두께의 무차원 차이로, 0.0089는 정규화 두께 0.89 percentage point에 해당한다. 상대오차 %는 관측값으로 나눈 값이므로 같은 단위가 아니다.

[중요한 판정] 반경 평균 16개 비교점의 최대 상대오차 1.79%라는 요약을 전체 196점의 최대오차로 인용하면 잘못이다. 전체 위치에서 최대 2.36%이며, 가장 직접적인 폭 이전 시험은 Case 2,3이다. Case 4는 거리 변경과 함께 σ가 달라 엄격한 거리 홀드아웃이 아니다. 49개 점을 49개의 독립 웨이퍼로 간주하지 않는다. 이러한 구분은 기존 D1–D5보다 직접적으로 새로운 비교 정보를 제공한다. 동시에 공개된 자기장 그림의 원시 배열과 실제 이력·절대 두께가 없어 본 엔진이 동일 숫자를 재현했다고 주장할 수 없다.

## 5. (c,d) 추가 공개 자료와 최근 계수 — 이전할 수 있는 값과 이전하면 안 되는 값

### 5.1 광학 다층 코팅의 마스크/가스 레시피별 응답

Majhi 등(2026), Advanced Materials Technologies, e01364, https://doi.org/10.1002/admt.202501364 ; Diamond Light Source 공개 원문 https://publications.diamond.ac.uk/pubman/downloadpublicationdocument?publicationDocumentId=14462 .

해당 연구는 W/B4C 다층막의 공간 두께/주기 제어에 이동과 마스크를 사용한다. §2.2와 Fig.5–6을 참조한다. 베이스압 2.3×10^-8 mbar (=2.3×10^-6 Pa), 공정압 3.1×10^-3 mbar (=0.31 Pa), 90% Ar/10% N2, W 100 W에서 0.1368 nm/s, B4C 400 W에서 0.1748 nm/s라는 장비별 증착률이 보고되어 있다. Fig.5의 마스크 전후 횡단 프로파일, Fig.6의 다층 주기/공간 기울기는 마스크 및 운동 모듈 검증용 후보다. 반응성 가스와 복합막이므로 Cu/Al의 상수로 사용하지 않는다. 정확한 노출 이력, 원시 숫자 배열 및 점별 측정 불확도: not found. 출처는 위 공개 원문이며, 마스크 형상에 대한 그림 직접 화면 확인은 접근 문제로 수행하지 못했다.

### 5.2 최근 계수와 유효 범위를 구분한 추가 표

아래 수치는 전부 지정 논문에서 해당 조건으로 보고한 값이며 합쳐서 보편 범위를 만들지 않는다.

| 계수 / 관측 | 값, 측정·추정 조건 | 독립성 및 운전 창 한계 | 출처 |
|---|---|---|---|
| 전체 Gaussian σ | 47.6, 53.2 mm; Al 8 kW, Ar 0.7 Pa, d 58.5/53.5 mm | 막 두께 역추정; 독립 물성 아님. 압력/재료/전력 이전 not found | https://doi.org/10.1038/s41598-026-78632-w |
| W/Si 각도 분포 역추정 계수 | 0.7/0.6; W 50 W, Si 150 W, Ar 약 0.266 Pa, d 120.5 mm | 회전/공전 장비 보정값; 단면적 및 다른 계수의 독립 교정 not found | https://doi.org/10.3390/coatings11050599 |
| 정지 중심률 R | WSi2 0.32 nm/s, 200 W, 0.1 Pa, 92 mm | 정지 증착 실측 응답을 별도 이동 예측에 사용; 다른 타깃 조건의 속도 법칙 아님 | https://doi.org/10.1107/S1600577523003697 |
| 영향함수 폭 FWHM | 2.6/25 mm (마스크 2/24 mm) | 정지 두께 분포의 기하별 폭, 평균자유행로 아님 | https://doi.org/10.1107/S1600577523003697 |
| W/B4C 증착률 | 0.1368/0.1748 nm/s, 100/400 W, 0.31 Pa, Ar/N2 | 해당 다층막 장비 실험; 화학 조성 차이로 DC Al/Ar에 전용 금지 | https://doi.org/10.1002/admt.202501364 |

독립 측정한 금속–Ar 총 충돌 단면적의 에너지별 범위, 산란 후 웨이퍼 도달확률, 부착률, 동일 장비의 전력→절대 방출률 및 마모 변화의 신규 2021–2026년 보편 범위: not found. 기존 조사에 있는 값과 단위를 바꾸어 새 직접 실측값인 것처럼 등록하지 않는다.

### 5.3 제조업 가상 계측용 공개 산업 데이터

Amina Mević, Andreas Laber, Senka Krivic(2025), Advanced Process Control and Statistical Process Control Data for Thickness Prediction of AlCu and WTi Metal Layer in Semiconductor Manufacturing, Zenodo v1, https://doi.org/10.5281/zenodo.16881338 ; https://zenodo.org/records/16881338 . University of Sarajevo와 Infineon Technologies의 데이터 공개 사례.

공개 파일명은 X_pvd_AlCu.csv, X_pvd_WTi.csv, Y_pvd_AlCu.csv, Y_pvd_WTi.csv. X는 장비 센서 궤적의 집계 특성, Y는 공정 후 17점의 측정 두께 RAW_VALUE_t_i를 포함한다. 2026년 갱신판 https://zenodo.org/records/23442538 은 AlCu 쪽에서 변수 의미를 일부 더 드러내는 자료를 소개한다. 갱신판의 설명에서는 기밀 보호를 위한 스케일링 및 측정 좌표 제한 때문에 원래 SI 입력이나 정확한 위치를 복원할 수 없음을 명시한다. 17점은 웨이퍼 중앙에서 외곽 쪽을 포함하지만 정확한 r,φ, 장비 형상·물성·시간 이력·계측 불확도는 not found. 갱신판은 검색 시스템의 원자료 설명 발췌를 읽었으나 직접 페이지 열기가 실패했고, 실제 CSV 행을 다운로드하여 검증하지는 않았다. 위 URL 참조.

| 할 수 있는 평가 | 할 수 없는 평가 |
|---|---|
| 웨이퍼 한 건의 17점 벡터를 함께 예측; 평균 및 분포 요약량; 입력 변동에서 회귀 모델의 재현성 | p [Pa]·P [W]·d [m]와 직접 연결한 물리계수 검증 |
| 17점 동시 예측 오차, 보정과 테스트의 웨이퍼 단위 분할 | 정확한 2D/방사형 면적 가중 두께 지도 |
| 의미가 제공된 센서군의 민감도·가상계측 모델 후보 비교 | 익명/스케일링 변수의 값으로 물질 수지·절대률을 계산 |
| lot/시간/장비 ID가 있다면 그룹·순서 기준으로 검증 | 해당 ID가 없다면 시간적 미래 예측이나 장비 외삽을 입증했다는 주장 |

따라서 이 자료는 AMS의 관측·예측 계층의 후보이며 공통 물리 엔진의 실측 수송계수 승인 자료가 아니다. 제안된 용도 분리의 근거 https://zenodo.org/records/16881338 ; https://zenodo.org/records/23442538 .

### 5.4 2026년 ML 레시피 최적화 동향: 예측 잘함과 물리계수 독립 측정은 다르다

Dong 등(2026, SSRN preprint, 6월 공개), https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6876974 . Al 증착률의 공정/공간 입력에 Gaussian process 회귀와 다목적 최적화를 결합하는 사전공개 연구를 확인하였다. 공개 설명에서 수율·균일도 사이의 상충을 다룬다. 동료심사 확정, 원시 데이터·분할 방식·모든 측정 불확도 직접 검증: not found. 최적화된 후보 레시피의 실제 독립 실험 결과와 산업 범용 정확도 역시 not found.

[제안] 물리 모델의 잔차를 GP/저차원 통계학습기로 보정할 수 있지만 학습 대상이 독립 측정된 물리계수라고 부르지 않는다. 물리 기준 F_phys와 잔차 δ(z,x)를 분리하여 F_pred=F_phys+δ로 놓고, 음의 증착률과 보존 위반을 점검한다. 데이터가 적은 영역의 예측 불확도를 보고하고, 테스트 결과로 모델 형태를 바꾸면 다음 독립 테스트로 넘어간다. 최근 물리모델 보정과 discrepancy의 참고: Spitieris, Steinsland(2023), Journal of Machine Learning Research 24(108), https://www.jmlr.org/papers/v24/22-0676.html ; Gardner, Rogers, Lord, Barthorpe(2021), Mechanical Systems and Signal Processing, https://doi.org/10.1016/j.ymssp.2020.107381 .

## 6. (c) 통계학·경제적 실험설계: 독립 계수의 식별성부터 확인

### 6.1 모든 계수를 하나의 막 두께 지도에 맞추면 안 되는 이유

Gevertz, Kareva(2024), npj Systems Biology and Applications 10, 2, https://doi.org/10.1038/s41540-023-00325-1 ; Wieland 등(2021), Current Opinion in Systems Biology, https://doi.org/10.1016/j.coisb.2021.03.005 . 약물동태 등 시스템 모델에서 어떤 실험으로 파라미터를 식별할 수 있는지, 실용적 식별성을 프로파일 우도 등으로 평가하는 방법을 다룬다. 해당 약물계수와 실험수는 스퍼터에 옮기지 않는다.

[직접 유도한 반례] 한 점에서 단순 무충돌 근사를 h=κ Pt exp(-c pL)로 쓰자. h [nm], κ [nm/J], P [W], t [s], c [(Pa m)^-1], p [Pa], L [m]이다. 로그는 단위 기준 h_0=1 nm, P_0=1 W, t_0=1 s, κ_0=h_0/(P_0t_0)를 명시하여 취한다.

$$
\log(h/h_0)-\log(P/P_0)-\log(t/t_0)
=\log(\kappa/\kappa_0)-c pL.
$$

모든 데이터에서 pL가 고정되어 있으면 절편과 감쇠항을 각각 식별할 수 없다. 설계행렬 열 [1,-pL]이 비례하기 때문이다. κ에 부착률·밀도·방출률이 곱셈 관계로 들어가면 별도의 독립 관측 없이 각각을 식별할 수 없다. h/ max(h) 정규화는 절대 스케일을 제거한다. 이 반례는 본 보고서의 수학적 설명이다. 식별성의 일반 방법 출처 https://doi.org/10.1016/j.coisb.2021.03.005 .

### 6.2 필요한 실험 팔

| 실험 팔 | 봉인/독립 계측 | 알아내는 것 | 아직 못 알아내는 것 |
|---|---|---|---|
| A: 저압 정지 | 실제 침식/소스 지도, 거리, 수율/방향 측정 | q, 방출량 및 방향성 | 충돌 후 수송 |
| B: 압력×거리 | 고정 전력·타깃 상태, 중앙/외곽 QCM·기판 질량 | B/C의 변동, 총 포집률 | 복잡한 반응·고전력 상태 |
| C: 전력·시간 변화 | 실제 V,I,p,셔터 및 QCM 이력, 두께 절대값 | κ, 시간선형성, 과도응답 | 계수의 장비간 이전 |
| D: 정지→운동/마스크 | 독립 F(x;z)와 실제 경로 | 공간 영향함수의 시간합성 및 마스크 오류 | 미측정 운전의 보편 F |
| E: 새 조건/새 웨이퍼 | 전체 조건 입력과 독립 계측의 봉인 | 모델 검증 | E를 사용한 재보정 후 동일 E로 검증했다고 주장하는 것 |

A–C의 기본 물리 조건은 기존 S107에서 유지한다. D 및 E를 독립 실험 팔로 격상하는 것이 추가 권고이다. 실험설계 근거 https://doi.org/10.1038/s41540-023-00325-1 ; 정지→이동 선례 https://doi.org/10.1107/S1600577523003697 .

[제안] 측정 모델을 y=H(θ,z)+b+δ+ε로 분리한다. y [nm], H는 물리 예측 [nm], b는 계측 편향 [nm], δ는 모델 구조 오차 [nm], ε는 반복잡음 [nm]. b는 별도 교정, δ는 홀드아웃 잔차로 다루고 임의 자유함수로 θ의 효과를 모두 흡수하지 않는다. θ의 각 성분을 기준 스케일로 나눈 무차원 변수 φ로 정의하면, 관측 감도 G_ij=∂H_i/∂φ_j [nm], 계측 공분산 Σ [nm²]의 경우

$$
\mathcal I(\phi)=G^\top\Sigma^{-1}G
$$

는 국소 정보행렬(무차원)이다. 순위결손/작은 고유값을 먼저 점검한 뒤, 설계 후보 실험 집합 A에 대해 예시로 log det(I_A+I_prior) 최대화 및 ∑cost_a≤C의 비용 제약을 둘 수 있다. I_prior가 정칙화를 제공해도 실측 정보 자체가 많아진 것은 아니다. 비선형·경계·상관된 오차에서 국소 정보량만으로 식별성을 확정하지 말고 profile likelihood 및 조건별 민감도를 추가한다. 비용 함수와 실제 장비 예산: not found. 관련 방법 https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1038/s41540-023-00325-1 ; Liu, Maini, Baker(2026), Mathematical Biosciences 399, 109710, https://doi.org/10.1016/j.mbs.2026.109710 .

## 7. (e) 홀드아웃 계획: 실행 전에 봉인하고 용도에 맞는 판정 허용치를 결정

### 7.1 추가 홀드아웃 H-A: 2026년 공개 Al 데이터의 자기장 이전

이웃 분야에서 얻은 독립 영향함수의 개념을 적용해, 기존 S107의 거리 스윕과는 별개로 자기장 공간 소스 변경을 검증한다. Bian 등(2026) 원전 https://www.nature.com/articles/s41598-026-78632-w_reference.pdf .

| 필드 | 사전 계약의 예 |
|---|---|
| 보정 | Case 1의 정규화 49점 및 별도 자기장 입력으로 σ를 맞춤; 저자 비교값 47.6 mm. 보정 후 고정 |
| 홀드아웃 | Case 2와 Case 3 전체 지도, 각각 독립 실험 조건. Case 4는 d와 σ가 달라 별도 탐색으로만 등록 |
| 시간 이력 | t=0–145 s, 명목 p=0.7 Pa, P=8000 W, d=0.0585 m, Ar 및 Al, 자석 회전 60 rpm=2π rad/s, g=1 가정; t=145에서 종료. 실온의 수치 로그 not found |
| 기하·소스 입력 | 각 케이스 Fig.7의 타깃면 B_H, 8인치 기판, 자기장 회전 중심/상대 자세. 정확한 B_H 원시 그리드와 위치·초기위상 필요 |
| 예측 | h(x_i,y_i,145)의 상대 두께 49점 및 반경별 평균 4점; 절대 스케일 미제공인 동안 정규화만 평가 |
| 정규화 | 실측 r_i=h_i/max_i h_i; 예측 \hat r_i=\hat h_i/max_i\hat h_i(동일 49점 집합); 논문과의 재현 시 저자 분모 규약 확인. 예측에 홀드아웃의 실제 최대 nm를 스케일로 주입 금지 |
| 고정 오차 | 49점 RMSE, MAPE, 최대 절대 정규화 차이 및 최대 상대오차; 4개 반경 평균 별도. 무차원·pp·% 구분 |
| 실행 가능성 | 공개 표로 평가 코드는 만들 수 있으나 정확한 소스 입력 원시 그리드·실제 운전 로그가 없어 완전 독립 실행 not found |
| 맹검 | 본 조사자가 이미 논문의 결과 및 성능을 읽었으므로 지금은 완전 맹검이 아니다. 제3자가 새 실험의 결과를 봉인해야 함 |

여기서 h_i와 \hat h_i [nm]의 절대값이 있더라도 상대 지도의 잘 맞음만 평가하면 절대 두께의 오류가 사라진다는 점에 주의한다. Table 3–6을 파싱한 뒤 실제 예측을 실행하고 오차를 보고하는 작업은 아직 미실시.

### 7.2 추가 홀드아웃 H-B: 정지 응답에서 이동 응답으로

[제안] Bras 등(2023)의 WSi2/Ar 사례를 교정 방법의 선례로 하여 실제 대상 장비에서 별도의 정지 응답 F0 [nm/s]를 확보한다. https://doi.org/10.1107/S1600577523003697 .

시험 레시피 예시(수치들은 본 보고서의 설계값이지 실제 실험):
- 보정군: 안전 승인된 하나의 금속/Ar 레시피 z0, 실제 p0, d0, P0 유지. 정지 기판에 별도 시간 t_c 동안 증착하여 F0를 절대 두께로 계측. 웨이퍼의 x,y와 면적·계측 불확도 기록.
- 홀드아웃 B1: t=0–30 s 고정 자세 T1, 30–60 s 자세 T2(예: 기판 또는 소스 회전각만 변경, 이동 중 셔터 닫힘 여부 실제 기록). 전체 t_dep는 실제 로그에서 계산. 압력/전력은 z0와 동일하게 유지.
- 홀드아웃 B2: 동일 노출 시간의 역순 또는 다른 회전 이력, 그리고 보정하지 않은 거리/압력 변경은 별도 H-C에 배정.
- 예측은 셔터/위치의 실제 이력을 보고 F0의 시간합성으로 전체 2D 두께 nm와 반경 평균·비균일도 산출. 직선 이동이 아닌 회전 시 좌표 변환을 제대로 사용.
- 실제 장비 p0,P0,d0 및 F0 값, 안전 허용 회전속도: not found. 실험 담당자가 입력값을 정하고 서명한 뒤 이력과 계산 코드·버전 해시를 보관한다.

B1/B2는 물리적 전체 모델보다 동작/노출 모듈을 검증하는 독립 시험이다. 입력이 선형 중첩 가능한 일정 조건일 때 순서 변경으로 결과가 같아야 하지만 상태 변화·열·반응·이력 효과가 있다면 같지 않을 수 있다. 등선량 결과가 같음을 무조건 강제하지 않고 가정의 검증으로 삼는다.

### 7.3 지표의 정의와 판정의 단위

검증점 j의 절대 오차 e_j=\hat h_j-h_j [nm], 정규화 오차 e_j^r=\hat r_j-r_j [무차원]. 표본점 평균과 면적 평균은 다른 지표이다. 49점 표본 재현에 w_j=1/49를 쓰고, 웨이퍼 실제 면적 성능은 사전 정의한 셀 면적 A_j로 w_j=A_j/∑A_j를 부여한다. 반경 평균은 각 원주 측정점 평균으로 따로 계산한다.

$$
\mathrm{RMSE}_h=\sqrt{\sum_jw_j e_j^2}\ [\mathrm{nm}],
\quad
\mathrm{bias}_h=\sum_jw_je_j\ [\mathrm{nm}],
\quad
E_\infty=\max_j|e_j|\ [\mathrm{nm}].
$$

$$
\mathrm{RMSE}_r=\sqrt{\sum_jw_j(e_j^r)^2},
\quad
\mathrm{MAPE}_r=100\sum_j w_j|\hat r_j-r_j|/r_j\ [\%].
$$

MAPE의 분모 r_j>0, 0에 가까울 경우 사용하지 않는다. RMSE_r×100은 정규화 두께의 pp이고 MAPE는 상대 %이다. Bian Table 2의 비교 맥락 https://doi.org/10.1038/s41598-026-78632-w . 비균일도는 기존 보고서와 동일 정의 중 사전에 고른 NU_half=100(h_max−h_min)/(h_max+h_min), %로 기록한다. 최대/최소의 영역과 점군을 지정한다. 이 보고서의 지표 식은 정의이며 외부 산업의 품질 허용치가 아니다.

### 7.4 의료기기·항공우주 신뢰도 관리에서 이전할 수 있는 것

NASA-STD-7009B(2024), Standard for Models and Simulations, https://standards.nasa.gov/node/263 . FDA(2023년 11월), Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; 프로그램 설명 https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-modeling-and-simulation-associated .

[통상: 해당 분야] 모델의 사용 맥락, 결정의 위험도, 검증 자료와 승인 기준을 별도로 관리하는 원칙을 채택한다. NASA/FDA가 반도체 스퍼터 허용오차를 규정하지는 않는다. FDA 지침 원문 페이지 직접 열기 제한으로 기관 공개 설명을 함께 확인하였다. 별도의 의료기기 규제 준수 또는 인증을 주장하지 않는다.

[제안] 목적별 승인 단계:
1. 물리 코드/단위/보존/복원 시험: 실측 승인 아님.
2. 상대 두께 경향/게임 시각화: 정규화 형상 검증만.
3. 공정 레시피 후보 탐색: 절대 nm, 범위 밖 경보, 입력 민감도 및 불확도 검증.
4. 실제 자동 공정 제어/제품 합격 판정: 독립 장비 시험, 충분한 반복, 안전·품질 권한자 승인. 이 보고서는 해당 단계의 승인 근거가 아님.

제품 사양 Δ_spec [nm]이 있으면 실제 의사결정 오차 예산 중 모델 몫 τ [nm]를 정한다. 예를 들어 제품 허용 총오차 ±5 nm에서 모델 최대오차 몫 2 nm를 배정하는 것은 **설계 예시**이며 문헌 수치나 현재 장비 사양이 아니다. 다른 오차(센서, 입력, 수치, 공정 산포)의 예산과 합성 규칙 및 검증 목표(RMSE인지 최대오차인지)를 제품 담당자가 정한다.

검증 지표 E와 해당 지표의 불확도에 대한 사전 정의된 확장 범위 U가 있을 때의 예시 guard band:
- E+U≤τ: 해당 계약에 한해 통과.
- E−U>τ: 실패.
- 그 사이 또는 U 결측: 판정 보류.

최대오차의 U는 동시 오차 범위여야 하며 개별 위치의 95% 구간을 그대로 전용하지 않는다. 모델의 허용치 τ를 이미 관측한 Bian RMSE 0.0089에 맞춰 사후 결정하면 안 된다. 기존 S107의 ASME/GUM 불확도와 호환하되 새로운 사용 목적–위험도 관리를 적용한다. 근거 https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . 실제 사용 목적별 승인 허용값, 독립 실측의 확장 불확도: not found.

### 7.5 통계학의 최근 진전 — 웨이퍼 단위 conformal prediction

Angelopoulos, Bates(2023), A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification, Foundations and Trends in Machine Learning, https://doi.org/10.1561/2200000101 ; Angelopoulos, Bates, Fisch, Lei, Schuster(2024), Conformal Risk Control, ICLR, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

[확립/조건부] 교환가능한 보정 및 미래 표본에서 분포자유 예측집합을 구성하는 방법이다. 웨이퍼 단위의 전체 지도 오차에 적용하는 새 제안은 다음과 같다. 먼저 물리 또는 ML 모델의 파라미터를 학습자료로 고정하고, 별도 n개 보정 웨이퍼에 대해

$$
s_i=\max_{j\in J_i}|\hat h_{ij}-h_{ij}|\quad[\mathrm{nm}]
$$

를 구한다. 고정 위치 집합 J 또는 사전에 정한 지도 측정 계약을 적용한다. α [무차원]은 미포함 위험 목표, k=ceil((n+1)(1−α)). q=s_(k) [nm]를 순서통계량으로 하고 k>n이면 q=∞이다. 그러면 새 교환가능 웨이퍼 전체 위치에 대해 [\hat h_j−q,\hat h_j+q]의 동시 포함 사건을 평가할 수 있다. 95%의 유한한 q를 계산하려면 n≥19가 필요하다는 것은 위 식에서 얻은 산술적 필요조건이지 충분한 실험수 또는 정확도 보증은 아니다.

중요한 점: 한 웨이퍼의 49점이나 한 점의 30회 반복을 n=49 또는 n=30 웨이퍼로 계산하지 않는다. 이 보증은 같은 조건군에서 교환가능한 새로운 웨이퍼의 주변적 확률 보증이며, 모든 레시피·모든 특정 위치·새로운 장비에 대한 조건부 보증이 아니다. 장비 마모 및 시계열 변화로 교환가능성이 무너지면 다시 검증하고 그룹별/시간순 평가를 한다. 현재 자료의 독립 웨이퍼 수와 교환가능성, 반복 지도 원시 파일: not found. 따라서 현 단계에서 해당 coverage 달성 주장을 하지 않는다.

## 8. 2021–2026 동향의 종합: 무엇이 이전되고 무엇은 이전되지 않는가

| 시기·분야 | 주요 진전/원전 | S107에 이전하는 것 | 이전하지 않는 것 |
|---|---|---|---|
| 2021 광학 박막 | 행성 운동의 빠른/느린 입자 모델과 실험 역추정 Huang 등, Coatings https://doi.org/10.3390/coatings11050599 | 실제 회전/공전 이력, 보정과 운동 제어 분리 | W/Si 역추정값을 Al/Cu 물성으로 사용 |
| 2021–2024 식별성·보정 | Wieland 등, Gardner 등, Gevertz & Kareva https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1016/j.ymssp.2020.107381 ; https://doi.org/10.1038/s41540-023-00325-1 | 독립 측정·실험 팔·구조 잔차 분리 | 피팅 자체를 독립계수 측정이라고 주장 |
| 2022 로봇 도장 | 실측 공간 도포 모델과 경로 최적화 Gleeson 등, IEEE T-ASE https://doi.org/10.1109/TASE.2022.3156803 | 측정 영향함수, 좌표·거리·표면 자세 | 액적·젖음 계수와 도장 허용치 |
| 2023 ESRF | 정지 프로파일과 이동 스캔을 연결 Bras 등, JSR https://doi.org/10.1107/S1600577523003697 | 독립 F(x)와 시간 합성 홀드아웃 | 거울 형상 RMS를 박막 두께 RMSE로 인용 |
| 2023–2026 수송·ROM | Krotz 등, Whewell 등, Kramer 등 https://doi.org/10.1016/j.jcp.2024.113253 ; https://doi.org/10.1080/00295639.2025.2489778 ; https://doi.org/10.1146/annurev-fluid-121021-025220 | 무충돌/충돌 후의 분리, 보존 제약 압축 | 중성자·광자 계수와 다른 분야 계산시간 절감률 |
| 2024–2025 이온빔 | 체류시간·주파수 의존 역문제 Majhi 등, Ji 등 https://doi.org/10.1107/S1600577524004594 ; https://doi.org/10.1364/OE.578361 | 비음수 체류시간 및 역문제 정칙화 | 제거 메커니즘·표면 형상 오차 |
| 2025–2026 산업 PVD | 17점 APC/SPC 공개 Mević 등, Zenodo https://zenodo.org/records/16881338 ; https://zenodo.org/records/23442538 | 가상 계측 및 웨이퍼 단위 검증 | 익명 변수의 SI 물리계수, 정확한 방사형 면적 |
| 2026 Al/Ar | 자기장 소스와 Gaussian, 49점 표 Bian 등, Scientific Reports https://doi.org/10.1038/s41598-026-78632-w | 새로운 상대 지도 및 구성 변경 홀드아웃 | σ 보편화·거리 변경 재보정을 진짜 예측으로 분류 |
| 2026 광학 다층막 | 마스크와 이동으로 층 두께 제어 Majhi 등, Advanced Materials Technologies https://doi.org/10.1002/admt.202501364 | 개구 응답·실제 모터 이력 | 반응성 W/B4C 증착률의 금속 타깃 전용 |
| 2023–2024 신뢰도 | NASA/FDA·conformal https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://doi.org/10.1561/2200000101 | 위험도별 증거, 맵 단위 불확도 | 다른 산업 합격 기준의 직접 적용, 조건 외 coverage 주장 |

## 9. 공통 물리 엔진 도입의 차분 설계

[제안] 기존 S107의 TransportKernel, FilmState, RecipeHistory를 유지하며 다음 요소를 추가한다.

| 요소 | 기능 | 승인 기록 |
|---|---|---|
| SourceEvidence | 침식, 실측 질량률, Hall/모델 자기장을 서로 다른 관측으로 구분 | measured / simulated / fitted / assumed |
| StaticFootprint | 실제 절대 nm/s 응답 또는 정규화 응답+별도 절대율 | 측정 프로토콜·범위·불확도·좌표·보정 실행 ID |
| TransportSplit | B/C와 각 손실면의 비음수 전달 확률 | 입자 수송 결과/보존 잔차 및 보간 범위 |
| MotionHistory | 기판/자석/타깃·마스크의 자세 이력, 셔터 이벤트 | 실제 log / nominal reconstruction 구분 |
| ModelChoice | LOS+충돌 / 전체 Gaussian / 실측 영향함수 | 사용 목적, 독립 검증별 점수; 동시 중복 적용 금지 |
| MetrologyMap | x,y,r,φ,h,단위,정규화 분모, 반복 wafer/계측 ID | 원시값 / 출판 수치표 / 그림 digitization / 익명 CSV |
| Identifiability | 계수별 직접 측정, 보정, 고정, profile likelihood, 독립 팔 | 공분산·결측·식별 불가 표시 |
| ValidationContract | 레시피, 입력 로그, 코드/계수, 오차 정의·허용치, 결과 해시 | calibration / validation / exploratory / held-out / accepted / insufficient |

근거는 위 이웃 분야 연구의 구현 차분이다: https://doi.org/10.1107/S1600577523003697 ; https://doi.org/10.1016/j.jcp.2024.113253 ; https://doi.org/10.1038/s41598-026-78632-w ; https://doi.org/10.1016/j.coisb.2021.03.005 ; https://standards.nasa.gov/node/263 .

자동 모델 선택은 성능이 이미 승인된 입력 조건에서만 작동한다. 예를 들어 목표가 단순 상대 형상이고 자기장·거리·전력이 검증 범위 안이면 전체 Gaussian도 후보지만, 절대 nm와 가스 압력 변화를 비교하는 목적이면 질량 방출률과 독립 압력 의존 수송이 필요하다. 실제 저장·복원에서는 마지막 시간, 셔터 상태, 타깃별 누적 방출/손실, 기판 위치별 질량/두께, 회전 위상 및 사용한 커널 버전을 보관한다. 동일 입력·동일 모델로 재개 시 같은 누적 결과를 반환하는 것을 코드 검증으로 설정한다. 제안이며 실제 실행·통과는 not found.

## 10. 조사 한계 및 확인 가능한 출처의 성격

검색은 광학 코팅(행성운동, differential deposition, dwell), thermal spray/robot paint, hybrid transport, operator inference, identifiability, virtual metrology, conformity/risk-based V&V 및 2026 magnetron thickness map으로 나누어 실시하였다. 원 논문의 공개 HTML·공개 저자 원문·공개 PDF 텍스트, 학술 데이터 저장소 설명 및 기관 가이드를 확인했다. 이미 읽은 일반 조사와 중복되는 기초 참고문헌은 의도적으로 재전개하지 않았다.

Bian PDF의 본문 수치표와 부록 위치를 확보했으나 페이지 스크린샷은 접근 제한으로 실패했다. 따라서 일부 그림은 추출된 본문/그림 설명으로 확인했으며 직접 시각 검증 및 원자료 추출 완료로 표기하지 않는다. Diamond 공개 PDF도 텍스트는 접근했지만 화면 렌더링은 실패했다. Gleeson 공개 PDF의 페이지 화면은 확인했다. 2026 Zenodo 갱신본 및 일부 최신 논문은 출판사 직접 접근 제한으로 공개 설명·초록 수준이다. Dong 사전공개 자료는 동료심사 논문으로 취급하지 않았다. 원시 파일을 다운로드하거나 실험 코드를 실행한 것은 아니다. 문헌에 보고된 수치를 본 엔진의 재현 결과로 기록하지 않는다.

**결정:** 이번 시각은 기존 S107의 물리 모델을 교체하라는 결론이 아니라, 검증된 조건에서 실측 영향함수/전체 Gaussian이 경쟁 모델로 추가될 수 있고 독립 수송 계수와 절대 두께 검증은 여전히 필요하다는 결론이다. 합격 허용치, 새 실험 조건, 통계 모델 선택, 물리계수 승격 여부는 연구 소유자가 정해야 한다. 2021–2026 전 기간의 모든 연구를 망라했다거나 절대 예측 정확도가 검증되었다고 주장하지 않는다.

## 11. 최종 권고–근거 URL 대응표

| ID | 이 시각이 우리 사례에 바꾸는 것 | 직접 근거 URL |
|---|---|---|
| S107-A01 | 기존 LOS+산란 외에 독립 실측 정지 영향함수 모델을 추가하고 이동 이력으로 별도 검증 | https://doi.org/10.1107/S1600577523003697 ; https://doi.org/10.3390/coatings11050599 |
| S107-A02 | 무충돌/충돌 후 전달행렬을 분리하고 손실 채널까지 보존; 축약/보간 시 비음수 제약 | https://doi.org/10.1016/j.jcp.2024.113253 ; https://doi.org/10.1080/00295639.2025.2489778 ; https://doi.org/10.1146/annurev-fluid-121021-025220 |
| S107-A03 | 2026 Al 49점 표를 확보한 신규 상대 형상 검증 자료로 등록; Case 2–3 고정 폭, Case 4 재보정 분리 | https://www.nature.com/articles/s41598-026-78632-w_reference.pdf ; https://doi.org/10.1038/s41598-026-78632-w |
| S107-A04 | 전체 Gaussian과 별도 충돌 성분을 중복 적용하지 않음; 자기장 기반 소스·σ는 경험 추정으로 보존 | https://doi.org/10.1038/s41598-026-78632-w |
| S107-A05 | 실제 경로/셔터·마스크·정지 응답을 계측하고 체류시간 최적화를 독립 모듈로 검증 | https://doi.org/10.1109/TASE.2022.3156803 ; https://doi.org/10.1107/S1600577524004594 ; https://doi.org/10.1002/admt.202501364 |
| S107-A06 | 하나의 최종 두께 지도에 모든 물리계수를 동시에 피팅하지 않고 독립 실험과 식별성을 먼저 평가 | https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/j.mbs.2026.109710 |
| S107-A07 | 공개 17점 PVD 데이터는 AMS/가상 계측 전용 검증 후보로 등록; 익명 입력을 SI 계수로 사용 금지 | https://zenodo.org/records/16881338 ; https://zenodo.org/records/23442538 |
| S107-A08 | 물리 예측과 통계적 보정 잔차 분리; 레시피 최적화는 검증된 운전창에서만 | https://www.jmlr.org/papers/v24/22-0676.html ; https://doi.org/10.1016/j.ymssp.2020.107381 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6876974 |
| S107-A09 | 상대 형상·절대 nm·실제 제어 승인을 분리, 사용 목적과 허용치 사전 봉인 | https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| S107-A10 | 웨이퍼 단위 동시 오차 및 교환가능성 검증을 도입하고 결측 불확도에서는 승인 보류 | https://doi.org/10.1561/2200000101 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
