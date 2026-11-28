---
id: M127-webgpt-adjacent
question_id: M127
domain: manufacturing-processes
source: webgpt-adjacent
title: 부품 제전의 전위 감쇠와 이온 균형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_IONIZE 행의 공정 모델·실측 연결 한계
---
# M127 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M127 보완 연구 — 도장 전 이온화 이후 잔류 정전하: 다른 산업의 계측·축약 모델·검증 방법에서 가져올 것

- 조사일: 2026-11-29.
- 관점: 이웃 분야 및 2021–2026년 발전. 정전 분체도장, 에어로졸 계측, 고전압 절연 및 전자재료, 산업 센서, 데이터 기반 축약 모델, 우주·열유체 시뮬레이션 검증을 비교했다. 관련성이 낮은 경제·운영연구 문헌을 억지로 물리계수의 근거로 사용하지 않았다.
- 기존 보고서 확인: GitHub master의 M127/webgpt.md, blob 6c885d837cbaacef21f295db7771911cfafadab8, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M127/webgpt.md. 기존 보고서의 CPM 정의, Crowley(2004) 등가회로, Ohsawa(2005) 수송, Bae(2023) 표 및 보간 예제, 불확도 일반식을 되풀이하지 않고 새로운 자료와 전이 조건을 중심으로 보완한다.
- 표기: **확립** = 정의·보존식 또는 명시된 조건에서의 실험 결과, **관행** = 특정 분야의 시험·관리 관행, **조건부** = 이론·실험의 가정 및 적용 한계가 있는 주장, **제안/유도** = 이 보고서의 설계·계산, **not found** = 이 조사에서 확인하지 못한 근거. not found는 존재하지 않는다는 뜻이 아니다.
- 가정: 이온화 구간과 도장 구간을 분리한다. 금속 접지품, 고립 도체, 절연체/절연 코팅품은 서로 다른 상태 모델을 쓴다. 장치별 유효 이온화, 거리·자세·유동의 계측이 가능하다고 가정하되 공개 자료에 없는 계수는 입력 결측으로 유지한다. 수치는 별도 표시가 없는 한 문헌 조건 한정이다. 인화성 분위기 및 도장 안전 허용 기준은 이 모델로 판정하지 않는다. 표준 적용 범위: https://webstore.iec.ch/en/publication/68397.

## 0. 핵심 판정: 원래의 RC를 버리지 말고 상태와 관측을 분리하라

기존 M1(위치별 오프셋·감쇠율)이 최소 실행 모형이라는 판정은 유지한다. 다만 이웃 분야에서 확인한 세 가지 현상은 단순 RC에 상태 추가가 필요한 이유다.

1. 제전 구간에서 전압이 0에 가깝더라도 외부 전기장에 의한 유도/분극 전위와 자유전하가 서로 상쇄될 수 있다. 2025년 Ohsawa의 리뷰는 영 전하와 영 전압을 동시에 얻는 조건을 구분한다. 이는 이론적 주장 및 계측 문제이지 임의 도장품에서 영 전압을 달성하면 품질이 보장된다는 실험 결과가 아니다. https://www.sciencedirect.com/science/article/pii/S0304388625000683 ; https://doi.org/10.1016/j.elstat.2025.104096
2. 나노 전자재료와 고전압 절연 연구에서는 관찰 공간척도 및 재료 내부 과정에 따라 서로 다른 감쇠 모드가 나타난다. 가스상 전하 소멸 실험에서도 주변 이온이 고갈될 때 통상 감쇠모형이 실제보다 빠르게 예측했다. https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis ; https://www.sciencedirect.com/science/article/pii/S0304388624000378 ; https://experts.illinois.edu/en/publications/decay-of-electrostatic-charge-on-surfaces-due-solely-to-gas-phase/
3. 에어로졸 계측에서는 이온화 영역 안에서 정상 전하 분포가 형성된 뒤에도 하류에서 남은 이온과 접촉하며 전하 분포가 변한다는 실험이 있다. 2025년 Nishida 등의 결과에서 이 변화는 초 이하에서도 관측되었다. 도장품에 동일한 수치를 전이할 수는 없지만 종료 경계를 실제 도장 직전으로 옮길 근거는 된다. https://uwspace.uwaterloo.ca/items/d5e1f573-f060-443f-aaa8-60d1d19b26c4 ; https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download

| 증거 관점 | 기존 모형에 더할 것 | 채택 정도 |
|---|---|---|
| 2025 제전 이론 | 자유전하와 계측 전위의 관측연산자 분리 | 우선 설계 |
| 2024 산업 ESD 공간 시험 | 거리만이 아닌 위치·송풍 모드별 데이터, 검열·미측정의 분리 | 즉시 데이터 어댑터 |
| 2022–2025 이온 수송·에어로졸 | 잔류 이온의 상태, 이온화기 ON/OFF 후 기억 | 동특성 실측 있을 때 |
| 2023 미세 절연체 | 표면 전하의 공간 모드, 접지 뒷면/재료별 완화 | 절연품에 한해 시험 |
| 2023 분체도장 | 고충실도 근접장→경량 구역 경계값, 재주입 및 별도 품질 검증 | 오프라인 교정 아키텍처 |
| 2021–2023 안정 축약 모델 및 2024–2026 NASA V&V | 계수 비음수, 모델의 적용 맥락/불확도, 독립 시험 봉인 | 즉시 공통 엔진 계약 |

위 표는 출처에 기반한 설계 선택이다. 원 논문들에서 TAKT의 제안 알고리즘 전체를 검증한 사례는 **not found**.

## 1. 2021–2026년 타 분야의 변화와 전이 근거 지도

| 분야 | 저자·발표 연도·학술지/기관 | 이번 조사에서 확인한 내용 | 전이하지 않을 것 |
|---|---|---|---|
| 전자산업 센서 | Suriyan Srisongkham, Chonlatee Photong, 2021년호(웹 게시 2020-12-14), Engineering Access 7(1), 36–42 | 무선 이온 밸런스 센서·기록 시스템, 실험 결과와 기준 비교 | 연구용 센서 정확도를 전체 CPM의 정확도로 인정하지 않음. https://ph02.tci-thaijo.org/index.php/mijet/article/view/10.14456.mijet.2021.6 |
| 가스상 전하 완화 | Carter Heinert, R. Mohan Sankaran, Daniel J. Lacks, 2022, Journal of Electrostatics 115, 103663 | 자기부상으로 접지 경로를 제거한 후 이온 고갈에 따른 느린 감쇠 관찰 | 자연 가스상 실험 계수를 팬 송풍기 계수로 사용하지 않음. https://experts.illinois.edu/en/publications/decay-of-electrostatic-charge-on-surfaces-due-solely-to-gas-phase/ ; https://doi.org/10.1016/j.elstat.2021.103663 |
| 절연재/나노전자 | Mario Navarro-Rodriguez, Elisa Palacios-Lidon, Andres M. Somoza, 2023, Applied Surface Science 610, 155437(온라인 2022) | 공간 푸리에 모드별 완화, 표면·벌크 전도 분리, 실측 KPFM | SiO2의 나노스케일 전도도를 자동차 플라스틱에 전이하지 않음. https://doi.org/10.1016/j.apsusc.2022.155437 ; https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis |
| 제조 도장 | Tomas Johnson, Andrea Ruggiu, Melanie Quast, Karlheinz Pulli, Andreas Mark, Matthias Bader, Niklas Sandgren, Markus Cudazzo, Fredrik Edelvik, 2023, Journal of Electrostatics 125, 103843 | 이동 분체도장 건의 다중스케일 수치모형 및 평면/굽은 패널 도막 검증 | 음극 코로나 도장 건의 입자 대전 수치와 양극성 제전 전류는 다름. https://research.chalmers.se/en/publication/537751 ; https://doi.org/10.1016/j.elstat.2023.103843 |
| 실무 계측 | Simco-Ion, 2024-05-19, 기술회보 #24-520-STM | Model 5832, 송풍별 위치 그리드 감쇠/평균·피크 오프셋 측정 | 제조사 단일 제품 성능은 독립 실험 또는 실제 부품 성능이 아님. https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US |
| 절연체 리뷰 | Philippe Molinié, 2024, Journal of Electrostatics 129, 103930 | 전하 소멸·유도·전도·포획과 전압 감쇠 해석의 비유일성 | 모든 절연재가 단일 지수 또는 특정 멱법칙이라는 주장. https://www.sciencedirect.com/science/article/pii/S0304388624000378 ; https://doi.org/10.1016/j.elstat.2024.103930 |
| 이온 수송 | Robert T. Nishida, Tyler J. Johnson, Jason S. Olfert, 2025, Aerosol Science and Technology 59(5), 499–520 | 양극성 대전기 내 세 가지 영역 및 하류 전하 분포의 변화, 불확도 포함 | 에어로졸의 기본전하 개수/입자를 도장품 잔류전압으로 변환하지 않음. https://uwspace.uwaterloo.ca/items/d5e1f573-f060-443f-aaa8-60d1d19b26c4 ; https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download |
| 고전압 절연 | Yuesheng Zheng, Qinfeng Liao, Bing Deng, Yilong Wang, Yuriy V. Serdyuk, 2025, CSEE Journal of Power and Energy Systems 11(4), 1883–1890(온라인 2022) | FR4·PMMA·PVC 배리어의 표면전위 감쇠와 물성 역산 | 물성 역산값을 독립 전도 실측이라고 보지 않음. https://research.chalmers.se/publication/547919/file/547919_Fulltext.pdf ; https://doi.org/10.17775/CSEEJPES.2021.07330 |
| 제전 원리 재검토 | A. Ohsawa, 2025, Journal of Electrostatics 137, 104096 | 제전기 자체 외부장이 유도전압 및 재대전을 유발할 수 있다는 이론 | 초록의 조건부 이론을 실제 도장품 검증으로 해석하지 않음. https://www.sciencedirect.com/science/article/pii/S0304388625000683 ; https://doi.org/10.1016/j.elstat.2025.104096 |
| 데이터 기반 축약 | Nihar Sawant, Boris Kramer, Benjamin Peherstorfer, 2023, Computer Methods in Applied Mechanics and Engineering 404, 115836(2021 공개 원고) | 안정성 편향·대칭·정부호 구조 보존을 이용하는 operator inference | 대규모 일반 ML로 소량 CPM 자료를 과적합하지 않음. https://arxiv.org/abs/2107.02597 ; https://doi.org/10.1016/j.cma.2022.115836 |
| 모델 신뢰도 | NASA-STD-7009B, 2024-03-05; NASA-HDBK-7009B, 2026-02-03 | 맥락별 수용 기준 및 모델 생애주기 신뢰성 관리 | 우주기관 표준이 도장 공정의 수치 허용 전압을 정한다는 해석. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |

2026년 자료에서 본 질문과 직접 관련되는 새로운 도장 전 이온화 CPM/실제 부품 짝지은 실험과 독립 계수는 **not found**. 2026년 자료의 채택은 NASA 핸드북의 검증 방법론에 한정한다. 이 연표는 이 조사의 확인 범위이지 전체 문헌을 망라한 계량서지 결과가 아니다.

## 2. (a) 공정 경계와 계측: 장비의 성능과 부품의 상태를 분리

### 2.1 제전 구간만으로 끝내지 않는 경계(제안)

입구 측정 A → 이온화기 영향권 내부 B → 기하 및 전기적 경계가 바뀌는 출구 C → 실제 도장 직전 D. A와 D의 부품 상태를 물질 변화의 입출력으로, B와 C는 기전 확인용 중간 관측으로 둔다.

에어로졸 분야 Nishida 등의 실험은 하류 시간의 중요성을 독립적으로 보여주고, Ohsawa의 리뷰는 외부장에 따른 유도와 원하지 않은 대전의 가능성을 제기한다. 이 두 근거로 부품 이온화 직후와 도장 직전의 관측을 각각 저장하도록 제안한다. https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download ; https://www.sciencedirect.com/science/article/pii/S0304388625000683

- 부품 재료/지그가 바뀌는 단계: 접지 연결/분리, 지그 이탈, 이동, 접촉 박리, 외부장 변경 이벤트.
- 전처리 구간에서 제전과 입자 제거를 별개 출력으로 관리. 도장 분체의 대전/도막 침착은 이후 공정 모델의 입력이지 제전 자체의 출력이 아니다. 분체도장 연구의 실제 검증 출력은 도막 두께이다. https://research.chalmers.se/en/publication/537751
- 절연체에서는 관측 지점 전압과 자유전하량이 같은 지표가 아님. Ohsawa(2025), Molinié(2024)와 IEC 재료 시험 구분이 근거다. https://www.sciencedirect.com/science/article/pii/S0304388625000683 ; https://www.sciencedirect.com/science/article/pii/S0304388624000378 ; https://webstore.iec.ch/en/publication/76893

### 2.2 추가 계측 계약

기존 보고서가 전압·거리·국소 풍속·시간·전력·공기 유량·온습도를 이미 정의했으므로 이번에는 관측의 **참조 상태, 공간성, 시간 기억**을 명시한다.

| 양 | 기호/단위 | 구체적 기록 및 측정 제안 | 근거 |
|---|---|---|---|
| 초기/종료 관측 전압 | y_A,j, y_B,j, y_C,j, y_D,j [V] | 부호 포함, 표면 구역 j, 센서 거리·각도·기준 접지·외부장 ON/OFF 상태를 함께 저장 | https://www.sciencedirect.com/science/article/pii/S0304388625000683 ; https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis |
| 독립 자유전하 | q [C], q_j [C] | 고립 도체를 교정 용량 또는 별도의 전하량 계측과 결합; 부품 절연 면의 공간 전하는 적절한 재료 전용 측정법으로 평가. 유도장 변화 시 전압과 구별 | https://www.sciencedirect.com/science/article/abs/pii/S0304388621001078 ; https://www.sciencedirect.com/science/article/pii/S0304388625000683 |
| 이온화 위치 | d_axial, r_lateral [m], θ [rad] | 방출면 기준 축방향 및 측방향 거리, 부품 자세와 차폐 마스크, 기구 CAD 버전 저장 | https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US ; https://research.chalmers.se/en/publication/537751 |
| 공기 흐름 | u_j(t) [m/s], Q(t) [m³/s] | 부품 위치의 풍속 및 가능하면 벡터, 전체 체적 유량/압력과 분리; 송풍 단계 이름은 별도 범주. 반복 위치에서 계측 | https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US ; https://www.iteh.us/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025 |
| 시간 | t_A,t_B,t_C,t_D [s] | 엔코더/PLC 및 로거의 동일 시간축, 실제 입력 변동 시각과 장치 안정화 상태 저장. 제전 노출 시간과 하류 이동시간 별도 | https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download |
| 이온 상태 | n_+(t), n_-(t) [m⁻³], I_+, I_- [A] | 양·음 이온 전류 또는 수밀도의 독립 측정이 가능할 때 채택, 계측기 포집 기하와 전기장 저장 | https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download ; https://www.sciencedirect.com/science/article/pii/S0304388625000683 |
| 평균 및 피크 | B_avg, B_hi, B_lo [V] | 동일 시간창의 평균과 실제 상·하 피크, 파형 또는 대역폭, 시험 창 길이와 필터를 기록 | https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US ; https://www.iteh.us/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025 |
| 전력/소비 | P [W], E [J], Q [m³/s] | 장치/공기 유틸리티 계측과 전하 상태 추정은 별도 채널. 전력은 전류 포집 효율의 대리량으로 쓰지 않음 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M127/webgpt.md ; https://research.chalmers.se/en/publication/537751 |
| 기준 시편 | C [F], V_ref [V], 소재·표면·지그 ID | 실제 부품 구역과 평판 CPM을 구분; OFF 대조 및 재배치 반복 | https://webstore.iec.ch/en/publication/68397 ; https://experts.illinois.edu/en/publications/decay-of-electrostatic-charge-on-surfaces-due-solely-to-gas-phase/ |

L [m]의 유효 노출 길이를 일정 선속 v [m/s]로 이동하면 t_exp=L/v [s]이고, 이동/정지 이력을 기록하면 t_exp=∫1_exposed(t)dt 이다. 여기서 지시함수는 특정 구역이 교정한 장치 영향권에 있을 때 1, 아닐 때 0이다. 단순히 방출기 전원이 ON인 시간과 다르다. 유틸리티 총계는 E=∫P(t)dt [J], W_air=∫Q(t)dt [m³]이며 각 처리 부품 수 N_parts로 나눈 J/part, m³/part는 원장상의 정규화량이다. 동시에 다수 부품이 처리되면 실제 전체 소비량을 먼저 계산한다. 수식은 정의 및 공학 설계이며 실측 효율 공식은 아니다.

2021년호 Srisongkham·Photong의 무선 측정 시스템은 자동 계측을 시도했으며, 공개 초록에 R²=0.944, 영점 이온 밸런스와 비교한 오류 수치 3.067–6.957 V가 나온다. 전압 변환 범위는 −35~+35 V로 보고했다. 이는 해당 장치의 센서 실험 성능일 뿐, 추적 가능한 교정 불확도나 ±1000 V 감쇠시험 성능이 아니다. 현장 로거는 자동화할 수 있지만 영점/스케일 교정과 표준 CPM 비교를 생략하지 않는다는 교훈을 전이한다. https://ph02.tci-thaijo.org/index.php/mijet/article/view/10.14456.mijet.2021.6

## 3. (b) 제어·물리 축약 모델: 최소 상태에서 선택적으로 승격

### 3.1 A0: 관측연산자를 분리한 M1(기존 모델 보완, 우선 채택 제안)

고정된 기하에서 부품 또는 도전판 전하 q [C]를 진짜 상태로 유지한다. 관측되는 전압 y [V]와 그 상태의 관계를 별도로 정의한다.

$$y(t)=q(t)/C_{\rm eff}(g(t))+V_{\rm ind}(g(t),E_{\rm ext}(t))+b_{\rm inst}+\varepsilon(t).$$

C_eff [F]는 기하 g(자세·접지·인접 도체)에 맞는 등가 용량, V_ind [V]는 외부 전기장 E_ext [V/m]에 의한 유도 전위, b_inst [V]는 센서 바이어스, ε [V]는 관측 오차다. 고정된 고립 도체의 선형 정전용량 근사이다. 절연체에서 q를 전체 부품 하나로 정의하여 모든 국소전압에 적용하는 것은 금지한다.

제안하는 상태 방정식은 다음과 같다.

$$\dot q=-k_q(q-q_\ast)+I_{\rm contact}(t),$$

$$q_{n+1}=q_\ast+(q_n-q_\ast)e^{-k_q\Delta t}+\frac{I_{\rm contact}}{k_q}(1-e^{-k_q\Delta t}).$$

k_q [s⁻¹] ≥ 0, q_* [C]는 해당 기하와 장치 상태에서의 순 전하 평형, I_contact [A]는 별도 접촉 대전 전류. 구간 내 계수와 연속 입력이 일정할 때의 해이다. k_q=0의 극한은 q_{n+1}=q_n+I_contact Δt. 순간 접촉·박리로 인한 Δq [C]는 별도의 사건으로 처리한다. q_*에 접촉 전류를 이미 반영한 경우 중복 합산하지 않는다. 외부장이 이온 전류에도 영향을 줄 수 있으므로 q_*와 k_q는 기하·장치 상태별로 교정한다.

고정 기하, 외부 유도 및 계측 오차가 무시되는 경우 y=V=q/C이고 q_*=CB가 되어 기존 M1으로 환원된다. B_obs만 측정했을 때 q_*를 독립적으로 아는 것은 아니다. 같은 위치의 전기장·전압 관측만으로 자유전하와 유도를 분리할 수 없는 경우에는 모델 출력에 unidentifiable을 표시한다. 출처: Ohsawa(2025) https://www.sciencedirect.com/science/article/pii/S0304388625000683; Molinié(2024) https://www.sciencedirect.com/science/article/pii/S0304388624000378; 기존 회로 근거 https://doi.org/10.1016/j.elstat.2003.11.006. 관측식과 상태식의 조합은 이 보고서의 제안이다.

**수학적 확인 사례(가상값, 실험 아님)**: C=20 pF, q=+2 nC, V_ind=−100 V라면 바이어스 없는 센서에서 y=0 V이다. 외부장만 제거하고 자유전하가 그대로 남으면 y=+100 V로 바뀐다. 이 사례는 y=0을 q=0으로 판정하는 코드가 실패함을 보이는 단위 시험이다. 실제 도장품의 V_ind 분포 및 유도전압 보정 계수는 **not found**.

오프셋을 평균으로만 쓰는 문제: 이온화 장치가 시간에 따라 극성을 바꾸고 공정 종료 시점이 특정 위상에 맞물린다면 평균 B_avg가 동일해도 순간 y(t_end)는 다를 수 있다. IEC 2025의 펄스 장치 피크 기록 및 2024 Simco-Ion의 평균·극값 자료를 참조하여 장치 파형을 별도로 기록한다. https://www.iteh.us/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025 ; https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US

### 3.2 A1: 이온 공급을 하나의 유틸리티 숫자가 아니라 두 저장고로(에어로졸·반응공학에서 전이)

Nishida 등의 2025년 논문은 방사성 양극성 에어로졸 대전기에서 이온화 이후 남은 이온으로 인한 하류 비평형 전하 분포를 측정했다. 공개 원고 Eq. 12의 수지와 Fig. 5–7을 확인했다. 239 nm 입자의 경우 내부 정상상태 평균 전하 약 −1 e/particle이 기존 이론의 −0.27 e/particle과 달랐으며, 하류에서 약 1 s 이내 평균 전하 크기가 거의 네 배 변했다. 이 숫자는 해당 입자·대전기 조건의 결과이지 고립 도체의 전압·도장품 감쇠율이 아니다. https://doi.org/10.1080/02786826.2025.2461161 ; https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download

가스 유효 구역의 공간 평균 이온 수밀도를 n_± [m⁻³]로 두는 축약 제안:

$$
\dot n_\pm=S_\pm(t)+\frac{Q}{\Omega}(n_{\pm,\rm in}-n_\pm)-\alpha n_+n_--\ell_\pm n_\pm-\frac{1}{\Omega}\sum_j J_{\pm,j}.
$$

$$
\dot q_j=e(J_{+,j}-J_{-,j})-G_{g,j}V_j+I_{{\rm contact},j}
+\sum_{l\ne j}G_{jl}(V_l-V_j).
$$

| 기호 | 정의 |
|---|---|
| Ω | 평균화 대상 공기 구역 체적 [m³] |
| Q | 공기 유량 [m³/s], Q/Ω는 완전혼합 근사 교환율 [s⁻¹] |
| S_± | 해당 극성 이온 생성 수율 [m⁻³ s⁻¹] |
| n_±, n_±,in | 구역 내부 및 유입 이온 수밀도 [m⁻³] |
| α | 양·음 이온 재결합계수 [m³/s] |
| ℓ_± | 벽·기타 소실을 나타내는 1차율 [s⁻¹], 극성별 |
| J_±,j | 부품 구역 j에 포집되는 해당 극성 이온 개수율 [s⁻¹] |
| e | 기본전하량 [C], 전류 부호는 양극성 수지에서 정해짐 |
| G_g,j, G_jl | 접지 누설 및 구역간 전도 [S] |
| V_j | 해당 구역의 물리적 전위 [V] |

J를 전류밀도 기호로 사용하는 문헌과 혼동을 피하기 위해 이 절의 J는 개수율이다. 표면 전류 밀도 [A/m²]와 다르다. 한 구역에서 모든 부품의 포집 합을 공기 저장고의 이온 감소로 차감해야 이온을 무한정 공급하는 오류를 줄일 수 있다. 벽과 유출 이온까지 포함한 전체 계의 전하 보존 검사를 한다. ODE가 n_±<0인 상태를 만들지 않도록 비음수 적분 또는 제한된 플럭스 갱신을 사용한다. 동일한 물리 기전의 감소량을 두 모듈에서 중복 차감하지 않는다.

국소 포집률의 한 후보는 J_±,j=A_j v_eff,±,j n_± 이다. A_j [m²]는 교정한 유효 포집 면적, v_eff [m/s]는 유동·드리프트·확산·차폐를 통합한 계수. n_± 및 v_eff는 독립 측정 없이는 곱만 식별될 수 있다. 단순 CAD 가시면적을 A_j의 측정값으로 취급하거나 v_eff=u로 고정하지 않는다. 전력 W→S_±의 보편 변환 및 실제 차폐된 도장품의 J 계수는 **not found**.

구역 사이의 이동은 다수 구역 교환 Q_ab [m³/s] 또는 단일 지연으로 표현한다. 단순 플러그 유동이면 t_adv=L/u, 완전혼합이면 t_mix=Ω/Q이다. 형상과 유동이 어느 근사에 맞는지는 시험으로 판정한다. Nishida 공개 원고는 특정 관형 기하에서 축방향 대류 시간 dt=dx/u로 축약하였다. https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download

도장품 전이에서 장치가 OFF가 되었다고 n_±를 0으로 덮어쓰지 않는다. S_±만 장치 OFF 상태 값으로 바뀌고, 저장고 상태는 수지에 따라 완화된다. 출구 하류를 별도 계수로 교정하면 동일한 평균 B와 D를 가진 두 장치도 다른 과도응답을 예측할 수 있다.

### 3.3 무차원 스크리닝: 적용 조건을 이름 붙이기(제안/유도)

다음은 실제 장비의 보편 임계치가 아니라 수지 항의 크기를 비교하기 위한 진단량이다.

$$K=k_{\rm ref}t_{\rm exp},\quad Da_{\rm rec}=\alpha n_{\rm ref}t_{\rm air},\quad Da_{\rm wall}=\ell t_{\rm air},$$

$$Da_{\rm load}=\frac{t_{\rm air}\sum_j J_j}{\Omega n_{\rm ref}},\quad Pe=\frac{uL}{D_i},\quad R_{\rm drift}=\frac{\mu |E|}{u}.$$

n_ref [m⁻³]는 선택한 극성의 기준 이온 수밀도, k_ref [s⁻¹]는 기준 감쇠율, t_air [s]는 유동 체류시간, ℓ [s⁻¹]는 손실율, J_j [s⁻¹]는 같은 극성의 포집율, D_i [m²/s]는 이온 확산계수, μ [m²/(V·s)]는 이동도, u [m/s]는 기준 풍속, L [m]은 유효 길이다. 분모가 0이면 undefined로 표시하고 해당 비교를 사용하지 않는다.

- K는 오프셋 기준 잔류량의 크기와 직접 관련된다. 일정 조건 단일 지수에서 r=exp(−K). 이 조건 밖에서 K가 같아도 결과가 같다고 보장하지 않는다.
- 재결합·벽손실·부품 부하 항이 무시될 수 없는 조건이면 n을 일정으로 취급하는 근사가 위험하다.
- Pe와 R_drift는 기류와 전기장/확산의 상대적 역할을 판단하기 위한 후보이다. 둘을 동시에 확인하고, 단일 풍량 인덱스를 충분조건으로 사용하지 않는다.

근거의 방향: Nishida 등 Eq.12 및 대류 시간, Heinert 등의 고립체 가스상 실험에서의 이온 고갈, IEC 2025 Annex A의 이온 고갈 설명. https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download ; https://www.sciencedirect.com/science/article/abs/pii/S0304388621001078 ; https://www.iteh.us/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025. 위 무차원식의 구성은 본 보고서의 수지 기반 유도이다. 실제 도장품에서의 각 지표 수치 경계 및 통계 신뢰구간은 **not found**.

### 3.4 A2: 절연 코팅·플라스틱의 공간 완화 — 고전압 및 나노전자재료에서의 모델

Navarro-Rodriguez 등(2023)은 평면 두 매질과 금속 뒷면 전극이 있는 얇은 막을 대상으로 벌크 전도와 표면 전도를 분리하고 공간 푸리에 모드별 감쇠를 해석했다. 원문 Eq. (7), (13), Fig. 1 및 3–5를 확인했다. https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis ; https://doi.org/10.1016/j.apsusc.2022.155437

$$
\widehat{\rho}_s(\boldsymbol\kappa,t)=\widehat{\rho}_s(\boldsymbol\kappa,0)e^{-t/\tau(\kappa)},
$$

$$
\frac{1}{\tau(\kappa)}=
\frac{\sigma_2\cosh(\kappa h)+(\sigma_1+\kappa\sigma_s)\sinh(\kappa h)}
{\epsilon_2\cosh(\kappa h)+\epsilon_1\sinh(\kappa h)}.
$$

ρ_s [C/m²]는 얇은 계면의 전하 밀도, 모자 표시는 2차원 푸리에 변환(변환 정규화에 따라 계수 단위가 달라지므로 엔진에 기록), κ=|κ벡터| [m⁻¹]는 공간 파수, h [m]는 막 두께, σ_1, σ_2 [S/m]는 상하 매질의 벌크 전도도, σ_s [S]는 2차원 표면 전도도, ε_1, ε_2 [F/m]는 유전율이다. τ [s]. 확산 항 및 능동 이온 주입이 없는 드리프트 전도 중심의 선형 모델이다. 유한 막과 뒷면 전극이 경계 조건이다. 논문에서 서로 다른 관찰 파수의 감쇠율을 이용하여 표면/벌크 전도도를 역산했다.

이 결과는 표면의 공간 구조와 관측 규모에 따라 감쇠율이 달라질 수 있음을 보여준다. CAD로부터 평면 근사를 사용할 수 있는 면·코팅 두께·접지 뒷면 여부를 식별하고, 다른 면에는 무단 이식하지 않는다. 절연 부품 전체에는 단순 푸리에 해석보다 구역별 보존 모형을 우선한다.

**구역 그래프의 구조 보존형 대안(제안):**

$$\mathbf q=\mathbf C(g)(\mathbf V-\mathbf V_{\rm ind}),\qquad
\dot{\mathbf q}=-\mathbf L_G\mathbf V-\mathbf G_g\mathbf V+\mathbf I_{\rm ion}+\mathbf I_{\rm contact}.$$

q [C] 벡터, C [F]는 기준 접지에 대한 적절하게 축약된 용량 행렬, L_G [S]는 비음수·상호적인 전도 간선 G_jl의 그래프 라플라시안, G_g [S]는 비음수 접지 전도 행렬, I_ion 및 I_contact [A]는 구역별 순 전류이다. 각 행 합이 0인 L_G이면 내부 구역 이동만으로 전체 자유전하가 소멸하지 않는다. 외부장 없는 고정 기하, 접지 기준이 잡혀 양의 정부호 C, 수동 대칭 전도, 외부 전류 0이면

$$\mathcal E=\tfrac12\mathbf q^T\mathbf C^{-1}\mathbf q\ [J],\qquad
\dot{\mathcal E}=-\mathbf V^T(\mathbf L_G+\mathbf G_g)\mathbf V\le0.$$

이는 전하/에너지 수지 기반의 수동성 시험 조건이다. 이온화기 또는 외부 전기장이 작동 중일 때 에너지가 항상 감소해야 한다는 뜻은 아니다. 움직이는 지그에서 C가 바뀌거나 외부 전위가 변하면 추가 일 항과 유도장이 필요하다. 전도성 물체 하나를 임의의 절연 구역처럼 분리하여 별개의 전위를 허용하지 않는다.

단일 평균이 놓치는 상태의 가상 사례: 두 구역이 +100 V와 −100 V이고 동일 면적이라면 면적평균 0 V라도 최대 절대값은 100 V이다. 도장 직전 지표는 평균만이 아니라 max_j|y_D,j| [V], 부호별 면적 가중 전위 분포, 공간별 허용 기준을 함께 기록한다. 전위와 자유전하량의 동등성을 보장할 수 없는 구역은 명시적으로 제외/추가 계측한다.

### 3.5 재료의 기억 상태: 다중 시정수는 대체 모형이지 원인 식별기가 아니다

Molinié(2024)의 리뷰는 절연체 표면전위 감쇠에서 내부 전하 이동, 포획, 분극, 표면 전도 및 가스 이온의 영향이 유사한 시간 응답으로 나타날 수 있다고 설명한다. 지수/멱함수/늘어진 지수를 적합했다고 해서 그 곡선이 유일한 물리 원인을 증명하지 않는다. https://www.sciencedirect.com/science/article/pii/S0304388624000378.

장시간 꼬리가 남는 소재에 대한 시험용 축약 모형:

$$
y(t)-B=\sum_{m=1}^{M} a_m e^{-t/\tau_m},\qquad
x_{m,n+1}=x_{m,n}e^{-\Delta t/\tau_m}.
$$

a_m [V]는 초기 관측 모드 진폭, τ_m [s]>0, x_m [V]는 각 모드의 상태. B [V]는 고정 외부 조건의 오프셋. 단일 기하, 한 번의 초기 대전 뒤 자유완화, 동일 부호의 단조 감쇠를 모델링할 때만 a_m에 같은 부호 제약을 둔다. 관측 부호 반전이나 분극 반응에는 별도 물리 상태가 필요하다. 변화하는 입력과 기하에서 이 식의 초기시간을 매번 재설정하면 기억 상태를 잃으므로 모드 상태를 저장하고 물리적으로 규정한 입력과 결합해야 한다. M 증가 전에 독립 반복자료가 필요하다.

늘어진 지수 exp[−(t/τ_0)^β]는 일정 조건의 기술적 적합 후보(τ_0 [s]>0, 0<β≤1)이다. β의 물리적 해석과 변화하는 입력에 대한 합성 규칙은 이 곡선만으로 식별되지 않는다. Molinié 리뷰가 제기한 모델 선택 문제를 받아들이되 실제 도장품의 β 범위는 **not found**.

### 3.6 산업 분체도장의 멀티스케일과 공통 엔진

Johnson 등(2023)은 분체도장 노즐 코로나의 복수 종 모형을 원거리 단일 종 모형으로 축약하고, 정상 상세 모형에서 구한 입자 분포를 이동 건 시뮬레이션에 재사용했다. 연구는 평면 및 서로 반대 방향으로 굽은 패널에서 측정한 도막 두께 선분과 비교한다. https://research.chalmers.se/en/publication/537751 ; https://www.sciencedirect.com/science/article/pii/S0304388623000529.

전이 제안:

- 오프라인 상세 장치/공기 모형: 선택된 노즐·풍량·모드에서 n_±, 포집 전류 및 기류/전기장 관측값을 추정하고 실측과 교정한다.
- 공통 엔진 온라인: 전체 도장 부스 CFD를 부품마다 재실행하지 않고 실제 측정된 구역별 경계값/축약 계수를 호출한다. 기하군, 팬 모드, 거리 및 관측 위치가 키이며 지원 범위 밖이면 상세해석을 요청한다.
- 구역 분할은 CAD의 평면/곡면/홈·지그·전극 역할로 제안하되, 차폐계수 자체를 CAD 광선 통과율 하나로 확정하지 않는다.
- 분체 도장의 원래 대전된 입자 분포, 음극 코로나 계수, 도막 두께 예측 정확도를 양극성 이온화 장치 및 도장 전 잔류전압으로 전이하지 않는다.

도장 모델의 관측량 예: 막 두께 h_coat(x) [μm], 두께 오차 RMSE_h=√(Σ(h_hat,i−h_obs,i)^2/N) [μm]. N은 독립 측정 위치 개수다. 이는 이후 도장 모듈에서 쓸 지표이며 본 연구에서 h_coat=f(q_residual) 관계의 자료는 **not found**. 검증된 제전 부품 전압과 도막 품질 사이의 인과 관계를 별도로 시험한다.

## 4. (c) 새로 찾은 계수·측정 조건·운영 범위

### 4.1 2024년 산업 CPM 공간 자료: 송풍이 빨라도 공간 전체가 빨라지지 않는다

Simco-Ion 기술회보 #24-520-STM(2024-05-19). 같은 장치 Model 5832, CPM Model 280A S/N TK-16245R-2, 22°C, 19% RH, 송풍 4단계와 12개 위치의 측정이다. 도표는 축방향 12, 24, 36, 48 inch 간격 및 측방향 중심선에서 ±12 inch를 제시한다. 원문은 12 inch를 30.5 cm로 반올림했다. 양·음 ±1000→±100 V 시간과 평균/피크 offset을 Fig.1–8로 제공한다. https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US

다음은 출처 도표에서 선택한 수치이다. 웹 PDF 도표 추출에는 시간 두 값의 상/하 순서만 표시되고 명확한 극성 표기를 이미지로 재확인하지 못했으므로 D_a,D_b로 기록한다. 극성 확인 전 D_+,D_-로 바꾸지 않는다. 이 조사의 스크린샷 호출은 cache miss로 실패했다. 그러므로 아래 수치는 공개 도표 텍스트 추출 기반이며 원본 이미지/원본 파일을 추후 대조할 필요가 있다.

| 송풍 | 위치 | 축방향 [inch] / 측방향 | 국소 풍속 [m/s] | D_a / D_b [s] | B_avg [V] | B_hi / B_lo [V] |
|---|---|---|---:|---|---:|---|
| Low | TP2 | 12 / 중심 | 0.51 | 2.0 / 2.5 | +1.0 | +3.1 / −0.1 |
| Low | TP5 | 24 / 중심 | 0.36 | 6.0 / 7.1 | +1.5 | +2.3 / +1.2 |
| Low | TP1 | 12 / +12 | not found | >60 / >60 | not found | not found |
| Med-Low | TP2 | 12 / 중심 | 1.27 | 0.8 / 1.1 | 0.0 | +0.9 / −0.7 |
| Med-High | TP2 | 12 / 중심 | 2.54 | 0.5 / 0.6 | −0.3 | +1.1 / −1.5 |
| Med-High | TP5 | 24 / 중심 | 2.29 | 1.5 / 1.8 | −0.8 | −0.5 / −1.5 |
| Med-High | TP8 | 36 / 중심 | not found | 2.5 / 3.1 | +0.1 | +0.5 / −0.2 |
| Med-High | TP11 | 48 / 중심 | not found | 3.5 / 4.6 | 0.0 | +0.3 / −0.5 |
| High | TP5 | 24 / 중심 | 3.05 | 1.4 / 1.7 | +1.1 | +1.6 / +0.7 |
| High | TP4 | 24 / +12 | not found | 35.6 / 48.6 | +1.4 | +7.5 / −2.2 |
| High | TP11 | 48 / 중심 | 2.54 | 3.3 / 4.1 | +1.4 | +1.7 / +1.0 |

원래 결과 위치: Fig.1/5(Low), Fig.2/6(Med-Low), Fig.3/7(Med-High), Fig.4/8(High). 원문 PDF: https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US. 풍속은 그림에 표시된 해당 TP에서만 옮겼다. 측면 위치의 국소 속도는 추정하지 않았다. >60은 감쇠시간 60 s 초과의 우측 검열이며 60을 실제 감쇠시간으로 넣지 않는다. 노란 오프셋 영역은 제조사가 이온 밀도에 의문을 표시한 것으로, 숫자 0으로 대체하지 않는다. 원시 로그·반복 수·측정일의 유속 센서/교정 증명서 및 각 위치의 전체 시간 이력은 **not found**.

**수치 유도(오프셋이 충분히 작다는 가정, 동일 CPM의 양극성 순서 미확정)**

$$k_0=\frac{\ln10}{D}\ [{\rm s^{-1}}],\qquad \tau_0=D/\ln10\ [{\rm s}].$$

이는 B를 0으로 근사하여 ±1000→±100 V의 유효 평균 계수를 환산한 식이다. 실제 표의 B_avg는 구간별 평균 측정이며, 이 계수를 독립 BPM I–V 기울기라고 부르지 않는다.

- 중심 TP2 Low의 2.0 / 2.5 s → k_0 약 1.151 / 0.921 s⁻¹; Med-High의 0.5 / 0.6 s → 약 4.605 / 3.838 s⁻¹.
- High TP5와 TP4의 시간비는 동일한 축거리에서 각각 35.6/1.4≈25.4, 48.6/1.7≈28.6이다. 따라서 위치를 생략하면 이 장비 시험의 공간 차이를 놓친다. 단, 측면 차이는 이온 플룸 분포이며 고체 지그로 인한 차폐율 실험은 아니다. 차폐율 자체로 적용하지 않는다.
- Low TP1의 미도달은 TP2 2.0 및 2.5 s와 비교해 같은 표시 순서에서 >30배, >24배의 감쇠시간 차이다. B도 알려져 있지 않으므로 TP1의 진짜 k 상한으로 단정하지 않는다.
- High TP4의 평균 +1.4 V와 최대 +7.5 V 차이는 6.1 V, 최대−최소 전압 폭은 9.7 V이다. 평균의 크기만으로 과도 응답을 판정할 수 없다. 피크의 실제 파형 및 반복성은 **not found**.
- 4단계의 TP2 국소풍속 중 High의 수치는 그림에 없으므로 High TP2가 2.54 m/s보다 반드시 크다는 식으로 자료를 채우지 않는다.

모든 관측값 근거 및 파생 계산의 입력: https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US. 위 숫자는 해당 장비의 국소 유효 계수 및 공간 비교 사례다. 기하 차폐·습도·재료를 바꿨을 때의 보편 범위는 **not found**.

### 4.2 소재의 느린 완화 계수: 표면과 체적을 따로

Navarro-Rodriguez 등(2023), 저자 공개 본문 §3.1, Fig.5, Table 1. 300 nm의 열성장 SiO2/고농도 p형 Si, 실온의 N2 분위기, RH 안정화를 최소 한 시간 수행, 접촉 대전 후 KPFM 공간 모드별 감쇠율을 분석했다. 표의 계수는 물성 직접 저항 계측값이 아니라 다중 공간 모드 측정으로부터 얻은 적합값이다. https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis

| RH [%] | 벌크 전도도, 10⁻¹⁴ S/m | 표면 전도도, 10⁻²² S |
|---:|---:|---:|
| 10 | 1.53 ± 0.10 | 4.8 ± 1.6 |
| 14 | 2.24 ± 0.12 | 40.9 ± 1.3 |
| 16 | 2.40 ± 0.22 | 61.5 ± 1.7 |
| 18 | 2.43 ± 0.12 | 75.3 ± 1.3 |

출처 Table 1: https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis ; DOI https://doi.org/10.1016/j.apsusc.2022.155437. 표의 ±는 논문 표기를 유지한 것이며, 여기서 별도의 전체 계측 확대불확도로 재해석하지 않는다. σ_s는 18%/10% RH의 중심값 비 약 15.7이고 σ_2는 약 1.59이다(본 보고서 계산). 따라서 하나의 RH 보정계수로 두 기전을 동시에 교정하는 것은 데이터가 뒷받침하지 않는다. 원 연구의 조건과 자동차 도장 플라스틱·금속 코팅의 차이가 크다. 실제 재료별 독립 σ_s, σ_bulk, 유전율과 표면 오염 이력은 **not found**.

같은 논문은 스캔 내 시간 차이, 초기 강한 전하와 탐침 상호작용, 저신호 영역의 잡음을 모드 적합에서 고려했다(§3.2, Fig.4). 이런 계측의 시간·공간 해상도 조건을 우리 센서 스키마에도 저장한다. raw CSV는 공개 출판 페이지에 요청 시 제공으로 표시되어 있어 다운로드 가능한 원시 파일은 **not found**. https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis ; https://www.sciencedirect.com/science/article/pii/S0169433222029658

Zheng 등(2025)은 고전압 가스-고체 복합 절연의 FR4, PMMA, PVC 표면전위 자료에서 다음 값을 유도했다. 원문 Table II, 본문 p.1887 부근, 공개 PDF의 해당 표 텍스트. https://research.chalmers.se/publication/547919/file/547919_Fulltext.pdf

| 재료 | knee point time [s] | 추정 고체 전하 운반체 이동도 [m²/(V·s)] |
|---|---:|---:|
| FR4 | 9.51×10⁵ | 4.3377×10⁻¹⁵ |
| PMMA | 1.689×10⁶ | 2.1668×10⁻¹⁵ |
| PVC | 2.308×10⁶ | 1.4847×10⁻¹⁵ |

이 수치는 표면전위 감쇠 특성에서 모형으로 역산된 장시간 완화 관련 지표이며, 양·음 공기 이온 이동도 또는 CPM 감쇠시간과 차원이 같거나 비슷하다고 해서 이식할 수 없다. 본문의 표에 대한 전체 교정 불확도 및 도장품 환경에서 같은 물성 측정 자료는 **not found**. 원 논문 출처: https://doi.org/10.17775/CSEEJPES.2021.07330 ; https://research.chalmers.se/publication/547919/file/547919_Fulltext.pdf.

### 4.3 가스상 공급제한의 독립 분리: 접지 OFF 시험 강화

Heinert 등(2022)은 5 cm 지름, 0.7 cm 두께의 전도성 네오디뮴 자석 원판을 1.2 cm 높이로 자기부상시키는 실험을 사용했다. 원문 공개 방법/결과 발췌에서 q–V 용량 C=6.1 pF(Fig.2), 초기 전위 2000 V 조건을 확인했다. 접지로 이어지는 고체·액체 전도 경로를 배제함으로써 가스상의 작용을 분리했다. 실험은 통상 충돌 기반 기체 이온모형보다 느린 감쇠 및 다른 시간 함수 형태를 관측했고, 저자들은 국소 이온 고갈과 공간적으로 변하는 이온 속도로 설명했다. https://www.sciencedirect.com/science/article/abs/pii/S0304388621001078 ; https://experts.illinois.edu/en/publications/decay-of-electrostatic-charge-on-surfaces-due-solely-to-gas-phase/.

단순 환산: 해당 C와 2000 V이면 q≈12.2 nC(본 보고서 유도). 이 수치는 그 장치 초기 조건의 환산일 뿐 CPM/도장 부품 계수가 아니다. 실제 이온화기 ON/OFF에서 동일 지그로 구분한 실험, 독립 기체 수밀도와 공간 포집율, 논문의 전체 원시 시간열 및 불확도는 이번 조사에서 **not found**. 자기부상 방식은 모든 실제 생산품에 적합하지 않으므로 지그 고립 대조, 접지 대조, 장치 OFF/ON, 동일 환경 순으로 인과적 분리 시험을 설계하는 방법만 전이한다.

### 4.4 어디에서 근사가 끝나는가

| 이웃 분야에서 확인한 조건 | 축약 모형의 실패 형태 | 관측/승격 조건 |
|---|---|---|
| Ohsawa 2025: 제전기 외부장이 유도/분극에 관여 | 측정 0 V여도 자유전하가 남을 가능성 | 고정 기하의 독립 q 및 유도장 대조; A0. https://www.sciencedirect.com/science/article/pii/S0304388625000683 |
| Heinert 2022: 주변 이온 공급 고갈 | 고정 k가 감쇠를 과대 예측 | ON/OFF와 부하 수 변화 실측, A1. https://experts.illinois.edu/en/publications/decay-of-electrostatic-charge-on-surfaces-due-solely-to-gas-phase/ |
| Nishida 2025: 하류에서 남은 이온과 상호작용 | 장치 출구 상태를 다음 공정 입구로 복사하면 틀림 | 하류 길이/시간 변화 및 극성 전류 측정, A1. https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download |
| Navarro 2023: 뒷면 전극과 공간척도 변화 | 단일 τ로 국소 전위·총전하 동시 설명 불가 | 다지점 관측, 독립 재료 물성 및 A2. https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis |
| Molinié 2024: 유사 감쇠 형태의 서로 다른 기전 | 맞는 곡선이 맞는 원인이라는 오판 | 별도 개입 실험 및 다중 관측 없으면 계수는 기술적 적합값으로 분류. https://www.sciencedirect.com/science/article/pii/S0304388624000378 |
| Simco 2024: 측방 위치 및 송풍 범주별 차이 | 거리/팬 단계만 쓰는 모형이 측면 감쇠를 과대평가 | 실제 d,r,u, 결측/검열, 동일 위치에서 B 및 D 실측. https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US |
| Johnson 2023: 근접장과 원거리의 다른 수치 모형 | 하나의 경험 계수를 모든 곡면·노즐에 적용 | 고충실도 하위모델과 축약을 각기 검증. https://research.chalmers.se/en/publication/537751 |

실제 도장 전 이온화에서 승인할 RH·온도·전압·국소 유속·차폐 깊이·전력의 전체 수치 유효범위, 장비 노화/오염/분진의 보편 경계는 **not found**. 위 표는 물리적 실패 신호를 정리한 것이지 도장 규격을 정한 것이 아니다.

## 5. (d) 공개 CPM·오프셋 자료를 사용할 때 불확도 및 원시자료 위치

### 5.1 자료 목록과 증거 등급

| 자료 ID | 관측량 | 원자료 위치 / 출처 URL | 등급과 부족 증거 |
|---|---|---|---|
| A2024-5832 | 4 송풍 모드 × 12 위치, 양·음 감쇠, 평균·피크 offset, 일부 국소 풍속 | Simco-Ion, 2024-05-19, #24-520-STM, Fig.1–8 및 마지막 Test Diagram Schematics, https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US | 제조사 시험; 각 값 원시 로그, 극성 표기 이미지 재확인, 반복수, 교정성적서 not found |
| A2024-280A | CPM 장치 성능 사양 | Simco-Ion DS-0280A-02_V2 (8/23), 사양표 PDF 두 번째 페이지, https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/Download.aspx?PortalId=0&TabId=145&command=core_download&entryid=58&language=en-US | 사양; 2024 시험의 특정 시리얼의 교정 불확도 아님 |
| A2021-TH | 자동 센서의 이온 밸런스 비교 | Srisongkham·Photong, Engineering Access 7(1), 36–42, 공개 초록 https://ph02.tci-thaijo.org/index.php/mijet/article/view/10.14456.mijet.2021.6 | 초록에 오류 및 R²; 실제 반복 원시 전압/기준 CPM 교정·감쇠시간 not found |
| A2023-SiO2 | KPFM 공간별·시간별 전위, 공간 모드 감쇠 및 적합 전도도 | Navarro-Rodriguez 등 Fig.3–5, Table 1, https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis ; https://doi.org/10.1016/j.apsusc.2022.155437 | 직접 전위 계측 및 적합 계수; 표준 CPM의 B, D와 다른 관측량; 공개 CSV not found |
| A2025-AER | 평균 입자 전하 [e/particle] vs 하류 시간 [s] | Nishida 등, 공개 원고 Fig.5a, 7(실험), Fig.5b(계산), Eq.1/12 및 원고 p.24–25의 오차 막대 설명 https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download | 독립 분야의 실험. CPM 잔류전압 데이터가 아님 |
| A2022-GAS | 자기부상 도체 q–V 및 전압 감쇠 | Heinert 등 Fig.2 및 공개 Results/Methods 발췌 https://www.sciencedirect.com/science/article/abs/pii/S0304388621001078 | 가스상 분리 실험, 원문 전체 데이터·오차막대 미확인 |
| A2025-BARRIER | 전위완화에서 추정한 이동도/시간 | Zheng 등 Table II, https://research.chalmers.se/publication/547919/file/547919_Fulltext.pdf | 고전압 절연재, 추정값; 이온화 장치 계수 아님 |

새로 발견한 직접 CPM 감쇠와 offset 짝자료는 A2024-5832이다. 본 시각의 가장 실용적 추가 자료지만 2024년 동일 제조사의 제품 성능표라는 점을 표시한다. 독립기관이 이 표를 재현하고 특정 실부품의 도장 직전 전하와 연결한 공개 자료는 **not found**.

### 5.2 Model 280A 사양과 측정불확도

2024 회보가 식별한 CPM의 모델과 일치하는 제조사 사양표 DS-0280A-02_V2, 8/23(사양 PDF 마지막 하단 표기). https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/Download.aspx?PortalId=0&TabId=145&command=core_download&entryid=58&language=en-US

| 장치 사양 | 공개 값 | 사용 시 주의 |
|---|---|---|
| CPM 판 용량 | 20 pF ±5%, 기생 용량 미포함 | 장치 설치 상태의 실측 용량 대체 아님 |
| 무이온 상태 영점 드리프트 | <100 mV/s | 안정된 실제 영점 교정과 측정창의 drift 확인 필요 |
| 자체 방전 | <200 mV/s | 미약한 이온화 시험에서 OFF 대조로 차감 여부 판정 |
| 시간 표시 분해능 | 1000 s 미만 0.1 s, 그 이상 1 s | 반복 표준편차·전체 오차와 구분 |
| 전압 표시 | >99 V에서 1 V, <100 V에서 0.1 V, 제조사 표시 정확도 ±0.1% reading ±3 least significant digits | 평균 offset 및 피크 모드의 적용 사양과 구별 |
| 응답 | electrometer 1 kV→0 V 90–10% 응답 <10 ms; 20 Vp-p에서 1 kHz 및 2000 Vp-p에서 10 Hz의 대역폭 표기 | 파형 크기와 주파수에 따라 피크 측정 오차가 달라짐 |
| Balance peak 검출 | 대역폭 <10 Hz로 별도 표기, 펄스폭 >50 ms일 때 전형적 오차 10% 미만 | 전기계 응답과 피크 검출 사양을 혼합하지 않음 |
| 온도/RH 센서 | 온도 ±2°C typ, RH ±5% typ(25°C, 10–80% RH) | 전형 사양; 시험 전체 환경불확도 아님 |

출처: https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/Download.aspx?PortalId=0&TabId=145&command=core_download&entryid=58&language=en-US. PDF 시간 정확도 표기에는 추출상 모호한 문자가 있어 정확한 타이머 허용오차는 **not found(원본 표기 재확인 필요)**로 둔다. 제조사 제품 페이지에서는 1000 V 시작 ±0.3%, 100 V 정지 ±3%, electrometer ±0.1% reading ±1.0 V로 설명하는데, 별도 PDF의 표시/설정 정확도 정의와 다를 수 있다. 어느 것을 해당 시리얼에 적용하는지는 교정 자료가 필요하다. https://technology-ionization.simco-ion.com/products/instrumentation/cpm/280a-charge-plate-monitor/trk/public_post-text ; https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/Download.aspx?PortalId=0&TabId=145&command=core_download&entryid=58&language=en-US

0.1 s 표시를 균등 양자화로 가정할 때 표준불확도 성분 u_res,t=0.1/√12≈0.029 s이다. 0.1 V 표시도 동일 가정에서 u_res,V≈0.029 V. 0.5 s와 0.6 s의 차이는 0.1 s의 표시 간격과 같기 때문에, 타이머 교정 및 반복성 확인 없이 정확한 극성별 감쇠율 차이로 확정하지 않는다. 실제 장치에서 측정된 표준불확도나 신뢰구간은 **not found**. 불확도 결합의 일반 원리 https://www.nist.gov/pml/nist-technical-note-1297; 이 수치는 분해능만 반영한 본 보고서의 계산이다.

Nishida 등은 공개 원고 Fig.5a 및 7에 전류 반복 변동과 입자 농도 계측 오차를 포함한 평균전하 오차막대를 사용했다. 60초 이상의 채집과 농도계의 10% 상대 정확도를 반영한 식을 제시했다. https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download (원고 p.24–25). 이 분야는 관측 전류 i와 입자수 농도 N, 체적유량 Q를 결합하여 평균 기본전하 개수/입자를 추정하므로, 유량과 농도 등 분모의 불확도까지 의미가 있다. 제조 CPM 불확도도 출력단 전압만이 아니라 실제 입력 유속·시간·전압 임계치·센서 기하를 포함한다는 원칙을 전이한다. 에어로졸 10%를 제조 CPM의 전압 불확도로 복사하지 않는다.

## 6. (e) held-out 시험: CFD·우주 모델 신뢰도에서 검증 계약 전이

### 6.1 공개 2024 자료의 공간 분할 재현 예(사후, 블라인드 아님)

Simco-Ion Med-High 중심선의 TP5(24 inch)와 TP11(48 inch)만 보정에 사용했다고 가정한다. TP8(36 inch)는 같은 범주의 공간 중간점이다. 실제 국소 유속이 TP11/TP8에서 확인되지 않아 모드와 축거리 조건만 사용하는 거친 공간 근사이다. 원 자료를 읽을 때 TP8 값도 보았으므로 엄밀한 독립 검증이 아니다. 이 예는 공간 데이터 분할 방식과 예측 계산을 재현하기 위한 테스트다. https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US

B가 수 V 이하인 것으로 보고 B=0 근사의 두 가지 시간 계수를 k_a,k_b=ln(10)/D_a,b로 각각 역산하고 거리 선형보간한다. D_hat=ln(10)/k_hat이다. 중심선의 24와 48 inch 중간에서는 D_hat이 두 D의 조화평균 2/(1/D_1+1/D_2)이 된다. 오프셋은 별도로 선형보간한다(모형 제안).

| 비교 대상 | 보정 TP5 | 보정 TP11 | TP8 예측 | TP8 공개 관측 | 예측−관측 |
|---|---:|---:|---:|---:|---:|
| D_a [s] | 1.5 | 3.5 | 2.10 | 2.5 | −0.40 |
| D_b [s] | 1.8 | 4.6 | 2.5875 | 3.1 | −0.5125 |
| B_avg [V] | −0.8 | 0.0 | −0.4 | +0.1 | −0.5 |

입력 이력: Med-High 설정 고정, 초기 각 극성 ±1000 V, 종료 각 ±100 V, 36 inch 중심선 고정 위치, 시험 환경 22°C·19% RH. 오프셋은 별도 관측 결과로 비교한다. D_a,b 극성 순서 재확인은 필요하다. 계산 오차를 표시 자릿수보다 더 정밀한 실험 결과라고 주장하지 않는다. 참고로 두 시간의 RMSE는 약 0.46 s(표의 오차만으로 계산, N=2개의 표시 순서별 시간)다. 측방향·실제 차폐·다른 풍속·다른 제품의 정확도를 검증한 것이 아니다. 사전 허용치가 없는 사후 예시이므로 합격/불합격 판정하지 않는다.

이 사례에서 절대오차가 반초 안팎이라고 해서 허용차를 그 값에 맞춰 설정하면 검증 데이터 누출이다. 참조 모델의 저품질·계수 식별 불충분과 출력 자체의 오차를 구분한다. NASA 2024 표준의 프로젝트 수용 기준과 ASME V&V 20의 지정 변수·지정 검증점 비교 개념을 참고한다. https://standards.nasa.gov/node/263 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer.

### 6.2 M127-ADJ-H1: 가림과 하류 이력 시험, 아직 실행하지 않은 사전등록안

이 시험은 기존 보고서의 고정 위치 CPM 교정/변속 검증과 다르게 **차폐/유도장/하류 상태 변화**를 평가한다. 신규 측정은 수행하지 않았다. 아래 수치는 실험 설계를 구체화하기 위한 제안이지 문헌의 최적 운전값이나 안전한 운전값이 아니다. 시험 시설의 승인된 장비 운전 범위 안에서 결과 공개 전에 수정하고 동결해야 한다. 실제 부품 합격전압은 **not found**.

| 항목 | 사전 고정할 시험 조건(예시) |
|---|---|
| 훈련 계수 | 동일 장치, 개방 및 대표 지그 배치의 CPM/BPM; 예시 축거리 0.305 및 0.610 m, 국소 유속 0.5 및 1.0 m/s, 실제 측정된 양극성 I–V/B, 이온화 OFF의 자연 누설. 필요시 이온 수밀도 또는 양극성 전류 측정 |
| 훈련 소재 | 표준판 + 대표 고립 금속 쿠폰 + 절연 코팅 평판; 별도 C 및 센서 기하 교정. 접지 연결/분리와 이온화 OFF/ON 시험으로 물성·기체 효과 분리 |
| held-out 단위 | 훈련에 쓰지 않은 독립 재배치와 실제 부품 ID. 보간 범위 내의 차폐 상태 전환 시험과 새로운 지그 형상 검증을 분리한다. 새 형상에 대한 계수 미측정 시 외삽 시험으로 표시 |
| 초기 상태 | t=0에 교정된 CPM 또는 고립 도체 V(0)=각각 ±1000 V. 실제 쿠폰은 초기 전하/전위와 자세를 별도 기록. 절연 표면을 같은 전압으로 강제하는 것으로 간주하지 않음 |
| 입력 이력 예 | t=0–2 s: 개방 위치, d=0.305 m, u=0.5 m/s, ON; 2–4 s: 교정 지그 가림 위치, d=0.610 m, u=1.0 m/s, ON; 4–6 s: 장치 영향권 이탈·승인된 지그 상태 전환, 하류 유속 실측, 장치 직접 입력 OFF; 6–8 s: 실제 도장 직전 관측 위치와 외부장 기준 상태로 이동. 실제 d(t),u(t),자세,전계 및 이벤트 시각을 입력으로 고정 |
| 출력 봉인 | 장치 내부 y(t), 출구 y(4), y(6), y(8) [V], q(4), q(8) [C] 가능 시 독립 측정, 두 극성의 D [s] 또는 검열 여부, B_avg/peak [V], 절연품의 위치별 최대 |y_j| [V] |
| 반복·시간축 | 예시 상태/극성별 10회 독립 재배치, 순서 무작위화, 목표 시각 간격 0.05 s 이하(계측계 교정 및 샘플링 가능성 확인 후 동결), 시간 동기 오차 기록. 280A의 0.1 s 타이머 표기만으로 충분한 전압 로거 시간 해상도를 보장할 수 없음 |
| 후보 모형 | A0 기본, A1 추가 저장고, A2 절연 구역. 동일 훈련 자료와 동일 입력 이력에서 예측을 사전 저장하고 참조 측정 공개 후 비교 |
| 실험의 독립성 | 계수 적합/형상 구역 결정/모델 선택에 검증 시편의 결과를 사용하지 않음. 장치·재료·기하·반복 집단 ID, 모델 버전, 기준 좌표, 계수·시험 계획 해시를 봉인 |

시간 구간 중 현장 유도장에 적합한 계측이 불가능하면 q의 독립 관측 검증을 미실시로 남긴다. 표준판은 실제 제품 유전체의 대리물이므로, 전자산업 표준판 통과와 도장품 통과를 분리한다. 근거: https://webstore.iec.ch/en/publication/68397 ; https://www.sciencedirect.com/science/article/pii/S0304388625000683 ; https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download ; https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis ; https://experts.illinois.edu/en/publications/decay-of-electrostatic-charge-on-surfaces-due-solely-to-gas-phase/ ; https://standards.nasa.gov/node/263.

### 6.3 수용 기준은 검증 전에 사용 목적별로 정한다

NASA-STD-7009B(2024)는 프로그램/프로젝트가 수용 기준을 정의하는 모델·시뮬레이션 신뢰도 절차를 제시하고, 2026 NASA-HDBK-7009B는 그 구현을 돕는 기술 지침이다. ASME V&V 20은 특정 검증 변수와 검증점에서 계산값과 실험값을 비교하고 양쪽 불확도를 고려하도록 범위를 한정한다. 이들은 도장 잔류전위의 산업 표준 합격수치를 제공하는 것이 아니다. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer.

모든 지표의 분모 및 단위를 명시한다.

$$
e_{j,i}=\hat y_j(t_i)-y_{j,\rm obs}(t_i)\ [V],
\quad RMSE_y=\sqrt{\frac{1}{N}\sum_{(j,i)\in\mathcal M} e_{j,i}^2}\ [V].
$$

M은 사전 지정된 구역·시각의 유효 짝 목록이고 N=|M|이다. 필수 지점 결측은 N을 줄이기만 해서 통과시키지 않고 별도 검증 불가 판정으로 기록한다. 다음도 함께 보고한다.

$$E_{\rm exit}=\max_j|\hat y_j(t_D)-y_{j,\rm obs}(t_D)|\ [V],$$

$$E_B=|\hat B-B_{\rm obs}|\ [V],\qquad E_D=|\hat D-D_{\rm obs}|\ [s],\qquad E_q=|\hat q-q_{\rm obs}|\ [C].$$

독립 관측 q가 없다면 E_q는 not found. 검열된 D의 경우 양쪽이 일정한 측정창 t_max까지 목표에 도달했는지 확인하고, 도달한 경우만 시간 오차를 계산한다. 우측 검열 자료의 예시 우도는 f(D_i|θ)^{δ_i} S(D_i|θ)^{1−δ_i}의 곱(확률모형이 있을 경우)이다. f는 감쇠시간 확률밀도 [s⁻¹], S는 생존확률 [무차원], δ_i=1은 시간 관측, 0은 우측 검열. 이는 통계 모형의 정의에 따른 제안이며 장치 자체의 검열분포가 문헌에서 검증되었다는 뜻은 아니다. 단일 결정론 모형에는 부등식 제약 D>t_max만 사용해도 된다.

모델 판정의 예:

1. 실제 공정 요구에서 허용 종료 상태 T_V [V], 또는 T_q [C], 허용 오판/라인 제어 해상도를 정한다. 실제 품질 요구 및 T의 수치는 **not found**.
2. 안전/품질 담당의 목적에 따라 검증 오차 한계 Δ_exit, Δ_B, Δ_D, Δ_q를 **실험 공개 전에** 문서화한다. 예를 들어 연구용 개발 판정에서 Δ_exit=20 V, Δ_B=10 V, Δ_D=0.5 s처럼 별도 공학 예산을 둘 수 있으나 문헌 표준값이 아니며 실제 운전 허용치가 아니다. Δ_q는 독립 전하 계측 및 필요 정확도가 없으면 not found.
3. 비교 오차의 결합 불확도 u_diff는 관측·입력 전달·계수·수치 오차·공분산을 평가한다. 독립이라는 가정 아래 u_diff²=u_obs²+u_pred². 동일 센서나 공통 초기값 오차가 공유되면 −2cov(obs,pred) 항을 더한다. U_diff=K_cov u_diff. 정규근사에서 포함인자 선정은 사전 계획과 근거를 명시한다. https://www.nist.gov/pml/nist-technical-note-1297.
4. 보수적 점별 판정 제안: |e|+U_diff≤Δ이면 통과, |e|−U_diff>Δ이면 실패, 그 사이면 불확정. RMSE 등 집계 지표의 불확도는 반복 또는 별도 전파법으로 평가하며 이 점별 규칙을 무단 적용하지 않는다. 예측·계측 불확도가 수용 폭을 잠식하면 판정 보류 및 계측 개선.
5. 전체 이력의 양·음 부호, 지그 재배치, 장치별 반복, 최소 한 가지 하류 경계를 모두 비교한다. 훈련과 동일한 실험 ID의 다른 시각 행을 무작위로 나눠 독립 시험이라고 부르지 않는다. 사후 재적합하면 새 독립 세트가 필요하다.

수치 기준 및 집계 판정은 본 연구가 제안한 계약이다. 실제 M127-H1, ADJ-H1 독립 결과, 장치/재료별 신뢰구간은 **not found / 미실행**.

## 7. 통계·제어·최적화 분야에서 얻을 수 있는 실용적 선택

### 7.1 물리 보존식 위에서만 데이터를 학습

Sawant, Kramer, Peherstorfer(2023)의 operator inference 연구는 동적 시스템을 저차원 방정식으로 학습하되 안정성 편향과 대칭/정부호 같은 물리 구조를 보존하는 접근을 제안했다. 일부 수치 예제에서 구조를 보존하지 않은 적합보다 안정적인 결과가 보고되었다. 이 연구는 제전기 실험이 아니므로 같은 정확도나 학습 데이터 규모를 전이하지 않는다. https://arxiv.org/abs/2107.02597 ; https://doi.org/10.1016/j.cma.2022.115836.

공통 엔진에는 다음 목적함수를 제안한다(물리 식별 문제; 논문 원 식의 직접 복사 아님).

$$
\min_\theta \sum_{r=1}^{R}\sum_{(j,i)\in\mathcal M_r}
w_{rji}\frac{(y^{\rm obs}_{rji}-\hat y_{rji}(\theta))^2}{s_{rji}^2}
+\lambda\|L\theta\|_2^2,
$$

$$k\ge0,\quad G_g\ge0,\quad n_\pm\ge0,\quad I_{\rm sat,\pm}\ge0,\quad \mathbf C=\mathbf C^T\succ0.$$

r은 독립 실험 이력, s [V]는 관측 스케일(적절한 측정불확도 또는 사전 고정한 정상화 값), w [무차원]는 위치·이력의 가중, λ와 L은 무차원 목적에 맞게 스케일링한 정규화항. θ는 물리 계수와 국소 관측 보정 계수를 포함하되 각각 단위를 명시한다. 고정 접지 기준에서 축약 용량 C [F]의 양의 정부호 조건을 사용하며, 부유 전위 기준 미정의 행렬에는 그대로 적용하지 않는다.

반복 측정의 오차 상관을 무시해 시각 행이 많은 한 실험에 부당하게 큰 가중을 주지 않는다. 훈련/검증 분할은 run_id, part_id, fixture_id, device_id로 묶는다. 신뢰 가능한 최소 이력 수, 일반적인 최적 정규화계수와 제전용 operator inference 성능은 **not found**. 데이터가 적으면 기존 M1+교정표가 우선이다.

### 7.2 설계 가능한 입력과 식별 불가능한 상태

단일 감쇠시간에서 k와 B를 동시에 식별할 수 없는 경우 독립 offset 시험을 추가하고, 고전압 포화 계수에는 독립 전압–전류 자료를 사용한다(기존 보고서). 이웃 분야는 여기서 한 단계 더 나아가 다음 실험 분리를 요구한다.

| 혼동되는 상태 | 구분하는 실험 제안 | 전이 근거 |
|---|---|---|
| 자유전하 vs 유도 전위 | 고정 초기 전하·외부장만 변경; 별도 전하량 관측 | https://www.sciencedirect.com/science/article/pii/S0304388625000683 |
| 재료 누설 vs 기체 중화 | 장치 OFF/ON, 전도 경로 접지/고립 대조, 같은 RH·기하 | https://experts.illinois.edu/en/publications/decay-of-electrostatic-charge-on-surfaces-due-solely-to-gas-phase/ ; https://www.sciencedirect.com/science/article/pii/S0304388624000378 |
| 표면 vs 체적 전도 | 같은 재료 여러 공간척도/뒷면 접지/두께 변화 | https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis |
| 잔류 이온 vs 장치 즉시 응답 | 노출 종료 뒤 여러 하류 이동 시간, 독립 이온 전류 | https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download |
| 차폐율 vs 측방 플룸 | 개방 상태 공간 격자 이후 동일 위치에서 가림 상태와 비교 | https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US |
| 선형 모델 vs 공급제한 | 초기 전압을 여러 구간에서 바꾸고 포집 전류 측정, 다수 동시 부품 부하 변화 | https://www.sciencedirect.com/science/article/abs/pii/S0304388621001078 ; https://doi.org/10.1016/j.elstat.2003.11.006 |

감도 행렬 H_ia=∂ŷ_i/∂θ_a의 열이 거의 선형 종속이면 계수 식별이 불안정할 수 있다. H는 각 열의 단위와 측정 스케일로 정규화하고, 데이터 및 국소 선형화 가정하에 W 가중 정보행렬 H^T W H의 랭크/조건을 점검한다. 이는 수학적 식별성 진단의 제안이며 단일 조건 수를 문헌 합격치로 쓰지 않는다. 새로운 계수 도입은 모델 적합 손실뿐 아니라 독립 실험에서 그 계수를 확인할 수 있는지로 결정한다.

### 7.3 운영연구/제어에 전이할 수 있는 것은 제한·목적함수·실험 설계

도장 직전 전위를 줄인다는 이유로 풍량, 전력, 노출 시간 모두를 최대화하지 않는다. 사용자 목적을 제약과 비용에 분리한다. 예를 들어

$$
\min_{\mathbf u,t_{\rm exp}}\;c_E E+c_Q W_{\rm air}+c_t t_{\rm exp}
$$

$$\text{subject to }\quad
\max_j (|\hat y_{D,j}|+U_{D,j})\le T_V,\quad
t_{\rm exp}\le t_{\rm available},\quad
(\mathbf u,g,\text{material})\in\mathcal D_{\rm verified}.
$$

u는 장치가 실제로 제공하는 설정 벡터, E [J], W_air [m³], t_exp [s], c_E [비용/J], c_Q [비용/m³], c_t [비용/s], T_V [V]는 별도 공정 품질 요구값, U_D,j [V]는 해당 출력의 보수적 예측 불확도, D_verified는 검증 범위. 동시에 여러 부품을 처리할 때 비용은 설비 전체 원장과 부품당 배분을 구분한다. 이 수식은 프로젝트의 결정 최적화 제안이고 T_V 또는 비용 계수의 외부 근거는 **not found**. 제조사 자료에서 풍속 증가와 감쇠시간이 특정 위치에서 항상 비례하지 않고, 공간별 감쇠시간 차이가 큰 사실은 제약 기반 최적화의 필요를 뒷받침한다. https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US.

Ohsawa(2025)의 영 전압/영 전하 구분 때문에 T_V만 제한하는 것이 충분한지는 실제 부품 품질 요구에 달려 있다. 전하량이 관리 대상이면 T_q 및 독립 q 불확도도 필요하다. https://www.sciencedirect.com/science/article/pii/S0304388625000683. 안전·방폭·법규는 별도의 하드 제약이며 이 식의 경제 항으로 거래하지 않는다. 제전용 비용 함수에 대한 직접 공정 실증, 산업별 부품 전압-수율 함수, 팬 전력과 이온 포집 효율의 공동계수는 **not found**.

## 8. 공통 물리 엔진 적용 순서와 판정 범위

이 프로젝트의 핵심은 이웃 분야의 모든 모델을 구현하는 것이 아니라 기존의 CAD→물리 모형→설정 후보→저장/복원 경로에 독립 실험과 상태의 의미를 붙이는 것이다. 아래는 본 보고서가 선택한 적용 설계다.

| 단계 | 구현 내용 | 완료의 증거 |
|---|---|---|
| P0 데이터 어댑터 | CPM의 좌표·거리·풍속·송풍 단계·D_a/b·B_avg/peak 및 결측/검열을 저장; 제조사 도표와 실제 원시 로그를 구별 | 2024 자료의 좌표와 선별 수치 대조, 극성 표기와 측정창 확인 |
| P1 단일 상태 | A0, q 또는 명시적으로 제한된 V 상태, 장치별 B 및 k; 유도전압은 관측 항 | 상수·OFF·기하 전환·재시작 단위 시험, 독립 CPM 이력 |
| P2 다중 구역 | 표면 전도 및 용량 행렬, 개방/차폐 구역 별도 교정 | 개방 대조, 위치별 전압, 절연체에서 공간 전도·벌크 효과 분리 |
| P3 유동 기억 | A1 양극성 이온 저장고, 하류 상태, 공기 공급·재결합·벽소실·부품 포집 수지 | 동시 다수 부품 및 하류 검증, 독립 이온 전류/수밀도 |
| P4 상위 해석/모델 축약 | 외부 상세 전기장·유동 해석에서 교정 가능한 구역 경계값 생성 | 오프라인 고충실도 참조 비교와 독립 물리 실험을 분리하여 기록 |
| P5 승인 | 실제 공정 ADJ-H1 및 대표 도장품의 봉인 검증, 불확도 및 운영 범위 승인 | 실제 시험 전 수용 기준, 모델/계수/측정 버전, 결과 및 실패 사례 |

상태 저장/복원에는 q_j, n_±, x_m(해당 모형일 때), 장치 파형 위상, 자세·용량/접지 상태, 현재 물리 시각, 예정 사건, 모델 및 교정 ID를 포함한다. 이 중 n 또는 x가 존재하지 않는 M1의 경우에는 사용하지 않는 상태를 결측/비활성으로 둔다. 지오메트리 변경 시 전하 보존과 외부 전위의 갱신을 구별한다. 공통 엔진의 물리 적분시간은 공장 이산 사건 간격과 같을 필요가 없으며 장치 스위칭과 부품 위치 변화 경계에서 분할한다. 상수계수의 정확한 지수 갱신은 수치 오버슈트를 피할 수 있으나, 펄스 파형 및 강한 결합 상태를 그 하나로 설명할 수는 없다.

권고하는 최소 테스트(제안):
- 동일 q에서 외부장만 변경하면 q 상태는 불변, 관측전압은 관측식에 따라 변경.
- 고정 C, 유도장 0, 동일 k,B에서는 기존 M1과 동일한 결과.
- 접촉·누설·외부 전류가 없는 구역 전도만 있을 때 전체 q 보존, 수동 에너지 감소.
- n_± 비음수 및 동일 구역에서 이온 수지와 부품 포집 전류가 일치.
- 검열/결측/대역폭 미확인 행에 정상 수치 계수를 자동 부여하지 않음.
- 저장 복원 뒤 동일 입력 이력에 대한 재현. 이 테스트의 실제 실행 결과 및 엔진 처리 시간은 **not found/미실행**.

구조적 안정성 접근 https://arxiv.org/abs/2107.02597; 외부 상세 모형과 축약 재사용 https://research.chalmers.se/en/publication/537751; 신뢰성 검증 계약 https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009. 위 단계와 테스트는 구현 권고이며 구현 완료를 주장하지 않는다.

## 9. 자료 접근과 연구 제한의 명시

- 기존 M127 일반 보고서는 GitHub에서 확인했다. 기존 자료를 새 연구의 발견으로 표시하지 않았다.
- 원문/공개 원고 열람 수준: Simco-Ion 회보와 계측 사양의 PDF 텍스트 및 표, Navarro-Rodriguez 저자 공개 본문의 식/표, Nishida 대학 저장소 공개 원고의 식 및 Fig.5 설명, Zheng 대학 저장소 PDF 표를 확인했다. Johnson의 대학 연구등록 페이지 및 공개 초록, Heinert의 기관 메타데이터 및 출판사 공개 발췌, Molinié와 Ohsawa의 공개 초록/절 발췌를 사용했다. NASA 및 ASME는 공식 표준/핸드북 소개 페이지를 확인했다.
- 출판사 ScienceDirect 직접 열람에서 일부 403/429 응답이 있었으며 일부 공개 초록/절 발췌로 제한했다. Ohsawa 2025, Molinié 2024, Heinert 2022, Johnson 2023의 유료 전체 본문을 읽었다고 하지 않는다. 해당 논문의 비공개 표 수치나 계산 결과는 인용하지 않았다.
- PDF 스크린샷 호출을 시도했으나 Simco-Ion, Nishida, Zheng의 이미지 확인이 cache miss로 실패했다. 제조사 시간의 극성 순서, 그림 속 세부 숫자, 타이머 사양의 모호한 문자 등은 원본 이미지 대조 후 확정해야 한다. 이번 수치들은 PDF 구조화 텍스트/공개 표 기반이며 사진을 읽어 확인했다고 하지 않는다.
- 도장품의 양극성 이온화 후 자유전하와 국소 전압, 실제 지그 차폐, 풍속, 시간, 교정 불확도를 한 번에 제공하는 독립 원시 데이터 **not found**. 공개 2024 CPM 시험은 공간 교정의 시작점이지 실제 부품의 독립 검증이 아니다.
- 실제 소재별 전도/포획/전하량 계수, 공기 이온 저장고 생성·벽손실·수집의 현장 계수, 실제 도장 품질 허용 전압과 잔류전하, 2026년 직접 관련 신규 실증, 블라인드 검증 통과 자료 **not found**.
- 2024 표를 이용한 공간 분할은 이미 관측을 본 상태의 재현 계산이다. 별도 봉인 실험의 수용 기준은 사전 제안이며 실제 수행하지 않았다.
- 안전 규격을 확인한 것이 아니라 물리 모델의 적합성과 검증 방법을 조사했다. IEC의 적용 범위는 https://webstore.iec.ch/en/publication/68397. 실제 작업장 승인 및 법규 판정은 담당자가 별도로 해야 한다.

## 10. 이 시각이 우리 사례에 바꾸는 것 → 근거 URL(최종 매핑)

| 변경 ID | 이 관점으로 추가·변경하는 사항 | 판정 및 직접 근거 URL |
|---|---|---|
| ADJ-01 | 도장 직전 상태와 이온화기 내부/출구 계측을 분리; 하류 경계에 사건 및 이온 기억을 추가 | 이웃 분야 실험→조건부 전이. https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download ; https://doi.org/10.1080/02786826.2025.2461161 |
| ADJ-02 | q 상태와 y 관측연산자를 분리하고 외부장·기하를 독립 입력으로 기록 | 2025 리뷰 및 2024 절연체 이론→제안. https://doi.org/10.1016/j.elstat.2025.104096 ; https://doi.org/10.1016/j.elstat.2024.103930 |
| ADJ-03 | 2024 산업 CPM 그리드(거리·측방·송풍·풍속·평균/피크·검열)를 별도 교정 데이터로 추가 | 제조사 실측, 독립 검증 아님. https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US ; https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/Download.aspx?PortalId=0&TabId=145&command=core_download&entryid=58&language=en-US |
| ADJ-04 | k가 고정이라는 가정의 실패를 OFF/ON 및 다수 부품 부하 시험으로 찾고 필요시 이온 저장고 모델 | 2022 가스상 분리 실험 및 2025 하류 실험. https://doi.org/10.1016/j.elstat.2021.103663 ; https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download |
| ADJ-05 | 절연 코팅품의 공간 전하/표면·벌크 전도를 별도로 식별; 금속판 계수를 전이하지 않음 | 직접 재료 실험→구조만 전이. https://www.researchgate.net/publication/365173733_The_surface_charge_decay_A_theoretical_and_experimental_analysis ; https://research.chalmers.se/publication/547919/file/547919_Fulltext.pdf ; https://www.sciencedirect.com/science/article/pii/S0304388624000378 |
| ADJ-06 | 도장 CFD의 근접장/원거리 축약과 경계값 재사용을 공통 엔진 아키텍처에 도입 | 산업 분체도장 모형의 실험 지원 방법. https://research.chalmers.se/en/publication/537751 ; https://doi.org/10.1016/j.elstat.2023.103843 |
| ADJ-07 | 전하·전압·시간·풍속의 계측 불확도와 측정 위치·창을 함께 기록 | 표준 및 계측 사양, 에어로졸의 관측 분모 불확도 사례. https://www.iteh.us/catalog/standards/clc/425b3a00-c20f-44e2-8a93-0a95d1e19091/en-iec-61340-4-7-2025 ; https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/Download.aspx?PortalId=0&TabId=145&command=core_download&entryid=58&language=en-US ; https://uwspace.uwaterloo.ca/bitstreams/5618a8ba-4063-4d18-9a80-9f8a874da633/download ; https://www.nist.gov/pml/nist-technical-note-1297 |
| ADJ-08 | 안정성/전하 보존 구조를 제약한 소량 데이터 적합; 물리 계수를 임의의 블랙박스로 대체하지 않음 | operator inference 방법론, 자체 보존식 유도. https://arxiv.org/abs/2107.02597 ; https://doi.org/10.1016/j.cma.2022.115836 |
| ADJ-09 | 실제 도장 품질 요구에서 허용오차를 먼저 정한 뒤 지그·하류 이력 held-out, 재적합 시 새 시험 | 2024 NASA 표준, 2026 구현 핸드북, ASME 검증점 개념. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| ADJ-10 | 검증된 범위 밖의 모델 호출은 추정/보류로 표시하고, 제전 전력·시간의 경제 최적화는 실제 품질/안전 제약 뒤에 수행 | 적용 범위 및 실험 위치 의존성. https://webstore.iec.ch/en/publication/68397 ; https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1958&PortalId=0&TabId=145&language=en-US ; https://www.sciencedirect.com/science/article/pii/S0304388625000683 |

