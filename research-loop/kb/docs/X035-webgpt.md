---
id: X035-webgpt
question_id: X035
domain: factory-sim
source: webgpt
title: 교대근무 피로와 작업 오류
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #12 — 잔업으로 늘어난 가용 인력이 품질과 안전에 미치는 역효과까지 반영할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X035 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X035 연구 보고서 — 공장 시뮬레이터의 작업자 피로, 작업 노출, 오류 위험과 인력 배치

**조사일:** 2026-11-28  
**대상:** TAKT 공장 시뮬레이션 / AMS 분석 및 레버 추천  
**방식:** 일반 채팅에서 공개 웹 검색, 원저 논문·저자 초록·공식 기관 지침·공개 소프트웨어 문서 확인. Deep Research 미사용.  
**판정:** 구조 채택 권고 / 공정별 수치 채택 보류 / 외부 검증 전 실제 작업자 평가·자동 인사결정 금지.

## 0. 요약 및 연구 결론

작업자를 동일한 처리량을 내는 자원으로 고정하지 말고, **자격과 가용성이 있는 작업자 자원 + 근무표에 의해 변하는 작업부담 및 회복 기회 상태 + 작업 종류별 처리시간 분포·오류 확률 + 비용·안전 제약**으로 모델링한다. 피로 하나를 모든 설비의 생산속도에 곱하는 방식은 채택하지 않는다. NIOSH가 지적하는 피로 영향은 반응시간, 주의력, 단기 기억, 판단력 등 서로 다른 결과를 포함하며, 제조업 연구 역시 물리적 피로와 품질의 관계가 공정 설계 및 작업 조건에 따라 달라질 수 있음을 보여준다. 근거: https://www.cdc.gov/niosh/fatigue/about/ ; Yung, Kolus, Wells, Neumann (2020), Applied Ergonomics 82, 102919, https://doi.org/10.1016/j.apergo.2019.102919 .

핵심은 다음 다섯 가지다.

1. 교대 시작·종료, 실제 휴게, 작업 투입, 이전 근무 종료부터의 시간, 연속 교대, 인력수 및 자격을 관측 입력으로 삼는다. 개인의 실제 수면, 질환, 가정생활, 생체정보는 추론하지 않는다. 근무표의 회복 기회는 실제 회복의 관측값이 아니다.
2. 짧은 작업 중 부담과 교대 간 누적 부담을 분리하고, 물리적·인지적 작업 특성 및 시간대를 반영한다. 최소 모델은 일정 구간마다 닫힌형 해를 갖는 저차원 상태 갱신식이다. 생리적 수면압력 모형 및 근육 피로 모형은 연구용 비교 기준으로 분리한다.
3. 오류율은 작업 기회당, 상해는 위험 노출시간당, 생산성은 실제 생산량/투입시간으로 별도 계측한다. 외부 연구의 RR, OR, HR, 환자일당 오류율, PVT 지표를 서로 바꿔 쓰지 않는다.
4. 동일한 투입 작업량·제품구성·설비 조건을 사용한 인력배치 비교와 미사용 교대 검증을 별도로 한다. 사람을 덜 배치해 오류 관측 기회가 줄어든 경우를 개선으로 세지 않는다.
5. AMS가 추천할 수 있는 것은 휴게 보호, 교대 재배치, 자격 있는 대체 인력, 업무량 분산, 인수인계 보강 등 운영 변경이다. '누가 피곤하다'는 개인 단정이 아니다.

교대 및 휴게를 운영 설계의 변수로 두라는 근거는 OSHA 예방 지침 https://www.osha.gov/worker-fatigue/prevention , Folkard & Tucker (2003), Occupational Medicine 53:95–101, https://doi.org/10.1093/occmed/kqg047 에 있다. 단, 아래 상태식·스케줄러 구조·판정 계약은 TAKT에 대한 설계 제안이며 이미 검증된 반도체 인체 모형이라고 주장하지 않는다.

**not found:** 공개된 반도체 12개 공정별 교대·휴게·오류 기회·정확한 작업 시간·품질 결과를 함께 가진 원시 자료, 이를 이용해 독립 검증을 마친 범용 반도체 작업자 피로-오류 코드, 모든 작업자·공정에 적용할 수 있는 피로 계수와 생산성 감소율. 따라서 외부 수치로 게임을 실험적으로 구동할 수는 있어도, 검증된 현장 예측이라고 표시할 수 없다.

## 1. 조사 경계와 기존 시스템의 문제

### 1.1 프로젝트 전제 (내부 잠정 계측, 문헌 수치 아님)

사용자 제공 문맥 및 01-FACTORY-SIM-BRIEF.md (2026-11-28)에 따르면, 전공정 6단계(clean, resist coat, DUV exposure, develop, plasma etch, post-etch metrology)와 후공정 6단계(dicing, die attach, wire bonding, molding, final electrical test, mark & pack)가 있다. AMS는 가동상태 식별, 정보 구간, 패턴 구분, PCA 대표 센서, 순위, 원인 군집(fishbone), 확률나무, 관리 경로와 레버 추천으로 이어진다.

| 기존 AMS 항목 | 잠정 계측 |
|---|---:|
| 고정된 판단 시점 | 62 |
| 평가 가능한 이벤트 | 81 |
| 감지 | 59/65 |
| 올바른 설비 | 14/71 (복수 허용 42/71) |
| 올바른 원인 | 8/71 |
| 연결된 레버 | 7/71 |
| 실제 해결 | 0/81 |
| 정답 설비 직접 정비의 물리적 성공 | 5/5 |
| 최상위 의심 설비가 정답 | 16/92 |
| what-if 1회 | 약 79초, 120초 예산 |

분모가 서로 다르므로 단일 연속 확률처럼 곱하지 않는다. 이 연구는 위 성과가 피로 모형으로 얼마나 개선되는지 검증한 것이 아니다. 특히 사람 이동·유출·차량 사건이 짧게 자연 종료한다는 관측은 피로에 따른 작업 오류와 다른 문제다. 소모품 레버 부재 및 설비 조준 문제도 그대로 남는다. 출처: 사용자 제공 문맥 및 프로젝트 내부 브리프(공개 URL 없음).

### 1.2 무엇을 피로로 볼 것인가

피로는 여기서 개인 질환이 아니라 **작업 조건에서의 수행 저하 위험**을 표현하기 위한 모델링 대상이다. 수면 부족과 생체리듬뿐 아니라 물리적·정신적 작업 요구와 열 환경도 고려 대상이다. 주의·반응·판단 저하와 근력 저하는 같은 측정량이 아니다. NIOSH 공식 설명: https://www.cdc.gov/niosh/fatigue/about/ .

| 구분 | 대표 관측/입력 | 모델 출력 | 의도적 제외 |
|---|---|---|---|
| 교대 관련 부담 | 교대시각, 근무길이, 연속 근무일, 교대 간 간격 | 근무표 시나리오 부담 | 개인의 실제 수면시간 추정 |
| 작업 중 인지부담 | 연속 검사, 경보 수, 동시 요청, 작업 복잡도 | 판단·누락·입력 오류 확률, 반응시간 | 개인의 정신건강 진단 |
| 작업 중 물리부담 | 반복 작업, 자세·힘·열 노출의 직무 평가 | 국소 부담, 필요한 휴게, 수동 처리시간 | 신체 건강 상태 추론 |
| 작업 능력 | 교육·인증·작업 자격, 직무별 경험에 대한 허가된 자료 | 배치 가능성, 기초 작업시간 | 성별·나이·가족관계 기반 차등 |
| 사고·품질 | 작업 이력, 실제 오류·차단·불량, 상해 기록 | 결과별 계측 | 피로에 대한 자동 책임 판정 |

이 구분은 설계 제안이다. 피로의 다요인성은 NIOSH, 제조업 현장 인지부담 연구 Torres, Nadeau & Landau (2021), IISE Transactions on Occupational Ergonomics and Human Factors 9:49–63, https://pubmed.ncbi.nlm.nih.gov/34706621/ 및 근육 피로 모형 Xia & Frey Law (2008), Journal of Biomechanics 41:3046–3052, https://doi.org/10.1016/j.jbiomech.2008.07.013 에 근거한다.

## 2. 근무표와 작업 노출: 스케줄러가 알아야 할 정보

### 2.1 관측 가능한 입력 스키마

다음은 구현 권고이며 실제 운영에서 적법한 접근 권한, 필요한 최소 자료, 작업자 협의 및 보존 정책을 별도로 적용한다.

| 레코드 | 필드 및 단위 | 용도 |
|---|---|---|
| Shift | 익명 운영 키/팀 키, 시작·종료시각, 계획/실제 시간 [h], 유급/무급 구분, 직전 종료시각 | 근무길이, 초과근무, 교대 간 휴식 기회 |
| Break | 실제 시작·종료 [timestamp], 완전 업무 해제 여부, 대체 담당자, 중단 여부 | 회복 구간 및 커버리지 |
| Assignment | 작업자 자원키, 설비/작업 ID, 자격, 시작·종료, 활동 상태 | 작업 노출, 자원 점유 |
| TaskProfile | 물리/인지/시각 요구의 직무별 등급 또는 검증된 측정치, 자동/수동, 동시감시 허용수 | 작업부담, 작업별 기초 오류율 |
| Demand | lot/작지 ID, 도착, 우선순위, 제품·recipe, 필요한 작업 및 인수인계 | 배치 비교의 공통 외생 입력 |
| Observation | 작업 기회 ID, 오류 정의, 발생/검출시각, 검사 강도, 정상 기회 포함 | 분모·보정·홀드아웃 |
| Cost | 직무별 임금, 초과·야간수당, 유급휴게, 교육·대체 비용, 통화 및 적용기간 | 노동 장부 |
| SafetyPolicy | 관할·직무별 의무 근무/휴게 규칙, 자격, 최소인력 및 검증 절차 | 하드 제약 |

NIOSH는 시간대, 깨어 있던 시간 및 수면, 연속 작업의 영향을 구분한다. 스케줄러는 이 중 직접 접근 가능한 근무표와 작업 이력만 사용한다. 출처: https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod2/22.html . OSHA는 업무량, 인력부족, 결근, 휴게 및 근무표를 고용주 측 예방 수단으로 명시한다. 출처: https://www.osha.gov/worker-fatigue/prevention .

개인별 생산성 계수는 기본값으로 두지 않는다. 차이를 표현할 필요가 있는 경우 교육·공정 자격과 작업 단위에 대해 실측된 합법적 직무 기준을 사용하고, 익명 교대/작업군의 분산으로 불확실성을 나타낸다. 개인의 병력·장애·복약·연령·성별·임신·생체신호·스마트폰 위치·가족관계 등을 피로 대리변수로 사용하지 않는다. 이전 연구에서 그러한 변수를 교란 보정에 사용했다는 사실은 실제 인력배치의 개인 차등 근거가 아니다. 이는 본 연구의 프라이버시·안전 설계 제한이다.

### 2.2 시간 상태 및 작업 종류

시뮬레이션 물리시각을 t [h]라 하고, 현지 벽시계 시각을 c(t) [h, 0–24)로 구분한다. UTC 기준 경과시간으로 근무 길이를 계산하고 현지 시각은 교대 및 야간 노출에만 사용한다. 프로젝트의 공장 시뮬레이션 틱 길이는 제시되지 않았으므로 물류판의 30초를 공장판에 강제하지 않는다. 초 단위 틱이라면 Δt=Δseconds/3600으로 환산한다.

작업자 자원 i의 활동을 다음으로 구분한다.

- 직접 수동 작업: 처리량과 작업 기회 발생.
- 감시·대기 중 호출 대응: 완전한 휴게가 아님; 감시부담과 동시경보에 따라 노출.
- 인수인계·이동·보호구 착탈·준비: 필요한 시간과 실제 작업부담 반영.
- 보호된 휴게: 다른 인력이 역할을 커버하고 업무에서 해제된 경우.
- 근무 외 시간: 회복할 기회, 실제 수면이 아님.

작업 배정은 자격과 자원 가용성을 먼저 충족한다. 장비 자체가 처리하는 자동 공정은 필요한 레시피 설정·로딩·경보 대응 등 작업자 행동만 연결한다. 자동 노광/식각의 물리 반응시간 전체를 노동 피로 계수로 변형하지 않는다. 근거가 되는 운영 원칙: Jaber & Neumann (2010), Computers & Industrial Engineering, https://doi.org/10.1016/j.cie.2010.03.001 (인력과 기계의 이중 자원 제약과 피로/회복 모델); OSHA https://www.osha.gov/worker-fatigue/prevention . 반도체 적용은 제안이다.

### 2.3 일정 제약

업무 중 휴게를 실제로 보호하고 교대별 숙련 인력을 유지한다. NIOSH 간호 교육은 적어도 2시간마다 휴게 기회를 주는 접근과 휴게 동안의 대체 인력 배치를 안내한다. 이는 반도체의 검증된 최적 휴게길이나 모든 국가의 법정 기준이 아니다. https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod5/10.html .

법규·사업장 단체협약·안전 규칙은 지역별 입력으로 강제한다. 미국 일반 지침의 권고를 한국이나 유럽 공장의 의무 법규로 취급하지 않는다. 법정 최소휴게나 초과근무 수당을 특정한 관할·직군에 대해 확인하지 않았으므로 **not found (본 조사 범위에서는 사업장별 확정값 없음)**.

## 3. 피로 누적 및 회복 모델

### 3.1 문헌에서 확립된 구조와 그 한계

**수면 항상성 및 일주기:** Borbély의 two-process model과 Daan, Beersma & Borbély (1984), American Journal of Physiology 246:R161–R183은 각성/수면에 따라 변하는 항상성 과정과 일주기 문턱을 구분한다. https://doi.org/10.1152/ajpregu.1984.246.2.R161 . Borbély (2022), Journal of Sleep Research, 회고 논문 https://doi.org/10.1111/jsr.13598 .

기본 구조를 일반적 표기로 정규화하면:

$$
S(t+\Delta t)=
\begin{cases}
U-(U-S(t))e^{-\Delta t/\tau_w}, & \text{awake}\\
L+(S(t)-L)e^{-\Delta t/\tau_s}, & \text{sleep}
\end{cases}
$$

$$
C(t)=A\cos(2\pi(c(t)-\phi)/24)
$$

S: 정규화 항상성 수면압력 [무차원], U/L: 상·하 점근선 [무차원], τ_w, τ_s: 각성/수면 시정수 [h], C: 일주기 항 [모델에 따라 정규화 단위], A: 진폭, φ: 위상 [h]. 두 과정의 조합은 수면 경향 또는 수행 예측 모형의 구조를 제공하지만, C의 부호나 파형 및 구체적인 조합식은 모형마다 다르다. 위 식은 이해를 위한 정규화 표기이며 원논문의 모든 수면 문턱을 재현한 것이 아니다.

Van Dongen, Maislin, Mullington & Dinges (2003), Sleep 26:117–126은 건강한 성인 48명의 실험에서 14일 동안 야간 침상시간을 4/6/8시간으로 제한하거나 별도 총수면박탈 조건을 사용했다. 4·6시간 조건의 인지 수행 저하는 누적되었고, 주관적 졸림은 누적 객관적 저하를 충분히 반영하지 않았다. https://doi.org/10.1093/sleep/26.2.117 . 이 수치는 실험의 수면 기회이지 교대 길이 또는 휴게 시간의 계수가 아니다.

**근육 피로:** Xia & Frey Law (2008), Journal of Biomechanics 41:3046–3052, https://doi.org/10.1016/j.jbiomech.2008.07.013 는 휴지·활성·피로 구획을 연결한다. 원 모형의 핵심 관계는 아래와 같다(정규화 비율 표기).

$$
\dot M_R=-C_m(t)+R M_F,\qquad
\dot M_A=C_m(t)-F M_A,\qquad
\dot M_F=F M_A-RM_F
$$

$$
M_R+M_A+M_F=1.
$$

M_R, M_A, M_F는 각각 휴지·활성·피로 상태 비율 [무차원], F/R은 피로/회복율 [시간의 역수], C_m은 요구 힘에 맞춰 활성화를 조절하는 제어 유량 [시간의 역수]이다. 힘 목표에 따른 제어기와 상태 제약을 포함해야 원 모델을 구현한 것이다. 동일 기호 C를 일주기 C와 혼동하지 않는다.

Frey Law 등의 2012년 연구는 관절별 지속 등척성 작업의 지구력 시간 곡선을 시험했다. https://pmc.ncbi.nlm.nih.gov/articles/PMC3397684/ . Looft, Herkert & Frey-Law 등의 2018년 3CC-r 수정 연구는 간헐적 수축 중 휴게에서 R을 rR로 변경하는 방식으로 63개 문헌의 토크 저하 비교에 대해 기존의 과대예측을 줄였다. https://pmc.ncbi.nlm.nih.gov/articles/PMC6092960/ . 이 모델의 힘·토크는 작업자의 레시피 오류 확률이 아니다. 직무별 생체역학 입력과 검증이 없는 경우 일반 작업자 시뮬레이션에 이 모델의 계수를 복사하지 않는다.

**생산 시스템 모형:** Jaber & Neumann (2010), Computers & Industrial Engineering, https://doi.org/10.1016/j.cie.2010.03.001 는 복수 작업·사이클에 피로와 회복을 고려하는 MILP를 제안했다. Givi, Jaber & Neumann (2015), Applied Mathematical Modelling, https://doi.org/10.1016/j.apm.2015.03.038 은 조립작업에서 학습/망각과 피로/회복에 따른 시간가변 인적 신뢰도를 모델링했다. 같은 저자들의 생산계획 연구는 시간비용과 품질비용을 함께 고려했다. https://www.sciencedirect.com/science/article/pii/S0360835215002181 . 이들 논문의 공개 초록을 확인했으며 반도체 공정별 현장 외부검증 계수는 **not found**. 따라서 다음 식은 논문 그대로의 복제가 아니라 구현이 간단한 제안이다.

### 3.2 TAKT v1: 실제 수면을 모르는 일정 기반 저차원 모델

개인 건강을 추정하지 않으면서 휴게·연속 작업·교대 간격의 차이를 표현하려면, 일정/직무상태를 나타내는 다음 세 가지 대리 상태가 적절하다.

- f_{i,k}(t) ∈ [0,1]: 작업자 역할 슬롯 i의 작업부담 상태, k=인지·물리(필요하면 시각).
- d_i(t) ∈ [0,1]: 여러 교대에 걸친 일정상 누적 부담. 실제 수면 빚이 아님.
- c(t): 현지 시각. 생리학적 개인 위상 추정이 아님.

각 노출 구간에서 다음 선형 상태 방정식을 사용한다.

$$
\frac{df_{i,k}}{dt}=a_k(t)(1-f_{i,k})-b_k(t)f_{i,k}
$$

$$
a_k(t)=\alpha_k e_{i,k}(t),\qquad b_k(t)=\rho_{k,m(t)}
$$

e_{i,k} ≥ 0: 직무별 노출 강도 [무차원으로 정의한 직무 지표], α_k: 부담 누적 계수 [h^{-1}], ρ_{k,m}: 상태 m별 회복계수 [h^{-1}]. e=0은 해당 부담의 노출 없음이며, 회복은 상태별로 다르다. 휴게라도 실제 호출을 받는 경우 e를 0으로 놓지 않는다. 작업자가 다른 반복 작업을 계속하면 물리부담이 유지될 수 있고, 작업 교대는 인지·물리 중 특정 부담만 완화할 수 있다.

구간 내 a,b가 일정하면 정확한 갱신:

$$
f_\infty=\frac{a}{a+b},\quad
f(t+\Delta t)=f_\infty+(f(t)-f_\infty)e^{-(a+b)\Delta t},\quad a+b>0.
$$

a+b=0이면 f(t+Δt)=f(t). a,b≥0이면 초기 f∈[0,1]의 범위가 유지된다. 완전 휴게에서는 a=0이므로

$$
f(t+\Delta t)=f(t)e^{-b\Delta t}.
$$

업무 노출이 계속되고 b=0이면

$$
f(t+\Delta t)=1-(1-f(t))e^{-a\Delta t}.
$$

이는 제안한 미분방정식의 직접 해이며 실증 계수는 아니다. 사건 시각에서 구간을 끊으면 공장 DES에서 모든 작업자 상태를 매 틱 미분 적분할 필요 없이 다음 호출 때 갱신할 수 있다. 작업부담 상태로부터 물리학적 피로나 의학적 건강 판단을 하지 않는다. 설계 근거: 피로/회복의 분리 https://doi.org/10.1016/j.cie.2010.03.001 ; 작업 조건별 차이 https://doi.org/10.1016/j.apergo.2019.102919 .

교대 간 누적 상태는 별도 식을 적용한다.

$$
\frac{dd_i}{dt}=
\alpha_D u_i(t)(1-d_i)-\rho_D r_i(t)d_i
$$

u_i: 근무부담을 나타내는 일정 기반 무차원 입력; r_i: 보호된 근무 외 회복 기회 지표; α_D, ρ_D [h^{-1}]. 근무 중 휴게는 f를 회복시키되 장기 d를 완전히 초기화하지 않는다. 퇴근했다고 d=0으로 만들지 않는다. d도 위 닫힌형 식으로 갱신한다. r은 실제 수면/휴식의 관측값이 아니므로 비관·기준·낙관 등 공통 시나리오에서 회복 계수의 불확실성을 비교하며 개인별 사생활을 추정하지 않는다. 회복 계수의 수치와 초기조건 분포는 사업장 검증 전 **not found**.

시간대 효과는 필요하면 작업별 주기함수 또는 시간대 범주 g_j(c)로 추가한다. 개인 크로노타입·수면 개시 시각은 추정하지 않는다. g_j와 d를 동시에 넣을 때 다중공선성과 중복 설명을 검토한다. 밤 교대라는 이유만으로 모든 산출량에 같은 할인율을 부여하지 않는다. 출처: Daan et al. 1984 https://doi.org/10.1152/ajpregu.1984.246.2.R161 ; Fischer et al. 2017 https://doi.org/10.1080/07420528.2017.1367305 .

### 3.3 계수·검증 구분

| 계수/상태 | 단위 | 식별용 데이터 | 현재 판정 |
|---|---|---|---|
| α_k | h^-1 | 동일 업무에서 노출길이별 전후 업무 지표 | 반도체 공정별 not found |
| ρ_{k,break} | h^-1 | 보호휴게 전후, 여러 휴게길이 | not found |
| α_D, ρ_D | h^-1 | 서로 다른 교대 간격, 연속 근무, 여러 주기 | not found |
| e_{i,k} | 무차원 | 직무 측정 및 실제 작업 이력, 공통 스케일 | 현장 정의 필요 |
| g_j(c) | 로그 위험 또는 로그 오즈 스케일 | 같은 작업의 시간대별 노출·오류 | not found |
| f(0),d(0) | 무차원 | 이전 근무표, 충분한 워밍업 또는 시나리오 범위 | not found |
| 생리적 S/C | 모형 고유 단위 | 연구용 수면·PVT 자료, 별도 접근조건 | 공개 모형 참고 가능, 운영 개인 평가에 미사용 |

정규화 f의 척도와 위험 회귀계수는 결과만으로 서로 얽힐 수 있다. 휴게 전후 독립적 업무 수준 지표, 서로 다른 노출 길이, 반복 교대 자료를 수집해 식별한다. 식별이 불가능하면 f를 잠재 대리변수로 명시하고 예측 불확실성을 넓히거나 더 단순한 일정 회귀를 유지한다. 계수를 임의 추정하지 않는다.

## 4. 작업별 오류 위험, 처리량 및 비용

### 4.1 작업 기회 단위 오류 모형

작업 j의 오류 기회 n을 사전에 정의한다(예: 레시피 입력 1회, 수동 검사 1건, 로트 인계 1회, 알람 판정 1회). 오류가 실제 발생했는지 Y_n∈{0,1}을 기록한다. 공정별 위험 계수는 다른 공정에 자동 공유하지 않고 필요시 합리적 계층적 수축을 비교한다.

$$
p_n=P(Y_n=1\mid X_n)=\operatorname{logit}^{-1}(\eta_n),\quad
\operatorname{logit}^{-1}(z)=\frac{1}{1+e^{-z}}
$$

$$
\eta_n=\theta_{0,j}+\sum_k\beta_{j,k} f_{i,k}(t_n)
+\gamma_j d_i(t_n)+g_j(c(t_n))
+\delta_j^\top X_n.
$$

θ_{0,j}: 해당 작업 기초 로그오즈; β,γ: 상태별 로그오즈 변화 [정규화 부담 1당]; X: 제품 복잡도, 허가된 직무 자격, 업무량, 동시 경보, 인수인계, 교대별 설비 조건, 검사 방식 등 관측 가능한 공변량; δ: 각 X 단위의 효과. 각 사건에서 t_n 당시 이용 가능한 정보만 사용한다. f의 효과가 없는 작업에서는 β=0인 모형이 이길 수 있어야 한다. p는 [0,1]이다. 단순 야간 플래그로부터 개인의 피로도나 질환을 역추정하지 않는다.

고정된 공변량에서 Δf에 따른 오즈비 OR=exp(βΔf). OR과 위험비 RR은 다르다. 기준 확률 p_0가 알려져 있고 동일 기준으로 OR이 적용되는 단순 비교라면

$$
p_1=\frac{OR\,p_0}{1-p_0+OR\,p_0}.
$$

RR=p_1/p_0, OR=[p_1/(1-p_1)]/[p_0/(1-p_0)]. HR은 동일 시점에서의 순간 위험률 비율이며 누적 위험비가 아니다. 외부 OR을 식에 넣기 위해서는 동일한 결과·기간·작업·비교군 및 타당한 전이 조건이 필요하다. 위 정의는 수학적 정의이며 적용 근거의 예는 Ryu et al. (2017)의 로지스틱 분석 https://pmc.ncbi.nlm.nih.gov/articles/PMC5708068/ 및 Dembe et al. (2005)의 hazard 분석 https://oem.bmj.com/content/62/9/588.full .

노출시간 t 동안 오류/상해 사건이 발생할 수 있는 별도 유형에는 다음 hazard 식을 후보로 쓴다.

$$
\lambda_{i,j}(t)=I_{i,j}(t)\lambda_{0,j}(t)
\exp\left(\sum_k\tilde\beta_{j,k}f_{i,k}+\tilde\gamma_j d_i+\tilde g_j(c)+\tilde\delta_j^\top X\right).
$$

I: 해당 위험 작업 노출 여부 0/1; λ_0: 기준 위험률 [events/h 또는 1/h]. 한 사건 이후 작업이 중단되는 경우 구간 중 최소 한 사건 확률은 조건부 hazard로부터

$$
P(\text{event in }[t,t+\Delta t)\mid \text{at risk at }t)
=1-\exp\left(-\int_t^{t+\Delta t}\lambda(u)du\right).
$$

구간이 일정하면 1−exp(−λΔt). 반복 사건은 노출 재개 및 적합한 계수 과정으로 따로 정의한다. Poisson 독립 증분을 가정할 때만 사건 수 평균 Λ=∫λdt, 분포 Poisson(Λ)를 사용한다. 독립성이 성립하지 않는 군집 사건은 별도 모형으로 확장한다. 이 식은 위험률의 표준 수학적 관계를 이용한 TAKT 설계이며 검증된 현장 계수를 제공하지 않는다.

**중복 방지:** 같은 잘못된 레시피 입력을 작업 기회 Bernoulli 오류와 연속시간 hazard로 두 번 생성하지 않는다. 안전 사고 hazard는 제품 오류와 별도 endpoint다. 먼저 실제 오류를 생성하고, 검출·차단·재작업·escape의 조건부 모형을 적용한다.

$$
P(\text{escape})=P(\text{error})[1-P(\text{detected/intercepted}\mid\text{error})].
$$

검사 수준이 높은 교대에서는 관측 오류가 많을 수 있으므로 실제 오류와 검출 확률을 구분한다. 두 확률을 구별할 근거가 없으면 관측 오류 모형이라고 명시하고 latent true error를 확정하지 않는다. 의료 연구에서 차단된 오류와 환자 도달 오류를 구분한 사례: Landrigan et al. (2004), NEJM, https://doi.org/10.1056/NEJMoa041406 .

### 4.2 노동시간·처리량 모델

작업자의 서비스시간과 장비 가공시간을 분리한다. 작업 시작 시 남은 수동 업무량 W_j [표준 작업시간 h 또는 work units]를 생성한다. 자격을 가진 작업자만 할당하고 진행률을 다음과 같이 갱신할 수 있다.

$$
v_{i,j}(t)=v_{0,j}\exp(-\kappa_{j}^{\top} f_i(t)-\kappa_{D,j}d_i(t)+\xi_j^\top X_i(t)),
\qquad
W_j(t+\Delta t)=\max(0,W_j(t)-v_{i,j}(t)\Delta t).
$$

v_0 [work units/h], v [work units/h], κ·ξ는 로그 처리율 계수다. 기본 모형은 κ=0으로 두어 처리량 저하의 존재 자체를 시험한다. 피로로 서두르다가 오류가 늘 수도 있고 속도는 그대로일 수도 있으므로 양의 κ를 무조건 강제하지 않는다. 시간 또는 품질만으로 다른 것을 역추정하지 않는다. 동일 작업자와 장비가 필요한 작업에서는 양쪽 자원이 준비된 때 시작하고, 휴게 동안 대체가 가능하면 자격과 인수인계 조건을 통해 넘긴다. 비중단 작업은 종료 또는 안전한 중단점에서 교체하고 그 전후의 실제 휴게를 기록한다.

Pencavel (2015), The Economic Journal 125:2052–2076, https://doi.org/10.1111/ecoj.12166 은 역사적 군수 생산에서 노동시간과 생산량의 비선형 관계를 보고했다. 역사적 수동 생산 자료로부터 오늘날 자동화 반도체 생산성의 특정 시간 한계나 감소율을 가져오는 것은 부적절하다. 작업별 처리율 측정 전 κ 값은 **not found**.

### 4.3 기회·노출·품질 지표

$$
\text{ErrorRate}_{j}=\frac{\sum_{n\in j} Y_n}{N_j}
$$

N_j: 정상 및 오류를 포함한 관측 가능한 작업 기회 수. 미관측·누락된 기회는 사유를 기록하며 N_j=0이면 정의되지 않는다. 비율, 건/1000기회, 제품 단위 불량률을 따로 표시한다.

$$
\text{ErrorIncidence}_{j}=\frac{N_{\mathrm{error},j}}{\sum_i H_{i,j}}
$$

H_{i,j}: 작업 j의 실제 위험 노출시간 [worker-h], 단위는 건/worker-h. 1000 등을 곱하는 경우 단위를 명시한다. 한 로트에 여러 기회가 있으므로 로트 불량률은 기회별 오류율의 단순 합이 아니다.

$$
\text{GoodThroughput}=\frac{Q_{\mathrm{good}}}{T_{\mathrm{calendar}}},\qquad
\text{LaborProductivity}=\frac{Q_{\mathrm{good}}}{H_{\mathrm{paid}}}.
$$

Q_good: 사전 정의된 최종 양품 수 [lot, wafer 또는 die 중 하나]; T_calendar [h]; H_paid: 유급 노동시간 [worker-h]. 직접 투입시간으로 계산한 생산성은 별도 지표로 분리한다. 재작업을 최종 양품에 중복 계수하지 않는다.

OSHA/BLS 기록대상 상해·질병 발생률:

$$
IR_{100FTE}=\frac{N_{\mathrm{recordable}}\times200000}{H_{\mathrm{worked}}}.
$$

200,000은 100명이 주 40시간, 연 50주 일하는 기준 인시다. 이 공식의 분모는 실제 노동시간이지 생산량이 아니다. 공장 시뮬레이션에서는 희소사건을 짧은 기간에서 무리하게 연간 실측치로 해석하지 않는다. 공식 정의: https://www.osha.gov/laws-regs/standardinterpretations/2016-08-23 ; https://www.bls.gov/iif/definitions/occupational-safety-and-health-definitions.htm .

### 4.4 비용 장부 및 배치 최적화

임금은 피로로 줄이지 않는다. 유급시간, 초과·교대수당, 대체인력 및 인수인계는 실제 규칙에 따라 계상한다.

$$
C_{\mathrm{labor}}=
\sum_i\int_0^T A_i^{paid}(t)
[w_i(t)+s_i^{OT}(t)+s_i^{night}(t)]dt
+C_{\mathrm{training}}+C_{\mathrm{agency}}.
$$

A_paid: 유급 상태 0/1; w_i: 기본 시급 [통화/h]; s_OT, s_night: 해당 시점에 발생하는 추가수당 [통화/h]; 별도 가산 방식에 따라 중복하지 않는다. 교육시간이 유급시간에 들어가면 C_training에는 강사 등 별도 비용만 추가한다. 고정급을 분석할 때는 한계비용과 회계 배분비용을 따로 표기한다.

$$
C_{\mathrm{quality}}=\sum_e
(c_{\mathrm{scrap},e}+c_{\mathrm{rework},e}+c_{\mathrm{escape},e}) .
$$

각 c는 실제 발생한 사건별 추가비용 [통화]. 예를 들어 폐기 비용과 이미 포함한 재료비를 다시 합산하지 않는다. 재작업에 투입된 작업자 급여가 C_labor에 잡히면 C_quality에 같은 임금을 더하지 않는다. 모델이 사건 확률을 이용할 때는 기대비용 Σ p_e E[c_e|event]를 빠른 사전평가로 사용하고 완전 시뮬레이션 비용과 합산하지 않는다.

$$
C_{\mathrm{total}}=C_{\mathrm{labor}}+C_{\mathrm{quality}}+
C_{\mathrm{downtime}}+C_{\mathrm{inventory}}+C_{\mathrm{other}}.
$$

정지비·품질비·납기비 정의가 기존 장부와 겹치는지 검토한다. 종료 미완료 WIP/대기 작업 및 아직 검출되지 않은 불량에는 공통 종료 규칙과 동일 관측 기간을 적용한다. 안전은 비용으로 상쇄 가능한 단일 항만으로 처리하지 않고 하드 제약과 별도 위험 판정을 먼저 적용한다.

$$
\min_{\pi\in\mathcal{P}_{\mathrm{feasible}}}
E[C_{\mathrm{total}}(\pi)]
$$

subject to 최소 자격인력, 안전한 휴게·교대, 설비 안전조건, 사전정의 품질·납기·안전 악화 금지 조건. π는 운영 정책이며, 개인 건강 예측 또는 임금/고용 등 개인 인사결정이 아니다. 노동비 단가, 실제 초과수당 및 공정별 폐기/재작업 단가는 사용자 사업장 데이터가 없어 **not found**. 이 식은 운영 장부 제안이며 Givi et al.의 시간·품질 비용 동시 고려 https://www.sciencedirect.com/science/article/pii/S0360835215002181 및 OSHA 업무량·인력 예방 지침 https://www.osha.gov/worker-fatigue/prevention 를 설계 근거로 삼았다.

## 5. 정량 문헌: 제조업, 의료 및 다른 업종

수치는 해당 논문의 정의와 비교군에 한정한다. 아래 CI는 원문에서 확인한 95% 신뢰구간이다. 설계 수준과 TAKT로의 직접 전이 가능성은 구분하였다.

### 5.1 제조업과 반도체에 가까운 근거

| 저자/연도/학술지 | 연구 조건 및 결과 | 근거 수준과 전이 제한 | 출처 |
|---|---|---|---|
| Lin, Chen, Hsieh & Chen (2015, 온라인 2013), Asia Pacific Journal of Public Health 27:NP1805–18 | 반도체 제조 1,545명 자료; 주간 고정 대비 주야 회전교대 적응군의 작업 관련 피로 4.0배(CI 2.7–5.9), 지속 교대군 2.2배(1.5–3.3)로 보고 | 횡단 관찰, need-for-recovery 설문 기반; 작업 오류나 시간당 생산량의 배수가 아님 | https://pubmed.ncbi.nlm.nih.gov/23761590/ |
| Ryu, Jung-Choi, Choi, Kwon, Kang & Kim (2017), IJERPH 14:1429 | 한국 전자공장 13,610명, 지난 1년 자가보고 업무상 상해; 비교대 대비 현재 교대 aOR 2.65(1.49–4.70), 과거 교대 1.71(0.95–3.06), 표 4 | 횡단 관찰, 과거 교대 CI는 1 포함; 교대의 시간대별 순간 위험·원인 분리 안 됨. OR이지 RR 아님 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5708068/ |
| Torres, Nadeau & Landau (2021), IISE Trans. Occup. Ergon. Hum. Factors 9:49–63 | 복잡 수동 조립 작업자 14명, 2주, 교대 관측 114회; Samn-Perelli ≥5 약 1/3; 기초피로, 주관 업무량, 저녁근무 관련 | 소표본 반복 관측, 주관 피로이지 결함률 아님. 인지부담 도입 근거 | https://pubmed.ncbi.nlm.nih.gov/34706621/ |
| Tucker, Folkard & Macdonald (2003), The Lancet 361:680 | 대형 엔지니어링 사업장 3년 기록; 연속 2h 작업구간 마지막 30분 대 첫 30분 사고 RR 2.08(1.73–2.43) | 관찰, 특정 사업장; 모든 2시간 작업에서 동일 기울기라고 볼 수 없음 | https://doi.org/10.1016/S0140-6736(03)12566-4 |
| Tucker, Lombardi, Smith & Folkard (2006), Chronobiology International 23:1423–34 | 엔지니어링 사업장 상해 4,645건 및 업무상 손 상해 환자 407명 연구; 첫 휴게 후 30분에서 두 번째 30분으로 위험 상승, 이후 대체로 평탄 | 앞 연구의 선형 증가 재현 실패; 작업방식·노출 변화 및 피로 외 설명 가능 | https://pubmed.ncbi.nlm.nih.gov/17190724/ |
| Falck, Örtengren & Högberg (2010), Human Factors and Ergonomics in Manufacturing 20:24–41 | 자동차 24,443대, 조립작업 55개; 낮은 물리부담 대비 높은/중간 부담의 품질오류 위험 각각 3.0/3.7배, 관련 조치비용 8.7/8.2배 | 실제 생산자료, 인간공학적 작업 설계 영향; 피로만의 인과효과 아님. 중간보다 고부담이 단조롭게 더 크지도 않음 | https://research.chalmers.se/en/publication/78282 ; https://doi.org/10.1002/hfm.20172 |
| Yung, Kolus, Wells & Neumann (2020, 온라인 2019), Applied Ergonomics 82:102919 | 인간공학-품질 문헌 73편 중 피로 언급 26편; 12/26이 물리피로를 주요 기여로 지목. 정량 피로측정 연구는 8편; 품질 결함 변동 설명 최대 42% 보고 | 문헌 재검토; 자료 희소성. 42%는 결함확률 또는 인과적 불량 증가율이 아님 | https://doi.org/10.1016/j.apergo.2019.102919 ; https://pubmed.ncbi.nlm.nih.gov/31450046/ |

반도체 직접 연구는 피로/상해 지표를 주로 제공하고, 실제 제품 품질 연구는 조립 인간공학에 집중되어 있다. 따라서 위 결과는 구조적 가설과 측정 항목에는 유용하나 공정별 오류회귀 계수를 직접 제공하지 않는다. 특히 작업자가 피곤하다는 보고와 노광량·식각 깊이 오류 사이의 계수는 **not found**.

### 5.2 교대·연장근무 및 휴게에 대한 종합 근거

Folkard & Tucker (2003), Occupational Medicine 53:95–101, https://doi.org/10.1093/occmed/kqg047 는 야간, 연속 교대, 근무 중 경과시간, 휴게 간격을 함께 고려해야 한다고 정리했다. Folkard & Lombardi (2006), American Journal of Industrial Medicine 49:953–963, https://doi.org/10.1002/ajim.20307 은 일정 구성요소의 사고 위험 지수를 제안했다.

Fischer, Lombardi, Folkard, Willetts & Christiani (2017), Chronobiology International 34:1423–1438, https://doi.org/10.1080/07420528.2017.1367305 ; https://pubmed.ncbi.nlm.nih.gov/29064297/ 은 29개 선정 연구의 교대 위험 특성을 메타분석했다.

| 비교 | 보고된 RR (95% CI) | 연구 수 | 의미 |
|---|---:|---:|---|
| 야간 vs 아침 교대 | 1.36 (1.15–1.60) | 14 | 상해 위험 |
| 오후/저녁 vs 아침 | 1.12 (0.76–1.64) | 9 | 불확실, CI 1 포함 |
| 연속 4번째 야간 vs 첫 야간 | 1.36 (1.14–1.62) | 8 | 연속 교대 효과 |
| 연속 4번째 아침 vs 첫 아침 | 1.09 (0.90–1.32) | 6 | 불확실 |
| >12h 교대(논문 분류) | 1.34 (1.04–1.51) | 3 | 원 초록 보고 비교, 기초군·연구별 노출 정의 확인 필요 |
| 31–60분 휴게(연구 비교) | 0.35 (0.29–0.43) | 2 | 소수 연구; 휴게 인과계수 아님 |
| 연속 작업 90–119분 vs 처음 30분 | 1.62 (1.00–2.62) | 3 | 노출구간 상해 위험 |

위 표의 출처는 모두 Fischer et al. (2017) https://pubmed.ncbi.nlm.nih.gov/29064297/ 의 저자 초록이다. 일부 원문 재접근이 차단되어 세부 표·비교군과 상관 구조까지 확인하지 못했다. >12h 및 휴게의 정확한 통합 비교군 세부 정의는 **not found (이번 열람 범위)**. 이 수치를 인위적으로 곱해 '야간 4일째 12시간 근무 마지막 30분'의 위험을 구하지 않는다. 여러 항이 같은 원인·자료·교란을 공유할 수 있다.

Dembe, Erickson, Delbos & Banks (2005), Occupational and Environmental Medicine 62:588–597, https://doi.org/10.1136/oem.2004.016667 은 미국 NLSY 10,793명, 1987–2000년 110,236개 직업 이력을 분석했다.

| 노출 | 보정 HR (95% CI) |
|---|---:|
| 초과근무 일정 vs 없음 | 1.61 (1.43–1.79) |
| 하루 ≥12h vs 해당 노출 없음 | 1.37 (1.16–1.59) |
| 주 ≥60h vs 해당 노출 없음 | 1.23 (1.05–1.45) |

출처: https://oem.bmj.com/content/62/9/588.full (표 5); https://pubmed.ncbi.nlm.nih.gov/16109814/ . 직종 등 보정한 관찰 연구이고 상해·질병의 보고 hazard에 대한 결과다. 제조 작업 기회당 오류의 배수가 아니다.

Matre, Skogstad, Sterud, Nordby, Knardahl, Christensen & Lie (2021), Scandinavian Journal of Work, Environment & Health 47:415–424, https://doi.org/10.5271/sjweh.3958 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8504541/ 는 22개 연구를 검토하고 근거 확실성을 평가했다. 중등도 편향위험 연구 위주 분석에서 >12h/일 대 ≤8h RR 1.24(1.11–1.40), >55h/주 RR 1.24(0.98–1.57), >8h/일 대 ≤8h RR 0.93(0.72–1.19), 초과근무 RR 1.08(0.75–1.55)였다. 전반적 근거는 낮음 또는 일부 매우 낮음으로 평가되었다. 특히 >8h와 초과근무의 연관은 확실하지 않았고 산업·운송 분야 자료가 적었다. 따라서 8시간부터 보편적으로 피로 오류가 급등한다는 법칙은 채택하지 않는다.

### 5.3 의료 연구: 비교 설계의 교훈과 수치 전이 금지

| 연구 | 실험/관측 | 결과 | 적용 한계 |
|---|---|---|---|
| Landrigan, Rothschild, Cronin et al. (2004), NEJM 351:1838–1848 | 두 중환자실의 전향 무작위 일정 비교, 2,203 환자일; 장시간 당직을 없앤 일정 | 심각한 인턴 오류 136.0 vs 100.1/1,000 환자일(기존 일정이 35.9% 높음); p<0.001; 진단 오류 18.6 vs 3.3/1,000 환자일 | 환자일 분모, 인력 구성·근무길이 및 인수인계가 달라짐. fab 수율 배수 아님 |
| Landrigan, Rahman, Sullivan et al. (2020), NEJM 382:2514–2523 (ROSTERS) | 다기관 군집 무작위 교차시험; ≥24h 근무가 있는 일정 vs ≤16h 일정 | 짧은 일정에서 97.1 vs 79.0/1,000 환자일; 보정 RR 1.53(1.37–1.72); 환자수/전공의 8.8±2.8 vs 6.7±2.2 | 짧은 일정과 1인당 부하 증가가 동시 발생; 업무량 보정의 결과는 방법에 따라 불안정, 인과 단정 금지 |

출처: 2004년 원저 https://www.nejm.org/doi/10.1056/NEJMoa041406 ; 2020년 원저 https://doi.org/10.1056/NEJMoa1900669 .

두 결과는 피로의 존재를 부정하는 모순이 아니라 배치 정책이 근무시간뿐 아니라 업무량·커버리지·인수인계를 바꾼다는 경고다. 전자의 인턴 추가 인력 및 구조화된 인계, 후자의 업무량 변화는 동일한 조건에서 비교하지 않은 정책 효과를 왜 단일 피로계수로 설명할 수 없는지 보여준다. **TAKT에서는 동일 수요뿐 아니라 가능하면 동일 1인당 작업 노출을 통제한 비교와 실제 배치 정책의 총효과를 구분**한다. 환자일당 오류율에서 wafer/lot당 오류율로 환산하는 검증식은 **not found**.

### 5.4 기타 산업 및 실험실

- Van Dongen et al. (2003), Sleep 26:117–126, 수면 제한 실험은 누적 저하 및 주관/객관 지표의 차이를 보여준다. 근무표만으로 실제 수면을 복원할 수 없다. https://pubmed.ncbi.nlm.nih.gov/12683469/ .
- 영국 철도 규제기관 ORR은 일정 피로지수와 사고 상대위험 지수의 출력 해석을 구분하며, 도구가 단독으로 근무표의 안전성을 판정할 수 없다고 명시한다. https://www.orr.gov.uk/managing-rail-staff-fatigue/13-appendix-d-benefits-and-limitations-fatigue-risk-assessment-tools .
- NASA의 현장 연구용 PVT 앱은 반응·경계 수행의 측정 도구다. Arsintescu, Kato, Cravalho, Feick, Stone & Flynn-Evans (2019), Accident Analysis & Prevention 126:173–176, https://doi.org/10.1016/j.aap.2017.11.041 ; NASA 공식 https://www.nasa.gov/human-systems-integration-division/human-performance/fatigue-countermeasures-laboratory/ . 이것으로 생산 품질을 직접 측정하지 않는다.

### 5.5 근거의 판정

| 판정 | 내용 | 근거 |
|---|---|---|
| 확립된 구조적 사실 | 수면/일주기·작업부담과 수행의 관계; 피로와 휴게·교대 구성은 구분할 필요 | https://doi.org/10.1152/ajpregu.1984.246.2.R161 ; https://doi.org/10.1093/sleep/26.2.117 ; https://www.cdc.gov/niosh/fatigue/about/ |
| 관련성은 있으나 관찰연구 중심 | 야간·긴 근무·연속 교대와 상해 위험, 제조업 피로와 품질 | https://doi.org/10.1080/07420528.2017.1367305 ; https://doi.org/10.1016/j.apergo.2019.102919 |
| 논쟁/불확실 | >8h 일반효과, 초과근무 효과의 보편성, 작업간 위험 상승 곡선, 정책으로 짧은 교대를 만들 때 오류의 방향 | https://doi.org/10.5271/sjweh.3958 ; https://pubmed.ncbi.nlm.nih.gov/17190724/ ; https://doi.org/10.1056/NEJMoa1900669 |
| 일반 예방 관행/지침 | 보호휴게, 적정 인력, 근무표 위험평가, 업무환경 개선 | https://www.osha.gov/worker-fatigue/prevention ; https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod5/10.html |
| 미확인/채택 보류 | 모든 공정/사람에 통용되는 생산성·오류 배수, 반도체 작업별 validated coefficients | not found |

## 6. OSHA·NIOSH 및 공적 지침의 직접 확인

사용자 지정 URL 3개 모두 실제 페이지를 열어 확인했다.

| 기관/자료 | 확인된 내용 | 적용 방식 |
|---|---|---|
| OSHA, Long Work Hours, Extended or Irregular Shifts, and Worker Fatigue — Overview | 비표준 및 연장근무의 위험, 교육·예방 프로그램 | 정책 관리 대상으로 취급. https://www.osha.gov/worker-fatigue |
| OSHA, Hazards | 저녁 18%, 야간 30% 높은 사고·상해율 및 12h/일 관련 상해 위험 증가 37% 소개 | 해당 페이지의 문헌 요약값; 모델 기본 계수로 금지. https://www.osha.gov/worker-fatigue/hazards |
| OSHA, Prevention | 업무량·인력·휴게·환경·피로 관리계획 | 운영 레버와 제약. https://www.osha.gov/worker-fatigue/prevention |
| NIOSH, Fatigue and Work | 근무시간 외에도 정신/물리 작업·열·스트레스, 주의와 판단 등에 영향 | 위험요인 분리. https://www.cdc.gov/niosh/fatigue/about/ |
| NIOSH, Shiftwork, Long Work Hours, Fatigue (2022-04-28 검토 표시) | 주간 대비 야간 +28%, 저녁 +15% 사고·오류 위험 소개 | 의료 교육자료의 요약, OSHA 수치와 같은 고정값으로 합치지 않음. https://www.cdc.gov/niosh/learning/safetyculturehc/module-2/9.html |
| NIOSH, 간호 교육 모듈 2 | 이른 새벽 약 02–06시 낮은 각성, 깨어 있던 시간, 연속작업 구분 | 시간대 효과 후보, 개인별 위상 추정 금지. https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod2/22.html |
| NIOSH, 간호 교육 모듈 5 휴게 | 적어도 2h마다 휴게 및 대체인력; 휴게의 각성 효과가 얼마나 지속되는지는 모름 | 보호휴게 시나리오, 최적 회복계수는 not found. https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod5/10.html |

OSHA와 NIOSH의 상이한 수치 및 Fischer의 업데이트 결과는 서로 다른 자료와 대상의 요약이다. 이를 평균하여 새로운 범용 배수를 만들거나, NIOSH 간호 교육의 비교값에 OSHA의 장시간 근무 값을 곱하지 않는다.

참고로 ORR에 따르면 영국 HSE의 Fatigue and Risk Index(FRI) 도구는 2021년 6월 HSE 웹사이트에서 내려갔다. 구형 Excel 지원과 해석 오용 문제가 이유였다. FRI의 사고위험 기준 일정은 통상적인 12시간 2일 주간·2일 야간·4일 휴무 패턴이다. FRI의 피로 확률 지수는 사고 발생확률과 다르다. 출처: https://www.orr.gov.uk/managing-rail-staff-fatigue/13-appendix-d-benefits-and-limitations-fatigue-risk-assessment-tools . 이를 그대로 필수 제약이나 합격선으로 복사하지 않는다.

## 7. 공개 데이터 및 검증 모형 코드

### 7.1 공개·신청형 데이터

| 데이터 | 확인된 접근 및 변수 | 사용할 수 있는 검증 | 한계/판정 | URL |
|---|---|---|---|---|
| OSHA ITA, Summary & Case Detail | 공개 CSV 제공; 사업장 연간 총시간 및 사고 기록, time_started_work, time_of_incident, time_unknown | 기록된 사고의 시각·경과시간 분포, 산업별 집계 상해 발생률 | 사고 없는 교대별 인시 없음; per-hour shift hazard 직접 계산 불가. 표본 대표성·결측 주의 | https://www.osha.gov/itadata ; https://www.osha.gov/sites/default/files/case_detail_data_dictionary.pdf |
| BLS NLSY79 | 공개 데이터는 무료 Investigator 추출 가능; Dembe 연구가 직업·근무시간·상해 이력 이용 | 연장근무와 상해의 장기 관찰 연구 재현 후보 | 작업별 오류 기회와 휴게 이벤트 없음; 이 조사에서 변수 추출·재현 미수행 | https://www.bls.gov/nls/getting-started/accessing-data.htm ; https://oem.bmj.com/content/62/9/588.full |
| NSRR FD-CSR | 데이터 설명에 PVT, DSST, KSS 및 actigraphy 포함. 비상업적 이용 제한 | 연구용 수면/일주기 모형의 조건별 검증 후보 | 신청 및 이용조건 확인 필요; 실제 공장 로그 아님. 상업용 게임에 무단 내장 금지 | https://sleepdata.org/datasets/fdcsr ; https://sleepdata.org/datasets/fdcsr/pages/README.md |
| Fischer 메타분석 및 Tucker 연구 | 논문 집계 효과 및 조건 | 일정 위험 방향·크기 민감도 시나리오 | 개별 근무표-오류 원시 데이터 확보 못함 | https://pubmed.ncbi.nlm.nih.gov/29064297/ ; https://pubmed.ncbi.nlm.nih.gov/17190724/ |
| 전자공장 Ryu 연구 | 공개 원문 표 4,5의 교대별 사례 수와 OR | 외부 집단 비교 sanity check | 개별 공정, 교대 시각 및 작업기회 원시자료 공개 확인 못함 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5708068/ |
| TAKT와 동일한 12단계 반도체 교대별 오류 데이터 | not found | 직접 모델 검증에 필요 | 실제 사업장과 데이터 계약/비식별 기록이 필요 | not found |

OSHA case detail 자료사전 2025년 12월 개정본 p.2에서 사건 시각과 근무 시작시각 필드를 확인했다. 주의할 점: 연간 사업장 총 노동시간이 사례마다 반복되어 있으며 합산하면 잘못된 분모가 된다. 사업장-연도 summary를 이용해 중복 제거한다. 자정 횡단 또는 시간 누락·근무 시작일 불명확은 명시적인 품질 검사로 처리한다. 예를 들어 사고 발생 중 '10시간 이후 사고 비중'을 계산할 수 있어도 '10시간 이후 위험률'에는 정상 근무를 포함한 해당 경과시간대 총 노출이 필요하다. 공개 자료는 기록 대상 사업장 범위가 한정된다. 출처: https://www.osha.gov/itadata ; https://www.osha.gov/sites/default/files/case_detail_data_dictionary.pdf .

### 7.2 모형 코드 및 검증 수준

| 구현/연구 | 언어·출력·근거 | 채택 판정 |
|---|---|---|
| FIPS (Fatigue Impairment Prediction Suite) | R, Three Process 및 Unified Model 구현. KSS/alertness 또는 PVT lapses 등 모델별 출력. Wilson, Strickland & Ballard (2020), Journal of Open Source Software 5(51):2340. https://doi.org/10.21105/joss.02340 ; 코드 https://github.com/humanfactors/FIPS ; 문서 https://humanfactors.github.io/FIPS/ | 연구용 외부 기준 후보. 문서상 AGPL-3 조건 확인 필요, 상업제품 통합 전 검토. 독립적으로 설치·테스트 실행하지 않음. HRI 구현은 저장소에서 pre-alpha로 표시, 생산용 검증으로 간주 금지. |
| Unified Model of Performance (UMP) | Ramakrishnan, Wesensten, Balkin & Reifman (2016), Sleep 39:249–262. 1개 학습 연구 외 다른 5개 연구, 14개 수면/각성 조건에 대해 평균 예측오차 7–36%, 측정치 2 SE 이내 87%, 새 유형 일정 평균오차 15% 보고. https://pmc.ncbi.nlm.nih.gov/articles/PMC4678351/ | PVT 예측에 대한 문헌 검증이며 반도체 불량 예측 검증이 아님. FIPS 구현과 원논문의 수치 동등성은 별도 테스트 필요. |
| 2B-Alert Web | Reifman, Kumar, Wesensten, Tountas, Balkin & Ramakrishnan (2016), Sleep 39:2157–2159, 수면/각성·카페인 일정에 따른 신경행동 수행 공개 접근 도구 논문. https://doi.org/10.5665/sleep.6318 ; https://pubmed.ncbi.nlm.nih.gov/27634801/ | 연구 참조. 실행 가능한 공개 원코드·현 서비스 접근 여부 및 반도체 현장 검증은 not found. 카페인 섭취를 개인에게 처방하는 용도 아님. |
| 3CC/3CC-r | Xia & Frey Law (2008), Journal of Biomechanics; 관절별 지속·간헐 작업 관련 검증/수정 연구 https://doi.org/10.1016/j.jbiomech.2008.07.013 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3397684/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6092960/ | 국소 물리부담 모듈을 필요할 때 검토. 범용 작업자 전체 생산성·오류에 대한 검증 코드 not found. |
| HSE FRI | 일정 단위 위험/피로 도구, ORR의 제한 및 2021 철회 안내 https://www.orr.gov.uk/managing-rail-staff-fatigue/13-appendix-d-benefits-and-limitations-fatigue-risk-assessment-tools | 과거 비교 기준. 본 조사에서 실행·코드 검증하지 않음. 승인 도구로 채택 금지. |
| NASA PVT+ | 검증 연구에 근거한 PVT 측정 앱 https://www.nasa.gov/human-systems-integration-division/human-performance/fatigue-countermeasures-laboratory/ ; https://doi.org/10.1016/j.aap.2017.11.041 | 측정 도구의 검증이지 공장 피로 시뮬레이터의 검증이 아님. 운영 배치에서 개인검사 강제 금지. |

UMP가 PVT lapses를 예측한다고 해서 확률나무의 실제 설비 오류 확률로 직접 대입해서는 안 된다. UMP에 필요한 실제 수면 이력이 없으면 합성 시나리오로만 사용한다. 코드의 peer review, 모델 논문의 validation, 현재 저장소의 재현 테스트, 반도체 적용 외부 검증은 네 가지 다른 수준이다. 마지막 수준은 이번 조사에서 **not found**. FIPS는 별도 R 환경에서 원논문 재현 후 최소 자료를 사용한 독립 시나리오 비교 도구로 두고, TAKT 엔진에는 검증 대상인 저차원 일정부담 모형을 자체 구현하는 것을 제안한다.

## 8. 12단계 공정에 적용하는 방법

아래 표는 현재 공정의 세부 자동화 수준을 확인하지 못했으므로 작업이 실제로 존재할 때의 모델링 후보이다. 실제 recipe 오류율, 인적 오류 기여율, 작업별 수동시간은 **not found**. 각 공정에 사람이 꼭 필요하다고 가정하지 않는다. Yung et al. 제조품질 연구 https://doi.org/10.1016/j.apergo.2019.102919 , Givi et al. 작업자 신뢰도 모델 https://doi.org/10.1016/j.apm.2015.03.038 을 설계 근거로 삼았다.

| 공정 | 작업자 기회/노출 예시 | 구분할 결과와 레버 |
|---|---|---|
| Clean | 로트 ID·화학/레시피 확인, 수동 로딩 | 확인 오류 vs 세정 장비 이상; 대체 인력, 체크리스트 |
| Resist coat | 설정 확인, 로딩, 재료 교체 확인 | 입력 오류 vs 막두께/재료 고유 문제 |
| DUV exposure | 작업자 개입 시 레시피/마스크/로트 확인 | 인간 개입 오류 vs 광학·장비 편차 |
| Develop | 작업 시작·설정·경보 대응 | 경보 대응 지연 vs 현상 조건 불량 |
| Plasma etch | recipe 승인·이상 알람 판정 | 오설정/응답 지연 vs 플라즈마 물리 이상 |
| Post-etch metrology | 샘플 선택·수동 판독 및 판정 | 측정기 드리프트 vs 잘못된 판독, 누락 |
| Dicing | 셋업/검사 및 수동 처리 | 작업 오류 vs 날 마모·설비 상태 |
| Die attach | 수동 설정·검사·취급 | 취급/확인 오류 vs 접합 재료/장비 |
| Wire bonding | 알람 판정, 셋업, 검사 | 사람의 실수 vs 본딩 장비 원인 |
| Molding | 수동 공급·세팅·인계 | 공급 확인 오류 vs 압력·온도·재료 문제 |
| Final electrical test | 테스트 조건, 결과 분류, 재시험 판단 | 잘못된 판정 vs 실제 전기적 불량 |
| Mark & pack | 표기 검증, 포장·로트 매칭 | 식별/누락 오류 vs 포장장비 불량 |

사람 이동으로 입자가 발생하는 물리 이벤트는 위 피로 모델과 직접 연결하지 않는다. 연계할 때는 수동 행동 오류 → 오염 방지 절차 미준수(검증된 기회) → 입자 모델(별도 검증) → 품질 결과라는 인과 경로를 실측하거나 명시적인 게임 시나리오로 태그한다. 가상의 인과 경로가 실제 근거라고 표시되면 안 된다.

## 9. AMS 통합과 120초 의사결정 제약

### 9.1 기존 원인 그래프의 확장

추가 인과 경로의 제안:

    근무표/실제 배치 + 작업 수요
      -> 자격 인력 커버리지/연속 노출/회복 기회
      -> 작업조건 부담(잠재 대리 상태)
      -> 작업별 입력·판정·응답 오류 또는 수동 작업 지연
      -> 장비/제품 상태 변화 또는 작업 대기
      -> 품질·처리량·비용·안전 결과

기존 설비 마모, 환경, 소모품, 작업조건, 사람 이동과 독립적인 원인 유형으로 분리한다. 동시 발생할 수 있고, 한 센서 이상이 작업자 피로를 입증하지는 않는다. 확률나무의 루트는 실제 관측한 이벤트, 예를 들어 잘못된 recipe 변경의 기록에서 시작한다. 이후 원인 후보와 검증 가능한 레버를 연결한다.

| AMS 단계 | 추가할 정보 / 금지할 해석 |
|---|---|
| 가동상태 식별 | 설비 운전상태 + 작업자 투입·휴게·인수인계 상태; 건강상태 분류 아님 |
| 정보구간 | 작업 기회 및 shift boundary 기준 윈도; 짧은 사건의 자연 종료 구분 |
| 패턴/PCA | 근무표·업무량과 센서 변화 비교; PCA 상관으로 개인 피로를 단정하지 않음 |
| Ranking/fishbone | 설비·소모품·작업설계·환경·인력커버리지 등 복수 후보. 피로는 미관측 잠재 원인 |
| Probability tree | 작업 기회 분모, 오류/검출 분리, 조건부 위험의 불확실성 |
| 관리 경로 | 인력 커버리지, 계획 휴게, 교대 인계, 작업 배분, 점검 강화 |
| Lever recommendation | 아직 조정 가능한 운영 레버만; 승인된 조치 또는 완료 사건은 별도 사유로 차단 |

이 매핑은 내부 AMS 설계에 대한 연구 제안이다. 문헌상 업무량·인수인계의 교란 근거 https://doi.org/10.1056/NEJMoa1900669 ; 인간공학과 품질 연결 https://doi.org/10.1016/j.apergo.2019.102919 .

### 9.2 후보 탐색의 축약 모형

79초/회라는 현재 잠정 계측과 120초 예산 때문에 완전 재시뮬레이션을 많이 실행하지 못한다. 저차원 상태 갱신의 분석적 적분과 위험률·기대오류·노동시간을 이용해 후보의 1차 타당성을 비교한다.

$$
\widehat{\Delta E}_{\mathrm{error}}(\ell)=
\sum_n [p_n(\ell)-p_n(\mathrm{baseline})],
\qquad
\widehat{\Delta C}(\ell)=\Delta C_{\mathrm{labor}}+
\sum_n [p_n(\ell)-p_n(0)]E[c_n\mid error]+\widehat{\Delta C}_{\mathrm{delay}} .
$$

ℓ은 후보 레버; n은 기준과 비교 간 동일한 외생 작업 기회 또는 예상 작업 슬롯에 대한 1차 근사다. 작업 재배정으로 발생·종료 시각과 실제 기회 수가 바뀌면 이 근사는 편향될 수 있다. 후보가 생성한 추가 작업 기회와 누락된 작업을 따로 처리하고 완전 시뮬레이션에서 재평가한다. 작업량/설비 상호작용이 크면 사전평가 신뢰도를 낮춘다.

하드 제약 위반 후보는 실행 전 제거한다. 빠른 대리모형으로 가능한 후보를 줄이고, 실제 예산 안에서 결정론적으로 순위가 아니라 예상 위험감소·비용·불확실성과 실행 가능성을 함께 평가한다. 고정 top-5 같은 숫자를 박아넣지 않는다. 현재 AMS의 계산속도 개선이나 실제 해결율 개선은 아직 실측하지 않았으므로 **not found**.

### 9.3 사건 종료와 해결 판정

- 짧은 사람/차량/사고 이벤트 자체가 이미 끝났다면 사후 휴게로 그 사건을 해결했다고 기록하지 않는다.
- 피로 관련 레버는 앞으로의 오류/위험 감소를 평가한다. 이미 발생한 불량에는 검사·재작업·폐기 등 별도 레버가 필요하다.
- 주입 이벤트의 정답 원인·잠재 상태는 시뮬레이터 검증 오라클에만 제공하고, AMS에는 당시 관측 가능한 정보만 제공한다.
- 유효한 레버가 없는 경우 no-action 또는 조정불가 사유를 반환한다.
- 실제 해결률, 예방률, 자연 종료율, 비용 조건 통과율을 별도 분모로 보고한다.

이는 프로젝트의 현재 funnel 및 평가 문제에 대한 제안이며, 외부 문헌이 AMS 성능을 검증한 것은 아니다.

## 10. 인력 배치 비교 실험 및 홀드아웃 검증

### 10.1 먼저 기준을 고정한다

기준판 A는 현재 실제 사용 중인 배치·휴게 정책이다. 사전에 유효한 법규·자격·최소 안전인력을 적용한다. 사용자 지정 검증 목표는 '교대가 피로를 어떻게 바꾸는가'와 '실제 인력 배치 정책의 총효과'라는 두 estimand로 분리한다.

| 실험 팔 | 조작 | 통제/기록 |
|---|---|---|
| A | 현재 정책(기준) | 같은 외생 수요, 제품·설비 조건, 기준 자격·초기 상태 |
| B | 짧은 교대 vs 현재 길이 | 같은 업무량/1인 노출을 유지할 수 있게 커버리지 조정; 필요한 추가 비용 기록 |
| C | 휴게 분산/보호, 대체 인력 | 총 작업수요 동일; 휴게 실제 수행, 전체 유급시간 및 인수인계 기록 |
| D | 작업 교대/업무량 균형 | 자격 유지, 직무별 노출벡터 및 동시 경보 부담 기록 |
| E | 초과근무 대 자격 있는 추가 인력 | 총 수요, 시간대 수요 동일; 인시와 노동비 차이를 결과로 보고 |
| F | 인수인계 보강 | 교대 길이·인력 유지; 인계시간·오류·누락 구분 |

8h/12h 비교는 사업장에서 두 교대가 실제 가능하고 적법할 때에만 사용한다. 어떤 팔도 안전하지 않은 일정의 실제 현장 무작위 배치를 요구하지 않는다. 의료 ROSTERS 교훈 https://doi.org/10.1056/NEJMoa1900669 ; 휴게 및 커버리지 근거 https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod5/10.html .

비교 1(기전): 동일한 작업 유형·노출·업무량·검출 방식을 유지하고 교대/휴게 요인을 변경할 수 있는 자료를 사용한다. 비교 2(정책): 동일한 외생 수요에서 새 정책에 따라 업무량과 배치가 자연스럽게 바뀌도록 한다. 이 경우 정책의 총효과를 보고하며 중간변수인 workload를 무조건 회귀 보정해서 총효과를 지우지 않는다. 가능한 경우 두 가지 비교 결과가 일치하는지 확인한다.

### 10.2 동일 시드의 짝지은 시뮬레이션

외생 입력(로트 도착, 제품구성, 설비 고장·소모품 고유 난수, 기준 환경)을 고정한다. 작업 기회가 달라지는 DES에서 단순히 난수발생기 호출순서를 공유하면 정책에 따라 난수 대응이 깨질 수 있다. 업무·설비·사건 ID 및 난수 스트림 종류에 기반한 재현 가능한 대응을 설계하고 신규 사건은 독립 키를 사용한다. 공통 발생 기회에 같은 난수를 사용하되, 서로 다른 일을 억지로 같은 사건으로 매칭하지 않는다. 이는 TAKT의 짝 비교 구현 제안이다.

각 시드 r에서 Δ_r=Y_{B,r}−Y_{A,r}. 비용, 오류 건수, 기회당 오류, 정지시간, 양품, 미완료 주문, 실제 휴게 미준수, 인시를 동시에 기록한다. 일반적인 짝 차이 추정:

$$
\bar\Delta=\frac1R\sum_{r=1}^R\Delta_r,\quad
s_\Delta^2=\frac1{R-1}\sum_r(\Delta_r-\bar\Delta)^2,\quad
CI_{95\%}=\bar\Delta\pm t_{R-1,0.975}\frac{s_\Delta}{\sqrt R}.
$$

R은 독립 시드 쌍 수. 이 CI는 짝 차이 독립성 및 평균의 t 근사 조건을 전제로 한다. 희귀·비대칭 결과에는 시드 쌍 단위 부트스트랩 등 사전 정의한 방법을 검토한다. 많은 작업을 같은 교대에서 관측했다고 독립 표본수가 그만큼 늘었다고 계산하지 않는다. 여러 팔의 선택·최종 평가 시드를 분리한다.

누적 부담 상태가 있으므로 직전 교대 이력을 동일하게 초기화하거나 공통 워밍업을 둔다. 마지막 미완료 작업 및 이후 관측되는 결함을 불리한 정책에서만 제외하지 않는다. 시험 길이·시드 수·동등성 한계는 정밀도와 희소 사건의 기초 빈도에 따라 사전 결정하며 이번 연구에서 실제 공장 빈도와 분산은 **not found**.

### 10.3 필요한 현장 검증 데이터

최소 관측 단위는 Shift 테이블과 TaskOpportunity 테이블의 연결이다.

    Shift(shift_key, team_key, shift_start, shift_end, prior_shift_end,
          qualified_coverage, scheduled_workload, actual_paid_hours)
    Break(shift_key, break_start, break_end, fully_relieved)
    TaskOpportunity(opportunity_id, shift_key, task_family, tool_type,
                    lot_family, start, end, workload, handoff_flag,
                    inspected_flag, observation_complete, error_observed,
                    error_type, intercepted, rework, final_outcome)

오류 정의는 제조 및 품질 담당자와 사전 합의한다. 모든 정상 기회를 함께 저장한다. 검사량 변화와 자동 interlock 효과, 장비별 recipe 변경, 제품 난이도 차이를 기록한다. 개인 키는 업무 수행에 필요한 최소한으로 관리하고 공개/분석 산출물은 역할·작업군 수준으로 집계한다. 실제 수면 정보 없이 일정 수준의 검증만 수행한다. 고립된 업무상 부하 효과를 검증하려면 직무 요구 및 휴게 전후 지표를 가능한 범위에서 독립적으로 측정한다.

### 10.4 홀드아웃 설계: 모델이 일반화되는지 시험한다

1. 같은 교대의 여러 작업 기회가 train/test에 나뉘지 않도록 교대 전체를 묶어 분할한다. 시간 순서상 이전 기간 학습, 별도의 기간 튜닝, 나중 기간 최종 시험을 권고한다.
2. 동일 팀·설비·제품의 반복 때문에 누수가 생기지 않도록 필요시 팀/설비/제품군을 묶은 별도 검증을 둔다. 기준 오류율부터 학습 기간 데이터만으로 산정한다.
3. 교대 유형 전체를 홀드아웃하는 외삽 실험도 수행한다. 예: 연속 야간이 학습에 없었으면 그 결과를 별도의 OOD로 표시한다.
4. 훈련 이후 계수·모형·분모 정의·허용범위를 동결한다. 최종 시험을 보고 조정하면 새 홀드아웃이 필요하다.
5. 오류/검출 확률의 보정과 구별력을 함께 평가하고, 노동시간·양품·대기·휴게 충족도를 별도 검증한다.

모형 비교:

| 모델 | 구조 | 목적 |
|---|---|---|
| M0 | 직무별 기본 오류율/처리시간, 피로 항 없음 | 현재 기준/무피로 가설 |
| M1 | 모든 직무에 동일 교대 위험 배수 | 반드시 탈락 여부를 평가할 단순 비교군 |
| M2 | 작업·시간대·휴게·노출에 대한 회귀 | 해석 쉬운 실측 기준 |
| M3 | 저차원 동적 부담 + 작업별 hazard/서비스시간 | 이번 연구의 제안 모형 |
| M4 | 선택적 연구용 생리 모형 또는 작업별 물리 모형 | 실제 적절한 자료가 있는 별도 검증 |

M3가 무조건 우수하다고 가정하지 않는다. M0/M2가 더 잘 일반화하면 그것을 채택한다. 특히 업무량에 따른 효과가 빠져 있는 보편 배수를 생산용으로 사용하지 않는다.

### 10.5 확률 검증 지표와 탈락 계약

홀드아웃 기회 n의 실제 관측 이진결과 y_n, 예측 p_n에 대해

$$
\mathrm{Brier}=\frac1N\sum_n(p_n-y_n)^2
$$

$$
\mathrm{LogLoss}=-\frac1N\sum_n[y_n\log p_n+(1-y_n)\log(1-p_n)]
$$

확률 0·1에서의 로그손실 무한대 처리 규칙을 사전 고정한다. 낮을수록 좋다. 기회 수가 서로 다른 직무의 전체 평균뿐 아니라 직무별 결과를 제시한다.

$$
O/E=\frac{\sum_n y_n}{\sum_n p_n}
$$

분모가 0이면 정의하지 않는다. O/E=1이라도 세부 그룹이 서로 상쇄할 수 있으므로 교대 길이·시간대·휴게 후 경과구간·직무·업무량으로 나눈 calibration curve를 함께 본다. 구간 B에서 관측 평균 Σy/|B|와 예측 평균 Σp/|B| 비교. 충분한 표본이 있는 경우 다음 calibration regression:

$$
\operatorname{logit}P(Y=1)=a+b\operatorname{logit}(\widehat p).
$$

이상적 a=0, b=1. 시간 또는 처리량에는 MAE/RMSE, 실제/예측 누적 작업완료량, 경보 대응 분포, 대기 분포를 비교한다. 희귀오류에 PR-AUC를 보조 지표로 쓰되 calibration 대용으로 쓰지 않는다. 검증 데이터에서 실제 0건이 나왔어도 안전성 입증은 아니다. 방법론 근거: Van Calster, McLernon, van Smeden, Wynants & Steyerberg (2019), BMC Medicine 17:230, https://doi.org/10.1186/s12916-019-1466-7 . 의료 예측 통계 문헌의 일반 확률 보정 개념을 적용한 것이며 공정 적용 검증은 별도다.

**사전 판정 계약 제안:**

- 오류율의 최대 허용 보정 오차 ε_j와 품질·비용·처리량의 동등성/개선 한계를 현업과 사전 결정한다. 현재 값 **not found**.
- 최소 표본을 확보한 핵심 직무에서 예측-관측 오차의 신뢰구간이 허용범위 내에 있어야 한다. 단순히 차이 유의성 p>0.05인 것을 통과로 처리하지 않는다.
- 여러 핵심 직무에 대해 M1의 오류율이 체계적으로 잘못 보정되거나 M0/M2/M3보다 사전 합의한 손실 기준을 충족하지 못하면 M1을 **reject** 한다. 표본이 부족하면 **inconclusive** 이며 채택 아님.
- 검증된 범위를 벗어난 교대/노출/제품 조건의 모형 결과는 OOD/unknown으로 표시한다. 임의 수치로 실무 권고하지 않는다.
- 실제 계획은 자격인력·법적/안전 제약을 먼저 통과하고, 총비용 및 품질·납기 악화가 사전 계약 내인지 짝 비교로 평가한다.
- 오류 건수가 줄었지만 기회/양품 수가 함께 줄었으면 성공 아님. 수요·완료량·미완료량·오류 기회 분모까지 검사한다.
- 운영 모델과 게임 데모를 분리한다. 합성 계수는 게임 시나리오라는 표시를 붙이고 실측 근거 등급을 부여하지 않는다.

## 11. 구현 계약 및 단계별 수용 기준

### 11.1 이벤트 기반 상태 소유 및 재현

WorkerScheduleState, AssignmentState, ExposureState, TaskErrorModel, LaborLedger를 논리적으로 분리한다. 작업자 자원별 최근 상태와 마지막 갱신 시각을 저장한다. 스냅샷에는 f/d, 진행 작업량, 예정 휴게, 배정/자격 상태, 작업 기회 식별자 및 RNG 상태/키를 포함한다. 이벤트가 정확히 경계에 있을 때 (업무 종료, 휴게 시작, 교대 인수) 적용 순서를 고정하고 새로운 시각에서 중복 위험 이벤트를 발생시키지 않는다. 다음은 의사코드이며 실제 테스트를 실행한 것이 아니다.

    advance_state(worker, event_time):
        dt = hours(event_time - worker.last_update)
        for k in burden_dimensions:
            a = accumulation_rate(k, worker.previous_mode, task_exposure)
            b = recovery_rate(k, worker.previous_mode)
            if a + b > 0:
                equilibrium = a / (a + b)
                f[k] = equilibrium + (f[k] - equilibrium)*exp(-(a+b)*dt)
        d = update_schedule_proxy(d, previous_mode, dt)
        worker.last_update = event_time

    on_task_opportunity(task, worker, time):
        require qualified_and_available(worker, task)
        advance_state(worker, time)
        p = task_specific_error_model(task, workload, f, d, local_time)
        error = random_key(task.opportunity_id, "error") < p
        record_opportunity_including_normal_case()
        if error:
            model_detection_and_interception_then_quality_outcome()

    on_break_start(worker, time):
        advance_state(worker, time)
        require safe_handoff_or_relief_coverage
        worker.mode = protected_break

정확한 사건순서·구현 성능·실제 코드 경로는 내부 저장소를 조사하거나 수정한 것이 아니므로 확인되지 않았다. 모델 방향만 제안한다.

### 11.2 테스트 표

| 우선순위 | 테스트 | 통과 조건 |
|---|---|---|
| P0 | α,ρ ≥0 및 경계 상태 | f,d∈[0,1], NaN/음수 없음 |
| P0 | Δt=0, 무노출·무회복 | 상태 정확히 유지 |
| P0 | 구간 분할과 복원 | 동일 입력에서 exp 해 및 사건 결과 일치(정의된 수치 허용오차) |
| P0 | 실제 보호휴게 vs 업무 중 대기 | 서로 다른 노출 상태, 명시된 커버리지, 휴게시간 중 임의 업무 할당 금지 |
| P0 | 자격·동시자원 제약 | 불가능 작업 배정 및 중복 점유 없음 |
| P0 | 피로 항 off | 기존 기준판과 동작 동일(계측 추가만 있는 경우) |
| P0 | 장부 단위 및 중복 | 유급시간·수당·재작업·품질 비용 일관 |
| P1 | 동일 직무 노출에서 회복 구간 증가 | 선언한 식의 f 감소와 hazard 경계 일치; 전체 생산성 단조성은 가정하지 않음 |
| P1 | 야간/장시간의 실측 보정 | 직무별 홀드아웃 비교 계약 통과 |
| P1 | 정상 기회와 오류 기회의 분모 | 누락·검출 변경 및 종료 미완료 추적 |
| P1 | paired what-if | 공통 외생 이벤트 및 정책별 발생 이벤트 재현 |
| P2 | AMS 원인/레버 | 실측 위험과 운영 레버 연결, 오라클 비공개, 자연 종료 구분 |
| P2 | 성능 | 120초 예산 내 사전평가 및 실제 검증 후보 실행 수를 측정(개선량 not found) |

### 11.3 단계 제안

1. 관측 전용(계측): 실제 근무/휴게 및 작업 기회, 분모, 인계/커버리지, 오류 유형을 기록. 생산 동작은 변경하지 않는다.
2. 합성 데모: 저차원 상태 모델, 작업별 기본률 및 가상 계수를 명시. 테스트와 상태 저장 검증. 현실 예측으로 사용하지 않는다.
3. 실측 적합: M0–M3 비교, 휴게·시간대·직무별 자료, 훈련 및 동결. 계수·단위·데이터 버전·불확실성 기록.
4. 홀드아웃: 실제 미사용 교대 및 제품군 검증, 비교 팔·안전 제약·판정 계약 적용.
5. AMS 연계: 실측 근거가 충분한 업무 설계 레버만 활성화. 사람별 피로 진단이나 불리한 인사결정과 연결하지 않는다.

## 12. 증거의 빈칸과 연구 제한

| 필요한 증거 | 현재 조사 상태 | 다음 검증 |
|---|---|---|
| 반도체 개별 공정의 작업기회당 기초 인적 오류율 | not found | 사업장 작업로그·품질분류 연결 |
| 근무표 및 실제 보호휴게 전후 작업별 오류·처리시간 | not found | 정상기회 포함 전향 기록 |
| f/d 회복 계수와 workload-오류 계수 | not found | 여러 노출 및 회복 구간의 독립 식별 |
| 피로와 레시피 오류, 입자, 설비고장 연결의 인과계수 | not found | 각 경로의 원인확인 및 별도 실험 |
| 공개 검증 코드의 TAKT 출력 정확도·속도 | not found | FIPS 연구 벤치마크 및 재현 시험 |
| 실측 피로 모델로 개선되는 AMS 해결률 및 비용 | not found | 계측 기준판, 홀드아웃 및 짝 평가 |
| 모든 교대와 작업에 같은 위험 배수 | not found / 채택 금지 | M1 비교 후 직무별 보정 실패 시 reject |
| 우리 사업장 임금·교대 법규·휴게 규칙 | not found | 관할, 사업장 규정, 실제 단가 확인 |

조사는 일반 웹 검색에 의한 서술형 연구이며 체계적 문헌고찰 프로토콜을 등록하거나 논문 원자료를 재분석하지 않았다. 공식 지침, 공개 원문 및 표, 공개 저자 초록과 코드 문서까지 확인했다. 일부 논문은 출판사 403/429 또는 PubMed/PMC 재접근 차단으로 전체 본문을 다시 열지 못했으며, 이 경우 확인 가능한 저자 초록·공개 대체본의 범위를 넘어 추정하지 않았다. 공개 데이터는 접근 페이지·자료사전 확인 수준이며 개별 CSV를 다운로드해 모델을 적합하거나 FIPS 코드를 실행한 결과는 아니다. 표의 문헌 수치는 해당 연구의 보고치이고, 공장 모델의 파라미터나 성공율로 치환하지 않았다. 상태식, 위험식 조합, 데이터 스키마, 공정별 매핑, 비용·판정 계약은 이 연구에서 선택한 설계 가설이다. 공장 틱 길이, 원가·업무량, 실제 업무 분담을 임의로 확정하지 않았다.

## 13. 최종 권고 — 우리 사례와 근거의 대응

| TAKT/AMS 권고 | 뒷받침하는 출처 URL |
|---|---|
| 일정·노출·회복기회 상태를 분리하고 건강 추론을 하지 않는다 | https://www.cdc.gov/niosh/fatigue/about/ ; https://doi.org/10.1152/ajpregu.1984.246.2.R161 |
| 짧은 작업부담과 장기 일정부담을 분리한 저차원 모형을 사용한다(계수 미확정) | https://doi.org/10.1016/j.cie.2010.03.001 ; https://doi.org/10.1093/sleep/26.2.117 |
| 작업별 오류와 처리시간을 독립 보정, 물리 장비공정 시간과 분리 | https://doi.org/10.1016/j.apm.2015.03.038 ; https://doi.org/10.1016/j.apergo.2019.102919 |
| 보호휴게 및 대체 인력, 업무량 균형을 실제 레버로 구현 | https://www.osha.gov/worker-fatigue/prevention ; https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod5/10.html |
| 8h 이후 고정 배수·모든 공정 야간 배수 거부 | https://doi.org/10.5271/sjweh.3958 ; https://doi.org/10.1080/07420528.2017.1367305 ; https://pubmed.ncbi.nlm.nih.gov/17190724/ |
| 같은 수요와 작업 노출을 구분해 통제, 인수인계·커버리지와 정책 총효과 동시 평가 | https://doi.org/10.1056/NEJMoa041406 ; https://doi.org/10.1056/NEJMoa1900669 |
| OSHA 데이터의 사고 분자와 교대별 실제 노출 분모를 구분 | https://www.osha.gov/itadata ; https://www.osha.gov/sites/default/files/case_detail_data_dictionary.pdf ; https://www.bls.gov/iif/definitions/occupational-safety-and-health-definitions.htm |
| FIPS/UMP를 연구용 기준으로만 사용하고 현장 오류 검증 별도 실시 | https://github.com/humanfactors/FIPS ; https://doi.org/10.21105/joss.02340 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4678351/ |
| 인시·품질 비용 별도 장부, 안전은 하드 제약으로 우선 | https://www.sciencedirect.com/science/article/pii/S0360835215002181 ; https://www.osha.gov/worker-fatigue/prevention |
| 미사용 교대에서 기회당 확률을 검증하고 보편 배수를 불합격 처리 | https://doi.org/10.1186/s12916-019-1466-7 ; https://doi.org/10.1016/j.apergo.2019.102919 |
| 피로지수를 절대 안전 인증이나 개인 순위로 사용하지 않음 | https://www.orr.gov.uk/managing-rail-staff-fatigue/13-appendix-d-benefits-and-limitations-fatigue-risk-assessment-tools |

**최종 결정 권고:** 피로를 생산속도에 곱하는 상수가 아니라 작업 환경과 운영 조건에 의해 변하는 확률적 위험 상태로 취급한다. v1은 근무표 기반 상태와 작업별 오류 기회 및 비용을 기록하고, 작업별 실측 보정과 미사용 교대 검증을 통과하기 전에는 게임 데모 이상으로 승격하지 않는다. 현재 근거는 모형 구조 채택에는 충분하지만 반도체별 숫자와 AMS 해결률 개선을 확정하기에는 부족하다.
