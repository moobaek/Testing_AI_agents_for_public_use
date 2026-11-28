---
id: S115-webgpt-critic
question_id: S115
domain: semiconductor-processes
source: webgpt-critic
title: 와이어 본딩의 접합 강도와 공정창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WIRE_BOND 행의 공정 모델·실측 연결 한계
---
# S115 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S115 보완 연구 — 와이어 본딩 강도 축약 모델의 반례, 식별 불가능성, 시험 편향 및 반증 계약

- 조사일: 2026-11-29.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S115/webgpt.md (master, 읽은 blob SHA b88c3df50fb91c89927d256d989fe6a27fef540d). 선행 보고서의 Mayer–Schwizer 형성 모델, 경쟁 파단 모델, 표준 및 Shah/Zhou 데이터 정리를 되풀이하지 않는다. 그 보고서가 제안한 구조에 대해 어떤 경우에 틀리는지 조사한다.
- 범위: 미세 열초음파 ball–stitch 본딩을 우선 대상으로 하되 굵은 Cu power-device 본딩과 웨지 연구는 전이 가능성의 반례로만 사용한다. 공정의 시작은 정상 FAB가 패드에 접근하는 시점, 종료는 공구 이탈 및 두 번째 접합/루프 형성이 완료된 시점으로 가정한다. 첫 접점의 내부 모델과 루프 조립 및 가상 파괴시험은 분리한다. 노화는 별도 상태전이이다.
- 분류: [실험] 원저자가 해당 조건에서 관측한 결과, [관행/규격] 시험 및 평가 관행, [조건부] 저자 기구 해석 또는 제한된 결과의 해석, [제안/도출] 본 보고서의 반증 가능한 구현·수학적 도출. [not found] 이번 검색으로 확보하지 못한 증거이며 존재하지 않는다는 뜻이 아니다.
- 검색: ultrasonic wire bonding overbonding, impact ultrasound, pad splash, cratering, failure mode shear pull, intermetallic coverage correlation, test-induced cracks, shear speed, round robin, uncertainty 등의 검색어를 사용했다. 공개 저자 논문과 학회 자료를 열람했고, 전문 접근이 막힌 자료는 발행사 초록/공개 저자 요약으로 한정한다. Deep Research는 사용하지 않았다.

## 0. 판정 요약 — 강도가 맞아도 물리가 틀릴 수 있다

기존 형성+손상 모델은 연구용 구조로 보존하되, **공정창 전체의 검증된 모델이라는 판정은 보류**한다. 단순히 초음파 누적량이 클수록 접합면은 증가하고 손상도 증가한다는 이중 상태만으로는 충격 구간의 연화, 접합 중 미끄럼 전이, 패드 잔여 두께, 시험이 만든 파괴, 후속 노화를 구별할 수 없다.

| 반증 대상 | 반대 증거 | 판정 |
|---|---|---|
| 더 많은 초음파는 더 많은 손상이라는 단조 가정 | 적절한 초기 초음파를 사용하고 충격력을 낮춘 Cu 공정에서 동일 목표 shear 응력을 달성하면서 Al splash가 줄었음 | 단조 손상 법칙을 전 공정창에 적용 금지. Rezvani 등 2013, Tables 2–4, https://doi.org/10.1016/j.microrel.2013.03.003 |
| 단일 최대 초음파/수직력으로 공정창을 정의 | 최대 설정이 더 큰 segmented 조건이 오히려 단락 손실이 작았음 | 파형의 구간과 동시작용을 저장. Manalo 등, 31st ASEMEP, Table II, https://seipi.org.ph/wp-content/uploads/2025/05/Bond-Pad-Crack-Elimination-on-Power-Semiconductor-Devices-With-Sensitive-Bond-Pad-Structure.pdf |
| Cu가 더 단단하므로 같은 입력에서 반드시 더 큰 초음파 패드 응력을 일으킨다 | 동일 설정 Au/Cu 실험에서 유의한 초음파 응력 차이가 관측되지 않음 | 소재 ID만으로 손상계수 배율 부여 금지. Qin 등 2011, https://doi.org/10.1016/j.microrel.2010.04.001 |
| 접합 면적 또는 IMC coverage를 높이면 항상 강도가 좋아진다 | 면적이 계속 늘어도 하중이 거의 포화하는 실험, IMC coverage와 강도 간 단순 상관을 지지하지 않는 보고 | 면적 관측과 강도 관측을 분리. Qi 등 2006, https://doi.org/10.1016/j.scriptamat.2005.07.042 ; Zulkifli 등 2012, https://doi.org/10.1007/s13404-012-0060-y |
| shear로 계면·패드 결함을 항상 더 민감하게 검출 | 특정 power-device에서는 노화 후 pull 파단 유형이 shear보다 민감 | 두 시험을 서로 대체하지 않음. Mazzei 등 2014, https://hdl.handle.net/11311/868362 |
| 높은 as-bonded strength는 높은 수명과 같다 | 노화 중 shear가 먼저 증가한 뒤 감소하는 레시피가 있음 | 노화 및 전기적 결함 별도 평가. Manoharan 등 2018, https://doi.org/10.1016/j.microrel.2018.06.061 |

이 문헌들은 서로 다른 시편·장비의 실험이다. 서로의 정량 계수를 직접 전이하는 것은 반증이 아니라 새 외삽 오류이다. 반례를 존재 증명으로 사용하되, 특정 소재 내에서 단조 증가가 성립하는 제한 구간까지 부정하지 않는다.

## 1. (a) 공정 경계: 제어 지령을 실제 접촉 입력으로 오해할 때

### 1.1 부하의 시작과 끝을 잘라내는 편향

[실험] Rezvani, Shah, Mayer, Zhou, Moon (2013), Microelectronics Reliability 53, 1002–1008, Fig. 3 및 Tables 2–4는 impact 구간에서 별도 초음파를 인가하는 공정을 비교했다. 그러므로 정상 dwell만 남기고 앞부분을 제거한 레시피 요약으로는 비교 실험 자체를 표현할 수 없다. 원저자 공개 PDF: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf ; DOI https://doi.org/10.1016/j.microrel.2013.03.003.

[제안] 시뮬레이터의 단위는 lot이 아니라 시도한 접점(attempted bond)으로 한다. 다음 단계로 상태를 넘겨야 하나, 다른 단계에서 일어난 변화까지 현재 단계의 접합 형성계수에 떠넘기지 않는다.

| 경계·기록량 | 누락했을 때의 실패 가설 | 요구 계측 및 단위 |
|---|---|---|
| FAB 형성 직후 → 첫 접촉 | 목 열영향부의 약화를 현재 접합 부족으로 오판 | FAB 지름 m, 와이어 실제 단면 m², 합금·EFO·열이력, 이전 단계 ID |
| 초기 충격 | force 평균만 같고 실제 압착/손상은 다름 | F_N(t) N, 최고값 N, 수직 변위 m, 접근 속도 m/s, 센서 동기 및 교정 |
| 초음파 초기/정상/종료 | 동일 평균 세기·dwell이라도 순서가 달라 물리 상태 변화 | 지령 u(t) 장비 단위, f(t) Hz, 진폭 A(t) m, 실제 접선력 F_T(t) N, 위상 rad, 시작·종료 시간 s |
| 패드 재료 | Al이라는 이름만 같아도 하부 파괴 저항이 다름 | 금속 적층 순서, 막두께 m, 산화막, 하부 dielectric, 지지 구조, 패드 온도 K |
| 공구 마모와 교체 | 같은 지령을 동일 접촉면 진폭으로 착각 | 공구 ID, 사용 횟수, 형상 m, 무부하 및 부하 교정의 위치·진폭 정의 |
| 접합 후 루프/두 번째 접합 | pull에서 처음 접합 외의 파괴를 첫 접합 실패로 오판 | 루프 형상 및 각도, 두 접점의 ID, 접점 간 거리 m |
| 시험 및 후속 공정 | 시험에 의한 파괴·노화 손상을 본딩 당시 손상으로 기록 | hook 위치 m, shear height m, 시험 속도 m/s, 파단 이미지, aging 이력 |

표는 구현 제안이다. 근거: 충격 파형과 장비 교정 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf ; 패드 적층과 파단 해석 https://hdl.handle.net/11311/868362 ; 공구 형상 https://doi.org/10.1016/j.mee.2006.04.003 ; 목 열영향부 및 시험 해석 https://doi.org/10.1007/s13404-012-0060-y.

### 1.2 같은 초음파 %는 물리적으로 같은 입력이 아니다

[실험] Goh & Zhong (2006), Microelectronic Engineering 83(10), 2009–2014, Development of capillaries for wire bonding of low-k ultra-fine-pitch devices: 레이저 간섭계로 측정한 capillary 끝/트랜스듀서 위치 진동 진폭의 비가 공구 외형 변경으로 37% 높아졌다. 두 공구에서 동일 발전기 출력은 동일한 끝단 진폭을 보장하지 않는다. 발행사 공개 초록·본문 미리보기 https://doi.org/10.1016/j.mee.2006.04.003 ; 저자 제공 원문 위치 https://www.researchgate.net/publication/223093350_Development_of_capillaries_for_wire_bonding_of_low-k_ultra-fine-pitch_devices.

[실험] Rezvani 등(2013)은 자기 장비의 horn tip 중심에서 1%를 26.6 nm peak-to-peak로 교정했다. 이 값의 반인 13.3 nm/%는 해당 위치의 zero-to-peak 환산값일 뿐이다. 출처: 위 논문 §2, https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf.

[도출] 다음 세 가지 변환을 하나의 상수로 축약하지 않는다.

$$
A_{\rm horn}=g_1(u,f),\qquad A_{\rm tip}=g_2(A_{\rm horn},f,\mathrm{tool}),\qquad
A_{\rm rel}=g_3(A_{\rm tip},F_N,\mathrm{contact},t).
$$

여기서 u는 장비 지령(예: %), f는 Hz, 모든 A는 m(진폭 정의 및 측정 위치 고정), g1–g3는 장비/공구/접촉별 전달함수이다. 마지막 두 함수의 모든 조건을 포괄하는 독립 측정 계수: **not found**. 근거: 위 공구 실험과 선행 보고서의 Shah 실측 자료 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.

[제안] 공구 교체나 마모로 g2가 달라졌을 때 이를 접합 재료의 물성 변화로 보정하면 안 된다. 미교정 입력은 strength 예측 미확정 상태로 남겨야 한다. 구형 capillary의 교정값으로 새로운 공구를 운영하는 모델의 독립 재현 검증: **not found**.

## 2. (b) 접합 형성 대 손상: 단조 법칙을 무너뜨리는 실험

### 2.1 초기 초음파를 더 써서 손상을 줄일 수 있다 — 핵심 반례 C01

[실험] Rezvani 등(2013)은 지름 25.4 µm, 순도 99.99% Cu 와이어와 2 µm Al/poly-Si 패드, 목표 BDC 약 57 µm 및 볼 높이 약 17 µm에서 초기 초음파와 충격력을 함께 바꾸었다. 정상 본딩력 400 mN, 본딩시간 25 ms였다. 아래는 논문 Tables 2, 3, 4의 선택된 집계값이다. 모든 초음파 %는 해당 장비 지령이다. 출처: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf (인쇄 pp. 1003–1007).

| 초기 초음파 % | 충격력 mN | 정상 US: 120 MPa 목표점 % | 최대 shear 응력 MPa | 목표점 splash µm |
|---:|---:|---:|---:|---:|
| 0 | 1000 | 63 | 130 | 25.4 |
| 12.5 | 925 | 59 | 131 | 21.9 |
| 25 | 900 | 57 | 136 | 21.3 |
| 37.5 | 800 | 55 | 143 | 17.8 |
| 50 | 700 | 57 | 135 | 26.7 |

[도출] 0%→37.5%의 splash 상대 감소율은 (25.4−17.8)/25.4≈29.9%이다. 논문 초록은 31% 감소를 보고하고 본문은 약 7.8 µm 감소를 기술한다. 표의 반올림된 수치로는 7.6 µm, 약 30%가 계산된다. 원표와 저자 요약을 별도 보존하며 임의로 맞추지 않는다. 동일 출력 목표에서 splash의 정의는 저자의 직경 차이(전체 splash diameter−BDI)이지 두께도, 단측 길이도, 손상 확률도 아니다. 출처: 동일 논문 Table 4 및 Fig. 8–10.

[조건부] 저자는 초기 US에 의한 음향 연화/표면 세정이 충격력과 정상 US 요구를 낮춘다고 해석하며, 너무 큰 초기 US에서는 이미 형성된 접합 영역이 진동을 방해할 수 있다고 설명한다. 이 기구 해석을 정량 독립 계수로 보지는 않는다.

중요한 한계: 충격력이 동시에 달라지므로 초기 초음파의 독립 인과효과가 30%라는 결론은 성립하지 않는다. 또한 전체 실제 계면에너지의 동일성이 확인되지 않았으므로 이 연구가 같은 에너지에서 다른 손상을 직접 입증한 것은 아니다. 그래도 **최대 지령 또는 한 종류의 초음파 입력만으로 손상을 정렬하는 모델은 이 조건부 공정의 반전을 설명하지 못한다.**

### 2.2 최대 힘과 세기만 보면 반대의 결론 — C02

[실험] Ginbert C. Manalo, Tonton C. Pinili, Sonny E. Dipasupil, Bond Pad Crack Elimination on Power Semiconductor Devices with Sensitive Bond Pad Structure, 31st ASEMEP National Technical Symposium(검색 색인 2022년경; 공개 PDF에 명시된 정확한 연도 not found). 0.35 µm smart-power 소자, 50.8 µm Pd-coated Cu wire. 단락에 의한 final-test 수율 손실은 다음과 같다(Table II).

| 설정(저자 상대 표기) | classic 손실 % | segmented 손실 % |
|---|---:|---:|
| 0.9x | 0.9 | 0 |
| High | 0.95 | 0 |
| 1.1x | 7.7 | 0 |

출처: https://seipi.org.ph/wp-content/uploads/2025/05/Bond-Pad-Crack-Elimination-on-Power-Semiconductor-Devices-With-Sensitive-Bond-Pad-Structure.pdf, Table I–II, Fig. 7–12.

[실험] 저자에 따르면 segmented 레시피의 최대 힘/US는 classic보다 높았지만 짧게 후반에 인가되었다. 반면 1.5x 조건에서는 양쪽에서 유전체 균열이 관찰됐다. pull 강도는 레시피에 비교적 둔감했고, shear는 segmented에서 더 높았다. 이 발표는 제조사 실험이지 독립 반복 시험은 아니다. 절대 force, US, dwell 파형 및 Table II 각 분모: **not found**. 따라서 0%는 관측된 표의 손실률이지 모집단 위험이 0이라는 주장도, 일반적인 공정창 상한도 아니다.

[제안] segmented를 무조건 안전한 레시피로 등록하지 않는다. 강도 최적화 목적함수만으로는 하부 절연 파괴를 제외하지 못하므로 별도의 관측량인 잔존 금속 두께, 단락 및 사후 crater 검사를 제약으로 사용한다. 근거: 위 Table II 및 Fig. 10–12.

### 2.3 Cu 소재 자체가 항상 더 큰 응력을 만드는가 — C03

[실험/무효 결과] I. Qin, A. Shah, C. Huynh, M. Meyer, M. Mayer, Y. Zhou (2011), Microelectronics Reliability 51(1), 60–66, Role of process parameters on bondability and pad damage indicators in copper ball bonding. 동일 25.4 µm Au/Cu 와이어 및 동일 설정에서 센서로 비교했을 때 초음파 패드 응력에 유의한 차이가 없었다. 같은 설정에서 Au 볼은 과변형, Cu 볼은 불충분한 변형이 나타났다. 최적 레시피 비교에서는 Cu에 더 큰 입력이 필요했다. 별도 constant-ball-diameter DOE는 44±1 µm 목표로 실시했다. 설정 히터 160 °C, 측정 패드 약 138 °C. 출처(발행사 공개 미리보기): https://www.sciencedirect.com/science/article/pii/S0026271410001605 ; https://doi.org/10.1016/j.microrel.2010.04.001.

[조건부] 동일 지령으로 비교할 것인가, 동일 기하·성능을 달성하는 조건끼리 비교할 것인가에 따라 원인 설명이 달라진다. 통계적으로 유의하지 않다는 것은 모든 효과가 0 또는 두 소재의 동등성이 증명됐다는 뜻이 아니다. 독립적으로 확인 가능한 동등성 한계, CI, 재현성 데이터: **not found**(전문 접근 제한).

[제안] 소재 효과를 비교할 때 C03-a 동일 입력과 C03-b 동일 목표 기하를 별도 실험한다. 소재 ID의 강도·탄성률을 단순히 손상률에 곱하는 규칙은 금지한다.

### 2.4 접합면적을 강도에 비례시킬 수 없는 조건 — C04

[실험] Jun Qi, Ngar Chun Hung, Ming Li, Deming Liu (2006), Scripta Materialia 54(2), 293–297, Effects of process parameters on bondability in ultrasonic ball bonding. Au 와이어 25 µm, Al 패드 2 µm, 180 °C 패드 온도, 138 kHz, 5 ms, ASM Eagle 60-XL. 일정 구간 이상에서 힘과 US에 대한 bondability 민감도가 약해지며, 접촉 면적과 shear 하중의 변화율은 동일하지 않았다. Fig. 2의 관계와 partial slip 해석: https://doi.org/10.1016/j.scriptamat.2005.07.042 (발행사 공개 미리보기, 전문 not found).

[실험] Hui Xu, Changqing Liu, Vadim V. Silberschmidt, Zhong Chen, Jun Wei (2010), Journal of Materials Processing Technology 210(8), 1035–1042, 초기 접합 footprint를 관찰한 결과 주위에서 접합이 시작해 US에 따라 안쪽으로 확대되고, 수직력 증가 시 바깥쪽 접합 영역과 중앙 미접합 영역이 함께 커지는 결과를 보고했다. 출처: https://doi.org/10.1016/j.jmatprotec.2010.02.012 (공개 초록).

[조건부/논쟁] Zulkifli, Abdullah, Othman, Jalar (2012), Gold Bulletin 45, 115–125, 특히 IMC coverage analysis 절, Figs. 8–9는 접합 footprint가 시험 중 훼손될 수 있고 coverage/강도의 단순 관계가 성립하지 않는 연구들을 비교한다. 저자가 인용한 Rosle 등 연구에서 IFM으로 잰 IMC coverage가 강도를 설명하지 못했다. Rosle 원논문의 표·상관계수·유의확률을 독립 확인한 것은 **not found**. 공개 리뷰 https://doi.org/10.1007/s13404-012-0060-y. 반대 입장도 있다. Wulff & Breach (2006), Gold Bulletin 39, 175–184는 IMC coverage를 기계 시험을 보완하는 중요한 지표로 본다: https://doi.org/10.1007/BF03215551. 두 입장은 충분한 접촉의 필요성과 면적만으로 강도를 예측하는 충분조건을 구분하면 양립 가능하다.

[도출] 명목 접촉 면적 S, 접합 면적 B, IMC 면적 M은 모두 m²이나 동일 관측량은 아니다. 다음 비율을 구분해야 한다.

$$
\gamma=B/S,\quad c_{\rm IMC}=M/S,\quad \tau_{\rm nominal}=F_{\rm shear}/S.
$$

gamma 및 c_IMC는 무차원, tau_nominal은 Pa, F_shear는 N. 실제 접합 응력이 균일하다는 추가 가정 없이는 F_shear=τB를 항등식으로 사용할 수 없다. 원형 근사 면적을 쓸 경우 BDC(공구 자국의 지름)와 BDI(계면 지름)를 분리한다. 분모가 다른 응력 자료의 자동 합산 금지. 예: Rezvani 논문은 BDC 면적을 사용했다(§2.1) https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf.

## 3. (b, c) 반례를 통과하기 위한 최소 수학 모델과 계수의 식별 조건

### 3.1 기존 식에서 무엇이 식별되지 않는가

[제안/도출] 선행 보고서의 마찰 기반 형성식과 근거는 다음 공개 후속 모델에 연결된다: van Gogh 등 (2020), IMAPS, An Oxide Wear Model of Ultrasonic Bonding, https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf. 새 보고서에서는 식을 일반적인 관측 가능성 문제로 단순화하여 반례를 만든다.

$$
\dot B=\beta P_u,\qquad P_u=4f\mu F_N A_{\rm rel}(1-B/S).
$$

B,S[m²], β[m²/J], P_u[W], μ[1], F_N[N], A_rel[m], f[Hz]. 이 표현은 S 일정, 완전 슬라이딩에 가까운 주기 평균, 유효 마찰계수 일정이라는 제한적 단순화이다.

A_rel, F_N, f, S가 일정하고 B(0)=0일 때:

$$
B(t)=S(1-e^{-kt}),\quad k=4f\mu F_N A_{\rm rel}\beta/S.
$$

k[s⁻¹]. 계면 파단만 발생하며 유효 파단 응력 τ[Pa]가 일정하다고 더 가정하면:

$$
F_{\rm shear}(t)=\tau S(1-e^{-kt}).
$$

짧은 구간 kt≪1에서는 F_shear≈4τβμfF_N A_rel t. 즉 최종 힘만으로는 τ·β·μ의 곱을 관측하는 것이고, 긴 구간을 포함해도 β와 μ는 곱으로 결합된다. 예를 들어 β'=aβ, μ'=μ/a (a>0)로 바꾸면 위 단순 모델의 예측이 동일하다. 독립 μ 측정 또는 B(t), F_T(t)의 보조 자료 없이 피팅 성공을 독립 물성 식별이라 부르면 안 된다. 완전한 접선 컴플라이언스 항을 복구하면 대칭성이 일부 깨질 수 있으나, 별도의 민감도 및 식별성 검증이 필요하다. 이 단락은 수학적 도출이지 위 논문이 직접 보고한 계수 범위가 아니다.

[도출] S가 변화할 때에는

$$
\dot\gamma={\dot B-\gamma\dot S\over S},\qquad S>0.
$$

\gamma를 형성 속도만으로 증가시키는 방식은 접촉 면적 증가에 의한 희석을 놓친다. S=0에서 gamma는 미정의이다. 실제 B는 증가해도 gamma가 감소할 수 있다. Xu의 중앙 미접합 영역 증가 관측은 해당 구분을 검증할 좋은 후보이며, 모델을 직접 검증했다는 뜻은 아니다: https://doi.org/10.1016/j.jmatprotec.2010.02.012.

### 3.2 손상은 에너지 총합만의 함수라고 가정하지 않는다

[제안] 최소 후보는 상태 (S,B,h_r,d_w,D_p,D_w)이다. h_r은 남아 있는 패드 금속 최소/정의된 위치의 두께[m], d_w는 목의 유효 단면을 나타내는 기하[m], D_p,D_w는 무차원 손상 지표이다. 가능하면 관측 가능한 산화막 상태 또는 전달함수 상태를 추가하되 자료 없이 잠재상태를 늘리지 않는다.

구간 j(impact, scrub, bonding, release)를 입력에 포함하고, 다음 식을 반증 대상의 하나로 등록한다.

$$
P_{\rm slip}(t)={1\over T_c}\int_t^{t+T_c} F_{\rm fr}(\xi)v_{\rm rel}(\xi)d\xi,\quad T_c=1/f.
$$

마찰 저항의 크기와 상대 미끄럼 속력으로 정의한 소산 일률을 뜻한다. signed force를 사용할 경우 운동 반대방향에 따른 부호를 명시하여 양의 소산량으로 계산한다. F_fr[N], v_rel[m/s], T_c[s], P_slip[W]. 주기 평균은 지령 envelope 변화가 주기보다 충분히 느린 구간에만 사용한다. stick-slip 또는 접촉 이탈에서 완전 슬립 식을 그대로 사용하면 안 된다.

$$
\begin{aligned}
B_{n+1}&=\min(S_{n+1},\max(0,B_n+\Delta t[\beta_j P_{{\rm slip},n}-r_{{\rm debond},n}]))\\
h_{r,n+1}&=\max(0,h_{r,n}-\Delta t\,r_{h,j,n})\\
D_{p,n+1}&=1-(1-D_{p,n})\exp(-\lambda_{p,j,n}\Delta t)\\
D_{w,n+1}&=1-(1-D_{w,n})\exp(-\lambda_{w,j,n}\Delta t).
\end{aligned}
$$

Δt[s], r_debond[m²/s], r_h[m/s], λ_p,λ_w[s⁻¹]. 모든 소산/열/변형 경로는 정의된 부위에만 적용한다. 이 식은 비음수와 상한을 유지하기 위한 구현 제안이고, 계수의 독립 문헌 검증을 받았다는 뜻이 아니다. 상한 잘림이 발생하는 스텝은 수치 오류 또는 contact geometry 재정의인지 기록한다. 공정 중 재접합/손상 회복이 중요한 경우 h_r,D의 비가역성 가정부터 반증 대상으로 삼는다.

한 가능한 제한적 손상률은

$$
\lambda_{p,j}=k_{p,j}\left[{p_{\rm loc}\over p_c}-1\right]_+^{m_p}
+k_{s,j}\left[{P_{\rm slip}\over S q_c}-1\right]_+^{m_s},
$$

p_loc,p_c[Pa], q_c[W/m²], k_p,k_s[s⁻¹], m_p,m_s[1], [x]_+=max(0,x). 명목 p=F_N/S는 평균압력일 뿐, p_loc은 압착 기하 및 적층의 국소 응력이다. 이 제안의 문제는 초기 연화에 의해 p_loc이 바뀌거나 기존 접합의 pinning에 의해 P_slip이 바뀔 때에만 C01 반례를 표현할 수 있다는 점이다. 두 값을 일정 전달함수로 계산하면 반례를 놓칠 수 있다. S=0이면 접촉 전 분기로 보내고 식을 사용하지 않는다. r_h, p_c, q_c, m의 대상 시편별 독립 측정 범위: **not found**.

근거 및 제한: 충격/초음파 시점의 실험 https://doi.org/10.1016/j.microrel.2013.03.003 ; 적층 균열 반례 https://hdl.handle.net/11311/868362 ; 분할 레시피 https://seipi.org.ph/wp-content/uploads/2025/05/Bond-Pad-Crack-Elimination-on-Power-Semiconductor-Devices-With-Sensitive-Bond-Pad-Structure.pdf.

### 3.3 강도 관측과 파단 위치를 경쟁시키되, 시험이 만들어 내는 손상까지 구별

[제안] 시험 방식 j∈{pull,shear}, 파단 후보 i∈{interface,neck,heel,stitch,pad,dielectric,Si}에 대해 잠재 파단 하중 L_i^(j) [N]을 두고

$$
Y_j=\min_i L_i^{(j)},\qquad M_j=\arg\min_i L_i^{(j)}.
$$

이는 선행 보고서의 경쟁 파단 구조를 보존한다. 반증 관점에서 중요한 것은 L_i가 동일 제품 상태뿐 아니라 시험 기하·속도·지지에도 의존한다는 것이다. 예컨대 단순 pull 양팔 장력 균형에서 루프 각도 θ_1, θ_2 [rad]를 기판 평면 기준으로 정의하고 수평 힘 평형을 가정하면

$$
F=T_1\sin\theta_1+T_2\sin\theta_2,\quad
T_1\cos\theta_1=T_2\cos\theta_2.
$$

F, T_i[N]. 대칭이면 F=2T sinθ. 동일한 T에서 loop 높이가 달라 각도가 바뀌면 F가 달라진다. 실제 비대칭/두 높이/훅 위치의 식은 Mazzei 등 2014 Eqs. (1)–(2), Fig. 1 참조: https://hdl.handle.net/11311/868362. 직선 양팔 및 준정적 가정이 깨지면 이 단순 기하식을 사용하지 않는다.

[도출] pull에서 와이어가 F에서 먼저 끊어졌다면 관측된 것은 최약 경로 L_wire이지 계면 L_interface 자체가 아니다. 결정론적 min 모델 아래 L_interface≥F는 하중 환산 및 해당 시험 기하가 같을 때만 성립한다. 따라서 계면 잠재 강도 추정의 관점에서는 검열된 하한 정보이다. 계면 강도를 정확히 F로 회귀하면 강한 계면이 모두 와이어 상한에 몰린다. 확률형 구현은 모드별 잠재 하중 분포/공통 변동을 보관한다. 독립 위험 가정이 성립할 때만 생존함수 곱을 쓸 수 있으며, pad thinning이 여러 파단 경로에 동시에 영향을 준다면 상관된 경쟁 파단이 필요하다.

[조건부] Mazzei 등의 연구에서는 검사 이전에 명백한 균열이 관측되지 않는 시편도 시험 중 균열이 전파될 수 있었다. 따라서 파단 후 cratering을 모두 본딩 전에 이미 존재했던 균열로 라벨링하지 않는다. https://hdl.handle.net/11311/868362. 검사 전 실제 결함 여부와 검사 하중에 따른 파괴 개시는 분리한다.

### 3.4 계수·운영 범위: 수치가 있는 것과 독립 재료 계수는 다르다

| 양/범위 | 실험·조건과 위치 | 채택 가능 여부 및 원문 |
|---|---|---|
| 장비 지령 1%당 horn 중심 peak-to-peak 26.6 nm | Rezvani 등 2013 §2 | 장비 교정 한 점. 계면 상대진폭 범위 not found. https://doi.org/10.1016/j.microrel.2013.03.003 |
| 초기 US 0–50%, 충격력 700–1000 mN, 정상 힘 400 mN, 25 ms | 동일 Cu/Al 프로파일 Table 2 | 측정/설정한 레시피 범위. 모든 조합의 허용 창 아님. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf |
| 정상 US에서 UED onset 60–67%, 최대 nominal shear 130–143 MPa | 동일 프로파일 Table 3 | 지령상의 관측 전이 및 결과. 범용 손상 임계값 아님. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf |
| Cu/Al/oxide/Si의 E=130/73/75/188 GPa, ν=0.36/0.334/0.2/0.3 | Mazzei 등 2014 Table 4, FEM 재료 입력 | 계산에 사용한 값이지 동일 시편에서 독립 측정한 파괴 인성 또는 강도 계수 아님. https://hdl.handle.net/11311/868362 |
| 동일 nominal 160 °C 히터에 실제 패드 약 138 °C | Qin 등 2011 실험 설정 | 측정 위치 오류의 사례. 보편적인 22 K 오프셋으로 사용 금지. https://doi.org/10.1016/j.microrel.2010.04.001 |
| μ, β, τ를 독립 측정한 동일 시편군의 범위 | searched | **not found**; 역문제로 피팅한 값과 구별 |
| 패드 적층·접합 위치·온도별 파괴 인성 K_IC/K_IIC, 계면 파괴 에너지 및 임계 국소 응력 | searched | **not found**; bulk E로 대체 금지 |
| pad-thinning rate, heel damage rate, 고초음파 debond rate의 독립 측정 범위 및 공분산 | searched | **not found** |
| 동일 모델과 레시피로 다른 장비/공구/lot에서 blind 반복한 파라미터 재현성 | searched | **not found** |

여기에서 '운영 범위'는 공정창의 모든 조합이 검증된 영역이라는 뜻이 아니다. 예를 들어 위 초기 US 범위에서 충격력은 각 지령별로 따로 선택되었다. 범위의 직교곱을 만들어 무조건 보간해도 된다는 결론은 불허한다.

[제안] 운영 영역은 프로파일이 일치하고 실측 지점 주변의 보간 근거가 있으며 입력·모드의 범위를 검증한 셀들의 합집합으로 저장한다. 교정이 없는 tool, 패드 적층, 시험 geometry 또는 입력 순서 변경은 OOD(적용영역 밖) 또는 extrapolated로 표시한다. 검증되지 않은 모든 방향을 단일 거리 임계치로 감추지 않는다.

## 4. (d) 공개 자료 — 시험 간 결론이 다르고, 불확도와 원시값은 부족하다

### 4.1 Mazzei 등의 파단 위치와 하중: 공정 성공처럼 보이는 shear의 함정

S. Mazzei, M. Madia, S. Beretta, A. Mancaleoni, S. Aparo (2014), Microelectronics Reliability, Analysis of Cu-wire pull and shear test failure modes under ageing cycles and finite element modelling of Si-crack propagation. 공개 저자 원문 https://re.public.polimi.it/bitstream/11311/868362/4/Analysis%20of%20Cu-wire%20pull%20and%20shear%20test%20failure_11311-868362_Beretta.pdf ; 서지 https://hdl.handle.net/11311/868362.

[실험] 2.0 mil 및 2.5 mil Cu 스마트파워 소자 집단. 각각 50.8/63.5 µm. 두 번째 집단은 단위 면적당 힘·US 지표가 약 40% 더 높았으며, 저자는 첨단 low-k CMOS에 직접 적용하지 말라고 범위를 제한했다. 240 °C 공정, 패드 3.1 µm AlSiCu. 비교에서 와이어 지름과 레시피가 모두 달라진다. 절대 force 및 US 파형, dwell: **not found**. 따라서 이 자료는 보편적인 접합 성장계수 피팅용이 아니라 시험 모드와 노화 모듈의 반증 데이터이다.

원문 Table 3과 Fig. 3, 4의 의미를 보존하여 등록한다. 아래 수치는 Fig. 3의 공개 그래프 표시값을 전사한 것이며 시편별 원시 표가 아니다. 파단 번호는 저자 내부 번호로, 표준 코드로 바꾸지 않는다.

| 상태 | pull 비허용 파단 합계 % | shear 비허용 파단 합계 % |
|---|---:|---:|
| UN-M (미봉지) | 30 | 17.7 |
| MOLDED | 30.8 | 37.5 |
| TC | 36.7 | 18.7 |
| HTS+TC | 84.7 | 27.5 |

각 열의 분모는 해당 조건에서 실제 시험되어 파단 분류된 표본 수이다. 저자는 Fig. 4 caption에 stress situation당 60 wires를 언급하나, Fig. 3의 각 그래프 분모와 유효 제외 수를 개별 원자료로 검증할 수는 없다. 이 비율을 60개의 정확한 정수 count로 역산하지 않는다. Fig. 4의 예시 하중은 그래프 근사 판독값:

| 시험 및 파단 위치 | UN-M 평균 gf(근사) | HTS+TC 평균 gf(근사) |
|---|---:|---:|
| pull: wire break FM 2–3 | 75 | 58 |
| pull: pad lift FM 9 | 48 | 34 |
| shear: pad shear FM 1 | 215 | 188 |
| shear: pad lift FM 9 | 215 | 169 |

출처: 같은 원문 Fig. 3a,b / Fig. 4a,b. g의 표기는 힘을 의미하는 문맥에서 gf로 해석했다. 1 gf=9.80665 mN. 따라서 UN-M shear에서 서로 다른 파단 위치의 약 215 gf≈2.108 N이라는 평균 하중이 겹친다. 강도값만으로 파단 위치를 결정할 수 없다는 구체적인 반례이다. gf 변환 근거: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9.

[실험] 장비 DAGE BT 4000, pull 속도 100 µm/s, shear 속도는 100에서 10 µm/s로 낮췄을 때 destructive와 중단 시험의 load curve 비교가 개선됐다(원문 Fig. 2). 이는 파괴 관측 자체에 시험 설정이 관여함을 보여준다. 저자의 Fig. 4에는 각 파단 모드별 표준편차가 있으나, 측정 시스템 교정 불확도, 실제 load cell cartridge별 calibration, 개별 원시 하중 및 반복 시험의 불확도 성분: **not found**. 표준편차를 기기 정확도로 해석하지 않는다.

[조건부] 이 연구에서는 pull이 누적 손상 검출에 더 유용했지만 모든 미세 볼 접합에 대해 pull이 shear보다 우월하다는 명제는 아니다. 순수 계면 접착력을 정량화하는 목적과 패드 손상 스크리닝 목적을 구별해야 한다.

### 4.2 다른 공개 실험의 데이터 위치와 빠진 정보

| 자료 | 계측치 및 위치 | 파단·불확도/재현 제한 |
|---|---|---|
| Rezvani 등 2013 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf | Tables 2–4, Figs. 3, 5–10; shear 높이 4 µm, US 반대방향; 각 계측 10개 볼 평균; BDC 기준 응력 | 개별 pull–shear raw pair 및 시편별 mode 코드, 교정 불확도 not found |
| Mazzei 등 2014 https://hdl.handle.net/11311/868362 | Tables 1,3; Figs. 2–6의 시험 하중곡선, 파단 비율, 평균 및 산포, 현미경 이미지 | individual raw force, 정확한 recipe 및 uncertainty not found; 노화 집단 비교 |
| Manalo 등 ASEMEP https://seipi.org.ph/wp-content/uploads/2025/05/Bond-Pad-Crack-Elimination-on-Power-Semiconductor-Devices-With-Sensitive-Bond-Pad-Structure.pdf | Table I 상대 레시피; Fig. 7 파단 형식; Figs. 8–12 적층 손상; Tables II–III 전기검사/신뢰성 | shear는 ball lift, pull은 neck/wire 파단으로 보고; 개별 peak 힘, 힘 측정 불확도 및 절대 입력 not found |
| Qi 등 2006 https://doi.org/10.1016/j.scriptamat.2005.07.042 | Fig. 2 면적과 shear 하중 추세; Zulkifli 리뷰의 Fig. 9 재수록 https://doi.org/10.1007/s13404-012-0060-y | 원논문 개별 raw와 uncertainty not found; 공개 미리보기와 리뷰로 구분 |
| Manoharan 등 2018 https://web.calce.umd.edu/articles/abstracts/2018/18_Mechanism_of_wire.html | 노화 후 shear 추세 및 파단 이미지 실험을 보고(저자 기관 초록) | 원문 표/그림 번호, 개별 값, 불확도 not found; 숫자 추정 금지 |

공개 논문의 측정과 그림을 데이터베이스에 옮길 때 record_type=raw_individual, aggregated_table, plotted_approx, qualitative를 구분한다. 서로 다른 파괴시험은 같은 접점을 동시에 측정할 수 없으므로 동일 접점 ID를 부여하지 않는다. 동일 recipe/lot의 별도 시편을 연결할 수는 있다. 시험에 실패해 측정값이 없는 NSOP를 강도 평균에서 자동 제외해서도 안 된다.

[관행/규격] IEC 60749-22-1:2025 pull 및 -22-2:2025 shear는 별도 시험 절차를 다룬다. 공식 적용 범위 https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623. 기존 보고서의 규격 목록은 재작성하지 않는다. 미세 볼 규격에서 정한 합격 하중을 굵은 웨지 시험과 섞거나, 모델 예측오차의 허용 한계로 그대로 복사하지 않는다.

### 4.3 노화가 as-bonded 강도와 반대 방향으로 움직인다 — C05

[실험] Subramani Manoharan, Chandradip Patel, Stevan Hunter, Patrick McCluskey (2018), Microelectronics Reliability 88–90, 738–744. 다수 레시피에서 shear 하중이 노화 168 h까지 증가한 후 떨어졌다고 보고했다. 저자들은 Al 두께 및 IMC 면적의 영향도 분석했다. 출처: https://doi.org/10.1016/j.microrel.2018.06.061 ; https://web.calce.umd.edu/articles/abstracts/2018/18_Mechanism_of_wire.html. 공개 기관 초록만 확인했으므로 온도 및 레시피별 상세 곡선과 불확도는 not found.

[실험/생산 사례, 초록 한정] R.T.H. Rongen, A. van IJzerloo, C. Cotofana, K.M. Lan (2011), Microelectronics Reliability 51, 1865–1868, 50 µm Cu/HSOP 소자에서 가속 열노화 뒤 pull을 이용해 cratering 관련 에너지 상한을 정하고 낮은 본딩 에너지로 바꾸었다. 이후 생산에서 in-process cratering이 관측되지 않았다고 보고했다. https://doi.org/10.1016/j.microrel.2011.07.041. 표본수와 변경 전후 정확한 발생률, 전체 실험 표/그림 not found.

[제안] as-bonded 합격과 제품 수명 보장을 구별한다. 초기 접합 상태에서 molding 및 electrical test로 넘어갈 때 상태를 단순 strength 한 값으로 축약하면 잠재 균열과 IMC 노화 정보를 소실한다. 노화 모델이 없는 경우 해당 신뢰성 관측은 unknown이지 자동 pass가 아니다.

### 4.4 강도 시험의 무효·검열 표본, 계측 불확도

[제안] 시험별 N_attempt(전체 접합 시도), N_test(정의된 시험에 배정된 시편), N_valid(기술적 유효 하중 측정), N_m(파단 모드 m)의 분모를 분리한다.

$$
p_{\rm NSOP}=N_{\rm NSOP}/N_{\rm attempt},\quad
p_m=N_m/N_{\rm test},\quad
\bar F_{\rm valid}={1\over N_{\rm valid}}\sum_{i\in valid}F_i.
$$

확률/비율 무차원(표시는 %), F_i와 평균은 N. NSOP와 준비 과정에서 파손된 시편, 시험기 용량 초과, 미관측 파단 위치, 시험 무효를 별도 상태로 저장한다. N_test=0이면 p_m은 미정의. 정량 하중을 0으로 대체하는 것은 그 관측량 정의가 사전에 승인된 경우에만 허용한다. 강도 조건부 평균과 무조건적 수율을 같은 지표로 합산하지 않는다. 근거: NSOP 관측 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf ; mode별 실험 https://hdl.handle.net/11311/868362.

[도출] 원형 BDC 면적의 응력은 \tau=4F/(\pi d^2), 독립 작은 불확도라는 가정 아래

$$
\left({u_\tau\over \tau}\right)^2\simeq
\left({u_F\over F}\right)^2+4\left({u_d\over d}\right)^2.
$$

F[N], d[m], τ[Pa], u_τ[Pa], u_F[N], u_d[m]. d의 상대 오차가 면적 응력에 두 배의 1차 민감도로 들어간다. 상관이 있으면 원래의 Jacobian–covariance 전파를 사용한다. 서로 다른 파단 경로는 같은 응력식으로 환산할 이유가 없다. 표준불확도 전파 근거: NIST TN1297 §5 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty.

[제안] 실제 uncertainty budget은 load cell 교정/영점/반복성/속도·높이 재현성/이미지 분해능/파단 모드 분류자 간 차이를 포함한다. 장비 제품 사양을 특정 연구의 uncertainty로 대입하지 않는다. 본 보고서에서 동일 시편의 pull/shear를 여러 기관에서 같은 레시피로 반복한 공개 round-robin 및 완전한 계측 uncertainty dataset: **not found**.

## 5. (e) 사전등록 반증 계약 — 이미 논문을 본 뒤의 재현을 held-out이라고 부르지 않는다

### 5.1 구별해야 하는 세 가지 검증

1. 문헌 재현 R: 위 문헌의 결과는 이미 열람했으므로 이를 맞추는 것은 구조 확인 또는 회귀 테스트이다. 파라미터 선택에 반례가 사용된 이상 독립 검증이 아니다.
2. 공개 데이터 홀드아웃 H-public: 별도 팀이 원문 결과를 봉인한 채, 미사용 프로파일 또는 구간의 입력 이력을 제공하고 예측을 먼저 저장하는 설계가 가능하다. 이번 검색으로 완전한 입력 및 원시 출력을 가진 독립 공개 사례 **not found**.
3. 신규 시편 H-new: 다음의 반증 실험을 수행하고 새로 측정한다. 현재는 프로토콜 제안이며 수행하지 않았다.

### 5.2 문헌을 통한 구조 반증 기준 R-115

| 시험 | 알려진 조건과 관측값 | 탈락해야 하는 모형 |
|---|---|---|
| R-A | Rezvani Table 2–4. pre-US 0/37.5/50%, 대응 impact 1000/800/700 mN, normal 400 mN, dwell 25 ms, 정상 US 63/55/57%, 120 MPa 목표점; splash 25.4/17.8/26.7 µm | 같은 목표 strength에서 splash가 단조 증가 또는 단조 감소하도록 강제하는 모형 |
| R-B | Mazzei Fig. 3–4. UN-M 및 HTS+TC에서 pull과 shear의 mode 비율/하중 차이 | pull과 shear mode/strength를 단일 정비례 값으로 고정하는 모형 |
| R-C | Manalo Tables I–II. classic/segmented의 상대 설정·final-test 단락 비율 | 최대 설정만으로 모든 손상을 순위화하는 모형 |

R-A 출처 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf ; R-B 출처 https://hdl.handle.net/11311/868362 ; R-C 출처 https://seipi.org.ph/wp-content/uploads/2025/05/Bond-Pad-Crack-Elimination-on-Power-Semiconductor-Devices-With-Sensitive-Bond-Pad-Structure.pdf. 위 실험의 수치 예측을 실제로 수행하지 않았고, 불완전한 이력으로 다른 장비의 물리 계수를 검증하지 않는다.

### 5.3 신규 held-out H-115: 입력 순서의 반증

[제안] 25.4 µm Cu/2 µm Al 계열을 우선 프로파일로 가정한다(참조 시편: Rezvani 2013, https://doi.org/10.1016/j.microrel.2013.03.003). 실제 설비에서는 검증된 비파괴 안전 범위를 담당자가 승인한 후 실행한다. 아래 수치는 실험 설계용 제안이며 문헌에서 측정한 안전 조건이나 이미 얻은 결과가 아니다.

먼저 교정 배치 C에서 무초음파 압착 및 단순 일정 envelope 조건, pull/shear 모드와 pad 두께 계측을 통해 전달함수, S(t), B(t), 손상 관측의 식별을 진행한다. 이후 H-115는 별도 lot·날짜를 봉인한다. H-115의 두 레시피는 충격 동일, 정상 구간에서 진폭의 적용 순서만 다르게 한 시험이다. 충격에 초음파를 더한 반례 C01을 포함하기 위해 별도의 H-115-impact 집단도 둘 수 있지만, 아래 H-115 순서 반증과 혼동하지 않는다.

| 시간 범위(접촉 이벤트 기준) | 실제 수직력 목표 | A군 US 지령/진폭 목표 | B군 US 지령/진폭 목표 |
|---|---|---|---|
| 0–2 ms | 0.8 N 목표, 실측 충격 기록 | 0 | 0 |
| 2–14.5 ms | 0.4 N | L | H |
| 14.5–27 ms | 0.4 N | H | L |
| 27–29 ms | 해제 이력 고정 | 0 | 0 |

L, H는 사전에 독립 교정한 물리 진폭[m]이다. 예시 지령 50%, 60%를 장비에 그대로 쓰지 않는다. 승인된 안전창 안의 두 실측 진폭을 선정하고 수치·주파수·지령 변환·허용 편차를 결과 확인 전에 고정한다. 설비가 설정을 정확히 실현하지 못할 수 있으므로 실제 센서 이력을 원시 데이터로 별도 고정하고, 예측 입력으로 허용할 기록만 측정 담당자가 먼저 공개한다. 실제 A_rel[m], 주파수 Hz, force N, pad T[K], pad lot/공구 ID, 표면 이력, 접촉 기하를 함께 기록한다. 파형 기록이 없으면 holdout 검증을 중단한다.

단순 dose 모델에서 일정 F_N, f, μ, S 및 같은 L/H 시간이라면 적분량이 같아 같은 결과를 예측할 수 있다. 그러나 실제 전달과 면적이 상태에 의존하면 P_slip 적분부터 다를 수 있다. 따라서 단순 지령 적분 동일성과 실제 소산 에너지 동일성은 구분하고 둘 다 보고한다. 같은 소산량에서 차이가 있는지 검증하려면 독립 계측된 실제 에너지의 차이가 사전등록 허용 내에 있는 하위 실험을 설계해야 한다. 두 군을 동일 에너지라고 단정하지 않는다.

비교 후보를 세 개 동결한다.

- M0: 단일 dose/단조 strength (의도적으로 약한 귀무모형).
- M1: 선행 마찰 성장 + 단순 누적 손상 + 경쟁 파단.
- M2: 구간별 전달·기하·접합면·잔여 패드 두께와 모드별 시험 관측을 갖는 §3의 후보.

M2가 더 복잡하므로 훈련 적합도 상승만으로 채택하지 않는다. 모든 후보의 교정 데이터, 파라미터 출처와 버전을 동일 시점에 동결하고, 예측력을 동일 H-new에서 비교한다. 순서 의존성이 검출되지 않으면 작은 모델을 유지할 수 있다. 검출되지 않았다는 것은 동등성 계약이 통과하기 전에는 동등하다는 뜻이 아니다.

### 5.4 예측 관측량과 에러 정의

| 측정 관측량 | 예측 및 오차 | 검증 분모 |
|---|---|---|
| pull peak | e_p=\hat F_p−F_p [mN], bias 및 RMSE [mN] | 독립 pull 유효 표본, 시도수도 보고 |
| shear peak | e_s=\hat F_s−F_s [mN] | 독립 shear 유효 표본 |
| 잔여 패드 두께 | e_h=\hat h_r−h_r [µm] | 사전 지정한 단면 위치 및 시편 |
| splash 직경 차 | e_d [µm] | 정의된 광학 측정 위치 |
| NSOP | 확률 차이 [percentage point] | 전체 접합 시도 |
| pad/Si/절연 파괴 | 모드별 예측 확률 및 FN rate | 시험에 배정된 표본, 실제 해당 모드 표본 |
| 레시피 A/B 차이 | Δ=mean(B)−mean(A); 예측 차이−관측 차이 [mN/µm/pp] | 독립 lot/블록, 동일 접점 반복값으로 처리하지 않음 |

여기서 힘 RMSE=\sqrt{(1/n)\sum_i e_i^2}, bias=(1/n)\sum_i e_i, n은 해당 관측량의 유효 비교 쌍 수이다. 파괴형 시험의 개별 실측 전부터 잠재 랜덤 파단을 정확히 예측할 수 있다고 가정하지 않는다. 개별 예측이 아닌 분포 예측이라면 사전등록한 집단별 평균/분위수와 예측구간 coverage로 비교한다. 실제 모드가 확인된 표본의 FN rate=FN/(TP+FN), 분모가 0이면 not assessable. 강도와 mode accuracy를 따로 계산한다.

### 5.5 결과를 보기 전 허용오차를 결정하는 방법

[관행/근거] JCGM 106:2012, Evaluation of measurement data – The role of measurement uncertainty in conformity assessment, §8–9는 허용 한계와 측정 판정 한계를 구분하고 guard band를 다룬다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012. NIST TN1297의 불확도 결합 근거는 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty. 이 표준들이 특정 모델의 RMSE 허용치를 정해 준다는 뜻은 아니다.

[제안] 제품에서 구별해야 하는 최소 유의한 하중 차이 Δ_dec [mN]를 품질/공정 담당자가 먼저 정하고, 모델 오차 예산 δ_F를 그 차이를 뒤집지 않을 수준으로 설정한다. 단순 양쪽 점예측의 최대 절대 오차가 δ_F라면 두 후보의 차이에서 최대 2δ_F 오차가 생긴다. 따라서 2δ_F<Δ_dec는 한 가지 충분조건이다(측정오차를 고려하기 전). 예를 들어 승인된 최소차가 40 mN이라면 모델 예산을 15 mN로 정하고 나머지 여유를 다른 오차에 배정할 수 있다. 이 숫자는 예시이고 실제 제품 사양이 아니다.

독립성 가정 아래 차이의 표준불확도:

$$
u_e^2=u_{\rm measurement}^2+u_{\rm numerical}^2+u_{\rm input}^2
$$

각 항은 같은 관측량 단위. 상관이 있으면 공분산 포함. U_e=k u_e는 설정한 coverage factor k에 따른 확대불확도. 모집단 성능을 판단할 경우 반복/lot 효과와 표본오차를 별도 계산하며 같은 성분을 중복 합산하지 않는다. 한 관측값의 보수적 guard band 판정 예는

$$
|e|+U_e\le\delta_F.
$$

통계적 RMSE/평균 차이에 적용할 때는 그 통계량의 불확도 또는 CI를 사용한다. 결과를 보고 δ_F, 표본제외 규칙, k, 레시피, 목표 관측량을 바꾸지 않는다. 불확도가 δ_F보다 크면 결과는 inconclusive이다. pass를 주기 위해 공정 허용오차를 사후 확대하지 않는다.

[도출] rare failure의 0건 관측을 무위험으로 보지 않는다. 독립 Bernoulli 표본 n에서 0건의 확률은 (1−p)^n. 단측 1−α 상한은

$$
p_U=1-\alpha^{1/n}.
$$

예로 95% 단측 상한에서 p_U≤0.01을 목표로 하면 n≥ln(0.05)/ln(0.99), 즉 299개의 독립 표본(0건 관측 가정)이 필요하다. 이는 수학적 예시로 제품 샘플링 규격이 아니다. 동일 die나 lot 안의 접점 상관이 있으면 접점 수를 그대로 독립 n으로 쓰지 않는다. 저자 생산 사례의 0%를 무위험으로 해석하지 말아야 하는 이유이다. 실제 제품의 허용 결함률, lot 간 분산, 요구 검사 능력 및 모델 허용오차: **not found**. 따라서 H-new는 현재 등록 계획 상태이며 합격하지 않았다.

### 5.6 실패 시 의사결정

- M0의 오차가 허용 내에 있고 손상 및 mode를 구별할 필요가 없는 검증된 좁은 영역: 단순 모델 유지. 단, 공정 최적화의 외삽 금지.
- M1이 힘을 맞추지만 H-115의 순서 반전 또는 mode/패드 손상을 놓침: 강도 모듈은 제한적으로 보관하고 위험 제약에는 사용하지 않음.
- M2가 교정 계수를 여러 조합으로 바꿔도 같은 출력: 구조 식별 실패. 보조 실측을 추가하거나 상태/계수를 줄임.
- M2가 독립 배치의 오차와 위해 모드 계약을 통과: 해당 프로파일의 관측량별로만 승격. 미검증 노화/적층/장비는 미승격.
- 어느 모델도 통과하지 못하거나 결측·불확도가 과다: out-of-domain/unknown/inconclusive. 물리적 결과를 추정값으로 표시할 수 있으나 합격 보증에는 사용하지 않음.

## 6. 이 시각에서 추가하는 데이터 계약 및 회귀 테스트

[제안] TAKT의 wire-bond adapter에 다음 항목을 추가한다. 이 값은 구현 제안이지 외부 표준의 필수 스키마가 아니다.

    process_state:
      attempt_id
      bond_type
      waveform_segments
      calibrated_force_and_amplitude_history
      nominal_contact_area
      bonded_area
      remaining_pad_thickness
      pad_damage_pre_test
      neck_heel_geometry
      profile_scope_and_tool_id
      uncertainty_and_parameter_provenance
    virtual_test:
      test_type
      load_geometry_and_speed
      predicted_force_distribution
      predicted_failure_mode_distribution
      preexisting_vs_test_induced_damage
      invalid_or_censored_reason
    verification:
      raw_or_aggregate_or_plot
      source_url_and_figure_or_table
      frozen_model_id
      frozen_tolerance_id
      validation_lot
      in_domain
      verdict

공통 엔진은 물리 시간 s 및 Δt의 수치 수렴, 상태 복원, 단위/좌표/재료 ID, 데이터 출처를 관리하고 공정 adapter는 접점별 물리와 파단 모드의 정의를 가진다. 본딩의 ms 단위 segment를 공장 이벤트 시계의 한 평균 tick으로 없애지 않는다. substep을 반으로 줄여 결과의 변화가 사전 허용 수치오차보다 작을 때까지 확인한다. 주기 평균 모델이면 모든 초음파 주기를 직접 계산할 필요는 없지만 적용 가정을 검증해야 한다.

반례 회귀 테스트:

| ID | 검증할 실패 | 예상 판정 |
|---|---|---|
| T1 | 같은 지령, 다른 capillary 교정 | 같은 물리 진폭으로 자동 변환되지 않음 |
| T2 | 같은 B, S가 증가 | gamma는 감소 가능 |
| T3 | 같은 peak US, 서로 다른 segment | 경로가 다른 입력으로 기록됨 |
| T4 | 같은 최대 하중, 서로 다른 파단 위치 | 파단 위치를 단일 힘 함수로 강제하지 않음 |
| T5 | 미접합 또는 계측 불능 | 분모와 censor 상태 보존 |
| T6 | 동일 strength, latent pad crack | downstream electrical failure가 별도 상태로 남음 |
| T7 | zero observed defects | p=0으로 확정하지 않음 |
| T8 | 공구 또는 pad stack 변경 | 독립 교정/검증 필요 표시 |
| T9 | 알려진 논문 그래프와 적합 | held-out pass로 등록되지 않음 |
| T10 | 시간 단계 절반 및 저장 복원 | 동일 입력의 상태 이력과 수렴을 검사 |

시험 근거: Goh/Zhong https://doi.org/10.1016/j.mee.2006.04.003 ; Xu https://doi.org/10.1016/j.jmatprotec.2010.02.012 ; Rezvani https://doi.org/10.1016/j.microrel.2013.03.003 ; Mazzei https://hdl.handle.net/11311/868362 ; Manalo https://seipi.org.ph/wp-content/uploads/2025/05/Bond-Pad-Crack-Elimination-on-Power-Semiconductor-Devices-With-Sensitive-Bond-Pad-Structure.pdf. T1–T10은 본 보고서의 제안으로 아직 실행하지 않았다.

## 7. 증거 수준·조사 한계 및 미해결 질문

- 반례가 있는 것: 입력 순서·구간의 중요성, 최대 설정에 대한 단조 손상 순위의 실패, 같은 명목 힘에서의 소재 효과 과잉 단순화, 접촉 면적과 하중의 비례 실패, 시험에 따른 모드 민감도 차이. 해당 문헌에 한정한 증거이다.
- 정식 독립 재현 실패 논문(동일 Mayer–Schwizer 모델·시편·프로토콜을 사전등록하고 타기관에서 재현하지 못했다는 자료): **not found**. 서로 다른 실험의 반례를 동일 모델의 정식 재현 실패로 과장하지 않았다.
- 직접적인 IMC coverage 무상관의 원시 데이터·상관 CI: **not found**. 리뷰가 인용한 원 논문의 결론과 공개 Qi 실험의 추세를 구별했다.
- 실제 동일 입력 이력, 실제 계면 진폭 및 국소 stress, 시간별 B, pad thickness, pull/shear의 원시 힘 및 파단 위치, gauge uncertainty까지 모두 갖춘 공개 데이터: **not found**.
- 대상 TAKT 제품의 실제 공구·패드·온도·최종 품질 사양: 미제공. 독립 손상계수, 실제 held-out 허용오차, blind 검증 결과: **not found**.
- 원문 열람: Waterloo의 Rezvani PDF, Politecnico의 Mazzei PDF, ASEMEP 공개 PDF, Zulkifli 공개 전문을 읽었다. Rezvani PDF 6쪽, Mazzei PDF 5쪽, ASEMEP PDF 4쪽의 페이지 이미지 조회를 시도했으나 캐시/타임아웃으로 실패했다. 따라서 해당 수치는 표 텍스트 또는 공개 그림의 구조화 판독에 의존하며 그림의 정밀 디지타이징을 수행하지 않았다. Qin/Qi/Rongen/Goh의 일부 출판사 본문 열기에서 403 제한이 있었고 공개 초록·미리보기·저자 제공 자료 위치로 제한했다. 원자료와 교정성적서를 확보했다고 주장하지 않는다.
- 결정 사항: 첫 본딩의 물리와 완성된 루프/파괴시험을 구분했고, 굵은 Cu 사례는 전이 경고로만 채택했다. 반례 설명을 위해 독립적으로 측정 가능한 기하/상태를 우선한 M2를 제안했으나 모든 상태를 채택하라는 결론은 아니다. 관측량이 부족하면 더 작은 M0/M1로 후퇴하거나 unknown을 출력한다. 예측 피팅, 신규 실험, 수치 시뮬레이션, 외부 교정은 미수행이다.

## 8. 신규 주요 출처 색인

| ID | 저자, 연도, 학술지/기관 | URL |
|---|---|---|
| C01 | Rezvani A., Shah A., Mayer M., Zhou Y., Moon J.T., 2013, Microelectronics Reliability 53, 1002–1008 | https://doi.org/10.1016/j.microrel.2013.03.003 ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/rezvani_2013.pdf |
| C02 | Manalo G.C., Pinili T.C., Dipasupil S.E., 31st ASEMEP National Technical Symposium, 정확한 발표 연도 not found(검색 색인 2022년경) | https://seipi.org.ph/wp-content/uploads/2025/05/Bond-Pad-Crack-Elimination-on-Power-Semiconductor-Devices-With-Sensitive-Bond-Pad-Structure.pdf |
| C03 | Qin I., Shah A., Huynh C., Meyer M., Mayer M., Zhou Y., 2011, Microelectronics Reliability 51, 60–66 | https://doi.org/10.1016/j.microrel.2010.04.001 ; https://www.sciencedirect.com/science/article/pii/S0026271410001605 |
| C04a | Qi J., Hung N.C., Li M., Liu D., 2006, Scripta Materialia 54, 293–297 | https://doi.org/10.1016/j.scriptamat.2005.07.042 |
| C04b | Xu H., Liu C., Silberschmidt V.V., Chen Z., Wei J., 2010, Journal of Materials Processing Technology 210, 1035–1042 | https://doi.org/10.1016/j.jmatprotec.2010.02.012 |
| C04c | Zulkifli M.N., Abdullah S., Othman N.K., Jalar A., 2012, Gold Bulletin 45, 115–125 | https://doi.org/10.1007/s13404-012-0060-y |
| C04d | Wulff F., Breach C.D., 2006, Gold Bulletin 39, 175–184 | https://doi.org/10.1007/BF03215551 |
| C05 | Mazzei S., Madia M., Beretta S., Mancaleoni A., Aparo S., 2014, Microelectronics Reliability | https://hdl.handle.net/11311/868362 ; https://re.public.polimi.it/bitstream/11311/868362/4/Analysis%20of%20Cu-wire%20pull%20and%20shear%20test%20failure_11311-868362_Beretta.pdf |
| C06 | Manoharan S., Patel C., Hunter S., McCluskey P., 2018, Microelectronics Reliability 88–90, 738–744 | https://doi.org/10.1016/j.microrel.2018.06.061 ; https://web.calce.umd.edu/articles/abstracts/2018/18_Mechanism_of_wire.html |
| C07 | Rongen R.T.H., van IJzerloo A., Cotofana C., Lan K.M., 2011, Microelectronics Reliability 51, 1865–1868 | https://doi.org/10.1016/j.microrel.2011.07.041 |
| C08 | Goh K.S., Zhong Z.W., 2006, Microelectronic Engineering 83, 2009–2014 | https://doi.org/10.1016/j.mee.2006.04.003 |
| C09 | JCGM 106:2012, BIPM | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |

## 9. 최종 권고 — 반대 증거 시각에서 우리 사례가 달라지는 점 → 출처

| 변경할 사항 | 판정 | 근거 원문 URL |
|---|---|---|
| peak/누적 US 하나로 손상 순위 결정 금지; impact/정상/종료를 분리 | 채택 | https://doi.org/10.1016/j.microrel.2013.03.003 ; https://seipi.org.ph/wp-content/uploads/2025/05/Bond-Pad-Crack-Elimination-on-Power-Semiconductor-Devices-With-Sensitive-Bond-Pad-Structure.pdf |
| 소재별 단순 손상 배율 대신 동일 지령 및 동일 기하 비교를 분리 | 채택 | https://doi.org/10.1016/j.microrel.2010.04.001 |
| 공구 교정 및 실제 전달 진폭을 소재 계수와 분리 | 채택 | https://doi.org/10.1016/j.mee.2006.04.003 |
| B, S, IMC coverage, 잔여 패드 두께를 서로 다른 관측량으로 저장 | 채택 | https://doi.org/10.1016/j.scriptamat.2005.07.042 ; https://doi.org/10.1016/j.jmatprotec.2010.02.012 ; https://doi.org/10.1007/s13404-012-0060-y ; https://doi.org/10.1016/j.microrel.2018.06.061 |
| pull/shear 시험 모델에 속도·기하·경쟁 파단·검열을 포함 | 채택 | https://hdl.handle.net/11311/868362 ; https://doi.org/10.1007/s13404-012-0060-y |
| 초기 강도와 후속 노화/단락을 분리; crater 위치만으로 본딩 전 균열을 확정하지 않음 | 채택 | https://hdl.handle.net/11311/868362 ; https://doi.org/10.1016/j.microrel.2011.07.041 ; https://doi.org/10.1016/j.microrel.2018.06.061 |
| 시험 산포와 교정 불확도 분리, 제품 목적에 따라 사전 guard band 설정 | 채택; 실제 허용오차 not found | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| R-115는 문헌 회귀, 신규 H-115는 실제 계측 이력의 순서 반증·독립 배치로 수행 | 제안, 미실행 | https://doi.org/10.1016/j.microrel.2013.03.003 ; https://hdl.handle.net/11311/868362 |
| 보편 손상계수와 공정창 정확도 승인 보류, 좁은 범위의 단순 모델과 OOD 상태 유지 | 조건부 | https://doi.org/10.1016/j.mee.2006.04.003 ; https://doi.org/10.1007/s13404-012-0060-y ; https://hdl.handle.net/11311/868362 |
