---
id: M129-webgpt-data
question_id: M129
domain: manufacturing-processes
source: webgpt-data
title: 임시 건조와 본 건조의 경화도 판정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_DRY_A,SENSOR_PAINT_DRY_B,SENSOR_PAINT_MAIN_DRY 행의 공정 모델·실측 연결 한계
---
# M129 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M129 보완 연구 보고서 — 다단 오븐 경화의 재사용 가능한 실험 증거와 검증 판

- 조사일: 2026-11-29.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M129/webgpt.md (master의 파일을 GitHub 플러그인으로 읽었음). 기존 보고서의 Kiil, Jørgensen 2023, Mabbett, US6897265B2, Zenodo 8113838 등은 중복 설명하지 않는다. 이번에는 새로운 다운로드 가능한 자료·분석 코드·반증 판을 우선한다.
- 질문: 제품이 여러 오븐 구역을 거치면서 실제 제품 온도 이력, 막/접착제 조성, 두께와 체류 시간에 따라 어느 정도 건조되고 화학 경화되는지 이산 시간 모델로 계산할 때, 외부에서 재현 가능한 검증 자료가 있는가?
- 범위 가정: 열로 유도되는 가교 반응의 재료 변화가 주 대상이다. 단순 용매 건조, 가교, 열변형, 잔류응력 및 접착강도를 분리한다. 오븐 공기 온도와 부품 내부·표면 온도를 구분한다. 범용 재료 계수 및 모든 제품의 합격 기준은 제공되지 않았다.
- 증거 표시: [확립] 관측 정의 또는 보존식; [실증] 특정 재료·조건의 논문/실험; [관행] 표준/제품 사양에 따른 절차; [한계] 적용 범위, 불확도, 자료 결손 또는 논쟁; [제안] 우리 엔진의 시험 설계. not found는 이번 조사에서 확인하지 못했다는 뜻이다. 공개 레코드/문헌을 확인한 것과 실제 다운로드·파일 열 검사·코드 실행은 구분한다. 아래 모든 hold-out은 계획이며 독립 재실행 합격을 주장하지 않는다.
- 자료 접근: 일반 웹 검색과 원문·기관 저장소·코드 저장소 탐색만 사용. Deep Research 미사용. 일부 PDF 스크린샷 요청은 cache miss, 일부 저장소 페이지는 403/429/502 또는 동적 로딩 제약이 있어 검색 색인의 원문 발췌와 독립 서지/데이터 레코드를 대조했다. 이번에 바이너리 XLSX, CSV, MAT, ZIP 전체를 내려받아 검산하거나 SHA-256을 새로 계산하지 않았다.

## 0. 결론: 검증을 하나의 데이터셋에 맡기지 말 것

[제안] 일반 보고서에서 제안한 제품 온도 T_p, 잔류 용매 s, 경화율 α의 상태구조는 유지한다. 이번 조사에서 바뀌는 것은 **검증의 단위**다. 각 물리 상태와 관측에 별도 공개 판을 연결하고, 전체 시스템의 동시 검증은 동일 제품 ID로 연결된 자료가 있을 때만 인정한다.

| 우선순위 | 새 자료 | 왜 필요한가 | 확인된 접근/권리 |
|---|---|---|---|
| P0 | Agha(2021) EP5089 DSC | 자동차 도장 오븐을 함께 지나는 구조용 접착제의 실제 재료 계수와 승온 프로그램별 교정 | 7.44 MB XLSX, CC BY 4.0, https://data.mendeley.com/datasets/tt87pfzkkg/1 |
| P0 | Kotula 등(2025) NIST 봉지재 | 잔류열과 FTIR·Raman·유변물성의 병렬 검증; 명목 공정 완료가 완전경화가 아니라는 사례 | 그림별 XLSX, NIST 공개 데이터 권리, https://catalog.data.gov/dataset/advanced-characterization-of-the-cure-kinetics-of-a-liquid-encapsulant |
| P0 | Mikkelsen 등(2023 자료/2025 논문) FBG | 다단 경화에서 실제 수지/주변 열이력 및 변형률의 재사용, 분석 노트북 포함 | 104.7 MB, 12 CSV + 2 ipynb, CC BY 4.0, https://zenodo.org/records/7868314 |
| P1 | Kratz·Mesogitis(2018) M21-IMA | DSC와 독립 열물성, 두꺼운 적층판의 여러 위치 온도 검증 | 2.1 MiB, 5 XLSX+readme, 비상업적 조건, https://data.bris.ac.uk/data/dataset/3utcijc5qldfl2j70blaey80vo |
| P1 | Tamayo-Aguilar 등(2025) | 상온 경화 후 여러 후경화 조건의 DSC/TGA/TMA/DMA/굽힘 결과 | CC BY 4.0, https://data.mendeley.com/datasets/bypjxzm3fn/1 |
| P1 | Huisman(2022 자료/2023 논문) | 물/PVA 용매 제거만 분리해 검증; 단순 습도 비례 증발 모델의 반증 | 6 TSV+1 TIFF, CC BY 4.0, https://doi.org/10.7488/ds/3790 |
| P2 | Centellas 등(2025) NIST | 경화 이후 열·화학 수축과 응력까지 연결하는 계측 모듈 | 약 2.5 GB라는 설명, NIST 공개 데이터 권리, https://doi.org/10.18434/mds2-3698 |
| P2 | EP1335945B1(2013) | 금속 코팅의 PMT·dwell·MEK 실패 횟수 및 조성 차이; 공개 표 판 | 특허 공개 HTML, 개방 데이터 라이선스 not found, https://patents.google.com/patent/EP1335945B1/en |

[한계] 위의 자료 중 어느 것도 제품별 유틸리티, 모든 구간의 제품 온도 시계열, 동일 제품의 막 두께/배합, 용매별 잔류량, DSC 변환율, MEK 결과 및 계측 불확도를 전부 한 레코드에 갖춘 산업 금속 도장 공개 benchmark로 확인되지 않았다(not found). 공개된 파일을 찾았다고 실제 검증을 마쳤다는 뜻도 아니다.

## 1. 재사용 조건과 공정 경계 (a)

[제안] 경계는 혼합/도포 직후 → flash-off → 오븐 구역 → 구역 사이 이동/정지 → 재가열/후경화 → 냉각 → 검사로 설정한다. 다음 구역 입구에는 이전 구역 출구의 상태와 실제 경과시간을 그대로 전달한다. 접착제와 봉지재의 선행 반응 및 냉각의 영향은 Agha와 NIST 자료에서 검증의 대상으로 나타나고, FBG 자료에는 다구간 프로그램이 포함된다. 출처: https://doi.org/10.1016/j.ijadhadh.2021.102844 ; https://doi.org/10.1109/ECTC51687.2025.00303 ; https://zenodo.org/records/7868314 .

| 필수 필드 | 단위/분모·계측 | 공개 자료로 시험할 부분 | 확보되지 않은 부분 |
|---|---|---|---|
| temperature_history | t[s], 제품 T[K], sensor ID/부착 위치, 구간별 실제 시계열 | M21 다점 K형 열전대 및 FBG 수지/주변 온도: https://doi.org/10.1177/0021998318818245 ; https://doi.org/10.3390/solids6010003 | 동일 제품의 실제 액상 도막 내부 T와 유틸리티 동시 기록 not found |
| recipe | 제품명, batch, 화학계, 혼합비, 고형분·용매·촉매, 혼합 후 경과시간 | EP5089은 1액형 열경화 에폭시; 공급사 자료상 무용제. https://datasheets.tdx.henkel.com/TEROSON-EP-5089-en_GL.pdf | 공개 TDS로 완전한 비공개 화학 조성 확인 불가 |
| thickness | 습막/건조막/접착층/기재를 분리, 각각 m 또는 μm, 여러 위치 | EP5089 TDS 접착층 0.2 mm; M21 적층판 24.3 mm; 서로 다른 물리 경계. https://datasheets.tdx.henkel.com/TEROSON-EP-5089-en_GL.pdf ; https://doi.org/10.1177/0021998318818245 | 같은 도료 두께별 용매·가교 paired 원시표 not found |
| residence | 진입·이탈 timestamp 및 정지 시간[s], 정속 t=L/v | Agha DSC의 승온 이력; 특허 PMT dwell. https://doi.org/10.1016/j.ijadhadh.2021.102844 ; https://patents.google.com/patent/EP1335945B1/en | PMT dwell이 전체 오븐 체류시간이라는 가정 금지 |
| utilities | 순간 전력 W, 가스 유량 m³/s, 배기/팬 운전, 누적 J 또는 kWh, 해당 제품수 | M21 독립 열물성/대류계수로 제품 열량을 검증할 수 있음. https://doi.org/10.1177/0021998318818245 | 오븐의 계량 에너지와 제품별 경화 전체 짝 not found |
| observations | DSC J/g(기준 질량 명시), FTIR band ratio, 잔류용매 mg/g dry, MEK double rubs, Tg[K], 변형률 με | NIST 그림별 독립 관측, FBG, 특허 표. https://catalog.data.gov/dataset/advanced-characterization-of-the-cure-kinetics-of-a-liquid-encapsulant ; https://zenodo.org/records/7868314 ; https://patents.google.com/patent/EP1335945B1/en | 서로 다른 시험의 값이 동일 화학 변환율이라는 증거 없음 |

[관행] 도막 두께는 ISO 2808(https://www.iso.org/standard/71583.html), 휘발분은 ASTM D2369(https://store.astm.org/standards/d2369), DSC는 ISO 11357-5(https://www.iso.org/standard/88107.html)와 ASTM E2160(https://store.astm.org/e2160-23.html), 용매 저항은 ASTM D5402(https://store.astm.org/standards/d5402)를 참조한다. 이들 표준 자체는 공개 원시 데이터나 제품별 계수 라이브러리가 아니다. 전문과 해당 시험실의 교정성적서 not found. 데이터와 시험 규격의 이용조건을 별도 관리한다.

[제안] 계량기 J를 곧바로 제품의 열량으로 배분하지 않는다. 설비 전력 적분 E_el=∫P_el dt [J], 연료 에너지 E_f=∫q_f H_f dt [J] (q_f[m³/s], H_f[J/m³], 동일 기준상태), 제품 흡수열은 제품 열수지에서 별도로 계산한다. kWh=J/(3.6×10⁶). 이 수식은 단위·에너지 수지에서 유도한 장부 정의다. M21의 대류계수 및 열용량 측정법은 열전달 검증의 예시일 뿐 설비 전력 효율의 증거가 아니다(https://doi.org/10.1177/0021998318818245).

## 2. 공개 증거를 읽는 공통 수식 (b)

일반 보고서의 모든 식을 반복하지 않고, 각 자료에 대응하는 최소 관측 식과 수치 검증식을 제시한다.

### 2.1 DSC: 열량 기준의 변환율과 반응속도

[확립/조건부 정의] 기준선 제거 후 발열 방향을 양수로 한 질량 정규화 DSC 열유속 q_r(t) [W/g]를 이용한다. 기준 미경화 시편의 총 반응열 H_tot[J/g]을 동일한 배합·질량 기준에서 측정하고,

$$
\alpha(t)=\alpha_0+\frac{1}{H_{\rm tot}}\int_{t_0}^{t}q_r(u)\,du,\qquad
\dot\alpha=\frac{q_r(t)}{H_{\rm tot}},\qquad
\alpha_{\rm res}=1-\frac{H_{\rm res}}{H_{\rm tot}}.
$$

α, α₀: 무차원; t[s]; H_res: 동일 기준으로 측정한 잔류 반응열[J/g]. 식은 같은 반응열 기준이 유지되고 비경화 발열/흡열을 분리할 수 있을 때 적용한다. 예: Agha & Abu-Farha의 식 7, M21 논문 식 4, ASTM E2160. 출처: https://doi.org/10.1016/j.ijadhadh.2021.102844 ; https://doi.org/10.1177/0021998318818245 ; https://store.astm.org/e2160-23.html .

[한계] 각 hold-out 곡선의 전체 면적을 강제로 H_tot로 잡으면 불완전한 반응도 종점 α=1로 정규화될 수 있다. 훈련 데이터의 기준 H_tot를 고정하고, 잔류열을 따로 측정한 경우만 완전성 검증으로 인정한다. 같은 DSC 신호에서 적분한 α와 잔류열 역산값을 독립 측정 두 건으로 집계하지 않는다. NIST의 잔류열과 별도 화학 관측 자료가 이 구분에 유용하다: https://doi.org/10.1109/ECTC51687.2025.00303 ; https://catalog.data.gov/dataset/advanced-characterization-of-the-cure-kinetics-of-a-liquid-encapsulant .

### 2.2 축약 경화 ODE 및 독립 반응

[실증] Agha의 재료에는 분리형 Arrhenius-자기촉매 모델을 사용했다(식 1–3). 다음은 동일 구조를 SI 단위로 표현한 것이다.

$$
\dot\alpha=A\exp[-E/(RT_p)](b_1+b_2\alpha^m)(1-\alpha)^n.
$$

A[s⁻¹], E[J/mol], R[J/(mol·K)], T_p[K], b₁,b₂,m,n 무차원. 원문 b₁,b₂는 k₁,k₂라고 쓰지만 이 식에서는 Arrhenius 항 밖의 무차원 계수이므로, 독립 Arrhenius 속도상수 k₁(T),k₂(T)[s⁻¹]와 혼용하지 않기 위해 기호를 바꿨다. 두 개의 Arrhenius 반응항을 각각 적합한 다른 Kamal 변형의 계수를 여기에 넣으면 안 된다. https://doi.org/10.1016/j.ijadhadh.2021.102844 .

[제안/수학적 유도] 일정 온도와 1차 반응으로 제한한 수치 검증 판에서는 α_{j+1}=1−(1−α_j)exp[−kΔt], k=A exp[−E/(RT_p)]를 사용한다. 실제 EP5089의 자기촉매식을 1차 반응으로 바꾸지는 않는다. 단계마다 온도가 변할 경우 ODE solver에 구간 경계를 전달하고 상태를 보존한다.

[한계/실증] 다중 발열 반응을 갖는 봉지재·underfill에는 단일 α의 하나의 회귀식만 맞는다고 단정할 수 없다. Phansalkar, Jang, Han, Tao, Forster(2025호/2024 온라인), Materials Science and Engineering B 311, 117829은 두 반응의 9개 계수 동정 문제를 다루었다. 자료: https://doi.org/10.1016/j.mseb.2024.117829 ; https://www.nist.gov/publications/novel-method-determine-autocatalytic-cure-kinetics-model-constants-dual-reaction . 별도의 공개 원시 데이터/실행 코드는 not found. 두 개 반응의 열량 기여율 w 및 1−w(무차원)를 가정한 엔진 후보는 다음과 같다.

$$
\alpha_H=w\alpha_1+(1-w)\alpha_2,\quad
q_r=H_{\rm tot}[w\dot\alpha_1+(1-w)\dot\alpha_2].
$$

이는 열량 가중 평균의 유도이며, w는 반응별 열량 비율이지 몰분율 또는 전체 가교 밀도가 아니다. 각 α_i를 별도 상태로 보존한다. 단일 반응과 이중 반응을 원시 DSC 및 독립 분광 곡선으로 비교할 때만 확장한다.

### 2.3 용매: 별도 질량 관측과 반례

[확립/유도] tare를 뺀 제품 막의 질량 M(t)[kg]와 비휘발 건조 고형분 M_d[kg]를 측정할 수 있고 기타 질량변화가 없으면,

$$
s(t)=\frac{M(t)-M_d}{M_d},\qquad
\frac{ds}{dt}=-\frac{A_f J_s}{M_d},\qquad
s(t+\Delta t)=s_{\rm eq}+[s(t)-s_{\rm eq}]\exp(-k_{\rm eff}\Delta t).
$$

s와 s_eq [kg solvent/kg dry solid]; A_f[m²], J_s[kg/(m²·s)], k_eff[s⁻¹]. 마지막 식은 상수 k_eff와 평형량을 가정한 후보식이며 물질수지 자체와 달리 일반적으로 확립된 재료 법칙은 아니다. 독립 측정 전에는 가교도·막 두께·풍속·용매 분압이 바뀌는 조건에 같은 k_eff를 이식하지 않는다. 출처: 기존 보고서의 동시 증발/경화 모델 https://doi.org/10.1007/s11998-010-9246-5 ; 새 반증 실험 https://doi.org/10.1103/PhysRevLett.131.248102 .

[실증] 농축 고분자 용액의 확산 지배 구간에서 질량 손실이 시간의 제곱근에 비례할 수 있다. 이를 검증하기 위한 후보식은 ΔM=B√(t−t₀), B[kg·s⁻¹/²], dΔM/dt=B/(2√(t−t₀))이다(초기 특이점 때문에 전체 시간 법칙으로 쓰지 않음). Huisman 등(2023) 및 후속 phase-field 연구(2025, Soft Matter 21, 1508–1515)가 해당 거동을 분석했다. https://doi.org/10.1103/PhysRevLett.131.248102 ; https://doi.org/10.1039/D4SM01215A . 이 모델은 모든 액상 도료가 같은 지수를 가진다는 뜻이 아니다.

### 2.4 온도 분포와 열 반응 결합

[확립/제안] 열용량·열전도·발열을 갖는 평판 1D 비교기는

$$
\rho c_p\partial_t T=\partial_z(k_z\partial_z T)+\rho_r V_r H_{\rm tot}\dot\alpha,\quad
-k_z\partial_n T=h(T-T_a).
$$

ρ[kg/m³ composite], c_p[J/(kg·K)], k_z[W/(m·K)], ρ_r[kg/m³ resin], V_r[resin volume/composite volume], H_tot[J/kg resin], h[W/(m²·K)], z[m], t[s], T,T_a[K]. H_tot의 질량 기준이 복합재 전체일 경우 열원도 그 기준에 맞춰야 한다. 수지·기재가 균일 온도라고 보기 어려운 M21 판의 분포 비교에 적합하다. 출처: https://doi.org/10.1177/0021998318818245 ; 공개 교육용 비교 도구 https://composites.uw.edu/analysis/cure-simulation.html .

[제안] 집중 노드의 열 시상수 τ=C_th/G[s]는 두꺼운 부품에서 모든 위치의 온도를 동시에 설명하지 못할 수 있다. 제품의 다점 T_i, 발열 피크, 위치별 ΔT를 측정하고 분포 오차가 허용치보다 크면 노드를 분리한다. 24.3 mm 적층판 실험은 이 실패 모드를 정량 점검할 수 있는 자료이다(아래 §4).

## 3. 새 공개 자료 상세 — 자동차 접착제와 NIST 봉지재

### 3.1 D01 — Henkel Teroson EP5089 DSC, 자동차 조립 공정과 직접 관련

- 저자/연도/저장소: Akshat Agha(2021), Mendeley Data v1, 10.17632/tt87pfzkkg.1, https://data.mendeley.com/datasets/tt87pfzkkg/1 ; 대학 미러 메타데이터 https://open.clemson.edu/all_data/454/ .
- 동반 논문: Agha, Abu-Farha(2021), International Journal of Adhesion and Adhesives 107, 102844, https://doi.org/10.1016/j.ijadhadh.2021.102844 ; 저자 공개 원문 https://www.akshatagha.com/pdfs/2021_IJAAD_Agha_Viscoelasticmodel.pdf .
- 획득: Mendeley의 Henkel EP5089-DSC Data.xlsx 또는 Download All. 파일 목록 7.44 MB, CC BY 4.0. 원시 워크북 sheet 이름, 행 수, 해시, 누락값은 직접 검사하지 못해 not found. Mendeley 페이지 직접 열기 중 cache miss가 있었으나 색인/대학 자료가 동일 DOI·파일 설명을 제공한다.
- 공개 레코드에 적힌 0.5, 1, 2, 5 K/min을 “isothermal heating ramps”라고 부르는 부분은 용어가 부정확하다. 논문의 실험 §3.1을 기준으로 이들은 비등온 승온률이다. 논문에는 추가로 10·20 K/min 및 140·160°C 등온 조건을 검증에 사용했다고 되어 있지만 해당 추가 곡선이 공개 XLSX에 모두 포함되는지는 not found. 즉 공개 교정 자료와 논문 검증 그림을 동일한 파일 세트라고 단정하지 않는다.
- 논문 Fig.1–3: 질량 정규화 열유속과 α–온도/시간; Fig.4–5: 등전환율 활성화에너지 추정; Table 1: 계수; Fig.7–8: 비등온/등온 검증. PDF 텍스트는 확인했으나 그림 스크린샷 cache miss로 곡선을 수치화하지 않았다. 출처: 위 논문 원문.

| D01 원문 값 | 단위 및 조건 |
|---|---|
| TA Instruments DSC; −40°C에서 최소 5 min conditioning, −40→250°C | 논문 §3.1 명목 프로그램 |
| 승온률 0.5, 1, 2, 5 K/min | 논문 교정 및 저장소 설명 |
| 승온률 10, 20 K/min 및 등온 140, 160°C | 논문의 저자 검증; 공개 원시 곡선 존재 확인 not found |
| 총 반응열 H_tot≈185 J/g | 질량 정규화 DSC 발열의 적분 |
| A=exp(22.06) s⁻¹ | Table 1 표기, 약 3.81×10⁹ s⁻¹ (산술 환산) |
| E=99.72 kJ/mol | 등전환율 추정의 평균, α에 따라 실제 추정 E가 변화한 것을 단순화 |
| b₁=0.26, b₂=5.16, m=1.15, n=1.46 | Table 1, §2.2 수식의 계수(표의 k₁,k₂를 본 보고서 b₁,b₂로 표기) |

위 수치 출처: https://www.akshatagha.com/pdfs/2021_IJAAD_Agha_Viscoelasticmodel.pdf ; https://doi.org/10.1016/j.ijadhadh.2021.102844 . 계수 공분산·DSC 교정 확대불확도·독립 반복수별 원자료는 이번 조사에서 not found. 평균 E는 본 재료의 적합값이며 다른 에폭시/도료의 물성 범위가 아니다. 모델 적합에서 양 끝점 α에서 A 추정이 불안정하다고 저자들이 설명한 점도 보존한다.

[관행/교차 확인] Henkel 2022년 12월 TDS는 실제 금속 온도 기준 최소 150°C×10 min, 예시 EC oven 175°C×15 min, 대표 물성 측정 175°C×25 min 및 층 두께 0.2 mm를 기재한다. 2021년 4월 북미 bulletin은 금속온도 155°C에서 10 min 초과 및 190°C에서 60 min 미만이라는 권고를 제공한다. 문서 버전/지역이 다르므로 하나의 보편적 운영 창으로 합치지 않는다. 공급사 권고는 강도 등 사용 요구와 관련되며 α=1의 계측 증거가 아니다. 출처: https://datasheets.tdx.henkel.com/TEROSON-EP-5089-en_GL.pdf ; https://gated.datasheets.tdx.henkel.com/gated/TEROSON-EP-5089-Technical-Process-Bulletin-en_US.pdf .

D01이 검증하는 것: 실제 조립용 무용제 접착제의 승온 중 반응 진행 및 시간/온도 입력의 동역학 적분. 검증하지 못하는 것: 액상 도장 용매 증발, 도막의 표면 농도구배, 실제 차체 부위별 열이력, 접착 강도 자동 판정. 동일 접착제의 DMA 보조 자료(D02)와 연결하되 물리량을 구분한다.

### 3.2 D02 — 동일 접착제의 DMA

Agha(2021), Mendeley Data v1, DOI 10.17632/k6pggf8zxw.1, https://doi.org/10.17632/k6pggf8zxw.1 ; 대학 메타데이터 https://open.clemson.edu/all_data/455/ . 해당 레코드는 −50~200°C의 온도 및 0.1~100 Hz의 주파수 범위에서 저장/손실 탄성률, loss factor를 기록한다. 획득은 DOI의 저장소 다운로드. 이 보조 자료의 개별 파일 용량·확인된 파일별 라이선스·행 수·불확도는 not found(DSC 레코드 라이선스를 자동 상속하지 말 것). 논문의 DMA 시험 §3.2 및 Fig.9와 연결: https://doi.org/10.1016/j.ijadhadh.2021.102844 .

[확립/관측 정의] 복소 탄성률 G*=G′+iG″, tanδ=G″/G′, G′ 및 G″는 동일 응력 단위 Pa, tanδ는 무차원. 이 자료는 역학 어댑터의 후보 검증이며 용매 제거·DSC 변환율과 동일하지 않다. D01 및 D02가 동일 물리 시편에 대한 동시 측정이라는 증거는 not found.

### 3.3 D03 — NIST Advanced Characterization of the Cure Kinetics of a Liquid Encapsulant

- 논문: Anthony P. Kotula, Ran Tao, Jianwei Tu, Young Jong Lee, Gale Holmes(2025), IEEE 75th Electronic Components and Technology Conference(ECTC), https://doi.org/10.1109/ECTC51687.2025.00303 ; 기관 설명 https://www.nist.gov/publications/advanced-characterization-cure-kinetics-liquid-encapsulant .
- 자료: NIST mds2-3702, https://data.nist.gov/od/id/mds2-3702 ; 공식 catalog(파일 직접 URL 포함) https://catalog.data.gov/dataset/advanced-characterization-of-the-cure-kinetics-of-a-liquid-encapsulant ; 검색 허브 https://pages.nist.gov/CHIPS-AWACKSM-data/ .
- 권리: catalog가 명시한 NIST 데이터 라이선스 https://www.nist.gov/open/license . 정부기관 자료라는 이유만으로 모든 타사 원천자료·논문·코드까지 MIT/CC0로 취급하지 않는다.
- 크기: catalog 11개 resource(데이터 탐색기·TXT·XLSX 포함). 정확한 총 바이트, 모든 원시 기기 파일 및 반복수는 not found. 데이터 제공의 단위가 논문 그림 대응 워크북임을 명시한다. 실제 워크북을 열어 time/temperature/uncertainty 열을 재검증하지 않았다.

| 다운로드할 우선 파일 | 물리 관측 / 사용할 수 없는 부분 |
|---|---|
| https://data.nist.gov/od/ds/mds2-3702/Figure%201-Conversion%20rate.xlsx | Fig.1 변환 속도: 반응률 모델 비교, 단위/열량 분모를 파일에서 확인해야 함 |
| https://data.nist.gov/od/ds/mds2-3702/Figure%202-Conversion.xlsx | Fig.2 conversion: 시간 또는 온도에 대한 변환율 모델 비교, 원시 온도 시계열 포함 여부 not found |
| https://data.nist.gov/od/ds/mds2-3702/Figure%203-Residue%20heat.xlsx | Fig.3 잔류 반응열: nominal cure 후 실제 반응 완결 여부 검증에 우선 |
| https://data.nist.gov/od/ds/mds2-3702/Figure%204-FTIR%20spectra.xlsx | Fig.4 FTIR 스펙트럼: 화학 피크 변화 관측; 자동 가교율 매핑에는 개별 피크 교정 필요 |
| https://data.nist.gov/od/ds/ark:/88434/mds2-3702/Figure_5-Normalized_IR_absorbance.xlsx.sha256 | Fig.5 워크북의 체크섬 리소스; 실제 워크북은 catalog 링크에서 획득. 해시 검증 미수행 |
| https://data.nist.gov/od/ds/mds2-3702/Figure%206-Raman%20spectra.xlsx | Fig.6 Raman 스펙트럼, 별도 화학 관측 |
| https://data.nist.gov/od/ds/mds2-3702/Figure%207-Rheo-Raman%20data.xlsx | Fig.7 유변학-라만 병렬 관측, 반응 진척과 기계적 변화의 구별 |

[실증] NIST 논문 초록은 정해진 경화 일정을 거쳐도 특정 봉지재의 완전 경화가 보장되지 않음을 보고한다. 이는 오븐 출구를 α=1로 만드는 모델을 점검할 근거다. 수치 조건, 반응열 표 및 사용한 계측기의 확대불확도는 원문 PDF 접속이 제한되고 XLSX 내부를 읽지 못하여 이번 조사에서 not found. 논문 본문 전체를 읽었다고 주장하지 않는다. https://www.nist.gov/publications/advanced-characterization-cure-kinetics-liquid-encapsulant .

[제안] FTIR의 독립 관측은 반응 피크 면적 I_r와 기준 피크 I_ref가 선택되고 반응에 따른 비례성이 확인된 경우에 한해 α_IR=1−[(I_r/I_ref)_t/(I_r/I_ref)_0]으로 정의할 수 있다. I는 동일 스펙트럼 처리의 피크 면적, α_IR 무차원. 실제 피크 선택·기준선·광경로·흡수계수·유효 반응기 농도가 교정되지 않으면 이 식을 α_DSC와 일치시킬 수 없다. 이 식은 제안한 정규화 지표이며 NIST 데이터에서 이미 계산했다고 주장하지 않는다. 관련 관측 파일은 위 Fig.4–5.

### 3.4 D04 — NIST 계측 묶음: 수축, 응력, 물성, 열 분석

- Centellas, Romberg, Tao, Landauer, Schoch, Nguyen, Holmes, Stafford, Soles(2025), ECTC, https://doi.org/10.1109/ECTC51687.2025.00078 ; https://www.nist.gov/publications/advanced-metrology-suite-linking-residual-stress-fundamental-properties-thermoset .
- 데이터: Centellas 등, NIST Science Data Portal 2025, https://doi.org/10.18434/mds2-3698 ; https://data.nist.gov/od/id/mds2-3698 ; 공식 메타데이터 https://catalog.data.gov/dataset/data-for-advanced-metrology-suite-for-linking-residual-stress-to-fundamentalproperties-of- ; 권리 https://www.nist.gov/open/license .
- 획득: NIST 포털/CADRE, https://pages.nist.gov/CHIPS-AWACKSM-data/ 의 Data Dictionary 및 데이터 링크. 공개 포털 메타데이터 설명에 약 2.5 GB(대부분 압축된 DIC 이미지), CSV/XLSX/MAT와 그림 파일이 언급됨. 크기 설명의 보조 색인 https://www.nichedb.dev/i/63713123 ; 이번에 원본 바이트 수를 재검증하지 않았다.
- DSC, 유변, DIC, 증기 흡수, 응력 bench 관측을 한 재료 연구에서 다룬다. 이 자료는 변형 및 응력 어댑터의 후속 후보로 적합하지만 액상 금속 도장 전체의 열이력·용매 제거 증거가 아니다. 원문 공개 서지 및 PDF 텍스트 발췌: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 . 파일별 반복수, DSC 온도 불확도, DIC strain 분해능, 개별 제품 ID 연결 및 전체 오류표: not found.
- 논문과 데이터의 저자 목록이 다를 수 있으므로 각각의 서지를 인용한다. 대용량 DIC 자료를 경화율 단일 숫자 시험에 필수 다운로드로 만들지 말고, 먼저 데이터 사전으로 파일을 선별한다.

## 4. 다단 온도 이력/분포 검증 (c),(d)

### 4.1 D05 — Mikkelsen 등 FBG: 단계 순서가 기계적 결과에 미치는 영향

Mikkelsen, Jørgensen, Mortensen, Andersen(2023 자료, 2025 논문), Solids 6(1), 3, https://doi.org/10.3390/solids6010003 ; https://www.mdpi.com/2673-6497/6/1/3 . 데이터 Zenodo v1 https://zenodo.org/records/7868314 ; DOI https://doi.org/10.5281/zenodo.7868314 . 파일 목록과 CC BY 4.0 권리를 직접 확인. 104.7 MB 다운로드 묶음. 페이지 이용 통계의 data volume 수치는 누적량이므로 파일 합계로 해석하지 않는다.

| 실험 프로그램 ID (저장소 표기) | CSV 파일 | 파일 용량 |
|---|---|---:|
| 40L-80L | HFA01.csv | 9.5 MB |
| 40M-80L-a/b/c | HFA11.csv / HFA03.csv / HFA15.csv | 19.0 / 7.4 / 14.3 MB |
| 40S-80S | HFA05.csv | 4.4 MB |
| 50M-80L | HFA12.csv | 7.1 MB |
| 50M-80S-a 및 50M-80S-b | HFA06.csv / HFA09.csv | 5.1 / 8.1 MB |
| 50S-40M-80L | HFA14.csv | 6.2 MB |
| 50S-60M-80S | HFA07.csv | 6.6 MB |
| 50S-75S-80S | HFA08.csv | 9.1 MB |
| 50S-80L | HFA13.csv | 7.3 MB |

원문 파일명·용량·프로그램 매핑: https://zenodo.org/records/7868314 . 짧음/중간/김 구간의 정확한 분 단위 정의와 각 CSV 열 이름 및 센서 매핑은 논문/노트북을 다운로드해 확인한 뒤 사용해야 하며 이번 조사에서 not found. 이름만 보고 경화 시간 숫자를 채우지 않는다.

분석 노트북 Cure_Calculate.ipynb(365.8 kB, 저장소 MD5 45a5145ac384062e1bf8474fe960c239), Cure_Overview.ipynb(96.4 kB, MD5 6fee59736c0352055cc4e1797ad9a22f), HFA08.csv의 MD5 7362f81fe191658cf11faebf2b492ea3. 다운로드/Preview 및 Colab: https://zenodo.org/records/7868314 ; https://colab.research.google.com/drive/1WIwgN31PB45_DnIx82qc59GwLELfOcsx?usp=sharing . 저장소 라이선스 CC BY 4.0; 소스 코드에 별도 MIT 등의 라이선스가 있는지 not found. 이 보고서에서는 노트북을 실행하거나 원시 해시를 검산하지 않았다. 실행할 때 파일 경로와 의존성·Colab 외부 연결을 검토한다.

[실증] 논문은 구속/비구속 수지의 온도와 FBG 파장 및 변형을 다루며, 경화 시작부터의 파장 변화에 온도와 변형이 혼합되어 있음을 보여준다. §3의 40M80L 비교 Fig.3–5에서는 구속 해제 후 최종 경화 유발 변형률 −0.269%, 비구속 −0.592% 사례를 보고한다. 이는 각각 −2690, −5920 με(με=10⁻⁶ strain, 본 보고서 환산)이다. 약 3 GPa 강성으로 응력 약 8 MPa를 추정한 사례도 있지만 이는 직접 측정 변형과 모델 변환을 구별해야 한다. 구속 방식이 달라지면 경화 진행만으로 최종 변형을 결정할 수 없다는 근거다. 출처: https://doi.org/10.3390/solids6010003 .

원문 Eq.(5)의 비구속 최종 변형률 근사는 ε_CI≈ā(T−T_σ)+ε_ch, ε: 길이 변화/기준 길이(무차원), ā[K⁻¹] 완전경화 수지 평균 열팽창계수, T_σ[K] 하중전달이 시작되는 온도, ε_ch 화학수축의 변형률 기여. 하중전달 시점과 γ/α의 관계는 별도 재료 교정이 필요하다. FBG 파장 자체를 DSC의 α라고 해석하면 안 된다. 제품 온도 시계열, FBG 변형률 및 후경화의 순서 영향을 검증하는 데 유용하지만 유기용제 증발이나 실제 금속 도막 MEK 검증은 불가능하다. 실제 기기 교정성적서, 온도 보상 및 strain 확대불확도, 모든 profile에 대한 독립 DSC 종점 원자료의 동시 존재는 not found.

[제안] 기존 Zenodo 8113838과 연구진/재료 계열이 연결되어 있을 수 있으나 실험 ID·batch·수지 일치가 입증되기 전까지 서로의 계수를 자동 이식하지 않는다. 기존 보고서의 8113838은 이번에 새로 발견한 자료로 중복 계상하지 않는다. 비교 링크 https://zenodo.org/records/8113838 .

### 4.2 D06 — M21-IMA: 독립 계측된 열물성과 두꺼운 부품의 검증

- Kratz, Mesogitis(2018), University of Bristol Research Data Repository, M21-IMA Thermal Properties, https://doi.org/10.5523/bris.3utcijc5qldfl2j70blaey80vo ; 파일 목록 https://data.bris.ac.uk/data/dataset/3utcijc5qldfl2j70blaey80vo .
- Mesogitis, Kratz, Skordos(2019), Journal of Composite Materials 53(15), 2053–2064, https://doi.org/10.1177/0021998318818245 ; 대학 저자 수락 원문 https://research-information.bris.ac.uk/ws/files/178487108/M21_Heat_Transfer_Accepted_Manuscript.pdf .
- 다운로드 2.1 MiB ZIP. 라이선스: Non-Commercial Government Licence for public sector information. **상업용 시뮬레이터에 그대로 포함하는 권리를 추정하지 않는다.** 코드(SimpleCure의 MIT)와 원시 데이터의 권리를 분리한다. 직접 열기 502였으나 파일 목록 색인 및 대학 서지 확인: https://research-information.bris.ac.uk/en/datasets/m21-ima-thermal-properties/ . 워크북 sheet/행수, SHA-256 및 명시된 결측값은 not found.

| 원시/정리 파일(저장소 정확한 이름) | 시험 목적 |
|---|---|
| M21 Cure Kinetics Dataset.xlsx | 반응 ODE 및 여러 DSC 프로그램 |
| M21 Glass Transition Temperature Dataset.xlsx | Tg−α 관계 별도 측정 |
| M21 Specific Heat Capacity Dataset.xlsx | 열용량 모듈의 독립 교정 |
| M21-IMA Thermal Conductivity Dataset.xlsx | 두께 방향 열전달 계수 교정 |
| M21-IMA Autoclave Cure 24mm Thick Laminates.xlsx | 실제 부품 다점 온도 hold-out 후보 |
| readme.txt | 단위/실험 ID/전처리 확인 |

[실증] 원문 §2.2–2.4, Table 1: TA Q2000 MDSC에서 6–8 mg 수지 시편 사용, 비등온 조건별 5회, 등온 조건별 3회 반복. 승온률 1, 2, 5, 10°C/min, 등온 140–200°C(10°C 간격). Netzsch LFA427로 두께 방향 열전도 특성을 측정(140, 160, 180, 200°C, 조건별 2회). 저자들은 열분석 장비를 교정했고 승온률별 추가 교정했다고 기술했다. 정확한 교정 불확도 및 TC 등급은 not found. 이것은 DSC/LFA의 서로 다른 관측으로 교정하는 사례다. 출처: https://doi.org/10.1177/0021998318818245 ; 수락 원문 위 링크.

[실증] 이 재료의 Table 2는 두 화학 반응 항에 대한 이동성 제한 모델의 회귀계수를 보고한다. 아래는 다른 재료에 임의 전용하지 않는 계수 패키지의 예다.

$$
\dot\alpha=k_1(1-\alpha)^{n_1}+k_2\alpha^m(1-\alpha)^{n_2},
\quad k_i^{-1}=k_{iC}^{-1}+k_D^{-1},
\quad k_{iC}=A_i e^{-E_i/(RT)}.
$$
$$
k_D=A_D e^{-E_D/(RT)}e^{-b/f},\quad f=w(T-T_g)+g.
$$

k_i,k_iC,k_D[s⁻¹], A_i,A_D[s⁻¹], E[J/mol], T,T_g[K], f,b,g 무차원, w[K⁻¹], 반응차수 무차원. f 양의 적용 범위에서만 식을 쓰고 다른 조건의 물리적 의미를 확인한다. 같은 식이 후속 논문의 Appendix A4에도 재기술되어 있다: https://doi.org/10.1177/00219983221145506 .

| 계수 | M21 원문 Table 2 |
|---|---:|
| A₁, A₂ [s⁻¹] | 420615, 57440 |
| E₁, E₂ [J/mol] | 78890, 68978 |
| A_D [s⁻¹], E_D [J/mol] | 2.6×10²⁰, 87455.74 |
| m, n₁, n₂ | 0.6, 0.8, 3.2 |
| b, w[K⁻¹], g | 1.98, 0.000165, 0.058235 |
| Tg₀, Tg∞ [°C], λ | 1.5, 194, 0.67 (원문 §4.1.2) |

Tg(α)=Tg₀+(Tg∞−Tg₀)λα/[1−(1−λ)α]. 위 수치/식 출처: https://doi.org/10.1177/0021998318818245 ; https://research-information.bris.ac.uk/ws/files/178487108/M21_Heat_Transfer_Accepted_Manuscript.pdf . PDF 텍스트로 표를 확인했고 스크린샷 cache miss로 원본 표 이미지는 재확인하지 못했다. E_D는 경화 반응에서의 이동성 제한을 표현하는 활성화에너지이지 용매의 분자 확산계수 D[m²/s]가 아니다. 회귀 공분산/독립 추정의 표준오차는 not found. 논문은 195°C 위 부근의 상변화 관련 열신호를 모델이 놓치며, 190°C 이상 등온의 초기 변환 정보가 계측 평형 지연으로 손실될 수 있다고 보고한다(§4.1.1). 따라서 단순화된 모델의 실패를 파일 내 곡선으로 확인할 수 있는 좋은 사례다.

제품 측정의 핵심: 130 ply, 100×100 mm, 경화 후 두께 24.3 mm IMA/M21 적층판, K형 열전대의 두께 위치별 분포, 700 kPa 가압 및 −20 kPa vacuum을 유지. 600×600×8 mm 알루미늄 지그. 원문 §2.4와 Fig.1, Fig.8–9. 아래 두 온도 프로그램은 공기/장치 프로그램이지 내부 제품 T(t)가 아니다.

| 프로그램 | 입력 열 이력(원문 명목값) | 논문에서 보고한 관측 |
|---|---|---|
| cycle 1 | 2 K/min으로 180°C, 2 h 유지, 2 K/min으로 40°C 냉각 | 6 mm 위치 약 9.2 K, 12/18 mm 위치 약 14.2/14.5 K의 overshoot |
| cycle 2 | 1 K/min으로 150°C, 3 h 유지, 1 K/min으로 180°C, 2 h 유지, 2 K/min으로 40°C 냉각 | overshoot 약 5–6 K |
| 열 경계 | 별도 steel rod 실험으로 상·하 측 h=138,142 W/(m²·K) | 해당 autoclave, 700 kPa에서의 측정 추정값 |

출처: https://doi.org/10.1177/0021998318818245 ; 원문 §2.4 및 §4.1.5, Fig.1,8,9. 수치들은 논문의 실험 보고값, 본 연구의 재실행값 아님. 상세 원시 온도 곡선 위치는 Autoclave Cure 워크북으로 식별되었으나 열전대별 컬럼·샘플 주기·장비 오차·온도 교정성적서는 not found.

[제안] 열전달계수의 원문 식(3)을 재사용할 수 있다.
$$
h=\frac{\rho_s c_{p,s}V(dT_s/dt)}{A(T_a-T_s)}.
$$
ρ_s[kg/m³], c_p,s[J/(kg·K)], V[m³], A[m²], T_s 중심 온도, T_a 주변 온도, h[W/(m²·K)]. 분모가 0에 가까울 때 기울기 잡음이 확대된다. 실제 열전달 추정은 온도 차가 충분하며 steel rod가 집중 노드로 적합한 구간에 제한한다. 출처: https://doi.org/10.1177/0021998318818245 .

이 자료의 가치: 별도 열물성 실험으로 학습한 모델의 부품 온도 예측을 검사할 수 있다. 이 자료의 한계: autoclave 압력·복합재 이방성·지그의 조건이 열풍 금속 도장과 다르며, Fig.8–9의 부품 내부 온도와 동일 부품에서 직접 측정한 국소 α의 공개 동시 표는 not found. 저자의 온도 일치가 α의 독립 정확도를 입증한다는 과잉 해석을 하지 않는다. 논문 모델의 일부 계수는 온도/α에 대한 회귀이므로 모두 독립 직접 측정된 상수라는 표현도 피한다.

### 4.3 D07 — 후경화 조건별 물성 자료

Tamayo-Aguilar, Guerrero, Pontón, Guamán(2025), Data in Brief 63, 112109, https://doi.org/10.1016/j.dib.2025.112109 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12528924/ . 자료: Mendeley Data v1(2025-07-11), https://doi.org/10.17632/bypjxzm3fn.1 ; https://data.mendeley.com/datasets/bypjxzm3fn/1 . 라이선스 CC BY 4.0, Download All. 공개 레코드의 상세 파일 용량·파일 수·시트는 직접 확인되지 않아 not found.

[실증] Epon 828(DGEBA)/Epikure 3223(DETA) 조합을 상온 경화 후 80, 100, 120°C로 후경화. 완전 경화의 Tg 약 153°C보다 낮은 세 프로그램을 비교한다. DSC, TGA, TMA, DMA와 굽힘시험이 포함된다. 정확한 실제 제품 T(t), 후경화 길이, 층 두께, 배합비, 표/그림별 계측 불확도 및 다운로드 파일 행수는 이 조사에서 not found(출판사 403, PMC 직접 열기 CAPTCHA; 레코드와 서지/초록을 확인). 이 자료는 동일 화학의 후경화 이력에 따른 물성 차이와 불완전 경화 관측의 보조 판 후보이나, 모든 관측을 α 한 개로 환원하는 증거는 아니다. 출처: 위 데이터·논문.

## 5. 용매 제거와 금속 도료 품질의 독립 검증 (c),(d)

### 5.1 D08 — PVA 수용액의 질량 손실 공개 시계열

Huisman(2022), University of Edinburgh DataShare, https://doi.org/10.7488/ds/3790 ; 원시 레코드 https://datashare.ed.ac.uk/items/68ae99b8-76e4-4c37-a5b4-0780e4b40284 ; 상세 권리/MD5 https://datashare.ed.ac.uk/items/68ae99b8-76e4-4c37-a5b4-0780e4b40284/full . CC BY 4.0. 동반 논문 Huisman, Digard, Poon, Titmuss(2023), Physical Review Letters 131, 248102, https://doi.org/10.1103/PhysRevLett.131.248102 ; 초록/원문 https://pubmed.ncbi.nlm.nih.gov/38181132/ ; https://arxiv.org/abs/2211.16954 . 저장소의 파일 목록·라이선스 색인은 확인했지만 원시 TSV를 내려받지는 않았다.

| 파일 | RH(%) | 용량 |
|---|---:|---:|
| Mass_loss_data_RH25.tsv | 25 | 486.66 KB |
| Mass_loss_data_RH50.tsv | 50 | 490.79 KB |
| Mass_loss_data_RH60.tsv | 60 | 518.8 KB |
| Mass_loss_data_RH70.tsv | 70 | 493.32 KB |
| Mass_loss_data_RH80.tsv | 80 | 475.85 KB |
| Mass_loss_data_RH90.tsv | 90 | 490.38 KB |
| img_000000000_Default_0001.tif | — | 3.01 MB |

TSV 열 2개, 시간[min], 질량 측정[g]. 저장소는 1 wt% PVA/물 혼합물의 일방향 증발을 다룬다고 설명한다. 예: RH25의 저장소 MD5 8161f437b643ecf5720d0471744ac125, RH80의 MD5 0ebee2bf7350b4fd04f8f2b6e86fdd2b. 출처: 데이터 상세 페이지 위 링크. 실제 tare/시료 초기 질량·면적, 저울 분해능, 온도 교정 및 각 파일의 기기 불확도, 막 두께는 이번 조사에서 not found. 측정값이 잔여 질량인지 누적 손실인지 헤더·단조방향·실험설명으로 확인한 후만 변환한다.

[실증/한계] open-ended capillary의 실험에서 RH 약 80%까지 증발이 습도에 둔감했고 그 이상에서 둔화한다는 결과를 보고했다. 고분자 농축층/겔 표면의 설명은 물질전달 모델의 실패 조건이다. 후속 Huisman, Poon, Warren, Titmuss, Marenduzzo(2025), Soft Matter 21, 1508–1515는 확산 지배 증발과 다른 상태를 phase-field 계산으로 비교한다. https://doi.org/10.1103/PhysRevLett.131.248102 ; https://doi.org/10.1039/D4SM01215A . 이 현상에 대한 이론적 해석은 연구의 범위이며, 오븐의 유기용제 도막도 RH 80%까지 동일하다고 주장하지 않는다.

[제안] 건조 ODE 후보: 외부 경계 지배 모델 J∝(1−RH)와 확산 지배 후보 ΔM=B√(t−t₀)를 구분하여 같은 학습 파일에서 각각 적합한 뒤 별도 RH 파일에 예측한다. 관측은 ΔM[g] 및 J를 계산할 수 있을 때만 면적당 질량손실. D[m²/s], k_g[m/s] 및 실제 도장 공정에서의 k_eff[s⁻¹]를 분리할 독립 계측은 D08만으로 충분하지 않다. 배터리 전극 건조에서도 PVA capillary 자료를 소재 계수로 전용하지 않는다. 직접 유기용제 함유 반응성 도막의 D(T,s,α)·k_g·두께·실제 T(t) 및 동시 가교 자료가 전부 공개된 독립 원시 데이터셋: not found.

### 5.2 D09 — PMT와 MEK 실제 실패 횟수: 금속 코팅의 추가 공개 표

Daraskevich, Lewarchik, Slawikowski, McCann, BASF, EP1335945B1(2013, 등록 특허), https://patents.google.com/patent/EP1335945B1/en . 미국 대응 공개 예: https://patents.justia.com/patent/6602552 . 두 문헌은 동일 특허계열의 데이터일 수 있어 독립 검증 두 건으로 계산하지 않는다. HTML Table 2(Physical Properties of Control and Ex. 1) 및 각주에서 PMT, dwell(peak metal temperature에 노출된 시간), rubs to fail을 확인했다.

| PMT | dwell(s) | Control MEK double rubs to fail | Ex.1 MEK double rubs to fail |
|---|---:|---:|---:|
| 232°C (450°F) | 25 | 100 | 135 |
| 232°C | 15 | 80 | 123 |
| 232°C | 9 | 60 | 115 |
| 232°C | 7 | 40 | 92 |
| 400°F (약 204.4°C, 환산) | 23 | not found | 130 |
| 400°F | 15 | not found | 125 |
| 400°F | 9 | not found | 109 |
| 400°F | 7 | not found | 92 |
| 177°C (350°F) | 21 | not found | 125 |
| 177°C | 15 | not found | 112 |
| 177°C | 9 | not found | 108 |
| 177°C | 7 | not found | 75 |

원문 https://patents.google.com/patent/EP1335945B1/en 의 Table 2와 미국 대응 문서 표를 참고해 재구성. EP HTML에서는 400°F를 20.5°C로 표기하는 명백한 단위 모순이 보인다. 원본 표기 그대로 보존하고 수치 계산용 필드에는 400°F → (400−32)×5/9=204.44°C의 변환값을 별도 넣는다. 원본 PDF 표의 OCR/전사 오류인지 여부는 not found. 또한 각주가 Ex.1을 발명의 범위에 속하지 않는다고 표시한다는 점을 보존한다. 표의 "--"는 측정 결손이지 0회 실패가 아니다.

[한계] 공개 특허 표는 독립 동료평가 실험 자료가 아니다. 12조건의 온도·시간 셀을 가진 표이고 일부 조성 결과가 결손된다. 데이터 파일 크기·원시 시험 CSV·반복수·실제 T(t)·열전대/문지름 장치의 불확도·동일 제품의 잔류용매 및 α: not found. 공개 열람 가능하나 원시 데이터의 별도 자유 이용 라이선스도 not found. 특허 실시예를 공정 권리의 자유실시 또는 품질 보증으로 해석하지 않는다.

[제안] 이 표는 실제 금속 도장 검증의 낮은 등급 판(PMT,dwell,recipe → rub_count)에만 사용한다. 232°C의 동일 PMT에서도 dwell 및 배합 차이로 결과가 다르므로 PMT 하나와 universal rub→α 변환이 불충분하다. α 모델의 검증은 DSC, rub 모델의 검증은 rub라는 독립 관측에 맡긴다. 근거: 해당 특허 표 및 ASTM D5402 https://store.astm.org/standards/d5402 . 공급사 기준 N_spec을 지정한 경우 실제 합격=I(N_fail≥N_spec) 등 종료 규칙을 명시한다. >100과 같이 우측 검열된 자료는 100회에 실패했다고 치환하지 않는다.

### 5.3 계수·범위의 재사용 판정

| 계수 종류 | 새 증거에서 확인된 범위/값 | 금지되는 해석 |
|---|---|---|
| E | EP5089 99.72 kJ/mol 평균, M21 두 화학항 78.890/68.978 kJ/mol | 재료를 섞은 최솟값~최댓값을 모든 도료의 공정 허용범위로 간주. https://doi.org/10.1016/j.ijadhadh.2021.102844 ; https://doi.org/10.1177/0021998318818245 |
| M21 후기 제한 E_D | 87.45574 kJ/mol, Table 2 | 용매 확산 D 또는 E_D,solvent로 전용 금지. https://doi.org/10.1177/0021998318818245 |
| h | M21 autoclave 상/하 138/142 W/(m²·K) | 일반 오븐 대류계수 범위로 전용 금지; 실제 경계/가압 조건 명기. https://doi.org/10.1177/0021998318818245 |
| H_tot | EP5089 약 185 J/g(논문의 정규화 배합 질량 기준) | 수지 순수분과 복합재 전체의 질량 분모를 혼동하지 말 것. https://doi.org/10.1016/j.ijadhadh.2021.102844 |
| k_eff, D, k_g, solvent activity | 신규 직접 적용 가능 숫자 범위 not found | PVA 모세관의 질량 감소나 M21의 경화 이동성 파라미터를 금속 도장 D로 입력하지 말 것. https://doi.org/10.7488/ds/3790 ; https://doi.org/10.1177/0021998318818245 |
| 온도·두께·체류 | D01의 DSC 프로그램 및 D06 적층판 24.3 mm, D09 177/232°C 및 초 단위 dwell | 교정 프로그램의 범위를 산업별 허용 온도나 안전 온도로 자동 사용 금지. 위 D01/D06/D09 원문 |
| 실제 동시 용매-가교 결합계수/공분산 | not found | 두 출력의 한 종점만으로 모든 매개변수를 결정하지 말 것 |

## 6. 오픈소스·재현 패키지·비교기

[제안] open source 코드는 수치 구현을 비교하거나 전처리의 기준선을 만들기 위한 자료이지, 실제 제품 실험을 대신하는 진실값이 아니다. 각 도구의 저자·릴리스/commit·라이선스·데이터 라이선스를 나눠 기록한다.

| 자료 / 저자·연도·배포처 | 얻는 방법·라이선스·규모 | 검증 대상 및 결함/한계 |
|---|---|---|
| SimpleCure, National Composites Centre / University of Bristol, 웹 문서(연도 not found) | https://bristolcompositesinstitute.github.io/simplecure/ ; MIT로 안내. bci-github@bristol.ac.uk에 접근 요청(연락 허용 조건). Autoclave/Infusion/Oven/RTM 4개 XLSM 및 UserGuide/Tutorial 2개 PDF. 개별 용량과 commit not found | 1D 열경화, 최고 온도 및 경화시간의 독립 계산 비교기 후보. 공개 즉시 clone 가능한 repo가 아님. 실행·매크로 보안 검토 및 모델별 라이선스 확인 필요. M21 원시 데이터의 비상업권은 MIT 소프트웨어와 별개. 실측 결과에 대한 독립 정확도 인증/용매 제거 모델 not found |
| Mikkelsen 등(2023/2025) Cure_Calculate / Cure_Overview | https://zenodo.org/records/7868314 ; CC BY 4.0 레코드, 2 ipynb, 합 약 462.2 kB(표시값 합계) | 실험 ID·온도/FBG 분석 재현의 우선 도구. 환경 잠금, 실행 성공 여부 및 코드 별도 라이선스 not found; 종점 α가 독립 DSC 실측인지 모델에서 계산됐는지 구분 |
| Pablo Peitsch, Pkynetics(2026), GitHub | https://github.com/PPeitsch/pkynetics ; MIT, pip install pkynetics, README Python≥3.10, 예제/테스트/소스. 원시 checkout 크기 not found | DSC/TGA 입력, Kissinger, Friedman, KAS, OFW 분석 전처리 후보. 작성자 검증 장부 https://github.com/PPeitsch/pkynetics/blob/main/validation.yaml 에 DSC baseline/peak/열 이벤트와 여러 kinetics 방법의 상태 pending이 기재됨. 알고리즘 지원과 검증 완료를 구별. synthetic test를 물리 실험으로 세지 않는다. 우리 코드와 독립성이 없는 동일 수식/동일 라이브러리 교차비교는 보조 검증 |
| Paul Nobrega, akts, GitHub(출판연도 not found) | https://github.com/PaulNobrega/akts ; MIT, Examples/DSC, Examples/TGA, Examples/Isothermal, tests; 배포 용량·데이터별 권리 not found | Arrhenius 모델 적합·열이력 분석 후보. 동일 이름의 타 상용 제품과 구분. 저자 README의 예시 및 기능 주장 확인, 실제 경화 곡선 재현 및 독립 검증 not found |
| UW Composites Analysis, Navid Zobeiry(2026), University of Washington | https://composites.uw.edu/analysis/cure-simulation.html ; 소프트웨어 MIT, 교육내용 CC BY 4.0이라는 사이트 표기. 무료 웹 도구, 코드 패키지 용량 not found | 두께 방향 열전도·반응열·다단 온도 조건의 1D 비교. 교육용 단순 모델로 설계 인증용 아님(사이트 명시). 실제 액상 도막 용매 제거 및 우리 소재의 계수 적합 검증 not found |
| wedyer9, Curekinetics(2025), GitHub | https://github.com/wedyer9/Curekinetics ; MIT 표시, 공개 저장소의 DSC 경화 분석 소개. 저장소 파일에 LICENSE가 있고 이번 색인에서 1 commit 확인. 실제 코드/데이터 배포량 not found | 제목상 등온/비등온 DSC 경화 계산을 목표로 함. 충분한 실행 가능한 구현·문헌 재현·실험 데이터의 존재는 not found. MIT 라이선스만으로 실용 비교기로 승격하지 않음 |

[한계] 공개 자동차 오븐 경화/잔류용매/MEK 예측에 대한 표준화된 open competition(공식 순위, 통일된 train/test, acceptance metric을 갖춘 대회), 동일 제품군의 공개 blind benchmark challenge: not found. 이 주제에 일반 공정 데이터나 ML 최적화 예제의 리더보드를 억지로 연결하지 않았다. 비교 도구의 속도·정확도를 이번에 실행 측정하지 않았다.

[제안] 수치 비교기는 solver version, tolerances, machine/OS, unit conversions, initial state, input knot handling, deterministic replay를 동결한다. 공개 교육용 비교기의 동일 결과는 코드 수치 일관성 검증(verification)이지 계측 검증(validation)이 아니다.

## 7. 사전등록 가능한 hold-out 및 오류/불확도 계약 (e)

### 7.1 서로 다른 검증 판의 입력과 출력

아래는 새로 설계한 시험 계약이다. 이미 논문에 그림이 공개된 결과를 봤으므로 논문의 기존 판은 재현 시험이고 진짜 새로운 blind test라 할 수 없다. 저장소의 원시 응답 파일을 별도 검증자가 가리거나 신규 계측해야 한다. 학습에 테스트 곡선의 종점·H_tot·불확도를 유출하지 않는다.

| 판 ID / 우선순위 | 동결 입력·교정/제외 단위 | 예측 관측·오차 단위 및 분모 | 근거/결손 |
|---|---|---|---|
| B01 P0 DSC curve hold-out | EP5089 0.5/1/2 K/min 전체 실험을 교정하고 5 K/min 전체를 미사용으로 보관. 시작 −40°C, 명목 5 K/min→250°C; 실제 sample T(t)가 XLSX에 있으면 그것을 사용하고 아니면 명목값으로 표시. α₀는 conditioning을 포함한 사전 정의 | q_r[W/g], α 절대/pp, peak time[s], peak temperature[K]. 파일 내 실제 유효 time-pair N. 최종 잔류열은 후속 잔류 DSC 측정이 있을 때만 별도 검증 | https://data.mendeley.com/datasets/tt87pfzkkg/1 ; https://doi.org/10.1016/j.ijadhadh.2021.102844 . 시트 검사·예측 실행·결과 not found. 논문 계수를 그대로 사용한 5 K/min은 학습 데이터 재현에 불과하므로 반드시 재적합 |
| B02 P0 DSC extrapolation | 논문 저자가 분리한 10/20 K/min 및 140/160°C 등온. 전체 추가 곡선 원시 데이터가 실제로 제공되는 경우만 실행 | α(t), q_r, onset/peak 및 잔류열; 논문 Fig.7–8은 재현 목표 | https://doi.org/10.1016/j.ijadhadh.2021.102844 . 추가 파일 존재 not found; 도표에서 눈대중 수치 추출 금지 |
| B03 P0 진짜 다단 온도/변형률 | FBG HFA08(50S-75S-80S) 전체 profile 제외. HFA07 등 다른 프로파일에만 물성/수축 모델 교정. HFA08 입력으로 실제 수지 T(t), 구속 조건, 시간 및 초기 상태만 공개. 구간 정확한 시간은 노트북/원시 열을 검증해 확정 | FBG 보상 후 ε(t)[με], 최종 ε[με], 열이력 T[K]는 입력 재생이면 별도 출력 검증 제외; 하중전달 시점[s]은 정의 동결. α 실측 동시 존재가 확인되지 않으면 α는 보조 예측으로만 표시 | https://zenodo.org/records/7868314 ; https://doi.org/10.3390/solids6010003 . 파일 열, 실측 α, 실제 시험 결과 not found |
| B04 P1 온도 분포 | M21 DSC/Tg/cp/k 워크북 및 cycle 1의 별도 경계 계측으로 모델 동결, cycle 2 전체 부품 T 측정을 hold-out. 1 K/min→150°C 3h→1 K/min→180°C 2h→2 K/min→40°C, 24.3 mm, 700 kPa 및 별도 지그/대류 조건. h가 cycle 2 온도 관측에서 적합된 값이면 누출 표시 | 각 열전대 T_i(t)[K], 최대 overshoot[K], 최대 내부 ΔT[K], peak timing[s], N은 센서별 유효 시간쌍; α의 직접 검증은 불가하면 not found | https://data.bris.ac.uk/data/dataset/3utcijc5qldfl2j70blaey80vo ; https://doi.org/10.1177/0021998318818245 . 비상업권, 권리 확인 전 상용 번들 금지; 실제 재계산 not found |
| B05 P1 용매 확산 반증 | PVA RH25/50/60/70 자료로 각 후보 건조식 학습, RH80/90 전체 파일 제외. 초기 질량/tare/geometry/온도/시간을 입력으로 동결. α 모델은 비활성화 | ΔM[g], 필요 시 mg/g dry, 시계열 RMSE; RH별 독립 곡선 비교. 1−RH 의존 예측과 확산 지배 모델의 차이를 분리 | https://doi.org/10.7488/ds/3790 ; https://doi.org/10.1103/PhysRevLett.131.248102 . 실제 결과 not found |
| B06 P0 잔류열/화학 교차 | NIST Fig.1/2의 실험별 ID를 파악하고 전체 열 프로그램 단위로 학습 분리, Fig.3의 별도 cure schedule 잔류열과 Fig.4–5의 FTIR을 입력과 관측으로 나눠 hold-out. 정확한 입력 schedule은 원문/파일 확인이 선행 조건 | H_res[J/g 동일 질량기준], α[pp], 미리 정의한 IR ratio[무차원], 개별 실험 수 N. 같은 신호의 파생량은 별도 독립 검증수로 중복하지 않음 | https://catalog.data.gov/dataset/advanced-characterization-of-the-cure-kinetics-of-a-liquid-encapsulant ; https://doi.org/10.1109/ECTC51687.2025.00303 . 정확한 프로그램과 원시열 확인 not found |
| B07 P2 MEK quality | EP1335945B1 Table 2의 232°C 자료만 교정하여 별도 177°C dwell 셀 전체 hold-out(이미 공개된 표의 재현). 400°F 행은 원본 온도 표기 오류를 별도 기록. 동일 조성만 비교 | rubs to fail[double rubs], 절대 횟수오차 또는 N_spec 기준 false-pass. 전체 T(t) 부재라 경화 kinetics 검증으로 인정하지 않음 | https://patents.google.com/patent/EP1335945B1/en ; https://store.astm.org/standards/d5402 . 실제 예측·검증 not found |
| B08 필수 신규 통합 시험 | 같은 실제 액상 도료 배합·두께·기재를 사용, 일정 속도와 정지 포함 서로 다른 3구간 열프로그램을 준비. 제품·동반시편의 위치별 실제 T, 전력/가스, 배기, 질량·초기 조성, 구간별 시료 ID를 공개. 별도 신규 lot 및 열프로그램은 반응물성 교정에 미사용 | 제품/구간별 residual solvent mg/g dry, DSC H_res J/g, 독립 화학/MEK, T[K], 에너지 kWh/제품. 동일 ID 연결 및 계측 불확도. | https://doi.org/10.1007/s11998-010-9246-5 ; https://store.astm.org/standards/d5402 ; https://doi.org/10.1109/ECTC51687.2025.00303 . 완전 공개 통합 자료와 신규 실험 결과 not found |

B01의 명목 입력은 수학적으로 t=60(T_C+40)/5 [s] (−40≤T_C≤250), 총 승온 3480 s. conditioning 5 min은 별도 초기 상태 경계로 두고 실제 로그를 우선한다. 이는 논문 승온률에서 유도한 프로그램이며 실제 센서 측정이 아니다. HFA08 등 명목 프로그램 ID를 실제 열이력으로 대체하는 것은 금지한다.

### 7.2 예측 오차 정의 및 acceptance tolerance

[제안] 모든 관측 y_i와 예측 yhat_i가 동일 단위와 기준으로 짝지어졌을 때,

$$
e_i=\hat y_i-y_i,\quad {\rm MAE}=N^{-1}\sum|e_i|,\quad
{\rm RMSE}=\sqrt{N^{-1}\sum e_i^2},\quad {\rm bias}=N^{-1}\sum e_i.
$$

N은 사전 등록된 유효 쌍 개수. RMSE를 온도·α·잔류 용매 등 서로 다른 단위로 합산하지 않는다. 불규칙 시간 간격의 시계열에서는 RMSE_t=√(ΣΔt_i e_i²/ΣΔt_i). 제품 독립 반복수 n과 시간 샘플 수 N을 구분하고, 여러 시편을 한 곡선처럼 이어 붙이지 않는다. α 절대오차에 100을 곱하면 percentage point(pp)다. DSC의 H_tot=185 J/g일 때 1 pp는 1.85 J/g(대응 환산값이며 별도 실측 독립 증거 아님). 출처: 관측량 정의 https://doi.org/10.1016/j.ijadhadh.2021.102844 ; https://store.astm.org/e2160-23.html .

[제안] MEK의 false-pass=실제 불합격인데 모델이 합격으로 예측한 수 / 실제 불합격 수. 분모가 0이면 not applicable. censoring은 관측 종료 규칙을 따르고, 횟수 부족은 결측으로 둔다. 출처: https://store.astm.org/standards/d5402 ; https://patents.google.com/patent/EP1335945B1/en .

[확립/제안] 불확도 전파는 JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E 를 참고한다. DSC 종점 α=1−H_res/H_tot이면 1차 전파는
$$
u^2(\alpha)=u^2(H_{\rm res})/H_{\rm tot}^2+
H_{\rm res}^2u^2(H_{\rm tot})/H_{\rm tot}^4-
2H_{\rm res}\operatorname{Cov}(H_{\rm res},H_{\rm tot})/H_{\rm tot}^3.
$$
u는 표준불확도, H[J/g], Cov[(J/g)²]. Arrhenius k의 온도 감도는 ∂ln k/∂T=E/(RT²) [K⁻¹]. 이 미분식은 위 Arrhenius 관계의 유도이다. Agha의 E=99.72 kJ/mol을 175°C(448.15 K)에 대입하면 약 0.0597 K⁻¹(산술값)이므로 1 K 입력 오차가 작은 변화 근사에서 k에 약 6% 영향을 준다. 이는 경화율 α의 오차가 6 pp라는 뜻이 아니다. 출처: 계수 https://doi.org/10.1016/j.ijadhadh.2021.102844 ; 불확도 지침 위 GUM.

[한계] 공개 자료마다 기기의 모델·교정 여부는 일부 확인했으나 실제 부착 열전대/DSC/저울/FBG 및 검사 반복성의 교정성적서를 모두 얻지 못했다(not found). 제조사 정밀도·공차를 사용하더라도 부착/위치·열지연, 기준선, 반복 lot, 재료 불균일, 시간 정렬 불확도를 추가한다. 제품 요구가 없는 현재 단계에서 공인 출하 허용오차를 설정할 근거는 not found.

[제안] 결과를 보기 전에 다음을 잠근다. ① 적용 목적(화면/공정 계획/제어/출하), ② 실제 사양의 여유와 모델 오차 배정 δ_use, ③ 측정·입력 전파·수치오차의 불확도 예산 U_e 및 포함인자, ④ 비교 관측·실험 단위·결측 정책 및 판정규칙. 보수적 예시 판정 |e|+U_e≤δ_use. 시계열에서는 사전 정의한 RMSE 기준 및 위험한 최대오차 기준을 별도로 잠근다. 이 규칙은 본 보고서의 검증 설계이며 GUM이 이 수식을 의무화한다는 뜻은 아니다.

| 비출하용 예시 계약(설계값, 문헌 합격선 아님) | 사전 선택 이유/검증 |
|---|---|
| B01 α RMSE≤2 pp, 최종 α 절대오차 + 확대불확도≤3 pp | 초기 모델 후보 비교용. 실제 제품 허용 편차를 받은 뒤 시험 전에 교체. H_tot 185 J/g의 3 pp는 5.55 J/g 환산 |
| B04 각 온도 센서 RMSE≤2 K, peak 오차+U≤3 K | 온도장 해상도 후보 비교용. 열전대 계측 예산이 이보다 크면 미판정 |
| B03 최종 변형률 오차+U≤500 με | 예시 공정 계획 기준. 실제 수지의 잔류응력 허용을 대신하지 않음 |
| B05 질량손실 RMSE≤사전 선택한 초기 용매 질량의 2% | 절대 질량 tolerance는 0.02 M_solvent,0 [g]. 질량/tare 확보가 선행이며 불가하면 not found |
| B07 제품별 MEK 합격횟수 N_spec | 보편 N_spec not found. 사용처가 정하기 전 단순 횟수오차만 비교 |
| 수치 검증 | Δt를 절반으로 줄여 final α 차≤0.001 및 각 물리량의 수치오차 예산 충족. 물리 정확도 합격과 분리 |

위 수치들은 이번에 사용자 제품 사양이 주어지지 않아 작성자가 설정한 예시로, 공개 결과를 보고 사후에 통과하도록 정한 산업 허용오차가 아니다. 실제 blind 판정 계약은 제품 요구 및 계측 불확도에 따라 사전에 교체해야 한다. 신규 시험 결과와 실제 합격률: not found.

## 8. 실행 시 수집/재현 절차 및 엔진 도입

[제안] 자료를 복사할 때 다음 manifest를 저장한다. 데이터 권리와 코드 권리는 별도 필드다. 링크된 저작물의 원시 수치를 대량 복제하지 않고 외부 출처 링크/허용 범위의 관측 요약만 저장한다.

~~~yaml
dataset_id: M129-D01
doi: 10.17632/tt87pfzkkg.1
source_url: https://data.mendeley.com/datasets/tt87pfzkkg/1
version: 1
license_data: CC-BY-4.0
license_code: not_found
raw_filename: Henkel EP5089-DSC Data.xlsx
raw_sha256: not_found
material_id: EP5089_exact_grade_and_batch_to_confirm
temperature_kind: actual_sample_or_program_to_confirm
mass_basis: per_gram_of_adhesive_to_confirm_from_raw_header
time_unit: to_confirm
observation: DSC_heat_flow
instrument_calibration: not_found
fit_groups: [ramp_0p5, ramp_1, ramp_2]
heldout_groups: [ramp_5]
quality_status: metadata_verified_raw_uninspected
~~~

[제안] 해당 데이터 모델에서 필수 검사:
1. 데이터 취득 직후 원본 SHA-256과 라이선스 사본/날짜, 출처 및 버전을 고정. NIST checksum이나 Zenodo MD5는 저장소 메타데이터와 일치하는지 확인.
2. 기기 내보내기 파일의 온도(°C/K), 시간(min/s), 열유속(mW/W/g), 질량(mg/g), 반복 ID 및 결측/중복 timestamp를 명시적으로 변환한다. 반응열 정규화 시료 질량과 수지 질량의 분모를 구별.
3. 보간과 기준선 처리의 코드를 학습 전에 고정. 불완전 경화 곡선의 종점으로 재정규화하지 않으며 실험 전체를 분할한다.
4. 공개 재현 판과 신규 blind 판에 서로 다른 test_id를 부여. model hash, parameter hash, raw hash, run seed(해당 시), physical timestep, input history, output uncertainty, 오류 단위와 합격기준을 같이 보관.
5. 모델의 재료/두께/온도/가열률/배기 영역을 측정 조합으로 저장하고 범위 밖을 out_of_domain으로 표시한다. 특히 M21의 상변화 열신호, EP5089의 변환율별 E 변화, D08의 습도 무감각 구간, D09의 온도 오기재 및 검열/결측은 자동 통과가 아니라 조사 필요 상태로 저장.
6. 권리 확인: CC BY 자료의 저자/DOI/라이선스/변경 내용을 표시. NIST는 명시된 권리 조건을 확인. Bristol 비상업 자료는 상업 배포 번들에서 제외하고 별도 허가를 검토. 특허 공개 표는 데이터 라이선스 not found로 관리.

### 8.1 수학적 단위 테스트의 예(실험 데이터가 아님)

[제안] 다음은 실제 자료가 아직 다운로드되지 않아도 상태 보존과 차분 검산에 사용할 수 있는 자체 synthetic 판이다. 초기 s=0.2 kg/kg dry, s_eq=0, k_eff=0.01 s⁻¹; 30 s 경과하면 s=0.2 exp(−0.3)≈0.148163644 kg/kg dry. 초기 α=0.1, 단일 1차 k=0.002 s⁻¹의 가상 조건에서 30 s 후 α=1−0.9 exp(−0.06)≈0.15241192. 두 상태가 서로 독립이며, 10 s + 20 s 계산 또는 30 s 통합 계산이 동일해야 한다. 가상의 k는 공개 실측 계수가 아니다. 상태 저장/복원 및 단위 테스트만 확인한다. 사용 식의 근거: §2의 수학적 유도, 관측/모델의 배경 https://doi.org/10.1007/s11998-010-9246-5 ; https://doi.org/10.1016/j.ijadhadh.2021.102844 .

### 8.2 검증 계층의 도입 순서

- V0 수치/보존: 단일 단계의 지수식 및 상태 저장·복원, 프로그램 경계의 실제 물리시간을 검증. 공개 코드 교차비교는 수치 증거만 인정.
- V1 화학/건조 독립: D01 DSC와 D08 용매 제거로 각 어댑터의 입력·관측·오차 단위 확인. EP5089은 무용제이므로 동시 증발 모델을 검증하지 못함.
- V2 열 이력: D05 다단 이력과 D06 두께 분포. T(t) 입력 모드와 열모델 예측 모드의 점수 분리. D06의 비상업 라이선스에 유의.
- V3 품질 및 후기 현상: D03 잔류열/분광, D07 후경화별 물성, D04/D05 수축/응력, D09 rub 관측. 단순 α가 제품 품질을 충분히 대표한다는 가설을 독립 측정으로 검증.
- V4 실제 공장: 같은 배합·실제 금속 온도·두께·유틸리티·잔류 용매·DSC·MEK를 제품/동반 시편 ID로 묶은 신규 B08. 이 단계 전에는 실제 금속 코팅·배터리 라인의 전체 통합 물리 검증을 승인하지 않음.

[한계] 실제 엔진 코드와 자료 파일을 이번 조사에서 실행·통합하지 않았다. 원시 컬럼과 반복수, 측정 불확도 및 수치 재현 결과는 이후 검증 단계의 미결 항목으로 표시한다. 알려진 구체적 자료 결함(EP5089 레코드의 isothermal 용어, EP 특허 온도 단위 불일치, M21 초기 열평형/상변화 신호, Pkynetics 검증 pending)을 재현 작업의 체크리스트로 남긴다. 보편적인 경화·건조 계수 범위 및 산업 전체를 아우르는 공개 경쟁 benchmark는 not found.

## 9. 최종 권고 — 이 관점이 우리 시뮬레이터에 바꾸는 것 → 출처

| 우리 시스템 변경 | 근거 URL |
|---|---|
| 기존 열/용매/화학 상태를 유지하고 각 상태별 독립 검증 판을 추가 | https://data.mendeley.com/datasets/tt87pfzkkg/1 ; https://doi.org/10.7488/ds/3790 ; https://doi.org/10.1109/ECTC51687.2025.00303 |
| 자동차 조립용 무용제 EP5089을 우선적인 반응 ODE 검증 대상으로 등록하고 Table 1 계수를 단위와 함께 고정 | https://doi.org/10.1016/j.ijadhadh.2021.102844 ; https://datasheets.tdx.henkel.com/TEROSON-EP-5089-en_GL.pdf |
| nominal cure 후 잔류 반응열 및 독립 FTIR/Raman으로 완결 여부 검증, 필요 시 두 반응 상태 | https://catalog.data.gov/dataset/advanced-characterization-of-the-cure-kinetics-of-a-liquid-encapsulant ; https://doi.org/10.1016/j.mseb.2024.117829 |
| 다단 프로그램 전체를 hold-out하고 실제 수지 온도 입력 및 하중전달/변형률을 독립 검증 | https://zenodo.org/records/7868314 ; https://doi.org/10.3390/solids6010003 |
| 두께에 따른 열 지연·발열 overshoot를 독립 열물성 및 다점 온도로 검증, 집중 모델의 실패를 검출 | https://doi.org/10.5523/bris.3utcijc5qldfl2j70blaey80vo ; https://doi.org/10.1177/0021998318818245 |
| 잔류 용매의 1차 모델과 확산 지배 후보를 경쟁시켜 외부 경계 의존성이 깨지는 조건을 시험 | https://doi.org/10.7488/ds/3790 ; https://doi.org/10.1103/PhysRevLett.131.248102 ; https://doi.org/10.1039/D4SM01215A |
| 후경화·수축·응력 관측을 α와 별도로 저장 | https://doi.org/10.17632/bypjxzm3fn.1 ; https://doi.org/10.18434/mds2-3698 |
| PMT 단일값이나 MEK 합격을 α=1로 처리하지 않고 raw dwell, 조성, 결측, 단위 모순 및 censoring을 보존 | https://patents.google.com/patent/EP1335945B1/en ; https://store.astm.org/standards/d5402 |
| 오픈소스 도구는 검증 상태와 라이선스를 따로 심사하고 독립 실험의 대체물로 쓰지 않음 | https://bristolcompositesinstitute.github.io/simplecure/ ; https://github.com/PPeitsch/pkynetics/blob/main/validation.yaml ; https://composites.uw.edu/analysis/cure-simulation.html |
| 결과 열기 전 오차 단위·불확도 예산·허용치와 실험 분할을 동결; 동일 제품 paired 통합 데이터 없으면 실제 공정 정확도 미인증 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.1016/j.ijadhadh.2021.102844 ; https://doi.org/10.1177/0021998318818245 |
