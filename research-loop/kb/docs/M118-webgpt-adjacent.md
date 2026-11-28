---
id: M118-webgpt-adjacent
question_id: M118
domain: manufacturing-processes
source: webgpt-adjacent
title: 팔레트 직선 이송의 이동 시간과 정지 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PALLET_TRANSFER 행의 공정 모델·실측 연결 한계
---
# M118 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 직선 팔레트 이송의 사이클 시간과 정지 위치 오차 — 이웃 분야의 방법과 2021–2026년 발전

조사 기준일: 2026-11-29. 대상: 배터리·금속가공·도포·조립·반송 제조 라인의 직선 팔레트 이송. 이번 글은 일반 조사에 대한 **추가 관점 보고서**이다. 기존 M118 원문을 GitHub에서 읽고 출처 목록과 모델 구성을 확인했다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M118/webgpt.md (blob 71c612a87cdb02888cfc43dd21cfeb1d80064fd3). 기존의 사다리꼴/삼각형 운동학, 자유 마찰 이송, 서보축, 기계식 스토퍼의 구분, 독립 계측 및 홀드아웃 원칙은 유지한다. 이번에는 그 내용을 반복하는 대신 로봇의 실시간 궤적 생성, 철도 정위치 정차, AGV 도킹 시험, 공작기계 마찰 식별, 크레인 진동 억제, 로봇 궤적 데이터베이스, 통계적 예측구간 및 에너지-시간 최적화의 방법을 이식하는 데 집중한다.

## 0. 결론 — 기존 M118에 무엇을 추가하는가

**채택 권고: 운동 명령 생성기와 실제 팔레트의 물리 응답, 센서 관측, 인계 성공 판정을 분리한 하이브리드 축약 모델.** 기존 가속도 제한 모델을 폐기하지 않는다. 대신 저크(jerk) 제한, 부하별 구동 가능 범위, 지연의 식별 가능성, 슬립의 독립 관측, 필요시 잔류 진동, 검증된 조건별 잔차 및 통계적 신뢰도 판정을 추가한다. 이동을 빠르게 끝내는 것과 목표 위치에 확실히 도달하는 것, 다음 공정에 실제로 인계할 수 있는 것은 서로 다른 출력이다. 로봇의 궤적 생성과 AGV 정지 반복성의 구분에서 얻은 설계 제안이다. https://www.roboticsproceedings.org/rss17/p015.html ; https://www.nist.gov/programs-projects/mobility-performance-robotic-systems ; https://store.astm.org/f3499-21.html

| 새 관점 | 근거 수준 | 이번 시뮬레이터에 가져올 것 | 가져오지 않을 것 |
|---|---|---|---|
| 로봇의 저크 제한 OTG | 2021 동료심사 연구, 구현 공개 | 상태 (x,v,a) 기반 계획과 구간 내 정확한 적분 | 계획 궤적을 실제 팔레트 궤적으로 간주 |
| 철도의 정위치 정차 | 2022 실제 차량 실험 연구의 공개 초록 | 지연과 제동 비선형을 개별 식별, 정지거리 여유 | 철도의 제동 거리·마찰값·센서 오차 수치 |
| 공작기계·모터의 마찰 식별 | 2022 공개 MAT 데이터, 2023·2026 연구 | 정상속도 sweep과 가감속 실험 분리, 적분형 식별 | 모터 축 토크 마찰계수를 팔레트 밑면 마찰계수로 환산 없이 전용 |
| AMR/AGV 도킹 | 2021 시험 표준, 2024 NIST 보고서 | 목표좌표·측정계·반복 성공률·환경·실패를 한 계약으로 관리 | AGV 도킹 수치를 컨베이어 성능이라고 선언 |
| 크레인 반송 | 2022 및 2024 실험 연구 | 움직임 종료 이후 잔류 진동이 인계 조건을 막을 때만 추가 자유도 | 현수하중의 진자 길이·진동수를 강체 팔레트에 사용 |
| 데이터 기반 로봇 | 2026 공개 데이터와 동료심사 연구, 별도 프리프린트 | 원시 명령/실제 궤적, 세그먼트 구조, 조건별 잔차 검색, 그룹 홀드아웃 | 타 장비의 mm급 모델 성능·마찰 분포를 우리 모델 정확도로 보고 |
| 통계·최적화 | 2023 예측구간 이론, 2024 산업 스케줄링 연구 | 수락기준 사전 고정, 구간 폭과 실패율, 품질 제약 아래 시간·에너지 비용 최적화 | 교환가능성 없는 데이터에 무조건 분포 무관 보장, 다른 업종의 비용계수 |

행별 근거: https://www.roboticsproceedings.org/rss17/p015.html ; https://doi.org/10.1109/TVT.2022.3158370 ; https://doi.org/10.18419/DARUS-3003 ; https://doi.org/10.1016/j.ijnonlinmec.2023.104386 ; https://doi.org/10.3390/s26010078 ; https://store.astm.org/f3499-21.html ; https://doi.org/10.6028/NIST.AMS.100-57 ; https://doi.org/10.1016/j.ymssp.2022.108865 ; https://doi.org/10.1002/msd2.12095 ; https://doi.org/10.1007/s00170-026-18597-2 ; https://arxiv.org/abs/2601.11394 ; https://doi.org/10.1561/2200000101 ; https://doi.org/10.1016/j.engappai.2024.108477

**증거 판정:** 구간 운동학과 통계식은 명시된 가정 안에서 확립된 수학이다. 마찰 모델은 공학적 근사이며 어떤 수준이 최선인지는 장비·작동 구간에 따라 다르다. 다른 분야에서 실험적으로 효과가 관측된 제어 및 예측 방법은 조건부 증거이지 본 대상의 물리 검증이 아니다. 자유 팔레트에 직접 적용할 수 있는 보편적 마찰계수·슬립률·제동 지연·정지오차 분포 및 완전한 독립 검증 실험은 이번 조사에서도 not found.

### 0.1 조사 방법, 제한

일반 웹 검색으로 2021–2026년 연구를 중심으로 jerk-limited online trajectory generation, metro precise stop control delays, mobile robot docking repeatability, ball screw friction identification, motion data laser tracker, conformal prediction distribution shift, crane residual vibration 등을 조사하였다. 논문 발행자·연구기관·표준 목록·공개 데이터 저장소를 우선하였다. 1995년 LuGre 원전 및 2016–2017년 계측 데이터는 새로운 동향을 이해하기 위한 선행 근거로 명시하여 포함하였다. 기존 보고서의 출처를 신규 증거로 중복 계산하지 않았다.

접근 범위: RSS 논문 및 NIST PDF는 텍스트 본문을 확인했고 페이지 이미지 확인을 시도했으나 캐시 오류로 실패했다. Zenodo 공개 기록과 RMPD 논문 HTML 및 Mini Wheelbot 논문 HTML은 직접 열었다. DaRUS 직접 열기, 일부 MDPI/Elsevier 페이지, Strathclyde README에서는 캐시 오류·403·429가 발생하여 공개 검색 색인 또는 저장소의 확인 가능한 서지·파일 정보만 사용하였다. 철도 2022 논문은 DGIST의 저자/서지/초록만 확인하였다. ASTM은 공개 범위와 NIST의 표준 목록을 참고했으며 표준 전문을 확보한 것이 아니다. 원시 ZIP/MAT/CSV 전부를 내려받아 재생·보정·채점하지 않았다. 따라서 이 보고서는 **검증 설계와 자료 위치를 제공하는 조사**이며 검증 완료 보고서가 아니다. not found는 이번 검색에서 확인하지 못했음을 뜻하며 부재의 증명이 아니다.

## 1. (a) 공정 경계와 측정 — AGV와 정밀 계측 분야의 교훈

### 1.1 이동 완료와 도킹 완료의 분리

ASTM International의 2021년 F3499-21, Standard Test Method for Confirming the Docking Performance of A-UGVs는 자율/자동 지상 운반차가 정지 위치에 도달하는 반복 성능을 시험하는 표준이다. 차량 구동 및 위치 측정 방식에 중립적인 시험 틀이며 롤러 테이블·포크 같은 탑재 이송 기구도 범위에 포함한다. 시험 조건 및 반복 성공의 신뢰수준이 중요하다는 것이 이번 대상에 특히 유용하다. 본 표준은 고정 컨베이어의 인증 표준이 아니다. 공개 범위: https://store.astm.org/f3499-21.html ; NIST 표준 개발 목록: https://www.nist.gov/programs-projects/mobility-performance-robotic-systems

NIST의 선행 실험에서는 기준 지그를 차량이 처음 정지한 위치에 맞추는 반복도 시험과, 독립적으로 위치를 정한 지그에 도달하도록 하는 정확도 시험을 구분했다. 최초 정지 위치를 0으로 잡으면 일정한 오프셋을 놓칠 수 있다. 이 차이를 M118의 목표좌표 정의에 반영할 것을 권한다. Bostelman, Hong, Legowik (2016), Proceedings of SPIE 9872, 98720F, §4.2.1, https://doi.org/10.1117/12.2228464 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920616

**제안 경계:** t_req(요청), t0(출발 명령 접수), t_motion(실제 움직임 시작), t_b(제동 개시), t_stop(실제 속도 정지), t_ready(위치·안정화·클램프·인계 조건 완료)를 보존한다. 물류 큐 대기와 물리적 이송을 섞지 않는다. 고정된 기계 좌표에서 팔레트 기준점과 공작물의 실제 위치를 추적하고, 지그 또는 공작물이 팔레트에 대해 별도로 움직이면 또 다른 자유도 또는 실패 상태로 분류한다. 본 계약은 위 도킹 시험과 기존 M118을 연결한 제안이다.

| 채널 | 단위 | 측정 및 이웃 분야에서 차용할 방법 |
|---|---|---|
| m, m_empty, m_payload | kg | 교정 저울로 적재 완료 질량, 빈 팔레트와 탑재 부하를 분리. 같은 질량이라도 적재 위치·팔레트 ID를 기록. 로봇 RMPD가 탑재하중을 실행 메타데이터로 보존하는 사례: https://zenodo.org/records/18549433 |
| L=x*−x0, x* | m | 고정 독립 기준에 대해 출발 기준점과 도착 기준점을 계측. 반복 평균을 목표값으로 대체하지 않는다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920616 |
| x_cmd, x_b, x_p | m | 명령, 실제 구동면, 실제 팔레트 위치를 구분하여 같은 시각축에 기록. 엔코더 좌표/외부 추적기의 좌표 변환도 별도 보존. https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f ; https://doi.org/10.6028/NIST.AMS.100-57 |
| A,D,J,V | m/s²,m/s²,m/s³,m/s | 실제 장비 설정과 달성된 구간 가속도·감속도·저크·속도. 가속도는 필터 후 속도의 기울기 또는 독립 가속도계와 대조. https://www.roboticsproceedings.org/rss17/p015.html |
| q_e, q_p | m/count | 엔코더의 유효 카운트당 거리와 외부 위치계 해상도는 별도. 기어비 i=모터 회전/출력 회전, 롤러 유효 반경 r(m), 유효 카운트 N_e(count/rev)라면 q_e=2πr/(iN_e). 이는 기하학적 환산식이며 접촉 미끄럼·센서 정확도와 별개. 기존 M118 및 이중 계측 근거 https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f |
| h_c,h_p,delta_t | s | 실제 제어 주기, 외부 위치 샘플 간격, 시간 정렬 오차. 로그의 기록 주기와 물리 센서 갱신 주기를 구분. https://arxiv.org/html/2601.11394v1 ; https://doi.org/10.6028/NIST.AMS.100-57 |
| F_drive, I, U, P_el | N,A,V,W | 교정된 힘 계측 또는 토크-전류 보정, 전력 측정. 명령 토크와 실제 전달력, 전기 에너지를 구분. https://doi.org/10.3390/s26010078 |
| tau, t_settle | s | 센서/PLC/드라이브 지연과 물리 안정화 시간을 개별 계측. https://doi.org/10.1109/TVT.2022.3158370 ; https://doi.org/10.1016/j.ymssp.2022.108865 |

위 표의 계측 절차는 제안이지 출처가 모든 팔레트에 해당 절차를 강제한다는 뜻은 아니다. 특히 엔코더 카운트 해상도와 실제 위치의 정확도는 서로 대체 불가하다. RMPD의 명령 및 외부 레이저 계측과 Wheelbot의 바퀴각/외부 자세 기록이 이러한 이중 채널 구조의 사례다. https://zenodo.org/records/18549433 ; https://arxiv.org/html/2601.11394v1

### 1.2 관측량과 시간 동기화

출력 정의(본 보고서의 제안):

$$T_{move}=t_{stop}-t_{motion},\qquad T_{service}=t_{ready}-t_0$$

시간 단위 s/시도. 정지 오차는 목표 대비 실제 정지 좌표:

$$e_x=1000(x_{p,settled}-x^*)\quad[\mathrm{mm}].$$

최대 초과 이동량은 $1000\max(0,\max_{t\in[t_b,t_{ready}]} x_p(t)-x^*)$ mm. 인계 조건에 미도달한 시도는 완료로 세지 않는다. 예측 잔차 $r_x=\hat e_x-e_x$ mm는 실제 공정 정지 오차와 다르다.

시간 정렬의 작은 오차 $\delta t$가 이동 중 위치 비교에 미치는 1차 효과는 $\delta x\approx v\,\delta t$이다. 예를 들어 v=0.30 m/s, 동기화 오차 0.010 s라는 가상 조건이면 위치 비교의 오차 규모는 3 mm이다. 이 값은 계산 예이지 실측 범위가 아니다. NIST AMS 100-57 (Aboul-Enein et al., 2024)의 §5.2, Table 8은 실험 전 여러 컴퓨터의 시간 오프셋을 계측하였다. 예를 들어 replicate 5에서 OTS PC 1.006 ms, 제어 노트북 host OS 32.882 ms, Linux subsystem 30 ms의 절댓값이 보고되었다. 이는 해당 컴퓨터별 시간 서버에 대한 오프셋 기록이며 곧바로 팔레트 시간 지연으로 사용할 값이 아니다. https://doi.org/10.6028/NIST.AMS.100-57 ; https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-57.pdf

## 2. (b) 로봇 제어에서의 저크 제한 운동 프로파일

### 2.1 2021년 Ruckig — 실시간 상태 간 궤적

Lars Berscheid, Torsten Kröger (2021), Jerk-limited Real-time Trajectory Generation with Arbitrary Target States, Robotics: Science and Systems XVII, DOI 10.15607/RSS.2021.XVII.015. 이 연구는 속도·가속도·저크 제한 아래 임의의 초기 및 목표 운동학 상태를 잇는 온라인 궤적 생성(OTG)을 제시한다. 논문은 10억 개 이상 무작위 생성 궤적을 대상으로 알고리즘을 시험했다고 보고한다. 이는 궤적 계산기 자체의 강건성 시험이지 10억 개 실제 반송의 정확도 시험이 아니다. Figure 1의 구간별 저크·가속도·속도·위치가 모델 구조의 참조이다. 논문: https://www.roboticsproceedings.org/rss17/p015.html ; https://www.roboticsproceedings.org/rss17/p015.pdf ; 구현 문서 https://docs.ruckig.com/ ; 코드 https://github.com/pantor/ruckig

차용할 핵심은 설정값에서 실제 운동이 자동 보장된다고 생각하지 않고, 실행 가능한 기준 궤적을 따로 계산한다는 것이다. 좌표 1축에 대해:

$$\dot x_b=v_b,\quad\dot v_b=a_b,\quad\dot a_b=j_b,$$

$$|v_b|\le V,\quad -D\le a_b\le A,\quad |j_b|\le J.$$

x는 m, v는 m/s, a는 m/s², j는 m/s³. 여기서는 이상적인 명령 구동면(첨자 b)을 나타낸다. 실제 구동면 추종이 부족하면 별도의 드라이브 동역학을 적용한다. 1축 고정 저크 구간 길이 h(s)에 대한 정확한 적분:

$$a_{k+1}=a_k+jh,\qquad v_{k+1}=v_k+a_kh+\frac{jh^2}{2},$$

$$x_{k+1}=x_k+v_kh+\frac{a_kh^2}{2}+\frac{jh^3}{6}.$$

이는 위 미분방정식의 직접 적분이다. 내부 이벤트의 시간에 맞추어 h를 나누고, 센서 샘플링의 실제 지연은 보존한다. 정지한 순간 가속도도 0이어야 하는 설비라면 목표 상태를 (L,0,0)으로 둔다. Ruckig는 운동학 계획 엔진으로 사용할 수 있으나 마찰/팔레트 질량/실제 동력 모델 자체는 아니다. 실제 소프트웨어의 현재 라이선스·릴리스 고정·엔진 통합 성능 시험은 이 조사에서 수행하지 않았다.

### 2.2 대칭 S-curve의 해석식(구현자가 쓸 수 있는 소형 특수형)

기존 M118의 사다리꼴 식을 기준으로 하고, 아래는 Ruckig의 구간 개념에서 본 보고서가 직접 유도한 대칭 특수형이다. 수평 1축, 처음과 끝 v=a=0, 양/음 가속도 제한의 크기가 A로 동일, 저크 제한 J 일정, 부하 슬립 없음이라는 가정이다. V는 제한 속도다.

목표 도달 속도 w에 대해 가속 반쪽의 시간 $T_a(w)$:

$$T_a(w)=\begin{cases}
2\sqrt{w/J}, & 0\le w\le A^2/J\\
w/A+A/J,& w>A^2/J .
\end{cases}$$

첫 경우는 가속도 자체가 삼각형이고 최대 가속도 $\sqrt{wJ}$, 두 번째는 저크 ramp-up, 일정 가속, ramp-down으로 구성된다. 두 번째의 저크 구간 각각 $t_j=A/J$, 일정 가속 구간 $t_f=w/A-A/J$이다. 대칭 속도 상승/하강 구간에서 각각 이동 거리는 $wT_a/2$이므로, 양쪽 합 $L_{crit}=VT_a(V)$.

- L≥Lcrit: w=V, 정속 시간 $t_c=(L-L_{crit})/V$, 총 이동 시간 $T=2T_a(V)+t_c=L/V+T_a(V)$.
- L<Lcrit: 정속 없음. $L=wT_a(w)$의 유일한 양의 해를 구한다. 가속도 cap에 미달하면 $w=(L\sqrt J/2)^{2/3}$, 도달하면 $w=(-A^2/J+\sqrt{(A^2/J)^2+4AL})/2$. 총 시간 $T=2T_a(w)$.

모든 시간은 s, 거리 m. 비대칭 A,D, 비영 초기 속도 또는 중간 명령 변경은 일반 OTG로 위임한다. $J\rightarrow\infty$에서 대칭 가속 제한 프로파일로 수렴한다. 출처가 제공한 일반 상태 제약에서 유도한 식이지 논문의 팔레트 실험 결과는 아니다. https://www.roboticsproceedings.org/rss17/p015.pdf

계산 예(가상 검증용): L=0.9 m, V=0.3 m/s, A=0.6 m/s², J=3 m/s³. $A^2/J=0.12$ m/s, $t_j=0.2$ s, $t_f=0.3$ s, $T_a=0.7$ s, $L_{crit}=0.21$ m, 정속 2.3 s, 총 3.7 s. 저크 무한인 사다리꼴에서는 $L/V+V/A=3.5$ s. 차이는 0.2 s, 사다리꼴 대비 약 5.7%. 이는 설정 예에 대한 수학적 차이이며 실제 팔레트의 정지 또는 성능 개선 수치가 아니다.

**이식 여부:** 저크 제한이 실제 제어기에 있는 경우 채택. 작은 경로에서 일반 운동학을 단순 이동거리/V로 대체하는 것보다 모델의 구간 구성이 중요하다. 그러나 J의 임의 추정이나 고가의 다축 OTG를 모든 장비에 강제하지 않는다. 실제 A,D,J의 동적 한계와 운영범위는 장비별 시험으로 식별하며 보편값은 not found.

## 3. (b,c) 철도 정차와 미끄러짐 관측 — 지연과 힘을 구분

### 3.1 철도의 경험을 팔레트의 정지 이벤트에 적용

J. Kim, Jae Geun Park, Y. Eun (2022), Precise Stop Control and Experimental Validation for Metro Train Overcoming Delays and Nonlinearities, IEEE Transactions on Vehicular Technology 71(5), 4776–4787. 저자 소속 기관의 기록은 큰 질량, 여러 제어 루프 지연, 비선형 구동 때문에 정위치 정차가 어렵고 실제 지하철 차량에서 개선된 제어를 검증했다고 설명한다. 전문 및 정지 위치 원시표는 접근 가능한 형태로 확인하지 못했다. 실제 개선량, 시험별 위치 분산, 정밀 센서 불확도: not found. https://doi.org/10.1109/TVT.2022.3158370 ; https://scholar.dgist.ac.kr/handle/20.500.11750/17290

Daisuke Suzuki, Ayako Suzuki (2024), Possibility of Train Stop Position Errors at Stations by Railway Drivers: Consideration Based on Driving Performance Data, Human Factors in Japan 29(1), 35–47. 118명 운전자의 1년 운전 기록을 분석했고 제동 조작 지연 경험과 최대 브레이크 사용 비율, 정차 전 속도 변화 등 설명 변수의 관계를 로지스틱 회귀로 다룬 연구다. 사람의 판단 오류에 관한 연구이므로 자동 팔레트 제동 지연의 크기나 확률분포를 전용할 수 없다. 대신 제동 이벤트의 지연 자체를 데이터에 기록하고 상황 변수를 분리하는 접근을 차용한다. https://doi.org/10.11443/jphf.29.1_35

팔레트의 정속 접근, 제동 반응 지연 $\tau$ 동안 속도 u 일정, 이후 일정 감속 D의 간단한 제동 모델에서:

$$d_{br}(u,\tau,D)=u\tau+\frac{u^2}{2D},\quad x_{trigger}=x^*-d_{br}.$$

단위는 u m/s, tau s, D m/s², d와 x m. 이 식은 기초 운동학으로 유도한 제안이며 철도 논문이 이 특수형을 직접 채택했다는 뜻은 아니다.

일차 민감도:

$$\delta d_{br}\approx (\tau+u/D)\delta u+u\delta\tau-\frac{u^2}{2D^2}\delta D.$$

따라서 목표 정지 정확도에는 센서 위치 편향 외에도 속도, 지연, 감속력의 차이가 기여한다. 예시 가상 입력 u=0.30 m/s, D=0.60 m/s², tau=0.04 s이면 제동 거리 0.087 m. 지연이 0.01 s 더 커지면 다른 값 고정 시 3 mm 더 이동한다. 감속도가 0.5 m/s²가 되면 총 정지거리 0.102 m, 즉 기존보다 15 mm 더 이동한다. 계산값일 뿐 장비의 실측 지연/오차 범위가 아니다.

구동면이 일정 감속해도 자유 팔레트가 동일하게 감속하지 않을 수 있다는 점이 차이이다. 따라서 실제 팔레트에 대한 유효 D를 실측 없이 명령 D로 채우면 안 된다. 저크 제한으로 감속할 때는 2.2의 대칭 가정 아래 $d_{br}=u\tau+uT_a(u)/2$로 교체할 수 있다. 초기 가속도 0, 지연 중 정속, 감속 말 속도/가속도 0 조건에서만 성립한다.

안전 여유의 제안: 독립 시험에서 확인된 $u_{max}$, $\tau_{max}$, $D_{min}>0$으로 $d_{guard}=u_{max}\tau_{max}+u_{max}^2/(2D_{min})+\Delta_x$를 계산한다. $\Delta_x$는 위치 계측·모델 오차를 보수적으로 할당한 m 단위 여유. 확률적 한계를 사용하는 경우 실패확률을 따로 보고한다. 실제 장비 안전 인증 또는 비상 정지 설계의 대체가 아니다. 철도에서의 지연 문제는 https://doi.org/10.1109/TVT.2022.3158370 에 근거하고 식과 여유 정책은 본 보고서의 제안이다.

### 3.2 차량 오도메트리에서 가져오는 이중 위치 관측

Mini Wheelbot의 2026 공개 연구는 바퀴각, 각속도, 각가속도 및 외부 모션 캡처를 별도의 열로 제공한다. 바퀴와 실제 물체의 상대 이동을 추정하기 위한 자료 구조의 좋은 예다. Hose, Brunzema, Subhasish, Trimpe (2026), The Mini Wheelbot Dataset: High-Fidelity Data for Robot Learning, arXiv:2601.11394 (프리프린트), Table II, https://arxiv.org/html/2601.11394v1 ; 데이터 https://zenodo.org/records/18260659

이를 팔레트에 차용한다. 실제 구동면과 팔레트에 대해

$$w=v_b-v_p,\qquad \Delta x_{rel}(t)=\int_0^t w(s)\,ds.$$

w 단위 m/s, 상대 변위 m. 정속 유효 속도비 $s=w/v_b$는 v_b가 충분히 0에서 떨어진 구간에서만 정의하고, 정지 부근과 역슬립에는 상대변위를 우선한다. 모터 엔코더만으로는 서로 다른 팔레트 미끄러짐과 롤러 환산 직경 오차를 구별할 수 없다. 두 채널을 기록하고, 실제 구동 표면의 움직임까지 독립 측정할 수 있을 때만 슬립 원인을 분해한다. 이는 관측식의 식별 가능성에 관한 직접적인 결론이다.

## 4. (b,c) 공작기계·정밀 서보에서 가져오는 마찰 식별

### 4.1 Coulomb 근사의 확장 여부는 데이터가 결정한다

기존 M118의 정/동마찰 stick/slip 전환은 유지한다. 직선 수평 팔레트의 접촉은 $m\dot v_p=F_{contact}-F_{guide}$, 부착 중 $v_p=v_b$, 필요한 접촉력 $F_{need}=ma_b+F_{guide}$, $|F_{need}|\le \mu_s N$일 때 부착 가능하다는 가정이다. N은 수직하중(N), m kg, 힘 N, 마찰계수 무차원. 자유 수평 팔레트의 단순 모델에서 N≈mg이나 가이드·클램프·경사·분포하중이 있으면 수정한다. 슬립 시 마찰의 방향은 상대속도 w에 의해 결정된다. 기존 원문 및 https://openstax.org/books/university-physics-volume-1/pages/6-2-friction

서보 공학에서 오래된 확장 모델은 LuGre이다. Canudas de Wit, Olsson, Åström, Lischinsky (1995), A New Model for Control of Systems with Friction, IEEE Transactions on Automatic Control 40(3), 419–425. 마찰의 내부 상태를 도입하여 저속 Stribeck 효과, 접촉의 탄성 같은 이력 특성을 설명하는 모델이다. 원전 https://doi.org/10.1109/9.376053 ; 대학 서지 https://portal.research.lu.se/en/publications/a-new-model-for-control-of-systems-with-friction/

대상 접촉에 대해 상대속도 w와 유효 내부변위 z를 정의하고 아래와 같은 1차원 LuGre 변형을 제안한다.

$$G(w)=F_c+(F_s-F_c)\exp[-(w/v_s)^2],$$

$$\dot z=w-\frac{\sigma_0|w|}{G(w)}z,\qquad F_{contact}=\sigma_0z+\sigma_1\dot z+\sigma_2w.$$

z m, $F_s,F_c$ N(최대 정마찰/실효 Coulomb 크기), $v_s$ m/s(특성 속도), $\sigma_0$ N/m, $\sigma_1,\sigma_2$ N·s/m. $w=v_b-v_p$라는 부호 정의에서 구동면이 더 빠르면 팔레트 진행 방향 힘이 양수인 규약이다. $\sigma_0>0,F_s\ge F_c>0,v_s>0$을 가정. 고정 w에서 정상 내부변위 $z_\infty=\mathrm{sgn}(w)G(w)/\sigma_0$이고 정상 마찰력은 $\mathrm{sgn}(w)G(w)+\sigma_2w$. 상수 w 구간의 $\lambda=\sigma_0|w|/G(w)$ (1/s)에서

$$z(t+h)=z_\infty+(z(t)-z_\infty)e^{-\lambda h}$$

로 적분 가능하다. w=0이면 $\dot z=0$이다. 이 적분은 w를 해당 구간에서 고정한 조건부 정확해이며 실제 결합 동역학의 정확해는 아니다.

이 모델은 **시험 결과가 필요한 선택형**이다. 정지 부근의 미세 운동과 반복 방향 의존성이 실제로 확인되고, 충분한 힘/위치 이력이 확보될 때만 승격한다. 단순 Coulomb 모델과 달리 내부 상태 초기화, 이력 보존, 정지에서의 수치적 강성에 대한 검증이 필요하다. 기존 Coulomb 전환과 LuGre 내부 마찰력을 중복 가산하지 않는다. 본 보고서의 적용 제안이며 원 논문이 자유 팔레트를 검증한 것은 아니다.

### 4.2 2022–2026년 식별 발전 및 공개 계수

Hinze, Christoph; Zeh, Lukas (2022), Identification data for plant and friction identification, DaRUS V1, University of Stuttgart. 볼스크루 장치의 식별 데이터로, 일정 속도 Stribeck 시험, 전축 저속 이동 동기화 오차, 느린 사인 힘 입력, 추가 힘 sweep 및 속도 sweep이 공개되어 있다. 이 자료는 기존 단일 정상계수의 추정 대신 독립적인 힘/속도 실험을 설계하는 직접 참고다. 원시 MAT 내부 수치와 단위는 이번에 확인하지 못했다. https://doi.org/10.18419/DARUS-3003 ; https://fis.uni-stuttgart.de/converis/portal/detail/Publication/41639417?lang=de_DE

Yang-Rui Li, Chao-Chung Peng (2023), Encoder position feedback based indirect integral method for motor parameter identification subject to asymmetric friction, International Journal of Non-Linear Mechanics 152, 104386. 발행자 초록은 엔코더 위치 기반 간접 적분 식별, 비대칭 마찰, 양자화 조건을 다루며 실험 및 시뮬레이션 평가를 보고한다. 상세 계수 및 원시 자료는 not found; 해당 연구의 식을 재현하지 않고 다음 자체 도출 식에 방법론만 차용한다. https://doi.org/10.1016/j.ijnonlinmec.2023.104386

Jorge Antonio Cardona Soto, Israel U. Ponce, Israel Soto, Miguel A. García, Guillermo Mejía (2026; 온라인 게시 2025-12-22), Identification of Dynamic Parameters in a DC Motor Using Step and Ramp Torque Response Methods, Sensors 26(1), 78. Table 2–4의 실험 보고값을 아래에 정리한다. 이 값은 **회전 모터**의 점성 및 Coulomb 토크 마찰 식별 결과이며 접촉 마찰계수 μ가 아니다. https://doi.org/10.3390/s26010078 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12788085/

| 측정 사례 | 조건/원문 위치 | 확인된 계수 또는 범위 | 이식 판정 |
|---|---|---|---|
| DC 모터 일정 토크 방식 | 양·음 입력 및 상승/하강, Table 2와 Table 4 | 저자 평균 점성 계수 0.3935 N·m·s, Coulomb 크기 0.5141 N·m | 식별 절차만 이식 |
| DC 모터 ramp 방식 | ±0.2, ±0.5, ±0.94 V/s 입력, Table 3 | 표의 6개 조건 최솟값~최댓값: 점성 0.3824–0.4091 N·m·s, Coulomb 0.1483–0.4880 N·m | 가감속·방향에 따라 추정값이 달라질 수 있다는 사례 |
| DC 모터 선형 근사 창 | Figure 11, 저자의 해석 | 양/음 각속도 크기 약 6–26 rad/s | 해당 모터 범위이며 팔레트 속도 창 아님 |
| 동일 연구의 마찰 모델 적합 | Table 5, 정상상태 데이터 | Coulomb+점성 0.29 N·m RMSE, Stribeck 0.18 N·m, 정상 LuGre 0.20 N·m | 동적 정지 정확도 순위를 증명하지 않음 |
| 볼스크루 정속 및 사인 힘 시험 | DaRUS MAT 파일 목록 | 대상 팔레트의 μ_s, μ_k, z 계수 범위 not found | 식별 데이터 구조의 참조 |
| 팔레트 접촉 자체 | 재질·하중·표면 상태별 독립 계측 | 보편 μ_s, μ_k, v_s, sigma, slip 및 지연 계수 not found | 반드시 우리 접촉쌍에서 측정 |

표의 모든 모터 값은 위 Sensors 연구의 Table 2–5 및 Fig. 11에 한정한다. 표의 범위는 관측된 조건별 추정값 범위이지 모집단 신뢰구간이 아니다. 저자는 매우 낮은 속도의 비선형·stick-slip, 환경 변화 등이 모델 한계라고 명시한다. https://doi.org/10.3390/s26010078 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12788085/ ; 볼스크루 데이터 https://doi.org/10.18419/DARUS-3003

### 4.3 계측을 이용한 식별 절차(제안)

서보의 회전축 마찰력 식별과 자유 팔레트 표면의 마찰력 식별을 별도 실험으로 둔다. 예를 들어 회전축 토크 $\tau_m$가 실제 선형 구동력으로 전달되는 이상 변환이면 $F=\eta i\tau_m/r$ (효율 $\eta$, 감속비 i, 출력 반경 r m). 이는 단순 동력전달의 도출 식이다. 구동축 자체의 마찰 토크는 팔레트-벨트 마찰이 아니고 효율도 방향 및 부하에 따라 다를 수 있다. 변환 후에도 접촉쌍의 μ를 자동 획득하지 못한다.

단순 구동 저항 모델 $m\dot v=F_{drive}-F_c\operatorname{sgn}(v)-Bv$를 고정 질량 m, 일정 계수라고 놓으면 $[t_a,t_b]$에서:

$$m(v_b-v_a)=\int_{t_a}^{t_b}F_{drive}dt-F_c\int_{t_a}^{t_b}\operatorname{sgn}(v)dt-B(x_b-x_a).$$

여기서 아래첨자 a,b는 시간구간 끝을 나타낸다(앞 절의 구동면 b와 다른 첨자). m kg, B N·s/m, F_c N. 모든 항은 N·s. 여러 양/음 속도 구간에서 적분 잔차를 적합하여 불안정한 순간 가속도 수치미분에 의존하는 정도를 낮추는 설계다. 자유 접촉은 부착/슬립 상태별로 관측식을 구분한다. 구동력 미계측 또는 질량과 마찰을 동시에 미지로 둔 퇴화 실험에서는 유일 식별이 어려울 수 있다. 적분형 식별 아이디어 근거 https://doi.org/10.1016/j.ijnonlinmec.2023.104386

실험 순서 제안: (i) 무부하 및 적재 상태의 실제 전달력/속도 식별, (ii) 접촉쌍 독립 견인·저속 sweep, (iii) 정상속도 양방향 시험, (iv) 가감속/방향 전환과 제동 지연 시험, (v) 별도 날짜·팔레트·부하로 홀드아웃. 정속 sweep만으로 LuGre 내부 상태의 모든 계수를 추정했다고 주장하지 않는다. 이는 DaRUS와 모터 연구의 시험 설계에서 차용한 방법이다. https://doi.org/10.18419/DARUS-3003 ; https://doi.org/10.3390/s26010078

## 5. (b,c) 크레인·반송 제어에서 가져오는 안정화 시간과 운전 창

Kosuke Matsui, Hidekazu Kajiwara (2022), Feedforward control input generation method for a crane system with restrictions on drive system, Mechanical Systems and Signal Processing 168(논문번호 108865), https://doi.org/10.1016/j.ymssp.2022.108865. 크레인 trolley의 일정 가감속 및 입력 전환 제약 아래 이송 후 잔류 흔들림을 줄이는 입력 생성법을 시뮬레이션과 실험으로 평가했다. 실제 실험 파라미터의 수치 원문은 이번에 확인하지 못했으므로 not found.

2024년 Comparative analysis on the performance of different types of input- and command-shaping controllers in minimizing payload residual vibration of an overhead crane with an inclined supporting track, International Journal of Mechanical System Dynamics 4(1), 22–33, https://doi.org/10.1002/msd2.12095. 경사진 trolley 경로에 대해 기존 및 새로운 입력 shaping을 수치 및 실험적으로 비교한다. 저자 전체 명단은 이번 접근에서 확인하지 못하여 not found. 이 연구는 경로 조건이 바뀌면 진동 모델과 제어 성능도 달라질 수 있음을 다룬다.

팔레트가 지그에 단단히 고정된 강체면 기본 모델에서 진동 상태를 생략한다. 다만 실제 측정에서 팔레트 정지 후 공작물이 흔들려 인계를 지연시키는 경우, 별도의 선형 1모드 근사를 검토할 수 있다. 예를 들어 공작물과 지그 사이 상대변위 y(m)에 대해:

$$\ddot y+2\zeta\omega_n\dot y+\omega_n^2y=-a_p(t),$$

$$\omega_n=\sqrt{k/m_{eff}},\qquad \zeta=c/(2\sqrt{k m_{eff}}).$$

k N/m, c N·s/m, m_eff kg, omega_n rad/s, zeta 무차원. 기저 가진 단일 질량-스프링-감쇠계의 직접 도출 식이며 크레인의 현수하중 모수를 사용한 식이 아니다. 자유 진동 구간(0<zeta<1)에서 진폭 포락선을 $Y_0 e^{-\zeta\omega_n t}$로 놓으면, 진폭 제한 $Y_{tol}>0$까지의 안정화 시간 상한 근사 $T_{settle}\approx \max(0,\ln(Y_0/Y_{tol})/(\zeta\omega_n))$를 사용할 수 있다. 다중모드, 충격, 실제 클램프, 비선형 접촉이 강하면 실패한다. 해당 지그의 k,c, m_eff, Y0 실측값은 not found. 방법 참고 https://doi.org/10.1016/j.ymssp.2022.108865 ; https://doi.org/10.1002/msd2.12095

운전 창에 대한 제안: (1) 단일 접촉 마찰 구간, (2) 저속 마찰 이력, (3) 구동력 포화, (4) 기계식 스토퍼 충돌, (5) 지그 진동, (6) 복수 팔레트 접촉 및 환경 변화는 서로 다른 모델 필요조건이다. 실험에서 확인된 m,L,V,A,D,J, 표면·온도·습도·적재 위치의 범위를 메타데이터로 저장하고 범위 밖 입력은 별도 상태로 보고한다. 공통 물리 엔진은 각 모델의 운전 창을 조합할 수 있지만, 다른 장비에서 사용한 계수를 유효 범위로 자동 상속해서는 안 된다.

## 6. (d) 새로 확인한 공개 궤적 및 반복성 자료

### 6.1 데이터 위치·계측·활용 수준

| ID | 저자/연도/형태 | 실제 자료 위치와 확인 내용 | 계측 불확도 및 전용 제한 |
|---|---|---|---|
| AD-D1 | Hinze & Zeh, 2022, DaRUS V1 | https://doi.org/10.18419/DARUS-3003 ; 공개 목록의 const_v*.mat, const_vel*.mat, F_mot_sine*.mat, sweep_F_add*.mat, vel_sweep*.mat 및 Readme.md. 예: const_v_1.mat | 볼스크루 마찰/힘 식별; 정확한 채널별 계측 불확도·동일 정지 위치 반복 CSV not found. 직접 열기 캐시 실패, 파일 목록/설명 확인 |
| AD-D2 | Aboul-Enein, Medeiros, Shah, Li-Baboud, Bostelman, Virts, 2024, NIST AMS 100-57; 실험 2022 | https://doi.org/10.18434/mds2-3061 ; https://catalog.data.gov/dataset/continuous-mobile-manipulator-performance-experiment-02-01-2022 ; 보고서 §4.2는 수집 행렬·로그·교정 파일 구조, §5 Table 4–5는 실험별 응답값, Table 8은 시각 동기화 기록을 설명 | §3.3의 정적 OTS 측정 불확도 0.022 mm는 기존에 확립된 해당 계측계의 값; 동적 전체 위치계 불확도로 일반화 금지. 연속 로봇 검색 실험이며 자유 팔레트 반복 정지 자료 아님. https://doi.org/10.6028/NIST.AMS.100-57 |
| AD-D3 | Barros, Appel, Kuhlenkötter, 2026, RMPD Zenodo v1; Barros, Appel, Thomas, Kuhlenkötter, 2026, IJAMT 145, 4201–4221 | https://zenodo.org/records/18549433 ; samples.zip(4.0 MB), schema_rmpd.sql(28.6 kB), rmpd.dump(28.1 GB). motion.traj_position_cmd, traj_pose_act, traj_pose_act_raw, traj_vel_cmd, traj_vel_act, traj_accel_cmd, traj_accel_act, traj_metadata | Leica AT960 레이저 트래커 1000 Hz, 명령은 로봇 제어기에서 기록. 해당 배치의 외부 측정 전체 불확도·자유 팔레트의 반복 정지 실측 자료 not found. https://doi.org/10.1007/s00170-026-18597-2 |
| AD-D4 | Hose, Brunzema, Subhasish, Trimpe, 2026, arXiv 프리프린트 및 Zenodo v2 | https://zenodo.org/records/18260659 ; data.zip 3.9 GB. 논문 HTML Table II의 _time, /q_DR/*, /dq_DR/*, /ddq_DR/*, /tau_DR_command/*, /setpoint/*, /vicon_position/*, battery/voltage. Fig. 3 홀드아웃 롤아웃 비교 | 바퀴 신호 1000 Hz, 외부 Vicon 위치 100 Hz, 토크 명령 167 Hz. 전역 좌표 오차의 교정된 전체 불확도 및 정지 반복 시험 not found. 불안정한 밸런싱 로봇이며 팔레트 아님. https://arxiv.org/html/2601.11394v1 |
| AD-D5 | Riise & Pierce, 2017, University of Strathclyde (선행 공개 자료) | https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f ; Kuka_RAW.csv, Leica_RAW.csv, Vicon_RAW.csv, Kuka_cut.csv, Leica_cut.csv, Vicon_cut.csv, kuka_path.txt 및 README.txt. 로봇 엔코더 기반 XYZ와 독립 레이저·사진계측 위치 | README 직접 접근 403, 반복별 정확도/불확도 수치 not found. ISO 9283 기반 로봇 시험으로 자료 설명 확인. https://pureportal.strath.ac.uk/en/datasets/dataset-for-pose-accuracy-and-repeatability-study-of-a-kuka-kr5-r/ |
| AD-D6 | Bostelman, Li-Baboud, Legowik, Hong, Foufou, 2017, NIST TN 1965 (선행) | https://doi.org/10.6028/NIST.TN.1965 ; NIST 실제 CSV 링크 목록 https://www.nist.gov/el/intelligent-systems-division-73500/mobile-manipulator-performance-measurement-data-set ; 예: https://s3.amazonaws.com/nist-el/mmpm/NIST_Data-MMPerfMeas/192.168.160_position8Mar2017-1123.csv ; https://s3.amazonaws.com/nist-el/mmpm/NIST_Data-MMPerfMeas/data_2017-03-08_11.21.21_circle.csv | AGV, 로봇 팔, OTS의 시간 동기화된 데이터. 링크 목록 직접 확인, 파일별 정지 판정·정확한 대응 시간축 및 불확도는 이번 미분석. 자유 팔레트 원시표 아님 |

파일 용량은 공개 저장소 표시값이며 실제 다운로드 및 압축 해제는 이번에 하지 않았다. CSV 존재 자체가 입력, 외부 계측, 반복 정지, 불확도까지 모두 맞추었다는 의미가 아니다. 직접적인 대상 자유 팔레트의 완전한 네 가지 조건을 만족한 자료는 not found.

### 6.2 2026년 RMPD가 바꾸는 점

Barros, Appel, Thomas, Kuhlenkötter (2026-06-30), Data-driven trajectory performance prediction for industrial robots via multi-modal retrieval, International Journal of Advanced Manufacturing Technology 145, 4201–4221. https://doi.org/10.1007/s00170-026-18597-2 ; 데이터 https://zenodo.org/records/18549433

RMPD v1은 ABB IRB 4400 단일 플랫폼의 31,025개 궤적, 103,073개 세그먼트, 12–22 kg 탑재하중을 기록했다고 공개한다. 위치뿐 아니라 속도, 가속도, 명령 및 외부 실측을 나누어 저장한다. 논문의 §5.2, Table 3은 별도 500개 궤적에 대한 평균 TCP 경로오차 예측을 비교하였다. 수치의 대상은 **평균 경로오차를 예측한 잔차**이지 실제 로봇 자체의 정지 오차도 팔레트 오차도 아니다.

| 방법 | MAE (mm) | RMSE (mm) |
|---|---:|---:|
| 전체 평균으로 예측 | 0.108 | 0.141 |
| scalar-feature kNN, K=50 | 0.065 | 0.084 |
| CNN+MLP 지도학습 | 0.043 | 0.055 |
| 임베딩 후보 검색 후 Shape DTW | 0.023 | 0.041 |

출처: 해당 논문 §5.2.1, Table 3 및 Figure 9, https://link.springer.com/article/10.1007/s00170-026-18597-2 . 논문은 세그먼트 수준의 검색과 시공간 정렬이 이 예측 과제에서 유용하다고 보고한다. 특정 로봇 내의 평가이며 다른 플랫폼·재질·자유 마찰 이송에 대해 성립한다는 결론은 없다.

이식할 수 있는 축약 잔차 모델(자체 제안):

$$\hat e_x(z)=e_{phys}(z)+\frac{\sum_{i\in\mathcal N(z)}w_i r_i}{\sum_{i\in\mathcal N(z)}w_i},\quad r_i=e_{obs,i}-e_{phys,i}.$$

여기서 z는 접촉쌍·장비·m,L,V,A,D,J·접근방향·환경의 특성벡터, $r_i$ mm, $w_i\ge0$는 무차원 유사도 가중치. 단순 모델로는 정규화된 특성 거리 d_i에 대해 $w_i=1/(d_i+\epsilon)$; $\epsilon>0$은 무차원 작은 상수. 물리 모델을 유지하면서 유사 조건의 관측 잔차로 제한적 보정한다. 데이터가 충분하지 않으면 보정을 하지 않거나 unknown으로 표시한다. 학습/검증을 같은 궤적의 시간 샘플로 무작위 분할하면 시간 상관과 반복 세그먼트가 섞일 수 있으므로 팔레트 ID, 날짜 및 조건 단위로 분리한다.

**중요:** DTW 시간 정렬을 적용하면 형상이 유사해 보여도 시간 지연이 가려질 수 있다. 경로 형태 검색에는 사용할 수 있지만 사이클 시간 및 실제 제동 시작 시각의 평가를 대체하지 않는다. 시간 오차의 채점은 원래 시간축에서 한다. 모델의 잔차 보정이 물리적 슬립 계수를 식별하는 것도 아니다.

### 6.3 2026년 Mini Wheelbot의 실제 데이터 구조

논문 Table II에는 _time(s), 바퀴각(rad), 각속도(rad/s), 각가속도(rad/s²), 실제 Vicon 전역 위치(m)가 제공된다. Table II의 바퀴 관련 신호는 1 kHz, Vicon 위치/자세는 100 Hz, 토크 명령은 167 Hz, 전압은 0.5 Hz이다. 로깅은 1 kHz지만 모든 센서 값이 매번 새로 갱신되는 것은 아니다. 하드웨어 ID, 표면, 실험 중 crash 여부가 JSON 메타데이터에 기록된다. Fig. 3에서 저자는 학습 모델의 별도 궤적 다단계 롤아웃 예를 제시한다. https://arxiv.org/html/2601.11394v1 ; https://zenodo.org/records/18260659

이것을 공통 물리 엔진의 로그 규격으로 차용한다. 각 신호의 측정 시각, 갱신 여부, 원래 단위 및 좌표계를 저장한다. 하나의 무작위 슬립값을 틱마다 새로 뽑는 대신 표면/팔레트/일자 조건과 같은 반복 단위의 공통 잠재변수와 실제 시간 상관을 고려한다. 하지만 이 로봇의 각속도에서 자유 팔레트의 μ를 도출하거나 충돌/균형 실패를 팔레트의 정지 실패 분포로 전용하는 것은 근거 부족이다.

### 6.4 반복 정지 위치에 대한 추가 증거의 정확한 한계

NIST의 2016년 SPIE 선행 논문 §4.2.1과 Figure 5는 fork형 AGV의 도킹 경로와 시험을 제시한다. 포크 끝을 지그 중심 부근 약 10 mm 범위에 반복 정렬했다고 보고한다. 내비게이션 센서의 제조사 각 정확도 1 mrad를 해당 기하에 적용한 0.5 mm 예상치는 시스템 전체 정지 오차와 별개라는 점을 저자들이 지적한다. 반복별 좌표 원시표, 정확한 반복 횟수 및 전체 외부 불확도는 해당 절에서 not found. https://doi.org/10.1117/12.2228464 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920616

2017 NIST TN 1965와 Strathclyde 원시 CSV는 외부 위치계와 장비 기록을 짝지을 수 있는 별도 후보이다. 그러나 파일을 직접 파싱하고 반복마다 정지 좌표를 추출한 것은 아니므로 위치 반복도 수치를 이 보고서에 쓰지 않는다. https://doi.org/10.6028/NIST.TN.1965 ; https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f

## 7. (e) 통계·ML 분야에서 가져오는 홀드아웃과 수락기준

### 7.1 측정값을 보기 전에 정하는 반복 성공 신뢰도

2021 F3499-21은 시험 요구자가 반복 성공에 대한 신뢰도와 성공 가능성을 정하도록 하는 시험 원칙을 공개 소개하고 있다. https://store.astm.org/f3499-21.html . 이를 일반 이항 모형으로 해석한 자체 계산은 다음과 같다. 독립적이고 동일한 성공 확률 p를 가진 반복에서 n회 모두 성공할 확률은 $p^n$. 귀무 가설 p≤R을 유의수준 $\alpha=1-C$로 기각하기 위한 모든 성공 조건은

$$n\ge\left\lceil\frac{\ln(1-C)}{\ln R}\right\rceil,\qquad 0<R,C<1.$$

R은 목표 성공 확률, C는 단측 신뢰수준, n은 독립 시도 수. 모두 성공한 경우 exact one-sided 하한은 $p_L=\alpha^{1/n}$이다. 이는 이항 분포로부터 유도한 값이며 ASTM 전문의 규정 표를 그대로 옮긴 것이 아니다.

| 목표 성공확률 R | 신뢰수준 C | 필요 연속 무실패 반복 n (독립 가정) |
|---:|---:|---:|
| 0.90 | 0.95 | 29 |
| 0.95 | 0.95 | 59 |
| 0.99 | 0.95 | 299 |

30회 모두 통과한 실험의 95% 단측 하한은 약 0.905이지 1.000이 아니다. 표의 값은 수학적 계산이다. 팔레트 하나를 연속 반복하거나 온도·마모 상태가 공통이면 독립성 가정이 약해진다. 따라서 실제 현장에서는 날짜/팔레트/배치 단위 독립성, 블록별 통과율, 실패의 군집성 및 환경 조건을 같이 기록해야 한다. 표의 숫자는 본 프로젝트에 강제할 채택 기준이 아니다. 실제 요구 R,C는 not found.

### 7.2 2023년 conformal prediction을 이용한 잔차 구간

Anastasios N. Angelopoulos, Stephen Bates (2023), Conformal Prediction: A Gentle Introduction, Foundations and Trends in Machine Learning 16(4), 494–591, https://doi.org/10.1561/2200000101 ; 저자 공개 버전 https://arxiv.org/abs/2107.07511 . 이 방법은 교환가능한 보정 데이터와 새로운 표본에 대해 유한 표본의 주변적 포괄률을 구성하는 방법이다. 장비 마모나 새로운 표면으로 분포가 바뀌면 동일 보장을 주장할 수 없다.

Rina Foygel Barber, Emmanuel J. Candès, Aaditya Ramdas, Ryan J. Tibshirani (2023), Conformal prediction beyond exchangeability, Annals of Statistics 51(2), 816–845, https://doi.org/10.1214/23-AOS2276 . 교환가능성이 위반되는 상황의 포괄률 문제를 다룬 연구다. 단지 가중치·시간 감쇠를 추가하면 임의의 공정 변화에서도 보장이 복구된다고 해석하지 않는다.

본 모델에서 물리 또는 보정된 점예측 $\hat e_x(z)$를 별도 학습 데이터로 고정하고, n_cal개 교환가능한 보정 시도의 잔차 $s_i=|e_i-\hat e_x(z_i)|$ mm를 정렬한다. 목표 오포괄률 alpha에 대해

$$k=\lceil(n_{cal}+1)(1-\alpha)\rceil,\quad q_\alpha=s_{(k)},$$

$$C_\alpha(z)=[\hat e_x(z)-q_\alpha,\ \hat e_x(z)+q_\alpha].$$

k가 n_cal보다 크면 무한 반경을 쓰는 정의를 적용한다. q 단위 mm. 교환가능성 등 조건 아래 새 시도의 위치오차가 이 구간에 들어갈 주변적 확률은 적어도 $1-\alpha$이다. 모든 부하별 조건부 보장이 아니다. 실제 홀드아웃 포괄률은 $N_{covered}/N_{valid}$, 전체 시작 중 실패율은 $N_{failed}/N_{start}$로 별개 기록하고 구간 폭(2q, mm)도 보고한다. 넓은 구간의 높은 포괄률만으로 유용하다고 판정하지 않는다.

시간과 위치를 동시에 관리할 경우 단위 정규화 점수의 제안: $s_i=\max(|r_{x,i}|/\epsilon_x,|r_{T,i}|/\epsilon_T)$, $\epsilon_x$ mm, $\epsilon_T$ s. q는 무차원. 사전 결정한 오차 예산에 대해 동시에 두 출력의 예측구간을 구성할 수 있다. 예측구간이 실제 인계 허용창을 벗어나면 해당 조건의 예측 기반 최적화는 보류한다. 이는 위 conformal 원리에서 이 보고서가 도출한 응용이며 해당 팔레트에서의 경험적 포괄률은 not found.

### 7.3 홀드아웃 계약 H-AD1 — 실제 팔레트에 대한 사전 등록 시험

**설계 예시, 실험 미실행.** 기존 M118의 H0/H1/H2 구분을 유지하되, 아래는 저크와 저속 제동 계수가 시간·정지오차에 미치는 영향을 분리하려는 새 사례다. 사용자 장비의 정격이 주어지지 않았으므로 가상 수치이며 실제 장비에서는 안전한 정격에 맞추어 동결한다. 실측을 보기 전에 최종 허용오차를 승인하는 사람/공정이 필요하다. 근거: https://www.roboticsproceedings.org/rss17/p015.html ; https://store.astm.org/f3499-21.html ; https://doi.org/10.6028/NIST.AMS.100-57

| 항목 | 개발/식별 | 홀드아웃 |
|---|---|---|
| 팔레트/표면 | 별도 시편 A,B, 접촉재 ID 및 환경 기록 | 보지 않은 시편 C, 동일 접촉재 범위, 다른 날짜 |
| 질량 m | 예: 4,8 kg | 6 kg |
| 이동 L, 제한 V | 예: 0.6,1.2 m, 0.2,0.4 m/s | 0.9 m, 0.30 m/s |
| A,D,J | 별도 sweep으로 효과 식별 | A=D=0.60 m/s², J=3 m/s³ |
| 제동 및 센서 | 별도 I/O step 및 엔코더/외부 계측에서 지연, 마찰, 눈금 식별 | 독립 실측 결과를 입력에 섞지 않음 |
| 반복수 | 개발 데이터와 별도의 보정 데이터 | 예: R=.95,C=.95 독립 가정의 59회 무실패 시험 목표, 블록 의존성이 있으면 재설계 |
| 예측값 | 계수 및 모델 버전 동결 | $\hat T_{move},\hat T_{service},\hat x_{stop},\hat e_x,\hat x_p(t),\hat v_p(t)$ 및 실패 예상 |

H-AD1 명령 기준 이력은 2.2의 가상 S-curve 계산을 사용한다. t=0 출발, (x,v,a)=(0,0,0). t∈[0,0.2) j=+3, [0.2,0.5) j=0, [0.5,0.7) j=−3, [0.7,3.0) j=0 및 a=0, [3.0,3.2) j=−3, [3.2,3.5) j=0, [3.5,3.7) j=+3, 이후 0. 단위는 s 및 m/s³. 기준 구동면의 $x_b(3.7)=0.9$ m, $v_b=a_b=0$, $T_{ref}=3.7$ s. 이 구간 이력은 정확한 이상 운동학 검증값이지 물리 팔레트 정지오차를 0 mm로 선언하는 값이 아니다.

센서 트리거가 별도로 있는 제어기라면 명령 시간 고정 시험과 센서 기반 트리거 시험을 섞지 않는다. 추가 H-AD2를 사전 등록하여 동일한 정속 속도 u, 독립 측정 지연 $\hat\tau$, 감속 A/J에 대한 3.1의 제동 거리 예측으로 트리거 위치를 설정한다. 각각의 입력 이력과 트리거 시각, 방향을 고정한다. 실제 구동면 이력을 입력으로 넣는 replay 검증과 명령만 넣고 구동면부터 예측하는 forecast 검증을 별도 결과로 등록한다.

실제 팔레트의 $\hat e_x$ 및 $\hat T_{service}$ 수치는 독립 계수(마찰, 지연, 필요시 감쇠)가 확보된 뒤 원시 출력 데이터를 열기 전에 계산해 저장한다. 현재 해당 계수 및 예측값/실측값은 not found. 실험 결과를 예시 수치로 대체하지 않는다.

### 7.4 외부 데이터의 홀드아웃 H-AD3 — 전용 가능한 부분만

RMPD samples.zip에서 공개된 6개 샘플 궤적은 자료 구조 smoke test에 적합하다. 본격 검증은 전체 데이터의 그룹을 사용하고 시험 전에 ID를 고정한다. motion.traj_position_cmd, traj_vel_cmd, traj_accel_cmd와 메타데이터만 입력으로 사용하고 traj_pose_act_raw, traj_pose_act, traj_vel_act는 관측용으로만 남긴다. 목표가 직선 구간이면 방향 단위벡터 $\mathbf d=(\mathbf x_{end}-\mathbf x_{start})/\|\mathbf x_{end}-\mathbf x_{start}\|$에서 $x_{\parallel}(t)=\mathbf d\cdot(\mathbf x(t)-\mathbf x_{start})$를 계산한다. 미리 정한 정지 속도 및 dwell 조건의 마지막 목표 좌표가 실제 데이터에 있을 때에만 정지오차를 계산한다. 블렌딩된 구간의 끝을 정지라고 가정하지 않는다. 시간 단위 및 좌표 변환은 파일 스키마를 검증 후 고정한다. 실제 샘플 ID, 정지 플래그 및 독립 결과는 이번 미다운로드로 not found. 이 시험의 목표는 **서보 및 측정 하위 모델**이지 자유 팔레트의 검증이 아니다. https://zenodo.org/records/18549433 ; https://doi.org/10.1007/s00170-026-18597-2

Wheelbot의 Table II와 Fig. 3은 같은 방법으로 다중 센서 시간 정렬·관측 식·롤아웃 모듈을 점검할 후보이다. 그러나 밸런싱 로봇은 상태 방정식이 달라 1차원 팔레트 모델의 종단 위치 오차를 직접 검증하는 데 사용하지 않는다. https://arxiv.org/html/2601.11394v1

### 7.5 오차 단위와 합격 기준의 분리

n은 예측-실측 유효 짝 수, N_start는 시작 시도 전체, $r_{T,i}=\hat T_i-T_i$ (s), $r_{x,i}=\hat e_i-e_i$ (mm).

$$\mathrm{MAE}_x=n^{-1}\sum |r_{x,i}|,\quad \mathrm{RMSE}_x=\sqrt{n^{-1}\sum r_{x,i}^2},\quad \mathrm{Bias}_x=n^{-1}\sum r_{x,i}.$$

시간에도 같은 정의를 쓰며 s 또는 ms로 표시. 정지오차 0 mm를 분모로 하는 백분율은 정의되지 않으므로 사용하지 않는다. 반복도는 동일 조건의 실제 정지오차 $e_i$의 표준편차와 평균으로 별도 보고한다. 공정 합격률은 실제 인계 가능 및 시간 제한과 위치 제한을 모두 만족한 시도 / 전체 시작. 모델 합격률은 예측과 실측의 사전 정의 차이 기준을 만족한 시도 / 전체 시작. 둘의 분모를 임의로 교환하지 않는다.

예시 사전 계약: 다음 공정의 실물 인계 요구 ±4 mm, 모델 위치 오차 예산 1.5 mm, 시간 예산 0.05 s로 **가정**한다. 확장 측정불확도 U_x=0.4 mm, U_T=0.005 s가 독립 교정으로 확인되었다고 가정할 때 보수적 단일 시도 판정식:

$$|r_x|+U_x\le1.5\ \mathrm{mm},\qquad |r_T|+U_T\le0.05\ \mathrm{s}.$$

이에 따른 잔차 가드밴드는 1.1 mm 및 0.045 s. 위 값은 가상 의사결정 예산이지 연구에서 보고한 허용치가 아니다. 실물 조건은 $|e_x|+U_x\le4$ mm와 현장 지정 인계 시간 조건을 별도로 판정한다. 불확도가 정규 분포인지, 확장계수와 상관은 무엇인지, 각 센서 불확도와 모델 예측 분포가 다른지를 문서화한다. 실험 데이터 또는 사용 목적의 요구 정밀도 없이 합격 기준을 사후 설정하지 않는다. 기존 M118의 불확도 원칙에 이웃 AGV의 시험 요구자 신뢰도 원칙을 더한 제안이다. https://store.astm.org/f3499-21.html ; https://doi.org/10.6028/NIST.AMS.100-57 ; https://physics.nist.gov/cuu/Uncertainty/typeb.html

## 8. (b,c,e) OR 및 비용 최적화 — 시간 최소화와 실제 인계의 비용은 다르다

Ziyan Zhao, Qi Jiang, Shixin Liu, MengChu Zhou, Xiaochun Yang, Xiwang Guo (2024), Energy, cost and job-tardiness-minimized scheduling of energy-intensive and high-cost industrial production systems, Engineering Applications of Artificial Intelligence 133 Part E, 108477. 산업 에너지·비용·효율의 다목적 스케줄링을 혼합정수 최적화로 다룬다. 해당 논문의 공장 비용이나 계수를 팔레트에 전용하지 않는다. https://doi.org/10.1016/j.engappai.2024.108477

이웃 분야의 최적화 관점에서 저크 및 가속도를 높여 단일 이동시간을 줄이는 것만으로 전체 공장 생산성과 품질이 향상되는지 알 수 없다. 본 모델의 제안 목적 함수는 다음과 같다.

$$\min_{\theta=(V,A,D,J,x_{trigger})}\ \mathbb E[c_tT_{service}+c_E E_{el}+c_f I_{fail}],$$

$$P(\mathrm{ready}\land |e_x|\le e_{tol}\land T_{service}\le T_{max})\ge R_{req},\quad\theta\in\mathcal D_{validated}.$$

c_t 원/s, c_E 원/J, c_f 원/실패, $I_{fail}$ 0 또는 1, e_tol mm, T_max s, R_req 무차원, D_validated는 장비의 확인된 운전 창. $E_{el}=\int_{t_0}^{t_{ready}}P_{el}(t)dt$ J, kWh는 J/3.6e6. 순에너지와 총 소비/회생량 구분. 필요하면 공압을 표준상태 환산 체적과 공급 비용으로 별도 기록한다. 비용·실패의 분포와 해당 설비 계수는 not found이므로 실제 최적값은 계산하지 않는다.

공장 이벤트 엔진은 T_service 및 인계 결과를 다음 공정의 시작/차단 이벤트에 전달한다. 개별 물리 단계가 빠르더라도 인계 실패나 재시도, 대기열과 공유 장비의 점유가 달라질 수 있으므로 공장 레벨 비용과 별도로 검증한다. 이 제약/목적식은 제조 스케줄링과 AGV 반복 시험을 참고한 자체 설계이며 기존 물류 시뮬레이터의 특정 시간 틱을 제조 이송에 강제한 것이 아니다. https://doi.org/10.1016/j.engappai.2024.108477 ; https://store.astm.org/f3499-21.html

## 9. 2021–2026 발전 연표와 채택 순서

| 연도 | 확인된 발전 | M118에서의 가치 | 원문 |
|---|---|---|---|
| 2021 | Berscheid & Kröger, RSS XVII, 상태 간 저크 제한 실시간 궤적; ASTM F3499-21 도킹 시험 | 계획과 실제 응답 분리, 위치 인계 반복 성공 | https://www.roboticsproceedings.org/rss17/p015.html ; https://store.astm.org/f3499-21.html |
| 2022 | Kim et al., IEEE TVT, 실제 열차 정위치 정차; Hinze & Zeh, 공개 마찰 식별 자료; Matsui & Kajiwara, 크레인 입력 제약 | 지연 계측, 별도 식별, 정지 이후 진동 | https://doi.org/10.1109/TVT.2022.3158370 ; https://doi.org/10.18419/DARUS-3003 ; https://doi.org/10.1016/j.ymssp.2022.108865 |
| 2023 | Li & Peng, 적분형 모터 파라미터 식별; Angelopoulos & Bates, conformal 입문; Barber et al., 교환가능성 위반 | 엔코더 양자화 고려, 검증된 분포 내 예측구간 | https://doi.org/10.1016/j.ijnonlinmec.2023.104386 ; https://doi.org/10.1561/2200000101 ; https://doi.org/10.1214/23-AOS2276 |
| 2024 | NIST AMS 100-57 연속 로봇 위치 평가 및 실험 데이터; Suzuki & Suzuki 운전 기록 분석; Zhao et al. 다목적 제조 스케줄링 | 원시 로그·환경·실험 설계, 이벤트 지연, 공장 비용 제약 | https://doi.org/10.6028/NIST.AMS.100-57 ; https://doi.org/10.11443/jphf.29.1_35 ; https://doi.org/10.1016/j.engappai.2024.108477 |
| 2025–2026 | Cardona Soto et al., Sensors 2026(2025년 공개), 모터 입력 방식 비교; Barros et al., RMPD 및 IJAMT; Hose et al., 동기화 로봇 자료 프리프린트 | 조건별 파라미터 확인, 실측 궤적의 세그먼트별 검색, 채널별 갱신율 | https://doi.org/10.3390/s26010078 ; https://zenodo.org/records/18549433 ; https://doi.org/10.1007/s00170-026-18597-2 ; https://arxiv.org/abs/2601.11394 |

구현 제안(기존 모델을 순차 확장): K0 가속 제한 해석 회귀시험 → K1 선택형 저크 제한 및 상태 연속성 → P1 구동/실물 좌표 분리·힘 및 지연 식별 → P2 필요할 때만 마찰 이력 또는 진동 → U1 조건별 보정 및 독립 구간 평가 → V1 실제 인계 시험. 공통 엔진은 계수, 단위, 좌표계, 상태 소유자, 시간, 초기 상태, 센서 모델, 실행 가능한 운전 창 및 검증 상태를 함께 저장하고 스냅샷에 마찰 내부상태/잔류 진동/센서 대기 이벤트를 포함한다. 검증되지 않은 계수는 scenario_only 또는 unknown으로 표시한다. 이 순서는 방법론 및 자료구조를 조사 결과로부터 이식한 제안이며 구현·성능 시험은 아직 하지 않았다.

## 10. 최종 판단과 미확보 항목

확립된 것: 구간별 운동학의 해석 적분, 조건부 제동거리 및 민감도, 독립 이항 반복 시험 계산, 교환가능성 가정 아래 split conformal 예측구간. 산업적으로 문서화된 실무: 로봇의 저크 제한 계획 및 도킹 성능 시험의 사전 요구 정의. 조건부 또는 장비별 실증: 마찰 식별 모델의 성능, 열차 제동 제어, 크레인 진동 제어, 로봇 궤적 검색의 예측 정확도. 이웃 분야의 특정 계수, 모델 성능과 정지 위치 분산을 팔레트에 일반화하는 주장은 채택하지 않는다.

not found: 실제 장비의 접촉 재질별 독립 μ_s/μ_k 범위와 검증된 LuGre 계수, 유효 저크/제동 지연 범위, 센서 해상도 및 동적 불확도, 동일 자유 팔레트의 원시 명령+구동면/팔레트 독립 이력+반복 종단 위치+계측 불확도 완전 묶음, 제품의 사전 정해진 품질/시간/신뢰도 요구 및 실측 홀드아웃 결과. 따라서 기본 모델의 코드 구현·다른 분야 자료를 활용한 하위모델 시험과 실제 공정 물리의 승인 단계를 구분해야 한다.

## 11. 권고-출처 URL 대응표 — 이 관점으로 우리 사례에서 바뀌는 것

| 변경 ID | 우리 사례의 변경 사항 | 근거 원문 URL |
|---|---|---|
| M118-AD01 | 기존 가속 제한 모델은 유지하고 선택형 저크 제한 OTG 및 상태 (x,v,a)를 추가 | https://www.roboticsproceedings.org/rss17/p015.html ; https://docs.ruckig.com/ |
| M118-AD02 | 센서-드라이브 지연과 실제 감속을 별도 식별하고 제동 여유를 계산 | https://doi.org/10.1109/TVT.2022.3158370 ; https://doi.org/10.11443/jphf.29.1_35 |
| M118-AD03 | 명령/구동면/실제 팔레트 위치를 분리, 시간축 및 센서별 갱신율을 보존 | https://doi.org/10.6028/NIST.AMS.100-57 ; https://arxiv.org/html/2601.11394v1 ; https://doi.org/10.15129/8b4f29a0-4985-4281-9677-8bf73991ab6f |
| M118-AD04 | 정속·저속·가감속 식별을 분리하고 힘 적분으로 보정; 실제 저속 이력이 필요할 때만 LuGre | https://doi.org/10.18419/DARUS-3003 ; https://doi.org/10.1016/j.ijnonlinmec.2023.104386 ; https://doi.org/10.3390/s26010078 ; https://doi.org/10.1109/9.376053 |
| M118-AD05 | 모터의 토크 마찰계수와 자유 팔레트 마찰계수를 구분하고 검증 운전 창을 기록 | https://doi.org/10.3390/s26010078 ; https://doi.org/10.18419/DARUS-3003 |
| M118-AD06 | 실제 이동시간과 잔류 진동/인계 안정화 시간을 분리, 필요할 때만 추가 동역학 | https://doi.org/10.1016/j.ymssp.2022.108865 ; https://doi.org/10.1002/msd2.12095 |
| M118-AD07 | 독립 목표좌표, 접근 조건, 성공률, 시도 수와 신뢰도 계약을 사전 고정 | https://store.astm.org/f3499-21.html ; https://doi.org/10.1117/12.2228464 |
| M118-AD08 | 신규 공개 데이터의 입력·실측·세그먼트를 저장하고, 검색 기반 잔차 보정은 동일 장비 범위에서만 사용 | https://zenodo.org/records/18549433 ; https://doi.org/10.1007/s00170-026-18597-2 ; https://zenodo.org/records/18260659 |
| M118-AD09 | 보정용·검증용 그룹 분리, 예측구간 포괄률 및 폭을 보고, 분포 변화 시 보장 철회 | https://doi.org/10.1561/2200000101 ; https://doi.org/10.1214/23-AOS2276 |
| M118-AD10 | 외부 공개 자료 검증과 실제 팔레트 검증을 구분, 입력 이력 및 오차 예산 사전 동결 | https://doi.org/10.6028/NIST.TN.1965 ; https://doi.org/10.6028/NIST.AMS.100-57 ; https://store.astm.org/f3499-21.html |
| M118-AD11 | 에너지·시간 최적화에 실제 인계 성공 제약, 유효 운전 창을 포함 | https://doi.org/10.1016/j.engappai.2024.108477 ; https://store.astm.org/f3499-21.html |
