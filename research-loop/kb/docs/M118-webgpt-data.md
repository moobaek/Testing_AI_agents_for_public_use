---
id: M118-webgpt-data
question_id: M118
domain: manufacturing-processes
source: webgpt-data
title: 팔레트 직선 이송의 이동 시간과 정지 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PALLET_TRANSFER 행의 공정 모델·실측 연결 한계
---
# M118 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M118 보완 연구 — 직선 팔레트 이송의 재사용 가능한 검증 자산

조사일: 2026-11-29. 시각: 공개 데이터·벤치마크·오픈소스. 대상: 배터리, 금속가공, 코팅, 조립, 반송 공정 사이에서 단일 공작물 탑재 팔레트를 직선 이동시키는 단계. 질문은 동일하지만 이 보고서는 모델에 대한 일반 문헌 조사가 아니라 **다운로드할 수 있는 실험 자료, 수치 검증용 구현, 재현 가능한 시험 케이스와 각각의 증거 한계**에 집중한다.

## 0. 요약과 기존 조사와의 차이

기존 일반 보고서 M118을 GitHub master에서 읽었다(읽은 blob SHA 71c612a87cdb02888cfc43dd21cfeb1d80064fd3). 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M118/webgpt.md . 기존의 D1 2D 위치제어 엔코더 자료, D2 토트 반복 정지 그림, D3 팔레트 위치결정 시험, D4 타이밍벨트 서보, D5 벨트 속도 계측은 반복 조사하지 않는다. 기존의 공급사 설계값도 재수집하지 않는다. 아래는 그 원문에 없었던 자료를 중심으로 한 보완 결과이다.

**결론: 가속도 제한 운동학에 대해서는 공개 구현을 대조 정답으로 삼을 수 있고, 마찰 전환은 Modelica의 공개 참조모델과 별도 마찰 원시 데이터로 시험할 수 있다. 정지 위치는 모터 엔코더와 부하 측정이 분리된 실험으로 검증 방법을 개선할 수 있지만 자유 팔레트 자체의 절대 정지 위치 정확도를 검증할 완전한 공개 세트는 이번에도 not found이다.**

| 새 증거 ID | 우선순위 | 재사용 자산 | 판정 |
|---|---|---|---|
| A01 | 1 | DaRUS 3252, 7구간 운동 궤적 및 독립 입력 종류의 제어기 검증 자료 | 서보 축 재생·추종 모델, 실제 자유 팔레트는 아님. https://doi.org/10.18419/DARUS-3252 |
| A02 | 1 | DaRUS 3003, 볼스크루 축 마찰 식별 원시 데이터 | 저속 마찰·방향·힘에 대한 식별 코드 시험. https://doi.org/10.18419/DARUS-3003 |
| A03 | 1 | DaRUS 6114, 유연한 기계 구조의 단축·다축 제어기 재현 자료 | 모터 위치와 부하 위치 분리 검증. https://doi.org/10.18419/DARUS-6114 |
| A04 | 1 | NIST 직선축 마모 단계 실험 | 반복 엔코더/IMU 및 별도 레이저 기준 계측, 계측 불확도·열화 영역. https://doi.org/10.18434/T4/1502585 |
| A05 | 2 | Hale 고무 마찰 UMT 원시 기록 | 정·동마찰 계산 및 접촉 형상별 상수 모델 반증. https://doi.org/10.17632/7f352cdykf.1 |
| A06 | 2 | 오염 강재/고무 접촉 pin-on-disc CSV | 마찰력·법선력·표면 텍스처의 조건부 모델. https://zenodo.org/records/14959103 |
| A07 | 2 | SPARL v2 실제 팔레트 활동 센서·영상·주석 | 이동/정지 이벤트 추출 및 관측기 시험. https://zenodo.org/records/13318882 |
| A08 | 3 | NIST UR5 반복 접근/정지 위치 데이터 | 위치오차 스키마와 적재·속도·온도별 분리 검증. https://catalog.data.gov/dataset/degradation-measurement-of-robot-arm-position-accuracy |
| C01 | 1 | Ruckig | 저크 제한 궤적 수치 대조, MIT. https://github.com/pantor/ruckig |
| C02 | 1 | Modelica Standard Library Translational | 마찰·스프링·감쇠·스토퍼 참조 해, BSD-3-Clause. https://github.com/modelica/ModelicaStandardLibrary |
| C03 | 1 | WPILib TrapezoidProfile | 사다리꼴/삼각형 기준 구현 및 API 대조. https://docs.wpilib.org/en/latest/docs/software/advanced-controls/controllers/trapezoidal-profiles.html |

표의 우선순위는 우리 연구에 대한 판단이지 자료 제공자가 발표한 순위가 아니다. 실제 자유 팔레트 이송에 필요한 검증은 위 자산을 조합해도 아직 완료되지 않는다. 특히 공개 자료에 이미 들어 있는 실측 부하 위치를 다시 모델의 입력으로 주어 그 위치를 예측했다고 주장하지 않는다.

### 0.1 조사 방법과 근거 수준

Deep Research를 사용하지 않고 일반 웹 검색을 수행했다. 검색 축: linear axis encoder trajectory; ball screw plant and friction identification; repeat positioning laser reference dataset; conveyor pallet cycle time and sensor timestamps; pallet IMU activity; static kinetic friction raw tribometer data; jerk-constrained trajectory benchmark; Modelica friction examples. 공개 연구 저장소(DaRUS, NIST, Mendeley Data, Zenodo), 논문 발행처, 기관 공개 원문, 프로젝트 공식 문서와 소스 저장소를 대조했다.

- 확립: 정의된 운동학의 해, 단위 변환, 수치 검증과 실제 검증의 구분, 논문/공식 데이터 레코드에서 확인한 사실.
- 일반 실무 또는 구현 권고: 하위 모델의 입출력 분리, 조건별 홀드아웃, 표본 ID 보존, Modelica 또는 Ruckig를 비교 구현으로 쓰는 선택.
- 조건부/논쟁적 일반화: 단일 마찰계수, 모터 엔코더의 정지오차와 실제 팔레트 정지오차의 동일시, 다른 장비 계수의 전용.
- not found: 이 조사에서 확인하지 못한 사항. 존재하지 않는다는 증명이 아니다.

제약: DaRUS 일부 상세 URL은 직접 열기에서 cache miss였으나 기관 원본의 검색 색인에 노출된 데이터 설명, 파일 목록 및 메타데이터를 읽었다. ScienceDirect 직접 본문 일부 403, Zenodo SPARL 직접 열기 429, NIST 다운로드 DOI와 체크섬 링크 cache miss. Hale 및 Vogl 논문 PDF 텍스트는 읽었고 해당 페이지 이미지 확인은 시도했지만 cache miss였다. 따라서 이미지에서 점의 좌표를 읽었다고 주장하지 않으며 본문에 명시된 수치만 인용한다. 전체 ZIP/MAT/CSV를 이 세션에서 내려받아 해제하거나 수치 시뮬레이션을 실행하지 않았다. 소프트웨어도 빌드하거나 실행하지 않았다. 아래 검증은 명세/재현 계획이지 실행 결과가 아니다. 정확한 파일 내부의 신호 부호·샘플 수·누락·계측 불확도 등 확인되지 않은 값은 not found로 남긴다.

## 1. (a) 공개 자료를 수용하는 공정 경계와 관측 계약

가정: 수평 직선, 단일 팔레트 및 적재물, 출발·도착에서 정지하는 계획 운동, 정상 동작에서는 충돌 없음. 장비 구동 방식에 따라 자유 마찰 이송, 위치 제어 축, 기계식 위치결정을 다른 어댑터로 유지한다. 목표는 팔레트의 좌표·인계 가능 상태 변화와 실제 이송시간을 예측하는 것이다. 이 구분은 기존 M118의 모델 선택을 유지하는 우리 설계 가정이다.

A01/A03은 구동기와 부하가 다른 위치 채널을 가진 구성을 제공한다. A04는 실제 운동 중 모터 엔코더와 별도 방식의 기준 계측을 포함한다. A07은 팔레트 위 센서와 외부 영상 이벤트 주석을 제공한다. 그러나 서로 다른 장비의 데이터로 하나의 물리 시험을 합성하면 안 된다. 출처: https://doi.org/10.18419/DARUS-3252 ; https://doi.org/10.18419/DARUS-6114 ; https://doi.org/10.18434/T4/1502585 ; https://zenodo.org/records/13318882 .

| 계측 항목 | 기호·단위 | 우리 실험에서 측정할 방법 | 대응 자료 및 제한 |
|---|---|---|---|
| 움직이는 질량 | m [kg] | 팔레트+지그+제품을 각각 저울 계측, 실제 총질량과 적재 방향 기록 | A01 논문의 400 kg 테이블은 시험대 질량일 뿐 우리 질량 아님. https://doi.org/10.1016/j.conengprac.2023.105607 |
| 기준거리 | L=x_target−x_start [m] | 외부 길이 기준과 팔레트 기준점, 시작과 목표를 동일 좌표계로 교정 | A01 유효 이동거리 0.72 m; A04 이동 0.322 m. https://doi.org/10.1016/j.conengprac.2023.105607 ; https://doi.org/10.18434/T4/1502585 |
| 명령 | x_ref,v_ref,a_ref,j_ref [m,m/s,m/s²,m/s³] | PLC 명령, 가속·정속·감속과 제동 트리거의 타임스탬프를 기록 | A01 traj_KGT, A03 x_d 및 v_d. https://doi.org/10.18419/DARUS-3252 ; https://doi.org/10.18419/DARUS-6114 |
| 실제 구동면 | x_b,v_b [m,m/s] | 엔코더 환산값과 벨트/롤러의 실제 표면 속도 구분, 유효 둘레/감속비 교정 | A03 x_m은 모터 위치이며 벨트 실제 표면은 아님. https://doi.org/10.18419/DARUS-6114 |
| 실제 팔레트 | x_p,v_p [m,m/s] | 외부 선형 스케일/레이저/교정 카메라로 동일 시각 기록 | A03 x_l은 부하 위치; A04 별도 레이저. https://doi.org/10.18419/DARUS-6114 ; https://doi.org/10.18434/T4/1502585 |
| 가속도 | a_p [m/s²] | 위치 시계열 기울기 적합 또는 IMU 중력/자세 보정; 명령값과 구분 | A04 IMU 및 엔코더. https://doi.org/10.18434/T4/1502585 |
| 센서 해상도 | q [m/count] | 실제 카운트당 이동량 교정, 잡음과 오프셋 별도 계측 | A01 Heidenhain LS 187C, 모터 AM2048S/R 식별 정보는 확인; 장치 전체의 q와 정확도는 not found. https://doi.org/10.18419/DARUS-3252 |
| 시간 | t [s], h [s] | 제어기 원시 시계와 외부 계측 시계의 공통 트리거, 샘플 간격/누락/시계 불확도 기록 | A03 명시 샘플링 1000 Hz. A07 센서별 주기 다름. https://doi.org/10.18419/DARUS-6114 ; https://zenodo.org/records/13318882 |
| 힘/유틸리티 | F_t,F_n [N], M [N·m], P_el [W] | 견인/수직 하중 시험, 모터 토크와 전력계 유효전력 동기화 | A05/A06 힘 마찰, A01/A03 토크. 실측 전기에너지 계측값 유무 not found. https://doi.org/10.17632/7f352cdykf.1 ; https://zenodo.org/records/14959103 ; https://doi.org/10.18419/DARUS-3252 |

관측식 및 계산 정의(수학적 도출, 계측 계약 제안):

$$y_k=q\,\operatorname{round}((x_k+b+n_k)/q),\qquad u_q=q/\sqrt{12}.$$

y는 계측 위치(m), b는 계통오차(m), n은 잡음(m). u_q는 양자화 오차가 균일하며 다른 성분과 독립이라는 가정에서의 표준불확도(m)일 뿐 전체 측정 불확도가 아니다. 회전 엔코더에서 회전당 실제 카운트 C, 유효 직경 d[m], 모터/롤러 회전비 i라면 q_b=πd/(iC)[m/count]는 미끄럼 없는 기하학 환산이다. 입력 x_b와 x_p를 같은 환산 위치로 복제하지 않는다. 속도와 가속도는 일정 h에서 중앙차분 또는 구간 적합으로 산출하고 실제 비등간격이면 t 자체로 적합한다. 참고 계측 원칙: https://physics.nist.gov/cuu/Uncertainty/typeb.html ; https://doi.org/10.18434/T4/1502585 .

공정 시각은 t0(출발 명령), t_move(실제 운동 개시), t_trigger(제동 지시), t_brake(실제 감속 시작), t_settled(정지 유지조건 시작), t_ready(후속 공정 인계 승인)를 따로 저장한다. T_cycle=t_ready−t0 [s/시도], T_motion=t_settled−t_move [s/시도], e_stop=x_p(t_settled)−x_target [m/시도], e_over=max_t(x_p−x_target) [m/시도]. 대기열과 인계 차단은 별도 상태. 이 정의는 우리 계약으로, A07의 활동 라벨 및 A01의 moving/position 데이터가 다른 경계를 가질 수 있음을 명시한다.

## 2. (b) 수치 대조에 적합한 최소 방정식

기존 M118의 운동학을 변경하지 않는다. 아래는 외부 코드를 테스트할 수 있도록 계약만 간결히 명시한다. 출처: WPILib 공식 운동 프로파일 문서 https://docs.wpilib.org/en/latest/docs/software/advanced-controls/controllers/trapezoidal-profiles.html ; Berscheid & Kröger, 2021, Robotics: Science and Systems XVII, https://doi.org/10.15607/RSS.2021.XVII.015 ; Modelica 공식 마찰 구성품 https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SupportFriction.html .

### 2.1 이상 운동 기준

V[m/s] 최대 속도, A,D[m/s²] 양의 가속·감속 한계, L[m] 길이, 시작·끝 속도 0. 운동학으로부터

$$L_c=V^2/(2A)+V^2/(2D),\quad
v_{\rm peak}=\min\{V,\sqrt{2L/(1/A+1/D)}\}.$$

$$t_a=v_{\rm peak}/A,\quad t_d=v_{\rm peak}/D,\quad
t_c=\max(0,(L-v_{\rm peak}^2/(2A)-v_{\rm peak}^2/(2D))/v_{\rm peak}),\quad T=t_a+t_c+t_d.$$

L=0은 별도 처리한다. L>=L_c이면 정속 구간이 존재할 수 있고 L<L_c이면 삼각형이다. 일정 가속 구간 내 정확한 업데이트: v'=v+ah, x'=x+vh+ah²/2. h[s] 안에 가속종료나 정지 사건이 발생하면 스텝을 분할한다. 저크 J[m/s³]가 일정하면 추가로 a'=a+Jh, v'=v+ah+Jh²/2, x'=x+vh+ah²/2+Jh³/6. 이는 해당 가정의 적분 해이며 실제 장비가 달성하는 가속도를 보장하지 않는다. Ruckig는 저크 유한 운동의 비교 대상으로 사용한다.

### 2.2 실제 상대 운동과 정지

구동면 b와 팔레트 p에 대해 w=v_b−v_p [m/s]. 마찰력 F_c는 팔레트에 작용하는 부호 있는 힘[N]. 수평에서 정상 접촉하중 N=mg[N]라는 가정, F_r는 다른 방향 저항의 부호 있는 성분[N]:

$$m\dot v_p=F_c-F_r,\quad \dot x_p=v_p.$$

붙음에서는 v_p=v_b, 필요한 F_c=m\dot v_b+F_r가 |F_c|<=μ_s N을 만족할 때만 유지한다. 미끄럼에서는 F_c=μ_k N sign(w). 상대속도 0 통과 시 재부착의 힘 조건을 검사한다. μ_s, μ_k는 무차원이고 동일 재질 및 접촉 조건에서 식별해야 한다.

$$\Delta x_{\rm rel}=\int_0^T(v_b-v_p)dt,\quad
s=\frac{v_b-v_p}{v_b}\quad (v_b\ne0).$$

Δx_rel[m]은 상대변위, s는 무차원 구동면 속도 기준 상대차이며 제동 시 음수가 될 수 있다. w=0 근처에 무한한 s가 생기지 않도록 속도비 사용 조건을 제한한다. 마찰의 소산량 E_f=∫ F_c w dt[J]는 미끄럼 중 비음수여야 하는 수치 검사 항목이다. 전력계 기준 E_el=∫P_el dt[J]와 같지 않다. 회전축 기계 일률 P_m=Mω[W], ω[rad/s]이며 인버터의 토크가 실제 전력계 값을 대체하지 않는다. 위 식은 힘 평형과 일률 정의에 근거한 우리 구성안이다. Modelica 공개 참조: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SupportFriction.html ; 실제 토크 신호 정의: https://doi.org/10.18419/DARUS-3252 .

트리거 후 일정 속도 v_t가 τ[s]간 유지되고 실제 감속 D_p[m/s²]가 일정하며 별도 클램프가 없다는 좁은 가정 아래

$$x_{\rm stop}=x_{\rm trigger}+v_t\tau+v_t^2/(2D_p).$$

구동 표면 제동과 팔레트 제동이 다른 경우 D_p는 실제 마찰 및 저항의 결과로 얻어야 한다. D_p의 실제 값을 알지 못하면 이 식은 민감도 분석에 한정한다. 이 식의 단위와 해는 위 운동학에서 직접 도출된다. A01/A03은 위치 제어 축이므로 이 자유 이송의 제동식을 검증하지 못한다.

### 2.3 데이터가 요구하는 모델 확장

고정 계수 M1과 속도별 마찰 M2를 비교할 때 Modelica의 표 기반 f_pos(|w|)[N] 또는 동일 부호 규약의 Stribeck형을 후보로 둔다.

$$F_{\rm mag}(|w|)=F_C+B|w|+F_S e^{-k|w|}.$$

F_C,F_S[N], B[N·s/m], k[s/m]. 이는 Modelica MassWithStopAndFriction에 쓰이는 양의 속도 영역 식을 상대속도 좌표에 적용한 제안이다. 실제 접촉 법선력 변화까지 자동으로 모델링하는 것은 아니다. SupportFriction은 정지 전환을 상태 사건으로 처리하고 표의 바깥에서는 마지막 두 점으로 외삽하므로 우리 쪽에서는 범위를 벗어난 입력을 먼저 차단한다. 정지 시 상대좌표에 작용하는 마찰력은 힘 평형에서 결정한다. 출처: https://doc.modelica.org/Modelica%203.2.3/Resources/helpMapleSim/Mechanics/Translational/Components/index.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SupportFriction.html .

유연한 축의 모터/부하 분리 시험에는 k_s[N/m], c_s[N·s/m]를 갖는 스프링-댐퍼를 별도 후보로 둔다. F_link=k_s(x_m−x_l)+c_s(v_m−v_l) [N]. 실제 위치 제어 축의 추종오차는 이 연결 변형 및 제어기의 영향을 받을 수 있다. A03에서 x_m과 x_l을 별도로 제공하는 이유와 부합하나 그 데이터에서 보정하기 전 k_s,c_s의 수치값은 not found이다. https://doi.org/10.18419/DARUS-6114 ; https://doc.modelica.org/om/Modelica.Mechanics.Translational.Components.html .

## 3. (c,d) 신규 공개 실험 자료 상세 카드

각 카드에서 접근·라이선스·규모·측정조건·원시 파일 위치·검증 범위·결함을 분리한다. 다운로드 사이트에서 크기는 배포 페이지가 표시한 값이며 로컬에서 검증한 바이트 수가 아니다.

### A01 — 볼스크루 축 7구간 운동의 제어 검증 패키지 (최우선)

Xu, Haijia; Hinze, Christoph (2023), Replication Data for: Robust µ parameterization with low tuning complexity of cascaded control for feed drives, DaRUS v1.0, https://doi.org/10.18419/DARUS-3252 . 대응 논문: H. Xu, C. Hinze, A. Lechler, A. Verl (2023), Control Engineering Practice 138, 105607, https://doi.org/10.1016/j.conengprac.2023.105607 .

- 입수: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2Fdarus-3252 에서 Download ZIP 또는 개별 MAT/TXT. 원본 메타데이터의 라이선스 CC BY 4.0, 66개 파일, ZIP 119.4 MB. 별도 색인에서도 권리 확인: https://b2find.eudat.eu/dataset/290a52db-dff7-5ff7-88a4-e44b0e6cbc37 .
- 실험 장치: 논문 §4.1 Fig. 6 설명에서 이동 유효길이 0.72 m, 볼스크루 리드 40 mm, 이동 테이블 400 kg, 별도 외란 발생용 리니어 구동기 최대 힘 13.2 kN, 모터 정격토크 38 N·m. 이는 대상 장치에 대한 명시값이지 실제 팔레트의 설계값이 아니다. https://www.sciencedirect.com/science/article/pii/S0967066123001764 .
- 원시 파일의 위치: Identification/ImpulseResponse(속도 루프 활성, 위치 루프 비활성, 속도 기준 8 mm/s), Identification/VelocitySweeps; Validation/FrequencyDomain/disturbance_force_PRBS, tracking_pos_PRBS; Validation/TimeDomain/disturbance_milling, disturbance_steps, **tracking_7PhaseProfile**(최대 명령 속도 300 및 700 mm/s). 각 폴더 parameters.txt 및 control_parameters.txt 확인. https://doi.org/10.18419/DARUS-3252 .
- 신호: traj_KGT [m,m/s,m/s²,m/s³] 계획, e_x_T [m] 테이블 위치 오차, x_meas_motor [m] 모터 위치 환산값, v_meas_table 및 v_meas_motor [m/s], F_nut_sum [N] 측정 합력, M_KGT_act [N·m] 인버터 토크, F_des_LDD [N] 외란 명령, isKGTmoving, sigEnable, lastError. Heidenhain LS 187C 선형 스케일, AM2048S/R 회전 계측, dSPACE 장치가 목록에 있다. 실제 유효 위치 해상도·채널별 시각 불확도·교정 성적서: not found. https://doi.org/10.18419/DARUS-3252 .
- 가능한 검증: 명령과 실효 이동시간, 가속/정속/감속의 시간열, 외란에 대한 위치 추종 및 반복 재생. 실제 정지 좌표가 포함되는지는 MAT의 해당 운동 구간 확인이 필요하다. 정지 반복 횟수와 정지 유지구간: not found.
- 불가능한 검증: 자유 팔레트 밑면의 마찰계수, 벨트 위 슬립 거리, 후속 스테이션 클램프, 공압 지연.
- 알려진 품질 주의: 메타데이터에 v_ref_FF(속도 기준+속도 피드포워드)의 단위가 [Nm]으로 표시되어 있으나 설명은 속도이다. 오기 가능성이 크므로 MAT 헤더/parameters.txt 및 논문에서 해결하기 전 자동 단위 변환 금지. 식별과 검증에서 활성 제어 루프가 달라 단순 동일 전달함수로 취급하면 안 된다. 원시 파일 결측률/실측 종점 분포: not found. 위는 원본 메타데이터의 관찰이며 직접 실행한 결함 보고는 아니다.

### A02 — 마찰과 구동 플랜트 식별 전용 데이터

Hinze, Christoph; Zeh, Lukas (2022), Identification data for plant and friction identification, DaRUS v1.0, https://doi.org/10.18419/DARUS-3003 .

- 입수/권리/규모: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2Fdarus-3003 . CC BY 4.0, 총 100개 파일, 다운로드 ZIP 250.9 MB. MATLAB MAT 형식과 Readme.md. 예: const_vel_0_720_v25.mat 및 const_vel_720_0_v25.mat 각 5.5 MB, const_v_1.mat 22.7 MB. 표시된 MD5 등으로 가져오기 검사 가능. https://doi.org/10.18419/DARUS-3003 .
- 측정: 볼스크루 축, 일정 속도 시험 const_v*.mat, 전체 축 느린 주행 const_vel*.mat, 저속 사인 힘 시험 F_mot_sine*.mat, 힘 변화 sweep_F_add*.mat, 속도 변화 vel_sweep*.mat. 힘·모터 토크·계획 궤적과 선형/회전 위치 측정 구성. 장비 식별: Heidenhain LS 187C, AM2048S/R, 리드/직경 40 mm 스크루, 별도 13.2 kN LDD 최대 힘. 구간별 실제 속도·힘 범위, 마찰계수 표준불확도: not found. https://doi.org/10.18419/DARUS-3003 .
- 활용: 정속에서 관측된 구동 저항의 크기, 방향 의존성, 속도 의존성, 힘에 대한 재부착/슬립 식별 루틴을 독립 비교할 수 있다. 식별용 데이터에서 속도 방향·속도 구간·위치를 그룹으로 두고 검증군을 통째로 제외할 것.
- 제한: 볼스크루, 가이드, 모터의 합성 저항은 자유 팔레트 밑면 마찰과 다르다. 마찰력[N]을 단순히 테이블 중량으로 나누어 팔레트용 μ로 등록하면 안 된다. 저속 힘 시험에 정지오차 데이터가 포함되어 있는지, 측정된 힘의 드리프트 및 채널 누락, 실제 정지 반복 원시표: not found.
- A01과 비슷한 기관/시험 구성이므로 별개 연구라는 이유만으로 서로 독립된 장비/표본이라고 간주하지 않는다. 장치 ID와 일자를 비교한 후 사용한다. 출처: https://doi.org/10.18419/DARUS-3003 ; https://doi.org/10.18419/DARUS-3252 .

### A03 — 모터 위치와 부하 위치를 분리한 유연 축의 재현 패키지

Xu, Haijia (2026), Replication Data for: Evaluation of Sliding-Mode Position Controllers on Multi-Axis Machine Tools with Compliant Mechanics, DaRUS v1.0, https://doi.org/10.18419/DARUS-6114 . 관련 연구: Haijia Xu, Claudius Horsch, Christoph Hinze, Alexander Verl (2026), 2026 International Symposium on Robotics, Automation, and Mechatronics (RAM), ACM, 7 pages, https://doi.org/10.1145/3808871.3808873 .

- 입수: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-6114 ; 원본 형식 ZIP 239.8 MB, archival TAB ZIP 239.7 MB. 데이터 레코드는 논문을 Open Access라고 소개하나 데이터 자체의 정확한 라이선스 조건은 확인 가능한 상세 내용에서 not found. 복제/재배포 전 명시 권리 확인.
- 위치: 01_sysid_freq(속도 sweep), **02_single_axis_tracking**(시간 영역 검증), 03_single_axis_prbs(주파수 영역), 04_robustness_test(파라미터 불확도), 05_observer, 06_multi_axis_tracking(과도 응답). 단축 검증부터 시작한다.
- 신호·단위: t[s], tau_m 및 tau_m_add[N·m], v_d[m/s 또는 rad/s], x_d, x_l, x_m[m 또는 rad]. 데이터 설명에 샘플링 1000 Hz 명시(명목 h=0.001 s). 대상은 5축 밀링기이다. 실제 시간 지터, 선형축 센서 해상도, 전체 불확도, 하중별 반복 정지 위치 원시 파일명/반복 수: not found. https://doi.org/10.18419/DARUS-6114 .
- 활용: 명령 x_d와 모터 x_m을 구동 측 입력으로 주고 부하 x_l을 결과로 봉인하면, 단순 위치 복제 모델과 탄성/감쇠 모델의 차이를 시험할 수 있다. x_m−x_l은 이 구동계의 상대변위이지 컨베이어 표면 슬립과 동일한 물리량은 아니다.
- 결함/한계: 각 축의 단위가 혼재하므로 회전축을 선형축과 합산하면 오차 단위가 잘못된다. robustness_test는 조건이 바뀌는 별도의 검증에 유용하나 대상 자유 팔레트 마찰의 파라미터 변화는 아니다. 원시 데이터 손실/센서 교정 결함: not found. 특정 알고리즘의 실험 결과를 다른 장비에 일반화하지 않는다.

### A04 — NIST 직선축 열화 데이터와 반복 기준 계측

NIST, Linear Axis Testbed - Rail Degradation Experiment 01, 공개 카탈로그 최종 데이터 갱신 2018-06-18, DOI https://doi.org/10.18434/T4/1502585 ; https://catalog.data.gov/dataset/linear-axis-testbed-rail-degradation-experiment-01 . 관련 논문:
Gregory W. Vogl, Michael E. Sharp (2017), Diagnostics of machine tool linear axes via separation of geometric error sources, Annual Conference of the PHM Society 9(1), https://doi.org/10.36001/phmconf.2017.v9i1.2485 ; G. W. Vogl, M. A. Donmez, A. Archenti (2016), CIRP Annals, https://doi.org/10.1016/j.cirp.2016.04.117 ; G. Vogl, J. Jameson, A. Archenti, K. Szipka, M. A. Donmez (2019), International Journal of Machine Tools & Manufacture, https://doi.org/10.1016/j.ijmachtools.2019.05.004 .

- 입수: 카탈로그 Resources의 ZIP 및 TXT 체크섬, PDF. 목록에 총 30개 리소스. 첫 체크섬 링크는 https://data.nist.gov/od/ds/6EF435207EF17114E0532457068155831934/20170418.zip.sha256 ; 데이터 landing https://data.nist.gov/od/id/6EF435207EF17114E0532457068155831934 . 이번 직접 열기는 실패했으며 총 압축 크기 및 ZIP 내부 파일명은 not found.
- 라이선스: 카탈로그에 https://www.nist.gov/open/license 명시. NIST 비-SRD 데이터 사용·변경·재배포 정책에 따라 NIST 출처 표기 및 수정 고지, 무보증 조건을 유지한다. 해외 저작권/제3자 데이터 조건은 개별 확인.
- 조건: 레일 열화 15단계, 속도 0.02/0.1/0.5 m/s, 이동 322 mm. 각 단계에서 양방향 50회 IMU 운동 데이터와 동시 모터 엔코더; 이후 별도의 양방향 레이저 기준 계측 10회, 1~321 mm의 1 mm 간격 위치. 속도별·방향별 정확한 반복 수 배정은 원시 파일에서 재확인해야 하며 50×3×2회라고 임의 곱하지 않는다. https://catalog.data.gov/dataset/linear-axis-testbed-rail-degradation-experiment-01 .
- 불확도 및 그림: 2017 논문 §2, Fig. 2 시험대, Table 1 IMU 사양, Figs. 4–5 마모 위치와 깊이. 0.32 m 이동의 레이저 직진도 표준불확도 0.7 µm, 각도 3.0 µrad. 마이크로미터 1 µm 계측 불확도에 더해 고정구·열 차이의 미평가 성분이 존재. **이 수치를 이동 방향의 종점 위치 불확도로 사용하지 않는다.** 종점 좌표에 대한 교정 불확도는 not found. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=924157 .
- 저자의 명시적 결함: 마모 깊이 측정의 stage 5는 고정구 설치의 인적 오류로 추정된 이상 표본(§2). 삭제 여부를 평가 결과에 맞춰 선택하지 말고 이 표본을 표시한 민감도 결과를 함께 기록한다. 인위적으로 연마한 열화는 자연 발생 마모와 같은 분포라고 할 수 없다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=924157 .
- 활용: 비등간격 엔코더 재표본화, 가속/정지 이벤트 계측의 견고성, 반복 위치별 오차맵, 정상과 열화 조건의 모델 이탈 표시. 레이저는 운동 데이터 이후 별도 계측되었으므로 동시 팔레트/구동면 시간열이라고 주장하지 않는다. 해당 자료의 반복 기준 위치가 실제 고정된 정지 상태를 의미하는지, 명령 이력과 매번 짝지어지는지는 파일 검토 필요. 자유 팔레트 반복 정지 물리 검증 불가.

### A05 — 정·동마찰 UMT 원시 데이터 및 접촉 형상 반례

John Hale (2019), Rubber Friction Data from Universal Mechanical Tester (UMT), Mendeley Data v1, https://doi.org/10.17632/7f352cdykf.1 ; 관련 논문 John Hale, Roger Lewis, Matt J. Carré (2020), Rubber friction and the effect of shape, Tribology International 141, 105911, https://doi.org/10.1016/j.triboint.2019.105911 .

- 입수/권리: https://data.mendeley.com/datasets/7f352cdykf/1 의 Download All. CompleteData_RFES_Hale Excel 요약과 RawData UMT 원시파일. 데이터 CC BY 4.0. 공개 논문 저자 원고 자체는 CC BY-NC-ND 4.0으로 데이터 라이선스와 다르다. https://eprints.whiterose.ac.uk/id/eprint/150426/ . 데이터 ZIP 총 크기·파일 수: not found.
- 실험 조건: 논문 §2.3 UMT(CETR-UMT2), 건조 거친 표면, 세 고무 형상, 주요 마찰 시험에서 10 N, 명목 압력 0.1 MPa, 30 mm 활주, 조건당 3–5회, 속도 0.5 및 10 mm/s. Fig. 6 마찰 시간열의 초기 극대값과 후속 평균 정의; Figs. 7–9 조건별 값과 반복의 표준편차. https://eprints.whiterose.ac.uk/150426/1/Trib%20Int%202019%20Rubber%20Friction%20ARC.pdf .
- 공개 수치: §3에서 평균 동마찰계수는 0.5 mm/s 조건 0.77, 10 mm/s 조건 0.83. 평균 정마찰계수는 본문에 0.86과 0.95로 기술되어 있으나 같은 문장의 저속값 0.05 mm/s가 §2.3 및 Fig. 7 캡션의 0.5 mm/s와 불일치한다. 따라서 정마찰 수치를 특정 저속 조건과 확정 연결하지 않으며 RawData와 실험 프로토콜 대조 전 계수표에 넣지 않는다. 동마찰 0.77–0.83은 두 조건 평균의 범위이지 반복 전체의 최소/최대, 95% 구간 또는 팔레트 계수 범위가 아니다. https://doi.org/10.1016/j.triboint.2019.105911 ; 위 공개 원고 §3.
- 알려진 한계: 동일 고무 등급, 같은 공칭 접촉 면적에서도 동마찰은 형상과 속도에 따라 달라진다. 형상별 상수 마찰 모델의 검증/반증에 유용하다. 논문은 모든 고무 등급으로의 일반화에 추가 시험이 필요하다고 명시한다. 시험 장비 힘 센서의 전체 교정 불확도: not found. 오차막대는 반복 SD이지 교정 불확도라고 부르면 안 된다.
- 활용: 원시 F_t,F_n 또는 기록된 CoF로 μ_s/μ_k 추출 알고리즘을 검증하고 동일 재질이라도 형상별 계수 분리가 필요한지 점검. 정지 위치 및 사이클시간, 산업 팔레트 하중 범위에 대한 검증은 불가.

### A06 — 강재/고무 오염 접촉 CSV

Bilel Jebali, Manuela Gennesseaux, Malal Kane (2025), Dataset on contaminated steel/rubber contact: Effect of surface texture on friction coefficient, Zenodo v1, https://zenodo.org/records/14959103 ; 관련 연구 원고 https://ssrn.com/abstract=5047142 (해당 레코드가 연결한 연구, 정식 출판 권호 not found).

- 입수: COF_measurements_pin_on_disk.zip(12.6 MB), Surface_texture_parameters_ISO25178.zip(9.2 MB), 합계 21.8 MB, MD5 제공. CSV 형태. 데이터 라이선스는 공개 레코드 Rights 항목의 값이 확인 가능한 렌더링에서 생략되어 not found. Open 표시만으로 CC BY라고 추정하지 않는다. https://zenodo.org/records/14959103 .
- 측정 조건: 상온, 강재 표면 네 종류(쇼트피닝/홈 가공), pin-on-disc 60 rpm, 법선력 24 N, 시험당 420 s. 마찰계수·수직하중·마찰력·수직 변위 기록. 표면 측정 후 3.47 µm 간격 재표본화. 반경 및 실제 접촉 선속도 범위, 힘 센서의 불확도, 개별 μ 수치 범위: not found. rpm을 팔레트 선속도 m/s와 직접 비교하지 않는다.
- 원시 위치: COF_measurements_pin_on_disk.zip; 표면 데이터는 별도 ZIP. 원본 설명에 표면 계측의 일부 결측점 보간 및 평면 보정이 명시되어 있다. 이는 처리된 텍스처가 완전한 원시 계측이 아니라는 제한이다. https://zenodo.org/records/14959103 .
- 활용: 오염 상태에서 마찰과 표면 형상의 관계, 일정 법선력에서 F_t/F_n 계산 검증, 마찰력의 시간 변화 모델. 정마찰의 초기 극대치 또는 정지 반복이 실제 파일에 적합하게 존재하는지는 not found. 시험 형상과 회전 접촉이 다르므로 팔레트 μ, 제동거리와 사이클시간으로 직접 변환 금지.

### A07 — 실제 팔레트 활동 인식용 SPARL

Sven Franke et al. (2024), Sensor-based Pallet Activity Recognition in Logistics (SPARL Version 2), Zenodo, https://zenodo.org/records/13318882 ; 관련 논문 Franke et al., 2024, Logistics Journal: Proceedings No. 20, Data-driven, sensor-based taxonomy for environmental life cycle assessment of pallets, https://doi.org/10.2195/lj_proc_franke_en_202410_01 .

- 입수: v2 전체 19.9 GB, 3개 시나리오 20개 기록. 가벼운 시작 자료는 MetaMotionS_raw_data.zip(4.9 MB), MSR_145_raw_data.zip(2.1 MB), Protocol_SPARLv2.pdf(46.7 kB), Video_Frames_annotated.zip(38.1 kB). Kistler_KiDaQ_5512A_5kHz.zip(344.6 MB), 100kHz 원시판(2.7 GB), 영상 Video_recordings.zip(15.0 GB). 분석 R 코드 링크 https://github.com/bommert/WGTL24 . 데이터와 코드의 정확한 라이선스 문구는 not found; 재배포 전 별도 확인.
- 센서: MSR145 50 Hz, MetaMotionS 100 Hz, KiDaQ 100 kHz 및 5/20 kHz 다운샘플, PX4FMU 가속도계/자이로 1000 Hz. 영상은 사람이 프레임별 주석. 각 센서 시간 동기화·캘리브레이션의 수치 불확도 및 주석자 간 일치도: not found. https://zenodo.org/records/13318882 .
- 활용: 실제 팔레트 관측에서 활동 시작/이동/정지 같은 이벤트 검출 후보를 시험하고 센서별 시간 분해능의 영향 측정. 20개 녹화 중 동일 팔레트의 일부 프레임을 학습과 시험에 나누지 말고 전체 녹화/시나리오 단위로 분리한다.
- 제한: 주석된 활동 시각은 교정된 외부 mm 위치가 아니다. 영상 존재만으로 1차원 거리나 정지 오차가 정확히 알려졌다고 볼 수 없다. 직선 동력 컨베이어 구간 여부·하중·목표좌표·제동입력·반복 종점 좌표가 완전하게 제공되는지 확인할 수 없어 not found. 직접 물리 검증에서는 제외하고 관측기 검증만 허용.
- 추가 버전: SPARL3(2026) 실제 창고 4개 실험과 5.4 GB 배포, https://zenodo.org/records/16636916 . 운영 환경의 외부 도메인 이벤트 검증 후보이나 여기서도 직선 목표 정지의 독립 mm 좌표 및 명령 not found. 권리 문구 not found, 원시 ZIP 내부 미확인.

### A08 — 반복 정지 오차 스키마를 위한 NIST 로봇 자료

NIST, Degradation Measurement of Robot Arm Position Accuracy, 데이터 갱신 2018-09-07, 카탈로그 공개 2019-09-23, https://catalog.data.gov/dataset/degradation-measurement-of-robot-arm-position-accuracy ; https://www.nist.gov/el/intelligent-systems-division-73500/degradation-measurement-robot-arm-position-accuracy . 카탈로그 연결 관련 논문 DOI https://doi.org/10.1016/j.jmsy.2018.04.004 (저자/권호 직접 확인 not found).

- 입수: 카탈로그 DOI access 및 기관 원문. 제어 변수의 헤더 UR5TestResult_header.xlsx. 전체 용량, 개별 반복 수, 파일 목록 전체: not found. 라이선스 NIST 정책 https://www.nist.gov/open/license .
- 실험: UR5가 사전 지정된 여러 위치에 접근하고 정지하며, 온도·탑재량·속도 조건을 변화. 독립 7-D 계측 시스템 TCP(x,y,z)와 명목 운동학으로 계산된 좌표 차이가 기록된다. 채널에 관절 위치/속도/전류/온도 포함. 외부 위치 측정 시스템의 수치 불확도·종점 원시표의 정확한 열명 not found. https://catalog.data.gov/dataset/degradation-measurement-of-robot-arm-position-accuracy .
- 활용: 정지 오차와 조건을 함께 관리하는 테스트 스키마, 기준계 일치와 전체 조건 단위 홀드아웃. 로봇의 3차원 TCP 오차를 직선 팔레트 진행축 오차로 그대로 쓸 수 없으며 자유 팔레트의 slip/제동 계수 식별에는 부적합. 결측/반복성 결함은 원시 자료 미확인으로 not found.

## 4. (c) 공개 계수와 운영 창의 정리

여기서 찾은 수치는 **측정된 유사 장치의 조건**이지 우리 시뮬레이터의 default가 아니다. 상이한 접촉 재질 및 장치에서 얻은 범위를 하나로 합쳐 μ_min~μ_max로 등록하지 않는다.

| 대상·계수 | 실제 공개 수치 또는 조건 | 해석/실패 경계 | 출처 |
|---|---|---|---|
| 고무/건조 거친 면 동마찰 μ_k | 조건 평균 0.77, 0.83; 속도 0.5, 10 mm/s; 주요 시험 법선력 10 N | 다른 형상/속도/고무 등급에는 상수 전용 금지 | https://doi.org/10.1016/j.triboint.2019.105911 |
| 동일 고무 정마찰 μ_s | 본문 평균 0.86, 0.95; 저속 조건 본문과 방법 불일치 | 데이터 대조 전 속도별 보정에 사용 금지 | https://eprints.whiterose.ac.uk/150426/1/Trib%20Int%202019%20Rubber%20Friction%20ARC.pdf |
| 오염 강재/고무 | 24 N, 60 rpm, 420 s, 네 종류 표면; μ 범위 not found | 회전 접촉, 반경/속도 및 실제 접촉 상대조건 없으면 이송 적용 불가 | https://zenodo.org/records/14959103 |
| 볼스크루 축 운전 창 | 400 kg 테이블, 유효 0.72 m, 7구간 V 최대 0.3/0.7 m/s | 해당 장치 및 제어기에 국한. 직접 μ, 제동시간 τ not found | https://doi.org/10.1016/j.conengprac.2023.105607 ; https://doi.org/10.18419/DARUS-3252 |
| NIST 직선축 | 0.02/0.1/0.5 m/s, 0.322 m, 15 열화 단계 | 인공 레일 열화, 동시 외부 종점 검증 자료와 구분 | https://doi.org/10.18434/T4/1502585 |
| SPARL 센서 시간 분해능 | 명목 50/100/1000 Hz 및 KiDaQ 100 kHz | 활동 식별용이며 위치 정확도 계수 아님 | https://zenodo.org/records/13318882 |
| 실제 자유 팔레트 접촉의 μ_s,μ_k, 지연 τ, 상대속도 s와 정지 오차 분포 | not found | 같은 팔레트·벨트 쌍에서 측정 전 미검증 | 기존 M118 및 위 신규 자료의 범위 비교 |

계수 추출 계약(제안): 법선력 F_n(t)>0인 구간에서 μ(t)=|F_t(t)|/F_n(t). 독립 반복 j의 정마찰은 최초 거시 슬라이딩 전 피크를 μ_s,j로, 정속 안정 구간의 시간 가중 평균을 μ_k,j로 정의한다. 비등간격 시계이면

$$\bar\mu_{k,j}=\frac{\sum_{i\in K_j}\mu_i\Delta t_i}{\sum_{i\in K_j}\Delta t_i}.$$

K_j는 사전 정의된 안정 활주 구간, 분모는 해당 구간 시간[s]. 반복 평균은 각 시험 j를 동등 가중하여 계산하고 전체 시계열 샘플을 독립 반복으로 세지 않는다. 측정 F_t,F_n의 표준불확도 u_t,u_n[N] 및 공분산 cov(F_t,F_n)[N²]을 확보하면, 양의 힘 크기에 대해 1차 전파로

$$u_\mu^2\approx (u_t/F_n)^2+(F_tu_n/F_n^2)^2-2F_t\,\mathrm{cov}(F_t,F_n)/F_n^3.$$

이는 미분에 의한 전파식이며 F_n이 0에 가까운 경우에는 사용할 수 없다. F_t는 양의 크기로 정의했을 때의 식이다. A05의 피크·평균 정의 및 원시 데이터 근거: https://doi.org/10.17632/7f352cdykf.1 ; 불확도 원칙 https://physics.nist.gov/cuu/Uncertainty/typeb.html .

**운영 창 밖 실패 판정(제안):** 접촉 재질/표면 상태/법선력/실제 상대 속도/온습도/형상/구동 방식이 실측 보정 창에 없거나 외부 위치와 구동 위치를 구분할 수 없다면 정확도 claim을 out_of_domain/unknown으로 내린다. 저크·탄성·충격·롤러 이산 접촉이 관찰되면 단순 1D 상수 가속/마찰을 비교군으로만 사용한다. μ의 형상 의존성 근거 https://doi.org/10.1016/j.triboint.2019.105911 ; 유연 구조 근거 https://doi.org/10.18419/DARUS-6114 ; 실제 열화 근거 https://doi.org/10.18434/T4/1502585 . 보편적인 전환 임계값: not found.

## 5. 오픈소스·벤치마크·재현 환경

### C01 — Ruckig: 운동 프로파일 정답 대조 도구

Lars Berscheid, Torsten Kröger (2021), Jerk-limited Real-time Trajectory Generation with Arbitrary Target States, Robotics: Science and Systems XVII, https://www.roboticsproceedings.org/rss17/p015.html ; DOI https://doi.org/10.15607/RSS.2021.XVII.015 .

- 입수: https://github.com/pantor/ruckig ; Python 패키지 https://pypi.org/project/ruckig/ ; 소스 내 examples/, test/, include/ruckig/, src/. MIT 라이선스(Community). 패키지 및 소스 압축의 정확한 크기 not found. 논문에서 10억 개 이상 무작위 궤적의 시험을 보고했고, 공개 README는 현재 50억 개 이상 궤적을 시험한다고 기술한다. 두 수치는 시점이 다른 저자 주장이고 다운로드되는 실측 표본 수가 아니다. https://github.com/pantor/ruckig ; https://www.roboticsproceedings.org/rss17/p015.html .
- 검증 항목: x/v/a 초기값과 목표, V/A/J 한계에서 목표 도달 시간·경계 조건·연속 구간을 교차 비교. 저크를 매우 크게 설정하는 경우에도 유한 저크 해가 가속도 불연속의 정확한 해와 같다고 단정하지 않는다. 대조 시 동일 제약을 부여한다.
- 개발자 명시 수치: README 수치 시험 오차 목표 종점 위치/속도 절대 1e-8, 가속도 1e-10, 운동학 제한 1e-12, 제약 입력 1e9 미만 권고, 최대 지원 운동 지속 시간 7e3(일관 단위 기준). 물리 실측 오차가 아닌 알고리즘 숫자 범위. https://github.com/pantor/ruckig ; https://docs.ruckig.com/background.html .
- 결함: 공식 벤치마크 문서는 Community 버전에 수치 안정성과 견고성 문제가 남아 있다고 밝힌다. Pro 제품과 무료 Community를 동일 기능·검증 범위로 가정 금지. 벤치마크의 Apple M1 평균 계산 시간 1 µs/자유도 미만은 저자의 환경에서 측정한 소프트웨어 성능, 팔레트 이송시간이나 우리 TS 엔진에서의 실제 측정값이 아니다. https://docs.ruckig.com/benchmark.html .
- 결론: 한 축의 저크 포함 명령 궤적을 검증하는 oracle 후보. 마찰·모터 추종·센서·실제 정지 오차 검증은 불가. 배포 시 확정 tag/SHA, CI 로그와 입력 시드 보존.

### C02 — Modelica Standard Library: 마찰·접촉 사건의 참조 해

Modelica Association and contributors, Modelica Standard Library, 공개 저장소 https://github.com/modelica/ModelicaStandardLibrary ; 라이선스 https://github.com/modelica/ModelicaStandardLibrary/blob/master/LICENSE (BSD 3-Clause). MSL v4.0.0의 공식 문서에는 1417개 구성요소/블록, 512개 예제, 1219개 함수가 명시되어 있다. 이는 라이브러리 전체 규모이며 관련 실측 표본 수가 아니다. https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.html . 최신 버전 추정 대신 기존 엔진의 설치 버전과 태그를 고정한다.

| 컴포넌트 또는 예제 | 용도 | 확인할 함정 |
|---|---|---|
| Translational.Components.Mass, Damper, SpringDamper | 질량·탄성 및 감쇠 | 팔레트와 벨트의 실측 계수 필요 |
| Translational.Components.SupportFriction | 표 기반 속도 마찰, 붙음/슬립 사건 | 고정 법선력·방향 대칭 가정, 표 밖 선형 외삽 |
| Translational.Components.MassWithStopAndFriction | Stribeck 근사 및 경계 정지 | 문서의 강체 정지 수치 수렴 문제 주의 |
| Translational.Components.ElastoGap | 접촉 간극 및 탄성 감쇠 | 실제 장치의 스토퍼 강성/감쇠가 없으면 시나리오 전용 |
| Translational.Examples.Friction | MassWithStopAndFriction 대 Mass+SupportFriction 비교 | 물리적 실험 결과가 아닌 동일 가정 모델 간 참조 |
| GeneralForceToPositionAdaptor / GeneralPositionToForceAdaptor | FMU 연결의 입출력 구성 참고 | 어떤 부분에서 위치/힘 상태를 소유하는지 별도 계약 필요 |

출처: https://doc.modelica.org/om/Modelica.Mechanics.Translational.Components.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SupportFriction.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Examples.Friction.html .

공식 Friction 예제 설명은 두 마찰 구현의 결과가 같아야 한다고 기술하고, hard stop의 reinit 접근에서 수렴 문제가 생길 수 있으므로 ElastoGap 예제를 제안한다. 이것은 공개적으로 문서화된 수치적 결함/한계다. 우리 FMU나 TS 어댑터에서 실제로 재현한 바는 없다. 또한 기본 SupportFriction은 하우징에 대한 상대 운동 모델이므로 가속 중인 벨트 위 접촉 모델을 그대로 동일한 것으로 보지 말고, 상대좌표 및 힘 평형을 맞춰야 한다. 설치된 OpenModelica에서 두 모델을 동일 초기값, 계수, 시간으로 실행한 후 허용차와 이벤트 전환을 기록하자는 권고이다.

### C03 — WPILib의 가속 제한 기준 구현

WPILib 프로젝트 공식 문서 Trapezoidal Motion Profiles: https://docs.wpilib.org/en/latest/docs/software/advanced-controls/controllers/trapezoidal-profiles.html ; 소스 저장소 https://github.com/wpilibsuite/allwpilib . 제약(최대속도와 최대가속도), State(위치/속도), 시간에 대한 프로파일 평가를 대조할 수 있는 공개 도구. 공식 문서는 C++/Java/Python 구현 사용을 설명하고 단독 프로파일과 피드백 제어기의 역할을 분리한다.

소스 저장소의 이번 조회에서는 정확한 LICENSE 문구, 테스트 파일 경로, 파일/배포 크기 및 버전별 알려진 결함 목록을 확보하지 못했으므로 각각 not found. 코드 복사 전 해당 태그 라이선스를 검사한다. 실제 팔레트 계측은 포함되지 않으므로 사다리꼴/삼각형 궤적, L=0, 구간 전환, 이산 샘플링 위치를 검증하는 참고 구현만 된다. 비대칭 A,D를 단일 최대 가속도 API와 비교할 경우 A=D인 공통 조건에서만 비교한다. 제동 지연과 자유 팔레트 마찰은 별도 시험한다.

### 5.1 경쟁·벤치마크·제외 자료

| 검색 결과 | 판정과 이유 | URL |
|---|---|---|
| Ruckig 논문 및 공식 성능 벤치마크 | 수치 궤적 생성기의 시간 및 정확성 기준, 독립적인 물리 계측 경쟁은 아님 | https://www.roboticsproceedings.org/rss17/p015.html ; https://docs.ruckig.com/benchmark.html |
| GAMHE 5.0 pilot conveyor | 기존 M118에서도 제외한 자료. 레코드상 2027-04-07까지 embargo, 90,112개의 1초 특징 행, 원시 신호 미포함. 공개된 원시 정지 궤적으로 채택 불가. 재배포 권리 확인 not found | https://zenodo.org/records/23320044 |
| State-Dependent Ball-Screw Positioning Error Dataset | 기존 M118의 embargo 후보. 개발 10,000개 action 및 홀드아웃 1,500개 action과 ISO 계측 42개 곡선이라는 설명은 매력적이지만 실제 파일 공개 전 검증군으로 등록하지 않음. 원시 파일 용량/열람 not found | https://zenodo.org/records/22768583 |
| Conveyor-Start-Stop-Transient-Response-Simulation-Dataset | 데이터 카드의 공개 샘플 3행, 합성 벨트 속도/장력 시계열. 실제 팔레트의 독립 정지 위치가 아니다. 전체 데이터 접근 권리/라이선스 not found | https://huggingface.co/datasets/materials-industrial-ai/Conveyor-Start-Stop-Transient-Response-Simulation-Dataset/blob/main/README.md |
| 실제 팔레트 정지오차 및 사이클타임을 동일 표준 입출력으로 채점하는 공개 대회, 리더보드, 물리 실험 인스턴스 모음 | not found | 관련 탐색 결과의 범위: https://doi.org/10.18419/DARUS-3252 ; https://zenodo.org/records/13318882 ; https://docs.ruckig.com/benchmark.html |

대규모 합성 데이터와 알고리즘 난수 시험은 구현 범위에는 도움되지만 물리 정확도를 높여 주는 독립 계측이 아니다. 위 표의 배제 판정은 이번 사용 목적을 기준으로 한 것이다.

## 6. (e) 홀드아웃 검증 패키지 명세

### 6.1 수치 검증 H-NUM — 데이터가 필요 없는 독립 계산 예제

다음은 이 보고서가 직접 정의한 인공 케이스이며 실측값이 아니다. 기존 M118과 다른 파라미터로 코드의 해를 검산한다. 근거 식은 §2, WPILib 및 Ruckig 공식 자료.

| 인스턴스 | 입력 | 기대 관측량(직접 계산) |
|---|---|---|
| NUM-A 정속 포함 | L=0.80 m, V=0.40 m/s, A=0.80 m/s², D=0.40 m/s² | L_c=0.30 m, t_a=0.50 s, t_c=1.25 s, t_d=1.00 s, T=2.75 s, x_end=0.80 m |
| NUM-B 짧은 이동 | L=0.12 m, V,A,D는 NUM-A와 동일 | v_peak≈0.252982 m/s, T≈0.948683 s, 정속 구간 없음 |
| NUM-C 트리거 지연 | x_trigger=0.70 m, x_target=0.78 m, v_t=0.30 m/s, τ=0.02 s, D_p=0.60 m/s² | 제동 포함 이동 0.081 m, x_stop=0.781 m, e_stop=+1 mm |
| NUM-D 사건 분할 | NUM-A를 h=0.037 s와 h=0.011 s에서 각각 시작 | 사건을 정확히 나누면 두 실행의 T와 종점이 해석값과 동일(부동소수점 허용치 내) |
| NUM-E 질량/접촉 한계 | 서로 다른 질량에 F_r=0, 같은 N=mg, 같은 μ_s의 인공값을 적용 | 동일한 a_b에 붙음 임계 |a_b|<=μ_s g; 질량만 변화시 임계가 변하지 않는지 검사 |
| NUM-F 역슬립 | 구동면의 v_b가 팔레트 v_p보다 낮아지는 감속 입력 | F_c<0, s<0(v_b>0), E_f>=0; 사건에서 상대속도 부호 판정 |

NUM-D 수치 허용치 예: 해석 계산과 1e-8 m, 1e-8 s 이내, 부동소수점 double이라는 가정에서의 내부 회귀 기준으로 사전에 설정. 실제 팔레트 정확도와 별도다. NUM-C의 1 mm는 식에서 계산한 인공 결과로 장비의 실측 정지오차를 뜻하지 않는다. C01의 저크 유한 모델은 별도의 유한 J 명령 인스턴스를 생성하여 비교. 출처: https://docs.wpilib.org/en/latest/docs/software/advanced-controls/controllers/trapezoidal-profiles.html ; https://docs.ruckig.com/background.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SupportFriction.html .

### 6.2 공개 물리 하위모델 홀드아웃 H-SERVO — A01

이 시험은 **실제 볼스크루 서보 축 하위 모델**에 한정한다. A01에는 별도 식별과 검증 폴더가 존재하므로, 다음 사용법은 기존의 일반 2D 엔코더 자료와 달리 입력 조건을 분리할 수 있는 보완이다. 원문 https://doi.org/10.18419/DARUS-3252 .

| 항목 | 사전 고정 제안 |
|---|---|
| 학습/식별군 | Identification/ImpulseResponse, VelocitySweeps와 사전 선택한 300 mm/s 7구간 운전의 전체 파일. A02의 마찰 저항은 시험대 ID 확인 후 선택적으로 사용 |
| 최종 홀드아웃 | Validation/TimeDomain/tracking_7PhaseProfile 중 700 mm/s 조건의 전 파일, 파일명 오름차순; 어떤 제어기를 사용할지 control_parameters.txt의 공통 설정으로 선택하고 동일 설정의 파일을 전부 포함 |
| 입력 이력 | traj_KGT의 t, x_ref,v_ref,a_ref,j_ref; 명령 시작 및 종료 신호; 명시 제어기 설정, 400 kg 질량(해당 시험대가 맞는 경우), 가용한 사전 보정값; 외란 명령이 있다면 F_des_LDD. 시간축과 초기상태는 개발 규칙으로 고정 |
| 금지 입력 | 홀드아웃 e_x_T, v_meas_table, x_hat 및 부하 측 실측 궤적은 사전 예측 시 미사용. x_meas_motor는 재생 모델에서만 입력 가능, 선행 예측 모델과 분리 |
| 예측량 | x_hat_load(t) [m], v_hat_load(t) [m/s], e_hat_tracking(t) [mm], 이동/안정 시간 [s], 정지 구간이 확보될 경우에만 e_hat_stop [mm] |
| 실제 비교량 | e_x_T 또는 선형 스케일의 실제 위치 채널; 오차 부호는 Readme/parameters에서 확인. moving flag는 실제 물리 정지와 별도 비교. 부하 실측 위치가 계획−오차로 재구성 가능하더라도 부호·좌표계 검증이 선행 |
| 미확보 | 실제 정지 유지구간, 개별 정확한 샘플 수와 계측 불확도, 700 mm/s 파일 목록, 실제 예측 수치 not found. 따라서 홀드아웃 합격 주장 없음 |

식별군과 검증군의 속도 구분은 이 보고서의 사전 제안이며 원 저자의 train/test 분할을 그대로 인용한 것이 아니다. 700 mm/s는 외삽 도전이므로 실패해도 해당 조건에서만 실패로 기록하고 300 mm/s 결과와 평균해 숨기지 않는다. 동일 원시 데이터의 앞뒤 샘플을 무작위로 섞지 않는다. 파일명이 예상과 다를 경우 목록 확인 후 입력 규칙을 재등록한 뒤 결과 봉인을 해제한다.

### 6.3 공개 두 번째 검증 H-COMPLIANCE — A03

A03의 01_sysid_freq로 동특성을 식별하고 02_single_axis_tracking 중 **선형축** 전체 파일을 최종 검증군으로 고정하는 계획. 04_robustness_test는 별도 외삽 평가. 입력 t[s], v_d[m/s], x_d[m], 모터 토크 또는 x_m[m](재생 모드 한정); 홀드아웃 x_l[m]은 출력으로만 사용한다. 독립 결과로 Δx=x_m−x_l[m]와 추종오차 x_l−x_d[m]를 각각 계산한다. 1 kHz 샘플링의 시간 이력으로 예측한다. 구간이 실제 정지 유지에 도달했다면 마지막 안정 구간 종점 잔차를 mm로 채점한다. 도달하지 않은 시간열은 정지 평가 분모에서 제외하고 미평가 수를 명시한다. 실제 파일의 stop 여부 및 계측 불확도는 not found. https://doi.org/10.18419/DARUS-6114 .

### 6.4 실제 자유 팔레트 최종 홀드아웃 H-PALLET (공개 자료의 공백을 메우는 실험)

이는 외부 자료로 대체할 수 없는 우리 장비 실험 제안이다. 공장 담당자가 실제 정격과 후속 공정 허용오차를 먼저 승인해야 한다. 아래 입력 숫자는 실험 설계의 예시값이지 문헌 보증값이 아니다.

- 개발군: 실제 사용할 접촉쌍 두 종류 또는 한 종류의 명시된 상태, 낮은/높은 총질량과 속도, 짧은/긴 경로를 별도 반복. 견인력 시험 및 외부 위치 기준 교정을 먼저 완료.
- 보류군 예시: 개발군에 없었던 팔레트 ID, 총질량 12 kg, L=0.90 m, V=0.30 m/s, A=0.45 m/s², D=0.50 m/s²; 다른 접촉쌍이 아닌 동일 재질·오염 상태 범위 안에서 실행. 짧은 별도 L=0.10 m 삼각형 시험을 추가. 예시 반복 30회/조건. 실제 정격 초과 시 실행 금지.
- 입력 이력: 명령 시작 시각, V/A/D/J, 목표 위치, 센서 실제 설치 좌표, PLC scan 시각 및 정지 명령, 개발군에서 사전 식별한 μ_s,μ_k 또는 f_pos, F_r, 구동 응답, τ 및 측정된 q. 선행 예측에서는 외부 실측 x_p와 실제 정지시각을 주지 않는다. 재생 검증은 별도 기록된 v_b(t)만 입력으로 사용할 수 있다.
- 출력: 실제 구동 표면 및 팔레트의 위치/속도 이력, 상대변위, 제동 개시 시간, T_motion/T_cycle, e_stop, e_over, 실패 상태 및 인계 여부. 전력 실측이 있다면 E_el[J/시도]는 별도 검증. 예측값 및 계수 해시를 관측 결과의 봉인을 풀기 전에 저장한다.
- 재현성: 외부 교정값, 기준점 사진/좌표, 하중, 접촉재 상태, 로그 동기화, raw file hashes, 소프트웨어 버전 및 시험순서를 포함. 실제 자유 팔레트 정지 위치 원시 자료와 실제 예측 결과는 현재 not found.
- 위 계획의 근거는 A05/A06 접촉 조건 의존성, A01/A03 명령과 부하 구분, A04 기준 계측 및 반복 구조이다. https://doi.org/10.17632/7f352cdykf.1 ; https://zenodo.org/records/14959103 ; https://doi.org/10.18419/DARUS-3252 ; https://doi.org/10.18419/DARUS-6114 ; https://doi.org/10.18434/T4/1502585 .

### 6.5 오차 단위와 사전 합격 규칙

j는 독립적으로 시작된 시도, n은 실제 관측과 예측이 모두 있는 유효 짝, N_start는 시작된 전체 시도. r_x,j=1000(x_hat_stop,j−x_obs_stop,j)[mm], r_T,j=T_hat_j−T_obs,j[s]. 계획 위치에 대한 실제 오차 e_stop와 모델 잔차 r_x를 혼동하지 않는다.

$$\operatorname{Bias}_x=\sum_jr_{x,j}/n,\quad
\operatorname{MAE}_x=\sum_j|r_{x,j}|/n,\quad
\operatorname{RMSE}_x=\sqrt{\sum_jr_{x,j}^2/n}.$$

동일 정의로 r_T에 적용하면 s이다. 시계열의 비등간격 오차는

$$\operatorname{RMSE}_{x,\rm trace}
=1000\sqrt{\frac{\sum_i (\hat x(t_i)-x_{\rm obs}(t_i))^2\Delta t_i}{\sum_i\Delta t_i}}\ \mathrm{mm}.$$

분모는 관측 구간의 전체 시간[s], 각 시도별 계산 후 시험별 동등 가중을 기본으로 한다. 정지 반복의 표본표준편차 S_e=√(Σ(e_j−mean e)²/(n−1))[mm], 평균 오차·분포와 구분한다. 상대오차는 T_obs>0에서 100|r_T|/T_obs[%]로만 쓴다. 목표 정지 오차가 0이면 정지오차를 그 값으로 나누지 않는다. 실패율=N_failed/N_start, 정상 완료율=N_completed/N_start; 타임아웃과 충돌 및 이송 실패도 분모에 남긴다. 관측 결측률을 별도 보고. 모두 이 보고서의 계산 정의다.

허용치는 공개 자료의 시험 결과를 보고 조절하지 않는다. 사전에 공정 인계 공차와 사용 목적에 의해 모델오차 예산 ε_x[mm], ε_T[s]을 승인하고 외부 계측기의 불확도 예산을 할당한다. NIST 계측 원칙 https://physics.nist.gov/cuu/Uncertainty/typeb.html ; 사전 사용 목적에 따른 V&V 기준 참고 https://standards.nasa.gov/node/263 .

예를 들어 공정 공차 ±4 mm, 모델 오차 배정 1 mm, 실제 관측 확장불확도 U_x=0.25 mm 이하라는 계약을 가정하면 개별 위치 잔차의 보수적 판정 |r_x|+U_x<=1 mm. 시간 예산 0.04 s, U_T=0.004 s라면 |r_T|+U_T<=0.04 s. 이 숫자는 계산 예시이며 대상 장비의 기준은 not found. 실제 승인 공차, U, 표본 수, 신뢰수준이 없으면 '계산됨'과 '합격'을 분리한다. 계측 불확도가 너무 큰 자료에서는 정지 오차 합격을 판정할 수 없다. 전체 반복의 최대 절대 잔차, 평균과 SD, 실패율을 별도 보고한다. NIST의 직진도 불확도를 종점 위치 불확도로 대신 넣지 않는다.

## 7. 연구 라이브러리와 공통 물리 엔진에 넣는 방법

### 7.1 공개 자산 등록 상태를 세분화

다음은 우리 데이터 manifest 제안이며 이 보고서에서 실제 저장소를 변경한 코드가 아니다.

~~~yaml
evidence_id: M118-A01
artifact_type: physical_submodel_dataset
source_url: https://doi.org/10.18419/DARUS-3252
source_version: "1.0"
license: CC-BY-4.0
retrieval_status: metadata_verified_only
download_sha256: null
raw_channels:
  - {name: traj_KGT, role: input_command}
  - {name: e_x_T, role: sealed_observation}
  - {name: x_meas_motor, role: replay_input_only}
split:
  development: Identification
  holdout: Validation/TimeDomain/tracking_7PhaseProfile
  holdout_condition: "700 mm/s"
calibrated_domain: null
measurement_uncertainty: null
evidence_scope: servo_axis_tracking_not_free_pallet
validation_status: not_run
~~~

자료를 다운로드한 뒤에는 원본 버전/권리/원시 파일 SHA-256, 파서 버전, 단위 매핑, 실험 ID·분할, 교정 불확도와 누락을 같이 저장한다. 원본 입력과 결과의 열 역할을 고정하고 변환된 CSV를 따로 보존한다. 데이터 권리가 not found이면 프로젝트 안에 원본을 재배포하기 전에 확인한다. 소프트웨어 코드와 데이터 라이선스 및 논문 원고 라이선스는 각각 독립적으로 확인한다(A05가 예이다). 출처: https://doi.org/10.18419/DARUS-3252 ; https://data.mendeley.com/datasets/7f352cdykf/1 ; https://eprints.whiterose.ac.uk/id/eprint/150426/ .

### 7.2 실행 순서와 채택 게이트

| 게이트 | 실행할 것 | 허용하는 결론 |
|---|---|---|
| G0 | C03/해석 해 및 C01 저크 한계 테스트; L=0, 임계거리, 사건 분할 | 명령 궤적 계산의 수치 검증 |
| G1 | C02 마찰 예제와 동일 힘/속도/이벤트, 저장-복원 후 일치 검사 | 수치 상태 전환 및 모델 구현의 일관성 |
| G2 | A05/A06 마찰 원시 시험에서 동일 조건의 계수 추출, 조건별 홀드아웃 | 유사 접촉에서 계산/식별 방법 검증 |
| G3 | A01/A03 서보 추종 및 모터/부하 상대 위치, A04 반복 센서/열화 | 해당 장치의 하위 모델에 대한 실측 비교 |
| G4 | A07 활동 이벤트 검출 및 시계 정렬 | 실제 팔레트 활동 관측기의 검증; 종점 mm 정확도와 독립 |
| G5 | H-PALLET, 독립 위치 및 반복 정지 실험 | 승인된 운전 창의 해당 팔레트의 실제 위치·시간 검증 |

모든 게이트는 현재 미실행. 우리 공통 엔진은 큰 공장 틱과 작은 물리 서브스텝/사건 시간을 구분하고, 동일 상태를 저장했다 복원한 결과가 같은지 확인해야 한다. Modelica FMU 사용 시 접촉 상태와 제어기 상태를 포함한 상태 소유자 및 직렬화 지원 여부를 확인하고, 단순 x/v만 복사한 결과를 exact replay라고 부르지 않는다. 실제 설치된 FMU 상태 저장 기능의 지원 여부는 not found. 제안의 근거: https://doc.modelica.org/om/Modelica.Mechanics.Translational.Components.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Examples.Friction.html ; https://docs.ruckig.com/background.html .

### 7.3 미확보 핵심 및 최종 판정

- 자유 팔레트 이송의 동일 시도에서 질량·길이·PLC 제동 명령·실제 구동면 및 팔레트 좌표·독립 반복 종점·교정 불확도를 모두 제공하는 공개 자료: not found.
- 같은 팔레트 접촉쌍에 대한 속도/하중/오염별 μ_s 및 μ_k와 실제 정지오차의 짝지어진 원시 자료: not found.
- 공개 실제 팔레트 정지오차 경쟁과 독립 채점용 표준 인스턴스: not found.
- 전체 원시 자료 다운로드, 내부 데이터 결측 검사, 코드를 실행한 결과 및 물리 홀드아웃 통과: not found(이번에는 실행하지 않음).
- 본 보고서에 제안한 입력 및 판정 허용치는 승인된 장비 사양이 아니라 조사자가 설정한 재현 설계 예시. 공장 실제 목표 정밀도 및 정격은 not found.

검증 대상이 다른 데이터에서 얻은 수치를 마치 같은 팔레트의 정지 예측값인 것처럼 결합하지 않는 것이 가장 중요하다. 채택 권고는 **운동학 수치 참조와 마찰 식별/관측 계약의 구현**, 보류는 **실제 자유 팔레트의 정지 정확도 승인 및 보편적 계수 기본값**이다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 원문 URL (최종)

| 변화 | 지원 근거 및 원문 URL |
|---|---|
| 사다리꼴·삼각형과 저크 제한 구현을 각각 독립 수치 참조와 대조 | https://docs.wpilib.org/en/latest/docs/software/advanced-controls/controllers/trapezoidal-profiles.html ; https://github.com/pantor/ruckig ; https://doi.org/10.15607/RSS.2021.XVII.015 |
| 마찰 전환과 스토퍼 모델의 수치 오류 검사를 Modelica 예제에서 시작 | https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Examples.Friction.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SupportFriction.html |
| 마찰 계수를 상수로 기본 채택하지 말고 실제 힘 자료와 형상/속도별 검증 실시 | https://doi.org/10.18419/DARUS-3003 ; https://doi.org/10.17632/7f352cdykf.1 ; https://doi.org/10.1016/j.triboint.2019.105911 ; https://zenodo.org/records/14959103 |
| 7구간 300/700 mm/s 실측 축 자료로 명령과 부하 추종을 별도 검증 | https://doi.org/10.18419/DARUS-3252 ; https://doi.org/10.1016/j.conengprac.2023.105607 |
| 실제 부하 위치를 모터 엔코더와 분리하고 유연 축 홀드아웃을 추가 | https://doi.org/10.18419/DARUS-6114 ; https://doi.org/10.1145/3808871.3808873 |
| 레이저 기준 및 반복 계측, 열화 조건과 이상 표본을 별도 판정 | https://doi.org/10.18434/T4/1502585 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=924157 |
| 실제 팔레트의 활동 시각 검증과 mm 위치 정확도 판정을 분리 | https://zenodo.org/records/13318882 ; https://catalog.data.gov/dataset/degradation-measurement-of-robot-arm-position-accuracy |
| 원본/코드의 권리·버전·파일 해시·불확도·실측/합성 구분을 증거 카드에 필수화 | https://www.nist.gov/open/license ; https://data.mendeley.com/datasets/7f352cdykf/1 ; https://eprints.whiterose.ac.uk/id/eprint/150426/ ; https://github.com/modelica/ModelicaStandardLibrary/blob/master/LICENSE |
| 공개 자료가 미충족인 자유 팔레트 최종 홀드아웃은 직접 계측 후 사전 허용치로만 승인 | https://doi.org/10.18419/DARUS-3252 ; https://doi.org/10.18434/T4/1502585 ; https://physics.nist.gov/cuu/Uncertainty/typeb.html ; https://standards.nasa.gov/node/263 |
