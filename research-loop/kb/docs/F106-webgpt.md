---
id: F106-webgpt
question_id: F106
domain: factory-sim
source: webgpt
title: 간접 정비 레버가 영향을 주기까지의 시차
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 인력 상한·주기 조정이 시험 구간에서 효과 0
---
# F106 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F106 연구보고서 — 정비 인력·예방정비 주기 변경의 효과 발현시간 추정

조사일: 2026-11-28. 대상: TAKT / AMS의 반도체 12공정 및 공장 공통 정비 레버. 검색 범위: 반도체 정비계획·정비 디스패칭, 제조업 정비 인력 시뮬레이션, 비정상 대기행렬, 신뢰성·생존분석, 인과 비교 설계, 공개 CMMS 작업지시/노동 이력과 시뮬레이션 검증 자료. 딥리서치 미사용. 원 논문 저자 공개본·출판사·표준 발행기관·정부 데이터 카탈로그를 우선했다.

## 0. 결론과 판정

**권고: 정비 레버의 응답을 하나의 고정 시간상수로 두지 말고, 현재 대기열과 교대표·확정 작업·정비 대상의 사용량·정책 활성 조건을 초기 상태로 하는 소형 이산사건 정비 큐의 반사실 쌍으로 계산한다.** 레버 승인부터 첫 영향을 받은 정비 작업 시작까지의 지연과, 이후 동일 추적기간의 누적 설비 정지시간 차이를 별도 산출한다.

근거의 수준은 다르다. (i) 정비 인력이 제한되면 작업 대기가 발생하며 배치·우선순위 정책이 제조 성능을 달라지게 할 수 있다는 것은 제조 DES 연구로 뒷받침된다. (ii) 반도체 PM의 주기 계획과 작업별 시간창 스케줄링을 분리하는 접근은 반도체 특화 연구로 뒷받침된다. (iii) 하지만 **인력 또는 PM 주기 변경 결정에서 첫 영향을 받은 작업까지 걸리는 시간의 범용 실측 분포, 반도체 12공정 전체에 적용할 수 있는 계수, 동일 공장의 변경 전후 작업지시·전체 교대표·정책 변경 로그·설비 상태가 결합된 공개 원자료는 이번 조사에서 not found.** 따라서 특정 분·시간·일 값을 산업 표준처럼 채택할 근거는 없다.

핵심 근거:
- Qing Chang, Jun Ni, Pulak Bandyopadhyay, Stephan Biller, Guoxian Xiao (2007), “Maintenance staffing management”, Journal of Intelligent Manufacturing 18, 351–360. https://doi.org/10.1007/s10845-007-0027-7 ; 저자 공개 원문 https://www.researchgate.net/publication/225772121_Maintenance_staffing_management
- Xiaodong Yao, Emmanuel Fernández-Gaucherand, Michael C. Fu, Steven I. Marcus (2004), “Optimal Preventive Maintenance Scheduling in Semiconductor Manufacturing”, IEEE Transactions on Semiconductor Manufacturing 17(3), 345–356. https://doi.org/10.1109/TSM.2004.831948 ; 저자 원문 https://terpconnect.umd.edu/~marcus/docs/ieee-sm.pdf
- Minho Lee, James R. Morrison, Adar A. Kalir (2021), “Practical Queueing Models for Preventive Maintenance Plan Optimization: Multiple Maintenance Types and Numerical Studies”, IEEE Transactions on Semiconductor Manufacturing 34(1), 104–114. https://doi.org/10.1109/TSM.2020.3041789 ; 저자 소속 대학 서지·초록 https://cris.bgu.ac.il/en/publications/practical-queueing-models-for-preventive-maintenance-plan-optimiz-3/

### 0.1 내부 관측과 질문의 범위

사용자 제공 내부 측정(외부 공개 URL: not found; 본 프로젝트 브리프 01-FACTORY-SIM-BRIEF.md 및 질문 원문): 검출 59/65 → 정확 설비 14/71(복수 허용 42/71) → 정확 원인 8/71 → 연결 레버 7/71 → 실제 해결 0/81. 고정 관측 시점 62개, 평가 가능 사건 81개. 실제 고장 설비 직접 정비 5/5 해소, 최상위 의심 설비 적중 16/92. 후보 평가 약 79초, 의사결정 계산 예산 약 120초. 소모품 5건 중 4건은 정비 승인 상태라 조절 가능한 레버가 남지 않았고, 사람·사고·차량의 짧은 사건은 스스로 끝나는 경우가 있다. 내부 수치는 잠정 결과이며 분모가 다른 지표를 한 비율로 곱하거나 동일 표본으로 취급하지 않는다.

이 결과로부터 제안하는 분해는 다음과 같다. (1) 정확 설비를 찾았는가, (2) 조치가 실제로 변경 가능한가, (3) 변경이 언제 실행 가능한가, (4) 실행 후 물리적으로 회복하는가, (5) 비용·생산 측면의 순편익이 있는가. F106의 주된 검증 대상은 (3)과 (4)의 연결이며, 정확 설비를 놓치는 문제는 별도의 원인이다. 특히 기존 직접정비 5/5를 인력 증원이나 PM 주기 변경 5/5 성공률로 해석할 수 없다.

**가정:** 인력 변경은 이미 자격을 갖춘 인력을 교대에 배치하는 운영 변경부터 채용·교육이 필요한 변경까지 구분한다. PM 주기 변경은 calendar time 또는 사용량 기반 트리거를 바꾸는 개입이다. 일회성 긴급 정비와 구별한다. 시간 단위는 이 보고서에서 분 또는 시간으로 통일해 예시마다 표시한다. TAKT 공장판의 실제 tick 길이는 사용자 질문에 명시되지 않았으므로 물류판의 30초를 적용하지 않는다. 보고서의 합성 예시 숫자는 설계된 입력이며 문헌 추정치가 아니다.

## 1. (a) 관측 단위와 운영적 정의

### 1.1 표준이 정의하는 것과 정의하지 않는 것

SEMI E10-0422 (2022), Specification for Definition and Measurement of Equipment Reliability, Availability, and Maintainability (RAM) and Utilization은 상호 배타적인 설비 상태와 RAM/가동 지표의 공통 체계를 규정한다. 공개 초록은 MTBF, MCBF, MWBF, MTTR, MTTPM, MTOL 등을 열거한다. E79는 설비 생산성 측정과 연결된다. 이 표준은 정책 변경 결정에서 최초 영향 작업까지의 분포를 제공하는 자료가 아니다. E10 전문은 구매 대상이므로 현행 판본의 세부 산식 전체를 직접 검증한 것으로 주장하지 않는다.
- SEMI E10 공식 표준: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization
- SEMI E10/E79 공식 교육자료: https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics
- ISO 14224:2016, *Petroleum, petrochemical and natural gas industries — Collection and exchange of reliability and maintenance data for equipment*은 설비·고장·정비 작업과 자원·정지시간의 데이터 수집 범주를 규정한다. 석유/가스 산업 표준이므로 반도체의 강제 규정이라고 부르지 않는다. 원문 전문 유료; 공개 범위 확인. https://www.iso.org/standard/64076.html

AMS의 목표량은 아래처럼 정의한다. 다음 정의는 위 표준의 상태·자원 분리 취지를 따르는 **본 연구의 제안 계측 계약**이며, SEMI 규범 문구를 그대로 옮긴 것이 아니다.

### 1.2 세 종류의 시계를 분리한다

| 기호 | 관측량 및 단위 | 정의 |
|---|---|---|
| $t_d$ | 정책 결정 시각 [min/h 또는 timestamp] | AMS가 결정 또는 추천을 승인해 평가를 시작하는 시간 원점. 추천과 실제 승인 시각이 다르면 둘 다 저장 |
| $t_e$ | 정책 활성 시각 [min/h] | 새 인력표/PM 규칙이 실제 배정 엔진에서 읽히는 최초 시각. 미활성 상태는 별도 기록 |
| $r_j$ | 작업 요청 시각 | 고장 또는 정비 필요의 작업지시가 등록된 시각 |
| $g_j$ | 작업 착수 가능 시각 | 자격·부품·승인·설비 안전 상태 및 허용 작업창 등 선행 조건의 만족 시각 |
| $s_j$ | 실착수 시각 | 실제 정비 작업 시작. 단순 예약·할당과 구분 |
| $b_j$ | 정비 기술작업 종료 시각 | 작업 자체 종료 |
| $u_j$ | 생산 인계/재가동 가능 시각 | 필요한 검증·안전 검사·복구를 끝내고 해당 설비의 의도된 기능을 수행할 수 있는 시각 |
| $f_j$ | 설비 기능 상실 시각 | 실제 정지 시작; 요청 시각과 일치한다고 가정하지 않음 |
| $H$ | 추적기간 [min/h] | 결정 시각부터 사전에 정한 동일 평가 구간 |

작업별 지연: $W_j=s_j-r_j$ (요청→착수), $W_j^{ready}=s_j-g_j$ (착수 가능→착수), $R_j=b_j-s_j$ (경과 작업시간), $V_j=u_j-b_j$ (검증·인계). $R_j$는 작업 중 대기·휴식 포함 여부를 선언하며, 순수 작업시간과 노동 인시(person-hour)를 별도 기록한다. 연속 비가동인 교정정비(CM)에서 $D_j=u_j-f_j=(r_j-f_j)+(g_j-r_j)+(s_j-g_j)+(b_j-s_j)+(u_j-b_j)$가 성립한다. 실제로 중간 생산이 가능하다면 연속 구간 합 대신 설비 상태 적분을 사용한다. PM은 요청일부터 계속 설비가 다운된다고 두지 않는다.

이 구분의 필요성은 작업지시와 실제 다운타임 데이터가 서로 보완적이라는 산업 자료 연구 및 SEMI/ISO의 범주와 부합한다: Kazi Arif-Uz-Zaman, Michael E. Cholette, Lin Ma, Azharul Karim (2017), “Extracting failure time data from industrial maintenance records using text mining”, Advanced Engineering Informatics, https://doi.org/10.1016/j.aei.2016.11.004 ; https://www.iso.org/standard/64076.html ; 위 SEMI E10 URL.

### 1.3 최초 영향 작업 — 반사실에서 정의

기준 정책 $a=0$은 실제 현재 활성 정책, 변경 정책 $a=1$은 단 하나의 수정 레버. 동일한 $t_d$의 상태 $X_d$에서 분기한다. 동일 작업은 설비 ID, 정비 유형, 원인/발생 또는 예방정비 회차 ID로 안정적으로 대응시킨다(배정 순번을 ID로 쓰지 않음).

$$
T_{\mathrm{first}}=\inf\{t-t_d:\ t\ge t_d,\ \text{실행된 정비 작업의 착수·작업 배정이 기준과 변경에서 최초로 달라짐}\}.
$$

실제로 실행되지 않는 승인, 예정 변경, 파라미터 값 갱신만으로는 첫 영향으로 세지 않는다. 작업 시작 시각이 달라진 경우 두 시작 시각 중 먼저 발생한 차이를 기록한다. 동일 시작 시각이나 투입 인원·작업 종류가 달라진 경우도 기록한다. 정책 때문에 한 팔에서만 수행한 작업은 실제 시작했을 때 영향을 받은 것으로 기록한다. 취소·작업 회피 자체는 별도 사건 종류로 기록하고, 작업이 없었던 것을 임의의 착수 시간으로 변환하지 않는다. 정책이 작업 도중 투입 인력을 바꿀 수 있다면 중간 실행 변경도 최초 영향 사건으로 계측할 수 있으나 이 보고서의 기본 비교에서는 비선점으로 고정한다.

$T_{\mathrm{activate}}=t_e-t_d$와 $T_{\mathrm{first}}$는 다르다. 정책 활성 지연이 0이어도 바뀌는 작업이 없으면 $T_{\mathrm{first}}$는 관측되지 않는다. 반대로 정책으로 인해 기준 팔의 작업이 생략/연기되는 경우 최초 기준 작업 시점에 차이가 나타나므로 위 정의는 양쪽을 대칭적으로 처리한다. 두 팔의 최초 실행 차이, 변경 팔에서의 첫 실착수, 최초 물리 회복, 최초 순편익이 각각 다른 시각일 수 있다.

실제 공장 기록에서는 반사실 팔이 관측되지 않으므로 이 정의는 쌍 시뮬레이션 또는 실험 설계에서 직접 식별된다. 현장 단일 이력에서는 활성 후 첫 적용 작업을 대리 지표로 삼되 그것이 반사실 효과라는 주장은 하지 않는다. 비교의 시간 원점·배정·적격성 일치는 Hernán 등의 target-trial 설계 원칙에서 차용한다: Miguel A. Hernán 등 (2016), “Specifying a target trial prevents immortal time bias and other self-inflicted injuries in observational analyses”, Journal of Clinical Epidemiology, https://doi.org/10.1016/j.jclinepi.2016.04.014 ; https://pubmed.ncbi.nlm.nih.gov/27237061/

### 1.4 어떤 정보가 결정 시점에 보이는가

| 단위/테이블 | 결정 시점에 사용 가능해야 하는 필드 | 결과 평가 전용 또는 사후 정보 |
|---|---|---|
| policy_decision | decision_id, t_d, old/new policy, approval 상태, 시행 예정 시각, 대상 기술/설비, 적용 범위, 유지/재계획 규칙 | 실제 활성 시각, 비활성·취소 사유 |
| work_order_snapshot | job_id, equipment_id, PM/CM, 등록·승인·예정·due/window, 진행 상태, 우선순위, 추정 남은 노동량, 필요 기술·부품 | 실제 시작/종료, 실제 투입 노동량, 실제 실패 원인 |
| crew_calendar | shift_id, technician/team_id, 자격, 근무/휴게/휴가, 계획된 작업 배정, 현재 진행 작업 | 실제 출근·이탈·초과근무·이동 이력 |
| equipment_state | 상태, 최근 PM 이력, 관측된 사용량/나이·생산계획·WIP, 감지된 신호 | 미래 고장 및 실제 부품 잔여수명, 복귀 시각 |
| stock/constraints | 부품 재고·예약·예정 입고, 잠금, 안전 규칙, 생산창 | 실제 입고 및 정비·복구 효과 |

이는 본 연구의 데이터 계약이다. 근거: Yao 등(2004)은 PM 작업창, 인력, 예상 WIP, 작업 간 의존성을 동시에 고려한다(https://terpconnect.umd.edu/~marcus/docs/ieee-sm.pdf). ISO 14224는 자원 및 정비결과를 수집 범주로 명시한다(https://www.iso.org/standard/64076.html). IBM Maximo의 공식 작업지시 문서는 승인 작업의 실제 노동시간·자재·서비스·도구 기록을 지원한다(https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=reporting-actuals-work-orders). 제품이 사후 실측 서비스시간이나 미래 fault truth를 입력으로 사용하면 운영 성능으로 인정하지 않는다. 시뮬레이션 정답지는 평가용으로 격리한다.

관측 단위는 (i) 정책 결정×상태 스냅샷×시드(1차 효과 단위), (ii) 정비 작업지시(작업 대기와 수행시간), (iii) 인력×교대(가용 용량), (iv) 설비×상태 구간(정지시간), (v) 공정별 생산량 및 경제 장부(후속 성과)다. 동일 시드 내 여러 작업을 독립 정책 실험으로 세지 않는다.

## 2. (b) 방법론 — 대기열, 예정 작업, 검열, 활성 조건

### 2.1 정상 대기행렬은 비교 기준이지 결정 응답 추정기가 아니다

Little의 법칙 $L=\lambda W$ 및 대기열에 대해 $L_q=\lambda W_q$. $L$은 평균 시스템 내 작업 수 [건], $L_q$는 대기 중 평균 작업 수 [건], $\lambda$는 평균 유효 도착률 [건/h], $W$와 $W_q$는 체류 및 대기시간 [h/건]. 단위가 일치한다. 정상성·경계 처리 등 적용 조건을 충족해야 한다. 현재의 한 스냅샷 $Q(t_d)$를 평균 $L_q$에 대입해 개별 정책의 지연을 단정하면 안 된다.

John D. C. Little (1961), “A Proof for the Queuing Formula: L = λW”, Operations Research 9(3), 383–387. https://doi.org/10.1287/opre.9.3.383 ; 출판사 초록 https://pubsonline.informs.org/doi/epdf/10.1287/opre.9.3.383

단순 기준 M/M/c(포아송 도착, 독립 지수 서비스, 동일 자격 서버 c명, FCFS, 고정 용량, 무한 대기, 정상상태)에서 $\lambda$ [건/h], $\mu$ [건/(h·인력)], $a=\lambda/\mu$, $\rho=a/c<1$이라 두면 Erlang C:

$$
P_0=\left[\sum_{n=0}^{c-1}\frac{a^n}{n!}+
\frac{a^c}{c!(1-\rho)}\right]^{-1},\qquad
P_{\mathrm{wait}}=\frac{P_0a^c}{c!(1-\rho)}
$$

$$
E[W_q]=\frac{P_{\mathrm{wait}}}{c\mu-\lambda},\qquad
E[W]=E[W_q]+1/\mu.
$$

조건이 무너지면 이 수치는 버린다. 특히 공유 설비 수가 유한하면 작동 중인 설비가 줄수록 새로운 고장 요청률이 바뀔 수 있다. 예를 들어 동일 설비 N대, 작동 중 설비별 지수 고장률 $\lambda_f$, 고장 상태 n대, 수리공 c명의 단순 유한원천 기계수리 모형은 전이율 $(N-n)\lambda_f$와 $\min(n,c)\mu$로 구성할 수 있다. 이는 지수·동질성·즉시 요청·작업 중단 규칙 등 가정에서 유도한 기준 모형일 뿐 TAKT의 실제 PM/부품 제약에 대한 보정 결과가 아니다.

비정상 수요에서는 시간대별 정적 정상상태 계산이 충분하지 않다는 근거: Linda V. Green, Peter J. Kolesar, Ward Whitt (2007), “Coping with Time-Varying Demand When Setting Staffing Requirements for a Service System”, Production and Operations Management 16(1), 13–39, https://doi.org/10.1111/j.1937-5956.2007.tb00164.x ; Zohar Feldman, Avishai Mandelbaum, William A. Massey, Ward Whitt (2008), “Staffing of Time-Varying Queues to Achieve Time-Stable Performance”, Management Science 54(2), 324–338, https://doi.org/10.1287/mnsc.1070.0821 ; 저자 원문 https://wmassey.princeton.edu/sites/g/files/toruqf5871/files/documents/feldman_mandelbaum_massey_whitt.pdf. Erlang C 교재 산식: János Sztrik, Queueing Problems and Solutions, 2021, §12.4, https://irh.inf.unideb.hu/~jsztrik/education/16/Queueing_Problems_Solutions_2021_Sztrik.pdf (교재 PDF 검색 추출 확인; 이번 조사의 주 검증 원문은 아님).

### 2.2 권장 엔진: 상태 초기화된 정비 큐와 교대 스케줄

작업 수 장부의 보존식(본 연구 설계):

$$
Q_{k+1}=Q_k+A_k-S_k-C_k,\quad
B_{k+1}=B_k+S_k-F_k,
$$

$Q_k$는 시작되지 않은 등록 작업 수, $B_k$는 착수 후 미완 작업 수, $A_k$는 신규 등록, $S_k$는 착수, $C_k$는 착수 전 취소, $F_k$는 작업 종료 건수. 시간 인덱스 k의 각 구간 내 이벤트를 순서대로 처리해 음수·중복 할당을 금지한다. 작업이 일시 중단될 수 있으면 별도 paused 상태를 만들어 반환/재개 전이를 추가한다. PM이 미래 예정 상태에만 있으면 $Q_k$가 아니라 예정 작업 테이블에 있다가 릴리스된다. $Q_k$ 중 착수 가능 부분과 잠금/부품대기 부분을 구분한다.

착수 시각은 다음 조건을 처음 충족하는 시각이다. $E_j(t)$는 Boolean 적격성, $\mathcal A_j(t)$는 가능한 작업자 집합 배정의 집합, $\pi_a$는 해당 정책의 우선순위·예약·선점 규칙.

$$
s_j^a=\inf\{t\ge r_j:\ E_j^a(t)=1,\ \mathcal A_j^a(t)\ne\varnothing,\ \pi_a(t)\text{가 }j\text{를 실행 대상으로 선택}\}.
$$

이는 단순한 $\max$ 계산보다 강하다. 자격·인력·부품·설비가 서로 다른 시각에 잠시만 가용하면 각 조건의 최초 가용시각의 최대가 실제 공동 가용시각과 다를 수 있다. 실제 작업 시작 이후 인력을 잠그며 이동·안전·복구를 별도 사건으로 처리한다.

노동량 단위 변환: 남은 필요 노동 $w_j$ [person-hour], 작업별 실효 처리율 $v_j(t)$ [person-hour/hour], 작업 종료 조건은 $\int_{s_j}^{b_j}v_j(t)\,dt\ge w_j$. 두 사람이 항상 속도를 두 배로 만드는 것은 아니다. 최소 팀 인원, 상호 간섭 및 작업 단계별 생산성을 현장 계측으로 정의한다. $w_j$와 $v_j$의 TAKT 공정별 외부 계수: not found.

빠른 부하 진단으로, 특정 기술의 동질 단일 자원 풀에 대해 backlog 작업량 $V(t)$ [person-hour], 신규 노동량 $a_k$ [person-hour], 가용 서비스량 $m_k$ [person-hour]라면 다음 유체 근사를 사용할 수 있다.

$$
V_{k+1}=\max(0,V_k+a_k-m_k)
$$

$ m_k=\int_{t_k}^{t_{k+1}}c_{\mathrm{eff}}(t)\,dt$이며 $c_{\mathrm{eff}}$는 해당 업무에 사용할 수 있는 실효 인력(person-hour/hour). 확정 작업과 휴게시간의 용량은 미리 차감하되, 그 노동을 $V$에도 중복 반영하지 않는다. 도착을 구간 끝으로 뭉치는 오차를 고려해야 한다. 지속 과부하·기술 다중 제약·마감 시간창·비선점 예약·고장 위험의 내생성에는 이 유체 모델을 최종 판단으로 쓰지 않는다. 단일 자원에서 앞선 노동이 $b$, 고정 순여유 용량이 $m>0$이면 $b/m$은 앞선 노동 소진의 조건부 단순 근사이지 보편 정책 응답시간이 아니다. $\lambda\ge c\mu$인 M/M/c의 정상 대기시간은 유한한 정상값을 갖지 않는다.

직접 근거: Chang 등(2007)은 제한 인력에 따른 큐 및 생산성 비교를 구성했다(https://doi.org/10.1007/s10845-007-0027-7). S. A. Mosley, T. Teyner, R. Uzsoy (1998), “Maintenance scheduling and staffing policies in a wafer fabrication facility”, IEEE Transactions on Semiconductor Manufacturing 11(2), 316–323은 수리시간·생산 큐·납기·가용 용량 등의 정보를 이용한 정비 우선순위와 인력 수준의 DES 비교를 다뤘다(https://doi.org/10.1109/66.670182 ; 초록 보존 페이지 https://scispace.com/papers/maintenance-scheduling-and-staffing-policies-in-a-wafer-37kh1eo3ks). 해당 IEEE 원문 전문에 접근하지 못했으므로 상세 표 수치는 not found. Green 등(2007)의 비정상 큐 근사 근거는 https://doi.org/10.1111/j.1937-5956.2007.tb00164.x.

### 2.3 PM 주기 변경: 달력/사용량 트리거와 시간창

Yao 등(2004)의 반도체 PM 2단계 계획은 장기 PM 주기를 설정하고 단기에는 PM 실행창·기술인력·WIP·작업 간 결합을 반영한다. Lee 등(2021)은 여러 PM 유형과 주기의 선점·비선점 차이도 고려한다. 출처: https://terpconnect.umd.edu/~marcus/docs/ieee-sm.pdf ; https://doi.org/10.1109/TSM.2020.3041789

TAKT의 설비 i, 정비 유형 p에 대해 마지막 성공 정비 직후로부터의 연령 $z_{ip}(t)$를 저장한다. $z$의 단위는 달력 h, 가동 h, wafer 수, cycle 수 또는 RF h 등 정책의 노출량 단위이며 혼합하지 않는다. 예를 들어 사용량 기반에서는 $z(t)=z(t_e)+\int_{t_e}^t v(u)\,du$, $v$는 해당 노출량/시간이다. 새 목표 주기 $\theta^a_{ip}$와 조기·지연 허용폭 $\ell_{ip},u_{ip}$는 동일 노출량 단위.

$$
r_{\mathrm{PM}}^a=\inf\{t\ge t_e:\ z_{ip}(t)\ge\theta^a_{ip}-\ell_{ip}\},
\qquad
d_{\mathrm{PM}}^a=\inf\{t\ge t_e:\ z_{ip}(t)\ge\theta^a_{ip}+u_{ip}\}.
$$

새 PM 주기가 짧아져 활성 시점에 이미 임계값을 넘었으면 즉시 적격성 평가로 들어간다. 그러나 실착수는 기술·부품·생산창과 승인 제약을 만족한 뒤 발생한다. 달력 기반 사용량이라면 임계값 도달은 비교적 직접 계산되지만, 실제 생산량 기반에서는 생산정지 및 생산계획의 영향이 있어 각 팔에서 별도로 전개한다. 현재 사용량의 평균 증가율이 일정한 $v>0$이라는 가정에서만 남은 시간의 근사 $\max(0,\theta-z)/v$를 쓴다. $v=0$이고 임계 미충족이면 관측 창 내 이벤트가 없을 수 있다. 기계의 사용량에 기반한 정비 지표 유형에 대한 SEMI 공식 근거: https://www.semi.org/en/standards-watch-2021March/e-ramp-standard-updated

시간 기반 최적화의 간단한 이산 정식화(본 연구 축약):
- $x_{jt}\in\{0,1\}$: 작업 j가 기간 t 시작.
- $[l_j,u_j^{win}]$: 허용 시작창(시간 인덱스), $p_j$: 작업 지속기간(기간 수), $m_{jq}$: 기술 q 필요 인원, $c_q(t)$: 가용 인원.
- 강제 예정 작업이면 $\sum_{t=l_j}^{u_j^{win}} x_{jt}=1$.
- 자원 제한은 $\sum_j m_{jq}\sum_{\tau:\tau\le t<\tau+p_j}x_{j\tau}\le c_q(t)$.
- 이미 잠긴 작업은 지정 시간의 $x=1$을 유지하고, 예약 해제는 권한·비용과 함께 별도 조치로 정의. 인력의 다중 자격에 따른 중복 계산은 개별 인력 할당 제약으로 금지.
- 실제 도착·선행 관계·동시 정지 금지·생산창을 추가한다. 창 내 완료 규칙이면 시작창의 상한을 종료 제약과 일치하게 수정한다. 실행 불가능한 정비창을 슬쩍 넘기지 말고 overdue/infeasible로 기록.

근거: Yao 등(2004), §IV의 MIP는 PM 실행창, 자원 요구, 설비 가용률, WIP 균형을 함께 명시한다(https://terpconnect.umd.edu/~marcus/docs/ieee-sm.pdf). Agus Darmawan, D. Daniel Sheu (2021 권호, 온라인 2022), “Preventive maintenance scheduling: a simulation-optimization approach”, Production & Manufacturing Research 9(1), 281–298, https://doi.org/10.1080/21693277.2021.1978898 은 PM 시작창과 생산 시뮬레이션 최적화 접근을 제시한다. 두 연구의 목적함수는 F106의 첫 영향 시간 그 자체가 아니며 여기 산식은 축약 구현용이다.

### 2.4 신뢰성: 주기 변경 후 고장률을 어떻게 반영할까

고장 수명 $X$가 두 모수 Weibull을 따른다는 모델 가정 아래,

$$
S(z)=\exp[-(z/\eta)^\beta],\qquad
h(z)=\frac{\beta}{\eta}(z/\eta)^{\beta-1}.
$$

$\eta$는 척도(노출량 단위), $\beta$는 무차원 형상, $S$는 무고장 확률, $h$는 단위 노출량당 위험률. 현재 나이 $z$에서 다음 $\Delta z$ 동안 조건부 고장확률:

$$
P(X\le z+\Delta z\mid X>z)
=1-\exp[-((z+\Delta z)/\eta)^\beta+(z/\eta)^\beta].
$$

이는 $S(z+\Delta z)/S(z)$에서 유도된다. 정책 변경만으로 나이를 0으로 하지 않는다. 실제 교체가 완전 갱신이라면 정비 완료 후 $z=0$; 불완전 정비는 관측에 의해 보정된 잔여 나이 전이 $z^+=q z^-$ 등을 별도 후보로 둘 수 있으나 $q$의 TAKT 공정별 실측 근거는 not found. 작업 이력이 없는 센서 패턴을 물리 수명으로 확정하지 않는다. 공장 브리프의 소모품 형상 약 3은 내부 모델 설정이며 외부 실측 범위가 아니다.

출처: NIST/SEMATECH e-Handbook, Weibull 정의 https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; 모델 적합도 점검 https://www.itl.nist.gov/div898/handbook/eda/section3/eda33u.htm

완전갱신 단일 설비의 age replacement(고장 전이면 연령 $\theta$에 교체, 먼저 고장나면 즉시 교체) 장기 비용률:

$$
g(\theta)=\frac{C_f F(\theta)+C_p S(\theta)}{\int_0^\theta S(z)\,dz}.
$$

$C_f,C_p$는 각각 고장·계획 교체 비용[화폐/갱신], $F=1-S$. 분모는 예상 작동 노출량/시간이다. 이 식은 갱신 시간 자체를 제외한 가정이며 수리 중단까지 달력시간 분모로 포함하려면 예상 정비시간을 분모에 추가하고 목적함수에 정지손실을 일관되게 반영한다. 정책 변경 후 첫 작업의 지연은 이 장기평균식에서 나오지 않는다. 공유 정비 인력·선택 편향·복합 PM·유한 평가 창에 그대로 적용 불가.

Richard Barlow, Larry Hunter (1960), “Optimum Preventive Maintenance Policies”, Operations Research 8(1), 90–100, https://doi.org/10.1287/opre.8.1.90 ; R. Jiang, P. Ji (2002), “Age replacement policy: a multi-attribute value model”, Reliability Engineering & System Safety, https://doi.org/10.1016/S0951-8320(02)00021-2

### 2.5 활성 조건을 정책 상태기로 명시

다음 상태기는 AMS 적용 제안이다.

proposed → approved → pending_activation → active → first_affected_job → first_physical_change → outcome_observed.

별도 분기: rejected / already_locked / no_eligible_job / superseded / cancelled / censored / unsupported. 교대 증원은 근무 가능한 시작시각과 자격 확인이 활성조건이고, PM 변경은 규칙 버전 시행과 재계획 권한이 활성조건이다. 실제 채용·교육에 걸리는 시간 분포: not found. 공급사 출장·부품 도착시간에 대한 공정별 범위: not found. 현재 작업이 이미 승인·확정되어 해당 레버 변경을 허용하지 않는 경우 레버 활성은 가능해도 그 작업에는 적용 불가. 승인 작업의 취소/재계획을 허용하는 실제 정책은 별도 실험 팔로 분리한다. 기준 팔도 같은 업무 자격·안전 제약을 적용한다.

우선순위 조정은 별도 레버다. Rochak Langer, Jingshan Li, Stephan Biller, Qing Chang, Ningjian Huang, Guoxian Xiao (2010 권호, 온라인 2009), “Simulation study of a bottleneck-based dispatching policy for a maintenance workforce”, International Journal of Production Research, 1745–1763, https://doi.org/10.1080/00207540802555769 은 동적 병목 우선 배치와 FCFS의 생산량을 시뮬레이션 비교한다. N. Safaei, D. Banjevic, A. K. S. Jardine (2011), “Bi-objective workforce-constrained maintenance scheduling: a case study”, Journal of the Operational Research Society, 1005–1018, https://doi.org/10.1057/jors.2010.51 은 기술 인력, 정규/초과/외부 자원과 계획·고장 작업을 포함한 다목적 스케줄링을 연구한다. 특정 인력 정책이 보편적으로 우월하다는 결론은 내리지 않는다.

### 2.6 효과가 아직 나타나지 않은 관측과 경쟁 사건

정책 결정 i의 참 응답시간을 $T_i$, 추적 한계를 $C_i$라 두면 $\tilde T_i=\min(T_i,C_i)$, $\delta_i=\mathbf1(T_i\le C_i)$를 저장한다. 미관측 사건을 0 또는 관측 종료 시각의 실제 사건으로 기록하지 않는다. $C_i$는 기간 길이이며 본 설계에서 주 분석은 동일 $H$. 활성 실패·취소·자연종료가 이후 영향 작업을 영구히 막는다면 행정적 우측 검열과 구별한다. 자연 종료하더라도 나중에 동일 정책이 다른 작업에 영향을 줄 수 있다면 해당 정책 전체의 경쟁 사건으로 간주하지 않고 사건-대상별 분석을 별도로 한다.

독립/비정보성 검열 등의 가정하에서 Kaplan–Meier:

$$
\widehat S(t)=\prod_{t_m\le t}(1-d_m/n_m),\qquad
\widehat P(T\le t)=1-\widehat S(t)
$$

$d_m$은 시각 $t_m$의 관심 사건 수, $n_m$은 직전 위험집합 수. 제한평균 응답 대기시간 $\mathrm{RMST}(H)=\int_0^H\widehat S(u)du$ [h]를 쓰면 관측 구간에서 중앙값을 얻지 못하는 경우에도 추적 제한 내 대기를 나타낼 수 있다. 중앙값 도달 전 분석 종료라면 중앙값 not found/미도달이라고 표기한다.

경쟁 사건이 영구적으로 관심 사건을 막는 상황은 Aalen–Johansen 누적발생함수:

$$
\widehat F_k(t)=\sum_{t_m\le t}\widehat S_{\mathrm{all}}(t_m-)\frac{d_{km}}{n_m}.
$$

$k$는 최초 영향·취소·영구 미적용 등 경쟁 사건 종류, $d_{km}$은 해당 종류 수, $\widehat S_{\mathrm{all}}$은 모든 경쟁 사건을 고려한 사건 없는 생존확률. 처음부터 조절 불가로 확인된 레버는 적격성 분모에 구분하고 전체 추천 실패율에도 누락하지 않는다. 단, 경쟁 사건 이후도 정책을 적용할 수 있는 사례를 잘못 흡수시키면 안 된다. 동일 H로 완전 추적한 시뮬레이션은 단순 경험 누적발생률과 제한 평균도 직접 계산할 수 있다.

출처: E. L. Kaplan, Paul Meier (1958), “Nonparametric Estimation from Incomplete Observations”, Journal of the American Statistical Association 53(282), 457–481, https://doi.org/10.1080/01621459.1958.10501452 ; 원 논문 공개본 https://jhanley.biostat.mcgill.ca/bios601/SurvivalAnalysis/KaplanMeier1958.pdf ; Aalen–Johansen 추정식의 공개 학술 설명 https://pmc.ncbi.nlm.nih.gov/articles/PMC3339805/ 및 경쟁 위험 해설 https://pmc.ncbi.nlm.nih.gov/articles/PMC2410013/. 원 Aalen–Johansen(1978) 논문 전문 직접 검토: not found.

보정 단계에서 정확 관측 $t_j$와 우측 검열 $c_j$를 함께 사용한다. 밀도 $f$와 생존 $S$에 대해 $\mathcal L=\prod_{j:\delta_j=1}f(t_j)\prod_{j:\delta_j=0}S(c_j)$; 구간 검열이면 해당 항을 $F(u)-F(l)$로 치환한다. 이미 오래 진행 중인 작업의 서비스시간 모델에 새 작업과 동일한 평균을 쓰지 말고 관측 경과시간에 조건화한다. 예를 들어 진행 시간 a에서 잔여시간 R의 생존은 $P(R>r\mid X>a)=S(a+r)/S(a)$이다. 작업 시작/종료 시각만 있는 경우 순수 노동시간은 식별되지 않을 수 있다. NIST 신뢰성 MLE 공식: https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm

현장 자료에서는 지연이 커지는 날에 증원을 승인하는 역인과, 고장 심각도에 따른 배정, 교대·계절·생산량 변화가 혼입될 수 있다. 결정 시점 적격성과 추적을 일치시키고 정책별 시행 조건을 명시한다. 시간변동 교란이 있고 관측 공변량으로 충분히 조정 가능하다는 가정 아래 g-formula 또는 역확률 가중의 순차적 인과 분석을 고려할 수 있지만, 인력/정책 이력이 없으면 식별 불가. 이 보고서는 실제 현장 인과효과 추정을 수행하지 않았다. 근거: Hernán 등(2016), https://doi.org/10.1016/j.jclinepi.2016.04.014

## 3. (c) 수치 근거와 전이 조건

아래는 출판된 사례 또는 논문에 나온 예시값이다. 고정 정책 응답시간, 정비 작업 자체의 시간, 정비 간격, 장기 결과를 혼용하지 않는다. 특히 백분율의 분모는 각각 다르다.

| 자료·조건 | 보고 수치와 분모/단위 | TAKT에 옮길 수 있는 것과 없는 것 |
|---|---|---|
| Yao 등(2004), 반도체 PM 계획, 저자 설명 예시 | 달력 PM 주기 예시 7·14·30·90·180·360일; 14일 ±1일이면 경고/목표/지연 경계 13/14/15일; 사용량 예시 2,000 wafers ±10% | 달력과 사용량 기반 트리거·창 구조. 이 숫자는 예시이지 전체 팹 실측 범위, 인력 변화 응답시간 또는 추천 기본값이 아님. https://terpconnect.umd.edu/~marcus/docs/ieee-sm.pdf |
| Yao 등(2004), §V, ASAP 팹 DES, 실제 수행 PM 계획을 기준으로 1주 운영, 10회 반복, 11대 설비 | 전체 처리량 상대 증가 약 1.6% 초과; 개별 tool 1 +13.9%, 95% CI [2.2%,25.6%], 10/11 설비의 처리량 차이는 통계적으로 유의하지 않았음. 분모 기준 PM 계획 아래 처리 wafers 수 | 동일 계획창에서 기준과 비교하고 불확실성을 보인다. 장비별 성능을 보편화하지 않는다. 첫 영향시간은 not found. https://terpconnect.umd.edu/~marcus/docs/ieee-sm.pdf |
| Chang 등(2007), 5 stations, 2 buffers, 시뮬레이션 생성 고장 시퀀스 2개월, 저자 공개본 Experiments and results | RM 2명일 때 총 수리 대기 약 1,000분/2개월, 무대기 기준 대비 생산 손실 약 10%. RM 3명은 무대기 4명 기준보다 2개월간 40개 적게 생산. 거의 90% 사건은 2명으로 감당 가능; 10–15%는 동시 3명 이상 필요하다고 기술 | 큐와 인력의 비선형 손익, 고장 동시성 계측. 시뮬레이션 예시값으로 실제 팹의 작업당 분포가 아님. https://doi.org/10.1007/s10845-007-0027-7 ; https://www.researchgate.net/publication/225772121_Maintenance_staffing_management |
| Chang 등(2007), 같은 예시의 병목 우선순위 실험, 2명 | 우선순위로 다른 작업을 중단할 수 있다고 가정했을 때 기준 생산 손실 약 10%에서 약 5%로 완화(기준 생산량 대비 손실; 약 5%p 개선). | 비선점인 반도체 안전·정비 절차에는 그대로 옮길 수 없다. https://www.researchgate.net/publication/225772121_Maintenance_staffing_management |
| Lee, Morrison, Kalir(2021), 반도체 toolset 적용 결과, 저자 소속 대학 초록 | 평균 wafer lot cycle time 12% 감소로 보고. 분모 기존 평균 cycle time. 장비수·정확 시간창·시행 지연 상세는 전문 확인 불가: not found | 서로 다른 PM 주기의 공동 계획을 검토할 근거. 12%를 정비 작업 응답 단축률 또는 장비 다운타임 감소율로 쓰지 않는다. https://doi.org/10.1109/TSM.2020.3041789 ; https://cris.bgu.ac.il/en/publications/practical-queueing-models-for-preventive-maintenance-plan-optimiz-3/ |
| Mosley 등(1998), wafer fab DES | 제한 인력 및 스케줄 정책에 대한 민감도를 보고. 인력별 대기시간 표·결정 후 효과발현시간 수치 not found(원문 접근 제한) | backlog·납기·병목 상태를 입력에 넣는다. https://doi.org/10.1109/66.670182 |
| José A. Ramírez-Hernández, Jason Crabtree, Xiaodong Yao, Emmanuel Fernández, Michael C. Fu, M. Janakiram, Steven I. Marcus, M. O'Connor, N. Patel (2010), “Optimal Preventive Maintenance Scheduling in Semiconductor Manufacturing Systems: Software Tool and Simulation Case Studies”, IEEE Transactions on Semiconductor Manufacturing 23(3), 477–489 | 실제 산업 데이터 기반 전체 팹 모델 4가지 시뮬레이션 사례. 개선 상세 수치·변경 응답시간 not found(이번에 공개 서지/초록만 확인) | 현장 데이터 기반 팹 전체 검증 필요. https://doi.org/10.1109/TSM.2010.2051731 ; 미국 EPA 문헌 기록 https://hero.epa.gov/reference/2629715/ |

참고할 수 있는 타 산업 실측 연구: Grace Mukunzi, Emil Jansson, Carl-William Palmqvist (2024), “Factors influencing restoration time in railways”, Transportation Research Interdisciplinary Perspectives 28, 101268, 스웨덴 철도 장애 이력. 원 논문에 정비 응답/수리/복구의 분위수와 동시 사건 분석이 있지만, 2026년 정오표가 발행된 것을 확인했으며 수정 범위 전문을 확인하지 못했다. 따라서 원문 수치의 직접 전재를 보류한다(검증된 수정 수치 not found). 자료 자체는 요청 시 제공한다고 명시되어 있고 공개 즉시 다운로드와 다르다. https://doi.org/10.1016/j.trip.2024.101268 ; https://doi.org/10.1016/j.trip.2026.102038 ; https://portal.research.lu.se/en/publications/factors-influencing-restoration-time-in-railways/

### 3.1 전이 가능한 조건과 근거 공백

| 항목 | 판정 |
|---|---|
| 동일 정비 작업 유형·자격·교대 구조에서 조건부 서비스시간 분포를 다시 적합 | 방법은 확립; TAKT 실측 모수는 not found |
| 동일 규모·동시 고장부하·예약 정책에서 대기열 모델 적용 | 구조는 타당한 후보; 실제 대기시간은 해당 스냅샷과 독립 검증 필요 |
| 설비별 PM 주기 예시를 12공정 공통 숫자로 채택 | 근거 not found |
| 채용·자격교육·협력업체 호출·부품 조달 후 실제 활성까지의 표준 시간 | not found |
| 인력 증원 또는 PM 주기 변경 결정부터 첫 영향 작업까지의 범용 p50/p90 | not found |
| 변경 후 최적 수렴시간·장기 경제효과까지의 범용 시간 | not found |
| 사용량 계측 기준과 장비 가용률 상태 모델 | SEMI E10 및 Yao 등 참고 가능. 개별 공정의 성능계수는 별도 실측 필요 |

방법 전이는 작업 서비스분포, 기술 간 교차 훈련, 교대·휴게·선점·예약, 초기 backlog, 설비 수, 고장 동시성, 부품 공급, PM 트리거 단위, 복구 품질과 후속 생산 병목이 유사하거나 새로 보정될 때만 인정하자는 것이 본 연구의 권고이다. Chang의 5개 station 예시, Yao의 반도체 팹, Lee의 특정 toolset은 결과 변수가 서로 다르며 메타분석 가능한 동일 효과량이 아니다. 근거: https://doi.org/10.1007/s10845-007-0027-7 ; https://doi.org/10.1109/TSM.2004.831948 ; https://doi.org/10.1109/TSM.2020.3041789

## 4. (d) 공개 검증 자료 — 작업지시, 투입 인력 이력, 실제 교대표의 차이

### 4.1 가장 직접적인 공개 부분자료: NYC Parks AMPS

뉴욕시 Department of Parks and Recreation이 배포하는 작업지시/노동투입 테이블은 실제 행정 자료이며, 조인 키와 공개 다운로드 경로를 확인했다. 반도체 팹 자료는 아니다.

| 데이터 | 단위·연결·접근 조건 | 할 수 있는 검증 | 한계 |
|---|---|---|---|
| AMPS Work Orders | 작업지시당 1행, EVT_CODE PK, EVT_OBJECT 설비/자산 연결, 작업 요청·완료 날짜, EVT_TARGET 예정완료, EVT_FREQ/EVT_ISSTYPE 예방정비 주기 관련 필드. CSV/JSON/XML 공개 | 등록/완료 경과, 예정 대비 완료, 자산별 재발 및 backlog 후보 | 계획과 실제 시작의 의미 및 누락률 확인 필요. 최종 상태만으로 과거 승인/수정 이력을 복원할 수 없음 |
| AMPS Labor | 노동 투입 기록 1행, BOO_CODE PK, BOO_EVENT → EVT_CODE, BOO_DATE/BOO_ON/BOO_OFF/BOO_HOURS/BOO_TRADE 등. 포털 검색 메타데이터상 18열, 약 324만 행(갱신되는 값) | 작업별 투입 노동량·기술별 일별 노동 기록, 보정 처리 후 가능한 작업 시작시간 대리값 | 개인 ID 기반 전체 교대표, 유휴 인력, 교대 변경 정책, 채용·승인 시각, 생산 정지시간은 확인되지 않음. 투입 노동 기록은 가용 인력의 분모가 아님 |
| AMPS Transactions | 부품/자재 거래당 1행, TRA_TOENTITY=EVNT인 경우 TRA_TOCODE → EVT_CODE | 작업-자재 거래 연결 및 가능한 부품 흐름 대리 지표 | 실제 부품 요청·입고 대기 여부나 부품이 없던 전체 기간은 별도 기록이 필요 |

출처 및 다운로드:
- Work Orders 원 포털: https://data.cityofnewyork.us/Environment/Asset-Management-Parks-System-AMPS-Work-Orders/8sdw-8vja
- Work Orders 정부 카탈로그: https://catalog.data.gov/dataset/asset-management-parks-system-amps-work-orders
- Work Orders CSV: https://data.cityofnewyork.us/api/v3/views/8sdw-8vja/export.csv?accessType=DOWNLOAD
- Work Orders 열 정의: https://data.cityofnewyork.us/api/views/8sdw-8vja/columns.json
- Labor 원 포털: https://data.cityofnewyork.us/City-Government/Asset-Management-Parks-System-AMPS-Labor/xzj8-i3jk
- Labor 정부 카탈로그: https://catalog.data.gov/dataset/asset-management-parks-system-amps-labor
- Labor CSV: https://data.cityofnewyork.us/api/v3/views/xzj8-i3jk/export.csv?accessType=DOWNLOAD
- Labor 열 정의: https://data.cityofnewyork.us/api/views/xzj8-i3jk/columns.json
- Transactions 원 포털: https://data.cityofnewyork.us/City-Government/Asset-Management-Parks-System-AMPS-Transactions/gcys-vvnq
- 배포기관의 데이터 사전: https://docs.google.com/spreadsheets/d/1pDr-BUe4LS7DvATfbOnd8UrV6s77krJgzqdq_gVYWqc/edit?usp=sharing
- NYC Open Data 이용약관: https://data.cityofnewyork.us/stories/s/Terms-of-Use/k9k7-3cje/

접근 조건: 미국 정부 카탈로그의 accessLevel=public. NYC 자체 약관 및 배포기관 조건이 적용되며 완전성·정확성·적합성을 보증하지 않는다. 과거 버전 보존도 보장되지 않으므로 분석자가 다운로드 날짜, 스키마와 해시를 동결해야 한다. 별도 CC0/CC BY 명시 라이선스: not found. 전체 CSV 원자료를 이 대화에서 직접 다운로드·정제·통계 계산하지 않았으므로 데이터 품질·실제 결측률·날짜/시간 정밀도는 not found. 데이터 사전 링크는 공식 카탈로그에서 확인했으나 개별 필드 상세 의미의 전문 검증은 수행하지 않았다.

권장 공개 재현 절차:
1. 위 CSV를 날짜와 SHA-256을 포함해 고정하고 열 정의 버전을 기록한다. PK 중복·잘못된 시간순서·결측·정정 기록(BOO_CORRECTION 등)을 점검한다.
2. EVT_CODE와 BOO_EVENT를 문자열 또는 손실 없는 정수로 표준화하여 조인한다. 노동 기록을 작업 단위로 먼저 합산하고 one-to-many 조인 때문에 작업 수와 가동시간을 곱하지 않도록 한다.
3. 승인/작업 요청 시각, 목표 완료, 노동 기록 시각을 원래 의미에 맞게 파싱한다. 날짜만 있으면 분 단위가 아닌 날짜 단위/구간 검열로 기록한다. 노동 시작시각이 실제 정비 착수와 동일함을 검증하지 못하면 대리 지표라고 명기한다. 완료는 장비 복귀와 다르다.
4. 작업별 실제 노동시간은 합계, 경과시간은 시작·끝 차이, 중첩 노동은 개인/팀 ID로 검증될 때만 동시 인원으로 변환한다. 개인별 근무표가 없으면 노동량을 인력 수로 나눈 임의의 가용 용량을 만들지 않는다.
5. 데이터 시간순 분할: 앞 구간 보정, 뒤 구간 holdout, 가능하면 자산군 holdout. 이미 진행 중인 작업과 아직 완료되지 않은 작업을 남기며, 시점 당시 알려지지 않은 수정·결과를 입력에서 제외한다.
6. 이 자료로 작업 지연·노동량의 부분적 보정/검증은 가능하나 인력 변경의 반사실 효과와 생산 다운타임을 직접 검증하는 데는 불충분하다. 실제 교대표/정책 이벤트/설비 상태가 추가로 필요하다.

### 4.2 보완 자료 목록 및 검증 수준

| 자료(공식/저자) | 제공 정보와 이용조건 | 검증에 쓸 범위·결손 |
|---|---|---|
| NYC DEP Work Order Management Module | 작업지시 키, 등록·시작·완료 timestamp, 서비스 요청 연결. NYC 공개 약관 적용. https://data.cityofnewyork.us/Environment/Work-Order-Management-Module/4fvw-nn9c | 대기/수행 경과의 timestamp 파싱 및 검열 로직. 배정 인력/교대, 생산 상태, 정책 이력은 not found |
| SMT2020 — Denny Kopp, Michael Hassoun, Adar Kalir, Lars Mönch (2020), IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531 | 공개 팹 시뮬레이션 테스트베드 4개 모델, 일반 Excel 모델/AutoSched AP 데이터와 설명. https://doi.org/10.1109/TSM.2020.3001933 ; https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; 저자 논문 §VI https://www.researchgate.net/publication/342136212_SMT2020-A_Semiconductor_Manufacturing_Testbed ; 배포 경로 https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation | 반도체 생산 흐름·PM/고장 모델의 구조 시험. 배포 경로 직접 접근 실패; 라이선스 전문·파일 내용 직접 검증 not found. 공개 테스트베드는 실제 개별 technician roster나 정책 전후 실측 이력이 아님 |
| Alessandro Berti (2026), State-Aware Object-Centric Process Mining: Two Synthetic OCEL 2.0 Evaluation Logs, Zenodo | 저자 메타데이터에 Machine, WorkOrder, MaintenanceTeam, Shift, 정비 요청·dispatch·repair·restart 등이 포함된 제조 합성 로그. 제조 프로필 450일, 8대, telemetry 2h cadence. https://zenodo.org/records/22140119 | 객체/이벤트 조인과 상태기계 테스트 후보. 합성 데이터임. 레코드 페이지 직접 열기 실패; 정확 라이선스·다운로드 가능 상태·개별 교대 필드 및 정책 변경 이벤트 내용 not found. 실측 효과 보정에는 사용하지 않음 |
| Gabriel Augusto David, Paulo Monteiro de Carvalho Monson, Cristiano Soares Junior (2026), Industrial Production Time-Series Dataset from a Beverage Bottling Line, Zenodo | 2022-07~2023-02 시간별/일별 운영, 정지 사건별 start/end/duration, CC BY 4.0으로 기술됨. https://zenodo.org/records/18146866 ; https://doi.org/10.5281/zenodo.18146866 | 실제 정지시간 적분/집계 부분 검증 후보. 정비 작업지시/인력표/개입 이력 없음. 원자료 파일 다운로드와 수치 분석 미실행 |
| Mukunzi 등(2024), 스웨덴 철도 | 실제 장애·복구 기록; 원 논문에 자료 요청 제공 명시. https://doi.org/10.1016/j.trip.2024.101268 ; 2026 정오표 https://doi.org/10.1016/j.trip.2026.102038 | 즉시 공개 데이터셋이 아니며 교대별 가용 인원·정책 로그 결합은 not found. 수치 보정에 사용하지 않음 |

**완전 요건의 공개 자료: not found.** 작업지시 timestamp, 작업 투입 노동이력, 가용·유휴 인력을 포함한 실제 교대표와 시간별 자격, 시행 전후 정책 버전, 생산 정지 상태, 생산·비용을 동일 ID/시간축으로 연결할 수 있는 공개 반도체 데이터는 이번 검색에서 확인하지 못했다. AMPS는 부분 자료의 최선 후보이지만 완전 데이터인 것처럼 표기하지 않는다. 내부 TAKT 이벤트 계측과 현장 파트너 익명 자료가 필요하다.

## 5. (e) 재현 가능한 비교 — 설계, 합성 단위시험, 독립 holdout

### 5.1 비교 팔과 계산 원칙

기준판 B: 결정 당시 실제 활성 상태 그대로. 시험판 S: 한 기술 풀의 실제 교대 용량만 변경. 시험판 P: 특정 PM 주기만 변경하고 교대표는 유지. 일회성 즉시 정비 O: 정답 설비를 알려주는 진단용 oracle 팔(실제 운영 정책과 구분). A0: 조절 불가 또는 무효 변경을 넣는 음성 대조. 조합 효과는 S/P 단독 검증 후 별도 팔.

스냅샷에는 미완료 작업, 남은 작업량, 이미 예약된 작업, 승인 상태, 정비 직후 age, 생산/WIP, 인력 자격과 예약, 부품, RNG 상태, 정책 버전을 모두 포함한다. 정책의 결과를 보정에 재사용하지 않는다. 결정 당시 상태에서 미래 도착과 서비스시간은 현재 정보로 예측 또는 동일 외생 난수로 샘플링한다. 동일 시드 번호만 지정해도 난수 소비 순서가 정책별로 바뀌면 대응이 깨질 수 있으므로 난수 키를 (equipment_id, fault_mode, renewal_index, random_variable) 등 안정된 논리 키로 분리한다. 내생 고장은 동일 난수 하에서도 시각이 다르게 발생할 수 있으며 실패 시각 자체를 강제로 동일하게 만들지 않는다.

근거: Paul Glasserman, David D. Yao (1992), “Some Guidelines and Guarantees for Common Random Numbers”, Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 ; 저자 원문 https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf. 공통난수는 분산 감소를 보장하지 않는 모든 경우가 아니라 공분산과 모형 구조에 의존한다.

### 5.2 성과: 시간과 누적 정지를 분리한 공동 지표

정책 a, 설비 i, 다운 상태 지시변수 $U_i^a(t)\in\{0,1\}$에 대하여

$$
D^a(H)=\sum_{i\in \mathcal E}\int_{t_d}^{t_d+H} U_i^a(t)\,dt
$$

단위는 equipment-hour(설비·시간) 또는 equipment-minute. 동일 설비의 중첩 다운 원인을 중복 계상하지 않는다. 계획 정지와 비계획 정지를 따로 보고하되 총정지는 상태의 합집합을 사용한다. 추적 종료까지 미복구이면 그 시점까지 모두 누적한다. 틱 방식이라면 tick 길이 $\Delta t$를 명시하여 $\Delta t\sum_{i,k}U_i^a(k)$로 계산한다. 운영 가능한 예정시간 집합 $\mathcal T_i$가 있으면 가동률 분모는 $\sum_i|\mathcal T_i\cap[t_d,t_d+H)|$ [equipment-hour]로 두고, 분자 역시 해당 구간의 정지만 집계한다. 별도로 전체 달력 정지와 생산 요구 구간 정지를 보고한다. 이는 SEMI E10 개념에서 영감을 받은 본 연구 metric이며 현행 규범 공식과 동일하다고 주장하지 않는다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization

쌍 시드 i의 절감 $\Delta D_i=D_i^0-D_i^1$, 양수이면 정지 절감. 평균 $\overline{\Delta D}=n^{-1}\sum_i\Delta D_i$, 상대값은 $100(\sum_i D_i^0-\sum_i D_i^1)/\sum_iD_i^0$ (%)로 정의하고 기준 합이 0이면 상대값 미정의. 설비군 전체와 대상 설비군을 각각 출력한다.

첫 영향 시각의 지표: $P(T_{\mathrm{first}}\le H)$, $H$ 내 관측 사건 수/전체 적격 결정 수, 최초 영향 시각 p50/p90(도달할 때만), 제한평균 대기, 미활성·취소·영구 미적용 빈도. 단일 결정의 기준과 변경 각각의 작업 대기 $W_j$ 및 실제 복구 $u_j$ 차이도 진단용으로 기록한다.

부가 경제 장부(본 연구 제안):

$$
\Delta C(H)=C^0(H)-C^1(H),
$$

각 팔 비용에 정비 인시/초과근무, 부품·교체, 생산 정지 손실, 관련 수율·WIP·출하 손실을 원래 회계 규칙에 맞게 포함한다. 정지손실과 동일 손실을 이중 계산하지 않는다. 종료 시 미완료 작업 수와 남은 노동량은 종단 상태로 반드시 표시한다. 유한 H에서 절감이 양수라도 이후 예정 정비가 뒤로 밀렸는지 확인한다. 주기 연장 팔의 경우 특히 같은 H의 보상 왜곡을 점검하고 더 긴 보조 H 또는 사전 확정 종단 평가를 쓴다. 현장 비용 계수는 not found.

### 5.3 고정된 합성 검증 사례 A(개발용)와 B(holdout)

아래는 보고서에서 정의한 가상의 분 단위 입력이다. 실측 범위가 아니다. 각 작업은 서로 다른 설비이며 작업완료 즉시 복구, 기술 동일, 정비공 1명이 작업 하나를 처리, 비선점, 이동시간 0, 새로운 고장 입력은 고정, 모든 CM은 고장 발생부터 정지 상태. PM은 실제 수행기간에만 다운. 구간 [0,60)분을 평가한다.

**A: 개발 사례.** t=0에 A 작업이 이미 진행 중, 잔여 20분. B 고장은 0분, 작업 10분. C 고장은 10분, 작업 20분. 기준 1명, 변경은 추가 1명이 15분에 활성. FCFS.

| 작업 | 기준 실행 [시작,끝) min | 변경 실행 [시작,끝) min | 기준/변경 다운타임 equipment-min |
|---|---|---|---|
| A | [0,20) | [0,20) | 20 / 20 |
| B | [20,30) | [15,25) | 30 / 25 |
| C | [30,50) | [20,40) | 40 / 30 |
| 합 | | | 90 / 75 |

첫 영향 15분(B 착수), 누적 절감 15 equipment-min. 단순히 승인 즉시 영향 0분이라고 예측하는 기준 추정기는 오답이다.

**B: holdout 사례.** 모델과 비교 규칙을 A에서 정의한 다음, B의 정답을 모수 조정에 사용하지 않는 독립 사례로 봉인한다. 이 보고서는 실험 설계 및 검증용 기대값을 함께 제공하는 것이므로 실제 블라인드 평가를 수행한 것은 아니다. t=0에 A 잔여 30분, 기존 인력의 잠긴 PM P가 [30,40)분, B 고장은 t=5·부품 가용 t=22·작업 12분·높은 우선순위, C 고장은 t=15·즉시 적격·작업 15분. 추가 인력은 t=20 활성. 기존 인력은 잠긴 PM을 반드시 수행하며 다른 작업을 끼워 넣지 않는다. 적격 작업 중 높은 우선순위부터 선택한다.

| 작업 | 기준 실행 [시작,끝) min | 변경 실행 [시작,끝) min | 60분 내 다운타임 기준/변경 equipment-min |
|---|---|---|---|
| A | [0,30) | [0,30) | 30 / 30 |
| P | [30,40) | [30,40) | 10 / 10 |
| B | [40,52) | [35,47) | 47 / 42 |
| C | [52,67) | [20,35) | 45 / 20 |
| 합 | | | 132 / 102 |

첫 영향 20분(C 착수); 60분까지 누적 절감 30 equipment-min. 기준 C가 추적 종료까지 미완료여도 45분 정지를 이미 부담한다. 변경 팔에서 B는 우선순위가 높지만 20분에는 부품이 없어서 C를 선점하지 못한다. 22분이 지나도 비선점이므로 35분까지 기다린다. 인력 효과가 활성 시각보다 앞서 관측되면 오류다.

다음 순수 Python 코드는 A/B의 단일기술, 분 단위 비선점 스케줄을 재현하는 독립 시험이다. 패키지 의존성 없음. 실제 제품 실행 결과를 주장하지 않는다. A/B는 이 코드와 입력·위 손계산으로 검증 가능하다.

~~~python
def schedule(case, changed):
    # id: (failure/release, ready, duration, priority)
    if case == "A":
        jobs = {"B": (0, 0, 10, 1), "C": (10, 10, 20, 1)}
        fixed = {"A": (0, 20)}
        extra, lock = 15, None
    else:
        jobs = {"B": (5, 22, 12, 0), "C": (15, 15, 15, 1)}
        fixed = {"A": (0, 30), "P": (30, 40)}
        extra, lock = 20, (30, 40)
    done = dict(fixed)
    pending = set(jobs)
    busy = [fixed["A"][1], extra if changed else 10**9]
    for t in range(100):
        for worker in (0, 1):
            if busy[worker] > t:
                continue
            if worker == 0 and lock and lock[0] <= t < lock[1]:
                busy[0] = lock[1]
                continue
            ready = [j for j in pending if jobs[j][1] <= t]
            if worker == 0 and lock and t < lock[0]:
                ready = [j for j in ready if t + jobs[j][2] <= lock[0]]
            if ready:
                j = min(ready, key=lambda j:(jobs[j][3], jobs[j][0], j))
                end = t + jobs[j][2]
                done[j] = (t, end)
                pending.remove(j)
                busy[worker] = end
    assert not pending
    down = 0
    for j,(start,end) in done.items():
        onset = jobs[j][0] if j in jobs else start
        down += max(0, min(60,end)-max(0,onset))
    return done, down

def compare(case):
    base, d0 = schedule(case, False)
    alt, d1 = schedule(case, True)
    first = min((min(base[j][0],alt[j][0])
                 for j in base if base[j][0] != alt[j][0]),
                default=float("inf"))
    return first, d0, d1, d0-d1

assert compare("A") == (15, 90, 75, 15)
assert compare("B") == (20, 132, 102, 30)
print(compare("A"), compare("B"))
~~~

코드의 모형 한계: 고정 예약 P는 별도 기록되고 해당 인력은 시간창에 비가용 처리된다. 이 단위시험에서는 완전히 같은 작업 집합·작업시간을 비교하기 때문에 시작시각 차이만 사용한다. 운영 엔진에서는 작업 취소/추가/기술/인력 구성 변화도 1.3의 정의에 따라 처리해야 한다. 분 단위 격자는 이 사례의 모든 입력이 정수 분이라는 가정에서 충분하다. 실제 TAKT tick 및 동시 이벤트 순서는 제품 계약을 따른다.

### 5.4 PM 주기 반사실 단위시험(별도 합성 입력)

시간 단위 h. t=0 현재 사용 연령 8h, 새 규칙 활성 t=1h, 이전 PM 기준 12h, 새 주기 10h, 허용창 폭 0, 인력·부품·안전조건 모두 만족한다고 둔다. 사용연령은 가동 중 시간당 1h 증가, 다운 시 정지한다. 현재 부품의 잠재 고장 연령은 11h(평가용 고정 정답), 갱신 후 양 팔 공통 다음 수명은 20h. PM 0.5h, CM 1.5h, 완전 갱신. 관측 H=6h.

| 항목 | 기준 | 변경 |
|---|---|---|
| 기존 부품 PM 트리거 | 연령 12h에 예정이나 먼저 고장 | t=2h(연령 10h) 도달 |
| 실행 | t=3–4.5h CM, 그때 연령 초기화 및 이전 PM 취소 | t=2–2.5h PM, 연령 초기화 |
| H 내 총 정지 | 1.5 equipment-h | 0.5 equipment-h |
| 최초 실행 차이 | 공통 원점에서 2h | 첫 영향 작업은 변경 팔 PM |

절감 1 equipment-h. 주기 2h 감소를 응답시간 감소 2h라고 일반화하지 않는다. 이 예시는 초기 연령과 활성·임계·고장 관계를 검증하는 물리 정합성 시험이다. 실제 고장 연령은 사전에 AMS에 제공하지 않으며 정책 평가 때의 확률적 진실/난수에만 사용한다. 추가 음성 사례: 새 정책 활성 후 H 내 어느 작업도 적격하지 않으면 T_first 우측 검열, D 차이 0이어야 한다. 이미 승인 PM 잠금에 걸린 작업은 주기 변경으로 임의 취소되면 실패로 판정한다.

### 5.5 실제 TAKT 독립 검증 계획 및 통계 판정

1. 무작위 분할보다 먼저 동일 주입 사건/설비/시드의 누수를 금지한다. 기존 62 pinned moments와 81 평가 가능 사건의 분모를 유지하고, 전체 새 스냅샷·시드 중 보정/튜닝용과 독립 holdout을 사전에 지정한다. 설비 유형 holdout과 시간 블록 holdout을 별도로 둔다. 실제 분할 ID·표본 수·허용오차는 repository의 평가 계약과 현장 요구를 확인하기 전 확정하지 않는다(not found).
2. 각 결정에서 고정 지연(단순 0 또는 보정 세트의 중앙값), 정상 큐, 상태 초기화 DES를 비교한다. 모든 모형이 같은 관측 정보로 예측해야 한다. 축약 모형의 전향 예측을 전체 시뮬레이션 결과와 먼저 비교한다. 실제 현장 검증은 추가로 필요하다.
3. 기본 비교는 one-lever-at-a-time과 current-enabled baseline. 동시 고장, 교대 변경, 부품 결품, 잠긴 작업, PM 당겨짐/밀림, 선점 금지, 이미 회복한 사건을 각각 strata로 표시한다. 정확 설비를 알고 있는 oracle 팔을 따로 두어 목표 선정의 실패와 정비 정책의 실패를 분리한다.
4. 추적 H는 작업창/교대/목적에 맞게 사전에 정하고, 동일 결정에 대해 모든 팔 동일하게 적용한다. 짧은 H는 조기 반응, 긴 H는 이후 PM 주기와 종단 backlog를 확인한다. H 내 누적 정지와 H 시점 미완료를 같이 기록한다. 실제 공장 기준 H 수치: not found.
5. 최초 영향 예측은 동일 H에서 Brier score 또는 시점별 이벤트 발생률 보정으로 평가한다. 완전 H 추적이면 $BS(H)=n^{-1}\sum_i(\hat p_i(H)-y_i(H))^2$, $y_i=\mathbf1(T_i\le H)$, $\hat p_i$는 사전 확률. H 이전 독립 검열이 있으면 IPCW 등 검열 보정 또는 고정 H 완전 표본 설계를 사용한다. 실제 event-time MAE는 관측된 사건만의 조건부 보조 지표이며, 검열 포함 제한시간 오차 $|\min(\hat T_i,H)-\min(T_i,H)|$는 H까지 완전 관측된 경우에 한해 보완한다.
6. 정지시간 절감의 시드별 예측 오차 $e_i=\widehat{\Delta D_i}-\Delta D_i^{full}$, $MAE=n^{-1}\sum_i|e_i|$, 편향 $\bar e$를 보고한다. 단위 equipment-hour. 쌍의 평균 효과 신뢰구간은 독립 쌍·충분한 정규 근사 조건에서 $\overline{\Delta D}\pm t_{n-1,0.975}s_{\Delta D}/\sqrt n$ (95%는 분석 제안). 반복 관측이 시드/판에 군집하면 해당 단위로 묶어 재표집하고, 작은 표본은 불확실성을 그대로 남긴다.
7. 현실적인 운영 검증에서 총정지 절감만 아니라 경제조항·수율·처리량·비용을 동시에 비교한다. 기준 정책 아래에서 예측된 작업 착수와 실제 작업 착수의 오차도 별도로 측정하고, 시뮬레이터의 정책 비교 능력과 현장 예측 정확도를 혼동하지 않는다.

통계·검증의 근거: R. G. Sargent (2013), “Verification and validation of simulation models”, Journal of Simulation 7(1), 12–24, https://doi.org/10.1057/jos.2012.20 ; O. Balci, R. G. Sargent (1984), “Validation of Simulation Models via Simultaneous Confidence Intervals”, American Journal of Mathematical and Management Sciences 4(3–4), 375–406, https://doi.org/10.1080/01966324.1984.10737151 ; Glasserman & Yao(1992), https://doi.org/10.1287/mnsc.38.6.884 ; Hernán 등(2016), https://doi.org/10.1016/j.jclinepi.2016.04.014. Brier score의 제시 산식은 완전 이진 결과에 대한 평균 제곱오차로 정의한 평가 계약이다. 허용오차의 산업 표준 수치: not found.

### 5.6 어떤 결과가 제안 모델을 반증하는가

- 하드 반증: 음성 대조에서 비활성·적격 작업 없음에도 최초 착수 효과가 발생; 인력/부품 가용 전에 작업 시작; 확정 PM 또는 비선점 제약 위반; 미완료 설비의 종료 전 정지시간 누락; A/B/PM 단위시험 불일치. 하나라도 발생하면 엔진을 채택하지 않는다.
- 예측 반증: 블라인드 holdout에서 고정 지연 또는 정상 큐 기준보다 상태 초기화 큐가 응답 발생 보정과 누적 정지 예측에서 사전 판정 계약상 개선되지 않거나, 예측구간이 반복적으로 벗어남. 신뢰구간을 보고하며 데이터가 부족하면 불확실 판정으로 유지한다.
- 효과 반증: 정비 변경의 예상 정지 절감이 양수인데 실제 전체 시뮬레이션의 충분히 정밀한 paired 결과가 반대 방향이며, 사전 조건·난수 동기화·계측이 정상이라면 해당 레버의 효과 모형을 기각/재보정한다.
- 전이 반증: 특정 공정 또는 교대에서만 편향이 크다면 해당 계수를 전체 12공정으로 승격하지 않는다.
- 경제적 실패: 물리적으로 해소돼도 전체 경제조항을 만족하지 않으면 비용 최적 정책으로 채택하지 않는다. 다만 효과발현시간 모형의 정확도 실패와는 분리한다.

이 기준들은 본 연구의 제안 판정 계약이다. 기존 AMS의 전 시드 경제조항은 사용자 프로젝트 규칙이므로 유지하되, 개선 효과와 추정기의 정확도를 서로 다른 판정 열에 남긴다.

## 6. 구현 제안 — AMS의 계산 예산 안에서 적용

지금 평가 후보 하나에 약 79초가 걸리는 것은 내부 관측이며 물리적 응답 지연의 단위가 아니다. 제안은 물리 시뮬레이션 반복을 늘리기 전에 가벼운 정비 큐를 별도 실행하여 후보를 사전 판별하는 것이다.

(1) 운영 상태 식별/PCA/원인 순위 단계는 기존 기능 유지. (2) 원인-설비-레버 연결에서 변경 가능 여부를 확인. (3) 현재 스냅샷으로 activation/eligibility를 계산하고 실행 불가를 이유 코드와 함께 반환. (4) 예상 backlog·작업창·서비스시간 분포를 반영한 축약 이벤트 큐를 기준과 변경에 실행. (5) 첫 영향 시각 분포, 정지 절감, 불확실성·비용을 비교하여 전체 물리 평가 후보를 정한다. (6) 선택된 후보를 기준과 동일 시드로 전체 시뮬레이션 평가. (7) 최초 영향부터 물리 해소·경제 조항 결과까지 기록.

기본 응답 스키마(제안):
- decision_id, lever_id, policy_old/new, snapshot_hash, t_decision, time_unit, H, eligible, activation_status, activation_at, blockers[]
- first_affected_job_id, event_type, first_effect_time, observed_flag, censor_reason, P_effect_by_H, p50/p90 또는 null(미도달)
- downtime_baseline, downtime_policy, saved_downtime, terminal_open_jobs, terminal_remaining_labor, incremental_cost, prediction_uncertainty, evidence_level
- estimated_from_observable_state, model_version, calibration_dataset_hash, heldout_result_ref, full_sim_verdict

이 구조는 고장 목표 선정과 정비 레버 유효성을 별개의 오류로 만든다. top-N 고정값을 하드코딩하지 말고 인력·시간창·예상 효과/불확실성 및 전체 계산 예산에 따라 후보 평가를 선택한다. 불확실성이 높은 후보를 조용히 제거해 성공률을 부풀리지 않도록 제외 사유와 분모를 남긴다. 예산 내 실제 축약 큐 속도, full simulator와의 예측오차, 새 정책에 따른 AMS 해결율 향상은 모두 not found: 구현 후 독립 실험 필요.

## 7. 조사 한계와 근거 등급

- 확립된 수학: 조건부 대기행렬, 갱신이론·Weibull, 검열을 고려한 생존 추정, 공통난수 쌍 비교의 분산식. 이는 가정 하에서의 결과이지 TAKT 보정 완료를 뜻하지 않는다.
- 반도체 분야에서 보고된 운영 방식: PM 주기와 시간창을 별도로 관리, 기술 인력·생산 WIP·부품/설비 제약을 고려. 수치의 보편성은 주장하지 않는다.
- 경험적/모델 의존: 어느 인력 수준과 우선순위가 유리한지, PM 병합의 이익과 변동성, 실제 현장의 효과 발현시각. 문헌 사례마다 목적·설비·자원조건이 달라 수치 일반화가 불가하다.
- 문헌 접근 한계: Yao 저자 PDF 텍스트와 Chang 저자 공개 원문, 표준 공식 초록, NYC 정부 카탈로그, NIST 웹 본문을 읽었다. Yao PDF의 페이지 스크린샷 요청은 캐시 오류로 실패해 표는 텍스트 추출로 확인했다. Mosley IEEE 원문 및 일부 논문의 전문은 접근 제한/캐시 오류로 확인하지 못해 초록 수준으로만 표시했다. 원자료 다운로드·통계 분석 및 실제 TAKT 코드 실행은 하지 않았다. 합성 사례는 수식/손계산과 재현 코드이며 외부 실측 검증으로 승격하지 않는다.
- 조사에서 확인하지 못한 항목은 not found라고 표기했다. 이는 세상에 자료가 존재하지 않는다는 증명은 아니다. 제안된 최초 영향 정의, 추적 H 설계, 예약의 비선점 기본값, 합성 사례 숫자는 사용자가 정한 외부 표준이 아니라 이 보고서가 명시한 설계 선택이다.

## 8. 최종 권고 → 출처 URL

| TAKT/AMS 권고 | 지원 근거 URL |
|---|---|
| 정비 요청·가용·실착수·정비종료·복구 및 정책 활성 시각을 분리 계측 | https://www.iso.org/standard/64076.html ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://doi.org/10.1016/j.aei.2016.11.004 |
| 현재 backlog·교대표·확정 작업을 포함하는 정비 큐에서 최초 영향 지연 추정 | https://doi.org/10.1007/s10845-007-0027-7 ; https://doi.org/10.1109/66.670182 ; https://doi.org/10.1111/j.1937-5956.2007.tb00164.x |
| PM 주기(달력/사용량)와 실제 실행창을 분리; 완전/불완전 갱신을 명시 | https://terpconnect.umd.edu/~marcus/docs/ieee-sm.pdf ; https://doi.org/10.1109/TSM.2020.3041789 ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm |
| 미발현·검열·경쟁 사건을 별도 기록하고 H 내 발생확률/제한 평균 보고 | https://doi.org/10.1080/01621459.1958.10501452 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3339805/ ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm |
| 기준 활성 정책과 동일 스냅샷·시드 쌍으로 최초 영향과 누적 정지 비교 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1016/j.jclinepi.2016.04.014 ; https://doi.org/10.1057/jos.2012.20 |
| 공개 작업지시/노동투입 자료로 부분 검증하고 전체 교대·정책 이력은 별도 수집 | https://catalog.data.gov/dataset/asset-management-parks-system-amps-work-orders ; https://catalog.data.gov/dataset/asset-management-parks-system-amps-labor ; https://data.cityofnewyork.us/stories/s/Terms-of-Use/k9k7-3cje/ |
| 팹 테스트베드 및 독립 holdout으로 큐 근사의 오류·반증 기준 검증, 실제 계수는 별도 측정 | https://doi.org/10.1109/TSM.2020.3001933 ; https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1080/01966324.1984.10737151 |
