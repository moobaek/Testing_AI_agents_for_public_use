---
id: Q125-webgpt
question_id: Q125
domain: logistics
source: webgpt
title: 순서 납입(JIS) 호출에서 세트 중 한 부품이 늦을 때 — 통째로 잠그나 쪼개나
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q125 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q125. 자동차 JIS 호출에서 한 차량의 일부 부품이 늦을 때: 슬롯 보류, 품목별 분리, 순서 변경 및 재순서화 버퍼

조사일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이터. 조사 방식: 일반 채팅에서 직접 웹 검색, 발행기관 원문과 저자·학술지 공개 자료 대조. Deep Research 미사용.

## 0. 결론 및 근거의 범위

**권고: 배송은 품목·공급사별로 독립 처리하되, 차량 또는 해당 공정의 필수 부품에 대해서는 조립 개시·완료를 AND 조건으로 통제한다. 결품 차량을 보류하고 다음 차량을 당기는 정책은 별도의 OEM 승인, 실물 접근성, 변경된 부품 순서의 실현 가능성 및 유한 버퍼 제약 아래에서만 허용한다.** 차량 전체의 부품 출하를 일률적으로 봉쇄하거나, 반대로 모든 부품을 차량과 무관하게 합산하는 두 극단 모두 기본 모델로 채택하지 않는다.

근거는 다음 세 층위다.

- **확립된 규격:** VDA 4986은 OEM과 공급사 간 JIS 호출 데이터 교환에 관한 권고다. UN/EDIFACT DELJIT의 메시지 구조는 순서 상세와 개별 품목 상세를 모두 표현한다. VDA 공식 페이지와 UN 원문: https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm
- **문헌과 산업 사례에서 확인된 운영:** 결품 발생 시 차량 보류 후 대체 차량 투입, 긴급 공급, 누락 부품 후장착, 필수 부품 결품 시 정지가 모두 가능하다. 이는 동일한 의사결정이 아니며 각각의 가능 조건이 다르다. Boysen, Emde, Hoeck, Kauderer (2015), European Journal of Operational Research 242(1), 107–120: https://doi.org/10.1016/j.ejor.2014.09.065 ; 공개 초록 및 본문 발췌: https://www.sciencedirect.com/science/article/pii/S0377221714008042
- **확인되지 않은 일반화:** 특정 차량의 어떤 JIS 부품 하나가 늦으면 모든 공급사의 해당 슬롯 출하를 항상 정지한다는 OEM 공통 규칙, 또는 반대로 어떤 부품이든 항상 부분 조립이 허용된다는 규칙: **not found**. Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg 각각의 현재 결품 예외 코드, 승인 임계값, 재순서화 버퍼 수량, 부품별 후장착 허용표: **not found**. 공개 사례는 방향을 뒷받침하지만 각 공장의 SOP를 확정하지 않는다.

이 보고서는 다음을 구별한다. (1) 표준이 표현하는 데이터, (2) OEM이 계약으로 요구하는 공급, (3) 공장 내 차량 이동 및 조립 가능성, (4) 시뮬레이터에서 시험할 설계 가설. 아래 수식 중 출처가 있는 것은 해당 출처를 달고, 새로 구성한 수식과 시험값은 '제안' 또는 '합성 시험'으로 표시한다.

### 0.1 조사 경로와 한계

사용자 지정 SEEBURGER 페이지에서 출발하여 VDA 공식 영어·독일어 페이지 및 2024년 EDI 권고 목록, UN/EDIFACT D.13A 원문, Magna DELJIT 구현 지침, Volkswagen 공개 DESADV 지침, OEM 공식 생산·물류 자료, 독일·한국 학술자료, 저자 공개 데이터 및 CSPLib/ROADEF 벤치마크를 확인했다. 검색어는 VDA 4916/4986, PAB/DELJIT, JIS reorder, sequence break, pearl chain/Perlenkette, AS/RS, mixed-bank, vehicle failure, production synchronized call-off, 자동차 조립 서열 등이다.

VDA 공식 v3.0 발행 페이지와 권고 목록은 직접 읽었으나, 발행 페이지에서 안내하는 ZIP 본문 파일은 이번 웹 환경에서 열지 못했다. 따라서 v3.0의 전체 세그먼트·예외 처리 규정을 검증했다는 의미는 아니다. 해당 판의 정확한 구문과 전송 조건: **not found**(원문 ZIP 미열람). 일부 Elsevier·Taylor & Francis 본문 직접 열기는 403/429였으므로 해당 논문은 접근 가능한 발행사 발췌, 저자 소속기관 기록 및 공개 원문에 한해 인용했다. PDF의 텍스트는 읽었으나 일부 페이지 이미지 호출이 실패했다. 저자 제공 ZIP도 링크 확인과 실제 다운로드 검증을 구별한다. 조사 범위는 공개 자료이며 OEM 사내 SOP·계약 부속서·원시 생산 이력에는 접근하지 않았다.

## 1. (a) 무엇을 잠그는가: 운영 정의 및 결정 시점 정보

### 1.1 세 개의 서로 다른 슬롯

| 대상 | 정의 | 한 항목 결품 시 의미 |
|---|---|---|
| 차량 생산 슬롯 | 특정 조립 라인에서 예정된 차량/생산번호의 순번 및 예정 시각 | 필수 부품 결품이면 그 차량의 해당 공정 시작을 막는다. 차량 보류, 대체 차량 투입, 빈 슬롯, 정지 등은 별도 정책이다. |
| 공급 슬롯 | 특정 공급사·부품군·납품처에 주어진 JIS 호출의 순번·시간 및 품목 행 | 다른 공급사 주문까지 잠그는 것과 동일하지 않다. 각 호출은 별도로 추적하고 유효한 변경/취소/재주문을 처리한다. |
| 물리 포장/랙 슬롯 | 시퀀스 랙·대차·컨테이너의 특정 위치 또는 차량별 키트 | 랙 접근 방식, 포장 무결성, 취급 및 안전 제약에 따라 건너뛰기·재정렬·별도 배송 가능 여부가 달라진다. |

이 구분은 본 보고서의 모델링 제안이다. 근거: UN/EDIFACT의 sequence group와 line item 구조(https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm), 혼류 조립 재순서화의 물리 버퍼 구성을 분류한 Boysen, Scholl, Wopperer (2012), EJOR 216(3), 594–604 (https://doi.org/10.1016/j.ejor.2011.08.009), 결품 대응을 분류한 Boysen et al. (2015) (https://doi.org/10.1016/j.ejor.2014.09.065).

차량 생산번호와 순번을 동일한 식별자로 쓰지 않는다. 순번은 변경될 수 있지만 생산 주문 식별자는 추적을 위해 보존한다. VIN이 모든 호출에 필수라는 단정은 **not found**. 본 모델에서는 익명의 vehicle_id/production_order_id를 기본으로 하고, OEM의 실제 생산번호, 차체 식별자, 고객 주문번호, VIN은 별개의 선택 필드로 둔다.

### 1.2 VDA 4916 → 4986 및 호출의 의미

출발 자료 SEEBURGER, 'What Is a VDA 4916 Message?', 2023-07-26 발행, 2026-05-05 갱신: https://www.seeburger.com/resources/good-to-know/edi-vda-4916-message . 기존 4916을 생산 순서에 맞춘 부품 수요 전달 방식으로 설명하며 4986으로의 대체를 명시한다. 다만 EDI 솔루션 사업자의 설명이므로 최종 규격 판정은 VDA에 둔다.

| 규격/문서 | 확인된 내용 | 출처(원문 URL) |
|---|---|---|
| VDA 4916 | 1991년 5월 생산동기 호출(PAB) 전송용 flatfile. 2024년 8월 VDA 목록 p.16에서 황색, 4986으로 대체되었으나 사용 잔존 | https://www.vda.de/dam/jcr%3A0f97444c-dc98-4216-8b5d-51ff7a3e9258/Liste%20der%20Empfehlungen_EDI%20und%20warenbegleitende%20Papiere%202023-07.pdf |
| VDA 4986 | v3.0, 2022년 3월 판, 2022-11-16 발행 페이지. EDIFACT 생산동기 JIS 호출. VDA 목록 p.53 녹색 | https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; https://www.vda.de/de/aktuelles/publikationen/publication/vda-4986---jis-lieferabrufe--pab--v3.0-2022-03 |
| UN/EDIFACT DELJIT D.13A | 고객이 납품 순서와 JIT 일정을 구체화하는 메시지. DELFOR 보완. SG4에 SEQ/DTM/GIR/LOC, 그 하위 SG8에 개별 LIN 품목 정보와 수량 관련 그룹 | https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm |
| Magna Global DELJIT/VDA 4986 v1.2.1, 2018년 5월 | 실제 구현 예로 순서 신설·대체·취소, 제조 참조번호, 재주문 정보, 예정 도착 시각, 품목 행을 표현 | https://supplyweb.magna.com/guidelines/files/04_vda/V1.2%20MSF%20-%20VDA4986%20Guideline.pdf |
| Volkswagen VDA 4987 T2 DESADV, VDA 3.0/VW 4.0, 2025-03-28, p.147 | 손상된 JIS 부품의 재주문 참조를 225로 표현하며 DELJIT의 BGM.DE1001=225와 연결하는 실제 OEM 출하통지 규칙 | https://vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/lieferscheindaten/vda_4987___global_desadv/VDA4987_T2_Lieferavis_VWGroup_EN.pdf |

이들 문서에서 순번과 품목을 구분하고 재주문을 표현할 수 있음은 확인된다. 이것이 모든 JIS 차량 결품에 대해 품목별 분할 출하가 허용된다는 계약상 보증은 아니다. VW의 손상품 재주문은 분리된 부품 복구가 가능한 정보 흐름의 증거이며, 처음부터 공급이 늦은 경우의 전 OEM 공통 대응 규칙이라는 증거는 아니다.

Magna 구현 문서의 구체적인 매핑은 다음과 같다. 구판 공급사 구현 예시일 뿐 v3.0의 모든 OEM 필수 필드로 사용하지 않는다.

| 메시지 정보 | Magna 구현상의 예 | 내부 모델 필드 제안 |
|---|---|---|
| 호출 유형 | FTX 코드 AAA(주문 예고), AAB(JIS 예고), AAC(JIS 호출), AAD(상태) | call_type, received_tick |
| 순서 상태 | SEQ 1229: 37 취소, 38 대체, 39 신규 | action, revision, original_sequence, current_sequence |
| 순서 번호 | SEQ 1050 | sequence_position, sequence_scope |
| 차량/제조 참조 | GIR set type 4, AN 제조 참조, XA 모듈, XN 조립 라인 | production_order_id, module, line_id |
| 시간·장소 | DTM 생산/도착 정보, LOC 소비 위치 | expected_arrival_tick, point_of_use, due_tick |
| 품목 | LIN 및 수량 관련 세그먼트 | part_id, variant, qty |
| 재주문 | GIR 재주문 정보, AAC/PAN 등 해당 구현의 호출 표현 | reorder_id, original_call_id, reason |

출처: Magna 2018, FTX p.9, SG4/SEQ pp.24–25, GIR pp.28–29 등(표지 버전과 페이지 푸터가 혼재하므로 세그먼트로 식별): https://supplyweb.magna.com/guidelines/files/04_vda/V1.2%20MSF%20-%20VDA4986%20Guideline.pdf ; 일반 DELJIT 구조: https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm

### 1.3 결정 시점의 정보 집합

제안: 시점 t에서 정책이 알 수 있는 정보 집합을 $\mathcal F_t$라 둔다. 다음 데이터는 해당 시점까지 수신·측정된 값만 제공한다.

| 정보 | 필드 | 미래 누출 금지 |
|---|---|---|
| 주문·순서 | 생산번호, 라인, 원순번, 현재 승인 순번, 순서 버전, 필요 부품/수량, 예정 소비 시각 | 나중에 도착하는 재호출을 미리 사용하지 않음 |
| 실물 | 품목·변형, 차량 예약, 위치, 품질 승인, 랙/대차 위치, 소비 가능 시각 | 실제 미래 트럭 도착을 정책에 직접 노출하지 않음 |
| 운송 | ASN, 현재 차량/화물 위치, 운송·도크 상태, ETA 및 오차 추정, 운전자 제약 | ETA와 미래 실제 도착을 구분 |
| 차량/공정 | 차량 접근 가능 여부, 현재 공정, 라인 가동 상태, 결품 목록, 후장착 가능 여부 | 아직 판정되지 않은 품질 정보를 알 수 없음 |
| 정책 | 동결 기간, 변경 승인, 재주문, 버퍼 용량·취출 제약, 최대 보류, 운송 비용 | 동결 이후 무조건 순번 변경 허용 금지 |

BMW Oxford의 JIS50/53 운영 사례는 호출 시점과 최종 순서 확정 시점이 달라질 수 있음을 보여준다. 원문의 산업 전문지 인터뷰(직접 취재 자료이지만 정식 SOP는 아님): https://www.automotivelogistics.media/vehicle-logistics/mini-plant-huge-complexity/186289 . 온라인 버퍼 제어의 정보 제약: Lübben, Pries, Sikora (2023), Computers & Industrial Engineering, 175, 108857, https://doi.org/10.1016/j.cie.2022.108857 ; https://www.sciencedirect.com/science/article/pii/S0360835222008452 .

결정권을 분리한다: 공급사/물류 관리자는 출하·긴급 보충 후보를 선택하며, OEM 생산 제어기는 차량의 보류·투입·재삽입을 승인한다. 시뮬레이터에서 트럭 배차 레버가 OEM의 순서 변경 승인까지 자동 획득하는 것으로 가정하지 않는다. 이 분리는 메시지 교환 규격과 공장 제어를 구별하기 위한 설계 권고다.

## 2. (b) 표준적인 처리 방법 및 수학적 모형

### 2.1 대응 의사결정

Boysen et al. (2015)의 결품 대응 분류와 Hottenrott, Waidner, Grunow (2021), 'Robust car sequencing for automotive assembly', EJOR 291(3), 983–994의 차량 제거·후속 순번 당김 사례를 바탕으로 다음 실행 정책을 구성한다. 출처: https://www.sciencedirect.com/science/article/pii/S0377221714008042 ; https://portal.fis.tum.de/en/publications/robust-car-sequencing-for-automotive-assembly/ ; https://doi.org/10.1016/j.ejor.2020.10.004 .

| 방법 | 실행 가능 조건(제안) | 비용·상태 전이 |
|---|---|---|
| 원순서 유지·대기 | 선두 차량을 당장 투입할 수 없고 순서 변경 불가 | 대기 또는 실제 자재 부족 정지; 결품 물류 우선 처리 |
| 차량 보류 후 후속 차량 투입 | 후속 차량이 접근 가능하고 해당 부품도 실제 준비됨; OEM 승인 및 버퍼 공간 확보 | 원차량 HOLD; 후속 차량 START; 순서 버전 및 부품 재정렬 작업 기록 |
| 긴급 부품만 보충 | 해당 품목 부족이 사전 탐지되고 실현 가능한 운송·도크 수단 존재 | REORDER/EXPEDITE; 기존 공급사·부품의 준비 상태 유지; 실제 비용 부과 |
| 일부 공정 진행 및 후장착 | 누락 부품이 공정상 후장착 가능하며 후장착 공간, 인력, 품질 절차가 유효 | INCOMPLETE/REWORK; 정상 완료·출하 금지; 작업 완료 후 CLOSE |
| 필수품 결품으로 라인 정지 | 대체 차량, 재순서화 및 후장착 모두 불가능하고 현재 공정에 필수품 부족 | MATERIAL_STOP; 정지 시간 누적 |
| 가상 재순서화 | 차체의 확정 사양이 호환되며 고객 주문 재할당 승인 | 주문-차체 연결 갱신; 부품 이력 및 변경 비용 유지 |

이것은 운영 가능성의 분류이지 모든 OEM에 위 순서대로 의무적으로 실행하는 표준 순서가 아니다. 품목군별로 어느 행동이 실제 허용되는지는 **not found**. Toyota가 설명하는 Jidoka의 품질 보호 정지는 결품 예외를 무시하거나 불완전 차량을 정상 완료 처리해도 된다는 근거가 아니다: https://global.toyota/en/company/plant-tours/production-system/ .

### 2.2 차량별·공정별 AND 조건과 부품 분리

다음은 TAKT용 제안 수식이다. 모든 시간은 tick(30초), 수량은 해당 품목의 정수 개수로 통일한다.

- $v$: 차량 또는 생산 주문; $p$: 부품 또는 변형; $s$: 조립 공정/스테이션; $j$: 물리 공급 단위.
- $r_{vps}$: v가 s에서 요구하는 p의 수량 [개].
- $I_{vp}(t)$: v에 예약되어 사용 가능한 p의 수량 [개].
- $U_p(t)$: 예약되지 않은 호환 일반품 p 수량 [개].
- $a_{vps}(t)$: 해당 시점에 그 차량·공정에 안전하게 할당 가능한 p 수량 [개]. 이 값은 단순 전체 공장 재고가 아니라 실제 위치, 도달 가능성, 품질 및 호환성까지 반영한다.
- $P^{hard}_{vs}$: 공정 s를 시작하기 전 필수 품목 집합. 후장착 허용 품목은 별도 $P^{defer}_{vs}$로 정의하되 품질 승인 없는 경우 기본적으로 hard로 처리한다.
- $\mathbf1[\cdot]$: 참이면 1, 아니면 0.

$$
m_{vps}(t)=\max(0,r_{vps}-a_{vps}(t)),\qquad
G_{vs}(t)=\prod_{p\in P^{hard}_{vs}}\mathbf1[m_{vps}(t)=0].
$$

$$
G^{close}_v(t)=\mathbf1[\text{모든 필수 공정 완료}]\prod_{p\in P_v}\mathbf1[\text{필요 수량 장착·검사 완료}].
$$

공정 시작의 gate는 $G_{vs}=1$이 필요조건이며 라인 유휴, 차량 접근성 등 다른 제약도 충족해야 한다. 후장착 모형을 추가하지 않은 현재의 배치 방식은 $P^{hard}_{vs}=P_v$인 축약 모형으로 본다. 일반품 배분에서 차량별로 동일 재고를 이중 계산하지 않도록 $\sum_v x_{vp}(t)\le U_p(t)$를 강제한다. $x_{vp}$는 미예약 일반 재고에서 v에 새로 배정하는 수량이다.

완료에 필요한 여러 품목의 실제 사용가능 시각을 $A_{vp}$라 하면, 각 품목이 계속 유효하게 예약되며 추가 경쟁·운반이 없다는 제한된 경우 차량 키트 준비 시각은

$$
R_v=\max_{p:r_{vp}>0}A_{vp}.
$$

일반적인 경쟁·예약 변경·랙 제약 환경에는 이 max 식 대신 상태 기반 gate를 사용한다. 품목별 독립 지각량 $[A_{vp}-d_{vp}]^+$의 합은 차량 준비 지각량 $[R_v-d_v]^+$과 다른 양이다. 예를 들어 A차에 두 부품이 동시에 10틱 늦는 경우 차량의 준비 지각은 10틱이지 20틱이 아니다. 여러 공급사에 동시에 지각 비용을 기록하는 공급 계약의 문제와 한 차량의 생산 손실을 구분한다.

근거 연결: Boysen et al. (2015)의 필수품 결품 정지/후장착 가능성, Hottenrott et al. (2021)의 결품 차량 제거, UN DELJIT의 품목별 정보 구조. https://doi.org/10.1016/j.ejor.2014.09.065 ; https://doi.org/10.1016/j.ejor.2020.10.004 ; https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm . 위 수식 자체는 VDA 표준 수식이 아니라 해당 운영 의미를 구현한 모형이다.

### 2.3 순서 변경과 버퍼: 물리적 제약

**물리적 재순서화와 가상 재순서화는 다르다.** Meissner (2010), 'Controlling just-in-sequence flow-production', Logistics Research 2, 45–53, DOI https://doi.org/10.1007/s12159-010-0026-5 ; 공개 논문 전문 https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf 에서 차체 재배열과 주문 재할당을 구분한다. Lübben et al. (2023) 역시 물리 및 가상 방식을 함께 연구한다(https://doi.org/10.1016/j.cie.2022.108857). 후자는 완성된 서로 다른 차량에서 부품을 임의 교환해도 된다는 의미가 아니다.

| 버퍼 형식 | 실제 가능한 동작 | 모델링 |
|---|---|---|
| FIFO | 선두부터 취출; 우회 통로 없으면 중간 차량/부품 선택 불가 | 큐 head만 eligible |
| 다열 FIFO/mix-bank | 각 열의 앞쪽 차량 중 선택; 같은 열 중간 원소 직접 취출 불가 | 각 lane 길이·head·진입 할당 기록 |
| mix-bank + overtaking lane | 지정된 우회로로 일부 지연 차량의 추월 복구 | 우회로 용량 및 진입 조건을 별도 모델링 |
| AS/RS random access | 물리적으로 접근 가능한 저장 위치에서 선택 가능 | 저장·취출 동시 처리량, 입출고 지연 및 총용량 포함 |
| 보류·수리 구역 | 누락/결함 차량 또는 부품 보류 후 재삽입 | HOLD/REWORK 상태, 보류 공간, 복구 작업 시간 |
| 품목 순서화 버퍼 | 이미 입고된 부품을 차량 소비 순서로 재배열 | 차량 버퍼와 다른 자원·단위(개/랙/대차)로 기록 |

출처: Meissner (2010) §4.2–4.3 위 공개 전문; Boysen, Scholl, Wopperer (2012), EJOR, https://doi.org/10.1016/j.ejor.2011.08.009 ; Inman (2003), International Journal of Production Research 41(5), 847–863, https://doi.org/10.1080/0020754031000069599 (발행사 메타데이터와 초록; 본문 직접 접근 실패).

제안: 시간 t의 버퍼 종류 k에 대해

$$
b_k(t+1)=b_k(t)+u_k(t)-w_k(t),\qquad 0\le b_k(t)\le B_k.
$$

$B_k$는 해당 버퍼의 최대 수용 단위, $b_k$는 점유량, $u_k,w_k$는 틱 동안 반입·반출 수량이다. 차량 버퍼는 대, 부품 버퍼는 품목 개수/랙/표준 위치로 단위를 고정한다. 랙 안쪽 품목에 접근하려면 앞의 부품을 꺼내야 한다면 그 동작과 임시 보관 공간도 계측한다. 동일 틱에 입출고가 일어나도 실제 사건 순서와 일시적 용량 위반을 확인한다.

현재 승인 순서 $\pi^c_t$, 원래 확정 순서 $\pi^0$, 실제 투입 순서 $\pi^a$를 분리한다. 순번 변경 승인과 변경 전파, 랙 재배치가 완료되기 전에는 단순히 배열 인덱스만 변경하여 투입하지 않는다.

### 2.4 버퍼 용량 산정의 문헌 수식

Meissner (2010) 식 (4)은 기존 순서를 복구하는 random-access AS/RS에서 가장 큰 양의 순서 변위가 $SD^+_{\max}$일 때, 늦게 도착한 차량도 일단 저장해야 하는 조건에 대해 다음을 제시한다.

$$
B_{SA=100\%}=SD^+_{\max}+1.
$$

단위는 차량 위치 수. $SD_i=\text{실제 순위}-\text{목표 순위}$이며 $SD^+_{\max}$는 복구 대상 차량 집합의 최대 양의 변위이다. 실제 도착 순서와 복구할 원순서를 확보해야 한다. 이 식은 순위 교란 복구 모형의 크기 산정이며, 영구 누락 차량, 유한 처리량, 입출고 시간, 부품 가용성, 후속 공정 정지 등을 자동으로 해결하지 않는다. 무작위 지연의 미래 최대값을 온라인 제어기에 주면 정보 누출이다. 훈련 자료에서 분포를 추정하고 검증 자료로 확인한다.

Urnauer, Bosch, Metternich (2019), 'Simulation-based Optimization of Sequencing Buffer Allocation in Automated Storage and Retrieval Systems for Automobile Production', Proceedings of the 2019 Winter Simulation Conference, pp.1602–1613, https://www.informs-sim.org/wsc19papers/161.pdf 에서는 공유 AS/RS의 여러 순서화 지점 간 위치 배분을 다음과 같이 정의한다(식 5–6을 정리).

$$
\max_X SA(X),\qquad \sum_{k=1}^{m} x_k\le c,\quad x_k\ge0,\quad x_k\in\mathbb Z.
$$

$m$은 버퍼 지점 수, $x_k$는 할당 위치 수, $c$는 공유 총용량, $SA$는 순서 준수율이다. 논문은 시뮬레이션으로 용량 배분의 한계효과를 탐색한다. TAKT에서는 서로 다른 단위인 차량 위치와 부품 랙 위치를 같은 $c$에 합산하지 않는다. 출처: 위 논문 §2, §4.

### 2.5 실제 순번을 선택하는 온라인 정책

제안하는 최소 정책은 순번 복구 우선 휴리스틱이다. 먼저 선두 차량이 준비되면 순서대로 투입한다. 준비되지 않으면 긴급 배송 또는 대기 후보를 구성한다. 허가된 경우에만 유한한 접근 가능 집합 $\mathcal E_t$에서 후속 준비 차량을 선택한다.

$$
\mathcal E_t=\{v: v\text{가 실제 취출 가능},\ G_{vs}(t)=1,\ \text{승인·공정·버퍼 제약 만족}\}.
$$

$$
v^*(t)=\arg\min_{v\in\mathcal E_t} \bigl(\operatorname{pos}_{\pi^0}(v),d_v,\text{stable-id}_v\bigr).
$$

위는 사전식 우선순위이며 d는 원래 납기 tick. tie-break까지 고정해 결정론적으로 재현한다. 준비 차량이 하나도 없을 때에는 정지/대기를 기록한다. 반복적으로 원차량을 미룰 수 있으므로 보류 만료 및 재삽입 실패를 별도 위험으로 제한한다. 이 우선순위는 Meissner의 가능한 원순번 복구와 일치하는 단순화이나 차량 부품 준비 gate와 승인 조건은 TAKT 추가 설계다. https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf .

다음 단계에서는 혼류 조립의 옵션 제약을 추가한다. 옵션 o를 필요로 하는 차량 여부 $z_{vo}\in\{0,1\}$, 허용량 $H_o$, 창 길이 $N_o$[대], 슬롯 k에 차량 v를 배치하는 변수 $y_{vk}\in\{0,1\}$에 대해 고전적 car sequencing 제약은

$$
\sum_{k=u}^{u+N_o-1}\sum_v z_{vo}y_{vk}\le H_o.
$$

$$
\sum_v y_{vk}=1\quad(\text{활성 슬롯}),\qquad \sum_k y_{vk}\le 1.
$$

고정된 전체 차량 집합을 모두 배치하는 정적 문제에서는 두 번째 식도 등호다. 결품·정지·보류가 있는 유한 온라인 문제에서는 미투입 차량과 빈 슬롯을 따로 기록한다. 용량 위반이 현실에서 단순 불허인지 추가 인력·과부하 비용으로 허용되는지는 공정별로 설정한다.

근거: Barbara Smith 제안 CSPLib 001 Car Sequencing, https://www.csplib.org/Problems/prob001/ ; Prandtstetter, Raidl (2008), 'An integer linear programming approach and a hybrid variable neighborhood search for the car sequencing problem', EJOR 191(3), 1004–1022, https://ideas.repec.org/a/eee/ejores/v191y2008i3p1004-1022.html . Hottenrott et al. (2021)은 실패 확률을 고려한 견고 순서 생성에서 branch-and-bound와 adaptive large neighborhood search를 제시한다. 이는 사전 순서 설계이고, 늦은 트럭을 실시간 배차하는 문제와 동일하지 않다. https://doi.org/10.1016/j.ejor.2020.10.004 .

### 2.6 순서·물류·원가를 연결하는 평가식

다음 목적함수는 프로젝트의 기존 장부에 맞춘 제안이다. 새로운 비용 단가는 현장 측정 또는 독립 보정 전에는 확정하지 않는다.

$$
J_H=C_{stop}+C_{late}+C_{truck}+C_{inv}+C_{other}+C_{seq,extra}.
$$

$C_{seq,extra}$는 기존 장부에 없는 실제 재정렬 작업, 긴급 운송 할증, 후장착, 추가 취급 등의 비용만 추가한다. 이미 truck/fuel/wage/holding 항목에 들어간 것은 중복 부과하지 않는다. 안전·품질·운전자 법규 위반은 낮은 벌금으로 구매할 수 있는 항목이 아니라 하드 제약으로 둔다.

$t=0,\ldots,H-1$에서 $S_{\ell}(t)$는 라인 $\ell$이 생산 예정이고 다른 개시 조건은 만족하지만 자재/순서 문제로 생산 불가할 때 1인 상태 표시자다. 기존 판의 정지 계측을 유지하되 라인이 이미 작업 중인 틱, 계획 정지, 순서 잠금만으로 발생한 대기 등을 분류한다.

$$
C_{stop}=\sum_{\ell,t} c^{stop}_{\ell}S_{\ell}(t).
$$

$c^{stop}_{\ell}$은 비용 단위/tick. 여러 결품이 한 라인을 동시에 멈춘 경우 동일 라인-틱의 정지비를 한 번만 부과한다.

주문 i의 수량 $q_i$, 원래 납기 $d_i$, 실제 정상 완료 tick $C_i$, 지각 단가 $c_i$[비용/(개·tick)]로 두면 기존 종료 시 부과 방식은

$$
C^{close}_{late}(H)=\sum_{i:C_i\le H}c_iq_i[C_i-d_i]^+ .
$$

열린 주문의 $C_i$는 관측되지 않은 것으로 처리한다. 유한 기간에 실제 누적한 지각 비용의 하한을 기록하는 보조 장부는

$$
\widetilde C_{late}(H)=\sum_{i\in \mathcal W_H}c_iq_i[\min(C_i,H)-d_i]^+
$$

이다. $\mathcal W_H$는 평가 기간에 유효하게 발행되어 해당 장부의 대상인 주문이며 초기 이월 주문은 기초 지각분을 별도 보정한다. 열려 있으면 $C_i=\infty$로 평가한다. 동일 주문을 매 틱 누적하는 경우 종료 순간 기존 전체 지각비를 다시 더하지 않는다. 이 식은 종료 시점까지 이미 경과한 비용이며 미래 완료까지 발생할 비용은 아니다. 부분 완료 허용 시 개별 완료 수량을 추적해야 하지만 현재의 배치 전체 완료 정의에는 위 식을 그대로 적용한다.

정시율은 사용자가 지정한 기존 정의를 고정한다.

$$
\mathcal D_H=\{i:0\le d_i\le H,\ i\text{는 평가 대상 유효 주문}\},\qquad
OTIF_H=\frac{\sum_{i\in\mathcal D_H}\mathbf1[C_i\le d_i,\ \text{in-full}]}{|\mathcal D_H|}.
$$

분모 0이면 NA. 이 지표는 차량 순서 준수율 SA와 다르다. 변경된 순번이나 재호출을 이유로 원래의 $d_i$를 소급하여 재설정하지 않는다. 정당하게 승인된 변경 납기로 계산한 보조 지표는 원래 납기 지표와 분리한다.

출처 구별: 위 장부식 및 정시율은 사용자 제공 정의의 수학적 정리와 내부 프로젝트 브리프(00-PROJECT-BRIEF.md, 공개 URL 없음), 그리고 유한 종료 편향 방지를 위한 본 보고서 제안이다. Boysen et al. (2015)은 결품 시 대응 비용이 달라진다는 근거이지 이 장부식의 원 출처는 아니다. https://doi.org/10.1016/j.ejor.2014.09.065 .

배차 후보 a의 물류 효용은 동일 상태 및 동일 외생 사건 조건에서 hold와 비교한다.

$$
V(a\mid\mathcal F_t)=E[J_H(\text{hold})-J_H(a)\mid\mathcal F_t].
$$

이것은 설계 제안이다. 차량 키트의 한 부품만 도착해서 아직 다른 필수품이 늦으면 당장의 정지 감소가 없을 수도 있다. 후보를 각각 독립 평가한 값을 더하면 상호보완성 때문에 이중계산될 수 있으므로 투어 번들 단위로 비교한다. 실제 미래를 아는 오프라인 oracle의 결과는 상한 비교로만 사용한다.

## 3. 순서 단절의 지표: 무엇을 어떻게 센 것인가

Meissner (2010), Logistics Research 2, 45–53, §3; https://doi.org/10.1007/s12159-010-0026-5 ; https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf . Urnauer et al. (2019), WSC, §2; https://www.informs-sim.org/wsc19papers/161.pdf .

같은 비교 대상 차량 n대의 원래 순위 $p_i^0$와 실제 순위 $p_i^a$를 비교한다(정상 취소는 별도 사건으로 분리).

$$
SD_i=p_i^a-p_i^0,\quad ASD=\frac1n\sum_{i=1}^n|SD_i|,\quad
SA_{late}=1-\frac1n\sum_{i=1}^n\mathbf1[SD_i>0].
$$

SD, ASD 단위는 순서 위치 [대/position], SA는 비율(백분율 표시 시 100 곱함). Urnauer et al.의 late-only 정의를 사용했다. Meissner는 지연을 중심으로 한 위반 정의와 위반 판정을 위한 보정 알고리즘(Fig.4)도 설명하므로 모든 논문의 SA 값이 단순 양의 SD 개수와 정확히 같은 지표라고 가정하지 않는다.

TAKT 보조 지표(제안):

$$
SA_{exact}=\frac1n\sum_i\mathbf1[SD_i=0],
$$

$$
SB(t)=\left|\{i:p_i^0\le p^*_{\max}(t),\ i\text{ 미투입},\ i\text{ 유효}\}\right|
$$

여기서 $p^*_{\max}(t)$는 그때까지 실제 투입된 차량의 최대 원순번이다. SB는 이미 추월된 미투입 차량 개수로, Meissner의 sequence backlog 개념을 상태 기반으로 옮긴 제안이다. 아직 선행 차량이 추월되지 않았어도 납기를 넘기면 아래 overdue backlog에서 확인한다.

$$
BO(H)=\sum_{i\in\mathcal D_H}\mathbf1[C_i>H],\qquad
BO_q(H)=\sum_{i\in\mathcal D_H}q_i\mathbf1[C_i>H].
$$

| 지표 | 분모·단위 | 필요한 이유 |
|---|---|---|
| original SA/ASD | 완전한 공통 차량 코호트 n대 | 원래 순서에 대한 안정성 |
| current SA/ASD | 해당 승인 버전과 동일 코호트 | 변경 이후 부품/차량 동기화 준수 여부 |
| exact-position rate | 같은 n대 | late-only SA와 분리 |
| SB(t), 최댓값, 시간적분 | 대, 대·tick | 추월·미복구 부담 |
| 원래 납기 OTIF, 열린 주문 수 | 원래 납기 도래 주문 수, 건/개 | 기간 말 미완료를 숨기지 않음 |
| 물리적 재정렬 | 작업 건수, 취급시간, 랙·차량 이동 수 | SA 개선의 자원 비용 |
| 결품 대기, 순서 잠금, 품질 정지 | 라인별 tick | 원인 중복을 막고 행동 효과를 구분 |
| 잘못된 장착/예약 유용 | 건 | 하드 실패 |
| 긴급 재주문·재배송 | 건, 개, 비용 | 공급 대응 효과와 추가 비용 |
| 미완성·후장착 | 건, 대·tick, 비용 | 조립 개시와 출고 가능 완료 분리 |

유한 기간 중 전체 순열이 완성되지 않으면 완료된 차량만 골라 실제/원순위를 새로 매기는 방식은 지연을 숨긴다. 따라서 공통 코호트가 완료될 때까지 별도 고정된 관찰 기간을 두거나, 미완료가 있는 경우 관측 SA는 별도 표시하고 전체 SA는 NA 및 미완료 비율을 병기한다. 원순번과 실제 카운터를 함께 저장한다. 8.6일 공식 장부의 종료를 임의 연장하지 않으며 후속 관찰의 비용·완료 시각은 보조 결과로 남긴다.

## 4. (c) 보고된 수치와 적용 조건

### 4.1 문헌의 실측/실험/사례

| 출처 | 수치 | 의미 및 적용 조건 |
|---|---|---|
| Boysen et al. (2015), EJOR, https://doi.org/10.1016/j.ejor.2014.09.065 ; https://www.sciencedirect.com/science/article/pii/S0377221714008042 | 조립 사이클 60–90초(= 2–3 tick) | 문헌이 언급한 전형적 자동차 조립 사이클. 현재 각 판의 속도나 특정 부품 보충 주기로 간주하지 않음 |
| Meissner (2010), Logistics Research, https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf §4.3/Table 1 | 총 40 위치, 기본 4열×10, 초기 점유율 70%; FIFO SA 28.2%, ASD 21.8; mix-bank 74.2%, 17.0; 우회로 포함 74.2%, 14.1; random access AS/RS 86.9%, 13.6 | 특정 입력 순서 교란에 대한 예시 모의실험. 순서 안정성 수치이며 OTIF 또는 지각비 개선율 아님 |
| 동일 Meissner §4.3/Fig.8, 위 URL | 점유율 20–90% 변화 시험; 일반 mix-bank 약 50% 부근, 우회 포함 50–70% 부근에서 좋은 결과 | 특정 버퍼 형태 및 교란 조건에서의 모의실험 결과. 일반 안전 재고 목표로 전용 금지 |
| Urnauer et al. (2019), WSC, https://www.informs-sim.org/wsc19papers/161.pdf Fig.7/§3.4 | SA 90% 달성에 ASD 39.2에서 약 80 위치, ASD 109.6에서 약 200 위치 | 특정 AS/RS 모의실험; 총 10,000대 중 중앙 8,000 순번 평가. 해당 교란 분포와 취출 모형이 유사해야 비교 가능 |
| 같은 WSC 논문 §1, 위 URL | 독일 VW 사례의 공유 AS/RS 1,000 위치(인용된 선행 사례) | 차체용 저장 위치. 문헌의 2차 사례 인용이며 실측 로그 미확인. TAKT의 트럭 부품 랙 수치가 아님 |
| Stauder, Kühl (2022; online 2021), Flexible Services and Manufacturing Journal 34, 709–747, https://link.springer.com/article/10.1007/s10696-021-09430-x §5.2 | 익명 산업 사례 AS/AR 653 위치, 약 절반 재순서화 예약; 지연 분류 임계 400 cycles; SA 목표 >95% | 차체 버퍼 실사례의 구성 및 전문가 지정 임계. 가상 재순서화/보류를 일반적으로 허용하지 않는 연구 대상이므로 다른 OEM에 이식하지 않음 |
| Hottenrott, Waidner, Grunow (2021), EJOR, https://portal.fis.tum.de/en/publications/robust-car-sequencing-for-automotive-assembly/ | 기대 작업 과부하 72% 및 80% 감소 | 유럽 익명 OEM 데이터 기반 시뮬레이션에서 각각 산업 해법 및 실패 무시 문헌 해법 대비. 비용이나 라인 정지 감소율이 아님 |
| Lübben, Pries, Sikora (2023), C&IE, https://www.sciencedirect.com/science/article/pii/S0360835222008452 | 생성된 1,050 인스턴스, 개별 결정 계산 1초 미만이라는 논문 결론 | 온라인 버퍼 제어 문제의 계산 사례. 현재 TAKT 전체 물류 재실행 시간의 보증 아님 |

Meissner의 수치를 독립적으로 재현하기 위한 입력 순열 원시 파일: **not found**. Urnauer 등의 Java 구현 원본 및 실험 전체 입력 파일의 공개 라이선스: **not found**. Hottenrott의 실제 OEM 주문·실패확률 원시 데이터 공개 다운로드: **not found**. 숫자는 논문에 제시된 대상에만 적용한다.

### 4.2 대상 판에 연결되는 실제 OEM 근거

| 판/공장 | 공개 확인 내용 | 아직 확인되지 않은 것 |
|---|---|---|
| BMW Leipzig | BMW 2008년 언론 자료 p.51: 통합 공급센터, 하루 약 10,000 m³ 자재 이동, 약 80% 부품에 대한 JIT/JIS 설명(두 방식의 독립 비중은 제시하지 않음). https://www.press.bmwgroup.com/global/article/attachment/T0081773EN/123532 | 현재 JIS 부품군별 호출 기간, 차량 보류·부분 출하 SOP, 버퍼 위치 수: not found |
| BMW Regensburg | BMW 공식 2024-10-29 발표: 차량별 순서화 부품 공급, 클라우드 기반 ATS, 57초당 차량 1대. https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory%3A-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en | 특정 부품 지연 시 순번 고정/해제 조건과 현재 버퍼 크기: not found |
| Škoda Mladá Boleslav | Škoda 공식 2018-11 발표: 자동 소부품 창고에서 조립 순서에 맞게 출고, 71,000 소형 적재용기 수용, 입고와 피킹 각각 최대 580 용기/h. https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ | 71,000은 전체 용기 보관량으로 차체·결품 전용 버퍼가 아님. 결품 슬롯 잠금 및 재정렬 용량: not found |
| Toyota Mikawa 지역 | Toyota 공식 TPS 투어에서 필요한 품목을 사용 순서·시점에 맞춰 공급하고 이상 시 정지하는 원리 설명. https://global.toyota/en/company/plant-tours/production-system/ | Mikawa 개별 공장 VDA 4986 적용 여부, 차량별 결품 승인·보류 SOP: not found |
| Hyundai Asan | 옥영석·김병수·배준희(2014), 한국산업경영시스템학회지 37(3), 8–15, Paint-In 정보 및 일일 생산계획 활용 실시간 서열 관리 연구. https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART001914178 ; https://db.koreascholar.com/Article/Detail/319534 | 이 논문만으로 Asan 공장의 현행 정책을 특정할 수 없음. Asan 차량·품목별 버퍼 및 SOP: not found |
| BMW Spartanburg | BMW 물류 책임자 취재 기사에서 부품군별 호출/공급 차이, 근거리 JIS 공급과 현장 재고 설명. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 | 현재 전체 JIS 규칙, 실제 차량별 순서 단절률, 차량·품목별 잠금 분포: not found |

57초와 30초 tick의 비정수 변환은 57/30=1.9 tick이다. 2 tick으로 반올림하면 공정 시간 60초가 되어 3초 차이가 누적될 수 있다. 정확한 물리 시각(초)이나 잔여 시간 누산을 지원하지 않는다면 원래 판의 조립 사이클을 우선하고 57초 보정 실험을 별도로 둔다. 이는 단위 변환 및 설계 제안이다.

### 4.3 BMW Oxford/Spartanburg의 호출·재고 기간: 참고 수치

BMW Oxford의 직접 취재 기사 'Mini plant, huge complexity'에서 JIS50과 JIS53를 구별한다. JIS50은 조립 약 4.5일 이전 호출이며 이후 차량 지연 시 해당 부품을 순서에서 빼어 버퍼에 둔다. JIS53는 조립 수 시간 전 호출이며 해당 기사 사례에서는 추가 순서 변경 없이 운영되었다고 설명한다. 공급사 품목군에 따라 다른 운용임을 보여주는 사례이며 BMW 전 공장 정책은 아니다. https://www.automotivelogistics.media/vehicle-logistics/mini-plant-huge-complexity/186289

Spartanburg 취재 기사에서는 약 50km 이내의 JIS 공급사에 대해 현장 재고 약 3시간, 품목에 따른 라인사이드 도착 전 호출 3–8시간, 운송 중 약 1–2시간 재고, 평균 end-to-end 약 18시간 커버리지를 설명한다. 이는 부품 공급 범위와 시점의 사례이지 결품 차량 슬롯을 잠그는 시간이나 차체 버퍼 크기가 아니다. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032

| 수치 | 30초 tick 변환 | 적용 주의 |
|---|---:|---|
| 4.5일(24시간 기준) | 12,960 | Oxford JIS50 사례; 생산일/달력일 구분 및 교대조에 따라 실제 변환 다름 |
| 3–8시간 | 360–960 | Spartanburg 사례의 호출-라인 공급 시간 |
| 3시간 | 360 | 근거리 JIS 현장 재고 커버리지 |
| 1–2시간 | 120–240 | 트럭 재고 커버리지 |
| 18시간 | 2,160 | end-to-end 재고 커버리지 |

변환식 $n_{ticks}=3600h/30=120h$. 커버리지(시간)를 부품 수량으로 변환하려면 $I_p=\lambda_p h$ [$\lambda_p$: 품목별 실제 시간당 소비량, 개/h]가 필요하다. 차량 버퍼 위치 수와 동일시할 수 없다. 관련 판의 공급사 거리, 품목 소비율, 교대 일정, 호출과 도착의 분산이 확인되기 전까지는 관측 근거가 있는 민감도 시험의 참고 수준으로 제한한다.

## 5. (d) 공개 데이터, 벤치마크, 구현 및 이용조건

| 자원 | 무엇을 검증하는가 | 접근·이용조건과 한계 |
|---|---|---|
| VDA 4986 발행 페이지 및 공식 목록 | 규격 번호/버전 및 범위 | 공식 웹 공개 안내. v3.0 ZIP 내부 접근·재배포 허가: not found. https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 |
| UN/EDIFACT DELJIT D.13A | 메시지 구조, 순서 및 품목 행 분리 | 웹 원문 공개 열람. 문서 전체 재배포에 대한 별도 권리 확인 필요. https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm |
| Magna 구현 가이드 및 VW DESADV | 기존 메시지 예제와 재주문 참조의 파서 시험 | 웹 PDF 공개 열람. 해당 업체 구현이며 범용 라이선스 not found. https://supplyweb.magna.com/guidelines/files/04_vda/V1.2%20MSF%20-%20VDA4986%20Guideline.pdf ; https://vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/lieferscheindaten/vda_4987___global_desadv/VDA4987_T2_Lieferavis_VWGroup_EN.pdf |
| CSPLib problem 001 | 옵션 비율 제약의 정적 순서 생성, 최적/가능 해 비교 | 공개 사이트에 CC BY 4.0 표시. 데이터: https://www.csplib.org/Problems/prob001/data/ ; MiniZinc/Essence/PyCSP3 등 모델: https://www.csplib.org/Problems/prob001/models/ ; 라이선스: https://creativecommons.org/licenses/by/4.0/ . 개별 외부 링크의 라이선스는 별도 확인. JIS 배송·결품 이력은 제공하지 않음 |
| ROADEF 2005 Renault Car Sequencing Challenge | 옵션과 도장 조건을 포함한 산업형 정적 순서 문제 | 인스턴스 A/B/X 및 checker 공개. 공식 페이지는 챌린지 및 연구 목적 제공이라고 명시. 범용 상용·재배포 라이선스: not found. https://roadef.org/challenge/2005/en/sujet.php |
| Lübben et al. 2023 | 무작위 입력의 온라인 버퍼 제어 비교 | 저자 사이트에 dataset ZIP, PDF 링크가 있음. 링크는 확인했으나 이번 환경에서는 다운로드 실패. ZIP 세부 내용 및 명시적 이용 허가: not found. https://sikora.one/publications/ ; https://sikora.one/SI_L%C3%BCbben_2023_Online%20resequencing%20of%20buffers%20for%20automotive%20assembly%20lines.zip |
| Universität Hamburg 온라인 순서화 연구 | 45개 Scholl 기반 인스턴스, 온라인 버퍼 휴리스틱과 lookahead | 대학 프로젝트 설명 및 데이터/결과 링크 공개. 별도 프로젝트 자료이므로 2023 논문의 1,050 인스턴스와 동일한 것으로 보지 않음. 이용 라이선스와 다운로드 내용 확인: not found. https://www.bwl.uni-hamburg.de/or/forschung/online-sequencing.html |
| Google OR-Tools CP-SAT | 합성 소형 사례의 정수 계획 oracle, 가능/불가능 판정 | 공식 도구·문서 공개. 정수 변수가 필요. https://developers.google.com/optimization/cp/cp_solver/ . 라이브러리의 정확한 버전과 개별 라이선스는 도입 시 고정/확인. JIS 구현 자체는 아님 |

**실차 생산번호별 호출 발행·수신 시각, 부품별 준비·배송·조립, 결품·재정렬 이벤트가 조인된 공개 원시 데이터: not found.** 위 다수 자원은 파서나 순서 최적화 검증에 적합하며 실차 JIS 결품 처리의 경험적 타당성을 증명하지 못한다. 해당 판별 실제 정책 보정에는 익명화된 생산번호, 품목군별 호출 로그, 버퍼 입출고 로그와 결품 시 OEM 조치 기록이 필요하다.

## 6. (e) TAKT 재현 시험 설계

### 6.1 현재 프로젝트와의 차이 및 구현 순서

프로젝트 브리프(00-PROJECT-BRIEF.md, 2026-11-28, 내부 제공, 공개 URL 없음)에 따르면 현재 판은 공장·품목별 합산 재고이며 입고 후 로트 식별이 사라진다. 공장은 필요한 부품이 모두 있을 때 배치를 시작한다. Leipzig 기준 24,780 tick=743,400초=8.60417일이며 트럭 운행과 배차는 별도 제약을 가진다. 내부 수치는 잠정 측정값으로 외부 공장의 사실이 아니다.

따라서 합산 재고의 아이템 키만 보고 JIS를 구현했다고 판정할 수 없다. 우선 행동을 바꾸지 않는 계측 단계에서 주문과 품목 예약의 연결을 도입한다.

| 단계 | 구현 제안 | 통과 조건 |
|---|---|---|
| M0 계측 | vehicle/order, part requirement, 기존 품목 재고, call/arrival/consume, 원순서 키 | 기존 모드 동일 seed에서 기존 장부와 사건 경로가 같음 |
| M1 예약 | 일반품 재고와 차량 전용품/키트 예약 재고 분리, 부분 입고·품질/위치 상태 | 수량 보존, 동일 부품 중복 예약 불가 |
| M2 차량 AND gate | strict 모드 및 보류 큐, 원래 납기 유지 | 결품 차량 개시 불가, 다른 배송은 독립 가능 |
| M3 물리 버퍼 | FIFO/mix-bank/random-access 선택 및 시간/용량 | 불가능한 취출·무한 저장·0시간 재정렬 금지 |
| M4 예외 처리 | 버전 관리, 개별 재주문, 승인된 순번 변경, 긴급 배송, 필요 시 후장착 | 재주문 중복 제거, 정상 완료 gate와 후장착 구분 |
| M5 정책 검증 | paired runs, 물류 및 생산 순서 효과 분리 | 사전등록 비용/정시율·하드 제약 충족 |

모든 키는 재생 가능한 안정 ID로 하고 호출 중복·취소·대체 이벤트를 멱등적으로 처리한다. 실제 생산번호를 외부로 제공할 필요는 없다. 권고 근거: UN DELJIT https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm ; Magna 구현 https://supplyweb.magna.com/guidelines/files/04_vda/V1.2%20MSF%20-%20VDA4986%20Guideline.pdf ; Meissner https://doi.org/10.1007/s12159-010-0026-5 ; Boysen et al. https://doi.org/10.1016/j.ejor.2014.09.065 .

### 6.2 결정론적 골든 테스트 1: 한 부품 지연과 후속 차량 당김

아래는 문헌 실측값이 아닌 **재현용 합성 시험**이다. 차량 3대 A,B,C, 부품 x,y 각 1개, 한 라인, 생산시간 2 tick, 원순서 A→B→C, 원래 목표 시작 2/4/6 tick, 원래 완료 납기 4/6/8 tick. 모든 차량 주문은 t=2까지 유효하며 조립 대기 가능하다. 차량 B,C는 물리적으로 접근 가능한 대기 구역에 있다. 반입 처리시간은 시험에서 0으로 고정하며 t=H 완료를 처리하되 H에 새로운 시작은 하지 않는다. 생산 이벤트를 먼저 종료 처리한 후 반입·상태 변경, 다음 시작 판단을 한다.

| 차량 | x 사용 가능 tick | y 사용 가능 tick | 원래 완료 납기 |
|---|---:|---:|---:|
| A | 1 | 6 | 4 |
| B | 2 | 2 | 6 |
| C | 2 | 2 | 8 |

H=10 tick. 정책 L은 차량 순서 강제 유지(공급/입고는 독립), 정책 R은 OEM 승인된 한 차량 보류와 후속 차량의 최대 2순번 당김을 허용한다. R의 차량 보류 1 위치 및 B,C에 접근 가능한 저장소와 품목별 예약이 이미 존재하며 재정렬 소요시간 0은 **이 골든 시험만의 명시적 가정**이다. 실제 성능 시험은 시간/비용을 넣는다.

| 기대 결과 | L | R |
|---|---|---|
| 차량 투입 순서 | A(6), B(8), C(미투입) | B(2), C(4), A(6) |
| 완료 시각 | A=8, B=10, C=열림 | B=4, C=6, A=8 |
| 자재·순서 관련 정지 | 4 tick(t=2,3,4,5) | 0 tick |
| H에서 원래 납기 OTIF | 0/3 | 2/3 |
| 종료 부과 지각비(모든 q=c=1) | 8 | 4 |
| 경과 지각비(열린 C 포함) | 10 | 4 |
| 열린 납기 도래 주문 | 1 | 0 |
| 원순서 SA_late / ASD | 전체 코호트 미완료 → NA | 2/3, 4/3 positions |

R의 순번 변위는 A=+2, B=-1, C=-1, exact-position rate=0이다. A의 x는 이미 도착했으므로 y가 늦다는 이유로 출하·입고를 취소하지 않는다. 다른 차량에 A의 x를 사용하려면 일반품 호환·예약 해제 및 추적 조건을 별도 시험한다. 차량 A가 실제 완성되기 전에 정상 완료가 찍히거나, R에서 B/C 부품이 순서 변경만으로 생성되면 즉시 실패다.

### 6.3 골든 테스트 2–8: 경계 및 고장 주입

| ID | 입력/조작 | 기대 및 실패 판정 |
|---|---|---|
| G2 | G1에서 차량 버퍼 0, 우회 불가 또는 OEM 승인 false | R은 L과 동일. 후속 차량이 투입되면 실패 |
| G3 | 부품 x,y를 모두 필요로 하지만 y를 다른 차량의 호환 불가 예약품으로 대체하려 함 | 시작 불가. 품목 총량이 충분하더라도 잘못된 variant/예약 장착이 발생하면 실패 |
| G4 | B의 부품은 실제 t=7에 도착하지만 ETA t=2; B는 물리 취출 가능 | t=2에 B 시작 불가. 관측 ETA로 재주문/대기 판단은 가능. 미래 도착을 미리 아는 경우 실패 |
| G5 | 동일 reorder 메시지 두 번 수신, 기존 호출 대체/취소 메시지 역순 수신 | 물량 중복·오래된 버전 부활 없음. 기존 원래 납기 별도 보존 |
| G6 | FIFO 랙 안쪽에 C 부품, 앞에 A 부품; 별도 임시 위치가 없음 | C를 즉시 취출 불가. random access 팔과 결과가 다를 수 있음 |
| G7 | y를 후장착 가능으로 명시; 다른 필수품 충족 | 해당 공정만 진행 가능, REWORK 완료·검사 이전 정상 주문 완료/OTIF 금지. y를 hard로 바꾸면 공정 시작도 금지 |
| G8 | 납기 2, 수량 1, 단가 1인 한 주문. H=10에서 팔 X는 t=9 종료, 팔 Y는 미완료 | 기존 장부 X=7,Y=0; 경과 장부 X=7,Y=8. 납기 도래 OTIF 둘 다 0. 미완료를 비용상 우수하다고 단독 판정하면 실패 |

G5에서는 실제 메시지의 거래상 순번/버전 규칙에 맞는 어댑터를 별도로 검증한다. 위 시험은 의미론적 상태 전이의 시험으로 VDA 4986 v3.0 구문 적합성 인증이 아니다. G2–G8은 합성 규칙이다. 문헌 연결: Boysen et al. https://doi.org/10.1016/j.ejor.2014.09.065 ; Meissner https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf ; Magna https://supplyweb.magna.com/guidelines/files/04_vda/V1.2%20MSF%20-%20VDA4986%20Guideline.pdf .

### 6.4 실험 팔과 대조군

실제 평가에는 기존 배차, 네트워크, 주행 법규, 수요, 생산 레버를 고정한다. 신규 JIS 구조의 효과와 새로운 배차 정책의 효과를 같은 팔에서 동시에 바꾸지 않는다. 아래 팔 명칭과 수치는 연구 설계 제안이다.

| 팔 | 정책 | 역할 |
|---|---|---|
| P0 | 현재 실제 활성화된 판과 배차 정책, 변경하지 않음 | 기준판 회귀 및 전체 비용 비교 |
| P1 | 동일 JIS 입력·예약 계층 + 고정 차량 원순서 + 품목별 독립 물류 | 구조 추가 이후의 strict 운영 기준 |
| P2 | P1 + 부품별 긴급 보충 정책, 차량 순서 고정 | 품목별 복구 효과 분리 |
| P3 | P1 + 유한 차량/부품 버퍼 및 승인된 원순번 복구 우선 | 재순서화 효과 분리 |
| P4 | P3 + P2의 긴급 보충 | 상호작용 검증 |
| P5 | 물리적으로 가능한 명시 허용 부품에 한하여 후장착/가상 재할당 | 별도 실험; 현장 적격표 없으면 비활성 |
| O | 미래 정보까지 이용한 제한된 소형 oracle | 최적 또는 상한 확인용; 실제 정책 성능으로 보고 금지 |

P0에는 현재 차량 키트 식별이 없다면 신규 JIS 입력 자체가 다른 의미가 될 수 있다. 반드시 공통 입력의 일반품 퇴화 사례에서 P0와 P1이 동일한지 확인한다. JIS 추가 모델에서 P1–P4가 동일한 차량 주문과 부품 발생/운송 입력을 공유하게 하고 P0 대비의 차이를 모두 순수 정책 효과라고 주장하지 않는다.

실험 설정 예시(모두 설계값):

- 훈련·개발 판: EU-LEIPZIG 및 Regensburg 모사판(동일 판이면 Leipzig/Regensburg를 함께 훈련으로 취급).
- 고정된 홀드아웃 판: BMW Spartanburg 모사판. 추가 외부 타당성 도전: Škoda Mladá Boleslav, Mikawa, Asan. 모사판은 실제 공장의 독립 현장 검증 자료가 아니라는 점을 명시한다.
- 개발 seed: 1001–1015, 홀드아웃 seed: 2001–2030. 실제 엔진 시드 공간에 맞게 사전등록하며 이미 사용한 시드라면 새로운 고정 집합으로 대체 후 봉인한다.
- H는 Leipzig의 실제 기준판과 동일한 24,780 tick. 다른 판은 프로젝트에서 이미 정한 유한 기간을 고정하거나 24,780 tick 공통 비교를 따로 수행한다.
- 품목 지연 스트레스: 0, 2, 10, 60, 360 tick(0초, 60초, 5분, 30분, 3시간); 부족 차량 비율 0%, 1%, 5%, 10%; 차량 보류 용량 0, 1, 4, 10, 40 위치. 전부 합성 격자이며 현장 발생분포의 추정값이 아님.
- 버퍼 방식: FIFO, mix-bank, random access. 같은 명목 용량에서도 실제 취출 가능 집합이 달라진다.
- 고립 지연과 같은 공급사/차량군의 상관 지연을 별도 시나리오로 둔다. 주입 위치·시간·지연표·차량군은 정책 실행 전에 고정한다.
- 감도 분석: 결품이 원래 순번의 초반/중반/종료 직전 발생하는 경우, 동일 부품 일반품/JIS 전용품, 승인 지연, 재정렬 서비스 시간, 만차 버퍼, 동일 트럭의 다른 배송 피해를 교차 시험한다.

사전등록 시 후보 팔 선정, 최종 시험 seed, 지연 분포, 버퍼 모형, 모든 비용 단가, 판정 한계를 봉인한다. 최종 결과를 보고 버퍼 크기, 비용 가중치, 홀드아웃 판을 변경하지 않는다.

### 6.5 paired seed와 평가 판정

CRN(common random numbers)로 서로 다른 정책을 비교할 때 동일 난수 시드뿐 아니라 동일 외생 사건에 동일 난수가 연결되도록 한다. 근거: Clark (1990), 'Use of Common Random Numbers in Comparing Alternatives', Winter Simulation Conference, https://informs-sim.org/wsc90papers/1990_0066.pdf ; Kleijnen (1988), Management Science 34(1), 65–74, https://doi.org/10.1287/mnsc.34.1.65 . 정책에 따라 난수 소비 순서가 달라질 수 있으므로 프로젝트에서는 demand/arrival/truck/quality 별 스트림 또는 안정 ID에 결합한 난수 표를 사용한다.

동일 seed s의 기준 및 신규 장부를 $J_{0s},J_{1s}$, OTIF를 $O_{0s},O_{1s}$라 하면, $J_{0s}>0$인 경우

$$
D^J_s=\frac{J_{1s}-J_{0s}}{J_{0s}},\qquad
D^O_s=100(O_{1s}-O_{0s}).
$$

첫 번째는 seed별 상대 차이, 두 번째는 percentage point 차이다. 기준비 0이면 상대비 NA와 절대 차이를 보고한다. 서로 다른 seed의 짝 차이가 독립이며 정규 근사가 합리적인 경우, 표본 n개에 대해

$$
\bar D=\frac1n\sum_sD_s,\quad
s_D^2=\frac1{n-1}\sum_s(D_s-\bar D)^2,\quad
CI_{95}=\bar D\pm t_{0.975,n-1}\frac{s_D}{\sqrt n}.
$$

이 구간은 선택된 팔과 특정 판/조건의 평균 차이의 구간이며 개별 차량의 보장 범위가 아니다. 소표본·심한 비대칭·이상값에 대한 paired bootstrap을 보조 보고할 수 있다. 여러 팔을 시험하는 경우 개발 시드에서 선택 후 하나의 고정 후보를 홀드아웃에서 비교한다. 다중 홀드아웃을 탐색하면 각각의 결과와 판정 범위를 명시한다.

권고 판정(프로젝트가 기존 판정 계약의 수치 한계를 공개하지 않았으므로 정확한 기존 수치 **not found**): 기존에 봉인한 비용 허용 상한 $\delta_J$ 및 정시율 허용 하한 $-\delta_O$가 있으면 그대로 적용한다. 계약이 없는 별도 탐색 시험에서는 보수적 예시로 $\delta_J=0$, $\delta_O=0$을 사전등록하여 비용 증가 및 정시율 저하를 허용하지 않는 조건으로 둔다. 이것은 OEM 기준값이 아닌 연구자 선택이다.

- 채택: 홀드아웃의 상대 비용 신뢰구간 상단 $\le\delta_J$, OTIF 차이 신뢰구간 하단 $\ge-\delta_O$, 모든 하드 제약 충족, 새로 막힌 주문 없음. 기존 장부 및 경과 지각 보조 장부에서 방향이 뒤집히면 채택 보류 및 원인 분석.
- 효과 가설 기각: 홀드아웃의 비용 차이 신뢰구간 하단이 허용 상한보다 높거나 OTIF 차이 신뢰구간 상단이 허용 하한보다 낮음. 또는 반복 가능한 골든 시험에서 아래 구조적 오류가 발생.
- 판정 보류: 구간이 허용 한계를 가로지르거나 결품이 거의 발생하지 않아 검증 기회가 충분하지 않음. 불확실성을 곧바로 동등성이나 효과 없음으로 처리하지 않는다.

**즉시 무효화 조건:** 부품 수량 보존 위반, 필수품 없이 공정 시작, 불완전 차량 정상 완료, 차량/부품 잘못 매칭, 버퍼 초과, 동일 차량 중복 투입, 승인 없는 순서 변경, FIFO 접근성 위반, 재주문 물량 중복, 미래 정보 사용, 기존 운전자 법규 위반 추가, 원래 납기를 변경해 OTIF를 높이는 현상. 정지 비용만 줄고 원래 납기 미완료·후장착·재정렬 비용이 급증한다면 효과 가설을 다시 검토한다.

본 보고서는 시험 명세 및 기대값만 제공한다. 실제 코드 실행과 현장 로그 대조는 수행하지 않았으므로 실증 채택 결과는 **not found**.

### 6.6 재생 로그와 최소 스키마

다음은 코드 구현을 위한 제안이며 실제 저장소의 현재 데이터 구조를 조사했다고 주장하지 않는다.

    call_event:
      event_id, received_tick, effective_tick, source, call_id,
      prior_call_id, revision, action, production_order_id,
      plant_id, line_id, point_of_use, original_seq, current_seq,
      part_id, variant_id, required_qty, requested_arrival_tick,
      original_due_tick, approved_due_tick

    material_event:
      event_id, tick, plant_id, part_id, variant_id, qty,
      physical_unit_id, reservation_vehicle_id, location_id,
      quality_status, action, truck_id, call_id

    sequence_event:
      event_id, tick, vehicle_id, from_state, to_state,
      original_seq, approved_seq, actual_seq, buffer_id, lane_id,
      missing_parts, approval_id, reason, affected_racks,
      handling_ticks, incremental_cost

    ledger_event:
      tick, plant_id, line_id, vehicle_id, work_order_id,
      cost_type, qty, unit_rate, amount, causal_event_id

    run_manifest:
      board, engine_version, policy_version, model_schema_version,
      config_hash, event_input_hash, seed, horizon, tick_seconds,
      frozen_sequence_id, initial_state_hash, evaluation_contract_id

메시지 수신 지연·중복·역순 수신, 트럭 실제 도착/도크 해제, 부품 품질 승인, 차량 투입, 정지비 및 지각비 발생을 구분하여 기록한다. 재생 시 동일 이벤트 순서와 결정 tie-break를 고정한다. 시드가 같아도 동작이 달라져 외생 입력이 바뀌는 오류를 hash와 사건 ID로 확인한다.

## 7. 근거 수준 및 남은 연구

| 분류 | 판정 |
|---|---|
| 확립됨 | VDA 4916→4986 전환, JIS 순서 및 개별 품목 정보 표현, 연구 문헌의 차체 순서 복구/결품 대응 문제 존재 |
| 사례에서 확인됨 | 차량 보류 후 대체 차량 투입, 품목 재주문, JIS 호출 시점 차이, 실물 부품 버퍼, 엄격한 순서 유지 및 승인된 재순서화의 병존 |
| 연구 결과이나 일반 법칙 아님 | 40 위치 모형의 SA, ASD에 따른 버퍼 크기, 72/80% 과부하 감소, 특정 실제 공장의 차체 버퍼와 분류 임계 |
| 설계 제안 | 차량-품목 예약 키, AND gate, 조건부 OEM 승인, 버퍼 제약, paired experiment, 경과 지각비 보조 장부 |
| not found | 4986 v3.0 ZIP의 세부 조항 직접 열람, 각 대상 OEM의 현행 정확한 잠금/후장착 SOP, 지연 빈도/기간 분포, 실제 라인 정지비·지각비·재정렬 단가, 원시 JIS 결품 데이터, 본 실험 실행 결과 |

출처: VDA 공식 https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; UN 원문 https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm ; Boysen et al. https://doi.org/10.1016/j.ejor.2014.09.065 ; Meissner https://doi.org/10.1007/s12159-010-0026-5 ; Urnauer et al. https://www.informs-sim.org/wsc19papers/161.pdf ; Hottenrott et al. https://doi.org/10.1016/j.ejor.2020.10.004 ; Volkswagen 구현 https://vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/lieferscheindaten/vda_4987___global_desadv/VDA4987_T2_Lieferavis_VWGroup_EN.pdf .

최우선 추가 증거는 각각의 JIS 품목군에서 원래 순번과 최종 순번을 연결하는 로그, 부품 준비/입고/소비 기록 및 OEM의 보류·후장착 승인 기록이다. 이 자료가 있어야 부분 공급과 차량 순서의 결합 정책을 실증 보정할 수 있다. 자료가 없을 때에는 정책의 실현 가능성을 먼저 검증하고 경험적 확률과 비용은 not found 상태로 남긴다.

## 8. 최종 권고 → 근거 URL

| 우리 사례 권고 | 지지 출처 |
|---|---|
| 차량 식별·원순번·버전과 개별 JIS 품목 행을 분리하고 재주문 추적 | https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; https://unece.org/fileadmin/DAM/trade/untdid/d13a/trmd/deljit_c.htm ; https://supplyweb.magna.com/guidelines/files/04_vda/V1.2%20MSF%20-%20VDA4986%20Guideline.pdf |
| 필수품은 조립 AND gate, 배송은 독립; 결품에 따라 보류·긴급·후장착·정지 분리 | https://doi.org/10.1016/j.ejor.2014.09.065 ; https://doi.org/10.1016/j.ejor.2020.10.004 ; https://vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/lieferscheindaten/vda_4987___global_desadv/VDA4987_T2_Lieferavis_VWGroup_EN.pdf |
| 재순서화는 OEM 승인, 실물 접근성, 유한 용량·서비스시간 안에서만 허용 | https://doi.org/10.1016/j.ejor.2011.08.009 ; https://doi.org/10.1007/s12159-010-0026-5 ; https://doi.org/10.1016/j.cie.2022.108857 |
| 버퍼 용량은 판별 교란 분포로 보정하고 차량 버퍼/부품 재고를 구별 | https://www.informs-sim.org/wsc19papers/161.pdf ; https://link.springer.com/article/10.1007/s10696-021-09430-x ; https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| 순번 복구 우선 휴리스틱, SA·ASD 및 원납기 OTIF·열린 주문을 따로 계측 | https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf ; https://www.informs-sim.org/wsc19papers/161.pdf ; 프로젝트 제공 장부 정의(공개 URL 없음) |
| 정적 옵션 제약은 공개 문제로 검증하되 JIS 실물 시험과 혼동 금지 | https://www.csplib.org/Problems/prob001/ ; https://www.csplib.org/Problems/prob001/data/ ; https://roadef.org/challenge/2005/en/sujet.php |
| 동일 외생 난수·봉인 홀드아웃·경과 지각비 보조 장부로 비용/정시율 효과 판단 | https://informs-sim.org/wsc90papers/1990_0066.pdf ; https://doi.org/10.1287/mnsc.34.1.65 ; 프로젝트 유한기간 장부 및 본 보고서의 제안 |

