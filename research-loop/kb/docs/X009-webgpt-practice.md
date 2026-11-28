---
id: X009-webgpt-practice
question_id: X009
domain: dispatch-loading
source: webgpt-practice
title: 응급 대응용 마지막 차량 보호
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #9 — 모든 차를 즉시 쓰는 정책보다 일부 가용성을 미래 긴급 보충에 남기는 편이 나은 조건이 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X009 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X009 실무 근거 보고서 — 마지막 호출 가능 트럭의 조건부 예약과 생산 연속성

- 조사일: 2026-11-28.
- 대상: TAKT 지역 제조 물류, 우선 EU-LEIPZIG의 29대 수요 급증 판.
- 판정: **현장 절차를 모사한 제한적 실험 채택 권고 / 상시 예약 운영 채택 보류.**
- 기존 총괄 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md (master, 읽은 blob eee54574b3baa0a63ec6901118c3f5233b68b73d). 기존 보고서는 서버 예약의 수학적 문헌, 대비도 원식, 비선점 정책, A/P/R 실험, 공개 JEMSS·Rio·NYC 데이터 등을 상세히 다룬다. 본 보고서는 이를 재작성하지 않고 **실제 EMS 운영 지침, 자동차 품질·공급망 표준, OEM/Tier 공급계약, 현장 ERP/TMS 기능, 긴급 운송 서비스 및 검증 가능한 운영 데이터**를 추가한다. 시드 문헌은 실무에 주는 제한적인 교훈을 위해서만 재인용한다.
- 조사 방식: 일반 웹 검색과 공식 문서 공개 부분, 저자 공개판, 운영기관 자료, 벤더 제품 문서, 공개 저장소의 확인. Deep Research 사용 안 함. 시뮬레이터를 실제 가동하거나 29대 원시 이벤트를 분석하지 않았다.
- 근거 표기: **[확립]** 명시된 표준·법·공식 정의 또는 특정 자료에서 확인된 사실. **[관행]** 명시된 기관의 지침 또는 운영 방식(다른 기관에도 동일하게 적용된다는 뜻 아님). **[벤더]** 판매자 사양이나 자가 보고 사례. **[제안/유도]** TAKT용 자체 수식·예제·검증 계약. **[미검증/논쟁]** 효과, 일반화, 데이터가 확인되지 않은 사항. 'not found'는 이번 조사에서 필요한 근거를 확보하지 못했다는 표시다.

## 0. 핵심 결론: 지침이 요구하는 것은 유휴율이 아니라 대응 가능성

1. 새롭게 확인한 직접적인 실무 근거는 미국 Oregon Multnomah County의 EMS 절차 50.045(2024-11-18 개정)다. 저위험 911 요청을 별도 큐에 유지하고, 필요한 고급 생명지원(ALS) 차량의 지역 커버리지가 저위험 배차 전후에 유지될 때 주 배차 큐로 복귀시킨다. 가용 자원 기준은 운영자가 정하되 카운티에 변경 전에 통보해야 한다. 정기 재확인, 재분류, 대기 종료 시한, CAD 기록의 책임도 정해져 있다. **운영 수준에서의 coverage gate**가 실제로 문서화된 예다. 그러나 정확히 마지막 한 대를 항상 남긴다거나 그 규칙의 인과적 성과가 검증되었다는 뜻은 아니다. https://multco.us/file/section_50%3A_operations/download
2. 자동차 분야에서도 IATF 16949의 비상계획 공식 해설(FAQ 29, 2022년 5월 개정)은 공급 연속성 확보를 위한 위험 분석, 대응 대안, 정기 시험과 효과 증거를 요구한다. 예비 장비·계약 서비스·안전재고 등이 대안의 예이지, 고정 차량 수가 지정된 것은 아니다. https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf
3. SAP PP/DS의 재고 커버리지 경보는 부족을 피하기 위한 조치 시간을 고려한 3단계 최소 공급일수 설정을 지원한다. VW의 VDA 기반 출하예고 및 식별 문서, HARMAN의 긴급운송 승인과 부품번호·수량 명세는 단순 예측 점수보다 감사 가능한 경보 근거가 중요하다는 방향을 제공한다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/0bad972d62de4005822fdcbce98f8748/a8323450ccbf1577e10000000a44176d.html ; https://www.vwgroup-supply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_37.html ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf
4. 실제 긴급 운송을 판매하는 DHL SameDay Sprintline은 전용 지상 차량, 주문 후 60분 이내 픽업(일부 특수화물·원격 지역 제외), 연중 서비스와 추적을 제시한다. 이는 **외부 계약 용량과 내부 예약을 비교할 실무 대안**이지 내부 트럭 한 대가 늘 유휴라는 증거가 아니다. 본 실험의 29대 고정 용량에 외부 계약을 섞지 않는다. https://www.dhl.com/kr-en/home/global-forwarding/products-and-solutions/air-freight/dhl-sameday.html
5. 결론적으로 마지막 차량을 남길 수 있는 연구 가설은 실무적으로 정당화된다. 하지만 그 차량으로 실제 재료가 제때 사용 가능 상태에 도달하는지, 지연된 상류 투어가 다른 라인을 멈추게 하지 않는지, 기존 총비용과 정시율 계약을 지키는지가 증명되어야 한다. 마지막 1대의 최적 예약 임계치, 실제 자동차 공장의 고정 예약 SOP, 29대 A/P/R 성능은 **not found**. 기존 내부 실험 계약: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

## 1. 내부 판의 경계와 자료 해석

| 고정할 요소 | 이번 보고서의 사용 | 근거 |
|---|---|---|
| 29대, 30초/틱, 24,780틱 | 우선 실험 조건. 12,390분, 약 8.604일. 트럭-틱 분모 718,620(29×24,780); 전 기간 차량-시간 5,988.5 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 장부 | 정지 비용(수요가 있으나 자재 부족으로 배치 시작 못 한 틱), 작지 종결 시 지각 비용, 운임·차량·재고 등 현재 장부 유지 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 이전 복귀 실험 | 29대 15짝에서 정시율 +3.06%p, 총비용 +3.27%이며 비용 구간이 0을 포함했다. 별도의 복귀 정책 결과이므로 예약 효과 추정에 대입 금지 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
| 복귀·법규 | 기존 강제 복귀 정책과 운전·휴게 규칙을 모든 팔에 유지. 자동차 화물에 EMS 특례 적용 금지 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 원시 계측 | 첨부 00-PROJECT-BRIEF.md와 기존 총괄 파일의 내부 요약은 잠정 프로젝트 자료. 실제 이벤트 배열, 예약 효과 실측, 판정 계약 수치, 품목별 경보 설정: not found | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md |

[제안] EMS는 응급환자에게 제공하는 서비스를 연구하지만 TAKT는 재료의 물리 이동과 생산연속성이 목표다. 대응을 도덕적/의학적 가치의 환산으로 다루지 않고, 기존 제조 장부와 사전에 합의한 생산보호 기준으로 한정한다. 현재 장부의 종단 미완료 지각 누락 문제는 진단 항목으로 표시하되 이번 시험 중 본 장부를 바꾸지 않는다.

## 2. 실제 EMS 표준과 배차 지침

### 2.1 표준, 운영 지침, 수치의 지위

| 기관·발행연도·문서 | 실제 확인된 내용 | 제조로 옮길 것 / 옮기지 않을 것 | 원문 |
|---|---|---|---|
| ASTM International, F1258-95(2014 재승인판 공개 설명; 2022 재승인판 활성 표시), Standard Practice for Emergency Medical Dispatch | 표준화한 질문, 긴급도 분류, 자원 조정 및 적절한 대응을 위한 관리·감독 | 제조의 경보 분류표, 조치 권한, 적합 자원 확인에 대응. 환자 프로토콜 및 시간 수치 복제 금지 | https://store.astm.org/f1258-95r14.html ; https://store.astm.org/f1258-95.html |
| ASTM International, F1560-00(2022), Standard Practice for Emergency Medical Dispatch Management | 배차 프로토콜만으로 충분하지 않고 QA/QI를 통한 성과 평가·관리 필요 | 정책 버전, 이탈 사유, 실패 검토, 재시험. 마지막 차량 수나 보류시간 규정은 not found | https://store.astm.org/f1560-00r22.html |
| San Joaquin County EMS Agency, 2023-07-01, Policy 3202, Medical Priority Dispatch System Use and Assignments | ASTM 배차 표준을 명시적으로 참고하며, surge 절차·품질개선·승인·재분류·재배정 절차를 문서화 | 실제 운영기관이 표준을 SOP로 연결하는 근거. 트럭 도중 선점은 현행 엔진 허용 여부 별도 | https://www.sjgov.org/docs/default-source/emergency-medical-services-documents/policies/section-3000-communications/3202---mpds-use-and-assignments---final-july-1-2023.pdf |
| NHS England, Ambulance Response Programme(2017), AmbSYS 사양(2026-01-30) | 4개 호출군과 응답시간 지표, 조건부 재분류 및 임상검증 절차 | 긴급도별 평균과 꼬리 성과, 시작/완료 기준의 분리. 분 단위 의료 기준은 제조 SLA로 복제 금지 | https://www.england.nhs.uk/urgent-emergency-care/improving-ambulance-services/arp/ ; https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/01/20260130-AmbSYS-specification.pdf |
| Multnomah County EMS, 2024-11-18, Operations §50.045 | 저위험 호출에 대한 별도 큐, 운영자 가용성 기준, 지역 ALS 커버리지 보전, 재접촉 및 보류 상한 | 직접적인 dispatch gate 운영 선례. 마지막 1대의 고정값 및 효과량은 not found | https://multco.us/file/section_50%3A_operations/download |

ASTM 전문은 유료 접근 범위가 있어 공개 페이지와 적용 기관의 명시적 인용까지만 확인했다. F1258 최신 전문 조항별 수치: not found. IEC·SEMI·SAE·VDI 등에서 자동차 원자재 긴급 운송의 마지막 차량 1대 예약을 의무화한 직접 조항: not found. 안전·운송·품질 표준의 목적과 이 정책의 효과 증거를 혼동하지 않는다.

### 2.2 가장 직접적인 운영 사례: Multnomah County

[관행] 공식 문서 §50.045 A–C는 저위험 호출을 AMR(American Medical Response)이 담당하는 별도 CAD 큐에서 관리하고, 기준을 충족할 때 BOEC(Bureau of Emergency Communications)의 배차 큐로 되돌리는 구조다. 명시된 가용성 기준은 911 대응 용량과 저위험 요청 처리를 함께 고려해야 한다. 기준의 정확한 차량 대수는 공개 SOP 본문에 없다. 출처(50.045 pp.1–2): https://multco.us/file/section_50%3A_operations/download

| 문서에서 확인한 절차 | 수치 또는 조건 | TAKT에서 필요한 독립 시험 |
|---|---|---|
| 초기 저위험 큐 담당 | AMR paramedic 상시 24시간/7일 | 보류된 투어는 담당 주체와 재평가 이벤트가 반드시 존재 |
| 첫 재접촉과 반복 | 최초 5분 이내, 이후 15분 간격 | 이벤트 기반 재고·ETA 재조회; 의료 시간값은 사용하지 않음 |
| 확인 불가 예외 | 30분 이내 연락이 안 되면 주 배차 큐 복귀 | 신뢰할 수 없는 신호를 안전한 저위험으로 간주하지 말고 보류 해제/경보 |
| 저위험 큐 체류 | 최장 12시간 | 유한 보류 종료. 12시간을 제조의 보류 허용치로 전용하지 않음 |
| 악화 확인 | 재분류, 상향된 호출을 주 배차 큐로 | 실제 자재 부족이나 여유 감소 시 즉시 승격 |
| 저위험 배차 허용 | 배차 전후 해당 지역 ALS 커버리지 보전 | 단순 차량 숫자가 아니라 출발과 방문 후 실효 커버리지 확인 |
| 주 큐 복귀 이후 | 예상 밖 가용성 저하만으로 다시 별도 큐에 넣지 않음 | 같은 저위험 투어를 반복 예약하여 기아시키는 행위를 막는 일회성 해제 토큰 |
| 변경 통제 | AMR가 가용성 기준을 설정하고 변경 전 MCEMS 통보, 조치 논리를 CAD에 기록 | 기준 버전·승인자·판정 이유를 명시, 확인 시드에서 동적으로 기준 변경 금지 |

위 표의 시간 및 조직은 모두 §50.045의 특정 SOP 값이다. https://multco.us/file/section_50%3A_operations/download

[미검증] 실제로 이 지역에 마지막 한 대가 남았을 때의 호출 배차 확률, 정책 시행 전후 저위험 평균 대기 증가량, 고위험 지각률 변화, 동일 용량 무예약과의 통제 비교, 최적 예약 수, 자원 기준 원문: not found. 이 지침은 '조건부 보류가 현장에서 허용되고 관리될 수 있음'을 보여 주며 'TAKT에서 비용을 줄임'을 증명하지 않는다.

### 2.3 영국 NHS: 명목 응답기준과 의도적 지연의 안전장치

[확립/관행] NHS England AmbSYS 2026-01-30 §1은 평균과 90분위 기준을 함께 사용한다. 아래 표는 영국 특정 표준이며, 계약연도별 임시 운영 목표 또는 실적과 구별해야 한다. 예를 들어 2023/24 계약의 C2 평균은 30분으로 따로 설정되었다. https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/01/20260130-AmbSYS-specification.pdf ; https://www.england.nhs.uk/wp-content/uploads/2023/04/03-nhs-standard-contract-fl-scs-2324.pdf

| 호출군 | 정의(ARP) | 명목 평균 [분] | 명목 P90 [분] | 제조에서의 참고 |
|---|---|---:|---:|---|
| C1 | 생명 위협 | 7 | 15 | 가장 긴급한 요청의 시간 상한과 평균 모두 |
| C2 | 응급 | 18 | 40 | 중간 등급의 별도 서비스 수준 |
| C3 | 긴급 | 표준 없음; 별도 목표 60 | 120 | 평균·꼬리·최장 체류를 함께 관찰 |
| C4 | 덜 긴급 | not found(§1 명목 평균 기준) | 180 | 저위험도 무기한 대기 불가 |

호출군 정의: https://www.england.nhs.uk/urgent-emergency-care/improving-ambulance-services/arp/ ; 기준: https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/01/20260130-AmbSYS-specification.pdf

[관행] AmbSYS §2.9–2.15는 적격 C2 요청의 임상검증을 위한 dispatch protection을 명시한다. 통상 상황에서는 분류 후 최대 5분 동안 임상 검토를 위해 보호할 수 있고, 임상 큐로 이관되면 추가 10분 후 원래 우선순위 위치로 자동 복귀하는 절차와 거버넌스에 따른 재검토가 있다. 극심한 압박 상황의 허용 상한은 각각 10분·30분이다. C1은 해당 사전 임상검증 대상으로 지정하지 않는다. 이는 임상적 적합성 확인을 위한 대기이며, 마지막 차량 예약 자체와 동일하지 않다. §2.16–2.19는 새 정보에 따른 재분류 및 적절한 대체 운송으로 응급차를 보전하는 목적을 설명한다. https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/01/20260130-AmbSYS-specification.pdf

[제안] 제조의 '보류'도 다음 네 요소가 없으면 허용하지 않는다: (i) 사전 승인된 대상 클래스; (ii) 현재 정보에 대한 판정 근거; (iii) 유한 시간과 자동 해제; (iv) 저위험 요청이 실제 피해를 겪기 시작하면 승격·즉시 재평가. 시한에 도달해도 계속 대기하는 단순 반복 if 문은 금지한다.

### 2.4 재배정과 비선점의 차이

San Joaquin County EMS Policy 3202 §IV의 재배정 항목은 더 높은 긴급도 요청에 차량을 돌리는 것과 낮은 긴급도 환자의 위험을 함께 고려하는 절차를 제공한다. 이는 이미 이동 중인 차량의 재배정에 대한 운영 근거다. 반면 TAKT의 기준판은 복귀 레버와 현행 운행·하역 약속을 고정한다. 실험 R에서 진행 중 투어 취소, 선점, 트레일러 버리기, 복귀 중 경로 전환을 새로 허용하면 예약의 효과와 섞이므로 금지한다. EMS처럼 안전한 중간 재배정이 가능할 경우만 별도 팔로 만든다. https://www.sjgov.org/docs/default-source/emergency-medical-services-documents/policies/section-3000-communications/3202---mpds-use-and-assignments---final-july-1-2023.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md

## 3. 자동차 공급망 실무: 무엇을 기준으로 긴급도를 판정하는가

### 3.1 생산연속성 표준과 계약 기준

| 공식 주체·연도·문서 | 확인된 요구/기능 | 근거의 한계 및 TAKT 해석 | URL |
|---|---|---|---|
| ISO, ISO 22301:2019(2024 Amendment 1), Business continuity management systems | 중단 대비, 대응, 회복을 위한 관리체계 | 특정 트럭 예약 알고리즘이 아니다. 2026 개정 초안은 발행 표준과 구별 | https://www.iso.org/standard/75106.html ; https://committee.iso.org/standard/88412.html ; https://www.iso.org/standard/93606.html |
| ISO, ISO 31000:2018 | 조직 위험의 식별·평가·처리·모니터링에 관한 지침 | 위험량/발생 가능성·대안 비교를 요구하는 방향. 인증이나 트럭 대수 기준으로 해석 금지 | https://www.iso.org/standard/31000 |
| IATF, IATF 16949:2016 FAQ 29, 2022-05 개정 및 SI 3 | 공급 연속성 위험과 비상계획, 정기 시험 및 검증, 고객별 요구의 고려. 예비 장비·계약 서비스·안전재고가 대안 | 차량 예약은 대안 중 하나. 동일 수요·용량의 결과 증거가 필요 | https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2017/01/IATF-16949-Sanctioned-Interpretations-1-9-SIs_Final.pdf |
| AIAG/Odette, Global MMOG/LE V6 Introduction, 2023-03 | 자동차 공급망의 위험·계획·회복력·부족 및 위기관리, 하위 공급업체까지 관리 | 공개 안내 문서 범위; 세부 감사 체크리스트 전문 및 마지막 차 임계치 not found | https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| IVECO Group, Customer Specific Requirements, 2022-05-09, §16 | 원자재·부품 등 공급 중단의 신속 통보. 갑작스러운 중단은 늦어도 6시간, 예상 가능한 사건은 안전재고를 고려해 사전 대응 가능한 시점에 전달 | 특정 고객 요구·해당 판본. 통보 제한은 출발/배송 SLA가 아니다. 현행 최신 계약판 적용 여부 not found | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/06/IVECO_GROUP_CSR_09052022.pdf |
| Ford, Customer-Specific Requirements, 2021-12, §6.1.2.3 | 생산 중단 뒤 24시간 이내 지정 수신자 통보 및 공급 유지 조치 | 판본 당시의 고객별 요구. 24시간 동안 트럭을 기다려도 된다는 뜻 아님 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2021/12/Ford-IATF-CSR-6_Dec_2021.pdf |

[제안] 긴급 예약의 승인 기준은 (a) 공급중단 원인과 영향, (b) 회복 가능 시각, (c) 비상자원의 준비 여부, (d) 검증 주기, (e) 동일 자원의 다른 필요로 구성한다. 이는 위 표준의 설계 방향을 적용한 것이지 표준에서 직접 주어진 수식은 아니다.

[벤더/주의] AIAG 소개는 MMOG/LE 적용 공급사의 최대 재고 감소 60%, premium freight 비용 감소 85%, 불용재고 감소 80%를 소개한다. 표본과 분모, 독립 대조군, 적용 조치별 효과를 공개 설명에서 확인하지 못했다. 이는 예약 효과 또는 기대 절감률로 사용할 수 없다. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

### 3.2 부품 부족 에스컬레이션과 프리미엄 운송

| 사례(기관/연도/문서) | 운영 숫자 또는 구체 동작 | TAKT에 추가할 기록 | URL |
|---|---|---|---|
| IDEAL Automotive, Matthias Ondra, Logistics guideline v3.1, 2017-07-03, §1 | 작업일 08–16시 담당 연락, 긴급 시 24시간 연락 창구, imminent bottleneck 등 urgent 요청에 늦어도 1시간 내 피드백, 예상 부족/수량·일정 불일치 즉시 통보 | 경보 공개시각, 최초 확인, 대응계획 갱신, 예상 부족 시각, 불확실성 | https://www.ideal-automotive.com/wp-content/uploads/2019/03/Logistikleitfaden_V3-1_EN.pdf |
| HARMAN Automotive, Global Supply Chain Operations, Supplier Logistics Manual, 2024-03, pp.15–16 | 정상 운송 방식·수준·경로 이탈은 사전 합의 및 서면/4PL 기록. 고객이 급행을 요청하는 경우 정확한 품번·수량·운송사를 명시하는 절차 | 응급 ID, 부족 수량, 운송 승인, 사유·책임·추적. 이미 예약된 저위험 화물의 권리 보존 | https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf |
| KIRCHHOFF Automotive, Supplier Logistics Manual v1.1, 2016, §8 | 납기·수량 성과 월별 추적, 생산 중단 위험의 특송 사용, 최소 월 단위 특송 건과 원인 기록 | 예약/특송 원인 코드와 비용 및 생산 영향. 특송 건수만으로 성공 판정 금지 | https://www.kirchhoff-automotive.com/uploads/tx_sbdownloader/KA_SUPPLIER_Logistics_Manual__V_1.1_2016.pdf |
| Kongsberg Automotive Group, Supplier Logistics Manual, 2020-01, §§12–13 | 생산 교란과 고객 생산 영향에 따른 공급업체 에스컬레이션, 공급연속성을 위한 비상계획, 외부 지원 가능성 | 상류와 조립 보호를 분리 기록. 반복 문제의 원인 추적 | https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf |
| Plastic Omnium Lighting, Supplier Logistics Manual rev.04, 2023-10-24, §8 | 정상 운송 불가 시 특송, 발생 원인별 책임·비용·사전 승인·공급업체 평가 | 총비용과 비용 귀속은 별개. 비용 전가를 판 비용 절감으로 표시 금지 | https://www.plasticomnium.com/wp-content/uploads/2023/10/plastic-omnium-lsm-scm-420-supplier-logistics-manual-20231024_v04.pdf |

[관행] 위 문서들은 자동차 분야가 긴급 운송을 별도 예외 프로세스로 다룬다는 증거다. 다만 내부 전용 트럭을 매번 유휴로 남겨 둔다는 증거는 없다. 최신 BMW Leipzig/Regensburg, Škoda, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 정확한 안전재고 경보값, 전용 대기 차량 수, 호출 시간별 발생률, 차량별 시간비용 실측: not found.

### 3.3 벤더 수치: 재고 경보의 '대응 시간'을 구현

SAP Supply Chain Management/PP/DS의 Minimum Days' Supply 공개 설명에서는 최대 세 최소값을 달력일로 설정하여 부족 경보의 우선순위를 구별한다. 가장 낮은 공급일수는 부족을 피할 조치 시간이 남아 있도록 정한다. SAP Calculation of Days' Supply는 재고와 입고가 수요를 충당하는 기간을 계산하며 입고 종류와 조기/지연 반영 여부도 설정할 수 있다. 별도 공급부족 모니터는 요청수량/일정 대비 공급업체 확인 및 ASN이 충분한지 구분한다. 이는 경보 기준의 현실적 참조이며 TAKT가 SAP 수식을 그대로 구현해야 한다는 의미는 아니다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/0bad972d62de4005822fdcbce98f8748/a8323450ccbf1577e10000000a44176d.html ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/97484d507008937de10000000a44176d.html ; https://help.sap.com/saphelp_SCM700_ehp01/helpdata/en/47/be9f4df6433020e10000000a42189d/content.htm?no_cache=true

[제안/유도] 다음은 공급일수 개념을 판의 배치·재고 단위로 구현하는 최소 근사다. p 공장, k 품목, t 현재 틱, u≥t 미래 틱, I_pk(t) 사용가능 재고 [품목단위], D_pk(t,u) 그 구간의 공개된 생산요구에 따른 누적 필요량 [품목단위], A_pk(t,u) 품질 해제·하역 후 사용 가능하다고 현재 확인된 누적 입고 [품목단위]. 정책에 따라 실제 소비가 멈추어 D가 줄어드는 것을 예측 수요로 사용하지 않는다.

$$
B_{pk}(u\mid t)=I_{pk}(t)+A_{pk}(t,u)-D_{pk}(t,u).
$$

B가 음수가 되는 최초 요구 배치 시각을 h로 정의하되, 같은 틱의 입고/배치 순서는 현행 엔진과 일치시킨다. 다품목 BOM 배치 j에 대해 모든 필수 품목의 요구량을 충족해야 하므로, 필수품 중 하나라도 부족한 최초 배치 시각을 h_j(t) [절대 틱]로 한다. 동일 재고의 이중 배분 방지. 예측창 내에 요구가 없으면 h=+∞, 데이터 미확인이면 unknown(∞와 다름). 실제 스케줄러를 사용할 수 있는 경우 이 단순 근사를 생산 엔진보다 우선하지 않는다.

$$
TTH_j=\max(0,h_j-t),\quad S_j=TTH_j-L_j-b_j .
$$

TTH [틱] = 피해 시작까지 시간, L_j [틱] = 지금부터 실제 수거·도크·주행·하역·검수까지 필요한 안전한 추정시간, b_j [틱] = 사전 보정 불확실성 버퍼, S_j [틱] = 남은 행동여유. TTH의 시간당 단위 변환은 120틱/시간, 달력일 변환은 2,880틱/일. 이미 피해 중이면 TTH=0으로 두되 구제 가능한 생산손실은 별도로 평가한다. L의 분위수, b, 대응 후 회복 시각의 실측 보정값: not found. 3단계 설정 개념 참고: 위 SAP 공개 설명 및 내부 BOM 규칙 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

| 운영 등급(제안) | 감사 가능한 판정 | 예약과 배차 동작 |
|---|---|---|
| 적색/실제 피해 | 현재 수요 배치가 결품으로 막힘 또는 관측된 하류 연쇄 정지 | 대응 가능한 긴급계획을 즉시 경쟁; 예약은 차를 놀려두라는 명령이 아님 |
| 주황/임박 중대 피해 | S≤0 또는 사전 위험경계 이하이며 공급중단 결과가 사전 정한 중대 조건 충족 | 이미 공개된 요청이면 긴급 우선; 아직 발생하지 않은 요청의 공개 전조는 미래 위험 후보 |
| 황색/시간 민감 | 양의 S이나 짧은 지연 후 위험 경계 진입 가능 | 갱신 시마다 재분류, 누적 대기 한도 |
| 녹색/일반 | 유한 보류 종료까지 품목·수량·BOM·다른 공장에 대한 안전한 여유가 입증됨 | 마지막 조합에 대해서만 선택적으로 보류 가능 |
| 불명/불가능 | 관측 근거 부족, 자재·차량·운전자·도크 제약 등 | 안전한 녹색으로 간주 금지; 사유 기록, 기존 합법 배차/계획자 검토 |

분류 자체는 신규 제안이다. SAP의 세 임계치와 NHS의 네 클래스는 실무 구조를 제공할 뿐, 같은 등급 수나 절대 시간이 최적이라는 증거가 아니다.

### 3.4 관측 신호의 출처: EDI와 현장 사건

Volkswagen Group의 공개 LSP/EDI 페이지는 VDA 4987 Despatch Advice, VDA 4939 운송문서, VDA 4994 Global Transport Label의 연결 안내와 구현 문서를 제공한다. 2022-07-01부터 지정 문서/라벨 버전을 요구하며, 공개 페이지에 VW용 VDA 4987 구현 사양의 2025-03-31 버전(VDA 3.0, VW 4.0)이 표시된다. https://www.vwgroup-supply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_37.html

[제안] TAKT에 실제 존재하는 입력만 매핑한다. EDI를 새로 구현할 필요는 없으나 이벤트의 의미와 관측시간을 분리한다.

| 신호/상태 | 관측 허용 조건 | 허용되지 않는 추론 |
|---|---|---|
| 생산요청/콜오프 | 발행시각 ≤ 현재 틱, 변경 이력 고정 | 미래 작지 리스트 전부 조회 |
| 공급업체 수량·날짜 확인 | 확인 메시지 수신 | 확인 수량을 즉시 사용가능 재고로 합산 |
| ASN/운송문서 | 출하예고 시각과 수량, 식별 ID | ASN을 실제 출하·하역·검수 완료라고 간주 |
| 출발/도착/도크 입장 | 실제 이벤트 발생 시 | 차량 도착을 물품 사용 가능으로 등치 |
| 재고/검수해제/BOM | 현재 관측값과 알려진 배치 요구 | 숨은 미래 고장·난수·정답 수요를 이용 |
| 부족 경보/지연 통지 | 발행자·이유·예상 영향·관측시각 | 신호 자체를 확정 미래 응급사건으로 취급 |

전조가 있어도 실제 사건이 발생하지 않을 수 있다. 예측과 외생 요청열은 분리한다. 신호 스키마의 실제 TAKT 구현 위치 및 각 신호의 관측 누락률: not found. 원칙의 실무 근거: https://help.sap.com/saphelp_SCM700_ehp01/helpdata/en/47/be9f4df6433020e10000000a42189d/content.htm?no_cache=true ; https://www.ideal-automotive.com/wp-content/uploads/2019/03/Logistikleitfaden_V3-1_EN.pdf ; VW 위 문서.

## 4. 호출 가능성: 트랙터·트레일러·화물을 서로 독립적으로 계측

### 4.1 TMS 벤더의 자원 구분

SAP TM 9.6 FPS02 Planning with Trailers는 트랙터와 수동 차량 자원인 트레일러를 구분하고, freight order, trailer unit, freight unit에 걸친 창고 실행 결과를 연결한다. 창고 단계 전에 트레일러 결합이 필요하다. SAP S/4HANA TM 2025 FPS01의 Combination Resources는 고정 결합 자원을 설명하고 유동적으로 바꿀 수 있는 차량 조합과 구별한다. https://help.sap.com/docs/PRODUCT_ID/54cf405c9d9e4c96bf091967ea29d6a7/9a06ed54a8209d03e10000000a44176d.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/7f5549480717417695a507434980c980.html?locale=en-US

Oracle Transportation Management 26C의 Multistop 설정은 방문 순서 생성 중 장비 용량 검사를 할 수 있으며 해당 옵션 기본값은 false로 문서화되어 있다. 운송사 용량 고려도 별도 설정이다. 장비 참조 단위(ERU)를 설정하는 문서는 중량/부피와 별개의 취급 단위 한계를 표현한다. 이는 최종 안전 검사 및 적용 설정을 명시적으로 검증해야 한다는 근거다. 옵션 off가 모든 후속 검사도 없음을 뜻하지 않으며, 공개 제품 문서가 TAKT 구현의 정확성을 증명하지 않는다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/logic_configuration_multistop.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/power_data/25_general/equipment_reference_units.htm

[제안] 상태별 기여를 다음처럼 구분하고 한 자원을 공유하는 조합은 동시에 가용하다고 세지 않는다.

| 자원 | 필수 상태/식별 | 없는 경우의 효과 |
|---|---|---|
| 트랙터 a | 고유 ID, 위치, 가동/고장, 결합 가능, 운행 가능 | 차체·동력 없음 |
| 트레일러 b | 고유 ID, 현재 위치·결합, 공간·허용하중·화물 호환, 현재 적재 | 트랙터는 있어도 목표 화물 운송 불가 |
| 운전자 d | 근무·휴게·잔여 운전·운행 자격, 실제 탑승/결합 준비 | 유휴 차체를 호출 가능으로 세지 않음 |
| 화물 f | 품목·취급단위·수량, 출고 가능, 선행 수거/인도, 기존 예약 | 빈 차량만 있고 원자재가 없으면 실효 대응 0 |
| 정차 m | 도크 창, 도착·서비스·출발, 방문 전/후 하중 및 다음 방문 | 도착 시 feasible이 출발 뒤에도 feasible임을 보장하지 않음 |

$$
F_j(s)=\max\sum_{v\in\mathcal V_j(s)}x_v,\quad
x_v\in\{0,1\},\quad \sum_{v:\,r\in v}x_v\le1\quad(\forall r\in\{a,b,d\}).
$$

j는 대상 응급 요청군, s는 상태, v=(a,b,d,화물상태,가능경로) 후보 조합, r은 개별 물리 자원 ID. F_j 단위는 동시 운송 가능한 독립 조합 수. 요청들이 같은 화물 재고나 같은 도크 창을 경쟁하면 추가 공유 제약을 적용한다. F=1인 조합이 특정 품목에는 유일하지만 다른 품목에는 0일 수 있다. 고정 차량번호 29번을 예약하는 규칙과 다르다. 근거 방향: SAP TM 자원 모델, Oracle TMS 용량 문서(위 URL).

### 4.2 방문별 물리 재검증 — 덜 실은 차가 반드시 더 안전한 것은 아니다

[확립] 영국 DVSA, Securing loads on HGVs and goods vehicles(2023-07-20 발행, 2024-12-09 갱신), §2는 여행 중 일부 적재/하차가 있는 경우 축중량·총중량·고정 및 안정성을 다시 고려하도록 안내한다. 총중량이 줄어도 개별 축 하중 한계를 위반할 수 있는 diminishing load effect를 명시한다. EU Directive 2014/47/EU Annex III는 일반 화물 고정에 전방 0.8배, 측방과 후방 각각 0.5배 화물 중량에 해당하는 힘을 견디고 전도 방지, 축중량 배분을 고려하도록 규정한다. EC의 2014 European best practices guidelines도 적재 및 하역 책임자의 실무 참고다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02014L0047-20220927 ; https://op.europa.eu/en/publication-detail/-/publication/30c7c1dc-f26e-44af-bd4c-2434b43edd7e/language-en

[제안/유도] 총량 검사는 아래의 필요조건이다. 방문 m 직후 품목 k 적재량 q_km, 수거 P_km, 인도 D_km 모두 품목단위, 개당 중량 w_k [kg/단위], 부피 v_k [m³/단위], 최대 적재 W_b [kg], V_b [m³].

$$
q_{km}=q_{k,m-1}+P_{km}-D_{km}\ge0,\qquad
\sum_k w_kq_{km}\le W_b,\quad\sum_k v_kq_{km}\le V_b .
$$

차체를 단순 2지지점으로 이상화한 정적 시험에서는 좌표 x=0을 앞 지지점, x=L을 뒤 지지점으로 두고, 화물 i 질량 m_i [kg], 질량중심 좌표 x_i [m], 빈 차체 질량 m_0 및 질량중심 x_0 [m], 지지점 거리 L [m]로 놓는다.

$$
R_{\rm rear}/g=(m_0x_0+\sum_i m_ix_i)/L,\quad
R_{\rm front}/g=m_0+\sum_i m_i-R_{\rm rear}/g .
$$

R [N]은 지지반력, g [m/s²], R/g [kg]은 질량 환산 지지부하. 세미트레일러는 kingpin과 트레일러 축군의 반력을 구한 뒤 트랙터 자체 축하중 모델에 kingpin 반력을 전달해야 한다. 단순식은 평탄 정지상태의 수평 평형 가정에 한정한다. 다축 동하중, 서스펜션, 경사·제동, 실제 적재 고정·장비 제조사 하중 한계 및 법규의 대체물이 아니다. 실제 TAKT에 축하중 모델이 없으면 아래 케이스는 모델 미지원으로 표시하고 별도 대안을 시험한다. 출처는 위 DVSA/EU 규정이며 정적 평형식 자체는 여기서 유도한 시험식이다.

**신규 수작업 반례(실측·법정 축중량 아님).** 길이 L=6m, 빈 차체 4,000kg 중심 x0=3m, 화물 A 2,000kg x=-1m(앞쪽 돌출 허용 구조를 가정), 화물 B 4,000kg x=5m. 출발 rear=5,000kg, front=5,000kg. 방문1에서 A만 내리면 rear=(12,000+20,000)/6=5,333.33kg, front=2,666.67kg. 총질량은 10,000→8,000kg로 감소하지만 rear는 333.33kg 증가한다. 시험상의 rear 상한을 5,200kg로 두면 출발 가능·방문1 뒤 불가. 이 숫자는 법정값도 벤더 장비 사양도 아니며 diminishing load 개념을 재현하기 위해 고안했다. 출발과 모든 방문 이후의 실제 안전검사 필요성을 보여 준다.

화물 고정의 방향별 설계 요구힘은 Annex III의 계수를 적용할 때 F_req=κ m g [N], κ=(0.8,0.5,0.5), m [kg]. 힘의 총합만으로 각 고정장치·마찰·전도·접근성의 충족을 보장하지 않으므로 현행 판의 모형 수준을 명시한다. EU Annex III는 EN 12195 계열 등 관련 고정 기준을 열거한다. 표준별 상세 시험계수의 유료 전문: not found. 실제 제조 트레일러의 axle limits·킹핀 위치·허용 적재 창: not found. https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02014L0047-20220927

### 4.3 시간 적합성 및 법규

방문 m에서 a_m 도착틱, o_m 서비스 시작 가능틱, \sigma_m 서비스 시간 [틱], e_m 완료틱, \ell_{m,m+1} 이동틱, c_m 서비스 완료 허용 상한(현행 시간창의 의미에 맞게 적용).

$$
e_m\ge \max(a_m,o_m)+\sigma_m,\quad e_m\le c_m,\quad a_{m+1}\ge e_m+\ell_{m,m+1}.
$$

수거 선행, 예약 재고, 실물 확인, 운전자 휴게 및 기존 법 검사, 다음 방문 접근성을 매 방문 후 다시 적용한다. 식은 자체 검산 조건이며 현행 시간창이 도착 상한이면 e 대신 a에 적용한다. EU Regulation (EC) No 561/2006 및 EC 공식 설명의 일반규칙은 연속 운전 4.5시간 후 45분 휴게, 통상 일일 운전 9시간, 일반 일일 휴식 11시간에 대한 기준을 포함하고 예외·연장·분할·주간 제약도 있다. 내부 540/90/1080/1320틱과 대응하지만 실제 법 준수는 이 네 수치만으로 입증되지 않는다. EMS 임무에 적용될 수 있는 예외를 화물차에 자동 이식하지 않는다. 예약 대기와 법적 휴게도 동일하지 않다. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

## 5. 대비도 손실을 재료 공급의 감사 가능한 운영 지표로 바꾸기

### 5.1 공간 커버리지와 재료 커버리지를 따로 표시

[제안] j는 사전에 정의된 지역×재료 부족 시나리오 유형, \omega는 현재 정보로 생성한 가능한 미래, d_j는 피해 회피에 필요한 사용가능 입고 마감틱, t_j^r는 시나리오 안에서 요청이 공개되는 틱. s_a(\omega)는 행동 a∈{dispatch,hold} 이후 상태. 현재 알려진 정보는 \mathcal F_t. 미래에 실제 발생할 사건의 정답은 알 수 없다.

$$
G_j(a,\omega)={\bf1}\{\exists v:\text{적법한 호출 가능 조합이 지정 장소에 }d_j\text{까지 접근}\},
$$

$$
M_j(a,\omega)={\bf1}\{\exists v,r:\text{출고 가능 수량, 방문별 적재/시간창, 도크, BOM 요구를 충족하며 }d_j\text{까지 사용 가능}\}.
$$

M의 가능 경로에는 G의 접근 조건을 포함하므로 일관된 시나리오라면 M≤G. G=1, M=0의 예: 공장 옆 트랙터가 비어 있지만 공급처에 원자재가 아직 생산되지 않았거나, 필요한 트레일러가 없거나, 하역 지연이 마감을 넘긴다. 물리 입고만 있더라도 다른 BOM 품목이 부족하면 실제 생산보호는 별도의 B 지표에서 0일 수 있다. M에서 BOM 충족을 엄격히 요구할 경우 B와 의미가 일부 겹치므로 구현에서 품목 입고 충족 M_item과 배치 충족 M_batch를 병기한다. 이 구분은 기존 총괄의 공간/재료 구분을 현장 자원과 EDI 사건으로 구체화한 것이다. 근거: https://multco.us/file/section_50%3A_operations/download ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/97484d507008937de10000000a44176d.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

미래 j의 발생 지시자 Y_j, 조건부 확률 q_j=P(Y_j=1|\mathcal F_t), 피해 가중치 w_j [기존 장부 비용단위 G], 분모 Z=\sum_j q_j w_j [G]. Z>0일 때 사전 예측 미커버 비중:

$$
U(a)={\sum_j q_j w_j P(M_j(a)=0\mid Y_j=1,\mathcal F_t)\over Z},\qquad 0\le U(a)\le1 .
$$

$$
\Delta U=U(dispatch)-U(hold).
$$

\Delta U 양수면 보류가 미래 예상 비커버 위험을 줄인다는 뜻이다. Z=0은 현재 평가할 위험이 없음, 데이터 부족이면 unknown; 숫자 0으로 속이지 않는다. U는 가중 기대 지표로 공식 비용에 더하지 않는다. 동일 연쇄 피해가 여러 j에 들어가면 중복 비용 합산이 되므로 실제 경제 판정에는 아래 전체 장부의 공동 시나리오 차를 쓴다. 공간 버전은 M을 G로 바꾸어 따로 계산한다. q의 데이터 기반 보정값, 실측 확률분포: not found.

### 5.2 유한 임계 예약의 경제적 유도

[제안] 한 의사결정에서 마지막 조합을 현재 일반 투어에 사용하는 D와 최대 h틱 보류하는 R의 기대 비용 차를 비교한다. 예측은 알려진 위험과 가능한 미래에 한정한다. C_E(a,\omega) [G]는 현행 장부에서 고위험 경보에 귀속시킬 수 있는 부분의 손실(또는 전체 장부에서 일관되게 분리한 부분), C_L(a,\omega) [G]는 다른 요청 및 차량·재고 비용을 포함한 나머지 부분. 하나의 원장 항목은 한쪽에만 계상한다.

$$
V=E[C_E(D)-C_E(R)\mid\mathcal F_t],\quad
K=E[C_L(R)-C_L(D)\mid\mathcal F_t].
$$

$$
E[J(D)-J(R)\mid\mathcal F_t]=V-K.
$$

따라서 추가 고정 비용이나 이중 정지 벌금 없이 V-K>0이면 기대 장부상 예약의 후보가 된다. 단, 기존 판정 계약 및 양쪽 생산 보호 기준을 충족할 때만. 특정 단일 사건의 발생확률 p, 발생했을 때 회피 가능한 기대 손실 B [G], 발생/미발생 조건의 다른 요청·자원 기회비용 K_1,K_0 [G]라고 가정하면

$$
pB>pK_1+(1-p)K_0,\qquad p(B-K_1+K_0)>K_0 .
$$

B-K_1+K_0>0인 경우 p>K_0/(B-K_1+K_0). 분모가 0 이하일 때 단순 threshold를 쓰지 않고 원래 부등식을 평가한다. 예를 들어 시험용 B=100, K_1=30, K_0=10 [가상 비용단위]이면 p>0.125. 이는 설명용 임계값이지 공장 추정치가 아니다. p는 경보 공개 당시 예측값이어야 하며 나중에 실제 도착한 응급으로 1 또는 0을 설정하면 오라클이다. 현장 근거 방향: IATF 대안 시험 및 위험 평가 https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; Multnomah 커버리지 게이트 https://multco.us/file/section_50%3A_operations/download ; 수학적 원래 연구 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md

### 5.3 관리 규칙: 실무형 gate와 시간 종료

아래는 구현 의사코드(새 알고리즘 제안). 기존 투어 생성·랭킹·물리·법규를 호출하고 그 반환값을 수정하지 않는다.

    on event(t, state, observed_inputs):
        candidates = existing_feasible_tours(state)
        priority_order = same_as_P_for_R(candidates, observed_inputs)
        if known_critical_feasible_request:
            dispatch_by_priority_without_reservation()
        else if current_reservation_has_expired_or_signal_invalid_or_low_aged:
            release_original_low_tour_to_dispatch_stack_once()
        else if no_feasible_low_tour:
            ordinary_idle_not_reservation()
        else:
            low = selected_low_tour_by_same_priority_as_P
            evaluate_post_dispatch_and_hold_coverage()
            if last_eligible_independent_combo_for_risk
               and hold_preserves_material_coverage
               and observed_risk_model_is_valid
               and V_minus_K_exceeds_pre_registered_margin
               and low_is_safe_until_next_release:
                reserve_until_fixed_expiry_and_recheck()
            else:
                dispatch_low()

- 만료틱 e=t_start+min(h_max, 저위험 안전 여유, 현재 증거 유효기간). h_max는 사전에 고정한 유한 최대값이다. 저위험 요청이 실제 적색/주황이 되거나 다른 적합 차량이 풀리거나 위험 신호가 해제되면 만료 전에도 해제/재평가한다.
- expiry에 도달한 저위험 요청을 원래 우선순위 큐에 돌리고, 같은 요청에 재예약 토큰을 무한히 발급하지 않는다. 동률은 기존 정책과 동일한 결정적 tie-break.
- 명시적 시험 격자는 h_max={0,10,30,60}틱, 즉 {0,5,15,30}분으로 제안한다. 0은 P와 동치 여부 시험, 나머지는 민감도 후보일 뿐. Multnomah의 5/15분 재접촉이나 NHS의 임상 대기 수치를 최적화 값으로 전용하지 않았다. 구체 최적값: not found.
- 현재 실제 응급이 있는데 실행할 수 없는 경우에는 불가 원인을 기록하고 법 제약을 깨는 대신 대체 합법 후보를 검색한다.
- 호출 가능 차가 0인 상태, 요청 자체가 없는 자연 유휴, 적재·도크·법정 휴게를 guard 유휴로 세지 않는다.

실무적 근거: https://multco.us/file/section_50%3A_operations/download ; https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/01/20260130-AmbSYS-specification.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md

## 6. 응급 배차 성과의 상충: 현장 시험, 공공 모델, 시드 논문

### 6.1 필수 시드 3개 재확인

| 원문 | 확인 내용 | 실무적 결론과 한계 | 출처 |
|---|---|---|---|
| C. J. Jagtenberg, S. Bhulai, R. D. van der Mei, 온라인 2016/권호 2017, Health Care Management Science, Dynamic ambulance dispatching: is the closest-idle policy always optimal? | 네덜란드 사례 시뮬레이션에서 closest-idle 대비 늦은 도착 비율 상대 18% 감소, 평균 390→535초(+37%). 저자 스스로 실무 우월성의 단정을 피함 | 지각률만의 목표가 평균과 상충한다. 비율 감소는 18%p가 아니다. 특정 차량 선택 방법이지 마지막 차 예약 실험이 아니다 | https://pubmed.ncbi.nlm.nih.gov/27206518/ ; https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf ; https://doi.org/10.1007/s10729-016-9368-0 |
| A. S. Carvalho, M. E. Captivo, I. Marques, 2020, European Journal of Operational Research 283(3), 1064–1080 | 배차와 재배치를 통합해 시간 대비도 기준으로 커버리지 최적화 | 지리적 대안의 의미. 운영자 정책과 다품목 재고 제약의 이전은 미검증. 이번 직접 출판사 접근은 403, 공개 서지·초록 확인. 상세 효과표 not found | https://www.sciencedirect.com/science/article/pii/S0377221719309683 ; https://ideas.repec.org/a/eee/ejores/v283y2020i3p1064-1080.html ; https://doi.org/10.1016/j.ejor.2019.11.056 |
| Vincent Guigues, Anton J. Kleywegt, Victor Hugo Nascimento, 2026, Computers & Operations Research 191, 107459; 저자 공개본 2024 | 차량 선택과 서비스 이후 재할당, 현재 상태에 따른 확률적 rollout과 휴리스틱, 실시간 의사결정의 가능성 보고 | 미래 요청이 확정적으로 알려지지 않는 설계. 최종 출판사 403, 저자 공개본 확인. TAKT 30초 틱 예산에 대한 동일 실행시간·현장 효과 not found | https://www.sciencedirect.com/science/article/pii/S0305054826000778 ; https://arxiv.org/html/2409.09158 ; https://doi.org/10.1016/j.cor.2026.107459 |

PubMed 직접 접근은 CAPTCHA였으나 저자 공개 PDF에서 첫 시드의 수치를 확인했다. 기존 총괄에 상세한 학술 모형 비교가 있어 본 절은 그 실무적 한계만 정리한다.

### 6.2 실제 현장 운영 시험 — ARP와 숨겨진 대기

Janette Turner, Richard Jacques, Annabel Crum, Joanne Coster, Tony Stone, Jon Nicholl (2017-07), University of Sheffield ScHARR, NHS England commissioned report, Ambulance Response Programme Evaluation of Phase 1 and Phase 2. 실제 서비스 변경에 대한 통제 전후 시계열과 다단계 평가를 수행했다. Phase 1에서 최초 평가 시간을 더 주는 Dispatch on Disposition(DoD) 방식은 중복 출동 및 불필요한 차량 지시를 줄이는 데 초점을 두었다. 보고서 Executive Summary의 30개 지표 중 개선 23, 유의 변화 없음 5, 녹색 호출 악화 2로 요약되며, Red 2의 8분 성과 6.6% 증가(원문의 증가 표현; 절대/상대 기준은 이 요약만으로 확정하지 않음) 및 전체 12개 자원 효율 관련 지표에서 이득을 보고했다. 전국 외삽은 주당 10,243 whole resources의 잠재 확보로 추정한 것이지 추가 실제 구급차 10,243대가 확보되었다는 뜻이 아니다. 적절한 분류에 사용한 평가시간 분석은 최대 240초를 제시했다. https://www.england.nhs.uk/wp-content/uploads/2017/07/ARPReport_Final.pdf ; https://www.england.nhs.uk/publication/arp-evaluation/

[관행/논쟁] 이전 목표 중심 운영의 위험은 NHS England 2017 이사회 요약 자료에도 나타난다. 일단 응답 시간을 멈추게 하기 위해 여러 차량을 배차하거나 먼저 도착한 비운송 차량 이후 실제 이송차를 오래 기다리는 문제가 지적되었다. TAKT에서도 '트럭이 출발', '공장에 도착'만으로 성공을 기록하면 같은 문제가 생긴다. 대응 성공시각은 필요한 수량의 사용가능 입고 및 실제 배치의 부족 해소까지 기록한다. https://www.england.nhs.uk/wp-content/uploads/2019/07/02-CB-30-03-2017-ARP.pdf

ARP는 여러 운영 절차를 변경한 현장 시험으로 마지막 한 대 예약의 단독 인과 효과는 not found. 의료의 240초는 화물의 최적 보류시간이 아니다.

### 6.3 공공기관의 실제 모델 사용 — 평균·꼬리·자원 능력 분리

FACETS Consulting (2016-08), Response Time and Staffing Analysis Model for the Houston Fire Department, City of Houston 공공 보고서. Optima Predict를 사용하여 기존 squad/medic 배치와 squad 차량에 환자 운송 능력이 있는 medic 차량으로 바꾸는 대안을 모델링했다. p.63 Figure 22의 first-arriving vehicle mobilised→scene 이동시간 분포는 다음과 같다(원문 그래프의 통계 표시). https://houstontx.gov/fire/hfd-response-time-model.pdf

| 모형 출력(단위 분) | 기준 | squad→medic 대안 |
|---|---:|---:|
| 표본수(각 시뮬레이션의 이동 사건 수) | 332,061 | 332,061 |
| 평균 | 4.72 | 4.71 |
| 중앙값 | 4.45 | 4.43 |
| 90분위 | 7.78 | 7.73 |
| 최대 | 42.17 | 47.82 |

평균/90분위가 거의 변하지 않거나 소폭 개선되더라도 극단 최대가 커질 수 있는 **공공기관의 모형 출력 사례**다. 실측 시행 효과나 마지막 차량 예약 실험은 아니다. 차량 유형을 바꾼 결과이므로 29대 동등 용량 비교에 혼입하지 않는다. Fig.22의 원문 공개 텍스트와 도표 설명은 확인했으나 웹 PDF 스크린샷은 실패했다. 독립 원자료에서 재산출한 값: not found.

[벤더] FirstWatch Online Compliance Utility 공개 설명은 계약 지연 응답의 업무 규칙·예외·근거·자동 보고를 관리한다. Ventura County 관리자 인용 사례는 과거 월 20–30시간의 지연 응답/예외 처리 업무와 개선을 설명한다. 이는 행정 작업 시간의 공급자 공개 증언이지 실제 응급차 응답시간의 개선이나 예약 효과가 아니다. 지연을 제외하는 사유와 보고 숫자를 추적하는 기능은 TAKT에도 필요하다. https://firstwatch.net/what-we-do/enhancement-modules/online-compliance-utility/

### 6.4 성과 지표의 분모와 직접 반례

[제안] 하나의 외부 요청 j당 공개시각 r_j, 완전 사용가능 입고 u_j, 고정 응급 마감 d_j, R_j=(u_j-r_j)\Delta t [분], \Delta t=0.5분/틱. C는 사전 확정한 평가 사건군이며 |C|=N. 동일 평가 대상에서

$$
f_{\rm late}={1\over N}\sum_{j\in C}{\bf1}\{u_j>d_j\},\qquad
\bar R={1\over N}\sum_{j\in C}R_j .
$$

판 종료 때 마감이 이미 지난 미완료는 late에 포함한다. 미완료 응답을 제외한 평균은 분모 N_complete와 함께 보조 보고하며, 고정 추적창 W [분]이 있는 공통 사건군에서는 제한 응답시간 min(R_j,W) (미완료면 W, 추적창을 다 관찰한 경우)를 계산한다. p90/p95, 최장 대기, 미완료 비율을 따로 보고한다. 사건 기준과 응급 마감은 비교 팔과 독립적으로 정의해야 한다. NHS 기준의 평균과 꼬리 지표, 시드 1의 수치 충돌이 근거다. https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/01/20260130-AmbSYS-specification.pdf ; https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf

가상 단위 테스트: 마감 20분인 같은 5개 호출의 응답이 P=[3,4,5,21,22]분, R=[10,12,15,19,23]분이라면 late fraction은 2/5→1/5(40%→20%, -20%p), 평균은 11→15.8분으로 악화. 실제 현장 수치가 아니라 지표 구현 검산값이다. 이 상황에서 평균·비용·저위험 서비스 계약을 생략한 성공 판정은 불가하다.

## 7. 제조 분야 긴급 운송 서비스가 보여 주는 실무 대안

| 벤더·문서 | 공표 수치 및 조건 | 구분 및 실제 의미 | URL |
|---|---|---|---|
| DHL Global Forwarding, SameDay Sprintline, 제품 페이지(발행연도 not found) | 지정 예외 제외 주문 후 60분 이내 픽업, 24/7/365, 지역간 전용 지상 차량, 추적 | [벤더 사양] 픽업 시간≠공장 입고, 실제 SLA 충족 분포·공차 대기 비용·보유대수 not found | https://www.dhl.com/kr-en/home/global-forwarding/products-and-solutions/air-freight/dhl-sameday.html |
| Freightline Carriers, 2026-08-13, Out of Hours, On Time | 오스트리아 제조시설의 휴일 야간 생산중단 위험, 전용 차량을 2시간 안에 확보, 다음날 아침 배송했다는 사례 | [벤더 자가보고] 차량 확보시간과 완료시각 구분. 원가 및 대조군 not found. 페이지 직접 열기는 실패, 검색 공개 본문 확인 | https://www.freightlinecarriers.co.uk/case-studies/out-of-hours-on-time-emergency-logistics-that-protected-production/ |
| time:matters, From mid-air to on-time, 자동차 라인 중단 방지 사례(발행연도 not found) | 암스테르담에서 Timișoara로 긴급 운송 수단 변경, 지상 처리·통관·전세기 조율 | [벤더 자가보고] 다른 운송수단 및 긴급 인력도 생산보호 자원. 29대 실험에는 넣지 않음 | https://www.time-matters.com/cases/line-stoppage-automotive-industry/ |

[제안] 내부 예약 R과 별도 계약 외부용량 X, 재고 완충 S, 다른 적법한 경로·중간거점 Y는 서로 다른 레버다. R/P/A 시험에서는 X/S/Y를 동결한다. 실제 공급망의 단위 경제에서는 내부 예약의 추가 차량시간 비용과 계약 서비스의 호출 비용을 비교해야 하나, 해당 OEM의 가격표·계약 시간분포·확률·내부 대기비용은 not found. 판에 실제로 없는 외주차를 추가한 뒤 29대 정책 효과라고 표시하지 않는다. 관련 공급연속성 대안 근거: https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf

## 8. 공개 데이터·실행 도구: 기존 총괄에 없었던 자료 우선

| 자료·저자/기관·연도 | 공개 확인 내용 | 활용 및 제한 | URL |
|---|---|---|---|
| City and County of San Francisco / Fire Department, Fire Department and Emergency Medical Services Dispatched Calls for Service, 2015 생성 | CAD 차량 응답 단위 행. call/incident/unit ID, 유형, entry/dispatch/response/on-scene/transport/hospital/available 시각 | 호출 급증과 응답·차량 점유시간을 분리 검산. 같은 사건 다수 차량 행을 호출로 중복 계산 금지. 미배차 호출 전체와 전체 근무/가용상태 복원 가능 여부 not found | https://data.sf.gov/Public-Safety/Fire-Department-and-Emergency-Medical-Services-Dis/nuek-vuh3 ; https://catalog.data.gov/dataset/fire-department-and-emergency-medical-services-dispatched-calls-for-service |
| San Francisco EMSA, Emergency Medical Services Response Times Dataset, 2024 생성 | CAD 파생 응답 지표. 음수·시각 누락, 120분 초과, 현장→이송 1분 미만 등을 제외, 사건/ALS 유형별 최소 응답 | 공개 대시보드와 비교용. 극단 지연이 제거된 자료로 기아·최장 지연·전체 호출 분모를 추정하면 안 됨 | https://data.sf.gov/dataset/EMSA-Emergency-Medical-Services-Response-Times-Dat/faug-73ss |
| Strauß, Niklas; Berrendorf, Max; Haider, Tom; Schubert, Matthias, 2022, IEEE ICDM Workshops, A Comparison of Ambulance Redeployment Systems on Real-World Data, pp.1–8 | San Francisco 실제 사건 자료 기반 재배치 시뮬레이터. 공개 저장소 README는 사건 데이터 전처리와 도로망 준비 및 C++/Python 빌드를 명시 | 최근접·단순 정책을 포함한 독립 벤치마크 후보; 저장소의 명시 라이선스 및 예약 gate 지원 여부 not found. 재배치와 차량 예약은 분리 | https://epub.ub.uni-muenchen.de/110129/ ; https://doi.org/10.1109/ICDMW58026.2022.00010 ; https://github.com/niklasdbs/ambusim |
| NHS England, AmbModelOpen/AmbSim, 공개 모델 문서(정확한 최초 발행연도 not found) | R 기반 DES 접근으로 job cycle time, 병원 인계 대기, 요청 큐, 자원·수요 변화를 분석; 자료 가진 분석자가 코드 포크·적응하도록 제공 | 도크 인계시간과 트럭 가용의 상호관계 검산. 특정 지역 지리적 reserve 직접 모델인지 not found. 문서 자체가 절대 실적과 직접 동일시하지 말 것을 강조 | https://nhsengland.github.io/AmbModelOpen/ ; https://github.com/nhsengland/AmbModelOpen |
| EMSTrack, EMS-Simulator 및 Demos (연도 not found) | 공개 Python 시뮬레이션 프레임워크와 예시, 공개 문서 작성 중 | 소형 이벤트 fixture 후보; 배포 라이선스/실행 버전/예약 구현 검증 not found | https://github.com/EMSTrack/EMS-Simulator ; https://github.com/EMSTrack/EMS-Simulator-Demos |
| ELASPY, Electric Ambulance Simulator Python v0.0.3(2025-11-01), 공개 문서 | 긴급 환자 이송 과정의 전기·디젤 구급차 DES, 서비스 이후 복귀 모형, GPL-3 표시 | 에너지·자원 가용시간을 별도로 보는 참조. 제조 화물 또는 마지막 차량 예약 효과 증거 아님 | https://nanned.github.io/ELASPY/ |
| NHS England, Ambulance Quality Indicators, 월별 공식 지표 | 응급 서비스 전체의 유형별 호출/응답/인계 지표 및 시간계열 | 서비스 등급별 성과 점검. 사건별 완전한 CAD trace와 예측 가능한 미래 전조는 아님 | https://www.england.nhs.uk/statistics/statistical-work-areas/ambulance-quality-indicators/ ; https://digital.nhs.uk/data-and-information/data-collections-and-data-sets/data-collections/ambulance-systems-indicators-ambsys |

위 코드와 데이터는 공개 접근 경로/메타데이터/설명 확인에 한정했다. 설치, 원시 다운로드, 라이선스 전문 감사, 샘플 실행 및 동일 결과 재현은 하지 않았다. JEMSS·Rio·NYC 등 기존 보고서의 기본 자료는 아래로 연결한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md

### 8.1 호출 추적을 공정하게 만드는 계산 계약

[제안] SF CAD에서 동일 call_number 또는 사건 ID의 정의를 확인한 뒤 최초 공개시각을 min(entry_dttm) 등 사전 지정한 필드로 고정한다. Unit-level 행에서 dispatch_dttm→available_dttm은 실제 차량 할당 종료까지의 점유구간 후보이고, 호출 생성/대기/첫 현장 도착/실제 이송/가용 회복은 다른 지표다. 취소·중복·음수·누락·시간대 전환을 필드별로 표시한다. 첫 응답뿐 아니라 운송 기능이 있는 차량을 구분한다. 소방차와 구급차가 한 호출에 동시에 출동할 수 있으므로 호출 도착률의 분모로 행 수를 사용하지 않는다. 분류 및 필드 근거: https://data.sf.gov/Public-Safety/Fire-Department-and-Emergency-Medical-Services-Dis/nuek-vuh3

$$
\hat\lambda_{z,c,b}={\sum_{d\in D}N_{z,c,b,d}\over \sum_{d\in D}H_{z,c,b,d}} .
$$

z 구역, c 호출군, b 시간대, D 훈련일 집합, N 해당 시간대 고유 호출 건수, H 관측시간 [시간], \hat\lambda [건/시간]. 실제 SF raw를 다운로드하지 않아 추정값은 not found. 겹치는 창, 근무 교대·휴일, 호출 간 상관, 취소 및 미배차의 누락을 검사한다. 트럭의 지역·품목·BOM별 도착률로 SF 수치를 그대로 사용하지 않는다. 제조 판의 실제 신호 빈도와 도크 점유는 별도 학습/검증이 필요하다.

기본 규칙: 최근접 적합 유휴차+FCFS(동일 우선순위), 적합 고위험 우선(보류 없음), 적합 가용성 임계값을 둔 coverage gate. EMS 모델에서 세 규칙의 의미를 먼저 검산할 수 있다. 이동 중 선점과 재배치는 별도의 레버로 둔다. 최근접 관행의 학술 확인: https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf ; 실제 coverage gate: https://multco.us/file/section_50%3A_operations/download

## 9. 29대 짝 실험 — 운영 승인용 검증 계약

### 9.1 세 팔과 보존 사항

| 팔 | 동일 용량 | 차이 |
|---|---:|---|
| A: no reserve | 29 | 현행 봉인 기준판. 기존 배차 정책·랭킹, 의도적 마지막 조합 예약 guard 없음 |
| P: equal-capacity priority-only | 29 | A의 투어 생성·물리·기존 tie-break 유지, 공개 적색/주황 우선만 추가. 실행 가능한 저위험 투어에 대한 별도 예방 보류 없음 |
| R: last-callable reserve | 29 | P와 완전히 같은 현재 긴급 우선순위 + §5의 조건부 마지막 조합 예약 및 유한 해제 |

R−P가 마지막 차 예약의 추가 효과이며, P−A는 관측 긴급도 우선의 효과, R−A는 전체 효과. R의 긴급도 분류·신호·모델이 P와 다르면 비교 오염이다. 같은 차량 수가 단순 아이콘 개수만 같다는 뜻이 아니므로 운전자·트레일러·정비 상태·초기 화물·출발 위치·도크·근무 시간표도 일치시킨다. 복귀 레버·외주·추가 차량·수요 변경·생산 파라미터·안전재고·장부 변경·선점은 금지. 대안이 필요하면 별도 이름/팔에 명시. 실무 근거: https://multco.us/file/section_50%3A_operations/download ; https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; 내부 비교 계약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

### 9.2 수요 급증의 공개 시점과 사전 고정

- 외생 요청의 원본 event_id, release_tick, 종류, 목적지, 수량, due_tick, 공개된 전조 및 관측시각을 A/P/R 동일하게 만든다. 같은 seed만으로 정책별 RNG 소비 순서가 달라질 가능성을 막지 못하므로 외생 이벤트 해시를 별도로 검증한다.
- 29대 수요 급증의 실제 정의와 로그가 없으므로 이번 조사에서 확인된 임계치 및 시드는 not found. 시험에서는 기존 외부 수요열에서 사전 고정된 시간창의 요청 수 또는 요구 수량/가용 능력의 비율로 burst 창을 선정한다. 출력의 정지 여부를 보고 유리한 창을 선택하지 않는다.
- 예비 시험과 확인 시험의 시드를 분리한다. 15짝은 과거 복귀 시험의 규모이며 새 실험의 검정력 근거가 아니다. 계획자가 사전 정의한 최소 효과/짝 차이 변동에 따라 표본 수를 봉인한다.
- 예측 임계치와 hold 예산은 훈련 시드에서 결정하고, 확인 시드에는 변경하지 않는다. 실제 burst 규모, 관측 전조율, 추정 모델의 calibration: not found.
- 긴급 공통 cohort는 외부 경보 ID 또는 정책 독립적인 잠재 재료 요구 및 기준 피해 시각으로 구성한다. 각 정책이 새롭게 발생시킨 결품/응급은 별도 결과 지표에 남긴다. 정책이 응급을 예방했다고 분모를 줄여 성공률을 과대평가하지 않는다.

위는 신규 검증 계약 제안. 기존 내부 비교와 계측 분리 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md

### 9.3 수작업 29대 검산 사례 — 정책의 가능한 장점과 실패를 같은 관측 상태에서 보여 주기

[제안/가상 사례] 실제 판 실험이 아니다. 29대 중 28대는 60분 이상 계속 기존 일을 하며 마지막 적합 조합 1대만 있다. t=0에 녹색 투어 L이 실행 가능; L은 사용가능 입고까지 35분, 차량 재가용까지 50분이 걸린다. 같은 시점에서 관측된 위험 신호가 두 미래 모두 동일하다. 최대 보류 15분, 임계값을 넘는 신호가 있다는 가정. 미래 X에서는 t=10분에 고위험 E 공개, E는 즉시 배차하면 15분 뒤 사용가능 입고, 배차 후 25분 뒤 차량 재가용, 피해 시작은 t=30분. 미래 Y에서는 E가 발생하지 않는다. 기존 L/E 수거·적재·법·시간창이 모두 적합하고, L은 t=15분까지 보류 안전하나 E 대응 때문에 그 이후 추가 지연할 수 있는 기회비용이 있다. t=60 이후에 풀릴 28대는 표의 초기 결정에 영향을 주지 않으며 P/A에서 t=50에 마지막 차량을 E에 배차하는 것이 가장 빠른 것으로 가정. 모든 숫자는 재현용 인공 값이다.

| 동일 외생 미래 | A, P (이 초기 상태에서 선택 동일) | R | 해석 |
|---|---|---|---|
| X: 실제 E 도착 | L 발차 0, 입고 35, 차량 가용 50; E 발차 50, 입고 65 | 보류 0–10, E 발차 10·입고 25·차량 가용 35, L 발차 35·입고 70 | E 요청→입고 55분→15분, E 피해 시작 이후 미충족 35분→0. L 입고는 35분 지연 |
| Y: E 없음 | L 발차 0, 입고 35 | 15분 만료, L 발차 15, 입고 50 | 예약 15 truck-min, 응급 보호 0, L 지연 15분 |
| X의 반대 변형: E 화물 미완료 | E에 차량만 있어도 제때 출고 불가 | 예약했어도 E 입고 개선 없음 | 지역 커버리지 증가가 재료 커버리지 증가와 다름 |

X에서 실제 결품이 발생한 35분=70틱 동안 현행 정지비용 규칙이 계속 충족되었다면 회피 정지비는 70 c_E [G], c_E [G/틱]는 해당 공장의 현행 정지비율. L 지연이 생산/작지/다른 배송에 끼친 실제 비용을 차감해야 한다. E에 다른 BOM 결품·설비 정지 등의 병목이 있을 때는 70틱 전체를 회피 정지로 계상하지 않는다. Y에서 15분은 30 truck-ticks의 guard 유휴. X의 10분은 20 truck-ticks. 두 개의 예는 성과 수치가 아니라 검산 fixture이고, 둘을 실제 빈도 1/2라고 설정해서 평균 성과를 발표하면 안 된다. 실제 p 및 비용률은 not found.

이 예제는 '아는 미래에만 차를 남기는' 정책이 아니라 초기 관측 상태가 같은 두 미래에 같은 판단을 내려야 한다는 점을 시험한다. 기존 보고서에도 비작업보존 반례가 있으나 이 버전은 실무적 배차/입고/재가용 구분과 거짓 경보 검증을 추가했다. 관련 운영 절차: https://multco.us/file/section_50%3A_operations/download ; https://nhsengland.github.io/AmbModelOpen/ ; 내부 장부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

### 9.4 방문 단위 시험 자산 추가

| ID | 검산 조건(가상) | 기대 결과 |
|---|---|---|
| PR-01 | 트랙터 A 유휴, 트레일러 B는 다른 트랙터에 결합 | 조합 수 0 또는 별도 합법적 조합만 포함 |
| PR-02 | 두 조합 후보가 동일 트레일러·운전자 공유 | 동시 가용 1, 중복 호출 불가 |
| PR-03 | §4.2 diminishing load 수치 사례 | 출발 feasible, 방문1 직후 rear 한계 위반; 다음 이동 금지 |
| PR-04 | 방문1 후 하차가 고정장치·하역 접근성을 바꿈 | 잔여 적재 재고정/재검사 필요; 지원 안 하는 제약은 not found로 명시 |
| PR-05 | ASN 충분하나 생산 완료/검수해제 지연 | 전조 유효하더라도 사용가능 입고로 집계하지 않음 |
| PR-06 | 저위험 요청이 주황으로 재분류 | 즉시 재평가/기존 긴급 우선순위, 예약으로 차단 금지 |
| PR-07 | 만료 후 새 위험 신호가 동일 투어의 예약을 다시 시도 | 해제 토큰으로 무한 보류 방지 |
| PR-08 | 다른 합법적 조합 가용해짐 | 고정 마지막 한 대를 계속 놀리지 않고 해제/재평가 |
| PR-09 | 도크 대기로 호출 가능 예상이 악화 | 가용 시간/실효 입고 ETA 갱신, 공간과 재료 대비도를 따로 출력 |
| PR-10 | 도중 긴급 요청 공개, 현재 투어 선점 미지원 | 기존 작업 완료 전 재배차하지 않음; 새 선점 정책이면 별도 팔 |
| PR-11 | L 보류가 상류 결품을 새로 유발 | 상류 정지와 조립 연쇄 비용 누락 금지 |
| PR-12 | h_max=0, 또는 위험조건이 항상 false | R과 P의 정책/물리 출력 일치 |
| PR-13 | 외부 수요 시각은 동일하나 내부 이벤트 RNG 소비가 다른 경우 | 외생 이벤트 해시 일치, 불일치 시 짝 무효 |
| PR-14 | 판 끝 직전 미완료 작지 | 기존 지각 장부 유지 및 open-late 진단 양쪽에 기록 |
| PR-15 | 가상 미래 X/Y의 초기 관측 해시 동일 | 실제 미래 E의 존재 여부에 따라 초기 판단이 달라지면 실패 |

시험 설계의 외부 근거: SAP TM https://help.sap.com/docs/PRODUCT_ID/54cf405c9d9e4c96bf091967ea29d6a7/9a06ed54a8209d03e10000000a44176d.html ; DVSA https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; Multnomah https://multco.us/file/section_50%3A_operations/download ; 내부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md

## 10. 기존 장부, 실무 계측, 판정 기준

### 10.1 장부를 바꾸지 않고 별도 진단

H=24,780틱, 기존 비용단위 G, 공장 p 정지 단가 c_p [G/틱], stop_p(t) 기존 판의 정지 지시자, 작지 j 종결틱 f_j, due d_j, 수량 Q_j [품목단위], r_j [G/(틱·품목단위)]. 기존 공식 장부:

$$
J=\sum_{t=0}^{H-1}\sum_p c_p\,stop_p(t)
+\sum_{j:\,f_j\text{ within run}}r_jQ_j(f_j-d_j)_+
+J_{\rm truck}+J_{\rm inventory}+J_{\rm other}.
$$

실제 엔진의 틱 순서와 비용 발생 정의를 우선한다. J_truck/J_inventory/J_other는 기존 비용 집계 그대로. 예약 위험 점수 V, K, U는 결정·진단용으로 J에 새로운 벌점을 더하지 않는다. 판 끝 미종결 지각 작지는 기존 두 번째 항에 잡히지 않는다는 의심이 있어 별도

$$
J_{\rm open,diag}=\sum_{j:\,open\ at\ H}r_jQ_j(H-d_j)_+
$$

를 진단으로만 제시한다(종결 기준 시각 H는 엔진 종료 규약과 일치). 이 값은 최종 완납까지의 지각비가 아니라 종료시점까지 누적될 수 있는 지각의 간이 진단. 정식 OTIF는 판 안 due 대상 중 정시에 닫힌 작지 수/판 안 due 작지 전체 수(미종결도 분모). 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

### 10.2 유휴 시간, 경보, 보호 성과를 별도 감사

| 지표 | 정의 및 단위/분모 | 운영상 해석 |
|---|---|---|
| I_guard | \sum_{v,t}1{guard 때문에 현재 적합한 일반 투어를 보류하고 있는 호출 가능 조합의 트랙터 v}, truck-tick. 공유 트랙터 중복 금지 | 자연 유휴·법정 휴게·도크 대기를 제외 |
| ρ_guard | I_guard/(29H), 전체 차량-틱 비중; 시간 환산 I_guard/120 [truck-hour] | 차량 운영시간 대비 실제 추가 보류 |
| unproductive episode | R의 보류 종료 원인이 만료/신호 소멸 등이고 같은 조건에서 보호 개선 없음인 에피소드 수/전체 예약 에피소드 수 | 실제 호출이 왔어도 P보다 개선이 없다면 별도 무효 보호로 표시 |
| 보호 효율 | 같은 시드/정의의 P 반사실 대비 적시에 구제한 공통 고위험 사건 수/(I_guard/120) [건/truck-hour], I=0이면 NA | 단순히 예약차가 E를 배송했다고 분자에 넣지 않음 |
| 경보 보정 | 사전 창에서 알려진 조건부 p와 관측 y∈{0,1}에 대해 Brier=(1/n)\sum(p-y)^2. 동일 창 중복을 보고 | q가 실제 발생 빈도와 맞는지 검증 |
| 저위험 보호 | 클래스별 평균·P90/P95·최장 대기·미완료, 승격된 요청 수 | 평균과 꼬리, 저위험의 기아 |
| 상류/조립 보호 | 공장군별 정지 틱·비용, 막힌 작지 수, 적시 사용가능 수량, 전체 BOM 충족 배치 | 조립 보호를 위해 상류 피해를 숨기거나 역으로 숨기지 않음 |
| 방문 무결성 | stop별 상태 전후 비교, 적재 보존·자원 중복·법 위반·불가 코드 | 실효 호출 가능 수가 잘못 산출되는 것을 탐지 |

지표는 모두 자체 정의이며 수치 보정값은 not found. 근거 방향: EMS QA/QI https://store.astm.org/f1560-00r22.html ; 실제 gate https://multco.us/file/section_50%3A_operations/download ; NHS 응답 지표 https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/01/20260130-AmbSYS-specification.pdf ; 내부 장부·재고 보존 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

최소 로그 명세(기존 로그를 덮어쓰지 않는 sidecar):

| 레코드 | 신규/검사 필드 |
|---|---|
| alert | alert_id, message_type, source, observed_tick, evidence_version, part_id, quantity, forecast_harm_tick, earliest_usable_receipt, uncertainty |
| resource | tractor_id, trailer_id, driver_id, coupled_state, current_load, legal_state, free_at_estimate, why_callable/why_not |
| stop | tour_id, stop_index, before/after load, axle/space/compatibility audit(지원되는 경우), dock queue, arrival, release, pickup, unload, usable_tick |
| guard | episode_id, common_priority_policy_version, chosen_low_tour, F_before/F_after, G/M, p/V/K, start, expiry, release_reason, irrevocable_release_token |
| outcome | event_id, common_cohort_id, class, call/dispatch/pickup/arrive/usable, line_restarted, attribution/quantity allocation, upstream_or_assembly |
| audit | seed, input_hash, policy_hash, legal_violation_by_type, blocked_order_set, unchanged_ledger_version, inventory_conservation, original baseline hash |

품목별 재고 수치만 있는 기존 판에서 입고 후 물리 로트 계보를 창조하지 않는다. 수량 배분은 진단용으로 표시한다. 계측 on/off로 기존 물리 출력 해시가 일치하는지 먼저 검사. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

### 10.3 사전 판정과 통계

짝 s=1…n에 대해 d_s=Y_R,s-Y_P,s, 보조로 R−A, P−A. 평균 차 \bar d=n^{-1}\sum d_s, s_d^2=(n-1)^{-1}\sum(d_s-\bar d)^2; 독립 짝의 정규 근사를 적용 가능한 경우 95% CI=\bar d ± t_{0.975,n−1}s_d/\sqrt n. 비용은 절대 G와 기준비용>0인 짝의 상대 변화[(J_R−J_P)/J_P]를 같이 보고한다. 응급률은 분모 및 paired seed 단위 부트스트랩을 병기한다. 호출이나 틱을 독립 시드로 세지 않는다. 정확한 현재 판정 계약 수치와 필요 n은 not found. 기존 계약을 먼저 읽어 봉인하고 추가 안전선은 시험 전에 승인한다. 이 식은 통계적 제안/기본 추정 정의이며 내부 시험 구조 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md

| 반증 또는 보류 조건 | 판정 |
|---|---|
| R−P에서 고위험 적시 사용가능 입고, 제한평균 응답, 회피 정지에 실질 개선 없음 | 예약의 추가 이득 주장 기각; 신뢰구간이 넓으면 판단 보류 |
| I_guard>0인데 구제 사건 및 실제 생산보호 이득이 없고 일반 대기만 증가 | 보류 시간 낭비, 조건 수정 또는 폐기 |
| 기존 총비용 계약 미충족/악화, 기존 OTIF 안전선 실패 | 운영 채택 금지. 진단 장부로 기존 계약을 대체하지 않음 |
| 상류 또는 조립의 정지·막힘·납기 보호가 악화 | 반대편 공장 개선만으로 면제하지 않음. 사전 동등성/비열등 기준 적용 |
| 새 법 위반·적재 무결성 위반·자원 중복·새 막힌 작지 | hard fail |
| 오라클, 외부 수요/차량/도크/복귀/생산/장부 변경 | 해당 실험 무효 |
| R의 h=0에서 P와 다름 | guard 외 구현 차이 존재, 시험 무효 |
| 가용성·위험 모델 calibration 부재 | 실무 적용 보류 |
| 무신호 또는 E 없음에도 반복 예약, 기한 계속 연장 | 운영 지침 위배, 실패 |

'예약 후 응급이 오지 않은 모든 경우'를 곧바로 낭비로 간주하지 않는다. 위험보험의 비용과 실제 기대 이득을 짝 단위로 평가하되, 유휴에 상응하는 보호가 확인되지 않으면 채택하지 않는다. 근거 방향: Multnomah 유한 대기 https://multco.us/file/section_50%3A_operations/download ; IATF 효과 검증 https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; 내부 기준 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md

### 10.4 실제 29대 결과의 상태

| 동일 burst 비교 지표 | A | P | R | R−P / R−A |
|---|---|---|---|---|
| 동일 외부 수요 해시 / 확인 시드 수 | not found | not found | not found | not found |
| 고위험 응답/적시 사용가능 입고 | not found | not found | not found | not found |
| 평균·제한평균·P90/P95 및 미완료 | not found | not found | not found | not found |
| guard truck-tick | 0(정의상) | 0(정의상) | not found | not found |
| 실제 구제 건수/예약 만료 및 유휴 효율 | not found | not found | not found | not found |
| upstream/assembly 정지·막힘 | not found | not found | not found | not found |
| 기존 총비용/지각비/OTIF | not found | not found | not found | not found |
| 법규·물리 및 재고 보존 | not found | not found | not found | not found |

실제 29대 비교 결과를 제공하지 못했다. 이유: 이 조사에서 프로젝트 실행기·봉인된 burst 외생 입력 및 원시 출력이 제공/실행되지 않았고, 기존 총괄도 해당 실측 결과가 없다고 명시한다. 위 가상 사례를 실제 A/P/R 데이터로 취급하지 않는다. 기존 복귀 실험도 재사용하지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md

## 11. 실무와 학술 방법의 차이 및 미해결 사항

| 관점 | 학술/모형 방법 | 현장 적용 시 필요한 것 |
|---|---|---|
| 긴급도 | 가정된 도착률·우선군·시간 손실 | 발행된 결품 경보, 시간까지의 여유, 정확한 품목/수량, 재분류·조치 책임자 |
| 커버리지 | 구역별 가까운 차량/가용 수 | 적합 차량·운전자·트레일러·화물·도크 및 실제 입고까지의 연쇄 |
| 예약 | cutoff 또는 MDP action | 승인된 대상, 가용성 기준, 감시·기한·해제 토큰, 저위험 위험 제한 |
| 비용 | 응답시간·커버리지·가중 지각 | 기존 총비용, 부품-배치 연쇄, 실제 정지와 비용 귀속, 안전계획 |
| 효과 검증 | 합성/실제 데이터 기반 시뮬레이션 | 조건과 단위가 고정된 판·시드·감사 로그·불가 사례, 독립 검증 |
| 대안 | 고정 자원 배분·재배치 | 계약 긴급차, 안전재고, 대체 공급처, 특송, 작업변경 등. 별도 실험으로 분리 |

직접 참고: https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf ; https://multco.us/file/section_50%3A_operations/download ; https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://www.dhl.com/kr-en/home/global-forwarding/products-and-solutions/air-freight/dhl-sameday.html

**한계와 독립 결정:**

- 기존 총괄 webgpt.md를 GitHub에서 읽었다. 중복 최소화를 위해 EMS 운영 SOP, 자동차 규범/계약, SAP/Oracle, 공식 CAD 데이터, 공공 모델, 긴급운송 벤더를 우선했다.
- 세 시드 URL은 직접 확인을 시도했으나 PubMed CAPTCHA, 두 ScienceDirect 403이 있었다. 저자 PDF/HTML과 공개 서지로 보완했고 접근 불가 전문에서 수치를 추측하지 않았다. 공개 PDF 텍스트를 읽고 화면 확인을 시도했다. IATF FAQ p.27 화면은 성공, NHS AmbSYS·ARP, Multnomah, San Joaquin, IDEAL, HARMAN, Houston, Jagtenberg의 화면 요청 일부는 실패했다. 관련 문서는 검색/열기 텍스트에 근거하며 그림에 의존하는 Houston 수치는 공개 도표 설명 기반이라 독립 확인 필요. 일부 SAP/VW/DataSF 및 벤더 페이지 직접 로딩도 실패해 검색 도구가 제공한 공식 공개 본문·메타데이터만 활용했다. 유료 ISO/IATF/ASTM/MMOG/LE 전문 및 고객 계약 최신 모든 판본은 검토하지 못했다.
- 제조 공장에서 마지막 한 대 예약의 무예약 대조 실험, 공개 실제 raw-material emergency call-arrival trace, 정확한 BMW/Škoda/Toyota/Hyundai 현장 reserve SOP와 수치, 29대 실측, 확정 비용/안전 한계: not found.
- 본 보고서의 등급, 물리 2지지점 반례, 비용 임계식, h 후보, 가상 29대 두 미래, sidecar 및 승인 기준은 본 연구가 고안한 **시험 제안**이다. 기존 사용자 승인값이나 법/표준/벤더 보증값이 아니다. 물리 제약 추가는 별도 대안이며 현재 정책 비교를 오염시키지 않는다.
- 실제 모델/공개 데이터 실행 및 결과 재현을 하지 않았다. 정책 코드, 장부, 다른 연구 파일, 법·외부 수요·차량 수를 변경하지 않는다. 직접 운영 채택은 사전 봉인된 짝 실험과 반증 조건의 통과 이후에만 검토한다.

## 12. 이 시각이 우리 사례를 바꾸는 점 → 출처 (최종 대응표)

| 변경 권고 | 실무 근거(전체 URL) |
|---|---|
| 1. 연구 레버는 항상 1대 대기가 아니라 지역/요청군별 마지막 적합 조합의 조건부 coverage gate. 기준·책임·해제 기록 | https://multco.us/file/section_50%3A_operations/download ; https://store.astm.org/f1560-00r22.html |
| 2. 부족까지 시간과 필요한 조치 소요시간으로 긴급도 설정, 불명 별도 처리, 공개 신호의 정확한 발행시각과 버전 보존 | https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/0bad972d62de4005822fdcbce98f8748/a8323450ccbf1577e10000000a44176d.html ; https://help.sap.com/saphelp_SCM700_ehp01/helpdata/en/47/be9f4df6433020e10000000a42189d/content.htm?no_cache=true ; https://www.ideal-automotive.com/wp-content/uploads/2019/03/Logistikleitfaden_V3-1_EN.pdf ; https://www.vwgroup-supply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_37.html |
| 3. 유한 보류, 재검증, 승격, 만료 후 원래 큐 복귀 및 반복 보류 방지 | https://multco.us/file/section_50%3A_operations/download ; https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/01/20260130-AmbSYS-specification.pdf |
| 4. 트랙터/트레일러/화물/운전자/방문별 독립 상태와 적재 변화 검사, 현행 법규 보존 | https://help.sap.com/docs/PRODUCT_ID/54cf405c9d9e4c96bf091967ea29d6a7/9a06ed54a8209d03e10000000a44176d.html ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/logic_configuration_multistop.htm ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02014L0047-20220927 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 5. 지리적 접근과 사용가능 재료/BOM 커버리지 분리. 도착이 아닌 실제 피해 회피를 판정 | https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/97484d507008937de10000000a44176d.html ; https://www.england.nhs.uk/wp-content/uploads/2019/07/02-CB-30-03-2017-ARP.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 6. 지각 비율만 최적화하지 않고 평균/꼬리/미완료 및 저위험 대기 동시 검사 | https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf ; https://www.england.nhs.uk/wp-content/uploads/2017/07/ARPReport_Final.pdf ; https://houstontx.gov/fire/hfd-response-time-model.pdf |
| 7. 공개 SF CAD와 AmbModelOpen을 사용하여 호출/응답/점유/인계 시각의 분모 검산; 실제 EMS 데이터와 제조 파라미터 분리 | https://data.sf.gov/Public-Safety/Fire-Department-and-Emergency-Medical-Services-Dis/nuek-vuh3 ; https://data.sf.gov/dataset/EMSA-Emergency-Medical-Services-Response-Times-Dat/faug-73ss ; https://nhsengland.github.io/AmbModelOpen/ ; https://epub.ub.uni-muenchen.de/110129/ |
| 8. 긴급 특송/계약 예비용량·안전재고를 별도 실무 대안으로 남기되 29대 기본 비교에 혼입하지 않기 | https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://www.dhl.com/kr-en/home/global-forwarding/products-and-solutions/air-freight/dhl-sameday.html |
| 9. A/P/R 동일 29대·외생 해시·법·장부·복귀, R−P로 추가 예약 가치를 검증. 비용·상류/조립 보호·무효 유휴가 반증 조건 | https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
