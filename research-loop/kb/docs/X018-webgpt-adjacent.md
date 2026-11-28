---
id: X018-webgpt-adjacent
question_id: X018
domain: dispatch-loading
source: webgpt-adjacent
title: 최악 지연 보장과 서비스 곡선
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #18 — 경험적으로 정한 최대대기 규칙이 아니라 보장 가능한 최소 운송 서비스와 불가능한 조건을 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X018 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X018 추가 연구보고서 — 실시간 자원 예약, 강건 경로 최적화, 안전 필터와 결정론적 운송 보증

작성일: 2026-11-28 (KST). 조사 방식: 일반 채팅의 웹 검색, 학술 출판사·저자 공개본·IETF RFC·공개 소프트웨어 문서 확인, 수학적 재유도, 독립 Python 전수 검증. Deep Research 미사용.

## 0. 결론: 최대 대기 규칙을 삭제하는 것보다, 예약이 지켜지는지를 판정하는 별도의 인증층이 먼저다

**판정: 조건부 연구 채택. 현행 최대 대기 가드의 완전 대체는 아직 기각.** 앞선 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md (master에서 읽은 blob SHA b98d04e4ed309c24c8108cf865671544b67475e3)는 기본 DNC, 트럭 자원 모델, 기존 장부, 단순 주기 기회 및 비FIFO 반례를 이미 다뤘다. 이번에는 그 결과를 반복하지 않고 이웃 분야에서 가져올 수 있는 *추가적인 설계 선택*에 집중한다.

| 이웃 분야 | 이번에 추가되는 핵심 | 그대로 가져오면 안 되는 것 |
|---|---|---|
| 임베디드 실시간 시스템(RTC, RTA) | 주기 예약의 공급 하한과 이벤트형 수요 분리, 비선점 차단의 명시적 처리 | CPU 실행시간의 선점·분할 가능성을 화물 완료량에 대입 |
| 산업 이더넷 DetNet/TSN | 신규 흐름을 넣을 때 기존 보증까지 다시 확인, 스케줄과 보증의 분리 | 고정 경로·정해진 링크 속도·패킷 복제를 물류에 무조건 가정 |
| 운송·OR 강건 최적화 | 공통 고장 예산, 시간창 및 자원 동시성 제약에서 예약 증명 생성 | 최적화의 비용·평균 지연 목표를 하드 지연 보증과 혼동 |
| 로봇·제어 | 기존 정책이 낸 행동을 검증하고 필요시 안전한 실행 가능 대안으로 교체 | 한 번 유효했던 상태나 유한 예측 경로를 무기한 유효하다고 가정 |
| 통계·ML | 분위수·분포 이동·확률적 위반률을 별도 진단 | 높은 적중률을 모든 미래 추적의 상한으로 해석 |
| 계산·검증 | 여러 계산기를 동일 계약으로 교차 점검하고 달력 위상을 보존 | 작은 추상판의 실행시간을 실제 엔진의 온라인 성능으로 간주 |

근거: Finn et al., 2022, IETF RFC 9320, https://www.rfc-editor.org/rfc/rfc9320.html ; Finzi & Craciunas, 2026, ECRTS, https://doi.org/10.4230/LIPIcs.ECRTS.2026.20 ; Soares et al., 2025, Networks, https://doi.org/10.1002/net.22287 ; Wabersich & Zeilinger, 2021, Automatica, https://doi.org/10.1016/j.automatica.2021.109597 ; Gibbs & Candès, 2024, JMLR, https://jmlr.org/papers/v25/22-1218.html ; Tsai et al., 2024, SoftwareX, https://doi.org/10.1016/j.softx.2024.101882 . 표의 오른쪽 두 열은 이 연구에서 도출한 전용 가능성과 제한이지, 각 논문이 TAKT에 관해 내린 결론이 아니다.

새로운 독립 시험 결과: 두 단계가 주기 예약을 사용하고 전체 경로에서 최대 한 번의 예약 누락을 허용하는 작은 판에서, 모든 허용 수요열 3,620개와 누락 시나리오 29개(총 104,980개 조합)를 전수 확인했다. FIFO 기준 단계별 독립 rate-latency 상한은 200분, 공통 누락 예산을 반영한 상한은 170분, 정수 계단 곡선으로는 140분, 알려진 달력 위상을 보존한 전수 검증에서의 정확한 최악값은 110분이었다. 가정한 설명용 SLA 120분에 앞선 세 보수적 상한은 불충분하나 마지막 검증은 유용하다. 동일 계약에 2단계 LIFO를 허용하면 실제 화물 최악 지연 170분, 해당 반례의 총량 가상 지연 70분으로 분리된다. 예산을 벗어난 장기 중단은 서비스 곡선 자체를 위반한다. 이 모든 숫자는 §7의 가상 판·코드에서 나온 결과이며 자동차 공장의 실측값이 아니다.

## 1. 조사 경계 및 증거 판정

1. 기존 일반 보고서의 URL 목록과 전체 구성을 확인했다. 새로운 주된 출처는 RFC 9320/9550, 2021 IWRR, 2022 재순서화, 2023 packet-level 지연, 2026 TT/ET 혼합 시스템, 2021/2024/2025 강건 VRP, 2021/2024 제어와 통계, 2023 Isospeed, 2024 Saihu, 2024 TSNKit 등이다. 사용자가 지정한 Le Boudec 교과서와 ECRTS 2026.6, Thomas–Le Boudec은 연결에 필요한 부분만 사용한다.
2. 증거 표기: **확립** = 정리 또는 공식 문서가 그 조건에서 지지하는 결과. **문헌 사례** = 논문·도구가 제시한 방법/실험(산업 전반의 보편적 실무 채택을 뜻하지 않음). **제한/반증** = 전제가 깨지거나 특정 모델에서 성립하지 않는다는 결과. **제안/유도** = 여기서 설계하거나 계산한 것. **not found** = 이번 조사에서 확인할 공개 근거 없음.
3. 프로젝트 제공 00-PROJECT-BRIEF.md(2026-11-28)의 수치와 장부는 내부 잠정 자료(공개 URL: not found). 30초/tick, Leipzig 24,780틱, 원래 차량·법적 제약·작지·정지/지각/차량/재고/기타 비용·OTIF 정의를 바꾸지 않는다. §7만 독립 합성 시험으로 10분 슬롯을 사용한다(20틱/슬롯).
4. 검색은 2021~2026 범위와 필요한 이전의 수학적 토대에 한정했다. 검색어는 real-time calculus periodic resource supply bound, DetNet bounded latency packet ordering, non-FIFO interleaved regulator, time-triggered sporadic tasks, robust vehicle routing synchronized tasks, predictive safety filter, adaptive conformal inference, network calculus tool interface 등이다. 2026 ECRTS.6/.20의 HTML 직접 요청은 cache miss였으며 출판사 공식 논문 페이지와 원문 검색 색인을 확인했다. Elsevier·Wiley의 일부 본문 직접 요청은 403; 아래에서는 그 경우 확인된 출판사 초록·공개 저자본 또는 원문 색인 범위만 근거로 쓴다. 원문을 확인하지 못한 수치·계수는 not found로 남겼다. 별도 소프트웨어 설치나 실제 TAKT 실행은 하지 않았다.
5. 사용자 제공 seed source 검증: https://leboudec.github.io/netcal/ 는 저자 무료 교과서 및 예제 안내 페이지; https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html 는 Pesotsky, Hermsen & Bondorf, 2026 ECRTS 논문(공식 레코드 https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECRTS.2026.6 ); https://arxiv.org/abs/2305.18036 는 Thomas & Le Boudec의 2023 preprint(2023 ITC, 확장 저널 2024 Performance Evaluation 166, 102443, https://doi.org/10.1016/j.peva.2024.102443 )로 확인했다.
6. 이 연구는 학술 전수 문헌고찰이 아니며, 조사일 이후 논문이나 접근 불가능한 유료 본문은 포함하지 않는다.

## 2. 실시간 시스템: 평균 가동률이 아니라 공급 계약부터 만든다

### 2.1 CPU 시간 예약과 물류 자원

**확립(해당 모델에 조건부).** Insik Shin, Insup Lee (2003), Periodic Resource Model for Compositional Real-Time Guarantees, IEEE RTSS, pp. 2–13, https://pure.kaist.ac.kr/en/publications/periodic-resource-model-for-compositional-real-time-guarantees/ ; 두 저자의 2008 ACM TECS 논문 Compositional Real-Time Scheduling, 7(3), Article 30, 저자 공개본 https://www.seas.upenn.edu/~lee/09cis480/papers/08April-ACM-TECS-ShinLee.pdf 은 각 주기 $\Pi$에 실행시간 $\Theta$를 제공하는 자원 모델의 schedulability 및 supply-bound function을 구성한다. 단순 이용률 $\Theta/\Pi$ 대신 임의 구간의 최소 자원량을 계산한다. 그 선형 하한은 다음과 같다(2008 식 (4)).

$$\mathrm{lsbf}(u)=\frac{\Theta}{\Pi}[u-2(\Pi-\Theta)]_+.$$

여기서 $u$는 구간 길이(분 또는 틱), $\Pi$는 예약 주기(같은 시간 단위), $\Theta$는 해당 주기마다 보장되는 실행시간(같은 단위), $[z]_+=\max(0,z)$이다. 단위는 실행 가능한 자원-시간이다. 이는 특정 주기 자원 모델의 하한이며 완료된 팔레트 수의 하한이 아니다.

실시간 CPU의 sporadic task $j$에 최소 도착 간격 $P_j$, 상대 마감 $d_j$, 실행시간 상한 $p_j$가 주어진다면, 임의 길이 $u$에 release와 deadline이 모두 포함되는 작업량의 대표적인 demand-bound function(DBF)을 다음과 같이 얻는다(주어진 sporadic 규칙의 직접 계수 유도).

$$\mathrm{dbf}_j(u)=p_j\max\left(0,\left\lfloor\frac{u-d_j}{P_j}\right\rfloor+1\right).$$

모든 시간 기호는 동일한 시간 단위, 결과는 자원-시간. 공급 하한과 DBF를 비교하는 선점 가능한 단일 자원 EDF 분석의 맥락은 Shin & Lee (2003/2008) 위 출처. 물류의 비선점·다중 자원·이동 및 시간창에는 이 EDF 조건을 충분조건으로 적용하지 않는다. 물류에서는 오히려 특정 예약 집합이 정말 가능한지 보는 선행 필터로만 쓴다.

예를 들어 (가상 입력) 매 60분에 차량 작업시간 40분을 보장해도, 한 운송에 연속 45분이 필요하고 예약 사이에 차량을 계속 점유할 수 없다면 40분의 공급시간을 이어 붙여 인도 완료를 보장할 수 없다. 따라서 완료 기회 하한을 산출하기 전에 트랙터·트레일러·운전기사·도크가 **연속적으로, 동시에** 자격을 만족하는 시간창을 만들어야 한다. CPU 사례의 전이 한계이지 실제 운전 규정의 숫자가 아니다.

### 2.2 2026 최신: 시간 고정 작업(TT)과 이벤트 작업(ET)의 공존

**문헌 사례.** Anaïs Finzi, Silviu S. Craciunas (2026), Multi-Core Integration of Sporadic Events in Time-Triggered Systems, 38th ECRTS, LIPIcs 375, 20:1–20:23. https://doi.org/10.4230/LIPIcs.ECRTS.2026.20 ; 공식 초록 https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECRTS.2026.20 ; 원문 색인 https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.20/LIPIcs.ECRTS.2026.20.html . 저자들은 동종 멀티코어의 시간예약 작업과 이벤트 기반 작업을 함께 분석하고, affine interference envelope, burst limiting 및 least-laxity-first 기반 스케줄 생성으로 schedulability를 다룬다. RTA/RTC 분석과 스케줄 생성의 모듈 분리가 중요한 점이다. 원문 전체를 직접 열지 못했으므로 특정 실험의 계산시간·속도 향상 배율: not found.

**TAKT 전이 제안.** 기존 계획형 milk-run, 기사 교대, 정기 도크 예약을 TT로 보고, 결품 긴급 이송·경로 변경·차량 고장을 ET로 둔다. TT 예약의 실제 완료량과 ET가 차지할 수 있는 최대 추가 점유를 별개로 인증한다. TT 슬롯을 필요할 때 모두 ET에 넘긴 뒤 TT의 원래 하한을 계속 쓰면 인증이 깨진다. 동종 멀티코어의 서로 바꿔 쓸 수 있는 실행 자원과 달리 트랙터·기사·트레일러의 위치/연결/화물 호환성이 있으므로 동일성 가정은 자격 클래스 내부에서만 허용한다.

도착과 서비스 계약은 직전 시점에서 공개된 정보에 한정한다. 계획 단계: 확정 주문·허용 수요 burst 규칙, 교대·휴무·주기 운송 일정, 도크와 차량 자격, 공통 고장 예산. 배차 단계: 관측된 실제 위치·연결·적재 상태·작업의 비선점 잔여 상한·기사 휴식 상태·예약 변경. 실제 미래 고장·여행시간이나 시드 전체를 읽지 않는다. 고장 불확실성이 무제한이라면 해당 기간 양의 하한은 증명할 수 없다.

## 3. 통신 산업의 실제 보증 절차: 예약을 넣으면 기존 보증도 살아 있는가

### 3.1 IETF의 동적 흐름 승인과 비선점 서비스

**공식 문서.** N. Finn, J.-Y. Le Boudec, E. Mohammadpour, J. Zhang, B. Varga (2022), Deterministic Networking (DetNet) Bounded Latency, IETF RFC 9320 (Informational, 2022-11), https://www.rfc-editor.org/rfc/rfc9320.html . §3.1은 흐름의 요구·경로를 명확히 한 뒤 지연 및 자원 필요량을 계산하고 자원이 있을 때 약속한다. 동적 승인에서는 기존 흐름의 보증도 고려한다. §6의 큐잉 방식은 어떤 스케줄러를 선택했는지에 따라 보증이 달라진다는 사례다. 이 문서는 물류 표준도, 예약 프로토콜 자체의 명세도 아니다.

**전이 제안:** 새 긴급 운송을 추가할 때 그 화물의 비용 개선 여부뿐 아니라 모든 기존 인증의 잔여 자원이 충분한지 확인한다. 새 화물을 기존 가드보다 우선해도 기존 인증이 남아 있는 경우만 허용한다. 외부 주문을 거절하는 것이 아니라 해당 배차 후보의 자원 계약을 거절하는 것이다. 실제 법적 제약은 기존 모듈 및 유럽 판의 Regulation (EC) 561/2006의 해당 조항을 유지한다: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 미국 판의 해당 근거 https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations . 현행 법률 적용 여부, 예외의 상세 분석은 기존 보고서에 맡기며 이번에 법 조건을 완화하거나 새 법적 숫자를 채택하지 않는다.

비선점 작업에 대해 현재 진행 작업의 최악 잔여 점유 $B_i^{np}$[시간]를 명시한다. 단순한 주기 완료 기회에서 앞으로의 각 기회가 $B_i^{np}$ 이내로 밀린다는 것을 증명했다면, 기존 곡선 $\beta_i$에 시간 이동을 주는 보수 후보는 $\beta_i([u-B_i^{np}]_+)$다. 단, 작업 취소·재적재·경로 붕괴가 아닌 제한된 이동임을 증명해야 한다. 모든 운행 누락을 한 번의 잔여 시간으로 빼는 것은 부정확하다.

### 3.2 순환 배차의 작은 변경으로 큰 버스트를 줄일 수 있는가

**문헌 사례/조건부 정리.** Seyed Mohammadhossein Tabatabaee, Jean-Yves Le Boudec, Marc Boyer (2021), Interleaved Weighted Round-Robin: A Network Calculus Analysis, IEICE Transactions on Communications E104.B(12), 1479–1493, https://doi.org/10.1587/transcom.2021ITI0001 ; https://www.jstage.jst.go.jp/article/transcom/E104.B/12/E104.B_2021ITI0001/_article . WRR와 interleaved WRR의 차이는 가중치 자체뿐 아니라 연속 서비스의 배치 구조이며, 저자들은 strict service curve를 이용해 최악 지연을 분석한다. 실제 물류 주기별 효과 크기는 not found.

**제안(별도 비교 팔):** 두 클래스 U,V에게 한 주기 네 기회 중 3:1을 보장하는 경우, U,U,U,V와 U,V,U,U는 주기 위상에 따라 같은 비율이더라도 서비스 공백이 다르다. 여러 클래스/가중치가 있을 때 U,U,V,V와 U,V,U,V의 같은 2:2 기회에서, 원형 주기 한 슬롯당 한 인도라는 가정 아래 V의 최장 서비스 간격은 3 대 2 슬롯이다. 따라서 총 서비스율뿐 아니라 간격·연속 누락의 길이를 설계변수로 삼는다. 실제 합짐·이동거리·도크 셋업·차량 위치에 따라 교차 배정이 더 비쌀 수 있으므로 원래 장부에 따라 비교한다. 슬롯당 동일 서비스 시간/동일 화물 크기라는 가정을 실제 이질적인 화물에 그대로 쓰지 않는다.

### 3.3 2023 packet-level 개선: 팔레트 수와 톤·차량시간을 구분하라

**문헌 사례.** Ehsan Mohammadpour, Eleni Stai, Jean-Yves Le Boudec (2023), Improved Network-Calculus Nodal Delay-Bounds in Time-Sensitive Networks, IEEE/ACM Transactions on Networking 31(6), 2902–2917, https://doi.org/10.1109/TNET.2023.3275910 ; ETH 공식 저자·초록 https://www.research-collection.ethz.ch/entities/publication/73346154-7312-4dfe-a60d-42b84e747257 . 패킷 수 제한을 비트량 제한으로 환산하는 일반적 접근보다, 원래 packet-level arrival constraint를 직접 이용하여 더 좋은 노드 지연 상한을 얻는다는 결과다. 이 논문의 정량적 개선 비율을 화물에 전이할 수 있는 데이터는 not found.

**제안/유도:** 동일 흐름 f에 대해 세 곡선을 기록한다.

$$A_f^{U}(t)=\sum_{j:a_j\le t}q_j,\quad A_f^{kg}(t)=\sum_{j:a_j\le t}m_j,\quad A_f^{work}(t)=\sum_{j:a_j\le t}p_j.$$

$a_j$는 외부에서 화물 j가 운송 가능한 것으로 공개된 시간, $q_j$는 정규화된 호환 운송단위 U 수, $m_j$는 kg, $p_j$는 요구 자원-분 상한(가산성이 성립하는 경우만 사용). 각 $D$는 같은 지점·같은 단위로 완료된 누적량. 예를 들어 무게 하한만 만족하는 큰 단일 화물이 컨테이너 치수 때문에 실리지 못할 수 있다. $A^U$의 upper envelope와 $A^{kg}$의 envelope가 모두 성립해도 실제 조합 적재 가능성을 뜻하지 않는다. 패킷 수의 정밀한 처리라는 아이디어만 이전하고, 모든 화물이 교체 가능한 패킷이라는 가정을 이전하지 않는다.

## 4. OR 및 제어: 예약을 생성하고 실행 가능한 상태를 유지한다

### 4.1 강건 라우팅과 공통 불확실성 예산

2021~2025 관련 원전:

| 출처(저자/연도/발표처) | 실제 확인한 결과 | 적용 범위와 제한 |
|---|---|---|
| Yu Zhang, Zhenzhen Zhang, Andrew Lim, Melvyn Sim (2021), Robust Data-Driven Vehicle Routing with Time Windows, Operations Research 69(2), 469–485, https://doi.org/10.1287/opre.2020.2043 | Wasserstein ambiguity에서 지각 발생·크기를 함께 다루는 service fulfillment risk index, 비용 제약 하 경로 계산 및 out-of-sample 평가 | 확률/분포적 위험이지 모든 허용 화물의 하드 상한이 아니다 |
| Lukas Metz, Petra Mutzel, Tim Niemann, Lukas Schürmann, Sebastian Stiller, Andreas M. Tillmann (2024), Delay-resistant robust vehicle routing with heterogeneous time windows, Computers & Operations Research 164, 106553, https://doi.org/10.1016/j.cor.2024.106553 ; 원문 색인 https://www.sciencedirect.com/science/article/pii/S030505482400025X | 시간창·이동/서비스시간의 budget-polytope uncertainty, 열 생성/labeling. 출판사 본문 색인에서 최대 60 고객, 10일 계획 사례의 최적해 계산 보고 확인 | 이 범위가 온라인 계산시간이나 모든 사례의 보증 성능을 의미하지 않음. 원문 직접 접근 403, 정확한 실행시간 not found |
| Ricardo Soares, Sophie N. Parragh, Alexandra Marques (2025), The Robust Vehicle Routing Problem With Synchronization: Models and Branch-And-Cut Algorithms, Networks 86(3), 296–324, https://doi.org/10.1002/net.22287 ; https://onlinelibrary.wiley.com/doi/full/10.1002/net.22287 | 서로 다른 경로의 시간 동기화, 이동시간 불확실성을 함께 다루는 강건 모형·branch-and-cut; 보수성의 비용 상승 보고 | 구체적인 지연·비용 증가 범위 not found(출판사 초록/검색 색인 확인; 직접 열기 403) |

공통 예산의 의미를 독립적으로 유도한다. 경로 활동 h의 소요시간 $p_h=\bar p_h+\hat p_h z_h$[분], $0\le z_h\le1$이고 모든 활동을 통틀어 $\sum_h z_h\le\Gamma$라 가정한다. $\Gamma$는 무차원 허용 편차 예산이며, $\hat p_h$는 최대 추가 시간. 경로에 대한 합산 소요의 worst case:

$$\max_{z\in\mathcal U_\Gamma}\sum_h p_h
=\sum_h\bar p_h+\max_{0\le z_h\le1,\sum z_h\le\Gamma}\sum_h\hat p_h z_h.$$

$\hat p_h$를 큰 값부터 $\hat p_{(1)},\ldots,\hat p_{(n)}$로 정렬하고 $g=\lfloor\Gamma\rfloor$라 하면 마지막 항은 $\sum_{\ell=1}^g\hat p_{(\ell)}+(\Gamma-g)\hat p_{(g+1)}$이다(단 $0\le\Gamma\le n$, $g=n$일 때 끝항 0). 가장 큰 편차부터 예산을 배분하는 선형 문제의 직접 유도. 이런 budget 구조의 관련 문헌은 위 Metz et al. 2024. 독립 단계마다 동일 $\Gamma$를 허용한 뒤 최악을 더하면 실제 공동 예산보다 느슨하다. 반대로 상관된 도로 폐쇄나 공장 셧다운이 여러 활동을 동시에 끊으면 한 활동 누락만 가정한 예산은 위험하게 작다.

이 경로 소요 식은 그 경로의 *단순 합산 시간*에만 적용된다. 시간창 대기, 앞선 운송과의 동기화, 선후관계, 차량 정차, 기사 휴식 및 재귀적 경로 선택이 있는 경우 모든 허용 시나리오에서 재검증해야 한다. §7에서 공유 예산과 독립 예산의 차이를 DNC 실험으로 보인다.

### 4.2 비선점 자원 조합과 정차 후 검증

**실무 문서 사례.** Google OR-Tools Job Shop 공식 예제 https://developers.google.com/optimization/scheduling/job_shop 는 선후관계·자원 독점·비선점 작업을 일정 문제로 모델링한다. OR-Tools VRP 집배송 예제 https://developers.google.com/optimization/routing/pickup_delivery 는 집하와 인도의 차량 일치와 선후관계를 모델링한다. Google Route Optimization API 공식 ShipmentModel https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel 에서는 운송·차량·부하·방문 선후·휴식 제약의 입력을 구분한다. 이 문서들은 특정 차량 법규·축중·화물 접근성의 완전 검증을 보장하지 않는다. OR-Tools나 API를 실제 실행한 것은 아니다.

**본 연구 제안:** 활동 h(집하, 연결, 운송, 인도, 도크 점유, 회송)의 실행 여부 $x_h\in\{0,1\}$, 시작 $s_h$, 종료 $e_h$, 소요 $p_h$[분], 사용 자원 집합 $M_h$를 둔다.

$$e_h=s_h+p_h,\qquad s_v\ge e_u\quad (u\prec v).$$

$$\sum_{h:m\in M_h}x_h\,\mathbf1\{s_h\le t<e_h\}\le1\quad \forall m,t.$$

개별 용량 1인 자원 m은 트랙터, 트레일러, 기사, 한 도크 자리 등 하나의 ID다. 여러 병렬 도크는 각각 ID로 구분하거나 오른쪽을 인증된 동시 사용량으로 바꾼다. 유효한 예약 집합 $X$에서 화물 j의 상태를 집하 전→실림→운송/정차→인도 완료로 기록한다. 운송 중 적재 검사는 적재 질량/크기, 축중, 하차 접근성, 실제 자격/법적 제한, 연결을 모두 포함한다. 트랙터는 견인과 위치, 트레일러는 적재공간과 자체 하중, 화물은 실리는 질량 및 완료량을 담당한다. 분리한 자원 중 하나가 빠져도 해당 완료 기회는 미증명이다. 운행 전뿐 아니라 각 stop 이벤트 직후 전체 상태를 검사한다.

가상 테스트 케이스(실제 차종/법적 허용 하중 아님). 킹핀 x=0, 축군 x=8 m, 트레일러 공차 4 t가 x=4 m, 화물 두 개 각각 3 t가 x=1 m와 x=7 m에 있다고 가정한다. 수직 정역학의 모멘트 평형을 질량상당 반력(t)으로 표기하면 $f_{\rm axle}=\sum m_j x_j/8,\ f_{\rm pin}=\sum m_j-f_{\rm axle}$. 트랙터 자격 검사용 가상 최소 킹핀 반력을 3 t로 설정한다. 축하중 및 적재 검사의 관련 기존 근거 https://doi.org/10.1007/s00291-021-00645-w ; 실제 법문 https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014L0047 . 여기 수치와 결과는 정역학에서 직접 계산.

| 정차 후 | 공차 포함 트레일러 질량(t) | 트레일러 축 반력(t 상당) | 킹핀 반력(t 상당) | 가상 조건 |
|---|---:|---:|---:|---|
| 출발 시 두 화물 | 10 | 5 | 5 | 통과 |
| 앞 화물을 먼저 하차 | 7 | 4.625 | 2.375 | 불통과 |
| 뒤 화물을 먼저 하차 | 7 | 2.375 | 4.625 | 통과 |

총질량이 줄었다는 것만으로 다음 운행의 적재/견인 조건이 좋아지지는 않는다. 실제 트랙터 축 반력에는 트랙터 공차·휠베이스·킹핀 전달 위치도 계산해야 하며 위 모델은 그 계산을 생략했다. 지형·동역학·실제 허용수치: not found. 시간창이 앞 화물 우선 하차를 강제하면 해당 예약은 무효로 표시한다. 다른 트랙터 두 대가 있어도 같은 트레일러 한 대를 같은 시간에 끌 수는 없다. DNC는 이 제약을 생성하는 기계 모델이 아니라, 독립 검증을 통과한 기회에서만 하한을 구성한다.

### 4.3 안전 필터의 이식: 매번의 실행 가능성 + 다음 상태의 회복 가능성

**문헌 사례.** Kim Peter Wabersich, Melanie N. Zeilinger (2021), A predictive safety filter for learning-based control of constrained nonlinear dynamical systems, Automatica 129, 109597, https://doi.org/10.1016/j.automatica.2021.109597 ; 저자 preprint https://arxiv.org/abs/1812.05506 . 제어기의 입력을 예측 모형과 안전 조건으로 점검/변경하는 접근이다. 이 논문은 통계적 모형을 사용하는 확률적 보장도 포함하므로 결정론적 물류 안전 정리로 그대로 인용하지 않는다. Kai-Chieh Hsu, Haimin Hu, Jaime F. Fisac (2024), The Safety Filter: A Unified View of Safety-Critical Control in Autonomous Systems, Annual Review of Control, Robotics, and Autonomous Systems 7, 47–72, https://doi.org/10.1146/annurev-control-071723-102940 는 안전 필터 계열을 종합한다(권위 있는 리뷰, 원전의 대체 아님).

**TAKT 제안.** 현행 배차 정책을 $\pi_0(x)$, 상태 x의 물리/법적 후보 집합을 $U_{\rm phys}(x)$, 검증된 불확실성 집합 $\mathcal W(x)$, 다음 상태 $F(x,u,w)$라고 한다. 시간 단위는 틱. $K$는 기존 예약·유효한 운송 마감·자원 가능성을 유지할 수 있는 상태 집합으로 정의하고, 아래 조건을 모든 인정한 외란에 대해 확인할 수 있을 때만 CERTIFIED를 발행한다.

$$U_{\rm cert}(x)=\{u\in U_{\rm phys}(x):\ \forall w\in\mathcal W(x),\ F(x,u,w)\in K\}.$$

$$u^*=\arg\min_{u\in U_{\rm cert}(x)}J_{\rm existing}(x,u),$$

$J_{\rm existing}$은 비교 팔에서 명시한 기존 비용 기반 순위 또는 원래 제안에 대한 변경거리(하나를 사전 고정), 하드 서비스 계약과는 별개다. 선행·후행 상태를 모두 증명하는 정책이 있다면 집합 K의 불변성을 귀납으로 유지할 수 있다. 반면 유한 예측 창 끝에 차량이 회송 불능이거나 남은 작업의 증명이 없으면 재귀적 실행 가능성이 성립하지 않는다. 다음 stop, 새 주문, 고장, 교대, 예약 변경에서 재검증. 예비 실행 계획을 실제로 보존하지 않는 한 필터에 복구 능력이 있다고 부르지 않는다. $U_{\rm cert}$ 공집합이면 서비스 보증 불가를 표기하고 법을 지키는 현행 안전망/비상 절차를 사용한다. 최대 대기 가드가 보증을 대신한다는 주장은 하지 않는다.

## 5. 수학적 연결: 시간에 따라 달라지는 공급 하한과 공유 자원

### 5.1 최소한의 DNC 정의와 조건

확립된 기본 근거: Jean-Yves Le Boudec, Patrick Thiran (2001), Network Calculus, Springer LNCS 2050, https://leboudec.github.io/netcal/ ; https://leboudec.github.io/netcal/latex/netCalBook.pdf . Pesotsky, Hermsen, Bondorf (2026), ECRTS, https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 . 아래의 물류 해석은 제안이다.

시간 t는 한 번의 계산에서 분 또는 틱으로 통일. 동일 무손실 흐름의 $A(t)$=공개된 누적 수요, $D_i(t)$=단계 i에서 실제 완료된 누적 U, $D(t)=D_n(t)$, $A(0)=D_i(0)=0$. 초기 미처리는 별도 초기 도착으로 처리한다. 중간 처리량 단위가 변환되면 단위 변환을 증명하지 않은 직렬 합성은 금지한다.

$$A(t)-A(s)\le\alpha(t-s),\quad \alpha(0)=0,\quad \alpha(u)=b+ru\ (u>0).$$

$b$[U]는 버스트, $r$[U/분]은 지속 수요 상한. 서비스 곡선 $\beta_i$[U]는

$$(f\otimes g)(t)=\inf_{0\le s\le t}[f(s)+g(t-s)],\qquad D_i\ge D_{i-1}\otimes\beta_i,\ D_0=A.$$

엄격 서비스 곡선은 지속적으로 backlog가 있는 구간에서 $D_i(t)-D_i(s)\ge\beta_i(t-s)$를 요구한다. 일반 곡선보다 강한 계약이다. 그 구분을 기록한다. 모든 단계에서 개별 흐름에 대해 일반 곡선 이상을 증명하면 단조성·결합법칙으로

$$D\ge A\otimes\beta_{\rm path},\qquad\beta_{\rm path}=\beta_1\otimes\cdots\otimes\beta_n.$$

$\beta_i(u)=R_i[u-T_i]_+$, $R_i$[U/분], $T_i$[분]. 두 단계 합성에서 지연 $T_1+T_2$ 이전에는 0, 이후 남은 시간을 더 작은 rate가 있는 단계에 배치하면 최솟값이므로 $\beta_{\rm path}=\min_i R_i[u-\sum_i T_i]_+$.

$$B_{\max}=\sup_{u\ge0}(\alpha(u)-\beta_{\rm path}(u)),\quad d_{\max}=\sup_{u\ge0}\inf\{w\ge0:\alpha(u)\le\beta_{\rm path}(u+w)\}.$$

$B(t)=A(t)-D(t)$[U]의 상한이 첫 식, 두 번째는 총량 가상 지연[분]. $r\le R$에서 rate-latency이면 $B_{\max}=b+rT,\ d_{\max}=T+b/R$($R>0$). $r>R$이면 무한 지속 포락선의 일반 유한 상한이 없다. 한 유한 창에서만 도착이 종료되는 경우에는 별도 유한 상한을 계산할 수 있으나 무한 기간 보증은 아니다. 개별 화물 FIFO 해석의 전제는 §6.

### 5.2 시간 예약의 불확실성을 흡수하는 공급 모형

**본 연구 유도.** 각 슬롯 k에서 인증된 실제 인도 기회 $c_i(k,w)$[U/slot, 슬롯 내 총량 U]를 주어진 외란 w의 함수로 둔다. 총량이 아니라 완결된 작업 수를 측정하며 다음 슬롯부터 새 작업을 완료할 수 있도록 이벤트 순서를 고정한다. 계획 시점에 계산 가능한 $c_i$와 시나리오 집합 $\mathcal W$에 대하여

$$\beta_i(u)=\inf_{w\in\mathcal W}\min_{s:0\le s\le N-u}\sum_{k=s+2}^{s+u}c_i(k,w).$$

정수 슬롯, 빈 합 0, N은 계약 검증 종료 슬롯. 한 슬롯 경계에서 새 작업을 바로 완료하지 못하는 모델이므로 첫 슬롯은 보수적으로 제외한다. 이 정의는 §7의 work-conserving 완료 기회 모형에 맞춘 일반 서비스 곡선의 하한이다. 연속 미처리 조건을 따로 계측하면 strict 계약을 별도 검증할 수 있다. 슬롯 중 빈 큐로 날아간 기회를 나중에 소급 완료한 것으로 세지 않는다.

하한의 증명: 단일 큐에 대해

$$D_i(t)=\min(D_{i-1}(t-1),D_i(t-1)+c_i(t,w))\quad(t\ge1).$$

초기 0으로 반복 전개하면

$$D_i(t)=\min_{0\le s\le t}\{D_{i-1}(s)+S_i(s,t,w)\},\quad S_i(s,t,w)=\sum_{k=s+2}^{t}c_i(k,w).$$

$s=t$의 항은 $D_{i-1}(t)$로 단조성에 의해 최소값을 더 작게 만들지 않는다. 초기 0에서 전개하고 단계별 하한 $\beta_i(t-s)\le S_i(s,t,w)$를 대입하면 일반 min-plus 보증이 얻어진다. $S_i$는 시간에 따라 변하는 2변수 커널이다. 시각의 위상을 버린 하한보다 실제 사전 달력이 알려져 있을 때 더 정확한 검증이 가능하다.

공통 예산 예: 정상 곡선 $\beta_i^0$, 제한 누락 곡선 $\beta_i^1$에서 전체 두 단계의 누락이 최대 한 번이면

$$\beta_{\rm shared}(u)=\min\left\{(\beta_1^0\otimes\beta_2^0)(u),(\beta_1^1\otimes\beta_2^0)(u),(\beta_1^0\otimes\beta_2^1)(u)\right\}.$$

각 시나리오의 곡선이 보증된다면 그 최소도 보증된다(단조성). 각 단계가 독립적으로 누락을 겪는다고 가정한 $\beta_1^1\otimes\beta_2^1$은 더 보수적일 수 있다. 같은 고장 원인이 여러 인도 기회를 없앨 수 있다면 shared 모델의 전제를 위반한다. 공통 예산이 어느 시점부터 어느 시점까지 적용되는지, 해소된 후 리셋 조건은 무엇인지 사전 등록한다.

공유 자원에서 경쟁 흐름의 소모량을 동일 U로 표현할 수 있고 aggregate strict 서비스의 잔여 서비스 정리 조건이 만족되면, cross arrival bound $\alpha_x=b_x+r_x u$와 aggregate $\beta_C=C[u-T_C]_+$에서 보수적 잔여 곡선은 $\beta_f(u)=[\beta_C(u)-\alpha_x(u)]_+$이고 $C>r_x$일 때

$$R_f=C-r_x,\qquad T_f=(CT_C+b_x)/(C-r_x).$$

단위: C 및 r_x는 U/분, $T_C,T_f$는 분, $b_x$는 U. 근거 Le Boudec & Thiran(2001) 교과서 blind multiplexing, https://leboudec.github.io/netcal/latex/netCalBook.pdf . 구간 시작 경쟁 backlog가 존재하는 모델은 그 carry-in을 누락하지 말고 정리의 busy-period 조건을 확인하거나 별도 차감한다. 물류 트럭-분으로 표현한 경쟁 작업량을 U 완료량 곡선에서 직접 빼면 단위가 맞지 않는다. 같은 차량을 독립 서버 두 개에 동시에 예약하지 않는다. 두 흐름의 공통 기사·도크·자원 충돌, 유한 도크/재고 공간에 의한 blocking, feedback가 포함되면 각각의 하한을 재증명한다. 기존 장부와 별개의 계약이다.

양의 서비스율 없음/하드 보증 불가 조건: 무기한 합법적 운행 중단, 무제한 차량/도크 장애, 무제한 경쟁, 자격·적재의 미확인, 무한 미루기가 허용되는 배차, 순환적으로 다른 자원을 기다리는 상황. FIFO 자체도 임의 네트워크 안정성을 자동으로 뜻하지 않는다. Lotker, Patt-Shamir & Rosén (2004), New Stability Results for Adversarial Queuing, SIAM Journal on Computing, https://doi.org/10.1137/S0097539702413306 는 특정 적대적 큐 네트워크 모델에서 FIFO조차 주입률에 따라 불안정해지는 결과를 보였다(이번 기간 이전의 제한 사례). 해당 수치나 모델을 실제 트럭 네트워크에 적용하지 않는다.

## 6. 비FIFO 및 통계: 보증의 의미를 바꾸지 말아야 한다

### 6.1 최근의 음성 결과와 대응

Thomas & Le Boudec (2023, ITC; 2024, Performance Evaluation 166, 102443), https://arxiv.org/abs/2305.18036 ; https://doi.org/10.1016/j.peva.2024.102443 . FIFO 상류에서 성립하는 interleaved regulator의 조건을 깨면 무한 지연을 만들 수 있고, 동일 계약의 네 흐름 이상에서 가능한 서비스 곡선 장기율이 per-flow rate의 세 배 이하로 제한될 수 있다는 음성 결과를 확인했다. 이는 특정 regulator 구조의 정리이지 모든 비FIFO 트럭의 총량 서비스 곡선이 존재하지 않는다는 정리가 아니다.

이번 추가 문헌: Ehsan Mohammadpour, Jean-Yves Le Boudec (2022 저널 권호, 2021 online DOI), On Packet Reordering in Time-Sensitive Networks, IEEE/ACM Transactions on Networking 30(3), 1045–1057, https://doi.org/10.1109/TNET.2021.3129590 ; 저자 공개본 https://arxiv.org/abs/2008.03075 . 무손실의 경우와 손실 가능 경우를 구분해 재순서화 버퍼의 timeout/크기/지연과 reordering metrics를 분석한다. 이미 경로에서 개별 패킷 지연의 유효한 상한이 존재하는 무손실 조건에서 재순서화로 그 worst-case delay를 늘리지 않는 결과를 얻는다. 총량 지연을 개별 지연으로 바꾸는 마법은 아니다.

B. Varga (ed.), J. Farkas, S. Kehrer, T. Heer (2024), DetNet Packet Ordering Function, IETF RFC 9550(Informational), https://www.rfc-editor.org/rfc/rfc9550.html . 다중 경로에서 순서 변경이 발생하면 흐름별 sequence 및 유한 타이머를 사용해 순서를 관리한다. §4는 경로 지연 차이의 사전 상한 등 조건을 요구한다. 이미 지각한 패킷이나 신뢰성 자체를 해결하지는 않는다.

**전이 제안 및 유도:** 화물 j마다 공개 순위 j, 실제 인도 시각 c_j, 최초 공개 a_j를 보존하고, 수량 대신 동질 U 한 개의 순서를 검사하는 경우

$$K_j(t)=\#\{l>j:\ c_l\le t,\ c_j>t\},$$

즉 해당 화물이 미완료일 때 먼저 인도된 후속 화물 수(개수 또는 U; 복수 U라면 명시한 수량 합)와

$$\mathrm{prefix}(t)=\max\{n:\forall j\le n,\ c_j\le t\}$$

를 기록한다. 누적 D가 큰데 prefix가 작다면 순서 추월이 문제일 수 있다. 이는 위 재순서화 문헌에 영감을 받은 별도 지표다. 한 큐에서 태그 화물 도착 당시 자신 포함 앞선 작업량 $n_j$[U], 앞으로 추월할 수 있는 최대량 $K$[U]를 정책이 제한하고 큐가 해당 화물이 남아 있는 동안 strict 서비스 $\beta_i^{strict}$를 제공한다면

$$w_{j,i}\le\inf\{u:\beta_i^{strict}(u)\ge n_j+K\}.$$

단위 시간. 이유: $n_j+K$의 완료가 있었는데도 j가 남으면 앞선 작업량 및 허용 추월량을 초과한다. 동률 순서, 시작 시각 경계, 해당 큐의 backlog와 비선점 조건을 포함한다. 각 단계의 별도 상한은 더할 수 있으나 일반 aggregate 경로 곡선을 strict로 간주하지 않는다. 자격이 다른 화물의 추월을 금지하면 합짐 경제성이나 실제 하차 접근성에 충돌할 수 있으므로 별도 팔에서 검증한다. 화물을 창고에 의도적으로 보류하여 prefix만 맞추면 실제 가용 인도량/비용이 바뀌므로 금지한다.

### 6.2 확률적 차량 예측과 결정론적 계약의 명확한 분리

Isaac Gibbs, Emmanuel J. Candès (2021), Adaptive Conformal Inference Under Distribution Shift, NeurIPS 34, https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; 같은 저자 (2024), Conformal Inference for Online Prediction with Arbitrary Distribution Shifts, JMLR 25(162), 1–36, https://jmlr.org/papers/v25/22-1218.html . 시변 분포에서 예측 구간의 장기적 적중률 및 지역적 적응을 다루는 연구이며, 100% 시나리오별 시간 보증은 아니다. Konrad Retzlaff, Filip Schlembach, Dennis Bams, Philippe Dreesen (2025), Testing Marginal and Conditional Coverage in Conformal Prediction for Non-Stationary Time Series via Value-at-Risk Backtesting, COPA, PMLR 266, 725–747, https://proceedings.mlr.press/v266/retzlaff25a.html 은 시간 의존·분포 변화 하에서 coverage 평가를 검정 문제로 다룬다.

본 연구 제안 metric: $N$개의 검증 창에서 실제 수요/소요시간 $y_k$와 사전에 발행한 예측 구간 $I_k$에 대해 $\widehat{\mathrm{coverage}}=N^{-1}\sum_{k=1}^{N}\mathbf1\{y_k\in I_k\}$, 단위 비율, 분모는 예측과 결과가 모두 있는 창 수. 동일 시드의 겹친 창은 독립 표본으로 취급하지 않는다. hard guarantee는 $\forall w\in\mathcal W$의 서비스 부등식이므로 coverage와 다른 지표다.

보조 설명(독립 Bernoulli 실패를 가정한 직접 유도): N번 독립 반복에서 실패 0회일 확률은 $(1-p)^N$. 유의수준 $\delta$에서 단측 실패확률 상한 $p_{\rm upper}=1-\delta^{1/N}$을 얻는다. 이조차 확률 상한이며 0이 아니다. 104,980개 조합은 랜덤 독립 표본이 아니라 전수한 유한 입력집합이므로 이 식을 적용하지 않는다.

차량 규모 설계는 수요·소요시간의 확률 모델로 평균 비용, 서비스 실패 위험 등을 평가할 수 있다(위 Zhang et al. 2021 강건 데이터 기반 VRP). **하드 예약 인증에 쓸 $b,r,R,T$는 사전 설계 또는 엄밀한 외란 집합으로 검증하고, 통계 추정은 경고/재보정·장기 규모 판단에만 쓴다.** 예상 운행 누락률로 “매 60분에 최소 한 번”을 대체할 수 없다. 실제 지역 공장의 확률 분포와 하드 외란 계약의 적합성: not found.

## 7. 새로운 두 단계 판 전수 실험 — 공통 운행 누락 예산, 달력 위상, 순서 추월

### 7.1 독립 시험 사양

전부 본 연구가 설정한 합성 입력. 실제 엔진 코드, 지리, 복합 화물 적재, 기사 휴식 엔진 및 장부를 실행한 것은 아니다. 각 완료 기회가 실제 합법적·물리적 예약을 통과했다는 가정에서 수학 인증 부분만 검사한다. 실제 법에 대한 수치·SLA는 not found.

| 항목 | 고정 조건 |
|---|---|
| 흐름 | 허브→중간 운송완료 지점→공장 인도, 무손실 동일 U, 각 화물 1 U |
| 시간 | 1슬롯=10분=20틱, 수요 release 1~18슬롯, 비교용 추적 42슬롯 |
| 수요 | 정수 $a_k\in\{0,1,2\}$, 모든 창에서 $6(A(t)-A(s))\le12+t-s$, 즉 b=2 U, r=1/6 U/slot |
| 1단계 | 6슬롯마다 k mod 6 ∈ {2,4}에 1 U 완료 기회 |
| 2단계 | 6슬롯마다 k mod 6 ∈ {3,5}에 1 U 완료 기회 |
| 이벤트 순서 | 2단계 기존 큐 인도→1단계 기존 큐 완료→새로운 외부 요청; 동일 슬롯에 앞 단계의 신규 완료를 다음 단계에서 즉시 처리하지 않음 |
| 정상/외란 | 무누락 또는 두 단계 전체에서 단 하나의 기회 삭제, 42슬롯 내 가능한 삭제 위치 전수 |
| 순서 | FIFO 기본, 비FIFO 대안은 2단계 LIFO만 변경 |
| 설명용 SLA | 최대 화물 운송 체류 12슬롯(120분); 실제 프로젝트 SLA 아님 |

수요는 원래부터 주어진 포락선을 만족하는 모든 정수열을 전수 생성한다. 외부 주문을 가드로 필터링하는 정책 실험이 아니다. 시나리오마다 같은 수요열을 사용하며 자원 기회 누락 외에는 변경 없음. 시험 종료에서 큐가 모두 비었음을 확인(실제 프로젝트의 장부 종료 H를 연장한다는 의미 아님).

### 7.2 보수 상한 유도와 정확한 비교

각 정상 단계에서 임의 u 슬롯 창의 보수적 기회 수는 첫 슬롯을 제외한 $n=\max(0,u-1)$에 대해 $n=6m+q$($0\le q<6$),

$$\beta_0(u)=2m+\mathbf1\{q\ge4\}.$$

유도: 주기당 두 기회, 주기 나머지 구간의 최소 기회는 0~3 슬롯이면 0, 4~5 슬롯이면 1. 한 번 누락되면 $\beta_1(u)=[\beta_0(u)-1]_+$. $\beta_0(u)\ge (u-4)_+/3$, $\beta_1(u)\ge(u-7)_+/3$임은 6가지 나머지 q와 m으로 직접 검사 가능. 단위: $R=1/3$ U/slot, 시간 절편 T=4 또는 7 slot. 경로는 정상 T=8, 공유 예산 T=11, 독립 두 누락 T=14.

수요의 정수 상한은 $\alpha(u)=2+\lfloor u/6\rfloor$($u>0$), $\alpha(0)=0$; 유한 release 창 H=18로 전체량 상한 5 U를 추가하므로 $u\ge18$에서 5로 cap한다. 이후에는 곡선이 단조 증가하므로 수평/수직 최악값 계산에서 u=1..18만 검사해도 충분하다. $\beta_0\otimes\beta_0$, $\beta_0\otimes\beta_1$, $\beta_1\otimes\beta_1$의 정수 min-plus 값을 직접 계산한다. 관측 최악은 전수 검증으로 얻었다.

| 인증 가정·방법 | 지연 상한(슬롯/분) | backlog 상한(U) | 설명용 120분 SLA |
|---|---:|---:|---|
| 정상 affine | 14 / 140 | 3.333… (정수 ≤3) | 불충분 |
| 정상 계단 min-plus | 10 / 100 | 3 | 통과 |
| 정상 고정 달력 전수 정확 최악 | 7 / 70 | 2 | 통과 |
| 독립 두 누락 허용 affine | 20 / 200 | 4.333… (정수 ≤4) | 불충분 |
| 독립 두 누락 허용 계단 min-plus | 16 / 160 | 4 | 불충분 |
| 전체 한 누락 affine | 17 / 170 | 3.833… (정수 ≤3) | 불충분 |
| 전체 한 누락 계단 min-plus | 14 / 140 | 3 | 불충분 |
| 전체 한 누락 고정 달력 전수 정확 최악 | 11 / 110 | 3 | 통과 |

독립 두 누락 팔은 완전 전수 실행하지 않았고 안전한 수식 상한으로만 비교했다. 실제 계약의 한 누락과 독립 두 누락을 동일 조건의 최악값으로 혼동하지 않는다. 고정 달력 전수 값은 명시한 finite domain 전체에 대한 정확 최대값이지 다른 release 시간 또는 반복 무한기간의 보증이 아니다. 이를 통해 모든 안전 상한이 운영상 무용하다는 가설은 가정한 SLA와 이 유한 시험판에서는 반증된다. 실제판 SLA에 대한 결론: not found.

### 7.3 반례 및 스트레스 결과

| 검사 | 결과 | 해석 |
|---|---|---|
| 허용 수요열 | 3,620개 | 18슬롯 모든 가능한 정수열 전수 |
| 시나리오 | 29개 | 정상 1 + 1단계 14 + 2단계 14 기회 누락 |
| FIFO 조합 | 104,980개 | 모든 수요열×누락 시나리오, 모든 t에서 계단 convolution 하한 확인 |
| FIFO 정상 최악 | 지연 7슬롯, backlog 2 | 정상 상한 준수 |
| FIFO 공통 예산 최악 | 지연 11슬롯, backlog 3 | 계단 상한 14슬롯 이하, 유한 정확 보증 11 |
| 최악 증인 | k=16에 2 U release, 1단계 k=20 기회 누락 | 정확 최악 11슬롯을 실제 도달 |
| 장기 중단(의도적 계약 위반) | k=1에 2 U, 2단계 k<23의 모든 기회 삭제, 최악 26슬롯/260분 | k=11에서 기존 공유 서비스 convolution 위반 최초 발생 |
| 비FIFO 대안(동일 허용 계약 및 동일 기회) | 최대 실제 화물 지연 17슬롯; 해당 증인의 최대 가상 지연 7슬롯 | FIFO 상한 14 및 정확한 FIFO 상한 11을 개별 화물에 적용하면 반증 |

비FIFO 증인: k=4,9,13,15에 각각 1 U, 2단계 k=9 기회 누락. 1단계 FIFO, 2단계 LIFO, 수요 포락선 및 공동 누락 예산은 유효하다. 동질 1 U인 큐에서 총량 recurrence는 선택한 화물의 ID와 무관하므로 총량 하한은 동일하다. 해당 증인은 개별 화물의 실제 체류와 aggregate 가상 지연이 크게 다를 수 있음을 보여준다. 단순한 추가 반례이며 Thomas & Le Boudec의 interleaved regulator 구조와 동일하지 않다.

Falsification 계약: 유효한 외부 수요·물리 기회·외란 계약을 모두 만족한 FIFO 추적에서 상한이나 곡선 위반 하나라도 있으면 해당 인증 구현을 기각한다. 외란 집합을 벗어난 경우는 원래 모델의 일반 정리를 반증하는 대신, 기존 인증을 계속 유지하는 운영을 반증한다. 비FIFO의 개별 지연 위반은 aggregate 정리의 반증이 아닌 잘못된 보장 해석의 반증이다.

### 7.4 재현 코드 (실제 실행)

Python 3 표준 라이브러리. 아래는 전수 검증 및 추가 LIFO 추적 실행 코드를 한 블록으로 합친 것이다. 표준 FIFO 실행의 별도 /usr/bin/time 경과는 2.27초(현재 컨테이너에서 한 번 측정, 104,980 추적과 convolution 검사 포함, 실제 장비/프로젝트 성능으로 전이 금지). LIFO 전수는 별도로 실행했으며 그 경과 시간은 측정하지 않았다. 다른 모듈이나 데이터 불필요.

~~~python
from collections import deque

H,N=18,42
base1=[0]+[int(k%6 in (2,4)) for k in range(1,N+1)]
base2=[0]+[int(k%6 in (3,5)) for k in range(1,N+1)]

def traces(a=()):
    k=len(a)+1
    if k>H:
        yield a+(0,)*(N-H)
        return
    for x in range(3):
        if all(6*(x+sum(a[s:]))<=12+k-s for s in range(k)):
            yield from traces(a+(x,))

def sim(a,c1,c2,lifo=False):
    A=D1=D2=0
    aa,dd1,dd2=[0],[0],[0]
    q1,q2=deque(),deque()
    d=0
    for k,x in enumerate(a,1):
        if c2[k] and q2:
            born=q2.pop() if lifo else q2.popleft()
            d=max(d,k-born)
            D2+=1
        if c1[k] and q1:
            q2.append(q1.popleft())
            D1+=1
        q1.extend([k]*x)
        A+=x
        aa.append(A)
        dd1.append(D1)
        dd2.append(D2)
    assert not q1 and not q2
    return d,max(x-y for x,y in zip(aa,dd2)),aa,dd1,dd2

def conv(a,b):
    return [min(a[s]+b[t-s] for s in range(t+1)) for t in range(N+1)]

def beta(u):
    n=max(0,u-1)
    m,q=divmod(n,6)
    return 2*m+int(q>=4)

b0=[beta(u) for u in range(N+1)]
b1=[max(0,x-1) for x in b0]
bnom=conv(b0,b0)
bind=conv(b1,b1)
bjoint=conv(b0,b1)
alpha=[0]+[min(5,2+u//6) for u in range(1,N+1)]
for name,b in [('nom',bnom),('ind',bind),('joint',bjoint)]:
    d=max(next((w for w in range(N-u+1)
                if b[u+w]>=alpha[u]),999) for u in range(1,19))
    backlog=max(alpha[u]-b[u] for u in range(19))
    print(name,'step bound finite-check u<=18',d,backlog)

ats=list(traces())
print('arrivals',len(ats))
scenarios=[(base1,base2,'none')]
for i,c in enumerate((base1,base2)):
    for k in range(1,N+1):
        if c[k]:
            tmp=c.copy()
            tmp[k]=0
            scenarios.append((tmp,base2,(i+1,k)) if i==0
                             else (base1,tmp,(i+1,k)))
print('scenarios',len(scenarios))

maxnom=[0,0]
maxjoint=[0,0]
witness=None
for a in ats:
    A=[0]
    for x in a:
        A.append(A[-1]+x)
    lower=conv(A,bjoint)
    lnom=conv(A,bnom)
    for c1,c2,sc in scenarios:
        d,b,_,_,D=sim(a,c1,c2)
        assert all(x>=y for x,y in zip(D,lower))
        if sc=='none':
            assert all(x>=y for x,y in zip(D,lnom))
            maxnom=[max(maxnom[0],d),max(maxnom[1],b)]
        if d>maxjoint[0]:
            witness=(a[:H],sc,d,b)
        maxjoint=[max(maxjoint[0],d),max(maxjoint[1],b)]
print('actual nom',maxnom,'joint',maxjoint,'witness',witness)

x=(2,)+(0,)*(N-1)
bad=[v if k>=23 else 0 for k,v in enumerate(base2)]
d,b,A,_,D=sim(x,base1,bad)
print('bad',d,b,'first',
      next(k for k,(x,y) in enumerate(zip(D,conv(A,bjoint))) if x<y))

worst=(0,None)
for a in ats:
    for c1,c2,sc in scenarios:
        d,_,A,_,D=sim(a,c1,c2,lifo=True)
        if d>worst[0]:
            v=max(next(j-k for j in range(k,N+1) if D[j]>=A[k])
                  for k in range(N+1))
            worst=(d,(a[:H],sc,v))
print('nonfifo',worst)
~~~

출력(두 별도 실행에서 얻은 값, 가독성을 위해 곡선 출력과 불필요한 변수를 제거, cap을 명시하였으나 검사 범위와 계산 동작은 동일):

~~~text
nom step bound finite-check u<=18 10 3
ind step bound finite-check u<=18 16 4
joint step bound finite-check u<=18 14 3
arrivals 3620
scenarios 29
actual nom [7, 2] joint [11, 3] witness ((0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0), (1, 20), 11, 2)
bad 26 2 first 11
nonfifo (17, ((0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0), (2, 9), 7))
~~~

증거: 위 코드와 출력은 새로 계산한 연구 내용이며 외부 공개 URL은 이 보고서 자체 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt-adjacent.md . 외부 근거의 수학적 연결은 https://leboudec.github.io/netcal/ 및 §2–6의 논문. 새로운 판의 공개 자동차 실측 데이터: not found.

## 8. 계산 비용과 최근 공개 도구

### 8.1 계산 복잡도 및 사용 방법

Raffaele Zippo, Paul Nikolaus, Giovanni Stea (2023), Isospeed: Improving (min,+) Convolution by Exploiting (min,+)/(max,+) Isomorphism, ECRTS, LIPIcs 262, 12:1–12:24, https://doi.org/10.4230/LIPIcs.ECRTS.2023.12 ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECRTS.2023.12 ; 공개 artifact https://doi.org/10.4230/DARTS.9.1.3 . 함수의 주기 최소공배수로 인한 입력 확장과 convolution의 계산비용을 줄이는 방법을 제시하고 실험에서 큰 폭의 계산시간 감소를 보고한다. 이번에 저자 초록·공개 원문 색인·artifact 페이지까지 확인했으며 구체적인 환경별 속도 수치의 직접 검산: not found. Pesotsky, Hermsen, Bondorf (2026), Automated and Precise Deterministic NetCal Calculations from Models to Bounds, ECRTS, https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 는 기존 DNC 모델 변환에서 정밀한 분석까지 자동화하는 도구를 제시한다. 해당 논문의 실험 표/계산 비용은 기존 일반 보고서 §5를 참고한다(이번 추가 조사에서 재실행 not found).

본 연구 단순 구현의 비용 유도:

| 방법 | 계산량(변수 정의) | 권장 위치 |
|---|---|---|
| R,T의 직렬 합성 | O(n), n=단계 수 | 온라인 빠른 안전 하한 |
| 길이 N+1의 정수 격자 두 곡선 convolution | $\sum_{k=0}^{N}(k+1)=(N+1)(N+2)/2$ 비교 항, O(N²); 결과 저장 O(N) | 계단형 곡선 정밀 검사 |
| 정해진 한 달력·한 수요열의 두 단계 recurrence | O(nN), 큐·완료 로그 저장은 화물/슬롯 수에 비례 | 예약 후보 검증 |
| 시나리오 M개·수요열 L개 전수 | O(MLnN) recurrence 외 곡선 검사 비용, 입력공간 증가 | 오프라인 반례 탐색 |
| 단순 모든 창의 포락선 검사 | O(N²) 구간 비교 | 계약 위반 검증, 고정 affine이면 아래 O(N) 가능 |

마지막 항: $\max_{s<t}\{A(t)-A(s)-r(t-s)\} = A(t)-rt-\min_{s<t}(A(s)-rs)$이므로 순회하며 prefix minimum을 유지해 특정 affine 포락선의 위반을 O(N) 계산한다. 정확한 정수 연산을 사용하고 u=0을 별도 처리한다. 이 복잡도는 본 구현 알고리즘의 직접 유도이며 문헌의 복잡한 일반 분석에 대한 주장이 아니다.

프로젝트 Leipzig 24,780틱에서 naive 1회 격자 convolution 항 수는 (24,781×24,782)/2=307,061,371개(정수 산술); 경로·후보마다 반복하는 것은 검토가 필요하다. 실제 CPU 시간은 not found. 작은 판의 42슬롯에 대해 얻은 2.27초는 전체 전수 검사 비용이며 실제 배차 1회 비용 추정치가 아니다.

제안: 우선 rate-latency로 충분히 안전한 경우에는 정밀 계산을 생략한다. 실패했을 때만 주기 계단·달력·공유 예산 상태를 오프라인/제한 온라인 창으로 계산한다. 연산 시간 예산 초과 시 NOT_CERTIFIED로 구분하고 기존 법적 안전망을 사용한다. 실제 허용 실행시간은 현재 판의 의사결정 주기와 CPU 측정에 의해 정해야 하며 not found.

### 8.2 공통 인터페이스 및 공개 사례 — 기존 Nancy/DNC 외의 선택지

| 도구 또는 사례 | 서지/확인된 공개 URL | 전이 가능성 / 제한 |
|---|---|---|
| Saihu | Chun-Tso Tsai, Seyed Mohammadhossein Tabatabaee, Stéphan Plassart, Jean-Yves Le Boudec (2024), SoftwareX 27, 101882, https://doi.org/10.1016/j.softx.2024.101882 ; https://arxiv.org/abs/2303.14565 ; https://github.com/ElsevierSoftwareX/SOFTX-D-23-00374 ; https://github.com/adfeel220/Saihu-TSN-Analysis-Tool-Integration | 논문은 공통 입력으로 xTFA, DiscoDNC, Panco 및 여섯 분석 방법을 연결. README에는 Linear TFA도 보임. 서로 다른 보수적 상한 비교의 사례. 일부 계산에는 별도 LP/Java/CPLEX 의존성이 있고 모든 방법이 물류/비FIFO/공동 예산을 지원하는 것은 아님 |
| RTC Toolbox | ETH Zurich TIK 공식 문서 https://www.mpa.ethz.ch/ (문서 검색 색인 확인, 직접 요청 timeout) | min/max-plus 및 modular performance analysis, MATLAB 기반. 무료 배포 및 문서의 라이선스 조항이 존재하나 전체 소스의 공개 범위를 이번에 직접 확인하지 못함. 최근 릴리스/실제 작동 not found |
| pyCPA | TU Braunschweig 연구 코드 https://github.com/ida-tubs/pycpa ; https://github.com/ida-tubs/pycpa/blob/master/doc/index.rst ; https://pycpa.readthedocs.io/en/latest/modules/analysis.html | 자원·스케줄러·태스크 선후·이벤트 모델의 구성식 타이밍 분석. 프로젝트 문서 자체가 구현 정확성/상업 사용 수준을 보장하지 않는다고 명시. 적재 및 차량 법 엔진의 대체가 아님 |
| TSNKit | Chuanyu Xue, Tianyu Zhang, Yuanbin Zhou, Mark Nixon, Andrew Loveless, Song Han (2024), Real-time Scheduling for 802.1 Qbv Time-Sensitive Networking (TSN): A Systematic Review and Experimental Study, IEEE RTAS, 108–121, https://ieeexplore.ieee.org/document/10568056 ; https://github.com/ChuanyuXue/tsnkit ; https://tsnkit.readthedocs.io | 일정 생성, 내장 simulation, benchmark 절차를 제공하는 Python 도구. 여러 예약 알고리즘과 일정 검증 분리 구조의 참고. 트럭 경로·공동 장애 모형과 직접 호환된다는 근거 not found |
| Isospeed artifact | Zippo, Nikolaus, Stea (2023), DARTS 9(1), 3:1–3:4, https://doi.org/10.4230/DARTS.9.1.3 | 주기 곡선 정밀 계산의 재현 가능성 확인 후보. 직접 실행 not found |
| 강건 VRP RVRP-HTW | Metz et al. (2024) 위 논문에서 공개한 https://github.com/TimNiemann/RVRP-HTW | README의 SCIP 8.0.1 요구, test data/generation, gamma 입력, appointment window 설정을 확인. 동일 실험을 직접 실행하거나 산업 실제 데이터의 전체 범위를 검증하지 않았음 |
| 기존 일반 보고서 도구 | https://github.com/NetCal/DNC ; https://rzippo.github.io/nancy/ ; https://github.com/rzippo/nancy-playground ; Zippo & Stea (2026), ECRTS, https://doi.org/10.4230/LIPIcs.ECRTS.2026.5 | 회귀 시험의 기준 도구로 유지. 새로 실행한 결과 not found |

도구 비교는 동일한 arrival/service 계약과 FIFO/strict 여부를 명시한 후 한다. 작은 상한 여러 개가 나오면 모든 상한이 같은 모델과 지연 정의에 대해 유효한 경우에만 그 최솟값을 취한다. 모델이 틀린 경우의 다수결 검증은 무의미하다. 실제로 필요한 절차는 (i) 물리 예약 증명과 단위/순서를 고정, (ii) 단순 정수 계산기, (iii) 독립 계산기, (iv) 실행 이벤트 추적 위반 검사다. 위 소프트웨어를 설치·빌드하여 교차 검산한 것은 아니다; 이번에 실제로 실행한 코드는 §7의 독립 Python뿐이다.

## 9. 프로젝트 평가 계약과 추가 검증 순서

### 9.1 기존 장부의 보존 및 비교 팔

프로젝트 내부 00-PROJECT-BRIEF.md, 공개 URL not found; 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md . 다음은 제안이며 기본 장부를 변경하지 않는다.

$$C=C_{\rm stop}+C_{\rm late}+C_{\rm truck}+C_{\rm stock}+C_{\rm other}.$$

$$C_{\rm late}=\sum_{j:c_j^{WO}\le H}\lambda_j q_j^{WO}[c_j^{WO}-d_j^{WO}]_+.$$

$c_j^{WO}$는 작업지시 실제 종료 틱, $d_j^{WO}$는 납기 틱, $q_j^{WO}$는 수량, $\lambda_j$는 비용/(수량·틱), H는 원래 실행 종료 틱. 정지는 원래 재료/라인/수요 판정과 매 틱 비용, 트럭은 임금·감가·연료 등 원래 항목을 사용. OTIF는

$$\frac{\#\{j:d_j^{WO}\in run,\ c_j^{WO}\le d_j^{WO}\}}{\#\{j:d_j^{WO}\in run\}}.$$

분모 0이면 NA. 기존 미결 작지의 지각비용 미계상 문제는 별도 계측만 하고 여기서 수정하지 않는다. 운송 요청과 작지 납기는 다른 경계다. 여러 부품 모두가 있어야 하는 조립에서는 흐름별 보증, 재고, 생산 공정의 시간이 함께 충족되지 않으면 작지 완료 보증을 주장하지 않는다.

| 팔 | 변경 | 평가 |
|---|---|---|
| A 기준 | 현행 최대 대기 가드와 배차, 물리 및 법 | 원래 판정 계약 |
| B 계측 | A의 행동은 동일, 예약·곡선·추월·위반 로그만 추가 | A와 동일 행동인지 확인 |
| C 보증 필터 | 같은 자원·외부 수요·법·비용 점수, 유효 예약을 유지하는 후보만 사용, 미인증 시 기존 합법 가드/비상 절차 | A와 동일 seed 짝, 기존 비용/OTIF/법/미결 계약 및 별도 보증 검증 |
| D 대안 | 새로운 예약/예비 자원, IWRR형 교차 순서, FIFO 또는 제한 추월 정책 등 명시 | 각각을 별도 팔로 분리, 추가 비용도 원래 장부에 계상 |
| E 분석 대안 | admission/shaping, 장부 개정, 외부 수요 제한 | 본 비교에는 사용하지 않음. 실행한다면 원 주문 시각·미처리량을 보존한 독립 실험으로만 수행 |

중요: B가 사후의 실제 고장 경로를 읽고 인증을 재구성하는 것은 반례 분석이지 배차 시점 인증이 아니다. C는 계획/배차에 알려진 정보만 쓴다. A와 C의 각 짝에서 같은 초기 상태·외부 주문·독립된 외란 stream/seed를 유지하고 배차에 따른 내생 사건 변화는 허용하되 외생 입력의 동일성을 로그로 확인한다. 기존 판정 계약을 완화하지 않는다.

### 9.2 어떤 정보를 새로 저장할 것인가

- 예약 단위: appointment_id, tractor_id, trailer_id, driver_id, dock_id, stop sequence, load IDs, 시간창, 모든 자원 점유, 집하/인도/회송 선후, 각 stop 이후 물리 feasibility 결과.
- 달력: 공개 시각 as_of, validity horizon, slot phase, TT/ET 구분, 공유 불확실성 집합 버전 및 이미 사용한 예산, 현재 비선점 잔여 상한.
- 보증: α와 β의 단위, strict/general, 독립/공통 예산, R,T 또는 정확 달력 커널, 지연·backlog 상한, FIFO/추월 계약, solver/certificate version, 실패 증인.
- 원래 장부: 주문 release와 due, 운송 공개/완료, 작지 완료, 정지비용, 실제 법 위반, 미결, 비용. 인도 이후 재고가 단일 수량인 경우 수량 귀속과 물리 lot identity를 혼동하지 않음.
- 온라인: 특정 후보의 수학적 인증이 유효하고 물리적으로 가능한가, 과거 예약이 더 나빠지는가, 현재의 인증 범위를 나가는가. 검증 시간 초과와 수학적 불가능은 별도 상태.
- 보조 지표: 인증률 = CERTIFIED 대상 결정 수 / 전체 대상 결정 수; 유용률 = 상한이 요구 SLA 이내인 결정 수 / 전체 대상 결정 수; 곡선 위반률 = 유효 계약에서 위반한 추적 수 / 유효 계약 추적 수; 개별 화물 지연 위반률 = 지연 보증 범위 내에서 위반한 화물 수 / 동일 보증 화물 수(미완료 수와 우측 검열을 별도로 표시). 비용·OTIF는 위 기존 장부와 동일. 분모 0이면 NA; per-stop/trace/decision/화물 지표를 혼합하지 않는다.
- 시험 전 판정: 유효 계약 하의 반례 1개라도 나오면 해당 증명/구현을 반증. 모든 인증이 지나치게 느슨하거나 인증 불가라면 가드의 실용적 대체를 기각. 실제 SLA/운영 유용률 임계값: not found. §7의 120분을 실제 임계값으로 하드코딩하지 않는다.

### 9.3 발견하지 못한 증거 및 결정 미확정 항목

| 항목 | 이번 조사 결과 |
|---|---|
| 실제 BMW Leipzig/Regensburg, Škoda, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 상류 운송의 하드 서비스 곡선 및 사전 외란 집합 | not found |
| 상기 자동차 공장의 트랙터–트레일러–화물–정차별 적재, 운행/휴식/동시 도크 계약이 모두 들어간 공개 DNC 검증 추적 | not found |
| 실제 판의 최대 대기 가드 대체가 원래 장부로 비용/OTIF/법/미결 판정 계약을 통과한다는 증거 | not found |
| 2026 ECRTS.20의 전체 실험 수치·실행환경, 이 분야 최신 연구의 포괄적 성능 분포 | not found |
| 이 연구에서 소개한 외부 계산기 직접 실행 및 교차 일치, 실제 TAKT 성능 | not found |
| 현행 판에서 허용할 최대 추월 K, 공동 누락 예산 Γ, 실제 SLA, 계산시간 상한 | not found; 운영 계약 및 자원 검증 필요 |

**최종 권고:** 통신망 공식을 그대로 옮기는 것이 아니라 임베디드 시스템의 예약·승인, OR의 공유 외란 예산 및 동시 자원 feasibility, 제어의 재귀적 실행 가능성, 통계의 경고층을 조합한다. DNC의 목적은 최소 서비스와 총량 지연을 감사할 수 있게 하는 것이다. 개별 화물 보증과 경제적 성과는 별개의 증명/시험이다. 전수 결과는 유한한 합성 예제의 검증으로만 채택하며 실제 판의 물리·법·비용 성능을 인증한 것으로 간주하지 않는다.

## 10. 이웃 분야 시각이 우리 사례에서 바꾸는 것 → 근거 URL (최종)

| 권고 | 실제 변경 사항 | 근거 URL |
|---|---|---|
| ADJ-01 | 평균 차량 가동률 대신 TT 예약/ET 긴급 작업 및 공급 공백을 명시 | https://www.seas.upenn.edu/~lee/09cis480/papers/08April-ACM-TECS-ShinLee.pdf ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.20 |
| ADJ-02 | 새 배차 후보 승인 전 이미 약속한 흐름의 자원/지연 보증 재검사 | https://www.rfc-editor.org/rfc/rfc9320.html |
| ADJ-03 | 가중치 외에 완료 기회 간격을 설계하고, 화물 count와 중량 및 작업량을 따로 유지 | https://doi.org/10.1587/transcom.2021ITI0001 ; https://doi.org/10.1109/TNET.2023.3275910 |
| ADJ-04 | 트랙터·트레일러·기사·화물·도크별 자원 독점과 경유점별 재검사, 공유 고장 예산과 시간창 증명 | https://developers.google.com/optimization/scheduling/job_shop ; https://developers.google.com/optimization/routing/pickup_delivery ; https://doi.org/10.1016/j.cor.2024.106553 ; https://doi.org/10.1002/net.22287 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014L0047 |
| ADJ-05 | 기존 배차에 안전 필터 적용, 유효기간 끝의 실행 가능성과 계약 만료·복구를 검사 | https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1146/annurev-control-071723-102940 |
| ADJ-06 | aggregate 지연과 개별 화물의 추월/순서 지표 분리; FIFO 증명 없이는 동일 상한 주장 금지 | https://arxiv.org/abs/2305.18036 ; https://doi.org/10.1109/TNET.2021.3129590 ; https://www.rfc-editor.org/rfc/rfc9550.html |
| ADJ-07 | 확률 예측/차량규모 리스크는 경고·보정층으로 분리; 하드 포락선에 무단 전용 금지 | https://doi.org/10.1287/opre.2020.2043 ; https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://jmlr.org/papers/v25/22-1218.html ; https://proceedings.mlr.press/v266/retzlaff25a.html |
| ADJ-08 | affine→계단→사전 달력/공동 예산의 단계별 정밀 분석. 실제 입력·단위를 일치시킨 도구 교차 검산 | https://doi.org/10.4230/LIPIcs.ECRTS.2023.12 ; https://doi.org/10.1016/j.softx.2024.101882 ; https://github.com/ElsevierSoftwareX/SOFTX-D-23-00374 ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 |
| ADJ-09 | 공개 검증 코드의 입력·스케줄·실행·판정 분리와 독립 반례 시험; 전수 범위/분모와 무효 계약 기록 | https://github.com/ChuanyuXue/tsnkit ; https://github.com/ida-tubs/pycpa ; https://github.com/TimNiemann/RVRP-HTW ; 본 보고서 §7 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt-adjacent.md |
| ADJ-10 | 기존 장부/법/외부 수요와 가드의 기준 팔을 보존하고 실제 SLA가 확인되기 전 완전 대체 금지 | 프로젝트 00-PROJECT-BRIEF.md(공개 URL not found); https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md ; https://www.rfc-editor.org/rfc/rfc9320.html ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
