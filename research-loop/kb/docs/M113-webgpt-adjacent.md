---
id: M113-webgpt-adjacent
question_id: M113
domain: manufacturing-processes
source: webgpt-adjacent
title: 프레스 스트로크의 성형력과 유압 에너지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — HYDRAULIC_PRESS 행의 공정 모델·실측 연결 한계
---
# M113 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M113 보완 연구 — 판재 성형 스트로크 에너지 모델을 유압 구동, 로봇, 사출성형, 공동 시뮬레이션 및 통계·운영 최적화 관점에서 다시 설계하기

조사 기준일: 2026-11-29. 대상 기간: 2021–2026년 공개 연구 중심. Deep Research 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M113/webgpt.md 를 GitHub 플러그인으로 읽고, 기존에 다룬 ISO 14955, 직접 프레스 실험, 펌프 정상상태 효율 지도, Brose 자료, 검증 원칙의 반복을 최소화하였다. 아래는 일반 조사를 대체하는 보고서가 아니라 그 위에 얹는 이웃 분야의 연구 결과다.

## 0. 결론과 증거 수준

**추천: 성형 부하 모델과 구동계 모델을 분리한 모드별·4상한 에너지 포트 모델(mode-dependent four-quadrant energy-port model).** 기존 M113의 구간별 에너지 적산기를 버리지 않고, 다음 세 가지를 추가한다.

- 첫째, 프레스의 구동 회로 종류와 작동 모드에 따라 부하/속도별 손실과 회생 경로를 선택한다. 펌프 제어, 밸브 제어, 전동 서보, 병렬 전기–유압 혼합 구동에 공통 효율 상수를 넣지 않는다. 건설기계 실험 https://doi.org/10.1115/FPMC2021-68797 ; https://doi.org/10.1186/s10033-025-01278-8 ; 최근 직접 연결 사례 https://doi.org/10.1016/j.energy.2026.140017 .
- 둘째, 유압 포트의 압력·유량, 기계 포트의 힘·속도, 전기 포트의 실제 전력을 별도 단위와 부호로 기록한다. 공동 시뮬레이션에서 접속점의 에너지 잔차를 계산하고 이벤트 안쪽의 작은 시간 간격으로 적분한다. 해양·시스템 시뮬레이션 분야의 ECCO 방법과 FMI 3.0.2 명세가 근거다. https://www.sintef.no/en/publications/publication/2365962/ ; https://fmi-standard.org/docs/3.0.2/ .
- 셋째, 로봇·사출성형에서처럼 장치·레시피·운전 상태·부하·시간 이력에 따라 독립 실험을 설계하고, 성형력과 최종 두께 및 형상은 에너지와 다른 정답지로 검증한다. 부품·설정·실험 단위로 통째로 보류한다. https://doi.org/10.1016/j.rcim.2020.102046 ; https://b2share.eudat.eu/records/fkk68-zyf30 ; https://doi.org/10.1007/s11740-026-01426-6 .

| 요구사항 | 이번 시각에서 새롭게 보강되는 부분 | 판정 |
|---|---|---|
| (a) 계측 경계 | 모터 축/DC 버스/그리드, 실린더/작업부, 소재 상태, PLC 이벤트의 별도 동기화 | 실측 선례 및 구현 권고 |
| (b) 방정식 | 4상한 손실 지도, 다중 액추에이터 압력차 손실, 저장상태, 접속 에너지 잔차 | 물리 정의 + 문헌 기반 제안 |
| (c) 계수 | 부하·속도에 따른 실제 구동 효율의 큰 변화, 회생 시스템별 분모와 시험 조건 | 타 분야 실측, 프레스 계수로는 전용 불가 |
| (d) 공개 데이터 | 건설기계 시험대의 압력/변위와 전력 그림, 공개 유압 액추에이터의 실제 ADC CSV 확인, 공정 단계 동기 CSV와 로봇 데이터 | 부분 검증 자원 발견; 모든 조건을 만족하는 직접 프레스 원시 데이터는 not found |
| (e) 보류 검증 | 기종/부하/레시피 그룹 단위 봉인, 상태별 오차, 계측 및 불확도 구분, 실제 보류 파일 후보와 신규 프레스 시험 계약 | 계획 수립; 실제 독립 검증 결과 not found |

판정 용어: **확립** = 물리적 정의·명시된 규격, **실측** = 해당 연구 장치에서 보고한 실험값, **통상** = 확인된 연구·산업 방법론, **조건부** = 모델·기기·데이터 조건에 의존, **제안** = 이 보고서에서 TAKT에 맞춰 정한 설계, **not found** = 조사 범위에서 요구 조건을 충족하는 근거 미확인. 다른 장비에서 측정된 수치를 판재 프레스의 일반 기본값으로 승인하지 않는다.

가정: 냉간 판재 성형, 스트로크를 실행하는 이산 공장 모델, 단일 램 또는 램+쿠션이 있는 구동계를 우선 대상으로 한다. 공통 엔진의 실제 장비 구성, 제어 레시피, 허용 경제 오차, 금형과 소재 사양은 주어지지 않았다. 따라서 아래 구체적인 내부 ID, 시험 분할, 허용오차 예시 등은 모두 제안이지 프로젝트의 확정된 사양이 아니다.

## 1. 이웃 분야와 2021–2026년의 변화

| 분야 | 연구자·연도·발표처 및 관찰 | 우리 문제에 가져올 것 | 그대로 가져오면 안 되는 것 |
|---|---|---|---|
| 건설기계용 유압 전동화 | Qu, Fassbender, Vacca 등, 2021, Energy 216, 119291. 고정용적 펌프+가변속 모터 EHA 및 4상한 효율 지도, 실험과 해석. https://doi.org/10.1016/j.energy.2020.119291 | 구동과 발전을 구별하는 지도, 저속 우회 모드 | 장비별 효율을 금형 접촉 성형 효율로 사용 |
| 대형 직접 구동 유압 시험대 | Hermansson, Närvänen, Kajaste, Calonius, Pietola, Kuosmanen, 2021, ASME/BATH FPMC. 2실린더 상승/하강 반복 실험. https://doi.org/10.1115/FPMC2021-68797 ; https://research.aalto.fi/en/publications/experimental-study-on-energy-efficiency-of-two-cylinder-direct-dr/ | 부하·속도에 따른 가역 기계 일과 유압 손실 분리 | 모터 축 회수 가능량을 그리드 환급 전력으로 간주 |
| 로봇 핸들링 | Gadaleta, Berselli, Pellicciari, Grassia, 2021, Robotics and Computer-Integrated Manufacturing 68, 102046. 공개 실험 데이터(2020 공개, 2021 논문). https://doi.org/10.1016/j.rcim.2020.102046 ; https://data.mendeley.com/datasets/hdhchngky8/1 | 부하, 속도, 가속, 온도를 독립적으로 변화시켜 식별; 다축 부하와 기본 전력 | 로봇 감속기 마찰 계수를 실린더 씰 계수로 전용 |
| 프레스-건설기계 연결 | Li Peng-he, Feng Ke-wen, Hao Yun-xiao, Zhang Hong-juan, Quan Long, 2022, Chinese Hydraulics & Pneumatics 46(4), 79–85. 펌프 폐회로 및 슈퍼커패시터. https://doi.org/10.11832/j.issn.1000-4858.2022.04.010 | 저장 장치 상태 및 회생 모드 관리 | 회수 장치 효율을 프레스 전체 절감율로 치환 |
| 통계 | Barber, Candès, Ramdas, Tibshirani, 2023, Annals of Statistics 51(2), 816–845. 교환가능성이 깨질 때 conformal prediction의 오차와 가중 방법. https://doi.org/10.1214/23-AOS2276 ; https://arxiv.org/abs/2202.13415 | 신뢰구간과 별개로 예측구간, 분포 이동 감지 | 오래된 금형/재료 데이터에서 보장된 커버리지를 신규 금형으로 자동 전용 |
| 제조 현장 센서 단계화 | Stržinar, Pregelj, Petrovčič, Škrjanc, Dolanc, 2024, Data in Brief 55, 110619. 공압 EOL 검사기의 단계 라벨과 동기 시계열. https://doi.org/10.1016/j.dib.2024.110619 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/ | PLC 상태 이벤트와 계측 로그의 연결 | 전류만으로 유효전력 측정이 끝났다고 간주 |
| 공동 시뮬레이션 | Modelica Association, FMI 3.0.2, 2024-11-27; Sadjina, Kyllingstad, Pedersen, Skjong, 2025 출판, ICBGM 2024 proceedings, 에너지 보존 공동 시뮬레이션. https://fmi-standard.org/docs/3.0.2/ ; https://www.sintef.no/en/publications/publication/2365962/ | 교차 모델 시간 동기화, 에너지 잔차 감시 | 인터페이스 호환성만으로 물리 정확도를 보증 |
| 사출성형 | Grunemann & Schüder, 2025, SKZ/B2SHARE, LoKI 프로젝트 공개 데이터. https://b2share.eudat.eu/records/fkk68-zyf30 | 레시피–반복 사이클–압력–품질의 조인 키 | 폴리머 점도 및 압력 손실 식을 금속 소성 성형에 사용 |
| 유압 다중 구동 | Liang, Quan, Ge, Xia, Wang, 2025, Chinese Journal of Mechanical Engineering 38, 114. 부하 압력차 손실을 줄이고 DC 버스로 회생하는 비교 실험. https://doi.org/10.1186/s10033-025-01278-8 | 램·홀더·쿠션 공통 펌프의 상호작용, 내부 회생 | 논문 시험대의 절감율이 모든 프레스에 적용된다는 가정 |
| 이동기계 제어 | Beskopylny, Ivliev, Grishchenko, Medvedev, 2025, Actuators 14(7), 333. 펌프 제어 EHA의 위치 오차와 외력, 공개 실험·해석 파일. https://doi.org/10.3390/act14070333 ; https://github.com/ivliev123/Electro-Hydraulic-Actuator | 실제 위치와 명령 위치 분리, 실험·시뮬레이션 데이터 분리 | 위치 추적 정확도를 에너지 정확도로 대체 |
| 최신 직접 연결 | Qiao, Quan, Yan, Hao, Yang, Ge, Wang, 2026, Energy 344, 140017. 50톤급 사례의 병렬 전기–유압 구동. https://doi.org/10.1016/j.energy.2026.140017 ; https://www.sciencedirect.com/science/article/pii/S0360544226001192 | 급속 접근/복귀와 고부하 성형의 구동 모드 구별 | 다른 회로에 동일한 사이클 에너지 상수 사용 |
| 최신 ML | Kheirandish, Jonsson, Tarkian, 2026, Production Engineering 20, 37. 무금형 판재 성형의 시간 의존 랜덤포리스트 대리모델. https://doi.org/10.1007/s11740-026-01426-6 | 시간·설정→변형 대리모델; 케이스 단위 데이터 분할 | FEM 예측 일치도를 실제 프레스 전력 검증으로 간주 |
| 2026 현장 데이터 | Sprink, Sender, Schmitz, 2026, RWTH Aachen 데이터 저장소, 굴삭/되메우기 현장 기록. https://doi.org/10.18154/RWTH-2026-06233 | 실제 복합 사이클의 센서와 CAN 시계열, 열/부하 이력 | 내연·유압 건설 장비 기록을 판재 프레스 그리드 전력 정답지로 사용 |

위 문헌은 이웃 분야의 기전과 방법을 비교하려고 선정했다. 일반 조사 출처와 겹치지 않는 것을 우선했고, 아래에서 기존 기준과 연결하는 최소한의 인용만 반복한다.

## 2. (a) 공정 경계와 관측 계약 — 로봇 및 사출성형에서 가져오기

### 2.1 에너지 계측과 부품 계측의 분리

로봇 실험은 작동 속도/가속, 하중 및 감속기 오일 온도에 따른 에너지 차이를 조사했다. 공정 측정과 동력 변환 측정을 함께 고려하는 선례다. 전동기–펌프–실린더 시험대는 모터 축과 펌프 출구 및 실린더 포트의 에너지를 별도로 계측했으며 전기 입력·전기 회생을 연구 범위에서 제외한다고 명시한다. 따라서 경계가 다른 효율끼리 비교하면 안 된다. https://doi.org/10.1016/j.rcim.2020.102046 ; https://research.aalto.fi/en/publications/experimental-study-on-energy-efficiency-of-two-cylinder-direct-dr/ .

아래 계측 계약은 위 접근과 기존 M113의 표준 근거를 결합한 본 보고서의 권고다. m, Pa, N, W, s를 내부 계산 단위로 통일한다. 외부 장치 단위와 변환식도 기록한다.

| 관측량과 기호 | 실제로 측정할 곳/방법 | 저장 단위 및 경계 | 근거 URL |
|---|---|---|---|
| 초기 두께 $h_0$ | 교정된 외측 마이크로미터, 소재 로트·압연 방향 및 판재 내 위치 지정. 여러 지점의 두께를 기록 | mm 또는 m, 공차·교정 불확도, 코팅 포함 여부 | https://www.iso.org/standard/77951.html |
| 성형 후 두께 $h_f$ | 대응 소재 지점의 측정 또는 검증된 두께/형상 측정. 최소 두께와 분포, 파단 여부를 별도 저장 | mm; 단일 평균 두께로 품질 전체를 표시하지 않음 | https://doi.org/10.18419/DARUS-5589 |
| 램/펀치 변위 $x$ | 위치 센서의 실측과 명령 $x_{\rm cmd}$를 분리; 접촉 이후 실제 상대 공구 이동량을 구별 | m, 기준점·부호·동적 지연 | https://doi.org/10.3390/act14070333 ; https://doi.org/10.1186/s10033-025-01278-8 |
| 성형력 $F_{\rm tool}$ | 교정된 로드셀 또는 독립 하중 시험 장치. 램과 홀더/쿠션을 별도 계측 가능하면 분리 | N, 기계 접촉부의 힘, 압력 추정과 다른 관측 열 | https://www.iso.org/standard/72572.html ; https://www.ifum.uni-hannover.de/en/institute/research-areas/forming-machines/system-analysis-and-simulation/energy-efficiency |
| 압력 $p_A,p_B,p_s,p_T$ | 양 챔버와 펌프 공급/흡입 또는 탱크. 공유 회로에서 각 분기 압력·유량 동시 기록 | Pa, 동일 기준압 | https://doi.org/10.1186/s10033-025-01278-8 |
| 유량 $Q$ | 실제 유압 공급, 반환 및 우회/축압기 분기; 회전수×용적과 독립 실측은 구별 | m³/s, 포트 유입 방향 양(+) | https://doi.org/10.1115/FPMC2021-68797 |
| 축 동력 $P_{\rm shaft}$ | 모터와 펌프 사이 토크와 각속도 또는 교정된 축 동력 계측 | W; 전기 입력 아님 | https://research.aalto.fi/en/publications/experimental-study-on-energy-efficiency-of-two-cylinder-direct-dr/ |
| DC 전력 $P_{\rm dc}$, 전원 유효전력 $P_{\rm grid}$ | DC 버스 전압·전류, AC 인입부의 실제 유효전력 별개로 기록, 회생 방향 부호 포함 | W, 그리드와 내부 버스 구분 | https://doi.org/10.1186/s10033-025-01278-8 ; https://www.iso.org/standard/66354.html |
| 온도 $T_{\rm oil}$, 저장 상태 $S$ | 오일/모터/축압기·DC 버스의 해당 초기 및 종료 상태 | °C, Pa, V, J | https://doi.org/10.1115/FPMC2021-68797 ; https://doi.org/10.11832/j.issn.1000-4858.2022.04.010 |
| 상태 ID, time, stroke_id, die_id, recipe_id, lot_id | PLC 상태 전환 이벤트 및 독립 기록 시각, 부품·설정과 조인 | s, ID, 실제/명령 구분 | https://doi.org/10.1016/j.dib.2024.110619 ; https://b2share.eudat.eu/records/fkk68-zyf30 |

정적 힘 측정 교정 기준 ISO 7500-1의 적용 범위를 동적 프레스 전체의 인증으로 확대하지 않는다. 동적 측정의 대역폭 및 지연, 모든 채널의 교정성적서, 본 프로젝트 대상 장치의 불확도 수치: not found. 출처: https://www.iso.org/standard/72572.html .

전이 아이디어의 구체적 예: 사출성형 데이터에서 META_experiment와 META_run 같은 복합 키를 사용하여 설정·계측·품질을 연결한다. 본 프로젝트에서는 (machine_id, die_id, recipe_id, material_lot, stroke_id, time)로 정규화한다. 제품 상태와 기계의 상태를 서로 다른 객체로 두고, 스트로크 에너지·품질을 참조로 연결한다. https://b2share.eudat.eu/records/fkk68-zyf30 .

### 2.2 센서 시간과 공장의 이산 시간

Stržinar 등의 2024년 EOL 검사기 연구는 압력·전류를 100 Hz로 기록하고 PLC 상태 전환을 별도 이벤트로 기록하여 동기화한다. PLC 상태를 압력/전류로 추정하는 알고리즘을 개발·시험할 수 있는 구조다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/ .

TAKT에서는 다음을 권고한다. 거시 공장 틱은 작업 시작·완료 및 자원 예약을 관리하고, 장비 물리 서브스텝은 접촉·감압·반전·제동 같은 이벤트를 포함한다. 거시 틱 하나에 완료된 여러 스트로크가 있으면 스트로크 ID별 적산량을 합친다. 실제 샘플링 주파수 및 내부 서브스텝은 장치의 빠른 과도 응답과 적분 오차 실험을 보고 결정한다. 위 100 Hz는 공압 검사기 사례이지 프레스의 최소 권장 계측률이 아니다. 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/ ; https://fmi-standard.org/docs/3.0.2/ .

## 3. (b) 권고 축약 방정식 — 기계·유압·전기 포트와 모드

### 3.1 에너지 포트의 공통 계약

확립된 정의(힘과 변위, 압력과 체적 유량, 전압과 전류의 곱)를 같은 부호 규약으로 정리한다. 전기 변환·회생·소성 일과 유압 제어 동역학은 서로 분리한다. 근거: Liang 등 §2.2, https://doi.org/10.1186/s10033-025-01278-8 ; 공동 시뮬레이션 에너지 포트 https://www.sintef.no/en/publications/publication/2365962/ .

$$
P_m=Fv,\qquad P_h=pQ,\qquad P_e=ui,\qquad
W_{\rm tool}=\int_{t_c}^{t_e}F_{\rm tool}(t)v_{\rm tool}(t)\,dt .
$$

$F$ [N], $v$ [m/s], $p$ [Pa], $Q$ [m³/s], $u$ [V], $i$ [A], $t$ [s], $P$ [W], $W$ [J]. $t_c,t_e$는 접촉 시작·종료. $ui$는 DC 또는 순간적인 단일 전기 포트의 전력이며 AC 3상 인입부에는 해당 결선에 따른 위상별 실전력을 적산한다. https://www.iso.org/standard/66354.html .

실린더 양 포트 유량을 유입 양으로 두고, 램 하향을 양으로 설정한다.

$$
P_{\rm cyl}=p_A Q_A+p_B Q_B,\qquad F_h=p_A A_A-p_B A_B.
$$

$A_A,A_B$ [m²]는 유효 단면적이다. 복동 실린더의 힘 식과 계측 근거: Liang 등 식 (14), https://doi.org/10.1186/s10033-025-01278-8 . 저속 준정상·비압축·누설 없는 경우 $Q_A=A_Av,\ Q_B=-A_Bv$이고 $P_{\rm cyl}=F_hv$. 가속, 중력, 씰 마찰, 프레임 탄성, 쿠션 반력이 존재하면 $F_h$가 곧 판재 하중이라는 등식은 사용하지 않는다.

형상 관측은 다음 독립 모델을 둔다(제안).

$$
\widehat F_{\rm tool}(x)=G_F(x,h_0,\mathbf z),\qquad
\widehat{\mathbf y}_{\rm part}=G_y(h_0,x(t),\mathbf z),
\quad r_h(\mathbf r)=1-h_f(\mathbf r)/h_0(\mathbf r).
$$

$\mathbf z$는 재질, 금형, 윤활, 속도, 홀더력 등 조건, $\mathbf y_{\rm part}$는 형상 깊이 [m], 위치별 두께 [m], 양품 판단 등; $r_h$는 대응 소재 위치 $\mathbf r$의 무차원 감소율, %는 100을 곱한다. 위 $G$는 별도 검증된 테이블 또는 대리모델이 필요하다. 성형 에너지 한 개로 최종 형상 전체를 식별한다는 근거: not found. 이 분리 방식의 근거: https://doi.org/10.1007/s11740-026-01426-6 ; https://doi.org/10.18419/DARUS-5589 .

### 3.2 4상한 부하–속도 손실 모델

Qu 등 2021년 Energy 연구의 핵심은 구동과 회생이 가능한 EHA를 운전 사분면별로 평가한 점이다. Hermansson 등 2021년 실험에서는 같은 장치도 부하 및 속도 변화에 따라 축→작동부 효율과 역방향 회수 효율이 크게 다르다. https://doi.org/10.1016/j.energy.2020.119291 ; https://doi.org/10.1115/FPMC2021-68797 .

이 보고서의 작은 구현은 물리 포트 동력을 기반으로 전원 방향별 모델을 두는 것이다.

$$
P_+=\max(P_m,0),\quad P_-=\max(-P_m,0),
$$

$$
\widehat P_{\rm bus}=P_+/\eta_{\rm drive}(s,\mathbf z_d)
-\eta_{\rm gen}(s,\mathbf z_d)P_-+
P_{\rm fixed}(s,T)+P_{\rm extra}(s,\mathbf z_d).
$$

- $s$는 구동 상태(접근, 성형, 유지, 반환, 제동, 대기 등), $\mathbf z_d$는 실제 부하, 속도, 온도, 밸브/펌프 설정을 포함.
- $P_m$은 부호 있는 **구동계 출력 포트**의 기계 동력 [W]. 판재 순 소성 일만 넣으면 이동부 관성·중력·쿠션 등이 누락될 수 있다.
- $\eta_{\rm drive}$는 정의된 동력 경계의 정방향 효율, $\eta_{\rm gen}$은 동일하게 정의된 역방향 회수 효율(무차원). 분모는 각 방향의 해당 입력 에너지. 발전 모드가 없는 장비는 $\eta_{\rm gen}=0$로 설정하고 제동 열을 별도 집계한다.
- $P_{\rm fixed}$는 대기/제어/냉각 등 해당 경계의 고정 전력 [W], $P_{\rm extra}$는 효율 지도에 포함되지 않은 손실 [W]에 한한다. 이미 전체 입력–출력 실측 지도로 효율을 구했다면 중복 추가하지 않는다.
- 유지 중 $v=0$이어도 누설 보전·밸브 조절·보조장치 등으로 전력 소비가 생길 수 있다. $P_m$이 0에 가까울 때 효율을 역산하여 분모에 넣는 대신 별도 무부하 전력 모델을 사용한다.

이 식은 위 두 연구의 모드/지도 관점 및 기존 M113 에너지 수지에 근거하여 제안한 모델이며, 문헌에서 얻은 범용 계수식은 아니다. 자세한 모드 실험의 직접 연결 근거: https://doi.org/10.1016/j.energy.2026.140017 .

### 3.3 공통 펌프, 램과 쿠션/홀더의 압력차 손실

건설기계의 다중 구동 실험에서 주 펌프가 가장 높은 부하 압력에 맞춰지고 낮은 부하 분기에서 차압이 소실된다. Liang 등 2025년 식 (3), (11)에서 압력차·유량에 비례하는 손실/회수 가능 전력이 드러난다. https://doi.org/10.1186/s10033-025-01278-8 .

해당 구조를 램+쿠션+홀더가 **같은 압력원에서 동시에 유량을 요구하는 경우에 한해** 전용하는 제안:

$$
p_s=\max_i(p_i)+p_{\rm margin},\quad Q_s=\sum_i Q_i,\quad
P_{\rm mismatch}=\sum_i[\max_j(p_j)-p_i]Q_i .
$$

$$
P_{\rm hyd,s}=p_s Q_s,\qquad
P_{\rm useful}=\sum_i p_i Q_i,\qquad
P_{\rm hyd,s}-P_{\rm useful}=P_{\rm mismatch}+p_{\rm margin}Q_s .
$$

$p_s,p_i,p_{\rm margin}$ [Pa]는 공통 공급압, 해당 분기의 필요 압력, 제어 마진. $Q_i$ [m³/s]는 동시 공급하는 양의 유량으로, 이 식은 유출·누설·회생·압축·저장량을 생략한 특정 정상 유량 조건에서만 유효하다. 포트 기준압을 같게 둔다. 밸브와 반환 차압을 직접 계측하는 회로에서는 $P_{\rm th,j}=\Delta p_j |Q_j|$로 방향 일치시켜 적산한다. 이미 펌프의 실측 압력×유량으로 입력을 계산했으면 압력차 손실을 그 위에 다시 더하지 않는다.

의미: 홀더 압력 변경이 성형력뿐 아니라 다른 분기 밸브 손실을 바꿀 수 있다. 두 실린더의 개별 kWh 표를 단순 합산하는 모델은 공유 펌프 상호작용을 반영하지 못한다. 반대로 독립 펌프 장비에 공통 최고압 가정을 적용해서도 안 된다. Liang 등 §2.2 및 §4 비교 실험 근거: https://doi.org/10.1186/s10033-025-01278-8 .

### 3.4 저장 에너지, 복귀, DC 회생 및 그리드

Li 등(2022)은 슈퍼커패시터를 포함한 폐회로 펌프 제어 프레스를 연구했다. Liang 등(2025)은 복귀 및 부하차에서 회수된 전기를 DC 버스로 주 구동기에 공급했다. https://doi.org/10.11832/j.issn.1000-4858.2022.04.010 ; https://doi.org/10.1186/s10033-025-01278-8 .

일반 에너지 수지를 장비 경계의 제안식으로 쓰면:

$$
P_{\rm grid}+P_{\rm external,in}
=P_{\rm tool,out}+P_{\rm external,out}+P_{\rm diss}+\frac{dS}{dt}.
$$

$S$ [J]는 기계 운동, 위치, 유압 압축·축압기, DC 저장장치 등 해당 경계 내부 저장 에너지. $P_{\rm diss}\ge0$ [W]는 경계 안에서 소산되는 기계/전기/유압 손실(열로 전환되는 에너지를 이미 포함하면 열 방출을 다시 계상하지 않음). $P_{\rm external,in/out}$는 그리드 외의 별도 경계 에너지 전달. 열의 저장과 열 방출까지 상세 모델링하면 $P_{\rm diss}$의 열 회계와 중복되지 않게 경계를 다시 정의한다.

예를 들어 일정 유효 정전용량 $C$ [F]의 이상 DC 저장장치는

$$
S_{\rm dc}=\tfrac12 C V_{\rm dc}^2,\qquad
S_{{\rm dc},k+1}=S_{{\rm dc},k}+\Delta t_k(P_{{\rm ch},k}-P_{{\rm dis},k}-P_{{\rm storage\,loss},k}).
$$

충·방전 전력은 저장 장치 경계에서 정의하고 손실 항은 그 밖에 중복 산정하지 않는다. $V_{\rm dc}$ [V], $\Delta t_k$ [s], 전력 [W]. 실제 슈퍼커패시터 용량, ESR, 전압 한계, 축압기 다항 지수, 효율 지도 및 허용 SOC 범위는 대상 설비가 정해지지 않아 not found. 모델의 이상 정전용량 식은 물리 정의이며 위 연구의 실제 계수라고 주장하지 않는다. 저장/회생 구조 근거: https://doi.org/10.11832/j.issn.1000-4858.2022.04.010 .

$$
E_{\rm imp}=\int\max(P_{\rm grid},0)dt,\quad
E_{\rm exp}=\int\max(-P_{\rm grid},0)dt,\quad
E_{\rm net}=E_{\rm imp}-E_{\rm exp}.
$$

단위 J/stroke 또는 kWh/stroke, 변환 $1\,{\rm kWh}=3.6\times10^6\,{\rm J}$. 내부 DC 회수량은 $E_{\rm exp}$와 같지 않다. 제동 저항, DC 자체 소비, 외부 역송전 가능 여부를 별도 구성한다. 시작과 종료 시 램 위치가 같더라도 축압기/버스 저장량이 달라질 수 있으므로 동일 초기–종료 상태의 정상 반복을 검증하거나 $\Delta S$를 기록한다. 근거: https://doi.org/10.11832/j.issn.1000-4858.2022.04.010 ; https://doi.org/10.1186/s10033-025-01278-8 .

### 3.5 공동 시뮬레이션과 이산 적분

해양·다물리 시스템 분야의 Sadjina 등(2025 출판, ICBGM 2024 proceedings)은 느슨하게 결합된 모델의 이산 동기화가 에너지 전달 오류를 만들 수 있음을 설명하고, 파워 본드를 활용하는 ECCO 방법을 제시한다. https://www.sintef.no/en/publications/publication/2365962/ .

TAKT용 제안: 양쪽 모델이 동일 포트를 통해 상대방에게 출력하는 동력을 모두 양으로 두면, 이상적인 접속에서 $P_1+P_2=0$이어야 한다. 접속의 수치 오류를 다음처럼 정의한다.

$$
r_{E,k}=\int_{t_k}^{t_{k+1}}[P_1(t)+P_2(t)]\,dt,\quad
R_{\rm abs}=\sum_k |r_{E,k}|,\quad
R_{\rm rel}=\frac{R_{\rm abs}}{\max(E_{\rm ref},\epsilon)}.
$$

$r_{E,k},R_{\rm abs}$ [J], $E_{\rm ref}$ [J]는 사전에 정의한 대표 전달 에너지, $\epsilon>0$ [J]는 0 분모 방지용 수치 기준, $R_{\rm rel}$ 무차원. 이는 ECCO의 에너지 잔차 관점으로 만든 내부 검증 지표이지 문헌의 모든 제어법을 구현했다는 의미는 아니다. 부호 상쇄를 피하려고 절대 잔차 합을 저장한다. 잔차가 작다고 성형 물리 및 실제 센서 예측이 맞는 것은 아니다.

스트로크 적산은 이벤트 경계가 포함된 표본에 대해 다음을 사용한다.

$$
E_{{\rm imp},k+1}=E_{{\rm imp},k}
+\int_{t_k}^{t_{k+1}}\max(P_{\rm grid}(t),0)dt .
$$

선형 보간이면 부호가 바뀌는 시점에 분할 후 구간 사다리꼴 적분한다. 복귀의 음의 기계 일로 그리드 소비가 잘못 소거되지 않게 한다. 이벤트 사이에는 샘플이나 모델의 적절한 적분을 사용하며, 물리 적산량을 공장 틱의 평균 전력으로 되돌려도 된다. FMI 3.0.2 §2.2.8(Clocks), §2.3.5(Event Mode), §4.1.3(Early Return), §2.2.7.4(Complete FMU State) 등을 적용 후보로 삼는다. https://fmi-standard.org/docs/3.0.2/ . 모든 FMU가 이러한 선택 기능을 제공한다고 가정하지 않고 capability flag로 확인한다. 지원하지 않는 경우 명시된 이벤트 분할 및 모델 소유 상태의 저장·복원을 사용한다.

## 4. (c) 계수 및 운전 영역: 수치의 분모를 먼저 검토

### 4.1 새 실험의 수치적 근거

| 문헌 | 장치 및 측정 조건 | 보고 수치와 분모 | 전용 판정 |
|---|---|---|---|
| Hermansson 등 2021, ASME/BATH FPMC | 5 m 피벗 암의 2실린더 직접 구동; 세 동작과 세 하중의 9 조합. 모터축과 유압/기계 경계의 동력 비교 | 추가하중 1685 kg 및 0.1 rad/s 상승: 유압계 전체 상승 효율 82%; 같은 조건의 하강: 펌프–모터 축 회수 비율 77%. 445 kg 및 0.3 rad/s 상승: 44%; 해당 하강: −17%로 추가 능동동력 필요 | 부하/속도별 지도 필요의 실측 근거. 44–82%를 판재 프레스 그리드 효율 기본 범위로 금지. https://doi.org/10.1115/FPMC2021-68797 ; https://research.aalto.fi/en/publications/experimental-study-on-energy-efficiency-of-two-cylinder-direct-dr/ |
| Li 등 2022, Chinese Hydraulics & Pneumatics | 폐회로 펌프 제어, 이중 용적 펌프/모터, 슈퍼커패시터 저장 시험대 | 저장계 회수 효율 79.3%는 시험 결과, 프레스 소비 6.9% 절감은 SimulationX 해석 결과로 구분 | 회생계와 전체 절감율 분리. 두 수치의 상세 계량 분모/실측 원시값은 not found. https://doi.org/10.11832/j.issn.1000-4858.2022.04.010 |
| Liang 등 2025, CJME, §4.2 | 실린더 정지에서 압력 스텝 응답; 12 MPa 반환 챔버 압력 설정에서 속도 명령 100 및 150 mm/s | 정지 압력 응답 약 490 ms, 평균 압력 오차 0.2 MPa; 해당 속도 스텝 응답 약 70 ms | 서브스텝·전환 시 응답을 무시할 수 있는지 판단하는 사례. 장치별 응답으로 일반화 불가. https://doi.org/10.1186/s10033-025-01278-8 |
| Liang 등 2025, CJME, §4.3.1–2 및 Figs. 10–13 | 두 액추에이터가 저항 부하로 신장 후 외력으로 수축, 종래 밸브 vs LDES 비교 | 종래 소비 $E_{me}=31.6$ kJ, 스로틀 손실 19.2 kJ, 효율 32.0%; LDES 소비 22.0 kJ, 스로틀 손실 3.6 kJ, 내부 회수 전기 6.8 kJ, 효율 45.9% | 논문 식 (5)–(7)의 공급 에너지와 실린더 출력 경계로만 비교. 전원 인입 kWh 및 판재 소성 효율이 아님. https://doi.org/10.1186/s10033-025-01278-8 |
| Liang 등 2025, §4.3.3 Tables 3–5 | 부하차가 다른 사례 및 동작 속도가 다른 사례, 총 6 조건을 양 시스템에서 비교 | 부하 변화 비교에서 소비 감소 21.5–37.3%, 스로틀 손실 감소 79.4–85.8%; 초록의 전체 회수 효율 약 55.8–64.0%. 한 사례 본문 회수 평균 64.2%를 별도로 보고 | 각 분모 및 사례를 구분. 범위 차이는 평균/조건을 혼동하지 않음. 양품 생산량과 소재 변형 에너지는 미검증. https://doi.org/10.1186/s10033-025-01278-8 |
| Beskopylny 등 2025, Actuators | 이동기계용 펌프 제어 액추에이터, 외력 및 위치 제한 변화 | 8000 N 외력에서 정상상태 위치 오차 0.075 mm(최대 위치 좌표 대비 약 0.15%라는 저자 보고) | 위치센서 정확도나 전기 에너지 불확도 수치가 아님. https://doi.org/10.3390/act14070333 |
| Qiao 등 2026, Energy | 50톤급 프레스 사례, 접근/복귀는 전기 모드, 고부하 성형은 전기–유압 병렬 모드 | 초록의 총 에너지 30% 감소는 고효율 펌프 제어 비교군 대비; 결론 발췌의 사이클 에너지 10.5 kJ; 에너지 활용 효율 43% 상대 향상 보고 | 대상 장치의 구동 전략에 한정. 상세 계측 경계·금형·판재/시험 반복·계기 불확도는 전문 접근 제한으로 not found. https://doi.org/10.1016/j.energy.2026.140017 ; https://www.sciencedirect.com/science/article/pii/S0360544226001192 |

Liang 등에서 31.6→22.0 kJ는 논문 보고값으로 직접 차이를 계산하면 약 30.38% 감소(분모 31.6 kJ), 효율 32.0→45.9%는 13.9 **퍼센트포인트** 개선이다. 논문의 일부 표현을 그대로 상대 % 개선으로 읽지 않는다. 내부 회수 6.8 kJ는 순 그리드 역송전량이 아니다. 식 (5)–(7)과 §4.3.2: https://doi.org/10.1186/s10033-025-01278-8 .

### 4.2 실제로 식별할 계수와 실험 조건

다음은 프로젝트 등록 제안이다. 외부 실측 자료가 없는 항목은 not found로 두고, 임의 수치로 운영 모델을 완성하지 않는다.

| 계수 | 단위 | 독립 시험 | 이번 조사 판정/근거 |
|---|---|---|---|
| $\eta_{\rm drive},\eta_{\rm gen}$ | 무차원, 방향별 입력 대비 출력 에너지 | 여러 부하 및 속도, 온도, 동일 회로 모드에서 축/전기 및 출력 포트 동시 계측 | 타 분야 수치 존재; 대상 프레스 4상한 지도 not found. https://doi.org/10.1016/j.energy.2020.119291 ; https://doi.org/10.1115/FPMC2021-68797 |
| $p_{\rm margin}$ | Pa | 동시 동작 중 최대 분기 필요 압력과 펌프 토출압 차이를 직접 측정 | 프레스 회로별 상수 not found. https://doi.org/10.1186/s10033-025-01278-8 |
| $C_\ell$ (선형 누설 근사 $Q_\ell=C_\ell\Delta p$) | m³/(s·Pa) | 위치 유지/알려진 압력·온도에서 보전 유량, 회로 분기 구별 | 대상 실린더의 실측 범위 not found. 식은 국소 선형 제안. https://doi.org/10.1186/s10033-025-01278-8 |
| $F_c,b$ (마찰 근사 $F_f=F_c\,{\rm sgn}(v)+bv$) | N, N·s/m | 무부하 저속 및 일정 속도 왕복, 온도 및 방향별 식별; 정지/반전은 별도 모드 | 로봇의 온도·마찰 식별 방법만 전용, 씰 계수 not found. https://doi.org/10.1016/j.rcim.2020.102046 |
| $P_{\rm fixed}$ | W | 무접촉·대기·유지 및 보조 장치 개별 동작 | 설비별 값 not found. https://doi.org/10.1016/j.rcim.2020.102046 ; https://doi.org/10.3390/su14106264 |
| $S$의 상하한 및 손실 지도 | J, W | 저장 장치 전압/압력/온도와 충방전, 시작·끝 상태 | 특정 대상 장치 사양 not found. https://doi.org/10.11832/j.issn.1000-4858.2022.04.010 |
| $G_F,G_y$ | N, m 및 해당 출력 단위 | 금형/재료별 힘–변위 및 형상·두께 독립 실험 또는 검증 FEM | 범용 판재 성형 계수 not found. https://doi.org/10.1007/s11740-026-01426-6 ; https://doi.org/10.18419/DARUS-5589 |

식별에서 측정 행렬의 독립성도 검사한다. 예를 들어 한 모드에서 $P=P_0+a|v|+b v^2+c|Fv|$라는 국소 회귀(제안)를 쓴다면 $P_0$ [W], $a$ [N], $b$ [N·s/m], $c$ [무차원]. 매번 같은 속도/하중 조합만 측정하면 각 계수에 대응하는 열이 독립적으로 변하지 않아 계수를 분리하기 어렵다. 먼저 무부하, 유지, 서로 다른 속도, 서로 다른 부하를 설계하고, 물리적 손실의 비음수 제약은 해당 손실 항에만 적용한다. 그리드 순전력은 회생으로 음수가 가능하다. 방법의 실험 선례: https://doi.org/10.1016/j.rcim.2020.102046 ; https://doi.org/10.1115/FPMC2021-68797 .

### 4.3 적용 실패 조건과 승격 기준

| 실패 조건 | 작은 모델이 실패하는 이유 및 필요한 조치 | 근거 |
|---|---|---|
| 다중 액추에이터 공유 펌프, 부하차 증가 | 개별 소비 지도 합으로 분기 스로틀 손실 누락. 회로 토폴로지와 압력 마진 추가 | https://doi.org/10.1186/s10033-025-01278-8 |
| 저부하 고속 또는 반전 | 구동/발전 방향과 효율이 변할 수 있음. 부분부하 지도, 추가 능동동력 및 무부하 전력 필요 | https://doi.org/10.1115/FPMC2021-68797 ; https://doi.org/10.1016/j.energy.2020.119291 |
| 저장장치 초기 상태가 다른 경우 | 같은 위치 궤적이어도 에너지 수지가 달라짐. 저장 상태 보존 및 제한 | https://doi.org/10.11832/j.issn.1000-4858.2022.04.010 |
| 빠른 감압, 압력 충격, 위치 제한, 캐비테이션 우려 | 준정상 가정 및 보간의 유효성 확인 필요; 동적 모델 또는 시험으로 승격. 정량적 프레스 실패 경계 not found | https://doi.org/10.3390/act14070333 ; https://doi.org/10.1186/s10033-025-01278-8 |
| 열·윤활·마찰 및 소재 로트 변화 | 구동 손실과 성형 하중이 서로 다른 이유로 변할 수 있음. 독립 피처 및 교정 | https://doi.org/10.1016/j.rcim.2020.102046 ; https://doi.org/10.1007/s11740-026-01426-6 |
| 공장 틱이 물리 이벤트보다 지나치게 큰 경우 | 부하/속도 곱과 회생 부호 전환 누락, 접속 에너지 잔차 증가. 이벤트 분할 및 적분 수렴 시험 | https://www.sintef.no/en/publications/publication/2365962/ ; https://fmi-standard.org/docs/3.0.2/ |
| 새로운 금형/소재, 파단·주름·스프링백 | 기존 대리모델의 일반화 및 제품 상태 예측 미보장. 금형·소재 단위 보류 실험 필요 | https://doi.org/10.1007/s11740-026-01426-6 ; https://doi.org/10.1214/23-AOS2276 |

실제 운전 영역 등록은 각 단일 변수 최솟값/최댓값뿐 아니라 허용된 **조합**을 포함한다. 예를 들어 고압+고속 동시 운전이 학습에 없으면 각각의 축 범위 안이라도 미검증으로 취급한다(제안). 모든 판재 두께, 속도, 온도, 압력 및 구동 모드를 포괄하는 보편적 적용 영역: not found.

## 5. (d) 공개 데이터 — 실제 파일, 그림, 메타데이터, 불확도를 구분

### 5.1 가장 가까운 추가 후보: 유압 다중 액추에이터 실험

Liang 등, 2025, Chinese Journal of Mechanical Engineering 38, 114. 공개 HTML 본문을 직접 열어 §2.2, §3, §4 및 데이터 가용성 문구를 확인하였다.

원문: https://link.springer.com/article/10.1186/s10033-025-01278-8 .

| 위치 | 확인한 내용 | 검증 가능한 것 |
|---|---|---|
| §4.1, Figs. 5–6, Table 2 | 시험대, 센서 및 MicroAutoBox 수집, 전기기기 전력계 | 회로 토폴로지, 계측 경계 |
| Fig. 7, §4.2.1 | 압력 스텝 및 응답 | 압력 동특성 비교 |
| Fig. 8, §4.2.2 | 속도·압력 등 단일 액추에이터 반응 | 단일 모드 과도 |
| Fig. 10(a,b), Fig. 11 | 종래 밸브 시스템의 힘/속도와 압력/변위 및 전력 곡선 | 종래 시스템의 시간축 대응 그림과 에너지 비교 |
| Fig. 12(a,b), Fig. 13 | LDES의 힘/속도, 압력/변위와 전력·회수 특성 | 같은 방식으로 회생 및 손실 확인 |
| Tables 3–5, §4.3.3 | 6개 조건에서 부하/속도별 에너지 특성 | 집계값 검산 및 적용 조건 구분 |

표 전체 출처: https://doi.org/10.1186/s10033-025-01278-8 . 본문 데이터 가용성은 데이터가 논문 안에 포함되어 있다고 명시한다. 따라서 같은 실험에서 시간 대응되는 압력·변위와 동력 그림의 위치는 확인되었으나, 개별 채널 원시 CSV 및 공통 정확한 타임스탬프: not found. 계기별 교정 불확도 및 동기 지연 예산: not found. 그림의 수치를 디지타이즈하면 축 해상도와 선 굵기 오차를 별도로 반영하고, 이를 원시 계측 자료라고 부르지 않는다. 논문의 주 구동 전력 및 내부 DC 회수 경계가 실제 공장 그리드 전력과 동일하다는 증거 역시 not found. 판재와 금형을 가진 직접 스트로크가 아니라 다른 유압 부하를 재현하는 시험대임을 유지한다.

### 5.2 실제 원시 CSV 존재 확인: EHA 위치제어 실험

Beskopylny 등, 2025, Actuators 14(7), 333: https://doi.org/10.3390/act14070333 .
저자 공개 코드·실험 파일: https://github.com/ivliev123/Electro-Hydraulic-Actuator .

- 원시 디렉터리 https://github.com/ivliev123/Electro-Hydraulic-Actuator/tree/main/4_ANALIZE_DATA/DATA_Experiment 에서 exp_data_1_1.csv부터 exp_data_5_4.csv까지 5×4 형태의 20개 CSV 파일 이름을 확인했다. 그룹 의미 및 반복 여부는 이름만으로 확정하지 않는다.
- 원시 첫 파일을 직접 열었다: https://raw.githubusercontent.com/ivliev123/Electro-Hydraulic-Actuator/refs/heads/main/4_ANALIZE_DATA/DATA_Experiment/exp_data_1_1.csv . 헤더는 time과 ADC1_Channel_1~ADC1_Channel_16으로 구성된 세미콜론 구분 표다. GitHub 표시상 31,001줄, 1.76 MB로, 원문 행과 정수형 값이 실제 존재한다. 따라서 단순 논문의 데이터 존재 주장이 아니라 원시 파일 자체를 확인한 사례다.
- 처리된 대응 CSV 위치: https://github.com/ivliev123/Electro-Hydraulic-Actuator/tree/main/4_ANALIZE_DATA/DATA_Experiment_Processed . 교정 파일과 분석 스크립트의 위치: https://github.com/ivliev123/Electro-Hydraulic-Actuator/tree/main/4_ANALIZE_DATA . 해석 모델은 별도 폴더로 보관되어 있다. https://github.com/ivliev123/Electro-Hydraulic-Actuator .
- 원시 time 열의 실제 물리 시간 단위, 각 ADC의 채널 매핑, 교정 계수의 단위, 압력·변위·실전력의 동기성과 전력 경계, 계기 불확도의 완전한 검수: not found. 일부 분석 스크립트는 웹 열기에서 캐시 오류가 났다. 행 번호 증가를 ms로 해석하지 않는다. 전기 에너지 검증은 이 항목이 확인될 때까지 차단한다.
- 가능한 용도는 우선 EHA 위치/압력 계측 파이프라인 및 실제 로그 처리의 재현이다. 판재 성형력·두께 또는 그리드 에너지 정답지는 아니다.

### 5.3 다른 공개 데이터 후보와 분리 검증

| 데이터·출처(저자/연도/저장처) | 공개 위치·필드 및 현재 확인 수준 | 불확도 및 우리 검증 용도 |
|---|---|---|
| Gadaleta 등 2021 논문, 데이터 2020, Mendeley Data | https://doi.org/10.17632/hdhchngky8.1 ; https://data.mendeley.com/datasets/hdhchngky8/1 . 저장소는 data 폴더의 실험 유형별 세 파일 및 graphs.m, maps.m을 안내. 논문 https://doi.org/10.1016/j.rcim.2020.102046 | 원 파일 및 계기 교정값 직접 확인 not found. 로봇의 경로/부하/온도별 에너지 지도 식별법 검증용. 유압 압력 데이터 아님 |
| Heredia Mena, Schlette, Kjærgaard, 2021, IEEE DataPort | https://doi.org/10.21227/9wnt-8v86 ; https://portal.findresearcher.sdu.dk/en/datasets/dataset-of-collaborative-robots-for-energy-consumption-modeling/ . UR3e, UR10e의 시간, 궤적 ID, 관절 위치·속도·토크·전류·전압, 말단 힘/위치, 로봇 전류·전압을 명시 | 실제 파일 접근권한·계기 불확도 not found. 전동기 관측과 경로별 에너지 모델의 이웃 데이터. AC 그리드 실전력 여부 별도 확인 |
| Stržinar 등, 2024, Data in Brief + Mendeley Data | https://doi.org/10.17632/ypzswhhzh9.2 ; https://data.mendeley.com/datasets/ypzswhhzh9 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/ . 논문 Data Description: Data/Raw의 468 CSV, 2 pickle, 2 노트북; 약 150 제품, 7일, 100 Hz 압력·전류, 24 단계, 3674 세그먼트. Fig. 1, Fig. 7 및 Specifications Table | 계측은 Hall 센서, 공압 압력 센서, NI-USB 6215, PLC 이벤트. 계기 전체 불확도 및 유효전력/변위 not found. 단계 분할 및 동기 처리 검증용 |
| Grunemann & Schüder, 2025, B2SHARE | https://b2share.eudat.eu/records/fkk68-zyf30 . 17 설정×4 반복=68 사이클. set_parameter_and_EM77_data.csv, quality_table_data.csv, viscometer_pressure_data.csv 및 parquet 명시. 공개 데이터 목록 직접 확인 | 시간별 실제 전력 및 변위, 계측 불확도 not found. 설정 그룹별 반복 및 품질과 압력 연결 방법 전용 |
| Lambers, Schüder, Krauß, 2022, B2SHARE (ProBayes) | https://b2share.eudat.eu/records/k0v7s-jf859 ; https://doi.org/10.23728/b2share.4c5692b886db419180f716acf895bf06 . dataset_V2.parquet 및 DataXplorer-Parameter_Names.xlsx, data_description.pdf 등 파일 목록 | 원 데이터 내부 채널 및 에너지 불확도 not found. 센서 계측과 품질 장비의 조인 사례 |
| Sprink, Sender, Schmitz, 2026, RWTH | https://publications.rwth-aachen.de/record/1037760 ; https://doi.org/10.18154/RWTH-2026-06233 . Volvo EW160D 굴삭기의 압력·온도·와이어 변위·기울기·CAN. 파일 https://publications.rwth-aachen.de/record/1037760/files/EW160D_26.6._0830-1130.pickle 과 README.md 위치 | README는 웹 도구에서 파일 형식 오류로 읽지 못했고 pickle은 실행하지 않음. 전기 실전력 및 센서 불확도 not found. 현장 유압 부하 이력의 참고 자료 |
| Pérez-González 등, 2026, Zenodo | https://zenodo.org/records/20309380 . 1000 설정 배치, 초기 안정화를 위한 폐기 샘플 및 5개 등록 부품 무게, 배치 에너지 Wh, 사이클 시간, CAD 형상. Dataset.csv, Parts_geometry.stp 목록; 열어본 레코드는 embargoed 상태 | 공개 레코드 ≠ 공개 다운로드. 원시 파일·계기 불확도 not found. 배치와 사이클·부품 분모 구별의 설계 사례만 사용 |

### 5.4 검증 가능한 증거의 등급

제안하는 데이터 등급:

D0: 논문 집계값. D1: 같은 실험의 시간 대응 그림. D2: 실제 원시 파일과 열 정의·단위. D3: 시간 정합·교정·불확도까지 확인된 독립 관측. D4: 실제 예측에 사용하지 않은 보류 시험 및 사전 합격 계약.

이 등급은 본 프로젝트 제안이며 표준의 명칭이 아니다. 근거가 되는 자료 구조: https://doi.org/10.1016/j.dib.2024.110619 ; https://doi.org/10.59161/JCGM100-2008E ; https://b2share.eudat.eu/records/fkk68-zyf30 .

최종 (d) 판정: 공개된 압력/변위/전력 그림의 정확한 위치 및 별도 원시 유압 CSV를 확인했지만, 판재 프레스 한 스트로크에서 동기화된 압력·변위·독립 유효전력 원시 수열과 계기 불확도까지 검증된 자료는 **not found**. 원 일반 조사 Brose 후보도 이번에 실제 원시 파일을 새롭게 확인하지 못했다. 따라서 여러 분야의 자료를 한 실험으로 이어 붙여 정답지를 만들지 않는다.

## 6. (e) 보류 검증 — 통계와 대리모델에서 가져오는 방식

### 6.1 왜 케이스 전체를 보류해야 하는가

Kheirandish, Jonsson, Tarkian(2026)은 랜덤포리스트로 무금형 판재 변형 FEM을 대리했다. 학습/검증 분할을 FEM 시뮬레이션 단위로 하여 같은 케이스의 노드와 시간 표본이 섞이지 않게 하였고, NRMSE 허용치 0.05를 사용하였다. 이 NRMSE는 FEM 정답과 예측의 RMSE를 해당 값의 최대–최소 범위로 나눈 값이다. 연구 데이터는 산업 파트너 계약상 공개되지 않았다고 명시한다. https://doi.org/10.1007/s11740-026-01426-6 (모델링 및 검증 절차, Eq. 1, §4.1–4.3, Data Availability).

$$
{\rm NRMSE}_{\rm range}
=\frac{\sqrt{\sum_{j=1}^n(\widehat y_j-y_j)^2/n}}
{y_{\max}-y_{\min}}.
$$

$n$은 해당 검증 집합의 관측 샘플 수, $y$와 $\widehat y$는 같은 물리 단위, 분자는 RMSE, 분모는 실제 관측 범위. 무차원. 분모가 0이면 정의되지 않는다. 위 문헌의 5%는 FEM 변형 대리모델에 적용한 정규화 기준이지 실측 스트로크 에너지 오차 허용치가 아니다. 2026 논문에서 제시한 0.0214 등의 값도 FEM 대리 정확도이며 실제 재료 성형이나 그리드 전력 정확도로 전용하지 않는다. 출처: https://doi.org/10.1007/s11740-026-01426-6 .

따라서 실제 프레스는 같은 스트로크의 시간 샘플을 학습과 보류에 나누지 말고, 금형·재료 로트·레시피·장치·시간 블록 중 목적에 적합한 그룹 단위로 봉인한다. 동일 금형 다음 사이클의 내삽과 새로운 금형에 대한 외삽을 다른 시험으로 분리한다(제안). 근거: https://doi.org/10.1007/s11740-026-01426-6 ; https://doi.org/10.1214/23-AOS2276 .

### 6.2 보류 검증 사례 A — 이미 존재하는 데이터로 유압 서브모델부터

ID 제안: M113-ADJ-V01. Beskopylny 등의 데이터 저장소를 사용한다. 아래는 사전 계획이며 실제 보류 계산을 실행한 것이 아니다.

| 항목 | 계약 |
|---|---|
| 공개 자료 | https://github.com/ivliev123/Electro-Hydraulic-Actuator/tree/main/4_ANALIZE_DATA/DATA_Experiment ; 논문 https://doi.org/10.3390/act14070333 |
| 구체 보류 대상 | 이름 기준 exp_data_5_4.csv, 필요시 동일 설정 그룹 5 전체를 별도 외삽 시험으로 봉인. 이번 조사에서 5_4 파일의 원시 내용은 열지 못했다. 1_1은 공개 구조 확인에만 사용 |
| 전제 | 파일명의 첫/둘째 숫자가 실제 어떤 조건을 뜻하는지 저자 스크립트·실험표로 확인. 그룹 매핑이 다른 경우 파일 이름 기준의 계획을 결과를 보기 전에 수정·기록. 원시 파일 및 보정 테이블의 커밋 SHA/해시 고정 |
| 입력 이력 | 원래 시각, 실제 제어명령(목표 위치/속도), 외력 및 초기 위치·압력, 실측 또는 명시된 펌프 회전수/용적, 작동유 조건. 해당 열이 없으면 해당 검증은 불가로 표시 |
| 예측 대상 | $\hat x(t)$ [mm], $\hat p_A(t),\hat p_B(t)$ [MPa]; 유량이 독립 확보되면 $\widehat P_h(t)$ [kW]와 $\widehat E_h$ [kJ/cycle]. 독립 전력 관측 없이는 그리드 예측 검증으로 승격 금지 |
| 관측량 | 원시 ADC를 사전 고정된 보정 식으로 단위 변환한 위치·압력, 독립적으로 계측된 채널. 목표 명령을 실측 정답으로 사용하지 않음 |
| 오차 | 시간가중 위치 RMSE [mm], 압력 RMSE [MPa], 부호 있는 압력/속도 편향, 가능 시 유압 에너지 오차 [kJ/cycle] |
| 합격 기준 | 위치·압력 요구 오차는 실제 다음 단계/제어의 민감도와 계측 불확도로 사전 결정; 해당 프레스 요구치 not found. 추적 오차 문헌 수치를 계측 불확도로 대신하지 않음 |
| 결과 | 공개 파일 후보 선정 완료, 실제 SI 변환·입력 이력 검수·모델 예측 및 오차 산정 not found |

이는 위치·압력 및 유압 부분을 위한 보류 검증이지, 판재 성형 에너지 전체의 검증 완료가 아니다. 같은 폴더의 DATA_Simulation 값을 원시 관측으로 혼용하지 않는다. 모델 학습에 압력의 실제 보류 값을 넣으면 압력 예측이라고 부르지 않는다.

### 6.3 보류 검증 사례 B — 실제 판재 프레스에서 신규 측정해야 하는 최종 검증

ID 제안: M113-ADJ-V02. 목적은 스트로크당 그리드 에너지의 독립 예측. 필요한 데이터가 공개 자료에서 완전히 확인되지 않았으므로, 실행 가능한 사전 시험 프로토콜을 제시한다.

| 항목 | 사전 계약 |
|---|---|
| 대상 장치 | 1개 프레스, 해당 회로도 및 드라이브 종류; 1종 냉간 판재와 금형 ID, 두께·윤활·홀더력 설정 봉인 |
| 교정 시험 | 무부하 접근/복귀, 압력 유지, 단계별 보조전력, 부하와 속도를 독립 변화시킨 시험; 초기 저장 상태 및 온도 기록 |
| 보류 설정 | 안전하게 승인된 교정 범위 안에서 사용하지 않은 부하–속도 조합 및 그 레시피의 첫 완전 스트로크를 사전에 선정. 같은 레시피 반복도 전부 보류. 선정 후 실측 전력 열을 공개하지 않음 |
| 입력 이력 | $x_{\rm cmd}(t)$, $v_{\rm cmd}(t)$, $F_{\rm BHF,cmd}(t)$, 압력 및 펌프/밸브 명령, 소재 $h_0$, 초기 $S$, $T$, 모드 이벤트와 해당 장치 지도; 전력 관측을 입력하지 않음 |
| 별도 조건부 모형 | 실측 $p_A,p_B,Q,x$를 입력하는 모델은 조건부 에너지 예측으로 별도 판정. 완전 순방향 예측과 구별 |
| 예상 산출 | $\widehat P_{\rm grid}(t)$ [kW], $\widehat E_{\rm imp},\widehat E_{\rm exp},\widehat E_{\rm net}$ [kJ/stroke], $\widehat W_{\rm tool}$ [kJ/stroke], $\widehat h_f$ [mm] |
| 독립 정답 | 시간 동기화한 교정된 3상 유효전력계의 전력 적분, 독립 로드셀–변위 적분, 성형 후 두께/형상. 수입·역송 분리 |
| 실제 입력 수열 | not found. 대상 기종과 금형이 미지정이므로 안전·운전 범위를 알 수 없어 임의 압력과 속도를 실제 설비 설정값으로 제안하지 않는다 |
| 판정 | 코드를 봉인한 뒤 실제 전력을 개봉, 오차와 계측 불확도 평가. 현재 결과 not found |

실험 설계의 근거: 로봇 부하·속도/가속·온도 변화 시험 https://doi.org/10.1016/j.rcim.2020.102046 ; 유압 구동 비교 https://doi.org/10.1115/FPMC2021-68797 ; https://doi.org/10.1186/s10033-025-01278-8 ; ISO 측정 경계 https://www.iso.org/standard/66354.html . 수용 기준을 사전에 정의하는 검증 근거 https://standards.nasa.gov/node/263 .

### 6.4 구체 수치 입력이 있는 합성 경계 시험 — 독립 실험과 혼동 금지

아래는 새로운 다중 포트 기능을 검산하기 위한 본 보고서의 인공 입력(문헌 실측값 아님)이다. 1 s 단위 구간으로, 단일 전원과 2개 동시 작동 분기 및 내부 회생을 가정한다. 효율과 압력 등은 소프트웨어 테스트만을 위해 선택했으며 실제 설비 운전값으로 사용하지 않는다. 이론 근거: https://doi.org/10.1186/s10033-025-01278-8 .

| 구간 [s] | 입력 이력 | 예상 전기 버스/그리드 장부 |
|---|---|---|
| 0–1 | 접근, 총 전력 2 kW | 수입 2 kJ |
| 1–2 | 분기 1의 필요압 10 MPa, Q1=0.0001 m³/s; 분기 2의 필요압 4 MPa, Q2=0.0001 m³/s; 공통 공급 마진 1 MPa, 구동 효율 0.8, 기타 전력 없음 | 공급압 11 MPa, 펌프 유압동력 2.2 kW, 전기 수입 2.75 kJ, 분기 부하 전달 1.4 kJ, 압력차 0.6 kJ, 마진 0.2 kJ, 구동 변환 손실 0.55 kJ |
| 2–3 | 유지, 기계 일 0, 계측 또는 모델의 총 전력 0.5 kW 가정 | 수입 0.5 kJ |
| 3–4 | 복귀의 역방향 기계 일 1.0 kJ 중 60%를 내부 DC 저장. 그 구간 보조 전력 0.2 kW는 그리드에서 공급, 회생 전기 역송 없음 | 수입 0.2 kJ, 내부 저장 +0.6 kJ, 회생 손실 0.4 kJ |
| 4–5 | 다음 준비 구간은 DC에서 0.6 kJ 사용, 추가 그리드 수입·손실 없음(이상화) | 수입 0, 내부 저장 −0.6 kJ |

예상 총 수입 $E_{\rm imp}=5.45$ kJ, 외부 역송 $E_{\rm exp}=0$, 순 전기 에너지 5.45 kJ = 약 0.001514 kWh. DC 저장 변화는 전체 사이클 0이다. 1–2 s의 일·손실 수지는 $2.75=1.4+0.6+0.2+0.55$ kJ이다. 1.4 kJ는 두 분기의 전달 일이며 순수 판재 성형 일은 별도다. 회수 가능량이 0.6 kJ라고 해서 총 수입에서 이를 다시 빼지 않는지 확인한다. 시작부터 동일 상태에서 실행/저장/복원을 반복하는 테스트를 포함한다. 제안 수치 단위시험 허용오차 1 J; 설비 실험 허용오차가 아니다. 합성 계산만 제시했으며 실제 코드 실행 결과 not found.

### 6.5 오차, 불확도, 예측구간과 수용기준

보류 스트로크 $i=1,\ldots,N$에 대해(제안 지표):

$$
e_i=\widehat E_i-E_i\quad [{\rm kJ/stroke}],\qquad
{\rm MAE}=\frac1N\sum_i |e_i|,\qquad
{\rm Bias}=\frac1N\sum_i e_i,\qquad
{\rm RMSE}_E=\sqrt{\frac1N\sum_i e_i^2}.
$$

$N$은 서로 구별되는 완료 스트로크 수, $E_i$는 사전에 정한 수입/순에너지 관측 중 해당 지표. 모두 kJ/stroke. 수입과 순에너지, 양품 단위 에너지를 별개 평가한다. $100e_i/E_i$는 % 상대오차이며 $E_i=0$이면 정의하지 않는다. 구간 경계가 정렬된 비균일 시계열의 전력 오차는

$$
{\rm RMSE}_{P,t}=
\sqrt{\frac{\sum_k(\widehat P_k-P_k)^2\Delta t_k}{\sum_k\Delta t_k}}
\quad [{\rm kW}].
$$

시간 분모는 평가한 물리 시간 [s], $P$는 동일 경계의 kW이며, 여러 스트로크의 수가 아니다. 위치·압력·품질은 각각 mm, MPa, 양품 수/검사 수 분모로 기록한다. 수입 에너지가 맞더라도 구간별 피크와 힘–변위가 다른 경우를 놓치지 않는다.

불확도: 독립 정답의 전력 계측 교정·위상·시간 동기·적분·공통 교정 상관, 모델 입력·파라미터·수치 오차를 사전에 목록화한다. JCGM GUM 원칙 https://doi.org/10.59161/JCGM100-2008E . $U_i$ [kJ]를 선언된 포함인자의 확대 검증 불확도로 두고, 모델 오차를 보고 나서 불확도를 임의로 확대하지 않는다.

수용 한도 $\tau$는 예측 오차 분포의 관측 결과가 아니라 사용 목적에서 먼저 정한다. 예를 들어 허용 전기비 오차 $B$ [원/양품], 전기 단가 $c$ [원/kWh], 고정 양품 수 $g$ [양품/stroke]를 전제하면 $\tau_{\rm econ}=3600Bg/c$ [kJ/stroke]. 품질/제어와 피크 요구는 별도 단위를 사용한다. $B,c,g$ 실제값은 not found. 위 식은 단위 및 경제 오차 예산으로부터 유도한 프로젝트 제안이다. 보수적 통과 규칙의 예: $|e_i|+U_i\le\tau$, 명확 실패 $|e_i|-U_i>\tau$, 그 외 불확정. 집계 MAE와 Bias 및 허용 실패율은 별도로 사전 고정한다. NASA-STD-7009B의 프로젝트별 수용 기준 원칙과 연결한다. https://standards.nasa.gov/node/263 .

통계 분야 보완: 잔차를 교정 집합에 모아 split conformal 방식으로 예측구간을 붙일 수 있다. Barber 등(2023)은 교환가능성이 깨진 경우, 특히 시간 드리프트가 있는 상황에서 고전적 보장의 조건이 성립하지 않을 수 있음을 분석하고 가중 방식으로 확장한다. https://doi.org/10.1214/23-AOS2276 ; https://arxiv.org/abs/2202.13415 .

예를 들어 별도의 교정 그룹에서 $r_i=|E_i-\widehat E_i|$ [kJ]를 구하고 $m$개 교정 잔차의 순서통계량 $q=r_{(\lceil(m+1)(1-\alpha)\rceil)}$을 이용해

$$
I_{\rm pred}(z)=[\widehat E(z)-q,\widehat E(z)+q]
$$

로 만든다(요청 순위가 m을 넘으면 유한 구간 보장 불가로 처리). $\alpha$는 사전에 정하는 허용 미포함 확률, $m$은 독립된 교정 사례 수. 교환가능한 설정에서의 주변 예측 커버리지 개념이지 금형마다 보장되는 조건부 커버리지가 아니다. 실제 시간상 연속 스트로크나 소재 변경 등에서 잔차가 서로 의존할 수 있으므로, 장비·레시피 블록 단위 보류 및 시간 드리프트에 따른 실측 커버리지를 함께 보고한다. 새로운 금형으로 자동 전용할 수 있는 신뢰구간 및 커버리지 실측값: not found. 예측구간을 넓게 만들어 합격하는 것과 사전 공학 허용오차를 만족하는 것은 별개다.

## 7. 운영연구·경제·다른 공정으로의 확장

### 7.1 에너지 최적화는 에너지 검증이 아니다

Fernandes, Homayouni, Fontes(2022, Sustainability 14, 6264)는 에너지 고려 job shop 문헌의 속도 조정, 시간별 요금, 유휴 절전 상태와 재시작 비용 사이의 관계를 정리했다. https://doi.org/10.3390/su14106264 . Geng, Liu, Wu(2024, Scientific Reports 14, 30816)는 시간별 요금 아래 분산 2단 유연 job shop의 완료 시간과 에너지 비용을 함께 다루는 학습 기반 최적화를 제시했다. https://doi.org/10.1038/s41598-024-81064-z ; https://www.nature.com/articles/s41598-024-81064-z .

우리 공정 모델의 소비량 $E$가 검증된 뒤에만, 공장 운영 레이어에서 다음 제안식으로 최적화한다.

$$
C_E=\sum_k(c_{{\rm imp},k}E_{{\rm imp},k}
-c_{{\rm exp},k}E_{{\rm exp},k}),\quad
P_{\rm peak,window}=\max_j\frac{E_{{\rm imp},j}^{\rm window}}{\Delta t_j^{\rm window}}.
$$

첫 식은 에너지 kWh, 가격 원/kWh, 비용 원. 두 번째 식은 에너지 kWh와 수요 계량창 시간 h를 사용하면 kW. 실제 요금제의 피크 과금 및 역송 보상 가능 여부를 명시하고 임의 보상율을 가정하지 않는다. 같은 에너지라도 사용 시각이 달라 비용은 다를 수 있으므로 kWh 절약, 원 절약, 품질 제약을 서로 다른 성과로 표시한다.

유휴 정지의 단순 손익분기 시간(제안):

$$
t_{\rm BE}=\frac{E_{\rm restart}}{P_{\rm idle}-P_{\rm sleep}},
$$

$E_{\rm restart}$는 수면·재시작 전환의 순 추가 에너지 [J], $P_{\rm idle},P_{\rm sleep}$ [W], $t_{\rm BE}$ [s]. 분모 양수, 재시작·품질 및 안전 제약 충족, 전력 차 일정이라는 가정에 한한다. 이 식의 구체 프레스 수치 not found. 근거는 절전 모드 전환과 재시작의 에너지 상쇄를 다룬 Fernandes 등 §4.2 https://doi.org/10.3390/su14106264 . 공장 작업 스케줄러가 임의로 압력 제한 및 안전 인터록을 변경하지 않도록 한다.

부품 단위 보고값은

$$
{\rm SEC}_{\rm good}=\frac{\sum_{\rm strokes}E_{\rm imp}+E_{\rm idle,allocated}}
{N_{\rm good}},
$$

kWh/good part; $N_{\rm good}$는 동일 기간에 품질 기준을 통과한 부품 수. 스트로크 자체에 이미 귀속된 유휴 전력은 $E_{\rm idle,allocated}$로 다시 추가하지 않는다. 불량품에 사용한 에너지도 분자에 포함하되 양품 수는 품질 모형으로 결정하고, $N_{\rm good}=0$이면 미정의. 단위 구분의 이웃 분야 근거: https://zenodo.org/records/20309380 ; https://doi.org/10.3390/su14106264 .

### 7.2 다른 공정에 공통화할 것과 어댑터에 남길 것

| 대상 | 공통 엔진에 전용 가능한 부분 | 공정 전용 및 미검증 부분 |
|---|---|---|
| 배터리 조립/가압·핸들링 | 힘×속도와 전력 포트, 보조 전력, 위치 제어, 동기 로그 | 전지 압축/품질·화학 상태 모델 및 그 계수. not found. 방법 근거 https://doi.org/10.3390/act14070333 |
| 금속 프레스/프레스 브레이크 | 모드·스트로크 에너지, 독립 금형별 하중과 형상 | 소재의 소성 구성식·접촉·형상 반응. https://doi.org/10.1007/s11740-026-01426-6 |
| 사출/압축 성형 | 설정 ID 및 사이클별 센서·에너지·품질 조인, 반복 측정 | 폴리머 열·점도·유동과 금속 판재 소성은 다른 물리. https://b2share.eudat.eu/records/fkk68-zyf30 |
| 코팅·롤 이송 | 전동기/펌프와 보조전력 적산, 상태별 회계 | 도포 두께·건조·표면 반응에 필요한 독립 식 및 계수 not found. 방법 근거 https://www.sintef.no/en/publications/publication/2365962/ |
| 로봇/조립/물류 핸들링 | 경로·부하별 구동 손실, 회생, 제어 및 대기 비용 | 관절 구조·감속기·동역학 및 공급 전원 경계별 파라미터. https://doi.org/10.1016/j.rcim.2020.102046 |
| 공장 운영 | 구간 에너지, 시간별 요금, 품질/생산 시간, 피크 수요 | 가격·설비·품질 조건의 실제 입력, 정책 효과 검증. https://doi.org/10.3390/su14106264 ; https://doi.org/10.1038/s41598-024-81064-z |

공통 엔진 인터페이스 제안: DriveTopology, PowerPort, ModeEvent, StoredEnergyState, PartState, EnergyLedger, EvidenceEnvelope, ValidationContract를 별개로 유지한다. 기존 Modelica/FMI 솔버를 사용하는 경우 실제 지원되는 상태 저장·복원 및 이벤트 기능을 확인하여 연동하고, 사용하지 않는 경우에도 동일 단위 및 장부 불변식을 유지한다. 기준: https://fmi-standard.org/docs/3.0.2/ ; https://www.sintef.no/en/publications/publication/2365962/ . 이름 및 등급은 기존 코드를 확인하여 채택할 설계 제안이지 이미 구현된 API가 아니다.

## 8. 조사 범위·확인 수준·제한

- 기존 일반 보고서의 본문과 출처 목록을 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M113/webgpt.md . 일반 조사의 직접 프레스 계측과 효율 지도 대신 건설기계·로봇·공정 데이터·공동 시뮬레이션·통계 및 OR의 전용 가능성을 중심으로 선정했다.
- 웹에서 원 연구 및 기관 저장소를 검색하고, Aalto 연구 기록, Liang 등의 Springer 전문 HTML, Kheirandish 등의 전문 HTML, FMI 공식 명세, SINTEF 연구 기록, B2SHARE 및 Zenodo 레코드, 공개 GitHub 디렉터리와 첫 ADC 원시 CSV를 직접 열었다. 일부 Elsevier·MDPI·PMC 페이지는 403/429 또는 CAPTCHA로 전문 열기에 실패하여 출판사 검색 인덱스, 공개 원문 발췌 및 대학/공공 저장소 자료에서 확인한 내용만 인용하였다. 해당 논문의 전문 전부를 읽었다고 주장하지 않는다. PDF 전문 분석 대신 확인 가능한 HTML 및 저장소 기록을 사용하였다.
- 2026년 자료는 Qiao 등의 2026년 Energy 논문, 무금형 성형 대리모델, RWTH 현장 데이터 및 사출성형 공개 메타데이터를 포함하였다. 이 조사만으로 해당 연도의 모든 연구를 포괄하거나 최종 최신이라고 주장하지 않는다.
- 직접 프레스의 원시 압력·변위·실전력 삼중 동기 데이터, 모든 계기 불확도, 독립 측정된 범용 효율 계수 및 실제 보류 검증 결과는 not found. 공개 ADC 파일은 원시 구조만 확인했고 물리 단위와 채널 교정을 완전 검수하지 못했다. 데이터 파일 수와 그림 위치의 확인은 해당 모델의 실험 검증과 다르다.
- 본 보고서에서 제안한 식, 허용오차, 소프트웨어 테스트, 파일 분할 및 모형 계층은 연구 근거에서 도출한 설계안으로, 문헌의 실측 계수나 TAKT의 완료된 실험으로 해석하면 안 된다.

## 9. 최종 권고 — 이 시각이 우리 문제를 바꾸는 지점 → 출처

| 권고 ID | 이웃 분야 연구로 달라지는 구현/판정 | 근거 URL |
|---|---|---|
| M113-A01 | 압력–유량, 힘–속도, 전기 포트를 분리하고 부하/속도/방향별 구동·회생 효율 사용 | https://doi.org/10.1016/j.energy.2020.119291 ; https://doi.org/10.1115/FPMC2021-68797 |
| M113-A02 | 램/쿠션/홀더 공통 펌프에서 최고 필요압과 동시 분기 유량의 불일치 손실, 반환 회로를 별도 계산 | https://doi.org/10.1186/s10033-025-01278-8 |
| M113-A03 | DC·축압기 저장상태와 내부 회생/그리드 역송을 다른 장부로 저장, 구동 모드 선택 | https://doi.org/10.11832/j.issn.1000-4858.2022.04.010 ; https://doi.org/10.1016/j.energy.2026.140017 |
| M113-A04 | 실측 초기/최종 두께 및 힘–변위, 위치 명령/실제값을 독립 계측. 소재 형상과 에너지 모델을 분리 | https://www.iso.org/standard/77951.html ; https://doi.org/10.3390/act14070333 ; https://doi.org/10.1007/s11740-026-01426-6 ; https://doi.org/10.18419/DARUS-5589 |
| M113-A05 | PLC 이벤트와 센서 기록 동기화, 실험/설정/부품/반복 ID를 공통 데이터 계약으로 유지 | https://doi.org/10.1016/j.dib.2024.110619 ; https://b2share.eudat.eu/records/fkk68-zyf30 |
| M113-A06 | 장비 모드별 온도·부하·속도·마찰을 독립 식별하고 범위 밖 운전 차단 표시. 외부 효율 수치를 프레스 기본값으로 사용하지 않음 | https://doi.org/10.1016/j.rcim.2020.102046 ; https://doi.org/10.1115/FPMC2021-68797 |
| M113-A07 | 실제 물리 시간의 이벤트 분할 및 FMI 상태 관리와 접속 에너지 잔차 검산 | https://fmi-standard.org/docs/3.0.2/ ; https://www.sintef.no/en/publications/publication/2365962/ |
| M113-A08 | 유압 부분 검증용 공개 ADC 로그와 동기 그림을 신규 자원으로 등록하되 원시 삼중 채널·교정 확인 전 그리드 검증 보류 | https://github.com/ivliev123/Electro-Hydraulic-Actuator/tree/main/4_ANALIZE_DATA/DATA_Experiment ; https://raw.githubusercontent.com/ivliev123/Electro-Hydraulic-Actuator/refs/heads/main/4_ANALIZE_DATA/DATA_Experiment/exp_data_1_1.csv ; https://doi.org/10.1186/s10033-025-01278-8 |
| M113-A09 | 보류는 스트로크/레시피/장치 그룹 단위; 예측구간 커버리지, 실측 허용오차 및 센서 불확도를 구별 | https://doi.org/10.1007/s11740-026-01426-6 ; https://doi.org/10.1214/23-AOS2276 ; https://doi.org/10.59161/JCGM100-2008E ; https://standards.nasa.gov/node/263 |
| M113-A10 | 공장 스케줄러에서는 시간별 에너지 비용·피크·양품 분모·절전 재시작 손익을 별도 평가; 최적화 성능은 물리 모델 정확도의 대체물이 아님 | https://doi.org/10.3390/su14106264 ; https://doi.org/10.1038/s41598-024-81064-z ; https://zenodo.org/records/20309380 |
