---
id: Q02-webgpt-critic
question_id: Q02
domain: logistics
source: webgpt-critic
title: 판 전체를 다시 돌리지 않고 확인하기 — 체크포인트 · 분기 · 갈라지는 지점 찾기
origin: 가상 A박스 확인 경로(O3 · O3a) — 이미 있는 상태 저장/복원 · 결정 차이 갈래 틀을 물류 레버에 어디까지 쓸 수 있나
---
# Q02 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 부분 재실행의 반증 가능성: 무엇이 정확성·가속·정책 평가를 무너뜨리는가

조사일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류 DES의 55개 내외 정책 레버.

## 0. 범위와 판정 요약

기존 총론인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q02/webgpt.md (master에서 읽은 blob 910c737eef670185c7d89bce5f8287fcb4458705)를 선행 자료로 삼았다. 총론의 분류와 긍정 사례를 재작성하기보다 반대 증거를 찾았다. 아래는 문헌의 결과, 수학적으로 구성한 반례, 우리 사례에 대한 제안을 구분한 보고서다. 문헌상 결과를 TAKT의 실측치로 취급하지 않는다.

프로젝트 전제(질문과 00-PROJECT-BRIEF.md): Leipzig 판 24,780틱, 1틱 30초, 약 8.6일; 트럭/도크 공유, 조립에 모든 부품 동시 충족 필요, 운전자 운행·휴식 제약, 유한 지평 장부, 같은 시드 짝 비교. 여러 판의 현지 실공장과 동일한 물리 동작이 검증됐다는 뜻은 아니다. 이미 완전 상태 저장·복원, COW 분기, 기준판 decision-diff가 존재한다. 국소 변경은 무차이 증명이 가능하지만 전역 변경은 일찍 발산한다는 것은 내부 관찰이다. 55개 레버의 코드와 계측 원자료를 이번 조사에서 독립 검증하지는 않았다.

**결론:** 재사용의 정확성, 재사용의 경제성, 정책 개선 여부의 세 가지는 독립적으로 판정해야 한다. 일찍 갈라진 분기가 느린 것은 반드시 엔진 결함이 아니다. 반대로 결과가 같아 보이는 것이 정확성 증명도 아니다. 새 증거 중 중요한 것은 다음과 같다.

| 반대 증거 | 확인된 문헌 결과 | 우리 경우에 대한 의미 |
|---|---|---|
| 클론도 손해를 본다 | 균일한 전역 상호작용 PHOLD에서 초기 분기, 3개 초과 대안이면 배치 실행이 더 빠른 경우 | 전역 레버에서 분기 수를 늘리면 오히려 손해 | 
| exact-differential도 손해를 본다 | 원격 상호작용 비율을 높인 PHOLD에서 0.98배, 0.87배 | 사건 수 감소만으로 성능 채택 불가 |
| 단계 캐시도 손해를 본다 | 밀집 무선 네트워크에서는 디스크 캐시 처리보다 재계산이 싸질 수 있음 | 로그 읽기·역직렬화·비교 비용도 비용 원장에 넣어야 함 |
| 이산시간 IPA가 실패한다 | 단일 서버 이산시간 대기열에서도 일반 IPA를 적용할 수 없는 사례 | 30초 틱, 순위·문턱·정시율에 국소 미분을 그대로 적용 금지 |
| 공통 난수가 역효과를 낸다 | 전형적 재고 모델에서 음의 출력 상관과 분산 증가 | 같은 시드의 분산 감소를 보장하지 말 것 |
| 개선된 IS도 유한 지평에서는 우월하지 않다 | PDIS 및 marginalized IS의 분산 감소는 일반적으로 보장되지 않음 | 24,780틱의 긴 지평에서 OPE로 정확 재실행을 대체 금지 |
| DR·FQE·모형 기반 OPE도 순위가 틀린다 | DOPE 벤치마크에서 어느 방법도 oracle 근처의 성능에 도달하지 못함 | 평균 오차보다 순위, 후회, 제약 오판을 직접 측정 |
| 요인 선별은 상쇄·상호작용을 놓친다 | SB의 효과 방향, 유전성, 근사 및 분포 가정은 검증 대상 | 여러 레버의 효과 합계가 작아도 안전한 제거 근거가 아님 |

표의 근거 순서: Hybinette & Fujimoto (2001), ACM TOMACS, https://doi.org/10.1145/508366.508370 ; Hanai et al. (2019), ACM TOMACS, https://doi.org/10.1145/3301499 ; Walsh & Sirer (2003), WSC, https://www.cs.cornell.edu/people/egs/sns/sns-wsc.pdf ; Horibe & Miyoshi (1998), JORSJ, https://doi.org/10.15807/jorsj.41.152 ; Wright & Ramsay (1979), Management Science, https://doi.org/10.1287/mnsc.25.7.649 ; Liu, Bacon & Brunskill (2020), ICML, https://proceedings.mlr.press/v119/liu20a.html ; Fu et al. (2021), ICLR, https://openreview.net/pdf/3a90850ebecc25b81a9534180c75842a2b672812.pdf ; Shi & Kleijnen (2018), Simulation Modelling Practice and Theory, https://doi.org/10.1016/j.simpat.2017.12.003 .

증거의 종류: [확립] 정리·정의 또는 논리적 반례, [실측] 해당 논문의 실험, [조건부] 적용 범위를 가진 결과, [제안] TAKT에 대한 연구·구현 판단, [not found] 이번 공개 검색에서 확인하지 못한 근거. 실측은 독립 복제와 동일하지 않으며, 조건부 결과를 보편 법칙으로 바꾸지 않는다.

## 1. 정확한 부분 재실행의 가장 위험한 실패: 거짓 무차이 인증

### 1.1 의사결정이 같아도 사건·장부가 다를 수 있다

[확립/자체 유도] 상태 S, 사건 큐 Q, 난수 상태 R, 정책 내부 상태 P, 관측·장부 L을 가진 전이 계통을 생각한다. 입력과 사건의 순서까지 포함한 완전한 상태를 X라 하고, 고정한 버전의 실행을 다음과 같이 표현한다.

$$
X_{k+1}=F_\theta(X_k,u_k),\qquad a_k=D_\theta(X_k).
$$

k는 틱 안의 미세 사건 순서까지 포함하는 실행 인덱스, u는 외생 입력 또는 난수, θ는 레버 값이다. 동일 시드에 대해 초기 상태 및 외생 입력의 대응이 같고 모든 기준 경로의 전이 입력·출력과 새로 생성/취소한 사건이 같으면 귀납적으로 동일 경로가 된다. 하지만 D의 출력만 같아도 F 전체가 같은 것은 아니다. 이는 엔진의 함수 계약으로부터 나오는 논리이며, 특정 논문의 실험치를 뜻하지 않는다. 근거가 되는 일반 재사용 모델: Hanai et al. (2019), https://doi.org/10.1145/3301499 ; Acar, Ahmed & Blume (2008), POPL, https://doi.org/10.1145/1328438.1328476 .

다음은 문헌의 사례가 아닌 **TAKT용 반례 시험 설계**다.

| 겉으로 관찰한 동일성 | 숨은 차이 | 최초 실패 지점 |
|---|---|---|
| 같은 트럭을 같은 공장에 배차 | 운행시간 계수 변경으로 도착 틱 변경 | 배차 선택보다 먼저 경로 시간 예약을 바꾸는 코드 |
| 동일한 1위 후보 | 내부 누적 점수/회전 우선순위/다음 휴식 예약이 바뀜 | 정책의 부작용 |
| 같은 재고·차량 위치 | 예약 도크의 선착순 순번 또는 이벤트 삽입 ID가 다름 | 동일 틱의 사건 순서 |
| 같은 결정 호출 횟수·결과 | 후보를 평가하는 과정에서 난수 한 개 더 소모 | 이후 모든 공유 스트림의 위치 |
| 같은 기준판 정책 로그 | 변형에서 이전에 없던 보충 요청·재고 알람 생성 | 기준판에 존재하지 않는 사건 |
| 같은 물류 상태 | 연료 단가만 달라져 비용 증가, 또는 그 비용이 다시 배차 점수에 반영 | 회계 전용 레버라는 가정 |
| 같은 최종 총비용 | 정지 비용과 지각 비용이 반대 방향으로 상쇄 | 총합 해시만 비교한 검증 |

위 표는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q02/webgpt.md 의 정확성 조건을 반증 테스트로 전환한 제안이며 실제 발견 버그 목록이 아니다.

[확립/실무 예] SimPy의 공식 문서는 시간 양자화로 동시 사건이 나타나며 동일 시각에서는 먼저 예약된 사건이 먼저 처리되도록 증가하는 사건 ID를 저장하는 방식을 설명한다. 우리 엔진이 SimPy라는 뜻은 아니지만 틱 경계 상태에 우선순위와 순번을 포함해야 한다는 좋은 반례다. https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html .

### 1.2 데이터 의존성의 함정: 쓰지 않은 값, 선택하지 않은 후보, 존재하지 않는 사건

[확립] Acar, Ahmed & Blume (2008), “Imperative self-adjusting computation”, POPL, pp. 309–322, https://doi.org/10.1145/1328438.1328476 : 여러 번 쓰이는 가변 참조를 다루는 일관성 정리를 특정 언어 의미론에서 증명했다. 이는 임의의 JS 객체 캐시가 자동으로 일관적이라는 정리가 아니다. 참조당 읽기·쓰기가 상수로 제한되지 않는 일반 경우는 논문 알고리즘에서 최대 접근 횟수에 대한 로그 오버헤드가 발생한다.

[실측/조건부] Acar, Blelloch, Blume, Harper & Tangwongsan (2009), “An experimental analysis of self-adjusting computation”, ACM TOPLAS 32(1), Article 3, https://doi.org/10.1145/1596527.1596530 ; 저자 원문 https://www.cs.cmu.edu/afs/cs.cmu.edu/Web/People/guyb/papers/ABBHT09.pdf . 동적 데이터·제어 의존성과 메모이제이션을 함께 써서 작은 입력 변경에서 몇 자릿수의 가속을 보였으나 많은 계산/수정에서는 처음부터 재계산하는 것보다 점근적으로 빠르지 않다는 문제를 명시한다. 입력 변경량의 작음과 영향받는 실행의 작음이 같지 않다.

[제안] 정책이 상위 후보를 선택하는 경우 기존 우승자에 대한 읽기만 기록하면 안 된다. 후보 전체의 존재 여부, 자격 조건, 제외 사유, 동점 규칙, 점수를 결정하는 공유 자원 버전까지 기록해야 한다. 예를 들어 트럭 12의 실제 운송 사건만 재사용했는데 새 트럭 13이 도크 대기열에 먼저 들어왔다면 기존에 선택되지 않았던 13이 선택 결과를 바꿀 수 있다. 후보 목록의 새 원소 삽입도 invalidation 사건으로 다뤄야 한다. 배치 시작의 경우 모든 필수 부품 재고가 충족됐는지 확인하는 읽기와 '부품 없음'이라는 부정 읽기를 포함한다.

재사용의 충분조건을 코드 수준에서 다음처럼 작성한다.

$$
\operatorname{Reuse}(e) \Rightarrow
(\mathrm{code},\mathrm{eventID},t,\mathrm{tieKey},
\mathrm{reads},\mathrm{control},\mathrm{random},\mathrm{directParams})_1
\equiv
(\cdots)_0 .
$$

여기서 reads는 값 또는 의미적으로 동일함이 입증된 버전; control은 후보 집합, 분기/부정 조건; random은 해당 사건이 사용하는 난수의 의미상 대응; eventID는 변형에서 사라지거나 새로 생긴 사건을 인식할 수 있는 안정된 식별자이다. 이 튜플이 완전하고 전이가 결정적일 때만 재사용의 충분조건이 된다. 동적 의존성은 기준 경로만의 읽기 집합으로 제한되지 않으며 변형에서 재실행한 사건이 새로운 의존성을 등록해야 한다. 해시만으로 동등성을 주장하려면 충돌 위험 및 직렬화 계약을 명시해야 한다. 이 요구는 Acar et al.의 consistency와 Hanai et al.의 차분 재실행 원리를 우리 모델에 적용한 제안이다: https://doi.org/10.1145/1328438.1328476 ; https://doi.org/10.1145/3301499 .

### 1.3 현 장부는 재실행 엔진의 검증 기준이지 사업 목적의 진리가 아니다

[자체 유도/프로젝트 전제] 현재 유한 지평 H에서 작지 j의 마감 틱 d_j, 완료 틱 c_j, 수량 q_j, 단가 r_j를 두면 현재 지각 비용은 다음과 같이 표현할 수 있다. 미완료 c_j=∞, 단 그 경우 항 전체를 0으로 정의한다.

$$
L_{\rm close}=\sum_{j:c_j\le H}r_j q_j\max(0,c_j-d_j).
$$

정시율은 우리 프로젝트 정의에 따라

$$
O=\frac{\sum_{j:0\le d_j\le H}1[c_j\le d_j]}{\#\{j:0\le d_j\le H\}} .
$$

실제 경계가 반개구간인지, d_j=0 포함인지, 분모가 0인 경우의 처리 등은 코드에서 확인해야 한다. 이 식은 질문의 정의를 표현한 것이고 외부 OTIF 표준 정의라는 주장이 아니다.

구성 반례: 동일한 한 작지를 기준판은 끝까지 완료하지 않고 변형판은 H에서 이미 지각한 상태로 완료한다. q_j r_j>0, H>d_j이면 변형판의 기록 지각비가 증가하고 그 작지의 정시율 기여는 두 경우 모두 0이다. 다른 작지의 정시 완료 증가로 총 정시율은 올라갈 수도 있다. 이는 부분 재실행 오류가 아니어도 생긴다. 반대로 비용이 동일하다 해도 작업별 지각·법규 위반이 같다는 뜻은 아니다.

검증 시 기존 장부를 고정하고 open-overdue 수, 작지 ID, 별도의 종료시점 누적 지각 진단값을 병기할 수 있다. 예컨대 미완료 주문에 대해 현재까지 경과한 지각을 더한 진단은

$$
L_{\rm diag}=L_{\rm close}+\sum_{j:c_j>H,\ d_j<H}r_j q_j(H-d_j).
$$

이것은 새로운 비교 지표 제안이며 미래에 추가로 발생할 지각 비용의 정확한 추정량이 아니다. 정책 채택을 위한 정지·지각 원장 정의 변경과 가속 엔진의 검증을 같은 실험으로 섞지 않는다. 검증과 모델 타당성의 구분 근거: R. G. Sargent (2013), Journal of Simulation 7:12–24, https://doi.org/10.1057/jos.2012.20 .

## 2. (a) Cloning, updateable, exact-differential: 원 논문 자체가 제시한 역효과

### 2.1 성공 사례의 조건을 뒤집으면 무엇이 일어나는가

| 방법/원전 | 정확성 조건 | 보고된 손익 경계 또는 반대 증거 | TAKT 직접 재현 |
|---|---|---|---|
| Maria Hybinette & Richard M. Fujimoto (2001), “Cloning Parallel Simulations”, ACM TOMACS 11(4):378–407, https://doi.org/10.1145/508366.508370 | 동일 시작 상태, 논리 프로세스의 공유 및 분리, 정상 사건 순서와 롤백 | Fig. 13 및 §7.4: 국소 PHOLD에서 우세. 목적 LP를 전체에서 균일 선택하는 빠른 확산에서는 초기 분기와 3개 초과 대안일 때 일반 배치가 우세. 유리한 국소 조건의 239.27/53.04초는 약 4.51배이며 그 반대 조건은 1 미만인 사례 | not found |
| Steve L. Ferenci, Richard M. Fujimoto, Mostafa H. Ammar, Kalyan S. Perumalla & George F. Riley (2002), “Updateable simulation of communication networks”, PADS:107–114, https://doi.org/10.1109/PADS.2002.1004206 | 사용자 정의 재사용 판정이 모든 사건 효과를 보존하고 새 사건 및 취소·시각 변경을 다룸 | 총론에서 인용한 낮은 부하의 최대 약 11배와 부하 상승 시 약 1배, 기준 실행 기록 오버헤드 약 17%는 해당 네트워크의 수치. 이번 조회에서는 DOI 본문 접근 실패로 이 수치의 원표를 독립 확인하지 못했음. 접근 가능한 서지/초록에서 높은 실행 유사성을 조건으로 제시 | not found |
| Masatoshi Hanai, Toyotaro Suzumura, Elvis S. Liu, Georgios Theodoropoulos & Kalyan S. Perumalla (2019), “Exact-Differential Simulation: Differential Processing of Large-Scale Discrete Event Simulations”, ACM TOMACS 29(3), Article 18, https://doi.org/10.1145/3301499 | 기존 사건과 상태의 기록, 변화에 의해 영향받는 사건의 재처리, 일관된 결정적 전이 및 취소·전파 | §5.1.2 PHOLD remote ratio 실험에서 2^-8, 2^-4, 2^-2, 2^-1 조건에 각각 약 11.88, 6.59, 0.98, 0.87배. 적은 사건을 처리해도 롤백·취소·재처리 비용 때문에 느려짐. §5.1.3 분산 노드 확대에 따라 가속 개선 포화 | not found |

클론 원문 §7.4 발췌를 확인한 주소: https://citeseerx.ist.psu.edu/document?doi=a445d687dbdfd1e6394c54c343982a948ccc5f10&repid=rep1&type=pdf . Updateable 서지 및 접근 가능한 초록: https://dblp.org/rec/conf/pads/FerenciFAPR02 ; https://www.maths.tcd.ie/~eoin/index/ferenci.fujimoto_update02.html . Hanai 저자 소속 기관 공식 초록: https://research.ibm.com/publications/exact-differential-simulation-differential-processing-of-large-scale-discrete-event-simulations ; 원문 미러(§5.1.2): https://www.academia.edu/121471085/Exact_Differential_Simulation ; 원문 미러(§5.1, 표 3·4 등): https://www.academia.edu/102391224/Exact_Differential_Simulation . DOI 및 일부 미러가 열기에서 실패한 경우 검색 결과에 노출된 원문 발췌의 확인 범위로 제한했다.

[실측] Hanai의 기본 PHOLD 설정은 100,000 LP, 1,600,000 초기 사건, 지평 5.0, 16노드 192코어, 시작부터 하나 상태를 바꾸는 실험이었다. 표 4는 기준 전체 7,275,345 사건, 50,893ms, 차분 321,690 사건, 12,672ms를 제시한다. 즉 처리 사건 수의 비율은 약 4.42%이고 벽시계 가속은 약 4.02배이다(위 수치에서 계산). “95.6% 사건을 건너뛰므로 22.6배 가속”이 아님을 보여주는 예다. 논문의 해당 설정과 remote-ratio 별도 실험의 가속치를 섞지 않는다. https://doi.org/10.1145/3301499 .

[조건부] Hanai의 평균 모형에서 LP 개수 n, 이미 영향받은 LP 수 m_i, 각 영향 LP가 다음 단계에서 무작위 대상 한 곳으로 전파한다는 단순화 아래, 그 논문의 평균 재귀 관계는

$$
m_{i+1}\approx m_i+m_i(1-m_i/n).
$$

실제 전파 충돌이나 도메인별 회복은 단순화에 포함되지 않는다. 적은 초기 영향이 넓게 퍼지는 메커니즘을 설명할 뿐, TAKT의 확산률이나 보편적 경계를 예측하지 않는다. 트럭 하나가 다른 공장에 갈 때 전역 배차 점수와 부품 동시 충족 조건을 거치므로 한 LP 수정이 단일 인접 LP에만 전파된다는 가정은 특히 검증해야 한다. 출처: Hanai et al. §3–5, https://doi.org/10.1145/3301499 .

### 2.2 새로운 반대 문헌: staged simulation의 캐싱 손익

Kevin Walsh & Emin Gün Sirer (2003), “Staged Simulation for Improving Scale and Performance of Wireless Network Simulations”, Winter Simulation Conference, 저자 원문 https://www.cs.cornell.edu/people/egs/sns/sns-wsc.pdf ; 확대 저널판 (2004), “Staged simulation: A general technique for improving simulation scale and performance”, ACM TOMACS 14(2):170–195, https://doi.org/10.1145/985793.985797 .

[실측/조건부] ns2 무선 시뮬레이터에서 반복 서브계산을 분리하여 캐시했으며 일반적인 시나리오에서 한 자릿수 이상의 규모 개선(약 한 order of magnitude의 실행 개선)을 보고했다. WSC판 §5.2–5.3은 1,000노드, 5개 무작위 네트워크 실험에서 디스크를 이용한 판 간 재사용이 유용했지만 밀집 네트워크에서는 캐시 항목이 커지고 CPU에서 읽어 처리하는 비용이 메모리 계산보다 비싸질 수 있다고 설명한다. 밀집 조건의 정확한 최저 배율: not found. https://www.cs.cornell.edu/people/egs/sns/sns-wsc.pdf .

[제안/자체 비용 유도] 사건 하나의 재실행 평균 비용 C_e, 캐시 조회·키 구축·비교·읽기 비용 C_c, hit 확률 p, miss 추가 기록 비용 C_w로 두면 단순 기대 모형에서 캐시 방식의 비용은

$$
C_{\rm cache}=C_c+(1-p)(C_e+C_w).
$$

따라서 이득의 조건은 p C_e > C_c+(1-p)C_w 이다. 모두 벽시계 시간 단위(예: μs)이며 동시 처리와 비동기 IO는 단순화했다. 싸고 짧은 틱 전이는 C_c가 C_e에 근접할 수 있다. 이때 국소 물리·거리·정적 경로 계산 등 실제로 비싼 순수 서브함수에만 캐시를 적용하는 것이 사건 전체를 의존성 그래프로 감싸는 것보다 이득일 수 있다. 이것은 staged simulation의 비용 trade-off에서 유도한 실험 제안이다. https://doi.org/10.1145/985793.985797 .

### 2.3 동일성은 되는데 경제성이 없는 경우를 먼저 걸러라

[자체 비용 유도] 이미 기준판을 확보한 상태의 1개 변형과 기준판을 만드는 작업부터 포함한 여러 변형을 구별한다. 기준 cold 실행 비용 T_0, 추가 기준 계측·기록비 B, 변형별 검사·복원·로그 처리비 D_i, 실제 재실행비 W_i, 메모리·디스크 제한으로 생긴 추가비 M_i라 하면 N개 대안의 전체 비용은

$$
T_{\rm ref}=(N+1)T_0,\quad
T_{\rm reuse}=T_0+B+\sum_{i=1}^{N}(D_i+W_i+M_i).
$$

위 식은 모든 cold 비용을 동일하다고 놓은 단순 모형이다. 변형별 cold 실행이 다르면 분모를 그 실제 비용 합으로 바꾼다. 전체 속도비는 T_ref/T_reuse, 기준판이 이미 매몰된 경우에는 변형 cold 비용 합을 변형 추가 비용 합으로 나눈 값이다.

접두·접미 구분의 손익은 경과 틱 비율이 아니라 실행 시간 비율이다. c_k가 기준판의 k번째 틱 처리비라 하고, 첫 영향 이전에 실제로 건너뛸 수 있는 기준 계산시간 비율을

$$
f=\frac{\sum_{k<\tau}c_k}{\sum_{k<H}c_k}
$$

로 정의하면 후속 처리 비용이 기준과 같다고 가정한 접미 재실행은 추가비 d=D/T_0를 포함할 때 S=1/(1-f+d) 이다. 이득은 f>d일 때뿐이다. 첫 발산이 10% 지점이라도 그 구간에 사건이 거의 없었다면 절약이 10%라는 보장이 없다. 극단적으로 영향 시점이 t=0이고 완전한 접미 재실행이 필요하면 검사·복원은 추가 손해다.

실제 변형은 일감 자체를 늘리거나 줄이므로 W_i를 같은 접미 시간으로 근사하지 말고 직접 측정한다. differential도 처리 사건 수가 아니라 비교/취소/기록/재실행의 합으로 판단한다. 근거: Hanai et al. (2019), https://doi.org/10.1145/3301499 ; Walsh & Sirer (2004), https://doi.org/10.1145/985793.985797 .

**반대 결론이 성립하는 조건**: 비싼 결정 계산이 대부분 공유되거나 지평 중후반까지 영향이 없고, branch 수가 많아 추가 기록비가 분산되며, 실제 실행 자원이 병목이 아닌 경우에만 큰 가속이 기대된다. 반대로 작은 state update가 전역 자원을 곧바로 바꾸고 이벤트 자체가 저렴하면 cold가 더 합리적일 수 있다. 우리의 실제 손익분기 f, r, 메모리 한계, 55개 레버별 속도 분포: not found.

## 3. (b) Time Warp: 체크포인트를 잘 만드는 것과 반사실을 빨리 평가하는 것은 다르다

### 3.1 부작용 취소 비용과 저장 주기의 역설

David R. Jefferson (1985), “Virtual Time”, ACM TOPLAS 7(3):404–425, https://doi.org/10.1145/3916.3988 은 낙관적 실행과 인과 오류 복구의 기준 원전이다. Time Warp는 도착한 과거 시각 사건 때문에 실행을 취소하는 문제이고, 정책 자체를 바꾸어 새로운 미래를 평가하는 문제와 목적이 다르다. 복구 기법을 빌릴 수 있지만 그 자체가 기존 의존성의 자동 식별이나 OPE를 제공하지 않는다.

| 추가 반대 문헌 | 보고된 조건 또는 결과 | 비교 대상·한계 |
|---|---|---|
| Yi-Bing Lin & Edward D. Lazowska (1991), “A study of time warp rollback mechanisms”, ACM TOMACS 1(1):51–72, https://doi.org/10.1145/102810.102813 | aggressive/lazy cancellation의 상쇄 관계, 낮은 부하에서 둘 모두 작동; 높은 CPU 이용률, 메시지 실행시간 분산, 잦은 rollback에서는 preemption 영향이 큼 | 대안 정책 평가가 아닌 병렬 동기화; TAKT 배율 not found |
| Seng Chuan Tay, Yong Meng Teo & Rassul Ayani (1998), “Performance analysis of Time Warp simulation with cascading rollbacks”, PADS, https://doi.org/10.1109/PADS.1998.685267 | 롤백 파동에서 송수신 LP의 상태 진행 차이와 통신 지연이 효율에 큰 영향, Fujitsu AP3000 구현과 비교 | LP·처리기 동질성 가정; 우리 단일 프로세스 가속으로 이전 불가 |
| Laurent R. G. Auriche, Francesco Quaglia & Bruno Ciciani (1998), “Run-time selection of the checkpoint interval in Time Warp based simulations”, Simulation Practice and Theory 6(5):461–478, https://doi.org/10.1016/S0928-4869(97)00030-X | 저장비·롤백비·취소된 계산비에 따라 주기 최적값 변화; 일부 시나리오에서 온라인 적응 방식 개선 | 모든 모델에서의 정량 가속 not found |
| Seng Chuan Tay, Yong Meng Teo & Chin Hock Ng (1999), “A Cost-Effective State Saving Scheme for Optimistic Parallel Simulation”, NUS TR10/99, https://dl.comp.nus.edu.sg/handle/1900.100/1404 | 매 사건 저장/고정 간격 방식 대비 실행시간 약 30% 감소를 보고 | 동질 LP·처리기, 지수 도착 및 서비스 시간 모형으로 롤백 확률 추정; 학술 기술보고서이며 30%를 우리 경우로 일반화 못함 |
| Rönngren, Liljenstam, Ayani & Montagnat (1996), “Transparent Incremental State Saving in Time Warp Parallel Discrete Event Simulation”, PADS, https://dblp.org/db/conf/pads/pads1996.html | 변경 분량이 작은 큰 상태에서 유리하다는 총론의 기준 참고문헌 | 독립 재검증 원표 not found; 기존 총론의 수치 그대로 인용하지 않음 |

[자체 유도] 매 m개의 사건마다 저장, 1회 저장비 s, 복원비 a, 사건당 coast-forward 비용 c, 변형/rollback 시작점이 간격 안에서 균등, N 사건 중 복원 횟수 K를 가정하면 대략

$$
T_{\rm extra}(m)\approx \frac{N}{m}s+
 K\left(a+\frac{m-1}{2}c\right).
$$

연속 근사로 m*=sqrt(2Ns/(Kc))가 된다(K>0, m≥1 정수). 이는 우리 상황을 설명하기 위한 단순 비용 모형이지 위 논문의 정확한 식이나 실측 최적값이 아니다. K=0이면 저장 자체가 단기적으로 순손해다. 균등한 복원점 가정은 실제 레버 영향 시점의 분포가 몰려 있으면 깨진다. 특히 거의 t=0에서 영향이 나는 전역 레버는 촘촘한 후기 체크포인트에서 이득을 못 얻는다. 반대로 마감 근처의 작은 변형이 다수라면 후기 체크포인트 가치가 높다. 근거: Auriche et al. (1998), https://doi.org/10.1016/S0928-4869(97)00030-X ; Tay et al. (1999), https://dl.comp.nus.edu.sg/handle/1900.100/1404 .

### 3.2 incremental saving / reverse computation / COW: 어느 것이 항상 우월하지 않다

[실측] Markus Schordan, Tomas Oppelstrup, Michael Kirkedal Thomsen & Robert Glück (2020), “Reversible Languages and Incremental State Saving in Optimistic Parallel Discrete Event Simulation”, Reversible Computation: Extending Horizons of Computing, LNCS 12070, pp. 187–207, https://doi.org/10.1007/978-3-030-47361-7_9 ; 공개 본문 https://link.springer.com/chapter/10.1007/978-3-030-47361-7_9 .

이 연구는 행렬 곱 이벤트에서 손으로 만든 역함수, Backstroke의 자동 증분 저장, Janus에서 생성한 순·역 코드를 비교했다. §7에서 8,000 LP, 행렬 크기 2~640의 테스트: 작은 행렬에는 Janus가 우세하나 행렬 크기 약 20에서 성능 우열이 바뀌고, 큰 행렬에서는 Backstroke와 비계측 코드가 가까워진다. 논문은 Janus의 추가 연산량을 표준 절차의 약 5/3로 설명한다. 이 사례는 산술 O(n³) 대 상태 변경 O(n²)의 비율이 달라질 때 최적 복구 방식이 바뀐다는 것이지, 우리 트럭 배열에 행렬 크기 20을 대입하라는 뜻이 아니다. 원전에서 우리 모델과 같은 구조의 COW 대 deep-copy 배율: not found.

[제안/반증 시험] COW는 읽기 공유와 첫 쓰기에서 사본 생성이 목적이다. 모든 상태에 접근하는 전역 비용 누적기나 매틱 갱신하는 트럭 타이머가 많다면 첫 쓰기 시 복사되는 페이지/객체가 대부분일 수 있다. 참조가 두 분기에 걸쳐 alias 되어 있고 복사 경계를 건너뛰는 쓰기가 있으면 성능 문제가 아니라 기준판 오염이다. 다음 시험을 먼저 수행한다.

- 분기 B에서 깊은 중첩 배열·Map·Set·객체·타이머·난수·로그·캐시·ID 발급기를 수정한 직후 봉인된 A의 정규 직렬화와 변경 전 바이트를 비교한다.
- B를 폐기하고 C를 같은 A에서 열었을 때 기준 접미와 일치해야 한다. A→B→C, A→C→B, 다중 동시 분기 순서도 바꾼다.
- restore 직후 상태뿐 아니라 생성된 사건, 취소된 사건, pending queue, tie key, ledger까지 비교한다.
- 1틱당 수정된 실제 바이트 비율, dirty 객체 수, COW 복사·할당비, GC 정지 시간, peak resident memory를 기록한다. undo 기반이면 롤백 시 원래 값의 완전한 복원을 검사한다.

복구 최적화의 조건부 실측 근거: https://doi.org/10.1007/978-3-030-47361-7_9 ; https://doi.org/10.1016/S0928-4869(97)00030-X . 이러한 테스트가 TAKT에서 실패했다는 보고는 아니다. 현재 COW 구현의 alias 누출, checkpoint 누락, memory blow-up 재현 결과: not found.

## 4. (c) 발산 탐지·상한: 미분, 결합, 분기 기법의 반례

### 4.1 이산시간 단일 서버에서 IPA가 성립하지 않는 논문

[확립/조건부] Daiji Horibe & Naoto Miyoshi (1998), “Application of Smoothed Perturbation Analysis to a Discrete-Time Stationary Queue”, Journal of the Operations Research Society of Japan 41(1):152–165, https://doi.org/10.15807/jorsj.41.152 ; https://www.jstage.jst.go.jp/article/jorsj/41/1/41_KJ00001201836/_article . 이산시간에서는 표본 성능 함수뿐 아니라 표본 사건 수명도 파라미터에 대해 불연속적이어서 단순 단일 서버 대기열에도 통상 IPA를 적용할 수 없음을 지적했다. 대신 평활 섭동 분석과 유사한 추정량을 제시하고 정상성·에르고딕 조건에서 강한 일치성을 얻는다. 유한 8.6일 비정상 초기 조건의 TAKT에서 그 정리가 적용된다는 증거는 not found.

기준 원전: Paul Glasserman (1991), “Structural Conditions for Perturbation Analysis Derivative Estimation: Finite-Time Performance Indices”, Operations Research 39(5):724–738, https://doi.org/10.1287/opre.39.5.724 . 유한 지평 지표의 파라미터에 대한 거의 확실한 연속성 등을 사용해 IPA 불편성의 충분조건을 제시한다. 미분과 기댓값의 교환이 핵심이며 아무 지표나 성립하는 항등식이 아니다.

[수학적 반례/자체 구성] U~Uniform(0,1), 0<θ<1, 성공 사건 Y(θ,U)=1[U≤θ]라 하자.

$$
E[Y(\theta,U)]=\theta,\quad
\frac{dE[Y]}{d\theta}=1,\quad
\frac{\partial Y}{\partial\theta}=0\quad\mathrm{a.s.}
$$

따라서 E[∂Y/∂θ]=0≠1이다. 거의 모든 기준 시드에서 미분이 0인데 정책의 기대 정시율은 변할 수 있다. 변형 θ+ε에서 실제 달라지는 사건의 확률은 ε이고 그 사건의 크기는 1이다. 드물게 발생하는 경계 통과가 평균을 움직이는 것이다. 비용의 절대적 변화와 국소 미분의 크기, IPA의 추정 정확성을 혼동하면 안 된다. 이 예는 Horibe & Miyoshi 및 Glasserman이 지적하는 조건을 직관적으로 구성한 반례이며 그 논문 실험에서 추출한 수치가 아니다.

[제안] 후보 점수 차 g=s_w-s_j>0일 때 점수 차에 대한 변화량 상한 b를 모든 관련 후보에 대해 구할 수 있고 후보 집합·자격·상태·난수에 다른 변화가 없다면 b<g가 같은 우승자를 유지하는 충분조건이 될 수 있다. 선형 점수 s_j(θ)=a_j+θ b_j라면

$$
s_w(\theta_0)-s_j(\theta_0)>
|\theta_1-\theta_0||b_w-b_j|,\quad \forall j\ne w
$$

이면 동점 없는 기존 승자가 유지된다. 0 margin, 미등재 후보, 스코어 clamp/round, 타이머나 상태가 동시에 바뀌는 경우에는 실패한다. 결정 경계가 보장될 때만 이 수학적 구간 인증을 적용한다. 단일 기준판에서 모든 결정 호출에 대해 성립해도 seed 밖의 정책 범용 인증은 아니다. 유한 변경에 대한 정확한 결과는 다음 결정 호출 이후 전이까지 인증해야 한다. 근거: IPA 충분조건의 한계 https://doi.org/10.1287/opre.39.5.724 및 이산시간 반례 https://doi.org/10.15807/jorsj.41.152 .

### 4.2 같은 시드의 공통 난수가 더 나쁜 재고 시뮬레이션

[실측] R. D. Wright & T. E. Ramsay, Jr. (1979), “On the Effectiveness of Common Random Numbers”, Management Science 25(7):649–656, https://doi.org/10.1287/mnsc.25.7.649 . 전형적 재고 모형 실험에서 CRN이 음의 출력 상관을 유발해 분산이 증가했다. 확률 입력마다 별도의 스트림을 두고 모두 공통으로 사용해도 최대 분산 감소가 항상 보장되지는 않는다고 보고했다. 접근한 원문 초록에서 구체 분산 증가율/속도비: not found. 물류 재고라는 점에서 우리 문제와 특히 가까운 반례지만 동일 시스템은 아니다.

[확립/자체 유도] 두 정책의 비용 Y_0,Y_1의 짝 차이 분산은

$$
\operatorname{Var}(Y_1-Y_0)=\sigma_1^2+\sigma_0^2-2\rho\sigma_1\sigma_0.
$$

CRN이 독립 비교 대비 유리한 충분조건은 ρ>0이고, ρ<0이면 불리하다. 같은 분산 σ²이고 Y_0=U, Y_1=1-U의 구성 반례라면 ρ=-1, 짝 차이 분산은 4σ²로 독립 비교의 2σ²보다 두 배가 된다. 같은 정밀도에 더 많은 표본이 필요하다. 이 예는 논문 실측이 아닌 수학적 예다. 기준 문헌 Glasserman & Yao (1992), Management Science 38(6):884–908, https://doi.org/10.1287/mnsc.38.6.884 ; 반대 실험 Wright & Ramsay (1979), https://doi.org/10.1287/mnsc.25.7.649 .

[제안] 현재 짝 설계를 즉시 버리라는 뜻이 아니다. 비용 성분별·OTIF별 seed-pair covariance와 분산을 공개하고, 확률 입력이 어느 사건에 연결되는지 검사한다. 순차 난수 하나로 모든 사건을 처리하면 하나의 추가 트럭 요청이 이후 호출을 밀어 버릴 수 있다. Salmon, Moraes, Dror & Shaw (2011), “Parallel Random Numbers: As Easy as 1, 2, 3”, SC11, https://doi.org/10.1145/2063384.2063405 ; 공식 구현 문서 https://random123.com/releases/docs/ 는 counter-based generator의 상태 없는 keyed transformation을 제공한다. 이를 참고해 (seed, 확률원 종류, 안정된 물리적 사건 ID, draw index)로 난수를 주소화할 수 있다. ID의 의미가 변형에서 변하면 잘못된 공통 난수가 되며, 난수 방식 자체를 변경하면 기존 기준판과 같은 실험이 아니다. RNG 계약 버전을 올리고 양 정책을 모두 다시 기준화해야 한다. CRN은 분산 제어이며 실제 계산 생략률이나 발산 경계의 증명과 별개다.

### 4.3 궤적 거리·결합의 상한과 장부의 불연속

[자체 유도] 상태 거리를 d라 하고 모든 가능한 상태에서

$$
d(F_\theta(x,u),F_{\theta'}(y,u))
\le Ld(x,y)+B|\theta-\theta'|
$$

가 성립한다면 d_0=0 아래 d_k≤B|Δθ|∑_{j=0}^{k-1}L^j 이다. L<1이면 균일한 상한을 얻지만 L≥1이면 지평이 길어질수록 상한이 느슨해질 수 있다. 이 식은 가상의 Lipschitz 조건을 둔 유도이지 TAKT에 대해 존재가 입증된 L,B가 아니다. 조립 부품 하나가 부족하거나 due tick을 1틱 넘으면 불연속 비용을 발생시키므로 재고 또는 시각의 작은 거리만으로 비용 Lipschitz 성질을 가정할 수 없다.

[자체 유도] 서로 같은 외생 난수로 결합된 기준 및 변형 경로가 한 번도 다른 상태/장부 갱신을 만들지 않는 사건을 A라 하자. 만일 지표 Y가 두 경로 모두 [m,M]에 제한되고 A에서 지표가 동일하면

$$
|E(Y_1)-E(Y_0)|\le (M-m)P(A^c).
$$

이는 지시함수에 대한 절댓값 상계이며 실측 근거 없이 P(A^c)를 0으로 놓을 수 없다. OTIF는 정의된 분모에 대해 [0,1]이므로 적용 가능하지만, 유효한 전체 비용 상한 M은 작지 수량·단가·운행비 등이 실제 범위 내로 제한된 경우에만 정한다. 제약 위반을 확률로만 상계해도 개별 seed의 위반 없음은 보장하지 않는다. 관련 근거: CRN 결합의 조건 https://doi.org/10.1287/mnsc.38.6.884 ; 이산시간 불연속 https://doi.org/10.15807/jorsj.41.152 .

TAKT에서 거리의 contraction 증명, 모든 레버의 Lipschitz 상수, 미래 비용 오차의 보편 상한: not found. 없다면 수학적 상한을 가장한 임의 숫자를 도입하지 않는다.

### 4.4 Trajectory splitting이 사건 분기 인증으로 잘못 쓰일 때

Pierre L’Ecuyer, Valérie Demers & Bruno Tuffin (2006), “Splitting for Rare-Event Simulation”, WSC:137–148, https://doi.org/10.1109/WSC.2006.323046 는 표준 참조다. 추가 반대 근거: Thomas Dean & Paul Dupuis (2009), “Splitting for rare event simulation: A large deviation approach to design and analysis”, Stochastic Processes and their Applications 119(2):562–587, https://doi.org/10.1016/j.spa.2008.02.017 ; 저자 공개판 https://arxiv.org/abs/0711.2037 .

[조건부] Dean & Dupuis의 큰편차 모형은 중요도 함수가 해당 변분 문제의 subsolution 조건을 만족할 때 입자 개수의 subexponential 성장 및 분산 성질을 얻는다. 분기 자체가 분산·실행시간 감소를 보장하지 않는다. 독립적인 후속 난수와 부모의 가중치를 자식에 적절히 분배하는 rare-event probability 계산과, 고정한 seed에 대한 정확 재실행을 혼용하면 안 된다.

[자체 유도] 가중치 w의 경로를 동일 가중치 k개의 자식으로 복제하면 각 자식 가중치는 w/k이어야 전체 질량이 보존된다. 희귀 위반 경로만 100번 복제하고 나머지를 한 번씩 센 빈도는 원래 정책의 위반확률이 아니다. 같은 부모에서 갈라진 자식을 독립 seed 100개로 취급하는 것 역시 정밀도를 과장한다. 정확한 정책 분기의 경우에는 각 대안에 원래 seed의 대응 외생 입력을 적용하고 자식들의 통계적 독립을 주장하지 않는다.

보고된 우리 구조의 splitting 가속비, 분기 중요도 함수 및 실제 rollback 이후 divergence 확률 보증: not found.

## 5. (d) Surrogate / metamodel / OPE: 기록을 더 많이 읽어도 알 수 없는 경우

### 5.1 결정론 정책의 무지원 반사실: 식별 불가능성을 증명하는 반례

[확립/자체 구성] 기준 정책 μ는 상태 s에서 항상 a0만 선택하고 변형 π는 a1을 선택한다고 하자. 두 모형 M+와 M−가 관측된 a0 전이와 모든 관측 로그의 분포에서 동일하되 a1의 비용만 각각 낮고 높게 정의되면 모든 기준 로그는 두 모형을 구별하지 못한다. 즉 데이터가 무한히 많아도 target value의 방향이 식별되지 않는다. 잘못된 로그 모델의 신뢰구간을 좁히는 것은 이 문제를 해결하지 못한다.

보편적 IS 형태(유한 지평, γ=1, 정책의 실제 의사결정 index t, G는 총비용):

$$
W_i=\prod_{t=0}^{K_i-1}\frac{\pi(A_{it}|H_{it})}{\mu(A_{it}|H_{it})},\qquad
\hat V_{\rm IS}=\frac1n\sum_{i=1}^nW_i G_i.
$$

H_it는 해당 시점에서 정책이 사용하는 완전한 이력, K_i는 실제 결정 횟수(24,780틱과 같을 필요 없음). 타깃 분포가 행동 분포에 절대 연속이고 같은 전이·초기상태·보상 의미를 쓰며 해당 likelihood ratio가 올바를 때 타깃 정책의 기대 비용을 추정한다. 같은 seed의 변형판 경로를 복원하는 식은 아니다. μ(a1|h)=0, π(a1|h)>0이면 지원 조건이 깨진다. 변형이 트럭 수나 이동 물리 자체를 바꾼다면 행동 확률비만으로는 전이 변화도 교정할 수 없다.

표준 참고: Nan Jiang & Lihong Li (2016), ICML, PMLR 48:652–661, https://proceedings.mlr.press/v48/jiang16.html .

추가 반대 근거: Samir Khan, Martin Saveski & Johan Ugander (2024), “Off-policy Evaluation Beyond Overlap: Sharp Partial Identification Under Smoothness”, ICML, PMLR 235:23734–23757, https://proceedings.mlr.press/v235/khan24b.html . 중첩이 없는 부분을 Lipschitz 평활 가정 아래 구간으로 부분 식별하는 방법이다. 두 semi-synthetic 사례를 보고하지만 미관측 효과를 정확히 점 식별한다는 주장이 아니며 자동차 인바운드 다단계 규제·배치 제약 시스템에서의 보장도 아니다.

[자체 유도] 단일 결정의 무지원 영역 타깃 확률을 q, 지표의 범위를 [l,u], 지원 부분에서의 기대 기여를 V_obs라고 하면 별도 가정 없이는 V∈[V_obs+ql,V_obs+qu]. 따라서 폭은 q(u-l)이다. 여러 시점의 이력은 단일 결정 문제와 다르므로 단순히 시점별 q를 곱해 사용할 수 없다. 비용에 대한 현실적 상한과 평활 가정을 검증할 수 없으면 해당 경계조차 느슨해진다. TAKT deterministic dispatch 로그에 대한 날카로운 구간 및 분산 감소율: not found.

### 5.2 유한 지평의 분산 감소 반례

[확립] Yao Liu, Pierre-Luc Bacon & Emma Brunskill (2020), “Understanding the Curse of Horizon in Off-Policy Evaluation via Conditional Importance Sampling”, ICML, PMLR 119:6184–6193, https://proceedings.mlr.press/v119/liu20a.html . PDIS 및 marginalized IS가 vanilla IS보다 유한 지평 MDP에서 반드시 낮은 분산을 갖지는 않는다는 결과를 제시하고 추가 충분조건을 연구했다. 지평에 대한 점근적 지수 대 다항 분산 격차가 성립하는 조건도 제시하지만 그것을 모든 유한 지평 모형에 그대로 적용할 수 없다.

[자체 수치 반례] π가 모든 K회에 특정 행동을 요구하고 μ가 각 해당 행동을 확률 p로 독립 선택하는 장난감 모형에서 W=p^{-K}는 모든 행동이 맞은 경로에서만 발생하고 나머지는 0이다.

$$
E[W]=1,\quad E[W^2]=p^{-K},\quad
\operatorname{Var}(W)=p^{-K}-1.
$$

가령 p=0.9, K=100이면 p^K≈0.00002656이다. 100개 짝 seed가 있어도 이 구조에서는 일치 경로가 관측되지 않을 가능성이 높다. 이는 계산 예시이지 TAKT 행동 확률 또는 실제 decision 수가 아니다. 해당 구조에서 비용 G=1이면 실제 가치 1인데 표본에 일치 경로가 하나도 없으면 IS 추정은 0이 된다. 많은 틱·긴 결정 이력이 왜 문제인지 명시적으로 보여준다. 근거: https://proceedings.mlr.press/v119/liu20a.html .

진단으로 ESS=(∑W_i)²/∑W_i², max normalized weight, weight=0 비율, support violation 수, 구간 길이별 ESS를 기록할 수 있다. ESS는 모든 가중치가 0이면 정의되지 않으며 커버리지 및 모형 적합의 충분조건이 아니다. 큰 가중치 절단은 분산을 줄일 수 있지만 원래 IS의 기대값과 다른 편향을 도입할 수 있다(예: G≥0일 때 W를 감소시키면 기대 기여가 작아진다). 우리 경우 accepted cost margin과 비교할 오차 상한이 없으면 차분 정책 선택 근거로 쓰지 않는다.

### 5.3 Doubly robust가 두 번 안전하다는 오해

기준 원전: Jiang & Li (2016), https://proceedings.mlr.press/v48/jiang16.html . 순차 DR의 일반적인 재귀 표현(유한 지평, 할인 없음)은

$$
Z_t=\widehat V_t(S_t)+
\rho_t\bigl(C_t+Z_{t+1}-\widehat Q_t(S_t,A_t)\bigr),
\quad Z_K=0,\quad
\rho_t=\pi(A_t|S_t)/\mu(A_t|S_t).
$$

여기서 C_t는 그 단계 비용, \hat Q와 \hat V는 목표 정책의 남은 비용에 대한 모형/함수이며 \hat V_t=∑_a π(a|S_t)\hat Q_t(S_t,a). S_t는 충분한 상태 또는 이력을 포함한다. 고전적 추정 조건 아래 교정이 가능하지만 support 부족, 틀린 행동확률, 잘못된 상태·비용·보상, 숨은 선택 변수가 동시에 존재하면 정확성을 보장하지 않는다. “두 모형 중 하나만 맞으면 항상 된다”는 표현은 해당 정리의 조건과 적용 대상 없이 사용할 수 없다. 특히 μ가 선택하지 않은 a에 대한 \hat Q는 실측 residual로 교정할 수 없는 외삽이다.

[확립/조건부] Hongseok Namkoong, Ramtin Keramati, Steve Yadlowsky & Emma Brunskill (2020), “Off-policy Policy Evaluation for Sequential Decisions Under Unobserved Confounding”, NeurIPS 33, https://proceedings.neurips.cc/paper/2020/file/da21bae82c02d1e2b8168d57cd3fbab7-Paper.pdf . 매 단계 숨은 교란이 존재할 수 있을 때 작은 단계별 교란도 평가를 크게 편향시킬 수 있음을 보여준다. Nathan Kallus & Angela Zhou (2020), “Confounding-Robust Policy Evaluation in Infinite-Horizon Reinforcement Learning”, NeurIPS 33, https://proceedings.neurips.cc/paper_files/paper/2020/hash/fd4f21f2556dad0ea8b7a5c04eabebda-Abstract.html 는 정상적 숨은 교란 등의 민감도 가정 아래 식별되지 않는 값의 상·하한을 구한다. 무한 지평 연구를 유한 TAKT에 그대로 적용하지 않는다.

우리 로그에서 가능한 숨은 변수를 구체적으로 적으면 정책 내부 회전 상태, 전체 트럭 후보군, 비어 있지 않은 도크 예약, 부품 부족에 의해 만들어진 제약, 외생 도착 예정 등이 있다. 완전 상태를 가진 실행기와 일부 변수만 가진 정책 로그는 동일한 정보량이 아니다. 이 부분은 위 식별 문제를 TAKT에 적용한 경고다.

### 5.4 실제 벤치마크에서 정책 순위가 역전된 사례

[실측] Justin Fu, Mohammad Norouzi, Ofir Nachum, George Tucker, Ziyu Wang, Alexander Novikov, Mengjiao Yang, Michael R. Zhang, Yutian Chen, Aviral Kumar, Cosmin Paduraru, Sergey Levine & Tom Le Paine (2021), “Benchmarks for Deep Off-Policy Evaluation”, ICLR, 공개 원문 https://openreview.net/pdf/3a90850ebecc25b81a9534180c75842a2b672812.pdf ; 연구 코드 https://github.com/google-research/deep_ope .

DOPE RL Unplugged 및 DOPE D4RL에서 IS, DR, FQE, DICE, VPM, model-based 등을 비교했다. §5 결과는 테스트한 어느 방법도 절대오차·순위상관·regret에서 oracle에 근접하지 못했다는 것이다. 저자는 한 모형 기반 방법은 모든 정책의 값을 비슷하게 주고, 일부 FQE는 나쁜 정책을 과대평가한다고 설명한다.

| IS 사례 (RL Unplugged, Table A.2, γ=0.995) | 실제 순위와의 Spearman ρ (bootstrap 평균 ± 표준편차) |
|---|---:|
| Finger turn hard | -0.45 ± 0.08 |
| Manipulator insert ball | -0.72 ± 0.05 |
| Humanoid run | +0.91 ± 0.02 |

동일 추정 계열이 한 환경에서는 순위를 잘 맞추지만 다른 환경에서는 역전한다. 이 수치는 비용 단위나 가속 배율이 아니며 자동차 물류도 아니다. 데이터셋·정책 차이에 따라 순위 신뢰도를 별도로 입증해야 한다는 반증이다. https://openreview.net/pdf/3a90850ebecc25b81a9534180c75842a2b672812.pdf .

추가 반대 실험: David Brandfonbrener, William F. Whitney, Rajesh Ranganath & Joan Bruna (2021), “Offline RL Without Off-Policy Evaluation”, NeurIPS 34, https://proceedings.neurips.cc/paper_files/paper/2021/hash/274a10ffa06e434f2a94df765cac6bf4-Abstract.html . D4RL의 여러 환경에서 행동 정책에 대한 1단계 가치 개선이 기존 반복 actor-critic 접근을 능가했다. 이는 모든 OPE가 무의미하다는 뜻은 아니고, 반복적 OPE와 정책 최적화가 분포 이동 및 추정오류를 증폭시킬 수 있다는 실험적 경고이다.

### 5.5 물류 반사실 평가의 직접 경고와 기존 총론의 보정

기존 총론도 인용한 직접 유사 연구를 부정 사례로만 재확인했다: Amr Abdelbaky, Zhiwei Qin & Nourhan Sakr, “Calibrated Counterfactual Evaluation of Dispatch Policies Under Cascading Divergence”, ECML PKDD 2026, LNCS 16948:183–198, 온라인 2026-10-17, Springer 인용 연도 2027, https://doi.org/10.1007/978-3-032-37679-4_11 .

[실측, 공개 초록 범위] 630,000 courier–order offer 자료를 사용한 음식배달 환경에서 행동복제 정책이 기록 결정 97.1%와 일치해도 반사실 rollout의 사건 수준 발산이 52.5%였다고 보고했다. 정책의 실제 현장 채택이 개선됐다는 독립 검증이 아니라 해당 simulator 안의 결과이며, 두 퍼센트의 분모가 서로 다르므로 2.9% 오류에 대한 18.1배 같은 인과 증폭률을 계산하지 않는다. 이 사례가 강한 이유는 일회 결정 맞추기와 전 경로 재현이 별개라는 점이다. 자동차 부품 생산 동기화까지 포함한 비교·IS/DR의 wall-clock speed-up: not found.

[제안] 기록된 실제 배차 결과를 고정한 채 점수만 다시 계산하는 방법은 1-step action agreement 테스트일 뿐이다. 변형에서 첫 배차가 달라진 뒤 기준판의 다음 재고/차량 가용성/도크 슬롯을 읽으면 이미 다른 정책에 의한 상태를 사용하는 것이다. 모델의 정확성이나 정책 지원 없이 반사실 장부를 얻었다고 주장하지 않는다. 비교용 'decision-diff 최초 시점'에서만 기준판 읽기를 사용하고 그 이후에는 증명된 exact-differential 또는 완전 재실행을 사용한다.

### 5.6 메타모형 최적화의 함정: 평균적으로 맞아도 승자를 과대평가

[확립] James E. Smith & Robert L. Winkler (2006), “The Optimizer’s Curse: Skepticism and Postdecision Surprise in Decision Analysis”, Management Science 52(3):311–322, https://doi.org/10.1287/mnsc.1050.0451 . 개별 대안의 가치 추정이 불편이어도 가장 좋아 보이는 대안을 고르는 과정에서 선택된 가치가 과대평가될 수 있음을 설명한다.

[자체 유도] 비용 최소화로 쓰면 \hat J_j=J_j+ε_j, Eε_j=0일 때

$$
E[\min_j \hat J_j]\le \min_j E[\hat J_j]=\min_j J_j.
$$

이것은 최솟값의 성질이다. 예를 들어 모든 레버의 실제 비용이 동일한데 노이즈가 있다면 가장 작은 관측 비용을 선택하는 것은 우연히 유리한 오차를 선택하는 셈이다. 55개를 탐색한 같은 시드 데이터로 승자를 재평가하면 선택 편향과 모델 적합 오차가 결합할 수 있다.

표준 메타모형 참고: Barton & Meckesheimer (2006), “Metamodel-Based Simulation Optimization”, Handbooks in Operations Research and Management Science 13:535–574, https://doi.org/10.1016/S0927-0507(06)13018-2 . 본 조사에서는 긍정적 대리모형 성능을 반복하지 않는다.

[제안] 비용 RMSE만으로 평가하지 말고 아래를 미사용 판·seed·부하·레버 범위에서 기록한다. 낮은 오차와 제약 오판 0을 혼동하지 않는다.

$$
\mathrm{regret}=J_{\rm full}(\hat j)-\min_{j\in\mathcal A_{\rm feasible}}J_{\rm full}(j)
$$

여기서 feasible 집합은 실제 판정 계약을 충족한 검증 대안이다. \hat j가 미충족이면 regret 계산만으로 허용하지 말고 infeasible 판정한다. False-pass=근사 채택 중 실제 탈락 수/근사 채택 수, false-discard=실제 채택 가능한 후보 중 근사 제거 수/실제 채택 가능 수로 분모를 명시하고 0분모는 별도 기록한다. 정확 평가의 예산이 부족하면 모든 제거 후보의 실제 가능 여부를 알 수 없어 false-discard를 직접 완전 계측하지 못하며 표본 감사 결과라고 명기한다. 근거: Smith & Winkler, https://doi.org/10.1287/mnsc.1050.0451 ; Fu et al., https://openreview.net/pdf/3a90850ebecc25b81a9534180c75842a2b672812.pdf .

TAKT 55개 레버에서 surrogate/IS/DR의 공정한 전체 속도비(훈련, 데이터 생성, 검증 포함), 독립 seed 최적화 regret, 제약 false-pass 및 false-discard: not found.

## 6. (e) 디지털 트윈과 요인 선별: 음의 증거를 어떻게 운영에 반영할 것인가

### 6.1 자동차 JIT 물류에 실제로 적용된 선별 방법의 가정 검사

새로운 중심 참고문헌: Wen Shi & Jack P. C. Kleijnen (2018), “Testing the assumptions of sequential bifurcation for factor screening”, Simulation Modelling Practice and Theory 81:85–99, https://doi.org/10.1016/j.simpat.2017.12.003 ; 저자 공개 2017년 사전판, CentER Discussion Paper 2017-006, https://pure.uvt.nl/ws/portalfiles/portal/15148903/2017_006.pdf . 기준 SB 원전: Bert Bettonvil & Jack P. C. Kleijnen (1997), EJOR 96(1):180–194, https://doi.org/10.1016/S0377-2217(96)00156-7 .

[조건부] SB/MSB는 적은 입력이 중요하다는 희소성, 낮은 차수 다항식의 적합성, 주효과 부호의 사전 지식, 주효과가 작으면 그 입력의 2차 효과도 작다는 heredity, 확률적 출력의 정규성 등의 가정에 의존한다. 논문은 그 가정이 자주 검정되지 않았음을 지적하고 검정법을 제안한다. 가정은 충분조건이지 반드시 필요한 조건이라고 주장하지 않는다.

[실측] 2017 사전판 §4는 자동차 조립 공장을 추가하려는 중국 3PL의 JIT DES, 26개 입력과 두 KPI(부품 평균 cycle time, 30일간 수송 처리량)를 분석한다. SB와 MSB 모두 5개 중요 입력을 골랐으며 각각 355와 233 simulation observations(반복 포함)으로 보고했다. 355/233≈1.52는 관측 수의 비이며 실행 시간 가속비가 아니다. 사전판의 가정 검사 Test 1은 해당 사례에서 기각하지 못했다. 이는 가정이 이 사례에서 검정에 의해 깨졌다는 결과가 아니라 **조건부 성공의 경계**이다. 동일 사전판은 그룹 효과 검정으로 특정 개별 중요 효과가 숨을 가능성도 경고한다. 출처: https://pure.uvt.nl/ws/portalfiles/portal/15148903/2017_006.pdf . 2018 최종판 원문 전체는 접근 오류가 있었으므로 수치는 공개 사전판을 인용했다. 해당 실공장에 동일 효과를 재현한 독립 연구: not found.

[자체 구성 반례] 표준화 레버 x1,x2∈{-1,+1}, 평균 비용 함수 y=a x1-a x2, a≠0이면 두 레버를 같이 낮은 값에서 높은 값으로 바꿀 때 집단 효과가 0이지만 개별 효과는 2a와 -2a이다. 부호 가정 없이 그룹을 제거하면 둘 다 놓친다.

또 y=a x1 x2에서 모든 다른 레버 수준을 균등 평균하면 두 주효과가 0인데 상호작용은 a이다. 조립의 두 필수 부품을 각각 추가하면 여전히 생산을 못 하지만 함께 공급할 때만 정지 비용이 줄어드는 AND gate를 생각하면 된다. 따라서 비용과 OTIF가 반대로 움직이거나 공유자원 상호작용이 강한 경우, 한 기준점 주효과가 작다는 이유로 영구 제거하면 안 된다.

55개 연속 레버의 모든 주효과·제곱항·쌍별 상호작용을 갖는 단순 2차 다항식의 계수 개수는 1+55+55+55×54/2=1596개다(식에서 계산; 실제 필요 조합·반복 수는 설계에 의존). 이는 완전 2차 모형을 그대로 맞추기에도 데이터 부담이 크다는 예다. 한편 SB를 바로 도입하여 모든 상호작용을 커버한다고도 주장할 수 없다. 근거: Shi & Kleijnen (2018), https://doi.org/10.1016/j.simpat.2017.12.003 .

### 6.2 제조 DT의 검증은 알고리즘 인증이 아니라 목적 적합성

Guodong Shao, Joe Hightower & William Schindel, “Credibility consideration for digital twins in manufacturing”, Manufacturing Letters 35:24–28, 온라인 2022, 권호 2023, https://doi.org/10.1016/j.mfglet.2022.11.009 ; NIST 공식 https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing . 제조 DT 전 수명주기에서 V&V와 UQ를 실시하고 의도한 목적에 대한 신뢰성을 평가해야 한다고 설명한다. 이것은 ISO 호환 플랫폼의 부분 재실행이 수학적으로 exact하다는 인증과 다르다. Sargent (2013), https://doi.org/10.1057/jos.2012.20 역시 개념 모형, 구현 검증, 운영 타당성, 자료의 타당성을 구별한다.

ISO 23247-1:2021, https://www.iso.org/standard/75066.html ; ISO 23247-2:2021, https://www.iso.org/standard/78743.html 는 기존 총론의 DT 기본 출처다. 이 조사에서는 ISO에 따라 특정 레버를 자동으로 부분 재실행 안전하다고 분류하는 공개 규정이나 보편적인 가속 수치: not found.

기존 총론에서 소개한 Walton, Ciarallo & Champagne (2026), “Applying sequential bifurcation and feed-forward simulation to reduce the prescriptive response time of a digital twin”, IJPE 292:109912, https://doi.org/10.1016/j.ijpe.2026.109912 의 정확한 비용/정시율/법규 위반 일치 보장과 우리 모델과 동일한 독립 가속 검증은 not found. Feed-forward 및 요인 선별이 목표로 하는 응답 지연 절감과 pathwise 동치 인증을 구별한다.

[제안] DT 용도에 따라 허용 오차가 달라져야 한다. 단순 시각적 시나리오 비교에는 근사값을 표시할 수 있고, 후보 선별에는 불확실성 구간과 감사 표본이 필요하며, 비용·OTIF·법규·작지 차단을 동시에 판정하는 계약에는 정확한 branch 또는 cold 재실행이 필요하다. 신뢰성 평가는 엔진의 정확 재현, 통계적 정확성, 현실 모델 타당성을 세 층으로 나눈다. 근거: Shao et al. 및 Sargent의 위 VVUQ/V&V 원전.

## 7. 55개 레버에 적용할 반증 우선 분류 규칙

총론의 E0~E4와 A/S 구분을 폐기하지 않는다. 여기서는 그 분류가 틀렸을 때 무엇을 해야 하는지, 언제 최적화 구현을 중단할지를 정하는 veto 절차를 추가한다. **분류 단위는 레버 이름 하나가 아니라 레버×값 변화×판×seed×엔진/RNG/장부 버전**이다. 유사한 이름이라도 읽기 위치와 변화 크기에 따라 달라질 수 있다. 아래는 우리 시스템의 제안이지 문헌에 정해진 표준이 아니다. 관련 근거: https://doi.org/10.1145/3301499 ; https://doi.org/10.1145/1328438.1328476 ; https://doi.org/10.1016/j.simpat.2017.12.003 .

| 코드 | 먼저 반증할 것 | 통과 시 수행 | 실패 또는 불명 시 |
|---|---|---|---|
| V0 — 계약 불일치 | 엔진/seed 의미/초기 상태/장부/판정 계약이 같은가? | 다음 단계 | 기준판 갱신 및 cold 비교 |
| V1 — 관측·회계 전용 | 변경 계수의 정책·상태·타이머·난수·제약 read가 없음을 증명할 수 있는가? 충분 통계가 있는가? | 원장 재계산(실제 수량과 작지 ID 유지) | V2 |
| V2 — 무차이 | 모든 직접·간접 효과, 후보·부정 조건, RNG, 새 사건까지 검사해 영향이 없음을 귀납적으로 보일 수 있는가? | 해당 seed·지평 인증, 짝 분석에는 포함 | V3 |
| V3 — 접두 공유 | 최초 의미 효과의 이전에 완전 체크포인트가 있으며 이후 전 상태가 정확히 재실행되는가? f>d인가? | 접미 재실행 | 손익 음이면 cold; 초기부터 영향이면 V4 후보 |
| V4 — 차분 실행 | 변형 후에도 희소 인과 영역, 완전한 dynamic read/control/write 기록, 취소·삽입·순서, 재실행 대비 일치가 입증됐는가? | 제한된 범위에서 exact-differential pilot | 누락/확산/비용 초과 즉시 cold |
| V5 — 전역/불명 | 공유 자원/부품 동기화/운행 규제/인력/타이머가 광범위 변경되는가? | 처음부터 전체 짝 실행 | 완전성·경제성이 새로운 근거로 입증될 때만 재분류 |
| P — 근사 선별 | 미사용 데이터에서 중요도·순위·제약 오류가 수용 가능한가? | 우선순위 조정, 범위 좁힘 | 제거하지 말고 exact 검증 |
| O — 로그 OPE | 지원, propensity, 전이/보상 불변성, 상태 충분성, horizon weight 진단이 통과했는가? | 기대값/구간 연구, 별도 표시 | 식별 불가; exact 실행 |

V1~V5는 정확성 및 실행비 판정 경로, P/O는 선택적 통계 선별 경로다. P/O에서 좋은 값이 나와도 exact 승격을 자동으로 허용하지 않는다. V4가 이득이 아니면 적은 재실행 사건 수만으로 유지하지 않는다. V3에서 기준판을 다 훑은 뒤 복원하는 것이 cold보다 느리면 V2 인증을 위해 든 시간도 비용에 포함한다.

### 7.1 레버 등록부의 최소 필드

[제안] 55개 레버 전부에 한 줄씩 다음 정보를 기입한다.

| 필드 | 뜻 |
|---|---|
| lever_id / θ0 / θ1 / 단위 / 허용 범위 | 무엇을 얼마나 바꾸는지 |
| board_id / seed / horizon / engine_hash / rng_version / ledger_version | 재현 계약 |
| read sites / write sites / indirect read / initialization | 최초 직접 읽기·상태 변화 코드와 초기화 영향 |
| policy output / direct timing / event creation / ledger / constraint / RNG | 효과 종류 |
| resource and candidate dependency | 트럭, 운전자, 도크, 재고, 라인, 작지, 전체 후보 |
| first_effect_event / tick / checkpoint_tick | 가장 먼저 의미가 달라지는 지점 |
| detection_ms / restore_ms / invalidation_ms / reexec_ms / I/O_ms / GC_ms | 실제 추가비용(중복 계상하지 않음) |
| cold_ms / baseline_log_ms / peak_memory_bytes / affected_work | 실행 전체 대비 효율 및 메모리 |
| exact_match / first_mismatch / difference_type | 기준 cold와의 일치 여부 및 최초 실패 원인 |
| path_class / economic_pass / statistical_pass / contract_pass | 정확 경로·경제성·통계·정책 채택을 별개 기록 |

실측 상태에 따라 다음의 거친 사례로 시작하되 실제 레버 목록을 못 읽었으므로 개수를 임의로 배정하지 않는다.

- 장부 연료 단가만 바꾸고 dispatch score가 읽지 않는 경우 V1, 읽으면 V2 이후.
- 공장별 한 후보의 점수 가중치 변경에서 모든 선택·부작용이 같으면 V2; 첫 차이가 마감 직전에 생기면 V3; 일찍 변경되고 공유 트럭에 퍼지면 V4 또는 V5.
- 전체 트럭 수, 공차 복귀 정책, 생산 배치 크기, 도크 자격, 운전·휴식 문턱, 이동시간 분포 등은 V5 우선 가설. 국소라는 코드/계측 증거가 있을 때만 낮은 단계로 이동.
- 외생 고장 발생/수요분포/난수 소모 순서를 바꾸는 것은 보통 V5 초기 가설; 변경 정책이 아니라 시나리오·확률모형 변경인지도 기록한다.
- 신규 분류나 점수 학습 메타모형은 P; 결정론 로그의 행동 지원을 확인하지 못한 경우 O는 거절.

### 7.2 실험 설계: 언제 "실패 없음"이라 주장할 수 있는가

[제안] 먼저 최적화하지 않은 cold reference를 동일 코드 버전에서 두 번 실행한다. 자체 비결정성이 있다면 최적화 비교를 하기 전 그 원인을 고친다. 그런 뒤 층화한 판/seed/값 크기에서 아래 시험을 진행한다. 테스트 수는 임의로 정하지 않고 계약 허용 오차·비용·실패 위험으로 정한다.

1. 무효 변경 θ'=θ, A/B/A restore, clone isolation, same-tick permutation, 미완료 작지, RNG 추가 draw, 신규/취소 사건, 동점 후보, 부족 부품 1개를 포함한 고의적 반례 fixture를 만든다.
2. 실제 레버의 작은·큰 변화, 국소·전역, 혼잡·여유 상태, 지평 앞·뒤 변화 및 여러 판에서 first-effect detector의 반환이 cold의 최초 차이보다 늦지 않는지 검증한다. 보수적으로 너무 이른 것은 가속 손해, 너무 늦은 것은 정확성 오류다.
3. 최적화 branch와 cold를 동일 seed·버전에서 비교하여 최종 총합뿐 아니라 모든 장부 성분과 시점별 누적, OTIF 분자/분모/작지 ID, 법규 위반 유형·ID·시간, 막힌 작지 ID, 미래 상태와 정규 사건 추적을 비교한다. 부동소수 허용오차가 필요한 필드는 사전 계약에 넣고 discrete feasibility 결정은 완전 일치시킨다.
4. 발산 이후 다시 같은 상태처럼 보이는 시점은 대기열/이벤트 ID/운전자/정책 내부 메모리/RNG/미래 장부 의존성까지 동치일 때만 재결합한다. 과거 장부는 경로마다 보존한다.
5. 무차이 씨앗을 생략해서 평균 효과를 축소하지 말고 정확한 0 차이 또는 회계 차이를 짝 결과에 포함한다. 실패한 씨앗은 제외하지 않고 cold로 전환해 포함한다. 탐색 seed와 최종 채택 seed를 구별한다.
6. V4의 의존성 계측만 켠 실험으로 baseline overhead를 먼저 구하고, 실제 새로 발생한 사건과 취소된 사건을 포함한 differential을 비교한다. 전체 작업당 CPU 시간, wall time, peak memory, GC/IO 및 최악의 seed 지연까지 비교한다.
7. 모델 변경 시 인증 캐시를 폐기한다. code hash뿐 아니라 판 데이터, 정책 파라미터 schema, 난수 계약, 순서·장부 정의가 바뀌면 해당 인증의 범위를 재확인한다.

[자체 통계 유도] 확률적 실패 검증에서 대표성 있는 독립 시험 n개, 실패확률 p, 0실패가 관측되면 P(0)=(1-p)^n. 단측 신뢰 1-α의 상한은

$$
p_U=1-\alpha^{1/n}.
$$

예를 들어 n=15, α=.05이면 p_U≈0.181이다. 15개 독립 검증에서 0건 실패해도 일반 미래 시행의 실패확률 0을 증명하지 못한다. 이는 binomial zero-failure 계산 예시이지 현재 엔진 시험의 결과가 아니며, 동일 판/seed 재사용이나 상관된 fixture에 그대로 적용할 수 없다. 의미론적 증명·회귀 시험과 통계적 실패율 추정을 함께 사용한다. 검증의 목적별 분리 근거: Sargent (2013), https://doi.org/10.1057/jos.2012.20 ; Shao et al. (2023), https://doi.org/10.1016/j.mfglet.2022.11.009 .

짝 비용 효과의 추정은 Δ_i=Y_{1i}-Y_{0i}, 평균 \barΔ=n^{-1}∑Δ_i, 표준오차 s_Δ/√n(독립 seed 짝 가정)으로 보고하고 비용 성분·OTIF·법규·blocked order를 같은 대안에서 뽑는다. 기존 판정 계약이 seed별 최악 조건이면 평균 효과의 유의성만으로 채택하지 않는다. 추정 정밀도 개선과 엔진 정확성 인증의 차이는 Wright & Ramsay, https://doi.org/10.1287/mnsc.25.7.649 및 Fu et al., https://openreview.net/pdf/3a90850ebecc25b81a9534180c75842a2b672812.pdf 의 반대 사례로 뒷받침된다.

### 7.3 구현 여부를 결정할 최소 경제성 지표

[제안] 레버별로 실제 탐색 횟수 N_j, 추가 개발/계측 비용 A_j(가능하면 벽시계 또는 인시 단위를 구분), 기준 로그 구축 비용 B_j, cold 비용 F_{ji}, 재사용 비용 R_{ji}를 기록한다. 실행 비용만 단순화하면 이득은

$$
G_j=\sum_{i=1}^{N_j}(F_{ji}-R_{ji})-B_j .
$$

G_j≤0인 계열에는 복잡한 차분 엔진을 도입하지 않는다. 개발 인시·운영 비용은 CPU초와 직접 합산하지 말고 별도의 경제성 평가로 판단한다. 고정 예산을 가진 실험에서 cold 병렬 배치가 대안으로 존재하므로 같은 CPU·메모리·실제 동시성 제한에서 비교한다. 기준판 생성비를 누락하거나 코어 수가 다른 실험의 wall-time 비를 동일 비교로 표시하지 않는다. 55개 모두가 V4 대상이라고 선결정하지 않는 것이 본 관점의 핵심이다. 근거: Hybinette & Fujimoto (2001), https://doi.org/10.1145/508366.508370 ; Hanai et al. (2019), https://doi.org/10.1145/3301499 ; Walsh & Sirer (2004), https://doi.org/10.1145/985793.985797 .

## 8. 확인하지 못한 것 및 연구의 한계

- TAKT와 동일한 자동차 인바운드, 공유 트럭/도크, 30초 틱, 운전자 제약, 조립 동시 부품 조건 및 동일 장부의 cloning/updateable/exact-differential 독립 성능 재현: not found.
- Hybinette/Hanai의 원 논문 성능을 독립 연구자가 동일 코드·설정으로 재현 실패했다고 명시한 논문: not found. 원 논문 자체가 제시한 성능 역전은 확인했지만 replication failure라고 부르지 않는다.
- Ferenci의 17% 및 부하별 정확한 원표: 기존 총론에서 읽었으나 이번 공개 접근에서 독립 확인 not found.
- COW와 incremental state saving, reverse computation의 TAKT 조건별 최적 주기 및 보편 배율: not found.
- 55개 레버 전체의 동적 의존성, 최초 효과, cold 대비 비용 및 분류별 분포: not found.
- 유한 지평 IPA의 성립을 보이는 TAKT의 연속성 및 미분-기댓값 교환 증명: not found.
- 변형별 실제 난수 대응, 안정적 CRN 분산 감소율, coupling의 보편 수치 상한: not found.
- 실제 운영 차량 배차/자동차 조립에서 deterministic baseline 로그만으로 IS/DR이 모든 임의 변형과 법적 제약의 정확한 pathwise 평가를 대체한 공개 결과: not found.
- 디지털 트윈 표준이 규정하는 레버별 부분 재실행 인증 또는 일반적 선별 속도 기준: not found.
- 제시한 반례 fixture들의 TAKT 실행 결과는 이번 작업에서 코드 실행하지 않았으므로 not found. 메타모형의 실제 성능 또는 55개 레버별 채택 판정도 하지 않았다.

검색은 일반 웹 검색으로 학술 출판사·저자 원문·공식 기관·공식 구현 문서를 우선했다. 일부 출판사 DOI 본문은 접근 불가였고 공개 초록/검색 결과에 노출된 원문 발췌/저자 사전판으로 제한했다. DOI 본문 접근이 되지 않은 곳을 완독한 것처럼 쓰지 않았다. 모든 수치는 보고된 맥락과 함께 기재했고 별도 수학 예시는 명시했다. 전수 체계적 문헌고찰이나 독립 실험 재현이 아니다. not found는 이번 조사에서 확인 못 했다는 뜻이지 해당 연구가 존재하지 않는다는 증명이 아니다.

## 9. 최종 표 — 이 반대 증거 관점으로 우리 사례에서 바뀌는 것

| 우리 사례에서의 변경 | 근거(전체 URL) |
|---|---|
| 초기 전역 분기라면 고급 cloning보다 일반 짝 cold 배치가 빠를 수 있다는 가설을 실측한다. | https://doi.org/10.1145/508366.508370 ; https://doi.org/10.1145/3301499 |
| 의존성 기록은 우승자뿐 아니라 미선택 후보, 부정 읽기, 새 사건을 포함하고 정확성 누락 하나라도 있으면 강등한다. | https://doi.org/10.1145/1328438.1328476 ; https://doi.org/10.1145/1596527.1596530 ; https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html |
| 사건 수 감소나 COW 성공이 아니라 전체 wall time·저장/복원/로그/메모리로 손익 판정한다. | https://doi.org/10.1145/985793.985797 ; https://doi.org/10.1016/S0928-4869(97)00030-X ; https://doi.org/10.1007/978-3-030-47361-7_9 |
| 이산시간 IPA·작은 거리·점수 미분으로 OTIF나 법규 무차이를 인증하지 않는다. | https://doi.org/10.15807/jorsj.41.152 ; https://doi.org/10.1287/opre.39.5.724 |
| CRN의 실제 출력 상관과 RNG 의미상 대응을 점검한다. splitting 자식을 독립 짝으로 세지 않는다. | https://doi.org/10.1287/mnsc.25.7.649 ; https://doi.org/10.1145/2063384.2063405 ; https://doi.org/10.1016/j.spa.2008.02.017 |
| 행동 중첩이 없는 결정론 로그의 OPE는 점 추정 거절; 지원 부족·긴 지평·숨은 변수에 대한 검증을 별도 수행한다. | https://proceedings.mlr.press/v235/khan24b.html ; https://proceedings.mlr.press/v119/liu20a.html ; https://proceedings.neurips.cc/paper/2020/file/da21bae82c02d1e2b8168d57cd3fbab7-Paper.pdf |
| 높은 결정 일치율이나 낮은 평균 예측오차로 전체 경로·승자·제약을 인증하지 않는다. | https://doi.org/10.1007/978-3-032-37679-4_11 ; https://openreview.net/pdf/3a90850ebecc25b81a9534180c75842a2b672812.pdf ; https://doi.org/10.1287/mnsc.1050.0451 |
| 55개 레버 그룹 선별의 부호·상호작용·제거 후보 오류를 검사하고 독립 seed에서 최종 채택한다. | https://doi.org/10.1016/j.simpat.2017.12.003 ; https://pure.uvt.nl/ws/portalfiles/portal/15148903/2017_006.pdf |
| 정확한 재실행, 정책 통계 평가, 현실 모델 검증은 다른 판정이다. 기존 장부를 고정한 정확성 시험과 장부 보정 실험을 구분한다. | https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1016/j.mfglet.2022.11.009 |
