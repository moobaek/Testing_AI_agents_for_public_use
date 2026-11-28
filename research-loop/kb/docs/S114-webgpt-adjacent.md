---
id: S114-webgpt-adjacent
question_id: S114
domain: semiconductor-processes
source: webgpt-adjacent
title: 다이 접착층의 두께와 빈 공간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIE_ATTACH 행의 공정 모델·실측 연결 한계
---
# S114 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S114 보완 연구보고서 — 자동차·윤활·복합재·비파괴 검사·통계에서 가져오는 adhesive die attach 축약 모델과 검증 방법

- 조사 기준일: 2026-11-29 (2021~2026년 발표 중심).
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S114/webgpt.md (master, 읽은 blob SHA 89fcaaad7b787a75524cf1f954d69a37020b3f4b).
- 범위: 기존 보고서의 Stefan 식, 원형 유한 체적 압착, die attach 직접 문헌·군용 검사 규격 및 H1/H2 검증안을 재조사하지 않는다. 이웃 산업에서 이미 해결한 계산·계측·의사결정 문제를 검토하여 추가 설계 결정을 제안한다. 액상/페이스트 고분자 접착제, 강체에 가까운 다이·기판, 도포–압착–유지–경화의 연쇄를 가정한다. 솔더·필름·복합재의 재료 계수를 전용하지 않는다.
- 방법: 일반 채팅에서 웹 검색, 공개 논문 본문 및 표준 원문을 직접 열람하고, 접근 제한 자료는 출판사 초록/검색된 본문 발췌로 범위를 제한했다. Deep Research 미사용. 원시 데이터와 그림을 구별한다.
- 표기: **확립** = 명시된 가정에서 성립하는 물리 또는 수학, **실측** = 해당 재료·장비·조건에 한한 관측, **관행/지침** = 특정 분야가 사용하는 절차, **제안** = TAKT용 구현·시험 설계, **미해결** = 직접 전이가 확인되지 않은 가설. **not found** = 이번 공개 검색에서 찾지 못했음(부재의 증명 아님).

## 0. 추가 결론: 축약 모델의 다음 단계는 '두께 식을 더 복잡하게'가 아니다

기존의 단일상 원형 BLT 계산은 빠른 기준 모델로 유지한다. 이번 시각에서 가장 중요한 추가 근거는 윤활 접촉 해석에서 자동차·구조물 접착으로 실제 전이된 **PFGM/GPFG(Partially Filled Gaps Model / Generalized Partially Filled Gaps)** 계열이다. 좁은 간극의 높이 방향을 적분하고 평면상 액체 충전율, 압력, 공기의 연결 상태를 계산한다. Müller et al.의 공기 포켓 확장은 실험에서 포켓이 외부로 열리고 다시 갇히는 현상과 힘 변화를 비교했다. 출처: https://doi.org/10.1080/00218464.2021.1895771 ; https://doi.org/10.1007/s42757-021-0125-3 .

**제안:** 다이 접착 모델을 세 등급으로 관리한다. 보이드까지 검증되지 않은 0차원 계산을 전 공정에 사용하더라도 그 결과를 보이드의 실제 수치라고 부르지 않는다.

| 등급 | 계산 내용 | 전이 판정 및 근거 URL |
|---|---|---|
| L0, 스칼라 | h, 도포량, 유출량. 단일 연결 액체와 공기 개방 가정. | 기존 BLT 모델 유지. 2026 구조 접착의 비뉴턴 유효점도 근사 추가 후보: https://doi.org/10.1007/s44245-026-00210-1 |
| L1, 평면 축약 | 격자별 액체 충전율, 간극, 압력, 연결된 공기 및 폐쇄 포켓 상태. | 구현 우선순위 1. PFGM/GPFG 문헌 근거: https://doi.org/10.1080/00218464.2021.1971081 ; https://doi.org/10.1007/s42757-021-0125-3 |
| L2, 참조 계산 | 3D 자유계면 CFD, 필요시 변형·경화. 대표 난례만 실행. | 축약모델 형태 오차 확인용, 실측 대체 불가: https://doi.org/10.1016/j.ijengsci.2026.104496 |
| 관측 계층 | 초음파, X-ray, CT, 단면의 각각 다른 관측 연산자와 측정오차. | 각 계측법을 독립 검증: https://doi.org/10.1002/pc.27922 ; https://ntrs.nasa.gov/api/citations/20240002879/downloads/spie_smart_structures_2024_final.pdf?attachment=true |
| 의사결정 계층 | 용도·위험에 따른 검증 범위, 물리모델과 대리모델 분리, 보수적 제약 및 판정 보류. | NASA/FDA 신뢰성 방법론의 전이: https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |

핵심 신규 판정: **L1은 논문에 실험 근거가 있는 유력한 구현 후보이나 아직 우리 다이 접착에서 정량 검증된 모델이 아니다.** L0와 L1은 같은 단위와 물질 수지를 사용하고, 결과의 적용 범위와 신뢰 수준은 별도로 기록한다. 현행 생산 접착제의 독립 BCY 물성, 기포 생성/배출 계수, 전 공정 입력 이력과 동일 시편 원시 영상이 모두 포함된 공개 자료: **not found**.

## 1. 2021~2026년 이웃 분야의 발전 지도

| 시기 | 분야와 저자·발표처 | 신규 내용 및 전이의 한계 | 출처 URL |
|---|---|---|---|
| 2021 온라인 / 이후 권호 | Müller, Finke, Stahl, Tong, Fricke, Vallée, *The Journal of Adhesion*, 1260–1297 | GPFG를 전단률 의존 유체로 확장; 이상 형상에서 해석/CFD 비교. 물리 실험과 별개의 수치 검증. | https://doi.org/10.1080/00218464.2021.1895771 |
| 2021 온라인 | Kaufmann, Flaig, Müller, Stahl, Finke, Vallée, Fricke, *The Journal of Adhesion*, 2295–2324 | 실제 압착 장치에서 응력·퍼짐 형상을 동시에 비교. | https://doi.org/10.1080/00218464.2021.1971081 |
| 2022 온라인 / 2023 권호 | Müller, Willenbrock, Stahl, Vallée, Fricke, *Experimental and Computational Multiphase Flow* 5, 29–52 | 공기 포켓의 압축, 이동, 개방, 재폐쇄를 평면 모델에 추가. | https://doi.org/10.1007/s42757-021-0125-3 |
| 2022 | Alahmed, Naresh, Khan, Cantwell, Umer, *Composites Communications* 30, 101117 | 프리프레그 압밀·크리프·회복과 보이드 XCT. 다이 접착에 시간별 검사의 발상만 전이. | https://doi.org/10.1016/j.coco.2022.101117 |
| 2022 | Biszczanik, Talaśka, Wilczyński, *International Journal of Adhesion and Adhesives* 114, 103081 | 압축력·표면 구조를 바꿔 접착층 퍼짐/두께 분석. | https://doi.org/10.1016/j.ijadhadh.2021.103081 |
| 2023 | Kaufmann, Flaig, Müller, Fricke, Vallée, *International Journal of Adhesion and Adhesives* 123(서지 상세 권호는 not found), 103362 | 표면 전처리가 압착 유동에 미치는 영향의 실험적 분리. | https://doi.org/10.1016/j.ijadhadh.2023.103362 |
| 2023 | Cleeman, Agrawala, Nastarowicz, Malhotra, *Journal of Materials Processing Technology*, 118125 | 불완전한 물리모델을 저충실도 데이터로 쓰는 다충실도 모델링. 실험을 없애지는 못함. | https://doi.org/10.1016/j.jmatprotec.2023.118125 |
| 2023 온라인 / 2024 권호 | Pulipati, Kokkada Ravindranath, Jack, *Polymer Composites* 45(3), 2324–2336 | 초음파 두께 지도와 XCT의 동일 위치 비교. 검사 정확도는 해당 두꺼운 쿠폰에서만 확인. | https://doi.org/10.1002/pc.27922 |
| 2024 | Kamar, Hill, *International Journal of Adhesion and Adhesives* 133, 103754 | 도포 노즐 전단과 평판 전단을 다른 계측으로 파악; 점탄성/정상 점도 변환의 실패 사례. | https://doi.org/10.1016/j.ijadhadh.2024.103754 |
| 2024 | Huf, Vallée, Fricke, *International Journal of Adhesion and Adhesives*, 103616 | 자동차 리벳+접착에서 변형과 접착제 포켓을 함께 다루고 DIC로 검증. | https://doi.org/10.1016/j.ijadhadh.2023.103616 |
| 2024 | Gayot, Soete, Vanhulst, Gérard, Pardoen, *Acta Materialia* 281, 120449 | 4D-XCT로 제조 중 공기 포획·중합/냉각 단계의 기공 변화를 구별. | https://doi.org/10.1016/j.actamat.2024.120449 |
| 2024 | Spaeth, Frankforter, Hocker, Zalameda, SPIE Smart Structures 기술논문, NASA | 적층제조 금속 기공 분할 알고리즘 비교와 광학 프로필 교차검증. | https://ntrs.nasa.gov/api/citations/20240002879/downloads/spie_smart_structures_2024_final.pdf?attachment=true |
| 2024 | Kafka, Landauer, Benzing, Moser, Mansfield, Garboczi, *Experimental Techniques* 48, 1101–1116 | 시간별 투영/체적 XCT와 시편 변위 직접 추적, 분할 불확도 구간. | https://doi.org/10.1007/s40799-024-00715-y |
| 2025 | Guin, Bausano, Taets, Nettles, Ragasa, *Composites Science and Technology* 261, 111025 | 접착층 CT 두께·기공률과 Mode I 파괴를 연결. 고분자 필름 접착이며 다이 접착 수율 계수는 아님. | https://doi.org/10.1016/j.compscitech.2024.111025 |
| 2025 | Scholtes, Flaig, Kaufmann, Lehne, Vallée, Fricke, Müller, *Applied Intelligence* 55, 505 | PFGM 결과로 CNN 정방향/역방향 도포 패턴 모델을 구성. | https://doi.org/10.1007/s10489-025-06340-5 |
| 2026 | Almeida, Raymundo, Akhavan-Safar, Carbas, Marques, Afonso, Hrachova, Leenders, da Silva, *Discover Mechanical Engineering* 5, 59 | BCY 독립 점도 측정과 유효 전단률 근사, 힘·퍼짐 시험. | https://doi.org/10.1007/s44245-026-00210-1 |
| 2026 | Almeida, Garcia, Afonso, Akhavan-Safar, Carbas, Marques, Hrachova, Leenders, da Silva, *International Journal of Engineering Science* 222, 104496 | OpenFOAM VOF 3D 압착과 동시 힘/두께/영상 검증. 초록 범위의 확인. | https://doi.org/10.1016/j.ijengsci.2026.104496 |
| 2026 | Thibaudeau, Barras, Fkyerat, Sohier, Créac’hcadec, *The Journal of Adhesion*, 6월 22일 온라인 | 저항 요소 용접 전 압착에서 Navier slip, 힘/속도 제어 해석해. | https://doi.org/10.1080/00218464.2026.2685661 |

정리하면 윤활→구조 접착→공기 포켓→대리모델 역설계라는 발전은 다이 접착에서 원하는 빠른 시뮬레이션과 유사하다. 그러나 단순히 최근 발표라는 이유로 특정 공정에 적합하다는 판정을 내리지 않는다. 아래는 각 전이의 입력 및 증거 조건이다.

## 2. (a) 공정 경계와 계측: 자동차 도포·구조 시험에서 추가할 것

### 2.1 도포와 압착 사이에 별도 재료 상태를 둔다

Kamar & Hill(2024)의 자동차 차체용 두 종류의 1액 접착제 연구에서는 평판/모세관 레오미터와 온도–시간 중첩으로 유동곡선을 구했다. 10–60 °C의 정상/진동 측정에서 두 재료 모두 Cox–Merz 규칙을 따르지 않았으며, epoxy의 정상 전단곡선에는 Carreau–Yasuda, 고무 실란트에는 power-law가 적합했다. 이 결과는 노즐의 압력–유량 응답을 직접 측정하는 이유를 제공한다. 정상 전단 점도와 복소 점도를 무조건 같게 두지 않는 것이 전이 가능한 교훈이다. 수치 계수 표 전문은 not found. 출처(원 논문 초록·결론 발췌, 본문 직접 접근 403): https://doi.org/10.1016/j.ijadhadh.2024.103754 .

**제안**(측정식 및 기록 계약; 위 연구의 레오미터 분리 및 Almeida et al. 장치 설계에 근거): 도포의 출구 상태를 압착의 초기 조건으로 전달하고, 단순한 점도 상수 하나로 두 공정을 합치지 않는다.

| 측정량 | 단위/정의 및 방법 | 추가 검증 및 전이 한계 | 근거 |
|---|---|---|---|
| 도포 질량·체적·유량 | V_d=Δm/ρ [m³], Q=dV_d/dt [m³/s]. 개별 토출 계량, 유량 파형·노즐 압력 기록, 높이 지도 적분으로 교차 확인. | 자동차 shot-meter 압력-점도 관계를 다이 장비에 재보정해야 한다. | https://doi.org/10.1016/j.ijadhadh.2024.103754 ; https://doi.org/10.1007/s42757-021-0125-3 |
| 점도 | η(γ̇,T) [Pa·s], 보관/해동 후 시간, 전단 이력. 회전 + 필요시 모세관. | 1K, 2K, 충전 접착제 별도. 점탄성 측정과 정상 전단 측정 구분. | https://doi.org/10.1016/j.ijadhadh.2024.103754 ; https://doi.org/10.1007/s44245-026-00210-1 |
| 힘 | F(t) [N], 실제 하중센서 및 동기화. 위치 제어이면 출력으로, 힘 제어이면 입력으로 비교. | 하중센서 영점, 힘 램프, 헤드 이탈 시점, 샘플링 지연. UTM 연구의 명목 힘을 다이 장비에 대입 금지. | https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 |
| stand-off | h(x,y,t) [m], 면간 거리. 변위계 및 기준면 보정, 광학/단면 교차 확인. | crosshead 이동과 실제 접합층 변형을 분리. | https://doi.org/10.1007/s40799-024-00715-y ; https://doi.org/10.1007/s44245-026-00210-1 |
| 초기 분포 | 액체 높이/체적 및 연결된 패턴, 사진·영상·CAD 좌표. | 단일량 V_d가 같아도 다른 공간 상태를 유지한다. | https://doi.org/10.1007/s42757-021-0125-3 |
| 시간별 젖음/공기 | 평면 mask, 실제 시간 [s], 포켓 연결 여부. 투명 쿠폰으로 과정 관측. | 투명 기판에서 얻은 전이 성능과 실제 Si/금속 성능은 구분. | https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 |

도포기 보조 계측의 물리식(확립: 원형 직선 관의 충분히 발달한 층류 Newtonian 기준; 비뉴턴 교정은 별도):

$$
\tau_w=\frac{\Delta p_{\rm tube}R_n}{2L_n},\quad
\dot\gamma_{\rm app}=\frac{4Q}{\pi R_n^3},\quad
\eta_{\rm app}=\tau_w/\dot\gamma_{\rm app}.
$$

R_n [m]: 노즐 반경, L_n [m]: 관 길이, Δp_tube [Pa]: 입구 손실을 제외한 압력차, Q [m³/s], τ_w [Pa], γ̇_app [s⁻¹]. 비뉴턴에서는 겉보기 전단률과 실제 벽 전단률이 다르므로 Weissenberg–Rabinowitsch 보정, 입구 손실에는 Bagley 보정의 취지를 적용한다. 이 식은 압착 저항식이 아니라 도포기 계측의 기본식이다. 근거: https://doi.org/10.1016/j.ijadhadh.2024.103754 . 노즐별 보정량, 실제 다이용 접착제의 정상/진동 변환 계수: not found.

### 2.2 제어모드와 높이 영점이 계수보다 중요할 수 있다

2026 Almeida et al.은 위치 기준을 잡은 뒤 압착 속도를 바꾸고 힘 및 평면 퍼짐을 관찰했다. 분석식과 힘 곡선을 비교하면서 높이 오차를 가정하기도 했으므로, 그 보정값을 독립 계측 불확도로 해석할 수 없다(§2.4–3.2, Fig. 12). https://doi.org/10.1007/s44245-026-00210-1 . Kafka et al.(2024)의 금속 인장 XCT 시험은 크로스헤드 변위가 하중 프레임의 순응도를 포함함을 별도 변위 측정으로 해결하려 했다. https://doi.org/10.1007/s40799-024-00715-y .

제안하는 장비 관측식:

$$
h(t)=z_{\rm enc}(t)-z_0+\Delta_{\rm comp}(F,T)+\Delta_{\rm tilt}(x,y)+b_z(t).
$$

z_enc [m]은 위쪽으로 증가하는 간극 좌표로 변환한 인코더 값, z_0 [m]은 별도 교정된 영점, Δ_comp [m]은 장비/시편 순응도에 의한 부호 있는 간극 보정, Δ_tilt [m]은 평면 기울기에 의한 국소 높이차, b_z [m]은 시간별 잔여 바이어스. 선형 근사 Δ_comp=C_m F라면 C_m [m/N]는 독립 강체 기준시편으로 측정한다. 실제 부호와 온도 의존은 장비 기준으로 결정. 단일 힘–두께 곡선에 점도·영점·순응도를 동시에 맞추는 작업은 독립 계수 검증으로 인정하지 않는다.

기존 고정 반경 Newtonian 힘식의 로그 미분으로 (F>0, U>0):

$$
d\log F=d\log\eta+d\log U+4\,d\log R-3\,d\log h.
$$

유한 체적 구간에서는 반경 항 대신 2d log V_d, 두께 항은 −5d log h가 된다. 예를 들어 50 µm에서 1 µm의 높이 오차가 있으면 힘의 1차 상대 영향은 각각 약 6%, 10%이다(설계 예시 계산, 측정값 아님). 이 민감도 때문에 힘을 맞추려고 높이 영점을 바꾸면 물성을 잘못 식별할 수 있다. 식의 근거: https://doi.org/10.1007/s44245-026-00210-1 ; 장비 순응도 사례: https://doi.org/10.1007/s40799-024-00715-y .

## 3. (b) 물리: 윤활·구조접착의 PFGM을 다이 접착에 전이

### 3.1 PFGM/GPFG: 평면 간극 모델

Müller et al.(2021)은 비뉴턴 유동을 적용한 GPFG의 이상적 원형·직사각형 사례에서 해석/CFD에 대해 압력 편차 1.5% 미만, 속도 프로파일 편차 5% 미만을 보고했다. 이는 수치 비교 결과이지 실제 다이 접착의 BLT 또는 보이드 정확도가 아니다. Kaufmann et al.(2021)은 후속 실험으로 힘/유동 형상을 확인했다. https://doi.org/10.1080/00218464.2021.1895771 ; https://doi.org/10.1080/00218464.2021.1971081 .

다음은 해당 계열의 개념으로부터 도출한 **TAKT용 유한체적 구현 계약**이며 논문의 전체 이산 알고리즘을 그대로 재현한 식은 아니다. L1에서 격자 i의 상태는 간극 h_i [m], 평면 면적 A_i [m²], 액체 체적 V_li [m³], 기체 체적 V_gi [m³], 기체 질량 m_gi [kg], 압력 p_i [Pa] 등이다.

$$
\theta_i=\frac{V_{li}}{A_i h_i},\quad
0\leq\theta_i\leq 1,\qquad
V_{gi}=A_i h_i-V_{li}.
$$

충전된 곳의 Newtonian 깊이적분 유량은 윤활 근사에서

$$
\mathbf q_l=-\frac{h^3}{12\eta}\nabla_\parallel p_l,\qquad
\frac{\partial (h\theta)}{\partial t}+\nabla_\parallel\cdot\mathbf q_l=s_l.
$$

q_l [m²/s], s_l [m/s]는 단위 평면적당 도포/유출 등의 소스(외곽 유출을 경계 플럭스로 처리하면 내부 s_l=0), p_l [Pa], ∇_parallel [m⁻¹]. 부분 충전 셀의 계면 플럭스는 이 단일상 식을 무조건 적용하지 않고 상태별 이동 가능 방향과 보존 조건을 정한다. 공기 흐름/액체 흐름을 동일한 수치 점도로 강제하지 않는다. 근거: Müller et al., §2.2–2.3, Fig. 8–9, 부록 A1, https://doi.org/10.1007/s42757-021-0125-3 .

비뉴턴 유체에는 깊이 방향 전단 적분으로 q_l(∇p_l,h,η(γ̇))를 결정하고, 압력 해와 함께 갱신한다. 우선 L0 한 개 두께 모델과 전면 충전 원형 한계에서 일치하는지 시험하고, 부분 충전 계면의 정확도는 별도 문제로 본다. 유한체적 보존 업데이트:

$$
V_{li}^{k+1}=V_{li}^{k}+\Delta t\left(\sum_j Q_{ji}-\sum_j Q_{ij}+S_i\right).
$$

Q_ij [m³/s]는 i→j 경계 유량, S_i [m³/s]는 외부 공급, Δt [s]. 모든 내부 면 플럭스를 인접 셀에서 같은 양/반대 부호로 쓴다. 질량 보존 잔차는

$$
r_V=V_{d,0}+V_{\rm added}-\sum_i V_{li}-V_{\rm escaped}.
$$

r_V [m³], 비교용 상대 잔차 |r_V|/V_d,0 (V_d,0>0). r_V가 작더라도 포켓 모양과 개방 시점이 맞는다는 뜻은 아니다. 격자·시간 분할을 바꾸면서 각각 수렴 검사한다. 근거 및 구현 아이디어: https://doi.org/10.1007/s42757-021-0125-3 .

### 3.2 가스 포켓의 열역학과 연결성: 왜 단순 area deficit가 아닌가

폐쇄된 포켓 k가 내부 압력 균일, 누설/용해 없음, 정해진 polytropic 경로를 따른다면

$$
p_k V_k^\kappa=p_{k,0}V_{k,0}^\kappa,\qquad
V_k=\sum_{i\in k}V_{gi}.
$$

p는 절대압 [Pa], V [m³], κ [무차원]은 압축 경로 지수. 등온이면 κ=1; 일반적으로 기체 질량·열교환이 바뀌면 위 식을 영구 상태법칙처럼 사용하지 않는다. 연결성에 따라 외부 공기는 p_atm 경계, 폐쇄 영역은 별도 질량/압력 상태, 개방·분열·병합은 이벤트 처리 대상으로 둔다. Müller et al.의 사례에서 κ=1.23은 특정 계산의 설정값이며 다이 접착용 공기 지수의 측정값이 아니다. §2–4 및 부록, https://doi.org/10.1007/s42757-021-0125-3 (공개 PDF: https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf ).

예시 수식 검증(가상 조건): 고정 포켓 투영면적 1 mm², h=100→50 µm, 초기 공기 절대압 101325 Pa(예시 경계값), κ=1, 누설 없음이면 체적 0.100→0.050 mm³, 최종 절대압 202650 Pa. 실제 포켓은 옆으로 움직이거나 열릴 수 있으므로 이것은 오직 폐쇄 고정 면적 계산의 코드 테스트다. 식 근거: 위 Müller 논문.

힘 결합(제안):

$$
F_{\rm fluid}=\int_{A_l}(p_l-p_{\rm atm})\,dA+\sum_k A_k(p_k-p_{\rm atm}).
$$

A_l, A_k [m²]는 각각 액체 및 포켓의 적절한 압력 투영 영역(부분 충전 셀은 중복 금지). 힘 제어이면 F_fluid와 접촉/장비 반력, 관성 등이 실제 F_cmd를 만족하도록 h를 풀고, 위치 제어이면 h를 입력하여 F_fluid를 예측한다. 균일 포켓압은 축약 가정이다. 기체 압력 평형/배기 시간 τ_g가 압착 시간과 비슷하면 포켓 내부 압력장을 풀거나 L2로 승격해야 한다. 실제 다이 접착의 τ_g, κ, 용해/기체 생성 계수: not found. 근거: https://doi.org/10.1007/s42757-021-0125-3 .

특히 해당 논문의 공기–액체 계면을 높이 전체에 걸친 경계로 간주하는 근사는 그 실험에서 적합했으나 다른 유체로 일반화하지 못한다. 두께 중간에 있는 미세 기포, 젖은 필름 아래 공기, filler 막힘, 계면 박리는 동일한 2D mask로 계산해도 물리적 의미가 다르다. 포켓이 사라졌다는 계산은 경화 후 보이드가 0이라는 근거가 아니다. 이 경우 mask의 의미를 '높이를 관통하는 거시 포켓'으로 제한한다. https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1016/j.actamat.2024.120449 .

### 3.3 경계 slip과 Carreau–Yasuda: 언제 스칼라 모델을 확장할까

2026년 저항 요소 용접 전의 절연 접착제 압착을 다룬 Thibaudeau et al.은 힘/속도 제어와 비대칭 Navier slip을 포함하는 축약 해석해를 제시했다(출판사 초록, 전문 접근 실패). https://doi.org/10.1080/00218464.2026.2685661 . 이 논문에서 가져올 것은 slip 가설을 분리하여 시험하는 방법이지 slip length 수치가 아니다.

동일한 slip length b [m]를 양쪽 평행판에 두는 단순 Newtonian 한계에 대해 본 보고서에서 적분하면

$$
u(z)=\frac{G}{2\eta}\big[z(h-z)+bh\big],\qquad
q=\frac{Gh^3}{12\eta}\left(1+\frac{6b}{h}\right),
$$

G=−∂p/∂x [Pa/m], z [m]은 한 벽에서의 거리, u [m/s], q [m²/s]. 양쪽 벽 slip 속도가 각각 벽 전단률에 b를 곱한 것이라는 가정이다. b=0에서 no-slip 식 복귀. 예를 들어 b/h=0.01이면 같은 압력 구배에서 1.06배 유량(계산 예시). b는 독립 다중 gap 레오미터/유동 계측으로 확인하기 전에는 0을 기본 물리 가정으로 두되 해당 가정의 유효성 플래그를 붙인다. 출처(산업적 문제 설정): https://doi.org/10.1080/00218464.2026.2685661 . 대상 다이 재료의 b: not found.

2026년 Almeida et al.의 구조용 2액 epoxy 연구는 BCY의 독립 점도 피팅과 유효 전단률을 제안했다. Eq. (10), Fig. 2, Table 1 및 §2.4를 참고하여

$$
\eta(\dot\gamma)=\eta_\infty+(\eta_0-\eta_\infty)
[1+(\lambda|\dot\gamma|)^a]^{(n-1)/a},
$$

η_0,η_inf [Pa·s], λ [s], a,n [무차원], γ̇ [s⁻¹]. 원형 유한 체적 Ω [m³]에 대해 해당 연구의 유효 전단률과 저항 근사:

$$
\dot\gamma_{\rm eff}=\sqrt3\,\frac{UR}{h^2},\qquad
F_{\rm BCY}\simeq \frac{3\eta(\dot\gamma_{\rm eff})U\Omega^2}{2\pi h^5}.
$$

U=−dh/dt [m/s]≥0, R [m]. 위치 제어에서 F 계산, 힘 제어에서는 이 비선형 식을 U에 대해 풀어 적분한다. 전단률 적분의 대용식으로만 사용한다. Fig. 7에서 반해석 풀이와 비교, 힘 곡선에는 높이 조정도 포함하므로 예측 정확도의 독립 검증과 구별한다. https://doi.org/10.1007/s44245-026-00210-1 .

### 3.4 이산시간 실행/전환 기준

**제안:** 판(공장 전체)의 시간 간격과 단위 공정의 내부 적분 간격은 별개로 한다. 압착 이벤트에서 필요한 내부 시각의 h/F/T 및 포켓 개폐를 풀어 결과만 상위 시뮬레이션으로 전달한다. 다음은 유동 근사의 물리적 점검 지표(직접 유도/정의이며 보편 합격 컷오프는 아니다).

| 지표 | 정의, 무차원 | 의미와 대응 |
|---|---|---|
| 얇은 간극 | ε=h/L | L은 흐름의 특성 평면 길이 [m]. ε가 충분히 작지 않으면 깊이적분 근사 보류. |
| 유동 관성 | Re_h=ρ U_∥ h/η, 윤활 관성 규모 Re_h ε | ρ [kg/m³], U_∥ [m/s] 평면 평균 속도. 얇은 층에서 관성 영향이 작다는 가정 점검. |
| 모세관 | Ca=η U_∥/σ | σ [N/m]; 젖음/계면압력 영향과 점성 효과를 따로 검토. Ca 하나로 포획 유무를 결정하지 않는다. |
| slip | b/h | 큰 값이면 no-slip 저항식 편향 가능. |
| 충전재 | d_p/h | d_p [m]은 측정한 입자 대표 또는 상위 크기. 연속체 근사의 작은 길이 조건 점검. |
| 시간 | De=λ_relax/t_process | λ_relax [s]는 독립 점탄성 완화시간(BCY 피팅 λ와 반드시 같지 않음), t_process [s]. 탄성/이력 여부 판단. |

근거: 윤활 및 공기 포켓의 가정 https://doi.org/10.1007/s42757-021-0125-3 ; BCY와 계면 영향 https://doi.org/10.1007/s44245-026-00210-1 ; slip 근사 https://doi.org/10.1080/00218464.2026.2685661 ; 유동 이력 계측 https://doi.org/10.1016/j.ijadhadh.2024.103754 . 각 지표의 반도체 접착 보편 수치 컷오프: **not found**. 외삽은 재료/공정 창 및 L2/실험 비교로 승인한다.

초기에는 단순 패턴에 L0, 포획/공기 폐쇄 가능성이 있거나 위치별 두께가 중요한 입력에 L1, 높이 관통 경계 가정이 깨지거나 박리·입자 브리징·다이 휨이 핵심일 때 L2/시험 또는 abstain을 사용한다. 모든 등급에서 wet 상태, cured 상태, 관측 상태를 분리해 저장·복원한다.

## 4. (c) 독립 물성과 실험 범위 — 공개 수치를 어떻게 활용하는가

다음 숫자는 서로 다른 재료의 관측 및 피팅이며 통합된 die attach 물성 범위가 아니다. 자료가 특정 실험의 범위를 나타낼 뿐 전체 작동 창을 의미하지 않는다.

| 논문/재료 | 보고 수치 및 계측 조건 | 사용 가능/한계 | URL |
|---|---|---|---|
| Müller et al., 2022/2023, Elbesil B 2.000.000 고점도 실리콘 오일 | 회전+모세관 레오미터; γ̇<1 s⁻¹에서 거의 Newtonian 1744 Pa·s; 약 3 s⁻¹에서 약 1500 Pa·s. 계산 마지막 최대 10 s⁻¹, 평균 약 3 s⁻¹. | Fig. 20, §4.2.1. 경화 없는 모사유체. 온도·lot 불확도 상세 not found. | https://doi.org/10.1007/s42757-021-0125-3 |
| 동일 연구, 링 패턴 | 간극 5→0.4 mm, 0.1 mm/s, 유리판, 질량 계량, 힘/영상 동시 기록. 40×40 계산 격자. | 포켓 개방 과정 벤치마크; 수동 도포로 정량 반복성 제한. | https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf |
| Almeida et al., 2026, 상용 2K 구조용 epoxy | ρ 약 1060 kg/m³; 20 °C, 50 mm 평행판 레오미터, 0.01–100 s⁻¹ 로그 스윕. BCY η_0=1827.1, η_inf=86.5 Pa·s, λ=37.57 s, n=0.3, a=2.4. | Table 1, Fig. 2. 피팅값이지 양쪽 plateau 모두 직접 측정했다는 뜻 아님. 계수 공분산과 lot 간 분산 not found. | https://doi.org/10.1007/s44245-026-00210-1 |
| 동일 연구, 압착 | 3 mm 초기 위치, 2.7 mm 하강, 0.3 mm 최종, 기본 0.1 mm/s 및 비교 0.5 mm/s, 영상 25 fps. | §2.5–3, Fig. 9–15. 실제 단일 고속 비교; 분산 띠 미제시. 다이의 µm급 BLT 외삽 금지. | https://doi.org/10.1007/s44245-026-00210-1 |
| Kamar & Hill, 2024, 자동차 1K epoxy/실란트 | 온도–시간 중첩용 정상/동적 실험 10–60 °C, 모세관 도포 측정. | BCY와 power-law 선택이 재료 의존. 수치 피팅 표 not found. | https://doi.org/10.1016/j.ijadhadh.2024.103754 |

2026 구조 접착 실험과 3D VOF 연구는 각각 시험한 경우에 벌크 레올로지의 중요성을 보였다. 이것은 반도체 표면의 접촉각, 산화막, 표면조도, 입자 스케일 효과가 항상 무시 가능하다는 결론이 아니다. 근거: https://doi.org/10.1007/s44245-026-00210-1 ; https://doi.org/10.1016/j.ijengsci.2026.104496 . 특히 구조용 epoxy 연구는 높은 속도 조건에서 힘 비교를 위해 높이 오차 42 µm를 가정했는데, 이는 장비 교정 증명서로 정한 불확도가 아니다(§3.2). 그 규모의 가정을 얇은 다이 접착층에 그대로 사용하면 안 된다.

**제안: 재료 계수 카드**에 source URL, source figure/table, 재료 식별자/lot, 혼합 후 시간, 온도, rheometer gap/geometry, shear range, 정상/동적 여부, 피팅 공분산, 가정, 독립 압착 실험 ID를 저장한다. BCY를 쓸 때 양의 점도 및 단조 경향을 검사한다. 유동곡선 전체와 다른 온도/aging의 유효성은 별도 검증. 충전재가 있는 다이용 실제 접착제의 BCY 5계수와 포켓 개방 예측을 동시에 독립 검증한 자료: not found.

## 5. (d) 원자료와 관측 모델 — 항공·복합재·금속 적층제조·솔더 검사

### 5.1 시간별 보이드의 원인을 분해하는 4D 검사

Gayot et al.(2024), *Acta Materialia* 281, 120449은 메타크릴계 복합재의 진공 함침/중합 과정에서 실험실 XCT로 시간에 따른 기공을 보았다. 출판사 초록/본문 발췌에서 시간 분해능 2분, voxel 약 20 µm, 초기 함침과 중합 수축의 기여를 분리하는 분석을 확인했다. Fig. 3–6, discussion. https://doi.org/10.1016/j.actamat.2024.120449 . 직접 전문은 403, 원시 동영상 및 측정오차 표는 not found. 이 시간 분해능으로 빠른 다이 접합 압착을 실시간 검증할 수 있다고 주장하지 않는다.

프리프레그의 크리프/회복과 내부 기공을 시간별로 CT 측정한 Alahmed et al.(2022)의 방법은 압착 중·압착 직후·경화 후를 분리하라는 근거가 된다. 해당 재료에서 첫 경화 유지 온도에서 2 h dwell을 준 시편의 기공이 가장 작았다는 보고는 해당 실험에 한정된다. https://doi.org/10.1016/j.coco.2022.101117 . 다이 접착의 경화 시간 또는 기포 감소 속도 계수로 전용 불가.

제안하는 상태 식(현상 분리만, 계수 추정 전에는 예측 아님):

$$
\dot m_{g,k}=\dot m_{\rm generation,k}-\dot m_{\rm escape,k}
-\dot m_{\rm dissolution,k}+\dot m_{\rm transfer,k}.
$$

각 항 [kg/s], m_g,k [kg]. 초기 포획은 k의 생성 이벤트, 연결/분리와 교환은 transfer 항과 이벤트로 구분, 생성은 경화 반응/휘발 성분에서 독립 측정한다. 경화 수축은 액체/고체의 별도 체적 상태 변화로 다룬다. 기체 생성·용해 계수의 특정 die attach 공개 측정: not found. 근거(다른 공정에서 단계 분해의 필요성): https://doi.org/10.1016/j.actamat.2024.120449 .

### 5.2 CT와 초음파를 같은 면에서 비교한 항공용 접착 쿠폰

Pulipati, Kokkada Ravindranath & Jack(2023 온라인/2024 권호), *Polymer Composites* 45(3), 2324–2336, https://doi.org/10.1002/pc.27922 . 공개 출판사 본문/표 발췌에서 Loctite 9309NA paste, CFRP/GFRP/Al 쿠폰, 설계 gap 0.254–1.27 mm, 18개 쿠폰 및 27회 검사 확인. 두 직교 면에 대해 UT와 XCT를 비교하였다. 저자 전체 요약의 typical error 0.081 mm(81 µm), 결론의 평균 오차 약 0.08 mm, 표준편차 0.04 mm, CT voxel 0.035 mm는 **검사 방법 간 비교**이지 die attach에 대한 교정 불확도가 아니다. 같은 쿠폰 양면을 따로 센 검사 횟수를 독립 시편 27개로 착각하지 않는다.

| 공개 표에서 확인한 예 | 관측/오차 [mm] | 위치/출처 |
|---|---|---|
| FG:1, scan side 9 | CT 수평 1.91, 수직 1.92 | Table 5: https://4spepublications.onlinelibrary.wiley.com/doi/10.1002/pc.27922 |
| FG:1, scan side 9 | UT–CT 보고 오차 수평 0.03, 수직 0.05 | Table 8: https://4spepublications.onlinelibrary.wiley.com/doi/10.1002/pc.27922?af=R |
| CF:1, scan side 9 | 수평 0.05, 수직 0.07 | Table 7: https://4spepublications.onlinelibrary.wiley.com/doi/10.1002/pc.27922?af=R |

위 표에서 CT 실제 측정값을 명목 gap으로 대체하지 않는다. 전체 스캔 raw A-scan/CT 볼륨, 음속의 독립 교정 불확도 및 동일 die void 면적률: not found. 원문 표 발췌는 확보했지만 전체 웹페이지 직접 열람은 제한되었다. 이 측정 해법은 큰 쿠폰에 맞는 정확도를 제공했을 뿐 µm급 다이 BLT 요구에 충분하다는 증거가 아니다.

초음파 두께의 간단한 물리 관측식(정상 입사·왕복 시간 지연을 분해할 수 있는 경우에 한해):

$$
h=\frac{c_a\Delta t_{\rm echo}}{2},\qquad
u_h^2\simeq \frac{\Delta t_{\rm echo}^2u_c^2+c_a^2u_{\Delta t}^2}{4}.
$$

c_a [m/s]은 접착층 종파 음속, Δt_echo [s]는 두 경계 반사 도착의 차, u는 표준불확도(입력 독립 가정). 실제 다층 파형 중첩·기판 경계·음속의 경화 의존은 보정 필요. 이는 UT 계측의 이상화이며 위 논문의 전체 신호처리 알고리즘이 아니다. https://doi.org/10.1002/pc.27922 . 대상 접착제 c_a(T,경화도) 및 초박층의 검출 한계: not found.

### 5.3 접착층 기공·단면과 최종 기능의 연결

Guin et al.(2025), *Composites Science and Technology* 261, 111025은 탄소섬유/epoxy 피착재와 toughened epoxy film 접착의 CT 및 광학 현미경을 사용하고 Mode I 파괴인성을 조사했다. 공개 발췌 Fig. 6에는 BLT와 void content를 기능 응답에 연결한 결과가 있으며, 명목 조건 평균 BLT 0.28 mm, 평균 기공 약 0%, 파괴인성 1.14±0.12 kJ/m²(n=4)의 보고값이 있다. ±의 세부 통계 정의는 이번 확인에서 not found. https://doi.org/10.1016/j.compscitech.2024.111025 . 논문 전문/원시 CT 및 개별 기공의 투영 면적률, 압착 이력: not found. 필름 접착의 파괴인성 숫자를 액상 die attach의 불량 또는 수명 함수에 넣지 않는다. 전이할 것은 **같은 결함률이라도 두께·형상·위치와 후속 기능을 독립 측정하여 연결**하는 실험 설계이다.

### 5.4 적층제조의 분할 불확도와 원시 자료 사용

Spaeth et al.(2024), NASA Langley, SPIE Smart Structures, 공개 기술논문: https://ntrs.nasa.gov/api/citations/20240002879/downloads/spie_smart_structures_2024_final.pdf?attachment=true . Ti-6Al-4V 분말베드 시편의 CT를 Otsu 및 ML 분할로 비교하고, 독립 표면 프로필로 깊이를 대조했다. Fig. 5–6 및 Table 2–3; 18개의 표면 개방 기공을 대조하였다. Table 2 발췌에 kNN 1.62%, MLP 1.40%, random forest 1.49%의 체적 기공률이 보고된다(같은 CT 분할 결과). 차이 0.22 pp는 알고리즘 간 관측 차이의 예시이지 표준불확도나 다이 보이드율 허용오차가 아니다. 원시 CT 다운로드는 not found. PDF 텍스트를 열었으나 screenshot 호출 실패.

Kafka et al.(2024), *Experimental Techniques* 48, 1101–1116, https://doi.org/10.1007/s40799-024-00715-y 는 IN718 시편 2개의 voxel edge length를 각각 3.72±0.1 및 3.57±0.1 µm로 보고하고 Fig. 9의 기공 체적 구간에 픽셀 크기와 분할 민감도를 반영했다. 임계값을 최적값 대비 ±5% 변화시킨 것은 그 논문의 근사 절차이지 95% 신뢰구간 보장이 아니다. 원시 자료 및 도구 재사용의 후보: Kafka et al.(2022), IN718 변형 XCT 데이터셋 https://doi.org/10.18434/mds2-2512 (관련 논문/공식 페이지 https://www.nist.gov/publications/x-ray-computed-tomography-analysis-pore-deformation-in718-made-directed-energy ), Moser, Kafka, Landauer(2023) IMPPy3D https://doi.org/10.18434/mds2-2806 . DOI 메타데이터/참고문헌 확인, 실제 다운로드는 도구 접근 실패; 따라서 데이터 재현 실행은 하지 않았다. 금속 자료는 분할 코드/단위/기공 크기 검증용이지 die 재료 보정용이 아니다.

**제안: 영상 관측의 공통 API.** 3D mask M_g(x,y,z)∈{0,1}, intended ROI A_int [m²], gap volume V_int=∫h dA [m³]으로

$$
\phi_{\rm proj}=100\frac{\int_{A_{\rm int}}\mathbf1(\exists z:M_g=1)\,dA}{A_{\rm int}},
\qquad
\phi_{\rm vol}=100\frac{\int_{V_{\rm int}}M_g\,dV}{V_{\rm int}}.
$$

둘 다 [%]이나 분모·측정 차원이 다르다. 한 CT 단면 면적률도 별개로 저장. 투영 겹침은 합집합으로 처리한다. CT를 보이드 투영 마스크로 변환한 뒤 X-ray/C-SAM과 동일 ROI 좌표로 등록해 비교한다. 동일한 크기에서 영상 해상도, 대비, threshold, 깊이 gate가 다른 경우 같은 결함을 반드시 검출한다고 가정하지 않는다. 근거: https://ntrs.nasa.gov/api/citations/20240002879/downloads/spie_smart_structures_2024_final.pdf?attachment=true ; https://doi.org/10.1007/s40799-024-00715-y .

각 장비별 측정식 예시 y_m=H_m(x;ψ_m)+e_m에서 x는 실제 공간 상태, H_m은 projection/PSF/게이트/분할로 구성된 측정연산자, ψ_m은 독립 교정 파라미터, e_m은 나머지 측정 오차(각 y의 단위). 검출 확률 POD(d,c,z)=P(검출|결함 크기 d [µm], 대비 c, 깊이 z [µm])와 오검출 비율을 알려진 결함 시편으로 산정한다. POD의 분모는 해당 크기/대비/깊이 구간에서 참결함으로 확인된 수이며 정상 영역에서의 오검출은 별도 집계. 누락을 0% 결함으로 단정하지 않는다. 실 다이 재료/장비의 POD 곡선과 절대 불확도: not found.

### 5.5 2D 투영과 3D 부피가 다르다는 실제 솔더 사례

Rigaku(기관 저자, 2025년 4월), application note RACCT9035, *Solder Voids in PCB*, 공개 PDF p.2(§2, CT 단면 및 분할 그림): https://rigaku.com/hubfs/2024%20Rigaku%20Global%20Site/Resource%20Hub/Applications%20Library/PDF/155702382419.pdf . 세 접합의 평균 누적 투영 면적률 15.8%와 제시된 3D 보이드 부피율 7.7%가 다르게 보고된다. 평균 투영값과 3D 사례의 정확한 시편별 대응/불확도는 not found; 두 수치의 비를 일반 환산 계수로 쓰지 않는다. 제조사 기술자료이며 독립 연구/표준으로 등치하지 않고, 자료에 언급된 솔더 IPC 허용값도 접착제 제품에 적용하지 않는다. PDF 추출 본문과 그림 설명을 읽었으나 원 그림 screenshot은 실패했다.

### 5.6 데이터 재사용 등급과 지금 찾지 못한 항목

| 공개 자료 | 위치, 읽은 수준 | 검증할 수 있는 것 | 부족한 것 |
|---|---|---|---|
| Müller 2022/23 https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf | Fig. 19–23, 27–28, §4.2, PDF 본문 | 포켓의 개폐 순서 및 힘 곡선 비교 | raw 영상/좌표/질량/센서 불확도 not found |
| Almeida 2026 https://doi.org/10.1007/s44245-026-00210-1 | Table 1,3; Fig. 2,7,9–15; HTML 전문 | BCY 계수, 힘–높이 및 퍼짐 비교 | 개별 시편 원시 시계열 CSV와 독립 height 오차 예산 not found |
| Pulipati 2024 https://doi.org/10.1002/pc.27922 | Table 5,7,8; 출판사 본문 발췌 | UT–CT 두께 교차 계측 | 다이 접착 void mask/음속/게이트 보정 not found |
| Guin 2025 https://doi.org/10.1016/j.compscitech.2024.111025 | Fig. 6, 초록/결론 발췌 | 구조 접착 CT 물성과 기능의 관계 | 원시 단면, 압착 이력, 세부 불확도 not found |
| Rigaku 2025 https://rigaku.com/hubfs/2024%20Rigaku%20Global%20Site/Resource%20Hub/Applications%20Library/PDF/155702382419.pdf | p.2, PDF 텍스트 | 투영과 체적 분모 비교 | 실제 다이 접착/교정 uncertainty not found |
| Kafka 2024 https://doi.org/10.1007/s40799-024-00715-y | Methods, Fig. 9, HTML 전문 | CT voxel/분할/기공 변형 불확도 방법 | 실제 다이의 acoustic/X-ray 동시 원시 데이터 not found |

따라서 이웃 분야에서도 완전한 die attach 입력 이력, 실제 BLT 단면과 C-SAM/X-ray void-area 원시 쌍, 측정 불확도가 동시에 제공되는 공개 holdout은 확보하지 못했다. 일반 보고서의 직접 반도체 단면/보이드 자료를 버리는 것이 아니라 이 표의 방법을 덧붙인다.

## 6. (e) 동결 검증과 제어/OR/ML — 오차를 줄이는 것과 의사결정을 통과시키는 것을 구분

### 6.1 NASA(2024) 및 의료기기 FDA(2023)의 위험 기반 검증

NASA-STD-7009B(2024-03-05), *Standard for Models and Simulations*, https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; 공개 원문 https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf . 검증 데이터로 확인된 범위와 실제 사용 범위를 구분하고, 결과 신뢰성 평가를 모델 능력 평가와 사용 결과 평가로 나누는 접근을 확인하였다(문서 변경 이력, validation factor/Table 9). 프로그램별 수용 기준과 승인 책임은 문서의 일부이다. FDA의 2023년 11월 최종 지침 *Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions*는 물리 기반 모델의 사용맥락 및 위험에 맞춰 신뢰성 증거를 정하도록 권고한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . 두 기관의 적용 범위가 우리 제품에 직접 규제상 의무라는 뜻은 아니다.

TAKT 전이(제안): 동일 모델이 시각화용, 레시피 순위용, 정량 공정 제어용에서 다른 증거 등급을 가져야 한다.

| 사용 목적 | 필요한 검증 증거 | 허용하지 않을 주장 |
|---|---|---|
| 학습용 시뮬레이션 | 물질 수지, 방향성, 시간 분할·상태 복원, 대표 실험의 기전 | 실제 불량률 예측 |
| 공정 레시피 후보 선별 | 검증 창 내 독립 조건의 BLT·포켓/관측 오차와 후보 순서 비교 | 미검증 재료/형상에서도 최적 |
| 공정 변경의 정량 승인 | 실제 lot/장비 holdout, 출력별 계측 불확도, 사전 수용 기준과 위험 책임 | 안전/수율 자동 보장 |

검증 범위를 하나의 점수로 합치지 않고 output별 D_valid(h), D_valid(void), D_valid(F)와 의도한 적용 범위 D_use를 기록한다. 조건 벡터 x가 각 검증 집합과 다르면 OOD(out-of-domain) 표기를 붙인다. 구간 외삽은 별도의 증거와 승인 필요. 기관 지침을 응용한 내부 설계이며 특정 기관 인증을 획득한 것이 아니다.

### 6.2 공개 재현 벤치마크 B-AIR: 공기 포켓 개방을 재현하되 blind라고 부르지 않기

Müller et al.의 §4.2 실험을 **공개 개발 벤치마크**로 지정한다. 입력: 실리콘 오일, 유리 기판 링 형상(초기 사진 Fig. 23), h(t)=5−0.1t [mm]의 이상적 장치 하강 이력, 0≤t≤46 s(논문 속도/시작·종료 높이에서 계산). 논문의 이미지 t0는 최초 접촉 시각이므로 장치 하강 시작 시각과 다르다. 독립 레올로지 1744 Pa·s 저전단 근사. 실제 도포량/고해상도 형상 및 전체 하중 이력 CSV는 not found. 입력 부족 상태에서 그림을 수치 재현했다고 주장하지 않는다. https://doi.org/10.1007/s42757-021-0125-3 .

| 출력 | 논문에서 읽은 공개 기준값 | 오차 단위/해석 |
|---|---|---|
| 포켓 외부 개방 시 gap | 실험 약 0.54 mm, Fig. 22; 계산은 약 0.02 mm 더 큰 gap에서 개방, Fig. 28 | µm; 약 +20 µm는 기존 논문 계산과 실험 차이 |
| 개방 시 힘 감소 | 실험 약 2 N, 계산 약 3 N | N; 크기 차이 약 +1 N |
| 포켓 이동·개방 방향 | 초기 링의 약한 부분을 통해 개방, Fig. 21,27 | 이벤트의 순서/위치, mask overlap |
| 후기 힘 | 상수 점도 계산에서 약 15% 높은 경향(저자가 점도 차이와 관련해 설명) | N 및 상대오차; 독립 불확도 아님 |

모든 기준값: https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf (pp.42–47, Fig. 20–28). 공개된 결과를 본 상태이므로 **held-out 검증 아님**. 이 수치를 acceptance tolerance로 역설정하지 않는다. 실제 모델 실행/디지타이징은 하지 않았다.

### 6.3 신규 사전등록 holdout H-ADJ: 포켓 개폐 및 힘 이력의 동시 독립 시험

**제안 — 결과가 아직 없으므로 acceptance 판정도 아직 없다.** 기존 보고서 H1(스칼라 BLT)과 H2(패턴별 보이드)를 보완하기 위해, 단순 종점 이외에 포켓 개폐 이벤트와 실제 힘 파형을 holdout에 추가한다. 근거: https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .

| 항목 | 사전 고정 설계(값들은 시험 제안, 실제 공정 규격 아님) |
|---|---|
| 기판 및 재료 | 먼저 투명 강체 쿠폰/비경화 모사유체로 관측 기술을 검증, 다음 실제 Si/금속 및 지정 생산 접착제에서 독립 시험. 예시 의도 면적 5×5 mm². |
| 도포량 | 1.0 µL 목표, 각 시편의 질량/밀도/프로파일로 실측 입력. 25 mm² 전면 충전 기준 40 µm 상당; 유출·미충전 가능하므로 실제 40 µm 완전 젖음으로 가정하지 않음. |
| 패턴 | 단일 연결·열린 고리·닫힌 고리, 패턴과 volume을 독립적으로 통제. 닫힌 고리 내부 압력이 무조건 높다는 순위는 사전에 결과로 고정하지 않음. |
| 입력 이력 | 위치 제어: t=0은 약정 기준 첫 접촉 h=120 µm, t=0–2 s에 40 µm까지 선형 하강(40 µm/s), 2–4 s 유지, 이후 장비 실제 이탈. 초기 높이/도포 형상과 첫 접촉 정합 여부 확인. 가능한 장비인지 별도 점검. 실제 z(t), T(t), 초기 기포 및 p_atm를 입력으로 동결. F(t)는 예측 대조용 관측이므로 피팅 입력으로 사용하지 않음. |
| 힘 제어 보완군 | 개발 데이터에서 안전한 힘 범위를 먼저 확인하고, holdout에서 미사용 힘 램프/유지 이력을 사전 선정하여 F(t)를 입력, h(t)를 출력으로 검증. 실제 힘값은 장비와 재료 미지정으로 not found. |
| wet 관측 | F(t) [N], 최종 h [µm](독립 계측), 포켓 mask/개방 시각 [s] 및 gap [µm], 유출량 [µL]. 열린 공기와 trapped air의 분모 명시. |
| cured 관측 | 실제 제품의 독립 경화 recipe에 따른 T(t)/시간과 별도로 CT/X-ray/C-SAM을 같은 시편에서 기록하고 선택된 단면으로 비교. 실제 경화 이력 및 계수 not found. |
| 독립 분리 | 레오미터 시편, 센서 교정 시편, 개발 패턴/장비 run, 통계 보정 시편, 최종 holdout을 식별자로 분리. 가능한 다른 생산 lot를 사전에 지정. 같은 다이의 영상 픽셀을 train/test에 나누지 않음. |
| 동결 산출 | 입력·물성·코드/격자/시간스텝·관측 연산자·허용오차·예측 파일의 hash 및 시간, 블라인드 해제 조건, 결측/실패 처리. |
| 무효화 | 실제 초기 조건 불일치, 계측 불포화/누락, 시험 창 밖 또는 붕괴된 모델 가정이면 invalid와 원인 기록. 반대로 불리한 결과만 사후 제외 금지. |

기체가 빠르게 압착되는 동안 실제 독립 h(t), F(t), 영상 시각을 동기화한다. 물리 상태의 진실을 확보하지 못하면 결과를 구간 또는 미측정으로 남긴다. 이 holdout의 실제 수치 결과, 정량 오차: **not found (시험 미실시)**.

### 6.4 오차의 단위·분모와 사전 허용폭

N은 독립 시편 수, i는 시편, t_j는 사전 선정한 시간, m_ij는 기준 측정, s_ij는 예측이다. F·h 시계열의 시간격자에 대한 RMSE를 시편별로 먼저 계산:

$$
E_{i,y}=\sqrt{\frac{\sum_{j=1}^{M_i} w_{ij}(s_{ij}-m_{ij})^2}
{\sum_{j=1}^{M_i}w_{ij}}},\qquad
\overline E_y=\frac{1}{N}\sum_{i=1}^N E_{i,y}.
$$

w_ij는 사전 정한 양의 가중치(균일 샘플이면 1, 시간 적분 근사면 간격 [s]), M_i는 해당 시편 비교 가능 시각 수. y=F이면 N(뉴턴), h이면 µm, 면적률이면 pp. 관측시각 결측은 사전 정의 규칙으로 처리. 여러 프레임을 독립 시편 N으로 세지 않는다. 마스크 비교는

$$
IoU=\frac{|M_{\rm pred}\cap M_{\rm meas}|}{|M_{\rm pred}\cup M_{\rm meas}|},\quad
e_{\rm open}=t_{\rm open,pred}-t_{\rm open,meas}.
$$

IoU는 면적 또는 동일 면적의 픽셀 개수의 비 [무차원]; 둘 다 빈 mask인 경우 별도 합의한 true-negative로 표기하고 평균 IoU 분모 정책을 명시. 개방 자체가 누락되면 e_open를 0으로 채우지 않고 event miss로 별도 실패 집계. 포켓의 예상/실측 mask는 같은 관측 연산자 아래에 비교. 이 정의는 우리 시험 설계이며 공간 검증 근거는 https://doi.org/10.1007/s42757-021-0125-3 ; https://ntrs.nasa.gov/api/citations/20240002879/downloads/spie_smart_structures_2024_final.pdf?attachment=true .

허용폭은 공정 허용 규격의 일부를 모델 오류 예산으로 배분해 결정한다. 예를 들어 BLT 후보 A/B의 차이를 최소 10 µm 구별해야 한다면 각 후보에 5 µm 미만의 보수적 예산을 배정하는 방식(예시, 제품 규격 아님). 포켓 개방 시점은 장비 제어 결정에 필요한 시간 해상도와 sensor synchronization으로 δ_t를 정한다. 결함 면적의 1 pp 차이를 활용하려면 영상/분할의 불확도와 샘플 분산을 독립 측정하여 해당 의사결정이 가능한지 먼저 확인. 공통 허용폭의 산업 합의 값: not found. 근거(사용목적별 판정 계약): https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

통계 검증 제안: bias의 등가성 판정에는 미리 지정한 ±δ와 90% 양측 신뢰구간(정규 독립 근사, α=0.05 양측 등가검정에 대응)을 사용할 수 있다. 예시 수식, N≥2, e_i [관측량 단위], 표본표준편차 s_e:

$$
CI_{90}=\bar e\pm t_{0.95,N-1}s_e/\sqrt N .
$$

구간 전체가 (−δ,δ)에 포함될 때만 평균 bias 등가성 통과. 평균 bias가 작아도 개별 절대오차나 void 누락이 클 수 있으므로 MAE/RMSE, 누락률, 필요하면 개별 예측 구간을 별도로 검사한다. 오차 독립/분포 가정이 맞지 않으면 lot 단위 설계/추론이 필요하다. 해당 식은 일반 t 구간에서의 본 연구 판정 설계이며 NASA/FDA가 이 δ나 CI를 지정한 것은 아니다. 최근 분야의 모델 위험/불확도 근거 https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://doi.org/10.1561/2200000101 . 허용폭을 결과 공개 후 조정하지 않는다.

### 6.5 ML: PFGM으로 학습하되 PFGM 정답과 실험 정답을 혼동하지 않는다

Scholtes et al.(2025), *Applied Intelligence* 55, 505, https://doi.org/10.1007/s10489-025-06340-5 는 PFGM으로 생성한 분포를 CNN 학습에 사용하고 정방향/역방향 조합을 연구했다. §2.4 및 Table 5의 정방향 비교용 120개 수작업 패턴은 별도 PFGM 참조 데이터이며, 실제 다이 실험 120개가 아니다. inverse mapping이 여러 초기 패턴에 대해 같은 종점 분포를 가질 수 있다는 문제를 해결하는 발상은 유용하다. 실 다이 접착의 독립 holdout에 대해 CNN 오차가 어느 수준인지는 not found. 논문 직접 열기는 실패했지만 출판사 본문 발췌로 해당 절을 확인하였다.

**제안:** 초기 도포 패턴을 역설계할 때, 물리 해를 대신하는 대신 후보를 만드는 모델로 배치한다. 다음 두 손실(논문의 underfill/total deviation 발상을 바탕으로 우리 엔진에 맞게 정의; 논문 Eq. 7–8의 분모와 동일하다고 주장하지 않음):

$$
d_u=100\frac{\sum_i A_i[\theta_i^*-\theta_i]_+}
{\sum_i A_i\theta_i^*},\qquad
d_a=100\frac{\sum_i A_i|\theta_i^*-\theta_i|}
{\sum_i A_i\theta_i^*}.
$$

A_i [m²], θ_i^*∈[0,1]는 목표 충전율, θ_i는 예측 충전율, [z]_+=max(z,0); 목표 면적>0. 동일 gap의 영역이며 바깥 ROI에도 θ_i^*=0을 배치해 overflow를 합산한다. 각각 [%]; h가 공간적으로 다르면 A_i h_i를 가중치로 바꿔 체적 지표로 명시한다. underfill과 trapped gas는 다른 상태. d_u/d_a가 0이라고 해도 경화 후 기포 0이 보장되지 않는다. 근거: https://doi.org/10.1007/s10489-025-06340-5 ; https://doi.org/10.1007/s42757-021-0125-3 .

다충실도 학습의 제조 사례 Cleeman et al.(2023), *Journal of Materials Processing Technology*, 118125, https://doi.org/10.1016/j.jmatprotec.2023.118125 (출판사 초록, 전문 접근 제한)은 저충실도 물리를 데이터 획득에 활용했다. 연구에서의 비용 절감 수치를 우리 엔진에 이전하지 않는다. 제안하는 분리:

$$
\hat y(x)=f_{L1}(x)+\hat b(x),\quad b_i=y_{{\rm exp},i}-f_{L1}(x_i).
$$

x는 도포/물성/하중/형상 입력, y는 각각 BLT [µm] 또는 보이드율 [%], b는 실측 기반 잔차. b를 보정해도 독립 물성값을 변경하지 않고 물리-관측 불일치 추적에 사용한다. 실험이 없는 영역에서는 보정을 0으로 두더라도 '미보정·미검증'으로 표시. 동일 L1 출력에 대한 NN 오차와 L1 대 실험 오차를 분리한다. L2 역시 실험과 비교 전에는 고충실도 **계산**이지 물리 참값이 아니다.

### 6.6 통계적 예측구간과 운영 위험 — split conformal

Angelopoulos & Bates(2021 preprint/2023 *Foundations and Trends in Machine Learning* 16(4), 494–591), https://doi.org/10.1561/2200000101 ; 공개본 https://arxiv.org/abs/2107.07511 . 독립/교환가능한 표본 아래에서 예측 모델 위에 유한표본 주변적 coverage를 부여할 수 있는 split conformal 방법. Angelopoulos, Bates, Fisch, Lei, Schuster(2024), ICLR, *Conformal Risk Control*, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html 은 단조 손실의 기대값 제어로 확장했다. 다이 접착 적용 결과는 not found.

TAKT 예측구간 제안: 모델 피팅에 쓰지 않은 n개 교환가능한 독립 시편의 절대오차 r_i=|y_i−ŷ_i|, k=ceil((n+1)(1−α)), 정렬된 r 중 k번째 q(해당 순위가 n 초과면 무한대). 새 시편 예측구간

$$
C(x)=[\hat y(x)-q,\hat y(x)+q].
$$

r_i,q는 y 단위(µm 또는 pp), α는 사전 선택한 오포함 확률. 예를 들어 95% 목표에서 n=19이면 k=19, 최대 잔차; n=10이면 k=11이므로 이 단순한 방식으로 유한한 보장 구간을 얻지 못한다. 이는 식에 따른 예시이지 최소 실험량 일반 규격이 아니다. 사용 목적의 예측구간과 모델 정량 검증 허용폭은 다르다. 하나의 lot 내 연속 다이/픽셀을 독립 표본으로 부풀리거나 데이터 분포 변화·새 접착제에 교환가능성을 가정하지 않는다. 전체 coverage는 모든 패턴군의 조건부 coverage를 보장하지 않으므로 중요한 패턴별 별도 진단, OOD 표기 및 재보정이 필요하다. 출처: https://arxiv.org/abs/2107.07511 ; https://doi.org/10.1561/2200000101 .

### 6.7 OR/경제성: 레시피를 고르는 목적함수와 검증 목표를 분리

**제안:** 도포량, 위치/힘 궤적, 패턴을 x로 두고 최적화는 별도 단계에서 수행한다. 기존 접착 CNN의 패턴 최적화, NASA/FDA의 사용 위험에 따른 증거 개념을 결합한다. 출처: https://doi.org/10.1007/s10489-025-06340-5 ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

$$
\min_x J=c_V V_d(x)+c_t t_{\rm process}(x)+c_w V_{\rm escaped}(x)
$$

subject to

$$
h_{\rm lo}\le h(x)\le h_{\rm hi},\quad
\phi_{\rm void}(x)\le\phi_{\rm lim},\quad
F_{\rm peak}(x)\le F_{\rm lim},\quad x\in D_{\rm use}\cap D_{\rm valid}.
$$

V_d,V_escaped [µL], t [s], c_V,c_w [비용/µL], c_t [비용/s], J [비용], h [µm], φ [%], F [N]. 실제 제품의 비용·허용 규격은 not found; 다이 접착 실험 증거가 없는 경제 계수를 임의 도입하지 않는다. 검증된 예측구간이 있다면 구간 전체가 제약에 들어오는 후보만 자동 추천하고 그렇지 않은 후보는 실험 대기로 보낸다. coverage 보장이 특정 최적화로 선택한 x에서도 자동 유지된다는 주장은 하지 않는다. 특히 void 미검증이면 최적화 목적에 허위 0을 넣지 않고 해당 제약은 unknown으로 남긴다.

실험 배분(제안): L0 전수→L1 포획 위험/유효성에 따라 선택→L2 대표 난례→실제 실험은 불확도 및 최적 후보 순위 뒤집힘 가능성이 큰 조건에 집중. 알고리즘이 추천한 실험은 개발용이며 독립 최종 시험은 처음부터 별도 보관. 실험 설계와 검증 데이터 분리를 버리고 '최적화 성공'만으로 모델 타당성을 증명하지 않는다.

## 7. 확립/관행/논쟁 및 전이 제한

| 항목 | 판정 | 근거 |
|---|---|---|
| 좁은 gap의 깊이적분/유한체적 보존 | 확립된 가정 내 계산, 부분 충전의 계면법은 모델별 | https://doi.org/10.1080/00218464.2021.1895771 ; https://doi.org/10.1007/s42757-021-0125-3 |
| 포켓 이동 및 개방 | 해당 실리콘 오일 시험에서 실측·정성/부분 정량 비교; µm급 실 접착제 전이는 미해결 | https://doi.org/10.1007/s42757-021-0125-3 |
| 표면 에너지·조도보다 레올로지가 압착 저항을 지배 | 2026 구조 접착 실험 조건에서 지지. 반도체·접촉선·경화로 일반화하는 것은 미해결 | https://doi.org/10.1007/s44245-026-00210-1 |
| CT/C-SAM/단면 관측의 교차 검증 | 여러 분야의 실험적 방법. 실제 장비 uncertainty와 분모 일치 필요 | https://doi.org/10.1002/pc.27922 ; https://doi.org/10.1007/s40799-024-00715-y |
| PFGM 기반 CNN 역설계 | 수치 참조 기반 연구 결과; 다이 보이드 정확도 미검증 | https://doi.org/10.1007/s10489-025-06340-5 |
| 불확도·용도에 따른 검증 | 기관 지침으로 확립된 절차적 관행; 우리 제품에 직접 적용 의무는 아님 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| 교환가능성 기반 conformal | 수학적 보장은 가정 내 확립, OOD/최적 후보의 조건부 보장은 자동 성립하지 않음 | https://arxiv.org/abs/2107.07511 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |

## 8. 연구 한계 및 자료 접근 기록

- 기존 S114 파일의 본문과 출처 URL 목록을 읽어 신규 문헌 위주로 작성했다. 기존의 직접 die attach 계수와 검사 표준은 반복하지 않았다.
- 전문을 직접 열람한 핵심 자료: Müller et al. PDF, Almeida et al. (Discover Mechanical Engineering) HTML, Kafka et al. HTML, NASA-STD-7009B PDF, Spaeth et al. PDF, Rigaku PDF 추출 텍스트, Angelopoulos & Bates arXiv HTML. NASA 표준 변경이력은 screenshot으로 확인했다. Müller/Rigaku/Spaeth의 PDF 그림 screenshot은 요청했으나 접근 오류/캐시 실패로 확인하지 못했다. 그림 번호 및 수치는 본문/표의 서술에서 가져왔으며 픽셀을 추출하거나 원시 데이터를 재분석하지 않았다.
- 저널 접근 제한 자료는 출판사 초록/검색된 본문 발췌에 근거했다. Kamar, 2026 VOF, Gayot, Guin, Scholtes, Pulipati, Thibaudeau 등에서 전문 직접 접근 제한이 있었으므로 미확인 표·그림·원시 자료는 not found로 표시했다. 2021 GPFG의 수치 정확도 역시 출판사 초록에 나온 결과 범위만 사용했다.
- NIST 원시 데이터 DOI 후보의 실제 다운로드는 실패하였다. 공개 자료를 실행·재현하지 않았으며 이 보고서의 수치 예제는 수식 계산 또는 보고값이다. 2026년 발표를 포함하지만 모든 연도의 모든 연구를 포괄한다고 주장하지 않는다.
- L1의 완전한 GPFG 이산 방정식을 구현하거나 성능을 측정하지 않았다. 본문의 단순 유한체적/기체 포켓 모델, 레시피 선택, H-ADJ 조건 및 통계 판정은 제안이다. 실제 장비/재료의 입력 조건과 사전 허용폭은 제품 책임자가 승인해야 한다. 실험의 관측 오차·물성 공분산·계면 작동창이 없으면 정량 검증 완료로 분류하지 않는다.
- 가장 큰 미확인 항목: 실제 die attach의 독립 레올로지+힘/변위 전이+wet/cured 동일 시편 mask/단면+교정 불확도가 완비된 공개 holdout: not found. 실제 단위 공정의 포켓 개방/기체 생성 계수: not found. 모델 정확도와 경제성의 독립 실험 결과: not found.

## 9. 이 시각이 바꾸는 최종 권고–출처 매핑

| ID | 우리 사례에서 바꿀 것 | 출처 URL |
|---|---|---|
| ADJ-01 | L0 유지, L1은 윤활 기반 PFGM/GPFG로 포켓·공기 연결성·개폐를 계산. | https://doi.org/10.1080/00218464.2021.1895771 ; https://doi.org/10.1007/s42757-021-0125-3 |
| ADJ-02 | 도포 노즐 레올로지와 압착 레올로지 계측 분리, BCY 계수 독립 측정. | https://doi.org/10.1016/j.ijadhadh.2024.103754 ; https://doi.org/10.1007/s44245-026-00210-1 |
| ADJ-03 | 힘–위치 제어 모드, 영점/순응도와 실제 변위, slip 가정을 검증 계약에 추가. | https://doi.org/10.1007/s40799-024-00715-y ; https://doi.org/10.1080/00218464.2026.2685661 |
| ADJ-04 | wet 포획과 경화 생성/수축을 분리하고 단계별 영상 관측. | https://doi.org/10.1016/j.actamat.2024.120449 ; https://doi.org/10.1016/j.coco.2022.101117 |
| ADJ-05 | UT/CT/단면 동일 위치 교차 측정, mask 분할 및 voxel 불확도·POD 독립 평가. | https://doi.org/10.1002/pc.27922 ; https://ntrs.nasa.gov/api/citations/20240002879/downloads/spie_smart_structures_2024_final.pdf?attachment=true ; https://doi.org/10.1007/s40799-024-00715-y |
| ADJ-06 | 투영 면적률·체적 기공률·최종 기능을 구별; 솔더/필름 결과의 수치 전이 금지. | https://rigaku.com/hubfs/2024%20Rigaku%20Global%20Site/Resource%20Hub/Applications%20Library/PDF/155702382419.pdf ; https://doi.org/10.1016/j.compscitech.2024.111025 |
| ADJ-07 | 공개 포켓 개방 사례는 재현용으로, 새로운 H-ADJ 시험은 동결 holdout으로 사용. | https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 |
| ADJ-08 | 출력/용도별 검증창과 위험 기반 허용폭을 사전 설정, 미검증 상태는 보류. | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| ADJ-09 | ML은 후보 생성·다충실도 잔차 보정으로 한정하고 독립 실측을 유지. | https://doi.org/10.1007/s10489-025-06340-5 ; https://doi.org/10.1016/j.jmatprotec.2023.118125 |
| ADJ-10 | 충분한 독립/교환가능 자료에서 예측구간으로 의사결정 제약 보완, OOD와 미확인 계수는 abstain. | https://doi.org/10.1561/2200000101 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
