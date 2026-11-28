---
id: X006-webgpt
question_id: X006
domain: dispatch-loading
source: webgpt
title: 재사용 자원의 온라인 매칭 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #6 — 트럭을 일회성 자원으로 보는 점수 대신 재사용 가능성이 실제 선택 순위를 바꿀 근거가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X006 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X006 연구 보고서 — 재사용 자원의 온라인 매칭과 불확실한 순회 트럭 배차

조사일: 2026-11-28. 범위: 정수 단위의 희소 차량, 공개된 요청의 비선견 배차, 위치·적재·점유 제약, 동일 실현 경로에 대한 오프라인 비교. 일반 웹 검색, 출판사·저자 원문 확인, 독립 Python 계산을 사용하였다. 딥리서치는 사용하지 않았다.

## 0. 결론 및 판정

**결론: 재사용 자원의 경쟁분석은 트럭을 한 번의 운송 점수로 소진되는 자원이 아니라 미래의 선택권을 가진 자원으로 보게 해 준다. 그러나 0.589 또는 0.632라는 논문의 경쟁비율을 TAKT의 총비용이나 정시율에 이식하는 것은 기각한다.** 그 수치는 각각 동일 확정 점유시간의 정점 가중 매칭, 유형별 대량 동질 재고와 독립적인 자원별 점유시간의 보상 최대화 문제에서 얻은 것이다. 근거: https://doi.org/10.1287/moor.2022.0242 ; https://doi.org/10.1287/opre.2021.0695 .

채택 후보는 다음과 같이 제한한다.

- **채택 권고(검증 도구):** 트랙터·트레일러·화물의 개체별 점유, 정차별 물리·시간 재검증, 비선견 정보 계약, 작은 전수 탐색과 동일 실현값의 오프라인 정답지.
- **시험 후보(정책):** 현행 배차 점수와 합법성 필터를 그대로 두고 동점 또는 사전 등록된 근소 차 후보 안에서 고정 순위, 주기 순위, 과거 선택을 이용한 상관 타이브레이크를 비교한다. 유연한 차량을 보존하는 비무작위 후보도 반드시 포함한다.
- **보류:** 29대 실제 Leipzig 판에서 비용·정시율 개선. 실행 가능한 게임 소스와 봉인 시드/상태 및 원본 결과를 확보하지 못했다. **not found**. 합성 29대 재생은 수행했지만 기존 게임 장부를 재생한 것은 아니다.
- **반증 결과:** 본 보고서의 2노드 전수 검사에서 위치 이동을 허용하면 탐욕이 오프라인의 1/3만 달성하는 사례가 발견되었다. 29대 합성 실험 45회에서 주기 순위는 약한 ID 탐욕보다 대체로 좋았지만, 제한 능력 차량을 먼저 사용하는 탐욕보다 세 조건 모두 평균이 낮았다. 따라서 순위 무작위화의 일반적 우월성은 이 시험에서 지지되지 않았다. 7~8절의 독립 실험 결과 및 코드 참조.

### 0.1 근거 구분 및 조사 한계

| 분류 | 의미 |
|---|---|
| 확립 | 동료심사 출판물에서 정리·증명된 명제, 공식 데이터 정의. 반드시 명시된 모형 안에서만 |
| 공통 실무/참고 | 공개 구현, 데이터 구축, 재현 가능한 기술 문서. 게임 성능 보장 아님 |
| 잠정 | 내부 프로젝트 측정, 프리프린트, 본 보고서의 합성 계산 |
| 제안/반증 | 직접 유도한 수식·사례·시험 계약. 실제 판 결과와 구별 |
| not found | 검색·접근 범위에서 요청된 증거를 확인하지 못함. 부재의 증명 아님 |

검색 범위: 주어진 DOI 2개와 NJIT 서지, 저자 공개 원문, arXiv, INFORMS, ACM/AAAI, MIT 기관 저장소, NYC TLC, 공개 알고리즘 저장소, OR-Tools, SciPy 및 대상 저장소의 master 트리. 일부 PDF 스크린샷은 접근 오류였으나 본문 텍스트를 확보했다. 논문 저자 원본 실행 스크립트, 택시 실험별 원시 결과 CSV, 실제 TAKT 엔진의 실행본과 29대 시드별 이벤트 기록은 not found. 아래의 연구자 자체 코드와 결과를 논문 저자 결과로 제시하지 않는다.

프로젝트 원문(내부 잠정 측정 출처): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 문서 목록 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/MANIFEST.md ; 원본 위치 선언 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/sources.json . master의 platform_all은 하위 저장소 포인터로 나타났으며 해당 조회 결과에 하위 저장소 URL이 없었다. 따라서 본 조사에서는 실제 판 실행을 확인하지 못하였다.

## 1. 연구 대상과 모형의 경계

### 1.1 프로젝트의 현재 문제

내부 브리프의 Leipzig 판은 1틱=30초, 24,780틱이며 허브·부품공장·조립공장·트럭으로 이루어진다. 조립은 모든 BOM 구성품이 있어야 시작한다. 내부 자료에서 정지 비용 약 54%, 지각 비용 약 32%; 29→40대 증차의 한계가치로 계산된 2.16 비용단위/트럭틱은 평균 추정치이지 모든 차량의 일정한 그림자가격이 아니다. 29대에서 빈 복귀 제거(15짝)의 잠정 결과는 OTIF +3.06%p [+2.07,+4.11], 총비용 +3.27% [-2.31,+8.82], 유휴 트럭 0대인 틱 비율 90.35%→90.16%, 빈 복귀 비율 24.56%→거의 0%, 도크 대기 약 1.7배였다. 구간 산출 방법은 요약에 명시되지 않았으므로 임의로 신뢰수준을 붙이지 않는다. 모두 내부 측정이며 판정 확정 아님. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

가설: 트럭이 현재 좋은 일을 수행해도 다음 요청에 필요한 위치와 적재능력이 사라질 수 있다. 좋은 매칭이 곧 좋은 순회 계획은 아니다. 현재 배차에서 자원별 기회비용을 계측하고 보존 규칙을 시험한다. 이는 본 보고서의 제안이다.

### 1.2 문헌의 표준 문제와 TAKT 자료형

Delong 등은 오프라인 자원 집합 V와 순서대로 도착하는 요청 U의 이분 그래프를 사용한다. 한 번 배정되면 자원은 d 시간 동안 사용 불가하다. Goyal 등은 각 유형 i의 재고 c_i 및 자원별 확률 점유시간을 도입한다. 양쪽 연구 모두 배정 시점의 호환 간선과 자원 가용 여부가 핵심이다. 출처: https://arxiv.org/pdf/2110.07084 (1~2절); https://arxiv.org/pdf/2002.02430 (1절).

다음은 TAKT용 확장 자료형 제안이다(원 논문 정리의 가정이 아님).

| 개체/기호 | 단위·형식 | 정의·필수 검증 |
|---|---|---|
| tractor i | 영속 ID | 위치, 연결 트레일러, 운전자/운전시간/휴식 상태, 고장, 가용 이벤트 |
| trailer h | 영속 ID | 위치, 적재 치수·허용 중량·축하중·온도 등, 연결 상태, 현재 적재 화물 집합 |
| freight f | 화물 또는 작업 단위 ID | 품목, 수량, 질량 kg, 외형 m, pickup/delivery, release 및 due. 운송 중 화물 ID와 입고 후 재고수량을 구별 |
| request j | 요청 ID | 공개시점 a_j, 출발지 o_j, 목적지 b_j, 수량, 납기, 허용 차량군 |
| tour P | 순서열 | 공개된 요청들의 수집·배송·대기·휴식·연결/해제 계획. 변경 가능 구간 명시 |
| D_{iP} | 틱 | 배차 확정부터 다음 합법적·물리적으로 가능한 배정까지 점유시간 |
| L_i(t), L_h(t) | 노드 또는 링크 위치 | 실제 도착·해제 사건으로 갱신되는 위치 |
| A_i(t), A_h(t) | 0/1 | 유휴 여부가 아니라 해당 시각 배정 가능한지 |
| c_g | 대수 | 완전히 호환 가능한 자원 유형 g의 초기 수량 |

현행 게임은 입고 후 공장 재고가 (plant,item)의 수량으로 합쳐지므로, 화물 ID에서 입고 후 가상의 lot 추적을 사실처럼 주장하지 않는다. 출처: 내부 브리프 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

**정차별 재검증.** 경로 P의 k번째 정차를 끝낸 적재 집합을 M_k라 하면, 하역 U_k와 상차 P_k를 처리한 뒤

$$ M_{k+1}=(M_k\setminus U_k)\cup P_k,\quad
W_k=\sum_{f\in M_k}m_f,\quad V_k=\sum_{f\in M_k}v_f. $$

매 정차마다 $0\le W_k\le W_h^{max}$, $0\le V_k\le V_h^{max}$, 포장 실제 배치·비중첩·품목 호환·축하중·차량 결합 제약을 점검한다. 질량 단위 kg, 체적 m³, 각 상한은 차량별 입력값이다. 체적 합은 필요조건일 뿐 배치 가능성을 보장하지 않는다. 예를 들어 1차원 단순 2지점 지지 근사에서 지지점 간격 L(m), 화물 무게중심 x_f(m), 중력가속도 g(m/s²)라 하면 화물에 의한 뒤 지지반력은 $\sum_f m_fg x_f/L$ (N), 앞 반력은 $\sum_f m_fg(1-x_f/L)$ (N)이다. 실제 차량에는 트레일러 공차·킹핀·축군 및 제조사 제한을 별도로 포함해야 한다. 이 식은 본 보고서의 정역학 예시이며 실제 차량 제원 및 법정 한계 수치는 not found; 기존 판의 제약을 그대로 호출한다.

Pickup은 release 이후, delivery는 해당 pickup 이후이어야 한다. $s_{k+1}\ge s_k+\tau_k+T_{k,k+1}$, $s_k$는 정차 서비스 시작 틱, $\tau_k$ 서비스·대기·필수 조치 틱, $T$ 이동 틱. 절대 시각에 도착하여도 하역이나 휴식이 완료되지 않으면 재사용할 수 없다. 실제 트랙터와 트레일러의 release 시각이 다를 수 있다. 공개 픽업·배송 선행관계 및 동일 차량 제약의 구현 참고: https://developers.google.com/optimization/routing/pickup_delivery ; 기존 EU 운전/휴식 제약은 동일하게 유지하고 법령 해석은 공식 원문 https://eur-lex.europa.eu/eli/reg/2006/561/oj 에서 별도 검증한다. 본 보고서에서 규칙의 현재 법적 완전성을 인증하지 않는다.

### 1.3 요청 공개와 비선견성

$\mathcal F_t$ = t까지 외부에서 공개된 주문, 실제 도착/완료/고장/재고 관측, 현재 상태, 고정 훈련 자료와 정책 자신의 난수의 정보 집합. 요청 후보 $J_t=\{j:a_j\le t,\ j\text{ 미완료 및 미예약}\}$.

$$\mathcal C_t=\{(i,h,P): A_i(t)=A_h(t)=1,\ P\subseteq J_t,\ \operatorname{Legal}(i,h,P,S_t)=1\}.$$

S_t는 현재 실제 판 상태이며, Legal은 픽업·배송 순서, 현재 화물, 정차별 용량·시간·휴식 및 동시 사용 금지에 대한 기존 검증 함수이다. 확정 정책은 $\pi_t(\mathcal F_t)\in \mathcal C_t\cup\{\mathrm{hold}\}$이며 미래의 난수·작지 공개·실제 순회 종료시간을 읽지 않는다. 미실현 D의 점추정이나 조건부 분포는 과거로 추정한 경우에만 허용한다. 확정된 배차를 다시 빼앗거나 순간이동하지 않는다. 대기열을 유지할 수 있는 TAKT와 도착 즉시 수락/거절하는 논문 문제는 별개의 실험군으로 둔다.

실제 점유시간의 구성(본 연구용 분해):

$$D_{iP}=D_{empty}+D_{load}+D_{drive}+D_{queue}+D_{unload}+D_{rest}+D_{other}.$$

각 항은 틱이고 서로 중복되지 않도록 사건 분류한다. 귀속 가능한 트랙터 점유와 트레일러 점유는 별개 구간으로 기록한다. 빈 복귀를 없애는 정책에서는 최종 위치가 달라지므로 미래 호환 간선까지 달라진다. 이와 같은 공간 의존성은 Özkan–Ward(2020), Stochastic Systems 10(1):29–70의 연구 동기와도 일치한다: https://doi.org/10.1287/stsy.2019.0037 . 그러나 그들의 시장 점근 결과도 공장 BOM 장부 보장은 아니다.

## 2. 경쟁비율과 세 종류의 오프라인 정답지

### 2.1 정수 확정시간 모형

요청 j 공개시점 a_j, 자원 i가 호환되면 $(i,j)\in E$, 선택 변수 $x_{ij}\in\{0,1\}$, 보상 $r_i\ge0$ (매칭당 보상단위), 공통 점유 d(시간 단위 또는 틱). 한 요청에 최대 한 자원:

$$\max \sum_j\sum_{i:(i,j)\in E}r_i x_{ij},\qquad
\sum_i x_{ij}\le1,$$
$$ \sum_{j:a_j\le t<a_j+d}x_{ij}\le c_i \quad(\forall i,t). $$

단일 재고는 c_i=1. 구간을 [a_j,a_j+d)로 정의하므로 t=a_j+d에 다시 사용할 수 있다. LP 완화에서는 $0\le x_{ij}\le1$. 해당 문제와 증명용 LP: Delong 등, https://arxiv.org/pdf/2110.07084 (2절). 실제 게임의 위치·트레일러·BOM 제약은 이 식에 추가되어야 한다.

### 2.2 확률시간과 경쟁비율 분모

$D_{ij}\sim F_i$, $F_i(u)=\Pr(D_i\le u)$ (무차원 CDF); 같은 자원에서 사용마다 독립이고 요청과 무관하다고 가정한 문헌 모형. 미래 요청 순서 I가 미리 고정된 adversary, 알고리즘의 난수와 독립.

$$ \rho(A)=\inf_{I:\mathbb E R_{OPT}(I)>0}
\frac{\mathbb E_{\omega,\xi}[R_A(I,\omega,\xi)]}
{\mathbb E_\omega[R_{OPT}(I,\omega)]} . $$

$\omega$ 외생 점유 실현, $\xi$ 정책 난수, R 누적 비음수 가산 보상. 비율의 기대값이 아니라 기대값의 비율이며, 0 분모는 제외 또는 별도 보고한다. 출처: https://arxiv.org/pdf/2002.02430 (1절), https://arxiv.org/abs/2610.01993 (2절).

| 이름(반드시 구분) | 미래 요청 | 미실현 점유시간 | 목적 |
|---|---|---|---|
| ONLINE | 모름 | 모름 | 운영 후보 |
| OPT-SEQ(요청 선견 최적 정책) | 앎 | 배정 전에 모름. 공개 방식은 논문별 확인 | Goyal 등의 이론 경쟁비율 분모 |
| OPT-PATH(실현 경로 선견 최적) | 앎 | 모든 외생 실현 앎 | 합성/작은 판의 강한 오프라인 상한 |
| LP-UB(완화 상한) | 모형에 따라 수요 확률 또는 도착 정보 | 확률적 점유를 평균 제약으로 사용 | 정수 가능해가 아닌 상계 |

OPT-PATH는 항상 동일 제약을 만족해야 하며, 미래를 안다고 release 전에 화물을 처리할 수 없다. 최대화에서는 $\mathbb E OPT_{\rm PATH}\ge OPT_{\rm SEQ}$; 비용 최소화에서는 방향이 반대이다. 확률 모형에서 OPT-PATH에 대한 상수 보장이 불가능할 수 있다는 점은 Goyal 등 Appendix H.1에서 명시한다. Goyal의 실현 점유시간은 반환시 관측, Bei 등의 2026 프리프린트는 사용 선택 이후 관측이라는 기술을 사용한다. 정보 시점 차이를 보존한다. 출처: https://arxiv.org/pdf/2002.02430 ; https://arxiv.org/abs/2610.01993 .

따라서 본 보고서의 합성 실험은 고정된 실현 경로를 최적화한 OPT-PATH와 온라인 비교이며, 확률시간 논문의 OPT-SEQ 정리를 재현한 실험은 아니다.

### 2.3 이론 보상과 기존 비용 장부는 다르다

내부 정의를 유지하는 기본 평가:

$$C_\pi=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm inventory}+C_{\rm other},$$
$$C_{\rm idle}=\sum_{p,t}c_p^{idle}\,1\{\text{수요 존재, 재료 부족으로 배치 시작 불가}\},$$
$$C_{\rm late}=\sum_{j:\,close_j\le H}q_jc_j^{late}\max(close_j-due_j,0),$$
$$OTIF=\frac{\sum_{j\in J_H}1\{close_j\le due_j\}}{|J_H|},\quad
J_H=\{j:due_j\text{가 평가 구간 안에 있음}\}.$$

$c_p^{idle}$ 비용단위/틱, $c_j^{late}$ 비용단위/(개·틱), q_j 개, H 종료틱. 분모가 0이면 NA. 다른 정지 원인 포함 여부와 장부 상세 조건은 실제 엔진 원본으로 확인해야 한다. 내부 요약은 정지 비용을 수요가 있어도 배치 시작 불가한 틱으로 기술하므로 엔진 동작을 임의로 축소하지 않는다. 임금·연료·감가·재고·통행료 등 나머지 항을 고정한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

현재 장부는 종료 때 열려 있는 작지의 이미 누적된 지각을 집계하지 않는 의심 결함이 있다. 이 비교에서는 **원 장부를 수정하지 않는다**. 별도 민감도 팔에서만 아래 보조 장부를 표시한다.

$$ C_{\rm late}^{accrued}=C_{\rm late}+
\sum_{j:\,close_j>H\ {\rm or\ open}}q_jc_j^{late}\max(H-due_j,0). $$

이는 기존 미완료 지각에 대한 가상 집계 대안이며, 미래 실제 지각 총액이나 논문의 보상과 동치 아님. 내부 근거: 위 프로젝트 브리프 4번 잠정 발견.

비용 개선은 $(C_B-C_A)/C_B$로 보고하고, $C_B>0$인 시드만 그 비율에 사용한다. OTIF 차이는 퍼센트포인트. 절감액을 매칭 보상처럼 사용하려면 동일한 기준 정책 C_0에 대해 $R_\pi=C_0-C_\pi$로 정의할 수 있지만 음수일 수 있고 매칭별 가산성도 일반적으로 없다. 이때 $\rho$ 정리를 사용하지 않는다. 오프라인 최적비용은 lower bound, 비용차 $C_\pi-C^*_{\rm PATH}$ 및 gap을 별도 기재한다.

## 3. 정책 유도: 탐욕, 주기 순위, 상관 선택, 대량 재고

### 3.1 Greedy

공개 j와 현재 호환·유휴 자원 집합 $S_j$에서 $i^*=\arg\max_{i\in S_j}r_i$. 집합이 비면 거절. $x_{i^*j}=1$로 확정 후 d 동안 제외한다. 동점 규칙을 고정한다. 정점 가중·공통 확정 d에서 1/2 보장. 직관을 엄밀하게 확인하는 충전 증명: 오프라인 매칭 j가 온라인에서 더 작지 않은 가중치의 매칭으로 처리된 경우 그 온라인 매칭에 충전; 그렇지 않고 i가 사용 중인 경우 i를 점유한 앞선 온라인 매칭에 충전한다. 같은 i의 오프라인 시작 간격은 d 이상이므로 온라인 한 점유구간에 뒤의 오프라인 매칭은 최대 하나, 현재 요청에 대한 충전도 최대 하나다. 따라서 OPT≤2ALG. 2자원·2요청에 첫 요청은 둘 다, 다음 요청은 먼저 선택한 자원만 가능하고 d≥2인 예에서 1 대 2로 타이트하다. 이는 본 보고서가 정리의 논리를 재구성한 것. 원문: https://arxiv.org/pdf/2110.07084 (1절).

확률시간·자원별 i.i.d. 모형에서 Gong 등(2022), Management Science 68(7):4772–4785는 myopic에 1/2를 증명한다(2021 온라인 공개). 후속 Baek–Wang(2026), Operations Research Letters, article 107480은 단위시간 반환확률 $p=\min_i\Pr(D_i=1)$에 대해 greedy의 보장을 $1/(2-p)$로, 기하 분포에서는 $(1+p)/2$로 개선했다. 후자의 타이트성도 제시한다. 출처: https://doi.org/10.1287/mnsc.2021.4134 ; https://doi.org/10.1016/j.orl.2026.107480 ; 저자 공개 원문 https://arxiv.org/abs/2304.03377 . p는 30초 틱을 택할 때의 해당 분포 질량이지 29대 전체 유휴율이 아니다. 관측 자료에서 1틱 복귀가 거의 없거나 요청·혼잡에 의존하면 그 이점을 주장할 수 없다.

### 3.2 Ranking 및 Periodic Reranking(PR)

Karp–Vazirani–Vazirani(1990), STOC pp.352–358의 비재사용 비가중 이분 매칭 Ranking: 무작위 순열을 처음 한 번 뽑고 가장 높은 순위의 가능한 자원을 쓴다. 보장 $1-1/e$. 원 논문 https://doi.org/10.1145/100216.100262 ; 저자 공개 https://people.eecs.berkeley.edu/~vazirani/pubs/online.pdf .

Delong 등은 공통 d에 따라 구간 $k(j)=\lfloor(a_j-a_0)/d\rfloor$를 만들고 각 구간마다 독립 $y_{ik}\sim U[0,1]$를 부여한다. $g(y)=\exp(\beta(y-1))$,

$$i^*=\arg\max_{i\in S_j}r_i(1-g(y_{ik(j)})),\quad\beta=0.89.$$

가중치 r_i가 같으면 작은 y가 우선인 고정 순열과 같다. 실제 반환만 가용 집합에 더한다. 비재사용(d가 전체 구간 이상)일 때 perturbed greedy로 환원한다. 공통 d의 한 주기 안에서는 한 자원이 최대 한 번 매칭되므로 구간 내 상관을 유지할 수 있다. 너무 자주 순위를 새로 뽑으면 최악 조건에서 탐욕의 1/2 수준에 머물 수 있다. 증명은 매칭 보상 r_i를 $r_i g(y)$와 $r_i(1-g(y))$로 나누어 이중 인증을 구성한다. 정리 1의 하한 약 0.589(본문 세부 인증 약 0.5893)이며 LP 완화에 대한 보장이다. 출처: Delong, Farhadi, Niazadeh, Sivan, Udwani, Mathematics of Operations Research 49(3):1825–1854 (2024 권호, 2023 온라인), https://doi.org/10.1287/moor.2022.0242 ; 알고리즘 1 및 3절 https://arxiv.org/pdf/2110.07084 .

TAKT 구현 제안: 계획 중인 평균/중앙 점유시간을 참조 주기 d0로 동결할 수 있지만 이는 PR-inspired라는 별도 정책이다. 임의의 확률 D, 자원별 d_i, 여러 요청이 같은 틱에 공개되는 판, 이동하는 가용 위치, BOM 보상에 동일 정리가 성립한다는 증거는 not found. 요청 수가 아니라 물리 시간을 기준으로 순위 구간을 재생하고 모든 차량의 순위를 함께 갱신한다.

### 3.3 Online Correlated Selection(OCS)에서 OCR/OPD로

Fahrbach–Huang–Tao–Zadimoghaddam(2020 프리프린트, JACM 69(2022), article 45)의 비재사용 edge-weighted OCS는 반복 제안 쌍에서 선택을 음의 상관으로 연결하여 0.5086을 얻는다. 이는 비재사용 문제의 결과이며 재사용 보장이 아니다. 출처: https://arxiv.org/abs/2005.01929 ; https://research.google/pubs/edge-weighted-online-bipartite-matching/ .

Delong 등 4절의 재사용 OCR은 최대 2개 자원 제안 Q_j를 받는다. 제안과 실제 매칭은 구별한다. 이전 제안의 무작위 선택을 기억하되 점유 창 d-1만 유효하다. 단일 제안이면 이를 선택하고 기억을 지운다. 두 개면 1/2 확률로 송신/수신 역할을 정한다. 송신에서는 균등 선택하고 독립 균등 표식 대상의 선택 여부를 기록, 다른 대상의 상태는 초기화한다. 수신에서는 표식 대상을 균등으로 정해 직전 선택 대상이면 상대를, 직전 미선택이면 자신을, 정보 없으면 균등 선택한다. 두 대상의 기억을 초기화한다. 원문 Algorithm 2 및 4.1.2의 서술을 함께 확인할 것: 공개 PDF의 의사코드는 미선택 분기를 명시적으로 표시하지 않는 반면 본문 설명은 명시한다. 작은 테스트에서 선택 확률을 반드시 대조한다. 출처: https://arxiv.org/pdf/2110.07084 pp.17–18.

정리의 핵심을 재구성하면, $p^i_j$는 자원 i의 j에서의 가용 확률, $\Delta\mu^i_j$는 새 제안으로 생기는 기대 매칭 수(확률), $j'$는 i가 마지막 제안된 시점, $u^i_j=p^i_{j'}-\Delta\mu^i_{j'}$는 앞 제안에서 가용했지만 매칭되지 않은 확률, $q^i_j=p^i_j-u^i_j$는 재사용으로 되돌아온 부분이다. $j'>j-d$인 두 자원 제안에서

$$\Delta\mu^i_j\ge \frac{p^i_j}{2}+\gamma u^i_j
=(\tfrac12+\gamma)u^i_j+\tfrac12q^i_j,\quad\gamma=1/32.$$

재사용 기한을 지난 첫 제안에서는 q=p. 가중 primal-dual의 분할:

$$ \Delta\beta_j^i=r_i[\beta_1 q^i_j/2+\beta_2(\Delta\mu^i_j-q^i_j/2)],$$
$$ \Delta\alpha^i_j=r_i[(1-\beta_1)q^i_j/2+(1-\beta_2)(\Delta\mu^i_j-q^i_j/2)].$$

합은 $r_i\Delta\mu_j^i$이다. 후보 집합 Q는 현재 요청의 전체 호환 이웃에서 크기 1 또는 2를 검토하여 $\sum_{i\in Q}\Delta\beta^i_j$ 최대가 되도록 선택한다. 이 제안 과정은 OCR의 실현 난수를 읽지 않으며, OCR이 선택한 자원이 실제 가용하면 매칭하고 아니면 매칭하지 않는다. 실제로 유휴인 두 차량만 골라 번갈아 배정하는 휴리스틱과 다르다. 작은 인스턴스에서는 각 제안 역사와 가능한 송수신 난수 분기를 확률가중해 $\Delta\mu,p,q$를 계산할 수 있다. 원문 4.2의 factor-revealing LP에서 $\beta_1=\Gamma=(3+4\gamma)/(6+6\gamma)$, $\beta_2=1/(2+2\gamma)$가 가능하고 $\Gamma=50/99=0.50505\ldots$이다. 출처: https://arxiv.org/pdf/2110.07084 (Algorithm 3, pp.23–26). 정리의 $\gamma$는 경험적 상관계수가 아니라 위 확률 보강 계수다.

본 보고서 7~8절에서는 전체 OPD가 아닌 실제 가능한 차량만 회전 선택하는 C 휴리스틱을 명시적으로 시험했다. 정확한 OPD의 공식 실행 저장소 및 29대 실측 결과: not found. C 결과로 OPD 정리를 반증했다고 해석하지 않는다.

### 3.4 대량 재고: Balance, RBA, G-ALG

Goyal–Iyengar–Udwani(2025), Operations Research 73(4):1897–1915, https://doi.org/10.1287/opre.2021.0695 ; 저자 원문 v7 https://arxiv.org/pdf/2002.02430 .

각 유형 i에 서로 교환 가능한 c_i대가 있다. Balance는 남은 재고 비율을, RBA(Rank Based Allocation)는 각 단위 k=1,...,c_i에 고유한 계산상 순번을 부여하고 가장 높은 가용 순번 $z_i(t)$를 사용한다.

$$ \text{Balance}_i=r_i(1-e^{-y_i(t)/c_i}),\quad
\text{RBA}_i=r_i(1-e^{-z_i(t)/c_i}). $$

$y_i$는 가용 대수, $z_i$는 가장 높은 가용 순번(빈 집합이면 배제), r_i는 매칭당 보상. 단순 대수 대신 반환과 순번을 활용하여 가용 재고의 구조를 반영한다. 모든 유형에서 $c_{\min}=\min_i c_i\to\infty$가 핵심이다.

분포를 아는 경우 G-ALG의 유체 근사: 단위 k의 가용분수 $Y_{ik}$를 초기 1로 두고 과거 요청 s에서 쓴 분수 $b_{ik,s}$ 중 반환된 기대 분수를 더한다.

$$Y_{ik}(t^-)=Y_{ik}((t-1)^+)+
\sum_{s<t}b_{ik,s}[F_i(a_t-a_s)-F_i(a_{t-1}-a_s)].$$

가용한 가장 높은 k를 찾고 RBA 점수 최대 유형에서 현재 요청의 남은 분수와 가용분수의 최솟값만큼 할당한다. $x_{it}=\sum_k b_{ik,t}$이며 $\sum_i x_{it}\le1$. Sample G-ALG는 분수 해를 확률 $x_{it}/(1+\delta_i)$, $\delta_i=\sqrt{\log c_i/c_i}$로 뽑고 실제 가용 대수가 있을 때만 정수 배정한다. 원문 정리 2:

$$\rho\ge 1-\frac1e-O\!\left(\sqrt{\frac{\log c_{\min}}{c_{\min}}}\right),\quad c_{\min}\to\infty.$$

극한 0.632120...은 최적 경쟁비율. RBA는 분포를 직접 모르고도 특정 분포군(제한 조건의 IFR, 지수·특정 Weibull, 지지집합 $\{d_i,+\infty\}$ 두 점 등)에서 점근 보장을 얻지만 일반 분포에 대한 단순 RBA 보장은 이 논문에서 확보하지 않았다. Balance의 특정 $g(x)=e^{-x}$는 반례로 0.626 미만이다. 출처: https://arxiv.org/pdf/2002.02430 (Theorems 1, 2, 13, Algorithms 1–2, Appendix A/E).

29는 총 차량 수이지 c_min이 아니다. 호환성이 트랙터, 트레일러, 현재 위치, 운전 가능시간에 따라 분리되면 각 유형의 유효 가용량은 작다. 실제 c_min과 분포의 독립성 검증: not found. 위 점근식에 29를 대입하여 보장 63.2%라고 발표하지 않는다. 특히 O(·)에 상수가 숨겨 있으므로 임의의 유한재고 수치 하한을 계산하지 않는다.

### 3.5 알려진 비동일 도착 분포(KAD)와 LP

Dickerson, Sankararaman, Srinivasan, Xu(2021), ACM Transactions on Economics and Computation 9(3), article 13, https://doi.org/10.1145/3456756 ; 저자 원문 https://jpdickerson.com/pubs/dickerson21allocation.pdf . 2018 AAAI 판 https://doi.org/10.1609/aaai.v32i1.11477 은 abstract의 adaptive/non-adaptive 분류가 최종판과 다르므로 최종판 정리 1~3을 우선한다. 주어진 NJIT 시드 https://digitalcommons.njit.edu/fac_pubs/3835/ 는 서지와 초록을 확인했지만 원문은 저자 사이트에서 읽었다.

시간 t에 요청 유형 v의 알려진 도착확률 $p_{v,t}$, $\sum_v p_{v,t}\le1$, 시점 사이 독립. e=(u,v)의 보상 w_e≥0, 점유시간 C_{e,t}의 알려진 분포. $x_{e,t}$는 매칭 확률(분수). LP:

$$\max \sum_{e,t}w_e x_{e,t},\quad
\sum_{e\in E_v}x_{e,t}\le p_{v,t},\quad x_{e,t}\ge0,$$
$$\sum_{t'<t}\sum_{e\in E_u}x_{e,t'}\Pr(C_{e,t'}>t-t')
+\sum_{e\in E_u}x_{e,t}\le1.$$

E_v/E_u는 해당 요청/자원의 간선 집합. 마지막 식은 기대 점유 재고의 상한이며 실현 정수 일정이 아니다. 최적 x*에 따라 현재 요청의 후보 확률을 만들고 가용 확률 b_{e,t}를 과거 분포 시뮬레이션으로 추정한다. 예컨대 목표 주변확률 $x^*_{e,t}/2$를 위해, 가용 시 $\frac{x^*_{e,t}}{2p_{v,t}b_{e,t}}$ 확률을 배분한다. 이전 선택의 주변확률이 절반이면 LP 용량식에 의해 b≥1/2, 합이 1 이하라 가능하다. 실제 추정오차를 반영하여 $1/2-\epsilon$을 보장하는 정책을 논문에서 구성한다. 이 정책은 미래 요청의 실제 실현이 아니라 사전에 알려진 도착 분포를 이용한다. 최종판의 non-adaptive는 정책 선택 확률의 사전 계산을 뜻하며, 실제 가용 여부를 무시한다는 뜻이 아니다.

정리 1: LP 대비 $1/2-\epsilon$. 정리 2: 같은 LP 대비 어떤 adaptive 정책도 $1/2+o(1)$을 넘는 보장을 할 수 없음. 정리 3: 공통 확정 점유시간 특수 경우에도 non-adaptive에 해당 상계. 이는 OPT-SEQ 대비 공통 확정 d의 PR 0.589와 모순되지 않는다. adversarial fixed sequence와 알려진 확률 도착, LP 상계의 차이 때문이다. 출처: 위 ACM 논문 2~4절.

## 4. 이론 결과 표 및 성립하지 않는 확장

| 출처(저자/연도/학술지) | 모형과 분모 | 보고 수치 | TAKT 적용 판정 |
|---|---|---|---|
| Karp, Vazirani, Vazirani, STOC 1990, https://doi.org/10.1145/100216.100262 | 비재사용, 비가중, 고정 요청 순서, 오프라인 매칭 | Ranking 1−1/e≈0.6321 | 참고, 재사용/위치 이동에 그대로 적용 금지 |
| Delong et al., MOR 49(3), 2024, https://doi.org/10.1287/moor.2022.0242 | 단위 재고, 모든 사용 동일 확정 d, 정점 보상, LP/오프라인 | greedy 0.5, PR 0.589, OPD 50/99≈0.50505 | 제한된 회귀 시험만 보장 |
| Gong et al., Management Science 68(7), 2022, https://doi.org/10.1287/mnsc.2021.4134 | 자원별 독립 점유 분포, 요청 선견 최적 정책 | myopic 0.5 | 요청 의존 점유시간으로 일반화할 경우 비자명 보장 없다는 결과 주목 |
| Goyal et al., Operations Research 73(4), 2025, https://doi.org/10.1287/opre.2021.0695 | 자원 유형별 c_min→∞, 독립 점유, 분포를 아는 Sample G-ALG, OPT-SEQ | 1−1/e−O(sqrt(log c_min/c_min)), 극한 0.6321 | 29 총대수는 전제 불충족 가능 |
| Dickerson et al., ACM TEAC 9(3), 2021, https://doi.org/10.1145/3456756 | 알려진 독립 KAD, 점유분포 간선·시점 의존 가능, LP 상계 | 0.5−ε, 같은 LP의 adaptive 상계 0.5+o(1) | 분포 훈련·고정 위치 전제 확인 필요 |
| Lowalekar, Varakantham, Jaillet, AAMAS 2020, https://hdl.handle.net/1721.1/128924 | 초기 depot 복귀, 여러 요청 그룹, 삼분 구조 | 용량 2: 0.31767; 일반 용량 κ: γ=(1−γ)^(κ+1) | 그룹 운송 연구의 별도 모형, BOM/이동 후 재배치 보장 아님 |
| Baek, Wang, OR Letters 2026, https://doi.org/10.1016/j.orl.2026.107480 | 자원별 독립 점유, OPT-SEQ | greedy 1/(2−p); 기하 분포 (1+p)/2 | 반환 질량 p를 실제로 검증해야 함 |
| Bei, Tang, Wu, arXiv 2026-10-01, https://arxiv.org/abs/2610.01993 | 단위 재고·자원별 i.i.d. 확률 점유, OPT-SEQ | 고정 Ranking 비가중 (5−2√3)/3≈0.511966; 가중 환원 0.500034(독립 표본 접근 필요) | **프리프린트**. 동료심사 출판 not found. 요청 의존·BOM 보장 아님 |

2026년 신규 결과는 기존 MOR의 열린 질문을 일부 좁힌다. 자원마다 다른 확정시간도 점질량 분포로 포함하는 비가중 Ranking 보장을 제시한다. 그러나 고정 호환 그래프, 자원별 i.i.d. 독립성, 즉시 배정이라는 가정은 여전히 있다. MOR 2024에서 1−1/e를 단위 재고 일반 문제에서 얻는 것은 열린 문제였으며, 조사일 기준 해당 모형의 일반 최적값을 확정할 후속 동료심사 증거는 not found. 근거: https://arxiv.org/pdf/2110.07084 (5절); https://arxiv.org/abs/2610.01993 .

### 4.1 실패하는 확장: 구성적 반례(직접 유도)

**위치 내생성.** 자원 1대가 A에 있고 t=0에 A→B 요청 한 개, 이후 t=1,...,m에 A→A 요청 m개, 점유시간 1, 빈 차 재배치 금지. 탐욕이 첫 요청을 수락하면 B에 남아 1개, 선견 정책이 첫 요청을 거절하면 m개. 비율 1/m→0. 이 직접 만든 예는 독립·동일 점유시간이어도 배정이 위치 호환성을 내생화하면 기존 1/2 충전 증명이 성립하지 않음을 보인다. 실제 판에서는 빈 차 재배치가 가능할 수 있으므로 이를 금지하는 것은 명시적 대안 가정이며 실제 게임의 일반적 하한을 주장하지 않는다. 공간 가용성의 필요성에 대한 관련 문헌: https://doi.org/10.1287/stsy.2019.0037 ; 택시 원 논문도 이동 후 위치 변화를 한계로 명시 https://jpdickerson.com/pubs/dickerson21allocation.pdf (1절, 6절).

**요청 의존 점유.** 한 차량에 첫 작업 100틱, 다음 시점부터 각 1틱인 99개의 동등 가치 요청이 온다면 즉시수락 greedy는 1, 미래를 아는 정책은 99. 보통의 자원별 i.i.d. 모형과 다르다. Gong 등의 요청 유형 의존 점유에 대한 비자명 보장 부재와 일관된 예시. https://doi.org/10.1287/mnsc.2021.4134 .

**BOM 보완성.** 한 배치에 A 1개, B 1개가 모두 필요하고 현재 둘 다 0개라고 하자. 배치를 완료하면 정지/지각비용 100을 줄이는 단순 창을 가정한다. 배송 집합 S에 대한 절감 함수는 $f(\varnothing)=f(\{A\})=f(\{B\})=0$, $f(\{A,B\})=100$. B의 한계값 $f(\{B\})-f(\varnothing)=0$이나 $f(\{A,B\})-f(\{A\})=100$이다. 가산 보상은 아니고 한계값 감소 조건에도 위배한다. 두 후보 중 즉시 값이 1인 외부 배송을 매번 우선하면 조립 배치를 놓칠 수 있다. 100과 1은 증명을 위한 가상 비용단위이며 측정값이 아니다. 모든 부품이 있어야 배치를 시작하는 내부 조건 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . OCS의 비재사용 edge-weighted 정리로 이러한 보완적 보상을 보증할 수 없다: https://arxiv.org/abs/2005.01929 .

**트레일러와 트랙터 결합.** 트랙터 2대, 적합 트레일러 1대, 한 번에 2대 배정 가능하다고 잘못 계산하면 실제 실행 불가. 반대로 drop-trailer 후 트랙터가 먼저 풀리면 트레일러 점유 종료까지 트랙터를 막는 모델은 지나치게 비관적이다. 본 연구의 테스트 사례. 두 자원의 구간과 재연결 가능성으로 표현하고 각 정차에서 재계산한다.

결국 비선견 배차가 기존 장부의 비용을 일정 비율 이하로 제한한다는 보장은 not found. 현재 추정된 평균 트럭 시간 가치나 value/time 점수를 논문 r_i로 치환하는 것은 가산성과 독립성 입증 전에는 정당하지 않다.

## 5. 출판물의 수치 실험 및 의미

### 5.1 택시 연구: 30대 사례

Dickerson 등(2021), ACM TEAC 9(3), article 13, 5절 저자 원문 https://jpdickerson.com/pubs/dickerson21allocation.pdf .

| 설정 | 저자 보고 |
|---|---|
| 데이터 | 2013년 NYC Yellow Cabs, 1월 31일, 훈련 12일/시험 19일 |
| 차량 | 무작위 30대 |
| 시간 | 하루 288개, 각 5분 |
| 요청 유형 | 출발·도착 셀 조합, 약 550개 |
| 공간 | 논문은 셀 약 4 miles 및 좌표 0.15° 간격이라고 기술. 물리 거리와 경위도 간격 설명은 그대로 인용 수치로만 보존하며 본 연구의 지도 환산에 쓰지 않음 |
| 가정 | 각 차량은 매번 동일 초기 도킹 위치로 복귀. 모든 매칭 점유시간을 동일 독립 분포로 근사(정규 또는 power-law) |
| 보상 | $w_e=\max(L_1-0.5 L_2,0)$; L1 운송 거리, L2 도킹 이동 거리의 저자 정의. 통화가 아니라 거리 기반 가중치 |
| 정책 | GREEDY, UR-ALG, ALG-LP, ALG-SC-LP, ε-GREEDY(ε=0.1) |
| 성과 | LP 기반 정책은 LP 최적값 대비 약 0.5~0.7. 저자 그래프에서 균등 무작위보다 높고 분포를 활용하면 greedy보다 높음 |
| 점유 | 대부분 약 2~3 타임스텝 부근, 긴 꼬리. 정확한 원시 히스토그램은 not found |
| 민감도 | 해당 설정에서 정규 vs power-law 차이가 작았다는 저자 해석. 모든 차량 환경에 일반화할 수 없음 |

모든 표 항목 출처: 동일 논문 5.1~5.2, Fig.1~6, Discussion, https://jpdickerson.com/pubs/dickerson21allocation.pdf . 개별 시험일별 정확한 정책 수치 CSV, 표준오차, 훈련 분할 시드, 다른 목적의 실제 29대 자동차 공장 효과크기: not found. 자료는 완료된 택시 운행 기록이지 미수락 수요의 전수 기록이 아니다. 직접 원자료로 배차 반사실을 복원하려면 별도 가정이 필요하다.

이 결과는 TAKT의 빈 복귀 제거와 특히 다르다. 택시는 초기 도킹 위치 복귀로 공간 전이를 제거한 상태에서 비교했다. 현실적인 이동 후 위치 변화를 본문이 후속 과제로 인정한다(6절). 따라서 대수가 비슷하다는 이유만으로 결과를 이전하지 않는다.

### 5.2 대량재고 논문의 합성 수치

Goyal 등 저자 원문 Appendix I, Tables 4~6의 발췌 숫자를 정리하였다. 표의 모든 분모는 저자가 구성한 기대 LP 상한이다. 각 행은 저자 보고 RBA/Balance/Greedy/Sample G-ALG의 평균 성능 비율, 각 숫자는 무차원이다. 해당 Appendix에는 20×100 trials, 표 4~6의 비율 표준편차는 Sample G-ALG 외 알고리즘에서 0.0001 미만, Sample G-ALG는 0.01 미만이라고 기술되어 있다. 이 표준편차 표현을 본 연구에서 독립 검증하지 않았다. 출처: https://arxiv.org/pdf/2002.02430 pp.85–87.

| 시나리오 | c/분포 | RBA | Balance | Greedy | Sample G-ALG |
|---|---|---:|---:|---:|---:|
| Table 4, n=5, κ=1, normal arrivals only | 5, two-point | .72485 | .72485 | .58894 | .51290 |
| 동일 | 5, exponential | .99010 | .99320 | .96480 | .98907 |
| 동일 | 15, two-point | .79477 | .79477 | .61379 | .61920 |
| 동일 | 15, Weibull | .99990 | .99980 | .98440 | .99990 |
| Table 6, n=20, κ=1 | 5, two-point | .73806 | .72307 | .68854 | .63820 |
| 동일 | 5, exponential | .96750 | .96650 | .97510 | .91201 |
| 동일 | 25, two-point | .76864 | .74169 | .69747 | .75311 |
| 동일 | 25, Weibull | .95822 | .94865 | .96916 | .95812 |

n은 유형 생성의 크기 파라미터, c는 유형별 용량, κ는 생성 분포의 쏠림 파라미터. Appendix I.1의 정상 요청 간선 발생식은 지수 가중치 $\exp(-\kappa|\ell-(n-k+1)|)$를 사용하며 burst는 별도 유형을 지정한다. 원문 숫자는 일부 조건에서 greedy가 이론 보장을 가진 알고리즘보다 실제로 우수할 수 있음을 보여 준다. 평균 성능과 최악 경쟁비율은 다른 양이다. 완전한 원시 실험 로그·저자의 실행 가능한 코드: not found. 이 표는 출판물 자료를 가져온 것이며 8절 자체 실험과는 별개이다.

## 6. 공개 코드·데이터·작은 인스턴스 생성기

| 자원 | 위치 | 사용 범위/한계 |
|---|---|---|
| PR/OCR/OPD 공개 의사코드 | https://arxiv.org/pdf/2110.07084 Algorithms 1–3 | 이론 모델 구현. 저자 공식 실행 저장소 not found |
| RBA/G-ALG/Sample G-ALG 및 합성 생성 사양 | https://arxiv.org/pdf/2002.02430 Algorithms 1–2, §6, Appendix I | 독립 CDF 모형·분수/정수 비교 |
| KAD LP 및 시뮬레이션 방법 | https://jpdickerson.com/pubs/dickerson21allocation.pdf §2–5 | 수요 확률·점유 분포를 훈련에서 고정 |
| NYC TLC 공식 trip data | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page | pickup/dropoff 시간·위치, 거리·운임. TLC 정확성 보증 없음 |
| Taxi zone 데이터 | https://data.cityofnewyork.us/Transportation/NYC-Taxi-Zones/8meu-9t5y/data_preview | 위치 호환 및 OD 전이표 |
| 2010–2013 역사자료 | Donovan, Work (2016), University of Illinois Data Bank, https://doi.org/10.13012/J8PN93H8 ; https://databank.illinois.edu/datasets/IDB-9610843 | 697,622,444 운행 기록과 시간/좌표 필드 및 압축 해제 코드. 공개 ID의 재식별 시도 금지; 신규 합성 차량 ID 사용 |
| 논문 2013 데이터 원 출처 | http://www.andresmh.com/nyctaxitrips/ ; FOIL 공개 기록 https://chriswhong.com/open-data/foil_nyc_taxi/ | 원 논문이 인용한 경로와 공개 기록. 해당 원 다운로드 완전 재현은 not found |
| Google OR-Tools | https://github.com/google/or-tools ; https://developers.google.com/optimization/routing/pickup_delivery | 픽업-배송, 시간창, 용량 제약. 일반 경로 탐색 결과는 최적 인증과 별개 |
| SciPy MILP | https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html | 본 실험의 정수 흐름 오프라인 정답지 |
| Li–Lim PDPTW | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ | 공개 약 100~1000개 정차 사례, pickup/delivery 쌍, 차량 수/거리 목적. 그대로 장부 비교하면 안 됨 |
| Manhattan replay 예시 | https://github.com/MatsNissen-Lie/ride-sharing-simulator | 공개 README에서 배치 배정·재배치·oracle 분리 및 MIT 표시 확인. 코드 실행/검증 not found |
| NOMAD-RPS | https://github.com/BUILTNYU/ridepooling | 공개 운송 모의실험/요청 생성기. NYU non-commercial research license라는 제한. 실제 상용 통합 승인 별도 |
| 본 보고서 자체 생성기 | 10절 전체 코드 | 독립 합성 입력·작은 전수 탐색·29대 정수 정답지, 다른 파일 설치 필요 없음 |

택시 데이터 적용 제안: (1) 공개 원자료의 시간/OD/거리/운임 정의 확인; (2) 이전 기간으로만 분포 추정, 중복·음수·종료 전 시작 오류 처리 및 제외 건수 기록; (3) 실제 수요 도착과 픽업의 차이는 관측되지 않으므로 pickup 시각을 release로 삼는 것은 명시적 대리 가정; (4) $\widehat F_{g,z,b}(d)=\sum 1\{D_\ell\le d\}/n_{g,z,b}$, 분모는 학습표본 수, n=0은 not found로 남기고 pooled 대안 구별; (5) 실제 결과 차량 ID를 반사실 정책에 그대로 강제하지 말고 신규 29대 동일 초기 상태를 생성; (6) 알려진 실제 여행시간은 offline에만 제공하고 온라인에는 과거 추정 분포 또는 반환 이벤트만 제공. 공개 자료 정의 근거 https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page 및 https://jpdickerson.com/pubs/dickerson21allocation.pdf . 실제 도크 대기·축하중·BOM·운전자 규칙의 보정 자료로는 taxi 데이터가 불충분하다.

## 7. 직접 실행 A — 작은 네트워크 전수 열거

이 절은 저자 논문 결과가 아닌 **본 조사에서 실제 실행한 합성 반증 시험**이다. 자세한 코드와 생성 정의는 10절. Python 및 SciPy 실행 환경에서 계산했다. 실물 데이터가 아니다.

### 7.1 정의와 정보 계약

두 노드 A=0, B=1; 2대 차량, ID0은 능력1(일반/특수 요청 모두), ID1은 능력0(일반만). 초기 위치 4가지 (0,0),(0,1),(1,0),(1,1) 전수. 요청은 t=0,1,2에 각 하나. 각각 origin, destination, skill, duration의 유한 조합을 전수 열거한다.

- static: origin 2, destination 1(실제 반환은 origin), skill 2, D=2, 총 $4\cdot4^3=256$ 사례.
- mobile: origin 2, destination 2, skill 2, D∈{1,2}, 총 $4\cdot16^3=16,384$ 사례.
- 모두 공개 즉시 수락 또는 거절, 대기/빈 재배치 불허, 차량 한 대당 한 화물, 수락 시 보상 1. 이는 실제 게임의 외부 수요나 장부를 변경한 팔이 아니라, 별도의 합성 대안 모형이다.
- 가용은 현재 위치 일치, 능력≥요구능력, 완료 시각≤현재 틱. 다음 요청의 실제 점유시간은 온라인 규칙에 전달하지 않는다.
- OPT-PATH: 상태 (j, 각 차량의 가용시각/위치)에 대한 메모이제이션 완전탐색. reject 및 모든 가능한 accept를 열거. 종료까지 얻을 수 있는 최대 수락 건수.
- G=가능 차량 중 최소 ID. S=가장 낮은 호환 능력(특수 차량 보존), 동점 ID. R=초기에 한 번 무작위 순위. P=2틱마다 새 순위. C=마지막 실제 선택이 가장 오래된 차량 우선. R/P는 무작위 순위 경우도 모두 열거하여 기대값을 정확히 구함(각 2, 4개 순위 경로). C는 OPD가 아닌 단순 상관형 휴리스틱. 전부 비선견.

$$ V(j,s)=\max\left[V(j+1,s),\ \max_{i\in \mathrm{Feasible}(j,s)}\{1+V(j+1,T_i(s,j,D_j))\}\right].$$

최종 $V(J,s)=0$, $T_i$는 해당 차량의 다음 가용시각/위치를 갱신하는 함수. 이 DP는 미래 실현을 아는 OPT-PATH이고 정책 R/P의 난수를 모르는 것은 문제가 되지 않는다(같은 최적값이 모든 정책의 상계). 출처: 본 보고서 10절 코드; 수학적 참고 https://arxiv.org/pdf/2110.07084 .

### 7.2 전수 결과

OPT=0인 사례는 비율 산출에서 제외했으며 합계에는 영향 없음. 아래 최악비율은 **해당 유한 시험 집합** 안에서의 $\min \mathbb E[ALG|I]/OPT_{\rm PATH}(I)$, 이론 전체 인스턴스의 inf와 구별한다.

| 시험 | 전체/OPT>0 | ΣOPT | ΣG | ΣS | ΣR | ΣP | ΣC |
|---|---|---:|---:|---:|---:|---:|---:|
| static | 256/238 | 404 | 394 | 402 | 398 | 398 | 394 |
| mobile | 16,384/15,232 | 28,168 | 27,240 | 27,624 | 27,432 | 27,432 | 27,304 |

| 시험 | G 최악 | S 최악 | R 최악 | P 최악 | C 최악 |
|---|---:|---:|---:|---:|---:|
| static | 1/2 | 2/3 | 3/4 | 3/4 | 1/2 |
| mobile | 1/3 | 1/3 | 1/2 | 1/2 | 1/3 |

| 시험 | S vs G 승/무/패 | R vs G | P vs G | C vs G |
|---|---|---|---|---|
| static | 10/226/2 | 10/226/2 | 10/226/2 | 0/238/0 |
| mobile | 688/14,216/328 | 688/14,216/328 | 688/14,216/328 | 96/15,104/32 |

승무패는 인스턴스별 정책 기대 수락 건수 비교. 출처: 본 조사 실행 10절. 이동 경우 G가 1/3인 실제 열거 사례:

| t | origin→destination | skill | D |
|---:|---|---:|---:|
| 0 | A→A | 0 | 2 |
| 1 | A→B | 1 | 1 |
| 2 | B→A | 0 | 1 |

두 차량 모두 A에서 출발. G는 t0에 ID0을 점유하고 이후 t1 특수 요청을 놓쳐 B에 차량이 없으므로 t2도 놓친다. OPT는 첫 요청을 ID1에, 두 번째 및 세 번째를 ID0에 배정하여 3건. P와 R의 3요청 합계가 같다고 해서 일반적으로 동치인 것은 아니다; 해당 짧은 길이에서 순위 갱신의 효과가 충분히 나타나지 않은 것이다.

이 결과는 논문의 static 정리와 모순되지 않는다. 이동 및 요청별 위치 변화가 원문 모형에서 벗어났다. 전수 범위는 2노드/3요청/2차량과 지정된 제약의 곱집합이지 모든 가능 도로망·중량·정차 구조가 아니다.

## 8. 직접 실행 B — 29대 같은 외부 입력 재생과 정수 오프라인 최적

### 8.1 생성 사양

29대(능력 1 차량 10대, 능력 0 차량 19대), 노드 0,1,2, 초기 위치 i mod 3. 32개 공개 틱, 각 틱 8 또는 10개 즉시 수락/거절 요청. 순서는 생성 순서로 고정. 요구능력 1 확률 .35, 목적지는 3노드 균등. 시드 0~14, 정책 순위 난수 시드 10000+s. 정책 난수와 수요·점유 실현을 분리. 전 시나리오에서 G/S/R/P/C가 같은 실현 요청열을 재생하고 동일 제약의 OPT-PATH를 공통 분모로 사용한다. 점유시간은 요청 실현값으로 동결(차량에 상관없이 동일, 미리 공개하지 않음). 합성 모형의 시간 단위는 임의의 추상 틱이며 프로젝트 실제 30초 시간 보정이나 24,780틱을 재현하지 않는다. 모든 수치는 본 연구의 선택값이다.

| 합성 조건 | 요청 수/시드 | 출발지 | 점유 분포 | 배정 후 위치 |
|---|---:|---|---|---|
| static | 256 | 균등 | 4틱 고정 | 출발지 복귀 |
| mobile | 256 | 균등 | 2 또는 8틱 균등 | 목적지 |
| hot | 320 | 0.7 확률로 노드0, 아니면 3노드 균등 | 3 또는 12틱 균등 | 목적지 |

PR-inspired P의 갱신 주기 4틱으로 사전 지정. 순위들은 균등 무작위 순열. 위치·능력으로 제한하고 물리 크기·법정 운전시간·BOM·외부 실제 장부는 이 합성 모형에서 구현하지 않았다. 실제 판에서 없애자는 의미가 아니다. 동일 위치에서만 즉시 수락 가능하고 빈 재배치 없음. 요청 수락 보상 1, 최종 요청이 수락된 후에도 반환까지 예약을 유지하도록 네트워크 시간축을 최대 완료시각까지 확장한다. 즉 수락 건수와 종료 전 작지 완료율은 서로 다르다. 실제 game replay/법규 검증 결과: **not found**.

### 8.2 최적해 생성

시간-공간-차량능력 노드 (g,t,z)에서 정수 흐름 $f_{g,a}\ge0$를 둔다. 대기 간선 (g,t,z)→(g,t+1,z), 합법적 요청 간선 (g,t_j,o_j)→(g,t_j+D_j,b_j) 또는 static에서는 o_j 반환, 종점 간선. 능력 g는 요구능력 이상일 때만 요청 간선을 만든다. 각 차량군별 시작 공급, 모든 종료 위치를 sink로 모은다.

$$\max \sum_j\sum_{g\ge k_j}f_{g,a_j},\quad
\sum_{a\in out(v)}f_a-\sum_{a\in in(v)}f_a=b_v,\quad
\sum_{g\ge k_j}f_{g,a_j}\le1.$$

f 단위 차량 대수, b_v 초기 공급 또는 종료 수요, k_j 요구능력. 요청 간선 개별 용량 1, 대기 간선 용량 29, 흐름 정수. DAG의 정수 흐름은 개별 차량 경로로 분해 가능하므로 이 모형에서는 정답지가 실현 가능한 일정이다. 서로 다른 자원 능력의 동일 요청 중복 매칭은 공유 제약으로 차단한다. SciPy 1.17.0의 milp로 45개 문제를 해결하고 status=0, mip_gap<1e-8을 확인했으며 모든 온라인 수락수가 OPT 이하였다. 사용한 API 명세 https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html ; 실제 생성 코드 10절. 이는 현실의 연속시간·가변 도크 혼잡·BOM을 최적화한 solver가 아니다.

### 8.3 결과

| 조건(15짝씩) | ΣOPT | ΣG | ΣS | ΣR | ΣP | ΣC |
|---|---:|---:|---:|---:|---:|---:|
| static | 2990 | 2712 | 2952 | 2867 | 2868 | 2862 |
| mobile | 2896 | 2319 | 2470 | 2417 | 2399 | 2426 |
| hot | 1968 | 1199 | 1335 | 1298 | 1280 | 1281 |

| 조건 | G 평균 비율 | S | R | P | C |
|---|---:|---:|---:|---:|---:|
| static | .90705 | .98740 | .95892 | .95925 | .95729 |
| mobile | .80106 | .85322 | .83496 | .82867 | .83809 |
| hot | .60986 | .67798 | .65995 | .65127 | .65075 |

비율은 15개 시드 각각 ALG/OPT-PATH의 산술평균(합계비와 다른 값). P−G paired 평균 수락 수는 +10.4, +5.333, +5.4건. S−G는 +16, +10.067, +9.067건. 다음의 구간은 15개 시드 차이를 복원추출 10,000번, NumPy default_rng(12345), 2.5/97.5 분위로 계산한 탐색적 95% paired bootstrap 구간(다중비교 보정 없음; 일반화 보장 아님).

| 조건 | S−G 건/시드 [구간] | P−G 건/시드 [구간] | P−S 건/시드 | P vs S 승/무/패 |
|---|---|---|---:|---|
| static | 16.000 [14.132,17.733] | 10.400 [9.200,11.467] | −5.600 | 0/0/15 |
| mobile | 10.067 [7.467,12.867] | 5.333 [3.933,6.800] | −4.733 | 2/1/12 |
| hot | 9.067 [7.133,11.000] | 5.400 [3.733,7.267] | −3.667 | 1/2/12 |

R vs S 승/무/패 static 0/1/14, mobile 2/0/13, hot 1/1/13; C vs S는 0/0/15, 2/2/11, 0/0/15. 원시 결과는 아래 표에서 OPT,G,S,R,P,C 순으로 제공한다(모두 수락 건수). 출처: 본 조사 10절 실행.

| seed | static | mobile | hot |
|---:|---|---|---|
| 0 | 201,178,198,188,189,192 | 192,146,164,158,157,156 | 133,82,89,87,88,87 |
| 1 | 202,181,199,193,193,191 | 198,157,166,164,164,167 | 135,77,95,92,90,88 |
| 2 | 201,189,198,193,194,194 | 190,155,165,164,163,164 | 119,71,73,71,73,69 |
| 3 | 202,182,200,188,194,194 | 186,157,164,163,161,162 | 125,76,85,83,84,81 |
| 4 | 192,171,191,186,185,185 | 191,148,159,152,154,157 | 141,92,103,97,96,94 |
| 5 | 207,184,203,199,195,193 | 192,157,170,165,161,168 | 122,76,85,82,82,84 |
| 6 | 201,182,198,195,195,193 | 197,151,154,155,155,154 | 145,85,93,90,88,91 |
| 7 | 209,188,206,204,200,199 | 198,157,163,161,163,163 | 134,79,87,80,81,85 |
| 8 | 196,178,195,189,188,192 | 196,160,166,164,160,165 | 140,90,103,99,94,97 |
| 9 | 192,178,191,185,187,186 | 189,156,164,162,163,163 | 136,78,92,87,91,88 |
| 10 | 203,187,202,192,196,195 | 198,154,177,162,163,156 | 138,89,97,96,90,96 |
| 11 | 199,182,192,192,190,189 | 195,151,164,162,153,159 | 135,76,86,85,81,81 |
| 12 | 193,178,192,185,186,185 | 194,160,171,164,167,170 | 111,76,79,82,80,76 |
| 13 | 190,168,189,184,180,179 | 186,154,166,161,156,161 | 136,82,91,90,85,89 |
| 14 | 202,186,198,194,196,195 | 194,156,157,160,159,161 | 118,70,77,77,77,75 |

해석: P·R·C가 ID 우선 탐욕을 이기는 것은 이 실험에서 대체로 확인된다. 다만 ID0~9가 더 유연한 차량이라는 생성 구조 때문에 G는 약한 비교군이다. S가 같은 보상·같은 현재 정보로 더 좋은 결과를 냈으므로 PR의 유의미한 추가 이점은 세 조건에서 입증되지 않았다. S에도 최악 반례가 있으므로 S가 일반 최적이라는 결론은 금지한다. 각각 1개의 정책 난수 경로만 사용한 15짝은 예비 결과이며 무작위 정책의 모든 난수를 평균한 값은 아니다. 강한 OPT-PATH가 미래 실현을 아는 것은 오프라인 상한의 정의이고 운영 후보에는 허용하지 않았다.

**판정:** 합성 조건에서는 무작위 순위 도입의 강한 기준 대비 이점 가설을 보류/기각. 실제 29대 Leipzig 결과를 얻기 전 원 장부 성능 개선, OTIF 개선, 법규 위반 0을 확정하지 않음.

## 9. 실제 TAKT에서의 29대 검증 계약

이 절은 실행되지 않은 후속 비교의 명세이며 결과를 꾸며내지 않는다. 현재 프로젝트 자료에서 판정 계약은 상대 비용 한계, OTIF 마진, 신규 위반 및 blocked 작지 없음 등을 요구한다. 수치 판정 마진과 승인된 전체 시드 목록은 not found. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 9.1 기준 및 정책 팔

| 팔 | 동일하게 유지 | 유일한 차이 |
|---|---|---|
| B0 봉인 기준 | 29대, 판 버전, seed, 외부 주문, 초기 재고, 운전시간·정차·트레일러 제약, 기존 장부 | 현재 가동 중 정책 |
| G0 단순 탐욕 | 위와 동일 | 기존 후보에 현재 점수 최대, 명시적 동점 |
| S0 보존 탐욕 | 위와 동일 | 점수 동점 안에서 유연 자원 보존. 유연성은 현재 공개 후보에 대한 feasible 개수 또는 정적 능력 포함관계 |
| R0 고정 순위 | 위와 동일 | 동점 순위를 시드별 1회 생성 |
| P0 주기 순위 | 위와 동일 | 동점 순위를 훈련 자료로 고정한 주기마다 새로 생성 |
| C0 상관 선택 | 위와 동일 | 후보와 실제 가용을 분리한 실험 또는 실용 회전. OCR/OPD 원형과 실용형 별도 라벨 |
| L0 장부 가치 후보 | 위와 동일 | 현재 관측 상태에서 do/hold 축약 장부의 기대 차이로 후보 점수 변경(별도 알고리즘 팔) |
| H0 종료 민감도 | 위와 동일한 행동 로그 | 대체 장부의 accrued 늦음 집계만 별도 계산 |

$L0$의 제안 점수:
$$\widehat V(P|S_t)=\mathbb E[C_{\rm idle+late}^{hold}-C_{\rm idle+late}^{do(P)}|\mathcal F_t],$$
$$ score(P)=\widehat V(P|S_t)-\widehat C_{\rm truck,increment}(P)-\widehat\lambda_{g,z,t}\,\widehat D(P).$$

모든 항 비용단위, $\lambda$ 비용단위/틱, $\widehat D$ 틱. 기회비용 항이 이미 do/hold 시뮬레이션의 미래 장부에 내재하면 이중 차감하지 않는다. $\lambda$는 고정 2.16이 아니라 필요시 훈련/현재 공개 상태에서 추정. 가산 보상 근사로 논문 정리를 억지 적용하지 않는다. do/hold가 현재 공개 상태와 독립적으로 생성한 미래 시나리오에서만 계산되도록 제한하고 실제 테스트 시드 미래 난수에 대한 접근 금지.

한 번에 한 변화만 확인한다. 점수 수정, forced return 변경, 새로운 수요 생성, 법규 완화, 종료 장부 변경을 같은 팔에 넣으면 원인 구별이 불가능하다. 기준은 최신 가동 정책이지 과거 약한 G만이 아니다.

### 9.2 사건 기록 및 반사실 난수

정차별 이벤트마다 requestId, tourId, stopId, tractorId, trailerId, freightId/qty, release/arrival/service/complete ticks, 현재 위치, 적재 전후 kg·m³·실제 제약 검증, 예약 상태, 실제 운전/휴식 잔여, feasible 후보 및 제외 이유, 가용화 이유, 정책 순위 및 score, 정보 공개 시점을 저장한다. 무슨 이유로 다음 요청에 이 차량을 쓰지 못했는지 분리할 수 있어야 한다.

같은 시드를 준다는 것만으로 정책마다 순서대로 꺼내는 RNG가 동치인 것은 아니다. 본 연구 제안은 외부 주문과 도로/고장 등의 외생 난수를 독립 스트림으로, 요청·구간·시각·사건 ID별 고정 난수로 제공하는 것이다. 예: RNG key=(board,seed,event_type,exogenous_id). 도크 혼잡이나 대기시간은 정책 내생 결과로 재계산한다. 순회 D의 실제 값을 다른 정책에 기계적으로 복제하지 않는다. 정보계약 검증으로 t 이후 외부 이벤트를 변경해도 t까지 정책 결정이 같아야 한다. 정책이 미래 스냅샷을 읽는 코드·모델·캐시는 테스트에서 금지. OPT-PATH만 완전 미래 접근.

### 9.3 실제 판의 오프라인 정답지

작은 판의 event-state DP: 상태에는 트랙터/트레일러/화물, 생산 재고와 BOM, 작지, 도크, 운전·휴식, 시각 및 외부 사건 상태를 포함한다. 각 사건에서 기존 Legal을 통과하는 후보와 hold를 모두 분기. 재시뮬레이션은 같은 외부 입력으로 전진. 상태 복제 및 exact restore 동일성 확인 후 가지치기한다. 목적은 기존 총 장부 최소화(필요 시 OTIF 제약도 동일). 분기에서 얻은 feasible incumbent는 최소비용 문제의 상계, 완화에서 얻은 lower bound와 구별한다. 실제 최적 인증이 없으면 OPT라고 부르지 않고 gap과 solver 중단 이유를 기재한다.

29대 전체 판을 완전 열거하기 어려울 수 있으므로 짧은 구간 또는 미리 정한 후보군만의 정확 MILP/CP-SAT와 전체 판 replay를 병행한다. 시간-공간 네트워크는 같은 공개 요청과 legal 경로를 열거하는 경우에만 유효하다. 단순 LP의 기대 용량이나 후보별 미리 계산된 비용을 실제 엔진 최적비용으로 표시하지 않는다. 근거/도구: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html ; https://developers.google.com/optimization/routing/pickup_delivery . 작은 인스턴스에서 DP와 MILP 결과를 교차 검증하고, 최적 스케줄도 원 엔진으로 재생해 불법 또는 재고 음수 여부를 검사한다.

### 9.4 통계 및 채택/반증

같은 판-시드 짝마다 $d^C_s=(C_{A,s}-C_{B,s})/C_{B,s}$, $d^O_s=OTIF_{A,s}-OTIF_{B,s}$, 각 장부 성분 차이, 공장별 blocked, 위반 종류·건수, 수락/완료 및 종료 열린 작지, 트랙터·트레일러별 busy/idle/queue, 빈 이동 거리·시간, 도크 대기 등을 저장한다. 평균과 시드별 원시값, paired bootstrap 또는 사전 결정한 통계구간을 보고한다. 테스트 표본은 훈련 및 주기/점수 튜닝과 분리. 15짝은 기존 내부 실험 규모와 맞춘 초기 제안이고 충분성 증명은 아니다. 실제 판의 분산과 최소 실질효과로 표본 수를 별도 산정한다. Leipzig 외 Skoda, Mikawa, Asan, Spartanburg에 홀드아웃 전이 평가. 다중 비교나 최악 판을 무시하지 않는다.

기각 조건(제안): 신규 법규/적재 위반 또는 blocked 증가로 계약 위반, 미래 정보 읽기, 동일 외부 주문/장부 불변 조건 위반, 강한 기준(S0 및 B0)에 비해 사전 정의한 비용/정시율 마진에서 안정적인 우월성/비열등성을 확보 못함, 시드/판에 따라 방향 반전, 비용 개선처럼 보이나 종료 열린 작지가 증가하여 장부 착시가 의심될 때. 구체적인 비용·정시율 허용 마진은 사용자 승인된 계약으로 채우고 여기서 임의 결정하지 않는다.

### 9.5 최소 회귀 테스트 목록(설계안, 실제 판 미실행)

| ID | 인스턴스 | 기대 |
|---|---|---|
| T01 | 한 차량이 종료틱과 정확히 같은 틱에 새 요청 받음 | 완료 사건 이후에는 재배정 허용, 전에는 금지 |
| T02 | 두 차량 중 하나만 특수 트레일러 호환 | 유연 차량 보존 규칙 및 7절 반례 |
| T03 | 하역 후 새 픽업, 또는 하역 없이 추가 픽업 | 정차별 적재와 pickup precedence 재검증 |
| T04 | 트레일러 1, 트랙터 2, drop 후 재연결 | trailer/tractor 개별 release, 중복 결합 금지 |
| T05 | 장시간 도크 대기로 실제 D가 예측보다 큼 | 실제 가용 이벤트 전 재사용 금지 |
| T06 | 같은 노드 요청 vs 이동 목적지 요청 | 4.1의 공간 반례 |
| T07 | 조립 A/B 두 품목이 모두 필요한 배치 | 한계점수의 비가산성, 실제 장부 차이 |
| T08 | 종료 미완료 지각작지 | 원 장부와 별도 accrued 보조 장부 모두 비교 |
| T09 | 강제 복귀/머무름 | 기존 정책 규칙이 동일한 팔에서만 배차 효과 판정 |
| T10 | 미래 요청과 D를 바꾼 입력 쌍 | 공통 공개 prefix에서 온라인 결정 동일, oracle만 달라짐 |
| T11 | 같은 틱 여러 요청 및 완료 | 명시된 사건 순서와 한 차량 중복 배정 금지 |
| T12 | 휴식·운전시간·트레일러 적재 경계 | 기존 Legal 호출, 위반 0 |

## 10. 재현 코드 — 본 보고서에서 실행한 자체 합성 시험

다음 Python은 7~8절의 생성 및 정책 구현을 다시 실행할 수 있는 전체 핵심 코드이다. 원 논문 코드와 무관하다. SciPy 1.17.0 사용. 임시 파일로 실행했으며 GitHub에는 이 Markdown 파일만 올린다. 정책은 상태의 release 여부만 사용하도록 작성하였다. 미래 완료 시각 및 목적지는 엔진 내부 상태에 저장되지만 policy ranking은 현재까지 완료 여부와 현재 위치/능력만 사용한다. 실제 구현에서는 완료 이벤트 큐와 정책 상태를 물리적으로 분리하는 편이 더 안전하다. 코드 출처: 본 보고서 자체 작성, MILP API https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html .

~~~python
from itertools import product
from functools import lru_cache
import random
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix
from collections import Counter

def replay(reqs, init, types, rule, d=2, seed=0, ranks=None, mobile=True):
    # req: release, origin, destination, skill, hidden realized duration
    rng = random.Random(seed)
    st = [(0,z) for z in init]
    n = len(st)
    picked = 0
    last, rank = {}, {}
    for j,(t,o,b,k,hidden) in enumerate(reqs):
        can = [i for i,(a,z) in enumerate(st)
               if a <= t and z == o and types[i] >= k]
        if not can:
            continue
        if rule == 'G':
            i = min(can)
        elif rule == 'S':
            i = min(can,key=lambda i:(types[i],i))
        elif rule in ('R','P'):
            epoch = 0 if rule == 'R' else t//d
            if epoch not in rank:
                rank[epoch] = (ranks[epoch] if ranks is not None
                               else tuple(rng.sample(range(n),n)))
            i = min(can,key=lambda i:rank[epoch][i])
        elif rule == 'C':
            i = min(can,key=lambda i:(last.get(i,-1),i))
        else:
            raise ValueError(rule)
        # Simulator transition only; selection above has not read hidden.
        st[i] = (t+hidden, b if mobile else o)
        last[i] = j
        picked += 1
    return picked

def exact_small(reqs, init, types, mobile=True):
    @lru_cache(None)
    def f(j,st):
        if j == len(reqs):
            return 0
        t,o,b,k,h = reqs[j]
        ans = f(j+1,st)
        for i,(a,z) in enumerate(st):
            if a <= t and z == o and types[i] >= k:
                nxt = list(st)
                nxt[i] = (t+h,b if mobile else o)
                ans = max(ans,1+f(j+1,tuple(nxt)))
        return ans
    return f(0,tuple((0,z) for z in init))

def small():
    for mobile in [False,True]:
        vals = list(product(range(2),range(2) if mobile else [0],
                            range(2),[1,2] if mobile else [2]))
        agg = Counter()
        worst = {r:1 for r in 'GSRPC'}
        wlt = {r:[0,0,0] for r in 'SRPC'}
        count = 0
        for init in [(0,0),(0,1),(1,0),(1,1)]:
            for seq in product(vals,repeat=3):
                req = [(t,o,b,k,h) for t,(o,b,k,h) in enumerate(seq)]
                opt = exact_small(req,init,[1,0],mobile)
                if not opt:
                    continue
                count += 1
                agg['opt'] += opt
                v = {r:replay(req,init,[1,0],r,mobile=mobile)
                     for r in 'GSC'}
                for r in 'RP':
                    v[r] = sum(
                        replay(req,init,[1,0],r,
                               ranks=dict(enumerate(rs)),mobile=mobile)
                        for rs in product([(0,1),(1,0)],
                                          repeat=1 if r=='R' else 2)
                    )/(2 if r=='R' else 4)
                for r,x in v.items():
                    agg[r] += x
                    worst[r] = min(worst[r],x/opt)
                    if r != 'G':
                        wlt[r][0 if x>v['G'] else 1 if x==v['G'] else 2] += 1
        print('SMALL',mobile,'total',len(vals)**3*4,
              'positive',count,'agg',dict(agg),'worst',worst,'wlt',wlt)

def exact_large(reqs,init,types,mobile):
    H = max(t+h for t,o,b,k,h in reqs)
    Z,K = 3,2
    nodes = {(k,t,z):i for i,(k,t,z) in
             enumerate(product(range(K),range(H+1),range(Z)))}
    nr = len(nodes)
    sink = nr
    nrow = nr+1+len(reqs)
    rows,cols,vs,obj,cap = [],[],[],[],[]
    def arc(k,t,z,t2,z2,req=-1):
        j = len(obj)
        a = nodes[k,t,z]
        b = sink if t2 is None else nodes[k,t2,z2]
        rows.extend([a,b]); cols.extend([j,j]); vs.extend([1,-1])
        obj.append(-1 if req>=0 else 0)
        cap.append(1 if req>=0 else len(init))
        if req>=0:
            rows.append(nr+1+req); cols.append(j); vs.append(1)
    for k,t,z in nodes:
        if t<H:
            arc(k,t,z,t+1,z)
        else:
            arc(k,t,z,None,None)
    for j,(t,o,b,k,h) in enumerate(reqs):
        for typ in range(k,K):
            arc(typ,t,o,t+h,b if mobile else o,j)
    eq = np.zeros(nr+1)
    eq[sink] = -len(init)
    for z,k in zip(init,types):
        eq[nodes[k,0,z]] += 1
    mat = coo_matrix((vs,(rows,cols)),shape=(nrow,len(obj))).tocsr()
    res = milp(obj,integrality=np.ones(len(obj)),
               bounds=Bounds(0,cap),
               constraints=LinearConstraint(
                   mat,np.r_[eq,np.zeros(len(reqs))],
                   np.r_[eq,np.ones(len(reqs))]),
               options={'time_limit':10,'mip_rel_gap':0})
    assert res.status==0 and abs(res.mip_gap)<1e-8, (
        res.status,res.message,res.mip_gap)
    return round(-res.fun)

def large():
    types = [1]*10+[0]*19
    init = [i%3 for i in range(29)]
    for label,mobile,ds,per,hot in [
        ('static',False,[4],8,False),
        ('mobile',True,[2,8],8,False),
        ('hot',True,[3,12],10,True)]:
        data = []
        for seed in range(15):
            rng = random.Random(seed)
            req = []
            for t in range(32):
                for j in range(per):
                    o = ((0 if rng.random()<0.7 else rng.randrange(3))
                         if hot else rng.randrange(3))
                    b = rng.randrange(3)
                    k = int(rng.random()<.35)
                    h = rng.choice(ds)
                    req.append((t,o,b,k,h))
            opt = exact_large(req,init,types,mobile)
            row = [opt]+[replay(req,init,types,r,d=4,seed=10000+seed,
                                mobile=mobile) for r in 'GSRPC']
            assert max(row[1:]) <= opt
            data.append(row)
        a = np.array(data)
        print('LARGE',label,'N',len(req),'rows',data)
        print('total',a.sum(0),'mean ratios',
              (a[:,1:]/a[:,0:1]).mean(0))
        for i in range(2,6):
            delta = a[:,i]-a[:,1]
            interval = np.quantile(np.random.default_rng(12345)
                .choice(delta,(10000,len(delta)),replace=True)
                .mean(1),[.025,.975])
            print('vs G',i,delta.mean(),interval)
        for i in range(3,6):
            delta = a[:,i]-a[:,2]
            print('vs S',i,delta.mean(),
                  (sum(delta>0),sum(delta==0),sum(delta<0)))

if __name__=='__main__':
    small()
    large()
~~~

코드와 본문 수치의 대응: small 두 조건 총 16,640개, 양의 OPT 15,470개. large 총 45개 정수 최적화, 정책별 45개 재생. G/S/C는 결정적이고 R/P는 large에서 시드당 한 번, small에서 정확 순위 평균. bootstrap은 계산 이후 탐색적 요약으로 추가했으며 사전 등록된 판정 계약은 아니다. 29대 결과를 실제 프로젝트 승인 결과로 격상하지 않는다.

## 11. 최종 판단 및 근거 매핑

실제 순회 트럭은 수송의 소비재가 아니라 점유·반환되는 자산이다. 따라서 미래 선택권을 비용에 반영할 가설은 가치 있다. 하지만 독립 점유시간, 외생 호환 그래프, 정점 가산 보상, 즉시 매칭의 네 조건 중 하나라도 깨질 때 정리의 적용 여부를 다시 확인해야 한다. 특히 위치 이동과 BOM 보완성은 본 연구의 반례에서 이론적 일반화에 실패한다. 새 알고리즘을 무조건 설치하기보다 기존 판정 계약을 보존한 강한 비교를 우선한다. 다음 표를 연구 라이브러리의 권고-출처 대응표로 사용한다.

| ID | 권고/판정 | 근거 URL(원문 및 자체 시험) |
|---|---|---|
| X006-R01 | 트랙터·트레일러·화물·정차별 독립 ID 및 점유구간 기록. 매 정차 Legal 재검증 | https://developers.google.com/optimization/routing/pickup_delivery ; https://eur-lex.europa.eu/eli/reg/2006/561/oj ; 본문 1.2, 4.1, 9.5의 설계 사례 |
| X006-R02 | 현재 공개된 요청과 관측된 실제 반환만 온라인에 공개; 미래 실제 D 금지 | https://arxiv.org/pdf/2002.02430 ; https://arxiv.org/abs/2610.01993 |
| X006-R03 | OPT-SEQ, OPT-PATH, LP-UB 명칭 분리; 동일 법적·물리적 실행가능성 | https://arxiv.org/pdf/2002.02430 (Appendix H) ; https://jpdickerson.com/pubs/dickerson21allocation.pdf |
| X006-R04 | 공통 확정 d에서 PR 0.589, OCR/OPD 0.505를 제한된 회귀 모델에만 사용 | https://doi.org/10.1287/moor.2022.0242 ; https://arxiv.org/pdf/2110.07084 |
| X006-R05 | 확률시간 고정 Ranking을 저비용 후보로 검토하되 2026 프리프린트·독립성 한계 명기 | https://arxiv.org/abs/2610.01993 ; https://doi.org/10.1016/j.orl.2026.107480 |
| X006-R06 | 29 총대수와 c_min을 구별; 대량재고 0.632의 직접 이전 기각 | https://doi.org/10.1287/opre.2021.0695 ; https://arxiv.org/pdf/2002.02430 |
| X006-R07 | 위치 이동·다중화물·요청별 점유의 영향 독립 검증; 강제 복귀 제거는 별도 팔 | https://doi.org/10.1287/stsy.2019.0037 ; https://hdl.handle.net/1721.1/128924 ; https://doi.org/10.1287/mnsc.2021.4134 ; 본문 4.1, 7~8절 |
| X006-R08 | BOM 보완성 때문에 value/time 또는 정점 고정 보상에 정리 적용 금지; 기존 장부 do/hold를 별도 검증 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://arxiv.org/abs/2005.01929 ; 본문 4.1 |
| X006-R09 | KAD LP 수요·점유분포는 과거만으로 훈련하고 taxi 성능을 공장 비용 효과로 해석하지 않음 | https://doi.org/10.1145/3456756 ; https://jpdickerson.com/pubs/dickerson21allocation.pdf ; https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://doi.org/10.13012/J8PN93H8 |
| X006-R10 | 작은 DP·정수 흐름 정답지 생성, 29대 합성 재생 및 강한 탐욕(S)도 포함. PR 우월성 미확립 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; 본문 7~8,10절 자체 실행 결과 |
| X006-R11 | 실제 29대 전체 판은 엔진·봉인 시드·장부·법규 자료 확보 후 paired 검증; 현재 결과 not found | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/sources.json ; 본문 9절 |
| X006-R12 | 종료 미완료 지각의 보조 장부를 별도 팔로 보고, 기본 장부 불변 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 본문 2.3, 9.4 직접 유도 |

