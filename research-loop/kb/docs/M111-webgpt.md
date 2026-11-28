---
id: M111-webgpt
question_id: M111
domain: manufacturing-processes
source: webgpt
title: 부품 키트 누락과 조립 완료 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GENERAL_ASSEMBLY 행의 공정 모델·실측 연결 한계
---
# M111 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M111 연구 보고서 — 불완전 키트에서의 조립 완료시간 모델

조사일: 2026-11-28. 대상: 배터리·금속가공·코팅·조립·물류/취급 공정의 단계별 제조 시뮬레이터. 영문 주제: Assembly completion time with incomplete kits.

조사 방법: 딥리서치 미사용. 일반 웹 검색으로 complete kit, full-kitting, incomplete kit, missing component, assembly shortage, error correction, picking time, max-plus, simulation validation, measurement uncertainty를 교차 검색하고 원저 논문, 저자 소속기관 저장본, 학위논문, 표준기관 자료를 검토했다. [확립]은 수학적 관계 또는 명시된 조건에서 관찰된 사실, [관행]은 산업 방법론/권고, [조건부·논쟁]은 일반화 또는 인과 효과가 보장되지 않는 주장, [제안]은 이 보고서의 구현·실험 설계이다. **not found**는 이번 검색에서 필요한 수준의 공개 근거를 확인하지 못했음을 의미한다.

## 0. 결론 및 채택 판정

추천 모델은 **단계별 자재 가용성 동기화 및 조건부 복구시간 모델**(stage-wise material-availability synchronization with conditional recovery delay)이다. BOM 수량에 기반한 AND 게이트, 단계별 최대시각(max) 연산, 정상 조립 및 취급시간, 별도로 계측된 정정시간을 결합한다.

순차 작업, 단일 작업자, 한번 확보한 필수 부품의 가용성 유지라는 조건에서:

$$
S_j=\max(C_{j-1},r_j,A_j),\qquad C_j=S_j+b_j+h_j.
$$

$S_j,C_j$: 단계 시작·완료시각 [s], $r_j$: 자재 이외 자원과 일정이 작업을 허용하는 시각 [s], $A_j$: 해당 단계 필수 부품 전체가 사용 가능해지는 시각 [s], $b_j$: 정상 조립 및 정상 취급시간 [s], $h_j$: 다른 항에 포함되지 않은 직렬 추가 복구시간 [s]. Baccelli, Cohen, Olsder, Quadrat(1992)의 max-plus 동기화 수학을 이 문제에 적용한 본 보고서의 유도식이다. 해당 문헌에 키트 전용 실측계수가 있다는 뜻은 아니다. 출처: https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3

**누락 수량과 실제 추가 지연은 별개다.** 항공기 도어 조립에서 부족한 부품이 필요한 단계에 이르기 전에 보충되어 추가 조립 지연이 없었던 관측 사례가 있다. Ramamoorthy(2007), Wichita State University, 석사논문 §3.6, pp.29–35: https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf

Ronen(1992)의 완전 키트 투입 원칙은 부품·도구·정보가 모두 준비된 후 작업을 개시하자는 산업적 권고이다. 모든 공장에 대한 최적성 정리는 아니다. https://doi.org/10.1080/00207549208948166

채택 판정: 수량 보존·동기화 모델 구조는 개발 가능. 오류 확률, 정상 조립시간, 복구시간의 범용 계수 및 정확도는 보류한다. 완전·불완전 키트의 실제 주문별 공개 비교 그림은 찾았지만, 동일 과업의 모든 입출력 이력과 계측 불확도를 가진 독립 검증용 원시 로그는 **not found**. 실제 공장에 대한 정량 검증 통과를 선언하면 안 된다.

## 1. (a) 공정 경계와 계측

### 1.1 경계 및 가정

Bozer & McGinnis(1992), International Journal of Production Economics 28(1), 1–19는 키팅과 라인 재고 공급의 자재 취급, 공간, 재공품 절충을 분석한다. Caputo, Pelagagge, Salini(2017), Computers & Industrial Engineering 111, 492–506은 키트 준비에서 작업장 공급 및 조립까지의 오류 발생과 정정을 모델링한다. https://doi.org/10.1016/0925-5273(92)90109-K ; https://doi.org/10.1016/j.cie.2017.04.004

[제안] 키트는 특정 작업품·작업단계에 지정된 정확한 품번·수량·품질의 부품 집합이다. 공용 라인사이드 재고는 별도 정상 공급 방식으로 기록하며 계획된 부분 키팅을 오류로 인한 불완전 키트와 혼동하지 않는다. 필수 공구·도면·작업정보 역시 별도의 준비조건이다. 고정 BOM, 작업 순서, 허용 대체품, 사용승인 조건을 먼저 선언한다.

| 경계 | 시작 | 종료 | 출력 |
|---|---|---|---|
| 전체 주문 | 작업 지시/키트 요청 $t_R$ | 양품 완료·인계 $t_F$ | $T_R=t_F-t_R$ [s/작업품] |
| 조립 | 작업품·키트 인계 또는 투입 요청 $t_0$ | 최종 필수 단계 및 합격 검사 완료 $t_F$ | $T=t_F-t_0$ [s/작업품] |
| 작업장 점유 | 작업품이 위치를 점유 | 위치 반환 | 점유시간 [s/작업품] |
| 노동 | 작업자별 활동 시작 | 활동 종료 | 노동량 [person·s/작업품] |
| 키트 준비 | 피킹 주문 개시 | 검수/출고 | 준비시간 [s/kit], 취급시간 [person·s/part] |

경계 정의의 근거: Bozer & McGinnis(1992) https://doi.org/10.1016/0925-5273(92)90109-K ; ISO 22400-2:2014 공개 용어 https://www.iso.org/obp/ui/?_escaped_fragment_=iso%253Astd%253A54497%253Aen ; Hanson & Medbo(2019) https://doi.org/10.1080/00207543.2019.1566653

정책 비교에는 같은 주문 또는 투입요청 원점을 쓴다. 완전 키트가 될 때까지 공정 밖에서 대기한 시간을 제외하면 지연이 측정 경계 밖으로 옮겨가는 문제가 생긴다. 이는 시간 경계 정의의 수학적 결과이다. 완전 키트 정책의 관측 근거: Ronen(1992) https://doi.org/10.1080/00207549208948166 ; Koudinova(2018) https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4

### 1.2 수량과 진행 상태

[제안: 측정 정의] 작업품 $u$, SKU $i$, 단계 $j$에 대하여:

- $q_{uji}$ [개]: 단계 $j$에서 추가 소비할 필수 SKU 수량. 품번·설계 개정·승인 대체품·품질 기준 포함.
- $Q_{ui}=\sum_jq_{uji}$ [개]: 작업품 전체 필요 수량.
- $k_{ui}(t)$ [개]: 해당 작업품에 할당되어 사용 가능하며 아직 소비되지 않은 부품 수량. 오품·불합격품·다른 작업품 예약분 제외.
- $x_{ui}(t)$ [개]: 누적 장착된 합격 부품 수량.
- $m_{ui}(t)=[Q_{ui}-x_{ui}(t)-k_{ui}(t)]_+$ [개]: 잔여 부족량. $[z]_+=\max(0,z)$.
- $M_u(t)=\sum_i m_{ui}(t)$ [개]: 총 부족수량. $L_u(t)=\sum_i\mathbf{1}(m_{ui}>0)$ [SKU종]: 부족 품번 종류 수.
- $G_u(t)=\mathbf{1}(M_u(t)=0)$ [0/1]: 전체 잔여 부품이 확보되었는지.
- $Q_u=\sum_iQ_{ui}$ [개]: 총 요구 부품. $Q_u>0$일 때 초기 완전도 $1-M_u(t_0)/Q_u$.
- $X_u(t)=\sum_i\min(x_{ui}(t),Q_{ui})/Q_u$ [0–1]: 수량 기준 장착 진행도. 이것만으로 양품을 선언하지 않는다.
- 완료 $Y_u(t)=1$ iff 모든 필수 단계 완료, $x_{ui}=Q_{ui}$, 필수 검사 통과, 미해결 품질 오류 없음.

공정/수량 구분의 참고: https://doi.org/10.1080/00207549208948166 ; https://doi.org/10.1016/j.cie.2017.04.004 ; https://doi.org/10.1080/00207543.2020.1785035

### 1.3 오류율 분모

Fager, Hanson, Medbo, Johansson(2021), International Journal of Production Research 59(18), 5525–5539는 오품, 누락, 불량, 오수량, 잘못된 위치 등의 키트 오류 및 정정의 실태를 분석한다. Case A의 보고 오류율은 피킹 부품 수를 분모로 한다. Case B에서는 현장 팀장의 직접 정정으로 보고 누락이 발생한다고 설명한다. https://doi.org/10.1080/00207543.2020.1785035 ; https://research.chalmers.se/publication/521355/file/521355_Fulltext.pdf

[제안] 다음 지표를 별도로 저장한다.

| 지표 | 정의·단위 | 주의 |
|---|---|---|
| 초기 불완전 키트 비율 $p_K$ | 불완전 키트 수 / 검사 키트 수 [kit/kit] | 키트별 초기 검수 1회 |
| 요구 부품 누락률 $p_m$ | $\sum_u M_u(t_0)/\sum_u Q_u$ [개/개] | 요구 수량 분모 |
| 부품 오류 보고율 | $10^6 N_{\rm reported\,errors}/N_{\rm picked\,components}$ [보고 건/백만 피킹 부품] | 실제 누락 확률과 동일하지 않음 |
| 주문행 오류율 | 오류 SKU/BOM행 수 / 검사 SKU/BOM행 수 [행/행] | 수량 오류와 분리 |
| 누락 정정률 | 정정 완료 사건 수 / 추적한 누락 사건 수 [건/건] | 미해결 사건 및 관측창 표시 |
| 오류 검출률 | 검수에서 검출한 실제 오류 수 / 독립 실사에서 확인한 실제 오류 수 | 독립 실사가 없으면 not found |

오류가 없다는 기록과 실제 오류가 없음은 다르다. 오류 유형이 중복될 경우 전체 오류율 집계 규칙을 정하고, 분모가 0인 지표는 NA로 남긴다. 예를 들어 볼트 100개 중 2개 누락이면 수량 완전도 98%이지만 조립 완료시간이 2% 증가한다는 뜻은 아니다(정의에 따른 가상 예시).

### 1.4 계측 이벤트와 유틸리티

[제안] 모든 이벤트를 job_id, kit_id, SKU, stage_id, 공통 시각 기준으로 연결한다.

| 이벤트 | 값/단위 | 계측 방법 |
|---|---|---|
| BOM 확정 | 품번, rev, 요구량 [개] | 승인 BOM 및 공정표 |
| 키트 입고·검수 | expected/actual/accepted_qty [개], timestamp [s] | 독립 개수 실사 및 품질 검사, 바코드/MES |
| 단계 착수·종료 | start/end [s], 작업자/설비 ID | PLC/MES, 영상 코딩 |
| 정상 취급 | 찾기, 이동, 집기, 위치 맞춤, 확인 [s] | 활동별 시작/끝 영상 측정 |
| 오류 발견 | 최초 검출 시각 [s], 부족 SKU·수량 | 검수 로그, 실제 필요 단계 기록 |
| 보충 요청·입고·승인 | 요청/도착/사용 가능 시각 [s], 수량 [개] | 정정 티켓, 운송/스캔 로그 |
| 정정 활동 | 작업자/물류자 노동시간 [person·s], 거리 [m] | 영상 및 물류 로그 |
| 작업 중단·재개 | pause/resume [s], 원인, 공간 점유 | MES 및 작업자 기록 |
| 완료·관측 종료 | finish/pass 또는 censor_time [s] | 양품 판정 및 인계 |
| 유틸리티(선택) | 전력 [W], 공구·공압 상태 | 전력계, PLC, 공구 상태 이벤트 |

Hanson & Medbo(2019) §2.2는 작업 영상의 활동별 시작/끝을 코딩하여 취급시간을 측정했다. Fager et al.(2021)은 오류 통보와 정정 방식에 관한 관측을 제공한다. https://research.chalmers.se/publication/511175/file/511175_Fulltext.pdf ; https://doi.org/10.1080/00207543.2020.1785035

ISO 22400-2:2014는 APWT(실제 인력 작업시간), APT(실제 생산시간), AOET(실제 주문 실행시간), AQT(대기시간), ADET(지연시간) 등의 요소를 구분한다. 본 보고서의 원인별 시간 정의는 이 구분 취지에 따르되 표준의 공식 KPI 계산식 전체를 그대로 구현했다고 주장하지 않는다. https://www.iso.org/obp/ui/?_escaped_fragment_=iso%253Astd%253A54497%253Aen

## 2. (b) 지배식 및 참고문헌

### 2.1 수량 보존과 AND 게이트

[확립: 수량 보존; 제안: 상태 변수] 시간 간격 $\Delta t>0$ [s], 틱 $n$, 시각 $t=n\Delta t$. 가용 수량:

$$
k_{ui}[n+1]=k_{ui}[n]+a_{ui}[n]-c_{ui}[n]-z_{ui}[n]+v_{ui}[n].
$$

$a$: 합격·할당된 입고량, $c$: 소비량, $z$: 다른 주문 이관/불합격/제거, $v$: 회수 후 재승인량, 모두 [개/tick]. 장착 수량 $x_{ui}[n+1]=x_{ui}[n]+c_{ui}[n]-d_{ui}[n]$, $d$는 장착품에서 제거한 양 [개/tick]. 분리된 부품을 재사용할 경우 합격 후에만 $v$로 기록한다. $k,x$는 음이 아닌 정수이며 이벤트 중복 계상 금지.

$$
G_{uj}[n]=\prod_{i:q_{uji}>0}\mathbf{1}(k_{ui}[n]\ge q_{uji}).
$$

$$
I_{uj}[n]=G_{uj}[n]I_{\rm precedence}[n]I_{\rm resource}[n]I_{\rm tool/info}[n].
$$

각 항은 0/1이다. 부품 없는 작업의 빈 곱은 1. 선행 단계, 작업자/설비/공간, 공구/도면이 모두 준비되어야 착수한다. 공유 재고는 원자적 예약·할당을 하여 같은 부품이 두 작업에 중복 배분되지 않게 한다. 이 식은 모델 정의 및 동기화 구조의 적용이다. https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3 ; https://doi.org/10.1080/00207549208948166

### 2.2 순차 단계의 조건부 지연

$A_{ji}$ [s]는 해당 단계에 필요한 SKU $i$의 전체 수량이 사용승인되고 예약되는 최초 시각. 가용성이 유지되는 조건에서는

$$
A_j=\max_{i:q_{uji}>0} A_{ji},\quad U_j=\max(C_{j-1},r_j),\quad
W_j=[A_j-U_j]_+.
$$

$$
S_j=U_j+W_j,\qquad C_j=S_j+b_j+h_j,\qquad C_0=t_0.
$$

$$
T=C_J-t_0=\sum_{j=1}^J(b_j+h_j+W_j+R_j),\qquad R_j=U_j-C_{j-1}.
$$

| 기호 | 단위 | 정의 |
|---|---|---|
| $j,J$ | index, count | 작업 단계 및 총 단계 수 |
| $A_{ji},A_j$ | s | 필요량의 사용 가능시각, 가장 늦은 부품의 시각 |
| $U_j$ | s | 자재 이외 제약을 반영한 착수 가능시각 |
| $W_j$ | s/단계 | 자재 때문에 추가되는 대기 |
| $R_j$ | s/단계 | 자재 외 자원/일정 대기 |
| $S_j,C_j$ | s | 단계 착수, 완료시각 |
| $b_j$ | s/단계 | 정상 작업 및 정상 취급 |
| $h_j$ | s/단계 | 보충과 중복되지 않는 직렬 정정·재착수 |
| $T$ | s/작업품 | 경과시간 |

동시 부족에서 여러 부품을 병렬로 보충한다면 합이 아니라 최종 확보시점까지의 max가 지연을 정한다. 한 물류자가 순차 복구하면 그 자원의 스케줄이 각 $A_{ji}$를 지연시킨다. 이미 보충시각 $A_j$에 포함된 이동/검색 시간을 $h_j$에 다시 더하지 않는다. 다른 자원과 자재가 동시에 미가용일 경우 위 분해는 자원 우선 귀속 규칙이며, 두 원인 동시 상태는 별도로 기록한다. 보충 미완료는 $A_{ji}=+\infty$ 또는 우측 검열로 남긴다.

[확립·수학적 유도] 누락 부품이 필요시각 이전에 확보되면 $W_j=0$이다. 수학적 참고: Baccelli et al.(1992) https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3 ; 현장 반례: Ramamoorthy(2007) https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf

### 2.3 투입 정책과 중단/재개

- P0 완전 키트 투입: 전체 부품의 확보시각 $A_{\rm all}=\max_i A_i$ 이후 착수 가능. $S_1=\max(t_0,r_1,A_{\rm all})$. 부품 예약 유지 전제.
- P1 단계별 부분 투입: 단계별 $A_j$를 적용. 초기 누락이 다음 필요 단계 전에 해소되면 추가 지연 없음.
- P2 중단/재개: 한 단계 내부에 여러 소비 시점이 있으면 하위 단계로 분리하거나 잔여 정상작업시간 $w_j$ [s]를 둔다.

$$
w_j[n+1]=\max(0,w_j[n]-I_{\rm work}[n]\Delta t).
$$

$I_{\rm work}=1$은 실제 작업 가능한 구간에만 설정한다. 재착수 때 다시 해야 하는 활동만 $h^{\rm restart}$에 더한다.

[조건부·논쟁] P0는 재공품 및 혼잡 감소의 후보 정책이지만, 단일 작업품의 선행 작업이 유효하고 이후 부품이 제때 도착하면 P1이 더 빠를 수 있다. 공유 작업장·인력·부품이 있는 공장 전체의 처리량에 대한 최적성과 단일 작업품 완료시간은 구분해야 한다. Ronen(1992) https://doi.org/10.1080/00207549208948166 ; Koudinova(2018) https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4 ; Ramamoorthy(2007) https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf

### 2.4 병렬 공정과 공유 자원

[제안] 비순차 작업을 DAG로 표현하면

$$
S_j=\max\left(t_0,r_j,A_j,\max_{l\in \operatorname{Pred}(j)} C_l\right),\quad
C_j=S_j+b_j+h_j,\quad T=\max_{j\in\operatorname{Terminal}} C_j-t_0.
$$

Pred는 선행 단계 집합, Terminal은 완료가 필요한 종단 단계 집합이다. 공유 자원 제약이 있으면 $r_j$는 외부 상수가 아니라 스케줄러 상태에서 나온다. 교대·고장·재료 제거로 가용성이 단조롭지 않으면 매 이벤트마다 AND 게이트를 갱신해야 한다. 이 수학은 max-plus의 특수 사례이며 공유 자원 스케줄 자체를 자동 해결하는 식은 아니다. https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3

선행 작업 관계 및 인력·공간 제약을 다룬 반도체 장비 조립 사례: Sedore(2014), MIT M.Eng. thesis, *Assembly lead time reduction in a semiconductor capital equipment plant through constraint based scheduling*. https://hdl.handle.net/1721.1/93851 ; https://dspace.mit.edu/entities/publication/fc87c5d6-6f75-4bbb-acaf-bd87f7edf23d (공개 초록 근거; 불완전 키트 계수 검증자료 아님).

### 2.5 확률적 누락, 검출, 정정

[확립: 조건부 기대값 항등식; 제안: 응용] 입력 조건 $z$(제품, 공급원, 피킹 방식, 교대 등), 초기 불완전 사건 $K$, 완전 키트의 반사실 기준 $T^{(0)}$, 실현된 차이 $D=T-T^{(0)}$ [s]에 대하여

$$
E[T\mid z]=E[T^{(0)}\mid z]+p_K(z)E[D\mid K=1,z]+(1-p_K(z))E[D\mid K=0,z].
$$

$K=0$일 때 추가 지연이 정의상 0인 경우만 마지막 항 생략. 부품당 누락 확률 $p_i(z)$가 모든 요구 기회에서 독립일 때에만

$$
P(K=1\mid z)=1-\prod_i(1-p_i(z))^{Q_{ui}}.
$$

이는 독립 Bernoulli 가정의 결과이지 실측 사실이 아니다. 공동 부족·공급업체·배치 문제는 공통 원인 상태를 모델링해야 한다. Fager et al.(2021) Case A는 하나의 자재 부족이 여러 키트에 영향을 미치는 관측을 제공한다. https://doi.org/10.1080/00207543.2020.1785035

오류 유형 $e$, 검출 단계 $d$, 정정 경로 $g$:

$$
P(e,d,g\mid z)=P(e\mid z)P(d\mid e,z)P(g\mid e,d,z).
$$

보충 리드타임 $L=t_{\rm accepted}-t_{\rm request}$ [s/request], 분포 $F_L(\ell\mid e,g,z)$. 검출 및 승인 전 대기는 별도 상태. 경험적 CDF 또는 현장 검정된 분포를 사용한다. 범용 지수/감마/로그정규 모수는 **not found**. Caputo, Pelagagge, Salini(2015), IFAC-PapersOnLine 48(3), 338–344 및 (2017), Computers & Industrial Engineering 111, 492–506의 이벤트 트리 접근을 참고한다. 수치 예제를 독립 실측값으로 가져오지 않는다. https://doi.org/10.1016/j.ifacol.2015.06.104 ; https://doi.org/10.1016/j.cie.2017.04.004 ; https://doi.org/10.1108/IMDS-08-2016-0333

### 2.6 정상 취급시간과 유틸리티

[제안] 정상 작업시간을 분해할 경우

$$
b_j=b_{j,\rm process}+h_{j,\rm normal},\qquad
h_{j,\rm normal}=\alpha_j+\sum_iq_{uji}\beta_{ji}+\sum_l d_{jl}/v_{jl}.
$$

$\alpha_j$ [s/단계] 고정 준비·확인시간, $\beta_{ji}$ [s/개] 단위부품 취급시간, $d_{jl}$ [m] 이동거리, $v_{jl}$ [m/s] 유효 이동속도. 집계 피킹시간에 이미 이동이 들어 있으면 $d/v$를 다시 더하지 않는다. 여러 작업자의 동시 활동에서 노동시간 합은 경과시간과 다르다. 취급시간은 배치·부품 크기·레이아웃 등에 영향을 받는 것으로 관찰되었다. https://doi.org/10.1080/00207543.2019.1566653 ; https://doi.org/10.1080/00207543.2011.555786

유틸리티는 가동 상태와 분리 연결한다. 전력 측정 시 $E=\sum_nP[n]\Delta t$ [J], $E_{\rm kWh}=E/(3.6\times10^6)$ [kWh], $P[n]$ [W]. 이는 에너지 단위 정의에 따른 회계식이다. 장비 상태가 작업 가능시간 또는 작업속도에 영향을 줄 때 $I_{\rm resource}$ 또는 $b_{j,\rm process}$에 연결한다. 전력/공압/토크만으로 누락 보충시간을 예측할 수 있는 범용 독립 계수는 **not found**. 전기화학·표면·금속 물성 변화는 별도 물리 모형을 호출한다.

## 3. (c) 공개 계수 범위 및 적용영역

### 3.1 측정값과 조건

| 계수/지표 | 공개 값 | 조건·원문 위치 및 채택 판단 | 원문 URL |
|---|---|---|---|
| 집계 정상 키트 준비시간 | 2.9–22.4 s/피킹 부품 | Hanson & Medbo(2019), 자동차 조립 8공장·5개국·15개 사례, 대표 영상의 20개 활동 총시간/피킹 부품 수, §2.2 및 Table 2–4. 사례 평균들의 범위이며 장착/오류 정정시간 아님 | https://research.chalmers.se/publication/511175/file/511175_Fulltext.pdf |
| 피킹 밀도 | 0.05–8.1 picks/m²/round | 같은 논문 Table 2, 배치 크기 1–14(Table 3). 조건 비교용이며 단일 인과 계수 not found | https://research.chalmers.se/publication/511175/file/511175_Fulltext.pdf |
| 전체 보고 오류율 | 22건/백만 피킹 부품(22 ppm, 0.0022%) | Fager et al.(2021), Case A, 약 20개 키트 준비 공정의 부서 평균. 누락만의 확률, 절대 분모 및 신뢰구간 not found | https://doi.org/10.1080/00207543.2020.1785035 |
| 긴급 보충시간 | 통상 수 분(a couple of minutes) | 같은 논문 Case A, 원거리 창고에서 긴급 배송. 개별 시각/정확한 평균 및 산포 not found. 120 s 실측값으로 바꾸지 말 것 | https://research.chalmers.se/publication/521355/file/521355_Fulltext.pdf |
| 초기 불완전 키트 주문 비율 | 17/23=약 73.9% | Koudinova(2018), Wärtsilä Suzhou STC, 14주 투입 23건 중 6건 완전, §4.1.2 p.52. 주문 단위 비율, 피킹 오류율 아님 | https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4 |
| 평균 부족 부품 수 | 약 13→3개/kit | Ramamoorthy(2007), 항공기 도어, 개선 전후 각각 20개 키트, Tables 1, 2. 요구 총수 분모 없으므로 누락률 %로 변환하지 않음 | https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf |
| 추가 조립시간 | 개선 후 20개 키트에서 추가 조립 리드타임 없음 | 같은 논문 §3.6 p.33, 필요 단계 전 보충. 정확한 개별 시간/불확도 not found | https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf |
| 정상 조립기간 참고 | 소/중형 3, RTC 중형 4–5, 대형 6 workdays | Koudinova Appendix 4 p.70, STC 크기별 top order 조립시간(도장 제외). 독립적 사이클 분포 아님 | https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4 |
| 키트 설계 개선 결과 | 현장 자재취급시간 70% 감소, 비부가가치 작업시간 20% 감소 | Jain(2014), MIT, 반도체 장비, 두 파일럿. 공개 초록. 키트 완전성만 변경한 실험 아님 | https://hdl.handle.net/1721.1/93846 |
| 범용 단위 조립시간/재착수시간 계수 | not found | 조립 과업/작업자/공구별 독립 측정 필요 | https://doi.org/10.1080/00207543.2019.1566653 (취급 참고만) |
| 부품별 실제 누락확률, 정정시간 분포, 검출확률 | not found | 오류 발생과 보고 구분, 경로별 시간로그 필요 | https://doi.org/10.1080/00207543.2020.1785035 |
| 전력·공압 등 유틸리티에서 부족 지연으로의 독립 계수 | not found | 직접 시간·자재 상태 계측 필요 | 해당 검증 자료 not found |

관측 범위는 신뢰구간이나 보편적인 물리 한계가 아니다. 22 ppm을 범용 누락확률로 쓰거나 키트 준비 2.9–22.4 s/part를 조립 장착시간 또는 긴급 보충시간으로 재사용하지 않는다.

### 3.2 계수 보정

[제안] 완전 키트 단계별 실제 정상 작업시간을 측정하여 $b_j$를 추정한다. 집계 피킹시간 $\hat\beta_{\rm agg}=\sum t_{\rm handling}/\sum N_{\rm picked}$ [s/part]는 활동 포함 범위가 같은 경우에만 문헌과 비교한다. 근거: https://doi.org/10.1080/00207543.2019.1566653

오류 확률은 독립 검수와 SKU 요구 수량에 기반해 추정한다. 동일 공급 배치에서 부족이 함께 발생하면 독립 부품 대신 공급 배치/작업일을 표본 단위로 관리한다. 보충시간은 요청부터 사용승인까지의 실측 시간이며 미해결 요청은 관측창 종료 시 검열로 보존한다. Fager 사례에서 배치 공통 부족 및 오류 보고 누락이 확인된다. https://doi.org/10.1080/00207543.2020.1785035

보정 항목별 표본수, 기간, 제품군, 부품 종류, 보충 방식, 피킹 방식, 분모, 시간의 표준불확도와 포함/제외 규칙을 기록한다. 측정 데이터의 산포와 계측기 교정·분해능 성분을 구분하는 근거: Taylor & Kuyatt(1994), NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297 ; Gust, Graham, Lombardi(2009), NIST SP960-12 https://www.nist.gov/publications/stopwatch-and-timer-calibrations-2009-edition

### 3.3 실패 영역 및 대응

| 전제 | 실패 조건 | 모델 확장 및 근거 |
|---|---|---|
| 고정/승인된 BOM과 단순 조립 | 설계 변경, 대체품 미승인, 재작업·부품 파손 | BOM 개정/품질/재작업 이벤트. https://doi.org/10.1080/00207543.2020.1785035 |
| 확보된 부품의 가용성 유지 | 키트 간 부품 차용 또는 공유재고 중복할당 | 예약/이관을 상태화. https://research.chalmers.se/publication/521355/file/521355_Fulltext.pdf |
| 단일 작업품, 충분한 자원 | 인력·공간 부족, 중단품이 다른 주문을 차단 | 공유 자원 큐 및 점유 상태. https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4 |
| 독립 누락 | 공통 공급업체, 같은 배치 부족 | 공통 원인 이벤트 및 상관 표본. https://doi.org/10.1080/00207543.2020.1785035 |
| 고정 작업순서 | 대기 중 대체작업 가능, 병렬 조립 | DAG 및 자원 스케줄러. https://hdl.handle.net/1721.1/93851 ; https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf |
| 동일한 작업/피킹 조건 | 배치 크기, 밀도, 부품 크기, 정보시스템 변경 | 시간계수 재보정. https://doi.org/10.1080/00207543.2019.1566653 |
| 보고 오류가 전체 오류를 대표 | 즉시 정정이 기록에 없음 | 독립 실사, 검출률 계측. https://doi.org/10.1080/00207543.2020.1785035 |
| 시간 해상도가 충분 | 틱보다 짧은 정상 작업·동시 사건 | 내부 시각 이벤트 또는 시간간격 세분화. https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3 |
| 검증된 사용 목적 및 영역 | 업종·제품·작업자·정책 변경 | 적용영역 밖으로 표시하고 독립 검증. https://doi.org/10.1057/jos.2012.20 |

특정 누락률 % 또는 부족 부품 개수를 넘으면 모델이 실패한다는 범용 수치 임계점은 **not found**. 구조적 실패 조건은 위와 같이 식의 가정으로 판별하며, 시간계수의 경험적 범위는 각 작업 환경에서 확인해야 한다.

## 4. (d) 실제 완전/불완전 키트 관측과 공개 데이터 위치

### 4.1 Koudinova (2018): 직접 비교 후보

Maria Koudinova(2018), *Improving on-time delivery in a multi-product assembly factory*, Tampere University of Technology, M.Sc. thesis. 중국 Wärtsilä Suzhou STC 생산, ERP 및 수기 스프레드시트 기반 사례. 원문: https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4

| 관측 항목 | 값 | 원문 위치 |
|---|---:|---|
| 관측기간 | 14주 | §4.1.2 p.52 |
| 투입 주문 | 23 | 같은 절 |
| 완전 키트 | 6 | 같은 절 |
| 불완전 키트 | 17(23−6, 산술) | 같은 절 |
| 완료 주문 | 16 | 같은 절 |
| 완료 완전 키트 | 6 | 같은 절 |
| 완료 불완전 키트 | 10(16−6, 산술) | 같은 절 |
| 관측창 미완료 불완전 주문 | 7(17−10, 산술) | 같은 절 |
| 평균 도장/조립 착수/완료의 계획 대비 지각 | 17/18/21일 | p.53, Figure 22 설명 |
| 완전/불완전 주문별 지각 비교 | 완료품 16개, 완전 키트에 F 표기 | p.53 Figure 22 |
| WIP 수준 | 14주 추이 | p.54 Figure 23 |
| 주문별 실제/계획 생산 리드타임 | F 표시, 잘못 조기 투입한 16F 예외 | p.54 Figure 24 |

원문은 펌프, 제어반, 블로어, 밸브, 명판, 플랜지 부족과 부식된 펌프 부품의 공통 원인, 인력·공간 제약을 설명한다. 따라서 무작위 대조 실험이 아니라 교란이 있는 관측 비교다. §4.1.2–4.1.3, 위 PDF.

Figure 22에서 $L^S_u=S_u-S_u^{plan}$, $L^C_u=C_u-C_u^{plan}$ [day]를 판독하면 다음 산술량을 얻는다.

$$
L^C_u-L^S_u=(C_u-S_u)-(C_u^{plan}-S_u^{plan}).
$$

이는 실제 조립기간의 계획 대비 초과분이며 부족으로 인한 순수 인과 지연은 아니다. 전체 완료품의 평균 지각 차이 21−18≈3일도 불완전 키트 전용 지연계수가 아니다. Figure 24는 투입–실제 완료의 생산 리드타임으로 Figure 22와 경계가 다르다.

개별 막대값: **not found**(웹 PDF 스크린샷 실패로 독립 판독/디지타이징하지 못함). ERP 원시 시각 데이터 공개 파일: **not found**. 개별 SKU별 요청·보충·필요시각: **not found**. 계측 장치 교정, 시간 분해능, 시계 동기화 및 불확도: **not found**. 일 단위 표시를 ±1일의 장치 불확도로 해석하지 않는다.

[판정] 완전/불완전 분류가 있는 실제 주문 비교 자료이지만, 6/6과 10/17의 관측창 완료 비율은 인과 추정이 아니다. 완료품 그림만 사용할 경우 미완료 7건이 제외된 편향을 주의한다.

### 4.2 Ramamoorthy (2007): 부족품 수량 및 무지연 반례

Siddhartan Ramamoorthy(2007), *Lean Six-Sigma Applications in Aircraft Assembly*, Wichita State University, M.S. thesis. 원문: https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf

| 관측 | 개선 전 | 개선 후 | 원문 위치 |
|---|---:|---:|---|
| 부족 목록 조사 키트 | 20 | 20 | pp.30–34 |
| 평균 부족 부품 | 약 13 | 약 3 | Table 1 p.30, Table 2 p.34, 본문 |
| 부족 키트의 작업 영향 | 별도 대기/다음 키트 작업 | 필요한 단계 전 보충, 추가 조립 리드타임 없음 | pp.29, 33 |
| 전체 VSM 리드타임 | 26일 | 10일 | Figures 6, 9, p.33 설명 |

개선 후 관찰된 20개 키트에서 부족품은 필요한 작업 위치 이전에 보충되었다. 공급업체 개선 등이 함께 이루어졌으므로 26→10일을 순수 키트 완전성 효과 또는 누락 1개당 지연시간으로 변환하지 않는다. 원문에서 부족 목록 Table 1, 2 위치는 확인했지만 이미지 표 셀을 웹 스크린샷 접근 오류로 전사하지 못했다.

동일 과업의 완전/불완전 단건 사이클 시각 대조, 개별 부품 도착시각·장치 교정·불확도: **not found**. P1 단계별 게이트의 정성적 검증 근거로 사용하고, 이미 결과를 읽었으므로 미열람 holdout으로 부르지 않는다.

### 4.3 Hanson & Medbo (2019): 정상 키트 준비 시간

Robin Hanson, Lars Medbo(2019), *Man-hour efficiency of manual kit preparation in the materials supply to mass-customised assembly*, International Journal of Production Research 57(11), 3735–3747. DOI https://doi.org/10.1080/00207543.2019.1566653 ; 기관 PDF https://research.chalmers.se/publication/511175/file/511175_Fulltext.pdf

§2.2에서 영상 기록을 20개 활동으로 구분하며, Table 2는 사례별 평균 피킹시간과 밀도를 제공한다. 일부 대표 관측값을 재배열하면 다음과 같다(전체 15개 사례는 원문 Table 2).

| 사례 | 전체 활동 합/피킹 부품 수 [s/part] | 밀도 [picks/m²/round] |
|---|---:|---:|
| 1 | 2.9 | 2.98 |
| 4 | 5.0 | 8.1 |
| 8 | 7.2 | 6.30 |
| 11 | 7.9 | 3.30 |
| 12 | 10.7 | 0.05 |
| 15 | 22.4 | 0.08 |

Cases 8과 11은 같은 키트 준비 공정의 재설계 전후이며, 키트 구성과 피킹 정보시스템이 변경되었다. 따라서 15개 모두 독립 공장이거나 한 변수만 조작한 실험이라고 가정하지 않는다. 영상 원본 및 개별 피킹 타임스탬프, 시간계측 불확도: **not found**. 텍스트 표를 확인했으며 PDF 스크린샷 접근은 실패했다. 이 자료는 피킹시간의 크기를 확인하는 보조 데이터이지 완전/불완전 조립 사이클의 직접 검증 자료가 아니다.

### 4.4 그 밖의 원저

- Fager, Hanson, Medbo, Johansson(2021), *Links between kit quality and kit preparation design*, International Journal of Production Research 59(18), 5525–5539 (online 2020). Case A–C, 오류 유형과 정정 경로, Case A 22 ppm 및 긴급 공급 시간, Case B 보고 누락. 개별 완료시간/불확도 not found. https://doi.org/10.1080/00207543.2020.1785035 ; https://research.chalmers.se/publication/521355/file/521355_Fulltext.pdf
- Hanson & Medbo(2012), *Kitting and time efficiency in manual assembly*, International Journal of Production Research 50(4), 1115–1125. 4개 자동차 조립 사례에서 계획된 부분 키팅과 선반 공급을 비교했고 부분 키팅에서 취급시간 감소가 항상 나타나지 않았다. 이는 오류로 인한 누락과 다르다. 출판사 초록/기관 기록 근거. https://doi.org/10.1080/00207543.2011.555786 ; https://research.chalmers.se/en/publication/158737
- *Assembly station design: A quantitative comparison of the effects of kitting and continuous supply* (2012), Chalmers 기관 원저 기록: 숙련 작업자, 10개 부품 배치 구성 비교. 상세 단건 사이클 및 불확도 not found. https://research.chalmers.se/en/publication/164430
- Sonam Jain(2014), *Assembly lead time reduction in a semiconductor capital equipment plant through improved material kitting*, MIT M.Eng. thesis. 공개 초록에서 두 파일럿의 상대 개선 확인. 본문 PDF의 개별 사이클 표와 계측 불확도는 독립 확인하지 못했다. https://hdl.handle.net/1721.1/93846 ; https://dspace.mit.edu/entities/publication/1bb44016-a360-4b81-bd8c-f91bd8412b99

### 4.5 자료 충족 여부

| 요청한 자료 | 결과 |
|---|---|
| 실제 완전·불완전 주문별 비교 | Koudinova Figures 22/24, 존재·위치·본문 수치 확인 |
| 실제 불완전 키트의 무지연 사례 | Ramamoorthy §3.6 p.33, 개선 후 20개 집계 |
| 부족품별 수량 raw table | Ramamoorthy Tables 1/2 위치 확인, 셀 직접 판독 not found |
| 정상 피킹 취급시간 계수 | Hanson & Medbo Table 2, 사례별 평균값 |
| 동일 과업·조건에서 누락만 바꾼 paired cycle-level trace | **not found** |
| 부품별 요청·도착·승인, 실제 필요 시각 및 독립 단계 타임스탬프 | **not found** |
| 위 비교의 장치 교정/불확도/동기화, 원시 로그 | **not found** |
| 입력 이력과 출력이 분리된 공개 독립 holdout | **not found** |

## 5. (e) 검증 사례 및 사전 허용오차

Sargent(2013), *Verification and validation of simulation models*, Journal of Simulation 7, 12–24는 프로그램 구현의 정확성과 사용 목적에 대한 모델 정확도 검증을 분리하고, 관심 출력과 허용 정확도를 개발 초기에 설정할 것을 제안한다. 원문 https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf ; https://doi.org/10.1057/jos.2012.20

[제안] V0는 손 계산 가능한 입력의 구현 확인, V1은 실물 공정 구조 및 방향 확인, V2는 동결된 모델과 독립적인 미열람 출력의 정량 검증으로 구분한다. 이번 연구에서 V2를 이미 통과했다고 주장하지 않는다.

### 5.1 V0 인공 기준 사례

아래 수치들은 계산을 재현하기 위한 시험 입력이며 문헌 측정값이 아니다. $t_0=0$ s, $\Delta t=5$ s, 작업자/공간 항상 가용, 단계 순서 고정, 재착수시간 0. 동일 단계시간에서 비교.

| 단계 | 필수 부품 | 정상 $b_j$ [s] | 완전 키트 가용 [s] | 불완전 키트 가용 [s] |
|---|---|---:|---:|---:|
| 1 | A×1 | 40 | 0 | 0 |
| 2 | B×1 | 50 | 0 | 75 |
| 3 | C×1 | 30 | 0 | 100 |

완전 키트 P1의 S/C: 0/40, 40/90, 90/120 s. $T_0=120$ s.

불완전 P1: S/C=0/40, 75/125, 125/155 s. B 대기 35 s, C는 필요시각 이전 보충되므로 추가 대기 0 s.

$$
\hat T_I=155\ {\rm s},\qquad \hat D=155-120=35\ {\rm s}.
$$

전체 완전 키트 투입 P0를 같은 불완전 입력에 적용하면 $A_{\rm all}=100$ s, 완료 $220$ s. 실제 조립 착수 후 경과만 재면 120 s지만 주문 경계에서는 220 s이다.

| 추가 인공 시험 | 기대 결과 |
|---|---|
| 단계 2에 B,D 각 1개 필요, B 75 s, D 85 s 보충 | 마지막 부품 85 s, 대기 45 s, 완료 165 s |
| 초기 누락이 있지만 B,C가 각각 필요한 단계 전에 보충 | 완료 120 s |
| B 미보충, 관측 종료 200 s | 미완료, 누적 자재대기 160 s, 완료시각 미관측 |
| 단계 2 B 2개 요구, 75 s에 1개, 85 s에 1개 | 85 s 이전 착수 불가, 재고 음수 없음 |
| 같은 입력과 상태 저장/복원 | 완료시간·수량·예약·난수 상태 연속 실행과 동일 |

정수 틱에서 기대 결과와 정확 일치, 음수 및 중복 소비 없음이 V0의 합격 조건. 실물 검증이 아니다.

### 5.2 V2 실제 held-out 실험 설계

[제안] 공개 자료에 입력·출력이 모두 갖춰진 진짜 holdout이 없으므로 별도 실물 시험을 설계한다. 대상은 고정 BOM의 시험용 소형 조립품 또는 조립 지그. 현장 데이터 관리자가 완료 출력과 중단 결과를 숨긴다.

보정군: 완전 키트 단계별 정상 작업·취급시간, 별도 보충 작업의 요청–사용승인 시간, 재착수시간을 측정한다. 보정군으로 분포, 공정표, 지연 정의를 동결한다.

검증군: 다른 키트 ID와 작업일/공급 배치. 완전·불완전 팔을 짝지어 제품과 자원을 일치시키고 순서를 무작위/균형화한다. 표본 수는 보정군의 산포와 사전 요구 정확도에 따라 결정한다. 검증 결과 확인 후 유리한 사례만 추가하지 않는다. 완전 키트, 필요 전 보충, 필요 후 보충, 복수 동시 부족, 미보충(검열), 공유 자원 간섭을 포함한다. 생산품의 고의 오류 주입이 문제가 되면 비생산 지그를 사용한다.

| 구분 | 사전에 제공할 입력 이력 | 가려 둘 출력 및 예측 |
|---|---|---|
| event replay | BOM, 단계·소비량, 초기 실제 수량, 보충 입고·승인 시각, 자원 가용 일정, 시작 원점 | 실제 단계 착수/종료 및 완료시각, 대기시간. 모델이 이를 예측 |
| forecast | 초기 상태, 자재 요청 시각 및 공급 조건, 자원 일정, 보정군의 조건부 정정시간 분포 | 실제 입고·승인, 완료 및 대기. 모델이 보충과 완료를 함께 예측 |
| 짝 비교 | 동일한 정상 과업, 실험 팔의 조건 | 각 팔 $T$, 차이 $D=T_I-T_F$ [s], 완료 여부 |

실제 입고시각을 주는 replay는 보충 자체의 예측력을 검증하지 않는다. forecast와 혼동하지 않는다. 예측 대상은 $\hat C_j,\hat t_F,\hat T,\hat W_j,\hat D$, 완료 여부, 필요시 노동량. 모델 버전·파라미터 해시·입력 해시·난수 시드·판정 계약을 저장하고 결과를 본 후 계수를 변경하면 새 holdout이 필요하다.

근거: Sargent(2013) https://doi.org/10.1057/jos.2012.20 ; NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297 ; Hanson & Medbo(2019) https://doi.org/10.1080/00207543.2019.1566653 ; Fager et al.(2021) https://doi.org/10.1080/00207543.2020.1785035

### 5.3 오차 및 불확도

$e_u=\hat T_u-T_u^{obs}$ [s/작업품]. 양수는 늦게 예측했다는 의미. $N_c$는 관측과 예측 모두 유한한 완료시간이 있는 평가 짝의 수. 전체 $N$에서 완료 여부 일치, 미완료 및 검열 건수를 별도 판정한다. 유한 완료만 남겨 성능을 높이지 않는다.

$$
{\rm Bias}=\frac{1}{N_c}\sum_{u=1}^{N_c}e_u,\quad
{\rm MAE}=\frac{1}{N_c}\sum_{u=1}^{N_c}|e_u|,\quad
{\rm RMSE}=\sqrt{\frac{1}{N_c}\sum_{u=1}^{N_c}e_u^2}.
$$

단위는 초(s)이다. 짝 $v$의 실측 차이 $D_v^{obs}=T_{v,I}^{obs}-T_{v,F}^{obs}$, 예측 차이 $\hat D_v=\hat T_{v,I}-\hat T_{v,F}$, $e^D_v=\hat D_v-D_v^{obs}$ [s/짝]. $D=0$이 가능하므로 이를 분모로 하는 상대오차 대신 초 단위 절대오차를 쓴다. 확률모형은 사전 정한 예측구간 커버리지(포함 개수/평가 가능 관측 개수) 및 구간 폭, 그룹별 평균과 상위 분위수를 함께 평가한다.

[확립: 불확도 전파; 제안: 시간에 적용] $T=t_f-t_s$이면

$$
u_T^2=u_f^2+u_s^2-2\operatorname{Cov}(t_f,t_s).
$$

$u_s,u_f$ [s]는 시작/종료 시각의 표준불확도. 독립적이며 분해능 $\delta$ [s]에 균일하게 반올림한다는 가정 아래 눈금의 표준불확도는 각각 $\delta/\sqrt{12}$, 차이의 눈금 성분은 $\delta/\sqrt{6}$. 실제 스캔 지연, 시계 동기화, 영상 코딩·인간 반응 및 교정 불확도는 추가로 측정해야 한다. 모르면 not found. NIST Taylor & Kuyatt(1994), TN1297 §§3–7, Appendix A https://www.nist.gov/pml/nist-technical-note-1297 ; Gust, Graham, Lombardi(2009), NIST SP960-12 https://www.nist.gov/publications/stopwatch-and-timer-calibrations-2009-edition

이산화 오차는 계측오차와 다르다. 사건을 다음 틱으로 올리면 한 번의 지연은 $0\le\epsilon_{\rm tick}<\Delta t$. 반복 단계에서 오차가 누적될 수 있으므로 시간간격을 세분화해 수렴 여부를 확인한다. 모델 파라미터/랜덤성/수치 오차와 관측 불확도를 구분하고 공분산이 있는 경우 함께 고려한다.

### 5.4 사전 판정 계약

[제안] 허용오차 $\tau_{\rm use}$ [s]는 모델 사용 목적에서 먼저 결정한다. 예: 작업 순서 선택이나 버퍼 조정 결정을 바꾸지 않을 수 있는 최대 오차. 가상 정상 120 s 사이클에서 시험 책임자가 10 s 오차를 허용한다고 선언하면 $\tau=10$ s로 동결 가능하다. 이 수치는 시험 설계 예시이며 문헌의 범용 허용오차가 아니다. 실제 현장 목표치 not found. 측정·수치 불확도가 목표보다 크면 허용오차를 사후 확장하지 않고 시험 해상도를 높인다.

보수적인 단건 판정 예시:

$$
\text{pass if } |e_u|+U_{e,u}\le\tau,\qquad
\text{fail if } |e_u|-U_{e,u}>\tau .
$$

사이 구간은 inconclusive. $U_{e,u}$ [s]는 사전에 정의된 커버리지의 확장 불확도. 전체 그룹과 각 팔의 MAE/Bias, 완료 여부, 예측구간 커버리지의 합격조건 및 표본 수를 사전 동결한다. 그룹 통계의 신뢰상한을 쓰려면 신뢰수준과 재표집 단위를 고정한다. 이미 포함된 불확도 성분을 중복 반영하지 않는다. 이는 본 보고서가 제안하는 계약이지 NIST 또는 Sargent가 이 조립시간 전용 식을 강제한다는 주장이 아니다.

근거: 사전 허용 정확도 Sargent(2013) https://doi.org/10.1057/jos.2012.20 ; 불확도 평가 NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297

**실제 독립 검증 결과: not found / 미실시.** 구현 기대값과 실제 시험 계약을 명시했으며, 인공 시험이나 이미 읽은 공개 사례를 미열람 실측 검증으로 대체하지 않는다.

## 6. 공통 엔진 적용

[제안] 공정 독립 엔진의 시간·단위·상태 관리와 조립 프로파일의 BOM·선행관계·계수 관리를 분리한다. 수량/시각 동기화는 모든 업종에 공통이고, 정상 시간·정정 계수·운전영역은 공장별로 관리한다.

| 방향 | 필드 | 단위/타입 |
|---|---|---|
| 입력 | jobId, productId, bomRevision | ID |
| 입력 | requiredPartsByStage, initialAcceptedStock | SKU별 정수 개수 |
| 입력 | stages, predecessors | DAG, stageId |
| 입력 | nominalDuration | s/단계 또는 조건부 분포 |
| 입력 | availabilityEvents | timestamp [s], SKU, qty [개], approval |
| 입력 | resourceCalendar, releasePolicy | 가용 일정, FULL_KIT/STAGE_KIT |
| 입력 | recoveryRouteParameters, timeStep | 분포 [s], 불확도, s |
| 상태 | free, reserved, consumed, rejected | SKU별 개수 |
| 상태 | stageProgress, remainingWork, waitReason | 단계·s·원인 |
| 상태 | eventQueue, requestIds, resourceReservations, rngState | 상태 저장/복원 |
| 출력 | completionTime, elapsedTime | s, 미완료는 null 및 검열 |
| 출력 | missingWait, resourceWait, handlingTime, restartTime | s/작업품 |
| 출력 | laborTime | person·s/작업품 |
| 출력 | assemblyProgress, kitComplete, completedGood | [0,1], bool, bool |
| 출력 | errorMetrics, evidenceStatus | 분모/분자/단위, derived/observed/calibrated/validated/not found |

구현 의사코드(입고와 착수가 같은 시각일 때 입고를 먼저 처리하는 선택은 사전에 선언):

    at each event time or tick:
        apply arrivals and quality acceptance
        apply finished work and release resources
        update inventories and reservations
        for each eligible job in fixed scheduling order:
            check precedence and release policy
            if required material and resources available:
                atomically reserve correct quantities and resources
                start or resume stage
            else:
                record material/resource/both wait flags
                issue at most one active recovery request per shortage record
        advance actual working intervals only
        if every mandatory stage and final test passes:
            mark job completed_good
        record events, counters, snapshot and RNG state

중단 작업품이 위치를 계속 점유하는 경우와 버퍼로 이동하는 경우를 구분한다. 보충 후 작업장 재확보를 기다릴 수 있다. 실제 관측 근거: Koudinova(2018) §4.1.2–4.1.3 https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4

관측 종료 $H$에 미완료 주문은 $C>H$ 또는 검열 상태로 기록하며 0시간 또는 정상 완료로 만들지 않는다. 누적 대기시간과 재공 상태를 보존한다. 시간 간격이 작업보다 길면 내부 물리시각 이벤트 또는 틱 세분화가 필요하다. 저장/복원에서 이벤트, 예약, 진행 상태와 난수 상태를 포함하는 것은 본 보고서의 구현 선택이다. 동기화 배경: https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3

업종별 연결 예시는 실측 결과가 아니다.

| 업종 | 가용성 조건 | 완료 관측량 | 별도 검증 물리 |
|---|---|---|---|
| 배터리 팩 | 셀/모듈, 버스바, 체결품, 검사 승인 | 장착 및 검사 통과시각 | 전기·열·용접 품질 |
| 금속 제품 | 가공품, 체결품, 지그/도면 | 조립 합격시각 | 치수, 토크-체결력 |
| 코팅 후 조립 | 코팅 합격품, 부속품 | 공급·장착 완료 | 경화·표면 특성 |
| 기계 장비 | BOM, 절차, 공유 인력·공간 | 기능 검사 및 인계 | 기구 성능 |
| 키트 준비/운반 | 수량 정확성, 용기, 물류자 | 키트 준비/단계별 보충 시각 | 운송 경로·장비 능력 |

## 7. 확립·관행·논쟁 및 한계

| 주장 | 근거 수준 | 출처 |
|---|---|---|
| 필요한 입력을 모두 확보한 뒤 동기화된 작업 시작 | 확립: 수학적 제약 | https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3 |
| 완전 키트 투입 원칙 | 관행/권고 | https://doi.org/10.1080/00207549208948166 |
| 불완전 키트라도 필요 전 보충 시 추가 지연 없을 수 있음 | 확립: 조건부 유도 및 사례 | https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf |
| 불완전 키트가 더 많은 대기·재공을 유발하는 경향 | 조건부 관측, 교란 존재 | https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4 |
| 완전 키트 또는 키팅이 항상 최적 | 보장 없음/조건부 | https://doi.org/10.1080/00207543.2011.555786 ; https://doi.org/10.1016/0925-5273(92)90109-K |
| 모든 누락은 독립, 범용 분포를 가짐 | 미확립; 공통 부족 관측 | https://doi.org/10.1080/00207543.2020.1785035 |
| 제안 모델이 사용자 공장의 완료시간을 허용오차 이내 예측 | 미검증; 독립 측정 not found | https://doi.org/10.1057/jos.2012.20 |

접근 한계와 설계 결정: Koudinova, Ramamoorthy, Fager, Hanson & Medbo의 기관 PDF에서 필요한 본문 및 표의 텍스트를 열어 읽었다. 웹 스크린샷 호출이 캐시 오류로 실패하여 이미지 표의 개별 셀과 막대 수치를 임의 전사하지 않았다. Sargent PDF 첫 페이지는 스크린샷 확인 성공. Ronen, Caputo 등 출판사 원문은 접근 제한/직접 열기 오류로 공개 초록과 기관 원저 기록을 이용했다. Baccelli 책은 기관 서지·초록을 확인했지만 PDF 직접 열기 실패. Jain, Sedore MIT 자료는 원저 서지·초록 범위에서 이용했다. 이들을 전체 원문 열람했다고 주장하지 않는다. 표의 수치는 인용된 조건에 한정한다. 공개되지 않은 계측 불확도 및 보충 분포는 not found. 인공 시험 입력, 이벤트 처리 순서, 시간 분해능 및 허용오차 예시는 사용자 확정값이 아닌 보고서 설계 선택이다. 실제 정확도 승인 보류.

## 8. 주요 참고문헌

1. Baccelli, F., Cohen, G., Olsder, G. J., Quadrat, J. P. (1992). *Synchronization and Linearity: An Algebra for Discrete Event Systems*. Wiley. https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3
2. Ronen, B. (1992). The complete kit concept. International Journal of Production Research 30(10), 2457–2466. https://doi.org/10.1080/00207549208948166 ; https://cris.tau.ac.il/en/publications/the-complete-kit-concept/
3. Bozer, Y. A., McGinnis, L. F. (1992). Kitting versus line stocking: A conceptual framework and a descriptive model. International Journal of Production Economics 28(1), 1–19. https://doi.org/10.1016/0925-5273(92)90109-K ; https://deepblue.lib.umich.edu/bitstream/handle/2027.42/29734/0000070.pdf
4. Hanson, R., Medbo, L. (2012). Kitting and time efficiency in manual assembly. International Journal of Production Research 50(4), 1115–1125. https://doi.org/10.1080/00207543.2011.555786
5. Assembly station design: A quantitative comparison of the effects of kitting and continuous supply (2012). Chalmers 원저 기록. https://research.chalmers.se/en/publication/164430
6. Caputo, A. C., Pelagagge, P. M., Salini, P. (2015). Modeling errors in kitting processes for assembly lines feeding. IFAC-PapersOnLine 48(3), 338–344. https://doi.org/10.1016/j.ifacol.2015.06.104
7. Caputo, A. C., Pelagagge, P. M., Salini, P. (2017). Modelling human errors and quality issues in kitting processes for assembly lines feeding. Computers & Industrial Engineering 111, 492–506. https://doi.org/10.1016/j.cie.2017.04.004
8. Caputo, A. C., Pelagagge, P. M., Salini, P. (2017). Modeling errors in parts supply processes for assembly lines feeding. Industrial Management & Data Systems 117(6), 1263–1294. https://doi.org/10.1108/IMDS-08-2016-0333 ; https://iris.uniroma3.it/handle/11590/329883
9. Fager, P., Hanson, R., Medbo, L., Johansson, M. I. (2021, online 2020). Links between kit quality and kit preparation design. International Journal of Production Research 59(18), 5525–5539. https://doi.org/10.1080/00207543.2020.1785035 ; https://research.chalmers.se/publication/521355/file/521355_Fulltext.pdf
10. Hanson, R., Medbo, L. (2019). Man-hour efficiency of manual kit preparation in the materials supply to mass-customised assembly. International Journal of Production Research 57(11), 3735–3747. https://doi.org/10.1080/00207543.2019.1566653 ; https://research.chalmers.se/publication/511175/file/511175_Fulltext.pdf
11. Koudinova, M. (2018). *Improving on-time delivery in a multi-product assembly factory*. MSc thesis, Tampere University of Technology. https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4
12. Ramamoorthy, S. (2007). *Lean Six-Sigma Applications in Aircraft Assembly*. MS thesis, Wichita State University. https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf
13. Jain, S. (2014). *Assembly lead time reduction in a semiconductor capital equipment plant through improved material kitting*. MEng thesis, MIT. https://hdl.handle.net/1721.1/93846
14. Sedore, B. W. C. (2014). *Assembly lead time reduction in a semiconductor capital equipment plant through constraint based scheduling*. MEng thesis, MIT. https://hdl.handle.net/1721.1/93851
15. ISO (2014). ISO 22400-2:2014, Automation systems and integration — Key performance indicators for manufacturing operations management — Part 2: Definitions and descriptions. https://www.iso.org/obp/ui/?_escaped_fragment_=iso%253Astd%253A54497%253Aen
16. Taylor, B. N., Kuyatt, C. E. (1994). *Guidelines for Evaluating and Expressing the Uncertainty of NIST Measurement Results*. NIST TN1297. https://www.nist.gov/pml/nist-technical-note-1297
17. Gust, J. C., Graham, R. M., Lombardi, M. A. (2009). *Stopwatch and Timer Calibrations (2009 edition)*. NIST SP960-12. https://www.nist.gov/publications/stopwatch-and-timer-calibrations-2009-edition
18. Sargent, R. G. (2013). Verification and validation of simulation models. Journal of Simulation 7, 12–24. https://doi.org/10.1057/jos.2012.20 ; https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf

## 9. 최종 권고-근거 URL 매핑

| ID | 권고 | 판정 | 근거 URL |
|---|---|---|---|
| M111-R01 | BOM SKU별 수량 및 AND 게이트 | 구조 채택 | https://doi.org/10.1080/00207549208948166 ; https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3 |
| M111-R02 | 단계별 max 연산과 양의 차이로 조건부 부족대기 계산 | 구조 채택 | https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3 ; https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf |
| M111-R03 | FULL_KIT과 STAGE_KIT를 별도 투입 정책으로 비교 | 조건부 채택 | https://doi.org/10.1080/00207549208948166 ; https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf ; https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4 |
| M111-R04 | 공유 작업장·인력·재고 예약 및 차용 상태화 | 채택 | https://hdl.handle.net/1721.1/93851 ; https://doi.org/10.1080/00207543.2020.1785035 ; https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4 |
| M111-R05 | 피킹 부품/요구 수량/검수 키트/보고 오류 분모 분리 | 채택 | https://doi.org/10.1080/00207543.2020.1785035 ; https://www.iso.org/obp/ui/?_escaped_fragment_=iso%253Astd%253A54497%253Aen |
| M111-R06 | 조건부 오류 사건 트리, 배치 공통 부족, 정정 경로 | 구조 채택, 계수 보류 | https://doi.org/10.1016/j.ifacol.2015.06.104 ; https://doi.org/10.1016/j.cie.2017.04.004 ; https://doi.org/10.1080/00207543.2020.1785035 |
| M111-R07 | 정상 키트 준비 2.9–22.4 s/part는 참고 범위로만 사용 | 자체 계측 필요 | https://doi.org/10.1080/00207543.2019.1566653 ; https://research.chalmers.se/publication/511175/file/511175_Fulltext.pdf |
| M111-R08 | 22 ppm을 범용 누락확률로 사용하지 않음 | 채택 | https://doi.org/10.1080/00207543.2020.1785035 |
| M111-R09 | 완전/불완전 Figure 22/24 검토, 미완료 및 교란 분리 | 정성 근거, 정량 보류 | https://trepo.tuni.fi/bitstream/handle/123456789/26747/Koudinova.pdf?isAllowed=y&sequence=4 |
| M111-R10 | 필요시각 전 보충 무지연 사례를 테스트에 포함 | 채택 | https://soar.wichita.edu/bitstream/handle/10057/1167/t07043.pdf |
| M111-R11 | 영상·스캔·PLC 시간의 불확도와 노동/경과시간 계측 | 채택 | https://doi.org/10.1080/00207543.2019.1566653 ; https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.nist.gov/publications/stopwatch-and-timer-calibrations-2009-edition |
| M111-R12 | 사전 허용오차·모델·입력 이력 동결 및 독립 replay/forecast 검증 | 시험계획, 결과 not found | https://doi.org/10.1057/jos.2012.20 ; https://www.nist.gov/pml/nist-technical-note-1297 |
| M111-R13 | 실측 보충시간/재착수계수/불확도 없으면 미검증 표시, 업종 간 무단 전이 금지 | 채택 | https://doi.org/10.1108/IMDS-08-2016-0333 ; https://doi.org/10.1057/jos.2012.20 |
| M111-R14 | 수량 보존·동일시각 사건 순서·저장/복원을 인공 테스트로 검증 | 구현 제안 | https://repository.tudelft.nl/record/uuid:1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3 ; https://doi.org/10.1057/jos.2012.20 |
