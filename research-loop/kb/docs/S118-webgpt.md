---
id: S118-webgpt
question_id: S118
domain: semiconductor-processes
source: webgpt
title: 웨이퍼 면내 계측의 표본 위치와 결함 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_METROLOGY 행의 공정 모델·실측 연결 한계
---
# S118 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S118 연구 보고서 — 샘플 계측점으로부터 웨이퍼 맵 재구성

- 조사일: 2026-11-28
- 대상: 이산시간 제조 시뮬레이터의 전공정 계측 및 공간 품질 상태 추정 모델
- 판정: **구조 채택 권고 / 공정별 계수 교정 필요 / 독립 실측 검증 미완료**
- 방법: 일반 웹 검색, 표준 발행처의 공개 범위, 논문 원문 또는 저자 공개본, 정부 데이터 목록과 연구자 원자료 저장소 대조. Deep Research 미사용.
- 증거 분류: [확립] 수학적 항등식·공식 계측 지침·명시된 실험 결과, [관행] 특정 산업 사례에서 확인되는 방법, [논쟁/미확립] 범용 성능·전이성·검출 보증을 뒷받침하지 못한 주장, [제안] 본 연구의 설계 및 계산 예시. 'not found'는 이번 조사에서 해당 증거를 확보하지 못했다는 뜻이지 존재하지 않는다는 뜻이 아니다.

## 0. 결론 및 연구 질문에 대한 직접 답변

추천하는 축약 모델은 **중심 기준 저차 방사형 회귀(radial trend) + 공간 상관 잔차의 범용 크리깅(universal kriging, Gaussian-process regression) + 독립 계측오차 + 국부 결함 검출/미관측 위험 채널**이다. 우선 기준 모델은 상수·반경 제곱·x/y 기울기의 선형 회귀로 두고, 실측으로 공간 상관길이가 확인될 때만 잔차 GP를 활성화한다. 결함 맵 자체는 물리 상태로 보존하고 재구성 맵으로 덮어쓰지 않는다. 이 방법을 채택할 근거는 다음과 같다.

- [확립/실험] 웨이퍼 두께 형상에 대한 평균항과 공간 상관 성분의 분리는 Jin, Chang, Shi(2012), IIE Transactions 44(1), 1–12의 식 (6)–(9)에서 확인된다. 원문: https://bpb-us-e1.wpmucdn.com/sites.gatech.edu/dist/4/216/files/2019/05/Sequential-measurement-strategy-for-wafer-geometric-profile-estimation_p80-1.pdf?bid=216 ; DOI: https://doi.org/10.1080/0740817X.2011.557030
- [확립/실험] Kupp, Huang, Carulli, Makris(2012), IEEE International Test Conference, paper 5.1은 e-test 공간 회귀에 반경 정보를 추가했다. 원문 §V-D, Fig. 7: https://personal.utdallas.edu/~yiorgos.makris/papers/itc12b.pdf
- [확립/실험] McLoone, Johnston, Susto(2018), IEEE Transactions on Automation Science and Engineering 15(4), 1692–1703은 기존 패턴의 압축과 새 결함 감시 사이의 상충을 분석했다. 원문 §III, V-D: https://pureadmin.qub.ac.uk/ws/portalfiles/portal/139139177/FINAL_ACCEPTED_VERSION.PDF ; DOI: https://doi.org/10.1109/TASE.2017.2786213
- [논쟁/미확립] 특정 5점 또는 9점으로 모든 종류의 국부 결함을 복원하거나, 특정 상관길이·회귀계수를 모든 공정에 적용할 수 있다는 근거: not found. 관측되지 않은 결함을 결정론적으로 복원하는 것은 추가 가정 없이는 식별 불가능하다(§3의 반례, 본 보고서 유도).

따라서 S118은 물질을 변환하는 장치 모델이 아니라 **관측 연산자와 역문제 모델**로 등록하는 것이 적합하다. 실제 막 두께, CD, 저항 또는 웨이퍼 형상은 상류 공정이 결정하며, 이 모델은 측정과 추정을 담당한다. TAKT의 post-etch metrology 등에도 적용 가능하지만, 양산 DUV/식각 CD에 대한 수치 검증으로 ALD 박막 또는 절단 웨이퍼 결과를 직접 전용하지 않는다.

## 1. 적용 범위와 가정

[제안] 기본 관측량은 연속 스칼라 박막 두께 h(x,y) [nm]로 정한다. CD 또는 식각 깊이 [nm], 기판 두께 [µm], 시트저항 [Ω/□], 오버레이의 각 성분 [nm]은 별도 프로파일로 관리한다. 연속 맵과 전기검사 die pass/fail 범주형 맵을 구분한다. 같은 추정기를 범주형 맵에 그대로 쓰지 않는다. 연속 회귀와 분류의 차이는 Rasmussen & Williams(2006), MIT Press, Gaussian Processes for Machine Learning, ch. 2–3 참조: https://gaussianprocess.org/gpml/chapters/RW2.pdf ; https://mitpress.mit.edu/9780262182539/gaussian-processes-for-machine-learning/

- 공정 시작: 상류 공정이 끝난 wafer_id 및 특정 layer_id, 품질장, 측정 recipe, 좌표계가 주어짐.
- 공정 종료: 실제 측정 배열, 그 시점에 사용 가능한 재구성 배열, 불확도 배열, 관측률, 이상 경보, 소비한 계측 시간, 품질 판정 또는 추가 측정 요구를 전달함.
- 웨이퍼가 계측 중 변하지 않는 정적 snapshot을 기본 가정으로 한다. 열적 완화 등 시간 변화가 무시할 수 없으면 site별 timestamp 및 별도 시간 모델이 필요하다.
- 비파괴 광학 계측을 기본 가정으로 한다. 기판 형상, 물리적 접촉, 전자빔 영향 등 측정 자체가 상태를 바꾸는 경우 별도 adapter가 필요하다.
- 본 모델은 막 성장/식각의 물리 방정식이나 입자 결함 생성 방정식을 대체하지 않는다. 공간 통계계수는 물성 상수가 아니다.
- 시간 틱의 초 단위는 사용자 시뮬레이터 입력으로 두며 특정 틱 길이를 본 연구에서 가정하지 않는다.

근거: NIST의 F50 UV 비파괴성에 부합하는 박막 mapping 운용 설명 및 지원 패턴: https://www.nist.gov/laboratories/tools-instruments/nanofab-tool-filmetrics-f50-uv-mapping-reflectometer ; 산업 공정별 측정 및 맵 차이: Doutt et al.(2023), Proc. SPIE 12496, 124960B, https://doi.org/10.1117/12.2657471 ; https://www.novami.com/wp-content/uploads/2023/05/full-wafer-ocd-metrology-increasing-the-rate-without-the-cost-of-ownership-penalty.pdf

## 2. (a) 공정 경계와 측정 가능한 입력·출력

### 2.1 측정 좌표, 간격, edge exclusion

[확립] SEMI M20은 웨이퍼 중심을 원점으로 하는 직교 또는 극좌표로 위치를 보고하는 방법을 규정하는 Practice이다. 공개 발행처 설명: SEMI M20-0215 (Reapproved 0421), https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system . SEMI MF533의 공개 범위는 기판 두께에 대해 flat/notch와 직경에 따라 5점 및 9점 배치를 설명하지만 박막 CD 복원 정확도 표준은 아니다. https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers

[제안/정의] 아래는 좌표와 관측률의 공통 인터페이스다. notch 방향 및 장비 좌표변환은 SEMI M20에 맞춰 실제 recipe에서 기록한다. 원판을 가정하면:

$$R=D/2,\qquad a=R-e,\qquad \Omega=\{(x,y):x^2+y^2\le a^2\}\setminus M.$$

- D: 웨이퍼 직경 [mm], R: 명목 반경 [mm], e: 중심 기준 가장자리 제외 폭 [mm], a: 유효 반경 [mm], M: notch/flat, 식별 마크, 장비 접근불가 영역 등을 추가로 제외한 마스크 [mm²의 영역].
- s_i=(x_i,y_i): i번째 위치 [mm], r_i=||s_i|| [mm], ρ_i=r_i/a [무차원].
- A_eff=∫_Ω dA [mm²]. 마스크 없는 원판에서 A_eff=πa². 면적 기준량과 die 수 기준량을 구별한다.
- 측정점 중심만 영역 안에 있는 것과 실제 광학 spot 전체가 영역 안에 있는 것은 다르다. spot 반경 b이면 원형 spot 가정하에 r_i+b≤a를 요구하거나 장비가 실제 측정 가능한 footprint 마스크를 적용한다.

$$d_{ij}=\|\mathbf{s}_i-\mathbf{s}_j\|_2,\qquad d_{\min}=\min_{i\ne j}d_{ij},\qquad d_{\mathrm{NN},i}=\min_{j\ne i}d_{ij}.$$

$$H(S,\Omega)=\sup_{\mathbf{s}\in\Omega}\min_{\mathbf{s}_i\in S}\|\mathbf{s}-\mathbf{s}_i\|_2.$$

모두 [mm]. 격자 pitch Δx, Δy 또는 ring별 반경 및 각도 목록, nearest-neighbor 거리 분포, 최대 미관측 거리(fill distance) H를 기록한다. 실제 장비 좌표 로그로 계산하고 nominal recipe와 비교한다. 단순 직교 무한 격자의 셀 내부 H=√(Δx²+Δy²)/2이고, 원형 경계에서 표본점이 잘리면 H는 별도로 다시 계산한다. 이 값은 순수 기하 유도이지 실측 성능 보증이 아니다. 공간 설계와 최소 거리의 사용 사례: Jin et al. (2012), §2.3, §3.3, https://doi.org/10.1080/0740817X.2011.557030

### 2.2 inspected fraction: 분모 네 종류

[제안/정의] 모든 분모는 현재 wafer/layer/recipe의 측정 가능 마스크를 동결하고 계산한다.

| 지표 | 정의 | 단위와 의미 |
|---|---|---|
| 계획점 측정률 | f_site=n_valid/N_candidate | 0–1; 유효 실제 측정 좌표 수 / 사전 등록 후보 좌표 수 |
| die 검사율 | f_die=N_measured_die/N_eligible_die | 0–1; 실제 검사한 고유 die 수 / 검사 가능 die 수 |
| 실제 관측 면적률 | f_area=area(Ω∩∪_i F_i)/A_eff | 0–1; spot footprint 합집합 면적 / 유효 면적 |
| 웨이퍼 추출률 | f_wafer=N_measured_wafer/N_eligible_wafer | 0–1; lot 또는 정해진 시간창의 실제 측정 웨이퍼 수 / 대상 웨이퍼 수 |

F_i는 실계측 footprint [mm²의 영역]. 중복 spot과 반복 측정은 분자에 중복으로 세지 않는다. 누락/불량 fit 값은 별도 count로 기록하며 성공 측정에 포함하지 않는다. 9개 점으로 100% 시각화된 맵을 그려도 실제 관측률은 늘어나지 않는다.

[관행] Intel/Nova의 OCD 사례에서 routine in-line은 대략 10–20개 위치, die coverage 약 25%라는 설명이 있다. 이는 해당 산업 저자 사례이지 모든 fab의 기준이 아니다. Doutt et al.(2023), Proc. SPIE 12496, §1, https://www.novami.com/wp-content/uploads/2023/05/full-wafer-ocd-metrology-increasing-the-rate-without-the-cost-of-ownership-penalty.pdf

[제안/산술 예] D=300 mm, e=3 mm, 추가 마스크 없음, 원형 spot 직경 1.5 mm, 9개 서로 겹치지 않는 완전 내부 spot을 가정하면 A_eff=π·147² mm², f_area=9·0.75²/147²≈0.0002343=0.0234%. 후보가 81점일 경우 f_site=9/81=11.11%. 기하 예시일 뿐 특정 양산 recipe가 아니다. 1.5 mm spot 사양은 KLA F50 자료에서 가져왔으며 나머지 수는 본 보고서의 임의 설정이다: https://www.kla.com/wp-content/uploads/F50.pdf

### 2.3 장비 반복정밀도와 불확도

[확립] 반복성·재현성·안정성·교정은 서로 구별해야 한다. Croarkin(2003), NIST/SEMATECH Engineering Statistics Handbook, Chapter 2: https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; JCGM 100:2008 GUM: https://doi.org/10.59161/JCGM100-2008E

[제안/정의] 같은 site를 같은 조건에서 m≥2회 반복한 값 y_ij [nm], 평균 ȳ_i에 대해:

$$s_{r,i}=\sqrt{\frac{1}{m-1}\sum_{j=1}^{m}(y_{ij}-\bar y_i)^2},\qquad
s_{r,\mathrm{pool}}^2=\frac{\sum_i(m_i-1)s_{r,i}^2}{\sum_i(m_i-1)}.$$

s_r [nm]는 단일 읽기의 반복성 표준편차이며, 독립 반복의 평균 표준불확도는 s_r/√m [nm]이다. 로딩/언로딩 반복, 일자, 작업자, tool-to-tool, calibration artifact, 측정 fit 모델을 별도 요인으로 바꿔 분산성분을 산출한다. 장비 간 공통 오차와 공간 오차를 독립이라고 가정하지 말고 공분산을 기록한다.

$$u_c^2=\sum_i c_i^2u_i^2+2\sum_{i<j}c_ic_j\,\mathrm{cov}(q_i,q_j),\qquad U=k u_c.$$

q_i: 불확도 입력량(각 고유 단위), c_i=∂y/∂q_i [nm/q_i 단위], u_i: 표준불확도, u_c [nm]: 합성 표준불확도, U [nm]: 확대불확도, k: 포함인자 [무차원]. 선형화가 적절할 때의 GUM 전파식. 교정 편차 b는 표준물질과의 차이로 별도 추정하고 보정한다. 위치 불확도 Σ_pos [mm²]에 의한 1차 근사 분산은 ∇hᵀΣ_pos∇h [nm²]이다. 근거: JCGM 100:2008, §5–6, https://doi.org/10.59161/JCGM100-2008E ; SiO₂/Si ellipsometry reference의 예 Belzer, Chandler-Horowitz, Novotny, Candela, Croarkin(1988), NBS SP 260-109, https://doi.org/10.6028/NBS.SP.260-109

### 2.4 상태 및 결과 계약

[제안]

| 입력 | 단위 | 측정·출처 |
|---|---|---|
| wafer_id, lot_id, layer_id, recipe_id, tool_id, chamber_id | 식별자 | 공정·계측 이력 |
| D,e,notch transform, site 좌표, spot | mm, rad | 장비 좌표 로그 및 recipe |
| y_i, valid_i, timestamp_i | nm(또는 원 측정 단위), bool, s | 실측 |
| σ_rep, σ_cal, 위치오차, 광학 fit 조건 | nm, mm 등 | 독립 반복·교정 시험 |
| β, 공간 상관 파라미터, prior | 아래 §3–4 참조 | 독립 dense calibration wafers |
| 이전 상태·측정 history, scan order | s 및 물리 단위 | 저장/복원 기록 |

| 출력 | 단위 | 의미 |
|---|---|---|
| measured_map | nm | 실제 측정만; missing=NaN |
| reconstructed_map | nm | 추정 평균, measured와 별도 |
| prediction_std_map | nm | 잠재장 또는 미래 읽기 예측의 표준불확도; 종류 표기 |
| mean, WIW σ, range | nm | 영역/격자/가중치 명시 |
| bias, RMSE, max error | nm | 독립 평가점에 대해서만 산출 |
| f_site/f_die/f_area/f_wafer, H | 비율, mm | 관측률과 미관측 거리 |
| alarm/unknown/needs_more_sites | 상태 | 검출과 추정 신뢰 분리 |
| time, inspection count | s, count | 계측 자원 소비; 실제 timestamp 기반 |

## 3. (b) 지배식: 방사형 드리프트, 국부 결함, 편향

### 3.1 물리 상태와 관측 모델

[제안] 웨이퍼 w, 공정 단계 p, 위치 s에서 실제 품질장을 다음처럼 분리한다. 막 두께 단위 [nm]를 예로 든다.

$$h_{w,p}(\mathbf{s})=\boldsymbol\phi(\mathbf{s})^T\boldsymbol\beta_{w,p}+g_{w,p}(\mathbf{s})+d_{w,p}(\mathbf{s}).$$

$$\boldsymbol\phi(\mathbf{s})=[1,\rho^2,x/a,y/a]^T,\qquad
d(\mathbf{s})=\sum_{j=1}^{J} A_j\exp[-\|\mathbf{s}-\mathbf{c}_j\|^2/(2w_j^2)].$$

β=[β₀,β_r,β_x,β_y] [nm]는 평균, edge-center 차이의 방사 성분, 방향 기울기 성분. g [nm]는 완만한 공간 잔차, d [nm]는 실제 국부 결함 효과, A_j [nm] 결함 진폭, c_j [mm] 위치, w_j [mm] Gaussian 폭(표준편차), J는 개수. ρ는 무차원. Gaussian 국부 결함은 실제 모든 결함이 Gaussian이라는 주장이 아니라 결함 가시성 시험용 합성 함수다. 같은 위치에서 폭이 0에 가까운 결함은 finite spot에서 희석된다.

필요시 β₄ρ⁴ 또는 Zernike 저차항을 추가한다. 최소 4개 독립 위치가 있어야 4계수를 식별할 수 있고, 실제로는 full rank 및 반복·잔차 검사를 위해 여분의 점이 필요하다. 동일 반경의 점만 쓰면 절편과 ρ²가 공선이다. β의 부호와 크기는 공정에서 독립 측정하며 임의의 양의 범위를 주지 않는다.

관측:

$$y_i(t_i)=\int_{\Omega} W_i(\mathbf{s}-\mathbf{s}_i)h(\mathbf{s},t_i)dA+b_{\mathrm{tool}}(t_i)+\epsilon_i.$$

W_i [mm⁻²], ∫W_i dA=1: 계측 footprint 응답함수(정확한 광학 역산은 별도). b_tool [nm]: 교정·시간 드리프트; ε_i [nm]: 반복오차. W_i의 support가 유효 마스크 안에 있다는 가정. 회절·다층 optical fitting이 비선형이면 위 선형 평균은 모델 가정에 불과하므로 실제 장비 response로 교체한다.

근거: Jin et al.(2012) 식 (6) 평균+GP+오차, https://doi.org/10.1080/0740817X.2011.557030 ; Kupp et al.(2012) §V-D 반경 변수, https://personal.utdallas.edu/~yiorgos.makris/papers/itc12b.pdf ; McLoone et al.(2018) §IV 합성 RBF/Zernike, https://doi.org/10.1109/TASE.2017.2786213 ; 광학 박막 stack 의존성 https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f50

### 3.2 방사 드리프트에 의한 평균 편향의 정확한 유도

[확립/본 보고서 수학 유도] 원판 Ω, 추가 마스크 없음, 점관측 및 h=β₀+β_rρ²일 때 면적 평균은 극좌표 적분으로 얻는다.

$$\mu_A=\frac{1}{\pi a^2}\int_0^{2\pi}\int_0^a(\beta_0+\beta_r r^2/a^2)\,r\,dr\,d\theta=\beta_0+\frac{\beta_r}{2}.$$

샘플 평균 ȳ=(1/n)Σ_i y_i의 기대 편향(교정 편차가 0이고 잡음 평균이 0인 조건):

$$B_{\mathrm{rad}}=E[\bar y]-\mu_A=\beta_r\left(\frac1n\sum_{i=1}^n\rho_i^2-\frac12\right).$$

β₄ρ⁴까지 존재하면 추가 편향 β₄(평균 ρ_i⁴−1/3). x/a, y/a 평균은 완전 원판에서 0이지만 비대칭 샘플과 마스크에서는 해당 평균을 직접 계산해야 한다. 가중 평균이면 1/n 대신 w_i, Σw_i=1로 바꾼다. 일반 마스크에서는 μ_A=A_eff⁻¹∫_Ω h dA, 기준 모멘트도 동일 영역에서 계산한다.

예(합성): β_r=+10 nm, 1점 중심+8점 ρ=0.8 ring이면 ρ² 평균=5.12/9=0.5689, 단순 평균 편향은 +0.689 nm. 같은 9점이 ρ=0.5 ring이면 2/9=0.2222, 편향 −2.778 nm. 이는 실측값이 아닌 수학 검산 사례다.

[제안] 영역 평균을 직접 추정할 때는 균일 면적의 ring 층화 또는 Voronoi cell의 영역 교차 면적 가중치를 사용한다. 원판에서 U=ρ²가 균등한 면적 분포이므로 같은 간격의 ρ로 측정하고 동일 가중치를 쓰는 방식과 구별한다. 방사 성분 식별에 center·중간·edge 인근을 포함한다. 가중법은 국부 결함에 대한 불편 추정을 보장하지 않는다. 일반 공간 모델 근거: https://gaussianprocess.org/gpml/chapters/RW2.pdf ; 반경 모델 실제 사례: https://personal.utdallas.edu/~yiorgos.makris/papers/itc12b.pdf

### 3.3 국부 결함의 미검출 및 평균 편향

[확립/본 보고서 수학 유도] 단일 결함 d(s)=A exp(−||s−c||²/(2w²))의 단순 평균 편향은 정확히

$$B_{\mathrm{local}}=\frac1n\sum_i d(\mathbf{s}_i)-\frac1{A_{\mathrm{eff}}}\int_\Omega d(\mathbf{s})dA.$$

결함 중심이 경계에서 w보다 충분히 멀고 w≪a일 때 원판 외부 적분을 무시한 근사 μ_d≈2πAw²/A_eff. 샘플의 가장 가까운 점이 결함 중심에서 δ [mm] 떨어진 경우 점관측 최대 진폭은 |A| exp(−δ²/(2w²)). 이상 검출 기준 τ [nm]가 있을 때 |A|>τ라면 이상적인 noiseless 점관측에서 검출 가능한 반경:

$$r_{\mathrm{det}}=w\sqrt{2\ln(|A|/\tau)}.$$

H≤r_det이면 원판 전체에 걸친 동일 진폭/폭의 단일 Gaussian 결함에 대한 기하적 sample-hit 조건이 성립한다. 반대로 H>r_det이면 놓칠 수 있는 위치가 있다. 이는 검출 확률·실제 장비 성능 보증이 아니며, footprint·노이즈·베이스라인 오차가 있는 경우 다시 평가해야 한다. |A|≤τ이면 무잡음에서도 임계값 초과를 보장하지 못한다.

원형 균일 footprint, spot 반경 b, 결함 중심에 정확히 계측할 때 관측 진폭의 비율은 아래 적분으로 구해진다.

$$\frac{d_{\mathrm{obs}}}{A}=\frac{2w^2}{b^2}\left[1-\exp\left(-\frac{b^2}{2w^2}\right)\right].$$

따라서 b≫w라면 신호가 희석되고, b≪w라면 점관측에 근접한다. 모두 본 보고서의 Gaussian 가정으로부터의 유도이며 실제 반사율 광학계에서 독립 측정이 필요하다.

독립 균일 무작위 점, 결함 검출 가능 영역의 면적률 p, n회 측정이면 hit probability=1−(1−p)^n. 유한 후보 N개 중 K개가 검출 가능하고 n개를 비복원 균일 추출하면 miss probability=C(N−K,n)/C(N,n). 고정/층화/adaptive 배치에는 이 독립식이 그대로 적용되지 않는다. p나 결함 면적을 모르면 실제 검출 확률도 not found.

가장 중요한 식별 불가능성: 유한 샘플 S에 대해 S에서 0인 매끄러운 bump 함수 d(s)를 빈 영역 내부에 만들 수 있다. h와 h+d의 관측이 같아도 내부 최대값과 규격 위반 여부는 다르다. 따라서 추가 공간 제약이나 추가 측정 없이는 맵 재구성 정확도를 높인 것만으로 국부 결함 부재를 보장할 수 없다. 실제 지속 국부 이상 주입 실험은 McLoone et al.(2018), §V-D, https://pureadmin.qub.ac.uk/ws/portalfiles/portal/139139177/FINAL_ACCEPTED_VERSION.PDF 참조.

### 3.4 기본 모델: 방사 추세 + 잔차 GP

[확립/제안 조합] g는 평균 0인 GP로 두고, 예를 들어 squared-exponential kernel:

$$K_g(\mathbf{s},\mathbf{s}')=\sigma_g^2\exp\left[-\frac12\left(\frac{(x-x')^2}{\ell_x^2}+\frac{(y-y')^2}{\ell_y^2}\right)\right].$$

σ_g [nm]: 공간 잔차 표준편차, ℓ_x,ℓ_y [mm]: 상관길이. 등방성이 확인되면 ℓ_x=ℓ_y. 이 정의에서 거리 ℓ의 상관은 exp(−1/2)≈0.6065이며, e-folding 거리는 √2ℓ이다. 공간 상관과 계측 반복오차를 혼동하지 않는다. 급격한 잔차에 Matérn 3/2 kernel을 비교 후보로 둘 수 있다:

$$K_g(d)=\sigma_g^2(1+\sqrt3d/\ell)\exp(-\sqrt3d/\ell).$$

d [mm], ℓ [mm]. kernel 식의 근거: C.E. Rasmussen, C.K.I. Williams(2006), MIT Press, GPML ch. 2 Eq. 2.31, ch. 4 §4.2, https://gaussianprocess.org/gpml/chapters/RW2.pdf ; https://gaussianprocess.org/gpml/chapters/RW4.pdf

점관측 근사에서 F는 n×p 설계행렬, 각 행은 φ(s_i)ᵀ; 실제 footprint가 크면 F_ij=∫W_iφ_j dA. y는 교정된 n×1 관측 벡터 [nm], C=K+Σ_m은 [nm²]의 n×n covariance; Σ_m은 독립 또는 상관 계측오차 공분산. K는 관측 간 GP covariance. footprint인 경우 K_ij=∫∫W_iW_jK_g dAdA'를 사용한다. k_* [nm²]: 관측과 목표 위치의 cross covariance.

$$\widehat{\boldsymbol\beta}=(F^TC^{-1}F)^{-1}F^TC^{-1}\mathbf y,$$

$$\widehat h(\mathbf{s}_*)=\boldsymbol\phi_*^T\widehat{\boldsymbol\beta}+
\mathbf{k}_*^TC^{-1}(\mathbf y-F\widehat{\boldsymbol\beta}).$$

$$v_* = K_{**}-\mathbf{k}_*^TC^{-1}\mathbf{k}_*
+(\boldsymbol\phi_*-F^TC^{-1}\mathbf{k}_*)^T
(F^TC^{-1}F)^{-1}
(\boldsymbol\phi_*-F^TC^{-1}\mathbf{k}_*).$$

v_* [nm²]는 고정된 covariance hyperparameter 및 미지 고정 평균계수 조건에서의 범용 크리깅 예측 분산이며, 새로운 계측값을 예측한다면 해당 독립 계측 분산을 추가한다. 추정된 hyperparameter 자체의 불확도 및 공정 외분포는 자동으로 포함되지 않는다. noise가 있으면 측정점에서도 재구성값과 읽기값이 같을 필요가 없다. 평균+공간 covariance의 근거: Jin et al.(2012) 식 (6)–(9), https://doi.org/10.1080/0740817X.2011.557030 ; GPML ch. 2 §2.2 및 §2.7, https://gaussianprocess.org/gpml/chapters/RW2.pdf

[제안] 실제 구현은 역행렬 계산 대신 Cholesky solve. 고정 배치와 계수라면 행렬 분해를 캐시하고, n 증가 시 재계산한다. GPML Algorithm 2.1에서 분해의 계산 복잡도 O(n³) 및 분해 후 점별 예측 분산 O(n²)을 확인할 수 있다(https://gaussianprocess.org/gpml/chapters/RW2.pdf). 점이 매우 적거나 rank 부족이면 방사/상수항을 줄이거나 독립 과거 prior로 제약하고 unknown을 기록한다. 일반적인 회귀모델보다 복잡한 머신러닝을 기본 엔진으로 선택하지 않는다.

## 4. (c) 공개 계수, 측정 조건 및 작동 범위

### 4.1 문헌 수치의 근거 수준

아래 수치는 장비 사양, 공정별 추정 결과, 합성실험 설정의 세 범주로 분리한다. 이들을 합쳐 범용 물성 범위를 만들어서는 안 된다.

| 항목 | 공개 수치·조건 | 증거 종류 및 적용 제한 | 출처 |
|---|---|---|---|
| 기판 두께 측정 범위 | SEMI MF1530 공개 Scope: 직경 ≥50 mm, 두께 약 ≥100 µm의 clean/dry wafer | 표준 적용 범위. nm 박막 두께 범위가 아님 | https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers |
| 기판 두께 표본 | MF533: flat ≤200 mm 5점, notch ≥200 mm 5 또는 9점 | 표준 측정 패턴. 국부 결함 보증 아님 | https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers |
| F50-UV / F50 박막 범위 | 5 nm–40 µm / 20 nm–70 µm; stack 의존 | 제조사 사양. 해당 optical model이 유효해야 함 | https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f50 |
| F50-UV / F50 정확도 | 각각 max(1 nm,0.2%), max(2 nm,0.2%) | 제조사 사양이며 물질 의존. 표준불확도로 해석 금지 | https://www.kla.com/wp-content/uploads/F50.pdf |
| F50-UV/F50 등 반복 precision | 0.02 nm (1σ): 500 nm SiO₂/Si 100회 측정의 일별 1σ, 20일 평균 | 제조사 조건부 반복성. 식각 CD·HfO₂·hBN에 전용 금지 | https://www.kla.com/wp-content/uploads/F50.pdf |
| F50 계열 spot | 일반 1.5 mm, 옵션 150 µm까지; XT 60 µm, sX 10 µm | 장비/옵션 사양. 실측 footprint response와 별개 | https://www.kla.com/wp-content/uploads/F50.pdf |
| F50 처리 속도 예 | 200 mm chuck의 일반 vacuum chuck 조건에서 5/25/56점에 5/14/29 s | 장비 사양. queue/handling 포함 여부와 실제 장비의 총 cycle time 별도 측정 | https://www.kla.com/wp-content/uploads/F50.pdf |
| NIST F50 UV mapping | 100/150/200 mm wafer; 최대 2점/s, 극/직교/직선 및 edge/center exclusion | 실제 시설 설명 | https://www.nist.gov/laboratories/tools-instruments/nanofab-tool-filmetrics-f50-uv-mapping-reflectometer |
| 절단 기판 프로파일 GP | 6-inch ingot, 접촉 probe, 71 wafers 중 1 golden, 70 평가; 초기 100점, 이후 70점 추가; 최소 거리 3 mm; local variance power t=1.97 | Jin et al.(2012), 절단 공정의 golden wafer 적합치. 일반 물성 아님 | https://doi.org/10.1080/0740817X.2011.557030 |
| 절단 GP scale 및 분산 | 초기 적합 Φ=[5.95,2.50], σ_Z²=2.79; 추가 계측 뒤 Φ=[4.20,5.00], σ_Z²=4.96; 두께 잔차 단위 µm이므로 분산 µm². 초기/추가 RMSPE=0.8662/0.8389 µm | Jin et al. §3.3 식 (14)–(15). Φ의 좌표 수치 스케일을 원문 데이터로 확정하지 못했으므로 mm⁻² 환산은 not found | https://bpb-us-e1.wpmucdn.com/sites.gatech.edu/dist/4/216/files/2019/05/Sequential-measurement-strategy-for-wafer-geometric-profile-estimation_p80-1.pdf?bid=216 |
| RBF 모사 폭 | S_f=0.3,0.6; Fig.6에서 0.2–1.0 비교; 단위 원판 좌표 | McLoone et al.(2018) 합성 실험. 실제 ℓ [mm] 아님 | https://doi.org/10.1109/TASE.2017.2786213 |
| Zernike 모사 | N=7, 36항, α_i~N(0,8 exp(−0.3i)) | McLoone et al. 합성 분포. 독립 실측 계수 아님 | https://doi.org/10.1109/TASE.2017.2786213 |
| 전기검사 GP 성능 | 8,440 wafers, 21 sites, 269 parameters; GP 평균 상대오차 2.09%, 비교 Virtual Probe 2.68% | Kupp et al.(2012), 기존 21점의 leave-one-out 결과이며 양산 박막/미측정 die 전체 검증 아님 | https://personal.utdallas.edu/~yiorgos.makris/papers/itc12b.pdf |
| hBN 두께 추정 | as-transferred monolayer 4.1±0.1 Å, air-annealed 2.5±0.1 Å, 광학함수 가정 | Crovetto et al.(2018), 두께 추정 결과. ±0.1 Å를 site 반복성으로 사용하지 않음 | https://doi.org/10.1021/acsami.8b08609 |

Jin et al.의 Gaussian correlation은 ψ=exp(−Σ_i φ_i Δx_i²)이므로 물리 좌표로 표현된 경우 φ_i [mm⁻²], 본 보고서 커널과 대응은 ℓ_i=1/√(2φ_i)이다. 단, 문헌의 숫자에 사용된 실제 좌표 정규화/단위를 확인하기 전에는 수치 변환하지 않는다. 원문에서 계측 잡음을 profile accuracy requirement보다 무시할 수 있다고 가정했지 독립 장비 noise를 공개했다고 보아서는 안 된다.

[not found] 표준화된 300 mm post-etch CD/깊이의 β_r, β_x, β_y, σ_g, ℓ_x, ℓ_y의 독립 측정 범위, defect A/w의 공정별 공동 분포, 해당 계수의 chamber 간 전이 가능 범위, 실제 edge-exclusion 보편 단일값. SEMI M1의 최신 전문 및 공정별 계약상의 실제 exclusion 값도 확보하지 못했다. SEMI 표준 공개 초록만으로 조문 준수나 모든 물리 조건을 확인했다고 주장하지 않는다.

### 4.2 계수의 독립 식별 계획

[제안] 계수는 표준 자료에 숫자가 없다고 임의로 고정하지 않고 아래 순서로 식별한다.

1. 교정용 별도 wafer에서 같은 위치의 반복 실측으로 σ_rep와 장비 bias, reload 및 날자 변동을 분리. 참고: https://doi.org/10.59161/JCGM100-2008E
2. 제품·층·recipe·chamber가 알려진 dense calibration wafer에서 방사/방향 회귀계수를 추정. wafer마다 β를 추정하고 제품군 분포를 저장. 측정오차 보정 후 잔차 r_i=y_i−φ_iᵀβ를 계산한다.
3. lag bin B(h)의 잔차 variogram을 계산:

$$\widehat\gamma(h)=\frac{1}{2|B(h)|}\sum_{(i,j)\in B(h)}(r_i-r_j)^2.$$

h [mm]: 거리 구간, |B(h)|: 해당 거리의 점쌍 수, γ [nm²]. 독립 동일 분산 측정오차가 있으면 i≠j에서 이론적으로 γ_obs(h)=γ_g(h)+σ_rep²이며, 등방 SE 가정의 γ_g(h)=σ_g²[1−exp(−h²/(2ℓ²))]. 공통 교정편차는 차분에서 상쇄될 수 있으나 site마다 다른 위치·광학 bias는 상쇄되지 않는다. 이 식은 covariance 정의에서 유도된다: https://gaussianprocess.org/gpml/chapters/RW4.pdf
4. 제한 최대우도 또는 교차검증으로 ℓ,σ_g를 calibration set에서 적합. 낮은 lag에 쌍이 없으면 short-range 상관길이는 식별 불가. sample diameter보다 큰 ℓ은 일정/방사 추세와 혼동될 수 있다. 계수의 신뢰구간 및 적합 실패를 저장한다.
5. 별도 reference microscopy/검사 또는 독립적인 seeded-defect wafer로 A,w, footprint response, 실제 검출 민감도 및 false-positive rate를 산출. synthetic anomaly는 코드 검산만 담당하며 실측 교정을 대체하지 않는다.
6. 시간 변화 상태가 필요할 경우 β_{k+1}=β_k+B u_k+η_k를 후보로 한다. B는 레시피 변화당 nm/입력단위, η covariance는 nm²/step의 discrete increment 분산. Δt가 다르면 process noise 모델을 별도 정의한다. 본 질문의 독립 실측 B, 시간상관 계수: not found. 따라서 M0에서는 시간 진화 없이 wafer별 snapshot으로 처리한다.

### 4.3 작동 한계 및 실패 조건

[확립/제안] 아래 기준은 모델의 가정과 독립 검증에 근거해 정해야 한다. 보편적인 수치 cutoff는 not found.

| 조건 | 실패 징후 / 조치 | 근거 |
|---|---|---|
| 설계행렬 rank 부족 | 동일 반경이나 좁은 위치군에서 방사 추세 식별 불가; 점 추가/모델 차수 축소 | §3.1 선형대수 유도; https://gaussianprocess.org/gpml/chapters/RW2.pdf |
| 국부 결함 크기 ≪ H 또는 spot | smooth GP가 결함을 누락·희석; 독립 결함 검출기/추가 점 | §3.3 유도; https://doi.org/10.1109/TASE.2017.2786213 |
| ℓ보다 관측 간격이 지나치게 큼 | residual 예측이 prior로 회귀, 높은 예측분산; 측정 밀도 상향 | GP kernel 정의 https://gaussianprocess.org/gpml/chapters/RW4.pdf |
| edge/외삽·notch | 훈련 영역 밖 추정과 boundary trend 오판; mask 및 edge holdout | https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system ; https://doi.org/10.1080/0740817X.2011.557030 |
| 광학 stack 또는 recipe 변경 | measurement model 자체가 바뀔 수 있음; 교정 재확인 | https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f50 ; https://doi.org/10.1117/12.2657471 |
| 국소/비정상·비등방 | 전역 stationary kernel의 불확도 과신; Matérn/비등방/국부 모델 또는 측정 | https://gaussianprocess.org/gpml/chapters/RW4.pdf |
| 동적 sampling | 여러 wafer에 걸쳐 지속된 결함은 유리할 수 있으나 transient는 놓칠 수 있음; 같은 wafer 검출과 분리 | https://doi.org/10.1109/TASE.2017.2786213 |
| 장비 bias 또는 noise floor | residual이 실제 물리변동으로 오인됨; 독립 반복교정 | https://doi.org/10.59161/JCGM100-2008E |

[제안/정량 설계 예] 모델 상관함수가 SE라면 거리 2ℓ에서 상관은 exp(−2)≈0.1353이다. H/ℓ, spot/w, σ_rep/σ_g를 run metadata로 노출하고 각각의 실제 허용범위를 dense held-out 결과로 동결한다. 임의의 H≤ℓ을 범용 안전선으로 선포하지 않는다.

## 5. (d) 공개 고밀도 reference wafer 및 subsampling 증거

### 5.1 최우선: NIST HfO₂/Si reference material 프로젝트

[확립/원자료 목록] Donald A. Windover, Justin M. Gorham, Chris Yung (2025), NIST Public Data Repository, Nanometer-Scale Planar Reference Materials Project data: Year 2025 Set 00, ~10 nm Hafnia on Silicon, deposited via ALD on 200 mm wafers.

- 공식 DOI: https://doi.org/10.18434/mds2-3930
- 원자료 landing: https://data.nist.gov/od/id/mds2-3930
- 정부 카탈로그 및 파일별 resource 목록: https://catalog.data.gov/dataset/nanometer-scale-planar-reference-materials-project-data-year-2025-set-00-10nm-hafnia-on-si
- NIST 공식 프로젝트 설명: https://www.nist.gov/programs-projects/nanometer-scale-planar-reference-materials
- 공식 제품 목록의 데이터 연결: https://www.nist.gov/metis/products

카탈로그는 200 mm Si wafer 12장, 65 ALD cycles, 네 번의 증착과 top/middle/bottom 배치를 기록한다. 측정은 J.A. Woollam M-2000 DI 분광 타원편광계 및 Rigaku SmartLab XRR로 수행됐다. full-wafer SE map 4장이 준비되며, 해당 reference wafers의 XRR은 중앙 및 ±52.5 mm 좌표 조합의 9개 위치로 문서화되어 있다. 날짜와 wafer ID는 §6.2에 검증 입력으로 명시한다.

원자료 위치(공식 resource 목록에 기재된 이름과 포맷):
- CHIPS-6-02-25-00-set/25-02/data/raw/se/CHIPS-6-02-25-02-thickness (TXT, PNG)
- CHIPS-6-02-25-00-set/25-04/data/raw/se/CHIPS-6-02-25-04-thickness (TXT, PNG)
- CHIPS-6-02-25-00-set/25-08/data/raw/se/CHIPS-6-02-25-08-thickness (TXT, PNG)
- 대응 parameters 및 n 파일, 각 wafer의 data/raw/xrr/ 파일과 measurement-details 디렉터리.

[제한] 카탈로그 본문에서 25-04를 한 곳 24-04로 기재한 불일치가 있으나 resource 경로 및 증착 #2 설명의 25-04를 사용한다. 실제 값은 수정하지 않는다. XRR 데이터가 SE 불확도를 줄이는 데 활용될 예정이라고 기재되어 있지만 이것이 완료된 인증을 뜻하지 않는다. 이번 웹 접근에서 NIST 동적 landing은 Loading 상태이고 카탈로그 raw table 다운로드/좌표별 불확도 검증은 수행하지 못했다. 실제 고밀도 site 수, spacing, edge exclusion, per-site uncertainty [nm], optical fit와 XRR cross-calibration 결과: **not found**. 따라서 공개 파일 목록 확인 수준의 최우선 후보이며, 완성된 독립 정확도 검증으로 기록하지 않는다. 9점 XRR과 dense SE는 서로 다른 관측 연산자이므로 sparse SE는 dense SE에서 직접 추출하고 XRR은 별도 reference anchor로 사용한다.

### 5.2 공개 hBN 원자료 — 국부 공간 변화에 대한 외부 시험

[확립] Andrea Crovetto, Patrick Rebsdorf Whelan, Ruizhi Wang, Miriam Galbiati, Stephan Hofmann, Luca Camilli (2018), ACS Applied Materials & Interfaces 10(30), 25804–25810. DOI https://doi.org/10.1021/acsami.8b08609 . 원자료 Zenodo DOI https://doi.org/10.5281/zenodo.1312844 ; https://zenodo.org/records/1312844

연구자 공개 원자료 파일:
- Ellipsometry_maps_raw_data_processA.xlsx (MD5 0dad70850eb603a2e22650845ecd24c2)
- Ellipsometry_maps_raw_data_processB.xlsx (MD5 8d918b0f71774a549f15b53b4687fb14)
- Figure S14_top/middle/bottom.tif 및 AFM용 Figure S15a–d.gwy, Raman 텍스트 파일.

광학 역산에 의한 두께/연속성 관측이며, 앞서 인용한 ±0.1 Å는 연구 결과의 불확실성 표현이다. 반복성이나 전체 맵 각 점의 표준불확도로 단정할 수 없다. 원본 xlsx의 직접 다운로드 및 셀 검사 미완료; 정확한 sheet 이름, 실제 좌표 간격, 동일 장비 독립 반복오차, full wafer edge exclusion: not found. 먼저 xlsx의 좌표/단위/fit 항목을 검증하고 이후 §6과 동일한 공간 블록 holdout 방법을 사용한다.

[미확립/신규 벤치마크] Zhang, Guo, Liu, Song, Zheng(2026), Journal of Semiconductors, accepted manuscript, DOI https://doi.org/10.1088/1674-4926/26070009 의 공개 검색 인덱스 Table 1은 hBN 6 maps, 2340 spatial points, AlN MOVPE 13 maps×41 points와 OpenMV 184×9를 구분한다. Fig. 7은 spatial-block CV, Fig. 8은 어려운 케이스와 쉬운 케이스의 차이를 제시한다. 직접 article open은 cache miss여서 Table/Figure 인덱스까지만 확인했다. AlN의 정확한 Zenodo 원자료 DOI, 계측기 반복성 및 좌표는 not found. 이를 독립 원자료 확보로 세지 않는다. https://www.jos.ac.cn/en/article/doi/10.1088/1674-4926/26070009

### 5.3 공개 논문에서 재현 가능한 그림 수준의 비교

| 연구 | dense 또는 상대적으로 dense reference | sparse 및 비교 위치 | 원자료/계측 불확도 판정 |
|---|---|---|---|
| Jin, Chang, Shi (2012), IIE Transactions 44(1), 1–12 | 절단 silicon wafer 71장의 접촉 probe 전체 측정, 1 golden/70 평가 | Fig. 5(b,c) 초기 100점과 profile 비교, Fig. 6 성능; 75% fit/25% 내부 test | raw three-column matrices 공개 다운로드 not found; probe 반복성 수치 not found. https://doi.org/10.1080/0740817X.2011.557030 |
| McLoone, Johnston, Susto (2018), IEEE TASE 15(4), 1692–1703 | 316 wafers×50 sites, 디스크 드라이브 read/write head 공정, 정규화 | Table I의 7점 site ID: 45,27,1,24,9,49,14. Fig. 5는 실제/재구성 점 위치, Fig. 7 및 Table II 비교 | 정규화 축이므로 mm/nm 원시표 및 불확도 not found. https://pureadmin.qub.ac.uk/ws/portalfiles/portal/139139177/FINAL_ACCEPTED_VERSION.PDF |
| Doutt, Chen, Ravoory, Tran, Rothstein, Kampel, Tamam, Aboody, Ger, Vedala (2023), SPIE 12496, 124960B | dense FWM OCD | Fig. 1 sparse/dense/추정 점 표시; §4 etch, CMP, film deposition 예시 | arbitrary units; 원시 좌표별 CD값과 독립 불확도 not found. https://www.novami.com/wp-content/uploads/2023/05/full-wafer-ocd-metrology-increasing-the-rate-without-the-cost-of-ownership-penalty.pdf |
| Kupp, Huang, Carulli, Makris (2012), IEEE ITC paper 5.1 | 21 e-test sites/wafer (상대적 기준; 실제 모든 die의 dense map이 아님) | 20점으로 나머지 1점씩 예측; Fig. 7–14 | raw 및 instrument uncertainty not found. https://personal.utdallas.edu/~yiorgos.makris/papers/itc12b.pdf |

### 5.4 공개되었지만 본 목적에 부족한 데이터

OpenMV Silicon wafer thickness: 184 consecutive batches×9 locations, 출처 미상 산업 데이터, 비밀 유지를 위해 중심화 및 스케일링. 공개 설명 https://www.openmv.net/info/silicon-wafer-thickness ; CSV https://www.openmv.net/file/silicon-wafer-thickness.csv . 좌표, 물리 단위, spot, 불확도, dense truth가 없으므로 회귀 연산이나 wafer 순서의 smoke test에만 사용할 수 있다. 보간해 만든 41점 배열을 실제 41점 계측으로 취급하지 않는다. 공개 설명과 미리보기는 확인했으나 이번에 CSV 전량을 내려받아 계산하지 않았다.

결론: 공개 접근 가능한 raw dense map 후보를 발견했으나 **물리단위 원시 좌표값 + 문서화된 동일 장비 sparse subset + 독립적인 점별 instrument uncertainty + 사전에 봉인한 허용오차**를 모두 이번 조사에서 확보한 검증 세트는 not found. 그림이나 보간 결과로 증거 부족을 메우지 않는다.

## 6. (e) Held-out 검증 설계

### 6.1 먼저 봉인하는 합성 정답 — 수학 및 구현 검증

[제안] 아래 입력은 시험용으로 본 연구가 결정한 숫자이지 공개 계수 범위가 아니다. analytic field의 정답이 있으므로 코드 검증에는 적합하다. 전체 면적 평균과 극값을 독립 적분으로 계산하여 회귀 코드의 값과 비교한다.

- D=200 mm, e=2 mm, a=98 mm, nominal layer thickness β₀=100 nm.
- 정상 h=100+8ρ²+2x/a−3y/a [nm].
- 측정 9점: center, ρ=0.45의 각도 0°,90°,180°,270°, ρ=0.9의 각도 45°,135°,225°,315°; 추가 target은 dense grid의 모든 점 중 입력 좌표 제외.
- 먼저 σ=0, W_i는 점관측으로 설정. 설계행렬 rank=4를 사전 확인한다.
- 두 번째 case: d(s)=12 exp(−||s−(25,20)||²/(2·3²)) [nm], 좌표·폭 단위 mm. noise/footprint 영향 분리 시험.
- 세 번째 case: β_r를 8→−8 nm로 변경; 장비 bias=+0.5 nm 또는 ε~N(0,0.1² nm²)를 명시적으로 주입하여 drift와 noise 분리.
- 네 번째 case: 모든 점 동일 radius로 만들어 rank fail 확인.
- 독립 grid spacing 1 mm, disk mask 및 평가점 좌표 hash를 사전에 고정. 동일 입력 history 재실행/저장 복원 시 동일 결과.

합성 정상장의 평균은 100+8/2=104 nm(방향항 평균 0). M0 linear model과 완전 rank에서 noiseless 근사오차는 수치연산 허용오차만 존재한다. 코드 검산 tolerance 예: 최대 절대오차 10⁻⁸ nm(double precision에서의 제안값으로 실제 수치 안정성 확인), 합성 정상 case의 mean=104 nm. 결함 case에 대해 정확 복원을 요구하지 않고 최소한 미관측 위험 및 높은 H를 보고하고, 적절한 추가 측정 없이는 OK 판정 금지. 이론 근거: §3의 유도; https://gaussianprocess.org/gpml/chapters/RW2.pdf

### 6.2 실제 held-out: NIST ALD 25-08/25-12 (실행 전 검증 계약)

[제안] NIST 2025 reference set을 대상으로 다음 순서를 봉인한다. 전체 원자료 수치에 접근하지 못했으므로 이번 답변에서는 실제 RMSE 및 판정 결과를 계산하지 않았다. 이는 사전 검증 프로토콜이다.

| 항목 | 사전 고정 |
|---|---|
| 원자료 버전 | NIST DOI 10.18434/mds2-3930, CHIPS-6-02-25-00-set; 파일 SHA256, header, units, coordinate mask를 ingest 담당자가 기록 |
| 교정 wafer history | 25-02: 2025-06-25 증착 #1 middle; 25-04: 2025-06-27 #2 top; 이들의 공개 dense SE만 calibration 허용 |
| held-out A | 25-08: 2025-06-30 #3 middle. 25-02와 같은 장비 배치 위치에서 다른 증착일 |
| held-out B | 25-12: 2025-07-02 #4 bottom. 배치 위치 변화에 대한 stress validation이며 충분한 calibration 근거가 없으면 out-of-domain |
| 공통 입력 history | 200 mm Si, 65 HfO₂ ALD cycles, batch position 및 날짜, 장비와 optical fit metadata. recipe 전체의 시간별 setpoint 로그 not found |
| 기준 파일 | 각 wafer의 data/raw/se/CHIPS-6-02-25-xx-thickness TXT 및 PNG; 실제 table 좌표와 units를 확인해야 함 |
| 장비 기준 | M-2000 DI SE; XRR 9점 별도 교차검사. SE/ XRR footprint mismatch와 uncertainty 기록 |
| sparse masks | 아래 위치 선정 규칙으로 좌표만 사용해 동결, sample values는 그 후 입력 |
| 예측 | 미측정 기준점에서 SE와 같은 measurand의 thickness [nm], 평균/범위 [nm], 예측표준편차 [nm] |
| 결과 | not found — 본 보고서 작성 중 held-out 수치를 열어 실행·채점하지 않음 |

위 날짜와 위치는 NIST 공식 카탈로그: https://catalog.data.gov/dataset/nanometer-scale-planar-reference-materials-project-data-year-2025-set-00-10nm-hafnia-on-si ; DOI https://doi.org/10.18434/mds2-3930 . 25-04/24-04 불일치와 25-12 자료의 구체적 파일 header는 ingest 시 확인.

**site 선택 규칙:** 실제 table에서 valid coordinates만 이용한다. wafer 중심 및 명목 (±52.5,0),(0,±52.5),(±52.5,±52.5) mm의 Cartesian 3×3 조합을 target으로 삼는다(제안 배치; NIST의 XRR 위치 설명을 참고했지만 실제 SE 좌표와 동일하다고 주장하지 않음). 실제 측정 가능 nearest site에 snap하고 선택 충돌 시 아직 미사용인 다음 가장 가까운 점을 선택한다. 거리 동률이면 x, y, 원본 row ID의 오름차순. 원시 좌표 목록과 유효 마스크를 확인한 다음 허용 snap 거리와 footprint를 계측 recipe에서 고정; 허용 밖이면 해당 case는 부적합/추가 계측으로 표시한다. 5점은 center+축방향 4점, 9점은 전체. 추가 17점 계획은 geometry-only maximin으로 9개부터 확장한다. n이 부족하면 해당 팔은 실행하지 않는다.

추가로 한 사분면을 통째로 가리는 spatial-block holdout과 바깥 ring holdout을 정한다. 정상 random site holdout과 별도로 채점한다. 이 절차는 좌표 외 결과값을 사용하지 않는다. 선택된 실제 좌표·유효점 수·H·hash는 파일을 읽은 후 기록해야 하며 현재 수치는 not found. 동적 sampling 실험은 한 wafer에서 누적 실측을 추가하는 팔과 여러 wafer에서 위치를 교대하는 팔을 혼합하지 않는다.

### 6.3 비교 팔, 지표, 분모

동일 dense wafer에서 동일 관측 subset을 모든 알고리즘에 공급한다. 기준 M0=단순 평균, M1=방사/방향 WLS, M2=M1+SE residual GP, M3=M1+Matérn residual GP(선택 실험). calibration에서만 hyperparameter 및 모델 차수를 결정; test wafer에서 β 업데이트는 공개된 sparse y만 사용. held-out truth를 tuning 또는 site 선택에 사용하지 않는다. 실측이 아닌 보간 이미지 pixel을 평가 기준점으로 쓰지 않는다.

H_set=T\\S는 실제 미측정 reference 좌표 집합, m=|H_set|. e_i=ĥ_i−y_ref,i [nm].

$$\mathrm{Bias}=\frac{1}{m}\sum e_i,\quad
\mathrm{MAE}=\frac{1}{m}\sum |e_i|,\quad
\mathrm{RMSE}=\sqrt{\frac{1}{m}\sum e_i^2},\quad
E_{\max}=\max|e_i|.$$

공간 점이 비균일하면 사전 고정 면적 가중 w_i≥0, Σw_i=1을 사용한 area-weighted RMSE=√(Σw_i e_i²), bias=Σw_i e_i도 보고한다. 관측 수 기준 metric과 면적 기준 metric을 섞지 않는다.

$$\mu=\sum_i w_i h_i,\qquad \sigma_{\mathrm{WIW}}=\sqrt{\sum_i w_i(h_i-\mu)^2},\qquad R_h=\max h_i-\min h_i.$$

모두 nm, w_i는 무차원. 가중치는 동일한 dense reference grid에 대한 면적 대표값이며 물리 전체 원판의 극값을 보장하지 않는다. range 오류 e_range=R_pred−R_ref [nm]. 명시적인 specification이 있는 경우 LSL,USL [nm]로 out-of-spec 비율 Σw_i 1(h_i<LSL 또는 h_i>USL), defect TP/FN/FP/TN은 기준 정의의 독립 unit(점/die/결함 instance)을 동일하게 적용한다.

$$\mathrm{Recall}=\frac{TP}{TP+FN},\qquad
\mathrm{FPR}=\frac{FP}{FP+TN}.$$

결함 없는 wafer는 recall 분모 0이면 undefined; 100% 처리 금지. 신뢰구간 coverage=(1/m)Σ_i 1(|e_i|≤k·√v_{e,i}), v_e는 prediction과 reference의 차이 불확도 분산. Gaussian/독립 가정에서는 v_e=v_pred+u_ref²; 같은 장비 공유 오차가 있으면 −2cov를 포함. 이는 calibration 근거가 있는 경우에만 nominal 95% coverage 등의 판정이 의미가 있다. 오차단위 nm와 포함확률을 함께 기록한다.

상대오차를 요구하면 분모가 0 근처인 정규화 데이터에는 적용하지 않는다. Kupp et al.(2012) Eq. (17)–(18)의 e-test MAPE는 각 실측값 절댓값을 분모로 사용하며 위 RMSE와 다르다: https://personal.utdallas.edu/~yiorgos.makris/papers/itc12b.pdf . 참조 불확도 결합: https://doi.org/10.59161/JCGM100-2008E

### 6.4 결과를 보기 전에 acceptance tolerance를 선택하는 규칙

[확립] JCGM 106:2012, The role of measurement uncertainty in conformity assessment, BIPM: https://doi.org/10.59161/JCGM106-2012 는 사양과 불확도, 수락/거절 위험의 관계를 다룬다. 모델 검증에 아래와 같이 적용하는 것은 본 보고서의 제안이며 JCGM이 특정 RMSE 한계를 지정한 것이 아니다.

[제안] 다운스트림 공정/수율 판단을 담당하는 사람이 제품 사양과 위험예산을 calibration 이전에 승인한다. 모델 error budget τ_RMSE, τ_bias, τ_max, τ_range [nm] 및 false-negative 상한을 미리 정한다. 독립 reference uncertainty를 먼저 평가한다. 허용오차가 reference 자체의 불확도와 비슷하거나 더 작다면 더 정밀한 참조 없이 합격 판정하지 않는다.

예시(설명용 가정; NIST 실제 사양 아님): 제품에 ±2 nm 허용 폭이 있고 그 half-width의 25%를 map error budget으로 배정한다면 τ_RMSE=0.5 nm. 예를 들어 별도 승인된 τ_bias=0.2 nm, τ_max=1.0 nm를 사용할 수 있다. 이는 모두 임의의 계약 예이지 업계 표준값이 아니다. 95% 참조오차 범위 등이 제품 위험을 만족하도록 사전 결정한다. 실제 HfO₂/Si 또는 TAKT 식각 공정에 허용된 tolerance는 not found.

보다 보수적인 예: 점별 참조 오차 δ_i의 사전 동시 포함 상한 U_i가 있고 해당 포함 사건이 성립할 때 삼각부등식에 의해 실제 RMSE≤RMSE_obs+√(Σw_i U_i²). 따라서 이 상계가 τ_RMSE 이하인지를 볼 수 있다. 개별 95% U를 그대로 모든 점 동시 95% 상계로 취급하지 않는다. uncertainty가 미확보면 PENDING/INDETERMINATE. 모델끼리 상대 우수해도 절대 오차 예산을 충족하지 않으면 불합격이다.

wafer/lot별로 결과를 요약하고, 표본이 충분할 경우 wafer 또는 lot 단위 resampling/paired comparison으로 불확도를 산출한다. 25-08/25-12 두 장만으로 population defect miss rate 또는 범용 성능 보증을 내리지 않는다. 이후 독립 dense wafers를 추가한다. 실제 held-out 결과를 보고 허용오차를 올리는 것은 금지한다.

### 6.5 문헌의 고정 결과와 본 검증 계약의 차이

Jin et al.(2012)의 실험은 §3.3에서 Th_σ²=0.04, 즉 0.2 µm의 설계 정확도 기준을 사용했다. 초기 100점, 이후 70점씩 추가한 조건이며 이는 절단 기판 형상, 70개 평가 wafer를 대상으로 한 결과다. 해당 수치를 nm 박막이나 CD tolerance로 사용하면 안 된다. Fig. 5–6, https://doi.org/10.1080/0740817X.2011.557030

McLoone et al.(2018), Table IV의 국부 이상 실험은 200개 정상 wafer로 학습하고 나머지 116개에 동일 위치의 지속적 합성 RBF perturbation을 더해 1000회 실험했다. 검출률 static random 29.7%, static FSCA 43.8%, dynamic RDS/SDS-Corr/SDS-NMSE 100%, CDS 99.8%. 이는 지속 이상, 논문에서 정한 정규화 진폭/폭 분포와 95% prediction interval 조건에서의 검출 실험이며, 실제 순간 결함이나 독립 측정 불확도를 포함한 보증이 아니다. 원문 §V-D, Table IV: https://pureadmin.qub.ac.uk/ws/portalfiles/portal/139139177/FINAL_ACCEPTED_VERSION.PDF

## 7. 이산시간 엔진 구현 제안

[제안] 시뮬레이터 내부 상태는 material truth, instrument state, observations, estimate를 분리한다.

| 단계 | 상태/동작 | 규칙 |
|---|---|---|
| ENTER | 이전 공정의 h_truth 및 wafer/layer identity | 불변 snapshot ID 저장 |
| PLAN | 고정 또는 추가 측정 site 선택 | 좌표/마스크/계수 version/hash 저장, 미래 truth 접근 금지 |
| MEASURE | 각 site scan event, 이동·settling·측정 시간 누적 | y=footprint(h_truth)+bias+noise, timestamp 저장 |
| RECONSTRUCT | 실제 획득 y만으로 WLS/GP | missing 및 model validity 체크, uncertainty map |
| CHECK | RMSE는 reference가 있을 때만; 실시간은 uncertainty/holdout calibration에 의한 경보 | 미관측 영역을 정상으로 확정하지 않음 |
| EXTRA | 필요 시 추가 site 및 resource cost | 목표 영역·선정 이유·budget 기록 |
| EXIT | 추정/판정 downstream 전달 | 품질 실제 상태를 estimate로 덮어쓰지 않음 |
| SAVE/RESTORE | truth snapshot, 계수, 측정 기록, scan index, seed, cache version 보관 | 이전 측정 noise를 다시 뽑지 않고 동일 history 재현 |

계측시간 제안식 T=T_load+Σ_i(t_move,i+t_settle,i+t_read,i)+T_unload+T_compute [s]. 각 시간은 장비 timestamp로 독립 측정한다. 이산 step Δt [s]에서는 완료 시각을 물리 시간으로 누적하고, tick 경계에서 event 완료를 반영한다(ceil(T/Δt) 방식이면 그 quantization을 기록). F50의 제조사 속도는 실제 TAKT 장비 총 소요시간으로 보정 없이 사용하지 않는다. 근거 장비 사양: https://www.kla.com/wp-content/uploads/F50.pdf

[제안] 모델 registry 상태:
- M0: 평균/방사 WLS — 구현 및 합성 정답 검증 가능.
- M1: residual GP — 독립 dense calibration과 measurement covariance 없으면 provisional.
- M2: defect risk channel — 실제 결함 검출 curve가 없으면 synthetic-only.
- M3: 자동 adaptive sampling — 공정별 시간/비용과 FN risk 검증 이후 활성.
- validation_status는 UNVERIFIED / SYNTHETIC_VERIFIED / CALIBRATED / HELDOUT_VALIDATED / OUT_OF_DOMAIN으로 구분. 본 보고서 자체는 알고리즘을 실행하지 않았기 때문에 SYNTHETIC_VERIFIED도 아직 부여하지 않는다.

동적 방문 주기 참고: McLoone et al.(2018) §III 및 Eq. (21)의 MSSI 개념은 어떤 후보 위치가 여러 wafer에 걸쳐 계속 미측정되는지를 기록한다. 이 개념을 사용해 max skip count와 실제 wall-clock revisit time을 관리하되, 다른 wafer를 방문하는 것이 동일 wafer를 검사한 것으로 산입되지 않도록 한다. https://doi.org/10.1109/TASE.2017.2786213

## 8. 확립·관행·논쟁 분리 및 조사 한계

| 구분 | 판정 |
|---|---|
| 확립 | 중심 좌표 정의(SEMI M20), 기판 두께 계측의 제한된 적용 범위(MF533/MF1530), 반복성과 불확도 구분(GUM/NIST), GP의 조건부 예측과 방사/국부 편향의 수학적 유도 |
| 관행 | 공정·장비별 sparse mapping, dense 기준 대비 보간·학습, edge/center exclusion, 과거 데이터를 활용한 site 선택 |
| 논쟁/미확립 | 모든 공정에 대한 단일 최적 kernel, 고정 5/9점의 범용 정확도, 물리적 근거 없는 hyperparameter 전이, 고밀도 이미지의 실제 계측과 동등성 |
| not found | 공정별 방사 계수의 독립 실측 범위, 범용 ℓ/σ_g 및 local defect A,w의 실측 공동분포, HfO₂/hBN 점별 reference uncertainty, 모든 데이터 요건을 충족하는 paired raw dense/sparse dataset, TAKT post-etch 수락 tolerance, 시간 evolution 계수 |
| 작업상의 제한 | 주요 GP 논문 저자 공개본/본문을 읽었고 GPML 및 KLA/SPIE PDF 일부 화면 확인. Jin/Kupp/McLoone의 PDF 스크린샷 요청은 cache miss로 본문 추출에 의존했다. SEMI의 유료 전문은 미확보. NIST 및 Zenodo 원자료 목록 확인에 그쳤고 실제 데이터 ingestion·모델 적합·블라인드 채점은 미실행. 2026년 Journal of Semiconductors 논문 직접 열기는 실패하여 검색 인덱스 Table/Figure만 사용했다. |

관련 URL: https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system ; https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers ; https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers ; https://doi.org/10.59161/JCGM100-2008E ; https://gaussianprocess.org/gpml/chapters/RW2.pdf ; https://gaussianprocess.org/gpml/chapters/RW4.pdf ; https://doi.org/10.1080/0740817X.2011.557030 ; https://doi.org/10.1109/TASE.2017.2786213 ; https://doi.org/10.1117/12.2657471 ; https://doi.org/10.18434/mds2-3930 ; https://zenodo.org/records/1312844

## 9. 최종 권고-근거 URL 매핑

| ID | 권고 | 근거와 적용 범위 | 근거 URL |
|---|---|---|---|
| S118-R01 | 연속 품질장과 실제 측정 및 재구성 배열을 분리 | 산업 metrology/reconstruction 구분, 관측연산자 설계 | https://doi.org/10.1109/TASE.2017.2786213 ; https://doi.org/10.1117/12.2657471 |
| S118-R02 | 중심 좌표·notch transform·edge mask·실제 site 목록 저장 | SEMI M20 및 NIST mapping | https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system ; https://www.nist.gov/laboratories/tools-instruments/nanofab-tool-filmetrics-f50-uv-mapping-reflectometer |
| S118-R03 | candidate/die/spot/wafer 관측률을 별도 계산하고 H 보고 | sparse 산업 사례와 공간 설계; 분모 및 H는 본 보고서 정의 | https://doi.org/10.1117/12.2657471 ; https://doi.org/10.1080/0740817X.2011.557030 |
| S118-R04 | 계측 반복오차를 별도 측정하고 GUM 공분산으로 합성 | 계측 지침 및 조건부 장비 사양 | https://doi.org/10.59161/JCGM100-2008E ; https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; https://www.kla.com/wp-content/uploads/F50.pdf |
| S118-R05 | M0 저차 방사/방향 회귀를 먼저 구현 | 반경 고려의 실제 e-test 사례 및 기판 GP 평균항 | https://personal.utdallas.edu/~yiorgos.makris/papers/itc12b.pdf ; https://doi.org/10.1080/0740817X.2011.557030 |
| S118-R06 | M1 residual GP, measurement covariance 및 예측분산 | GPML 회귀/커널, 웨이퍼 기판 적용 | https://gaussianprocess.org/gpml/chapters/RW2.pdf ; https://gaussianprocess.org/gpml/chapters/RW4.pdf ; https://doi.org/10.1080/0740817X.2011.557030 |
| S118-R07 | 공간 계수는 dense calibration에서 독립 적합, synthetic 파라미터와 구분 | 실측 기판 사례와 RBF/Zernike 합성실험의 차이 | https://doi.org/10.1080/0740817X.2011.557030 ; https://doi.org/10.1109/TASE.2017.2786213 |
| S118-R08 | 국부 결함 가시성 시험과 dynamic site coverage 별도 운영 | 지속 국부 이상 실험; 본 보고서 §3.3 식별 불가 유도 | https://pureadmin.qub.ac.uk/ws/portalfiles/portal/139139177/FINAL_ACCEPTED_VERSION.PDF |
| S118-R09 | NIST 2025 HfO₂/Si를 우선 확보해 calibration/held-out 분리 | 공개 정부 reference set 및 별도 XRR; 점별 uncertainty 검증은 미완료 | https://doi.org/10.18434/mds2-3930 ; https://data.nist.gov/od/id/mds2-3930 ; https://catalog.data.gov/dataset/nanometer-scale-planar-reference-materials-project-data-year-2025-set-00-10nm-hafnia-on-si |
| S118-R10 | hBN 원자료를 외부 공간 패턴 시험으로 사용 | peer-reviewed 박막 mapping과 저자 raw file; 공정 전용 금지 | https://doi.org/10.1021/acsami.8b08609 ; https://zenodo.org/records/1312844 |
| S118-R11 | 공개 정규화 데이터나 보간 맵을 dense physical truth로 오인하지 않음 | OpenMV 원본의 중심화·스케일링, 산업 데이터의 정규화 | https://www.openmv.net/info/silicon-wafer-thickness ; https://doi.org/10.1109/TASE.2017.2786213 |
| S118-R12 | 동일 wafer/동일 mask에서 RMSE, bias, 극값, 결함 recall, interval coverage를 별도 평가 | 문헌 cross-validation 및 GP predictive distribution; 구체 지표는 본 보고서 사전 계약 | https://personal.utdallas.edu/~yiorgos.makris/papers/itc12b.pdf ; https://doi.org/10.1080/0740817X.2011.557030 ; https://gaussianprocess.org/gpml/chapters/RW2.pdf |
| S118-R13 | 허용오차 및 false-negative 예산을 결과 열람 전에 동결하고 불확도 미확보 시 보류 | JCGM conformity assessment 및 계측 불확도 | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM100-2008E |
| S118-R14 | 계측 시간을 독립 상태로 기록하고 추가 검사 비용을 포함 | 장비의 site당/계획당 처리시간, 산업 계측 비용과 공간 sampling 상충 | https://www.kla.com/wp-content/uploads/F50.pdf ; https://doi.org/10.1117/12.2657471 ; https://doi.org/10.1109/TASE.2017.2786213 |
