---
id: S109-webgpt-adjacent
question_id: S109
domain: semiconductor-processes
source: webgpt-adjacent
title: 이온 주입의 누적 선량과 깊이 분포
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ION_IMPLANT 행의 공정 모델·실측 연결 한계
---
# S109 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S109 추가 연구 보고서 — 이웃 분야에서 가져오는 이온 주입 축약 모델의 계측·신뢰성·검증 설계

- 조사일: 2026-11-29
- 시각: 이웃 분야 및 2021–2026년 연구 동향. Deep Research 미사용.
- 대상: TAKT의 이산시간 공정 시뮬레이터에서 주입 직후의 화학적 도펀트 선량과 표면 법선 방향 깊이 분포를 예측하는 공통 물리 어댑터.
- 선행 보고서: master의 S109/webgpt.md를 GitHub 플러그인으로 읽었다(읽은 blob SHA 491576e808184772e0d838e7d68f7a10875d66a7). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S109/webgpt.md . 이미 정리된 LSS, SRIM, Gaussian/Pearson, 전하 적산, NIST SRM 2133/2134/2137, Oosterhoff 자료와 H1–H3 검증을 다시 설명하기보다 새 근거와 전이 가능한 설계를 중심으로 한다.
- 분류: [확립] 정의·보존법칙·해당 연구에서 확인된 결과, [관행] 해당 분야의 방법, [조건부] 조건 및 모델 의존, [제안] 프로젝트용 신규 설계. 새로운 연구 결과의 확인은 해당 조건에 한정하며 산업 공통 정확도로 확대하지 않는다. 미확보 근거는 **not found**.
- 가정: 평탄 단일결정 또는 비정질 Si를 시작점으로 한다. 실제 노출 면적과 표면층 경계가 알려져 있고, 종료는 빔 off 직후이며 별도 열처리나 전기 활성화 이전이다. 분자 이온, 초고선량, 다층, 마스크 가장자리, 단일 이온 영역은 각각 별도 모드 또는 범위 밖으로 처리한다. 이 가정은 채택 제안이며 현행 TAKT 구현 사실이 아니다.

## 0. 요약 — 기존 모델을 바꾸기보다 계수·분포·검증의 계약을 강화한다

**추천:** 기존의 전하량 적산 + 비음수 깊이 커널은 유지한다. 이웃 분야의 성과를 적용하여 (i) 입사량과 잔류량을 독립 계측하는 두 개의 장부, (ii) 계측 가능한 결정 상태·산화막·입사각 분포에 조건부인 커널, (iii) 보존형 CDF 보간, (iv) 고정밀 계산으로 오프라인 계수 생성, (v) 독립 실측과 위험 기반 허용오차를 도입한다. 가장 의미 있는 변화는 Gaussian을 곧바로 신경망으로 바꾸는 것이 아니라 **결과의 신뢰가 성립하는 범위를 데이터로 기록하고 범위 밖에서 답을 보류하는 것**이다.

| 이웃 분야 | 최근 근거 | 우리에게 가져올 것 | 가져오면 안 되는 것 |
|---|---|---|---|
| 양자 정보 소자 | Jakob et al. 2022; Holmes et al. 2024 | 이온 검출과 실제 목표층 잔류의 분리, 분자 이온의 원자수·에너지 회계 | 단일 이온 검출률을 웨이퍼 선량 또는 깊이 정확도로 전용 |
| 원자력·우주 방사선 손상 | Lohmann et al. 2023; Nordlund et al. 2025 | 독립 stopping 실험, 방향/표면층 의존성, 결정 MD/BCA로 커널 생성 | 에너지 손실 straggling을 깊이 straggle로 동일시 |
| 핵자료 과학 | Montanari et al. 2024; IAEA 2026-01 | 실측 stopping 자료와 출처 버전, 학습 데이터 중복 차단 | stopping 데이터만으로 깊이 농도 정확도 인증 |
| 양성자 치료 | Kugel et al. 2023; Nelson et al. 2023 | 중심/꼬리의 분리, 빔 특성화와 별도 end-to-end 시험 | 의료 흡수선량 Gy, cm 단위의 허용오차를 도펀트 농도에 전용 |
| 계산 재료과학/ML | Ward et al. 2024 | 물리 고정밀 모형에서 대리모델을 학습하고 미사용 방향 시험 | Al 내 H의 속도 개선이나 오차를 Si 내 B/P/As 보증으로 전용 |
| 의료기기 모델 신뢰성 | FDA 2023, 2024 | 사용 맥락별 위험, 선결정 임계값, 판정 증거 등급 | FDA 규제를 공장에 법적으로 적용한다고 주장 |
| 통계·산업공학 | Gibbs et al. 2025; Li et al. 2025/2026 | 그룹별 불확도, 경계에서 실험 우선순위 선정 | 자료가 없는 조합에 통계적 합격이나 안전 보증 부여 |

근거 URL: https://doi.org/10.1002/adma.202103235 ; https://doi.org/10.1002/qute.202300316 ; https://doi.org/10.1103/PhysRevB.107.085110 ; https://doi.org/10.1103/PhysRevA.111.032818 ; https://doi.org/10.1016/j.nimb.2024.165336 ; https://nds.iaea.org/stopping ; https://doi.org/10.1016/j.zemedi.2022.11.011 ; https://doi.org/10.1088/1361-6560/acb6cd ; https://www.nature.com/articles/s41524-024-01374-8 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation ; https://doi.org/10.1093/jrsssb/qkaf008 ; https://doi.org/10.1080/24725854.2025.2475505 .

## 1. (a) 양자소자·정밀 빔 조사에서 배울 계측 경계

### 1.1 전류 적산의 대안: 이온 사건을 직접 세는 분야

[실험/확립] Alexander M. Jakob, Simon G. Robson, Vivien Schmitt, Vincent Mourik, Matthias Posselt et al., 2022(온라인 2021), Advanced Materials 34, 2103235, 'Deterministic Shallow Dopant Implantation in Silicon with Detection Confidence Upper-Bound to 99.85% by Ion–Solid Interactions'는 14 keV의 단일 ³¹P⁺ 입사를 온칩 전극의 전하 펄스로 검출했다. 검출 신호의 잡음 RMS는 약 70 eV에 해당한다. 모델에 의해 추정된 검출 신뢰도 상한은 99.85 ± 0.02%이지만, 6 nm 산화막 때문에 목표 Si 내부에 도펀트를 넣는 수율 한계는 98.1%였다. 검출률과 실제 실리콘 주입 성공률이 동일하지 않은 사례다. 위치: Figs. 1–2 장치·층 구조, 본문 검출 분석. 원시 사건 데이터는 요청 제공 방식이며 공개 파일은 **not found**. https://doi.org/10.1002/adma.202103235 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11468509/ .

[제안] 사건 기반 검출의 장부는 다음과 같다. 독립 검출기에서 관측 사건수가 M, 실제 입사 이온수가 N, 검출확률 p_det, 거짓 검출 평균 b이면,

$$
\mathbb E[M\mid N]=p_{\rm det}N+b,\qquad
\widehat N=(M-b)/p_{\rm det}.
$$

N, M, b는 사건수(무차원 개수), p_det은 확률. 단순 모형에서는 독립 Bernoulli 검출 및 독립 배경을 가정한다. 검출기의 중복 펄스, dead time, pile-up이 있으면 위 관계는 별도 보정 없이는 부적절하다. p_det과 b를 시험 프로파일에서 동시에 피팅하지 말고 전용 교정으로 구한다. 이 식은 계수의 정의로부터 유도한 구현 제안이다. 실험적 동기: https://doi.org/10.1002/adma.202103235 .

단일 이온 검출기는 고밀도 웨이퍼의 전체 빔 적산 대체가 아니라 소량 주입 계측 및 검출 효율 교정의 아이디어다. 양산 빔에서 이 검출 신뢰도가 그대로 성립한다는 증거: **not found**. 특히 검출된 사건수만으로 도펀트의 깊이 분포를 검증할 수 없다.

### 1.2 정밀 이온 빔에서 실제로 보고된 측정 항목

[실험] Ravi Acharya, Maddison Coke, Mason Adshead et al., 2024, Communications Materials 5, 57, 'Highly 28Si enriched silicon by localised focused ion beam implantation'. 양자 컴퓨터용 동위원소 농축 연구에서 ²⁸Si²⁺ 빔을 실제로 스캔하고 동위원소 분포를 NanoSIMS로 측정했다. 중요한 점은 분포의 예측과 입사 이온수 산정에 서로 다른 물리량을 사용했다는 것이다. https://www.nature.com/articles/s43246-024-00498-0 .

| 측정 항목 | 이 연구에서 확인한 조건 | TAKT 계측 필드 |
|---|---|---|
| 에너지·전하 상태 | 22.5 kV, ²⁸Si²⁺, 45 keV | accelerating_voltage_V, ion_energy_keV, charge_state |
| 종 선택 | E×B Wien filter, 질량 분해능 M/ΔM=55±12(고전류 모드) | isotope, species_filter, mass_resolution |
| 빔 전류 | 약 350 pA; 시료 인접 이차전자 억제 Faraday cup에서 전후 측정, 두 값의 통상 일치도 4% 미만; 조사 중 상류 전류 모니터 | I_before, I_after, upstream_monitor, calibration |
| 면적·각도 | 약 500 nm 빔 직경; 22 μm × 22 μm raster, 3° 기울임 | raster_positions, actual_surface_area, orientation |
| 출력 | NanoSIMS 동위원소 비율, AFM crater 깊이, TEM 결정/비정질 | composition, surface_height, damage_state |

표 출처: Acharya et al. (2024), Results — Focused ion beam enrichment, Table 2, Methods. https://www.nature.com/articles/s43246-024-00498-0 . 4%는 전후 전류 일치 수준이지 총 선량의 추적 가능한 확장불확도 전체가 아니다. 이 장비의 값은 상용 웨이퍼 implanter 보편 운전 범위가 아니다.

### 1.3 두 장부와 분자 이온

[제안/유도] 시간 구간 k, 노출 면 셀 j, 빔 성분 s별로 다음을 저장한다.

$$
N^{\rm inc}_{jsk}=\frac{\int_{t_k}^{t_{k+1}} I^{\rm cal}_s(t)w_{js}(t)\,dt}{|q_s|e},\qquad
D^{\rm inc}_{a,jk}=\frac{1}{A_j}\sum_s \nu_{as}N^{\rm inc}_{jsk}.
$$

I_cal: 교정된 입사 이온 전류[A]; w_js: 셀에 도달하는 전류 비율, 합은 1 이하(overscan/차폐); t: s; q_s: 전하수(부호를 포함한 정수); e: 기본전하 C; A_j: 실제 표면 면적 cm²; ν_as: 이온 한 개에 들어 있는 관심 원자 a의 개수; D_inc: atoms/cm². 단원자에서 ν=1. 전하 교환으로 생성된 중성 입사체는 전류식에 포함되지 않으므로 별도 입사 항으로 계측하거나 unknown 상태 처리. 전압-에너지 관계와 실제 예는 https://www.nature.com/articles/s43246-024-00498-0 ; SI 기본전하 정의 https://physics.nist.gov/cuu/Constants/Value/e.html . 기초 원리는 선행 보고서와 같으나 분자 구성원별 입사/잔류 장부를 명시한다.

[실험·모델] Danielle Holmes, Benjamin Wilhelm, Alexander M. Jakob, Xi Yu, Fay E. Hudson, Kohei M. Itoh, Andrew S. Dzurak, David N. Jamieson, Andrea Morello, 2024, Advanced Quantum Technologies 7, 2300316. PF₂⁺ 분자 이온을 이용하면 P의 위치 불확도를 줄이는 동시에 동반 F의 에너지로 단일 이온 검출을 돕는다는 설계이다. 19.5 keV PF₂⁺에서는 P의 에너지가 약 9 keV, 문헌에서 계산상 straggle은 8 nm 미만으로 기술된다. 이는 분자 전체 에너지나 실측 straggle 보편값이 아니다. 실제 SIMS는 별도 높은 선량의 시료 A/B에서 얻었다. https://doi.org/10.1002/qute.202300316 ; https://arxiv.org/abs/2308.04117 .

[제안/운동학적 유도] 분자가 표면에서 거의 같은 속도의 구성 원자로 분해되며 결합 에너지 및 초기 분열 충격을 무시할 수 있는 경우,

$$
E_a=E_{\rm mol}\frac{m_a}{\sum_b \nu_{bs}m_b}.
$$

E_a, E_mol: keV/atom, keV/molecular ion; m_a: 원자질량(u); ν: 개수. PF₂⁺의 질량수 근사로 E_P/E_mol=31/(31+2×19)=31/69, 19.5 keV이면 약 8.76 keV. 각 F는 약 5.37 keV. 이는 Holmes 등의 에너지 분배 설명에 근거한 유도값이다. https://doi.org/10.1002/qute.202300316 . 독립 커널로 분자 분열 후 모든 충돌을 대체해도 된다는 검증은 **not found**; 상관된 충돌/손상은 별도 모델 또는 검증 필요.

### 1.4 초고선량의 다른 상태 방정식

[실험] Acharya et al.의 동위원소 농축에서는 명목 fluence (1.18±0.04)×10¹⁹ ions/cm², 잔류 ²⁹Si 최저 2.3±0.7 ppm, 약 200 nm 규모 농축층이 보고되었다. 논문은 약 10¹⁸ ions/cm² 이상의 시험에서 표면 부피 증가를 관찰했고, 그 효과는 해당 TRIDYN 계산에 반영되지 않았다. Fig. 2는 isotope count의 합으로 나눈 깊이별 비율, Fig. 4는 TEM, Supplementary Fig. 1은 AFM 부피 변화다. 이 조건은 Si 자기 주입이며 B/P/As의 통상 주입 선량으로 옮길 수 없다. https://www.nature.com/articles/s43246-024-00498-0 .

[제안] 기존 선형 적층 모델을 사용하는 경우, 표면 후퇴/팽창 또는 기판 조성이 변하는 실험은 정적 커널 적용에서 제외한다. 필요하면 면적당 원자수 장부에 기존 원자 손실 L_a 및 경계 이동을 도입한다.

$$
D^{\rm ret}_{a,k+1}=D^{\rm ret}_{a,k}+\eta_{a,k}D^{\rm inc}_{a,k}-L_{a,k}.
$$

D_ret와 D_inc, L은 atoms/cm², η는 이번에 새로 들어온 원자 중 관심 영역에 잔류한 분율(0~1). L은 이전에 존재하던 원자의 제거량이다. 순 변화량만으로 η를 식별할 수 없다는 점이 중요하다. 이 식은 보존식이며 해당 초고선량에서 η와 L의 독립 실측 계수는 **not found**. 근거 https://www.nature.com/articles/s43246-024-00498-0 .

## 2. (b) 입자 치료와 방사선 물리의 모델 구조

### 2.1 양성자 치료: 정밀 MC도 입사 분포를 틀리면 틀린다

[실험] Fabian Kugel, Jörg Wulff, Christian Bäumer et al., 2023(온라인 2022), Zeitschrift für Medizinische Physik 33(4), 529–541. 소형 조사장의 MC 선량계산에서 단일 Gaussian과 이중 Gaussian 입사 fluence를 비교했다. 공기 중 빔 프로파일로 모델을 만들고 물속에서 별도 측정했다. 시험 에너지 100/160/226.7 MeV, 정사각 조사장 1×1–10×10 cm². 4×4 cm² 미만에서 단일 Gaussian의 scan-field factor 편차는 2%를 넘었고 최대 5.8%; 직접 맞춘 이중 Gaussian은 시험한 모든 조사장과 에너지에서 편차 2% 미만이었다. 빔 폭 5% 변화가 표준불확도 최대 5.0%에 기여하는 사례도 보고되었다. https://doi.org/10.1016/j.zemedi.2022.11.011 ; https://pubmed.ncbi.nlm.nih.gov/36577626/ .

[제안] 이 연구의 핵심은 작은 꼬리가 특정 목적의 관측량에 크게 기여하고 별도 계측으로 검증해야 한다는 것이다. 도펀트 깊이 커널에는 아래 일반화된 혼합분포를 쓰되, 의료 빔의 횡방향 nozzle spray를 결정 채널링과 같은 메커니즘으로 보지 않는다.

$$
K(x\mid u)=(1-f)K_0(x\mid u)+fK_{\rm ch}(x\mid u),\quad 0\le f\le1.
$$

$$
\mu=(1-f)\mu_0+f\mu_1,\qquad
\sigma^2=(1-f)\sigma_0^2+f\sigma_1^2+f(1-f)(\mu_1-\mu_0)^2 .
$$

x, μ, σ: cm; K: cm⁻¹(각 커널이 선언한 잔류 영역에서 정규화); f: 잔류 이온에 조건부인 꼬리/채널 성분 비율; u: 종, 에너지, 산화막, 온도, 결정 방향과 각도 분포, 기존 손상 등의 입력. 혼합 모멘트식은 전기댓값/전분산 법칙의 유도이며, 평균 깊이 하나로 f와 μ₁을 분리 식별하지 못함을 보여준다. 물리적 근거: https://doi.org/10.1103/PhysRevA.111.032818 ; 이웃 분야 방법: https://doi.org/10.1016/j.zemedi.2022.11.011 .

채널링 꼬리의 목표는 별도 측정으로 f와 깊이 형태를 결정하는 것이다. Gaussian 두 개를 추가했다고 물리적으로 맞는 것은 아니다. Nelson, Culberson, Hyer et al. (2023), Physics in Medicine & Biology 68, 055 계열(권 68, 호 5), DOI https://doi.org/10.1088/1361-6560/acb6cd 는 에너지층별 collimation을 실제 다중 에너지 조사에서 검증한다. 전이할 것은 단일 에너지 beam model 검정 후 복합 입력을 따로 검증하는 시험 구조이며, 물/조직의 흡수선량(Gy=J/kg)은 도펀트 원자 선량(atoms/cm²) 또는 농도(atoms/cm³)가 아니다. 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC9940016/ .

### 2.2 정지력과 에너지 손실 분산을 직접 측정하는 방법

[실험] Svenja Lohmann, Radek Holeňák, Pedro L. Grande, Daniel Primetzhofer, 2023, Physical Review B 107, 085110. Si(100) 나노막을 통과하는 H, He, B, Si의 time-of-flight 측정으로 채널 및 비채널 방향의 전자 에너지 손실 straggling을 비교했다. 입사 속도 범위 0.25–1.6 v_B(Bohr velocity); 핵 산란 및 경로 길이 효과의 분리는 MC 보조를 받았다. He는 전자-정공 여기 모델과 잘 맞았으나 저속 B/Si는 그 모델만으로 설명되지 않았고 전자 승격 및 전하 교환의 기여를 제시했다. https://doi.org/10.1103/PhysRevB.107.085110 ; https://arxiv.org/abs/2209.14027 .

[제안/유도] 동일 재료의 독립 박막 투과에서 평균 에너지 손실과 분산을 조사하고, 깊이 종단 데이터와 연결할 때 관측량을 구분한다.

$$
S_{\rm eff}\simeq \frac{E_{\rm in}-\overline{E_{\rm out}}}{\ell},\qquad
\sigma_{E,\rm intrinsic}^2\simeq \sigma_{E,\rm obs}^2-\sigma_{E,\rm instr}^2-\sigma_{E,\rm other}^2.
$$

E: keV, ℓ: 실제 경로길이 cm, S_eff: keV/cm, σ_E: keV. 첫 식은 얇은 막에서 변화가 작은 경로 평균의 근사, 두 번째는 독립 분산 성분의 단순 차감(상관이 있거나 분포가 비정규/비대칭일 때 일반적이지 않음). σ_E,other는 입사 폭·핵 충돌·기하 등 시험 정의에 따른 항이며 불확실한 항을 0으로 두지 않는다. 논문에서 방향별 투과 측정의 핵심은 검출 응답과 경로 선택을 함께 고려한다는 것이다. 출처 https://doi.org/10.1103/PhysRevB.107.085110 .

정지력 S(E)는 경로 좌표당 에너지 변화이고 깊이 range R_p는 표면 법선 방향의 종단 위치 평균이다. 동일한 E 손실 분산에서도 산란각 분포에 따라 깊이 분산이 달라질 수 있으므로 σ_E(keV)를 ΔR_p(nm)에 직접 대입하지 않는다. https://doi.org/10.1103/PhysRevA.111.032818 ; https://doi.org/10.1103/PhysRevB.107.085110 . B/P/As 전 에너지·각도에서 두 분산 사이의 독립적으로 검증된 단일 변환계수: **not found**.

### 2.3 시뮬레이터용 보존형 CDF 커널 (기존 Gaussian/Pearson의 안전한 대안)

[제안] 양성자 층별 합산과 결정 MD의 실제 분포 출력을 접목한다. 각 조건 u에서 계산 또는 측정으로부터 원자 단위의 누적분포 F(x|u)를 만들고, 깊이 셀 i=[x_i,x_{i+1})에서

$$
p_i(u)=F(x_{i+1}\mid u)-F(x_i\mid u),\qquad
n_{i,k+1}=n_{i,k}+\Delta D^{\rm ret}_k p_i(u_k).
$$

F: 무차원 누적분율, p_i: 셀별 잔류 확률, n_i: 면적당 셀 원자수 atoms/cm², C_i=n_i/Δx_i: atoms/cm³, Δx_i: cm. 선언한 영역이 잔류 커널 전체를 포함하면 Σ p_i=1. 영역이 잘리면 초과 깊이 원자 수를 따로 저장한다. 형상 데이터를 단순 정규화할 때 입사 대비 손실 정보를 숨기지 않는다.

같은 종·결정상·경계조건으로 검증된 인접 조건에 대해서만 F의 convex mixture 보간을 허용한다.

$$
F(x\mid u)=\sum_{h=1}^{H}\lambda_h(u)F_h(x),\qquad
\lambda_h\ge0,\quad \sum_h\lambda_h=1.
$$

λ: 무차원 보간 가중치. 각 F_h가 단조이고 동일 경계에서 0~1이면 가중합도 단조이며 p_i가 음수가 되지 않는다(수학적 유도). Gaussian 모멘트만 보간하는 것보다 꼬리 형상을 버리지 않는 방법이다. 다만 혼합이 실제 에너지 보간의 정확성을 보장하지 않는다. 피크가 이동하는 조건에선 이중 피크 같은 인공 형태가 생길 수 있어 에너지 홀드아웃 검증 후 사용한다. 각도/손상 경계를 넘어서 λ를 계산하는 것은 금지. 근거가 되는 형상 데이터 및 입자 층 합산 방법: https://doi.org/10.1103/PhysRevA.111.032818 ; https://doi.org/10.1088/1361-6560/acb6cd . CDF 보간 자체의 B/P/As 실측 보편 정확도: **not found**.

## 3. (c) 2021–2026년 계산 물리 동향과 독립 계수·운영 범위

### 3.1 IAEA 핵자료: 실험 데이터가 풍부해 보이는 것과 검증 가능성은 다르다

[권위 자료] IAEA Nuclear Data Section, Electronic Stopping Power of Matter for Ions, 버전 2026-01(2026-01-28 배포)의 공개 페이지는 4,440 experiments, 64,612 datapoints, 745 references를 표시한다. 이온–표적 조합별 조회, CSV/TXT 다운로드 및 API가 있다. https://nds.iaea.org/stopping .

[연구] C. C. Montanari, P. Dimitriou, L. Marian, A. M. P. Mendez, J. P. Peralta, F. Bivort-Haiek, 2024, Nuclear Instruments and Methods in Physics Research B 551, 165336. 당시 1,526개 충돌계 중 913개는 데이터셋 하나뿐이었으며, 두 데이터셋이 있는 경우에도 에너지 범위가 겹치지 않을 수 있다고 보고했다. 연구가 정리한 SRIM-2013 비교에서는 2013년 이전 데이터와 5–10% 수준 일치에 비해, 이후의 미사용 측정자료 평균 편차가 11.4%였다(수치는 논문이 분석한 전체 집단이며 B/Si 단독 오차가 아니다). https://doi.org/10.1016/j.nimb.2024.165336 ; https://www.sciencedirect.com/science/article/pii/S0168583X2400106X .

[제안] 단순히 2026판 표에서 숫자를 가져오기보다 데이터의 역할을 나눈다.

| 자료 | 계수로 사용 가능? | 독립 검증으로 사용 가능? |
|---|---|---|
| 실측 electronic stopping | 동일 종·재료·에너지·정의 조건에 한해 S_e 입력 | 계수 추정에 쓰지 않은 별도 투과 실험인 경우 |
| SRIM 계산 | 초기 LUT 또는 비교 기준 | 독립 물리 실측은 아님 |
| SRIM이 피팅에 쓴 데이터 | 계수 출처 기록 | 동일 계산법의 외부검증으로 사용 금지 |
| SIMS 깊이 프로파일 | 커널 추정용이면 calibration | 다른 시료, 다른 실험조건을 고정한 경우 |
| NDP/NRA 잔류량 | 잔류 선량 측정/교정 | 평가대상 모델의 η 피팅에 사용하지 않은 시료인 경우 |

IAEA DB는 전자 stopping 자료이지 R_p, ΔR_p 또는 전체 depth-concentration 데이터베이스가 아니다. 예를 들어 stopping cross section S_e^xs 단위 eV·cm²/atom에 표적 원자수 밀도 n_t[atoms/cm³]를 곱하면 길이당 stopping[eV/cm]이 된다. 표마다 단위 메타데이터를 읽고 변환해야 한다(단위의 유도). IAEA에서 B/P/As–Si 개별 원시 CSV를 내려받아 계수화하는 작업은 이번 조사에서 실행하지 않았다; 그 조합의 정확한 점 수, 계수 범위 및 측정별 공분산은 **not found**. https://nds.iaea.org/stopping ; https://doi.org/10.1016/j.nimb.2024.165336 .

### 3.2 원자력 재료의 새로운 충돌 포텐셜 — 직접 전이 후보 MDRANGE

Kai Nordlund, Susi Lehtola, Gerhard Hobler, 2025, Physical Review A 111, 032818, 'Repulsive interatomic potentials calculated at three levels of theory'. ZBL 관행의 대안으로 원자쌍별 양자화학 반발 포텐셜과 3지수 차폐함수의 계수를 공개했다. 양자화학 MP2와 DMol 결과는 연구의 30 eV 이상 반발 포텐셜 영역에서 약 1% 일치, NLH 피팅은 계산 원자료와 약 2% 일치로 보고되었다. 이는 **포텐셜 계산값** 사이의 비교이지 주입 깊이의 실측 정확도가 아니다. 강한 채널링에서는 인력 부분의 영향도 나타났다. https://doi.org/10.1103/PhysRevA.111.032818 ; https://www.mv.helsinki.fi/home/knordlun/pub/Nor25.pdf .

[제안/형태] 원자쌍 반발 포텐셜의 구현 형태:

$$
V_{12}(r)=\frac{Z_1Z_2 e^2}{4\pi\epsilon_0 r}\sum_{l=1}^{3}a_l e^{-b_lr}.
$$

r: 원자핵 거리 m, Z_i: 원자번호, ε₀: 진공 유전율 F/m, a_l 무차원, b_l m⁻¹(파일의 Å 기반 계수라면 단위 변환), V J. 실제 제공 데이터의 차폐변수 정의 및 단위는 README를 따른다. NLH 데이터는 원자번호 1~92의 쌍을 포괄하나 MP2는 Z₁+Z₂≤36만 해당한다. Zenodo 공개 파일 nlh_potentials_opendata.tar.gz(버전 1.0, 2024-11-16)의 nlh/, dmol/, mp2/, zbl/ 등은 계산·피팅 데이터이다. https://zenodo.org/records/14172633 ; 논문 https://doi.org/10.1103/PhysRevA.111.032818 . 각 B–Si/P–Si/As–Si 계수 파일의 구체 숫자는 압축파일을 실행·검사하지 않았으므로 **not found**. 이 데이터는 SIMS 원시 데이터가 아니다.

[실험 재분석] 해당 논문 Table VI는 Cai 등의 과거 SIMS 실측 그림을 수치화한 뒤 동일 깊이 창에서 range를 비교했다. 다음은 선행 S109에서 쓰지 않은 저·중에너지 검증 후보다. 실측 깊이와 계산값은 원표 Å에서 nm로 환산(1 Å=0.1 nm). 각각은 측정 창에 한정된 평균, 전체 분포의 R_p나 피크 위치가 아니다.

| 이온/에너지 keV | 방향 | 창 nm | 실측 창 평균 nm | DMol 계산 nm (SEM) |
|---|---|---|---:|---:|
| As 15 | 비채널 | 0–156.3 | 17.5 | 19.7±0.1 |
| As 15 | [100] 채널 | 5.5–267.4 | 32.5 | 29.8±0.1 |
| As 100 | 비채널 | 0–298.6 | 73.9 | 74.7±0.1 |
| As 180 | 비정질 Si | 0–299.7 | 121.2 | 121.1±0.1 |
| B 15 | 비채널 | 8.9–282.7 | 63.8 | 66.5±0.1 |
| B 15 | [100] 채널 | 4.6–315.9 | 118.5 | 111.9±0.2 |
| B 35 | 비채널 | 28.4–344.7 | 136.5 | 133.3±0.2 |
| B 80 | 비채널 | 29.1–598.9 | 257.9 | 257.9±0.3 |
| P 100 | 비채널 | 13.3–310.3 | 127.0 | 128.6±0.2 |
| P 100 | [100] 채널 | 25.5–839.3 | 307.3 | 312.5±0.6 |
| P 200 | 비채널 | 19.4–816.2 | 243.8 | 261.9±0.4 |

출처: Nordlund et al. (2025), Table VI 및 §VI에 해당하는 range 비교 부분, 원 PDF p.17(논문 쪽번호 032818-17), https://www.mv.helsinki.fi/home/knordlun/pub/Nor25.pdf ; https://doi.org/10.1103/PhysRevA.111.032818 . 원 실험 출처 D. Cai, N. Grønbech-Jensen, C. M. Snell, K. M. Beardmore, 1996, Phys. Rev. B 54, 17147–17157, https://doi.org/10.1103/PhysRevB.54.17147 ; D. Cai, C. M. Snell, K. M. Beardmore, N. Grønbech-Jensen, 1998, International Journal of Modern Physics C 9, 459–470, https://doi.org/10.1142/S0129183198000352 ; https://arxiv.org/abs/physics/9901057 .

주의: 실험 원 논문에 SIMS 측정 불확도 추정이 없어서 2025년 표의 실측 오차막대도 없다. 그림 디지타이징 반복 오차는 약 1% 이하로 추정되었지만 이는 SIMS 전체 불확도가 아니다. 계산 ±값은 MC 평균의 표준오차이지 깊이 straggle 또는 실측 오차가 아니다. 2025년 비교는 10¹³ ions/cm²(200 keV P는 2.5×10¹³ ions/cm²), 계산상 2.2 nm 산화막, 300 K, tilt 표준편차 1°를 가정하였다. 깊이 창은 서로 다르므로 행간 단순 보간으로 전체 분포를 검증하면 안 된다. 저선량 조건이라는 설명이지 보편 손상 임계값은 아니다. 출처 동일 PDF, range comparison setup 및 Table VI: https://www.mv.helsinki.fi/home/knordlun/pub/Nor25.pdf .

[중요한 수치 사례] 논문의 Table V에서 15 keV As [100] 채널 계산의 평균 깊이는 산화막 없음 58.8 nm, 2.2 nm 산화막 29.8 nm였다. 반면 100 keV 비채널 조건에서는 각각 71.2 nm와 77.8 nm. 표면층 하나가 채널 방향과 비채널 방향에서 다르게 작용한다. 이 값은 **계산 민감도**이며 산화막 스윕 실측은 **not found**. https://www.mv.helsinki.fi/home/knordlun/pub/Nor25.pdf .

[추천] 기본 모델을 위한 결정별 오프라인 커널 생성기 후보는 MDRANGE(공개 코드 https://gitlab.com/acclab/MDRANGE )이다. 포텐셜 자료의 실험 일치만으로 실행기의 채택을 확정하지 않는다. 적용 범위: 위와 같은 결정·저선량·표면층이 알려진 경우부터 시험하며, 높은 선량의 누적 손상, 다른 기판, 불명확한 산화막 두께는 out-of-domain. 범용 채널링 분율 f_ch 및 깊이 straggle의 측정 범위: **not found**. 해당 연구의 평균 깊이만으로 σ를 역산하지 않는다.

### 3.3 방향별 TDDFT + ML: 계산 물리의 대리모델

Logan Ward, Ben Blaiszik, Cheng-Wei Lee, Troy Martin, Ian Foster, André Schleife, 2024, npj Computational Materials 10, 214. 알루미늄 FCC에 입사하는 양성자의 방향별 electronic stopping에서 기존 RT-TDDFT 궤적 10개를 재활용해 ML 대리모델을 구축했다. 저자들이 보고한 TDDFT 대비 약 10⁷ 배 core-hour 절감은 이 계산 과업에 해당한다. 미사용 결정 방향에서의 비교를 시행했다. https://www.nature.com/articles/s41524-024-01374-8 .

[제안] 우리는 물리 계산 결과를 대리하는 ML을 재료·에너지·각도 조합별 오프라인 커널 라이브러리 보강에 사용한다. 식은 예시이며 원 논문의 특정 신경망 식을 그대로 재현하지 않는다.

$$
\widehat S_e(E,u)=S_{\rm ref}(E,u)\exp(g_\theta(E,u)).
$$

S_e 및 S_ref: keV/cm, g_θ: 무차원 로그 보정, E: keV, u: 물질·결정 방향·조성 등의 조건. S_ref>0이면 비음수 정지력을 보장한다. 정지력 모델은 깊이 커널의 물리적 입력이며, 깊이 분포 자체가 아니다. 실측이 부족한 구간에서 계산 대리모델이 빨라져도 calibration bias가 사라지지 않는다. H–Al에서 보고된 속도 개선을 B/P/As–Si에 정량 전용할 근거: **not found**. 출처 https://www.nature.com/articles/s41524-024-01374-8 ; https://doi.org/10.1016/j.nimb.2024.165336 .

### 3.4 MC 계산비용: 평균 수렴과 꼬리 수렴의 분리

Varun S. Vaidyanathan, David Scrymgeour, Michael Titze, 2024, NIM B 552, 165372. 35 keV Ga FIB 및 36 MeV C의 예에서 여러 시드로 SRIM을 병렬 수행하였다. 특정 출력에서 400개 입자 궤적도 10⁵ 입자 기준 계산과 5% 이내 차이를 보이고, 최대 100배 가속 사례를 보고했다. 이 기준은 독립 실험이 아니라 큰 표본 SRIM 출력이며 연구에서 선택한 5% 수렴 기준이다. https://doi.org/10.1016/j.nimb.2024.165372 ; https://www.sandia.gov/research/publications/details/automation-and-optimization-of-stopping-and-range-of-ions-in-matter-simulat-2024-07-01/ .

[제안/통계 유도] 독립 입자 n개의 종단 깊이 X_i를 샘플링했다면 평균의 계산 표준오차 SE(평균)=s_X/√n[nm]. 깊이 x*보다 깊은 입자의 비율 p를 p̂로 추정하면 SE(p̂)≈√(p(1-p)/n)이며, 표준오차의 상대값 r≈√((1-p)/(np))이다. 이 식은 독립 Bernoulli 꼬리 사건의 분산에서 유도한 계획식으로 희귀 사건의 정규근사 한계가 있다.

예시(실측 아님): p=0.001, 상대 SE 목표 r=0.1이면 n≈99,900. n=400의 경우 꼬리 사건 기대 개수는 0.4에 불과하다. 따라서 평균 모멘트 수렴에 충분한 궤적수가 희귀 채널링 꼬리에 충분하다는 보장이 없다. 꼬리 표본이 0이면 꼬리가 실제로 없다고 결론 내리지 않고 이항 신뢰구간을 평가한다. 위 연구의 계산 시간 개선은 후보 탐색 비용 절감에만 전이하고, 실제 실리콘의 물리 오차를 줄였다는 주장으로 쓰지 않는다. 근거 https://doi.org/10.1016/j.nimb.2024.165372 ; 채널링 형상 근거 https://doi.org/10.1103/PhysRevA.111.032818 .

## 4. (d) 공개 실측 자료: 새 후보와 독립성 판정

### 4.1 자료 등급

[제안] L0=계산값만, L1=실측 그림 및 명목 입사 fluence, L2=실측 형상과 독립 측정한 잔류량(같은 시료), L3=L2+입사 전류/면적/에너지/각도 이력, 교정·점별 또는 공분산 불확도와 공개 수치형 원자료. 이는 프로젝트 데이터 분류 제안이다. 선행 보고서의 NIST 인증서 L2급 자료를 보존하며 다음 신규 출처를 별도로 추가한다. 근거: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://doi.org/10.1103/PhysRevA.111.032818 .

| 신규 후보 | 물리량/입력 | 원자료 위치와 계측 | 독립 선량·불확도 및 판정 |
|---|---|---|---|
| Nordlund 2025/Cai 1996, 1998 | B/P/As–Si, 15–200 keV의 표 내 사례, 대부분 10¹³ ions/cm², 200 keV P 2.5×10¹³ | PDF Figs.18–20 농도 vs 깊이; Table VI 디지타이징한 창 평균, Fig.18 산화막 계산 민감도 | 명시 fluence이나 별도 교정된 입사량/잔류량 계측 not found. 디지타이징 약 ≤1%, SIMS 자체 오차 not found. L1 |
| Holmes 2024, 시료 A | 자연 Si(100), PF₂⁺ 20 keV, 3×10¹⁴ molecular ions/cm², 무열처리 | Table 1, Fig.3a; TOF-SIMS 30 keV Bi⁺ 분석, 500 eV Cs⁺ sputter, 50 nm Pt cap | 입사량 명시, 독립 잔류량 및 측정점별 확장불확도 not found. L1; 분자 이온 별도 |
| Acharya 2024, 시료 1/2 | ²⁸Si²⁺ 45 keV; 0.84–1.18×10¹⁹ ions/cm² 범위 | Table 2, Fig.2a–d isotope ratio, AFM crater, TEM Fig.4 | 입사 Faraday 계측, 전후 전류 일치도 <4%; 독립 절대 잔류 원자수 not found. L1+; 동위원소/초고선량 범위 밖 사례 |
| Bolorizadeh 2004 | P₂⁺, P 원자당 1–30 keV, 10¹³–10¹⁵ cm⁻² 명목 | Fig.7 ToF-SIMS, 5 keV P 기준 implant에 대한 NRA; 공개 웹 본문/그림 설명 | 5 keV 10¹⁵ cm⁻² 명목 시료 NRA 정확도 5%로 보고. 다른 저선량 형상은 같은 보정계수 사용. 독립 입사 교정/깊이별 불확도/공개 원시 수치 not found. 기준 시료 L2 후보, 다른 시료 L1 |
| Rao et al. 2026 | B 주입 표준 웨이퍼, Ar⁺ PAI 대비 α-Si | SIMS 깊이 분포, 동위원소비, NDP 정량 및 면내 균일성; 초록 접근 | 원표 번호/에너지/fluence/uncertainty/독립 인증값 not found. L2 후보, 아직 데이터 등록 보류 |

행별 출처: Nordlund https://www.mv.helsinki.fi/home/knordlun/pub/Nor25.pdf ; https://doi.org/10.1103/PhysRevB.54.17147 ; https://doi.org/10.1142/S0129183198000352 . Holmes https://doi.org/10.1002/qute.202300316 ; https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/qute.202300316 . Acharya https://www.nature.com/articles/s43246-024-00498-0 . M. A. Bolorizadeh, S. Ruffell, I. V. Mitchell, R. Gwilliam, 2004, NIM B 225(3), 345–352, https://doi.org/10.1016/j.nimb.2004.04.180 ; https://www.sciencedirect.com/science/article/abs/pii/S0168583X04007530 . Rao Zhangfei, Qin Kailiang, Guo Guojian, Xiao Caijin, Li Ning, 2026, Microelectronics & Computer 43(7), 133–140, https://doi.org/10.19304/J.ISSN1000-7180.2025.0425 ; https://mc.spacejournal.cn/en/article/doi/10.19304/J.ISSN1000-7180.2025.0425 .

### 4.2 데이터별로 주의할 추가 교훈

- Holmes(2024) Fig.3a는 약 30 nm까지의 근표면 SRIM 비교와 더 깊은 영역의 실제 농도 차이를 명시한다. Fig.3b는 열처리 후의 별도 결과이므로 S109 주입 직후 커널 학습에 섞지 않는다. SIMS의 Pt cap과 background 신호 역시 계측 조건으로 저장한다. https://doi.org/10.1002/qute.202300316 .
- Bolorizadeh(2004)는 NRA에 의한 절대 P 양 정량을 다른 분야인 핵반응 계측과 결합했다. 100 mm Si(100), 7° tilt/25° twist, P₂⁺ 사용 조건. Fig.7은 1/2/10/30 keV P의 명목 10¹⁴ cm⁻² 프로파일이고, NRA를 수행한 5 keV 고선량 시료와 동일한 독립 검증 시료라고 볼 수 없다. 이 연구가 깊이/fluence 전 범위에서 관찰하지 못한 self-sputtering 손실을 모든 이온의 η=1로 일반화하지 않는다. https://doi.org/10.1016/j.nimb.2004.04.180 .
- Rao et al.(2026)은 Ar⁺ 선행 비정질화와 비정질 Si에 주입하는 표준시료 제조법을 비교했다. 초록의 보고에 따르면 비정질 Si 방식은 깊이 분포와 면내 균일성 측면에서 우수하며 NIST SRM 2137과 유사한 깊이 곡선을 보였다. 이는 저자들의 해당 비교 결과이지 외부 인증기관에서 동등성을 확정한 것으로 해석하지 않는다. 2021년 중국 GB/T 40109-2021 SIMS Si 내 B 깊이 분석법도 참고문헌에 제시된다. 그 표준의 공식 전문과 요구 불확도는 **not found**. https://mc.spacejournal.cn/article/doi/10.19304/J.ISSN1000-7180.2025.0425?viewType=HTML ; https://mc.spacejournal.cn/en/article/doi/10.19304/J.ISSN1000-7180.2025.0425 .

전체적으로 이번 추가 조사에서 독립적으로 명시된 명목 fluence와 공개 형상은 확보했으나 완전한 L3 데이터세트는 **not found**. 선행 보고서의 인증 표준물질 이외에 모든 필요한 항목을 새로 확보했다고 주장하지 않는다. 추가 조사에서 실제 원시 SIMS 배열을 다운로드하거나 직접 수치화하지 않았다.

## 5. (e) 통계·의료기기·산업공학에서 가져올 검증 방법

### 5.1 FDA의 신뢰성 평가와 임계값 기반 판정

[권위 지침] FDA, 2023년 11월, 'Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions', final guidance. 물리·기전 기반 모델의 사용 맥락(Context of Use, COU)과 모델이 의사결정에 미치는 영향, 잘못된 판단의 결과에 따라 요구 신뢰성을 결정하는 위험 기반 틀이다. ASME V&V 40-2018 공식 표준 개요도 같은 원칙을 설명한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices .

FDA, 2024-02-07, Regulatory Science Tool RST24CM03.01, 'A Threshold-based Approach to Determining an Acceptance Criterion for Computational Model Validation'. 안전/성능 한계가 이미 주어진 상황에서 모델-실험 비교 허용기준을 정하는 보조 방법을 제시한다. 핵심은 비교 오차의 허용수준이 사용 맥락 및 의사결정 한계에서 유래해야 한다는 것이다. https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation .

[제안] TAKT의 COU를 세 단계로 분리한다.

| 의도 | 신뢰 수준 계약 | 결과 표시 |
|---|---|---|
| 교육/공장 흐름·시간 | 선량 장부, 보존 및 범위 검사, 정성적인 깊이 모양 | 물리 예시, 정확도 미검증 |
| 조업 조건 비교/레시피 후보 순위 | 독립 형상과 선량 검증, 조건별 오차·불확도 및 순위의 민감도 | 해당 범위 내 비교 가능 |
| 실공정 레시피 의사결정 | 독립 장비·시료·오류한계, 하류 품질 임계값으로부터 유도된 허용오차 및 판정 계약 | 충분한 증거가 없으면 판단 보류 |

이는 의료기기 규제의 공장 적용이 아니라 평가 논리의 전이다. 수치 허용오차의 실공정 승인 자료는 **not found**.

### 5.2 사전 허용오차: 하류 임계값에서 역산한다

[제안/유도] 하류 품질 지표 Y(y), y=(D_ret,R_p,σ,F_tail 등)의 허용 경계 B가 존재할 때, 기준 상태 y₀에서 해당 용도에 필요한 여유 m=|B-Y(y₀)|를 계산한다. D_ret의 단위 atoms/cm², R_p와 σ는 nm, F_tail 무차원, Y와 m은 하류 품질 지표 단위. 독립 시험 또는 보수적 민감도 분석으로 L_i≥|∂Y/∂y_i|의 범위 상한을 확보할 수 있으면 다음 조건은 선형화 영역에서 보수적인 오차 예산의 예이다.

$$
\sum_i L_i T_i + U_{\rm downstream}\le m.
$$

T_i: 관측량별 허용 절대오차(원래 물리 단위), L_i: Y 단위/y_i 단위, U_downstream: 하류 모델 및 측정의 불확도 예산(Y 단위). 더 엄밀한 보증은 모든 허용구간에서의 유효 Lipschitz 상한 또는 비선형 직접 계산을 필요로 한다. 여기서 선택한 T_i는 측정의 표준오차가 아니라 공정 사용자가 감당할 수 있는 모델 오차다. 예시 산술: 가상 Y 허용 여유 4 단위 중 downstream에 1 단위를 할당하면 주입 모델의 예산은 3 단위. 다른 물리량은 고정이고 독립 측정 L_R=0.5 Y-unit/nm라면 T_R≤6 nm. 이 값은 **가상 예시이지 문헌/실제 장비 허용오차가 아니다**. 근거가 되는 판단 개념 https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation .

예측-실측 차 e_i=ŷ_i−y_i에 대한 합성 확장불확도 U_i를 별도 동결한다. PASS 조건을 |e_i|+U_i≤T_i, FAIL을 |e_i|−U_i>T_i, 나머지를 INDETERMINATE로 둔다. 이는 우리 판정 규칙이며 FDA 지침의 강제 식이 아니다. 상관이 있으면 차의 분산 Var(ŷ−y)=Var(ŷ)+Var(y)−2Cov(ŷ,y)를 사용하고, 계측·계수·수치·모델형 오차를 구분한다. 실제 독립 측정 불확도가 없거나 공정 한계를 모르면 PASS를 발급하지 않는다. 근거 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

### 5.3 통계학: 평균 coverage가 특정 위험 조합을 보호하지 않는다

Isaac Gibbs, John J. Cherian, Emmanuel J. Candès, 2025, JRSS Series B 87(4), 1100–1126, 'Conformal prediction with conditional guarantees'. 미리 정한 그룹 또는 유한 차원 분포 이동 집합에 대해 조건부 coverage를 개선하는 틀을 제시하였다. 임의 분포 전체에 대한 완전한 유한표본 조건부 coverage는 일반적으로 불가능하다는 제한도 설명한다. https://doi.org/10.1093/jrsssb/qkaf008 . Yachong Yang, Arun Kumar Kuchibhotla, Eric Tchetgen Tchetgen, 2024, JRSS Series B 86(4), 943 이하, 'Doubly robust calibration of prediction sets under covariate shift'는 공변량 이동 가정에서의 보정 방법을 다룬다. https://academic.oup.com/jrsssb/article/86/4/943/7618755 ; https://arxiv.org/abs/2203.01761 .

[제안] 간단한 그룹별 split conformal은 아래와 같이 설계할 수 있다. 같은 실험 시료 내 깊이 bin을 독립 표본으로 세지 않는다. n_g개의 독립 validation 전 calibration 웨이퍼를 그룹 g에 모은다. y_i는 웨이퍼별 R_p[nm] 또는 다중 정규화 최대 잔차, ŷ_i는 고정 모델의 예측값. 단일 관측량이면 s_i=|y_i−ŷ_i|[nm]; r_g는 순위 ceil((n_g+1)(1−α))의 calibration score. 순위가 n_g보다 크면 유한 상한이 없음을 표시한다.

$$
\mathcal I_g(u)=[\widehat y(u)-r_g,\widehat y(u)+r_g],\qquad
\widehat{\mathrm{coverage}}_g=\frac{1}{m_g}\sum_{j=1}^{m_g}\mathbf1[y_j\in\mathcal I_g(u_j)].
$$

r_g: nm, α: 목표 miscoverage 확률, m_g: 독립 test 웨이퍼 수, coverage: 비율. 표준 split conformal의 순위 원리에 기반한 구현 제안으로 calibration과 새 데이터의 그룹 내 교환가능성 등이 전제된다. 그룹 예: B/P/As, 무작위/채널, 산화막 구간, 손상 유무, 에너지 구간. α=0.05에서 유한 분위수에 최소 19개 calibration 표본이 필요한 것은 순위식의 산술적 결과이며, 19개가 실험 검증에 충분하다는 뜻은 아니다. 공정이 바뀌어 P(y|u)도 이동하거나 그룹 내 데이터가 없으면 위 방법은 보장하지 않는다. 데이터 부족 시 abstain. 출처 https://doi.org/10.1093/jrsssb/qkaf008 ; https://arxiv.org/abs/2203.01761 .

### 5.4 산업공학: 운영 범위를 실험으로 배우되 검증 자료를 아낀다

Guoyan Li, Yujia Wang, Swastik Kar, Xiaoning Jin, 온라인 2025, IISE Transactions 58(3), 257–271 (2026), 'Bayesian Optimization with Active Constraint Learning for Advanced Manufacturing Process Design'. 비싼 실험에서 제약의 학습과 목적 최적화를 나누어 수행하는 틀을 제안했으며 실제 2D 재료 합성 사례를 포함한다. https://doi.org/10.1080/24725854.2025.2475505 .

[제안] 여기서는 아직 최적 레시피를 찾지 말고 모델 운영 범위의 경계를 확인한다. 입력 u=(E,θ,φ,oxide,fluence,T,...)에 대해 비용 c(u)>0와 예상 검증 정보 가치 v(u)를 사용하여

$$
u_{\rm next}=\arg\max_{u\in\mathcal U_{\rm approved}}\frac{v(u)}{c(u)}
$$

를 실험 계획의 후보 선정으로 사용할 수 있다. v: 예를 들어 필수 관측량의 예측분산 감소를 허용오차로 무차원화한 기대값; c: 실험 시간 h 또는 비용 원(한 실험에서 일관된 단위); U_approved: 장비 및 공정 책임자가 승인한 후보 집합. 실제 의사결정의 예시는 다음과 같다. 모델끼리 차이가 큰 산화막/각도 조합을 우선 측정하되 독립 홀드아웃 시료에는 접근하지 않는다. 안전한 레시피를 보장하거나 장비를 제어하는 공식은 아니다. Li 등의 방법의 전이이며 이 식이 논문과 동일한 알고리즘이라는 뜻은 아니다. 출처 https://doi.org/10.1080/24725854.2025.2475505 ; https://doi.org/10.1103/PhysRevA.111.032818 .

## 6. 새 held-out 검증 계약 (후향 공개 케이스 + 전향 미측정 케이스)

### 6.1 A1 — 공개자료 재현: 15 keV B [100]과 비채널 쌍

[제안] 선행 보고서 H1–H3를 반복하지 않고, Nordlund(2025)의 Fig.19b 및 Table VI에 추가된 15 keV B [100] 시료를 독립 방향 검증에 쓴다. Cai 자료 전체를 모델 학습에 썼다면 이 사례는 독립 검증에 부적격이다. 학습에는 동일 문헌의 [100] 15 keV 조건과 관련 재분석 결과를 모두 제외하고, 사전에 별도 비채널 계수 및 결정 계산 입력을 동결한다. Fig.19b를 이미 본 문헌 조사이므로 여기서의 검증은 후향 재현이며 진정한 블라인드가 아니다.

| 항목 | 계약 |
|---|---|
| 입력 | B, 15 keV, Si(001) 표면의 [100] 축 채널 조건(결정 등가축 표기 확인), 10¹³ ions/cm² 명목 fluence |
| 추가 입력 | 2025년 재현 계산의 산화막 2.2 nm, 300 K, 각분산 1°는 가정/문헌 모사값으로 표시; 실제 원 시료 산화막 독립 측정 not found |
| 입력 이력 | 단일 주입 조건. 실제 I(t), 면적, q, 온도 시계열 not found; 형상 검증에 한정 |
| 비교 대상 | Fig.19b 실측 곡선; Table VI의 4.6–315.9 nm 창 평균 118.5 nm |
| 음성 대조 | 15 keV B 비채널, 별도 8.9–282.7 nm 창 평균 63.8 nm; 두 창이 달라 직접 효과량으로 사용하지 않음 |
| 예측 산출 | 새 커널의 해당 창 평균, 동일 창의 분포와 꼬리 분율, 구간별 농도; 깊이 straggle 원표 not found |
| 판정 | 실측 기기 불확도 없으므로 재현 오차 기록은 가능하나 독립 물리 정확도 PASS는 금지 |

출처: Nordlund et al. (2025), Fig.19, Table VI, §range comparison, https://www.mv.helsinki.fi/home/knordlun/pub/Nor25.pdf ; https://doi.org/10.1103/PhysRevA.111.032818 ; Cai et al. (1996), https://doi.org/10.1103/PhysRevB.54.17147 .

### 6.2 A2 — 진정한 전향 시험: 같은 총전하, 다른 시간 역사 및 방향

[제안/미실행] 새 시료 3군을 실험 책임자가 준비한다고 가정한다. 저선량 및 중저에너지 B 사례를 선택한 근거는 Nordlund et al.의 비교 범위이다. 실제 조건 및 허용오차는 장비와 하류 품질 요구를 확인한 후 사전에 승인해야 한다. 아래 수치들은 검증 설계 예시이며 실험 결과가 아니다.

- 시료 A2a: 평탄 Si(001), 무열처리, ¹¹B⁺, 15 keV, 비채널 방향(기존 실측이 있는 7° tilt/30° twist를 후보로 하되 해당 15 keV 시험에서 독립 확인), 동일 lot의 산화막 및 온도 실제 측정, 실제 조사 면적 1 cm².
- 시료 A2b: A2a와 같은 레시피, 총전하만 같고 beam-off/전류 변화 이력 다르게 구성.
- 시료 A2c: 별도 같은 lot의 [100] 채널 방향, 다른 조건은 일치. 정확한 각분산을 측정하여 방향 의존 커널을 시험.
- 아래 전류 이력은 완전한 도달 보정 및 단원자 +1 가정의 합성 입력. 실제 장비에서 이 값이 가능한지/허용되는지: **not found**.

| 구간 | A2a 및 A2c | A2b |
|---|---|---|
| 첫 빔 on | 10 nA × 160.2176634 s | 10 nA × 80.1088317 s |
| 중간 off | 없음 | 10 s |
| 두 번째 on | 없음 | 5 nA × 160.2176634 s |
| 총 교정 전하 | 1.602176634×10⁻⁶ C | 1.602176634×10⁻⁶ C |
| 명목 입사 fluence | 10¹³ ions/cm² | 10¹³ ions/cm² |

산술은 e=1.602176634×10⁻¹⁹ C에 의해 유도한다. https://physics.nist.gov/cuu/Constants/Value/e.html . 빔 설정 및 비교 아이디어의 근거 https://www.nature.com/articles/s43246-024-00498-0 ; https://doi.org/10.1103/PhysRevA.111.032818 . 비채널 각도의 선례는 Fig.19a의 80 keV 조건이며 15 keV에서의 범용 적절성을 주장하지 않는다. 이 시험의 실제 실행은 하지 않았고 실측 결과는 **not found**.

검증의 핵심은 A2a/A2b 선량 장부의 불변성을 검증하는 것과 깊이 형상까지 같다는 가정을 검증하는 것을 구분하는 것이다. 독립 잔류량 계측은 적합한 핵반응 분석 등 별도 방법을 택하고, SIMS는 별도 표준물질로 교정한다. B 동위원소 선택에 맞는 독립 분석법의 이 저선량에서의 실제 검출한계 및 불확도: **not found**, 장비 담당자 사전 확인 사항이다. 동위원소별 정량법 검토의 근거: https://mc.spacejournal.cn/en/article/doi/10.19304/J.ISSN1000-7180.2025.0425 ; https://doi.org/10.1016/j.nimb.2004.04.180 .

### 6.3 예측 관측량과 오차 (사전 등록)

[정의/제안] 측정 깊이 창 W=[a,b] (cm), SIMS에서 배경을 제외한 농도 C(x)[atoms/cm³]에 대해:

$$
D_W=\int_a^b C(x)dx,\quad
R_W=\frac{\int_a^b xC(x)dx}{D_W},\quad
\sigma_W=\sqrt{\frac{\int_a^b(x-R_W)^2C(x)dx}{D_W}},\quad
F_W(x_*)=\frac{\int_{x_*}^b C(x)dx}{D_W}.
$$

D_W: atoms/cm², R_W와 σ_W: cm, F_W: 무차원(단 x*∈W); 동일 창에서 D_W>0일 때만 정의. 범위가 제한된 측정의 창 모멘트를 전체 투영 깊이로 해석하지 않는다. 2025년 비교의 동일 창 방법 근거 https://www.mv.helsinki.fi/home/knordlun/pub/Nor25.pdf .

| 관측량 | 오차 및 단위 | 주의 |
|---|---|---|
| D_inc, D_ret | ŷ−y atoms/cm²; 상대오차 100(ŷ−y)/y % | 독립 참값 y>0, 입사·잔류 별개 |
| R_W, σ_W | 10⁷(ŷ−y) nm (cm 기준) | 실험 σ가 없다면 독립 합격 보류 |
| F_W | 100(ŷ−y) percentage points | 동일 W, x*는 예측 전에 지정 |
| C(x) | RMSE = √(Σ_i Δx_i(Ĉ_i−C_i)² / Σ_i Δx_i), atoms/cm³ | 같은 depth grid 또는 bin 평균, 동일 측정 응답 |
| 전체 형상 | W₁=∫_W|F_pred(x)−F_obs(x)|dx, cm (1D 정규화 CDF 거리) | 양쪽 동일 창에서 정규화하고 선량 오차를 별도로 평가 |

W₁은 1D 정규화 분포의 CDF 기반 거리 정의를 이용한 제안 지표이며, 미검출 꼬리를 0으로 확정하지 않는다. RMSE는 유효 측정 깊이 구간 폭으로 가중하여 단위 보존. 선량, 평균, straggle, 꼬리 모두 목적에 따라 필수 관측량으로 사전 확정한다. 문헌의 원래 허용기준을 주장하는 것이 아니라 형상 비교 구조와 판정 계약의 전이이다. 근거 https://doi.org/10.1103/PhysRevA.111.032818 ; https://doi.org/10.1016/j.zemedi.2022.11.011 ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation .

실측 공개 전에 등록할 항목: (1) COU와 하류 품질의 여유 m; (2) 목표 observables와 T_i, U_i의 평가 규칙; (3) 데이터 분할 및 group, 동일 wafer/campaign의 상관; (4) beam history와 계수/모델/코드 해시; (5) LOD/LOQ, 깊이 응답, 면적·동위원소 보정; (6) PASS/FAIL/INDETERMINATE/OOD 판정; (7) 허용오차 미확정·불확도 미확보 시 합격 금지. 실제 시험의 T_i 승인값, 실측 관측량, 판정 결과 모두 **not found**. 위험 기반 사전 결정 근거 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://doi.org/10.1093/jrsssb/qkaf008 .

## 7. 공통 물리 엔진을 위한 구체적인 변경안

[제안] 핵심 상태와 계수의 책임을 나눈다. 기존 공정 엔진의 정확한 저장/복원이라는 요구에 맞춰 이온 궤적을 틱마다 재실행하지 않고 계수 생성과 실행을 분리한다.

| 계층 | 저장 및 실행 계약 |
|---|---|
| BeamMeasurement | species/isotope, charge state, molecular stoichiometry, I(t), beam-off, scan position/time, surface cell area, E distribution, angular distribution, calibration ID |
| MaterialState | 표면 기준 좌표, layer stack, crystal orientation, surface change, temperature, prior damage; 상태 이력이 없으면 유효 범위 명시 |
| ImplantKernel | normalized CDF/analytic kernel, retention 별도, physical validity domain, stopping provenance, computed/measured/fitted flag, version, source URL, figure/table, covariance |
| Ledger | incident ions, constituent atoms, retained atoms, losses, current surface coordinates, unmeasured/unknown flags, uncertainty |
| MetrologyModel | SIMS response window, RSF/cap/background, NDP/NRA traceability, calibration vs validation roles |
| ValidationRecord | COU, specimen/lot/group, source lineage, frozen prediction/contract hashes, error units, tolerance, uncertainty, pass status |

위는 새 구현 제안이며 실제 레포 코드 변경은 하지 않았다. 근거 https://doi.org/10.1103/PhysRevA.111.032818 ; https://nds.iaea.org/stopping ; https://doi.org/10.1002/qute.202300316 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

구현 순서:

1. 전하 상태/원자 구성과 잔류량 분리 테스트 → 고정 커널의 bin 합 및 save/restore 테스트. 같은 총전하의 분할은 incident 장부에서 불변이어야 한다. 다만 damage/thermal history가 달라지면 retained 형상은 달라질 수 있다.
2. IAEA 실측 stopping 표와 SRIM/MD 계산 계수 파일을 provenance가 다른 종류로 등록. Nordlund 표/그림으로 low-dose 방향 검증 케이스 구축. 같은 원 논문에서 유래한 데이터는 별도 출처처럼 중복 계산하지 않음.
3. 상이한 입력을 다루는 CDF 라이브러리에서 범위 검사와 보간 검증. 표면층 미상, 결정 방향 미상, 높은 선량 손상 등은 별도 고정밀 경로 또는 abstain.
4. 분자 이온과 moving-surface 모드는 별도 어댑터로 단계적으로 확장. 희귀 꼬리 계산 정밀도와 실험 정확도를 따로 기록.
5. 실제 입력·출력 독립 계측과 사전 허용오차를 확보한 A2 전향 시험 후에만 의도된 사용에서 합격. 향후 비용이 큰 실험은 경계에서 정보가치가 큰 조합을 우선하되 test는 동결.

출처: https://nds.iaea.org/stopping ; https://doi.org/10.1103/PhysRevA.111.032818 ; https://doi.org/10.1016/j.nimb.2024.165372 ; https://doi.org/10.1002/qute.202300316 ; https://www.nature.com/articles/s43246-024-00498-0 ; https://doi.org/10.1080/24725854.2025.2475505 .

## 8. 확립/관행/조건부 및 조사 제한

- [확립] 입사 이온의 전하수와 원자수 회계를 구분하는 보존법칙, 물질/방향에 따른 정지력과 주입 깊이 차이, 해당 연구에서의 실측 계측 사례. https://physics.nist.gov/cuu/Constants/Value/e.html ; https://doi.org/10.1103/PhysRevB.107.085110 ; https://doi.org/10.1103/PhysRevA.111.032818 .
- [관행] Faraday cup 및 SIMS, 정지력 자료와 MD/BCA를 이용하는 커널 생성, 별도 선량/형상 시험. https://www.nature.com/articles/s43246-024-00498-0 ; https://nds.iaea.org/stopping ; https://doi.org/10.1016/j.nimb.2024.165372 .
- [조건부·논쟁] 방향에 무관한 전자 정지력, 반발 포텐셜만으로 충분하다는 근사, 평균의 수렴이 꼬리 예측을 보장한다는 가정은 제한된다. 모델 형태 및 입력·측정 불확도를 함께 평가해야 한다. https://doi.org/10.1103/PhysRevB.107.085110 ; https://doi.org/10.1103/PhysRevA.111.032818 ; https://doi.org/10.1016/j.nimb.2024.165372 .
- [제안] CDF 혼합 보간, 계측 이중 장부, 그룹별 불확도, 검증 위험등급은 프로젝트용 설계 결정으로 승인받지 않았다. 의료/통계의 숫자 기준을 그대로 옮기지 않았다.
- **not found:** 모든 B/P/As–Si 조건의 독립 실측 R_p·σ·f_ch·η 및 측정 공분산, 실제 시간별 전류/스캔/전하 상태·면적·에너지·각도 이력과 별도 fluence/retention, 절대 깊이 농도 원시 배열 및 불확도가 한꺼번에 있는 공개 신규 L3 데이터셋, 실제 프로젝트 품질 임계값에서 계산된 허용오차, 전향 검증 결과.
- 조사 접근 제한: Nordlund 공개 PDF의 텍스트/표와 그림 설명은 읽었으나 페이지 스크린샷 요청은 cache miss로 실패했다. 따라서 그림의 점을 직접 디지타이징하지 않고 Table VI에 이미 실린 값만 환산했다. Nature의 Acharya 및 Ward 원문, IAEA DB, Zenodo 파일 목록, FDA 지침 공식 페이지, Gibbs 원문은 열었다. ScienceDirect 및 Wiley의 일부 직접 열기 요청은 403/캐시 오류가 있어 검색으로 노출된 원 논문 초록·본문 일부와 기관 페이지를 이용했다. Rao 2026은 공개 검색에서 제공된 중국어/영어 초록 수준 확인이며 본문과 표를 확보하지 못했다. 인용한 데이터 압축파일과 원시 SIMS 배열은 실행/다운로드하지 않았다. 이 보고서는 조사 결과와 시험 계획이지 검증 실행 보고서가 아니다.

## 9. 최종: 이웃 분야 시각이 우리에게 바꾸는 것 → 근거 URL

| ID | 변경 권고 | 근거 URL |
|---|---|---|
| A01 | 검출 사건, 입사 이온, 실제 목표 Si 잔류를 서로 다른 장부로 분리 | https://doi.org/10.1002/adma.202103235 ; https://www.nature.com/articles/s43246-024-00498-0 |
| A02 | 전하 상태·분자 원자 수·구성원별 운동에너지의 계측 계약 | https://doi.org/10.1002/qute.202300316 ; https://www.nature.com/articles/s43246-024-00498-0 |
| A03 | 전자 stopping 독립 실측과 궤적/에너지 손실 분산을 깊이 모멘트와 분리 | https://doi.org/10.1103/PhysRevB.107.085110 ; https://nds.iaea.org/stopping |
| A04 | 평균만 맞추지 않고 꼬리와 혼합 모델을 별도 검증 | https://doi.org/10.1016/j.zemedi.2022.11.011 ; https://doi.org/10.1103/PhysRevA.111.032818 |
| A05 | 보존형 CDF 커널 및 단일 에너지 이후 복합 이력 시험(검증 필요한 설계) | https://doi.org/10.1088/1361-6560/acb6cd ; https://doi.org/10.1103/PhysRevA.111.032818 |
| A06 | IAEA 2026-01을 실측 stopping 자료 공급원으로 추가하고 fit/test 출처 계보 분리 | https://nds.iaea.org/stopping ; https://doi.org/10.1016/j.nimb.2024.165336 |
| A07 | MDRANGE/새 원자쌍 포텐셜을 오프라인 결정 커널 후보로 평가, 산화막·각도·손상 OOD 검사 | https://doi.org/10.1103/PhysRevA.111.032818 ; https://zenodo.org/records/14172633 ; https://gitlab.com/acclab/MDRANGE |
| A08 | TDDFT 대리모델과 병렬 MC는 오프라인 가속용, 꼬리 수렴 따로 검사 | https://www.nature.com/articles/s41524-024-01374-8 ; https://doi.org/10.1016/j.nimb.2024.165372 |
| A09 | 새 SIMS 비교자료 Figs.18–20/Table VI와 PF₂⁺ Fig.3a 등록, 독립 선량 여부 명시 | https://www.mv.helsinki.fi/home/knordlun/pub/Nor25.pdf ; https://doi.org/10.1002/qute.202300316 ; https://doi.org/10.1016/j.nimb.2004.04.180 |
| A10 | 중국 2026 NDP+SIMS 표준시료 연구의 수치형 원표 확보 전 데이터 등록 보류 | https://doi.org/10.19304/J.ISSN1000-7180.2025.0425 |
| A11 | 초고선량·표면 변화는 별도 상태 방정식, 정적 커널 범위 밖 | https://www.nature.com/articles/s43246-024-00498-0 |
| A12 | 용도/위험 기반 사전 허용오차, 불확도 없는 PASS 금지, 독립 전향 A2 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation |
| A13 | 그룹별 coverage 및 wafer 단위 분할, 분포 이동·데이터 부족에서 abstain | https://doi.org/10.1093/jrsssb/qkaf008 ; https://arxiv.org/abs/2203.01761 |
| A14 | 경계 조건의 정보가치에 따라 새 실험을 선정하되 독립 시험은 고정 | https://doi.org/10.1080/24725854.2025.2475505 ; https://doi.org/10.1103/PhysRevA.111.032818 |
