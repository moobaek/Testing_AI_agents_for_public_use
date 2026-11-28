---
id: M118-webgpt-critic
question_id: M118
domain: manufacturing-processes
source: webgpt-critic
title: 팔레트 직선 이송의 이동 시간과 정지 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PALLET_TRANSFER 행의 공정 모델·실측 연결 한계
---
# M118 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M118 반대 증거 보고서 — 직선 팔레트 이송: 최소 이동시간, 실제 정지오차, 마찰 모델의 실패 경계

조사일: 2026-11-29. 대상은 배터리·금속가공·도포·조립·반송 라인의 스테이션 간 직선 팔레트 이송이다. 기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M118/webgpt.md, 확인한 blob SHA 71c612a87cdb02888cfc43dd21cfeb1d80064fd3)를 읽고 M0 운동학, M1 일정 슬립비, M2 부착/슬립, M3 센서 트리거 제동, M4 스토퍼/위치결정의 기본 구성을 전제로 삼았다. 동일한 설명·카탈로그 목록을 다시 만들지 않고, 채택 시 틀릴 수 있는 주장과 반증 방법을 조사한다.

## 0. 요약: 기본 모델을 버리라는 결론이 아니라 검증 범위를 좁히라는 결론

**권고 판정: M0는 이상 운동시간의 해석 기준선으로 채택, 실제 이송시간 및 정지 오차의 보편 예측기로는 기각. M2/M3는 장비별 계수와 독립 위치 측정을 확보한 조건에서만 잠정 채택. 복잡한 마찰 모델이나 S-curve도 검증 없이 상위 모델로 승격하지 않는다.**

| 반증 대상 주장 | 확인한 반대 증거 | 우리 엔진의 판정 |
|---|---|---|
| 가속도·속도를 높이면 실제 사이클 시간이 항상 감소한다 | 유연 로봇의 실험에서 명령 이동시간이 더 긴 프로파일이 오히려 안정화 시간에서 이김. Cui, Fang, Gu (2025), Applied Sciences 15(4), 1791. https://doi.org/10.3390/app15041791 | 명령 종료와 실제 인계 완료의 시간 목적함수를 분리 |
| 엔코더가 정확하면 실제 팔레트 좌표도 정확하다 | 타이밍 벨트 축의 회전 엔코더-외부 선형 스케일 오차와 방향 의존 이력. Kılıç, Dölen, Koku (2010), Turkish Journal of Electrical Engineering and Computer Sciences 18(5). https://doi.org/10.3906/elk-0906-44 | 모터·구동면·팔레트·지그 좌표 분리 |
| Coulomb 법칙 하나면 정지 직전까지 충분하다 | 접촉시험에서 미끄럼 전 미소변위 및 stick-slip의 재현 실패. Liu et al. (2015), Mechanical Sciences 6, 15–28; Lima & Nicoletti (2026), Meccanica 61, 69. https://doi.org/10.5194/ms-6-15-2015 ; https://doi.org/10.1007/s11012-026-02134-2 | 정지 허용차에 미소 운동이 영향을 줄 때 조건부 모델 전환 |
| LuGre 또는 탄소성 모델을 쓰면 문제가 모두 해결된다 | LuGre의 비물리적 드리프트, 탄소성 모델의 특정 왕복 미끄럼 재현 실패, 두 계열 모두 실패한 실험 조건. https://doi.org/10.1109/TAC.2002.1000274 ; https://doi.org/10.5194/ms-6-15-2015 ; https://doi.org/10.1007/s11012-026-02134-2 | 정지 유지와 재출발 반증 시험을 필수화 |
| 회전수·전력·부하만 알아도 최종 정지오차를 유일하게 알아낼 수 있다 | 롤러의 견인력 실험은 접촉 재질과 하중을 구분하며, 위치 추적의 오차는 별도 관측량이다. Hrabovský et al. (2023), Measurement 217, 113092. https://doi.org/10.1016/j.measurement.2023.113092 | 전력 검증과 위치 검증을 별개로 유지 |

위 문헌의 실험 대상은 서로 다르다. 원래 M118에 해당하는 자유 팔레트의 동일 장치, 입력 이력, 실제 표면 속도, 독립 위치, 반복 정지점 및 전체 계측 불확도가 모두 짝지어진 공개 자료와 독립 재현 실패 논문은 이번 조사에서 **not found**이다. 유사 물리의 반증을 직접 팔레트 시험 통과/실패로 둔갑시키지 않는다.

### 0.1 조사 방법, 증거 분류와 접근 한계

일반 채팅의 웹 검색만 이용했다. 검색 축: conveyor stop sensor overrun/load; driven roller pulling force; timing belt transmission error/backlash; experimental comparison Coulomb/LuGre; residual vibration settling time; encoder/linear-scale trajectories; open conveyor tracking dataset. 학술지·저자기관 저장소·제조사 원문을 먼저 열고 본문, 식, 표 또는 확인 가능한 발행자 색인을 대조했다. 기존 보고서의 참고문헌 목록과 비교해 아래 신규 문헌을 중심으로 선택했다. 체계적 문헌고찰(PRISMA), 산업별 전수조사, 실제 장비 시험은 아니다.

- E1: 대상과 동일하거나 가까운 이송 기구의 실험(다른 설비로 계수 전용 금지).
- E2: 접촉 또는 운동제어라는 하위 물리에 대한 실험(대상 팔레트 검증 아님).
- E3: 제조사 운용 사례·설계 자료(독립 검증 아님).
- E4: 수학적 반례, 시뮬레이션 또는 검증 계약 제안(실측 아님).
- not found: 접근 가능한 근거를 확인하지 못함. 부재 또는 효과 없음의 증명이 아님.

Kılıç 및 Liu의 본문은 저자 공개본/미러 PDF의 텍스트로 읽었다. 원래 발행자 PDF 다운로드의 403/timeout, PDF 페이지 이미지 요청의 cache miss가 발생했다. Cui 등의 발행자 본문 열기는 429였으나 발행자 검색 색인에서 §5 결과와 표를 확인했다. Hrabovský와 Piątkowski의 세부 실험 표 전체는 접근하지 못했다. Zenodo 데이터는 공개 파일 목록과 스키마를 확인했으나 개별 CSV/ZIP 바이트를 내려받아 재현 계산하지 않았다. 따라서 미확인 원시값은 적지 않았으며 아래의 새 수치 반례는 논문 실측을 인용한 것이 아닌 명시된 가정의 해석적 도출이다.

## 1. (a) 경계를 잘못 정하면 정답이 틀려도 모델이 통과한다

### 1.1 다섯 좌표와 세 종료 시점

같은 직선 이동이라도 제어 지령 x_ref, 모터 엔코더 환산 x_m, 실제 벨트 표면 x_b, 실제 팔레트 기준점 x_p, 지그에 인계된 공작물 기준점 x_w를 각각 기록할 필요가 있다. x_ref−x_m이 작아도 x_m−x_b, x_b−x_p, x_p−x_w가 모두 작다는 결론은 성립하지 않는다. 이는 좌표 차의 항등식이다.

$$
x_w-x^*=(x_m-x^*)+(x_b-x_m)+(x_p-x_b)+(x_w-x_p)
$$

모든 x는 m, x*는 동일 기계 기준계의 목표 좌표. 직접 구동 캐리지에서는 x_b 대신 해당 전달부 좌표를 사용하거나 항을 생략한다. 자유 팔레트의 미끄럼을 직접 구동의 타이밍 벨트 탄성·백래시와 같은 계수로 나타내지 않는다. 실제로 Kılıç 등의 선형 스케일 실험은 모터와 캐리지의 위치 차를 보여 준다(§3–4, Fig. 7–15): https://doi.org/10.3906/elk-0906-44 . 기존 조사에서 인용한 별도 기구의 팔레트 재안착 연구도 인계 좌표가 독립적인 관측 대상임을 보여 준다: https://doi.org/10.1016/j.precisioneng.2002.11.003 .

제안 계약: t0는 이송 개시 승인, t_cmd는 명령 궤적 종료, t_stop은 실제 팔레트의 정지 조건 충족, t_ready는 실제 정지와 다음 공정 인계 조건을 모두 만족한 최초 시점이다. T_cmd=t_cmd−t0, T_ready=t_ready−t0 [s/시도]. T_ready를 t_cmd로 치환하면 안정화, 후속 위치결정, 실패를 관측하지 못한다. 유연축의 안정화와 실행시간의 실제 차이는 Cui et al. 2025, Table 4 참고: https://doi.org/10.3390/app15041791 .

### 1.2 무엇을 실측해야 반증 가능한가

| 채널 | 실측 계약(본 보고서 제안) | 잘못된 대체 측정의 위험 및 근거 |
|---|---|---|
| 총질량 m [kg], 하중 중심 위치 [m] | 빈 팔레트+지그+공작물을 각각 계량하고 합산; 적재 중심과 방향 기록, 실제 구동 롤러에 걸리는 하중 구분 | 총질량만으로 실제 접촉 수직하중을 안다고 가정할 수 없음. 재질·경사·하중 변화 실험: https://doi.org/10.1016/j.measurement.2023.113092 |
| 이동거리 L [m] | 고정 기준계에서 실제 시작 기준점과 목표점 사이 교정 측정, 센서 검출 모서리와 공작물 기준점을 구분 | 명목 피치 또는 기계 CAD 좌표는 실제 측정 좌표와 다를 수 있음. 선형 스케일의 Abbe 오프셋 사례: https://doi.org/10.3906/elk-0906-44 |
| a_cmd, a_b, a_p [m/s²] | PLC 속도·가감속·저크 설정, 엔코더 환산 실제 구동 속도 및 독립 팔레트 속도; 사전 고정한 추정법으로 구간 기울기 추출 | 명령과 물리적 가속의 차이 및 방향 전환 오차. https://doi.org/10.3906/elk-0906-44 |
| q_m, q_p [m/count 또는 m/pixel] | 실제 카운트 변환비, 외부 스케일의 눈금, 위치 교정 잔차, 장착각, 원시 샘플 주기 및 시간 동기화 | 해상도와 절대 정확도는 다름. https://doi.org/10.3906/elk-0906-44 ; https://www.renishaw.com/en/optical-encoders-frequently-asked-questions--34674 |
| F_t [N], N [N] | 실제 접촉쌍에서 수직력 및 견인력/미끄럼 개시력을 측정; 속도와 온도 및 표면 상태 태그 | 접촉 위치·힘 작용점 오프셋 및 기울어짐에 의한 힘 측정 오차. https://doi.org/10.1007/s11012-026-02134-2 |
| t_trigger, t_brake, t_ready [s] | 센서 에지, PLC 처리, 구동력/속도 감소 시점, 실제 정지 및 인계 시점을 동일 시계로 기록 | 외부 센서 정지 방식에서 속도와 적재량에 따라 오버런이 변한다는 제조사 사례. https://www.orientalmotor.com.sg/sg/solutions/casestudies/applications/16 |
| P_el [W], E_el [J] | 유효전력 시계열을 공정 경계에서 계측; 공회전·회생·다른 구역 부하 분리 | 부하에 따른 전력 측정은 가능하지만 위치 라벨이 아님. 롤러 논문의 5° 경사 전력 시험은 수평 정지 검증이 아님. https://doi.org/10.1016/j.measurement.2023.113092 |

위 계측 계약의 개별 장비 요구치와 허용 하중 중심 범위는 not found. 총질량을 저울로, 실제 접촉력은 별도의 힘센서로 구분하는 이유는 어떤 하중이 모터·벨트·팔레트 접촉에 들어가는지를 식별하기 위함이다.

### 1.3 외부 위치계도 절대 정답은 아니다

측정점과 관심 기준축 사이의 수직 오프셋 d [m], 작은 각도 오차 θ [rad]가 있으면 Abbe 오차의 1차 항은 e_A≈d θ [m]이다(기하학적 도출). 예를 들어 d=0.1 m, θ=0.001 rad를 가정하면 0.1 mm이다. 이는 예시이지 특정 팔레트의 측정값이 아니다. Kılıç 등의 §3–4에서는 서로 일치하지 않는 측정축 때문에 Abbe 항이 실제 관측 오차에 포함된다고 명시한다. https://doi.org/10.3906/elk-0906-44 .

샘플 간격 h [s], 반올림 눈금 q [m]에서 정지하지 않은 물체의 속도를 전진차분하면, 양자화 오차가 각 표본에서 ±q/2일 때 속도 오차의 최대 절댓값은 q/h [m/s]이다. 2차 차분 가속도에서는 2q/h² [m/s²]이다(삼각부등식으로 도출). h를 줄이는 것만으로 차분 가속도 추정이 좋아지는 것은 아니다. q=10 µm, h=1 ms라는 가정에서는 각각 0.01 m/s 및 20 m/s²의 최대 오차가 가능하다. 이 예시는 확률적 표준편차가 아니라 최악의 양자화 조합이며 실제 센서 사양이 아니다. 독립 위치계와 시간축의 교정 기록을 남기고, 구간 회귀·필터의 지연과 그 불확도도 함께 보고한다. 계측 불확도의 일반 근거: https://physics.nist.gov/cuu/Uncertainty/typeb.html .

## 2. (b) 표준 운동학에 대한 해석적 반례: 더 빠른 제동 명령이 더 느린 실제 정지를 만든다

### 2.1 기준식의 조건과 반증

기존 M0의 기준은 정지 출발/도착, 일정 실효 A,D>0 [m/s²], 속도 상한 V [m/s], 이동거리 L [m]이다. 피크속도 V_p=min(V, sqrt(2L/(1/A+1/D))), t_a=V_p/A, t_d=V_p/D, t_c=(L−V_p²/(2A)−V_p²/(2D))/V_p, T_cmd=t_a+t_c+t_d [s]. L>0에서 위 식은 삼각형·사다리꼴의 동일 운동학을 표현한다. 이는 조건 내 해석식이며, 실제 장비의 제약이 정확히 A,D에 반영됐다는 보증은 없다. 기준 출처(기존 문헌): Siemens AG, SIMOVERT MASTERDRIVES Motion Control Compendium, §11.2, https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf .

정속 상태에서 감속 명령을 낸다는 가정 아래, 수평 단일 접촉, 별도 가이드 저항 없음, 수직항력 N=mg, 초기 상대속도 0, 정마찰계수 μ_s, 동마찰계수 μ_k, g=9.81 m/s²를 둔다. 구동면 감속 D가 μ_s g보다 크면 팔레트는 구동면에 부착되어 있을 수 없다. 미끄럼 동안 팔레트 감속 d_p=μ_k g, 따라서 0<μ_k≤μ_s이고 재부착·외력이 없는 이 이상화 사례에서

$$
d_b=\frac{V^2}{2D},\qquad d_p^{(x)}=\frac{V^2}{2\mu_k g},
\qquad T_{p,\mathrm{brake}}=\frac{V}{\mu_k g}.
$$

d_b와 d_p^(x)는 각 정지거리 [m], T_p,brake는 팔레트 제동시간 [s]. 제동 시작점을 구동면 명령 거리로 잡고 x_b의 최종 목표를 L로 맞추면 실제 정지오차는

$$
e_{\mathrm{stop}}=\frac{V^2}{2}\left(\frac{1}{\mu_k g}-\frac{1}{D}\right)>0.
$$

D를 더 높이면 위 오차는 증가한다(편미분 V²/(2D²)>0). 반대로 부착 여유가 충분하고 실제 감속이 명령과 일치한다면 D 증가가 이동시간을 줄이는 M0 결론은 성립한다. 이 반례는 기존 모델의 마찰 관계를 사용한 수학적 결과이다. 마찰 법칙 근거: https://openstax.org/books/university-physics-volume-1/pages/6-2-friction .

### 2.2 사전 고정할 수 있는 수치 반례 H-C1

아래 숫자는 모두 연구 설계의 가상 입력이며 논문 또는 장비 정격의 실측 범위가 아니다. 수평 벨트, L=1.0 m, V=0.6 m/s, A=1.0 m/s², μ_s=0.25, μ_k=0.20, m=6 kg, x_p=x_b=0, v_p=v_b=0, 센서 지연·외부저항·저크·정지 후 진동 없음. 구동면은 명령과 정확히 일치한다고 가정한다. 가속은 μ_s g=2.4525 m/s² 미만이므로 부착; 제동 두 조건만 변경한다. 해석 결과를 반올림 표시한다.

| 항목 | 느린 제동 D=1.5 m/s² | 빠른 제동 D=4.0 m/s² |
|---|---:|---:|
| 가속시간 [s] | 0.6000 | 0.6000 |
| 정속시간 [s] | 1.1667 | 1.2917 |
| 제동 시작 위치 [m] | 0.8800 | 0.9550 |
| 구동면 정지시간 T_cmd [s] | 2.1667 | 2.0417 |
| 팔레트 실효 감속 [m/s²] | 1.5000 | 1.9620 |
| 실제 팔레트 정지시간 [s] | 2.1667 | 2.1975 |
| 실제 팔레트 최종 위치 [m] | 1.0000 | 1.0467 |
| 실제 목표 대비 정지오차 [mm] | 0.0 | +46.7 |

M0만 보고 고르면 빠른 제동을 선택하지만 위 가정에서는 빠른 제동 팔이 약 30.8 ms 더 늦게 실제로 정지하고 목표를 약 46.7 mm 벗어난다. 인계 허용 위치가 그보다 좁으면 아예 인계 실패이다. 이는 **최적 정책 순위의 해석적 역전**이지 실제 장비에서 관찰한 효과가 아니다. 입력값의 실험적 타당성과 적용 가능 장비는 not found. 식의 근거는 §2.1과 https://openstax.org/books/university-physics-volume-1/pages/6-2-friction 이며, 수치는 그 가정에서 직접 계산했다.

### 2.3 일정 슬립률과 평균 계수의 문제

w=v_b−v_p [m/s], s=w/v_b [무차원]를 v_b>0에서만 정의한다. 가속 중 w>0, 제동 중 w<0이 발생하면 두 구간의 부호가 상쇄될 수 있다. 정지오차가 작다는 사실로 슬립이 없었다는 결론을 내리면 안 된다. 다음 두 적분을 별도로 저장한다.

$$
\Delta x_{\mathrm{rel}}=\int_0^{T}w(t)\,dt,\quad
S_{\mathrm{rel}}=\int_0^{T}|w(t)|\,dt,\quad
E_{\mathrm{slip}}=\int_{\mathrm{sliding}}\mu_kN|w(t)|\,dt.
$$

Δx_rel와 S_rel는 m, E_slip는 J, T는 분석 구간 [s]. 예를 들어 가속 중 상대거리 +5 mm, 제동 중 −5 mm이면 순 상대거리 0이지만 절대 상대거리 10 mm이다(가상 산술 예시). 동일 μ_k,N일 때에도 마찰 손실은 0이 아니다. 이 관계는 속도 적분과 힘×거리의 정의에서 도출한다. 표면의 실제 운동을 모터 좌표와 혼동하지 않을 근거: Kılıç et al. 2010, https://doi.org/10.3906/elk-0906-44 ; 마찰식 https://openstax.org/books/university-physics-volume-1/pages/6-2-friction .

슬립 판정을 위해 요구 견인력 F_req=m a_b+F_r [N], 유효 접촉 수직력 N_eff [N]에 대해

$$
\rho=\frac{|F_{\mathrm{req}}|}{\mu_s N_{\mathrm{eff}}}
$$

를 정의한다(ρ 무차원, 분모>0). 이상 강체 Coulomb 모델에서 ρ≤1이면 부착 가능한 조건이고 ρ>1이면 부착 불가. 단, ρ≤1이 미소 이동·탄성 변형까지 없음을 뜻하지는 않는다. Lima & Nicoletti의 저하중비 접촉시험이 그 반대 증거다: https://doi.org/10.1007/s11012-026-02134-2 . 접촉별 N_eff, μ_s의 하한·F_req 상한을 대입하여도 ρ<1인지 판단하고, 불확도 범위가 1에 걸치면 regime_unknown으로 표시하는 것이 본 보고서의 보수적 제안이다. 일반적인 안전 여유 수치는 not found.

### 2.4 정지 오차 하나로 제동 지연과 마찰을 동시에 식별할 수 없는 이유

단순 센서 개루프 정지의 식은

$$
x_{\mathrm{stop}}-x_{\mathrm{tr}}=v_{\mathrm{tr}}\tau+
\frac{v_{\mathrm{tr}}^2}{2d}
$$

이다. x_tr은 실제 트리거 좌표 [m], v_tr은 그때 실제 팔레트 속도 [m/s], τ는 감속 개시 지연 [s], d는 실효 감속 [m/s²]. 가정상 지연 중 정속, 이후 일정 감속, 다른 힘/반동 없음. 이 식은 운동학에서 도출한다(기준 https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf).

한 속도에서 정지점 하나만 측정하면 τ와 1/d의 가능한 조합이 무한하다. 가상 예로 v_tr=0.4 m/s, x_stop−x_tr=0.10 m일 때 τ=0, d=0.8 m/s²와 τ=0.05 s, d=1.0 m/s²는 똑같이 0.10 m를 낸다. v_tr을 0.6 m/s로 변경하면 두 예측은 0.225 m와 0.210 m로 갈라진다. 따라서 단일 조건에서의 완벽한 적합은 외삽 증거가 아니다. 여러 속도를 활용해 계수를 추정하더라도 실제 지연과 감속이 속도·하중에 따라 달라진다면 독립 타임스탬프/속도 이력이 필요하다. 하중/속도 변화에 따라 센서 정지 오버런이 달라지는 실제 장비 문제는 Oriental Motor의 기술 사례에서 확인된다: https://www.orientalmotor.com.sg/sg/solutions/casestudies/applications/16 (제조사 주장, 수치 원시 자료 not found).

### 2.5 전력으로 마찰이나 정지 오차를 역추정할 때 생기는 비식별성

측정 전력은 E_el=∫P_el dt [J]. 기계 축의 힘 F [N], 속도 v [m/s]에 대해 P_mech=Fv [W]이다. 효율을 일정하게 가정해도 입력전력에는 전달부·공회전·마찰 손실과 회생 경로 등이 혼재할 수 있다. 식 P_el=P_idle+P_loss+P_mech/η는 모터링 구간에 대한 제안 모델(η 무차원, P_idle 및 P_loss [W])이지 항상 성립하는 장비식이 아니다. 한 전력 시계열에서 이 미지 항들을 독립 관측 없이 유일하게 분리할 수 없다. 특히 구동면 정속이고 팔레트가 외부 스토퍼에 의해 정지된 상태와 같은 구동 상태에서는 전력 소비가 있더라도 팔레트 위치 변화가 0일 수 있다(기구상 가능한 반례). 회생 감속은 부호 있는 전력과 전기 경계의 별도 식별이 필요하다. 구동 전력 설계 근거: https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf ; 실제 롤러의 견인력 및 전력 측정 연구: https://doi.org/10.1016/j.measurement.2023.113092 . 전력만으로 mm급 정지 위치를 복원한 대상 팔레트 공개 연구는 not found.

## 3. (c) 실제 논문이 보고한 실패, 무효 결과, 상반된 적용 범위

### 3.1 Coulomb과 LuGre의 우열이 운전 조건에 따라 뒤집힌다

**Liu, Y. F.; Li, J.; Zhang, Z. M.; Hu, X. H.; Zhang, W. J. (2015), Mechanical Sciences 6, 15–28.** Experimental comparison of five friction models on the same test-bed of the micro stick-slip motion system. 발행자: https://ms.copernicus.org/articles/6/15/2015/ms-6-15-2015.html ; DOI https://doi.org/10.5194/ms-6-15-2015 ; 본문 미러 https://pdfs.semanticscholar.org/b7a2/305ee5404ba4fa83b3766bc935cb521a3d7d.pdf .

§4, §5.3, §6.5의 조건은 압전 micro stick-slip 장치, 톱니파 30 V 및 5 Hz, KAMAN SMU 9000 변위계 해상도 0.01 µm이다. Table 2의 매개변수는 변위 자료에 대한 비선형 적합으로 구했으므로 독립 마찰력 측정값이 아니다. Table 3의 변위 MAE(절대오차 합/변위 샘플 수)는 Stribeck 0.176 µm, Dahl 0.232 µm, LuGre 0.135 µm였다. Coulomb과 탄소성 모델은 이 장치의 동작을 적절히 재현하지 못했다. 특히 탄소성 모델은 방향 반전 중 실제 slip을 sticking으로 예측했다는 분석이다. 이 결과는 독립 장비 간 검증이 아니며 대형 팔레트의 µm급 보증값이 아니다.

**Lima, Victor A. P. A.; Nicoletti, Rodrigo (2026), Meccanica 61, article 69.** Experimental validation of friction models for surface contacts with X22CrMoV12-1. https://link.springer.com/article/10.1007/s11012-026-02134-2 ; https://doi.org/10.1007/s11012-026-02134-2 .

§3–4: 건조한 열처리 강-강 접촉, 접촉면 750 mm², 시험 질량 부하 114, 252, 288, 448, 648, 816 g, 접선 가력 0.3–3.0 N, 설정 가진 주파수 25–75 Hz(5 Hz 간격), 계측 5 kHz. Fig. 7 및 Table 2에서 별도 경사 시험으로 정/동마찰을 각각 5회 추정했다. 표의 마찰계수 숫자는 상세 표 접근 제한으로 not found(미확인). 다른 모델 계수 일부는 시행착오 조정 또는 문헌 차용이다.

논문의 무차원 힘비 η_F=F_t/F_S(F_t와 정마찰 한계 F_S는 N)를 기준으로, §5는 η_F>3 및 60 Hz 미만에서 Coulomb 계열이 비교적 잘 맞고 η_F<1의 미소 슬립에서는 LuGre 계열이 더 적합하다고 요약한다. Fig. 9–11에서는 1<η_F<3 및 50 Hz 미만, 그리고 η_F>3 및 65 Hz 초과에서 두 계열 모두 불일치를 보고한다. Fig. 11은 slip 가속 과대평가 또는 stick 지속시간 과대평가를 보여 준다. 높은 주파수에서는 시험기 자체 동역학도 교란 가능성이 있다. 이 범위를 팔레트의 허용 주파수·가속도로 전용하지 않는다.

| 비교 대상 | 논문에서 실패한 것 | 반대 조건/한계 |
|---|---|---|
| Coulomb | 압전 왕복 미소동작, 강재의 저힘비 영역 | 큰 미끄럼에서 단순 모델로도 충분할 수 있음 |
| LuGre | 특정 중간 힘비 및 고주파 조건에서도 오차 | 모든 미소 마찰을 설명하는 보편 모델이 아님 |
| 탄소성 모델 | Liu 장치에서 방향 반전 slip이 억제됨 | Lima 장치에서는 LuGre와 유사한 결과; 실험 장치가 달라 직접 재현 실패라고 부를 수 없음 |

출처: https://doi.org/10.5194/ms-6-15-2015 ; https://doi.org/10.1007/s11012-026-02134-2 . 확립된 것은 마찰 모델의 적용 범위가 제한된다는 두 실험의 관찰이며, 대상 팔레트에서 어느 마찰 모델이 최선이라는 일반화는 보류한다.

### 3.2 LuGre의 구조적 드리프트 — 정지 예측을 위해 모델을 복잡하게 하면 오히려 실패 가능

Canudas de Wit, C.; Olsson, H.; Åström, K. J.; Lischinsky, P. (1995), IEEE Transactions on Automatic Control 40(3), 419–425, A New Model for Control of Systems with Friction. https://doi.org/10.1109/9.376053 . 이 동적 모델의 힘 단위 표현을 자유 팔레트의 접촉 방향 w=v_b−v_p에 맞추어 다음처럼 쓸 수 있다(적용 제안).

$$
G(w)=F_c+(F_s-F_c)\exp[-(w/v_s)^2],\quad
\dot z=w-\frac{\sigma_0 |w|}{G(w)}z,\quad
F_f=\sigma_0z+\sigma_1\dot z+\sigma_2w.
$$

z [m]는 평균 접촉 탄성 변위, w [m/s]는 구동면-팔레트 상대속도, F_c,F_s,G [N]는 동마찰·정마찰 힘 및 속도 의존 힘 크기(양수), v_s [m/s]는 Stribeck 특성 속도, σ₀ [N/m]는 접촉 강성, σ₁,σ₂ [N·s/m]는 감쇠 계수. 팔레트에 작용하는 힘을 양의 w 방향으로 정의하며 구동면에는 반작용이 생긴다. 실제 수직력 변화가 있을 때의 매개변수 의존성은 별도 식별해야 한다.

**반증 1:** Dupont, P.; Hayward, V.; Armstrong, B.; Altpeter, F. (2002), IEEE Transactions on Automatic Control 47(5), 787–792, Single State Elastoplastic Friction Models. https://doi.org/10.1109/TAC.2002.1000274 ; 저자기관 원문 https://cim.mcgill.ca/~haptic/pub/PD-VH-BA-FA-TAC-02.pdf . 단일상태 Dahl/LuGre는 작은 편향력과 진동에서 비물리적 누적 변위를 낼 수 있다. Fig. 7–8은 EDM 장치에서 추정된 계수를 사용한 비교 시뮬레이션으로, 탄소성 모델은 일정 탄성 영역의 드리프트를 제거했다. 실제 힘 적합의 한 trial RMS 오차는 탄소성 11.9%, LuGre 12.4%였지만 매개변수 분산은 반복수 부족으로 제공되지 않았다(§IV.C–D). 즉 힘 적합이 비슷해도 장시간 정지 예측은 다를 수 있다. 두 RMS의 세부 정규화 분모에 대한 독립 검증은 not found; 팔레트 mm 오차와 비교하지 않는다.

**반증 2:** Schuderer, M.; Rill, G.; Schaeffer, T.; Schulz, C. (온라인 2024, 권호 2025), Multibody System Dynamics 63, 141–158, Friction modeling from a practical point of view. https://doi.org/10.1007/s11044-024-09978-0 . 상용 다물체 프로그램의 마찰 구현을 비교했다. §4.1–4.3의 시뮬레이션에서 일반 평활화/LuGre에 drift 및 조기 breakaway가 나타나며, 프로그램별 stick-slip 구현은 같은 입력에도 결과가 달랐다. 조정된 펄스 시험에서 Adams의 잔류 변위 5.0×10^-7 m와 RecurDyn의 드리프트 없음이 보고된다(Fig. 8). 저자는 정규화 파라미터를 과도하게 줄이면 강성 증가로 수치해석 어려움이 생길 수 있음을 지적한다. 이는 장비 실측이 아닌 수치 비교이며 팔레트 기본 정지 오차로 입력하면 안 된다.

따라서 동적 접촉 상태를 도입할 경우 (i) 미소 진동에 대한 정지 유지, (ii) 역방향 시작, (iii) 미끄럼 전환, (iv) 재생 및 시간 간격 민감도를 각각 독립 시험한다. LuGre 계수의 실제 자유 팔레트 적용 범위 및 독립 재현 실험은 not found.

### 3.3 정지마찰값이나 동마찰값을 재질 이름 하나로 고정할 수 없다

**Hrabovský, L.; Mlčák, T.; Molnár, V.; Fedorko, G.; Michalik, P. (2023), Measurement 217, 113092.** Experimental measurement of a pulling force and determination of a friction coefficient during driven transport rollers’ movement. https://doi.org/10.1016/j.measurement.2023.113092 ; 기관 기록 https://dspace.vsb.cz/items/6a201ac9-82d9-498e-ab5f-8489ec879cbb .

체인 구동 롤러에 실은 Euro container의 견인력을 측정했고 아크릴 도장 강철 롤러 외피에 대해 목재·플라스틱·고무의 밑면 접촉을 구분했다. 일정 롤러 속도, 세 경사 조건 및 복수 하중을 사용했다. 전력 측정은 5° 경사 조건에서 수행했다. 세부 표의 마찰계수 숫자, 원시 반복점, 힘센서의 정확한 교정 불확도는 상세 원문 제한으로 not found. 정속 견인 계수가 제동 시 정마찰 한계와 같다는 증거도 not found.

**Piątkowski, T. (2010), Mechanism and Machine Theory**, Analysis of translational positioning of unit loads by directionally-oriented friction force fields, https://doi.org/10.1016/j.mechmachtheory.2010.09.006 . 우편 화물의 서로 반대 방향 마찰장으로 위치를 정렬하는 실험/수치 연구이며, 초록에서 Karnopp와 LuGre 및 실험 기반 B-spline 마찰 표현을 비교한 것을 확인했다. 전체 결과의 수치적 우열·표·불확도는 not found(발행자 본문 403). 직선 제동 자체에 대한 실패 논문이라고 주장하지 않는다. 다만 상수가 아닌 마찰 법칙을 별도로 시험한 직접적인 반송 계열 연구 후보이다.

### 3.4 정량 계수의 전용 방지표

| 신규 연구의 수치 | 측정/추정 조건과 증거 수준 | M118에서 쓰면 안 되는 용도 |
|---|---|---|
| Liu 2015 Table 2: LuGre F_c=2.5 N, F_s=3 N, v_s=1.6×10^-8 m/s, σ₀=1670 N/mm, σ₁=6 N·s/mm, σ₂=26 N·s/mm. Coulomb 적합 μ=0.0587 | 압전 장치 30 V, 5 Hz 변위에 적합(E2). https://doi.org/10.5194/ms-6-15-2015 ; https://pdfs.semanticscholar.org/b7a2/305ee5404ba4fa83b3766bc935cb521a3d7d.pdf | kg급 팔레트 기본 계수, 실제 독립 측정 범위, 통계 신뢰구간 |
| Kılıç 2010 §4: 약 0.3 mm 이력 폭, 0.12 mm 백래시 전환 구간 | 특정 타이밍 벨트 캐리지에 대한 실측 기반 분석(E1). https://doi.org/10.3906/elk-0906-44 | 자유 벨트 위 팔레트의 마찰 슬립률 또는 다른 축의 일률적 오프셋 |
| Lima 2026: 25–75 Hz, 0.3–3.0 N, 114–816 g(6개 하중 값) | 건조 강-강 접촉 시험 범위(E2), 실제 마찰계수 상세값 not found. https://doi.org/10.1007/s11012-026-02134-2 | 이송벨트 가속도 상한 또는 고분자/코팅 접촉의 운전 창 |
| Hrabovský 2023: 3개 접촉재료, 3개 경사, 전력 측정 5° | 실제 구동 롤러 견인력(E1). https://doi.org/10.1016/j.measurement.2023.113092 | 숫자를 보지 못한 μ의 임의 생성, 정속 견인력으로 감속 중 μ_s 추정 |
| Schuderer et al. 2025 §4.3: 5.0×10^-7 m 잔류 drift | 특정 파라미터·solver 비교(E4). https://doi.org/10.1007/s11044-024-09978-0 | 실제 팔레트 오차분포 또는 허용치 |

대상 팔레트의 재료·하중·접촉 온습도·오염·정/동마찰·표면 속도와 정지 오차를 연결하는 전용 가능한 **독립 측정 계수 범위는 not found**. 기존 조사에 있는 Wörner 카탈로그의 추진력 계수는 독립 물성 시험이 아니므로 반복하여 적지 않는다.

### 3.5 엔코더 간접 위치 추정의 실패 조건과 무효 결과

**Kılıç, E.; Dölen, M.; Koku, A. B. (2010), Turkish Journal of Electrical Engineering and Computer Sciences 18(5), 883–898(발행자 서지).** Analysis and estimation of motion transmission errors of a timing belt drive. https://journals.tubitak.gov.tr/elektrik/vol18/iss5/11/ ; https://doi.org/10.3906/elk-0906-44 ; 저자 공개본 https://www.researchgate.net/profile/Ergin-Kilic/publication/288732775_Analysis_and_estimation_of_motion_transmission_errors_of_a_timing_belt_drive/links/0f31753c3bce91d17c000000/Analysis-and-estimation-of-motion-transmission-errors-of-a-timing-belt-drive.pdf .

§4의 Fig. 13–15에서는 시험 장치의 정상 속도 변화가 비선형 전달오차 특성에 미치는 영향이 작고 가감속 변화에 따른 관성력도 백래시 closing distance에 큰 영향을 주지 않았다고 보고한다. 이력 폭은 장력 증가 시 커질 수 있었고 회전 방향 전환 시 치합이 풀렸다가 다시 맞물리는 전이 구간이 있었다. 기존 M118의 Tornai et al. 2025가 특정 축에서 속도 영향이 우세하다고 보고한 것과 대비된다. 두 장치·평가지표가 달라 동일 가설의 직접적인 반박/재현 실패는 아니지만, '속도가 항상 지배한다'는 전용 규칙을 채택할 수 없다는 근거다. 기존 비교 출처 https://doi.org/10.3390/act14120613 .

Kılıç 논문 Table 3의 시간열 잔차 범위/RMS(µm)는 아래와 같다.

| 모델 | 최대 | 최소 | RMS |
|---|---:|---:|---:|
| 선형 추정 | 131 | −148 | 38 |
| 지수 추정 | 120 | −130 | 34 |
| 보간 추정 | 99 | −79 | 26 |
| 미보정 | 365 | −93 | 195 |

논문의 Eq. (19)는 e_rms=sqrt((1/K)Σ[x_LS(k)−x_PE(k)−y(k)]²). K는 시간 표본 수, x_LS는 선형 스케일 위치, x_PE는 회전 엔코더 환산 위치, y는 모델 오차 보정값, 모두 같은 길이 단위. RMS가 좋아졌더라도 저자 결론은 외부 하중이 없고 온도 및 장력이 크게 변하지 않는 조건에 한정된다. 이 결과를 다른 하중 및 팔레트에 대해 재현했다는 근거는 not found. 모든 수치의 출처: https://doi.org/10.3906/elk-0906-44 (Fig. 18–24, Table 3, pp.894–896). 

### 3.6 최단 이동 명령과 최단 생산 사이클의 실제 역전

**Cui, X.; Fang, Y.; Gu, C. (2025), Applied Sciences 15(4), 1791.** Residual Vibration Reduction in Flexible Systems Based on Trapezoidal Velocity Profiles. https://www.mdpi.com/2076-3417/15/4/1791 ; https://doi.org/10.3390/app15041791 . 로봇 실험 2의 Table 4(잔류가속 진동 및 시간):

| 프로파일 | 잔류 진동 [m/s²] | 실행시간 [s] | 논문 보고 settling time [s] |
|---|---:|---:|---:|
| 미최적화 사다리꼴 | 4.26 | 0.947 | 4.010 |
| 최적화 S-curve | 0.33 | 1.064 | 1.095 |
| 7차 다항식 | 0.46 | 1.074 | 1.085 |
| 최적화 사다리꼴 C1 | 0.79 | 0.960 | 0.980 |
| 최적화 사다리꼴 C1+C2 | 0.35 | 1.047 | 1.065 |

저자 결과에서는 C1 사다리꼴의 정착 시간이 짧았지만, 이동 중 진동 억제가 목표라면 더 매끄러운 프로파일이 유리할 수 있음을 함께 명시한다. 명령 실행시간은 가장 짧은 미최적화 프로파일이 실제 정착 지표에서는 가장 나빴다. 표의 settling time 정의 및 임계값 세부 확인은 발행자 본문 429 때문에 제한되므로, 이를 실행시간에 다시 더해 총시간으로 해석하지 않는다. 로봇 실험이지 자유 팔레트 시험은 아니며 외부 위치 시계열, 정지점 반복 원시값 및 개별 불확도는 not found. 근거: https://doi.org/10.3390/app15041791 .

우리 모델에서 가능한 추가 상태는 기구의 유연 변위 δ=x_p−x_b [m]를 기준으로 한 단일 모드 근사다.

$$
m_e\ddot\delta+c_e\dot\delta+k_e\delta=-m_e a_b,\quad
\omega_n=\sqrt{k_e/m_e},\quad
\zeta=c_e/(2\sqrt{k_em_e}).
$$

m_e [kg] 유효 모드 질량, c_e [N·s/m] 감쇠, k_e [N/m] 강성, ω_n [rad/s], ζ 무차원. 이는 직접 연결된 선형 유연부의 상대좌표 운동식을 유도한 제안이지 Cui가 이 식으로 본 팔레트를 검증했다는 주장이 아니다. 자유 마찰반송의 접촉 자체에 그대로 적용하지 않는다. 초기 조건과 가감속 시점, 하중 변화에 따라 진동 위상이 달라지며, 여러 모드·백래시·충돌이 중요하면 단일 모드의 가정이 깨진다. 대상 장비 k_e,c_e,m_e의 독립 수치 범위는 not found. 관련 실험의 근거: https://doi.org/10.3390/app15041791 ; https://doi.org/10.3906/elk-0906-44 .

## 4. (d) 공개 자료 감사: 엔코더·반복 위치 데이터가 있어도 검증 대상이 다를 수 있다

기존 조사에서 확인한 Duke/Zenodo 축 데이터, 토트 왕복 그림, 팔레트 재안착 시험을 다시 나열하지 않고 신규 후보와 그 한계를 기록한다.

| 자료(저자/연도/장소) | 원문 파일 또는 표·그림 위치 | 계측기와 불확도 | 판정 |
|---|---|---|---|
| Kılıç, Dölen, Koku 2010, Turkish J. Elec. Eng. & Comp. Sci. | §3 Table 1, §4 Fig. 8–15(외부 위치와 전달오차), Fig. 18 입력 시간열, Fig. 19–24 잔차/이력, Table 3. https://doi.org/10.3906/elk-0906-44 ; https://www.researchgate.net/profile/Ergin-Kilic/publication/288732775_Analysis_and_estimation_of_motion_transmission_errors_of_a_timing_belt_drive/links/0f31753c3bce91d17c000000/Analysis-and-estimation-of-motion-transmission-errors-of-a-timing-belt-drive.pdf | Autonics ENB 회전 엔코더 2000 pulses/rev(채널당), Heidenhain LS-176C 500 pulses/mm(채널당), 표본주기 0.01 s(Fig. 18); Abbe 오차 존재. 교정된 전체 확장불확도 not found | 공개 그림·요약표는 방향 이력 모델의 반증 후보. 반복 최종 정지점 원시 CSV 및 동기화된 전체 입력 파일 not found |
| Liu et al. 2015, Mechanical Sciences | Fig. 6 장치, §5.3, Table 2, §6의 변위 비교 그림, Table 3. https://doi.org/10.5194/ms-6-15-2015 ; https://pdfs.semanticscholar.org/b7a2/305ee5404ba4fa83b3766bc935cb521a3d7d.pdf | 와전류 변위계 해상도 0.01 µm. 장착 상태의 교정 불확도 및 원시 반복 정지점 not found | 적합 결과 및 왕복 미소 운동 그림. 실제 팔레트 정지 검증 불가 |
| Lima & Nicoletti 2026, Meccanica | Fig. 6–7 계측·마찰 시험, Table 2–3, Fig. 8–11 비교. https://doi.org/10.1007/s11012-026-02134-2 | 로드셀·가속도계·레이저 진동계, 5 kHz; 경사 측정 마이크로미터 분해능 0.05 mm(§3). 가속도 전체 계측 불확도 not found | 가속 응답의 모델 실패를 보여 주는 공개 그림; 팔레트의 정지 위치 자료 아님 |
| Hornberger, T.; Pfaff, F.; Maier, G.; Reith-Braun, M.; Flitter, M.; Bauer, A.; Hanebeck, U. D.; Gruna, R.; Längle, T.; Beyerer, J.; Kruggel-Emden, H. (2021), Zenodo, Tracks of Bulk Material Transported on a Conveyor Belt | https://zenodo.org/records/5506551 의 Files, tracks_balls_01.csv 등. 레코드에는 공 7,712개, 원통 19,200개, 후추 7,170개, 밀알 8,702개의 추적 자료를 설명. CSV는 x/y 좌표가 번갈아 오는 pixel 단위 열, 종료 후 NaN 패딩 | Bonito CL-400C 2320×1720 pixel, 약 0.056 mm/pixel, 192.9 Hz. 추적 오차·외부 위치 교정 확장불확도 not found | 신규 공개 궤적 후보. 실제 팔레트가 아니며, 엔코더 트레이스/제동 이력/정지 목표가 짝지어진 자료 not found. 입자 추적 좌표는 원시 카메라 이미지 자체가 아님 |
| Hornberger et al. 2021, Zenodo, Images of Balls Transported on a Conveyor Belt – Recording 15 | https://zenodo.org/records/5105782 | 카메라 이미지 기록. 본 조사에서 파일 내용 및 독립 위치 오차 not found | 이미지-추적 알고리즘 검토용; 반복 정지점 검증 불가 |

Zenodo 5506551의 파일 목록과 자료 설명은 확인했지만 실제 CSV를 읽어 mm/s 잔차를 계산하지 않았다. x는 이송 방향에 직교, y는 이송 방향이라고 기술되어 있으므로 좌표를 뒤바꾸어 속도를 계산하면 안 된다. 해당 레코드 설명의 q≈0.056 mm/pixel, f≈192.9 Hz를 사용한 프레임당 차분식 v_y[k]=q f(y[k+1]−y[k]) [mm/s]는 기하학적 변환 예시이다. 추적된 물체의 관측 종료는 실제 정지를 의미하지 않는다. NaN을 속도 0이나 목표 위치로 채우는 행위는 특히 부적절하다. 근거: https://zenodo.org/records/5506551 .

추가로 기존 조사에 등장한 GAMHE 5.0 데이터는 https://zenodo.org/records/23320044 의 기록에서 2027-04-07까지 embargoed, 원시 신호 미제공 및 1초 특성값임을 확인했다. 명목상 데이터 레코드가 존재한다는 이유만으로 공개된 엔코더 원시 궤적으로 분류하면 안 된다. 이를 신규 검증 자료에 포함하지 않는다.

### 4.1 오차 지표도 반증할 수 있다

Lima 논문 §4의 normalized MAE는 각각의 신호를 median 및 IQR로 변환한 뒤 표본별 절대 차이를 계산한다. https://doi.org/10.1007/s11012-026-02134-2 . 신호 z에 대해 z'=(z−median(z))/IQR(z)이고 IQR>0, MAE'=(1/n)Σ|p'_i−o'_i| [무차원], n은 샘플 수. 신호를 각각 정규화하면 p_i=2o_i+1 같은 단순 아핀 오차도 정규화 후 완전히 일치할 수 있다(수학적 반례). 따라서 논문이 형상 일치 비교에 사용한 지표를 mm급 정지오차 수락 기준으로 쓰면 안 된다. 정규화된 궤적 지표는 보조 지표로 남기고 단위 있는 잔차·편향·최대 오차를 별도 보고한다.

또한 Kılıç의 시간 샘플 RMS는 전체 운동 구간 평균이며 목표점에서 정지한 팔레트의 반복 정지 오차 RMS와 분모가 다르다. https://doi.org/10.3906/elk-0906-44 . 데이터 파일/그림의 종류, 실측 기구, 측정 시점 및 분모를 모두 기록하지 않으면 서로 다른 논문의 수치를 합쳐 거짓 검증 결과를 만들 수 있다.

## 5. (e) 의도적으로 모델이 실패할 수 있는 홀드아웃을 사전 고정한다

### 5.1 세 검증 수준을 분리

| ID | 입력·정답의 출처 | 무엇을 판정하는가 | 상태 |
|---|---|---|---|
| HC0 | §2.2의 완전한 가상 입력 및 해석값 | 운동학/부착-슬립 구현의 회귀 테스트 | 해석값 계산 완료; 실제 엔진 실행 not found |
| HC1 | Kılıç 2010의 Fig. 18–24, Table 3 | 서보 백래시 및 방향 이력. 공개 그림만으로 정량 반복실험은 불가 | 원시 paired encoder/linear-scale 파일 not found, 실험 미실행 |
| HC2 | 실제 장비에서 사전 등록하는 독립 하중/제동 실험 | 자유 팔레트의 T_ready, 정지점, 슬립 모드, 실패율 | 미실행. 아래 프로토콜만 제안 |
| HC3 | 실제 장비에서 유지·정방향 재출발·역방향 재출발 | 정지 유지 시 비물리 drift 및 이력 모델 검증 | 미실행 |

HC1은 모터-캐리지 좌표 오차를 검증하는 별도 계층이며 HC2의 대체물이 아니다. 근거: https://doi.org/10.3906/elk-0906-44 ; https://doi.org/10.1109/TAC.2002.1000274 ; 사용 목적별 검증과 수락 기준의 일반 근거 https://standards.nasa.gov/node/263 .

### 5.2 HC2 — 사전 등록 계약 예시

다음 값은 가상 연구 설계의 예시이며 실제 설비 정격, 안전 한계 또는 측정 계수의 출처가 아니다. 설비가 허용하는 범위 및 안전 승인 내에서 수행하고, 가정값 μ_s=0.25, μ_k=0.20을 실제 하중 시험에서 독립 측정한 값으로 대체한 뒤 홀드아웃 입력 이력과 예측을 봉인한다. 위험한 과부하를 실제 장비에서 일부러 발생시키라는 요구는 아니다.

| 입력 | 보정 조건 예시 | 봉인 홀드아웃 예시 |
|---|---|---|
| 총질량 | 4 kg, 8 kg | 별도 팔레트·적재 6 kg |
| 경로 및 시작 상태 | 0.5 m, 0.8 m; 정지 출발 | L=1.0 m, 초기 x=0 및 v=0 |
| 구동 명령 V,A | 0.3, 0.5 m/s 및 복수 가속 | 0.6 m/s, 1.0 m/s² |
| 제동 설정 | 독립 견인 시험과 허용 범위 내 저/고 감속 | D=1.5 및 4.0 m/s²(HC0 수치와 대응, 실제 허용 여부를 먼저 확인; 불허 시 미실행) |
| 구동 이력 | 장비 명령 로그와 실제 구동면 로그 동시 기록 | t=0 출발; 0.6 s 가속; 저감속 팔 1.1667 s 정속 후 0.4 s 감속, 고감속 팔 1.2917 s 정속 후 0.15 s 감속; 실제 명령 지연도 기록 |
| 접촉 파라미터 | 실제 접촉의 μ_s, μ_k(w,N), 저항·제동 지연을 독립 측정 | 동일 접촉쌍·새 시편 또는 하중 조합, 계수 변경 금지 |
| 위치계·시간계 | 외부 선형계/레이저/카메라 교정, 동기화, 샘플링 수렴 시험 | 동일 교정 방식, 팔레트 위치와 인계 판정은 정답 파일에만 저장 |
| 반복·환경 | 시간 순서 무작위화 또는 블록화 | 팔별 독립 반복 목표 n=60(예시); 서로 다른 시간 블록 기록 |

명령 시작부터 예측할 때 x_b(t)도 모델의 출력이다. 실제 x_b(t)를 입력하는 접촉 하위모델 재생 시험은 별도 명칭으로 판정한다. 실제 팔레트 x_p(t), 실측 정지점, t_ready는 두 경우 모두 모델 입력으로 넣지 않는다. 센서 트리거 제동 방식은 명령 시간표 방식과 별개 시험이며, 실제 x_p에서 파생한 트리거 이력으로 선행 예측을 가장하지 않는다.

사전 봉인할 파일/필드 제안: 기구 형식, 각 입력 명령과 타임스탬프, 보정 장비/시편 ID, 파라미터와 출처, 온습도·장력·표면 상태, 모델 버전, 적분 간격, 초기 내부상태, 예측 시간열 x_hat_p(t), v_hat_p(t), 예상 slip 구간, x_hat_stop, T_hat_ready, 타임아웃 판정, 허용치, 난수 시드, 코드 및 입력 해시. HC0과 동일 가정의 해석 기준값은 §2.2에 고정했으나 HC2의 실제 장비 입력 계수와 실측값은 not found. 실험 전에는 HC2 예측 성능도 not found. NASA-STD-7009B의 목적별 검증·수락 기준 원칙을 적용한 제안: https://standards.nasa.gov/node/263 .

### 5.3 실측 오차와 모델 오차를 혼동하지 않기

$$
e_j=1000(x_{p,j,\mathrm{settled}}-x^*)\ [\mathrm{mm}],\qquad
r_{x,j}=1000(\hat x_{p,j,\mathrm{settled}}-x_{p,j,\mathrm{settled}})\ [\mathrm{mm}],
\qquad r_{T,j}=\hat T_{\mathrm{ready},j}-T_{\mathrm{ready},j}\ [\mathrm{s}].
$$

위치 x는 m로 저장한다. n은 실제-예측의 유효한 짝 수, N_start는 시작된 전체 이송 수, N_fail은 실패 및 타임아웃을 포함한 수. RMSE_x=sqrt(Σr_x,j²/n), Bias_x=Σr_x,j/n [mm], MaxAE_x=max|r_x,j| [mm]. 시간도 같은 정의로 s 또는 ms를 쓴다. 실패율 N_fail/N_start와 유효짝 비율 n/N_start를 같이 보고하고, 실패를 지운 후의 RMSE만으로 채택하지 않는다. 실측 반복성은 e_j의 표본표준편차 s_e=sqrt(Σ(e_j−mean(e))²/(n−1)) [mm]이다. 제안 정의이며 ISO 230-2의 공식 반복성 파라미터와 동일하다고 주장하지 않는다. 반복 직접 위치 측정에 관한 권위 있는 표준의 적용 범위: https://www.iso.org/standard/55295.html .

### 5.4 수락 기준을 결과를 보기 전에 정하기

생산기술팀이 실제 스테이션 인계 허용오차 δ_proc [mm], 결정에 중요한 시간차 ΔT_dec [s], 실패 위험 예산을 제공해야 한다. 예를 들어 요구 위치 ±5 mm, 정책 비교에서 필요한 시간차 0.2 s라 가정하고, 그 중 모델오차 예산 δ_x=2 mm, δ_T=0.05 s를 별도로 사전 배정할 수 있다. 이는 제안 수치이며 기존 연구의 성능이나 현장 합격기준이 아니다. 실제 요구는 not found.

위치 계측의 표준불확도 u_x, 시간계 u_t에 대하여 서로 독립인 경우 예를 들면

$$
u_x^2=u_{\mathrm{cal}}^2+q^2/12+
d^2u_\theta^2+v^2u_t^2+u_{\mathrm{mount}}^2+u_{\mathrm{other}}^2.
$$

모두 m² 단위 항, q [m/count], d [m]는 Abbe 오프셋, u_θ [rad], v [m/s]. q²/12는 반올림 오차를 균일분포로 가정한 경우만 성립한다. 공통 교정이나 동기화 상관이 있으면 공분산을 포함한다. 확장불확도 U_x [mm], U_T [s]는 교정 성적서·정의된 포함인자로 구한다. 보수적 개별 합격 예는 |r_x|+U_x≤δ_x, |r_T|+U_T≤δ_T이다. 이 단순 가드밴드를 적용하기 위해서는 U의 의미·판정 리스크를 사전 문서화한다. 근거: https://physics.nist.gov/cuu/Uncertainty/typeb.html ; https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf .

가정상 U_x=0.5 mm이면 |r_x|≤1.5 mm, U_T=0.005 s이면 |r_T|≤0.045 s가 예시 통과선이다. 실제 U가 모델 허용치에 너무 가까우면 결과가 나쁘다기보다 시험이 판별 불가(indeterminate)일 수 있다. 결과를 본 후 허용치를 넓히지 않는다.

### 5.5 반복 30회 무실패를 100% 신뢰성으로 읽는 오류

독립 동일 조건 Bernoulli 시도, 실제 실패확률 p, n회에서 실패 0의 확률은 (1−p)^n. 따라서 실패 0 관측의 단측 95% 정확 상한은 p_U=1−0.05^(1/n)이다(직접 도출, n은 시작된 독립 시도 수). n=30이면 약 9.5%, n=60이면 약 4.9%. 상한을 1% 이하로 요구하면 n≥ceil(log(0.05)/log(0.99))=299회의 무실패가 필요하다. 이 수치는 모델의 경험적 실패율이 아니며, 시험 반복 간 열적 드리프트나 같은 팔레트 사용으로 의존성이 생기면 독립 가정 자체가 깨질 수 있다. 조건·하중·시편·시간 블록별 검증 및 반복의 독립성을 사전에 정의한다. 실제 필요한 실패위험 한도는 not found.

## 6. 이산시간 엔진에서 추가해야 할 실패 회귀 시험

### 6.1 시간 양자화가 센서 또는 마찰 오차로 위장하는 경우

물리 서브스텝 h [s]에서 이벤트를 다음 스텝 끝에서만 처리하면, 일정 속도 v일 때 이벤트 위치의 추가 오차는 최대 |v|h [m]이다(단순 경계 도출). V=0.6 m/s 및 모델 시간오차 예산 0.05 s라는 예시에서 시간 양자화가 30 mm 이동에 해당한다. 실제 제어기 스캔 지연과 시뮬레이터의 수치 지연을 같은 τ에 적합시키지 않는다. 구간별 정확 적분 x(t+h)=x(t)+v(t)h+a h²/2 및 v(t+h)=v(t)+ah를 사용하고, 속도 0·속도 상한·접촉모드 변환·센서·스토퍼 이벤트에서 분할한다. 가속도가 일정하지 않으면 별도 적분 및 수렴 시험을 실시한다. 운동학 근거: https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf . 정규화 마찰의 solver 민감도 및 drift 근거: https://doi.org/10.1007/s11044-024-09978-0 .

수치 검증 제안: h, h/2, h/4에서 정지 위치와 시간 차이를 보고하며, 예시 내부 수치오차 예산을 모델오차 예산의 10% 이하로 배정한다(제안값). 시간 간격을 줄여도 결과가 안정되지 않거나 mode chatter가 남으면 물리 계수를 조정하는 대신 구현 실패로 기록한다. 보편적으로 적합한 h는 not found.

### 6.2 상태 저장·복구 및 무효 테스트

| 시험 | 반증 가능한 기대 조건 | 실패 시 처리 |
|---|---|---|
| C1 해석 순위 역전 | §2.2의 수치와 단위가 일치해야 함 | 운동학/부착 전환 오류 |
| C2 미끄럼 상쇄 | 상대거리 +5 mm, −5 mm 가상 조합의 순거리 0 및 절대거리 10 mm, 손실 양수 | 슬립 부호 또는 에너지 회계 오류 |
| C3 정지 유지 | 정지마찰 이하 미소 외력/진동, 기계적 순이동이 없는 검증 조건에서 허용치 이내 유지 | 물리 drift와 solver drift를 분리 |
| C4 방향 반전 | 동일 좌표를 서로 다른 방향/이력으로 접근한 경우 검증된 백래시 모델은 실제 차이를 재현 | 이력 상태 필요; 미계측일 때 unknown |
| C5 무력화 | 마찰력이 0이고 다른 견인력이 없으면 정지 팔레트가 움직이지 않음 | 명령 좌표를 팔레트에 강제 복사하는 오류 |
| C6 복구 | 제동/슬립 도중 스냅샷 복구 후 동일 입력에서 동일 이벤트 순서와 상태 | 접촉 내부 상태 z, 방향 이력, 대기 중 제어 이벤트·시계·난수 상태 누락 점검 |
| C7 물리 도메인 이탈 | 보정 범위 밖, 정격 초과, 인계 불능을 정상 완료로 처리하지 않음 | out_of_domain 또는 stop_failed |
| C8 모델 개선의 무효 결과 | 복잡한 모델이 보류 시험의 물리오차·실패율을 실질적으로 개선하지 않으면 단순 모델 유지 | 불필요한 파라미터/연산 비용 방지 |

이 표는 제안한 회귀 시험이며 실제 엔진의 통과 여부는 not found. C3·C4 근거: https://doi.org/10.1109/TAC.2002.1000274 ; https://doi.org/10.3906/elk-0906-44 ; https://doi.org/10.1007/s11044-024-09978-0 . C7·C8의 검증 원칙: https://standards.nasa.gov/node/263 .

## 7. 근거 수준별 최종 판정 및 공백

**확립:** 조건이 명시된 운동학과 힘 평형; 동일 좌표를 분리한 상대거리 항등식; 단일 정지점에서 지연과 실효 감속의 비식별성; 이산화/분모/정규화에 의한 산술적 반례. 이는 식의 직접적 결과이다. 기준 운동학 https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf ; 마찰 관계 https://openstax.org/books/university-physics-volume-1/pages/6-2-friction .

**실험으로 확인된 조건부 결과:** 미소 접촉 모델의 실패와 우열 변화, 타이밍 벨트의 전달오차·이력, 유연 로봇의 실행시간-정착시간 역전. 출처 https://doi.org/10.5194/ms-6-15-2015 ; https://doi.org/10.1007/s11012-026-02134-2 ; https://doi.org/10.3906/elk-0906-44 ; https://doi.org/10.3390/app15041791 .

**일반 실무 또는 제조사 주장:** 센서 정지 오버런에 대한 구동기 변경, 별도 위치결정 및 전력 측정. 계수·정확도·효과 크기는 독립 검증 없이는 전용 금지. https://www.orientalmotor.com.sg/sg/solutions/casestudies/applications/16 ; https://doi.org/10.1016/j.measurement.2023.113092 .

**논쟁적·보류:** Coulomb/LuGre/탄소성 중 언제나 최선인 모델, 속도가 언제나 지배적인 원인, S-curve가 언제나 최적이라는 주장. 반대 조건이 실제 연구 또는 해석 반례에 존재한다. 서로 다른 장비의 상반된 결과를 동일 조건 재현 실패로 표현하지 않는다.

**not found:** (1) 대상 자유 팔레트의 독립적인 정·동마찰 및 저크/제동/지연 계수의 수치 운전창, (2) 모든 실측 채널이 짝지어진 공개 팔레트 엔코더-독립 위치 원시 파일, 반복 정지점과 전체 교정 불확도, (3) 같은 팔레트 기구에서 Coulomb/LuGre/S-curve의 독립 반복 재현 및 무효 결과, (4) 우리 엔진의 실제 검증 실행 결과, (5) 실제 장비의 생산기술 수락 허용치. 발행자 표 접근·PDF 이미지 조회·데이터 다운로드 제한은 §0.1 및 §4에 명시했다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| ID | 기존 채택안에 추가·수정할 사항 | 지원 출처(원문 URL) |
|---|---|---|
| M118-C01 | 명령 이동시간과 실제 인계 완료시간을 독립 목적함수로 채점; 정착 전 완료 금지 | https://doi.org/10.3390/app15041791 |
| M118-C02 | 가감속마다 traction 여유를 검사하고 HC0의 정책 순위 역전을 회귀 시험에 추가 | https://openstax.org/books/university-physics-volume-1/pages/6-2-friction ; https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf |
| M118-C03 | 모터·벨트·팔레트·인계 좌표와 Abbe 계측오차 분리 | https://doi.org/10.3906/elk-0906-44 |
| M118-C04 | μ의 독립 측정, 부하·경사·표면 상태 태그; 정속 견인값을 제동 정마찰로 전용하지 않음 | https://doi.org/10.1016/j.measurement.2023.113092 ; https://doi.org/10.1007/s11012-026-02134-2 |
| M118-C05 | Coulomb의 미소 운동 실패 및 LuGre/탄소성의 역방향·정지 유지 실패를 개별 시험 | https://doi.org/10.5194/ms-6-15-2015 ; https://doi.org/10.1109/TAC.2002.1000274 ; https://doi.org/10.1007/s11012-026-02134-2 |
| M118-C06 | 정규화·서브스텝에 따른 비물리 drift 및 스냅샷 상태 누락 회귀 시험 | https://doi.org/10.1007/s11044-024-09978-0 |
| M118-C07 | 센서 트리거 지연과 감속력을 각각 식별, 오버런의 하중/속도 외삽 금지 | https://www.orientalmotor.com.sg/sg/solutions/casestudies/applications/16 ; https://doi.org/10.3906/elk-0906-44 |
| M118-C08 | 공개 그림·물체 추적 자료를 동일 장비의 원시 encoder/stop 데이터처럼 사용 금지 | https://doi.org/10.3906/elk-0906-44 ; https://zenodo.org/records/5506551 ; https://zenodo.org/records/23320044 |
| M118-C09 | 정규화 MAE와 단위 있는 정지점·시간 잔차를 분리, 분모·실패율·계측 불확도 고정 | https://doi.org/10.1007/s11012-026-02134-2 ; https://www.iso.org/standard/55295.html ; https://physics.nist.gov/cuu/Uncertainty/typeb.html |
| M118-C10 | HC2 홀드아웃의 입력/예측/판정 계약을 봉인하기 전에는 실제 정확도 verified 금지 | https://standards.nasa.gov/node/263 ; https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf |
