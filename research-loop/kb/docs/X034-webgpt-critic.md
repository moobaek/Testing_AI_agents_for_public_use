---
id: X034-webgpt-critic
question_id: X034
domain: factory-sim
source: webgpt-critic
title: 재진입 팹의 공정 대기시간 제한
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #11 — 단순 생산량 최적화가 공정 사이 허용 대기시간 위반으로 수율을 떨어뜨리는 상황을 모델링해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X034 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X034 반증 연구 — 공정 간 최대 대기시간을 관리하면 정말 양품 생산성이 개선되는가?

조사일: 2026-11-28. 관점: 반대 증거, 실패·무효 결과, 경계 조건, 재현성, 숨은 가정. Deep Research 미사용.

## 0. 판정 요약 및 조사 범위

**결론: Q-time 위반을 정확히 재현하는 기능은 필요하지만, Q-time을 우선하는 방출·디스패칭 정책을 기본값으로 채택할 근거는 아직 부족하다. 특히 위반을 줄이는 방법이 재작업이나 폐기를 실제로 줄였는지, 그 대가로 다른 로트를 지연시키거나 병목을 유휴화하지 않았는지 검증해야 한다. FIFO가 더 유리해지는 조건도 의도적으로 만들어야 한다.**

기존 총론을 GitHub 플러그인으로 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X034/webgpt.md (조회 blob add4d8ad5572ec39f5e6f8ef738cf66afa95975f). 총론의 상태기계·공개 파일 집계·문헌 요약을 재작성하지 않는다. 아래는 기존 총론의 권고를 **반증할 수 있는 별도의 근거와 시험**이다. 핵심 추가 근거는 Infineon Dresden의 2023년 실무 연구, STMicroelectronics Crolles 공동연구의 2022년 위험 순위 검증, 2025년 공개 팹과 산업 팹 사이의 학습 일반화 비교, 2017년 Infineon의 디스패칭 한계, 2022년 긴급 로트 경제성 분석이다. 필요한 경우만 총론의 출처를 다시 사용한다.

| 주장 | 이번 판정 |
|---|---|
| 최대 대기시간은 품질 제약이다 | 확립된 문제 정의. 단, 시간 경과 자체와 실제 품질 불량은 서로 다른 변수다. |
| 로트 투입을 더 보수적으로 하면 더 좋다 | 반례 있음. Infineon 실무에서 너무 작은 WIP 허용량 때문에 하류가 유휴화되었다. |
| CQT 우선순위는 FIFO보다 항상 낫다 | 반례 있음. SMT2020 저다품종 조건에서는 성능 악화가 보고되었고 일반적으로 절대 보장은 없다. |
| 높은 예측 정밀도 또는 높은 설비 위험 순위이면 좋은 레버다 | 성립하지 않음. STMicroelectronics 기반 연구에서 정밀도와 탐지율 교환관계가 컸다. |
| 공개 벤치마크에서 우수하면 실제 팹에서도 개선된다 | 일반화가 약해지는 실증 근거가 있다. 직접적인 CQT 정책의 독립 재현 실패 논문은 not found. |
| Q-time 위반 감소를 비용 절감으로 평가할 수 있다 | 조건부. 처분, 재작업 자원 소모, 양품 출고, 미방출·미완료, 다른 로트의 지연을 포함해야 한다. |

근거: Dybowski et al. (2023), https://informs-sim.org/wsc23papers/180.pdf ; Kopp et al. (2020), https://informs-sim.org/wsc20papers/194.pdf ; Anthouard et al. (2022), https://informs-sim.org/wsc22papers/341.pdf ; Stöckermann et al. (2025), https://link.springer.com/article/10.1007/s00170-025-16117-2 ; Neuner et al. (2022), https://informs-sim.org/wsc22papers/342.pdf .

근거 수준 구분: [직접] 원저자 공개 논문의 실험 또는 산업 관측 보고; [간접] 인접한 스케줄링/물리 분야에서의 반례; [모델] 공개 데이터나 코드의 정의; [도출] 명시된 가정 아래의 수학적 반례(외부 실측 아님); [제안] TAKT의 미실행 시험. 'not found'는 이 조사에서 찾지 못했다는 뜻이지 해당 증거가 존재하지 않는다는 증명이 아니다. 부정적 결과와 통계적 비유의 결과도 서로 구별한다.

사용자가 제공한 AMS의 성적은 내부 입력(외부 URL not found)으로 취급한다. 59/65 탐지, 14/71 설비 일치, 8/71 원인 일치, 7/71 레버 연결, 0/81 해결; 실제 고장 설비에 직접 유지보수할 때 5/5 해소, 그러나 top1 설비 일치 16/92; what-if 79초/120초 예산. 분모가 서로 다르므로 단계별 비율을 그대로 곱하지 않는다. 전공정·후공정을 합한 12단계 화면의 각 구역이 산업 팹의 모든 재진입 방문을 이미 구현했다고 가정하지 않는다.

## 1. 반대 증거 A — 위반을 줄이기 위한 gate가 병목의 생산능력을 감소시킨다

### 1.1 Infineon Dresden: 실제 팹에서 지나치게 낮은 WIP 제한이 문제였다

Nina Dybowski, Maria Sander, Ralf Sprenger (2023), Optimization of Timelinks in Semiconductor Manufacturing, Proceedings of the Winter Simulation Conference, pp.2160–2171. 소속 Infineon Dresden. 원문 https://informs-sim.org/wsc23papers/180.pdf .

[직접] 연구의 대상은 트랜지스터 위에 금속층을 형성하는 구리 공정 영역이다. 논문 §5, Fig.4는 etch, wet, sputter, wet의 공유 자원과 16 h timelink를 제시한다. 이는 특정 산업 사례의 제약이지 모든 sputter→wet 레시피의 사양이 아니다. 중첩 링크는 논문 범위 밖이다. 처음에는 위험 최소화를 이유로 WIP 허용량을 작게 설정했으나 하류 wet 장비의 기아(starvation)가 관찰되었다. MES 집계와 DSS를 이용해 원인을 추적했고, 저자들은 해당 영역 병목의 용량손실을 약 10%에서 거의 0으로 줄였다고 보고한다(§7). 독립 실험 통제군, 로트별 원시 이력, 폐기 원가 및 신뢰구간: not found. 이를 10% 전체 팹 처리량 증가로 읽으면 안 된다. 출처 동일 URL.

논문 §4의 허용 WIP 계산식(기호 재표기):

$$
W_{\rm allow}=Q s \sum_{m\in M} u_m r_m .
$$

Q: 제한시간[h], s: 무차원 안전계수(0~1), u_m: 현재 장비 up 여부(0/1), r_m: 장비의 처리율[lot/h 또는 wafer/h, WIP 단위와 일치]. W_allow는 허용 물량이다. 이것은 현재 설비 상태 기준의 휴리스틱이며 미래까지의 처리능력 보증이 아니다.

원문의 실험 중 SPU uptime 83%, SPU 평균 offline 시간 11 h, WET 평균 offline 시간 12 h를 고정한 비교(Table 1, 100일, 조건별 10회 반복):

| 안전계수 s | WET uptime utilization U | WET standby SB | ET violations (원문 표) | 평균 queue time |
|---:|---:|---:|---:|---:|
| 0.18 | 99.21% | 0.68% | 0 | 1.61 |
| 0.26 | 99.58% | 0.37% | 0 | 2.61 |
| 0.42 | 99.82% | 0.16% | 0 | 4.19 |

출처 https://informs-sim.org/wsc23papers/180.pdf , §6, Table 1. 평균 queue time 열은 문맥상 시간[h]로 읽되 표 머리글 자체의 단위 명기는 not found. 저자 설정의 WIP량은 약 3, 4.2, 6.7 h 연속 처리분이다. 원문 표는 동일 조건에서 위반이 관찰되지 않으면서 안전계수를 높이면 U가 개선됨을 보여준다. 반면 평균 대기는 늘어난다. 따라서 **평균 대기 단축, 위반 감소, 이용률 개선은 동일 목표가 아니다.** 실험의 고정 투입, 두 자원군 단순화, 고장시간 중심의 확률성은 산업 전체 재현을 제한한다.

[제안] TAKT에서 release threshold를 단조 감소시키는 탐색은 금지한다. 하류 기아율과 상류 적체를 함께 관측한다. 입구 WIP 한도 때문에 병목이 비었다면 원인이 그 병목의 고장인지 입구에서 막힌 자격 로트 부족인지 구별한다. Q 자체를 완화하는 것은 이 사례의 WIP 한도 조절과 다르며 실험 정책에 넣지 않는다.

### 1.2 같은 대기율에서도 과도한 안전 여유가 손해가 되는 조건

[도출] 병목 B가 포화일 때 정상 양품 처리능력을 c [lot/h], gate에 의해 생긴 가용시간 대비 추가 기아 비율을 g, 다른 손실이 없다고 가정하면

$$
TH_{\rm gross}(g)\le c(1-g).
$$

위반 후 최종 scrap 확률을 조건별 v, 모든 위반이 즉시 scrap되고 재작업·다른 불량이 없다는 단순화에서, 양품율은

$$
TH_{\rm good}=c(1-g)(1-v).
$$

FIFO A(g_A,v_A), Q-aware B(g_B,v_B)가 같은 c를 가진다면 B가 이기려면

$$
(1-g_B)(1-v_B)>(1-g_A)(1-v_A).
$$

g_A=0이고 v_B<v_A일 때에도 $g_B>(v_A-v_B)/(1-v_B)$이면 B가 패한다. 이는 통계 추정이 아니라 식에서 유도한 경계이다. 예: 합성 입력 c=100 lot/h, v_A=0.02, v_B=0, g_B=0.03이면 A=98, B=97 lot/h. 실제 산업 수치가 아니다. 배치·재작업으로 달라지는 능력까지 포함하면 다음 절의 장부가 필요하다. 실무 동기: https://informs-sim.org/wsc23papers/180.pdf ; https://informs-sim.org/wsc20papers/194.pdf .

## 2. 반대 증거 B — 로트 순위, 재진입 경로, 시간 제약의 계산 오류가 만든 가짜 최적화

### 2.1 하나의 설비군에 빈자리가 있어도 실제 로트는 들어갈 수 없다

Andreas Klemmt, Jens Kutschke, Christian Schubert (2017), From Dispatching to Scheduling: Challenges in Integrating a Generic Optimization Platform into Semiconductor Shop Floor Execution, WSC, pp.3691–3702. https://www.informs-sim.org/wsc17papers/includes/files/309.pdf .

[직접/산업 적용 연구] §2.1–2.3의 반례는 부분적으로 자격이 겹치는 설비를 점유할 때 단순 순위가 전체 makespan을 나쁘게 하고, 긴급 로트를 먼저 배치하면 배치 충전율과 일반 처리량이 나빠질 수 있음을 보여준다. 시간 제약 로트를 일률적으로 높은 우선순위로 승격하는 것도 다른 긴급 로트와 처리량에 불리하다. 문헌의 도식은 특정 상황의 반례이지 모든 FIFO에서 발생하는 실측 손실률은 아니다.

[도출] 자격 집합 $M_i$가 다를 때 $\sum_m capacity_m$만 검사하는 것은 필요조건에 가깝다. 동일 시간창에서 자격 집합이 U에 포함된 작업들의 비중첩 자원 소요 $b_i$ [machine-h]에 대해

$$
\sum_{i:M_i\subseteq U}b_i\le\sum_{m\in U}A_m
$$

가 모든 relevant U에 대해 성립해야 한다(A_m=해당 시간창 가용 machine-h). 이는 독립적으로 자원을 분할할 수 있다고 완화한 용량의 필요조건이다. 비선점, 배치, precedence, 서로 다른 마감, setup은 이 조건이 성립해도 불가능하게 할 수 있다.

합성 반례: M1,M2 각각 1 h 가용, lot X와 Y는 각각 0.75 h의 작업으로 M1만 사용 가능. 전체 1.5 h<2 h이지만 M1 필요량 1.5 h>1 h. 위험 로트 X/Y의 Q가 충분해 보여도 둘 다 승인하면 최소 한 로트는 마감까지 작업을 끝낼 수 없다. 설비 자격 제약 근거: 위 Klemmt et al. §2.1 및 Stöckermann et al. 2025, https://link.springer.com/article/10.1007/s00170-025-16117-2 .

### 2.2 절대시계와 타이머: hold 해제나 재작업으로 위반 이력이 사라지면 실패

[제안/도출] 시간 제약 h마다 로트 i, 경로 방문 a,b, 실제 시각 S(시작), C(종료), 물리적 최소 이동시간 d, 허용시간 Q를 구별한다. 모두 시간 단위를 같게 둔다. end-to-start 예:

$$
C_{ik}=S_{ik}+p_{ik},\quad S_{i,k+1}\ge C_{ik}+d_{ik},\quad S_{ib}-C_{ia}\le Q_{ih}.
$$

재진입 시 동일 station ID가 아니라 방문 ID 및 재작업 attempt ID로 연결한다. 기준 이벤트가 start-to-end이면 $C_{ib}-S_{ia}\le Q_{ih}$로 바뀐다. STMicroelectronics 실데이터의 두 종류 기준 이벤트 근거: Anthouard et al. (2022) §4, https://informs-sim.org/wsc22papers/341.pdf . 서로 다른 이벤트 의미를 단순 평균으로 대체하면 안 된다.

마감 $D=A+Q$, 잔여시간 $R=D-t$, 위반 $V=1[E>D]$ (A,E는 해당 링크의 기준·대상 실제 시각). D에 도달한 동일 시각의 허용 이벤트가 있으면 준수, 그 시각 처리가 끝난 후에도 E가 발생하지 않아 이후 진행이 불가능하면 만료로 전이한다. 만료를 후속 dispatch가 일어날 때까지 기다리지 않는다. 처분과 기록은 분리한다. 공정이 잘못되어 target 자체가 발생하지 않아도 만료된 링크는 실패 이력을 갖는다.

engineering hold는 관리 상태이지 물리 시간 중지 증거가 아니다. hold 승인, 보존설비 입고, 보존설비 이탈, 재작업 및 특채를 별개 사건으로 남긴다. 승인된 보존법과 허용시간 변경이 확인되지 않으면 기본 달력시계 유지. 재작업은 복구가 승인된 링크만 새 시도로 재생성하며 최초 위반은 보존한다. 제품별 hold 시계 예외 및 담당자별 승인 절차의 공개 원자료: not found. 출처: Klemmt et al. (2017) §2.3의 hard/soft 구분(https://www.informs-sim.org/wsc17papers/includes/files/309.pdf) 및 기존 총론의 MES 문서(https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf).

다음은 기존 총론에 더하는 반증 테스트다. 숫자는 모두 합성이다.

| 고의로 삽입할 결함 | 실패를 잡는 시험 |
|---|---|
| 설비군 이름으로 CQT 종료를 매칭 | Clean#1→Etch#2 제약을 중간 Etch#1에서 종료하지 못해야 한다. |
| target 설비 예약이 곧 실제 작업 시작 | 예약 후 2 h 셋업/고장이 생기면 실제 물리 시작이 늦어짐을 잡는다. |
| 안전 gate는 언제나 시계 이전 | A→C가 이미 활성인 상태에서 B→D 입구 보류가 A→C 만료를 유발하는지 시험한다. |
| 활성 링크의 최소 잔여시간만 유지 | A→D와 B→C가 중첩될 때 B→C 해제가 A→D를 없애지 않아야 한다. |
| engineer hold를 무조건 clock pause | 동일 보존환경에서 hold 이름만 변경해도 품질 시계 결과가 동일해야 한다. |
| 재작업이나 특채로 최초 위반 삭제 | 최초 위반 수/처분 이력은 그대로이고 새 시도에서만 새 마감을 계산한다. |
| lot split으로 마감 리셋 | 자식의 해당 물리 상태와 활성 마감이 상속되는지 확인하고 중복 양품 집계를 금지한다. |
| 제품 route revision 변경 | 이미 진행 중인 시도는 명시 승인 없이는 예전 규격을 유지한다. |

특히 [도출] 30초나 그 밖의 시간 간격을 사용한다면 시간 경계 오차가 생긴다. 실제 허용 window가 45 s이고 coarse tick이 30 s일 때 올림해 60 s로 검사하면 15 s의 추가 허용이 생긴다. 사용자의 TAKT 팹 tick 실제 값은 이 요청에서 주어지지 않았으므로 30 s는 합성 경계시험 예시일 뿐이다. 물리 이벤트의 정확한 timestamp가 있다면 이를 우선한다.

### 2.3 공개 PySCFabSim의 정적 감사 결과를 독립 재현으로 착각하지 말 것

[모델/기존 감사] 기존 총론은 master의 단일 cqt_waiting/cqt_deadline 슬롯 및 절대시각과 기간의 혼용 후보를 확인했다. 원본 경로 https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/instance.py ; https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/classes.py . 위반 콜백: https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/plugins/interface.py . 여기서는 같은 코드를 다시 나열하지 않고 반증 방법을 제시한다. **이번 작업에서 해당 엔진을 실제 실행하거나 다른 fork의 수정 여부를 재현하지 않았으므로 확정 버그라고 부르지 않는다.**

- 시간 이동 불변성: 같은 route를 t=0과 t=1000 h에 시작하여 상대 시각, 다운타임과 난수를 동일하게 평행 이동한다. 시간 링크 판정이 달라지면 정책보다 시계 구현이 잘못된 것이다.
- CQT 링크 순서를 뒤집는 입력 행 순열: 서로 독립인 링크의 입력 순서를 바꾸더라도 만료/처분 이력이 같아야 한다.
- 의도적으로 위반한 로트를 정상 콜백과 실제 hold/rework/scrap 모드에서 분리 실행: 단순 콜백 카운트 변화는 자원 소모·양품 감소의 증거가 아니다.
- 동일 eligibility, 동일 priority와 setup 조건에서 FIFO의 dispatch trace가 실제 queue-entry 순서와 일치하는지 검사한다. CQT-aware 우선 항이 숨어 있으면 'ordinary FIFO'로 명명하지 않는다. 출처 https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/dispatching/dispatcher.py .

기존 보고서의 공개 LVHM route 집계는 264개 CQT 입력 행, Kopp 2020 논문 기본 CQT는 274개로 보고되었다. 이 불일치의 원인을 재확인한 독립 변환 감사: not found. 서로 동일 데이터라 선언하기 전 원본 해시·단위·출입 방문을 대조한다. 출처: 기존 총론 및 https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM ; https://informs-sim.org/wsc20papers/194.pdf .

## 3. 반대 증거 C — 위반 확률의 예측은 위험의 원인 또는 해결 가치와 같지 않다

### 3.1 STMicroelectronics: 정밀도 80% 이상과 탐지 5%의 공존

Benjamin Anthouard, Valeria Borodin, Stéphane Dauzère-Pérès, Quentin Christ, Renaud Roussel (2022), Criticality Measures for Time Constraint Tunnels in Semiconductor Manufacturing, WSC, pp.3326–3337. https://informs-sim.org/wsc22papers/341.pdf .

[직접] 2021년 6월~2022년 4월 STMicroelectronics에서 추출한 45개 산업 인스턴스를 바탕으로, 72 h까지 각 100회 DES를 수행했다. §4.1~4.3과 결론에서 정적·동적 설비 위험 순위가 일치하지 않으며 일부 위험 지표가 많은 false positive를 만든다고 설명한다. CL과 NLC 두 신호가 함께 활성화된 때 향후 0~15 h에 NTCE 신호가 발생하는 예측은 80%를 넘지만, 저자들이 보고한 해당 위반 탐지는 약 5%에 그친다. 이 수치는 논문 특유의 시간별 trigger 평가로, 독립 분류 표본의 일반 정확도나 실제 고장 원인 판별률이 아니다. 설비 고장/자격 상실 조건의 완전한 검증은 향후 과제였다. 원문 https://informs-sim.org/wsc22papers/341.pdf , §§4–5, Tables 4–5.

[제안] AMS에서 다음 분모를 반드시 나눈다.

$$
Precision=TP/(TP+FP),\qquad Recall=TP/(TP+FN).
$$

TP는 사전에 정한 예측 lead window 안의 실제 위반과 대응되는 경고(중복 경고는 사건 ID로 통합), FP는 대응 위반이 없는 경고, FN은 경고받지 못한 실제 위반. 분모가 0이면 미정의. 대응 규칙은 논문의 수치를 가져오지 않고 TAKT에서 사전 고정한다. 예측 점수는 Brier loss $N^{-1}\sum_i(\hat p_i-v_i)^2$ (v_i∈{0,1})와 product/route/remaining-time별 reliability 표로 비교한다. 이 식은 평가 지표의 수학적 정의다. 시간적으로 겹치는 경고를 독립 표본이라고 취급하지 않는다.

같은 논문의 식 (§4.1)은 서로 다른 지표가 선택하는 위험 설비 집합의 일치를

$$
DSC(A,B)={2|A\cap B|\over |A|+|B|}
$$

로 비교한다. 이 값은 원인 정답률이 아니다. AMS에서 top1 일치 16/92인 상황에서는 순위가 서로 일치해도 잘못된 설비를 합의하여 고를 수 있다. 정적 workload, active Q-time 경로, 실제 가능한 레버를 따로 저장하고 정답이 있는 고장 주입으로 검증한다. 위험 순위 일치와 실제 레버 효과를 구분하는 것은 이 보고서의 제안이다. 근거: https://informs-sim.org/wsc22papers/341.pdf .

### 3.2 예측 확률이 낮아도 과도한 방출 위험은 남는다

[도출] 실제 관측 가능한 상태의 정보집합을 F_t로 두면, 이미 발동한 링크의 위험은

$$
p_h(a)=P(E_h>D_h\mid {\cal F}_t,a),\quad
p_{\rm any}(a)=P(\cup_h\{V_h=1\}\mid {\cal F}_t,a).
$$

현재 마감은 알고 있지만 미래 수리시간이나 미래 난수는 모른다. 아직 시작하지 않은 링크는 $P(E_h-A_h>Q_h\mid{\cal F}_t,a)$이다. $p_{\rm any}\le\sum_h p_h$는 항상 성립하는 상계이며 독립성은 필요 없다. 예: 두 링크가 각각 0.1 위험이고 같은 고장이 두 링크를 동시에 실패시키면 결합 위험은 0.1, 서로 배타적으로 실패하면 0.2, 독립이면 0.19. 동일한 주변 확률이 같은 터널 위험을 의미하지 않는다. 모두 합성 예다.

분포 예측은 평균 소요시간만으로 결정되지 않는다. 두 분포 T_1≡1 h와 T_2∈{0,2} h(각 1/2)는 평균이 동일하지만 마감 1.5 h에서 위반확률이 각각 0, 0.5다. 로트별 Q가 짧을수록 평균 MAE가 작아도 tail risk를 검증해야 한다. 조건부 위험을 예측한 선행 연구의 범위: Lima et al. (2020 online), IJPR, https://doi.org/10.1080/00207543.2020.1711984 ; Kim, Lee, Park (2023), 한국CDE학회 논문집 28(2),137–145, https://doi.org/10.7315/CDE.2023.137 . 후자의 두 근사법 비교는 예측 시간/정확도 연구이며 비용까지 포함한 TAKT 정책 검증이 아니다.

[도출] 독립이며 동일 위험을 가지는 베르누이 시나리오 N개에서 위반 0회를 관찰했다면, 정확한 단측 95% 상한은

$$
p_U=1-0.05^{1/N}.
$$

N=1이면 0.95, N=100이면 약 0.0295. 1% 미만이라는 상한을 0회 관찰로 얻으려면 N≥299가 필요하다. 이는 $(1-p)^N=0.05$의 대수적 도출이며 상관된 로트·시점에는 적용할 수 없다. 독립 run 단위 신뢰구간과 산업용 허용확률은 별도로 정해야 한다. AMS의 79초 평가로 한 후보를 단 한 번 실행하는 것을 작은 위반 확률의 증거로 삼지 않는다. 대신 합성 불가능성 검사와 cheap risk screen을 적용하고 offline 검증을 분리한다. 실제 계산 속도 및 예측 보정 성능: not found.

### 3.3 maintenance는 고장을 고쳐도 Q-time을 악화시킬 수 있다

Adar A. Kalir, Israel Tirkel (2016), Scheduling Preventive Maintenance Within a Queue Time for Maximum Throughput in Semiconductor Manufacturing, WSC, pp.2750–2761. https://www.informs-sim.org/wsc16papers/242.pdf .

[직접] 이 연구는 PM 시간창·technician 수·WIP·QT를 함께 최적화한다. MILP 목적은 각 단계 산출 합(식 1)이며 장기 최종 양품만을 측정하는 목적과 다르다. PM 기간은 고정, 계획 지평에 해당하는 PM을 다룬다. 이 논문을 갑작스런 fault repair의 경제성 증명으로 사용하면 안 된다. 원문 §3, https://www.informs-sim.org/wsc16papers/242.pdf .

[도출] 특정 설비가 유일하게 자격을 갖고 남은 시간이 R, 지금 수리시 남은 다운시간 d, 최소 후속시간 b라면 $d+b>R$이면 다른 허가된 경로 없이는 해당 링크를 살릴 수 없다. 수리 완료가 곧 로트 구제라는 판단은 틀리다. AMS에서 action은 고장 cleared, 위반 prevented, 품질 disposition, 경제적 resolved의 네 판정을 독립적으로 갖는다. 자기 종료 사건은 동일 초기 상태의 no-action 대비 개선이 확인되지 않으면 조치 효과로 기록하지 않는다.

## 4. 반대 증거 D — rework·scrap의 실제 용량 효과를 빠뜨리면 결론이 역전된다

### 4.1 후속 검사에서야 불량을 아는 처분은 즉시 폐기와 다르다

Ying-Mei Tu, Hsin-Nan Chen (2009), Capacity planning with sequential two-level time constraints in the back-end process of wafer fabrication, International Journal of Production Research 47(24), 6967–6979. https://doi.org/10.1080/00207540802415568 . 출판사 초록 https://www.tandfonline.com/doi/abs/10.1080/00207540802415568 .

[직접/초록 수준] 저자들은 당시의 제어 정책에서 시간이 초과된 웨이퍼를 추적하되 후속 공정을 진행하고 acceptance test에서야 불합격을 식별하는 문제를 다룬다. 이 경우 불량 로트가 가치 없는 후속 장비시간을 소비한다. 낮은 시간 한계와 높은 한계를 구분하고 높은 한계 초과 시 즉시 폐기하는 모델을 제안하였다. 이는 특정 정책 사례이며 일반적인 반도체 품질 표준은 아니다. 원문 표/시간 기준/산업 로그와 모델 계수는 not found(본문 접근 범위 제한). 동일 저자의 다양한 제어정책 연구: Tu & Chen (2010), Journal of the Operational Research Society 61(8),1258–1264, https://doi.org/10.1057/jors.2009.36 (서지 확인, 본문 재개방 실패).

이 사례는 두 방향의 반례를 만든다. 위반한 로트를 자동 scrap시키면 회복 가능한 제품의 양품 수를 과소평가할 수 있다. 반대로 위반한 로트를 계속 정상적으로 가공시키면 품질 불합격과 낭비한 자원시간을 과소평가할 수 있다. 따라서 처분 규칙의 종류는 제품별 공정 프로파일에서 승인해야 하고, 기준 정보가 없으면 비교 연구의 명시적 시나리오로 둘 뿐 현장 정답이라고 지정하지 않는다.

### 4.2 재작업 피드백을 누락하면 capacity feasibility부터 틀린다

[도출] 한 종류의 로트가 제약을 한 번 시도할 때 정상 종료 확률 g, 재작업 후 동일한 시도 상태로 돌아올 확률 r, 폐기 확률 s이고 g+r+s=1이라고 가정한다. 각 시도가 독립·동일 분포이고 재작업이 무제한, $r<1$인 단순 모델의 기대 방문수와 최종 양품 확률은

$$
E[N_{\rm attempt}]=1/(1-r),\qquad
P_{\rm good}=g/(1-r),\quad P_{\rm scrap}=s/(1-r).
$$

최대 K회까지만 시도하며 마지막 실패 시 폐기한다면

$$
E[N_K]=\sum_{k=0}^{K-1}r^k,\quad P_{\rm good,K}=g\sum_{k=0}^{K-1}r^k,\quad P_{\rm scrap,K}=1-P_{\rm good,K}.
$$

여기서 attempt는 최초 시도까지 포함. 매 attempt마다 동일 장비 b [machine-h/lot]을 소비한다고 단순화하면 신규 로트 도착률 λ [lot/h], 장비 m대, 유효 가용률 u에서 필요한 안정성 조건

$$
\lambda b/(1-r)<mu
$$

를 얻는다. 양쪽은 machine-h/h 단위이다. 예컨대 재작업이 없는 상태에서 $\lambda b/(mu)=0.9$이고 r=0.15이면 총 이용률 0.9/0.85>1이다. 숫자는 합성 예이다. 위반율이 작다는 이유로 r을 무시하면 안정/불안정 경계 자체가 바뀔 수 있다.

실제 rework는 첫 시도와 같지 않고 일부 경로만 반복할 수 있으므로 위 기하분포를 고정 적용하지 않는다. 제품별 정상/재작업 방문 클래스의 외부 유입 벡터 e와 방문 전이확률 행렬 P를 두고, 유한 기대방문이 가능할 때 row-vector 형태의 traffic equation

$$
x=e+xP,\quad x=e(I-P)^{-1}
$$

를 사용할 수 있다(스펙트럼 반경 $\rho(P)<1$ 필요). x는 클래스별 visit/h. 설비군 j의 기대 자원 부하는 $\sum_k x_k b_{kj}$ [machine-h/h]. 이는 단순 정상상태 방문 균형식의 도출이며 정책으로 P가 시간에 따라 바뀌거나 유한 지평이면 실제 DES로 검증해야 한다. 기하 반복 또는 행렬 P는 실제 계수가 아니다. 문헌 동기: Robinson & Giglio (1999), WSC, 두 단계와 제한된 재작업의 용량 근사, https://informs-sim.org/wsc99papers/127.PDF ; Tu & Chen (2009), https://doi.org/10.1080/00207540802415568 ; Lima et al. (2019), Computers in Industry, https://doi.org/10.1016/j.compind.2019.04.014 . 실제 제품별 r,g,s,K 및 복구 성공률은 not found.

### 4.3 우선순위가 전체 손익에 미치는 외부효과: 긴급 로트 연구에서의 무효 결과

Philipp Neuner, Stefan Haeussler, Julian Fodor, Gregor Blossey (2022), Putting a Price Tag on Hot Lots and Expediting in Semiconductor Manufacturing, WSC, 3338–3348, https://informs-sim.org/wsc22papers/342.pdf ; https://doi.org/10.1109/WSC57314.2022.10015256 .

[간접] 해당 연구는 축소 팹에서 FIFO와 hot-lot 우선 처리를 비용으로 비교했다. 높은 수요·40% hot lot 조건은 timing cost 개선이 통계적으로 유의하지 않았으며, 연구진은 그 조건에서 expediting을 권하지 않았다(§4, Table 5, §5). 낮은 수요 및 20% hot-lot 사례 등과 달랐다. 즉 긴급 로트가 많은 경우 우선순위 정책의 경제적 이득이 소멸할 수 있다. Hot lot과 Q-time lot은 같은 개념이 아니므로 40%를 CQT 정책의 임계치로 가져오면 안 된다. 실험 결과 공개 파일 https://data.mendeley.com/datasets/zvm9b7mgvv/1 (저자, 2022, CC BY 4.0, 결과 xlsx이며 원시 양산 trace가 아니다). 이번에 xlsx 전체를 내려받아 재분석하지는 않았다.

[도출] 고정한 수요 코호트와 동일 기간에서, 회계 정의가 동일한 경우 정책 a의 순기여를

$$
\Pi(a)=\sum_i m_i G_i(a)-C_{\rm routine}(a)-C_{\rm rework}(a)-C_{\rm scrap}(a)-C_{\rm hold}(a)-C_{\rm late}(a)-C_{\rm terminal}(a)
$$

로 정의한다. G_i는 양품 출고 수[wafer 또는 제품 단위], m_i는 해당 단위 순기여 단가[원/wafer 등], C는 일관된 원가 단위. routine은 기본 생산 및 정책 운영비, rework는 추가 가공·검사·운반·소모재, scrap은 회수액을 뺀 이미 투입된 손실, hold는 검사·취급과 재고 부담, late는 납기 손실, terminal은 공통 종료시점의 미처리 부담이다. 정상 비용과 scrap 원가를 이중 계상하지 않도록 원장 정의를 고정한다. 실제 생산을 모의하여 G_i 감소를 이미 수익에 반영했다면 동일 병목 용량의 그림자가격을 다시 실제 손실로 더하지 않는다. 그 값은 사전 screening용 근사로만 사용한다.

B가 위반을 A보다 줄여도 $\Pi(B)-\Pi(A)\le0$이면 경제 개선이 아니다. 실제 비용 장부의 단가가 모두 없는 경우 임의 추정치로 개선을 채택하지 않고 아래 손익분기면을 보고한다.

$$
v^*={K\over \Delta V},\qquad \Delta V=V_A-V_B>0.
$$

K는 B의 위반 저감으로 인해 추가되는 순 비용(예: 기아에 따른 양품 기여 손실, gate 대기, 제어비에서 기타 절감을 뺀 값), v는 위반 1건당 회피 가능한 평균 비용. $\Delta V v>K$인 경우에만 B 우위. v는 동일 심각도/처분 혼합이라는 가정 아래의 단순 계수이고 심각도가 다르면 $\sum_h \Delta V_h v_h$를 써야 한다. 출처 동기: 위 Neuner et al.과 Infineon Dybowski et al. (https://informs-sim.org/wsc23papers/180.pdf). TAKT 실측 K와 v는 not found.

## 5. 반대 증거 E — 시간 제한 수치가 있어도 양산 사양은 아니다

총론의 PySCFabSim 1–24 h와 논문의 모델 설정은 이미 조사되었다. 여기서는 새로운 산업 사례 및 물리 반례만 추가한다.

| 새 증거 | 숫자 및 범위 | 오용 금지 |
|---|---|---|
| Anthouard et al. 2022, WSC, §4, https://informs-sim.org/wsc22papers/341.pdf | 45 산업 인스턴스에서 약 30% step이 TC 아래. 최대시간 1–840 h, 70%는 24 h 미만, 40%는 8–16 h. 터널 최대 48 step/25 TC, 평균 4 step/3 TC. | 현장 데이터의 집계다. 공개된 제품·레시피별 승인 spec은 아니다. 840 h를 모든 공정에 허용하지 않는다. |
| Dybowski et al. 2023, WSC, Fig.4, https://informs-sim.org/wsc23papers/180.pdf | copper 영역 그림의 sputter→wet 16 h | 특정 사례 표기, 다른 공정에 전이 금지. WIP 안전계수와 Q 자체를 구분. |
| Morita, Ohmi, Hasegawa, Kawakami, Ohwada (1990), Growth of native oxide on a silicon surface, Journal of Applied Physics 68,1272–1281, https://doi.org/10.1063/1.347181 ; https://oamonitor.ireland.openaire.eu/national/search/publication?pid=10.1063%2F1.347181 | 초록: 산소와 물/수분의 공존이 중요; 초순수에서 도핑 조건별 성장 법칙과 포화 차이(n+-Si 10 Å) | 공정 물리 실험이지 lot release 한계 시간 사양이 아니다. 본문 DOI 재개방 실패. |
| Tu & Chen 2009, IJPR, https://doi.org/10.1080/00207540802415568 | 2단계 시간 경계의 제어 정책 | 하한·상한 수치와 제품별 양품 판정은 not found. |

[간접] Morita의 표면 산화 연구는 시간만으로 모든 환경에서 동일한 품질을 예측할 수 없다는 반례이다. 운영상 규정 Q와 실제 열화 상태 x를 구별할 필요가 있다. [제안] 규정 clock은 A→E 달력시간으로 두고, 독립적으로 교정된 경우에만 $dx/dt=f(x,T,RH,\text{ambient},\text{material})$와 품질 검사 $Y=q(x,\text{recipe})$를 둔다. 예컨대 건조 보존환경에서 열화 속도가 다르더라도 그것을 근거로 MES 승인 없이 시간 제약을 완화하지 않는다. 후공정(dicing, die attach, wire bonding, molding 등) TAKT 제품별 실제 max time, 허용 재작업, 환경별 열화 계수: not found. 사용자 12단계 화면에 임의의 동일 Q를 강제하지 않는다.

## 6. 반대 증거 F — SMT2020, PySCFabSim, SMAT2022를 실제 생산 데이터처럼 읽으면 안 된다

### 6.1 벤치마크에서의 성능 역전: 기존 연구의 부정적 결과만 재확인

Denny Kopp, Michael Hassoun, Adar Kalir, Lars Mönch (2020), Integrating Critical Queue Time Constraints into SMT2020 Simulation Models, WSC, 1813–1824, https://informs-sim.org/wsc20papers/194.pdf ; https://doi.org/10.1109/WSC48552.2020.9383889 .

[직접] §4.4의 예비실험에서 HVLM(두 제품)의 QTCR/QTS 성능 일부 악화를 저자들이 인정한다. 저자들은 LVHM에 쓰인 CR 대신 HVLM의 FIFO 사용을 주원인으로 설명했다. 그 원인 설명은 추가 요인 통제 시험이 없으면 인과 분해가 아니다. 구체적인 HVLM 예비실험 수치는 not found. 같은 논문의 복잡 CQT 조건에서 QTS의 litho 위반율은 기본 조건 1.1%에서 17.2%로 증가한다. BASE의 medium stopping 사례는 ACT 47.0일, %ONTIME 0.5%인데 전체 CQT 위반율은 14.9%이다(Table 6; PRL ACT/ONTIME, %VL은 완료 구간 집계). 기존 총론에서 제시한 small stopping 사례와 달리 이 보고서에서는 중간 stop에서도 나타나는 실패에 주목한다. 출처 위 원문 §4.4 및 Table 6. 원문은 nested CQT를 제외하므로 실제 중첩 제약에 대한 직접 검증이 아니다.

즉 동일 논문 안에서도 어떤 디스패칭 기반인지와 제약 복잡도에 따라 효과가 다르다. 일반 FIFO 대 queue-time-aware release의 완전한 교차 실험이나 처분 비용까지 포함한 독립 재현: not found. 기존 보고서의 Yedidsion et al. (2022)에서 위반 로트를 계속 처리하는 가정 및 Never release의 0 추가 위반도 동일 계열의 위험이다(https://www.informs-sim.org/wsc22papers/333.pdf). 새 보고서는 결과 표를 반복하지 않는다.

### 6.2 2025년 공개 모델과 산업 데이터 비교의 일반화 실패

Patrick Stöckermann, Henning Südfeld, Alessandro Immordino, Thomas Altenmüller, Marc Wegmann, Martin Gebser, Konstantin Schekotihin, Georg Seidel, Chew Wye Chan, Fei Fei Zhang (2025), Scalability of reinforcement learning methods for dispatching in semiconductor frontend fabs: a comparison of open-source models with real industry datasets, International Journal of Advanced Manufacturing Technology 139,4395–4415. https://link.springer.com/article/10.1007/s00170-025-16117-2 ; https://arxiv.org/abs/2505.11135 .

[직접, 일반 dispatch 연구] 산업 모델은 1000대 이상 설비와 SMT2020 대비 10배가 넘는 제품 종류, 복잡한 설비 자격과 배치 호환을 포함한다. 공개 모델과 산업 모델의 개선 성과가 달랐다. PPO는 이 연구 설정에서 MiniFab만 개선되었고, evolution strategies의 공개 모델 결과는 tardiness 두 자릿수 %, throughput 한 자릿수 % 개선이었지만 산업 데이터에서는 최대 각각 4%, 1%였다. 또한 학습하지 않은 load mix에서 성과가 줄었으며, 적어도 한 시나리오에서 각 지표가 reference보다 조금 나쁜 경우가 있었다(§4.5, Fig.11–12 및 §5). SMT2020의 서로 다른 모델은 도구 수와 lot 종류도 달라 동일 시스템에서의 믹스 변화 실험이 아니라는 지적이 있다. 이 연구는 CQT 자체의 비교 실험이 아니므로 수치가 우리의 CQT 위반 감소율을 추정하지는 않는다. 원문 위 URL.

[제안] 이에 따라 holdout을 두 층으로 나눈다: (I) 동일 tool topology에서 외부 주문의 제품 비율·강도만 바꾼 holdout; (II) LVHM↔HVLM처럼 제품·설비군·자격이 바뀌는 transfer test. 두 층을 섞어 제품 믹스 효과라고 부르지 않는다. 연구자가 test mix에서 threshold, policy weights, normalization, risk calibrator를 다시 튜닝하면 별도 재학습 실험으로 분류한다.

### 6.3 사용 가능한 입력과 사용할 수 없는 검증 자료

| 자원 | 검증한 공개 경계 | 부족한 증거 |
|---|---|---|
| Kopp, Hassoun, Kalir, Mönch (2020), IEEE TSM 33(4),522–531; https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation | 공개 simulation testbed, HVLM/LVHM 및 engineering lot 추가 모형. | engineering lot은 quality hold와 다르다. 실제 처분 사건 원시 trace는 not found. |
| Kovács et al. (2022), ASMC, https://doi.org/10.1109/ASMC54647.2022.9792520 ; https://github.com/prosysscience/PySCFabSim-release | 공개 구현 및 데이터셋, FIFO/CR 재현 스크립트. | 실제 fab 위반별 hold/rework/scrap 원가와 완전한 replay는 not found. |
| Lee et al. SMAT2022, https://github.com/kwoo-lee/SMAT2022/blob/main/README.md | AMHS까지 기술하는 모델 입력. | 실제 차량 위치 및 로트 품질 이력과 동일하다는 근거 not found. |
| Infineon Dybowski 2023, https://informs-sim.org/wsc23papers/180.pdf | MES 기반 집계·dashboard 및 공정의 사례 분석. | 로트별 시작/종료/처분/원가 원시 다운로드 not found. |
| STMicroelectronics Anthouard 2022, https://informs-sim.org/wsc22papers/341.pdf | 산업 인스턴스 수, 기간, 제약 분포와 DES 결과 공개. | 실제 익명화 45 인스턴스 원본 및 disposition trace not found. |
| Neuner et al. (2022) https://data.mendeley.com/datasets/zvm9b7mgvv/1 | 실험 시나리오 결과 공개. | 산업 MES 원시 이력이 아님. |
| Stöckermann et al. (2025) https://link.springer.com/article/10.1007/s00170-025-16117-2 | 산업 모델과 공개 모형의 비교 원문. | 양산 Q-time 처분을 독립 재현할 수 있는 공개 trace는 not found. |

사용자 seed URL 세 개를 웹에서 다시 열어 존재와 자료 성격을 확인했다. 원본 Excel/ZIP 전체 변환 및 외부 실행은 수행하지 않았다. 독립적인 공개 trace에서 FIFO와 Q-aware release의 위반·재작업·scrap·총양품을 모두 다시 실행한 논문, 공식적으로 철회된 CQT 정책 논문, 확인된 전 분야 replication failure 목록: not found. 따라서 자체 연구의 범위 안에서 나타난 성능 역전이나 null 결과를 독립 재현 실패와 혼동하지 않는다.

## 7. TAKT 반증 실험 — 좋은 결과를 찾는 것이 아니라 틀린 정책을 탈락시키는 시험

아래는 실행 전 판정 계약 제안이며 실제 결과가 아니다. 실험 비용·현장 Q값·검정 한계는 사용자가 제공하지 않았으므로 not found; 실행 전에 고정해야 한다. 12단계 지도에 우선 최소 두 번의 재진입 visit을 가진 route와 실제 자격 그룹을 추가할 수 있는 시험용 fixture를 만든다.

### 7.1 비교군

| Arm | 입구 방출 | 내부 dispatch | 품질 처리 |
|---|---|---|---|
| A | ordinary release | 동일 자격/공통 priority 내 FIFO, Q 신호 없는 순서 | 공통 hold/rework/scrap |
| B | Q-aware release | A와 동일 | 공통 |
| C | A와 동일 | Q-aware priority | 공통 |
| D | Q-aware release | Q-aware priority | 공통 |
| E | never release (negative control) | A와 동일 | 공통 |
| O | 미래 고장과 시간을 아는 clairvoyant | 별도 상한 | 공통 |

E는 평가지표가 잘못되었는지 확인하기 위한 arm으로 성능 후보가 아니다. O는 정보 제한 위반이므로 제품 성능으로 보고하지 않는다. B와 A가 실제 질문에 대응하는 주 비교이며, C/D는 gate와 dispatch를 혼동하지 않기 위한 보조 실험. Q-time 위험값을 제외한 설비자격, 배치·setup, 제품 도착, quality policy는 동일하게 둔다. 이미 승인되어 실제 변경 불가능한 유지보수 주문은 레버로 넣지 않는다.

### 7.2 M0/M1/M2에서 결과의 방향이 바뀌는지 분리

M0: 위반 플래그만 기록하는 문헌 호환 모형(양산 평가 불가).
M1: 만료→hold→승인 재작업/폐기/재검사→양품 판정; 실제 대기열 및 추가 자원 점유; 처리량과 시간 측정.
M2: M1에 경제 장부, 처리되지 않은 수요의 terminal 비용·납기·정책 연산/인력 부담을 연결.

정책 파라미터는 개발 믹스에서 선택한 값을 세 모드와 holdout에 동결한다. M1/M2에서 재학습하여 회복하는지는 별도 실험이며 최초 정책 성능으로 합치지 않는다. 동일 믹스에서 A/B 각각 M0,M1,M2를 실행한다. 상호작용

$$
I_V=(V_{A,M1}-V_{B,M1})-(V_{A,M0}-V_{B,M0})
$$

는 처분-용량 피드백 추가에 따른 위반 저감량의 변화이다. I_V<0이면 개선이 약해졌다는 뜻이고, 그 자체만으로 통계적 실패라는 의미는 아니다. 유한 지평에서 V는 공통 offered cohort 최초 위반 로트/대상 offered lot 같은 사전 고정 분모로 비교하고, 실제 방출된 링크의 위반율은 별도 보고한다.

### 7.3 성능이 악화되어야 할 수 있는 사전등록 stress matrix

| 보류할 조건 | 기대되는 실패 기제(가설) | 판정 |
|---|---|---|
| Q가 매우 여유로운 제품이 대부분 | gate가 불필요하게 release 지연 | 동률 또는 A 우세를 탐지해야 함 |
| Q가 짧은 제품이 대부분 | 우선순위 정보가 포화되어 상대적 구별력 상실 | 일반 로트/다른 링크 starvation과 비교 |
| 좁은 dedication + 반복 재진입 | 전체 장비군 평균 용량이 실행가능성을 과장 | 자격 subset overload를 탐지 |
| 복수 중첩·연속 링크 | 한 입구의 안전 보류가 다른 활성 링크를 만료 | 위반 전이와 실제 원인 추적 |
| 배치 최소량, 희귀 레시피 | gate가 배치 형성 지연 | wait·batch fill·good TH 동시 측정 |
| correlated breakdown/repair tails | 현재 up 기반 위험추정 붕괴 | 위험 calibration 및 tail loss |
| 재작업 경로가 실제 병목 재방문 | feedback으로 다음 위반 발생 | M0 대비 M1 개선 감소 또는 역전 |
| 높은 scrap 비용 대 낮은 rework 비용 | 위반 건수와 처분 비용의 순위 불일치 | 손익분기 및 품질/경제 판단 |
| 공통 종료 직전 release | 미완료/미방출로 위반 분모 조작 | fixed cohort와 terminal 상태 |
| engine state restore 및 시간 이동 | stale clock/미래 RNG 노출 | 동일 상대 이벤트 trace |
| 진단 불가능·레버 없음·자기종료 고장 | 우연한 회복을 조치 성과로 기록 | action/no-action 차이 없으면 미해결 |

숫자 범위는 제품/설비 설정을 근거로 고정하거나 synthetic fixture로 표시한다. 실험 동기: https://informs-sim.org/wsc23papers/180.pdf ; https://www.informs-sim.org/wsc17papers/includes/files/309.pdf ; https://informs-sim.org/wsc22papers/341.pdf ; https://link.springer.com/article/10.1007/s00170-025-16117-2 .

### 7.4 유한 지평과 분모 조작에 대한 고정 코호트 회계

[도출] 외부 offered lot 및 wafer 수는 정책과 무관한 주문 코호트에서 정의하고 초기 WIP는 별도 cohort로 태깅한다. 분할/병합 시 중복 집계 없이 다음 수량 보존을 검사:

$$
N_{\rm offered}+N_{\rm initial}
=N_{\rm unreleased}+N_{\rm WIP}+N_{\rm good}+N_{\rm scrap}+N_{\rm other\_final}.
$$

여기서 단위는 wafer 또는 최종 검사 대상 제품 단위 중 하나를 선택하고 dicing 시에는 wafer→die 변환 계보와 수율 손실을 별도로 기록한다. N_other_final은 정의된 기타 최종 불합격/처분의 상호배타적 수량이며 미확정 hold는 WIP이다. 재작업 방문은 새 물량 생성이 아니다.

합성 분모 반례: 각 정책 100개 동일 주문, A가 100개를 방출하여 10개 위반, 90개 양품, B가 50개를 방출하여 1개 위반, 49개 양품으로 끝났다고 하자. 방출 분모 위반율은 10%→2%로 좋지만 양품 수요 충족은 90%→49%로 나빠졌다. 위반이 적어진 것으로 B를 승인하지 않는다. 미방출·미완료를 위반으로 허위 처리하지 않고 별도 품질 판정과 납기/양품 장부로 불이익을 반영한다.

각 run은 warm-up 정책과 초기 활성 time links를 동일하게 고정한다. 종료 후 모든 코호트의 공통 drain rule 또는 사전에 평가한 terminal value를 적용한다. target 없는 링크의 만료는 만료 이벤트에서 기록하고 아직 마감 전이면 censored로 남긴다. 안전 gate 앞의 대기 시간은 Q-time에 포함되지 않더라도 order cycle time과 납기에는 포함한다. 데이터가 없는 terminal 비용 계수는 민감도 범위로만 제시한다. 수량 보존식과 예시는 보고서의 도출이다. 평가 함정의 근거: https://informs-sim.org/wsc20papers/194.pdf ; https://www.informs-sim.org/wsc22papers/333.pdf ; https://informs-sim.org/wsc23papers/180.pdf .

### 7.5 쌍 비교, 무효 결과, 채택과 기각을 분리

holdout 믹스 m과 독립 seed pair s에서 A/B에 동일한 외생 도착·고장·환경 난수를 제공한다. 정책별 난수 소비 순서가 달라지는 문제를 막기 위해 물리적으로 대응 가능한 이벤트를 키로 한 난수 스트림을 설계한다. 정책이 만든 추가 재작업·소모는 결과이지 강제로 동일하게 할 외생 입력이 아니다. 학습 seed와 평가 seed 및 믹스를 분리한다.

$$
d_V=V_A-V_B,\quad d_G=G_B-G_A,\quad d_\Pi=\Pi_B-\Pi_A,\quad d_{CT}=CT_B-CT_A.
$$

V는 사전 고정 코호트당 위반율, G는 단위 기간 양품 출고, Π는 비용 포함 순기여, CT는 전체 offered→완료 cycle time(미완료는 별도 제한 및 검열 보고). 각 metric을 seed pair 단위로 비교한다. 독립 짝 차이의 정규 근사가 적절하면

$$
CI_{95\%}=\overline d\pm t_{0.975,n-1}s_d/\sqrt n.
$$

$ s_d^2=\sum_s(d_s-\bar d)^2/(n-1)$, n은 독립 seed pair 수이지 lot/event 수가 아니다. 희귀 위반 또는 강한 비대칭에서는 paired run-level bootstrap 등 적절한 검정을 사전등록하고, 제품군·믹스·지표 다중 판단을 조정한다. 이는 수학적 정의 및 실험 제안이다. 현재 TAKT 분산/필요 표본수는 not found.

| 판단 | 사전 계약 |
|---|---|
| 채택 | M1의 $LCB(d_V)>\epsilon_V$ 및 $LCB(d_G)\ge-\delta_G$, 전체 납기 비열등, M2의 $LCB(d_\Pi)>0$ (순이익 목표). 중요 holdout에서 재현. |
| 확정적 실패 | M1에서 $UCB(d_V)\le\epsilon_V$로 의미 있는 위반 저감 없음이 확인되거나 양품·납기·경제 허용 한계를 명백히 위반. |
| 채택 보류 | 위반 감소/경제 비열등을 신뢰구간이 확인하지 못함. 이는 효과가 없다는 증명과 다름. |
| 즉시 실격 | clock/물량 보존 위반, rework 무상 처리, 처분 삭제, 부당한 Q 사양 변경, test mix 재튜닝 은폐, 미래정보 사용, never release가 승인되는 평가 장부. |

epsilon_V, delta_G 등 허용차는 결정 전 고정한다. 수치 자체는 not found. 사용자의 “재작업과 용량을 청구하자 위반 감소가 사라지면 기각” 요구는 M0 성공·M1 실패 arm을 채택하지 않는 계약으로 구체화하였다. M1에서 통계적으로 불충분하다면 승격 기각/보류로 표기하되 과학적으로 무효가 입증되었다고 단정하지 않는다. 최종적으로 위반 감소가 있더라도 M2 경제성이 사라지면 채택하지 않는다.

### 7.6 AMS의 위험 순위가 기존 해결률을 개선한다는 가정을 별도로 반증

동일 fault event에서 (1) 현재 AMS가 선택한 레버, (2) queue-time-aware 레버, (3) true equipment를 아는 진단 상한, (4) no action을 비교할 수 있는 offline branch를 마련한다. 온라인 정보집합과 offline 정답을 분리한다. 미래 사건의 실제 repair time, remaining consumable lifetime 등은 gate에 노출하지 않는다. 물리적으로 효과가 없거나 이미 maintenance approved라 선택할 수 없는 레버는 feasible mask에 반영한다.

한정된 후보의 빠른 screening은 위험 감소량만 아니라 영향을 받는 다른 링크와 대기열, 자격·batch·repair 상태를 확인한다. 위험 높은 설비와 그 설비에 조치했을 때 가장 많은 양품을 구하는 설비는 별개 점수이다. 최종 branch를 실행할 수 없는 경우에는 추천을 미검증으로 표시한다. 온라인 120초 budget을 초과한 정책은 성능이 높더라도 별도 offline 연구로 분류한다. 후보 수를 고정하는 것은 사용자 원칙에 맞지 않으므로 고정 top-k를 요구하지 않고 검증된 상계·실행가능성·계산예산으로 평가 후보를 결정한다. STMicroelectronics 연구의 다중 위험지표와 낮은 동시 탐지율은 이 분리의 동기이며 실제 AMS 개선의 직접 증거가 아니다. https://informs-sim.org/wsc22papers/341.pdf ; https://www.informs-sim.org/wsc16papers/242.pdf .

## 8. 검증 범위와 남은 공백

- 기존 총론을 실제 GitHub에서 읽고 seed source 세 개를 재개방했다. 주요 추가 논문의 공개 전문을 확인하고, PDF 화면 검증을 시도했다. Klemmt 2017과 Kopp 2020은 페이지 이미지를 확인했으며 Dybowski 2023, Anthouard 2022, Neuner 2022, Kalir 2016 일부 스크린샷은 cache miss로 접근되지 않아 전문 텍스트·표를 사용했다.
- Tu & Chen 2009, Morita 1990은 접근 가능한 초록/서지 수준으로만 이용했다. Wu et al. (2016) 다제품 admission control은 검색 초록은 확인했으나 전문 재개방이 막혔기 때문에 평균 개선 숫자를 채택 근거로 사용하지 않았다(https://www.sciencedirect.com/science/article/pii/S0360835216301061).
- 문헌의 설정값, 산업 자료 기반 DES, 저자 보고 산업 성과, 독립 실험 재현은 다른 증거 수준으로 취급했다. 특정 Q 정책의 공식 철회, 독립적 대규모 replication failure, 공개 산업 원시 disposition trace: not found.
- TAKT 및 공개 시뮬레이터는 실행하지 않았다. 위 반례 수치는 가상이며 비용/확률 식은 선언한 가정에서의 도출이다. 실제 레시피별 Q, 보존환경별 시계 예외, 재작업 성공률 및 원가, 폐기 원가, 온라인 예측 지연시간, holdout의 실제 A/B 결과: not found.
- 본 보고서에서 판단한 설계 선택은 양품 및 경제성 우선의 사전등록 다중 판정, 동일 topology 믹스 holdout과 topology 변경 transfer 분리, 고의 반례 모드 추가이다. 아직 프로젝트의 공식 채택된 규격은 아니다.

## 9. 최종 요약 — 이 관점이 우리 사례에 바꾸는 것

| TAKT/AMS에서 바꿀 결정 | 직접/간접 지원 출처 |
|---|---|
| 위반 최소화만으로 gate를 최적화하지 말고 병목 기아와 WIP를 동시 계측 | https://informs-sim.org/wsc23papers/180.pdf |
| 같은 설비군의 가용량 합이나 단순 순위만으로 방출하지 않기; 자격·재진입·배치 고려 | https://www.informs-sim.org/wsc17papers/includes/files/309.pdf ; https://link.springer.com/article/10.1007/s00170-025-16117-2 |
| 공정별 시간 이벤트, 여러 활성 제약 및 hold/시도별 위반 이력 보존; Q 사양과 보존환경 구분 | https://informs-sim.org/wsc22papers/341.pdf ; https://doi.org/10.1063/1.347181 ; https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/instance.py |
| 위험 경고 정밀도·탐지율·실제 조치효과를 분리하여 AMS top1 편향 검증 | https://informs-sim.org/wsc22papers/341.pdf |
| 유지보수가 성공해도 이미 활성화된 Q의 만료 및 다른 로트 손실을 다시 평가 | https://www.informs-sim.org/wsc16papers/242.pdf |
| 재작업·폐기·후속 검사 및 실제 용량·양품 장부를 활성화하고 M0의 개선이 사라지면 승격 금지 | https://informs-sim.org/wsc99papers/127.PDF ; https://doi.org/10.1080/00207540802415568 ; https://informs-sim.org/wsc22papers/342.pdf |
| FIFO 대비 정책 비교는 동일 시스템의 미학습 제품 믹스와 시스템 변경 transfer를 분리; 양쪽 성적 보고 | https://informs-sim.org/wsc20papers/194.pdf ; https://link.springer.com/article/10.1007/s00170-025-16117-2 |
| SMT2020·PySCFabSim·SMAT2022를 공개 fixture로만 이용; 원시 산업 처분 검증을 주장하지 않기 | https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; https://github.com/prosysscience/PySCFabSim-release ; https://github.com/kwoo-lee/SMAT2022/blob/main/README.md |
