---
id: Q127-webgpt
question_id: Q127
domain: logistics
source: webgpt
title: 서플라이어 파크 — 라인 옆 버퍼의 하한 · 상한과 2시간마다 다시 짜는 배송
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q127 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q127 연구 보고서 — 안전재고 도달시간 우선과 차량 BOM 완결성 우선의 비교

조사일: 2026-11-28. 범위: 자동차 공급업체 단지 → 조립라인 버퍼의 운송계획, 다품목 재고경로문제(IRP), 조립부품 배분(ATO/MTS), 라인 공급·키팅, 유한 기간 이산사건 시뮬레이션의 재현 가능한 검증.

## 0. 결론과 근거의 강도

**권고: 안전재고 도달시간을 폐기하지 말고, 그것을 위험 제약으로 사용하면서 BOM 완결성 및 실제 조립 가능량의 한계 증가를 배차 후보의 가치에 반영하는 혼합 정책을 시험한다.** 단, 동일 차량 부품을 무조건 같은 트럭에 싣거나 물리적으로 묶을 필요는 없다. 특히 현재처럼 공장·품목별 재고를 합산하는 엔진에서는 논리적인 수량 배분만으로 1차 검증이 가능하다.

| 판정 | 내용 | 근거 |
|---|---|---|
| 확립된 연구 결과(해당 모형 내) | 공급업체 단지에서 품목별 재고 상·하한을 만족하면서 다품목·다공급업체 운송을 계획할 수 있다. | Wang & Chen (2019), https://doi.org/10.1016/j.cor.2018.09.004 |
| 확립된 연구 결과(해당 모형 내) | 조립에 여러 부품이 필요한 경우, 주문별 부품 배분을 다차원 배낭문제로 정식화할 수 있으며 개별 재고 보충과 배분은 다른 의사결정이다. | Akçay & Xu (2004), https://doi.org/10.1287/mnsc.1030.0167 |
| 사례 및 조건부 결과 | 라인 재고공급과 키팅 중 하나가 항상 우월하지 않다. 생산 방식, 재고 위치, 생산능력, 제품 믹스, 순서에 따라 차이가 난다. | Limère et al. (2012), https://doi.org/10.1080/00207543.2011.588625 ; Thürer et al. (2019), https://doi.org/10.1080/21681015.2019.1695152 ; Müllerklein et al. (2022), https://doi.org/10.1016/j.cie.2022.108288 |
| 미확립 | 동일한 공급업체 단지, 동일 트럭·버퍼·BOM·수요·시드에서 안전재고 도달시간(TSS)과 BOM 완결성 우선순위를 직접 비교한 공개 수치: **not found**. | 조사한 직접 관련 문헌: https://doi.org/10.1016/j.cor.2018.09.004 ; https://doi.org/10.1287/mnsc.1030.0167 ; https://doi.org/10.1080/21681015.2019.1695152 |
| 우리 시스템의 검증 가설 | 안전재고 하한을 가능한 한 보존하면서, 결품 때문에 시작하지 못하는 작지를 실제로 열어 주는 운송의 가치를 평가하면 품목 독립적 우선순위의 오판을 줄일 수 있다. | 위 세 연구에 기반한 본 보고서의 설계 제안. 성능 개선 폭: **not found**(미실행). |

핵심 차이는 **재고 한계 도달의 위험**과 **완제품 생산 가능 여부**가 같은 상태변수가 아니라는 점이다. 먼저 소진될 재고를 보호하는 것과, 다른 필수 부품이 모두 있는 작지의 마지막 부족분을 채우는 것은 일치할 수도, 충돌할 수도 있다. 어느 쪽이 더 좋은지는 안전재고 수준, 도착 가능 시점, 다른 부품의 가용 여부, 조립 순서, 운송 제약과 평가 장부에 의존한다. 아래의 반례는 이 차이를 직접 보인다.

### 0.1 조사 방법 및 한계

일반 웹 검색으로 제시된 PII/DOI 및 논문 제목을 추적하고, 공급업체 단지 배차, deterministic/dynamic inventory routing, assemble-to-order component allocation, automotive line feeding/kitting, 공개 벤치마크, common random numbers 관련 자료를 탐색했다. 출판사 원문 페이지, 저자 소속기관 공개 원고, 연구자 데이터 페이지 및 공식 도구 문서를 열어 확인했다. 딥리서치 도구는 사용하지 않았다.

Wang & Chen의 ScienceDirect 전문 직접 열기는 403 응답이었다. 공개 검색 색인에 수록된 출판사 초록, 서론 및 절별 발췌와 British Library 서지를 대조했으나, §3.2 GM 전체 의사코드, 표별 원수치, 전체 수학모형과 원시 사례 데이터까지는 확보하지 못했다. 따라서 본 보고서의 시간도달식·제약식은 명시적으로 재구성한 모형이며 저자의 식 번호나 정확한 GM을 재현한 것이 아니다. CIRRELT 및 Lancaster PDF는 본문 텍스트를 확인했지만 일부 페이지 이미지 요청은 cache miss였다. Glasserman & Yao의 PDF는 첫 페이지 이미지도 확인했다. 공개 검색으로 확인하지 못한 사항은 not found로 표기한다. 이는 문헌 자체가 존재하지 않는다는 증명이 아니다.

프로젝트 전제는 질문과 내부 00-PROJECT-BRIEF.md(2026-11-28, 잠정 내부 설명)에서 취했다. 내부 상태 및 수치에 대한 공개 검증 URL은 not found이며, 실제 OEM 공장의 계측값으로 취급하지 않는다. 이 보고서는 외부 연구 원문의 재서술 및 우리 시스템을 위한 설계·실험 계획이며 엔진 코드를 수정하거나 실제 시뮬레이션을 실행한 결과가 아니다.

## 1. 원 질문의 직접 문헌: Wang & Chen (2019)

Yu Wang, Feng Chen (2019), “Packed parts delivery problem of automotive inbound logistics with a supplier park”, Computers & Operations Research 101, 116–129.
- DOI: https://doi.org/10.1016/j.cor.2018.09.004
- 질문의 원문 링크: https://www.sciencedirect.com/science/article/abs/pii/S0305054818302430
- 출판사 페이지: https://www.sciencedirect.com/science/article/pii/S0305054818302430
- British Library 서지: https://eld.bl.uk/catalog/100070597180_0x000001

### 1.1 결정의 실제 대상

출판사 공개 설명으로 확인되는 상황은 다음과 같다. 중국 자동차 제조사 사례에서 차종·사양별 BOM과 조립 순서가 정해지며, 차체는 일정한 TAKT로 이동한다. 품목의 소비 시점은 해당 차체가 그 부품을 쓰는 공정에 도달하는 시점이다. 공급업체 단지에서 원래의 동일 품목 포장 단위로 출하하며, 각 버퍼는 하한(안전재고)과 상한(공간 제약)을 갖는다. 2시간마다 배송을 계획한다. 기존 GM은 한 shipment에 한 품목만 허용하며, 논문의 개선안은 여러 품목·공급업체를 한 shipment로 처리할 수 있게 한다.

연구의 목적은 모든 시점에서 상·하한과 트럭 적재 제약을 지키면서 총 운송시간을 최소화하는 것이다. 시간 인덱스 정수계획 및 열 생성과 분기한정 기반 휴리스틱(CGBB)을 제시하고, 무작위 생성 사례와 실제 사례에서 CPLEX 및 기존 GM과 비교했다. 저자들은 CGBB가 양질의 해를 효율적으로 구하고 GM을 크게 능가했다고 보고했다. 정확한 개선율은 not found. 출처: https://www.sciencedirect.com/science/article/abs/pii/S0305054818302430 ; https://www.sciencedirect.com/science/article/pii/S0305054818302430

### 1.2 이 연구가 입증하지 않은 것

- 2시간은 해당 현장의 재계획 간격이다. 모든 자동차 공장의 권장 간격이나 논문의 수학적 계획기간 전체가 반드시 2시간이라는 근거는 not found.
- BOM은 예정 소비량을 계산하는 데 쓰인다. 동일 차량 BOM의 부품을 한 차량 단위로 운송·예약하는 목적함수가 추가되었다는 근거는 not found.
- 기존 GM의 정확한 우선순위가 본 보고서의 TSS 식과 동일하다는 근거는 not found(§3.2 전문 미확보).
- CGBB 대 GM의 개선에는 단일 품목 제한 완화와 경로·시점 최적화가 함께 들어간다. 이를 BOM 우선순위의 순수 효과로 분리한 실험 결과는 not found.
- 원 논문의 강제 재고 하한·결정론적 소비와 우리 시스템의 결품 정지·작지 완료·지각 비용은 다른 평가 체계다. 논문에서 운송시간이 감소했다고 우리 총비용·정시율 개선이 보장되지 않는다.

근거: https://doi.org/10.1016/j.cor.2018.09.004 ; 내부 프로젝트 설명(공개 URL: not found).

## 2. (a) 운영 정의와 의사결정 시점의 가용 정보

### 2.1 우리 시스템에 적용할 상태와 시간

질문의 설정을 따르며 1틱 = 30초, 2시간 = 240틱, 1일 = 2,880틱이다. Leipzig의 내부 예시 실행 길이 24,780틱은 8.60417일에 해당한다(단위 환산). 실제 판별 시에는 판의 종료 틱을 설정 파일에서 읽고 모든 판을 24,780으로 가정하지 않는다.

재계획 시점은 $t_k=t_0+240k$ 틱. 계획 예측 길이 $H$와 재계획 간격 $\Delta=240$은 별개다. 기존 확정 운송은 도착 전까지 계획에 포함시키되 이미 실행 중인 트럭을 임의로 초기화하거나 물량을 중복계상하지 않는다. 계획구간을 넘는 운송을 금지하는 것도 별개 정책이므로 비교 팔 전체에서 동일하게 처리한다. 이는 본 보고서의 설계다.

| 기호 | 단위/의미 | 시점 $t$에 얻을 정보 |
|---|---|---|
| $i=(p,c)$ | 공장 또는 버퍼 $p$, 품목 $c$ | 품목 및 소비 위치 |
| $I_i(t)$ | 개, 실제 사용 가능한 현재 재고 | 현재 보유량; 검수·하역이 끝난 것만 |
| $L_i,U_i$ | 개, 안전재고 하한·버퍼 상한 | 설정값; 하한과 실제 결품점은 다름 |
| $b_i,v_i$ | 개/포장, 부피/포장 | 포장·트럭 적재 데이터 |
| $d_i(t,u)$ | 개, 미래 틱 $u$에서 예상 소비량 | 현재 공개된 생산 순서, 작지, BOM 및 예측만 |
| $A_i(t,u)$ | 개, 시점 $t$에 확정된 운송 중 $u$에 사용 가능할 것으로 예상되는 수량 | 이동·도크·하역 상태, 예상 도착/사용 가능 틱 |
| $a_{ij}$ | 개/배치, 조립 배치 $j$가 품목 $i$에서 소비할 수량 | 배치·차종·사양별 BOM, 배치 크기 반영 |
| $r_j,d_j,C_j,Q_j$ | 작지 발행·납기·완료 틱, 작지 수량 | 미래 $C_j$는 알 수 없음 |
| $\ell_{ir}(t)$ | 틱, 후보 경로 $r$가 품목 $i$를 사용할 수 있게 할 때까지의 예상 리드타임 | 트럭 위치, 운행·휴식, 예상 상하차·도크 대기·경로 |
| $H,T$ | 틱, 예측 길이·실행 종료 시점 | 실험 시작 전 고정하거나 동일 규칙으로 결정 |

논문 원형은 차체 순서가 고정되어 미래 소비가 알려진 결정론적 문제다. 동적 IRP는 미래 수요가 점진적으로 공개되는 별개 문제다. 근거: Wang & Chen (2019), https://doi.org/10.1016/j.cor.2018.09.004 ; Roldán, Basagoiti & Coelho (2016), Computers & Operations Research 74, 14–20, https://doi.org/10.1016/j.cor.2016.04.004 ; Ostermeier, Jaehnert & Deuse (2023), Production & Manufacturing Research 11(1), 2200808, https://doi.org/10.1080/21693277.2023.2200808 .

실제 엔진에서 소비는 결품이 발생하면 멈춘다. 배차 우선순위를 계산할 때 실제 소비가 멈췄다는 이유로 수요 예측까지 0으로 만드는 오류를 피해야 한다. 공개된 미처리 작지에서 무결품 기준 예정 소비와 예상 대기수요를 계산하고, 후보별 실제 소비는 짧은 예측 실행 또는 별도 조립 할당기로 평가한다. 실현된 미래 수요, 이후 고장·교통 난수, 미래 완료 시점은 정책에 공개하지 않는다. 이 정보 계약은 우리 실험의 제안이며 Wang & Chen의 직접 실험 결과가 아니다.

### 2.2 BOM을 소비 시계열로 변환

고정된 생산순서의 경우 배치 또는 차량 $j$가 품목 $i$를 사용하는 예정 틱을 $\sigma_{ij}$라 하면 다음처럼 계산할 수 있다.

$$d_i(t,u)=\sum_{j\in \mathcal J_t} a_{ij}\mathbf1\{\sigma_{ij}=u\}.$$

$\mathcal J_t$는 현재 알려진 생산계획 집합이다. $a_{ij}=0$이면 소비하지 않는다. 차체 투입 틱과 실제 공정 사용 틱이 다를 때는 품목별 공정 오프셋을 반영한다. 우리 엔진에서 배치의 모든 부품이 시작 시 동시에 소비된다면 $\sigma_{ij}$를 배치 시작 예정 틱으로 통일한다. 식은 본 보고서의 구현용 재구성이다. 이 구조의 근거는 Wang & Chen의 BOM/차체 순서 설명: https://www.sciencedirect.com/science/article/abs/pii/S0305054818302430 .

## 3. (b) 표준 방법 및 구현 수식

### 3.1 안전재고 도달시간(TSS) 및 실제 결품 도달시간

품목별 미래 재고의 기본 예측(아직 후보 배송을 추가하지 않은 상태):

$$\widehat I_i(t+h\mid t)=I_i(t)+\sum_{u=t+1}^{t+h} A_i(t,u)-\sum_{u=t+1}^{t+h} d_i(t,u),\quad h=0,\ldots,H.$$

여기서 $I_i(t)$는 해당 틱 이벤트 처리 후의 상태이며 동일 틱에서 도착과 소비가 있을 경우 엔진의 실제 처리 순서를 그대로 적용한다. 음수는 실제 재고가 아니라 예상 미충족 필요량을 나타낸다. 이 선형 예측은 배치별 소비 지연을 직접 반영하지 않는 의도적인 위험 추정량이다.

안전재고 도달시간(time-to-safety-stock, TSS), 하한 위반시간, 실제 예정 소비를 충족하지 못하는 시간을 구분한다.

$$\tau_i^{S}=\min\{h\ge0:\widehat I_i(t+h\mid t)\le L_i\},$$
$$\tau_i^{V}=\min\{h\ge0:\widehat I_i(t+h\mid t)<L_i\},$$
$$\tau_i^{0}=\min\{h\ge0:\widehat I_i(t+h\mid t)<0\}.$$

검색 범위는 $0\le h\le H$; 집합이 비면 범위 내 미발생으로 $\infty$를 반환한다. $\infty$는 영원히 안전하다는 뜻이 아니다. 배치 소비가 순간적으로 일어날 때는 한 틱 내 소비 직전 필요량과 사용 가능 재고의 비교를 통해 정확한 결품 발생을 기록한다. 재고가 정확히 0이어도 현재 소비가 이미 충족되었다면 그 자체로 정지를 뜻하지 않는다.

일정 소비율 $\rho_i>0$ 개/틱, 미래 입고 없음, 연속시간 근사라면

$$\tau_i^S\approx\max\{0,(I_i-L_i)/\rho_i\}.$$

$\rho_i=0$이면 이미 하한에 도달한 경우 0, 아니라면 $\infty$. 이 근사값을 변동 수요·배치 소비의 정확한 판정값으로 쓰지 않는다. 구현에서는 위의 누적 소비식 또는 이벤트 스캔을 우선한다.

후보 경로의 하한 위반 전 여유시간:

$$s_{ir}=\tau_i^V-\ell_{ir}(t).$$

도착이 소비보다 먼저 처리되어야 하는 틱이면 동일 틱의 순서까지 검사한다. $s_{ir}<0$이면 후보 배송이 이미 예측되는 하한 위반을 제때 막지 못한다. 그렇더라도 향후 정지시간을 줄일 수 있으므로 무조건 버리지 않는다. 특히 도착 자체가 불가능한 후보와 뒤늦게라도 유용한 후보는 구분한다.

기본 팔은 $\tau_i^S$가 작은 품목 우선, 변형 팔은 경로별 $s_{ir}$가 작은 위험 우선으로 정의한다. 후자는 단순 TSS와 동일하지 않으므로 별도의 민감도 비교로 기록한다.

재고 하한 및 방문 전 보충이라는 계열의 직접 근거: Luca Bertazzi, Giuseppe Paletta, M. Grazia Speranza (2002), “Deterministic Order-Up-To Level Policies in an Inventory Routing Problem”, Transportation Science 36(1), 119–132, https://doi.org/10.1287/trsc.36.1.119.573 . 이 연구는 다품목·다수 고객의 최소·최대 재고 및 방문경로를 함께 다룬다. 위 TSS와 리드타임 여유식은 그 제약의 우리 엔진용 운영적 정의이지 논문에서 동일 이름으로 검증한 점수라는 뜻이 아니다.

### 3.2 보충량: (s,S), order-up-to, 포장 단위

도착 예상 틱 $\eta_r=t+\ell_{ir}$에서 신규 배송 직전의 예측 실재고를 $\widehat I_i^-(\eta_r)$라 하고, 기존 확정 입고·예약 물량을 중복계상하지 않았다고 가정한다. 목표재고 $S_i\le U_i$, 발주점 $s_i$를 두면 단순 order-up-to의 포장 수는

$$m_i=\max\left(0,\left\lfloor\frac{S_i-\widehat I_i^-(\eta_r)}{b_i}\right\rfloor\right),\quad q_i=b_i m_i.$$

실제 보충은 발주 조건(예: 예측 재고가 $s_i$ 이하)과 공급지 가용량, 적재용량, 도착 전후 모든 미래 상한을 동시에 확인한다. 위 식은 목표를 넘지 않게 내림하는 정책이다. 포장 크기 때문에 정확한 목표 도달이 불가능한 경우, 상한 내의 대안 포장 수들을 후보로 둔다. 부족분을 올림으로 채우는 방식은 상한 위반 여부를 별도로 확인한다. 지연 동안 미처리 소비량이 발생했다면 그것을 실제 재고 공간으로 오인하지 않도록 물리 재고와 미처리수요를 분리한다.

$$\sum_i v_i m_{ir}\le V_r,\qquad m_{ir}\in\mathbb Z_{\ge0}.$$

$V_r$는 트럭의 허용 부피, 실제 엔진의 중량·팔레트·도크·운행·휴식 제약을 함께 적용한다. $s_i$는 발주 신호이고 $L_i$는 보호하려는 하한이므로 동일 값일 필요는 없다.

근거: Bertazzi et al. (2002), https://doi.org/10.1287/trsc.36.1.119.573 ; Roldán et al. (2016), https://doi.org/10.1016/j.cor.2016.04.004 ; Wang & Chen (2019), https://doi.org/10.1016/j.cor.2018.09.004 . 수식의 포장 반올림·ETA·공급지 제약은 우리 구현을 위한 재구성이다.

### 3.3 재고경로문제(IRP)의 시간 인덱스 모형

다음은 논문과 같은 종류의 버퍼·운송 제약을 갖는 축약 재구성으로, 원 논문의 정확한 변수·식 번호가 아니다. 경로 후보 $r$에는 출발시점, 방문순서, 포장별 적재·하역 수량, 사용 가능 틱을 포함한다. $z_r\in\{0,1\}$는 해당 트럭 운송 후보의 선택 여부, $A_{ir,u}$는 후보가 틱 $u$에 버퍼 $i$에 공급하는 개수, $c_r$는 총 운송시간(트럭-틱)이다.

$$\min_{z}\sum_r c_r z_r$$

$$I_{i,u}=I_{i,u-1}+A^{\rm fixed}_{i,u}+\sum_r A_{ir,u}z_r-d_{i,u},$$

$$L_i\le I_{i,u}\le U_i,\qquad
\sum_{r:\,k(r)=k,\;u\in\mathcal T_r}z_r\le1.$$

$k(r)$는 경로에 연결된 트럭이고 $\mathcal T_r$는 트럭을 점유하는 틱 집합이다. 확정 운송의 점유구간도 빼고, 선택된 경로 간 위치·연결성, 휴식 및 공급지 재고의 시간별 한계, 도크 자원, 각 포장/중량/부피의 조건을 추가해야 한다. 경로를 미리 생성할 때 이러한 조건을 확인하거나 모형 안에서 직접 처리한다. 재고가 같은 순간 상한과 하한을 만족해야 하므로 처리 순서상 중간 상태도 검사한다.

강제 하한을 지킬 수 없는 상황은 수학적으로 infeasible일 수 있다. 우리처럼 정지를 허용하여 현실적 부족을 측정하는 모델에서는 $U_i$ 및 안전·법규 제약은 하드 제약으로 보존하되, 안전재고 위반을 별도로 계측하고 필요 시 $I_{i,u}+\xi_{i,u}\ge L_i$, $\xi_{i,u}\ge0$인 소프트 버전도 비교한다. 실제 물리 재고는 음수 불가. 미충족수요를 별도로 두고 실제 소비량을 조립 시작 변수와 연결한다. 소프트 하한의 벌점과 라인 정지의 실비를 같은 손실로 중복 청구하지 않는다.

Wang & Chen은 시간 인덱스 IP와 열 생성 기반 CGBB를 사용한다: https://doi.org/10.1016/j.cor.2018.09.004 . Archetti, Bertazzi, Laporte & Speranza (2007), Transportation Science 41(3), 382–391은 단일 차량 VMI-IRP의 branch-and-cut 사례다: https://doi.org/10.1287/trsc.1060.0188 . Emde & Gendreau (2017), European Journal of Operational Research 260(1), 255–267은 공장 내 견인열차를 결품 방지 및 공정재고 최소화 관점에서 최적화한 사례다: https://doi.org/10.1016/j.ejor.2016.12.012 .

### 3.4 BOM 완결성: 물리 키팅과 수량 배분을 구별

Ostermeier, Jaehnert & Deuse (2023), Production & Manufacturing Research 11(1), 2200808은 BMW 소속 저자들이 참여한 산업용 소프트웨어 사례에서 주문 의존적 sequencing, kitting, batch supply의 요청 결정·묶음·스케줄·실행을 모델링한다. 일반 품목 단위 공급과 주문 의존 공급의 구별이 중요하다. https://doi.org/10.1080/21693277.2023.2200808

| 방식 | 운영 의미 | 우리 정책과의 관계 |
|---|---|---|
| 라인 재고공급(line stocking) | 품목별 포장 공급, 공용 재고에서 소비 | 기본 TSS와 자연스럽게 결합 |
| JIS/시퀀싱 | 예정된 생산 순서에 맞는 사양 부품을 공급 | BOM 및 소비 시점 정보 활용; 차량별 모든 부품 동승과는 다름 |
| 키팅(kitting) | 특정 생산 주문에 필요한 부품 묶음을 구성해 공급 | 실제 용기·피킹·예약·작지 추적이 필요할 수 있음 |
| 논리 BOM 완결성 우선(본 제안) | 서로 다른 공급편으로 와도 조립 시점에 부품이 함께 사용 가능하도록 배차 | 물리적 키팅 없이 현재 합산 재고로 평가 가능 |
| 운송 합짐(consolidation) | 경로와 공간 조건에 맞춰 여러 품목을 함께 실음 | BOM 동일 여부와 독립적이며 Wang & Chen의 개선축 |

문헌의 분류 근거: https://doi.org/10.1080/21693277.2023.2200808 ; https://doi.org/10.1080/00207543.2011.588625 ; https://doi.org/10.1016/j.cor.2018.09.004 . 마지막 두 열의 정책 연결은 본 보고서의 해석이다.

부품 출고·도착에 차량 식별자가 없는 현 상태에서 동일 차량의 물리적 kit 추적 여부를 성과지표로 쓰면 잘못된 정밀도가 된다. 주문별 가상 수량 배분을 하되, 그것을 실제 예약/로트가 존재한다는 의미로 해석하지 않는다. 별도 차량별 순서/추적이 필요한 사양 부품은 엔진에 실제 제약이 존재할 때만 하드 제약으로 둔다. 프로젝트의 현재 재고 자료구조: 내부 00-PROJECT-BRIEF.md, 공개 URL not found.

### 3.5 완제품 가능량과 주문별 배분

단일 제품의 한 배치에 필요한 부품량을 $a_i>0$, 가용량을 $J_i$라고 하면 동시에 시작 가능한 배치 수의 재고 상한은

$$K(J)=\min_{i:a_i>0}\left\lfloor\frac{J_i}{a_i}\right\rfloor.$$

설비와 수요를 무시한 재고 상한이며 다른 제품과의 공유재고 경쟁은 반영하지 않는다. 공용부품을 사용하는 여러 제품에서 개별 $K$를 단순 합산하면 같은 재고를 중복 배분한다.

여러 배치 $j$의 준비 가능성을 판단하려면, $y_j\in\{0,1\}$ (배치에 전량 배분했는가), $w_j\ge0$ (배치 가치, 동일 비교에서는 고정)를 두고

$$K_w(J)=\max_y\sum_j w_j y_j,\qquad \sum_j a_{ij}y_j\le J_i\quad \forall i.$$

단일 배치가 아니라 작지 전체를 평가할 경우 작지 수량과 실제 공정 배치 크기를 분리하여 $j$를 실제 시작 단위로 전개한다. 동일 차량 사양이 필요하다는 이유로 공용 SKU를 임의로 잠가 두지 않는다. 해당 작업순서가 강제된 라인이면 배치 준비 순서도 제약한다. 예를 들어 동일 라인의 예정 순서에서 $y_{j+1}\le y_j$를 부과한 prefix 모형은 앞 작지를 건너뛰지 못하도록 한다. 동적 순서변경이 합법적인 경우에만 그 제약을 완화한다.

Akçay, Yalçin & Susan H. Xu (2004), “Joint Inventory Replenishment and Component Allocation Optimization in an Assemble-to-Order System”, Management Science 50(1), 99–116은 주문 기반 부품 배분을 다차원 배낭문제로 정식화하고 NP-hard임을 보였다. https://doi.org/10.1287/mnsc.1030.0167 . 위 식은 그 구조의 배치 단위 축약형이며 트럭 운송 스케줄 또는 비용률을 원 논문에서 그대로 가져온 것이 아니다. Atan, Ahmadi, Stegehuis, de Kok & Adan (2017), European Journal of Operational Research 261(3), 866–879의 ATO 리뷰도 보충과 배분을 함께 고려해야 함을 다룬다. https://doi.org/10.1016/j.ejor.2017.02.029

### 3.6 시간과 공용부품을 포함한 BOM 평가

고정된 시간·설비·순서를 따르는 경우, 후보 계획 $P$의 틱 $u$ 직전 재고를 $J_{i,u}^P$라 하고 $y_{j,u}^P=1$이면 배치 $j$를 $u$에 시작한다.

$$\sum_u y_{j,u}^P\le1,\quad y_{j,u}^P=0\ (u<r_j),$$

$$\sum_j a_{ij}y_{j,u}^P\le J_{i,u}^P,$$

$$I_{i,u}^P=J_{i,u}^P-\sum_j a_{ij}y_{j,u}^P\ge0.$$

$J$는 이전 틱 사용 후 실재고와 현재 틱의 사용 가능한 신규 입고를 합산한 값이다. 한 설비에 동시에 점유되는 배치가 하나라는 제약(또는 병렬 처리 수), 실제 공정 소요시간, 작업순서, 이미 승인된 작지, 상류 생산·운송 가능성도 포함해야 한다. 다른 선택으로 생산이 늘어 재고 소모가 늘어나는 효과가 자연스럽게 발생하도록 한다.

현재 후보 없이 실행되는 기본 계획을 $P_0$라 하고 $n_j$를 배치 생산량(완제품 개수)으로 두면

$$B(P)=\sum_{j,u\le t+H} n_j y_{j,u}^P,\quad
\Delta B_r=B(P_0\cup\{r\})-B(P_0).$$

$B$는 기간 안의 시작 가능 완제품 수이지 실제 완료 수가 아니다. 예측이 실제 엔진에서 수행될 경우 시작뿐 아니라 완료 $C_j^P$, 라인 점유, 다운스트림의 효과까지 추적하는 것이 바람직하다. 단순 상류 부품 배송은 하류에 도달할 때만 가치를 가지므로, 상류 공장의 출하 증가를 하류 생산 증가로 곧바로 해석하지 않는다. 유도 근거: https://doi.org/10.1287/mnsc.1030.0167 ; https://doi.org/10.1080/21681015.2019.1695152 . 위 시간 모형은 본 보고서 제안이다.

여러 부품이 동시에 부족한 경우 $\Delta B$가 0인 배송 두 개가 결합하면 양수가 될 수 있다. 따라서 단품 점수만 정렬하는 방법은 완결성의 상호보완성을 놓친다. 동일 작지에 연결된 부족 SKU 집합에 대한 다품목 경로/복수 경로 후보를 생성하고 공동으로 평가한다. 공동 후보가 다른 트럭과 충돌하거나 공급재고를 중복 사용할 수 없도록 한다. 물리적 같은 트럭 여부보다 같은 조립 시점에 가용한 것이 중요하다.

완결을 기다리는 동안의 부족 진행도를 기록할 보조 지표(본 제안):

$$g_j(J)=\sum_{i:a_{ij}>0}\frac{\max(0,a_{ij}-J_i)}{a_{ij}}.$$

$g_j$는 배치 $j$의 필수 SKU별 부족 비율 합, 무차원이다. $g_j=0$이면 그 배치 하나를 전량 배분할 수 있다. 공유재고가 있으면 여러 $g_j$를 독립적으로 합산해 완료량이라고 부르지 않는다. 고정 순서의 가상 할당 후 남은 재고로 각 $g_j$를 계산한다. 완결성 점수가 모두 0일 때 후보 생성의 보조 수단으로만 쓰고 최종 효과를 보장하는 값으로 해석하지 않는다.

### 3.7 안전재고와 BOM이 서로 충돌하는 두 개의 산술 반례

다음은 출판 실적이 아니라 검증용으로 구성한 결정론적 반례다. 한 품목을 한 번 배송할 수 있고 거리·트럭 비용이 같다고 가정한다.

**반례 A: 안전재고 위주 배차가 잘못된 생산 선택을 할 수 있음.**

| 품목 | 현재 재고 | 하한 | 예정 필요 | 배송이 없을 때 하한 도달 |
|---|---:|---:|---|---:|
| A | 2 | 2 | 다른 배치에서 8틱 후 1개 | 0틱 |
| B | 0 | 0 | 현재 대기 중인 배치 J에서 1개 | 0틱 |
| C | 1 | 0 | J에서 1개 | J가 시작할 때 |

J의 BOM은 B=1, C=1이다. 하한 도달시간은 A, B 모두 0이라 단순 TSS는 동률(고정 ID tie-break로 A를 택한다고 설정). A를 보충해도 J는 시작 불가, B를 보충하면 C와 함께 J를 시작할 수 있다. 이 사례는 안전재고 하한 도달과 실제 부족을 구별하거나 BOM을 동률 판정에 쓰면 개선 여지가 있음을 보인다.

엄밀한 순위 역전 예시도 가능하다. A의 하한 도달은 현재 0틱, B는 현재 1개·하한 0개이지만 2틱에 시작할 배치 J는 B 2개와 C 1개를 요구한다. B의 하한 도달 예측은 2틱이고, 한 대가 1틱에 B를 1개 공급하면 J가 시작 가능하다. A의 다음 소비는 8틱 후이고 그 전에 다른 공급편이 있다. TSS는 A, 조립 가능량은 B를 우선한다. A의 하한을 엄격한 하드 제약으로 두고 위반할 상황이면 혼합 정책 역시 A를 보호해야 한다. 반례의 목적은 TSS가 일반적인 총비용 최적점수라는 명제를 부정하는 것이지 안전재고 자체를 없애는 것이 아니다.

**반례 B: BOM 완결성만 높이는 정책도 실패할 수 있음.**

기다리는 J에 B=1,C=1이 필요하며 둘 다 0개다. B 또는 C 하나만 도착하면 $\Delta B=0$, 둘 다 도착하면 $\Delta B=1$이다. 다른 라인에서 품목 A가 1개 남고 다음 2틱에 2개가 요구된다면, A 배송 없이 J의 부품만 묶는 정책은 그 라인을 멈출 수 있다. 공동 후보가 필요하다는 것과 모든 우선순위를 BOM으로 결정해야 한다는 것은 다르다.

두 예시는 수식과 가정에서 직접 도출되며 외부 실험수치가 아니다. 구조적 근거는 재고 제약: https://doi.org/10.1016/j.cor.2018.09.004 ; 배분 상호보완성: https://doi.org/10.1287/mnsc.1030.0167 .

### 3.8 권장 혼합 정책: 하한 위험 보호 + BOM 한계가치 + 전체 장부

1. 하드 제약을 만족하는 후보 경로를 생성한다. 단일·다품목, 필요한 경우 복수 경로의 공동 계획을 포함한다.
2. 안전재고 하한 위반을 방지할 수 있는 경우 기존 하한 보호를 악화시키는 계획을 제거한다. 전체 하한 충족이 불가능하면 위반 정도와 라인 정지 예상량을 별도로 측정하여 구제 계획을 찾는다. 비필수 하한 초과 보호 때문에 더 큰 실제 결품이 발생하는 상황은 별도의 소프트 하한 실험에서 검증한다.
3. 남은 후보의 $\Delta B$ 또는 짧은 예측 실행의 축약 장부 차이를 비교한다.
4. 같은 트럭, 같은 공급재고의 중복 점유를 제거하고, 후보를 선택할 때마다 남은 후보의 한계가치를 다시 계산한다.
5. 재계획에서 실행 중 경로는 확정된 부분을 보존한다. 미실행·수정 가능한 부분만 교체한다.

하한 위반량(품목별 단위 일치가 필요):

$$V_i(P)=\sum_{u=t}^{t+H}[L_i-I_{i,u}^P]_+$$

단위 개·틱, $[x]_+=\max(x,0)$. 품목별 단위가 다른 위험을 합칠 때는 명시적인 단위 변환 또는 $L_i>0$인 경우 $V_i/L_i$로 정규화하고 $L_i=0$은 따로 기록한다. 보조로 하한 위반 품목-틱, 실제 결품 라인-틱, 최대 위반량을 보고한다. 동일 품목-틱 손실과 실제 정지 손실의 중복 비용화는 금지한다.

우리 축약 장부(정지 및 발생주의 지각 비용)를 예측한 값을 $\widehat C_{\rm reduced}$라 하면:

$$\Delta C_r=\widehat C_{\rm reduced}(P_0)-\widehat C_{\rm reduced}(P_0\cup\{r\}).$$

차량 점유시간 $b_r^{\rm truck}>0$으로 나눈 $\Delta C_r/b_r^{\rm truck}$은 제한된 트럭을 할당하기 위한 후보 점수(cost unit/truck-tick)이다. 점수만 탐욕적으로 사용하면 공동 후보의 비가산성 및 트럭별 기회비용을 놓칠 수 있다. 여러 경로가 가능한 소규모 문제에서는 전체 후보 조합의 순이익을 직접 비교한다.

순이익 비교:

$$G_r=\Delta C_r-\left[\widehat C_{\rm transport+holding}(P_0\cup\{r\})-\widehat C_{\rm transport+holding}(P_0)\right].$$

단위는 cost unit이며 트럭 시간 자체의 가치와 이미 원가에 들어간 운송시간을 중복 공제하지 않는다. 순이익은 비교할 계획의 동일 예측창·동일 수요·동일 비용률을 사용해야 한다. 원가에 이미 반영한 도크 대기·임금·감가를 별도 벌점으로 중복 계상하지 않는다.

위는 본 보고서가 제안하는 정책이다. 근거가 되는 계열 연구: Wang & Chen (2019), https://doi.org/10.1016/j.cor.2018.09.004 ; Akçay & Xu (2004), https://doi.org/10.1287/mnsc.1030.0167 ; Baller, Fontaine, Minner & Lai (2022), Transportation Research Part E 163, 102734, https://doi.org/10.1016/j.tre.2022.102734 . 해당 점수의 성능을 이 문헌들이 입증한 것은 아니다.

## 4. (c) 보고된 수치, 적용 범위, 이전 가능성

직접적인 TSS 대 BOM-완결성 배차의 공통 성능 범위를 산출할 수 있는 연구는 not found. 아래 수치는 서로 다른 연구·분모의 값이며 합치거나 평균하거나 우리 엔진의 예상 개선율로 사용하지 않는다.

| 연구 (저자/연도/학술지) | 공개 확인 수치·조건 | 우리 시스템으로의 이전 한계 | 원문 URL |
|---|---|---|---|
| Wang & Chen (2019), Computers & Operations Research 101, 116–129 | 재계획 2시간, 기존 shipment당 단일 품목. CGBB는 다품목·다공급업체 허용. C++/CPLEX 12.5, 3.16 GHz, 4 GB 조건의 무작위 및 중국 제조사 사례. 운송시간 감소율, 최적성 격차의 상세 범위, 정확한 트럭 수·버퍼량: not found | 근접 공급업체 단지, 정해진 순서 및 소비량, 하한 강제 제약. 우리 지역 간 다단계 운송 및 정지·지각 비용에는 그대로 이전 불가 | https://www.sciencedirect.com/science/article/pii/S0305054818302430 ; https://doi.org/10.1016/j.cor.2018.09.004 |
| Roldán, Basagoiti & Coelho (2016), Computers & Operations Research 74, 14–20 | 출판사 초록의 기존 알고리즘 대비 평균 개선 20%. 작업원고에서 최대 200 고객·20 기간; 고정 주문량 실험은 고객 저장능력의 0.1~1.0 배. 특정 발주점 실험에서 0.50S가 비교한 세 선택 정책 모두의 최저 비용 | 단일 공급지·차량, 단일 상품 계열 수요. BOF, LSF, EQD 비교이며 BOM이 없다. 특히 LSF는 작은 저장용량 우선이지 TSS가 아님. 50%를 우리 안전재고 추천값으로 삼지 않음 | https://doi.org/10.1016/j.cor.2016.04.004 ; https://www.cirrelt.ca/documentstravail/cirrelt-2016-20.pdf |
| Akçay & Xu (2004), Management Science 50(1), 99–116 | 주문 기반 배분·재고 보충의 개선 보고; 세부 개선율/계수 범위: not found | ATO, 다품목 확률 수요와 주문 응답기간 보상. 차량 경로·안전재고 위반·라인 정지의 직접 비교가 아님 | https://doi.org/10.1287/mnsc.1030.0167 |
| Limère, Van Landeghem, Goetschalckx, Aghezzaf & McGinnis (2012), International Journal of Production Research 50(15), 4046–4060 | 벨기에 자동차 기업 사례에서 키팅과 라인 재고의 혼합이 두 단일 방식보다 유리한 결과; 정확한 절감 범위: not found | 공급 방식 할당의 비용모형. 2시간 단위 배차 우선순위 또는 작지별 결품비가 아님 | https://doi.org/10.1080/00207543.2011.588625 |
| Thürer, Fernandes & Stevenson (2019), Journal of Industrial and Production Engineering 36(7), 493–501 | 재발주점 2~4개/variant, 발주량 6~12개, 총 재고 파라미터 24개 조건. 48 시나리오, 각 200회, warm-up 3,000 및 관측 10,000 모형 시간 단위 | 2단계 조립 공장 내 시뮬레이션. 물리적 키팅과 라인 공급 비교이며 30초 틱·도로망·동일 8.6일 종료조건이 아님 | https://doi.org/10.1080/21681015.2019.1695152 ; https://eprints.lancs.ac.uk/id/eprint/139031/1/Manuscript.pdf |
| Albrecht (2021), Operations Research Forum 2, article 27 | FRFS(First Ready First Served)에 기대 완제품 백오더 비용 최소화를 적용하여 표준 FCFS 대비 보유+백오더 비용 평균 8.2% 절감; 타이트한 생산능력에서 더 큰 절감 | MTS 부품 배분 비교, 배송·라인 하한·운송비 효과 아님. ATO에서의 우위가 MTS로 자동 이전되지 않는다는 논문 결과도 중요 | https://doi.org/10.1007/s43069-021-00067-y ; https://link.springer.com/article/10.1007/s43069-021-00067-y |
| Müllerklein, Fontaine & Ostermeier (2022), Computers & Industrial Engineering 170, 108288 | 자동차 1차 공급업체 엔진 혼류 조립 사례, 제품 믹스에 따라 평준화 순서와 동일 작업 그룹화의 line-feeding 비용 차이가 최대 18%라고 보고 | 순서·공급모드 공동 결정의 비용 결과. 차량 BOM 부품 합짐의 효과가 아님. 분모가 우리 총비용이 아니므로 18% 개선 목표로 사용 금지 | https://doi.org/10.1016/j.cie.2022.108288 ; https://edoc.ku.de/id/eprint/31599/ |
| Baller, Fontaine, Minner & Lai (2022), Transportation Research Part E 163, 102734 | 독일 자동차 공장 570 공급업체, 3,927 SKU. 현행 대비 총 대상 물류비 33.86% 및 CO2 74.66% 감소 보고. 계획기간 10 근무일 | 운송수단·합짐·물량·주기재고를 함께 최적화한 공장 입고 계획. 라인 내부·공급사 내부 공정은 범위 밖. 비용 절감을 우리 배차 점수 효과로 해석 불가 | https://doi.org/10.1016/j.tre.2022.102734 ; https://www.sciencedirect.com/science/article/pii/S1366554522001259 |

### 4.1 비교 가능한 근접 증거: Thürer et al. (2019)의 표별 지각 비율

공개 저자 원고 Table 1(일정 공정시간), Table 2(확률 공정시간)의 평균 지각 작지 비율(%tardy) 열에서, 각 정책의 실험 조건들에 걸친 최솟값~최댓값을 읽어 정리했다. 이는 각 정책의 여러 설정을 합친 범위이며 신뢰구간이나 동일 설정의 효과 차이가 아니다.

| 정책 | 일정 공정시간, 지각 작지 % | 확률 공정시간, 지각 작지 % |
|---|---:|---:|
| Line stocking (to-stock) | 2.53–3.78 | 16.40–24.63 |
| Classical kitting (to-stock) | 2.32–4.08 | 16.62–29.11 |
| Line feeding to-order | 4.04–4.23 | 30.00–30.81 |
| Kitting to-order | 6.88–7.67 | 40.00–40.68 |

출처: Matthias Thürer, Nuno O. Fernandes, Mark Stevenson (2019), Journal of Industrial and Production Engineering 36(7), 493–501, 저자 원고 Tables 1–2 및 §§3–4. https://eprints.lancs.ac.uk/id/eprint/139031/1/Manuscript.pdf ; https://doi.org/10.1080/21681015.2019.1695152

저자 해석은 to-stock 정책의 차이가 제한적이고 to-order에서는 line feeding이 kitting보다 낫다는 것이다. 재고 위치 및 조립 시작 전 기다리는 시간의 처리도 서로 다르다. 위 지각 비율은 완료된 조립 주문 중 납기를 넘긴 비율에 근거하므로 우리 종료시점까지 미완료된 주문까지 포함하는 OTIF의 보수와 직접 일치하지 않는다. 원고 표의 수치는 해당 모형의 관측 조건에 한하며 우리 공급망에서 예상되는 절감 범위가 아니다.

### 4.2 언제 이전될 가능성이 있고 언제 실패할 것인가

| 조건(우리 가설) | TSS 우선에 유리한 상황 | BOM 완결성에 유리한 상황 |
|---|---|---|
| 부품 소비와 순서 | 일정/예측 가능, 넉넉한 공용재고, 각 품목의 위험이 서로 유사 | 차종별 이질적인 BOM, 배치 단위의 급격한 소비, 한 가지 부족분으로 작지가 정지 |
| 운송 | 짧고 안정적인 리드타임, 단일 SKU 보충으로 충분 | 서로 다른 공급지/리드타임, 여러 부족 SKU의 공동 계획이 필요 |
| 재고 | 하한으로 충분히 완충되고 상한 여유가 있음 | 한 부품의 과잉 공급이 다른 부품 부족을 해결하지 못하거나 공간을 잠금 |
| 공급 능력 | 모든 후보가 사실상 확보 가능 | 상류 생산·도크·트럭이 병목이라 조립 완결성의 기회비용이 큼 |
| 실패 가능성 | 미래 소비 예측 오류, ETA 누락, 하한과 실제 결품의 혼동 | 공용재고 중복 배분, 모든 BOM의 강제 키팅, 미래 작지 누설, 현재 다른 라인의 긴급 결품 무시 |

표는 문헌에서 보고한 조건과 우리 시스템 구조를 바탕으로 설정한 검증 가설이다. 문헌 근거: https://doi.org/10.1016/j.cor.2018.09.004 ; https://doi.org/10.1080/21681015.2019.1695152 ; https://doi.org/10.1287/mnsc.1030.0167 ; https://doi.org/10.1016/j.tre.2022.102734 . 각 조건의 경계값, 최적 안전재고 시간, 운송 지연 허용 범위, 최적 BOM 가중치: **not found**. 대상 판에서 직접 측정해야 한다.

## 5. (d) 공개 데이터, 벤치마크, 오픈소스

| 자료 | 내용과 사용 목적 | 접근 및 사용 조건 | 원 URL |
|---|---|---|---|
| Wang & Chen 원 논문 사례 및 난수 사례 | 질문과 가장 직접적인 연구 | 공개 초록·발췌 확인; 전문 직접 열기 403. 원시 인스턴스, 생성기, CGBB 소스 공개 다운로드 및 라이선스: not found | https://www.sciencedirect.com/science/article/abs/pii/S0305054818302430 |
| Archetti et al. (2007, 2012) IRP instances | 연구자 페이지에 단일 차량·단일 상품 데이터 및 해가 있고 다차량 변형 해도 제공. 재고수지/배송 제약/경로 선택 단위 테스트 | 다운로드 링크 확인; 재배포 라이선스 명시 not found. 원본과 이용 조건을 추가 확인하기 전 공개 레포에 재배포하지 않음 | https://www.leandro-coelho.com/instances/inventory-routing/ |
| Skålnes, Ben Ahmed, Hvattum & Stålhane (2024), EJOR 313(3), 992–1014 | 270 현실 유사 인스턴스, 10~200 고객, 최대 12 기간, 비정상 수요·다양한 차량·지리. 논문은 상·하한 해값을 보고. BOM 자료는 아님 | 논문 및 Coelho의 온라인 IRP 결과 페이지 확인. 원 데이터 파일 및 명시적 이용 라이선스 직접 확인: not found | https://doi.org/10.1016/j.ejor.2023.08.010 ; https://www.leandro-coelho.com/online-irp-algorithms/ |
| Adenipekun, Limère & Schmid (2026), “Jointly optimizing assembly line feeding and supermarket layouts”, Mendeley Data V1 | 문헌 기반 합성 36개 사례, 7 stations, 49~74 parts, 19~35 families; 공급모드·거리·처리 및 비용 입력, 모형 출력 포함. 품목/공급방식 계층의 테스트 | CC BY 4.0 명시. 데이터 소개 및 NLM 카탈로그에서 확인했으며 ZIP 내부 스키마·파일 실사용은 미검증. 차량별 시계열 BOM/도로 배차 실측 자료라고 간주 금지 | https://data.mendeley.com/datasets/tjfdttxvd5/1 ; https://doi.org/10.17632/tjfdttxvd5.1 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0000142195 |
| Celik, Archetti & Sural (2021), University of Bath Research Data Archive, SRRP instances | 창고 보충 경로용 620 합성 인스턴스, 재고 상한·초기재고·수요 데이터. 단품 재고 보충 검증의 보조 자료 | CC BY 4.0, ZIP/.dat/.txt 공개. 조립 BOM 검증용은 아님 | https://researchdata.bath.ac.uk/976/ ; https://doi.org/10.15125/BATH-00976 |
| Thürer et al. (2019) 저자 원고 | 재발주점, 실험 구조 및 결과표. 단순 2단계 조립 모델의 재현 설계 참고 | CC BY-NC 4.0 accepted manuscript; 실험 소스·raw traces 공개: not found. 원고 공개와 코드 공개는 다른 문제 | https://research.lancaster-university.uk/en/publications/parts-feeding-in-two-stage-assembly-system-an-assessment-by-simul/ ; https://eprints.lancs.ac.uk/id/eprint/139031/ |
| Albrecht (2021) | 구성부품 배분 비교 사례 | 출판사 Data Availability: 합리적인 요청에 따라 저자에게 데이터 제공 요청 가능. 무조건 공개 다운로드 및 이용 라이선스: not found | https://link.springer.com/article/10.1007/s43069-021-00067-y |
| Google OR-Tools CP-SAT | 소규모 정수계획의 비교 오라클. 경로 후보 선택, 재고 제약, 조립 시작 정수변수 구현 가능 | Apache-2.0 코드; CP-SAT은 정수 모델 필요. FEASIBLE과 OPTIMAL은 구별. Wang & Chen의 구현이 아님 | https://github.com/google/or-tools ; https://developers.google.com/optimization/cp/cp_solver/ |

### 5.1 데이터의 결손과 구축 권고

BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 차량별 BOM, 공개 시각이 포함된 생산순서, 품목별 안전재고·상한·포장 수, 트럭·도크 시계열 및 동일 기간 라인정지 사건을 함께 제공하는 공개 데이터셋: **not found**. 판이 해당 실제 지역을 모델링한다는 사실과 공장 내부 물류 파라미터가 공개 검증되었다는 사실은 구별해야 한다.

공개 벤치마크에서 공통 재고·차량 제약을 테스트한 뒤, BOM 및 작업시간을 명시적으로 합성한 내부 소형 테스트를 만든다. 생성된 데이터에는 seed, 생성 규칙 버전, 출처 및 라이선스, 실측 여부, 전환한 시간/부피 단위, 원자료 해시를 붙인다. 현실의 자동차 BOM인 것처럼 부르지 않는다. 적절한 공개 데이터가 없는 부분을 합성하는 것은 실험 방법이지 문헌 근거를 창작하는 것이 아니다.

권장 최소 테이블(프로젝트 제안):

| 테이블 | 최소 필드 |
|---|---|
| orders/batches | order_id, batch_id, plant_id, model/config, release_tick, due_tick, planned_sequence, batch_qty, process_ticks, revealed_at |
| bom | batch_type, plant_id, item_id, units_per_batch, station_offset_ticks |
| inventory | plant_id, item_id, usable_on_hand, lower, upper, pack_qty, pack_volume, unit_mass |
| confirmed_arrivals | trip_id, destination, item_id, quantity, committed_at, predicted_usable_tick, actual_usable_tick(정책에는 미래값 숨김) |
| candidates | plan_id, trip_ids, departure_tick, vehicle_id, visits, load/unload, ETA, legal_feasible, capacity_feasible |
| outcomes | seed, board, arm, decision_tick, candidate_id, TSS, slack, predicted_start_gain, predicted_cost_gain, selected, actual start/close events, ledger_delta |

## 6. (e) 우리 이산사건 엔진의 재현 가능한 검증

### 6.1 실험 질문과 분리된 비교 팔

**검증 질문:** 동일한 후보군과 정보 및 자원 제약에서 BOM 완결성의 한계가치를 우선순위에 추가하면, TSS 우선에 비해 종료비용 누락을 보정한 전체 장부 및 정시율이 개선되고 새로운 제약 위반이나 막힌 작지가 발생하지 않는가?

| 팔 | 배차 우선순위 | 고정해야 할 항목 |
|---|---|---|
| P0 현행 기준판 | 현재 켜져 있는 실제 tour bundle + replenishment rule | 기존 커밋/설정/시드·장부 동결. 재계획 주기 역시 원래 상태로 기록 |
| P1 TSS | 가장 빠른 $\tau_i^S$ 우선, 하한·상한·트럭·운행·공급 제약 적용 | P2/P3와 동일한 240틱 재계획·동일 후보 생성기·보충량 규칙 |
| P2 BOM | 동일 후보에서 $\Delta B$ 우선, 동률이면 부족 진행도 및 TSS; 가상 재고 배분/작업순서 적용 | P1/P3와 같은 하드 제약 및 후보군. 안전재고는 계측하되 위험 우선순위만 제거 |
| P3 혼합 | 하한/실제 결품 위험 보호 → BOM 한계가치 → 축약/전체 장부 차이 및 운송 가능성 | P1/P2와 동일 후보군; 보호조건과 동률 규칙을 사전에 동결 |
| P4 선택적 오라클 | 소형 사례에서 동일 정보로 가능한 경로 조합을 열거하거나 CP-SAT | 오프라인 미래 실현치를 이용한 오라클은 별도 진단용으로만 보고, 정책과 직접 비교 금지 |

P1~P3의 재계획 주기와 후보군을 동일하게 만들어야 우선순위 변경 효과를 분리할 수 있다. P0가 다른 재계획 주기를 쓰면 P0와의 비교는 전체 정책 변경 효과로 따로 표시한다. 추가적인 절제 실험은 P1/P3의 단일품목만 허용 vs 모두 동일하게 다품목 허용, BOM 공동 후보 생성 끔/켬, ETA 반영 끔/켬이다. 혼합이 더 많은 계산을 쓰는 경우 실제 배차 제한시간을 동일하게 부여하고 사용한 후보 수·실행시간·타임아웃률을 기록한다.

이 계획은 기존 연구의 정량 성과가 아니라 신규 제안이다. 비교의 연구 배경: https://doi.org/10.1016/j.cor.2018.09.004 ; https://doi.org/10.1287/mnsc.1030.0167 ; https://developers.google.com/optimization/cp/cp_solver/

### 6.2 기준판과 홀드아웃, 난수

사전등록 예시(내가 정한 설계 선택이며 프로젝트 오너 확정값은 아님):

- 개발/검증판: EU-LEIPZIG, 개발 시드 1001–1015.
- 독립 시드 검정판: EU-LEIPZIG, 평가 시드 2001–2030.
- 지리·구조 홀드아웃: Toyota-area Mikawa와 BMW Spartanburg, 평가 시드 3001–3030을 각 판에 동일하게 사용하되 판별로 분석한다. Škoda 및 Hyundai Asan을 추가 독립 검정판으로 남길 수 있다.
- 판별 차량·초기재고·작지·수요·운행 제약은 각 판의 동결 설정을 사용한다. 홀드아웃 결과를 본 뒤 가중치·하한 처리·후보 생성기를 재튜닝하지 않는다.
- 15/30 시드는 제안된 초기 설계 수이지 통계적 검정력을 보장하는 문헌값이 아니다. 개발 시드에서 짝차이 분산으로 필요한 평가 시드 수를 사전 산정한다. 비용 최소 검출효과·정시율 비열등 허용폭은 현행 판정 계약에서 읽고, 계약이 없으면 사전 합의 전까지 확정 도입 판정은 하지 않는다.
- 모든 팔에 공통 난수(CRN)를 사용한다. 단순 PRNG seed만 동일하게 두는 것이 아니라 수요/공정/교통 등 외생 난수를 엔터티·이벤트 종류·발생 순번으로 키잉하거나 외생 시나리오를 고정한다. 정책 변화가 난수 호출 순서를 바꿔 무관한 외생 사건을 뒤바꾸지 않게 한다. 동일 seed와 board의 초기 상태 해시·외생 입력 해시를 보존한다.

Glasserman & Yao (1992), Management Science 38(6), 884–908은 CRN이 비교차이 분산을 줄일 수 있는 조건을 분석했다. 양의 공분산이 핵심이다.

$$\operatorname{Var}(X-Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)-2\operatorname{Cov}(X,Y).$$

출처: https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf . Thürer et al.도 CRN 및 paired t-test를 사용했다: https://eprints.lancs.ac.uk/id/eprint/139031/1/Manuscript.pdf . 위 시드 목록·홀드아웃은 본 보고서의 사전등록 예시다.

### 6.3 결정론적 단위 테스트와 계측

| ID | 구성 | 반드시 확인할 결과 |
|---|---|---|
| U01 | 일정 소비, 미래 입고 없음 | TSS가 단순 계산과 동일; 하한 도달과 실제 결품 구분 |
| U02 | 중간 입고, 동일 틱 입고·소비 | ETA에 하역 완료 반영, 실제 이벤트 순서와 일치, 입고 중복 없음 |
| U03 | 소비 0, 이미 하한 도달/초과 | 각각 0 또는 범위 내 $\infty$ 처리, NaN 없음 |
| U04 | 두 작지가 공용 SKU 1개 경쟁 | 완결 배치 1개 이하; 중복 할당 없음 |
| U05 | 한 작지의 두 필수 SKU가 모두 0 | 단품 시작 증가 0, 공동 공급 증가 1 |
| U06 | 위 반례 A/B | TSS와 BOM 순위 역전 재현, 혼합이 다른 라인의 급박한 결품 위험도 고려 |
| U07 | 포장 단위가 상한과 충돌 | 상한 초과 후보 금지. 불가능이면 명시적 infeasible |
| U08 | 동일 트럭에 두 경로, 도크 경쟁, 공급량 부족 | 중복 점유·중복 적재 없음, 합법성 유지 |
| U09 | 끝나기 전 도착할 수 없는 운송 | 미리 가용 재고로 인정하지 않음 |
| U10 | 동일 seed·동일 초기상태 재실행 | 외생 입력/동일 정책 결정·장부 재현; 난수 스트림 교란 탐지 |
| U11 | 상류 배송만 늘고 조립에 공급 없음 | 상류 출하를 최종 배치 시작 이익으로 오계상하지 않음 |
| U12 | 종료 전 이미 늦은 열린 작지 | 지각 발생분은 보정 장부에 포함; OTIF 분모에 유지 |
| U13 | 작은 순서 고정 문제 | 완결 배분이 선행 작지를 건너뛰지 않음; 순서변경 허용 판은 별도 |
| U14 | 안전재고 하한 충족 자체가 불가능 | 하드 용량·안전 제약은 유지, 불가피한 하한 위반과 실제 정지를 별도 로그 |
| U15 | 미래 입력만 바꾸되 결정 시점까지 입력 동일 | 해당 시점 정책 선택 동일(미래 정보 누설 검사) |

이는 재현 가능한 합성 테스트 사양이며 실행 결과는 not found(미실행). 계산·제약 근거: https://doi.org/10.1016/j.cor.2018.09.004 ; https://doi.org/10.1287/mnsc.1030.0167 ; https://developers.google.com/optimization/cp/cp_solver/

### 6.4 평가 장부를 수정하지 않고 정책 효과를 먼저 검증할 수 있는가?

현재 실제 장부를 보존해 레거시 지표를 출력하되, 평가용 보정 장부를 같은 사건 로그에서 병행 산출한다. 정책마다 지각 비용을 다르게 처리하면 비교를 오염시킨다.

현재 정지비:

$$C_{\rm stop}=\sum_{p,u<T} \gamma_p\,\mathbf1\{\text{수요 존재, 라인 시작 가능 상태, 부품 부족으로 시작 불가}\},$$

$\gamma_p$: 공장 $p$의 정지 cost unit/tick. 실제 엔진의 정지비 계측 정의를 동결하고 설비 자체가 고장난 상태와 물류결품을 중복 세지 않는지 확인한다.

현재 지각비:

$$C_{\rm late,close}(T)=\sum_{j:C_j\le T} \lambda_j Q_j[C_j-d_j]_+.$$

$\lambda_j$: cost unit/(quantity·tick), $Q_j$: 장부에 적용하는 작지 수량, $d_j$: 납기 틱, $C_j$: 완료 틱. 열린 작지는 합계에서 제외된다. 예를 들어 납기 10틱, 종료 20틱, $Q=10,\lambda=1$인 동일 작지에서 종료 19틱에 닫으면 90, 종료까지 열어 두면 0이다. 이는 내부 비용식에서 직접 발생하는 반례다.

발생주의 보정 장부:

$$C_{\rm late,accrued}(T)=C_{\rm late,close}(T)+\sum_{j:\,r_j\le T,\;C_j>T\ \mathrm{or}\ C_j=\infty}\lambda_j Q_j[T-d_j]_+.$$

실행 시작 이후 발행되고 시작 이전에 이미 지각비가 발생하지 않은 작지를 가정했다. 실행 시작 $t_0$에 이미 지각된 작지가 있으면 $[\min(C_j,T)-d_j]_+-[t_0-d_j]_+$로 시작 이전의 누적분을 제거하는 등 초기비용 회계 규칙을 통일한다. 위 보정값은 종료까지 발생한 지각비만 센다. 종료 뒤의 잔여 생산비·잔여 지각을 평가하는 경우 별도의 terminal value 또는 동일 종료조건의 drain-run 민감도 검증이 필요하다. 잔여비 추정치를 실측 비용으로 부르지 않는다.

틱 인덱스와 이벤트 경계에서 일관된 종료 조건을 정의하고, 종료 틱에 완료된 작지를 닫힌 집합과 열린 집합에 동시에 포함하지 않는다. 부분 완료에 대한 별도 가중치가 현행 장부에 있으면 그 가중치를 모든 팔에 동일 적용한다. 현행 식의 작지 전체 수량 $Q_j$를 보정 시에도 사용하며 임의로 잔량에 바꾸지 않는다.

수정 전/후 전체비:

$$C_{\rm old}=C_{\rm stop}+C_{\rm late,close}+C_{\rm truck}+C_{\rm holding}+C_{\rm other},$$

$$C_{\rm adj}=C_{\rm stop}+C_{\rm late,accrued}+C_{\rm truck}+C_{\rm holding}+C_{\rm other}.$$

보정에 별도 물리적 정지 벌점을 추가하지 않는다. 정지비와 지각비가 실제로 별개의 비용인지 회계 해석은 별도 검증 대상이다.

위 수식은 사용자 제공 비용 정의와 내부 프로젝트 장부에서 유도한 항등식이며 외부 공개 실측 근거 URL은 not found. 일반 지각시간의 정의를 쓰는 인접 문헌: Thürer et al. (2019), https://eprints.lancs.ac.uk/id/eprint/139031/1/Manuscript.pdf (완료 시점과 납기의 차이의 양의 부분). 이 논문이 우리 terminal correction을 제안했다고 주장하지 않는다.

### 6.5 정시율 및 보조 지표

프로젝트 정시율(사용자 정의 OTIF)은 운송업계 일반 지표와 혼동하지 않도록 아래 정의를 그대로 사용한다.

$$D_T=\{j:t_0\le d_j\le T,\ j\text{가 평가대상 작지}\},$$

$$\operatorname{OTIF}(T)=\frac{\sum_{j\in D_T}\mathbf1\{C_j\le d_j,\ C_j\le T\}}{|D_T|}.$$

분모는 해당 실행 기간에 납기가 있는 작지 수이며 기간 내 닫히지 않은 작지는 분자 0이다. 제품 수량 가중 지표는 별개로 표시한다. 분모가 0이면 NA이며 0 또는 100%로 대체하지 않는다. 모든 팔에서 $D_T$의 작지 ID 및 납기·수량이 동일한지 확인한다. 작지가 정책의 결과로 생성되는 구조라면 공통 외생 수요 집합의 평가 분모를 별도로 정의하여 분모 변경을 통한 개선 착시를 막는다.

| 지표 | 분모/단위 | 목적 |
|---|---|---|
| 보정 총비용 $C_{\rm adj}$ 및 레거시 총비용 $C_{\rm old}$ | cost unit/run | 주 경제지표 및 종료편향 확인 |
| 정지 | 라인-틱, cost unit/run | 실제 결품의 영향 |
| 지각비 발생분/종료 미완료 지각분 | cost unit/run | 완료 정책에 대한 종료 경계 영향 |
| OTIF, 미완료 납기 작지 | 전체 기간 납기 작지 / 개수 | 서비스 수준, 종료 누락 탐지 |
| 하한 위반 | 품목별 개·틱, SKU-틱 | TSS 보호 성과 |
| 상한·운행/휴식 위반 | 사건 건수 및 위반 지속시간 | 하드 제약 |
| 조립 시작 가능/실제 시작/완료 | 배치 또는 개수, 각각 구별 | BOM 가설의 연결고리 |
| 한 부품만 부족한 대기, 여러 부품 부족 대기 | 라인-틱 또는 배치-틱, 정의 분리 | 보완성의 영향 |
| 도크 대기, 적재율, 빈 운행, 트럭 점유 | truck-tick, 적재부피/허용부피, 비율 | 교통·병목으로 전이되는 손실 |
| 후보 수·실행시간·fallback/timeout | count/decision, ms/decision, 비율 | 실제 정책 실행 가능성 |

모든 지표의 계측 대상과 단위는 우리 실험 정의다. 동적 IRP에서 재고·운송·결품비를 따로 보는 근거: https://doi.org/10.1016/j.cor.2016.04.004 ; 실제 자동차 입고의 도크·저장·운송 제약 근거: https://doi.org/10.1016/j.tre.2022.102734 .

### 6.6 짝 비교 통계 및 사전 판정 계약

비용이 양수인 기준팔과 후보팔의 동일 판·동일 시드 $s$의 상대비용차와 정시율 차를 다음처럼 정의한다.

$$D_s^{C}=100\frac{C_{{\rm adj},P,s}-C_{{\rm adj},B,s}}{C_{{\rm adj},B,s}},$$

$$D_s^{O}=100(\operatorname{OTIF}_{P,s}-\operatorname{OTIF}_{B,s}).$$

$D^C$ 단위 %, 음수가 유리. $D^O$ 단위 percentage points, 양수가 유리. 기준비용 0인 경우 상대차는 NA이고 절대차를 사용한다. 시드별 상대차의 평균은 비용 합계 비율과 다를 수 있으므로 둘을 혼용하지 않는다.

짝차이 $D_s$의 표본 평균과 표준편차 및 통상적인 양측 95% t 구간:

$$\overline D=n^{-1}\sum_{s=1}^nD_s,\quad s_D^2=(n-1)^{-1}\sum_{s=1}^n(D_s-\overline D)^2,$$

$$\overline D\pm t_{0.975,n-1}\frac{s_D}{\sqrt n}.$$

독립적인 시드 짝, 극단적 왜도·이상치가 없는 짝차이의 근사 등 구간 사용 조건을 확인한다. 필요하면 seed pair 단위 bootstrap을 감도 분석으로 추가한다. 틱을 독립 표본처럼 사용하는 것은 금지한다. 비용/OTIF 공분산과 짝차이 분산도 기록한다. 근거: Glasserman & Yao (1992), https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; Thürer et al. (2019), https://eprints.lancs.ac.uk/id/eprint/139031/1/Manuscript.pdf (짝 t-test 사용). 여러 후보를 비교할 때 동시구간/다중비교의 근거: Yang & Nelson (1991), Operations Research 39(4), 583–591, https://doi.org/10.1287/opre.39.4.583 .

주 비교는 P3 대 P1로 사전 고정한다. P3 대 P0는 도입 검정, P2 대 P1은 메커니즘 검정이다. 여러 판·팔을 반복 탐색한다면 검정군을 사전에 정하고 Holm 등 조정 절차를 택하거나 주 비교 이외는 탐색적이라고 명시한다. 홀드아웃에서는 동일 방법을 다시 적용한다.

사전등록할 판정 기호:

- $\delta_C\ge0$: 허용 상대비용 증가 한도(%).
- $\delta_O\ge0$: 허용 정시율 감소 한도(pp).
- $m_C>0$: 경제적으로 의미 있는 최소 비용 감소폭(%), 개선 주장용.
- $U_C,L_C$: 비용차 구간 상·하한; $U_O,L_O$: 정시율 차 구간 상·하한.

비열등 도입 후보: $U_C\le\delta_C$, $L_O\ge-\delta_O$, 법규·물리 상한 신규 위반 0, 판정 계약에 정의된 신규 blocked work orders 없음. 비용 우위 주장은 더 엄격하게 $U_C<-m_C$를 적용한다. 정시율 우위 주장은 $L_O>0$ 또는 사전등록된 최소 개선폭을 사용한다. 내부 판정 계약이 더 엄격하면 그 계약이 우선한다. 허용폭 실제 값 및 기존 판정 계약 전문: not found. 숫자를 임의의 합격선으로 정하지 않았다.

### 6.7 무효화(반증)와 불확정의 구별

| 결과 | 판정 |
|---|---|
| 홀드아웃에서 $L_C>\delta_C$ 또는 $U_O<-\delta_O$ | 해당 도입 가설 반증. 보정 비용 악화 또는 서비스 저하가 허용폭을 넘는다는 증거 |
| 비용 우위 주장의 경우 $L_C\ge -m_C$ | 미리 정한 최소 경제 개선폭 달성 주장을 지지하지 않으며, 구간이 경계 위면 반증 |
| 동일 외생 입력에서 추가 법규·상한 위반 또는 금지된 blocked order | 안전/판정 계약 위반이므로 즉시 탈락(평균 이익으로 상쇄 금지) |
| 소형 U04/U05/U13/U15 실패 | BOM 구현 또는 정보 계약이 무효. 큰 실험 성능을 신뢰할 수 없음 |
| 예측한 BOM 완결성 향상과 실제 시작량/정지비 개선이 연결되지 않음 | 메커니즘 가설의 증거 부족. 조립순서, ETA, 상류 인과 경로를 재검토 |
| P2 또는 P3가 하한 위반을 줄여도 보정 비용과 OTIF가 악화 | 하한/완결성 보조 지표만으로 우위 주장 불가 |
| 레거시 장부에서만 개선되고 보정 장부에서 역전 | 종료편향의 가능성. 레거시 결과만으로 채택 금지 |
| 구간이 허용폭 양쪽에 걸치고 제약은 통과 | 불확정. 열등 또는 우위 확정이 아님. 사전 규칙에 따라 추가 독립 시드를 평가 |

P3가 실패했다고 모든 BOM 기반 방법이 틀렸다고 일반화하지 않는다. 현재 고정한 후보 생성기·정보창·보호조건·배분모형이 해당 조건에서 도입에 부적합하다는 판정이다.

### 6.8 구현 의사코드(프로젝트 제안)

    for each board, seed, arm:
        load sealed initial snapshot and exogenous scenario
        for tick in range(T):
            apply events using engine event order
            if tick % 240 == 0:
                state = observable_snapshot(tick)
                demand = forecast_released_orders(state, H)
                arrivals = committed_usable_arrival_forecast(state, H)
                candidates = common_feasible_generator(state, demand, arrivals)
                plan = committed_plan(state)
                while feasible_dispatch_slots_remain:
                    evaluate each candidate or compatible bundle:
                        ETA and TSS/slack from shared forecast
                        simulate fixed order allocation without double use
                        compute start_gain and/or stop+accrued_late difference
                        check physical, capacity, legal and supply constraints
                    select under frozen arm rule and deterministic tie-break
                    reserve only actual dispatch resources, not hypothetical BOM lots
                    refresh candidate marginal values after selection
                commit executable first portion of plan
            log order starts/closes, material events, ledger and violations
        calculate C_old, C_adj and fixed-cohort OTIF from same log

동률 규칙 예시: 주 점수, 실제 결품 위험, 경로 추가비용, 고정 후보 ID 순으로 결정. P0는 현행 규칙 그대로다. 예측에서만 사용하는 BOM 가상배분과 실제 dispatch 예약을 분리하고, 현재 엔진의 재고 행동을 변경하지 않는 계측 모드를 먼저 실행한다. 후보 및 계획의 수량·경로를 기록해 동일 관측 상태에서 오라클과 대조한다.

근거가 되는 방법 계열: https://doi.org/10.1016/j.cor.2018.09.004 ; https://doi.org/10.1287/mnsc.1030.0167 ; https://doi.org/10.1016/j.cor.2016.04.004 . 의사코드는 신규 제안이며 실제 저장소 함수나 기존 구현에 대한 확인 결과가 아니다.

## 7. 최종 권고 및 미발견 항목

현 단계의 가장 합리적인 개발 순서는 (1) 현행 기준판 동결 및 종료지각 보정 계측, (2) 동일 입력을 받는 TSS 기준팔, (3) 합산재고를 사용한 논리 BOM 배분 및 공동 후보 평가, (4) 안전재고 보호를 포함한 혼합 정책, (5) 홀드아웃 짝 비교다. 기존 저장 구조를 곧바로 차량별 물리적 키팅으로 바꾸는 것은 권고하지 않는다. 물리 키팅과 운송 합짐은 독립적인 실험이다. 소규모 정수계획 오라클은 정책 순위 오류의 반례를 찾는 용도로 먼저 적용할 가치가 있다.

확인하지 못한 사항: 직접 head-to-head 효과 수치, Wang & Chen §3.2 정확한 GM 알고리즘 및 표별 원수치, 원 연구 인스턴스 및 코드 공개 라이선스, 대상 OEM들의 원시 차량별 BOM·실제 배차·결품 동시 데이터, 최적 하한·BOM 가중치·재계획 길이, 우리 엔진의 실제 성능 개선율 및 확정 판정 계약 값은 모두 **not found**. 본 보고서에서 240틱 재계획 비교, 시드 범위, 홀드아웃 판, 혼합 점수, 단위 테스트 구성은 명시적으로 정한 설계 선택이며 사용자나 문헌에서 확정한 성능 결과가 아니다.

### 권고 → 근거 요약표

| 우리 시스템 권고 | 지지하는 원문/공식 출처(URL) |
|---|---|
| 품목별 안전재고·상한과 예정 소비를 사용하고 ETA까지 고려한 TSS 기준팔 구성 | Wang & Chen (2019), https://doi.org/10.1016/j.cor.2018.09.004 ; Bertazzi et al. (2002), https://doi.org/10.1287/trsc.36.1.119.573 |
| 품목별 우선순위와 다품목 경로 허용 효과를 절제 실험으로 분리 | Wang & Chen (2019), https://www.sciencedirect.com/science/article/abs/pii/S0305054818302430 ; Roldán et al. (2016), https://doi.org/10.1016/j.cor.2016.04.004 |
| 공용재고를 중복하지 않는 주문·배치 BOM 가상 할당, 공동 후보 평가 | Akçay & Xu (2004), https://doi.org/10.1287/mnsc.1030.0167 ; Atan et al. (2017), https://doi.org/10.1016/j.ejor.2017.02.029 |
| 물리적 키팅 강제 대신 혼합 전략을 조건별 검증 | Limère et al. (2012), https://doi.org/10.1080/00207543.2011.588625 ; Ostermeier et al. (2023), https://doi.org/10.1080/21693277.2023.2200808 ; Thürer et al. (2019), https://doi.org/10.1080/21681015.2019.1695152 |
| 도크·상류 재고·운송 제약과 비용까지 평가 | Baller et al. (2022), https://doi.org/10.1016/j.tre.2022.102734 |
| 동일 난수, 시드 짝차이, 홀드아웃 및 고정 판정 계약 | Glasserman & Yao (1992), https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; Thürer et al. (2019), https://eprints.lancs.ac.uk/id/eprint/139031/1/Manuscript.pdf ; Yang & Nelson (1991), https://doi.org/10.1287/opre.39.4.583 |
| 종료 미완료 작지의 발생 지각비를 병행 산출 | 우리 장부 정의에서 직접 유도(공개 URL: not found); 일반 지각시간 정의는 https://eprints.lancs.ac.uk/id/eprint/139031/1/Manuscript.pdf |
| 공개 재고경로 벤치마크와 정수계획 오라클로 검증 | https://www.leandro-coelho.com/instances/inventory-routing/ ; https://data.mendeley.com/datasets/tjfdttxvd5/1 ; https://developers.google.com/optimization/cp/cp_solver/ ; https://github.com/google/or-tools |

