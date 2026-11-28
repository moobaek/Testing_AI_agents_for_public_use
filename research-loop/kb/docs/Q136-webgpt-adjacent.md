---
id: Q136-webgpt-adjacent
question_id: Q136
domain: logistics
source: webgpt-adjacent
title: 보완성이 있는 온라인 자원 배분 — 원쌍대 알고리즘과 공정성
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q136 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q136 보완 연구 — 클라우드 스케줄링·전력 제어·시장 설계·학습 기반 온라인 배분에서 가져올 것

조사 기준일: 2026-11-29. Deep Research 미사용. 기존 보고서와 다른 관점의 추가 연구.

## 0. 요약과 판정

**조건부 채택 권고: 단품 운송의 가치나 균등한 트럭 사용량을 최적화하는 대신, 조립 가능 작업의 진척을 예측하고, 미래의 실행 가능성을 보존하는 보호 용량(guardrail)을 가진 재계획형 primal-dual 정책을 시험한다.** 특히 가격 갱신에 더해 (i) 동시 필요 자원의 조합, (ii) 완료 시간 기준의 서비스 형평, (iii) 예측이 틀릴 때의 보호 규칙, (iv) 수요 분포 변화의 감지를 서로 독립적인 설계 요소로 추가한다. 아래의 결합 알고리즘은 본 보고서의 제안이며 기존 논문에서 이 조합이 증명된 것은 아니다.

| 인접 분야 | 2021–2026년 새로 확인한 핵심 | TAKT에 줄 변화 | 출처 |
|---|---|---|---|
| GPU 클러스터 | Pollux(2021): 사용량이 아니라 유효 진척; Shockwave(2023): 장기 완료시간 공정성과 미래 계획 | 차량 가동률이 아니라 조립 진척·공장별 완료 지연을 측정 | https://www.usenix.org/conference/osdi21/presentation/qiao ; https://www.usenix.org/system/files/nsdi23-zheng.pdf |
| EV 충전망 | 실측 충전 이력을 사용하는 이벤트 기반 MPC, 물리적 명령 양자화(2021) | 가격 계산과 실행 가능성 검사 분리, 재계획 시 이미 진행 중인 운송을 고정 | https://doi.org/10.1109/TSG.2021.3074437 |
| 자선 물자 배분 | 온라인 공정성–효율 상충의 guardrail(2023), 소멸 자원(2026), 확률적 보충(2026) | 수요 변동을 대비한 위치별·시간별 보호 용량 및 SLA 실현 가능성 검사 | https://doi.org/10.1287/opre.2022.2397 ; https://doi.org/10.1287/opre.2024.0847 ; https://sidbanerjee.orie.cornell.edu/publication/onyeze-25-replenishments/ |
| 동적 시장/의료 | Unpaired 신장 교환(2024 온라인/2025 권호) | 동시 매칭이 어렵다면 실행 가능한 선행 약속과 유효기간을 활용하되, 물리 부품은 가상 크레딧으로 대체 금지 | https://doi.org/10.1093/restud/rdae081 |
| 이동 서비스 | 지역별 서비스 형평의 온라인 정책을 offline 해로부터 학습(2025) | 외진 공장의 기아, 빈차 위치 변경, 사후 해를 활용한 점수 학습 | https://doi.org/10.1287/trsc.2023.0068 |
| 학습/온라인 알고리즘 | 예측 신뢰도에 따른 competitive guarantee(2023/2025), SPO(2022), 비정상 자원 배분(2025 온라인) | 순위 오류를 실제 비용으로 평가, 예측 악화 시 기존 규칙으로 후퇴, 변화 검정 | https://proceedings.mlr.press/v201/kevi23a.html ; https://proceedings.mlr.press/v267/daneshvaramoli25a.html ; https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1287/moor.2023.0250 |

동일한 자동차 인바운드 네트워크에서 조립 상호보완성, 재사용·위치 변경 트럭, 운전·휴식 제약, 공장별 공정성, 종료 지각 장부를 모두 결합한 알고리즘의 증명된 competitive ratio 및 공개 실측 비용 절감률: **not found**. 다른 업종의 성과를 TAKT 예상 절감률로 사용하지 않는다.

### 0.1 조사 범위 및 기존 보고서와의 관계

GitHub master의 기존 파일 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q136/webgpt.md 를 GitHub 플러그인으로 읽었다(당시 blob SHA fcb51500327cbd16acea368fbe7a35805ee1fe70). 기존 보고서는 packing/covering, Talluri–van Ryzin bid-price, DMD, reusable-resource의 1−1/e 보장, hypergraph matching, ATO, mirror backpressure, 비용 장부, CRN, 동적 VRP의 자료를 이미 조사했다. 여기서는 그 기본 정리·알고리즘·벤치마크를 다시 소개하지 않고, 위 표에 있는 새 분야와 최근 문헌을 중심으로 보완한다. 필요한 경우에만 기존 판정 계약을 참조한다.

검색어: goodput scheduling, finish time fairness, dominant resource fairness, adaptive charging network, online EV scheduling, sequential fair allocation with perishing/replenishments, kidney exchange memory, geographically fair ride-hailing, learning-augmented primal-dual, decision-focused learning, nonstationary reusable resource allocation, incentive-aware dynamic allocation, online fair division with additional information.

근거 표기: [정리] 논문에 명시된 조건부 결과, [실험] 저자 보고 수치로서 독립 재현 미실시, [공식] 출판사·공식 자료/코드, [이전 제안] 본 보고서가 도출한 수식이나 시험, [내부 잠정] 첨부 00-PROJECT-BRIEF.md와 기존 연구, 외부 공개 URL not found. 일부 2026년 문헌은 학회 공식 색인 또는 저자 홈페이지 초록만 확인했으므로 본문 세부 정리의 상수나 실험 표 수치는 주장하지 않는다. 출판 연도는 온라인 출판과 최종 권호가 다른 경우 구별한다.

## 1. (a) 문제를 다른 산업의 언어로 정의

### 1.1 관측 시점의 자원·작업·기한

[내부 잠정] Leipzig 판은 H=24,780 tick, 1 tick=30초, 약 8.6일이다. 다른 판은 Mladá Boleslav, Mikawa, Asan, Spartanburg 등이다. 부품이 전부 준비되고 수요가 있고 라인이 자유로울 때만 배치가 시작된다. 정지는 매 틱 비용, 지각은 작지 완료 시 비용, 나머지는 실제 운송·재고 장부를 사용한다. 출처: 사용자 정의 및 00-PROJECT-BRIEF.md 6–24행(공개 URL not found). 이는 실제 OEM 실측 운영 데이터라는 뜻이 아니다.

[이전 제안] 결정 이벤트 e는 실제 트럭이 투어를 받을 수 있을 때, 확정 작지 공개, 도크 변경, 고장 등으로 기존 운행 약속 밖의 계획을 재평가할 수 있을 때 발생한다. 후보는 단일 트럭 투어 또는 공동으로 성립하는 복수 투어와 hold(보류)이다. 미래에 이미 공개된 확정 생산계획은 사용할 수 있지만 시뮬레이터의 숨겨진 실제 난수·미공개 주문은 사용할 수 없다. 예측과 실행된 미래는 다른 자료다.

| 이웃 분야의 개념 | TAKT 대응 | 정보 시점/주의점 |
|---|---|---|
| GPU/CPU/RAM의 동시 사용 | 필수 부품·차량·도크의 공동 가용성 | 현재 재고와 현재 약속을 관측; 부품은 수송 후 저장 가능, GPU는 대체로 동시 가용 |
| 충전기/변압기·출발 기한 | 트럭/도크·작지 due | 현재 ETA와 예측오차를 분리; 운행 도중 재할당 불가능한 구간 존재 |
| 의료 매칭 cycle/chain | 상류 생산과 하류 조립의 선행 제약 | 미래 계획의 선행·후행 관계를 사용하되 물리 수량을 변경할 수 없음 |
| 음식 배분의 남은 재고 | 미래 기간에 남겨 둘 위치별 차량시간 | 이미 지나간 시간은 회복 불가; 차량은 귀환 또는 이동 후 재사용 가능 |
| 승객의 지역별 서비스 부족 | 공장별 정시 서비스 부족과 최대 대기 | 분모는 확정 작지 코호트, 수요 규모에 따라 비교 |
| 예측을 사용하는 경매 | 미래 정지/지각 비용 예측과 배차 점수 | 보고된 긴급도는 검증된 로그와 구분 |

이 표는 문헌의 등식이 아니라 대응 관계다. 원문 근거: https://www.usenix.org/conference/osdi21/presentation/qiao ; https://doi.org/10.1109/TSG.2021.3074437 ; https://doi.org/10.1093/restud/rdae081 ; https://doi.org/10.1287/opre.2024.0847 ; https://doi.org/10.1287/trsc.2023.0068 ; https://proceedings.mlr.press/v201/kevi23a.html .

| 기호 | 운영적 정의 | 단위 |
|---|---|---|
| t,H,e | 현재 틱, 실행 종료 틱, 의사결정 순번 | tick, tick, event |
| S_e,F_e | 관측 상태와 현재까지 사용 가능한 정보 | 상태, 정보 집합 |
| a∈A(S_e) | 운송·보류·재배치 계획 | 정수 행동 |
| p,i,j,r | 공장, 부품, 작지, 자원 종류·장소·시간 키 | ID |
| q_j,d_j,C_j | 작지 수량, 납기, 전량 완료 틱 | 개, tick, tick |
| u_j,c_p | 지각 단가, 정지 단가 | CU/(개·tick), CU/tick |
| B_p(t) | 자재 부족에 따른 정지 비용 부과 지시값 | 0 또는 1 |
| h_{pi}(t) | 공장 p의 품목 i 사용 가능 재고 | 개 |
| b_{ij} | 작지 j 배치당 품목 i 소요량 | 개/배치 |
| A_{r,e}(a) | 후보의 예약된 자원 점유 | 해당 자원 단위(차량-slot, 도크-slot 등) |
| \lambda_r,\mu_p | 자원 가격, 공장 서비스 부족 가격 | CU/자원 단위, CU/작지 |
| W | 재계획/가치 평가 창 | tick |

CU는 엔진 비용 단위로 실제 원화 등의 환산은 하지 않는다. 후보와 가격을 생성하는 정보는 F_e에 속해야 한다. 후보가 선택되면 이후 S가 바뀌므로 동일한 외생 요청 집합에서도 다음 결정의 feasible set은 정책 의존적이다. 이것이 고정 재고 경매를 그대로 가져올 수 없는 이유다(본 문제 정의로부터 유도).

## 2. (b) 시스템 연구: 다중 자원 공정성과 실제 진척

### 2.1 DRF는 원료 쌍의 가치가 아니라 동시 자원의 병목을 다룬다

[정리; 2021년 이전의 짧은 배경] Ali Ghodsi, Matei Zaharia, Benjamin Hindman, Andrew Konwinski, Scott Shenker, Ion Stoica, Dominant Resource Fairness: Fair Allocation of Multiple Resource Types, NSDI 2011. 저자 기관 원문: https://www2.eecs.berkeley.edu/Pubs/TechRpts/2011/EECS-2011-18.html . 다중 자원에 대해 각 사용자가 가장 큰 비율로 점유하는 자원을 기준으로 max-min fairness를 일반화한다. 원래 모형에서 sharing incentive, envy-freeness, strategy-proofness, Pareto efficiency 등의 성질을 증명한다.

자원 종류 r의 용량 K_r>0, 작업 유형 j의 작업 1개당 고정 요구량 d_{jr}, 할당 작업 수 x_j일 때 dominant share는

$$
s_j(x)=\max_r \frac{d_{jr}x_j}{K_r},\qquad
\sum_j d_{jr}x_j\le K_r.
$$

여기서 d_{jr}와 K_r는 같은 자원 단위, s_j는 무차원이다. 연속 모형에서는 작은 dominant share부터 올려 포화 자원을 만나는 progressive filling이 핵심이다. 정수 단위, 시간 가용성, 위치, 동적 조합을 별도 처리해야 한다.

[이전 제안] DRF식은 한 공장에 희소한 도크 또는 특정 노드 차량시간이 과도하게 집중되는지 진단하는 보조 지표로 쓸 수 있다. 그러나 같은 차량시간을 배분해도 공장마다 실제로 시작하는 배치 수가 다르다. 이 지표는 정시율 또는 기아 방지를 대체하지 않는다. 연속 자원에서의 공정성 정리를 정수 운송으로 옮기지 않는다. 특히 자원 배분의 utility가 고정 비율이고 시간독립적인 원래 조건을 확인하지 않고 strategy-proofness를 주장하면 안 된다.

### 2.2 Pollux: throughput과 useful progress를 분리

[공식·실험] Aurick Qiao, Sang Keun Choe, Suhas Jayaram Subramanya, Willie Neiswanger, Qirong Ho, Hao Zhang, Gregory R. Ganger, Eric P. Xing (2021), Pollux: Co-adaptive Cluster Scheduling for Goodput-Optimized Deep Learning, USENIX OSDI 2021, pp.1–18. 논문 및 저자 발표: https://www.usenix.org/conference/osdi21/presentation/qiao . GPU 수를 늘려 처리 샘플 수를 증가시키는 것과 학습 목표까지 필요한 유효 진척이 증가하는 것은 동일하지 않다. 실시간 측정한 작업 상태로 각 자원 구성의 goodput을 예측하고 작업·클러스터 수준의 구성을 함께 갱신한다.

논문 Definition 3.1:

$$
G_j(t,\chi)=\operatorname{Throughput}_j(\chi)
\operatorname{Efficiency}_{j,t}(M(\chi)).
$$

\chi는 GPU 배치 등 구성, M은 전체 batch size(샘플/배치), throughput은 samples/s, statistical efficiency는 유효 진척/sample에 대응한다. G는 유효 진척/s이다. 발표 자료: https://www.usenix.org/system/files/osdi21_slides_qiao.pdf ; 논문 링크: https://www.usenix.org/conference/osdi21/presentation/qiao .

저자들은 실제 DL 작업 및 trace-driven simulation에서 평균 job completion time 37–50% 감소를 보고한다. 비교군은 당시의 DL 스케줄러이며 일부에는 이상적 구성도 제공했다. 이 수치를 물류 총비용/OTIF 개선율로 옮길 수 없다. GPU는 재할당 가능하고 학습 단계에 따라 성능곡선이 변하며, 트럭은 이동시간과 약속이 있다.

[이전 제안: 핵심 계측] 물류에서 단품 배송량을 throughput, 실제 BOM 완성 및 생산 시작을 useful progress로 구별한다. 예시로 창 W 동안 이미 정의된 생산 스케줄러에서 처리한 정시 대상 배치 시작 수를 M_p(S_e,a,\omega;W)라 하자. 동일 초기 상태, 동일 외생 입력 \omega, 동일 continuation policy를 사용한다.

$$
\Delta M_p(a)=\frac{1}{K}\sum_{k=1}^K
[M_p(S_e,a,\omega_k;W)-M_p(S_e,hold,\omega_k;W)].
$$

$$
G_{\rm transport}(a)=
\frac{\sum_p\Delta M_p(a)}{\sum_v \Delta T^{\rm busy}_v(a)}.
$$

K는 현재 시점에서 허용된 예측 시나리오 수, 분자는 배치, 분모는 해당 후보의 양의 예약 차량시간 합(차량·tick; 표기의 \Delta T^{busy}는 추가 예약량으로 정의)이다. 분모 0은 NA. G는 배치/(차량·tick)이며 공장간 배치 크기 차이 때문에 주 목적함수는 될 수 없다. \Delta M<0도 가능하며 0으로 잘라 오류를 숨기지 않는다. 한 창에서 새로 시작한 상류와 하류 배치를 단순 합하면 중복 진척이 될 수 있어 공장별 벡터와 실제 최종 작지 완료를 함께 기록한다. 본 비율은 진단용이지 기존 보고서가 지적한 value/time 순위 문제를 재도입하려는 것이 아니다.

[추가 실험] Pollux식의 구성별 진척 표를 만들어 조립품이 둘 다 부족한 상태·한쪽 충분한 상태·상류만 부족한 상태를 따로 학습한다. A만/B만/동시 A+B의 효용은 상태별로 다르고, 동일한 단품 점수 합에 가둬서는 안 된다. 이 구현 방식은 본 제안, 근거의 개념적 출처는 Pollux이다.

### 2.3 Shockwave: 순간 공정성이 장기 완료시간 공정성을 보장하지 않는다

[공식·정리·실험] Pengfei Zheng, Rui Pan, Tarannum Khan, Shivaram Venkataraman, Aditya Akella (2023), Shockwave: Fair and Efficient Cluster Scheduling for Dynamic Adaptation in Machine Learning, NSDI 2023. 원문 전체: https://www.usenix.org/system/files/nsdi23-zheng.pdf ; 프로젝트: https://utns.cs.utexas.edu/projects/shockwave/ . GPU 작업의 미래 throughput 변화를 예측하는 Fisher-market형 계획과 확률적 동적계획을 사용한다.

논문 §2의 단순 공정성 정의:

$$
\rho_j=\frac{t^{schedule}_j}{t^{egalitarian}_j},\qquad
t^{egalitarian}_j=N\,t^{exclusive}_j.
$$

N은 경쟁 작업 수, t^{exclusive}는 요청 자원을 독점할 때 필요한 작업시간, 분자와 분모는 같은 시간 단위. \rho>1은 그 기준보다 완료가 늦음을 뜻한다. 실제 동적 추정은 도착/대기·기할당 서비스·남은 시간의 예측을 포함한다(원문 Appendix, Eq.9).

논문은 32 GPU/120 job 시험에서 최대 FTF 1.82, 64–256 GPU/220–900 job simulation에서 평균 최대 FTF 1.32 및 \rho>1 비율 평균 4%를 보고한다. 초록의 상대 수치는 makespan 1.3배, fairness 2배 개선이다. 고정 필터 공정 배분과 시간별 공정 배분의 제약이 다르며 저자들의 실험이지 모든 작업에 대한 하드 deadline 보장이 아니다. 출처: 위 원문 §8.3–8.6 및 초록.

[이전 제안] 공장별 OTIF를 유지하되 작지별 기준 서비스 시간의 상대 열화도 같이 측정한다.

$$
R_j(H)=\frac{\min(C_j,H)-r_j}{\max(1,\ell_j^{ref})}.
$$

r_j는 release tick, \ell_j^{ref}>0은 사전 고정한 기준 소요 tick(예: 기준판에 기반한 추정 물류+생산시간, 학습 시드에서만 적합), 미완료 C_j=+\infty이면 분자는 H−r_j까지의 관측시간이다. 미완료의 R은 최종 지연의 하한이지 완결값이 아니므로 censor 표시와 미완료 수를 반드시 함께 보고한다. reference time이 기한과 다르므로 R은 OTIF 대용이 아니다. GPU처럼 모든 공장이 독점 트럭을 가진다는 공정 기준을 무리하게 가정하지 않는다. 기준판 소요시간의 장점·단점 및 reference가 작은 주문의 민감도를 따로 검사한다. 실제 OEM이 이 상대 소요 지표를 채택한 사례: not found.

### 2.4 자원 구성이 다르면 값도 다르다

[공식·실험] Sia: Heterogeneity-aware, goodput-optimized ML-cluster scheduling, SOSP 2023, pp.642–657. https://doi.org/10.1145/3600006.3613175 . 다양한 GPU 종류·개수와 elastic job configuration을 같이 선택하는 스케줄링을 제시한다. 출판사 초록은 44–64 GPU/세 GPU 종류/세 실환경에서 유래한 workload에서 평균 JCT 30–93%, 99분위 JCT 및 makespan 28–95%, GPU-hours 12–55% 감소를 보고한다. 저자 전체 서지와 각 실험 표의 조건별 분해는 이번 열람 범위에서 완전 확인하지 못했으므로 해당 수치를 설계 근거의 보조 자료로만 사용한다. 저자 전체 목록: not found(이번 열람 자료 기준).

[이전 제안] 트럭 1틱이 같다는 이유로 같은 가격을 매기지 말고, 출발 위치·다음 가용 시각·적재 유형·남은 합법 운전시간·도크 호환성별 후보 유형을 사용한다. 유형이 많아지면 표본 부족과 계산량이 증가하므로 실제 가능한 유형만 유지한다. Sia의 GPU 성과 수치를 차량 수 증가의 근거로 쓰지 않는다.

## 3. (b) 제어 분야: EV 충전의 MPC와 가격·실행 가능성 분리

### 3.1 Adaptive Charging Network

[공식·실험] Zachary J. Lee, George Lee, Ted Lee, Cheng Jin, Rand Lee, Zhi Low, Daniel Chang, Christine Ortega, Steven H. Low (2021), Adaptive Charging Networks: A Framework for Smart Electric Vehicle Charging, IEEE Transactions on Smart Grid 12(5):4339–4350, https://doi.org/10.1109/TSG.2021.3074437 ; 공개 원문 https://par.nsf.gov/servlets/purl/10304354 . 실측 세션을 사용하는 Adaptive Scheduling Algorithm(ASA)은 event 발생 또는 재계산 최대간격 도달 시 최적화하고, 물리 인프라 제약과 양자화된 충전 명령을 처리한다(Algorithm 1, §IV–VI).

[설명용 단순화; 원문 ACN의 3상 회로 제약을 대체하지 않음] 이웃 분야에서 시간 슬롯 k, 차량 j의 충전 전력 P_{jk}[kW], 남은 필요 에너지 E_j[kWh], 슬롯 길이 \delta[h], 충전기 상한 \bar P_j[kW], 공유 용량 K_k[kW], 도착·출발 시각 a_j,d_j라 하면:

$$
0\le P_{jk}\le \bar P_j\,\mathbf1[a_j\le k<d_j],
\qquad
\sum_j P_{jk}\le K_k,
$$

$$
\sum_{k<d_j} P_{jk}\delta\le E_j.
$$

기한까지 충분히 제공되는 서비스의 indicator z_j를 추가할 수 있다.

$$
\sum_{k<d_j}P_{jk}\delta\ge E_j z_j,\quad z_j\in\{0,1\}.
$$

마지막 식은 본 설명용 확장으로 ASA의 원문 목적식이 아니다. 충전을 일부만 해도 에너지는 진척되지만 조립에서 필수 부품을 모두 충족하지 못하면 배치 진척은 0일 수 있다. 이를 통해 fractional과 integral 목적의 차이를 볼 수 있다.

저자들은 실제 Caltech 충전 workload를 사용하는 모델 실험에서 비제어 충전 대비 운영자 이익 최대 3.4배를 보고하고 혼잡 시 에너지 제공을 다른 비교 규칙보다 개선했다. 운영자 이익은 충전·요금 모형의 목적이지 자동차 물류 장부가 아니다. 실제 수치가 재현되는 조건 및 요금 사례는 원문 §VI 참조. TAKT의 연료/도크/부품 단가에 대한 환산값 not found.

[관련 정리, 제한적 전이] Online EV Scheduling Algorithms for Adaptive Charging Networks with Global Peak Constraints, IEEE Transactions on Sustainable Computing 7(3):537–548 (2022 권호, 2020 온라인), https://doi.org/10.1109/TSUSC.2020.2979854 ; 기관 원문 레코드 https://authors.library.caltech.edu/records/yjw8x-3cw47 . 출판사 초록은 fractional 서비스의 온라인 알고리즘 경쟁비 2(최적 가치/온라인 가치 방향), integral 문제는 강 NP-hard이며 별도 특수 사례에서 온라인 분석을 제공한다고 명시한다. 저자 전체 목록 및 integral 특수 경우 상수는 이번 초록 기반 열람에서 not found. 이 수치 2는 본문의 핵심 배차 보장으로 채택하지 않는다. 동일한 충전 에너지의 두 목적에서조차 정수화 여부에 따라 이론이 달라진다는 예로만 사용한다.

### 3.2 TAKT에서의 재계획 수식

[이전 제안] 미래 W틱에 대한 가능한 계획 x의 정수 제약을 둔다. 이미 차량이 물건을 싣고 운행을 시작한 약속 집합 L_e는 강제로 바꾸지 않는다. 신규 시간별 자원 예약을 A_{rk}(x), 기존 예약을 L_{rk}, 당시 물리 용량을 K_{rk}로 둔다.

$$
A_{rk}(x)+L_{rk}\le K_{rk}\quad\forall r,k\in[t,t+W).
$$

r는 위치·트럭 ID·도크를 포함할 수 있다. 예약은 차량-slot/도크-slot 단위이고 한 슬롯 사용량은 정수이다. 위 식만으로 운전·휴식과 경로 연속성이 보장되지는 않으므로 별도 route state transition 및 엔진의 법규 검사를 반드시 수행한다.

목적식은

$$
\min_{x\in\mathcal X(S_e)}
\frac1K\sum_{\omega}
\{C_{e: e+W}(x,\omega)+V(S_{e+W})\}
+\sum_p \mu_p D_p(x).
$$

C는 동일 장부(정지, 발생 지각, 직접 비용, 재고), V는 창 뒤의 잔여 가치 근사(CU), D_p는 예상 서비스 부족(작지 수)이다. 식에서 e+W는 이벤트 번호가 아닌 현재 물리 틱 t(e)+W를 뜻하는 약기이다. 실행은 첫 의사결정만 하고 미래 부분은 예약/약속의 구분에 따라 다음 이벤트에 재검토한다. 가격은 후보를 탐색하거나 relaxed constraint의 shadow price로 쓰되 최종 feasibility check를 대체하지 않는다. V가 실제 비용에 이미 포함된 항목을 중복 세지 않도록 검증한다.

ACN의 가장 유용한 이전은 완벽한 연속 최적화가 아니라 **계측 → 조건 변경 감지 → 재계획 → 실제 유효 명령 적용 → 다음 계측**의 폐루프 구조다. ACN은 충전 중 제어가 가능한 데 반해 트럭 경로의 특정 구간은 비가역적이라는 차이가 있어 무제한 재계획은 채택하지 않는다. 개념 근거: https://doi.org/10.1109/TSG.2021.3074437 .

## 4. (b) 경제학·공공자원 분야: guardrail과 공정성의 비용

### 4.1 자선 물자: 남은 재고와 미래 수요에 따라 정책을 두 모드로 선택

[정리] Sean R. Sinclair, Gauri Jain, Siddhartha Banerjee, Christina Lee Yu, Sequential Fair Allocation: Achieving the Optimal Envy-Efficiency Trade-off Curve, Operations Research 71(5):1689–1705 (2023 권호, 2022 온라인), https://doi.org/10.1287/opre.2022.2397 ; 저자 공개 원고 https://arxiv.org/abs/2105.05308 . 확률적 순차 도착과 한정된 분할 가능 자원에서 사후 균형과 효율을 동시에 완벽하게 보장하기 어렵다. Guarded-Hope/HopeGuardrail은 미래 수요에 대비한 두 할당 기준 사이를 남은 재고에 따라 선택한다. 논문은 해당 모형의 가정과 확률적 스케일에서 additive counterfactual envy 허용량 L_T와 효율 손실의 역수 관계를 분석한다.

설명용 무질투 정의: 개인 i의 효용 U_i(x), 자기 배분 x_i와 타인 j의 배분 x_j에 대해

$$
E=\max_{i,j}[U_i(x_j)-U_i(x_i)]_+.
$$

E=0이면 단순 ex-post envy-free, E>0은 효용 단위의 질투 크기. 이는 해당 논문이 분석하는 counterfactual envy(사후 공정 기준과 비교)의 정의와 동일하지 않다. 효율의 단위 또한 남은 자원 등 원 모형의 정의를 따른다. 논문의 역수 관계를 우리 CU 또는 OTIF의 수치 관계로 계산할 수 없다.

[최근 발전] Siddhartha Banerjee, Chamsi Hssaine, Sean R. Sinclair, Online Fair Allocation of Perishable Resources, Operations Research 74(5):2748–2771 (2026), https://doi.org/10.1287/opre.2024.0847 ; 원고 https://arxiv.org/abs/2406.02402 ; 저자 페이지 https://sidbanerjee.orie.cornell.edu/publication/sinclair-26-or-perishable/ . 자원 소멸 순서의 예측 및 목표 envy를 받아 두 개의 guardrail 할당량을 설계한다. 실제 자료로 보정한 simulation에서 소멸을 무시한 정책의 한계도 보고한다. 자동차 부품이 식품처럼 소멸한다는 가정은 하지 않는다. 대신 만료되는 운송/도크 기회와 due 이전의 남은 실행 가능 시간이 유사한 부분이다. 물리 자원 만료와 주문 지각을 동일한 사건으로 모형화할 경우 실제 ledger와 어긋난다.

### 4.2 2026년: 자원이 보충되는 경우

[정리; 저자 공개 초록 근거] Chido Onyeze, Sean R. Sinclair, Chamsi Hssaine, Siddhartha Banerjee (2026), Sequential Fair Allocation With Replenishments: A Little Envy Goes An Exponentially Long Way, SIGMETRICS/Performance 2026. https://sidbanerjee.orie.cornell.edu/publication/onyeze-25-replenishments/ . 무한 기간, 확률적 기부 및 수요, 고정 저장 용량 M, 품절 및 넘침으로 인한 비효율을 연구한다. 저자들이 제시한 bang-bang 정책의 비효율 스케일은 다음과 같다.

$$
\Delta=0:\ \Theta(1/M),\qquad
\Delta>0:\ \exp[-\Omega(\Delta M)].
$$

\Delta는 논문에서 정한 target envy, M은 원 모형의 저장 용량이다. 정규화 및 상수의 상세값은 이번 저자 초록 기반 열람에서 not found. 위 수식은 확률적 무한기간 모델의 asymptotic scaling이며, 소수 차량이 위치를 바꾸고 기간이 8.6일로 끝나는 모형에서는 전제가 불일치한다. 지수적 비용 감소를 트럭 증차의 기대 효과로 발표해서는 안 된다.

[이전 제안] 다만 보호량을 단일 고정치로 설정할 필요가 없다는 설계 아이디어가 중요하다. 위치/차량 유형 z와 계획 슬롯 k에서 현재 확인 가능한 미래의 자유 차량 수를 N_{zk}, 희소 조립 투어를 위해 보호할 수를 R_{zk}라 둔다. 현재 후보의 추가 사용량 n_{zk}(a)에 대해,

$$
n_{zk}(a)\le [N_{zk}-R_{zk}]_+
$$

를 보수 모드의 제약으로 한다. R_{zk}는 차량 수(정수)이며, 기존 약속·운전 휴식·이동을 반영한 N의 추정이 낙관적이지 않게 설계한다. 보호량을 차감하고도 조립 묶음 자체가 실행 가능한지 확인하며, 보호 대상 투어에 대해서는 사전 정의된 예외로 보호량을 사용하는 것을 허용한다. R은 공장별 동일 대수라는 뜻이 아니다. 목적 함수에서 보호량의 이중 가격 계상을 피한다.

예시 연구용 guardrail(문헌 수치 아님): R_{zk}=\lceil Q_\alpha(Z_{zk}^{critical}\mid F_e)\rceil 를 N_{zk}로 제한한다. Z^{critical}은 해당 슬롯의 시나리오별 필수 보호 투어 필요량(차량 수), Q_\alpha는 경험적 분위수. 동시에 예약된 요청은 자원 제약상 가능한 조합을 구성해 추정하고 공장별 요구를 무조건 합하지 않는다. \alpha와 보호할 공장/SLA를 학습 단계에서 고정한다. 필요한 보호량이 현재 여력을 넘으면 그 자체를 infeasible 신호로 기록한다. 임의 가격 승수를 계속 올린다고 용량 부족이 해결되는 것은 아니다.

정확한 자동차 판에서 \alpha=0.9 등이 충분하다는 근거: not found. 보호량 증가의 효과는 시드별 비용·OTIF·기아를 비교해야 한다.

### 4.3 동적 시장: 신장 교환의 memory와 물리적 보완성

[정리·실험] Mohammad Akbarpour, Julien Combe, YingHua He, Victor Hiller, Robert Shimer, Olivier Tercieux, Unpaired Kidney Exchange: Overcoming Double Coincidence of Wants without Money, Review of Economic Studies 92(4):2108–2164 (2025 권호, 2024-09-19 온라인). 최종 게재 원문 https://academic.oup.com/restud/article/92/4/2108/7762213 ; DOI https://doi.org/10.1093/restud/rdae081 . 동시적인 기증-수혜 교환의 제약을 memory/우선권을 통해 시간적으로 분리하는 알고리즘을 연구한다. 이론과 프랑스 행정자료 기반 비교를 제공한다.

최종 게재본 초록 기준 수치(과거 워킹페이퍼와 혼합하지 않음):

| 정책 | match rate | 이식된 환자 평균 대기일 |
|---|---:|---:|
| Unpaired | 63% | 176 |
| 실행 불가능한 사후 최적 알고리즘 | 64% | 144 |
| 기존 널리 사용된 알고리즘 | 40% 미만 | 232일 이상 |

출처: https://doi.org/10.1093/restud/rdae081 ; https://gsbpreserve.stanford.edu/view/23979 . 이전 NBER working paper 페이지에는 다른 수치가 남아 있으므로 이번 보고서는 최종본을 기준으로 한다(https://www.nber.org/papers/w27765). 대기시간은 이식 환자 조건부 평균이라는 점에 주의한다. 해당 환자 데이터의 원시 기록은 비공개다. 복제 패키지: https://doi.org/10.5281/zenodo.10606469 .

[이전 제안] 물류에서는 부품 A를 먼저 납품하고 B를 후속 투어에서 공급하는 것 자체는 가능하다. 따라서 두 트럭이 같은 시간에 동시 도착해야 하는 것으로 과도하게 제한하지 않는다. 하지만 재고가 유효하다는 물리적 사실과 후속 배송에 대한 약속을 분리한다. 약속 식별자 j와 함께 도착 기한, 수량, 자원 예약, 상태를 저장하고 실제 입고되기 전까지 생산 가능 수량에 더하지 않는다.

$$
I^{physical}_{pi}(s)=I_{pi}(t)+
\sum_{\tau\in[t,s]}Y^{actual}_{pi\tau}
-\sum_{\tau\in[t,s]}U^{actual}_{pi\tau}.
$$

I는 실제 재고, Y는 입고, U는 소비(모두 부품 개수). 약속 수량 Y^{reserved}는 별도 미래 계획 변수이며 재고의 물리 보존식에 직접 넣지 않는다. 실제 재고에서 lot 추적이 없다는 프로젝트 brief의 제약을 유지한다. 식은 본 모형의 보존식이지 신장 교환의 공식이 아니다.

이전 가능: 동시 완료의 비효율을 시간 분리·계획 기억으로 줄이는 아이디어, 실현 여부가 확인될 때까지 채무를 관리하는 절차. 이전 금지: 크레딧만으로 부족 부품이 존재한다고 처리, 실제 도크/차량 구속을 무시, 신장 교환 성과를 조립 정시율로 추정. 의료 제도의 윤리·신뢰 조건 역시 우리 모델과 다르다.

## 5. (b) 이동 서비스: 지역 형평과 위치의 미래 가치

[실험] Shachaf Ben-Gal, Michal Tzur (2025), Data-Driven Policies for the Online Ride-Hailing Problem with Fairness, Transportation Science 59(3):647–669, https://doi.org/10.1287/trsc.2023.0068 . 도시 주변부 요청의 거절이 지나치게 집중되는 것을 문제로 설정하고, offline assignment 해에서 얻은 정보를 실시간 배차 정책으로 변환한다. 도시 구조를 모사한 합성 무작위 데이터에서 효율·지역 형평 사이의 trade-off를 기존 dispatch rule들과 비교했다. 출판사 초록에서 상대적 개선과 instance 크기에 따른 안정성을 확인했으나 구체적인 개선률·전체 실험 표: not found(전문 접근 제한).

[이전 제안] 외진 공장에 차량을 보낼 경우 다음 가용 차량이 중심 허브에 없을 수 있고 다음 투어의 비용이 달라진다. 그 효과를 공장 서비스 가중치와 분리하여 추정한다. 현재 후보 집합의 선택으로 인해 다음 위치 분포가 달라지는 항은

$$
\Delta V^{loc}(a)=
\mathbb E[\phi(Z_{next}^{hold})-\phi(Z_{next}^{a})\mid F_e].
$$

\phi는 위치별 잔여 공급 부족에 대한 미래 비용 추정치(CU), Z_{next}는 다음 가용 차량의 위치·가용 시각 상태이다. 부호는 비용 감소가 양수이다. \phi를 이미 do-vs-hold rollout 또는 terminal value가 포함한 경우 중복 추가 금지. 외부 데이터에서 식의 실제 계수는 찾지 못했다. 사후 offline 해는 현재 시뮬레이터에 최적 답을 누설하는 입력이 아니라 학습 자료의 라벨로만 사용한다.

지역 공정성의 적용에서는 공장별 OTIF 분모가 작을 수 있고, 상류 공장 서비스와 하류 최종 고객 서비스의 연결 때문에 여러 집단의 service credit을 중복 보상할 수 있다. 단순 차량 수 또는 배송 수가 아닌 확정 작지 코호트에 대해 부족량을 측정한다. 공장별 납기·법규가 물리적으로 모두 실현 불가하면 계약 불가를 별도로 표시한다. 방법 출처: https://doi.org/10.1287/trsc.2023.0068 ; 프로젝트 지표 정의는 사용자 질문 및 기존 보고서.

## 6. (b) 기계학습·통계: 잘 맞히는 모델보다 잘 결정하는 모델

### 6.1 Learning-augmented primal-dual: 예측 품질을 이론의 입력으로

[정리·실험] Enikő Kevi, Kim Tháng Nguyễn (2023), Primal-Dual Algorithms with Predictions for Online Bounded Allocation and Ad-Auctions Problems, ALT 2023, PMLR 201:891–908. https://proceedings.mlr.press/v201/kevi23a.html ; https://proceedings.mlr.press/v201/kevi23a/kevi23a.pdf . 예측이 정확할 때의 성능(consistency)과 잘못되었을 때의 성능(robustness)을 동시에 분석하는 primal-dual 알고리즘이다. Theorem 1의 bounded allocation은 신뢰 제어 파라미터 \eta를 통해 (1−\eta)-consistency를 얻고 robustness는 인스턴스의 d와 \eta에 의존한다. 생성 데이터 실험을 포함한다. \eta와 원래 allocation 모형의 degree·용량 및 예측 제약을 무시한 단일 경쟁비 수치는 제공하지 않는다.

일반적 최대화 모형에서 competitive ratio 방향을 다음과 같이 통일한다(본 보고서 정의):

$$
CR(\mathcal A)=\inf_{I:OPT(I)>0}
\frac{\mathbb E[V(\mathcal A(I))]}{OPT(I)}.
$$

I는 허용 입력, V는 비음수 보상, 기댓값은 알고리즘 난수(확률 입력 모형에서는 정의에 따라 입력 난수도 포함), OPT는 지정한 사후 비교자이다. 예측 \hat I를 사용하는 알고리즘의 consistency는 정확 예측으로 제한한 inf, robustness는 허용되는 모든 예측까지 포함한 inf이다. 해당 값은 0~1 방향이며 논문의 inverse convention과 확인해서 비교한다.

[최근] Mohammadreza Daneshvaramoli, Helia Karisani, Adam Lechowicz, Bo Sun, Cameron N. Musco, Mohammad Hajiesmaili (2025), Near-Optimal Consistency-Robustness Trade-Offs for Learning-Augmented Online Knapsack Problems, ICML, PMLR 267:12459–12489, https://proceedings.mlr.press/v267/daneshvaramoli25a.html . offline 최적 선택에 들어가는 최소 아이템 값에 대한 단일값·구간 예측과 worst-case 알고리즘의 조합, fractional-to-integral conversion을 제시한다. 이론적 trade-off가 원래 online knapsack에 대한 것이며 BOM, 차량 위치, 시간 연결 제약까지 포함한다는 뜻은 아니다.

[최근] Tzeh Yuan Neoh, Jannik Peters, Nicholas Teh (2026), Online Fair Division with Additional Information, ICML 2026, PMLR 306:92207–92241, https://proceedings.mlr.press/v306/neoh26a.html . 학회 공식 색인 초록은 순차 불가분 재화에서 정보가 전혀 없을 때의 공정성 불가능 결과와 가치 합계/빈도 예측을 아는 경우의 보장 개선을 보고한다. 오차를 허용한 학습 보강판도 제시한다. 직접 페이지 재열람 cache miss로 정리 세부 상수와 실험은 not found. 알려진 생산 계획과 미공개 수요를 구별해야 한다는 관점만 채택한다.

[이전 제안] 예측 신뢰도 \beta_e∈[0,1]을 두고 현재 정책의 후보 가치 \hat v_0(a)와 고도화 예측 가치 \hat v_1(a)를 동일 CU 스케일에서 혼합한다.

$$
a_e=\arg\max_{a\in A_{\rm safe}(S_e)}
\big[(1-\beta_e)\hat v_0(a)+\beta_e\hat v_1(a)
-\lambda^\top A_e(a)+\mu^\top \hat s_e(a)\big].
$$

A_safe는 하드 제약과 보호 예약을 만족한 실제 정수 후보, \hat s_e는 공장별 서비스 부족 감소 예상량(작지 수). \hat v_0,\hat v_1은 이미 동일 가격항을 넣지 않은 가치 예측으로 정의한다. \beta=0일 때에도 가격과 fairness가 남는다면 원래 정책과 동일한 fallback이 아니다. 따라서 별도로 완전 fallback \pi_0를 구현하고 필요하면 가격/보호량까지 원래 설정으로 복귀시킨다. 이는 안전한 실행 규칙을 두는 공학 설계이지 두 알고리즘 보장을 선형 보간할 수 있다는 정리가 아니다. 한 번 납품한 이후의 상태 차이로 인해 알고리즘을 번갈아 선택하는 것이 독립 보상의 혼합과 다르다.

### 6.2 Smart Predict, then Optimize(SPO)

[정리·실험] Adam N. Elmachtoub, Paul Grigas (2022), Smart “Predict, then Optimize”, Management Science 68(1):9–26, https://doi.org/10.1287/mnsc.2020.3922 ; https://arxiv.org/abs/1710.08005 . 비용 벡터 예측 오차 대신 예측을 사용한 실제 최적화 결정의 추가 비용을 측정하며, 선형 목적의 최적화에서 duality를 이용한 볼록 surrogate SPO+ 및 조건부 통계적 일관성 결과를 제시한다.

고정 feasible set X, true 비용 c, 예측 \hat c, 최적화 결정 x^*(c)∈argmin_{x∈X}c^\top x일 때(고정 tie-break):

$$
\ell_{\rm SPO}(\hat c,c)=c^\top x^*(\hat c)-c^\top x^*(c)\ge0.
$$

tie-break와 무관한 보수 정의는 \max_{x∈argmin \hat c^\top x}c^\top x-\min_{x∈X}c^\top x 이다. 원문의 SPO+ 형태:

$$
\ell_{\rm SPO+}(\hat c,c)=
\max_{x\in X}(c-2\hat c)^\top x
+2\hat c^\top x^*(c)-c^\top x^*(c).
$$

c는 후보·자원별 CU 계수, x는 결정 수량 또는 이진 선택이며 loss는 CU이다. 출처: https://arxiv.org/abs/1710.08005 . Liu & Grigas (2021), Risk Bounds and Calibration for a Smart Predict-then-Optimize Method, NeurIPS 34, https://proceedings.neurips.cc/paper_files/paper/2021/hash/b943325cc7b7422d2871b345bf9b067f-Abstract.html 는 원 모형에서 surrogate excess risk와 실제 의사결정 risk의 정량적 연결을 추가한다. Liu & Grigas (2022 공개 원고), Online Contextual Decision-Making with a Smart Predict-then-Optimize Method, https://arxiv.org/abs/2206.07316 는 contextual 예측과 dual mirror descent의 결합을 다룬다. 후자의 최종 출판 권호는 이번 확인에서 not found.

[이전 제안] 현재 재고를 고정하고 특정 후보 묶음들을 선택하는 snapshot의 정확한 유한 feasible set에 한정하면 SPO식 평가가 가능하다. 예시: 후보 1,2의 true 비용 (100,101) CU이고 예측 (101,100)이라면 예측이 택한 2의 regret 1 CU; true (100,10000)인데 예측이 반대 순서라면 regret 9900 CU. 단순 순위 정확도는 둘 다 같은 오분류로 세지만 실제 피해는 다르다(구성 예시, 측정값 아님).

실행 상태와 미래 feasible set까지 변하는 전체 DES에서는 c^\top x의 선형성·고정 X를 충족하지 않을 수 있다. 따라서 loss의 개념을 snapshot용으로 먼저 쓰고 전체 DES에 SPO+의 일관성 정리를 가져오지 않는다. 오프라인 분기 데이터에서 후보 a의 동일 창 비용 Q_e(a)와 최적 후보 a^*를 계산해,

$$
L_e=Q_e(a_{\rm chosen})-\min_{a\in A_{\rm tested}}Q_e(a)
$$

를 측정한다. a_{\rm chosen}∈A_tested이고 모든 후보의 동일 continuation과 동일 외생 입력을 사용했을 때 L_e≥0. 이는 시험한 후보 집합 내 regret이고 전체 판의 oracle gap이 아니다. 여러 의사결정의 L_e를 합하면 중복 미래 구간이 있으므로 실제 비용 절감 합으로 간주하지 않는다.

[공식 구현] Bo Tang, Elias B. Khalil (2024), PyEPO: A PyTorch-based End-to-End Predict-then-Optimize Library for Linear and Integer Programming, Mathematical Programming Computation, https://doi.org/10.1007/s12532-024-00255-x ; https://github.com/khalil-research/PyEPO . 코드가 공개되어 있다. Python에서 후보 집합/선형 점수 문제를 먼저 재현하기 좋지만 TypeScript DES를 바로 미분하는 것은 별도 문제다.

### 6.3 비정상 수요와 쌍대 가격의 갱신

[정리] Xiaoyue Zhang, Hanzhang Qin, Mabel Chou (2024), Online Resource Allocation with Non-Stationary Customers, ICML 2024, PMLR 235:59700–59730, https://proceedings.mlr.press/v235/zhang24ba.html . 비정상 도착 분포와 온라인으로 학습할 응답률을 함께 고려하여 near-stationary 상황의 sublinear regret와 일반 비정상 분포에서의 경쟁 보장을 연구한다. 원래 광고 문제의 응답률·고정 재고를 사용하므로 트럭의 상태 의존적 가치에 그대로 적용되지 않는다.

[정리; 출판사 초록 근거] Xilin Zhang, Wang Chi Cheung, Online Allocation of Reusable Resources in Nonstationary Environments, Mathematics of Operations Research (2025-06-27 온라인; 2026 권호 서지 51(3):1853–1883), https://doi.org/10.1287/moor.2023.0250 . 도착 고객 유형의 미지·시간가변 분포, bounded random occupation duration을 갖는 재사용 자원에 대해 dual learning과 nonstationarity test를 결합한다. 자원별 재고가 horizon 길이에 대해 적어도 로그 규모라는 조건 아래 용량과 horizon이 증가하면 최적 보상으로 수렴하는 결과를 제시한다. 정확한 유한표본 상수 및 모든 변화량 제한 조건은 전문 확보 실패로 not found. 이는 8.6일, 특정 노드 가용 차량 0–소수 대의 모형에서 즉시 근사 최적임을 의미하지 않는다.

[이전 제안] 기존 가격 갱신의 부하 잔차와 예측 ETA 잔차의 변화 감시를 별도 모듈로 둔다. 단순 양방향 CUSUM형 연구용 탐지 예시:

$$
z_e=(Y_e-\hat m_e)/\max(\hat\sigma_e,\epsilon),\quad
G_e^+=\max(0,G_{e-1}^++z_e-k),\quad
G_e^-=\max(0,G_{e-1}^--z_e-k).
$$

Y_e는 확정된 외생 수요량 또는 실제 측정한 ETA 오차, \hat m_e,\hat\sigma_e는 학습 자료로 만든 예측 중심/스케일(동일 단위), z_e와 G는 무차원, \epsilon>0은 같은 단위의 작은 수, k는 허용 drift, h는 알람 임계값이다. max(G^+,G^-)>h면 재보정 또는 보수 모드로 전환한다. 이 식은 논문 알고리즘의 그대로의 전사가 아니라 drift 감지 아이디어를 적용한 자체 설계이다. h와 k를 OEM의 표준값이라고 부르지 않는다. 정책 자체가 교통/도크 상태를 바꿀 수 있으므로 외생 도착의 변동과 내생 큐 변동을 분리하고, 둘을 동일 iid 신호로 검정하지 않는다. 진짜 변화 없는 replay에서 false alarm 횟수/노출 이벤트, 변화 주입 이후 detection delay, 누락률, 비용을 함께 기록한다.

### 6.4 경제적 유인과 입력 조작

[정리·실험] Yan Dai, Negin Golrezaei, Patrick Jaillet (2025), Incentive-Aware Dynamic Resource Allocation under Long-Term Cost Constraints, NeurIPS 38, https://proceedings.neurips.cc/paper_files/paper/2025/hash/84a0b7b706a4783f00762baad845fad9-Abstract-Conference.html . 재사용 자원과 장기 비용 제약을 가진 전략적 사용자 상황에서 보고값을 조작해 향후 dual update에 영향을 줄 수 있음을 수치적으로 평가하고, epoch 단위 갱신·가격·탐색을 결합한다. 논문 모형에서 \tilde O(\sqrt T) welfare regret(로그 인자 생략)와 비용 제약 및 incentive alignment를 보고한다. T는 allocation round 수이고 우리 물리 틱과 동일하지 않다. 정확한 유인 비용과 모형 제약의 세부 상수는 이번 초록 열람 범위에서 not found.

[이전 제안] 현재 simulator는 중앙집권적이므로 현실의 전략적 공급자/공장을 구현하지 않았다면 메커니즘 전체를 도입할 이유가 없다. 다만 장기 서비스 부족 승수를 입력 필드에 의해 무한히 키우는 문제는 검증한다. 주문의 due와 BOM은 승인된 계획에서 읽고, 반복적으로 동일 요청을 생성하거나 단가만 바꿔 긴급도를 부풀리는 입력이 가격을 왜곡하는지 시험한다. 실제 게임 정책과 ERP 연동에서 보고자 유인이 존재하는지는 not found. 전략 조작이 없는 실험에도 동일 이론적 regret를 부여하지 않는다.

## 7. (c) 수치 근거와 이전 조건: 서로 다른 분모를 섞지 않기

아래는 선택한 최근 연구에서 확인한 수치이다. 설계 제안의 파라미터 또는 TAKT 실험 결과가 아니다.

| 원문·연도 | 수치/비교자 | 결과 성격 | 이전 여부 및 출처 |
|---|---|---|---|
| Pollux, OSDI 2021 | 평균 JCT 37–50% 감소, 당시 DL scheduler 대비 | 실제 DL 및 trace simulation | 진척 기반 가치 측정만 이전; https://www.usenix.org/conference/osdi21/presentation/qiao |
| ACN, IEEE TSG 2021 | 비제어 충전 대비 운영자 이익 3.4배 | 실측 workload 기반 모델 시험 | MPC 및 하드 제약 구조 이전, 이익률 불가; https://doi.org/10.1109/TSG.2021.3074437 |
| Online EV Scheduling, IEEE TSUSC 2022 권호 | fractional 온라인 경쟁비 2 | 조건부 정리, inverse 방향 | 정수 묶음에는 직접 이전 불가; https://doi.org/10.1109/TSUSC.2020.2979854 |
| Shockwave, NSDI 2023 | makespan 개선 1.3배, fairness 2배; 32 GPU/120 job 최대 FTF 1.82 | trace 및 cluster 시험 | 완료시간 상대 열화 측정; https://www.usenix.org/system/files/nsdi23-zheng.pdf |
| Sia, SOSP 2023 | 평균 JCT 30–93%, GPU-hours 12–55% 감소 | 44–64 GPU와 세 종류, 세 실환경 유래 workload | 이질 자원 유형 구분만 이전; https://doi.org/10.1145/3600006.3613175 |
| Unpaired, ReStud 2025 권호 | match 63% 및 이식자 176일; 사후 최적 64%,144일 | 프랑스 행정자료를 사용한 저자 분석 | 선행 약속 및 분모 관리 아이디어; https://doi.org/10.1093/restud/rdae081 |
| Zhang & Cheung, 2025 온라인 | 자원별 용량이 horizon의 적어도 로그 규모인 조건에서 수렴 | asymptotic 정리 | drift 모듈 이전, 작은 노드 보장 불가; https://doi.org/10.1287/moor.2023.0250 |
| Onyeze et al., 2026 | \Theta(1/M) 또는 e^{-\Omega(\Delta M)} | 무한기간 stochastic replenishment scaling | 보호량 설계 가설만 이전; https://sidbanerjee.orie.cornell.edu/publication/onyeze-25-replenishments/ |
| Dai et al., NeurIPS 2025 | \tilde O(\sqrt T) welfare regret | 전략적 사용자와 장기 제약의 조건부 정리 | 보고 조작 점검; https://proceedings.neurips.cc/paper_files/paper/2025/hash/84a0b7b706a4783f00762baad845fad9-Abstract-Conference.html |
| Ben-Gal & Tzur, 2025 / Neoh et al., 2026 | 동일 조건 수치 또는 원문의 세부 상수 not found | 출판사/학회 초록 확인 | 비교 지표/정보 체계만 이전; https://doi.org/10.1287/trsc.2023.0068 ; https://proceedings.mlr.press/v306/neoh26a.html |

정리에서 reward maximization과 cost minimization을 변환할 때 C^π=C^{ref}−V^π를 정의할 수 있다고 해서 competitive reward ratio가 일정한 비용 절감률로 변하는 것은 아니다. V^alg≥αV^opt라면 C^alg≤(1−α)C^{ref}+αC^{opt}를 유도할 수 있을 뿐이다. C^{ref}가 매우 크거나 reward가 음수/정책 의존적이면 의미가 달라진다. 이 식은 대수적 유도이며 우리 DES의 보상 정의가 그 변환과 일치한다고 증명한 것이 아니다.

## 8. (d) 공개 데이터·코드 및 접근권

| 자료 | 제공 내용 및 접근 조건 | 시험할 서브모형 | URL |
|---|---|---|---|
| AdaptDL/Pollux | Apache-2.0 코드, 공개 저장소. 논문 사용 trace 전체의 별도 재배포 권한은 not found | 상태별 구성–진척 표, rescheduling 구조 | https://github.com/petuum/adaptdl |
| Shockwave artifact | MIT, Python/Gavel 기반, simulation/cluster 재현 절차; solver Gurobi 필요, 별도 라이선스 조건 | FTF, 장기 공정성 및 유한창 계획 | https://github.com/uw-mad-dash/shockwave |
| ACN Portal/ACN-Sim | BSD-3-Clause 코드, adaptive charging network simulator | 용량 제약·event trigger·fallback 시험 | https://github.com/zach401/acnportal ; https://ev.caltech.edu/simulator.html |
| ACN-Data | 실제 충전 세션; JSON/REST API/Python client; API 등록·토큰 필요. 등록 조건은 교육/연구 목적만 허용 | arrival/departure/energy 기반 forecast–decision 시험 | https://ev.caltech.edu/dataset ; https://ev.caltech.edu/register |
| Online-Resource-Allocation | MIT, Guarded-Hope 및 perishing 관련 평가 코드, 선형/비선형 utility·waterfilling 등 | 보호량과 fairness–효율 곡선 | https://github.com/seanrsinclair/Online-Resource-Allocation |
| Unpaired replication package | Zenodo의 공개 코드·스크립트·결과·README; 원시 개인정보 데이터는 비공개. 명확한 상용 재사용 코드 라이선스 not found | 시간 분리 매칭·약속 모델의 수학적 참고 | https://doi.org/10.5281/zenodo.10606469 |
| PyEPO | MIT 코드, shortest path/knapsack/CVRP/energy 등 예제. solver backend별 별도 의무; OR-Tools/Pyomo 등의 선택지 | snapshot regret와 예측 학습 | https://github.com/khalil-research/PyEPO ; https://khalil-research.github.io/PyEPO/content/install.html |

ACN 공식 데이터 안내의 timezone 주의사항: 2019-10-10 이전 web interface 다운로드 자료는 7–8시간 offset 오류가 있었고 API 직접 다운로드와 수정된 인터페이스는 해당 버그의 대상이 아니라고 공식 페이지가 설명한다. https://ev.caltech.edu/dataset . 이 때문에 공개 데이터 도입 시 timezone·시뮬레이션 tick 변환을 먼저 단위 테스트한다.

코드 라이선스는 해당 저장소의 표시이며 논문 PDF, 외부 trace, solver, OEM 데이터를 모두 동일하게 허용하지 않는다. 위 코드를 현재 TAKT 저장소에 실제 설치하거나 실행하지 않았다. 실행 환경·commit pin·의존성·재현 성공 여부는 검증 단계에서 별도 기록한다. 모든 BMW/Skoda/Toyota/Hyundai 판의 실제 수요, 부품 BOM, 위치 및 도크 시계, 현행 공정성 기준을 하나로 연결한 공개 benchmark: not found. 이웃 분야 자료를 이용해 algorithm component를 검증할 수는 있어도 OEM 모델의 외적 타당성을 검증한 것은 아니다.

## 9. (e) 재현 시험: 이전 아이디어의 효과를 분리하기

아래는 본 보고서의 신규 설계(미실행)이다. 기존 Q136 보고서의 A0–A5 기본 실험을 변경하거나 대체하지 않고, 가능한 경우 검증된 bundle-aware price 정책을 기준으로 삼아 이웃 분야 요소별 증분 효과를 확인한다. 먼저 기존 보고서에서 제안한 정책이 실제 구현됐는지는 not found.

### 9.1 공통 평가 정의와 회계 통제

사용자가 정의한 현행 장부를 모든 팔에 그대로 사용한다.

$$
C_{\rm old}=\sum_{p,t}c_pB_p(t)+
\sum_{j:C_j\le H}u_jq_j[C_j-d_j]_+
+C_{\rm trucks}+C_{\rm inventory}+C_{\rm other}.
$$

종료 시 미완료 주문이 사라지는 문제를 확인하기 위해 추가 계측(주 계약 변경은 별도 승인):

$$
C_{\rm accr}=C_{\rm old}+
\sum_{j:r_j\le H<C_j}u_jq_j[H-d_j]_+.
$$

여기서 [z]_+=max(z,0), release≤due 및 기존 전량 완료 시 부과를 전제한다. C_{\rm accr}은 종료 후 실제 미래 비용이 아니라 H까지 발생한 지각 노출을 계상한다. 출처: 사용자 장부 정의, 내부 brief 11–24행, 기존 Q136 보고서(공개 자료 아님; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q136/webgpt.md ).

공장 p의 고정 due 코호트 J_p, N_p=|J_p|, 성공 수 n_p=\sum_{j∈J_p}1(C_j≤d_j), OTIF_p=n_p/N_p. N_p=0은 NA이며 0% 또는 100%로 임의 채우지 않는다. 전체 정시율은 공장별 비율 평균이 아니라 전체 성공 수/전체 대상 작지 수이다. 사전에 확정한 목표 \tau_p에 대해 deficit:

$$
D_p=[\tau_pN_p-n_p]_+,\qquad D_{\rm all}=\sum_p D_p .
$$

D는 작지 수 단위(목표가 소수일 수 있음), \mu_p는 CU/작지. 확정 목표가 존재하지 않으면 학습판의 기준 정책 성과를 이용한 연구용 목표를 사전 승인·동결한다. 목표가 실제 실현 불가능할 때는 별도 oracle feasibility 검사를 시행한다. 목표가 전체 정시율과 비동일하고, 한 공장의 OTIF를 낮춰 격차만 줄이는 방식은 개선으로 판정하지 않는다.

### 9.2 비교 팔: 무엇이 실제로 효과를 냈는지 식별

| 팔 | 내용 | 검증 가설/차이 |
|---|---|---|
| J0 | 현재 실제 엔진 배차 규칙·sealed config | 운영 기준; 아직 없는 신규 정책을 기준이라고 가정하지 않음 |
| J1 | 기존 Q136에서 제안한 묶음+기본 bid-price(구현 및 기본 unit test 성공 시) | 이웃 분야 추가 기능이 없는 비교자 |
| J2 | J1 + goodput/완료시간 reference 계측 및 상태별 가치 모델 | GPU식 유효 진척 추정이 snapshot regret와 실제 비용 개선 |
| J3 | J2 + 확정 운행 잠금 및 이벤트 MPC 재계획 | 시간제약/도크를 더 정확히 반영해 잘못된 후보 감소 |
| J4 | J3 + guardrail 및 서비스 부족 제어 | 지역/공장 기아 개선, 비용 허용 한도 충족 |
| J5 | J4 + decision-focused 가치 학습 | 예측 오차 대신 비용 regret 기준의 모델이 이득 |
| J6 | J5 + drift test, 신뢰도 게이트 및 완전 fallback | 변화/오예측에서 안정적이며 정상판에서 성능 손실 없음 |

J2의 계측만 활성화하고 행동은 변경하지 않는 J2-shadow도 먼저 수행한다. 로그 추가로 J1 동작과 외생 입력이 바뀌면 원인부터 고친다. 각 팔의 후보 수 및 계산 예산을 동등하게 제한하고, MPC가 더 많은 계산을 사용한다면 별도 비용/latency 곡선으로 보고한다. J1이 구현되지 않았으면 J0 대 J2-shadow와 작은 독립 solver 검증부터 시작하고 위 후속 성과를 주장하지 않는다. factorial 전체 조합을 탐색하지 않고 단계적 ablation을 실시하되 상호작용 의심 시 학습 시드에서만 두 기능의 2×2를 추가한다.

### 9.3 소형 공개 가능한 synthetic fixture(본 연구가 만든 예, 실제 OEM 데이터 아님)

다음 unit fixture를 외생 난수 없이 설정하고 완전 열거 결과와 비교한다. 작은 판은 H=8 ticks로 단순화하며 실제 engine이 표현할 수 있는 가장 작은 상태 전이로 변환한다. 비용 숫자는 이해를 위한 CU이며 실제 요율 아님.

1. 조립 A,B 각 1개, 시작 재고 0, A-only/B-only 각각 첫 틱에 도착 가능, 둘을 운송하면 두 번째 틱까지 생산 가능. 다른 X 작지 single-part, 직후 완료 가능. 반드시 (A,B) joint 후보를 넣고 동일 자원 2대와 도크 충돌 유무를 테스트한다. 기대: 단품 진척의 합과 공동 진척이 다를 수 있다. 값 0인 개별 후보를 미리 버린 경우 실패.
2. 미래 보호량: 한 위치에서 한 대가 가용, 지금 낮은 비용 절감 투어가 4틱을 점유하거나 hold 가능. 1틱 후 현재 미공개인 긴급 작지가 도착하는 미래 A와 도착하지 않는 미래 B를 구성. 미래 A/B의 현재 상태 hash는 동일해야 한다. A의 실제 미래를 보고 지금 다른 결정을 하면 누설이다. 보호량은 사전에 알려진 확률/계획에 의해서만 차이를 만들 수 있다. 사후 정답은 다를 수 있다.
3. 물리 약속: A가 실제 입고되고 B는 예약만 되었지만 차량 고장으로 H까지 미입고. 예약이 생산에 소비되면 실패. B가 늦게 입고되어도 A가 유효한 저장 재고이면 정상 조립 가능해야 한다. inventory conservation을 independently replay.
4. 위치 가용성: 두 트럭의 점유시간은 같지만 한 트럭만 다음 주문 위치에 도달할 수 있다. 현재 위치와 미래 알려진 확정 수요를 고려한 후보 점수가 이를 구별하는지 확인한다.
5. 공정성 불가능: 동일 시간 슬롯 한 대, 두 공장의 두 작지를 동시에 100% 정시 충족해야 한다는 실현 불가능한 SLA. oracle은 infeasible을 반환해야 한다. 가격 상승만으로 목표 충족으로 기록하면 실패.
6. forecast corruption: 동일 후보 두 개의 예측 순위를 반대로 만들고 0.5, 1, 2 배의 오차 규모를 별도 주입. 실제 엔진 외생 tape는 변경하지 않는다. \beta가 감소할 때 완전 fallback이 가능해야 한다. 0.5/1/2는 설계 스트레스 배율이며 관측 범위가 아니다.
7. drift replay: 시점 H/2에서 공개 가능한 수요 통계 또는 운송시간 분포를 변화시키는 fixture와 변화 없는 fixture를 준비한다. 가짜 alarm 횟수와 발견 delay를 기록한다. 미공개 미래 정보를 입력해 변화를 바로 감지하면 실패.
8. 종료 지각: due=2, H=8, 1개 작지, u=1, 팔 A는 C=7, B는 미완료. 기존 지각 비용 A=5, B=0, 발생 지각 A=5, B=6. OTIF는 모두 0. 장부의 개선처럼 보이는 불완료를 별도 판정해야 한다.

이 시험의 이론적 참조: Pollux/충전 제어/guardrail/SPO/비정상 배분/Unpaired의 원문 URL은 §§2–6. 모든 fixture는 우리의 검증 설계이며 문헌 실험 데이터를 재현하는 것이라고 부르지 않는다.

### 9.4 학습·검증·held-out의 분리와 paired 설계

기존 Q136 보고서가 제안한 hold-out 판은 실제 튜닝 이력이 확인되지 않아 보장하지 못한다. 우선 학습은 Leipzig와 Mladá Boleslav, 검증은 Mikawa와 Asan, 최종 hold-out은 이전에 사용하지 않았다는 이력이 확인된 Spartanburg 또는 신규 구조 판 하나로 제안한다. 만약 기존 연구에서 이미 모두 튜닝했다면 봉인된 신규 구조(다른 조립 BOM 의존·거리·도크 배치)와 미사용 seed set을 생성한다. 공개 자료의 도시나 공장명이 곧 실제 검증 판의 데이터 품질이라는 뜻이 아니다.

- 학습·검증·테스트 외생 seed 집합은 서로 겹치지 않게 저장, 실제 과거 사용 이력 확인 전 구체 번호는 not found.
- pilot 15 paired runs를 독립 학습 시드에서 실행해 분산을 추정하고 검정력을 기준으로 최종 표본 수를 사전 고정한다. 최소 효과 \delta, pilot paired std \sigma_D, 대략적인 양측 \alpha=0.05와 power 0.8의 정규근사 예시:
  
$$
n_{\rm pilot\ based}\approx
\left(\frac{(z_{1-\alpha/2}+z_{1-\beta})\sigma_D}{\delta}\right)^2 .
$$

이 식은 연구 설계의 근사로서 실제 n을 보장하지 않는다. 다중 지표, 비열등성 검정, 분포 왜도, 여러 판을 함께 평가하면 별도 조정이 필요하다. \beta는 여기서는 제2종 오류율이지 §6의 예측 신뢰도 변수가 아니다.

- 같은 판·같은 외생 입력의 paired replay, 정책 내 난수는 별도 stream. 예측 학습에는 미래 tape 실제값을 누출하지 않는다.
- baseline J0와 J1을 매 테스트에서 유지하며, J6과 J0의 최종 비교 및 J6과 J5의 gate ablation을 사전 주 비교로 지정한다. 둘 모두 채택 대상이면 다중 판정 절차를 사전등록한다.
- 수요 변화가 없는 정상 조건, 조립 필수품 동시 부족, 도크 혼잡, 지역별 편중, 미공개 release burst, 주행시간 변화, 창 끝의 due 집중을 분리한 결과를 기록한다. 각 조건 강도는 학습판에서만 확정한다. 실제 OEM 빈도: not found.
- 학습용 파라미터 예시(연구용 선택): W∈{120,360,720} tick, \alpha 보호 분위수∈{0.5,0.75,0.9}, 예측 혼합 초기 \beta∈{0,0.5,1}. 스트레스 오차는 §9.3 fixture의 0.5/1/2 배. 검증 후 한 조합을 고정한다. 기존 정책의 실제 wall-time 한도는 not found; simulation tick=30초를 계산시간 예산 30초로 간주하지 않는다.

기존 연구의 짝비교 근거 Glasserman & Yao(1992), Management Science, https://doi.org/10.1287/mnsc.38.6.884 를 실험 규약에 한해 재사용한다(새 문헌으로 집계하지 않음).

### 9.5 로그·결과 및 반증

각 decision event에 state hash, input visibility mask, policy hash, 외생 tape hash, candidate 목록, 예측 가치/실제 분기 비용, 작지/BOM/공장별 진척, ETA 예측 및 오차, 위치별 보호량과 실제 용량, hard-feasibility 이유, FTF 유사 reference, \lambda,\mu,\beta, change detector 상태, committed route, solver 시간, fallback 이유를 기록한다. 이 로그 규격은 본 설계다. 선택되지 않은 후보의 실제 비용은 사후 독립 분기로만 측정하며 현재 정책의 online state에는 노출하지 않는다.

짝 차이의 예:

$$
d^C_s=(C^{arm}_s-C^{base}_s)/C^{base}_s,\quad
d^O_s=100(O^{arm}_s-O^{base}_s),\quad
d^D_s=D^{arm}_s-D^{base}_s.
$$

기준 비용이 0인 경우 절대 비용 차이를 사용하고 상대값은 NA. d^C는 무차원, d^O는 percentage point, d^D는 작지 수이다. 정규근사 t interval은 \bar d±t_{n-1,0.975}s_d/\sqrt n. 시드 짝을 단위로 하며 틱/작지를 독립 표본으로 부풀리지 않는다. 공장별 분모·종료 backlog·미완료·최대 및 p95 대기·censor·물리 및 운전 법규 위반·계산 p95/p99·fallback 비율을 별도로 제공한다.

기존 사용자 판정 계약의 상대 비용 bound·OTIF margin·신규 blocked work orders 금지·법규 위반 금지를 우선한다. 그 숫자는 내부 brief에서 not found. 연구용 예시 +1% 비용, −0.5pp 정시율, D_all 개선은 기존 Q136 보고서의 임시 제안을 따르지만 실제 운영값으로 결정하지 않는다. 추가 공정성 기준은 사용자의 승인 없이 계약으로 확정하지 않는다.

| 관측 결과 | 판정(사전 등록할 신규 반증) |
|---|---|
| J2가 조립 진척 추정을 더 잘하지만 snapshot regret 또는 held-out 실제 비용을 개선하지 못함 | goodput 예측 모델 추가 가설 미충족; 계측은 유지 가능 |
| J3가 하드 제약을 위반하거나 이미 시작한 운송을 임의 취소 | MPC 구현 즉시 기각 |
| J4가 D_all을 줄이지만 비용/OTIF 계약 위반 또는 다른 공장 서비스 의도적 저하 | guardrail/fairness 가설 기각 또는 목표 재검토 |
| J5의 예측 RMSE가 좋아져도 regret가 증가 | 통계 오차와 downstream 품질을 혼동; 모델 교체 기각 |
| J6가 정상판에서 더 잦은 false alarm·fallback으로 손실, drift stress에서 J5 대비 개선 없음 | drift/gate 복잡성 추가의 실효성 기각 |
| 작은 후보 oracle에서 hard SLA가 infeasible | 알고리즘 실패와 SLA 실현 불가능을 구별; 불가능한 목표의 보장 주장 금지 |
| 예측이 심하게 틀린 판에서 J6가 기존 J0보다 확실히 열등 | robust 적용 가설 기각(원래 learning-augmented 논문의 정리 반증은 아님) |
| hold-out paired CI가 사전 비용 한도보다 명확히 나쁘거나 OTIF가 명확히 낮음 | 채택 기각; CI가 넓어 판정 한도를 넘는 경우는 불확실/보류 |
| close-only 장부만 개선, 발생 지각 또는 backlog 악화 | 종료 회계 차이를 이용했을 가능성; 채택 금지 |
| 공정성 보정으로 법규/물리 위반 또는 신규 blocked orders 발생 | 어떤 비용 개선에도 배포 금지 |
| 미래 난수 누설 또는 기준 shadow 계측이 동작을 변화 | 전체 실험 무효, 다시 실행 |

### 9.6 실제로 옮겨 쓸 정책 구조

기본 단계는 고급 RL이 아니라 후보의 실행 가능성·진척·가격·보호의 명시적 구조를 우선한다.

    on decision(event, observable_state):
        read verified demand, inventories, active contracts, legal clocks
        update forecast and drift monitor using observed outcomes only
        generate feasible joint bundle candidates including hold
        lock in-progress tours and validate actual inventory conservation
        estimate ledger deltas and service shortfall per candidate
        estimate reserve demand by location and slot
        if robust gate fails:
            return original_policy_safe_action()
        enforce reserve rule with logged predefined exceptions
        solve feasible candidate selection using prices and forecasts
        if infeasible or computation budget exceeded:
            return original_policy_safe_action()
        commit only executable next actions and reserved contracts
        log decision, predictions, prices, guardrails and reasons

가격 갱신을 했다고 해가 feasible인 것은 아니다. 예측 혼합이나 fallback을 했다고 온라인 경쟁 보장이 자동으로 생기는 것도 아니다. 이 의사코드는 이웃 분야의 설계 원리를 시험하기 위해 만든 것. 원문 근거의 연결은 마지막 표 참조.

## 10. 2021–2026년 변화와 향후 순서

| 시기 | 연구 방향 | 우리 구현 우선도 |
|---|---|---|
| 2021 | Pollux 유효 진척 및 ACN 이벤트 기반 제어 | P0 계측·후보 가치와 물리 실행 분리 |
| 2022–2023 | SPO 비용 기반 학습, Shockwave 미래 공정성, Guarded-Hope와 예측 보강 primal-dual | P1 상태별 진척과 reference, P2 guardrail |
| 2024 | 비정상 도착을 직접 처리, 시장에서 동시 매칭 제약을 시간 분리 | P3 drift 시험 및 예약 약속 |
| 2025 | 재사용 비정상 자원, learning-augmented knapsack, 지리적 공정 배차, 전략적 입력 | P4 학습 모델과 완전 fallback, 입력 유인 검증 |
| 2026 | perishability·replenishment·추가 정보가 있는 online fair division | P5 불가능한 SLA와 정보 제한을 반영한 시험 |

출처는 §§2–6 및 §7의 각 행과 동일하다. 이것은 선정한 논문의 흐름을 정리한 것이지 전 분야의 전수 조사·인용 순위 또는 산업 채택률 조사 결과가 아니다.

가장 먼저 시험할 것은 **guardrail+유효 진척의 단순한 조합**이다. 이유는 원래 문제의 상호보완성과 희소한 미래 차량시간을 직접 모델링하고 기존의 저렴한 정책과 비교할 수 있기 때문이다(이전 제안). SPO 및 drift·전략적 입력은 기본 모델에서 실제 오류가 관측되었을 때만 도입한다. 명시적인 비용 개선이나 공정성 계약 충족이 확인되지 않으면 기능을 늘리지 않는다.

## 11. not found, 조사 한계 및 선택한 가정

| 요청한 근거/검증 | 결과 |
|---|---|
| 통합된 TAKT 형태의 finite-horizon competitive guarantee | not found |
| 실제 BMW/Škoda/Toyota/Hyundai 인바운드 공장별 fairness SLA·보호 차량 수·비용 요율 | not found |
| 이웃 연구 알고리즘의 실제 TAKT 성능, 최적 가격/보호율/신뢰도/실시간 실행시간 | not found — 구현·실험 미실시 |
| 모든 필수 부품 조합과 실트럭/도크·주문이 연결된 공개 데이터 | not found |
| Zhang & Cheung의 유한 규모 상세 상수, Ben-Gal & Tzur의 세부 효과 수치, 2026 ICML fair division 정리의 상세 상수 | not found — 출판사 또는 공식 학회 초록을 사용 |
| Sia 및 2022 권호 EV scheduling의 저자 전체 목록 | not found — 이번 확보한 초록·기관 레코드 범위의 한계 |
| Unpaired 원시 환자 데이터 및 코드의 명시적 상용 재사용 조건 | not found; 코드 패키지의 공개와 원시 데이터 접근은 구별 |
| 모든 데이터셋과 코드의 실행 재현 | not found — 라이선스/제공 내용 확인만 시행 |
| 실제 과거 시드/판 사용 이력, baseline config, 기존 judge의 정확한 margin | not found |
| 일부 PDF/페이지 접근 | ACN PDF 화면 조회는 timeout으로 텍스트 추출 및 IEEE 초록을 사용, Shockwave·Kevi PDF 첫 부분 화면 확인; 2026 Neoh 공식 색인의 직접 open cache miss. Zenodo DOI open 429로 공식 색인 정보를 사용 |

본 보고서가 직접 선택한 사항: GPU·전력·공공 배분·의료·승차 공유·학습 분야를 조사 대상으로 선정, 공장별 service deficit을 우선 공정성 개념으로 사용, 기존 기준판을 바꾸지 않는 단계적 ablation, W 및 보호 분위수/예측 신뢰도 후보와 synthetic fixture, hold-out 후보 선정. 모두 연구 설계이며 사용자 승인 운영 계약이 아니다. 외부 논문의 성과를 TAKT에 이식할 수 있는 숫자라고 추정하지 않았다. 정확한 전제가 필요한 이론은 원문 전문이 확인되지 않은 경우 정리 상수를 임의 보완하지 않았다.

## 12. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 권고 | 근거 원문 URL |
|---|---|
| 물량/가동률 대신 유효 조립 진척, 공장별 reference 완료시간 및 실제 장부를 분리 계측 | https://www.usenix.org/conference/osdi21/presentation/qiao ; https://www.usenix.org/system/files/nsdi23-zheng.pdf |
| 이질 자원 구성별 점수와 이벤트 MPC, 진행 중 운송 잠금, 정수 실행 가능성 검사 | https://doi.org/10.1145/3600006.3613175 ; https://doi.org/10.1109/TSG.2021.3074437 |
| 보호 용량 guardrail을 공장별 SLA와 함께 시험하고 불가능한 목표는 별도 판정 | https://doi.org/10.1287/opre.2022.2397 ; https://doi.org/10.1287/opre.2024.0847 ; https://sidbanerjee.orie.cornell.edu/publication/onyeze-25-replenishments/ |
| 순차 납품의 약속과 실제 재고를 구분하며, 동시 투어 제한은 필요한 경우에만 | https://doi.org/10.1093/restud/rdae081 |
| 위치별 희소성 및 외진 공장의 서비스 부족을 분리 추정 | https://doi.org/10.1287/trsc.2023.0068 |
| 예측 정확도 대신 snapshot 비용 regret를 평가하고 예측 신뢰 게이트를 독립 검증 | https://doi.org/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v201/kevi23a.html ; https://proceedings.mlr.press/v267/daneshvaramoli25a.html |
| 수요 drift 감지와 실제 기존 정책 fallback, 조작된 우선도에 대한 시험 | https://doi.org/10.1287/moor.2023.0250 ; https://proceedings.mlr.press/v235/zhang24ba.html ; https://proceedings.neurips.cc/paper_files/paper/2025/hash/84a0b7b706a4783f00762baad845fad9-Abstract-Conference.html |
| 공개 component artifact로 검증하되 데이터·solver 권한과 OEM 외적 타당성은 별도 관리 | https://github.com/seanrsinclair/Online-Resource-Allocation ; https://github.com/uw-mad-dash/shockwave ; https://github.com/zach401/acnportal ; https://ev.caltech.edu/register ; https://github.com/khalil-research/PyEPO |
