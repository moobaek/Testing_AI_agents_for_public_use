---
id: X028-webgpt
question_id: X028
domain: logistics
source: webgpt
title: 긴급 외주운송의 계약과 가용성
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #4 — 트럭을 늘리는 것 외에 외주로 피크 수요를 흡수할 선택지가 실제 비용과 공급 제약을 갖도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X028 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X028 연구보고서: 거절 가능한 긴급 외부 운송력과 자가차량의 경제적 선택

**조사 기준일:** 2026-11-28. **범위:** 자동차 부품의 공장 간 인바운드 도로 운송, 특히 긴급 트럭 단위 조달. **판정:** 설계안 채택 후보 / 실증 채택 보류. 딥리서치 도구를 사용하지 않고 일반 웹 검색, 발행기관 자료, 원논문 및 공개 매뉴얼을 조사했다.

## 0. 요약 및 연구의 결론

긴급 외부차량은 자가차량이 없을 때 무조건 사는 물량도, 자가차량의 평균 운행원가보다 싸면 사는 물량도 아니다. **견적 요청 시점에 알 수 있는 정보로 계산한, 거절·응답 지연·취소·재조달·정지·지각·다른 배송의 기회비용을 모두 포함하는 기대 총비용이 자가차량 대안보다 작고, 서비스 및 법적 제약도 충족할 때** 사는 것이 본 연구의 권고다.

미국 트럭로드(TL) 시장의 실증연구에서는 계약 운임이 있어도 개별 운송 요청이 거절될 수 있고, 스팟 운송의 가격 프리미엄은 시장 및 표본에 따라 달라진다. 따라서 외부차량 구매의 경제성은 수락 여부와 실제 배송성과를 함께 평가해야 한다. 근거: Scott, Parker & Craighead (2017), Transportation Science, https://doi.org/10.1287/trsc.2016.0677 ; Acocella & Caplice (2023), Journal of Business Logistics, https://doi.org/10.1111/jbl.12333 .

자동차 부품사 공개 매뉴얼은 생산 차질 위험에서 표준 운송과 다른 긴급운송을 이용하고 승인·비용책임·추적을 관리한다는 점을 뒷받침한다. 다만 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 긴급운송 계약단가, 견적 만료시간, 거절률, 취소율은 **not found**. 근거: KIRCHHOFF Automotive, Supplier Logistics Manual (2016), §8.1, https://www.kirchhoff-automotive.com/uploads/tx_sbdownloader/KA_SUPPLIER_Logistics_Manual__V_1.1_2016.pdf ; HARMAN Automotive, Supplier Logistics Manual (March 2024), p.16, https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf .

권고 구현은 (i) 자가·확정 전용·비확정 계약·스팟을 구분하고, (ii) 견적→요청→응답→확정→픽업→납품을 별도 사건으로 모델링하며, (iii) 실제 수락 및 실행 결과에 따라 장부를 기장하고, (iv) 독립 보류 주차의 가격 급등과 거절을 재생하여 기준 정책과 짝 비교하는 것이다. 가격이 낮고 수락 확률이 높으며 실제로 정지를 피한 운송만이 경제적인 것은 아니다. 비싼 운송도 더 큰 손실을 피하면 정당화되고, 싼 운송도 정지 전에 도착하지 못하거나 다른 부품이 부족하면 가치가 없을 수 있다. 이 판단은 프로젝트 장부를 이용한 본 보고서의 수학적 도출이며, 특정 OEM에서 이미 검증된 경험칙이 아니다.

### 증거 등급

- **[확립]** 정의, 확률·비용 항등식, 명시된 조사 자료의 관측값, 공개 약관의 문구.
- **[실증·한정]** 원논문의 특정 기업·기간·지역·서비스 표본에 관한 결과. 다른 시장에 수치 이식 금지.
- **[관행·사례]** 공개 매뉴얼·플랫폼 약관에서 확인되는 절차. 모든 업체의 표준이라는 뜻은 아님.
- **[제안]** TAKT에 맞춘 모델·시험 설계·판정 기준. 문헌으로부터의 응용이지 그 문헌에서 실증된 TAKT 성과가 아님.
- **[not found]** 본 검색에서 해당 대상을 직접 보정할 공개 근거를 확보하지 못함. 0 또는 존재하지 않음을 뜻하지 않음.

## 1. 연구 대상과 의사결정 경계

### 1.1 프로젝트 내부 조건

사용자 질문과 내부 00-PROJECT-BRIEF.md(2026-11-28)의 조건을 연구 전제로만 사용한다. Leipzig 판은 24,780틱, 틱당 30초, 약 8.6일이다. 공장은 모든 필요한 부품이 동시에 준비되고 생산 가능할 때 배치를 시작한다. 자가차량은 위치·적재·운전 및 휴식·도크 제약에 따른다. 장부는 정지 비용, 작지 종료 때 부과하는 지각 비용, 임금·연료·감가·보유비 등으로 구성된다. 기준판과 실험팔은 동일 시드를 사용한다. 내부 정지/지각 비용 비중 및 기존 실험결과는 외부 실측 또는 공개 계약가격으로 취급하지 않는다. 내부 브리프에는 공개 URL이 없으므로 출처는 파일명으로 표시했다.

본 연구의 목적함수는 운송회사 이익이 아니라 화주/공장 네트워크 전체의 비용이다. 동일 차량/기사 집합으로 반복 운행하는 경우와 실제 보유차량 감축으로 고정비까지 줄일 수 있는 전략적 경우를 분리한다. 긴급운송을 기본적으로 단일 출발지-도착지의 적합한 트럭 또는 직송 서비스로 정의하되, 밀크런·부분 적재·왕복 및 전용 차량은 서비스 속성으로 구분한다. 스팟은 매회 무한히 생성되는 게임 자원이 아니다.

### 1.2 세 종류의 운송력과 확정성

| 형태 | 예약 전에 확인할 것 | 비용 | 가용성의 모델링 | 증거 |
|---|---|---|---|---|
| 자가 owned/private fleet | 차량 위치, 현재 일정, 적재용량, 기사 잔여 근무, 도크 슬롯 | 이미 약정한 임금·자본 비용과 실제 추가 주행비를 분리 | 차량 및 기사 상태에 의해 가능한 운송만 | Acocella & Caplice (2023), https://doi.org/10.1111/jbl.12333 |
| 계약 전용 dedicated / firm reservation | 할당 차량·시간대, 예약량, 보장 조건, 예외·보상, 미사용료 | 전용/예약료, 사용료, 미사용료 등 계약별 | 확정된 용량 한도; 장애나 계약상 예외는 별도 | 같은 리뷰 https://doi.org/10.1111/jbl.12333 |
| 일반 계약 contracted / routing guide | 노선 계약단가, 우선순위, 수락 마감, 계약상 의무 | 계약 운임, 추가비, 실패 후 재조달 | 계약단가와 물리적 수락을 별도 상태로 관리 | Scott et al. (2017), https://doi.org/10.1287/trsc.2016.0677 |
| 스팟 spot / on-demand | 견적 범위, 만료, 유효 차종, 예정 픽업, 조건부/확정 표시, 취소조항 | 1건 견적, 접근·대기·변경·취소 비용 | 요청 당시의 조건부 수락 확률, 응답시간, 실행 실패 | Lindsey & Mahmassani (2017), Transportation Research Part A 102, 261–273, https://doi.org/10.1016/j.tra.2016.10.001 ; Uber Freight 화주 안내 https://help.uber.com/en/freight/shipper/article/spos%25C3%25B3b-obliczania-cen?nodeId=b029006c-77ff-470c-9b35-049eb63171bc |

[실증·한정] Acocella & Caplice (2023)의 분류는 미국 TL 조달의 전략/실행 및 자체/외주 결정에 대한 문헌 검토이다. 특히 미국의 일반적인 고정 운임 계약을 전용차량 보장과 같다고 볼 수 없다고 설명한다. 이 사실을 유럽·한국·일본의 모든 운송계약에 법률적으로 일반화하지 않는다. 원문 Figure 1–3 및 pp.2–4: https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/5/2080/files/2023/04/jbl_2023_caplice_acocella_truckload_trans_procurement.pdf .

[제안] 각 계약에 guaranteed_capacity, reserved_slots, accepted_quantity, breach_exception, cancellation_schedule을 명시한다. 빈 계약 조건은 자동으로 보장으로 해석하지 않는다. 비확정 계약을 먼저 탐색하는 순서도 비교 후보이지 강제 규칙이 아니다. 픽업 마감이 임박했다면 스팟 동시 조회 또는 자가 대안이 더 좋을 수도 있다.

### 1.3 견적 만료와 예약 전 정보

[관행·사례] Uber Freight의 화주 가격 안내는 즉시견적의 유효기간을 15분으로 설명하면서 운송시점·차량 가용성에 따라 가격이 변할 수 있음을 명시한다. 이 값은 해당 플랫폼 사례에 한하며, TAKT 단위로는 30틱이다(15분/0.5분). 운송인용 안내에는 견적 가격에서 커버를 보장한다는 표현도 있어 고객 유형 및 약정에 따라 의미가 다르다. 가격 커버 보장이 실제 특정 트럭의 제시간 픽업·공장 하역 보장과 동일하다는 증거는 not found. 화주 안내: https://help.uber.com/en/freight/shipper/article/spos%25C3%25B3b-obliczania-cen?nodeId=b029006c-77ff-470c-9b35-049eb63171bc ; 운송인 안내: https://help.uber.com/en-GB/freight/carrier/article/how-does-uber-freight-pricing-work?nodeId=58be903d-552e-41f8-8864-5d20ff4f6e39 .

[관행·사례] 화주용 Shipping 안내에는 배차 여부의 조회와 픽업 전 취소, 배차 이후 픽업 24시간 이내 취소에 관한 TONU(truck order not used) 규칙이 있다. 화주 약관은 미국 FTL의 TONU를 dry van/flatbed $150, reefer $200, 대기료를 2시간 초과 후 $50/시간(최대 $250), layover를 $250/일로 제시한다. 해당 약관/사례의 수치일 뿐 OEM 노선의 요금이 아니다. 24시간은 TAKT에서 2,880틱이다. 계약서가 승인된 경우에만 적용하고 취소 시점·배정 상태·실제 발생 조건을 기록한다. 출처: https://help.uber.com/en/freight/shipper/article/using-uber-freight%E2%80%99s-shipper-platform?nodeId=9121b6ef-79e8-4340-b3e4-0b6bbaa213c5 ; https://www.uber.com/us/en/legal/uber-freight-shipper-dashboard-terms-and-conditions-of-service/?hsLang=en .

[제안] 견적과 물리적 수락의 상태기계:

| 사건/상태 | 관측 또는 입력 | 처리 |
|---|---|---|
| RFQ_REQUESTED | 조회시각, 화물, 노선, 요청 픽업/납품 | 응답 대기, 조회 비용이 있으면 기장 |
| QUOTED | quote_id, 견적금액, 통화, 유효시각, 포함비용, 서비스 조건, availability signal | 이 상태에서 외부 트럭 생성 금지 |
| TENDERED | 요청 시각, 만료 전 여부, 지연 가능 범위 | 비확정 요청, 응답 시간 경과 |
| EXPIRED / NO_QUOTE / REFUSED / TIMEOUT | 응답 미도착, 만료 또는 거절 코드 | 재견적·계약 백업·자가·대기 중 실행 가능한 후속 대안 |
| ACCEPTED / CONFIRMED | 수락 시각, 수락량, 확정 운임, 배차/서비스 약정 | 용량 잠금 및 약정비 기장; 실제 출발과는 구분 |
| SHIPPER_CANCELLED / CARRIER_CANCELLED / NO_SHOW | 취소 주체·시각·사유, 환불/위약/대체 조건 | 해제 및 해당 요금·실제 손실 반영 |
| PICKED_UP / DELIVERED / FAILED | 실물 출발/도착, 하역완료, 수량, 운송/대기 | 실제 물량 이동, 장부 반영 및 완료 상태 |
| INVOICED / SETTLED | 정산 금액 및 환불·정산 책임 | 약정·발생·지급 금액을 대사하고 중복 차감 금지 |

견적 만료는 계약에서 정한 기준시각에 처리한다. 견적 만료 전에 유효하게 요청했다는 사실이 응답도 반드시 만료 전에 끝난다는 뜻은 아니다. 응답 지연 중 자가차량을 보류할 것인지, 다른 운송에 쓸 것인지도 정책 선택이며 서로 다른 비용을 만든다. 승인받지 않은 이중 확정 또는 같은 화물의 중복 적재는 금지한다.

예약 전에 관측 가능한 정보집합을 I_t로 표기한다. 여기에는 현재 재고/소비예측, 운송 요청의 리드타임, 자가차량·도크 상태, 이미 알려진 시장상태, 견적과 만료·서비스 조건, 과거에 관측한 수락률만 포함된다. 미래 거절, 이후 공개될 주별 최고가격, 미래 정지량 및 미래 실현운임은 I_t에 넣지 않는다. 이러한 데이터 경계는 Hyndman & Athanasopoulos (2021), Forecasting: Principles and Practice, 3rd ed., §5.10의 시간순 검증 원칙에 맞춘 본 연구의 제안이다. https://otexts.com/fpp3/tscv.html .

## 2. 두 단계 운송력 예약과 경제성 공식

### 2.1 전략적 예약과 사후 대응

[제안] Acocella & Caplice (2023)의 전략/실행 구분(https://doi.org/10.1111/jbl.12333 )을 이용하여 다음 확률적 최적화 형태를 만든다. 이는 이 프로젝트를 위한 정식화이며, 논문에서 TAKT의 계수나 최적값을 제시한 것은 아니다.

노선·차종·픽업시간대 묶음을 l, 예약 단위를 한 번의 적합한 운송 가능량(차량 또는 슬롯)으로 정의한다. r_l은 사전 예약량, h_l은 예약 단가(비용단위/슬롯), N은 보유차량 수, F(N)은 해당 계획기간에 피할 수 없는 차량·기사 약정비, ω는 수요·가격·수락·주행시간·차량/도크 장애의 결합 시나리오, π_ω는 시나리오 확률(합 1)이다.

$$
\min_{N,r} F(N)+\sum_l h_l r_l + \sum_{\omega}\pi_\omega Q(N,r,\omega).
$$

운영 단계의 Q는 다음과 같이 쓸 수 있다.

$$
Q(N,r,\omega)=\min_{\mu\in\mathcal P} \left[
C^{own}_{var} + C^{contract}_{use} + C^{spot}_{use}
+ C^{search}+C^{cancel}+C^{unused}+C^{fallback}
+ C^{stop}+C^{late,*}+C^{hold}+C^{other}
\right].
$$

모든 C는 동일 회계기간 및 동일 통화/게임 비용단위로 통일한다. μ는 그 시점의 정보만 쓰는 실행정책이다. Q에서 고정비, 예약비, 후속 운송비를 두 번 청구하지 않는다. 확률계획에서 한꺼번에 ω를 안다고 가정하여 최적화한 결과는 완전정보 하한(낙관 기준)에 불과하다. 실행 시 매 견적/응답/주차 전환에서 정보가 새로 공개되므로 실제 시뮬레이터는 순차 비선견(non-anticipative) 정책을 사용한다. 첫 단계는 판 시작 전에 고정하고, 두 번째 단계는 각 의사결정 사건에서 롤링 재계획한다.

단순한 동질 슬롯의 제약 예:

$$
0\le y^c_{l,\omega}\le A^c_{l,\omega}r_l,\qquad
0\le y^s_{l,\omega}\le K^s_{l,\omega}.
$$

여기서 y^c,y^s는 실제 사용한 계약·스팟 슬롯 수, A^c는 해당 슬롯의 실현 가능 비율(단일 슬롯일 때 0 또는 1), K^s는 확인된 스팟 물리용량이다. 물량 단위와 슬롯 단위의 변환은 적재용량으로 제약하며, 슬롯은 정수다. A^c를 1로 두는 것은 계약상 확정 보장 및 정의된 정상 조건에서만 허용한다. 자가 용량은 단순 N 곱하기 일일 횟수가 아니라 각 차량의 시간 전개 경로와 운전·휴식·도크·적재 제약으로 계산한다. 재고가 없거나 필요한 부품 조합을 완성하지 못하는 운송에는 자가/외주 모두 이득을 자동 지급하지 않는다.

사전 예약 한 단위를 더 살지 여부는 다음 한계조건으로 평가한다.

$$
h_l < E[Q(N,r,\omega)-Q(N,r+e_l,\omega)].
$$

e_l은 l 슬롯 하나 추가. 실제 예약료가 사용료 공제/환불 구조라면 Q에 그 효과를 넣는다. 높은 불확실성에서는 위험제약을 함께 적용한다. 이 비교는 이산적인 한 슬롯의 차분이므로 연속 미분이나 고정된 트럭 그림자가격을 가정하지 않는다.

일반적인 계약이 용량 확정과 다르고 전략 단계 문헌이 실행 불확실성을 종종 생략한다는 논의: Acocella & Caplice (2023), Journal of Business Logistics, https://doi.org/10.1111/jbl.12333 . 수요 불확실성을 시나리오로 다루는 운송 네트워크의 차량 확보 및 아웃소싱 연구 사례: Scheduled service network design with resource acquisition and management under uncertainty (2019), Transportation Research Part B 128, 324–343, https://doi.org/10.1016/j.trb.2019.08.008 ; 발행사 초록 확인, 저자/전문은 이번 접근에서 not found. 위 정식화의 세부 계수는 이 논문에 귀속하지 않는다.

### 2.2 견적 수락·취소·실제 납품을 분리한 기대비용

[확립: 확률 항등식 / 제안: 비용 경계] 특정 긴급화물에 대해 시각 t에 유효한 견적 z가 있을 때:

$$
p=P(A=1\mid I_t,z,\text{tender}),\qquad
q=P(B=1\mid A=1,I_t,z).
$$

A는 의도한 조건에서 요청 마감 내 수락/확정, B는 수락 이후 취소 없이 약정대로 운송을 개시하여 정의된 성공 조건에 도달한 사건이다. B의 성공 조건은 사전 등록해야 한다(예: 물리 납품 완료). 정시 도착은 별도 조건일 수 있다. A와 B가 독립이라는 가정은 필요 없다. 수락 후 실제 수행 확률은 pq. p에는 요청 이전 견적 자체의 생성 성공률이 포함되지 않는다. 조회 전 선택을 평가하는 경우 g=P(유효 견적이 마감 전에 도착|I_t,RFQ)를 별도로 곱하고 견적 없음 분기를 더한다.

취소 주체를 화주 S, 운송사 V로 나누고 필요 시 픽업 후 실패 F를 별도 상태로 둔다. 수락 조건부 분기 확률을 b, c_s, c_v, f로 놓으면 b+c_s+c_v+f=1. 아래 C_A는 납품 성공 상태의 총 네트워크 비용이며, 정시 여부에 따른 비용을 내부에 포함한다. 다른 분기의 비용에는 실제 약정/취소 요금, 응답 기다린 시간, 백업 운송, 정지/지각/보유비를 포함한다.

$$
E[C_{ask}\mid I_t,z]=k+(1-p)C_R+
p\left[bC_A+c_s C_S+c_v C_V+fC_F\right].
$$

k는 조회·관리 등 모든 분기에 공통으로 추가 발생하는 비용(건당), C_R은 거절·마감 초과 후 실행 가능한 대안의 총비용, C_S/C_V는 취소 후 총비용, C_F는 픽업 후 실패 후 총비용이다. C_A 등은 각 사건에 조건부 기대값이다. 취소료를 이미 포함한 C_S에 다시 TONU를 더하지 않는다. 운송사 취소에 대한 보상은 회수/확정 가능액만 상계한다. C_R을 무조건 즉시 자가운송 비용과 동일하게 두지 않는다. 기다리는 동안 남은 재고와 가능한 자가차량 일정이 바뀔 수 있다.

C_O를 지금 선택할 수 있는 최선의 자가/확정계약/대기/재배차 등 대안의 기대 총비용으로 두고 다음과 같이 비교한다.

$$
E[C_{ask}\mid I_t,z]<C_O.
$$

계약 단계 수락 확률이 하나 더 있는 경우 각 단계에서 같은 식을 재귀적으로 적용한다. 거절에 대비한 순차 탐색에서 j번째 운송사의 조건부 수락확률을 p_j=P(A_j|A_1^c,\ldots,A_{j-1}^c,I_j)라고 하면, 한 번 이상 수락될 확률은

$$
P(\text{any acceptance})=1-\prod_{j=1}^{m}(1-p_j).
$$

이는 조건부 확률을 사용한 항등식이다. 독립성을 가정하여 단순히 과거 무조건 수락률을 곱해서는 안 된다. 동일 시장에서 여러 브로커가 같은 차량을 찾는 상황은 공통 가용량/잠재 시장상태를 통해 모델링한다. 시간이 충분하지 않으면 모든 m개의 탐색이 가능하지 않으며, 순차 거절을 알게 되는 순간마다 I_j와 백업 실행가능성을 갱신한다.

### 2.3 지불 의사 상한, 손익분기 수락 확률

[도출] 단순한 세 분기 모형에서 수락 후 납품 조건부 확률을 q, 수락 후 취소/실패 확률을 1-q로 통합한다. 성공 시 C_A=z+K_A, z는 확정 운송대금, K_A는 성공 분기의 기타 장부비용. 거절/취소에 따른 손실을

$$
D_R=C_R-C_O,\quad D_X=C_X-C_O,\quad
B=C_O-K_A
$$

로 정의한다. B는 성공할 때 견적 자체를 제외하고 피하는 네트워크 비용, D_R과 D_X는 대안 대비 추가 손실이다. 음수일 수도 있다. 성공/실패 분기에 따른 잔여비용을 실제 시뮬레이션으로 계산한다.

$$
\begin{aligned}
E[C_{ask}]-C_O
&=k+(1-p)D_R+p(1-q)D_X+pq(z-B),\\
E[\text{saving}]&=pq(B-z)-(1-p)D_R-p(1-q)D_X-k.
\end{aligned}
$$

pq>0이고 p,q,D_R,D_X,B가 견적 z에 대해 고정인 국소 비교에서는

$$
z_{\max}=B-\frac{k+(1-p)D_R+p(1-q)D_X}{pq}.
$$

즉 수락/수행 확률이 낮거나 거절·취소 후 손실이 클수록 같은 성공시 이득에도 지불 상한이 감소한다. z_max가 음수라면 양의 가격으로는 이 단순 조건에서 채택할 수 없다. pq=0이면 나누지 않고 거절/실패 비용을 직접 비교한다. 가격을 더 제시할수록 수락률이 바뀌거나 취소료가 비례하는 계약이라면 z_max는 상수 공식으로 결정하지 말고 실제 p(z), q(z)와 비용을 넣어 부등식을 풀거나 후보 견적별로 비교한다.

q를 고정했을 때

$$
H=q(B-z)-(1-q)D_X+D_R.
$$

H>0이면 수락확률 손익분기는

$$
p>p_{\min}=\frac{k+D_R}{H}.
$$

H=0이면 p에 관계없이 k+D_R<0인지 검사하고, H<0이면 부등호 방향이 달라지므로 원식을 직접 평가한다. 통상 추가 탐색 손실이 양수인 상황에서 p_min>=1이면 실현 가능한 수락확률로 경제성이 확보되지 않는다. 이 식의 비용은 전부 견적 한 건에 대응하는 동일 화폐 단위다.

**수학적 점검용 가상 사례(실측 아님):** B=1,000, z=600, k=20, D_R=200, D_X=300, q=0.9, p=0.6이라 가정한다. E[saving]=0.54×400-0.4×200-0.06×300-20=98. 손익분기 p_min=220/(360-30+200)=220/530≈0.4151, z_max=1,000-118/0.54≈781.48. p=0.3이라면 E[saving]=0.27×400-0.7×200-0.03×300-20=-61로 채택하지 않는다. 같은 견적도 수락률에 따라 결과가 반전됨을 확인하는 단위시험용 숫자이며 어떤 지역의 수락률 추정값도 아니다.

원론적 근거: Scott et al. (2017)의 거절비용 문제, https://doi.org/10.1287/trsc.2016.0677 ; Lindsey & Mahmassani (2017)의 운송사 탐색 행동모델, https://doi.org/10.1016/j.tra.2016.10.001 ; Uber Freight 취소조건, https://help.uber.com/en/freight/shipper/article/using-uber-freight%E2%80%99s-shipper-platform?nodeId=9121b6ef-79e8-4340-b3e4-0b6bbaa213c5 . 본 식은 해당 연구를 그대로 인용한 것이 아니라 확률의 전기대법칙으로 도출한 TAKT용 식이다.

### 2.4 수락 확률의 측정

[실증·한정] Acocella, Caplice & Sheffi (2022), The End of “Set It and Forget It” Pricing? Opportunities for Market-Based Freight Contracts, MIT 공개 저장소(발행일 2022-03-22), https://hdl.handle.net/1721.1/141351 는 시장 대체 운임의 매력에 따른 계약 수락 행동을 분석한다. 이번 검색에서 확보한 저장소 초록의 범위로 설명하며, 출판 저널/세부 회귀계수는 not found. Aemireddy & Yuan (2019), MIT 석사 연구, https://hdl.handle.net/1721.1/121317 은 2015년 10월~2018년 9월의 화주 요청 데이터를 이용해 수락과 라우팅 가이드 실패를 로지스틱 회귀로 분석한다. 초록 내부에서 리드타임 방향 설명이 일관되지 않아 그 방향·계수를 TAKT에 이식하지 않는다.

[제안] 계약 운송과 스팟을 별도 모형으로 두고, 충분한 자체 로그가 생기면 다음 조건부 수락 모형을 보정한다.

$$
\operatorname{logit}(p)=\beta_0+\beta^T x+u_{lane}+u_{carrier}+u_{market}.
$$

logit(p)=ln[p/(1-p)]. x는 예약 전에 알 수 있는 시장 가격 대비 제시운임, 차종, 리드타임(시간 또는 틱), 시각/요일, 출발지역, 운송거리, 도크 예고대기, 계약 유형, 최근 응답성 등이다. u는 노선·운송사·시장 상태의 이질성을 나타내는 효과다. 계수와 부호는 실제 데이터로 검증한다. 수락률과 별개로 응답시간 분포, 취소의 조건부 확률 및 실제 픽업/납품시간 분포를 기록·추정한다. 부족한 표본은 층화 집계·축소 추정으로 처리하고 교차검증한다. OEM별 계수, 시장 등급별 확률, 견적 생성률, 응답 지연 분포 및 취소 분포는 not found.

정의 및 분모:

| 지표 | 분자 / 분모 | 주의 |
|---|---|---|
| quote coverage g | 유효 견적 도착 RFQ 수 / 대상 RFQ 수 | 거래 없는 조회도 기록 |
| tender acceptance p | 마감 이내 수락된 유효 요청 수 / 결과 확인 가능한 유효 요청 수 | 명시적 거절, 시간초과 구분; 미결은 검열 |
| post-accept shipper cancellation | 화주 취소 확정건 / 결과 확인 가능한 수락건 | 취소 주체 분리 |
| post-accept carrier cancellation | 운송사 취소 확정건 / 결과 확인 가능한 수락건 | 노쇼 포함 여부 명시 |
| fulfillment q | 성공 조건 충족 건 / 결과 확인 가능한 수락건 | 지연과 미이행 구분 |
| unconditional fill | 성공 건 / 전체 대상 요청건 | g,p,q의 분모와 코호트 정합 확인 |
| pickup/delivery lateness | 약정시간보다 늦은 완료 건 / 해당 결과 확인 가능 건 | OTIF와 별개 |
| Brier score | (1/n) Σ(p_i-A_i)^2 | 보류기간 예측 확률 보정 평가; n은 결과 확정된 요청 |

실시간 의사결정 로그는 견적 없는 건과 거절·만료·취소 건을 포함해야 한다. 수락건만 있는 정산 자료로 거절확률을 추정할 수 없다. 미요청 운송사의 반사실 수락 결과도 관측되지 않으므로 실제 로그 재생 시 새 정책의 미관측 조치에는 별도의 검증된 확률모형 또는 경계 시험을 써야 한다. 선택편향과 지지집합 밖의 외삽을 구분한다. Brier 점수는 본 보고서의 제안 지표이며 원정의는 Glenn W. Brier (1950), Verification of Forecasts Expressed in Terms of Probability, Monthly Weather Review 78(1), 1–3, https://doi.org/10.1175/1520-0493(1950)078%3C0001:VOFEIT%3E2.0.CO;2 (고전적 서지 식별자; 이번 검색에서 원문 재열람하지 못했으므로 본 지표는 위 식 자체로 정의한다).

## 3. TAKT 장부와 가치의 올바른 계산

### 3.1 정지·지각·OTIF

[프로젝트 전제 및 수학적 도출] H를 판 종료 틱, I_{jt}^{stop}을 공장 j의 수요가 있으면서 재료 부족으로 배치를 개시할 수 없는 비용 청구 조건의 지시변수, a_j를 정지 비용단가(비용단위/틱)라 하면

$$
C^{stop}=\sum_{t=0}^{H-1}\sum_j a_j I_{jt}^{stop}.
$$

작업지시 i의 마감틱 d_i, 완료틱 T_i(미완료는 +∞로 표기), 주문량 v_i, 지각 단가 w_i(비용단위/수량/틱), [x]_+=max(0,x)라 하면 현행 장부는

$$
C^{late}_{old}=\sum_{i:T_i\le H}w_i v_i[T_i-d_i]_+.
$$

이는 미완료 주문에 발생한 지각을 누락하므로 운송 정책이 실제 더 많은 주문을 완료했는데 지각비만 증가하는 비교 역전을 일으킬 수 있다. 종료 순간까지 이미 누적된 지각을 포함하는 병행 지표를 권고한다.

$$
C^{late,*}_{H}=\sum_i w_i v_i[\min(T_i,H)-d_i]_+
=C^{late}_{old}+\sum_{i:T_i>H}w_i v_i[H-d_i]_+.
$$

위 식의 모집단은 고정 코호트의 실제 발행된 작업지시이고, 주문량 전체에 지각 비용이 붙는 기존 정의를 유지한다. 판 시작 전에 이미 지각한 주문이 포함된다면 판 시작 이전 누적분을 별도 초기 잔액 처리한다. 대안으로 틱당 미완료 주문의 가중 지각 상태를 누적하되 종료 때 동일 비용을 다시 청구하지 않는다. 이는 종료 이후 미래 지각 전부를 추정한 값이 아니라 H까지의 최소 관측 손실이다. 잔여 재고/미완료/운송 약정의 미래 영향까지 비교하려면 공통 drain-out 또는 사전 고정한 종단 잔존가치 모형을 별도로 실행한다. 정책마다 종료시각이나 대상을 다르게 골라 유리하게 만들지 않는다.

$$
OTIF_H=\frac{\sum_{i:0\le d_i\le H}{\bf1}(T_i\le d_i)}
{\#\{i:0\le d_i\le H\}}.
$$

완료는 프로젝트상 전체 수량의 종료를 뜻한다. 이 정의는 프로젝트의 주문 정시율이고 외부 표준 OTIF의 모든 정의를 대표하지 않는다. 분모 0은 NA. 외주차량이 출발했다고 OTIF가 성공한 것은 아니다.

장부 수정은 별도 버전과 사전 판정 계약으로 시행한다. X028 실험에서는 기존 장부와 수정 진단 장부를 같은 사건로그에서 동시에 계산하여 서로 다른 결론을 밝히고, 수정 장부가 확정되기 전 기존 정의를 몰래 교체하지 않는다. 내부 조건의 출처: 사용자 질문, 00-PROJECT-BRIEF.md, 2026-11-28(비공개, URL not found). 일반 종료형 시뮬레이션 평가 근거: Averill M. Law (2023), Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas, Proceedings of the 2023 Winter Simulation Conference, §§3–6, https://www.informs-sim.org/wsc23papers/124.pdf .

### 3.2 자가 운송의 한계비용과 기회비용

[제안] 자가차량의 의사결정 증분 비용은 실제 추가 주행거리 D(적재+공차 km), 추가 유급시간 h(hour), 연료 소모 F_L(litre), 소모/통행료 및 실제 증가하는 추가 임금·수당으로 구성한다.

$$
\Delta C_{own,cash}=c_f F_L+c_{wear}D+c_{pay}h+C_{toll}+C_{other}.
$$

c_f는 비용단위/litre, c_wear는 비용단위/km, c_pay는 실제 추가로 지급되는 비용단위/hour다. 이미 지급하기로 한 교대 임금·감가·리스료가 외주 한 건으로 줄지 않으면 단기 현금절감은 0이다. 회계상 시간 배부원가는 다른 지표로 보존하고, 차량 감축·계약 종료 등 실제 고정비를 피하는 전략 연구에서만 F(N)의 차이를 더한다. 거리기반 감가가 엔진에서 실제 마모비를 나타내면 시간/고정 감가와 중복 여부를 점검한다.

자가차량이 다른 운송을 할 수 있다면 그 후속 정책의 정지/지각/운행비 차이가 기회비용이다. 두 상태 분기(do-own vs buy-spot)를 같은 미래 난수로 평가해 전체 장부 차이를 계산하면 기회비용이 내생적으로 반영된다. 이미 전체 네트워크 비용 차분에 포함된 이득에 별도 트럭 시간 그림자가격을 또 더하지 않는다. 내부 29→40대 평균 한계가치 등은 전체 변화에 대한 과거 집계이지 모든 결정에서 일정한 가격이 아니다(프로젝트 브리프).

ATRI의 비용항목은 운송사 비용을 분해할 참고 근거이지 해당 비용이 화주 외주 구매로 모두 회피된다는 증거가 아니다. Alex Leslie & Dan Murray (2025), An Analysis of the Operational Costs of Trucking: 2025 Update, ATRI, Tables 8–13, https://docs.publicnow.com/viewDoc?filename=139931%5CEXT%5CA6BBB2343EF3F9D36F53D010823AE882077CF1F5_1D87E5DC3DE2D76082CC0D18FEB69F12A11F3C7D.PDF .

### 3.3 예상 절감과 실현 절감

[제안] 견적 이벤트에서 예상 절감액을 별도 진단값으로 저장한다. 실제 비용 절감 크레딧을 그 이벤트에서 기장하지 않는다. 최종 실현된 절감은 기준판과 동일 수요·초기상태·외생 시장 입력으로 실행한 팔의 총비용 차이만으로 계산한다.

$$
S^{real}_{w,s}=C^{base}_{w,s}-C^{policy}_{w,s}.
$$

w는 보류 시장 주차 블록, s는 시드. 성공 건만 골라 계산하지 않는다. 미수락·취소·지연·재조달의 비용도 그대로 포함한다. 종료 전 확인된 운송 약정은 청구서가 미도착해도 발생/확정 부채로 계산하고 이미 지급액과 중복하지 않는다. 취소된 외주가 자가차량 운행을 실제 대체하지 않았다면 자가 비용을 차감하지 않는다. 납품이 정지 예방에 기여했는지는 필요한 모든 부품 및 실제 배치 시작 사건을 통해 확인한다. 재고부족 예방 기대값과 이후 실현비용 차이는 다른 기록이다.

## 4. 공개 실증: 운임 편차와 가용성 신호

### 4.1 미국 일반 트럭로드와 스팟 시장 연구

| 연구(저자·연도·출판처) | 확인된 결과 | 적용 한계 | 원문 URL |
|---|---|---|---|
| Alex Scott, Chris Parker, Christopher W. Craighead (2017, online 2016), Transportation Science 51(4), 1086–1101 | 대형 미국 화주 거래자료에서 스팟 운임이 계약운임보다 평균 약 62% 높다고 추정. 계약 거절 요인 및 주요/보조 운송사 반응 차이를 분석 | 단일 화주 표본; 62%는 개별 견적 변동범위나 OEM 보편 계수 아님 | https://doi.org/10.1287/trsc.2016.0677 |
| Alex Scott (2015), The value of information sharing for truckload shippers, Transportation Research Part E 81, 203–214 | 픽업까지 리드타임이 짧아질수록 스팟 비용이 커지는 관계; 시장조건의 시계열 상관 보고 | 비공개 대형 화주 자료; 자동차별 계수 not found | https://doi.org/10.1016/j.tre.2015.07.002 |
| Christopher Lindsey, Hani S. Mahmassani (2017), Transportation Research Part A 102, 261–273 | 3PL의 운송사 접촉 순서를 행동 정보에 따라 개선하는 모형 | 원문 초록 범위 확인; 개별 거절률/원자료 not found | https://doi.org/10.1016/j.tra.2016.10.001 |
| Lindsey, Frei, Ali Babai, Mahmassani, Park, Klabjan, Reed, Langheim, Keating (2013), TRB 92nd Annual Meeting, Modeling Carrier Truckload Freight Rates in Spot Markets | 동일 OD에서도 거래 운임 편차가 크며 거리, 노선, 차종, 계절 및 시장조건이 운임에 관계 | TRB 색인 초록 확인; 자동차·동일 노선의 분산 추정치는 not found | https://trid.trb.org/View/1242387 |
| Angela Acocella, Chris Caplice, Yossi Sheffi (2020), Transportation Research Part E 142, 102073 | 화주 과거 행동보다 현재 시장에서의 가격·요청 및 서비스 조건에 대한 반응을 관측. 서론에서 Aemireddy & Yuan(2019)의 백업 9–12%, 스팟 23–35% 프리미엄 인용 | 9–12%, 23–35%는 이 논문이 인용한 다른 연구의 평균 프리미엄이며 직접 측정된 스팟 분포 아님 | https://sheffi.mit.edu/sites/sheffi.mit.edu/files/2021-01/Acocella_Sheffi_Publication%202020.pdf ; 원연구 https://hdl.handle.net/1721.1/121317 |

위 연구에서 수치가 다르다고 모순은 아니다. 표본·기간·계약 기준·라우팅 순서가 다르다. 단일 분포의 최소·최대나 신뢰구간처럼 취급해서는 안 된다. 자동차 긴급 직송(예: 2시간 내 픽업)의 실제 스팟 프리미엄, 조건부 거절률 및 정시 납품률은 not found. 일반 트럭로드 연구는 모형의 방향과 변수 선정 근거로 쓴다.

### 4.2 USDA 농산물 시장의 실제 공개 운임 범위

[확립: 발행된 관측] USDA AMS, Specialty Crops National Truck Rate Report, 2025-09-24 발행(운임 대상 2025-09-23 화요일, 전주 2025-09-16 대비 표시), pp.2–4. 단위 USD/트럭로드. 냉장 농산물 단일 목적지 스팟 사례이며 중개료 포함, 별도 표시 없는 멀티픽업·멀티드롭 등의 추가요금 제외. 출처: https://mymarketnews.ams.usda.gov/filerepo/sites/default/files/2375/2025-09-22/1274060/ams_2375_00292.pdf .

관측 가격의 중점 m=(L+U)/2, 상대 범위폭 W=(U-L)/m. L/U는 해당 보고서의 범위 하단/상단이며 W는 본 보고서의 계산값이다.

| 출발/도착 및 품목군 | L–U (USD/load) | 중점 | 상대폭 W | 수급 |
|---|---:|---:|---:|---|
| Central Coast California → Baltimore, 엽채류 등 | 7,300–7,800 | 7,550 | 6.62% | Adequate |
| Salinas-Watsonville California → New York, 브로콜리/양상추 등 | 8,000–8,500 | 8,250 | 6.06% | Adequate |
| South/Central California → Atlanta, 감귤류 | 4,800–5,800 | 5,300 | 18.87% | Adequate |
| South/Central California → Dallas, 감귤류 | 3,700–4,300 | 4,000 | 15.00% | Adequate |
| San Luis Valley Colorado → Dallas, 감자 | 2,200–2,250 | 2,225 | 2.25% | Adequate |
| Delaware/Maryland/Eastern Shore Virginia → Baltimore, 수박 | 900–1,000 | 950 | 10.53% | Adequate |
| Vidalia District Georgia → Chicago, 양파 | 1,900–2,500 | 2,200 | 27.27% | Adequate |

표의 모든 원자료 URL: https://mymarketnews.ams.usda.gov/filerepo/sites/default/files/2375/2025-09-22/1274060/ams_2375_00292.pdf . 상대폭은 소수 둘째 자리 반올림이다. 위 행들은 임의로 선택한 공개 사례이고 시장 전체의 범위/분포가 아니다. 시간과 거리가 다른 행들의 절대가격을 비교해 자동차 단가를 정하지 않는다. 같은 Adequate 등급에서도 범위폭이 다르므로 수급 등급 하나로 가격 분산을 고정해서는 안 된다. 공표 범위는 실제 모든 거래별 샘플, 평균 거래가격, 표준편차 또는 예측구간이 아니다. 범위만으로 정규/균등/삼각분포를 특정할 수 없고, 그런 분포를 시뮬레이션에 쓰는 경우에는 스트레스 가정으로 명시한다.

[확립: 역사적 시장상태] USDA AMS, Agricultural Refrigerated Truck Quarterly, Q4 2017, feature article “Refrigerated Truck Rates Reach Historic Highs” 및 quarterly overview, https://www.ams.usda.gov/sites/default/files/media/RTQ4thquarter2017.pdf 는 2017년 말~2018년 초의 급등과 부족을 기술한다. 아래는 해당 보고서의 수송량 가중 미국 농산물 평균 단가(USD/mile)다.

| 기간 | 0–500 mi | 501–1500 mi | 1501–2500 mi | 2500+ mi |
|---|---:|---:|---:|---:|
| 2016 Q4 | 3.36 | 2.04 | 2.03 | 1.08 |
| 2017 Q1 | 2.81 | 1.86 | 2.05 | 1.05 |
| 2017 Q2 | 4.10 | 2.40 | 2.12 | 1.04 |
| 2017 Q3 | 5.06 | 2.52 | 2.25 | 1.26 |
| 2017 Q4 | 3.16 | 2.55 | 2.52 | 1.22 |

같은 Q4 대비 501–1500 mi 부문에서 보고서가 제시하는 상승률은 25%, 1501–2500 mi는 24%다. 0–500 mi는 반대로 감소했다. 급등이라는 시장 요약이 모든 거리/지역의 동일한 상승을 뜻하지 않는다. 보고서는 역사적 스트레스 시기 선택 근거로 쓰고 주별 재생은 실제 주별 데이터를 사용한다. 출처 동일: https://www.ams.usda.gov/sites/default/files/media/RTQ4thquarter2017.pdf .

### 4.3 가용성 지표와 수락 확률의 차이

USDA 공식 데이터 사전은 수급을 1=Surplus, 2=Slight Surplus, 3=Adequate, 4=Slight Shortage, 5=Shortage로 정의한다. 출처: https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets ; 최신 주차 뷰의 필드 사전 https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr .

이는 서열 변수이지 수락률 또는 가용 대수의 선형 수치가 아니다. (6-a)/5 같은 임의의 수락 확률 변환을 금지한다. 독립적인 견적 요청/수락 자료가 있을 때만 등급별 확률을 보정할 수 있다. 가격이 보고되지 않은 원인이 무거래, 미수집 또는 품목/노선 차이인지 구별하지 못하면 결측으로 보존한다.

[제안] 동일 주차의 지역별 가격 및 수급을 결합하여 시장 상태 z_w로 두고, 수락 확률의 공통 잠재변수와 함께 사용한다. 다른 상관 가정(독립 vs 공동 부족)은 스트레스 팔로 비교한다. 공표 자료에 없는 자동차 스팟 거절의 역사적 경로는 재생된 실측값이 아니라 합성 스트레스이며 구분해서 보고한다.

미국 FHWA의 건화물 dry van 비용 연구도 노선별 장비 불균형과 방향에 따른 운임 차이를 설명한다. Federal Highway Administration, Comprehensive Truck Size and Weight Limits Study, Modal Shift Comparative Analysis Technical Report, Appendix C, https://ops.fhwa.dot.gov/freight/sw/map21tswstudy/technical_rpts/mscanalysis/app_c_cost_model.htm . 이는 자동차에 특화한 운송 견적 데이터가 아니고, 공차/방향 불균형을 고려할 근거다.

### 4.4 유럽 도로화물 시장: 농산물과 다른 교차 확인

[실증·한정] IRU·Ti·Upply의 유럽 도로화물 운임 벤치마크는 별도의 계약/스팟 지수로 제공된다.

| 관측기 | 계약 지수 | 스팟 지수 | 발행기관 원자료 |
|---|---:|---:|---|
| 2025 Q2 | 132.2 | 132.2 | 2025-08-05, https://www.iru.org/news-resources/newsroom/european-road-freight-rates-converge |
| 2025 Q4 | 136.9 | 135.1 | 2026-02-03, https://www.iru.org/news-resources/newsroom/european-road-freight-rates-q4-2025-contract-rates-spot-rates-steady |
| 2026 Q3 | 148.9 | 147.6 | 2026-11-10, https://www.iru.org/news-resources/newsroom/european-road-freight-rates-steady-record-highs |

서로 다른 거래군의 집계지수이므로 지수비를 특정 노선의 스팟/계약 가격비라고 읽을 수 없다. 하지만 스팟 가격이 계약보다 항상 비싸다는 단일 상수 가정의 정당화 근거로 사용할 수 없음을 보여준다. 유럽 일반 화물의 시장 방향을 확인하는 보조자료로 쓰고, 해당 독일·체코 자동차 공장의 전용계약 운임이나 30분 긴급 픽업 보장은 not found. 일본·한국 시장의 동일 정의 장기 스팟/거절 공개 데이터셋은 본 조사에서 not found.

## 5. ATRI 운송사 비용: 관측 범위와 올바른 해석

[확립: 미국 조사 통계] American Transportation Research Institute(ATRI), An Analysis of the Operational Costs of Trucking. 제공된 시드 페이지는 최신 보고서인 2026 Update의 2025년 비용 결과를 제공한다. 2026년 7월 15일 기관 발표로 확인. 2025년 평균 $2.336/mile, 연료 제외 $1.854/mile. 2024년은 $2.260 및 $1.779, 2023년은 $2.270 및 $1.716이었다. 출처:
- 2026년: https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/
- 2025년: https://truckingresearch.org/2025/07/new-atri-report-shows-trucking-profitability-severly-squeezed-by-high-costs-low-rates/
- 2024년: https://truckingresearch.org/2024/06/new-atri-research-industry-costs-increased-more-than-6-percent-during-freight-recession/
- 공식 보고서 목록: https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/

### 5.1 비용 항목별 관측 범위

Alex Leslie & Dan Murray (2025), An Analysis of the Operational Costs of Trucking: 2025 Update, ATRI, Table 8, p.15(보고서 인쇄 페이지). 공개 사본의 원보고서 표를 읽었다. 다음 표는 2022–2024년 연평균 세 점과 그 최소~최대 범위다. 달러/주행마일이며 개별 업체의 최저~최고 범위, 입찰가 범위 또는 신뢰구간이 아니다.

| 비용 항목 | 2022 | 2023 | 2024 | 3개 연평균 범위 |
|---|---:|---:|---:|---:|
| 연료 | 0.641 | 0.553 | 0.481 | 0.481–0.641 |
| 트럭/트레일러 임대·구매 지불 | 0.331 | 0.360 | 0.390 | 0.331–0.390 |
| 수리·정비 | 0.196 | 0.202 | 0.198 | 0.196–0.202 |
| 보험 | 0.088 | 0.099 | 0.102 | 0.088–0.102 |
| 허가·면허 | 0.015 | 0.009 | 0.009 | 0.009–0.015 |
| 타이어 | 0.045 | 0.046 | 0.047 | 0.045–0.047 |
| 통행료 | 0.028 | 0.034 | 0.038 | 0.028–0.038 |
| 기사 임금 | 0.724 | 0.779 | 0.798 | 0.724–0.798 |
| 기사 복리 | 0.183 | 0.188 | 0.197 | 0.183–0.197 |
| 총계(원자료) | 2.251 | 2.270 | 2.260 | 2.251–2.270 |

원자료(표의 모든 항목): https://docs.publicnow.com/viewDoc?filename=139931%5CEXT%5CA6BBB2343EF3F9D36F53D010823AE882077CF1F5_1D87E5DC3DE2D76082CC0D18FEB69F12A11F3C7D.PDF . 총계는 원보고서 값을 사용하였으며 항목 반올림에 따른 미세 차이를 임의 수정하지 않았다.

동 보고서 Table 11의 2024년 업종별 평균(USD/mile)은 Truckload $2.13, Specialized $2.32, LTL $2.49이다. Table 13의 2024년 지역별 집계는 South Central $2.107에서 Northeast $2.461까지이며 Southeast는 $2.196이다. 이는 표본 집단의 평균 범위이고 Spartanburg 자동차 계약운송 비용 그 자체는 아니다. Table 9의 2024년 평균 시간비용은 $90.89/hour이며 거리비용과 별도 표현된 동일 비용이므로 둘을 단순 합산하면 안 된다. 같은 원자료 URL: https://docs.publicnow.com/viewDoc?filename=139931%5CEXT%5CA6BBB2343EF3F9D36F53D010823AE882077CF1F5_1D87E5DC3DE2D76082CC0D18FEB69F12A11F3C7D.PDF .

2026 Update 공식 다운로드는 무료 보고서 요청 양식을 요구하여 이번 조사에서는 제출하지 않았다. 기관 공개 발표로 위 전체평균을 확인했지만 2026 Update의 전문 표 및 개별 비용 분포는 이번 조사에서 not found. https://truckingresearch.org/2026/07/analysis-of-the-operational-costs-of-trucking-2026-update/ .

### 5.2 비용·운임·회계 단위의 일치

[제안] 외주 견적은 운송사 원가가 아닌 화주 지불가격이다. ATRI 차량 운행원가 $/mile과 USDA 단일 배송 $/loaded-route-mile은 분모부터 같다고 가정하면 안 된다. 자가차량 실주행거리에는 빈 차량 위치이동도 포함하고, 외주 가격에는 계약상 포함된 비용·보전·마진을 따로 확인한다. 미국 달러 데이터를 게임 비용단위로 변환하려면 기준 통화 및 환율 날짜, 단위 변환, 현지 운임 보정값을 기록한다. 1 mi=1.609344 km이므로 USD/mi를 USD/km로 바꿀 때 1.609344로 나눈다(국제 mile 정의의 단위 환산). 단위 근거: NIST Special Publication 811, Appendix B, https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors (단위 정의 참조; 본 조사에서 페이지 직접 재열람은 하지 않음). 실제 목표 공장별 운임, 환율과 정지비의 화폐 환산비율은 프로젝트 입력을 받아야 하며 not found.

ATRI는 미국 for-hire motor carrier 자료를 비식별 평균으로 발표한다고 밝힌다. 따라서 자가차량 비용·독일/체코/한국/일본 임금 및 통행료의 직접 실측값은 아니다. 데이터 수집 공지: https://truckingresearch.org/2026/04/atri-extends-deadline-to-participate-in-2026-operational-costs-data-collection/ .

## 6. 공개 데이터 취득 및 자동차 계약의 결손

### 6.1 데이터 카탈로그

| 자료 | 시간·단위·주요 필드 | 실제 사용처 | URL |
|---|---|---|---|
| USDA AMS Agricultural Refrigerated Truck Quarterly Datasets | XLSX; 분기 물량, 지역·거리별 $/mile, OD별 $/load 및 $/mile, 주별 출발지·품목 가용성 | 장기 집계 및 수급 코드 확인 | https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets |
| USDA AgTransport Refrigerated Truck Rates and Availability | 원본 데이터 제목의 위젯 확인. 데이터 식별자 acar-e3r8; 전체 API 응답은 이번 접근에서 검증되지 않음 | 전체 역사 주차 수집 후보. API 실패 시 공개 주간 보고서 아카이브 사용 | https://agtransport.usda.gov/widgets/acar-e3r8 |
| USDA AgTransport 최신 주차 뷰 | date, year, quarter, month, region, origin, destination, distance, commodity, weeklow, weekhigh, midpoint, rpm, availability | 스키마·코드 정의 및 검증; 최신주만 있으므로 장기 학습에 부적합 | https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr |
| USDA AgTransport OD 분기 뷰 | year, quarter, region, destination, rate_per_mile, rate_per_truckload | 장기 수준 비교; 일주일 재생에는 사용하지 않음 | https://agtransport.usda.gov/Truck/Quarterly-Refrigerated-Truck-Rates-by-Origin-Desti/qm5q-5r5f |
| USDA AgTransport 주별 평균 시계열 | 연도, 주, 평균 $/mile; 연결된 자료 | 시계열 변화 및 스트레스 구간 탐색 | https://agtransport.usda.gov/Truck/Average-refrigerated-truck-rate-per-mile-by-week-a/rpn9-au6s |
| USDA National Agricultural Library ESMIS 아카이브 | Fruit and Vegetable Truck Rate Report, 날짜별 PDF; National Truck Rate Report 날짜별 텍스트 자료 | 과거 실제 보고서에서 표와 부족 등급 추출, 공표시점 확인 | https://esmis.nal.usda.gov/publication/fruit-and-vegetable-truck-rate-report ; https://esmis.nal.usda.gov/publication/national-truck-rate-report |
| USDA Quarterly 보고서 아카이브 | 분기 지역별 시장, 물량 및 요금 | 급등 맥락 및 보고시차 | https://www.ams.usda.gov/services/transportation-analysis/agrtq |
| ATRI 운영비 보고서 | 연간 비용, 항목 및 업종/지역별 평균 | 미국 운송사 비용 구성과 민감도 | https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ |
| IRU/Ti/Upply | 유럽 분기 스팟/계약 지수 | 유럽 시장 스트레스 배경 비교 | https://www.iru.org/news-resources/newsroom/european-road-freight-rates-steady-record-highs |

USDA 최신 주차 뷰의 데이터 사전은 weeklow/weekhigh를 주별 보고 범위의 양단, midpoint를 두 값의 평균, rpm을 midpoint/distance로 정의한다. 표준화 산식:

$$
m_{lw}=(L_{lw}+U_{lw})/2,\quad r_{lw}=m_{lw}/d_l,\quad
W_{lw}=(U_{lw}-L_{lw})/m_{lw}.
$$

l=OD·품목군·차종을 구분한 묶음, w=보고주차, d_l=보고 거리(mile). m은 USD/load, r은 USD/mile, W는 무차원. 단가가 결측이거나 d_l<=0, m<=0이면 산출하지 않는다. 품목군 중복, 동일 날짜/OD의 행 중복, 개정판, 주 종료일과 공개일을 검사한다. 실제 거래량이 없으면 거래량 가중 평균이라고 부르지 않는다. 출처: USDA 공식 필드사전 https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr ; USDA 데이터 설명 https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets .

분기 데이터는 주차 합계의 단순평균과 같지 않을 수 있고, 수송량 수집범위도 전체가 아니다. 농산물 운임의 일부 특수 품목·차종은 보고서 주석으로 구분해야 한다. 분기판의 공개 시차를 고려해 분기 보고값을 과거 예약시점에서 이미 알려진 값처럼 사용하지 않는다.

### 6.2 자동차 계약 관행과 결손 항목

[관행·사례] HARMAN Automotive (March 2024), Supplier Logistics Manual, p.16은 표준 물류와 달라지는 운송에 사전 서면/도구상 합의를 요구하고, 공급자 귀책 지연 시 공급자 비용 부담 및 추적을 요구한다. HARMAN 요청에 따른 변경은 별도 승인 절차로 다룬다. https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf .

KIRCHHOFF Automotive (2016), Supplier Logistics Manual, release 1.1, §8.1, p.24는 생산 중단 위험에 대응하는 premium freight를 별도 표준외 운송으로 정의하고 발생 및 원인을 추적하도록 요구한다. https://www.kirchhoff-automotive.com/uploads/tx_sbdownloader/KA_SUPPLIER_Logistics_Manual__V_1.1_2016.pdf .

이 매뉴얼은 외주 승인과 비용 책임의 존재를 확인하는 자료로 유효하나, 특정 목표 OEM의 실제 체결 계약은 아니다.

| 필요한 자동차 계약/실측 | 확인 결과 | 확보할 사내 근거 |
|---|---|---|
| Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg 노선별 기본료/거리료/최소운임 | not found | 운송사 계약 rate card, 견적서 및 정산 |
| 긴급 surcharge, 연료연동, 시간대/주말 추가, 공차·톨·복귀·도크대기·다중 하역 | not found | 계약 부속서, 인보이스 항목 |
| 견적 만료, 가격 고정, 수락 SLA, 최대 응답시간 | not found | 견적 API/TMS 약관 및 타임스탬프 |
| 전용/예약용량 수량, take-or-pay, 최소 사용료, 위약금, 비보장 예외 | not found | 실제 체결 계약, 용량 보장/위반 조항 |
| 화주/운송사 취소 및 노쇼 확률, 취소시점별 요금/환불 | not found | 거절·취소 전체 로그, 정산·환불 증빙 |
| 부품 품질/보안, 전용장비, 랙, 순서배송, 기사/차량 출입, EDI/ASN 승인 | 대상 공장별 계약값 not found | 승인 운송사 목록, 출입/포장/납품 절차 |
| 기회비용, 라인 정지비 및 지각비의 화폐/게임 비용단위 대응 | 공개 독립 검증 not found | 내부 장부 정의, 실제 비용·생산 및 운송 증빙 |
| 같은 화물에 대한 실제 스팟 견적 분포 및 응답 결과 | not found | 실패 포함 RFQ/tender/booking/delivery/invoice 로그 |

데이터는 운영 시점까지 알려진 것과 결과 관측을 분리한다. HARMAN/KIRCHHOFF 공개 매뉴얼의 근거 및 미국 Uber의 약관 예시를 자동차 계약값의 대체 숫자로 사용하지 않는다. 비용 부담이 공급자에게 전가되는 경우 공장 단독 장부와 전체 공급망 장부에서 다르게 보일 수 있다. 내부 평가의 관점(단일 법인 또는 네트워크 총비용)을 사전에 고정하고 비용 귀속을 전환하여 절감한 것처럼 보이지 않게 한다.

## 7. 보류 주차 재생과 반증 계획

### 7.1 세 갈래 데이터와 누출 방지

[제안] 자료를 (A) 자동차 RFQ/응답/정산 실측, (B) USDA 농산물의 주별 가격·수급 충격, (C) ATRI/IRU 비용·시장 참고치로 분리한다. A만으로 자동차 절대 단가와 거절모형의 경험적 보정을 검증할 수 있다. B는 계절적·공통 충격을 재생하는 외부 스트레스 자료이고 C는 비용 항목의 합리성 검토용이다. A가 없으면 숫자를 not found로 유지하며, 합성 수락 모형 결과를 외부 타당화라고 부르지 않는다.

1. 수집한 원자료, 출처 URL, 파일 해시, 데이터 사전, 공표 및 수집시각을 고정한다. 주차 키와 UTC/현지 시각을 정규화한다.
2. 훈련 기간, 검증 기간, 마지막 보류 시험 주차들을 시간순으로 분리한다. 동일 주차의 여러 지역과 여러 시드는 같은 분할에 둔다. 훈련에서만 가격 변환·분포·수락모형·정책을 맞춘다.
3. 8.6일 판은 주 경계를 통과할 수 있다. 겹치는 인접 시장 입력을 훈련과 시험에 함께 쓰지 않는다. 판에 필요한 연속 주차를 블록으로 묶고 분할 경계에 필요한 완충구간을 둔다.
4. 보류된 역사 가격/수급은 시뮬레이터의 외생 시장 과정에만 주입한다. 예약 정책은 당시에 공표된 자료와 시뮬레이터가 그 시각에 발행한 견적만 본다. 실제 주 전체의 low/high가 미래에도 알려져 있다고 보지 않는다.
5. 보류 주차에서 정책·임계값·가격 스케일·종단 장부·비용 한도를 재조정하지 않는다. 변경하면 새로운 보류 시험을 만든다.

방법론: Rob J. Hyndman & George Athanasopoulos (2021), Forecasting: Principles and Practice, 3rd ed., OTexts, §5.10, https://otexts.com/fpp3/tscv.html . 여기서 제안한 주차/지역 블록과 TAKT의 짝 재생 절차는 이 일반 원칙을 프로젝트에 적용한 설계다.

주차별 시장 충격을 자동차 내부 기준단가에 가하는 경우, 절대가격 대신 훈련 구간의 양수 중앙값을 이용한 무차원 변환을 제안한다.

$$
M_{lw}=\frac{r^{USDA}_{lw}}{\operatorname{median}_{v\in train}(r^{USDA}_{lv})},
\qquad
z^{stress}_{lw}=z^{auto,base}_l M_{lw}.
$$

이는 시장 충격의 스트레스 이전 가정이다. 자동차 기초 견적 z^{auto,base}_l이 없으면 절대가격 결과를 내지 않는다. 필요한 경우 두 끝점 L/m, U/m으로 범위 시나리오를 만들되 실측 거래의 확률분포라고 주장하지 않는다. 원자료의 노선/품목 특성이 목표 노선과 다르므로 대응 매핑을 문서화하고 여러 매핑에 대한 민감도를 보고한다. 시장 등급을 1~5의 확률로 변환하지 않는다. 가격·수급의 결합 관측 행을 같은 주차에서 유지하고, 거절의 잠재 충격은 자체 로그 없이는 합성이라고 표시한다.

### 7.2 비교 실험 팔

| 팔 | 정책 | 목적 |
|---|---|---|
| B0 | 현재 자가 중심 기준 정책(기존 활성 계약도 유지) | 봉인 기준판 |
| B1 | 사전 확정 계약/예약량 최적화, 실제 제약 | 사전 확보의 가치 |
| S0 | 모든 견적 즉시 수락·즉시 가용 | 오직 낙관 상한 및 결함 검출, 채택 후보 아님 |
| S1 | 가격 기준만으로 구매 시도, 거절/취소 모델은 동일 | 기대 총비용 규칙의 비교군 |
| S2 | 기대비용 및 실행 제약, 거절·취소·응답시간·대체재 | 본 제안 정책 |
| S3 | S2 + 하방 수락확률/상방 견적/공통 시장 부족 + 도크·기한 제약 | 강건성 검증 |
| S4 | 외주 요청 전부 거절, 실제 fallback만 | 구매가 불가능할 때 안전 동작 확인 |
| A0 | 실제 승인·취소·장부와 완전 미래정보가 있는 오라클(선택) | 달성 가능한 하한이 아닌 완전정보 참고치 |

S4의 전부 거절은 경계값이지 실제 거절률 주장 아님. S0과 A0의 절감은 성과로 채택하지 않는다. S4에서는 외주차량 생성 금지, 시간/비용이 정책에 따라 실제 발생, 자가·계약 백업 제약 준수, 운송 요청 손실의 명시적 기록을 검사한다. 장기 전부 거절에서 S2가 항상 B0보다 이겨야 한다고 가정하지 않지만 안전한 대안과 사전 정의된 위험 한도 내에서만 허용한다. 실제 현장에 위험한 운송을 강행하는 실험을 뜻하지 않는다.

다음 조건을 교차한다: 관측 급등/부족 주, 평시, 낮은 가격/부족의 조합, 늦은 응답, 만료 직전, 수락 후 취소, 공동 거절, 도크 병목, 자가차량 전량 사용 중, 자가차량이 여유로운 상태, 부품이 동시에 부족하여 외주 한 건만으로 배치를 시작할 수 없는 경우. 공급·수요의 상관을 보존하고 필요시 공통 스트레스와 독립 시나리오를 별도로 비교한다.

확률이 미측정인 동안에는 [0,1] 수락률과 취소율의 여러 사전 지정 민감도 점을 조사한다(실측률 추정 아님). 단일 임계값을 고르지 않고 수락률-운임-후속 지연의 손익 경계면을 출력한다. 학습이 없는 영역을 채택 근거로 삼지 않는다.

### 7.3 짝 시드 및 통계 판정

[확립: 통계식 / 제안: 판정 계약] Law (2023), Proceedings of the Winter Simulation Conference, §§4,6, https://www.informs-sim.org/wsc23papers/124.pdf 는 독립 반복 및 시스템 비교를 설명한다. 판 내 24,780틱을 독립 표본 수로 세지 않고, 동일 외생 조건의 독립 반복짝을 단위로 한다.

같은 week/block w 및 seed s에서 D_{w,s}=C^{S2}_{w,s}-C^{B0}_{w,s}, G_{w,s}=OTIF^{S2}_{w,s}-OTIF^{B0}_{w,s}. 음수 D는 비용 감소, 양수 G는 정시율 개선이다. 표본이 서로 독립인 짝 n개의 경우:

$$
\bar D=\frac1n\sum_{i=1}^{n}D_i,\qquad
s_D^2=\frac{1}{n-1}\sum_i(D_i-\bar D)^2,
$$

$$
CI_{1-\alpha}(\mu_D)=\bar D\pm t_{1-\alpha/2,n-1}\frac{s_D}{\sqrt n}.
$$

G도 동일 방식, 단위는 비율 또는 ×100하여 %p로 표시한다. 95% 양측 구간을 택하면 α=0.05이며, 비용/정시율의 사전 지정 단측 판정을 쓰는 경우 그에 맞는 분위수를 사용한다. 보류 주차 하나를 여러 시드로 반복하거나 주차들이 인접하여 상관된 경우, 단순한 전체 n쌍 IID 구간은 과도하게 좁아질 수 있다. 주차 블록을 군집 단위로 집계하고, 독립 블록에 대한 구간 또는 시계열 상관을 고려한 블록 재표집을 보조로 제안한다. 판별/시장별 결과 및 블록 수를 공개한다. 복수 판·팔 검정의 다중비교 처리와 최소 검출효과는 사전 결정하며 실제 필요한 표본수는 not found(내부 분산 및 허용 오차에 의존).

상대비용을 판단하는 경우 각 양의 기준비용에 대해 d_i=(C^{S2}_i-C^{B0}_i)/C^{B0}_i를 기록하고 평균 차이의 비율과 총액 비율을 혼동하지 않는다. 분모가 0인 짝은 상대비용 NA이며 절대차를 보존한다.

예를 들어 비용 허용상한 δ_C, OTIF 비열등 마진 δ_G≥0, 일방 구간의 비용 상한 U_C, 정시율 하한 L_G를 사전에 지정하여

$$
U_C\le \delta_C,\qquad L_G\ge-\delta_G
$$

를 기본 판정으로 쓴다. 비용 절감을 채택의 필수 조건으로 한다면 δ_C=0에서 엄격한 U_C<0을 요구하거나 최소 경제 절감폭 ε>0에 대해 U_C<−ε를 요구한다. OTIF 개선 주장이라면 L_G>0. ε,δ_C,δ_G 및 서비스 목표는 이 보고서에서 임의 확정하지 않는다. 내부 판정 계약에 이미 정해진 기준이 있으면 그것을 봉인하고 사용한다.

공통난수는 정책마다 실행 경로가 달라져도 외생 수요·도로·시장 상태를 동일하게 유지하도록 설계한다. 단일 순차 RNG에서 호출 횟수만 같을 것을 기대하지 말고 사건/차량/요청/시장 시간대별 고정 키로 독립 스트림을 배정한다. 공통 시장의 제한된 외부 차량을 서로 다른 화물이 동시에 소비하는 경우 동일 슬롯을 중복 수락하지 않는다. 확률적 반응을 비교할 때는 동일한 외생 잠재 난수를 사용하되 정책별 조건부 확률을 적용하고, 실제 역사 로그와 합성 결과를 구분한다. 이는 TAKT 구현 권고다.

### 7.4 거절·급등 재생의 결과 기록과 정책 기각 조건

필수 기록은 판/시드/주차, 외부 견적 수 및 미도착 수, 만료, 수락, 거절, 취소 주체, 재탐색 비용/시간, 실제 납품, 금액의 약정·지급·환불, 자가 대체 거리/시간, 도크 대기, 정지틱, 현행/보정 지각비, 종료시 미완료 주문수/수량, OTIF, 법규 위반 및 새롭게 차단된 주문 수다. 비용과 서비스의 원인 분해는 합이 총비용 차이와 일치해야 한다.

선택적으로 총비용 차이 D의 꼬리위험을 보고한다. 손실 상위 1−α 꼬리를 표현하는 CVaR는 이산 경우에도 다음 정의를 이용할 수 있다.

$$
\operatorname{CVaR}_{\alpha}(D)=\min_\eta\left(\eta+\frac{1}{1-\alpha}E[(D-\eta)_+]\right).
$$

α는 신뢰수준(0<α<1), η는 비용 손실 임계값. 표본 평균으로 E를 대체할 때 충분한 독립 블록 수가 필요하다. 이 식은 선택 위험지표의 명시적 정의이며 α나 허용 상한은 프로젝트가 사전 선택한다. 위험 목적을 추가할 때는 비용 감소와 서비스 악화를 혼합해 은폐하지 않는다.

**즉시 기각 또는 채택 보류 조건(제안):**

| ID | 조건 | 판정 |
|---|---|---|
| R1 | 견적 수신/거절/만료에도 외부 트럭이 자동 생성되거나 가용량 초과 | 구현 결함, 기각 |
| R2 | 미래 주차 고가/저가 또는 미래 수락·실제 도착시각을 예약 전에 사용 | 정보누출, 기각 |
| R3 | S0의 무조건 수락 또는 확률 1에서만 절감, 실측/합리적으로 보수적인 거절 시 비용 또는 OTIF 기준 실패 | 보장 의존, 기각 |
| R4 | 거절·취소·실패·미결 약정이 비용에서 사라지거나 견적상 예상 절감만으로 비용 차감 | 장부 결함, 기각 |
| R5 | 동일한 자가 고정비가 실제로 회피되지 않았는데 외주 사용 때마다 감가·임금을 전액 절감 처리 | 미실현 절감, 기각 |
| R6 | 기존 종료 지각 장부에서만 개선되고 보정/종단 진단에서 역전하거나 미완료를 늘려 이득 | 채택 보류, 종료 장부 정합 필요 |
| R7 | 사전 정한 비용상한, OTIF 마진, 위험 한도 또는 새 차단 작지 금지 조건 실패 | 판정 계약상 기각 |
| R8 | 차량/기사/도크/적재/승인 등 법적·물리 제약 위반 | 기각 |
| R9 | 자동차 견적/수락 검증 자료 없이 USDA/ATRI만으로 절대 ROI 또는 OEM별 성능을 주장 | 외부 타당성 부족, 실증 채택 보류 |
| R10 | 보류 주차에서 매번 임계값을 재조정하거나 실패 주차를 제외 | 보류 평가 무효, 새 보류 필요 |

정책의 개선 여부는 아직 시뮬레이션 실행으로 측정하지 않았다. 본 조사는 재현 가능한 시험 설계와 증거 수집에 관한 보고서다. 실제 홀드아웃 절감액, OTIF 차이, 최적 예약량, 최적 구매확률 임계값 및 통계적 유의성은 모두 **not found / not run**.

## 8. 최소 구현과 판정에 필요한 시험

[제안] 최초 버전은 기존 배차 엔진 전체를 교체할 필요가 없다. 외주조달 어댑터가 견적/거절/확정/취소 사건과 용량을 소유하고, 현재 재고·생산·운송 상태를 읽어 기존 실행 경로에 물리 차량을 확정 후에만 삽입한다. 기존 저장·복원 기능으로 동일 상태에서 자가/계약/외주 후보의 장부 차이를 계산한다. 단기 부분 시뮬레이션의 결과는 전체 판 시험으로 확인한다.

| 모듈 | 입력 및 출력 | 최소 단위/통합시험 |
|---|---|---|
| QuoteProvider | RFQ, 시장상태→견적/무응답, 만료 | 만료 전후, 날짜 경계, 무견적 |
| CapacityPool | 자가/확정 전용/일반계약/스팟 슬롯→가용 용량 | 0 용량, 동시 요청, 동일 차량 중복 금지 |
| TenderEngine | 유효 견적, 응답시간 및 조건부 확률→수락/거절 | p=0/1, 늦은 응답, 한 번만 응답, 스냅샷 복원 |
| CancellationEngine | 수락 후 취소 주체·시각·계약→수수료/환불/fallback | 무료/유료 취소, 노쇼, 약정·청구 중복 없음 |
| ValueEvaluator | 상태 복제, 비교정책→기대 장부 차이 | §2.3 가상 사례 98/-61, p 또는 pq=0, 동일 견적의 다른 기회비용 |
| Ledger | 약정·실제 배송 및 비용 사건→현행/진단 장부 | 미완료 지각 포함, 무운행 고정비 절감 금지, 대사 |
| ReplayHarness | 봉인 주차, 시드 및 팔→차분/판정 | 입력 해시 동일, RNG 키 고정, 누출 탐지, 모든 거절 안전 동작 |

실행 가능한 구입 후보의 간단한 의사코드:

    if not approved_service or not feasible_pickup_window:
        return feasible_fallback
    if quote_expired:
        return requote_or_fallback
    evaluate own_now, committed_contract, hold, ask_spot_with_fallback
    discard infeasible candidates
    choose minimum expected network cost subject to risk/service constraints
    if choosing ask_spot:
        issue tender; schedule response_or_timeout
        on accept: lock actual capacity and terms
        on refusal/expiry: recompute fallback from current state
        on cancellation: settle fee/refund; recompute fallback
        on delivery: move actual material, close physical delivery
    record actual events and costs; never credit predicted savings

초기 실험에서는 구매를 다수 후보 견적마다 즉시 반복하지 않고 요청/취소 비용과 응답 지연이 모델상 존재하도록 한다. 어떤 마감 전에 여러 업체에게 문의할 수 있는지 계약 및 실제 물리 슬롯에 따라 결정한다. 구입을 해도 자가트럭이 계속 다른 주문을 운송할 수 있는지 해당 운행을 별도 경로로 실행한다. 복수 주문을 구하는 하나의 배송의 기대가치를 주문별로 중복 합산하지 않는다.

## 9. 무엇이 확립되었고 무엇이 아직 미확립인가

| 판정 | 항목 | 근거/범위 |
|---|---|---|
| 확립 | 유효 견적·수락·실제 이행은 별도 사건으로 구분할 수 있고 전체 기대비용은 조건부 분기 합 | 확률 항등식; Uber 공개 조건 사례 https://help.uber.com/en/freight/shipper/article/using-uber-freight%E2%80%99s-shipper-platform?nodeId=9121b6ef-79e8-4340-b3e4-0b6bbaa213c5 |
| 실증·한정 | 미국 TL에서 계약 수락 거절과 가격 프리미엄 관측 | Scott et al. 2017, https://doi.org/10.1287/trsc.2016.0677 |
| 관행·한정 | 자동차 부품사가 긴급운송을 승인·추적하며 귀책 비용을 관리 | HARMAN/KIRCHHOFF, https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://www.kirchhoff-automotive.com/uploads/tx_sbdownloader/KA_SUPPLIER_Logistics_Manual__V_1.1_2016.pdf |
| 확립 | USDA는 농산물 스팟 범위와 수급등급을 공개하며 수급은 확률이 아님 | https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets |
| 실증·한정 | ATRI의 미국 운송사 집계 비용 | https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ |
| 미확립 | 모든 국가에서 스팟은 계약보다 일정 비율 비싸다 | 지지되지 않는 일반화; 유럽 지수의 다른 움직임 https://www.iru.org/news-resources/newsroom/european-road-freight-rates-converge |
| 미확립 | USDA 등급에 대응하는 자동차 요청 수락률, 대상 OEM별 견적 및 취소조건 | not found |
| 제안·미시험 | 본 기대비용 규칙이 TAKT의 실제 총비용을 낮추고 OTIF를 유지한다 | 보류 주차·짝 실행 필요. 실측 결과 not found / not run |

## 10. 조사 방법, 접근 한계 및 최종 판단

검색은 USDA/ATRI의 시드 URL을 시작으로 USDA AMS·AgTransport·NAL, INFORMS, MIT 저장소와 연구자 원문, Elsevier 발행사 초록, IRU, Uber Freight, 자동차 부품사의 공개 매뉴얼, WSC 및 OTexts를 확인했다. 실제 접근 가능한 원문(USDA 2017 분기 보고서, 2025-09-24 운임 보고서, Acocella & Caplice 2023 논문, Acocella et al. 2020 논문, ATRI 2025 보고서 공개 사본, HARMAN/KIRCHHOFF 매뉴얼, Law 2023)을 열어 관련 부분의 텍스트와 표를 확인했다. 일부 PDF 화면 캡처는 캐시 오류가 발생해 추출 텍스트를 사용했다. USDA/ATRI 시드 URL의 직접 열기는 일부 403이었으나 발행기관 검색 색인 및 공식 발표, 대체 공개 원자료에서 내용을 확인했다. 몇몇 학술 논문의 발행사 전문 및 MIT 저장소 직접 열기는 접근 오류로 초록/서지 확인에 그쳤다. 2026 ATRI 전체보고서는 요청 양식 제출 없이 전문 확보하지 못했다. USDA 전체 역사 API는 접근하지 못해 이번 조사에서 실제 대량 추출·분포 계산·보류주 실행은 수행하지 않았다. 특정 논문의 서지가 불완전한 경우 확인된 범위만 표기했으며, 자동차 데이터가 없는 곳은 not found로 명시했다.

본 보고서는 정책과 장부 수식을 설계한 것이며, 프로젝트의 엔진 코드, 실제 운송 계약, 비공개 RFQ 및 정산 자료를 검사하거나 변경한 것은 아니다. 사용자 요청에 따라 파일 하나의 작성 외 다른 저장소 파일 수정은 계획하지 않는다. 수락률·운임·취소율·종단 비용·허용 마진을 임의로 현실값처럼 정하지 않았고, 예시 숫자는 오직 산식의 단위시험을 위한 가상값으로 명시했다.

최종적으로 긴급 외부 운송은 **정지/지각 회피의 기대 가치와 자가차량의 재배치 가치가 수락·실행 위험을 포함한 실제 추가 지출보다 큰 경우에만** 선택한다. 전용 계약은 보험성 사전 예약, 스팟은 불확실한 실행 조달로 모델링한다. 가격 데이터가 있는 시장과 거절 데이터가 있는 시장을 혼동하지 않는다. 자동차 실측이 확보될 때까지 정책은 후보이며, 보류기간에서 반증할 수 있도록 구현한다.

## 11. 최종 권고 → 근거 출처 대응표

| 우리 경우의 권고 | 이를 지지하는 출처 URL |
|---|---|
| 자가·전용 예약·비보장 계약·스팟을 구분하고 수락 이벤트를 따로 둔다 | https://doi.org/10.1111/jbl.12333 ; https://doi.org/10.1287/trsc.2016.0677 |
| 견적 유효기간, 요청·응답·취소·백업·실제 납품을 기록하고 견적만으로 트럭을 만들지 않는다 | https://help.uber.com/en/freight/shipper/article/spos%25C3%25B3b-obliczania-cen?nodeId=b029006c-77ff-470c-9b35-049eb63171bc ; https://help.uber.com/en/freight/shipper/article/using-uber-freight%E2%80%99s-shipper-platform?nodeId=9121b6ef-79e8-4340-b3e4-0b6bbaa213c5 ; https://doi.org/10.1016/j.tra.2016.10.001 |
| 두 단계 예약/실행 비용과 수락·취소 기대값으로 구매 상한을 정한다 | https://doi.org/10.1111/jbl.12333 ; https://doi.org/10.1287/trsc.2016.0677 ; https://hdl.handle.net/1721.1/141351 |
| 자동차 premium freight의 승인, 귀책 및 추적 조건을 별도 설정한다 | https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://www.kirchhoff-automotive.com/uploads/tx_sbdownloader/KA_SUPPLIER_Logistics_Manual__V_1.1_2016.pdf |
| USDA 주별 운임 범위/수급은 충격 재생에 사용하고 실제 자동차 단가·거절률로 이식하지 않는다 | https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets ; https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr ; https://www.ams.usda.gov/sites/default/files/media/RTQ4thquarter2017.pdf |
| ATRI의 연료·차량·기사·마모 비용항목을 참고하되 고정비의 가짜 절감을 금지한다 | https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ ; https://docs.publicnow.com/viewDoc?filename=139931%5CEXT%5CA6BBB2343EF3F9D36F53D010823AE882077CF1F5_1D87E5DC3DE2D76082CC0D18FEB69F12A11F3C7D.PDF |
| 시장 주차를 봉인하고 동일 시드로 보류 시험한다. 거절·취소를 포함해 실현된 장부와 OTIF로 판정한다 | https://otexts.com/fpp3/tscv.html ; https://www.informs-sim.org/wsc23papers/124.pdf ; https://doi.org/10.1287/trsc.2016.0677 |
| 보장 없는 스팟을 무조건 성공시키는 팔과 미실현 절감 의존 정책은 기각한다 | https://doi.org/10.1287/trsc.2016.0677 ; https://doi.org/10.1016/j.tra.2016.10.001 ; https://www.informs-sim.org/wsc23papers/124.pdf |
