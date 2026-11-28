---
id: M110-webgpt-adjacent
question_id: M110
domain: manufacturing-processes
source: webgpt-adjacent
title: 기어 호빙의 절삭 시간과 칩 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GEAR_HOBBING 행의 공정 모델·실측 연결 한계
---
# M110 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M110 보완 연구 — 호빙 1회 패스의 시간·부하를 위한 이웃 분야의 축약 물리, 계측 및 검증

조사일: 2026-11-29. 범위: 2021–2026년 발표를 우선하며, 이웃 분야의 검증 가능한 방법을 호빙 및 공통 물리 엔진으로 옮기는 데 한정한다. 자동차 기어, 배터리·금속가공·코팅·조립·이송을 공통 공정 인터페이스로 다루는 제조 시뮬레이터의 관점이다.

## 0. 기존 조사와 이번 조사의 차이 및 판정

기존 일반 조사 원문을 GitHub master에서 읽었다. 원문은 창성 운동학 L0, 제거체적/평균 에너지 L1, 개별 절삭날 힘 L2, 헬리컬 차동, 기존 호빙 시험, 계측과 봉인 검증을 이미 다룬다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M110/webgpt.md (읽은 blob SHA da0453516f3e5d8a7d9bd1bbccfdfcf4c8482b1e). 따라서 이번 보고서는 이를 다시 서술하지 않고 **실제 이송을 생성하는 제어기, 독립 절삭계수의 대형 실험 데이터, 동적 관측 모델, 다목적 최적화, 데이터 분할 및 용도별 검증**으로 확장한다. 필요한 최소 운동학과 표준 정의만 재사용한다.

**최종 권고: 시간은 CNC 운동 상태 모델로, 부하는 국소 절삭법칙과 기하를 연결한 기계적 모델로, 전력·진동·품질은 각각 별도 관측 모델로 구현한다.** 하나의 회귀식으로 시간과 부하를 동시에 맞추는 대신 같은 물리 상태에서 각각의 관측을 산출한다. 데이터가 충분해지면 장비별 보정 또는 물리 기반 잔차 학습을 붙인다. 어떤 경우에도 밀링의 계수를 호빙의 검증된 계수로 표시하지 않는다.

| 판정 | 이번에 추가되는 근거 및 전용 대상 |
|---|---|
| 확립/조건부 실증 | CNC 보간기를 모델링하면 특정 3축/5축 밀링의 실제 시간과 이송 예측이 개선된다. Ward, Sencer, Jones & Ozturk (2021), IJAMT 116, 417–438, https://doi.org/10.1007/s00170-021-07211-2 |
| 조건부 실증 | 독립 준직교절삭의 속도별 Kienzle 계수 공개: Klippel, Süssmaier, Zhang, Kuffa & Wegener (2024), IJAMT 135, 2871–2908, https://doi.org/10.1007/s00170-024-14597-2 |
| 조건부 실증 | 호빙 자체에서 에너지와 치형 오차의 서로 다른 최적점이 관측됨: J. Wang, J. Wang & J. Dong (2024), Advances in Mechanical Engineering, https://doi.org/10.1177/16878132241236374 |
| 조건부 실증 | 호빙 가속도에서 치형을 부분적으로 추정할 수 있지만 편심·외삽에 제약: Hendricks, Solf & Bergs (2024), Procedia CIRP 126, 531–536, https://doi.org/10.1016/j.procir.2024.08.233 |
| 관행/표준 | 기계에 공급되는 에너지와 부품별 에너지 측정을 구분: ISO 14955-2:2018(2024년 재확인), https://www.iso.org/standard/66354.html |
| 제안 | 시간·토크·전력·재료·품질별 독립 승인과 분리된 검증 세트. NASA-STD-7009B (2024), https://standards.nasa.gov/node/263 ; NASA-HDBK-7009B (2026), https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |
| 미확립 | 새 문헌에서 전체 기어 호빙 패스의 원시 축각·이송·호브 토크·전력·시작종료 이벤트·계측기 교정 불확도를 모두 포함하는 공개 자료: not found. 범용 호빙 계수 및 허용오차: not found. |

표기: **확립**은 기하적 항등식·보존식 또는 해당 시험에서 직접 관측된 사실, **관행**은 표준/현장 선정 방식, **조건부**는 특정 장비·재료·실험·가정에서의 결과, **제안**은 우리 구현이나 판정 계약, **not found**는 이번 열람에서 확인되지 않은 것이다. 문헌의 저자 주장과 일반화 가능성을 분리한다. 숫자가 포함된 합성 예제는 명시적으로 시험 설계용이며 실제 절삭 권장조건이 아니다.

### 조사 방법 및 한계

Deep Research를 사용하지 않았다. 일반 웹 검색으로 CNC interpolation/jerk/feedrate, orthogonal cutting/Kienzle datasets, milling mechanistic identification, rotary dynamometer, hobbing quality/energy/torque, 2026 high-speed hobbing, ISO machine-tool energy, NASA model credibility 등을 검색하고 발행사, PMC, 대학 저장소와 데이터 배포 페이지를 열었다. 기존 원문에 없는 출처를 우선했다. 일부 ScienceDirect·MDPI 원문 요청은 403/429, 일부 Springer/저장소 요청은 캐시 오류 또는 타임아웃이어서 초록/색인 본문만 확인하였다. Kaçal 및 Hendricks 논문 PDF 텍스트/표를 열었으나 페이지 이미지 요청은 실패했다. 해당 그림의 좌표를 직접 읽거나 디지타이징하지 않았다. 대형 원시 파일은 다운로드·계산 실행하지 않았다. 문헌 조사이므로 실제 실험의 블라인드 예측 결과를 주장하지 않는다.

## 1. (a) 경계와 측정 — 가상 CNC, 절삭 실험, 데이터 표준의 교차 적용

### 1.1 무엇을 한 패스로 볼 것인가

외접 원통 인벌류트 기어의 한 번의 축방향 호빙 패스, 초기 잔삭 형상 및 목표 치홈, 특정 공구·소재·운전 모드를 가정한다. 기본 대상은 스퍼 기어이며 헬리컬은 차동 운동학의 별도 검증을 요구한다. 기어 치형의 기하 정의는 ISO 21771-1:2024 https://www.iso.org/standard/84949.html, 호브 정확도는 ISO 4468:2020 https://www.iso.org/standard/75592.html, 치면 편차는 ISO 1328-1:2013 https://www.iso.org/standard/45309.html. 이 세 문서의 유료 본문 전체 및 개별 허용표를 검토한 것은 아니다. 기존 조사의 Endoy (1989), Gear Technology, https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf 는 운동학의 출발점이다.

제어기 모델 분야에서 중요한 추가사항은 명령 궤적과 실제 축운동을 별도 신호로 저장하는 것이다. Ward et al. (2021)은 유한 임펄스 응답(FIR) 필터를 사용한 NC 보간 모델과 측정 축 이송·가공시간을 비교하였다. https://link.springer.com/article/10.1007/s00170-021-07211-2. NIST의 Kibira, Shao, Venketesh & Triebe (2024), Proceedings of Winter Simulation Conference, CNC 디지털 트윈 실증은 ISO 23247 프레임워크를 사용하여 모델, 데이터 처리, 시각화 및 통신을 연결한다. https://www.nist.gov/publications/building-digital-twin-cnc-machine-tool. 이 논문이 호빙 시간·토크 정확도를 입증한 것은 아니다.

| 입력/경계 | 측정 방법 제안 | 단위/정의/분모 |
|---|---|---|
| 기어 module | CAD·기어 도면·기어 측정기의 기준 기하 적합 | 법선 모듈 $m_n$, 정면 모듈 $m_t$ (mm), 기준 직경 $d$ (mm), 이 수 $z$ (정수), $m_t=d/z$, $m_n=m_t\cos\beta$ |
| tooth count | 설계의 목표 치 수와 가공 후 치 계수의 일치 검사 | $z$ (개/기어), 완성된 기어의 치 수 |
| hob starts와 gashes | 공구 성적서, 나사줄 추적, 홈 계수 | $s$는 독립 나사줄 수, $g$는 절삭 홈 수, 별개 정수 |
| axial feed | 같은 타임스탬프의 실제 축 위치·공작물 각도, CNC 명령도 독립 수집 | $f_a=2\pi\Delta x_a/|\Delta\theta_g|$ (mm/work rev), $\Delta\theta_g$ (rad), $v_a=60\Delta x_a/\Delta t$ (mm/min), 정지 시 회전당 이송은 정의하지 않음 |
| 회전 운동 | 실제 엔코더 비래핑 각, 명령 rpm, 동기 오차, 방향과 기준 위상 | $n_h,n_g$ (rev/min), $\omega_h,\omega_g$ (rad/s), $\theta_h,\theta_g$ (rad) |
| 제어기 모드 | CNC 이벤트와 상태 코드, hold, override, jerk/가속 제한, 실제 축 도달 | 시간 (s), 실제 위치 (mm), 명령과 실제를 구분 |
| 접촉 경계 | CAD 초기 stock과 공구 스윕 교차, 최초/최종 접촉 및 절삭 이송 시작/끝의 별도 이벤트 | 제거량 $\Delta V$ (mm³), 치폭 $b$ (mm), 스트로크 $L$ (mm), 실제 접촉 시간과 점유 시간(s/pass) |
| 재료 상태 | 로트·경도·초기 열처리·공구 재료·코팅·냉각·날끝 반경·마모의 계측 | 경도 척도, $\rho$ (kg/m³), $r_e,V_B$ (mm 또는 µm, 명시) |
| 출력 | 회전 동력계·엔코더·3상 유효전력·부품 전후 질량·치형 측정 | $M_h$ (N·m), $P_{\rm grid}$ (W), $E$ (J 또는 kWh), $m$ (kg), $F_\alpha,F_\beta,F_p$ (µm) |

근거: 기하 ISO 21771-1, ISO 4468, ISO 1328-1 위 URL; 축 동역학 Ward et al. (2021) 위 URL; 재료 및 날끝 계측 Klippel et al. (2024), §2, https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; 호빙 공구 및 기어 형상과 전력 측정 Wang et al. (2024), Tables 1–3, Figs. 3–5, https://journals.sagepub.com/doi/10.1177/16878132241236374. 개별 계측 절차·필드 이름은 본 연구의 제안이다.

### 1.2 관측 범위를 등록하는 방식

공통 엔진의 상태는 실제 재료와 제어기의 상태이고 센서 기록은 그 상태를 관측한 결과이다. 권고 상태 구간은 CLAMP, SYNC, APPROACH, CUT_ENTRY, CUT_BODY, CUT_EXIT, HOLD, RETRACT, UNCLAMP. 제어기의 실제 시간과 절삭 재료 변화 시간을 구분한다. 예를 들어 회전 중 이송 정지가 있으면 시간은 증가하고 제거 체적은 그대로일 수 있으나, 접촉 중 마찰과 비정상 절삭은 별도 모델이 필요하다. 이 분할은 구현 제안이다. 실제 호빙 2패스 사례는 Wang et al. (2024) §Method 및 Hendricks et al. (2024) Fig. 1, https://publications.rwth-aachen.de/record/1005658/files/1005658.pdf ; 제어기 운동 경계는 Ward et al. (2021) 위 URL.

전력계의 적산 경계는 기계 전체 또는 구성품으로 고정한다. ISO 14955-2는 지정된 조건의 기계/구성품 공급 에너지 측정 방법을 다루며, 2024년 재확인되었다. https://www.iso.org/standard/66354.html. 이는 힘·토크의 허용오차 표준이 아니다. 에너지와 토크의 측정기를 별도 필드로 기록한다.

## 2. (b) 시간 모델: 가상 CNC의 제어법칙을 공정 물리에 연결

### 2.1 정적 창성식은 유지하고 실제 시간 모델을 보강한다

스퍼, 완전 동기, 일정 축이송, $f_a$가 창성 공작물 회전당 이송일 때 기존 L0:

$$n_g=sn_h/z,\qquad v_a=f_a n_g,\qquad T_0=60L/(f_a n_g)=60zL/(s n_h f_a).$$

$T_0$ (s/pass), $L$ (mm), $f_a$ (mm/work rev), $n_h,n_g$ (rpm), $s,z$ 무차원 정수. 부호는 축 정의에 따르고 여기서는 속력 크기이다. 절삭 원주속도 $v_c=\pi D_h n_h/1000$ (m/min)에서 $D_h$ (mm)는 호브 외경이다. 근거 Endoy (1989), https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; ISO 21771-1 위 링크. 헬리컬 차동 및 여러 축은 기존 원문의 관계식과 실제 CNC 로그로 검증한다. 모듈과 이 수만으로 진입·이탈 길이를 확정하지 않는다.

**이웃 분야에서 달라지는 부분:** 경로의 길이를 명령 이송으로 나누는 모델은 실제 NC의 가감속과 보간 제한을 포함하지 않는다. Ward et al. (2021)은 밀링 공작기계에서 FIR 기반 보간 및 실측 비교를 수행했다. 산업 항공 구조물 사례의 Table 5에서 기존 CAM 총시간은 10 µm 및 50 µm 설정에서 각각 62.41%, 36.42% 과소예측했고, 새 모델은 10 µm에서 3.50% 과대예측, 20 µm에서 5.34% 과소예측을 보고했다. 이 퍼센트는 해당 연구의 실측 시간을 분모로 한 예측오차이며 호빙의 예상 오차가 아니다. 긴 직선 G01에서는 간단한 모델과 차이가 작은 사례도 있다. https://link.springer.com/article/10.1007/s00170-021-07211-2 (§4.1–4.2, Tables 4–5, Fig. 14).

### 2.2 최소 가감속 모형과 적용 조건

가속도 제한에 걸리는 스퍼 축이송의 운동을 다음과 같이 제안한다. 내부 단위는 초·mm·mm/s, CNC의 명령 mm/min을 60으로 나눈다.

$$v_*=f_a s |n_h|/(60z),\quad \dot q=v,\quad \dot v=a,\quad |a|\le a_{\max},\quad |\dot a|\le j_{\max}.$$

$q$ (mm), $v,v_*$ (mm/s), $a,a_{\max}$ (mm/s²), $j_{\max}$ (mm/s³). 별도 동기 제어가 회전각을 보장해야 하며 축 한계로 제한된 이송은 계획 이송과 같지 않을 수 있다. 상태 업데이트의 가장 단순한 방식은 포화 가속도:

$$a_k=\operatorname{clip}((v_{*,k}-v_k)/\Delta t,-a_{\max},a_{\max}),\quad
q_{k+1}=q_k+v_k\Delta t+\tfrac12a_k\Delta t^2,\quad v_{k+1}=v_k+a_k\Delta t.$$

속도 도달, 경로 끝, 감속 시작, override 변경, hold 등은 부분 구간 이벤트로 처리한다. 종단 감속거리 $v^2/(2a_{\max})$ (mm)를 남기지 않으면 정지하지 못한다. jerk가 중요한 기계는 $a_{k+1}=a_k+j_k\Delta t$ 상태와 포화 조건, 또는 실제 측정한 보간 프로파일을 사용한다. 위 모델은 단순 제어기 근사이지 Ward 등의 FIR 모형을 그대로 재현한 것은 아니다.

출발·종료 속도가 0, 대칭 가감속, jerk 무제한, 단일 직선, 동일 가속도 한계 $a_{\max}=a$일 때 수학적 해:

$$T(L)=
\begin{cases}
L/v_*+v_*/a,&L\ge v_*^2/a,\\
2\sqrt{L/a},&L<v_*^2/a.
\end{cases}$$

첫째는 사다리꼴 속도, 둘째는 삼각형 속도이다. $L$ (mm), $T$ (s). 단순 $L/v_*$ 대비 첫 조건 상대 추가 시간은 $\epsilon=v_*^2/(aL)$ (무차원)이다. 허용된 시간 근사 상대오차 $\epsilon_{\rm allow}$를 먼저 결정하고 이 비율이 작을 때만 L0의 상수속도 근사를 승인하는 방안을 제안한다. 실제 호빙에서 시작 시 이미 회전/이송 중인 구간에는 경계 속도를 바꾸어야 하고 급속 이동은 별도 모델이다. 가속/jerk 제약의 근거: Ward et al. (2021) §2; Xu, Hinze, Xu, Horsch, Xu & Verl (2026), Journal of Manufacturing Processes 158, 401–413, https://doi.org/10.1016/j.jmapro.2026.01.016 (밀링·산업 로봇에서의 시간 최적 경로 계획, 색인 초록 확인). 실제 호빙기별 $a_{\max},j_{\max}$ 범위: not found. 장비의 비절삭 이동 시험 또는 실제 로그로 식별한다.

**합성 수치 예시:** $L=10$ mm, $v_*=5$ mm/s, $a=2.5$ mm/s²라면 임계 길이는 10 mm, $T=4$ s이다. 단순 시간은 2 s. 이것은 장비의 실제 권장 속도·가속도가 아니라 코드의 이벤트 검증용 계산이다. 긴 스트로크·작은 이송에서는 상대차가 줄어드는 구조를 보여준다.

### 2.3 2022–2026년 데이터 기반 CNC 연구를 어디까지 가져오는가

| 연구 | 확인한 진전 | 전용 가능/불가 |
|---|---|---|
| Endo & Sencer (2022), CIRP Annals 71(1), 405–408, https://doi.org/10.1016/j.cirp.2022.04.017 | ANN으로 NC가 만드는 속도 프로파일을 모사 | 제어기 식별을 장비 어댑터로 분리하는 구조 전용. 다른 NC의 가중치를 그대로 사용 금지. |
| Sun, Dominguez-Caballero, Ward, Ayvar-Soberanis & Curtis (2022), Robotics and Computer-Integrated Manufacturing 75, 102293, https://doi.org/10.1016/j.rcim.2021.102293 ; https://eprints.whiterose.ac.uk/id/eprint/183752/ | 명령 이송·가속도·경로 및 실측 이송으로 학습하고 산업 박벽 부품 사례에서 저자 표현상 90% 초과 정확도 | 실제 축 이송 학습 구조. 정확도 분모와 상세 원문 미확보로 수치를 우리 오차 기준으로 바꾸지 않음. |
| Chien, Sencer & Ward (2023), Journal of Manufacturing Systems 68, 680–686, https://doi.org/10.1016/j.jmsy.2023.05.020 ; 같은 저자 (2024), CIRP-JMST 48, 28–41, https://doi.org/10.1016/j.cirpj.2023.11.007 | BiLSTM으로 복합 3축/5축 경로의 실제 속도·시간 예측; 5축 논문 초록은 실제 이송이 명령보다 약 30% 낮을 수 있다고 설명 | 미래 명령까지 읽는 오프라인 사전 계획에는 후보. 실시간 시뮬레이터에서 미공개 미래의 실제 측정값을 이용하는 양방향 모델은 금지. 호빙의 절삭 시간이 30% 늘어난다는 뜻은 아님. |
| Xu et al. (2026), Journal of Manufacturing Processes 158, https://doi.org/10.1016/j.jmapro.2026.01.016 | jerk를 포함한 시간 최적 이송 계획, 순차 창으로 장경로 처리 | 절삭부하·축 가속 제한을 포함한 계획 문제의 구조만 전용. 호빙의 절삭 제약과 동기화 축은 별도 검증. |

상기 네 문헌 중 Ward는 공개 본문, 나머지는 발행사 색인 초록·기관 서지 중심으로 확인하였다. 제안 우선순위는 실제 측정 입력 > 장비별 단순 물리 제어기 > 오프라인 학습 제어기이다. 짧고 단순한 호빙 패스를 위해 즉시 대형 신경망을 도입할 근거는 not found.

## 3. (b,c) 간헐 절삭의 부하 법칙과 실제 공개 계수

### 3.1 절삭날 기하와 계수의 독립 분리

일반 절삭의 mechanistic model은 절삭날 요소에서 접촉 길이와 미절삭 칩 면적을 구하고 힘을 합성한다. Mammadov, Mohammadi, Dabiri Farahani & Altintas (2024), CIRP Journal of Manufacturing Science and Technology 49, 216–229, https://doi.org/10.1016/j.cirpj.2024.01.009 는 밀링·드릴링에서 주파수 영역 절삭계수 식별, 금속 런아웃 및 복합재 방향성의 처리를 제시한다(발행사 초록 확인). Priest, Ayvar-Soberanis, Dominguez-Caballero, Onawumi, Kilic & Curtis (2024), 같은 저널 55, 210–223, https://doi.org/10.1016/j.cirpj.2024.09.010 ; https://eprints.whiterose.ac.uk/id/eprint/233533/ 는 가변 피치·헬릭스 bull-nose 밀링에서 접촉폭이 변하는 단일 절삭의 신속 계수 식별을 여러 직선 절삭과 비교한다. 이 연구들은 특정 시험의 설계를 전용할 근거이며 호빙의 계수가 재료와 공구에 무관하다는 뜻이 아니다.

호빙 모델에 다음 구조를 적용한다(기존 L2의 확장 제안).

$$F_{\ell i}=I_i\left(K_{\ell c}h_iw_i+K_{\ell e}w_i+K_{\ell w}A_{w,i}\right).$$

$I_i$ (0/1) 접촉 표시, $h_i,w_i$ (mm) 미절삭 칩 두께 및 날끝 길이, $A_{w,i}$ (mm²) 마모 접촉 면적의 정의된 기하량, $K_{\ell c},K_{\ell w}$ (N/mm²), $K_{\ell e}$ (N/mm), $F_{\ell i}$ (N), $\ell$은 국소 절삭/이송/반경 성분. $A_w$는 마모를 표현하는 후보 변수이며 이 보고서에서 호빙의 $K_{\ell w}$ 측정값을 확인하지 못했다(not found). 관측량마다 좌표 변환 후 합한다.

$$M_h=\sum_i(\mathbf r_i\times R_i\mathbf F_i)\cdot\hat{\mathbf e}_h,\quad P_h=M_h\omega_h.$$

$\mathbf r_i$ (m), $R_i$ 회전 변환, $\hat{\mathbf e}_h$ 축 단위벡터, $M_h$ (N·m), $\omega_h$ (rad/s), $P_h$ (W). 힘의 부호는 모터가 저항하는 토크를 양의 소비로 정의한 후 일관되게 유지한다. 기존 직접 호빙 구조: Azvar et al. (2021), CIRP Annals, https://doi.org/10.1016/j.cirp.2021.04.082 ; 신규 범용 식별 연구 Mammadov et al. 위 URL. 일반 밀링의 단순 원호 칩 두께식을 호빙에 그대로 쓰지 않고 초기 stock·선행 절삭·날의 공간 위치를 사용한다.

### 3.2 가장 유용한 신규 공개 계수 자료: 2024년 ETH 준직교 절삭

Klippel et al. (2024), International Journal of Advanced Manufacturing Technology 135, 2871–2908, 원문 https://link.springer.com/article/10.1007/s00170-024-14597-2 ; 공개 전체 표 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/. 재료 Ck45(AISI 1045), Ti6Al4V를 독립 절삭하여 힘을 측정하고 속도별 Kienzle 계수를 도출했다. 조건과 실제 적용 한계가 명시된 인접 절삭 데이터로서 기존 보고서의 단일 34CrNiMo6 값보다 넓은 **비교용 후보**를 제공한다. 이것은 호빙 계수의 직접 검증을 대체하지 않는다.

실험 설계(Table 1, Fig. 5, §2.1–2.4): 총 520회 중 Ti6Al4V 288회, Ck45 232회. 시험 계획 속도 10–500 m/min, 회전당 이송 0.01–0.4 mm/rev, 건식, 미사용 날, 무코팅 초경 CCMW 09T304 H13A, 준직교 조건(진입각 90°, 경사각 0°). 따라서 해당 기하에서 $h=f$이다. Ck45 평균 184 HV10, Ti6Al4V 평균 312 HV10; 날끝 반경은 약 20–50 µm, 평균 37.5 µm, 표준편차 4.9 µm. 실험 장치: Kistler 9121A5 동력계, 5019A 증폭기, NI USB-6211, 30 Hz 저역통과 후 1.1 kHz 샘플링. 불안정 힘/뚜렷한 마모가 발생한 시험은 계수 분석에서 제외되었다. 출처: 위 PMC 원문 §2.1.1, Table 1, Figs. 4, 5, 10, 14. 절삭력의 시험별 교정 확장 불확도: not found.

Kienzle 식을 단위가 명시되도록 다시 쓰면:

$$k_\ell(h,v_c)=k_{\ell1.1}(v_c)(h/h_0)^{-m_\ell(v_c)},\quad
F_\ell=k_\ell h w,\quad h_0=1\ {\rm mm}.$$

$k_{\ell1.1}$ (N/mm²), $m_\ell$ 무차원, $h,w,h_0$ (mm), $F_\ell$ (N), $\ell=c,f$ (주절삭/이송 성분). $h>0$인 접촉에 적용하고 접촉하지 않는 요소에서 힘은 0이다. $k_{\ell1.1}$은 기준 두께로 외삽한 적합 계수이므로 1 mm 실제 칩 두께를 모두 시험했다는 뜻이 아니다. 출처: Klippel et al. (2024) §3.7, Eqs. 8–11, Figs. 38–40, Appendix 4 Tables 19–20, 위 원문.

다음은 Table 19–20의 발표 계수에서 계산한 최소–최대이며 계수의 신뢰구간이 아니다.

| 재료 / 유효 발표 속도 | $k_{c1.1}$ (N/mm²) | $m_c$ | $k_{f1.1}$ (N/mm²) | $m_f$ | 원자료 |
|---|---:|---:|---:|---:|---|
| Ck45, 10–450 m/min, Table 20의 이산 속도 | 1368–1935 | 0.17–0.51 | 587–1446 | 0.20–0.96 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |
| Ti6Al4V, 공개 Table 19 중 74–500 m/min 구간의 확인된 이산 점들만 | 662–1084 | 0.28–0.41 | 177–329 | 0.66–0.89 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |

두 번째 행은 Table 19 전체 범위가 아니라 이번에 확인한 74 m/min 이상 행의 범위이다. 두 재료를 섞어서 하나의 범용 계수 구간을 만들지 않는다. Ck45의 대표 속도별 조합을 Table 20에서 읽으면 다음과 같다(선택 발췌, 전체 원표는 링크 참조).

| $v_c$ (m/min) | $k_{c1.1}$ | $m_c$ | $k_{f1.1}$ | $m_f$ |
|---:|---:|---:|---:|---:|
| 10 | 1935 | 0.19 | 996 | 0.23 |
| 50 | 1417 | 0.51 | 654 | 0.96 |
| 100 | 1672 | 0.32 | 809 | 0.65 |
| 200 | 1716 | 0.26 | 1030 | 0.45 |
| 300 | 1851 | 0.22 | 1446 | 0.29 |
| 450 | 1368 | 0.29 | 587 | 0.53 |

계수 단위는 위 표와 동일하다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ (Appendix 4 Table 20), https://doi.org/10.1007/s00170-024-14597-2. 300 m/min 부근의 변화는 저자가 동적 변형시효의 가능성으로 설명하였으나 원인 단정은 하지 않는다. 중요한 점은 속도 변화에 따른 계수가 비단조적이고 $k$와 $m$가 서로 짝을 이루므로 최소·최대 조합을 독립적으로 섞으면 안 된다는 것이다. 계수의 공분산 및 보편적인 호빙 절삭력 교정 범위는 not found.

**수치 전용 예시(계산 예, 실측 호빙 아님):** Ck45, 200 m/min, 가상 요소 $h=0.1$ mm, $w=1$ mm에서 $F_c=1716(0.1)^{-0.26}(0.1)(1)\approx312$ N. 같은 조건에서 $h=0.01$ mm이면 약 56.8 N이다. $k_c$는 각각 약 3123 및 5682 N/mm². 이는 작은 칩에서 단위체적 에너지가 커지는 모델 구조를 보여줄 뿐, 실제 호빙 힘의 예측값으로 승인하지 않는다. 같은 연구 Fig. 27은 측정된 비절삭에너지가 이송·제거율에 따라 감소하는 경향을 보여준다.

### 3.3 평균 비절삭에너지보다 한 단계 나은 축약량: 칩 두께 분포

국소 Kienzle 법칙을 공정 L1으로 압축할 때 평균 칩 두께만 넣지 말고 체적 가중 모멘트를 저장하는 방법을 제안한다. 미절삭 요소별 제거 체적 $\Delta V_i$ (mm³), 속도별 $k_{c1.1,i},m_{c,i}$:

$$E_{\rm cut}\approx10^{-3}\sum_i k_{c1.1,i}(h_i/h_0)^{-m_{c,i}}\Delta V_i,\quad
u_{\rm eff}=E_{\rm cut}/\sum_i\Delta V_i.$$

$E_{\rm cut}$ (J), $u_{\rm eff}$ (J/mm³), $10^{-3}$은 N·mm→J 변환. 이 식은 국소 주절삭 일이 지배적이며 칩 면적×국소 이동거리의 체적과 일관될 때의 근사이다. 다른 축일·마찰·열 분배가 중요한 조건에서는 확장해야 한다. Klippel et al. (2024) Eqs. 4–5에서 $F_c/(hw)$를 비절삭에너지와 연결한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/. 호빙의 접촉 기하는 기존 원문의 Azvar et al. (2021) https://doi.org/10.1016/j.cirp.2021.04.082 에 근거한다.

같은 $k,m$인 작은 영역에서 체적 가중치 $p_i=\Delta V_i/\sum_j\Delta V_j$라 하면 $u_{\rm eff}=10^{-3}k\sum_i p_i(h_i/h_0)^{-m}$. $m>0$에서 함수 $h^{-m}$은 양의 영역에서 볼록이므로, 동일한 체적 가중 평균 $\bar h=\sum_i p_i h_i$를 사용하는 경우 Jensen 부등식에 따라:

$$\sum_i p_i(h_i/h_0)^{-m}\ge(\bar h/h_0)^{-m}.$$

이는 위 경험식에서 유도한 수학적 성질이지 호빙 에너지의 실제 과소예측률에 대한 실험 결론이 아니다. 임의의 시간 평균·날 개수 평균을 체적 평균과 바꾸면 부등식 해석도 달라진다. 칩이 아주 작거나 $h=0$이면 실험 범위·플라우잉·문지름의 별도 모델이 필요하다. **전용 아이디어:** CAD에서 축 진행량별 $\Delta V$, 칩 두께 히스토그램, 접촉 길이를 미리 저장하면 런타임은 수십/수백 개 구간 합으로 축약 가능하다(구간 수는 수치 수렴 시험으로 정하며 검증된 고정 개수는 not found). 평균 토크는 주절삭 일 대부분이 호브축에서 제공되는 경우 $\bar M_h=E_{\rm cut}/\int|\omega_h|dt$ (N·m)로 근사한다. 이는 각도 가중 평균 토크이며 변속 시 시간 평균과 다르다. 동적 피크를 이 에너지로 산출하지 않는다.

### 3.4 제어·통계의 관점: 독립적으로 식별할 수 있는가

공구 위치와 칩 단면을 확보했더라도 하나의 패스 평균 토크만으로 여러 계수를 동시에 추정하면 식별성이 떨어질 수 있다. 다음은 회귀식으로부터의 선형대수 유도와 실험 설계 제안이다.

$$\mathbf y=X\boldsymbol\theta+\boldsymbol\varepsilon,\quad
\hat{\boldsymbol\theta}=(X^\mathsf T W X)^{-1}X^\mathsf T W\mathbf y.$$

$\mathbf y$는 독립 측정 힘(N) 또는 토크(N·m), $X$는 형상/축 변환을 반영한 설계행렬(열의 단위는 계수의 단위와 대응), $\boldsymbol\theta$는 보정 계수, $W$는 측정 잡음의 역공분산 또는 사전 고정 가중치. 예컨대 힘의 두 열은 면적(mm²), 길이(mm)이고 계수는 N/mm², N/mm이다. $X^\mathsf TWX$가 특이하거나 심하게 불량조건이면 유일하고 안정적인 추정이라고 주장할 수 없다. 열을 단위 정규화한 뒤 특이값·rank·조건수 및 계수 공분산을 기록한다. 수치 임계값은 측정 잡음·사용 목적에서 정해야 하며 호빙 보편 기준 not found.

신속 식별의 전용 후보는 Priest et al. (2024) 위 논문의 점증 접촉폭 실험, Mammadov et al. (2024) 위 논문의 주파수 영역 식별이다. 다만 호빙에 단일 날의 실험을 옮길 때 접촉 형상, 회전 방향, 날 각도, 마모 상태, 칩 두께 및 실측 힘의 좌표계가 동일한지 확인한다. 서로 다른 주파수 성분이 같은 기하·운동 주파수에 겹치면 주파수만으로 원인을 분리하지 못할 수 있다. 호빙의 실제 예: Hendricks et al. (2024) pp.535–536, https://publications.rwth-aachen.de/record/1005658/files/1005658.pdf. 계수 식별은 calibration이며, 그 계수의 새 전체 패스 검증과 같은 행을 사용하지 않는다.

## 4. (b,c) 전력·토크·진동 관측을 연결하는 제어 분야 접근

### 4.1 기계축 토크를 상태공간 관측으로 분리

전동기–기계 축의 운동 및 에너지 보존으로부터 제안하는 단축 등가모델:

$$J_h\dot\omega_h=M_m-M_{\rm cut}-M_{\rm loss},\quad
M_{\rm loss}=M_0(\omega_h,T)+B_h\omega_h.$$

$J_h$ (kg·m²)는 호브축 기준 등가 관성, $M_m,M_{\rm cut},M_{\rm loss},M_0$ (N·m), $B_h$ (N·m·s/rad), $T$ 온도(K 또는 °C, 계수 정의에 맞게), $\dot\omega_h$ (rad/s²). 양의 방향은 고정하고 마찰은 운동에 반대하는 토크로 정의한다. $M_m=K_I i_q$는 토크 성분 전류가 직접 관측되고 장비의 모터 상수·감속비가 보정된 경우에만 쓰는 근사($K_I$ N·m/A, $i_q$ A). 기계축/모터축 좌표가 다르면 기어비·효율로 변환한다.

공장 유틸리티의 유효전력 장부는 다음과 같이 둘 수 있다:

$$P_{\rm grid}=P_{\rm aux}+P_{\rm drive,loss}+\sum_a P_{{\rm axis},a},\qquad
E_{\rm grid}=\int_{t_0}^{t_1}P_{\rm grid}(t)dt.$$

각 $P$ (W), $E$ (J), 축의 기계동력은 회전축 $M_a\omega_a$ 또는 직선축 $F_av_a$ ($v_a$는 m/s). 회생 운전/효율 및 손실의 처리 기준을 기록하고 기준 전력에 포함된 항을 중복 추가하지 않는다. 전력계만으로 $M_{\rm cut}$을 유일하게 복원할 수 있는지는 장비별 식별 문제이다. 3상 전력은 유효전력계의 기록을 사용하며 전류만 있는 데이터에 W·J 단위를 부여하지 않는다.

근거: ISO 14955-2:2018 https://www.iso.org/standard/66354.html ; Bakhshandeh, Mohammadi, Altintas & Bleicher (2024), CIRP-JMST 49, 180–190, https://doi.org/10.1016/j.cirpj.2024.01.005 의 CNC 내부·외부 센서와 cutter-workpiece engagement 결합, 직접/재구성 힘 기반 부하 제어 사례(색인 초록); Peng et al. (2025), Measurement 253, 117408, https://doi.org/10.1016/j.measurement.2025.117408 의 밀링 힘과 기계 전류 모델(초록). 위 등가방정식은 기계적 운동/전력 정의로부터 제안한 것이며 이 논문에서 검증한 특정 모터 파라미터가 아니다. 호빙기 $J_h,B_h,K_I$, 주파수 응답·전류 대역폭의 보편 수치: not found.

### 4.2 관측 필터, 주문 추적(order tracking) 및 동적 부하

실제 동력계는 구조 응답 및 측정 체인의 대역폭을 갖는다. 다음은 준정적 절삭 토크와 관측을 구분하는 최소 이산 관측 모델의 제안:

$$y_k=b_0+\sum_{j=0}^{p}G_jM_{\rm cut,k-j}+\epsilon_k.$$

$y,M$ (N·m), $b_0$ (N·m) 오프셋, $G_j$ 무차원 FIR 계수, $\epsilon$ (N·m) 측정 잡음, $p$는 필터 차수. 이는 장비의 동역학과 센서 전달함수를 실제로 식별했을 때 사용하며, 절삭 비선형성·채터·백래시가 지배적이면 선형 FIR로 충분하지 않을 수 있다. 직접 호빙의 평균/진폭 차이의 기존 실측 근거: Klocke et al. (2012), Fig. 7, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf. 신규 자료: Hendricks et al. (2024) pp.532–536 위 공개 PDF; Bakhshandeh et al. (2024) 위 DOI의 진입/이탈 과도 진동 처리.

호브 홈 통과 주파수의 기본식은 $f_g=g|n_h|/60$ Hz이며 이외의 주기와 조화가 존재한다(Hendricks et al. (2024), Eqs. 1–2). 변속하면 주파수가 달라지므로 시간 FFT만 비교하기보다 엔코더 위상으로 재표본화하는 방안을 제안한다.

$$\phi(t)=\theta_h(t)\bmod 2\pi,\qquad
C_r=\frac{1}{2\pi}\int_0^{2\pi}M(\phi)e^{-ir\phi}d\phi.$$

$r$은 정수 회전 차수, $C_r$ (복소 N·m), $|C_r|$는 양·음 양측 스펙트럼의 계수 크기(실수 파형의 양의 차수 단측 진폭은 통상 $2|C_r|$로 정의 가능). 같은 위상에 맞춘 예측·측정에서 평균 $C_0$, 홈 통과 차수와 고조파, 진입/이탈을 독립 비교한다. 축 위상 기준, 회전 불균일, 필터, 샘플링·안티앨리어싱의 적합성을 확인한다. 이 수식은 Fourier 정의이며 호빙 전체 주파수 예측의 실험적 보증이 아니다.

고주파 원시 파형을 공장 틱으로 점 샘플링하지 않고 에너지 적분, 시간 평균·RMS·피크를 별도 반환한다. 예를 들어 일정 rpm 및 $g=12$에서 $n_h=360$ rpm이면 $f_g=72$ Hz로 계산된다(합성 예). 30 Hz 저역통과를 거친 준직교절삭 데이터는 이 조건의 호빙 토크 진폭 검증에 사용할 수 없다. 샘플링 주파수의 높음만으로 센서 전달 대역폭이 보증되지 않는다. 계측 근거 Klippel et al. (2024) §2.1 위 PMC URL; Li et al. (2025) 아래 §6.

## 5. (c) 최근 호빙 연구와 이웃 분야의 다목적 최적화

### 5.1 2024년 에너지–치형 편차 다목적 실험: 순수 시간 단축과는 다른 문제

Jun Wang, Jun Wang, Jianpeng Dong (2024), “Prediction and optimization of hobbing parameters for minimizing energy consumption and gear geometric deviations”, Advances in Mechanical Engineering, https://doi.org/10.1177/16878132241236374 ; 전체 HTML https://journals.sagepub.com/doi/10.1177/16878132241236374. 이 논문은 기존 M110 원문에 없는 실제 호빙 자료이다.

Table 1–3: 모듈 6 mm, 21치, 치폭 40 mm, 스퍼, 17CrNiMo6 기어, M35 호브(1줄). 두 단계 절삭 중 두 번째 단계의 설정과 응답을 조사했다. 실제 이송의 표 단위가 mm/min이므로 mm/work-rev로 착각하지 않는다. Box–Behnken 설계의 17개 시험, 변수의 이산 수준은 $f=2,5,8$ mm/min, $n=100,125,150$ rpm, $a_p=1.45,2.90,4.35$ mm이다. 전력계는 AITEK AWS2013 3상 AC, 설정 범위 500 V, 50 A, 25 kW. 전력 적산으로 에너지 $E$ (J), 치형·치선·누적피치 편차 $F_\alpha,F_\beta,F_p$ (µm)를 얻었다. 범위는 기기 설정이며 실제 계측 불확도가 아니다. 교정성적·샘플링률·실제 전력 원시 시계열·동기 호브 토크·패스 시간 원시표: not found. 출처 위 논문 Method, Tables 1–3, Figs. 3–5.

통계적 응답곡면은 각 응답 $y$에 대해 다음과 같이 쓸 수 있다.

$$\hat y(\mathbf x)=\beta_0+\sum_i\beta_i x_i+\sum_i\beta_{ii}x_i^2+\sum_{i<j}\beta_{ij}x_ix_j,\qquad
\mathbf x=(f,n,a_p).$$

$y$는 각각 J 또는 µm, 계수 단위는 해당 응답 단위를 설명변수의 단위 또는 곱으로 나눈 값(또는 정규화 좌표의 경우 응답 단위)이다. 논문의 식 (8)–(11)이 실제 적합식이다. 이 식은 상태 내 경험적 평균/응답 모델로 사용하며 순간 축 토크 물리식이 아니다. 적합 실험 공간 밖에서 2차식이 음의 에너지 또는 잘못된 극값을 내지 않는다는 보장은 없으므로 외삽 금지. 기계 전체 에너지를 해석할 때 단위 부품당 시간, 기계 기준전력 및 순절삭에너지를 분리한다.

Table 9의 세 가지 별도 확인 실험 중 에너지 부분을 비교(원문 값 일부 및 계산):

| 목표 | $f$ (mm/min), $n$ (rpm), $a_p$ (mm) | 실측 $E$ (J) | 논문 예측 $E$ (J) | 예측−실측 (J) |
|---|---|---:|---:|---:|
| 최소 E | 8,100,1.45 | 2,843,700 | 2,802,900 | -40,800 |
| 균형 | 5,150,1.45 | 5,217,478 | 5,148,200 | -69,278 |
| 최소 기하 편차 종합지표 | 2,150,1.45 | 12,511,895 | 12,100,000 | -411,895 |

출처: 위 논문 Table 9. 세 잔차의 MAE는 $173991$ J(세 확인 조건을 같은 비중으로 평균, 본 보고서 계산). 이는 논문의 적합 모델과 확인 실험의 비교이지 우리 엔진의 검증이 아니다. 또한 세 조건은 최적화 알고리즘이 선택한 확인점이며, 한 조건(균형점)은 Table 3의 설정에도 등장한다. 따라서 새 소재·새 설비·새 경로로 외삽 성능을 입증하거나 완전히 독립된 입력공간의 테스트라고 부르지 않는다. 표의 $F_c$는 종합 **기하 편차** 지표로, 절삭력 $F_c$ (N)과 의미가 다르다.

이를 시간 관점으로 바꾸면 $b/f$의 치폭 통과 하한에 해당하는 명목 계산은 위 세 조건에서 300, 480, 1200 s이다(40 mm 치폭 전체를 명목 축 이송으로 통과한다고 가정). 접근·오버런·두 패스 중 어느 시간 및 실제 이송 이력이 포함되었는지 없으므로 발표 에너지로 실제 패스 시간 또는 토크를 역산하지 않는다. 실제 치폭 구간의 통과시간 실측: not found.

### 5.2 운영연구/경제학적 목적함수의 올바른 이전

공정 엔진에서 최적화하는 목적은 기계적 힘 자체보다 의사결정에 유용한 비용·생산량·품질이다. Wang et al. (2024) 위 논문은 다목적 입자군 최적화와 응답곡면을 이용하여 에너지와 기하 편차의 trade-off를 제시한다. 아래는 우리 목적함수의 제안이다.

$$\min_{\mathbf u}\ (T_{\rm occ},E_{\rm grid},C_{\rm part}),\quad
C_{\rm part}=c_t T_{\rm occ}+c_e E_{\rm grid,kWh}+c_w\Delta W+c_r\Pr({\rm reject}\mid\mathbf u).$$

$\mathbf u$ (이송·속도·깊이·상태의 레시피), $c_t$ (통화/s), $c_e$ (통화/kWh), $\Delta W$ (정의된 마모 소모 단위), $c_w$ (통화/마모 단위), $c_r$ (통화/불량 부품), $T_{\rm occ}$ (s/부품 또는 s/사이클, 분모 일치), $E_{\rm grid,kWh}$ (kWh/동일 분모). 이 식의 가격·마모 분포·불량 확률은 공장 실측/경제 데이터로 독립 설정한다. 문헌의 에너지 실험이 불량확률이나 공장 가격을 입증하지 않는다(not found).

제약 예: 목표 치형 허용 편차, 장비의 회전수/이송/가속 한계, 검증된 정격 및 모델 적용영역. 정적 예측 토크와 동적 과부하를 구별한다. 모델 불확실성이 커서 한 후보의 제약 충족을 판단할 수 없으면 승인 대신 보류 상태를 내보낸다. 후보의 경제적 우열은 동일한 생산 경계와 동일한 비용 분모에서 계산한다. 이 제안은 Pareto 접근의 구조를 전용한 것으로 해당 논문의 최적 운전값을 레시피로 채택하는 것이 아니다.

### 5.3 최근 자동차·로봇·내식 기어 연구가 보여주는 적용영역의 분리

| 연구/조건 | 확인된 관측 | 우리 축약 모델에서의 한계 |
|---|---|---|
| Ueda, Sakurai, Takagi, Ishizu & Yan (2024), Transactions of the JSME 90(930), 23-00294, https://doi.org/10.1299/transjsme.23-00294 | Cr-Mo강, 초경 호브, 200–2450 m/min 고속 시험, 별도 400–1200 m/min에서 최대 30개 가공을 조사. 저자는 고속에서 표면층 경도 증가를 보고. 공개 초록 확인. | 절삭 속도 변화가 재료 상태 출력에도 영향을 줄 수 있다. 2450 m/min을 일반 호빙 허용 속도나 검증된 토크 영역으로 등록하면 안 됨. |
| Rheinheimer, Souza & Zeilmann (2026-11-05), International Journal of Advanced Manufacturing Technology, https://doi.org/10.1007/s00170-026-19454-y | 발행사 색인 초록: AISI 304, TiAlN 초경 호브, 180/240/300 m/min, 냉각/비냉각 오일, $V_{B,max}<200$ µm 관리; 경도 241–255 HB, 잔류응력 산포로 전역 최적 조건 단정 불가. 원문 재열람 실패. | 냉각·재료·마모를 영역의 축으로 추가. 이 수치는 호빙 부하 계수·토크 한계가 아님. |
| Hendricks et al. (2024), Procedia CIRP, https://doi.org/10.1016/j.procir.2024.08.233 | 전동화 용도 20MnCr5 피니언 250개, 공구/공작물측 가속도 및 치면 측정, 5개 시험점. | 품질 관측과 하중 예측을 분리. 새로운 소재·속도·공구·편심 조건에 대한 독립 시험 필요. |

상기 조건들의 합집합을 한 재료/공구의 유효 영역으로 사용하지 않는다. 특히 윤활·날끝 반경·속도·공구 상태가 고정되지 않으면 평균 비절삭에너지의 보편적 상수가 있다는 근거는 not found. 가능한 한 동일 소재 로트와 공구·냉각 조합에서 교정 후, 검증된 조건들 사이에서만 보간한다. 직교 절삭에서 측정된 $h$의 범위는 호빙의 축이송 $f_a$ 범위가 아니다.

## 6. (d) 데이터 원장 — 새 직접 자료와 인접 분야의 공개 원시 파형

### 6.1 추가 직접 호빙 계측 사례와 기존 공개 토크 자료

| 출처 | 정확한 위치·관측 | 계측 불확도·사용 범위 |
|---|---|---|
| Kaçal, Gülesin & Ulaş (2008), J. Fac. Eng. Arch. Gazi Univ. 23(4), 795–800, https://dergipark.org.tr/tr/download/article-file/75756 | p.797–799, Table 1, Figs. 6–8. AISI 8620 160 HB, 스퍼 모듈 2.25 mm·50치·18 mm 치폭, 무코팅 HSS, 건식, $v_c=27.5,33.22,38.5,41.8$ m/min, $f_a=0.4,1$ mm/work rev. Fig. 6은 가공 시작~끝에서 공작물 매 회전의 평균 3축 힘(N)을 기록; 이송방향 힘은 약 20회전에서 최대. | Kistler 9272A 4성분 장치 사용, 하지만 공개 Fig. 6은 힘이지 순간 Mz 토크가 아님. 축 위치·호브 외경·회전별 원시 CSV·교정 불확도·시간(초) not found. 그림 원좌표 미확인. 진입/이탈 외형 비교용 후보. |
| Wang et al. (2024), https://journals.sagepub.com/doi/10.1177/16878132241236374 | Tables 1–3 및 9, 3상 적산 에너지 J, 치면 편차 µm, 실험 및 확인점. | 에너지/품질 보조 검증에 사용. 원시 토크·시간 이력 및 교정 불확도 not found. |
| Hendricks et al. (2024), https://publications.rwth-aachen.de/record/1005658/files/1005658.pdf | Tables 1–2, Fig. 1, 전체 공정의 12.8 kHz 가속도 기록, 20MnCr5 250개, 기어/호브 모듈 1.7 mm, 24치, 1줄·12홈·60 mm 호브 외경. Table 3 치형 추정 MAE. | 가속도·치형 데이터이며 축 토크가 아님. 공개 원시 파형 파일·개별 패스시간 초 단위 표·센서 교정 불확도 not found. |
| Klocke et al. (2012), Gear Technology, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf (기존 원문 자료) | Fig. 7 호브 회전각별 실제/계산 스핀들 토크. | 원시 파형 및 실험 교정성적 not found; 기존 원문의 상세 조건을 참조. |
| Duta, Geonea, Popa & Sass (2022), Applied Sciences 12, 8027, https://doi.org/10.3390/app12168027 (기존 원문 자료) | Table 3, Fig. 4 실제 토크 및 조화식. | 기존 원문에 상세히 기재. 이번에는 재디지타이징하지 않음. |
| Soares et al. (2021), IJAMT, https://doi.org/10.1007/s00170-021-08331-5 ; https://doi.org/10.21203/rs.3.rs-663069/v1 (기존 원문 자료) | Fig. 7 황삭 130 s, 정삭 35 s, 전체 200 s(기존 M110 원문에 기록된 실측 시간 경계). | 입력 경로·실제 축 이력·시간 교정 불확도 not found. 수치를 기존 원문에서 재인용, 새 독립 검증은 아님. |
| Nabekura et al. (2006), Mitsubishi Heavy Industries Technical Review 43(3), https://www.mhi.com/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e433/e433041.pdf (기존 원문 자료) | Fig. 8–9, 14.3 s/사이클 사례(기존 원문에 기록). | 제조사 실증, 전체 스트로크·보조시간·계측 불확도 not found; 패스시간으로 치환 금지. |

이번 시각에서 새로 발견한 자료 중 **완전한 직접 호빙 토크 파형 + 실제 가공시간 + 교정 불확도**의 동시 공개 사례는 not found. 기존 원문을 중복 조사하지 않기 위해 기존 토크/시간 그림 위치만 연결했다. Kaçal 등의 2008년 자료는 최근 문헌이 아니라 인접 밀링용 동력계를 실제 호빙에 확장한 선행 사례라서 포함했다.

### 6.2 인접 분야의 원시 계측 공개 자료를 엔진 검증의 단계별 자산으로 활용

| 데이터 / 서지 | 파일과 관측 단위 | 할 수 있는 것 / 할 수 없는 것 |
|---|---|---|
| Klippel et al. (2024), IJAMT 135, https://doi.org/10.1007/s00170-024-14597-2 | Table 13의 pCloud Process forces 링크, time(s), $F_p,F_f,F_c$(N), cutting test data, 날끝 스캔·칩 사진. Appendix Tables 17–20, 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ | 계수 재추정, 소재·속도별 교차검증, 힘 단위/오프셋 및 필터 테스트. 호빙 순간토크 검증 불가. 30 Hz 필터 후 1.1 kHz 기록. 개별 실험 불확도 not found. |
| Li, Zheng, Xu, Zhu, Liu, Jiang, Sun & Ning (2024), Data in Brief 55, 110703, https://doi.org/10.1016/j.dib.2024.110703 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ | JUST_CAS_milling, 115개 샘플 중 15개 계수교정용 슬롯 절삭, 100개 조건 조합; 힘·진동·소음·전류, 7030 알루미늄 및 CK45. Mendeley Data V1 https://data.mendeley.com/datasets/8jk3kyxmbn/1, G1_01.xlsx 등. | 독립 교정/검증 분할 및 동시 신호 처리. 동일 공구로 시험 순서가 마모에 교란될 수 있다고 저자가 명시. 전류만으로 유효전력 확정 금지. 절대 계측 불확도 not found. |
| Li, Wang, Wang, Xin, Yuan & Zhang (2025), Scientific Data 12, 16, https://doi.org/10.1038/s41597-024-04345-2 | QIT-CEMC, Ti6Al4V 밀링 68개 샘플, 각 약 500만 행, Kistler 9170B251 회전 동력계 10 kHz, 힘/진동 1 kHz 저역통과. Data Records, Fig. 8, Force and torque data의 TXT 5열: 시간·3축 힘·토크. https://github.com/wwz456/QIT-CEMC-dataset/blob/main/README.md ; 배포 안내 https://www.qlit.edu.cn/datasets2/ | 회전 토크 파형 처리, 주기 평균·RMS·마모 관측, 파일 포맷/누락/복원 테스트. 원문은 진입·이탈·경로 전환의 일부 데이터를 전처리에서 제외하므로 전체 패스시간 검증에는 원시/전처리 상태 확인 필요. 교정 확장 불확도 not found. 호빙 계수/검증 대체 금지. |
| Piecuch & Żabiński (2025), Scientific Data 12, 650, https://doi.org/10.1038/s41597-025-04923-y | 42CrMo4 밀링, 14개 공구의 초기~고장, 968개 밀링 사이클, 진동·전류 원시 및 집계 데이터. | 서로 다른 공구 전체를 남기는 그룹 분할, 마모 상태 추적 구조. 직접 토크/유효 전력·호빙 수명으로 전용 금지. 토크 계측 불확도 not found. |

QIT-CEMC의 배포 페이지와 README, JUST_CAS의 Mendeley 파일 목록은 확인했지만 실제 대형 파일을 내려받아 실행하지 않았다. QIT-CEMC의 구체적 파형 토크 최대값·각 시험의 실제 교정 오차는 not found. 논문이 공개한 센서 사양, 샘플링 및 필터는 측정 불확도와 다른 정보이다. 다운로드·라이선스·해시를 확인한 후 데이터 원장에 등록하고, 파형의 토크 단위를 원파일 헤더 또는 데이터 설명서에서 확인한 뒤 사용한다. 논문이 힘과 토크를 측정한다고 해서 모든 기록이 동기화된 실제 CNC 축각을 포함한다고 단정하지 않는다.

## 7. (e) 이웃 분야에서 배울 독립 검증: 검증 세트를 실험 단위로 봉인

### 7.1 최근 호빙 ML의 교훈: 무작위 분할만으로 새 설비나 레시피 검증을 할 수 없다

Hendricks et al. (2024), Procedia CIRP 126, 531–536, https://doi.org/10.1016/j.procir.2024.08.233 ; 대학 공개 PDF https://publications.rwth-aachen.de/record/1005658/files/1005658.pdf. 이 연구는 250개 피니언을 대상으로 다섯 시험점(기준, 높은 이송, 한 번 절삭, 두 런아웃 조건)을 사용한다. 예를 들어 기준 두 패스의 절삭속도는 150/200 m/min, 이송은 2.5/2 mm(논문 표기), 높은 이송점은 4/3 mm, 실제 공정의 가속도 샘플링 12.8 kHz이다. Table 3의 MAE는 신경망/회귀 순으로 전체 치형 편차 2.5/2.39, 치선 편차 2.1/1.45, runout 5.5/4.58(치형 편차의 단위 문맥상 µm; Table 3 자체에는 단위 열이 없음). 회귀 MAE는 같은 적합 데이터이고 신경망은 k-fold 시험 데이터를 사용하므로 두 수치만으로 신경망이 열등하다고 결론내리지 않는다. 저자는 더 큰 데이터와 속도 등 추가 영향인자 시험이 필요하다고 결론낸다. pp.535–536 및 Table 3.

우리 엔진은 다음 세 검증 수준을 제안한다.

1. **구현 검증:** 합성 운동, 단위, 에너지/질량 보존, 위상 적분, 저장·복원. 외부 자료 없이 계산 가능한 항등식과 수치 수렴만 승인.
2. **교정 검증:** Klippel 및 JUST_CAS 등의 교정·시험 절삭 자료. 동일 소재의 다른 시험을 남겨 local force law 및 처리 방법을 확인. 호빙 자체의 외부 검증은 아님.
3. **응용 검증:** 특정 기어·공구·설비의 전체 신규 호빙 패스. 같은 공구/로트의 수백 개 파형 창을 무작위로 교정과 검증에 섞지 않는다. 별도의 공구·로트·레시피 그룹을 보류하고 장비 이전 여부는 별도 평가한다.

최근 범용 V&V의 근거: NASA-STD-7009B(2024) https://standards.nasa.gov/node/263 는 프로젝트가 수용 기준을 정의하고 모델 생애주기와 신뢰도를 관리하도록 하는 표준이다. NASA-HDBK-7009B(2026-02-03) https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 는 실행 지침과 사례를 제공한다. 두 자료는 호빙에 법적으로 적용되는 표준이 아니라, 다양한 공정에 적용할 수 있는 승인 구조의 참고 자료이다.

### 7.2 공개 데이터 후보의 검증 계약

| 케이스 | 교정에서 제외할 단위 | 입력 역사 / 예측값 | 오차 및 승인 가능 범위 |
|---|---|---|---|
| A — Klippel Ck45 | 예: 원시 force 파일 전체 및 특정 속도·이송 조합의 반복 세트 | 별도 Table 13 파일과 Appendix Table 18의 실제 시험 조건, $h=f$·폭·속도·날끝 상태를 읽고 $F_c,F_f$를 예측. | 힘 MAE/RMSE N, 시간축/평균 구간 고정. 30 Hz 필터 이후 비교. 호빙 자체 토크 승인 불가. |
| B — QIT-CEMC | 최소 개별 가공 기록 전체, 별도 공구 ID가 실제로 있으면 공구 전체 | 데이터 배포 시 Table 3 및 Fig. 8에 대응한 시간, 설정, 마모 상태. 힘·토크 파형/RMS 예측이나 처리. | N, N·m, s. 필터/전처리 상태 확인. 새 공구 일반화가 가능한 공구 ID의 수와 동기 각도 이력은 not found. |
| C — Wang 호빙 | Table 3 교정, Table 9 확인의 세 시험 결과는 적합에 투입하지 않음 | 실제 공개 조건 $f,n,a_p$와 동일한 장비·소재·기어의 에너지 응답 모델. | J, µm. 동일 설정 재시험을 포함하므로 확인 검증에 한정, 패스시간/토크 미승인. 이미 관측값을 읽었으므로 진정한 블라인드 검증은 아님. |
| D — 직접 호빙 | 신규 공구·소재 로트에서 만든 전체 패스와 동기 이력을 별도 보관 | 아래 현장 봉인 시험. | s, N·m, J, mm³ 및 µm. 현장 참조 데이터가 확보되기 전 상태는 pending/not found. |

근거 및 자료 위치: A https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; B https://doi.org/10.1038/s41597-024-04345-2 ; C https://journals.sagepub.com/doi/10.1177/16878132241236374 ; D 검증 설계 참고 https://standards.nasa.gov/node/263. 사례 A–C는 다운로드 또는 실제 모델 실행 전의 구체적인 재현 계획이다. 모든 입력과 원시 출력이 준비된 완전한 직접 공개 호빙 블라인드 사례는 not found.

### 7.3 신규 현장 봉인 시험 제안 — 변수 이송 및 홀드가 있는 1패스

시간 L0를 시험하는 합성 입력 예이며 실제 운전 조건 승인이나 실측 결과가 아니다. 작업자는 안전·간섭·공구 재료를 검토한 뒤 실제 시험 조건으로 대체하고 고정한다. 이전 일반 조사에 있던 상수 이송 사례와 달리 이번에는 변경 이력 및 HOLD 처리, 공장 틱과의 경계 검증을 목표로 한다.

| 항목 | 합성 입력 및 계측 계약 |
|---|---|
| 기어 | 스퍼, $m_n=2$ mm, $z=36$, $b=20$ mm, 소재 Ck45 예시(실제 로트/경도/가공 상태를 기록). |
| 호브 | $s=2$, $g=12$, $D_h=80$ mm(가상의 공구, 실제 성적서 및 접근 길이 검증 후 사용). |
| 물리 경계 | 축방향 $q=0$~$36$ mm, 진입/정상/이탈을 CAD에서 독립 생성. $L=36$ mm는 예시의 외부 고정값이며 실제 기하에서 계산한 권장 스트로크가 아니다. |
| 명령 이력 | $n_h=360$ rpm으로 이미 동기화된 상태. $0\le t<20$ s에 $f_a=1.5$ mm/work rev, $20\le t<24$ s에 feed hold, $t\ge24$ s에 $f_a=2.4$ mm/work rev. |
| 계측 이력 | 엔코더 $x_a(t),\theta_h(t),\theta_g(t)$, 명령·실제 속도, hold 이벤트, 토크/전력·무부하 기준, 실제 제거 체적/질량 및 마모. |
| 동기/재료 가정 | 순간 이송 변경은 코드 검증용 이상화. 실제 기계에서는 사전 교정한 가감속 모델/측정 이력으로 교체. HOLD 중 새 제거체적 0으로 가정하며 접촉 마찰·잔삭 가공이 발생하면 모델 검증 대상에서 분리. |

예측 계산: $n_g=20$ rpm, 첫 구간 $v=0.5$ mm/s이므로 20초 후 $q=10$ mm. 4초 hold 동안 진척 0. 이후 $v=0.8$ mm/s, 남은 26 mm를 32.5초에 통과, $T_{\rm pass}=56.5$ s, 축 이송 활성시간은 52.5 s. 이는 해석 검증값이다. 임의의 30초 공장 틱이라면 두 번째 틱의 26.5초 시점에 패스 완료 이벤트를 생성하여 나머지 3.5초를 다음 상태에 넘겨야 한다. 30초는 합성 테스트 설정으로, 물류 틱을 모든 공장 공정에 적용해야 한다는 주장이 아니다. 주파수 $f_g=72$ Hz, 가상 창성 회전비 및 전체 홀드 기간의 호브 위상을 저장한다.

실제 검증에서는 시험자가 명령 이력, CAD, 교정계수/구동손실, 공구·소재·계측기 명세를 먼저 제공한다. **예측 모드**는 실제 완료시간/실측 이송 결과를 보지 않고 제어기 모델로 계산한다. **재생 모드**는 사후 실제 이송을 받아 부하만 독립 평가한다. 재생 모드에서 실측 완료시간이 이미 입력에 들어있다면 시간 검증으로 집계하지 않는다. 두 모드를 분리해야 예측과 관측의 순환을 피할 수 있다.

토크 예측 입력은 CAD 미절삭 칩 이력과 동일 조건 독립 계수; 에너지는 측정된 무부하와 구동 모델. $K$의 실측 교정 및 실제 CAD 입력이 없으므로 이 예시의 토크 수치/실측 오차/공구 안전성은 not found. 인접 계수로 임의 수치를 생성해 실험 결과로 표시하지 않는다. 참조 근거 Ward et al. https://doi.org/10.1007/s00170-021-07211-2 ; Klippel et al. https://doi.org/10.1007/s00170-024-14597-2 ; NASA https://standards.nasa.gov/node/263.

### 7.4 오차 단위, 불확도, 사전 허용오차

주 관측량은 패스시간 $T$ (s/pass), 순절삭 평균 토크 $\bar M$ (N·m), 기계 전체 에너지 $E_{\rm grid}$ (J/pass), 제거 체적 $V$ (mm³/pass). 선택 관측량은 동일 대역폭 RMS/피크 토크, 각 차수별 토크 진폭, 품질 편차 (µm). 동일 경계의 실측 $y_i$, 동결 예측 $\hat y_i$, $e_i=\hat y_i-y_i$. 독립 패스 개수 $N$과 파형 표본 개수 $N_s$를 따로 보고한다.

$$\operatorname{MAE}_{pass}=\frac1N\sum_{i=1}^N|e_i|,\qquad
\operatorname{RMSE}_{time}=\sqrt{\frac{\sum_k \Delta t_k(\hat M_k-M_k)^2}{\sum_k\Delta t_k}}.$$

첫 식의 단위는 관측량의 단위, 둘째는 N·m이고 분모는 유효 비교 시간(초)이다. 정규화가 필요하면 사전 고정된 $M_{\rm ref}>0$ (N·m)로 나눈 $100\operatorname{RMSE}_{time}/M_{\rm ref}$ (%)를 사용한다. 피크 비교는 같은 대역폭과 경계의 최대 절댓값; 실제 변속의 에너지는 $\sum_k M_k\omega_k\Delta t_k$ (J)로 적산. 시간 평균과 에너지 가중 평균은 다른 지표다. MAE 정의의 호빙 응용: Hendricks et al. (2024) Eq. 6, 위 공개 PDF. 나머지 정의는 본 보고서의 명시적 비교 제안.

불확도는 JCGM 100:2008 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e 의 측정 불확도 원리와 NASA-STD-7009B https://standards.nasa.gov/node/263 의 용도별 신뢰도 관리에 근거한다. 서로 독립으로 확인된 경우 예시 결합 표준불확도:

$$u_{\rm val}^2=u_{\rm sensor}^2+u_{\rm input}^2+u_{\rm param}^2+u_{\rm num}^2+u_{\rm align}^2+u_{\rm digit}^2,\quad U=k u_{\rm val}.$$

각 항과 $U$는 같은 관측 단위. 센서 교정·반복성·동기 지연, 입력 및 계수 공분산, 격자 오차, 정렬, 그림 디지타이징 불확도를 분리한다. 상관된 항에는 공분산을 포함한다. $k$는 지정한 포함 확률 및 분포에 맞춰 정하며 임의로 크게 잡아서 모델 오차를 합격시키지 않는다.

허용오차를 정하는 방식(제안):

- 공정 계획 담당자가 병목 설비 1일 가용시간과 허용 처리량 오차를 정한다. 단일 설비 단일 작업의 근사 처리량 $R=H/T_{\rm occ}$ (개/일), $H$ (s/일), $T_{\rm occ}$ (s/개). 시간오차의 허용 범위는 이 식의 역산으로 정하되 혼합제품·병렬 설비는 실제 스케줄링 모델을 사용한다. 예시 $T_{\rm ref}=60$ s, 사전 허용 시간오차 5%이면 $\tau_T=3$ s. 이 5%는 임의의 예시이지 호빙 표준이 아니다.
- 에너지 오차 $\tau_E$는 비용에 허용된 오차를 고정 전력단가로 환산한다. 토크 오차 $\tau_M$는 해당 장비의 정격, 계획 목적 및 허용 여유에서 정한다. 동적 피크 안전성은 실제 동특성·안전 검토가 없는 상태에서 승인하지 않는다.
- 데이터 수집 전에 예측과 비교 구간, 필터, 주/부 관측량, 기준값, 허용오차, 결측 처리, 샘플 수 및 시험 중단규칙을 문서화한다. 결과를 본 뒤 바꾸면 새로운 검증 세트를 요구한다.
- 각 주 관측량에 대해 보수적 가드밴드 예시 $|e|+U\le\tau$이면 합격, $|e|-U>\tau$이면 불합격, 나머지는 보류. 여러 패스 RMSE를 판정할 때는 그 통계량 자체의 불확도를 별도로 구한다. 출처의 불확도 계산 원리와 우리 판정식은 구별한다.

호빙의 보편적 $\tau_T,\tau_M,\tau_E$, 위 공개 실험들의 전체 결합 불확도는 not found. 값이 빠진 상태는 추정 수치로 메우지 않는다.

## 8. 공통 물리 엔진에 이전할 설계 및 구현 결정

공통 엔진은 다음의 서로 다른 자산을 연결하면 금속가공 이외에도 재사용할 수 있다는 제안이다. 구동기의 궤적 제한은 운반/조립 축에도 전용 후보, 국소 작용량 적분과 관측 분리는 배터리·코팅·열 공정에도 구조적으로 전용 후보이다. 호빙 절삭계수의 수치가 다른 공정의 물리계수로 옮겨가는 것은 아니다. 디지털 트윈 시스템 분리의 근거: Kibira et al. (2024), WSC, https://www.nist.gov/publications/building-digital-twin-cnc-machine-tool ; 검증의 공통 구조: NASA (2024/2026) 위 URL.

| 객체 | 추가 필드/기능 | 전용 대상/경계 |
|---|---|---|
| MotionModel | command_history, actual_history, controller_id, feed_denominator, axis_limits, hold_events, phase, calibration_id | CNC, 조립 및 이송 제어기. 명령/실측 구별. |
| MaterialTransition | stock_before/after, swept_contact, chip_thickness_hist, removed_volume, mass_balance | 제거 공정, 형상 차집합. 다른 물질변화는 독립적인 보존/반응식을 사용. |
| ForceLaw | local_frame, $K$ 또는 Kienzle 계수 짝, calibration_method, material/tool/coolant/wear/speed/thickness envelope, covariance | 금속 절삭끼리 조건부 구조 전용. 계수·유효 영역 독립. |
| ObservationOperator | torque_sensor_id, zero_offset, filter, bandwidth, axis_transform, delay, measured_power_boundary, uncertainty | 센서 관측과 실제 상태 분리, 공정 독립. |
| ValidityContract | intended_use, prediction_vs_replay, evidence_tier, heldout_group_ids, metrics, frozen_tolerance, source_URLs, result_status | 관측량별 승인. 한 조건의 에너지 합격을 전체 토크/품질 합격으로 전파하지 않음. |
| OutputPort | occupied_time_s, active_cut_time_s, removed_volume_mm3, angular_mean_torque_Nm, time_mean_torque_Nm, dynamic_peak_status, energy_J, quality_status | 공장 스케줄러에는 적분량과 완료 이벤트, 정밀 제어에는 별도 미세 파형. |

구현 단계(우선순위 제안): 기존 L0를 가감속/hold 이벤트로 보완 → 체적보존 L1 및 두께 분포의 압축 테이블 → 독립 계수 교정 → 평균 부하 및 전력 관측 → 미세 위상/동특성의 필요 여부를 용도별 결정 → 실제 전체 호빙 패스의 봉인 시험. ML 잔차나 다목적 최적화는 이 경계들이 고정된 뒤 도입한다. 수치적 통과와 실험적 통과를 별도 기록한다.

예시 증거 등급: SYNTHETIC(해석/코드 검증), ADJACENT(이웃 공정 실측), HOBBING_AGGREGATE(호빙 직접 적산/요약), HOBBING_TRACE(호빙 원시 파형 또는 그림), HOBBING_HELDOUT(독립 신규 완전 패스). 이것은 본 프로젝트용 제안 분류로 문헌의 표준명은 아니다. 단일 자료가 여러 관측을 제공할 경우에도 관측량별 검증 상태를 부여한다. 모델 적용 범위를 벗어나면 단순히 모든 값을 null로 하지 않고 운동학만 계산 가능, 평균 부하 보류, 동적 피크 미검증 등으로 구분한다.

## 9. 결론, 확인되지 않은 사항

1. 2021–2026년 CNC 이송 예측 연구의 핵심 전용은 제어기 상태 모델이다. 직선 상수 속도 모델은 유지하고 실제 속도·가감속·동기·hold가 필요한 상황에만 승격한다.
2. 2024년 독립 절삭 실험의 계수와 원시자료는 물리적으로 의미 있는 교정 후보를 제공한다. Ck45 및 Ti6Al4V의 Kienzle 값은 해당 직교 절삭 조건의 결과이며 직접 호빙 계수의 범용값이 아니다.
3. 호빙에서 에너지와 치형 편차에 대한 2024년 직접 확인 실험은 공개되었다. 그러나 전체 패스 원시 시간과 직접 토크를 함께 갖추지 않았으므로 에너지 응답 모델의 검증으로 한정한다.
4. 2025년 공개 밀링 회전 토크 자료는 센서 처리와 위상·마모 평가 구조를 검증할 후보이다. 토크 파형의 공정 전용은 금지한다.
5. 2026년 최신 고속·냉각 호빙 및 로봇/공작기계 시간 최적화 자료는 모델 적용 영역에 속도, 냉각, 재료, 가감속, 마모를 추가해야 함을 시사한다. 2026년 특정 고속 호빙 논문의 전체 원문은 재열람 실패하여 초록 수준 이상의 수치 주장을 하지 않았다.
6. 측정 교정 불확도와 전체 동기 입력 및 관측이 포함된 공개 독립 호빙 완전 패스, 직접 호빙용 속도·마모·재료별 보편 계수, 동적 피크 안전 허용오차는 not found. 실제 신규 시험·원시 데이터 재분석·그림 디지타이징·우리 코드의 외부 검증은 수행하지 않았다.

결론은 **채택 제안: 명령/실제 분리 및 가감속 시간·보존형 재료 진행 / 조건부 채택 제안: 독립 교정된 절삭법칙과 관측 필터 / 보류: 호빙 수치 계수의 일반화, 동적 피크, 절대 정확도·품질·경제적 최적 운전 승인**이다. 프로젝트 소유자가 모델 용도와 허용오차를 결정하기 전에 합성 예제 값을 기본 승인값으로 넣지 않는다.

## 10. 최종 표 — 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경할 항목 | 이웃 분야의 근거 및 적용 조건 |
|---|---|
| 상수속도식 위에 장비별 실제 이송/가감속·hold 어댑터 | Ward et al. (2021) https://doi.org/10.1007/s00170-021-07211-2 ; Endo & Sencer (2022) https://doi.org/10.1016/j.cirp.2022.04.017 ; Xu et al. (2026) https://doi.org/10.1016/j.jmapro.2026.01.016 |
| 장비별 학습은 단순 모델 이후, 미래 관측 누설 금지 | Sun et al. (2022) https://doi.org/10.1016/j.rcim.2021.102293 ; Chien et al. (2024) https://doi.org/10.1016/j.cirpj.2023.11.007 |
| 독립 직교절삭 계수 데이터와 속도별 $k,m$ 짝 저장; 호빙 검증 별도 | Klippel et al. (2024), Tables 19–20 및 Table 13 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |
| 제거체적만이 아니라 칩두께 분포의 체적 가중 에너지, 작은 칩의 예외 | Klippel et al. (2024), Eq. 4–5 및 Fig. 27 https://doi.org/10.1007/s00170-024-14597-2 ; 직접 호빙 기하 https://doi.org/10.1016/j.cirp.2021.04.082 (축약식은 본 보고서의 유도) |
| 마모·접촉·런아웃의 독립 계수 식별, 설계행렬 rank 검사 | Mammadov et al. (2024) https://doi.org/10.1016/j.cirpj.2024.01.009 ; Priest et al. (2024) https://doi.org/10.1016/j.cirpj.2024.09.010 |
| 전력/토크/진동의 독립 관측 모델 및 같은 경계의 에너지 적산 | ISO 14955-2 https://www.iso.org/standard/66354.html ; Bakhshandeh et al. (2024) https://doi.org/10.1016/j.cirpj.2024.01.005 ; Peng et al. (2025) https://doi.org/10.1016/j.measurement.2025.117408 |
| 고주파 파형 파일 처리의 이웃 공정 테스트 자산 등록 | Li et al. (2025), Fig. 8 https://doi.org/10.1038/s41597-024-04345-2 ; https://github.com/wwz456/QIT-CEMC-dataset/blob/main/README.md ; JUST_CAS https://data.mendeley.com/datasets/8jk3kyxmbn/1 |
| 직접 호빙의 회전별 진입·이탈 힘과 기존 토크/가공시간 근거 유지 | Kaçal et al. (2008), Fig. 6 https://dergipark.org.tr/tr/download/article-file/75756 ; Klocke et al. https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; Soares et al. https://doi.org/10.21203/rs.3.rs-663069/v1 |
| 에너지·시간·치형 편차·비용을 Pareto/제약 문제로 분리 | Wang et al. (2024), Tables 3 및 9 https://journals.sagepub.com/doi/10.1177/16878132241236374 |
| 속도·냉각·표면 상태·마모 영역을 분리하여 외삽 금지 | Ueda et al. (2024) https://doi.org/10.1299/transjsme.23-00294 ; Rheinheimer et al. (2026) https://doi.org/10.1007/s00170-026-19454-y (초록 수준) |
| 품질 센서 모델의 그룹 검증 및 새 공구/조건 봉인 | Hendricks et al. (2024) https://publications.rwth-aachen.de/record/1005658/files/1005658.pdf ; Piecuch & Żabiński (2025) https://doi.org/10.1038/s41597-025-04923-y |
| 공정 독립 상태·계측·검증 어댑터와 용도별 사전 판정 계약 | Kibira et al. (2024) https://www.nist.gov/publications/building-digital-twin-cnc-machine-tool ; NASA-STD-7009B (2024) https://standards.nasa.gov/node/263 ; NASA-HDBK-7009B (2026) https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; JCGM 100 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
