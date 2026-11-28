---
id: X018-webgpt
question_id: X018
domain: dispatch-loading
source: webgpt
title: 최악 지연 보장과 서비스 곡선
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #18 — 경험적으로 정한 최대대기 규칙이 아니라 보장 가능한 최소 운송 서비스와 불가능한 조건을 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X018 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X018 연구보고서 — 결정론적 네트워크 계산법으로 상류 운송 최소 서비스와 최대 지연을 보증할 수 있는가

작성일: 2026-11-28 (KST). 연구 방법: 일반 채팅에서 웹 검색, 원전 및 공식 문서 확인, 수식 재유도, 독립적인 작은 이산 운송판 실험. Deep Research 미사용.

## 0. 요약 및 판정

**조건부 채택(연구 후보). 기존 최대 대기 가드의 무조건적인 대체는 기각.** 결정론적 네트워크 계산법(deterministic network calculus, DNC)은 수요가 사전에 증명 가능한 도착 포락선(arrival envelope)을 만족하고, 트럭·기사·트레일러·도크 등 실제 자원에 대해 최소 서비스 곡선(service curve)을 보증할 수 있을 때, 임의 허용 수요에 대한 누적 도착량/인도량 관계 및 지연·미처리량의 상한을 산출한다. 이 결론은 통신망의 수학을 운송 작업량에 대응시킨 것이다. 물리적 운송에 관한 보증 자체가 문헌으로부터 자동으로 따라오지는 않는다. 이론 근거: Le Boudec & Thiran (2001), Springer LNCS 2050, 제1장 및 제6장, https://leboudec.github.io/netcal/ ; https://leboudec.github.io/netcal/latex/netCalBook.pdf .

핵심 차이는 **최대 대기 가드는 정책의 개입 조건이고, 서비스 곡선은 정책과 자원이 충족해야 하는 계약**이라는 점이다. 오래 기다린 화물을 우선하라는 규칙만으로 트럭이 실제로 도착하거나 합법적으로 운행하거나 도크가 열려 있다는 보장은 없다. 서비스 계약을 만족할 자원이 존재하지 않으면 NOT_CERTIFIED로 표시한다. 이 구분은 본 연구의 설계 제안이며 기존 정책의 실제 성능 판정은 아니다.

| 연구 질문 | 판정 | 근거 |
|---|---|---|
| 최소 누적 서비스량을 증명할 수 있는가 | 가능, 사전 자원 계약에 조건부 | https://leboudec.github.io/netcal/latex/netCalBook.pdf |
| 직렬 자원 최대 지연을 합성할 수 있는가 | 같은 무손실 작업량의 검증된 곡선이면 가능 | https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html |
| 총량 지연 상한을 임의 개별 화물에 적용해도 되는가 | 불가, FIFO/개별 공정성 별도 필요 | https://arxiv.org/abs/2305.18036 ; 본 보고서 §7 |
| 확률적 차량 규모 산정으로 결정론적 보증을 대신할 수 있는가 | 불가, 목적과 명제가 다름 | https://doi.org/10.1287/trsc.20.4.227 |
| 독립적인 계산 도구가 존재하는가 | 존재, Java/C# 공개 도구 | https://github.com/NetCal/DNC ; https://rzippo.github.io/nancy/ ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.5 |
| 실제 TAKT 판에서 보증이 성립하는가 | not found — 해당 판 자원 계약과 실행 증거 없음 | 프로젝트 자료의 범위 제한 |

작은 결정론적 2단계 판에서 300개 생성 추적과 3개 집중 수요 추적을 실행하였다. 계산한 전체 지연 상한은 정상 140분, 제한된 차량 운행 누락 280분, 사전에 알려진 11시간 중단 포함 940분이었다. 각 경우 최대 관측 지연은 각각 110분, 200분, 860분이었다. 조건을 벗어난 중단에 이전 상한을 재사용한 추적은 840분으로 280분을 초과하였다. 별도의 비FIFO 사례에서 총량 가상 지연 80분이었지만 특정 화물은 500분 지연되었다. 이 값들은 실제 공장 실측이 아니라 아래의 가정과 실행 코드에서 얻은 독립 계산이다.

## 1. 연구 범위와 증거 구분

### 1.1 기존 판의 변경 금지 조건

프로젝트 제공 자료 00-PROJECT-BRIEF.md (2026-11-28), §What the system is, §The evaluation ledger, §Findings so far를 내부 근거로 사용하였다. 외부 공개 URL: not found. 내부 수치는 프로젝트 자체의 잠정치이며 독립 출판 자료가 아니다.

- 1틱 = 30초, Leipzig 판 24,780틱(약 8.6일). 허브–상류 부품 공장–조립 공장과 차량을 이산 사건으로 운용한다.
- 정지 비용: 수요가 있으나 배치를 시작하지 못하는 기존 조건에서 매 틱 계산. 지각 비용: 작지가 닫힐 때 한 번, 지각 틱 × 수량 × 단가. 트럭 자체 비용, 재고 비용, 통행료 등 기존 모든 항목 유지.
- 정시율(OTIF): 실행 구간 내 납기인 작지 중 납기 내 닫힌 작지 비율. 원래 프로젝트의 이름과 분모를 유지한다.
- 동일한 외부 수요·시드·초기 재고·차량 수 및 법적 제약을 적용한 짝 비교, 사전 등록 판정 계약 유지. 단, 실험 팔이 자원 예약이나 별도 차량을 명시적으로 추가할 경우 그 효과와 비용을 별도로 계상.
- 기존 장부의 종료 시점 미결 작지 지각 비용 문제는 여기서 고치지 않는다. 미결량과 미결 작지 수를 보조 계측으로 따로 제시하되 기본 비용 비교를 바꾸지 않는다.
- 재고 입고 후 물리적 로트 ID가 없는 현 구조에서는 수량 장부에 의한 귀속과 실제 화물 ID를 혼동하지 않는다. 운송 완료 시점까지 개별 화물 ID를 보존하고, 이후 재고 혼합은 별도 모델이다.

### 1.2 증거 등급

| 등급 | 의미 | 이번 보고서 |
|---|---|---|
| 확립 | 명시 조건 아래 증명된 정리·공식 법문 | 도착/서비스 곡선, min-plus, FIFO 조건, 법정 운행 제한 |
| 통상 실무/문헌의 방법 | 대표 문헌·도구에서 사용되는 계산 또는 제약 설정, 모든 운송업체 사용을 뜻하지 않음 | 포락선 추상화, 계산기 교차 검증, 적재 및 경유점 검사, 시나리오 기반 차량 규모 결정 |
| 반증/제한 | 특정 조건의 정리가 성립하지 않음을 보인 결과 | 비FIFO 후 interleaved regulator, 총량과 화물별 지연의 차이 |
| 본 연구 제안 | TAKT에 적용할 설계 및 독립 수치 실험 | 예약 기회 모델, 잔여 서비스 계약, 가드의 3단계 결정 |
| not found | 이번 공개 검색에서 근거 미확인 | 실제 자동차 판의 보증 가능한 최소 트럭 서비스 및 운용에 유효한 SLA |

검색 경로: 사용자 지정 3개 URL, 저자 교과서와 원문, IEEE/INFORMS/Elsevier 논문 메타데이터, Dagstuhl ECRTS 2026 원문 검색 색인 및 공식 학회 프로그램, GitHub 공개 코드 문서, EUR-Lex와 FMCSA. 원문 검색어: deterministic network calculus, strict service curve, rate latency, FIFO feedforward, interleaved regulator Spring, algorithm complexity, Nancy Playground, fleet sizing production cycles uncertain travel times, multi-drop axle weights. 2026 ECRTS HTML 직접 열기는 cache miss였지만 동일 원문 URL의 검색 색인에서 정의·표 2·실험 설명을 읽었다. 교과서 PDF 및 arXiv PDF의 본문은 열어 관련 정리 확인; 교과서 페이지 스크린샷 확인, arXiv 스크린샷은 cache miss. Elsevier 원문 직접 열기는 일부 403으로 초록/저자 공개본/공식 DOI의 확인 범위를 구분하였다. 공개 코드 중 일부 직접 열기도 cache miss여서 논문에서 링크의 존재를 확인했으나 실제 빌드/실행하지 않았다. 문헌의 수식과 숫자는 재서술하고 본 연구의 예와 구분한다.

## 2. 기초 이론 및 물류에서 측정할 양

### 2.1 출발점

René L. Cruz (1991), A Calculus for Network Delay, Part I: Network Elements in Isolation, IEEE Transactions on Information Theory 37(1), 114–131, https://doi.org/10.1109/18.61109 : 확률 분포 대신 임의 시간 구간에 들어올 수 있는 최대 작업량을 이용하는 결정론적 방법의 고전적 출발점이다(서지 및 초록 확인).

Jean-Yves Le Boudec, Patrick Thiran (2001), Network Calculus: A Theory of Deterministic Queuing Systems for the Internet, Springer LNCS 2050, 공개본 2022-08-23, https://leboudec.github.io/netcal/ ; https://leboudec.github.io/netcal/latex/netCalBook.pdf : 이 보고서에서 사용하는 도착 곡선, 서비스 곡선, 지연/백로그 정리, 직렬 합성, blind multiplexing의 근거다.

Anne Bouillard, Marc Boyer, Euriell Le Corronc (2018), Deterministic Network Calculus: From Theory to Practical Implementation, Wiley-ISTE, https://doi.org/10.1002/9781119440284 : 대수 연산·패킷화·다중 흐름·정확한 상한 계산 및 안정성을 연결하는 참고서(출판사 소개 확인).

### 2.2 관측량과 단위

정수 틱 k, 물리시간 t=kΔ, Δ=30초. 수학 전개에서 t는 연속 시간 또는 명시한 정수 슬롯이고, 같은 계산 내에서는 단위를 섞지 않는다. 한 방향·한 자격 클래스 f의 무손실 운송을 대상으로 다음을 기록한다. 이 표는 제안 스키마이며, 수학적 정의의 출처는 https://leboudec.github.io/netcal/latex/netCalBook.pdf 및 https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html 이다.

| 기호 | 정의 | 단위/측정점 |
|---|---|---|
| A_f(t) | 요청 공개 시각이 t 이하인 해당 운송의 누적 작업량 | 동일 팔레트, 표준 운송단위(U), 또는 동일 차원의 수량 |
| D_f,i(t) | 단계 i를 실제 완료한 누적 작업량 | 같은 U, 도크 인도/검수/가용 상태가 된 시각 |
| Q_f,i(t) | 해당 단계 투입 누적량−완료 누적량 | U, 대기와 진행 중 미완료 포함 |
| B_f(t) | A_f(t)−D_f,last(t) | U, 전체 운송 미처리량 |
| a_j,c_j | 화물 j의 운송 요청 공개 및 최종 인도 시각 | tick 또는 분 |
| q_j | 화물 j의 작업량 | U, 개별 중량·부피는 별도 |
| w_j=c_j−a_j | 화물별 실제 체류 시간 | tick 또는 분 |
| d_f(t) | 현재까지 공개된 총량이 누적으로 인도될 때까지 기다리는 가상 지연 | tick 또는 분 |
| b_f,r_f | 순간 초과 수요 허용량, 지속 수요율 상한 | U, U/시간 |
| R_i,T_i | 보증 서비스율, 보수적 지연 절편 | U/시간, 시간 |
| S_i(s,t) | 사전에 예약·검증 가능한 구간 [s,t]의 서비스 기회 하한 | U |
| H | 비교 실행 종료 시간 | tick 또는 시간 |

초기 빈 큐의 A(0)=D(0)=0을 원칙으로 한다. 실행 시작부터 대기 중인 작업 Q0는 별도 초기 버스트로 반영하거나 초기 상태에서 가상 도착 처리한다. 누적량은 단조, D(t)≤A(t), 전송 중 손실/취소가 없는 것이 기본 모델이다. 취소·불량·생산 변환이 있다면 별도 흐름으로 기록하고 무손실 모델에 섞지 않는다. 출고량은 목적지 인도량과 다르다.

**운송단위의 선택:** 팔레트가 동질이고 정해진 팔레트마다 실제 수용 가능할 때는 U=팔레트로 정의할 수 있다. 중량 1 kg만으로 적재 가능성과 공정의 품목 필요량을 나타낼 수 없으며, 여러 화물의 크기·중량·목적지가 이질적이면 자격 클래스별 U로 분리하고 필요시 차량-분의 작업량 곡선과 실제 인도량 곡선을 분리한다. 작업량 기준 보장과 개별 부품 수량 보장은 단위 변환이 증명될 때만 대응한다. 예를 들어 최악의 한 U에 필요 작업시간 p_max가 알려지고 예약 차량시간이 모두 그 클래스에 쓰일 수 있는 경우에만 차량시간에서 완료 U의 하한을 유도한다. 부분 적재, 도크 점유, 빈차 이동도 예약 기회에 포함한다. 적재 및 하차 순서/축하중 제약의 문헌: Pollaris et al. (2015), OR Spectrum 37(2), 297–330, https://doi.org/10.1007/s00291-014-0386-3 ; Krebs, Ehmke & Koch (2021), OR Spectrum 43, 835–875, https://doi.org/10.1007/s00291-021-00645-w .

### 2.3 도착 곡선: 수요율의 하드 상한

모든 0≤s≤t에 대해 다음을 만족할 때 α는 A의 도착 포락선이다.

$$A(t)-A(s)\le \alpha(t-s).$$

토큰 버킷(token bucket) 후보:

$$\alpha(0)=0,\qquad \alpha(u)=b+ru\quad (u>0).$$

b는 순간 버스트 허용량(U), r은 지속 유입률(U/min 또는 U/tick). 임의 창의 평균·최대·분위수 중 평균만 맞는 것으로는 충분하지 않다. 계획 시점의 외부 주문 규칙, 발행 상한, 배치 최대량 등으로 미래 모든 허용 창에 대해 검증해야 한다. 사후 관측으로 얻은 곡선

$$\widehat\alpha(u)=\max_{s:s+u\le H}\{A(s+u)-A(s)\}$$

은 관측 창에서만 성립한다. 출처: Le Boudec & Thiran (2001), 제1장, https://leboudec.github.io/netcal/latex/netCalBook.pdf ; Pesotsky, Hermsen & Bondorf (2026), ECRTS 2026, Def. 4, https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html .

**본 연구 제안:** 일정이 확정된 경우 달력의 수요 상한과 변경 권한을 기록하고, 배차 시점에는 그 시점까지 공개된 작지 및 변경 가능 범위만 사용한다. 미래 시드의 실제 주문 시각, 사후 고장 해소 시각, 모든 미래 여행시간을 배차 입력으로 누출하지 않는다. 토큰 버킷의 수요를 맞추기 위해 외부 주문을 늦추거나 버리지 않는다. 별도 admission/shaping 실험은 원래 주문 시각을 보존하고 억제된 주문의 시간도 평가에 포함하는 대안 팔로만 다룬다.

### 2.4 서비스 곡선: 완료량의 하드 하한

일반 서비스 곡선 β를 제공한다는 것은 다음의 명제다.

$$D(t)\ge (A\otimes\beta)(t)=\inf_{0\le s\le t}\{A(s)+\beta(t-s)\}.$$

엄격(strict) 서비스 곡선의 경우, 계속 미처리 작업이 존재한 구간 (s,t]에서

$$D(t)-D(s)\ge\beta(t-s).$$

엄격 곡선은 일반 곡선을 함의하지만, 그 역은 일반적으로 성립하지 않는다. 이는 곡선 모양이 아니라 서버 동작의 조건이다. Le Boudec & Thiran (2001), Def. 1.3.1–1.3.2 및 Prop. 1.3.5, https://leboudec.github.io/netcal/latex/netCalBook.pdf ; ECRTS 2026 Def. 5–7, https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html .

예를 들어 경유지별 전용 운송 슬롯이나 클래스별 예약 차량이 존재하고 그 슬롯에서 인도 가능한 U가 확인되어 있다면, 사전 검증된 기회의 최소 개수를 서비스 하한으로 사용할 수 있다. 단순한 GPS 진행량, 운전 가능 시간, 배차 시도, 차량 대수 또는 평균 가동률은 이 정의를 자동 충족하지 않는다.

## 3. 실제 트럭 자원에 대한 보증 구성

### 3.1 자원 분리와 경유지 재검증

다음은 본 연구의 모델 설계이며, 적재 및 축중 제약을 경유점마다 검증해야 하는 문제의 직접 문헌으로 Pollaris et al. (2015) 및 아래의 공식 법문을 사용한다.

| 객체 | 최소 상태 | 서비스 하한에서 담당하는 역할 |
|---|---|---|
| 화물/load | ID, 품목, U, kg, 치수, 무게중심, 적재 위치, 집하/인도, release/due, 호환성 | 완료되어야 할 작업, 적재 가능한 조합 제한 |
| 트레일러 | 공차 질량, 내부 치수, 적재 위치, 축·킹핀 위치, 허용 하중, 현재 적재, 위치 | 적재 공간 및 하중, 화물 보관·교환 |
| 트랙터 | 자체 질량, 전·후축 하중, 연결 가능 트레일러, 위치, 차량 상태 | 이동·견인, 회송 및 대체 차량 가능성 |
| 기사 | 현재 운전/작업/휴식 누적 상태, 자격, 인계 가능 시각 | 실제 합법적 운행 시간 |
| 정차/도크 | 시간창, 점유, 하역 시간, 정차 순서, 장비, 재고 가용성 | 실제 적재/인도 이벤트와 공유 대기 |
| 운송 계약 | flow_id, 시간창, 전용/경합 기회, 최소 용량, 최악 소요, 중단 허용 집합 | 검증된 서비스 곡선의 원천 |

각 경유점 h에서 집하 p_h, 인도 d_h(U)에 대하여

$$L_{h+1}=L_h+p_h-d_h,$$

$$0\le L_{h+1}\le C_{\rm compatible},$$

여기서 L은 차량에 실린 수량이고 C_compatible은 해당 화물 조합의 검증 가능한 적재량이다. 위 스칼라식은 필요조건일 뿐이다. 개별 화물의 비중첩, 하차 접근성, 안정성, 결박, 총중량·축중·최소 필요 축하중 및 수거-인도 선후관계도 검사한다.

예시로 두 지지점인 단순 트레일러 정적 모델에서 킹핀 위치 x=0, 축군 x=l, 공차 및 적재 중량 W_j(뉴턴), 위치 x_j(m)에 대해

$$F_{\rm trailer\,axle}=\frac{\sum_j W_jx_j}{l},\qquad F_{\rm kingpin}=\sum_j W_j-F_{\rm trailer\,axle}.$$

킹핀 반력이 트랙터 하중으로 전달된다. 실제 다축 하중 분배, 서스펜션, 트랙터 자체 하중, 동적 가속·경사 및 국가별 허용 하중은 추가 모델 필요. 중량을 kg으로 계산하면 모두 kg 상당 반력으로 통일하고 N과 혼용하지 않는다. 이 수식은 정적 힘 및 모멘트 평형으로 유도한 예다. 논문 근거: Axle Weights in combined Vehicle Routing and Container Loading Problems, EURO Journal on Transportation and Logistics 10 (2021), 100043, https://doi.org/10.1016/j.ejtl.2021.100043 (저자명 및 본문 직접 열기 not found, 출판사 검색 색인 초록에서 정역학·각 적재 이후 검사 확인); Pollaris et al., 2015, https://orbi.uliege.be/handle/2268/174155 .

EU Directive 2014/47/EU Annex III는 적재물 고정 및 허용 축하중과 최소 축하중 고려를 명시한다. 일반 가속/감속 고정 요구의 예는 전방 0.8, 측면/후방 0.5 × 적재물 중량이다. 실제 적용 규정과 차량 제원/국가별 한계값을 판의 기존 법 모듈에 위임한다. 출처: European Parliament and Council (2014), https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014L0047 .

예를 들어 다른 목적지의 짐을 내려 총중량이 줄어도 트랙터 견인축/최소 축하중/하중 균형이나 접근 조건은 달라질 수 있다. 따라서 출발 한 번의 feasibility 검사만으로 이후 인도량을 서비스 곡선에 넣지 않는다. 근거: 다중 목적지의 모든 정차에서 적재 제약을 포함한 연구 Multi-container loading problems with multidrop and split delivery conditions, Computers & Industrial Engineering 175 (2023), 108844, https://doi.org/10.1016/j.cie.2022.108844 (출판사 초록 확인; 저자·전체 수치 및 데이터 직접 확인 not found); Männel & Bortfeldt (2018), European Journal of Operational Research 264(1), 119–137, https://doi.org/10.1016/j.ejor.2017.05.034 (3D 집배송 및 재적재 금지 문제); Zachariadis, Tarantilis & Kiranoudis (2016), European Journal of Operational Research 251(2), 369–386, https://www.sciencedirect.com/science/article/pii/S037722171501067X (동시 집배송과 2D 적재).

실제 게임에 대한 축별 허용 하중·트레일러 공차·실측 하역 시간·특정 차종 보증 용량: not found. 임의의 법적 수치를 만들어 채우지 않는다.

### 3.2 법정 휴식과 비선점 작업

EU 판의 대표 운전 규칙(일반 조건)과 프로젝트 틱 환산. Regulation (EC) No 561/2006, Art. 6–8, consolidated text 2024-12-31, https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 원 법문 https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng .

| 조건 | 일반 법문 기준 | 30초 틱 환산 |
|---|---:|---:|
| 연속 운전 후 휴식 요구 | 4.5h | 540 |
| 일반 휴식 | 45min (조건부 분할 가능) | 90 |
| 일반 하루 운전 | 9h (조건부 10h 가능) | 1,080 |
| 일반 일일 휴식 | 11h (조건부 분할/단축 가능) | 1,320 |
| 주간 운전 제한 | 56h | 6,720 |
| 연속 2주 운전 제한 | 90h | 10,800 |
| 일반 주간 휴식 | 45h | 5,400 |

기사의 적재·하역 등 근무를 법정 휴식으로 간주하지 않는다. 위 표는 법문 일부의 요약과 단위 환산이지 법 준수 전체 구현이 아니다. 예외, 시간창 및 보상 규정 포함 실제 적용은 기존 법 모듈에서 검사한다. 미국 판에는 미국 연방 규칙이 별도로 적용될 수 있다. FMCSA Summary of Hours of Service Regulations, https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations : 일반 property-carrying 운행에서 11시간 운전/10시간 휴무, 14시간 창, 8시간 운전 누적 후 30분 중단 등 별도 조건을 명시한다. 일본·한국의 해당 판별 법규/회사 적용 조건: not found(이번 조사에서 별도 검증하지 않음).

**계획에 이미 알 수 있는 중단:** 휴식 일정, 예약된 다른 투어, 트레일러 인계, 시설 폐쇄, 도크 예약, 확정된 유지보수. **배차 순간 알 수 있는 중단:** 진행 중 비선점 작업 잔여 시간, 현 기사 잔여 운전 가능 시간, 현 차량의 연결 및 위치, 관측된 고장·도크 점유. **미래 불확실 중단:** 고장 복구, 교통 지연, 예측되지 않은 결품. 세 번째 범주는 최악 범위가 계약에 없으면 하드 상한을 보증할 수 없다.

### 3.3 Rate-latency 곡선의 유도

기호 c: 가용한 시간 동안의 증명된 작업 처리율(U/시간), I(s,t): 구간 u=t−s에서 사용할 수 없는 시간(시간). B_np: 시작 시 진행 중인 다른 비선점 작업의 최대 잔여시간(시간), δ: 구간 길이에 비례하는 중단 허용 비율(무차원, 0≤δ<1), a: 고정 중단 예산(시간). 다음은 명시적으로 가정한 계약이다.

$$I(s,t)\le a+\delta u.$$

작업이 계속 대기 중이고 가용 시간에서 최소 c의 처리율이 보장되며, 작업 재시작으로 손실되는 시간까지 I 또는 B_np에 포함된 경우

$$D(t)-D(s)\ge c[u-I(s,t)-B_{np}]_+\ge c[(1-\delta)u-a-B_{np}]_+.$$

완료 사건만 세는 경우 미완료 단위 때문에 최대 P U만큼 추가 차감한다고 증명할 수 있다면

$$\beta(u)=[c(1-\delta)u-c(a+B_{np})-P]_+=R[u-T]_+,$$

$$R=c(1-\delta),\quad T=\frac{c(a+B_{np})+P}{R},\quad [x]_+=\max(0,x).$$

P는 완료량의 단위이며, 시간으로 직접 더하지 않는다. 같은 중단을 I와 B_np에 이중 계산하지 않는다. 이 유도는 기존 DNC rate-latency 정의와 비선점 최대 packet 차감 정리에 대응한 **운송용 조건부 유도**다. 근거: Le Boudec & Thiran (2001), §1.3 variable capacity, §6.2 Corollary 6.2.1, https://leboudec.github.io/netcal/latex/netCalBook.pdf .

주의: 차량이 여러 중단 사이에서 한 번도 한 U의 이동과 하역을 끝낼 수 없다면, 단순 가용시간 합계로 완료량을 계산할 수 없다. 작업 단절마다 손실되는 처리량이 유한하게 제한되거나 전체 완료 가능한 슬롯 수가 입증되어야 한다. 법정 휴식이 존재한다는 사실 자체는 운송 서비스 하한이 아니다.

다른 방식으로 **예약 완료 슬롯**을 이용한다. g>0 시간마다 적어도 한 번 q U의 실제 완료 기회가 있고, 대기 중 해당 클래스의 화물을 그 기회에서 반드시 인도할 수 있으며 초기/경계 위상까지 계약에 포함한다면, 정수 슬롯에서 엄격 서비스 하한 후보:

$$\beta_{\rm step}(u)=q\lfloor u/g\rfloor\ge (q/g)[u-g]_+.$$

따라서 간단한 안전한 rate-latency 후보는 R=q/g, T=g이다. 이 값은 평균 트럭 사이클이 아니라 **모든 허용 연속 대기 창의 최대 완료 기회 간격**에서 나온다. 별도 비선점 잔여시간, 재배치, 트레일러 결합, 휴식 및 도크 대기를 기회 계약에 포함해야 한다. 슬롯 예약이 실현되지 않는 경우 이 식을 폐기한다. 수학적 근거는 서비스 곡선 정의 및 계단/TDMA 근사: https://leboudec.github.io/netcal/latex/netCalBook.pdf ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html .

달력 의존성이 큰 경우 s를 고정하지 말고 가능한 모든 창에서

$$\beta(u)=\inf_{s,\omega\in\Omega_{\rm allowed}} S(s,s+u;\omega)$$

로 최소 하한을 정한다. S는 이미 자원·시간·물리 제약과 경쟁을 고려한, 대기 상태에서 실제 완료 가능한 하한이며, Ω_allowed는 의사결정 시점에 정의된 중단 집합이다. 같은 트랙터를 여러 경로에 중복 예약하지 않는다. 미래를 포함한 보증 범위가 한정되어 있으면 인증 종료시각도 기록한다. 무한시간 DNC 식을 쓰려면 필요한 장기 조건까지 계약을 연장하거나 유한 구간 전용 상한을 사용한다.

## 4. 직렬 및 공유 자원의 수학적 합성

### 4.1 min-plus convolution과 deconvolution

$$ (f\otimes g)(t)=\inf_{0\le s\le t}[f(s)+g(t-s)],\qquad
(f\oslash g)(t)=\sup_{u\ge0}[f(t+u)-g(u)]. $$

함수의 값은 U, 인자는 시간. 정수 틱에서는 inf/sup 대신 해당 격자의 min/max를 이용한다. 두 단계의 A→D1→D2가 동일한 화물 작업량을 보존하고, 각 단계의 보증이 실제 스케줄 아래 동시에 성립하면

$$D_1\ge A\otimes\beta_1,\qquad D_2\ge D_1\otimes\beta_2\ge A\otimes(\beta_1\otimes\beta_2).$$

이는 min-plus 연산의 결합성과 단조성 때문이다. 따라서 rate-latency 직렬 합성:

$$\beta_i(u)=R_i[u-T_i]_+,\qquad \beta_{\rm path}(u)=R_*[u-T_*]_+,$$

$$R_*=\min_i R_i,\qquad T_*=\sum_i T_i.$$

두 구간 중 남은 시간은 최소율 구간에 배정될 때 convolution의 inf가 된다. 유도: t≤T1+T2이면 각 구간을 지연 범위 내로 분할해 0을 얻는다. t>T1+T2이면 두 양의 서비스 시간이 합계 t−T1−T2 이상이고 각각 R* 이상의 율로 가중되므로 하한 R*(t−T1−T2); 느린 단계에 잔여 시간을 모두 두면 등호. 세 개 이상은 귀납 적용. 각 단계가 strict이어도 직렬 합성 결과에 strict 성질을 자동 부여하지 않는다.

출처: Le Boudec & Thiran (2001), Thm. 1.4.6, https://leboudec.github.io/netcal/latex/netCalBook.pdf ; Pesotsky et al. (2026), Def. 8 및 concat, https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html .

공장의 부품 조립처럼 서로 다른 부품이 동시에 필요한 AND-join, 생산 수율이나 BOM 변환, 트랙터 회송이 만드는 자원 순환/피드백, 유한 버퍼와 막힘에는 단순 직렬 식을 바로 적용하지 않는다. 동일한 U가 물리적으로 보존되고 각 경계에서 backpressure가 서비스 계약에 반영되었는지 확인한다. AND-join의 안전한 별도 방법은 각 부품별 충분한 수량과 가용 시각을 검증하고 batch 시작의 추가 제약을 함께 판정하는 것이다. 실제 TAKT의 전체 BOM·피드백 네트워크에 대한 완전한 DNC 모델: not found.

### 4.2 수평·수직 차이와 지연 및 백로그

$$v(\alpha,\beta)=\sup_{u\ge0}[\alpha(u)-\beta(u)],$$

$$h(\alpha,\beta)=\sup_{u\ge0}\inf\{d\ge0:\alpha(u)\le\beta(u+d)\},$$

$$d(t)=\inf\{d\ge0:A(t)\le D(t+d)\}.$$

v는 U, h 및 d는 시간이다. 무손실 시스템이면 B(t)≤v, d(t)≤h. FIFO로 같은 작업의 순서를 보존하고 완료 단위를 세는 경우 화물별 최대 체류시간에도 h를 적용할 수 있다. 비FIFO에서는 d(t)가 기존 모든 화물이 도착했다는 뜻이 아니라 누적 인도량이 기존 누적 요청량에 도달했다는 뜻이다.

유도: B(t)=A(t)−D(t) ≤ sup_s[A(t)−A(s)−β(t−s)] ≤ v. d=h이면 모든 u에 대해 α(u)≤β(u+h). t+h에서 서비스 convolution의 임의 s≤t인 항은 A(s)+β(t+h−s)≥A(t), s>t인 항도 A(s)≥A(t)이므로 D(t+h)≥A(t). 따라서 d(t)≤h(연속 경계에서 inf 달성 조건 또는 보수적 극한/올림 적용).

토큰 버킷 α=b+ru (u>0), β=R[u−T]+, 0≤r≤R, R>0이라면

$$ B_{\max}=b+rT,\qquad d_{\max}=T+b/R.$$

수직 차이는 u≤T에서 증가하고 u≥T에서 기울기 r−R≤0. 수평 차이는 u>0에서 T+b/R+(r/R−1)u이고 u→0+에서 최대이므로 위 식이 안전하다. 이산 단위에서는 B 정수일 때 floor(Bmax), 시간의 정수 틱 환산은 ceil(dmax/Δ). r>R이면 이 포락선 쌍으로는 무한 시간 상한이 유한하지 않다(실제 시스템이 그보다 더 나은 서비스를 할 가능성과 구분). 출처: Le Boudec & Thiran (2001), Thm. 1.4.1–1.4.3, https://leboudec.github.io/netcal/latex/netCalBook.pdf ; ECRTS 2026 Thm. 9, https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html .

단계별 다음 입력 포락선은 α_out≤α⊘β 의미의 상계로 계산하며, α_out(0)=0으로 정규화한다. 안정적인 token-bucket/rate-latency 쌍에서 b_out=b+rT, r_out=r을 사용할 수 있다. 단계마다 동일 원래 버스트를 다시 더하는 것보다 정확하게 연속 단계의 합성을 이용하는 것이 좋다(단, 독립 교차 흐름 및 실제 공유를 반영). 출처 동일; Bouillard et al. (2018), https://doi.org/10.1002/9781119440284 .

### 4.3 공유 자원과 잔여 서비스(leftover service)

서버 전체에 엄격 서비스 β, 관심 흐름 f 이외의 경쟁 흐름의 집합 도착 상한 α_x가 있고, 표준 arbitrary/blind multiplexing 조건이 만족되면 안전한 잔여 서비스 후보는 β−α_x의 양의 부분 또는 비감소 상폐포이다. α_x(t)=b_x+r_x t (t>0), β=R[t−T]+이면

$$\beta_f(t)=[\beta(t)-\alpha_x(t)]_+ = (R-r_x)[t-T_f]_+,\quad
T_f=\frac{RT+b_x}{R-r_x},\quad R>r_x.$$

관심 흐름 자체도 r_f≤R−r_x여야 위의 안정적인 상한을 계산할 수 있다. 초기 상태와 비선점 블로킹은 서버 계약에서 보수적으로 처리한다. 일반 서비스 곡선만 있는 임의 시스템에 이 공식을 무조건 적용하는 것은 오류다. 근거: Le Boudec & Thiran (2001), Thm. 6.2.1, Corollary 6.2.2, https://leboudec.github.io/netcal/latex/netCalBook.pdf ; ECRTS 2026 Thm. 10, https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html .

본 연구 계산 예(단위 U/min, min): 전체 공유 트럭-도크 R=0.2, T=20, 경쟁 b_x=2, r_x=0.1이면 잔여 R_f=0.1, T_f=(4+2)/0.1=60분. 관심 흐름 b=3, r=0.05이면 해당 서버 상한 B=6 U, d=90분. 다음 공유 서버 잔여 R=0.08, T=30이면 전체 R*=0.08, T*=90, d=127.5분, B=7.5 U. 이는 가상 매개변수의 수치 유도이며 실제 차량/도크 관측이 아니다. 경쟁 흐름의 b_x,r_x는 **각 공유 지점**에서 유효해야 하며 같은 트럭의 양방향 운행 및 기회 중복이 이미 해결되어야 한다.

한 트랙터가 단계 1과 2를 번갈아 수행한다면 각 단계에 차량 100% 서비스를 동시에 부여할 수 없다. 해결책은 클래스별 시간 예약으로 독립 하한을 증명하거나, 전체 작업을 하나의 자원으로 묶고 잔여 서비스를 계산하거나, 공유 스케줄을 직접 검증하는 것이다. 교차 흐름 포락선, strict guarantee 및 동일 작업 경로가 없는 경우에는 해당 후보를 미인증 처리한다.

### 4.4 보증이 존재하지 않거나 실용적이지 않은 조건

| 상황 | 판정 및 대응 |
|---|---|
| 수요 폭주 상한 미정, 수요 공개 후 변경 무제한 | α 하드 계약 없음; 추정치만 |
| 모든 차량의 고장 지속 시간이 무제한, 대체차량 없음 | Ω에 무제한 무서비스 창 존재 → 균일한 양의 장기 서비스율 보증 불가 |
| 트레일러/트랙터/기사/도크 중 하나라도 인도 기회 미확정 | 평균 용량을 최소 완료량으로 사용하지 않음 |
| 한 U에 필요한 시간이 상한 없음 | 비선점 잔여시간 또는 완료 기회 증명 실패 |
| 경쟁 흐름율이 전체 보증율 이상 | 이 잔여 서비스 방법으로 양의 잔여율 인증 불가 |
| α와 β에 대해 r>R | 이 추상화의 무한시간 지연 상한은 무한; 더 강한 곡선 또는 유한 시간 분석 필요 |
| 순환 피드백/결품/동시 여러 품목 필요 | 단순 합성 정리의 조건 아님 |
| 재정렬/공정성 없음 | 총량 가상 지연을 개별 화물 상한으로 해석 금지 |
| 안전한 h가 업무 납기나 개입 가능 시간보다 큼 | 수학적으로 유효해도 가드 대체에 실패 |

위 판정 중 수학적 조건은 §2–4의 정리에서 유도하고, 운영상의 실패 판정은 본 연구 제안이다. 근거 https://leboudec.github.io/netcal/latex/netCalBook.pdf ; https://arxiv.org/abs/2305.18036 .

## 5. 계산 비용, 보수성 및 최근 반증 결과

### 5.1 실제 계산 비용의 문헌 근거

Wlad Pesotsky, Eric Hermsen, Steffen Bondorf (2026), Automated and Precise Deterministic NetCal Calculations from Models to Bounds, 38th ECRTS, LIPIcs 375, 6:1–6:19. DOI https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 ; 원문 https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html ; 공식 학회 https://archives.ecrts.org/fileadmin/WebsitesArchiv/ecrts2026/proceedings/ .

2026 논문은 DiscoDNC의 단순 affine 모델을 더 일반적인 ultimately pseudo-periodic(UPP) 곡선과 임의 정밀도 유리수 연산으로 확장한 계산기를 비교한다. 표 1과 2의 대표 수치(단위 ms, 각 네트워크의 평균 실행시간; 서버/흐름 수는 문헌의 해당 네트워크 구성 개수):

| 네트워크 | 서버/흐름 | 구 TFA | 신 TFA | 구 SFA | 신 SFA |
|---|---:|---:|---:|---:|---:|
| 1 | 14/17 | 0.1325 | 0.4851 | 0.3202 | 2.1244 |
| 2 | 20/33 | 0.1390 | 1.6143 | 0.5063 | 6.5166 |
| 3 | 50/230 | 0.7304 | 3.4757 | 7.4838 | 18.7477 |
| 4 | 14/17 | 0.1273 | 1.1540 | 0.2317 | 4.5612 |
| 5 | 18/27 | 0.1945 | 1.2496 | 0.6177 | 5.2179 |
| 6 | 6/4 | 0.1547 | 0.4973 | 0.3334 | 1.9350 |
| 7 | 24/47 | 0.2329 | 2.3563 | 0.9569 | 11.2209 |
| 8 | 56/244 | 0.6312 | 3.8973 | 10.0847 | 24.2629 |

TFA = total flow analysis, SFA = separate flow analysis. 표는 논문 첫 실험의 동일 affine 곡선 표현 비교이며, 더 복잡한 계단/TDMA 곡선 실험 실행시간이라고 혼동하면 안 된다. 논문이 보고한 전체 시나리오 평균 실행시간 비율은 7.8190배(신/구), 두 번째 실험의 평균 지연 상한 감소율은 47.5%(복잡 곡선 상한과 단순 근사 상한의 상대 감소, 실제 관측 지연 감소가 아님). 표 및 수치 출처: 동일 ECRTS 원문 §6.1–6.2, https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html . 원시 데이터 및 실험 코드 링크 https://github.com/wlad-p/ECRTS2026-NCorgDNC-v3 (논문에서 확인, 저장소 직접 열기 cache miss; 로컬 재현 not found). 이 수치를 TAKT의 배차 소요시간 또는 상한 개선율로 일반화하지 않는다.

다른 계산 복잡도 근거:

| 연구 | 확립 또는 보고된 결과 | 출처 |
|---|---|---|
| Anne Bouillard, Éric Thierry (2008), An Algorithmic Toolbox for Network Calculus, Journal of Discrete Event Dynamic Systems | UPP 계열 표현과 min/max, convolution, deconvolution, closure의 알고리즘 연구 | https://www.normalesup.org/~bouillar/Publis/JDEDS-08a.pdf (저자 공개 초록) |
| Anne Bouillard, Giovanni Stea, Exact Worst-case Delay in FIFO-multiplexing Feed-forward Networks, IEEE/ACM Transactions on Networking (저자 공개본 2014; 최종 권호/연도 직접 확인 not found) | FIFO feedforward 정확 지연 MILP 크기가 노드 수에 대해 지수 증가; 단일 LP로 상·하 근사하는 방법 제시 | https://www.di.ens.fr/~bouillard/Publis/TNET-14.pdf (저자 공개본 초록) |
| Raffaele Zippo, Giovanni Stea (2022), Nancy: an efficient parallel Network Calculus library, SoftwareX 19, 101178 | 일반 UPP convolution이 입력 선형 조각 수에 대해 초이차, sub-additive closure가 지수 비용이 될 수 있다고 설명 | https://doi.org/10.1016/j.softx.2022.101178 |
| Raffaele Zippo, Giovanni Stea (2023), Computationally efficient worst-case analysis of flow-controlled networks with Network Calculus, IEEE Transactions on Information Theory | flow-control 합성은 3-hop에서도 표현 크기 폭발 가능; 정확성 유지 가속법 제안 | https://doi.org/10.1109/TIT.2023.3244276 ; https://arpi.unipi.it/handle/11568/1166265 |
| Raffaele Zippo, Paul Nikolaus, Giovanni Stea (2026), Exploiting (min,+)/(max,+) Isomorphism to Speed up Convolutions | 정확 convolution 가속, 대학 리포지터리 초록에서 큰 속도 개선 보고; 구체 벤치마크·게재지 not found | https://arpi.unipi.it/handle/11568/1341853 |

별도로 blind multiplexing feedforward 네트워크의 정확 최악 지연 문제가 일반적으로 NP-hard이며 특정 tandem 구조에서는 다항식이라는 연구(저자 공개본 INFOCOM 2010, https://www.di.ens.fr/~bouillar/Publis/bouillard_INFOCOM10.pdf ; 정확한 저자 목록/서지 상세 not found)는 복잡도 한계를 뒷받침한다. 위 결과는 **모델의 수학적 구조에 대한 것**이지 물류 전체가 특정 복잡도라는 증명이 아니다.

본 연구 구현 비용 유도: affine 곡선의 R_min,T_sum 합성은 m단계에 O(m) 시간과 O(1) 누적 메모리. 정수 격자 길이 H의 직접 min-plus convolution은 각 t에 t+1개 항을 평가하여 (H+1)(H+2)/2개의 항, O(H²) 시간/O(H) 결과 메모리. H=24,780이면 약 3.07억 항(한 convolution). 직접 전 창 α 위반 검사 역시 O(H²). 토큰 버킷은 단일 패스 credit 또는 누적 A(t)−rt의 과거 최솟값을 유지하여 O(H) 검증 가능. 이산 슬롯/달력은 반복 구조·정확 정수화·이벤트 경계만 저장하는 방식을 비교하고, 온라인에는 우선 affine/최대 기회 간격 캐시를 권한다. 위 O식은 본 연구의 직접 연산 수 계산이며 실측 런타임은 not found.

안전한 근사는 α_up≥α, β_low≤β를 유지해야 한다. h/v는 더 보수적으로 커질 수 있다. 관측값이나 회귀곡선을 안전한 방향으로 포괄한다는 증명이 없다면 정확한 도구로 계산해도 입력 계약이 무효다. 계산기 개선과 모델 타당성은 별개의 검증이다.

### 5.2 비FIFO interleaving의 음성 결과: 지정 원전 검증

Ludovic Thomas, Jean-Yves Le Boudec (2023), Network-Calculus Service Curves of the Interleaved Regulator, 35th International Teletraffic Congress (ITC-35), https://doi.org/10.1109/ITC-3560063.2023.10555847 ; 저자 원고 https://arxiv.org/abs/2305.18036 ; PDF https://arxiv.org/pdf/2305.18036 . 확장 저널판 (2024), Performance Evaluation 166, 102443, https://doi.org/10.1016/j.peva.2024.102443 ; EPFL https://infoscience.epfl.ch/entities/publication/e5229311-a8e6-4e40-8567-fb47111dc96f .

통신의 interleaved regulator(IR)는 여러 흐름의 개별 규제 조건을 공통 FIFO 큐에서 수행한다. FIFO 선행 시스템을 지난 집합 흐름에 원래 계약을 복원하면 특정 가정의 shaping-for-free 성질을 사용할 수 있다. 선행 시스템 전체의 FIFO가 아니라 흐름별 FIFO만 성립할 경우에는 이 성질이 보장되지 않는다.

- 원고 Thm. 3: 3개 이상 흐름, 처음 3개의 동일한 leaky-bucket 계약 γ_(r,b), r>0 등 명시된 조건에서, 임의 양의 D에 대해 선행 인과·무손실·흐름별 FIFO 시스템의 흐름 지연을 D로 제한하더라도 후단 IR 지연이 무한히 커질 수 있는 적대적 추적(Spring)이 존재한다.
- Thm. 4: 적어도 3개의 동일 계약 흐름을 처리하는 IR에서 shaping-for-free 성질 전체를 설명하는 유체 서비스 곡선이 없음을 보인다.
- 원고 및 저널 초록: 4개 이상 동일 계약 흐름의 경우 IR의 임의 서비스 곡선 장기율에 3r의 상한이 존재한다는 부정 결과가 있다. 개별 흐름 서비스에 대해서도 제한을 논의한다. 즉, 0이나 약한 곡선까지 모두 존재하지 않는다는 뜻이 아니다.
- 원고에서 확인한 Spring 조건은 I=b/r, 0<d<min(I,D), 0<ε<min(I−d,d/3), τ=3I+3ε−d이다. 여기 I,d,ε,τ,D는 시간, b/r은 버스트 회복시간. 본 연구는 원 논문의 통신 패킷 Spring 전체를 물류용으로 재현한 것은 아니다.

이 논문은 모든 비FIFO 서버가 불안정하거나 모든 트럭 배차가 무한 지연이라는 정리가 아니다. 중요한 전이 위험은 **합쳐진 대기열의 머리에 있는 짐이 아직 집하/시간창/적재 조건을 만족하지 못할 때 뒤에 있는 준비된 다른 짐도 진행할 수 없게 하는 조절기** 및 경유지 이후 재정렬이다. TAKT에서 그런 구현을 발견하면 그 구조에 대해 별도의 기회 하한과 공정성/개별 보증을 검증해야 한다. 실제 TAKT에 동일한 IR 구조가 있는지, 동일 Spring 반례가 그대로 성립하는지: not found.

비FIFO에서 여전히 사용할 수 있는 것: 엄격 서비스에 기반한 총량 백로그, 가상 지연; 독립된 흐름별 FIFO 계약이 증명된 경우 해당 흐름의 지연; 개별 전용 슬롯이나 유한 추월량을 증명한 경우 개별 상한. 예로 한 strict 서버에서 화물 j가 계속 대기할 경우, j 이외의 초기 미처리 작업량 B_other와 이후 도착 상한 α_new(u)가 알려져 있으면 β(u)>B_other+α_new(u)가 되는 최초의 u까지는 j가 반드시 일부 서비스 받아야 한다. 완결량까지 보장하려면 완료 사건 단위의 서비스 정의 또는 j의 잔여 작업량을 추가해야 한다. 단순 일반 서비스 곡선이나 end-to-end 합성 곡선에 이 strict 논리를 그대로 재사용하지 않는다. 근거: https://leboudec.github.io/netcal/latex/netCalBook.pdf (strict 및 FIFO 구분); 본 연구 §7.5 반례.

### 5.3 확률적 fleet-sizing과 결정론적 envelope의 구별

Mark A. Turnquist, William C. Jordan (1986), Fleet Sizing under Production Cycles and Uncertain Travel Times, Transportation Science 20(4), 227–236, https://doi.org/10.1287/trsc.20.4.227 : 단일 생산 공장에서 여러 조립 공장으로 부품을 보내는 **컨테이너** 규모 문제에서 결정론적 생산 주기와 확률적 컨테이너 여행시간을 결합하여 부족 확률과 규모의 관계를 계산하였다. 자동차 상류 공급망과 맥락이 가까운 직접 문헌이지만, 여기의 확률적 부족 평가와 트럭 운행의 하드 지연 상한은 다르다.

Karmel S. Shehadeh, Hai Wang, Peter Zhang (2021), Fleet sizing and allocation for on-demand last-mile transportation systems, Transportation Research Part C 103387, https://doi.org/10.1016/j.trc.2021.103387 : 수요 분포를 아는 확률계획 및 분포적 강건 최적화 방법(여객 last-mile이라는 다른 도메인).

Shutian Li, Karmel S. Shehadeh, Man Yiu Tsang (2024), Stochastic programming models for a fleet sizing and appointment scheduling problem with random service and travel times, Transportation Research Part C 104692, https://doi.org/10.1016/j.trc.2024.104692 : 확률 서비스/여행시간과 일정/차량 규모를 결합한 연구. 화물 운송의 정량 보증으로 사용하지 않는다.

| 구분 | 결정론적 DNC | 확률적 규모 산정 |
|---|---|---|
| 질문 | 모든 허용 추적에서 최소 얼마를 인도하며 얼마나 늦을 수 있는가 | 비용·대기·부족 위험을 고려하면 차량을 얼마나 배정할 것인가 |
| 입력 | 검증된 도착 상한, 서비스 하한, 유효 범위 | 확률 분포, 시나리오 또는 분포 모호성 집합 |
| 결과 | 계약이 지켜질 때 하드 bound | 기대 비용·위험·확률·분위수 등 |
| 반증 | 유효 계약 추적 한 개가 상한 위반 | 예측 분포·위험 수준·통계적 검증의 실패 |
| 본 연구 용도 | 안전/시간 보증 필터 | 투자·차량 수/예비 용량 탐색 |

확률적 예측에서 예컨대 95% 분위수라는 수를 서비스 하한의 하드 보장으로 사용하지 않는다. 확률적 목표의 예시로 min E[C] subject to P(W>d)≤ε에서 C는 기존 비용, W는 정의된 지연, d는 시간 한계, ε는 허용 위반 확률(0~1)이다. 확률 기준과 DNC의 조건부 보증은 함께 보고할 수 있지만 대체할 수 없다. 실제 Leipzig/Asan 등 판의 확률 분포 및 독립적인 보증 서비스율 보정 자료: not found.

## 6. 공개 도구와 재현 가능성

| 도구/문헌 | 공개 URL | 확인한 기능 및 한계 |
|---|---|---|
| 교과서·튜토리얼, Le Boudec & Thiran, 2001 | https://leboudec.github.io/netcal/ ; https://leboudec.github.io/netcal/latex/netCalBook.pdf | 무료 PDF, 2019 소개 튜토리얼, 소스 링크; 사이트에 표시된 CC BY-NC-SA 사용 조건 주의 |
| NetworkCalculus.org DNC | https://github.com/NetCal/DNC ; https://dnc.networkcalculus.org/ | Java, 서버 그래프/흐름, SFA/TFA 등; README의 demos 및 테스트/실험 서브모듈 안내 확인 |
| DNC 2026 실험 | https://github.com/wlad-p/ECRTS2026-NCorgDNC-v3 | 논문이 제공하는 raw data/코드 URL; 직접 열기 실패, 실제 데이터 파일·빌드 not found |
| Nancy, Zippo & Stea 2022, SoftwareX 19 | https://rzippo.github.io/nancy/ ; https://github.com/rzippo/nancy ; https://doi.org/10.1016/j.softx.2022.101178 | C#, MIT, min/max-plus, UPP, 유리수 연산과 병렬 계산; 라이브러리 사이트/문서 확인 |
| Nancy tutorial | https://rzippo.github.io/nancy/docs/tutorials/introduction/ | 소개 및 후속 튜토리얼, 설치/예제 탐색 시작점 |
| Nancy-Playground, Zippo & Stea 2026, ECRTS LIPIcs 375, 5:1–5:16 | https://doi.org/10.4230/LIPIcs.ECRTS.2026.5 ; https://github.com/rzippo/nancy-playground | MPPG 유사 구문을 실행하는 로컬 오픈소스 콘솔; 논문 확인, 코드 직접 열기 실패 |
| Nancy-Playground artifact | https://doi.org/10.4230/DARTS.12.2.6 | ECRTS 논문이 명시한 평가 승인 산출물 링크; 실제 실행 not found |
| NCorg DNC 공식 계산 정의/예제 | https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html | §2 수학 정의, §5 코드 예제의 위치, §6 벤치마크 |
| RTaW min-plus playground | https://doi.org/10.4230/LIPIcs.ECRTS.2026.5 | 2026 Nancy 논문이 비교한 웹 호스팅 proprietary 도구; 별도 오픈소스/오프라인 URL not found |

권장 구현 순서(본 연구 설계): 엔진의 TypeScript 내부에 간단한 정수/유리수 rate-latency 계산과 위반 로그를 먼저 구현하고, Java DNC 및 C# Nancy를 복잡한 모델의 독립 검산용으로 비교한다. 패키지 최신 버전/커밋 SHA/외부 의존성을 실제 적용 시 고정하고, 라이선스 전문과 재배포 조건을 검토한다. 이번 조사에서 제3자 계산기 설치 및 실행, 라이선스 모든 파일 확인, TAKT와의 API 연결은 수행하지 않았다. 아래 자체 Python 참조기는 독립적인 재현 사례이고 제3자 도구 사용 결과가 아니다.

## 7. 작은 결정론적 2단계 운송판 — 직접 실행과 반증

### 7.1 가상 판 설계 및 사전 가정

가상의 공급처 S → 상류 부품 환적지 U → 조립 인도지 F. U에서 같은 U 작업량을 그대로 전달(생산 변환 없음). 두 단계 각각 전용 트랙터와 트레일러 1조를 배정한다. 모든 짐은 동질적 한 단위이고 차량에 1 U 이상 적재 가능한 것으로 가정한다. 각 기회에서 처리하는 양은 1 U. 개별 화물 ID는 도착 슬롯 및 큐 위치로 구분한다. 작업시간, 이동, 귀환, 도크 인수인계와 인도완료를 한 슬롯 안에서 수행 가능한 짧은 지역 운송으로 **가정**한다. 운전 자격이 있고 충분히 휴식한 교대 기사가 예약되어 있으며 각 슬롯은 도크와 함께 충돌 없이 예약되어 있다고 가정한다. 각 기회가 실제로 법/적재/시간창을 충족하는지 차종별 실데이터 검증은 not found. 즉, 이 실험의 feasible은 아래 추상 자원 계약에서의 가능성을 뜻하며 실제 도로 경로·개별 기사의 전체 주간 근무 이력 인증이 아니다. 별도 현실 판에서는 §3의 제약 검사 결과로 기회 집합을 구성해야 한다.

슬롯 1개 = 10분 = 20틱. 요청 생성 48슬롯(8시간); 서비스와 계측은 160슬롯(26시간 40분)까지 수행하여 남은 작업을 모두 끝낸다. 이는 기존 8.6일 판과 독립적인 연구용 단위 테스트다. 본판 장부/법규/수요를 변경한 정책 비교가 아니다. 시뮬레이션 경계에서 단계 2 완료 → 단계 1 완료/단계2 큐 투입 → 외부 도착 순으로 처리한다. 따라서 같은 경계에서 새로 도착한 작업을 즉시 완료하는 일이 없다. FIFO 기본. 구간 (s,t]의 도착/인도 이벤트를 누적한다.

| 항목 | 가정값 |
|---|---:|
| 초기 대기 | 0 U |
| 도착 버스트 b | 3 U |
| 지속 도착율 r | 1/8 U/슬롯 = 0.75 U/h |
| 정상 1단계 기회 최대 간격 | 2슬롯 = 20분 |
| 정상 2단계 기회 최대 간격 | 3슬롯 = 30분 |
| 제한된 운행 중단 | 단계마다 nominal 기회가 연속 두 번 누락되지 않음 |
| 중단 반영 최대 기회 간격 | 1단계 4슬롯, 2단계 6슬롯 |
| 장기 중단 시나리오 | 1단계 시작의 66슬롯(11시간) 정지, 이후 제한된 누락 계약 |
| 연구용 운영 SLA | 전체 체류 30슬롯(300분) 이내. 본 연구가 설정한 예시이며 실제 판 SLA가 아님 |

정상과 제한된 누락에서 수요 생성 규칙은 동일하다. 장기 중단은 예약 불가능 시간으로 고정 추가한다. 11시간은 법정 일반 일일 휴식과 같은 길이지만, 실제 트랙터 정지 원인이 휴식인지 고장인지 모델에서는 구분하지 않는다. 다른 기사/차량으로 대체할 수 없는 것이 조건이다. 모든 숫자는 본 연구 설정이며 실제 BMW/Škoda/Toyota/Hyundai의 수송 거리 또는 수요로 해석하면 안 된다.

### 7.2 상한 산출

단계 i에서 모든 연속 대기 창에서 적어도 g_i 슬롯마다 1 U 완료가 보장될 때 β_i(u)=(1/g_i)[u−g_i]+. 중단 예산 L=66의 경우 단계1의 기회 달력이 L만큼 뒤로 밀리는 시나리오이므로 β_1(u)=(1/g1)[u−g1−L]+. β_path의 R*=1/max(g1,g2), T*=g1+g2+L. 도착 α=3+u/8 (u>0). r=0.125 이하의 조건은 정상 및 제한 중단에서 r≤R* 성립.

| 상태 | R1, R2(U/slot) | T1, T2(slot) | R*, T*(slot) | Bmax(U), 정수 상한 | dmax(slot), 분, tick |
|---|---|---|---|---|---|
| 정상 | 1/2, 1/3 | 2,3 | 1/3,5 | 3.625 → 3 | 14, 140, 280 |
| 제한 누락 | 1/4, 1/6 | 4,6 | 1/6,10 | 4.25 → 4 | 28, 280, 560 |
| 시작 11h 중단+누락 | 1/4, 1/6 | 70,6 | 1/6,76 | 12.5 → 12 | 94, 940, 1,880 |

정상 보증율 2 U/h, 제한 누락 1 U/h(병목). 장기 중단의 고정 지연을 반영해도 장기율은 1 U/h다. 장기 중단을 단순히 영구적인 최대 간격 70으로 환산하면 R1=1/70 U/slot < r로 더 이상 안정적인 무한시간 지연 상한을 얻을 수 없다. 단 한 번의 중단인지 반복되는 중단인지 확정하는 것이 중요하다.

수학 근거: §3.3 및 §4 유도, https://leboudec.github.io/netcal/latex/netCalBook.pdf . 위 표의 수치는 본 연구 계산이다.

운영 SLA 30슬롯을 기준으로 정상 및 제한 누락의 안전한 상한은 쓸 만하다(여유 16/2슬롯). 장기 중단의 안전한 상한은 SLA를 충족하지 못한다. 이 추적은 실제로 30슬롯을 넘길 수 있으므로 곡선 정밀도만 높여도 모든 허용 추적의 30슬롯 보증을 회복할 수 없다. 자원 추가/재할당 또는 기존 계약의 현실적인 대체를 명시해야 한다.

### 7.3 실험 방법 및 검사 항목

직접 실행한 Python 표준 라이브러리 코드로 각 모드당 100개, 총 300개의 생성 추적과 별도로 모드별 1개씩 집중 버스트 추적을 검사했다. 난수 seed=18018. 토큰 버킷 신용을 8배 정수로 기록하여 credit∈[0,24], 슬롯마다 1 회복, U당 8 소모. 1단계 2슬롯 및 2단계 3슬롯 nominal 달력의 초기 위상을 임의 선택. 제한 누락에서는 직전 기회가 누락되지 않았을 경우에만 다음 누락 가능. 따라서 성공 기회 사이 간격은 각 nominal 간격의 2배 이하. 장기 중단은 1단계 달력 전체를 66슬롯 이동. 끝까지 배출 후 다음을 모두 assert한다.

1. 모든 s<t의 α 포락선 위반 없음(8(A(t)−A(s))≤24+t−s).
2. 각 t에 대해 D1≥A⊗β1, D2≥D1⊗β2, D2≥A⊗β_path. 분모를 곱해 부동소수점 없이 정수 비교.
3. FIFO 개별 인도 지연 max≤dmax.
4. 미처리량 A−D2의 최대가 Bmax 이하, 실험 종료시 큐 비어 있음.

집중 버스트는 t=1에 3 U, 이후 t=9,17,25,33,41에 1 U씩. 최대 기회 간격을 계속 사용하는 달력. 303개의 허용 추적 모두를 검사한 것이며 가능한 모든 조합을 전수 검사한 것은 아니다. 이론 보증은 계약의 증명에 의존하며 시드 검사는 구현 반증 수단이다.

### 7.4 실제 실행 결과

| 시나리오 | 난수 추적수 | 난수 최대 개별 지연 slot(min) | 난수 최대 전체 backlog U | 집중 버스트 지연 slot(min) | 집중 버스트 backlog U | 조건부 상한 위반 |
|---|---:|---:|---:|---:|---:|---:|
| 정상 | 100 | 11 (110) | 3 | 9 (90) | 3 | 0/101 |
| 제한 누락 | 100 | 20 (200) | 4 | 18 (180) | 3 | 0/101 |
| 11h 중단 | 100 | 86 (860) | 8 | 84 (840) | 8 | 0/101 |

근거: 아래 실행 코드의 출력. 난수 추적들 간 최대 지연과 최대 backlog는 서로 다른 추적에서 나왔을 수 있다. 이 표는 모드별 독립 난수 연속 생성이지 동일 수요 추적을 전 모드에 짝지은 정책 성능 통계가 아니다. 독립 생성은 계약 반증 목적에만 사용했다. 실제 정책 비교는 §8에서 동일 수요/시드를 고정한다. 신뢰구간이나 OTIF 개선 수치를 이 실험으로 주장하지 않는다.

**반증 A — 미반영 중단:** 11시간 중단의 집중 추적에서 개별 지연 84슬롯(840분), backlog 8 U. 이전의 제한 누락 상한 28슬롯(280분), backlog 4.25 U를 각각 위반. 도착 α는 유효하지만 예전 β에 대한 중단 계약은 무효이므로 정리의 반례는 아니다. 예전 계약을 무효화하지 않고 사용하는 구현을 기각하는 직접 반례이다.

### 7.5 반증 B — 유효 총량 곡선과 비FIFO 개별 지연

별도의 추적: 초기 t=1에 2 U, 이후 t=7,13,19,25,31,37,43에 각 1 U. b=2, r=1/6 U/slot. 1단계는 매 슬롯 완료 기회(g1=1). 2단계는 t=3,9,15,...에 한 U 완료 기회(g2=6). 단계1 FIFO, 단계2 LIFO(나중 들어온 짐 우선). 양의 backlog에 대해서는 각 기회에서 인도하므로 총량 strict 서비스 계약이 성립한다. 초기 한 짐은 t=3에 완료, 나머지 오래된 짐은 각 6슬롯마다 도착하는 새 짐에 추월되어 t=51에 완료된다. 모든 인도는 큐가 있을 때만 수행한다.

β_path의 보수적 rate-latency: R=1/6, T=1+6=7; r=R인 경우에도 총량 가상 지연 상한 7+2×6=19슬롯(190분), backlog 상한 2+7/6=3.1667 U.

| 검사 | 결과 |
|---|---:|
| 모든 도착 창 α 만족 | True |
| 모든 t에 대해 D2≥A⊗β_path | True |
| 전체 최대 가상 지연 | 8슬롯 (80분) |
| 전체 최대 backlog | 2 U |
| 특정 오래된 화물의 실제 지연 | 50슬롯 (500분) |
| FIFO식 개별 상한 적용 결과 | 50>19, 실패 |

근거: 아래 실행 코드. 새 화물 도착을 동일 간격으로 무기한 지속하면 t=1의 두 번째 화물이 계속 추월당하는 구조를 만들 수 있다(본 연구 구성의 귀납적 연장, r=R). 총량 가상 지연은 작은 채로 남을 수 있다. 이 예시는 Thomas & Le Boudec의 IR Spring과는 다른, 훨씬 단순한 비FIFO 추적이다. 핵심은 **유효 α, 유효 총량 β에도 개별 화물에 대한 FIFO 해석은 반증될 수 있다**는 것. 전용 흐름 FIFO, 최대 추월 제한 또는 화물별 예약 없이는 기존 maximum-wait guard를 삭제하지 않는다.

### 7.6 재현 코드(실제 실행 및 출력)

Python 3 표준 라이브러리만 필요. 외부 데이터를 받지 않고 위 추상 자원 계약을 구현한다. 같은 seed와 loop 순서를 보존할 것.

~~~python
from random import Random
from collections import deque
rng = Random(18018)
N = 160
H = 48

def arrivals():
    credit = 24
    a = [0] * (N + 1)
    for k in range(1, H + 1):
        credit = min(24, credit + 1)
        a[k] = rng.randrange(credit // 8 + 1)
        credit -= 8 * a[k]
    return a

def opp(p, loss, pause=0):
    o = set()
    k = rng.randrange(1, p + 1)
    lastmiss = False
    while k <= N:
        miss = loss and not lastmiss and rng.randrange(2) == 0
        if not miss:
            o.add(k + pause)
        lastmiss = miss
        k += p
    return o

def run(a, o1, o2, lifo=False):
    q1, q2 = deque(), deque()
    A, D1, D2 = [0], [0], [0]
    delays = []
    for k in range(1, N + 1):
        x = y = 0
        if k in o2 and q2:
            born = q2.pop() if lifo else q2.popleft()
            delays.append(k - born)
            y = 1
        if k in o1 and q1:
            q2.append(q1.popleft())
            x = 1
        q1.extend([k] * a[k])
        A.append(A[-1] + a[k])
        D1.append(D1[-1] + x)
        D2.append(D2[-1] + y)
    assert not q1 and not q2
    return A, D1, D2, max(delays, default=0), max(x-y for x,y in zip(A,D2))

def check(a, o1, o2, g1, g2, L=0):
    A, D1, D2, d, b = run(a, o1, o2)
    G = max(g1, g2)  # denominator of R = 1/G
    T = g1 + g2 + L
    for k in range(N+1):
        assert all(8*(A[k]-A[s]) <= 24+k-s for s in range(k))
        assert g1*D1[k] >= min(
            g1*A[s]+max(0,k-s-g1-L) for s in range(k+1))
        assert g2*D2[k] >= min(
            g2*D1[s]+max(0,k-s-g2) for s in range(k+1))
        assert G*D2[k] >= min(
            G*A[s]+max(0,k-s-T) for s in range(k+1))
    assert d <= T+3*G and 8*b <= 24+T
    return d, b

for mode,g1,g2,L in [
    ('normal',2,3,0), ('disrupted',4,6,0), ('pause',4,6,66)
]:
    ds,bs = [],[]
    for i in range(100):
        a = arrivals()
        o1 = opp(2, mode!='normal', L)
        o2 = opp(3, mode!='normal')
        d,b = check(a,o1,o2,g1,g2,L)
        ds.append(d)
        bs.append(b)
    a = [0]*(N+1)
    a[1] = 3
    for k in range(9,H+1,8):
        a[k] = 1
    o1 = set(range(g1+L,N+1,g1))
    o2 = set(range(1,N+1,g2))
    print(mode,max(ds),max(bs),'burst',check(a,o1,o2,g1,g2,L))
    if mode=='pause':
        print('invalid-old',run(a,o1,o2)[3:])

a = [0]*(N+1)
a[1] = 2
for k in range(7,49,6):
    a[k] = 1
A,D1,D2,d,b = run(a,set(range(1,N+1)),set(range(3,N+1,6)),True)
print('nonfifo',(d,b))
print('virtual',max(next(j-k for j in range(k,N+1) if D2[j]>=A[k])
                    for k in range(N+1)), 'actual',d,'backlog',b)
print('envelope',all(6*(A[k]-A[s])<=12+k-s
                     for k in range(N+1) for s in range(k)))
print('service',all(6*D2[k]>=min(6*A[s]+max(0,k-s-7)
                                for s in range(k+1)) for k in range(N+1)))
~~~

실행 출력(두 번의 실행 결과 결합, 변수명 R→G 등의 가독성 변경 외 동일 알고리즘):

~~~text
normal 11 3 burst (9, 3)
disrupted 20 4 burst (18, 3)
pause 86 8 burst (84, 8)
invalid-old (84, 8)
nonfifo (50, 2)
virtual 8 actual 50 backlog 2
envelope True
service True
~~~

코드에는 실제 지형·다종 적재·도크 물리·법 준수 엔진이 없으므로 이를 실제 차량 운송판 검증 완료로 인정하지 않는다. 구간의 합법적인 기회 생성은 독립 시험에서 명시적으로 가정한 것이다. 실제 연구 라이브러리에 추가할 때는 차량/기사/화물/경유점 제약을 통과한 기회 목록을 주입하도록 수정하고 위 assert를 유지한다. 실제 제3자 공개 운송 추적 중 이 DNC 계약을 동시 검증할 수 있는 데이터: not found.

## 8. TAKT 적용 설계 및 비교 계약

### 8.1 단계별 감사 가능한 레코드

본 연구 제안: dispatch 결정 시점마다 다음 레코드를 기록한다. 단위·유효 기간·입력 근거·소스의 버전을 고정한다.

| 필드 | 내용 |
|---|---|
| certificate_id / as_of_tick / valid_until | 인증 ID, 의사결정 시각, 보증 만료 시각 |
| flow_id / work_unit / path | 관심 흐름, 단위, 이동/도크 경계 |
| demand_envelope | b,r, 도착 계약/규칙 버전, 초기 Q, 경쟁 포락선 |
| reservation_proof | truck_id, tractor_id, trailer_id, driver_id, dock_id, stop_id 및 시간창, 실제 예약 충돌 검사 |
| feasibility_after_stop | 적재/하차 가능, 축중/법적 운행/도크/재고 접근성 상태 및 판정 근거 |
| disruption_set | 허용 중단의 유형, 지속시간 및 빈도/최대 간격, 알려진 달력, 비선점 잔여 작업 |
| service_curves | 각 β의 종류(strict/general), R,T 또는 계단, 단위, 증명/테스트 링크 |
| bound | Bmax, d_virtual_max, 조건부 d_item_max, 적용 범위, 납기 여유 |
| verdict | CERTIFIED / UNSAFE_OR_LATE / NOT_CERTIFIED, 원인 |
| realized_trace | A,D, 실제 개별 완료, 위반 최초 시점, 기존 장부/작지 식별자 |

현재 시각 k, 화물 j의 공개 a_j, 납기 e_j, 증명된 end-to-end dmax일 때 FIFO 조건에서 예비 잔여 여유

$$slack_j=e_j-a_j-d_{\max}$$

(틱 또는 분). 이미 일부 단계가 끝난 화물은 현재 잔여 큐·예약·기사 상태를 바탕으로 별도 잔여 시간 상한 d_rem을 다시 산출하고 slack_rem=e_j−k−d_rem을 사용한다. 두 식은 납기까지의 운송 부분만 포함한다. 조립 batch 시작 조건, 필요한 모든 부품의 공급 및 생산시간이 별도로 들어가지 않으면 작지 완성 납기 보증으로 해석하지 않는다. 이전 상한을 부분 진행량만큼 단순 차감하지 않는다.

운영 결정: 현재 보증이 유효하고 slack≥0이면 별도 위험 표시 없이 원래 비용 점수 정책 유지; 유효하지만 slack<0이면 예약/재배차/선후순서 등 후보를 물리·법 제약에서 먼저 검사; 보증 불가면 이유 표시하고 기존 최대대기 가드와 공정성 안전망 유지. 법정 휴식·적재·정차 제약을 완화하는 후보는 허용하지 않는다. 수학 근거 https://leboudec.github.io/netcal/latex/netCalBook.pdf ; 비FIFO 주의 https://arxiv.org/abs/2305.18036 .

### 8.2 계획과 배차 입력의 시점 분리

- 계획: 확정 주문/상한 규칙, 자원 및 교대 계획, 출발·복귀·연결·도크 예약, 계약된 최대 중단·재배치 범위.
- 배차: 지금 관측한 실제 위치, 트레일러 적재, 기사 카운터, 진행 작업의 남은 상한, 시설 상태, 이미 승인된 작지.
- 사후: 실제 여행시간, 실제 고장 복구, 실제 인도 시각. 추정/진단 및 다음 사전 계약 보정에는 사용 가능하나 같은 결정의 미래 정보로 사용 금지.

전체 후보의 하한을 결정 직후·경유점 완료·고장·도크 변경·새 주문 공개·법적 상태 변화에서 재계산한다. 모든 경유점에서 검사해도 예약 이중계산이나 미래 가용성 조건이 변경되면 기존 증명 만료로 처리한다.

### 8.3 기존 장부를 보존하는 비교 실험

기준 A: 현행 투어 묶음/보충 순위 및 최대 대기 가드. 실험 B: 동일 정책/장부에 인증과 위반 계측만 추가(행동 동일 여부 검증). 실험 C: 증명된 가드/잔여 예약을 적용하고 미인증 상태에서는 기존 가드 유지. 대안 D: 추가 예비차량/예약 자원 또는 admission 방식 변경(별도 실험 팔, 비용과 미처리 주문 모두 원래 정의로 계상). A와 C 비교에서 외부 수요, 차량/기사/트레일러/재고 초기조건, 운송 제약 및 랜덤 시드를 고정한다. C가 자원 재할당을 허용할 경우 A에 비해 제약이 완화되지 않았는지 확인한다.

비용 기호의 정의(프로젝트 내부 자료에 따름, 외부 URL not found):

$$C_{\rm orig}=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm holding}+C_{\rm other},$$

$$C_{\rm late}=\sum_{j:c_j^{WO}\le H}
\lambda_j q_j^{WO}[c_j^{WO}-e_j^{WO}]_+,$$

$$OTIF=\frac{\#\{j: e_j^{WO}\in run,\ c_j^{WO}\le e_j^{WO}\}}
{\#\{j:e_j^{WO}\in run\}}.$$

c_j^{WO}는 작지 종료 틱(운송 인도 시각과 다름), e_j^{WO}는 납기 틱, q_j^{WO}는 작지 수량, λ_j는 비용/(단위·틱). 비용 항목의 단위는 게임 비용 단위. C_idle은 기존 정지 판정과 요율을 매 틱 그대로 사용한다. 미결 작지는 c_j^{WO}가 아직 없으므로 기존 지각 비용을 별도로 고치지 않으며 OTIF 분모에는 납기 구간에 속하면 포함된다. 분모 0이면 NA, 본 비교의 처리 규칙을 사전 등록한다.

각 짝 i에 대해 ΔC_i=C_C,i−C_A,i, ΔOTIF_i=OTIF_C,i−OTIF_A,i. 시드별 비용 상대차가 필요하면 (C_C,i−C_A,i)/C_A,i, 기준 비용 0 처리 명시. 기존 판정 계약을 변경하지 않는다. 수학 보증 성공 여부와 비용 개선 여부를 분리한다.

### 8.4 반증 및 채택 기준

| 검증 항목 | 분모/계산 | 합격 또는 반증 조건 |
|---|---|---|
| 도착 계약 위반 | 검사한 창 수, 또는 전체 추적 수 별도 | 위반 시 해당 계약 무효; 외부 수요 변경 금지 |
| 서비스 계약 위반 | 계약 유효 기간의 연속 backlog 창 및 일반 convolution 점검 | 허용 추적 하나라도 β 위반이면 보증 모델 폐기 |
| 상한 위반 | 유효 계약 추적 중 Bmax 또는 가상/개별 지연 상한 위반 수 | 단 한 건이면 해당 해석 또는 구현 반증 |
| 개별 화물 지연 | 완료 화물 수 및 미완료 화물 수를 별도 기록; 요청 시각 기준 | FIFO/공정성 가정이 성립하는 클래스에서만 보장 주장 |
| 미결/법적 위반 | 미결 수 및 실제 위반 이벤트 수 | 미결 처리와 법 제약은 기존 판정 계약 유지 |
| 유용성 | 인증된 결정 수/전체 대상 결정 수; 상한이 SLA 이내인 결정 수/전체 대상 결정 수 | 모든 안전 상한이 SLA보다 크거나 인증 불가라면 가드 대체 실패 |
| 비용/정시율 | 동일 seed 짝별 원래 장부 및 OTIF | 프로젝트 판정 계약 통과해야 실제 정책 채택 |
| 계산 비용 | 인증 재계산 호출 수, p50/p95/max latency, 시간 초과율 분모는 해당 호출 수 | 엔진의 실제 배차 시간 예산 내 확인, 구체 임계값 not found |

제안한 실험 매트릭스: 집중 배치 release, 정상/제한 누락/장기 고장, 교대 직전, 복귀 강제/비강제(대안 팔), 공유 도크의 경쟁 수요, 트랙터 교체·트레일러 대기, 집하 후 적재 재검증 실패, 조립 AND 부품 결품, 순서 추월. 경로·물리 모델을 수정하지 않고 사건 계측을 추가해 위반 최초 상태를 저장한다. 기존 maximum-wait guard를 비교에서 보존하고 DNC만 추가한 팔을 먼저 본다.

유효한 상한의 실제 보수성은 slack 및 관측 최대/상한 비율(시간 단위 통일, 상한>0)을 기록한다. 안전성의 증명은 관측 최대가 작다는 사실이 아니므로 303개 추적의 0 위반을 일반적인 신뢰도 백분율이나 확률적 무위반 보장으로 변환하지 않는다.

### 8.5 공개 사례와 증거 공백

| 찾은 증거 또는 결손 | 판정 |
|---|---|
| 통신망 DNC 이론과 구현 원전 | 확인: https://leboudec.github.io/netcal/ ; https://github.com/NetCal/DNC |
| 비FIFO IR의 음성 결과 | 확인: https://arxiv.org/abs/2305.18036 |
| 경유점별 적재 및 축중 검사 연구 | 관련 초록 확인: https://doi.org/10.1016/j.cie.2022.108844 ; https://doi.org/10.1016/j.ejtl.2021.100043 |
| 제조 부품 운송 컨테이너 확률적 규모 연구 | 확인: https://doi.org/10.1287/trsc.20.4.227 |
| 자동차 상류 운송에 DNC를 직접 적용하여 모든 추적 최소 서비스 및 개별 지연을 입증한 공개 벤치마크 | not found |
| BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 판의 실제 b,r,R,T와 운송 예약/고장 계약 | not found |
| 실제 물류용 추적에서 트랙터·트레일러·기사·화물·도크·경유점별 feasibility를 동시에 검증한 공개 DNC 데이터 | not found |
| 해당 판의 최대 대기 가드 실제 코드/실행 성능/허용 SLA, 경제 개선과 보증 범위 | not found |
| 공개 도구를 직접 빌드하여 TAKT와 같은 단위 모델 교차검증 | not found (이번 조사 미실행) |

## 9. 최종 판단과 다음 연구의 최소 산출물

DNC는 배차 최적화 알고리즘 그 자체가 아니라 **하한/상한의 조건부 인증층**으로 도입하는 것이 맞다. 최대 대기 가드가 단순 경험칙이었다면 무엇을 보증하는지 명시되지 않는 문제가 있으나, DNC를 적용해도 트럭이 실제로 보증할 수 없는 서비스를 만들어낼 수는 없다. 중요한 결과는 (1) 동질·무손실·FIFO 또는 별도 흐름 공정성, (2) 최소 완료 기회의 자원/시간/적재/법적 검증, (3) 알려진 중단에 대한 계약과 중단 이탈 감시, (4) 현재 비용 장부에서의 별도 경제 검증이다.

최소 산출물은 certificate 레코드, 기존 판정 계약, 원래 이벤트 로그와 동일 시드 실행, 두 개의 참조 곡선 계산기 교차 검산, 유효 추적의 반증 스크립트, 미인증과 상한 SLA 초과를 분리한 보고다. 장기 중단 가정이 있는 작은 판에서 940분 상한이 나온 예처럼, 안전한 값이 실제 개입 가능 범위 밖이라면 수학적 성공이 운영 성공을 뜻하지 않는다. 본 연구가 설정한 300분 SLA는 설명용이고 실제 판의 채택 기준은 not found. 실제 엔진의 성능/법 준수/물리 적재 검증을 수행하지 않았으므로 현재 판에서의 완전 대체를 승인하지 않는다.

## 10. 권고–출처 URL 대응표 (최종)

아래 권고는 문헌의 정리/사실과 본 연구의 응용 제안을 구분한다. 링크는 모두 이번 조사에서 확인하거나 원문이 명시한 출처이고, 별도의 실험 결과는 §7의 실행 코드에 의해 뒷받침된다.

| ID | 권고 | 증거 성격 | 근거 URL |
|---|---|---|---|
| X018-R01 | 외부 수요를 조작하지 말고 임의 구간 b+ru 도착 상한을 사전 계약화 | 확립 이론 + 응용 | https://doi.org/10.1109/18.61109 ; https://leboudec.github.io/netcal/latex/netCalBook.pdf |
| X018-R02 | 차량·기사·도크가 실제 완료하는 동일 작업량 기준으로 A,D와 strict/general β 분리 | 확립 이론 + 응용 | https://leboudec.github.io/netcal/latex/netCalBook.pdf ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html |
| X018-R03 | 트레일러/트랙터/화물 분리 및 모든 정차 후 적재·축중·접근 검사 | 관련 적재 연구 + 법적 근거 | https://doi.org/10.1007/s00291-014-0386-3 ; https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1016/j.cie.2022.108844 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014L0047 |
| X018-R04 | 휴식·비선점·회송·고장·도크를 포함한 완료 기회 하한 증명, 미래 정보 금지 | 법문 + 수학 + 설계 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations ; https://leboudec.github.io/netcal/latex/netCalBook.pdf |
| X018-R05 | 조건이 충족된 직렬 경로만 min-plus 합성, R=min R_i 및 T=sum T_i | 확립 정리 | https://leboudec.github.io/netcal/latex/netCalBook.pdf |
| X018-R06 | 공유 경쟁 흐름별 잔여 서비스; 차량 중복 예약 금지 | 확립 정리 + 응용 | https://leboudec.github.io/netcal/latex/netCalBook.pdf ; https://doi.org/10.1002/9781119440284 |
| X018-R07 | backlog와 가상 지연, 화물별 지연을 구분하고 nonFIFO에 개별 상한 금지 | 확립 및 반증, 본 연구 재현 §7.5 | https://arxiv.org/abs/2305.18036 ; https://doi.org/10.1016/j.peva.2024.102443 ; https://leboudec.github.io/netcal/latex/netCalBook.pdf |
| X018-R08 | 온라인은 단순 affine 보수 근사, 오프라인 계단/UPP 정밀 계산 | 계산 비용 실험 + 설계 | https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html ; https://doi.org/10.1016/j.softx.2022.101178 ; https://doi.org/10.1109/TIT.2023.3244276 |
| X018-R09 | 독립 계산기 NCorg DNC, Nancy 및 Playground로 교차 검산 | 공개 코드/문서 | https://github.com/NetCal/DNC ; https://rzippo.github.io/nancy/ ; https://github.com/rzippo/nancy-playground ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.5 |
| X018-R10 | fleet-sizing 확률 예측을 하드 서비스 보증으로 전용하지 않음 | 별도 문제의 직접 연구 | https://doi.org/10.1287/trsc.20.4.227 ; https://doi.org/10.1016/j.trc.2021.103387 ; https://doi.org/10.1016/j.trc.2024.104692 |
| X018-R11 | 허용 창·중단·개별 화물 추적의 반증 시험 및 미인증 명시 | 본 연구 §7 코드, 정리 | https://leboudec.github.io/netcal/latex/netCalBook.pdf ; https://arxiv.org/abs/2305.18036 |
| X018-R12 | 기존 장부·법·외부 수요를 고정한 짝 비교, 새 장부/차량 추가는 별도 팔; 운영상 쓸모 없으면 대체 기각 | 본 연구 제안, 프로젝트 내부 00-PROJECT-BRIEF.md (공개 URL not found), 법문·정리 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://leboudec.github.io/netcal/latex/netCalBook.pdf |

최종 상태: 연구 후보 조건부 채택, 최대 대기 가드 완전 대체 기각. 실제 물류판의 인증 가능성 및 경제 성과는 미검증(not found).
