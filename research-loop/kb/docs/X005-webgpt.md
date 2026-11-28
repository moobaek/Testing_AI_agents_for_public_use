---
id: X005-webgpt
question_id: X005
domain: dispatch-loading
source: webgpt
title: 배차 일괄 매칭 간격
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #5 — 혼적을 위해 출발을 미루는 문제와 달리 동시에 여러 후보를 보고 차와 배송을 짝짓는 의사결정 간격 자체의 가치를 알아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X005 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X005 연구 보고서 — 적응형 공동 배차 시점: 합적을 고정한 트럭–운송 요청 매칭

조사일: 2026-11-28. 연구 대상: TAKT 자동차 부품 조달 물류 판. 본 보고서는 일반 채팅에서 웹 검색으로 작성했으며 Deep Research를 사용하지 않았다.

## 0. 결론과 판정

**조건부 실험 채택, 운영 기본값 변경 보류.** 요청이 생길 때마다 한 대씩 배정하는 대신, 같은 시점에 알려진 가용 트럭과 이미 발행된 운송 요청(기존 투어 묶음)을 함께 배정하는 것은 타당한 후보 레버다. 다만 공동 배정 자체와 의도적인 배정 지연은 서로 다른 레버다. 먼저 추가 지연이 없는 공동 배정을 구현·검증하고, 이후 짧은 고정 창과 상태 기반 적응 창이 실제로 더 이득인지 확인한다. 합적 규칙, 정차 순서, 적재 제약, 운행·휴식 제약, 외부 수요, 기존 평가 장부는 변경하지 않는다.

차량 호출 문헌은 공급과 수요가 비슷하고 선택 가능한 연결이 늘어나는 조건에서 지연의 이득을 보여 주지만, 공급이 매우 부족하거나 넘치는 경우에는 즉시 매칭이 유리할 수 있다는 반례도 보고한다. 근거: Qin et al. (2021), Transportation Research Part C 129, 103239, §3.2, §5.2, https://doi.org/10.1016/j.trc.2021.103239 ; 저자 원문 https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning ; Bao et al. (2026), Transportation Research Part C 187, 105644, §5.3–5.4, https://www.fransoliehoek.net/docs/Bao26TRC.pdf .

프로젝트의 29대는 여객 호출 논문의 공급 비율이나 대기열 임계치와 동일한 개념이 아니다. 특히 내부 브리프의 기존 빈 복귀 제거 실험에서 가용 차량 0대인 틱 비중이 약 90%였다는 관측은 지연 배차를 조심스럽게 다루어야 할 이유다. 이것만으로 공급 부족을 확정할 수도, 모든 시점의 공동 배차가 무의미하다고 판단할 수도 없다. 실험해야 하는 것은 실제 호환 그래프와 긴급도다. 출처: 프로젝트 첨부 00-PROJECT-BRIEF.md, 2026-11-28, §Findings so far, 항목 2–4. 공개 URL: not found (프로젝트 내부 문서).

| 판정 항목 | 현재 판정 | 다음 판단 근거 |
|---|---|---|
| 동일 시점 공동 최적 배정 | 실험 후보, 우선 구현 | 동일 후보에 대한 순차 대비 할당 목적함수, 실제 장부 |
| 모든 요청에 고정 지연 부여 | 운영 채택 보류 | 1·5·15분 창의 지연 손실과 공차 감소 비교 |
| 상태에 따라 배정 시점 선택 | 조건부 실험 | 선택지 경쟁, 가까운 미래의 합법 가용 자원, 정지 위험 |
| 합적 확대·정차 순서 변경 | X005 범위 밖 | 별도 요인 실험 |
| 29대에서의 정량 효과 | not found | 기존 판 재현 및 짝지은 시드 실험 필요 |

본 문서의 판정 표시는 [확립] 수학적 성질·공식 문서·명시된 결과, [관행] 문헌에서 사용되는 방식, [조건부 실증] 특정 모델·자료에서 관측된 값, [제안] TAKT 적용안, [미확인] not found로 구분한다. 여객 데이터 수치를 자동차 물류의 실측 수치로 사용하지 않는다.

## 1. 조사 범위와 원문 확인

### 1.1 요청된 세 시드 문헌의 검증

| ID | 저자·연도·정식 학술지 | 출판 URL / 확인 경로 | 확인 범위 |
|---|---|---|---|
| S1 | Hai Yang, Xiaoran Qin, Jintao Ke, Jieping Ye (2020), Optimizing matching time interval and matching radius in on-demand ride-sourcing markets, Transportation Research Part B: Methodological 131, 84–105 | https://www.sciencedirect.com/science/article/pii/S0191261518311731 ; https://doi.org/10.1016/j.trb.2019.11.005 ; https://hub.hku.hk/handle/10722/308802 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3372349 | 출판사 직접 열기 403. 대학 서지·초록, 저자 SSRN 초록과 출판사 색인 내용 확인. SSRN PDF와 ResearchGate PDF 열기 실패. 전문의 수치표·정확한 계수: not found |
| S2 | Guoyang Qin, Qi Luo, Yafeng Yin, Jian Sun, Jieping Ye (2021), Optimizing matching time intervals for ride-hailing services using reinforcement learning, Transportation Research Part C: Emerging Technologies 129, 103239 | https://www.sciencedirect.com/science/article/pii/S0968090X21002527 ; https://doi.org/10.1016/j.trc.2021.103239 ; https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning | 출판사 직접 열기 403. 저자가 2021-06-19 올린 공개 원문의 본문·그림 설명·Table 1 확인. 정식 출판본과 페이지별 동일성은 미검증 |
| S3 | Yiman Bao, Jie Gao, Jinke He, Frans A. Oliehoek, Oded Cats (2026), A timely match for ride-hailing and ride-pooling services using a deep reinforcement learning approach, Transportation Research Part C: Emerging Technologies 187, 105644 | https://www.sciencedirect.com/science/article/pii/S0968090X26001324 ; https://doi.org/10.1016/j.trc.2026.105644 ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf ; https://resolver.tudelft.nl/uuid:be42d8b1-ccad-4fa0-81df-3ac4c9af018a | 출판사 직접 열기 403, TU Delft 서지·초록과 저자 사이트 최종 출판 PDF 확인. PDF 15–16쪽을 이미지로도 확인. 논문이 명시한 공개 코드 저장소 확인 |

검색은 PII와 제목 대조, 대학·저자 공개본 탐색, 관련 동적 배정·차량 경로·축중 제약 문헌, 공식 NYC TLC 데이터 및 오픈소스 문서 검색 순으로 진행했다. 원문에 실제 접근하지 못한 부분은 확인한 것처럼 작성하지 않는다.

### 1.2 프로젝트 기초 조건과 가정

프로젝트 내부 근거: 첨부 00-PROJECT-BRIEF.md, 2026-11-28, §What the system is, §The evaluation ledger, §Findings so far. 공개 URL: not found. 이 문서는 내부 측정 요약이며 확정된 외부 연구 결과가 아니다.

- EU-LEIPZIG 기준판은 24,780틱, 1틱=30초=0.5분이므로 206.5시간, 약 8.60일이다. 29대 조건을 본 실험의 기본 차량 수로 사용한다. 1·5·15분 창은 각각 2·10·30틱이다(프로젝트 입력과 산술 환산).
- 공장의 재고 소비 및 생산은 모든 요구 부품이 있어야 배치를 시작할 수 있는 구조다. 이미 공장에 투입된 재고에는 물리적 로트 ID가 없다. 따라서 운송 요청 ID는 운송 중의 추적 키일 뿐 생산 투입 이후 로트 계보를 보증하지 않는다.
- 비용 장부는 기존 정지 비용, 종결 시점 지각 비용, 차량 임금·연료·감가상각·마모·자본 비용, 재고 유지비, 통행료·숙박비 등 원래 구현을 사용한다. 비용 단위는 내부 cost unit(CU)으로 적으며 원화 또는 유로로 임의 변환하지 않는다.
- 외부 작지, 수요 발행, 운행시간의 외생 충격은 짝 간 같아야 한다. 내부 생산·보충 요청은 정책 결과로 달라질 수 있으므로 외부 수요와 구분한다.
- 제안하는 실험에서는 결합된 투어의 정차 순서와 포함 화물을 불변 객체로 다룬다. 묶음 생성의 기존 규칙을 동결한다. 실제 엔진의 묶음 API, 자원 ID 스키마, 기존 판정 계약의 숫자 한계, 시드 목록의 정확한 값: not found. 이 보고서에서는 구현을 수정하거나 게임 판을 실행하지 않았다.

## 2. 배정 시점, 정보와 적합성 정의

### 2.1 결정 시점(decision epoch)

[제안] t는 시뮬레이션 틱, H=24,780은 평가 종료 경계다. 결정 시점 e_k는 아직 확정되지 않은 운송을 확정할지 판단하는 순간이다. 요청 발행, 트럭 하역·휴식 완료, 트레일러 사용 가능, 기존 할당 취소 또는 무효화, 재고 위험 변경, 예약 도크 변경, 창 마감 등의 이벤트에서 판단할 수 있다. 시점은 물리 시간의 진행과 독립적인 의사결정 레버이며 물리 시뮬레이션은 계속 진행한다. 동적 경로 연구의 정보 도착 관점 참고: Victor Pillac, Michel Gendreau, Christelle Guéret, Andrés L. Medaglia (2013), A review of dynamic vehicle routing problems, European Journal of Operational Research 225(1), 1–11, https://doi.org/10.1016/j.ejor.2012.08.015 .

[관행] 두 개의 대기 풀(미매칭 요청, 가용 운전자)을 누적하고 일정 시점에 배정하는 분리는 S1·S2·S3의 연구 설정과 대응한다. S3는 배정 시점 이외 알고리즘을 같은 조건으로 두었다. 출처 https://hub.hku.hk/handle/10722/308802 ; https://doi.org/10.1016/j.trc.2021.103239 ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf (§5.1).

시뮬레이터의 같은 틱 이벤트 처리 순서는 모든 팔에서 동일하게 봉인한다. 예를 들어 엔진이 정한 순서로 외생 발행·이동 완료·하역·재고·생산·자원 상태를 갱신한 후, 하나의 관측 스냅샷을 만들고 배정한다. 현재 엔진의 처리 순서를 바꿀 필요는 없으며, 순서 자체를 바꾼 경우 별도 변경으로 기록한다.

### 2.2 적격 자원 집합과 요청 집합

정보 집합 $\mathcal F_t$는 틱 t까지 실제 공개된 상태와 사전에 이미 알려진 운행 계획·예약으로 제한한다. 미래 시드 결과, 아직 발행되지 않은 주문 및 미래 사고의 실제 발생 여부를 미리 보지 않는다.

$$
I_t=\{i: a_i\le t,\ i\ \text{eligible, known, uncommitted at }t\}
$$

$$
R_t=\{r: \rho_r\le t,\ r\ \text{released, pending, uncommitted at }t\}
$$

$$
B_t=\operatorname{Bundle}_{\rm frozen}(R_t,\mathcal F_t)
$$

| 기호·데이터 | 뜻과 단위 |
|---|---|
| i | 트랙터·운전자 및 이미 연결된 트레일러를 포함한 현재 운행 가능 자원 단위, 또는 아래 별도 자원 조합 |
| a_i | 실제 운행 가능 시각(틱); 이미 할당됐거나 법적 휴식 중이면 제외 |
| r, $\rho_r$ | 운송 요청 ID, 실제 발행 틱; 생산 작지와 구별 |
| b, $R_b$ | 기존 묶음 생성기가 만든 투어 후보와 포함 요청 ID 집합 |
| $q_r$ | 수량(부품 개수, 팔레트 수 등 기존 단위); 질량과 부피는 별도 |
| $\sigma_b$ | 정차 순서, 상하차·서비스 규칙이 고정된 투어 |
| $m_r$ | 배정 확정 틱. 단순 제안 생성은 매칭으로 세지 않음 |
| $p_r,z_r$ | 실제 최초 수거 및 최종 납품 완료 틱 |
| $d_r$ | 실제 계약/엔진의 운송 납기 또는 파생 위험 목표 틱. 생산 작지 due와 혼동 금지 |
| $W_r(t)$ | 아직 미배정인 요청의 나이, $\max(0,t-\rho_r)$ 틱 |
| $s_t$ | 재고, 생산 수요, 적법 자원, 위치, 묶음, 대기열, 도크 등의 관측 상태 |

위는 본 연구의 정의이며 외부 자료의 특정 필드명이라고 주장하지 않는다. 묶음 후보가 여러 개 중첩되면 $B_t$는 고정 생성기의 후보 목록이며, 이미 확정된 묶음의 내용은 재조합하지 않는다.

예정 복귀 차량은 현재 실제 가용 집합에는 넣지 않고 미래 공급 예측의 입력으로만 넣는다. 이미 허용된 선예약 기능이 있다면 모든 팔에서 동일하게 유지하되 예약 가능 시각을 명시한다. 트럭이 운전자 없이 이동하거나 연결 가능한 트레일러 없이 배정되는 것을 금지한다. 트레일러를 교환하는 동작은 기존 규칙이 허용할 때만 가능하다.

### 2.3 배정 적합성(compatibility)과 정차 후 재검증

[제안] $A_{ib}(t)\in\{0,1\}$는 현재 자원 i에 고정 투어 b를 맡길 수 있는가를 뜻한다. 거리뿐 아니라 물리적 적재와 시간의 실행 가능성을 모두 포함한다.

$$
A_{ib}(t)=\mathbf1[\text{available}\land\text{resource compatible}\land\text{every stop feasible}\land\text{legal schedule}]
$$

개별 정차 j 뒤 화물 상태를 실제로 갱신한다. $L_{b,j}$는 트레일러에 실린 화물의 집합(또는 요청·수량 벡터), $P_j,D_j$는 각각 해당 정차의 수거·하역분이다.

$$
L_{b,j}=(L_{b,j-1}\setminus D_j)\uplus P_j,\qquad D_j\subseteq L_{b,j-1}
$$

$$
M_j=\sum_{\ell\in L_{b,j}}m_\ell,\qquad V_j=\sum_{\ell\in L_{b,j}}v_\ell
$$

$m_\ell$은 kg, $v_\ell$은 m³, $M_j,V_j$는 각각 적재 질량·부피. 유효 적재 한계 $M^{\max}_{i},V^{\max}_{i}$는 트레일러 및 조합 제원에서 가져온다. 필요한 경우 팔레트 자리, 형상, 고정·적층, 위험물/품목 호환, 하역 접근 순서까지 기존 제약을 검사한다.

$$
0\le M_j\le M^{\max}_{i},\quad 0\le V_j\le V^{\max}_{i},\quad
W_{i,j}^{gross}=W_{\mathrm{tractor}}+W_{\mathrm{trailer}}+M_j\le W_{i,j}^{\max}
$$

질량 한계 통과만으로 축중 통과를 보장하지 않는다. 예시 정적 2지지점 모델(본 보고서의 단순 역학 유도, 실제 다축 트랙터 모델을 대체하지 않음): 지지점 간 거리 $l$ (m), 좌측 지지점 기준 각 질량 중심 $x_a$ (m), 질량 $m_a$ (kg), 중력 가속도 $g$ (m/s²), 지지 반력 $F_A,F_B$ (N).

$$
F_A+F_B=g\sum_a m_a,\qquad F_B l=g\sum_a m_a x_a,\qquad
F_A=g\sum_a m_a-F_B
$$

질량 환산 축하중은 $F_A/g,F_B/g$ (kg). 트레일러 킹핀/축군 하중을 다시 트랙터 축군으로 전달하고 조합별 한계를 확인해야 한다. 트랙터 자체 공차중량, 트레일러 자체 공차중량, 화물 질량 및 위치는 분리한다. 실제 판의 형상·축중 한계와 실측 계수: not found. 단순 모델은 테스트 예제로만 쓰고 실제 엔진 법적·물리 제약을 완화하지 않는다. 관련 실증·모델: Hanne Pollaris, Kris Braekers, An Caris, Gerrit K. Janssens, Sabine Limbourg (2016), Capacitated vehicle routing problem with sequence-based pallet loading and axle weight constraints, EURO Journal on Transportation and Logistics 5(2), 231–255, https://doi.org/10.1007/s13676-014-0064-2 ; 기관 공개본 https://orbi.uliege.be/handle/2268/172904 . 동일 저자 (2017), Networks 69(3), 304–316, https://doi.org/10.1002/net.21738 .

시간 검사: 현재 출발 가능 시각 $T_0$ (틱), $\tau_j$는 이전 지점부터 이동 소요(틱), $u_j$는 정차 서비스 소요(틱), $h_j$는 필수 휴식 및 기타 지연(틱), $[E_j,L_j]$는 기존 하드 시간창(틱). 여기서 $L_j$는 시간창의 끝이며 화물 집합 $L_{b,j}$와 다른 기호다.

$$
T_j^{arr}=T_{j-1}^{dep}+\tau_j+h_j,\quad
T_j^{start}=\max(T_j^{arr},E_j),\quad
T_j^{dep}=T_j^{start}+u_j
$$

하드 마감이 시작 시각 기준이면 $T_j^{start}\le L_j$, 종료 기준이면 $T_j^{dep}\le L_j$를 적용한다. 부드러운 납기 지각은 기존 비용/서비스 평가에 남기며 이를 임의의 불법 조건으로 만들지 않는다. 각 수거가 대응 납품보다 먼저이며 동일 요청의 중복 수거·납품 금지. 실제 도착 및 상하차 직후에도 최신 상태로 검사하고 위반이면 기존 복구 절차를 수행한다. 예측 실패, 대기 증가, 하드 제약 위반을 구분하여 계측한다.

[확립/공식] EU Regulation (EC) No 561/2006, Articles 6–8에는 일반 일일 운전 9시간(정해진 조건에서 10시간 연장), 4.5시간 운전 후 45분 휴식, 주간·2주간 운전과 일일·주간 휴식 규정이 있다. 출처: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 ; European Commission 안내 https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en . 프로젝트 브리프가 선언한 540/1080/90/1320틱은 4.5h/9h/45min/11h의 모델 값이다. 해당 숫자만으로 법규 전체 준수를 증명하지 않는다. 배정 대기나 도크 작업을 자동으로 법적 휴식으로 간주하지 않는다. 다른 국가 판에서는 기존 판의 법적 규칙을 동결하며 EU 숫자를 일괄 적용하지 않는다.

### 2.4 의도적 지연 동안 들어오는 정보와 기다림의 가격

새로운 운송 요청의 발행, 트럭의 실제 복귀/휴식 완료, 트레일러 해제, 재고·생산·도크 변화가 관측될 수 있다. 미래에 양쪽 풀의 연결이 늘어나거나 독점 자원 경쟁이 줄어들 수 있다는 것이 기다리는 정보 가치다. 반대로 요청의 여유 시간이 줄어들고, 물류 병목과 생산 중단 위험이 커진다. 여객 연구의 두 풀 누적 메커니즘과 과도한 기다림에 따른 이탈은 S1, S2에서 확인된다. https://doi.org/10.1016/j.trb.2019.11.005 ; https://doi.org/10.1016/j.trc.2021.103239 . TAKT에서는 요청 이탈을 임의로 구현하지 않고 기존 작지·운송 요청 규칙을 보존한다.

[제안] 순수 대기 진단의 요청별 누적량:

$$
W_r^m=m_r-\rho_r,\quad W_r^p=p_r-m_r,\quad W_r^{end}=z_r-\rho_r
$$

틱 단위이며 미완료 요청은 아래 §6의 우측 절단 방식으로 포함한다. 의도적인 대기와 적합 자원이 없어 어쩔 수 없이 대기하는 기간은 구분한다. 스냅샷에서 가능한 양의 매칭이 존재했으나 의도적으로 hold한 틱을 별도 기록한다.

$$
\mathcal W(t,t+\delta)=\sum_{u=t}^{t+\delta-1}\sum_{r\in R_u}c_r(u)
$$

$c_r(u)$는 요청 1건·1틱 추가 대기의 추정 비용(CU/request-tick)이며 시간·재고 위험에 따라 달라질 수 있다. 기존 장부에 새 비용으로 추가하는 것이 아니다. 같은 공장 정지 위험을 여러 요청에 모두 귀속하면 중복되므로 실제 장부에서 do-now 대비 hold의 한계 비용을 추정하거나 귀속 계수의 합을 제한한다. 기한·정지 위험의 추정 불확실성은 로그에 남긴다.

## 3. 수학적 배정 모형과 적응형 시점

### 3.1 최대 가중치 이분 매칭

[확립] 고정된 사람–작업 점수의 합을 최대화하는 고전적 할당 문제는 H. W. Kuhn (1955), The Hungarian method for the assignment problem, Naval Research Logistics Quarterly 2(1–2), 83–97에서 정식으로 제시된다. https://doi.org/10.1002/nav.3800020109 . 직사각형 문제 및 최대화 구현은 SciPy 공식 문서 https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html ; D. F. Crouse (2016), On implementing 2D rectangular assignment algorithms, IEEE Transactions on Aerospace and Electronic Systems 52(4), 1679–1696, https://doi.org/10.1109/TAES.2016.140952 .

[제안/유도] 모든 고정 묶음이 서로 겹치지 않고 차량 자원도 이미 한 조합으로 고정된 경우, $x_{ib}=1$이면 차량 i에 묶음 b를 확정한다. $w_{ib}(t)$는 양수가 이득인 동일 단위의 점수(CU 또는 기존 점수 단위)다.

$$
M(s_t)=\max_{x}\sum_{i\in I_t}\sum_{b\in B_t}w_{ib}(t)x_{ib}
$$

$$
\sum_bx_{ib}\le1\ \forall i,\qquad
\sum_ix_{ib}\le1\ \forall b,\qquad
0\le x_{ib}\le A_{ib}(t),\qquad x_{ib}\in\{0,1\}.
$$

매칭하지 않은 차량과 묶음은 다음 시점까지 남긴다. 최소화 방식에서 양의 픽업 비용만 목적에 두고 두 제약을 모두 ≤1로 두면 영벡터가 최적이라는 함정이 있다. S3의 인쇄된 식 (22)–(25)도 그 형태이므로, 실제 실험 결과가 무배정을 의미한다고 단정하지 말고 재현 구현에서 반드시 카디널리티나 미배정 비용을 명시해야 한다. 원문 식 확인: https://www.fransoliehoek.net/docs/Bao26TRC.pdf (§4.2.2, p.11).

비용 $c_{ib}$를 최소화하려면 아래처럼 미배정 선택 $y_b$와 비용 $u_b$ (CU)를 둔다.

$$
\min_{x,y}\sum_{ib}c_{ib}x_{ib}+\sum_bu_by_b,\qquad
\sum_ix_{ib}+y_b=1,\ y_b\in\{0,1\}.
$$

상수 $\sum_bu_b$를 제거하면 $w_{ib}=u_b-c_{ib}$인 최대화 문제와 같다. 최대 카디널리티 우선 후 최소 이동 비용이라는 별도 목표도 가능하지만, 긴급 요청보다 단순 매칭 수를 우선하면 프로젝트 목표와 다를 수 있으므로 실험 정의를 봉인한다. 불가능한 연결은 제거하고, 직사각형 솔버의 자동 완전 배정을 피하기 위해 차량별 dummy 열(무배정 0점)과 필요한 dummy 행을 추가한다. 솔버 선택에 따라 비호환 간선의 처리와 tie-break를 검증한다. 근거: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html ; https://developers.google.com/optimization/assignment .

### 3.2 무지연 공동 배정이 개선할 수 있는 것

[수학적 예제, 문헌 수치 아님] 같은 시점에 두 트럭 A,B와 두 묶음 X,Y가 대기하며 모든 조합이 적법하고 가중치는 다음과 같다(CU).

| | X | Y |
|---|---:|---:|
| A | 10 | 9 |
| B | 8 | 0 |

순차 greedy가 가장 큰 단일 간선 A-X를 잡으면 나머지 B-Y를 배정해도 합계 10이다. 공동 배정 A-Y + B-X는 17로 7 CU 더 크다. 추가 지연은 없다. 이득은 전체 조합 경쟁을 고려한 데서 오며 합적 개선이 아니다. 같은 스냅샷, 동일 적법 후보, 동일 가산 점수라면 greedy 해는 공동 문제의 가능해이므로 $M(s_t)\ge \sum_{(i,b)\in greedy}w_{ib}$이다. 다만 그 부등식은 현 시점의 고정 점수에만 적용된다. 시뮬레이터의 실제 장부는 미래 연쇄 생산, 도크 경쟁과 자원 재배치에 의존하기 때문에 전체 기간 절감이 보장되지 않는다.

### 3.3 중첩 묶음과 분리된 트랙터·트레일러: set packing

[제안] 기존 묶음 생성기가 겹치는 요청 집합을 반환하거나 트랙터와 트레일러가 공유 자원인 경우, 단순 이분 매칭은 중복 선택을 허용할 수 있다. 후보 열 c를 (트랙터 i, 운전자 d, 트레일러 h, 고정 묶음 b, 기존 정차 계획)으로 정의한다. 이미 허용되지 않는 새 조합을 만들지 않는다. $z_c\in\{0,1\}$, $a_{uc}=1$은 자원 u 사용, $b_{rc}=1$은 요청 r 포함, $w_c$는 후보 이득(CU).

$$
\max_{z}\sum_c w_cz_c,\qquad
\sum_ca_{uc}z_c\le1\ \forall u,\qquad
\sum_cb_{rc}z_c\le1\ \forall r.
$$

시간대별 도크 예약 등 공유 제약이 필요하면 $a_{g\theta,c}$는 후보 c가 시간 구간 $\theta$에 자원 g를 점유하는 수량, $K_{g\theta}$는 현재 예약을 제외한 용량으로 하여 $\sum_ca_{g\theta,c}z_c\le K_{g\theta}$를 추가한다. 기존 도크 규칙이 대기열이라면 이를 예약 제한으로 새로 바꾸지 말고 기존 큐에서 경쟁을 재현한다. 이는 고정 후보에 대한 집합 포장이지 새 경로 생성이나 합적 최적화가 아니다.

관련 근거: Javier Alonso-Mora, Samitha Samaranayake, Alex Wallar, Emilio Frazzoli, Daniela Rus (2017), On-demand high-capacity ride-sharing via dynamic trip-vehicle assignment, PNAS 114(3), 462–467, https://doi.org/10.1073/pnas.1611675114 ; 공식 서지 https://pubmed.ncbi.nlm.nih.gov/28049820/ ; 관련 구현의 GI/SBA/OSP 설명 https://github.com/Leot6/AMoD2 . 정수 제약 구현 참고 https://developers.google.com/optimization/assignment/assignment_teams . PNAS 본문 직접 열기는 접근 제한에 걸렸고, 이 보고서의 구체적인 set-packing 식은 자체 유도다.

### 3.4 가중치: 기존 장부와 연결하되 실험 요인을 섞지 않는다

[제안] 1단계 실험의 모든 공동 배정 팔에는 동일한 현재 순위/점수 함수 $w^{base}_{ib}$를 사용한다. 기존 점수가 가치/시간인 경우 단위는 기존 그대로 유지하고, 유효한 단조 변환도 총합 최적화에서는 결과를 바꿀 수 있으므로 변환 여부를 미리 고정한다. 실제 기존 함수가 적합하지 않다면 점수 개선을 별도 요인으로 분리한다. 기초 실험에서는 기존 우선순위·긴급 조건에 맞게 선택 가능한 점수와 무배정 정책을 정의하고 현행 재현 여부를 검사한다.

추가 대안 X005-W(명시적 별도 실험)에서 다음 장부 기반 점수를 평가할 수 있다.

$$
w^{ledger}_{ib}(t)=\widehat{\mathbb E}\big[C_{t:t+L}(hold)-C_{t:t+L}(do(i,b))\mid\mathcal F_t\big]
$$

$L$은 공통 예측 길이(틱), $C$는 기존 장부와 동일한 구성의 기간 비용(CU). 두 가지 분기의 다른 배차는 동일한 후속 정책을 사용한다. 비용 장부 전체가 아닌 정지+지각 축약 장부를 쓰면 이를 별도 점수로 명시하고 최종 판정은 전체 장부에서 한다. 예측 끝에 미종결 작지가 몰리는 문제를 별도 계측한다.

공장에 A와 B 부품이 모두 있어야 배치를 시작한다면 A만 가져온 이득과 B만 가져온 이득은 각각 작지만 둘을 가져온 이득은 클 수 있다. 따라서 $\sum w_{ib}$가 실제 공동 행동 장부 차이와 같지 않다. 반대로 여러 후보가 같은 정지를 방지한다고 독립 추정하면 중복 계상된다. 제안: 공유 재고/공장 위험이 큰 후보를 함께 평가하고, 상호작용 잔차
$\eta(X)=\widehat{\Delta C}(X)-\sum_{c\in X}\widehat{\Delta C}(\{c\})$ (CU)
를 기록한다. $\eta$가 크면 최적해의 점수 우위는 실제 경제성 우위가 아님을 명시한다. 내부 근거: 00-PROJECT-BRIEF.md §Findings so far 1, 4, 6, 공개 URL not found.

### 3.5 배정 창 최적화와 중단 조건

[확립/조건부] S2는 배정 시점과 배정 내용의 두 단계 의사결정을 분리하고, S3는 유한 기간 MDP에서 실행/보류를 학습한다. S1은 매칭 창과 픽업 반경의 상호작용을 다룬다. https://doi.org/10.1016/j.trc.2021.103239 ; https://doi.org/10.1016/j.trc.2026.105644 ; https://doi.org/10.1016/j.trb.2019.11.005 .

단순한 여객 모형의 목적을 먼저 이해한다. $\Delta$는 창(초), $W^m(\Delta),W^p(\Delta)$는 평균 매칭 대기와 매칭 후 픽업 시간(초/요청), $\alpha,\beta$는 각 시간의 단가(CU/s)이다.

$$
J(\Delta)=\alpha\mathbb E[W^m(\Delta)]+\beta\mathbb E[W^p(\Delta)]
$$

[유도] 균일한 도착 위상, 매 창에 즉시 매칭 가능한 상황, 연속 시간이라면 창 때문에 추가되는 대기 평균은 $\Delta/2$이다. 이는 균일 잔여 시간 적분 $\int_0^\Delta u\,du/\Delta$의 결과이지 실제 혼잡 대기의 예측값이 아니다. 이산 균일 틱에서 창 길이가 n틱이고 경계 도착을 즉시 처리하면 잔여 대기 0부터 n-1틱의 평균 $(n-1)/2$다. 대기열에 남는 요청과 자원 부족은 더 긴 대기를 유발할 수 있다.

연속 근사에서 $P(\Delta)=\mathbb E[W^p(\Delta)]$라 하면

$$
J'(\Delta)=\alpha/2+\beta P'(\Delta).
$$

$-\beta P'(\Delta)>\alpha/2$일 때 추가 지연의 한계 이득이 비용보다 크다. 내점 최소값에서 등호이고, 적절한 볼록성 등 조건이 있어야 충분 조건이 된다. $P(\Delta)$가 거의 줄지 않으면 0이 유리하다. 실제 물류는 픽업 시간 외에 납품·상류 생산 지연이 있으므로 아래의 장부 기반 판단이 필요하다.

[제안] 유한 기간 $t=0,\ldots,H$의 Bellman 식으로 정의한다. $s_t$는 관측 상태, $\mathcal X(s_t)$는 적법 배정 집합, $a\in\{hold\}\cup\mathcal X(s_t)$, $g_t$는 기존 장부의 틱 비용 및 그 틱의 종결 비용(CU), $V_t$는 종료까지 기대 비용(CU). 평가 장부와 일치시키려면 할인율 1, $V_H=0$으로 두며 종료 보정은 별도 분석이다.

$$
V_t(s)=\min\left\{
g_t(s,hold)+\mathbb E[V_{t+1}(S')\mid s,hold],
\ \min_{X\in\mathcal X(s)}\big(g_t(s,X)+\mathbb E[V_{t+1}(S')\mid s,X]\big)\right\}.
$$

최적 중단은 두 항을 비교하여 결정한다. 미래를 완전히 안다고 가정하지 않는다. 한 틱 더 기다릴 때의 두 행동을 공통 전망 길이 및 같은 종료 처리로 비교하는 실용적 방법:

$$
G_\delta(s)=\widehat{\mathbb E}\big[C^{now}_{t:t+L}-C^{hold_\delta}_{t:t+L}\mid\mathcal F_t\big].
$$

$C^{now}$는 지금 같은 솔버로 공동 배정한 뒤 공통 후속 정책을 적용한 비용, $C^{hold_\delta}$는 $\delta$틱 기다려 새로 관측된 정보로 동일 솔버를 적용한 비용이다. 두 비용 모두 기다리는 동안의 비용, 새 요청 서비스, 배정 이후 실행을 포함한다. $G_\delta>0$이면 기다리는 순이득이다. 실제 적용에서는 분산·예측 오차 여유 $k(s)$ (CU)를 두고 $\widehat G_\delta>k(s)$일 때만 hold한다. $k$는 개발 시드에서 정한 안전 마진으로 평가 시드에는 고정한다. 별도 대기 단가를 쓰더라도 $G_\delta$에 이미 포함된 정지 비용을 또 차감하지 않는다.

값 함수 추정을 아직 제공할 수 없다면 아래의 분리형 근사를 쓴다. 같은 공통 요청 집합, 같은 공통 전망 종료와 미배정 처리에서, $B^{joint}_\delta$는 개선된 연결로 줄어드는 실행 비용, $L^{wait}_\delta$는 출발 지연으로 추가되는 비용, $R_\delta$는 새로운 위험 또는 모델 오차 여유다. 단위 모두 CU.

$$
\operatorname{hold}\iff
\widehat B^{joint}_\delta-\widehat L^{wait}_\delta-\widehat R_\delta>0
$$

중단 시각 $\tau$는 직전 창 개시 $t_0$ 이후 아래 중 최초를 택한다.

$$
\tau=\inf\{t\ge t_0:\ t-t_0\ge D_{\max}\ \lor\ U_t=1\ \lor\ \widehat G_\delta(s_t)\le k(s_t)\ \lor\ H-t\le \delta\}
$$

$D_{\max}$는 허용 최대 창(틱), $U_t$는 긴급 또는 위험 안전장치(0/1). $\tau$는 관측 정보만으로 결정한다. 실행 가능한 배정이 없으면 강제로 불가능한 간선을 만들지 않고 다음 상태변화까지 기다린다. 양의 배정을 만들 수 있는 사건이 오면 즉시 재평가한다. 이때 대기가 의도적인지 불가피한지를 구별한다.

주의: $\mathbb E[M(s_{t+\delta})-M(s_t)]$를 그대로 정보 이득으로 쓰지 않는다. 새 요청이 늘어나면 점수 합이 단순히 증가하고, 지금 배정한 정책도 미래 새 차량을 처리할 수 있기 때문이다. 동일 평가 기간·모든 공통 수요·같은 미완료 처리의 정책 차이가 필요하다. 이 차이 추정은 프로젝트 내부 실측이 필요하며 계수의 검증된 범위는 not found.

### 3.6 적응 트리거에 사용할 관측 변수와 안전장치

[제안] 공급 부족을 단순 총 차량 수로 정의하지 않는다. 매칭 그래프에서 $\nu_t$를 양의 효용과 하드 제약을 통과한 연결의 최대 매칭 수, $N_I^+$를 하나 이상의 가능한 요청에 연결된 현재 차량 수, $N_B^+$를 하나 이상의 가능한 차량에 연결된 고정 묶음 수로 둔다. 다음 값을 기록한다.

$$
r_t={N_I^+\over\max(1,N_B^+)},\qquad
\kappa_t={\nu_t\over\max(1,|B_t|)},\qquad
\phi_t={|E_t|\over |I_t||B_t|}
$$

$E_t$는 적법 간선 집합이며 분모가 0일 때 $\phi_t$는 NA 처리한다. $r_t$는 호환 자원의 상대 수, $\kappa_t$는 요청 묶음 커버율, $\phi_t$는 호환 연결 밀도(모두 무차원)다. 중첩 묶음은 최대 매칭 대신 적법 set packing의 커버된 고유 요청 수를 추가로 사용한다. $r_t$가 1이어도 그래프가 분리되어 있거나 유일 자원 병목이 있으면 실질 균형이 아니다. 도착률 $\lambda_R,\lambda_I$는 사전 선언한 최근 관측 구간에서 각각 새 운송 요청(또는 비중첩 묶음)과 실제 가용 자원 발생 수/분으로 기록하되 같은 기준으로 비교한다. $\lambda_I$를 전체 29대로 나누어 얻은 값으로 대체하지 않는다.

| 관측 | 제안 동작 | 이유 |
|---|---|---|
| 적법 간선 없음 | 배정 불가, 자원/요청 변화 즉시 재평가 | 지연 레버와 본질적 부족 구별 |
| 요청 또는 차량이 소수이고 경쟁 연결도 없음 | 가능한 배정은 기본적으로 즉시 | 같은 조합을 기다리는 손실 |
| 호환 공급 부족, 정지/지각 위험 상승 | 즉시 양의 배정 또는 긴급 순위 우선 | 부족 시 지연 실패에 대한 S2·S3의 조건부 근거 |
| 유사한 가용 수, 경쟁 대안 및 조만간 알려질 합법 자원 존재 | 최대 창 안에서 순이득 양수일 때만 보류 | 경쟁을 풀어 공차·시간을 절약할 가능성 |
| 상류 공장 여유 소진, 고유 부품 위험, 기존 하드 시간창 위협 | 기다림 금지, 현재 합법 배정 | 생산의 보완재·선행관계 |
| 오래 대기한 요청, 창 마감, 종료 가까움 | 강제 재판정; 가용 적법 배정 실행 | 기아 방지와 말단 누락 감시 |

구체적 위험 기준: 요청 b의 가장 이른 하드 마감/재고 소진 위험 시각 $D_b^{risk}$, 현재 가장 빠른 적법 납품 ETA $\widehat z_b^{min}$, 안전 여유 $s_b=D_b^{risk}-\widehat z_b^{min}$ (틱). $s_b\le\delta$이면 보류 금지 후보로 간주한다. 도크 대기 변동까지 반영한 안전 ETA를 쓰고, 리스크 시각을 관측 자료로 추정한다. 숫자 임계값을 다른 시장에서 가져오지 않는다. 무지연 팔과 같은 하드 제약 및 우선 처리 원칙을 쓴다.

RL은 선택 사항이다. 먼저 위 규칙과 짧은 롤아웃을 검증한다. S3의 PPO, potential-based reward shaping은 재현 연구 후보이지 TAKT의 필수 도입 대상이 아니다. 상태를 집계해 Markov 성질이 깨질 수 있으며 일반화 실패를 직접 시험해야 한다. 출처: S2 §3.1, §5.2.2 https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning ; S3 https://www.fransoliehoek.net/docs/Bao26TRC.pdf .

## 4. 실증 문헌: 숫자, 조건, 반례

### 4.1 S1: 매칭 창과 반경을 함께 고려

[조건부 실증] Yang et al. (2020)은 매칭 후보 양쪽을 모으면 픽업 거리가 줄어들 수 있으나, 지나친 창 확대는 포기 요청을 늘릴 수 있다고 본다. 작은 픽업 반경도 매칭 성공 수와 충돌한다. 일정 조건에서 최적 창이 존재한다는 모델·수치 연구를 보고하였다. 출처 https://www.sciencedirect.com/science/article/pii/S0191261518311731 ; https://hub.hku.hk/handle/10722/308802 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3372349 .

정확한 논문 내 파라미터, 최적 반경·창 숫자와 해당 표 전문: not found (출판사와 공개 PDF 직접 접근 실패). 따라서 S1을 숫자 권고로 사용하지 않는다. X005는 반경 또는 이동 가능 범위를 바꾸지 않는 통제 실험이므로 S1의 반경 최적화는 별도 레버로 둔다. 현재 엔진에 거리 제한이 있다면 그대로 적용하고, 없다면 도입하지 않는다.

### 4.2 S2: Shanghai 실측 궤적 기반 실험과 균형 조건

Guoyang Qin et al. (2021), Transportation Research Part C 129, 103239. 저자 원문 §3.2, §5.1–5.2 및 Table 1: https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning ; 출판 https://doi.org/10.1016/j.trc.2021.103239 .

[조건부 실증] 2011년 3월의 일주일치 Shanghai Qiangsheng Taxi 데이터, 약 9,000대의 궤적과 운행 상태를 바탕으로 실험. 10분 warm-up 후 10분 에피소드를 설정했다. 픽업 속도 20 km/h, 매칭 대기 대 픽업 대기의 가중치 4:1을 모델 가정으로 사용한다. 역사적 택시 공급을 100%로 둔 표본 비율을 조절한 결과, 70%에서 U자 형태가 나타났으며 80% 이상과 50% 이하에서는 즉시 배정이 선호되었다. 이는 실제 트럭 가동률이나 보편적 공급/수요 임계치가 아니다. 저공급 상황의 요청 포기와 학습 정책의 다른 시간대 일반화 실패도 보고한다. 출처: 위 저자 원문 §5.1–5.2.2, Fig.10–12. 정량 표는 해당 원문의 수치를 그대로 옮겼으며 단위는 s/trip request이다.

| 정책 (Table 1, 70% 공급 조건) | 평균 매칭 대기(초/요청) | 평균 픽업 대기(초/요청) | 평균 총대기(초/요청) |
|---|---:|---:|---:|
| 즉시 | 3.01 | 675.71 | 678.72 |
| 최적 고정 창(40초) | 21.20 | 525.69 | 546.89 |
| ACER (3×2 구획) | 26.95 | 513.22 | 540.17 |

출처: https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning (Table 1, Fig.11). 산술 파생: 즉시 대비 ACER 매칭 대기 +23.94초, 픽업 대기 −162.49초, 총대기 −138.55초(−20.41%, 분모 678.72초). 최적 고정 대비 ACER 총대기는 −6.72초(약 −1.23%, 분모 546.89초). 따라서 비교 기준을 즉시로 하는지 최적 고정으로 하는지에 따라 이득 크기가 크게 달라진다.

주의: 표의 평균은 가중되지 않은 총대기다. 모델 설정의 4:1을 동일 평균에 기계적으로 적용하면 즉시 687.75, 고정 610.49, ACER 621.02(픽업 초를 기준으로 한 가중 초/요청)로, 이 계산에서는 최적 고정이 더 작다. 이는 Table 1의 평균에 대한 본 보고서의 단순 산술이지 저자의 시스템 전체 비용을 재현한 것은 아니다. Fig.11의 비용 집계, 서비스된 승객 수, 미서비스 처리 및 모집단을 구분해야 한다. 최적 고정의 총 가중 대기비용 약 371.20시간이라는 본문 표현도 확인되나 이 값을 TAKT 비용으로 전용하지 않는다. ACER가 모든 상황·목적함수에서 최적 고정보다 우월하다는 증거는 not found. 이 점이 논문 내 총대기 개선과 장부 경제성 개선을 분리할 직접 이유다.

### 4.3 S3: 2026년 적응형 타이밍, 고정 매칭 알고리즘 비교

Yiman Bao, Jie Gao, Jinke He, Frans A. Oliehoek, Oded Cats (2026), Transportation Research Part C 187, 105644. 최종 출판본(2026-03-27 온라인, 권호 2026-06) https://www.fransoliehoek.net/docs/Bao26TRC.pdf ; https://doi.org/10.1016/j.trc.2026.105644 . §5.1–5.4, Table 1–2, Fig.10–11 확인.

[조건부 실증] Manhattan의 2022년 1–3월 FHV 자료에 맞춘 시뮬레이터에서 1초 틱, 600틱 에피소드, 지역 전체 매칭을 사용했다. 실험은 매칭 실행 시 같은 알고리즘을 사용하며 시점만 달리했다. 아래 수치는 본문 Table 1, 20회 실행 평균±표준오차로, 신뢰구간이 아니다.

| ride-hailing 정책 | 픽업 대기 (s/승객) | 매칭 대기 (s/승객) | 총대기 (s/승객) |
|---|---:|---:|---:|
| First Dispatch | 300.7±1.9 | 1.7±0.4 | 302.4±1.6 |
| 고정 5초 | 276.8±1.8 | 6.8±0.3 | 283.6±1.6 |
| 고정 15초 | 252.0±1.6 | 16.7±0.3 | 268.7±1.3 |
| 고정 30초 | 245.6±1.6 | 31.1±0.3 | 276.7±1.2 |
| 고정 60초 | 235.4±1.4 | 62.5±0.3 | 298.0±1.2 |
| 대기열 Q=20 | 272.1±2.1 | 9.8±0.4 | 281.9±1.6 |
| 대기열 Q=40 | 255.1±2.1 | 14.6±0.4 | 269.7±1.4 |
| 대기열 Q=60 | 230.3±2.2 | 50.4±0.4 | 280.7±1.4 |
| 적응형 PPO | 247.2±1.6 | 15.3±0.3 | 262.5±1.5 |

원문: https://www.fransoliehoek.net/docs/Bao26TRC.pdf (p.16, Table 1). 본문 정의상 매칭 대기는 요청부터 매칭까지, 픽업 대기는 매칭 후 수거까지, 총대기는 둘의 합(승객 평균)이다. 원시 자료·각 실행의 샘플별 분모는 제공된 표에서 확인되지 않아 not found.

산술 해석:

- 즉시 대비 적응형: 픽업 −53.5초, 매칭 +13.6초, 총 −39.9초, 약 −13.19% (분모 302.4).
- 최적 고정 15초 대비 적응형: 총 −6.2초, 약 −2.31% (분모 268.7).
- 고정 15초에서 60초로 늘리면 픽업 16.6초 절감에도 매칭 대기는 45.8초 증가하여 총대기는 29.3초 증가한다. 적응형은 픽업만의 최소값을 추구하지 않는다.
- 대기열 Q=60은 Q=40보다 픽업이 24.8초 짧지만 매칭이 35.8초 길다. 단순 큐 길이 트리거도 최적을 보장하지 않는다.
- 초록의 ride-hailing 3.1% 및 pooling 20.1%는 §5.2 훈련 성능의 고정 기준 비교에도 제시된다. Table 1의 사후 비교 2.31%와는 동일한 숫자가 아니므로 섞지 않는다.

합승 실험은 합적과 혼동할 수 있어 보조 증거로만 남긴다.

| ride-pooling 정책 (Table 2 발췌) | 픽업 대기 s | 매칭 대기 s | 우회 지연 s | 총대기 s |
|---|---:|---:|---:|---:|
| First Dispatch | 416.3±1.4 | 2.0±0.6 | 190.6±2.0 | 608.8±2.1 |
| 최적 고정 20초 | 291.9±1.3 | 22.0±0.4 | 113.1±1.8 | 427.0±1.7 |
| 대기열 Q=40 | 290.3±1.4 | 18.8±0.6 | 110.7±2.0 | 419.8±1.7 |
| 적응형 PPO | 257.6±0.9 | 19.5±0.4 | 60.7±0.9 | 337.8±1.2 |

출처 https://www.fransoliehoek.net/docs/Bao26TRC.pdf (p.16, Table 2). 총대기에 우회가 포함된다. 이 표에서 최적 고정 대비 총대기 감소율은 약 20.89%(89.2/427.0)이다. 초록의 20.1%와 우회 지연 36.1%는 논문이 별도 훈련 비교에서 보고한 수치로 구분한다. X005에서 합적 구성과 정차 순서를 고정하므로 이 합승 개선율을 물류 개선 예측값으로 사용하지 않는다.

S3 Fig.10의 ride-hailing 간격 평균 13.11초, pooling 17.93초이며, ride-hailing은 주로 10–20초, 간혹 40초까지 연장된다. Fig.11과 §5.4에서는 가용 운전자가 적으면 더 짧은 창을 선택하는 경향을 관측했다. 이 결과는 TAKT의 틱 30초보다 짧은 창도 포함하므로 1분이 여객 논문에서 입증된 권고 창이라는 식의 단순 단위 변환은 금지한다. 출처: https://www.fransoliehoek.net/docs/Bao26TRC.pdf (pp.15–17).

### 4.4 보조 문헌과 근거의 강도

| 연구 | 확인한 결과 및 활용 범위 |
|---|---|
| Jintao Ke, Feng Xiao, Hai Yang, Jieping Ye (2022; online 2020), Learning to Delay in Ride-Sourcing Systems: A Multi-Agent Deep Reinforcement Learning Framework, IEEE Transactions on Knowledge and Data Engineering 34, 2280–2292 | 다중 에이전트 지연 학습의 선행 연구. 정식 서지 확인; 본 연구에서 독립적인 수치 재현은 not found. https://doi.org/10.1109/TKDE.2020.3006084 ; https://hub.hku.hk/handle/10722/321173 |
| Alonso-Mora et al. (2017), PNAS 114(3), 462–467 | 요청–투어–차량 할당 구조의 참고. 합승 자체의 개선 효과는 X005에 전용하지 않는다. https://doi.org/10.1073/pnas.1611675114 ; https://pubmed.ncbi.nlm.nih.gov/28049820/ |
| Pollaris et al. (2016), EURO Journal on Transportation and Logistics 5(2), 231–255; Pollaris et al. (2017), Networks 69(3), 304–316 | 경로와 팔레트 적재·축중 제약의 결합 모델 및 계산 실험. X005의 간선 필터를 지지하되 축중 수치나 경로 정책을 그대로 이식하지 않는다. https://orbi.uliege.be/handle/2268/172904 ; https://doi.org/10.1002/net.21738 |
| Pillac et al. (2013), European Journal of Operational Research 225(1), 1–11 | 동적 경로 문제에서 정보의 진화·품질을 분류한 리뷰. 실시간 정보 제한과 외생/내생 이벤트 구분의 배경. https://doi.org/10.1016/j.ejor.2012.08.015 |
| Paul Glasserman, David D. Yao (1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6), 884–908 | 비교 시 공통 난수의 분산 저감 조건을 분석. 시드 공유가 항상 효과적이라는 보장은 아님. https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers |

### 4.5 지연이 실패하는 경우: 확립된 논리와 적용 가설

| 실패 경로 | 근거 상태 | TAKT 관측 또는 반례 |
|---|---|---|
| 심각한 공급 부족 또는 큰 공급 과잉 | S2 특정 조건 실증, S3 상태 반응 | 가용 0대 비율, 호환 커버율, 독점 자원, 실제 공급 발생률. https://doi.org/10.1016/j.trc.2021.103239 ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf |
| 너무 긴 창 | S3 Table 1에서 실제 반례 | 총 대기 증가가 픽업 절약을 초과하는지. https://www.fransoliehoek.net/docs/Bao26TRC.pdf |
| 좁은 반경에 따른 낮은 매칭률, 기다림에 따른 포기 | S1 모델/초록 | 기존 이동·호환 제약으로 적법 간선이 적음. 요청을 인위적으로 삭제하지 않는다. https://hub.hku.hk/handle/10722/308802 |
| 단순 큐 임계값·학습 일반화 실패 | S2 §5.2.2, S3 Table 1 | 상류/조립 및 시드별 성과가 특정 구간에만 좋은지. https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf |
| 상류 필수 부품 지연이 downstream 정지로 확대 | TAKT 내부 구조에 근거한 적용 가설 | 상류 요청의 서비스율·대기 p95, 공장별 정지 및 blocked 작지 추적. 내부 브리프 00-PROJECT-BRIEF.md, 공개 URL not found |
| 트레일러·축중·정차 순서·법정 운전 제한 | 물류 모델/규정 근거, 적용은 별도 검증 | 불가능 간선 및 위반 검출; 휴식 위장 방지. https://doi.org/10.1007/s13676-014-0064-2 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |
| 종결하지 않는 것이 싸게 보이는 말단 장부 편향 | 내부 의심과 수학적 반례 | 미완료 지각 노출·차단·OTIF가 악화하면 저비용이어도 기각. 내부 브리프 00-PROJECT-BRIEF.md, 공개 URL not found |

택시 논문은 실제 자동차 공장의 연쇄 생산 비용을 검증하지 않는다. 자동차 부품 공급망 29대, 1·5·15분, 기존 합적 고정, 동일 장부의 적응형 배정 실증: not found. 결과의 방향까지 보장하는 일반 정리: not found.

## 5. 공개 데이터, 시뮬레이터, 참조 구현

### 5.1 공개 택시/FHV 자료

| 자료 / 제공자 | 접근 URL | 활용 / 한계 |
|---|---|---|
| NYC Taxi & Limousine Commission, TLC Trip Record Data | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page | Yellow/Green 승하차 시각, 존, 거리 등과 월별 Parquet. 공식 제공자는 정확·완전성을 보장하지 않는다. 일반 택시에서 실제 호출 시각은 확인 불가 |
| TLC High Volume FHV (2019년부터 별도 집계) | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://data.cityofnewyork.us/Transportation/2024-High-Volume-FHV-Trip-Data/bqxa-629f | 요청·픽업·드롭오프 시각, OD 존, 운행시간 등. 이 자료는 요청 도착 모델에 더 적합하다. 배정 확정 시각, 모든 유휴 운전자 실시간 위치, 취소·미서비스 요청 전수: not found |
| TLC High Volume FHV Data Dictionary, 2025 | https://home4.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_hvfhs.pdf | request_datetime, pickup_datetime, dropoff_datetime, PULocationID/DOLocationID. on_scene_datetime은 접근성 차량에 관한 제한이 있음을 명시. 이를 일반적인 배정 시각으로 간주하지 않는다 |
| TLC Taxi Zone lookup/shapefile | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page | 지역별 도착률 및 OD 집계; 노드 세부 위치는 별도 모델링해야 한다 |
| Shanghai Qiangsheng Taxi 연구 자료 | https://doi.org/10.1016/j.trc.2021.103239 ; https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning | S2의 기업 제공 자료. 해당 원시 궤적 공개 다운로드와 저자의 정확한 재현 데이터: not found |
| Bao et al. (2026)의 생성 자료 | https://www.fransoliehoek.net/docs/Bao26TRC.pdf | Manhattan FHV 기반 도착 생성의 참고. 논문 데이터 제공은 요청 기반. 논문이 사용한 완전한 생성·평가 입력 공개 파일: not found |

자료를 활용할 때 첫 매칭 시각 $m_r$가 없으면 observed request-to-pickup = pickup_datetime − request_datetime으로만 계산한다. 즉 이 값은 매칭 대기와 픽업 이동의 합으로, 둘을 실측 분리할 수 없다. 실제로 완료된 기록으로부터 추정한 도착은 서비스되지 않은 수요를 빠뜨릴 수 있다. 존·시간대별 완료 건수를 원시 수요 및 모든 차량 상태의 정답지로 부르지 않는다. 데이터 출처: TLC 공식 필드 https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://data.cityofnewyork.us/Transportation/2024-High-Volume-FHV-Trip-Data/bqxa-629f .

[제안] 재현 순서: Manhattan 필터와 timezone 고정 → 유효 timestamp·OD 확인 → 역사적 파일 SHA/버전 기록 → 요청률/OD 및 시간대 이동시간 보정 → 생성한 유휴 차량·가용시간에 provenance 표시 → 동일 생성 입력에서 즉시·고정·적응 정책 비교. 해당 택시 리플레이는 알고리즘의 일반적 동작 검증이고 자동차 공장 성과의 검증이 아니다.

### 5.2 오픈소스 및 직접 구현 선택

| 우선순위 | 프로젝트/문서와 구현 | 접근 URL | X005에서의 사용 |
|---|---|---|---|
| 1 | Bao 저자 저장소 (2026 논문 직접 명시), Python; 공개 트리에서 ppo.py, ppo_baseline.py, ppo_test.py, simulator.py, simulator_numpy 계열 확인 | https://github.com/baoyiman/A-Timely-Match-A-Deep-Reinforcement-Learning-Approach-for-Ride-Hailing-and-Ride-Pooling-Services ; 논문 https://www.fransoliehoek.net/docs/Bao26TRC.pdf | 시점 결정의 환경/기준 정책 구조. 개별 파일 실행·완전 재현 미검증, 재사용 허용 라이선스 명시 확인: not found. 코드 공개와 라이선스 허용은 다름 |
| 2 | AMoD2, Leot6, C++ 공개 저장소. README에 MIT, Greedy Insertion, Single-Request Batch Assignment, Optimal Schedule Pool, 재배치 정책 설명 | https://github.com/Leot6/AMoD2 | GI와 SBA 개념 비교. OSP의 합승·재배정은 X005 본실험에서 꺼야 함. 프로젝트에 설치·성능 검증하지 않음 |
| 3 | SciPy linear_sum_assignment, 공식 문서; 직사각형 최대 가중치 솔버 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html | 소규모 참조 솔버/오라클, dummy와 비호환 처리 테스트 |
| 4 | Google OR-Tools assignment, CP-SAT/MIP | https://developers.google.com/optimization/assignment ; https://developers.google.com/optimization/assignment/assignment_teams | 공유 트랙터·트레일러·요청에 대한 이진 제약 추가 및 set packing 참조 |
| 5 | Eclipse SUMO Taxi simulation, 공식 문서 | https://sumo.dlr.de/docs/Simulation/Taxi.html | 도로/이동 시점과 배차 주기를 별도 검증하는 참고. TAKT의 물리 및 법적 제약은 기존 엔진에서 유지 |
| 6 | TUM-VT FleetPy, 차량 플릿 제어·사용자 배정 시뮬레이션 공개 저장소 | https://github.com/TUM-VT/FleetPy | 더 큰 동적 차량군·컨트롤러 구조 참고. 현 프로젝트 연동 및 현재 특정 정책 성능은 not found |
| 7 | Stable Baselines, S2가 사용한 라이브러리 | https://github.com/hill-a/stable-baselines ; https://doi.org/10.1016/j.trc.2021.103239 | 연구 재현 참고. S2 자체 코드의 공개 저장소 및 데이터와 정확한 실행 설정은 not found |

공개 저장소의 README/파일 목록 확인은 실행 검증과 다르다. 본 조사에서는 라이브러리 설치, 타사 코드 복제, 실행 시간 계측, 외부 모델과 TAKT 통합을 수행하지 않았다. X005의 최소 구현은 별도 여객 시뮬레이터를 이식하기보다 현재 엔진에서 후보 그래프를 만들고 오라클과 동일한 결과를 확인하는 방식이 적절하다.

## 6. 29대 통제 실험: 고정 묶음, 동시 배정, 지연 효과 분리

### 6.1 실험 질문과 사전 등록

H1: 동일 시점의 공동 배정은 같은 후보·목표에 대한 순차 배정보다 낮지 않은 매칭 점수를 얻는다(정적 최적화 성질). H2: 실제 물류에서는 이 점수 이득이 전체 장부 절감으로 이어질 수 있다(미검증). H3: 적응형 보류는 정보 가치가 양수인 상태에서만 지연시키면 가장 좋은 고정 창 및 무지연 공동 배정보다 낫거나 적어도 기존 판정 계약을 만족할 수 있다(미검증). H4: 적응형이 상류 서비스·차단 작지·법적 준수를 악화시키지 않는다(미검증).

29대 EU-LEIPZIG에서 동일 기준판을 사용한다. 이 연구의 새 실험 제안은 29대를 전제로 하고, 기존 엔진 측정의 15쌍 규모를 최소 첫 평가 세트의 참고로 삼는다. 시드 수와 판정 마진을 현행 계약에 맞춰 실험 전 확정한다. 실제 15개 시드 목록·계약 숫자 및 표준 편차: not found. 내부 브리프 00-PROJECT-BRIEF.md, 공개 URL not found.

### 6.2 팔(arms)과 시점 정의

| 팔 | 배정 방식 | 창 (틱/분) | 무엇을 분리하는가 |
|---|---|---|---|
| P0 | 현행 사건 주도 순차 배정 | 0 추가 지연 | 봉인 기준판 |
| P1 | 사건 주도 공동 배정, 사건으로 새 적법 쌍 가능 시 동시 스냅샷 solve | 0 추가 지연 | P1−P0: 공동 최적화 자체 |
| P2 | 공동 배정, 전역 고정 창 | 2틱 / 1분 | P2−P1: 1분 배정 시점 효과 |
| P3 | 공동 배정, 전역 고정 창 | 10틱 / 5분 | P3−P1: 5분 효과 |
| P4 | 공동 배정, 전역 고정 창 | 30틱 / 15분 | P4−P1: 15분 효과 |
| P5 | 동일 공동 솔버, 적응형 trigger | 상태 의존, 0–30틱 (0–15분) 상한 | P5−P1: 지연의 순이득; P5−최선 고정: 적응의 이득 |

고정 창은 $e_k=kD$ (D=2,10,30)로 판 시작을 기준으로 맞춘다. 경계 도착의 포함 여부는 엔진 이벤트 순서에 따라 공통 정의한다. 첫 틱에 대기 풀을 먼저 처리하는지 여부도 봉인한다. 미매칭 요청과 유휴 자원은 다음 창으로 이월한다. P1은 같은 틱의 모든 관측 사건을 처리한 후 한 번 공동 배정을 수행하고 순차 배정 시점의 이벤트가 발생할 때 즉시 처리한다. 시간 분해능이 30초이므로 0초 창은 실시간 연속 계산을 뜻하지 않고 추가 의도 지연 없음이라는 정의다. P0와 P1의 같은 틱 처리 차이는 별도 로그로 확인한다.

P5의 첫 제안은 한 틱(30초) 전망 비교, 최대 30틱 보류, 위험하면 즉시 처리다. 1·5·15분 창 및 적응의 숫자는 질문과 틱 환산에서 나온 실험 레버이지 외부에서 입증한 최적값이 아니다. 고정 창과 적응의 순수 비교에서는 고정 팔에 적응형만의 특혜를 주거나 적응형이 다른 제약을 쓰지 않도록 한다. 기존 하드 제약·기존 긴급 예외는 모든 팔에서 동일하게 적용한다. 새 긴급 선배정 또는 idle cap을 도입할 경우 별도 안전장치 팔을 두고 동일 조건에서 비교한다.

추가 진단 팔(선택): 동일 창의 순차 greedy(P2g/P3g/P4g)를 넣으면 단순 대기 누적과 공동 최적화의 상호작용을 2요인으로 확인할 수 있다. P5에 미래 정보를 실제로 제공하는 oracle 팔은 오직 오프라인 상한 확인용이며 현행 정책과 같은 정보 조건의 비교로 보고하지 않는다.

### 6.3 묶음 고정이 뜻하는 것: 두 단계로 확인

1) 기전 확인, frozen replay. 시드별 기준 로그 또는 기록된 스냅샷에서 이미 알려진 고정 묶음 후보 및 정차 순서를 동일 ID로 제공한다. 스냅샷별 P0/P1의 할당 점수와 적법성, 기다려 새로 관측 가능한 정보의 효과를 비교한다. 과거 로그의 외생 발행을 미래로 미리 열어 보지 않는다. 기록된 공급·내부 요청은 원래 정책의 경로에 종속되므로 이를 강제한 리플레이가 실제 폐루프 결과를 대신하지 않는다.

2) 폐루프 실험. 묶음 생성 코드, 매개변수, 후보 생성 순서, 정차 순서 규칙 및 선택 가능 화물 조건을 봉인한다. 배정 레버가 재고·생산을 바꾸면 내생 요청과 미래 묶음의 실제 출현은 다를 수 있다. 엄격히 동일한 묶음 ID를 원하면 외생으로 미리 발행한 묶음만을 재생하는 별도 팔로 구분한다. 정책별 요청 변동을 금지하기 위해 실제 존재하지 않는 재고나 작지를 강제 생성하지 않는다. 새 묶음을 더 기다려 합치는 동작은 본 실험에 넣지 않는다. 묶음 생성기를 배정 창 끝에만 실행하면 합적까지 달라질 수 있으므로 모든 팔 동일 발행 이벤트에서 생성한다. 각 후보의 hash(request IDs, quantities, stop order, rule version)를 로그한다.

### 6.4 봉인할 항목

| 고정 변수 | 확인 절차 |
|---|---|
| 29대 트랙터/운전자/트레일러 초기 구성, 초기 위치/재고 | 동일 초기 스냅샷 hash, 동일 복원 |
| 판 지형, 거리, 교통 외생 입력, 시설/도크·생산 모형 | 동일 설정 hash, 기존 교통·큐 규칙 |
| 외부 수요·작지 및 외생 장애 | 시드별 이벤트 ID/시간/수량 hash; 이벤트별 독립 난수 스트림 |
| 합적·후보 생성·정차 순서·반경·차량 이동·빈 복귀 규칙 | 동일 버전과 설정. 빈 복귀 제거 실험과 섞지 않음 |
| 운전시간·휴식·축중·용량·하드 시간창 | 동일 검증기, 위반 원인별 카운트 |
| 목적함수 점수, 단위·tie-break·솔버 제한 | P1–P5 동일. P0 원상 보존. 점수 개편은 별도 대안 |
| 총비용 장부·OTIF 계산법 및 H | 기존 평가 그대로, 동일 종료 규칙; 보조 진단은 별도 열 |
| 시드 분할 | 개발/튜닝 시드와 봉인 평가 시드를 분리 |
| 컴퓨팅 지연 | 실제 wall-clock 시간과 모의 시간 지연을 구분. 기존에 계산 시간 모델이 있으면 동일 처리 |

공통 난수(CRN)는 결과 차이의 분산을 줄이는 데 사용되지만 상관관계 조건에 따라 이득이 달라진다. 두 결과 $X,Y$의 차이에 대해 $\mathrm{Var}(X-Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)-2\mathrm{Cov}(X,Y)$이다. 정책이 난수 호출 순서를 변경하면 동일 seed만으로 동일 외생 사건을 보장하지 못하므로 주문/도로/고장/도크 등 외생 이벤트의 독립 스트림과 이벤트 키를 점검한다. 근거: Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 .

### 6.5 평가 장부와 말단 편향 감시

[내부 조건] 평가 장부를 다음의 상징식으로 표시한다. 실제 과금 구현·기존 항목은 그대로 둔다.

$$
C^H=C_{\rm stop}+C_{\rm late,close}+C_{\rm truck}+C_{\rm inv}+C_{\rm other}
$$

$$
C_{\rm stop}=\sum_{t=0}^{H-1}\sum_p c^{stop}_{p,t} \mathbf1[\text{existing stoppage predicate}(p,t)]
$$

$p$는 공장 또는 기존 과금 단위, $c^{stop}$은 CU/틱. 수요 존재와 재료 부족으로 배치 시작 불가 등의 기존 정지 판정(라인 상태 포함)을 바꾸지 않는다. $o$는 작지, $d_o$는 납기 틱, $f_o$는 종료 틱, $q_o$는 작지 수량, $c_o^{late}$는 CU/(개·틱).

$$
C_{\rm late,close}=\sum_{o:f_o\le H}c_o^{late}q_o\max(0,f_o-d_o).
$$

실제 구현의 H 포함 여부는 봉인된 코드와 동일하게 설정한다. 원 장부의 종료한 작지 지각 비용과 달리 미종료 작지는 기존 장부에서 종결비용 0일 수 있다. 이를 바꾸지 않고 보조 지표를 기록한다.

$$
L_{\rm open}(H)=\sum_{o:\rho_o\le H,\ f_o>H\ \text{or missing}}c_o^{late}q_o\max(0,H-d_o)
$$

이는 평가 장부 수정이 아니라 종료까지 이미 발생한 미종결 지각 노출의 하한 성격을 가진 진단(CU)이다. $\rho_o$는 작지 발행 틱. 중복 계산을 피하기 위해 종료된 작지의 비용은 이 항에 넣지 않는다. 보조 대안 $C_{\rm diag}=C^H+L_{\rm open}(H)$는 명시적으로 보조/민감도 결과로만 제시한다. 기존 장부의 비용이 낮아졌더라도 미종료 지각과 blocked 작지가 증가하면 채택하지 않는다.

예제(자체 산술): 수량 10, 단가 2 CU/(개·틱), due=90, H=100. A가 f=98에서 종결하면 지각 160 CU, B가 H까지 종결하지 않으면 기존 지각비용 0이나 노출 200 CU다. 실제 B가 앞으로 더 지각할 수 있으므로 노출은 완전한 비용을 대체하지 않는다. 장부 누락 의심 근거: 내부 00-PROJECT-BRIEF.md §Findings so far 4. 공개 URL not found.

OTIF는 프로젝트 정의를 유지한다. $O_H$는 기준판 규약상 판 안에 납기가 속하는 작지 집합.

$$
OTIF={\sum_{o\in O_H}\mathbf1[f_o\ \mathrm{exists}\land f_o\le d_o]\over |O_H|}
$$

분모가 0이면 NA. 미종결 작지는 성공에 포함되지 않는다. 외부 작지 cohort와 내생 작지 cohort를 분리하고 정책별 생성 수가 다르면 공통 외부 작지 집합의 OTIF도 함께 보고한다. 외부 수요를 줄여 OTIF를 높이는 동작은 금지한다. 이는 내부 OTIF 명칭이며 외부 물류 표준의 별도 in-full 정의로 변경하지 않는다. 출처: 내부 00-PROJECT-BRIEF.md §The evaluation ledger, 공개 URL not found.

### 6.6 계측 지표·단위·분모

| 지표 | 정의 및 단위 / 분모 |
|---|---|
| 총비용 | 기존 $C^H$, CU/판 및 기준판 대비 % |
| 정지 비용/시간 | 기존 $C_{\rm stop}$ CU/판; 정지 틱 합 또는 공장별 정지 틱; 공장별 비율은 실제 수요 노출 틱을 별도 보고 |
| 지각 비용 | 기존 $C_{\rm late,close}$ CU/판, 종료 늦은 작지 수 및 종료 수와 함께 |
| 미완료 지각 | $L_{\rm open}(H)$ CU/판, 지각 미종결 작지 수·수량·나이 |
| OTIF | 위 공식, 전체 due-in-horizon 작지 분모 및 공통 외부 작지 분모, 차이 %p |
| blocked 작지 | 기존 blocked 판정의 고유 작지 ID 수 및 기존 정의에 따른 누적 틱, 신규 ID 집합과 원인; 기존 정의 불명은 not found로 남김 |
| 상류 서비스 | $\#\{\text{due upstream requests served by deadline}\}/\#\{\text{due upstream requests}\}$; 기존 납기가 없으면 발행 cohort의 기한 내 완료를 사전 정의, 정시율이라고 혼동하지 않음 |
| 상류 물량 | 출발·도착한 수량과 완료된 고유 요청 수를 공장별·품목별 분리. 전체 물량 분모 및 요청 수 분모를 혼동하지 않음 |
| 매칭 대기 | $\min(m_r,H)-\rho_r$ 틱, 미배정이면 m=H로 절단; 발행 cohort 전체 평균·p50/p95 및 미배정율. 완료 cohort 별도 표시 |
| 픽업/납품 지연 | $p_r-m_r$, $z_r-\rho_r$ 틱; 완료자 평균과 절단 포함 진단을 별도 기록 |
| 대기열 면적 | $\sum_{t=0}^{H-1}|R_t|$ request-tick, 의도 대기만의 면적도 별도 |
| 공차 이동 | 무화물 이동 km, 또는 공차 운전 틱/전체 운전 틱; 빈 복귀/수거 접근/재배치로 분해 |
| 차량 가용 | $\#\{t:|I_t|=0\}/H$, 0–1 또는 %; 전체 플릿 규모와 구분 |
| 호환성 | $\nu_t,\kappa_t,\phi_t,r_t$, 분모 0의 NA 처리, 시점별 및 시간 가중 분포 |
| 물리/법규 | 실제 및 계획상 위반 수, 고유 요청·자원 ID, 위반 유형; 하드 위반은 0 목표 |
| solver 성능 | wall-clock ms/epoch, p50/p95/p99, 타임아웃 횟수/실행 epoch 수, 간선·열 수, 목적값 및 최적성 gap |
| 매칭 이득 | 동일 후보 스냅샷 $M(s)-score(greedy)$, 점수 단위/epoch; 실제 장부 차이와 분리 |
| 대기 손실 | 공통 후속 정책의 now/hold 비용 차이, CU/epoch 및 실제 창 길이, 예측 대 실현 오차 |

대기 절단값은 생존 시간의 관측 하한이며 미완료 요청이 실제로 그때 서비스되었다는 뜻이 아니다. 완료된 요청만 평균내어 나쁜 요청을 누락하지 않는다. 수량 가중 평균을 별도로 구하면 분모는 $\sum_r q_r$이며 요청 건수 평균과 별개다. 기존 정지/차단 정의를 바꾸지 않는다. 지표 설계는 본 보고서의 제안이며 외부 여객 연구의 그대로인 지표라고 주장하지 않는다. 관련 출처: S2 https://doi.org/10.1016/j.trc.2021.103239 ; S3 https://www.fransoliehoek.net/docs/Bao26TRC.pdf ; 내부 브리프(공개 URL not found).

### 6.7 짝 비교와 반증 계약

평가 시드 s에서 기준 팔 0과 팔 a의 비용 차이 $d_s=C_{a,s}-C_{0,s}$ (CU). 음수는 개선이다. 상대 차이 $r_s=100(C_{a,s}-C_{0,s})/C_{0,s}$ (%), 분모가 0이면 NA. 평균 쌍 차이와 상대차 평균, 모든 판 합의 비율은 서로 다르므로 미리 정의한다. OTIF 차이 $o_s=100(OTIF_{a,s}-OTIF_{0,s})$ (%p).

$$
\bar d={1\over n}\sum_{s=1}^n d_s,\quad
s_d^2={1\over n-1}\sum_{s=1}^n(d_s-\bar d)^2,\quad
CI_{95}=\bar d\pm t_{n-1,0.975}{s_d\over\sqrt n}.
$$

$n$은 독립 시드 짝 수, $s_d$는 짝 차이 표준편차, t는 Student t 분위수. 15쌍을 실제 채택할 경우 자유도 14라는 산술 결과이며, 자료가 심하게 비대칭이면 paired bootstrap 또는 원시 짝 분포도 제시한다. 비교 팔과 지표가 많으므로 주요 판정 P1–P0, P5–P1, P5–사전 선정 최선 고정과 보조 탐색을 구분하고, 여러 가설을 확증하려면 사전 정의한 다중 비교 처리를 적용한다. 기준판의 확정 비용 상한, OTIF 허용 저하, 상류 서비스 허용 한계의 숫자는 not found; 임의로 기존 계약을 바꾸지 않는다. 공통 난수 방법의 근거 https://doi.org/10.1287/mnsc.38.6.884 .

[제안] 시점 선택 효과의 실제 반증은 P5와 P1의 비교가 핵심이다. 공통 상태를 복원해 다음의 세 분기를 같은 외생 입력·공통 전망으로 실행하면 효과를 분리할 수 있다.

- I: 지금 공동 배정.
- H: 같은 시점에 보인 후보/같은 실행 가능한 계획을 유지하되 δ틱 지연(지연 자체의 대조). 새 관측이 안전을 위협하면 재검사하고 불가능 사례를 별도 분류한다. 새 요청은 공통 후속 정책으로 처리한다.
- J: δ틱 후 새로 관측된 풀에서 공동 배정.

$$
L_{\delta}=C_H-C_I,\qquad B_{\delta}=C_H-C_J,\qquad
G_{\delta}=B_{\delta}-L_{\delta}=C_I-C_J.
$$

세 비용은 동일 전망 기간, 동일 기존 장부, 동일 외부 수요 기준이다. $L_\delta$는 고정 계획의 지연 손실, $B_\delta$는 지연된 시점에 재배정의 이득, $G_\delta$는 순이득(CU). 이는 기전 분해를 위한 오프라인 분기이며 H와 J에서 실행 가능한 후보가 달라져 비교 불가능한 사례는 원인과 함께 남긴다. 지역 배정의 여러 분기가 전역 생산·차량을 교란하므로 epoch별 추정값을 합산하여 전판 절감액이라고 주장하지 않는다. 전판 독립 짝 실험이 최종 판정이다.

| 결과 | 판정 |
|---|---|
| P1이 P0보다 같은 후보의 가산 점수를 낮게 얻음 | solver/후보 구성/제약/tie-break 오류 조사, 수학적 검증 실패 |
| P5−P1에서 $B_\delta\le L_\delta$가 반복되며 전판 비용도 개선되지 않음 | 지연의 경제성 가설 반증 또는 불충분, P1/현행 유지 |
| P5가 P1보다 우수하지만 최선 고정 대비 차이가 불확실 | 적응형 복잡성 정당화 미확인, 더 단순한 팔 우선 검토 |
| 상류 서비스 감소 또는 신규 blocked 작지 발생, 법적 위반 발생 | 비용이 낮아도 기각 또는 기존 판정 계약에 따른 실패; 원인별 표시 |
| 장부 비용 감소이나 $L_{\rm open}$ 증가·미완료 악화·OTIF 악화 | 말단 착시 가능성, 채택 보류/기각 |
| 짝 차이 신뢰구간이 0 또는 계약 경계를 포함 | 방향/비열등성 미확인; 단순 평균만으로 채택 금지 |
| 동일 외생 이벤트 hash 실패, 합적 규칙 변경 | 실험 무효 |
| 기존 계약 통과 + P1보다 순이득 + 상류/blocked/법규 악화 없음 | 제한적 실험 채택 후보, 다른 판에서 재검증 |

최선 고정 팔 선택은 개발 시드에서 한다. 평가 시드를 보고 가장 좋은 팔을 다시 선택하여 확증 CI로 제시하지 않는다. 사용자 요구의 반증 기준인 공동 배정 이득보다 대기 손실이 큰 경우와 상류 서비스/blocked 악화는 독립적 기각 조건이다.

## 7. 구현·테스트 계약

### 7.1 최소 구현 흐름 (의사코드, 실행 결과 아님)

    onTickOrEvent(t):
        applyExistingPhysicalAndDemandEvents()
        candidates = frozenBundleBuilder.onExistingReleaseEvents()
        snapshot = buildObservedSnapshot(t)
        graph = buildFeasibleEdges(snapshot, candidates)
        if baselineSequential:
            runUnmodifiedLegacyDispatcher()
            return
        if noFeasibleEdge(graph):
            logNoFeasibleAssignment()
            return
        if epochDueOrAdaptiveTrigger(snapshot, graph):
            proposed = solveSameWeightedAssignment(graph)
            validateAgainstCurrentSnapshot(proposed)
            atomicallyClaimResourcesAndRequests(proposed)
            logAssignmentsAndAllUnmatchedReasons()
        else:
            logDeliberateHoldAndEstimatedOpportunityLoss()
        continueExistingSimulationWithoutStoppingTime()

    onEachStopCompleted(resource, stop):
        updateCargoAndResourceState()
        validatePhysicalLoadAndLegalState()
        recordPickupDeliveryDockRestAndInventoryEvents()
        applyExistingRecoveryIfNecessary()

계산이 늦어지거나 스냅샷이 오래되었을 때는 자원 예약을 원자적으로 다시 검증하고 기존 합법 복구를 적용한다. 단순 솔버는 SciPy 참조와 대조하고 중첩 후보는 OR-Tools 정수 제약 모델로 대조한다. 공식 참조: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html ; https://developers.google.com/optimization/assignment .

### 7.2 정적·동적 사례 라이브러리

아래는 자체 제작 테스트 기대값이며 외부 실측 데이터가 아니다. 화물의 질량·시간 수치는 합성 예제다. 실차의 최대 축중, 트레일러 중량, 법률 한계로 사용하지 않는다.

| ID | 사례 | 기대 결과 |
|---|---|---|
| T01 | 차량 2대/묶음 2개, 가중치 [10,9;8,0] | 최적 17, 순차 10, 추가 지연 없음 |
| T02 | 한 차량만 두 요청을 처리할 수 있고 대안 없음 | 무지연이 기본; 대기해도 새 공급이 없는 상태에서 양의 대기 비용으로 보류하지 않음 |
| T03 | 가까운 트럭 A는 요청 X·Y 호환, B는 X만 호환 | 공동 배정은 가능한 경우 A-Y/B-X를 선택; 다른 차량으로 불가능한 Y 누락 금지 |
| T04 | 두 기존 후보 묶음에 같은 r 포함 | set packing으로 중복 요청 배정 금지 |
| T05 | 트랙터 둘이 같은 트레일러 하나를 필요로 함 | 동시에 하나만 확정 |
| T06 | 출발 적재 6t, 다음 수거 5t, 그 다음 하역 5t, 허용 10t인 합성 트레일러 | 출발 가능, 두 번째 정차 직후 11t로 불가, 이후 다시 6t라도 전체 투어 배정 금지 |
| T07 | 2지지점 거리 4m, 중앙의 공차 질량 2t + x=1m의 화물 2t + x=3m의 화물 2t. 합성 좌측 한계 2.8t, 우측 한계 3.5t; 출발은 좌측 3t로 불가. 별도 사례로 좌측 한계 3.5t, 우측 최소 안전 반력 1.7t 설정 후 x=3m 화물 하역 | 출발 3t/3t로 가능; 하역 뒤 2.5t/1.5t로 합성 최소 반력 제약 위반. 총량 감소만으로 물리 통과가 보장되지 않는 테스트. 실제 최대 축중의 역전 사례는 지지점 밖 오버행과 실제 제원 모델에서 별도 검증 |
| T08 | 배차 창 때문에 하드 수거 시간창에 도달 불가 | 간선 제거, 긴급 사전 트리거 및 실제 정차 시 재검증 |
| T09 | 남은 연속 운전시간보다 필수 이동시간이 길고 휴식 포함 불가 | 법적 부적합; hold를 가짜 휴식으로 계산하지 않음 |
| T10 | 공급 0, 요청 존재, 이후 차량 실제 복귀 | 없는 차량을 미래에서 빌려 배정 금지; 실제 복귀 틱에 즉시 재판정 |
| T11 | 묶음 두 개가 각각 보완 부품, 단독 수행 이득 0·공동 이득 양수 | 가산 점수 한계 노출; 실제 생산 재실행으로 검증 |
| T12 | H 이전 due인 작지가 미종결됨 | 기존 장부와 OTIF 일치, $L_{\rm open}$ 진단으로 누락 감시 |
| T13 | 동시 배정 중 차량/요청 버전 변경 | 원자적 예약 실패·재검증, 이중 확정 없음 |
| T14 | 긴급 상류 재고 소진, 조립 요청 다수 | 상류 starvation 방지 및 공통 계약 검증, 임의 고정 우선순위 교체 금지 |
| T15 | 빈 그래프, 음수 점수, 동점 | dummy/무배정 가능, 동점 결정론적, 무한 반복 없음 |
| T16 | 고정 창 경계의 발행·해제 및 H 직전 대기 | 모든 팔 동일 이벤트 순서, 미완료 삭제 없음 |

T07의 반력은 단순 2지지점 식에서 산출한 합성 사례이고 일반적인 트랙터 안전 하중 수치를 뜻하지 않는다. 실제 다축/킹핀 상호작용과 하역 후 축중 제약 검증 참고: Pollaris et al. (2016), https://doi.org/10.1007/s13676-014-0064-2 . 실제 트럭·트레일러별 공개 적재/정차 시험의 완전한 입력/정답 파일을 이 조사에서 찾았는가: not found. 이 케이스들은 합성 검증이며 그 빈틈을 실측처럼 채우지 않는다.

### 7.3 로그 스키마(제안)

| 레코드 | 필수 필드 |
|---|---|
| epoch | board, seed, policy, tick, epochId, eventType, windowStartTick, elapsedTicks, triggerReason, snapshotHash, candidateHash, I/B/E sizes, maximumCoverage |
| candidate | epochId, tractorId, driverId, trailerId, bundleId, requestIds, stopSequenceHash, compatibility, rejectReason, estimatedTravelTicks, latestSafeStart, score, scoreUnit, forecastVersion |
| decision | selectedCandidateIds, unassignedRequestIds, unavailableResourceIds, tieBreak, solverStatus, wallMs, bound, objective, estimatedGainCU, waitLossCU, riskMarginCU |
| stop | actual arrival/start/end tick, location, request delta, cargoMassKg, cargoVolumeM3, axle loads if modeled, driver driving/rest counters, constraintResult |
| work order | workOrderId, plantId, externalOrEndogenous, releaseTick, dueTick, closeTick, qty, blocked events, stoppage contribution |
| run | config hash, demand trace hash, rule version, seed streams, horizon, ledger component values, end-open exposure, OTIF numerator/denominator, violation counts |

차량의 운행·트레일러의 적재·화물의 주문은 ID로 분리한다. 정차 기록에서 직전 상태와 변경량을 재구성할 수 있게 하고, 작지 blocked 원인 추적에서 존재하지 않는 로트 ID를 만들어내지 않는다. 로그에 있는 정보와 의사결정 당시 실제 관측 가능 정보를 구분한다.

## 8. 적용 전략과 미확인 사항

권장 개발 순서: 계측만 추가해 기준판 동일성 확인 → T01–T16 정적/동적 합성 테스트 → P1 무지연 공동 배정 → 고정 창 P2–P4 → P5 규칙형 적응 트리거 → 전판 평가와 조건별 반증 → 필요시에만 ledger 점수 개편 및 학습. 동일 레버의 경제성 검증에 앞서 RL을 추가할 필요는 없다. 29대에서 가용 자원 0인 틱이 많았다는 내부 관측 때문에, 실제로 동시에 둘 이상의 적법 경쟁 연결이 존재하는 빈도를 반드시 기록한다. 그 빈도가 거의 없다면 공동 배정의 개선 상한이 작을 수 있다는 가설을 검증하고, 무의미한 배정 대기를 피한다.

| 요청된 증거 또는 항목 | 조사 상태 |
|---|---|
| S1 전문 수치표·최적 반경/창 | not found (직접 PDF 접근 제한) |
| S2 저자 공개 전문, 근균형/불균형 결과, 픽업·대기 표 | 확인; 출판본 페이지별 동일성은 미검증 |
| S3 최종 출판 전문, 비교표, 공개 코드 | 확인; 전체 실험을 재실행하지 않음 |
| 공개 NYC 택시·HVFHV 파일/필드 | 확인; 모든 유휴차량 상태 및 실제 배정 시각/취소 요청 정답지 not found |
| 29대 공장 물류에서 1·5·15분 및 적응형의 실측 효과 | not found |
| 29대에서 입증된 안전한 최대 보류 창과 적정 공급 비율 | not found |
| 현행 코드의 배정 점수·묶음·blocked 정확한 API 및 계약 마진 | not found |
| 실제 트랙터·트레일러·화물 분리 다정차 원시 실험 및 완전한 축중 정답 데이터 | not found |
| 기존 판의 장부 수정·법규 변경·수요 감소·합적 변경 | 수행하지 않음. X005 범위 밖 |
| 제안된 알고리즘·게임 판의 실제 실행 시간과 paired 결과 | not found. 본 연구는 문헌 조사와 실험 설계 |

최종적으로 확립된 것은 고정 후보에서 공동 할당의 최적화 성질과 특정 여객 시뮬레이션에서 시점 선택의 유용성이 관측되었다는 사실이다. 자동차 물류판에서의 적응형 보류의 경제성은 미확립이다. 1·5·15분과 29대는 사용자가 지정한 검증 조건이고, 최대 30틱·한 틱 재평가·공통 전망 비교·6개 팔·합성 사례는 이 보고서가 명시적으로 선택한 설계안이다. 법규와 기존 장부는 손대지 않는다. 정확한 계약 숫자와 원시 판 데이터 없이 운영 채택 판정을 내리지 않는다.

## 9. 권고–근거 URL 대응표 (최종)

| 권고 | 근거 상태 | 출처 URL (전체 주소) |
|---|---|---|
| X005의 첫 단계로 추가 지연 없는 공동 배정을 검증 | 확립된 할당 모형 + 적용 제안 | https://doi.org/10.1002/nav.3800020109 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html |
| 현재 알려진 적격 차량과 발행된 요청만 사용, 사건 이후 정보로 재평가 | 동적 배정 연구 + 적용 제안 | https://doi.org/10.1016/j.ejor.2012.08.015 ; https://doi.org/10.1016/j.trc.2021.103239 ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf |
| 합적/정차 순서 고정, 겹치는 후보와 공유 자원에는 set packing 사용 | 배정 구조 참고 + 자체 수식 | https://doi.org/10.1073/pnas.1611675114 ; https://github.com/Leot6/AMoD2 ; https://developers.google.com/optimization/assignment/assignment_teams |
| 적재·축중을 정차 뒤마다 검증하고 트랙터/트레일러/화물을 독립 ID로 관리 | 물류 제약 연구 + 적용 제안 | https://doi.org/10.1007/s13676-014-0064-2 ; https://orbi.uliege.be/handle/2268/172904 ; https://doi.org/10.1002/net.21738 |
| 기존 운전·휴식 제약과 모든 하드 적합 조건 유지 | 공식 규정 + 프로젝트 조건 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en ; 내부 00-PROJECT-BRIEF.md (공개 URL not found) |
| 의도 지연 시 매칭 이득과 기다림 비용을 함께 비교, 공급 부족에는 즉시 배정 선호를 검증 | 특정 여객 실험, TAKT 일반화 미확인 | https://hub.hku.hk/handle/10722/308802 ; https://doi.org/10.1016/j.trb.2019.11.005 ; https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf |
| 무배정 dummy/미배정 비용과 최적성 검사 도입 | 수학적 유도·솔버 문서 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html ; https://developers.google.com/optimization/assignment ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf |
| 29대 P0/P1/1·5·15분/P5 비교, 동일 묶음·점수·외생 입력·규칙 | 요청된 자체 실험 설계, 외부 최적값 증거 없음 | https://www.fransoliehoek.net/docs/Bao26TRC.pdf (§5.1–5.4, 타이밍 통제 실험 참고); 내부 00-PROJECT-BRIEF.md (공개 URL not found) |
| 현행 총비용/OTIF 보존, 말단 미종결 노출과 blocked/상류 서비스 별도 기록 | 내부 위험·자체 진단 유도 | 내부 00-PROJECT-BRIEF.md (공개 URL not found); https://doi.org/10.1016/j.trc.2021.103239 (여객 대기 분리 참고) |
| 동일 시드 paired 차이, 이벤트 단위 외생 난수, 계약·평가 세트 봉인 | 시뮬레이션 비교 문헌 + 적용 제안 | https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers |
| TLC HVFHV로 요청 시각과 픽업 시각을 보정하되 실제 매칭 시각·미서비스 수요를 추정과 구분 | 공식 공개 자료 | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://data.cityofnewyork.us/Transportation/2024-High-Volume-FHV-Trip-Data/bqxa-629f ; https://home4.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_hvfhs.pdf |
| 저자 구현과 AMoD2/SciPy/OR-Tools로 참조 검증, 라이선스와 실행 재현 별도 확인 | 공개 코드 및 공식 문서 확인 | https://github.com/baoyiman/A-Timely-Match-A-Deep-Reinforcement-Learning-Approach-for-Ride-Hailing-and-Ride-Pooling-Services ; https://github.com/Leot6/AMoD2 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html ; https://developers.google.com/optimization/assignment |
| 공동 이득이 대기 손실 이하거나 상류/blocked 악화 시 기각. 최적 고정 대비 적응의 추가 이득도 검증 | S2/S3 반례 + 프로젝트 판정 계약에 대한 자체 적용 | https://doi.org/10.1016/j.trc.2021.103239 ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf ; https://doi.org/10.1287/mnsc.38.6.884 ; 내부 00-PROJECT-BRIEF.md (공개 URL not found) |
