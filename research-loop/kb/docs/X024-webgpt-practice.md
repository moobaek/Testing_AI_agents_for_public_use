---
id: X024-webgpt-practice
question_id: X024
domain: dispatch-loading
source: webgpt-practice
title: 동시 배차의 군집 쏠림 억제
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #24 — 개별 점수의 문제가 아니라 여러 차량이 같은 부족 신호에 동시에 반응하는 구조가 쏠림을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X024 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X024 — 현장 실무·표준·벤더에서 본 동일 스냅샷 배차 쏠림: 예약, 운송 확정, 가시성 및 재검증

- 조사일: 2026-11-28
- 조사 방법: 일반 채팅에서 공개 웹 검색, 표준 발행 기관·OEM·벤더·운영 사례·공개 소스 조사. Deep Research 미사용.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt.md (master, 읽은 blob SHA 1d111e1874d7497f4c8abc2de9a7ee9821edd3cc). 이미 다룬 LSQ/Tidal Water Filling(TWF)의 정리·대규모 큐 수학·기존 시뮬레이터 목록을 재전개하지 않고, 이 보고서는 실무의 상태 전이, 계약, 운영 계측, 구현 방식 및 재현 절차를 추가한다.
- [표준] 발행기관이 명시한 표준·권고·지침(법규와 구분), [구현] 제품 문서에 기술된 기능, [실측] 해당 운영 사례의 측정, [시험] 해당 연구의 실험, [유도/제안] TAKT에 적용할 자체 수식·설계, [미검증] 현행 엔진에서 확인해야 하는 주장. 보편적인 관행이라는 말 대신 실제 문서화된 구현을 제시한다. not found는 이번 조사에서 직접 근거를 확보하지 못한 사항이다.
- 프로젝트 조건: EU-LEIPZIG 24,780틱, 1틱=30초, 약 8.6일; 공장·품목별 수량 재고, 모든 필요 부품이 충족되어야 하는 조립 배치, 기존 정지/지각/차량/재고 등 장부, 동일 시드 짝비교와 법규 조건을 유지한다. 근거는 잠정 내부 브리프 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 첨부 00-PROJECT-BRIEF.md와 기존 보고서의 설명을 사용하며 실제 엔진 구현을 조사·실행하지는 않았다.

## 1. 결론: 현장에서는 점수보다 먼저 예약의 계약을 설계한다

**점수가 정확해도 쏠림은 가능하다. 그러나 현재 TAKT에 그 결함이 있는지는 not found.** 핵심은 출고 가능한 물량, 목적지에 약속된 도착, 트랙터·트레일러 및 도크 시간의 예약이 다음 결정에 보이는지다. 물류 벤더의 실무 모델은 공급-수요 연결(예약), 운송 제안(tender), 수락, 실제 작업과 수취를 별도 취급한다. Kubernetes의 스케줄러도 선택과 확정 사이에 예약을 둔다. 이들 구현이 우리 엔진과 동일한 문제를 해결했다는 뜻은 아니며, 상태 모델과 경쟁 방지의 구체적 참고 사례다.

| 실제로 문서화된 구현 | 현장에 적용할 원칙 | 근거 |
|---|---|---|
| Oracle Inventory의 공급-수요 예약 | 동일 물리 재고를 별도 작지에 재할당하지 않음 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/reservations.html |
| VDA 자동차 운송 주문/확인 | 요청과 확정은 다른 업무 사건 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 |
| Oracle OTM 정차점 예약 | 계획 ETA와 약속 시간 및 실제 도착을 분리하고 다음 정차점 타당성 검사 | https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/general/appointments.htm |
| Kubernetes 스케줄러 | 선택을 직렬화하고 확정은 병렬화 가능, 실패 시 예약 취소 | https://v1-32.docs.kubernetes.io/docs/concepts/scheduling-eviction/scheduling-framework/ |
| Google YouTube Prequal | 진행 중 부하 및 상태의 신선도, 꼬리 지연을 함께 본다 | https://www.usenix.org/conference/nsdi24/presentation/wydrowski |
| etcd Txn | 의존한 상태 버전의 비교와 여러 자원의 원자 갱신 | https://etcd.io/docs/v3.4/learning/api/ |

[제안] 현행 배차가 (1) 하나의 최신 예약 원장을 참조하고, (2) 점수 평가 직후 차량·화물·입고예정·필요 도크 자원을 함께 예약하며, (3) 그 예약이 다음 후보의 같은 점수에 즉시 반영되고, (4) 실제 실행 불가 시 해제·정정한다면, 동시 결정의 누락 예약 때문에 생기는 이 특정 가설은 성립하지 않는다. 한 스레드라도 점수를 먼저 한꺼번에 계산하거나, 공급지 재고만 잠그고 목적지의 부족 해소를 반영하지 않으면 여전히 가능하다. 배차량이 특정 부품에 집중했다는 사실 자체는 결함이 아니다. 보완 부품·납기·차량 적합성 때문에 필요한 집중일 수 있다. 이 구분은 일반 보고서와 일치하며, 이번 조사에서는 운영 제품의 계약과 검증 방법을 추가한다.

## 2. 시드 검증: 일반 보고서와 실무 증거의 경계

| 저자·연도·발표처 | 확인한 자료 및 결론 | 이번 보고서에서의 역할 |
|---|---|---|
| Guy Goren, Shay Vargaftik, Yoram Moses, 2023 (온라인 2022), IEEE/ACM Transactions on Networking 31(4), 1521–1534; 선행 DISC 2020 | 정보 정확도가 높아도 독립적으로 선택하면 성능이 나빠질 수 있고 타 배차자의 존재를 고려하는 TWF를 제안. https://ieeexplore.ieee.org/abstract/document/9953976 ; https://doi.org/10.1109/TNET.2022.3220931 ; https://doi.org/10.4230/LIPIcs.DISC.2020.14 | 이론적 가능성; OEM 운영 배차의 입증은 아님 |
| Shay Vargaftik, Isaac Keslassy, Ariel Orda, 2020, IEEE/ACM Transactions on Networking 28(3), 1186–1198 | 이질 서버·다중 배차에서 각 배차자의 추정 오차 기댓값이 유계인 조건으로 강한 안정성 증명, 통신 예산이 같은 여러 정책의 시뮬레이션 비교. https://ieeexplore.ieee.org/abstract/document/9051660 ; https://doi.org/10.1109/TNET.2020.2980061 ; https://cris.technion.ac.il/en/publications/lsq-load-balancing-in-large-scale-heterogeneous-systems-with-mult-2/ | 유계 오차와 용량 여유를 진단할 근거; 공장 동시성 보장 아님 |
| David Lipshutz, 2019, Stochastic Systems 9(3), 305–306, Open Problem—Load Balancing Using Delayed Information | 통신/이동 지연이 있는 배차의 연구 문제. https://pubsonline.informs.org/doi/10.1287/stsy.2019.0045 | 지연 정보와 물리 이동의 구분, 보편적 안전 지연값이 없다는 주의 |

IEEE 두 직접 URL은 열람 시 cache miss였고 검색 결과의 IEEE 메타데이터, DISC 공개 페이지, Technion 기관 페이지, 기존 일반 보고서의 서지/원문 검증 결과를 구분해 사용했다. INFORMS 공개 페이지를 직접 열었다. 위 세 편은 중복을 최소화하기 위해 핵심만 인용한다. 신규 자료의 중심은 VDA·Odette·GS1·Oracle·AIAG·Kubernetes·etcd·Google 운영 사례·Microsoft이며, 표준이나 벤더가 LSQ/TWF를 자동차 인바운드 운송에 채택했다는 공개 자료는 not found.

## 3. 표준·업무 지침: 현장의 메시지는 무엇을 보장하는가

### 3.1 운송 주문, 출하 통지, 재고 및 실제 수취

| 발행기관 / 시기 / 문서 | 명시된 업무 범위 | TAKT에 대응할 필드(제안) | 한계 및 URL |
|---|---|---|---|
| VDA, 2023-06, VDA 4933 parts 1 & 3, v3.1 | 자재 운송 주문과 주문 확인의 표준화 | transport_order_id, offer_version, confirmation_id | 내부 동시성·유효시간을 정하는 표준이 아님. https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 |
| Volkswagen Group, 공급자 EDI 공개 목록, 2025-01-10 / 2022-11-21 | VDA 4933 T1 material transport order VDA/VW 3.1, T3 material transport confirmation VDA 2.0/VW 3.0 | 요청 버전과 실제 수락 수량 별도 | 검색 결과에서 OEM 문서 목록 확인; 링크 직접 열람 실패, 실제 메시지 세그먼트 미확인. https://www.volkswagenpartner.net/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_29.html |
| VDA 4987, DESADV; Volkswagen Group 2025-03-31 | 출하 통지, VW 4.0/VDA 3.0 가이드 목록 | despatch_id, shipped_qty, ETA | 출하 통지가 수취 사실이나 내부 예약의 원자성을 의미하지 않는다. 2026-10 v3.2로 표시된 VDA 목록은 검색에서만 확인; 구체 개정 내용 not found. https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.2-2026-10--replaces-vda-4913- ; https://www.volkswagenpartner.net/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_37.html |
| Odette, 2025 edition/2026-02 공개 JM01 DELFOR, JM02 DELJIT | 예측 납품과 JIT 지시의 전자 메시지 | forecast_version, calloff_id, due_tick | 메시지 카탈로그 기준, 내부 우선순위 규칙 미확인. https://www.odette.org/resources/digital-messaging |
| Odette, 2025 edition/2026-02, JM03 DESADV, JM05 RECADV, JM08 INVRPT | 출하, 수취, 재고 보고 | departure, receipt, stock_snapshot 각각 별도 기록 | 전체 구현 지침 파일은 로그인 및 첨부 열람 제약. https://www.odette.org/resources/digital-messaging |
| Odette, 2026-02, OM41 IFTSTA v2.2 | 운송 상태 보고 | stop_event_type, event_seq | EDI 메시지 교환 주기가 실제 공장마다 얼마인지는 not found. https://www.odette.org/resources/digital-messaging |
| GS1, 2022-06, EPCIS Standard release 2.0, §7.4.1, §8.1 capture | 기업 내외의 물류 사건 시간과 기록 시각, 사건 묶음의 capture 성공/실패 | occurred_tick, recorded_tick, read_tick, event_id, location | EPCIS의 capture 원자성은 운송/재고의 원자 예약을 보장하지 않는다. https://ref.gs1.org/standards/epcis/2.0.0/ |
| AIAG/Odette, MMOG/LE v6 (2025년 안내 자료) | 자동차 자재·물류 관리 능력의 자체 평가·개선 | 예약/입고 정합성·예외처리의 감사 체크 | 법규나 배차 알고리즘이 아님. https://www.aiag.org/collaboration-hub/spotlights---successes/s-s-full-story/lists/success-detail/global-mmog-le-work-group |

[표준] 위 표준/권고는 서로 다른 당사자의 정보 교환과 관리 프로세스를 정의하는 것이지, 물류의 모든 의사결정을 하나의 분산 트랜잭션으로 만드는 것을 보장하지 않는다. 특히 출하와 수취 메시지가 별도 존재한다는 사실은 당사자의 정보 가시성에 대한 설계 필요성을 보여 주지만 실제 지연의 크기를 증명하지는 않는다. VDA 4933은 권고 문서이며, GS1 EPCIS도 여기에서 법률상의 강제 조건으로 취급하지 않는다. 자료: 위 각 발행기관 URL.

### 3.2 시간 계약: 정보 나이는 메시지 전송시간 하나로 정의하지 않는다

[유도] GS1 EPCIS의 eventTime/recordTime 구별을 배차 로그에 적용한다. EPCIS §7.4.1의 recordTime은 저장소 기록을 위한 시간이지 현실 사건의 발생 시간이 아니다. §8.1의 capture는 주어진 묶음이 전부 기록되거나 모두 실패하는 형태다. 예약 트랜잭션과는 다른 계층이다. 출처 https://ref.gs1.org/standards/epcis/2.0.0/ .

$$
A_i=t_i^{score}-t_i^{obs}
=(t_i^{record}-t_i^{obs})+(t_i^{read}-t_i^{record})+(t_i^{score}-t_i^{read})
$$

$$
A_i^{commit}=t_i^{commit}-t_i^{obs},\quad
L_i^{pub}=t_i^{visible}-t_i^{commit},\quad
T_i^{physical}=t_i^{receipt}-t_i^{commit}.
$$

모두 tick; 30을 곱하면 초. 실제 메시지 시스템의 wall-clock 시각을 실험상 모의 시각과 섞지 않는다. obs=원천 상태의 관측 기준, record=기록, read=배차자가 읽은 시점, score=결정 평가, commit=예약 확정, visible=다른 배차자가 조회할 수 있게 된 시점, receipt=하역/실물 수취. 다수 소스가 있는 경우 품목·도크·차량별 obs를 기록하고 최대 나이와 각 나이 분포를 별도 보존한다. 아직 공표되지 않은 결정의 존재는 나이 A=0이어도 숨겨질 수 있으므로 read_version와 commit_version, 동일 틱 event_seq를 추가한다. 위 식은 시간 순서가 정상일 때의 항등식이다. 음수 구간은 시계/타임스탬프 오류나 데이터의 의미 차이로 조사한다.

동시 후보 결정 집합 B는 CPU가 동시에 실행한 함수의 집합이 아니라, **같은 상태 버전을 사용하며 서로의 선택/예약을 score에 보지 못한 결정**이다. 서로의 read-set, write-set 및 실제 점수 입력을 비교한다. 하나의 truck 객체를 잠그는 것은 다른 두 트럭의 동일 수요 참조를 막지 못한다. 버전 비교의 실제 구현 참고: https://etcd.io/docs/v3.4/learning/api/ ; 저장소 사건 시간 근거 https://ref.gs1.org/standards/epcis/2.0.0/ .

### 3.3 산업 수치의 해석

AIAG의 MMOG/LE 워크그룹 소개에서 Terry Onica(QAD, 지침 공동 저자)는 사용자들이 재고 15–60%, 특송 비용 85%, 불용자재 80% 감소 사례를 경험한다고 보고한다. 출처 https://www.aiag.org/collaboration-hub/spotlights---successes/s-s-full-story/lists/success-detail/global-mmog-le-work-group . 이는 협회/실무자 소개에 수록된 사례 수치이고, 모집단·비교군·동일 스냅샷 배차만의 기여율·신뢰구간은 not found. TAKT의 특송/재고/정지 감소 목표치로 가져오지 않는다. 유사하게 Volkswagen 문서 목록의 버전과 날짜는 실제 도입 근거이지만 메시지 지연 또는 배차 쏠림 빈도의 수치가 아니다.

ISO/IEC/SEMI/SAE/ASTM/VDI 등에서 제조 인바운드 배차의 snapshot age 허용 한계(초), 동시에 배정할 차량 수, TWF/P2C 표준화, 진동 허용 진폭을 직접 규정한 조항은 이번 조사에서 not found. 관련성이 낮은 표준 번호를 채우지 않는다. 실제 사내 OEM 계약상의 납품 슬롯 시간폭, 예약 TTL, 메시지 송신 주기, 새 임계 부품 감지 후 차량 과다 배정률도 not found. 따라서 뒤의 실험 격자는 우리 제품의 탐색값이며 업계 보장값이 아니다.

## 4. 벤더 실무: 세 가지 예약을 분리하고 양쪽 원장에 반영

### 4.1 자재 예약과 운송 수락은 다르다

[구현] Oracle Fusion Cloud SCM 26B Reservations 문서는 공급 문서와 수요 문서를 연결해 수량의 가용성을 보장하고, 이미 예약된 재고가 타 수요로 피킹되는 것을 막는다고 설명한다. 공급은 on-hand 외에도 PO, transfer order, work order 등이 될 수 있으며 품목·조직 단위 예약과 상세 위치/로트 단위 예약을 구분한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/reservations.html . 따라서 TAKT가 입고 후 개별 로트 ID를 보존하지 않더라도 운송 거래의 ID와 수량 예약을 별도로 두는 것이 가능하다(설계 유추이며 Oracle 제품의 내부 동시성 구현은 not found).

[구현] Oracle Transportation Management 26B Tender Shipment는 운송 제안, 응답, timeout 및 재제안 조건을 구분한다. 중복 tender request를 허용하는 설정도 문서화한다. 중복 제안의 존재가 반드시 두 건의 실제 확정 운송을 뜻하지 않으므로 intent와 accepted를 따로 세어야 한다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/tender_shipment.htm .

[구현, 검색 결과 확인] OTM 25C는 취급단위(THU)별 일부 수락도 제공한다. 미수락 잔여분과 수락분을 별도 운송건으로 구분한다. 전체 문서 직접 열람은 cache miss이므로 세부 조건의 추가 해석은 보류한다. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/accept_tender_by_ssu.htm . Oracle Supply Planning 26A의 제약 계획 문서도 예약된 공급의 확정성과 예약으로 인한 capacity overload exception을 별도 취급한다고 검색 결과에 나타난다. 직접 열람 실패로 그 이상 주장하지 않는다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/fausp/how-supply-planning-respects-reservations-in-a-constrained-plan.html .

### 4.2 TAKT의 예약 계약 제안

| 사건/상태 | 자재 공급 원장 | 수취 공장 예측 원장 | 트랙터/트레일러/도크 | 실제 stock |
|---|---|---|---|---|
| 후보 생성 | 조회만 | 조회만 | 조회만 | 불변 |
| INTENDED (협의용 선택) | 외부 예약 아님; 조정 회차 내 P만 가능 | 공동 조정의 잠정 약속 P | 잠정 검증 | 불변 |
| RESERVED (엔진 원자 확정) | 미적재 출고량 hold | 시한별 입고 예정 R | 겹치지 않는 자원 hold | 불변 |
| PICKUP COMPLETE | hold 감소, 실제 출고 | R 유지/ETA 수정 | 화물을 trailer에 귀속 | 공급지 실재고 감소 |
| ARRIVED | 변동 없음 | R 유지, 대기 반영 ETA | 도크 대기/입장 | 수취 재고 불변 |
| UNLOADED/RECEIVED | 이전 출고 유지 | 인도한 양만 R 감소 | 하역 후 실제 해제/이동 | 목적지 재고 증가 |
| PARTIAL/REJECT/CANCEL | 미집하분 해제, 이미 집하한 화물은 실제 위치 유지 | 수량·시한 정정 | 불필요 hold만 해제 | 인도 전 증액 금지 |

이는 자체 상태 계약이다. 근거: Oracle reservations/tender 및 GS1 EPCIS/VDA 메시지 분리(위 URL). 각 예약에 reservation_id, source, destination, item, quantity, due bucket, pickup stop, delivery stop, shipment_id, trailer_id, tractor_id, driver_id, dock slot, state, version을 연결한다. 입고한 양과 아직 운송 중인 양이 겹치지 않게 부분 수취를 반영한다. 동일 event_id의 재전달 및 timeout 이후 지연 응답은 중복 처리 금지. 실제 출고나 인도를 취소 메시지로 소급해 없애지 않는다. 실패한 잠정 선택만 해제하고, 이미 운송 중이면 회수/재배치 상태를 별도로 관리한다. 타임아웃은 예약을 무조건 확정하거나 자동으로 물리적 입고를 인정하는 규칙이 아니다.

[유도] 공급지 a, 품목 k, 실제 재고 I, 미적재 확정 출고 hold H, 재예약 불가능 수량 A를 둔다.

$$
A_{ak}=I_{ak}-H_{ak},\quad H_{ak}=\sum_{r:\,reserved,\;not\ picked}q_{rak},\quad 0\le H_{ak}\le I_{ak}.
$$

이 식은 해당 I에 예약 가능한 동일 품목만 포함한다는 가정 아래의 재고 계약이다. 가용불가 품질·안전재고 제약이 기존 엔진에 있으면 기존 방식으로 추가 차감한다. 모든 수량은 해당 품목 단위; 다른 품목 간 단순 합산 금지.

확정 예약 q는 H'=H+q, 목적지 예상 R'=R+q(도착 완료 시각별); 집하 q는 I'=I-q, H'=H-q이므로 A'=A; 인도 q는 R'=R-q, 목적지 I'=I+q. 이전 처리량 q와 신규 변경량이 동일 shipment_id/event_id로 추적 가능해야 한다. 목적지의 물리 재고 증가 없이 예정만 갱신하는 것이 핵심이다. 이동 중 손상/반품 등은 실제 수량을 먼저 정정한다. 출처(개념적 기반): https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/reservations.html ; https://ref.gs1.org/standards/epcis/2.0.0/ .

### 4.3 원자성의 두 종류: hard resource 충돌과 soft score 충돌

[제안] 집하 재고나 차량이 겹치면 hard conflict이다. 두 차량이 각각 다른 공급 재고·차량을 사용해도 같은 목적지의 이미 충족 가능한 부족량을 참조하면 soft score conflict이다. 전자는 불법/물리 불가 상태를 막는 것이 목적이고, 후자는 한계 가치의 중복 계산을 막는 것이 목적이다. 목적지 예상 입고·도크 등의 읽기 버전이 바뀌어도 hard check만 통과하면 중복 가치가 남을 수 있다.

$$
\text{commit}(r)=
\begin{cases}
\mathrm{apply}(r), & \mathrm{hardOK}(r,X)\land\forall k\in ReadSet(r):rev_k=rev^{read}_k,\\
\mathrm{recompute/reject}, & \text{otherwise}.
\end{cases}
$$

rev는 정수 사건 버전, ReadSet은 후보 점수와 실행 가능성의 의존 상태(최소한 공급·품목, 목적지·품목·시한, 관련 도크, 차량 자원). apply는 원자적 예약 갱신이며 실제 배송의 원자적 완료가 아니다. 대규모 전역 버전은 무관한 상태 변경에도 재시도를 일으킬 수 있으므로 관련 자원별 버전을 우선 검토한다. 단, 의존 관계가 복잡한 kit에서는 관련 보완부품까지 read-set에 포함해야 한다. 실무 구현 근거: etcd v3.4 Txn의 다중 key 비교 및 원자 변경 https://etcd.io/docs/v3.4/learning/api/ ; revision/완료 응답과 timeout 불확실성 https://etcd.io/docs/v3.5/learning/api_guarantees/ . etcd 도입 자체는 권고하지 않는다. 단일 스레드 이산 사건 엔진에서는 동일 의미론을 in-memory 트랜잭션으로 구현할 수 있다.

## 5. 차량·화물·정차점별 재검증: 물류 특수성

[구현] Oracle OTM의 Shipment Manager Equipment는 한 운송건에 여러 장비를 연결하고, 비어 있는 트레일러를 내려놓고 적재 트레일러를 가져오는 예에서 실제 화물을 운반하는 장비를 구별한다. 장비 가용 및 capacity 검사 옵션도 있다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/shared_tabs/ship_mgrs_equipment.htm . Oracle의 external distance engine 연계 문서에는 tractor의 pulling length와 trailer 치수, 정차점별 무게의 구별이 기술되어 있다(검색 결과만 확인; 전문 cache miss). https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/configuration/about_sending_equipment_dimensions_to_external_distance_engines.htm .

[구현] OTM Set Appointments는 운송사가 약속한 시각을 OTM 계획 시각과 구분하며 정차점 약속이 후속 정차점에 늦어지는 경우 타당하지 않다고 표시한다. 직접 문서의 주의: 화면 수정/저장만으로 모든 계획 계산이 수행되는 것은 아니고 planning action을 실행해야 하는 경우가 있다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/general/appointments.htm . 이 점은 TAKT에서도 단순 ETA 갱신으로 재타당성 검사 완료를 간주하지 말라는 설계 근거다.

[표준/권고] IMO/ILO/UNECE CTU Code(2014, MSC.1/Circ.1497)는 육상·해상 운송용 화물 적재와 고박의 비강제 국제 실무 지침이다. 국내법을 대체하지 않는다. https://www.imo.org/en/ourwork/safety/pages/ctu-code.aspx ; 고박 재검사와 외력/저항력 비교 https://wiki.unece.org/pages/viewpage.action?navigatingVersions=true&pageId=23759896 . 기존 엔진의 운전시간·휴식·중량·적재 법규를 모든 비교 팔에 그대로 유지한다(프로젝트 내부 브리프). 새 차량/지역 법규 상한을 추정하지 않는다.

[유도] 정차점 s에서 품목 k의 실제 하역량 d, 집하량 p, 부품 단위 질량 m_k(kg/개), 체적 v_k(m³/개), 트레일러 자체 질량 M_T(kg), 트랙터 자체 질량 M_P(kg)라 하자.

$$
L_{s,k}=L_{s-1,k}-d_{s,k}+p_{s,k}\ge0,\quad d_{s,k}\le L_{s-1,k}
$$
$$
M^{cargo}_s=\sum_k m_k L_{s,k},\quad
M^{gross}_s=M_P+M_T+M^{cargo}_s,\quad
V_s=\sum_k v_k L_{s,k}.
$$

위는 하역 후 집하 순서를 가정한 간단한 적재 검사이며, 반대 순서이면 각 중간 상태도 검사한다. 트레일러별 payload, volume, axle/하중 분포, 치수, 적층 가능성, 고박, 실제 집하-배송 순서, 냉장 등 기존 hard constraints를 모두 유지한다. 체적/무게 합계만으로 배치 가능성을 증명하지 못한다. 동일 트랙터가 trailer를 교환할 경우 화물 원장은 trailer를 따라가고, driver의 운전시간은 driver에 남으며 tractor는 견인 가능 조건을 충족해야 한다. 근거: 위 OTM/CTU Code.

$$
a_{s+1}=\max(a_s,e_s)+u_s+\tau_{s,s+1},\qquad
\max(a_s,e_s)\le l_s
$$

a=도착, e/l=서비스 시작 허용 시간창, u=대기 후 서비스 및 기존 휴식 규칙이 요구하는 추가시간, τ=기존 이동 시간(모두 tick); 휴식이 별도 상태라면 두 번 가산하지 않는다. 위는 시작 시간창의 단순 recurrence이며 엔진이 완료 시한을 제한하면 완료시간을 검사한다. 도크 예약, 트랙터 연결 가능시간, 실제 출고 후 재고 변경, 법정 운전/휴식 시간이 매 정차 후 바뀌면 남은 경로의 가능성을 다시 검사한다. 근거: https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/general/appointments.htm ; Google OR-Tools pickup/delivery 동일 차량 및 선후 제약 예제 https://developers.google.com/optimization/routing/pickup_delivery . OR-Tools 예제 자체는 trailer swap을 검증하지 않으므로 swap 가능한 경로에 동일 차량 제약을 그대로 적용하지 않는다.

정차점에서 집하 실패 또는 30틱 지연 등의 가상 시험을 만들 때는 ETA/예약의 수정이 다음 배차의 score에 반영되는지를 본다. 실패 후의 실제 차량·화물 이동을 무시한 채 이전 계획 입고량을 계속 credit하면 이번 쏠림과 반대인 과소 배차도 발생할 수 있다(가설). 실제 30틱은 예시일 뿐 OEM 현장의 분포는 not found.

## 6. 실제 클라우드 구현: 동시성, 상태 신선도, 꼬리 지연

### 6.1 Kubernetes의 직렬 예약 + 병렬 확정, 캐시 재사용

[구현] Kubernetes Scheduling Framework는 Pod별 scheduling cycle을 직렬로, binding cycle을 병렬로 처리할 수 있도록 명시한다. Reserve 단계는 실제 binding 전에 상태를 예약하는 플러그인 인터페이스이며, 실패하면 반대 순서로 Unreserve, 해제는 반복 호출되어도 동일한 효과를 내야 한다. https://v1-32.docs.kubernetes.io/docs/concepts/scheduling-eviction/scheduling-framework/ . 이 구조를 TAKT에 대응하면 score/선택/예약을 먼저 순차적으로 처리한 뒤 이동·도크·하역 사건을 병렬적 시간 흐름으로 수행하면 된다. 클라우드 배치 규모를 트럭 규모로 환산하지 않는다.

[구현] Kubernetes Scheduler Performance Tuning의 opportunistic batching(문서상 v1.35 beta, 기본 활성)은 동등한 제약을 가진 연속 작업에서 filter/score 결과를 캐시하고, 다음 작업을 배치할 수 있는 조건에서 선택 노드 점수를 갱신하거나 캐시를 폐기한다. 문서상 캐시 만료는 0.5초. 출처 https://kubernetes.io/docs/concepts/scheduling-eviction/scheduler-perf-tuning/ . 0.5초는 Kubernetes 구현 값이며 30초 tick인 물류 모델에 적용할 권장값이 아니다. 중요한 것은 **캐시의 동등 조건과 변경된 점수의 재평가**다. 이 기능도 동일 재고 부족량에 대한 물류 점수의 정확성을 증명하지 않는다.

### 6.2 Google Omega: 공유 상태의 낙관적 동시성

[시험] Malte Schwarzkopf, Andy Konwinski, Michael Abd-El-Malek, John Wilkes, 2013, ACM EuroSys, pp.351–364, Omega: flexible, scalable schedulers for large compute clusters. https://research.google/pubs/omega-flexible-scalable-schedulers-for-large-compute-clusters/ ; 원문 https://research.google.com/pubs/archive/41684.pdf .

Google의 실제 클러스터 업무 부하를 이용해 중앙 스케줄러와 여러 스케줄러의 공유 상태 기반 구조를 비교했다. §5.2/Fig.14에서 전체 작업의 all-or-nothing 배치를 일괄 적용하면 재배치 대상이 늘고 fine-grained conflict detection 조건에서도 충돌 비율이 약 2배로 증가했다. 이는 trace 기반 실험이며 모든 운영 환경의 정량 결과가 아니다. 실무 전이: 도크·차량·화물 단위로 필요한 원자성을 유지하되, 서로 무관한 투어까지 하나의 전역 대형 거래로 묶을 필요가 있는지 따로 확인한다. kit의 필수 조합이나 단일 투어의 법규/물리 제약까지 쪼개는 것은 금지한다. 전체 작업의 할당이 필요한 경우에는 원자성을 보존해야 한다.

[유도] 아래 운영 계측은 Omega의 충돌/스케줄러 부하 개념을 물류에 대응한다.

$$
f_{\mathrm{conf}}=N_{\mathrm{version\ reject}}/N_{\mathrm{commit\ attempts}},\quad
R_{\mathrm{retry}}=N_{\mathrm{attempts}}/N_{\mathrm{unique\ decisions}},\quad
U_{\mathrm{planner}}=T_{\mathrm{busy}}/T_{\mathrm{observed}}.
$$

분모에는 재시도를 포함한 확정 시도, 고유 결정 ID 수, wall-clock 관찰시간을 각각 사용한다. 0 분모는 NA. conflict 수가 낮더라도 soft score conflict의 누락 여부를 별도로 확인한다. 동시에 실제 물류의 tick와 계산 성능 wall-clock을 분리한다.

### 6.3 NGINX·YARP: 무작위 작은 후보 집합의 실무 형태

| 벤더/문서 | 실제 방식 | 우리 엔진에서의 함의 |
|---|---|---|
| NGINX, upstream 모듈, random 지시문 v1.15.1 도입 | 가중 무작위 서버 1개 또는 2개를 선택, two의 기본 비교는 active connections 최소 | 독립적인 작은 표본으로 결정 동조를 완화할 수 있음. https://nginx.org/en/docs/http/ngx_http_upstream_module.html |
| Microsoft YARP, ASP.NET Core 10.0 제품 가이드 | 기본 PowerOfTwoChoices: 두 무작위 후보 중 할당 요청이 적은 후보, 전체 탐색 LeastRequests와 구분 | P2C는 실무 선택지이지만 기존 점수와는 다른 후보 탐색 정책. https://learn.microsoft.com/en-us/aspnet/core/fundamentals/servers/yarp/load-balancing?view=aspnetcore-10.0 |
| Google SRE book, 2016, Alejandro Forero Cuervo, Ch.20 | client-local outstanding count는 다른 client의 요청을 모름; 빠르게 오류 반환하는 노드가 오히려 트래픽을 끌어당기는 문제와 오류를 부하로 간주하는 보완 소개 | 타 배차자의 입고예약·도크 대기·실패를 보지 않는 점수의 한계를 확인. https://sre.google/sre-book/load-balancing-datacenter/ |

[유도] 한 회차 B대의 차량이 공통 후보 N개 중 고유 최고 점수 후보 하나를 똑같이 보며, 모든 후보가 각각의 차량에 적합하고 무작위 표본 두 개를 비복원 독립 추출한다고 가정한다. 고유 최고 후보가 선택될 확률은 2/N(N≥2). 해당 목적지로 향하는 차량 수 X는 가정 아래 Binomial(B,2/N), E[X]=2B/N. 기존 전수 최고 선택에서는 X=B이다. N=4, B=8이면 E[X]=4(계산 예제, 실측 아님). N=2이면 두 표본에 최고가 항상 포함되므로 아무 효과가 없다. 목적지별 후보 투어 수가 다르면 투어 표본 추출과 목적지 표본 추출도 다른 확률을 낳는다. 공유 재고를 직접 예약하지 않는 무작위화는 중복을 확률적으로만 줄일 뿐 방지하지 못한다. 원자적 hard 검사와 같은 score를 유지하고 후보 축소는 별도의 실험 팔로 둔다. 근거: 위 NGINX/YARP 실제 선택 방식 및 seed TWF.

### 6.4 YouTube 운영 사례: Prequal

Bartek Wydrowski, Robert Kleinberg, Stephen M. Rumble, Aaron Archer, 2024, 21st USENIX NSDI, pp.1285–1299, Load is not what you should balance: Introducing Prequal. https://www.usenix.org/conference/nsdi24/presentation/wydrowski ; 원문 https://www.usenix.org/system/files/nsdi24-wydrowski.pdf . 논문은 운영 중인 YouTube와 별도 testbed를 구분한다. 서버 전체의 진행 중 요청(RIF)과 지연 예측을 비동기 표본으로 수집하며 자신의 추가 요청은 해당 표본 RIF에 반영한다. 오래되거나 재사용 한계를 넘은 표본은 제거한다.

| 관측/설정 | 보고 값 | 비교 조건 |
|---|---|---|
| YouTube Homepage Fig.4–5 | 꼬리 지연 40–50% 감소 | WRR → Prequal 전환 사례; 정규화된 분포; 자동차 물류 결과 아님 |
| §5 testbed | client 100, server 100, pool 16, 표본 TTL 1초, 기본 probes/query 3 | 서버 각각 물리 머신 CPU의 10% 할당 |
| §5.2 | CPU 할당량 대비 부하 70%, 90%에서 정책 비교; C3 대비 Prequal 3–8% 이점 보고 | p90/p99의 해당 실험; 70%에서 잘 작동하는 WRR도 90%에서 꼬리 지연 악화 |
| §5.3 | probe/query를 4에서 0.5로 낮춘 시험에서 1 미만에서 악화 | 약 1.5배 CPU 할당량의 부하에서 관찰; 일반적 임계값 아님 |

출처 모두 https://www.usenix.org/system/files/nsdi24-wydrowski.pdf (본문 §3–5 및 Fig.4–9). 본문과 Fig.5 캡션의 중앙값 감소 범위는 각각 10–20%, 5–10%로 차이가 있어 하나의 공통 수치로 인용하지 않는다. 그래프의 p99.9 등 분위수 분모는 해당 서버 요청의 지연 관측이고, CPU %는 전체 머신이 아닌 할당량 기준인 testbed 조건을 주의한다. 논문의 운영 자료는 raw CSV/전체 반복 실행 분포를 제공하는 것으로 확인하지 못했다(not found).

핵심은 최신 정보가 무조건 좋다/나쁘다가 아니라, **실제 공유 부하를 반영하고 표본을 독립화하며 자기 배정의 효과를 즉시 기록**하는 것이다. Prequal의 TTL 1초, pool 16, 3 probes/query를 트럭 엔진에 이식할 이유는 없다. 외생 수요가 급변하는 물류에서는 관측 나이와 그 사이 발생하는 결정 수를 동시에 보고, 공급지·목적지·도크의 약속을 별도로 측정한다.

### 6.5 실제 네트워크 incast와 IETF 지침

Mohammad Alizadeh, Albert Greenberg, David A. Maltz, Jitendra Padhye, Parveen Patel, Balaji Prabhakar, Sudipta Sengupta, Murari Sridharan, 2010, ACM SIGCOMM, Data Center TCP (DCTCP). https://www.microsoft.com/en-us/research/publication/data-center-tcp-dctcp/ ; https://www.microsoft.com/en-us/research/wp-content/uploads/2017/01/dctcp-sigcomm2010.pdf . 약 6,000대 운영 서버를 관찰했고 1/10 Gbps 시험에서 버퍼 사용량 90% 감소를 보고했다. 운영 측정 기반 시험에서 전경 트래픽 10배에도 timeout이 관측되지 않았다는 보고는 해당 실험의 결과이며 물류의 도크 수용량 수치가 아니다.

IETF RFC 8257 (2017, Informational), DCTCP TCP Congestion Control for Data Centers, §3:
$$
M_n=\frac{\mathrm{BytesMarked}}{\mathrm{BytesAcked}},\qquad
\alpha_n=(1-g)\alpha_{n-1}+gM_n,\quad 0\le g\le1.
$$
M과 α는 무차원 혼잡 비율, g는 구현 선택 이득, 관찰창은 대략 RTT. 근거 https://datatracker.ietf.org/doc/rfc8257/ . 이것은 패킷 혼잡의 피드백 추정식이다. TAKT에서는 도크의 확정 예약/도착 부하가 혼잡 신호에 해당할 수 있으나 재고의 한계 가치와 동일하지 않다. 큐 혼잡 페널티나 이동평균을 새로 score에 도입할 경우 기존 점수 유지 실험과 구분한다. 네트워크에는 전송 재시도/혼잡창 조절이 있지만 트럭은 이미 집하한 화물을 즉시 철회하거나 타 목적지에 자유롭게 보낼 수 없다.

### 6.6 안정성과 서비스 저하의 조건을 실무적으로 나눈다

[유도] 도크 j에서 W_j(t)는 대기+미처리 서비스 작업량(도크·틱), A_j(t,t+w)는 w틱 동안 도착한 실제 작업량, C_j(t,t+w)는 가용 도크 서비스 공급량이다. 단일 집계 work-conserving 큐의 순서와 용량을 단순화하면

$$
W_j(t+1)=[W_j(t)+A_j(t,t+1)-C_j(t,t+1)]_+ .
$$

서비스 순서·배정 가능 여부·선후 제약이 있는 실제 도크는 개별 큐를 유지한다. 장기 평균 부하율 ρ_j=E[A]/E[C] (같은 시간 단위)에서 ρ_j>1이면 장기적으로 해당 자원에 누적 유입이 용량을 초과한다. ρ<1만으로 모든 시한을 지키거나 진동이 없다고 결론 낼 수 없다. 짧은 구간의 동시 도착으로도 대기 증가 가능. 이는 단순 보존식으로부터 유도한 조건이고, 전체 네트워크 안정성 증명이 아니다.

LSQ의 유계 오차 조건은 앞의 seed 원문 가정에만 적용하고, TAKT 유한 판의 backlog·꼬리 대기·납기 지표를 통해 평가한다. Google 운영 가이드와 Prequal 시험은 전체 평균 부하뿐 아니라 짧은 기간의 분포와 서버별 진행 작업 수를 함께 봐야 함을 보여준다. 근거 https://cris.technion.ac.il/en/publications/lsq-load-balancing-in-large-scale-heterogeneous-systems-with-mult-2/ ; https://sre.google/sre-book/load-balancing-datacenter/ ; https://www.usenix.org/system/files/nsdi24-wydrowski.pdf .

실무적으로 다음을 구별한다. (i) 공급의 충분한 부족량 때문에 생기는 정당한 집중, (ii) 예약이 누락되어 사라진 한계 가치를 반복 계산하는 선택 집중, (iii) 집중 선택이 실제 도크 도착으로 전환되는 물리적 incast, (iv) 정보 지연과 결정 변화에 따른 교대 진동, (v) 단순 용량 부족. 모든 부하율/정보 나이에 대한 보편적 안정 경계 또는 OEM에서의 실측 값은 not found.

## 7. 기존 score를 보존하는 조정 알고리즘과 잠정부하 수식

[제안] 현재 점수 S(v,r;X)의 함수 본문은 수정하지 않는다. 비교의 관심은 X를 어느 시점에 읽고 선택 효과를 기록하는가이다. p=목적지·품목·납기 버킷, v=차량, r=후보 투어, h=예측 기간(tick), I=현재 실재고, G=운송 외 확정 입고, D=해당 시한까지 기존 수요(소비/확정 출고의 중복 금지), R=이미 확정됐으나 아직 입고되지 않은 시한 내 수량, P=현재 조정 회차에서만 선택한 잠정 수량. 모두 p의 물품 단위.

$$
Z_p(h)=I_p+G_p(h)+R_p(h)+P_p(h)-D_p(h),\quad
B_p(h)=[-Z_p(h)]_+.
$$

후보 선택 후
$$
P_p^{(k+1)}(h)=P_p^{(k)}(h)+q_{vrp}1\{\eta_{vrp}\le t+h\}
$$
$$
B'_p(h)=[B_p(h)-q_{vrp}1\{\eta_{vrp}\le t+h\}]_+ .
$$

η는 실제 인도 완료의 예측 절대 tick, q는 인도 수량. 공급지의 잠정 출고 hold 및 도크·차량 제약도 함께 갱신한다. 이미 확정된 R를 P에 또 넣지 않는다. 적용 근거(현장의 예약과 ETA): https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/reservations.html ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/general/appointments.htm .

### 7.1 조정된 water-filling의 제한적 유도

[유도] 교환 가능한 도크/노드 j의 진행 작업량 W_j(작업 단위), 처리능력 c_j>0(작업 단위/tick), 배정할 연속 작업량 Q(작업 단위)를 놓고 최대 예상 해소시간을 줄이는 단순 유체 근사:

$$
\min_{x_j\ge0,\ \sum_j x_j=Q}\ \max_j (W_j+x_j)/c_j .
$$

시간 T를 정하면 x_j≤[c_jT-W_j]_+인 여유로 배정할 수 있으므로, 최소 가능한 T는
$$
T^\ast=\inf\{T\ge\max_j W_j/c_j:\sum_j[c_jT-W_j]_+\ge Q\}.
$$
정규화된 부하 W_j/c_j가 낮은 곳부터 높이는 방식으로 실행 가능하다. 높은 초기 부하가 이미 지배적이면 해가 유일하지 않으며, 이 최소최대식만으로 낮은 부하 사이의 정확한 분배를 정할 수 없다. 목적지가 교환 가능하고 작업을 분할할 수 있는 경우의 유도다. TWF의 특정 확률식과는 다르다. 근거/비교: seed https://doi.org/10.4230/LIPIcs.DISC.2020.14 ; 운영 사례의 RIF·처리시간 구별 https://www.usenix.org/system/files/nsdi24-wydrowski.pdf .

부품-공장은 교환 가능한 서버가 아니며 트럭 경로는 불가분, kit는 보완품 동시성 조건이 있다. 따라서 현실의 주 실험 C는 water-filling의 '공동 잠정부하 갱신'만 취하고 S를 그대로 재평가한다. 도크 최대 부하를 별도 최적화하면 C'라는 대안 팔이다.

### 7.2 현장형 조정의 의사코드

    input: 같은 후보 생성기, score 함수 S, 동결 외부관측 Xd,
           차량의 고정 순서 order, 현재 자원 검증기
    P = empty reservation ledger for batch
    for v in order:
        feasible = validate(v, candidates[v], Xd + P, hard_rules)
        ranked = sort_by_same_S(feasible, Xd + P, fixed_tiebreak)
        r = choose(ranked)  # 기존 선택 규칙, 없으면 hold
        if r exists:
            P.apply_all_or_nothing(v, r)  # 출고/예정입고/자원/stop 연결
    commit P in fixed order using live physical validity and expected revisions
    if conflict: cancel affected P and re-evaluate per registered retry rule
    on actual pickup, delay, swap, unload: reconcile relevant reservations

Xd+P는 단순히 stock에 q를 더하는 것이 아니라 계획 상태 overlay이다. 후보 사전 계산을 병렬화하더라도 이전 선택에 의존하는 score를 재평가한다. 동일 공급·수요의 버전이 바뀌면 충돌로 기록한다. 각 팔에서 commit/retry 타이밍을 정하고 B에서는 score 재평가가 자동으로 C처럼 되지 않도록 의도와 확정의 차이를 기록한다. 단, hard constraints는 어느 팔에서도 우회하지 않는다. 근거: https://v1-32.docs.kubernetes.io/docs/concepts/scheduling-eviction/scheduling-framework/ ; https://kubernetes.io/docs/concepts/scheduling-eviction/scheduler-perf-tuning/ ; https://etcd.io/docs/v3.4/learning/api/ .

## 8. 공개 재현 자료: 기존 일반 보고서에 없는 것을 우선

| 자료 / 발행자 | 공개 범위 | 재현에 사용할 부분 | 제한 |
|---|---|---|---|
| Kubernetes SIGs kube-scheduler-simulator, Kensei Nakada(2025-04-07 Kubernetes Blog) | 가짜 클러스터, 각 플러그인 filter/score/reserve/bind 결과·스냅샷 | 점수, 실제 선택, 예약 실패, 상태 재생의 디버깅 예 | 실제 다중 물류 배차 trace 아님; https://kubernetes.io/blog/2025/04/07/introducing-kube-scheduler-simulator/ ; https://github.com/kubernetes-sigs/kube-scheduler-simulator |
| Kubernetes scheduler_perf | 공개 workload config, integration benchmark, 결과 JSON과 runtime profile | seed/설정 고정, 실행 전후 성능 측정; wall-clock 분리 | 다중 독립 배차자 trace는 별도 생성 필요. https://github.com/kubernetes/kubernetes/blob/master/test/integration/scheduler_perf/README.md |
| Microsoft AzurePublicDataset, 2019 Azure Functions | 14일, 분 단위 함수 호출 수; 앱/소유자 익명 ID, 실행시간·메모리 분포 | 실제 burst 형태 외생 수요 스트레스 | dispatch, reservation, destination 원자료 없음. 분 단위 수량을 30초로 분할하는 방식은 합성. https://github.com/Azure/AzurePublicDataset/blob/master/AzureFunctionsDataset2019.md |
| Microsoft Azure Functions invocation trace 2021 | 2021-01-31 시작 2주, 앱/함수 ID, 종료 timestamp(ms), duration(ms) | 시작=end−duration으로 도착 패턴 구성 | 차량 이벤트가 아니며 선택과 서버 예약은 합성. https://github.com/Azure/AzurePublicDataset |
| Microsoft AzureTracesForPacking2020 | VM 요청, 우선도, lifetime, 정규화 자원 사용량; OSDI'20 Protean 연계 | 불가분 작업·여러 자원 용량의 스트레스 | 차축/도크/부품 시한은 따로 생성. https://github.com/Azure/AzurePublicDataset |
| OR-Tools pickup/delivery | 공개 예제 코드 및 거리·pickup-delivery 쌍 | 차량별 순서 제약 테스트 | 완전한 물리 적재·trailer swap·다중 배차 가시성 벤치마크가 아님. https://developers.google.com/optimization/routing/pickup_delivery |

README와 공급자 문서에서 자료 존재와 스키마를 확인했으며 이번 조사에서 trace를 내려받거나 코드 실행으로 재현한 것은 아니다. 실제 자동차 인바운드에서 독립 배차자 ID, 읽기 스냅샷 버전, 후보별 점수, 목적지 확정량과 실제 도크 도착/하역을 함께 제공하는 공개 trace: not found. 실제 Prequal/Omega 다중 배차 사건별 원시 trace: not found. 기존 일반 보고서의 LSQ 저자 공개 코드 https://github.com/LocalShortestQueue/LocalShortestQueue 는 중복 설명 없이 큐 검증용 대조로 남긴다. 새로 필요한 것은 상용 운영 제품과 유사한 사건 로그와 그에 대응하는 합성 generator이다.

### 8.1 재현 가능한 자체 fixture: 같은 점수, 다른 예약 가시성

[제안/산술 예] 품목 수량 10개를 운반하는 동질 차량 4대와 두 공급 가능 목적지 A/B를 설정. 현재 동일 시한 부족은 A=20개, B=20개이며 이 시한 내 도착할 수 있다. 후보 가치 S= min(10, 부족수량), 비용/이동시간이 같다고 가정. 동점은 A 우선. 실제 공급지에는 40개 이상 있으며 각 차량/도크/트레일러는 별도 가능한 자원을 사용해 hard conflict가 없게 만든다. 두 목적지가 실제 교환 가능한 서비스 대상이라는 이 fixture의 가정에 한정한다. 이 수치는 산업 측정치가 아니다.

| 단계 | A 순차 예약의 부족(A,B) 및 선택 | B stale 의도 | C 조정 배치 |
|---|---|---|---|
| v1 | (20,20) → A | A | A |
| v2 | (10,20) → A (동점) | A | A |
| v3 | (0,20) → B | A | B |
| v4 | (0,10) → B | A | B |
| 확정량 | A20, B20 | A40, B0 (hard 검사 통과하는 경우) | A20, B20 |
| 해당 시한 초과 예정량 | 0개 | 20개 | 0개 |
| 해당 시한 미충족 | 0개 | B20개 | 0개 |

A40 중 20개는 나중 수요에 유용할 수 있으므로 '폐기량'이 아니라 정한 시한의 중복 압력으로 해석한다. 다른 수요 시한이 존재하면 그 시한을 포함한 기존 score를 적용해야 한다. 양성대조 B에서 쏠림을 볼 수 있어야 실험이 제대로 조작됐음을 알 수 있다. 실제 TAKT 결과는 not found.

### 8.2 다중 배차 및 진동 생성기(외부 라이브러리 불필요)

아래는 실행 가능한 Python 3 설계 예시이다(이번 조사에서 실행하지 않았으며 산업 trace도 아니다). A는 각 결정 직전 실제 예약 포함 상태, B는 고정 지연 관측만, C는 동일 고정 지연 관측에 현재 batch 내 잠정 배정을 추가한다. 슬롯 서비스 용량이 일정한 두 큐의 대조를 통해 진동 계측이 가능한 CSV를 만든다. 물류 실험에는 기존 엔진의 score 및 경로 가능성 검증을 주입한다.

    import csv
    import random
    import sys

    def simulate(arm, delay, seed, T=120, batch=4):
        rng = random.Random(seed)
        q = [0, 0]
        history = [q.copy()]
        for t in range(T):
            # 모든 팔에서 동일한 외생 도착 묶음과 서비스 공급량
            arrivals = batch if t % 12 < 8 else rng.randrange(0, batch + 1)
            service = [2, 2]
            # 큐는 시점 t의 배정 전 미처리량
            seen = history[max(0, t - delay)].copy()
            local = seen.copy()
            assigned = [0, 0]
            for v in range(arrivals):
                view = [q[j] + assigned[j] for j in range(2)] if arm == "A" else local
                # 같은 단위 작업의 최소 부하 점수, 동점은 j=0
                j = min(range(2), key=lambda j: (view[j], j))
                assigned[j] += 1
                if arm == "C":
                    local[j] += 1
            before = q.copy()
            q = [max(0, q[j] + assigned[j] - service[j]) for j in range(2)]
            yield (arm, delay, seed, t, arrivals, *seen, *before,
                   *assigned, *q)
            history.append(q.copy())

    w = csv.writer(sys.stdout)
    w.writerow(["arm","delay","seed","tick","arrivals","seen0","seen1",
                "q0_before","q1_before","to0","to1","q0_after","q1_after"])
    for seed in range(3):
        for d in (0, 1, 2, 4, 8):
            for arm in ("A", "B", "C"):
                w.writerows(simulate(arm, d, seed))

A는 지연 없이 예약 즉시 가시, B/C는 같은 관측 지연이며 d=0에서도 B는 회차 내 신규 예약을 보지 못한다. C의 local은 현재 batch 예약만 반영하며 이전 batch에서 관측 후 발생한 예약까지 공유하는 별도 A_d/C_full과 구분한다. 큐 fixture는 독립 동일 자원, 고정 서비스의 간단한 대조이며 차량 이동시간, BOM, 시간창, 재고 장부, 법규가 없다. Python 난수는 이 예시에서 외생 arrivals에만 소비되어 팔별로 동일하다. 실제 엔진에서는 외생 사건 ID/시각/수량을 저장해 동일성을 검증한다. 위 generator 및 산술 fixture의 값과 배열은 자체 선택. 근거(현장 구현에서의 자기 선택 기록): https://www.usenix.org/system/files/nsdi24-wydrowski.pdf ; https://v1-32.docs.kubernetes.io/docs/concepts/scheduling-eviction/scheduling-framework/ .

## 9. 실제 엔진의 세 팔 비교와 계측 계약

### 9.1 E0의 선행 감사

코드 변경 없이 또는 의사결정 결과에 영향 없는 계측만으로 read_version, read_seq, batch_id, dispatcher_id, truck/tractor/trailer IDs, candidate route ID, score, item and time bucket, own/other in-flight quantities visible, intention, commit result, conflict reason, next stop arrival/receipt 등을 보존한다. 점수가 참조한 값과 그 출처를 로그에 포함한다. 하나의 ID로 실물 수취 및 예약 해제를 연결한다. Kubernetes simulator의 플러그인 결과 기록과 EPCIS의 실제 사건/기록 시간 구분을 참고한다: https://github.com/kubernetes-sigs/kube-scheduler-simulator ; https://ref.gs1.org/standards/epcis/2.0.0/ .

이미 이전 결정이 항상 점수 입력에 들어가는지와 미확정 candidate가 불필요하게 두 번 reservation되는지 확인한다. 실제 엔진의 소스상 처리 순서/계측 결과 및 commit SHA 기준 구현 여부는 not found. 원인으로 확정하지 않는다.

### 9.2 팔과 제어 변수

| 팔 | 관측 및 score | 예약/확정 | 목적 |
|---|---|---|---|
| E0 | 현재 상태 그대로 | 현재 의미론 그대로 | 실제 결함 존재 여부 |
| A | 각 차량의 평가 직전 최신 확정 예약, 이전 P 모두 반영 | 원자적 순차 확정 | 기준 |
| A_d(보조) | d틱 늦은 외부 관측 + 새 확정 예약 공유 | 원자적 순차 확정 | 관측 지연과 같은 회차 누락의 효과 분리 |
| B | X(t−d) 한 번 읽고 모든 S 계산, 고정 | 후보 의도 기록 후 동일 순서로 live hard check | 양성대조; score는 stale |
| C | B와 동일 X(t−d), 같은 S를 공동 P로 재평가 | 동일 hard check, 실패 처리 | 공동 예정 입고의 효과 |
| C_full(보조) | C + 관측 이후 알려진 이전 batch 확정 예약 overlay | 동일 | 새 예약 전달 지연의 독립 효과 |
| D(명시적 대안) | B 또는 C의 후보 표본 2개만 무작위 | 동일 hard check 및 원자 확정 | P2C의 탐색/집중 trade-off |

주 비교 A/B/C에서는 함수 S, tie-break, 후보 생성, 차량 순서, 외생 수요/도로/고장/교대, 트럭·트레일러·화물·도크 자원, 집하/배송/법규 제한, 장부와 종료 조건이 같아야 한다. B에서 hard conflict가 발생하면 실물 위반을 허용하지 않고 현행 허용된 reject/wait/retry로 처리한다. 재시도 때 score가 갱신되어 A와 같아지면 의도 단계와 실제 확정 단계 효과를 구분한다. 공급·목적지의 외생 물리 관측 지연과 새 예약의 공표 지연을 독립 제어한다. 계획시간 d, pub delay l은 물리 도착시간이 아니다.

| 실험 인자 | 자체 선택 시험값 | 근거 및 해석 |
|---|---|---|
| 관측 d | 0,1,2,4,8틱(0,30,60,120,240초) | 프로젝트 30초 tick; 운영 지연값 not found |
| 확정 공표 l | 0,1,2,4틱 | 목적지의 동시성 누락 시험; GS1 시간 구분 |
| 회차 활성 차량 | 1,2,4,8, 실제 최대 이내 | B=1이면 회차 자체의 중복은 없어야 하는 음성대조 |
| 외부 관측 | 매 decision, 매 tick, 고정 d | polling 주기와 전파 지연을 구분 |
| 상태 오류 | 늦은 tender 응답, 중복 메시지, 부분 수락, 정차 중 ETA 수정 | Oracle/GS1 계약을 반영한 독립 fixture |
| 이동 시간·수요 | 모든 주 비교 팔에서 기존 그대로 | 물리 교란을 가하는 경우 별도 시험으로 표기 |

근거: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/tender_shipment.htm ; https://kubernetes.io/docs/concepts/scheduling-eviction/scheduler-perf-tuning/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 먼저 E0, 체크포인트 replay, 단위 fixture, 그 다음 전체 Leipzig 판과 타 지역 확증으로 진행. 실험격자는 문헌에서 교정된 값이 아니다. 예약의 버전 검증에 드는 CPU 시간까지 별도 벤치마크하고 시뮬레이션 시간 자체를 증가시키지 않는다.

### 9.3 중복 목적지 압력과 진동의 계측

[제안] 시간창 h, 목적지·품목 j에 대한 기존 확정 입고 후 남은 수요 D_j(h)≥0(품목 수량), 회차의 실제 시한 내 신규 확정 수량 N_j(h), 의도 수량 N^intent_j(h).

$$
E_j(h)=[N_j(h)-D_j(h)]_+,\quad
E^{intent}_j(h)=[N^{intent}_j(h)-D_j(h)]_+ .
$$

D는 해당 시한의 예측 수요이며 보완품·후속 수요를 고려하지 않은 단일 시한 지표는 실제 비용의 대리변수일 뿐이다. 같은 품목·공장·시한에서만 비교하며 모든 품목을 합칠 때 표준 팔레트 수 또는 미리 정한 수요 정규화 단위로 환산한다. 여러 시한에 중복 기록한 누적 입고를 합산하지 않는다.

$$
f_{\mathrm{excess},j}=\frac{\sum_{b}E_j^{(b)}}{\sum_b N_j^{(b)}} .
$$

b는 중복되지 않는 배차 회차, 동일 j 및 동일 horizon 정책. 분모 0은 NA. 이후 중복 회차 누적량은 진단 값으로, 같은 재고가 여러 시한에 포함되거나 취소된 경우와 구별한다. 숨은 예약 때문에 score가 변경되었는지 같은 후보를 두 상태에서 계산:
$$
\delta S=S(v,r;X_{\mathrm{read}})-S(v,r;X_{\mathrm{read}}+\text{other relevant commitments}).
$$
S 단위는 기존 엔진 단위. δS가 양수여도 실제 최선 후보가 바뀌는지, hard rejection인지 separately log.

[제안] K개의 목적지에 대해 같은 길이의 창에서 실제 확정 트립 수 n_j(t), 총 N(t)>0, p_j(t)=n_j/N(t). HHI(t)=Σ p_j²(무차원). 두 독립 목적지 분포의 동조/전환 계측:
$$
TV(t)=\tfrac12\sum_j|p_j(t)-p_j(t-w)|,\qquad
\mathrm{FlipRate}=\frac{\#\{t:\arg\max_jp_j(t)\ne\arg\max_jp_j(t-w)\}}{\#\{\text{유효 창 쌍}\}} .
$$
창 w는 tick; N=0인 창은 NA 처리하고 별도 무배차 빈도 출력. 동점의 정의를 고정하고 단 한 번의 급등은 주기 진동으로 간주하지 않는다. 부족량과 확정 배정의 차분 시계열, 도크 실제 도착/서비스량을 함께 기록하고 lagged autocorrelation 및 주파수 peak를 보조로 본다. 외생 수요의 주기와 구별하기 위해 동일 시드/외생 입력 및 A/B/C의 비교로 평가한다. HHI/TV/FlipRate는 이 보고서의 진단 정의이며 제조사 표준 KPI가 아니다.

[제안] 도크별 창 w에서 확정된 도착량 대신 예정 하역 작업량(도크·틱)을 사용하는 압력:
$$
\rho^{book}_j(t,w)=\frac{\sum_{r:\,\eta_r^{dock}\in[t,t+w)}u_{rj}}{\sum_{\tau=t}^{t+w-1}c_j(\tau)},\quad
\rho^{actual}_j(t,w)=\frac{\sum_{r:\,a_r^{dock}\in[t,t+w)}u_{rj}}{\sum_{\tau=t}^{t+w-1}c_j(\tau)}.
$$
u=도크 서비스 예상 작업량(실제 측정용 지표에서는 실제 요구량), c=해당 tick 가용 도크 수; 분모 단위 도크·틱, 0이면 NA와 폐쇄 자원 표시. 1보다 크면 해당 창에서 약속/도착한 작업량이 창 용량을 넘는다는 표시이지 반드시 납기 위반이나 특정 도크 규정 위반이라는 뜻은 아니다. 창 경계를 가로지르는 carry-in backlog는 별도 기록한다. 참고: https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/general/appointments.htm ; https://www.microsoft.com/en-us/research/publication/data-center-tcp-dctcp/ .

## 10. 비용·법규·통계: 비교 계약 변경 금지

프로젝트 장부 그대로:
$$
J=J_{\rm idle}+J_{\rm late}+J_{\rm truck}+J_{\rm inventory}+J_{\rm other},
$$
$$
J_{\rm idle}=\sum_{p,t}c_{pt}^{idle}1\{\text{현행 자재 부족 정지 조건}\},
\quad J_{\rm late}=\sum_{o:\,closed\ within\ H}q_o r_o[C_o-d_o]_+ .
$$
c=비용/tick, r=비용/(수량·tick), q=작지 수량, C/d=완료/납기 tick. OTIF는 현행 런 내부 납기 작지 중 납기 내 종료의 비율:
$$
OTIF=\frac{\#\{o:d_o\in H,\ C_o\le d_o,\ closed\}}{\#\{o:d_o\in H\}} .
$$
H의 포함 경계는 엔진 기존 의미론; 분모 0은 NA. 기존 법정 운전·휴식, 새 blocked 작지 없음 등 판정 계약을 유지한다. 정시율 정의를 외부 공급업체 OTIF의 다른 정의로 바꾸지 않는다. 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

기존 브리프에서 언급된 종료 시 미완료 작지의 지각 비용 누락 가능성은 별도 보조 지표 $J^{open}_H=\sum_{o:open(H)} q_o r_o[H-d_o]_+$ 로 출력하되 기존 J에는 더하지 않는다. 이를 변경하면 이번 동시성 실험에서 별도 장부 팔이 되어야 한다. 비용 절감이 없어도 충돌/중복 감소를 기술적 결과로 보고하고 경제 채택은 따로 판정한다.

시드 i의 동일 판 조건에서 상대 비용 차이 $d_i=100(J_i^{new}-J_i^{ref})/J_i^{ref}$ (%, 양수 악화, J_ref>0), 정시율 차이 $100(OTIF_i^{new}-OTIF_i^{ref})$ (%p). 독립 seed 짝 단위 평균과 t 구간:
$$
\bar d=\frac1n\sum_i d_i,\qquad
CI_{95\%}=\bar d\pm t_{n-1,0.975}\sqrt{\frac{\sum_i(d_i-\bar d)^2}{n(n-1)}} .
$$
n>1, 짝 차이의 분포가 작은 표본에서 심하게 비정규이면 bootstrap 등 사전 정한 민감도 분석을 사용한다. 이벤트 수를 독립 시드 표본 수로 취급하지 않는다. 비용 및 OTIF 판정 계약의 실제 마진 수치는 not found; 임의로 숫자를 정하지 않는다. 사전 등록된 기존 기준판과 비교, 외생 수요·교대·고장 등의 동일성을 로그로 검산. 시험용 지연/난수는 별도 스트림. 통계식은 자체 보고 계약 정의, 근거가 되는 프로젝트 짝비교 방식은 내부 브리프 URL.

## 11. 반증, 현장 적용의 한계, 채택 결정

| 관측 | 결론/조치 |
|---|---|
| E0가 이미 직렬 최신 평가+예약이며 read-set 누락 없음 | 이 가설은 실제 엔진에서 반증, 새로운 분산 조정 레버 불필요 |
| E0에 같은 스냅샷 그룹은 있지만 중복 가치 또는 시한 초과 목적지 압력/진동 없음 | 동시성이 결함 원인이라는 증거 없음 |
| 의도는 몰리지만 확정 전 새 상태 재평가로 분산됨 | 실제 도크/재고 압력 가설 반증; 단 재시도 비용 별도 |
| B만 중복, E0와 A/C는 모두 낮음 | 의도적으로 문제를 만들 수 있음만 입증, 현재 엔진 결함 아님 |
| 같은 d·외생 상태·점수에서 C가 B의 중복 또는 진동을 낮추지 못함 | 해당 조정의 효과 가설을 기각 또는 검정력 불충분으로 보류; 적용 금지 |
| 중복은 낮으나 비용·OTIF 또는 hard/legal 계약 실패 | 현행 정책 유지, 메커니즘과 경제 채택 구별 |
| E0에서 누락→중복→실제 과도한 도크 부하가 관찰되고 C/A가 개선 | 메커니즘 지지, 기존 비용/OTIF·법규·작지 계약 통과 후 채택 판단 |

위 판단은 자체 반증 계약이다. 기반은 기존 X024 보고서 및 https://www.usenix.org/system/files/nsdi24-wydrowski.pdf ; https://v1-32.docs.kubernetes.io/docs/concepts/scheduling-eviction/scheduling-framework/ ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/general/appointments.htm . 반증 시 측정 오차 및 사전 정의한 최소 실무 효과의 신뢰구간도 보고하고, 유의하지 않다는 사실을 무조건 효과 없음의 증명으로 사용하지 않는다.

확립된 것은 각 표준의 메시지 의미와 제품 구현의 문서화된 방식, 특정 운영/시험 결과뿐이다. 실제 산업에서 TWF가 자동차 운송 지시/확인, 부분 수취, trailer swap을 통합 처리한다는 자료는 not found. Oracle·SAP의 실제 고객 환경 내부 트랜잭션 격리 구현, 물류 OEM의 snapshot age/시한별 예약 업데이트 주기, 물류 다중 배차 trace, 진동 임계 지연 및 정량 원인 기여율도 not found. 이번에는 SAP 상태 문서를 검색했으나 직접 페이지가 비어 있어 근거의 중심에서 제외했다. VDA/VW 일부 문서와 Oracle 일부 페이지는 검색 결과까지만 확인; Odette 전체 구현 가이드 로그인 제한; GS1 EPCIS 및 Omega는 PDF 텍스트를 확인했으나 화면 캡처 실패; Prequal 및 DCTCP는 원문 PDF 텍스트와 화면을 확인했다. 이 제한으로 확인할 수 없는 값은 추정하지 않았다.

별도 결정한 사항: 기존 이론 보고서 중복을 줄이기 위해 물류 EDI/벤더 데이터 모델, Kubernetes 예약/재평가, Google의 운영 사례를 중심으로 구성했다. 지연 격자, 합성 fixture, Python generator, 물류 로그 필드, 도크 압력 및 충돌 지표는 자체 제안이며 사용자 승인 규격이나 산업 표준 값이 아니다. 현재 엔진 코드를 수정·실행하지 않았고 A/B/C 결과를 산출하지 않았다. 실제 수요와 비용 장부, 법규는 변경하지 않는 시험으로 제안했다.

## 12. 최종 대응표 — 이 시각으로 우리 설계에서 달라지는 것

| 우선순위 / 우리 사례에서의 변경 | 판단 또는 검증 조건 | 출처 URL |
|---|---|---|
| P0. 운송 의도·수락·확정 예약·실제 수취 분리 | 중복 tender/부분 수취에도 동일량 이중 계산 금지 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.odette.org/resources/digital-messaging ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/tender_shipment.htm |
| P0. 원천 발생·기록·읽기·확정·공표 시간 및 버전 별도 계측 | 동일 tick/age=0에도 숨은 예약 검출 | https://ref.gs1.org/standards/epcis/2.0.0/ ; https://etcd.io/docs/v3.5/learning/api_guarantees/ |
| P0. 공급 재고 hold와 목적지 입고예정 동시 갱신 | 실물 재고는 수취 시에만 증가 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/reservations.html |
| P0. 단일 원자 예약 기준 및 read-set 재검증 | 이미 구현돼 있으면 동시성 가설 기각 | https://v1-32.docs.kubernetes.io/docs/concepts/scheduling-eviction/scheduling-framework/ ; https://etcd.io/docs/v3.4/learning/api/ |
| P1. 병렬 점수 캐시를 안전하게 재평가 | 관련 상태 변경시 rescore 또는 폐기 | https://kubernetes.io/docs/concepts/scheduling-eviction/scheduler-perf-tuning/ ; https://research.google.com/pubs/archive/41684.pdf |
| P1. trailer/tractor/freight 및 정차점별 남은 경로 검사 | 집하·하역·교환 직후 기존 hard/legal constraints 재검사 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/shared_tabs/ship_mgrs_equipment.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/general/appointments.htm ; https://www.imo.org/en/ourwork/safety/pages/ctu-code.aspx |
| P1. 진행 중 예약과 실제 꼬리 대기·도크 incast 분리 | 평균 재고/평균 부하뿐 아니라 예정과 실제 압력 확인 | https://www.usenix.org/system/files/nsdi24-wydrowski.pdf ; https://www.microsoft.com/en-us/research/publication/data-center-tcp-dctcp/ ; https://sre.google/sre-book/load-balancing-datacenter/ |
| P1. A/B/C 동일 score, 지연만 조작; 중복·진동의 반증 | E0 실제 관측과 B 양성대조, C 개선을 별도로 확인 | https://doi.org/10.1109/TNET.2022.3220931 ; https://doi.org/10.1109/TNET.2020.2980061 ; https://pubsonline.informs.org/doi/10.1287/stsy.2019.0045 ; https://v1-32.docs.kubernetes.io/docs/concepts/scheduling-eviction/scheduling-framework/ |
| P2. P2C는 별도 대안, 예약 대신 사용 금지 | 후보 탐색 감소의 서비스/비용 손실 점검 | https://nginx.org/en/docs/http/ngx_http_upstream_module.html ; https://learn.microsoft.com/en-us/aspnet/core/fundamentals/servers/yarp/load-balancing?view=aspnetcore-10.0 |
| P2. 재현용 공개 구현과 합성 사건 로그 | snapshot replay, 점수별 설명, trace 외생 패턴 활용 | https://kubernetes.io/blog/2025/04/07/introducing-kube-scheduler-simulator/ ; https://github.com/kubernetes/kubernetes/blob/master/test/integration/scheduler_perf/README.md ; https://github.com/Azure/AzurePublicDataset |
| P0. 장부·OTIF·법규·외생 수요 고정 | 기존 경제/서비스/작지 계약 통과해야 채택 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
