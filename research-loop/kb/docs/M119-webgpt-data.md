---
id: M119-webgpt-data
question_id: M119
domain: manufacturing-processes
source: webgpt-data
title: 갠트리 동시축 이동과 정착 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_GANTRY 행의 공정 모델·실측 연결 한계
---
# M119 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M119 — 갠트리 이송 안정화 시간의 재사용 가능한 검증 근거 조사

조사일: 2026-11-29. 범위: 공개 실측 자료, 벤치마크, 재현 패키지, 공개 구현 및 검증 데이터 계약. Deep Research 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M119/webgpt.md (읽은 blob SHA f64cfa6a6425debe10a2fe62bb3719a95a459ef2)를 확인하고, 거기서 다룬 Park의 포크 진동, Han의 양단 HIL, Li의 추종오차, RoboLoc-G, Ruckig, Modelica의 일반 설명은 반복하지 않는다. 이들 중 필요한 것은 자료 유형을 구분하는 비교 기준으로만 인용한다.

## 0. 결론: 모델을 검증하는 데이터가 아니라 데이터가 검증할 수 있는 모델의 부분을 등록한다

**권고: 동기 궤적 + 폐루프 축 응답 + 하중·위치별 저차 구조진동 + 목표 대역 체류 판정의 네 부분을 분리하고, 각 부분에 별도의 공개 데이터 및 보류 시험을 매핑한다.** 특히 다음 세 가지 신규 자료를 우선 채택 후보로 선정한다.

1. NIST 2차원 갠트리: 실제 위치 로그와 네 목표점별 dwell이 있는 재현 데이터. 공장 이벤트, 대역 통과, 통신 장애에 따른 긴 체류 및 중단 검증에 직접적이다. 하중별 고주파 구조 모드의 검증으로 승격하지 않는다. https://doi.org/10.18434/M32100 ; https://catalog.data.gov/dataset/measurement-dataset-for-a-wireless-gantry-system
2. Xu의 DaRUS 5축 공작기계 자료: 주파수 영역 식별, 단축 추종, 다축 추종과 강건성 시험을 분리한 239.8 MB 재현 패키지. 컴플라이언스가 존재하는 서보축 모델 검증의 가장 유력한 신규 후보이다. https://doi.org/10.18419/DARUS-6114 ; https://doi.org/10.1145/3808871.3808873
3. RMPD: 실제 적재량을 변화시킨 산업용 로봇의 대규모 명령/레이저 TCP 측정 데이터. 적재 상태의 외부 위치계측 및 보류 분할에 유용하지만 직교 갠트리의 구조계수나 정지시간을 직접 입증하지 못한다. https://zenodo.org/records/18549433 ; https://doi.org/10.1007/s00170-026-18597-2

[확립: 공개 자료의 존재와 기록된 조건] 위 자료에는 실제 기계에서 얻은 데이터가 있다. [관행/권고] 단계별 검증과 서로 다른 장비의 evidence scope 분리는 이 보고서의 설계 제안이다. [미확립] 완전한 강체 파지형 산업 갠트리에서, 실제 부품점의 정지 후 절대 목표오차, 전체 기초 가속도 이력, 하중/스팬/편하중, 독립 식별한 주파수·감쇠·참여율과 동적 교정 불확도를 모두 갖춘 다운로드 가능한 단일 데이터셋: **not found**. 공개 파일이 존재한다는 것과 실제 수치 검증을 완료했다는 것은 다르다.

본 보고서에서 수치는 자료 저자의 보고값, 명시적 유도값, 제안 시험값으로 구분한다. 고정된 부품을 점대점 이송하고 정지시키는 직교 갠트리를 기본으로 가정한다. 매달린 로프 하중, 충돌, 흡착 미끄럼 및 접촉 후 힘제어는 별도 물리 모형이다. 실제 장비의 안전 승인이나 인터록 해제를 대신하지 않는다.

## 1. 증거 채택 등급과 공정 경계 (질문 a)

### 1.1 무엇을 검증할 것인가

검증 단위는 이동 1회이며, 반복 이동을 포함한 전체 실행(run), 장비, 하중 조건, 위치 조건, 명령 이력의 식별자를 함께 보존한다. t0 [s]는 이동 명령 실행 기준시각, tm [s]는 마지막 참조축의 이동 종료, tr [s]는 목표 대역 유지 확인 완료, tend [s]는 관찰 종료다. 통신 송신 시각은 실제 명령 실행 시각과 다르므로 따로 기록한다. 파지, 이송, 안정화, 공정 인터록, 해제는 별도 사건으로 저장한다. NIST의 네 위치별 체류 기록은 이 계약의 실측 사례이다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927168 ; 안정화 특성의 표준 참조: https://www.iso.org/standard/22244.html (ISO 9283:1998); 개별 축 위치 정확도 및 반복성: https://www.iso.org/standard/55295.html (ISO 230-2:2014).

| 항목 | 단위 | 등록 필드/측정 방법 (본 보고서 제안) | 공개 자료에 존재하는 예시 및 근거 |
|---|---|---|---|
| 순수 적재물 질량 mp, 이동 공구 질량 mt, 합산 질량 및 관성 | kg, kg·m² | 교정 저울·질량특성, 공구 포함 여부 및 CG [m]를 기록. 모드 유효질량과 구분 | RMPD 12–22 kg은 공구 포함 총 끝단 하중. https://doi.org/10.1007/s00170-026-18597-2 |
| 레일 스팬 L, 가로보의 하중 위치 xh, Z 돌출 | m | 실제 지지선 중심 간격과 CAD 및 실측 좌표. 작업범위는 스팬이 아님 | 위치 의존 모드 관측의 중요성: https://doi.org/10.1109/TCST.2020.2974140 |
| 목표 및 참조 이력 qr(t), 실제 기초 위치 qb(t) | m | PLC/G-code, 엔코더/스케일 로그; 시각 및 좌표계 버전 고정 | https://zenodo.org/records/15989282 ; https://catalog.data.gov/dataset/measurement-dataset-for-a-wireless-gantry-system |
| 실제 가속도 ab(t), 최대 허용 가속도 A, 저크 J | m/s², m/s³ | 제어 로그 및 동기 IMU, 미분 시 필터·경계 조건 기록. 명령과 실측 분리 | 가속도 CSV 채취 도구: https://github.com/Klipper3d/klipper/blob/master/docs/Measuring_Resonances.md |
| 부품 기준점 p(t), 절대 목표 p*, 공차 ε | m (보고 mm/µm) | 부품 자체에 외부 센서 표적. 좌표 변환, 동적 교정, 시각 동기, 공차 출처 | 명령/레이저 비교 사례: https://doi.org/10.1007/s00170-026-18597-2 ; 세 종류 센서 비교: https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f |
| 구동력 F, 소비 전력 Pel, 에너지 | N, W, J | 토크 변환계수와 전류/전력계 경계, 회생 부호 포함 | EMPS 힘 입력: https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/nonlinear_benchmarks/benchmarks.py ; 고속 CNC 전력 채널: https://data.mendeley.com/datasets/w35nf2fw5m/1 |

에너지 장부는 실제 전력 적분 $E=\int_{t_0}^{t_r}P_{\rm el}(t)dt$ [J]로 계산한다. $1\,{\rm kWh}=3.6\times10^6\,{\rm J}$ (단위 정의). 단순 이상 병진 모델의 기계적 전력은 $Fv$ [W]이므로 이것을 실제 전력으로 동일시하지 않는다. CNC HF 자료는 전력 채널과 축 운동의 동시 취득 가능성에 대한 증거이며 이송 에너지계수 자체를 제공하지는 않는다. https://data.mendeley.com/datasets/w35nf2fw5m/1

### 1.2 등급과 검증 대상

| 등급 (이 보고서의 분류) | 조건 | 할 수 있는 판정 |
|---|---|---|
| A | 실제 해당 장비/부품에 대한 원시 입력·독립 출력·교정 불확도·하중 및 정지 이력·독립 계수 | 사용 목적에 따른 정량 외부 검증 |
| B | 실제 관련 장비의 공개 시계열. A의 일부 메타데이터 또는 동일 장비 조건 부족 | 해당 하위 모델의 재현/비교 검증 |
| C | 다른 계열 기계의 실측, 공개 그림, 정적 보정 자료, 간접 가속도/힘 자료 | 물리 구조 가설, 알고리즘 또는 계측법 검증 |
| D | 합성 해, 수치 라이브러리, 시뮬레이션 코드 | 방정식 구현 verification. 현실 정확도 validation 불가 |

A 등급을 충족하는 공개 자료: not found. 등급은 데이터 자체의 품질 순위가 아니라 M119 적용 범위의 분류다. 같은 자료도 사용 목적에 따라 B 또는 C가 된다. 검증 오차와 사용목적 합격 기준 분리의 방법론 참조: Eça 등(2020)의 V&V 20 해석 자료 https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

## 2. 신규 공개 자료: 갠트리 직접 계측과 유연 구동계

### 2.1 D01 — NIST Measurement Dataset for A Wireless Gantry System (B: 공정 이벤트 및 실제 위치, C: 적재 구조진동)

- 데이터: NIST, 2019년 수정/2020년 공개 카탈로그 등재. DOI https://doi.org/10.18434/M32100 ; 카탈로그 https://catalog.data.gov/dataset/measurement-dataset-for-a-wireless-gantry-system ; 저장소 https://data.nist.gov/od/id/mds2-2100 .
- 동반 논문: Mohamed Kashef, Richard Candell, Sebti Foufou (2019), On the Impact of Wireless Communications on Controlling a Two-Dimensional Gantry System, ASME Manufacturing Science and Engineering Conference, MSEC2019-2896. 저자 공개 원문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927168 .
- 다운로드 ZIP: https://data.nist.gov/od/ds/mds2-2100/Dataset_Gantry_System_Edited.zip ; SHA256: https://data.nist.gov/od/ds/mds2-2100/Dataset_Gantry_System_Edited.zip.sha256 . 메타데이터 meta_data.csv 및 README.doc가 포함된다고 카탈로그에 명시되어 있다. 위치 파일의 정확한 내부 경로/열/개별 파일명/압축 크기: not found (이번 조사에서 ZIP 미다운로드).
- 이용권: 카탈로그가 NIST 자체 이용 조건 https://www.nist.gov/open/license 를 지정한다. 비-SRD NIST 직원 생산 자료의 재사용·수정·배포에 관한 출처 표기 및 변경 고지 조건을 확인한다. 제3자 저작물이나 SRD까지 같은 조건으로 자동 간주하지 않는다.
- 실험: 상용 X-Carve를 2축으로 사용. 8,000 mm/min(=133.33 mm/s, 단위 변환), 기계 위치 분해능 약 0.1 mm. OptiTrack V120 Trio 카메라 3대, 120 Hz(표본 간격 약 8.33 ms), 각 640×480 픽셀. 논문 System Model, Data Acquisition, Fig.2.
- 네 점을 8×10 inch(203.2×254 mm)의 직사각형으로 이동하고, P1/P2/P3/P4에서 각각 2/1/0.5/0.1 s 명령 체류. 설정당 5회, 회당 30사이클(최대 150회/목표점), 통상 약 347 s/run. 대역 반경 R=0.25 mm. 논문 Experimental Setup, Data Analysis, Eq.(1)–(5), Tables 1–6. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927168
- 알려진 실패/제약: 열악한 무선 조건에서 통신 중단·과도 체류·미완료 run이 실제 보고된다. 이것을 구조적 감쇠 부족의 증거로 취급하면 안 된다. 논문 Incomplete Runs 및 카탈로그 동일 URL. 탑재 부품의 질량, 스팬, 실제 축 가속도·저크 전체, 절대 동적 카메라 불확도, 링다운 FRF: not found. 0.1 mm는 기계 분해능이지 계측 확대불확도 U가 아니다. 120 Hz에서 0.1 s dwell은 명목 12 표본에 불과하며 이는 구조모드의 미세한 안정화 시간을 보증하지 않는다(직접 계산).

원 논문의 대역 검출 및 체류 정의(좌표를 mm로 통일):

$$
r_i(t)=\sqrt{(x(t)-x_i)^2+(y(t)-y_i)^2},\qquad r_i(t)\le R.
$$

$$
\bar d_i=\frac{1}{MN}\sum_{m=1}^{M}\sum_{n=1}^{N}d_i(m,n),\quad
\tilde e_i=\frac{1}{MN}\sum_{m,n}\frac{|d_i(m,n)-D_i|}{D_i}.
$$

$d_i$는 중단 없이 대역 안에 있었던 실제 시간 [s], $D_i$는 명령 체류 [s], $M,N$은 run 및 cycle 수. $\tilde e_i$는 무차원이며 분모는 해당 목표점의 명령 체류 시간이다. 전체 평균은 네 목표점의 $\tilde e_i$ 산술평균. 식 및 조건 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927168 . 위 원 논문처럼 완주한 run을 계산할 때도 미완주 수를 별도 기록한다. 이 보고서의 추가 권고는 결측 cycle을 0으로 채우지 않고 관측된 분모와 계획된 분모를 각각 보존하는 것이다.

검증 가능: 대역 진입/이탈, dwell, 이송 사이클, 통신-기계 분리, 타임아웃. 검증 불가: 구동계 특정 감쇠, loaded TCP의 µm 안정화 정확도, 3축 동시 대각 이동, 실제 부품 파지 안정성. 원시 시간열을 다운로드하고 목표좌표 및 단위를 README와 대조해야만 수치 점수를 산출할 수 있다.

### 2.2 D02 — Stuttgart DaRUS 유연 기계 서보 재현 패키지 (B: 구동축의 모델 식별 및 응답 검증)

Xu, Haijia (2026), Replication Data for: Evaluation of Sliding-Mode Position Controllers on Multi-Axis Machine Tools with Compliant Mechanics, DaRUS V1. https://doi.org/10.18419/DARUS-6114 ; 저장소 메타데이터 https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-6114 .

논문: Haijia Xu, Claudius Horsch, Christoph Hinze, Alexander Verl (2026), RAM 2026, ACM, pp.44–50. https://doi.org/10.1145/3808871.3808873 ; 기관 서지 https://www.isw.uni-stuttgart.de/en/institute/team/Grupp-00001/ .

크기: 원본 ZIP 239.8 MB, archival ZIP 239.7 MB. 저장소 Download Options에서 Original Format을 선택한다. 데이터셋 이용권: not found (메타데이터 색인은 읽었으나 직접 재열람 및 API 접근 실패; 배포 전 확인 필수). 기록 수, 각 파일 이름·형식·sampling rate·단위·센서 교정표: not found. 자료는 5축 밀링 기계에 관한 것이며 다음 폴더가 명시된다.

| 원시 자료 위치 (저장소 폴더명) | 저자의 목적 | TAKT에서 독립적으로 사용할 역할 |
|---|---|---|
| 01_sysid_freq | 속도 sweep에 의한 주파수 영역 식별 | 공진과 축 전달함수 식별 |
| 02_single_axis_tracking | 단축 시간영역 추종 | 1축 보류 예측 |
| 03_single_axis_prbs | 단축 PRBS 주파수 성능 | 독립 동특성 비교 |
| 04_robustness_test | 파라미터 불확도에 대한 강건성 | 계수 오차/외삽 경고 |
| 05_observer | Kalman filter 검증 | 상태 추정 코드 비교 |
| 06_multi_axis_tracking | 다축 과도 추종 | 동기축 결합 보류 검증 |

전체 표 출처: https://doi.org/10.18419/DARUS-6114 . 같은 저장소에는 인버터 속도 PI의 $K_{pv}=0.035\,{\rm Nm/(rad/s)}$, $T_n=2.6\,{\rm ms}$, 위치 P의 $K_{pp}=35\,{\rm s^{-1}}$가 명시되어 있다. 이들은 해당 제어기 설정값이지 구조 감쇠가 아니다.

해당 제어기 구조를 이상화한 구현 제안:
$$
v_{\rm cmd}=K_{pp}(q_r-q_b),\qquad \tau_{\rm cmd}=K_{pv}(v_{\rm cmd}-v)+\frac{K_{pv}}{T_n}\int(v_{\rm cmd}-v)\,dt.
$$

이 식의 토크 단위는 속도에 rad/s인 회전 모터 좌표를 쓸 때 일치한다. q가 회전 좌표 [rad], v [rad/s]일 때 직접 적용하고, 병진 q [m]와 v [m/s]에 그대로 혼용하지 않는다. 볼스크루/기어 환산비, saturation, feedforward, anti-windup 등은 실제 실험 설정을 확보해 추가한다. 수식은 공개 설정값과 PI 구조에서 유도한 제안이며 논문 코드 그대로라고 주장하지 않는다.

알려진 한계: 논문의 초록은 경량 기계 구조의 자세 의존 컴플라이언스가 단순 주파수 필터링으로 보상하기 어려운 상황을 설명한다. https://doi.org/10.1145/3808871.3808873 . 이번 조사에서는 논문 전문 및 실제 파일을 읽지 못해 구체 모드 계수와 시험의 오차 크기를 인용하지 않는다. 가공 기계의 축 추종 결과는 갠트리 부품점의 절대 안정화가 아니다. 주파수 식별 데이터와 다축 시간열의 분리가 핵심 가치다.

### 2.3 D03 — EMPS (Electro-Mechanical Positioning System) (B: 단축 구동 및 마찰)

A. Janot, M. Gautier, M. Brunot (2019), Data Set and Reference Models of EMPS, Workshop on Nonlinear System Identification Benchmarks, Eindhoven, Apr.10–12. 공개 벤치마크 https://www.nonlinearbenchmark.org/benchmarks/emps . 다운로드 링크는 벤치마크 페이지 및 공개 로더에 있다: https://drive.google.com/file/d/1zwoXYa9-3f8NQ0ohzmjpF7UxbNgRTHkS/view .

코드가 사용하는 ZIP 예상 크기 1,949,929 bytes(로더 상수이지 이번에 실제 다운로드한 크기가 아님), 파일 DATA_EMPS.mat (train), DATA_EMPS_PULSES.mat (test). MAT 변수 qm(실측 위치), qg(참조 위치), t(시간), vir(부하측에 환산된 모터 힘 [N]). 표본 주기는 t[1]−t[0]에서 읽는다. 데이터셋 물리 위치 단위의 독립 교차 확인, 전체 샘플 수, 실제 표본주기, 실험 장비 질량/마찰계수 범위, 계측 불확도 및 데이터 라이선스: not found. 코드의 라이선스와 데이터 라이선스는 별도다. 코드 원문 https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/nonlinear_benchmarks/benchmarks.py ; 코드 LICENSE https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/LICENSE (BSD-3-Clause).

표준 벤치마크는 입력 vir, 출력 qm을 사용하고 test 초기 20 샘플의 상태 초기화를 허용한다. 공식 README의 EMPS submission 단위가 ticks/s로 적혀 있으나 로더는 qm 위치를 출력한다. 문서-코드 단위의 정합성을 원 MAT와 설명 파일로 대조하기 전 m, mm 또는 속도로 임의 환산하지 않는다. https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/README.md ; 위 benchmarks.py.

실제 prismatic drive의 마찰 비선형성 및 폐루프 상태에서의 계측이라는 점이 가치다. 모델 후보(일반 Newton 식에서 직접 유도):

$$
m\ddot q=F(t)-b_v\dot q-F_c\operatorname{sgn}(\dot q)-F_0,\quad \dot q\ne0.
$$

$m$ [kg], $q$ [m], $F,F_c,F_0$ [N], $b_v$ [N·s/m]. $\dot q=0$에서 Coulomb 부호함수를 그대로 사용하지 말고 정지 마찰력의 가능 집합과 breakaway 조건을 따로 처리한다. 위 모델은 EMPS의 입력/마찰 구조에 대응하는 최소 후보이지 원 저자가 식별한 모델 파라미터의 복제가 아니다. https://www.nonlinearbenchmark.org/benchmarks/emps .

검증 가능: 실제 힘 이력 기반 단축 상태예측, 반전/정지 마찰, 폐루프 계측 재생, 독립 train/test. 검증 불가: 참조 명령만으로 새로운 폐루프에서의 반응 보장(실측 힘을 입력하면 제어기 오차가 숨겨짐), 다축 동기, 하중 위치별 유연 모드, 외부 부품점 안정화. 데이터가 폐루프라는 조건 때문에 입력과 잡음의 상관 가능성도 고려한다. 실제 마찰계수와 감쇠값을 추정하고 검증한 결과: not found/미실행.

### 2.4 D04 — 유연 wafer stage의 위치 의존 모달 실험 (C: 공개 논문 그림)

Robbert Voorhoeve, Robin de Rozario, Wouter Aangenent, Tom Oomen (2021), Identifying Position-Dependent Mechanical Systems: A Modal Approach Applied to a Flexible Wafer Stage, IEEE Transactions on Control Systems Technology 29(1), 194–206. https://doi.org/10.1109/TCST.2020.2974140 ; 공개 기관 원문 2.93 MB, TAVERNE 열람 조건: https://research.tue.nl/en/publications/identifying-position-dependent-mechanical-systems-a-modal-approac/ ; https://pure.tue.nl/ws/portalfiles/portal/182742273/Identifying_Position_Dependent_Mechanical_Systems_A_Modal_Approach_Applied_to_a_Flexible_Wafer_Stage.pdf .

원문 Eq.(1)–(3), Eq.(7), Fig.7–8: 유연체 동역학을 고정된 상태행렬과 위치에 의존하는 관측행렬로 기술하는 특수 경우. 식별 LMFD 상태차수 46에서 모달 모델 24로 줄였고 주요 FRF 공진은 약 1 kHz까지 양호하게 재현되나 고주파에는 누락 모드가 있다. Fig.7의 비교는 전체 16×7 식별 시스템 가운데 3×7 부분이다. 즉 공간 관측점과 모드 생략의 영향이 실험으로 확인된 사례이며, 이를 갠트리의 주파수 범위나 상태차수 요구로 이전하면 안 된다.

형식:
$$
M\ddot z+C\dot z+Kz=Bu,\qquad y=C_y(\rho)X+D_y(\rho)u,\qquad X=[z^\top,\dot z^\top]^\top.
$$
병진 정규좌표를 택한 경우 $M$ [kg], $C$ [N·s/m], $K$ [N/m], $z$ [m], $u$ [N]이고 $B$는 힘 분배행렬, $\rho$ [m]는 관측 위치다. 혼합 회전 좌표라면 행별 단위를 정의한다. 원 논문은 단일 유연체의 위치 변화에서 상태행렬이 고정되는 특수 조건을 제시한다. 하중 위치 변화가 실제 동역학까지 변경하는 갠트리는 A(ρ), B(ρ)도 바뀔 수 있다. 독립 다운로드 가능한 FRF 수치열, 적재별 모드 계수의 기계 판독 표, 정지 후 절대 부품오차 및 교정 불확도: not found. 공개 PDF를 원시 데이터나 CC BY 데이터셋으로 분류하지 않는다.

## 3. 적재 상태의 외부 위치·마찰·유틸리티 자료 (질문 c,d 보완)

### 3.1 D05 — RMPD: Robot motion and performance database (C: 적재 로봇, B: 외부 위치오차 처리)

Gustavo Barros, Noel Appel, Bernd Kuhlenkötter (2026), Zenodo V1, CC BY 4.0, https://zenodo.org/records/18549433 ; https://doi.org/10.5281/zenodo.18549433 . 동반 논문: Gustavo Barros, Noel Appel, Felix Thomas, Bernd Kuhlenkötter (2026), The International Journal of Advanced Manufacturing Technology 145, 4201–4221, https://doi.org/10.1007/s00170-026-18597-2 .

| 항목 | 메타데이터/논문 보고값 |
|---|---|
| 로봇 | ABB IRB4400, IRC5 제어기 |
| 총 끝단 하중 | 12–22 kg (맞춤 공구 포함) |
| 작업공간 | 1.5 × 2.2 × 1.6 m |
| 프로그램 TCP 속도 | 100–3,000 mm/s (실제 속도와 구분) |
| 전체 | 31,025 trajectories, 103,073 segments |
| 평균 길이 | 명령 1,437 samples, 실측 3,011 samples/trajectory |
| 외부 계측 | Leica AT960 laser tracker, 1,000 Hz, 논문에 보고한 정확도 사양 ±(15 µm + 6 µm/m) |
| 파일 | samples.zip 4.0 MB, schema_rmpd.sql 28.6 kB, rmpd.dump 28.1 GB |
| 전체 DB 복원 크기 | 약 150 GB (저장소 설명) |

출처: https://zenodo.org/records/18549433 ; 논문 §3.1 및 Fig.2 https://link.springer.com/article/10.1007/s00170-026-18597-2 .

입수: Zenodo 파일에서 먼저 samples.zip과 schema_rmpd.sql을 받는다. 전체가 필요할 때 PostgreSQL 및 pgvector를 준비하고 저장소 안내의 pg_restore -d rmpd -v rmpd.dump를 실행한다. 두 스키마로 명령 및 측정 시계열과 segment/trajectory 지표가 관리된다. 라이선스 출처는 위 데이터 레코드. 원자료의 자료별 스키마 컬럼과 정지 이력은 다운로드 후 검증해야 한다.

실제 측정의 강점: 실제 TCP와 명령 양쪽의 기록이 있고 부하 변화 및 외부 계측이 있다. 동적 계측 전체 확대불확도(좌표·표적·레이저 동기 포함), 정지 후 공차 유지 구간의 지속시간, 가로보 스팬 및 직교 기초 가속도, 독립 모드 계수: not found. 위 ± 사양을 실제 시험의 전체 불확도로 간주하지 않는다. 경로 정렬 지표(DTW)는 특정 시각의 위치 오차 및 정지시간을 보존하지 않을 수 있으므로 시간 기반 목표 대역 검증에 그대로 사용하지 않는다.

알려진 표본 편향: 도달 불가능 명령이 제외되며, 원호는 추가 기구학 제약 때문에 상대적으로 적다. 저자는 기존 특징 기반 보간법이 학습공간 밖에서 성능이 저하된 경험을 보고한다. 출처 논문 §2–3.1 https://doi.org/10.1007/s00170-026-18597-2 . 정확한 같은 하중/장비의 개별 정지 후 링다운에 대한 결과는 아직 확인하지 않았다. 동일 trajectory의 segment를 train과 test에 나누는 것은 본 보고서에서 금지한다. 하중별 반복과 trajectory 전체를 보류하는 후보이며, 갠트리 계수 보정에는 사용하지 않는다.

### 3.2 D06 — KUKA KR5의 ISO 9283 계측 비교 (C: 다중 센서 좌표/정적 오차)

Jonathan Riise, Gareth Pierce (2017), Dataset for Pose Accuracy and Repeatability Study of a KUKA KR5 Robot, University of Strathclyde, CC BY 4.0. https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f ; https://pureportal.strath.ac.uk/en/datasets/dataset-for-pose-accuracy-and-repeatability-study-of-a-kuka-kr5-r/ .

연계 논문: M. Morozov, J. Riise, R. Summan, S. G. Pierce, C. Mineo, C. N. MacLeod, R. H. Brown (2016), Assessing the accuracy of industrial robots through metrology for the enhancement of automated non-destructive testing, 학회 proceedings(기관 링크에서 확인, 세부 venue 이름 not found). 데이터는 논문 Section II(a–b)에 대응.

파일은 저장소의 Access Dataset에서 개별 취득. 원시 Kuka_RAW.csv 498 KB, Leica_RAW.csv 1.73 MB, Vicon_RAW.csv 489 KB. 가공 Kuka_cut.csv 3.09 KB, Leica_cut.csv 3.35 KB, Vicon_cut.csv 3 KB; 좌표 변환 Leica_to_kuka.csv 및 Vicon_to_kuka.csv 각 3.08 KB, kuka_path.txt 657 bytes, README.txt 2.56 KB. 출처 동일 기관 데이터 레코드. 이 자료는 엔코더·레이저·사진측량의 위치 비교와 좌표 변환 파이프라인 검증에 유용하다. 실제 정지 구간의 가속도 이력, payload 및 교정 U, 갠트리 스팬, 데이터셋의 총 표본 수: not found. 파일 실제 내용 미파싱이므로 정지시간 검증 결과를 주장하지 않는다. 알려진 자료 오류: not found; 가공된 cut 데이터를 원시 시간열 대신 쓰면 정보가 소실될 위험은 본 보고서의 판단이다.

### 3.3 D07 — 하중 변동의 정적 위치 오차 데이터 (C)

Maxime Selingue, Adel Olabi, Stéphane Thiery, Richard Bearee (2023), Hybrid calibration of industrial robot considering payload variation - Datasets, Recherche Data Gouv V2.3. https://doi.org/10.57745/DWUC0H ; https://entrepot.recherche.data.gouv.fr/dataset.xhtml?persistentId=doi%3A10.57745%2FDWUC0H .

원본 ZIP 2.0 MB, 데이터 설명상 KUKA KR300의 두 subworkspace, 각 세 가지 하중, 각 하중 1,100 측정값(설계상 합계 6,600 측정값, 직접 곱셈). 부품점 위치 [mm], 관절 위치 [rad], 하중 [kg]를 포함한다. 접근은 저장소 Original Format ZIP. 라이선스·하중별 실제 kg 수치·정확한 파일명·불확도·관련 논문의 venue: not found (색인 메타데이터 확인, 직접 열기 실패). 검증 가능 후보: 하중/작업위치별 정적 편향 b(p,m)의 교차 검증. 검증 불가: 동적 감쇠나 이동 후 안정화 시간(시간 이력 not found). 정적 위치 보정이 동적 진동을 줄인다는 보장은 없다.

### 3.4 D08 — 3축 CNC 열 위치오차 데이터 (C: 장시간 변하는 편향)

Adalto Farias, Vanessa Seriacopi, Marcelo Otávio dos Santos, Ed Claudio Bordinassi (2024), Data in Brief 57, 110942. https://doi.org/10.1016/j.dib.2024.110942 ; 공개 데이터 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11447297/ .

논문의 Data Description이 Mendeley Data의 세 폴더 graphs, raw_data_CSV-positioning_measurements, raw_data_CSV-temperatures_measurements를 설명한다. 위치 측정 CSV 26개(X 8, Y 11, Z 7), 온도 CSV 6개. Table 1에 raw_data_Z_axis_Not_warmed_acquisition_1.csv의 열 예시가 있으며, nominal position [mm]에 대해 5회 순/역방향 position [mm] 및 error [µm]가 기록된다. Table 2는 Z_not_warmed_temperatures.csv의 온도 기록 예시다. 원본 저장소 직접 DOI 및 파일 크기, 데이터 이용권(논문 OA와 별개): not found. 취득 경로는 논문 Data Availability와 인용 [9]의 데이터 저장소 링크. 동적 파형으로 오인하면 안 된다. 위치별 순역방향/냉간-온간 편향, 반복성 분해에 활용 가능하며, 고속 정지 후 시간열, 동기축 움직임, 하중계수 검증에는 부적합하다. 실측 불확도와 특정 오류의 목록: not found.

### 3.5 D09 — 고속 CNC 힘·속도·전력 자료 (C)

Muaaz Abdul Hadi (2021), HF-dataset from Edge Device, Mendeley Data V1, CC BY 4.0. https://doi.org/10.17632/w35nf2fw5m.1 ; https://data.mendeley.com/datasets/w35nf2fw5m/1 .

Spinner U5-630 5축 CNC, 2 ms(500 Hz), 23개 JSON(부품 1의 12개, 부품 2의 11개). 저자는 위치/속도 명령 및 실제값, 토크, 전류, 전력 등을 포함한 고속 채널을 설명한다. 다운로드는 Download All. 개별 파일의 총 크기, 실제 표본 수, 축마다 동일 타임스탬프의 보장, 가공 중/정지 후 조건별 계측 불확도, 실제 적재 질량과 장비 구조계수: not found. 자료의 연구 목적은 가공 에너지이고 공구/공작물 접촉이 추가되는 문제다. 전력 적분 및 축 로거의 데이터 모델을 시험하기에 적절하나 고정 파지 갠트리 에너지나 settling 보정계수로 전용하지 않는다. 구체적 알려진 데이터 결함은 not found.

### 3.6 D10 — 로프 하중 oscillation의 별도 물리 벤치마크 (C, 모델 선택의 음성 대조군)

Ahmad Alhassan, Syed Muhammad Umair Arif, Kulash Talapiden, Muhammad Auwal Shehu, Auwal Haruna, Ton Do (2025), Mendeley Data V2, CC BY 4.0, https://doi.org/10.17632/x69hyyv3zw.2 ; https://data.mendeley.com/datasets/x69hyyv3zw/2 . 연계 논문 Comprehensive tower crane dynamics: An experimental dataset of trajectories and payload oscillations for system identification and machine learning-based control, Data in Brief 61, 111822 (2025), https://doi.org/10.1016/j.dib.2025.111822 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12269429/ .

33가지 운영 시나리오, 99 s씩, 0.01 s 간격, XLSX 파일. 대략 시나리오당 9,900 표본간격, 전체 약 326,700 표본간격(양 끝점 포함 여부에 따라 실제 행 수는 다름). 로프 0.1–0.8 m, 실험 트롤리 최대 이동 0.5 m. 원시 열은 운동 종류에 따라 달라지며 논문 Table 1과 Fig.1에서 설명. 파일 목록 및 크기, 엔코더 동적 교정 U, 정확한 각 질량별 정지 시간 및 감쇠값: not found. Download All로 취득한다.

작은 각도에서 수평 가진하는 고정 길이 단진자의 직접 유도식:
$$
\ddot\theta+2\zeta_p\omega_p\dot\theta+\omega_p^2\theta=-\ddot x_b/\ell,\quad
\omega_p=\sqrt{g/\ell},\quad e_{\rm load}\simeq\ell\theta .
$$
$\theta$ [rad], $\ell$ [m], $g$ [m/s²], $x_b$ [m], $\zeta_p$ 무차원. 표준 중력 가정 9.81 m/s²를 사용하면 위 자료 길이 범위에 대해 이상 소각 진자 주파수 $f_p=\omega_p/(2\pi)$는 약 0.56–1.58 Hz (계산값, 실측 계수 범위 아님). 큰 각도, 회전 및 호이스트 길이 변화에서는 이 방정식이 충분하지 않다. 실제 다축 크레인 시나리오 자료를 통해 고정 파지 갠트리 모델을 잘못 적용하는 것을 탐지할 수 있다. 로프 진동의 각도 데이터는 강체 파지된 공작물의 절대 위치오차와 다르다. 감쇠 계수 전용 금지.

### 3.7 기존 조사 자료에 대한 재사용 메타데이터 보완

RoboLoc-G의 후속 버전 https://zenodo.org/records/15989282 에서 전체 2.1 GB, GANTRY_LINUX_CNC.zip 3.8 kB, GANTRY_MEASUREMENTS.zip 115.9 kB, GROUND_TRUTH.zip 1.1 MB, OPTITRACK_CALIBRATION.zip 12.0 kB, OPTITRACK_MEASUREMENTS_CSV.zip 76.1 MB를 확인했다. 메타데이터상 Prime 카메라 120 fps, OptiTrack 시각 +0.016 s 보정, 표적의 정적 상대 위치를 1,347개의 유효 표본으로 계산한다. 정적 상대 위치 분산 설명과 부품 동적 불확도를 구분한다. 처리 ground truth는 갠트리 계측에 기반하므로 독립 외부 비교는 OptiTrack CSV로 해야 한다. 해당 버전 데이터 이용권: 이번 검색 결과에서 not found(다운로드 전에 Rights 확인). 기존 조사에서 제안한 random2 holdout을 반복할 필요는 없으며, NIST의 dwell이 더 직접적인 공장 이벤트 후보이다.

기존 보고서의 실측 loaded position trace는 Park, Park & Park (2013), International Journal of Advanced Robotic Systems, Fig.14(a)(b), Table 2이다. https://journals.sagepub.com/doi/10.5772/56752 . 이는 공개 그림으로서 C 등급이다. 원본 수치열·가속도 전체·시험별 교정 U·데이터 이용권 not found. 기존 보고서의 Han HIL Fig.5 https://jkspe.or.kr/journal/view.php?number=7297 및 Li 등 2014 Fig.5/8 https://doi.org/10.1109/AIM.2014.6878098 역시 공개 원시 데이터가 확인되지 않았으며 서로 다른 관측량이다. 본 조사에서 이 그림들을 디지타이즈하거나 수치를 재검증하지 않았다.

## 4. 공개 벤치마크 및 오픈소스의 재사용 범위 (질문 b)

### 4.1 공식 비선형 시스템 식별 벤치마크

Schoukens, Champneys, Beintema, Rogers (2026), Benchmarking for nonlinear system identification: Submission platform and baseline results, Data-Centric Engineering. https://www.cambridge.org/core/journals/data-centric-engineering/article/benchmarking-for-nonlinear-system-identification-submission-platform-and-baseline-results/BD06B2C87096B4A700EE173A298A0FEC ; 플랫폼 https://www.nonlinearbenchmark.org/ .

| 벤치마크 | 취득·규모·라이선스 | 모델에 쓰는 이유와 알려진 제한 |
|---|---|---|
| EMPS | 위 D03의 ZIP과 MAT; 데이터권 not found | 마찰·반전·실측 힘. 폐루프 관측을 새로운 제어기 검증으로 오인 금지 |
| Coupled Electric Drives (CED) | https://www.nonlinearbenchmark.org/benchmarks/coupled-electric-drives (정확한 URL 경로 미확인 시 플랫폼에서 CED 선택); 공식 로더에 낮은/높은 입력 진폭별 2개 train/test, 초기 10 표본 허용. 원시 크기와 데이터권 not found | 두 모터·유연 벨트의 결합, 출력 속도의 절대값만 관측되는 제한. 부호·절대 위치나 settle 판정 불가 |
| Silverbox | https://www.nonlinearbenchmark.org/benchmarks/silverbox ; MAT/CSV 및 추가 multisine. 데이터권·바이트 크기 not found | 2차 선형계+3차 복원력의 전자 회로 등가물. 큰 진폭에 따른 비선형 추정과 외삽 비교. 실제 기계의 질량/강성 수치로 전환 불가 |
| Industrial Robot | https://www.nonlinearbenchmark.org/benchmarks/industrial-robot ; Weigand, Götz, Ulmen, Ruskowski (2022), 6th Workshop on Nonlinear System Identification Benchmarks. http://nbn-resolving.de/urn:nbn:de:hbz:386-kluedo-67317 ; 데이터권·전체 바이트 not found | 관절 백래시/자세 의존 관성/온도 의존 마찰의 비교. KUKA 6관절 모터/엔코더이지 갠트리 TCP가 아님; 공식 페이지에서 자동 leaderboard 미지원으로 명시 |

CED 및 Silverbox의 추가 출처: 공식 로더 https://github.com/MaartenSchoukens/nonlinear_benchmarks ; Silverbox 원저 T. Wigren, J. Schoukens (2013), European Control Conference, 2933–2938, https://doi.org/10.23919/ECC.2013.6669201 . Industrial Robot 원문 보고서의 공개 PDF https://www.dfki.de/fileadmin/user_upload/import/15661_Robot_Identification_Benchmark_Description.pdf (검색 색인에 노출된 내용): 36가지 60.6 s 궤적을 각각 2회 실행, 약 73 min, 학습 67 min 및 시험 6 min. 보조 원시 자료의 250 Hz와 준비된 10 Hz 데이터를 분리한다는 설명: https://fdm-fallback.uni-kl.de/TUK/FB/MV/WSKL/0001/Robot_Identification_Benchmark_Description.pdf . 위 PDF들은 검색 색인 내용만 확인했으며 전문/페이지 이미지 재현은 하지 않았다.

공식 submission platform은 결과를 제출할 수 있는 비교 benchmark이며 기계의 하드웨어 제어를 경쟁시키는 현장 대회가 아니다. 학습/시험 분할을 따르고 공개 결과를 이용해 시험 데이터를 반복 튜닝하는 것을 금지한다. 데이터 기반 식별 경쟁에서 우수한 평균 RMSE라도 실제 생산에 필요한 안정화 대역·시간과 별도 평가해야 한다. 위 Data-Centric Engineering 논문은 고정 데이터셋으로 downstream controller design 등의 실제 성능을 평가할 수 없는 한계를 설명한다. 직접 해당 산업 갠트리의 적재/settling을 평가하는 공개 대회 및 공식 leaderboard: not found.

### 4.2 공개 코드

| 도구 | 취득 및 권리 | 크기·관련 부분 | 할 수 있는 검증 / 할 수 없는 검증 |
|---|---|---|---|
| nonlinear_benchmarks | pip install nonlinear-benchmarks ; https://github.com/MaartenSchoukens/nonlinear_benchmarks ; BSD-3-Clause https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/LICENSE | benchmarks.py 30.2 KB(열람 시), 전체 배포 크기 not found. EMPS(), CED(), Silverbox(), error_metrics, submission_examples/ | 원자료 자동 취득·공식 분할·평가지표 비교. 데이터 이용권이나 실제 장비 정확도를 보증하지 않음 |
| Klipper | https://github.com/Klipper3d/klipper ; GPL-3.0 https://github.com/Klipper3d/klipper/blob/master/COPYING | 전체 크기 not found. docs/Measuring_Resonances.md, scripts/calibrate_shaper.py, scripts/graph_accelerometer.py | 갠트리형 기구의 가속도 로그, PSD 및 입력성형 검토. 3D 프린터 펌웨어로 공장 갠트리 제어/정밀 위치 검증 대용 금지 |
| Ruckig (기존 조사에서 채택 후보) | https://github.com/pantor/ruckig ; 논문 https://www.roboticsproceedings.org/rss17/p015.html | 버전별 라이선스/전체 크기 이번 조사에서 not found; 원문/라이선스 확인 뒤 채택 | 저크 제한 시간 동기화 및 운동학 단위시험만; 실제 구조 응답 검증 불가 |
| Modelica/FMI (기존 조사 참조) | https://github.com/modelica/ModelicaStandardLibrary ; https://fmi-standard.org/docs/3.0/ | 특정 릴리스 권리/크기 not found, 저장·복원 capability 확인 | 연속-이산 변환, 네트워크 모델 비교, snapshot replay; 외부 계측 대체 불가 |

Klipper 원 저자 측 문서: https://github.com/Klipper3d/klipper/blob/master/docs/Measuring_Resonances.md ; 명령 규약 https://github.com/Klipper3d/klipper/blob/master/docs/G-Codes.md . TEST_RESONANCES AXIS=X OUTPUT=raw_data로 /tmp/raw_data_*.csv, SHAPER_CALIBRATE로 /tmp/calibration_data_*.csv를 만들 수 있으며, raw CSV를 scripts/graph_accelerometer.py와 scripts/calibrate_shaper.py에 전달한다. 이 방법은 장비에 해당 펌웨어와 센서가 설정되었을 때만 적용한다. 기존 설비에 직접 임의 명령을 보내라는 지시가 아니다. 일반적인 계수 식별 도구의 독립 참고로만 사용한다.

문서의 예시 출력에서 X 방향의 shaper 후보 주파수 34.4–61.8 Hz, 추천 mzv 34.6 Hz 및 suggested max_accel 3,500 mm/s² 등이 제시된다. 이는 하나의 콘솔 예시이며 각각 실제 구조의 고유진동수/허용 가속도로 일반화할 수 없다. 문서는 smoothing과 corner velocity 설정이 권고 가속도에 영향을 주며 자동으로 가속도 상한을 설정하지 않는다고 명시한다. 센서 설치, 실제 적재 변화, PSD 피크의 mode shape, 외부 절대 변위, 계측 불확도가 함께 확보된 공개 실험 원자료: not found. GPL 코드는 별도 도구로 시험하고 프로젝트 코드에 통합·배포할 때 권리 조건을 검토한다.

## 5. 검증 대상 방정식과 계수의 식별가능성 (질문 b,c)

기존 일반 조사와 중복되는 유도는 최소화하고, 어떤 데이터를 어떤 항에 대응시킬지만 정리한다.

### 5.1 동기 궤적 및 실제 기초 가진

독립 축의 정지-정지, 속도/가속도 제한, 저크 제한이 없는 이상 조건에서 축 거리 $D_i=|q_i^*-q_{i0}|$ [m], $A_i$ [m/s²], $V_i$ [m/s]에 대해 운동학적 시간:
$$
T_i=\begin{cases}2\sqrt{D_i/A_i}&D_i\le V_i^2/A_i\\ D_i/V_i+V_i/A_i&D_i>V_i^2/A_i.\end{cases}
$$
$D_i=0$이면 0. 동시 이동 가능 시 하한 $T_{\rm kin}=\max_i T_i$; 개별 축을 시간 확장해 동기 도착시킬 수 있다. 직선 경로는 별도 공통 매개변수 $q_r=q_0+(q^*-q_0)s(t)$, $s\in[0,1]$를 사용한다. 저크 제한을 포함하는 구현은 Berscheid & Kröger (2021), Robotics: Science and Systems XVII, https://www.roboticsproceedings.org/rss17/p015.html . 위 시간식은 운동학 직접 유도이며 실제 controller latency나 구조진동을 포함하지 않는다. D01은 순차 이동, D02는 다축 과도 추종이므로 서로 보완적이다.

### 5.2 유연 모드와 감쇠

고정 하중/작업 위치, 소변형, 선형 탄성, 안정된 구동계를 가정한 최소 모델은
$$
\ddot x_j+2\zeta_j\omega_j\dot x_j+\omega_j^2 x_j=-\sum_i\Gamma_{ji}a_{b,i}(t),\qquad
p(t)=q_b(t)+b+\sum_jH_jx_j(t).
$$
$x_j$는 정규화 상대변위 [m], $q_b,p,b$ [m], $a_{b,i}$ [m/s²], $\zeta_j,\Gamma_{ji},H_j$ 무차원(병진 좌표 정의 시), $\omega_j=2\pi f_j$ [rad/s], $f_j$ [Hz]. 질량 스프링 댐퍼 등가로 $k_j=m_{{\rm eff},j}\omega_j^2$ [N/m], $c_j=2\zeta_jm_{{\rm eff},j}\omega_j$ [N·s/m]. 구조 연구 참조 https://doi.org/10.1109/TCST.2020.2974140 ; 기존 포크 실험 https://journals.sagepub.com/doi/10.5772/56752 . 차동 양단의 유연모드를 별도 보존하는 설계 근거는 https://doi.org/10.1016/j.conengprac.2012.10.010 .

독립 계수 추정 제안:

- 자유감쇠에서 편향을 뺀 같은 부호의 진폭 피크 $A_k,A_{k+n}$ [m], 피크 사이 시간 $\Delta t$ [s]을 구한다. $n$ 주기인 경우 $\delta=(1/n)\ln(|A_k|/|A_{k+n}|)$, $\zeta=\delta/\sqrt{4\pi^2+\delta^2}$, $f_d=n/\Delta t$, $f_n=f_d/\sqrt{1-\zeta^2}$. 단일 저감쇠 선형모드가 지배하고 피크가 잡음보다 충분히 큰 경우의 해석해 직접 유도이다.
- FRF 후보 $G_{pa}(j\omega)=S_{pa}/S_{aa}$: $p$ 대신 기초 상대 변위/적절히 정의된 모드 출력 사용, $S_{pa}$는 출력-입력 cross spectral density, $S_{aa}$는 가속도 PSD. 병진 변위 [m]/가속도 [m/s²] 전달함수 단위 [s²]. 선형·독립 입력 잡음 등 가정과 센서 위상 보정을 명시한다. 정지 후 피크뿐 아니라 sweep으로 별도 모드 식별 후 잔류진동 검증을 한다. FRF 실측/모드 식별 참조 https://doi.org/10.1109/TCST.2020.2974140 ; D02 https://doi.org/10.18419/DARUS-6114 .
- 정적 변위 $\Delta p$ [m]와 독립 힘 $\Delta F$ [N]로 $k_{\rm static}=\Delta F/\Delta p$를 추정한다. 단일 모드 유효강성인지, 여러 모드가 합쳐진 정적 강성인지 구별한다. 같은 응답 하나에서 $m_{\rm eff}$, $k$, $c$를 모두 독립 식별했다고 주장하지 않는다. 정규화된 가속도-변위 식에서는 $k/m$과 $c/m$ 조합만 나타나므로 절대값 식별에는 별도 힘·질량 정보가 필요하다(식에서 직접 도출).
- 고정 편향 b는 별도 정적 교정으로 식별한다. D07/D08은 b를 위한 비교 자료이고 동적 감쇠용이 아니다. https://doi.org/10.57745/DWUC0H ; https://doi.org/10.1016/j.dib.2024.110942

### 5.3 정지 후 시간과 관찰 오차

단일 underdamped 모드($0<\zeta<1$)에서 이동 완료 후 $\tau=t-t_m$, $x(0)=x_0$, $\dot x(0)=v_0$, $\omega_d=\omega_n\sqrt{1-\zeta^2}$:
$$
x(\tau)=e^{-\zeta\omega_n\tau}\left[x_0\cos(\omega_d\tau)+
\frac{v_0+\zeta\omega_n x_0}{\omega_d}\sin(\omega_d\tau)\right].
$$
$$
R_0=\sqrt{x_0^2+\left[(v_0+\zeta\omega_n x_0)/\omega_d\right]^2},\quad
T_{\rm env}=\max\left(0,\frac{\ln(R_0/(\epsilon-|b_{\rm eff}|))}{\zeta\omega_n}\right).
$$
마지막 식은 $R_0>0$, $\epsilon>|b_{\rm eff}|$, 감쇠가 양수이고 추가 가진이 없을 때 보수적 포락선 시간 [s]이다. $R_0=0$이고 편향이 허용대역 안이면 0, $\epsilon\le|b_{\rm eff}|$이면 일반적 유한 포락선 보증 없음. $b_{\rm eff}$는 마지막 목표에 대한 축 잔차 포함 정적 편향 [m]; $\epsilon$ [m]. 이 유도식의 기반은 기존 보고서의 2차 모델 및 위 모달 참조이며 실제 데이터에서 별도 확인해야 한다. 한 번 대역에 진입했다는 것과 포락선 전체가 대역에 들어갔다는 것을 분리한다.

실제 이벤트 판정 (본 보고서 제안):
$$
t_r=\inf\{t\ge t_m+H: |e_i(u)|+U_i(u)\le\epsilon_i\ \forall i,\ \forall u\in[t-H,t]\},
\quad T_{\rm post}=t_r-t_m,\quad T_{\rm ready}=t_r-t_0 .
$$
$e_i=p_i-p_i^*$ [m], $U_i$ [m]는 측정에 의한 판정에서 사용하는 확대불확도, $H$ [s]는 사전 고정된 체류 창. 예측에서는 모델 자체의 불확도와 센서 불확도를 구분한다. 유한 H는 영구적인 안정 보장이 아니며 관찰 종료까지 재이탈 여부를 별도 보고한다. 불확도 근거 JCGM 100:2008(E) https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; ISO 9283 https://www.iso.org/standard/22244.html ; 실제 원형 대역 체류 예시 D01 https://doi.org/10.18434/M32100 .

### 5.4 어떤 계수를 공개 자료에서 실제로 얻었는가

| 계수/조건 | 확인된 문헌 수치와 조건 | 전용 가능성 |
|---|---|---|
| 실제 하중 | RMPD 공구 포함 12–22 kg, ABB IRB4400. https://doi.org/10.1007/s00170-026-18597-2 | 하중 구간별 분할 예시; 갠트리 m_eff 아님 |
| 가속도/저크 제한 | NIST 장비 속도 133.33 mm/s, 가속도/저크 not found. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927168 | 속도만 재생에 사용, 가속도는 로그 없으면 unknown |
| 실제 스팬 L, CG | 해당 적재 갠트리의 독립 실측 범위 not found | 작업거리/작업영역으로 대체 금지 |
| 서보 제어 이득 | D02 $K_{pv}=0.035$ Nm/(rad/s), $T_n=2.6$ ms, $K_{pp}=35$ 1/s. https://doi.org/10.18419/DARUS-6114 | 해당 인버터 설정만 |
| 고유진동수 f_n, 감쇠 ζ | 신규 데이터의 강체 파지형 갠트리별 독립 실측 계수 범위 not found. 기존 비교 자료 Park의 무하중 11.4 Hz/15.2 kg 적재 5 Hz는 포크형 특정 장비. https://journals.sagepub.com/doi/10.5772/56752 | 범용 prior로 사용 금지 |
| 구조 전달/관측 참여율 | Voorhoeve 등의 공간 의존 모달 모델, 특정 양적 참여계수의 재사용 가능 원시표 not found. https://doi.org/10.1109/TCST.2020.2974140 | 위치별 계수표의 구조만 |
| 마찰/백래시 | EMPS 및 industrial robot 데이터에서 현상 설명, 본 조사에서 수치 계수 및 신뢰구간 not found. https://www.nonlinearbenchmark.org/benchmarks/emps ; https://www.nonlinearbenchmark.org/benchmarks/industrial-robot | 데이터 확보 후 독립 식별 |
| 위치 공차/계측 | NIST 반경 0.25 mm, 기계 분해능 약 0.1 mm 및 120 Hz. RMPD 레이저 사양 ±(15 µm+6 µm/m), 1 kHz. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927168 ; https://doi.org/10.1007/s00170-026-18597-2 | 두 자료의 판정 및 센서 조건; 실제 부품 사양이 아님 |

스팬/하중/가속도/진폭의 보편적인 수치형 실패 경계 및 산업 계수 분포: not found. 따라서 안전한 작동영역을 경험적 범위로만 등록한다. 단일 모드에서 여러 모드로 확장할 조건은 사전 정한 FRF/보류응답 오차와 관측 불확도를 사용하며, 알려지지 않은 주파수/감쇠값을 채워 정확한 초 단위 settling을 출력하지 않는다.

## 6. 실제 보류 검증 설계 (질문 e) — 수치 판정은 미실행

### 6.1 H-data-01: NIST 이벤트 검증 (부분 공개 벤치마크)

자료: D01 ZIP, README, meta_data.csv 및 SHA256. 원본 저장소 https://doi.org/10.18434/M32100 ; 원 논문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927168 .

| 계약 항목 | 결과를 보기 전에 고정하는 규칙 (본 보고서 제안) |
|---|---|
| 학습/보류 | 명목 free-space, 최단 거리 20 m, 0 dB shadowing 조건의 메타데이터 run 순서 앞 4회를 식별/정렬에, 5번째 전체를 보류. 실제 조건명이 다르거나 부족하면 결과 열람 전 수정·기록. 통신 교란 조건은 별도 stress set |
| 입력 이력 | P1→P2→P3→P4→P1, 변위 203.2/254/203.2/254 mm, 체류 2/1/0.5/0.1 s, 명목 축 속도 133.33 mm/s, 30 cycle/run; 원본 명령 및 시각이 있으면 사용. 없으면 입력 모델의 실제 가속도/통신 실행지연 not found로 표시 |
| 관측 | 외부 vision (x(t),y(t)) [mm], 목표별 반경 r_i(t) [mm], 연속 dwell [s], run 완료 여부 |
| 가설 | 저차 이벤트 모델이 명목 통신 조건에서 dwell과 관측 위치 구간을 재현한다. 구조진동 물리의 검증이 아님 |
| 판정 대역 | 원 논문의 R=0.25 mm 원형 band를 재현; H=0.05 s는 본 보고서가 제안하는 추가 체류 창(0.1 s 목표에도 적용 가능하나 원 논문의 H가 아님) |
| 오차 예산 | 예시 $\delta_d=0.05$ s (120 Hz 기준 약 6표본, 원 논문 허용값이 아님). 실제 공장 takt/계측 시간 불확도에 따라 결과 열람 전 동결. 위치 예산 $\delta_p$는 해당 작업의 요구와 동적 교정값 확보 후 사전 등록 |
| 실패 조건 | 미완주, 시간축 불명, 목표점 변환 불명, U 미확정, H 동안 재이탈은 독립 상태로 저장. 전기적 전송 지연을 구조감쇠로 보정 금지 |
| 현재 상태 | planned / not found. ZIP 내역 미확인, 결과 미열람·미실행, 동적 U 미확보로 정량 A등급 합격 불가 |

입력 역사에서 원 자료의 좌표 원점/방향은 README로 고정해야 한다. 위 직사각형 거리로 임의 절대 좌표를 만들어 실측에 사후 정렬하지 않는다. 가속도 프로파일이 없으면 실제 가속도를 이용하는 물리 검증이 아니라 명목 이동+dwell 추정임을 명시한다. NIST 논문 요약 통계를 이미 읽었기 때문에 해당 공개 조건은 완전한 블라인드가 아니며 원시 다섯 번째 run은 이번에 열람하지 않았다.

### 6.2 H-data-02: EMPS의 공식 holdout (구동 방정식의 독립 검증)

자료 https://www.nonlinearbenchmark.org/benchmarks/emps ; 공식 로더 https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/nonlinear_benchmarks/benchmarks.py .

입력 history는 DATA_EMPS_PULSES.mat의 vir 전체와 t; 출력은 qm. 계수는 DATA_EMPS.mat으로만 식별하고, 공식 규칙에 따라 시험 첫 20 표본을 상태 초기화로만 사용한다. 기준 참조 qg의 단위와 측정 qm의 단위는 원 파일 설명을 기준으로 확인한다. 두 번째 모델은 측정 힘이 아니라 qg를 입력으로 사용하는 폐루프 모델이지만 이때는 힘 입력 모델과 별도 점수로 관리한다.

$$
{\rm RMSE}=\sqrt{\frac{1}{N-20}\sum_{k=20}^{N-1}(\hat q_k-q_k)^2}.
$$
여기서 0-based index, N>20, 위치 단위는 원자료 단위. SI 교정이 확보되면 mm로 환산한다. 단위/scale 확인 전 수치 물리 허용오차: not found. 비교하려는 모델의 적용 공차를 결정하기 위해 학습 데이터의 독립 반복/센서 교정에서 오차 예산을 정하고 시험을 열기 전에 고정한다. 공식 submission 점수는 비교 목적으로 사용하되, 앞서 지적한 위치 단위 문서와 코드 불일치를 해결한다. 공개된 시험 자료를 최적화에 사용하지 않는다. 현재 독립 RMSE·계수값·시험 합격 여부: not found (미실행).

### 6.3 H-data-03: DaRUS의 다축 과도응답 (구조-제어 결합)

자료 https://doi.org/10.18419/DARUS-6114 . 01_sysid_freq만 사용한 동특성 식별 모델을 먼저 고정하고, 02_single_axis_tracking/03_single_axis_prbs는 모델 구조 선택에 허용한다. 06_multi_axis_tracking 폴더 전체는 사전 보류하며 04_robustness_test는 별도 stress 평가용으로 봉인한다. 시험 history는 06의 원시 참조축 위치/실제 구동입력과 타임스탬프(정확한 내부 열 not found), 예측 observable은 각 축 실제 위치 및 명령 대비 오차[mm], 정지 유지가 존재하면 그 때의 $T_{\rm post}$[s]. 외부 공구점 센서가 존재하지 않으면 TCP 오차라 부르지 않는다. 실제 파일의 계측 위치, 입력단위, 부하, 공차, 샘플링, 권리 조건을 먼저 확인한다. 예시 오차 예산: 시험 공개 전 용도 기반 축 오차 최대값 δ_axis 및 시간 δ_T를 등록하고, 원 장비 사양이 없으면 정량 합불을 not found로 남긴다. 숫자 임의 생성 금지. 검증 결과: not found/미실행.

### 6.4 H-local-01: 실제 고정 파지 갠트리의 독립 loaded settling 시험

공개 자료의 공백을 메우기 위해 프로젝트가 직접 생성해야 하는 시험 계약이다. 모든 다음 수치는 구체적인 사전 시험 예시(문헌/장비 정격 아님)이며 실제 안전 사양이 확인된 장비에서만 대체·채택한다.

| 조건 | 제안 |
|---|---|
| 장비와 하중 | 정격에 맞는 갠트리, 예시 순하중 5 kg, 레일 중심 스팬 1.0 m, 가로보 위치 0.50 m, 공구 질량·CG·관성 및 Z 돌출 별도 실측. 기존 보정 질량과 다른 조건 또는 새로운 궤적 전체를 보류 |
| 입력 history | t=0 이전 정지 기록 1 s. 0≤t≤1.2 s 동안 두 축 공통 궤적 $q_r=q_0+(0.24,0.12,0)s(t)$ [m], $s=10r^3-15r^4+6r^5,\ r=t/1.2$. 이후 10 s 목표 유지. 실제 기초 q_b, a_b를 외부 센서·엔코더로 동시 취득 |
| 설정 | 위 궤적의 속도/가속도/저크 이력을 정확히 미분해 제약과 비교. 실측 구동력, feedforward, 실제 스팬, 구동계 설정 및 시각 기록 |
| 출력 | 부품 기준점의 eX,eY,eZ [mm], 양단 동기오차 [mm], 필요시 yaw [mrad], 각 축 peak-to-peak [mm], Tpost 및 Tready [s], timeout 및 재이탈 |
| 독립성 | 다른 별도 저진폭 FRF·정적 힘변위·링다운 시험에서 계수 식별. H-local-01 응답을 이용하여 주파수·감쇠·오프셋·시간 정렬·모드 수를 고치지 않음 |
| 계측 | 예시 1 kHz 동시 기록으로 시작하되 실제 지배모드와 필터를 확인해 사전 조정; 동적 교정, 좌표/스케일/타임스탬프 교정. 동일 조건 10회 반복 및 방향별 별도 실행 |
| 공차 예시 | εX=εY=0.10 mm, H=0.20 s, 관찰 10 s. Z 및 각도는 실제 공정 허용값. 모델 오차 예산 δp=0.025 mm, δT=0.05 s를 예시로 사전 고정. 실제 승인값은 공정 도면 및 takt 예산에서 배정 |
| 판정 | 좌표별 max absolute error+U ≤ δp, 안정화 시간 오차+U ≤ δT, 예측 조기 방출 0회(관찰 반복 분모 보고). 계측 U가 크면 미확정. 예측 및 관측 중 하나라도 timeout이면 검열/불일치 별도 표기 |

궤적 참조 https://www.roboticsproceedings.org/rss17/p015.html ; 독립 FRF 및 위치 변화 https://doi.org/10.1109/TCST.2020.2974140 ; 계측 불확도 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; 정착 측정 표준 https://www.iso.org/standard/22244.html . 사전 수치 제안은 프로젝트 사양이 아니며 사용자 승인 및 실측 조건을 전제로 한다. 실제 H-local-01 결과: not found.

### 6.5 평가 지표와 uncertainty

각 보류 run의 같은 물리시각 $t_k$에서 $r_{ik}=\hat p_i(t_k)-p_{{\rm obs},i}(t_k)$ [mm]라 정의한다. 사후 최적 시간 shift/DTW 및 peak matching은 허용하지 않는다. 기기 타임스탬프 보정은 사전 교정값만 적용한다.

$$
{\rm RMSE}_i=\sqrt{\frac{1}{N_i}\sum_{k=1}^{N_i}r_{ik}^2},\qquad {\rm MAE}_i=\frac{1}{N_i}\sum_{k=1}^{N_i}|r_{ik}|,\qquad E_{\max,i}=\max_k|r_{ik}|.
$$
$N_i$는 비교 가능한 해당 축 표본 수, 세 지표 모두 [mm]. 비교 가능하지 않은 표본 및 사유를 별도로 보고한다.
$$
\Delta T_j=T_{{\rm post,pred},j}-T_{{\rm post,obs},j}\ [s],\qquad
{\rm MAE}_T=\frac{1}{R_c}\sum_{j\in\mathcal C}|\Delta T_j|.
$$
$\mathcal C$는 양쪽에서 시간이 확인된 반복 집합, $R_c$는 그 크기(전체 시도수와 함께 보고). 0이면 not found. 부품 위치 peak-to-peak의 분모는 없으며 공통 창의 max−min [mm]이다. 모든 지표 정의는 본 보고서에서 명시한 계약이며, 구현 참고는 https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/README.md ; validation comparison 방법론 https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

$$
u_c^2=g^\top\Sigma g,\quad U=k_{\rm cov}u_c .
$$
$\Sigma$는 입력의 공분산행렬, $g$는 출력에 대한 민감도 벡터, $U$는 비교 관측량의 단위와 같음. 독립인 경우 측정/입력/수치 및 동기 불확도 제곱합으로 축약할 수 있다. 시간 오차가 위치에 미치는 1차 영향은 $|v|u_t$ [m]; 0.016 s 시간차와 0.5 m/s의 가상 속도를 예로 들면 8 mm(계산값, RoboLoc-G 실측오차가 아님). 자료의 시각 보정 예 https://zenodo.org/records/15989282 ; 방법론 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 센서 분해능, 정적 정확도 사양, 반복성, 전체 동적 U는 서로 다른 항이다.

공정의 허용오차 ε와 모델의 허용오차 δ를 분리한다. δ는 사용자 공정의 허용오차에서 다른 공정 및 계측에 할당한 예산을 반영해서 사전 선택한다. 본 보고서의 보수적 판정은 $|E|+U\le\delta$ 합격, $|E|-U>\delta$ 확실한 실패, 나머지 미확정이며 단순 point estimate 합격은 허용하지 않는다. 신뢰수준 또는 포함계수 선택은 실제 불확도 산정 계약에 따르며, 여기서는 자동으로 95%라고 선언하지 않는다.

## 7. 엔진 반영 절차와 검증 패키지

### 7.1 재현 실행의 최소 증거 원장 (제안)

| 레코드 | 필수 필드 |
|---|---|
| DatasetManifest | evidence_id, DOI, version, download URLs, acquisition date, SHA256, file list, license_data, license_code, device, scope, access status |
| RunManifest | run_id, trajectory_id, payload kg, span m, CG m, controller, firmware, reference frame, t0/tm/tend, time calibration, sample units, uncertainty source |
| Calibration | independent trial IDs, f_n, ζ, mode participation and units, static bias, parameter covariance, operating envelope, solver/version |
| SplitManifest | group keys, train/calibration/test IDs, input hash, frozen model and tolerance hashes, censoring policy, permitted initialization samples |
| ValidationResult | residual trace, position/time metrics and denominators, uncertainty, missing data, timeout, early-release count, PASS/FAIL/INDETERMINATE, scope |

다운로드한 원본은 변경하지 않는다. 파싱 결과와 좌표 변환, 단위 변환, 필터·재표본화의 스크립트 해시를 기록한다. 메타데이터에 예상 파일 크기와 저자 제공 checksum이 있는 경우 먼저 검사한다. 코드와 원시 데이터 권리를 구분한다. NIST의 별도 SHA256 파일과 DaRUS의 실험별 폴더, 공식 benchmark의 split은 각각 이 계약의 재사용 사례이다. https://catalog.data.gov/dataset/measurement-dataset-for-a-wireless-gantry-system ; https://doi.org/10.18419/DARUS-6114 ; https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/README.md .

### 7.2 실행 순서 (채택 제안)

1. 운동학 단위시험 및 입력 프로파일 생성: Ruckig/자체 해석해를 서로 비교. 구조 데이터가 없어도 수치 verification 가능.
2. EMPS 단축 힘-위치 재생: 공식 split을 그대로 쓰고 마찰 모델의 위치 단위 확인.
3. NIST 대역/체류 재현: ZIP checksum 확인, README에 맞추고 미완주와 통신 지연 분리.
4. DaRUS 모달/다축 holdout: 라이선스 및 실제 열 확인 후 별도 FRF 식별과 다축 추종을 비교.
5. RMPD 소형 samples.zip 및 KR5: 외부 TCP/엔코더의 시간·좌표 불확도 처리, 실제 부하 그룹 split을 점검.
6. 자체 장비 loaded 시험: 독립 가진 및 보류 응답을 획득한 경우만 A 등급. 외부 계측 및 시험 계약 전에는 안정화 시간을 확정하지 않는다.

위 단계의 근거: https://www.roboticsproceedings.org/rss17/p015.html ; https://www.nonlinearbenchmark.org/benchmarks/emps ; https://doi.org/10.18434/M32100 ; https://doi.org/10.18419/DARUS-6114 ; https://zenodo.org/records/18549433 ; https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f ; https://www.iso.org/standard/22244.html .

공장 tick과 내부 물리 시간을 분리한다. 상태공간 행렬 A,B에서 구간 내 상수 입력 u라면 $X_{k+1}=e^{Ah}X_k+\int_0^h e^{A\tau}B\,d\tau\,u_k$ (직접 유도)로 갱신하며, 내부 h와 h/2에서 피크·대역교차·Tready 수치수렴을 시험한다. 공장 이벤트를 coarse tick에 배치하더라도 내부 상태(변위/속도/참조위상/명령큐/대역 내 경과시간)는 보존한다. 물리 상태 저장·복원 지원 참조 https://fmi-standard.org/docs/3.0/ . 시험 표본 사이의 실제 재이탈을 모를 경우 'sampled stability'라는 결과만 인정한다.

## 8. 확립 / 관행 / 미확립 및 조사 한계

| 구분 | 이 시각에서의 결론 |
|---|---|
| 확립(해당 자료) | NIST에는 실제 갠트리 위치와 dwell 데이터의 배포 경로가 있고, DaRUS에는 유연 기계의 독립 실험 폴더가 있다. EMPS에는 명시적 train/test MAT가 있다. https://doi.org/10.18434/M32100 ; https://doi.org/10.18419/DARUS-6114 ; https://www.nonlinearbenchmark.org/benchmarks/emps |
| 확립(해당 자료) | RMPD는 적재량을 변화시킨 외부 레이저 TCP 데이터이며, KR5는 서로 다른 계측 수단의 비교 자료이다. https://zenodo.org/records/18549433 ; https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f |
| 공학적 관행/본 보고서 권고 | 원시 보존, 계수와 시험 분리, 그룹 단위 holdout, uncertainty 예산, 대역 유지·검열 기록. https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/README.md ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
| 조건부/미확립 | 단일 모드가 모든 적재·스팬에 충분하거나 다른 구조의 계수를 일반화할 수 있다는 주장: not found. 위치 의존 및 모드 누락 사례 https://doi.org/10.1109/TCST.2020.2974140 |
| 자료 공백 | 강체 파지형 갠트리의 완전한 적재 move 원시 입력/외부 위치/교정 U/독립 계수의 묶음: not found. 범용 계수 범위, 해당 시뮬레이터의 독립 실측 정확도: not found |
| 현재 판정 | 공개 벤치마크 후보 발견, 외부 물리 검증 미수행. 적재 정밀 settling을 verified로 표시할 수 없음 |

검색은 gantry positioning/settling raw data, machine tool servo replication, nonlinear positioning benchmark, loaded TCP laser tracker, structural modal identification, crane payload oscillation, vibration calibration 등의 조합으로 시행했다. NIST 논문 텍스트와 카탈로그, TU Eindhoven 논문 텍스트와 기관 메타데이터, RMPD 논문 본문과 Zenodo, Strathclyde 파일 목록, benchmark 코드·LICENSE 및 Klipper 문서를 확인했다. DaRUS와 일부 저장소 직접 재열람은 cache miss로 실패해 저자 메타데이터에 노출된 정보만 사용했다. NIST/TU Eindhoven PDF 페이지 screenshot 재열람은 cache miss로 실패했다. PMC 일부 페이지는 재열람시 CAPTCHA였으므로 색인된 데이터 논문의 표 설명과 별도 데이터 저장소 메타데이터를 구분했다. 모든 ZIP/MAT/CSV/DB는 이번 조사에서 실제 다운로드하거나 실행하지 않았고 원시 표본으로 계수를 계산하거나 그림을 디지타이즈하지 않았다. 데이터와 코드 라이선스를 확인하지 못한 경우 각각 not found로 표시했다. 이 보고서의 분류, 우선순위, 보류 분할, H 및 허용오차 예시 등은 연구자의 제안으로서 사용자가 확정한 장비 조건이 아니다.

## 9. 이 시각이 우리 경우에 바꾸는 것 — 최종 근거 대응표

| 변경/권고 | 적용 판정 | 출처 URL |
|---|---|---|
| 이동시간·정지 대역 체류·통신 대기 별도 이벤트 | NIST 자료로 부분 검증, 구조감쇠로 통신 지연을 설명하지 않기 | https://doi.org/10.18434/M32100 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927168 |
| 단축 마찰과 구조 모드를 분리해 먼저 검증 | EMPS 공식 split 채택 후보, 힘 입력과 명령 입력 구분 | https://www.nonlinearbenchmark.org/benchmarks/emps ; https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/nonlinear_benchmarks/benchmarks.py |
| 계수 식별용 FRF와 과도응답 시험의 분리 | DaRUS 폴더 단위 보류, 권리 및 열 검증 후 채택 | https://doi.org/10.18419/DARUS-6114 ; https://doi.org/10.1145/3808871.3808873 |
| 부품점과 기초/엔코더 좌표 구분 | RMPD/KR5로 외부 계측 처리 및 부하 그룹 시험 | https://zenodo.org/records/18549433 ; https://doi.org/10.1007/s00170-026-18597-2 ; https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f |
| 위치 의존 모드/정적 편향을 별도 등록 | 단일 mode·상수 b가 실패하면 조건별 식별; 보편적 계수 이전 금지 | https://doi.org/10.1109/TCST.2020.2974140 ; https://doi.org/10.57745/DWUC0H ; https://doi.org/10.1016/j.dib.2024.110942 |
| 가속도 및 전력 기록 계약 신설 | 공개 도구/가공 자료는 데이터 처리 검증으로 제한 | https://github.com/Klipper3d/klipper/blob/master/docs/Measuring_Resonances.md ; https://data.mendeley.com/datasets/w35nf2fw5m/1 |
| 로프 하중을 별도 모델로 분기 | 크레인 자료는 부정 대조군, 강체 파지 모형에 전용 금지 | https://doi.org/10.17632/x69hyyv3zw.2 ; https://doi.org/10.1016/j.dib.2025.111822 |
| 실제 적재 정지 시험 H-local-01을 별도 등록 | 사전 공차 및 uncertainty 확보 후에만 정량 외부 검증. 현재 not found | https://www.iso.org/standard/22244.html ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1109/TCST.2020.2974140 |
| 코드와 데이터 검증·권리를 독립 기록 | BSD 로더/별도 GPL 도구, 원시 데이터 권리 확인 및 체크섬 봉인 | https://github.com/MaartenSchoukens/nonlinear_benchmarks/blob/master/LICENSE ; https://github.com/Klipper3d/klipper/blob/master/COPYING ; https://www.nist.gov/open/license |
