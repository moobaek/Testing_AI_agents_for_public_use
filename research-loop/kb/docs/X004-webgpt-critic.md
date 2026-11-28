---
id: X004-webgpt-critic
question_id: X004
domain: dispatch-loading
source: webgpt-critic
title: 트럭 가용시간의 파편화 비용
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #4 — 가용 트럭이 적다는 진단과 별개로 남은 운행시간·위치·적재능력이 잘게 쪼개져 실제 투어를 만들지 못하는 문제를 찾아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X004 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X004 비판 보고서 — 파편화가 감소해도 배송 가능성과 실제 서비스가 악화될 수 있는가

조사일: 2026-11-28. 조사 방식: 일반 채팅에서 웹 검색 및 출판사·공개 저자 원고·공식 저장소 확인. Deep Research 미사용. 이 문서는 찬성·일반 조사의 재작성물이 아니라 그 결론이 성립하지 않는 조건을 찾는 별도 보고서이다.

## 0. 결론: 지표의 존재 가능성과 정책의 정당성을 분리한다

**기존 X004의 파편화 함수는 같은 활용률에서 다른 운송 가능성을 구분할 수 있으나, 동일한 잔여 총량과 현재 배차 점수에서도 더 낮은 파편화가 더 적은 완료 가능 배송을 선택할 수 있다. 따라서 배차 정책 채택은 보류하고, 먼저 반례 검증을 통과시켜야 한다.**

- [확립: 논문이 보고한 범위] Weng 등(2023)의 GPU FGD는 실제 작업 트레이스를 사용한 할당 에뮬레이션에서 효과가 있었다. 원 논문 자체에 재현 배지가 있어 원 연구의 결과를 무근거 또는 재현 실패로 취급할 수 없다. 그러나 기본 실험은 단조롭게 작업을 채워 넣는 방식이고, 저자도 다음 요청 하나만 보는 지표의 저부하 최적성 한계를 인정한다. https://www.usenix.org/system/files/atc23-weng.pdf ; https://www.usenix.org/conference/atc23/call-for-artifacts
- [후속 탐색적 반대 증거] Ramesh 등(2026)의 Stanford 수업 프로젝트 보고서에는 도착 순서를 변경하면 FGD가 단순 Clustering보다 열세인 경우, 혼합 노드 크기에서 BestFit과 유사한 결과 및 균일 노드의 작은 추가 이점이 보고되어 있다. 동료심사 학회 논문이 아니며 본 조사에서 직접 실행하지 않았으므로 보편적 결론으로 승격하지 않는다. https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf
- [확립: 별도의 물류 문제] 시간의 평균값을 넣은 경로가 더 싸 보이면서 실제 시간창을 위반하는 수치 사례가 있다. 실제 이동시각에 따른 검증이 빠지면 파편화 측정도 틀린 입력을 물려받는다. Blauth 등(2024), Discrete Optimization, https://doi.org/10.1016/j.disopt.2024.100848 ; https://arxiv.org/abs/2205.00889
- [본 보고서의 수학적 반례] 잔여창의 단일 요청 적합성에 길이를 곱해 합산하면 동일 요청에 대한 대체 차량을 여러 번 보상하는데, 그 수요는 한 번밖에 완료할 수 없다. §3의 반례는 동일 총량·동일 수요에서 F가 60 대 80 견인차·분인데 공동 서비스 가능 건수 V는 2 대 3으로 역전됨을 보인다. 이는 문헌에서 측정된 수치가 아니라 기존 X004 정의로부터의 계산이다.
- [not found] 자동차 인바운드에서 GPU FGD를 그대로 이식한 동료심사 실패 연구, 성공 연구, 실제 OEM에서 독립적으로 재현한 경제 효과, 공개 통합 운전자·차량·화물·생산작지 원장 데이터. 발견되지 않았다는 것이 존재하지 않는다는 뜻은 아니다.

### 0.1 기존 보고서와의 관계

GitHub 플러그인으로 master의 research-loop/results/X004/webgpt.md를 열고 전문을 확인했다. 읽은 blob SHA: d79c813c6e306774ecaa759bb774de9424c439bb. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md

기존 보고서의 제약·법규·자산 분리·F와 V·unknown 처리·짝지은 실험을 상속한다. 특히 기존 §4.3과 §8은 공동 실행가능성 및 반증의 필요성을 이미 인정했다. 여기서는 그 주의사항이 실제로 어떤 수학적 실패와 관측 가능한 반증 기준을 낳는지 구체화한다. 기존 문헌 목록 S1~S13 중 꼭 필요한 원 GPU 논문, 공개 trace 및 artifact, 법규, 동기화/적재, 공통난수만 다시 참조한다. 새로운 핵심 근거는 후속 GPU 보고서, 시간의존 VRP 비교, 온라인 DARP 하한, GPU 공유의 물리적 한계 및 독립 데이터의 불충분성이다.

프로젝트 내부 요약(00-PROJECT-BRIEF.md, 2026-11-28)은 자체 측정이며 미승인·미재현 자료이다. 공개 URL: not found. Leipzig의 30초/틱, 24,780틱/판, 유한 종료 조건을 사용하되 나머지 판의 기간·차량 구성·실제 코드 버전은 추정하지 않는다. 외부 수요, 원래 장부, 법적·물리적 제약은 동결한다. 새로운 모형을 넣어 기준판보다 유리한 법규·후보·미래 정보를 얻도록 하지 않는다.

## 1. GPU 쪽 반대 증거와 재현 범위

### 1.1 원 논문의 실제 성과: 과장하지 않고 받아들일 부분

Qizhen Weng, Lingyun Yang, Yinghao Yu, Wei Wang, Xiaochuan Tang, Guodong Yang, Liping Zhang, 2023, *Beware of Fragmentation: Scheduling GPU-Sharing Workloads with Fragmentation Gradient Descent*, USENIX ATC 23, pp. 995–1008. 원문 §4–7, Fig.7/9, Table 1 및 첫 페이지 배지 확인. https://www.usenix.org/conference/atc23/presentation/weng ; https://www.usenix.org/system/files/atc23-weng.pdf

| 보고된 성과 | 정확한 비교 경계 | 물류에서 주장할 수 없는 결론 |
|---|---|---|
| 미할당 GPU 33–49% 상대 감소, 추가 150–290 GPU | 약 6,200 GPU 클러스터에 작업을 순차 투입한 에뮬레이션, §6.2 | 트럭 대수 33–49% 절감, OTIF 33–49% 증가 |
| 파편화율 24–44% 상대 감소 | 누적 도착 요청량이 총 GPU 용량의 90%인 지점, §6.2 | 배송 완료율·정지비용 감소 |
| 점유 노드 55–70% 감소 | GPU 할당률 20%인 초기 상태, §6.2 | 같은 비율의 실제 전력·유류비 감소 |
| 10회 반복, 평균과 표준편차 | 요청 복원추출, 총 요청량/총 GPU 용량=100%에서 미할당량 평가, §6.1 | 실제 시간순·작업 종료·재배치가 반영된 운영 결과 |

수치 원문: https://www.usenix.org/system/files/atc23-weng.pdf (pp. 1003–1004). 여기서 미할당량 상대 개선은 (U_base−U_FGD)/U_base이고, 총 용량 대비 증가율은 (U_base−U_FGD)/C_total이다. 서로 다른 분모이다. 예를 들어 290/6,212≈4.67%p(6,212는 공개 artifact의 예시 분모, https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md). 이는 산술 예시이며 위 수치의 모든 실험에 같은 정확한 분모를 부여하지 않는다.

원 논문은 첫 페이지에 Available / Functional / Reproduced 배지를 달고 있다. ATC 2023의 공식 기준에서 Reproduced는 제출 아티팩트로 핵심 결과를 허용 오차 내 재생할 수 있음을 뜻한다. 물류로의 전이, 어떤 분포에서도 우월함, 실환경 인과 효과 인증은 아니다. 공식 기준: https://www.usenix.org/conference/atc23/call-for-artifacts ; 배지 원문: https://www.usenix.org/system/files/atc23-weng.pdf

원 저자들의 §7 한계: 다음 작업 하나만 고려하면 스케줄러 독립적인 지표를 만들 수 있으나 여러 후속 작업을 고려하려면 그 사이 배정 정책의 영향이 들어온다. 저부하에서 한 단계 지표가 무딘 경우 BestFit 등과 결합하는 방법을 제안했다. 이것은 휴리스틱이지 전역 최적성 증명이 아니다. https://www.usenix.org/system/files/atc23-weng.pdf

### 1.2 추가 원자료: 2026년 재현 보고서가 보여주는 도착 순서 실패

Varun Ramesh, Jiayu Chang, Hyeonggyu Kim, Stefan Gabriel Ene, 2026, *Pack Smart, Schedule Fair: Unifying Heterogeneity and Fragmentation Awareness in GPU Scheduling*, Stanford Advanced Networking and Distributed Systems 수업 최종 프로젝트 보고서(Winter 2026). 정식 학회·저널 동료심사 출판: not found. 문서의 §IV–VII 및 Appendix Table II 본문 확인. URL: https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf

이 자료는 독립 재구현 및 Gavel+FGD 결합을 보고한다. 원 논문의 평균적 장점을 전면 부정하지 않으면서 입력 순서가 성능을 반전시킬 수 있다는 약한 수준의 직접 반대 증거이므로 유용하다. 다음은 Table II의 숫자를 산술 비교한 것이다. 90% cluster scale, 누적 도착 GPU 요구량=해당 클러스터 용량의 96%인 지점의 미스케줄 요청 GPU 환산 합계(장치 개수의 정수 카운트가 아님)이다.

| 도착 순서 | FGD | Clustering | Random | FGD/Clustering | FGD 판정 |
|---|---:|---:|---:|---:|---|
| 원 trace 시간순 | 480.0 | 205.5 | 522.0 | 2.34 | Clustering보다 열세 |
| 요구량 오름차순 | 2167.0 | 835.0 | 1029.0 | 2.60 | 둘보다 열세 |
| 요구량 내림차순 | 110.2 | 129.0 | 107.6 | 0.85 | Clustering보다 우세, Random보다 열세 |
| 단계 01234 | 1890.0 | 808.0 | 993.0 | 2.34 | 둘보다 열세 |
| 단계 12034 | 1318.0 | 332.0 | 925.0 | 3.97 | 둘보다 열세 |
| 단계 24031 | 949.0 | 162.0 | 586.0 | 5.86 | 둘보다 열세 |
| 단계 31042 | 124.0 | 267.9 | 421.7 | 0.46 | 둘보다 우세 |

원 표 URL(수치), https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf ; 비율은 이 보고서 계산. 단계 번호는 0=CPU only, 1=0<GPU<0.5, 2=0.5≤GPU<1, 3=1 GPU, 4=다중 GPU. 5/7에서 Clustering이 더 낫고 그중 4/7에서 Random도 FGD보다 낫다. 원문 §VI-E의 일반적 서술(2–3배)보다 두 단계의 표 수치 비율은 더 크므로 표 자체의 분모와 계산을 우선한다. 7개 입력 조건은 7개의 독립 운영 현장이나 확률표본이 아니다. 이를 71%의 일반적인 실패 확률로 해석하지 않는다.

**우리 판의 대응**: 외부 작지의 유형별 총량이 동일하더라도 작은 화물 선행, 큰 화물 선행, 특정 부품의 연속 발생, 조립 JIT 시간대가 다르면 결과가 달라질 수 있다. 따라서 정적 p_m 하나로 전 기간을 대변하는 정책을 검증하지 않고 바로 채택해서는 안 된다. 실제 판에 존재하는 수요 변화는 원래 입력을 그대로 실행한 층별 분석으로 확인하며, 인위적 순서 조작은 별도 합성 스트레스 시험으로 표시한다.

### 1.3 추가 원자료의 무효 결과와 그 보고서 자체의 약점

같은 Stanford 보고서 §V–VI는 혼합 크기 노드에서 BestFit과 FGD가 비슷하며, 균일 크기 노드에서 주요 정책의 차이가 작아짐을 보고한다. 초록에서는 mixed topology에서 파편화 30–40% 상대 감소, 최대 8%p 활용률 증가, 고부하 처리량 17% 증가를 보고한다. 하지만 §V의 비교 결과는 FGD만의 고유 이점이 아니라 일반 BestFit도 함께 개선된 경우를 포함한다. Fig.6 및 Appendix Fig.12의 Random과 기타 정책은 완전히 겹치지 않으므로 “차이 없음”을 모든 정책·모든 조건에 대한 엄밀한 등가 검정으로 해석하지 않는다. https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf

또 Table I의 비교 두 구성은 노드 크기 분포뿐 아니라 GPU 종류·총 용량도 다르다. 이 비교로 노드 크기 분산만이 유일한 인과 원인이라고 확정할 수 없다. 독립적으로 다른 요소를 동결한 완전 요인 교차실험에 대한 근거: not found. 수업 보고서 §VII도 replay가 실제 시스템의 피드백을 누락할 수 있고 마이그레이션·선점 오버헤드가 모형에 빠졌음을 밝힌다. 따라서 이 자료는 실패 조건을 찾는 연구 단서이며, 원 연구의 전체 재현 실패나 물류에서의 확립된 정량 결과가 아니다.

별도 논리 반례: 동일한 정격 8-GPU 노드 두 개라도 잔여가 (4,4) 대 (8,0)이면 한 노드의 8 GPU가 필요한 요청은 후자만 가능하다. 이는 단순 산술/할당 제약에 의한 반례이지 논문의 실험값이 아니다. 정격 동질성은 상태 동질성을 보장하지 않는다. 같은 모델의 트럭이라도 위치, 법정 시간원장, 적재물, 다음 예약이 다르면 상태 이질성이 생긴다.

### 1.4 GPU 공유 단위는 물리적 서비스의 단위가 아니다

NVIDIA GPU Operator v24.9 공식 문서는 time-slicing 복제 자원이 GPU 메모리·장애 격리를 제공하지 않고, 요청 개수의 증가가 비례적인 연산 능력을 보장하지 않는다는 점을 설명한다. MIG의 격리와 구분해야 한다. https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/24.9/gpu-sharing.html

이 문서는 Weng 논문의 Alibaba 구현이 해당 모드라는 증거가 아니다. 오히려 다른 GPU 공유 방식으로 옮길 때조차 할당량과 실제 서비스가 달라질 수 있는 경고이다. 트럭에서 0.5대 예약을 두 화물이 각자 독립적으로 사용하는 것으로 가정하거나 빈 트레일러 두 대를 같은 견인차가 동시에 당길 수 있게 해서는 안 된다. 한 차량이 여러 화물을 동시에 싣는 것은 같은 운송 경로·취급 제약 하에서의 공동 운송이지 독립적인 차량 시간 공유가 아니다.

## 2. 잔여 운송창: 정적인 GPU bin 가정이 틀리는 경우

### 2.1 최소 모델과 검증 책임

아래는 새 정책 제안이 아니라 기존 X004의 검증 대상으로 상속할 가정이다. 법규 참고: Regulation (EC) No 561/2006, Articles 6–9, https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 운전자 일정: Asvin Goel, 2009, Transportation Science 43(1), https://doi.org/10.1287/trsc.1070.0226 ; 자산 동기화: Michael Drexl, 2012, Transportation Science 46(3), https://doi.org/10.1287/trsc.1110.0400 ; 적재: Corinna Krebs, Jan Fabian Ehmke, Henriette Koch, 2021, OR Spectrum 43, https://link.springer.com/article/10.1007/s00291-021-00645-w . 이 문헌은 일반 보고서와 중복되나 제약 자체의 출처로 유지한다. 구현의 실제 지원 범위는 not found.

시각 t의 운송창 w=(v,d,h,[a,b),x_start,x_required,L,ℒ,R)에는 견인차 v, 운전자 d, 트레일러 h, 시작·종료 틱 a,b, 출입 위치, 실제 화물 목록 L, 운전 및 휴식 이력 ℒ, 기존 예약 R가 필요하다. 한 견인차의 시간 단위는 서로 겹치지 않게 센다. 트레일러가 없는 견인차, 견인차 없는 트레일러, 운전자가 없는 차량을 곧바로 배송 가능한 트럭으로 보지 않는다. 차량 교환과 재적재는 엔진이 허용하는 범위에서만 고려한다.

정차 j의 도착 a_j, 서비스 시작 y_j, 종료 z_j [틱], 이동시간 τ_ij(u) [틱], 서비스시간 b_j [틱], 정차창 [e_j,l_j], 별도 적법 휴식·연결에 든 시간 ρ_j [틱]에 대해(중복 시간 합산 금지):

$$
a_j=z_{j-1}+\tau_{j-1,j}(z_{j-1})+\rho_j,\quad
y_j\ge\max(a_j,e_j),\quad z_j=y_j+b_j,\quad y_j\le l_j.
$$

정차창이 종료 기준이면 z_j≤l_j로 검증한다. 기존 작지 납기처럼 지각비용으로만 처리되는 조건을 하드 정차창으로 바꾸지 않는다. 화물 집합 L_j^−에서 하역 U_j 후 집하 P_j를 추가:

$$
U_j\subseteq L_j^-,\quad L_j^+=(L_j^-\setminus U_j)\cup P_j,\quad
\sum_{i\in L_j^+}q_i^r\le C_h^r .
$$

r은 kg, m³, 슬롯 등 차원, q는 해당 차원의 화물량, C는 트레일러 한도. 질량·체적의 합은 필요조건에 불과하므로 하역 중간 상태, 각 정차 직후의 배치·축하중·통로·호환·선후 순서까지 기존 물리 검증기에서 확인한다. 상태 전이 전체에 대해 ℒ_d(j+1)=LegalTransition(ℒ_d(j), activity_j, duration_j)를 적용한다. 단순 min(잔여 연속,일일,주간,2주 운전시간)으로 완전한 운송창을 계산하면 중간 휴식 이후 회복이나 다른 작업을 잘못 취급할 수 있다. 기존 EU 판 내부 설정은 540틱 연속, 90틱 휴게, 1,080틱 일일, 1,320틱 일일 휴식(내부 요약/공개 URL not found). 유럽 규정의 적용 예외와 각 판 코드의 완전한 구현 여부는 별도로 검증하며 실험팔에서만 수정하지 않는다.

| 실패 유형 | 유효창으로 오인하는 조건 | 별도 반증 검사 |
|---|---|---|
| 위치 무시 | 자유 견인차가 있어도 집하 위치에 기한 내 도달 불가 | 도착 함수와 후속 약속의 위치까지 검증 |
| 누계 무시 | 같은 60분 잔여창 중 한 운전자는 필요한 휴게/일일 제약이 다름 | 운전자 ID별 법정 상태 전이 replay |
| 연결 무시 | 트레일러가 비어 있고 견인차도 유휴이나 서로 다른 장소 | 연결 전후 위치, 결합시간, 두 자산의 예약 충돌 검사 |
| 적재 무시 | 부피는 충분하나 하역할 물건이 막힘, 하역 후 축하중 위반 | 실제 화물 위치 및 정차별 물리 증명서 |
| 공유 자원 무시 | 각 투어는 단독 가능하나 같은 도크 시간에 충돌 | 독립 공동 스케줄러/오라클 |
| 기회 회복 무시 | 지금 부적합하나 휴게·하역·도착 후 가능 | 동일 t에서 상태 전이가 있는 시간 확장 검사 |

유휴(idle)는 점유/가동 상태이고, 파편화(fragmentation)는 지정한 수요·후보 집합·시간 범위에서의 이용 불가능성이다. 법적 휴식, 정비는 비가용으로 별도 계상한다. 현재 알려진 후보 없음은 NA이며 낭비가 아니다. 특히 생산의 정지 비용에 사용되는 idle은 공장 상태이지 트럭 파편화가 아니다. 각 원인 정의는 프로젝트 요구에 맞춘 모델 설계이다.

### 2.2 평균 이동시간이 만드는 실제 반대 증거

Jannis Blauth, Stephan Held, Dirk Müller, Niklas Schlomberg, Vera Traub, Thorben Tröbst, Jens Vygen (2024), *Vehicle routing with time-dependent travel times: Theory, practice, and benchmarks*, Discrete Optimization 53, 100848. 공개 저자 원고 v2 §5 및 Table 4–5 확인(텍스트). https://doi.org/10.1016/j.disopt.2024.100848 ; https://arxiv.org/pdf/2205.00889 ; 데이터 https://gitlab.com/muelleratorunibonnde/vrptdt-benchmark

일반 pickup-and-delivery 벤치마크 30개, 총 35,000 tasks에 대해 모든 계획을 시간의존 이동시간으로 다시 평가한 Table 4의 결과:

| 계획 시 사용한 이동시간 | 투어 수 | 비용 상대차(시간의존 기준) | 지각 집하/납품 건수 | 최대 지각 초 |
|---|---:|---:|---:|---:|
| 시간의존 | 1126 | 0% | 0 | 0 |
| 최악시간 상수 | 1257 | +10.2% | 0 | 0 |
| 최악과 평균의 중간 | 1184 | +4.1% | 406 | 337 |
| 평균시간 상수 | 1111 | −1.2% | 3371 | 1094 |

출처: 위 공개 원고 p.27 Table 4(각 행은 30 인스턴스의 합, 비용은 저자 목적함수이며 TAKT의 장부가 아님). 지각 분모의 참고로 저자 자료의 1시간 창은 집하 4,638, 납품 17,051개라고 명시된다. 지각 건수가 어느 창 종류에 속하는지 표로 전부 분해되지는 않으므로 임의로 3371/35000을 OTIF로 환산하지 않는다.

이 논문의 반대 증거는 “평균 이동시간이면 실제보다 1.2% 싸 보일 수 있다”가 아니라 **같은 검증 이동 모델로 평가할 때 낮은 비용에도 많은 하드 시간창 위반이 남았다**는 것이다. 모든 판에 실도로 데이터를 도입하라는 뜻도 아니다. 현재 시뮬레이터가 고정 이동시간을 사용하면 그 엔진의 제약 아래 동일 비교가 1차이다. 시간의존/불확실 이동은 양팔을 똑같이 바꾼 별도의 모델 민감도 실험이다. 최악시간 과대보수화 역시 유효창을 부당하게 지울 수 있으므로 무조건 안전하다는 이유로 택하지 않는다.

## 3. 파편화 함수의 수학적 실패 — 기존 보고서의 §4.2에 대한 직접 반례

아래 식과 수치는 기존 보고서 정의로부터 본 보고서에서 유도한 것이고 외부 실험값이 아니다. 근거가 되는 기존 정의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md ; 원 GPU의 분포 가중 개념: https://www.usenix.org/system/files/atc23-weng.pdf

### 3.1 상속할 점수

같은 기준 시각 t와 예측 범위 T, 동일한 공개 요청 집합 M, 고정 가중치 p_m≥0, Σ_m p_m=1을 사용한다. c_w=b_w−a_w [견인차·틱]은 한 견인차의 중복 없는 자유 구간 길이, I_wm(s)=1은 요청 m 전체를 w에서 다른 확정 약속을 지키며 완료하는 적법·물리적 경로가 적어도 하나 있음을 뜻한다.

$$
U(s)=\sum_w c_w,\quad
F_p(s)=\sum_w c_w\sum_m p_m(1-I_{wm}(s)),\quad
A_p(s)=U(s)-F_p(s).
$$

$$
\phi_p(s)=F_p(s)/U(s)\;(U>0),\qquad
\Delta F_p(a)=F_p(s^a)-F_p(s).
$$

F와 U,A는 견인차·틱, φ는 무차원, s^a는 시계를 진행하지 않고 행동 a를 예약한 상태다. U=0이면 F=0, φ=NA. M이 없으면 F도 NA. F=0을 무조건 완전 효율로 판정하지 않는다. 해석: 무작위로 뽑은 *단일* probe 요청에 대해 부적합한 자유시간 길이의 기댓값. 시간의 기대 낭비 실측량, 공동 배송건수, 경제 비용과 같지 않다.

### 3.2 엄밀한 반례 K01: 동일 총량이어도 낮은 F와 높은 V가 반대

합성 환경: 4대의 동일 견인차와 각자 적합한 트레일러·운전자, 모두 60분 자유창. 3대는 X, 1대는 Y에 위치한다. 알려진 잔여 요청 m1,m2는 X 지역, m3는 Y 지역이며 각각 창 전체 60분을 요구하는 불가분 투어다. X와 Y 간 이동을 포함하면 해당 요청 창에 늦으므로 원격 서비스는 불가. 현재 반드시 할 요청 j는 중간의 집하 위치에서 시작하고 X/Y 어느 차량이든 같은 추가 거리·시간·적재량으로 60분 내 수행할 수 있다고 설계한다. 모든 기존 점수와 현재 요청 서비스가 동점이고 도크·재고·법규·다른 예약은 충돌하지 않는다. 두 지역의 추가 차량·운전자·트레일러 증설은 없다.

현재 요청 j는 잔여 probe 집합에서 공통 제외. p_1=p_2=p_3=1/3. 상태별 I 행렬의 각 행은 자유창, 열은 m1,m2,m3:

$$
I_{\rm before}=\begin{pmatrix}1&1&0\\1&1&0\\1&1&0\\0&0&1\end{pmatrix},
\quad
I_{\rm after,A}=\begin{pmatrix}1&1&0\\1&1&0\\1&1&0\end{pmatrix},
\quad
I_{\rm after,B}=\begin{pmatrix}1&1&0\\1&1&0\\0&0&1\end{pmatrix}.
$$

A=Y 차량에 현재 요청 j를 배정, B=X 차량에 배정. 각 창에서 하나의 잔여 요청만 수행 가능하므로 V는 최대 매칭 크기(완료 가능한 고유 요청 건수)로 정확히 계산된다.

| 상태 | 남은 창 X/Y | U(견인차·분) | F(견인차·분) | φ | A_p(견인차·분) | V(건) | ΔF(견인차·분) |
|---|---|---:|---:|---:|---:|---:|---:|
| 배정 전 | 3/1 | 240 | 100 | 41.67% | 140 | 3 | — |
| A: Y 차량 소비 | 3/0 | 180 | 60 | 33.33% | 120 | 2 | −40 |
| B: X 차량 소비 | 2/1 | 180 | 80 | 44.44% | 100 | 3 | −20 |

계산: X의 각 창은 60×1/3=20분 파편, Y는 60×2/3=40분 파편. F_before=3×20+40=100, F_A=3×20=60, F_B=2×20+40=80. 기존 ΔF 최소 정책은 A를 선택하지만 알려진 잔여 서비스가 3→2로 감소한다. B에서는 3건 모두 가능하다. 현재 j 포함 최대 완료량은 A 3건, B 4건. 30초 틱으로 바꾸려면 모든 시간 열에 2를 곱하면 된다.

여기서는 거리, 점유시간, 순수 패킹, U, 수요 분포, 현재 요청 및 정격 용량이 동일하다. φ 또는 A_p로 바꿔도 잘못된 순서가 유지된다. 이는 파편화가 빈 시간·활용률보다 유용한 모든 경우를 부정하지 않는다. 하지만 “ΔF 최소가 잔여 공동 서비스 최대를 항상 보장한다”는 명제는 반증한다. 기존 S_0가 B를 택하도록 봉인하면 동점 해소 F가 확실히 퇴보하는 단위시험이 된다. 기존 S_0가 A를 택하면 해당 사례에서 개선 없음으로 기록한다. 실제 엔진 실행: not found.

### 3.3 반례 K02: 같은 F는 같은 공동 서비스가 아니다

2개의 60분 창, 각각 60분짜리 요청 두 개, 균일 가중치. 상태 C는 두 요청이 첫 차량에서만 가능(I 행렬 11/00), 상태 D는 서로 다른 차량에서 각각 하나만 가능(10/01). U=120, F=60, φ=0.5로 동일하다. 그러나 C의 V=1, D의 V=2이다. F의 요약값만으로 V를 복원할 수 없다. 공용 도크나 재고 예약의 충돌까지 더하면 I의 전체 행렬이 동일하고 V만 다른 사례도 만들 수 있다(두 차량의 단독 실행가능 경로가 같은 단일 도크 시간대를 반드시 점유하는 경우 대 서로 다른 시간대가 허용되는 경우).

여기서는 동일 U의 조건하에서도 F의 정보손실이 발생한다. 행렬을 저장하고 공동 경로 오라클에서 고유 요청의 중복 보상을 제거할 필요가 있다.

### 3.4 반례 K03: F 최소화가 총량 소비를 보상

$$
\Delta F=\Delta U-\Delta A.
$$

다른 현재 후보가 같은 점수이나 점유시간이 다를 수 있다. 합성 상태에서 A는 불필요한 공차 이동으로 남은 창 U=20분을 만들고 어떤 잔여 요청도 맞지 않아 F=20, V=0. B는 U=60분을 남기고 동일 가중치 두 요청 중 하나를 완료할 수 있어 F=30, V=1. F는 A를 더 낮게 평가한다. 이는 기존 일반 보고서 §4.4의 경고를 수치화한 것이다. 같은 시점·같은 probe에서 비교해도 ΔU 통제가 없으면 나쁜 행동에 낮은 F를 부여할 수 있다. φ만으로도 §3.2를 해결하지 못한다. U, F, A, V, Δdistance, Δoccupied 모두 기록할 이유다.

### 3.5 반례 K04: 긴 창의 전체 길이를 보상하는 이진 적합성

60분 창에서 요청 m 하나가 유일하게 출발 가능한 틱 u=a에서만 실행 가능하더라도 I_wm=1이므로 F=0(단일 요청)이다. 또 다른 60분 창에서 20분짜리 요청이 어느 시각에도 출발 가능해도 동일하게 F=0이다. 두 창의 취약성/복원력은 다르다. 길이가 2배인 창에서 하나의 가능한 출발점만 생기면 A가 2배 증가할 수도 있지만 완료 건수는 그대로 1이다.

진단용 시작점 지표를 별도로 제안:

$$
J_{wmu}=\mathbf1[\exists\text{ 적법한 완결 경로, 출발 }u],\quad
B_{wm}=\sum_{u=a_w}^{b_w-1}J_{wmu}\quad[\text{출발 앵커 수}].
$$

B/c_w는 창 내부 가능한 이산 출발점의 비율이지 처리량이 아니다. 긴 요청은 본질적으로 늦은 출발점이 적으므로, 완결 경로의 최소 소요시간 ℓ_m을 기준으로 한 후보 앵커 수 max(0,c_w−ℓ_m+1)도 병기할 수 있다. ℓ_m은 동일 모델의 하한 [틱]이며 법정 시간·위치·도크를 무시한 경우 낙관적 분모라는 점을 명시한다. 앵커들이 서로 겹치는 경로라는 사실 때문에 이 수치 역시 V를 대체하지 못한다.

### 3.6 반례 K05: 후보 생성기를 평가 정답으로 재사용하는 순환 논증

생성 후보 집합 R_gen ⊆ 실제 모델 내 전체 feasible route 집합 R_true라고 하자(검증되지 않은 후보는 제외). 탐색한 것만으로 I_gen을 구하면 I_gen≤I_true일 수 있으므로 F_gen≥F_true. 탐색 예산을 줄이기만 해도 F가 증가한다. 새로운 정책이 자기 점수를 낮추는 후보를 더 많이 열거하면, 물리 변화 없이 지표가 개선될 수 있다. 반대로 동일 후보가 실제로 불가능한 거짓 양성이라면 부등식도 보장되지 않는다.

unknown(시간초과·자료 없음)은 0/1로 확정하지 않고 F_L,F_U를 계산한다. 후보 간 F 차이가 구간상 겹치면 기존 tie-break로 복귀한다. 검증 정답은 별도 구현의 소규모 완전 열거 및 제약 검사, 큰 문제는 최적 하한/상한을 사용한다. 동점 집합의 후보가 누락되지 않았는지도 기록한다. 현재 TAKT 후보 생성기 완전성/시간초과율: not found.

### 3.7 반례 K06: 수요 분포 오류가 순위를 뒤집는다

두 상태 E,F 각각 60분 자유창 하나, E는 m1만, F는 m2만 서비스 가능. 학습 분포 p=(0.9,0.1)이면 F_p(E)=6, F_p(F)=54 견인차·분이다. 실제 도착 분포 q=(0.1,0.9)이면 F_q(E)=54, F_q(F)=6으로 역전된다. 이는 인위적인 분포 편향을 보여주는 계산 예시이며 실제 판의 확률 추정치가 아니다.

민감도를 유도한다. G_m(s)=Σ_w c_w(1−I_wm)∈[0,U(s)]. TV(p,q)=(1/2)Σ_m|p_m−q_m| (총변동거리, 무차원). 양·음의 확률차 합이 각각 TV이므로

$$
|F_p(s)-F_q(s)|=\left|\sum_m(p_m-q_m)G_m(s)\right|
\le U(s)\,TV(p,q).
$$

$$
|\Delta F_p(a)-\Delta F_q(a)|
\le [U(s^a)+U(s)]\,TV(p,q).
$$

두 행동 a,b의 순위 비교는 공통 s_before가 상쇄되므로 더 직접적으로

$$
|[F_p(s^a)-F_p(s^b)]-[F_q(s^a)-F_q(s^b)]|
\le [U(s^a)+U(s^b)]\,TV(p,q).
$$

확률차가 작다는 것을 입증할 근거가 없으면 ΔF의 작은 차이를 신뢰할 이유가 없다. 홀드아웃에서 수요 분포의 시간대·지역·부품 유형별 안정성을 측정하고, 검증으로 얻은 TV 범위에서 순위가 보존되는지를 별도 계측한다. 허용 TV의 경험적 기준값: not found. 이는 새로운 확률적 배차 정책의 도입이 아니라 실패 민감도 분석이다. 외부 근거(도착 순서 민감도): https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf

## 4. 미래 예측·자산 기여를 믿으면 안 되는 이유

### 4.1 미래를 모르는 정책의 구조적 한계

Ananya Christman, Christine Chung, Nicholas Jaczko, Marina Milan, Anna Vasilchenko, Scott Westvold, 2017, *Revenue Maximization in Online Dial-A-Ride*, ATMOS 2017, OASIcs. 출판사 초록에서 해당 온라인 수익 최대화 모형의 결정론적 알고리즘 경쟁비가 무한일 수 있음을 보고한다. https://drops.dagstuhl.de/entities/document/10.4230/OASIcs.ATMOS.2017.1 ; https://doi.org/10.4230/OASIcs.ATMOS.2017.1

최대화 문제에서 경쟁비는 보통 sup_σ OPT(σ)/ALG(σ)로 표현한다(σ=요청열, OPT=미래를 아는 최적 수익, ALG=온라인 정책 수익, ALG=0<OPT일 때 무한). 이 논문의 수익·요청·그래프 가정은 우리 자동차 원장과 다르므로 우리 판에 정리를 그대로 적용하지 않는다. 의미는 미래를 모르는 정책에 보편적 성공을 주장하려면 추가 입력 가정이 필요하다는 점이다.

직접 구성한 쌍둥이 미래(합성): t에서 같은 S_0와 같은 상태를 가진 두 행동은 X/Y 중 한 지역의 유일 자유차량을 현재 서비스에 사용한다. 미래 σ_X는 X에만 가능한 요청, σ_Y는 Y에만 가능한 요청이 발생한다. 두 미래는 결정 t까지 완전히 동일하며 각 시나리오 내에서 A/B 외부 수요도 동일하다. 고정된 결정론적 tie-break는 하나의 행동을 택하고 두 미래 중 한 곳에서는 유일한 추가 서비스 기회를 잃는다. 미래를 알지 못하므로 두 미래 모두 최적일 수 없다. 이 테스트는 미래 수요 정보를 정책에 넘겨주기 위한 실험이 아니라, 관측 가능 정보와 오라클 정보의 경계 검증이다.

### 4.2 길게 남긴 시간창과 실제 생산가치는 별개

Fabian Akkerman, Martijn Mes, Willem van Jaarsveld (2025), *A comparison of reinforcement learning policies for dynamic vehicle routing problems with stochastic customer requests*, Computers & Industrial Engineering 200, 110747. 문제의 작은 변경에도 정책 상대 성능이 변할 수 있고, 신경망 기반 정책은 추가 계산비용을 가질 수 있다는 비교 결과를 보고한다. https://doi.org/10.1016/j.cie.2024.110747 ; https://research.tue.nl/p/en/research-outputs/a-comparison-of-reinforcement-learning-policies-for-dynamic-vehic

이는 FGD의 직접 실험이 아니다. 동일한 미래 수요 가치 개념을 쓰더라도 추상화와 적용 문제에 민감하다는 간접 근거이다. Ghiani, Andrea Manni, Emanuele Manni (2022), Computers & Operations Research 147, 105943도 기존 anticipatory DPDP의 실시간 규모 부담을 지적하며 자체 대안을 검증했다. https://doi.org/10.1016/j.cor.2022.105943 ; https://iris.cnr.it/handle/20.500.14243/524155 . 두 논문의 출판사 초록/기관 서지 확인에 한정하고, 전체 정량 표를 임의 추출하지 않는다.

우리 판의 보완 부품 반례(내부 공정 구조로부터의 계산): 조립 한 배치가 부품 A,B를 각각 1개 요구하고 현재 둘 다 0개라 하자. 추가 배송으로 A 10개를 받아도 B=0이면 시작 가능한 배치는 min(floor(10/1),floor(0/1))=0. A 1개+B 1개가 오면 1배치 가능(공정 여유와 수요 충족 가정). F 감소나 배송 건수/물량 증가가 작지 정시율로 연결된다는 증명은 아니다. 내부 자료의 공개 URL: not found. 일반 보고서의 공급망 목적함수와 일치시키되 가중치 p_m를 사후 OTIF에 맞추어 튜닝하지 않는다.

### 4.3 견인차·트레일러·화물 기여의 합산 오류

원인 완화로 검증한 결과를 자산별 금액 기여로 그대로 바꾸는 것도 위험하다. V(S)를 제약 그룹 S만 가상 완화한 오라클의 공동 서비스 건수라 하자. 예를 들어 위치 문제 L과 트레일러 호환 문제 H가 동시에 존재하면 V(∅)=V({L})=V({H})=0, V({L,H})=1이 가능하다. 단독 완화 기여가 둘 다 0이지만 두 제약 모두 필수 병목이다.

반대로 둘 중 하나만 풀어도 가능하면 V(∅)=0, V({L})=V({H})=V({L,H})=1이므로 단독 효과의 합은 2인데 실제 공동 효과는 1이다. 따라서 제약 완화 순서와 상호작용을 기록한다.

$$
\eta_{LH}=V(\{L,H\})-V(\{L\})-V(\{H\})+V(\varnothing)
$$

η는 가중 배송 건수(양수=보완, 음수=중복의 예)이며 인과적인 실차 비용 분해가 아니다. 위 값은 합성 반례의 계산이다. 실제 실행 정책에서 법규나 적재 제약을 완화하지 않는다. 이는 원인 진단용 완화 오라클이다. 견인차 시간 F [견인차·틱], 트레일러 잔여 질량시간 [kg·틱], 트레일러 공간 [m³·틱], 화물 미서비스량 [개 또는 kg]을 독립 보고한다. kg+틱 같은 합은 금지. 소스별 실제 기여계수: not found. 자산 간 결합의 모델 근거: Drexl(2012), https://doi.org/10.1287/trsc.1110.0400 ; 기존 정의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md

## 5. 공개 trace·artifact의 역검증과 트럭 데이터 대체의 함정

### 5.1 파일 존재와 재현을 분리

| 자료 | 검증한 사실 | 무엇이 빠져 있는가 |
|---|---|---|
| Alibaba 2023 GPU trace README | 전체 1,523 노드, 8,152 작업, 자원 요구량·생성/배정/삭제 시각(초), GPU 종류 | 실제 자동차 운송 데이터가 아니며 미관측 신규 요청의 시계열 예측 정확성, 실제 서비스시간·작지 경제가치의 근거 아님 |
| HKUST ADSL Kubernetes Scheduler Simulator | 원 논문용 Go 스케줄러/에뮬레이터와 비교 정책, config·실행 스크립트 | 이번 조사에서 소스 빌드·실행·모든 결과 재현하지 않음 |
| experiments README | 예시 로그는 GPU 장치 개수 기준 99.6%(6189/6212), milliGPU 할당률 95.3%(5919410/6212000), 잔여 대비 파편화율 99.58%를 별도 표시 | 문서 예시는 새로 실행한 결과가 아니며 실측 GPU 연산 활성률과 다름 |
| Stanford 2026 보고서 | 별도 재구현 및 입력 순서 실험을 문서로 확인 | 원시 로그·재현 코드·동료심사 확정 결과 직접 검증: not found |

URL: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md ; https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf

원 논문의 inflation, 원 trace의 실제 생성 시간순, 도착·삭제를 고려한 동적 재생은 서로 다른 실험이다. artifact의 expected_results를 읽어서 새 재현에 성공했다고 쓰지 않는다. 새로 실행할 때는 입력 CSV 해시, 선택한 노드 subset, 작업 가중치 산출 시점, 순서, config, 코드 SHA, 스케줄러 종류, RNG, 캐시 출처, 신규 raw 로그, 분모를 manifest에 보존해야 한다. 기존 artifact 결과와 현재 실행 결과가 별개임을 표시한다. 재현 차이의 허용범위는 사전 지정한다. GPU 재현에서 운영시간과 삭제를 현실적으로 반영한 효과를 트럭에 환산하는 방법: not found.

### 5.2 공개 물류 데이터의 범위: “비슷해 보이는 데이터”로 검증하지 않는다

| 추가 자료(일반 보고서 외) | 사용 가능 | 사용 불가/미확인 |
|---|---|---|
| US DOE/NLR Fleet DNA, https://www.nlr.gov/transportation/fleettest-fleet-dna | 상용차 운행 특성 및 duty-cycle 요약 | 특정 OEM의 도크·운전자 ID·정차별 화물·미배정 요청 연결 |
| NLR DriveCAT, https://www.nlr.gov/transportation/drive-cycle-tool | 공개 주행 사이클·거리·시간·정차 특성 | 주행 속도 0을 곧바로 투어 여유 또는 법정 휴게로 판정 |
| BTS Freight Analysis Framework, https://www.bts.gov/faf | 미국 권역 OD·상품 유형·운송수단별 추정 집계 | 개별 트레일러·운전자·요청의 시간창, 자동차 공급망 정차별 실행가능성 |
| Blauth 등(2024)의 TD-VRP 벤치마크, https://gitlab.com/muelleratorunibonnde/vrptdt-benchmark | 출발시각별 이동시간의 민감도 테스트 | TAKT의 실제 도크 대기/작지 닫힘 장부 전체 |

위 공개 문서의 설명을 열어 확인했다. 바이너리/CSV 실파일 내려받기와 실행은 not found. 이 데이터들을 서로 조인해 실제 동일 차량의 운행·화물 이벤트를 복원할 수 있다는 근거도 not found. 합성 보정은 가능하지만 실제 미관측 대기·가용창에 대한 ground truth로 사용할 수 없다.

### 5.3 기존 truck-window trace 설계에 추가할 실패 관측값

기존 보고서 §5.2의 tractors/trailers/driver_events/loads/stops/windows/candidates/fragmentation/realized 테이블을 유지하고 다음 계측만 추가한다. 모두 설계 제안이다.

| 테이블 또는 필드 | 추가 내용 | 잡아야 하는 잘못 |
|---|---|---|
| visibility_log | event_id, release_tick, known_at_tick, source_kind, forecast_version, seed, 외부 입력 해시 | 미래 요청 누설, 정책마다 입력 변경 |
| feasibility_certificate | 후보 경로 ID, stop_seq, before/after physical state hash, 운전자 상태 전이, 검증기 버전, reject mask, unknown reason | 후보 누락을 물리 불가능으로 처리, 하역 후 불가능 놓침 |
| window_conflict | request_id와 tractor/driver/trailer/dock/stock 자원별 점유 interval, 후속 요구 위치 | 한 요청·차량·도크의 중복 예약 |
| oracle_result | exact/timeout, V_L,V_U, incumbent route IDs, 독립 정답 상태 해시, 검증 시간 | 잘못된 F 정답, solver 시간초과를 실패로 집계 |
| tie_audit | 기존 S_0 raw/quantized, 후보 집합 hash, 기준 선택 ID, F 선택 ID, ΔU, ΔA, ΔF, ΔV bounds, fallback | 동점 확대나 현재 요청 변경에 따른 효과 혼입 |
| demand_audit | 요청 유형·시간대·지역 빈도, p/q 버전, 훈련/검증 구분, TV 민감도 | 분포 변화로 순위 반전 |
| end_audit | due cohort, 종료 미완료, stop/late 비용별 이벤트 ID, 요청/작지 ID 연결 | F 감소를 OTIF 증가로 오해, 종료 장부 편향 |

검증은 정차별 actual state를 재검사하고, 이전 계획상의 예상 state와 혼동하지 않는다. 진행 중인 투어에서 추가 삽입을 평가할 경우 전체 suffix와 기존 약속도 검사한다. 고객/운전자 신원 등 공개할 수 없는 정보는 일관된 익명 ID로 대체하고 실제 차원·시각·제약 정의를 남긴다. GPU 데이터와 비슷한 스키마 형태는 참고일 뿐 동일 분포라는 가정은 없다.

## 6. 정책의 반증 실험 — 이기는 사례보다 지는 사례를 먼저 통과

### 6.1 통제 합성판과 기대 정답

모든 수치 및 경우는 위 수식으로 유도한 합성 회귀 시험 명세이며 실제 TAKT 실행 결과가 아니다. 원 GPU 도착 순서 근거: https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf ; 시간의존 검증: https://doi.org/10.1016/j.disopt.2024.100848 ; 기존 제약 정의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md

| 시험 ID | 통제 | 실패 기준 |
|---|---|---|
| K01 | §3.2, 두 행동 후 U=180분, 같은 점수/거리/점유/현재 요청 | ΔF −40이 −20보다 낮으나 V 2<3. F 단독 배차 반증 |
| K02 | §3.3, 같은 U=120분/F=60분 | V가 1과 2. F 스칼라로 공동 가능성을 식별하지 못함 |
| K03 | §3.4, ΔU 다름 | 더 많은 시간 소비로 F 감소, 실제 서비스 악화 |
| K04 | 같은 길이와 이진 적합, 다른 출발 여유 | 창의 단일 가능한 시작점과 다수 시작점을 동일 취급 |
| K05 | 후보 완전성만 교란, 물리 상태 고정 | F가 탐색 한도에 따라 움직임. unknown을 infeasible로 간주하면 실패 |
| K06 | p/q 역전, 동일 차량·용량·요청 유형 | F 순위가 뒤집힘. 학습 분포 고정 사용의 반증 |
| K07 | 동질 차량/요청, 모든 선택의 V와 실현 서비스 동일 | 무효 또는 동점 없음. 추가 비용이 있으면 정책 가치 없음 |
| K08 | 원래 유휴시간 합 동일, 서로 다른 법정 휴식 이력/자산 연결 상태 | 각 정차에서 불법/불가능인 후보를 하나라도 채택하면 즉시 실패 |
| K09 | 시작과 종료 총 적재량 동일, 중간 집하 후 과적 또는 하역 후 축중 위반 | 초기·최종만 검사해 통과하면 실패 |
| K10 | 공동 도크/물량 경쟁만 변경 | 단독 I 같고 V 다름. 충돌 누락 |
| K11 | 두 미래의 결정 전 prefix 동일 | 결정 t에서 미래 release를 읽으면 정보 누설 |
| K12 | 임의 동일 활용률, 조립에 필요한 보완부품 부족 | F와 납품이 개선되어도 OTIF/정지비용 무효 또는 악화 |
| K13 | 같은 총 수요 및 차수, 요청의 도착 순서만 다른 합성 시나리오 | 원래/오름/내림/공장별 집중 순서에서 비교군 순위 변화 기록 |
| K14 | 같은 투어와 자유창, 실제 이동시간 교란(양팔 동일) | 계획상의 창을 실제로 적합하다고 확정한 거짓 양성 |
| K15 | 판 종료 직전 이미 지각된 미완료 작지 | 장부상 지각비용 0을 실제 배송 성공으로 오판 |
| K16 | 후보 점수에 실제 동점 없음 | 변화 0을 정책 무효의 유의한 증거로 과장하지 않음 |

K01–K06은 스칼라의 구조적 반례다. K01을 못 통과하면 “모든 경우에 F 최소” 정책은 금지하되 F를 기술적 진단으로 남길 수 있다. 그 밖의 실험을 통과해도 구조적 보장은 얻지 못한다. 실제 판에서 결함의 발생 빈도와 경제적 영향을 검증해야 한다.

### 6.2 독립 오라클: F 자체를 정답으로 쓰지 않는다

현재 M의 고유 요청 m에 가치 u_m≥0(1차=1건당 1), 실행 가능 완결 duty 후보 r∈R, x_r∈{0,1}, a_mr∈{0,1}(요청 포함), b_kr∈{0,1}(자원·틱 k 사용), C_k=해당 자원의 허용 동시 사용 수:

$$
V(s)=\max_x\sum_{r\in R}\sum_m u_m a_{mr}x_r,\quad
\sum_r a_{mr}x_r\le1,\quad\sum_r b_{kr}x_r\le C_k .
$$

견인차·운전자·트레일러는 동일 자산 동일 틱에 1, 도크는 설정에 따른 슬롯 수. 화물·재고의 수량 자원은 b_kr 대신 실제 차원별 소모량을 사용한다. 위치 연결, 픽업 선후, 운전자 상태, 적재 상태가 일관된 전체 duty를 열거하거나 상태 연결 제약을 추가한다. 후보 간 비중첩만으로 연결 가능하다고 가정하지 않는다. V 단위는 가중 완료 가능 건수. 전체 요청을 100% 아는 정답도 실제 정책에는 전달하지 않는다.

해를 정확히 구할 수 없으면 V_L≤V≤V_U. 동일 조건의 후보 행동 a,b에 대해 V_L(b)>V_U(a)이고 F(a)<F(b)이면 순위 역전이 확증된다. 풀링 완화 V_pool의 정의도 고정한다. 위치만 완화한 값과 모든 제약을 완화한 값을 섞지 않는다. 이 오라클은 본 보고서의 진단 도구이지 일상 배차 시간 예산 내 동작한다는 증거가 아니다. 모델 근거: 기존 보고서 §4.3 ; Ann-Kathrin Rothenbächer, Michael Drexl, Stefan Irnich, 2018, Transportation Science 52(5), https://doi.org/10.1287/trsc.2017.0765

예측 검증: 현재 공개 요청으로 F를 계산하는 경우 독립 exact solver를 통해 검증한다. 미래 서비스를 예측하는 시험에서는 cutoff 이후의 홀드아웃 요청으로 실제 가능한 서비스를 검증한다. 예측 타깃은 (i) 요청 m별 가능한 경로 존재, (ii) 전체 V, (iii) 실제 서비스. 각기 분모를 분리한다. U/거리/점유시간/packing만 사용한 모델과 여기에 F를 추가한 모델을 동일 학습·검증 구분으로 비교한다. AUROC/PR-AUC/순위 지표를 사용하더라도 V의 직접 예측 오차와 비교 후보의 순위 역전률을 함께 기록한다.

$$
R_{\rm inv}=\frac{\#\{(a,b):F_a<F_b,\ V_a<V_b\}}
{\#\{(a,b):F_a\ne F_b,\ V_a\ne V_b,\ \text{oracle 판정 가능}\}}.
$$

순서 있는 쌍을 F가 낮은 방향으로 하나씩 세도록 분자·분모 모두 동일 convention을 적용한다(구체적으로 F_a<F_b인 비교만 분모에 포함). R_inv는 무차원, 분모 0이면 NA. V 구간이 겹치면 unknown으로 별도 보고. 같은 시드 안의 여러 결정은 독립 표본이 아니므로 판/시드별 집계를 먼저 한다. F의 예측 이득이 R_inv와 함께 나쁜 꼬리를 만든다면 평균 개선만으로 승인하지 않는다.

### 6.3 짝지은 배차 비교

| 팔 | 변경 | 격리할 질문 |
|---|---|---|
| A0 | 기존 후보 생성, S_0, 필터, tie-break | 기준판 |
| A1 | A0 + 순수 관측 로그 | 계측이 이벤트/장부를 바꾸는가 |
| B | A0와 완전히 같은 S_0, 동일 요청 서비스의 기존 진정한 동점에서만 min ΔF | F의 추가 가치 |
| C_distance | 같은 동점 집합에서 min Δdistance [km] | 거리만으로 충분한가 |
| C_time | 같은 동점 집합에서 min Δoccupied [견인차·틱] | 시간만으로 충분한가 |
| C_pack | 같은 동점 집합에서 min Σ_r β_r(C_h^r−Q_h^r)/C_h^r, β≥0, Σβ=1 | 기존 정규화 패킹만으로 충분한가 |
| C_coverage | 같은 동점 집합에서 max 고유 요청 적합 수 | F의 길이 가중이 추가 이점인가 |
| O | exact V 또는 V bounds, 독립 오프라인 진단 | F와 공동 가능성의 모순 검증 |

거리·시간·패킹 식은 제안 비교 점수이지 기존 비용 장부 교체가 아니다. C_pack은 C_h^r>0인 정의된 차원만 사용하고 다른 팔도 동일 후보를 검증한다. 실행 가능한 후보와 기존 S_0 최고점의 원래 동등성 규칙을 모든 팔에 공유한다. 잔여 M과 H는 모든 행동에서 고정, 현재 후보의 요청은 공통 제외. F나 독립 검증이 unknown이거나 계산 예산을 초과하면 원래 tie-break로 복귀하고 그 횟수를 센다. epsilon 확대나 가중치 λ 도입은 별도 대안 실험이며 이 비교에 섞지 않는다.

공통난수는 같은 seed 숫자만으로 보장되지 않는다. 외부 demand/event ID별 난수 스트림을 맞추고, 정책 때문에 발생하는 내생 도크 대기·재고·공정 반응은 원래 엔진대로 달라져야 한다. Paul Glasserman, David D. Yao (1992), *Some Guidelines and Guarantees for Common Random Numbers*, Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 이 논문의 CRN 논리는 상속하며, 정책의 내생 경로를 같게 고정할 근거로 쓰지 않는다.

추가 보고: 전체 결정 수 N_dec, 기존 true tie 수 N_tie, 실제 A/B 선택 변화 N_switch, oracle 판정 가능 N_known, timeout 수 N_to. exposure=N_tie/N_dec, switch=N_switch/N_tie, oracle coverage=N_known/N_tie (분모 0이면 NA). B가 실제 선택을 바꾸지 않은 판을 제외해서 주 결과를 만들지 않는다. 전체 paired intention-to-treat 효과가 1차이고, 노출/변경 집단 결과는 진단이다. 비용·OTIF 개선 없이 계산시간만 증가하는 경우도 별도 실패 형태다.

### 6.4 분포 이동과 horizon이 선택을 유도하지 않게 한다

실제 판에서 관찰된 수요의 시간대별·품목별·지역별 층과 혼잡도에 따라 결과를 나눠 보되 외부 수요는 변경하지 않는다. 동일 정격 차량이 상태상 이질적인 경우와 정말 교환 가능한 경우를 구분한다. K13은 별도의 순서 스트레스 시험으로 동일 요청 목록·개별 요구량·외생 정보 cutoff에 맞춰 release/due를 일관되게 생성하고, 각 시나리오의 두 팔에 같은 입력을 준다. 원래 판의 역사 재생으로 오인하지 않는다.

H를 1개의 사후 최적값으로 고르지 않는다. 복수 H는 파일럿에서 등록하고 봉인 평가 전에 고정한다. T=min(t+H,T_run)의 종료 경계 때문에 늦게 시작하는 창은 자동으로 잘릴 수 있으므로, 끝까지 충분히 남은 상태와 경계 구간을 별도로 기록한다. 기존 판 종료 후 실제 배송을 가상으로 성공 처리하지 않는다. 명시적으로 horizon 연장 실험을 할 경우 양팔 모두 연장하고 원래 유한 기간 결과와 구분한다. 실제 최적 H, 최적 분포 smoothing, 안전한 시간 예산: not found.

## 7. 같은 장부에서 서비스 개선을 판정하는 방법

기존 사용자 요구 및 내부 요약이 원천이며 해당 원장의 공개 URL: not found. 원래 구현의 경계와 비용 항목을 양팔 그대로 유지한다. F가 낮아져도 비용으로 환산해서 새 항목을 더하지 않는다.

$$
C_{\rm stop}=\sum_{p,t<T_{\rm run}}c_p^{stop}I_p(t),
\quad C_{\rm late}=\sum_{i:\mathrm{closed\ in\ run}}r_iq_i\max(0,c_i-d_i).
$$

p는 공장, I_p(t)는 기존 정지비용 발생 표시, c_p^{stop} [비용/틱], i는 작지, r_i [비용/(수량·틱)], q_i 수량, c_i 닫힌 틱, d_i 납기 틱. C_total=C_stop+C_late+기존 임금·연료·감가·재고 보유·기타 비용. 
$$
D=\{i:\text{납기가 판 내부}\},\quad OTIF=\frac{\#\{i\in D:\mathrm{closed}_i,\ c_i\le d_i\}}{|D|}.
$$

분모 |D|=0이면 NA, 종료 틱 경계는 기존 엔진 convention 그대로. OTIF의 분모는 트럭 배송 요청 건수가 아니다. 물류 서비스는 완료 고유 배송건수, 품목별 수량, 약속 충족 등 별도 계측.

유한 종료 왜곡의 합성 예: 같은 수량 1·지각률 1·납기 10·종료 20틱, A는 종료까지 열려 있어 지각비용 0, B는 15틱에 닫혀 지각비용 5. B가 더 많은 서비스 완료를 했으나 지각비용만 보면 악화다. 실제 전체 비용을 의미하지 않는다. 아래 진단을 모든 팔에 동일하게 저장한다.

$$
B_{\rm end}=\sum_{i\in D}\mathbf1[\neg\mathrm{closed}_i],\qquad
L_{\rm open}=\sum_{i:\neg\mathrm{closed}_i} q_i\max(0,T_{\rm run}-d_i).
$$

B_end [건], L_open [수량·틱]은 추가 비용이 아니라 보조 지표다. 원래 장부를 바꾸는 terminal penalty는 별도 연구 대상이다.

내부 요약의 빈 복귀 제거 실험은 29대, 15 seed pairs에서 OTIF +3.06%p, 비용 +3.27% (비용 구간 −2.31~+8.82%), 도크 대기 약 1.7배로 적혀 있다(미승인 내부 측정, 외부 URL 및 독립 검증 not found). 파편화 실험 결과가 아니며 이 숫자를 FGD의 효과라고 쓰지 않는다. 다만 공차 이동 감소가 곧 경제성 개선임을 보장하지 않는 실제 프로젝트 내 점검 단서로서만 사용한다.

### 7.1 반증·보류·승인 규칙

짝차이 D_i=Y_Bi−Y_Ai, seed pair i=1,…,n. 서비스/OTIF는 높을수록 좋고 비용은 상대차 D_i^C=(C_Bi−C_Ai)/C_Ai(C_Ai>0). 평균과 t 기반 신뢰구간은

$$
\bar D=n^{-1}\sum_iD_i,\quad
s_D^2=(n-1)^{-1}\sum_i(D_i-\bar D)^2,\quad
CI_{95}=\bar D\pm t_{n-1,0.975}\frac{s_D}{\sqrt n}.
$$

독립 짝, 평균 추론에 적절한 분포 가정. 짝차이가 비정규적이면 전체 seed pair를 단위로 한 bootstrap 등 민감도 분석. 여러 이벤트를 독립 표본처럼 늘리지 않는다. 파일럿과 홀드아웃 시드는 분리하고 판정 계약의 δ_min(최소 실질 서비스 이득), 비용 허용 마진, OTIF 기준, 검정력과 표본 수는 사전 등록한다. 15쌍은 프로젝트 내부 비교 사례와 맞춘 파일럿 출발점일 뿐 충분한 표본 수를 보장하지 않는다. 정확한 마진·검정력: 운영자 결정 전 not found.

| 결과 | 분류와 처리 |
|---|---|
| K01의 순위 역전 | 수학적으로 F의 보편적 공동 서비스 최적성 기각. 계측 자체는 남길 수 있음 |
| 동일 용량 및 독립 oracle에서 F 추가가 기준 지표보다 예측 개선 없음 또는 역전 | 검증 정밀도가 충분하면 서비스 예측용 정책 후보 기각 |
| 양팔 동점 노출 충분, 창 보존/낮은 F는 관측, 그러나 실현 서비스 개선 CI 상한≤δ_min | 실용적인 정책 효과 가설 기각 |
| 서비스 악화가 정밀하게 관측, 새 법적·물리 위반, 기존 판정 계약 위반 | 채택 금지 |
| CI가 넓음, 동점 없음, unknown 과다 | 불충분/무노출/계측 결함. 무효 증거와 구분 |
| B가 A보다 개선이나 거리/시간/packing보다 추가 이득 없음 | F의 고유 가치 입증 실패. 단순 정책 우선 검토 |
| 서비스와 OTIF 개선, 기존 장부 기준 만족, 위반/새 차단 작지 없음, 추가 계산 부담 허용 | 해당 판·조건의 제한적 정책 후보. 일반화는 별도 판의 홀드아웃 결과 필요 |

새로운 legal/physical violation 0은 정확한 원장과 독립 정차 검사로 확인한다. 원래 법규가 불완전한 경우 양팔 동결 실험과 별도의 안전성 정정 작업을 분리한다. 명확한 K01처럼 반례를 수학적으로 확인했다고 해서 실제 빈도를 측정한 것으로 표기하지 않는다. A/B 정책 실행 결과: not found.

## 8. 문헌의 신뢰도와 미확인 범위

| 등급 | 자료 및 확인 범위 | 본 질문에 사용할 수 있는 결론 |
|---|---|---|
| A: 직접 출판/평가 | Weng 등 2023, USENIX ATC, 공식 PDF 그림·§6–7·배지 | 특정 GPU 에뮬레이션 효과와 원 논문 한계 |
| A: 별도 물류 출판 | Blauth 등 2024, Discrete Optimization, 공개 저자 원고 Table 4 및 출판 서지 | 고정 이동시간의 위반/과보수화 반례 |
| A: 별도 이론 문제 | Christman 등 2017, ATMOS, 공식 초록 | 불완전 미래 정보의 온라인 모형 하한, 해당 가정에 한정 |
| A: 별도 정책 비교 | Akkerman 등 2025, C&IE 및 Ghiani 등 2022, COR, 초록/서지 | 문제 설정 민감성 및 계산 부담의 간접 근거 |
| B: 기관·제조사 기술문서 | NVIDIA GPU Operator, Alibaba README, HKUST artifact, NLR/BTS | 자원 정의·파일·공개 데이터 범위와 한계 |
| C: 탐색적 직접 반대 증거 | Ramesh 등 2026 Stanford 수업 보고서, §VI-E/Table II | 도착순서·비교군 민감도; 추가 재현 필요 |
| D: 자체 유도 | K01–K16, TV 경계, V 충돌, 상호작용, 기존 장부 예 | 주어진 수식·가정 내 반례와 검증 요구; 실측 근거 아님 |

원자료 접근 제한: USENIX PDF 페이지 그림은 직접 확인했다. Stanford PDF와 arXiv 공개 원고는 추출된 원문 텍스트/표를 읽었으나 웹의 페이지 이미지 호출은 cache miss였다. 두 Elsevier DOI/출판사 재열기에는 일부 403이 있어 공개 원고나 공식 검색 색인·기관 자료로 대체했다. Stanford 저자의 원시 실험 로그, 독립 확인 가능한 commit SHA, 실제 운영 GPU/트럭의 해당 실험 실행: not found. 자료를 자체 재현한 것으로 표현하지 않는다.

검색 범위: GPU FGD replication/fragmentation scheduling limits/arrival order, online dial-a-ride competitive ratio, anticipatory dynamic VRP policy comparison, time-dependent travel time benchmark violations, NVIDIA time-slicing limitations, NLR commercial drive cycle 및 BTS FAF. 문헌의 모든 가능한 실패를 망라했다고 주장하지 않는다. 특정 OEM에서의 음성/영(null) 결과, 정차별 법정 시간과 축하중을 포함한 실제 동일 차량 trace, 파편화 tie-break의 실제 paired 효과, 허용 계산시간·최적 가중치, 다른 국가 판에서의 검증: 모두 not found.

이번 문서는 기존 연구 결과를 없애자는 것이 아니다. “활용률이 놓치는 잔여 경계가 존재한다”와 “그 경계를 측정한 단일 F가 좋은 정책이다” 사이에 검증해야 할 인과 단계가 있음을 보였다. 특히 K01의 반례는 단일 요청의 적합성 가중치가 공동 요청 완료 수를 보존하지 않음을 분명히 보여준다. 결론은 **F를 진단용으로 우선 계측하고, 공동 실행가능성·실현 서비스와 일치하는 조건을 독립 검증할 때까지 정책 채택을 보류**하는 것이다.

## 9. 최종 권고 — 반대 증거가 우리 경우에 바꾸는 것과 출처

| 우리 사례에서 바꿀 것 | 근거 / 확실성 | 출처 URL |
|---|---|---|
| GPU 개선율을 차량/OTIF/원장 개선율로 환산 금지; 단조 inflation과 동적 replay 분리 | 원 연구의 실제 실험 분모, 재현 범위 | https://www.usenix.org/system/files/atc23-weng.pdf ; https://www.usenix.org/conference/atc23/call-for-artifacts |
| 도착 순서와 BestFit 등 단순 비교군을 필수 시험에 포함, 균일 상태의 무효 결과도 등록 | 후속 탐색 보고서 Table II, §V–VII; 학술적 확정 아님 | https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf |
| K01/K02 같은 동일 용량 역전 반례를 필수 회귀시험으로 등록; 독립 V 및 원인별 계측 | 기존 F에 대한 직접 수학적 반례, 본 보고서 §3 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md ; https://www.usenix.org/system/files/atc23-weng.pdf |
| 출발시각별 실제 이동/정차 후 적재·운전자 상태·연결 재검사, 불확실하면 unknown | 시간의존 VRP의 위반 사례와 물류 제약 문헌 | https://doi.org/10.1016/j.disopt.2024.100848 ; https://arxiv.org/pdf/2205.00889 ; https://doi.org/10.1287/trsc.1070.0226 ; https://link.springer.com/article/10.1007/s00291-021-00645-w ; https://doi.org/10.1287/trsc.1110.0400 |
| 수요 cutoff, p/q 민감도 및 미래 정보 누설 검사를 별도로 실시 | 온라인 하한의 제한적 교훈, 도착 순서 실험, 자체 TV 유도 | https://doi.org/10.4230/OASIcs.ATMOS.2017.1 ; https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf |
| GPU/트럭 자원의 물리적 단위를 구분하고 공개 trace의 누락을 합성 정답으로 명시 | 제조사 공유 문서, 공개 데이터 범위 | https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/24.9/gpu-sharing.html ; https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md ; https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://www.bts.gov/faf |
| 같은 S_0의 true tie에서만 paired A/B, 노출·fallback·계산 부담 및 단순 대안 대비 평가 | CRN의 조건, 동적 VRP 정책 민감성 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1016/j.cie.2024.110747 ; https://doi.org/10.1016/j.cor.2022.105943 |
| 기존 장부/법규/수요를 보존하고 실제 배송·OTIF·종료 미완료로 반증. 실질 개선 부재가 정밀하게 입증되면 정책 기각 | 사용자 계약/내부 요약(공개 URL not found), 기존 일반 보고서 및 본 보고서 유도 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://doi.org/10.1287/mnsc.38.6.884 |
