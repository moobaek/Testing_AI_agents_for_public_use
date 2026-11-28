---
id: M110-webgpt-critic
question_id: M110
domain: manufacturing-processes
source: webgpt-critic
title: 기어 호빙의 절삭 시간과 칩 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GEAR_HOBBING 행의 공정 모델·실측 연결 한계
---
# M110 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M110 비판적 연구 보고서 — 기어 호빙 1패스의 시간·부하 모델은 어디에서 실패하는가

조사일: 2026-11-29. 범위: 제조 시뮬레이터의 공통 물리 라이브러리, 외접 원통 인벌류트 기어의 창성 호빙. 목적은 정상 동작을 재설명하는 것이 아니라, 정상식이 맞아도 실제 설비의 부하·생산성·품질 예측이 틀리는 조건을 밝히고 그 결과를 반증 가능한 구현 계약으로 바꾸는 것이다.

## 0. 총평 및 기존 조사와의 차이

기존 일반 조사문은 GitHub master의 research-loop/results/M110/webgpt.md (blob da0453516f3e5d8a7d9bd1bbccfdfcf4c8482b1e)를 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M110/webgpt.md . 기존의 L0 운동학/L1 체적·평균에너지/L2 절삭날별 힘 구조를 전제로 하되, 채택 근거 자체를 반복하지 않는다. 특히 기존 조사에서 접근하지 못한 Waterloo 박사논문 본문을 새 URL에서 열람했고, 추가로 RWTH Aachen의 근사식 실패 연구, 중국 동북대학의 국소 칩 간섭 실험, 공구 미세기하의 무효 결과, 공구 마모에 따른 토크 이력, 산업 시간 비교를 확인했다.

**판정: 시간 모델과 부하 모델의 분리는 유지하되, 세 가지 독립 실패 플래그(운동학/재료 제거/부하 관측)를 갖도록 수정해야 한다.** 기하학적 창성 시간이 맞는다는 것은 실제 이송·가동률·과부하·품질이 맞는다는 증거가 아니다. 최대 칩 두께가 맞는다는 것도 평균 및 순간 토크가 맞는다는 증거가 아니다. 실측 파형과 계산 파형의 평균이 맞아도 동적 진폭은 다를 수 있다. Klocke, Gorgels, Schalaster & Stuckenberg (2012), Gear Technology, Fig.7, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf .

핵심 반대 증거:

| ID | 반증 또는 관측 한계 | 근거 |
|---|---|---|
| C01 | 대형 모듈에서 Hoffmeister 칩 두께 근사와 침입 기하 시뮬레이션의 차이가 일부 55%에 달했다. 새 근사식도 5개 사례 중 1개에서 약 20% 과소 추정했다. 실측 힘 오차로 해석하면 안 된다. | Brecher, Brumm & Krömer (2015), Procedia CIRP 33, 484–489, Fig.3,6–7, https://publications.rwth-aachen.de/record/540091/files/540091.pdf |
| C02 | 더 복잡한 힘 모델의 전체 RMS 개선은 한 비교에서 16.5%→15.6%에 불과하고 한 성분은 오히려 나빠졌다. 복잡성 증가가 일률적으로 이득이라는 가정이 틀린 사례다. | Azvar (2023), University of Waterloo 박사논문 Table 5.11, https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content |
| C03 | 절삭하지 않을 때도 약 ±40 N의 가짜 횡방향 힘이 관측됐다. 정삭 상대 RMS 오차는 24–36% 수준이었다. 센서 자체의 표기 대역폭은 장착한 시스템의 대역폭과 다르다. | Azvar (2023), §5.3, Tables 5.12–13, 위 원문 URL |
| C04 | 단일 힘 계수를 사용하면 칩 흐름 간섭이 발생하는 복잡한 국소 절삭의 힘 정확도가 떨어진다. 서로 다른 계수로 계산한 뒤에도 진동과 고정 계수 때문에 국소 불일치가 남았다. | Zhang, Li & Zhang (2019), Journal of Northeastern University (Natural Science) 40(7), 980–985, §2.4, Table 3, Fig.8, https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm |
| C05 | PM-HSS 건식 유사 호빙 시험에서 10–30 μm 날끝 반경 변화의 마모 효과를 확인하지 못했다. 저자들은 통계 검증을 위해 데이터 추가가 필요하다고 명시했다. 반경 효과가 보편적으로 0이라는 뜻은 아니다. | Kühn, Hendricks, Troß, Brimmers & Bergs (2023), IJAMT 126, 1279–1292, §4, https://link.springer.com/article/10.1007/s00170-023-11158-x |
| C06 | 정삭 고속화가 항상 생산성을 높이지 않는다. 특정 고속 건식 시험에서 PCBN 공구는 갑작스러운 파손 때문에 안정된 가공을 달성하지 못했다. | Sari, Troß, Löpenhaus & Bergs (2019), Wear 426–427B, 1563–1572, https://doi.org/10.1016/j.wear.2018.12.037 |
| C07 | 스핀들 토크는 공작물 가공 개수에 따른 공구 상태 변화와 공구 형상에 의존한다. | Dong, Liao, Shin & Zhang (2016), IJAMT 86, 2771–2779, §4.3 Fig.9–10, https://doi.org/10.1007/s00170-016-8400-3 ; 공개 원문 https://www.researchgate.net/publication/292338812_Machinability_improvement_of_gear_hobbing_via_process_simulation_and_tool_wear_predictions |

판정 용어: **확립** = 정의·차원·운동학적 관계 또는 해당 실험에서 보고된 직접 관측(일반화는 별도), **관행** = 경험식/공정 계획 방법, **조건부** = 특정 시편·공구·가공법에서의 관측 또는 수치 비교, **논쟁/미확립** = 상충 또는 일반화 미검증, **제안** = 여기서 유도한 구현 및 시험 계약. "not found"는 이번 검색·열람 범위에서 근거를 확보하지 못했다는 뜻이다. 정식 독립 반복 연구가 기존 호빙 모델을 전면 부정했다는 보고: not found. 본문에서 제시하는 것은 명시적 제한, 저자 자신이 보고한 불일치, 음성 결과와 유사시험의 한계이지 존재하지 않는 재현 실패를 만들어낸 것이 아니다.

## 1. (a) 공정 경계와 측정: 시간식이 맞아도 잘못된 공정을 재현할 수 있다

### 1.1 분모와 기하의 오류를 먼저 차단

기존 조사에서 사용한 ISO 21771-1:2024 (기어 기하), ISO 4468:2020 (호브 정확도), ISO 1328-1:2013 (원통 기어 치면 편차)는 입력·치형 확인의 기준이지 절삭 부하 정확도를 보증하는 표준이 아니다. https://www.iso.org/standard/84949.html ; https://www.iso.org/standard/75592.html ; https://www.iso.org/standard/45309.html . 기어 형상과 실제 창성 운동학의 구분은 Ali M. Abood (2002), University of Newcastle 박사논문, Ch.2,4에도 정리되어 있다. https://fileserver-az.core.ac.uk/download/pdf/40108585.pdf .

아래 측정은 프로젝트용 계약 제안이다. 기호 및 분모가 틀렸을 때의 반례를 같이 기록한다.

| 입력 | 측정/정의 | 숨은 전제 및 실패 |
|---|---|---|
| 법선 모듈 $m_n$, 정면 모듈 $m_t$ (mm) | 도면/CAD에서 기준 원 직경 $d$ 및 이 수 $z$, 나선각 $\beta$ 확인; 기어 측정기에서 치형 및 피치 적합. $m_t=d/z$, $m_n=m_t\cos\beta$. | 이끝 직경을 기준 원으로 사용하거나 전위가 있는 소재에 무전위 치끝 식을 적용하면 잘못된 치홈 및 절입. ISO 21771-1: https://www.iso.org/standard/84949.html |
| 이 수 $z$ (개, 정수) | 도면 목표값과 완료품의 치형 계수 독립 확인 | 아직 이가 없는 블랭크에서 치 수를 실측했다고 하지 않는다. 가공 목표값과 완료품 확인값 분리. |
| 호브 줄 수 $s$ 및 홈 수 $g$ (정수) | 공구 도면/성적서 및 나사줄·홈 실물 추적. 줄 수는 창성 회전비, 홈 수는 절삭날 통과와 관계 | 홈 수를 줄 수에 넣으면 시간 계산이 $s/g$배가 되는 입력 오류. 근거 Abood (2002), §2.4–2.6, https://fileserver-az.core.ac.uk/download/pdf/40108585.pdf ; Klocke (2012), Fig.7, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf |
| 축 이송 $f_a$ (mm/공작물 회전) | CNC 실제 축변위 $\Delta x_a$ (mm)와 풀린 테이블 회전각 $\Delta\theta_g$ (rad)를 동기 측정해 $f_a=2\pi\Delta x_a/|\Delta\theta_g|$. | mm/min 또는 mm/hob-rev와 혼용 금지. 헬리컬에서 실제 회전인지 가상 창성 회전인지 구분. |
| 호브 외경 $D_h$ (mm), 호브 회전수 $n_h$ (rpm), 절삭속도 $v_c$ (m/min) | 재연마 후 외경 및 실제 엔코더, $v_c=\pi D_h n_h/1000$ | 공구 기준 원 직경과 이끝 직경을 섞거나 명령 rpm을 실제로 오인하지 않는다. |
| 치폭 $b$ 및 실제 스트로크 $L$ (mm) | 공작물 축방향 치폭과 접촉 경계 및 NC 축 위치 이력 | 치폭만 넣거나 나선각에 따른 길이 보정을 이미 축방향인 값에 두 번 적용하면 시간 오차. |
| 순절삭 토크 $M_h$ (N·m), 전체 전력 $P_\mathrm{grid}$ (W) | 호브축 토크 센서, 실제 rpm, 동일 조건 공회전, 전력계 | 드라이브 추정 토크와 절삭날 접촉 토크, 설비 전체 전력은 서로 다른 관측량. |

운동·이송 기호 근거: Endoy (1989), Gear Technology, 식 (1)–(7), https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; 실측 CNC·형상 및 장착 계측 근거: Azvar (2023), Ch.3,5, https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content . 위 측정 규칙은 이 자료의 정의를 사용하는 설계 제안이다.

### 1.2 가공 시간·설비 점유·첫 부품 리드타임은 서로 다른 관측량

제안 경계:

- NC 프로그램 진입부터 클램프/공구 준비를 포함하는 전체 점유 시간과 실제 절삭 이송 시작~종료를 분리.
- 급속 접근, 절입, 진입, 정상, 이탈, 복귀 및 공구교환의 시간을 구간으로 구분; 황삭과 정삭이 다른 경우 제거 대상 형상도 분리.
- 첫 부품에는 세팅 및 프로그래밍을 포함할 수 있으나 반복 작업의 모든 부품마다 부과하면 안 된다. 생산수량이 $B$개이면 배치당 1회 세팅 시간 $T_s$의 부품당 기여는 $T_s/B$ [s/개]. 양품당 시간은 전체 점유/양품 수로 별도 집계한다.

이 구분이 실제로 중요하다는 추가 관측: Joe Goral Sr. (2017), Gear Technology, August, p.38의 비교시험에서 30치 헬리컬, 치폭 2 inch(50.8 mm)의 첫 부품 전체 시간은 기존 수동기 34:31(2071 s), CNC기 25:43(1543 s). 실제 절삭시간은 각각 15:39(939 s, 1패스), 11:57(717 s, 2패스). https://www.geartechnology.com/ext/resources/issues/0817x/speed-matters.pdf . 이 값에서 직접 계산한 절삭 외 시간은 1132 s와 826 s. 전체시간 감소율은 $(2071-1543)/2071=25.50\%$, 절삭시간 감소율은 $(939-717)/939=23.64\%$. 두 패스가 한 패스보다 빠른 사례지만 기계·작업자·설정 및 절삭법이 모두 변했으므로 '패스 수를 늘리면 항상 빨라진다'는 인과 증거가 아니다. 오히려 단일 가공식으로 전체 생산시간을 설명할 수 없다는 사례이다. 저널의 산업 특집이므로 통제된 반복 실험과 동급으로 취급하지 않는다. CNC 실제 축 로그, 공구 줄 수, 세부 경계, 시간 측정기의 교정·반복성: not found.

## 2. (b) 운동학은 보존하고 부하에 대한 반례를 명시

### 2.1 이상 운동학과 실제 시간에 대한 반증 가능한 식

스퍼 기어의 강체 동기, 일정 회전·직선 축 이송 가정에서

$$n_g=\frac{s}{z}n_h,\quad v_a=f_a n_g,\quad T_\mathrm{ideal}=\frac{60zL}{s f_a n_h}.$$

$n_g,n_h$는 공작물·호브 rpm의 크기, $v_a$는 mm/min, $T_\mathrm{ideal}$은 초/패스. 이 식은 창성비 및 이송률 정의에서 유도된다. 근거 Endoy (1989), https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; Abood (2002), §2.6, https://fileserver-az.core.ac.uk/download/pdf/40108585.pdf .

반증 1 (대수적 예시, 실측 아님): 같은 $z,L,n_h$에서 줄 수가 1에서 2가 되면서 허용 이송이 기존의 40%로 낮아지면 $T_2/T_1=1/(2\times0.4)=1.25$이다. 다줄 호브가 시간을 단축한다는 명제는 다른 모든 변수가 고정될 때만 성립한다. 다줄과 홈 수 변화의 실제 토크 파형 근거 Klocke et al. (2012), Fig.7, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf . 40%는 반례를 위한 선택이며 실측 권장값이 아니다.

반증 2 (제안): 입력 이송이 부하에 의해 제한되는 시스템에서는 다음과 같이 모델링한다.

$$\dot q(t)=v_{a,\mathrm{actual}}(t)/60,\qquad T_\mathrm{pass}=\inf\{t:q(t)-q(0)\ge L\}.$$

$q$는 축방향 진행(mm), $t$는 s, $\dot q$는 mm/s. 이송 홀드 중에는 $\dot q=0$이고, 가공 완료 사건은 실제 경계를 넘는 순간에 일어난다. 명령 이송 $v_{a,\mathrm{cmd}}$로 계산한 시간과 실제 위치 기반 시간을 서로 비교해야 한다. 실제 가속/감속·모터 한계가 있으면 명령값을 실제값으로 치환할 수 없다. 과부하와 이송·속도 사이의 보편 제어법/임계치: not found; 기계별 NC 제어 및 한계값 필요.

헬리컬에서 공작물 축 회전은 창성비와 차동 위상을 포함한다. 이상 기하에 대한 잔차 검사용 제안:

$$r_\theta(t)=\Delta\theta_g-\sigma_h(s/z)\Delta\theta_h-\sigma_\beta(2\tan\beta/d)\Delta x_a.$$

$\sigma_h,\sigma_\beta$는 실제 축 좌표와 헬릭스 방향에 따른 ±1, $\theta$는 rad, $d,x_a$는 mm. 실제 장비의 전자 기어박스 및 좌표 방향을 확인하여야 하며, 호브 시프트 또는 다른 복합이송의 효과가 있으면 식을 확장한다. 이 잔차가 0에 가깝다는 것은 운동의 적합성이지 칩 생성 및 힘의 적합성이 아니다. Azvar (2023), Ch.3, https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0 ; Abood (2002), Ch.4, https://fileserver-az.core.ac.uk/download/pdf/40108585.pdf .

### 2.2 Hoffmeister 최대 칩 두께식 외삽은 부하의 과소 예측으로 연결될 수 있다

Brecher, Brumm & Krömer (2015), "Design of Gear Hobbing Processes Using Simulations and Empirical Data", Procedia CIRP 33, 484–489, https://publications.rwth-aachen.de/record/540091/files/540091.pdf . Fig.3은 Hoffmeister 식과 SPARTApro의 비교다. 원래 Hoffmeister가 다룬 모듈은 4 mm 미만이며, 논문은 1–30 mm 변화의 특정 기하에서 일부 차이가 55%에 달한다고 설명한다. 논문의 Fig.6 비교에서는 기존식이 20%, 28% 차이를 보이는 사례에 새 식이 각각 1.5%, 4% 차이를 보였지만, 한 사례에서 두 식이 비슷하면서 침입 기하 해가 약 20% 더 컸다. 원문의 %는 저자가 제시한 비교 수치이며 서로 다른 표현(더 큼/차이)의 분모를 임의로 통일하지 않는다. 무엇보다 비교 참조는 SPARTApro 수치해, 실제 칩 두께 계측값이 아니다. 따라서 새 근사의 1–30 mm 입력 영역은 실험 부하 검증 영역과 같지 않다.

최대 칩 두께의 정의와 오차 계약(제안):

$$h_{\max}=\max_{q,\phi,j}h_j(q,\phi),\quad e_h=\hat h_{\max}-h_{\max,\mathrm{ref}},\quad \epsilon_h=100e_h/h_{\max,\mathrm{ref}}.$$

$h_j$는 해당 진행량 $q$ (mm), 호브 위상 $\phi$ (rad), 날/절삭날 요소 $j$에서 실제 미절삭 두께(mm). $e_h$는 mm, $\epsilon_h$는 %, 참조 최대 두께가 양수일 때 정의된다. 참조를 실측과 CAD 교차 해로 따로 표기한다.

최대값만으로 평균 힘이 결정되지 않는 대수적 반례: 두 칩이 동일한 최대 두께 $H$ (mm)와 동일 폭 $w$ (mm)를 가졌더라도, 하나는 절삭각 전 구간에서 $H$, 다른 하나는 그 구간의 1/2에서만 $H$라면 면적 비례 평균 힘은 두 배 차이 난다. 같은 최대 칩 두께를 가지는 조건을 동등 부하로 취급하는 것은 정보 소실이다. 이는 합성 반례이며 실제 호빙 형상으로 주장하지 않는다. 칩 두께 분포의 중요성에 대한 1차 근거: Zhang et al. (2019), Fig.4,8, https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm .

Troß, Löpenhaus & Klocke (2019), Procedia CIRP 79, 68–73, https://doi.org/10.1016/j.procir.2019.02.013 ; Troß, Brimmers & Bergs (2021), Procedia CIRP 99, 232–236, https://doi.org/10.1016/j.procir.2021.03.032 는 반경-축 복합 진입이 최대 칩 두께에 영향을 준다는 연구 및 약 20,000개 수치 사례의 회귀 모델을 제시한다. 2021년 논문의 새 시뮬레이션으로 검증했다는 것은 원래 시뮬레이터의 대리모델 검증이고 독립 실험 검증은 아니다. 초록/발행사 색인에서 확인했으며 전체 회귀식 및 실측 비교: not found.

**실무 판정:** Hoffmeister식은 칩 두께 스크리닝으로 제한한다. 큰 모듈, 다른 진입 방식, 다른 공구에서 정확도 주장을 금지한다. 새 식이라도 CAD 침입 계산과 독립 실측 두 관문을 분리한다.

### 2.3 체적 평균 에너지 모델의 비식별성

$$Q=\frac{\Delta V}{\Delta t},\quad P_\mathrm{cut}=u_c Q,\quad \omega_h=2\pi n_h/60,\quad \hat M_h=P_\mathrm{cut}/\omega_h.$$

$Q$ mm³/s, $\Delta V$ mm³, $\Delta t$ s, $u_c$ J/mm³, $P$ W, $\omega_h$ rad/s, $M$ N·m. 마지막 식은 호브축이 순절삭 일을 지배하고 $|\omega_h|>0$일 때의 추정이며 부호 정의는 별도. Ohtubo (1989), JSME Series C, 55(511), https://doi.org/10.1299/kikaic.55.820 는 단위절삭동력 사용의 근거다. Milner & Raafat (1976), IJPR 14(5), 569–581, https://doi.org/10.1080/00207547608956376 의 실험은 절삭속도가 피크토크와 평균 절삭동력 양쪽에 유의한 영향을 준다고 보고한다. 따라서 일정 $u_c$ 가정은 조건부이다.

전력으로부터 식별하려는 경우의 제안 모델:

$$P_\mathrm{grid}=P_0(n_h,n_g,\text{state})+P_\mathrm{aux}+P_\mathrm{cut}/\eta,\quad 0<\eta\le1.$$

$P_0,P_\mathrm{aux}$ W, $\eta$ 무차원. 측정된 $P_\mathrm{grid}$ 하나와 $Q$ 하나만 있으면 세 미지수 $P_0+P_\mathrm{aux},u_c,\eta$를 개별적으로 식별할 수 없다. 예컨대 공회전 기저가 $\delta P$만큼 틀리면 $u_c$의 오차는 $-\eta\delta P/Q$ [J/mm³]로 커진다. 특히 정삭에서 제거율이 작을수록 역산 계수의 오차가 확대된다. 이는 식에서 유도한 결과이며 실측 계수 범위가 아니다. 설비 전력과 단계 분해의 실측 근거: Soares et al. (2021), IJAMT, 공개 원고 Fig.7–9, https://doi.org/10.21203/rs.3.rs-663069/v1 .

기계축에 실제로 작용하는 모터 토크를 관측했다면 비교 대상에는 관성·손실·다른 축이 포함될 수 있다. 단일 축에 대한 진단용 식:

$$M_\mathrm{drive}=J_\mathrm{eq}\dot\omega+M_\mathrm{loss}(\omega,T)+M_\mathrm{cut},$$

$J_\mathrm{eq}$ kg·m², $\dot\omega$ rad/s², 나머지 N·m, $T$는 온도(K). 가속 구간에서 $M_\mathrm{drive}-M_\mathrm{loss}$를 절삭토크로 오인하면 관성항이 누락된다. 계수나 손실함수의 보편값: not found. 동일 축 이력에서 공회전, 스핀들 기계 출력, 전기 입력을 별도로 기록한다(제안). 구동 전류 대신 직접 측정이 필요한 문제의 연구 근거: Azvar et al. (2021), CIRP Annals 70(1), 95–98, https://doi.org/10.1016/j.cirp.2021.04.082 .

### 2.4 간헐 절삭의 접촉 상태와 작은 칩

한 절삭날 요소의 접촉 indicator $I_j$를 둔다. $h_j$ mm, 절삭날 유효 접촉 길이 $w_j$ mm, $a_j=h_jw_j$ mm².

$$F_{\ell j}=I_j(K_{\ell c}a_j+K_{\ell e}w_j),\quad
M_{h}=\sum_j (\mathbf r_j\times R_j\mathbf F_j)\cdot\mathbf e_h.$$

$\ell$은 국소 성분, $K_{\ell c}$ N/mm², $K_{\ell e}$ N/mm, $F$ N, $\mathbf r$ m, $R$ 좌표 회전, $\mathbf e_h$ 호브축 단위 벡터; $M$ N·m. 선형 mechanistic 형태 및 국소 좌표 합산은 Azvar (2023), §2.2,4, https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content .

반례: $h_j\to0$이라도 접촉과 문지름이 남아있을 수 있으므로 "제거 체적 0"과 "힘 0"을 동일시할 수 없다. $F_\ell/(h w)=K_{\ell c}+K_{\ell e}/h$이고 $h>0$에서 작은 두께일수록 날끝항이 지배한다. Kienzle형 $F=K_1hw(h/h_0)^{-m}$ ($h_0=1$ mm, $K_1$ N/mm², $m$ 무차원)은 $0<m<1$에서 $h\to0$이면 힘 자체는 0에 접근하므로 접촉·문지름의 유한 힘을 보편적으로 보장하지 않는다. Azvar의 §4.2.4는 매우 작은 칩에서 비선형 및 ploughing을 지적한다. 최소 칩 형성 두께의 호빙 공통 임계값: not found.

권고 상태 구분: NO_CONTACT → 절삭력 0, CONTACT_NO_CHIP → 체적 0·문지름 부하 미검증, CHIP_FORMING → 보정된 모델 적용. 접촉 여부를 단순히 $h>0$로만 판단하지 말고 이전 형상, 날끝 및 접촉 조건을 본다. 이는 연구에서 지적한 한계를 반영한 새 상태 모델 제안이며, 문지름 계수에 임의 숫자를 넣지 않는다.

## 3. (c) 계수 범위와 실패 영역: 공개 수치의 진짜 의미

### 3.1 새로 확보한 계수: 동일한 범위 안에 있는 것이 아니다

Azvar (2023), University of Waterloo 박사학위 논문 본문, Tables 5.1–5.5, 5.9–5.11, Eq.5.14–5.21: https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content .

해당 연구는 AISI 4320, ASP 2052 호브, 법선 모듈 3.175 mm, 1줄/14홈, 외경 75.68 mm, 공구 경사각 0°, 공작물 치폭 56.6 mm의 스퍼 30치 및 헬리컬 29치(15°)를 시험했다. Tables 5.4–5.5의 명목 속도는 30 또는 55 m/min, 축 이송 0.75/1.5/3.0 mm/work-rev, 절입 7.143/6.743/0.4 mm이다. 이 값은 실험한 점의 모음이며 모든 교차 조합을 시험한 연속 유효 영역이 아니다.

| 계수 | 발표 수치 | 측정·식별 조건과 제한 |
|---|---|---|
| 수직 경사면 법선/마찰 힘 Kienzle 계수 $K_v,K_u$ | 1300, 400 (논문의 수치 관례; mm 입력, $h_0=1$ mm로 정규화하면 N/mm²) | Table 5.10, AISI 4320의 Trial 1 일부 힘 이력을 이용한 역보정. 각각 법선/마찰의 별도 계수, 동일 성분의 범위가 아님. |
| Kienzle 지수 $v,u$ | 0.3, 0.1 (무차원) | 같은 보정; 일반 절삭방향 지수로 그대로 전용 금지. |
| 경사 절삭 모델 날끝 계수 $K_{te},K_{fe}$ | 21.5, 59.5 N/mm | Table 5.9, 동일 실험의 역보정, 주/이송 성분. |
| 전단각 $\phi_n$, 마찰각 $\beta_n$, 전단응력 $\tau_s$ | 27.5°, 22.5°, 668.5 MPa | Table 5.9, 보정 최적값. 각과 응력의 독립 측정값이 아니다. |
| 탐색한 전단응력·전단각·마찰각 | 400–1000 MPa, 10–50°, 10–50° | §5.4.2.1, 탐색 격자 범위; 실측 물성 범위나 신뢰구간으로 등록 금지. |
| $K_u,K_v,u,v$ 탐색 범위 | 200–1000, 800–2000, 0–1, 0–1 | Eq.5.19; 최적화를 위한 후보 값이지 소재의 측정 분포가 아님. |

모든 행 근거: Azvar (2023), 위 원문 URL. 독립 직교절삭으로 얻은 같은 계수의 신뢰구간·교정 공분산·경도별 범위: not found. 표의 수치를 다른 재료 또는 호브 형상에 전용하지 않는다. 원문이 사용하는 $F_u=K_u bh^{1-u}$, $F_v=K_v bh^{1-v}$는 mm 단위 관례이므로 프로젝트에서는 $F_u=K_u bh(h/1\mathrm{mm})^{-u}$, $F_v=K_v bh(h/1\mathrm{mm})^{-v}$로 단위 정규화를 명시한다. $b,h$ mm, $F$ N. $u,v$는 재료의 마찰·법선 방향에 관한 서로 다른 지수이고 체적 비절삭에너지 $u_c$와 다른 값이다.

### 3.2 중국 실험: 단일 계수의 실패 및 계수 표의 내부 주의점

Zhang Rong-chuang, Li Bai-chun, Zhang Jing-qiang (2019), "Prediction of Cutting Forces in Gear Hobbing of Cylindrical Gears", Journal of Northeastern University (Natural Science) 40(7), 980–985. DOI https://doi.org/10.12068/j.issn.1005-3026.2019.07.013 ; 중국어 원문 https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm .

Table 1: HSS 6542/45호강, 모듈 2 mm, 36치, 치폭 30 mm, 스퍼, 클라임, 호브 1줄·14홈·외경 71 mm·경사각 0°, 이송 1 mm/rev, 절입 4.5 mm, 속도 25 m/min. DMU50 5축과 Kistler 9123C로 실험했다. §2.4는 여러 날 부분의 칩 흐름 간섭 때문에 일정 계수가 부적합함을 설명한다. Table 3의 수치는 다음과 같다(원문 수치; 지수 무차원).

| 원문 그룹 | $K_t$ N/mm² | $m_t$ | $K_a$ N/mm² | $m_a$ |
|---|---:|---:|---:|---:|
| 1 | 1792 | 0.1989 | 472 | 0.2132 |
| 2 | 6258 | 0.1989 | 3623 | 0.2132 |

여기서 $m_t$는 이 표에 한하여 힘 법칙 지수이며 앞의 기어 정면 모듈 $m_t$와 동명이다. 구현 이름을 구분한다. 표 그대로 비교하면 계수 크기가 약 3.49배, 7.68배 다르다(산술값). 그러나 본문은 간섭에서 힘이 크게 증가한다고 설명하고 그룹 1을 간섭, 그룹 2를 비간섭에 대응시키는 문장을 쓰므로, 표 크기만으로 그룹의 인과·상대 크기를 재해석해서는 안 된다. 저자 의도, 독립 계수 실험 이력, 칩 간섭 상태별 오차 및 계수 불확도: not found. 이는 원문 표/본문을 재검토할 항목이지 표의 오기라고 확정하는 것이 아니다.

Fig.8에서 계산과 측정 힘의 전체 경향은 비슷하지만 일부 구간의 차이가 크고 작은 z 성분의 진폭 차이도 보고됐다. 저자는 진동과 간섭 상황에 대한 고정 계수 사용을 원인으로 지목한다. 즉, 전역 RMS·형상 일치 평가만 통과해도 국소 피크는 실패할 수 있다. 별도 3성분 계수를 쓰더라도 동일한 칩 생성 방향·간섭을 가정할 수 있는 범위에서만 유효하다.

### 3.3 속도·모듈·공구 소재·마모에 대한 반대/무효 결과

| 사례 | 조건 및 관측 | 일반화 금지 |
|---|---|---|
| Kühn et al. (2023), IJAMT 126, 1279–1292, §4, https://link.springer.com/article/10.1007/s00170-023-11158-x | PM-HSS, 18CrNiMo7-6, 모듈 2.557 mm, 200 m/min, 이송 2.5 mm(논문 표기), 건식 fly-cutting. 날끝 반경 10,18,22,30 μm 및 비대칭 형상계수 K=0.3,1,3. 반경의 마모 효과를 확인하지 못했고 K=3에서 수명이 가장 짧았다. | 저자도 데이터 추가와 통계 검증을 요구했다. 마모 관측을 힘 계수의 0 효과로 바꾸지 않는다. |
| Sari et al. (2019), Wear 426–427B, 1563–1572, https://doi.org/10.1016/j.wear.2018.12.037 | 모듈 2.56 mm, 39치, 건식 정삭 유사시험, 속도 250–2250 m/min 조사. 특정 고속 PCBN 시험은 갑작스러운 파손으로 안정 가공 실패, carbide는 높은 생산성을 보임. | 시험 전체 속도 범위가 모든 공구에 유효하다는 뜻이 아니다. PCBN의 정확한 파손 임계속도·확률·독립 반복: not found. 발행사 원문 접근 403으로 초록/색인 근거. |
| Stein, Lechthaler, Krassnitzer, Albrecht, Schindler & Arndt (2012), Procedia CIRP, 220–225, https://doi.org/10.1016/j.procir.2012.04.039 | 건식 호빙의 공구·코팅 비교 유사시험들은 실제 호빙과 복잡성·비교가능성이 다르다고 비판한다. | 유사시험의 성공을 전체 패스의 재현 성공으로 등록하지 않는다. 원문 접근 403으로 초록 제한. |
| Troß, Brimmers & Bergs (2022), Forschung im Ingenieurwesen 86, 627–638, https://link.springer.com/article/10.1007/s10010-021-00531-5 | 전체 한 날 FE 해석에서 40 μm 요소보다 작은 칩 두께 때문에 힘이 축약 모델보다 최대 70% 크게 계산됐다고 보고. 힘 측정 간섭 때문에 fly-cutting 검증은 토크에만 의존. | 큰 계산 비용/세밀 FE가 참값을 보장하지 않는다. 70%는 FE↔모델 차이이고 실측 토크 오차가 아니다. |
| Dong et al. (2016), IJAMT 86, 2771–2779, https://doi.org/10.1007/s00170-016-8400-3 ; https://www.researchgate.net/publication/292338812_Machinability_improvement_of_gear_hobbing_via_process_simulation_and_tool_wear_predictions | Fig.9–10, 기존 및 개선 공구의 토크를 비교. 가공 수량에 따라 토크가 증가하며 새 개선 공구의 평균 토크는 기존 새 공구 대비 14% 낮았다고 보고. | 공구 기하와 상태가 달라지면 일정 부하 계수를 재사용할 수 없다. 동일 공구 마모에 대한 보편 단조율 및 인과계수는 not found. |

이 결과들이 말하는 것은 계수표에 단순 최솟값/최댓값을 넣어 불확도를 해결할 수 없다는 점이다. 재료명, 열처리·경도, 코팅·날끝, 구체 호브 기하, 절삭속도, 칩 두께 및 간섭 상태, 냉각, 공구 사용 이력, 기계와 계측 장착을 조건으로 기록해야 한다. 실험에서 얻은 계수·역보정값·FE 물성·회귀 탐색 범위·제조사 권장값을 별도 데이터 종류로 유지한다(제안). 독립적으로 계측한 여러 재료의 동일 성분 계수에 대한 보편 신뢰구간: not found.

### 3.4 복잡 모델이 언제 오히려 불리한가

Azvar (2023), Table 5.11 비교: https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content .

| 모델 | 전체 정규화 RMS (%) | $F_z$ RMS (N) |
|---|---:|---:|
| 직교 모델 | 16.5 | 170.5 |
| 경사 모델(직교→경사 변환) | 15.9 | 170.5 |
| Kienzle 계수로 보정한 경사 모델 | 15.6 | 212.6 |

0.9 percentage point 개선과 $F_z$의 42.1 N 악화가 동반된다(표에서 계산). 이 비교는 단일 실험의 일부 구간을 이용한 보정과 해당 실험 비교를 포함하고 있어, 독립 외부 평가에서의 성능 우월성을 입증하는 것은 아니다. §5.5.1의 저자는 해당 조건에서 호브 회전 성분이 상대 절삭속도의 약 90%여서 단순 직교 가정도 합리적이지만, 작은 호브 rpm/공격적 이송/비표준 경사면에서는 그렇지 않을 수 있다고 설명한다. 보편 90% 기준이나 임계 rpm: not found.

제안: 직교 근사와 경사 근사를 모두 시험할 수 있게 하되 모델의 전환 기준은 국소 상대속도 벡터 및 각도, 예측 목적에 대한 허용오차로 결정한다. 각 공구 조합에서 독립 검증하기 전 복잡 모델을 우선 채택하지 않는다. 복잡성이 늘어도 보정 계수의 독립성 및 해석 가능성은 따로 검사한다.

### 3.5 이산시간 해상도와 저장·복원

Azvar (2023), §4.9, Fig.4.15–4.17, https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content . 특정 수치 사례에서 10 ms 스텝은 주로 힘의 저주파 부분만 재현했으며 더 작은 스텝에서 수렴했다. 논문은 실험 비교용으로 dexel 0.1 mm, 1 ms를 선택했고, 해당 통과주파수는 53.66 Hz였다. Fig.4.17 부근 본문에는 dexel 크기 부등호가 직관 및 인접 수렴 설명과 어긋나 보이는 표기가 있다. 화면 확인 요청이 실패했으므로 해당 부등호를 임의 수정하거나 엔진 승인 한계로 채택하지 않는다. 1 ms/0.1 mm도 모든 호빙의 해상도 기준은 아니다.

$$f_\mathrm{gash}=g n_h/60\quad[\mathrm{Hz}],\qquad E_k=\int_{t_k}^{t_{k+1}}M_h(t)\omega_h(t)\,dt\quad[\mathrm J].$$

주파수 식은 균등 홈의 통과수에서 유도된다. 고정된 공장 틱으로 순간 힘을 읽으면 위상에 따라 동일 모델의 피크를 지속적으로 누락하거나 같은 고부하 위상을 반복할 수 있다. 실제 통과 고조파 및 구조 응답까지 표현하려면 내부 해상도와 계측 대역폭의 검증이 별도 필요하다. 공장 스텝을 줄이기만 해서는 낮은 공간 해상도 문제를 해결하지 못한다. 위 Azvar 원문 §4.9 참조.

제안: $q,\phi,\mathrm{stock}$과 공구 상태를 저장하고, 미세 시뮬레이션은 사전 계산한 위상·진척 테이블을 사용하되 이전 제거형상과 일치할 때만 사용한다. 시간 스텝과 공간 해상도를 각각·동시에 세분화하여 에너지·평균·정적 피크 각각의 수렴을 확인한다. 공장 단위로는 작업 완료 시각 및 에너지를 부분 틱 적분으로 전달한다. 피드 홀드·재시작 후 미제거 체적 및 위상 재현 테스트를 별도 마련한다. $E$는 기계 일 적분이지 전기 입력 장부와 동일하지 않다.

## 4. (d) 실측 자료: 토크 파형·가공시간을 공개했다고 재현 가능한 것은 아니다

### 4.1 추가 실측 자료와 원 표/그림 위치

| 출처·학술 정보 | 공개 관측 위치/조건 | 불확도 및 독립성 |
|---|---|---|
| Dong, Liao, Shin & Zhang (2016), "Machinability improvement of gear hobbing via process simulation and tool wear predictions", IJAMT 86(9–12), 2771–2779, https://doi.org/10.1007/s00170-016-8400-3 ; 저자 원문 https://www.researchgate.net/publication/292338812_Machinability_improvement_of_gear_hobbing_via_process_simulation_and_tool_wear_predictions | §4.3 Fig.9는 공작물 100개 가공 간격의 스핀들 토크 기록/이력, Fig.10은 실측과 계산 토크 비교, Fig.11–12는 마모. 34Cr4 및 carbide를 사용한 FE 모델이라는 본문 조건을 확인. | Fig.9는 장기 마모 이력이며 호브 한 회전의 미세 위상 파형으로 바꾸면 안 된다. 실제 토크 센서의 교정·범위·샘플링·raw CSV·동기 NC 이력: not found. |
| Zhang, Li & Zhang (2019), J. Northeastern Univ. 40(7), 980–985, https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm | Table 1(조건), Table 3(계수), Fig.5–6(측정), Fig.8(360° 동안 측정 및 예측 3분력) | Kistler 9123C. 그림은 N 단위 힘이고 N·m 토크 파형이 아니다. 교정 불확도·raw force CSV·토크 모멘트 암: not found. |
| Azvar (2023), University of Waterloo, https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content | Tables 5.1–5.5(입력), Fig.5.3(원 신호/보정), 5.5(충격 FRF), Tables 5.6–7(FRF 계수), Fig.5.9 및 5.14–15(시간별 힘), Tables 5.12–13(오차); Trial 1 전체 분석 20–220 s. | 회전형 Kistler 9123C를 공작물 측에 적용. 힘 이력을 직접 호브 토크로 간주 불가. 힘과 위치를 동기 기록했지만 별도 원시 파일 및 전체 교정 예산: not found. 200 s는 분석 구간 길이, 전체 설비 사이클 아님. |
| Goral Sr. (2017), Gear Technology August p.38, https://www.geartechnology.com/ext/resources/issues/0817x/speed-matters.pdf | Time study: 첫 부품 34:31 vs 25:43, 실제 절삭 15:39 vs 11:57, 1패스 vs 2패스. | 산업 비교의 원문 텍스트는 공개. 초단위 표기 자체를 ±1 s 정확도로 해석 금지. 시간계·동기 축 로그·실험 반복/분산: not found. |
| Klocke et al. (2012), Gear Technology, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf | 기존 보고서의 직접 호브 토크 후보 Fig.7; 한 호브 회전의 계산 및 측정. 2줄, 17홈, 120 m/min. 실측 진폭이 계산보다 큼. | 기존과 중복되는 이유: 토크 파형 자체에 관한 결정적인 직접 반증. 측정 토크의 교정 불확도·원시 CSV: not found. |
| Duta, Geonea, Popa & Sass (2022), Applied Sciences 12, 8027, https://doi.org/10.3390/app12168027 ; https://www.mdpi.com/2076-3417/12/16/8027 | 기존 보고서의 Table 3 및 Fig.4, 시간 토크 및 스펙트럼. | 기존에 보고한 조화식/최대 토크 불일치를 독립 검증 실패로 보지 않고 자료 정의 확인 필요로 둔다. 원시 CSV·교정 예산: not found. |
| Soares et al. (2021), IJAMT, https://doi.org/10.1007/s00170-021-08331-5 ; https://doi.org/10.21203/rs.3.rs-663069/v1 | 기존 자료 Fig.7–8: 황삭 130 s, 정삭 35 s, 사이클 200 s. | 단계 시간 및 총 전력 공개, 축 이력·토크 동기 원시 자료 not found. 새로운 시간 비교와 함께 경계 검사에만 사용. |

공개 원 그림을 디지타이즈하지 않았다. PDF 페이지 이미지 요청은 Waterloo, RWTH 및 Gear Technology 시간기사에서 캐시 오류로 실패했으며 본문의 텍스트·표·캡션을 사용했다. 사진이나 그림의 정확한 좌표, 새 숫자 파형을 추정하여 채우지 않았다. 전체 패스의 호브축 토크 원시 시계열과 실제 CNC 명령/실측 이력, 공구 형상, 계수 독립시험, 시간 관측, 교정 불확도가 동시에 공개된 자료: not found.

### 4.2 센서가 보여주는 값도 모형의 산출물이다

Azvar (2023), §5.3, Fig.5.3–5.5, Eq.5.1, https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content . 저자는 회전형 동력계에 실제 절삭이 없는 상태에서도 x/y 방향 ±40 N 수준 신호가 나타났고 심압대 예압을 원인으로 추정했다. 동기화한 air-cutting 데이터를 감산하고 z축 드리프트를 선형 보정했다. 센서 자체의 약 10 kHz 대역폭과 달리 장착 구조의 약 1 kHz 미만 공진에 의해 응답이 왜곡됐다. 충격 시험으로 FRF를 얻은 후 Kalman 필터로 재구성했다. ±40 N은 해당 설정의 기생력이지 통계적 표준불확도 또는 모든 기계의 잡음값이 아니다.

이 문제를 토크 측정에 적용하는 진단식(제안):

$$Y(\omega)=H(\omega)X(\omega)+B(\omega)+N(\omega).$$

$Y$는 센서 관측, $X$는 실제 힘(N) 또는 토크(N·m)의 푸리에 성분(변환 규약 동일), $H$는 장착계 전달함수(같은 물리량일 때 무차원), $B$는 기저·드리프트, $N$은 잡음, $\omega$ rad/s. 센서 설치 후 전달함수를 확인하지 않고 피크 예측을 비교하면 구조 증폭과 절삭 모델 오류가 구분되지 않는다. $H$가 작은 대역에서 단순 역필터는 잡음을 증폭시킬 수 있다. 이것은 식에서 유도한 일반 계측 문제이며 Azvar의 특정 FRF/필터 계수를 호브축에 재사용할 근거는 not found.

특히 실측 3분력을 합성하여 토크라고 부르는 것은 오류이다. 모멘트는 $\mathbf r\times\mathbf F$의 축 투영이고 합력만 측정하면 여러 힘의 작용점이 상쇄될 수 있다. 공작물 측 힘, 공작물 축 토크, 호브축 토크, 전기 입력을 서로 다른 채널로 명명한다. Klocke Fig.7의 호브축 토크와 Azvar 및 Zhang의 공작물/계측 좌표 힘은 같은 데이터 종류가 아니다. https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm ; https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content .

## 5. (e) 독립 검증의 반례 및 held-out 계약

### 5.1 보정과 검증을 분리하지 않으면 틀린 모델도 합격할 수 있다

Azvar (2023), §5.4.2.2, Eq.5.17–5.21, Tables 5.9–13: https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content . Trial 1의 전체 비교 이력 20–220 s 중 20–40 s와 80–100 s(총 40 s)를 계수 보정에 사용하고, 같은 Trial 1 전체 및 다른 실험에 적용했다. 따라서 해당 Trial 1 전체 오차를 순수 held-out이라고 인용하면 안 된다. 다른 trial은 조건이 바뀐 외부 구간 검증에 더 가깝지만 동일 기계·공구·연구 절차이며 다른 기관의 독립 재현은 아니다.

원문 RMS 분모:

$$R_\mathrm{paper}=100\sqrt{\frac{1}{3S}\sum_{i=1}^S\sum_{\ell=x,y,z}
\left(\frac{F_{\ell,i}^{obs}-F_{\ell,i}^{pred}}{\max_i F_\ell^{obs}}\right)^2}.$$

$S$는 평가 시간점 수, 각 $F$는 N, 분모는 축별 관측 최대값(N), 결과 %이다. 이는 기존 일반 조사에서 확보하지 못했던 정규화 정의다. 분모는 절댓값 최댓값이 아닌 원문 식의 max로 기록한다. 각 축의 절대 RMS도 별도 표로 제시된다. 정삭에서 작은 관측 분모와 잡음이 상대오차를 높일 수 있으므로 상대오차 증가 자체를 물리 오차 증가와 동일시할 수 없다. 반대로 정삭 힘·정확도가 덜 중요하다는 의미도 아니다.

| 논문 시험 | $F_x$ RMS N (%) | $F_y$ RMS N (%) | $F_z$ RMS N (%) |
|---|---:|---:|---:|
| Trial 5 황삭 | 96.2 (16.6) | 92.0 (17.2) | 246.2 (10.3) |
| Trial 5 정삭 | 46.58 (29.3) | 36.4 (30.6) | 88.0 (24.1) |
| Trial 9 황삭 | 147.0 (17.3) | 154.8 (18.1) | 368.8 (13.1) |
| Trial 9 정삭 | 84.3 (36.2) | 71.1 (31.6) | 110.9 (24.1) |

출처: Azvar (2023), Tables 5.12, 5.13, 위 원문 URL. 동일 데이터에서 상대오차는 정삭에서 악화하면서 절대 RMS는 작아지는 반례이다. 계획용 평균 부하, 동적 과부하 및 정삭의 작은 부하 검출은 서로 다른 허용오차를 갖는다.

정량적인 독립 연구자의 동일 모델 재현 실패, 원시 CSV를 사용해 본 보고서가 직접 계산한 RMSE: not found. 본 보고서에서는 원문 오차를 검토했지 새 실험 또는 독립 재현을 수행하지 않았다.

### 5.2 공개 자료에서 가능한 반증용 외부 사례 (예약 검증)

기존 보고서의 Klocke 직접 토크 사례를 반복하기보다는 새로 확보한 다음 사례를 분리한다.

**후보 A — Zhang (2019) 1회전 3분력**: Table 1 입력, Fig.8 출력. 스퍼 36치, $m_n=2$ mm, 치폭 30 mm, $s=1,g=14,D_h=71$ mm, $v_c=25$ m/min, $f_a=1$ mm/rev, 절입 4.5 mm, HSS 6542/45호강. https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm . 일정 속도 가정으로 $n_h=1000(25)/(\pi71)\simeq112.08$ rpm, $n_g=n_h/36\simeq3.113$ rpm, 한 회전 시간 약 0.535 s, 치폭 통과만의 시간 약 578 s. 이들은 입력으로부터 유도한 명목 계산이지 실측 가공시간이 아니다. 예측 대상: 같은 센서 좌표의 3분력 N, RMS N 및 위상별 편차; 호브 토크 N·m는 독립 모멘트 정보가 없으므로 후보 A의 검증에서 제외한다. 누락된 공구 상세 형상·독립 계수·원 위상/진행 위치·실험별 교정: not found. Table 3 계수를 Fig.8에 맞추거나 반대로 역산하여 독립 검증이라고 하지 않는다.

**후보 B — Azvar (2023) Trial 9 정삭**: Table 5.1/5.3/5.5 입력, Table 5.13 및 Fig.5.16 결과 참조. AISI 4320, 29치, 헬릭스 15°, 폭 56.6 mm, 법선 모듈 3.175 mm, ASP 2052 1줄/14홈, 75.68 mm. 정삭 속도 55 m/min, 이송 0.75 mm/work-rev, 절입 0.4 mm, Table 5.5 반경 이송 표기 0.4 mm/WR. 정삭 전 형상은 6.743 mm 절입의 황삭 이력에서 만들어야 한다. https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content . 출력은 3분력 및 정삭에서의 상대/절대 오차, 시간 이력 전체 비교는 원 CNC 로그가 필요하다. 논문의 오차를 이미 읽었으므로 이 조사 자체는 블라인드가 아니다. 공개 그림의 개별 정삭 raw 시간점, 실제 보정 전후 힘 및 전체 axis log: not found. 저자에 대한 공정 비교의 재검토는 가능하지만 현 엔진의 정량 합격에 사용할 수 없다.

**후보 C — Goral (2017) 시간 비교**: 위 §1.2의 첫 부품/절삭 경계 차이 검사를 위한 자료. https://www.geartechnology.com/ext/resources/issues/0817x/speed-matters.pdf . 939 s와 717 s를 입력해 다시 출력하면 회귀 테스트일 뿐 예측 검증이 아니다. 실제 $L,f_a,s,n_h$의 시간별 입력: not found. 완전한 공개 held-out 호브축 토크·패스시간 동시 검증 자료: not found.

### 5.3 새 현장 봉인 시험: 시간과 부하의 실패를 동시에 탐지

다음은 실행하지 않은 시험 설계 예시다. 실제 가공조건은 공장 책임자가 공구·설비 안전범위 내에서 선정하고 검증 결과를 보기 전에 고정한다. 출처의 실제 레시피를 그대로 권장하는 것이 아니다.

| 항목 | 봉인 예정 시험 H (합성 설계, 숫자는 예시) |
|---|---|
| 공작물/공구 | 스퍼, 36치, 모듈 2 mm, 치폭 30 mm, C45 및 HSS 계열이라는 Zhang의 조건에서 착안하되 실제 공구와 소재 로트·경도·날끝·코팅을 신규 기록. 실제 시험용 지름 80 mm, 1줄/12홈 가정. |
| 독립 경로 | 실제 NC 계획으로 $L=48$ mm를 선정한다는 가정. 진입/이탈 간섭을 검증하고 길이 고정. 소재 이전/이후 CAD 및 질량 수집. |
| 운전 이력 | 240 rpm, 1.5 mm/work-rev로 0≤q<24 mm, 그 뒤 120 rpm, 1.5 mm/work-rev로 24≤q<48 mm. q=24 mm에서 실제 변속 과도 및 5 s 축 이송 홀드 로그 별도; 분석 해는 순간 변속, 홀드 중 공회전 가정. 안전 권장 조건 아님. |
| 예측 시간 | 첫 구간 $n_g=240/36=6.667$ rpm, $v_a=10$ mm/min, $T_1=144$ s. 둘째 구간 $v_a=5$ mm/min, $T_2=288$ s. 5 s 홀드 포함 437 s. 실제 가감속은 사전 CNC 명령 및 독립 실제 축 이력으로 시간 적분. |
| 주 관측량 | 패스 시간 s, 제거 체적 mm³, 정상 구간 평균 순절삭 호브 토크 N·m, 총 순절삭 에너지 J. 구간별 비교를 통해 속도 독립 $u_c$ 가설의 실패 여부 검정. |
| 보조 관측량 | 같은 계측 대역폭에서 동적 피크 N·m, 무부하·가속·홀드 토크 N·m, grid kWh, 작업 후 치면 품질, 각각 독립 판정. |
| 훈련 세트 | 별도 작업물/공구로 수행한 계수 보정, 무부하 및 FRF/센서 교정. H의 두 속도 조건을 평가에 맞춰 재회귀 금지. 속도별 계수 모델을 비교하려면 독립 훈련 세트에서 먼저 고정. |
| 출력 접근 | 검증 담당자가 시간, 토크·엔코더 동기 로그와 제거 형상을 봉인. 예측자는 입력만 받고 계수·코드·형상테이블·전처리·관측량·허용오차를 해시로 고정. |
| 결과 | 예측 시간 437 s는 합성 계산. 실제 토크·가공시간·오차 및 합격 여부: not found, 현장 시험 미실행. |

합성 시험의 의의: 일정속도만 맞추어 보정한 모형은 속도 변경·홀드에서 실패할 수 있다. 기존 물성·관측 기반 사례의 근거 Zhang (2019), https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm ; 절삭속도 의존 Milner & Raafat (1976), https://doi.org/10.1080/00207547608956376 ; Azvar (2023), https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content . 수치 437 s는 시험 입력에서 계산한 값이므로 출판된 실험 시간이 아니다. 실제 장비에서는 홀드 중 접촉이 지속되면 문지름과 잔여 절삭이 발생할 수 있어 체적 정지·공회전 가정의 성립도 검증해야 한다.

### 5.4 허용오차 사전 선택 및 불확도: 불합격을 쉽게 만들지도, 숨기지도 않는다

용도별 오차를 구분한다.

$$e_T=\hat T-T_{\mathrm{obs}}\ [\mathrm s],\quad
e_V=\hat V-V_{\mathrm{obs}}\ [\mathrm{mm^3}],\quad
e_E=\hat E-E_{\mathrm{obs}}\ [\mathrm J],$$

$$e_{\bar M}=\hat{\bar M}-\bar M_{\mathrm{obs}}\ [\mathrm{N\,m}],\quad
\mathrm{RMSE}_M=\sqrt{\frac{\sum_i \Delta t_i(\hat M_i-M_i)^2}{\sum_i\Delta t_i}}\ [\mathrm{N\,m}].$$

$\Delta t_i$는 실제 비교구간 시간 가중치(s); $i$는 동일 시간/위상 격자의 유효 측정점. 상대오차가 필요하면 검증 결과 열기 전에 고정한 양의 공정 참조 토크 $M_\mathrm{ref}$로 $100\mathrm{RMSE}_M/M_\mathrm{ref}$를 계산한다. 논문 식의 관측 최댓값 분모로도 비교 결과를 보조 보고할 수 있으나 프로젝트의 사전 합격 판정 기준은 별도로 정한다. 같은 패스 내 수천 샘플을 수천 독립 작업물로 취급하지 않는다.

예를 들어 공정 계획자가 합성 H에 대해 점유시간 허용오차를 기준 시간 437 s의 5%로 미리 선택한다면 $\tau_T=21.85$ s. 이는 설명을 위한 가정이지 문헌·표준값이 아니다. 토크 허용오차 $\tau_M$는 설비 토크 한계와 예정 부하의 여유 및 계측 범위, 에너지 $\tau_E$는 비용 판단을 바꾸는 오차의 최대 허용량으로 정한다. 절삭 순간 피크가 안전 관련이면 공장 담당자가 검증한 안전 한계와 실측·동적 해석을 사용하고 평균 토크 통과만으로 승인하지 않는다.

불확도 구조(제안, 선형 독립 성분 예):

$$u_c^2=u_\mathrm{obs}^2+J_x\Sigma_xJ_x^\mathsf T+
J_K\Sigma_KJ_K^\mathsf T+u_\mathrm{num}^2+u_\mathrm{sync}^2.$$

여기서 $u_c$는 이 절에서 합성 표준불확도(비절삭에너지와 동명이므로 구현에서 $u_\mathrm{val}$ 사용), $u_\mathrm{obs}$는 교정·반복성·필터·기저 처리, $J_x,J_K$는 입력 및 계수 민감도, $\Sigma_x,\Sigma_K$ 공분산, $u_\mathrm{num}$ 수치오차, $u_\mathrm{sync}$ 정렬 오차의 기여. 각 합산항은 비교 관측량 단위의 제곱이다. 상관 성분은 교차 공분산을 포함한다. 공개 그림 비교라면 디지타이징 불확도도 별도 추가한다. JCGM 100:2008, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 모델 구조의 미지 오류를 근거 없이 불확도 항으로 키워 합격시키면 안 된다.

확장불확도 $U=k u_\mathrm{val}$에 대해 사전 결정 규칙(프로젝트 제안):

- $|e|+U\le\tau$: 보수적 합격.
- $|e|-U>\tau$: 불합격.
- 그 사이 또는 $U,\tau$를 결정할 근거가 없을 때: 판정 보류.
- 모든 주 관측량을 통과해야 그 용도로 승인; 피크·품질은 독립 승인. 교정불확도가 없으면 계측 불확도 0을 입력하지 않는다.

이는 호빙에 관한 법정 합격규칙이 아니며, 측정 불확도 적용에 관한 참고는 JCGM 106:2012, https://www.bipm.org/en/doi/10.59161/jcgm106-2012 이다. 각 기계·재료에 통용되는 호빙 모델의 국제 표준 오차 한계: not found. 반복실험 수 및 필요한 검정력은 기존 공정 분산·최소 중요 효과·비용을 사용하여 별도 사전 선정한다. 시험 후 유리한 속도 구간을 제외하거나 정렬을 최적화하거나 예측 계수를 수정하면 새로운 검증 세트를 지정한다.

## 6. 구현·채택의 변경: 실패를 정상 가동으로 조용히 변환하지 않는다

다음은 공통 엔진에 추가할 판정 상태에 대한 제안이다. 외부 표준 API는 아니다.

| 계층 | 필요한 판정 | 실패 시 동작 |
|---|---|---|
| L0 운동학 | geometry_valid, feed_basis_valid, axis_sync_valid, actual_stroke_known | 불명확 분모·부호·진입 경로이면 시간 추정 등급을 낮추거나 unsupported. 명령 이력과 실제 이력의 결과 분리. |
| L1 체적·평균 | stock_conserved, energy_boundary_valid, coefficient_in_domain | 목표 형상보다 더 제거 또는 재절삭 중복 금지. 독립 $u_c$가 없으면 평균 부하 숫자 대신 not found, 사용자 데모용 계수는 별도. |
| L2 정적 힘 | chip_interference_known, edge_contact_state, coefficient_provenance, grid_converged | 미검증 재료/칩 간섭/문지름 상태에서 계산치에 외삽 표시. 정적 피크를 동적 피크로 표기 금지. |
| 센서 관측 | channel_identity, calibrated_range, mounted_FRF, air_cut_baseline, synchronization | 측정 장착·교정이 확인되지 않으면 파형 비교는 참고, 불확도 모름을 0으로 설정 금지. |
| 생산 품질 | actual_cut_completed, quality_inspected, wear_state, overload_or_breakage | 완료와 양품은 독립; 파손/홀드는 진척 중단 및 상태 이벤트로 전달. |
| 검증 | calibration_id, holdout_id, frozen_prediction_hash, tolerance_contract, result | 학습/평가 데이터 혼합 검출. 승인 범위 이외는 미검증으로 유지. |

우선순위: (1) 분모/단위/경계 반례 자동 시험, (2) 제거체적 수지 및 L0 시간 검증, (3) 센서 및 계수 독립 보정, (4) 고정된 기준으로 평균 부하 검증, (5) 조건 변경 및 정삭에서 held-out, (6) 동적 피크·품질의 별도 검증. 문헌이 뒷받침하는 실패 조건은 상기 원문들을 근거로 하고, 이 상태 이름과 통과 순서는 프로젝트 설계 선택이다.

제안하는 단위/회귀 반례: gashes를 starts로 잘못 입력하면 거부; 헬리컬 이송 분모 변화 검출; 호브가 회전하나 이송이 정지된 경우 제거량 정지 및 접촉 상태 구분; 동일 체적·다른 위상 분포의 피크 차이; 이전 황삭 소재와 정삭 잔량의 연결; 공장 틱 중 부분 완료; 복원 후 에너지·잔삭·위상 일치; 공회전 토크가 0이 아닌 측정 채널; 정삭에서 절대와 상대 오차 판정 분리; 평균 합격·피크 실패 시 독립 실패 플래그. 이것들은 구현 검증이며 실측 유효성 검증이 아니다.

## 7. 조사 한계 및 참고문헌 검토 범위

- Deep Research 도구를 사용하지 않고 일반 채팅 웹 검색과 GitHub 읽기를 수행했다. 기존 조사의 원문과 주요 인용을 확인하고 위에 새로 확보한 자료를 우선 사용했다.
- 원문 본문 열람: Brecher et al. (2015), Zhang et al. (2019), Azvar (2023), Kühn et al. (2023), Dong et al. (2016) 저자 공개본, Goral (2017), Troß et al. (2022). 일부 Elsevier 논문은 발행사 403 때문에 색인된 초록/발행사 노출 문구에 국한했다. PDF 이미지 요청은 캐시 미스로 실패해 원문 텍스트 및 캡션에 근거했다. Abood의 원문은 목차·운동학 등 관련 부분을 열람했으며 본 보고서는 그의 그림을 정량 분석하지 않았다.
- 정량화 가능한 실패와 저자 스스로 밝힌 한계를 중심으로 선정했으므로 전체 연구의 평균적 성공률에 대한 메타분석은 아니다. 독립 반복 실패 논문 또는 출판 편향의 정량적 추정: not found.
- 신규 실험, 파형 디지타이징, CNC 원시 로그 재생, 모델 적합 및 정확도 시험은 하지 않았다. 논문의 보정 점값·검색 범위와 실측 신뢰구간을 분리했다. 실제 장치의 범용 계수 범위·교정 불확도·완전한 공개 held-out 자료가 없으므로 M110의 시간 구조와 부하 구조를 구현 후보로 둘 수는 있지만 정량 부하 검증 완료로 기록해서는 안 된다.

## 8. 이 시각에서 우리 사례의 판정을 바꾸는 항목 → 근거 URL (최종 표)

| 변경 | 우리 사례에 적용할 결정 | 근거 URL |
|---|---|---|
| C-R01 | 패스·점유·첫 부품·양품당 시간을 다른 관측으로 관리; 두 패스가 항상 느리다는 가정 폐기 | https://www.geartechnology.com/ext/resources/issues/0817x/speed-matters.pdf ; https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf |
| C-R02 | Hoffmeister 외삽을 제한하고 최대 칩 두께의 수치 비교와 실험 부하를 분리 | https://publications.rwth-aachen.de/record/540091/files/540091.pdf ; https://doi.org/10.1016/j.procir.2021.03.032 |
| C-R03 | 실제 축 이력·분모·차동 동기 잔차를 기록; 정지·변속·복합진입 별도 | https://fileserver-az.core.ac.uk/download/pdf/40108585.pdf ; https://doi.org/10.1016/j.procir.2019.02.013 |
| C-R04 | 단일 비절삭에너지의 속도 독립 가설을 held-out으로 반증; 전체 전력에서 직접 토크 역산 금지 | https://doi.org/10.1080/00207547608956376 ; https://doi.org/10.21203/rs.3.rs-663069/v1 |
| C-R05 | 칩 간섭·문지름·날끝 접촉을 별도 상태로 두고 그룹 계수 표의 정의부터 확인 | https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm ; https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content |
| C-R06 | 1300/400 및 21.5/59.5의 계수는 AISI 4320 조건의 역보정 점값으로만 등록; 독립 신뢰구간 not found | https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content |
| C-R07 | 더 복잡한 모형이 항상 유리하다고 하지 말고 성분별 절대/상대오차 비교 | https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content |
| C-R08 | 공구 미세기하의 효과 없음은 조건부 음성 결과; 마모 및 공구 파손 별도 | https://link.springer.com/article/10.1007/s00170-023-11158-x ; https://doi.org/10.1016/j.wear.2018.12.037 ; https://doi.org/10.1007/s00170-016-8400-3 |
| C-R09 | 유사시험/FE는 전체 패스의 독립 실험 대체가 아님; 시뮬레이션 참조의 해상도 한계 표시 | https://doi.org/10.1016/j.procir.2012.04.039 ; https://link.springer.com/article/10.1007/s10010-021-00531-5 |
| C-R10 | 센서 무부하 오프셋·FRF·대역폭·교정과 물리 부하 모델을 분리; 힘 N과 토크 N·m 구분 | https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content ; https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf |
| C-R11 | 공장 틱과 미세 위상 분리, 공간·시간 수렴 각각 확인; 평균 피크 독립 | https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/926e455b-1dfc-4490-aab4-d0386b571f98/content ; https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf |
| C-R12 | 원문 공개 파형과 장기 토크·시간 요약을 구분; 새 패스 봉인·허용오차 및 불확도 사전 고정, 미확보 항목은 not found | https://doi.org/10.1007/s00170-016-8400-3 ; https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm ; https://www.geartechnology.com/ext/resources/issues/0817x/speed-matters.pdf ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
