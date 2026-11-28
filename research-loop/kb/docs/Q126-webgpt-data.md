---
id: Q126-webgpt-data
question_id: Q126
domain: logistics
source: webgpt-data
title: 납입 계획의 확정 구간과 예측 구간 — 운송 용량은 어느 수량으로 잡나
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q126 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q126 연구보고서 — 납품계획의 확정·예측 구간과 희소 운송능력 예약을 검증할 재사용 증거

조사 기준일: 2026-11-29 (한국 시간). 대상: TAKT 자동차 인바운드 물류 시뮬레이터.

## 0. 결론 — 무엇을 내려받아 무엇을 검증할 것인가

기존 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q126/webgpt.md 를 GitHub에서 읽었다(조회 당시 blob SHA 59c98386acb7983aa2aab35af525e8cd005b0d4f). 이 보고서는 그 문서의 표준 해설이나 최적 예약률 논의를 반복하지 않고, 추가 공개 데이터, 공식 메시지 사례, 인스턴스·해답·실행 코드, 재현 절차의 확보에 집중한다. 기존 문서에서 언급된 Odette와 Crainic 생성기는 접근 상태를 추가 확인하는 데만 다시 사용한다.

**핵심 발견은 서로 다른 검증 문제를 분리해야 한다는 것이다.** 실제 자동차 EDI 사례로 수량과 일정의 의미를 검증하고, 공개 동적 라우팅 환경으로 미래 정보 차단을 검증하며, 다단계 재고-라우팅과 차량 임차 벤치마크로 제한된 수송능력을 검증한다. 별도로 실제 고객 예측의 과대·과소 변동 사례를 스트레스 시험에 활용한다. 이들을 합쳐도 특정 공장의 실제 firm 기간이나 운송 예약 전환율을 추정할 근거는 아직 없다.

| 우선순위 | 확보 후보 | 직접 검증하는 대상 | 직접 검증하지 못하는 대상 |
|---|---|---|---|
| P0 | Volvo DELFOR D04A 2.2 및 DELJIT D04B 공식 예제 | 동일 메시지 내 확정·예측·자재 승인, JIT 유형, 수량/일자 구분 | 대상 OEM 실거래 빈도·확정기간 분포 |
| P0 | Volvo ATLAS IFTMBF/IFTMBC 구형 명세 | 운송예약의 포장·중량·부피 및 응답 참조 | 현재 계약의 예약 승인률·취소율 |
| P0 | Nurgazina 등 자동차 공급사 rolling forecast 사례 | 예측 vintage 보존, lead time별 편향, 과대/과소 스트레스 | 원본 EDI·운송 예약 원장 |
| P1 | Renault 공개 IRP 데이터·해답·Julia 코드 | 다품목 재고·적재·경로·운송 비용 독립 비교 | 인바운드 생산부품 firm/forecast와 차량 예약의 인과효과 |
| P1 | EURO–NeurIPS 2022 대회 환경·코드 | 시점별 공개 정보, 현재 출발/보류 선택, 미래 누출 방지 | 유한 차량대수, 공장 정지, EDI 확약 |
| P1 | Schenekemberg 등 2E-IRPFM 인스턴스·결과 | 두 계층, 재고 및 중·단기 차량 임차 | 실제 자동차 예약 계약과 일정 변경 |
| P2 | Coelho 등 동적·확률 IRP와 Greif 등 구현 | 수요 공개 전후 재고·배차 및 mean 대비 정책 | 특정 OEM의 통계적 보정 |
| P2 | Crainic 등 용량손실 생성기 | 예약 대비 실제 제공능력의 불확실성 | 직접 파일 접근 및 라이선스 미확인 |

각 행의 원출처와 접근 조건은 §2–5 참조. 이는 검증 도구 선택에 대한 연구 제안이지 외부에서 정해 준 순위가 아니다.

## 1. 연구 범위, 증거 등급, 의사결정의 운영적 정의

### 1.1 확인 범위와 판정

- 규격·공식 예제: 메시지의 의미 또는 제공된 예제를 재현할 수 있다. 공개 열람과 자유 재배포를 구분한다.
- 산업 사례: 특정 참여 기업의 일정·물류 연구이다. 모집단의 평균이나 대상 판의 보정값은 아니다.
- 공개 인스턴스/해답/코드: 접근 가능성이 확인된 자료. 다운로드 링크가 보인다는 것과 실제 압축파일을 열어 실행했다는 것은 다르다.
- 합성/변형 시험: 재현 가능하도록 본 연구가 설계한 정답 사례. OEM에서 채취한 실제 데이터가 아니다.
- not found: 이번 검색 및 원문 확인 범위에서 요청된 항목을 확보하지 못했다는 뜻이다. 존재하지 않는다거나 값이 0이라는 뜻이 아니다.

확인 방법: Odette 공식 페이지부터 출발해 Volvo EDI, 학술 출판사, 대학 및 연구자 자료 저장소, Zenodo, GitHub, 대회 공식 문서 등을 직접 검색했다. PDF는 열람 가능한 텍스트와 페이지 이미지를 확인했다. Volvo DELFOR p.4–5 및 대회 논문의 문제정의 페이지는 이미지와 대조했다. 일부 DELJIT, ATLAS, CIRRELT, Nurgazina PDF 이미지 요청은 cache miss로 실패해 텍스트 추출 범위에 한정했다. 압축파일 다운로드·해제 및 외부 코드 실행은 이번 조사에서 수행하지 않았다. GitHub 외부 레포의 라이선스는 표시 및 README 범위에서 확인했고, 의존성 전체와 데이터 파일 개별 라이선스는 별도 점검 대상이다. 일반 채팅과 웹 검색만 사용했으며 Deep Research는 사용하지 않았다.

프로젝트의 시간·비용 전제는 사용자가 제시한 질문과 내부 문서 00-PROJECT-BRIEF.md(2026-11-28)에 따른다. Leipzig 24,780틱, 1틱=30초, 약 8.6일; 공급사→부품공장→조립공장, 유한 차량·기사·도크, 정지 비용 및 완료 시점에 부과하는 지각비, 정시율의 작지 코호트 정의. 이 내부 수치는 실측 OEM 자료가 아니다.

### 1.2 검증에 필요한 최소 관측 데이터

Odette의 원문은 가까운 납품의 확정 요구와 더 먼 예측을 단일 메시지에 포함하거나 분리 전송할 수 있다고 설명한다. 따라서 메시지 종류나 미래 일수만으로 확정 여부를 추론할 수 없다. 장기 전망의 전형적 범위는 6–12개월이며, 이것은 firm 기간의 통계가 아니다. 출처: https://www.odette.org/process/ordering

운송 예약 관측의 기본 단위는 공급사/출하지 s, 납품지 d, 품목 i, 계획 대상 버킷 k, 메시지 수신 시점 a, 적재단위 p, 운송요청/확인 ID b의 조합이다. 아래는 검증에 필요한 제안 스키마이다.

| 테이블 | 최소 필드 | 독립 검증 대상 |
|---|---|---|
| schedule_event | message_id, previous_id, sent_at, received_at, valid_from, profile, contract, s, d, i, k, date_qualifier, qty, uom, commitment, action | 시각별 최신 일정, 중복·취소·수정 |
| authorization | message_id, material/manufacturing, interval, qty | 자재 승인을 실제 화물로 생성하지 않는지 |
| packing_master | part_id, effective_from, units_per_pack, dimensions, gross_weight, stackability, compatible_vehicle | 부품 수량에서 물리 적재량으로 변환 |
| transport_event | booking_id, revision, sent/received_at, lane, pickup/delivery_window, package_count, kg, m3, vehicle_class, status, carrier_ref | 예약요청과 승인, 거절, 수정의 구분 |
| shipment_receipt | booking_id, shipment_id, ready/picked_up/received_at, quantity, packing_unit | 예약의 실제 사용 및 운송 중 수량 |
| state_observation | tick, stock, truck/driver/dock availability, known disruption | 의사결정 당시 실제 관측만 제공 |
| evaluation_truth | order_id, release, due, actual_close, realized_demand, cost | 종료 후 독립 채점; 정책에서 접근 금지 |

정보집합의 제안 정의:

$$
I_t = \{e : a(e) \le t\}.
$$

a(e)는 발행시각이 아니라 시뮬레이션 정책이 수신한 시각(틱). q(i,s,d,k;t) 는 I_t를 적용하여 재구성한 해당 납품 범위의 최신 유효량(개). q^F, q^P는 중복되지 않는 firm 및 forecast 부분이다. 계약상 동결 여부는 commitment와 별도로 기록한다. 표준 예제에 대한 구체적인 정답은 §2 참조.

운송능력은 주문 수량의 합이 아니다. 한 종류의 포장 규격에서 독립 포장으로 출하하는 단순 시험에 한해서:

$$
n_p=\lceil q/u_p\rceil,\qquad W=n_p w_p,\qquad V=n_p v_p.
$$

u_p=포장당 제품 수[개/포장], w_p=해당 포장 총중량[kg/포장], v_p=외형 부피[m³/포장], n_p=포장 수. 혼재·부분 적재·용기 회수·적층 가능성·길이 제약이 있으면 포장별 적재 실현 가능성 검사를 추가한다. 마지막 부분포장의 중량이 다르다면 실제 중량을 사용한다. 출처의 물리 단위 근거: https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/transport-and-distribution/volvo-atlas-iftmbf-d98b.pdf . 식은 표준에서 제시하는 보편 예약 공식이 아니라 본 보고서의 단순 fixture 산식이다.

## 2. 공식 EDI 자료 — 파싱과 의미 검증을 위한 golden fixture

### 2.1 Odette JM01/JM02: 접근 조건 추가 확인

Odette의 JM01 (DELFOR D.04A syntax v4), JM02 (DELJIT D.18A syntax v4)는 Version 2025, 2026년 2월 발행으로 게시된다. 리소스 목록에서 무료 다운로드를 위한 로그인 또는 등록을 안내하며, 첨부자료를 읽기 위해 Adobe Acrobat을 쓰라고 명시한다.

- JM01: https://www.odette.org/resources/joint-automotive-industry-delivery-forecast-message-3-2
- JM02: https://www.odette.org/resources/joint-automotive-industry-delivery-forecast-message-2-2-2
- 무료 다운로드 조건이 표시된 목록: https://www.odette.org/resources/digital-messaging
- 출발점: https://www.odette.org/process/ordering

확보 절차: 해당 페이지 → 무료 회원 로그인/등록 → PDF 다운로드 → Acrobat에서 첨부 목록 검사 → 파일별 버전과 checksum 기록. 이번에는 등록하지 않았으며 첨부의 실제 파일명, 건수, byte 크기, XSD 유무, 재배포 라이선스는 not found. 공개 목록만으로 파일 내용이 확보됐다고 주장하지 않는다. 실제 운영 메시지 데이터도 아니다.

### 2.2 Volvo Group DELFOR D04A v2.2 — 가장 직접적인 신규 자료

Volvo Information Technology AB, 2025-02-05, Guidelines & message examples, issue 2.2.2. 공식 목록의 사양 PDF 363.5 KB, 구현 지침 1.1 MB. 구현 지침은 4개 사례군(납품상태, 추가 공급망 당사자, 품목 유형, JIT/JIS 프로세스)과 버전 변경 설명을 제공한다.

공식 목록: https://www.edi.volvogroup.com/en-en/specifications-and-guidelines/delivery-schedule-mrl.html

원문: https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/delivery-schedule-and-mrl/volvo-delfor-d04a-2-2-implementation-guideline.pdf

아래는 원문의 p.4–5 첫 예제에 대한 의미 수준의 기대값이다. 원문 전체 메시지는 복제하지 않는다. 날짜·수량은 공개 가이드의 예제값이지 실제 공급사의 거래 통계가 아니다.

| 원문 사례 필드 | 기대 추출 값 | 검증하는 의미 |
|---|---|---|
| 발행일/유효 개시일 | 2022-07-11 / 2022-07-12 | 두 날짜를 별도 저장 |
| 확정 납품 수량/출하 예정일 | 500개 / 2022-07-13 | SCC 1, 확정 요구 1건 |
| 예측 납품 수량/출하 예정일 | 각 500개 / 2022-08-03, 08-17, 08-31 | SCC 4, 예측 3건, 합 1,500개 |
| 자재 승인 | 1,000개 / 2022-08-03~08-17 | SCC 3, 별도 승인 속성 |
| 미결 주문 수량 | 8,000개 | 주문상태 |
| 운송 중 수량 | 2,000개 | 기출하 상태 |
| 백오더 | 500개 | 미이행 상태 |
| 누적 입고 | 23,000개 | 누계, 초기화 기준일 별도 |
| 기출하/입고 상세 | 500개씩 세 사례 및 출하통지 참조 | ASN 연결 |

정답: 첫 사례에서 명시된 미래 납품 버킷의 합은 2,000개, 그중 firm 500개와 forecast 1,500개이다. 자재승인 1,000개를 더해 3,000개 출하 요구로 계산하거나, 미결 주문·누적 입고·운송 중 수량을 새 예약 요구에 단순 합산하면 실패다. 위 합은 **이 예제의 열거된 미래 버킷만**의 합이며, 실제 추가 순수 출하량은 메시지 적용 규칙과 이미 배분된 출하를 검토해야 한다. 여기의 1,000개는 운송사에 승인받은 차량 능력이 아니다. DTM qualifier는 출하일을 가리키므로 입고 기한으로 바로 사용해서도 안 된다.

두 번째 예제에서는 법적 seller와 실제 ship-from, ultimate customer와 ship-to가 다를 수 있다. supplier id 하나를 위치로 간주하는 adapter에 대한 독립 테스트로 쓴다. JIT/JIS 사례에서는 forecast 성격이 별도 표시된다. 코드와 수량·날짜의 문맥을 함께 파싱할 필요가 있다. 원문은 사업부에 따라 실제 메시지 내용과 계산 방식이 달라질 수 있다고 경고한다(위 PDF §Volvo's application 및 Examples).

확보 조건: 공식 PDF 직접 열람, 등록 불필요한 공개 링크 확인. 문서 저작권은 Volvo, 오픈 데이터/코드 재배포 라이선스는 not found. 전체 PDF 또는 그대로 추출한 EDI를 프로젝트에 복사하지 말고, 원문 링크·검증용 필드 의미·독자적으로 생성한 fixture를 보존한다. 알려진 제한: PDF 텍스트 추출 시 같은 셀 내용이 반복되거나 줄이 끊긴다. 표 이미지와 실제 세그먼트 수를 검사하고 임의 정정은 기록한다. p.4–5 이미지는 확인했으나 다른 예제 전체의 구문 유효성은 실행 검증하지 않았다.

### 2.3 Volvo DELJIT 및 구형 프로파일 — 변경·순서·호출 방식의 변형

Volvo Information Technology AB, 2015-06-26, Global DELJIT D04B v1.1 eng, Guidelines & message examples에는 Sequence(simple/complex), Direct1, Direct2, KANBAN, CALDEL(납품 주문번호/고객 참조번호) 등의 사례가 있다. 공개 PDF의 목차와 본문을 확인했다. 전체 example 건수의 독립 파싱, byte 크기, 재배포 라이선스는 not found.

원문: https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/volvo-deljit-d04b-implementation-guideline.pdf

구형 SYNCRO/DELJIT 설명도 별도 공개된다. Volvo Truck의 예제는 8개 품목에 대한 신규 sequence 요청을 SYNCRO와 DELJIT로 각각 표현한다. 동일 요구의 두 표현을 합산하지 않는 round-trip 및 버전 비교 후보이다. 실제 운영 중 연속 메시지 원장이 아니며, 공개 페이지의 최신 적용 여부와 해당 예제의 재배포 권리는 not found.
원문: https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/deljit.pdf

구형 문서 목록에서는 D96A DELFOR, D04A v1.1 및 ANSI X12 830(Planning Schedule) 등도 확인할 수 있다. 새 구현에 지정되지 않는 구형 자료임을 명시하므로 parser의 호환성 비교에만 사용한다.
https://www.edi.volvogroup.com/en-en/specifications-and-guidelines/old-message-versions.html

VDA 4905/4915 원래 고정길이 레코드에 대해 공개 실거래 파일, 쌍으로 제공되는 동일 주문의 4984/4985 변환 정답 데이터, 상업적 재사용이 명시된 완전한 테스트 corpus는 not found. DELFOR/DELJIT만 검증했다고 VDA 구형 파서가 검증되었다고 판단하지 않는다.

### 2.4 Volvo ATLAS 예약 요청 및 확인 — 수량의 단위를 바꾸는 독립 자료

Volvo 구형 명세 목록은 IFTMBF D98B transport booking (2015-12-10, 0.280 MB)과 IFTMBC booking confirmation (2014-10-02, 0.298 MB)을 함께 제공한다. 원문은 각각 29쪽, 11쪽이며 구형 프로파일이다.

- 요청: https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/transport-and-distribution/volvo-atlas-iftmbf-d98b.pdf
- 확인: https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/transport-and-distribution/atlas-transportbookingconfirmaton-vt0085v1-1.pdf
- 접근 목록 및 날짜: https://www.edi.volvogroup.com/en-en/specifications-and-guidelines/old-message-versions.html

요청의 CNT 세그먼트(11쪽)는 해당 예약 전체의 총 포장수(qualifier 11), 총 부피(26), 총중량(32)을 나타내며 단위 코드에는 개수, m³, kg 외에도 ft³ 및 lb가 있다. 예제의 포장수 9개는 부품 9개와 같지 않다. 확인 명세는 예약 참조 및 carrier 정보를 포함한다. 이 두 문서는 독립된 예약·확인 프로파일의 예제로 이용할 수 있지만 동일 실제 거래의 연결된 요청·응답 파일임은 입증되지 않았다. 부분 승인·거절 상태에 대한 보편 규칙이나 확인 메시지에서 상세 승인량이 항상 온다는 근거 역시 not found. 별도 계약과 해당 MIG의 규칙을 사용해야 한다.

검증 권장: CNT 단위 혼합, 포장 합과 개별 상세의 불일치, 예약 참조 불일치, 요청만 있고 응답이 없는 경우에 대한 합성 음성 시험. kg/lb, m³/ft³는 명시적 단위 변환; 원래 단위와 값도 보존. IFTMBF 송신 이벤트는 carrier confirmed 상태를 자동 생성하지 않는다. 이것은 구현 불변조건 제안이다.

라이선스: 공개 PDF, 코드/데이터 자유 재배포 권한 not found. 알려진 결함이 아니라 사용 한계: 구형 메시지이고 새 구현용으로 지정되지 않는다. 대상 BMW/VW 계약과 동일한 최신 필드라고 가정하지 않는다.

## 3. 실제 rolling forecast의 공개 정량 사례 — raw data와 수치 증거를 구별

Jamilya Nurgazina, Thomas Felberbauer, Bernward Asprion, Pavan Pinnamaraju (2022), “Visualization and clustering for rolling forecast quality verification: A case study in the automotive industry,” Procedia Computer Science 200, 1048–1057, 3rd International Conference on Industry 4.0 and Smart Manufacturing.

논문: https://doi.org/10.1016/j.procs.2022.01.304
대학 저장소 공개 전문: https://phaidra.ustp.at/api/object/o%3A5175/download

### 3.1 자료의 크기와 의미

| 항목 | 보고된 값 | 전용 조건 |
|---|---|---|
| 산업 배경 | 주조 제품의 기계가공 공급사, 주요 고객이 자동차 OEM | 특정 공급사 사례 |
| 최초 관측 품목 | 78개 | 전체 공장·차종 대표성 없음 |
| 상세 분석 | ABC 중 A군 33개 | 중요 품목 선정 편향 존재 |
| 기간 | 6개월 | 장기간 계절·충격 추정에는 제한 |
| 일정 갱신 | 매 달력 주 | 30초 단위 신호가 아님 |
| 미래 전망 | 다음 10주 및 현재 주의 최종 주문 | 10주 firm 구간을 의미하지 않음 |
| 수집 | 매주 일요일 저장, ERP에서 덮어쓰던 계획의 이력 추출 | 일부 수집 설명에는 15주 추출, 분석 PBD는 10주로 구별 |
| 군집 | 7개 | 단일 공급사의 제한된 표본 |

출처: 위 대학 원문 §3–4, 특히 §4.1 및 §4.4.

해당 논문 공개 라이선스는 CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/). 논문의 자유 열람과 underlying dataset의 접근 권한은 별개이다. 78개/33개 품목의 실제 vintage×due-date 숫자 행렬, OEM 이름, 운송 요청/확인과 출하의 조인키, 도구 코드 저장소 및 그 라이선스는 not found. 그러므로 논문 그림의 데이터 근사치를 원본 데이터라고 배포하지 않는다.

### 3.2 측정 정의 및 수치의 활용

원문 Eq.(1)의 MFB(mean forecast bias):

$$
MFB_j=\frac{\sum_{t=1}^{n}x_{t,j}}{\sum_{t=1}^{n}x_{t,0}},\qquad j=0,\ldots,m.
$$

t=납품 대상 기간 인덱스, j=PBD(Periods Before Delivery; 납품 전 몇 기간인지), x_{t,j}=t를 대상으로 j기간 전에 받은 예측 수량[개], x_{t,0}=t에 대한 최종 주문량[개], n=평가 대상 납품 기간 수, m=최대 PBD. MFB는 무차원, 1이면 합계상 무편향, 1 초과는 총량 과대, 1 미만은 총량 과소이다. 분모 0 또는 vintage 누락은 본 구현에서 NA로 처리하고 실제로 존재하는 동일 비교 코호트만 사용한다. 사후 최종 주문값으로 누락 예측을 채워 실행 정책에 보여주는 것은 금지한다. 양의 편향과 음의 편향이 상쇄될 수 있으므로 정확도와 동일시하지 않는다. 출처: 위 논문 §4.3.

| 확인된 사례 결과 | 수량/분모 | 우리 판에서의 사용 |
|---|---|---|
| 한 품목 MFB 1.61–1.77, PBD 평균 1.71 | 각 PBD의 예측 합/최종 주문 합 | 일정 과대예측 스트레스 |
| cluster 3 MFB 1.3–2.4 | 6개 품목군, PBD 1–10의 보고 범위 | 지속 과대요구 스트레스 |
| cluster 5 PBD 5–10 평균 약 3배 | 1개 품목군 | 먼 시점의 과대예약 뒤 가까워질수록 과소로 전환하는 극단 |
| cluster 1,2 각각 10품목 | 비교적 무편향이나 편차 다름 | MFB만으로 안전한 예약으로 판정하지 않음 |
| 군집 크기 4,10,10,6,1,1,1 | 합 33개 | 세 개 군집은 단일 품목, 안정적 비율로 추정 금지 |

출처: https://phaidra.ustp.at/api/object/o%3A5175/download §4.3–4.4, Fig.3–4, Table 1. 여기서 overbooking은 **고객이 최종 주문보다 큰 예측을 제출하는 현상**이며 운송사가 트럭을 초과 예약했다는 관측이 아니다. 1.3~2.4는 모든 자동차 고객에 대한 신뢰구간도 아니고 1~10일 수치도 아니다. 주간 주문 자료를 시간별 차량 예약 오차로 변환할 실측 근거는 not found.

이것이 기존 일반 조사에 추가하는 가장 중요한 정량적 사실이다. 예측은 가까워지면 반드시 단조롭게 정확해진다는 가정을 지지하지 않는다. 편향은 확정 horizon의 길이와 별개이다. 단, 관측된 공급사 사례를 넘어선 인과 결론은 검증 전이다.

## 4. 공개 최적화 인스턴스와 해답 — 어떤 구성요소가 독립 비교 가능한가

### 4.1 Renault: 71개 산업 IRP 인스턴스, 해답, 실행 코드

Louis Bouvier, Guillaume Dalle, Axel Parmentier, Thibaut Vidal, “Solving a Continent-Scale Inventory Routing Problem at Renault,” Transportation Science 58(1), 131–151, 2024호(2023-10-31 온라인 출판), DOI https://doi.org/10.1287/trsc.2022.0342 .
공개 preprint: https://arxiv.org/abs/2209.00412 .

이 연구는 자동차 부품 자체가 아니라 부품을 납품한 뒤 회수된 **재사용 포장용기의 역물류** 문제다. Renault와 연구기관 협력으로 공개된 자료이므로 자동차 산업의 재고·운송 결합에 관한 강한 구조적 근거이지만, 인바운드 부품 주문·firm·forecast 원장으로 분류하면 안 된다.

| 자산 | 확보 방법/크기 | 권리·재현 제한 |
|---|---|---|
| 인스턴스 DOI 10.5281/zenodo.8177237 | https://zenodo.org/records/8177237 에서 instances.tar.gz, 83.2 MB, MD5 5a557a2edd50bb308bf955f754b22503 | Open 다운로드 표시 확인, 라이선스 세부 값 not found |
| 해답 DOI 10.5281/zenodo.8177271 | https://zenodo.org/records/8177271 에서 solutions.tar.gz, 13.8 MB, MD5 3c8c66e0a567c818b6f60443d0e9087f | Open 표시 확인, 데이터 권리 세부 not found; 최적해라고 단정 금지 |
| 실행 코드 | https://github.com/LouisBouvier/InventoryRoutingLNS.jl | MIT 표시, 의존성 별도; Gurobi 사용 논문 |
| 논문 및 하한 | https://arxiv.org/abs/2209.00412 , §7 및 알고리즘 절 | 사전 공개본; 코드와 정식 논문의 버전을 고정 |

Zenodo의 Rights/License 헤더는 확인했으나 텍스트에서 구체적 라이선스 값이 노출되지 않았고 API 접근도 실패했다. MIT는 코드 권리이지 산업 데이터의 권리가 아니다. 데이터 및 해답 파일의 재배포·게임 번들 포함·상업적 활용은 권리 확인 전 보류한다.

README는 전체 71개 인스턴스 실험과 단축 예제를 구분한다. 인스턴스는 평균 약 15–16개 depot(저장소 설명은 15, preprint 초록은 16), 600개 내외 고객, 30종 commodity, 21일 수평선, 여러 날에 걸친 route를 포함한다. 원문의 stop 제한 3개와 더 일반적인 10개 조건은 실험 설정으로 해석한다. 출처: https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://zenodo.org/records/8177237 ; https://arxiv.org/abs/2209.00412 §7.

재현 명령(공식 README 순서, 이번에는 실행하지 않음):

    git clone https://github.com/LouisBouvier/InventoryRoutingLNS.jl.git
    cd InventoryRoutingLNS.jl
    julia --project=.

Julia REPL:

    using Pkg
    Pkg.activate(".")
    Pkg.instantiate()
    include("test/run_example.jl")

전체 실험은 include("test/main.jl"). 데이터가 DataDeps 경로로 자동 다운로드된다고 README가 설명한다. 사내 오프라인 환경에서는 데이터와 의존 패키지를 사전 확보하고 권리·버전·hash를 확인해야 한다. 저자가 공개한 해답과 cost breakdown을 비교한다. 논문은 Gurobi로 LP/MILP를 풀며 90분 실행 제한의 계산 실험을 기술하므로, MIT 코드를 확보해도 무료 범용 솔버만으로 같은 성능이 보장되는 것은 아니다. Gurobi 필요 여부 및 라이선스는 로컬 실행환경에 맞춰 확인한다. 코드 실행 성공, 데이터 컬럼 단위 전수 검증, 공식 해답의 재계산 오차는 not found(미실행).

TAKT 적용: (1) 입고/출고 재고 보존, (2) 다품목 적재능력, (3) split delivery와 다일 운송의 비용, (4) 경로·재고 장부의 독립 산술 비교. Renault 모형은 부족·재고·운송 비용을 가지지만 TAKT 조립의 BOM 동시 충족, 라인 정지·작지 지각 원장과 같지 않다. 정답 해를 외부 validator에 넣어 계산하고, 그 문제의 목적함수와 우리 목적함수를 각각 분리한다. 산업 실제 예약기간·거절률·고장률·EDI 시계열을 검증하는 것은 불가능하다. 알려진 범위 제한은 계산 비용 및 역물류 특성이다. 실제 데이터 오류 목록은 not found.

### 4.2 Schenekemberg 등: 두 계층과 단·중기 fleet rental

Cleder M. Schenekemberg, Cassius T. Scarpin, José E. Pécora Jr., Thiago A. Guimarães, Leandro C. Coelho (2020), “The two-echelon inventory-routing problem with fleet management,” Computers & Operations Research 121, 104944.
논문: https://doi.org/10.1016/j.cor.2020.104944
2019 CIRRELT-2019-36 공개 기술보고서: https://www.cirrelt.ca/documentstravail/cirrelt-2019-36.pdf
저자 데이터/상세 결과: https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/

연구 배경은 석유화학 산업이고, 1계층에서 생산 투입재를 픽업하고 2계층에서 최종제품을 배송하며 차량 임대·세척·반납·재고를 공동 결정한다. 논문과 기술보고서의 정적 planning 문제이지 EDI 예약 이벤트 시뮬레이터가 아니다. 저자 페이지는 2E-IRPFM 및 2E-MDIRP 결과 XLS, 알고리즘 세부 결과 XLS, 인스턴스 ZIP 다운로드를 제공한다. 기술보고서는 추가 생성 인스턴스 총 256개, 3대 차량 기반 구조, 네 가지 임대/세척 고저 비용 조합을 기술한다. 숫자는 생성 실험이며 실제 OEM fleet 크기·비용이 아니다. 파일 byte 수, 현재 다운로드 성공 및 데이터/코드 재배포 라이선스는 not found. 원문은 확인했으나 ZIP을 해제하지 않았다.

우리 사례의 이점: 고정 노선의 부품량만 보고 트럭을 결정하는 정책과 달리 두 계층에서 같은 차량의 점유시간 및 계약 기간을 평가할 수 있다. 차량 임대와 실행 경로를 독립 결정으로 모델링해 희소능력을 평가한다. 석유화학 세척 비용을 자동차에 전용하지 않는다. 256개 데이터를 모두 최적해로 간주하지 말고 결과표의 feasible solution, lower bound, upper bound를 구별한다.

해답 비용 검증식(제안):

$$
g_{ref} = 100\,(C_{our}-C_{ref})/|C_{ref}|.
$$

C_ref=동일 목적함수에서 제공된 feasible reference 비용(비용 단위), C_our=우리 해의 재계산 비용. C_ref=0이면 NA, 최적해로 입증된 C_ref가 아닌 경우 g_ref는 상대차이이지 optimality gap이 아니다. 하한 L>0이 입증된 경우 (C_our-L)/L은 별도 보고한다. 용량 위반이나 수량 보존 위반이 있는 해를 낮은 비용이라는 이유로 채택하지 않는다.

### 4.3 동적·확률 IRP 및 온라인 IRP

| 자산/저자 | 접근 및 규모 | 검증 범위 | 라이선스·한계 |
|---|---|---|---|
| Coelho, Cordeau, Laporte, 2014, Computers & Operations Research 52, 55–67 | https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ 에 인스턴스 및 해답 링크; 2012 기술보고서 기반 단일 차량·단일 품목 | 단계별 공개 수요와 예측을 이용한 재고 보충/경로 | 건수, 크기, 라이선스 not found; 다품목 BOM 및 유한 다차량 예약 없음 |
| Coelho/Laporte 다품목 다차량 IRP | https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ 에 instances, solutions, XLS, README, C++ loader | 입력 어댑터 및 자원·재고 제약 | 건수·byte·라이선스 not found. 공급사 무한재고/재고비 0 변형 해답도 있어 혼합 금지 |
| Bertazzi, Chagas, Coelho, Laganà, Vocaturo (2025), Transportation Research Part C 170, 104892 | https://www.leandro-coelho.com/online-irp-algorithms/ 에 Archetti/Skalnes 인스턴스 상세 결과 링크 | real-time 수요공개, online vs offline 비교 | 논문 CC BY 4.0; 결과·인스턴스의 별도 권리, 실행 코드·파일 수/크기 not found |

Coelho 등 논문 DOI: https://doi.org/10.1016/j.cor.2014.07.001 . Bertazzi 등 논문 DOI: https://doi.org/10.1016/j.trc.2024.104892 . 공개 전문: https://iris.unical.it/retrieve/b1c2ca77-f2c1-481c-9c4f-afa55e981e17/Bertazzi%20et%20al.%20%282025%29.pdf . Bertazzi 논문의 초록 및 공개 서지에서 온라인 의사결정과 offline 최적해의 worst-case 비교를 확인했다. 그 경쟁비의 수치를 TAKT에 전용할 조건은 not found.

이 세 자료는 전부 저자 페이지에 공개 링크가 존재하는 상태이며 로컬 실행 검증이 완료된 상태는 아니다. static 원자료를 사용할 때 미래 전체 수요를 볼 수 있는 benchmark optimizer의 입력을 온라인 정책에 그대로 전달하지 않는다. 같은 이름의 인스턴스라도 단일 차량용 용량을 나눈 변형 및 공급사 재고조건을 변경한 변형을 구별한다. 참고: https://www.leandro-coelho.com/instances/inventory-routing/

### 4.4 Greif 등 공개 코드 — 수요 시나리오와 평균 정책 비교

Toni Greif, Louis Bouvier, Christoph M. Flath, Axel Parmentier, Sonja U. K. Rohmer, Thibaut Vidal (2024), arXiv preprint 2402.04463, “Combinatorial Optimization and Machine Learning for Dynamic Inventory Routing.”
https://arxiv.org/abs/2402.04463
코드: https://github.com/tonigreif/InferOpt_DSIRP

공개 README에는 Julia의 훈련·평가 스크립트, instances 디렉터리, Python 인스턴스 생성기, 평균 정책 평가 예시, horizon 6 예시가 있다. MIT 라이선스 표시. 논문은 동적 재고 갱신 후 보충과 경로 결정을 capacitated prize-collecting TSP로 환원하는 정책을 연구한다. 데이터 디렉터리의 전체 인스턴스 개수, byte 크기, 생성 데이터 별도 권리, 최종 저널 출판본은 not found. 학습 시간이 길 수 있다고 README가 경고한다.

최소 재현 경로: 저장소를 별도 작업공간에 clone하고 setup_environment.jl, evaluate_benchmark.jl의 README 예시부터 실행한다. 학습 정책을 도입하기 전에 동일 instance_id와 test demand에 mean 정책을 비교군으로 사용한다. 실험 horizon, seed, Julia Manifest, solver 설정을 기록한다. 이것은 평균 예측만 사용하는 정책과 시나리오 정책 비교의 참고 구현이다. 우리 BOM·차량 예약·트럭과 도크의 공유 자원은 구현돼 있다고 확인하지 못했으므로 독립 요소 검증에만 활용한다. 실제 코드 결함 목록, 실행 검증 결과 not found.

### 4.5 공개 후보이지만 채택 보류: 용량손실 및 밀크런

- Teodor Gabriel Crainic, Guido Perboli, Walter Rei, Mariangela Rosano, Veronica Lerma (2024), European Journal of Operational Research 314(1), 152–175, DOI https://doi.org/10.1016/j.ejor.2023.09.003 . 연구와 가장 가까운 예약 불이행 생성기 후보는 검색 색인에서 https://bitbucket.org/orogroup/capacity-planning-with-uncertainty-on-contract-fulfillment/ 로 확인되었다(기존 일반 보고서 링크 orgroup과 철자 차이). 해당 색인의 설명은 논문 인스턴스 생성기이다. 그러나 저장소 디렉터리 표시 실패와 직접 열기 실패가 있었으므로 생성기 파일·실행 명령·버전·데이터 수·라이선스는 not found. 저장소가 정상 다운로드되었다고 말하지 않는다. 실험의 용량손실 조건은 논문 기반 모델 가정이며 실측 OEM 운송 거절률이 아니다.
- Julian Baals, Simon Emde, Ola Jabali (2026), Transportation Science 60(4), 652–674, https://doi.org/10.1287/trsc.2025.0189 . 70개 realistic 테스트와 62개 최적해 보고, online appendix 안내까지 확인. 원본 70개 파일 및 코드, 라이선스는 not found. 기존 조사와 같은 결론이므로 새 독립 데이터 확보로 세지 않는다.
- ALNS-RFE, https://github.com/xyz20260707/ALNS-RFE : 자동차 milk-run 계획, 품목 비례 조정과 용기단위 픽업 연구의 코드·instances·실험결과를 제공한다고 공개 검색 색인 README가 설명한다. C++17, 품목별 용기당 수량, 용기 부피, 차량 용량, 거리·시간, 최대 투어시간을 포함하는 구조가 적합하다. 하지만 직접 열기는 cache miss였고 검색 결과의 저장소 목록에는 LICENSE가 보이지 않았다. 저자·출판처·확정 DOI·인스턴스 수·크기·라이선스는 not found. 따라서 이 후보는 검증된 오픈소스로 분류하지 않고 라이선스와 원문 확보 후에만 채택한다.

## 5. 대회 및 공개 동적 환경 — 정보 공개 시점의 검증

### 5.1 EURO Meets NeurIPS 2022 Vehicle Routing Competition

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, “The EURO Meets NeurIPS 2022 Vehicle Routing Competition,” Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220:35–49. PMLR 인용 페이지는 2022, PDF 표제 및 저작권은 2023으로 표기한다.
서지: https://proceedings.mlr.press/v220/kool23a.html
전문: https://proceedings.mlr.press/v220/kool23a/kool23a.pdf
대회: https://ortec.github.io/euro-neurips-vrp-2022/
원본 도구: https://github.com/ortec/euro-neurips-vrp-2022-quickstart

| 항목 | 논문 및 공식 저장소의 설명 |
|---|---|
| 공개 static data | 250개 익명화된 미국 식료품 배송 인스턴스 |
| 규모 | 공개 데이터 200–900 고객; 일반 문제 페이지의 범위는 200–1,000 고객 |
| dynamic 생성 | static 고객군에서 epoch마다 100개 요청 샘플링 후 불가능 시간창 제거 |
| 공개 시점 | 1시간 epoch, 인스턴스에 따라 5–9개 epoch |
| 형식 | VRPLib, 실제 도로 기반 비대칭 이동시간 행렬 |
| 환경 | Python environment.py, controller.py, solver.py, HGS-VRPTW C++ baseline |
| 대회 held-out | 최종 단계 100개 hidden 인스턴스; 현재 파일 공개 여부 not found |
| 권리 | 코드 MIT, 데이터 CC BY-NC 4.0 |
| 크기 | 전체 archive byte 크기 not found |

출처: 논문 §2–3 및 공식 quickstart README. 데이터 비상업적 이용 조건: https://creativecommons.org/licenses/by-nc/4.0/ . 상용 TAKT나 유료 제품의 테스트 데이터로 바로 묶어 배포하지 말고 비상업 연구 범위 및 권리 확인을 전제로 한다.

공식 설치 및 예제(원문 README의 명령):

    git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
    cd euro-neurips-vrp-2022-quickstart
    virtualenv -p python3.8 env
    source env/bin/activate
    ./install.sh
    python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh

정적 실행은 --static을 추가한다. 실제 설치·컴파일·실행 결과는 not found(미실행). 보안/재현을 위해 설치 스크립트를 실행 전 읽고 커밋 및 의존성 버전을 고정한다.

### 5.2 대회 문제를 TAKT와 혼동하지 않는 조건

논문의 문제정의에서는 한 차량 경로 R의 고객 수요합이 용량 Q 이하이고, 서비스 시작시각 a_i가 시간창 [e_i,l_i] 안이어야 한다. 목적함수는 도로 운전시간의 합이며 차량 대수, 서비스시간, 대기시간은 목적함수에 포함되지 않는다. 차량 수에는 상한이 없다. 수식은 논문 §2 문제 정의를 기호화한 것이다:

$$
\sum_{i\in R}q_i\le Q,\quad e_i\le a_i\le l_i,\qquad
\min\sum_R\sum_{(i,j)\in R}D_{ij}.
$$

D_ij=도로 이동시간[초], q_i=고객 수요[데이터의 적재 단위], Q=동일 단위 차량 용량, a_i/e_i/l_i=[초]. 서비스시간 s_i 및 이동시간으로 다음 방문 가능시각을 계산한다. 출처: https://proceedings.mlr.press/v220/kool23a/kool23a.pdf §2.

**특히 차량 수 무제한과 시간창 위반 불허라는 차이는 중대하다.** 이 데이터는 대기 대 출발의 정보가치, 미래 정보 차단, 동적 환경 인터페이스를 검증하는 데 적합하지만 희소한 트럭을 두 공장 간에 배정하는 정책의 경제성은 검증하지 못한다. 대회의 최종 랭킹이나 운전시간을 우리 비용·OTIF의 기대 개선량으로 해석하면 안 된다.

대회에서 얻을 수 있는 재현 방법: 정책에 현재 공개된 request만 전달하고, 환경은 다음 epoch의 비공개 주문을 보유한다. 미래 주문을 변경했을 때 현재까지 동일한 action이 나오도록 검증한다. 한 시간은 TAKT에서 120틱이지만, 대회는 1시간의 공개 주기를 가진 하루 안의 배송 문제이다. 이 변환이 OEM의 EDI 갱신 빈도 1시간을 뜻하지 않는다.

### 5.3 공개 참가자 코드

OptiML 팀의 https://github.com/N-Wouda/Euro-NeurIPS-2022 는 최종 종합 2위(공식 README 랭킹), 정적 1위/동적 3위에 해당하는 참가자 구현이다. README의 dynamic simulate 전략은 미래 요청을 여러 번 샘플링하고 현재 필수 출발 요청과 함께 묶이는 빈도를 사용해 보류 여부를 판단한다. 출처: https://github.com/N-Wouda/Euro-NeurIPS-2022/blob/main/README.md ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 팀 저장소의 라이선스 및 독립 실행 검증, 파일 byte 규모는 not found. quickstart의 MIT 라이선스를 팀의 모든 코드에 자동 적용하지 않는다.

TAKT에서는 이런 접근을 미래 실제 수요가 아니라 현재 얻을 수 있는 forecast 시나리오를 샘플링하는 비교 후보로만 참고한다. 원본 동적 목적이 단순 운전시간이며 차량 무제한이라는 제한을 유지한 상태에서 먼저 원본 문제를 재현한 뒤 제한 fleet 버전을 별도 fork/adapter로 명명한다. 비교 결과를 대회 정식 점수라고 표현하지 않는다.

## 6. 재사용 자료의 증거 행렬 및 공백

표에서 O=직접 검증 가능성이 있는 자산, △=변형 또는 사례 수준의 간접 근거, —=자료의 해당 범위 밖. 실제 로컬 실행 성공을 뜻하지 않는다.

| 자산 | firm/forecast 코드 | vintage 편향 | 물리 포장 | 예약 확인 | 미래 차단 | 제한 fleet/재고 | 공장 정지 |
|---|---|---|---|---|---|---|---|
| Volvo DELFOR/DELJIT | O | — | △ | — | △ | — | — |
| Volvo ATLAS | — | — | O | O(명세) | △ | — | — |
| Nurgazina 사례 | △ | O(집계) | — | — | △ | — | — |
| Renault IRP | — | — | O | — | — | △(재고/운송) | — |
| 2E-IRPFM | — | — | △ | — | — | O(임차/재고) | — |
| 동적 IRP/Greif | — | △(생성) | — | — | O | △ | — |
| EURO–NeurIPS | — | — | △ | — | O | —(차량 무제한) | — |
| Crainic 생성기 | — | △ | △ | △ | △ | △(능력손실) | — |

직접 출처는 §2–5의 해당 자산 URL. 이 표는 연구자의 증거 적용범위 판정이다.

특히 다음 공백을 명시한다.

| 대상 판 | 실제 EDI 원장+booking/tender+실행 로그가 조인된 공개 데이터 | firm 길이·동결 위반·예측오차·승인량 분포 |
|---|---|---|
| BMW Leipzig/Regensburg | not found | not found |
| Škoda Mladá Boleslav | not found | not found |
| Toyota-area Mikawa | not found | not found |
| Hyundai Asan | not found | not found |
| BMW Spartanburg | not found | not found |

공개 자료 검색에서 확인하지 못했다는 결과이지 해당 자료가 회사 내부에 존재하지 않는다는 단정은 아니다. Volvo 예제와 Renault 역물류를 어느 대상 공장의 실측 자료라고 부르지 않는다. 신뢰할 수 있는 보정에 필요한 최소 정보는 §1.2이며, 특히 예측 vintage가 없다면 최종 주문만으로 역사적 예약 결정의 정보집합을 복원할 수 없다. 이 점은 Nurgazina 등 사례의 ERP 이력 덮어쓰기 문제와 직접 연결된다: https://phaidra.ustp.at/api/object/o%3A5175/download .

## 7. 재현 가능한 TAKT 시험 계획 — 공개 정답에서 자체 판정까지

본 절의 시간·수량·비용·시드는 모두 **연구자 제안 또는 합성 시험 정답**이며 업계의 실측 범위가 아니다. 사용자 요청에 따른 시험 설계이며 시뮬레이터 코드 자체를 바꾸거나 실행하지 않았다. 기존 일반 보고서의 정책 비교를 그대로 반복하는 대신 외부 자료로 판정할 수 있는 세 층의 검증을 제안한다.

### 7.1 L0: 독립 fixture와 parser 계약

원본 예제의 의미를 검증하는 fixture와 내가 만든 합성 이벤트를 구별한다. 원본 Volvo 예제는 실제 날짜·수량을 해석하되 전문을 재배포하지 않는다. 다음 합성 CSV는 공개 원문과 무관한 독자적 데이터다. 시간 단위는 틱, qty는 개; 각 이벤트는 같은 shipment scope를 참조한다. 발행과 수신은 단순 fixture에서는 같다고 가정한다.

    event_id,received_tick,due_tick,type,qty,unit,ref
    e01,0,2880,forecast,120,each,S1
    e02,120,2880,forecast_replace,100,each,S1
    e03,240,2880,firm_replace,80,each,S1
    e04,240,2880,material_authorization,100,each,S1
    e05,300,2880,booking_request,4,pack,B1
    e06,360,2880,booking_confirm,3,pack,B1
    e07,480,2880,shipment,60,each,B1
    e08,960,2880,receipt,60,each,B1

별도 fixture 설정: 1포장=20개, 총중량 30kg, 0.1m³; 운송사 응답은 이 합성 프로파일에서 명시적인 부분 승인량을 제공한다고 가정한다. 실제 IFTMBC 일반 규격이 이 형태를 항상 제공한다는 주장이 아니다.

| 시점 이후 | 기대값 |
|---|---|
| 0 | 예측=120, firm=0, 예약 확정=0 |
| 120 | 예측=100, 220 금지 |
| 240 | 이 합성 전체 대체 규칙에서 firm=80, forecast=0, 자재승인=100 별도; firm+forecast=80 |
| 300 | 요청 4포장(120kg, 0.4m³), 승인 0 |
| 360 | 승인 3포장(90kg, 0.3m³), 미결/거절 1포장 |
| 480 | 60개 운송 중, 동일 요청의 재전송에도 출하 중복 없음, 요구 중 20개 미출하 |
| 960 | 60개 입고, 동일 송장 재전송에도 60 유지, 20개 추가 요구 |

실험의 변형: e03의 action을 firm_partial로 바꿔 80 firm + 20 forecast가 되는 별도 fixture를 만든다. 같은 수량이어도 전체 대체인지 부분 수정인지에 따라 결과가 달라져야 한다. 발행시각이 빠르지만 수신이 늦은 이벤트, 동일 ID 재전송, 기한과 다른 출하일 qualifier, 예약의 취소, 포장 단위 불일치, 3개 승인에 4개 출하 요청, 승인 이전의 ASN, 동일 차량에 두 개 승인, ETA 이후 입고 등을 음성 테스트로 추가한다. 출하 후 예약 취소가 물리 재고를 지워서는 안 된다.

검증 근거: https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/delivery-schedule-and-mrl/volvo-delfor-d04a-2-2-implementation-guideline.pdf ; https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/transport-and-distribution/volvo-atlas-iftmbf-d98b.pdf ; https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/transport-and-distribution/atlas-transportbookingconfirmaton-vt0085v1-1.pdf .

### 7.2 L1: 외부 benchmark의 원본 문제 검증

먼저 원본 문제와 우리 문제를 구별한다. 변환 전후 인스턴스의 해시와 단위표를 기록한다.

| 실험 | 기준 | held-out | 사전 정답/실패 기준 |
|---|---|---|---|
| EDI | Volvo DELFOR 첫 사례 + 자체 fixture | extended supply chain 및 JIT 사례 | 표에 정의한 필드와 수량 의미를 하나라도 잘못 분류하면 실패 |
| 동적 요청 | EURO 공식 controller 및 baseline | 공개 파일명 hash로 사전 고정한 미사용 인스턴스 집합 | 원본 feasibility checker 실패, 미래 주문 변경 전 action 차이 발생 시 실패 |
| 산업 IRP | Renault 단축 예제와 공식 solution | 71개 중 사전 잠금한 일부 인스턴스 | 제공 해의 재고/적재/비용 재계산 불일치가 설명되지 않으면 실패 |
| 제한 fleet | 2E-IRPFM에서 작은 구조 및 결과표 | 더 큰 구조 또는 미사용 비용 조합 | 동일 계약 조건에서 임대/운송/재고 장부 불일치, 자원 초과 시 실패 |
| 확률 IRP | Greif mean 및 Coelho 공개 자료 | 미사용 수요 시드/패턴 | 동일 관측에 미래 숨김 실패, 확률 정책과 기준 비교 불가능 시 실패 |

출처: §2–5에 명시한 원본 저장소와 논문. 실행 전 라이선스가 불명인 데이터를 상업 환경에 넣지 않는다. 원본의 MILP 솔버를 대체한 경우 같은 목적함수에서 정확히 해답을 재계산하되, 시간 한도와 최적성 증명 여부가 달라질 수 있음을 명시한다. 동적 경로의 공개 파일 선정은 예를 들어 SHA-256(고정 상대경로) 사전 정렬 후 80/20 split으로 한다. 이 비율은 제안값이며 원 대회 hidden test를 확보한 것으로 간주하지 않는다. 비슷한 날짜/지역 인스턴스가 공유되는지 확인해 가능하면 그룹 분할한다.

### 7.3 L2: 예약 결정을 겨냥한 작은 완전열거 benchmark

외부 연구에서 바로 얻을 수 없는 질문(예측량의 예약이 다른 확정 화물을 밀어내는가)을 작은 합성 문제로 고립시킨다.

t=0에서 트럭 슬롯 2개가 t=120에 사용 가능; 각 슬롯의 용량 1포장. 현재 firm 1포장 F, 아직 확정되지 않은 예측 1포장 P, 미래 새 firm 요청 N의 발생 여부가 t=60에 밝혀진다. P와 N은 실제로 같은 물량일 수도 있는 케이스를 별도 마련하되 이 기본 케이스는 서로 다른 요구다. F는 반드시 보호하고, 나머지 1슬롯에 대한 예약 규칙만 비교한다. 슬롯을 넘으면 초과 수요는 외부 급송 또는 지연이며 자원이 저절로 생성되지 않는다.

기본 모형: F를 제외한 미래의 추가 수요 X[슬롯]에 대해 t=0에서 b∈{0,1} 예약한다. 예약비 r[비용/슬롯], 미사용 비용 c_o[비용/슬롯], 확보 부족에 따른 급송/지연의 대용 비용 c_u[비용/슬롯]. 시나리오 ω의 확률 p_ω, 용량 미이행률은 기본 시험에서는 0, 확장 시험에서는 별도 사건 A_ω∈{0,1}.

$$
J(b)=rb+\sum_\omega p_\omega\{c_o[bA_\omega-X_\omega]_++c_u[X_\omega-bA_\omega]_+\}.
$$

여기서 [z]_+=max(0,z). 비용 단위는 모두 합성 비용 단위이고, b=차량 슬롯 수, X=추가 운송 슬롯 수, A=해당 예약을 실행할 수 있는지의 지시자이다. 본 식은 단일 슬롯 fixture 정의이지 Crainic의 원문 최적화식을 그대로 인용한 것이 아니다. 계약 이행 불확실성의 구조적 근거: https://doi.org/10.1016/j.ejor.2023.09.003 .

합성 예제 r=2, c_o=3, c_u=10, X=1의 확률 p, X=0의 확률 1-p, A=1일 때:

$$
J(0)=10p,\qquad J(1)=2+3(1-p),\qquad J(1)<J(0)\iff p>5/13.
$$

p=0.2이면 J(0)=2, J(1)=4.4로 예약하지 않는 것이 정답. p=0.8이면 J(0)=8, J(1)=2.6으로 예약하는 것이 정답. p=5/13이면 동률이며 두 선택 허용. 알려진 F 슬롯에 대한 보호가 깨지거나 비용 산식이 정답과 다르면 구현 실패. 이후 A=0인 경우를 추가하여 승인과 실제 이행이 다를 수 있음을 시험한다. 이 값들은 산업 평균이 아니다.

작은 문제에서 exhaustive enumeration을 독립 Python/TypeScript 코드로 계산하고, 같은 입력을 TAKT 예약 엔진에 보내며 두 결과를 비교한다. 외부 라우팅 솔버가 반환한 해를 정답이라고 가정하지 않는다. 공장 정지 및 지각은 아래 L3에서 직접 계산하고 c_u를 다시 더해 중복 비용을 발생시키지 않는다.

### 7.4 L3: paired run으로 예측의 추가 가치를 평가

비교의 핵심은 현재 가동 기준판과 실제 정보가 같은 팔을 유지하는 것이다.

| 팔 | 입력 및 행동 |
|---|---|
| B0 | 기존 가동 기준판 그대로, 현재 가시성 기록 |
| B1 | 확정 요구만 이용, 기존 배차 |
| B2 | 확정 요구만으로 선예약, B1과 동일 배차 순위 |
| Pmean | B2 + 현재 forecast 평균으로 잠정 용량 예약 |
| Pscenario | B2 + 현재까지 확보한 예측 vintage/시나리오로 예약하고 재계획 |
| Oracle | 미래 전체 수요를 아는 상한 진단, 운영 정책 제외 |

동일 수요/초기재고/초기 예약/운송·고장·교통 난수·차량 수를 유지한다. 외생 이벤트는 event-keyed RNG 또는 별도 스트림을 사용한다. 다른 팔의 행동 횟수 때문에 고장 난수 순서가 바뀌어서는 안 된다. 예약 가능한 용량과 실제 배차 용량을 별도로 계측한다. 현물 차량을 허용하는 경우 동일 계약·가격·가용 한도 및 정보조건을 모든 팔에 적용한다. 파라미터와 시드를 잠근 뒤 held-out 결과를 본 뒤 다시 조정하지 않는다.

합성 예측 스트레스 조건(실측이 아님):
- 중립: 예측 편향 계수 1.0.
- 지속 과대: 1.3, 2.4.
- 먼 horizon에서 3배 과대 후 근거리 1 미만으로 전환하는 합성 패턴.
- 불규칙 revision 및 확정 이후 예외 수정, 운송사 부분 승인, 예약 후 용량손실.
- 예측이 없어도 충분한 차량 조건을 negative control로 둔다.

위 수치의 선정 근거는 Nurgazina 사례의 **주간** MFB 범위이며 8.6일 판의 직접 보정이 아니다: https://phaidra.ustp.at/api/object/o%3A5175/download . 각 계수는 단일 관측 편향을 생성하는 스트레스 입력으로 사용하고 실제 empirical quantile이라고 부르지 않는다. 단순 곱셈 예측에서는 현재 시각에 알려진 계획량에 계수를 곱하며, 최종 실제 수요에서 역산한 예측을 정책에 보여주지 않는다. 동일한 사전 계획 생성기에서 미래 실제 오차와 공개 revision을 별도 난수로 생성한다.

시드 설계 제안: Leipzig 훈련 15쌍(4101–4115), 잠금 검증 30쌍(4201–4230), held-out Škoda 30쌍(4301–4330). 추가 Mikawa, Asan, Spartanburg는 별도의 구조 일반화 확인. 기존 프로젝트 판정 계약이 있으면 시험 전 우선한다. 시드 범위 및 실제 실행 가능 여부는 코드에서 확인해야 한다. 모든 팔은 24,780틱(Leipzig 기준)을 평가하며 다른 판의 horizon은 해당 기준판에 맞춘다. 장기 예측은 판 시작 전 이미 존재한 초기 예약과 출하의 상태를 일관되게 제공한다. 29/40대 희소성 후보는 내부 측정의 설정에서 가져온 민감도 선택이며 실제 OEM 차량 수가 아니다.

### 7.5 판정 지표와 장부 오류 방어

예측과 예약의 수량을 물리 단위별로 측정한다. r_{bk}=요청량, c_{bk}=승인량, u_{bk}=실제 사용량(동일한 슬롯 또는 포장 단위). b=예약 키, k=서비스 버킷. 현재 유효 revision만 합산한다.

$$
R_{confirm}=\frac{\sum c_{bk}}{\sum r_{bk}},\qquad
R_{use}=\frac{\sum u_{bk}}{\sum c_{bk}}.
$$

분모 0은 NA. 최초 요청→승인까지의 전환과 수정 후 유효량 기준을 각각 집계한다. 승인되지 않은 급송을 u에 섞지 않고 별도 집계한다. 차량 시간과 부품 수를 혼합하지 않는다. 수량 가중 비율 외에 booking ID 단위 응답률·시각별 capacity 점유도 기록한다. 실제 OEM 통계 또는 보편 표준 공식이 아니라 본 평가의 제안 정의이다.

유한 수평선의 완료 시 지각비 문제는 외부 벤치마크가 직접 해결하지 못하므로 프로젝트 원장 정의에 맞춰 독립 계산한다. H=평가 종료틱, o=유효 작지, q_o=작지 전체 수량[개], d_o=납기[틱], C_o=완료틱(미완료 +∞), k_o=단위 지각률[비용/(개·틱)]. 기존 비용은 완료된 작지의 지각만 청구한다. 동일 과금 정의에서:

$$
C_{late,H}=\sum_o k_o q_o[\min(C_o,H)-d_o]_+.
$$

작지의 release≤due를 가정하고 시작 이전부터 지각된 작지는 동일 초기원장을 차감하는 방식으로 기간 증가분만 집계한다. 부분납품 잔량 과금이라면 다른 정의가 필요하다. 기존 완료 지각비에 더할 경우 미완료 항목의 종료 보정분만 추가한다. 종료 후 미래 비용을 실발생으로 계상하지 않는다.

$$
OTIF=\frac{\#\{o:0\le d_o\le H,\ C_o\le d_o\}}{\#\{o:0\le d_o\le H\}}.
$$

사용자 정의 작지 정시율, 분모 0은 NA. 미완료는 실패. forecast 수정 때문에 채점 코호트의 실제 due를 바꾸지 않는다. 이는 일반 산업 실물 OTIF 정의와 같다고 주장하지 않는다.

paired 차이 d_s=C_{P,s}-C_{B,s}, s=시드 짝. 표본 평균 및 95% t 구간:

$$
\bar d=\frac{1}{n}\sum_s d_s,\quad
s_d^2=\frac{\sum_s(d_s-\bar d)^2}{n-1},\quad
CI=\bar d\pm t_{0.975,n-1}\frac{s_d}{\sqrt n}.
$$

각 C는 보정 지각비를 포함한 동일 원장. 정시율 차이(퍼센트포인트), 공장별 정지틱, 미완료 지각량, 예약 취소/미사용, 승인 실패·법규 위반·차단 작지를 같이 기록한다. t구간은 독립 시드 짝 및 근사적 표본평균 가정에 기반한 제안 분석이며 필요시 시드 짝 단위 bootstrap 및 개별 차이를 함께 보고한다.

판정 계약 제안(사전 승인 전 예시): Pscenario 대 B2를 주 비교로 하고 Pmean 대 B2, Pscenario 대 Pmean은 메커니즘 비교로 둔다. 검증 및 held-out 둘 다에서 평균 상대 보정비용 차이 CI 상한<0, 정시율 차이 CI 하한≥−0.5%p, 신규 법규 위반/차단 작지=0을 채택 기준으로 제안한다. 비열등 한계는 산업 표준이 아니라 이 보고서의 임시 시험 설정이며 기존 계약을 우선한다. 여러 비교의 채택 주장은 사전 지정한 다중비교 절차를 따른다.

무효 조건과 반증 조건을 분리한다.

| 결과 | 판정 |
|---|---|
| L0/L1/L2의 의미·수량·비용 정답 불일치, 미래 이벤트 누출, 이중 예약 | 구현 무효 |
| 동일 seed 외생 스트림이 팔마다 달라졌음 | 비교 무효 |
| held-out 보정비용 차이 CI 하한>0 또는 정시율 차이 CI 상한<비열등 한계 | 개선 가설에 반대되는 증거 |
| CI가 0을 포함하거나 정시율 불확실성이 허용한계를 넘나듦 | 증거 부족, 채택 보류 |
| 원래 완료 장부에서만 개선되며 보정 장부에서 악화 | 종료 편향 원인 분석, 채택 보류 |
| forecast 예약이 확정 요구를 밀어내어 새 재료부족·차단 또는 법규 위반을 만듦 | 정책 계약 위반 |
| Pscenario가 Pmean보다 일관되게 나쁘거나 계산비용 포함 추가가치 없음 | 복잡한 정책의 도입 근거 부족 |
| 여유 차량 조건에서 아무 차이 없음 | 오류로 보지 않음; 희소성 조건 의존의 증거 |

위 실험 설계의 외부 참고는 https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; https://doi.org/10.1016/j.cor.2020.104944 ; https://doi.org/10.1016/j.trc.2024.104892 ; https://doi.org/10.1016/j.ejor.2023.09.003 . 수치 판정 한계와 종료 지각비는 프로젝트 자체 정의/수학적 도출이며 직접 산업 표준의 근거는 not found.

## 8. 재현성 패키지를 관리하는 방식과 연구 한계

제안 manifest 필드: evidence_id, resource_type, origin_url, DOI, author, publication_year, venue, retrieved_at, version, source_sha256, reported_md5, file_bytes, licence_code, licence_data, permitted_use, original_or_synthetic, transformation_hash, units, time_window_semantics, visibility_rule, reference_solution, feasibility_check, run_command, solver_version, timeout, actual_execution_status, known_limitations. 원본은 권리 허용 범위 안에서 별도로 보존하고 Git에는 URL, hash, 독자적으로 작성한 fixture 및 adapter만 넣는다. 데이터 권리 불명은 허용으로 간주하지 않는다.

실험 산출물: frozen baseline SHA, 판 설정 hash, 시드 및 외생 stream hash, 각 공개 이벤트의 received_at, 정책이 본 observation hash, 예약 request/response/실행 연결, 최종 상태와 원장, reference solution 재계산 보고서, 실행 명령 및 환경. 같은 파일을 여러 번 읽거나 시간이 다른 revision을 합산하는 문제는 event_id와 scope를 이용한 단위시험으로 막는다.

확립된 것: 메시지 프로파일 및 구체 예제의 의미(Volvo), 대회 문제의 제약과 공개 시점, 특정 공개 산업 IRP의 크기·접근 방법, 해당 연구가 보고한 forecast 편향. 사례 수준: Nurgazina의 33품목, Renault 포장 역물류, 석유화학 fleet rental, 미국 식료품 배송. 검증 전 제안: 이를 기반으로 한 TAKT의 forecast booking 정책 및 수치 판정 계약. not found: 다섯 대상 공장의 실제 연결된 EDI-예약-실행 데이터, 구형 VDA 실제 거래 fixture, 일부 데이터 라이선스와 공개 패키지의 현행 실행 검증, 원본 empirical forecast error distribution, 운송 booking conversion 및 carrier rejection distribution.

이 보고서는 조사 원문을 확장했으며 외부 코드 다운로드·실행·우리 판 시뮬레이션 실험·실제 기업 파라미터 보정을 수행하지 않았다. 따라서 "검증된 정책"이 아니라 **무엇을 독립 검증할 수 있고 무엇은 여전히 검증하지 못하는지**를 명시한 자료 확보·재현 계획이다. 향후 실측이 필요하면 OEM/LSP의 동의하에 동일 납품 버킷의 예측 vintage, firm 전환/예외 변경, 포장 master, 요청/승인/실행, 실제 작업 정지·비용을 시간과 조인키를 보존하여 익명화해야 한다.

## 9. 최종 표 — 공개 데이터·벤치마크·오픈소스 시각이 우리 사례에 바꾸는 것

| 우리 사례에 대한 권고 | 지원 원문 URL |
|---|---|
| 동일 메시지의 firm/forecast/material authorization을 구분하고 실제 예제로 golden test | https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/delivery-schedule-and-mrl/volvo-delfor-d04a-2-2-implementation-guideline.pdf |
| 실제 출하지, 납품점, 호출 종류를 버전별 adapter로 검증 | https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/volvo-deljit-d04b-implementation-guideline.pdf ; https://www.odette.org/resources/digital-messaging |
| 부품 수 대신 포장수·kg·m³ 및 참조 ID로 운송예약의 요청/확인을 분리 | https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/transport-and-distribution/volvo-atlas-iftmbf-d98b.pdf ; https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/transport-and-distribution/atlas-transportbookingconfirmaton-vt0085v1-1.pdf |
| 예측 이력 저장 및 MFB/lead time별 과대·과소 스트레스; 수치는 주간 사례로만 사용 | https://doi.org/10.1016/j.procs.2022.01.304 ; https://phaidra.ustp.at/api/object/o%3A5175/download |
| Renault 인스턴스+해답+MIT 코드로 다품목 재고·운송 계산을 별도 검증; 데이터 권리 확인 후 사용 | https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://doi.org/10.1287/trsc.2022.0342 |
| 차량 무제한 대회는 미래 누출 검증에만 쓰고, 희소 fleet은 2E-IRPFM으로 별도 시험 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ ; https://doi.org/10.1016/j.cor.2020.104944 |
| mean policy와 scenario policy를 동일 관측/수요 시드에서 비교 | https://github.com/tonigreif/InferOpt_DSIRP ; https://arxiv.org/abs/2402.04463 ; https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ |
| 용량 예약 실패를 별도 사건으로 모델링하되 확인되지 않은 생성기나 비율을 임의 전용하지 않음 | https://doi.org/10.1016/j.ejor.2023.09.003 ; https://bitbucket.org/orogroup/capacity-planning-with-uncertainty-on-contract-fulfillment/ (파일 접근 미확인) |
| 자체 작은 완전열거 정답, paired held-out, 종료 지각비 보정으로 정책 채택 검증 | https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; https://doi.org/10.1016/j.trc.2024.104892 ; 종료 보정 및 판정한계는 프로젝트 정의에서 도출한 제안(직접 산업 표준 not found) |
