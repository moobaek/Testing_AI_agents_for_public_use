---
id: P01-webgpt-adjacent
question_id: P01
domain: common-engine
source: webgpt-adjacent
title: 독립 실측 검증 — 쓸 수 있는 공개 측정 자료와 허용오차를 미리 정하는 법
origin: 공통 엔진 현황(11-23) — 독립 실측 정확도 인정 0건 · 불확실성/실측 피드백 4/10
---
# P01 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공통 물리 엔진의 독립 실험 검증: 이웃 산업의 데이터 공개 방식과 2021–2026년 신뢰성 판정 기술

조사 기준일: 2026-11-29. 일반 채팅에서 웹 검색으로 논문, 연구기관, 데이터 저장소 및 표준 발행기관의 자료를 조사했다. 기존 P01 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P01/webgpt.md, blob 4af55955ffa3582e55b2373ffb7f8aaa633a1c97)를 먼저 읽었으며, 그 보고서의 69개 출처 및 기존 추천 순위를 전부 다시 설명하기보다 신규 데이터와 인접 분야의 방법론을 우선한다. 실험 파일을 실제로 내려받아 수치 재현하거나 TAKT를 실행한 결과는 아니다. 일부 원문 PDF는 검색 가능한 본문과 기관 기록을 확인했으나 페이지 이미지 접근이 실패했다. 따라서 확인되지 않은 표 값, 라이선스, 불확도는 추정하지 않는다. 2026년까지의 전수조사 또는 각 분야 최신 논문이라는 보장은 없다.

## 1. 결론: 물리식의 목록보다 검증의 계약을 공통화하자

현재 공통 엔진은 CAD/STEP → 영역·면 역할 → 모델 선택·합성 → 설정값 탐색 → 중간 상태 복원까지 구현한 상태이고, 프로젝트 내부 자체 평가는 65/100, 측정 피드백·불확실성은 4/10, 독립 실험 정확도가 수용된 사례는 0건이다. 이는 사용자 제공 및 프로젝트 내부 잠정 기록이지 공개 연구 결과가 아니다. 따라서 다음 단계의 목표는 물리 모델 개수를 늘리거나 모든 벤치마크에 일정 비율 오차를 적용하는 것이 아니라, **재료·경계조건·물리계수의 독립 계측 → 고정된 예측 → 실측 비교 → 사용 목적별 판정 → 적용 범위 제한**의 공통 실행 구조를 만드는 것이다.

이웃 분야에서 특히 중요한 변화는 다음과 같다.

| 이웃 분야 | 2021–2026년에 확인한 진전 | TAKT에 전이할 것 / 전이하면 안 되는 것 | 출처 |
|---|---|---|---|
| 건축 열·습기 | 같은 배치의 재료 물성을 따로 측정한 복합 벽체의 공개 실험 및 다기관 비교(2024–25) | 독립 물성표·경계조건·다중 관측량을 한 실험 패키지로 묶기 / 건축 재료 계수를 알루미나에 그대로 적용 금지 | https://doi.org/10.1007/s12273-024-1176-8 ; https://doi.org/10.1016/j.buildenv.2025.112867 |
| 초고진공·전자 현미경 | 2024 공개 pump-down 원자료, 2025 논문: 대기 노출 이력을 바꾼 소재의 잔류가스 비교 | 빈 챔버 대조 실험과 소재 실험 분리 / 진공 펌프 성능곡선 전체를 입증했다고 간주 금지 | https://doi.org/10.17863/CAM.104367 ; https://doi.org/10.1016/j.vacuum.2024.113809 |
| 수처리·상수도 | 분기관 유량 불균일 계측(2022); 압력 의존 수요 원자료(2023) | 경계 유량 고정 가정을 해제하고 압력-유량 폐루프를 검증 / 물 사용기기의 지수 상수를 공장 배관에 그대로 사용 금지 | https://doi.org/10.3390/membranes12070720 ; https://doi.org/10.23719/1526414 |
| 의료기기·우주항공 | FDA 2023 위험 기반 모델 신뢰성 지침; NASA-STD-7009B 2024 및 2026 핸드북 | 사용 목적, 의사결정 영향, 실패 결과에 따른 증거 요구량 / 규제 적합성 자체를 공장 엔진에 전이 금지 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |
| 제어·ML·통계 | BOPTEST(2021), PDEBench(2022), 교환가능성 위반을 다룬 conformal prediction(2023) | 동일 조건·기준 제어기·실험 단위 홀드아웃·불확실성 표시 / 합성 시뮬레이션 정답을 실측 정확도로 승격 금지 | https://doi.org/10.1080/19401493.2021.1986574 ; https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html ; https://doi.org/10.1214/23-AOS2276 |

본문 표기: **확립**은 물리적 정의·실험에서 실제 보고한 사실 또는 공식 방법, **관행**은 분야별 벤치마크·문서화 방식, **제안**은 TAKT 적용을 위한 이 보고서의 설계 판단, **한계/논쟁**은 해당 가정의 유효성이 제한되는 경우다. not found는 이번 조사에서 요청된 조건을 충족하는 자료를 확인하지 못했다는 뜻이지 자료의 부재를 증명한 것은 아니다. 공개 열람과 명시적인 재배포 권한은 구분한다.

## 2. 배관: 상수도, HVAC, 막 여과 산업에서 배우는 네트워크 검증

### 2.1 국소 손실과 시스템 분배를 다른 실험으로 검증

[확립] 단상 비압축성 유동의 기계적 에너지 수지에서 직관의 Darcy 마찰계수와 국소 손실을 다음처럼 분리한다.

$$
Re=\rho v D_h/\mu,\quad
\Delta p_{\mathrm{loss}}=f_D(L/D_h)\rho v^2/2+K\rho v_{\rm ref}^2/2,\quad
\sum_{\rm in}\dot m=\sum_{\rm out}\dot m .
$$

여기서 $D_h$는 수력직경(m), $\rho$ 밀도(kg/m³), $\mu$ 점성(Pa·s), $v$ 평균 속도(m/s), $L$ 길이(m), $\dot m$ 질량유량(kg/s), $f_D,K$ 무차원, 압력손실은 Pa다. 압력 탭의 정압차가 곧 전압손실은 아니다. 단면·고도 차이 및 속도수두를 포함한 실험의 환산 방식을 따라야 한다. 분기관 합류/분기 계수는 기준 단면·유속·유량비에 의존한다. 출처: ASHRAE Handbook—Fundamentals, 2021, Ch. 22 Pipe Design, Losses in Multiple Fittings (https://handbook.ashrae.org/handbooks/F21/IP/f21_ch22/f21_ch22_ip.aspx); Lin, Milesi-Ferretti, Glaeser, Kim, 2025, NIST TN 2342 (https://doi.org/10.6028/NIST.TN.2342).

[한계] ASHRAE 위 절은 Rahmeyer의 복수 피팅 시험을 인용하여 일부 2 inch 나사 연결, 4 inch 용접 연결 피팅 조합에서 합산한 고립 피팅 손실보다 조합 손실이 낮을 수 있음을 설명한다. 이는 모든 피팅에서 감소한다는 법칙도, 보편적인 이격거리 기준도 아니다. 엘보 사이 거리·평면 상대각·Re를 함께 바꾼 실험이 필요한 이유다. 해당 절에서 모든 조합에 대한 원시 계측 파일, 점별 불확도 및 재배포 라이선스: not found. 출처: https://handbook.ashrae.org/handbooks/F21/IP/f21_ch22/f21_ch22_ip.aspx.

[제안] 직관 → 단일 엘보 → 단일 tee의 유량비 스윕 → 연속 엘보의 이격거리와 3D 각도 스윕 → 압력 경계 하의 분기관 분배 순으로 독립 판정을 내린다. 2개 피팅에 대한 상호작용량을 다음처럼 기록한다.

$$
I_K=K_{\rm pair}-K_1-K_2,\qquad
r_i=\dot m_i/\dot m_{\rm in},\qquad
e_{\rm split}=\max_i|r_{i,S}-r_{i,D}|.
$$

$I_K$와 $r_i$는 무차원이고 $e_{\rm split}$은 유량 점유율 차이(×100 하면 percentage points)다. 같은 기준 유속 및 직관 손실 차감 조건에서만 $I_K$가 의미 있다. 단일 피팅의 수용을 복합 피팅 수용으로 승격하지 않는다. 설계 근거: ASHRAE 위 절 및 NIST TN 2342.

### 2.2 자료 후보

| 자료, 저자·연도·매체, 다운로드 | 측정 대상·범위·수치 | 불확도 / 라이선스 / TAKT 전이 범위 |
|---|---|---|
| Lin et al., 2025, NIST TN 2342, https://doi.org/10.6028/NIST.TN.2342 (기존 P01) | 물 0.6–4.6 m/s, Re 약 10⁴–10⁵, 단일 push-to-connect 엘보 및 coupling, 부록 A 표; 엘보 K 약 1(높은 Re 영역) | 개별 불확도 및 k=2 확장불확도 보고. NIST 권리 안내 https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications . 특정 피팅의 실측이지 임의 엘보의 K=1 상수 근거 아님. |
| Reimann, Brinkmann, Domański, 1988, KfK 4399, §6.1, KIT 기관 보고서 https://publikationen.bibliothek.kit.edu/270027010/3813353 | 물을 이용한 분기관 압력손실과 유량비, D1=50 mm, D3/D1 약 0.52, 입구 평균속도 1.7–8.7 m/s 조건의 단상 시험 포함 | 원문 보고서 수치·그래프 후보. 독립 원시 파일 및 점별 불확도 not found. 공개 열람, 명시적 공개 재사용 라이선스 not found. OCR 수식에서 기준 유량 정의가 모호하므로 회귀계수 전사는 보류. |
| Park et al., 2022, Membranes 12(7),720, https://doi.org/10.3390/membranes12070720 ; https://www.mdpi.com/2077-0375/12/7/720 | 초여과 설비의 10개 분기관, 초음파 유량 계측; 헤더 내부 유량 분배가 매우 불균일하며 원래 설계에서 끝단 유량이 입구측의 약 3배에 이르는 사례; 개선된 분배의 균일성 변화 실측 50% 이상, CFD 70% 이상 보고 | 공개 논문 그림·결과, 별도 원시 계측 파일과 분기관별 확장불확도 not found. 논문 공개와 독립 데이터 재배포 권리는 구분(원자료 라이선스 not found). 개선율은 모델 예측오차가 아님. 분배 형상·압력 경계 실험의 후보이지 원형 tee K 데이터셋 아님. |
| Burkhardt et al., 2023, AWWA Water Science, e1344, https://doi.org/10.1002/aws2.1344 ; 데이터 EPA https://doi.org/10.23719/1526414 ; https://catalog.data.gov/dataset/pressure-dependent-experimental-data | 가정용 수전 및 기기의 압력-유량 관계; 초음파 유량과 압력 계측, 1초 간격. figure_data.xlsx, F3_digitized.xlsx 등. Skeleton_1home.xlsx 및 Skeleton_4home.xlsx는 모형 입력으로 실험 원자료와 구분. | EPA 데이터 이용 안내 https://pasteur.epa.gov/license/sciencehub-license.html ; 정확한 개별 파일 재배포 조건 및 점별 합성불확도 not found. 실제 장비 유량이 공급 압력에 따라 바뀌는 경계 모델의 검증에 전이 가능; tee 손실 계수 검증 불가. |
| Dittrich, 1972 NASA, Experimental Study of Flow Distribution and Pressure Loss, https://ntrs.nasa.gov/api/citations/19720011305/downloads/19720011305.pdf (기존 P01) | 원주형 inlet/outlet manifold의 6개 오리피스 면적 및 3개 manifold 형상에서 유량 분포와 압력손실 | NASA 공개 보고서; 독립 원시 파일, 점별 현대식 불확도 not found. 그래프/표의 재사용 조건 확인 필요. |

EPA 논문 본문: https://pmc.ncbi.nlm.nih.gov/articles/PMC10324559/. [확립/관행] 압력 의존 수요를 다루는 배관 모형은 가용압력이 낮아지면 수요유량도 감소시키는 경계법을 사용한다. 다음 식은 그 계열의 전형적인 형태이며, 모든 수전에 대해 같은 지수를 가정하면 안 된다.

$$
q(p)=
\begin{cases}
0 & p\le p_{\min}\\
q_{\rm nom}[(p-p_{\min})/(p_{\rm req}-p_{\min})]^\gamma &p_{\min}<p<p_{\rm req}\\
q_{\rm nom}&p\ge p_{\rm req}.
\end{cases}
$$

$q$ 체적유량(m³/s), $p$와 두 경계압력(Pa), $\gamma$ 무차원. 논문에서 고려하는 지수의 영역은 0–1이며 장치별 반응이 다르다. 공장 배관의 $\gamma$ 또는 $p_{\rm req}$: not found. [제안] 현재 10 g/s 고정 총 유량 상태와 달리 공급 압력 또는 펌프 곡선을 입력으로 두고, 독립적으로 측정된 경계 응답과 $\Delta p$, $\dot m_i$를 공동 채점한다.

2026년 시점의 추가 연구 추적에는 NIST의 fitting loss characterization 프로그램(https://www.nist.gov/el/beed/premise-plumbing/current-activities/pressure-loss-characterization-plumbing-fittings)을 사용한다. 전이 한계: 실제 3D 복합 엘보와 원형 tee·임의 manifold를 아우르는, 명시 라이선스 및 점별 불확도가 모두 갖춰진 현대 공개 원시 측정 세트는 이번 조사에서 not found. 따라서 임의 CAD의 자동 해석을 수용하는 판정 근거로 삼을 수 없다.

## 3. 건조: 건축의 독립 물성 계측, 식품의 온도·습도 실험, 내화물의 공간 물분포

### 3.1 서로 다른 데이터로 계수와 응답을 검증하는 건축

가장 중요한 추가 자료는 Dang, Janssen, Roels (2024), Building Simulation 17, 1893–1907, https://doi.org/10.1007/s12273-024-1176-8 및 원자료 https://zenodo.org/records/10998834 이다. [확립] 네 가지 벽체 조립 구성에서 calcium silicate, mineral wool, wood fibre와 방습층 등 재료·구성 차이를 두고 실험한다. 재료 물성과 표면 전달계수를 별도로 측정하고, 벽체 온도, 상대습도, 열유속 및 수분 응답과 경계조건을 제공하는 방식이다. 데이터 저장소의 파일은 material properties 및 boundary conditions + surface transport coefficients + hygrothermal responses 두 XLSX로 나뉜다. 연구기관의 논문과 저장소 기록을 확인했지만 파일을 파싱하지는 않았다. 저장소의 정확한 라이선스 표기 및 모든 채널의 점별 불확도: not found(저장소 전체 페이지 접근 제한). 출처: 위 DOI 및 Zenodo.

Dang et al. (2025), Building and Environment 276, 112867, https://doi.org/10.1016/j.buildenv.2025.112867 ; 기관 원문 기록 https://discovery.ucl.ac.uk/id/eprint/10206361/ 은 2023–2024년 19개국, 38개 그룹의 round robin을 보고한다. [확립] 열 응답보다 수분 응답에 대한 합의가 어렵고, 입력 물성의 정확성 및 해석 구현이 중요한 문제로 드러났다. 정량적인 모든 모델의 공통 RMSE, 일률적인 수용 정확도 및 동일 범위의 불확도: not found. [제안] 좋은 코드를 평균으로 정의하지 말고, 동일 시편 배치에서 독립 측정된 물성을 입력으로 고정하여 관측량과 비교한다. 네 개 벽체를 모두 사용해 튜닝한 뒤 전체를 홀드아웃으로 선언하면 안 된다.

### 3.2 물질과 열을 분리해서 맞추면 발생하는 문제

[확립/모형의 예] 물질 기준은 반드시 명시해야 한다. 건량 기준 함수율 $X=m_w/m_d$ (kg water/kg dry solid), $m_w$ 수분 질량(kg), $m_d$ 건조 고체 질량(kg), $\phi=p_v/p_{\rm sat}(T)$는 0–1 상대습도, $T$ 절대온도(K). 단순한 균질 고정 형상, 유효 확산, 국소 평형 모델의 예는 다음과 같다.

$$
\rho_d\partial_t X=\nabla\cdot(\rho_dD_X(X,T)\nabla X)-s_{\rm evap},\qquad
\rho c_p\partial_t T=\nabla\cdot(k\nabla T)-h_{fg}s_{\rm evap}+s_{\rm other}.
$$

$\rho_d$ 건량 밀도(kg/m³), $D_X$ 유효 수분 확산계수(m²/s), $s_{\rm evap}$ 체적 증발률(kg/m³/s), $k$ 열전도도(W/m/K), $c_p$ 비열(J/kg/K), $h_{fg}$ 증발잠열(J/kg), $s_{\rm other}$ 기타 체적 열원(W/m³). 표면에서만 증발시키는 모형이면 내부에 중복 증발 열원을 넣지 않는다. 흡착열·모세관 이동·수축이 중요한 경우 추가 식이 필요하다. 출처: https://doi.org/10.1007/s12273-024-1176-8 ; https://doi.org/10.1016/j.oceram.2020.100016 ; https://doi.org/10.1111/jace.18297. 위 식은 이 보고서가 비교용으로 정리한 단순 표현이며 각 논문의 전체 방정식을 복제한 것이 아니다. 모든 건조 재료의 $D_X,k,c_p$ 보편 범위: not found. 각 시편의 온도, 함수율, 측정 방법에 매칭해야 한다.

[제안] 검증 관측량을 $m(t)$, 표면 온도, 내부 온도 및 RH, 필요한 경우 $X(x,t)$의 공동 벡터로 둔다. 흡착/탈착 방향과 RH 변화 순서를 기록한다. 모델의 물질/에너지 보존 잔차는 실험 오차와 별도다. 엔진의 latent heat가 상쇄 오류로 맞는지 보려면 습도와 온도, 가능하면 열유속을 동시에 관측해야 한다. 근거: Dang 2024 위 실험, spruce 데이터 https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/.

### 3.3 분야별 자료와 유효성

| 자료·저자·연도·매체·다운로드 | 측정과 유효 영역 | 불확도 및 라이선스; 활용 제한 |
|---|---|---|
| Dang et al. 2024, Building Simulation, https://doi.org/10.1007/s12273-024-1176-8 ; https://zenodo.org/records/10998834 | 독립 물성, 경계조건, 네 가지 다층 시편, 동시 열·수분 반응 | 채널별 불확도 및 저장소 정확한 라이선스 not found. XLSX; 재료·경계·응답 분리 설계 최우선. |
| Tadesse et al. 2024, Data in Brief, https://pmc.ncbi.nlm.nih.gov/articles/PMC11402631/ ; 관련 Heliyon https://doi.org/10.1016/j.heliyon.2024.e24623 ; Mendeley https://data.mendeley.com/datasets/y8yrky75b2/1 | 식품 공정의 수분 sorption 원자료, 시간-수분 제거율, parameter optimization data; 온도와 유속을 바꾼 실험 및 sorption | CC BY 4.0, 저장소 DOCX 자료. 내부 온도 동시 응답 및 전체 계측 불확도 not found. 물질수지·조건 스윕 구조만 전이, 식품 계수 전이 불가. 최적화에 사용된 조건은 독립 검증에서 제외. |
| Moreira, Dal Pont, Tengattini, Luz, Pandolfelli, 2022, Journal of the American Ceramic Society 105, 3534–3543, https://doi.org/10.1111/jace.18297 | high-alumina refractory의 가열 중 중성자 영상 기반 물분포 관측; 건조 전선 앞의 수분 축적을 관측 | 공간 측정 원자료 다운로드, 라이선스 및 점별 불확도 not found. 건조 전선·공간 분포 실패 모드 참고; 고온 내화물과 낮은 온도의 green body 동일 재료 가정 금지. |
| Oummadi et al. 2020, Open Ceramics, https://doi.org/10.1016/j.oceram.2020.100016 ; Usukawa, Tsuruta, Mimura, 2026, JCSJ, https://www.jstage.jst.go.jp/article/jcersj2/134/6/134_26014/_article/-char/en (기존 P01) | 알루미나·kaolin green body의 수축/질량, 2026 알루미나 20°C에서 RH 35%,50%,75% 조건 | 공개 논문, 일괄 원시 데이터/점별 불확도 및 데이터 재사용 라이선스 not found. 무수축 가정과 습도 의존성을 시험할 근거. |
| Dynamic moisture transport in spruce wood, 2021 자료, 2024 Data in Brief 논문, https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/ (기존 P01) | 23°C, RH 72–95% 반복 계단변화, 시편 질량 및 온도, sorption/permeability 물성 | 원자료 workbook; 정확한 저장소 라이선스와 전 채널 불확도 not found. 열과 sorption/desorption의 결합 검증. 동일 주기를 임의 점으로 나눠 독립 검증 주장 금지. |
| Mikkonen & Vinha 2025, Zenodo https://doi.org/10.5281/zenodo.17778563 (기존 P01) | 56 timber-frame 벽체 실험, JSON/XLSX 등 | 정확한 채널 불확도·라이선스 not found. 구성 단위로 홀드아웃하기에 적합한 후보. |
| Yeboah & Darkwa, 2021 dataset v3, https://data.mendeley.com/datasets/xzss43z4fw/3 ; 관련 International Journal of Thermal Sciences (2019), https://doi.org/10.1016/j.ijthermalsci.2018.10.027 | 실리카겔 packed bed 4종, 각 2회, 지름비 2, 2.35, 3.08, 펠릿 크기 3.35–4.75 mm로 설명된 장치·충전 조건; 구역 온도, 입출구 습도, 속도, 압력 및 물성 | CC BY 4.0; 저장소 데이터. 센서 설명은 있으나 모든 변환값의 합성불확도 not found. 흡착열 및 수분·유동 결합 시험 후보, 나노 채널과 green body에 계수 전이 금지. |

정확한 알루미나 green body의 독립 확산계수·수축률·계면 증발계수, 내부 온도, 수분 분포, 완전한 불확도 및 재사용 라이선스를 한꺼번에 갖춘 공개 원자료 세트: not found. 따라서 식품 데이터를 갖고 알루미나 건조 정확도를 수용하는 것은 불가. 인접 분야 자료는 공통 구현 구조에 대한 독립 검증, 해당 재료에는 별도 자격 검증이라는 두 단계로 사용한다.

## 4. 진공: 가속기·표면과학에서 배울 대조 실험 및 식별성

### 4.1 신규 우선 자료

Radić, Lambrick, Rhodes, Ward (2025), Vacuum 232, 113809, https://doi.org/10.1016/j.vacuum.2024.113809 . 2024 Cambridge 공개 데이터는 https://doi.org/10.17863/CAM.104367 ; https://www.repository.cam.ac.uk/items/af274359-2815-4880-bef2-3a9b7d847463 . 논문 기관 원문 https://api.repository.cam.ac.uk/server/api/core/bitstreams/2a4690f8-2792-464d-af55-1d03f5d65ef7/content .

[확립] 데이터 기록에는 약 85 MB ZIP, workspace.mat, PumpingCurveProcessing.m, MassSpectraAnalysis.mlx 및 Raw Data가 있으며 펌핑 곡선과 잔류가스 스펙트럼을 분석할 수 있다. 데이터 라이선스는 별도 표기가 없는 한 CC BY-SA 4.0, 논문 라이선스와 구분한다. 대기 노출 이력(0,1,2,4,7일)을 변경하고 챔버 기저 압력과 소재 기여를 비교하는 것이 핵심이다. 고진공 챔버의 기저 압력 약 1.9×10⁻⁸ mbar, 명시된 펌핑 속도 약 450 L/s 규모. 본문에서 게이지 제조사 정확도 ±5%, 표 D.1의 압력·outgassing 추정량 불확도 ±7%가 보고된다. 이는 모든 시간점의 독립 표준불확도 또는 95% 확장불확도로 자동 환산할 수 없다. coverage factor, 전 구간 공분산 및 원시 계측의 시간별 불확도: not found. 표 원문 이미지 접근은 실패했으므로 수치 사용 전 재확인 권장. 소재의 gas load는 pumping configuration을 분리할 수 없는 조건에서는 상한 추정치로 해석한다.

이 자료는 이전 NASA 그래프보다 데이터 접근성이 높아 우선순위를 올린다. 단, 고진공에서의 소재 기여 시험은 대기압에서 시작하는 큰 챔버의 전체 펌핑 능력을 검증하지 않는다.

### 4.2 검증할 상태 및 식별 조건

[확립/단순화] 등온, 균일 압력의 집중용량 모형에서

$$
V\dot p=Q_{\rm leak}+Aq_{\rm out}(t,T,\mathcal H)-S_{\rm eff}(p,t)p,\qquad
1/S_{\rm eff}=1/S_{\rm pump}+1/C
$$

$V$ m³, $p$ Pa, $S,C$ m³/s, $Q_{\rm leak}$ Pa·m³/s, $A$ m², $q_{\rm out}$ Pa·m³/(s·m²), $\mathcal H$ 노출·세정·열처리 이력. 둘째 식은 선형 throughput 관계로 나타낼 수 있는 직렬 conductance에서만 적용한다. 점성/천이/분자류에 걸쳐 C를 불변 상수로 놓을 수 없다. $1$ mbar=$100$ Pa, $1$ L/s=$10^{-3}$ m³/s. 출처: CERN/CNRS vacuum training 자료 https://rtvide.cnrs.fr/wp-content/uploads/2021/06/mesure_degazage.pdf ; Radić et al. 위 DOI. 개별 챔버의 보편 outgassing 계수 범위: not found. 원 P01의 경험적인 시간 지수는 적용 소재·이력에 묶어서 사용한다.

[제안/수학적 귀결] 동일한 $p(t)$에 대해 임의의 $\delta S(t)$를 추가하고 $Q$에 $p\delta S$를 더하면 같은 압력 곡선이 만들어진다. 따라서 pump-down 압력 곡선 하나로 펌프 곡선·관 conductance·outgassing을 동시에 자유 회귀하여 얻은 수치로 독립 검증을 선언할 수 없다. 빈 챔버 대조 실험, 펌프 공급자의 독립 성능곡선, 압력 센서 위치와 샘플 면적, 노출 이력이 필요하다. 상한 관측치는 구간 또는 부등식 데이터로 다루고 정확한 값으로 채점하지 않는다. 근거: Radić et al. 실험 구성 위 DOI.

[제안] 관측량을 다음으로 고정한다.

$$
e_{\log p}(t)=\log_{10}(p_S(t)/p_D(t)),\quad
t_*=\inf\{t:p(t)\le p_*\},\quad
e_{t_*}=t_{*,S}-t_{*,D}.
$$

첫 값은 decade(무차원), 둘째와 셋째는 s. 압력이 검출한계 이하인 점과 임계값 미도달은 검열된 자료로 기록한다. log 오차 한 단위는 압력비 10배이며, 허용치는 진공 공정의 압력 도달 요구사항과 압력 게이지의 측정 범위에서 결정한다.

| 보완 자료 | 접근·측정 | 불확도·권리·적용 한계 |
|---|---|---|
| Cambridge 2024/2025 위 자료 | 원시 pumping curves, 스펙트럼, 처리 코드; https://doi.org/10.17863/CAM.104367 | CC BY-SA 4.0; 논문에 일부 정확도 명시, pointwise coverage not found. 고진공 소재 및 blank 대비. |
| NASA empty chamber 1974, https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf ; Lockheed/NASA 1968 https://ntrs.nasa.gov/api/citations/19680006288/downloads/19680006288.pdf (원 P01) | 이전 대기압부터의 압력 곡선, blank+sample | 공개 보고서, 그래프의 digitization 오차 필요; 완전한 원시 파일·점별 불확도·개별 권리 확인 not found. |
| ET/Virgo Outgassing Database https://apps.et-gw.eu/outgassing/ (원 P01) | 소재별 시간·처리 이력 및 gas load | 자료마다 조건이 다른 원천; 공통 라이선스 및 불확도 not found. 소스항 후보로만 사용. |

2021–2026년에 공개된, 대기압부터 UHV까지 한 장치의 절대 펌프 성능곡선·outgassing·온도·게이지별 완전 불확도를 모두 독립 제공하는 자료: not found. 두 압력 영역을 나눠 승인한다.

## 5. 고체 접촉 열전달: 전자 패키징·방사광 광학의 역문제

[확립] 열접촉을 집중 저항으로 나타낼 때

$$
\dot Q=h_c A(T_1-T_2)=(T_1-T_2)/R_c,\quad
R_c''=1/h_c,\quad R_c=R_c''/A .
$$

$h_c$ W/(m² K), $R_c''$ m² K/W, $R_c$ K/W, $A$ m², $\dot Q$ W, 온도 차 K. 이 표현은 지정된 접촉 면적, 압력, 표면 거칠기, 온도, 계면 재료 조건에서 유효하다. 접촉이 불균일하거나 면 내 전도/열 확산이 지배하면 하나의 온도와 저항으로 충분하지 않을 수 있다. 출처: Pedrazzi et al. 2024 https://doi.org/10.1016/j.tsep.2024.102437 ; Woodbury et al. 2024 https://doi.org/10.1115/1.4065448.

| 신규 및 기존 후보 | 실제 관측 / 계수 | 공개 파일 / 불확도 / 제한 |
|---|---|---|
| Pedrazzi et al., 2024, Thermal Science and Engineering Progress 49, 102437, https://doi.org/10.1016/j.tsep.2024.102437 ; https://hdl.handle.net/11380/1341487 | 평면 금속 원통 접촉의 과도 온도 이력에서 HTC 역추정; Al-Al 무외력 반복 18회에서 평균 1353 W/(m² K), 표본 표준편차 39 W/(m² K)로 보고; Al-Cu 등 조건 변경 | 표본 표준편차를 계측 확장불확도로 쓰면 안 된다. 원시 시계열 공개 다운로드·명시 데이터 라이선스 및 전체 불확도 수치 not found. 계수를 해당 이력에서 추정하므로 그 이력 자체를 독립 검증으로 사용 금지. |
| Woodbury, Cutler, Najafi, Kota, 2024, Journal of Heat Transfer 146, 091401, https://doi.org/10.1115/1.4065448 | 방사광 X-ray 광학용 silicon/indium/silicon 극저온 접촉, 복수 접촉저항의 역추정 | 원시 파일, 라이선스, 점별 불확도 not found. 다중 인터페이스 식별 문제 사례; 극저온 값을 상온 wafer heater에 전이 금지. |
| Yang & Kim, 2022, KRISS guarded hot plate, https://data.mendeley.com/datasets/4gw5r25wtz/1 | 열전도도 계측 및 장치 교정, 열적 구성/불확도 자료 | CC BY 4.0, 저장소 데이터. 체적 열전도도 검증 보완 후보, 접촉저항 과도 검증은 아님. |
| Joshi et al., 2025, modified ASTM D5470, https://doi.org/10.5061/dryad.mcvdnckck ; https://datadryad.org/dataset/doi:10.5061/dryad.mcvdnckck (원 P01) | 6개 TC의 1000 Hz 이력, 반복, TIM 유무, graphite 및 Ti, CAD 및 분석 notebook | Dryad CC0 (https://datadryad.org/terms), 불확도 계산 포함. 정상상태 저항의 추출과 과도 온도 검증을 분리. |

[제안] 열 용량·벌크 전도도·입력 열유속·환경 열손실을 먼저 독립 고정하고 계면 저항을 한 실험에서 보정한 뒤, 별도 압력·열 입력 파형·시편 조합으로 홀드아웃한다. 측정 위치에 대응하는 온도를 채점해야 하며, 온도 센서 자체의 지연을 공정의 시간상수에 섞지 않는다. 실제 열전달에서 접촉 온도차를 알지 못하는 경우 여러 계수 조합이 동일 이력을 만들 수 있다. 센서 지연을 1차식으로 표현할 경우 $\tau_s\dot T_s+T_s=T_{\rm local}$ ($\tau_s$ s)는 별도 교정 대상이다. 근거: 위 역추정 연구 및 D5470 자료.

독립 측정된 접촉저항이 함께 공개된 실제 웨이퍼/평판의 과도 가열 원자료(시간·공간 온도, 불확도, 데이터 라이선스, 계면 압력 포함): not found. 따라서 이 자료로 접촉 네트워크 구현 및 지정 시편만 수용 가능하다. 공장 공정의 모든 wafer/chuck 상태에 대한 $h_c$ 보편 범위: not found.

## 6. 표면 반응: ALD의 유동 영역 변화와 제습기의 흡착열

### 6.1 기존 PillarHall을 넘어 어떤 가정이 깨지는가

[확립] 이전 P01의 Yim et al. (2020), Physical Chemistry Chemical Physics, https://doi.org/10.1039/D0CP03358H ; 공개 Al₂O₃ LHAR profile https://zenodo.org/records/3974438 은 300°C, 500 cycle의 좁은 채널 두께 프로파일 자료(CC BY 4.0)다. 흡착·반응 모델이 이 데이터에 맞춰졌다면 독립 자료가 아니라 보정 자료로 다시 분류한다. 두께 프로파일의 위치별 완전 공분산 및 전체 계측 불확도: not found.

Järvilehto, Velasco, Yim, Gonsalves, Puurunen (2023), PCCP 25, 22952–22964, https://doi.org/10.1039/D3CP01829F 은 diffusion-reaction 모형과 ballistic 모형을 비교한다. Gonsalves et al. (2024), PCCP 26, 28431–28448, https://doi.org/10.1039/D4CP00131A 은 ALD 반응/수송 모형에서 유동 영역 영향을 조사하며 Knudsen number가 약 10⁻⁶–10⁶에 걸친 계산을 다룬다. 논문 계산의 sticking probability 예 0.01(무차원)은 실측 보편 계수가 아니다. [한계] 노출량 $p\,t$가 같으면 반드시 같은 penetration을 얻는다고 가정할 수 없는 유동 영역이 존재한다. 두 논문은 주로 모델 간/계산 비교 자료이므로 새로운 독립 물리 정확도의 증명으로 분류하지 않는다. 독립적인 임의 3D topology 및 reaction heat 실측 raw 파일: not found.

[제안/단순 모델] 축방향 좌표 $z$에서 일정 단면 $A_c$와 둘레 $P_c$인 채널에 대해

$$
A_c\partial_t c=\partial_z(A_cD_{\rm eff}\partial_z c)-P_c J_s,\quad
\Gamma_{\max}\partial_t\theta=J_s,\quad
J_s=k_s c(1-\theta)-k_d\Gamma_{\max}\theta.
$$

$c$ mol/m³, $D_{\rm eff}$ m²/s, $A_c$ m², $P_c$ m, $J_s$ mol/(m² s), $\Gamma_{\max}$ mol/m², $\theta$ 무차원 피복률, $k_s$ m/s, $k_d$ s⁻¹. 비가역 모형은 $k_d=0$. 반응열은 $-\Delta H J_s$ (W/m², $\Delta H$ J/mol)이며, 발열이면 $\Delta H<0$. $Kn=\lambda/D_h$ ($\lambda$ 평균자유행로 m), $Da=k_sP_cL^2/(A_cD_{\rm eff})$ (무차원)는 수송과 반응의 경쟁을 기록하는 지표다. 위 식은 제한된 단면·유효확산 모형의 예이며 ALD 원 논문의 완전 표면 반응 기구와 동일하다고 주장하지 않는다. 근거: 위 2023·2024 PCCP 및 원 PillarHall 논문. $k_s,k_d,\Delta H$의 일반 범위: not found. 반응종, 온도, 표면 처리에 맞춰야 한다.

[제안] 채널 높이, 공급 압력, 노출 시간을 독립 스윕하고, 같은 $p\,t$의 조건 쌍도 검증한다. 종료 penetration depth(µm), profile RMSE(nm), front width(µm), 가능하면 시간별 흡착량(mol)과 열유속(W/m²)을 동시에 기록한다. ALD 사이클 후 두께만 맞는 모형이 transient adsorption와 발열까지 맞는 것은 아니다. 온도·가스가 일정하지 않은 경우 coupled source의 검증이 따로 필요하다. 근거: https://doi.org/10.1039/D4CP00131A.

### 6.2 인접 산업에서 열을 동시에 측정

제습기 packed bed 자료 Yeboah & Darkwa(2021) https://data.mendeley.com/datasets/xzss43z4fw/3 는 제3절에서 다룬 것처럼 습도, 온도, 유속, 압력 및 재료 물성을 제공한다. 이 자료를 활용하면 적어도 공통 엔진의 흡착열 및 유동-수분 결합을 별도의 실제 데이터에서 시험할 수 있다. 다만 packed bed의 대류/열용량·수분 흡착 현상과 나노미터 채널의 ALD 충돌·표면화학은 다르므로 좁은 채널 식 자체의 수용 증거로 쓰면 안 된다. NIST adsorption resources https://www.nist.gov/programs-projects/nist-data-resources-adsorption 역시 평형·흡착 물성 후보이며 형상 내 transient 수송의 실험 검증과 구분한다. packed bed 전체 propagated uncertainty: not found; 데이터 CC BY 4.0. 

## 7. 벤치마크 산업의 변화: 비교 정답과 물리적 정답의 분리

| suite / 산업 | 정확도에 관해 실제로 말할 수 있는 것 | 하지 말아야 할 주장 / 근거 |
|---|---|---|
| HAMSTAD, Hagentoft et al., 2004, Journal of Thermal Envelope and Building Science | 5개 1D 문제, 해석해·수치모델 합의; 기존 P01의 정성적인 좋은 합의 | 실험 대비 5% 정확도 같은 보편 수치 not found. https://repository.tno.nl/SingleDoc?find=UID+039cd736-b295-4f3b-b877-02daf79c0779 |
| EN 15026, WUFI benchmark 설명 | 기존 P01의 2.5% reference-profile deviation 기준(해당 사례) | reference solution과의 차이이지 실측 불확도가 아님. https://wufi.de/download/EN15026_en.pdf |
| ASHRAE 140/BESTEST 2020 및 2023 addendum | 기존 P01에 기록된 low-mass 18/21, high-mass 17/19 등 사례별 수용수; 2020 개선 자료에 case 600 연간 난방 reference code spread 약 28→12% | 이 숫자를 실제 건물 온도 또는 열량 오차 허용치로 쓰지 않음. https://data.ashrae.org/standard140/ ; https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/140_2020_b_20230131.pdf ; https://publications.anl.gov/anlpubs/2020/05/158451.pdf |
| ETNA empirical test 개발, Neymark et al. 2025, IBPSA Building Simulation 2025 | 실제 쌍둥이 시험실에서 경험적 benchmark를 개발, 정상 상태와 동적 입력 및 계측 불확도 고려 | 기존 reference-code 범위를 실측으로 바꾸는 방향. 최종 판의 표준 수록 여부, 전 프로그램의 독립 블라인드 정확도 not found. https://doi.org/10.26868/25222708.2025.1269 ; https://publications.ibpsa.org/proceedings/bs/2025/papers/bs2025_1269.pdf |
| ERCOFTAC Classic Collection | 실험/DNS/LES가 사례마다 존재, 국소 유동·난류 모형 구분 가능 | 개별 실험의 불확도·라이선스에 따라 다른 수용값; 일괄 정확도 not found. https://cfd.mace.manchester.ac.uk/ercoftac/doku.php |
| NASA Turbulence Modeling Resource, 2023 이후 3D CFD 사례; Georgiadis et al., 2025, AIAA SciTech | PIV/pitot 등과 비교하는 검증 자료 및 다중 RANS 구현의 차이 검토; 별도 비교에서 에너지식 convention 차이가 결과 차이를 일으킴 | 3D bump의 유동장 일치는 임의 3D 배관의 K 정확도를 보장하지 않음. 모든 난류코드의 실측 오차 범위 not found. https://tmbwg.github.io/turbmodels/ ; https://www.nasa.gov/reference/turbulence-modeling-resource-large-files/ ; https://ntrs.nasa.gov/citations/20240014221 |
| NIST plumbing test facility, Lin et al. | 기존 P01의 TN 2342 및 facility 비교: 직관 마찰계수의 Colebrook과 ±3% 정도 비교 보고 | Colebrook 역시 상관식. 독립 실측과 기준 상관식 비교를 구분. https://www.nist.gov/publications/test-facility-pressure-losses-plumbing-pipes-and-fittings ; https://doi.org/10.6028/NIST.TN.2342 |

ETNA의 방향이 특히 중요하다. [관행/최근 동향] 기존 BESTEST에서 코드를 서로 비교하는 문화에 물리적 시험실 데이터와 계측 불확도를 더하는 작업이다. [제안] 우리도 reference solver 결과를 비교하는 보조 수단으로 유지하되, 실측 수용 판은 별도로 둔다. 특히 공동 참가자의 데이터 확인 후 입력 수정, 프로그램 수정은 연구의 개선에 유용해도 원래의 blind validation과 같지 않다. ETNA 문헌의 정확한 table별 측정 수치는 PDF 페이지 검증이 되지 않아 옮기지 않았다.

## 8. 위험 기반 사전 허용오차: 의료기기, 우주항공, 계량학, 통계 및 최적화의 전이

### 8.1 ASME에서 측정 오차와 사용 목적을 연결하는 방법

[확립] ASME V&V 20-2009, Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer, https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; Eça et al., On the Interpretation and Scope of the V&V 20 Standard, https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer : validation은 지정 관측량·지점의 model/experiment 비교 및 불확도 평가다. 모든 사례에 공통된 오차율을 부과하는 표준이 아니다.

$$
E=S-D,\qquad u_{\rm val}=\sqrt{u_D^2+u_{\rm num}^2+u_{\rm input}^2}.
$$

$S,D$는 같은 관측량과 단위의 모의값·실측값; 세 $u$는 표준불확도(관측량 단위). 독립 가정이 성립하지 않으면 $\mathbf a^\top\Sigma\mathbf a$로 공분산을 포함한다. 물성·경계 입력 민감도에 대해서는 선형 근사 $u_{\rm input}^2\simeq J\Sigma_xJ^\top$를 쓰거나 비선형 모형에 전파 방법을 별도로 정한다. 모델 구조 오차 자체를 임의의 noise로 더해 검증 실패를 숨기지 않는다. 계측 전파 일반 근거: JCGM 100:2008 GUM https://doi.org/10.59161/JCGM100-2008E ; JCGM GUM-1:2023 https://doi.org/10.59161/JCGMGUM-1-2023 ; BIPM 공식 guides https://www.bipm.org/en/web/guest/publications/guides .

[확립/전이] ASME V&V 40-2018, 의료기기 분야 모델 신뢰성 표준 https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices ; 미국 FDA 2023-11 final guidance https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions 는 모델의 사용 목적(context of use)과 의사결정 의존도 및 잘못된 결정의 결과에 따른 신뢰성 목표를 강조한다. NASA-STD-7009B (2024) https://standards.nasa.gov/standard/NASA/NASA-STD-7009 및 NASA-HDBK-7009 (2026 기관 기록) https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 도 프로젝트별 수용 기준·모델 및 시뮬레이션의 신뢰성 및 생애주기 기록을 요구하는 체계다. FDA 문서 자체는 권고이며 공장용 소프트웨어 규제 준수를 대신하지 않는다.

### 8.2 어떤 오차가 실제 설정값 결정을 바꾸는지 먼저 계산한다

[제안] context of use를 최소 세 단계로 구분한다. G0 게임/시각화 또는 단순 설명; G1 공정 엔지니어의 후보 설정값 탐색·비교(실제 제어 전 별도 확인); G2 생산 제어·품질 합격 판정 또는 안전 제약과 연결되는 사용. 이는 FDA/NASA의 개념을 적용한 TAKT 제안이지 해당 규정의 공식 등급이 아니다. G0의 구현 확인을 G2 실측 수용으로 올리지 않는다.

공정 제약을 $g_j(y,x)\le0$으로 쓰고, 선택 후보의 사전에 설정한 최소 여유를 $m_j$ (제약의 물리 단위)라 두자. 허용 오차 예산을 다음처럼 배분할 수 있다.

$$
\sum_i L_{ji}\tau_i+b_{j,\rm sensor}+b_{j,\rm actuator}
+b_{j,\rm disturbance}\le m_j,\qquad
L_{ji}\ge\sup_{\Omega}\left|\partial g_j/\partial y_i\right|.
$$

$\tau_i$는 모델 관측량 $y_i$의 수용 오차(해당 단위), $L_{ji}$ 제약 민감도(제약 단위/관측량 단위), $b$들은 별도로 배정한 공정 센서·제어기·외란 여유(제약 단위), $\Omega$는 선언된 운전 범위다. 이 식은 민감도 상계가 있는 경우에 제안하는 보수적 충분조건이다. 비선형·분기 이벤트는 시나리오 envelope 또는 별도 실험으로 평가한다. 독립성 없는 항을 무조건 RSS로 축소하지 않는다. 사용 단계 G1에서 후보 순위에 영향이 작은 오차를 G2에서 그대로 허용하지 않는다.

경제성 비교도 동일하다. 비용 $J$가 중요할 때, 두 정책의 차이가 오차 범위보다 작다면 순위 판정을 보류한다. 실제 비용 허용폭 또는 의사결정 손실을 먼저 정하고, 가능하다면 제약의 robust upper bound $\hat g_j+U_{{\rm pred},j}\le0$를 요구한다. 여기서 $U_{\rm pred}$는 새로운 운전 조건에 대한 예측 한계로 기존 validation point의 $U_{\rm val}$을 무조건 복사할 수 없다. 근거: FDA/NASA risk-informed context of use 위 URL; BOPTEST의 표준 제어 비교 https://doi.org/10.1080/19401493.2021.1986574. 수학적 오차 예산 및 순위 규칙은 본 보고서의 설계 제안이다.

**온도 K, 함수율 kg/kg, 압력 Pa, 설정값 도달 s, 압력손실·유량의 허용 수치는 사용자 제공 자료에 없다(not found).** 따라서 실제 수치 허용치를 임의로 5%나 10%로 작성하지 않는다. 모델에 필요한 온도·수분·유량 한계를 공정 프로필 소유자가 승인할 때 비로소 $\tau_i$를 숫자로 고정한다.

### 8.3 계량학의 guard band를 판정 계약으로

[확립] JCGM 106:2012, The role of measurement uncertainty in conformity assessment, https://doi.org/10.59161/JCGM106-2012 는 규격 적합성 평가에서 계측 불확도와 판정 위험을 고려한다. [제안] 이를 V&V 20의 추정된 오차 구간에 적용한 TAKT 규칙(ASME의 의무 판정식 아님)은 다음과 같다.

$$
U_i=k_i u_{{\rm val},i},\qquad
\begin{cases}
\text{PASS}& |E_i|+U_i\le\tau_i\\
\text{FAIL}& |E_i|-U_i>\tau_i\\
\text{INCONCLUSIVE}& \text{otherwise}.
\end{cases}
$$

$k_i=2$는 근사 정규성 등의 적절한 조건에서 약 95% coverage를 주는 관행이지 모든 사례의 고정 상수가 아니다. 불확도 산출 근거가 없으면 숫자 0을 입력하지 않고 INCONCLUSIVE/탐색 전용으로 처리한다. 원 논문의 ±5%가 제조사 accuracy인지 표준편차인지 확장불확도인지 기록한 후 변환한다. 다중 시점·여러 관측량을 모두 통과시켜야 한다면 점별 95%와 동시에 적용되는 95%를 구분한다. 보수적인 Bonferroni 배분 $\sum_j\alpha_j\le\alpha$ 또는 독립 반복 단위의 bootstrap로 simultaneous band를 정하는 방안을 사전에 선택한다. [근거] 위 JCGM 및 V&V 20; 통계 구간은 조건부 가정이며 여러 센서의 시간점이 독립이라고 가정하지 않는다.

### 8.4 분포 면적 지표와 conformal prediction

Ferson & Oberkampf (2009), International Journal of Reliability and Safety, Validation of imprecise probability models, https://www.inderscience.com/info/e_inarticle.php?artid=26832 ; Oberkampf & Barone (2006), Journal of Computational Physics, https://www.sciencedirect.com/science/article/pii/S0021999106001860.

$$
d_A=\int_{-\infty}^{+\infty}|F_S(z)-F_D(z)|\,dz.
$$

[확립] $F_S,F_D$는 무차원 CDF, $z$가 온도라면 $d_A$는 K, 압력이면 Pa. 단일 변수에서 유한 1차 모멘트의 분포에 대해 1-Wasserstein 거리에 대응한다. [한계] 시간 순서를 섞은 온도 이력은 CDF가 같아도 제어에서는 완전히 다른 응답이다. 따라서 조건별로 계산하고, 궤적 오차 및 목표 도달시간을 별도 채점한다. 면적 지표의 보편적인 cutoff: not found.

$$
RMSE=\sqrt{\frac1n\sum_{i=1}^n(S_i-D_i)^2},\qquad
e_{\max}=\max_i|S_i-D_i|.
$$

두 지표는 관측량 단위이며 $n$은 사전에 정의된 유효 비교점 수다. 표본 주기가 다를 때 동일 시간축으로 변환하는 법과 시간 가중치도 사전에 고정한다. 상대 오차의 분모가 0에 가까운 물분율·낮은 압력·미소 유량이면 물리 단위 절대오차 또는 log ratio를 사용한다. 이 지표 정의와 선택은 TAKT 제안, 근거는 V&V20 지정 응답 개념 및 Oberkampf & Barone 위 출처다.

[최근 통계] Barber, Candès, Ramdas, Tibshirani (2023), Annals of Statistics 51, 816–845, Conformal prediction beyond exchangeability, https://doi.org/10.1214/23-AOS2276. 일반적인 split conformal에서 독립 교환가능 calibration 점의 nonconformity score $r_i$를 정렬하고

$$
q=r_{(\lceil(n+1)(1-\alpha)\rceil)}
$$

로 예측 구간을 만든다(순위가 $n$을 넘으면 무한 상계). 여기서 $n$은 독립 calibration 단위 수, $1-\alpha$는 목표 coverage다. [한계] 시간 샘플 상관, 새로운 소재·geometry·압력 영역의 distribution shift에서는 교환가능성 보장이 깨진다. 정렬한 1,202개의 시간점을 1,202개 독립 실험이라고 주장할 수 없다. [제안] 조건/실험 run을 단위로 분리하고, calibration 자체도 최종 홀드아웃과 구분하며, conformal interval은 새로운 예측에 대한 불확실성 도구로만 사용한다. 이것이 공정이 허용하는 오차를 결정해 주지는 않는다. 비슷한 맥락에서 2022 PDEBench의 합성 PDE 데이터를 활용하여 수치 모델 훈련/테스트 분리를 개선할 수 있지만 실측 validation은 아니다. Takamoto et al. (2022), NeurIPS Datasets and Benchmarks, https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html.

### 8.5 보정 데이터에 맞춰버리는 문제를 막는 사전 등록

[제안] 데이터 관리자와 모델 작성자 역할을 논리적으로 분리한다. 이미 공개된 데이터는 완벽한 blind test라고 부르기 어렵다. 기존 문헌 그림 및 계수에 노출됐는지 기록하고, 최소한 실제 원자료·채점 결과를 확인하기 전에 모델 코드와 허용값을 동결한다. 이미 결과를 보고 선택한 자료는 exploratory로 표시하고 별도의 실험/조건을 확보한다. 절차는 다음과 같다.

1. intended use 및 consequence → 물리량, 목표/제약, 경계조건, 범위와 사용자 승인 tolerance를 등록.
2. 원시 파일의 DOI/버전·SHA256·라이선스, 실험 ID, 교정 정보, 불확도 종류·단위 및 covariance를 등록.
3. 역할: property identification / calibration / numerical verification / independent validation / external extrapolation challenge / regression. 시간점을 무작위로 나누지 않고 배치, 장치, 재료, 형상, 입력 파형, 실험 전체로 분리.
4. CAD face role, connector, FMI/FMU hash, material, 모델 파라미터, 통합 step, 솔버 및 초기상태, 관측 위치와 단위 변환, 전처리와 검열 처리, coverage, 채점 수식을 동결.
5. 고정 예측의 artifact hash를 남기고, 홀드아웃을 채점; $E,u_{\rm val},U,\tau$와 상태를 각 관측량/조건별로 출력.
6. 실패 후 모델을 수정하면 종전 홀드아웃은 새 버전의 독립 증거가 아니라 개발 자료로 변경. 새 독립 실험/새 조건을 준비. 모델 개선 이력 및 기존 실패를 지우지 않음.

근거: ASME V&V20, FDA 2023, NASA-STD-7009B, Oberkampf & Barone, Dang 독립 재료 실험(각각 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.sciencedirect.com/science/article/pii/S0021999106001860 ; https://doi.org/10.1007/s12273-024-1176-8). 이는 본 엔진에 제안한 실행 순서다.

## 9. 제어·라이브러리 산업: 재생, 입력과 출력 계약, 자동화

Blum et al. (2021), Journal of Building Performance Simulation 14(5), 586–610, BOPTEST, https://doi.org/10.1080/19401493.2021.1986574 ; 공식 https://ibpsa.github.io/project1-boptest/index.html. [관행] Modelica/FMI 등을 이용한 가상 시험환경과 공통 API, KPI, 기준 제어 방법을 제공하여 제어기 간 비교를 표준화한다. [제안] TAKT의 중간 상태 복원 기능을 활용해 동일한 frozen initial state 및 공급 조건에서 제어 후보를 평가하되, 실측을 대체하는 합성 평가에는 C2C 또는 REG 태그만 사용한다. 실행 determinism, 물리 검증, 최적화 제어 성능은 별도 증거다. 외부 실험으로 적합한 상태 저장 방식은 일반 공통 규칙으로 보존하지만, 복원 일치만으로 상태 모델이 참인 것은 아니다.

| 라이브러리 또는 도구 | 확인한 문서화 방식 | TAKT에 필요한 차이 |
|---|---|---|
| Modelica Buildings (open source) 개발 가이드 https://simulationresearch.lbl.gov/modelica/userGuide/development.html ; validation example https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.Validation.html | 예제와 validation model, reference 출력·회귀, 단순 해석 및 다른 도구 비교 | 라이브러리 이름의 Validation을 실험 태그로 자동 매핑 금지. 별도 source/measurement uncertainty 필요. |
| TRNSYS https://trnsys.org/validation/ ; https://sel.me.wisc.edu/trnsys/validation/index.html | 공개 ASHRAE 140 결과·사례 보고서 및 입력 | 시험별 traceability 차용. 표준 코드 비교 통과로 개별 공장 계수의 실측 수용 주장 금지. |
| EnergyPlus https://energyplus.net/testing | 건물 소프트웨어 시험·비교 자료의 공개 | 테스트 목록과 실제 실험 데이터의 provenance 연결 필요. |
| Simscape Fluids https://www.mathworks.com/help/hydro/fluid-network-modeling-fundamentals.html | 모델링·분석 및 실험 응답과 파라미터 식별 워크플로 | 보정/독립 확인 구분. 모든 유압·공압 구성품의 공개 uncertainty-qualified 원자료 not found. |
| Modelon https://help.modelon.com/latest/reference/library_documentation/ | 라이브러리별 component documentation | 각 컴포넌트의 공통 공개 independent raw validation matrix not found. |
| Siemens Simcenter Amesim, Martin Egginton, 2026-07-02 공식 vendor 글 https://blogs.sw.siemens.com/simcenter/simulation-model-automated-validation/ | simulation model validation의 자동화, KPI와 기준 실행 결과 비교 워크플로 | 사전 KPI 등록 및 회귀 자동화는 전이. 업체 사례에 나오는 차이 수치를 보편 실측 오차 기준으로 쓰지 않음. 독립 원자료 및 불확도 not found. |

[제안] 각 컴포넌트에 evidence kind를 ANA / C2C / EXP-RAW / EXP-TABLE / EXP-GRAPH / CAL / REG로 분리하여 source URI, file hash, geometry/material IDs, observed variables, validated range, uncertainty status, holdout status, intended-use level, tolerance contract id 및 PASS/FAIL/INCONCLUSIVE를 연결한다. FMI를 외부 실행 연결 규약으로 활용하더라도 실험 증거와 도메인 정보는 별도 manifest가 소유해야 한다. 해석적으로 맞는 모듈 결합에서 오차가 상쇄될 가능성이 있으므로 마지막에는 경계조건이 변하는 coupled system 시험을 별도로 둔다. 근거: Modelica Buildings 가이드, BOPTEST, Dang 2024 및 NASA-STD-7009B 위 출처.

## 10. 우선순위 재조정: 독립 자료 shortlist와 데이터별 사전 수용 규칙

아래는 원 P01의 순위를 그대로 반복하지 않고, 신규 원시 실험과 교차 산업의 방법을 반영한 제안이다. 순위는 접근성, 현재 미검증 영역, 계측의 독립성, 적용 가능성, 채점 설계 용이성을 종합한 판단이며 계량된 점수는 아니다. 라이선스/불확도가 not found인 항목은 정식 수용 전에 메타데이터 확보가 필요하다. 공개 접근은 데이터 재배포 권리를 의미하지 않는다. 모든 $\tau$는 §8.2의 intended-use 예산에서 수치 승인 후 동결하고 §8.3 규칙으로 판정한다. 그 전에는 탐색·구현 시험까지만 가능하다.

| 순위 | 우선 데이터 및 이유 | 사전에 고정할 관측량/허용오차 판정 | 한계·다운로드 URL |
|---|---|---|---|
| 1 | NIST TN 2342: 직관·엘보에 대한 신뢰할 만한 기존 실측과 불확도 | 동일 유량·탭 조건에서 $\Delta p$ Pa 및 $K$ 무차원, 각 Re bin의 오차+U가 개별 $\tau$ 이내; 합산 K 불가 영역 별도 | 지정 물·피팅만, https://doi.org/10.6028/NIST.TN.2342 |
| 2 | Cambridge vacuum raw: 신규 우선, 기존 그래프 의존 완화 | blank 검증과 소재 조건 분리; $\log_{10}(p_S/p_D)$, 목표 도달시간 s, gas load 상한 위반 여부. 점별 불확도/coverage 확인 전 보류 | 고진공 소재 영역, https://doi.org/10.17863/CAM.104367 ; https://doi.org/10.1016/j.vacuum.2024.113809 |
| 3 | Dang 4종 벽체: 독립 물성 + 복합 응답 | 온도 K, RH percentage points, 열유속 W/m², 수분 질량 kg 동시; 일부 벽체 구성 전체 홀드아웃, 전 채널 U 필요 | 건축 재료에 한정, 라이선스 확인 필요, https://zenodo.org/records/10998834 ; https://doi.org/10.1007/s12273-024-1176-8 |
| 4 | Dryad D5470: 실제 과도 TC 및 저항 | 온도 이력 K, 시간상수 s, $R_c''$ m² K/W (독립 추정 가능한 경우); 동일 이력으로 보정한 저항은 CAL | 정상저항 추출의 한계, https://doi.org/10.5061/dryad.mcvdnckck |
| 5 | PillarHall: 공간별 반응 수송 | profile RMSE nm, penetration/front µm, 실험별 전체 profile 홀드아웃; 필요 시 형상/압력 영역 구분 | ALD 특정 화학 및 채널, https://zenodo.org/records/3974438 ; https://doi.org/10.1039/D4CP00131A |
| 6 | spruce cyclic RH + 식품 건조: 흡착/탈착·시간 입력 변화 | 함수율 kg/kg, 온도 K(있는 경우), RH pp, 시간 s; 독립 주기/온도/유량 조건을 고정; 없는 관측량은 승인 불가 | 건조 재료의 물성 전이 금지, https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://data.mendeley.com/datasets/y8yrky75b2/1 |
| 7 | EPA pressure-dependent data + Park manifold: 고정 총 유량을 벗어나는 경계/분배 | $\dot m_i$ kg/s, split pp, $\Delta p$ Pa; 공급 압력·분기조건별 별도 판정; raw가 없는 그림은 탐색 | tee 고유 손실 미검증, https://doi.org/10.23719/1526414 ; https://doi.org/10.3390/membranes12070720 |
| 8 | Yeboah–Darkwa: 흡착·열·유량 결합 | 온도 K, 습도 pp, 압력차 Pa, 수분흡착량 kg(독립 물질수지 가능한 경우), bed 조건 전체 holdout | 나노 채널이 아님, https://data.mendeley.com/datasets/xzss43z4fw/3 |
| 9 | Oummadi, Usukawa, Moreira: 알루미나·건조 전선·수축 | 질량 kg, 표면/내부 T K, 수축률 무차원, 전선 위치 m; 실험 raw/U 미확보이면 탐색용, 추정 계수를 독립 데이터라 부르지 않음 | https://doi.org/10.1016/j.oceram.2020.100016 ; https://www.jstage.jst.go.jp/article/jcersj2/134/6/134_26014/_article/-char/en ; https://doi.org/10.1111/jace.18297 |
| 병행 V | HAMSTAD/EN15026/BESTEST/NASA TMR, 그리고 BOPTEST | 각 suite의 자체 기준 적용, ANA/C2C/REG/해당 실측 사례 분리. EN15026 2.5%는 reference case에만 사용. | https://wufi.de/download/EN15026_en.pdf ; https://data.ashrae.org/standard140/ ; https://tmbwg.github.io/turbmodels/ ; https://ibpsa.github.io/project1-boptest/index.html |

## 11. 이 시각에서 달라지는 결론과 확인 한계

가장 큰 신규 기회는 진공 분야의 실제 공개 압력 이력(원 P01에서 그래프 중심이던 부분), 건축의 독립 물성 측정-복합 응답 round robin, 수처리/상수도의 압력-유량 경계, packed bed의 흡착열 실험이다. 반대로 arbitrary CAD 전체가 검증된다는 결론, 전 산업 공통의 허용오차율, 알루미나 및 웨이퍼 전용 원시 실험의 완전한 확보는 이 조사로 도출되지 않는다. 기존 일반 보고서와 중복되는 항목은 필수 비교 및 순위에 한정했다. 일부 저장소 접근·PDF 이미지 확인이 실패했으며 원자료 다운로드/실제 재계산은 수행하지 않았다. 논문과 자료 기록에 근거한 수치라도 반드시 해당 파일의 단위·coverage·원문 표를 재확인한 뒤 판정 계약에 입력해야 한다. 이번 보고서가 정한 순위와 risk tier 및 guard-band 적용은 제안이며 사용자 승인 tolerance는 아니다.

| 이웃 분야 시각이 우리에게 바꾸는 것 | 근거 URL |
|---|---|
| 진공 첫 실측을 그래프만이 아니라 blank/sample 원자료와 노출 이력으로 시작 | https://doi.org/10.17863/CAM.104367 ; https://doi.org/10.1016/j.vacuum.2024.113809 |
| 건조 물성 계측과 응답 홀드아웃을 분리하고 온도·습기·열유속을 함께 승인 | https://doi.org/10.1007/s12273-024-1176-8 ; https://doi.org/10.1016/j.buildenv.2025.112867 |
| 배관 유량 고정 가정을 해제하고 공급 압력 및 분기 유량비를 별도 검증 | https://doi.org/10.23719/1526414 ; https://doi.org/10.3390/membranes12070720 ; https://handbook.ashrae.org/handbooks/F21/IP/f21_ch22/f21_ch22_ip.aspx |
| 표면 모델을 Kn·형상·노출 방식별로 수용하고 흡착열 검증은 별도 확보 | https://doi.org/10.1039/D4CP00131A ; https://data.mendeley.com/datasets/xzss43z4fw/3 |
| tolerance를 사용 목적·결정 영향에서 먼저 배정, 불확도 포함 3상 판정 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://doi.org/10.59161/JCGM106-2012 ; https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| 공개 합성·reference code·실측·회귀를 분리하고 시간점이 아닌 독립 실험 단위로 홀드아웃 | https://doi.org/10.1214/23-AOS2276 ; https://doi.org/10.1080/19401493.2021.1986574 ; https://simulationresearch.lbl.gov/modelica/userGuide/development.html ; https://doi.org/10.26868/25222708.2025.1269 |
