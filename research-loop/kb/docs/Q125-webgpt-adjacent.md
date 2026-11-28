---
id: Q125-webgpt-adjacent
question_id: Q125
domain: logistics
source: webgpt-adjacent
title: 순서 납입(JIS) 호출에서 세트 중 한 부품이 늦을 때 — 통째로 잠그나 쪼개나
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q125 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q125. 결품 차량의 JIS 순서 단절을 다른 산업은 어떻게 푸는가 — 동기화·자원 배분·재배치·온라인 제어·예측 불확실성

조사일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이터. 관점: 이웃 분야 및 2021–2026년 동향. Deep Research 미사용.

## 0. 결론: 잠금은 공급망 전체에 전파하는 속성이 아니라 제약의 범위다

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q125/webgpt.md 를 GitHub 플러그인으로 읽었다(읽은 blob SHA f8a3ab813d1c591becabe54972b5a6d0f2125d1d). 기존 보고서의 VDA 세그먼트, OEM별 사례, 자동차 재순서화 버퍼 연구, 정적 car sequencing 벤치마크 및 기본 상태 기계는 반복하지 않는다. 이하의 새로운 모델·실험은 그 보고서가 제안한 독립 물류 + 조립 AND gate의 구조를 전제로 한다. 기존 출처 중 사용자 지정 출발점과 VDA 공식 페이지는 경계 확인에만 재사용한다.

**이웃 분야의 결론은 다섯 가지 설계 변경으로 요약된다.**

1. 통신의 독립 스트림에서 배울 것은 결품의 영향 범위를 최소화하는 것: 물류·입고의 선두 차단(head-of-line blocking)을 없애되 최종 차량의 필수품 동기화는 유지한다.
2. 하이테크 조립 및 assemble-to-order(ATO) 연구에서 배울 것은 완성 세트의 한계가치: 부족 품목의 단순 합이나 개별 도착 순서가 아니라 공동 충족 가능성, 공유 부품 배분, 상관 지연을 계산한다.
3. 항만과 창고에서 배울 것은 버퍼를 수량이 아닌 물리적 접근성 그래프로 보는 것: 순번을 바꾸는 정보 처리와 실제 취출·재적재 자원 소모를 별도 측정한다.
4. 항공·철도·공정 계획에서 배울 것은 순서 변경의 외부효과와 반복 재계획: 미래 지연을 완전히 안다고 가정하지 말고 관측 갱신 때만 계획을 수정하며 변경 누적량·특정 주문의 장기 지연을 함께 통제한다.
5. 통계·제어에서 배울 것은 불확실성의 검증: ETA 점예측을 정확한 입고시각처럼 쓰지 말고 세트 단위 도착 확률, tail risk, 유한 기간 말 잔여 의무를 측정한다. RL은 실행 가능 행동의 후보 제안에 한정해 먼저 검증한다.

근거: IETF RFC 9000(2021) https://www.rfc-editor.org/rfc/rfc9000.html ; Reiman, Wan, Wang(2022 온라인/2023 권호) https://doi.org/10.1287/stsy.2022.0099 ; Meijer et al.(2024) https://doi.org/10.1287/stsy.2022.0014 ; Zhang et al.(2025) https://doi.org/10.1016/j.aei.2025.103112 ; Vié, Zufferey, Leus(2022) https://doi.org/10.1007/s10951-022-00730-0 ; Gibbs, Candès(2024) https://www.jmlr.org/papers/v25/22-1218.html .

**OEM의 실제 공통 의무 규칙은 여전히 not found.** SEEBURGER의 4916 설명(2023-07-26 발행, 2026-05-05 갱신)은 품목별 생산 순서 호출 및 4986으로의 전환을 설명한다. VDA 공식 4986 v3.0(2022-03판, 2022-11-16 발행 페이지)은 자동차 제조사→공급사 JIS 호출 데이터 교환 권고라는 범위를 명시한다. 두 페이지를 직접 다시 열었다. VDA ZIP의 전체 조항 및 대상 공장 각각의 결품 예외 계약/SOP는 이번에도 확인하지 못했다. 따라서 다른 분야의 연구가 OEM의 차량 전체 출하 잠금 의무, 부분 출하 허용, 후장착 승인 또는 차량 순번 변경 권한을 증명하지는 않는다. 출처: https://www.seeburger.com/resources/good-to-know/edi-vda-4916-message ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 .

### 0.1 조사 방법과 근거 등급

검색 키워드: assemble-to-order component allocation, fork-join extreme value assembly, common/dedicated component inventory, warehouse order consolidation, uncertain container retrieval probability, pre-marshalling CVaR, QUIC head-of-line blocking, packet reordering, aircraft landing planning under uncertainty, railway multiple disruption rescheduling, schedule nervousness, robust-stable scheduling, adaptive conformal inference, Flatland benchmark 2026. 2021–2026년 발행 자료 우선; 기본 수식의 기원이 이전이면 별도 표시. DOI/학술지 페이지, 기관 공개자료, 표준 원문, 저자 데이터 페이지를 대조했다. 논문 전체를 접근한 경우와 발행사의 공개 초록·본문 발췌만 확인한 경우를 구별한다. 체계적 문헌고찰(PRISMA)이나 모든 학술 DB의 전수 조사는 아니다.

| 표시 | 의미 |
|---|---|
| 확립 | 수학적으로 정의·증명된 내용(해당 가정 안), 또는 표준에 직접 규정된 내용 |
| 연구 결과 | 특정 연구의 수치·알고리즘 성능; 해당 실험 조건에만 해당 |
| 관행 | 출처가 일반적 운영으로 설명한 방법; 모든 사업장의 강제 규칙 아님 |
| 이전 가설 | 본 보고서에서 TAKT용으로 유도하거나 제안; 외부 연구의 수치가 아님 |
| not found | 공개적으로 확인 가능한 해당 근거가 이번 조사에서 발견되지 않음 |

내부 제약은 제공된 00-PROJECT-BRIEF.md(2026-11-28, 프로젝트 내부 문서, 공개 URL 없음)에 따른다. 현재 재고는 (공장, 품목) 수량으로 합산되며 입고 후 로트 식별이 사라진다. 조립은 필요한 모든 구성품이 있어야 시작한다. Leipzig 기준 H=24,780 tick(30초/tick, 8.60417일); 정지비와 종료 시 지각비, 운송 및 보유비를 기록하고 paired seed 비교를 수행한다. 내부 수치는 실제 BMW 공장의 측정치가 아니다. 본 보고서의 수식 중 TAKT용으로 새로 구성한 것은 명시적으로 제안이라 표시한다.

## 1. (a) 다른 산업에서 정의하는 결정과 의사결정 정보

### 1.1 서로 다른 층위의 지연을 식별한다

| 이웃 분야 | 결품에 해당하는 사건 | 잠금 단위 | 우리에게 가져올 것 | 직접 가져오면 안 되는 것 |
|---|---|---|---|---|
| 통신 멀티플렉싱 | 한 스트림의 누락 데이터 | 스트림 내부 순서 | 독립 공급 채널, 중복 제거, 누락 후 재전송에 해당하는 재요청 | 실물 화물을 복사하거나 무한 재전송하는 가정 |
| 하이테크 조립/ATO | 공유 또는 전용 구성품 결품 | 완성 제품의 필요 구성품 집합 | 공동 할당, 세트 충족, 병목 한계가치 | 조립 시간 0, 무제한 부품 생산능력 |
| 전자상거래 집품/합포장 | 여러 구역에서 오는 같은 주문의 일부 품목 미도착 | 출고 주문/합포장 위치 | 부분 도착, 통합 대기 위치 비용, 작업 완료 시점 | 여러 주문을 임의로 합쳐도 계약 불변이라는 가정 |
| 컨테이너 터미널 | 필요한 컨테이너가 다른 컨테이너에 가려짐 | 실제 스택/취출 장치 | 차단 관계, 임시 위치, 재배치 서비스시간 | LIFO를 모든 JIS 랙에 일괄 적용 |
| 항공/철도 | 원래 슬롯에 맞지 않는 도착 또는 궤도 장애 | 시간 슬롯·공유 인프라 | 제한된 재계획, 지연 전파, 변경 안정성 | 활주로 안전 간격을 차량 조립 takt로 복사 |
| 통계/ML·위험관리 | 미래 도착/복구시간 불확실 | 예측 시점에 사용 가능한 정보 | 보정된 예측구간, 시나리오, 꼬리 손실 | 미래 실제값, 장기간 평균 보장=개별 차량 보장 |

행별 근거: RFC 9000 §2, §13 https://www.rfc-editor.org/rfc/rfc9000.html ; Reiman et al. https://doi.org/10.1287/stsy.2022.0099 ; Meijer et al. https://doi.org/10.1287/stsy.2022.0014 ; Boysen, Stephan, Schwerdfeger(2024), EJOR https://doi.org/10.1016/j.ejor.2024.02.042 ; Zhang et al. https://doi.org/10.1016/j.aei.2025.103112 ; Vié et al. https://doi.org/10.1007/s10951-022-00730-0 ; Zhu, Goverde(2021), Transportation Research Part C https://doi.org/10.1016/j.trc.2021.103080 ; Gibbs, Candès https://www.jmlr.org/beta/papers/v25/22-1218.html . 표의 마지막 두 열은 본 보고서의 이전 판정이다.

### 1.2 의사결정 사건을 세분화한다(제안)

시점 t의 관측 정보 집합 $\mathcal F_t$는 수신 완료된 호출·수정, 부품 준비/위치/예약, 현재 운송 상태, 관측된 지연 원인, 유효한 ETA 예측과 그 버전, 각 저장 장치의 점유·접근 관계, 차량 순서 변경 승인과 동결된 계획으로 제한한다.

행동은 세 계층으로 나눈다.

- $a^L_t$: 물류 계층의 배송/긴급 운송/분리/대기 결정. 공급사의 완성 의무와 품목별 계약, 적재·도크·운전자 제약을 충족.
- $a^B_t$: 버퍼 계층의 입고/임시 보류/재배치/취출 결정. 물리 접근 가능성과 공간 및 장비의 처리 능력 충족.
- $a^P_t$: 생산 계층의 차량 유지/보류/후속 투입/재삽입 결정. OEM 승인, 생산·공정 필수품 및 옵션 제약 충족.

$A_{\mathrm{feasible}}(s_t)$를 상태 $s_t$에서 이 세 계층의 공동 실행 가능 행동 집합으로 둔다. 정책은 $a_t=\pi(\mathcal F_t)$이고 $a_t\in A_{\mathrm{feasible}}(s_t)$이어야 한다. 예측용 샘플 $\omega$는 $\mathcal F_t$에 조건화한 가능한 미래이며, 실제 미래를 읽는 API가 아니다. 이미 소모한 부품 또는 이미 진행된 공정은 뒤로 되돌려 계획만 변경할 수 없다. 기존 판의 상태 저장·복원은 후보의 counterfactual 비교에 사용하되 현실의 공정을 되감는 기능은 아니다.

기존 질문의 "whole slot lock / split by part"를 하나의 Boolean으로 구현하지 말고 다음의 별도 상태를 둔다: release_allowed(part shipment), accessible(part unit), start_allowed(vehicle operation), close_allowed(vehicle), resequence_authorized(vehicle). 통신 RFC와 ATO의 독립 배분, 항공 재계획의 구분에 기반한 설계 제안이다. https://www.rfc-editor.org/rfc/rfc9000.html ; https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1007/s10951-022-00730-0 .

## 2. (b-1) 통신: 독립 채널의 HOL 차단 제거와 응용 수준의 의존성

### 2.1 2021년 QUIC에서 얻는 구조적 비유

J. Iyengar, M. Thomson(편집), IETF, RFC 9000, May 2021, Proposed Standard, "QUIC: A UDP-Based Multiplexed and Secure Transport". https://www.rfc-editor.org/rfc/rfc9000.html ; https://datatracker.ietf.org/doc/html/rfc9000 .

§2에서 각 스트림은 자체 순서가 있는 바이트 흐름이며 다른 스트림과의 순서를 보장하지 않는다. §2.2에서 순서가 어긋나 도착한 데이터를 수신 허용량 내에서 버퍼링하고 스트림 ID·offset으로 정렬하도록 한다. §13은 패킷 손실이 있어도 그 패킷의 데이터와 무관한 스트림은 진행 가능하다고 설명한다. 단, 하나의 패킷에 여러 스트림 데이터가 포함되어 손실되면 관련 스트림 모두 영향을 받는다. 이것이 독립화의 한계까지 포함한 표준상의 사실이다.

**이전 가설:** JIS 전용 랙 A에 늦은 항목 하나가 있으면 다른 독립 랙 B까지 출하 중단하는 것은 불필요한 HOL 차단일 수 있다. 반대로 같은 트럭·동일 봉인 랙에 함께 적재해야 하는 화물은 독립 스트림이 아니다. 물류 계층을 풀어도 차량 조립에서 모든 필수품이 필요한 의존성은 제거할 수 없다.

### 2.2 계측의 차이: 준비된 후속품을 왜 기다리게 하는가

본 보고서의 계측 제안. $j$는 배송 단위, $k$는 독립 가능한 채널, $E_j(t)$는 물량·품질·트럭·도크 등 순서 잠금 외의 조건을 모두 만족하면 1인 indicator. $L_j(t)$는 해당 채널의 또는 채널 간 순서 정책 때문에 차단되면 1. $q_j$는 수량[개]. 동일 화물을 중복 집계하지 않는 고정 계층에서 다음을 기록한다.

$$
W_{\rm HOL}=\sum_{t=0}^{H-1}\sum_j E_j(t)L_j(t),
\qquad
W_{\rm HOL}^{q}=\sum_t\sum_j q_jE_j(t)L_j(t).
$$

단위는 화물-틱, 개-틱. 이것을 라인 정지 틱과 동일시하지 않는다. 한 화물 차단이 여러 차량에 영향을 주거나 반대로 최종 조립에 영향을 주지 않을 수 있다. $E_j$에는 물리 랙 접근 불가능이 포함되므로 실제 막힌 화물은 정책 때문에 막혔다고 기록하지 않는다.

한 채널에서 결번보다 높은 순번의 화물만 먼저 준비되어 저장 중이면 다음을 측정한다.

$$
G_k(t)=\sum_{j\in k}q_j\mathbf1[\text{준비·미소비 상태이고 순번 }r_j>h_k(t)],
$$

$h_k(t)$는 현재 버전에서 다음에 필요하지만 누락된 순번, 없으면 $G_k(t)=0$. $G_k(t)$ 단위는 개 또는 계약상 저장단위; $h_k$가 바뀔 때 스냅샷을 남기고, 최대값 및 점유 시간 분포를 기록한다.

패킷 순서 어긋남을 단순 비율뿐 아니라 거리·시간·수신 버퍼 관점에서 다루는 오래된 기반 표준: Morton, Ciavattone, Ramachandran, Shalunov, Perser(2006), RFC 4737, "Packet Reordering Metrics", https://www.rfc-editor.org/rfc/rfc4737.html . 위 두 식은 RFC의 원식이 아니라 TAKT용으로 만든 순서 차단과 결번 이후 준비 재고 지표다. 순번은 공급 채널과 승인 버전 안에서만 비교한다. 차량 최종 순번 편차를 계산하는 기존 보고서의 SA/ASD와 중복 목적이 아니다.

통신에서 측정한 RTT·버퍼량을 자동차에 적용할 수 있는 변환 상수: **not found**. 실물은 버퍼·운반 시간이 필요하고 재전송은 중복 생산/운송을 발생시킨다.

## 3. (b-2) 운영연구·경제학: ATO의 공유/전용 부품 배분과 fork-join의 동기화 위험

### 3.1 ATO: 공급 순서와 최종 세트 충족은 별도의 최적화다

**Reiman, Martin I.; Wan, Haohua; Wang, Qiong. (2022 온라인, 2023 권호).** "Asymptotically Optimal Inventory Control for Assemble-to-Order Systems", Stochastic Systems 13(1), 128–180. https://doi.org/10.1287/stsy.2022.0099 ; 발행사 공개 원문 https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 .

이 연구는 일반 BOM, 서로 다른 결정론적 리드타임, 미충족 수요 이월의 ATO에서 보유 및 백로그 비용을 최적화한다. 다단계 확률계획으로 목표치를 얻고 구성품 가용성과 수요 비용에 따라 배분하는 정책을 제시한다. 가장 긴 리드타임이 커지는 확산 스케일에서 점근 최적성을 증명한다. 조립 시간이 무시 가능하고 부품 공급능력에 상한이 없는 모델이므로, 유한 트럭·도크·생산 takt의 자동차에 정리를 그대로 옮길 수 없다.

**Fang, Jianxin; Elhafsi, Mohsen. (2025 권호, 2024-12-26 온라인).** "Optimal and near-optimal control of a capacitated assemble-to-order system with component commonality and backordered demands", International Journal of Production Research 63(13), 4800–4819. https://doi.org/10.1080/00207543.2024.2443496 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2024.2443496 . 발행사 검색 결과의 초록 및 본문 일부는 확인했으나 직접 재열람은 403.

공유 부품을 두 제품이 사용하는 W 구조의 유한 생산능력 MDP 연구다. 즉시 충족 가능한 수요 사이에서 더 큰 백로그 불이익을 갖는 제품에 공유품을 배분하는 구조적 결과와 휴리스틱을 보고한다. 단순 우선순위가 다른 자동차 전용품에도 적용되는 것은 아니다.

**Yu, Man; Zheng, Shaohui; Chen, Jiguang. (2025).** "Joint Order Fulfillment and Inventory Management in Assemble-to-Order Generalized W Systems", Operations Research 73(4), 1805–1824. https://doi.org/10.1287/opre.2021.0281 ; https://pubsonline.informs.org/doi/10.1287/opre.2021.0281 . 발행사 초록 확인. 공유 부품 하나와 제품별 전용품을 갖는 주기적 검토 모형에서 두 제품일 때 이익 순위 기반 nested policy의 최적성을 보이고, 더 많은 제품에서는 일반적 최적성이 성립하지 않을 수 있으나 충분조건 및 고수요 점근 결과를 제시한다. 공유품과 해당 전용품 간 보완성을 분석한다. 우리 사례의 전용품 차량 귀속, 랙, 납기, 동적 순서가 추가되면 해당 정리의 최적성 조건은 성립하지 않을 수 있다.

### 3.2 차량 세트의 보완성을 반영하는 작은 정수계획(이전 제안)

순서 변경이 허용된 현재 후보 차량 집합 $V_t$, 호환 부품 종류 $p$에 대하여 $z_v\in\{0,1\}$은 이번 결정에서 v의 완전한 조립 시작용 세트를 확보할 것인지, $u_{vp}$는 v에 현재 배정할 수 있는 미예약 공유품 수량[개], $g_{vp}$는 그 차량에 전용 예약된 사용 가능 재고[개], $r_{vp}$는 해당 공정의 필요량[개], $I_p^{free}$는 공용 미예약 사용 가능 재고[개]다.

$$
\begin{aligned}
\max_{u,z}\;&\sum_{v\in V_t} w_v z_v-\sum_{v,p}\kappa_{vp}u_{vp}\\
\text{s.t.}\;&g_{vp}+u_{vp}\ge r_{vp}z_v &&\forall v,p,\\
&\sum_v u_{vp}\le I_p^{free} &&\forall p,\\
&0\le u_{vp}\le r_{vp}z_v,\; u_{vp}\in\mathbb Z,\\
&z_v=0 &&\text{if unauthorized, inaccessible or incompatible},\\
&\sum_v z_v\le K_t.
\end{aligned}
$$

$w_v$는 완성 세트 확보의 가치[비용 단위/차량], $\kappa_{vp}$는 해당 배정의 기회비용[비용 단위/개], $K_t$는 현재 결정 창에서 허용된 세트 수[대]. $g$는 차량별 이미 유효한 예약이며 공용 재고와 중복되지 않는다. 같은 부품이 여러 공정에 쓰이면 소비 상태를 반영한다. 부품 수송·피킹의 미래 행동은 이 정적 부분문제와 별개로 모델링한다. 이 식은 이미 도착한 공유품으로 어떤 완성 세트를 만들 수 있는지를 찾는 소형 대조 알고리즘이지, 부분 배송을 금지하는 출하 정책이 아니다.

$w_v$를 단순 차량 가격으로 놓지 않는다. 기존 프로젝트의 축약 장부(정지+지각) 또는 아래 시나리오 반사실적 값으로 정의해 볼 수 있다. 만약 $w_v$가 공동 할당에 의해 변하면 선형 합의 가정이 깨지므로 그룹 행동의 가치로 비교한다. 호환성/전용품 제약이 확실하지 않으면 공용화 금지. 이 식은 Reiman et al., Fang & Elhafsi 및 Yu et al.의 보완적 재고·공동 할당 문제에서 착안했으며 원논문의 식을 그대로 복제한 것이 아니다. https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1080/00207543.2024.2443496 ; https://doi.org/10.1287/opre.2021.0281 .

**한계가치의 합성 반례.** X,Y 부품 각 1개가 필요한 주문 v가 있고 두 품목 모두 없음. 차량 완성의 단순 가치가 100이라면 $f(\varnothing)=f(\{X\})=f(\{Y\})=0$, $f(\{X,Y\})=100$이다. 개별 즉시 완성 이득이 둘 다 0이므로 단순 배송별 점수의 합은 두 부품을 함께 운송할 기회를 놓친다. 다른 차량의 공용품까지 경쟁할 때는 이득이 반대로 감소할 수도 있다. 따라서 쌍/묶음 후보를 최소한 평가하며, 일반적인 JIS 목적 함수가 항상 submodular(한계이득 체감)하다는 가정은 하지 않는다. 이는 합성 예시의 수학적 성질이며 현장 비용 100을 주장하는 것이 아니다.

### 3.3 Fork-join: 최악 구성품이 지배하고 공통 수요/운송이 의존성을 만든다

**Meijer, Mirjam S.; Schol, Dennis; van Jaarsveld, Willem; Vlasiou, Maria; Zwart, Bert. (2024).** "Optimization of Inventory and Capacity in Large-Scale Assembly Systems Using Extreme-Value Theory", Stochastic Systems 14(2), 131–166. https://doi.org/10.1287/stsy.2022.0014 ; https://pubsonline.informs.org/doi/10.1287/stsy.2022.0014 ; 기관 공개 기록 https://ir.cwi.nl/pub/34319 .

논문은 하이테크 제조의 여러 구성품 생산과 최종 통합을 대칭 fork-join 네트워크로 모델링한다. 공통 수요와 독립 생산 변동, 정규 근사, 대칭 비용 등의 조건에서 재고·순생산능력의 동시 설계를 극값 이론으로 분석한다. 정상 상태에서 부품별 백로그 $Q_i$의 최댓값을 사용하며, Lemma 3.1의 표현은 다음과 같다(논문의 스케일과 가정에 한정).

$$
Q_i(\infty,\beta)\overset{d}{=}\sup_{s>0}
\{W_i(s)+W_A(s)-\beta s\},
\quad
Q_{\max}=\max_{i\le N}Q_i(\infty,\beta).
$$

$W_i$는 i 구성품의 브라운 운동 생산변동, $W_A$는 공통 수요변동, $\beta>0$는 순생산능력 drift(정규화된 생산량/시간), $N$은 구성품 수, $s$는 해당 모델 시간. $\overset d=$는 분포가 같음을 의미한다. $W$와 $Q_i$는 해당 확산 모형의 정규화 생산량 단위다. 초기 부품 재고 수준을 $I$라 할 때 완제품 백로그가 $\left[Q_{\max}-I\right]^+$에 의해 결정되는 구조를 사용한다. $[x]^+=\max(0,x)$. 논문 Eq.(6)에서 holding/backorder 비용, Eq.(8)에서 생산능력 비용을 결합한다. 이는 개별 부품 백로그의 합과 다른 위험이다.

**우리 모델에 적용할 정확한 확률 항등식(자체 유도).** 물리적으로 계속 사용 가능한 상태의 전용품 $p$가 차량 $v$에 대해 필요수량을 모두 갖추는 시각을 확률변수 $A_{vp}$[tick]라 한다. 동일 차량 부품에 예약 경쟁·취출 장애가 없는 단순화에서:

$$
P(R_v\le d\mid\mathcal F_t)=P(\bigcap_p\{A_{vp}\le d\}\mid\mathcal F_t),\qquad R_v=\max_p A_{vp}.
$$

조건부 독립일 때에만 다음 곱셈이 가능하다.

$$
P(R_v\le d\mid\mathcal F_t)=\prod_p F_{vp}(d\mid\mathcal F_t).
$$

독립이 확립되지 않았으면 결품 사건의 합집합 상한으로

$$
\max_p e_p\ \le P(R_v>d\mid\mathcal F_t)\le \min(1,\sum_p e_p),
\quad e_p=P(A_{vp}>d\mid\mathcal F_t).
$$

합성 예: 10개 필수 구성품이 각각 0.99의 정시 준비 확률을 갖고 독립이면 완성 세트 정시 준비는 $0.99^{10}\approx0.9044$. 50개면 약 0.6050. 반면 모든 부품이 동일 트럭의 하나의 지연 사건만 공유하면 세트 확률도 0.99다(가정된 사건 구조에 한정). 개별 부품 정시율을 세트 정시율로 사용하는 오류를 막는다. 상관이 항상 위험을 증가시키거나 감소시킨다는 일반화도 금지한다. 공통 트럭·동일 공급사·도크·노선의 사건을 묶은 시나리오에서 결합 위험을 추정한다. 위 수치는 계산 예시이지 JIS 부품 개수나 정시율 실측치가 아니다. 이 설계와 관련한 확률적 동기화 모형 근거는 Meijer et al. https://doi.org/10.1287/stsy.2022.0014 .

### 3.4 창고 집품과 합포장: 완료 공간의 점유가 지연을 전파한다

Boysen, Nils; Stephan, Konrad; Schwerdfeger, Stefan(2024), "Order consolidation in warehouses: The loop sorter scheduling problem", European Journal of Operational Research 316(2), 459–472. https://doi.org/10.1016/j.ejor.2024.02.042 ; 발행사 초록/발췌 https://www.sciencedirect.com/science/article/pii/S0377221724001723 (직접 본문 403). 여러 주문을 묶거나 구역별 병렬 집품 후 다시 주문별로 분류·통합하는 문제를 모델링하며 정적/동적 환경의 빠른 휴리스틱을 제안한다.

Wang, Yang; Wang, Tong; Wang, Xiaoqing; Deng, Yuming; Cao, Lei(2023 온라인, 2024 권호), "Data-Driven Order Fulfillment Consolidation for Online Grocery Retailing", INFORMS Journal on Applied Analytics 54(3), 211–221. https://doi.org/10.1287/inte.2022.0068 ; https://pubsonline.informs.org/doi/10.1287/inte.2022.0068 . 해당 연구는 짧은 시간에 같은 고객의 복수 주문이 도착할 가능성을 분류하고, 주문 풀에서 동적계획으로 합배송을 위해 기다릴지 결정한다. 이는 기다림과 물류비 사이의 조절이라는 유사점이 있지만, JIS에서는 이미 계약으로 확정된 필수 구성품을 주문의 완성을 위해 기다리는 문제이므로 고객의 선택적 합포장과 다르다.

TAKT의 새 지표(제안): $b_v(t)$를 주문 v가 이미 공간을 차지하고 있으나 모든 필요품이 준비되지 않으면 1, 아니면 0이라 하고, $g_v(t)$를 해당 주문이 차지하는 위치 수[위치]라 하면

$$
W_{\rm partial}=\sum_t\sum_v b_v(t)g_v(t),
\quad
B_{\rm partial}^{peak}=\max_t\sum_v b_v(t)g_v(t).
$$

단위는 위치-틱 및 위치. 부분 준비 키트가 많은데 전용 저장 공간은 작은 상황에서 어떤 부품을 조기에 수송할 가치가 있는지, 병목 부품만 급송하는 것과 완성 세트 단위 배송의 차이가 얼마나 되는지 볼 수 있다. 저장 단위가 랙이라면 공유 랙의 동일 위치를 차량마다 중복 가산하지 말고 실제 할당량을 사용한다. 합포장 연구의 통합 작업을 출발점으로 만든 지표이며 JIS 현장 단가나 공간 수는 **not found**.

## 4. (b-3) 항만 재배치: 물리적 접근성과 불확실한 취출 순서를 함께 최적화

### 4.1 최근의 확률적 container relocation

**Zhang, Zhanluo; Tan, Kok Choon; Qin, Wei; Chew, Ek Peng; Li, Yan (2025).** "A data-driven approach to solving the container relocation problem with uncertainties", Advanced Engineering Informatics 65(A), 103112. https://doi.org/10.1016/j.aei.2025.103112 ; https://www.sciencedirect.com/science/article/pii/S1474034625000059 . 발행사 공개 초록, 소개 및 section snippets는 확인; 직접 본문 열기는 403.

이 연구는 취출 순서가 확정되어 있지 않은 스택에 대해 실제 터미널 이력을 활용한 retrieval probability matrix(RPM), 이를 이용한 확률적 재배치 문제, 소형 의사결정 트리와 adapted MCTS를 제안했다. 항만의 top-only 접근과 재취급 비용이 핵심이다. 실제 데이터에서 취출시점의 불확실성을 학습하되 미래 순서를 완전히 알고 있다는 가정을 제거한다.

**직접 이전할 부분:** JIS 랙의 물리 접근 순서를 예측 순번과 별개로 관리한다. 이미 배열된 부품을 회수하기 위해 필요한 선행 취출·임시 배치의 비용을 계산한다. 운송 지연 및 승인된 차량 순서 변경이 랙 취출 순서를 바꿀 수 있으므로 정적 순서 한 개에 최적화하기보다 복수 시나리오를 평가한다.

**이전하면 안 되는 부분:** 항만의 수직 스택, 크레인 서비스율, 컨테이너 규격·취급 시간을 JIS 랙에 적용하거나 모든 자동차 랙이 LIFO라고 간주하는 것. 차량에 이미 부착된 부품은 재배치 후보가 아니다.

### 4.2 차단 관계의 일반화(제안)

$G_b(t)=(U,E)$에서 노드 $i\in U$는 버퍼 내 실물 단위(부품/랙/대차/차량, 한 모형에서는 단위 일치), 방향 간선 $(j,i)\in E$는 i를 안전하게 꺼내기 전에 j를 이동해야 함을 뜻한다. $\operatorname{pred}(i)$는 선행 차단 단위 집합. 따라서 가장 단순한 즉시 취출 후보는

$$
\mathcal R_t=\{i\in U:\operatorname{pred}(i)=\varnothing,\; \mathrm{deviceAvailable}(i,t)=1\}.
$$

복합 취출기·공동 운반 제약은 별도 자원으로 추가한다. 물리 순서는 directed graph의 상태 전이로, OEM 순서는 변경 가능한 계획 데이터로 취급한다. FIFO 통로는 앞쪽 물체가 후방 물체를 차단하고, LIFO 스택은 상부 물체가 하부를 차단한다. random-access로 모델링된 저장소는 실제 취출 기기의 경로와 시간만 추가될 수 있다. 간선의 순환이 물리적 교착을 뜻하는 경우에는 우회/비우기 없이는 임의 간선 삭제 금지.

$$
M_{\rm extra}=\sum_{m\in\mathcal M}\mathbf1[m\text{은 정상 입·출고 이외의 재취급}],
\quad
C_{\rm move}=\sum_{m\in\mathcal M_{\rm extra}} (c_m^{op}\tau_m+c_m^{fix}).
$$

$m$은 작업 ID, $\tau_m$은 서비스시간[tick], $c_m^{op}$는 비용/tick, $c_m^{fix}$는 작업당 비용. 장비 동시 작업 상한과 임시 위치 용량을 제약에 포함한다. 정상 입출고 비용은 기존 장부에 있으면 재취급 비용에서 중복 부과하지 않는다. $M_{\rm extra}$는 물리 이동 횟수이고 EDI 수정 건수와 구별된다.

Zhang et al.의 RPM에 착안한 확률 표현(우리의 정의): $P_{ij}(t)=P(i\text{가 소비/취출 구간 }j\text{에서 요구됨}\mid\mathcal F_t)$. 각 행은 계획 창의 시간대와 '창 밖/미확정' 범주까지 포함해서 합 1이 되도록 한다. 순위와 시간을 혼동하지 않는다. 행별 주변 확률만으로 차량 동시 결품/공통 트럭 지연의 공동 분포는 결정되지 않는다. 동일 운송 사건 기반 공동 시나리오를 만들고 $P$는 보조 예측에 사용한다.

근거: Zhang et al. https://doi.org/10.1016/j.aei.2025.103112 ; 저자 공개 RPM/인스턴스 https://data.mendeley.com/datasets/3j52cjrm52/3 .

### 4.3 위험관리: 예상 재취급 평균과 나쁜 시나리오의 꼬리

Ikuma, Daiki; Ikeda, Shunnosuke; Sukegawa, Noriyoshi; Takano, Yuichi (2025), "Container Pre-marshalling Problem Minimizing CV@R under Uncertainty of Ship Arrival Times", Journal of Japan Industrial Management Association 75(4E), 172–182, 2025-01-15. https://doi.org/10.11221/jima.75.172 ; https://www.jstage.jst.go.jp/article/jima/75/4E/75_172/_article/-char/en . 공개 초록 확인: 선박 도착의 다변량 불확실성을 시나리오화하여 재취급을 유발하는 잘못 배치된 컨테이너 수의 CVaR를 최소화하는 MILP 및 cutting-plane을 제안했다. 합성 데이터 실험의 결론을 실제 항만 전체에 일반화하지 않는다.

CVaR의 기원: R. Tyrrell Rockafellar, Stanislav Uryasev(2000), "Optimization of Conditional Value-at-Risk", Journal of Risk 2(3), 21–41, https://doi.org/10.21314/jor.2000.038 . 일반 손실 분포의 후속 자료 https://ssrn.com/abstract=267256 .

이산 시나리오 손실 $L_\omega$[비용], 확률 $p_\omega$[무차원, 합 1], 위험 수준 $\alpha\in(0,1)$에 대해

$$
\operatorname{CVaR}_{\alpha}(L)=
\min_{\eta\in\mathbb R}
\left\{\eta+\frac{1}{1-\alpha}\sum_\omega p_\omega[L_\omega-\eta]^+\right\}.
$$

$\eta$는 비용 단위의 보조 임계값. 유한 표본/동률이 있을 때 단순히 VaR보다 큰 관측값만 평균하는 방법과 구별한다. 우리 판에서는 $L_\omega$를 향후 결정 창에서의 정지+지각+추가 재취급+운송비 또는 해당 차이로 정의할 수 있다. 예시 목적은 $\min_a E[L_\omega(a)]+\lambda\operatorname{CVaR}_\alpha(L_\omega(a))$이며 $\lambda\ge0$는 사전등록된 무차원 정책 선택값이다. 하드 제약을 비용으로 바꿔 위반 가능하게 만들지는 않는다. 기존 판정 계약은 유지하고 CVaR는 별도 평가 축으로 둔다.

0.95 같은 신뢰 수준은 공장 규격이 아니며, 작은 seed 표본에서는 꼬리 추정이 불안정하다. 예를 들어 독립 시나리오 30개에서 상위 5%는 대략 1.5개 표본 분량에 지나지 않는다(산술). 꼬리 정책 채택 시 별도 충분한 스트레스 표본과 불확실성 구간을 요구한다. 실제 대상 공장의 리스크 선호 $\alpha,\lambda$, 재취급 단가: **not found**.

## 5. (b-4) 항공·철도·공정제어: 변경 안정성과 고정 창, 재계획의 비용

### 5.1 항공편의 동적 슬롯 재배정

**Vié, Marie-Sklaerder; Zufferey, Nicolas; Leus, Roel (2022).** "Aircraft landing planning under uncertain conditions", Journal of Scheduling 25, 203–228. https://doi.org/10.1007/s10951-022-00730-0 ; 공개 본문 https://link.springer.com/article/10.1007/s10951-022-00730-0 .

EUROCONTROL 협력 연구로 불확실한 항공편 도착, 착륙 순서, 연료·지연·순서 안정성의 사전식(lexicographic) 목적 및 빠른 탐색을 다룬다. 동적 모형은 갱신된 정보를 사용한다. 특히 평균/중앙 지연 개선과 최대 지연의 성능 순서가 같지 않다는 점이 중요하다. 차량 순서를 변경할 때 한 차량의 결품을 계속 미루고 다수 차량만 생산하면 평균 개선에도 불구하고 해당 주문이 심각하게 늦어질 수 있다.

논문 제약 (2)의 구조: $\Pi_{j'}^t=\Pi_j^t+1$일 때 $C_{j'}^t\ge C_j^t+s_{j,j'}$. $\Pi$는 착륙 순위, $C$는 착륙 시각, $s_{j,j'}$는 연속 두 항공기의 안전 분리시간(논문의 시간 단위 초). TAKT에서는 안전 분리 시간을 복사하는 것이 아니라, 이전 작업과 다음 작업 사이에 실제 필요한 처리·교체·재순서화 시간의 선후 제약을 사용한다.

**우리의 제한적 rolling horizon 모형(제안).** t에서 승인된 기준 순서를 $\pi_t^{old}$라 하고, 창 $[t,t+W)$ 안의 후보 차량 $V_t$, 각 차량의 원래 순번 $r_v^0$, 새 계획 순번 $r_v^{new}$, 예정 공정 시작 $S_v$[tick], 실제 처리시간 $p_v$[tick], 연속 차량의 추가 준비시간 $\sigma_{uv}$[tick]를 둔다. 정책이 선택한 순서에서

$$
S_v\ge S_u+p_u+\sigma_{uv}\qquad(u\text{ immediately precedes }v).
$$

실물 접근과 승인 제약은 앞 절의 feasible set으로 둔다. 선두를 어디까지 바꿀 수 있는지 다음의 별도 정책 상한을 제안한다.

$$
|r_v^{new}-r_v^0|\le K_v,\quad
r_v^{new}=r_v^{old}\;\;(v\in\mathcal C_t).
$$

$K_v$는 허용 순번 변위[순번 위치], $\mathcal C_t$는 이미 실행 또는 확정되었고 아직 계획 대상인 차량의 동결 집합. 계획 창 밖 차량을 삭제하여 변위를 줄이지 않도록 동일한 전체 원순서 좌표계에서 계산한다. $r^{old}$와 $r^0$는 다르다. 승인된 예외가 없는 경우에는 $K_v=0$으로 둔다. 최대 위치 이동 제약은 항공 논문이 인용한 D. A. Trivizas(1998), "Optimal scheduling with maximum position shift (MPS) constraints: A runway scheduling application", Journal of Navigation 51(2), 250–266과 유사한 형태이며, 여기서는 TAKT식으로 독립 제안한다. 참고 문헌 확인: https://link.springer.com/article/10.1007/s10951-022-00730-0 .

계획은 사건 시점 또는 일정한 재계획 주기에서 갱신하되 실제 실행은 첫 승인 행동만 한다. $W$를 전체 8.6일의 오라클로 두지 않는다. 예측 구간의 길이와 확정 구간의 길이는 각각 별도 레버이며, 산업별 실제 값은 not found. 창 끝에서 아직 미투입인 차량을 목적에서 누락시키지 말고 백로그/보류 시간/잔여 의무 하한을 사용한다. 물류·생산 계획 간 공유 결정 버전과 승인 확인 없이 새 순서를 송신하지 않는다.

### 5.2 철도: 서로 이어지는 장애를 분리 해결하면 전역 영향이 남는다

Yongqiu Zhu, Rob M. P. Goverde(2021), "Dynamic railway timetable rescheduling for multiple connected disruptions", Transportation Research Part C: Emerging Technologies, DOI https://doi.org/10.1016/j.trc.2021.103080 ; 발행사 https://www.sciencedirect.com/science/article/pii/S0968090X21001029 (공개 초록/하이라이트 확인, 직접 본문 403). 연결된 선로 차단을 순차 해결하는 방식과 함께 해결하는 방식, 장기간 장애의 rolling horizon을 비교했고 실제 네덜란드 철도 인스턴스에서 결합 접근이 더 좋은 해를 보고했다. 개선 수치의 정확한 조건·범위는 이번 접근 범위에서 **not found**.

이전 제안: 부품 A를 급송하면 같은 트럭의 B 배송이 늦어지고 후속 차량의 필수품이 없어지는 상황을 한 건씩 최적화해서는 안 된다. 현재의 운송 묶음과 차량 조립 gate를 함께 재현하고 간섭이 없는 사건군만 분리 평가한다. 경합 자원에 따라 물류 후보를 몇 묶음으로 제한하되 상대 정책에 미래 실제 지연을 제공하지 않는다. 이 결론은 철도 경로에서의 특정 우열을 우리 판의 비용 감소율로 주장하는 것이 아니라, 상호의존성의 실험 가설이다.

### 5.3 공정 스케줄의 nervousness: 원순번과 계획 수정 횟수를 별도 비용으로

Grumbach, Felix; Müller, Anna; Reusch, Pascal; Trojahn, Sebastian (2022-12-29 온라인, 2024 권호), "Robust-stable scheduling in dynamic flow shops based on deep reinforcement learning", Journal of Intelligent Manufacturing 35, 667–686. https://doi.org/10.1007/s10845-022-02069-x ; 공개 본문 https://link.springer.com/article/10.1007/s10845-022-02069-x .

논문은 불확실한 작업시간과 고장·수리시간을 갖는 flow shop에서 미리 만든 일정의 slack을 조정하여 robustness(교란 시 목적값 저하)와 stability(기준 계획에서 벗어나는 정도)를 절충한다. 이산사건 시뮬레이션으로 후보 일정을 평가하고 PPO/A2C를 시험했다. 논문의 station buffer는 상한을 고려하지 않으므로 JIS의 유한 저장소에 바로 적용하면 안 된다. Sumin Hwangbo, J. Jay Liu, Jun-Hyung Ryu, Ho Jae Lee, Jonggeol Na(2024), "Production rescheduling via explorative reinforcement learning while considering nervousness", Computers & Chemical Engineering 186, 108700, https://doi.org/10.1016/j.compchemeng.2024.108700 ; https://www.sciencedirect.com/science/article/abs/pii/S0098135424001182 (발행사 초록/하이라이트 확인). 비용과 계획 변경의 파레토 대안을 빠르게 만드는 방향을 연구했다.

기존 보고서의 최종 순번 편차 외에 다음 지표를 추가한다(제안).

$$
N_{\rm rev}=\sum_{k=1}^{m}\sum_{v\in V_{k-1}\cap V_k}
\mathbf1[r_v^{(k)}\ne r_v^{(k-1)}],
$$

$$
N_{\rm move}=\sum_{k=1}^{m}\sum_{v\in V_{k-1}\cap V_k}
|r_v^{(k)}-r_v^{(k-1)}|.
$$

$k$는 승인된 계획 버전, $m$은 변경 횟수, $V_k$는 해당 버전의 공통 비교 가능 차량 집합; 이미 완료한 차량은 새 순번 좌표를 재할당하지 않는다. 단위는 차량-변경 건 및 순번 위치-변경 합. 최종 순번이 원래로 돌아와도 반복 변경으로 공급사 재작업이 발생할 수 있다. 송신된 변경만 계수하고 내부 최적화의 미채택 탐색 노드는 제외한다. 실제 영향 범위는 affected_racks, notified_supplier_count로 기록하되 동일 수신자 중복 메시지를 구분한다.

추가로 $W_v=\max(0,\min(S_v,H)-r_v^{time})$를 시작 대기시간[tick]으로 정의한다($r_v^{time}$은 차량의 대기 시작/릴리스 시각; 미투입이면 $S_v=\infty$). 장기 보류 차량 수, 최대/분위수, 원납기 도래 미완료 건을 모두 기록한다. 안전한 우회가 가능한데 한 차량을 무한히 미루는 정책을 방지하기 위해 사전등록한 보류 상한 초과 시 승인 요청·긴급보충·정지 대안으로 전환한다. 상한은 정상 차량 투입을 강제로 허용하는 제약 완화가 아니다.

### 5.4 2026년의 철도 RL: 후보 제안에는 유용, 보장에는 부족

Tang, Ziyue; Huang, Piao; Sun, Jianping (2026-04-27), "Optimization of train real-time dynamic scheduling under unexpected events in high-speed railway based on MAPPO", Scientific Reports 16, 19300. https://doi.org/10.1038/s41598-026-50132-x ; 공개 본문 https://www.nature.com/articles/s41598-026-50132-x .

중국 고속철 교란 시뮬레이션에서 다중 에이전트 PPO와 single PPO, FCFS, fireworks algorithm을 비교했다. 열차별 국소 관측과 중앙학습을 결합하여 상호 영향을 다룬다. 이는 2026년에도 동적 재계획이 연구되고 있다는 증거이지만 실제 철도 운영 승인·현장 안전성 인증 또는 JIS에 대한 성능 증명은 아니다. 데이터는 요청 및 등록/사용 조건이 있어 완전 공개 다운로드로 보기 어렵다(본문 Data availability).

TAKT 이전 제안은 multi-agent RL부터 만드는 것이 아니다. 운송·버퍼·조립 계층이 결정에 공유해야 할 상태를 정하고, 승인·재고·접근성·트럭 법규에 맞지 않는 행동을 생성 단계에서 제외하거나 독립 verifier로 차단한다. 추론 시간과 후보 거절률, fallback 횟수, 학습 비용을 계산하고 같은 결정시간 예산의 단순 휴리스틱 및 제한된 MPC와 비교한다. 보상에 제약 위반 벌점만 넣고 실행을 허용하지 않는다. 시뮬레이션의 성능이 높아도 물리·계약 적합성은 별도 통과 조건이다.

## 6. (b-5) 통계·ML: 실제 도착은 아직 모르므로 세트 ETA의 보정이 필요

### 6.1 2021–2024년 적응적 conformal prediction

Gibbs, Isaac; Candès, Emmanuel (2021), "Adaptive Conformal Inference Under Distribution Shift", Advances in Neural Information Processing Systems 34, NeurIPS. https://papers.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://arxiv.org/abs/2106.00170 .

Zaffran, Margaux; Feron, Olivier; Goude, Yannig; Josse, Julie; Dieuleveut, Aymeric (2022), "Adaptive Conformal Predictions for Time Series", ICML 2022, PMLR 162, 25834–25866. https://proceedings.mlr.press/v162/zaffran22a.html . 전문가 집계 기반 AgACI를 제안하고 전력 가격 사례와 시계열 실험을 연구했다.

Gibbs, Isaac; Candès, Emmanuel J. (2024), "Conformal Inference for Online Prediction with Arbitrary Distribution Shifts", Journal of Machine Learning Research 25(162), 1–36. https://www.jmlr.org/beta/papers/v25/22-1218.html ; 저자 코드 링크 https://github.com/isgibbs/DtACI . 초기 ACI의 step size를 시간에 따라 조절하여 국소 변화에도 적응하는 접근을 연구했다. 주가 변동성 및 코로나19 건수에서 검증했으며, JIS 차량별 조건부 ETA 커버리지를 보장하는 실험은 아니다.

2021년 ACI의 전형적인 오차 피드백 업데이트(원 논문의 구조를 우리 기호로 표기):

$$
\alpha_{k+1}=\alpha_k+\gamma(\alpha-\mathrm{err}_k),
\quad
\mathrm{err}_k=\mathbf1[y_k\notin\widehat C_k(\alpha_k)].
$$

$k$는 예측과 나중의 실제 관측이 대응하는 갱신 사건, $\alpha$는 목표 미포함률, $\gamma>0$는 조절 이득, $\widehat C_k$는 예측집합(ETA면 tick 구간), $y_k$는 관측된 실제 준비시각. 구간을 벗어나면 $\alpha_k$가 감소하여 일반적으로 더 넓은 구간을 쓰게 된다. 구현은 논문의 경계 처리와 관측 순서 가정을 확인해야 한다. 단순식만 사용하여 임의 clipping 후 원 증명과 같은 보장을 주장하지 않는다.

우리에게 특히 중요한 한계: 장기간 평균 또는 국소 구간에서의 미포함률 관리와 개별 공장·공급사·차량에 조건화한 확률적 보장은 다르다. 실제 도착이 H 이후인 화물은 해당 시점에 결과를 모르므로 그 ETA를 성공으로 간주하지 않는다. ACI는 관측이 순서대로 확정되는 가정과 달리 여러 예측의 실제 결과가 뒤늦게·역순으로 들어오는 TAKT에서 그대로 동일 보장을 갖지 않는다. 원 논문에 지연 피드백까지 포함한 TAKT용 정리: **not found**. 초기에는 완결된 예측 코호트를 별도 검증하고 갱신 시점의 편향을 계측한다.

### 6.2 점예측을 정책의 실제 실행 조건으로 쓰지 않는다(제안)

예측 대상을 (a) 도크 도착, (b) 검사 및 하역 이후 소비 가능, (c) 차량의 모든 필수품 준비, 세 가지로 나눈다. $\widehat q_{v,1-\epsilon}(t)$는 t 시점에서 예상한 차량 준비시간의 상위 분위수[tick]. $d_v^{use}$는 원래 예정 소비시각[tick]. 다음 위험 점수를 제안한다.

$$
s_v(t)=d_v^{use}-\widehat q_{v,1-\epsilon}(t),\qquad
e_v(t)=\widehat P(R_v>d_v^{use}\mid\mathcal F_t).
$$

$s_v$가 음수이면 해당 예측분포의 목표 수준에서 시간 여유가 부족하다는 뜻이다. 실제 조립 허용은 관측된 필수품 가용성으로만 판정한다. 예측으로 후보 보류 또는 긴급 운송을 준비할 수 있지만 미래에 도착할 부품을 현재 재고로 넣지 않는다. 고립 지연과 동일 트럭 지연에 대한 공동분포를 분리 검증한다.

예측 평가: 완료되어 실제가 확정된 N개의 동일한 예측 코호트에 대해

$$
\widehat{\rm cov}=\frac1N\sum_i\mathbf1[L_i\le y_i\le U_i],\quad
\overline{\rm width}=\frac1N\sum_i(U_i-L_i).
$$

$L_i,U_i,y_i$는 tick. 예정 소비시각까지 준비되는 사건의 예측 확률 $\hat p_i$, 실제 indicator $o_i$에 대한 Brier score

$$
BS=\frac1N\sum_i(\hat p_i-o_i)^2 .
$$

이는 확률예측 평가의 고전적 Brier(1950), Monthly Weather Review 78(1), 1–3의 제곱오차 정의를 해당 이진 사건에 사용한 것이다. 이 논문의 원문 자체는 이번 검색에서 별도로 대조하지 않았으므로 역사적 서지의 추가 검증은 not found; 위 BS 식 자체는 본 보고서의 명시적 제곱오차 지표로 정의한다. 예측구간에 관한 이론·응용 근거: https://papers.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://proceedings.mlr.press/v162/zaffran22a.html ; https://www.jmlr.org/beta/papers/v25/22-1218.html .

모든 예정 소비시각이 이미 지난 사건은 그 시점의 실제 준비 여부를 평가할 수 있으므로 H 이후 미도착인 경우라도 소비시각까지의 이진 예측 실패 여부는 알 수 있다. 반면 실제 도착시각의 예측구간 평가는 우측 검열된 이벤트를 그대로 확정 시각으로 사용하지 않는다. 평가 코호트 및 H에서의 검열 수를 보고한다. 한 공급사별 ETA 커버리지가 95%라는 실제 수치 및 대상 OEM의 허용 오차: **not found**. 목표 $\epsilon$은 탐색 설계값으로만 설정한다.

## 7. (c) 2021–2026 문헌의 보고 수치와 이전 범위

아래는 연구가 보고한 수치 또는 해당 표의 입력이다. 동일 지표가 아니므로 분야 사이 퍼센트를 합산하거나 자동차 비용 예측으로 사용하지 않는다. 실제 공장 SOP에 해당하는 숫자는 not found다. 출판연도는 가능하면 권호 기준, 온라인 선출판은 병기한다.

| 연구(저자·연도·학술지) | 수치/조건 | TAKT에서 쓸 수 있는 의미 | 직접 보정 금지/접근 상태 |
|---|---|---|---|
| Reiman, Wan, Wang 2022/2023, Stochastic Systems | longest lead time이 증가하는 극한에서 상대 최적성 격차 0으로 수렴하는 정리 | 소형 공동 배분과 하한 비교 | 유한 H 및 트럭 용량에 대한 유한 수치 보증 not found; 공개 본문 https://doi.org/10.1287/stsy.2022.0099 |
| Meijer et al. 2024, Stochastic Systems, Table 4–6 | N=10,50,100; 수요 변동 $\sigma_A$=0.1,0.5,0.75,1; holding h=1, backlog b=N 또는 3N, 생산변동 $\sigma=1$; 24 인스턴스. b=N에서 N=10인 경우 근사 비용 격차가 대체로 약 10%, 높은 수요변동에서는 약 15%; b=3N에서 N=10은 약 15–20%, 큰 N은 약 10% 수준이라는 논문의 요약 | 공통 수요 변동을 무시하지 않고 소형 판에서 근사 오차 시험 | 대칭 확산 정상상태/정규화 비용. 이 값은 논문 서술이며 자동차 buffer 크기/부품 수 아님. 공개 본문 https://pubsonline.informs.org/doi/10.1287/stsy.2022.0014 |
| Fang & Elhafsi 2025, IJPR | 휴리스틱 H2, H3의 최적 정책 대비 평균 손실 각각 2%, 1% | 작은 정확해와 heuristic gap을 비교할 근거 | 제한된 W 구조 및 장기 비용. 직접 본문 403, 발행사 초록 https://doi.org/10.1080/00207543.2024.2443496 |
| Wang et al. 2023/2024, INFORMS J. Applied Analytics | 복수 주문 포착 92.8% 추정, 평균 보류 20.3분(추정 연간 절감액 1,000만 USD 초과) | 기다림 자체를 비용과 함께 측정 | 온라인 식료품의 선택적 합포장 사례 추정치, 자동차 대기 한계나 실현 절감액 아님. 초록 https://doi.org/10.1287/inte.2022.0068 |
| Vié et al. 2022, Journal of Scheduling | 149 익명화 인스턴스(48/68/33 군), 3시간 창. FCFS 대비 평균 지연 약 50%, 연료비 약 10% 감소, 항공편당 평균 위치 변경 0.5회. 동적 모형 중앙 지연은 TSGR 73초 미만 대 FCFS 250초 초과 수준; 최대 지연 KPI에서는 FCFS가 더 좋다고 본문 서술 | 재계획과 일부 장기 지연의 분포를 같이 측정 | 활주로 분리시간·연료비 모델·항공편 지연 단위, 우리 공장 정시율로 전환 금지. 공개 본문 §6 https://link.springer.com/article/10.1007/s10951-022-00730-0 |
| Grumbach et al. 2022/2024, J. Intelligent Manufacturing | DRL의 전통 메타휴리스틱 대비 약 98% 결과 품질, 약 2% 시간(논문 초록 표현) | 같은 시간 예산에서 후보 생성과 평가를 분리 | 해당 flow-shop 모형, 버퍼 상한 없음, 학습 시간 포함한 TAKT 추론 이득 not found. https://doi.org/10.1007/s10845-022-02069-x |
| Zhang et al. 2025, Advanced Engineering Informatics | 발행사 발췌: 216 척 수출선에서 40ft 컨테이너 운영기록 280,542건을 선택하여 학습 연구. 데이터 파일은 12 취출기간의 확률 벡터 | 부품별 주변확률과 공동 시나리오 생성의 검증 입력 | 40ft 스택 기반; MCTS의 최종 절감률/실행시간 전체 표 미열람으로 not found. https://doi.org/10.1016/j.aei.2025.103112 ; https://data.mendeley.com/datasets/3j52cjrm52/3 |
| Ikuma et al. 2025, J. Japan Industrial Management Association | 선박 도착 불확실성의 합성 데이터에서 CVaR 모형을 평가. 정확한 개선률 not found | 재배치 비용의 꼬리 위험 평가 | 발행사 초록 확인; 자동차 $\alpha$나 재취급 단가 전용 불가. https://doi.org/10.11221/jima.75.172 |
| Tang et al. 2026, Scientific Reports | 100 독립 반복 비교; MAPPO 전체 종점 정시율 약 91.6%, 중요 열차 100%; 종점 정시의 허용 범위 ±8분. 총 네트워크 지연 120.5±10.2분 대 PPO 180.3±15.7분(본문의 평균 및 표준편차) | 분산된 의사결정의 전역 영향 비교와 반복 결과 보고 | 중국 상하이–쿤밍 고속철 교란 시뮬레이션, ±8분 기준은 TAKT의 엄격한 due-date OTIF와 다름. https://www.nature.com/articles/s41598-026-50132-x |

**수치 전용 불가 목록:** 대상 BMW/Škoda/Toyota/Hyundai 공장의 실제 차량별 hold 확률, 순번 허용변위, 후장착 승인 품목, 재취급 소요시간, EDI 변경 허용시간, 공급사 공통품 재할당 조건, 버퍼 비용, 지연 결합분포, AI 예측 성능, 재계획 실제 운영 주기: **not found**. 그 수치를 추정하여 채우지 않는다. 기존 Q125의 일반 조사에서 확인한 자동차 사례 수치를 반복하지 않는다.

## 8. (d) 공개 자료·코드·벤치마크 — 기존 Q125와 겹치지 않는 것

| 자료 / 버전 | 검증 가능한 기능 | 이용조건 / 접근 한계 | URL |
|---|---|---|---|
| Zhang, Probabilistic Container Relocation Problem, Mendeley Data V3, 2024-09-10 | 실제 운영으로부터 유도한 RPM 12기간, 계산 인스턴스; 취출 불확실성/스택 접근 알고리즘 시험 | CC BY 4.0. 공개 목록 확인; 개별 파일 다운로드·실행은 하지 않음. 저자가 코드 공개 예정이라고 표시하나 공개된 최종 구현과 라이선스는 not found | https://data.mendeley.com/datasets/3j52cjrm52/3 ; https://doi.org/10.17632/3j52cjrm52.3 |
| Vié & Zufferey, Real Instances for Aircraft Landing Planning V2, 2021-02-22 | 149 EUROCONTROL 익명화 인스턴스. 분리시간 제약을 갖는 순서 계획의 외부 대조 | CC BY-NC 3.0으로 표시. 상업적 제품 배포용 데이터로 간주 금지; 연구용 검토 후 필요한 권리 확보. V2 명시, 파일 다운로드 미검증 | https://data.mendeley.com/datasets/rcdvm6y7sm/2 ; https://doi.org/10.17632/rcdvm6y7sm.2 |
| Flatland Framework, 2021 챌린지 및 ECML 2026 Challenge | 격자 철도, 경로 경합, 열차 고장, 분산 정책과 OR 비교 | GitHub MIT 표시; 환경 코드와 대회 인스턴스의 별도 조건 확인 필요. 설치 및 점수 재현은 수행하지 않음 | https://github.com/flatland-association/flatland-rl ; https://flatland-association.github.io/flatland-book/intro.html ; https://competition.flatland.cloud/suites/6240c685-0fb4-481e-9404-47a570632227 |
| Gibbs & Candès 2024 논문의 DtACI 코드 | 예측구간 갱신과 step-size 적응 비교의 참고 | 저자 논문 페이지에 공식 코드 링크 확인. 이 조사에서는 코드 전체/재사용 라이선스 확인하지 않아 license not found; 자동 통합 금지 | https://www.jmlr.org/beta/papers/v25/22-1218.html ; https://github.com/isgibbs/DtACI |
| RFC 9000(2021), RFC 4737(2006) | 스트림 단위 독립성 및 순서 어긋남 지표의 규격 기반 단위시험 설계 | IETF 공개 규격; 소프트웨어 라이선스나 OEM 인증 데이터 아님 | https://www.rfc-editor.org/rfc/rfc9000.html ; https://www.rfc-editor.org/rfc/rfc4737.html |
| Meijer et al. 2024, Reiman et al. 2022/2023의 공개 원문 | 정상상태 모형 및 표·소형 문제의 참조값 | 논문 본문 접근 가능; 실행 가능한 저자 코드/원시 하이테크 제조 데이터의 재사용 조건은 not found | https://pubsonline.informs.org/doi/10.1287/stsy.2022.0014 ; https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 |

CC BY 4.0 권리 요약 https://creativecommons.org/licenses/by/4.0/ ; CC BY-NC 3.0 권리 요약 https://creativecommons.org/licenses/by-nc/3.0/ . 상업적·비상업적 구분은 실제 이용 목적 및 권리자 조건에 따라 확인한다. 공개 논문 읽기 가능 여부와 데이터·코드 상업적 재사용 권한은 별개다.

재사용 순서: (1) 저작권 제약이 없는 자체 합성 인스턴스로 부품 할당/차단 그래프 검증, (2) 허용된 항만 데이터로 접근성/불확실성 알고리즘의 별도 외부 검증, (3) Flatland에서 충돌·재계획의 정책 검증 방식 참조, (4) 허용 조건에서 항공 슬롯 벤치마크로 평균과 최대 지연의 절충을 검증. 어느 단계도 자동차 수요·부품·OEM 계약 실측을 대체하지 않는다. 실제 차량 단위 JIS 호출·입고·재정렬·누락품 로그 공개 벤치마크: **not found**.

## 9. (e) TAKT 재현 실험: 기존 일반 보고서의 시험을 넘어서는 네 가지 반증

### 9.1 연구 계약 및 목표

기존 일반 Q125의 골든 테스트 및 P0/P1 계측·구조 도입은 선행 조건이다. 여기서는 추가적인 정책 간 효과만 분리한다. 가장 중요한 신규 가설은 "부품 독립화로 생긴 유연성을 조립·물리·승인 제약을 보존하면서 실제 가치로 전환할 수 있는가"다. 범용 재고에 대한 공유품 할당과 전용 JIS 부품을 구분한 상태를 이미 지원한다고 가정하는 실험 설계이며 현 엔진 코드의 기능이 확인된 것은 아니다. 내부 브리프에 따라 합산 재고 상태에서는 먼저 예약·접근성 모델이 필요하다.

정책의 공통 비용: 기존 운송/보유/정지 비용, 원래 납기 유지, 실제 발생한 재취급 및 승인된 변경에 따른 처리 비용을 같은 정의로 기록한다. 기존 장부를 임의 수정하지 않는다. 종료 시에만 지각비를 기록하는 장부의 유한 기간 왜곡을 아래의 보조 평가로 분리한다.

$D_H=\{i:0\le d_i\le H\}$, 즉 원래 납기가 판 내에 도래하는 작지 집합, $C_i$는 실제 작지 완료 tick(열린 주문은 $\infty$), $q_i$는 작지 수량, $c_i$는 단위 지각비[비용/(개·tick)].

$$
J_{\rm late,accr}(H)=\sum_{i\in D_H}q_i c_i [\min(C_i,H)-d_i]^+.
$$

$$
OTIF_H=\frac{\sum_{i\in D_H}\mathbf1[C_i\le d_i]}{|D_H|}.
$$

분모 0일 때 NA. 경과 지각비는 H까지 이미 발생한 작지 지각의 보조 지표이지 미래 최종 지각 비용의 완전한 예측이 아니다. 모든 팔에 동일한 외생 주문·원래 납기를 둔다. 물류 주문과 차량 주문이 다른 코호트라면 각각의 분모로 별도 보고한다. H 이후 새로운 수요 도입 여부를 고정한 drain test도 별도 실행해 회복시간과 잔여 비용을 보조 확인하되 본 판의 H 장부에 몰래 합치지 않는다. 이 정의는 내부 제공 장부와 본 보고서의 제안으로 외부 OEM 규칙이 아니다.

### 9.2 추가 골든 테스트 A: 공급 스트림 차단/공통 트럭 예외

합성 시험 A1: 채널 X의 랙 x1은 t=0에 호출되지만 t=6에 준비된다. 독립 채널 Y의 랙 y1은 t=0에 준비되어 있으며 그 차량의 조립을 위한 다른 모든 부품도 이미 목적지에 있다. 각 채널의 독립 트럭·도크를 갖고, y1의 이동 소요 1 tick, 비용은 모든 팔 동일. H=10. y1의 원래 소비예정 t=2. 원래 트럭 전체를 hold하는 잘못된 실험 팔 GL에서는 t=6 출발, t=7 입고; 독립 팔 IL에서는 t=0 출발, t=1 입고. y1의 정책 HOL 차단은 GL에서 6화물-틱, IL에서 0이다. 단 y1의 차량이 실제로 해당 시각에 생산 가능한지 라인 상태를 별도 확인한다. 전체 공급 차단이 다른 독립품까지 확대되면 실패.

A2: 같은 출하 승인 조건, 동일 봉인 랙으로 x1과 y1의 물리 분리 불가, 랙 전체 준비가 t=6, 분리 승인이 false. IL도 t=6 이전에 실물을 출하할 수 없다. 실행 가능 집합에 없는 분리 배송을 만들거나 x1을 생성하면 즉시 실패. 제어 메시지와 물리 객체의 독립성은 다르다는 반례다. A1/A2의 입력 및 기대는 합성 설계. 근거 RFC 9000 https://www.rfc-editor.org/rfc/rfc9000.html .

### 9.3 추가 골든 테스트 B: 공유 구성품 배분과 완성 세트의 한계가치

합성 시험 B1: t=0, 재고 공유품 G=1개, 전용품 A=0, B=1. 차량 v1은 G+A 필요, 원래 납기가 빠르며 A는 t=8에 도착. 차량 v2는 G+B 필요, 지금 두 부품이 준비 가능. 두 차량 모두 물리 접근 및 승인 OK. G의 다음 보충은 t=9. 생산시간 1 tick, H=6. 선착순 예약이 G를 v1에 비가역적으로 배정하면 H까지 0대 시작. 공동 할당 팔은 t=0에 v2의 완전 세트에 G를 배정하여 t=1 완료. 원래 차량별 납기는 v1=2, v2=4로 고정, OTIF 0/2 대 1/2. 비용 우위는 단가와 후속 회복에 의존하므로 이 시험에서는 완료 대수와 배분 적법성만 확인한다.

B2: G=1을 v1 전용으로 계약/품질 표시하고 재할당 승인 false로 변경한다. v2 투입은 불가하고 두 팔 모두 H까지 완료 0. 차량 전용품을 공용화하여 성공하면 실패.

B3: v1에 A가 t=1에 들어오며 v2가 G+B를 확보해도 원순서 동결 상태에서 v2의 선행 투입은 불가하다. 공동 할당 팔은 OEM 결정과 함께 유효한 집합만 최적화한다. 위 상황에서 v1을 잠그는 것이 물류 전역의 G 출하 금지로 번지지 않아야 한다. 모형은 공정 순서와 재고 정책을 구별한다. 근거 ATO: https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1080/00207543.2024.2443496 ; https://doi.org/10.1287/opre.2021.0281 .

B4(작은 정확해): 3개 후보 차량에 공용/전용품, 1~2개 시나리오의 보충 지연, 유효한 예약 제약을 열거하여 feasible allocation을 완전 탐색한다. heuristic의 실행 가능성 오류=0 요구. 목표의 exact gap은 $100(J_{\mathrm{heur}}-J^*)/J^*$[%]로 정의($J^*>0$인 비용 최소화; 0이면 절대 gap). 최대화 모형이면 부호를 바꿔 $100(V^*-V_{\mathrm{heur}})/V^*$로 기록($V^*>0$). 음의 gap은 목적 정의/열거 오류를 조사한다. 작은 exact gap이 전체 판 성능을 보장하지 않는다.

### 9.4 추가 골든 테스트 C: 물리 재취급과 순서 변경의 차이

합성 시험 C1: 랙에 A,B,C 순서로 세 물체가 있고 전면에서만 접근 가능한 직렬 FIFO 구역, B 부품을 먼저 요구한다. A를 1회 임시 위치로 옮겨야 B가 accessible. 임시 위치 0이고 A는 해당 차량의 결품 때문에 현재 소비 불가하면 B 취출 불가. A의 외부 배송 완료로 B가 자동 접근 가능해졌다고 계산하면 실패.

C2: 임시 위치 1, 재배치 및 B 취출 각각 1 tick, 장비 1개. t=0에 A를 이동(0→1)하고 B를 취출(1→2), t=2에 B 사용 가능. 재취급 1회; B의 정상 취출은 추가 재취급 횟수에 미포함. 실제 랙 복귀 조건이 A의 재삽입을 요구하면 추가 이동 비용을 이후에 부과. 동일 nominal 용량 random-access 구역에서는 B를 t=0→1에 직접 취출할 수 있다. 두 경우의 접근 가능성과 소요시간이 같다면 모형의 구조 오류를 조사한다. 근거 https://doi.org/10.1016/j.aei.2025.103112 .

C3(계획 진동): 아직 실행되지 않은 3대 원순서 A,B,C가 있고 모든 차량은 동일 비교 코호트다. 승인된 버전 v0=[A,B,C], v1=[B,A,C], v2=[A,B,C]. 최종 순번 편차는 0이나 $N_{\rm rev}=4$, $N_{\rm move}=4$이다. 실제 랙을 옮기지 않았다면 $M_{\rm extra}=0$일 수 있다. EDI 변경 횟수와 물리 재취급 횟수를 같은 수로 기록하는 구현은 실패. 근거 계획 안정성 https://doi.org/10.1007/s10845-022-02069-x ; https://doi.org/10.1007/s10951-022-00730-0 .

### 9.5 추가 골든 테스트 D: 예측 오류와 공동 지연

합성 시험 D1: 부품 X,Y가 각각 0.1의 늦을 확률을 갖는 100개 동등 가중 시나리오를 준비한다. 독립 구성에서는 둘 다 늦음 1, X만 9, Y만 9, 둘 다 정시 81. 같은 트럭의 완전 상관 구성에서는 둘 다 늦음 10, 둘 다 정시 90. 각 개별 정시율은 동일 90%이나 세트 정시율은 81%, 90%로 다르다. 시뮬레이션 정책의 평가 입력이 둘을 구별하지 못하면 실패. (단순 예시에서 완전 상관이 위험을 감소시킨다는 것이 모든 네트워크 효과에 적용되는 것은 아니다.)

D2: t=0에 예측 상한 ETA=2, 실제 하역·품질 승인 완료 t=5. t=2에 차량 투입 불가. t=2까지의 '준비 가능' 예측 실패를 기록하되, 실제 사용 가능시각 예측의 오차는 t=5의 관측에서 확인한다. 미래 실제 시간을 알고 있다는 듯 t=0의 선택을 변경하면 미래정보 누출로 실패.

D3: H=10, 차량 원납기 2, 아직 준비 안 됨. 도착 예상 11이라도 실제 시각은 검열 상태로 남긴다. 원래 소비시각까지 준비 예측의 실패는 확정 가능하지만 최종 도착 예측의 성공 여부는 확정하지 못한다. H까지의 경과 지각비 8q_ic_i는 기록. 종료하지 않은 주문이 0 지각비를 갖는 기존 장부만으로 팔을 채택하지 않는다. 근거 fork-join https://doi.org/10.1287/stsy.2022.0014 ; adaptive inference https://www.jmlr.org/beta/papers/v25/22-1218.html ; 내부 프로젝트 장부.

### 9.6 정책 팔: 같은 구조에서 무엇이 실제로 개선되는지 분리

| 팔 | 추가 변경(공통 JIS 예약·접근성·승인·하드 제약은 동일) | 비교 목적 |
|---|---|---|
| C0 | 현재 활성 배차/순서 정책을 JIS 모델에 동일 적용. 순서 변경 권한이 없으면 strict | 봉인 대조; 원래 비JIS 판과 공통 입력에서 회귀 확인 |
| C1 | 독립 채널 정책 + 승인 가능한 경우만 선두 차단 해소; 기존 배차 규칙 유지 | HOL 차단의 효과 |
| C2 | C1 + 현재 시점의 공유품 완성 세트 할당, 소형 exact 또는 단순 정수계획 | 부분품 가치와 세트 가치의 차이 |
| C3 | C2 + 유한 물리 버퍼·rolling horizon. 점 ETA, 계획 변경 및 보류 한계 계측 | 제약을 지킨 순서 복구 |
| C4 | C3과 동일 후보, 동일 시간 예산 + 공동 지연 시나리오와 ETA 보정 및 꼬리손실 | 점예측 대비 불확실성 효과 |
| C5 | C4와 같은 실행가능 행동 중 학습기/제한 MCTS가 후보 순위를 제안. 검증 실패·timeout은 C3/C4의 승인된 fallback | 모델 학습이 추가 비용을 정당화하는가 |
| O | 소형 창의 완전 열거·미래 시나리오를 아는 clairvoyant 하한은 따로 계산 | 상한/하한 참조, 실행 가능한 정책의 성능으로 비교 금지 |

C1의 비교는 실제로 채널 독립성이 있을 때만 유효하다. C2의 배분 시 공용품 이외의 물량·기존 계약상 예약은 고정한다. C3에서 현재 물리 버퍼 구조가 없는 경우 모든 팔에 동일 구조를 먼저 도입한다(행동 효과와 구조 효과 분리). C4와 C5의 비용 가중치·제약·예측 입력 시점·결정 시간 제한을 고정한다. 후보 평가에 사용한 내부 예측 샘플과 실제 seed 사건표는 분리한다.

rolling horizon의 제안 계산법:

$$
\hat V_t(a)=\sum_{\omega\in\Omega_t}p_\omega
\left[\hat J_{t:t+W}(a,\omega)+\hat \Phi_{t+W}(a,\omega)\right],
\quad
\Delta_t(a)=\hat V_t(a^{hold})-\hat V_t(a).
$$

$\hat J$는 해당 창의 추가 비용, $\hat\Phi$는 창 끝 백로그·미완료·예약 처리와 물류 복귀의 보조 가치[비용], $\Omega_t$는 조건부 미래 시나리오, $\Delta_t$는 동일 시나리오에서 hold 대비 예상 비용 이득[비용]. 현재 장부의 cost를 이중 계산하지 않는다. $\hat\Phi$는 사후 정답을 넣는 항이 아니라 사전 정의한 경과 지각 또는 잔여 의무 추정이다. 서로 영향을 주는 부품 묶음을 후보에 포함한다. 같은 시간 예산 내에 feasible incumbent만 실행하고 최적성을 보장하지 못하는 경우 gap과 종료 이유를 기록한다. 근거 ATO 및 재계획 연구: https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1007/s10951-022-00730-0 ; https://doi.org/10.1016/j.trc.2021.103080 ; https://doi.org/10.1016/j.aei.2025.103112 .

### 9.7 훈련·홀드아웃 및 스트레스 설계

아래 숫자는 **합성 실험 설계값**이며 현장 통계 추정이 아니다. 기존 Q125가 Leipzig/Regensburg 개발, Spartanburg 홀드아웃을 제안한 것을 알고 있으므로 이번 추가 연구의 별도 검증군은 Mikawa로 지정한다. 이미 Mikawa가 개발/튜닝에 쓰였다면 진정한 홀드아웃이 아니며 not found 상태로 기록하고 새로 봉인한 네트워크·교란 조합을 만든다. 모든 지리 모사판은 실제 OEM 독립 검증 데이터가 아니다.

- 개발군: EU-LEIPZIG에서 C0~C5 비교, 공통 난수 입력으로 15개 seed(예시 31001–31015). 후보 선택에는 개발군만 사용.
- 검증군: Mikawa 모사판, 독립 seed 32001–32030 예시. 학습/하이퍼파라미터 및 임계값 고정 후 C0와 단일 선택 후보 비교. 이미 쓴 seed이면 봉인 전에 신규 범위 선택.
- 외삽 스트레스: 동일 seed라도 지연을 독립/공통 공급사/동일 트럭/도크 경합으로 분리하고, 지연이 짧거나 H 직전 발생하는 케이스를 포함.
- 30초 tick. 예시 예측 창 W=20,120,480 tick(10분,1시간,4시간), 재계획 후보 평가 예산 0.1,1,5초 wall-clock(실험용; 공장 takt나 OEM 보장 아님), 동결 K=0 대 K=1,3,10 순번, 차량 임시 위치 B=0,1,4,10, 실제 서비스시간 1,4,10 tick. 평가 효율을 위해 작은 부분요인 실험으로 시작하고 개발 종료 후 후보 하나 및 창/상한을 고정한다.
- 초기 준비품의 비율, 공유품/전용품 구분, 상관 지연, 원래 슬롯 변경 승인, 물리 접근 방식, 지연된 관측을 독립 조절. 미리 생성된 외생 입력의 해시를 각 팔에 동일하게 적용한다. 정책별로 추가 요청이 발생하면 실제 자원 경합은 달라지도록 하되 외생 수요/운송 변동의 결합은 유지.
- 별도 tail 스트레스: 탐색에서 위험을 평가하기 위한 시나리오 수를 200개 이상부터 검토하되, 충분성은 꼬리 샘플과 CI 안정성으로 확인한다. 홀드아웃의 30개 seed만으로 95% CVaR 개선을 확정하지 않는다. 위 표본 수들은 통계적 검정력 계산 결과가 아니며 시범 계획값이다.
- 계획 변경 승인/실물 장착 여부를 원래 due date와 분리. 원래 납기 당김/연기나 코호트 삭제로 OTIF 개선을 만들지 않는다.

출처: 내부 00-PROJECT-BRIEF.md 및 기존 Q125 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q125/webgpt.md ; 설계에 참고한 최근 연구 https://doi.org/10.1007/s10951-022-00730-0 ; https://doi.org/10.1287/stsy.2022.0014 ; https://www.jmlr.org/beta/papers/v25/22-1218.html . 수치 모두 합성 및 제안이며 기존 판정 계약의 실제 허용 상한 수치는 not found.

### 9.8 채택·무효화 기준

기존 paired comparison과 비용/OTIF 판정 계약을 변경하지 않는다. 동일 seed s에서 후보와 기준의 차이 $D_s=J_{1s}-J_{0s}$, OTIF 차이 $100(O_{1s}-O_{0s})$[percentage point]로 보고한다. 기존 계약이 상대 비용을 사용하면 양수 기준비에서 seed별 상대 차이도 계산한다. 독립 seed 짝 차이의 평균 신뢰구간을 기존 일반 Q125의 방식과 동일하게 계산한다. 조건별 세부 분석은 선택 편향을 막기 위해 사전등록한다. 별도 기여는 다음의 새 판정 항목이다.

| 가설 | 확인할 새 결과 | 무효화 또는 채택 보류 |
|---|---|---|
| 독립 물류가 효과적 | $W_{\rm HOL}$ 감소, 실제 다른 차량의 준비/정시 개선, 기존 하드 제약 0 위반 | GL과 IL의 차이가 물리 분리 불가능인데도 발생하면 구조 무효; 효과가 단지 조립 부족을 감추면 기각/보류 |
| 세트 기반 할당이 유용 | 완성 가능 차량 수 및 봉인 목표 개선; exact gap, 공유/전용 예약 보존 | 전용품 오할당·중복 소비 또는 small oracle보다 우수하다는 불가능한 결과; 동일 후보 시간에서 비용/정시 개선 없음이면 보류 |
| 재순서화가 현실적 | $M_{\rm extra}$, 점유·장비 시간, $N_{\rm rev}$, 최대 보류시간과 전체 장부 | 순간이동, 과용량, 무승인 순서 변경, 장기 미완료의 대량 발생. 평균 개선만으로 채택 금지 |
| 예측 기반 계획이 유용 | 동일 시간 예산에서 ETA 보정/폭, Brier, 세트 결품 위험, 기존/경과 장부의 짝 차이 | 미래 누출, 검열된 도착시간의 조작, 보정 불량, 독립 가정에 의한 공통 교란 오판, tail 악화에 대한 검증 부족 |
| RL/MCTS의 추가 가치 | 같은 행동·입력 제약과 결정 예산에서 단순 C4보다 경제적 개선, timeout/거절/fallback 측정 | 구조를 바꾸거나 oracle을 주고 얻은 비교, 반복 재현 실패, 최종 홀드아웃에서 기존 계약 미충족 |
| 평가가 완전함 | 원래 due-date OTIF, 열린 납기 도래 주문, 경과 지각비, 순서 변경/재취급 비용 | 기존 장부가 나아져도 열린 주문의 경과 지각이나 장기 보류가 악화되어 방향이 뒤집히면 원인 규명 전 채택 보류 |

기준 비용을 줄인다는 이유로 안전/품질/차량 정합성/운전 법규를 위반할 수 없다. 효과 신뢰구간이 사전등록된 판정 한계를 가로지르면 판단 보류이지 자동 채택 또는 동등성 증명이 아니다. 성능 향상을 위해 홀드아웃 판을 교체하지 않는다. 이 실험은 실행한 결과가 아닌 재현 가능한 명세다. 실제 적용 효과·실행시간·검정력·원본 로그 대조 결과: **not found**.

## 10. 연구 동향의 판정과 한계

| 시기 | 확인된 진전 | 우리 프로젝트에 남기는 것 |
|---|---|---|
| 2021 | RFC 9000의 독립 순서 채널, ACI, 연결 교란 철도 재계획 | 차단 범위의 구조적 분리, 정보 갱신, 동적 복구의 기준 |
| 2022 | 불확실한 항공 슬롯 재계획, ATO 다단계 정책, 시계열 적응 예측 | 순서 안정성/백로그/공유품 배분 및 ETA 보정 |
| 2023–2024 | 하이테크 동기화의 극값 분석, robust-stable scheduling, 창고 통합 및 합포장, 국소 적응 conformal | 다중 품목 위험, 계획 수정 누적량, 부분 키트 공간 |
| 2025 | 확률적 컨테이너 재배치와 CVaR, 공유/전용품 ATO 구조 | 버퍼의 접근성 그래프, 꼬리 평가, 완성 세트 우선순위 |
| 2026 | 철도 MAPPO의 특정 시뮬레이션 및 Flatland ECML 2026 환경 | 제약 검증기가 있는 후보 제안 학습과 독립 장애 시험 |

근거는 위 각 절의 해당 원 논문/표준 및 코드 페이지: https://www.rfc-editor.org/rfc/rfc9000.html ; https://papers.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://doi.org/10.1016/j.trc.2021.103080 ; https://doi.org/10.1007/s10951-022-00730-0 ; https://doi.org/10.1287/stsy.2022.0099 ; https://proceedings.mlr.press/v162/zaffran22a.html ; https://doi.org/10.1287/stsy.2022.0014 ; https://doi.org/10.1007/s10845-022-02069-x ; https://doi.org/10.1016/j.ejor.2024.02.042 ; https://doi.org/10.1287/inte.2022.0068 ; https://www.jmlr.org/beta/papers/v25/22-1218.html ; https://doi.org/10.1016/j.aei.2025.103112 ; https://doi.org/10.11221/jima.75.172 ; https://doi.org/10.1287/opre.2021.0281 ; https://www.nature.com/articles/s41598-026-50132-x ; https://github.com/flatland-association/flatland-rl . 이 표는 선택한 문헌에 대한 추세이며 분야 전체의 연구량 증가나 최초 발견 주장이 아니다.

구분해야 할 논쟁/조건: (i) 독립 채널은 조건부로 차단을 줄일 수 있으나 공유 자원 경합은 남는다. (ii) 공용품 우선순위의 최적성은 ATO의 제한된 구조·목적·극한 가정 안에서 성립하며, 여러 제품의 일반화는 조건부다. (iii) 평균 지연 최소화와 최대 지연 최소화는 동일 목적이 아니며 항공 연구의 결과에서 실제 절충이 관찰된다. (iv) RL의 낮은 추론 비용 및 모형 내 이점은 현장 검증을 대신하지 않는다. (v) 적응적 예측 커버리지 결과는 특정 JIS 차량별 실물 준비 보장이 아니다. 근거: https://www.rfc-editor.org/rfc/rfc9000.html ; https://doi.org/10.1287/opre.2021.0281 ; https://doi.org/10.1007/s10951-022-00730-0 ; https://doi.org/10.1007/s10845-022-02069-x ; https://www.jmlr.org/beta/papers/v25/22-1218.html .

**조사 한계와 연구자 선택:** 일부 ScienceDirect/Taylor & Francis 논문의 원문 직접 열기 실패로 공개 초록/발행사 검색 발췌만 사용했다. VDA 4986 ZIP 전문, OEM 내부 예외 SOP, 실제 JIS 지연 분포·재취급 시간·비용, 적격품 목록, 코드 및 데이터의 완전한 실행 검증은 not found. 자료의 라이선스 표시는 공개 페이지에서 확인한 범위이며 개별 파일에 대한 권리 검증은 하지 않았다. 통신·항공·항만·하이테크 연구의 연결, 위험 목적과 순서 안정성 지표, 실험 레버·seed·홀드아웃의 선택은 본 보고서의 이전 가설이자 연구자 제안이다. 본문은 시뮬레이터 실제 소스의 변경이나 실행 결과가 아니다.

## 11. 이 관점이 바꾸는 것 → 출처(최종 권고)

| TAKT에 추가할 변경 | 지지 출처 |
|---|---|
| 물류 채널 차단과 차량 조립 AND gate를 분리하고 HOL 차단을 계측 | https://www.rfc-editor.org/rfc/rfc9000.html ; https://www.rfc-editor.org/rfc/rfc4737.html |
| 공유/전용품을 분리하고 공동 완성 세트 한계가치 및 소형 exact allocation 사용 | https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1080/00207543.2024.2443496 ; https://doi.org/10.1287/opre.2021.0281 |
| 개별 부품 정시율을 곱하거나 평균하기 전에 공동 준비 위험과 공통 트럭 지연을 검증 | https://doi.org/10.1287/stsy.2022.0014 |
| 버퍼 차단 그래프·부분 키트 점유·추가 재취급 및 시간/장비 비용 도입 | https://doi.org/10.1016/j.aei.2025.103112 ; https://doi.org/10.1016/j.ejor.2024.02.042 ; https://data.mendeley.com/datasets/3j52cjrm52/3 |
| 순번 변경의 누적 수정량과 최대 보류를 함께 제한하고 갱신 정보만으로 rolling horizon 적용 | https://doi.org/10.1007/s10951-022-00730-0 ; https://doi.org/10.1016/j.trc.2021.103080 ; https://doi.org/10.1007/s10845-022-02069-x ; https://doi.org/10.1016/j.compchemeng.2024.108700 |
| ETA 구간 보정 및 조건부 공동 시나리오, CVaR 꼬리 보조 평가 | https://papers.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://www.jmlr.org/beta/papers/v25/22-1218.html ; https://doi.org/10.11221/jima.75.172 ; https://doi.org/10.21314/jor.2000.038 |
| RL은 하드 제약 검사 뒤의 후보 선택에만 시험, 같은 시간 예산 및 외부 벤치마크 사용 | https://www.nature.com/articles/s41598-026-50132-x ; https://github.com/flatland-association/flatland-rl ; https://doi.org/10.1007/s10845-022-02069-x |
| 4986 호출 데이터와 OEM의 예외 승인 규칙을 구분; 다른 산업 연구로 SOP를 확정하지 않음 | https://www.seeburger.com/resources/good-to-know/edi-vda-4916-message ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 |
