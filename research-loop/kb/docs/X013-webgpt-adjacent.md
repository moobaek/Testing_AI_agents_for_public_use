---
id: X013-webgpt-adjacent
question_id: X013
domain: logistics
source: webgpt-adjacent
title: 공유 부품 재고의 분리 역설
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #13 — 동일 부품을 두 조립 공장이 공유하는 경우에도 무조건 합쳐 쓰는 편이 유리한지 검증할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X013 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X013 연구 보고서 — 공용 부품의 전용권·차용·동적 배분: 이웃 분야와 2021–2026년 연구 동향

조사 기준일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류 DES. 조사 방식: 기존 GitHub 보고서 열람, 일반 웹 검색, 출판사/저자·대학 저장소/공식 오픈소스 문서 확인, 별도 수식 유도 및 소형 사례 열거. Deep Research 미사용.

## 0. 요약 — 이웃 분야가 바꾸는 판단

**제약된 보충 예산에서 가상 전용권 또는 제한 차용은 현행 무제한 공유 휴리스틱을 이길 수 있다. 그러나 그 이득을 설명하는 핵심은 물리적 소유권이 아니라 시간에 따른 기회비용, 완성 키트의 우선순위, 미래 수요를 위한 보호량, 사용하지 않은 보호권의 해제이다.** 동일한 정보와 실행 가능 행동 아래 최적의 자유 공유는 전용권 정책을 모방할 수 있다. 따라서 실험은 현재 공유 vs 분리뿐 아니라 상태에 따른 보호량을 가진 공유, 미래의 기회비용을 고려하는 공유와 비교해야 한다. 이 포함관계는 일반 보고서의 수학적 결론을 계승한다.

2021–2026년 추가 조사에서 특히 중요한 발견은 다음과 같다.

- 2021년 MTS 조립 연구는 ATO에서 성립하는 배분 규칙의 지배관계가 MTS까지 이어지지 않음을 확인했다. 기대 완제품 백오더 비용을 최소화하는 FRFS가 표준 FCFS 대비 재고·백오더 비용을 평균 8.2% 절감한 수치가 보고됐다. https://doi.org/10.1007/s43069-021-00067-y
- 2022년 온라인/2023년 권호의 ATO 연구는 고정 base-stock 대신 다단계 확률계획의 재고·백오더 목표를 추적하는 제어법을 제시한다. 공용품 리드타임이 길면 완화 문제의 비용 하한에 실제 정책이 도달하지 못하는 사례도 있다. https://doi.org/10.1287/stsy.2022.0099
- 2025년 W형 ATO의 제어 연구는 상태 의존 재고 배급 임계값을 도출하고, 두 휴리스틱의 평균 최적성 손실을 각각 약 2%, 1%로 보고했다. 이는 비대칭 지각/백오더 가치를 고려한 동적 보호의 근거이지 전용 창고의 근거는 아니다. https://doi.org/10.1080/00207543.2024.2443496
- 클라우드 배치 스케줄러 Kueue의 nominalQuota, borrowingLimit, lendingLimit, 논리 예약과 물리 실행의 이단계 검사, all-or-nothing admission은 TAKT의 구현을 구체화하는 데 적합하다. 소모성 부품은 CPU처럼 회수할 수 없으므로 선점은 이식하지 않는다. https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/ ; https://kueue.sigs.k8s.io/docs/concepts/admission/ ; https://kueue.sigs.k8s.io/docs/concepts/all_or_nothing/
- 2024년 캐나다 병원 재고 재분배의 실제 관측에는 상당한 폐기 회피 효과와 운송 지연에 따른 실패가 모두 기록돼 있다. 전용된 재고를 다른 장소로 옮기는 것은 장부의 권리 이전과 달리 비용·시간·품질 제약이 있는 작업임을 보여준다. https://doi.org/10.1111/trf.17876
- 2021–2025년 온라인 광고 및 푸드뱅크의 연구는 효율성과 공정한 서비스의 목표를 분리하고 기회비용 또는 적응형 보호구간을 사용한다. 2026년 온라인 소매 연구는 초기 재고 위치와 이후 배분을 묶어 평가해야 함을 수학적으로 보인다. https://proceedings.mlr.press/v139/balseiro21a.html ; https://doi.org/10.1287/opre.2022.2397 ; https://doi.org/10.1287/opre.2024.0983
- 2025년 재고 제어 학습법과 2026년 공개 재고 벤치마크의 새로운 방향은 알고리즘보다 먼저 상태·행동·정보·보상·KPI 계약을 고정하고 계산비용까지 비교하는 것이다. https://doi.org/10.1016/j.ejor.2025.01.026 ; https://arxiv.org/abs/2605.11355

판정: **동적 가상 보호권 + 제한 차용은 실험 가치가 높다. 영구 전용 및 물리 격리는 우선권이 없다. 실제 TAKT에서의 효과는 not found.** 새 사례에서는 총 완료 작지가 증가하고 기말 잔량도 없지만 판별 정시율이 악화되는 경우까지 확인했다. 완료율 하나만 개선한 결과로 채택하면 안 된다.

## 1. 선행 보고서와 이번 조사 범위

기존 파일을 GitHub master에서 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md (열람한 blob SHA da2ff4a12ccc41f72475e2fca42a7355c436eee8). 이 파일에 이미 포함된 Deza 등의 2018/2020년 주기 검토 ATO, Liang 학위논문의 Zhang/IBM 예산별 표, 고전 공용화·FCFS·위험 풀링, 가상 권리와 보존식, SAP 보호, Gioia 등의 공개 ATO 코드, 짝 시드 설계를 반복하지 않는다.

출발 링크 재확인: Deza, Huang, Liang, Wang (2018), Annals of Operations Research 265, 29–46, https://ideas.repec.org/a/spr/annopr/v265y2018i1d10.1007_s10479-017-2507-2.html ; https://doi.org/10.1007/s10479-017-2507-2 . 서지·초록을 확인했다. 두 번째 출발 링크 https://www.sciencedirect.com/science/article/pii/S0166218X19302082 는 403으로 직접 열람 실패. 기존 보고서의 DOI https://doi.org/10.1016/j.dam.2019.04.004 를 참조하되 이번 조사에서 전문을 새로 검증했다는 주장은 하지 않는다. 해당 논문의 새로운 수치·코드: not found.

본 보고서에서 [확립]은 특정 수학 모형의 증명 또는 문서상 구현 확인, [수치]는 저자의 모의실험·수치실험, [관측]은 실제 사례의 관찰, [제안]은 TAKT에 대한 본 조사 자체 설계, [미확인]은 근거 미확보를 뜻한다. 실제 운송 망의 BOM, 계약, 제약, 정책 소스와 시뮬레이터는 이번 조사에서 실행하거나 검증하지 않았다. 공개 논문과 내부 기록을 혼용하지 않는다.

## 2. 이웃 분야와 우리 문제의 대응 관계

| 분야 | 희소 자원 | 경쟁자/완료 단위 | 이전할 설계 | 이전하면 안 되는 전제 | 근거 |
|---|---|---|---|---|---|
| MTS·ATO 생산제어 | 공용/전용 구성품, 생산 용량 | 제품 수요, 완성 키트 | 상태 의존 보호, 목표 추적 | 순간 조립, 무한 기간, 자유로운 생산 중단 | https://doi.org/10.1007/s43069-021-00067-y ; https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1080/00207543.2024.2443496 |
| 온라인 광고·수익관리 | 유한 광고 예산·노출·수용량 | 순차 요청 | 한계 기회비용, 예산 속도, 서비스 제약 | 주문 거절/삭제, 독립 수요, 재사용 자원 가정 | https://doi.org/10.1287/opre.2021.2242 ; https://proceedings.mlr.press/v139/balseiro21a.html |
| 온라인 소매·음료 운송 | 여러 창고 재고, 사전 적재량 | 다품목 주문, 트럭 | 공급 위치와 배분을 함께 평가, 주문 단위 계획 | 모든 주문 즉시 출고, 손실판매, 자유로운 차량 변경 | https://doi.org/10.1111/poms.13742 ; https://doi.org/10.1287/mnsc.2023.00357 ; https://doi.org/10.1287/opre.2024.0983 |
| 클라우드 배치 | CPU/GPU/메모리, 위치와 유형 | 여러 작업 큐, gang workload | 명목량·차용/대여 상한, 논리-물리 검사, 부분 예약 방지 | 이미 소비된 부품의 선점·회수 | https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/ ; https://kueue.sigs.k8s.io/docs/concepts/all_or_nothing/ |
| 병원·혈액 | 호환 제품과 분산 재고 | 환자/병원 | 실물 이전 성공 여부, 호환성, 이전 지연, 반대 사례 기록 | 임상 우선순위, 유효기간, ABO 대체 규칙을 자동차에 복사 | https://doi.org/10.1080/24725579.2024.2396848 ; https://doi.org/10.1111/trf.17876 |
| 푸드뱅크 | 기간 내 소비되는 제한된 식량 | 순차 방문 집단 | 보호구간 및 낭비/공정성 경계 | 분할 가능 자원, 효용함수, 공정성 정리의 수치 전용 | https://doi.org/10.1287/opre.2022.2397 |
| 통계·ML | 불확실한 미래 수요와 정책 계산예산 | 예측/제어 후보 | 예측구간 보정, 공통 난수 후보 평가, 실행가능 행동 투영 | 예측 coverage를 OTIF로 간주, 학습 보상으로 장부 교체 | https://jmlr.org/beta/papers/v25/22-1218.html ; https://doi.org/10.1016/j.ejor.2025.01.026 ; https://doi.org/10.1093/imaman/dpae031 |

### 2.1 정보와 권리의 구체적 의미

[제안] 진짜 공용품은 두 공장의 승인된 BOM에서 같은 실물을 사용할 수 있는 품목·리비전·품질 승인 조합이다. 공장 전용품은 양쪽의 승인 집합 교집합에 들지 않는 물품이다. 공유 가능한 위치와 운송 시간창이 존재해야 경합이 성립한다. 명칭이 같은 제품이나 품목군으로 추론하지 않는다. 사용자의 현재 엔진은 입고 후 (공장, 품목) 수량을 저장하며 물리 lot ID를 유지하지 않는다는 내부 brief(00-PROJECT-BRIEF.md, 공개 URL 없음)를 전제로 한다.

위치 l, 품목 i의 사용가능 실재고 I_li [개], 공장 p의 가상 전용권 R_lip [개], 자유량 F_li [개]를 구분한다. 실재고 식은 $I_{\ell i}=F_{\ell i}+\sum_p R_{\ell ip}$ 이다. 가상 전용은 합법적 우선 인출 권리이지 개별 실물의 소유 증명·로트 추적·부품 호환성 변경이 아니다. 이미 공장에 들어간 부품을 다른 공장 재고로 순간 이동시키지 않는다. 물리 earmarking은 별도 상태와 취급·운송비를 요구한다. 대응하는 구현 근거: https://kueue.sigs.k8s.io/docs/concepts/admission/ ; https://doi.org/10.1111/trf.17876 .

예산의 두 종류를 명시한다. 재고 투자 예산 $\sum_i c_i S_i\le B$ (c_i: 화폐/개, S_i: 개)는 주기 ATO의 설계 예산이고, 기간 보충 예산 $\sum_{t,i}c_i u_i(t)\le B_H$ (u_i: 발주/보충 개수)는 운영 예산이다. 동일 예산이 동일 SKU별 실재고를 뜻하지 않으므로 첫 실험은 초기 위치별 물량과 외생 공급을 고정하고 두 번째 실험에서만 동일 상한 아래 구매 및 보충 위치를 조정한다. 구매 단가 또는 구매 한도가 엔진에 없는 경우 임의 비용률을 기존 장부에 추가하지 않는다. 보충 제약은 별도의 실험 조건이다. 초기 위치와 배분 결합의 연구 근거: https://doi.org/10.1287/opre.2024.0983 ; https://doi.org/10.1016/j.ejor.2026.01.043 .

정책이 사용하는 정보 $\mathcal F_t$는 공개 작지의 출시·납기·잔량·BOM, 물리 재고·예약·이미 적재된 양, 확정 차량 일정·합법 운행 잔여시간·실제 관측 또는 허용된 예측으로 한정한다. 미래 난수의 실제 결과와 미공개 작지 목록은 숨긴다. 확정 정보, 예측 정보, hindsight oracle을 구별한다. 예측구간을 쓰는 정책과 쓰지 않는 정책에 서로 다른 외부 정보가 제공되면 그 차이를 정보 가치 실험으로 격리한다. 2026년 벤치마크의 정보 계약과 대응: https://arxiv.org/abs/2605.11355 .

## 3. 최근 제조 OR·제어: 정적인 전용량에서 상태 피드백으로

### 3.1 2021년: ATO에서 통하던 규칙도 MTS에서는 보편적이지 않다

Martin Albrecht (2021), Component Allocation in Make-to-stock Assembly Systems, SN Operations Research Forum 2(2), 1–19. https://doi.org/10.1007/s43069-021-00067-y ; 출판사 초록 https://link.springer.com/article/10.1007/s43069-021-00067-y .

[수치/부정적 결과] FRFS(First-ready-first-served)는 준비된 주문을 먼저 배분하는 접근으로, 저자가 비교한 MTS 환경에서는 ATO 문헌의 FCFS 대비 지배관계가 유지되지 않는다. FRFS에 기대 완제품 백오더 비용 최소화 우선순위를 결합한 규칙이 가장 효과적이었고 표준 FCFS 대비 평균 8.2%의 재고 보유+백오더 비용 절감을 보고했다. 생산 용량이 빠듯할수록 절감이 커졌다. 논문 전문은 구독 제한으로 not found; 시나리오별 비용, 정시율, 예산 구간 및 최적 분리율 역시 not found.

[전이] 허브의 공용품 경쟁은 ATO지만 상류 부품공장의 선행 생산은 MTS에 가까운 혼합 상황일 수 있다(내부 모델의 구체적 정책은 미확인). 따라서 '완전 키트부터 주기'를 하나의 대조 팔로 추가하되, 그 규칙이 전체 자동차 망에서 무조건 우세하다고 가정하지 않는다. 긴급 공장의 필요와 도착 시점, 상류 생산 지연을 동시에 측정한다.

### 3.2 2022/2023년: 다단계 확률계획의 목표 추적

Martin I. Reiman, Haohua Wan, Qiong Wang (온라인 2022-10-26, 2023년 3월 권호), Asymptotically Optimal Inventory Control for Assemble-to-Order Systems, Stochastic Systems 13(1), 128–180. https://doi.org/10.1287/stsy.2022.0099 ; 공개 본문 https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 .

[확립] 일반 BOM, 결정적이나 서로 다른 리드타임, 백오더가 유지되는 ATO에서 저자는 다단계 확률계획(SP)을 이용해 장기 평균 비용 하한을 만들고, 이를 추적하는 재고 포지션 및 백오더 목표를 사용했다. 가장 긴 리드타임을 증가시키는 확산 스케일에서 제어 정책의 비용과 하한의 상대 차이가 0으로 수렴한다(해당 스케일·가정에서만).

원문 식 (15)의 하한:

$$\underline C=\phi^K+\mathbf b\cdot E[\overline{\mathbf D}].$$

$\phi^K$: 원문 완화 SP (96)/(13 표기)의 최적 목적값, $\mathbf b$: 제품별 백오더 비용률, $\overline{\mathbf D}$: 가장 긴 리드타임 동안의 제품 수요 벡터, $K$: 서로 다른 리드타임 그룹 수. 원문의 비용은 장기 평균 비용률이다. 여기서 $\phi^K$를 TAKT 비용 장부의 숫자로 간주하지 않는다. 원문 §3–4, https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 .

[수치/한계] 원문 §8, Tables 5–7: 공용 부품의 리드타임이 짧은 예시와 긴 예시에서 하한 도달 가능성이 다르다. Table 7에 대한 본문은 100회 모의실험에서 공용품 리드타임이 긴 세 사례의 t값 25.08, 16.81, 33.30을 보고하며 SP 하한보다 비용이 높음을 확인한다. 짧은 리드타임 사례에서는 하한이 99.9% 신뢰구간 안에 있었다. 이는 하한과 정책 사이의 차이에 관한 결과이며 전용/공유 승패가 아니다. 해당 예산의 분리 우세 구간·TAKT OTIF 수치: not found. 출처 동일.

[제안] 공용품마다 고정 보호량 대신 목표 백오더와 도착시간창의 가용량을 연동한다. 명목 시간만이 아니라 실제 차량·휴게·도크 때문에 달라지는 합법적 보충시간을 사용한다. 초기 예산이 같아도 공용품 도착 리드타임이 길어지면 단기 해가 훨씬 부정확할 수 있으므로 스트레스 요인으로 포함한다.

### 3.3 2025년: 용량이 제한된 W 구조의 동적 재고 배급

Jianxin Fang, Mohsen Elhafsi (2025; 온라인 2024-12-26), Optimal and near-optimal control of a capacitated assemble-to-order system with component commonality and backordered demands, International Journal of Production Research 63(13), 4800–4819. https://doi.org/10.1080/00207543.2024.2443496 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2024.2443496?needAccess=true .

[확립, 제한된 모형] 제품 두 종류, 공용품 하나와 전용품 각 하나인 W 구조에 생산 용량과 서로 다른 백오더 비용을 적용한 마르코프 의사결정 모형이다. 원문 정리 3.2는 더 높은 백오더 페널티 제품을 즉시 완성할 수 있으면 만족시키고, 다른 제품은 상태 의존 임계값으로 공용품/전용품의 할당 여부를 판정하는 구조를 제시한다. 네 개의 휴리스틱 중 H2는 공용품 생산 완료 시점부터 배급을 고려하고 H3는 제품별 분해를 통해 상태에 의존하는 임계값을 계산한다. [수치] H2/H3의 평균 최적 정책 대비 손실은 각각 2%와 1%였다. 동일 DOI의 출판사 검색 본문/초록에서 확인. 직접 본문 열기에서는 403이 발생했으므로 전체 표의 독립 재현은 not found.

[제안] 실제 TAKT의 유한 기간 상태 s_t에는 실재고, 전용권, 운송 중 양, 작지, 라인 상태, 운전자 휴식 카운터 및 현재 시간까지 포함한다. 사용자 기존 장부에 해당하는 단위 시간/이벤트 비용 c_t를 이용한 유한기간 Bellman 표현은

$$V_t(s)=\min_{a\in A(s,\mathcal F_t)} E[c_t(s,a,\xi_{t+1})+V_{t+1}(s_{t+1})\mid \mathcal F_t],\qquad V_H(s)=0$$

이다. a는 합법적으로 가능한 예약·차용·운송 선택, $\xi$는 외생 사건, V는 남은 기간의 기대 비용[화폐], c_t는 기존 장부에서 해당 구간에 실제로 청구되는 비용이다. $V_H=0$은 기존 종료 장부를 보존하는 정의이며 미완료 지각의 진단값은 별도다. 이 식은 자체 유도이고 Fang–Elhafsi의 무한기간·순간 조립 MDP를 복제한 것이 아니다. 보호량 임계값만 전이한다. 높은 백오더 단가만으로 TAKT의 우선순위를 정하지 않는다(배치 수량, 다른 부품, 납기와 정지 시간 때문에 실제 효과가 달라질 수 있다).

### 3.4 혼합 MTS/MTO와 2026년 ATO 조달

Eungab Kim (2025; 온라인 2024-07-30), Inventory rationing, admission control, and production capacity allocation in a make-to-stock/make-to-order manufacturing system, International Transactions in Operational Research 32(3), 1593–1619. https://doi.org/10.1111/itor.13521 . [수치] 이 연구는 배치·준비비·비선점 생산 및 MTS/MTO 수요군을 다루고, MDP의 최적 정책과 선형 임계값 휴리스틱의 평균 차이가 1.2% 이내라고 보고했다. 수요의 수락/거절은 모델의 일부다. TAKT 외부 수요는 거절·삭제하지 않으므로 허용 행동이 다르다. 임계값 표현만 도입하고 이익함수와 수락제어는 도입하지 않는다.

Huiyuan Pang, Lu Zhen, Shuaian Wang, Gilbert Laporte (2026), Procurement Scheduling for Assemble-to-Order Systems, European Journal of Operational Research 334(2), 604–620 (2026-10-16; 온라인 2026-01-30). https://doi.org/10.1016/j.ejor.2026.01.043 ; 저자 소속 대학의 공개 초록 및 accepted manuscript 링크 https://researchportal.bath.ac.uk/en/publications/procurement-scheduling-for-assemble-to-order-systems/ ; 공개 원고 https://purehost.bath.ac.uk/ws/files/382567856/Manuscript_and_ECompanion.pdf .

[수치] 시나리오 기반 다기간 조달·사전 재고·공급자 선택·계약 옵션·조립을 통합하고, Benders 분해를 사용한 연구이다. 대형 문제에서 한 시간 제한 내 Gurobi의 최선 발견해보다 목적값을 13.7% 개선했다. 시나리오 축소법은 기존 방법 대비 해 품질 최대 15.4% 개선과 계산 3.5배 가속을 보고했다. 공용성이 높은 품목의 사전 재고를 늘리는 제안도 있다. 이 수치는 대학 초록에서 확인한 조달 최적화 계산 성능이며 전용권의 실증치가 아니다. 세부 실험표, 원고 코드 실행, 실제 조달처 계약 조건은 이번 조사에서 확인하지 못했음(not found).

[전이] 재고 보호 효과를 검증하는 P1/P2 팔에는 새 공급처·더 많은 공용재고·계약옵션을 끼워 넣지 않는다. 단, 가상 보호로 충분하지 않을 경우 별도 '조달 포트폴리오' 가설로 검증할 가치가 있다. 개선 효과를 권리 배분이 아니라 늘어난 공급으로 설명할 수 있다면 X013의 증거가 아니다.

## 4. 경제학·온라인 배분: 예약권을 희소 자원의 기회비용으로 해석

### 4.1 순차 요청, 유한 예산, 그림자 가격

Santiago R. Balseiro, Haihao Lu, Vahab Mirrokni (온라인 2022, Operations Research 71(1), 101–119), The Best of Many Worlds: Dual Mirror Descent for Online Allocation Problems. https://doi.org/10.1287/opre.2021.2242 ; 저자 대학 https://business.columbia.edu/faculty/research/best-many-worlds-dual-mirror-descent-online-allocation-problems . 같은 저자들의 Regularized Online Allocation Problems: Fairness and Beyond, ICML 2021, PMLR 139, 630–639, https://proceedings.mlr.press/v139/balseiro21a.html ; 확장 저널판 2025, Manufacturing & Service Operations Management 27(3), 720–735, https://doi.org/10.1287/msom.2022.0212 .

[확립, 모형 한정] 순차적인 요청을 처리하면서 누적 자원 제약을 맞추기 위해 라그랑주 승수를 온라인으로 갱신하는 방법이다. ICML 논문은 독립적으로 도착하는 미지 분포의 요청과 누적 자원 제약을 다루고, 자원 소비량 전체에 비선형 regularizer를 적용한다. 온라인 광고에서 부족 공급 또는 공정성 등 별도 목표를 다루는 구조이다. 최적 hindsight 대비 sublinear regret의 보장은 논문의 가정에서만 성립한다.

[자체 유도: TAKT용 축약 문제] 의사결정창 t=1,...,T의 후보 행동 a의 예측 장부 개선액 v_t(a) [화폐], 희소 자원 사용량 벡터 b_t(a) [부품 개수, 차량 틱 등], 해당 창의 누적 사용 상한 B를 두고

$$\max_{\{a_t\}}\sum_t v_t(a_t),\qquad \sum_t b_t(a_t)\le B.$$

완화 문제의 승수 $\mu\ge0$는 각 자원 단위당 기회비용[화폐/개 또는 화폐/차량틱]이다.

$$a_t=\arg\max_{a\in A_t}\{v_t(a)-\mu_t^\top b_t(a)\},\qquad
\mu_{t+1}=[\mu_t+\eta(b_t(a_t)-\rho_t)]_+.$$

$\rho_t$는 창별 계획 사용량, $\eta$는 자원별 척도를 반영한 갱신률이다. 초기 0 또는 학습 시드 추정치를 쓰되 holdout에서 고정한다. 이 식은 단순 투영 쌍대경사 방식의 응용 제안이다. 원 연구의 복잡한 mirror descent, nonstationary 보장 등을 그대로 주장하지 않는다. $v_t$는 이미 차량 비용을 반영한 예측 개선액이면 같은 금액을 또 차감하지 않는다. $\mu$는 정책의 순위 결정용이며 실제 원장에 청구되는 비용이 아니다.

공용품 i의 위험한 지출 속도가 계획보다 빠르면 $\mu_i$를 높인다. 준비되지 않은 키트의 예약이나 낮은 가치의 선점 행동이 미래의 고가치 완성을 막는다는 가설을 검정한다. 재고 가용·위치·권리·운송 제약은 항상 하드 제약으로 별도 검사한다. 정수 작지와 이동경로의 불연속성 때문에 위 최적화는 단지 후보 순위·작은 LP 완화이며 실제 운행의 최적성 보장은 없다.

### 4.2 다품목 소매·음료 물류: 위치 배분과 후속 정책을 분리하지 말 것

Xingxing Chen, Jacob Feldman, Seung Hwan Jung, Panos Kouvelis (2022), Approximation schemes for the joint inventory selection and online resource allocation problem, Production and Operations Management 31(8), 3143–3159. https://doi.org/10.1111/poms.13742 ; https://journals.sagepub.com/doi/10.1111/poms.13742 .

[수치] Anheuser-Busch InBev의 음료 트레일러 사례에서 사전에 적재 무게를 정하고, 도착하는 제3자 트럭과 온라인으로 매칭한다. 회사 데이터에 기반한 인스턴스에서 연간 수백만 달러 수준의 수익 개선 가능성을 저자가 보고했다. 실현된 절감액이나 정확한 범위, 공개 자동차 공장 이동비와 동일한 지표는 not found. 사전 물량 선택과 이후 트럭 매칭을 함께 설계한다는 발상만 전이한다.

Ayoub Amil, Ali Makhdoumi, Yehua Wei (2025), Multi-Item Order Fulfillment Revisited: LP Formulation and Prophet Inequality, Management Science 71(12), 9917–9935. https://doi.org/10.1287/mnsc.2023.00357 ; 저자 소속 Duke https://scholars.duke.edu/publication/1558830 . [확립, 모형 한정] 복수 창고의 유한 재고로 다품목 주문을 충족하는 문제에서 fulfillment 방법별 LP 및 온라인 정책을 연구했다. 충분한 재고가 있는 점근 영역에서 근사 보장이 좋아진다. 이 연구는 다품목 주문의 가능 방법(출고 창고 조합 등)을 묶어 판단하라는 근거이지, 저재고 ATO에 동일한 보장 상수를 적용하라는 근거는 아니다. 직접 출판사 본문 열기는 시간초과; 공식 초록에서 확인했으며 보장식의 정확한 상수와 데이터 실행은 not found.

Alessandro Arlotto, Irem Nur Keskin, Yehua Wei (2026), Online Demand Fulfillment Problem with Initial Inventory Placement: A Regret Analysis, Operations Research 74(3), 1153–1164. https://doi.org/10.1287/opre.2024.0983 ; https://scholars.duke.edu/publication/1636025 ; 저자 원고 https://people.duke.edu/~aa249/ArlottoKeskinWei-OnlineFulfillmentPlacement.pdf .

[확립, 모형 한정] 재고를 처음에 창고에 배치한 후 주문별 수락·창고 선택을 하는 문제이다. 초기 배치와 후속 정책을 함께 평가하는 joint regret를 정의했다. 확률적 fulfillment는 어떤 초기 배치에서도 시간 지평 T의 제곱근 규모 regret가 발생하고, 적절한 offline 배치와 score-based fulfillment 조합은 T와 독립적인 상한을 갖는다고 보고했다. 창고·수요 지역 수에 대한 다항 경계이다. 이는 해당 순차 비가역 선택 모형의 결과이며 재보충·운송·지각 장부가 있는 TAKT에서의 점근 보장은 아니다. 온라인 부록에 코드·자료가 있다고 명시되지만 이번 조사에서 직접 다운로드·실행은 하지 않았다. 출처 https://pubsonline.informs.org/doi/abs/10.1287/opre.2024.0983 .

[제안] 두 공장과 한 허브의 작은 창에서 가능한 행동을 (품목, 권리, 차량 투어, 도착 시간, 완성 가능한 작지 묶음)으로 만든다. 초기 배치 자체의 차이를 분리 효과로 계산하지 않는다. 초기 위치별 stock이 같은 실험에서 P0/P1/P2/P3을 비교하고, 별도 실험에서만 위치 선정까지 바꾼다. 같은 정보의 offline 계획과 실제 미래 수요까지 아는 oracle은 명시적으로 구분한다.

### 4.3 공정성 대 효율: 식량 배분의 반증 가능 경계

Sean R. Sinclair, Gauri Jain, Siddhartha Banerjee, Christina Lee Yu (2023), Sequential Fair Allocation: Achieving the Optimal Envy-Efficiency Trade-off Curve, Operations Research 71(5), p.1689부터. https://doi.org/10.1287/opre.2022.2397 ; 공개 원고 https://arxiv.org/abs/2105.05308 .

[확립, 모형 한정] Food Bank of the Southern Tier의 순차 식량 배분 문제를 동기로, 유한 자원을 미래 수요가 모르는 상태에서 공정하게 사용하면서 잔량을 줄이는 양립 불가능성을 분석한다. 논문 원고의 경계는 규모 상수를 생략하면 $\Delta_{\rm efficiency}\Delta_{\rm EF}\gtrsim1$ 이다. $\Delta_{\rm EF}$는 hindsight 공정배분 대비 효용 편차, $\Delta_{\rm efficiency}$는 미사용 자원에 의한 비효율이다. 적응형 Guarded-Hope는 보호구간 폭 $L_T$에 따라 대략 $O(L_T)$의 공정편차와 $O(1/L_T)$의 낭비 경계를 목표로 한다(확률 조건, 수요 집중 경계 및 로그항/문제 상수는 원문 §4–7). 고정 임계값 대비 유연한 임계값이 수치 실험에서 낭비를 줄였다. 해당 결과를 정수 다품목 작지나 자동차 OTIF의 수치 경계로 옮길 수 없다.

[제안] 두 공장이 동일한 부품량을 받는다고 공정하지는 않다. 요구 BOM과 수량이 다르므로 공장 p의 서비스 $s_p=N_{p,\mathrm{on}}/N_{p,\mathrm{due}}$를 직접 측정한다. 분모가 0이면 N/A. $\min(s_A,s_B)$, $|s_A-s_B|$, 공장별 미완료를 전체 OTIF와 함께 출력한다. 기존 판정 계약의 상대비용·정시율·신규 blocked 조건을 하드 제약으로 두고, 새로운 공정성 하한은 반드시 명시적인 대안 정책으로 별도 테스트한다. 본 연구의 추천은 원 장부에 불공정 페널티를 자동 추가하는 것이 아니다.

## 5. 클라우드 컴퓨팅과 병원 재고 — 권리와 실물의 분리 구현

### 5.1 Kueue: 명목 할당량·차용·대여·완전 작업 시작

Kubernetes SIGs, Kueue 공식 문서 및 API, 조사일 현재 확인(온라인 갱신 문서; 특정 기능의 최초 릴리스 일자는 not found). https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/ ; https://kueue.sigs.k8s.io/docs/concepts/cohort/ ; https://kueue.sigs.k8s.io/docs/concepts/admission/ ; https://kueue.sigs.k8s.io/docs/concepts/all_or_nothing/ ; 공개 API 소스 https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/docs/reference/kueue.v1beta2.md .

[문서상 확립] ClusterQueue는 자원 유형별 명목량(nominalQuota), 같은 Cohort 내 빌릴 수 있는 양(borrowingLimit), 내어줄 수 있는 양(lendingLimit)으로 제약을 건다. 논리적 quota 예약과 실제 노드 수용 가능성을 구별하며, 기본 all-or-nothing admission은 작업 전체를 위한 자원 확보를 확인한다. 분산 훈련에서 부분 자원 확보가 교착 또는 낭비를 일으킬 수 있음을 명시한다. 이 문서는 기능 확인이지 제조업에서의 효과 실험이 아니다.

| Kueue 개념 | TAKT 대응 필드/이벤트 | 하지 말아야 할 것 |
|---|---|---|
| ClusterQueue | assembly_plant 또는 승인된 수요 그룹 | 실제 물리 창고와 동일시 |
| resource flavor | physical_item_id + 승인/품질 class | 이름이 비슷한 부품을 호환 처리 |
| nominalQuota | nominal_right_qty | 부품 실재고를 복제 |
| borrowingLimit / lendingLimit | 기간별 최대 차용량 / 대여량 | 이미 적재·소비된 부품을 빌림 |
| quota reservation | reservation_granted | 실제 차량 도착 이벤트를 생략 |
| topology check | feasible_route + capacity + legal_time + deadline | 지리적으로 분리된 실재고 합산만으로 조립 |
| gang admission | batch_kit_ready 후 생산 시작 | 부품 일부 확보만으로 완성 처리 |
| preemption | 미출고·미소비 예약의 합법적 회수/만료에만 대응 | 소비된 부품, 운행 중 트럭의 즉각 회수 |

[제안] 구현 시 가상 권리의 상태는 REQUESTED → PROTECTED 또는 BORROW_AUTHORIZED → DISPATCH_COMMITTED → ARRIVED → CONSUMED, 또는 RELEASED/EXPIRED로 구분한다. 출고 확정 이전에만 회수가 가능한 정책으로 시작한다. 운송 중 변경은 실제 경로·비용·법규를 통과하는 별도 행동이다. 전용권 상태는 실물 입고 수량과 별도이며 품목의 실제 lot identity를 만들지 않는다.

위치 l에서 A의 미사용 권리 중 B에게 빌려줄 수 있는 양:

$$z_{A\to B}(t)\le \min\{R_{\ell iA}(t)-g_{\ell iA}(t),\,L_{A\to B}^{\mathrm{rem}}(t),\,M_B^{\mathrm{rem}}(t),\,K_{\ell i\to B}(t,\tau)\}_+.$$

$g$: A의 보호 하한[개], L: 남은 대여 한도[개], M: B의 남은 차용 한도[개], K: 실제 시간창 내 출고·운송 가능한 양[개]. 각 항은 비음수로 계산하고 출고 확정량은 R에서 가용으로 중복 계상하지 않는다. $z$가 권리 이전일 때 $I_{\ell i}$는 변하지 않는다. 다른 위치로 이미 배송된 품목의 이전이면 실제 load/unload가 뒤따라야 한다. 이 식은 Kueue 권리 구조를 소모성 부품에 맞춰 재유도한 것이다. 물리량을 늘리는 동작은 없다.

### 5.2 병원: 재배정의 실제 효과와 실패도 함께 센다

Sabrina Casucci, Jose L. Walteros, Rishabh Bhandawat (온라인 2024-09-18), A two-stage stochastic programming framework for blood product inventory management with ABO substitution and lateral transshipment, IISE Transactions on Healthcare Systems Engineering, pp.362–383. https://doi.org/10.1080/24725579.2024.2396848 ; https://www.tandfonline.com/doi/abs/10.1080/24725579.2024.2396848 . [수치] 한 지역 혈액센터와 병원 20개의 네트워크에서 ABO 호환 대체 및 lateral transshipment를 적용한 2단계 확률계획은 기대 네트워크 비용, 만료량, 외부 긴급 보충 요청의 감소를 보고했다. 정확한 감소율 및 예산 구간은 접근 가능한 초록에서 not found. 이 사례의 ABO 호환 규칙은 비대칭 대체의 사례일 뿐 TAKT 부품 호환성 규칙이 아니다.

Omar I. Hajjaj, Dimpy Modi, Tracy Cameron, Rebecca Barty, Wendy Owens, Nancy Heddle, Liying Zhang, Troy Thompson, Jeannie Callum (2024), Reducing blood product wastage through the inter-hospital redistribution of near-outdate inventory, Transfusion 64(7), 1207–1216. https://doi.org/10.1111/trf.17876 ; https://pubmed.ncbi.nlm.nih.gov/38752381/ ; https://onlinelibrary.wiley.com/doi/10.1111/trf.17876 .

[관측] 캐나다 병원 간 프로그램의 2012년 1월–2020년 3월 관측을 2024년 논문으로 보고했다. 통제군을 둔 무작위 실험이 아니다. 원 논문의 공식 초록에 기재된 수치:

| 항목 | 보고값 | 단위·분모 |
|---|---:|---|
| 재분배 참여 수혈 서비스 | 130 | 최소 1개 제품 기여 기관 |
| 재분배된 제품 | 15,499 | 제품 단위 |
| 배송 | 3,412 | 배송 건 |
| 폐기를 방지한 제품 가치 | 17,570,700 | CAD |
| 운송비 | 14,900 | CAD |
| 인력비 | 30,000 | CAD |
| 운송 실패 등으로 폐기된 제품 | 816 | 제품, 97 배송 건 |
| 위 폐기 가치 | 388,200 | CAD |
| 운송 지연이 실패 원인인 비중 | 42/97 ≈ 43% | 실패 배송 건 중 지연 원인 |

출처: https://doi.org/10.1111/trf.17876 . 제품 가치가 원가·장부·폐기 방지 효과와 어떻게 연결되는지 전체 논문을 재산정하지 않았으므로 이 표로 TAKT의 절감액을 계산하지 않는다. 관측 기간은 2021년 이전에 시작됐지만 발표는 2024년이다. 직접 본문 열기는 403이었으며 초록 수치는 확인했다.

[전이] 기증자가 권리를 내놓았는지, 상대가 실물을 실제 받았는지, 해당 작지에 소비했는지, 제때 완성했는지의 네 단계를 모두 남긴다. 차용 승인 성공률과 운송 성공률의 분모를 분리한다.

$$r_{\mathrm{approve}}=\frac{\#\text{승인 요청}}{\#\text{차용 요청}},\quad
r_{\mathrm{arrive}}=\frac{\#\text{합법·시간내 도착한 출고}}{\#\text{차용 관련 출고}},\quad
r_{\mathrm{use}}=\frac{\text{실제 키트에 소비한 차용 물량}}{\text{실제 수령한 차용 물량}}.$$

첫 식의 분자는 승인된 요청 수를 뜻한다. 세 지표는 0 분모이면 N/A로 표시하고 승인되지 않은 요청과 미출고 승인, 운송 실패, 시간내 미소비를 따로 집계한다. 프로그램이 좋은 결과를 보고했다는 이유로 차량 부족 상황에서 이동을 공짜로 만들면 안 된다.

## 6. 통계·ML의 최근 도구: 예측 보호량과 후보 제어

### 6.1 수요/리드타임 위험을 보호 구간으로 표현

Isaac Gibbs, Emmanuel J. Candès (2021), Adaptive Conformal Inference Under Distribution Shift, NeurIPS 34, https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; 같은 저자 (2024), Conformal Inference for Online Prediction with Arbitrary Distribution Shifts, Journal of Machine Learning Research 25(162), 1–36, https://jmlr.org/beta/papers/v25/22-1218.html .

[확립, 해당 방법의 가정] 2021년 ACI는 시간에 따라 변하는 데이터 생성 과정 아래 온라인 예측구간의 장기간 관측 coverage를 제어하는 방법이고, 2024년 연구는 변화에 따라 step size를 조정하며 지역적 시간창의 regret를 제어하는 접근이다. 보고된 사례는 금융 변동성 및 감염 건수 등이며 자동차 부품의 공장별 납기 보장은 아니다. coverage가 장기 평균에서 목표를 만족한다고 특정 8.6일 판·특정 공장의 주문이 반드시 제때 완료되는 것은 아니다.

[제안] $D_{ip}^{\rm kit}(t,\tau)$: 가장 이른 현실적 보충 도착까지 다른 BOM·라인 조건을 만족할 수 있는 공장 p의 해당 공용품 요구량[개]. $A_{ip}^{\rm own}(t,\tau)$: 이미 공장에서 보유하고 있거나 시간창 내 확실히 확보 가능한 별도 물량[개]. 보호 하한은 조건부 요구량의 상위 분위수 기반으로 설정할 수 있다.

$$g_{ip}(t)=\min\left\{R_{ip}(t),\left[\widehat Q_{1-\alpha}\left(D_{ip}^{\rm kit}(t,\tau)-A_{ip}^{\rm own}(t,\tau)\mid \mathcal F_t\right)\right]^+\right\}.$$

$\widehat Q_{1-\alpha}$는 학습 자료에서 계산한 상위 분위수 추정량, $\alpha$는 예상 보호 실패 확률 수준(무차원, 제안 레버), $\tau$는 실제 합법적 보충 예상 틱. 확정 주문에 필요한 부품량과 예측 주문량은 별도 표시한다. $\alpha$ 자체가 작지 서비스 목표는 아니다. 이 식은 Gibbs–Candès의 방법을 그대로 복사한 공식이 아니라 보정된 예측을 이용할 수 있는 TAKT용 설계다.

실제 평가에서는 다음과 같이 보고한다.

$$\widehat{\mathrm{cov}}=\frac1m\sum_{j=1}^{m}\mathbf1\{D_j\le U_j\},\quad W_j=U_j-L_j.$$

$D_j$는 시간창이 종료된 후 관측된 요구량, $[L_j,U_j]$는 그 전에 기록된 예측구간, m은 평가 가능한 구간 수, W는 부품 개수 기준 구간 폭. 상단 coverage는 one-sided 지표이며 양측 구간 coverage와 구분한다. 보호권에 묶인 재고량·만료량과 같이 출력한다. 시간창이 중첩되면 독립 표본 수처럼 취급하지 않는다. $\alpha$의 최적 수치 및 실제 TAKT 예측 자료: not found.

### 6.2 ML은 권리의 타당성을 대신하지 않고 후보 선택 비용을 줄인다

Tarkan Temizöz, Christina Imdahl, Remco Dijkman, Douniel Lamghari-Idrissi, Willem van Jaarsveld (2025), Deep Controlled Learning for Inventory Control, European Journal of Operational Research 324(1), 104–117. https://doi.org/10.1016/j.ejor.2025.01.026 ; https://www.sciencedirect.com/science/article/pii/S0377221725000463 . [수치] DCL은 공통 난수와 sequential halving을 이용한 시뮬레이션 기반 행동 평가를 제안하며, lost-sales·perishable inventory 등의 수치 실험에서 강한 휴리스틱과 비교한다. 최적해가 알려진 수치 실험의 보고 최적성 갭은 최대 0.2%였다. 자동차 ATO의 비용 개선 또는 전용권 효과가 아니다. 논문의 별도 실행 가능한 소스 및 TAKT 호환성: not found.

Nathalie Vanvuchelen, Bram J. De Moor, Robert N. Boute (2025; 온라인 2024-11-14), The use of continuous action representations to scale deep reinforcement learning for inventory control, IMA Journal of Management Mathematics 36(1), 51–66. https://doi.org/10.1093/imaman/dpae031 ; https://academic.oup.com/imaman/article/36/1/51/7900570 . [수치] 연속적인 정책 출력값을 실행 가능한 정수 행동으로 변환하는 방법을 사용하여 다제품 재고의 큰 행동공간에서 학습시간/규모를 개선했고, 기존 강한 보충 휴리스틱에 필적하는 성능을 보고했다. 정확한 TAKT 학습시간/최적성 갭/학습 샘플 수는 not found.

[제안] 다음 순서만 전이한다.

1. 후보: 현재 공유, 고정 보호권, 보호 하한 2~3개 후보, 제한 차용, 보호 없이 기회비용으로 배분하는 공유.
2. 후보별로 동일한 외생 난수 스트림 및 저장 상태를 써 짧은 branch replay를 수행한다. 예측 후보에서 실제 비용 절감이 반복적으로 작거나 물리적으로 불가능하면 탈락.
3. 상위 후보에 더 많은 계산예산을 배정한다. 동일한 계산예산의 기준 휴리스틱과 비교하며 선정 과정과 계산시간을 기록한다. 순차 제거를 거친 후보의 내부 점수로 최종 신뢰구간을 발표하지 않는다.
4. 선택한 정책을 별도 holdout 시드에서 전체 판으로 완주. 예측 모델은 $g$·차용 상한·승수 등 제어값만 출력한다. 실제 출고는 정수·물리·법규 제약을 검사한다.

이 순서는 DCL의 핵심 원리를 적용한 제안이며 TAKT에서 수행한 결과가 아니다. 물리적 행동 마스킹은 법규·재고에만 적용하며 외부 수요를 삭제하는 방식으로 학습 보상을 개선하지 않는다. (출처: 위 DCL·IMA 논문 및 https://arxiv.org/abs/2605.11355.)

### 6.3 2023–2026년 공개 벤치마크와 코드의 재사용 가능성

| 자료 | 원 출처·연도·게재 | 접근 상태 | TAKT에 활용할 것/한계 |
|---|---|---|---|
| Gioia, Fadda, Brandimarte의 stochastic ATO | IJPR 2024, https://doi.org/10.1080/00207543.2023.2283570 ; https://github.com/DanieleGioia/ATO | 기존 보고서가 공개 인스턴스 확인 | 직접 ATO 비교 기준. Deza 원본은 아님. 중복 조사하지 않음 |
| MABIM | Xianliang Yang, Zhihao Liu, Wei Jiang, Chuheng Zhang, Li Zhao, Lei Song, Jiang Bian, 2023 arXiv preprint https://arxiv.org/abs/2306.07542 | 저자 초록 확인, 본 조사에서 코드 직접 확인 not found | 다계층·다품목/비정상성 평가. 동일 비용과 BOM 완료를 보장하지 않음 |
| gym-invmgmt | Reza Barati, Qinmin Vivian Hu, 2026-05-12 arXiv preprint https://arxiv.org/abs/2605.11355 | 공개 원고 및 repo 페이지 확인 https://github.com/r2barati/gym-invmgmt ; https://github.com/r2barati/gym-invmgmt-paper ; 체크포인트 안내 https://huggingface.co/datasets/rezabarati/gym-invmgmt-weights | 정보 접근·수요·feasibility·KPI 계약을 통일하고 계산 품질/속도를 비교하는 틀. 직접 실행 및 자동차 법규/ATO 전체 키트 호환성은 not found |
| 2025년 다품목 소매 | Amil et al., Management Science, https://doi.org/10.1287/mnsc.2023.00357 | 공식 초록에서 데이터/온라인 부록 제공 명시, 파일 직접 다운로드 not found | 다품목 fulfillment 방법 묶음의 아이디어 |
| 2026년 재고 배치+온라인 충족 | Arlotto et al., Operations Research, https://pubsonline.informs.org/doi/abs/10.1287/opre.2024.0983 | 코드·재현 자료 제공 명시, 파일 직접 실행 not found | 위치와 후속 배분의 성과 분리 |

2026년 gym-invmgmt 원고는 22개 핵심 시나리오와 4개 MARL 추가 시나리오를 공개했다고 보고한다. 관측·예측 정보에 따른 blind/informed 프로토콜을 구분한다. 시나리오에 따라 성과가 달라지며 확률계획은 높은 온라인 계산비용을 수반했고, 학습 방법은 빠른 추론과 조건별 강건성에서 서로 다른 강약을 보였다. 이는 프리프린트의 보고 결과이고 동료평가 상태 및 독립 재현 여부는 not found. https://arxiv.org/abs/2605.11355 . GitHub 두 저장소의 README/목록은 열었으나 훈련 및 평가를 실행하지 않았다. 기존 Deza 2018/2020 완전 원본 실행 코드, 시드 및 표본행렬 추가 확보: not found. 새 공개 벤치마크는 원본 ATO 인스턴스의 대체 증거가 아니다.

## 7. 새로운 2제품 인스턴스 — 이웃 분야에서 발견한 trade-off를 직접 반증

아래 계산은 직접 만든 정수 예시다. 문헌의 인스턴스 또는 실측 자동차 데이터가 아니다. 일반 보고서의 Λ 예산 사례를 반복하지 않고, 클라우드식 한도와 경제학식 미래 보호를 같은 물리량에서 비교하며 작지 단위 정시율의 반례를 만든다. 근거가 되는 아이디어: https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/ ; https://doi.org/10.1287/opre.2022.2397 ; https://doi.org/10.1080/00207543.2024.2443496 .

### 7.1 고정된 실물 예산과 서로 다른 주문 단위

두 기간 t=0,1, 각 제품 단위당 공용품 C 한 개와 제품별 전용품 한 개가 필요하다. 두 전용품은 충분하다. A의 작지 1건은 수량 2, 한 번에 2개가 있어야 시작할 수 있고 t=0 출시/납기. B는 수량 1의 작지 2건이 확률 p로 t=1에 도착하고 즉시 납기이며 확률 1-p로 두 건 모두 없다. 이때 B는 같은 기간에 두 작지를 완성할 수 있다는 fixture 가정이다. t=1에 A가 늦게라도 완성 가능하다. t=1 이후 평가 종료. 생산·운송 시간은 이 fixture에서만 즉시로 단순화했다. 실제 판에서 같은 동작을 하기 위해 차량과 생산시간이 필요하다.

초기 공용품은 동일한 허브에 Q개, 단가 1이므로 예산 B=Q [가상 화폐 단위]. 기간 내 보충 없음. 외부 수요 경로는 각 팔 동일하다. t=0에는 A 작지와 B의 확률 p만 알려져 있고 B의 실현은 t=1에만 알 수 있다. 모든 팔에서 수요를 삭제하지 않는다. 공용 C 실물량, 전용품, 생산용량, 물리 접근성은 동일하며 권리 및 배분만 다르다.

P0: 공유-즉시 할당. A를 충족할 수 있으면 t=0에 2개를 사용, 이후 B를 가능한 만큼 충족.  
P1: 고정 전용. A에 $\lfloor Q/2\rfloor$, B에 $Q-\lfloor Q/2\rfloor$, 차용 없음.  
P2: 제한 차용. P1과 같은 초기 권리. t=0에 B의 최소 보호량 1(권리가 1 이상일 때)을 남기고 A가 완전한 작지를 만들 수 있을 때만 B에게서 최대 1개 차용. t=1에 B가 도착하면 우선 B를 가능한 만큼 충족하되 A의 미사용 권리에서 최대 1개를 빌릴 수 있다. B가 오지 않으면 보호를 해제하고 A에게 최대 1개를 차용해 늦은 작지를 완성한다. 양방향 각각 최대 1개이고 차용은 실제 필요에 한정한다.  
P3: 동적 공유. 동일 정보로 P2와 똑같은 행동을 선택할 수 있으나 법적 전용권 제약이 없는 정책. 비용과 결과가 같다면 전용권 태그의 효과가 아니라 배분 규칙의 효과임을 확인한다.

$Q=2$에서 P0은 항상 A 1건을 완성한다. P2는 t=0에 A를 보류, t=1에 B가 오면 B 2건을 완성하고, 없으면 A 1건을 늦게 완성한다. 기대 총 완료수:

$$E[N_0]=1,\qquad E[N_2]=(1-p)\cdot1+p\cdot2=1+p.$$

기대 정시 완료수는 $E[O_0]=1$, $E[O_2]=2p$. 판별 정시율의 평균은

$$E[OTIF_0]=(1-p)\cdot1+p/3=1-2p/3,$$
$$E[OTIF_2]=(1-p)\cdot0+2p/3=2p/3.$$

따라서 완료건수 이득은 $p>0$에서 발생하지만 판별 정시율까지 엄격히 개선하려면 $p>3/4$가 필요하다. 총 정시 완료 건수를 기준으로 한 경계 $p>1/2$와 다르다. 이는 확률 p에 관한 자체 수학적 결과이고 문헌 또는 TAKT의 최적 보호량 수치가 아니다. 실제 기준 정시율 집계 방식에 맞춰 판별 평균과 전체 합산 비율을 별도 계산해야 한다.

### 7.2 열거 결과: p=0.5, 같은 Q에서만 비교

아래 표는 위 규칙을 JS로 직접 열거한 결과이다. 기대값은 두 시나리오에 각각 1/2 가중치. N=총 작지 완료 건수, O=정시 완료 건수, OTIF=판별 정시율의 평균, I=기말 공용품 잔량(개). P3은 P2 모방 시 동일하므로 표에서 생략. p=0.5는 단순 fixture 설정이지 자동차 실측값이 아니다.

| Q | 공유 N / O | 고정 전용 N / O | 제한 차용 N / O | 공유 OTIF | 전용 OTIF | 차용 OTIF | 기말 I: 공유/전용/차용 |
|---:|---|---|---|---:|---:|---:|---|
| 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0% | 0% | 0% | 0 / 0 / 0 |
| 1 | 0.5 / 0.5 | 0.5 / 0.5 | 0.5 / 0.5 | 16.67% | 16.67% | 16.67% | 0.5 / 0.5 / 0.5 |
| 2 | 1 / 1 | 0.5 / 0.5 | 1.5 / 1 | 66.67% | 16.67% | 33.33% | 0 / 1.5 / 0 |
| 3 | 1.5 / 1.5 | 1 / 1 | 1.5 / 1.5 | 83.33% | 33.33% | 83.33% | 0.5 / 2 / 0.5 |
| 4 | 2 / 2 | 2 / 2 | 2 / 2 | 100% | 100% | 100% | 1 / 1 / 1 |
| 5 | 2 / 2 | 2 / 2 | 2 / 2 | 100% | 100% | 100% | 2 / 2 / 2 |

Q=2에서 차용은 공유 대비 평균 완료수 +0.5건이고 기말 잔량이 동일하게 0이지만, 판별 평균 OTIF는 -33.33pp이다. 전체 합산 정시율은 두 팔 모두 1/2=50% (기대 정시 완료 1건/기대 납기내 대상 작지 2건). 지표의 집계 차이도 명시해야 한다. 고정 전용은 오히려 재고를 묶고 완료수를 줄인다. Q≥4에서는 모든 수요가 충족되어 우위가 사라진다. 이는 **제한 차용이 완료수를 늘려도 정시율/비용 계약을 자동 통과하지 않는다**는 반례이다.

A의 늦은 완료 비용 단가를 r_A [화폐/(단위·기간)]라 하면 Q=2 차용에서 A가 실제 늦게 완료한 B-미도착 경로의 지각비는 $2r_A$, 기대값 $2(1-p)r_A$이다. B-도착 경로의 A는 기말 미완료이므로 현재 장부에서 지각비 0이다. 공유에서는 B 작지가 미완료여도 종료 장부의 지각비 0이다. 정지비·차량·보유비가 정해지지 않았으므로 전체 장부 비교값은 not found. 이 예시만으로 비용 승패를 결정하지 않는다. 실제 엔진의 자재 부족 정의가 권리 차단을 어떻게 다루는지도 계측한다.

재현 Python 3 (아래 코드는 직접 열거한 JS와 같은 알고리즘을 Python으로 표현; Python 버전 자체의 실행은 하지 않았음):

    def run(Q, d, mode):
        a, b = Q//2, Q-Q//2
        stock = Q
        A = Aon = Bon = 0
        if mode == 'pool':
            if stock >= 2:
                A = Aon = 1
                stock -= 2
            if d:
                Bon = min(2, stock)
                stock -= Bon
        else:
            if mode == 'borrow' and a < 2:
                if a + min(1, max(0, b-1)) >= 2:
                    a += 1
                    b -= 1
            if a >= 2:
                a -= 2
                A = Aon = 1
            if d:
                if mode == 'borrow' and b < 2 and a > 0:
                    a -= 1
                    b += 1
                Bon = min(2,b)
                b -= Bon
            elif mode == 'borrow' and not A and a < 2:
                if a + min(1,b) >= 2:
                    a += 1
                    b -= 1
            if mode == 'borrow' and not A and a >= 2:
                a -= 2
                A = 1
            stock = a+b
        return (A+Bon, Aon+Bon, (Aon+Bon)/(1+2*d), stock)

    for Q in range(6):
        for mode in ('pool','hard','borrow'):
            rows = [run(Q,d,mode) for d in (0,1)]
            print(Q, mode, [sum(x)/2 for x in zip(*rows)])

### 7.3 주기 검토 FCFS의 또 다른 함정: 과거 청구를 새 주문으로 재표기

자체 반례. 검토 시점에 A와 B의 과거 미충족 주문이 각각 2개씩, 이번 검토의 새 주문이 각각 1개씩 있다. 한 제품 단위당 공용품 C 1개, 현재 공용품 3개, 전용품 충분, 원래 과거 순서 A 두 개 → B 두 개 → 현재 주문이라고 하자. 공유 FCFS는 A 과거 2개와 B 과거 1개를 처리해 새 주문 0개를 충족한다. 물량을 (A=3,B=0)으로 엄격 분리하면 A의 과거 2개와 A 새 주문 1개를 처리한다. 새 주문만 집계하면 공유 0% 대 분리 50%지만 전체 완료는 둘 다 3개, 남은 주문은 둘 다 3개다. B의 미완료 과거 주문은 더 늘었다. 잔량은 둘 다 0.

일반 보고서의 저예산 Λ 반례의 구조적 교훈을 유지하되, **모든 과거 백오더를 외부 수요로 남기고 완료수를 집계하면 부족의 이동만 있는 사례를 반증할 수 있다.** 주기 검토 ATO에서 과거 청구가 새 주문 배분 가능량을 제한한다는 출발 근거: https://doi.org/10.1007/s10479-017-2507-2 . 위 숫자는 자체 구성이다.

### 7.4 음성 대조

같은 두 기간에서 A 전용 C_A, B 전용 C_B로 변경해 진짜 공용 집합을 공집합으로 만든다. 공장별 초기 전용품량과 보충은 그 fixture의 팔 사이에서 동일하다. 공용권 함수는 아무 행동도 만들지 않아야 한다. P0/P1/P2/P3의 이벤트·작지 완료·차량 비용이 완전히 같아야 한다. 단, 이 음성 대조의 물리 SKU를 실제 공용품 양성 시험과 같은 것으로 취급하지 않는다. 양성/음성은 별도 fixture이며 음성 내부의 비교가 동일 재고라는 뜻이다. 다르게 나오면 권리 함수가 전용품·dispatch 우선순위 또는 난수 스트림까지 바꾸고 있는지 확인한다. 새로운 물리 이동 불가능 음성 대조도 제안한다: 동일 품번이어도 서로에게 합법적 이동 경로가 없으면 서로의 공용권을 빌릴 수 없어야 한다.

## 8. TAKT의 연구·실험 계획: 기존 보고서에 대한 추가 변경점

### 8.1 기존 계약에 추가할 팔

모든 팔에서 사용자가 제시한 외부 주문, 품목별 초기 위치/수량, 차량 수·차종·적재량·운전/휴식 상태, 도로 및 도크, 공급 능력, 비용률, 종료틱 및 법적 제약을 그대로 둔다. EU-LEIPZIG의 24,780틱(30초/틱)이라는 내부 brief 기준을 보존한다(다른 판의 지평은 각각 실제 코드 기준). 외부의 정확한 법적 제약을 간략화하지 않는다. EU 참고 원문: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 실제 법규 준수율은 이번 조사에서 측정하지 않았다.

| 팔 | 정책 | 가설 |
|---|---|---|
| S0 | 현행 공유 (FCFS라고 단정하지 않음) | 기준판 |
| S1 | 가상 고정 전용, 차용 0 | 먼저 온 수요의 과소/과대 선점 통제 |
| S2 | 동일 초기 명목량, 동적 보호량과 양방향 제한 차용 | 보호와 잔량 회수의 결합 |
| S3 | 전용 태그 없는 상태 기반 공유, S2 모방 가능, 같은 계산예산 | 가상권리 자체의 필요성 검정 |
| S4 | 예측 기회비용 기반 공유 또는 권리 제어 | 수요의 희소 기회비용 활용 검정 |
| S5 | 실제 구획/위치를 바꾸는 물리 earmarking | 별도 비용/운송 실험; 순수 권리 시험과 분리 |
| NC | 공용품 0, 이동불가 | 권리 레버가 효과를 내지 않아야 함 |

S2는 Kueue식 명목량+차용/대여 한도, S3는 Fang/Reiman식 상태 기반 배분, S4는 Balseiro식 기회비용 후보에서 아이디어를 가져온다(각각 https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/ ; https://doi.org/10.1080/00207543.2024.2443496 ; https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/opre.2021.2242 ). 한도, 보호량, 정규화 승수의 실제 최적값은 not found. 기존 S0가 반드시 강제 FCFS라고 가정하지 않는다.

### 8.2 예산 영역은 절대 숫자 대신 실제 병목 상태로 계층화

[제안] $D_i(t,\tau)$: 공개된 수요와 허용된 예측으로 시간창 내 완성 가능한 키트의 공용품 소요량[개]. $A_i(t,\tau)$: 현재 접근 가능 실재고와 실제 시간내 도착 가능한 물량[개]. $r_i=A_i/D_i$ ($D_i>0$). 이는 특정 서비스 보장을 뜻하지 않는 부족 신호이다. $r_i$가 작은 경우 보호·차용 후보를 평가하되 $D_i=0$은 대상 제외. 예산 자체의 효과는 원 보고서의 저/중/고 예산 격자와 구별하여 기록한다. 임의의 $r_i$ 구간을 문헌 최적 경계라고 부르지 않는다.

| 교차 스트레스 요인 | 이유 및 근거 |
|---|---|
| 공용품 리드타임이 전용품보다 길음/짧음 | 하한 도달의 구조적 차이 https://doi.org/10.1287/stsy.2022.0099 |
| 양 공장 수요가 동시에 폭증/번갈아 폭증 | 순차 공정성과 잔량의 경계 https://doi.org/10.1287/opre.2022.2397 |
| 한 공장 큰 배치, 다른 공장 작은 작지 여러 건 | 자체 §7.1의 완료건수와 OTIF 반례 |
| 용량 빠듯/충분, 전용품 지연 | MTS 할당 성과의 조건 의존성 https://doi.org/10.1007/s43069-021-00067-y |
| 공용품이 허브에 있음/이미 공장에 있음, 이동 지연 | 위치와 후속 배분, 운송 실패의 관측 https://doi.org/10.1287/opre.2024.0983 ; https://doi.org/10.1111/trf.17876 |
| 예측 정확/예측 편향·수요 이동 | 시간 변화와 예측 보정 https://jmlr.org/beta/papers/v25/22-1218.html |

특정 논문의 8.2%, 1%, 2% 또는 13.7%를 기대 OTIF나 비용절감 목표로 설정하지 않는다.

### 8.3 지표와 기존 비용 계약

원 장부 $J_{\rm old}=C_{\rm idle}+C_{\rm late,closed}+C_{\rm truck}+C_{\rm hold}+C_{\rm other}$를 유지한다. $C_{\rm late,closed}=\sum_{o:f_o\le H}r_oq_o[f_o-d_o]^+$에서 o는 작지, q는 수량, d는 납기, f는 완료틱, r은 단위 수량·틱당 비용, H는 종료틱. 자재 부족 정지비는 원래 조건과 단가로 틱마다 집계. OTIF의 분모는 납기가 평가기간에 포함된 작지 전체(미완료 포함), 분자는 해당 작지의 납기 내 실제 완료 건수이다. 근거는 사용자 제공 내부 정의와 기존 보고서(공개 외부 URL 없음): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md .

기말 미완료 지각의 편향을 감시하기 위해 진단용 $J_{\rm diag}=J_{\rm old}+\sum_{o:\mathrm{open},d_o<H}r_oq_o(H-d_o)$를 병기한다. 취소 또는 부분 수량의 정확한 장부 정의는 원 엔진 기준. 진단값은 원 장부에 합산하여 정책 승패를 바꾸는 것이 아니라 미완료가 기존 비용을 낮추는 현상을 별도 확인하는 값이다. 추가로 공장별 완료, 정시, 전체 생산 수량, 도착·실제 소비한 차용량, 보호량 미사용시간, 신규 법규 위반/blocked 작지, 실제 운행·대기·도크 시간, 현재·기말 재고량을 기록한다.

[제안] 평가할 '권리만 제거한 한계완성수'는 같은 상태 s에서 권리 제약을 켠/끈 최적 국소 완성수 차이 $K_P(s)-K_E(s)\ge0$이다. 실제 BOM, 라인, 운송과 법적 가능 집합은 동일하게 둔다. 이 값이 양수라고 당장 미래 보호가 잘못됐다고 단정할 수는 없다. 해제 시간까지 기증 공장의 실제 사용이 없고 다른 작지가 손실을 입었다면 회피 가능한 stranded inventory의 증거로 분류한다. 같은 부품/작지가 여러 시점에 반복해서 집계될 수 있으므로 수량·시간 적분과 고유 작지 수를 분리한다. 동일 stock에서의 P3 모방 여부를 확인하는 데 사용한다.

기회비용을 내부 순위에 사용하더라도 원장에 비용으로 더하지 않는다. 공정성 제약을 새로 넣는 경우 평가 계약 자체의 변경임을 명시한다. 어떤 팔에서든 외부 주문을 거절·삭제하거나 새 트럭을 생성하는 경우 실험을 무효로 판정한다.

### 8.4 짝 시드, 계산 예산, 결과의 반증

시드 s에 대해 $\delta_s^J=J_s(P)-J_s(S0)$, $\delta_s^O=OTIF_s(P)-OTIF_s(S0)$, $\delta_s^N=N_s(P)-N_s(S0)$로 정의한다. 각 짝의 외부 수요·교통·공급·고장 스트림은 고정한다. 정책 선택으로 난수 호출 횟수가 달라져 외부 수요 경로가 바뀌지 않도록 사건별 외생 스트림을 확인한다. 초기 조건, 판종·예산·공용비율·리드타임 그룹별 결과, 원 비용과 진단 비용을 모두 남긴다. 평균 OTIF와 전체 합산 OTIF를 혼용하지 않는다. 기존 판정 계약에서 허용하는 상대 비용·OTIF 마진·신규 위반/blocked 조건의 정확한 수치는 이번에 확인하지 못했다(not found). 따라서 새 수치를 임의로 확정하지 않는다.

후보 탐색의 계산 예산과 평가 시간도 비교한다. 후보 평가 중 사용한 시드와 최종 holdout 시드를 구별하며 계산량 차이로 인해 얻은 이득을 권리 정책 자체의 이득으로 설명하지 않는다. 이 연구 설계의 근거 방향: https://doi.org/10.1016/j.ejor.2025.01.026 ; https://arxiv.org/abs/2605.11355 .

| 관측 결과 | 판정 |
|---|---|
| S2 완료수↑, 기존 정시율/비용 계약 통과, 회피 가능한 stranded 및 신규 위반/blocked 증가 없음 | 해당 조건에서 채택 후보 |
| S2>S0이지만 S3가 동일/우수 | 공유의 기존 제어 결함; 가상 보호권은 구현상 편의, 물리 분리의 증거 아님 |
| S2>S1이나 S0 이하 | 차용이 분리 손실을 복구했을 뿐, 현행 공유 대체는 불필요 |
| 완료수가 늘지만 OTIF가 악화하거나 기존 비용 계약 실패 | §7.1 유형, 도입하지 않음 |
| 새 주문 정시율은 좋아지지만 전체 완료 불변·과거 백오더 이동 | §7.3 유형, 분리 개선 가설 실패 |
| 미완료/기말 지각 진단 증가, 기존 비용만 감소 | 종료 장부 편향 의심, 채택 금지 |
| 권리 장벽 때문에 실행 가능 키트가 반복적으로 묶이고 보호권은 쓰이지 않음 | stranded 가설 반증, 완화 또는 해제 실험 |
| NC에서 차이, 실물 수량 보존 위반, 외생 수요 변화, 추가 차량 | 구현/비교 오류, 무효 |
| 추정 구간이 사전 등록한 의미 있는 효과 경계를 걸침 | 미결; 유의하지 않다고 효과 없음으로 단정 금지 |

법적으로 가능한 이동이 없는 공장 사이에서는 가상 권리 이전으로 물리적으로 사용할 수 있는 재고가 늘지 않는다. 공용품이 실제로 없거나 경쟁이 없다면 차용/전용 정책은 비활성화한다. 이 결과를 부정적 결과로 남기며 무효 팔을 성공 사례에 합치지 않는다.

## 9. 추가 수치 근거와 비전이 한계 총괄

| 연도·분야/원저자 | 확인한 정량 결과 또는 부정적 결과 | 실제 측정/목적 및 TAKT 전이 한계 | 원문 URL |
|---|---|---|---|
| 2021 MTS Albrecht | 보유+백오더비 평균 8.2% 절감; ATO 지배관계가 MTS에서 일반 성립하지 않음 | 수치실험, 자동차 정시율 아님 | https://doi.org/10.1007/s43069-021-00067-y |
| 2022 음료 트럭 Chen et al. | 연간 수백만 달러 수익 개선 가능성 | 회사 자료 기반 수치실험, 실현 절감 아님 | https://doi.org/10.1111/poms.13742 |
| 2022/23 Reiman et al. | 공용품 리드타임이 긴 Table 7 세 사례의 t값 25.08/16.81/33.30 | 장기 평균 비용과 완화 하한 차이, 유한기간 전용권 승패 아님 | https://doi.org/10.1287/stsy.2022.0099 |
| 2023 Sinclair et al. | 공정편차와 잔량의 역비례 경계 | 분할 가능한 자원 온라인 모형의 이론; 정수 BOM의 경계 아님 | https://doi.org/10.1287/opre.2022.2397 |
| 2024 Hajjaj et al. | 15,499 제품, 3,412 배송, 약 CAD 17.57M 가치 폐기방지; 실패 97배송 중 42 지연 | 실제 운영 관측, 통제된 비교 아님 | https://doi.org/10.1111/trf.17876 |
| 2025 Fang–Elhafsi | H2/H3 평균 최적성 손실 2%/1% | 해당 W형 무한기간 MDP 모의실험 | https://doi.org/10.1080/00207543.2024.2443496 |
| 2025 Kim | 임계값 휴리스틱 평균 최적 대비 차이 1.2% 이내 | 수요 거절이 허용되는 MTS/MTO의 이익 목적 | https://doi.org/10.1111/itor.13521 |
| 2025 Temizöz et al. | 특정 수치 실험 최적성 갭 최대 0.2% | 재고 제어 학습; 동일 자동차 경로/법규/OTIF 아님 | https://doi.org/10.1016/j.ejor.2025.01.026 |
| 2026 Pang et al. | 1시간 내 Gurobi 대비 13.7% 개선, 시나리오 축소 3.5배 가속·품질 최대 15.4% | 조달 최적화 해의 계산 성능 | https://doi.org/10.1016/j.ejor.2026.01.043 |
| 2026 Arlotto et al. | 확률 배분 joint regret 제곱근 규모 vs score-based의 지평 독립 경계 | 소매 위치 배치+온라인 수락 결정의 이론 | https://doi.org/10.1287/opre.2024.0983 |
| 2026 Barati–Hu | 공개 22+4 시나리오 | 프리프린트, 재고 평가 계약·계산비용 비교 | https://arxiv.org/abs/2605.11355 |

**찾지 못한 자료:** 2021–2026년에 동일 초기 SKU별 실물재고·동일 차량·동일 법규·동일 외부 수요를 고정해 두 자동차 조립공장의 가상 전용/물리 earmarking/제한 차용을 모두 비교한 공개 통제 연구: not found. 특정 자동차 공장들의 진짜 공용 SKU와 호환 승인·실물 이동 가능 수량 및 소요시간: not found. 이웃 분야에서 보고된 예산 수치 중 TAKT의 8.6일 판에 직접 적용할 수 있는 보충 한도·최적 보호율·차용률: not found. Deza의 원 표본 및 완전 실행 패키지 추가 확보: not found. 최근 논문 중 출판사 403/구독/시간초과로 전문을 확인하지 못한 경우는 각 절에 표시했다. 2026년 accepted manuscript나 저자 PDF의 링크는 확보했지만 본문 표·코드를 직접 분석/실행하지 않은 것은 해당 자료에서 검증된 것으로 주장하지 않는다. 문헌 검색은 체계적 전수조사나 메타분석이 아니다.

## 10. 결론: 이번 시각이 바꾸는 것은 '소유'가 아니라 '제어'

기존 연구의 저예산 분리 효과는 중요한 출발점이나 물리 분할 도입의 충분조건이 아니다. 최근 인접 분야 연구는 정적인 분리 대신 상태 의존 보호량과 희소 기회비용, 권리와 물리 실행의 별도 검사, 배치 전체의 준비 여부, 타 장소로의 실제 이전 실패, 공정성/잔량 경계, 동일 정보와 계산 계약을 제시한다. 이러한 장치를 사용하는 가상권리는 구현 난도를 관리하는 한 가지 방식이다. 제안한 동적 공유 대조군을 이기지 못하면 소유권 태그에 별도의 경제적 가치가 있다고 결론 내리지 않는다. 새 2제품 예시는 총 완료 증가가 정시율 개선을 보장하지 않고, FCFS의 새 주문만 측정하면 부족을 단순히 이동시킨 사례를 개선으로 오인할 수 있음을 보여준다.

따라서 우선 계측 → 두 기간/음성 대조 fixture → 같은 재고·차량의 가상권리 대조 시험 → 동적 공유와 비교 → 독립 시드 완주 순서로 진행할 것을 권고한다. 실제 TAKT의 변경/실행·최적 비율 승인·비용 장부 변경은 수행하지 않았다. 이 순서는 본 보고서의 제안이며 사용자 승인된 구현 결정이 아니다.

## 11. 이웃 분야·최근 동향 시각이 우리 사례에서 바꾸는 것 → 근거

| 변경 권고 | 근거 원문 URL |
|---|---|
| 고정 전용량 우선이 아니라 동적 보호량·차용을 1차 실험 | https://doi.org/10.1080/00207543.2024.2443496 ; https://doi.org/10.1287/stsy.2022.0099 |
| 논리 권리·실물 경로/적재 검사 및 전체 키트 확보를 분리 | https://kueue.sigs.k8s.io/docs/concepts/admission/ ; https://kueue.sigs.k8s.io/docs/concepts/all_or_nothing/ ; https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/ |
| 공급 부족의 미래 기회비용을 순위에 반영하되 기존 장부에 부가하지 않음 | https://doi.org/10.1287/opre.2021.2242 ; https://proceedings.mlr.press/v139/balseiro21a.html |
| 공장별 서비스와 회피 가능 stranded를 함께 보고, 이동 승인과 성공을 구별 | https://doi.org/10.1287/opre.2022.2397 ; https://doi.org/10.1111/trf.17876 |
| 리드타임·초기 위치·할당 규칙의 교차 효과를 별도 시험 | https://doi.org/10.1007/s43069-021-00067-y ; https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/opre.2024.0983 |
| 예측 보호량은 coverage와 구간 폭으로 검증하고 정시율 보장과 구별 | https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://jmlr.org/beta/papers/v25/22-1218.html |
| 동일 정보·행동·장부·계산 계약에서 후보 탐색 및 holdout 비교 | https://doi.org/10.1016/j.ejor.2025.01.026 ; https://doi.org/10.1093/imaman/dpae031 ; https://arxiv.org/abs/2605.11355 |
| 정시율/완료/잔량 및 과거 미완료를 같이 평가; 공용 없음 음성 대조 | 본 보고서 §7 자체 유도; https://doi.org/10.1007/s10479-017-2507-2 ; https://doi.org/10.1287/opre.2022.2397 |
