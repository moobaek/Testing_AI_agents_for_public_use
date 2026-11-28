---
id: X001-webgpt-critic
question_id: X001
domain: dispatch-loading
source: webgpt-critic
title: 다단계 코플로 배차
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #1 — 다음 키트 하나가 아니라 선행 생산과 후속 배송 전체의 완료 장벽을 배차 우선순위로 삼을 가치가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X001 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X001 반증 보고서 — 의존 코플로의 보장 붕괴, 비선점 운송의 반례, 상류 기아

조사일: 2026-11-28. 대상: TAKT 지역 제조 물류, 5종 필수 투입 배치, 상류 생산과 운송. 이 보고서는 일반 조사와 별개의 **비판적 검토**다. Deep Research 미사용. 기존 보고서 webgpt.md를 GitHub 플러그인으로 열어 확인했다(blob 0ef8f9462dcffbcc588fb842fac2557d913c4abc). 이미 정리된 논문·기초 개념을 반복하기보다 새로운 반례, 검증 실패, 경계 조건, 평가 설계에 집중한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md .

## 0. 판정 요약

**의존 DAG는 정보 표현으로는 유용하지만, 배차 우선순위로는 채택 보류. “DAG를 알면 더 많은 주문을 완료한다”는 무조건적 명제는 아래 합성 반례에서 거짓이다.** 기존 29대 실판에 대한 효과는 아직 판정할 수 없다. 현재 확인한 가장 강한 반대 증거는 세 종류다.

1. 네트워크 자체에서도 여러 근사 보장에 오류가 발견되었다. 이종 포트 자원을 단일 병목량으로 축약하고 그 하한을 동시에 달성할 수 있다고 가정하면 잘못된 증명이 된다. (Ahmadi et al., 2020, Algorithmica, Appendix C; Shafiee & Ghaderi, 2018, IEEE/ACM ToN, Appendix Example 3.) https://sabaahmadi.github.io/files/coflow.pdf ; https://www.ee.columbia.edu/~jghaderi/coflowToN.pdf .
2. LAS가 실제 병목 흐름을 찾아낸다는 가정은 경험적으로도 불충분하다. 후속 Fai 연구는 Aalo의 비병목 대역폭 낭비를 지적했다. 이 개선은 대역폭을 다시 배분할 수 있어서 가능하다. 이미 출발한 트럭의 시간을 되찾을 수 없는 상황에 동일한 개선율을 적용할 수 없다. (Liu et al., 2023, IEEE TCC.) https://doi.org/10.1109/TCC.2021.3128360 .
3. 프로젝트 자체에서 기존 kit 정책은 닫힌 작지가 늘었는데 상류 하차가 줄고 새 막힘이 생겼다. 모드 2도 후속 배차 및 도크 시각을 알 수 없어 거의 항상 폴백했다. DAG가 이 제약을 제거한다고 입증된 것은 아니다. 내부 잠정 자료: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

| 검증 대상 | 현재 판정 |
|---|---|
| 5종 AND 배리어의 필요성 | 물리적 BOM의 전제. DAG 배차의 우수성을 의미하지 않음 |
| CP 우선의 보편적 우월성 | 반증됨(§6 N) |
| DAG가 상류 외부 수요를 자동 보호 | 반증됨(§6 M) |
| 생산과 운송 중첩으로 이득이 나는 조건 | 합성 양성 대조군에서 확인(§6 P) |
| 전체 완료 수의 개선이 평균 지연도 개선 | 보장 없음; §6 P/Z 및 목적식 반례 |
| 29대 Leipzig 실제 paired replay | not found / 미실행. 엔진 gitlink의 원본 미확보 |
| 데이터센터 연구의 실차 재현, 공개 독립적 실패 실험 | not found. 논문의 수학적 반례와 저자 보고의 한계는 확인 |

증거 표기: [확립] 해당 모형에서 증명된 명제 또는 논리 반례; [저자 보고] 논문 저자 평가(독립 재현 아님); [내부] 프로젝트 잠정 자료; [실무] 실행 규칙 및 물리 검증; [제안/합성] 이 보고서의 설계와 직접 계산; [논쟁/미확인] 상충하는 적용 판단 또는 not found. 독립 재현의 부재는 원 논문이 틀렸다는 증거가 아니며, 성공적인 데이터센터 결과도 자동차 운영의 증거는 아니다.

## 1. 기존 조사에 추가되는 반대 문헌

### 1.1 실제로 실패한 근사 보장

[확립] Mehrnoosh Shafiee, Javad Ghaderi (2018), An Improved Bound for Minimizing the Total Weighted Completion Time of Coflows in Datacenters, IEEE/ACM Transactions on Networking 26(4), 1674–1687, Appendix Example 3. 3×3 네트워크에서 두 코플로의 순서를 정한 후 첫 코플로를 자신의 병목 하한인 2에 완료하면 두 번째 코플로의 완료는 4가 된다. 전체 합산 포트 부하 하한은 3이지만 이를 둘의 완료시각으로 동시에 실현하지 못한다. 논문의 부록은 기존 2-approximation 증명이 이러한 실현 가능성을 가정한 점을 지적한다. 출처: https://doi.org/10.1109/TNET.2018.2845852 ; https://www.ee.columbia.edu/~jghaderi/coflowToN.pdf .

[확립] Saba Ahmadi, Samir Khuller, Manish Purohit, Sheng Yang (2020), On Scheduling Coflows, Algorithmica 82(12), 3604–3629 (예비판 IPCO 2017), Appendix B/C. 두 가지 별도의 오류를 보인다. 첫째, release time이 0과 100인 예에서 데이터량만으로 잡은 종료 추정은 공개 전 작업을 처리할 수 있다는 잘못된 가정을 포함한다. 둘째, 두 coflow의 최대 포트 부하를 각각 1, 2, 합친 부하를 2로 두어도 완료시간 합의 최소값이 3이 아니라 4인 매칭 반례가 있다. 첫째 coflow를 1에 완료시키면 둘째는 3, 아니면 둘 다 2에 끝난다. 두 반례는 각각 공개 시점 누락과 포트 결합 무시를 공격한다. 출처: https://doi.org/10.1007/s00453-020-00741-3 ; https://sabaahmadi.github.io/files/coflow.pdf .

물류 해석(제안): 트랙터 가용시간, 트레일러 위치, 도크 예약, 공급 재고라는 서로 다른 제약을 모두 개별 하한으로 계산할 수 있어도 그 하한들의 조합이 실행 가능할 필요는 없다. 예를 들어 각 도크가 개별적으로 비어 있어도 그 도크에 갈 수 있는 같은 트랙터 하나를 동시에 두 투어에 배정하면 두 하한 모두 불가능하다. 이 경우 하한이 순위의 참고자료일 수는 있으나 확정 ETA 또는 배차 실행 계획은 아니다.

[확립] Lars Rohwedder, Leander Schnaars (2025), 3.415-Approximation for Coflow Scheduling via Iterated Rounding, ICALP 2025, LIPIcs 334, article 128. 서론에서 과거 (2+ε) 근사 주장 중 오류가 확인된 것을 명시한다. 해당 논문의 정리 1/2는 공개시점 없는 경우 140/41(<3.415), 일반 공개시점이 있는 경우 4.36의 근사비를 얻는다. 정리 3의 2+ε는 목적값이 가중치 합에 비해 충분히 큰 점근 조건을 요구한다. 개별 시간 슬롯마다 이분 그래프 매칭을 선택하는 문제이므로 이 정리조차 장시간 연속 차량 점유·라우팅 문제에 적용되지 않는다. 출처: https://doi.org/10.4230/LIPIcs.ICALP.2025.128 ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol334-icalp2025/html/LIPIcs.ICALP.2025.128/LIPIcs.ICALP.2025.128.html .

근사비의 정의는 minimization에서 F_alg ≤ α F_opt (동일 인스턴스, 동일 제약, 동일 목적함수). 이것은 기준 정책보다 α배 개선한다는 뜻도 아니고 OTIF 하한도 아니다. 예를 들어 α=4는 최악 보장이지 평균 개선율 75%가 아니다. 더 최신의 모든 정리와 독립 검증 상태를 망라한 순위표는 not found; 여기서는 위 논문들의 특정 정리와 오류 사례만 사용한다.

### 1.2 LAS의 반대 증거: 병목을 모르는데 전체 서비스만 세면?

[저자 보고] Libin Liu, Chengxi Gao, Peng Wang, Hongming Huang, Jiamin Li, Hong Xu, Wei Zhang (2023; online 2021), Bottleneck-Aware Non-Clairvoyant Coflow Scheduling with Fai, IEEE Transactions on Cloud Computing 11(1), 1011–1025. Aalo식 LAS는 이미 전송한 총량에 근거하므로 같은 coflow 안의 비병목 흐름에 불필요한 자원을 줄 수 있다는 비판을 제시한다. Fai는 관측 속도와 전송량을 함께 사용해 병목을 추정하고 비병목의 속도를 낮춰 회수한 대역폭을 재배분한다. 40-node testbed에서 Aalo 대비 평균 CCT 1.73배, P95 3.43배 속도 개선을 보고한다. 그러나 완전 정보 Varys 대비 비교에서는 평균 11%, P95 12.5% 열세도 보고한다(논문 §5 도입). 주기 조정 실험에서는 동기화 간격이 100초를 넘으면 세 방식의 성능 차이가 거의 사라진다고 보고한다(Fig.8b). CPU 오버헤드는 Aalo daemon 대비 약 1%라고 보고한다(동일 1GbE 실험). 수치는 논문별 실험 분모 및 조건에만 해당한다. 출처: https://doi.org/10.1109/TCC.2021.3128360 ; https://libinliu0189.github.io/papers/libin-tcc21.pdf ; https://research.cuhk.edu.hk/en/publications/bottleneck-aware-non-clairvoyant-coflow-scheduling-with-fai-2/ .

[제안] 이것은 PAS/LAS에 대한 직접 비판이다. 운송에서는 이미 수행한 100 truck-tick 중 공차, 휴식, 도크대기, 실제 운송을 구분해야 한다. 작업량이 아니라 도크대기로 큰 LAS가 된 작업을 더 뒤로 미루면 오류가 자기강화된다. 네트워크의 10ms 대역폭 제어 주기를 TAKT 30초 틱에 대응시키는 것도 부적절하다. 정책 재결정 간격은 실차 자원 해제 사건에 의해 제한된다. 진행 중에 재정렬하더라도 이미 출발한 투어는 취소·분할하지 않는다.

### 1.3 공정성은 저절로 얻어지지 않는다

[확립/저자 보고] Francesco De Pellegrini, Vaibhav Kumar Gupta, Rachid El Azouzi, Serigne Gueye, Cedric Richier, Jeremie Leguay (2024), Fair Coflow Scheduling via Controlled Slowdown, IEEE Transactions on Parallel and Distributed Systems 35(12), 2347–2360. 평균 CCT의 최소화와 공정성은 다른 목표다. 고정 최저 속도 할당도 coflow의 서로 다른 충돌 구조를 충분히 반영하지 못할 수 있다. 논문은 isolation 대비 slowdown의 한계를 설정하고 CoFair의 해당 제약 모형에서 4-approximation을 제시한다. 이 연구는 일률적 rate floor만 설정하면 문제가 끝난다는 주장에 반대한다. DOI: https://doi.org/10.1109/TPDS.2024.3446188 ; 저자 원고: https://orbilu.uni.lu/bitstream/10993/53131/1/IEEE%20TPDS.pdf .

[제안] 각 공개 작업 j의 독립 실행 하한 L_j>0[틱], 지평 H, release r_j, 완료 C_j에 대해 진단용 slowdown을 SD_j=(C_j-r_j)/L_j로 정의한다. 미결은 SD_j ≥ (H-r_j)/L_j로 하한만 보고한다. L_j가 실제 독립 실행 시간이 아니라 낙관 하한이면 이 수치는 slowdown의 상향 편향 가능성이 있으며 공정성 보장은 아니다. 현재 판의 외부 상류 수요·새 막힘 검사를 없애고 slowdown 하나로 바꾸지 않는다. 실판 적정 임계값: not found.

### 1.4 오히려 더 가까운 제조 문헌

[확립] Yingdong Lu, Jing-Sheng Song, Yao Zhao (2010), No-Holdback Allocation Rules for Continuous-Time Assemble-to-Order Systems, Operations Research 58(3), 691–705. 공통 부품을 도착 순서로 수요에 묶어 두는 FCFS와 즉시 완성 가능한 주문에만 부품을 할당하는 NHB를 비교한다. 특정 비용·제품 구조 및 독립 base-stock 보충 정책에서 NHB 우월성을 보이지만, 모든 제품 구조와 비용에 동일 결론을 주장하지 않는다. https://doi.org/10.1287/opre.1090.0785 .

[확립] Jim (Junmin) Shi, Yao Zhao (2014), Component commonality under no-holdback allocation rules, Operations Research Letters 42(6–7), 409–413. 해당 모형에서 공통화 정도가 높아지면 총 backorder와 재고는 표본경로상 줄어도 비용 대칭 조건이 없으면 평균 비용은 감소하지 않을 수 있다. https://doi.org/10.1016/j.orl.2014.06.001 .

[제안] 동일 상류 부품을 A와 B에 연결했다고 해서 선행 투어의 가치를 A+B로 무조건 합산할 수 없다. 기존 소비 순서·외부 수요·수량 배분이 정해져 있으면 그 범위 내에서만 연결하고, 예약 정책을 바꾼다면 별도 실험으로 분리한다. ATO 결과를 실제 트럭의 내생적 리드타임에 대한 보장으로 쓰지 않는다. 위 논문은 재고 할당에 대한 반대 근거이지 신규 DAG 배차의 실판 성과가 아니다.

## 2. 시작 링크 재검증과 주장 범위

| 시작 자료, 저자·연도·학술지 | 확인 내용 및 반대 해석 |
|---|---|
| Wenxin Li, Sheng Chen, Keqiu Li, Heng Qi, Renhai Xu, Song Zhang (2022), IEEE TCC 10(4), 2564–2579. Parrot. https://repository.hkust.edu.hk/ir/Record/1783.1-109354 ; https://doi.org/10.1109/TCC.2020.3040312 | 기관 직접 열기 timeout, 검색 색인 및 대체 기관 페이지, 저자 PDF와 첫 페이지 이미지 확인. 총 JCT 최대 58.4% 감소(Aalo 비교)는 저자 보고다. 반복 DML의 크기·진행 상관과 가변 대역폭에 기대며, LPCAS는 실제 잔량을 직접 관측하지 않는다. 저자 PDF: https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; https://researchportal.hkust.edu.hk/en/publications/efficient-online-scheduling-for-coflow-aware-machine-learning-clu/ |
| Xin Wang, Hong Shen (2023), Future Generation Computer Systems 146, 195–206. https://www.sciencedirect.com/science/article/abs/pii/S0167739X23001541 ; https://doi.org/10.1016/j.future.2023.04.020 | 직접 열기 403이지만 출판사 색인에서 서론·초록 확인. 이 논문은 DeepWeave의 O(dn) 규모 정책망이 훈련에 불리하고 온라인 다중 작업을 제대로 동시에 처리하지 못한다고 비판한다. O(d) 규모로 줄인 것은 정책망 크기, 전체 계산시간 아님. 평균 가중 JCT 최대 33.88% 개선은 Facebook trace 실험에 한정. 전체 상세 시간표, 실험 seed와 모델 가중치: not found. |
| Shouxi Luo, Pingzhi Fan, Huanlai Xing, Hongfang Yu (2023; online 2022), IEEE/ACM ToN 31(1), 178–191. POCO. https://ieeexplore.ieee.org/abstract/document/9826834 ; https://doi.org/10.1109/TNET.2022.3187821 | IEEE 직접 열기 418, 저자 PDF 텍스트 확인. 일부 손실을 허용하는 데이터처리 시스템에서 납기와 완전성을 교환한다. 5종 필수 조립에는 전제 자체가 성립하지 않는다. 4/5 도착을 성공이라고 세면 수요 및 제품 계약 변경이다. https://shouxi.name/publications/ton22-poco.pdf |

기존 보고서에 나온 MCS의 LP 전처리, Varys, Aalo, G-DM 등의 주요 성과를 새 독립 증거인 것처럼 다시 세지 않는다. 특히 Tian, Tian, Dai, Wang (2018), IEEE INFOCOM, MCS 저자 평가의 Aalo 약 0.08초 집중과 MCS 평균 약 2초는 비교 대상을 바꾸면 런타임 순위가 뒤집힌다는 경고로만 이용한다. 기존 문서의 확인 경로: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md ; 원문 https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf . 이 항목은 이번 조사에서 상세 런타임 표를 독립적으로 다시 측정한 것이 아니다.

## 3. 정의에 숨어 있는 실패 조건 및 수정 수식

### 3.1 온라인 DAG와 수량 배리어

[제안] 시각 t[틱]의 관측 정보 집합 F_t는 r_j≤t인 공개 작지, 실제 재고 I_pi(t), 기존 예약 R_pi(t), 이미 확정된 배송 목록 A_commit(t), 현재 차량/도크/생산 상태다. r_j는 작업 j 공개 틱, p는 위치, i는 품목, a_ji는 배치 소요량[품목단위], q_h는 확정 배송 수량[품목단위], ETA_h는 관측 입고 예정 틱이다.

$$
g_{ji}(s|t)=\left[a_{ji}-\left(I_{pi}(t)-R_{pi}(t)+\sum_{h\in A^{commit}_{pi}(t)}q_h\,1(\widehat{ETA}_h\le s)-D^{released}_{pi}(t,s)\right)\right]_+ .
$$

D_released는 이미 공개된 소비 중 예약과 중복되지 않는 수량이다. s≥t, [x]_+=max(0,x). 이 식은 조건부 결손이다. 미래 생산과 배송이 확정됐다는 뜻이 아니며 실제 소비 전에 다시 검사한다. 5종 집합 K_j에서 재고가 이미 충분한 것은 운송 요구 0으로 처리할 뿐, 필수 품목 수를 줄이지 않는다.

실제 재고 보존: 모든 배송 h의 수량 배분 x_hji≥0에 대해 Σ_ji x_hji≤q_h. stock 배분도 실제 가용량을 넘지 않는다. 다음과 같은 완료 배리어를 정의한다.

$$
B_j(t)=1\{\text{다섯 품목 모두 실제 가용량}\ge a_{ji}\},\quad
S_j=\inf\{t\ge r_j:B_j(t)=1,\ machine_j(t)=free\}.
$$

실제 생산 완료 C_j는 엔진의 작업 종료 이벤트에서 읽는다. 단일 비중단 공정 예에서는 S_j+p_j이고 p_j[틱]는 공정시간이다. 각 배송의 완료 C_f는 실제 하차 시각이며 운송 coflow c의 완료 C_c=max_{f∈c} C_f (선점·부분 완료 허용 여부는 별도). 재고 배리어는 다른 작업 소비로 다시 거짓이 될 수 있으므로 단순히 역사적 품목 도착의 max를 사용해서는 안 된다. 수량을 논리 배분한 경우에만 해당 배치에 대해 단조성을 검토한다. 기존 엔진의 단일 품목별 stock에는 로트 정체성이 없다는 내부 조건: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

DAG는 작업 인스턴스 기준으로 R(원재료 배송) → U(상류 생산) → F(생산된 부품 배송) → A(조립)의 실제 선행을 나타낸다. 상류 생산 도중 일부 배치가 먼저 출하 가능한데 전체 상류 작지가 끝나야 배송된다는 큰 AND 배리어를 넣으면 정상적인 생산 파이프라인을 막는다. 반대 방향으로, 상류 미완료 수량을 재고로 인정하면 존재하지 않는 화물을 배차한다. 따라서 같은 공장 간 간선도 배치·수량·실제 공정 가능성으로 구분하고, 미확정 후속 투어의 도착은 unknown으로 둔다.

출발 전 검증: (i) 미공개 작지의 삭제·추가가 t 이전의 점수를 바꾸지 않아야 한다. (ii) 기존 stock에 포함된 도착을 ETA 목록에서도 더하는 중복 금지. (iii) 후보 간 동일 화물과 동일 트레일러를 두 번 쓰지 않는다. (iv) 그래프 순환이나 불확실한 조상 노드는 점수 산출 실패 원인으로 기록한다. (v) 정책 평가 시 미래 seed·실제 이후 이벤트 열람을 금지한다. 동기: https://sabaahmadi.github.io/files/coflow.pdf ; https://doi.org/10.1287/opre.1090.0785 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

### 3.2 잔여 트럭시간의 잘못된 축약

각 투어 b의 자원별 점유 h_b^k[resource-tick]를 트랙터, 트레일러, 운전자, 도크 각각에 기록한다. k는 자원 유형 또는 실제 ID. 예컨대 부착된 트레일러와 트랙터의 점유가 중복되는 것은 정상이나 둘을 더해서 트럭 하나의 점유시간으로 세는 것은 잘못이다. h_trac = 공차+주행+하차+대기+휴게+기존 복귀 중 실제 해당 트랙터가 점유된 상호 배타 구간의 합이다. 결합·분리 상태는 원 엔진만 결정한다.

현재 공개 요구를 덮을 수 있는 후보 B_t에 대해 이진 변수 y_b∈{0,1}, 후보별 배분 수량 u_bji, 잔여 필요량 g_ji로 둔다. 모델이 완전한 후보 집합과 중복 방지 제약을 갖는다는 조건에서 다음은 자원 k별 완화된 작업량 하한이다.

$$
W_{jk}=\min_y\sum_{b\in B_t}h_b^k y_b,\quad \sum_b u_{bji} y_b\ge g_{ji}\ \forall i .
$$

자원 k의 동시 가용 대수 m_k>0이면 W_jk/m_k[틱]는 낙관 하한. m_k=0을 0틱으로 치환하지 않는다. 미공개 요구, 불완전 후보 생성기, 제약 없는 중복 물량을 섞으면 하한이라는 명칭도 재검증해야 한다. 자원별 W의 최소화를 각각 독립으로 수행한 해는 서로 다를 수 있다. 모든 하한을 동시에 달성 가능한 일정으로 해석하면 §1.1과 같은 오류가 난다.

[확립, 네트워크] d_ij[byte]와 송신/수신 포트 속도 c_i,c'_j[byte/s]가 주어진 경우 유체적 병목 하한 L_net=max(max_iΣ_j d_ij/c_i, max_jΣ_i d_ij/c'_j)[s]이다. https://www.ee.columbia.edu/~jghaderi/coflowToN.pdf . 트럭의 정수 투어에서는 특정 시간 구간에 자원별 이진 점유 합이 용량을 넘지 않아야 한다.

$$
\sum_b z_{bk}(u)\le m_k(u)\quad \forall k,u;\qquad
z_{bk}(u)=1\{b\text{가 }u\text{에 }k\text{를 점유}\}.
$$

운전자 운전·휴게 법규, 트레일러 적재 용량·축중·하역 순서·품목 적합성 및 재고 공개가 모두 맞아야 후보에 넣는다. 분수 y=0.5는 두 트럭 투어를 반씩 실행한다는 의미가 아니다. 또한 비선점 트럭도 배송량은 계약상 허용되는 단위로 여러 투어에 나뉠 수 있으므로 화물 분할 가능성과 차량 점유 선점 가능성을 혼동하지 않는다.

### 3.3 정차별 재검사 — 출발 때 합법이 끝까지 합법이라는 가정의 반례

[저자 보고] Hanne Pollaris, Kris Braekers, An Caris, Gerrit K. Janssens, Sabine Limbourg (2016), Capacitated vehicle routing problem with sequence-based pallet loading and axle weight constraints, EURO Journal on Transportation and Logistics 5(2), 231–255. §2의 예에서 총 화물량은 차량 최대 적재량 32.2t 이하인데도 첫 정차 하차 뒤 coupling 하중이 제한 11.6t를 18% 초과한다. 정차 3/4 순서를 교환해 거리 12.8→14(약 9% 증가)인 해에서 해당 축중 위반이 제거된다. 이는 그 논문의 특정 차량·배치 예이지 Leipzig 법정 한계나 실차 수치가 아니다. §5.2는 15고객 32문제 중 29, 20고객 32문제 중 22만 축중 제약을 포함한 모형이 2시간 내 해를 얻었고 25고객에서는 두 모형 모두 2시간 내 해 미확보라고 보고한다. 해를 못 찾는 것과 infeasible 증명을 구분해야 한다. https://doi.org/10.1007/s13676-014-0064-2 ; https://orbi.uliege.be/handle/2268/172904 ; https://orbi.uliege.be/bitstream/2268/172904/1/Pollaris%20et%20al%202014.pdf?locale=en .

[제안, 정역학 검산] 단순 반트레일러를 coupling x=0과 뒤축군 x=L[m]인 두 지점에서 지지한다고 가정하자. 트레일러 자체 질량 m_T, 중심 x_T, 남은 개별 화물 ℓ의 질량 m_ℓ[kg], 중심 x_ℓ[m]이면 등가 질량 반력(힘은 g를 곱한 N)은

$$
M_{rear}=(m_T x_T+\sum_\ell m_\ell x_\ell)/L,\quad
M_{king}=m_T+\sum_\ell m_\ell-M_{rear}.
$$

트랙터 자체의 앞/뒤축 반력에 coupling 하중 M_king을 결합 위치의 레버암에 따라 추가한다. 예컨대 트랙터 휠베이스 L_v, 앞축에서 coupling까지 거리 x_k인 경우 추가 뒤축 질량은 M_king x_k/L_v, 앞축 추가분은 M_king(1-x_k/L_v)이다. 실제 다축 분배, 동적 안정, 최소 조향축 하중, 장착 구조는 이 단순식으로 보장되지 않는다. 출처(유사 모델의 축중 분리 원리): https://doi.org/10.1007/s13676-014-0064-2 .

검산용 가상 수치: L=8m, m_T=6000kg, x_T=4m, 화물 A 6000kg x=1m, B 6000kg x=9m (뒤축보다 1m 뒤에 적재 가능한 가상 길이). 출발 시 M_rear=(24000+6000+54000)/8=10500kg, M_king=7500kg. B를 내리면 M_rear=(24000+6000)/8=3750kg, M_king=8250kg. 가상 coupling 허용 8000kg이면 총질량은 줄어도 위반이 발생한다. 수치는 본 보고서의 독자적 단순 정역학 사례이며 실제 차량 형상·법정 한계가 아니다.

모든 정차 s에 대해서:

$$
q_{\ell,s+1}=q_{\ell,s}+pickup_{\ell,s}-drop_{\ell,s}\ge0,\quad
a_{s+1}\ge d_s+\tau_{s,s+1},\quad d_s\ge a_s+service_s
$$

여기서 q는 품목 수량, a/d는 도착/출발 틱, τ는 이동 틱, service는 실제 서비스·대기·필요 휴게를 포함하는 점유 틱. pickup은 재고·공개시점 이전 불가, drop은 차량 탑재 및 실제 인도 가능한 상태에서만 허용한다. 각 적재 변화 전후에 하중/부피/하역 접근성/시간창을 재검사한다. 기존 법규 검사와 합법 조건을 그대로 사용한다. EU 원문: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A31996L0053 . 엔진의 실제 축·트레일러 제약 구현의 완전성은 not found이며 새 규칙으로 묵시 변경하지 않는다.

## 4. 점수의 도출과 실패 조건

### 4.1 가중 완료시간과 장부는 동치가 아니다

가중 coflow 흐름시간 F_c=Σ_c w_c(C_c-r_c), 작업 흐름시간 F_j=Σ_j w_j(C_j-r_j), 단위 가중틱, w≥0 무차원. 가중평균 분모는 Σw>0. 완료만 집계하는 대신 고정 공개 cohort J_H에 대한 제한 흐름시간을 다음 진단으로 기록한다.

$$
F_H=\sum_{j\in J_H}w_j[\min(C_j,H)-r_j],\qquad
N_H=\sum_{j\in J_H}1(C_j\le H).
$$

미결 C_j=+∞ 처리. F_H는 실제 전체 JCT가 아니라 지평까지 관측한 하한(제한 평균을 원하면 Σw로 나눔)이다. 정책별 완료된 작업만 평균 내면 어려운 작지를 남기는 정책에 유리한 선택 편향이 생긴다. 간단 반례: 공개 0인 A,B에서 완료시각 (1, 미결)과 (2,3), H=5라면 완료자 평균 1 vs 2.5지만 완료수 1 vs 2, 제한 합 6 vs 5로 판정이 역전된다. 수치: 자체 계산.

기존 장부는 L_close=Σ_{C_j≤H} c_j Q_j [C_j-d_j]_+이며 c_j[비용/수량/틱], Q_j[수량], d_j[납기 틱]. 미결을 0으로 기록한다. 기존 정지 비용 Σ_pt k_p1(수요가 있고 재료 부족으로 착수 불가)에서 k_p[비용/plant-tick], 나머지 임금·연료·감가·재고 비용은 기존 그대로 둔다. 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

진단용 대안(독립된 출력 열, 비용 판정 교체 금지):

$$
L_{accrued}=\sum_{j:r_j\le H}c_j Q_j[\min(C_j,H)-d_j]_+ .
$$

예: c=Q=1, 납기 2, H=5, 시각 4에 닫으면 L_close=2, L_accrued=2. 계속 미결이면 L_close=0, L_accrued=3. 따라서 지각 비용 감소가 더 나은 서비스라는 뜻이 아니다. 원 장부의 수정은 별도 실험이며 이번 비교에서 원 장부를 유지한다. 위 계산은 §0 내부 문제의 반례다.

### 4.2 비선점 투어의 WSPT/CP

모든 작업이 지금 준비되고 하나의 동일 자원에서 연속 실행되며 작업 j의 처리시간 p_j>0[틱] 및 w_j>0가 고정된 특수한 경우, i→j와 j→i에서

$$
F_{ij}-F_{ji}=w_jp_i-w_ip_j.
$$

즉 p_i/w_i≤p_j/w_j이면 i 먼저가 유리하다. 이는 Smith (1956), Naval Research Logistics Quarterly 3(1–2), 59–66의 조건과 부합한다. https://doi.org/10.1002/nav.3800030106 . 실제 coflow의 W_j는 여러 자원과 선후행을 공유하는 작업량이므로 p_j와 같지 않다. W_j/w_j 작은 순서도 휴리스틱일 뿐이다.

CP 정의(제안): DAG의 남은 노드 v의 추정 소요 d_v≥0[틱], 후행 집합 succ(v)에 대하여 T_v=d_v+max_{u∈succ(v)}T_u, 종단은 T_v=d_v. d_v는 현재 알려진 공정·합법 최소 이동·확정 도착을 사용하되 미확정 미래 도크시각은 따로 표시. w_j T_v를 크게 하는 선행 투어 우선은 긴 chain을 보호하나 짧은 다른 주문을 지연시킨다. 반대로 w_j/W_j 큰 작업만 택하면 준비가 늦는 장기 상류 chain이 영구적으로 밀릴 수 있다. 두 점수의 장단점은 §6처럼 같은 공개 수요와 동일 후보 집합에서 반증한다.

실제 비선점에서 미래 공개가 없는 경우에도 work-conserving이 모든 목표에 최선은 아니다. 가상 단일 트랙터에서 A의 긴 투어 10틱이 현재 가능하고 B의 1틱 배송은 이미 진행 중인 상류 공정 때문에 t=1에 공개 가능한 상태가 된다. A부터 시작하면 C_A=10,C_B=11 합21, 한 틱 기다려 B부터 하면 C_B=2,C_A=12 합14. 이 반례에서 B의 release는 관측된 생산 상태에서 미리 알려져 있다. 알려지지 않은 미래 주문을 미리 기다리는 것은 허용하지 않는다. 의도적 대기 정책 도입은 현재 work-conserving 배차 변경이므로 별도 팔로만 시험한다.

### 4.3 LAS/PAS의 도출과 잘못된 분모

Li et al. Parrot §5.1의 원 PAS는 A_j=S_j/Z_j, S_j=전송된 bytes, Z_j=완료 coflow 수; 작은 A_j를 SRPT 후보로 삼는다. 저자 스스로 실제 잔여시간을 직접 반영하지 않을 수 있다고 명시하고 DML heavy-tail 특성을 근거로 든다. https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf .

물류에서는 별도 휴리스틱을 정의해야 한다. 예를 들어 A^truck_j=Σ_b h^tractor_b f_bj [truck-tick], f_bj∈[0,1]는 해당 투어의 작업 귀속 비율이고 Σ_j f_bj≤1. LAS는 작은 A^truck_j 우선, PAS-like는 A^truck_j/max(1,Z_j) 작은 순서. Z_j는 실제 완료된 동등한 수준의 배리어 수이다. max(1,Z_j)는 이번 보고서가 제안하는 0분모 규칙이지 원 논문과 동일한 알고리즘이 아니다. 분모 0을 별도 상태로 유지하고 FIFO tie-break를 두는 팔과 비교할 수 있다. 트레일러/도크 점유 지표는 별도 기록한다.

반례: A가 상류 원료까지 1틱 사용했지만 남은 생산 및 배송 100틱, B가 지금까지 20틱 사용하고 잔여 배송 1틱이라면 LAS는 A 우선, 실제 SRPT는 B 우선이다. Z_A=1,Z_B=1이라면 PAS-like도 동일 오판. 반대로 A의 잔량 1틱, B 100틱인 경우 LAS가 맞는다. 같은 관측된 서비스라도 가능한 잔량 분포가 다르면 우선순위가 반대다. 5종 코플로를 5개 대신 1개 노드로 묶기만 해도 Z가 달라진다. 분모의 granularity를 고정하지 않고 PAS 성과를 비교할 수 없다.

기존 kit 모드 1은 다음 조립 배치에 대한 즉시 send/hold 장부 차이이며, 모드 2는 상류 후속 생산·배송 가치를 계산하려다가 미확정 ETA 때문에 폴백한다. 원 정의와 이전 결과: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md . DAG 우선순위는 이 두 정책을 임의의 단순식으로 대체하여 승리해서는 안 된다. 순수 순위 효과를 비교하려면 후보 생성·유효성 필터·동률·폴백·계산 예산을 동결한다.

## 5. 정량 결과의 재해석과 공개 재현성

### 5.1 비교 가능한 수치와 비교 불가능한 수치

| 연구·실험 | 저자 보고의 긍정 수치 | 반대/한계 및 정확한 의미 |
|---|---|---|
| Fai, Liu et al. 2023, IEEE TCC | Aalo 대비 40-node 평균/P95 CCT speedup 1.73/3.43 | 완전정보 Varys 대비 열세와 느린 동기화에서 이득 소실; 1% CPU overhead는 daemon CPU 비교, 물류 wall-clock 아님. https://libinliu0189.github.io/papers/libin-tcc21.pdf |
| Sincronia, Saksham Agarwal, Shijin Rajakrishnan, Akshay Narayan, Rachit Agarwal, David Shmoys, Amin Vahdat 2018, ACM SIGCOMM | 16서버 testbed 및 시뮬레이션에서 일부 비교 최대 8배; 적절한 coflow 순서에서 4배 근사 보장 | 패킷 우선순위를 지원하는 transport layer와 가변 rate에 의존. 4배 근사 ≠ 4배 개선. 실제 트럭 분할·재할당 불가. 동일 29대 wall-clock: not found. https://doi.org/10.1145/3230543.3230569 ; https://www.cs.cornell.edu/~ragarwal/pubs/sincronia.pdf |
| CoFair, De Pellegrini et al. 2024, IEEE TPDS | slowdown 제약하 4-approximation | 평균과 공정성은 trade-off; 제약을 만족할 수 있는지 먼저 검사한다. 제조별 독립 공정성 수치: not found. https://doi.org/10.1109/TPDS.2024.3446188 |
| Parrot, Li et al. 2022, IEEE TCC | 총 JCT 최대 58.4% 감소 vs Aalo | 원문에서 서비스량/완료 coflow 수로 잔량을 추론하며 동적 대역폭 할당을 한다. 29대에서 수치 재현: not found. https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf |
| Wang & Shen 2023, FGCS | 평균 가중 JCT 최대 33.88% 감소 | 이전 DRL의 다중 작업 및 크기 문제에 대한 저자 평가. 정책망 parameter 규모 개선 ≠ feature 생성, attention, 후보 검사, 실제 운송 실행 비용 개선. 절대 추론/학습 wall-clock: not found. https://www.sciencedirect.com/science/article/abs/pii/S0167739X23001541 |
| Ruijiu Mao, Vaneet Aggarwal 2021, IEEE Transactions on Network and Service Management 18(2), 2377–2387, NPSCS | 비선점 확률 coflow의 time-indexed LP 근사 이론 | 제목에 비선점이 있어도 랜덤 크기 병렬 전송/서버 문제이며 차량 경로·위치·도크·운전 법규를 포함한 증명은 not found. 출판본 상세 본문 및 실측: not found; 2018 저자 preprint는 Mung Chiang 공동저자 및 다른 수식의 이전 버전으로 구분. https://doi.org/10.1109/TNSM.2021.3051657 ; https://arxiv.org/abs/1802.03700 |
| Pollaris et al. 2016, EURO JTL | 축중·순서 검증으로 불가능 해 제거 가능 | 계산시간도 늘며 25 고객은 양쪽 모형 모두 시간 제한 내 해 없음. 스케줄러가 빠르다는 것과 적재 가능한 해를 내는 것은 별개. https://orbi.uliege.be/handle/2268/172904 |

정의: speedup=기준 완료시간/새 완료시간; 감소율=100(기준-신규)/기준[%]; runtime speedup은 동일 하드웨어, 입력, 종료조건, timeout 처리하에 wall-clock 시간의 비율이다. 네트워크 CCT speedup을 물류 runtime으로 기록하지 않는다. 위 숫자의 집계(평균, P95, 최대, 근사비)는 서로 다른 분모라서 산술평균을 내지 않는다.

### 5.2 공개 trace와 구현의 재현 위험

| 자료 | 확인한 용도/문제 | 재현 판정 |
|---|---|---|
| https://github.com/sincronia-coflow/implementation | 추가 발견된 비학습 실제 구현. 중앙 scheduler, client shim, app, TCP/DiffServ 우선순위. | README 확인. 빌드·권리·실행 독립검증 not found. 트럭 엔진 아님. |
| https://github.com/sincronia-coflow/simulator ; https://github.com/sincronia-coflow/simulator/blob/master/onlinesim/README.md | 온라인 flow simulator; README는 Gurobi 7.0.2 이상 및 설치 경로 조정을 요구한다. | 솔버 의존성/라이선스/버전이 재현에 영향을 줄 수 있다. 이 채팅에서 설치·실행하지 않음. |
| https://github.com/coflow/coflow-benchmark | 기존 조사에서 확인한 FB trace. Fai §5.1은 1시간, 526개 coflow, 150랙 원본을 사용하며 testbed에 맞게 규모를 조정했다고 명시. | 데이터센터 분포 참고만. 배송 DAG·실차·납기·정차 정보의 재현 bundle not found. https://libinliu0189.github.io/papers/libin-tcc21.pdf |
| https://github.com/coflow/coflowsim | 기존 조사에서 확인한 Java 생성기/비학습 baseline; Fai가 Coflow-320 생성에 활용. | 제조용 생성기는 별도 구현. 실제 프로그램 빌드/실행 not found. |
| https://github.com/coflow/aalo ; https://github.com/coflow/varys | LAS 계열과 size-aware baseline | 원 네트워크 구현과 물류 휴리스틱을 분리. 현재 라이선스 감사 및 결과 재현 not found. |
| https://github.com/msr-fiddle/philly-traces ; https://www.usenix.org/conference/atc19/presentation/jeon | GPU 작업 trace 및 분석(Jeon et al. 2019 USENIX ATC). | Parrot가 사용한 정확한 coflow 변환 파일과 동일하다는 검증 not found. |
| https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf | Parrot 알고리즘/수식 원문 | 저자 공식 코드, exact trace, 실험 설정 및 라이선스 bundle not found; 기존 보고서와 일치. |
| https://doi.org/10.1016/j.future.2023.04.020 | attention DRL | 공개 모델 weights, 학습 seed, split, 전체 환경 not found. |

일반 보고서의 공개 데이터/저장소 검토(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md)를 참고하되 이번에는 Sincronia 공개 구현·온라인 시뮬레이터를 추가 확인했다. trace에서 DAG를 합성하거나 스케일링하면 원 데이터와 동일한 원인 구조라는 주장을 할 수 없다. 공개 파일 존재는 실행 가능성 보장도 독립 재현도 아니다. 재현 기록에는 trace hash, generator/seed, 알고리즘 commit, solver version/license, 하드웨어, timeout, 전체 분모를 남긴다.

이번 조사에서 학술지의 독립적인 Parrot/DeepWeave replication failure 논문, 5종 제조 물류 실차 테스트에서 음성 결과를 발표한 논문, 공개된 완전 실판 DAG 운송 trace는 not found. §1의 수학적 반례와 후속 논문의 비교 열세는 실제로 찾은 반대 증거이며 이 빈칸을 대신하는 가짜 재현 결과가 아니다.

## 6. 두 단계 다섯 입력 합성 replay — 성공과 실패를 같은 규칙으로 실행

### 6.1 설계와 고정 조건

[합성/직접 실행] 기존 보고서의 예제를 복제하지 않고 외부 상류 주문 E를 추가해 반례를 설계했다. Python으로 이벤트 순서를 실제 실행했다. 이 합성 실험은 원 엔진의 kit/상류-value 구현 재생이 아니다. 단순화된 비교 대리 정책과 CP 우선만을 실행한다. 실제 Leipzig 29대의 결과와 숫자를 섞지 않는다.

- t=0에 작지 A, B, U(상류 부품 생산), E(독립 상류 외부 주문)를 공개한다. A와 B 모두 다섯 종류 중 네 종류가 각 1단위 보유되어 있으며 나머지 한 종류가 필요하다. 품목 수량은 모든 필수 투입 1단위로 가정한다.
- A 부족품은 상류 원료 배송 R → 상류 생산 U(P틱) → 생산품 배송 F → A의 1틱 조립. B 부족품은 직접 배송 B → 1틱 조립. E는 독립 상류 외부 납품 1단위 완료. U와 두 조립 설비는 독립이고 t=0 가용이며 자재만 기다린다.
- 트랙터 1대, 연결된 트레일러 1대, 모든 투어는 서로 다른 단일 정차·단일 화물. 가정한 점유시간에 이동·하역·복귀가 포함되며 하차와 자원 반환은 편의상 같은 시각. 선점 불가. 실제 축중·운전자·도크 제약은 이 toy에서 충분하다고 가정, §3.3 반례는 독립된 물리 검산. 법규 검사기를 실행한 것이 아니다.
- E/R/B/F의 동률 순서는 E,R,B,F로 고정. 시각 H에 종료한 작업 포함, H 이후 완료는 미결. 정책별 공개 입력과 H는 동일. 미래 난수 없음. 생산시간 P는 공개 공정시간이지 미래 도크/트럭의 예약이 아니다.
- K는 다음 조립 배치 즉시 완성 후보(B,F)에 1점, 그 밖에 0점인 next-kit 단순 대리. U0은 후속 F의 확정 ETA가 없으면 상류 점수를 못 내는 fallback을 K와 같게 둔 대리. 실제 mode2 폴백의 기존 순서와 같다는 주장이 아니며, K/U0 동률은 설계에서 의도한 것으로 두 정책의 실제 우열을 뜻하지 않는다.
- D는 CP가 큰 ready 투어 먼저: R+P+F+1, F+1, B+1, E. 즉 미래 F의 실제 시작은 모른 채 알려진 작업시간 하한만 쓴다. 이를 전체 coflow 최적 스케줄이라고 부르지 않는다.

입력의 모든 숫자는 설명용 임의 설정이며 네트워크/실차 문헌 수치가 아니다. 가중치 모두 1, 납기는 별도 deadline 분석의 경우 H로 두고, 지각비용률 등 원 장부의 단가를 가상으로 보정하지 않았다. 실판 점수와 비용은 not found.

### 6.2 재현 코드(실행한 축약 코드)

~~~python
from math import inf

def run(R,P,F,B,E,H,policy):
    p={'R':R,'F':F,'B':B,'E':E}
    end={}; seq=[]; t=0
    while t<H and len(end)<4:
        ready=[x for x in ('E','R','B','F') if x not in end
               and (x!='F' or ('R' in end and end['R']+P<=t))]
        if not ready:
            t=end['R']+P
            continue
        def rank(x):
            if policy=='D':
                return {'R':R+P+F+1,'F':F+1,'B':B+1,'E':E}[x]
            return int(x in ('F','B'))  # K and U0 proxy
        x=max(ready,key=rank)
        seq.append((x,t,t+p[x]))
        t+=p[x]; end[x]=t
    C={'A':end.get('F',inf)+1,'B':end.get('B',inf)+1,
       'E':end.get('E',inf),'U':end.get('R',inf)+P}
    closed={j:(c if c<=H else None) for j,c in C.items()}
    n_assembly=sum(C[j]<=H for j in ('A','B'))
    n_all=sum(c<=H for c in C.values())
    idle_AB=min(end.get('F',inf),H)+min(end.get('B',inf),H)
    idle_U=min(end.get('R',inf),H)
    wait_E=min(C['E'],H)
    clipped=sum(min(c,H) for c in C.values())
    busy=sum(min(H,b)-a for _,a,b in seq)
    return seq,closed,n_assembly,n_all,idle_AB,idle_U,wait_E,clipped,busy

cases={'N':(5,4,2,2,2,6),
       'M':(2,4,2,2,2,5),
       'P':(2,4,2,3,2,10),
       'Z':(2,4,2,3,2,15)}
for name,args in cases.items():
    for policy in ('K','U0','D'):
        print(name,policy,run(*args,policy))
~~~

R,P,F,B,E,H 모두 틱. N은 긴 비선점 선행, M은 외부 수요 기아, P는 생산 중첩 양성 대조, Z는 P의 지평 연장(서로 다른 케이스이지 정책별 지평 변경 아님). busy는 H까지 실제 트랙터 점유시간; idle_AB는 두 조립 설비 합산 plant-tick, idle_U는 상류 설비의 재료 대기 plant-tick, wait_E는 외부 주문의 지평 제한 대기 틱이며 외부 주문은 별도 생산설비를 요구하지 않으므로 idle 비용으로 합산하지 않는다. clipped는 네 작지(A,B,E,U)의 공개→완료/지평까지 총 틱, 가중치 1. C에는 확정된 진행 중 투어에서 계산한 H 이후 완료 예상도 있을 수 있으나 closed가 실제 관측만 인정한다.

### 6.3 실행 결과

| 사례·정책 | 투어 순서(시작–종료 틱; H 초과 구간은 미결) | 관측 완료 A/B/E/U | 조립 완료 /2 | 전체 완료 /4 | 조립 정지 | U 재료대기 | E 대기 | 제한 JCT 합 | 점유틱 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| N K·U0 | B0–2, E2–4, R4–9 | –/3/4/– | 1 | 2 | 8 | 6 | 4 | 19 | 6 |
| N D | R0–5, B5–7 | –/–/–/– | 0 | 0 | 12 | 5 | 6 | 24 | 6 |
| M K·U0 | B0–2, E2–4, R4–6 | –/3/4/– | 1 | 2 | 7 | 5 | 4 | 17 | 5 |
| M D | R0–2, B2–4, E4–6 | –/5/–/– | 1 | 1 | 9 | 2 | 5 | 20 | 5 |
| P K·U0 | B0–3, E3–5, R5–7 | –/4/5/– | 1 | 2 | 13 | 7 | 5 | 29 | 7 |
| P D | R0–2, B2–5, E5–7, F7–9 | 10/6/7/6 | 2 | 4 | 14 | 2 | 7 | 29 | 9 |
| Z K·U0 | B0–3, E3–5, R5–7, F11–13 | 14/4/5/11 | 2 | 4 | 16 | 7 | 5 | 34 | 9 |
| Z D | R0–2, B2–5, E5–7, F7–9 | 10/6/7/6 | 2 | 4 | 14 | 2 | 7 | 29 | 9 |

표 출처: 본 보고서 §6.2 Python 직접 실행. 외부 데이터의 성과 수치를 차용하지 않았다. 합성 H와 절대 시간은 실판을 대표하지 않는다. U0의 결과는 K와 같도록 정의된 별도 비교 대리이므로 실제 모드2 신규 검증 결과가 아니다.

**N**: 같은 6 truck-tick을 써도 D의 완료수는 2→0, 조립 정지 8→12. 상류 착수는 조금 빨라졌으나 긴 비선점 투어 때문에 지평 내 종단 주문이 줄었다. CP 최대 우선의 보편적 우월성이 반증된다.

**M**: 조립 완료 1건으로 동일하지만 E는 기존 4틱에 완료하던 것이 지평 5에 미결이다. 전체 완료 2→1, 조립 정지 +2 plant-tick, 상류 내부 원료 대기는 -3. DAG가 상류 내부를 보호하더라도 독립 상류 외부 수요로 기아를 옮길 수 있음을 보여준다.

**P**: 상류 생산과 다른 투어를 겹치면 D는 조립 완료 1→2, 전체 완료 2→4로 개선. 그러나 조립 정지 13→14, E 대기 5→7, 점유시간 7→9로 늘고 제한 JCT 합은 둘 다 29다. 동일 순위라도 지표의 승패는 다르다. 단가와 법규 검증 없는 이 toy에서 비용 우승을 선언하지 않는다. 생산 중첩이 실제로 존재할 때만 이득을 기대할 수 있다는 조건부 양성 대조다.

**Z**: 지평을 연장하면 조립과 전체 완료수는 동일해진다(완료수 개선 null case). 제한 JCT 합은 34→29로 개선하나 E는 여전히 2틱 늦어진다. A/B/E 세 종단 작업만 보면 완료시각 합은 14+4+5=23 vs 10+6+7=23으로 같다. 따라서 내부 U를 목적에 포함하는지에 따라 같은 일정의 우수성 판단도 달라진다. 실제 작업 집합을 변경해 새 방법에 유리한 목적을 사후 구성하면 안 된다.

위 반례를 더 강하게 만들려면 배송 위치·재고 공유·도크 제약을 추가하고, 모든 순위에 동일한 feasible 후보를 제공하여 작은 케이스의 실제 완전 열거 optimum과 비교한다. 이번에 수행한 것은 고정 네 케이스의 세 정책 재생이며 전 후보 순서의 전역 최적성 증명은 not found. 이는 기존 보고서의 열거와 다른 독립 toy다.

## 7. Leipzig 29대: 실제 반증을 위한 조건과 미실행 결과

### 7.1 접근 및 실행 blocker

[내부] Q108 기록을 GitHub에서 읽었다. 기존 mode1 결과(15짝): 닫힌 작지 +4.6 [2.9,6.3], 조립 재료 부족 정지 -501 [-1653,+520] (기준 36,526), 조립 산출 +11.9 [+6.9,+16.8], 정시율 +0.95%p [-0.26,+2.00], 상류 하차 163.5→108.3, 새 막힘 6/15, mode2 폴백 212/213. 괄호는 해당 기록의 bootstrap 구간이며 DAG 실측이 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

GitHub 플러그인에서 master recursive tree(truncated=false) 및 platform_all 항목을 확인했다. 해당 경로는 commit/gitlink 575435617666f31971ed5068d7a68c403b0191ef, contents API는 submodule_git_url=null을 반환한다. .gitmodules에는 Ontology_Agent_Soloution만 있고 platform_all의 주소는 없다. 연결된 저장소에서 factory_automation_mvp_web 이름 검색 결과는 0건이었다. 컨테이너 /mnt/data에는 세 프로젝트 brief만 있고 원 엔진·실행 설정·시드별 로그는 확보되지 않았다. 기존 보고서의 동일 blocker를 이번에도 확인했다. 근거: https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/git/trees/master?recursive=1 ; https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/contents/platform_all?ref=master ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/.gitmodules ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md .

| 실제 29대 재생 | B1 unchanged kit | B2 unchanged upstream-value | D 신규 DAG |
|---|---|---|---|
| seed별 로그 및 실제 실행 | not found | not found | not found |
| 완료수 및 OTIF | not found | not found | not found |
| 상류/조립 부족틱 및 외부 수요 | not found | not found | not found |
| 기존 총 장부/항목별 비용 | not found | not found | not found |
| 적재/법규/새 막힘 | not found | not found | not found |
| score runtime/p95/fallback | not found | not found | not found |

**실제 paired Leipzig replay는 수행되지 않았다.** 합성 결과를 실판에 채워 넣지 않았다. 기존 kit 모드 1과 upstream-value 모드 2의 코드를 변경하지 않았으며, 이번 커밋은 요청한 보고서만 대상으로 한다. 신규 정책을 엔진에 연결하거나 수정할 권한/소스·실행 환경을 확보하지 못했으므로 새 실판 측정의 성공/실패를 선언하지 않는다.

### 7.2 반증 계약 — 같은 숫자 seed만으로는 부족

[실무/내부] 기본 비교는 기존 EU-LEIPZIG 29대, 24,780틱, 30초/틱, 강제 빈 복귀 유지, 동일 원 장부와 요율, 같은 초기 차량/재고·생산·도크, 동일 외생 수요와 법규다. 복귀 실험에서 사용한 9256–9270은 후보 시드 집합이며 Q108 kit/mode2의 실제 봉인 seed 파일과 일치 여부는 not found. 실제 일치한 seed만 기존 정책과의 짝이라 부른다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

[확립] Paul Glasserman, David D. Yao (1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6), 884–908. 공통 난수(CRN)의 분산 감소는 공분산이 양수일 때 유리하다.

$$
Var(X-Y)=Var(X)+Var(Y)-2Cov(X,Y).
$$

동일 seed라도 정책이 서로 다른 수의 난수 호출을 하면 이후 외생 수요가 서로 다른 난수에 대응할 수 있다. 이 경우 동등한 외생 사건 비교를 직접 검증해야 한다. CRN이 모든 비교에서 분산을 감소시키는 것도 아니다. 근거: https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .

[제안] 정책 호출과 무관한 exogenous event key 또는 유형별 난수 stream을 사용하고 각 seed의 초기 입력 및 외생 release 기록의 해시를 비교한다. 단, 차량 혼잡처럼 정책에 의해 달라지는 내생 사건을 강제로 동일하게 만드는 것은 잘못된 counterfactual이다. 기존 B0/B1/B2를 먼저 재생해 봉인된 로그와 일치하는지 확인한 뒤 새 D를 붙인다.

사전등록 팔: B0 기존, B1 kit 그대로, B2 upstream-value 그대로, D1 CP, D2 W/w, D3 LAS/PAS-like, D4 동일 DAG+공정성 guard. 후자의 guard는 실험 팔로 분리하며 비용·제약·수요는 모두 유지. D3의 PAS 분모 및 tie-break, D1의 불확실 tail 계산, 최대 허용 실행예산은 검증 seed 전 봉인한다. 이 보고서가 실제 최적 계수를 결정하지 않았고 구체 계약 임계값은 not found. 변경한 정책이 아닌 변경한 후보 생성으로 이득이 생기지 않도록 동일 스냅샷에서 후보 ID/feasibility hash를 비교한다.

### 7.3 어떤 로그가 반증인가?

| 관측 | 분모/정의 | 실패 판단(제안) |
|---|---|---|
| 닫힌 종단 작지와 전체 닫힘 | 동일 공개 cohort, Σ1(C≤H); 종단/상류 분리 | D가 B1/B2 둘 중 하나보다 못하거나 동등하고 개선 근거 없음 |
| OTIF | 기존 납기 cohort J_due 내 Σ1(C≤d)/|J_due|; 미결 포함, 분모 고정 | 기존 계약 허용 하한 위반 |
| 공장 재료 정지 | 수요 있고 재료 부족으로 착수 불가한 plant-tick 합; 비율 분모 demand-eligible plant-tick | 조립 감소가 상류 증가로 상쇄되거나 전체 악화 |
| 상류 외부 수요 | 동일 외부 공개 작지 완료·미결·due miss 및 지평 제한 대기 | 외부 E류 희생 또는 새 막힘이면 채택 실패 |
| 자원별 기아/점유 | 29H=718,620 tractor-tick(29가 모두 비교 자원으로 정의될 경우) 분모; 실제 trailer/driver별 별도 가용 합 | 축약 truck-time 감소와 도크/운전자 포화 이전을 구분 |
| dispatch 기아 | ready이면서 합법 후보가 있는 시간, 그 중 배정되지 않은 tick; P95/max 대기 및 plant별 | LAS로 장기 작지가 미뤄지거나 불능 후보를 ready로 오인 |
| fallback | 실패한 점수 시도/총 점수 시도; 실제 선택 변경/전체 선택 기회 | B2처럼 거의 미사용하면 실용적 가치 반증 |
| 순위 비용 | score 계산 wall-clock P50/P95/P99/max, timeout/호출 수, hardware 동일 | 새 팔만 더 많은 예산 허용 금지; timeout 제외하지 않음 |
| 비용 | 기존 총 장부와 정지, 지각, 임금, 연료, 재고 항목 별도 | 원 장부 상한 위반; L_accrued는 진단일 뿐 |
| 법규·정차 검사 | 위반 이벤트 및 정차 전후 재검사 실패, 신규 건수 | 신규 위반 0 요구, 기존 계약대로 |
| 새 막힘 | 기준판 대비 신규 작지 ID의 집합; 원인으로 재고/차량/도크/법규 분류 | 한 seed라도 계약 위반 시 별도 표시; 평균으로 숨기지 않음 |

분모 0은 not applicable. ready-but-unserved와 재료·법규 때문에 실제 불가능한 후보를 구별한다. 모든 후보가 없던 시간을 dispatch starvation으로 잘못 세면 원인을 거꾸로 해석한다. 정지 시간의 합은 중복 원인 정의를 고정하고 plant 단위로 합산한다. 지표의 출발점은 내부 brief와 Q108이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

같은 seed s에서 Δ_s=Y_s(D)-Y_s(B); n짝의 평균 Δbar=ΣΔ_s/n, SE=sd(Δ_s)/√n. 완성수처럼 클수록 좋은 지표와 비용처럼 작을수록 좋은 지표는 부호를 미리 고정. bootstrap은 정책별 행이 아니라 seed 짝 단위를 복원추출한다. 모든 개별 Δ와 n, 승/무/패, 구간을 제시한다. CI가 0을 포함한다고 효과가 없음을 증명한 것은 아니다. “무효”라고 판정하려면 사전 정의한 실질적 동등 범위 또는 비열등/우월 기준이 필요하며 현재 계약의 수치 미확보 부분은 not found. 탐색 seed에서 좋은 팔을 골랐다면 별도 검증 seed에서 재검증하고, 실패한 시드를 버리지 않는다.

채택 반증: D가 완료작지 증가를 보이지 않거나, 조립만 좋아지고 외부 상류가 막히거나, 새 법규·적재 위반이나 새 막힘이 생기거나, 기존 장부 계약을 실패하면 조건부 개선 가설을 기각/보류한다. 반대로 양성 효과는 B1과 B2 모두에 대해 일관되고, 사전 계약을 통과하며, 다른 seed에서 재현되어야 한다. 통계적으로 불명확한 경우에는 효과 없음과 증거 부족을 분리한다. §6의 toy는 무조건적 보장을 반증하지만 실판의 평균 효과까지 반증하지 않는다.

## 8. 결론 및 추천 변경표

이번 비판 조사에서 새로 확인한 것은 (i) 표준 coflow의 근사 증명 자체에도 반례가 있었다는 점, (ii) LAS의 병목 오판과 공정성 trade-off에 대한 후속 연구, (iii) 정차별 축중의 실제 모델 반례, (iv) 외부 상류 주문을 넣은 합성 replay에서 동일 정책이 실패와 성공을 모두 보인 점이다. 공개 논문에서 제조 물류의 독립적인 실제 29대 개선, 원 Parrot 완전 재현 bundle, 정확한 신규 런타임 및 실차 데이터는 not found. 일부 PDF 스크린샷은 캐시 실패해 텍스트에 한정했고, Parrot 및 Sincronia, Glasserman–Yao 첫 페이지 이미지는 확인했다. 출판사 접근 제한 및 검색 범위는 §2, §5에 표시했다.

아래 표는 **일반 조사에서 무엇을 더 엄격하게 바꾸는가**를 요약한다. 우선순위 함수, toy 시간/자원, 실험 팔, 진단 지표의 세부 정의는 본 보고서의 독자적인 제안이다. 현재 엔진 규칙·장부·법규·외생 수요는 변경하지 않는다.

| 이 시각이 우리 사례에서 바꾸는 것 | 출처 URL |
|---|---|
| 하한·CP를 확정 ETA나 최적성 보장으로 사용하지 않고 오류 반례를 단위테스트로 추가 | https://doi.org/10.1109/TNET.2018.2845852 ; https://doi.org/10.1007/s00453-020-00741-3 ; https://doi.org/10.4230/LIPIcs.ICALP.2025.128 |
| 기존 공개 정보와 실제 수량 배분을 고정; 과도한 예약·배리어와 미래 누출 금지 | https://doi.org/10.1287/opre.1090.0785 ; https://doi.org/10.1016/j.orl.2014.06.001 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md |
| LAS/PAS의 분모·귀속 및 병목 오판을 별도 계측; 분할 대역폭 성과의 직접 전용 금지 | https://doi.org/10.1109/TCC.2021.3128360 ; https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf |
| 출발/각 정차/결합 변경마다 트랙터·트레일러·화물 제약을 재검사; 검사 누락으로 얻은 빠른 순위 배제 | https://doi.org/10.1007/s13676-014-0064-2 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 외부 상류·장기 대기·새 막힘을 판정 계약에서 보호; guard는 별도 팔 | https://doi.org/10.1109/TPDS.2024.3446188 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md ; 본 보고서 §6 M |
| 합성 생성기에 긴 비선점 선행/외부 기아/생산 중첩/지평 null case를 모두 넣고 양성 사례만 선택 금지 | 본 보고서 §6 직접 실행; https://sabaahmadi.github.io/files/coflow.pdf |
| POCO식 부분 완료, DRL의 최대 개선 수치, 유체 매칭 근사비를 실차의 성능 약속에서 제외 | https://shouxi.name/publications/ton22-poco.pdf ; https://doi.org/10.1016/j.future.2023.04.020 ; https://doi.org/10.1145/3230543.3230569 |
| 비학습 Sincronia 등 공개 자료를 먼저 검토하고 solver/trace/코드 재현 여부를 기록 | https://github.com/sincronia-coflow/implementation ; https://github.com/sincronia-coflow/simulator/blob/master/onlinesim/README.md ; https://github.com/coflow/coflowsim |
| 기존 장부 보존 및 미결 지각을 별도 진단; 완료만 집계한 평균을 성과로 쓰지 않음 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 본 보고서 §4.1 |
| 29대의 실제 paired replay는 소스/시드 확보 전 not found; 난수 동기화 및 계약 유지, B1/B2 두 기준 모두 비교 | https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/contents/platform_all?ref=master ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers |
