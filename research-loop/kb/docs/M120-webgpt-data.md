---
id: M120-webgpt-data
question_id: M120
domain: manufacturing-processes
source: webgpt-data
title: 픽앤플레이스의 흡착 유지와 이송 성공률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_PICK_PLACE 행의 공정 모델·실측 연결 한계
---
# M120 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M120 — 가속 진공 이송 중 흡착 유지: 재사용 가능한 실험 데이터, 벤치마크 및 코드

조사일: 2026-11-29. Deep Research 미사용. 기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M120/webgpt.md, 읽은 blob SHA 63c0aca528969053573774ffe1c6d65bc3da3550)를 GitHub 플러그인으로 먼저 읽었다. 기존 보고서의 일반 이론, 제조사 지침 및 GOMP-ST/Huh/Rocca/Gabriel 등의 소개는 반복하지 않고, 이번에는 실험 파일·재현 가능성·라이선스·데이터 분할·시뮬레이터 코드의 실제 동작을 중심으로 보완한다. 검색어 축: dynamic suction gripping dataset, vacuum pressure slip/drop time series, suction cup stiffness identification, vacuum gripper force CSV, HARTU fiber optic suction, suction grasp benchmark, simulation attachment plugin. 원문 출판사, 연구기관 및 데이터 저장소, 프로젝트 코드 우선. 일부 PDF 그림은 스크린샷을 직접 확인했으나 나머지는 렌더링 실패 또는 접근 제한이 있었다.

## 0. 결론 및 새로 확보한 근거

**권고: 기존의 압력–유효면적–가속하중–마찰 여유 모델을 최소 모델로 유지하되, 검증을 (P) 압력, (N) 법선력, (T) 접선 slip, (R) 6D 변형·회전, (D) 비의도적 낙하의 다섯 가지로 분리한다.** 논문이 공개되어 있다는 것과 원시 데이터가 있고 우리 모델의 독립 검증이 가능하다는 것은 다르다. 공개 자료의 관측 가능한 부분만 검증 성적으로 인정한다.

| 새로 확보·재확인한 자산 | 가장 적합한 검증 | 지금의 증거 상태 |
|---|---|---|
| Izumi & Ikemoto 2024, 그림 대응 CSV | 하중에 따른 접촉 압축 반력 변화, 편심력 | CSV 목록과 Fig.6 전체 열·행 직접 확인; 진공 이력 없음 |
| Oliva, Jongeneel & Saccon 2024/2025 | 6D 강성·상대 자세 | 8.22 GB HDF5, 버전·해시·라이선스 확인; 파일 내부 미확인 |
| Jongeneel, Peeters & Saccon 2022 | 정적·동적 하중과 흡착컵 모델 | 아카이브 및 OPeNDAP 접근 경로 확인; 원시 내부 미확인 |
| AIMEN/HARTU 2024 | 고정 컵의 진공 단계와 하중, 의도 해제 | 공식 데이터 설명 PDF p.12–13 확인; Zenodo 본체 접근 실패 |
| Yoo 등 2023 | 변형형 컵 분리, 압력–힘 파형, 적용영역 실패 | Fig.8/9 본문·캡션 확인; 개별 디지털 데이터 not found |
| Rocca 등 2025 | 압력 명령·실제 진공·TCP·F/T | 2.3 GB, CC BY 4.0; 기존 조사에서 찾은 최우선 후보, 라벨·계측 교정 미확인 |
| SuctionNet, Dex-Net, ARC | 접촉 가능 후보면, 중력 wrench, 기하 예외 | 공개 벤치마크; 동적 진공·누설·낙하의 실측 정답은 아님 |
| Ravens, Gazebo | 상태기계·연결/해제, 충돌 검증, 대조군 | 공개 소스의 실제 구현 확인; 물리적 흡착 모델과 구분 |

근거 URL: https://doi.org/10.1007/s10015-023-00935-2 ; https://github.com/BSL-Kyutech/izumi2024design ; https://data.4tu.nl/datasets/4567b5a9-f869-4cc5-af08-39f02feb5bed ; https://doi.org/10.1109/TRO.2025.3551197 ; https://doi.org/10.4121/17041043 ; https://www.hartu-project.eu/wp-content/uploads/2024/11/HARTU_D4.1_Assembly_Dataset.pdf ; https://www.biorobotics.snu.ac.kr/_files/ugd/f10924_a3d29b2a60724b938082968a959da5fb.pdf ; https://zenodo.org/records/17572045 ; https://graspnet.net/suction ; https://berkeleyautomation.github.io/dex-net/ ; https://3dvision.princeton.edu/projects/2017/arc/ ; https://github.com/google-research/ravens/blob/master/ravens/tasks/grippers.py ; https://gazebosim.org/api/sim/9/classgz_1_1sim_1_1systems_1_1DetachableJoint.html .

근거 등급을 다음처럼 사용한다. **확립**은 보존법칙과 단위 관계, **통상 관행**은 제조사 선정식 및 계측 절차, **조건부 실험**은 특정 실험 장치의 결과, **불확실/논쟁**은 다른 표면·컵·운동에 대한 일반화, **제안**은 TAKT의 검증 및 구현 설계다. **not found**는 이번 검색에서 확인하지 못했다는 뜻이지 자료가 존재하지 않는다는 뜻이 아니다.

물리 검증의 최종 기준인 가속 중 독립 낙하/미끄럼 사건과 동기화된 공동 진공·실제 운동·질량·접촉면적·계측 교정 불확도가 모두 포함된 공개 원시 데이터: **not found**. 따라서 아래에서 특정 모델의 검증 합격이나 안전성 인증을 주장하지 않는다.

## 1. (a) 실험 데이터가 식별해야 할 공정 경계

### 1.1 경계와 최소 데이터 계약

본 보고서의 제안은 밀봉 직후부터 이송 중의 첫 slip 또는 detach 및 의도 해제까지를 독립 구간으로 둔 것이다. 접근 실패·접촉 실패와 이송 중 실패는 별도 라벨을 둔다. 단일 강체, 하나의 컵 공동, 컵-부품 사이 작은 변형 및 비편심 조건이 최초 대상이다. 부품을 가속하는 로봇과 펌프/이젝터, 밸브, 호스가 경계 입력이다. 재료 변경 대신 부품의 위치·자세 및 파지 상태를 측정 가능한 공정 변화로 본다. 복수 컵, 유연 파우치·박판, 기름/코팅 표면은 별도 프로파일로 관리한다. 근거가 되는 실제 관측 형태: https://zenodo.org/records/17572045 ; https://doi.org/10.4121/4567b5a9-f869-4cc5-af08-39f02feb5bed.v1 ; https://doi.org/10.1007/s10015-023-00935-2 .

| 필드 | 측정 방법·단위(제안) | 데이터 검수 |
|---|---|---|
| trial_id, part_id, cup_id, surface_id | 개별 시험 식별자, 컵·부품·오염 상태의 버전 | 동일 시험의 인접 샘플을 다른 시험으로 세지 않음 |
| mass_kg, COM_m, inertia_kgm2 | 저울, 질량중심 시험, CAD + 실측 확인 | 실제 SI 단위를 보존하는지 확인 |
| A_eff_m2, cup_normal | 공동 투영면 또는 압력/힘 독립 회귀, 단위 법선 벡터 | 명목면적이나 상수 안전계수로 대체 금지 |
| t_s, p_c_abs_Pa, p_a_abs_Pa | 컵 공동 근처 센서 및 별도 대기압 | 진공(양의 크기), 게이지(음압), 절대압 구분; 센서 설치 위치 |
| tcp_pose, a_G_mps2, omega_radps, alpha_radps2 | 로봇 실제 자세, 가속도계·모션캡처; 질량중심 가속도 환산 | 세계좌표·로봇 좌표·중력 부호, 샘플 시각과 지연 |
| F_N, M_Nm, relative_pose | F/T 센서, 별도의 영상 또는 광학 추적 | 공구 자중, 관성, 오프셋, 기준 좌표 보정 |
| valve, q_supply_Nm3ps, power_W | 명령과 실제 공급량·전력의 분리 | 표준 체적 기준 상태, 컵 압력과 공급 압력 구분 |
| event, event_time_s, U | slip onset, seal loss, drop, intentional_release, unknown | 독립 영상·위치 라벨과 압력 기반 라벨 분리, 교정·동기 불확도 |

측정 장치 사례: Rocca 등은 TCP, F/T, 명령 및 측정 압력이라는 네 관측을 명시(https://zenodo.org/records/17572045). Izumi 등은 F/T 센서의 raw CSV를 공개(https://doi.org/10.1007/s10015-023-00935-2 ; https://github.com/BSL-Kyutech/izumi2024design). Oliva 등은 상대 자세·강성 검증용 실험을 공개(https://doi.org/10.1109/TRO.2025.3551197 ; https://data.4tu.nl/datasets/4567b5a9-f869-4cc5-af08-39f02feb5bed). 계측 불확도 평가의 권위 있는 기준: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E . 측정 방법은 본 보고서의 제안이며 개별 연구가 표의 모든 필드를 제공한다는 뜻이 아니다.

### 1.2 데이터 사용시 유틸리티 연결

압축공기식 이젝터의 공급량과 컵 내부 압력은 별개의 관측이다. 제안 지표:

$$V_{N,\mathrm{trial}}=\int_{t_0}^{t_1}q_N(t)\,dt,\qquad E_{\mathrm{trial}}=\int_{t_0}^{t_1}P(t)\,dt.$$

$q_N$ [Nm³/s]는 기준 압력·온도 명시한 체적 유량, $P$ [W]는 계측 전력, $t$ [s]. 출력은 [Nm³/시도], [J/시도]이며 실패 시도 포함. 성공당 지표는 전체 소비를 성공 수로 나누어 별도 계산한다. 유량·압력 조건을 실제로 함께 다룬 사례: Yoo 등 2023 https://www.biorobotics.snu.ac.kr/_files/ugd/f10924_a3d29b2a60724b938082968a959da5fb.pdf ; Gabriel 등 2021, Machines 9(8), 149 https://doi.org/10.3390/machines9080149 . 이번 신규 데이터 중 전력과 실제 압축공기량 및 낙하를 모두 동기화한 파일: not found.

## 2. (b) 재사용 자산에 대응하는 최소 물리식

기존 보고서의 상세한 유도는 유지하고, 이번 관점에서는 각 식에 무엇이 독립 측정되어야 하는지에 집중한다.

### 2.1 압력 상태 및 힘 여유

확립(보존법칙), 아래 집중정수화는 조건부 제안. 등온 이상기체의 단일 체적에 대해

$$\frac{d(p_c V)}{dt}=Q_{\rm leak}-Q_{\rm pump},\qquad H=(p_a-p_c)A_{\rm eff}.$$

$p_c,p_a$ [Pa abs], $V$ [m³], $Q$ [Pa m³/s]는 기체 throughput, $H$ [N] 흡착력 규모, $A_{\rm eff}$ [m²]. 동일 온도에서의 관계이며 온도·변형 체적 변화가 무시될 때만 $V\dot p_c=Q_{\rm leak}-Q_{\rm pump}$가 된다. 선형화 제안은 $Q_{\rm leak}=C_l(p_a-p_c)$, $Q_{\rm pump}=u S_p(p_c-p_u)$, $C_l,S_p$ [m³/s], 펌프 상태 $u$ [0 또는 1], $p_u$ [Pa abs]. 역류·포화가 발생할 경우 해당 펌프 맵으로 대체한다. 구간 상수 가정 하에

$$
k=(C_l+uS_p)/V,\quad p_*=\frac{C_l p_a+u S_p p_u}{C_l+uS_p},\quad
p_{j+1}=p_*+(p_j-p_*)e^{-k\Delta t}.
$$

$k$ [s⁻¹], $p_*$ [Pa], $\Delta t$ [s]. 분모 0이면 압력이 일정한 한계 케이스로 처리한다. 근거: Leybold 기체수지 및 펌프 크기 선정 https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size ; Schmalz 압력–힘 관계 https://www.schmalz.com/ko-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup ; Tiwari & Persson (2019), Soft Matter 15, 9482–9499 https://doi.org/10.1039/C9SM01679A .

가속도의 부호를 포함한 부품 요구력(본 보고서 표기, 뉴턴 법칙):

$$\mathbf F_{\rm req}=m(\mathbf a_G-\mathbf g)-\mathbf F_{\rm ext},\quad
h=\mathbf n\cdot\mathbf F_{\rm req},\quad
T=\|\mathbf F_{\rm req}-h\mathbf n\|.$$

$m$ [kg], $\mathbf a_G,\mathbf g$ [m/s²], $\mathbf F_{\rm ext}$ [N] 중력과 컵 접촉 이외 외력, $\mathbf n$ 컵 방향 단위법선, $h,T$ [N]. 압력 하중과 립 압축 반력을 분리하면 $C=H-h$ [N]. Coulomb 정지 마찰 가정에서 $C\ge0,\ T\le\mu_s C$. 기존의 보수적 경계는

$$M=H-\max(0,h)-T/\mu_s,\qquad
M_{\rm design}=H-S_f\{\max(0,h)+T/\mu_s\}.$$

$\mu_s,S_f$ 무차원. $\mu_s=0$이면 접선하중이 0인 경우만 나눗셈 없이 별도 처리. $M<0$은 이 축약식의 정지 유지 불가이지 실제 낙하 시간과 같지 않다. 설계 안전계수는 물리적 실패계수로 피팅하지 않는다. 근거: https://arxiv.org/abs/1809.03151 ; https://doi.org/10.1109/ICRA.2019.8794081 (Pham & Pham, ICRA 2019); https://doi.org/10.1007/s10015-023-00935-2 (Izumi & Ikemoto 2024); https://www.schmalz.com/en-tr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup .

다중 컵/편심: 각 접촉 위치 $\mathbf r_i$ [m], 힘 $\mathbf F_i$ [N], 국부 모멘트 $\mathbf M_i$ [N m]에 대해 $\sum_i\mathbf F_i=\mathbf F_{\rm req}$, $\sum_i(\mathbf r_i\times\mathbf F_i+\mathbf M_i)=\boldsymbol\tau_{\rm req}$ [N m]의 타당성을 검사한다. 단순 $\sum_i H_i$로 회전 유지 여부를 보증하지 않는다. 접촉 wrench 근거: https://doi.org/10.1109/ICRA.2019.8794081 ; https://doi.org/10.1109/TRO.2025.3551197 . 구체적인 컵별 허용 박리 모멘트 데이터는 not found.

### 2.2 데이터에서 식별할 수 있는 값과 식별 불가한 값

아래는 보존식에서 도출한 실험 설계다. 서로 다른 파라미터가 하나의 관측을 똑같이 설명할 수 있으므로 독립 측정 없이 계수를 고정했다고 하지 않는다.

| 독립 실험 | 추정식과 단위 | 필요한 관측 및 제한 |
|---|---|---|
| 고립 누설, 일정 $V,p_a$ | $\lambda=C_l/V=-d\ln(\Delta p)/dt$ [s⁻¹] | 실제 압력 곡선, 펌프 완전 차단, 시간. $V$ 모르면 $C_l$ [m³/s] 자체는 식별 불가 |
| 일정 압력/예압에서 법선력 | $A_{\rm eff}=dH/d\Delta p$ [m²] | 압력과 독립 힘 동시 관측; 오프셋·변형 확인 |
| 접선력 램프 | $\mu_s=T_{\rm onset}/C_{\rm onset}$ | 실제 첫 상대운동, 법선 압축력, 접선력; 실패 후 낙하로 역산하지 않음 |
| 회전/변형 | $\mathbf w\simeq-\mathbf K\boldsymbol\xi-\mathbf D\dot{\boldsymbol\xi}$ | $\boldsymbol\xi$는 작은 상대 병진 [m]·회전 [rad], $\mathbf w$ 힘 [N]·모멘트 [N m]; 각 행/열에 맞는 혼합 단위 |
| 관측된 pressure drop만 있는 기록 | 압력 예측 오차 [Pa] | seal loss와 센서 고장을 독립 분리하지 못하면 실제 낙하 검증 불가 |

근거: https://doi.org/10.1039/C9SM01679A ; https://doi.org/10.1007/s11740-020-00990-9 ; https://doi.org/10.1109/TRO.2025.3551197 ; https://doi.org/10.1007/s10015-023-00935-2 . 6D 모델은 국부 선형화를 나타낸 본 보고서의 표기이며 Oliva의 SE(3) 비선형 에너지 모델 전체를 그대로 인용한 것이 아니다.

참고 표준/지침은 HSE https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm (동적 시험과 안전한 운용), ISO 4414:2010 https://www.iso.org/standard/44790.html (공압 일반), EN 13155 https://store.uni.com/en-13155-2020-a1-2025 (인양 장비의 적용 범위 확인 필요), JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E (불확도). 공개 전문 및 특정 로봇 셀의 적용 조항 판정: not found. 벤치마크 합격을 인양기기 안전 인증과 동일시하지 않는다.

## 3. (c,d) 신규 실험 데이터 및 재현 패키지 상세

### D01 — Izumi & Ikemoto의 효과적 흡착력 원시 CSV: 가장 가볍게 시작할 실제 힘 검증

Sou Izumi, Shuhei Ikemoto (2024), Artificial Life and Robotics 29, 55–61, Design of effective suction force sensible vacuum gripper by a 6-axis force sensor. https://doi.org/10.1007/s10015-023-00935-2 ; 논문 https://link.springer.com/article/10.1007/s10015-023-00935-2 ; 원시 저장소 https://github.com/BSL-Kyutech/izumi2024design .

- 논문 §2–3: 얇은 다공성 스펀지와 강체판을 포함한 개발 컵에 소형 MMS101 6축 센서(정격 하중 40 N, 토크 0.4 N m)를 장착. 압력 작용부의 직경 약 20 mm; 142 × 125 mm, 50 g 판을 흡착한 뒤 작은 추를 위치별로 추가하는 시험. 센서의 정격은 정확도가 아니다.
- Fig.6: 논문이 계산한 이론적 흡착 규모 약 30 N에 비해 실제 측정량 약 3 N. Fig.7: 판을 들어 올리면 접촉 압축 반력이 약 0.5 N 감소. 저자들은 기밀성 부족을 첫 차이의 원인으로 설명한다. Fig.8–10은 위치별 토크 관측 및 변형 때문에 나타나는 이론-실험 차이. 이 특정 구조에서의 관측이지 일반 컵의 유효면적 비율 0.1을 의미하지 않는다.
- 데이터의 위치: Fig.6/7과 Fig.8–10의 a–d를 대응시킨 14개 CSV. GitHub contents API https://api.github.com/repos/BSL-Kyutech/izumi2024design/contents 에서 파일 목록을 실제 읽었다. 예를 들어 fig6.csv 450,954 bytes, fig7.csv 457,629 bytes. 접근: GitHub의 각 파일 Raw 또는 저장소 다운로드. https://raw.githubusercontent.com/BSL-Kyutech/izumi2024design/main/fig6.csv ; https://raw.githubusercontent.com/BSL-Kyutech/izumi2024design/main/fig7.csv .
- 직접 검사한 fig6.csv: blob 8b88a0847c89b35b204b3ace2a527676dfd1acb5; 헤더 1행 + 7,400행. 첫 기록 t=0.000974 s, 마지막 t=7.263124 s. 열: count[times], Measured Time[s], Fx/Fy/Fz Value[N], Mx/My/Mz Value[Nm], Temp Value[degC]. 온도 열에 0이 기록된 예가 있으므로 실제 온도 측정 여부 확인 전 사용하지 않는다. 시간 간격이 완전히 균일하다고 가정하지 않는다.
- 데이터 라이선스: 논문은 공개 열람이 가능하고 Data availability가 저장소를 지정하지만, GitHub 목록에 LICENSE/README가 보이지 않았다. CSV 별도의 명시적 재사용 허가: **not found**. 논문의 공개 라이선스를 자동으로 CSV 권리에 대입하지 않는다.
- 가능한 검증: 보정된 힘 센서의 압축 반력 변화, 하중 증가에 대한 $\Delta C$ [N], 편심 토크 변화 [N m]. 별도의 압력 계측 열이 없으므로 공동 압력의 시간 이력, 유효면적과 누설계수 분리, slip/drop 및 급가속 사건 검증 불가. 교정성적서, 힘/토크·시각 통합 불확도: not found. 실제 시뮬레이터에 적합한 대용량 동적 검증보다 먼저 데이터 가져오기와 단위·부호 처리 테스트에 적합하다.

출처: 위 논문 §2.2–3.2/Data availability 및 원시 파일 링크. raw 행수·열·바이트·SHA는 본 조사에서 도구로 확인한 결과이며 Fig.7은 보류 후보로 파일 목록만 확인하고 raw 결과를 열지 않았다. 논문에서 요약된 결과는 이미 공개된 값이라 완전한 블라인드 실험은 아니다.

### D02 — 6D 흡착컵 강성의 재현용 HDF5 (2024) + 논문(2025)

Alexander A. Oliva, Maarten J. Jongeneel, Alessandro Saccon (2024), 4TU.ResearchData v1, I.AM. Archive containing experiments of a UR10 with suction gripper holding a Variable Inertia Object for suction cup stiffness identification. https://doi.org/10.4121/4567b5a9-f869-4cc5-af08-39f02feb5bed.v1 ; 직접 저장소 https://data.4tu.nl/datasets/4567b5a9-f869-4cc5-af08-39f02feb5bed .

연결 논문: Oliva, Jongeneel, Saccon (2025), IEEE Transactions on Robotics 41, 2285–2300, A Compact 6D Suction Cup Model for Robotic Manipulation via Symmetry Reduction, https://doi.org/10.1109/TRO.2025.3551197 ; https://research.tue.nl/en/publications/a-compact-6d-suction-cup-model-for-robotic-manipulation-via-symme/ .

| 항목 | 확인값 |
|---|---|
| 실험 | UR10, 진공 컵으로 관성이 다른 Variable Inertia Object를 파지 |
| 원시 파일 | 240819_IdentificationVIO_6D.h5, 8,218,526,402 bytes, MD5 da2eca279f56b4af66a90d0b67d28428 |
| 문서 | README.md, 2,715 bytes, MD5 16a48177e015a773fdf6ff6c50bfb6f3 |
| 전체 크기 | 압축 해제 기준 8,218,529,117 bytes |
| 접근 | 직접 저장소 Files에서 HDF5 다운로드 또는 OPeNDAP https://opendap.4tu.nl/thredds/catalog/data2/djht/4567b5a9-f869-4cc5-af08-39f02feb5bed/1/catalog.html |
| 라이선스 | CC BY-NC-SA 4.0. 상업 제품의 재사용은 별도 권한 검토 |
| 코드 | 공개 모델 구현/독립 재현 스크립트의 정확한 저장소 not found |

출처: 4TU 데이터 카드의 Files, Licence, Format, DATA 항목(https://data.4tu.nl/datasets/4567b5a9-f869-4cc5-af08-39f02feb5bed). README 다운로드 및 OPeNDAP 브라우저 확인 시 오류, 논문 PDF 링크는 403으로 실패(https://research.tue.nl/files/373691383/A_Compact_6D_Suction_Cup_Model_for_Robotic_Manipulation_via_Symmetry_Reduction.pdf). 따라서 HDF5 내부 경로·trial 수·시간 단위·정확한 강성/감쇠 값 및 공분산·센서 교정·공동 압력 여부·낙하 여부: not found. 공개 레코드와 실제 바이트 내부 검증을 구분한다.

논문 초록이 설명한 내용(조건부): 상대 자세에 대한 SE(3) 에너지 모델, 질량–스프링–댐퍼와 대칭성을 이용해 대칭 6×6 강성의 21개 자유 성분에서 5개 독립 파라미터로 축소. 약 1.75 kg 물체, 60° 그리퍼 경사에서 정상상태 자세 오차가 약 5 mm 및 3° 규모. 출처 https://ieeexplore.ieee.org/abstract/document/10925868 . 이 수치는 연구팀의 모델 성적이며 우리 모델의 허용오차가 아니다. 개별 강성값의 숫자 범위 및 논문의 표/그림 위치는 원문 접근 실패로 not found.

활용(제안): 유효면적–마찰 모델이 편심/경사 조건에서 자세 변화까지 재현하는지 별도 시험하는 데 쓰되, 불충분하다면 6D 강성 모듈을 추가한다. 이 데이터는 $M\ge0$인 경우에도 부품 상대 자세를 고정으로 가정하는 모델을 별도로 반증할 수 있는 후보이다. 외부 자료로 누설이나 비의도 낙하를 검증할 수 있다고 아직 확정하지 않는다.

### D03 — I.AM. 정적·동적 흡착컵 하중 아카이브(2022)

Maarten Jongeneel, Giel J.H. Peeters, Alessandro Saccon (2022), 4TU.ResearchData, Impact Aware Manipulation archive containing suction cup recordings, https://doi.org/10.4121/17041043 ; 연구기관 레코드 https://research.tue.nl/en/datasets/impact-aware-manipulation-iam-archive-containing-suction-cup-reco/ ; 카탈로그 https://impact-aware-robotics-database.tue.nl/datasets?object=PlasticPlate002 .

UR10 및 PlasticPlate002, 서로 다른 부가 하중, 정적·동적 하중. 이 기록은 흡착컵 모델링 프레임워크의 검증을 위한 데이터라는 설명이다. 실험 일자 2021-12-14, 데이터 공개 2022-06-09, TU/e 내 Vanderlande Innovation Lab. 라이선스 CC BY-NC-SA 4.0. 접근은 연구기관 DOI 및 카탈로그 OPeNDAP(THREDDS) 링크 또는 저장소 https://data.4tu.nl/articles/dataset/Impact_Aware_Manipulation_I_AM_archive_containing_suction_cup_recordings/17041043 . 이번 검색에서 마지막 저장소와 DOI 직접 열기가 실패하여 압축 크기/시험 수, 실제 파일명과 내부 그룹, raw 압력·가속 이력, 낙하 라벨, 불확도는 not found.

검증 대상(조건부): 부착 중 변형 및 동적 강성, 로봇/부품 상대 운동. 컵이 강체라고 가정한 상태에서 모션캡처를 비교하는 외부 시험 후보. 의도 해제 전용의 Lubbers, van Voorst, Jongeneel, Saccon (2022), IROS pp.1541–1547 데이터 https://doi.org/10.4121/20536569 와 다른 아카이브이다. 후자는 해제 후 운동 비교에만 쓰고 비의도 실패 라벨과 합치지 않는다. 원문 https://research.tue.nl/en/datasets/impact-aware-manipulation-iam-archive-containing-suction-cup-rele/ . 후자도 CC BY-NC-SA 4.0, 파일 수/용량 및 공동 압력 이력 not found.

### D04 — HARTU/AIMEN 광섬유 진공컵 시험: 진공을 독립 조작한 후보

AIMEN(Asociación de Investigación Metalúrgica del Noroeste), DFKI, TEKNIKER (2024), EU Horizon Europe 프로젝트 HARTU, D4.1 Assembly Dataset, v06, 2024-06-28, §3, p.12–13. https://www.hartu-project.eu/wp-content/uploads/2024/11/HARTU_D4.1_Assembly_Dataset.pdf ; 데이터 DOI https://doi.org/10.5281/zenodo.11387093 ; EU CORDIS 결과 목록 https://cordis.europa.eu/project/id/101092100/results .

이 공식 PDF의 p.12와 p.13을 스크린샷으로 직접 확인하였다. 컵은 고정 지그에 붙어 있고 외부 진공 발생기를 사용한다. 데이터 설명:

| raw 위치(문서에 명시) | 제어한 하중 및 압력 | 검증 가능성 |
|---|---|---|
| Suction cup/test1.h5 | 250, 470, 511, 750, 1000 g. 700 mbar에서 50 mbar 단위로 진공 감소 | 여러 하중에 대한 진공/광섬유 응답 및 상태 변화 후보 |
| Suction cup/test2.h5 | 250, 500, 750, 1000, 1250, 1500 g, 각 질량에서 수동 접근·흡착·해제로 낙하시키는 반복 | 의도 해제, 센서 응답; 가속 중 비의도 drop 아님 |
| p.13 첫 부분의 3점 FBG 시험 | 250, 500, 750, 1000, 2000 g; 인양 170 mbar | 국부 광섬유 신호, 의도 해제; 파일명 p.13에서 명확히 확인되지 않음 |

단위 환산: 700 mbar=70 kPa, 50 mbar=5 kPa, 170 mbar=17 kPa (1 mbar=100 Pa). 이 값이 절대압인지 양의 진공 크기인지 설명만으로 확정하지 않는다. 원문 p.12–13: 위 PDF. test1.h5의 질량은 설계조건이며 압력 단계별 실제 컵 공동 센서 시간 이력의 존재는 not found. test2.h5가 낙하 이벤트 시각/고속 영상·F/T를 함께 담고 있는지 not found. 문서 p.13의 TactileFingers 폴더에는 별도 손가락 패치의 F/T 열이 명시되어 있으나 컵 시험에 동일 센서가 있었다고 혼동하지 않는다.

획득: Zenodo DOI 및 공식 CORDIS 목록. DOI와 https://zenodo.org/records/11387093 접근 실패. 실제 크기, HDF5 열·단위, 원시 시계열, 데이터 라이선스, 공개 코드, 불확도: **not found**. 공개 프로젝트 보고서 자체의 공개 표시를 데이터 라이선스로 해석하지 않는다. 이 파일들을 받아볼 수 있다면 여러 질량의 압력 단계에서 독립 정상 유지 경계 또는 광섬유 센서의 상태 응답을 확인할 수 있는 후보이다. 가속이 없는 조건이므로 (T,D) 급가속 일반화에 직접 쓰지 않는다.

### D05 — Yoo 등: 변형 컵의 압력·힘 동시 그림, 실제 밀봉 이탈

Yuna Yoo, Jaemin Eom, MinJo Park, Kyu-Jin Cho (2023), IEEE Robotics and Automation Letters 8(3), 1311–1318, Compliant Suction Gripper With Seamless Deployment and Retraction for Robust Picking Against Depth and Tilt Errors. 연구실 공개 PDF https://www.biorobotics.snu.ac.kr/_files/ugd/f10924_a3d29b2a60724b938082968a959da5fb.pdf .

| 위치 | 계측·조건 | 판정 |
|---|---|---|
| p.1315, Table I 및 Fig.6 | 스프링 조건: 와이어 1.4, 1.6, 1.8, 2.0 mm; 거리 모델 대조 | 최대/최소 거리 모델 오차(MAPE) 약 4.4%, 28.5%로 보고. 주름 및 좌굴 한계 |
| p.1316, Fig.7 | 5 g 판, 각 거리/경사 조건 10회 | 급격히 펴지는 컵에서 접선 slip; 실험 기하의 한계 |
| p.1316, Fig.8(a–d) | KTOYO 333FDX 로드셀, SMC ZSE30A-C6H-C 진공센서, 유량 14 L/min, 힘시험 각 5회 | Fig.8(b,d) 원시 시계열 그림, 분리 시 힘 약 45 N에서 급락. 고정판에서 컵이 떨어지는 시험 |
| p.1317, Fig.9 | 5 g 판, 1.6 mm 스프링 와이어, 1,000 pick/place cycles | 반복 내구성 관측. 저자 보고 힘 모델 MAPE 16.8%, 별도의 반복 운전 관측 |

출처: 동일 PDF §III–V. Fig.8(b)는 본문이 몸체 압력과 로드셀의 힘이라고 설명한다. 센서가 몸체 및 컵 양쪽에 장착되었지만 Fig.8(d)에 각각 어떤 압력 곡선이 있는지 그림 렌더링 실패로 직접 판독하지 못했다. 따라서 해당 논문의 Fig.8(d)를 독립적으로 확인한 공동 진공 raw 표로 등록하지 않는다. Fig.8(d)는 고정판에서 컵이 이탈하는 힘 관측이며 자유 물체의 가속 운반 drop은 아니다. 원시 CSV, 시험별 수치 및 재사용 라이선스: not found. 논문 저작권과 그래프 숫자 재사용 권리는 별개이다.

센서의 제조사 사양(계측 불확도와 구분): SMC ZSE30A 시리즈 정격 0 ~ -101.0 kPa, 표시 분해능 0.1 kPa, 반복성 ±0.2% FS ±1 digit, 표시 정확도 ±2% FS ±1 digit(25±3 °C), 스위치 응답 2.5 ms 이하, 옵션에 따라 다름. 출처 https://content2.smcetech.com/pdf/ZSE30A_ISE30A.pdf . 표시 정확도 사양을 이 실험의 ADC·보정·동기화 불확도로 전용하지 않는다. 예를 들어 101 kPa FS에서 ±2% + 0.1 kPa이면 ±2.12 kPa의 표시 한계라는 조건부 환산이다. 로드셀 교정 및 진공 이력의 실제 측정 불확도, 표준불확도 및 확장불확도: not found.

의미: 컵의 몸체 자체가 수축하고 스프링 힘이 바뀌면 단일 $A_{\rm eff}$ 및 정지 가정이 유지되지 않을 수 있다. 이 실험의 약 45 N은 해당 설계의 분리력이지 어떤 30 mm 컵에도 적용되는 설계 허용하중이 아니다. Fig.8(c) 오차 막대는 3 표준편차로 반복 분산을 제시하지만 센서 교정 불확도와 같은 값이 아니다. 해당 논문은 공개 원문 본문 및 캡션을 확인했으며 PDF 페이지 4–5의 스크린샷을 시도했으나 cache miss가 발생했다.

### D06 — 기존 보고서의 최우선 동적 데이터 Rocca: 파일 접근·권리·검증 계약 재확인

Michele Rocca, Sheldon Andrews, Kenny Erleben, Hang Yin (2025), Zenodo v0, Suction-based Gripping and Sealing Data under Dynamic Robot Motions, https://zenodo.org/records/17572045 ; https://doi.org/10.5281/zenodo.17572045 .

동적 압력 및 TCP/F/T라는 관측 조합이 명시되어 있으므로 기존 후보를 유지한다. 재사용 조건 CC BY 4.0, 다운로드 대상 fera_piab.zip 2.3 GB, MD5 1add181221e426a74cb595b654b4d258. 개별 NPY 이름 패턴 {surface}_{motion_type}_{weight}g_{vel}v_{acc}a_{dynamics}.npy, 대응 plot HTML. UR5e, Piab piCOMPACT10x, 직선/원/별형과 low/medium/high/max 조건; 표면 종류가 다르다(출처 데이터 카드). raw 압력·명령의 존재는 설명으로 확인되었으나 개별 파일 내부, 시험 수, 실제 acceleration 단위, 센서 교정, event label, 독립 영상, 컵 유효면적, 공급 유량 맵 및 실제 비용 검증: not found. 대용량 ZIP을 다운로드하지 않았다.

실제 자료 획득 후 ZIP 목록과 파일 헤더 먼저 검사하고, NPY를 allow_pickle=False로 불러오도록 제안한다. 결과 라벨을 확인하기 전에 메타데이터 기반 학습·보류 그룹을 지정한다. 압력 모델 P와 실측 압력 재생 접촉 모델 T를 분리한다. 특정 표면에서 얻은 누설율과 마찰을 다른 표면에 그대로 전달하지 않는다.

### D07 — 공개 명목상의 자료와 실제 재현 자료: GOMP-ST

Avigal, Ichnowski, Cao, Goldberg (2022), WAFR, https://arxiv.org/abs/2203.08359 ; https://wafr2022.github.io/proceedings/WAFR_2022_Final_71.pdf . 기존 보고서가 정리한 420회 실제 가속 이송 실험을 반복 설명하지 않는다. 이번에 프로젝트 페이지 https://sites.google.com/view/gomp-st 를 직접 열었으나 현재 열람 가능한 내용은 안내 문장뿐이고 파일 링크는 보이지 않았다. 개별 데이터 접근·다운로드 크기·데이터 라이선스·코드·정확한 per-trial 압력 및 acceleration label: not found. 논문의 시험 결과와 raw 재현성은 별도로 기록한다. 동일 조건의 공개 논문 표를 성능 비교 참고로만 사용한다.

### 3.8 계수·적용영역 근거 대장

| 물리 계수/관측 범위 | 수치와 조건 | 성격·한계 및 URL |
|---|---|---|
| $\mu_s$ 참고값 | 젖은 표면 0.2–0.3, 목재/금속/유리/석재 등 0.5, 거친 면 0.6, 일반 컵의 기름 면 0.1–0.3 | 제조사 경험값. 해당 컵·소재·유막의 독립 측정 표본 분포 not found. https://www.schmalz.com/en-tr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup |
| 안전계수 $S_f$ | 매끈/치밀 면 최소 1.5, 까다로운 면 2 이상(제조사 load case); 다른 선정 페이지는 일반적으로 2 이상, 회전 2.5 이상 권고 | 관행. 실측 이탈 임계와 혼용 금지. https://www.schmalz.com/en-tr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://www.schmalz.com/ko-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup |
| 실제/이론 힘 비율 | Izumi 컵의 약 3/30=0.10, 해당 조립·기밀 조건 | 조건부 실험, 유효면적이나 보편 보정계수가 아니다. 직접 압력 없음. https://doi.org/10.1007/s10015-023-00935-2 |
| 누설 계수 $C_l$ [m³/s] | 신규 데이터에서 독립 체적과 실측 pressure decay를 모두 확인한 범위: not found | 기존 Gabriel 등의 곡선 보조 후보 https://doi.org/10.3390/machines9080149 ; 동적 후보 https://zenodo.org/records/17572045 |
| 유효면적/동적 탄성 | Yoo의 분리력 약 45 N, 외부 스프링·기하 특수 조건, 각 5회 힘 실험 | 힘 임계의 사례. 독립 $A_{\rm eff}$ 수치 범위 not found. https://www.biorobotics.snu.ac.kr/_files/ugd/f10924_a3d29b2a60724b938082968a959da5fb.pdf |
| 6D 강성·감쇠 | Oliva의 5개 독립 강성 파라미터 모델; 숫자 및 측정 공분산 not found | 데이터 확인 후 재식별 후보. https://doi.org/10.1109/TRO.2025.3551197 ; https://doi.org/10.4121/4567b5a9-f869-4cc5-af08-39f02feb5bed.v1 |
| 운동마찰 $\mu_k$·박리 응답·고주파 누설 | 여러 산업별 독립 범위 not found | 특히 유연면·젖은면·편심·회전에서는 별도 시험. https://doi.org/10.1039/C9SM01679A ; https://doi.org/10.1109/TRO.2025.3551197 |

권고: 경험값은 시뮬레이터의 탐색 초기 범위로만 쓴다. 학습 데이터의 압력·질량·각도·가속도·컵 종류·표면 상태의 결합 영역에서만 검증 판정을 부여한다. 조건부 수치들을 합쳐 가짜 보편 계수 범위를 만들지 않는다.

## 4. 벤치마크·경진대회·실제 현장 기록의 활용과 한계

아래 데이터는 원래 물리 계수 식별보다 비전·파지 계획·작업 실행을 목적으로 한다. 규모가 커도 센서가 필요한 물리량을 관측하지 않으면 동일 질문의 검증이 되지 않는다.

| ID, 출처/저자 | 획득·규모·라이선스 | 검증 가능한 것 / 불가능한 것 및 알려진 제한 |
|---|---|---|
| B01 SuctionNet-1Billion, Cao, Fang, Liu, Lu (2021), IEEE RA-L 6(4), 8718–8725, https://doi.org/10.1109/LRA.2021.3115406 | https://graspnet.net/suction ; 190 장면, 88 물체 ID, 장면당 두 카메라 각각 256 관측(계산 97,280 이미지 관측). seal/wrench/collision NPZ 및 장면 파일은 Google Drive/Baidu Pan 링크; 총 바이트 not found. 공식 라이선스 CC BY-NC-SA 4.0(비상업, 동일조건) | 실제 RGB-D 장면에서 분석적으로 생성한 밀봉/중력 wrench 라벨 및 충돌 검사. 가속·압력·누설 실측 없음. 중력 wrench 성공을 동적 파지 성공으로 해석 금지. |
| B02 Dex-Net 3.0, Mahler, Matl, Liu, Li, Gealy, Goldberg (2018), IEEE ICRA, https://doi.org/10.1109/ICRA.2018.8460887 | https://berkeleyautomation.github.io/dex-net/ 의 Dataset/Experiments/Pretrained 링크. 1,500 3D 모델에서 280만 합성 예. 공식 코드 https://github.com/BerkeleyAutomation/dex-net/blob/master/LICENSE 는 교육·연구·비영리 사용 허락; 데이터별 별도 라이선스 not found. 압축 크기 not found. | seal 형성/외력 견딤의 분석적 순위 및 기하 예외. 최종 ICRA 초록은 실제 350회, Basic/Typical/Adversarial 성공률 98/82/58%, adversarial 전용 학습 81%를 보고; 프로젝트 소개는 다른 시험 집계(375회, precision)를 사용하므로 혼합 금지. 낙하 진공 시계열 not found. |
| B03 Amazon Robotics Challenge 2017 MIT-Princeton 데이터 | https://3dvision.princeton.edu/projects/2017/arc/ ; suction-based-grasping-dataset.zip 1.6 GB, image-matching 4.6 GB. RGB-D, heightmap 및 수동 suctionable 영역. 라이선스 not found. | 접촉 후보면 생성과 영상 검수. 사람의 흡착 가능 영역 라벨은 특정 가속도의 실측 유지 여유 아님. 무효 depth=0, 깊이 0.1 mm 단위. 압력·하중·계측 불확도 not found. |
| B04 ARMBench, Mitash, Wang, Lu, Terhuja, Garaas, Polido, Nambi (2023), IEEE ICRA | https://www.amazon.science/code-and-datasets/amazon-robotic-manipulation-benchmark-armbench ; https://www.armbench.com/defects.html ; https://huggingface.co/datasets/amazon/armbench-defect-image/blob/main/README.md . image defect 66 GB, 결함 이미지 13,303 + 비결함 100,000; video defect 255 GB, 결함 영상 4,075 + 비결함 100,000. CC BY 4.0 (공식 Amazon 데이터 README). tiny 이미지 archive 69,609,824 bytes 및 split CSV/체크포인트 제공. | multi-pick/포장 열림/분해 등 작업 결함 인지, 예시 영상과 라벨 체계. 비디오에서 multi-pick 관찰 불가로 제외. 압력·가속·마찰 검증용이 아니며 결함 이미지의 표본 분모를 전체 실제 실패율로 쓰면 안 됨. |
| B05 EmbodiedLogiX Grasp-data, 저장소 자료(2026 라이선스 표기), https://github.com/EmbodiedLogiX/Grasp-data | 9,126 grasp 레코드(저장소 README 주장), 날짜별 NPY; MIT LICENSE 직접 확인 https://github.com/EmbodiedLogiX/Grasp-data/blob/main/LICENSE . 데이터 자체에 대한 권리 범위/고객 데이터 재사용 조건은 확인 필요. 총 바이트 not found, 별도 학술 심사 not found. | 성공·실패 분류나 순위 비교 후보. 절대 질량/치수/시간을 비가역적으로 변환하고 잡음을 추가했다. 실제 SI 압력·가속·힘 검증 불가. columns_info에는 18개 열 및 Success, Weight, Cup_state, Type_arm 등이 있고 압력/가속 시간 이력 없음. |

B05의 데이터 결함은 단순한 예상이 아니다. README https://github.com/EmbodiedLogiX/Grasp-data 에서 길이 및 질량의 z-score 및 min-max 변환과 잡음 삽입을 명시하고, 실제 columns_info.txt https://github.com/EmbodiedLogiX/Grasp-data/blob/main/columns_info.txt 를 GitHub 플러그인으로 확인했다. README의 Grasp_time 설명과 열 정의 사이에 차이도 보인다(열 정의는 Success까지 18개 열, Grasp_time은 없음). NPY 본체 행수·스키마는 미검사. 따라서 데이터 출처의 실제 측정값을 무단 역복원하거나 절대 단위로 해석하지 않는다.

B01 재현: API https://github.com/graspnet/suctionnetAPI ; baseline https://github.com/graspnet/suctionnet-baseline ; 공식 레이블 구조는 models/000…087, seal_label, wrench_label, suction_collision_label, dense_point_clouds. baseline README는 Ubuntu 16.04/CUDA 10.1/PyTorch 1.4.0에서 시험했다고 명시하므로 최신 환경에 즉시 실행된다는 보장 not found. 공식 라이선스는 코드·데이터·모델 모두를 포함한다고 명시하므로 상업용 그대로 통합하지 않는다.

B02 라이선스 주의: https://github.com/BerkeleyAutomation/dex-net/blob/master/package.xml 에 Apache v2.0 메타데이터가 보이나, LICENSE와 README는 교육·연구·비영리 조건(https://github.com/BerkeleyAutomation/dex-net/blob/master/README.md ; https://github.com/BerkeleyAutomation/dex-net/blob/master/LICENSE)을 명시한다. 메타데이터 충돌은 더 넓은 권리의 근거가 아니다. 라이선스 검토 후 사용하거나 공식을 자체 구현할 것.

벤치마크 지표(제안 정의): success rate = 성공 이송 수 / 전체 시도 수; precision = 실제 유지 성공으로 확인된 예측 양성 수 / 예측 양성 수. 픽 가능 면의 AP(평균 정밀도)는 랭킹 점수와 정답 레이블에 의존하며 N·kPa·ms의 물리 오차와 차원이 다르다. B01과 B02의 공식 scoring convention을 그대로 사용할 때는 라이브러리 버전과 평가 파라미터를 고정한다. 근거: https://github.com/graspnet/suctionnetAPI ; https://doi.org/10.1109/ICRA.2018.8460887 . 가속 진공 유지력을 평가하는 독립 공개 경진대회(압력·가속·낙하의 raw 데이터와 동일 평가기 포함): not found.

## 5. 오픈소스·공개 구현: 실제 물리를 계산하는가?

### T01 — Ravens (구현 확인): 기능 대조군이지 진공 물리 모델이 아니다

Andy Zeng 등, Transporter Networks, CoRL 2020; Ravens 공식 저장소 https://github.com/google-research/ravens ; 실제 코드 https://github.com/google-research/ravens/blob/master/ravens/tasks/grippers.py ; https://raw.githubusercontent.com/google-research/ravens/master/LICENSE (Apache 2.0). 코드 다운로드/clone 후 실행. 전체 크기와 실행에 필요한 자산별 권리 not found.

GitHub 플러그인으로 Suction 클래스 원문을 읽음(blob 117407be5ba2834cb6c42019c5c31d1f30193e31). activate()는 접촉 물체를 PyBullet fixed constraint로 묶고, release()는 이를 제거, check_grasp()는 연결된 물체 존재를 확인한다. 팁을 로봇에 붙이는 제약의 maxForce=50 설정은 보이지만 이는 실제 물체의 진공력 캘리브레이션이 아니다. 이 코드에서 압력·누설·표면 마찰을 물리적 유지 실패에 연결하지 않는다. 주석에는 deformables 처리 관련 TODO 및 자세 기준 차이도 명시. 실험적 kPa–N–drop 검증: not found. 재사용 권고: 상태 연결/해제, 작업 스케줄, 충돌 및 대조 정책으로만 사용.

### T02 — Gazebo: DetachableJoint와 구형 ROS vacuum plugin

Gazebo Sim https://github.com/gazebosim/gz-sim (Apache 2.0); DetachableJoint 시스템 https://gazebosim.org/api/sim/9/classgz_1_1sim_1_1systems_1_1DetachableJoint.html . 고정 관절의 attach/detach 신호와 상태를 제공합니다. 연결된 물체의 압력 경계나 미끄럼 계수를 모델링하는 시스템은 아니다. 이 시스템만으로 $p_c$ 감소 시 떨어지는 현상을 검증할 수 없다. 원시 데이터 크기 해당 없음, 패키지 크기 not found.

구형 gazebo_ros_pkgs, ROS2 브랜치의 공개 파일 https://github.com/ros-simulation/gazebo_ros_pkgs/blob/ros2/gazebo_plugins/src/gazebo_ros_vacuum_gripper.cpp ; Kentaro Wada 초기 작성, OSRF 2019 저작권 Apache 2.0. 소스 검사: 주변 모델/링크를 거리 임계 max_distance_로 검색하고 AddForce 호출에 정규화 방향벡터를 전달한다. 이 구현 자체에는 부품별 $A_{\rm eff}$, 실제 공동 압력, 누설 및 Coulomb 경계가 없다. 주변 거리 기반의 grasping 상태를 실제 밀봉 판정으로 사용할 수 없다. Classic 지원 종료, 저장소는 2025-07-10 archive, https://github.com/ros-simulation/gazebo_ros_pkgs ; Gazebo Fortress에 Classic 플러그인을 넣어 발생한 호환성 보고 https://github.com/ros-simulation/gazebo_ros_pkgs/issues/1528 . 구현을 사용할 경우 환경을 고정하고 새 엔진에서는 자체 여유모델의 출력을 연결 이벤트에 전달하도록 설계한다. 구형 코드 복제보다 Gazebo Sim 외부 어댑터 사용을 권고.

### T03 — 물리적 변형/공동 상태 모델의 연구 구현

Jure Hudoklin, Sungwon Seo, Minseok Kang, Haejoon Seong, Anh Tuan Luong, Hyungpil Moon (2022), IEEE RA-L 7(2), 3616–3623, Vacuum Suction Cup Modeling for Evaluation of Sealing and Real-Time Simulation, https://doi.org/10.1109/LRA.2022.3145509 ; https://pure.skku.edu/en/publications/vacuum-suction-cup-modeling-for-evaluation-of-sealing-and-real-ti/ . 접촉 기하·압축·굽힘을 분해하고 곡면의 밀봉 가능성을 계산하여 CoppeliaSim에 실시간 구현했다고 보고한다. 연구실 코드의 다운로드 경로, 라이선스, 재현 패키지, 실측 raw 규모: not found. 따라서 재사용 가능 코드로 확정하지 않고 곡면 및 컵 변형 모듈의 방법론 후보로 등록한다.

Antonin Bernardin, Eulalie Coevoet, Paul G. Kry, Sheldon Andrews, Christian Duriez, Maud Marchal (2022), ACM Transactions on Graphics, Constraint-Based Simulation of Passive Suction Cups, https://doi.org/10.1145/3551889 ; 저자 페이지 https://profs.etsmtl.ca/sandrews/publication/suction_tog2022/ . 접촉·마찰 제약과 공동 압력 제약을 이상기체 관계로 함께 푸는 변형 물체 모델. 형상/하중/미끄러운 면의 거동을 연구했다. 수동 흡착컵 대상이고 능동 이젝터의 명령·펌핑 이력을 바로 검증하는 모델은 아니다. 코드 라이선스, 실제 공개 구현 및 raw 압력/하중 패키지 크기: not found. 공통 엔진의 접촉 변형 확장 참조로만 채택.

### T04 — 벤치마크 평가 코드의 사용 경계

SuctionNet의 API와 Dex-Net의 분석적 wrench/기하 점수, Ravens와 Gazebo의 부착 상태는 각각 다른 추상화 수준이다. 외부 모델의 출력은 다음처럼 의미를 보존한다(제안):

| 도구 출력 | 공통 엔진 내 사용 | 금지하는 대체 |
|---|---|---|
| seal score, wrench score | grasp 후보 선택, 기하 적용영역 | $p_c$, $\mu_s$, $C_l$의 SI 단위 보정 |
| attach/detach 상태 | 이산 이벤트 전달 및 재생 | 실제 slip/detach의 독립 관측 |
| 6D 힘/변위 모델 | 별도 물리 모델 및 회전 확장 검증 | 측정하지 않은 진공 또는 낙하의 정답 |
| vision defect label | 작업 결과/불량 상태 | 비의도적 낙하의 원인과 발생시각 |

출처: https://graspnet.net/suction ; https://berkeleyautomation.github.io/dex-net/ ; https://github.com/google-research/ravens/blob/master/ravens/tasks/grippers.py ; https://gazebosim.org/api/sim/9/classgz_1_1sim_1_1systems_1_1DetachableJoint.html ; https://doi.org/10.1109/TRO.2025.3551197 ; https://www.armbench.com/defects.html .

## 6. (d) 공개 drop/slip 증거의 관측가능성 행렬

| 자료 | 공동 진공 실측 | 실제 운동·힘 | 독립 사건 | 계측 불확도 | raw 위치 |
|---|---|---|---|---|---|
| Rocca 2025 | 데이터 카드 명시 | TCP/F/T 명시 | not found | not found | ZIP 및 NPY 패턴 |
| HARTU 2024 | 설정 단계 기록, 실측 여부 not found | 추의 질량, 광섬유 | 의도 해제만 명시 | not found | Suction cup/test1.h5, test2.h5 |
| Yoo 2023 | 컵과 몸체 센서 명시, 본문 Fig.8(b) 몸체 압력 | 로드셀 | 고정판 분리 및 다른 시험의 slip | SMC 사양만; 교정 not found | Fig.7, Fig.8(b,d) |
| Izumi 2024 | not found | 6축 힘 CSV | 가속 중 낙하 not found | 정격만; 교정 not found | fig6.csv, fig7.csv, fig8a–fig10d.csv |
| Oliva 2024 | not found | 동적 강성 아카이브, 내부 미확인 | not found | not found | 240819_IdentificationVIO_6D.h5 |
| I.AM. 2022 | not found | 정적·동적 하중 기록 목적 | not found | not found | DOI 및 THREDDS |
| GOMP-ST 2022 | 압력 기반 실패 분류 | 실제 급가속 이송 | 낙하 시험 보고, 독립 per-trial 라벨 not found | 통합 not found | 논문 Table 1; raw not found |

행별 출처는 §3의 D01–D07 및 다음 원 URL: https://zenodo.org/records/17572045 ; https://doi.org/10.5281/zenodo.11387093 ; https://www.hartu-project.eu/wp-content/uploads/2024/11/HARTU_D4.1_Assembly_Dataset.pdf ; https://www.biorobotics.snu.ac.kr/_files/ugd/f10924_a3d29b2a60724b938082968a959da5fb.pdf ; https://github.com/BSL-Kyutech/izumi2024design ; https://data.4tu.nl/datasets/4567b5a9-f869-4cc5-af08-39f02feb5bed ; https://doi.org/10.4121/17041043 ; https://arxiv.org/abs/2203.08359 .

결론: 이번에 추가 확인한 공개 그림과 CSV는 부분적인 검증 자산이다. 동일 시험에 요구한 모든 관측을 충족하는 자료가 없어 전체 모델의 실측 정답지 확보를 완료했다고 판정할 수 없다. 특히 압력센서를 사용해 얻은 failure label을 동일 압력 입력의 모델 성능으로 채점하면 독립적인 drop 검증이 아니다.

## 7. (e) 보류 검증 케이스 — 입력 계약, 오차 단위, 사전 합격선

검증 시험의 선택은 이번 조사자의 제안이며 이미 완료된 실험이라고 주장하지 않는다. 동일 원자료를 보고 모델을 수정한 뒤 동일 자료로 독립 검증했다고 보고하지 않는다.

### H1: 실제 공개 CSV 기반 소규모 물리 검증 (법선 압축 반력의 변화)

자료: Izumi & Ikemoto 2024 https://doi.org/10.1007/s10015-023-00935-2 ; https://github.com/BSL-Kyutech/izumi2024design . 학습용 fig6.csv(이번에 열어 구조 확인), 보류 대상 fig7.csv(blob 0ada9045b4177e453a1f42d9eb8205dbe93a9277). 논문의 요약 결과는 공개되어 있어 진정한 prospective blind 검증은 아니다. 보류 파일 수치 자체를 이번 조사에서 읽지 않았다.

- 입력: 50 g 강체판, 수평 흡착면, 중앙 부착, 비교하는 안정 구간에서 수직 가속 0, 의도 해제 전, 진공이 두 안정 구간에서 같다는 가정. $g=9.81$ m/s²(시험 계약값), 초기 판이 지지되는 구간의 부품 중량 전달은 0, 들어 올려 완전히 매달린 구간은 $mg=0.4905$ N. 실제 입력 시간은 실험 수행자의 동작 기록/영상으로 구간 선택. raw에 밸브나 실제 가속 이력이 없다면 구간 정의를 독립 확인하지 못하는 경우 해당 시험은 미결정.
- 예측 관측량: $\hat C_{\rm lifted}-\hat C_{\rm supported}=-0.4905$ N. 센서 $F_z$ 부호가 컵 압축에 대해 어느 쪽인지 학습 데이터와 논문의 정의로 먼저 고정. 공동 압력 변화가 미관측이라 이 값은 같은 진공이라는 가정의 부분 시험이지 결합 모델의 독립 실험값이 아니다.
- 오차: 두 안정 구간 평균 압축력 차이의 signed error 및 absolute error [N]. $\Delta C_{\rm obs}=\bar C_2-\bar C_1$, $e=\Delta\hat C-\Delta C_{\rm obs}$. 구간당 평균의 분모는 해당 구간 유효 샘플 수 $N_1,N_2$이다. 시작·종료 시각 및 제외 기준은 힘 결과를 보기 전에 입력 동작 기록으로 확정.
- 허용오차: 예시로 허용 힘 오차 예산 0.10 N을 사전 가정(문헌의 기준값 아님). 프로젝트가 실제 허용치를 확정하고 센서 불확도 $U_F$를 평가한 경우에만 $|e|+U_F\le0.10$ N 합격. $|e|-U_F>0.10$ N 불합격, 그 외 또는 독립 구간/압력 확인 불가 시 미결정. 본 시험의 센서 교정 $U_F$ not found. 공식 합격 not found.
- 판정 범위: 법선 반력 하중증분만. 누설/마찰/가속 낙하 검증 점수는 부여하지 않는다.

### H2: 실제 동적 자료 보류 — Rocca NPY

기존 보고서 H-M120-Z와 호환하되, 별도 강도·운동 형상 그룹 분할, 불확도·데이터 권리를 적용한다. https://zenodo.org/records/17572045 .

입력 역사 계약: 원시 명령 진공 $u(t)$, 시각 $t$ [s], TCP 위치 [m]·회전, 질량 [kg], 독립 $A_{\rm eff},V,C_l,S_p,\mu_s$, 대기압과 초기 절대압, 필요한 외력/COM. 보류 설정 선택은 파일명 메타데이터만으로 (1) 동일 표면·질량·컵에서 저/중 강도의 직선 운동 그룹으로 보정하고 (2) 고/max 강도의 별형 운동 전체를 보류. 여러 조건이 맞으면 파일명 정렬의 첫 그룹. 파일명 패턴과 명령·측정 채널만 확인; 해당 그룹의 실제 파일명과 입력 수치, 정확한 센서 시간축 및 slip/drop 라벨: not found. 그룹이 없으면 대체 시험을 새로 사전등록하며 이미 본 결과로 선택하지 않는다.

예측 및 검증을 3개로 분리한다.

| 검증 | 모델 입력 | 보류 관측 | 단위와 합격선 |
|---|---|---|---|
| P: 압력 | 실제 명령, 초기 압력, pump/leak 독립 계수 및 체적 | $p_c(t)$ | RMSE, 최대오차 [kPa] |
| T/R: 실측 압력 재생 | 실측 $p_c(t)$, 자세/가속도, 독립 면적/마찰·강성 | F/T, 상대변위·첫 slip | RMSE [N,N m], 자세 [mm,deg], 시각 [ms] |
| D: 결합 예측 | 명령과 실제 운동, 독립 계수, 초기 상태 | 실제 압력 및 독립 영상/상대위치 사건 | 압력·힘 오차, drop 오경보/미검출, 사건 시간 |

예: 불균일 간격에서 압력 RMS 오차를

$$
{\rm RMSE}_{p}=\sqrt{\frac{\sum_{j=1}^N w_j(\hat p_j-p_j)^2}{\sum_{j=1}^N w_j}}
$$

로 정의한다. $w_j$ [s] 시간가중치, $p$ [kPa], $N$ 유효 샘플 수. 서로 다른 길이 시험이 한 결과를 지배하지 않도록 시험별 값과 그룹 평균(분모는 시험 수)을 따로 보고한다. 동일 시간축, 동일 절대/게이지 압력으로 환산하며 sensor delay 보정은 보정 그룹에서 동결한다. 피크를 저역통과시켜 삭제한 다음 모델이 잘 맞는다고 판단하지 않는다.

실제 현장 tolerance 선정(제안): 최소 요구 유지 여유가 $M_{\min}$ [N]일 때 품질/안전 담당자가 예측 오차 예산 $\epsilon_F$ [N]을 먼저 승인하고, 압력에 배정한 몫 $\epsilon_{F,p}$로 $\epsilon_p=\epsilon_{F,p}/A_{\rm eff}$ [Pa]를 정한다. 예를 들어 설명용으로 $A_{\rm eff}=0.001$ m², $\epsilon_{F,p}=2$ N이라면 2 kPa. 이는 공개 자료의 센서 교정으로 확인된 합격선이 아니라 사전 예산 예시다. 면적·가속·마찰·공분산 불확도도 별도 몫을 할당한다. $U_p$ [kPa]를 평가할 수 없으면 합격 미판정. 사건 시간은 요구 위치 오차 및 상대 이동 상한을 먼저 고정하여 $\epsilon_t\le x_{\rm tol}/v_{\rm rel,max}$ [s]의 보수 예산 사용 가능. 실제 현장 $M_{\min},\epsilon_F,x_{\rm tol}$: not found.

### H3: 신규 공개 강성 자료를 이용한 6D 별도 보류

Oliva 등 2024/2025 HDF5: https://data.4tu.nl/datasets/4567b5a9-f869-4cc5-af08-39f02feb5bed ; https://doi.org/10.1109/TRO.2025.3551197 . 제안 분할: 동일 컵에서 관성 구성 하나를 완전 보류하고 나머지 구성만 사용해 대칭 강성 및 감쇠 식별. 원시 HDF5 그룹과 조건표를 먼저 추출해야 한다. 가능한 실제 보류 입력은 부품 질량/관성, TCP 이력, 컵 상태; 압력 이력 확인 불가 시 일정 진공 조건에서만 변형 모델 비교. 출력은 컵 기준 상대 부품 자세. 위치 오차 $e_r=\|\hat{\mathbf r}-\mathbf r\|$ [mm], 회전 오차 $e_\theta=\arccos((\mathrm{tr}(R_{\rm obs}^{T}R_{\rm pred})-1)/2)$ [rad, 도로 환산], 수치 오차 방지 위해 arccos 인자를 [-1,1]에 제한. 보류 각 시험의 pose time history 및 입력 수치 not found.

사전 tolerance는 조립·픽 배치 오차의 허용 예산에서 정하고 모델이 출력해야 할 병진 및 회전의 허용치 각각 지정한다. 논문 초록의 5 mm·3° 결과를 본 모델 합격 기준으로 사후 복사하지 않는다. $U_r,U_\theta$는 추적 시스템 보정·시간 동기·자세 기준에 대한 불확도. 실제 실험의 불확도 및 본 모델 성적 not found.

### H4: 새로운 실험을 요구하는 완전 결합 검증 계약

공개 자료가 누락한 비의도적 낙하와 slip은 별도 안전한 지그에서 측정할 필요가 있다. 위험 시험은 낙하 포획, 작업자 격리 및 자격 있는 안전 검토를 선행한다. https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm .

다음은 모형 검증을 위한 완전히 정의된 **합성 fixture** 입력(실제 장비 운영 지시나 실측값 아님):

| 항목 | 값 |
|---|---|
| $m,A_{\rm eff},\mu_s$ | 0.5 kg, 0.0005 m², 0.4 |
| $p_a,p_c(0),V,C_l$ | 100 kPa abs, 40 kPa abs, $10^{-4}$ m³, $5\times10^{-5}$ m³/s |
| 펌프/밸브 | $u=0$, 고립 누설; 온도·체적 고정 |
| 컵/중력 | 수평면, 법선 위쪽, $g=9.81$ m/s² |
| 실제 가속 입력 | x방향 0–0.2 s: 0; 0.2–0.3 s: 0에서 12 m/s² 선형; 0.3–2 s: 12 m/s², z가속·외력·회전 0 |
| 시간축 | $\Delta t=0.001$ s, $t\in[0,2]$ |

해석 fixture: $H(t)=30e^{-0.5t}$ N, 요구력 고정구간 $D=0.5(9.81+12/0.4)=19.905$ N. $t_\mathrm{slip,risk}=2\ln(30/19.905)\approx0.820$ s (고정 가속 구간 내), 그때 압축력은 양수. 이 합성 케이스에서 slip 위험을 drop으로 분류하면 실패이다. 물리적 이탈이 언제 일어나는지의 실제 정답은 주어지지 않는다. 실제 시험은 이와 같은 명세 구조만 참조하고 안전한 장비 조건에 맞춰 새로 결정한다. 코드 회귀용 제안 허용오차: 압력 최대 0.01 kPa, 사건시각 2 ms; 해석해를 직접 대조. 실제 코드 실행 결과 not found. 물리식 근거 https://www.schmalz.com/en-tr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size .

실물 H4에는 같은 타입의 컵/표면을 대상으로 실제 질량, 독립 면적, 마찰, 누설·펌프맵을 사전 보정하고, 진공·밸브·모션캡처·F/T·독립 영상 라벨을 동기화한다. 사전에 정상 유지/접선 slip/법선 이탈/의도 해제의 기준을 확정한다. pressure-based label은 보조 채널, 독립 영상으로 상대 위치가 허용 범위를 넘어서는 최초 시각을 primary event로 정한다. 장비·안전·제품 요구사항에서 허용오차 및 적절한 반복수를 선정할 것. 이번 조사에 해당 실물 관측: not found.

### 7.5 검증 분모와 계측 불확도

불확도 전파의 기본은 JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E . 독립 작은 오차 및 $h>0$인 구간의 예시:

$$
u^2(H)\simeq A_{\rm eff}^2u^2(\Delta p)+\Delta p^2u^2(A_{\rm eff}),\quad
u^2(M)\simeq u^2(H)+u^2(h)+u^2(T)/\mu_s^2+T^2u^2(\mu_s)/\mu_s^4 .
$$

$u$는 표준불확도, 결과 N². 상관시 공분산 항을 포함. 동기화 오차는 압력/가속도 피크에서 중요하므로 별도 평가. 표시 정확도·분해능·표준편차·확장불확도 $U$를 서로 바꾸지 않는다. $U$가 허용오차보다 크거나 평가 불가하면 unknown. 합격 규칙은 제안이며 법적 안전 기준이 아니다.

| 지표 | 정의 |
|---|---|
| event signed error | $\hat t_e-t_e$ [ms], 동일 사건이 두 쪽 모두 확인된 시험만 |
| false-safe | 실제 실패 중 모델이 유지 가능이라고 분류한 시험 수 / 실제 실패 시험 수 |
| false-alarm | 실제 유지 중 모델이 실패라고 분류한 시험 수 / 실제 유지 시험 수 |
| UNKNOWN | 적용범위 밖 또는 계측 결측의 시험 수 / 전체 시도 |
| 유지 성공률 | 의도 해제 지점까지 유지한 성공 수 / 전체 pick 시도(초기 실패 포함, 별도 표기) |

분모가 0이면 지표 undefined. 실패 또는 unknown을 제외해 정확도를 부풀리지 않는다. 독립 Bernoulli 반복 시험에서 실패 0회이면 단측 95% 상한 $1-0.05^{1/n}$ ($n$ 전체 시험 수); 반복의 독립성·조건 동일성이 실제로 성립하는지 별도 확인. 이는 확률모형에서 유도한 예시이며 어떤 데이터의 독립성도 가정하지 않는다. 원래 논문의 GOMP-ST 시험 분모 비교 https://arxiv.org/abs/2203.08359 ; JCGM 불확도 https://doi.org/10.59161/JCGM100-2008E .

## 8. 공통 엔진에 등록하는 자료 구조·라이선스 처리 및 조사 한계

제안: dataset_id, source_url, author, year, venue, version, license_scope, raw_path, raw_hash, byte_size, trial_id, condition_group, channel_schema, units, frame, timebase, calibration, uncertainty, label_provenance, holdout_rule, admissible_use, validity_range, known_defect, missing_evidence를 evidence 레코드에 저장한다. 재현 코드의 라이선스와 데이터 라이선스, 논문 라이선스는 분리한다. 실제 4TU는 NC-SA, Rocca는 CC BY, Ravens/Gazebo는 Apache 2.0, Dex-Net에는 비영리 조항이 있으므로 라이선스를 단순 open/closed boolean으로 저장하지 않는다. 근거: https://data.4tu.nl/datasets/4567b5a9-f869-4cc5-af08-39f02feb5bed ; https://zenodo.org/records/17572045 ; https://github.com/google-research/ravens/blob/master/LICENSE ; https://github.com/gazebosim/gz-sim ; https://github.com/BerkeleyAutomation/dex-net/blob/master/LICENSE .

실험 검증의 최소 실행 순서는 (1) 허용 권리의 원본 파일 획득 및 해시 저장, (2) 채널 스키마/시간축/단위 검수, (3) raw 필드 및 결측 감사, (4) 독립 캘리브레이션/보류 분리, (5) 사전 tolerance 고정, (6) 실제 실행 및 실패/미결정 포함 결과 대장 작성. 대용량 자료는 코드 저장소에 무조건 복사하지 않고 원본 링크 및 검수 manifest를 남긴다. 상업 통합 전에는 권리 확인; 권리 미확인인 CSV는 원본 링크만 관리하는 제안이다.

공정별 적용 예: 배터리 파우치와 유연 박판은 변형 및 제품 손상 한계, 금속 가공 유막은 접선마찰 및 누설, 코팅 면은 표면 손상과 이염, 조립 부품은 질량중심 편심과 충돌 등을 별도로 검증해야 한다. 해당 각 산업 제품별 검증된 계수/손상 허용치: not found. 기존 최소 모델로 검증되지 않은 물리와 품질을 임의 판정하지 않는다.

조사 한계(명시): GitHub 일반 조사 원문은 확인했고 Izumi fig6.csv 원시 구조 및 행수와 공개 코드 일부를 직접 읽었다. HARTU 공식 PDF p.12–13 화면은 확인했다. 그러나 HARTU Zenodo, 4TU 2022 원시 파일/2024 README 및 OPeNDAP, Oliva 논문 전문, Yoo 그림 렌더링은 접근 실패 또는 제한이 있었다. Rocca 2.3 GB와 TU/e 8.22 GB 원시 파일은 다운로드하거나 실행하지 않았다. raw 압력 이력과 독립 낙하 라벨 및 교정성적서가 함께 포함된 자료, 실제 축약 모델 독립 예측 오차, 범용 계수와 산업별 검증 운영 한계는 not found. 공개 코드 역시 실제 설치·실행 검증이 이루어지지 않았다. 숫자 예시는 모두 합성 또는 명시된 문헌 관측값으로 표시했다. 제안한 모델·분할·허용오차는 아직 프로젝트 소유자가 승인한 설계값이 아니다.

## 9. 이 관점이 TAKT M120에 바꾸는 것 — 최종 권고와 근거 URL

| 변경 권고 | 채택할 자료/근거 URL |
|---|---|
| 압력·힘·변형·실제 낙하의 성적을 분리; 한 벤치마크로 전부 합격 처리 금지 | https://zenodo.org/records/17572045 ; https://doi.org/10.1007/s10015-023-00935-2 ; https://doi.org/10.1109/TRO.2025.3551197 |
| 최소 모델의 법선 반력 증분 검증을 CSV부터 시작, 압력 결측은 명시 | https://github.com/BSL-Kyutech/izumi2024design ; https://raw.githubusercontent.com/BSL-Kyutech/izumi2024design/main/fig6.csv ; https://doi.org/10.1007/s10015-023-00935-2 |
| 회전·편심·동적 상대 자세의 별도 6D 검증 자산 추가 | https://data.4tu.nl/datasets/4567b5a9-f869-4cc5-af08-39f02feb5bed ; https://doi.org/10.1109/TRO.2025.3551197 ; https://doi.org/10.4121/17041043 |
| 진공 단계/질량 조건의 독립 실험 후보 등록, 의도 해제는 낙하와 분리 | https://doi.org/10.5281/zenodo.11387093 ; https://www.hartu-project.eu/wp-content/uploads/2024/11/HARTU_D4.1_Assembly_Dataset.pdf ; https://doi.org/10.4121/20536569 |
| 변형·슬립·이탈의 적용영역 제한과 센서 정확도/반복성/불확도 분리 | https://www.biorobotics.snu.ac.kr/_files/ugd/f10924_a3d29b2a60724b938082968a959da5fb.pdf ; https://content2.smcetech.com/pdf/ZSE30A_ISE30A.pdf ; https://doi.org/10.59161/JCGM100-2008E |
| 질량·표면·운동 형상 보류와 명령/실측 진공 재생 구분; 완전 drop 검증 not found 유지 | https://zenodo.org/records/17572045 ; https://sites.google.com/view/gomp-st ; https://arxiv.org/abs/2203.08359 |
| 기하 후보 선택·비전 및 작업 결과 벤치마크는 보조 점수만 | https://graspnet.net/suction ; https://berkeleyautomation.github.io/dex-net/ ; https://3dvision.princeton.edu/projects/2017/arc/ ; https://www.armbench.com/defects.html ; https://github.com/EmbodiedLogiX/Grasp-data |
| Ravens/Gazebo의 부착 기능을 이벤트 어댑터로, 실제 유지력은 별도 모델 | https://github.com/google-research/ravens/blob/master/ravens/tasks/grippers.py ; https://gazebosim.org/api/sim/9/classgz_1_1sim_1_1systems_1_1DetachableJoint.html ; https://github.com/ros-simulation/gazebo_ros_pkgs/blob/ros2/gazebo_plugins/src/gazebo_ros_vacuum_gripper.cpp |
| 변형 및 압력 공동의 차상위 모델은 공개 구현/실험 재현 확인 뒤 채택 | https://doi.org/10.1109/LRA.2022.3145509 ; https://doi.org/10.1145/3551889 |
| 공개 열람, 재배포, 상업 이용 및 실제 라이선스 파일을 독립 기록 | https://data.4tu.nl/datasets/4567b5a9-f869-4cc5-af08-39f02feb5bed ; https://github.com/BerkeleyAutomation/dex-net/blob/master/LICENSE ; https://graspnet.net/suction ; https://zenodo.org/records/17572045 |
| 사전 합격선 및 보류 조건 동결, 미결정을 실패·성공과 분리하고 안전 실험을 별도 수행 | https://doi.org/10.59161/JCGM100-2008E ; https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm ; https://www.schmalz.com/en-tr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup |
