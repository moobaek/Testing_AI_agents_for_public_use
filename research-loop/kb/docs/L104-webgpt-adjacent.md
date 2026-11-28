---
id: L104-webgpt-adjacent
question_id: L104
domain: dispatch-loading
source: webgpt-adjacent
title: 드롭 트레일러 교환에서 견인차와 트레일러 수의 균형
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 교환 거점·미리 적재 조건이 실제판에 없음
---
# L104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 트랙터와 트레일러의 독립 산정: 철도·해운·회수 자산·공유 모빌리티·통계 및 객체 중심 프로세스 분석에서 얻는 추가 근거

조사 기준일: 2026-11-29. 이 보고서는 L104 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L104/webgpt.md, master에서 직접 열람)를 보완하는 **이웃 분야 및 2021–2026년 진전** 관점의 보고서다. 일반 조사에서 이미 다룬 FHWA의 drop-and-hook 정의, 트레일러 대 트랙터의 개별 도로운송 사례 비율, Little 법칙, TTRP 인스턴스 및 영국 LST 연구는 되풀이하지 않는다. 이 보고서의 외부 연구는 새로운 출처를 중심으로 한다.

## 0. 결론 및 증거 수준

**트레일러는 트랙터의 부속품인 동시에 네트워크에서 순환하는 회수 가능한 적재 자산이다. 따라서 개수를 독립적으로 결정하되, 두 자산의 운영은 함께 최적화해야 한다.** 독립 산정(independent decision variables)은 독립 최적화(separate, uncoupled optimization)를 뜻하지 않는다. 최근 철도는 화차 종류·수량·빈 화차 재배치를 통합하고, 해운은 선박 운행·컨테이너 회전의 불확실성을 공동으로 다루며, 공유 자전거는 정거장 초기 재고와 재배치 차량의 운행을 함께 계획한다. 이 세 분야의 공통 구조가 가장 강한 추가 근거다. [연구 선례, 전이 해석] https://doi.org/10.1007/s10696-024-09556-8 ; https://doi.org/10.1016/j.jrtpm.2026.100597 ; https://doi.org/10.1016/j.cie.2024.110566 ; https://doi.org/10.1016/j.ejtl.2024.100140

별도 자산을 추가하면 반드시 경제성이 좋아진다는 근거는 없다. 적재 완료가 늦어지거나 호환 가능한 빈 트레일러가 잘못된 공장에 있거나, 교환장·도크·운전자 제약이 더 큰 병목인 경우 수량 추가의 한계효용은 작을 수 있다. 이것은 아래의 보존식 및 반증 실험에서 검증할 프로젝트 가설이며, 자동차 인바운드 전반의 실측 결론이 아니다.

핵심 판정:

| 질문 | 이번 관점의 판정 |
|---|---|
| 트레일러를 독립 산정할 근거 | 강함: 물리적으로 분리 가능한 적재자산의 수급·회수에 관한 복수 산업의 최적화 선례 |
| 별도 산정과 트랙터 경로를 각각 순차 최적화해도 충분한가 | 보장되지 않음: 2026 철도 연구가 통합 방식의 장점을 보고 |
| 범용 최적 비율, 평균 체류시간, 교환시간 | 자동차 부품 인바운드 전반에 적용할 새 공개 실측 범위는 **not found** |
| 공개 실제 트랙터·트레일러·화물 전체 결합 이력 | 2026년 동기화 관측 연구를 추가로 찾았으나 재생 가능한 공개 원자료는 **not found** |
| 바로 구현할 수 있는 검증 | 객체 중심 이벤트 재생, 재고 구간 제어, 수량×배치×교환 정책 비교, 표본 밖 충격 실험 |

범위와 가정: 지역 허브 및 여러 공장, 트레일러 1대에 동시 결합하는 트랙터는 최대 1대, 트랙터당 동시 견인 트레일러도 최대 1대로 한정한다(복수 트레일러 조합은 별도 프로파일). 분리 허용 여부는 장소별 규칙으로 둔다. 프로젝트 내부 기준은 30초/tick, Leipzig 기준 24,780 ticks(약 8.6일)인 유한 지평, 동일 시드 짝 비교다(프로젝트 브리프 및 기존 L104, 외부 산업 근거 아님). 실제 각 공장의 주차면수, 트레일러 형식, 하역시간 분포, 계약 단가 및 전용 차량 비율은 **not found**. 물리적 적재 가능성과 경제성을 구별한다.

증거 라벨: [확립]은 보존식·표준 또는 전제 하의 수학적 성질, [연구 결과]는 해당 논문의 사례/모델에서 나온 결과, [관행]은 공식 산업 시스템·표준이 뒷받침하는 운영 방식, [조건부/논쟁점]은 일반화가 검증되지 않은 가설 또는 조건이 달라지는 연구 결과, [TAKT 제안]은 이 보고서가 설계한 식·시험·판정이다. 수식은 원문 식의 복제가 아니라 별도 명시한 경우를 제외하고 전이용 정식화다.

## 1. (a) 무엇을 산정하는가: 회수 자산, 호환성, 결정 시점

### 1.1 이웃 분야의 대응 관계

| 분야 | 동력·이동 자원 | 독립 회수/적재 자산 | 공간·시간 병목 | 전이할 것과 전이하지 않을 것 |
|---|---|---|---|---|
| 철도 화물 | 기관차·열차 운행 능력 | 화차·평판화차 | 열차 조성, 공차 회송, 화차 규격 | 종류별 화차 수량·배치·회송을 트레일러에 적용; 여러 화차를 한 열차가 동시에 견인하는 수량비는 적용 불가 |
| 정기선 해운 | 선박 및 항차 슬롯 | 컨테이너 | 수출입 불균형, 반납시간, 항구 출발 | 선적 전에 점유되는 장비·회송 및 불확실한 가용시간; 항차 수주 단위와 일대일 결합 아님 |
| 회수 포장재(RTI) | 배송/회수 차량 | 크레이트·팔레트 | 빈 용기 반환, 검사·세척, 구매 | 적재 전·하역 후 점유 및 반환 관측; 포장재는 차량 1대에 다수 실으므로 개수비 전이 금지 |
| 공유 모빌리티 | 재배치 트럭 | 자전거 | 정거장 고갈·만차, 재배치 지연 | 장소별 하한/상한 재고와 수요 변동에 대응; 자전거는 이용자가 자체 이동하고 반납 실패가 공장 라인 정지와 다름 |

근거: Hrušovský 등(2025, Flexible Services and Manufacturing Journal) https://doi.org/10.1007/s10696-024-09556-8 ; Xiang 등(2024, Computers & Industrial Engineering) https://doi.org/10.1016/j.cie.2024.110032 ; Soysal 등(2023, Socio-Economic Planning Sciences) https://doi.org/10.1016/j.seps.2022.101504 ; Liang 등(2024, EURO Journal on Transportation and Logistics) https://doi.org/10.1016/j.ejtl.2024.100147.

### 1.2 세 가지 결정의 분리

[TAKT 제안] 전략적으로 \(K\) [tractors]와 \(P_g\) [trailers] (종류 \(g\))를 선택한다. 전술적으로 \(b_{ng}\) [trailers] (공장/허브 \(n\)의 초기 배치 및 목표 재고)를 결정한다. 운영적으로 \(u_t\) (시각 \(t\)의 결합, 분리, 적재 예약, 회송, 유지보수)를 결정한다. 고정 보유기간이라면 \(\sum_n b_{ng}=P_g\) (초기에 이동 중/정비 중인 장비는 별도 상태에 배정). 결과량 \(P^\star(K,\pi,\mathcal D)\)는 주어진 트랙터 수, 정책 \(\pi\), 수요·체류의 분포 \(\mathcal D\)에서 필요한 최소 트레일러 수 또는 경제 최적 수량으로 보고한다. 두 개념은 동일하지 않다. 최소 서비스 충족 수량과 비용 최적 수량을 별도 산출한다.

철도에서 Hrušovský, Hemmelmayr, Schett, Birkmaier, Schlund(2024 온라인, 2025 권호 37, pp.869–903)은 화차 이종 장비, 고객 선호, 대체 가능성, 전용 화차, 기간을 넘어가는 회송을 반영한 MILP와 임대·구입·정비·폐기 DSS를 결합한다. 해당 모델에서 가상의 부족 화차(dummy cluster)를 통해 필요한 추가 종류·수량을 드러낸다. [연구 결과] https://link.springer.com/article/10.1007/s10696-024-09556-8

우리의 전이는 '총량이 맞다' 대신 '어떤 장소에서 어떤 종류가 부족했는가'를 확인하는 것이다. 가상 자산은 진단용 slack 변수 \(z_{ngt}\ge0\) [trailers]로만 허용하고, 실제 시뮬레이터에서는 가상 트레일러로 화물을 운송하거나 정시율을 높이지 않는다. 전용 트레일러, 온도관리, 형식 및 하중 호환성 등은 적합 여부 \(a_{rgj}\in\{0,1\}\) (실제 자산 \(r\), 종류 \(g\), 운송 작업 \(j\))로 명시한다. 허용 가능한 작업만 매칭한다. 이는 철도의 dummy cluster 및 대체 행렬을 응용한 권고이지 철도 계수의 직접 사용이 아니다. https://doi.org/10.1007/s10696-024-09556-8

### 1.3 관측 단위와 알려진 정보

관측 단위는 단일 트립 행이 아니라 **시각이 있는 사건과 객체 간 관계의 유효 구간**이다. (1) 트랙터의 ready/couple/depart/arrive/uncouple/maintenance, (2) 트레일러의 free/reserved/preload/ready-loaded/in-transit/drop/unload/ready-empty/inspection, (3) 화물 handling unit의 ready/pack/load/unload/receipt, (4) 정차 지점의 slot/yard/dock 상태를 별도로 복원한다. 물리 사건 시각 \(t_e\)와 운영 시스템 수신 시각 \(t_a\)를 분리한다. 의사결정 시점 \(t\)에 알려진 실제 사건은 \(t_a\le t\)인 관측만 허용하고, 예정/예측 이벤트는 그 발표 시각이 \(t\) 이하인 것만 허용한다. 늦게 도착한 과거 사건을 당시 알려졌다고 처리하지 않는다.

이 구조의 새로운 산업 근거는 해운 DCSA Track & Trace의 shipment, transport, equipment 이벤트 구분 및 GS1 EPCIS 2.0(2022년 6월 비준)의 AssociationEvent, eventTime, recordTime 구별이다. [관행·표준] DCSA 공식 문서 https://dcsa.org/standards/track-and-trace ; https://reference.dcsa.org/content/standards/guidelines/implementation-guides/implementing-track-and-trace ; GS1 링크드 데이터 정의 https://ref.gs1.org/epcis/AssociationEvent . recordTime은 저장소 기록시각이므로 실제 시스템 수신·가용 시각이 같다고 가정하지 말고 별도 수집한다.

[TAKT 제안] 각 결합/분리 사건에는 event_id, event_time, available_at, event_class(actual/planned/estimated), location, tractor_id, trailer_id, freight_ids, role, reason, version을 둔다. 예측과 실적은 같은 사건 ID를 덮어쓰는 대신 참조 또는 수정 이력으로 연결한다. coupling 관계를 조회할 때는 그 시점에서 유효한 이벤트로 재구성한다. 이 원칙의 응용 근거: https://arxiv.org/abs/2403.01975 ; https://ref.gs1.org/epcis/AssociationEvent .

## 2. (b) 최근 방법: 프리로딩, 공간 불균형, 교환 시점

### 2.1 시간 상태 네트워크와 공동 최적화 — 2024–2026 철도

Miloš Milenković와 Nebojša Bojović(2026년 9월, Journal of Rail Transport Planning & Management 39, 100597)는 평판화차에 컨테이너를 할당하는 문제, 빈 화차 이동, 전체 화차 수량을 동시에 결정하는 MILP 및 유전 알고리즘을 제시했다. 기존 순차 최적화와 비교한 계산 실험에서 총 필요 화차량이 개선되는 방향을 보고한다. 실제 운영을 바탕으로 만든 인스턴스를 사용하되, 원시 사건 기록 공개와 정확한 개선율은 이 조사에서 확인하지 못했다. [연구 결과; 초록 및 공개 본문 일부 확인] https://doi.org/10.1016/j.jrtpm.2026.100597 ; https://www.sciencedirect.com/science/article/pii/S2210970626000314 ; https://trid.trb.org/View/2726675

[TAKT 제안] 시각-장소-상태 정점 \(v=(n,t,s,g)\)를 정의한다. \(s\)는 empty, reserved, preloading, ready-loaded, in-transit, unloading, inspection 등의 상태다. \(f^T_a\) [trailers]와 \(f^K_a\) [tractors]는 각 자산 네트워크의 아크 \(a\)에서 흐르는 정수 수량이다. \(a\)는 대기, 작업 또는 이동을 의미하며 실제 작업시간만큼 시간축을 전진한다. 각 내부 정점에서

\[
\sum_{a\in\delta^-(v)} f^T_a=\sum_{a\in\delta^+(v)} f^T_a,\qquad
\sum_{a\in\delta^-(v)} f^K_a=\sum_{a\in\delta^+(v)} f^K_a.
\]

시작·종료 정점에는 초기 재고 및 종단 상태를 넣는다. 트랙터와 트레일러가 함께 움직이는 아크에서는 \(f^T_a=f^{K,\mathrm{coupled}}_a\), 트랙터 전체 흐름은 결합 및 단독운행의 합이다. 물리적 트랙터·트레일러가 이동하기 전 정차 작업과 결합 확인을 강제한다. 허브 또는 고객 yard의 동시 주차량 \(\sum_{g,s\in S_{\mathrm{yard}}}I_{ngs}(t)\le Y_n\) (대수), 적재/하역 중 점유 도크량 \(\le D_n\) (도크 수), 종류별 작업 적합성 \(a_{rgj}\) 제약을 추가한다. 이 식은 두 종류 보존량을 명확히 하기 위한 자체 정식화이며, 철도 논문의 전체 MILP를 재현한 것은 아니다. 방법론적 근거: https://doi.org/10.1016/j.jrtpm.2026.100597 ; https://doi.org/10.1007/s10696-024-09556-8 .

순차 계획은 저렴한 하한 탐색으로 유지하되, 별도의 공동 결정 팔과 반드시 비교한다. 2026 화차 연구의 동시 최적화 결과가 자동차에도 동일한 크기의 효과를 보장하지는 않는다.

### 2.2 컨테이너 회전시간의 불확실성 — 2024 해운

Xi Xiang, Changchun Liu, Shuai Jia(2024, Computers & Industrial Engineering 190, 110032)는 컨테이너 회전시간의 확률적 성질을 반영한 선박 배치/빈 컨테이너 이동 MILP 및 branch-price 방식을 제시했다. Xiang, Zihao Wang, Lin Gong, Jia, Xin Liu, Minxia Liu(2024, 같은 학술지 110566)는 회전시간 시나리오를 구성하는 이단계 확률계획 및 Benders 분해를 제시했다. 선박 유형 결정 후 자가·임대 컨테이너를 이용한 수요충족 및 회송량을 결정한다. [연구 결과] https://doi.org/10.1016/j.cie.2024.110032 ; https://doi.org/10.1016/j.cie.2024.110566

Jinpeng Liang, Zhongyuan Ma, Shuang Wang, Haitao Liu, Zhijia Tan(2024, Transportation Research Part E 187, 103603)은 확률적 수요 아래 컨테이너 슬롯 배정과 빈 컨테이너의 위치 이동을 동적 계획으로 처리한다. 실현된 정보를 단계별로 반영하는 정책은 향후 실제 수요를 미리 아는 오라클과 구별된다. [연구 결과] https://doi.org/10.1016/j.tre.2024.103603

[TAKT 제안] 적재 시작 시각 \(b_j\), 적재 완료 \(q_j=b_j+p_j\), 트랙터 준비 \(a_k\), 결합 지속 \(h_{kr}\), 출발 시각 \(d_j\), 목적지 분리 완료 \(x_j\), 하역·검사 완료 \(r_j=x_j+w_j\)를 각각 [hours]로 기록한다. \(p_j,w_j\)는 적재·하역/검사 점유시간, \(h_{kr}\)는 결합 시간이다. 예를 들어

\[
d_j\ge\max(q_j,a_k,t^{\mathrm{dock}}_j,t^{\mathrm{legal}}_k)+h_{kr}.
\]

실제 결합이 적재 또는 도크 준비와 병행 가능한 프로세스라면 그 선후관계는 별도 아크로 바꾼다. \(q_j,r_j\)는 사건이 발생하기 전 예측값일 뿐이다. 공장별 예약·교대·제품별 공정에 조건부로 분포를 추정한다.

정책과 수량의 이단계 모형(프로젝트용):

\[
\min_{K,P,b}\quad c_KK+\sum_g c_gP_g+
\sum_{\omega\in\Omega}p_\omega Q(K,P,b;\omega).
\]

\(c_K,c_g\)는 동일 지평의 자산 보유비 [cost units/asset], \(\omega\)는 수요 및 체류 시나리오, \(p_\omega\)는 확률(합 1), \(Q\)는 시나리오의 운행·회송·라인정지·지각·추가 임대·처리 비용 [cost units]. 1단계 결정은 미래 시나리오를 알기 전에 고정한다. 실제 운영이 여러 단계이면 \(u_t(\omega)=u_t(\omega')\) whenever \(\mathcal I_t(\omega)=\mathcal I_t(\omega')\)라는 비예견성 제약을 둔다. 전체 미래를 본 이단계 recourse는 성능의 낙관적 하한 비교에만 사용한다. 근거: https://doi.org/10.1016/j.cie.2024.110566 ; https://doi.org/10.1016/j.tre.2024.103603 .

비용과 위험 중 어느 것을 더 중시할지 고정하지 않고 비용-정시율-기다림의 Pareto frontier를 먼저 산출한다. 실제 구매 판단을 하려면 트레일러 추가 1대당 회피한 기다림/라인정지/지각 비용이 추가 자산 비용과 공간 비용을 넘는지 확인한다. 이는 프로젝트 경제성 판정식이지 산업 평균 가격이 아니다.

### 2.3 공유 모빌리티 — 평균 재고 대신 재고 목표 구간

Jiaqi Liang, Maria Clara Martins Silva, Daniel Aloise, Sanjay Dominik Jena(2024, EURO Journal on Transportation and Logistics 13, 100147)는 정거장 재고 목표점/구간에서 벗어나는 정도를 다기간 재배치 목적함수에 포함한다. 실제 및 합성 자료로 구성한 수요예측-재최적화-시뮬레이션 실험에서 기존 방식 대비 미충족 수요가 최대 34% 감소했다고 보고한다. [조건부 연구 결과] https://doi.org/10.1016/j.ejtl.2024.100147

2024년 같은 학술지 100140의 이단계 확률계획 연구는 초기 목표 재고와 이후 재배치 비용을 함께 정하고, Bay Wheels의 과거 수요를 사용한 사례에서 결정론적 모델보다 좋은 결과를 보고한다. 과거 실제 초기 재고 이력은 구할 수 없어 2024-03-19 오전 6시 실제 스냅샷을 비교에 사용했다. 저자 명단은 이번 검색에서 확인하지 못함(not found); 제목 및 DOI, 공개 본문 검색 결과를 확인했다. https://doi.org/10.1016/j.ejtl.2024.100140

2022년 Chenyi Fu, Ning Zhu, Shoufeng Ma, Ronghui Liu(European Journal of Operational Research 298(3), 915–938)는 재배치 차량 서비스 구역과 초기 자전거 재고를 이단계 강건 최적화로 함께 설계했다. 제한된 데이터와 수요 불확실성에 대해 worst-case와 평균 성능을 비교했다. [연구 결과] https://doi.org/10.1016/j.ejor.2021.06.014 ; https://ideas.repec.org/a/eee/ejores/v298y2022i3p915-938.html

[TAKT 제안] 각 공장의 가용 트레일러 \(I_{ng}^{E}(t)\) [trailers]에 대해 하한 \(L_{ng}(t)\), 상한 \(U_{ng}(t)\) [trailers]를 정의한다. \(L\)은 다음 회송 도착까지의 부족 위험을 낮추는 수량, \(U\)는 야드 수용능력 및 다른 노드 부족을 고려한 상한이다.

\[
J_{\mathrm{buffer}}=\sum_{n,g,t}
\Delta t\{v^-_{ngt}[L_{ng}(t)-I^E_{ng}(t)]_+
+v^+_{ngt}[I^E_{ng}(t)-U_{ng}(t)]_+\}.
\]

\([x]_+=\max(0,x)\), \(\Delta t\) [hours], \(v^\pm\) [cost units/(trailer-hour)], \(J\) [cost units]. loaded-ready 풀은 동일 구조로 별도 적용한다. \(L\)을 초과하면 무조건 회송 금지하는 규칙은 아니다. 예측 도착, 예약, 회송 소요 트랙터시간 및 생산 라인 위험을 함께 평가한다. 예측 오차가 큰 시기에는 구간을 갱신한다. 자전거의 34% 개선 수치를 TAKT의 예상 개선치로 쓰지 않는다.

더 단순한 폐루프 검산: 미리 주어진 필요 empty 인출 \(D_{ng}(t,t+\tau)\)와 자연 반환 \(A_{ng}(t,t+\tau)\) [trailers]의 누적 차이를

\[
X_{ng}(t)=\max_{0\le \tau\le\ell}
[D_{ng}(t,t+\tau)-A_{ng}(t,t+\tau)]_+
\]

로 계산하고 하한 후보를 \(L_{ng}(t)=\lceil \widehat{q}_{1-\alpha}(X_{ng}(t)\mid\mathcal I_t)\rceil\)로 둔다. \(\ell\)은 재배치 lead time [hours], \(\widehat q\)는 훈련 표본의 조건부 분위수, \(\alpha\)는 허용 부족확률. 계획상 이미 확정된 반환과 예약은 중복 계상하지 않는다. 여러 노드 동시 위험을 제어하려면 \(\Pr(\exists n,g,t:\mathrm{shortage})\)를 시나리오 단위로 직접 계측한다. 점별 95%와 전체 지평 95%는 다르다. 이 식은 공유자산 구간 제어 연구의 TAKT 적용안이지 논문의 원식을 복제한 것이 아니다. https://doi.org/10.1016/j.ejtl.2024.100147 .

### 2.4 회수 포장재 — 반환 권한, 소유권, 공동 관리

Mehmet Soysal, Çağrı Koç, Mustafa Çimen, Merve İbiş(2023, Socio-Economic Planning Sciences 86, 101504)는 과일·채소 유통에서 회수 용기의 수거량, 채워진 용기 배송량, 구매/생산량 및 양방향 운송 경로를 통합했다. 용기 세척과 구매, 재고, 운송 및 적재/하역 비용을 고려한다. [연구 결과; 공개 초록 및 서지] https://doi.org/10.1016/j.seps.2022.101504 ; https://ideas.repec.org/a/eee/soceps/v86y2023ics0038012122003111.html

Vivien Schoepf, Arne K. Strauss, Moritz Fleischmann(2026, Transportation Research Part E 205)은 반환 흐름의 불확실성을 반영한 이단계 확률계획에서 회수 용기의 vendor-managed inventory가 운영 비용 및 성능 안정성 개선에 기여할 수 있고, 공동 관리 노드를 어디로 정할지도 중요하다고 보고한다. 공개 서지·초록 확인; 정확한 효과 크기와 원자료는 not found. https://ideas.repec.org/a/eee/transe/v205y2026ics1366554525004806.html

[TAKT 제안] 노드별 트레일러의 물리적 존재와 배차 가능 권한을 분리한다. \(I^{phys}_{ng}\)와 \(I^{eligible}_{ng}\) [trailers]를 구분하며 \(I^{eligible}\le I^{phys}\). 타사·전용·보수 중·예약된 장비는 물리 재고이지만 해당 주문의 가용 자산이 아닐 수 있다. 공동 풀 적용 팔과 전용 풀 팔을 동일 총 보유대수로 비교하고, 회수 지연·예약 변경·공간 초과를 별도 계측한다. 회수 포장재의 낮은 단위 비용이나 교체 관행은 대형 트레일러 비용으로 이전하지 않는다.

### 2.5 통계·제어·ML — 수명 및 분포 변화가 있을 때

2021년 Isaac Gibbs, Emmanuel Candès(NeurIPS 34)는 adaptive conformal inference(ACI)를 제안했고, 2024년 같은 저자의 JMLR 25(162), 1–36 논문은 변화율을 사전에 아는 요구를 줄이는 온라인 적응법을 제안했다. 이 연구들은 시간에 따라 달라지는 자료에서 예측 집합의 coverage를 다루며, 트레일러 풀 서비스 수준에 관한 직접 검증은 아니다. [확립된 이론, 조건부 전이] https://proceedings.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://jmlr.org/papers/v25/22-1218.html

관측 가능한 완료된 체류시간 \(w_i\) [hours]와 이전에 발표한 상측 예측값 \(\widehat u_i\) [hours]로
\[
e_i=1[w_i>\widehat u_i],\quad
\alpha_{i+1}=\alpha_i+\gamma(\alpha-e_i)
\]
(ACI 기본 적응식의 상측 예측 응용)을 검토한다. \(\gamma\)는 무차원 조정률, \(\alpha\)는 목표 미포함률, \(e_i\)는 오차 지표. 큰 \(e_i\) 이후 더 보수적인 상한을 얻도록 내부 분위수 수준을 조정한다. 실제 구현의 허용 범위 처리와 학습률 선택은 논문 알고리즘을 따르고 별도 검증한다. 완료 순서가 지연되는 dwell 관측을 즉시 업데이트할 수 없으며, 여러 트레일러의 상관·공장별 분포 이동을 고려한다. 장기 coverage가 매 방문 혹은 지평 전체의 실행 가능성을 보장한다는 주장은 금지한다.

종료시각 \(H\)에서 아직 완료되지 않은 체류 \(W_i\)는 \(y_i=\min(W_i,H-b_i)\), \(\delta_i=1[W_i\le H-b_i]\)로 저장한다. \(b_i\)는 점유 시작 시각 [hours], \(y_i\)는 관측된 시간 [hours], \(\delta_i\)는 완료 여부. 독립 검열 등의 가정이 맞는 경우 생존함수 추정을 검토한다. Candès, Lihua Lei, Zhimei Ren(2023, Journal of the Royal Statistical Society Series B 85(1), 24–45)의 conformalized survival analysis는 독립 검열 등 조건에서 하측 생존시간 예측경계를 제공한다. 이를 그대로 트레일러의 '언제까지 돌아올 것인가'라는 상측 보증으로 바꿀 수는 없다. [조건부 통계 연구] https://www.gsb.stanford.edu/faculty-research/publications/conformalized-survival-analysis .

논쟁점: Vanga와 Venkateswaran(2020, EJOR 285(2), 566–582)의 폐루프 재사용 장비 모형은 회전시간의 평균에 의존하고 분산에는 의존하지 않는다는 결과를 보고했다. 이 선행연구는 연구 기간 이전이지만 2024 회전시간 시나리오 연구와 대비하기 위해 포함한다. 단일 회수 구조 등의 모델 전제를 제거해 장소별 상관된 회송·고정 출발시간·시간창을 가진 네트워크에도 동일하다고 주장할 수 없다. 서로 다른 전제에서 얻은 결과이지 직접 모순된 실험은 아니다. [조건부/논쟁점] https://doi.org/10.1016/j.ejor.2020.02.004 ; https://doi.org/10.1016/j.cie.2024.110566 . 아래의 held-out 검사는 평균만 맞추는 방법의 위험을 일부 드러내도록 설계한다.

## 3. (c) 문헌의 수치, 분모와 적용 한계

아래 수치를 실제 산업 보편 범위로 읽지 않는다. 범위/효과의 출처와 분모가 다른 행은 합산하거나 평균내지 않는다. 논문 내 결과와 관측 샘플을 구분한다.

| 원문 및 연도 | 확인한 수치와 분모/단위 | 조건과 TAKT 이전 여부 |
|---|---|---|
| Hrušovský 등, 2024/2025, Flexible Services and Manufacturing Journal | 12개 운송 관계, 5–22 days/railcar roundtrip, 20–40 EUR/(assigned railcar·day), 5개 화차 클러스터, 7년 계획 | 유럽 철도, 익명화·시험용 조정 사례, 일 단가 가정. 기간 경계 재고 연결 및 종류별 비용 분리만 이전; 트레일러 체류·가격 범위로 사용 금지. https://link.springer.com/article/10.1007/s10696-024-09556-8 |
| Milenković & Bojović, 2026, Journal of Rail Transport Planning & Management | 사례 운영자 네트워크 911 itineraries, 연간 loaded+empty 컨테이너 300만 개 초과(20′, 40′) | 러시아 국경을 포함한 장거리 철도 네트워크, 컨테이너 개수이지 트레일러 이동 수가 아님. 정확한 화차 감축률 not found; 공동 최적화의 구조만 이전. https://www.sciencedirect.com/science/article/pii/S2210970626000314 |
| Xiang 등, 2024, Computers & Industrial Engineering 110566 | 저자가 보고한 계산시간 절감 63%(Gurobi 비교), 통합 방식 비용 절감 0.72%(논문 기준 benchmark 대비) | 해운 최적화 계산 사례, 실제 TAKT 절감률 아님. 공개 초록으로 수치 확인, 표별 비용 구성·표본별 분산 not found. https://doi.org/10.1016/j.cie.2024.110566 |
| Liang 등, 2024, EURO Journal on Transportation and Logistics | 미충족 수요 최대 34% 감소(기존 최적화 방법 대비 상대 감소율, %p 아님) | 자전거 대여/반납 실패에 관한 계산 결과; 부품 정시율 또는 트랙터 대기 감소로 치환 불가. https://doi.org/10.1016/j.ejtl.2024.100147 |
| 2024년 EURO Journal on Transportation and Logistics 100140 | 사례 SF 340 stations, 30개 실험 인스턴스, 훈련 시나리오 500개에서 평균 목적값 안정화 관찰 | 시나리오 개수는 해당 계산 실험의 값이며 TAKT의 표본 크기 권고 아님. https://doi.org/10.1016/j.ejtl.2024.100140 |
| Jahanbiglari, Tang, Zhang, 2026, CMU Safety21 Report 589 | 2 tractors, 1 trailer, 13 trips, 10 collection dates, 56 hours, 201,600 synchronized observations (1 s 간격) | 안전 센싱 연구의 표본 크기. 실제 분리 식별/계측 가능성의 증거이지 트레일러 비율 권고가 아님. https://rosap.ntl.bts.gov/view/dot/93540 |

새 자료에서 검증 가능한 자동차 공장용 preload 시간, drop/pick 교환 시간, 비어 있는 트레일러의 공장별 체류 분포, 회수 지연과 수요의 상관계수, 정비·가용성률, 트레일러당 비용, 최적 트레일러:트랙터 비율의 실측 수치 범위: **not found**. 각 값은 공장·교대·트레일러 종류별 관측으로 보정해야 한다. 출처 없는 임의 수치를 외부 파라미터 라이브러리에 등록하지 않는다. 위 표의 값은 범위의 단위와 조건을 보존한다.

## 4. (d) 공개 검증 자료의 등급: 실제 기록, 유사 자료, 합성 이벤트

### 4.1 직접적인 새 관측 연구 — 2026 스마트 트레일러

Ava Jahanbiglari, Pingbo Tang, Peter Zhang(2026-08-30), Smart Trailer Technologies for Data-Driven Safety, Efficiency, and Policy Innovation in Heavy-Duty Fleet Operations, Carnegie Mellon University Traffic21/Safety21 University Transportation Center, Report No.589는 두 트랙터와 한 트레일러의 실제 동기화 관측을 보고한다. https://rosap.ntl.bts.gov/view/dot/93540 ; https://trid.trb.org/View/2780196 ; https://ppms.cit.cmu.edu/projects/detail/589 .

공개된 보고서 서지 및 기관 프로젝트 페이지는 확인했으나 PDF 본문 열기 실패 및 원시 센서 이력 데이터셋 다운로드 링크·라이선스·실제 결합/분리 사건과 화물 ID 포함 여부는 **not found**. 따라서 이는 '분리 계측의 실제 선례'이지 '공개 fleet sizing replay 데이터'가 아니다. 보고서 표본 자체도 단일 트레일러 중심이므로 다중 트레일러 부족확률을 검증할 수 없다. 향후 원자료를 입수하면 익명화한 결합 이력을 확인하되 원래 연구의 접근 조건을 우선한다.

### 4.2 객체 중심 로그 — 지금 적용할 수 있는 공개 합성 자료

Benedikt Knopp와 Nina Graves의 RWTH Aachen Container Logistics Object-centric Event Log, 최초 2023, v3 2026-01-26, Zenodo DOI 10.5281/zenodo.18373888. 공개 페이지는 14 이벤트 종류, 7 객체 종류, 35,761 events, 14,013 objects를 명시한다. CPN Tools로 생성한 합성 데이터이고 JSON/SQLite/XML 및 생성 모델 제공이 명시되어 있다. https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://zenodo.org/records/18373888 ; https://doi.org/10.5281/zenodo.18373888 .

객체 종류는 Container, Truck, Vehicle, Forklift, Handling Unit, Customer Order, Transport Document. 컨테이너 회수, 트럭 적재, 터미널에서의 분리 보관, 다음 운송수단 예약과 미출발 시 재예약을 객체 관계로 추적할 수 있다. 컨테이너를 트레일러의 **논리적 대응물**로 쓰되 실제 세미트레일러 결합계측이라고 부르지 않는다. 공개 다운로드 제공은 확인했으나 이번 조사에서 바이너리 데이터 및 라이선스 원문을 열어 확인하지 못했다(명시 라이선스 not found). 파일 재배포 전 Zenodo 라이선스를 확인해야 한다.

OCEL 2.0 사양: Alessandro Berti, Istvan Koren, Jan Niklas Adams, Gyunam Park, Benedikt Knopp, Nina Graves, Majid Rafiei, Lukas Liß, Leah Tacke Genannt Unterberg, Yisong Zhang, Christopher Schwanen, Marco Pegoraro, Wil M. P. van der Aalst(2024, arXiv:2403.01975, 기술 사양). 다수 객체를 하나의 이벤트에 연결하고 역할을 지정할 수 있으며, 객체 관계 및 시간에 따른 속성 변경을 표현한다. https://arxiv.org/abs/2403.01975 ; https://www.ocel-standard.org/specification/overview/ .

[TAKT 제안] 결합 로그 검사, event-to-object와 object-to-object 조인, 적재-보관-이동의 인과관계 및 재예약 처리에 위 합성 로그를 사용한다. 원래 로그에는 도로운송의 실제 tractor-trailer coupling이나 축하중·운전자 시간규칙이 없으므로 그 기능은 자체 fixture로 검증한다. 해당 공개 자료의 실데이터 검증으로의 승격은 금지한다.

### 4.3 운영 자료 및 접근 조건

| 자료·출처 | 접근·이용 조건 | 검증 가능 / 불가능 |
|---|---|---|
| CMA CGM DCSA Track & Trace v2.2.0 API, 2025-02-21 업데이트 https://api-portal.cma-cgm.com/products/visibility?summaryId=operation.trackandtrace.v1 | API key로 일부 장비 이벤트, OAuth2와 예약 관련 권한으로 추가 비공개 이동 데이터 접근; 공개 API 설명은 무조건 이용 가능한 과거 전체 원자료 아님. 재사용 라이선스 not found | 장비 이벤트와 운송 이벤트 API 설계; 실제 트랙터 ID 및 결합 전체 이력 not found |
| APM Terminals Container Event History https://developer.apmterminals.com/api/6 | API 서비스 안내; 컨테이너 ID 기반 이벤트와 시각 제공 설명. 모든 터미널의 공개 데이터 덤프·사용료·재배포 조건 not found | 컨테이너 하역/적재/야드 이동의 관측 방식. 실제 도로 트랙터 매핑 및 전체 풀 재생 불가 |
| 미국 Surface Transportation Board Rail Service Data https://www.stb.gov/reports-data/rail-service-data/ ; terminal dwell https://opendata.stb.gov/pages/average-terminal-dwell-time-visualization-multi-series-new/ | 공공 주간 보고 및 시계열 파일. dwell은 해당 터미널의 총 car-hours / car count. 철도회사별 산식 차이 유의; 일부 긴급자료 수집은 2023년 종료 | 장소별 평균 dwell과 수급 불균형의 대조; 개별 기관차-화차 결합 이력 없음 |
| STB Public Use Waybill Sample https://www.stb.gov/reports-data/waybill/ | 연도별 공개용 표본, 원본 confidential Waybill과 구별; 2021년 표본규칙 변경 | 수요 및 물류 흐름의 집계 검증; 결합 이벤트 또는 트레일러별 재사용 주기 추적 불가 |
| Bay Wheels https://www.lyft.com/bikes/bay-wheels/system-data ; 이용약관 https://baywheels-assets.s3.amazonaws.com/data-license-agreement.html | 2022-01-11 라이선스: 적법한 분석 허용, 독립 데이터셋으로 재호스팅·배포 등 제한 | 시간·정거장 수요 패턴, hold-out 기반 재고구간 실험; 재배치 트럭과 자전거의 매칭 이력 not found |
| OCEL Logistics v3 https://doi.org/10.5281/zenodo.18373888 | 공개 합성 모델·로그, 구체 라이선스 확인 필요 | 여러 객체의 시각 및 관계 재생 테스트; 자동차 실제 성능 검증 아님 |

판정: 독립적인 tractor_id·trailer_id·freight_id, 실제 각 stop의 적재/하역, coupling/uncoupling, 준비/예약/회수 이벤트 및 야드·도크의 관측가능 상태가 모두 있고 합법적으로 재생 가능한 공개 실제 원자료는 **not found**. 위 대체 자료로 실제 최적 수량을 맞췄다고 주장할 수 없다. 논문 원자료와 단순 공개 서지는 구분한다.

## 5. (e) 재현 가능한 비교: 합성 반증 시험과 실제 보드 실험

### 5.1 KPI 분모와 기다림 귀속을 엄격하게 분리

[TAKT 제안] \(H\) [hours]의 공통 관측창에서 \(R_k(t)\)는 트랙터가 수요 작업을 수행할 수 있고 트레일러 외 필수 요건이 만족된 상태, \(E_k(t)\)는 그 작업에 적합하고 즉시 교환 가능한 트레일러 존재 지표다.

\[
W_T=\sum_{k=1}^{K}\int_0^H1[R_k(t)=1,E_k(t)=0]\,dt,\quad
\overline{N}_{wait}=W_T/H,\quad
F_{wait}=W_T/(KH).
\]

단위: \(W_T\) tractor-hours, \(\overline N_{wait}\) 평균 waiting tractors, \(F_{wait}\) 전체 보유 tractor-hours 대비 비율. 근무시간 대비 비율을 사용한다면 분모를 \(\sum_k H^{shift}_k\)로 별도 보고하고 위 지표와 섞지 않는다. 분모가 0이면 NA. 미리 약속한 작업이 없거나 다른 병목 때문에 움직일 수 없으면 순수 트레일러 대기에서 제외한다. 여러 제약이 동시에 실패한 경우 block_mask로 별도 저장하고, 같은 상태를 복제하여 트레일러 제약 하나만 풀었을 때 실제 출발 가능해지는지를 검사한다. 준비되었지만 배차기가 의도적으로 기다린 경우는 정책 대기다.

트레일러-days/move에 대해서는 일반 보고서의 occupied-days 지표를 보완하여 **보유량 전체**와 실제 점유량의 두 지표를 분리한다.

\[
TDM_{\mathrm{pool}}=\frac{\int_0^H P(t)\,dt}{24\,M_H},\quad
TDM_{\mathrm{busy}}=\frac{\sum_r\int_0^H 1[\text{occupied}_r(t)]\,dt}{24\,M_H}.
\]

\(P(t)\)는 운용/비용 계상 범위의 총 보유 트레일러 [trailers], \(M_H\)는 창 안에서 완료된 loaded trailer moves [moves], 단위 trailer-days/loaded move. 일정 보유수 \(P\)라면 분자는 \(PH/24\). 빈 이동은 별도 계수하고, 복수 화물 배송을 각 화물 개수로 쪼개 분모를 늘리지 않는다. 물리 이동 완료와 고객 물품 인수 완료 및 작지 완료는 각각 다른 시각이다. \(M_H=0\)이면 NA와 0 moves를 보고한다. 임대·유휴·정비 상태를 전체 자산 비용 지표에 포함할지 사전 고정한다. 운영 점유의 정의는 preload 예약부터 해제까지로 명시한다.

위 유한 창 적분은 실제 관측된 asset-time을 집계하는 **정확한 회계량**이며 창 안에서 종료되지 않은 사이클을 포함하는 것이 맞다. 별도의 완전 사이클 평균은 우측 검열을 처리해야 한다. 미완료 사이클을 무조건 버리면 장기 체류를 놓칠 수 있다. 창 말미 미완료 주문·빈 트레일러 위치를 따로 보고하고, 완료된 이동만 세는 분모를 이용한 지표의 개선이 backlog 악화로 만들어지지 않았는지 검토한다. 이 설계의 이웃 분야 근거: 화차 기간 경계 연결 https://doi.org/10.1007/s10696-024-09556-8 ; censored survival 분석 https://www.gsb.stanford.edu/faculty-research/publications/conformalized-survival-analysis ; STB car-hours 집계 https://opendata.stb.gov/pages/average-terminal-dwell-time-visualization-multi-series-new/ .

### 5.2 실행한 작은 재현 사례: 합성 A-B 루프

아래 입력은 **설명 및 회귀 시험을 위해 본 보고서가 정한 합성 수치**다. 외부 공장 관측이 아니며 외부 출처는 해당 없음. 방법의 참고 연구는 https://doi.org/10.1016/j.cie.2024.110566 ; https://doi.org/10.1016/j.ejtl.2024.100147 이다. 시간은 hours, 지평 48 h(30초 기준 5760 ticks), 트랙터 1대 고정, 10개 동일 loaded move 요청 \(r=2,6,\ldots,38\), 인수 기한 \(r+8\). 주문 \(r-1.5\)부터 화물 준비 및 프리로딩 가능, 프리로딩 1.5 h, 각 방향 주행 1 h, 각 hook/drop 0.25 h. A에서 loaded trailer 출발 준비 후 1.5 h에 B drop 완료(결합+주행+분리). B에서 empty trailer를 확보 후 1.5 h에 A return 완료(결합+주행+분리). 하역 완료 B drop+d에서 empty 사용 가능. 초기에는 A에 a대, B에 b대의 empty trailer, FIFO 및 동일 ID를 사용한다. 다른 자원은 항상 준비된 것으로 가정하고 트랙터 교대/법규, 도크 제약은 생략한 합성 모형이다. 이 가정이 실제 보드의 규칙이라는 뜻은 아니다.

baseline C0는 고정 1:1 (A=1, B=0)로 사실상 같은 trailer를 하역 후 회수해야 한다. C1은 같은 교환 정책에 P=2, A=1/B=1. C2는 정상 훈련 조건에서 대기 0 및 10/10 정시 인수를 만족하는 가장 작은 P, A=2/B=1. held-out B 하역 지연은 d=3 h 대신 d=6 h로 바꾸고 그 외 동일하게 유지한다. C2는 정상 조건에서 고정한 결과 그대로 적용한다. C3은 held-out 결과를 본 뒤의 사후 진단 팔 A=2/B=2로, held-out 통과를 입증하는 모델로 세지 않는다.

실행에 사용한 Python 표준 라이브러리 코드(외부 데이터 불필요; 보고서와 함께 그대로 재생 가능). 미래 이벤트 계산은 시뮬레이터의 결정론적 사건 예약을 위한 것이며 운영 정책은 요청 순서와 가장 먼저 실제 준비되는 자산을 선택한다. 미래 실제 하역시간을 비교하여 다른 주문의 우선순위를 바꾸지 않는다. 겹치는 프리로딩·하역을 허용하며 작업 서버의 제한은 생략했다.

~~~python
import heapq as h

def run(a, b, d, H=48):
    A = [(0, i) for i in range(a)]
    B = [(0, i) for i in range(a, a+b)]
    h.heapify(A)
    h.heapify(B)
    now = 0
    waits, rows = [], []
    for j, r in enumerate(range(2, 39, 4)):
        x, i = h.heappop(A)
        pre = max(x, r-1.5)
        ready = pre+1.5
        base = max(r, now)
        s = max(base, ready)
        waits.append((base, s, 'A'))
        drop = s+1.5
        rel = drop+d
        h.heappush(B, (rel, i))
        q, k = h.heappop(B)
        end = max(drop, q)
        waits.append((drop, end, 'B'))
        now = end+1.5
        h.heappush(A, (now, k))
        rows.append((r, drop, rel, now))
    w = {z: sum(max(0, min(H,y)-max(0,x))
                for x,y,n in waits if n == z) for z in 'AB'}
    moves = sum(drop <= H for r,drop,rel,now in rows)
    ot = sum(rel <= r+8 for r,drop,rel,now in rows)
    ret = sum(now <= H for r,drop,rel,now in rows)
    tdm = (a+b)*H/24/moves if moves else None
    return w, moves, ret, ot, tdm, rows

for d in (3, 6):
    for a,b in [(1,0),(1,1),(2,0),(2,1),(1,2),(2,2),(3,1)]:
        print(d, a, b, run(a,b,d)[:-1])
~~~

실행 결과(본 조사에서 실제 Python 실행, 독립 외부 검증 아님). A의 대기는 요청·트랙터 준비 이후 해당 loaded-ready trailer를 기다리는 시간이고, B는 drop 이후 사용 가능한 empty trailer를 기다리는 시간이다. A의 늦은 프리로딩에는 빈 장비 부족에 의한 적재 지연이 포함된다. 이는 제한된 합성 사례에서의 '필요 상태의 트레일러 대기'이며, 실제 모델에서 적재 공정/도크 대기와 동일하다고 가정하면 안 된다. B에서 같은 dropped trailer의 하역이 끝나길 기다리는 시간도 반환용 empty trailer의 가용성 대기이며 별도 사유 코드를 남겨야 한다.

| 케이스 | P (A,B) | A wait h | B wait h | 평균 waiting tractors (합/48) | loaded moves/10 | empty returns/10 | 정시 인수/10 | TDM_pool trailer-days/loaded move |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 훈련 C0 | 1 (1,0) | 9 | 18 | 0.5625 | 6 | 6 | 2 | 0.3333 |
| 훈련 C1 | 2 (1,1) | 12 | 0 | 0.2500 | 10 | 10 | 8 | 0.4000 |
| 훈련 C2 | 3 (2,1) | 0 | 0 | 0 | 10 | 10 | 10 | 0.6000 |
| 훈련 공간 대조 | 2 (2,0) | 0 | 23.5 | 0.4896 | 8 | 7 | 2 | 0.5000 |
| held-out C0 | 1 (1,0) | 6 | 26.5 | 0.6771 | 5 | 4 | 1 | 0.4000 |
| held-out C1 | 2 (1,1) | 12 | 6 | 0.3750 | 9 | 9 | 2 | 0.4444 |
| held-out C2 고정 | 3 (2,1) | 0 | 14 | 0.2917 | 10 | 10 | 2 | 0.6000 |
| held-out 공간 대조 | 3 (1,2) | 12 | 0 | 0.2500 | 10 | 10 | 2 | 0.6000 |
| held-out C3 사후 진단 | 4 (2,2) | 0 | 0 | 0 | 10 | 10 | 10 | 0.8000 |

재현 결과가 말하는 것: 정상 케이스에서 한 대 더 보유하는 것뿐 아니라 A/B 배치가 중요하다. C2는 C0보다 대기가 줄고 인수가 개선되었지만 TDM_pool은 증가했다. 고정 C2는 held-out에서 정시 인수 2/10으로 떨어지고 14 tractor-hours의 기다림이 발생한다. 4대를 확보한 C3는 개선을 보이지만 후향적 진단 결과다. 따라서 '정상 평균에 맞춘 한 번의 산정으로 모든 운용 조건에 충분하다'는 가설은 이 반례에서 실패한다. C0가 TDM_pool이 가장 낮다고 좋은 운영인 것은 아니다(작은 분모, 부족 및 낮은 서비스 수준 함께 존재). 정시율과 대기를 함께 보고하는 이유다. 이 수치는 재현용 가정에만 유효하며 특정 산업에서의 3:1, 4:1 적정 비율을 주장하지 않는다.

### 5.3 실제 TAKT 보드에서의 사전 등록 실험

실제 엔진에서는 다음 팔을 동일 demand stream과 이름 붙인 독립 난수 스트림(작지, 주행, 처리, 고장 등)에 적용한다. seed가 같아도 정책의 이벤트 순서 변화 때문에 하나의 순차 RNG 호출 수가 달라질 수 있으므로 외생 요인은 (scenario, entity, event sequence)로 키를 고정한다. 실험 설계 제안이며 코드베이스에 구현되어 있다고 주장하지 않는다.

| 팔 | 개수·배치 및 정책 | 분리할 효과 |
|---|---|---|
| B0 | 현재 트랙터-트레일러 결합 정책, \(K=P\) 또는 현행 보유비율 그대로 | 기준판 |
| B1 | 동일 K,P에 분리/교환만 허용, 초기 배치·예약 규칙 사전 고정 | 분리 자체의 효과 |
| B2 | K 고정, P·종류별 초기 배치 탐색, 교환정책 B1 고정 | 보유량/공간 배분 효과 |
| B3 | B2 수량 고정, 재고 하한/상한과 회송 활성 | 동적 공간 불균형 제어 효과 |
| B4 | K·P·배치 및 교환을 비용/서비스 제약 하에서 공동 선택 | 결합된 계획의 효과 |
| B5 | B4에서 분포 예측/적응 기능만 교체 | 최신 통계·ML의 순효과 |

훈련 Leipzig에서 정책·수량을 고정하고, 다른 공장 연결 구조의 Mlada Boleslav 또는 Asan 등은 별도 hold-out으로 사용한다(사용 가능한 실제 판 구성은 프로젝트에서 확인). 추가로 동일 평균 체류이되 분산 및 공장 간 상관성이 다른 충격, 교대 동시 종료, preload 시간 변화, B 야드 폐쇄, 유형 불일치, 임대 금지 등을 합성 hold-out으로 둔다. 각 판에서 모든 비교 팔의 지평과 초기 재고 정책, 수요, 교환 가능 장소 및 법규 프로파일을 사전 고정한다. 예측 모델에는 hold-out의 실제 미래 이벤트를 노출하지 않는다. 적재 화물은 트레일러에 남으며 트랙터가 분리되었다는 이유로 화물이 옮겨가지 않는다.

다음 검사들을 모든 stop 또는 결합/분리 직후 시행한다. [TAKT 제안; 객체 관계 구조의 출처 https://arxiv.org/abs/2403.01975 및 호환성 할당 근거 https://doi.org/10.1007/s10696-024-09556-8 ]

- 자산 ID 유일성, 같은 시각 두 위치에 존재하지 않음, 각 tractor/trailer 쌍의 일대일 결합, 함께 이동하는 동안 동일 위치 및 시각. 화물이 다른 트레일러로 옮겨지는 경우 transfer event와 용량 확인 필수.
- \(M_r^+=M_r^-+\sum m_{\rm pick}-\sum m_{\rm drop}\), \(V_r^+=V_r^-+\sum v_{\rm pick}-\sum v_{\rm drop}\). \(M\) [kg], \(V\) [m³]; \(0\le M_r^+\le Q_r^M\), \(0\le V_r^+\le Q_r^V\). 부피·중량만으로 입체 배치 및 하중 분포를 보장하지 않으므로, 위치·무게중심·축하중·적재 접근성은 별도 물리 검사. 실제 허용치와 장비별 형상 not found. 검증하지 않은 경우 완전한 물리적 feasible 상태로 승격 금지.
- 화물별 선행 픽업/후행 인도, 할당된 주문 release 및 방문 time window, 결합 준비/작업 지속시간, yard/dock capacity, 운전자 및 법규 조건을 재검사. 미래 정차점 전체에 대해서는 검증된 경로만 실행하고, 예측 상태가 변하면 다시 검사.
- freight 인수, loaded move 완료, empty move 완료, 트랙터와 트레일러의 상태 구간 적분이 독립 원장에서 일치하는지 확인. 종단 미완료·초기 자산 점유·자산 수 보존을 별도 검산.

경제성은 실제 엔진의 총비용 원장과 함께 측정한다. 유한 지평에서 아직 종료되지 않은 지각 작업의 비용 누락 가능성은 프로젝트 브리프에 제기된 내부 이슈이므로 기존 원장과 별도로 accrued tardiness 및 overdue backlog를 공개하고 어떤 원장이 판정에 쓰였는지 기록한다. 종료 시 미완료 주문을 제거해 비용을 줄이는 팔은 채택하지 않는다.

### 5.4 독립 검증 및 실패 판정

짝 비교에서 시드 \(i=1,\ldots,N\)마다 \(d_i=Y_{B4,i}-Y_{B0,i}\), \(\bar d=N^{-1}\sum_i d_i\), \(s_d^2=(N-1)^{-1}\sum_i(d_i-\bar d)^2\)를 기록한다. \(Y\)는 사전 정한 한 KPI, \(d_i,\bar d,s_d\)의 단위는 해당 KPI와 동일. 독립 시드 간 표본에 대해 평균 차이의 불확실성을 짝 t 구간 \(\bar d\pm t_{N-1,1-\alpha/2}s_d/\sqrt N\) 또는 seed-level paired bootstrap으로 보고한다(통계적 정의 및 적용 제안; 분포 및 독립 가정 명시). 각 요청을 독립 표본처럼 처리하지 않는다. 같은 서비스 조건에서 TDM 비교, 같은 P에서 기다림 비교, 다른 P에서 총비용 차이를 각각 분석한다. 최초 예비 표본은 분산 추정에만 사용하고 hold-out을 보기 전에 허용 마진·시드 수·정지 규칙을 확정한다.

또한 최소 수량 정책이 실패할 지평의 확률 \(p_f=\Pr(\text{one or more specified trailer-related feasibility failures in }[0,H])\)를 별도 측정한다. 독립 hold-out 지평 N개에서 실패 0이라면 단측 정확 이항 95% 상한은 \(1-0.05^{1/N}\)이다(모든 관측에서 실패가 없을 확률 \((1-p_f)^N=0.05\)를 역산한 자체 계산). 예를 들어 N=15이면 약 18.1%, N=59이면 약 4.95%. 15개 무실패를 5% 이하 보증으로 읽으면 안 된다. 독립 지평이 아닐 경우 이 계산은 적용되지 않는다.

실패(채택 보류 또는 반증) 판정은 다음과 같이 사전에 선언한다. 정확한 마진은 프로젝트 의사결정자가 확정해야 하며 보편적 산업 기준은 **not found**.

| 검증 가설 | 무효화 또는 보류할 결과 |
|---|---|
| 분리 모델의 물리·논리 정확성 | 이중 결합, 화물 순간이동, 용량 또는 선후관계 위반이 하나라도 발생 |
| 필요 수량 산정의 전이성 | 고정된 C2 같은 정상 훈련 정책이 새 체류·공간 조건에서 허용 shortage/정시 기준을 반복적으로 초과 |
| 대기 원인 귀속 타당성 | 트레일러만 풀어도 출발하지 못하는데 trailer-only wait로 기록, 또는 개선이 dock/driver/freight 대기 재분류에 불과 |
| 동적 재배치 가치 | 동일 P,K 및 서비스 수준에서 감소한 대기보다 회송 비용·도크 혼잡·라인 지연이 더 커지고 사전 비용 마진을 위반 |
| 경제적 수량 분리의 유용성 | 허용 서비스 조건을 만족하는 후보들에서 총비용/대기 개선의 불확실성이 너무 커 우월성 입증 실패; 낮은 TDM만으로 성공 판정 금지 |
| 최신 예측기 가치 | simple empirical quantile 대비 held-out coverage 및 shortage/비용이 개선되지 않거나 예측의 이익이 미래정보 사용으로만 생김 |

## 6. 적용 우선순위 및 한계

P0: 객체 및 결합/분리/화물 처리의 식별자·시간 관계, 정차 후 검증기, 총 보유 trailer-days와 대기 사유 기록을 먼저 구축한다. P1: 트랙터 고정·트레일러 수량과 배치의 탐색, 재고구간 기반 회송 및 합성 충격 시험. P2: 공동 최적화 및 임대/소유 비용 비교. P3: 실제 telemetry가 확보된 후 검열·분포 이동을 고려한 예측기 및 외부 실측 보정. 이 우선순위는 연구자가 제안한 프로젝트 의사결정이며 실험적으로 정해진 최적 개발 순서가 아니다.

조사 한계: 기존 원문을 GitHub에서 직접 확인했고 새로운 논문·기관 자료를 웹 검색했다. Springer 철도 논문과 OCEL 자료, JMLR 연구 등은 원문 HTML 또는 공식 자료를 열어 읽었다. 일부 Elsevier 논문, Zenodo 페이지, ROSA P 보고서는 403/429/캐시 오류 때문에 전체 본문 또는 원자료를 직접 확인하지 못해 공개 초록·공식 메타데이터에서 확인되는 주장만 사용했다. 공개 원자료를 내려받아 통계 재현한 것은 아니며, 위 Python 시험은 합성 모델에서 실행했다. 라이선스가 확인되지 않은 파일은 재배포하지 않는다. 2021–2026 문헌에 집중했으며 2020 회수자산 논문은 비교를 위한 선행연구 한 편으로만 포함했다. 문헌의 계산적 효과 크기, 가정된 원가 및 기간은 자동차 트레일러 교정값이 아니다.

## 7. 이웃 분야 관점에서 무엇을 바꾸는가 → 근거 매핑

| TAKT에서 바꿀 것 | 직접 지원하는 출처 URL |
|---|---|
| 별도 수량·종류 및 호환성, 공동 경로/배치 최적화 | https://doi.org/10.1007/s10696-024-09556-8 ; https://doi.org/10.1016/j.jrtpm.2026.100597 |
| 프리로딩부터 반환까지 확률적 상태와 회송 시나리오 | https://doi.org/10.1016/j.cie.2024.110032 ; https://doi.org/10.1016/j.cie.2024.110566 |
| 공장별 재고 목표 구간 및 rolling decision | https://doi.org/10.1016/j.ejtl.2024.100147 ; https://doi.org/10.1016/j.tre.2024.103603 ; https://doi.org/10.1016/j.ejor.2021.06.014 |
| 물리적 보유와 사용권 분리, 회수 및 공동 관리 | https://doi.org/10.1016/j.seps.2022.101504 ; https://ideas.repec.org/a/eee/transe/v205y2026ics1366554525004806.html |
| 체류 예측과 우측 검열, 지평 단위 위험 검증 분리 | https://proceedings.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://jmlr.org/papers/v25/22-1218.html ; https://www.gsb.stanford.edu/faculty-research/publications/conformalized-survival-analysis |
| 두 KPI에 전체 pool-days, node별 대기, 종단 backlog를 추가 | https://doi.org/10.1007/s10696-024-09556-8 ; https://opendata.stb.gov/pages/average-terminal-dwell-time-visualization-multi-series-new/ |
| tractor–trailer–freight 객체별 관계 및 실제/예정/기록 시각 분리 | https://arxiv.org/abs/2403.01975 ; https://ref.gs1.org/epcis/AssociationEvent ; https://dcsa.org/standards/track-and-trace |
| 공개 합성 replay, 실제 동기화 관측 연구와 검증 등급 분리 | https://doi.org/10.5281/zenodo.18373888 ; https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://rosap.ntl.bts.gov/view/dot/93540 |
| 별도 실제 트랙터·트레일러·화물 이벤트 전체 공개 데이터 | **not found**; 제한된 실제 연구 https://rosap.ntl.bts.gov/view/dot/93540 및 권한형 API 사례 https://api-portal.cma-cgm.com/products/visibility?summaryId=operation.trackandtrace.v1 |
