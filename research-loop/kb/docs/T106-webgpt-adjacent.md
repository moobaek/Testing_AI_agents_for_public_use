---
id: T106-webgpt-adjacent
question_id: T106
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 도막 두께 측정의 바탕재·곡률 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_THICKNESS 행의 공정 모델·실측 연결 한계
---
# T106 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T106 연구 보고서 — 건조 도막 두께(DFT): 이웃 산업의 계측, 선택적 검증, 상태추정 및 검사·정비 경제성

조사일: 2026-11-29. 조사 범위: 2021–2026년에 발표된 연구와 지침을 중심으로, 환경 센서망, 항공·열용사, 광학 계측, 의료통계, 기계학습 및 생산운영 연구에서 전이 가능한 방법을 찾았다. 일반 웹 검색 및 원문 열람 방식이며 Deep Research는 사용하지 않았다.

선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T106/webgpt.md (master, blob SHA 0acba20b3446976c7bcfe7a1970d13e2ea23a37c, 688줄). 선행 보고서의 ISO 2178 Annex D/G, ISO 19840 보정, NIST 표준판, 제조사 기본 사양, 2018 DAAAM 단면 자료, 2016 OCT, 2024 Careri 연구, 2023 Hudomalj 연구 및 기본 계층 관측 모델을 재조사하는 대신, 신규 출처 및 추가 모듈에 집중한다. 기존 관측식과 충돌하는 새로운 보편 보정계수는 제시하지 않는다.

## 0. 핵심 결론 — 측정값을 개선하는 정책과 제품을 개선하는 정책을 따로 최적화하라

**채택 권고: 기존 DFT 관측식 위에 (1) 공간적 측정량의 일치, (2) 참조물에 의해 고정되는 계측기 상태 추정, (3) 확률이 기록된 2단계 파괴검사, (4) 부분 관측 아래의 검사·정비 정책 및 (5) 사전 동결된 독립 결과에 대한 개입 평가를 추가한다.** 이는 선행 보고서의 기재별 편향표와 반복성 모델을 대체하지 않고 검증 가능하게 만드는 확장이다.

| 이웃 분야 | 이번에 얻은 실질적 변화 | 전이 불가 또는 미확립 |
|---|---|---|
| 환경 센서망 | 참조 센서와의 동시 관측, 보정 이력 및 불확도 상태 유지 | 대기 센서 드리프트 수치를 도막 게이지에 복사 |
| 열용사·항공 | 동일 면적/위치 기준의 현미경 비교, 센서 풋프린트·모서리·재질 별도 관리 | 금속·세라믹 코팅의 감도 또는 주파수를 유기 도막 게이지에 복사 |
| 의료통계 | 저비용 전수 관측 후 비싼 독립 참조를 확률 표본으로 확보 | 진단 또는 파괴검사가 완전한 참값이라는 가정 |
| 제어·OR | 실제 열화와 관측 열화를 분리한 믿음 상태, 유한 기간 공동 정책 | 완전한 검사, 즉시 완전 복구, 무한 기간 정상상태의 무조건 전이 |
| ML | 홀드아웃에서 예측구간과 오판 위험 검증, 조건부 보장 범위 명시 | 교환가능성이 깨진 새 기재·새 프로브에 대한 무분포 보장 |
| 인과추론·경제 | 동시점 대조, 개입의 표적과 비용 귀속, 독립 품질과 용량의 별도 판정 | 정비 후 게이지 합격률 상승을 실제 개선으로 해석 |

근거: Smith et al. 2023 https://doi.org/10.1093/jrsssc/qlad075 ; Hudomalj et al. 2024 https://doi.org/10.1007/s11666-023-01656-5 ; Amorim et al. 2021 https://doi.org/10.1111/rssa.12689 ; Lv et al. 2025 https://doi.org/10.1016/j.ress.2024.110490 ; Gibbs et al. 2025 https://doi.org/10.1093/jrsssb/qkaf008 ; Hernán et al. 2022 https://doi.org/10.1001/jama.2022.21383 .

근거 표기: [확립] 표준·수학적 정의·전제 아래 성립하는 결과. [통상 실무] 기관의 권장 절차. [조건부 실증] 특정 장비나 연구에서 확인된 결과. [연구 동향] 해당 논문의 모델 또는 제안; 모든 현장의 우월성을 뜻하지 않는다. [전이 제안] TAKT용 설계로 이 보고서가 선택한 것. [미확립/논쟁] 적용 전제가 충족되지 않거나 방법 간 우열이 상황에 의존하는 부분. not found는 이번 검색에서 확인되지 않은 자료를 뜻하며 부존재 증명이 아니다.

가정: 금속 기재 위 건조 유기 도막의 총 두께를 주 대상으로 하고, 프로브 방식별 보정과 기재 조건부 잔차는 선행 보고서에 따른다. 광학·THz·열용사 자료는 독립 비교의 설계 근거이지 동일 DFT 계측기의 데이터가 아니다. 부품과 표면 영역의 고유 ID, 실제 시간과 검사·정비 기록을 연결할 수 있다고 가정한다. 실제 적용 장비, 도료, 사양, 공정 틱 길이, 실측 유지보수 지속시간 및 생산라인 원자료: not found. 이 보고서의 가상 시험 수치는 모두 명시하며 산업 요구사항이 아니다.

## 1. (a) 공정 경계: 이웃 산업은 무엇을 실제로 비교하는가

### 1.1 계측기의 공간적 지지 영역(support)과 측정량의 차이

[조건부 실증] Uroš Hudomalj, Ehsan Fallahi Sichani, Lukas Weiss, Majid Nabavi, Konrad Wegener, 2024, Journal of Thermal Spray Technology 33, 806–818 (온라인 2023-09-21), 3D 카메라와 뒷면 접촉 변위계로 열용사 전후의 형상을 비교했다. 독립 단면은 선을 관측하고 현장 센서는 면을 관측하므로 연구자들은 총 두께의 **평균**으로 비교 범위를 제한했다. 표면 거칠기와 전후 위치 정렬 불확실성 때문에 개별 위치 불확도가 영역 평균 불확도보다 클 수 있다(Figs. 3, 6–9). https://link.springer.com/article/10.1007/s11666-023-01656-5

[조건부 실증] Helge Ketelsen, Rüdiger Mästle, Lars Liebermeister, Robert Kohlhaas, Björn Globisch, 2022, Applied Sciences 12(8), 3744. 자동차 다층 도장에 THz 분광 타원법과 반사법을 적용한 연구에서 조사 영역과 위치가 서로 달랐다. 금속 기재의 타원법 조사 영역은 50×16 mm², 반사법은 직경 약 1 mm의 점이다. 저자들은 두 방식 결과 차이의 원인 후보로 조사 영역과 위치 차이, 거칠기를 들었다. 단일 층과 총 두께, 광학적 역산값과 실제 기하학적 길이를 구분해야 한다. https://doi.org/10.3390/app12083744 ; 원문 https://api-depositonce.tu-berlin.de/server/api/core/bitstreams/7af72d7b-fde0-4b95-9081-dad412a8037c/content

[전이 제안] 실제 두께장을 H_i(s) [µm]로 두고, 검사 방식 p와 독립 참조법 r의 공간 지지 영역을 K_p, K_r로 표현한다.

$$
h_{ip}(s)=\int_{\mathcal S_i} K_p(s,v)H_i(v)\,dA(v),\qquad
\int_{\mathcal S_i}K_p(s,v)dA(v)=1.
$$

$$
z_{ir}(s)=\int_{\mathcal S_i}K_r(s,v)H_i(v)dA(v)+b_r+\nu_r.
$$

i는 부품, s와 v는 표면 위치 [mm 좌표], S_i는 표면 영역, dA는 mm², K는 mm⁻², h와 z는 µm, b_r는 참조법의 잔류 편향 [µm], ν_r는 참조법 오차 [µm]. 단면의 선 적분으로 모델링할 경우 정규화된 선 가중함수의 단위는 mm⁻¹이며 동일 영역에 대한 여러 단면으로 근사한다. 실제 전자기 프로브의 반응은 비선형일 수 있으므로 K는 검증된 국소 근사이며 장비의 실제 감응함수라고 단정하지 않는다.

등록 오차가 작고 H가 미분 가능하면 1차 근사로

$$
e_{\rm reg}\simeq \nabla_s H(s)^T\delta s,\qquad
u_{\rm reg}^2\simeq\nabla H^T\Sigma_s\nabla H.
$$

δs [mm]는 재등록 오차, Σ_s [mm²]는 공분산, ∇H [µm/mm], u_reg [µm]. 급격한 모서리·거친 미세 요철·센서 비선형 응답에서는 이 선형식의 적용 범위가 끝난다. 국소 기울기 및 실제 접촉 풋프린트의 DFT 장비별 공개 수치: not found. 이 식은 Hudomalj의 공간 오등록 문제를 위한 축약 제안이지 원문의 정확한 식이 아니다. https://doi.org/10.1007/s11666-023-01656-5

### 1.2 재료/형상/기법을 분리하는 관측 설계

| 관측 입력 | 실측 및 기록 방법 — 전이 제안 | 추가 근거 URL |
|---|---|---|
| 기재 | 합금·열처리·lot, 무도장 동일 lot 쿠폰, 두께 [mm], 가능하면 자기·전기 특성; 항공 코팅 연구처럼 기재 조직 차이를 별도 층으로 관리 | https://doi.org/10.1007/s10921-025-01211-y |
| 곡률·모서리 | CAD 좌표와 실측 형상 대조, 두 주곡률 [mm⁻¹], 부호와 센서 방향, edge 거리 [mm], 센서 footprint/부품 폭 비율; 평면과 곡면 별도 검사 | https://doi.org/10.1007/s10921-025-01211-y ; https://doi.org/10.1108/COMPEL-10-2024-0415 |
| 조도 | 도장 전후의 동일 좌표 프로필 또는 3D 높이장, Ra/Rz/Rq [µm] 및 필터, 상관길이와 위치 불확도; 고정 측정량에서 비교 | https://doi.org/10.1007/s11666-023-01656-5 ; https://doi.org/10.3390/app12083744 |
| 포일 | nominal, 실제 표시/인증값, 균일도, 인증서, 기준물 ID, 반복·위치·보정상태; 무도장 동일 기재에서 포일을 밀착시켜 범위 양단·중간점 확인 | https://insize.com/coatingthicknessgauges_EU/9503.html ; https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf |
| 프로브 기법 | 접촉력 또는 지그, 법선 편차 [rad], 재접촉, 방향, 온도 [°C], 장비 ID; 유효한 센서 지지영역의 확인 | https://doi.org/10.1007/s10921-025-01211-y ; https://doi.org/10.1007/s11666-023-01656-5 |
| 독립 단면 | 절단 전 위치 표시, 측정면과 절단 방향, 배율·스케일, 선/면 비교 정의, 단면 양쪽 반복 및 원본 이미지 | https://doi.org/10.1007/s11666-023-01656-5 |

[확립] 2024년 ISO 3882 제4판은 금속 및 기타 무기 코팅에 대한 파괴/비파괴 두께 방법을 비교한다. 공식 적용 범위에서 보듯 유기 DFT 전체의 대체 규격으로 사용할 수 없다. 2024년 개정은 위상감응 와전류법을 포함하고 불확도 검토 등을 갱신했다. https://www.iso.org/standard/81825.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A3882%3Aed-4%3Av1%3Aen (후자는 검색 결과의 공개 미리보기 내용; 재열람 제한). 기본 DFT 표준은 기존 보고서 참조: ISO 2178 https://committee.iso.org/standard/63004.html?browse=ics ; ISO 2360 https://www.iso.org/standard/69943.html ; ASTM D7091 https://store.astm.org/d7091-22.html . 위 규격의 적용 범위를 넘나드는 통합 감도계수는 not found.

## 2. (b) 환경 센서와 상태 추정: 체계오차를 제품 상태와 구별하는 방법

### 2.1 2023–2024년 센서망 연구에서 얻는 설계

[연구 동향] Michael Thomas Smith, Magnus Ross, Joel Ssematimba, Mauricio A. Álvarez, Engineer Bainomugisha, Richard Wilkinson, 2023, JRSS Series C 72(5), 1187–1209. 대기오염 센서망에서 고정·이동 센서의 동시 관측 이력을 통해 시간에 따른 교정 불확도를 추정하는 변분 베이지안 모델을 제안했다. 합성 및 실제 대기 자료를 비교했다. 전이할 것은 기준과의 연결 이력 및 드리프트 불확도이다. https://academic.oup.com/jrsssc/article/72/5/1187/7250331

[조건부 실증] Sebastian Diez et al., 2024, Atmospheric Measurement Techniques 17, 3809–3827, QUANT 연구: 영국 도시 환경에서 3년에 걸쳐 43개 장치의 기체 센서 119개와 입자 센서 118개를 비교했다. 보정 효과 및 장소 이동 후 성능을 비교할 수 있는 공개 자료와 분석 코드가 있다. Fig. 4의 예에서 보정으로 편향이 감소하는 경향이 있으나 모든 장비에서 동일하지 않다. https://amt.copernicus.org/articles/17/3809/2024/ ; https://catalogue.ceda.ac.uk/uuid/ae1df3ef736f4248927984b7aa079d2e ; https://github.com/wacl-york/quant-air-pollution-measurement-errors

### 2.2 상태공간 축약 모형

[전이 제안] 선행 보고서의 편향표 B_p(x,h)는 유지하고, 시간 가변 상태를 두 개(영점, 감도)로 제한한다. 공정이 만든 실제 H와 별도로 장비의 상태 벡터 θ_k=(b_k,g_k)^T를 갖는다. 상태 k는 틱이지만 교정/확인/조정은 실제 사건 시각에 처리한다.

$$
\theta_{k+1}=F(\Delta t)\theta_k+d(a_k,\Delta t)+w_k,\quad
E[w_k]=0,\quad {\rm Cov}(w_k)=Q_k.
$$

$$
y_{ijrk}=h_{ip}(s_j)+[1,\ h_{ip}(s_j)]\theta_k
+B_p(x_{ij},h_{ip})+a_o+\epsilon_{ijrk}.
$$

$$
r_{mk}=y_{mk}^{\rm foil}-f_m-B_p(x_m,f_m)
=[1,f_m]\theta_k+\epsilon_{mk}^{\rm ref}.
$$

b [µm], g [무차원], h,y,f,r,B,a_o,ε [µm], Δt [s], F는 단위 일관성을 갖는 상태 전이행렬, d는 시간 또는 조치에 따른 예상 변화, w는 상태 전이 오차, Q의 대각 단위는 각각 µm²와 무차원²이며 비대각은 µm이다. f_m는 m번째 인증 포일/기준의 값; 포일 자체의 불확도와 장비 반복성을 ε_ref 공분산에 포함하고 공유 기준 불확도는 동일 사건 또는 동일 인증서 그룹 간 상관으로 보존한다. 상태가 느리게 변할 때 F=I 및 일정 시간당 확산 Q_k=Q_rate Δt를 후보로 쓸 수 있으나 현장 교정 이력으로 적합성을 판단한다. 양의 g, b를 강제하지 않는다. 표시 반올림은 기존 모델을 따르고 아래 선형 갱신은 반올림이 작을 때의 근사이다.

선형-가우스 근사가 검증된 경우 예측/갱신:

$$
\hat\theta^-_k=F\hat\theta_{k-1}+d,\quad P^-_k=FP_{k-1}F^T+Q_k,
$$

$$
G_k=P^-_k M_k^T(M_kP^-_k M_k^T+R_k)^{-1},
$$

$$
\hat\theta_k=\hat\theta^-_k+G_k(r_k-M_k\hat\theta^-_k),\quad
P_k=(I-G_kM_k)P^-_k(I-G_kM_k)^T+G_kR_kG_k^T.
$$

M_k의 행은 [1,f_m], r_k는 잔차 벡터 [µm], R_k는 참조 관측 공분산 [µm²], P_k는 θ 추정 오차 공분산, G는 갱신 이득. 수치적으로 안정적인 공분산 갱신을 채택한다. 실제 생산 두께가 알려지지 않은 생산 y만으로 θ를 직접 업데이트하면 제품의 실제 변화까지 드리프트로 흡수할 수 있다. 동일한 참조물로부터 추가 증거가 없는 일반 생산 관측은 우선 H 추정에 사용하고 θ 갱신에는 쓰지 않는 보수적 기본값을 권고한다.

근거 구조: Smith et al. 2023 https://doi.org/10.1093/jrsssc/qlad075 ; JCGM GUM-6:2020, §10.6 (시간 의존 효과) https://www.bipm.org/documents/20126/2071204/JCGM_GUM_6_2020.pdf ; ILAC-G24/OIML D10:2022 https://www.oiml.org/en/files/pdf_d/d010-e22.pdf . 위 칼만형 식은 이 보고서의 저차원 선형-가우스 설계이며 Smith 논문의 변분 알고리즘 그대로가 아니다.

### 2.3 구조적으로 식별할 수 없는 경우를 먼저 검출

[확립: 아래는 관측식에서 도출한 대수 결과] y=H+b이면 H'=H+c, b'=b-c도 같은 y를 만든다. 따라서 알려진 기준값 없이 생산 표시만으로 공정 평균과 장비 영점을 구별할 수 없다. 동일 상태의 한 가지 두께 f에서 반복하면 M의 행이 같으므로 영점과 감도 두 변수를 함께 식별할 수 없다. 독립 오차 분산 σ²로 가정한 n개 기준 판독의 정보행렬의 행렬식은

$$
\det(M^TM)=n\sum_{m=1}^{n}f_m^2-(\sum_{m=1}^{n}f_m)^2
=n\sum_{m=1}^{n}(f_m-\bar f)^2.
$$

f, f̄ [µm], n은 판독 개수, 행렬식은 µm². 서로 다른 f가 없으면 0이다. 반복 횟수만 늘리는 대신 충분히 떨어진 인증 두께와 조건을 실험한다. 실제 조건별 B의 계수까지 추정한다면 단위 정규화한 설계행렬의 rank, 특이값과 계수 신뢰구간을 기록한다. 영점과 기재효과를 구별하려면 기준 조건을 고정하거나 기재별 paired coupon 관측을 추가해야 한다. 일반적 측정모형 참조: https://doi.org/10.59161/JCGMGUM-6-2020 ; https://doi.org/10.1093/jrsssc/qlad075 .

[전이 제안] 동일 위치 반복과 근접 위치 재측정을 분리한다. 독립 단기 오차 분산 σ_e² 및 동일한 b,g,B라면 짝 차이 분산의 절반으로 반복 오차를 추정한다.

$$
\hat\sigma_e^2={1\over 2(n-1)}\sum_{l=1}^{n}(d_l-\bar d)^2,\quad d_l=y_{l1}-y_{l2}.
$$

n은 독립 반복쌍 수, d_l [µm]. 다른 위치를 섞으면 공간적 변동이 포함된다. 공간 정상성 및 독립 측정오차 가정 아래 거리 d [mm]의 반분산은 γ_y(d)=γ_H(d)+σ_e² (d>0, 서로 다른 독립 판독). γ_H(d)=E[(H(s+d)-H(s))²]/2 [µm²]. 공간 변동과 단기 오차를 분리하는 현장용 진단으로 권고하되, 실제 풋프린트 겹침이나 공통 드리프트가 있다면 그 공분산을 포함해야 한다. 근거인 공간적 측정량 및 동시 관측의 문제: https://doi.org/10.1007/s11666-023-01656-5 ; https://doi.org/10.1093/jrsssc/qlad075 . 본 DFT에 적용할 공간 상관 길이, Q_rate, 조정 잔차 분포, 일별 드리프트 표준편차: not found.

## 3. (c) 다른 산업의 정량 범위, 최근 기준 및 운전 한계

아래 숫자는 문헌별 조건을 명시한 관측 또는 사양으로, 유기 도막 범용 회귀계수 또는 시뮬레이터 기본값이 아니다.

| 자료(저자/연도/장소) | 확인된 범위·조건 | 의미 및 적용 한계 | URL |
|---|---|---|---|
| Hudomalj et al. 2024, J Thermal Spray Technol | 3D 카메라 XY 약 7 µm, 수직 반복성 0.2 µm, 시야 12×16 mm 초과; 실험상 현장 평균 두께 불확도 약 6 µm, 단면 참조 약 12 µm | 장비 반복성 사양과 전체 방법 불확도는 다름. 면/선 차이 및 등록 영향. 도료에 수치 전이 금지 | https://doi.org/10.1007/s11666-023-01656-5 |
| Ketelsen et al. 2022, Applied Sciences | 자동차 금속 기재 E-coat/Base/Clear의 Rq 약 0.4/0.5/0.1 µm; PP 기재 Primer/Base/Clear 약 0.8/1.0/0.1 µm; THz 특성화 0.1–6 THz | 특정 시험 시편의 RMS 조도이지 거친 강재의 Rz나 기재 편향 감도가 아님 | https://doi.org/10.3390/app12083744 |
| Grzegorz Tytko, Małgorzata Adamczyk-Habrajska, Yong Li, Shi Pengpeng, Mateusz Kopec, 2025, Journal of Nondestructive Evaluation 44:65 | MAR-M247 니켈 초합금 위 CVD aluminide 코팅 20/40 µm, 증착 두께 정확도 ±3 µm로 보고; 11.5–12.5 MHz, 임피던스 분석기 명시 정확도 ±0.08% | 기재 결정립 조직도 응답에 영향. 11 mm 센서는 구분 감도가 부족했고 폭 15 mm 시험 구간에서 응답이 불충분해 센서 재설계. 임피던스 정확도는 두께 오차가 아님 | https://link.springer.com/article/10.1007/s10921-025-01211-y |
| Martin Koll et al. 2025, COMPEL 44(3), 355–371 | 도전성 반자성 박막과 강재에서 재료 특성·센서 위치 변화 및 해석 모델/FE 비교 연구 | 도전성 코팅의 역문제. 수치 계수와 유효 범위의 전문 확인 not found(403), 초록 범위만 이용 | https://doi.org/10.1108/COMPEL-10-2024-0415 |
| INSIZE 9503 공개 제품 자료, 날짜 미표기 | 50 µm 이하 균일도 ±0.3 µm; 50 µm 초과 ±0.6% | 균일도와 주문 두께 대비 공급품 표기 편차를 분리. 확장 교정불확도로 간주 금지 | https://insize.com/coatingthicknessgauges_EU/9503.html ; https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf |

[확립/최근 기준] BIPM 공식 목록은 JCGM GUM-1:2023(입문), JCGM 100:2008/Amd.1:2026(측정모형 비선형성), JCGM GUM-5:2026(예제)을 명시한다. 단순 선형 오차 합성의 적용조건을 명시하는 계측 라이브러리가 필요하다. 여기서는 2026 문서의 공식 발행 사실 및 제목을 확인했으며, 새 예제의 세부 수치나 DFT 계수는 확인하지 않았다. https://www.bipm.org/en/web/guest/publications/guides ; https://doi.org/10.59161/JCGMGUM-1-2023 ; https://doi.org/10.59161/PPDI3267 ; https://doi.org/10.59161/YNLY8209

[통상 실무] ILAC-G24:2022 / OIML D10:2022 §5–6은 재교정 간격의 선택과 검토에 대해 달력시간 단계 조정, 관리도, 사용시간, 사용 중 확인, 기타 통계 방법을 구분한다. §6.5는 빠른 중간 확인이 가능한 경우의 절차와 한계(확인되지 않은 항목의 실패 및 확인 장치 자체의 드리프트)를 명시한다. 고정 주기만을 시뮬레이션할 필요는 없지만 장비별 위험 평가가 필요하다. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf

### 3.1 운전 가능 영역(envelope) 판정

[전이 제안] 개별 probe_id별로 다음을 직렬화: material class, m range, curvature sign/range, edge range, roughness method/range, temperature range, h range, fixture/technique, calibration version, reference uncertainty, sample support. 훈련에서 본 변수별 최솟값/최댓값의 직사각형 내부라고 해서 해당 조합이 검증된 것은 아니다. 반드시 조합의 실험 근거, 지원되는 구간 및 최대 잔차를 확인한다.

- 구조상 잘못된 측정량(다층 합과 개별 층, 면과 선), 미확인 재질/곡률/모서리, 근접 도전층, 심한 등록 오차: out_of_envelope.
- 범위 안인데 센서 오차가 임계에 가까운 경우: confirm/reference/maintenance 후보를 제시.
- 관측 모델을 갱신하더라도 계측기의 실제 오차가 감소하지 않았으면 물리적 repair 성공으로 기록하지 않는다.
- 기준 포일 상태 미확인, 기준과의 연결이 끊긴 센서, 참조 불확도가 목표보다 큼: 검증 보류.

근거: https://doi.org/10.1007/s10921-025-01211-y ; https://doi.org/10.1007/s11666-023-01656-5 ; https://www.iso.org/standard/81825.html ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf .

보편적인 β_curvature [µm·mm], β_roughness [µm/µm], β_substrate [µm/mm], lift-off·각도 계수와 드리프트 속도, 기재별 반복성 분산의 검증된 공통 범위: not found. 숫자 없이 library parameter=unidentified로 등록하고 현장 실험 전 자동 외삽 금지.

## 4. (d) 기존 보고서에 없던 공개 참조 자료와 데이터 재사용 등급

### 4.1 포일의 공개 실물 예: 주문값, 표기값 및 인증 불확도 구별

INSIZE 9503 공개 카탈로그, 1페이지 표 및 오른쪽 실물 예시(페이지 스크린샷으로 직접 확인): 주문 두께 495 µm 모델 FL6의 사진에는 222310007, 508.8 µm ±0.6%가 표시된다. 공급 편차는 표에서 ±3%로, 균일도는 ±0.6%로 제시된다. https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf ; 제조사 제품 표 https://insize.com/coatingthicknessgauges_EU/9503.html .

| 항목 | 값/계산 | 의미 |
|---|---:|---|
| FL6 주문 두께 | 495 µm | 카탈로그 명목 |
| 사진의 표시값 | 508.8 µm | 실제 공급품 예의 표기값 |
| 표시−주문 | +13.8 µm | 위 두 값의 차; 약 +2.79% (분모 495 µm) |
| 균일도 사양의 환산 | 508.8×0.006=3.0528 µm | ±0.6%의 단순 절대 환산; 교정 표준불확도나 확장불확도는 아님 |

출처: https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf . 사진의 숫자를 인증값 자체로 단정하지 않는다. 시리얼별 검사성적서를 제품과 함께 공급한다는 설명은 있으나, 해당 번호의 실제 성적서, 인증 기관, 참조 표준, u 또는 U와 k, 측정 조건 및 원시 위치별 두께표의 공개 사본: not found. **따라서 이 사진은 참조물 스키마의 단위·명목/표기 구분 테스트에는 사용할 수 있지만, 물리 검증의 교정 참값으로 등록할 수 없다.** 제조사 표 날짜도 not found.

### 4.2 열용사의 독립 절단 단면: 신규 공개 논문, 2024년

Hudomalj et al., 2024, 위 Journal of Thermal Spray Technology 논문의 Fig. 3(단면 위치·이미지), Table 1(공정 설정), Table 2(모형 입력 범위), Fig. 6(10쌍 총 두께 비교와 95% 구간), Figs. 7–9(공간 분포·오등록), Fig. 5 등은 공개 본문에 있다. https://link.springer.com/article/10.1007/s11666-023-01656-5 .

- 실험 층수 6/10/14/18/22, 각각 2회, 총 10회. 도포 전후 각각 5회 측정, 공정 중에는 2층마다 잠시 멈춰 약 3초 측정, 마지막 측정 전 약 2분 냉각(약 20°C).
- 독립 참조는 상단에서 30 mm 떨어진 절단 위치, 절단 양쪽 각 3이미지, 이미지당 10점, 50배 광학현미경. 즉 시편당 60개 두께 관측의 평균을 구성한다.
- Fig. 6: 10개 중 9개는 두 방식 간 통계적 유의차가 없다고 보고하나, 동시에 현장값 10개 중 9개가 참조값보다 낮았다. 논문은 약 6 µm 대 약 12 µm라는 불확도 차이를 지적하고 더 정확한 참조가 필요하다고 논한다. 이 보고값을 1σ로 임의 해석하지 않는다.

근거 URL: https://doi.org/10.1007/s11666-023-01656-5 (Methods, Results and Discussion). Fig. 6의 각 x/y/errorbar 정확한 디지털 원시값, 시편별 60개 원시 단면 길이와 원본 기기 파일의 공개 다운로드: not found. 해당 그림의 좌표를 임의 숫자로 재구성하지 않았다.

[전이 제안] 단면이 자동으로 완벽한 참값이라는 가정을 거부한다. 평균 두께의 일치 여부를 다음 식으로 기록할 수 있다.

$$
\zeta={\bar h-\bar z\over\sqrt{u_h^2+u_z^2-2{\rm Cov}(\bar h,\bar z)}}.
$$

h̄,z̄ [µm]는 동일 측정량의 두 방법 평균, u_h,u_z [µm]는 각각 표준불확도(확장불확도 U로부터 전환 시 확인된 k 사용), ζ는 무차원. 분모 0이면 계산 불가. 논문의 Eq. (1)은 독립인 경우의 형태이다. ζ가 작다는 것은 불확도 내 일치 가능성이지 목표 제품 정확도 달성이나 편향 부재의 증명이 아니다. 예컨대 큰 u_z는 ζ를 낮출 수 있다. 모델 검증은 절대 오차 허용치도 별도 검사한다. https://doi.org/10.1007/s11666-023-01656-5 ; https://doi.org/10.59161/JCGMGUM-6-2020 .

### 4.3 광학 자동차 도막 자료: 서로 다른 재료 및 지지 영역

Ketelsen et al. 2022, Applied Sciences 12:3744, Table 1(p.8) 금속 기재 및 Table 2(p.13) PP 기재의 clear coat 비교 일부를 아래에 재기록한다. 단위 µm. 논문의 THz 불확도는 동일 위치 반복 변동에 기반한 추정이며, 전체 추적성 불확도 및 각 ±의 포괄인자는 별도로 확인해야 한다.

| 기재·층 | THz 타원법 | THz 반사법 | 공초점 현미경 | 타원법−공초점 |
|---|---:|---:|---:|---:|
| 금속 clear | 39.5±0.2 | 39.6±0.1 | 40.0±0.9 | −0.5 |
| PP clear | 32.2±0.2 | 31.3±0.1 | 32±1.6 | +0.2 |

출처: https://doi.org/10.3390/app12083744 ; 대학 공개 전문 https://api-depositonce.tu-berlin.de/server/api/core/bitstreams/7af72d7b-fde0-4b95-9081-dad412a8037c/content ; https://depositonce.tu-berlin.de/items/b48700f0-8969-452b-9657-7e7a72b9ec29 . Fig. 6은 금속 다층 반사 신호와 적합 곡선, Figs. 11–12는 PP 신호 비교이다. 금속/PP의 다른 층에 대해서는 Table 1/2의 공초점 칸이 비어 있다. 본문에서 microsection과의 일치도 언급하지만 위치 대응된 독립 단면 수치 전체, 원시 파형 파일 및 전체 불확도 예산: not found. 공초점 값이 파괴 단면의 모든 층 참값이라는 식으로 바꾸지 않는다.

[전이 제안] 타원법과 반사법의 값은 재료 굴절률과 조사영역에 종속되는 별도 관측법이다. 이상적인 단일 층 정입사에서 왕복 시간차 Δt와 층두께 h 사이 h=cΔt/(2n)을 생각할 수 있다(c [m/s], Δt [s], n 무차원, h [m]). 실제 다층·분산·이방성에는 전자기 광학 모델이 필요하다. 유기층 개별 두께를 관측하는 독립 방식의 가능성을 보여주지만 자기식 총두께 모델의 성능을 직접 검증하지는 못한다. 근거: https://doi.org/10.3390/app12083744 .

### 4.4 공개 데이터 라이브러리 — 참조 등급

| 등급/자료 | 원자료 위치 | 사용할 수 있는 검증 | 금지 |
|---|---|---|---|
| 표기값 예시: INSIZE | 1쪽 사진과 표, https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf | nominal/marked/unit/기준 ID 및 오차 계산 스키마 | 인증된 참값으로 간주 |
| 조건부 단면 비교: Hudomalj 2024 | Fig. 3, Fig. 6, Table 1–2, https://link.springer.com/article/10.1007/s11666-023-01656-5 | 측정량 일치, 단면 vs 면 비교, 불확도 및 위치 등록 절차 | 기존 DFT 게이지의 보편적 오차계수 또는 10개 좌표의 임의 생성 |
| 공개 정량 광학표: Ketelsen 2022 | Table 1/2, https://doi.org/10.3390/app12083744 | 비교 테이블, 기재군별 보고 및 산술 회귀 | 전체 단면 참값이나 자기식 검증이라고 표시 |
| 실제 장기간 참조 센서망: QUANT | CEDA 원자료 https://catalogue.ceda.ac.uk/uuid/ae1df3ef736f4248927984b7aa079d2e ; 논문 Data availability https://amt.copernicus.org/articles/17/3809/2024/ ; 분석 코드 https://github.com/wacl-york/quant-air-pollution-measurement-errors | drift/calibration/replay 검증 도구의 이종 센서 테스트 | ppb 또는 µg/m³ 오차를 µm로 변환해 DFT 검증 |
| 목표 자료: 인증 포일+생산품 위치 일치 원시 게이지 반복+독립 절단 두께+개입 전후 로그 | not found | 확보 후에만 production DFT external validation | 합성 자료로 대체하여 validated 표기 |

QUANT 데이터 링크 및 코드의 존재는 원문에서 확인했지만 실제 파일을 다운로드·분석하지 않았다.

## 5. 의료통계: 표본 선택 편향을 해결하는 2단계 독립 참조 검사

### 5.1 불량 의심품만 절단하면 생기는 문제

[연구 동향] Gustavo Amorim, Ran Tao, Sarah Lotspeich, Pamela A. Shaw, Thomas Lumley, Bryan E. Shepherd, 2021, JRSS Series A 184(4), 1368–1389. 모든 사례에 오류가 있는 저비용 관측이 있고 일부에서 정밀 검증을 수행하는 두 단계 설계를 다룬다. 확률 표본을 사용하며 효율적인 설계는 목표 추정량 및 추정법에 따라 다르다는 결과를 제시했다. https://academic.oup.com/jrsssa/article/184/4/1368/7068831 ; https://doi.org/10.1111/rssa.12689 .

[전이 제안] 1단계는 전체 검증 모집단의 저비용 측정·형상·보정 이력이고, 2단계는 독립 단면이다. 불량 경계 근처, 새 기재, 큰 불확도, 정비 전후를 과표집하더라도 정상으로 보이는 부품과 비검사 부품의 독립 참조 확률을 0으로 만들지 않는다. 목표가 실제 생산 전체라면 모집단 frame을 생산 완료 부품으로 두고 1단계 미검사도 포함한다.

검증 포함지표 V_i∈{0,1}, 포함확률 π_i=P(V_i=1|X_i)∈(0,1], G_i=독립 기준 판정, D_i=게이지 정책 판정. X_i는 참조 전 알 수 있는 층화 변수. 예컨대 모집단 크기 N을 알 때 참 합격률의 Horvitz–Thompson 형태 추정:

$$
\widehat p_G={1\over N}\sum_{i:V_i=1}{1\{G_i=pass\}\over\pi_i}.
$$

검사 정책의 미검사 처리 규칙까지 동결한 모집단에서의 잘못된 출하 비율은

$$
\widehat p_{\rm escape}={1\over N}\sum_{i:V_i=1}{1\{D_i=release,\ G_i=fail\}\over\pi_i}.
$$

불량품 조건부 false acceptance rate의 비율 추정량:

$$
\widehat{\rm FAR}={\sum_{V_i=1}1\{D_i=release,G_i=fail\}/\pi_i\over
\sum_{V_i=1}1\{G_i=fail\}/\pi_i}.
$$

모두 무차원, N은 사전 정의된 생산품 수, 분모가 0이면 undefined. 마지막 비율은 일반적으로 유한 표본에서 정확히 불편하지 않다. 독립 참조 판정의 불확정 상태는 별도 결과로 보고하고 확정 사례만의 FAR과 전체 위험 상·하한을 병기한다. 확률 표본이고 판정 자체가 완전하다는 전제에서 첫 두 추정량은 설계 기댓값에서 참 합계/N을 복원한다(E[V_i/π_i]=1). 참조 실패가 결과와 관련되면 실제 선택 확률 및 결측을 추가 모형화해야 한다. 통계 설계 근거: https://doi.org/10.1111/rssa.12689 .

### 5.2 합성 수치 예시 — 검사 계획이 KPI를 바꾸는 경우

[가상 산술 단위 테스트, 실증 아님] 동일한 생산품 1000개를 사전 검사 결과로 경계/의심 100개와 일반 900개로 구분했다고 하자. 독립 절단에 전자의 50개(π=0.5), 후자의 45개(π=0.05)를 단순 무작위로 뽑고 각 표본에서 참 불량 10개와 1개를 관측했다고 가정한다.

| 계산 | 결과 |
|---|---:|
| 검증 표본 단순 불량률 | 11/95 = 11.58% |
| 모집단 가중 불량률 추정 | (10/0.5+1/0.05)/1000 = 4.0% |

4.0%는 가상 표본으로부터의 추정이지 실제 모집단의 알려진 불량률이 아니다. 두 수치 차이는 참조 표본 구성만으로도 발생할 수 있다. 이 산술 예시는 위 추정식의 소프트웨어 테스트다. 방법론 근거: https://doi.org/10.1111/rssa.12689 . 실제 공장별 표본확률/검사 비용: not found.

[전이 제안] 층 h의 모집단 크기 N_h, 추정하려는 변수의 사전 표준편차 S_h, 독립 검사 비용 c_h [원/표본]이면 비용 제한 아래 단순 층화 평균을 위한 Neyman형 할당 후보 n_h ∝ N_h S_h/√c_h. 이 식은 유한모집단 보정을 생략해 분산 합 ∑N_h²S_h²/n_h를 비용 ∑c_h n_h 아래 최소화한 설계다. 각 층 최소 확률, 최대 표본, 파괴검사 가용시간을 추가한다. 고정 표본 수가 언제나 최적이라는 뜻은 아니며 분산, 비용, 목표 추정량의 사전 자료가 필요하다. Amorim 논문은 추정방법에 따라 최적 검증 설계가 달라짐을 다룬다. https://doi.org/10.1111/rssa.12689 .

## 6. 제어 및 운영연구 — 불완전한 관측과 유한 생산 용량

### 6.1 2021–2026년 발전의 연결

| 연구 | 확인한 방법 | 우리 문제에 전이할 것 / 하지 않을 것 |
|---|---|---|
| Héctor Rivera-Gómez, Ali Gharbi, Jean-Pierre Kenné, Ruth Ortiz-Zarco, José Ramón Corona-Armenta, 2021, Journal of Manufacturing Systems 585–607, https://doi.org/10.1016/j.jmsy.2021.07.018 | 생산, 표본검사, 나이 기반 정비를 품질 제약 아래 통합 | 품질·정비·생산 동시 최적화 / 그 수치의 이식 금지 |
| Alp Akcay, 2022, European Journal of Operational Research 298(2), 510–525, https://doi.org/10.1016/j.ejor.2021.05.051 | 잠재 불량 상태 및 오경보·누락 신호를 사용한 검사 스케줄링 | 알림 뒤 확인과 계획 검사 병행 / 경보를 참 상태로 취급 금지 |
| Abdessamad Ait El Cadi, Ali Gharbi, Karem Dhouib, Abdelhakim Artiba, 2024, Journal of Manufacturing Systems 77, 848–858, https://doi.org/10.1016/j.jmsy.2024.10.020 | 두 종류 검사 오류를 포함하는 생산·정비·표본검사 정책 및 모의 실험 | 오판을 비용과 함께 최적화 / 시뮬레이션 우월성을 실공장 검증으로 읽지 않음 |
| Xiaolei Lv, Liangxing Shi, Yingdong He, Zhen He, 2025, Reliability Engineering & System Safety, 110490, https://doi.org/10.1016/j.ress.2024.110490 | 유한 생산 과업 기간의 생산·검사·정비 공동 제어 | 유한 horizon 및 종료 상태 / 무한시간 평균비용을 그대로 사용 금지 |
| Ahmad Al Hanbali, Mohamed Noomane Darghouth, Ahmed Mohammed Ali Atiah, Ahmed Mansoor Hussein Ghaithan, Awsan Mohammed, Omar Alsawafy, Mohammad A. M. Abdel-Aal, 2026, Proc. IMechE Part O: Journal of Risk and Reliability 240(4), https://doi.org/10.1177/1748006X261434623 | 이산 흡수 마르코프 연쇄, 다단계 검사 간격·품질손실 및 가용성 제약 | 열화에 따른 검사 주기 후보 / 완전 검사, 완전복구, 독립 정상 Gamma 증가 및 결정적 시간 가정은 DFT에 바로 적용하지 않음 |
| Seyedvahid Najafi, Sharareh Taghipour, 2026, Computers & Industrial Engineering 218:112109, https://doi.org/10.1016/j.cie.2026.112109 | 전후 개입 기록으로 확률적 수리효과를 학습하는 검사·불완전정비 연구 | 정비 효과의 분포 및 시행 가능성 / 실제 수리 효과는 우리 전후 기록에서 식별 |

2021/2022/2024/2025 및 Najafi 2026 행은 저널이 제공한 제목·초록·하이라이트 기준이다(전문 접근 제한, 세부 정책 수치/증명 not found). Al Hanbali 2026은 공개 전문(Assumptions and notations, Table 1–2)을 확인했다. 특히 해당 연구가 검사 완전성을 가정한다는 점은 T106에 중요한 차이다. 이는 여러 최신 방법의 경쟁적 전제를 정리한 것이며 단일 연구가 우리의 정책보다 우수함을 입증하는 자료가 아니다.

### 6.2 작은 부분관측 모형(POMDP)과 정보의 가치

[전이 제안] 상태 S_k=(q_k,d_k^P,d_k^G,B_k,W_k): q는 현재 생산품/lot의 실제 두께 상태(구간 또는 히스토그램), d^P는 공정 설비 열화, d^G는 계측기 열화·편향 상태, B는 버퍼/대기 부품 수, W는 자원 이용 가능 상태. 복잡한 실제 H장은 별도 물리 모듈에 유지한다. 정책은 S를 직접 읽지 않고 관측과 이력 I_k에 근거한 믿음 b_k(s)=P(S_k=s|I_k)만 사용한다. 평가용 숨은 참 상태를 정책 입력에 노출하지 않는다.

선택 A: 계속 생산, 게이지 반복, 포일 확인, 조정, 프로브 교체, 독립 표본 단면, 공정 장비 정비, 계획 변경. T(s'|s,a)는 한 결정 간격의 상태전이 확률, O(o|s',a)는 검사 결과의 조건부 확률이다. 별도 장비와 공정 열화의 전이행렬을 학습한다.

$$
b_{k+1}(s')={O(o_{k+1}|s',a_k)\sum_sT(s'|s,a_k)b_k(s)\over
\sum_vO(o_{k+1}|v,a_k)\sum_sT(v|s,a_k)b_k(s)}.
$$

분모는 해당 관측의 사전 확률, 0이면 모형 불일치/불가능 관측 플래그를 내고 강제로 정상 상태로 초기화하지 않는다. 독립 단면도 O가 완전한 대각행렬이라는 가정을 하지 않는다.

$$
V_k(b)=\min_{a\in\mathcal A_k(b)}\{c_k(b,a)+
\sum_oP(o|b,a)V_{k+1}(\tau(b,a,o))\},\quad V_K(b)=C_{\rm terminal}(b).
$$

비용 단위 원(또는 게임 비용 단위), K는 판의 종료 시각/틱, τ는 위 믿음 갱신 함수, A_k는 가용 자원 및 안전/품질 제약을 만족하는 행동 집합. 여러 틱 지속되는 행동은 busy-state/remaining_duration을 포함하여 중복 예약을 막거나, 종료 시점으로 전이하는 반마르코프 방식으로 처리한다. 적용 근거: https://doi.org/10.1016/j.ejor.2021.05.051 ; https://doi.org/10.1016/j.ress.2024.110490 ; https://doi.org/10.1177/1748006X261434623 ; https://doi.org/10.1016/j.cie.2026.112109 . 위 식은 해당 연구들의 구체 해를 복제한 것이 아니라 T106의 설계식이다.

[전이 제안] 단일 검사로 가능한 행동을 비교하는 정보의 가치(VOI) 계산:

$$
{\rm VOI}_{\rm gross}(b,m)=\min_a E_b[L(S,a)]-
E_{o\sim O_m}\left[\min_a E_{b|o,m}[L(S,a)]\right].
$$

L [원]은 이후 동일한 평가 기간의 손실, m은 추가 관측법이다. 정보가 실제로 결정을 바꾸지 못하면 이 정태적 이상 모형의 gross VOI는 0이다. 순편익은 gross VOI − 검사 직접비 − 추가 시간/자원 때문에 생기는 기회손실이며, 이미 L에 해당 비용이 포함됐다면 중복 차감하지 않는다. 추가 관측이 실제 상태나 행동 가능 시간을 바꾸는 경우 단순 정태 VOI가 아니라 위 동적 비용 차를 사용한다. 전체 POMDP를 즉시 구현하기보다 후보 정책의 근사 비교에 사용한다. 방법론 근거: https://doi.org/10.1016/j.ejor.2021.05.051 ; https://doi.org/10.1016/j.ress.2024.110490 .

### 6.3 정비를 즉시 완전 복구로 가정하지 않기

[전이 제안] 공정 및 게이지 정비의 각 열화 지표 D≥0를 별도로 정의한다. 개입 a 후 감소 효과를

$$
D^+=(1-\rho_a)D^-+\omega_a,\qquad 0\le \rho_a\le1
$$

로 후보 모델화한다. D^-와 D^+는 동일 단위의 개입 전후 열화(예: 게이지의 절대 편향 위험을 요약하는 무차원 health, 공정 설비의 정의된 마모량), ρ_a 무차원 복구 비율, ω_a는 잔류 열화/추가 손상 [D 단위], 최종 D≥0 제약. 이는 가능한 단순 전이이며 부호 있는 영점 b에는 절댓값을 강제하는 대신 θ의 별도 전이를 사용한다. 정비 유형에 따라 실패·부분 성공·교체 후 신규 장비 분포를 명시한다. \rho의 DFT 실측 분포, \omega의 실측 분포: not found. 일률적으로 \rho=1을 쓰지 않는다. 근거: Najafi & Taghipour 2026 https://doi.org/10.1016/j.cie.2026.112109 ; Al Hanbali et al. 2026의 완전복구 전제 비교 https://doi.org/10.1177/1748006X261434623 .

### 6.4 비용 및 용량을 실제 결과와 연결

[전이 제안] 비교기간 [0,T]에서

$$
C=\sum_{k=0}^{K-1}(C_k^{prod}+C_k^{insp}+C_k^{maint}+C_k^{delay})
+\sum_{i\in produced} L(H_i,D_i)+C_{\rm terminal}.
$$

모든 C,L은 원; 생산·검사·정비 직접 비용과 큐/납기 손실을 원장에 별도 기록한다. 종료시 미완료 작업과 향후 의무의 계약된 손실이 포함되도록 C_terminal을 사전에 정의한다. 정비중 타 설비가 생산을 이어갈 수 있으면 실제 큐·병목의 변화로만 간접 생산손실을 평가한다. 추가 비용을 별도 계상할 때 동일 지연 또는 손실을 두 번 청구하지 않는다.

경제학적 연속 손실의 한 후보는 Taguchi형

$$
L_Q(H)=k_Q(H-H_*)^2,\quad k_Q=C_{\rm edge}/d_{\rm spec}^2
$$

H,H_* 및 d_spec [µm]는 정의된 실제 부품 두께·목표·목표에서 경제적 경계까지 거리, C_edge [원/부품], k_Q [원/(부품·µm²)]이며 L_Q는 원/부품. 실제 손실이 비대칭이면 별도 계수나 구간 비용을 사용한다. 비용계수는 판매 손실, 재작업, 보증 비용 등 직접 확인된 자료로 정하며 이 공장의 k_Q: not found. 논문에서는 열화에 따른 품질손실의 통합을 제안했다: https://doi.org/10.1177/1748006X261434623 . 이 식은 검사 표시값 y가 아닌 실제 H에 적용해야 하고 같은 불량에 대한 폐기비와 중복되지 않도록 회계 계약 필요.

가동자원 r에서 A_r=1−T_unavailable,r/T_planned,r. 두 시간은 초, A는 무차원; 분모 0이면 undefined. T_unavailable은 실제 동일 자원의 생산 불가 시간 합집합으로 정의한다. N_good/T_planned는 양품 처리율 [부품/s]; 단순 정비횟수 감소와 양품 처리율 개선은 동의어가 아니다. 경제성 판정은 동일 초기 상태 및 외생 시드 쌍의 비용 차와 실제 양품 차를 보고한다. 근거: https://doi.org/10.1177/1748006X261434623 ; https://doi.org/10.1016/j.ress.2024.110490 .

## 7. ML과 인과추론 — 최근 방법을 적용하되 보장 범위를 제한

### 7.1 예측구간을 따로 교정하기

[연구 동향] Anastasios Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster, ICLR 2024, Conformal Risk Control: 단조 손실의 기대위험을 통제하는 conformal 일반화를 다룬다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

Isaac Gibbs, John J. Cherian, Emmanuel J. Candès, 2025, JRSS Series B 87(4), 1100–1126: 유한 표본에서 임의 조건에 대한 보편적 정확한 조건부 포함률 보장은 불가능하며 사전 지정한 조건 집합 등에 대한 보장 문제를 다룬다. https://academic.oup.com/jrsssb/article/87/4/1100/8058684 ; https://doi.org/10.1093/jrsssb/qkaf008 .

[전이 제안] 훈련과 분리된 교정 집합에서 각 점수 S_i=|z_i−\hat h_i| [µm]를 계산하고, 교환가능한 n개의 교정 사례에서 j=ceil((n+1)(1−α)) 순서통계량 q를 사용한다(j>n이면 q=∞). 예측구간 [\hat h−q,\hat h+q]는 새 **독립 참조 관측 z**를 위한 구간이다. α는 목표 비포함률. 이 구간은 실제 H의 신뢰구간이나 개별 게이지의 교정 확장불확도와 다르다. 같은 부품·lot의 상관 관측을 무작위 행 단위로 섞지 않는다. 부품/lot 단위 점수, 동결된 조건군별 검증 또는 설계가 타당한 경우 그룹 조건부 방법을 검토한다. 근거: https://doi.org/10.1093/jrsssb/qkaf008 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

위험 지표 예시: 손실 ℓ=1{잘못된 출하} [무차원]을 정의할 수 있지만, 조건부 FAR= P(release|defect)와 모집단 전체 escape risk=P(release,defect)는 다르다. 위험제어법의 적용 가능 조건, 단조성 및 표본이 대표적인지 검토한 후 사용한다. 선택적 단면 표본의 가중 추정량을 그대로 표준 split conformal에 넣으면 보장이 유지된다고 가정하지 않는다. 새 재료·프로브, 선택 규칙 변경 및 정비 이후에는 교환가능성 자체를 재검토한다. **95% marginal coverage가 각 곡률/조도군의 95% coverage를 보장하지 않는다.** 새로운 데이터 없이 ML 불확실성을 물리 기준값으로 바꿀 수 없다. 근거: https://doi.org/10.1093/jrsssb/qkaf008 .

### 7.2 개입을 독립 품질 결과와 연결

[확립/방법론] Miguel A. Hernán, Wei Wang, David E. Leaf, 2022, JAMA 328(24), 2446–2447은 비교 가능한 개입군과 명확한 시험 설계의 중요성을 설명한다. https://jamanetwork.com/journals/jama/article-abstract/2799678 ; https://doi.org/10.1001/jama.2022.21383 . 2026년 Fu, Harhay, Schneeweiss, Desai, Hernán의 BMJ 연구 방법 글은 시간 0에서 적격 기준과 개입 할당을 일치시키는 문제를 다룬다. https://www.bmj.com/content/392/bmj-2025-084909.long (검색 결과에서 공개된 소개 확인, 전문 재열람 403).

[전이 제안] 실제 현장에서는 결함 직후 정비한 집단과 정비하지 않은 정상 집단을 무작정 비교하지 않는다. 시뮬레이터에서는 동일 체크포인트의 paired branch를 만들고 외생 시드를 공통으로 두되, 정책에 의해 바뀌는 물리 전이까지 강제 동일하게 만들지 않는다. 실험 대상 선정 시각, 개입 할당 시각, 추적 시작 및 종료를 동일한 규칙으로 고정한다.

$$
\Delta_{\rm true}={1\over n}\sum_{j=1}^n(Q_j^{(1)}-Q_j^{(0)}),\qquad
\Delta_{\rm cost}={1\over n}\sum_{j=1}^n(C_j^{(1)}-C_j^{(0)}).
$$

Q는 팔의 독립 품질 결과(예: 양품 수 [부품], 실제 두께 절대오차 [µm], 또는 실제 불량률 [무차원]), C는 원, n은 독립 시드/블록 짝 수. 단면으로 판정할 때는 확률 표본·참조 불확도 포함. 대응된 차이의 분산과 신뢰구간은 시드/블록 단위로 계산한다. 결과의 비교기간, 분모, 제품 범위는 사전 동결한다.

| 사건 | 달라져야 하는 것 | 독립적인 확인 |
|---|---|---|
| 검사 계획만 변경 | 검출/누락, 검사시간, 결과에 따른 후속 조치 | 재작업 전 보존품의 실제 H는 불변인지 확인 |
| 게이지 조정 또는 교체 | 기준 잔차와 관측 분포, 자원 점유 | 다른 확인용 포일/보존품의 재관측 및 독립 단면 |
| 공정 장비 정비 | 이후 생산품 H 분포, 정비 자원·가용시간 | 정비하지 않은 대응 팔과 같은 추적창의 신규 생산품 단면 |
| 독립 단면 검사 | 참조 데이터, 파괴 샘플 소모 | 동일 위치 이중 절단 불가능; 동일 표면 영역 또는 짝 시편 설계 |

방법론 근거: https://doi.org/10.1001/jama.2022.21383 ; https://doi.org/10.1111/rssa.12689 ; https://doi.org/10.1007/s11666-023-01656-5 . 실제 개입 효과 및 생산 손실, 검사·정비별 분포: not found.

## 8. (e) 사전 등록 홀드아웃 — 기존의 평균 오차 시험을 넘어 정책까지 검증

이 절의 수량과 시각은 전부 **제안한 실험 계약**이며 아직 실물이나 외부 데이터로 실행하지 않았다. 실험 장비의 실제 사양과 확정 허용치는 not found. 기준 측정 및 식별은 앞 절 문헌이 설계 근거다.

### 8.1 시험 A: 참조물 및 정비 전후 상태의 분리

목적: 기준물에 의한 관측 변화 예측을 검증하고, 계측 조치가 생산된 H를 소급 변경하지 않는지 확인한다. 학습에 사용한 포일과 동일 일련번호의 기록은 최종 홀드아웃으로 세지 않는다. 서로 다른 인증 두께를 가진 검사 전용 기준 2개 이상, 무도장 대표 기재 2군, 평면/곡면의 지지영역을 확보한다. 목표 두께 예시 50/100/150 µm 포일 중 양단으로 훈련, 별도 인증된 중간 포일과 별도 기재 lot로 검증하되 보정 계획에 필요한 기준 수는 데이터 및 장비에 맞게 사전 결정한다.

| 단계/상대 시간(예시) | 입력 및 사건 | 동결하는 예측 관측량 | 사후 독립 결과 |
|---|---|---|---|
| t=0 s | 신규 lot B의 기재·형상·온도·조도 입력, 게이지 상태와 기준물 ID 고정 | 확인용 포일 원시 판독 분포 및 예상 b,g 잔차 | 인증서 실제값 및 재접촉 판독 |
| t=60 s | 보존품 위치 ID 고정; 같은 지그로 각 위치 독립 재접촉 | 위치별 원시 y와 예측구간; 참조 z 예측 | 원시 판독 공개, 단면은 아직 봉인 |
| t=120 s | 동일 초기 상태에서 팔 C: 확인만, 팔 A: 조정; 실제 지속시간은 관측 | 확인 후 잔차 변화 및 각 팔 점유시간 [s] | 조정에 사용하지 않은 홀드아웃 포일 및 자원로그 |
| t=300 s | 두 팔 보존품 재관측, 그 뒤 단면 절단 또는 별도 짝 시편 | 차이 y_after−y_before [µm]; 보존품 H 불변, 독립 참조 z 예측 | 독립 검사실의 위치 대응 단면 및 불확도 |

모델 파일 hash, 데이터 분할 목록, 기준 인증서 hash, 난수 스트림, 조정 종류, 예상 관측의 정의, 각 시간은 사전 등록. 실제 수행 시 조정이 180초 내 끝나지 않으면 임의로 잘라내지 말고 end 시각과 event-relative 측정 지연을 기록하며 사전 정한 지연 처리 규칙에 따른다. 근거: OIML 재교정/확인 지침 https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; Smith et al. https://doi.org/10.1093/jrsssc/qlad075 ; Hudomalj et al. https://doi.org/10.1007/s11666-023-01656-5 .

### 8.2 시험 B: 생산 lot의 확률적 독립 참조와 유한 기간 개입

사전 정의한 한 교대 또는 한 생산 과업 기간 T를 사용한다(예시 8 h=28,800 s, 실제 교대 길이 미확인). 별도 lot B의 부품·공정·기재·시간 이력을 보존한다. 초기 정책을 고정하고 동일한 시점에서 비교 정책을 적용한다. 비교군은 2×2 요인(검사 계획: 기존/확률적 추가 확인; 공정 정비: 기존/상태기반)으로 만들 수 있다. 게이지 조정 효과는 시험 A에서 우선 식별하고 B에서 조정 이력을 공변량/별도 사건으로 기록한다. 동일 시드로 실제 물리 및 관측 난수의 역할을 분리하고, 외부 독립 평가자는 참조 단면 및 개입 라벨을 보관한다.

입력 history: t0에서 고정한 공정 설정, 부품 lot, 기재·좌표, 게이지 보정상태; 각 사건의 actual start/end, 생산량, 스케줄, 센서 원시값, 보정 버전, queue, 검사 정책 버전과 포함확률. 참조 샘플 선정은 predeclared π>0을 유지하고 검사 결과에 따라 층화하더라도 정상군의 표본을 확보한다. 결과 열람 전에 측정 영역과 제품 판정 단위를 고정한다.

예측 observables: 위치 또는 사전 정의된 영역의 z [µm], 원시 y [µm]의 분포, 확인용 포일 잔차 [µm], Δ_y [µm], Δ_Q [양품/기간 또는 µm], Δ_C [원/기간], availability와 escape risk [무차원]. 실제 제품 규격 기준으로 손실함수를 고정한다. 실제 H는 시뮬레이터 내 평가의 oracle일 뿐 외부에서 관측한 z로 오차를 검증하기 전에는 물리적 정확도 보장이 아니다.

근거: https://doi.org/10.1111/rssa.12689 ; https://doi.org/10.1016/j.ress.2024.110490 ; https://doi.org/10.1001/jama.2022.21383 .

### 8.3 허용 오차를 결과 보기 전에 정하기

[전이 제안] 제품의 실제 규격 폭 W=USL−LSL [µm]과 허용 출하 오류, 검사비 및 참조 불확도를 이용한다. 한 예로 가상 W=40 µm, 모델 오차 예산 δ_H=0.125 W=5 µm, 개입 효과 예측 허용차 δ_Δ=0.05 W=2 µm, 기준법의 확장불확도 목표 U_ref≤2 µm를 사전 선택한다. 이 숫자는 본 보고서가 기존 보고서의 오차 계약 예시와 호환되도록 선택한 것일 뿐 표준 요구가 아니다. 비용 및 시간 허용치는 실제 택트·경제 계약 없이는 정할 수 없어 not found; 시험 전 현장 승인 항목으로 둔다.

| 평가 | 오차와 분모 | 판정 계약 예시(동결 후 변경 금지) |
|---|---|---|
| 독립 단면 관측 | e_i=\hat h_i−z_i [µm], RMSE=√(∑w_i e_i²/∑w_i), w_i=1/π_i, 해당 참조 모집단 | lot/부품 블록 기반 단측 95% RMSE 상한 ≤ δ_H; 기준 불충족이면 보류 |
| 계측 정비 효과 | e_Δ=(예측 Δ_y)−(독립 확인 관측 Δ_y) [µm], 보존품 또는 별도 홀드아웃 기준별 대응차 | 평균 차의 신뢰구간 전체가 [−δ_Δ,+δ_Δ] 내에 있음을 확인; 시간 차 별도 판정 |
| 참조 관측 구간 | coverage=∑w_i1{z_i∈I_i}/∑w_i, 단위 없음 | 교정/검증 자료 별도 유지, 목표·하위군·허용 구간폭 사전 지정; 부족하면 미검증 |
| 실제 양품 | ∑w_i 1{G_i=pass}/N, N=생산 완료 모집단(확률 추출 및 확정 참조라는 전제) | 참조 불확정품 별도 보고 및 보수적 경계; 품질 개선/비열등성 기준 사전 합의 |
| 자원·경제 | Δcost [원], Δthroughput [부품], Δresource time [s], 짝 수 n과 신뢰구간 | 비용 차와 참 품질/가용성 제약을 모두 통과해야 정책 개선 채택; 수치 계약 not found |

실험 전 표본 수의 한 후보: 독립 검증에서 불량품 중 잘못된 출하 0건인 경우, 단측 정확 이항 95% 상한은 1−0.05^(1/n_bad). 여기서 n_bad는 참 불량인 독립 검증 사례 수이며 전체 검사 수가 아니다. 목표 FAR 5% 이하를 이 방법으로 입증하려면 n_bad≥ceil(log(0.05)/log(0.95))=59. 이는 독립 동일확률 이항 모형에서 직접 계산한 예시다. 군집, 가중 표본, 참조 오분류가 있으면 이 단순 계산을 적용하지 않는다. 실제 표본수는 효과 크기, 비용, 모집단 비율, 군집성 및 참조 불확도를 바탕으로 결과 전 결정한다. 표본효율·조건부 위험의 배경: https://doi.org/10.1111/rssa.12689 ; https://doi.org/10.1093/jrsssb/qkaf008 .

[판정] 조건부 불확도나 참조 데이터 부족을 이유로 결과를 보고 나서 허용오차를 완화하지 않는다. 독립 홀드아웃 성능: not found(실험 미실행). 공개 Table/Fig를 이미 읽은 뒤의 숫자 재현은 regression/benchmark이지 블라인드 홀드아웃이 아니다.

## 9. 구현 우선순위, 최신성 및 전이 실패 방지

| 구현 단계 | 추가 산출물 | 채택 조건 |
|---|---|---|
| P0 | measurement_support, registration_uncertainty, reference_status 및 selection_probability | 공간 측정량과 참조 계보 보존, nominal/marked/certified 분리 |
| P1 | gauge belief state b,g,P,Q와 check/adjust/repair transition, rank 진단 | 기준물로 상태 식별 가능, 드리프트 이력 검증; 데이터 없으면 미식별 |
| P2 | two-phase reference sampler, weighted KPI 및 참조 불확정 상태 | 정상·의심·미검사 군 포함 확률 확인, 표본 추적 가능 |
| P3 | 가용성/원장과 연동한 적은 수의 검사·정비 후보 비교 | 관측된 효과 및 지속시간으로 전이 확인, 동일 판에서 정책 평가 |
| P4 | 홀드아웃·위험·개입 효과 검증 레지스트리 | data split/model hash/tolerance/time-zero 동결, 실제 참조 후 판정 |

추천 순서는 이 보고서의 설계 판단이다. 처음부터 다수 장비의 복잡한 POMDP나 심층망을 넣는 것보다 독립 참조와 식별성 테스트를 먼저 완성해야 한다. 최근 방법의 관련성은 https://doi.org/10.1093/jrsssc/qlad075 ; https://doi.org/10.1111/rssa.12689 ; https://doi.org/10.1016/j.ress.2024.110490 ; https://doi.org/10.1093/jrsssb/qkaf008 .

### 9.1 조사 한계 및 확인되지 않은 근거

- 검색 키워드: coating thickness cross section microscopy/thermal spraying, aerospace aluminide eddy current, calibration foil certificate, ISO 3882:2024, OIML D10:2022, JCGM 2026, sensor network drift/collocation, two-phase measurement error validation, conformal conditional coverage/risk control, finite horizon joint inspection maintenance, imperfect repair, target trial emulation. 논문 전문 및 공식 지침·공개 표를 우선했다.
- INSIZE PDF 페이지 이미지는 확인했고, TU Berlin PDF 및 OIML PDF 스크린샷은 캐시 오류로 실패했다. 후자 두 PDF는 공개 추출 텍스트로 읽었으며 그림의 보이지 않는 좌표를 산출하지 않았다. 일부 ScienceDirect/MDPI/PMC 원문은 403/429/인증 확인으로 열리지 않았다. 해당 연구는 초록 또는 공개 대체 본문에 확인된 범위만 인용했다.
- 2026년 BIPM 최신 공식 목록은 확인했지만 2026년 문서의 세부 예제 전체를 재현하지 않았다. 2027년 호에 배정된 연구는 2026년 발표 시점을 명확히 확인하지 못한 경우 핵심 근거에서 제외했다. 2021–2026년 연구 전체의 체계적 문헌고찰이나 메타분석은 아니다.
- 포일 실제 인증서(해당 사진 시리얼), 모든 형상·기재 조건의 회귀계수, 게이지 장기 드리프트 계수, 독립 참조와 게이지의 위치 대응 원시 데이터, 현장 유지보수 시간 및 정비효과 분포, 현장 비용 계수, 실물 홀드아웃 통과 여부: not found.
- 제안된 수식 중 상태공간 축약, 공간 가중, 가중 KPI, VOI, 불완전 복구 전이 및 시험 일정은 원문의 개별 장비 검증을 재현한 결과가 아니라 이웃 분야 방법에 기반한 설계다. 특정 분야의 계수/기기 사양은 직접 이식하지 않았다. 현장 의도된 사용 조건 및 장비별 실험이 확보되지 않았으므로 최종 상태는 **adjacent-methods researched / physical validation pending**이다.

## 10. 최종 권고–출처 매핑: 이 관점이 우리 사례에서 바꾸는 것

| 권고 | 이웃 관점에서 바뀌는 구현 및 판정 | 근거 URL |
|---|---|---|
| T106-A01 | 단순 spot ID 외에 면/선 지지 영역, 위치 정렬 오차, 참조 불확도 추가 | https://doi.org/10.1007/s11666-023-01656-5 ; https://doi.org/10.3390/app12083744 |
| T106-A02 | 기재·형상별 센서 응답의 검증된 조합만 허용, 전자기/광학 방식 혼합 금지 | https://doi.org/10.1007/s10921-025-01211-y ; https://doi.org/10.1108/COMPEL-10-2024-0415 ; https://www.iso.org/standard/81825.html |
| T106-A03 | 기준 포일로 영점·감도 상태를 고정, 시간 이력 및 공유 불확도를 갱신; 2026 비선형 지침 확인 | https://doi.org/10.1093/jrsssc/qlad075 ; https://amt.copernicus.org/articles/17/3809/2024/ ; https://doi.org/10.59161/JCGMGUM-6-2020 ; https://doi.org/10.59161/PPDI3267 |
| T106-A04 | nominal/marked/certified/u/U/k의 자료 등급 분리, 중간 확인 및 재교정 정책 구분 | https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf ; https://insize.com/coatingthicknessgauges_EU/9503.html ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf |
| T106-A05 | 정상·미검사품도 확률적 참조 표본에 포함하고 가중 실제 품질 및 오판 위험 산출 | https://doi.org/10.1111/rssa.12689 |
| T106-A06 | 검사 오류 포함 믿음 상태와 유한 기간 VOI/비용 정책; 공정 정비와 계측 정비 분리 | https://doi.org/10.1016/j.ejor.2021.05.051 ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.ress.2024.110490 |
| T106-A07 | 열화별 비정기 검사 및 부분 복구 후보, 실제 자원시간·품질손실과 함께 평가 | https://doi.org/10.1177/1748006X261434623 ; https://doi.org/10.1016/j.cie.2026.112109 |
| T106-A08 | 사전 지정 그룹 및 기간의 예측구간·위험 검증, 분포 이동 시 보장 재확인 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://doi.org/10.1093/jrsssb/qkaf008 |
| T106-A09 | 공통 time-zero와 개입 라벨, 독립 품질 평가, 봉인된 lot 및 허용치 | https://doi.org/10.1001/jama.2022.21383 ; https://www.bmj.com/content/392/bmj-2025-084909.long ; https://doi.org/10.1007/s11666-023-01656-5 |
| T106-A10 | 공개 이종 센서 자료는 검증 도구만 시험하고 생산 DFT의 외부 검증으로 승격 금지 | https://catalogue.ceda.ac.uk/uuid/ae1df3ef736f4248927984b7aa079d2e ; https://github.com/wacl-york/quant-air-pollution-measurement-errors ; https://doi.org/10.3390/app12083744 |
