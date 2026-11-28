---
id: Q130-webgpt-adjacent
question_id: Q130
domain: logistics
source: webgpt-adjacent
title: 컨트롤 타워의 예외 우선순위 — 생산 연속성과 운임이 같이 뜰 때
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q130 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q130 보완 연구보고서 — 동시 예외의 순위를 넘어: 항공·응급의료·전력·차량 플랫폼·통계 및 의사결정 학습에서 얻는 교훈

조사 기준일: 2026-11-29. 대상: 자동차 인바운드 관제탑의 동시 예외 대응. 조사 범위: 2021~2026년 공개 연구와 해당 방법의 정의에 필요한 선행 문헌. Deep Research는 사용하지 않았다. 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q130/webgpt.md (조회 blob c70990d98d92f96b4c3653e67a24e94ac1e0f429)를 먼저 읽고 출처 목록 및 절 구조를 확인했다. 기존 보고서가 다룬 CEVA/Renault, Bosch ProveIT, Ford TTS/TTR, 재고 여유시간, VRP, 공동 후보 평가, 지각 장부 및 기본 짝 비교는 선행 결론으로만 취급하고, 이를 다시 조사하거나 같은 사례를 재서술하지 않는다.

## 0. 요약: 이번 시각에서 추가되는 결정

**우선순위의 최종 단위는 사건 자체의 위험도만이 아니라, 지금 관측 가능한 정보에서 실행할 수 있는 조치가 미래 시스템 상태까지 얼마나 개선하는가이다.** 기존 Q130의 공동 후보 비교 위에 다음 네 층을 추가하는 것을 권고한다.

1. **미래 자원 가용성의 기회비용**: 차량이 현재 임무를 해결한 뒤 어느 공장 근처에서 어느 시각에 어떤 잔여 운전 가능시간을 갖는지 평가한다. 구급차의 서비스 커버리지 유지와 차량 호출 플랫폼의 미래 차량 가치에서 옮기는 개념이다. https://doi.org/10.1016/j.cie.2023.109823 ; https://doi.org/10.1145/3534678.3539095
2. **실행 계획의 복구 가능성 및 안정성**: 트럭 경로만이 아니라 도크·하역·생산 일정과 함께 평가하며 이미 확정한 계획을 취소·재배차할 때의 손실을 포함한다. 항공 네트워크의 지상조업 통합 복구가 근거다. https://doi.org/10.1016/j.cor.2021.105602 ; https://doi.org/10.1287/trsc.2022.1174
3. **평균뿐 아니라 꼬리위험과 예비력**: 비용 평균이 낮은 계획이 드문 동시 결품 충격에서 큰 정지를 일으키는지 확인한다. 전력망의 사고 시나리오와 예비력, 금융의 CVaR, 항공의 분포강건 최적화가 관련된다. https://data.openei.org/submissions/5997 ; https://doi.org/10.21314/jor.2000.038 ; https://doi.org/10.1016/j.trc.2023.104188
4. **의사결정에 맞춘 예측 평가**: ETA 오차가 작아져도 좋은 배차가 되는 것은 아니다. 예측 구간의 보정 및 그 예측으로 선택한 조치의 후회량(regret)을 따로 평가한다. https://doi.org/10.1287/mnsc.2020.3922 ; https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://www.jmlr.org/beta/papers/v25/22-1218.html

이 네 항목은 **TAKT 설계 제안**이지 자동차 4PL 표준이나 특정 업체의 운영 산식이 아니다. 공통 산업 순위 가중치, 30초 틱에 그대로 적용할 수 있는 차량 기회비용, 고객별 긴급운송 승인 한도, 실측 자동차 공장의 동시 예외 대응 데이터: **not found**.

증거 구분:
- [정의/정리] 수학적 정의 또는 명시된 규제·공식 평가 규칙.
- [연구] 논문이 제안·실험한 알고리즘. 산업 전반 채택을 뜻하지 않음.
- [사례] 해당 기업·기관이 발표한 운영 결과. 독립 재현과 구분.
- [제안] 위 근거에서 도출한 우리 엔진의 가설·산식·시험 설계.
- [not found] 이번 검색에서 검증 가능한 공개 근거가 확보되지 않음. 부재가 증명된 것은 아님.

접근 상태: 항공 Evler 등의 TU Dresden 기관 초록, Cadarso/Vaze 출판사 초록, Xu 등의 PubMed/PMC 본문 색인, 전력망 DOE/PNNL 공개 공식 문제정의와 OEDI 자료, ACER 표, Gibbs/Candès NeurIPS 원문 PDF 3쪽과 JMLR 초록, Elmachtoub/Grigas 저자 공개 원문 3절, DiDi 저자 공개 원문, JEMSS/PyEPO 저장소를 확인했다. Elsevier 일부 페이지 및 ACM DOI 직접 열기는 403, 일부 2026 PMLR 직접 열기는 캐시 오류였다. 해당 경우 출판사 색인 초록/저자 원문 범위만 썼다. GO 문제정의 PDF의 페이지 이미지 조회가 실패하여 확인된 텍스트의 절·식만 인용했다. 실제 엔진 실행 및 외부 코드 설치/벤치마크 재현은 하지 않았다.

## 1. (a) 운영 정의 — 예외 큐와 제어 정책의 분리

### 1.1 이웃 분야에서 같은 구조가 보이는 이유

다음 대응표는 외부 문헌의 문제 구조를 TAKT에 옮긴 **유추**다.

| 이웃 분야 및 근거 | 해당 분야의 관측 상태/실행 조치 | 대응하는 TAKT 문제 | 가져오면 안 되는 것 |
|---|---|---|---|
| 항공 운항 복구, Evler et al. (2022), Computers & Operations Research, https://doi.org/10.1016/j.cor.2021.105602 | 항공기 회전 일정, 지상작업 자원, 연결 항편·승무원·승객; 작업 가속, 항공기 재배정 | 트럭 투어, 도크 회전, 하류 BOM 의존성, 합법적 대체 투어 | 항공 지연의 분당 단가 및 승객 재예약 제도를 그대로 복제 |
| 응급의료, Essus et al. (2024), Computers & Industrial Engineering, https://doi.org/10.1016/j.cie.2023.109823 | 긴급도, 차량 위치/가용 상태, 향후 수요, 응답시간, 재배치 | 현재 결품 구제와 다음 결품 구제 가능성의 경합 | 사람의 생존확률·의료 자원 배분 윤리를 화물 가중치로 환산 |
| 전력망, Holzer et al. (2024), GO Challenge 3 문제정의, https://data.openei.org/files/5997/Challenge3_Problem_Formulation_20240122.pdf | 설비 상태, 공급/수요, 장애 후 제약, 예비력 및 재급전 | 여유 트럭·도크·부품 커버리지, 동시 충격 이후의 회복 가능성 | AC 조류방정식, 전력망 N-1 법적 요구, 전기 단가 |
| 호출차량 플랫폼, Eshkevari et al. (2022), ACM KDD, https://doi.org/10.1145/3534678.3539095 | 차량-주문 조합, 지역·시각별 미래 수요, 매칭 후 상태 가치 | 지금 한 투어를 맡기고 나면 사라지는 다음 투어 선택권 | 운전자 수입을 생산 손실의 대용으로 삼거나 독립 차량 가정을 강제 |
| 온라인 통계, Gibbs & Candès (2021, 2024), https://www.jmlr.org/beta/papers/v25/22-1218.html | 관측 시점의 예측, 사후 정답, 오차·구간 갱신 | ETA/하역 지연 예측의 분포 이동, 관측 누락 | 모든 공장 및 사건에서 개별 확률이 보장된다고 주장 |
| 결정 중심 학습, Elmachtoub & Grigas (2022), https://doi.org/10.1287/mnsc.2020.3922 | 미지의 비용계수 예측, 가능한 결정과 실제 의사결정 손실 | 후보를 값싸게 평가하는 순위 모델의 학습 | 연속·선형 모델 정리를 비선형 이산사건 엔진 전체에 그대로 적용 |

### 1.2 관제탑의 정보 집합 및 시점

[제안] t는 틱, 1틱=30초, H는 실행 종료 경계, h는 온라인 평가 종료 경계(t<h≤H). p는 공장/라인, k는 품목, v는 트럭, j는 작지, a는 조치 계획, ω는 가능한 외생 미래 시나리오다. 비용은 CU(프로젝트 장부 단위), 시간은 틱. 정보 집합을 I_t라 하며 다음 항목은 **의사결정 당시 보인 자료의 버전**으로 보존한다.

| 입력 | 온라인 사용 가능 조건 | 반드시 보존할 추가 정보 |
|---|---|---|
| 재고·BOM·작지 | 관측 재고 및 당시 공개 생산 계획, release/due/잔량 | 자료의 관측시각, 계획 버전, 품목 대체 승인 |
| 트럭 | 위치·적재·현재 투어·잔여 법정 운전 및 휴식시간 | 취소 가능 여부, 확정된 구간, 완료 뒤 위치 |
| 도크·생산 | 관측 자원과 예약 상태, 예측 공정/하역 완료 | 다음 예약, 공정 의존성, 계획 변경 허용 여부 |
| 예측 | 조건부 ETA 분포 또는 구간, 당시에 존재하는 교통 및 수요 정보 | 예측 생성시각, 예측 모델 버전, 시나리오 ID, 자료 지연 |
| 운영 권한 | 긴급운송 예산, 서비스 계약, 승인 가능 조치 | 누가 무엇을 확정했는지, 변경비용 및 한계 |
| 사용 불가 | 실제 미래 난수, 후일 발행될 미공개 작지, 미래 실현 ETA | 사후 분석 자료와 온라인 자료를 분리 |

개별 예외는 경보 ID를 갖지만, 정책은 동시에 실행 가능한 조치의 묶음 a∈A(I_t)를 결정한다. A는 법·용량·도크·확정 임무 및 실제 구현 제약을 충족하는 후보 집합이며 유지(hold)도 합법이면 포함한다. 온라인 상태가 달라지면 후보와 비용도 다시 산출한다. 이러한 상태 기반 결정 구조의 근거는 항공 통합 복구 및 차량 플랫폼의 시공간 가치 기반 결정이다. https://doi.org/10.1016/j.cor.2021.105602 ; https://arxiv.org/abs/2202.05118

경보 큐와 최종 조치 평가를 구분한다. 예를 들어 '정지 위험 최대'는 운영자 주의가 필요한 사건을 나타낸다. 하지만 그 공장에 지금 보내는 트럭이 그 정지를 줄이지 못하고 다른 공장을 위험하게 만든다면 실제 배차 우선순위는 낮을 수 있다. 이는 아래 M-A~M-F의 검증 가설이다. 경보만으로 행동을 고정하지 않는다.

## 2. (b) 항공: 회전 일정과 지상조업을 함께 복구하는 방법

### 2.1 2022년의 통합 복구 연구

[연구] Jan Evler, Martin Lindner, Hartmut Fricke, Michael Schultz (2022; online 2021), Integration of turnaround and aircraft recovery to mitigate delay propagation in airline networks, Computers & Operations Research 138, 105602. https://doi.org/10.1016/j.cor.2021.105602 ; 저자 소속기관 초록: https://fis.tu-dresden.de/portal/de/publications/integration-of-turnaround-and-aircraft-recovery-to-mitigate-delay-propagation-in-airline-networks%28e70dde49-2311-43b1-b51c-0274e3b4719c%29.html

핵심은 항공기 경로만 바꾸는 문제와 공항의 유한한 지상자원 배정을 하나로 연결하는 것이다. 승객·승무원 연결관계를 모델에 넣고, 연결을 깨는 비용 및 대체 좌석 등과 출발 지연을 비교한다. Frankfurt 중심 17개 항공기 회전 사례에서 약 30분 지연 수준은 지상 작업 재조정 등만으로 일정 복구가 가능했고, 기존 항공기 복구 모델 대비 총비용 49% 감소가 보고됐다. 중간·높은 지연 조건에서도 결합 방식은 21% 이상의 추가 절감을 보였다. 이 숫자는 해당 모델과 사례에서의 결과이지 항공 일반의 절감률이나 TAKT 기대 성과가 아니다. https://www.sciencedirect.com/science/article/pii/S0305054821003221

[연구] Luis Cadarso, Vikrant Vaze (2023; online 2022), Passenger-Centric Integrated Airline Schedule and Aircraft Recovery, Transportation Science 57(3), 813–837. 두 유럽 항공사 사례에서 승객의 선택 반응과 보상비용을 의사결정에 내생화한 모델을 평가했다. 결과 방향은 초록에서 확인했으나 정확한 개선율 및 운영 시간 조건은 **not found**. https://doi.org/10.1287/trsc.2022.1174 ; https://pubsonline.informs.org/doi/abs/10.1287/trsc.2022.1174

### 2.2 M-A: 후속 일정까지 포함하는 이동창 제어와 재계획 변경비

[제안] 기존 Q130의 후보 재실행에 다음 수식을 적용한다. 이것은 항공 연구의 원식을 옮긴 것이 아니라 우리의 시뮬레이터에 맞게 설계한 모델이다.

$$
s_{u+1}=F(s_u,a_u,\xi_{u+1}), \qquad a_u=\pi_u(I_u).
$$

s_u: 물리적/작지/차량 상태, a_u: 그 틱에서 확정하는 조치, ξ: 외생 충격. 미래 정책은 아직 관측되지 않은 충격에 의존할 수 없다. 다음의 이동창(rolling horizon)을 현재 t에서 매 사건 또는 사전 지정 갱신 시각마다 해결한다.

$$
\min_{\pi_{t:h-1}}\, \mathbb E\left[\sum_{u=t}^{h-1}\ell(s_u,a_u,\xi_{u+1})+D_{\mathrm{switch}}(\pi,\bar a)+V_h(s_h)\mid I_t\right].
$$

- ℓ: 평가창 안에서 새로 발생하는 정지, 발생 기준 지각, 운송 및 재고의 비용 [CU/틱을 한 틱에 적분한 CU].
- bar a: 기존 확정 및 잠정 계획; D_switch: 기존 계획과 달라짐으로 인해 발생하는 실제 추가 업무/이동/예약 비용 [CU].
- V_h(s_h): h 이후 H까지의 예상 잔여 비용 [CU]. h=H이고 평가 정의가 H까지만 포함하면 V_H=0. H 이후 부채를 별도 평가할 때는 모든 팔에서 동일한 정책·정의로 보고한다.
- 첫 조치만 집행한 후 새로운 관측으로 재계획한다. 실제 미래 상태는 온라인 해법에 제공하지 않는다.

변경 비용의 단순 예:

$$
D_{\mathrm{switch}}=\sum_m \kappa_m\,\mathbf1\{a_m\ne\bar a_m,\ \mathrm{changeable}_m=1\}.
$$

m은 변경 가능한 계획 항목(도크 예약/투어 등), κ_m은 변경 1회의 실제 증분비[CU/회]. 이미 취소 불가능한 계획은 비용으로 위반을 허용하지 말고 A(I_t)의 강제 제약으로 설정한다. 변경비가 기존 장부의 연료·임금 등에 이미 들어 있다면 또 더하지 않는다. 운영자가 싫어하는 재계획 횟수 자체에 벌점을 넣을 경우, 이는 실측 비용이 아니라 정책의 안정성 지표로 별도 명시한다.

의사결정 시 두 후보가 예측오차보다 작은 점수 차이로 반복 전환하면, 다음 조건을 실험할 수 있다.

$$
\widehat J(\bar a)-\widehat J(a) > \kappa_{\bar a\to a}+b_t.
$$

b_t[CU]는 예측오차에 대한 변경 안전마진이며 학습/검증판에서만 정한다. 보류하면 안전·법·서비스 제약을 위반하는 경우 이 조건으로 조치를 막지 않는다. 최적성 정리나 상용 4PL 공통 규칙은 아니다. κ와 b의 자동차 실측 보편 범위: **not found**.

전이 타당성: 항공의 희소 지상 자원과 후속 항편 연결은 자동차 도크와 상·하류 생산 의존성의 좋은 유추다. 그러나 항공기의 순차 회전과 자동차 BOM의 AND 조건은 동일한 그래프가 아니다. 항공 연구의 지연 배율을 자동차 공장에 그대로 대입하지 않고, 실제 BOM·생산시간·공용 도크로 직접 영향을 계산해야 한다. 근거: https://doi.org/10.1016/j.cor.2021.105602

## 3. 응급의료와 차량 플랫폼: 당장 해결과 미래 대응능력의 경합

### 3.1 응급의료의 대응 가능 차량 유지

[연구] Yamil Essus, Rodrigo De La Fuente, Akshay Venkitasubramanian (2024; online 2023), Real-time optimization for relocation and dispatching of Emergency Medical Services with balanced workload and outsourced ride-hailing services, Computers & Industrial Engineering 187, 109823. New York City를 대상으로 DES와 온라인 최적화를 연결하고 위급 환자의 응답/생존 함수, 차량의 작업부하, 낮은 긴급도 호출의 외부 차량 이관을 함께 비교했다. 공개 초록은 4분 미만에 응답한 생명위협 호출의 평균 비율이 기존 커버리지 모델보다 10% 넘게 증가했다고 보고한다. 원문 표현의 %가 상대 증가인지 퍼센트포인트인지 확인되지 않아 pp로 고쳐 쓰지 않는다. 총 주행거리 증가도 보고되며 정확한 증가폭은 **not found**. https://doi.org/10.1016/j.cie.2023.109823 ; https://www.sciencedirect.com/science/article/pii/S0360835223008471

[연구] Samuel Ridler, Andrew J. Mason, Andrea Raith (2022; online 2021), A simulation and optimisation package for emergency medical services, European Journal of Operational Research 298(3), 1101–1113. JEMSS는 배차 및 재배치 정책을 시뮬레이션에서 교체하고 최적화할 수 있도록 구성됐다. https://doi.org/10.1016/j.ejor.2021.07.038 ; https://github.com/uoa-ems-research/JEMSS.jl

### 3.2 M-B: 커버리지와 예비 차량을 명시적으로 정의

[제안] j가 미래 위험 작업 또는 잠재 결품 상황이라고 하자. w_j는 해당 상황의 상대 중요도(무차원), τ_j는 허용되는 최종 사용 가능 시각[틱], a는 현재 조치, e_vj(a)는 현재 조치를 집행한 후 트럭 v가 j에 필요한 적재·운전·하역을 완료할 수 있는 가장 이른 예측시각[틱]. 물량·차종·운전자 조건이 맞지 않으면 e_vj=∞. 커버리지 지표의 간단한 형태:

$$
K_j(a)=\sum_v \mathbf1\{e_{vj}(a)\le \tau_j\},\qquad
Coverage(a)=\frac{\sum_j w_j\mathbf1\{K_j(a)\ge1\}}{\sum_j w_j}.
$$

분모는 미리 정한 동일한 위험 작업 집합 및 양의 가중치 합계다. 분모 0이면 NA. 단위는 비율(0~1). 한 차량이 두 곳에 동시에 갈 수 없으므로 K_j와 Coverage는 단독 도달 가능성에 관한 선별 지표이고 동시 복구를 보증하지 않는다. 복수 상황 대응 가능성을 계산할 때는 차량의 시간·용량 제약을 둔 공동 매칭으로 최대 구제 건수 또는 회피 손실을 구한다. 법정 휴식 중이거나 도크가 포화된 빈 트럭을 예비력으로 세지 않는다.

중요한 차이: '차량 idle=0'이 반드시 나쁜 것이 아니며 'idle>0'도 대응 가능을 보장하지 않는다. 차량의 가용성은 위치·시각·남은 근무시간·적재·연결 가능한 도크에 의해 달라진다(우리 엔진의 구조에서 도출). 커버리지 최소화/최대화 자체를 장부 목표로 바꾸기보다는 미래 대응능력에 관한 계측과 후보 선택 가설로 시험한다. 근거 개념: https://doi.org/10.1016/j.cie.2023.109823

### 3.3 M-C: 차량을 고정 CU/틱이 아니라 미래 상태의 가치로 평가

[연구/사례] Yan Jiao, Xiaocheng Tang, Zhiwei Qin, Shuaiji Li, Fan Zhang, Hongtu Zhu, Jieping Ye (2021), Real-world ride-hailing vehicle repositioning using deep reinforcement learning, Transportation Research Part C 130, 103289. 오프라인 학습한 시공간 가치함수를 온라인 계획에 결합하고 실제 운전자와 실험했다. 정확한 효과 크기는 확인한 초록에 없으므로 **not found**. https://doi.org/10.1016/j.trc.2021.103289 ; https://arxiv.org/abs/2103.04555

[사례/연구] Soheil Sadeghi Eshkevari, Xiaocheng Tang, Zhiwei Qin, Jinhan Mei, Cheng Zhang, Qianying Meng, Jia Xu (2022), Reinforcement Learning in the Wild: Scalable RL Dispatching Algorithm Deployed in Ridehailing Marketplace, ACM KDD, 3838–3848. 온라인 매칭과 가치 갱신을 분리하고 배정 실패 위험을 제어한다. 저자 발표 기준, DiDi 여러 도시의 온라인 A/B 시험에서 총 운전자 수입 1.3% 초과 개선, 전면 적용 후 인과추론에서 주요 지표 최대 5.3% 개선을 보고했다. 서로 다른 평가 방법 및 지표이므로 합산하거나 자동차 생산비용 개선으로 해석하면 안 된다. https://doi.org/10.1145/3534678.3539095 ; https://arxiv.org/abs/2202.05118

[연구] Jiahui Sun, Haiming Jin, Zhaoxing Yang, Lu Su (2024), Optimizing Long-Term Efficiency and Fairness in Ride-Hailing Under Budget Constraint via Joint Order Dispatching and Driver Repositioning, IEEE Transactions on Knowledge and Data Engineering 36(7), 3348–3362. 장기 효율과 형평성, 예산을 공동 고려하는 배차·재배치 연구다. 세부 성능 수치는 확인한 출판사 서지/키워드에서는 **not found**. https://doi.org/10.1109/TKDE.2023.3348491

[제안] 차량별 독립 수익을 단순 합산하기보다는 전체 상태의 미래 비용을 정의한다. 공통 기준 정책 π0의 조건부 잔여 비용 가치함수:

$$
V_t^{\pi_0}(s)=\mathbb E_{\pi_0}\left[\sum_{u=t}^{H-1}\ell_u\,\big|\,s_t=s,I_t\right].
$$

후보 a가 기준 정책과 동일한 이후 규칙을 따른다면,

$$
Q_t^{\pi_0}(s,a)=\mathbb E\left[L_{t:t+d(a)}(s,a,\omega)+V_{t+d(a)}^{\pi_0}(s')\mid I_t\right],
$$

여기서 d(a)>0은 다음 공통 재결정 경계까지의 틱 수, L은 해당 경계 전까지의 실제 장부 비용[CU], s'는 그 시점의 전체 상태다. 후보 간 경계가 다르면 공통 예측창까지의 누적 비용과 잔여 가치를 함께 평가하여 단순한 단기 누적비 비교를 피한다. V의 부호는 '미래 비용'이므로 작을수록 좋다. 가치 기반 순위의 개선량:

$$
G(a\mid a_0)=Q_t^{\pi_0}(s,a_0)-Q_t^{\pi_0}(s,a).
$$

G>0이면 기준 대비 예상 이득. 미래 비용 V에 이미 차량·생산 정지 효과가 반영되어 있으면 별도 기회비용을 다시 더하지 않는다.

전체 가치 추정이 비싸다면, 트럭 하나를 더 가용하게 한 상태와 그렇지 않은 상태의 차이로 근사할 수 있다.

$$
\lambda_v(s,t)=V_t(s^{-v})-V_t(s^{+v})\quad[\mathrm{CU}].
$$

s^{+v},s^{-v}는 차량 v의 가용성/예약 상태만 바꾼 통제된 두 가상 상태다. v의 위치, 남은 운전시간, 적재가능 조건을 보존한다. 이 값은 구간에 대한 기회비용이지 고정 틱당 요율이 아니다. 차량 시간 k개의 사용을 금지한 상태 차이를 k로 나누면 해당 범위의 평균 한계가치[CU/틱]를 구할 수 있으나 다른 지역·차량 수·상태에도 동일하다고 가정하지 않는다. LP 완화의 용량 제약 쌍대변수도 근사 후보지만 정수/BOM 보완성 때문에 실제 한 대 추가 효과와 불일치할 수 있다.

직접 전이: 미래 가용성을 상태함수로 계산하는 원리. 제한 전이: 플랫폼의 차량 독립 가치합, 즉시 매칭, 수익 목표. TAKT는 상대적으로 작은 차량군, 연속 투어, 부품의 결합 조건, 공장 및 도크 상호작용이 있어 독립 합산을 먼저 검증해야 한다. 이미 알고 있는 미래 주문을 사용해 가치를 학습·조회하는 것도 금지한다. 전이 근거: https://arxiv.org/abs/2103.04555 ; https://arxiv.org/abs/2202.05118

## 4. 전력망과 경제학: 생산 연속성을 어떤 비용·신뢰성 척도로 다룰 것인가

### 4.1 공적 정의와 공개된 운영 최적화 규칙

[정의/규제] Regulation (EU) 2019/943, Article 2(9), 11, 25는 VOLL(Value of Lost Load)을 정전 회피에 대한 고객의 최대 지불의사를 추정한 EUR/MWh로 정의하고, 공개된 추정값과 신뢰성 기준을 요구한다. 신뢰성 기준의 표현에는 EENS(expected energy not served)와 LOLE(loss of load expectation)가 있다. 2024년 통합본: https://eur-lex.europa.eu/eli/reg/2019/943/2024-07-16/eng ; 원 규정: https://eur-lex.europa.eu/eli/reg/2019/943/oj

[정의/공식 평가 문제] Jesse Holzer, Carleton Coffrin, Christopher DeMarco 외 (2024), Grid Optimization Competition Challenge 3 Problem Formulation, 2024-01-22, DOE ARPA-E/PNNL. 4.1절 식 (1)~(5)의 시장잉여 최대화는 기본 상태, 사고 후 최악 상태 및 사고 후 평균 상태의 항을 함께 둔다. 4.3절에는 구역별 예비력 부족 및 벌점, 4.4절에는 상태전환 및 시동/정지 조건이 포함된다. 이는 해당 공개 경진대회의 문제정의이지 모든 실시간 전력사업자의 보편 배차식은 아니다. https://data.openei.org/files/5997/Challenge3_Problem_Formulation_20240122.pdf

원문 구조(최대화 방향):

$$
z^{ms}=z^{base}+\sum_t z^{ctg,min}_t+\sum_t z^{ctg,avg}_t,\quad
z^{ctg,min}_t=\min_{k\in K}z^{ctg}_{tk},\quad
z^{ctg,avg}_t=|K|^{-1}\sum_{k\in K}z^{ctg}_{tk}.
$$

z는 원 문제에서 시장잉여 목적 항(화폐가치), K는 평가 사고 집합, t는 원 문제의 시간 구간, K가 공집합일 때 두 사고 항은 0이다. 우리 엔진의 비용 최소화로 전환할 때 부호를 바꿔야 한다. 근거: 같은 공식 문제정의 4.1절 식 (1)~(5) 및 4.3절. 전력망의 해당 정식화는 사고 시나리오 평가·예비력 검증을 벤치마크에 통합한 좋은 사례다.

### 4.2 2024년 VOLL의 실측·설문·경제모델 비교 — 한 개 상수의 위험

[사례/공식 공개 데이터] ACER, Figure 3, 2024-11-06 갱신. 보고된 VOLL과 거시경제 기반 비교값(단위: 천 EUR/MWh)의 일부.

| 국가 | 보고 VOLL | 거시경제 비교값 |
|---|---:|---:|
| 독일 | 12.24 | 12.92 |
| 체코 | 16.00 | 6.08 |
| 프랑스 | 33.00 | 9.19 |
| 네덜란드 | 68.89 | 15.61 |
| 그리스 | 6.84 | 6.65 |

표의 13개 관측 국가/지역 중 보고값 범위 6.84~68.89천 EUR/MWh(해당 표의 최솟값과 최댓값). 국가별 보고값은 표에 수록된 추정값으로 실제 실시간 정전 피해액의 실측 범위가 아니다. https://aegis.acer.europa.eu/chest/dataitems/645/view

같은 기관의 Figure 5에 제시된 체코의 평가 방법별 값: WTP 11,308, WTA 58,260, 거시경제 6,080 EUR/MWh. 정의 및 조사법에 따라 숫자가 달라짐을 보여준다. https://aegis.acer.europa.eu/chest/dataitems/646/view

TAKT로의 교훈은 '생산 정지 비용은 전력 VOLL만큼 비싸다'가 아니다. 하나의 회피 손실 계수는 비용의 정의, 책임 주체, 회피 가능성, 집계 단위 및 추정 방식이 있어야 의미가 있다. 회피 가능한 생산 공헌이익, 계약 페널티, 추가 임금, 고객 파급 비용이 무엇인지 구분하고 중복 합산을 피한다. 시뮬레이터 장부의 CU/틱은 프로젝트가 정한 모형 계수이며 ACER 값에서 변환하지 않는다. OEM별 라인 정지 CU/틱 및 긴급운송 비용 승인 가격의 근거: **not found**.

### 4.3 M-D: LOLE/EENS를 본뜬 빈도·시간·결손량의 분리

[제안] p 라인이 수요가 있고 자재 때문에 시작하지 못하는 틱의 지시함수를 B_p(u,ω)라 정의한다. u∈[0,H), 0 또는 1. 조건부 미래 또는 독립 실행에서 다음을 별도로 측정한다.

$$
S(\omega)=\sum_p\sum_{u=0}^{H-1} B_p(u,\omega),\quad
P_{\rm any}=\Pr(S>0),\quad
ES=\mathbb E[S].
$$

S[라인-틱], ES[기대 라인-틱], P_any[무차원]이다. 여러 공장이 동시에 정지하면 여러 라인-틱으로 센다. 전사 정지 시간(어느 한 라인이라도 정지한 틱 수)은 별개 지표이며 S와 혼용하지 않는다. 라인-시간 환산은 S/120. 공급망 결손량 Q_loss는 동일한 주문 집합의 요구 수량 대비 실제 미충족 수량[개]으로 별도 산출하되, 부품과 완성품 수량은 합산하지 않고 품목/생산단계별로 기록한다. 시뮬레이션 종료에 의한 미완료도 따로 센다.

예비력 개념을 가져온 stress-reserve KPI:

$$
R_{z,t}=\sum_v \mathbf1\{v\ \mathrm{can\ legally\ serve\ at\ least\ one\ declared\ need\ in\ zone}\ z\ \mathrm{within}\ L\}.
$$

z는 사전 정의한 지역/공장 그룹, L은 응답 창[틱], R은 차량 수. 같은 v가 여러 z에 속할 수 있으므로 구역 합계를 전사 차량 수로 사용하지 않는다. 실제 동시 충격에서 매칭 가능한 필요 건수를 별도 계산한다. 실측 필요한 예비차량 수와 허용 창 L: **not found**. 개발판에서만 조정한다.

전이 근거는 전력규정의 서로 다른 신뢰성 척도와 GO의 예비력 및 사고 평가다. 정확히 동일한 법적 기준 또는 단위라고 부르지 않는다. https://eur-lex.europa.eu/eli/reg/2019/943/oj ; https://data.openei.org/files/5997/Challenge3_Problem_Formulation_20240122.pdf

## 5. 금융·확률적 OR: 평균 이득과 꼬리위험을 분리하는 방법

### 5.1 M-E: 위험회피형 목적과 시나리오

[정의] R. Tyrrell Rockafellar, Stanislav Uryasev (2000), Optimization of conditional value-at-risk, Journal of Risk 2(3), 21–41. 2021년 이전이나 CVaR의 정의를 확인하기 위한 원 논문이다. https://doi.org/10.21314/jor.2000.038

비용 손실 L에 대해 신뢰수준 β∈(0,1):

$$
CVaR_\beta(L)=\min_{\eta\in\mathbb R}\{\eta+(1-\beta)^{-1}\mathbb E[(L-\eta)_+]\}.
$$

η와 L 및 CVaR의 단위는 CU, β는 무차원. 같은 확률의 M개 시나리오의 표본형은 기대값을 M분의 1 합으로 바꾼다. 이 식은 점질량이 있는 이산분포에도 적용할 수 있으므로 단순히 VaR 이상 관측치 전체의 평균을 취하는 모호한 방식 대신 사용한다.

[제안] X(a,ω)를 후보 a의 공통 평가창 비용(장부의 정지+보정 지각+운송+재고 및 중복 없는 잔여가치)이라 할 때 다음 위험-비용 목적을 비교한다.

$$
J_\lambda(a)=(1-\lambda)\mathbb E[X(a,\omega)\mid I_t]
+\lambda CVaR_\beta(X(a,\omega)\mid I_t),\quad 0\le\lambda\le1.
$$

또는 위험에 민감한 생산 서비스 계약이라면 총비용 평균을 최소화하되 다음을 제한한다.

$$
\Pr(S_{\rm critical}(a)>B\mid I_t)\le\epsilon
\quad\text{또는}\quad
CVaR_\beta(S_{\rm critical}(a))\le b.
$$

S_critical은 사전에 정의한 핵심 라인의 자재부족 정지량[라인-틱], B와 b는 같은 단위, ε는 허용 확률. 위 값은 고객/프로젝트 정책 선택사항이다. β·λ·ε의 자동차 4PL 공통값: **not found**. 0.9/0.95 등은 시험값일 수 있으나 확인된 현장 규칙은 아니다. 현재 사건에 의해 이미 발생해 되돌릴 수 없는 비용은 모든 후보에서 공통이어야 한다. 장부 전체에 CVaR를 적용하는 것과 정지량에 CVaR 제약을 적용하는 것을 별개 팔로 평가한다.

꼬리 평가에는 충분한 독립 시나리오가 필요하다. 예를 들어 M=20, β=0.95인 균등 시나리오 표본에는 상위 5% 질량이 사실상 한 개밖에 없다(산술적 결과). 따라서 온라인 소수 시나리오의 꼬리점수와 충분한 독립 held-out 시드의 사후 꼬리 KPI를 구분하고 민감도 분석을 한다. 또한 매 틱 재계획할 때 고정 창 CVaR를 반복한다고 해서 다단계 시간일관 위험 최적화가 보장되는 것은 아니다. 이번 방법의 주장은 해당 이동창 휴리스틱의 실험 성능에 한정한다.

### 5.2 2023년 이후의 분포강건 연구

[연구] Yifan Xu, Sebastian Wandelt, Xiaoqian Sun (2023), A distributionally robust optimization approach for airline integrated recovery under in-flight pandemic transmission risks, Transportation Research Part C 152, 104188. 확률분포 자체의 불확실성을 Wasserstein 거리로 모델링하며 항공기·승무원·승객 복구를 공동 최적화한다. 실제 항편 일정과 감염 모델의 계산 사례에서 예상 감염자 45% 감소, 취소/지연율 증가 4% 미만을 보고한다. 이는 감염 모형을 포함한 해당 사례 결과이며 감염의 실측 감소나 자동차 정지비 개선이 아니다. https://doi.org/10.1016/j.trc.2023.104188 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10246463/

분포강건(DRO)의 일반 형태를 우리 문제로 옮기면:

$$
\min_{a\in A(I_t)}\sup_{P:W(P,\widehat P_t)\le\rho}
\mathbb E_{P}[X(a,\omega)].
$$

P̂_t는 당시 관측으로 구성한 경험/예측분포, W는 명시한 기저거리의 Wasserstein 거리, ρ는 그 거리와 같은 단위의 모호성 반경이다. 이동시간[틱]과 수요[개]를 함께 쓰면 정규화 및 비용 기반 스케일을 사전 고정한다. ρ=0이면 경험분포에 대한 최적화가 되지만 ρ의 크기를 hold-out 성능을 보고 역선택하면 독립 검증이 아니다. 실제 충격 결합분포를 추정할 자료가 없을 경우 강건성이 있다고 광고하지 않고, 먼저 소수의 명시적 상관 충격으로 스트레스 시험한다. 우리 문제의 ρ와 합리적인 거리 함수 실측값: **not found**.

[연구] Shoki Yamao, Ken Kobayashi, Ryo Matsui, Shota Nagai, Naoki Nishimura, Kazuhide Nakata (2026), Robust Decision-Focused Learning via Worst-Case Regret Minimization, UAI 2026, PMLR 337, 7701–7736. 공개 출판 색인 초록은 계수 측정오차와 배포 시 분포 이동을 각각 불확실성 집합 및 Wasserstein 모호성 집합으로 다루는 후회 손실을 제안한다. 직접 페이지 열기는 캐시 오류였으므로 초록의 범위만 인용하며 세부 실험 수치·정리 조건은 **not found**. https://proceedings.mlr.press/v337/yamao26a.html

전이 순서: SAA(표본 평균) → 꼬리 KPI → CVaR 민감도 → 검증된 분포 데이터가 있을 때 DRO. 강건 최적화가 항상 비용 절감에 유리하거나 필요하다는 증거는 없다. 항공 사례의 목적과 자동차 서비스 계약이 다르며, 잘못된 모호성 집합은 과도한 긴급운송 또는 지나친 보수성을 초래할 수 있다는 점을 우리 테스트로 검증한다.

## 6. 통계·ML: 예측이 맞는가와 결정이 좋은가를 분리

### 6.1 M-F1: 2021~2024 적응형 conformal prediction

[정의/연구] Isaac Gibbs, Emmanuel J. Candès (2021), Adaptive Conformal Inference Under Distribution Shift, NeurIPS 34. 원문 3쪽 식 (2), 2.1절. https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://proceedings.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf

목표 오포함률 α∈(0,1), 관측 순번 i, 예측 구간 C_i(α_i), 실제 관측 Y_i, 오포함 지시자 err_i=1{Y_i∉C_i}. 원 논문의 적응식:

$$
\alpha_{i+1}=\alpha_i+\gamma(\alpha-err_i),\qquad \gamma>0.
$$

α, α_i, γ는 무차원. α_i가 작을수록 일반적으로 더 넓은 구간을 만든다. 원 논문 실험에는 γ=0.005가 사용됐고 시장 변동성 예에서 α=0.1, 이전 1,250 거래일로 모형/점수 추정이 소개된다(해당 논문 조건). 이는 물류 데이터의 검증된 설정이 아니다. 동일 선형 갱신을 합하면 다음 항등식이 성립한다.

$$
\frac1N\sum_{i=1}^N err_i=\alpha+\frac{\alpha_1-\alpha_{N+1}}{\gamma N}.
$$

장기간 포함 빈도를 관리하는 논리이며, 유한한 특정 사건에서 90% 조건부 확률을 보증하는 식은 아니다. 원 알고리즘의 경계 처리와 달리 임의 clipping을 적용하면 이 단순 항등식도 그대로 유지되지 않는다.

[연구] Margaux Zaffran, Olivier Feron, Yannig Goude, Julie Josse, Aymeric Dieuleveut (2022), Adaptive Conformal Predictions for Time Series, ICML, PMLR 162:25834–25866. 시계열의 의존성과 적응률을 연구하고 온라인 전문가 결합 AgACI를 제안한다. https://proceedings.mlr.press/v162/zaffran22a.html

[연구] Gibbs & Candès (2024), Conformal Inference for Online Prediction with Arbitrary Distribution Shifts, Journal of Machine Learning Research 25(162), 1–36. 고정 적응률 대신 시간에 따라 적응률을 조절하며 지역 시간창의 regret을 다룬다. 금융 변동성과 COVID-19 발생수 예측에서 시험됐다. https://www.jmlr.org/beta/papers/v25/22-1218.html

[제안] TAKT의 예측 순번 i는 실제 배송/하역 결과가 확인되는 순서(30초마다 독립 표본으로 세지 않음), Y_i는 그 배송의 사용 가능 시각[틱], m_i는 당시의 ETA 예측[틱]이라 하자. 예측 전에 얻은 최근 잔차 r_i=Y_i-m_i의 경험 분위수를 q_i라 하면, 단측 상한 예측은

$$
U_i=m_i+\widehat q_i(1-\alpha_i),\qquad err_i=\mathbf1\{Y_i>U_i\}.
$$

기준 경보의 예상 결품시각 τ_i에 대해 U_i>τ_i이면 위험 재평가 후보. 이 규칙은 도착시간 상한을 보수적으로 이용할 뿐 P(실제 결품)>α_i를 뜻하지 않는다. 결품시각도 불확실하면 도착 및 소비 시나리오를 함께 만들거나 두 변수의 차이 Y_i-τ_i를 직접 예측할 수 있다. 동일 충격으로 여러 노선이 늦어지는 경우 독립 구간에서 공동 확률을 곱하지 않는다.

실행 중 결과가 아직 확인되지 않은 배송은 학습 라벨에서 누락될 수 있다. 취소/경로 변경 및 종료 미완료로 인해 생기는 선택 편향을 기록하며, 동일 예측 시점과 같은 결과 정의로만 오포함률을 평가한다. 지연된 피드백으로 갱신할 때 원 논문의 즉시 피드백 정리가 자동으로 보장되는 것은 아니다. 결과 확인 순서, 사건 유형, 중복 예측 여부를 고정하고 종료 시 미확인 비율을 함께 보고한다.

필수 KPI: 한쪽 구간 경험 포함률 = 1−오포함건/관측 완료 예측건; 평균 상한 여유 = 평균(U_i−m_i)[틱]; 오포함률을 노선·판·충격 유형·예측 선행시간별로 분해. 너무 넓은 구간으로 100% 포함을 달성하면 운영 유용성이 떨어질 수 있으므로 포함률과 실제 긴급운송/정지 비용을 함께 비교한다. 지역/개별 공장에 관한 유한표본 보장 및 최적 γ: **not found**.

### 6.2 M-F2: Decision-Focused Learning (DFL)와 후회량

[정의/연구] Adam N. Elmachtoub, Paul Grigas (2022; online 2021), Smart “Predict, then Optimize”, Management Science 68(1), 9–26. https://doi.org/10.1287/mnsc.2020.3922 ; 공개 저자 원문 3절: https://arxiv.org/abs/1710.08005

선형 목적 비용 벡터 c, 예측 벡터 ĉ, 공통 실행 가능 집합 W, z*(c)=min_{w∈W}cᵀw, W*(ĉ)는 예측 목적의 최적해 집합. 원 논문의 보수적 SPO 손실 및 SPO+ 대리 손실:

$$
\ell_{SPO}(\hat c,c)=\max_{w\in W^*(\hat c)}c^Tw-z^*(c).
$$

$$
\ell_{SPO+}(\hat c,c)=
\max_{w\in W}(c-2\hat c)^Tw+2\hat c^Tw^*(c)-z^*(c).
$$

w*(c)는 실제 비용의 선택된 최적해, w는 결정 변수, 곱 cᵀw가 CU가 되도록 계수를 정의. 동률일 때 SPO의 최악해 정의는 실제 정책의 고정 tie-break를 평가하는 것과 다를 수 있다. SPO+는 원 문제의 선형 목적 및 조건에서 볼록 상계로 제안된 것이며 임의의 비선형 DES에 대한 보장이 아니다.

[연구] Bo Tang, Elias B. Khalil (2024), PyEPO: a PyTorch-based end-to-end predict-then-optimize library for linear and integer programming, Mathematical Programming Computation. 목적계수를 예측하는 선형/정수계획용 도구. https://doi.org/10.1007/s12532-024-00255-x ; https://github.com/khalil-research/PyEPO

[연구] Jayanta Mandi, James Kotary, Senne Berden, Maxime Mulamba, Victor Bucarey, Tias Guns, Ferdinando Fioretto (2023 공개 프리프린트), Decision-Focused Learning: Foundations, State of the Art, Benchmark and Future Opportunities. 저자 원문은 7개 문제에서 11개 방법을 비교한다. 해당 비교의 최종 출판 venue는 이번 조회에서 확정하지 못해 arXiv 판을 명시한다. https://arxiv.org/abs/2307.13565 ; https://github.com/PredOpt/predopt-benchmarks

[연구] Lingkai Kong, Wenhao Mu, Jiaming Cui, Yuchen Zhuang, B. Aditya Prakash, Bo Dai, Chao Zhang (2025), DF²: Distribution-Free Decision-Focused Learning, UAI, PMLR 286:2269–2290. 확률적 예측 모형의 오지정, 유한표본 근사, 기울기 근사 문제를 줄이고 기대 목적함수를 직접 학습하는 구조를 제안하여 합성 2개·실제 3개 문제에서 평가했다. 자동차 관제탑에 대한 실증은 **not found**. https://proceedings.mlr.press/v286/kong25a.html ; https://github.com/Lingkai-Kong/DF2

[연구] Junhyeong Lee, Sangjin Jin, Yongjae Lee (2026), Decision-Focused Learning via Tangent-Space Projection of Prediction Error, ICML, PMLR 306:63863–63883. 공개 초록에 따르면 활성 제약의 국소 안정성 등 조건에서 regret의 기울기를 접공간 투영과 곡률로 표현하는 PEAR를 제안했다. LP와 실제 QP 문제 실험을 보고하지만 정수 투어 및 BOM의 비연속 제약에는 그대로 적용할 수 없다. 직접 열기 캐시 오류로 초록 범위만 인용. 수치 결과 **not found**. https://proceedings.mlr.press/v306/lee26q.html

[제안] 당장 ML 모델을 복잡하게 만들기 전에 DFL의 **평가 지표**만 도입할 수 있다. 고정된 작은 상태 s의 모든 합법 후보 a를 공통 예측조건/사후 시나리오로 평가할 수 있다면 다음 손실을 정의한다.

$$
R(s,\hat a;\omega)=X(\hat a,\omega)-\min_{a\in A(s)} X(a,\omega)\ge 0.
$$

X가 동일 미래·동일 후속 규칙의 전체 비용일 때만 유효하다. 단일 실현 미래 ω에 대한 우변의 최솟값은 사후 선택의 상계이므로 온라인 정답으로 쓰지 않는다. 온라인에서 접근 가능한 동일 조건부분포에 대한 최적 후보 a*와도 비교한다.

$$
R_{\rm online}(s,\hat a)=\mathbb E[X(\hat a,\omega)\mid I_t]-\min_{a\in A(s)}\mathbb E[X(a,\omega)\mid I_t].
$$

조건부 분포를 표본으로 근사하는 경우 독립 평가 시나리오로 선택 편향을 점검한다. 두 regret 모두 CU이며, 첫 값은 단일 실현에 대해 비음수, 두 번째는 참 조건부 기대값 기준 비음수다. 추정 표본에서 음수 추정이 나오면 표본오차·정확 후보집합 여부를 확인한다.

후보 선별 평가에는 K개 내 참조 최적 후보 포함률, 선택 후 regret, 최고 후보를 놓친 상태의 손실 분포, 그리고 계산시간을 함께 기록한다. 동률인 최적해가 여럿이면 그중 어느 하나 포함 시 성공으로 정의한다. K는 개발판과 결정예산으로 정하고 시험판에서 고치지 않는다. ETA MAE/MSE 개선은 보조 지표다. 다음 단계로 후보쌍의 가치 차이 학습 또는 PyEPO 선형 근사를 검토하되 법/물리 제약 검사기를 그대로 유지한다. ML의 점수로 불법 후보를 가능하게 만들지 않는다. 근거: https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1007/s12532-024-00255-x

## 7. (c) 보고된 정량값 및 전이 한계

비교 가능한 효과 크기라고 생각하기 쉬운 수치들을 출처가 정의한 지표별로 분리했다. 서로 단위 및 분모가 다르므로 합산·메타평균을 하지 않는다.

| 근거(연도/venue) | 보고값/조건 | 해석 및 전이 판정 |
|---|---|---|
| Evler et al. (2022), Computers & Operations Research, https://doi.org/10.1016/j.cor.2021.105602 | Frankfurt 중심 17회전, 약 30분 지연 시 기존 항공 복구 대비 비용 49% 절감, 중·고 지연에서 통합 효과 최소 21% | 지상자원과 회전 일정의 공동 평가를 시험할 근거. 원 모형의 항공 비용·조건으로 제한 |
| Eshkevari et al. (2022), KDD, https://arxiv.org/abs/2202.05118 | 다도시 실제 A/B 총 운전자 수입 1.3% 초과 증가; 전면 적용 후 인과 추정 최대 5.3% | 미래 가치 온라인 배차의 사례. 같은 비교가 아니며 차량 플랫폼 수익과 TAKT 장부는 다른 단위 |
| Xu et al. (2023), TR-C, https://doi.org/10.1016/j.trc.2023.104188 | 감염 확률 모델을 사용한 실제 항편 일정 계산 실험: 기대 감염 45% 감소와 취소/지연율 증가 4% 미만 | 상충 목표·불확실성 처리 방법만 전이. 항공 감염률 자체는 전이 금지 |
| Essus et al. (2024), C&IE, https://doi.org/10.1016/j.cie.2023.109823 | NYC DES에서 위급 호출 4분 미만 응답 비율의 평균이 10% 초과 증가라는 초록 보고 | 커버리지·응답·주행 비용의 상충 구조. 퍼센트포인트 여부와 정확한 거리 변화 **not found** |
| ACER (2024), 공식 Figure 3, https://aegis.acer.europa.eu/chest/dataitems/645/view | 보고된 VOLL 6.84~68.89천 EUR/MWh(수록 13개 지역), 체코 16.00 대 거시 비교값 6.08 | 비용 정의와 조사법 민감도의 증거. 자동차 정지비로 변환 불가 |
| Gibbs & Candès (2021), NeurIPS 원문 https://proceedings.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf | γ=0.005, 금융 예 α=0.1 및 1,250일 이력 | 적응 갱신의 공개 예시. 자동차 데이터의 γ와 필요 표본 수는 별도 실험 |
| DOE/PNNL GO Challenge 3(2023 시험, 2024 공개), https://data.openei.org/submissions/5997 | Event 4 14개 팀, 669개 시나리오(39개는 스위칭 유무 둘 다), 공개 합성 591개·9개 네트워크 | 블라인드 비교, 제약 검증기, 계산 예산 및 실행 가능성 로그의 참고. 전력 성능을 물류 성능으로 해석하지 않음 |
| Kong et al. (2025), UAI, https://proceedings.mlr.press/v286/kong25a.html | 합성 2개 및 실제 3개 문제에서 DF² 평가 | 후보 가치 직접 학습의 연구 방향. 자동차 실측 개선률 **not found** |
| Lee et al. (2026), ICML, https://proceedings.mlr.press/v306/lee26q.html ; Yamao et al. (2026), UAI, https://proceedings.mlr.press/v337/yamao26a.html | 공개 초록: 계산 효율·강건 regret 각각 개선. 정확 효과 범위 **not found** | 최신 알고리즘을 검토하되 실제 DES 성능 보장은 없음 |

추가 검색 요청값 중 **not found**: 자동차 관제탑 동시 예외 정렬에서 사용되는 공개 표준 λ, β, ε, 예비차량 비율, 변경 비용 b/κ, 실제 30초 배차 시점의 예측오차 분포, 지역별 트럭 시간 한계가치, 도크·상류와 하류를 포함하는 공개 실제 개입 로그 및 동일 사건의 복수 행동 결과. 임의의 유로 환율이나 추정 가중치로 채우지 않는다.

## 8. (d) 공개 데이터와 구현 — 자동차 현장 학습 자료와 알고리즘 검증 자료의 구별

| 자료 | 제공 내용 및 접근 조건 | 우리가 사용할 용도 |
|---|---|---|
| ARPA-E GO Challenge 3, PNNL 2024, DOI https://doi.org/10.25984/2426334 ; https://data.openei.org/submissions/5997 ; https://catalog.data.gov/dataset/arpa-e-grid-optimization-go-competition-challenge-3 | 공개 합성 입력, 결과, Sandbox, 데이터 형식, 해 검증 코드; 카탈로그 CC BY 4.0. 산업 시나리오 원데이터 비공개 | 벤치마크 설계, 정답 검증기, 제약별 결과와 timeout 집계의 구조. 전력 데이터로 트럭 정책 학습하지 않음 |
| GO 문제정의, Holzer 외(2024) https://data.openei.org/files/5997/Challenge3_Problem_Formulation_20240122.pdf | 공개 67쪽 공식 정식화, 실행 가능성 및 평가 목적 | 사고/예비력의 평가 규칙 참고 |
| ACER VOLL Figure 3·5, https://aegis.acer.europa.eu/chest/dataitems/645/view ; https://aegis.acer.europa.eu/chest/dataitems/646/view | 표 열람 및 CSV/Excel 내보내기 UI. 내보내기 목적 입력 요구; 재배포 라이선스 상세 **not found** | 손실 계수 추정방식 민감도에 대한 참고만 |
| JEMSS.jl, Ridler/Mason/Raith (2022) https://github.com/uoa-ems-research/JEMSS.jl ; https://doi.org/10.1016/j.ejor.2021.07.038 | Julia EMS DES·최적화 소스, Apache-2.0 코드 라이선스. 도시별 원자료의 출처와 라이선스는 따로 확인해야 함 | 정책 교체 및 차량 상태 기록 구조, 동적 재배치 비교 |
| PyEPO, Tang/Khalil (2024) https://github.com/khalil-research/PyEPO ; https://doi.org/10.1007/s12532-024-00255-x | MIT 코드 라이선스, 선형/정수 목적계수 학습, 예제와 재현용 MPC 브랜치. 솔버별 별도 라이선스 | 소형 후보 최적화에 regret 학습을 검증; DES 전체를 교체하는 라이브러리는 아님 |
| PredOpt benchmark, Mandi 외 https://github.com/PredOpt/predopt-benchmarks ; https://arxiv.org/abs/2307.13565 | 공개 저자 링크·다수 결정 문제 비교, 개별 코드/데이터 재사용 약관은 이번 확인에서 **not found** | 여러 손실 함수에 대한 비교방법 참고. 라이선스 확인 전 통합하지 않음 |
| DF², Kong 외(2025), https://github.com/Lingkai-Kong/DF2 ; https://proceedings.mlr.press/v286/kong25a.html | 저자가 공개 코드 링크를 명시, 재사용 라이선스 및 설치 재현 여부 **not found** | 확률 예측 없이 기대 목적을 직접 학습하는 대안 검토 |
| Gibbs/Candès (2024) https://www.jmlr.org/beta/papers/v25/22-1218.html | JMLR 원문 및 저자 코드 링크 제공, 코드 재사용 라이선스는 미확인 | ACI 계열 방법의 실험 비교. 기존 내부 ETA 모델에 작은 보정기로 도입 |
| 자동차 실제 공장별 동시 예외 스냅샷/복수 대응 반사실 결과/긴급운송 원가 | 공개 검증 가능한 데이터 **not found** | 내부 DES 스냅샷에서 조건부 후보 비교 데이터를 새로 생성하되 실제 공장 실측인 것처럼 표시하지 않음 |

공개 접근은 상업적 재배포 허가와 동일하지 않다. 위에 표시한 라이선스는 코드/자료별 범위다. 기존 Q130의 OR-Tools/동적 VRP 벤치마크 목록을 반복하지 않았다. 이웃 분야의 코드와 데이터를 다운로드·실행·성능 재현한 것은 아니며, 공개 문서 및 저장소 설명 확인에 한정한다.

## 9. (e) TAKT에서 재현 가능한 반증 시험

### 9.1 기존 Q130 대비 변경 사항과 공정한 기준

[제안] 먼저 기준판의 현재 활성 정책 B0을 봉인하고, 기존 Q130의 공동 후보 평가를 구현한 B4(실제 구현 전이면 동일한 사양의 참조 정책을 먼저 구축)를 추가 참조로 사용한다. B4는 법·물리 제약, 공통 후보 생성 및 평균 증분비용 평가를 가진다. 이번 질문은 B4에서 더 나아가 미래 가치, 변경 안정성, 꼬리, 예측 및 학습이 **추가 개선을 주는지**다. 기존 기준을 제거하고 새 방법끼리만 비교하지 않는다.

유한 종료 H에서 미완료 작지의 지각 누락은 기존 Q130이 지적했으므로 재조사하지 않는다. 동일 보정 장부와 기존 장부를 나란히 기록하되 후보 정책이 계산하는 비용과 판정 장부가 불일치하지 않도록 한다. q_j가 고정 전체 작지 수량, d_j due, C_j 종료 틱(미완료는 ∞), r_j CU/(개·틱)라면 H까지 발생분은 q_j r_j[min(C_j,H)−d_j]_+이다. 실행 전부터 지각된 주문이 존재하면 시작 경계 이전 발생분을 차감한다. 기존 실제 장부의 항목 자체를 변경하는 실험이 아니라 평가 계측을 먼저 추가한다. 이 식은 사용자 정의로부터 도출했으며 자동차 표준 산식은 **not found**. 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q130/webgpt.md

| 팔 | 변경점(B4 대비 하나씩) | 핵심 판정 |
|---|---|---|
| A0 | 현재 활성 B0 | 실제 기준 |
| A1 | B4 평균 비용 공동 비교, 공통 이동창과 시나리오 | 이번 추가 방법의 직접 비교 기준 |
| A2 | A1 + 잔여 상태 V_h 또는 커버리지 기반 근사 | 단기 정지를 줄이지만 다음 결품을 악화하는 선택이 감소하는가 |
| A3 | A1 + 실행 확정 동결 및 변경 안정성. 실제 변경비가 있으면 기록하여 모든 팔 비용에 동일 반영 | 불필요 재계획 감소 및 비용/서비스 비열화 |
| A4 | A1 + CVaR/평균 목적(또는 서비스 꼬리 제약을 별도 팔로) | 같은 평균비용 허용범위에서 꼬리 정지가 감소하는가 |
| A5 | A1 + ETA 불확실성 보정, 동일 시나리오 생성 예산 | 예측 포함률 및 실질 regret/정지가 개선되는가 |
| A6 | A1 + 후보 regret 기반 오프라인 학습/선별, 최종 합법성 검사 유지 | 동일 wall-clock 예산에서 더 나은 실제 후보가 선택되는가 |
| A7 | 개발판에서 채택된 추가층의 조합. 구성은 held-out 실행 전 고정 | 상호작용 및 일반화 |
| E | 작은 합성 fixture의 전수 열거, 공통 조건부 예측 및 공통 후속 규칙 | 최적 후보/동률/구현 단위 검증. 미래 실현으로 열거한 것은 E-hindsight로 별도 표기 |

A2의 V_h와 위험 점수에서 이미 포함된 미래 비용을 장부에 중복 더하지 않는다. A3의 변경 불가 상태는 A0~A7 모두 지켜야 하는 공통 강제 제약이다. 변경 안전마진/재계획 방지 정책만 비교한다. A4의 평균 목적과 CVaR 목적은 동일 비용 항목을 쓰며 위험에 대한 추가 가중치를 현금 지출로 보고하지 않는다. A5와 A6는 각각 예측기/선별기 개선의 기여를 분리한다.

### 9.2 작은 fixture: 새 시각을 직접 반증하는 산술 테스트

모든 숫자는 **합성 검증값**이다. CU와 틱으로 고정하며 산업 계측값이 아니다. 공통 후보집합·후속 정책을 유지하고 법·물리 위반 후보는 먼저 제거한다.

| ID | 고정한 입력 | 정확한 기대 결과 및 검증할 층 |
|---|---|---|
| J1 미래 차량 가치 | 즉시 회피 정지비 90 vs 70, 현재 증분비 각각 20, A는 다른 지역에서 끝나 다음 예상 잔여 비용 60, B는 잔여 비용 0. 공통 기준 비용항은 소거. | 단기 G_A=70>G_B=50이나 미래 반영 순이득 A=10, B=50 → B 선택. A2가 기회비용을 포착하지 못하면 실패 |
| J2 차량 중복 커버 | V1만 두 공장에 각 10틱 내 도달할 수 있고 두 곳의 동시 작업이 동일 시간에 필요, V2는 두 곳 모두 시간 초과 | 개별 K_j=1 및 Coverage=100%지만 공동 대응은 최대 한 건. A2가 두 건을 동시에 보호한다고 주장하면 오류 |
| J3 변경 손실 | 기존 합법 계획의 창 비용 100; 후보 새 계획의 비용 95이나 기존 예약 취소 추가비 8, 다른 효과 없음 | 전체 비용 103이므로 유지. 비용 중복 또는 취소 불가 조치 집행하면 실패 |
| J4 위험 역전 | 10개 균등 시나리오, A 비용 20이 9개·220이 1개, B 모두 55. β=0.9 | 평균 A=40 < B=55, CVaR A=220>B=55. 평균-CVaR 혼합에서 λ>1/12이면 B, λ<1/12이면 A, 동률은 사전 규칙. A4의 선택 및 단위 검증 |
| J5 예측 갱신 | α=0.1, 초기 α_i=0.1, γ=0.005, err_i=1 | 다음 α=0.095; 이어 err=0이면 0.0955. 미관측 정답으로 갱신하거나 부호가 반대이면 실패 |
| J6 의사결정 손실 | 두 합법 후보 실제 비용 (100,110). 예측 P1=(106,104), P2=(80,110) | P1 MAE=6, regret=10; P2 MAE=10, regret=0. ETA/비용 예측오차 개선이 반드시 의사결정 개선이라는 가설의 반례 |
| J7 평가창 밖 가치 | A는 h에서 값비싼 타지역에 있고 B는 h에서 다음 작업 근처. 창 안의 A/B 비용은 동일, h 이후 H까지 공통 미래 1개에서 A가 50 CU 더 사용 | 정확 V_h 차이는 50, 단기 동일 점수에서 B가 우수. h를 H로 늘리면 같은 결과가 나와야 하고 잔여가치를 중복 합산하면 실패 |
| J8 동시 외생 충격 | 두 노선의 늦음 사건 각각 확률 0.1, 완전히 같은 충격으로 발생 | 동시 발생확률 0.1, 0.01 아님. 독립 샘플링을 강제한 예측기 실패 |
| J9 강건성의 가격 | 위험 사건이 한 번도 없는 고정 결정 상황, A=40 CU/B=55 CU 확정 | 양의 λ라도 두 정책 손실이 확정이므로 A 유지. 위험을 이유로 무조건 비싼 B를 선택하면 오류 |
| J10 정보 시점 | ETA 실현치/미발행 주문만 다르고 t의 관측 및 온라인 예측 난수는 같은 두 기록 | 동일 조치(정해진 tie-break 포함). 미래 실현치에 따라 조치가 다르면 누출 |

J6의 MAE는 2개 비용계수 절대오차 평균으로 정의했다(ETA MAE 예가 아님). J4는 이산 CVaR 정의에서 직접 도출된다. J1 및 J7은 B4의 후보 평가 이후 남는 상태값을 조작한 최소 사례이므로 실제 엔진에서는 해당 합성 잔여 비용을 생산·차량 행동으로 구현하고 상태 전수 열거와 대조해야 한다. 실험 통과 결과는 아직 없다. 방법론적 근거: https://doi.org/10.21314/jor.2000.038 ; https://arxiv.org/abs/2202.05118 ; https://arxiv.org/abs/1710.08005 ; https://proceedings.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf

### 9.3 시드·판·스트레스 조건의 사전 봉인

다음은 명시적 연구 설계 선택이며 기존 프로젝트의 승인값을 확인한 것이 아니다.

- 개발판: Leipzig를 사용해 후보집합, 단기 예측창/잔여 가치, 계산예산, γ 및 위험 파라미터를 정한다. Mikawa를 별도 개발 검증판으로 선택 가능하되 사용 시 기록한다. 판 간 주문 수량·공장 수가 다르므로 절대비용을 바로 평균하지 않는다.
- held-out 판: Spartanburg 전체를 개발/학습에서 제외한다. 이미 해당 판으로 튜닝한 정책이라면 다른 미사용 판(예: Asan)으로 봉인 전 교체하고 이유를 적는다.
- 시드 예시: 개발 1001~1030, 검증 2001~2030, 시험 3001~3060(각 정수는 난수 생성용 키 제안, 기존 레지스트리 충돌 시 새 봉인 범위를 사용). 시험판을 보면서 시드·정책을 수정하지 않는다. 60쌍도 꼬리 추론을 충분히 보장하는 수가 아니므로 검정력은 별도 pilot과 판정 계약으로 결정한다.
- 각 실행에 동일 수요·고장·교통 충격 키, 같은 외생 사건표, 동일 기준 초기 상태를 사용. 정책이 서로 다른 수만큼 난수를 호출해 외생 과정이 바뀌지 않게 사건별 키 또는 사전 사건 테이블을 고정한다. 정책 내부 예측 시나리오와 실제 세계 난수를 분리한다.
- 명목(무추가 충격), 상관 충격(복수 노선 동일 지연), 도크 포화+운전자 휴식 전환의 복합 충격, 짧은 충격 직후 재계획 번복, 창 끝 및 실행 종료 직전 복구 등 5개 유형을 사전 봉인한다. 시험 충격은 자료의 실제 발생률을 뜻하지 않는다.
- 최초 합성 stress 강도 예시: 10개 동일 확률 시나리오 중 1개에서 동일 지역 2개 노선에 +120틱 이동시간, 다음 120틱 동안 특정 도크 1개 비가용. 120틱=1시간. 실제 엔진 기능이 없으면 합법적 사전 입력을 통해 구현 가능한 동일 효과로 변경 후 전체 팔 공통 적용. 임의로 유리한 사건 위치를 선정하지 않음.

방법적 참고: GO 경진대회의 사고별 공개 입력·별도 검증·결과 비교 https://data.openei.org/submissions/5997 ; EMS의 DES 내 정책 최적화 https://doi.org/10.1016/j.ejor.2021.07.038 ; DiDi의 오프라인/온라인 검증 구분 https://arxiv.org/abs/2202.05118

### 9.4 실행 흐름(의사코드)

~~~text
on_decision(t, observation):
    I = freeze_visible_information(t, observation)
    assert_no_future_actual_data(I)
    candidates = common_legal_joint_plan_generator(I)
    scenarios = conditional_forecast_only(I, frozen_model, forecast_keys)
    incumbent = best_legal_hold_or_current_plan(I)
    if A5: scenarios = use_calibrated_forecast(I, available_feedback)
    if A6: candidates = screen_using_frozen_regret_model(candidates)
    for plan in candidates within common_compute_budget:
        check hard constraints
        simulate with common post-decision policy and common horizon h
        record scenario-by-scenario actual ledger increments
        if A2: add nonoverlapping terminal cost V_h
        if A3: apply declared change-stability rule
        if A4: compare mean and tail-risk objective
        otherwise: compare conditional mean objective
        update incumbent only when feasible and verified
    choose by the registered objective and fixed tie-break
    execute only immediate committed actions
    log timeout, unevaluated candidates, scenarios, estimate, state hash
    on observed outcome:
        update ACI only from completed, originally timestamped forecasts
~~~

모든 팔은 동일 wall-clock 제한 B_ms, 후보 생성 규칙, 예측 시나리오 상한, 기본 fallback을 적용한다. 예측창·실행시간 제한을 현재 운영 코드에서 검증한 수치는 **not found**. 가용 30초 시뮬레이션 틱이 곧 30초 벽시계 예산이라는 가정을 하지 않는다. 무제한 작은 열거 E를 별도로 실행해 빠른 정책과의 gap을 측정한다. 온라인 예측을 위해 분기한 후보의 실제 미래와 사후 실현 기록을 구분한다.

### 9.5 추가 KPI의 정확한 분모와 판정

| KPI | 정의/분모 | 이용 목적 |
|---|---|---|
| 정시율 | 실행 중 due인 작지 중 due까지 완료한 수/동일한 due 작지 전체, 미완료도 분모 포함 | 기존 프로젝트 지표. 일반 화물 OTIF 정의로 확대 주장하지 않음 |
| 기대 정지량 및 꼬리 | 독립 실행의 S 평균, S의 경험 CVaR; S는 라인-틱 | 전력 신뢰성 척도 및 금융 꼬리위험의 유추 |
| 미충족량 | due 작지의 품목별 잔량 합 [개], 작지 건수는 별도 | 양과 사건 빈도 구분 |
| 미래 대응 커버리지 | 위험 작업 집합에서 적어도 한 합법 차량으로 시간 내 대응 가능한 가중 비율; 공동 대응 가능 건수 별도 | A2의 상태 가용성 판단 검증 |
| 변경율 | 취소/변경된 확정 계획 항목 수/사전 정의한 확정 계획 항목 수. 반복 변경 사건 수는 별도 집계 | A3가 변화 빈도와 실제 변경비를 줄이는지 확인 |
| 꼬리 비용 | 각 독립 실행 비용 X_run의 CVaR_β. 보정 장부와 원 장부 분리 | A4가 드문 큰 손실을 줄이는지 |
| 예측 구간 포함률 | 완료되어 검증 가능한 예측 사건 중 상한 초과하지 않은 비율; 미확인·취소 비율 함께 | A5 보정 및 비용 효과의 분리 |
| top-K 후보 포함률 | 정확 열거한 상태 중 적어도 하나의 참조 최적 후보가 선별집합에 포함된 상태의 비율 | A6의 위험한 후보 누락 감시 |
| regret | 동일 조건의 열거 후보 최솟값 대비 선택 후보의 비용 차이[CU] | 실제 의사결정 손실 |
| 온라인 시간 | 결정 이벤트의 wall-clock ms 중앙값, p95, 최대 및 timeout/결정 건수 | 실행 가능성. 시뮬레이션 틱과 구분 |
| 계획 무결성 | 신규 불법·중복 배정·물리 위반 수, 새 blocked 작지 수 | 모든 팔의 강제 판정 |

실행 비용 J_i 및 OTIF_i는 같은 판·시드의 짝 차이를 쓴다. D_i=J_i(Ak)−J_i(A1), D_i<0 개선. A0 비교도 병기. 추가 가치의 효과는 개발판에서 고른 최종 A7 대 A1의 1차 비교와 각 추가층의 탐색 비교를 분리한다. 꼬리의 비교는 두 정책 각각의 run-level CVaR 차이와 짝별 손실차 D_i의 CVaR를 구별한다. 전자는 정책 자체의 위험 변화, 후자는 기준보다 크게 악화될 위험이다. bootstrap 시 짝 전체를 재표본화하며 시나리오별 다수 이벤트를 독립 반복으로 세지 않는다.

판정 마진은 기존 승인된 판정 계약이 있으면 그대로 사용한다. 없으면 실행 전 허용 비용 증가 δ_C[비율], 최소 OTIF 차이 δ_O[pp], 꼬리 정지 최소 개선 δ_S[라인-틱], 결정시간 상한 B_ms를 정한다. 외부 문헌에서 해당 산업 표준값은 **not found**. 예를 들어 A4의 우선 평가 가설은 평균 비용 차이의 신뢰구간 상한≤δ_C, OTIF 차이 하한≥−δ_O, 정지 CVaR 차이 상한≤−δ_S 및 강제제약 위반 0이라는 계약이다. 신뢰구간이 경계를 가로지르면 효과 미입증이지 반증으로 단정하지 않는다. 이러한 계약 및 마진은 프로젝트의 연구 제안이다.

### 9.6 무엇이 각 방법을 무효화하는가

| 방법 | 채택 기각/추가 연구 조건 |
|---|---|
| A2 미래 가치 | J1/J2/J7 실패, 또는 hold-out에서 미래 가치 적용 시 실제 비용/정지 악화가 계약 마진 초과. 독립 차량 가치합이 다중 부품 구제의 정확 순위를 반복해서 놓치면 독립 근사 폐기 |
| A3 변경 안정성 | 합법 서비스 회복 조치까지 동결하거나, 실측 변경비 감소 없이 정지 또는 비용 악화. 안전마진이 실제 예측오차보다 큰 불필요 관성을 만들면 보류 |
| A4 위험 제어 | 꼬리 정지가 줄지 않으면서 평균비용·긴급운송비만 허용 범위 이상 증가. 독립 충격 가정에서만 통과하고 상관 충격에서 무너짐. β/λ 선택이 hold-out 재튜닝에 의존하면 일반화 무효 |
| A5 적응형 예측 | 포함률이 좋아져도 과도하게 넓은 구간 때문에 긴급 운송 및 실제 regret이 증가. 완료된 쉬운 배송만 포함률 분모에 남으면 보정 결과 재검토 |
| A6 결정 중심 학습 | 동일 예산의 A1 대비 더 큰 regret 또는 중요한 최적 후보 누락이 사전 마진을 넘음. 정확 label이 실제 미래 누출에 의존하거나 고정 feasible region 가정이 깨졌는데도 정리를 적용하면 무효 |
| A7 종합 | 봉인 held-out의 계약 미충족, 신규 법/물리 위반, 실시간 결정 예산 초과. 신뢰구간만 넓으면 성능 미확정으로 구분 |
| 전체 | 기존 장부와 보정 장부의 방향이 다르거나 입력/난수 불변성이 깨지면 먼저 계측·회계·실험 재검증. 종합 정책 효과와 개별층 효과를 구별 |

최종적으로는 실제 4PL 정책을 복제했다는 주장이 아니라, 이웃 분야의 각 원리를 분리하여 현재 게임·시뮬레이터 안에서 채택 여부를 시험하는 것이다. 실제 현장 적용에는 공장별 생산·계약 비용과 운영 승인 절차의 독립 확인이 더 필요하다.

## 10. 2021~2026 동향의 정리 및 채택 순서

| 시기 | 이웃 분야의 확인된 진전 | TAKT에 대한 의미 |
|---|---|---|
| 2021 | 적응형 conformal 및 실제 호출차량 미래 가치 연구, https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://doi.org/10.1016/j.trc.2021.103289 | 변화하는 도착분포와 다음 임무의 가치를 별도로 계측 |
| 2022 | 항공 지상·항공기 통합 복구, EMS 공개 시뮬레이션, DiDi 온라인 배차, SPO, https://doi.org/10.1016/j.cor.2021.105602 ; https://doi.org/10.1016/j.ejor.2021.07.038 ; https://doi.org/10.1145/3534678.3539095 ; https://doi.org/10.1287/mnsc.2020.3922 | 경로/자원/후속 상태를 함께 보고 빠른 후보 평가를 regret으로 검증 |
| 2023 | 항공 복구의 분포강건성 및 GO 사고 시나리오 경쟁, https://doi.org/10.1016/j.trc.2023.104188 ; https://data.openei.org/submissions/5997 | 실제 확률을 안다고 가정하지 말고 충격/꼬리 별도 시험 |
| 2024 | EMS 부하·외부차량 복합 정책, JMLR 적응 구간, PyEPO, ACER 손실가치 비교, https://doi.org/10.1016/j.cie.2023.109823 ; https://www.jmlr.org/beta/papers/v25/22-1218.html ; https://doi.org/10.1007/s12532-024-00255-x ; https://aegis.acer.europa.eu/chest/dataitems/645/view | 손실계수 및 예측의 조건을 기록하고 단계적으로 학습 도입 |
| 2025 | 확률 모형을 명시적으로 가정하지 않고 기대 목적을 학습하는 DF², https://proceedings.mlr.press/v286/kong25a.html | 후보 가치 학습의 연구 대안. 현장 보장은 아직 없음 |
| 2026 | 강건 regret 및 계산 효율을 위한 DFL 연구, https://proceedings.mlr.press/v337/yamao26a.html ; https://proceedings.mlr.press/v306/lee26q.html | 최신 방법의 직접 도입보다 작은 문제에서 적용 조건 확인 후 선택 |

[제안] 우선순위는 (1) 잔여 상태/변경/커버리지 계측, (2) 작은 fixture J1~J10 검증, (3) B4 대비 A2~A5의 비용·꼬리·온라인 속도 비교, (4) 후보 평가 병목이 확인된 경우 A6 학습, (5) 봉인 held-out 및 기존 판정 계약 적용 순서다. 이 순서는 이번 연구자가 결정한 시험 설계이며 사용자가 승인한 개발 일정이 아니다. 특히 DFL·RL은 성능이 확인되지 않은 기존 비용 장부를 학습해서는 안 된다. 예측/최적화에 AI를 넣는 것이 그 자체로 개선이라는 근거는 **not found**.

한계: 이웃 분야의 사례와 수치는 각 연구의 조건에서만 성립하며 직접 자동차 물류 효과를 계량한 자료가 아니다. 일부 초록만 확인된 연구의 세부 계수 및 연산 예산은 기입하지 않았다. 공개 시뮬레이션 및 모델의 코드 실행, 현행 배차 코드 검사, 실제 판의 시드 실행은 본 연구 범위 밖이다. 자료 접근 제한, 검증판 선택, 예시 시드/충격·마진은 위에 공개했다.

## 11. 최종 권고 — 이번 시각이 바꾸는 것

| 우리 사례에서 바꾸는 것 | 지원 원문 URL |
|---|---|
| 현재 긴급도뿐 아니라 다음 배차 가능 위치·시간·운전자 상태의 잔여 가치를 계산 | https://arxiv.org/abs/2103.04555 ; https://arxiv.org/abs/2202.05118 |
| 대체 투어와 도크·하류 생산 일정, 확정 계획의 변경 손실을 함께 평가 | https://doi.org/10.1016/j.cor.2021.105602 ; https://doi.org/10.1287/trsc.2022.1174 |
| 예비차량 수 대신 필요한 장소·시점의 커버리지와 동시 대응 능력을 분리 계측 | https://doi.org/10.1016/j.cie.2023.109823 ; https://data.openei.org/files/5997/Challenge3_Problem_Formulation_20240122.pdf |
| 평균 정지·비용과 꼬리 위험 및 예비력을 분리하고 비용 계수의 정의·민감도를 기록 | https://doi.org/10.21314/jor.2000.038 ; https://doi.org/10.1016/j.trc.2023.104188 ; https://aegis.acer.europa.eu/chest/dataitems/645/view |
| 예측 구간 보정을 관측 가능한 피드백만으로 수행하고 포함률·구간폭·실제 비용을 함께 평가 | https://proceedings.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf ; https://www.jmlr.org/beta/papers/v25/22-1218.html |
| ETA MAE 외에 선택 후 regret과 합법 최적 후보 포함률을 도입; 학습 선별은 그 뒤 | https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1007/s12532-024-00255-x ; https://proceedings.mlr.press/v286/kong25a.html |
| 2026 DFL 강건·계산 효율 연구는 작은 선형/연속 근사에서 먼저 검증 | https://proceedings.mlr.press/v337/yamao26a.html ; https://proceedings.mlr.press/v306/lee26q.html |
| 별도 공개 합성 fixture·검증기·시간 제한·봉인 시험으로 비교; 현장 수치로 오인하지 않기 | https://data.openei.org/submissions/5997 ; https://github.com/uoa-ems-research/JEMSS.jl ; https://arxiv.org/abs/2307.13565 |
