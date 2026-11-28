---
id: M103-webgpt-data
question_id: M103
domain: manufacturing-processes
source: webgpt-data
title: 구동계 탑재의 정렬 오차와 조립 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_POWERTRAIN_FIT 행의 공정 모델·실측 연결 한계
---
# M103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M103 연구 보고서 — 정렬 제한형 파워트레인 결합시간: 재사용 가능한 실측 자료와 검증용 자산

조사일: 2026-11-29. 조사 방법: 일반 채팅에서 GitHub 연결 및 웹 검색. Deep Research 미사용.

## 0. 결론: 세 종류의 증거를 조립해야 한다

**정렬 오차 → 접촉/탄성 변위 → 탐색 및 회전 정렬 → 안착/실패까지의 시간**을 계산하는 준정적 혼성 모델을 채택 후보로 유지한다. 그러나 이번 시각에서는 특정 논문의 삽입시간을 복사하는 대신, (1) 독립 위치·강성 계측, (2) 시간·힘·성공/실패가 연결된 실물 실험, (3) 기하·접촉 계산을 교차 확인할 수 있는 공개 소프트웨어 및 시험체를 별도 증거로 등록한다. 세 가지를 모두 확보했다고 해서 실제 엔진-변속기 또는 모터-감속기 결합이 검증된 것은 아니다.

기존 종합 보고서의 GitHub 파일을 읽고 전체 절 제목과 인용 URL을 대조했다. 기존 자료인 Whitney의 준정적 해석, Van Wyk 등의 NIST 원형 핀 시험, Cheok 등의 위치/합격 데이터, Tang의 삽입 제어, Ford 특허, Copper Rings 데이터의 재설명은 최소화하였다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M103/webgpt.md

### 0.1 이번 조사에서 새로 확보한 증거

| 자원 | 주 검증 대상 | 판단 |
|---|---|---|
| Lahr 등 항공용 collar 데이터 | 회전 정렬·삽입·걸림·시간·힘/토크·실패율 | 가장 작은 구조화 실측 후보; 나사산이므로 스플라인 계수 전이 금지 |
| REASSEMBLE | 접촉 구간별 시간, 힘, 부분 동작, 실패 라벨 | 대규모 실물 보조 검증; 사람 원격조작 정책 및 결측 구간 주의 |
| Cranfield PiH exception | 명령/실제 자세, 위치·각오차, 복구 궤적 | 외부 입력 재생 및 상태 전이 검증; 성공률 모집단은 아님 |
| Theissen / Dzubba | 위치별 유효 컴플라이언스 계수의 독립 식별 | 부품 공차와 분리; 정하중 실험이며 삽입력 자체는 아님 |
| Riise KUKA / RMPD ABB | 명령-실측 자세·경로 오차 | 초기 위치 오차 및 경로 추종 모델; 치구/부품 오차는 별도 |
| NIST ATB 1–2 / WRS | 표준화 시험체·CAD·작업 성공의 정의 | 재현 실험의 공통 기하 및 채점 계약 |
| Factory / IndustReal / Drake | 접촉, 다중 결합, 계산 및 정책 교차검사 | 합성/계산 검증; 실험값의 대체 금지 |

근거는 각 자원 절의 데이터 원본·논문·코드 URL. 우선순위와 분류는 본 보고서의 제안이다.

**가장 중요한 조사 결과:** 실제 양산 자동차 파워트레인 맞물림에서 개별 부품 치수·치구 데이텀·중량·상대 자세·명령·실측 힘/토크·유틸리티·안착 및 재시도를 같은 시계열로 연결한 공개 원자료는 이번 조사에서 **not found**. 따라서 실제 생산라인의 시간 정확도, 보편 마찰계수, 보편 강성 및 성공확률은 승인할 수 없다.

### 0.2 조사 방법과 증거 등급

검색어: powertrain mating / transmission spline insertion force dataset / peg-in-hole force torque dataset / assembly failure trajectory / robot stiffness identification dataset / ISO 9283 repeatability laser tracker / NIST task board / sim-to-real gear insertion / assembly challenge benchmark. 원저자 데이터 저장소, 논문 본문/본문 색인, 대학 데이터 아카이브, CEN 공개 문서, 소프트웨어 원 라이선스 및 README를 우선하였다.

- **확립:** 명시한 모델 가정에서의 기하/힘 평형, 공개 레코드의 데이터 구조 및 저자가 보고한 특정 시험 수치. 공개 수치가 독립 재현되었다는 뜻은 아니다.
- **일반 실무/공개 사례:** 좌표 등록, 하중 전후 계측, 힘 제한 제어, 원격조작, 기어·핀 시험체.
- **조건부/논쟁:** 정하중 선형화, 하나의 마찰계수, 축대칭 근사의 전이, 사람과 자율 제어기의 시간 분포 일치, 시뮬레이션 접촉 파라미터의 물리적 해석.
- **제안:** 이 보고서의 모델식, 데이터 변환 규칙, 보류시험, 사전 허용치, 도입 순서.
- **not found:** 이번 검색 범위에서 근거 또는 해당 필드/라이선스/불확도 확인 불가. 데이터가 존재하지 않는다는 증명은 아니다.

데이터 ZIP/HDF5/CSV/MAT 아카이브의 파일명·공개 메타데이터·표를 확인하였으나 바이너리 아카이브를 전량 다운로드하거나 각 행의 통계량을 재계산하지 않았다. PDF 화면 캡처 요청(항공용 collar 논문, IndustReal, CWA)은 모두 캐시 실패하여 본문과 표의 텍스트에 의존하였다. 따라서 그래프 눈금에서 힘의 피크를 임의로 읽지 않았다. 일부 Zenodo 레코드는 HTTP 429로 직접 재열람에 실패했으며 이 경우 공개 색인에 드러난 저장소 자체의 설명만 사용하였다. 모든 코드는 실행/빌드 미수행이다.

## 1. 재사용할 모델의 경계와 측정 계약 (a)

### 1.1 결합 경계

가정: 간극을 갖는 결합 및 가이드/위치결정 핀/스플라인 위상 정렬이 지배하는 자동 결합 셀. 압입에 의한 소성 변형, 실제 볼트 체결, 접착 경화, 운전 중 마모는 별도 공정이다. 회전 정렬의 대리 시험으로 나사 collar와 기어를 사용하되 이들을 동일 물리로 가정하지 않는다.

NIST ATB 및 REASSEMBLE의 공개 시험은 pick/insert/remove/place를 구분하며, 부분 삽입과 완전 삽입은 IndustReal에서 별도 평가된다. 이를 근거로 본 공정의 출력은 부품의 질량 변화가 아닌 상대 자세, 결합 깊이, 연결 상태와 통과 여부로 지정한다. 근거: https://doi.org/10.1109/LRA.2020.2965869 ; https://tuwien-asl.github.io/REASSEMBLE_page/ ; https://roboticsproceedings.org/rss19/p039.pdf

제안 경계: READY(두 부품 준비) → APPROACH → CONTACT/SEARCH → ENGAGE → INSERT/ROTATE → VERIFY → SEATED 또는 RETRACT/RETRY/FAILED. 물류 이송 및 후속 체결은 제외한다. 센서가 읽은 실제 위치와 명령 위치를 별도 저장한다. 첫 접촉/부분 진입은 완전 결합으로 취급하지 않는다.

$$
T_{\rm occ}=\sum_{j}\Delta T_j,\qquad
T_{\rm mate}=t_{\rm verify}-t_{\rm ready}\quad(Y=1).
$$

$T_{\rm occ}$: 성공·실패 모두의 셀 점유시간(s), $\Delta T_j$: 상호 배타적 단계 점유시간(s), $T_{\rm mate}$: 합격품 결합시간(s), $Y$: 최종 안착 검사 결과(0/1). 실패품의 성공까지 시간은 결측/우측 검열로 분리하고 실패까지 점유시간은 보존한다. 이 정의는 본 시뮬레이터용 제안이며 공개 레이블 정의를 임의로 대체하지 않는다.

### 1.2 실험에서 받아야 할 측정량

| 측정량·단위 | 실측 방법 및 입력/정답 구분 | 재사용 근거 |
|---|---|---|
| 구멍·축 직경 $D,d$ (mm), 반경 간극 $c=(D-d)/2$ (mm) | 해당 로트/일련번호의 CMM·게이지 결과, 형상과 공차의 최악값 별도. CAD 명목만으로 실측 간극을 만들지 않음 | https://www.iso.org/standard/45975.html ; https://www.iso.org/standard/40954.html ; https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly |
| 치구와 기준면의 편차 $\xi_f$ (mm, rad) | 클램프 해제/재장착 반복, 데이텀 기준 6D 변환, 하중/온도/작업 순서 기록. 외부 계측 | https://www.iso.org/standard/87855.html ; https://www.iso.org/standard/66777.html |
| 로봇 위치 정확도·반복성 | 동일 명령·하중·접근 방향의 외부 자세, 로봇 엔코더와 비교; 평균 바이어스와 산포를 별도 모델링 | https://www.iso.org/standard/22244.html ; https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f |
| 동적 경로 오차 $e(t)$ (mm, rad) | 명령 궤적과 외부 실측의 공통 시간 및 좌표 변환; 보간 방식 고정 | https://zenodo.org/records/18549433 |
| 지지 강성/컴플라이언스 | 독립 정하중 전후 실제 변위를 측정하여 식별; 접촉 실험과 분리 | https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/RI/cwa17384_2019.pdf ; https://zenodo.org/records/3363023 |
| 힘/토크 $F,M$ (N,N·m), 실제 깊이 $z$ (mm) | 센서 원점과 결합부 원점의 변환, tare 및 중력 보정, 시간 동기 | https://data.mendeley.com/datasets/26674p3hvg/1 ; https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 |
| 위치·각도 명령 및 탐색 | TCP reference, actual, 회전 명령, 속도, 제한력, 재시도/타임아웃 | https://zenodo.org/records/7568592 |
| 전력/압력/유량 | 구동기 입력과 실제 변위·축력 동기 계측; 전류 또는 압력만으로 힘을 단정하지 않음 | 실제 파워트레인 동기 공개자료 not found; 신규 계측 제안 |
| 최종 검사 | 목표 깊이/면간극/필요 스플라인 각각 결합 여부, 부분 진입·미안착·걸림을 구분 | https://roboticsproceedings.org/rss19/p039.pdf ; https://doi.org/10.1016/j.dib.2023.109674 |

실제 양산 파워트레인 치구 반복장착 6D 실측 원자료, 해당 제품의 치수 분포 및 치형별 실제 공차 누적 데이터: **not found**. 일반 로봇 외부 계측 데이터로 치구 오차를 대신하면 안 된다.

## 2. 독립 계수와 기하 모델을 검증할 공개 자료 (b, c)

### 2.1 P01 — KUKA KR5의 정확도와 반복정밀도

Jonathan Riise, Gareth Pierce(지도), 2017, University of Strathclyde 데이터; 관련 논문 Morozov, Riise, Summan, Pierce, Mineo, MacLeod, Brown (2016), Assessing the accuracy of industrial robots through metrology for the enhancement of automated non-destructive testing, 학회 proceedings. 원자료는 2014-11-21 생산, ISO 9283:1998을 참조한 실험이다.
- 데이터 DOI: https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f
- 파일별 접근·라이선스: https://pureportal.strath.ac.uk/en/datasets/dataset-for-pose-accuracy-and-repeatability-study-of-a-kuka-kr5-r/
- 논문 정보: https://pureportal.strath.ac.uk/en/publications/assessing-the-accuracy-of-industrial-robots-through-metrology-for/

다운로드: 데이터 페이지의 개별 링크. Kuka_RAW.csv 498 KB, Leica_RAW.csv 1.73 MB, Vicon_RAW.csv 489 KB, 각각의 cut 및 좌표등록 파일과 kuka_path.txt, README.txt 2.56 KB가 있다. 모두 페이지에 CC BY 4.0 표기. README로 동기화/단위를 확인한다.

검증: 동일 로봇 동작에 대해 엔코더·레이저 트래커·광학 계측의 차이를 비교, 등록 알고리즘 및 바이어스/산포 추정에 사용. 한 로봇의 XYZ 측정이며 결합부 두 부품의 상대 각·치구 열 변형·실제 조립 중 힘은 검증할 수 없다. 정밀 계측의 불확도 전파 및 raw 파일 결측률은 본 조사에서 재집계하지 않았고 파일 고유의 알려진 결함은 **not found**.

### 2.2 P02 — ABB IRB 4400 RMPD

Barros, Appel, Kuhlenkötter (2026), Ruhr-Universität Bochum, Robot motion and performance database. 데이터: https://doi.org/10.5281/zenodo.18549433 ; 원 저장소 https://zenodo.org/records/18549433 ; 관련 저널 https://doi.org/10.1007/s00170-026-18597-2 (저장소 연결, 논문 전문 미검토).

공개 레코드가 제시한 수량: 31,025 궤적, 103,073 구간, 하중 12–22 kg, Leica AT960 외부 계측 1,000 Hz. 선형 및 원호 운동, 명령과 실제 위치/자세 데이터. 저자 설명상 증강·중복 자료 없음. CC BY 4.0. 다운로드는 samples.zip 4.0 MB(6개 궤적)부터 시작하고, schema_rmpd.sql 28.6 kB, rmpd.dump 28.1 GB 순으로 확보한다. 전체 DB 복구시 약 150 GB 및 PostgreSQL/pgvector가 필요하다고 원 레코드가 명시. 모든 숫자의 출처: https://zenodo.org/records/18549433

검증할 것: 12–22 kg에서 자유이동 구간 경로 오차/속도 의존성. 위치 정확도와 자세 정확도를 분리한 데이터 변환기의 회귀 시험. 검증하지 못하는 것: 고정되어 있는 두 부품의 공차 누적, 상대 접촉, 강성/마찰, 대형 파워트레인 하중의 외삽. 한 로봇·운동 형태에 제한; 측정별 교정 성적서 및 독립적으로 확인된 오류 행은 **not found**. 연속 궤적을 여러 구간으로 나눈 데이터이므로 훈련/검증을 구간 랜덤 분할하지 말고 traj_id 단위로 분리할 것을 제안한다.

### 2.3 공차 누적의 데이터 처리 규칙

측정한 작은 상대 자세 편차를 $q_0=q_{\rm nom}+J_g\xi$로 두고 $\Sigma_q=J_g\Sigma_\xi J_g^T$를 계산한다. $q_0$의 앞 세 성분은 mm, 뒤 세 성분은 rad, $\xi$는 부품·치구·로봇의 편차, $J_g$는 기하 감도, $\Sigma$는 해당 변수의 공분산이다. 독립 공차 반폭 $t_i$로부터 최악 방향 스칼라 편차는 $\sum_i|a_i|t_i$이고, 확률적 분산은 $\sum_{ij}a_i a_j\Sigma_{ij}$이다. 공차 반폭에서 분포를 자동 생성하지 않는다. 실제 자세 측정 불확도는 별도이며 NIST TN1297의 감도 전파를 참고한다. 이는 적용 가정 내 수학적 유도다. 출처: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.iso.org/standard/22244.html

명령점 $p_c$에 반복 도달한 외부 실측점 $p_i$의 바이어스 $b=\bar p-p_c$ (mm), 위치 공분산 $S=\sum_i(p_i-\bar p)(p_i-\bar p)^T/(n-1)$ (mm²), $n$은 반복 횟수. 위치 반복정밀도 지표는 중심으로부터 거리 $l_i=\|p_i-\bar p\|$의 평균과 표본표준편차 $s_l$를 사용한 $RP_l=\bar l+3s_l$ (mm). 이 값은 1축 표준편차가 아니다. ISO 9283 및 P01의 검증 대상. https://www.iso.org/standard/22244.html ; https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f

### 2.4 P03 — 독립 강성 식별: CWA 17384 및 KTH 재현 자료

CEN Workshop Agreement CWA 17384:2019, Articulated industrial robots – Elastostatic compliance calibration, §6.2 및 §7.6 식 (3), (6), (7). 원문 무료 열람 가능: https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/RI/cwa17384_2019.pdf . 이 문서는 공식 EN 표준과 동일한 지위가 아니라 공개 워크숍 합의서이며 원문 저작권 표기가 있으므로 전문 재배포 허용으로 보지 않는다.

Nikolas Theissen (2019), KTH, Measurement and identification of the joint stiffness on a serial articulated industrial robot, Zenodo v1: https://doi.org/10.5281/zenodo.3363023 ; https://zenodo.org/records/3363023 . CWA 방식의 정탄성 보정 예시. 다운로드 CWA-17384 Data.7z, 735.2 kB, MD5 0e8654238060c096654723b2e7a54888. MATLAB 2018b, Peter Corke 도구 및 Computer Vision System Toolbox 의존. 다른 형식/알고리즘은 저자에게 문의하도록 명시. 라이선스 명칭은 이번 확인 화면에서 **not found**이므로 재배포 보류. 파일 내 열과 실제 수치를 아직 검증하지 않았다.

CWA의 식별을 축약하면 다음과 같다(정하중, 탄성 선형 범위, 강체 링크와 회전 관절 탄성, 기하 강성 영향 생략).

$$
\tau=J_W(q)^T W,\qquad
\Delta x=J_M(q)K_\theta^{-1}J_W(q)^TW .
$$

$W=(F_x,F_y,F_z,M_x,M_y,M_z)^T$ (N, N·m), $\tau$ (N·m), $K_\theta$ 관절 강성 행렬(회전 관절 대각 성분 N·m/rad), $q$ 관절각(rad), $J_W,J_M$ 하중점과 측정점에서의 기하 Jacobian, $\Delta x$ 변위(m, rad). 측정점과 하중점이 같으면 $C_x=J K_\theta^{-1}J^T$가 저하중 근사의 Cartesian 컴플라이언스다. CWA 원문은 추가 기하 강성항도 논하므로 이 축약식을 큰 하중에 무조건 사용하지 않는다.

식별 제안: 각 정지 자세에서 무부하→알려진 하중→변위→제하를 기록하고, 이동/회전 단위별 가중치로 최소제곱
$$
\min_{k_i>0}\sum_{j}\left\|D^{-1}\big[J_{M,j}\operatorname{diag}(1/k_i)J_{W,j}^T W_j-\Delta x_j\big]\right\|^2 .
$$
$D$는 m/rad 단위별 허용치 또는 표준불확도의 대각 스케일, $j$는 하중 실험 인덱스. 자세·하중 방향을 충분히 다양하게 하여 식별행렬의 rank/condition number를 보고하고, 같은 실험의 잔차를 보류 정확도로 사용하지 않는다. 수식의 근거는 CWA §7.6, 가중치 및 양수 제약은 본 보고서의 추가 제안.

### 2.5 P04 — 실제 출판된 강성 수치와 불확도 (KTH 별도 관련 실험)

Theissen, Laspas, Archenti (2019), Robotics and Computer-Integrated Manufacturing 57, 86–91, Closed-force-loop elastostatic calibration of serial articulated robots. DOI https://doi.org/10.1016/j.rcim.2018.07.007 ; 공개 저자 원고 https://www.researchgate.net/publication/329222506_Closed-force-loop_elastostatic_calibration_of_serial_articulated_robots . ABB IRB 1600, 하중용 LDBB, Leica AT960 레이저 트래커, 정적 하중 실험. 아래는 저자 원고 Table 6과 7의 발표값이며 P03 ZIP과 완전히 같은 데이터라는 연결은 확인되지 않았다.

| 관절 | 식별 강성 (10^5 N·m/rad) | 원고의 ± 불확도 (동일 단위) |
|---|---:|---:|
| 1 | 2.7099 | 0.0241 |
| 2 | 4.3004 | 0.0414 |
| 3 | 1.4094 | 0.0119 |
| 4 | 0.1148 | 0.0099 |
| 5 | 0.0955 | 0.0084 |
| 6 | 0.0533 | 0.00059 |

정하중 입력의 예(Table 4): $F_x$ 66.1–242.7 N, $F_y$ 83.2–238.2 N, $F_z$ 183.6–321.7 N, 외부 모멘트 0으로 보고. Table 7의 k=2 계측 예산에는 트래커 ±(10 µm+5 µm/m), 가해진 힘 ±3 N 등이 있다. 전체 자료를 식별에 사용한 잔차 약 7%, 12개 구성의 순열 부분집합에서 약 9%; 측정 변위 약 1,100 µm, 잔차 규모 약 100 µm로 보고. 모든 값: 위 원고 Table 4, 6, 7 및 §4–5. 관절 강성의 숫자를 TCP 축방향 N/mm로 그대로 바꾸거나 파워트레인 RCC의 강성으로 가져오지 않는다. 논문 결과는 같은 실험의 검토이며 독립적인 양산 조립 검증이 아니다.

### 2.6 P05 — 하중별/자세별 비선형의 재현 자료

Marcel Dzubba (2026), DaRUS University of Stuttgart, Replication Data for: Identification of Pose-Dependent Compliance in Industrial Robots under Variable Static Loads, V1. DOI https://doi.org/10.18419/DARUS-5498 ; 파일별 데이터 https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-5498 . CC BY 4.0, 32개 파일, 원형식 ZIP 628.6 KB. 공개 파일 목록에 0 kg 및 30 kg 하중, 예컨대 load_0kg_general.csv(100 observations, 15 variables), load_30kg_ekin_base_model.csv(99 observations, 6 variables) 등의 행 수와 파일 해시가 있다. 관련 논문은 저장소에 in press로 표기되어 전문/게재지 확정은 **not found**. 저자가 설명한 평균 정적 오차 기준 37% 개선은 해당 비교 실험의 주장이지 모든 자세에 대한 보장 아님.

재사용: 하나의 상수 $K$ 대 자세·하중별 $C(q,m)$ 비교. 순수 정하중 변형이므로 충격, 마찰, 끼임, 결합시간을 직접 검증하지 못함. 알려진 개별 오류 행과 전체 센서 불확도 **not found**. 데이터의 예측 열과 실제 계측 열을 구분하고 이미 보정에 사용한 행을 보류군에서 제외한다.

### 2.7 P06 — 힘센서 영점/중력 보정의 소형 데이터

Aleksander Skrede (2024), Force/Torque Sensor Measurements for Estimating the Mass Center of an Unknown Robot End Effector, Zenodo; 관련 논문 IEEE RCAR 2024, A Geometric Perspective on Moment Arm Estimation Using Force/Torque Sensors. https://doi.org/10.5281/zenodo.11078469 ; https://zenodo.org/records/11078469 . fts_measurements.csv 4.1 kB, KUKA Agilus KR6 R900, ATI Gamma, ATI Netbox. 각 행에는 3축 힘, 3축 토크, 중력 방향 및 회전행렬 성분이 있다. 24개 지정 자세를 사용하는 비교법을 설명한다. 레코드에서 라이선스 명칭 및 개별 센서 불확도 확인 **not found**.

실험 중 결합 방향으로의 중력 성분과 토크를 제거하는 어댑터 단위시험에 적합하다. 제안식(정지, 센서 좌표 기준):
$$
F_m=b_F+mR^Tg+F_c,\qquad
M_m=b_M+r_{\rm cg}\times(mR^Tg)+M_c .
$$
$m$ (kg), $g$ (m/s²), $r_{\rm cg}$ (m), $b_F,b_M$ 센서 바이어스(N,N·m), $F_c,M_c$ 외부 접촉 wrench. $R$의 방향 정의를 데이터의 회전행렬 정의와 일치시킨다. 동적 관성 및 가속 중 관절토크까지 검증되는 것은 아니다. 근거: 위 데이터 및 인용 논문 설명.

## 3. 힘/시간/성공률이 있는 공개 실측 자료 (d)

### 3.1 D01 — 항공용 나사 collar 로봇 조립 데이터 (우선순위 1)

Gustavo José Giardini Lahr, Thiago Henrique Segreto Silva, Guilherme Ribeiro Moreira, Thiago Boaventura, Glauco Augusto de Paula Caurin, Arash Ajoudani (2023), Data in Brief 51, 109674, Kinematic and dynamic data from a robotic assembly of aeronautical threaded fasteners.
- 논문: https://doi.org/10.1016/j.dib.2023.109674 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10630597/
- 원자료: https://doi.org/10.17632/26674p3hvg.1 ; https://data.mendeley.com/datasets/26674p3hvg/1
- 공개 원문 PDF: https://repositorio.usp.br/directbitstream/414b1e46-2883-45b1-ac56-7e9c69d02c42/1-s2.0-S235234092300759X-main%20%281%29.pdf

Mendeley Download All, CC BY 4.0. ZIP 총 바이트 수 **not found**. 479개 실제 시험, 저자가 보고한 trial당 2,560 time steps, 18채널+시간, 약 12 ms 간격, 최대 약 31 s. 명목 총 1,226,240 time steps는 479×2,560의 산술값이며 실제 파일 행 수 확인은 하지 않았다.

| 결과(논문 §2) | 원저자 건수 | 전체 479회 대비 |
|---|---:|---:|
| Mounted (합격) | 306 | 63.9% |
| Not mounted (미결합) | 112 | 23.4% |
| Jammed (걸림) | 61 | 12.7% |

시험: KUKA KR16, SMC MHS3-50D 공압 그리퍼, ATI Delta SI-660-60. 논문 Fig. 3: 위치 보정 단계의 z방향 목표 힘 −30 N, xy 목표 힘 0, 해당 단계가 목표 힘에 도달하는 데 약 20 s. 다음 회전 단계는 backspin 300°, 정방향 600°. 이 숫자는 **제어 입력/절차**이지 관측 삽입력의 최대·최소 범위가 아니다. Fig. 2는 첫 접촉을 기준으로 동기화한 세 결과군의 실제 힘/토크 평균 및 표준편차를 제공한다. 힘 수치를 재사용할 때는 그림 픽셀보다 원시 CSV를 사용한다. 근거: 위 논문 §2–3, Fig. 1–4, Table 1–2.

정확한 원자료 위치:
- meta.csv: idx(볼트 인덱스), individual_time(시험 시간), label, experiment_id.
- data/의 각 experiment_id CSV: time(s), xyz(mm, world frame), Euler 회전 순서 Z-Y-X, fx/fy/fz(N, sensor frame), mx/my/mz(N·m, sensor frame), 유한차분 선형/각속도.
- 라벨은 작업 후 사람이 검사한 상태. collar 개별 ID는 유지되지 않고 볼트 인덱스만 관리한다고 논문에 명시.
- 논문 Table 1의 Euler 각 단위 셀을 확인해 코드에서 명시적으로 고정하고, 미확정 단위를 자동 추정하지 않는다. 각속도는 °/s로 표시; 각 데이터의 정확한 단위 확인은 로더 승인 조건.
- 동일 볼트/배치 반복의 상관, 실제 명령 TCP 이력 부재 여부, 개별 부품 공차/마찰계수 부족을 고려해야 한다. 이 데이터의 고유 오류 행은 **not found**. 원저자의 세 라벨은 장비 상태·제어 정책에 의존한다.

계측 사양: Delta SI-660-60의 제조사 공칭 범위 Fx/Fy 660 N, Fz 1,980 N, 모멘트 각축 60 N·m. 제조사 페이지의 대표 분해능 Fx/Fy 0.125 N, Fz 0.25 N, 모멘트 0.0075 N·m. 정확도는 별도 문의이며 해당 시험의 실제 교정 성적·확대불확도는 **not found**. https://www.ati-ia.com/products/ft/ft_models.aspx?id=Delta+IP65 ; https://novanta.com/robotics-automation/product/delta-force-torque-sensor/

채택 범위: 축방향 접촉 시각, 회전 재정렬, 걸림과 단순 미결합 분류, 정상/실패 별 점유시간, 힘/토크 피크 및 작업 종료의 관측값. 절대 힘 또는 회전각을 자동차 스플라인에 전이하지 않는다. 나사 pitch와 마찰, 최종 체결 토크가 포함되므로 파워트레인 결합시간으로 쓰지 않는다. 명령 이력이 완전하지 않으면 물리의 폐루프 예측 시험이 아니라 실측 경로 조건부 힘/시간 재생 시험으로만 분류한다.

### 3.2 D02 — REASSEMBLE (우선순위 2, 다중 단계와 실패 포함)

Daniel Sliwowski, Shail Jadav, Sergej Stanovcic, Jedrzej Orbik, Johannes Heidersberger, Dongheui Lee (2025), Robotics: Science and Systems (RSS), Demonstrating REASSEMBLE: A Multimodal Dataset for Contact-rich Robotic Assembly and Disassembly.
- 논문/프로젝트 https://tuwien-asl.github.io/REASSEMBLE_page/ ; https://arxiv.org/abs/2502.05086
- 데이터 https://doi.org/10.48436/0ewrv-8cb44 ; https://researchdata.tuwien.ac.at/records/0ewrv-8cb44
- 라이선스 메타데이터 https://b2find.eudat.eu/dataset/653cb2c6-0675-5547-ab29-84132a21d43a (CC BY 4.0)
- 로더/시각화 https://github.com/TUWIEN-ASL/REASSEMBLE (코드 MIT)

다운로드 data.zip 54.8 GiB, poses.zip 87.3 KiB, README.txt 7.9 KiB, splits.zip 1.1 KiB. MD5 data.zip 812103a652ca9201e87a3bcecfee4ef3. 먼저 README/poses/splits를 받아 메타데이터 계약 확인. 원 저장소의 총 4,551 demonstration, 성공 4,035, 781분, 17개 물체·4개 행동 유형을 사용. 4,035/4,551=88.66%는 전체 행동의 산술값이며 삽입 성공률이 아니다. 프로젝트는 별도 DMP 기어 실험에서 10회씩 평가하여 insert 7/10, pick 8/10, remove 8/10, place 10/10을 보고. 정렬 탐색 후 기어가 잘못 정렬된 실패를 명시한다.

원시 위치: data/<date_time>.h5 및 poses/<date_time>_poses.json. 센서 raw timestamp를 유지하므로 배열 인덱스 일치로 합치지 않는다. 구체적으로 robot_state/measured_force, measured_torque, compensated_base_force, compenseted_base_torque(공개 스키마 철자), pose, velocity, joint_efforts 등과 timestamps의 대응 스트림; segments_info/<i>/{start,end,success,text}, low-level 기술 레이블. README 스키마에는 torque와 velocity의 차원 표기, 중복 audio 이름, Low_level/low_level 표기가 서로 맞지 않는 부분이 있으므로 실제 HDF5 key 및 shape를 검사하고 이름을 자동 수정하지 않는다. 전체 4,551이라는 행동 수와 HDF5 파일 수(한 기록에 여러 segment 가능)를 동일시하지 않는다.

실측 힘: 손목 6축 AIDIN ROBOTICS AFT200-D80-C. 프로젝트 페이지 Patterns in Force&Torque measurements의 Insert waterproof force plot, Remove Small Gear force plot 등은 진행률 정규화 후 500개 점으로 보간한 평균/표준편차를 보여준다. 정상·실패별 실제 피크와 시간은 HDF5에서 추출해야 한다. 그 값의 원시 재집계와 실험 단위 교정 불확도 **not found**. 진행률 축은 실제 초 단위 시간으로 다시 취급하면 안 된다.

**원 저장소가 공개한 데이터 결함** (Known issues; 기록의 전체가 아니라 명시 구간/채널):
| 기록 | 결함 |
|---|---|
| 2025-01-11-14-45-48.h5, 15-27-19.h5, 15-35-08.h5 (동일 날짜) | 마지막 행동 F/T 무효 |
| 2025-01-13-11-16-17.h5 | 마지막 행동 gripper 파손 |
| 2025-01-13-11-18-57.h5 | 마지막 행동 pose 없음 |
| 2025-01-10-16-17-40.h5 | hand camera 결측 |
| 2025-01-10-15-28-50.h5, 17-10-38.h5 | 시작 부분 hand camera 결측 |
| 2025-01-10-17-54-09.h5, 2025-01-11-14-22-09.h5 | 시작 empty action 없음 |

출처: https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 . 제외 규칙 제안: F/T가 무효인 구간은 힘 오차의 분모에서 빼되 실제 실패 라벨을 확인한 뒤 성공률/점유시간 분석과 구분한다. 파손은 별도 실패 모드로 보존; 임의 정상 치환 금지. pose 누락은 기하 예측 비교 불가. raw 누락 0으로 채우지 않음.

한계: 사람 원격조작, 시작 시점의 외부 추적(연속 board 추적 없음), 수동/음성 기반 단계 라벨, 전체 공정의 무작위화. 기하·명령 이력·부품별 공차·삽입면 마찰의 독립 식별은 불완전. 따라서 성공률을 확률상수로 가져오거나 사람의 조작시간을 자동 셀 소요시간으로 쓰지 않는다. 기계적 실패 형태, 힘·시간·단계 경계의 검증 후보이지 파워트레인 검증 완료가 아니다. 출처: 원 데이터 및 프로젝트.

### 3.3 D03 — PiH Exception strategies Multimodal Database (우선순위 3)

Ron Goerz, Matevz Majcen Horvat, Mihael Simonič (2023), University of Vienna/Jožef Stefan Institute, Zenodo v1. https://doi.org/10.5281/zenodo.7568592 ; https://zenodo.org/records/7568592 . 관련 학술지/학회 전문 연결은 **not found**. ZIP 7.9 GB, MD5 dfbe7e8cd02750de0fb24ab45d4ec478, 공개 다운로드. 라이선스 명칭은 열람 페이지에 보이지 않아 **not found**; 확인 후 이용/재배포 판단.

Franka Emika Research 3, ATI Nano25, RealSense D435, Cranfield 벤치마크. 각 MAT에 명령/실측 Cartesian position+quaternion, raw 및 wrist wrench 100 Hz, RGB 및 point cloud 10 Hz. 위치오차 폴더와 각도오차 폴더, 오류 궤적 및 사람이 시연한 correction 궤적을 분리. 파일명 예 x0y10_x0y0z0.cor.1.mat는 y +10 mm, 각도오차 0인 첫 보정. 파일명 예시의 오차는 시험 사례의 표기이며 완전한 실험 범위/시도 수/실제 성공률은 **not found**.

장점: reference/actual이 있는 점에서 D01/D02보다 실제 명령의 재생에 유리. 각도 편차 및 사람의 복구 행동이 있어 재시도 상태의 비교 가능. 한계: 사람의 보정 선택은 독립 물리계수 아님; 오류를 발생시킨 후 보정 시연을 모으는 표본이므로 생산현장의 무조건적 성공률 추정 금지. 원시 force 피크·교정 불확도·known defective row **not found**. 출처: 위 원 레코드.

### 3.4 D04 — 작고 명확한 오류 주입 데이터

Simonič, Majcen Hrovat, Džeroski, Ude, Nemec (2022), Sensors 22(20), 7962, Determining Exception Context in Assembly Operations from Multimodal Data.
- 논문 https://doi.org/10.3390/s22207962 ; https://www.mdpi.com/1424-8220/22/20/7962
- 원자료 Simonič, Majcen Horvat, 2022, https://zenodo.org/records/7221443 ; https://doi.org/10.5281/zenodo.7221443

pih-database.zip 40.0 MB, MD5 d9e3c338b8c44997dc75039249991612, MAT states와 JPG. 두 위치의 데이터로 구성된 저장소 설명, Franka Panda 및 RealSense D435. 라이선스 명칭 **not found**, 직접 페이지 재열람 429. 논문에 x 또는 y 단일축 −10~+10 mm, 1 mm 간격, 원점 성공, z방향 10 N 제한력, 40 실패 조건×3, 성공 60회, 총 180 records를 기술한다. 이는 논문 설명의 사례 집계이며 파일별 두 슬롯 분모의 일치는 아직 확인하지 않았다. 원점 성공 60/60, 오류 주입 120/120 실패라는 설계 기반 결과를 생산 모집단의 33.3% 성공률이라고 해석하지 않는다.

검증: 제어기가 설정된 힘 제한에서 오류를 멈추고 명령·실제 자세가 분리되는가. 범위가 큰 단축 오차를 잡는 스트레스 시험. 작은 간극 경계에서 성공확률의 연속곡선, 회전 스플라인, 실제 양산 시간은 검증하지 못한다. 측정된 힘 원시 배열의 위치는 각 MAT states; 10 N은 정지 임계값이며 실제 힘 피크가 아님. 계측 불확도 및 개별 데이터 결함 **not found**. 같은 연구의 ring 데이터 https://zenodo.org/records/7221387 및 기존 보고서의 https://zenodo.org/records/6364950 은 중복 가능성을 점검할 때까지 독립된 연구실의 외부 검증으로 합산하지 않는다.

### 3.5 보조 자원: 다른 결합 물리의 오용 탐지

Doltsinis, Krestenitis, Doulgeri (2018), Zenodo, DS.04.CERTH.SnapFitForceProfiles: https://doi.org/10.5281/zenodo.1209203 ; https://zenodo.org/records/1209203 . ZIP 3.4 MB, 8 파일, cantilever/annular snap-fit 각각 사람 50회·로봇 60회 기록 및 별도 성공/실패 라벨이라는 저장소 설명. 원본 하중축 force profile. 라이선스 명칭, 정확한 sampling, 센서 불확도, 관련 출판지 및 오류 행은 **not found**. 탄성 snap-fit의 힘 피크/라벨 처리 테스트로 사용하되 간극 결합의 강성이나 시간 추정에 섞지 않는다.

Origanti 등의 Assembly Dataset for Contact Based tasks for Learning from Demonstration, Zenodo 2024: https://zenodo.org/records/12204070 . assembly_dataset_V1.0.zip 19.0 GB, MD5 24721f4717f54012b72eaf2e4e2664f5. force-control 학습 목적. 저장소 LICENSE를 참조하라고 명시하지만 실제 라이선스 전문 및 per-task 건수, 정밀 기하·성공 분모·센서 불확도는 **not found**. 직접 재열람 429. 우선순위를 낮추며 보유 데이터 열과 조건을 확인한 뒤만 도입.

기존 M103에서 언급한 NIST 데이터는 중복 수집 대신 대조 자료로 유지한다. https://doi.org/10.18434/M3GQ1K (CSV ZIP https://www.nist.gov/file/374826, NIST 공개 라이선스 https://www.nist.gov/open/license), https://www.nist.gov/el/intelligent-systems-division-73500/peg-hole-data (좌표와 Pass/Fail). 파일 크기 및 행 재집계 **not found**. 전자는 두 end-effector의 성능, 후자는 위치 등록과 삽입/인출 판정이 중심이며 신규 힘 센서의 불확도를 제공한다고 가정하지 않는다.

## 4. 공개 시험체·대회 및 코드: 물리의 계산 검증

### 4.1 B01 — NIST Assembly Task Board 1/2

Kimble, Van Wyk, Falco, Messina, Sun, Shibata, Uemura, Yokokohji (2020), IEEE Robotics and Automation Letters 5(2), Benchmarking Protocols for Evaluating Small Parts Robotic Assembly Systems. https://doi.org/10.1109/LRA.2020.2965869 ; https://www.nist.gov/publications/benchmarking-protocols-evaluating-small-parts-robotic-assembly-systems .

원 자산: https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly . ATB1은 핀, 기어 맞물림, 커넥터, 너트 체결; ATB2는 collar/pulley 정렬, 벨트 및 장력장치. 페이지의 Benchmark Template, Replication Instructions, laser-cut board, CAD/STL components, kit tray 및 metrics 링크로 획득. 시험체별 아카이브 총 크기/개별 CAD의 재배포 라이선스 명칭 **not found**; NIST 데이터 라이선스가 제3자 상용 부품 설계에 자동 적용된다고 보지 않는다. 구매 가능 경로도 NIST 페이지에 연결되어 있다.

활용: CAD import→결합 역할 태깅→명목 갭→부분/전체 안착→실물 시험 순서의 재현. 명목 CAD는 치수공차 실측이 아니다. CAD 파일을 설치/출력하지 않았으며 known defective CAD는 **not found**. 동일 버전의 부품 조달 및 실제 제작 치수를 별도 측정해야 한다.

### 4.2 B02 — WRS 2020 Assembly Challenge

Yokokohji, Kawai, Shibata, Aiyama, Maeda, Yokoi (2022), Advanced Robotics, pp.1174–1193, World robot summit 2020 assembly challenge – summary of the competition and its outcomes. https://doi.org/10.1080/01691864.2022.2101348 ; https://www.tandfonline.com/doi/full/10.1080/01691864.2022.2101348 .

대회명 2020이지만 실제 대회 2021년 9월. 현장 7개 팀 참가. 모델 제품 belt-drive unit, 33개 부품·19종, 표준 제품과 surprise 제품. 논문 §2.2, Fig. 6–7, Appendix Fig. A1/A2, Table A2 부품표 및 §3.3.2 하위 작업 시도/완료 분석을 사용한다. 주최자 설명상 MISUMI-VONA 부품을 이용해 재현 가능. 데이터 파일 용량, 개별 팀 원시 센서·CAD 재배포 라이선스, 참가 로봇별 교정 불확도 **not found**. 해당 논문의 공개 도면/채점 결과를 직접 열람하는 것과 데이터 공개 라이선스는 구분한다.

중요한 채점 정의: reset 후 다시 시도하면 새 시도, 심판 영상과 점수표로 완료를 확인하며 조립이 외관상 된 것 같아도 규칙상 불완전하면 완료에서 제외한다. 이는 첫 접촉·부분 삽입·최종 검사 합격을 분리해야 한다는 직접적인 대회 근거다. 단, 순위나 점수에는 조작정책/시간 제한/부품 공급/재설정이 섞여 있으며 물리계수는 식별하지 못한다. 우리 공정의 비교시험에는 시도와 부품을 분리한 분모를 적용한다.

### 4.3 B03 — Factory / IsaacGymEnvs

Narang, Storey, Akinola, Macklin, Reist, Wawrzyniak, Guo, Moravanszky, State, Lu, Handa, Fox (2022), RSS XVIII, Factory: Fast Contact for Robotic Assembly. https://doi.org/10.15607/RSS.2022.XVIII.035 ; https://www.roboticsproceedings.org/rss18/p035.html ; https://research.nvidia.com/publication/2022-05_factory-fast-contact-robotic-assembly . 논문 제공: 60 part models, 3 robotic assembly environments, 7 controllers, 1,000개 nut-bolt contact의 동시 계산 데모. 이 수치는 실물 실험 수가 아니라 시뮬레이션 자산/성능이다.

코드 https://github.com/isaac-sim/IsaacGymEnvs ; https://github.com/isaac-sim/IsaacGymEnvs/blob/main/LICENSE.txt (BSD 3-Clause 환경 코드). 해당 저장소는 2026-04-14 archive/read-only로 표기. 원본 학술 재현은 버전/의존성 동결 환경에서만 시도하고 신규 개발은 Isaac Lab 구현(https://github.com/isaac-sim/IsaacLab)과 비교할 것을 제안. 환경 전체 다운로드 크기 및 사용 GPU/SDK별 정확한 설치 요구량은 **not found**; 코드 라이선스와 엔진 런타임/asset 라이선스 분리 확인 필요.

검증: 형상·접촉 모드·복수 접촉·힘/속도 제한의 경향 및 내부 시간 수렴을 비교. 동일한 penalty/contact offset을 썼다는 이유로 실제 재료 강성 또는 마찰을 입증할 수 없다. 학습 정책이 수치 침투를 악용할 수 있다는 문제에 IndustReal이 별도 대책을 제시한다. 출처: https://roboticsproceedings.org/rss19/p039.pdf . 시뮬레이션 간 일치=코드 교차확인이지 실측 검증이 아님.

### 4.4 B04 — IndustReal: 실제 기어 결합의 부분/완전 성공률과 재현 패키지

Bingjie Tang, Michael A. Lin, Iretiayo Akinola, Ankur Handa, Gaurav S. Sukhatme, Fabio Ramos, Dieter Fox, Yashraj Narang (2023), RSS XIX, IndustReal: Transferring Contact-Rich Assembly Tasks from Simulation to Reality.
- 논문 https://roboticsproceedings.org/rss19/p039.pdf ; https://research.nvidia.com/publication/2023-05_industreal-transferring-contact-rich-assembly-tasks-simulation-reality
- 자산 https://github.com/NVlabs/industrealkit ; https://github.com/NVlabs/industreallib ; https://github.com/isaac-sim/IsaacGymEnvs/blob/main/docs/industreal.md
- 라이선스 https://github.com/NVlabs/industrealkit/blob/main/LICENSE ; https://github.com/NVlabs/industreallib/blob/main/LICENSE

IndustRealSim 두 예제 task(peg insertion, gear insertion), CAD/STL/OBJ/Onshape 링크와 부품 구매 목록을 갖춘 Kit, Franka용 배포 Lib. Kit/Lib 총 저장소 용량 **not found**. **중요:** Kit/Lib의 NVIDIA License §3.3은 연구·평가 목적의 비상업적 이용만 허용하고 파생물에도 적용한다. BSD 환경 코드와 같은 상업적 재사용 권한으로 분류하지 않는다. 상업 제품/공장용 배포에는 별도 허가 또는 독립 설계 필요. Lib README는 제한된 재현 목적이며 장기 통합 솔루션이나 단순 bugfix 이상의 향상 계획이 없다고 명시한다.

실험: Franka Panda, 그리퍼 내 불정확한 파지, 목표 xy 관측에 축별 균일분포 −2~2 mm의 노이즈. 이는 센서 불확도가 아니라 저자 주입 입력. 논문 real-world Insert Experiment 및 성능표, Fig. 7(탐색·복구 사례)에서:
| 시험물 | 완전 성공/시도 | 부분 포함 진입/시도 |
|---|---:|---:|
| 원형 peg 8 mm | 7/10 | 7/10 |
| 원형 peg 12 mm | 7/10 | 9/10 |
| 원형 peg 16 mm | 8/10 | 10/10 |
| 직사각 peg 8, 12, 16 mm 각각 | 8/10, 8/10, 8/10 | 9/10, 8/10, 9/10 |
| 소·중·대 기어 및 복수 기어 각각 | 8/10, 9/10, 10/10, 10/10 | 9/10, 9/10, 10/10, 10/10 |
| NEMA 2·3 prong 각각 | 10/10, 7/10 | 10/10, 10/10 |
| 합계 | 100/120 | 110/120 |

분모는 해당 물체의 실제 시험 10회, 총 120회. 완전 성공과 부분 포함 진입의 차이를 분리하는 것이 핵심. 저자들은 초기 진입 실패의 주 원인을 그리퍼 미끄러짐, 완전 삽입 실패의 주 원인을 wedging으로 보고하였다. 더 강한 그리퍼가 모두 해결한다는 해석은 저자의 가설로서 독립 검증 아님. End-to-end PPI는 별도 시도 107/120 성공으로 집계되므로 Insert 시험과 혼합하지 않는다. 출처: 위 논문 real-world experiment D/E 및 성능표.

기어 실물 재현이 가능한 패키지지만 trial별 힘/토크 원시 시계열, 실제 치수 분포, 센서 불확도, 개별 시도별 제어 입력 로그는 이번 검색에서 **not found**. 위 표는 비교할 성공률 관측값이고 실측 힘 검증을 대신하지 못한다. 표본수 10에 대한 불확실성을 무시해 제품 합격률 목표로 사용하지 않는다.

### 4.5 B05 — Drake: 별도 접촉 해법 비교

RobotLocomotion Drake, BSD 3-Clause(일부 별도 permissive 부분): https://github.com/RobotLocomotion/drake/blob/master/LICENSE.TXT ; https://github.com/RobotLocomotion/drake . 접촉 문서 https://drake.mit.edu/doxygen_cxx/group__compliant__contact.html ; https://drake.mit.edu/doxygen_cxx/group__contact__defaults.html ; https://drake.mit.edu/tutorials/hydroelastic_contact_basics.html ; https://drake.mit.edu/doxygen_cxx/group__hydroelastic__user__guide.html .

point/hydroelastic 접촉과 마찰·감쇠·접촉 패치의 별도 해법을 이용할 수 있다. 튜토리얼에서 예시 마찰 0.5, Hunt–Crossley dissipation 1.25 s/m를 사용하지만 이는 특정 예제 설정이며 실제 강재·윤활 파워트레인 값이 아니다. 문서는 hydroelastic modulus를 물성 Young's modulus와 별개 수치 파라미터로 설명하고 높은 강성이 ill-conditioning/solver failure를 발생시킬 수 있다고 명시한다. SAP의 relaxation_time과 다른 근사의 Hunt–Crossley parameter가 해법별로 적용/무시될 수 있음. 이는 수치 감쇠 파라미터와 실제 재료 물성을 분리해야 한다는 근거다.

설치/재현: 저장소/공식 문서에서 버전을 pin하고 pydrake 및 예제를 실행할 후보. 설치 총 크기 및 해당 파워트레인 전용 benchmark 자산 **not found**; 코드를 실행하지 않았고 이 모델의 특정 접촉 결함 목록도 확인되지 않았다. 비교할 항목: 같은 CAD gap, 마찰, 힘 제한에서 단순 원형 및 복수 접촉의 접촉 발생, 힘 방향, 안착 여부와 내부 step 수렴. 두 해법이 일치해도 실물 정확도 승인은 별도.

## 5. 위 증거로 지원할 축약 공정 모델과 작동영역 (b, c)

### 5.1 최소 기하/컴플라이언스 연결

다음 식은 기존 보고서의 상세 접촉 모델을 대체하는 새 이론이 아니라 공개 시험 데이터의 입력/출력 계약으로 사용할 구현 제안이다.

작은 각도와 원형 단면에서 깊이 z 위치의 중심선 상대오차를 $e(z)=e_0+z(\theta_y,-\theta_x)^T$ (mm), $z$ (mm), $e_0$ (mm), $\theta$ (rad)로 근사한다. 명목 반경 간극 $c=(D-d)/2$ (mm); 원형 직선 구간의 기하 여유 $g(z)=c-\|e(z)\|$ (mm). $g<0$은 접촉/간섭 후보이지 최종 실패 판정이 아니다. 실제 모따기/형상/스플라인에서는 CAD 접촉 후보별 signed distance $g_j$를 사용한다. 근거: https://doi.org/10.1115/1.3149634 ; https://doi.org/10.1098/rsos.221021 ; 재현 자산 https://github.com/NVlabs/industrealkit .

독립 정하중 측정의 $C(q)$로 $q_{\rm actual}=q_{\rm free}+C W$를 구한다(좌표 및 하중 부호 일치). 무침투 준정적 근사:
$$
g_j\ge0,\quad \lambda_j\ge0,\quad g_j\lambda_j=0,\quad \|f_{t,j}\|\le\mu_j\lambda_j.
$$
$\lambda_j$ 정상 접촉력(N), $f_{t,j}$ 접선 마찰력(N), $\mu_j$ 무차원. 순수 미끄럼에서는 접선력이 상대 미끄럼 반대 방향; 정지 마찰에서는 부등식을 사용. 힘·모멘트 평형은 $\sum F=0$, $\sum M=0$을 사용하되 과도한 동역학, 충격, 유격 백래시는 별도. 선택적으로 compliant penalty로 $\delta_j=\max(0,-g_j)$ (m), $\lambda_j=\max(0,k_j\delta_j+b_j\dot\delta_j)$ (N), $k_j$ N/m, $b_j$ N·s/m. 이 경우 인위적 침투와 하중–변위 식별에서 얻은 실제 fixture/robot 컴플라이언스를 구분한다. 해당 식은 선형 수치 접촉 모델이며 전체 기하/해법을 Drake와 비교할 수 있다. 근거: https://doi.org/10.1115/1.3149634 ; https://drake.mit.edu/doxygen_cxx/group__compliant__contact.html ; https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/RI/cwa17384_2019.pdf .

회전: 각 스플라인 j의 상대 치형 위상 $\phi_j$ (rad), 치수 $Z_j$ (개), 허용 각위상 창 $\beta_j$ (rad)에서 $|\operatorname{wrap}_{2\pi/Z_j}(\phi_j)|\le\beta_j$를 최소 근사로 사용. wrap은 한 치 간격의 중심화된 나머지. 실제 위상 허용은 치형/가이드/공차·하중에 의해 달라지고 독립된 복수 스플라인을 단일 공통 위상으로 단순화하지 않는다. 해당 제품별 $\beta_j$ 공개 실측값 **not found**. 근거: https://patents.google.com/patent/GB2296485A/en ; https://www.iso.org/standard/77819.html ; 회전 동작의 대리 자료 https://data.mendeley.com/datasets/26674p3hvg/1 .

### 5.2 힘 제한과 시간

제안하는 레시피 종속 속도 근사(힘 제한형 제어의 한 구현이지 실제 모든 설비의 제어 법칙 아님):
$$
v_z(t)=v_0(t)\max\{0,1-F_{\rm resist}(t)/F_{\rm stop}\},\quad
z_{k+1}=z_k+v_z(t_k)\Delta t .
$$
$v_z,v_0$ (mm/s), $F_{\rm resist}\ge0,F_{\rm stop}>0$ (N), $\Delta t$ (s). 시간 경과 및 timeout, 후퇴, 회전 명령은 별도 단계. 하중에 따라 실제 제어기가 힘을 유지하기 위해 운동을 계속하는 방식이면 이 선형 감속식 대신 그 레시피를 재현한다. 근거 제어 사례: https://doi.org/10.1109/AIM.2016.7576815 ; https://doi.org/10.1016/j.dib.2023.109674 ; https://doi.org/10.3390/s22207962 . 계수 보편범위 **not found**.

유틸리티: 축력-속도 및 회전 모멘트-각속도가 실측되면 기계적 일 $W_{\rm mech}=\int(F_zv_z+M_z\omega)dt$ (J; $v_z$ m/s로 변환, $\omega$ rad/s). 전력계 소비 $E_{\rm in}=\int P(t)dt$ (J)와 별도. 공압/유압은 $\Delta p Q$ (W)로 이상 유체 출력이며 $\Delta p$ Pa, $Q$ m³/s; 손실·가속·효율 및 밸브 제어를 실제 측정하기 전에는 축력·시간으로 역산하지 않는다. 이 식은 차원 및 에너지 수지 기반 제안. 실제 제품의 전력/압력/유량과 시간 쌍, 효율 계수의 공개 범위 **not found**.

### 5.3 계수/조건 범위의 채택 판정

| 값/조건 | 출판 사례에서 확인 | 실제 라이브러리 사용 조건 |
|---|---|---|
| 관절 강성 | P04 0.0533–4.3004 ×10^5 N·m/rad의 관절별 식별값, 특정 ABB 정하중 범위 | Jacobian 통해 자세별로 계산; 실측 불확도 별도. 보편 값 아님 |
| 위치 경로 오차 하중 | P02 12–22 kg, 1,000 Hz 외부 계측 | 해당 로봇의 자유이송; 더 무거운 파워트레인에 외삽 금지 |
| 변동 하중 정적 보정 | P05 파일 0 및 30 kg 예시 | 부품/치구 실측 추가, 비선형/큰 하중이면 고충실도 |
| x/y 오류 주입 | D04 −10~10 mm, 1 mm 간격, 10 N 제한 | 특정 실험의 오류 도달 여부; 제품 허용공차 아님 |
| 위치·회전 보정 | D03 100 Hz 참조/실측 및 wrench, 파일명 예 y=10 mm | 복구 경로 재생; 분모·계측 불확도 검토 |
| 회전 및 하중 명령 | D01 −30 N 목표, 300° backspin, 600° screw, 12 ms | 나사산 정책 테스트에만. 실제 힘 피크 아님 |
| 기어 삽입 | B04 관측 노이즈 −2~2 mm, 4 기어 사례 | 시험체·제어기 조건부 결과; 양산 스플라인 전이 금지 |
| 수치 마찰/감쇠 | B05 예시 0.5 및 1.25 s/m | solver sensitivity에만, 물리 계수로 승인 금지 |
| 제품 접촉 마찰 $\mu_s,\mu_k$, 접촉 강성·감쇠, 회전 허용창 | 실제 파워트레인 실측 원자료 not found | 신규 독립 시험 |

수치 출처는 P02 https://zenodo.org/records/18549433 ; P04 https://doi.org/10.1016/j.rcim.2018.07.007 및 공개 원고 Table 6 ; P05 https://doi.org/10.18419/DARUS-5498 ; D01 https://doi.org/10.1016/j.dib.2023.109674 ; D03 https://zenodo.org/records/7568592 ; D04 https://doi.org/10.3390/s22207962 ; B04 https://roboticsproceedings.org/rss19/p039.pdf ; B05 https://drake.mit.edu/tutorials/hydroelastic_contact_basics.html .

독립 식별의 추가 제안: 정상 하중 $N$을 별도로 계측한 접선 미끄럼 시험에서 $\mu_k=|F_t|/N$, 미끄럼 개시 직전 $\mu_s=|F_{t,\rm onset}|/N$; 여러 하중/속도/온도/윤활 및 방향에 반복. 삽입 축력만으로 $\mu$와 정상력, 컴플라이언스를 동시에 식별했다고 주장하지 않는다. 공개 직접 삽입 데이터의 이러한 독립 마찰 시험/시료별 조건표 **not found**. 실제 제어 속도, 정렬창, 간극, 하중, 지지 방향이 보정한 범위 밖이면 out_of_domain.

작동 한계: (i) 음의 간극/압입, (ii) 큰 각도 또는 3차원 다중 접촉, (iii) 플라스틱 변형, 탄성 비선형·히스테리시스, (iv) 관성/충격이 무시되지 않는 빠른 이송, (v) 파지 미끄러짐/부품 변형, (vi) 독립된 복수 스플라인 위상 또는 실제 마찰 원뿔을 단면 모델이 표현하지 못하는 경우. 근거: https://doi.org/10.1098/rsos.221021 ; https://doi.org/10.18419/DARUS-5498 ; https://roboticsproceedings.org/rss19/p039.pdf ; https://patents.google.com/patent/GB2296485A/en . 특정 mm/N 한계값은 설비별 정밀 모델 또는 신규 시험을 통하여 선언해야 한다.

## 6. 원자료 기반 검증 계약 및 보류 시험 (e)

### 6.1 공개 데이터의 검증 가능 범위를 등급화

| 등급 | 입력 → 정답 | 사용 자원 |
|---|---|---|
| V0 | 해석적 기하/단위/상태 전이 → 동일 수학 기대값 | 공차식, NIST CAD |
| V1 | 명령/실측 기준 자세 → 위치 오차(mm, rad) | P01, P02 |
| V2 | 별도 하중/자세 → 변형(mm, rad) | P03/P04/P05 |
| V3 | 명령/실측 경로 → 힘/토크/단계 경계/실패 | D01/D02/D03/D04, 명령 누락 시 조건부 재생만 |
| V4 | 완전한 미관측 레시피 → 최종 안착/시간/힘/전력 | 신규 파워트레인 현장 실험; 공개 원자료 not found |
| C | 동일 설정 → 타 solver 접촉·완료 수치 | B03/B05; 수치 교차검증 전용 |

이 등급은 본 연구 라이브러리 제안이다. 위 등급을 통과했다는 실험은 이번 조사에서 수행하지 않았다. 근거는 각 자원의 데이터 구조 및 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 .

### 6.2 데이터 어댑터 계약 (실행 전 스키마 검증)

- provenance: source_url, DOI/version, licence_id, 원파일 path, SHA256, 원자료/논문표 여부, 다운로드 날짜, 계측 장비/교정판, 변환 버전.
- input: part_id/fixture_id/lot/run_group, nominal CAD & actual dimensions, uncertainty, initial_pose, reference_pose(t), recipe/force_limit/rotation, independent K & mu, units, timestamps.
- truth: actual_pose(t), wrench_raw, wrench_compensated, depth, contact/engage/seat/timeout 시각, outcome, reason, utility(t), measurement_uncertainty.
- quality: valid_mask per channel, missing_reason, source_label, mapped_label, is_censored, command_missing, geometry_missing, duplicate_family.
- 저장소 원본은 변경하지 않는다. raw timestamp에서 단조성, 반복값, 샘플 간격, 센서별 offset을 확인한다. 센서 프레임의 힘을 세계 프레임 pose와 직접 내적하지 않고 $F_B=R F_S$, $M_B=R M_S+r\times RF_S$를 사용($r$은 새 원점에서 이전 힘 작용점으로 향하는 벡터, m). 데이터에 이미 중력 보정된 채널이 있으면 재보정하지 않는다.
- 메타데이터·단위·라벨·실패 분모 검증 불가 시 사용 중단 또는 limited_replay. 초기 pose는 실제 측정값을 입력할 수 있지만 정답인 이후 actual_pose를 입력해 시간을 예측했다고 주장하지 않는다.

이 변환 규칙은 본 보고서 제안. 직접 근거: D01 https://data.mendeley.com/datasets/26674p3hvg/1 ; D02 https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 ; D03 https://zenodo.org/records/7568592 ; P06 https://zenodo.org/records/11078469 .

### 6.3 보류 검증 H-A — 공개 물리 계수/자세

P01 또는 P05에서 동일 측정 세션/구성 내 샘플을 쪼개지 말고 자세·하중 블록을 분리한다. P05 예로 무부하 자료와 훈련 하중 블록으로 기하/탄성 모델을 식별하고, 30 kg 중 아직 보지 않은 구성 블록을 보류. 실제 CSV에 독립 외부 계측/명령/하중/구성이 존재하는지 검사하여 계약이 부족하면 보류군을 새로 구성한다. 0 kg만으로 강성을 식별하지 않는다. 입력 이력은 정지 자세, 하중 증가, 유지, 제하이며 레코드가 정적 점만 제공하면 시간 이력을 임의 생성하지 않는다. 예측: 하중 후 위치 변위 mm, 자세 변화 rad(있는 경우). 오차: 3D 위치 MAE mm와 최대 오차 mm; 하중별 bias mm. 허용오차: 치구에 배정된 정렬 오차 예산에서 일부를 사전 배분하고 외부 계측 불확도보다 작게 선택하지 않는다. 예측과 정답 hash를 별도 보관한다. 실제 보류시험 결과 및 합의한 수치 허용오차 **not found**. 출처: https://doi.org/10.18419/DARUS-5498 ; https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/RI/cwa17384_2019.pdf .

### 6.4 보류 검증 H-B — Cranfield 명령 이력의 재생

D03의 파일 이름에서 사전 지정: 예를 들어 y +10 mm, angular offset 0의 모든 .error 및 .cor.N 그룹을 묶어서 시험군으로 보류하고 다른 위치/각 그룹에서 접촉/복구 구조를 설정한다. 실제 제공 여부와 성공/최종 상태 라벨은 원 아카이브 목록을 확인한 뒤 확정. 명령 reference_pose(t) 100 Hz와 초기 자세, 실측 시험체 기하 및 독립 식별 계수만 입력; actual_pose, raw F/T, 영상으로 확인한 상태 전이/복구 종료는 정답 보관. 정답 시간 초, 위치 mm, 각도 rad, 힘 N, 토크 N·m. 인간 보정 궤적을 외생 입력으로 사용하는 **조건부 재생**은 가능하나, 스스로 복구 정책을 선택했다는 폐루프 성공률 검증으로 승격하지 않는다. F/T 교정 정보·기하·정답 라벨 부족 시 힘 검증 판정은 불확정이다. 출처: https://zenodo.org/records/7568592 .

### 6.5 보류 검증 H-C — D01의 세 결과군과 REASSEMBLE 외부 데이터

D01: meta.csv의 idx와 experiment_id의 배치 접두어로 전체 그룹을 분리한다. 세 클래스가 보류군에 포함되는지 결과 라벨을 보유한 제3자가 확인하되 개발자가 보류 라벨을 열어 보지 않도록 한다. 무작위 시계열 행 분할 금지. 외생 입력으로 문헌의 alignment→backspin→screw와 실제 기록의 사용 가능한 초기 조건/명령을 사용하되 명령 이력이 없으면 **조건부 force replay**라고 명시. 예상 힘/토크 시간 이력 및 종료 분류를 예측하고, raw CSV와 meta label을 비교. 축방향 힘, 횡력, 회전 모멘트의 각각 MAE/peak N, N·m; 접촉과 최종 판정 시각 s; 세 클래스 confusion matrix. D02: 공개 splits와 기록 파일 단위 분리 후 별도 기어 insert 구간을 추가 도메인 테스트(known issues 적용). D01에 튜닝한 계수를 D02의 다른 센서·정책에 직접 이전하지 않는다. 외생 제어 이력 및 독립 계수의 결손이면 상태/라벨 판정 시험까지만 가능. 논문에 전체 집계가 이미 발표되어 있으므로 진정한 결과 비공개 검증이 아닌 행 수준 모의 보류다. 출처: https://doi.org/10.1016/j.dib.2023.109674 ; https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 .

### 6.6 H-D — 실제 파워트레인 신규 실험 (필수 최종 보류)

아래는 공개 자료에 없는 현장 검증을 위한 사전등록 설계이며 **측정 전** 예시다. 임의 OEM 공차나 시간 기준을 만들지 않는다.

| 계약 필드 | 사전등록 내용 |
|---|---|
| 시험체 | 한 종류 제품의 두 부품/치구·데이텀·스플라인별 공차 및 실측 형상; 하중 및 무게중심; 새로운 로트와 fixture session |
| 입력 이력 | t=0 READY에서 commanded x/y/z/roll/pitch/yaw, 속도와 가속, 초기 위상, 탐색·회전·힘 제한/재시도 규칙, 압력/전력, 온도, 윤활, 타임아웃을 s/mm/rad/N/Pa/W 단위로 동결 |
| 독립 계수 | P03 방식의 정하중 K(q), 별도 마찰시험의 mu, 실제 부품의 공차 및 반복성, 센서 교정. 시험 결과로 재추정 금지 |
| 설비 상태 | 고정 편차와 반복 노이즈, 시작 상태/시드/solver dt, 레시피 버전, 좌표 변환 hash |
| 예측량 | 각 단계 시간 및 점유시간(s), 실제 깊이(mm), 힘(N)·토크(N·m), 성공/부분/걸림/실패, 에너지(J), 재시도 횟수 |
| 정답 | 독립 검사로 확인한 안착 및 잔류 틈새, 실측 pose/wrench/utility 로그, 재시도/실패 원인, 교정 불확도 |
| 블라인드 | calibration lot와 holdout lot를 분리, 중앙/경계/실패 조건 포함; 데이터 관리자만 결과 접근; 모델/계약/예측 hash 이후 공개 |
| 판정 | 아래의 허용치·검열·결측 규칙으로 한 번 평가. 실패 후 변경 시 새로운 보류군으로 검증 |

출처/설계 참고: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://doi.org/10.1109/LRA.2020.2965869 ; https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/RI/cwa17384_2019.pdf . 실제 설비 데이터와 보류 결과 **not found**.

### 6.7 지표와 단위/분모, 허용치 선정

다음 식은 보고서의 사전등록 제안(일부는 기본 통계 정의)이며 문헌에서 수치를 가져온 것이 아니다.

- 시도당 진입률 $p_E=n_{\rm engage}/n_{\rm attempts}$; 완전 성공률 $p_S=n_{\rm seated,verified}/n_{\rm attempts}$; 최초 합격품 비율 $p_{\rm FP}=n_{\rm firstpass}/n_{\rm started\,parts}$; 최종 합격품 비율 $p_{\rm final}=n_{\rm finally\,passed}/n_{\rm started\,parts}$. 재시도는 시도 분모 증가, 부품 분모는 증가하지 않는다. 검열/미계측 제외 건수는 별도.
- 성공률 오차 $\Delta p=100(\hat p-p)$ percentage points. 한쪽 위험으로는 미안착을 합격 예측한 수/실제 미안착 수(거짓 합격률)를 구분. 전체 행동 성공률과 insert 성공률을 섞지 않는다. 근거의 분모 사례: https://roboticsproceedings.org/rss19/p039.pdf ; https://doi.org/10.1080/01691864.2022.2101348 ; https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 .
- 시간 MAE $n^{-1}\sum_i|\hat T_i-T_i|$ (s), $n$은 같은 경계·같은 관측 종류의 유효 시도 수. 성공품 결합시간과 모든 시도 점유시간의 MAE를 별도 계산. 강제 timeout은 종료 점유시간이지 실제 성공까지 시간이 아님.
- 힘 RMSE $\sqrt{\sum_k w_k(\hat F_k-F_k)^2/\sum_k w_k}$ (N), 시간 균일 그리드에서 $w_k=1$ 또는 irregular sampling에서는 $w_k$를 s로 선택; $k$는 유효 구간, 채널별 분리. 모든 구간 pooling에 더해 trial 단위 MAE 분포를 보고. 피크 오차 $\hat F_{\rm peak}-F_{\rm peak}$ (N), 특히 과소예측을 별도 확인. 토크 N·m, 깊이 mm, 각도 rad도 같은 단위별 방식. 공통 timestamp 및 고정 필터 규칙 필요. 근거 데이터: https://data.mendeley.com/datasets/26674p3hvg/1 ; https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 .
- 회전 오차 $\theta_e=\arccos[\operatorname{clip}((\operatorname{tr}(\hat R^TR)-1)/2,-1,1)]$ (rad); Euler 각 단순 차의 wrapping 문제를 피하는 강체 회전 정의. RMPD 자세 비교의 대조 근거: https://zenodo.org/records/18549433 .

허용오차는 결과가 아닌 사용 목적에서 정한다. (a) 시간 오차 $\epsilon_T$ (s): 병목/설비 수 판단이 바뀌는 최소 여유 또는 takt 시간 오차 예산; (b) $\epsilon_F$ (N)·$\epsilon_M$ (N·m): 장비/제품 허용 한계와 실제 정상치의 여유, 과소예측 위험; (c) $\epsilon_z$ (mm), $\epsilon_\theta$ (rad): 제품 안착 및 기하 공차 예산; (d) $\epsilon_p$ (pp): 허용 재작업·스크랩 비용 및 신뢰수준. 시간 틱 양자화와 센서/입력의 불확도를 포함한다. 임의로 5%나 10%를 검증 합격 기준으로 선언하지 않는다.

독립 계측과 예측의 차이 $e=\hat y-y$에 대해 $u_e^2=u_{\hat y}^2+u_y^2-2\operatorname{Cov}(\hat y,y)$, 확대 불확도 $U_e=k_{\rm cov}u_e$ (각 y의 단위). 제안 합격 판정 $|e|+U_e\le\epsilon_y$, 불합격 $|e|-U_e>\epsilon_y$, 그 외 불확정. 표본 통계의 경우 독립 trial/lot 단위 bootstrap 또는 이항 신뢰구간을 미리 고르고 다중 시점 비교와 자기상관을 고려한다. 센서 분해능이나 그림의 표준편차를 교정 불확도로 대체하지 않는다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 . 실제 허용치 및 파워트레인 계측 불확도는 **not found**.

이산시간 검증: 내부 $\Delta t$와 $\Delta t/2$에서 상태 경계·힘 피크·완료시간을 수치 예산과 비교. 공장 외부 tick $\Delta T$에 완료 이벤트를 올릴 때 $n=\lceil T/\Delta T\rceil$이면 양자화 오차 $0\le n\Delta T-T<\Delta T$. 이론적 유도이며 내부 접촉 계산과 외부 일정은 분리한다. 센서 샘플링 100 Hz 등은 solver의 적정 step을 자동 결정하지 않는다. 근거 사례: D03 https://zenodo.org/records/7568592 ; D01 https://doi.org/10.1016/j.dib.2023.109674 ; 수치 접촉 제한 https://drake.mit.edu/doxygen_cxx/group__contact__defaults.html .

## 7. 실제 연구 라이브러리 반입 순서, 비용과 중단 기준

제안 순서 (공개 데이터 본문·원파일 규모 및 권리 상태에 근거):
1. P01과 D01의 CC BY 자료를 먼저 내려받아 데이터 매니페스트/단위/라벨 변환기를 검증한다. 소형 P05 자료와 P02 samples.zip으로 자세 및 하중 그룹 분할 테스트. P03/P06은 라이선스 확인 후 승인.
2. D04/D03은 오류 주입과 복구 궤적을 보류 검증 후보로 삼되 라이선스 명칭과 입력/정답 필드 확인까지 반입 보류. 실제 force limit와 피크를 분리.
3. REASSEMBLE은 54.8 GiB이므로 먼저 README, poses, splits, 결함표를 다운로드하고 보유 스토리지/권리 정책에 따라 원본을 보존. 선택한 insert segment의 force/pose/time/label만 분석 어댑터로 추출한다.
4. NIST CAD/시험체 및 WRS의 판정 정의로 독립 측정 절차를 재현하고, BSD Drake 또는 연구용으로 허용되는 시뮬레이션 패키지에서 기하·접촉 계산을 대조한다. NVIDIA Kit/Lib는 상업 배포 코드에 직접 혼합하지 않는다.
5. 마지막에 현장 신규 계측 H-D. 공개 자료로 검증 가능한 출력 범위만 evidence registry에 등록하고, 실제 파워트레인 데이터가 들어오기 전에는 양산 정확도 미검증을 유지.

소스: https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f ; https://data.mendeley.com/datasets/26674p3hvg/1 ; https://doi.org/10.18419/DARUS-5498 ; https://zenodo.org/records/18549433 ; https://zenodo.org/records/7568592 ; https://zenodo.org/records/7221443 ; https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 ; https://github.com/RobotLocomotion/drake/blob/master/LICENSE.TXT ; https://github.com/NVlabs/industrealkit/blob/main/LICENSE .

### 7.1 검증 등급과 부족한 증거 장부

| 요청 항목 | 이번 조사 판정 |
|---|---|
| 실제 실측 force-time 및 실패 라벨의 다운로드 | 확인: D01 CSV, D02 HDF5, D03/D04 MAT. 파일별 force 수치 재집계 미실행 |
| 공개 성공률 | 논문 집계 확인: D01 306/479; B04 100/120 완전 삽입; D02 전체 행동 및 별도 기어 실험. 모집단 정의 다름 |
| 독립 강성 및 불확도 | P04 특정 ABB 관절 식별 및 하중/계측 불확도 확인. P03/P05 자료로 재현 가능성 확인 |
| 실제 제품별 간극·공차/치구 재장착 실측 | not found |
| 표면 윤활/하중별 실측 마찰계수 및 damping | 실제 파워트레인 not found |
| 실제 삽입 실험의 전체 센서 불확도 | 개별 교정표 not found; D01 제조사 분해능은 확인, P04는 별도 정하중 계측 불확도 |
| 실제 제품의 전력·압력·유량 및 힘/시간 동기 원시 로그 | not found |
| 공개 원자료의 독립 재현 시험 결과 | 이번 조사 미실행 |
| 실제 공장의 합의된 허용오차와 미관측 로트 시험 | not found |
| 소프트웨어/자산 라이선스 | CC BY, MIT, BSD 및 연구/평가 한정 NVIDIA License 구분. 일부 레코드는 라이선스 명칭 not found |
| 실제 파워트레인 결합 시간 검증 | 미검증, surrogate-supported만 허용 |

이 표는 본 보고서의 조사 범위에 대한 결과이다. 해당 공개 근거는 각 절의 원 URL로 추적한다. 새 출처에서 확인된 강성·힘 제한·노이즈는 측정 조건에 종속된 레코드로만 등록한다.

## 8. 이 시각이 우리 사례에서 변경하는 사항 → 근거 URL (최종 표)

| 변경·권고 | 직접 근거 URL |
|---|---|
| M103-D01: 명령/외부 실측 위치 경로의 바이어스·반복성을 독립 데이터로 확인한다. 치구 오차와 혼합하지 않는다. | https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f ; https://zenodo.org/records/18549433 ; https://www.iso.org/standard/22244.html |
| M103-D02: 삽입시간 회귀에서 강성을 함께 맞추지 말고 정하중 자세별 하중–변위를 독립 식별한다. | https://www.cencenelec.eu/media/CEN-CENELEC/CWAs/RI/cwa17384_2019.pdf ; https://zenodo.org/records/3363023 ; https://doi.org/10.1016/j.rcim.2018.07.007 ; https://doi.org/10.18419/DARUS-5498 |
| M103-D03: 원시 힘/시간/회전/실패 처리의 첫 실측 벤치마크는 479개 collar 시험, 실제 자동차 계수로 전이 금지. | https://data.mendeley.com/datasets/26674p3hvg/1 ; https://doi.org/10.1016/j.dib.2023.109674 |
| M103-D04: 중력/영점 및 센서 프레임 변환의 독립 테스트; 분해능과 불확도 분리. | https://zenodo.org/records/11078469 ; https://www.ati-ia.com/products/ft/ft_models.aspx?id=Delta+IP65 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| M103-D05: 위치·각도 오류 및 correction의 입력 참조 자세를 별도 저장하고, 실패 시 제한력 도달/정체/재시도/안착을 분리. | https://zenodo.org/records/7568592 ; https://zenodo.org/records/7221443 ; https://doi.org/10.3390/s22207962 |
| M103-D06: REASSEMBLE의 timestamp와 segment별 success, 힘/pose 결측 마스크를 사용하여 성공률/힘 오차 분모를 구분. | https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 ; https://tuwien-asl.github.io/REASSEMBLE_page/ ; https://github.com/TUWIEN-ASL/REASSEMBLE |
| M103-D07: NIST ATB CAD로 기하 역할과 기능을 확인하고, WRS의 reset 및 합격 검사 정의를 차용한다. | https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly ; https://doi.org/10.1109/LRA.2020.2965869 ; https://doi.org/10.1080/01691864.2022.2101348 |
| M103-D08: 부분 engagement와 실제 완료 success 분리, 미끄러짐과 wedging을 별도 실패 원인으로 표현. | https://roboticsproceedings.org/rss19/p039.pdf |
| M103-D09: Factory/Drake는 계산 교차검증용; 접촉 파라미터를 실험 물성으로 오인하지 않는다. | https://doi.org/10.15607/RSS.2022.XVIII.035 ; https://drake.mit.edu/doxygen_cxx/group__contact__defaults.html ; https://drake.mit.edu/doxygen_cxx/group__compliant__contact.html |
| M103-D10: 데이터 라이선스, 코드 라이선스, CAD 및 엔진 런타임 권리를 분리. NVIDIA Kit/Lib는 연구/평가 한정, 상업 제품에 직접 포함 보류. | https://github.com/NVlabs/industrealkit/blob/main/LICENSE ; https://github.com/NVlabs/industreallib/blob/main/LICENSE ; https://github.com/isaac-sim/IsaacGymEnvs/blob/main/LICENSE.txt ; https://github.com/RobotLocomotion/drake/blob/master/LICENSE.TXT ; https://b2find.eudat.eu/dataset/653cb2c6-0675-5547-ab29-84132a21d43a |
| M103-D11: 공개 자료는 구간/측정세션/부품 그룹으로 보류하고 결과를 보기 전 시간(s)·힘(N)·자세(mm/rad)·성공률(pp)의 목적별 허용치를 동결한다. | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 |
| M103-D12: 실제 파워트레인 동기 계측 H-D를 별도 실시하기 전에는 물리 구조만 채택하고 실제 시간/힘/성공률 검증은 미승인으로 유지. | https://patents.google.com/patent/GB2296485A/en ; https://roboticsproceedings.org/rss19/p039.pdf ; https://doi.org/10.1016/j.dib.2023.109674 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 |
