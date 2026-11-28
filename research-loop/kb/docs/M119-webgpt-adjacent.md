---
id: M119-webgpt-adjacent
question_id: M119
domain: manufacturing-processes
source: webgpt-adjacent
title: 갠트리 동시축 이동과 정착 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_GANTRY 행의 공정 모델·실측 연결 한계
---
# M119 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M119 보완 연구 보고서 — 갠트리 이송의 목표 위치 안정화 시간: 이웃 분야의 모델 전이와 2021–2026년 동향

조사일: 2026-11-29. 일반 채팅에서 직접 웹 검색 및 원문 확인. Deep Research 미사용.

기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M119/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob SHA f64cfa6a6425debe10a2fe62bb3719a95a459ef2). 기존 보고서의 Ruckig, Park의 기판 이송, García-Herreros의 양단 구동, Han의 HIL, RoboLoc-G, Modelica/FMI 및 기본 2차 진동식은 다시 조사 목록을 나열하지 않는다. 이 보고서는 기존 권고를 검토하는 데 필요한 **다른 분야의 방법과 새 근거**, 특히 2021–2026년에 발표된 실험 및 공개 데이터에 집중한다. ISO 등 정의를 맞추는 데 필요한 공통 참조만 제한적으로 재사용한다.

## 0. 요약: 다른 산업에서 가져올 것은 계수가 아니라 모델 구조와 시험 설계다

**권고: 동일한 갠트리 운동학·진동 모형을 유지하되, 장비 전체의 상수 하나를 쓰는 대신 적재 상태와 위치에 따라 바뀌는 모달 계수 지도, 제어기 버전별 상태, 계측 불확도를 반영한 방출 판정 및 보류 시험을 추가한다.**

- [확립된 원리/전이 제안] 공작기계는 위치별 충격 시험에서 얻은 FRF를 보간하여 작업공간 전체의 동특성을 예측한다. 모드 대응이 어긋나거나 주파수 피크가 크게 이동할 경우 직접 FRF 보간이 오히려 잘못된 응답을 만들 수 있다. Wilck, Wirtz, Biermann & Wiederkehr(2022, 온라인 2021), Production Engineering 16, 135–144. https://link.springer.com/article/10.1007/s11740-021-01072-0
- [해당 연구에서 확인] 고속 포장·식품용 pick-and-place 병렬로봇 연구는 평균 잔류 진동의 최소화 대신 최악 조건의 진동 최소화를 택했을 때 전체 작업공간에 대한 더 균형적인 결과를 보고했다. 하지만 성형기의 시간 지연도 존재한다. Shan, Li, Liu & Huang(2022), Chinese Journal of Mechanical Engineering 35, 16. https://link.springer.com/article/10.1186/s10033-022-00679-3
- [새 공개 자료] RMPD(2026)는 ABB 산업용 로봇의 적재 이동에서 제어기 명령과 외부 레이저 추적기의 TCP 시간열을 공개한다. 총 말단 하중 12–22 kg, 31,025 궤적이다. 기존 조사에 없었던 자료이며 입력·출력 스키마와 하중별 보류 시험을 설계하는 데 매우 유용하다. 단 실제 갠트리가 아니며 충분한 정지 구간과 시간 동기 불확도를 먼저 확인해야 한다. Barros, Appel & Kuhlenkötter(2026), Zenodo. https://zenodo.org/records/18549433 ; 관련 논문 Barros, Appel, Thomas & Kuhlenkötter(2026), International Journal of Advanced Manufacturing Technology 145, 4201–4221. https://link.springer.com/article/10.1007/s00170-026-18597-2
- [새 공개 자료] 2026년 Stuttgart 공작기계 실험은 식별용 sweep과 별도의 단축·다축 추종, 강건성 시험을 분리해 공개했다. 이 분리 자체가 우리 물리 모델 검증의 좋은 참고 사례다. Xu(2026), DaRUS; Xu, Horsch, Hinze & Verl(2026), RAM 2026, ACM, pp.44–50. https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-6114 ; https://doi.org/10.1145/3808871.3808873
- [미확립] 각 갠트리에 공통으로 쓸 수 있는 감쇠비·강성·최대 적재 가속도의 신뢰할 만한 산업 전체 범위, 동일 장비에 대한 독립 계수/모든 하중·스팬/시간 동기 교정/정지 후 실부품 위치 오차의 완전한 공개 검증 자료: **not found**. 이웃 분야의 수치로 공장 설비를 인증하지 않는다.

이번 보고서의 신규 결론은 세 가지다. 첫째, 형상·하중·제어 설정을 계수 지도에 연결하되 검증된 영역과 영역 밖을 표시한다. 둘째, 최단 이동시간과 최단 공정 준비시간은 최적화 목표를 달리해야 한다. 셋째, 실부품 변위 오차·명령 추종 오차·가속도·동기 오차는 별개 관측량이며 자료의 용도가 달라야 한다.

가정: 기본 장비는 고정 파지한 직교 갠트리이며 초기·목표 상태의 공정상 기준점과 명령 궤적을 알 수 있다고 가정한다. 이송 중 부품의 질량과 재질은 일정하며 접촉 조립, 그립 슬립, 유체의 자유표면, 충돌은 별도 공정/실패 상태다. 크레인 매달림은 다른 모델 클래스다. 본문에서 [확립]은 수학·표준 또는 확인된 물리 원리, [실험]은 특정 연구 조건의 결과, [관행/권고]는 해당 응용 방법 또는 TAKT의 설계 제안, [미확립]은 일반화가 확인되지 않은 주장으로 구분한다. 예시 수치는 시험 설계를 위한 가정 또는 직접 계산이며 문헌의 범용 사양이 아니다.

## 1. (a) 공정 경계 — 조립, 정밀 가공, 물류의 서로 다른 완료 의미

이 보고서에서는 작업 상태를 pick 확보 → move → 목표 위치 정착 후보 → 확인 대기 → release permitted로 나눈다. 사용자 공정에서 실제로 필요한 위치는 다음 조립/검사/코팅의 기준점이며, 모터 엔코더 또는 로봇 명령이 완료됐다는 사실만으로 방출하지 않는다. 이는 기존 ISO 9283의 안정화 개념과 최근 외부 TCP 측정 자료를 공장 상태 기계에 연결하는 제안이다. https://www.iso.org/standard/22244.html ; https://link.springer.com/article/10.1007/s00170-026-18597-2

### 1.1 각 분야에서 전이할 관측 경계

| 이웃 분야 | 관측량과 제어 문제 | 갠트리에 전이 | 전이하면 안 되는 것 |
|---|---|---|---|
| 고속 포장·식품·제약 pick-and-place | 조인트/말단의 가속 진동, 위치에 따라 달라지는 유연모드 | 제품군과 작업공간에 따른 모드 지도, 최악 조건 설계 | 가속도 감소율을 위치 안정화 시간 감소율로 바꾸기. https://link.springer.com/article/10.1186/s10033-022-00679-3 |
| 5축 공작기계 | 실제 공구점의 FRF와 공구 위치별 모달 변화 | CAD의 레일·돌출·스팬과 실측 FRF의 연결, 보간 보류 검증 | 절삭 채터의 안정 절입깊이, kHz 모드를 이송 장비의 계수로 복사. https://link.springer.com/article/10.1007/s11740-021-01072-0 |
| 웨이퍼/레티클 노광 스테이지 | 두 플랫폼의 상대 추종·동기 오차, 반복 동작 학습 | 반복 레시피 상태, 공통/차동 출력의 분리 | 나노미터급 사양을 배터리 핸들링에 강제. https://doi.org/10.1109/TIE.2022.3142428 |
| 미세 조립·나노 계측 | 긴 이동(coarse)과 정밀 조정(fine) 분리 | 두 액추에이터가 실제로 있는 경우 두 단계 모델 및 스위칭 | 압전 히스테리시스 계수를 벨트/볼스크루에 적용. https://link.springer.com/article/10.1007/s12541-024-00990-0 |
| 항만·제철 크레인 | 주행/횡행 위치와 현수 하중 각도 동시 제한 | 별도 suspended_load 모델, 반송점과 하중점 분리 | 고정 그리퍼의 굽힘진동을 로프 길이만으로 추정. https://doi.org/10.1177/00202940241228450 ; https://doi.org/10.1016/j.autcon.2023.104963 |
| 로봇 데이터 기반 성능 예측 | 동일 장비의 과거 TCP 오차와 유사 궤적 검색 | 검증 이력·계측 데이터 저장 구조, 적용 범위 검출 | 평균 경로오차를 절대 정착 오차나 시간으로 대체. https://link.springer.com/article/10.1007/s00170-026-18597-2 |

### 1.2 계측 및 입력 계약의 추가 항목

| 필드 | 기호 [단위] | 어떻게 계측하는가(권고) 및 근거 |
|---|---|---|
| 순수 제품 질량과 말단 총 적재 질량 | m_p, m_e [kg] | 교정 저울로 제품과 그리퍼/캐리어/센서 부착물 따로 측정. 제조사 정격 kg와 실험에 사용한 kg를 별도 저장. RMPD의 12–22 kg는 전체 말단 하중으로 명시되어 있다. https://link.springer.com/article/10.1007/s00170-026-18597-2 |
| 무게중심·회전관성 | r_c [m], J_c [kg·m²] | CAD 질량 속성과 계측 저울/관성 시험을 결합. 센서 마운트 및 편하중의 위치를 모델 입력으로 유지. ISO 하중 조건은 원래 기준으로 사용한다. https://www.iso.org/standard/22244.html |
| 기계적 스팬과 이동 상태 | L [m], x_c,z_ext [m] | L은 양 가이드의 중심거리/지지 거리. x_c는 가로보 상에서 하중 위치, z_ext는 수직 돌출량. 스팬과 최대 이동거리, 공작물 길이를 별개로 실측·CAD에서 추출. 5축 공구점의 위치별 측정 방법을 전이. https://link.springer.com/article/10.1007/s11740-021-01072-0 |
| 실제 축 및 명령 | q_ref,q_b [m], v_b [m/s], a_b [m/s²], j_ref [m/s³] | 각 축의 명령·엔코더 시간열과 제어기 한계 설정을 기록. 가속도계 또는 엔코더 미분에서 얻는 가속도의 센서 위치와 필터 명시. RMPD의 말단 가속도는 위치 회귀로 계산된 값이므로 별도 센서와 동일하지 않다. https://link.springer.com/article/10.1007/s00170-026-18597-2 |
| 실부품 기준점과 목표 | p(t),p_* [m] | 외부 변위계/레이저 추적기, 또는 적절한 영상 계측으로 측정; 공정 도면 좌표계에 연결. 회전 측정이 가능하면 tool-to-part 오프셋까지 기록. https://link.springer.com/article/10.1007/s00170-026-18597-2 |
| 공정 허용오차와 유지시간 | ε_i [m], ε_θ [rad], H [s] | 제품/조립 도면과 공정 interlock에서 사전 결정. 로봇 업체의 repeatability 및 percent settling band와 다른 속성이다. https://www.iso.org/standard/22244.html ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| 제어기 이력 | controller_id, firmware_id, learning_iteration, profile_id | 동일 적재·속도라도 입력 성형, fine-stage, 피드백 게인 변경에 따라 응답이 다르므로 물리 파라미터와 함께 식별한다. https://link.springer.com/article/10.1007/s12541-024-00990-0 ; https://doi.org/10.1109/TIE.2022.3142428 |
| 실제 전력 | P_el [W], E_el [J] | 드라이브/장비 전력계로 입력 전력 시간열과 유효 기계적 동작을 동기 기록. 정지 유지, 회생의 부호, 보조 전력을 구분한다. 실제 이동 제어 연구의 전류 관측은 참고만 한다. Yang & Ahn(2024), Journal of the Korean Society for Precision Engineering 41(11), 875–880. https://doi.org/10.7736/JKSPE.024.085 |

기계 축의 목표 좌표와 부품점의 기하학적 오차를 연결하는 추가 식(작은 각도, 직접 유도):

$$
\mathbf p(t)=\mathbf p_{\rm carriage}(t)+R(\boldsymbol\theta(t))\mathbf r+\mathbf d_{\rm flex}(t),
\quad
\delta\mathbf p\simeq\delta\mathbf p_{\rm carriage}+\delta\boldsymbol\theta\times\mathbf r+\delta\mathbf d_{\rm flex}.
$$

R은 회전행렬(무차원), r [m]은 캐리지 기준에서 부품점까지의 오프셋, θ [rad]는 회전, d_flex [m]는 탄성변위. 예시(계산값): r=0.5 m, 수직인 회전오차 0.2 mrad일 때 회전에 의한 부품점 오차가 약 0.10 mm다. 동일 선형 축 오차에서도 긴 캐리어와 짧은 캐리어의 실제 부품 오차가 달라질 수 있다는 기하학적 이유다. 외부 TCP 위치·자세를 모두 수집하는 자료의 측정 경계와 맞춘 제안. https://link.springer.com/article/10.1007/s00170-026-18597-2

전력 관측의 기본 변환(정의 및 뉴턴 역학에서 유도): E_el=∫P_el dt, E_mech=∫F·v dt; F [N], v [m/s], P [W], E [J]. 구동기 효율, 정지 유지전력, 회생을 모르는데 E_mech에서 E_el을 동일시하지 않는다. 이동 거리와 전류만으로 실제 부품 위치를 역산할 수 있는 범용 계수: not found. 실측 전류와 별도 위치 제어를 다루는 Yang & Ahn의 선형모터 연구가 두 경계 분리의 근거다. https://jkspe.or.kr/journal/view.php?number=7054

## 2. (b) 제어·진동·운용연구에서 확장할 축약 방정식

### 2.1 동기 운동: 경로 제약과 최소 정착 시간을 같이 최적화

기존 조사에서는 정지-정지 운동학과 S-curve/Ruckig를 설명했다. 이를 반복하지 않고, 다른 제어 분야의 경로 매개화와 운용연구의 목적함수 연결을 제안한다.

Fan, Jia, Zhang, Zou, Du, Liu, Cao & Zhang(2023), Entropy 25(4), 610은 Cartesian 경로와 관절 저크 제한을 함께 만족시키는 비선형 최적화를 연구했다. Huang, Liu, Xia, Mei, Gao & Liang(2023), Robotics and Autonomous Systems 170, 104530은 jerk-bounded TOPP의 sampling 기반 접근을 제안했다. Qian, Yao & Zhang(2025), Actuators 14(6), 272는 시간·저크·연속성 조건을 함께 취급한다. 이들은 경로 최적화에 대한 직접 근거이며 정착 시간 보증은 아니다. https://doi.org/10.3390/e25040610 ; https://doi.org/10.1016/j.robot.2023.104530 ; https://doi.org/10.3390/act14060272

[확립: 체인룰] 경로 위치 q_i(s), s∈[0,1](무차원), i는 축 인덱스. prime은 s에 대한 미분, dot은 실제 시간 [s]에 대한 미분이다.

$$
\dot q_i=q'_i(s)\dot s,\qquad
\ddot q_i=q''_i(s)\dot s^2+q'_i(s)\ddot s,
$$

$$
\dddot q_i=q'''_i(s)\dot s^3+3q''_i(s)\dot s\ddot s+q'_i(s)\dddot s.
$$

q_i는 병진축 [m], v_i [m/s], a_i [m/s²], j_i [m/s³]. 회전축은 m 대신 rad. 직교 직선이라면 q''=q'''=0이고 모든 축이 같은 s(t)를 공유하면 기하학적 직선 동기화가 성립한다. 곡선 경로에서는 곡률 항을 무시할 수 없다. 축별 제한 |v_i|≤V_i, |a_i|≤A_i, |j_i|≤J_i, 추력/토크 한계, 정지 상태 경계와 작업공간 제한을 걸고 T_motion=∫_0^1 ds/ṡ를 최소화한다(단조 증가 경로와 적분 가능한 끝점 전제). 근거: 위 TOPP 연구. https://doi.org/10.3390/e25040610 ; https://doi.org/10.1016/j.robot.2023.104530

[우리 공정 최적화 제안] 순수 모션 최소화 대신 아래의 간단한 후보 비교를 쓴다.

$$
T_{\rm ready}(c,\rho)=T_{\rm motion}(c,\rho)+T_{\rm post}(c,\rho)+H+T_{\rm interlock}(c,\rho)
$$

여기서 c는 궤적·성형·제어 설정 후보, ρ는 하중·형상·위치·온도·제어 버전 등 조건이다. 각 시간은 s. T_motion에는 입력 성형의 명령 종료까지 추가 지연이 포함되어야 한다. T_post는 그 종료 뒤부터 최초로 필요한 유지조건을 충족하기 시작하는 시각까지이며, H는 지속 확인 시간이다. 이미 H를 포함한 측정 안정화 시간을 가져오면 중복하지 않는다. T_interlock은 확인 이후 별도로 순차 소요되는 시간만 계산한다. 병렬로 진행할 수 있는 조작은 별도 이벤트 의존성 그래프에서 처리한다.

생산관리용 비용의 한 예(우리 제안):

$$
J(c)=\lambda_t\,{\mathbb E}[T_{\rm ready}]+\lambda_e\,{\mathbb E}[E_{\rm el}]+\lambda_q\,P(\text{방출 실패}),\qquad
P(T_{\rm ready}>T_{\rm budget})\le \alpha.
$$

λ_t [원/s], λ_e [원/J], λ_q [원/실패 건], T_budget [s], α [무차원]이다. 위험한 조기 방출은 목적함수 가중치로 상쇄하지 말고 별도의 금지 제약으로 유지한다. 확률은 계측 자료 또는 명시적 입력 불확도에서 계산해야 하며 시뮬레이터에 임의로 부여하면 안 된다. 설계 동기: Shan 등의 지연–강건성 절충, Qian 등의 다목적 시간·저크 최적화. https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://doi.org/10.3390/act14060272

반례(직접 만든 계산 예시): 후보 A가 T_motion=0.8 s, T_post=0.7 s이면 1.5 s; 후보 B가 1.0 s, 0.1 s이면 1.1 s. 공통 H와 동일 인터록을 가정하면 B가 0.4 s 더 이르다. 이는 최단 운동의 순위가 뒤집히는 구조 설명이지 문헌에서 계측한 수치는 아니다. Shan 등의 실제 시간 지연 사례가 이런 비교를 요구하는 이유다. https://link.springer.com/article/10.1186/s10033-022-00679-3

### 2.2 공작기계·로봇: 위치/하중에 따라 변하는 modal map

Thomsen, Søe-Knudsen, Balling & Zhang(2021), Mechanism and Machine Theory 155, 104072는 UR5e 로봇의 관성에 따른 여러 모드 변화와 시간가변 성형기를 연구했다. 공개 초록/기관 기록에서 동적 지도를 구축하는 데 72분, 해당 실험에서 잔류 진동 최대 90% 감소라는 보고를 확인했다. 이 값은 해당 저자 결과이며 실제 절대 위치 안정화 시간이나 우리 장비 보증이 아니다. https://doi.org/10.1016/j.mechmachtheory.2020.104072 ; https://pure.au.dk/portal/en/publications/vibration-control-of-industrial-robot-arms-by-multi-mode-time-var/

Wilck 등(2022, 온라인 2021)의 5축 공작기계 실험은 17개 측정 위치에서 총 48개 자세의 충격 응답을 비교했다. 모델화 시 모달 질량에 약 10배 차이가 나타날 수 있는 비유일한 적합 문제, 적은 모드 수에 따른 위상 오차를 보고했다. 핵심은 높은 FRF 피크를 눈으로 잘 맞추는 것과 물리적 계수가 독립적으로 식별되는 것은 다르다는 점이다. https://link.springer.com/article/10.1007/s11740-021-01072-0

[확립: 고정 조건에서 선형화한 역학 / 제안: TAKT 축약 모델] 동일한 물리 좌표에서 정의한 구조 변위 z [m], 기초 가속도 a_b [m/s²], 외력 F [N]에 대해

$$
M(\rho)\ddot z+C(\rho)\dot z+K(\rho)z=-B(\rho)a_b+F,
\qquad K(\rho)\phi_j=\omega_j^2 M(\rho)\phi_j.
$$

M [kg], C [N·s/m], K [N/m], B [kg] (모든 좌표가 병진일 때), ω_j [rad/s], f_j=ω_j/(2π) [Hz], φ_j는 선언한 정규화에 따른 모드 벡터. 회전좌표가 혼합되면 각 항의 단위를 일반화 힘/모멘트에 맞춘다. 자유운동의 고정 계수 고유치 관계로서 적용하며 실제 감쇠 모드의 고유값은 별도로 취급한다.

고정점의 감쇠 모드로 축약한 예:

$$
\ddot z_j+2\zeta_j(\rho)\omega_j(\rho)\dot z_j+\omega_j^2(\rho)z_j
=-\sum_i\Gamma_{ji}(\rho)a_{b,i},\qquad
e_{\rm part}=e_b+b(\rho)+H_o(\rho)z .
$$

z_j [m]로 정규화한 경우 Γ [1], H_o [1], ζ [1], e_b는 캐리지 추종오차 [m], b는 절대 위치 정적 오프셋 [m]. H_o는 모드 출력행렬로서 유지시간 H와 별개다. 선형 모드의 매개화와 적재 상태 모달 지도라는 확장은 Thomsen 및 Wilck 연구의 방식을 적용한 것이다. https://doi.org/10.1016/j.mechmachtheory.2020.104072 ; https://link.springer.com/article/10.1007/s11740-021-01072-0

중요한 제한: 위 독립 모드식은 고정 ρ 또는 검증된 준정적 매개변화에서만 쓰는 근사다. 실제 좌표변환 z=Φ(ρ)η를 연속 시간에 적용하면 z̈=Φη̈+2Φ̇η̇+Φ̈η이므로 모드 기저가 빠르게 바뀌면 추가 항이 발생한다. 모드 전환 시 η만 복사하면 물리적 변위/속도를 불연속적으로 바꿀 수 있다. 준정적 map 후보의 진단지표(직접 유도한 무차원 지표) χ_j=|ω̇_j|/ω_j²와 Δρ 이동 범위를 기록하되 보편적 허용 임계 χ: not found. 조건이 크게 바뀌는 경우 동일 물리 좌표의 결합 모형 또는 검증된 LPV realization을 이용한다. 시간가변 모드라는 직접 연구 동기: https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://doi.org/10.1016/j.mechmachtheory.2020.104072

### 2.3 지도 보간, 모드 추적 및 유효성

Wilck 등의 방법에서 취할 핵심은 측정점 사이의 위치를 계산하되 같은 모드를 대응시킨 뒤 계수를 보간하는 것이다. 우리 모델에서는 ρ 공간 안의 단체(simplex) 꼭짓점 ρ_v에 대한 barycentric weight w_v를 구해 아래처럼 시작한다.

$$
\rho=\sum_v w_v\rho_v,\qquad \sum_v w_v=1,\quad w_v\ge0,\qquad
\vartheta_j(\rho)=\sum_v w_v\vartheta_j(\rho_v)
$$

ϑ_j=(f_j,ζ_j,Γ_j,H_{o,j})의 각 성분은 동일 단위/정규화로 보간한다. 실제 질량, 스팬, 좌표의 서로 다른 단위는 입력 좌표의 스케일 정의에 맞춰 처리한다. mode identity를 맞추지 않은 단순 주파수 정렬은 금지한다. 실측이 충분하면 동일 위치 센서 벡터의 모드 일치도를 계산한다(정의 및 직접 유도):

$$
MAC_{jk}={|\phi_j^* \phi_k|^2\over
(\phi_j^*\phi_j)(\phi_k^*\phi_k)}.
$$

*는 켤레전치, 분모는 두 모드의 제곱 노름 곱, 0≤MAC≤1(코시–슈바르츠 부등식, 동일 센서 좌표와 비영 벡터 전제). 단일 모드 외부 변위계만으로 모든 모드 형상을 구할 수는 없으므로 그 경우 일치도를 미확정으로 기록한다. MAC은 보간 구현 제안이지 Wilck 논문의 특정 MAC 임계값을 인용하는 것이 아니다. https://link.springer.com/article/10.1007/s11740-021-01072-0

최근 공작기계의 진행 방향: Qiu, Zhang, Mao, Liu & Peng(2026), Mechanical Systems and Signal Processing 242, 113650은 CH5120 수직선반을 부분구조로 분해하고 강성행렬의 구조화된 rank 변경으로 고유치/모드형상을 갱신하는 방법을 보고했다. 주파수 변화가 5% 미만인 조건에도 모드형상 변화가 절삭 안정성에 중요할 수 있다고 실험 초록에 명시했다. Wu, Ji, Wang, Zhong, Huang, Huang & Zhu(2026), 같은 학술지 244, 113784는 단일 위치 모달 데이터와 질량 변화 방법의 개선을 다룬다. 이들은 CAD 기반 계산의 연구 후보이며, 공장 스팬별 물리 계수의 실측을 대체할 근거는 아니다. https://doi.org/10.1016/j.ymssp.2025.113650 ; https://doi.org/10.1016/j.ymssp.2025.113784

[구현 권고] 처음에는 교정점 범위 안에서만 선형 보간하고, ρ가 볼록껍질 밖에 있거나 mode identity를 확인하지 못하면 unknown 상태로 한다. 보간 셀을 통째로 제외하는 leave-one-position-out 검증으로 교정 간격의 적절성을 결정한다. 측정점 인근의 위치 오류, FRF 복소응답/위상, 끝단 과도응답을 함께 확인한다. 이 판단 규칙은 Wilck의 여러 보간 방식 비교와 Qiu의 위치별 모드 형상 연구에서 가져온 것이다. https://link.springer.com/article/10.1007/s11740-021-01072-0 ; https://doi.org/10.1016/j.ymssp.2025.113650

### 2.4 고속 포장: 강건 성형의 목적함수

입력 성형을 임펄스 지연의 합으로 구현하는 기존 모델을 확장한다. 안정한 고정 계수 2차 단일모드, 0≤ζ<1, 모드 고유주파수 ω_n [rad/s], 감쇠 α_d=ζω_n [1/s], ω_d=ω_n√(1−ζ²) [rad/s]이다. 성형된 가속도 명령은

$$
a_s(t)=\sum_{\ell=1}^n A_\ell a_r(t-t_\ell),\quad
\sum_\ell A_\ell=1,\quad t_\ell\ge0.
$$

a_s,a_r [m/s²], A_l 무차원, t_l [s], t_n=max t_l. 성형기의 추가 명령 길이는 t_n이다. 단일 선형모드에 단위 충격 입력을 주고 t_n 직후의 복소 잔류 응답을 합한 크기 비의 한 표현(직접 유도, t_n에서 평가한 무성형 충격의 기준 크기 1):

$$
V(\omega_n,\zeta)=\left|\sum_{\ell=1}^n A_\ell e^{(-\zeta\omega_n+\mathrm i\omega_d)(t_n-t_\ell)}\right|.
$$

V 무차원, i=√(−1). 이는 실제 전 구간 arbitrary 궤적의 절대 변위가 아니라 성형기의 모드별 잔류 계수다. 모드별 이득과 입력 스펙트럼을 합쳐 실제 z_j, e_part를 계산해야 한다. 여러 모드와 범위를 대상으로 하는 실험/연구 근거: https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://doi.org/10.1016/j.mechmachtheory.2020.104072

강건 후보 문제(제안):

$$
\min_{A,t_\ell}\left(t_n+\lambda_v\max_{\rho\in\mathcal R,j} V_j(\rho)\right)
$$

λ_v [s], R은 실측·허용된 모드 지도 영역. 실제 공정 최적화는 V뿐 아니라 §2.1의 T_ready와 공정 허용대역을 다시 평가한다. Shan 등(2022)의 무작위 궤적 수치 실험(Fig.3, 1000개)에서 최악 성능을 최소화한 성형기는 평균 잔류 에너지비 4.9%, 평균 성능을 최소화한 성형기는 4.0%였으나, 잔류 에너지비 10% 이하의 빈도는 각각 96.3%와 89.8%였다. 이는 저자의 시뮬레이션 모집단에서의 빈도(분모 1000), 실제 고장확률이 아니다. 해당 논문은 독립 충격 시험과 별도의 실험도 수행했지만 Fig.7은 가속도, Fig.6은 토크이며 위치 오차를 직접 나타내지 않는다. https://link.springer.com/article/10.1186/s10033-022-00679-3

2026년 중국 제조기술 연구의 사례: Chu, Zhang & Guo(2026), Manufacturing Technology & Machine Tool (6), 69–74는 Double-S의 파라미터와 주파수 영역 영점을 연결하여 고정 성형 지연을 줄이는 방향을 연구했다. ER35-1800에서 기존 계획 대비 최대 위치 안정화 시간 45.8%, 최대 오버슈트 64% 감소라는 초록 결과가 있다. 정확한 대역, 하중, 반복 수, 원시 그림을 독립적으로 확인하지 못했으므로 비교 비율은 해당 저자의 보고로만 남긴다. https://1951.mtmt.com.cn/en/article/doi/10.19287/j.mtmt.1005-2402.2026.06.007?viewType=HTML

### 2.5 반도체 노광과 반복 학습 제어: learning state는 숨기지 않는다

Song, Liu, Shen, Li & Tan(2022), IEEE Transactions on Industrial Electronics 69(12), 13428–13438은 웨이퍼/레티클 스테이지의 cross-coupled iterative learning control(ILC)과 적응 학습게인을 다뤘다. 추종오차에 확률적 외란이 섞이는 문제와 반복 과정에서 게인을 조절하는 접근을 논문 초록에서 확인했다. https://doi.org/10.1109/TIE.2022.3142428 ; https://ieeexplore.ieee.org/document/9691260/

[확립된 선형 반복 모델의 대수적 관계 / 아래 식은 일반화한 우리 모델] r [m]은 한 번의 이동 중 목표 시간열, y_k [m]은 k번째 반복의 측정 시간열, u_k [m/s² 또는 N]은 반복 학습 명령, G는 해당 입출력 단위의 lifted plant, d_k [m]는 외란. 반복 간 동일 선형 G 및 r를 가정한다.

$$
y_k=Gu_k+d_k,\quad e_k=r-y_k,\quad u_{k+1}=u_k+L_e e_k,
$$

$$
e_{k+1}=(I-GL_e)e_k+d_k-d_{k+1}.
$$

L_e의 단위는 u/e, GL_e와 I는 무차원. 동일 d이면 수렴 여부는 오차 전이 I−GL_e에 좌우된다. 실제 제어는 필터·비선형·안전 한계를 고려해야 하며 위 식이 논문의 구체 제어기 전체를 재현하는 것은 아니다. 랜덤 외란 차분항은 반복 학습이 모든 오차를 0으로 만들지 못하는 이유다. 근거: https://doi.org/10.1109/TIE.2022.3142428

Kon, van de Wijdeven, Bruijnen, Tóth, Heertjes & Oomen(2023 CDC, pp.3720–3725; 출판 기록 2024-01), IEEE Conference on Decision and Control에서는 LPV feedforward의 scheduling signal과 계수의 관계를 신경망으로 학습하는 방법을 제안했다. 확인한 결과는 LPV 시스템의 수치 시뮬레이션이며 실제 갠트리 적재 정착 시험이 아니다. https://doi.org/10.1109/CDC49753.2023.10383877 ; https://arxiv.org/abs/2309.12722 ; https://research.tue.nl/en/publications/direct-learning-for-parameter-varying-feedforward-control-a-neura/

우리 적용: controller_id, learned_feedforward_version, iteration, recipe_id를 save/restore에 포함한다. 동일 궤적을 반복하는 공정에만 ILC 후보를 두고 하중·경로·조립점 변경 시 새 교정 또는 기존 학습의 유효성 검사를 한다. 학습기 자체를 모든 설비에 구현하는 것보다, 실제 장비가 학습 기능을 쓰는지와 그 상태를 정확히 반영하는 것이 우선이다. 범용 갠트리 ILC 수렴률, 최적 학습게인 범위: not found. https://doi.org/10.1109/TIE.2022.3142428 ; https://doi.org/10.1109/CDC49753.2023.10383877

### 2.6 정밀 미세 조립: coarse/fine 두 물리계

Zarrabi Ekbatani, Zheng, Chen, Nikzad & Man(2024), International Journal of Precision Engineering and Manufacturing 25, 1793–1811은 긴 스트로크와 고정밀 제어를 두 압전 스테이지로 분리했다. 실험 40 μm 계단 참조에서 약 0.7→0.2 s, 620 μm 계단에서 약 0.75→0.25 s의 안정화 시간을 보고한다. 위치는 MicroSense 8810 정전용량 센서, 제어 주기는 1 kHz이다. 조립체의 첫 공진 주파수는 FEM 80.47 Hz, 실제 77.71 Hz(Table 3)로 보고됐다. 정확한 절대 허용대역과 교정 불확도는 확인하지 못했다. https://link.springer.com/article/10.1007/s12541-024-00990-0

[우리 확장 제안] 실제 장비에 미세 조정축이 있는 경우 p=p_coarse+p_fine+b (동일 방향, 동일 좌표계의 직렬 액추에이터에서 [m]), |p_fine|≤S_f [m] 등 fine-stage 스트로크 제약을 포함한다. coarse가 멈춰도 fine의 포화나 진동이 남을 수 있어 공정 준비 여부는 합성 실제 부품점으로 판정한다. 단일 축 기계에 존재하지 않는 조정 자유도를 소프트웨어에서 추가하지 않는다. 압전 장비 수치의 대형 갠트리 전용은 not found. 근거: https://link.springer.com/article/10.1007/s12541-024-00990-0

### 2.7 제철/항만 크레인: 매달린 하중은 별도의 물리 모형

Rehman, Mohamed, Husain, Jaafar, Shaheed & Abbasi(2022), Mechanical Systems and Signal Processing 175, 109106 및 Rehman, Mohamed, Husain, Ramli, Abbasi, Anjum & Shaheed(2023), Automation in Construction 154, 104963은 hoisting/하중 변화에서 adaptive shaper를 연구했다. 후자의 초록은 고유주파수 변화가 최대 100%인 시나리오와 비교 강건 성형기 대비 적어도 50% 개선이라는 저자 결과를 보고한다. 정확한 비교 metric 및 개별 조건의 원시 기록을 독립 확인하지 못했으므로 개선율은 우리 시간 예측의 입력값이 아니다. https://doi.org/10.1016/j.ymssp.2022.109106 ; https://doi.org/10.1016/j.autcon.2023.104963

[확립: 소각도 단진자 방정식에서 직접 유도] 수평 대차 위치 q [m], 로프 길이 l [m], 하중각 θ [rad], g [m/s²], 일정 길이/팽팽한 질량 없는 로프/점질량/작은 각도 가정에서

$$
\ddot\theta+2\zeta_p\omega_p\dot\theta+\omega_p^2\theta=-\ddot q/l,\qquad
\omega_p=\sqrt{g/l},\quad p_x=q+l\sin\theta.
$$

ζ_p 무차원, θ̇ [rad/s], ω_p [rad/s], p_x [m]. 따라서 동적 하중점 오차는 소각도에서 대략 lθ이며 대차 정지와 하중 정지가 별개다. 로프 길이가 시간에 따라 변하는 이상적 평면 진자의 선형화에는 2 l̇/l·θ̇ 항도 생긴다(선형화한 각운동량 방정식에서 직접 유도; 별도 감쇠항은 검증 필요). 큰 각도, 훅과 제품이 별도의 진자로 거동하는 경우 이 식은 불충분하다. Li, Xie & Zhang(2024), Measurement and Control 57(7), 966–980은 실제 3차원 크레인 모형에서 단진자 제어의 한계와 이중진자 연구 필요성을 명시했다. https://doi.org/10.1177/00202940241228450

해당 연구의 Table 1은 m=2 kg, l=0.6 m, x/y 목표 0.8 m, g=9.8 m/s²를 제시한다. 그 조건에서 단진자 무감쇠 이론값은 f_p=√(9.8/0.6)/(2π)≈0.643 Hz(본 보고서 계산, 직접 실측값 아님). 이런 긴 주기의 물리적 흔들림을 고정 파지 갠트리의 구조 모드로 일반화하면 안 된다. 해당 실험 Fig.10에서 실제 대차의 목표 도달이 시뮬레이션보다 x 1.1 s, y 0.6 s 늦었다고 보고했다. 이는 특정 제어기의 도달시각 비교이며 우리의 엄격한 안정화 정의로 재계산한 값이 아니다. https://journals.sagepub.com/doi/full/10.1177/00202940241228450

## 3. (c) 신규 수치 근거, 조건과 유효범위

다음은 새로 찾은 연구의 사례값이다. 서로 다른 물리 계수와 시험 설정을 합쳐 최소–최대 산업 사양을 만들지 않는다. 특히 주파수는 장비 모드, ζ_design은 성형기 설계값, 제어게인은 폐루프 매개변수로 각각 구분한다.

| 문헌/장비/연도·venue | 보고된 수치와 측정 조건 | 전이 가능 범위/금지 사항 | 출처 |
|---|---|---|---|
| Thomsen 등 2021, MMT 155, 104072 | UR5e 동특성 지도 72분 내 구축, 최대 잔류 진동 90% 감소(초록). | 지도 기반 적응 설계만 참고. 직접 ζ, 하중, 불확도 not found. | https://doi.org/10.1016/j.mechmachtheory.2020.104072 |
| Wilck 등 2022, Production Engineering 16, 135–144 | DMG Mori HSC 75 linear; 17개 위치, 48개 자세; B축 +10, 0, −10, −20, −45, −60°를 선정 위치에서 시험; Brüel&Kjær 8202 충격 해머, PCB 352C23 가속도계, 공구 직경 10 mm·돌출 30.4 mm; 연구의 선형 보간 FRF 평가 대역 200–3200 Hz, ML 평가 대역 1000–3000 Hz. | 측정 위치/모드 보간 기법. 평가 대역이 다르므로 오차 비교에 주의; 주파수 대역을 갠트리에 복사 금지. | https://link.springer.com/article/10.1007/s11740-021-01072-0 |
| Shan 등 2022, CJME 35, 16 | 병렬 pick-and-place, 0–1 kg 하중 조건에서의 수치 지도; 감쇠 설계값 0.05–0.1 민감도 조사, 0.075 선택; 충격해머+Simcenter Testlab으로 1차 모드 지도 확인(Fig.5); 가속도계 IEPE MEAS 7131A-0500. 실험에서 이동 약 0.06 s 증가. | ζ 범위는 설계 감도이지 직접 측정한 갠트리 감쇠비가 아니다. 별도 하중별 ζ 계측 신뢰구간 not found. | https://link.springer.com/article/10.1186/s10033-022-00679-3 |
| Li 등 2024, Measurement and Control 57(7), 966–980 | 대차 질량 6 kg, 대차+브리지 10 kg, 현수 하중 2 kg, 케이블 0.6 m, 양 방향 목표 0.8 m; 직교 광학 엔코더로 하중 각도 측정. Table 1, Figs.9–10. | 현수형 모델만. 각도/위치 센서의 교정 불확도 not found. | https://doi.org/10.1177/00202940241228450 |
| Zarrabi Ekbatani 등 2024, IJPEM 25, 1793–1811 | 압전 두 스테이지의 첫 공진 FEM 80.47 Hz, 측정 77.71 Hz(Table 3); 40 μm 및 620 μm 계단 응답, 1 kHz 제어. | 미세조정 단계의 독립 식별/시간 응답. 제품 적재 질량, 스팬, 보편 감쇠비 not found. | https://link.springer.com/article/10.1007/s12541-024-00990-0 |
| Yang & Ahn 2024, JKSPE 41(11), 875–880 | 선형모터 에어베어링 스테이지 stroke 560 mm, 사양 5 m/s, 연속추력 280 N; 주파수 영역 식별·전류 제어. | 이는 설계 장비 사양, 정착 실험의 실제 v,a가 아님. 독립 감쇠 및 실부품 오차 not found. | https://jkspe.or.kr/journal/view.php?number=7054 |
| Qiu 등 2026, MSSP 242, 113650 | CH5120 수직 선반, 부분구조–조립체–전체 모달 시험; 논문 초록에 고유주파수 변화 5% 미만이라도 형상 영향 확인. | CAD 부품 단위 모드 갱신 후보. 이동 장비의 독립 보류 정착 자료 not found. | https://doi.org/10.1016/j.ymssp.2025.113650 |
| Barros 등 2026, IJAMT 145, 4201–4221 | ABB IRB4400, 정격 60 kg와 실측 총 말단하중 12–22 kg 구분; 프로그램 속도 100–3000 mm/s; 외부 tracker 1000 Hz 및 controller 약 475 Hz. | 입력 이력/외부 오차 자료의 스키마와 보류 실험에 유용. 실제 갠트리의 스팬이나 modal coefficient는 아님. | https://link.springer.com/article/10.1007/s00170-026-18597-2 |
| Xu 등 2026, RAM 2026 및 DaRUS | 5축 공작기계 feed-drive 제어 데이터; 인버터 velocity PI Kp=0.035 Nm/(rad/s), Tn=2.6 ms; position P Kp=35 s⁻¹. 저장소 설명의 제어기 설정. | 폐루프 상태 모델의 형식을 참고. 우리 장비의 제어 게인/기계적 감쇠로 복사 금지. | https://doi.org/10.18419/DARUS-6114 ; https://doi.org/10.1145/3808871.3808873 |

### 3.1 스팬·하중과 모드 지도 측정의 경제성

기계 설계를 바꾸면 장비 좌표계, 진동 관측점, 질량 분포가 달라지므로 스팬 L을 단순히 거리의 스케일로만 쓰지 않는다. 초기 제안: 한 장비의 대표 이동 범위에서 작은 하중·큰 하중, 가까운/먼 위치, 최소/최대 Z 돌출의 교정 실험을 사전 계획하고, 중간 적재와 편하중을 전체 보류한다. 전체 factorial 시험 수가 너무 커지면 D-optimal 등 식별 정보량을 비교하는 설계를 후보로 쓰되 모든 미식별 영역을 명시한다. 이 실험법은 본 연구 제안이고 교정점 숫자/최적 간격의 갠트리 보편값은 not found. 실제 위치별 충격 시험과 부분구조 갱신이라는 근거: https://link.springer.com/article/10.1007/s11740-021-01072-0 ; https://doi.org/10.1016/j.ymssp.2025.113650

교정 데이터의 FRF를 실제로 재현하는 저차 모형의 한 방법(정의): G_{pa}(iω)=P_error(iω)/A_base(iω) [s²] 또는 G_{pF}=P_error/F [m/N]. 입력이 가속도냐 외력이냐에 따라 참여계수와 전달함수 단위가 달라진다. 모달 파라미터 식별은 독립 sweep/impact와 다출력 실측으로 수행하고, 고정 편향 b는 별도의 정지/정하중 시험에서 얻는다. 복소 주파수응답의 위상도 함께 검사한다. Wilck에서 사용한 oscillator parameter 보간과 복소 위상 오차의 근거: https://link.springer.com/article/10.1007/s11740-021-01072-0

파라미터 비유일성의 직접 예: 단일 가속도 가진 전달함수에서 m,k,c를 동일한 양수 λ배 하면 k/m과 c/m이 불변이다. 따라서 f,ζ만으로 절대 강성·모달 질량을 동시에 고유하게 결정할 수 없다. 정적 힘–변위 또는 알려진 힘 가진으로 추가 제약을 얻고, Γ 및 H_o의 정규화와 관측점을 기록한다. 이 직접 대수적 결과는 Wilck 논문의 유사 FRF에 다른 질량·감쇠 계수가 적합된 사례와 부합한다. https://link.springer.com/article/10.1007/s11740-021-01072-0

### 3.2 범위 이탈 시 분기표

| 문제 징후 | 모델 실패 위험 및 전환(권고) | 근거 |
|---|---|---|
| 보간 셀 외부, 새로운 그리퍼, 상이한 무게중심 | unknown. 교정점 추가. 계수의 선형 외삽 금지 | https://link.springer.com/article/10.1007/s11740-021-01072-0 |
| 주파수는 비슷하나 부품점 모드 기여가 다름 | 출력 모드형상/잔차로 검증, 여러 모드로 확대 | https://doi.org/10.1016/j.ymssp.2025.113650 |
| 잔류 가속도와 위치가 다른 순위를 보임 | 위치 기준으로 재판정. 가속도만으로 DC 편향 불명 | https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://link.springer.com/article/10.1007/s00170-026-18597-2 |
| 같은 레시피라도 반복 학습상태/제어 게인 변화 | controller state 버전 분리 또는 재식별 | https://doi.org/10.1109/TIE.2022.3142428 |
| 마찰·백래시·온도·속도에 따라 히스테리시스 | 저차 선형 모델 범위 재검토. 비선형 상태/회색상자 시험 | https://www.nonlinearbenchmark.org/benchmarks/industrial-robot |
| 현수 하중, 훅 이중 진자 또는 길이 가변 | 별도 pendulum/hoisting 모델. 고정 그리퍼와 모형을 섞지 않음 | https://doi.org/10.1177/00202940241228450 |
| fine stage 포화, 제어 주기와 센서 대역 변화 | 두 계층의 제어 모델 및 실제 출력 추적 | https://link.springer.com/article/10.1007/s12541-024-00990-0 |
| 형상 기준 범위는 만족해도 공정 허용오차가 더 엄격 | 기존 교정 데이터의 재검증; 불확도보다 작은 허용대역이면 미확정 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |

모드 수, 최대 하중비, 가속도/스팬/감쇠 한계의 구체적 산업 전체 수치: **not found**. 이 표는 해당 모형의 실패 조건과 개별 사례로부터 만든 운영 규칙이다.

## 4. (d) 공개 데이터 및 정지 후 위치 오차 증거

이번 조사에서 중요한 것은 데이터 파일의 유무를 넘어, 그 자료로 우리 목표를 판정할 수 있는가를 구별하는 것이다. 분류를 A(해당 갠트리·실부품·적재 정착·계수와 교정 불확도를 모두 제공), B(다른 플랫폼의 직접 위치 시간열 및 조건 일부), C(그림/다른 물리량 또는 식별 자료)로 정한다. A급 신규 자료는 **not found**. B와 C는 각각의 용도를 붙여 사용한다.

### 4.1 B급 유력 후보: RMPD, 2026년 공개 산업로봇 모션 데이터

Gustavo Barros, Noel Appel & Bernd Kuhlenkötter(2026), RMPD: Robot motion and performance database, Zenodo v1, DOI 10.5281/zenodo.18549433. 메타데이터와 관련 논문의 본문 §3.1–3.2, §5.2 및 그림 설명을 읽었다. 논문: Gustavo Barros, Noel Appel, Felix Thomas & Bernd Kuhlenkötter(2026), Data-driven trajectory performance prediction for industrial robots via multi-modal retrieval, International Journal of Advanced Manufacturing Technology 145, 4201–4221, DOI 10.1007/s00170-026-18597-2, 2026-06-30. https://zenodo.org/records/18549433 ; https://link.springer.com/article/10.1007/s00170-026-18597-2

| 항목 | 공개 메타데이터/논문에서 확인된 내용 |
|---|---|
| 시스템 | ABB IRB4400, IRC5, 말단 전체 하중 12–22 kg(그리퍼·프로브 포함), 작업공간 1.5×2.2×1.6 m |
| 파일 | samples.zip(6개 궤적의 CSV, 약 4 MB), schema_rmpd.sql(약 28.6 kB), rmpd.dump(약 28.1 GB, 복원 DB 약 150 GB), CC BY 4.0 |
| 데이터 규모 | 31,025 궤적, 103,073 세그먼트. 실제 실행 기록이며 합성 증강 없음이라는 저장소 설명 |
| 명령/실측 | 프로그램 속도 100–3000 mm/s; 제어기 약 475 Hz; Leica AT960 외부 TCP 위치/자세 계측 1000 Hz. 직선 및 원호 이동. |
| 계측 성능 | 논문 §3.1의 tracker 정확도 표기 ±15 μm + 6 μm/m. 이는 논문에 인용된 정확도 사양이며 동적 실험 전체의 확대불확도와 동일하지 않음. |
| 시간 동기 | §3.1에서 서로 다른 시계를 recording start에 맞추었다고 명시. 잔존 clock drift 존재. |
| 목표 도달 방식 | controller별 위치·속도 convergence 조건 1%, 5%, 10%, 100% 설정 포함; 이 백분율은 공정의 절대 mm 공차가 아니다. |
| 실제 정지 후 hold 시간 | 공개 설명만으로 개별 궤적이 충분히 목표에서 정지하는지 not found. CSV/DB 선별 필요. |
| 원본 실험 불확도 | 동적 좌표계 교정, 시간 드리프트 수치, 반복별 확대불확도 및 독립 FRF 계수 not found. |

전체 표 근거: https://zenodo.org/records/18549433 ; https://link.springer.com/article/10.1007/s00170-026-18597-2

원시/가공 시간열 위치는 저장소가 설명한 SQL 표를 기준으로 한다. 이 조사에서는 파일을 다운로드하여 내부 데이터를 계산하지 않았으므로 실제 파일 행번호나 trajectory_id를 추측하지 않는다.

| 스키마.테이블 | 내용과 용도 |
|---|---|
| motion.traj_info, motion.traj_metadata | trajectory/session과 segment 관련 정보, 하중과 조건 필드 존재 여부는 실제 스키마 확인 |
| motion.traj_setpoints | 프로그램 목표점(절대 목표 기준) |
| motion.traj_position_cmd, motion.traj_orientation_cmd | 명령 위치와 자세 |
| motion.traj_pose_act_raw, motion.traj_pose_act | 외부 tracker 원좌표 pose, 좌표계 변환 후 pose |
| motion.traj_vel_cmd, motion.traj_accel_cmd | 명령 속도/가속도 |
| motion.traj_vel_act, motion.traj_accel_act | 실제 TCP 위치에서 회귀 계산한 속도/가속도; 독립 구동축 가속도계 자료가 아님 |
| evaluation.ed_evaluation, evaluation.sidtw_evaluation | 각 비교 방법의 점별 편차; 시간 안정화 판정용 실제 시간열 대신 사용하지 않음 |
| evaluation.ed_info, evaluation.sidtw_info | 집계된 위치 오차. orientation 관련 qdtw/gd 표도 제공 |
| samples.zip / schema_rmpd.sql / rmpd.dump | 공개 다운로드 파일명; 그림 2는 계측 설치, 그림 3은 수집 경계, 그림 4는 DB 구조 |

전체 표의 원시 위치 출처: https://zenodo.org/records/18549433 ; https://link.springer.com/article/10.1007/s00170-026-18597-2

**가치**: 원시 외부 pose와 변환 후 pose, 입력 명령과 계산된 가속도, 좌표·세그먼트가 분리된 설계가 있다. 실제 고정 갠트리의 데이터를 이와 유사한 구조로 수집할 수 있다. **제약**: 연속 경로의 세그먼트 경계는 정지 경계가 아닐 수 있으며 회전 관절 로봇의 TCP 가속도를 갠트리 기초가진 입력으로 직접 사용하면 안 된다. 명령 데이터와 외부 위치 시간열의 드리프트는 μm/초 단위의 안정화 비교에 치명적일 수 있다. 실제 드리프트의 불확도 수치 not found. 이 자료의 원시 파일을 직접 읽고 정착 구간을 확인하기 전까지는 **적재 이동 위치시간열 B급 후보, 정착 검증 미완료**다.

### 4.2 B/C급 신규 공작기계 복제 자료 — DaRUS(2026)

Haijia Xu(2026), Replication Data for: Evaluation of Sliding-Mode Position Controllers on Multi-Axis Machine Tools with Compliant Mechanics, DaRUS, V1, 2026-06-09, DOI 10.18419/DARUS-6114. 관련 논문 Haijia Xu, Claudius Horsch, Christoph Hinze & Alexander Verl(2026), RAM 2026, ACM, pp.44–50, DOI 10.1145/3808871.3808873. 공개 저장소의 색인 본문에서 파일 폴더 및 제어기 설정을 확인했다. https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-6114 ; https://www.isw.uni-stuttgart.de/en/institute/team/Xu-00008/ ; https://doi.org/10.1145/3808871.3808873

| 폴더 | 저장소에 명시된 자료 | 우리 사용 제안 |
|---|---|---|
| 01_sysid_freq | velocity sweep | 식별 전용 |
| 02_single_axis_tracking | 단축 시간영역 검증 | 보류 응답 검증 |
| 03_single_axis_prbs | 단축 주파수영역 검증 | 신호 대역 및 모델 잔차 평가 |
| 04_robustness_test | 파라미터 불확도 강건성 | 모델 영역 밖/경계 시험 |
| 05_observer | Kalman filter 검증 | 상태 추정 성능과 실제 계측 구분 |
| 06_multi_axis_tracking | 다축 과도응답 | 한 축의 식별 결과가 다축에서 전이되는지 평가 |

위 파일 위치 및 구분은 저장소 공개 설명: https://doi.org/10.18419/DARUS-6114 ; https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-6114

약 239.8 MB ZIP 공개 설명을 확인했으나 다운로드·압축 해제·샘플 열 검증은 하지 않았다. 실제 제품 하중, 스팬, TCP 외부 위치 오차, 충분한 정지 후 기록, 계측기의 동적 불확도: not found. 따라서 자료 구조는 매우 좋지만 갠트리 적재 방출의 정확도 검증이라고 주장하지 않는다. 이 자료를 검증에 쓸 때 01에서만 식별하고 02/06 전체를 보류하는 패턴을 우선 검토한다.

### 4.3 다른 분야의 공개 응답 그림

| 연구 | 공개 자료의 위치 | 계측/조건 및 한계 |
|---|---|---|
| Zarrabi Ekbatani 등(2024), IJPEM | §4, Figs.16–17: 40 μm staircase 참조 추종과 오차(8.5–14 s 구간); Fig.18: 620 μm step의 단일/이중 스테이지 비교; Table 3 첫 공진 비교 | MicroSense 8810, 1 kHz controller. 실제 장착 스테이지의 출력 시간응답이나 적재 물체의 질량과 갠트리 스팬이 아님. 실험 확대불확도, 원시 CSV, settling band의 상세 정의: not found. https://link.springer.com/article/10.1007/s12541-024-00990-0 |
| Li, Xie & Zhang(2024), Measurement and Control | Table 1, Fig.9 시험기, Fig.10 실험/시뮬레이션 대차 위치·각도 응답 | 실험 2 kg/0.6 m 조건, 직교 optical encoders로 각도. 동적 교정 불확도 및 공개 raw file not found; 논문의 data availability는 저자 요청. https://journals.sagepub.com/doi/full/10.1177/00202940241228450 |
| Shan 등(2022), CJME | Fig.2 하중별 주파수 분포, Fig.5 충격 시험 지도, Fig.6 서보 토크, Fig.7 말단 가속도 시간열 | 가속도계의 동적 교정 불확도 및 실제 부품 절대 변위 시간열 not found. 가속도 감소량을 위치 정착으로 치환 금지. https://link.springer.com/article/10.1186/s10033-022-00679-3 |
| Wilck 등(2022), Production Engineering | Fig.2 측정 FRF, Figs.7–9 보간 결과/오차, Table 3 보간 계수 | 충격해머 및 가속도계, 48 자세. 변위 FRF 모델 검증에만 사용. 운반 후 시간응답이나 전체 실험 불확도 not found. https://link.springer.com/article/10.1007/s11740-021-01072-0 |
| Chu 등(2026), Manufacturing Technology & Machine Tool (6), 69–74 | 출판사 영문 초록의 안정화 시간과 오버슈트 비교 | 실제 그래프 번호/조건·계측 불확도·원시 데이터 not found. 초록의 감소 비율만 확인. https://1951.mtmt.com.cn/en/article/doi/10.19287/j.mtmt.1005-2402.2026.06.007?viewType=HTML |

### 4.4 비선형 시스템 식별의 독립 benchmark

Weigand, Götz, Ulmen & Ruskowski(2022), Dataset and Baseline for an Industrial Robot Identification Benchmark, 6th Workshop on Nonlinear System Identification Benchmarks, Leuven. 2023년 업데이트 설명도 DFKI에서 확인했다. KUKA KR300 R2500 ultra SE, 정격 300 kg, 자체 질량 1120 kg, 도달 2500 mm의 여섯 관절 위치/속도 12 상태 및 마찰/백래시/자세별 관성을 가진 benchmark를 제공한다. 다운로드 원자료와 기준 성능을 별개로 제공한다. 정격 하중을 실험에 장착한 하중으로 해석하지 않는다. https://www.nonlinearbenchmark.org/benchmarks/industrial-robot ; https://doi.org/10.26204/DATA/5 ; https://www.dfki.de/web/forschung/projekte-publikationen/publikation/15661

파일 공개 위치: https://fdm-fallback.uni-kl.de/TUK/FB/MV/WSKL/0001/ (Robot_Identification_Benchmark_With_Raw_Data.rar.zip, Robot_Identification_Benchmark_Without_Raw_Data.rar.zip, Robot_Identification_Benchmark_Videos.rar.zip 등의 공개 색인). 본 조사에서 파일을 해제하지 않았다. 외부 TCP 위치와 실제 적재 정착의 절대 위치 trace, 장착 질량, 교정 불확도: not found. 제어-기구의 비선형 식별 방법과 공개 benchmark 계약 참고용이다.

### 4.5 계측 불확도의 핵심: 동적 정확도, 시간축 및 출력 정의

[확립된 불확도/적합성 개념] JCGM 106:2012, Evaluation of measurement data – The role of measurement uncertainty in conformity assessment는 허용한계와 수락한계 사이 guard band 및 오수락/오거절 위험을 설명한다. §8.3.2, Fig.9. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1773318706539&version=1.18

이동 중 시각 오차 δt의 위치 기여는 테일러 근사에서 δe≈v·δt, 속도 v [m/s], δt [s], δe [m]이다. 속도가 거의 0인 정지 구간이라도 잔류 진동의 위상이 빠르게 바뀌면 그 구간의 실제 ė를 써야 한다. 예시 계산(문헌 성능 보증 아님): v=0.5 m/s이고 δt=1 ms이면 약 0.5 mm의 오차가 가능하다. RMPD 논문이 독립 시계의 잔존 드리프트를 명시했기 때문에 입력과 출력의 시각 교정이 중요하다. https://link.springer.com/article/10.1007/s00170-026-18597-2

공정 측정 허용대역 ε_i와 보호여유 w_i [같은 m 또는 mm], 예측–실측 비교오차 δ_model, 측정 표준 불확도 u_i 및 확대불확도 U_i는 구분한다. 수락 한계를 ε_i−w_i로 줄여 오수락 위험을 관리하는 방법을 적용할 수 있다. w_i=U_i는 하나의 설계 선택이며, 상관된 연속 샘플의 각 95% 구간이 전체 trajectory의 95% 동시 보증이 되는 것은 아니다. 측정 불확도를 추정할 때 교정, 표적 자세, 변환, 시간 동기, 관측 필터와 샘플링 대역을 포함한다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://arxiv.org/abs/2202.13415

분해능, 센서 제조사 정확도 사양, 평균 추종오차, 확대불확도, 절대 위치 정확도, 안정화 시간은 서로 다른 필드다. 이 구분 없이 자료를 결합하지 않는다.

## 5. 최근 통계·기계학습의 전이: 값 하나보다 보류 검증 및 불확도

### 5.1 유사 궤적 기반 검색의 가능성과 한계

Barros 등(2026), IJAMT 145, 4201–4221은 여러 모션 특징을 이용해 가까운 궤적을 찾고, Dynamic Time Warping(DTW)으로 후보 순위를 정교화하는 성능 예측법을 제시했다. 논문 §5.2, Table 3, Fig.9의 500개 별도 질의 궤적 평가에서 평균 TCP 경로오차 예측 MAE는 supervised NN 0.043 mm, embedding retrieval 0.045 mm, DTW 정교화 후 Motion 0.026 mm / Shape 0.023 mm였다. 이는 동일 로봇 데이터에서 평균 경로오차 자체를 예측한 오차로서 정착 시간이나 순간 최대 TCP 오차가 아니다. https://link.springer.com/article/10.1007/s00170-026-18597-2

우리 후보: 물리 모델 출력 S_phys(ρ,u) [s]에 검증된 유사 궤적의 잔차만 가중합해 보정한다.

$$
\widehat T_{\rm post}= \max\left(0,T_{\rm phys}+\sum_{j\in \mathcal N_k}w_j(T_j-T_{{\rm phys},j})\right),\quad
w_j={1/(d_j+\epsilon_d)\over\sum_{\ell\in\mathcal N_k}1/(d_\ell+\epsilon_d)}.
$$

T는 s; d_j, ε_d>0는 정규화된 조건 거리(무차원), k는 이웃 수, w는 합 1의 무차원 가중치. 이는 본 보고서의 선택적 회색상자 모델이며 RMPD 연구가 동일 정착시간 모델을 검증한 것이 아니다. d는 하중·스팬·제어기·입력 궤적 이력 차이를 반영하고, 가까운 이웃이 없으면 예측을 보류한다. 데이터 기반 검색의 범위 의존성은 논문 §6의 한계에도 명시돼 있다. https://link.springer.com/article/10.1007/s00170-026-18597-2

DTW가 만들어 주는 시간 워핑은 모양의 유사성 탐색에는 쓸 수 있지만, 정착시간의 평가에서는 금지한다. 지연된 진동이 워핑으로 앞당겨 정렬되면 시간 오차 자체가 사라질 수 있기 때문이다. 본 연구의 두 평가모드 제안: retrieval용 거리와 physical-clock용 검증오차를 별도 보존한다. 학습/테스트를 세그먼트마다 무작위로 나누는 대신 같은 프로그램, 같은 실험 세션 및 하중 조건의 상관 그룹을 분리한다. 원 논문의 leave-one-out 질의 평가가 곧 새로운 장비, 새로운 공정조건 전부를 보류한 시험이라는 근거는 not found. https://link.springer.com/article/10.1007/s00170-026-18597-2

### 5.2 분포를 가정하지 않는 예측구간의 적용 조건

Barber, Candès, Ramdas & Tibshirani(2023), Annals of Statistics 51(2), 816–845, Conformal prediction beyond exchangeability는 표준 conformal prediction의 교환가능성 가정과 분포 변화/상관 문제를 다루고 가중 분위수의 강건화를 제안한다. https://doi.org/10.1214/23-AOS2276 ; https://arxiv.org/abs/2202.13415

[통계 기법을 전이한 제안] 동결된 예측 모델과 독립적인 calibration move N개에 대해 r_j=T_obs,j−T_pred,j [s]를 계산한다. 순서통계량 r_(k), k=ceil((N+1)(1−α))로 한쪽 상한을 구성한다.

$$
T_{\rm upper}=\max(0,\widehat T_{\rm ready}+r_{(k)}).
$$

α는 허용된 미포함 확률, k>N이면 상한을 무한대로 처리(유한 상한 없음), N은 독립적으로 교환가능한 move/그룹 단위의 calibration 수이지 샘플 수가 아니다. exchangeability와 동결된 모델 등 필요한 조건에서의 한계적(marginal) 예측구간이며 특정 장비·하중에 대한 조건부 1−α 보증이 아니다. 정착이 관찰창 안에 끝나지 않는 검열 자료는 이 간단한 순서통계량에 유한 숫자로 대체하지 않는다. 위 보정식은 conformal 원리의 일측 적용 제안이다. https://doi.org/10.1214/23-AOS2276 ; https://arxiv.org/abs/2202.13415

열화/온도/제어기 수정, 제품군 전환 때문에 잔차 분포가 바뀌면 재교정 또는 적용 중지. 가중법도 분포변화의 정도에 대한 조건 없이 모든 상황에서 보증할 수 있는 것은 아니다. 데이터를 수집하면서 동시에 모델을 계속 바꾸고 같은 데이터로 성능을 발표하지 않는다. 범용 갠트리에서 검증된 conformal 정착구간 및 위험수준: not found.

### 5.3 조기 방출의 운용연구 위험 측정

본 보고서가 제안하는 가장 중요한 지표는 조기 방출이다.

$$
p_{\rm early,obs}={\sum_{j=1}^n\mathbb I(\widehat t_{\rm release,j}<t_{\rm release,obs,j})\over n}
$$

t_release는 모두 동일한 목표대역, 유지시간, 물리 시각으로 평가한 s 단위. n은 관측이 충분하고 판정 가능한 move 수; 분모에서 미확정/검열을 별도 보고한다. 지연 방출의 s 단위 크기도 별도 기록한다. 예시(독립 동일 베르누이 시험, 수학적 직접 유도): n회에서 실패 0이면 P(0 failures|p)=(1−p)^n, 단측 1−α 정확 상한은 1−α^(1/n)이다. 30회의 0 실패도 α=0.05에서 상한 약 9.5%이며 0 위험 보증이 아니다. 같은 작업 이력에서 반복한 이동이 독립이 아니면 이 수치를 그대로 사용할 수 없다. 계측 적합성의 오수락 위험과 통계적 보정의 근거: https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.1214/23-AOS2276

## 6. (e) 신규 보류 검증 설계: 실제 갠트리 실험 + 이웃 benchmark

### 6.1 M119-AH1 — 기존 H1을 반복하지 않고 위치/하중 보간을 보류한다

기존 보고서는 단일 정지-정지 5차 참조 사례 H1을 제안했다. 이 보고서에서는 새 가설(지도 기반 모델의 전이, 모드 전환과 후단 위치 오차)을 검증하는 **중간 적재·편심 위치·동기축 held-out 실험 AH1**을 제안한다. 모든 아래 숫자는 가상의 사전 시험 설계 예시로서 장비 사양이 아니며 실제 정격 및 도면을 확인하여 결과 열람 전에 바꿔 동결해야 한다.

| 구분 | 명시적 입력 및 규약 |
|---|---|
| 조건 그룹 | 가상 스팬 L=1.2 m의 동일 장비, 같은 그리퍼와 제어 버전. 학습 모달 시험: 말단 총 적재 m_e=2,6 kg; 가로보 좌표 x_c=0.20,0.80 m; Z 돌출 0.10,0.25 m. 이 꼭짓점 조건에서 독립 충격/sweep 및 정적 부품점 처짐 측정. |
| 보류 조건 | m_e=4 kg, 목표에서 x_c=0.55 m, z_ext=0.18 m. 해당 적재/위치 조합의 모드 자료와 모든 정상 이동 응답을 보류. CG 편심을 실제 도구 기준으로 별도 측정. 보류 조건은 지도 안쪽이며 알려진 기하·질량이 입력이다. |
| 이송 축 | x: 0.15→0.55 m; y: 0.10→0.30 m; z: 0.18 m 고정. 두 축 동시 이동, 초기 정지. |
| 참조 입력 이력 | t<0에서 1 s 이상 초기 위치 유지; 0≤t≤T=1.4 s에서 아래 7차 동기 궤적; t>1.4 s에서 최종 목표 고정, 예시 8 s 추가 기록. 실제 장비가 이를 안전하게 수행할 수 있는지 사전 검토. |
| 명령과 실제 입력 | 운동학 예측은 계획 명령만 사용. 구조 응답 독립 시험은 캐리지/각 축의 별도 엔코더와 교정 가속도계로 측정한 기초 입력을 재생한다. 외부 부품 위치로부터 가속도를 계산하여 같은 출력의 모델 입력으로 쓰는 순환 검증 금지. |
| 독립 출력 | 외부 부품점 x/y/z의 p(t)와 yaw(필요 시), 절대 목표 e_i(t) [mm], 모터 양단 차동오차 [mm], T_post/T_ready [s], 최대 절대 오차 [mm], 검열 여부. |
| 데이터 취득 | 예시 1 kHz 공통 타임베이스 및 외부 변위 교정. 식별된 모드/센서 대역을 기준으로 데이터 취득율과 내부 스텝을 결과 보기 전에 확정. |
| 반복과 보류 | 예시 30회(동일 레시피의 반복이라는 점 명시), 별도 날짜/방향 블록, 고정된 학습/보류 배정. 예시 반복수는 0.1% 위험을 인증할 근거가 아님. |

시험 설계 근거: 위치/하중 분리와 충격 시험은 Wilck 및 Shan, 외부 TCP와 하중의 계측 경계는 RMPD, acceptance guard band는 JCGM 106을 참고. https://link.springer.com/article/10.1007/s11740-021-01072-0 ; https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://link.springer.com/article/10.1007/s00170-026-18597-2 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

참조 궤적(직접 제안한 7차 다항식):

$$
\tau=t/T,\quad s(\tau)=35\tau^4-84\tau^5+70\tau^6-20\tau^7,\quad
q_r=q_0+\Delta q\,s(\tau).
$$

Δq=(0.40,0.20,0) m. s는 무차원, 양 끝점에서 ṡ,s̈,s⃛=0. 0≤τ≤1에 대해

$$
v_i={\Delta q_i\over T}\,140\tau^3(1-\tau)^3,\quad
a_i={\Delta q_i\over T^2}\,420\tau^2(1-\tau)^2(1-2\tau),
$$

$$
j_i={\Delta q_i\over T^3}\,840\tau(1-\tau)(1-5\tau+5\tau^2).
$$

v_i [m/s], a_i [m/s²], j_i [m/s³]. 구간 밖에서는 이 도함수들을 0으로 둔다. 직접 미분한 피크 속도 2.1875 D_i/T, 최대 절대 가속도 (16.8/√5)D_i/T², 최대 절대 저크 52.5 D_i/T³. 예시 x축에서 각각 0.625 m/s, 약 1.533 m/s², 약 7.65 m/s³; y는 절반이다. 이는 실제 장비 측정값이나 최소시간 궤적이 아니다. 저크와 연속성을 고려하는 제어 연구에서 동기를 가져온 것이다. https://doi.org/10.3390/e25040610 ; https://doi.org/10.3390/act14060272

시험 시행 순서: (1) 실제 입력 이력, 좌표계 및 보류 할당을 고정. (2) 교정점의 FRF/정적 시험만으로 f_j,ζ_j,Γ,H_o,b, 지도 및 불확도를 등록. (3) AH1의 모든 실측 출력은 독립 평가자에게 보관. (4) M0=단일 상수 모델, M1=하중/위치 map, M2=필요시 다모드/차동 모델을 같은 입력으로 계산하고 예측 파일 hash를 저장. (5) 결과 공개 후 보류 자료로 비교하고 모델 선택과 재학습을 다음 버전에서 수행한다. 같은 실험의 별도 반복을 학습한 뒤 처음 반복을 held-out이라고 부르는 것은 금지한다. 근거: 위치별 보간 검증 https://link.springer.com/article/10.1007/s11740-021-01072-0 ; 공개 식별/추종 자료 분리 https://doi.org/10.18419/DARUS-6114 .

### 6.2 사전 수락 기준: 공정 공차와 모델 오차를 따로 정한다

[권고] 다음 공정의 조립·검사·코팅 도면에서 정한 위치 오차 예산, 상류의 위치 오차와 하류의 지그 반복 오차, 교정 불확도, 공장 TAKT 여유를 먼저 확인한다. ε_i는 실제 공정 허용대역; δ_x는 모델 예측오차에 배정한 예산; δ_T는 시간오차 허용예산. 세 값은 실험 결과가 좋게 나오도록 바꾸면 안 된다. 예시로 ε_x=ε_y=0.20 mm, H=0.20 s, δ_x=0.04 mm, δ_T=0.05 s를 사전에 배정할 수 있다. 이 숫자는 기존 보고서와 구별한 가상 예시이며 실제 도면이 없으므로 현장 채택값은 not found. 회전/Z 공차 및 장비 불확도는 실제 공정이 정하도록 보류한다. 적합성 판단 근거: https://www.bipm.org/en/doi/10.59161/JCGM106-2012

동일 물리 시간축에서 절대 목표 오차 e_i=p_i−p_{*,i}를 계산한다. 우리 공정용 온라인 readiness 정의:

$$
t_{\rm release}=\inf\{t\ge t_m+H:\ |e_i(\tau)|+w_i\le\epsilon_i\ 
\forall i,\ \forall\tau\in[t-H,t],\ {\rm interlock}(t)=1\}.
$$

t_m은 실제 참조 명령 종료, w_i≥0 보호 여유 [m], ε_i [m], H [s]. 추후 관측창에서 재이탈했는지 offline 지표도 별도 평가한다. 한 번의 H 유지로 영원한 안정성을 증명했다고 주장하지 않는다. 보류 결과의 관측창에서 가능한 재이탈이 확인되면 early release 또는 장비 조건 변경으로 분류한다. 기록 끝에 미완료라면 right-censored이며 관찰 종료값을 정착시간으로 쓰지 않는다. 시험 전 축별 밴드와 guard band를 동결한다. https://www.iso.org/standard/22244.html ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

실측–예측 비교용 별도 정의(우리 점수):

$$
E_{\infty,j}=\max_{i,k}|e^{pred}_{i,j}(t_k)-e^{obs}_{i,j}(t_k)|,\quad
RMSE_{i,j}=\sqrt{\frac1{N_j}\sum_{k=1}^{N_j}(e^{pred}_{i,j}(t_k)-e^{obs}_{i,j}(t_k))^2},
$$

$$
\Delta T_j=T_{{\rm ready},pred,j}-T_{{\rm ready},obs,j}.
$$

j=이동 반복, k=공통 물리 시각 샘플, N_j=비교 가능한 샘플 수(결측/필터 제외 명시); E∞/RMSE [mm], ΔT [s]. 제안된 예시 합격 기준은 E∞,j+U_E,j≤δ_x, |ΔT_j|+U_T,j≤δ_T, 조기방출 금지 및 전체 상태 재현 조건을 함께 평가한다. U_E [mm], U_T [s]는 비교량 자체의 동시/구간 불확도 예산이며 단일 위치 센서의 U를 기계적으로 대입하지 않는다. 측정 시간의 불확도는 밴드 근처의 위치 불확도와 샘플 시각의 불확도를 포함해 평가한다. 모델 불확도로 보호여유를 두더라도 정식 안전 인증을 의미하지 않는다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012

결과 공개 후에는 error, ready time, 위험 이벤트 및 미확정 수를 별도 저장한다. 평균값이 좋더라도 최악의 보류 조건이 모델 오차 예산을 초과하면 그 셀의 valid 상태를 주지 않는다. AH1 실제 입력 로그, 실제 결과, 사전 합격 오차 달성 여부: **not found / 미실행**.

### 6.3 M119-AH2 — RMPD 공개 시간열에서 보류할 수 있는 사례의 선정 규칙

이 사례는 실제 사용 가능한 공개 데이터를 기반으로 하되 아직 원시 파일을 파싱하지 않았으므로 구체적인 궤적 ID와 hold duration을 추측하지 않는다. 다음 규칙은 결과 보기 전에 실행하도록 설계한다.

1. Zenodo v1의 samples.zip과 schema_rmpd.sql에서 열 단위 및 시간축을 확인한다. 전체 자료가 필요하면 rmpd.dump를 복원한다. https://zenodo.org/records/18549433
2. 명령만을 보고 선형 구간, 최초/최종 목표, 시작/정지 시각, 충분히 일정한 목표 유지, 하중/프로그램 설정을 확인한다. 전체 궤적 단위의 ID를 오름차순 등 미리 정한 규칙으로 선택하고 외부 출력은 보지 않는다. 고정 예시 H=0.20 s, 명령 종료 후 2 s 이상 기록 조건을 충족하는 궤적만 대상으로 한다(시험 설계값). 충족하는 case가 없으면 **not found**라고 기록하고 본 검증을 하지 않는다.
3. 학습에서는 해당 세션·프로그램 및 중복 경로의 전체 그룹을 제외한다. 남은 자료는 모델 보정/단위/동기화 검증에만 사용한다. 외부 TCP는 결과 공개 이전에 이용하지 않는다. 명령 이력은 traj_position_cmd, traj_orientation_cmd, traj_accel_cmd, traj_setpoints 및 해당 metadata; 출력은 traj_pose_act_raw 또는 좌표 교정 후 traj_pose_act. https://zenodo.org/records/18549433
4. 475 Hz 명령과 1000 Hz tracker의 실제 timestamp를 보존한다. DTW를 평가 타임라인에 적용하지 않는다. 논문이 인정한 residual clock drift의 교정 불확도를 추정할 수 없으면 T 검증은 미확정이다. 해당 플랫폼에서 추종/절대 위치의 수락 tolerance는 실제 장비의 지정 목표나 독립 사용 예산에 기반해야 하며, 가상 예시의 0.20 mm를 이 자료에 소급 적용하지 않는다. https://link.springer.com/article/10.1007/s00170-026-18597-2
5. 동결된 모델의 예측 observable은 TCP 목표 기준 e(t) [mm], T_post/T_ready [s], 조건별 최대 및 RMSE [mm]. 하지만 명령 TCP와 실제 TCP만 존재할 경우 기초 가진의 독립 측정이 없으므로 물리 모달 계수 검증이라 하지 말고 블랙박스 명령→출력 성능 검증으로 한정한다. 데이터 불충분 조건은 not found. https://zenodo.org/records/18549433

AH2의 적합한 정지 case ID, 원시 입력 이력 값, 시간오차, 실제 held-out 결과: **not found / 미선별·미실행**. 이 규칙은 연구자가 자료를 받아 검증에 들어가기 위한 계획이며 검증 성공을 나타내지 않는다.

### 6.4 M119-AH3 — Stuttgart 공개자료의 식별/추종 분리

학습 자료: 01_sysid_freq만 사용하여 선형 모델 G_v 또는 모달 후보를 만든다. 02_single_axis_tracking은 독립 단축 검증, 06_multi_axis_tracking은 다축 전이 검증에 사용한다. 04_robustness_test로 파라미터 오차 민감도를 별도 평가한다. 공개 폴더의 실제 열/샘플 간격을 파악하고 입력이 위치 참조인지 전류/속도인지에 따라 입출력 단위를 선언한다. 평가 시 실제 시간축 및 위치 기준, 모달 식별과 추종의 계측 경계, 적재/외부 센서 정보가 필요하다. 공정의 정착 단계, 허용대역, 교정 불확도가 자료에 없다면 추종/식별 benchmark에 한정한다. https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-6114 ; https://doi.org/10.1145/3808871.3808873

AH3의 실제 예측 및 오차: **not found / 미실행**. 현재 가장 우선할 검증은 AH1의 실제 갠트리 시험이며, AH2/3는 교차 분야 파이프라인과 모델 방법의 보조 검증이다.

## 7. 2021–2026 동향의 실제 의미와 구현 우선순위

| 시기 | 연구 흐름(실험 수준 구분) | 우리 모델에 미치는 변화 |
|---|---|---|
| 2021–2022 | 위치·관성 의존 다모드 지도: Thomsen(실험 보고), Wilck(충격 실험 및 보간 검증), Shan(수치 및 실험) | 상수계수 1개를 모든 위치에 적용하지 말고 매개화. https://doi.org/10.1016/j.mechmachtheory.2020.104072 ; https://link.springer.com/article/10.1007/s11740-021-01072-0 ; https://link.springer.com/article/10.1186/s10033-022-00679-3 |
| 2022–2023 | 현수 하중 적응 성형, 반복 스테이지 동기 제어, jerk-constrained TOPP | 모형 클래스 분리, 제어기 상태를 입력으로 유지, 경로 제약과 정착 평가 분리. https://doi.org/10.1016/j.autcon.2023.104963 ; https://doi.org/10.1109/TIE.2022.3142428 ; https://doi.org/10.1016/j.robot.2023.104530 |
| 2023–2024 | LPV NN feedforward(시뮬레이션), conformal의 교환가능성 완화(통계 이론 및 타 분야 실험), 실제 dual-stage 미세조정 | 매개변수/학습기와 불확도 분리. 실제 fine stage 있을 때만 추가. https://doi.org/10.1109/CDC49753.2023.10383877 ; https://doi.org/10.1214/23-AOS2276 ; https://link.springer.com/article/10.1007/s12541-024-00990-0 |
| 2025 | 시간/저크/연속성 제약 최적화 등 | 사다리꼴·S-curve 중 시간 최단 후보에 바로 고정하지 않고 실제 잔류진동 포함 비교. https://doi.org/10.3390/act14060272 |
| 2026 | 부분구조 고유모드 갱신, Double-S 주파수 영점 설계, RMPD 대규모 외부 계측, Stuttgart 식별/검증 자료 공개 | CAD로부터 초기 계수 후보 생성, 데이터 기반 오차 보정과 적용범위 검사, 실제 보류 자료 표준화. https://doi.org/10.1016/j.ymssp.2025.113650 ; https://1951.mtmt.com.cn/en/article/doi/10.19287/j.mtmt.1005-2402.2026.06.007?viewType=HTML ; https://zenodo.org/records/18549433 ; https://doi.org/10.18419/DARUS-6114 |

### 7.1 공통 물리 엔진과 discrete-time 구현

공통 엔진의 기존 역할(단위·좌표·물리시간·상태·재생)을 유지한다. 다음은 코드/어댑터 설계 제안으로 실측 성능을 나타내지 않는다.

- GantryMotionAdapter: 동일 경로 매개변수 및 구동 한계, commandEnd, 실제 엔코더 기초 궤적 입력.
- ModalMap: equipmentId, controllerId, payload/CG/span/carriagePosition/Zextension, modeId, fHz, dampingRatio, participation, outputShape, coordinateFrame, calibrationEvidence, uncertainty, validityCell.
- PlantState: 각 축 위치·속도, 모달 변위·속도(또는 동일 물리 좌표), 동기·차동 상태, 이전 조건, learningIteration, 성형 버퍼, physicalTime.
- ReadinessGate: 축별 절대 tolerance, guardBand, holdSeconds, timer, lastViolationTime, interlockStatus, unknown/censored flag. 실제 조기 방출 여부를 별도 평가.
- TraceEvidence: 명령, 기초, 외부 TCP, 좌표계 변환, 센서 교정·시간축·표본 간격·원시 경로, train/calibration/heldout 할당, 동결 hash.
- ModelOutput: e_part, T_move, T_post, T_ready, 경계 초과 여부, uncertainty, sourceEvidence 및 E_el. 새로운 조건에 대해 known/unknown 상태를 분리.

근거: 지도 및 동역학 https://link.springer.com/article/10.1007/s11740-021-01072-0 ; 입력/외부 출력 자료 구조 https://zenodo.org/records/18549433 ; 제어기 반복상태 https://doi.org/10.1109/TIE.2022.3142428 ; 불확도 판정 https://www.bipm.org/en/doi/10.59161/JCGM106-2012

연속 상태를 고정 조건의 짧은 구간에서 이산화한다. X=[z,ż]이고 Ẋ=A(ρ)X+B_s(ρ)u일 때 u가 구간 h [s] 동안 일정하면

$$
X_{k+1}=\Phi_k X_k+\Gamma_k u_k,\quad
\Phi_k=e^{A(\rho_k)h},\quad
\Gamma_k=\int_0^h e^{A(\rho_k)\tau}B_s(\rho_k)\,d\tau.
$$

A의 각 행 단위는 상태 도함수에 맞춘다. 식은 선형 미분방정식의 해에서 유도한 frozen-ρ 구간의 관계다. ρ가 구간에서 바뀔 경우 적분 오차를 확인하며, 모드기저 전환으로 이전 상태를 폐기하지 않는다. 내부 step은 계측/모드/명령의 가장 빠른 관련 시간 스케일을 고려하여 h와 h/2 결과의 차이가 사전 수치오차 예산 이내가 되도록 선택한다. 제조 시뮬레이터의 큰 tick은 이벤트 예약에만 쓰고 내부 진동을 그 tick으로 표본화하지 않는다. 일반적인 다축 적재 장비의 step 크기 보편값: not found. 모달 동특성의 위치 의존성과 고주파 위상 오차 근거: https://link.springer.com/article/10.1007/s11740-021-01072-0 ; https://link.springer.com/article/10.1186/s10033-022-00679-3

### 7.2 도입 순서와 종료 조건

1단계 (즉시 구현): 동일 단위/시간축의 데이터 스키마, controller_id, payload/span/CG, 기준점, 목표대역, 이동/정착/유지/방출 이벤트를 명확히 한다. 운동학만 검증된 장비는 T_move만 확정하고 정착 상태를 unknown으로 유지한다.

2단계 (독립 시험 선행): 적재 FRF와 정적 편향을 별도로 식별하고 고정 모드 모형을 구현한다. 교정 지도 안에서만 보간한다. AH1에서 동결된 모델과 독립 응답을 비교한다. 지도 밖은 명시적으로 실패/미확정 상태다.

3단계 (보조 benchmark): RMPD의 공개 samples 및 DaRUS 데이터로 계측/식별/검증 파이프라인을 검토한다. 원자료의 시간, 실제 입력, 외부 위치 및 유효 관측창을 확인한 뒤, 증거가 있는 부분만 검증한다.

4단계 (선택적 고도화): 실제 장비가 지원하는 경우에만 input shaping, LPV, repeated learning, fine-stage, 잔차 회색상자 및 conformal 구간을 추가한다. 추가된 제어가 시간·전력·위치·조기 방출 위험에서 개선되는지 보류 시험에서 비교한다. 물리적 실패의 우선 조건은 유지한다.

근거: https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://link.springer.com/article/10.1007/s11740-021-01072-0 ; https://zenodo.org/records/18549433 ; https://doi.org/10.18419/DARUS-6114 ; https://doi.org/10.1214/23-AOS2276

## 8. 확립/관행/논쟁의 구분과 조사 한계

| 판정 | 내용 |
|---|---|
| 확립된 수학·측정 원리 | 동기 경로의 체인룰, 고정 조건의 선형 구조역학, 실제 시계의 시각오차 전파, 적합성 판단의 guard band. https://doi.org/10.3390/e25040610 ; https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| 특정 실험에서 확인 | 위치별 공작기계 FRF, 로봇의 위치·적재별 모드 지도, 미세조정 단계의 시간응답 차이, 외부 TCP 추적. https://link.springer.com/article/10.1007/s11740-021-01072-0 ; https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://link.springer.com/article/10.1007/s12541-024-00990-0 ; https://link.springer.com/article/10.1007/s00170-026-18597-2 |
| 관행/제안 | 지도 보간, 강건 성형, 학습 이력의 버전화, 전체 세션 보류, 미확정 분기 및 guard band. 개별 장비에서 재검증 필요. https://doi.org/10.1016/j.mechmachtheory.2020.104072 ; https://doi.org/10.1109/TIE.2022.3142428 ; https://doi.org/10.18419/DARUS-6114 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| 미확립/조건 의존 | 특정 성형기나 신경망이 모든 스팬·하중·경로·제어·공차에서 최선이라는 주장: not found. 특정 플랫폼의 실험 또는 시뮬레이션 비교에서 벗어난 일반화는 보류. https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://doi.org/10.1109/CDC49753.2023.10383877 ; https://link.springer.com/article/10.1007/s00170-026-18597-2 |
| 증거 공백 | 신규 실제 갠트리의 적재 후 절대 위치 error trace, 완전한 input history, 스팬, 계수, 동적 불확도와 보류 결과가 함께 있는 공개 자료: not found. AH1–AH3 수치 검증 결과: not found. |

조사 수행 내역 및 한계: GitHub 플러그인으로 기존 M119 보고서를 읽고 이미 사용한 문헌/공개자료를 확인했다. 일반 웹 검색으로 병렬로봇, 공작기계, 노광, 미세조정, 크레인, 경로 최적화, 시스템 식별, 데이터 기반 추정 및 불확도를 조사했다. Shan·Wilck·Zarrabi Ekbatani·Barros 논문의 공개 HTML 본문과 그림/표 설명 및 Zenodo의 데이터 목록, nonlinear benchmark 사이트, Barber 등의 공개 원문을 열람했다. JCGM 106 공식 PDF 텍스트의 guard band 내용을 읽었으나 PDF 페이지 이미지 조회는 cache miss로 실패했다. Elsevier의 Thomsen·Wu·Rehman 등 일부, IEEE의 Song, MDPI의 Fan 등은 직접 열기에서 403/429/CAPTCHA 또는 cache miss가 발생하여 출판사 색인에 노출된 초록/본문, 기관 기록을 확인한 범위로 제한했다. Li의 크레인 논문도 출판사 색인 원문을 확인했으나 직접 재열람은 403. DaRUS는 저장소 색인에서 파일 구조와 내용을 확인했지만 직접 열기 재시도 실패. Chu의 페이지는 영문 초록 열람, 그림 상세는 not found. 원시 데이터 ZIP/DB 다운로드·파일 내부 행 검증·그래프 디지타이즈, 실제 실험 및 수치 모형 적합은 이번 조사에서 하지 않았다. 따라서 어떠한 예측 정확도도 TAKT에서 달성했다고 주장하지 않는다. AH1 시험 사양과 모델 계층·정량 판정 예시는 명시적으로 선택한 설계안이며 실제 장비 요구사항이나 사용자가 사전 승인한 사양은 아니다.

## 9. 최종 대응표 — 이웃 분야·최근 동향이 우리 사례에서 바꾸는 것

| ID | 변경/권고 | 전이 가능한 근거 URL |
|---|---|---|
| A1 | 실제 부품점과 캐리지 엔코더, 외부 측정·목표·시간축을 별개 필드로 | https://zenodo.org/records/18549433 ; https://link.springer.com/article/10.1007/s00170-026-18597-2 |
| A2 | 동기 path parameterization 및 제약을 재사용하되 T_move가 아니라 T_ready 기준 후보 비교 | https://doi.org/10.3390/e25040610 ; https://doi.org/10.1016/j.robot.2023.104530 ; https://doi.org/10.3390/act14060272 ; https://link.springer.com/article/10.1186/s10033-022-00679-3 |
| A3 | f,ζ,모드 출력/참여율을 하중·위치·스팬에 연결한 교정 지도. 모드 대응과 위상 검증, 외삽 보류 | https://link.springer.com/article/10.1007/s11740-021-01072-0 ; https://doi.org/10.1016/j.mechmachtheory.2020.104072 ; https://doi.org/10.1016/j.ymssp.2025.113650 |
| A4 | 평균 진동뿐 아니라 최악 조건과 성형 지연을 비교. 구조 주파수에 맞는 궤적만 허용 | https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://1951.mtmt.com.cn/en/article/doi/10.19287/j.mtmt.1005-2402.2026.06.007?viewType=HTML |
| A5 | 반복학습·제어 버전이 실제로 존재하면 상태 저장. 조건 변경 시 학습 결과 재검증 | https://doi.org/10.1109/TIE.2022.3142428 ; https://doi.org/10.1109/CDC49753.2023.10383877 |
| A6 | 실제 미세조정 축 및 현수 하중은 서로 다른 모델 클래스 | https://link.springer.com/article/10.1007/s12541-024-00990-0 ; https://doi.org/10.1177/00202940241228450 ; https://doi.org/10.1016/j.autcon.2023.104963 |
| A7 | 공개 RMPD의 raw pose/command, Stuttgart의 독립 식별·검증 폴더 구조를 데이터 계약과 보조 시험에 활용 | https://zenodo.org/records/18549433 ; https://doi.org/10.18419/DARUS-6114 ; https://www.nonlinearbenchmark.org/benchmarks/industrial-robot |
| A8 | ML은 범위 내 회색상자/잔차 예측 후보로 제한, DTW는 유사성 검색에만 사용, 실제 시간 오차 검증에는 사용 금지 | https://link.springer.com/article/10.1007/s00170-026-18597-2 ; https://doi.org/10.1109/CDC49753.2023.10383877 |
| A9 | guard band, 보류 전체 조건, 조기방출 위험, 검열 및 분포 변화 경고를 사전에 명시 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.1214/23-AOS2276 |
| A10 | AH1 실제 갠트리의 독립 교정·적재 보류 시험 통과 전까지 공정 정착 모델을 검증 완료로 표시하지 않음 | https://link.springer.com/article/10.1007/s11740-021-01072-0 ; https://link.springer.com/article/10.1186/s10033-022-00679-3 ; https://doi.org/10.18419/DARUS-6114 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
