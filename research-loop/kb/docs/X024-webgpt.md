---
id: X024-webgpt
question_id: X024
domain: dispatch-loading
source: webgpt
title: 동시 배차의 군집 쏠림 억제
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #24 — 개별 점수의 문제가 아니라 여러 차량이 같은 부족 신호에 동시에 반응하는 구조가 쏠림을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X024 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X024 연구 보고서 — 동일 스냅샷 배차에 의한 임계 부품 쏠림, 잠정 예약 및 분산 조정

- 조사일: 2026-11-28
- 범위: 지역 자동차 제조 물류 이산 사건 시뮬레이터. 배차 점수의 타당성 자체가 아니라, **동일한 점수 함수가 여러 차량에 적용될 때 상태 공유와 의사결정 순서가 결과를 왜곡하는지** 조사한다.
- 방법: 일반 웹 검색, 출판사 및 저자 공개 원문 열람, 공개 GitHub 코드 확인, 별도 소형 모형의 직접 계산. Deep Research 미사용.
- 판정 표기: [확립] 명시된 수학적 가정에서의 정리 또는 직접 관찰된 연구 결과, [관행] 구현·실무 사례, [가설] TAKT로 전이할 때 검증할 주장, [제안] 이 보고서의 정의·설계·자체 유도, [not found] 이번 조사에서 근거를 찾지 못했거나 확인하지 못한 항목. 출처 URL은 문단·표별로 명시한다. 자체 유도와 자체 예제는 외부 실측치가 아니며, 참고 모형의 URL을 함께 적는다.

## 0. 요약과 판정

**가능하다. 그러나 동시 배차가 실제 엔진에 존재하는지, 예약 반영이 실제 점수에 들어가는지가 먼저다.** 여러 차량이 동일 재고·입고예정 상태에서 새롭게 부족해진 부품을 보고 독립적으로 가장 높은 점수를 선택하면, 첫 번째 차량에 의한 부족 해소분을 다음 차량이 중복으로 평가할 수 있다. 이는 단일 후보의 한계가치 계산이 옳아도 발생하는 상태 공유 문제다. 병렬 서버에서는 최신 정보를 가진 여러 배차자가 독립적으로 동일 서버에 보내는 현상과 지연 정보에 따른 진동이 별도로 연구되었다. [확립: 해당 모형, 가설: TAKT] Goren, Vargaftik, Moses, IEEE/ACM Transactions on Networking 2023, https://doi.org/10.1109/TNET.2022.3220931 ; Vargaftik, Keslassy, Orda, IEEE/ACM Transactions on Networking 2020, https://doi.org/10.1109/TNET.2020.2980061 ; Lipshutz, Stochastic Systems 2019, https://doi.org/10.1287/stsy.2019.0045 .

반대로 단일 배차자가 차량 하나마다 최신 예약 상태를 읽고, 같은 상태를 대상으로 점수를 다시 계산하고, 차량·화물·목적지 입고예정·도크에 대한 필요한 예약을 하나의 원자적 변경으로 기록한다면 **동일 스냅샷에서 누락된 다른 배차 때문에 발생하는 쏠림 가설은 구조적으로 성립하지 않는다.** 한 스레드라는 사실만으로 충분하지는 않다. 모든 점수를 먼저 계산한 뒤 순차 커밋하거나, 예약을 기록하지만 점수에서 읽지 않는 경우에는 여전히 발생할 수 있다. 원자성은 개별 자료구조가 아니라 전체 읽기-평가-예약 트랜잭션에 필요하다. [제안/유도; 동시성 개념 근거: Herlihy, Wing, Linearizable Concurrent Objects, https://www.cs.columbia.edu/~wing/publications/HerlihyWing89a.pdf ; 오래된 상태에 신규 배치를 기록하는 근거: Mitzenmacher, 2000, https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf ]

현재 프로젝트 브리프는 EU-LEIPZIG 판 24,780틱, 1틱=30초, 약 8.6일, 배치에 필요한 모든 부품의 동시 충족, 수량 단위 재고, 정지·지각·차량 등 비용 장부 및 동일 시드 짝비교를 명시한다. 아래 제안은 이 조건을 보존한다. 브리프는 잠정 내부 기록이며 실제 배차 함수의 트랜잭션 경계나 최신 소스의 실행 결과를 증명하지 않는다. 내부 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 기존 계측 계획: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md .

| 질문 | 판단 | 권고 |
|---|---|---|
| 점수가 맞아도 쏠림이 생기는가? | 예, 독립 결정이 공동 부족량을 중복 참조하는 조건에서 가능 | 점수 변경보다 먼저 읽기/예약/공표 순서를 기록 |
| 정보가 오래된 경우만 문제인가? | 아니오. 동일한 정확한 상태도 동시 결정의 미래 변경을 포함하지 않음 | 정보 나이와 숨은 동시 예약량을 분리 |
| 분산 알고리즘을 즉시 채택할까? | 아니오. 단일 원자 배차가 이미 해결한다면 불필요 | 순차 예약을 기준 팔로 먼저 검증 |
| 수송을 무조건 분산할까? | 아니오. 정당한 집중과 불필요한 중복은 다름 | 부족 시점, BOM, 도착 가능성, 도크 압력으로 분리 |
| 실제 엔진의 원인으로 확정되는가? | not found. 실제 엔진 결정 추적 및 반사실 실행 결과 없음 | 사전 등록된 세 팔 실험으로 반증 가능하게 설계 |

근거: https://arxiv.org/pdf/2008.00793 ; https://arxiv.org/pdf/2003.02368 ; https://doi.org/10.1287/stsy.2019.0045 . 표의 TAKT 권고는 저자들이 자동차 물류에서 검증한 결과가 아니다.

## 1. 연구 문제와 시드 자료 검증

| ID | 저자·연도·발표처 | 시드와 공개 확인 경로 | 실제로 지원하는 주장 |
|---|---|---|---|
| S1 | Guy Goren, Shay Vargaftik, Yoram Moses (2023; 온라인 공개 2022-11-16), Distributed Dispatching in the Parallel Server Model, IEEE/ACM Transactions on Networking 31(4), 1521–1534. 선행 DISC 2020, 논문 14 | https://ieeexplore.ieee.org/abstract/document/9953976 ; https://doi.org/10.1109/TNET.2022.3220931 ; https://doi.org/10.4230/LIPIcs.DISC.2020.14 ; 공개 원문 https://arxiv.org/pdf/2008.00793 | 다중 배차자의 동시 집중, 확률적 공동 배분 Tidal Water Filling(TWF), 분할/비분할 묶음, 정보 공유에 따른 성능 |
| S2 | Shay Vargaftik, Isaac Keslassy, Ariel Orda (2020), LSQ: Load Balancing in Large-Scale Heterogeneous Systems With Multiple Dispatchers, IEEE/ACM Transactions on Networking 28(3), 1186–1198 | https://ieeexplore.ieee.org/abstract/document/9051660 ; https://doi.org/10.1109/TNET.2020.2980061 ; 저자 확장 원문 https://arxiv.org/pdf/2003.02368 ; https://webee.technion.ac.il/~isaac/p/ton20_lsq.pdf | 서로 다른 국소 추정, 오차의 기댓값이 유계일 때의 강한 안정성, 이질 서버 실험, 공개 코드 |
| S3 | David Lipshutz (2019), Open Problem—Load Balancing Using Delayed Information, Stochastic Systems 9(3), 305–306 | https://pubsonline.informs.org/doi/10.1287/stsy.2019.0045 ; https://doi.org/10.1287/stsy.2019.0045 | 통신 지연과 이동 지연, 지연 정보에서 JSQ의 진동 가능성, 후속 연구 문제. 모든 지연의 보편적 안정성 정리가 아님 |
| S4 | Michael Mitzenmacher (2000), How Useful Is Old Information?, IEEE Transactions on Parallel and Distributed Systems 11(1), 6–20 | 저자 논문 공개 사본 https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf | 지연 상태에서 결정적 전역 최소 선택의 실패, 작은 무작위 표본, 신규 배치 즉시 기록(record-insert) |
| S5 | N. D. Vvedenskaya, R. L. Dobrushin, F. I. Karpelevich (1996), Queueing System with Selection of the Shortest of Two Queues: An Asymptotic Approach, Problems of Information Transmission 32(1), 15–27(영역본) | https://www.mathnet.ru/eng/ppi298 | 두 개 표본 중 짧은 대기열을 택하는 대규모 동질 서버 극한 |
| S6 | Michael Mitzenmacher (2001), The Power of Two Choices in Randomized Load Balancing, IEEE Transactions on Parallel and Distributed Systems 12(10), 1094–1104 | https://www.cs.colby.edu/courses/F17/cs231-labs/Mitzenmacher-2Choices-TPDS2001.pdf ; 저자 문헌 목록 https://www.eecs.harvard.edu/~michaelm/ListByYear.html | supermarket 모형의 평균장과 응답시간 비교 |
| S7 | Jamol Pender, Richard H. Rand, Elizabeth Wesson (2017), Queues with Choice via Delay Differential Equations, International Journal of Bifurcation and Chaos 27(4), 1730016 | https://doi.org/10.1142/S0218127417300166 ; 저자 논문 열람 사본 https://www.academia.edu/47805285/Queues_with_Choice_via_Delay_Differential_Equations | 지연 및 이동평균 정보로 생기는 진동의 분기 조건 |
| S8 | Jamol Pender, Richard Rand, Elizabeth Wesson (2020), A Stochastic Analysis of Queues with Customer Choice and Delayed Information, Mathematics of Operations Research 45(3), 1104–1126 | https://doi.org/10.1287/moor.2019.1024 ; https://pubsonline.informs.org/doi/abs/10.1287/moor.2019.1024?journalCode=moor | 확률적 모형에서 유체 근사의 함수적 대수의 법칙, 확산 극한 |
| S9 | Sophia Novitzky, Jamol Pender, Richard H. Rand, Elizabeth Wesson (2020), Limiting the oscillations in queues with delayed information through a novel type of delay announcement, Queueing Systems 95, 281–330 시작 페이지 281(종료 페이지 이번 조사 미확인) | https://doi.org/10.1007/s11134-020-09657-9 ; https://ideas.repec.org/a/spr/queues/v95y2020i3d10.1007_s11134-020-09657-9.html | 변화율 정보의 적절한 사용은 도움, 과잉 사용은 역효과 가능 |
| S10 | Faouzi Lakrad, Jamol Pender, Richard Rand (2022), Queues with Delayed Information: A Dynamical Systems Perspective, SIAM Journal on Applied Dynamical Systems 21(1), 676–713 | https://doi.org/10.1137/20M1334358 | 다차원 지연 선택 모형의 진폭·주기·위상 |
| S11 | Vijay Vasudevan, Amar Phanishayee, Hiral Shah, Elie Krevat, David G. Andersen, Gregory R. Ganger, Garth A. Gibson, Brian Mueller (2009), Safe and Effective Fine-grained TCP Retransmissions for Datacenter Communication, ACM SIGCOMM | https://www.pdl.cmu.edu/ftp/Storage/sigcomm147-vasudevan_abs.shtml ; 선행 기술 보고서(7명) https://www.pdl.cmu.edu/ftp/Storage/CMU-PDL-09-101_abs.shtml | 네트워크 TCP incast의 동시 입력과 물리적 버퍼 포화 |

S1/S2의 IEEE 직접 열람은 캐시 오류였으나 검색 결과의 IEEE 출판 메타데이터와 DOI, 저자 공개 확장 원문으로 확인했다. S1/S2 공개 PDF 텍스트의 알고리즘·안정성·실험 절을 읽었다. PDF 화면 조회는 두 arXiv 문서에서 실패했고 S4에서는 성공했다. S3는 INFORMS 공개 페이지를 직접 열었다. S8–S11은 출판사/기관 초록 수준의 근거이며, 전체 수치표를 검증하지 못했다. S9 종료 페이지는 **not found**이며 표의 범위 표기를 정확한 서지 종료 페이지로 사용하지 않는다. 저자 공개판과 저널 조판이 다른 경우 절/그림은 공개판 기준이다. 문헌 검색어: multiple dispatchers, herding, incast, information paradox, local shortest queue, tidal water filling, stale load, delayed routing, delayed queue choice, record-insert, power of two choices, multi-dispatcher simulator, pickup delivery time windows.

## 2. 물류 상태와 동시성의 엄밀한 정의

### 2.1 인덱스, 단위, 시간 경계

[제안] 물류 상태를 다음처럼 기록한다. 이 표는 계측용 스키마이며 기존 엔진의 실제 필드 목록이라는 주장이 아니다. 설계 근거: https://arxiv.org/pdf/2003.02368 ; https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf ; 프로젝트 조건 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

| 기호 | 의미 | 단위 |
|---|---|---|
| t, H | 현재 틱, 시뮬레이션 끝 틱 | tick |
| j=(p,k) | 목적지 공장 p, 품목 k | 식별자 |
| v, r, s, m | 차량, 후보 투어, 정차점 순번, 배차자 | 식별자 |
| I_j(t) | 공장 실물 가용 재고 | 해당 품목의 수량 |
| R_j^c(t,h) | 시점 t에서 이미 확정되었으나 미입고이며 t+h 이내 수취 가능한 수량 | 품목 수량 |
| P_j(t,h) | 현 배차 회차에서 잠정 선택되어 아직 외부에 공표하지 않은 입고예정 | 품목 수량 |
| B_j(t,h) | 해당 시한까지 생산 또는 출고가 요구하는 누적 자재 수량(기존 예측 규칙으로 산출) | 품목 수량 |
| G_j(t,h) | 해당 시한까지 확정된 비운송 생산 등 기타 입고 | 품목 수량 |
| O_j(t,h) | 해당 재고에서 이미 확정 출고되는 수량, B와 중복 금지 | 품목 수량 |
| q_{vrj} | 후보의 정차점에서 j에 실제 인도할 수량 | 품목 수량 |
| η_{vrj} | 해당 인도 완료 예상 절대 틱 | tick |
| x_{vr} | 차량 v의 후보 r 선택 여부 | 0 또는 1 |
| w_j | 정규화된 부족 위험의 가중치(필요할 때만) | 선택한 목적함수에 맞는 단위 |
| V(v,r;X) | 고정한 기존 점수 함수, 상태 X를 입력 | 엔진 점수 단위 |
| rev | 상태 변경 버전 또는 단조 증가 사건 일련번호 | 무차원 |

h는 미리 고정한 예측 기간(tick). t는 시뮬레이션 시간이며, 실행 컴퓨터의 wall-clock 계산시간과 섞지 않는다. 도크 도착과 인도 완료를 구분한다. 같은 틱의 사건에는 단조 증가 event_seq를 별도로 기록한다. 1틱=30초이고 24,780틱은 743,400초=8.60417일이다(프로젝트 브리프 값의 단위 환산). 실제 여러 배차자 또는 한 틱 내 배치 크기 및 기존 예약 가시성: **not found**.

### 2.2 스냅샷 나이, 누락된 배차 및 실제 이동 지연

[제안] 배차자 m의 관측 시점을 u_m, 점수 평가를 e_m, 확정 커밋을 c_m, 공표를 b_m, 인도 완료를 η라 하자.

$$A_m=e_m-u_m,\quad A_m^{commit}=c_m-u_m,\quad L_m^{publish}=b_m-c_m,\quad L_{vrj}^{travel}=\eta_{vrj}-c_m.$$

모두 tick; ×30을 하면 초. 버전 차이 Δrev=rev_true(e_m)-rev_read(m) 및 동일 틱 내 사건 순번도 저장한다. 관측 시점이 동일하더라도 서로의 아직 확정되지 않은 선택은 관측할 수 없다. 따라서 A=0은 누락 예약량=0을 보장하지 않는다. 근거가 되는 서로 다른 두 연구: https://arxiv.org/pdf/2008.00793 ; https://doi.org/10.1287/stsy.2019.0045 .

동시 결정 집합 C는 같은 스냅샷을 공유하거나 읽기부터 예약 공표까지 서로의 변경이 점수에 포함되지 않는 결정 집합이다. 운영상 동일 틱·같은 rev 그룹과 사건 순서 기반 invisibility edge를 모두 계측한다. 단순히 같은 시각 출발하는 것과 다르다. 두 결정 m,n의 경우 m이 점수를 계산할 때 n의 확정 또는 조정된 잠정 예약이 보이지 않으면 n→m 누락 가능성으로 기록한다. 실제 누락량은 다음처럼 정의한다.

$$U_{mj}(t,h)=\sum_{\ell\in C\setminus\{m\}}q_{\ell j}\,1\{\eta_{\ell j}\le t+h\}\,1\{\ell\text{의 선택이 }m\text{의 점수 상태에 미포함}\}.$$

U는 품목 단위. 후보로만 존재했다가 탈락한 선택은 의도 수준 지표에는 포함하되 확정 U에서는 제외한다. 미래 사건을 사전에 볼 수 있다는 뜻이 아니라 실행 후 로그에서 재구성하는 진단량이다.

### 2.3 의도/확정/실물 인도의 세 가지 상태

[제안] 상태 전이는 CANDIDATE → INTENDED → RESERVED/COMMITTED → PICKED_UP → ARRIVED → UNLOADED/RECEIVED, 그리고 CANCELLED/FAILED로 한다(명칭은 예시). 후보 여러 개를 만들었다고 재고를 여러 번 예약하지 않는다. 적재 전 확정 출고는 공급지 가용량에서 차감하는 예약이고, 출고 후에는 이미 실재고에서 제거된 화물을 또 차감하지 않는다. 목적지에는 인도 완료 때만 실재고를 증가시키고, 같은 트랜잭션으로 그 입고예정을 제거한다. 취소 시 도크·차량·출고·입고예정을 일관되게 해제한다. 출고 예약과 목적지 입고예정은 동일 shipment_id의 두 관점이다. 품목별 합계는 보존되며 기존 프로젝트가 로트 식별자를 보존하지 않는다는 내부 기록을 침해하지 않는다. shipment_id는 이동·예약 거래 ID이지 재고 로트 ID가 아니다.

| 예시 상태 | 공급지 출고 예약 | 목적지 확정 예정 | 목적지 실재고 |
|---|---|---|---|
| 후보/의도 | 없음(단 조정용 P는 가능) | 없음 | 변경 없음 |
| 확정 직후 | 수량 q 예약 | q, ETA 기록 | 변경 없음 |
| 적재 직후 | 실재고 q 감소, 미적재 예약 제거 | q 유지 | 변경 없음 |
| 인도 완료 | 이미 반영 | q 제거 | q 증가 |
| 취소 | 적재 여부에 따라 반환·재경로·해제 | ETA 또는 수량 정정 | 실제 인도 전에는 증가 금지 |

중복 제거 키: reservation_id, shipment_id, stop_id, item_id, destination_id, amount, state, version. 전이 이벤트는 idempotent해야 한다. 다른 부품이나 다른 시한의 필요량은 별개이다. 브리프 및 설계 유추 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf .

### 2.4 단일 원자 배차라면 반증되는 경우

[제안] actual semantics의 확인 체크:

1. 같은 틱에 idle truck 각각이 dispatch()를 호출하는가, 전체 차량 후보를 먼저 생성하는가, 또는 단일 작업 큐인가?
2. 각 차량의 점수 산출 직전에 상태 버전이 바뀌는가? 동시 후보의 점수 캐시가 무효화되는가?
3. 확정 직후 공급지 예약만 변경하는가, 목적지 입고예정 및 도크예정까지 변경하는가? kit score가 실제로 이 값을 읽는가?
4. 트레일러, 트랙터, 화물과 각 정차점의 자원 충돌을 함께 막는가? 실패한 예약의 rollback과 재계산이 있는가?
5. 동일한 외부 수요에서 커밋 순서를 로그로 재생할 때 점수·선택·입고예정의 해시가 일치하는가?

원자적으로 평가와 예약이 일관되고 모든 앞선 배차가 점수의 예측에 포함되면 중복 점수는 상태 공유 오류가 아니다. 그럼에도 목적지에 차량이 몰릴 수 있는데, 충분한 부족량, 다른 시한, 동일 kit의 보완 부품, 유일한 공급 경로, 운송 불가 차량, 교대 마감, 예측 오차 등이 가능한 설명이다. 이들은 별도 가설이지 확인된 엔진 원인이 아니다. 선형화 개념은 Herlihy/Wing의 동시 객체 논문 https://www.cs.columbia.edu/~wing/publications/HerlihyWing89a.pdf 에서 참고했으며, 자동차 재고를 대상으로 한 트랜잭션 증명은 본 보고서의 설계 제안이다.

## 3. 잠정 부하(예정 입고) 갱신 및 수학적 유도

### 3.1 재고와 부족량은 시간축이 있는 벡터로

[제안] 관측 시점에서 현재 물리 상태를 바꾸지 않고 예측 잔량을 계산한다.

$$Z_j(t,h;P)=I_j(t)+G_j(t,h)+R_j^c(t,h)+P_j(t,h)-B_j(t,h)-O_j(t,h).$$
$$D_j(t,h;P)=[-Z_j(t,h;P)]_+,\qquad [z]_+=\max(0,z).$$

모두 해당 품목 수량이다. B는 계획 수요이며 실현 소비량과 구분한다. 같은 예정 입고가 R^c와 G 또는 P에 동시에 들어가지 않는다. q를 가진 r을 배정하면

$$P_j'(t,h)=P_j(t,h)+q_{vrj}\,1\{\eta_{vrj}\le t+h\}.$$

따라서 기존 D가 알려진 단일 부족품의 경우

$$D_j'= [D_j-q_{vrj}\,1\{\eta_{vrj}\le t+h\}]_+.$$

시한보다 늦은 입고는 해당 시한 부족분을 줄이지 못한다. 중간 집하가 실패하거나 생산 시간이 달라질 경우는 ETA를 고치고 재평가한다. 예측 시간별 누적수량을 사용하고 동일 출하를 여러 시한에 누적했을 때 물리 수량이나 비용을 중복 집계하지 않는다. 엔진의 기존 상태 전이로 공급지·도크·라인도 함께 업데이트하는 것이 필요하다. 위 식은 예정 잔량의 산술 모델이지 실제 생산 가능성의 완전한 모형은 아니다. 근거/유추: https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

BOM 계수 a_{pk}는 제품 배치 하나당 품목 k 수량. 모든 재고를 이 공정에 사용할 수 있다는 단순 조건에서 예측 조립 가능 배치 수는

$$K_p(t,h)=\min_{k:a_{pk}>0}\left\lfloor\frac{[Z^{available}_{pk}(t,h)]_+}{a_{pk}}\right\rfloor.$$

여기서 Z^available는 소비 전 가용량, 또는 다른 확정 소비만 제외한 잔량이다. B를 모두 차감한 Z를 다시 같은 배치 수 계산에 쓰면 이중 차감이다. K는 설비 가동 가능 시간, 배치 크기, 작지 우선순위, 후속 생산까지 반영한 처리량이 아니라 상한이다. 단일 품목 점수가 아니라 kit score를 유지할 이유가 바로 보완성이다. 근거: 내부 프로젝트 브리프 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 3.2 개별 한계가치가 맞는데 합계가 틀리는 이유

[제안/자체 유도] 한 시한의 단일 부족량 D=10개, 차량 3대가 각각 10개 운송할 수 있으며, 부족 해소 가치 w=1 점/개라고 놓는다. 모두 같은 ETA, 운송비·법규·도크 제약 동일, 대체 후보 B의 가치는 6점이고 B에는 충분한 별도 수요가 있다고 가정한다. 실측 수치가 아닌 결정 단위 시험이다.

$$F(P)=w\min(D,P),\qquad \Delta_r(P)=F(P+q_r)-F(P)=w\min(q_r,[D-P]_+).$$

공통 P=0이면 세 차량 모두 A=10, B=6으로 정확한 자기 한계가치를 계산한다. 독립 점수 합은 30이지만 A의 공동 가치 F(30)=10뿐이다. 순차 예약이면 첫 선택 후 P_A=10, 이후 A의 값=0, B=6이므로 A 한 대/B 두 대가 선택된다(두 번째 B가 여전히 6이라는 조건). A의 초과 20개는 이 시한 기준 중복이다. 장래 수요가 그 20개를 소비할 수 있으므로 전체 판에서 무가치하다는 뜻은 아니다.

$$DUP_{value}=\sum_v\Delta_v(P_0)-[F(P_0+\sum_vq_v)-F(P_0)].$$

DUP_value 단위는 F의 단위. 위 포화형 예에서는 20점. 일반 kit와 후속 네트워크에서는 상호 보완 때문에 이 값이 음수일 수도 있다. 예: X와 Y 두 부품을 하나씩 요구하는데 둘 다 없으면 X만/ Y만 운송의 단기 kit 값은 0, 공동 운송은 1 kit. 따라서 포화와 보완성은 반대 방향이고 무조건 목적지 페널티를 주면 안 된다. 공통 목적함수에서 순차 재계산한 한계값의 합은 망원합으로 정확히 공동 가치가 된다(다른 외생 사건이 끼지 않는 경우). 이는 각 후보 순서의 전역 최적성을 보장하지 않는다. 수학적 예제는 본 보고서 자체 계산; 문제 구조의 참고 https://arxiv.org/pdf/2008.00793 및 내부 BOM https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 3.3 공통 부하를 읽고 갱신하는 원자적 배차

[제안] 점수 함수 V의 형태와 파라미터를 모든 팔에서 동일하게 유지한다. 바꿀 것은 인자로 들어가는 예약 상태의 가시성이다. 기존 점수가 예약을 아예 입력받지 않는다면, 현재 점수 그대로의 재현 팔 A0와 예약-aware 입력 어댑터의 세 팔을 별도 실험군으로 명시한다. 점수 변경과 동시성 개선을 같은 차이로 해석하면 안 된다.

    atomic_assign(v):
        repeat:
            state, rev = read_consistent_state()
            candidates = enumerate_same_legal_candidates(v, state)
            r = best_by_fixed_score(candidates, state)
            if r is absent: return WAIT
            if atomic_compare_and_reserve(rev, v, r):
                return r
            else: retry_with_fresh_snapshot()

예약의 범위: 차량/트랙터/트레일러/화물, 집하 수량, 도크 시간대(현재 엔진이 예약하는 자원), 입고예정의 시한별 벡터. 점수 계산이 비싸면 immutable snapshot에서 병렬 후보 평가를 한 뒤 commit 직전에 버전·관련 자원 변경을 검사하고 영향을 받은 후보만 재계산한다. 재시도 횟수·지연·충돌을 계측한다. 소요 시간이 모델 틱을 실제로 지연시키는 엔진이라면 기존 규칙에 따라 동일하게 적용하고, 계산 wall-clock만 증가하는 엔진이라면 물류 시간이 늘어난 것으로 비용을 더하지 않는다. 근거/설계 유추: https://www.cs.columbia.edu/~wing/publications/HerlihyWing89a.pdf ; https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf .

### 3.4 조정된 water filling: 동질 서버의 정확한 해와 물류 변형

[확립: 큐 모형] Goren et al.의 동질 병렬 서버에서 Q_i는 시작 큐 길이(작업 수), a는 동시에 배정할 총 작업 수, g_i는 서버 i에 추가할 작업 수다. 연속 완화의 중앙 water filling 목표는

$$\min_{g_i\ge0,\;\sum_i g_i=a}\frac12\sum_i(Q_i+g_i)^2,\qquad g_i^*=[W-Q_i]_+,\qquad\sum_i[W-Q_i]_+=a.$$

KKT: 양의 g_i에서 Q_i+g_i=W, 그 외 Q_i≥W. W 단위는 작업 수. Q_i를 정렬한 후 수준을 올리는 방법, 또는 최소 힙으로 단위 작업마다 가장 짧은 큐에 배정하는 방법을 사용한다. 정수 작업일 때 연속 해는 분수일 수 있으므로 실제 단위 배정은 정수화한다. 출처: Goren et al., DISC 2020 / ToN 2023, 공개판 알고리즘 1 및 4절 https://arxiv.org/pdf/2008.00793 ; https://doi.org/10.4230/LIPIcs.DISC.2020.14 .

[제안: 물류] j는 서버처럼 동일한 작업을 소비하는 곳이 아니며 품목마다 단위가 다르다. 가용 부품과 도크 부하를 단순히 같은 수치로 비교하지 않는다. 부족량을 kit-equivalent, 기한 내 부족 비율, 또는 기존 점수 단위로 정규화한다. 분할 가능하고 동일 단위의 대체 가능한 운송만 가정하면 다음 완화가 가능하다.

$$\min_{0\le y_j\le d_j,\;\sum_j y_j\le A}\frac12\sum_jw_j(d_j-y_j)^2.$$

d_j: 부족 kit 상당량; y_j: 신규 투입 kit 상당량; A: 이용할 수 있는 동일 단위 수송량; w_j>0: 가중치. 양수 해는

$$y_j^*=[d_j-\theta/w_j]_+,\qquad \theta\ge0,$$

총량이 부족하면 합이 A가 되도록 θ를 찾고, 총량이 남으면 θ=0. 이 식은 본 보고서 유도이며, 큐 water filling을 부족 위험 감소에 대응한 것이다. w 단위는 비용/kit²인 경우 θ는 비용/kit. 실제 차량·화물 묶음·노선은 불가분, 도착시각과 부품 조합이 중요하므로 이 식은 후보의 균등화 참조 또는 완화 하한이지 강제 배차 목표가 아니다.

[제안] 실제 공동 후보 집합 F는 물리·운행·시간 제약을 만족하는 선택 벡터다. 고정 점수 V를 사용할 때 조정된 배치에서는 잠정 상태를 공유하고 차례로 최고 점수 r을 선택한 다음 P를 갱신한다. 소규모 집합에서는 가능한 차량-투어 조합의 공동 예측을 열거하여 순차 greedy의 손실을 따로 진단할 수 있다. 공동 가치가 순서에 의존하거나 비용/시간 비율 점수인 경우 단일 점수의 단순 합을 전역 목적이라 부르지 않는다. 새로운 최적화 목적함수는 명시적 별도 팔이다. 출처/유추: https://arxiv.org/pdf/2008.00793 ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ .

### 3.5 Tidal Water Filling의 확률적 공동 조정

[확립: 논문의 분할 가능한 균질 작업 모형] 여러 배차자는 중앙 배정 벡터 g*를 참조하지만 독립적으로 확률 p_i에 따라 작업을 보낼 수 있다. 전체 a가 주어지고 각 작업이 독립이라면 실제 서버별 추가 작업 G_i의 주변분포는 Binomial(a,p_i). 목표는 공동 water filling 결과와의 기댓값 제곱오차 최소화다.

$$\min_{p_i\ge0,\sum_i p_i=1}\sum_i E[(g_i^*-G_i)^2] =\min_p\sum_i\{(g_i^*-ap_i)^2+ap_i(1-p_i)\}.$$

a>1에서 상수와 양의 배율을 빼면

$$\min_p (a-1)\sum_i p_i^2-2\sum_i g_i^*p_i,\qquad p_i^*=\frac{[g_i^*-c]_+}{a-1},\quad \sum_i p_i^*=1.$$

a=1이면 최소 큐들에 확률을 배분한다. p_i는 무차원, G_i와 g_i는 작업 수. c는 정규화 임계치(작업 수). 실제 a를 모르므로 저자들은 자기 배치 크기와 배차자 수를 이용하는 총량 추정을 실험한다. 차량 단위로 비분할 배치를 보내면 분산항은 a 대신 묶음 크기의 제곱합에 관련되고, 별도의 비분할 TWF 해가 필요하다. 예: 묶음 크기 a_m이며 각 묶음이 독립적으로 하나의 서버를 택하면 Var(G_i)=p_i(1-p_i)Σ_m a_m²이다(자체 유도). 출처: https://arxiv.org/pdf/2008.00793 , 4.1/4.2절; https://doi.org/10.1109/TNET.2022.3220931 .

TAKT에서는 트럭별 적재와 ETA가 다르므로 p만 동일하게 복사할 수 없다. 일단 단일 중앙 조정으로 충돌을 제거하고, 실제 분산 제약이 확인됐을 때만 공동 예상 부족량을 이용한 확률적 조정을 검토한다. 전량 단일 임계 품목에 운송하는 것이 진짜 최적이면 확률 조정이 이를 방해할 수도 있다. [가설/제안]

### 3.6 Power of two choices(P2C): 가벼운 비교 팔

[확립: 큐의 기준 모형] 동질 n 서버, 총 Poisson 도착률 nλ jobs/time, 서버별 지수 서비스율 μ jobs/time, 이용률 ρ=λ/μ<1. 작업마다 균등 독립 표본 d개 중 실제 최단 큐로 보낸다. u_k는 길이 k 이상 큐 비율(분모 n), u_0=1.

$$\dot u_k=\lambda(u_{k-1}^d-u_k^d)-\mu(u_k-u_{k+1}),\qquad k\ge1.$$

정상상태 큰 n 극한에서

$$u_k=\rho^{(d^k-1)/(d-1)}\quad (d>1),\qquad u_k=\rho^k\quad(d=1).$$

평균 대기열 길이(서비스 중 포함)는 Σ_{k≥1}u_k, 정상 평균 시스템 체류시간은 이를 λ로 나눈 값(time/job으로 해석하는 것이 아니라 한 작업의 시간). 예를 들어 ρ=0.9에서 d=1의 u_5=0.59049, d=2의 u_5=0.9^31≈0.03815이다(식의 자체 계산, 대규모 극한). 출처: Vvedenskaya et al. 1996 https://www.mathnet.ru/eng/ppi298 ; Mitzenmacher 2001 https://www.cs.colby.edu/courses/F17/cs231-labs/Mitzenmacher-2Choices-TPDS2001.pdf .

[제안] 물류 P2C에서는 실행 가능한 서로 다른 두 목적지 또는 투어를 먼저 표본하고 그 안에서 동일 V로 고른다. 후보가 하나면 그대로. 여러 투어가 사실상 동일 목적지·동일 부족을 제공하면 후보 단위 표본이 쏠림을 가리지 못하므로 목적지-품목-시한 그룹도 기록한다. 동점 무작위와 후보 표본을 구분한다. K개 선택 가능한 서로 다른 그룹 중 유일 최고 그룹 j가 있으면 비복원 두 표본에 포함될 확률은 2/K(K≥2); M개 차량 독립이면 j 선택 수의 기댓값 M·2/K, 모든 차량이 j를 택할 확률 (2/K)^M(순위가 고정되어 있다는 가정). 복원 표본이면 포함확률 1-(1-1/K)^2이다. 이는 후보 다양성 비용을 수반한다. K=2이고 최고가 유일하면 P2C가 전혀 분산시키지 못한다. 확률은 본 보고서 조합론 유도, 문헌적 기초 https://www.mathnet.ru/eng/ppi298 ; https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf .

[관행] Envoy 공식 문서의 동일 가중치 least-request는 기본 두 가용 호스트 중 활성 요청이 작은 호스트를 선택한다. 가중치가 다르면 유효 가중치를 별도로 조정한다.

$$\text{effective weight}_i=\frac{\text{configured weight}_i}{(\text{active requests}_i+1)^{\text{bias}}}.$$

bias의 문서 기본값은 1.0이고 0이면 활성 요청 영향이 없다. TAKT 수치의 권장 기본값이라는 의미가 아니다. 공식 문서 https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/load_balancing/load_balancers . 서로 다른 실제 운행시간·운송품목·공장 중요도를 무시한 균등 표본은 연구 비교 팔로만 사용한다.

## 4. 클라우드 실증 및 수학: 정보 역설, 안정성, 서비스 저하

### 4.1 LSQ: 지연 정보의 유계 오차가 충분 조건

[확립] Vargaftik et al. 2020 모형은 서로 다른 서비스율을 가진 n개 FIFO 서버, m개 배차자, 슬롯별 도착과 서비스로 구성된다. A_i(t), S_i(t)는 각각 서버에 배정된 작업 수와 서비스 가능 작업 수, Q_i(t)는 큐 길이.

$$Q_i(t+1)=[Q_i(t)+A_i(t)-S_i(t)]_+.$$

저자 모형에서는 도착/서비스 과정에 시간 독립성과 유한한 1·2차 모멘트 등의 조건이 있으며 총 서비스 용량과 도착률에 양의 여유 ε가 필요하다.

$$\epsilon=\sum_i E[S_i(t)]-E[\sum_i A_i(t)]>0.$$

배차자 j의 로컬 추정을 \tilde Q_i^j(t)라 하면

$$\sup_{i,j,t}E|Q_i(t)-\tilde Q_i^j(t)|\le C<\infty$$

조건에서 LSQ 계열의 강한 안정성:

$$\limsup_{T\rightarrow\infty}\frac1T\sum_{t=0}^{T-1}\sum_iE[Q_i(t)]<\infty.$$

단위는 평균 시스템 대기작업 수. 이는 무진동, 최저 평균 지연, 유한 기간 OTIF 개선의 보장이 아니다. 안정적인 계에서도 응답시간 꼬리나 큐 변동이 나쁠 수 있다. 출처: S2 원문 2–3절, Theorem 1, Assumption 1, 식 (8),(9), https://arxiv.org/pdf/2003.02368 ; https://doi.org/10.1109/TNET.2020.2980061 .

[제안/자체 유도] 큐가 틱당 최대 b 작업만 변하고 관측 지연이 최대 d라면 |\tilde Q-Q|≤bd(누적 삼각부등식). 실제 모형에선 확정되지 않은 예약 및 예측 오차가 추가되므로 d만 제한하는 것으로 충분하지 않을 수 있다. 물류에서 b는 품목별 최대 입고·출고·소비 수량의 합에 맞춰 계산해야 하며 수요 급등이나 갑작스런 고장에 적용할 수 있는 보편 상수는 **not found**. 공장의 BOM, 시간창, 이동·도크, 제약 네트워크는 LSQ의 큐 모델이 아니므로 이 정리를 TAKT 안정성 정리로 인용하지 않는다.

### 4.2 LSQ 논문 실험에서 추출한 재현 조건

| 항목 | 공개판의 설정 및 결과 | 출처 |
|---|---|---|
| 규모 | 서버 100, 배차자 10 | https://arxiv.org/pdf/2003.02368 , VII절 |
| 도착 | 배차자당 Poisson(0.1λ) 작업/슬롯, 시스템 λ 작업/슬롯 | https://arxiv.org/pdf/2003.02368 |
| 서비스 | 기하분포의 슬롯당 처리 수, 약/강 서버 비율 1:2 및 1:10 수준의 이질성으로 설정 | https://arxiv.org/pdf/2003.02368 |
| 강 서버 구성 | 10%, 50%, 90% | https://arxiv.org/pdf/2003.02368 |
| 정책 | JSQ, JSQ(2), JIQ, LSQ-Sample(2), LSQ-Update, LSQ-Smart(WAF) 등 | https://arxiv.org/pdf/2003.02368 |
| 안정성 결과 | 논문 조건의 이질 계에서 JSQ 및 검증된 LSQ는 안정. JSQ(2), JIQ는 특정 구성과 부하에서 불안정 | https://arxiv.org/pdf/2003.02368 , Table I, Fig. 2–3 |
| 평균과 꼬리의 차이 | ρ=0.95, Fig. 3a/4 예에서 JSQ는 LSQ-Sample(2)보다 평균 완료시간이 작지만 꼬리는 나쁨. LSQ들은 다중 배차자 집중 빈도를 줄임 | https://arxiv.org/pdf/2003.02368 , Fig. 4 |
| 통신량 | Table I의 최악 슬롯당 표기 JSQ=mn, LSQ-Sample(d)=dm; 원문 실험은 JSQ 대비 큰 폭 감소 보고 | https://arxiv.org/pdf/2003.02368 |
| 물류 판에서의 동일 크기 효과 | not found | 위 논문은 자동차 물류 자료가 아님 |

부하 ρ=평균 시스템 도착 작업수/평균 총 서비스 가능 작업수. 논문의 완료시간은 슬롯 단위로 계측되며 트럭 시간, 정지 비용이나 작지 지각률과 동일하지 않다. 정확한 디지털 곡선 원자료와 각 평균의 재실행 신뢰구간은 이번 조사에서 **not found**.

### 4.3 TWF 논문 실험에서 추출한 재현 조건

| 항목 | 공개 원문 설정 및 결과 | 출처 |
|---|---|---|
| 기본 규모 | (서버, 배차자)=(100,5),(100,10),(200,10),(200,20) | https://arxiv.org/pdf/2008.00793 , 4절 Fig. 3–4 |
| 한 실행 길이 | 10^5 슬롯 | https://arxiv.org/pdf/2008.00793 |
| 입력 | 배차자별 Poisson(λ), 서버별 기하 서비스 가능 수 | https://arxiv.org/pdf/2008.00793 |
| 부하 정의 | ρ=Mλ/[N·μ/(1−μ)] — 저자 기하분포 모수 표기(분포 구현에서 평균 일치 확인) | https://arxiv.org/pdf/2008.00793 |
| 고부하 꼬리 | ρ=0.99, 응답시간 CCDF 비교 | https://arxiv.org/pdf/2008.00793 , Fig. 4 |
| 중앙 비교 | 분할 가능한 경우 중앙 water filling(CWF)과 분산 정책 비교 | https://arxiv.org/pdf/2008.00793 |
| 완전 정보 결과 | 시험한 시스템에서 TWF의 평균/꼬리 성능 개선, 고부하에서 격차 확대 | https://arxiv.org/pdf/2008.00793 |
| 부분 정보 | 매 라운드 끝 임의 η 비율 서버를 조회; (N,M)=(100,10), ρ=0.99에서 η 증가와 응답시간 감소 관찰 | https://arxiv.org/pdf/2008.00793 , 5절 Fig. 5 |
| 강건성 시험 | 로그정규 heavy-tail 도착, 서버 500 규모 추가 | https://arxiv.org/pdf/2008.00793 , 부록 C |
| 원본 실행 데이터·저자 시뮬레이터 링크 | not found | https://doi.org/10.4230/LIPIcs.DISC.2020.14 ; https://arxiv.org/pdf/2008.00793 |

이 결과는 정보 역설이 불가피하다는 주장을 반박한다. 분산 결정을 함께 고려하는 규칙에서는 더 좋은 정보가 도움이 되었다. 반면 모든 시스템·모든 배차 방식에서 정보 정확도 증가가 유익하다는 보편 결론도 아니다. TWF의 강한 안정성 증명은 논문 부록 B의 허용 도착률, 동질 서버 및 해당 알고리즘 조건에서 읽어야 한다. 물류에 대한 직접 안정성 정리는 **not found**.

### 4.4 오래된 정보와 신규 배치 즉시 기록

Mitzenmacher(2000)는 지연된 큐 상태를 가지고 목적지를 선택하는 계를 분석했다. 전역 최소로 동일 방향을 선택하는 방식이 오래된 상태에서 역효과를 낼 수 있으며, 소수의 무작위 표본을 사용하는 방식이 여러 조건에서 견고했다. 특히 중앙 게시판에서 신규 배정은 즉시 증가시키고 완료에 의한 감소는 주기적 업데이트에서 반영하는 record-insert 방식은 TAKT의 잠정 예약과 직접적인 구조적 유사성이 있다. 출처: https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf , Fig. 1, Fig. 4 및 record-insert 절.

[확립/관찰] Lipshutz(2019)의 짧은 연구 문제 논문은 메시지 지연과 작업 이동 지연을 구분하고, JSQ의 지연 정보 성능 문제를 지적한다. 그러나 기존 정리의 정상정보 가정을 없애고 일반 정책의 최적성을 증명한 논문은 아니다. https://doi.org/10.1287/stsy.2019.0045 .

### 4.5 진동과 임계 지연: 지연 미분 방정식

[확립: 특정 선택 모형] Pender, Rand, Wesson(2017)의 두 대기열 유체 모형을 일반적인 선택 민감도 β를 포함해 다시 쓰면 다음과 같다.

$$\dot q_1(t)=\Lambda\frac{e^{-\beta q_1(t-\tau)}}{e^{-\beta q_1(t-\tau)}+e^{-\beta q_2(t-\tau)}}-\mu q_1(t),$$
$$\dot q_2(t)=\Lambda\frac{e^{-\beta q_2(t-\tau)}}{e^{-\beta q_1(t-\tau)}+e^{-\beta q_2(t-\tau)}}-\mu q_2(t).$$

Λ는 총 유체 도착률(작업/time), μ는 1/time인 개별 작업 이탈 계수, q_i는 작업량, β는 1/작업 단위, τ는 정보 지연(time). 원 논문 지연 정보 모형의 정규화는 β=1이다. 이는 M/M/1 고정 서비스 능력의 식이 아니라 q에 비례한 이탈을 갖는 유체 모형이다. 대칭 정상값 q_i*=Λ/(2μ). 차이 x=q_1−q_2에 대해 exp/logit을 1차 전개하면

$$\dot x(t)=-\mu x(t)-a x(t-\tau),\quad a=\Lambda\beta/2.$$

특성방정식 s+μ+a e^{-sτ}=0. a>μ일 때 허수근 s=iω에서

$$\omega=\sqrt{a^2-\mu^2},\quad
\tau_c=\frac{\arccos(-\mu/a)}{\sqrt{a^2-\mu^2}},\quad T_c=\frac{2\pi}{\omega}.$$

ω는 rad/time, τ_c와 T_c는 time. 대칭 평형이 작은 지연에서 국소 안정이고 첫 임계점에서 안정성이 변할 수 있다. a≤μ이면 이 선형화의 유한 양의 임계 지연이 없다. 임계값을 넘는다고 모든 초기조건/실제 물류가 동일한 진폭의 주기를 갖는다고 결론 내리지 않는다. 원 논문 부록 A의 임계 지연 유도: https://doi.org/10.1142/S0218127417300166 ; https://www.academia.edu/47805285/Queues_with_Choice_via_Delay_Differential_Equations . 확률적 극한 후속: https://doi.org/10.1287/moor.2019.1024 .

[제안/자체 계산] μ=1/time, a=2/time라면 ω=√3, τ_c≈1.2092 time, T_c≈3.6276 time. 이 수치는 무차원 예제의 계산값이다. 이를 30초 틱에 곧장 대응하면 안 된다. 물류판의 β·μ 추정이나 해당 식의 적합성은 **not found**. 임계 지연 탐색이라는 실험 개념만 차용한다.

Novitzky et al.의 변화율 정보 연구는 보정이 지나치면 반대로 진동을 유발할 수 있음을 보여준다. Lakrad et al.은 다차원 선택 계에서 진동의 진폭·빈도·상대 위상을 다룬다. 따라서 평활화/미분 보정을 일률적으로 채택하거나 장기적으로 안정하다는 이유만으로 진동이 없다고 해서는 안 된다. https://doi.org/10.1007/s11134-020-09657-9 ; https://doi.org/10.1137/20M1334358 .

### 4.6 실제 TCP incast는 비유이지 같은 현상이 아니다

[확립/실증] Vasudevan et al., ACM SIGCOMM 2009는 동기화된 다수의 네트워크 송신이 유한 스위치 버퍼를 압박하면서 TCP 타임아웃과 처리량 손실을 만드는 현상을 실험했다. 논문 기관 초록에는 특정 동기화 워크로드에서 처리량 감소가 최대 90%로 보고된다. 이는 네트워크 조건의 측정이며 자동차 도크의 처리량 감소율이나 지각 비용으로 옮겨서는 안 된다. https://www.pdl.cmu.edu/ftp/Storage/sigcomm147-vasudevan_abs.shtml .

물류에서의 대응은 다음 두 가지로 분리한다. (i) 점수 관측이 동기화되어 같은 목적지·품목에 대한 결정을 집중시키는 assignment incast, (ii) 실제 트럭들이 같은 도크 시간대에 도착하여 대기를 늘리는 arrival incast. 첫째가 있어도 ETA가 분산되면 둘째는 없을 수 있다. 반대로 첫째가 없어도 운행 지연이나 도크 예약 실패로 둘째가 생길 수 있다. [제안] S1/S2의 배차 쏠림과 S11의 버퍼 포화를 따로 참고한다.

## 5. 공개 알고리즘·벤치마크·재현 자료

| 자료 및 기관/저자 | 열람 확인 | 재현에 쓸 부분 | 제한/판정 |
|---|---|---|---|
| LocalShortestQueue, Vargaftik/Keslassy/Orda 논문 공개 코드 | https://github.com/LocalShortestQueue/LocalShortestQueue ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/Dispatcher.cpp ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/main.cpp ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/LICENSE | C++ 다중 배차자, JSQ, POC, JIQ, LSQ, 난수 도착. MIT License(2020). 직접 파일 내용 확인 | 빌드/실행 및 난수 재현성은 검증 안 함 |
| TWF 알고리즘 공개 원문, Goren et al. | https://arxiv.org/pdf/2008.00793 ; https://doi.org/10.4230/LIPIcs.DISC.2020.14 | 알고리즘 1, 4절, 분할/비분할 확률 해, 실험 설정 | 독립 공개 저자 실행 저장소/정확한 원시 트레이스 not found |
| Mitzenmacher 지연 큐 | https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf | 주기적 업데이트와 record-insert 비교, 기준 생성기 | 저자 원시 실행 코드 not found |
| Power of two choices | https://www.mathnet.ru/eng/ppi298 ; https://www.cs.colby.edu/courses/F17/cs231-labs/Mitzenmacher-2Choices-TPDS2001.pdf | 평균장 tail 식을 회귀 검증 기준으로 | 즉시 최신 큐·동질 서버 모형이므로 물류 직접 검증 아님 |
| Envoy 공식 정책 | https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/load_balancing/load_balancers | 활성 요청수와 P2C 운영 참고 | 차량 예약·물류 수요 데이터 없음 |
| Google Borg ClusterData2019, John Wilkes | https://github.com/google/cluster-data/blob/master/ClusterData2019.md ; https://github.com/google/cluster-data | 2019년 5월 8개 셀의 작업·자원 사용 자료, CC-BY, BigQuery 접근 | 동시 배차자의 개별 스냅샷 및 모든 후보 점수 재구성 가능 여부 not found |
| Alibaba Cluster Trace Program | https://github.com/alibaba/clusterdata | 2018 클러스터의 8일·약 4,000기계 및 DAG 자료 등 실제 부하의 도착 패턴 후보 | 물류 목적지/부품·예약 충돌 데이터 아님; 실제 자료 다운로드·가공 미수행 |
| Li & Lim PDPTW, SINTEF 벤치마크 | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ | 약 100~1,000 tasks 규모의 집하·배송 쌍과 시간창 검증 | 차량 수/거리 계층 목적. TAKT 장부 및 트랙터-트레일러 축중·실제 다중 배차 로그의 검증 자료는 아님 |
| paolomandica/DC-load-balancing-simulator | https://github.com/paolomandica/DC-load-balancing-simulator | Python 기반 Pod-d, JBT-d, JSQ 비교를 표방하는 추가 후보 | 다중 배차자와 지연 업데이트 지원, 라이선스 및 구현 상세 not found; 참고 후보만 |

LSQ의 저자 코드에서 Dispatcher.cpp는 Poisson 도착을 생성하고, POC_Dispatcher는 후보의 최단값과 동점 난수를 사용하며, LSQ_Dispatcher는 국소 heap의 최소값 및 업데이트 기능을 사용한다. main.cpp 앞부분의 rnd_sim은 한 슬롯 안에서 모든 배차자의 도착을 생성하고 목적지를 선택한 다음 실제 작업을 넣는다. INCAST 매크로에서 목적지별 반복 횟수의 최댓값을 기록하는 함수 max_repeating을 사용한다. 직접 열람한 코드 출처: https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/Dispatcher.cpp ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/main.cpp . 주의: 이 코드의 rnd_sim 앞부분은 도착량 0인 배차자도 목적지 배열에 포함할 수 있으므로 TAKT의 활성 배차자 쏠림 지표에 그대로 복제하지 않는다. MIT 조건은 원본 저작권 및 라이선스 고지를 유지하도록 한다: https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/LICENSE .

직접 사용 가능한 공개 자동차 인바운드 다중 배차자 트레이스 중 (스냅샷 rev, 모든 차량 후보, 품목 부족량, 확정 전후 예정수량, 예약 상태, 실제 하역)까지 짝지어 있는 자료: **not found**. 공개 클라우드 trace는 외부 도착의 시간 패턴만 재사용할 수 있고, 관측되지 않은 배차자나 스냅샷을 만들어내면 합성 데이터로 표시해야 한다.

### 5.1 재현 가능한 큐 벤치마크 생성기

[제안] 저자 모형을 축소한 독립 생성기를 다음대로 만든다. 이 제안의 수치는 문헌 설정을 참고한 실험 격자이지 검증된 물류 계수 범위가 아니다.

- 순차 단위 JSQ, 다중 JSQ-stale, LSQ-record-insert, 중앙 water filling, TWF, P2C, weighted random을 비교.
- N=100/200, M=5/10/20; 기준 ρ=0.5/0.8/0.95/0.99; T=100,000 슬롯(원문 규모를 포함한 자체 선택). N=2,4의 작은 단위 시험을 별도 수행한다.
- Poisson 도착 a_m(t)와 기하 서비스 s_i(t)를 모든 팔에 공통 사전 생성. P(S=k)=(1−p)p^k, k=0,1,...이면 평균 p/(1−p). 원하는 평균 μ_i에 대해 p=μ_i/(1+μ_i)로 맞춘다. 라이브러리 geometric이 1부터 시작하면 1을 빼야 한다. 이 식은 생성기 정의이며 저자 구현의 정확한 난수 API와 동일하다는 주장이 아니다.
- 지연 d=0,1,2,4,8 슬롯(선정된 시험 값), 주기적 polling과 고정 지연을 분리한다. 도착·서비스·동점 난수 스트림을 분리한다.
- 이벤트 순서: 도착 생성 → 관측 제공 → 후보 결정/잠정 기록 → 배정 확정 → 서비스 → 상태 기록. 동일 슬롯 서비스와 신규 배정 순서를 모든 팔에서 맞춘다. LSQ의 비분할 배치와 단위 작업 분할 모형을 별도로 실행한다.
- 기준 모형에서는 정상상태 tail 식·평균 지연을 검사, 다중 모형에서는 incast, 평균, p95/p99 응답시간과 큐 총량을 비교한다. warm-up·종료 미완료 처리·분모를 명시한다.

출처/기준: https://arxiv.org/pdf/2008.00793 ; https://arxiv.org/pdf/2003.02368 ; https://www.mathnet.ru/eng/ppi298 ; https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf .

### 5.2 실제 계산한 최소 예제: 동일 점수, 다른 가시성

[자체 계산, 외부 실증 아님] Python으로 아래 결정적 큐 모형을 직접 실행했다. 서버 2개(A,B), 초기 Q=(0,1), 매 슬롯 작업 4개, 서버별 서비스 가능량 3개, 총 부하 4/6=2/3, 24 슬롯. 점수는 -Q_i로 고정하고 동점이면 A. atomic은 매 작업 이후 현재 잠정 큐를 증가시킨다. stale은 4개 작업이 같은 관측을 보고 독립적으로 같은 최고를 택한다. coordinated는 d 슬롯 전 큐를 관측하더라도 회차 내에서는 잠정 갱신을 공유한다. 이 예에서 atomic(실제 최신)과 coordinated(d=0)는 동일 알고리즘이다. 서비스는 모두 배정 후 실행. 실제 물류와 무관한 수학적 회귀 시험이다.

    def simulate(mode, d=0, T=24):
        hist = [(0, 1)]
        alloc = []
        for t in range(T):
            read = list(hist[t if mode == "atomic" else max(0, t-d)])
            g = [0, 0]
            for _ in range(4):
                j = min(range(2), key=lambda i: (read[i], i))
                g[j] += 1
                if mode != "stale":
                    read[j] += 1
            alloc.append(g)
            hist.append(tuple(max(0, hist[-1][i]+g[i]-3)
                              for i in range(2)))
        z = [(a-b)/4 for a,b in alloc]
        hhi = sum((a/4)**2+(b/4)**2 for a,b in alloc)/T
        qmean = sum(sum(q) for q in hist[1:])/T
        tv = sum(abs(z[i]-z[i-1]) for i in range(1,T))/(T-1)
        flips = sum(z[i]*z[i-1]<0 for i in range(1,T))/(T-1)
        return hhi,qmean,tv,flips

| 모드 | 관측 지연 슬롯 | 평균 HHI | 슬롯 종료 평균 총 큐(작업) | 배분차의 평균 절대 변화 | 인접 슬롯 부호 반전 비율 |
|---|---:|---:|---:|---:|---:|
| atomic(=coordinated d=0) | 0 | 0.505208 | 0 | 0.021739 | 0 |
| stale | 0 | 1 | 1 | 2 | 1 |
| coordinated | 1 | 0.510417 | 0 | 0.021739 | 0 |
| stale | 1 | 1 | 1.5 | 0.956522 | 0.478261 |
| coordinated | 2 | 0.515625 | 0 | 0.021739 | 0 |
| stale | 2 | 1 | 2 | 0.608696 | 0.304348 |
| coordinated | 4 | 0.526042 | 0 | 0.021739 | 0 |
| stale | 4 | 1 | 3.75 | 0.347826 | 0.173913 |

예시 초기 4회 할당:

| 슬롯 | atomic 배정(A,B) | stale d=0 배정 | stale d=0 서비스 후 Q | stale d=1 배정 |
|---:|---|---|---|---|
| 0 | (3,1) | (4,0) | (1,0) | (4,0) |
| 1 | (2,2) | (0,4) | (0,1) | (4,0) |
| 2 | (2,2) | (4,0) | (1,0) | (0,4) |
| 3 | (2,2) | (0,4) | (0,1) | (0,4) |

HHI의 분모는 슬롯당 총 4개 작업, qmean의 분모는 24, 변화량과 반전 분모는 인접 23쌍. 반전율만 보면 지연이 커질수록 좋아 보일 수 있으나 큐 총량은 악화된다. 주기가 길어지므로 여러 진동 지표가 필요하다는 예다. 단 한 사례이므로 임계 지연의 보편적 추정 또는 통계적 실증이 아니다. 소스 기반 모형과 자체 코드의 구분: https://arxiv.org/pdf/2008.00793 ; https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf . 위 숫자는 이 코드의 직접 계산 결과이며 원문 수치가 아니다.

## 6. 물리적 적재·정차점 검증은 별도 불변조건

[제안] 큐 분산은 배송의 법적·물리적 타당성의 대체물이 아니다. 사용자 요청에 따라 수송을 화물, 트레일러, 트랙터, 정차점으로 분리한다. 표준 벤치마크의 시간창/집하배송 쌍 참고: SINTEF Li & Lim https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ . 내부 운행 규칙 및 비용은 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md 에 따른다. 아래 식은 TAKT 테스트용 정의이며 공개 논문의 차량 적재 실측식이 아니다.

| 자원 | 검증 상태 | 다른 자원과 구별되는 속성 |
|---|---|---|
| 화물 shipment | 공급지, 목적지, 품목·수량, 질량 kg, 부피 m³, 집하 가능시간, 인도시간, 예약 ID | 같은 차량에 여러 화물이 실려도 ID와 도착 수량을 독립 기록 |
| 트레일러 | 적재 가용량, 종류, 연결/분리, 위치, 축별 하중, 실물 화물 목록 | 트랙터가 교체되어도 화물은 트레일러에 남을 수 있음(해당 기능이 엔진에 존재할 경우) |
| 트랙터·운전자 | 위치, 운행시간, 휴식, 결합 상태, 호환성, 가용시간 | 트랙터/운전자 변경을 화물의 실제 입고로 해석 금지 |
| 정차점 stop | 시설, ETA/실제 도착, 서비스 시작/완료, 수량 변화, 도크, 자원 예약 | 각 stop 이후 남은 경로와 타임라인 다시 검증 |

트레일러 분리/결합, 실제 축별 하중 검증, 도크 슬롯 예약이 현재 엔진에서 지원되는지 각각 **not found**. 현행 엔진에서 구현된 법규 및 적재 제약을 세 팔 모두 동일하게 적용한다. 지원하지 않는 기능은 별도 개발 과제로 표시한다.

정차점 s에서 품목 k의 적재량 변화:

$$L_{vks}^{+}=L_{vk,s-1}^{+}+P_{vks}^{pickup}-D_{vks}^{delivery}\ge0.$$

실제 pickup 이전에는 해당 화물 delivery 불가. 각 정차점 이후

$$\sum_k m_k L_{vks}^{+}\le W_v^{max},\qquad\sum_k vol_k L_{vks}^{+}\le V_v^{max}.$$

m_k kg/개, vol_k m³/개, W_v^max kg, V_v^max m³. 이 두 식만으로 3차원 배치·축중·고정·호환성을 증명하지 못한다. 축 하중 및 실제 배치 제약은 기존 적재 검사기로 별도 통과해야 한다.

$$a_{v,s+1}\ge b_{vs}+service_{vs}+travel_{v,s,s+1},\qquad b_{vs}\ge\max(a_{vs},e_s).$$

a는 도착 틱, b는 서비스 시작 틱, e_s는 시간창 시작, service/travel은 틱. hard latest time l_s가 있다면 기존 기준(서비스 시작 또는 완료)에 맞춰 b≤l_s 또는 b+service≤l_s. 확정 입고예정의 ETA는 인도 완료 시각을 사용한다. 휴식, 도크 대기, 교통 지연은 기존 엔진 계산을 따른다. 법적 운행시간의 실제 검증 결과/수치 범위는 이 연구의 대상이 아니며, 브리프의 모델 규칙 외 독립적인 물류 판 검증은 **not found**.

반례 fixture: A에서 집하한 X를 B에서 인도하고 C에서 Y를 집하하는 투어의 경우 B 인도 전 X는 다른 차량의 실물 재고가 아니다. B에서 X 인도 후 용량이 비더라도 C의 새로운 화물은 ETA와 집하 가용량이 맞아야 한다. 트랙터가 바뀌는 이벤트는 그 자체로 공장 입고를 발생시키지 않는다. 동일 법규·용량으로 순차/배치/조정 팔을 통과시킨다.

## 7. 계측과 진동 지표

### 7.1 기록 계약

[제안] 기존 판을 건드리지 않는 계측을 먼저 추가한다. 동일한 seed·기준판에서 계측 on/off의 행위·비용·작지·위반 해시를 비교한다. 이벤트 로그에 최소 다음 필드를 포함한다.

| 이벤트 | 필수 기록 |
|---|---|
| SnapshotRead | run/board/seed, tick, event_seq, dispatcher, vehicle, read_rev, source_tick, 현행 가용 재고·확정 예정·잠정 예정 해시 |
| CandidateScored | decision_id, candidate_id, 투어 정차점 순서, 목적지-품목-수량-ETA 벡터, 점수 총합과 항별 기여, 입력 상태 버전, 실행가능성 및 제외 이유 |
| Intended | 선택 후보, 동일 스냅샷 그룹 ID, 동점/난수 키, 읽은 예약 버전 |
| ReserveAttempt | 기대 버전과 실제 버전, shipment/tractor/trailer/stop ID, 예약 전후 자원 벡터 |
| Commit/Reject/Retry/Cancel | 성공 여부, 충돌 키, 이유, 커밋/공표 버전, 재평가 여부, 시각 |
| Pickup/Arrive/Unload | 실제 수량, 실제 시각, ETA 오차, 도크/트랙터/트레일러 상태, 실패 여부 |
| Demand/Consumption/Production/OrderClose | 외생 수요 ID, 소비, 생산, due tick, 실제 close, 비용 발생 항목 |

같은 작지의 외생 수요 이벤트와 내생적 생산 결과를 분리한다. 내부 기록은 계측을 다음 작업으로 제안하고 있으나 위 상세 필드는 본 보고서 제안이다. 내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md . 외부 유추: https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/main.cpp .

### 7.2 쏠림·중복·도크 압력의 정의

[제안] 지표는 비용 장부가 아닌 진단 관측값이다. 그룹 C에서 실제로 배정 의도를 가진 활성 결정 수 M_C>0, 목적지 그룹 j를 택한 수 n_j. 차량 하나가 여러 stop이면 '첫 임계 인도 목적지' 같은 사전 정의한 주목적지를 사용하거나 stop 단위 분석을 별도로 한다. 두 단위를 섞지 않는다.

$$I_C=\max_j n_j/M_C,\qquad HHI_C=\sum_j(n_j/M_C)^2.$$
$$PC_C=\frac{\sum_j n_j(n_j-1)}{M_C(M_C-1)}\quad(M_C\ge2).$$

I_C는 최대 점유 비율, HHI는 집중도, PC는 무복원으로 두 결정을 뽑았을 때 같은 그룹일 확률. n_j가 배정 차량 수일 때 모두 무차원. M=0이면 NA, PC는 M<2이면 NA. 의도/확정/실제 인도별로 각각 계산한다. 후보 다양성이 없는 집합은 구분하여 보고한다. 일반 LSQ 원문의 incast 최대 빈도 계측과 공개 코드가 근거: https://arxiv.org/pdf/2003.02368 ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/main.cpp . HHI/PC의 위 세부 정의는 보고서 제안이다.

품목별 고정 시한 h에 대해 기존 확정 예정량을 반영한 D_j^0와 실제로 새로 확정한 q_j^C를 이용하여

$$E_j^C=[q_j^C-D_j^0]_+,\quad R_j^C=\frac{E_j^C}{q_j^C}\quad(q_j^C>0).$$

E는 수량, R은 무차원. 서로 다른 품목 kg/개를 무의미하게 합하지 않는다. 집계할 때는 동일 단위군, BOM kit 환산, 또는 사전 고정한 가치 가중치를 사용한다. R은 선택한 시한의 초과이고 미래 수요를 못 쓰는 낭비율과 같지 않다. 단일 집하 묶음·필수 최소적재, 기존 강제경로 등의 합법적 불가피 초과는 별도 태그로 기록한다. 공급지/트레일러의 이중 예약 수량 및 중복 shipment_id는 물리 불변조건 위반으로 별도 기록한다.

추가로 동일 동결 상태에서 첫 차량 이후 점수 재계산을 수행해, 두 번째 차량의 동일 후보 점수가 하락했는지, 새 최고 후보와 달라지는지 관측한다. 점수 변화 ΔV=V(r;P=0)−V(r;P=P_previous). 이전 차량의 효과가 없는 경우는 0, complementarity 때문에 음수도 가능. 후보별 단위는 엔진 점수. 모든 평가 후보에 전역 최적성을 요구하는 것이 아니라 실제로 앞선 예약을 고려했으면 바뀌었을 선택을 찾는 진단이다.

도크 g와 시간 구간 b의 예상 서비스 수요:

$$L_{gb}=\sum_{r,s:\,dock(s)=g} x_r\,|[b_{rs},b_{rs}+service_{rs})\cap b|,\qquad
P_{gb}=\frac{L_{gb}}{c_g|b|}.$$

L은 도크-틱, c_g는 병렬 처리 가능한 도크 수, |b|는 구간 길이(틱), P는 예상 압력 비율(용량이 0이면 NA/별도 폐쇄 처리). 실제 도크 대기 W_{rs}=service_start−arrival [tick]. 최대/분위수와 1인도당 평균 대기(분모 실제 도크 도착 건수)를 분리한다. 대기열이 있다고 예약 위반은 아니며, hard slot 예약 충돌인지도 별개다. 네트워크 incast와 구조적 유추: https://www.pdl.cmu.edu/ftp/Storage/sigcomm147-vasudevan_abs.shtml .

### 7.3 시간상의 진동

[제안] 동일 길이 시간 bin을 모든 팔에 사용한다. a_j(b)는 해당 bin에서 확정된 인도량 또는 차량 수, u_j(b)=a_j(b)/Σ_j a_j(b). 합계 0인 bin은 집중 지표를 NA로 두되 비활성 빈도는 별도 보고한다. 분석 대상 두 그룹의 차이 z(b)=u_A(b)−u_B(b), 일반 K그룹에서의 총변동은

$$TV=\frac1{|\mathcal{B}|}\sum_{(b-1,b)\in\mathcal B}\frac12\sum_j|u_j(b)-u_j(b-1)|.$$

B는 유효 인접 bin 쌍, 1/2는 총변동 거리이므로 0~1. 두 그룹 z의 별도 변화 지표 TV_z=Σ|z(b)−z(b−1)|/|B|는 0~2(앞 예제 표는 이 값). 부호 반전률

$$Flip=\frac{\sum_{(b-1,b)\in\mathcal B}1\{z(b)z(b-1)<0\}}{|\mathcal B|}.$$

0은 중립으로 처리하고 분모는 모든 유효 인접 쌍. 강도는 sqrt(mean((z−mean z)^2)), 각 그룹의 최대 부족/평균 부족, 평균 총 미충족 수량을 함께 본다. 동일 시간 간격 연속 자료에 한해

$$ACF_j(\ell)=\frac{\sum_{b=\ell}^{B-1}(z_b-\bar z)(z_{b-\ell}-\bar z)}
{\sum_{b=0}^{B-1}(z_b-\bar z)^2}.$$

분모 0이면 NA. 비활성/결측이 있으면 사전 정의한 연속 구간만 사용하고 결측 삭제로 시간축을 압축하지 않는다. 스펙트럼은 평균과 알려진 외생 주기 성분을 분리한 뒤 DFT 또는 주기도를 비교한다. 최대 유의 피크의 주기=bin 길이/frequency(cycles/bin). 한 판이 약 8.6일인 조건에서 매우 느린 주기는 충분한 반복을 관측할 수 없으므로 진동 지속성은 not found/불충분으로 표시할 수 있다.

외생 교대·수요 진동이나 도크 주기와 구분하려면 동일 수요 로그, 동일 사건 조건에서 정책별 차이를 보아야 한다. 진동 모델의 근거 https://doi.org/10.1142/S0218127417300166 ; https://doi.org/10.1137/20M1334358 . 위 세부 지표는 TAKT 계측 제안이다.

## 8. 실제 엔진 실험 설계: 점수는 그대로, 상태 가시성만 조작

### 8.1 가설과 사전 등록

- H0-mech: 현행 엔진에서 동일 스냅샷을 이용한 활성 결정 사이의 의미 있는 누락된 입고예정이 존재하지 않거나, 그 누락을 수정해도 선택과 목적지 압력이 달라지지 않는다.
- H1-mech: 누락된 예정 입고 때문에 재평가 시 달라질 결정이 관측되고, 원자/조정 방식이 중복 목적지 압력을 줄인다.
- H1-osc: 단순 집중을 넘어 시간상 부족 그룹·배정 그룹이 교대로 바뀌고, 지연의 제어와 조정이 그 진폭·큐·비용을 줄인다.
- H1-econ: 동일 평가 장부와 판정 계약에서 정책이 경제적으로 채택 가능하다. 기계적 개선이 H1-econ을 자동 충족하지 않는다.

실험 전 기존 commit/hash, 판, 시드 집합, 배차 후보 생성 규칙, 점수 함수 hash, 경로 타당성, 수요·고장·교대 외생 입력, 계획된 H, 판정 계약과 분석 스크립트를 봉인한다. 기존 계약의 구체 비용 비열등 한계 및 OTIF margin 수치: 이번 접근에서 **not found**; 임의로 대체하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 메커니즘 비교 근거: https://arxiv.org/pdf/2008.00793 ; https://arxiv.org/pdf/2003.02368 .

### 8.2 비교 팔

| 팔 | 점수 상태 | 선택 및 예약 순서 | 목적 |
|---|---|---|---|
| E0 현행(계측만) | 실제 코드 그대로 | 기존 순서 | 현재 문제가 존재하는지 먼저 측정 |
| A 원자 순차 | 최신 확정 및 모든 이전 잠정 선택 반영 | 차량 순서 사전 고정; 각 차량 점수 재계산 후 원자 예약 | 기준 메커니즘 |
| B 의도적 stale batch | 공통 동결 스냅샷 X(t−d); 같은 batch의 신규 예약 불포함 | 모든 후보 평가·의도 먼저, 이후 동일 순서로 hard feasibility 검사/확정 | 양성 대조, 숨은 동시 배차의 스트레스 |
| C coordinated batch | B와 동일한 물리 관측 X(t−d), 조정 단계에서 선택될 투어의 신규 잠정 예약 P를 공동 반영 | 후보 평가 병렬 가능; 공동 임시 상태에서 같은 V로 재평가; 실제 커밋 검증 | 동일 지연에서 예약 공유 효과 |
| D 선택적 P2C | C 또는 B와 동일한 관측 방식, 후보 표본만 무작위 두 그룹으로 제한 | 별도 명시적 대안 팔 | 정보 정확도/탐색 범위와 집중의 trade-off |

A/B/C 모두 점수 식, 비용 장부, 후보 생성과 물리 실행 검사를 보존한다. A에는 실제 관측 지연 0의 순차 기준뿐 아니라 A_d(물리 관측 d 지연, 직전 확정 예약 즉시 공유)도 둔다. 실제 상태의 hard safety/availability 검사에 오래된 상태를 사용하는 팔은 만들지 않는다. B에서 오래된 점수로 같은 물리 자원을 요구해 실패할 경우 reject/wait/retry 정책을 사전 지정해 전 팔에 동일 적용한다. B의 commit 과정에서 자동으로 모든 목적지 점수 재평가가 일어난다면 B가 사실상 A로 변하므로 의도 로그와 최종 commit 로그 모두 보고한다. 불법/이중 적재를 일부러 실행시키지 않는다.

B와 C의 점수 함수 자체는 동일하지만 상태 입력의 정보가 달라진다. C에 별도의 집중 페널티·전역 목적을 추가한다면 C'로 구분한다. D의 표본 축소는 정책을 바꾸는 대안이므로 A/B/C의 동시성 인과 추정과 혼합하지 않는다. 근거 및 유추: https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf ; https://arxiv.org/pdf/2008.00793 .

### 8.3 제어 지연과 실험 격자

[제안, 문헌으로 보정된 값 아님] 현재 30초 틱의 기준으로 다음 값을 우선 단위 시험한다.

| 변수 | 실험 값 | 의미 |
|---|---|---|
| 관측 지연 d | 0,1,2,4,8,16틱(0,0.5,1,2,4,8분) | 재고·입고예정의 관측 나이 |
| 동시 batch B | 1,2,4,8, 실제 동시 활성 차량 수 | 같은 결정 경계에서 읽는 차량 수; 인위적 8이 실제 차량보다 크면 생략 |
| 공표 지연 l | 0,1,2,4틱 | 다른 배차자에게 예약 공개까지 지연; 물리 커밋은 원자적으로 유지 |
| 업데이트 방식 | 매 결정, 매 틱, 고정 간격, 고정 지연 | polling과 transport delay 구별 |
| 수요/도크/차량 | 기준판 값 그대로 | 기존 외생 수요와 법규 유지 |
| 시드 | 기존 봉인 시드, 예비 15쌍 및 별도 검정력 기반 확인 시드(15는 제안) | 정책 쌍 내 공통 난수, 시드 간 독립 |

전 격자를 처음부터 모든 판에 시행하지 않는다. (i) 로그만/E0; (ii) 동일 순간 체크포인트의 분기 replay; (iii) EU-LEIPZIG에서 A/B/C와 d=0,2,8 및 활성 집합 크기별; (iv) 발견된 효과가 있을 때 나머지 지연과 다판 확증. 지연 주입은 점수에서 읽는 스냅샷에만 적용하여 실제 공급·공장 상태와 물리 운행시간을 바꾸지 않는다. 물리 이동 지연에 대한 민감도는 기존 노선 시간을 바꾸는 별도 대안 실험이다.

실제 seed 하나를 공유해도 정책 때문에 난수 호출 횟수가 달라질 수 있으므로 외생 수요/고장/도로 이벤트를 독립 스트림 또는 엔티티·사건 ID로 고정한다. 정책 자체의 난수는 별도 스트림에서 뽑는다. 한 시드에서 선택 결과가 달라진 뒤에도 외생 이벤트의 ID·시각·량이 일치하는지 검사한다. 실제 엔진의 CRN 스트림 구현은 **not found**. 연구 비교와 판 길이 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 큐 논문의 슬롯별 비교 기반 https://arxiv.org/pdf/2008.00793 .

### 8.4 작지·장부·법규를 고정한 결과 평가

프로젝트의 현재 장부 정의를 사용한다(원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ).

$$J=J_{idle}+J_{late}+J_{truck}+J_{inventory}+J_{other}.$$
$$J_{idle}=\sum_{p,t=0}^{H-1}c^{idle}_{pt}\,1\{\text{엔진의 현행 자재 부족 정지 조건}\}.$$
$$J_{late}=\sum_{o:\,C_o\le H,\;o\text{가 현행 규칙상 닫힘}}r_o q_o[C_o-d_o]_+.$$

c_idle: 비용/틱, r_o: 비용/(수량·틱), q_o: 작업 지시량, C_o와 d_o: 종료와 납기 틱. 실제 코드의 H 경계 포함/제외는 기존 구현에 맞춘다. J_truck은 임금·연료·감가·마모 등 기존 항, J_inventory 등도 기존 정의와 단가를 유지한다. 계측을 위한 중복량·HHI·P를 J에 더하지 않는다.

$$OTIF=\frac{|\{o:d_o\in[0,H],\ C_o\le d_o,\ \text{현행 완료조건 충족}\}|}{|\{o:d_o\in[0,H]\}|}.$$

분모 0이면 NA; 실제 코드의 기간 경계를 우선한다. 프로젝트 브리프에서는 납기 내 작지 완료 비율로 정의한 지표다. 외부 일반 OTIF의 다른 정의로 바꾸지 않는다.

종료 시 미완료 작지의 지각 비용이 빠지는 현행 장부 의심 사항을 통제하기 위해 보조 지표

$$U_H=\sum_{o:\,open(H)}r_o q_o[H-d_o]_+$$

를 계산 가능하면 함께 출력한다. 이는 기존 장부에 가산하지 않고, 닫히지 않은 작지의 누적 지각을 진단하는 별도 지표다. 부분 수량별 과금이 기존 정책에서 정의되면 실제 수량을 일관되게 적용한다. 기존 미완료 비용 가설 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 이번 X024에서 장부를 고치는 실험은 수행하지 않는다.

추가 결과: 정지 틱, 늦은 완료 작지와 미완료 작지 수, 납기 초과 미완료 수, 공급지별 출고·목적지별 실제 입고, 트레일러/트랙터 가동시간, 빈 운행, 도크 p95/p99 대기, 처리량, 재시도 수, 계산 wall-clock, 물리/법규 위반, 기존 blocked work order의 수 및 새로 생긴 목록. 각각 단위와 분모를 결과 표에 고정한다. p95/p99는 관측한 개별 도착 건수 분포의 표본 분위수이며 미완료 대기는 별도 censor 표기. 전체 평균에서 비활성 틱 포함 여부는 사전 등록한다.

### 8.5 짝 비교 통계

[제안] 시드 i의 동일 조건 A와 B 또는 B와 C에서 결과 차이를 계산한다. 상대비용 Δ_i=100(J_{new,i}−J_{ref,i})/J_{ref,i}, J_ref>0. OTIF 차이=100(OTIF_new−OTIF_ref) %p. 메커니즘 지표는 가능하면 해당 시드의 절대 차이와 상대 차이를 함께 표시하고 0 분모를 NA 처리한다.

$$\bar\Delta=\frac1n\sum_i\Delta_i,\quad
s_\Delta^2=\frac{\sum_i(\Delta_i-\bar\Delta)^2}{n-1},\quad
CI_{95\%}=\bar\Delta\pm t_{n-1,0.975}\frac{s_\Delta}{\sqrt n}.$$

이는 독립 짝 차이에 대한 통상적인 t 구간 정의이며 분포가 심하게 비정규이면 작은 n에서 강건하지 않을 수 있다. 사전 등록한 seed-level paired bootstrap을 보조로 보고한다. 배차 이벤트 수천 건을 독립 시드처럼 취급하지 않는다. 다수의 지연/판/지표를 탐색하는 경우 주가설을 정하고 확증 세트를 독립적으로 두거나 다중 비교 처리를 지정한다. 최소 감지효과는 기존 판정 계약과 엔진 변동으로 정하며 본 조사에서 특정 수치를 검증하지 못했다. 공통 난수 짝 비교의 내부 방식 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 통계식 자체는 정의 및 제안으로 제시하였다.

## 9. 반증 및 채택 기준

### 9.1 메커니즘 반증

| 관측 | 해석 | 다음 조치 |
|---|---|---|
| E0에서 동시 비가시 결정이 없음, 매 차량 최신 예약이 점수에 반영됨 | 이 형태의 동시성 가설은 해당 실행 의미론에서 반증 | 분산 조정 레버를 추가하지 않음 |
| 동시 결정이 있지만 U=0 또는 후보 점수가 영향을 받지 않음 | 중복 부족 점수 메커니즘의 근거 없음 | 정확한 ETA, 보완품, 장부 등 다른 가설 검토 |
| 의도 집중은 있지만 커밋에서 제거됨 | 배차 의도 쏠림은 있으나 실제 압력 원인 아님 | 재시도 비용이 별도 문제인지 확인 |
| 의도와 커밋 집중 모두 높지만 초과량/누락/진동 없음 | 정당한 집중 가능 | HHI만 줄이는 정책 금지 |
| B만 쏠리고 E0/A/C는 동일 | 조작은 현상을 재현했으나 현행 결함 증거는 아님 | 예방 회귀 시험으로 남김 |
| E0/B에서 누락 예약과 중복 압력, C/A에서 개선 | 메커니즘 지지 | 비용 및 서비스 계약 확인 |
| C가 동일 d, 동일 후보·점수의 B보다 중복/진동을 줄이지 못함 | 제안한 조정의 개선 가설 기각 또는 근거 불충분 | 재현성/검정력 확인, 강제 채택 금지 |
| C의 집중은 낮지만 정지·OTIF·비용 악화 | 조정은 작동했더라도 경제적 채택 실패 | 기존 정책 유지, 원인 재분석 |
| 진동 없는 한 번의 수요 급등 | 순간 쏠림이며 지속 진동은 입증 못함 | 별개 사건으로 기록 |

모든 행은 이 보고서가 설계한 반증 계약이며, 실제 엔진 관측 결과가 아니다. 동시 집중과 오래된 정보의 근거: https://arxiv.org/pdf/2008.00793 ; https://arxiv.org/pdf/2003.02368 ; https://doi.org/10.1287/stsy.2019.0045 .

### 9.2 실행 순서와 채택 단계

1. 계측만 추가하고 기준판의 행위/장부 동일성 검증.
2. 동일 틱에서 두 차량이 같은 부족을 볼 수 있는 체크포인트를 찾는다. 없으면 실제 원인 가설 기각.
3. 같은 점수 식으로 동결 재평가와 잠정 예약 재평가를 비교.
4. A/B/C 지연 조작을 양성대조 포함하여 시험. 앞의 단위 큐 예제와 물류 fixture를 자동 회귀 테스트로 사용.
5. 원자 순차가 이미 문제를 해소하면 그것을 기준으로 유지. 실제 처리량/계산 병목이 있어야 배치 조정이나 TWF 계열을 고려.
6. 경제적 채택은 기존 상대 비용 경계, OTIF margin, 새 법규 위반 없음, 새 blocked 작지 없음에 따라 판정. 숫자 미확인인 계약은 새로 임의 설정하지 않음.
7. 실제 E0 결과 및 C의 효과가 없으면 X024를 불채택 또는 미입증으로 기록. 문헌상 가능성이 실제 제품의 결함 증거가 되는 것을 막는다.

## 10. 확인하지 못한 항목, 적용 한계 및 결정 사항

| 항목 | 판정 |
|---|---|
| 자동차 인바운드 물류에서 현재 TAKT와 동일한 kit score 및 시간 의미론을 사용한 다중 배차자 실증 | not found |
| EU-LEIPZIG에서 실제 같은 스냅샷을 이용하는 복수 차량의 로그/코드상의 원자성 | not found |
| 실제 엔진의 A/B/C 실험 결과 및 비용·OTIF 차이 | not found. 위 숫자는 별도 큐 예제만 직접 계산 |
| 차량마다 목적지 입고예정을 score에 반영하는 기존 자료구조와 갱신 위치 | not found |
| 공급지 재고의 예약·해제, 도크·트랙터/트레일러 스왑 실제 구현 | not found |
| 물류판의 최적 지연 임계값, P2C 표본 개수, water-filling 가중치 | not found |
| TWF 저자 공개 시뮬레이터 원본 저장소/원시 CSV | not found |
| LSQ 코드 실행 재현, 실제 공개 클러스터 trace 다운로드·변환 | 미수행 |
| IEEE 원문 직접 URL의 전체 본문/두 arXiv PDF 화면 | 직접 열람 오류; 텍스트 공개 원문·DOI·기관 페이지로 확인 |
| LSQ/TWF 그래프 원자료와 정확한 실험 반복 신뢰구간 | not found |
| 모든 소스의 전체 본문 | 핵심 S1/S2/S4를 중심으로 읽었으며 S3 공개 페이지, 후속 연구는 공개 초록 또는 열람 가능한 일부를 이용 |
| 정량 판정 계약의 비용·OTIF 마진 | not found, 기존 계약 유지 |

내가 별도 선택한 사항: A/B/C 외에 E0·D를 구분하고, 지연 격자와 소형 모형의 값, HHI/PC/TV, ETA 완료 기준, 로그 필드를 제안했다. 이는 사용자가 승인한 엔진 규격이나 문헌의 자동차 산업 권장값이 아니다. 기존 프로젝트의 공개 브리프에 기술된 수량 재고·작지·장부·법규·외생 입력은 변경하지 않았다. 소스 코드를 수정하거나 실제 실험을 수행한 것이 아니다. 이 문서는 연구 라이브러리의 증거와 실험 설계이며 엔진 판정은 보류한다.

## 11. 최종 권고 ↔ 근거 URL 대응표

| 우선순위 / 권고 | 근거 및 검증 범위 | 근거 URL(원문 전체 주소) | 채택/반증 조건 |
|---|---|---|---|
| P0. 실제 배차 함수의 스냅샷·버전·예약 순서부터 계측 | 다중 배차자 문제, 내부 계측 요구 | https://arxiv.org/pdf/2008.00793 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md | E0에서 누락 예약 존재 여부 |
| P0. 의도/확정/실물 인도를 분리 | 신규 배치 기록과 지연 정보, 내부 물류 재고 | https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf ; https://doi.org/10.1287/stsy.2019.0045 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md | 동일 shipment의 상태 전이와 수량 보존 |
| P0. 읽기-평가-예약의 원자 순차 기준을 세움 | 선형화 및 record-insert의 개념적 근거 | https://www.cs.columbia.edu/~wing/publications/HerlihyWing89a.pdf ; https://perso.ens-lyon.fr/loris.marchal/scheduling/Mitzenmacher.pdf | 이미 원자적이고 점수에 예약이 반영되면 이 가설 기각 |
| P1. 기존 점수의 시한별 잠정 입고예정 벡터 재평가 | 중앙/분산 water filling과 BOM 제약을 연결한 자체 설계 | https://arxiv.org/pdf/2008.00793 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md | 동일 점수의 중복 가치가 실제로 변하는지 |
| P1. A/B/C 동일 시드·동일 점수에서 정보 지연만 조작 | 동시 다중 배차, 지연 메시지 문제 | https://doi.org/10.1109/TNET.2022.3220931 ; https://doi.org/10.1109/TNET.2020.2980061 ; https://doi.org/10.1287/stsy.2019.0045 | B의 양성대조, E0의 실제 발생, C의 감소 |
| P1. 중복과 진동을 별개로 계측 | LSQ incast 측정, 지연 분기 연구 | https://arxiv.org/pdf/2003.02368 ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/main.cpp ; https://doi.org/10.1142/S0218127417300166 ; https://doi.org/10.1137/20M1334358 | E/U, HHI, 실제 도크, 진폭, 주기, 외생 수요와 비교 |
| P1. 기존 법규/적재/정차점 제약을 모든 팔에 유지 | 집하배송 시간창 참고 및 내부 판 규칙 | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md | 위반 증가 금지, stop 후 타당성 재검증 |
| P1. 비용·OTIF·종료 미완료를 분리 출력하되 장부 불변 | 프로젝트 기존 장부와 판정 계약 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md | 기존 경제 계약을 통과해야 채택 |
| P2. LSQ 코드로 합성 다중 배차 회귀 시험 | 저자 공개 코드 및 MIT | https://github.com/LocalShortestQueue/LocalShortestQueue ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/Dispatcher.cpp ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/main.cpp ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/LICENSE | 기존 실험의 재현 및 활성 배차자 정의 보완 |
| P2. 분산이 실제로 필요할 때 TWF/LSQ/P2C를 대안 팔로 | TWF의 공동 고려, LSQ 안정성 가정, P2C 큰 계 모델과 운영 사례 | https://arxiv.org/pdf/2008.00793 ; https://arxiv.org/pdf/2003.02368 ; https://www.mathnet.ru/eng/ppi298 ; https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/load_balancing/load_balancers | 원자 기준 대비 통신/계산 이득과 경제 계약 |
| P3. 공개 부하 trace로 외생 입력 스트레스만 생성 | Google·Alibaba 실제 클러스터 공개 자료 | https://github.com/google/cluster-data/blob/master/ClusterData2019.md ; https://github.com/alibaba/clusterdata | 가공과 합성 배차 정보 표시, 차량 물류 실증으로 오인 금지 |
| P3. 물리 도크 incast와 배차 의도 incast 분리 | 실제 TCP 실험의 팬인·버퍼 제약은 구조적 유추 | https://www.pdl.cmu.edu/ftp/Storage/sigcomm147-vasudevan_abs.shtml ; https://arxiv.org/pdf/2008.00793 | 의도/확정/도착/하역 시간에 따른 별도 압력 검사 |
| P3. 진동 완화 필터는 필요성이 확인된 뒤 검토 | 지연 선택, 변화율의 과잉 보정 위험 | https://doi.org/10.1287/moor.2019.1024 ; https://doi.org/10.1007/s11134-020-09657-9 ; https://doi.org/10.1137/20M1334358 | 안정성·진폭·실제 지각/정지 개선을 함께 요구 |

**최종 판단:** 동일 스냅샷으로 인한 부품 쏠림은 연구 문헌과 자체 최소 예제로 가능한 메커니즘이다. 실제 TAKT에서 발생하는지는 not found이며, 단일 원자 배차의 최신 예약 반영 여부로 먼저 반증해야 한다. 현행에서 이미 문제가 제거되어 있거나 동일 점수의 조정이 압력과 진동을 줄이지 못하면 이 레버를 채택하지 않는다. 현재 가장 우선할 작업은 추가 점수 보정이 아니라 **동일 스냅샷 그룹과 예약의 가시성에 대한 계측 및 동결 상태 재평가**다.
