---
id: G102-webgpt-practice
question_id: G102
domain: game-design
source: webgpt-practice
title: 경제 제재가 플레이를 막는 임계점
origin: platform_all/factory_automation_mvp_web/claude/world-map-game-loop-20261102.md — 계약 실패 처벌 세기와 평판 단계 제안값
---
# G102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G102 실무 연구보고서 — 실패의 대가를 보존하면서 회복 가능한 계약 시장을 만드는 페널티

조사일: 2026-11-29 (KST). 대상: 편집 가능한 공장·물류 맵, 계약, 성장, NPC 거래관계를 갖는 TAKT 유형의 시뮬레이션 게임.

## 0. 실무 관점 결론 및 범위

**실패 비용을 무조건 줄이는 것보다, 실패 뒤에도 적격성을 다시 증명할 수 있는 계약 단계와 그 계약을 실제로 수행할 운전자금 경로를 마련하는 것이 우선이다.** 이 보고서의 신규 근거는 (1) CCP의 NPC 임무 접근 규칙 및 실제 개정 공지, (2) GIANTS의 계약 장비 대여, (3) Urban Games의 금융 설정, (4) Ford·Volvo·Allison의 공급사 성과 관리 및 시정조치, (5) 조달 기성금과 정산, (6) 게임 분석 벤더의 계측·실험 방식이다. 이들은 각각 실제 운영 규칙 또는 구현을 보여주지만, TAKT에서 특정 벌금이 이탈을 줄이거나 도전감을 보존한다는 직접적인 효과 추정치는 아니다. 관련 원문: https://support.eveonline.com/hc/en-us/articles/203217152-Standings ; https://www.eveonline.com/news/view/standings-and-awoxing-update ; https://farming-simulator.com/newsArticle.php?country=ro&lang=en&news_id=286 ; https://wiki.transportfever2.com/gamemanual/freegame.html ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-Scorecard-quick-reference-guide_June-2025-FINAL.pdf ; https://www.volvogroup.com/content/dam/volvo-group/markets/master/suppliers/our-supplier-requirements/supply-partner-quality-assurance.pdf ; https://www.acquisition.gov/far/part-32 ; https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/ .

이번 시각의 핵심 변경은 기존 보고서의 현금 징수 상한/유예 채무 후보에 추가하여 **페널티 총액 자체를 그대로 둔 대안**을 독립적으로 검증하는 것이다. NPC의 신규 대형 계약은 실제 성과에 따라 제한하되 적합한 저위험 일감, 시정조치 후 재심사, 계약 수행 중의 기성금 또는 장비 대여를 시험한다. 실제 물리·품질·납기 기준은 완화하지 않는다. 별도 실행한 합성 시험에서 이런 접근은 개발 사례에서는 작동했으나, 스트레스 사례에서 저등급 일감 자체가 기대 적자인 경우에는 충분하지 않았다(§6의 재현 코드와 결과, 외부 실측이 아님). **판정: 개발 실험 후보, 기본값 채택 보류.**

### 0.1. 중복 방지와 출처 확인

GitHub 플러그인으로 master의 기존 일반 보고서 원문을 읽었다(당시 blob SHA b1d3dd4eff28932fd2fc3e7d79c8168bdf29c007). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md . 기존의 Juul·Cuerdo 실패 연구, IAS 7, FAR 11.501/15.305/9.104-1, eBay 평판 논문, 베타 평판, OpenTTD 및 ETS2, 확률 도달가능성, PXI, CRN 및 기존 합성 계산을 다시 조사하거나 재서술하는 대신 새로운 실무 자료를 우선했다. 다만 결과 지표의 정의는 시리즈 비교를 위해 필요한 최소 범위에서 유지한다.

검색 범위: automotive supplier scorecard, new business hold, 8D timing, cost recovery, IATF supplier monitoring, procurement progress payments and liquidation, EVE NPC standings and patch, Farming Simulator contracts borrowing, Transport Fever finance difficulty, Steam Playtest, GameAnalytics event schema, PlayFab experiments SRM, Machinations game economy forecasting, public replay data. 공식 기관·제조사·운영사·벤더 원문 및 공개 데이터 설명서를 우선했다. Ford 및 Volvo의 핵심 PDF 페이지는 시각적으로도 확인했다. Allison 및 IATF PDF는 본문 검색/열기 성공, 페이지 이미지 조회 실패. Transport Fever 및 GIANTS 일부 URL은 검색이 제공한 공식 페이지 본문 발췌 확인 후 별도 열기가 캐시 실패했다. PlayFab 일부 문서는 공식 검색 본문으로 확인했다. ISO는 공개 설명·프리뷰 범위이며 유료 전문 구매나 적합성 인증은 하지 않았다. 실제 플레이테스트 원자료나 공급사 개별 장부는 입수하지 못했다.

### 0.2. 근거 등급

| 표기 | 의미 |
|---|---|
| 확립(규범) | 명시한 판본·적용범위의 규칙 또는 정의. 규칙의 효과를 입증했다는 의미는 아님. |
| 관행/구현 | 특정 제조사·운영사·벤더가 공개한 실제 운영 절차·기능. 산업 전체 보급률이나 최적성은 추정하지 않음. |
| 운영사 보고 | 실제 문제 또는 개정을 운영사가 서술한 것. 독립적인 대조실험이나 효과 추정과 구분. |
| 미확정/논쟁 | 다른 맵·시장·장르로의 전이, 복구 장치의 악용·게임성 영향 등 검증되지 않은 관계. |
| 제안/합성 | 본 연구자가 선택한 모델, 시험값, 수식, 실험 결과. 도메인 실측값 아님. |
| not found | 이번 검색에서 요청한 조건을 갖춘 자료를 확인하지 못했음. 부재의 증명 아님. |

가정: 화폐는 게임 내 CU, 시간은 시뮬레이션 일(day), 틱, 실제 분을 구분한다. 단일 플레이어 운영을 기본으로 하며 NPC는 계약 상대방이다. 이용 가능한 계약은 맵과 성장 단계에 의존한다. 현재 게임의 실제 계약·페널티 구현, 난이도별 분포, 플레이어 로그는 이번 연구에서 읽지 않았으므로 **not found**. 프로젝트 소유자가 고르지 않은 수치, 상태 기계, 실험 정책은 모두 명시적인 제안이다. 관련 기존 연구의 적용범위: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md .

## 1. (a) 무엇을 페널티로 측정할 것인가

### 1.1. 현장과 게임에서의 실패 단위

자동차 산업에서는 품질·공급 차질·납기·시정조치 상태를 공급사 성과에 연결하는 공식 문서가 있다. IATF 16949:2016의 2020년 12월 SI 19(8.4.2.4) 및 SI 20(10.2.3)는 공급사 성과와 문제해결 절차를 다룬다. SI 19의 공개 문서에는 premium freight 항목에 대한 수정 이유도 있으므로 구판 목록을 현행 의무로 기계적으로 옮기지 않는다. Ford의 감사 참고서는 사이트 식별과 여러 성과 항목을 연결한다. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/12/IATF-16949-SIs-Dec-2020.pdf (pp.18–19, 역사적 판본) ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-Scorecard-quick-reference-guide_June-2025-FINAL.pdf (pp.1–3).

아래는 이러한 현장 업무 단위와 게임 계약을 연결하는 TAKT 제안이다. 실무 근거는 비교의 출발점이지 표의 수식을 그대로 규정하지 않는다.

| 항목 | 관측·결정 단위 및 단위 | 결정 전에 알 수 있는 정보 | 근거/지위 |
|---|---|---|---|
| 실패 사건 | 계약 ID×납품/작지×설비/운송 건; 수량, 납기 차이, 불량수, 원인, 귀책, 심각도 | 계약의 검사·납기·허용 기준과 공개된 상태. 미래 실제 고장은 제외 | 제안; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-Scorecard-quick-reference-guide_June-2025-FINAL.pdf |
| 물리·경제 손실 | 고장·재작업·폐기·라인 정지·운송비 [CU]와 별도 물리량 | 현재 발생한 손실, 추정 복구 비용, 승인된 수리 계획 | 제안; https://allisontransmission.bynder.com/m/7f771a4b4b503140/original/6449-supplier-quality-manual-2022-v12_digital_web.pdf (§7.11) |
| 계약상 구상/추가 게임 페널티 | 상대방이 요구하는 구상금 [CU], 게임 추가 차감 [CU], 평판 변화 [점], 제한 기간 [일]을 분리 | 청구 항목, 이의 기한, 납부 및 유예 규칙, NPC별 제한 원인 | 제안; 같은 Allison §7.11–7.11.1 및 https://support.eveonline.com/hc/en-us/articles/203217152-Standings |
| 적격성 판단 | 계약 제안 ID×시점×플레이어; 기술·현금·시간·평판 조건 각각 참/거짓 | 보상, 착수비, 장비, 선행 조건, 상환·정산 일정, 현재 접근 등급 | 제안; https://farming-simulator.com/newsArticle.php?country=ro&lang=en&news_id=286 ; https://support.eveonline.com/hc/en-us/articles/203217152-Standings |
| 시정조치 | 사건 ID에 연결된 격리·원인 제거·효과 검증 상태, 증빙 및 완료 시각 | 현재 문제 및 조치 가능한 선택, 승인 기준 | 제안; https://www.volvogroup.com/content/dam/volvo-group/markets/master/suppliers/our-supplier-requirements/supply-partner-quality-assurance.pdf (ch.8) |
| 플레이어 결과 | 동일 실패에 노출된 플레이어×실패 에피소드; 시간, 재수락, 재성공, 자발적 포기 | 자기에게 표시된 정보만 포함. 실험 팔은 시스템 기록 | 제안; https://www.iso.org/standard/63500.html ; https://docs.gameanalytics.com/products-and-features/pipeline-iq/data-export/json-schemas/ |

실험에서 실패 직전 상태를 고정하고, 동일하게 발생한 실제 손실과 계약 실패를 모든 팔에 적용한다. 차이는 이후 접근·자금 조달·평판/회복 규칙에만 둔다. 계약 수락 화면에 실패 시 손실, 처리 대상 NPC, 신규 수주 제한, 해제 조건, 다음 지급 예정 시각을 보여준다. 표시 여부·표시 내용을 로그에 저장해야 사후 오라클의 정보를 사용자에게 이미 제공한 것으로 착각하지 않는다. EVE의 운영사 공지는 비자발적 승진의 평판 손실과 경고 없는 파생 평판 변화가 진입장벽이 된 사례를 명시했다. 따라서 본 제안은 정보 제공 자체도 검증 대상으로 삼는다. https://www.eveonline.com/news/view/standings-and-awoxing-update .

### 1.2. 단일 점수 대신 세 종류의 계약 잠김

다음은 본 연구의 조작적 정의다. 시점 t에 공개된 계약 집합 O(t), 계약 j의 물리·안전·법규·자재·설비·납기 적격성 h_j(t), 현금 적격성 f_j(t), 해당 NPC/등급 적격성 r_j(t), 실행 시 기대 순수익이 양수인지 나타내는 m_j(t)를 정의한다. 각 지표는 0/1이며, 기대수익은 결정 당시 추정값으로 계산한다.

$$
A(t)=\{j\in O(t):h_j(t) f_j(t) r_j(t) m_j(t)=1\},\qquad
n(t)=|A(t)| .
$$

n(t)는 실행 가능한 신규 계약 수 [건]. 기존 계약의 잔여 업무, 이미 확정된 미수금, 합법적인 금융·자산 처분·시정조치 등은 별도 가능한 행동 집합으로 기록한다. 계약 제안 없음, 제안은 있지만 하나도 이행할 수 없음, 앞으로도 정상화할 경로 없음은 다른 상태다.

- 순간 전멸: 최초 n(t)=0. 정산을 기다리면 다시 계약이 열리는 경우를 포함한다.
- 지속 잠김: 정해진 관측 창 내에 n(t)=0인 상태가 연속해서 유지되는 경우. 기간은 게임의 계약 갱신 주기와 함께 사전 정의한다.
- 구조적 잠김: 정의된 게임 상태·허용 행동·미래 공급 조건에서 유한한 회복 경로가 없다고 확인되거나, 보수적인 규칙으로 입증된 경우. 단순히 계약이 오늘 0개라는 이유로 선언하지 않는다. 미확인 상태는 unknown.

저위험 임무의 평판 예외가 존재해도 기술, 접근성, 장비, 현금이 없는 경우 실질적 복구가 보장되지 않는다. EVE 1단계 접근과 Farming Simulator 장비 대여는 이 두 장벽을 분리한 구현 사례이다. https://support.eveonline.com/hc/en-us/articles/203217152-Standings ; https://farming-simulator.com/newsArticle.php?country=ro&lang=en&news_id=286 . 위 잠김 분류 및 수식에 대한 공장 게임의 직접 표준: **not found**.

## 2. (b) 현장에서 사용하는 표준·계약·복구 절차

### 2.1. 표준은 위험과 복구를 관리하는 절차를 제시하지 게임 난이도를 정하지 않는다

| 발행 주체 / 연도 / 문서 | 확인 범위 및 적용 | 본 게임에서 빌려 쓸 구조 / 전이 제한 |
|---|---|---|
| ISO, 2018, ISO 31000:2018 Risk management — Guidelines | 위험의 식별·분석·평가·처리·감시·소통 틀. 인증 규격이 아님 | 페널티의 위험 등록, 검토, 위험 수용 조건. 벌금 비율 규정은 없음. https://www.iso.org/standard/31000 |
| ISO, 2019, ISO 22301:2019 및 Amd 1:2024, BCMS | 운영 중단 대비·대응·복구를 다루는 경영시스템. 조사 시점 2026년 차기 판은 위원회 초안 상태 | 복구 목표와 최소 지속 운영 수준을 구분. 플레이어를 위한 시간 기준은 별도로 측정. https://www.iso.org/standard/75106.html ; https://www.iso.org/standard/88412.html ; https://www.iso.org/standard/93606.html |
| ISO, 2018, ISO 9241-11:2018 Usability: Definitions and concepts | 사용 맥락에서의 사용성 개념. 특정 평가 절차를 직접 규정하지 않음 | 회복 목표 달성, 소요 자원, 만족을 별도 평가. 의도된 도전까지 모두 사용성 결함으로 해석하지 않음. https://www.iso.org/standard/63500.html |
| ISO, 2023, ISO/TR 25060:2023 SQuaRE CIF framework | 공개 용어에서 목표, 사용자 과업, 달성 효과, 소요 자원, 만족, 사용 맥락을 구분 | 실험 보고서의 사용자/과업/환경/성공 지표 구조 참고. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3Atr%3A25060%3Aed-1%3Av1%3Aen |
| IATF, 2016 규격의 2020 SI 20, Problem Solving | 문제의 크기에 따른 해결 접근, 봉쇄, 원인 분석, 시정, 효과 확인 | NPC 평판을 단순 기다리기보다 관측 가능한 조치·증빙과 연결하는 유추. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/12/IATF-16949-SIs-Dec-2020.pdf (p.19) |

ISO/IEC, SEMI, VDA, VDI, ASTM, SAE에서 이 종류의 게임에 대해 최적 현금 손실률·최대 평판 손실·복구시간·전멸 허용 확률을 직접 정한 공개 표준 또는 수치: **not found**. 특히 제조 품질·안전 요건을 플레이 편의 때문에 완화하는 것을 위 표준이 허용한다는 해석은 하지 않는다. ISO의 공식 설명에서 확인할 수 있는 범위는 상기 URL이다. 각 표준의 유료 본문 세부 조항 및 적합성 판정은 이번 조사에서 not found/미확인이다.

### 2.2. 자동차 공급사 성과 관리: 총점, 추세, 예외, 시정, 해제 기준

이 산업에서 참고할 가장 유용한 자료는 공급사의 실제 성과에 대한 단계적 관리 문서다.

| 기관 / 문서 / 위치 | 공개된 운영 규칙 및 수치 | 적용상의 한계 |
|---|---|---|
| Ford, 2025년 6월, Ford Scorecard IATF 16949 Quick Reference Guide, p.3 §4 | 지속적으로 받아들일 수 없는 성과가 8주 이어지고 Q1 85점 미만인 경우(권고 상태 변경 override 없음), 또는 문서에 명시한 X/R 상태 및 무관용 항목 0점 조건 등은 IATF에 성과 불만 제기의 근거가 될 수 있다. 문서는 13개월 성과 추세 자료도 언급한다. | 85는 Q1 점수이지 납품 성공률 85%가 아니다. IATF complaint와 실제 모든 신규 발주 차단은 다르다. 사이트별 현행 요구사항 상세는 로그인 필요. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-Scorecard-quick-reference-guide_June-2025-FINAL.pdf |
| Volvo Group, 2022, Supply Partner Quality Assurance Manual 6th ed., pp.86–88, §8.2–8.3 | 문제 통보 직후 대응, 24시간 내 격리 활동 착수, 48시간 내 단기 봉쇄 완료, 10근무일 내 원인 및 영구 시정조치, 20근무일 내 효과 확인. 더 길면 담당자와 협의. 월별 갱신 및 3개월 이동평가. | 8D의 단계별 대응 기대 기한이며 실제 복구시간 분포가 아니다. 운영사별 데이터·달력·문제 유형에 의존. https://www.volvogroup.com/content/dam/volvo-group/markets/master/suppliers/our-supplier-requirements/supply-partner-quality-assurance.pdf |
| Volvo Group, 같은 문서 p.95, escalation flow | 단계 1에서 시정계획·종료 기준 설정, 단계 2에서 제3자 검사 비용 및 신규 사업 보류 가능, 단계 3에서 보류 유지 및 공급사 교체 검토, 조건 미달이면 phase-out. 각 단계에서 결과 확인 후 상승/종료 결정. | 회복 보장 제도는 아니다. 반복적 실패에 실제 계약 상실 위험을 남기는 참고 사례. https://www.volvogroup.com/content/dam/volvo-group/markets/master/suppliers/our-supplier-requirements/supply-partner-quality-assurance.pdf |
| Allison Transmission, 2022, Supplier Quality Manual, pp.33–34, §§7.10–7.11.1 | 공급사 코드별 월별 품질·PPAP·납기·상업 성과표. 항목 점수 Green ≥90%, Yellow 61–89.9%, Red 0–60%로 문서에 표기. 비용 회수 청구에 14달력일 내 답변, 무응답이면 차감 가능; 객관적 증거에 따른 이의 제기, 6주 내 합의/승인 연장 없으면 원 청구액 차감 가능. | 점수 분모는 각 항목 점수이며 납품 건수 분모와 동일하다고 볼 수 없다. 60과 61 사이의 처리 규칙은 원문의 표기만으로 확정할 수 없어 not found. | 
| Allison의 원문 URL | https://allisontransmission.bynder.com/m/7f771a4b4b503140/original/6449-supplier-quality-manual-2022-v12_digital_web.pdf | 2022 판본; PDF 본문은 확인, 시각 확인 실패. 최신 계약별 조건/분쟁 결과는 not found. |

이 자료들이 뒷받침하는 것은 실제 성과를 여러 항목·시간 창으로 다루고 시정조치의 완료와 그 효과를 확인한 뒤 상승 또는 해제를 결정하는 방식이다. 이 회사들이 영구 퇴출을 전혀 하지 않거나 저성과 공급사에 항상 발주를 제공한다는 증거는 아니다. (위 Ford·Volvo·Allison 원문.) 게임의 목표는 실제 시장의 모든 가혹성을 복제하는 것이 아니라, 그러한 결정 구조를 유지하면서 비의도적 소프트락을 줄이는지 실험하는 것이다.

### 2.3. 성과를 상태 기계로 옮기기(제안)

납품 이벤트를 월 또는 게임 내 계약 검토 주기 W로 모아서 다음 원시 성과를 기록한다. 아래는 TAKT가 선택하는 명시적 분모로, OEM의 proprietary Q1 산식과 같지 않다.

$$
OTD_W=\frac{\#\{\text{기한 내 완납된 계약/작지}\}}{\#\{\text{W 내 납기 도래한 계약/작지}\}},\qquad
PPM_W=10^6\frac{N_{\mathrm{nonconforming},W}}{N_{\mathrm{inspected},W}}.
$$

OTD는 0~1, 보고 시 ×100%; 미완료 납기 도래 계약도 분모에 남긴다. PPM의 분모는 검사 단위 수 [개], 분자는 불합격 단위 수 [개]이며 검사되지 않은 단위를 양품으로 간주하지 않는다. 실제 고객 PPM은 별도 정의를 따를 수 있다. 분모가 0이면 NA, 0% 또는 100%로 대체하지 않는다. 추가로 고객 라인 정지 발생 횟수/시간, 긴급 운송 건수/비용, 열린 시정조치, 검증된 시정조치, 데이터 갱신 시각을 보존한다. Ford와 Allison은 이런 유형의 여러 성과 항목을 사용하지만 아래 상태 기계/가중치의 근거는 제품 실험으로 채워야 한다. 출처: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-Scorecard-quick-reference-guide_June-2025-FINAL.pdf ; https://allisontransmission.bynder.com/m/7f771a4b4b503140/original/6449-supplier-quality-manual-2022-v12_digital_web.pdf .

| 상태 | 신규 계약 접근(제안) | 상승·하강 조건(제안) |
|---|---|---|
| 정상 | 적격한 정상 계약 | 반복적 저성과 또는 중대사건 → 관찰/제한 |
| 관찰 | 정상 계약과 소규모 일감, 필요시 위험 높은 건 제한 | 사전 명시 시정계획, 지속 불량 시 제한, 효과 확인 시 정상 |
| 제한 | 해당 NPC·품목·위험군의 신규 대형 계약 보류; 독립 NPC 및 기술적으로 적합한 저위험 일감 검토 | 봉쇄, 근본 원인 제거, 효과 확인, 필요자금 검증 후 시험적 복귀 |
| 시험 복귀 | 소량 검증 발주, 정산 이력 확인 | 성공 및 기준 달성 후 정상; 재실패 시 제한 |
| 중대 위반/불가 | 안전·품질·법적 금지 사항은 계약에서 제거, 게임 난이도로 우회 금지 | 실제 시정/인증 또는 새로운 합법적 경로 확보 전 해당 계약 잠김 |

고정 점수 한 번 차감 후 모든 NPC에게 전파하는 것이 아니라 품목·설비·NPC별 적용 범위를 추적한다. 중대한 위반의 차단은 별도 조건으로 둔다. 운영사 실제 사례의 단계적 구조 근거: Volvo p.95 및 Ford p.3 (상기 URL). 상태 수, 검토 주기, 해제 연속 성공 횟수 및 점수 가중치의 TAKT 직접 검증: **not found**.

### 2.4. 돈의 제약을 풀되 실패 비용을 감면하지 않는 실제 계약 금융

미국 연방 조달 규정 FAR Part 32(Contract Financing)는 비용에 기반한 기성금(progress payments)과 성과 기반 지급을 구분한다. FAR 32.501-1의 통상 비용 기반 기성금은 적격 계약 수행비용의 80%, 소기업 계약 85%이다. DFARS 232.501-1의 DoD 통상 기성금은 대기업 80%, 소기업 90%로 공개되어 있다. FAR 32.503-10은 예상 기성금/계약 가격으로 최소 정산 회수비율을 산정하는 예를 제공한다. FAR 32.1001은 실현 가능한 경우 계약상 동의한 성과 기반 지급을 선호하는 정책과 default 시 회수 가능성을 명시한다. 적용 제외·승인·특례가 있으므로 모든 산업 계약의 일반 보조금으로 해석하지 않는다. 출처: https://www.acquisition.gov/far/part-32 ; https://origin-www.acquisition.gov/far/32.501-1 ; https://www.acquisition.gov/dfars/232.501-1-customary-progress-payment-rates. ; https://origin-www.acquisition.gov/far/32.503-10 ; https://www.acquisition.gov/far/52.232-16 .

규정의 단순 산식(금액 단위 CU 또는 실제 계약 통화, 이율·회수비율 무차원):

$$
G_{\mathrm{expected}}=\alpha K_{\mathrm{eligible}},\qquad
\ell_{\min}=\frac{G_{\mathrm{expected}}}{V}.
$$

K_eligible은 예상 적격 수행 원가, V는 계약 가격, α는 승인된 기성률, G_expected는 예상 기성금, ℓ_min은 최소 정산 회수율. 공식 예시 K=2,000,000달러, V=2,200,000달러일 때 α=0.8이면 약 72.7%, α=0.85이면 약 77.3%로 제시된다. 문서의 실제 정산 비율 반올림 요구와 기타 보호 조항을 별도로 따를 필요가 있다. 출처: https://origin-www.acquisition.gov/far/32.503-10 .

중요한 차이: 기성금은 계약을 따내는 순간 무조건 주는 무료 돈이 아니다. 원가 발생 또는 검증된 성과 후 지급 조건이 있어야 하며 최종 대금과 중복 계산하지 않는다. §52.232-16 및 Part 32의 조건을 참조한다. 게임에서는 지급 단계의 시간, 검증 방식, 착수 자금과 자본 부족을 직접 모델링하는 대안이다. 80%는 실무 참고점이지 최적 게임 비율이 아니다. 실제 자동차 OEM의 보편 기성률 또는 일반적인 벌금 유예율: **not found**.

## 3. (b) 게임 운영사의 실제 구현 및 벤더 작업 흐름

### 3.1. CCP EVE Online — 평판에 따른 접근 등급과 하위 경로의 유지

Lead GM Carbon, 2024-10-30 갱신, CCP Games EVE Online Help Center, Standings. 해당 문서는 통상 레벨 1 NPC 에이전트(스토리라인 제외)는 모든 파일럿에게 접근 가능해야 한다고 설명하며, 상위 레벨에는 별도의 평판 조건을 둔다. 상대별·조직별·팩션별 평판과 파생 관계가 있다. 출처: https://support.eveonline.com/hc/en-us/articles/203217152-Standings .

| 에이전트 레벨 | 공식 문서의 최소 평판 점수 |
|---|---:|
| 1 | −10 |
| 2 | +1 |
| 3 | +3 |
| 4 | +5 |
| 5 | +7 |

상위 단계는 관련 평판 중 최대치를 이용하되 관련 값 중 하나라도 −2 이하이면 제한되는 조건을 함께 적용한다. 임무 실패 또는 동일 에이전트의 임무를 4시간 창 안에 두 번 거절하는 경우 평판 감소가 발생할 수 있다. 출처: 위 공식 Help Center. 이 수치는 2024년 설명의 EVE 내 구현 규칙이지 TAKT의 추천 숫자가 아니다.

공식 평판 계산을 다음처럼 표기할 수 있다.

$$
s^+=s+(10-s)i,\qquad
s^-=s+(-10-s)d .
$$

s는 기존 기본 평판 [무차원 점수], s⁺/s⁻는 갱신 점수, i,d는 해당 사건에 대한 상승·하락 비율 [0~1의 소수]. 공식 예시의 3% 상승일 때 s=−10이면 −9.4, s=0이면 0.3, s=5이면 5.15가 된다. 3% 하락이면 s=5에서 4.55이다. 3%는 설명용 예시이며 실제 모든 임무에 적용되는 계수는 not found. 문서에 따르면 거래 이력에는 실제 변화가 보이지만 비율 자체는 표시되지 않는다. 출처: https://support.eveonline.com/hc/en-us/articles/203217152-Standings .

이 공식의 수학적 함의(본 연구 유도): 같은 성공 갱신률 i>0이고 중간 실패가 없으면 n회 성공 후 s_n=10−(10−s_0)(1−i)^n. 목표 s*<10에 도달하는 최소 성공 횟수는

$$
n_{\min}=\max\left(0,\left\lceil
\frac{\ln[(10-s^*)/(10-s_0)]}{\ln(1-i)}
\right\rceil\right)
$$

(0<i<1, s_0<10; s_0≥s*이면 0). 예를 들어 s_0=−2에서 s*=1, i=0.03으로 고정하면 약 10회 연속 성공이 필요하다. 로그식의 계산 예이며 실제 게임의 회복시간이나 실제 임무 상승률은 아니다. 실패 재발, 관련 조직/팩션 차단, 이동·장비 제약에 따라 결과가 달라진다.

**실제 운영 변경의 교훈.** EVE Online Team, 2026-03-10, Standings & Awoxing Update는 신규 캐릭터가 경고 없이 경력 임무 완료로 파생 평판을 잃고 일부 진영 접근을 차단당할 수 있던 문제, 자동 승진이 부정적 결과를 낳던 문제를 서술했다. 경력 임무 및 승진에서 그러한 파생 평판을 제거했다고 공지했다. 또한 조직 평균에 의존한 적격성에서 개인이 매우 낮은 평판이어도 규칙의 목적을 피해가는 문제가 있었다고 설명했다. https://www.eveonline.com/news/view/standings-and-awoxing-update . 운영사의 직접 문제 보고이며, 패치 뒤 유지율 변화, 표본 수, 대조군, 평균 회복 기간은 **not found**. 즉 설계 목표와 전파 범위가 어긋나면 의도하지 않은 접근 제한 및 규칙 악용이 생길 수 있다는 운영 사례이지 인과 효과의 정량 증명은 아니다.

TAKT 제안: 정상적으로 완료한 계약·성장 행동 때문에 무관 NPC에게 경고 없는 페널티를 주지 않는다. 필요한 전파는 명시된 관련 계약 및 고객 관계에 국한하고, 개인/사업체/설비 성과를 분리한다. 하위 등급은 저위험·기술 적격 조건을 충족할 때 사용할 수 있도록 설계하되 수익과 시정의 의미를 유지한다. 성장 단계 영구 회수와 계약 제한을 별도 레버로 둔다. 적용 결과는 자체 플레이테스트로 검증한다(근거: 위 두 CCP 문서).

### 3.2. GIANTS Farming Simulator — 장비 보유와 일감 접근의 분리

GIANTS Software, 2021, Farming Simulator Academy 공식 안내는 계약 목록에서 자기 장비를 쓰거나 발주자가 제공하는 장비를 빌려 수행할 수 있다고 설명한다. 대여에는 비용이 있고 제공 계약은 시간에 따라 변한다. 출처: https://www.farming-simulator.com/newsArticle.php?country=dk&lang=en&news_id=285 ; https://farming-simulator.com/newsArticle.php?country=ro&lang=en&news_id=286 .

TAKT에서는 저위험 시험 발주에 발주자 보유 트럭/도구의 임시 사용, 소량 발주, 위탁 공정, 공유 장비와 같은 별도 경로를 시험할 수 있다. 장비의 직접 운전비, 대여료, 시간, 품질 위험은 유지한다. 실제 대여료 비율, 최저 순이익, 실패 후 전 상태에서 접근 가능한 확률, 동등 실패 플레이테스트: **not found**. 공식 설명은 대여가 가능하다는 구현 근거일 뿐 페널티 이후 실제 회복 효과에 대한 검증은 아니다.

### 3.3. Urban Games Transport Fever 2 — 경제 난이도의 독립 설정

Urban Games, Transport Fever 2 Wiki, Company and Finances 및 Free Game(웹 매뉴얼, 페이지 날짜 일부 미기재)는 초기 회사 대출, 월별 이자, 500,000 게임 달러 단위의 대출·상환 및 현재 연도에 따른 대출 한도를 설명한다. 난이도 설정은 금융 측면에서 차이가 있고, 고급 설정에서 대출 최대액·이자·차량/인프라 투자·유지비를 조정할 수 있다. 샌드박스/무비용 옵션은 일반 진행 규칙과 구별한다. 출처: https://wiki.transportfever2.com/gamemanual/companyandfinances.html ; https://wiki.transportfever2.com/gamemanual/freegame.html .

이는 고정 물리 모델과 플레이 편의를 위한 금융 설정을 구성상 분리하는 실무 선례이다. 예컨대 게임의 대출 단위 500,000을 현실 물류사의 필요 대출 규모로 사용하지 않는다. 현재 모든 난이도별 월 이자 정확한 수치, 부채 상태별 이탈 및 회복 효과는 **not found**. 외부 원문 별도 열기는 캐시 실패했으며 공식 검색 본문에 확인된 범위만 기술했다.

### 3.4. 게임 경제·실험 벤더 — 모델 검토와 실제 플레이 관측은 다른 단계

| 벤더/문서 | 공개 기능 | TAKT 실무 적용 제안 |
|---|---|---|
| Machinations, What is Machinations / Play modes (웹 문서, 날짜 미기재) | 자원·흐름·불확실성의 모델화, 다회 Forecast, 결과 분포와 시나리오 비교, CSV 내보내기 등을 설명 | 현금·평판·계약 그래프를 게임 실행과 별개로 미리 스트레스 시험. 클릭 기반 실제 플레이와 자동 실행을 동등한 인간 행동으로 간주하지 않음. https://machinations.io/docs/what-is-machinations-systems-simulation-tool ; https://machinations.io/docs/play-modes |
| GameAnalytics, JSON Schemas / Event Types (웹 문서, 날짜 미기재) | Progression 상태와 시도 횟수, Resource 자원 흐름 및 양, Design 사용자 정의 사건 | 계약 Start/Fail/Complete 및 현금 source/sink, 독립 회복 이벤트 계측. 단순 레벨 실패 수로 계약 전멸을 계산하지 않음. https://docs.gameanalytics.com/products-and-features/pipeline-iq/data-export/json-schemas/ ; https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/event-types-introduction/ |
| Microsoft PlayFab, Experiments (2025-05-01 갱신 표기) | 대상 사용자 분할 무작위 실험, 변형 ID, 스코어카드, 할당 비율 불일치 탐지 | 실험 팔별 규칙 설정과 데이터 버전 기록, 동시 충돌 실험 방지. https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/ |
| Microsoft PlayFab, Experiments Best Practices and Recommendations | SRM(Sample Ratio Mismatch)을 데이터 품질 이상으로 취급, 처리군 크래시·계측 손실 등 조사 | 실패 직후 끊긴 세션을 조용히 제외하지 않는다. SRM 원인 미해결 상태에서 효과 판정 금지. https://learn.microsoft.com/en-gb/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys |
| Valve, Steamworks Testing On Steam | 별도 Playtest 앱으로 외부 참가자의 접근을 관리 | 개발판과 배포판 분리, 동의받은 실패 스냅숏 실험 모집. https://partner.steamgames.com/doc/store/testing?language=english |

벤더 문서의 기능 설명은 실제 사용 사례이지 그 벤더 도구로 특정 페널티의 플레이어 효과가 검증되었다는 의미가 아니다. TAKT는 외부 벤더를 도입하지 않고도 동일한 계측 구조를 자체 구현할 수 있다(제안). Forecast·자체 시뮬레이션은 사람의 위험 인지나 경로 탐색 행동을 입증하지 못한다. 직접적인 업계 사용 비율 또는 해당 설계의 정량 A/B 결과: **not found**.

## 4. (b)(c) 현금흐름·평판·계약 접근을 연결하는 적용 모형과 숫자의 전이

### 4.1. 계약 자금과 손실 보전의 분리

실제 실패 실비 X와 추가 게임 페널티 P는 모든 팔에 동일하게 차감한다. 현금 C_0^−는 실패 직전, C_0^+는 직후 [CU]이고 C_0^+=C_0^−−X−P로 시작한다(이번 비교에서 유예 없음). 차이는 계약의 수행 경로에서 생긴다.

계약 j의 시작 이후 시점 k=0…L_j, 누적 비용 K_{jk} [CU], 누적 선급·기성금 G_{jk} [CU], 계약 완료 시 받을 보상 V_j [CU], 실패 시 계약상 추가 부담 F_j [CU]를 정의한다. 기존 확정 지급금·기존 채무도 시간에 맞춰 포함해야 한다. 단일 계약의 최소 자체 자금 후보는

$$
B_j=\max_{0\le k\le L_j}[K_{jk}-G_{jk}]_+ .
$$

[x]_+=max(x,0). 이는 지급 순서를 반영한 최대 순현금 유출이다. 어떤 지급을 받으려면 먼저 비용을 내거나 검사 통과가 필요할 수 있으므로, k는 실제 비용/지급 이벤트 순서를 보존한다. 현재 현금 C_t와 확정 이용 가능 신용한도 L_t(다른 계약에 약정한 자금 제외)가 B_j 이상일 때만 그 계약의 금융 적격성을 인정하는 단순 기준을 사용한다. 복수 계약은 개별 B_j를 단순 합산하는 대신 공유 시점의 전체 유출·유입을 검사한다. 기성금 정산 원리의 실무 근거: https://www.acquisition.gov/far/52.232-16 ; https://origin-www.acquisition.gov/far/32.503-10 . 위 최대 유출 산식은 본 연구의 현금 제약 정의이다.

예를 들어 계약의 비용을 두 단계 a,b [CU]로 나눠 첫 a 지급 후 검증된 기성금 g=αa를 받고 b를 지급한다면, 최소 현금 B=max(a,a+b−g), 성공 최종 정산액 V−g이다. 실패 시 기성금 g를 반환하고 계약상 비용 F를 지불한다고 가정하면 전체 현금 변화는

$$
\Delta C_{\mathrm{success}}=V-a-b,\qquad
\Delta C_{\mathrm{fail}}=-a-b-F .
$$

결국 기성금은 현금의 타이밍을 바꾸지만 성공/실패의 총손익을 바꾸지 않는다. 양의 기대 마진을 확인하기 위한 단순 수식(다른 수익·비용이 없는 경우)은

$$
M_j=p_j V_j-a_j-b_j-(1-p_j)F_j.
$$

p_j는 계약 수락 시점 추정 성공확률 [0~1], M_j는 계약 1건당 기대 순현금 손익 [CU/건]. 실제 제품은 원인별 실패 시 비용과 부분 인수 보상, 설비 점유 기회비용, 미수금 지급 위험 등을 반영한다. 추정 p_j는 미래 난수를 쓰지 않고 과거 관측과 공개 상태에서 계산한다. 수익 양수가 반드시 단기 현금 안전을 뜻하지 않으며, 복구 계약의 공급이 무한해도 M_j≤0이면 건강한 수익 회복 경로가 아니다. 이는 정의로부터의 함의이다. 실제 FAR 기성률의 게임 최적값, 정확한 TAKT 성공률/수익률: **not found**.

### 4.2. 실무 수치와 전이 가능성

| 보고된 값 | 분모/조건 | TAKT 전이 판정 | 원문 URL |
|---|---|---|---|
| FAR 80%, 소기업 85%; DoD 80%, 소기업 90% | 적격 계약 수행비용, 조달 규정 적용 계약 | 지급구조 참고만; 벌금률·상환률 아님 | https://www.acquisition.gov/far/part-32 ; https://www.acquisition.gov/dfars/232.501-1-customary-progress-payment-rates. |
| Ford Q1 <85점, 지속 8주 | 특정 사이트 성과, 상태 및 예외 조건 존재 | 지속 악화·중대 예외 구조 참고; 점수 척도/기간 전용 금지 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-Scorecard-quick-reference-guide_June-2025-FINAL.pdf |
| Volvo 24h·48h·10근무일·20근무일, 월별/3개월 이동 | 품질 이슈 대응 단계와 월간 공급사 성과 | 조치 단계 및 검증 시간 분리; 게임 시간 배율은 새로 측정 | https://www.volvogroup.com/content/dam/volvo-group/markets/master/suppliers/our-supplier-requirements/supply-partner-quality-assurance.pdf |
| Allison ≥90%, 61–89.9%, 0–60%; 14달력일·6주 | 항목별 성과표, 비용 청구 답변/합의 | 점수별 경고 및 이의 절차 참고; 실제 손해액 비율 아님 | https://allisontransmission.bynder.com/m/7f771a4b4b503140/original/6449-supplier-quality-manual-2022-v12_digital_web.pdf |
| EVE −10,+1,+3,+5,+7; −2 차단 조건; 4시간 | 에이전트 접근 점수 및 거절 창; 2024 도움말의 범위 | 상·하위 계약 분리, 명시된 조건. 점수/시간 자체는 게임별 값 | https://support.eveonline.com/hc/en-us/articles/203217152-Standings |
| EVE 예시 3% | 평판 상·하한까지 남은 거리의 3%, 설명용 | 실제 임무 평균 변화율 또는 TAKT 보정값 아님 | https://support.eveonline.com/hc/en-us/articles/203217152-Standings |
| Transport Fever 2 $500,000 | 게임 대출/상환 단위 | 게임 자본·가격 척도에 의존, 현실 비용 아님 | https://wiki.transportfever2.com/gamemanual/companyandfinances.html |
| 저자본 일감의 적정 보상 할인·수량·기성금 비율 | TAKT 맵·초기 자본·기술 제약·계약 수익성 조건 | **not found**, 플레이 실험 변수 | 직접 비교 원문 not found; 구현 참고 https://farming-simulator.com/newsArticle.php?country=ro&lang=en&news_id=286 |
| 실패 후 회복시간 목표, 계약 전멸 허용률, 평판 손실률, 벌금 대비 현금 비율 | 동일 실패 노출 플레이어 집단; 난이도와 장르별 | **not found**. 보편적 최적 범위 주장 불가 | 직접 근거 not found; 평가 틀 https://www.iso.org/standard/63500.html ; https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/ |

정규화해서 탐색할 제안 레버는 P/C_0^−(실패 전 유동성 대비 추가 페널티), B_entry/C_0^+(실패 직후 현금 대비 저위험 계약 자금), 기성금 지급 지연/통상 회전주기, 정상 계약 순이익 대비 저위험 계약 순이익, 평판 기준까지 거리/평균 성공 갱신량이다. 분모가 0이면 NA 및 별도 무자본 상태로 분류한다. 모든 비율이 단순히 작을수록 좋다고 가정하지 않는다. 위 실무 수치는 각 레버의 메커니즘 참고일 뿐 테스트 범위의 직접 실증 근거는 **not found**.

## 5. (d) 공개 검증 자료 — 재현할 수 있는 것과 없는 것

직접 필요 자료: 동일 또는 매칭된 계약 실패 전 상태, 실제 손실·게임 페널티, NPC별 평판, 공개/차단 계약과 조건, 결정 당시 가용 현금 및 지급 일정, 실패 후 시간순 행동 및 계약 성공·실패, 종료와 재시작, 정책 배정 ID를 갖춘 사람 플레이테스트. 위 조건을 함께 충족하는 공개 공장/물류/경영 게임의 정책별 매칭 실패 자료는 **not found**. 공개 매뉴얼의 규칙, 플랫폼의 수집 도구, 타 장르 리플레이를 이런 자료와 동등하게 취급하지 않는다.

| 자료 / 공개 원문 | 관측 범위·접근 조건 | 사용 가능 부분 | 결손 |
|---|---|---|---|
| Białecki, A.; Jakubowska, N.; Dobrowolski, P.; Białecki, P.; Krupiński, L.; Szczap, A.; Białecki, R.; Gajewski, J. (2023), Scientific Data 10:600, SC2EGSet | 2016–2022 e스포츠 대회 리플레이; Data Records에 55대회, 18,309 처리 경기, 최종 17,895 파일이라고 보고. 초록의 17,930 파일 표기와 차이가 있으므로 동일 분모로 합산하지 않는다. 처리 데이터 CC BY 4.0, 원 리플레이는 Blizzard EULA와 AI/ML 라이선스 조건 별도. DOI 공개. | 시간순 게임 상태와 자원 지표, 리플레이의 버전별 처리·검증 방식. | 상위 경쟁 플레이어 편향, 버전 차이, 누락·손상 가능성. 현금·NPC 계약·정책별 동일 실패 처치 없음. 원문 https://doi.org/10.1038/s41597-023-02510-7 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10491788/ ; 데이터 https://doi.org/10.5281/zenodo.5503997 ; API https://github.com/Kaszanas/SC2_Datasets |
| Gong, W.; Lim, E. P.; Achananuparp, P.; Zhu, F.; Lo, D.; Chua, F. (2012), SMU Research Data, Starcraft II in-game action lists / IEEE CIG | 공개 리플레이에서 추출한 1,732 행동 로그; 저장소가 ZIP 다운로드 안내. 명시 재사용 라이선스는 확인한 페이지에서 not found. | 행동 순서 추출·반복 시도 계측 설계 참고. | 실패 매칭 또는 금융·NPC·계약 가능 집합을 포함하는 자료가 아님. 재분석/다운로드 미실행. https://ink.library.smu.edu.sg/researchdata/18/ ; https://doi.org/10.1109/CIG.2012.6374150 |
| Ford 공개 감사 가이드 및 Volvo 매뉴얼 | 공개 문서. Ford 실제 Supplier Portal은 ID/비밀번호 필요, Volvo 성과표는 공급사 포털 제공 | 상태/시정 절차와 측정 구조 | 개별 공급사의 실패 후 현금·수주 시간열 및 인과 비교 자료 not found. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-Scorecard-quick-reference-guide_June-2025-FINAL.pdf ; https://www.volvogroup.com/content/dam/volvo-group/markets/master/suppliers/our-supplier-requirements/supply-partner-quality-assurance.pdf |
| CCP 공개 도움말·운영 공지 | 공개 열람; 플레이어별 로그 및 패치 실험 분모는 공개 문서에서 not found | 계약 등급, 평판 갱신, 문제 발생의 운영사 보고 | 동일 실패 전후 무작위 대조군·회복 기간·전멸 비율 not found. https://support.eveonline.com/hc/en-us/articles/203217152-Standings ; https://www.eveonline.com/news/view/standings-and-awoxing-update |
| Steam Playtest, GameAnalytics, PlayFab | 개발자가 게임/계측을 구성해야 하는 플랫폼 기능. 임의 타사 게임의 원자료 공개 제공이 아님 | 자체 수집·배정·검증 실험의 운영 경로 | 해당 연구 질문을 충족하는 공용 로그·라이선스 not found. https://partner.steamgames.com/doc/store/testing?language=english ; https://docs.gameanalytics.com/products-and-features/pipeline-iq/data-export/json-schemas/ ; https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/ |

SC2EGSet은 데이터 레코드 설명 및 Zenodo DOI 접근을 확인했고 실제 압축 파일 다운로드·플레이 재분석은 하지 않았다. SC2 원자료 권리·재배포 조건은 별도로 확인해야 한다. 본 보고서는 기존 일반 조사에서 이미 사용한 공개 실험 데이터 대신 새로운 보조 자료를 소개하되, 실무적으로 필요한 사람 검증의 결손을 채운 것처럼 주장하지 않는다.

## 6. (e) 재현 가능한 비교 — 페널티는 고정, 지급 시점 및 계약 접근만 변경

### 6.1. 목표와 지표

후보 가설: 동일 실패 비용 아래 저위험 계약을 선택할 수 있게 하고 착수 후 검증된 지급을 일부 앞당기면 회복 기간과 실행 가능한 계약 전멸률이 감소할 수 있다. 그러나 해당 계약의 기대 마진이 음수이거나 현금 지급이 너무 늦으면 실패할 수 있다. 이 가설은 EVE·GIANTS·FAR의 구조에서 착안했을 뿐이며 효과의 직접 증거는 not found. 출처: https://support.eveonline.com/hc/en-us/articles/203217152-Standings ; https://farming-simulator.com/newsArticle.php?country=ro&lang=en&news_id=286 ; https://www.acquisition.gov/far/part-32 .

실패 전 상태 s_0와 외생 사건 스트림을 같은 seed에서 공통 사용한다. H는 추적 창 [일], T_i는 최초 회복 조건 충족까지 경과 일수(회복하지 못하면 ∞), N은 모든 배정 실패 에피소드 수. P_empty와 P_struct는 각각 회복 전 순간 전멸, 구조적 잠김의 확률 추정치다.

$$
\widehat P_{\mathrm{empty}}(H)=
\frac{1}{N}\sum_{i=1}^{N}{\bf1}
[\exists t\le H,\ t<T_i:\ n_i(t)=0],
$$
$$
\widehat P_{\mathrm{struct}}(H)=
\frac{1}{N}\sum_i{\bf1}[\text{H 내 회복 이전 구조적 잠김}],
\qquad
\overline{T_H}=\frac{1}{N}\sum_i\min(T_i,H),
$$
$$
\widehat P_R(H)=\frac{1}{N}\sum_i{\bf1}[T_i\le H].
$$

단위는 확률 0~1(표 ×100%), 제한 평균 미회복 기간 [일/에피소드]. 구조적 잠김이나 포기를 회복 성공 사례에서 제외하고 성공자 평균만 보고하는 방식을 피한다. 사람 테스트에서 관측 중단이 있으면 완전 관측의 위 단순 추정식을 그대로 적용하지 않고, 중단 사유별 경쟁 사건 및 검열을 사전 지정한다(기존 일반 보고서의 통계 정의 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md). 별도로 실제 플레이 분, 정상 계약 재수락, 페널티 잔존, 순자산, 고의 실패 유인, 전략 수정 여부를 측정한다. 지표는 ISO 9241-11의 사용 맥락·결과의 구분을 활용한 제안이지 해당 ISO가 규정한 게임 지표가 아니다. https://www.iso.org/standard/63500.html .

### 6.2. 실제 실행한 축약 합성 시험

이번 보고서가 생성한 수치이며 외부 계수는 **not found**. 아래 Python 코드를 실제로 실행하였다. 개발 사례와 별도 스트레스(합성 held-out) 사례 입력을 코드에 함께 지정하고 다른 시드 집합으로 평가했다. 독립 연구자 봉인이나 외부 플레이어 held-out는 아니다. 코드와 결과가 출처인 자체 단위 시험이다. 보고서 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt-practice.md .

비교 팔:

| 팔 | 평판 무관 저등급 계약 제공 | 첫 수행 비용 검증 후 80% 기성 지급 | 최초 실패 비용 |
|---|---|---|---|
| B0 가상 기준 | 아니오 | 아니오 | 전액, 공통 |
| B1 접근 | 예 | 아니오 | 전액, 공통 |
| B2 자금 | 아니오 | 예 | 전액, 공통 |
| B3 결합 | 예 | 예 | 전액, 공통 |

실제 현행 TAKT 기준판과 같다는 뜻은 아니다. 네 팔 모두 현금 차감, 평판 초기 하락, 후속 실패 비용이 동일 규칙이며, 공급 계약 접근 및 지급 시점만 변화한다. 기성금 80%는 FAR의 비용 기반 기성금 숫자에서 착안한 합성 예시다. 본 코드는 월별 지급 등 FAR 실제 법적·계약상 구현을 모사하지 않고 게임 내 즉시 검증 기성금으로 단순화한다. 출처: https://www.acquisition.gov/far/part-32 .

| 입력 | DEV 개발 | HOLD 별도 스트레스 |
|---|---|---|
| 실패 전 현금 C0 [CU], 동일 확률 추출 | 50,65,80,95 | 동일 |
| 실패 전 평판 s, 동일 확률 추출 | 0,2,4 | 동일 |
| 최초 실비 X [CU] | 20 | 30 |
| 최초 추가 벌금 P [CU] | 15 | 15 |
| 정상 일감 (a,b,V,p,지급 지연 일) | (20,25,65,0.90,1) | (25,35,84,0.75,3) |
| 저등급 일감 (a,b,V,p,지급 지연 일) | (8,15,34,0.90,1) | (12,22,47,0.65,3) |
| 정상 계약 평판 기준 | 1 | 1 |
| 후속 실패의 추가 정산 부담 F [CU/건] | 5 | 5 |
| 지평 H [일] | 12 | 12 |
| 시드 | 0–1999 | 2000–3999 |

모든 숫자는 가상 입력으로 출처는 아래 코드이다. 최초 및 후속 실패 평판 하락은 하한까지 거리의 10%, 성공 상승은 상한까지 거리의 5%(EVE 형태 차용, 비율은 임의 제안). NPC 1개, 매일 같은 계약 제안, 장비와 안전 조건 충족, 정상 계약을 우선하는 단일 스크립트 정책, 하루 최대 한 신규 계약, 열린 미수금이 있어도 다른 계약을 시작할 수 있다고 가정. 생산 결과는 당일 확인되고 수금/실패 정산은 정해진 일 뒤 이루어진다. 기성금은 첫 비용 이후 즉시 검증 지급, 정수 CU 내림. 실패 시 기성금 회수와 F 정산은 지급 기일에 이뤄진다. 계약의 기대 마진 M>0도 요구한다. p는 해당 가상 계약의 알려진 확률이지 미래 성공 난수는 아니다. 선행 자금은 실제 C로 검사한다.

회복은 C≥실패 전 C0, 정상 계약 재접근 가능, 확정된 음수 미정산금 없음의 동시 만족. 양수 미정산금은 남아 있을 수 있다. 전멸은 회복 전에 모든 신규 계약이 불가능한 하루의 발생이다. 구조적 잠김은 전멸 상태에서 예정 양수 정산이 없고(시장 제안 고정, 외부 금융/자산 매각/무료 수익 없음이라는 모델 가정), 이후에도 이 상태를 바꿀 수 없을 때만 표시한다. 현금이 부족하지만 미래 양수 정산이 있으면 기다릴 수 있다. 실제 맵에는 다른 경로가 있을 수 있으므로 이 단순 판정기를 그대로 쓰지 않는다.

재현 코드(표준 Python 3):

~~~python
from random import Random
from statistics import mean
H=12
ARMS={'B0':(False,False),'B1':(True,False),
      'B2':(False,True),'B3':(True,True)}
# (cash choices, standing choices, physical loss,
#  (first cost, second cost, price, success probability, delay)
#  for normal and entry contracts)
DEV=([50,65,80,95],[0,2,4],20,
     (20,25,65,.90,1),(8,15,34,.90,1))
HOLD=([50,65,80,95],[0,2,4],30,
      (25,35,84,.75,3),(12,22,47,.65,3))

def run(seed, case, arm, trace=False):
    entry,fin=ARMS[arm]
    cs,ss,loss,normal,starter=case
    rng=Random(seed)
    c0=rng.choice(cs); s=rng.choice(ss)
    u=[rng.random() for _ in range(H)]
    c=c0-loss-15; s+=(-10-s)*.10
    pending=[]; empty=False; log=[]
    def terms(j):
        a,b,v,p,d=j
        g=4*a//5 if fin else 0
        return a,b,v,p,d,g
    def eligible(j):
        a,b,v,p,d,g=terms(j)
        return c>=a and c-a+g>=b and p*v-(a+b)-(1-p)*5>0
    for t in range(H+1):
        due=sum(x for day,x in pending if day==t)
        c+=due
        pending=[(day,x) for day,x in pending if day>t]
        n=s>=1 and eligible(normal)
        e=entry and eligible(starter)
        if c>=c0 and n and not any(x<0 for _,x in pending):
            log.append((t,c,round(s,3),due,'recover',tuple(pending)))
            return (t,empty,False,True,log)
        if not(n or e):
            empty=True
            if not any(x>0 for _,x in pending):
                log.append((t,c,round(s,3),due,'lock',tuple(pending)))
                return (H,empty,True,False,log)
        if t==H: break
        if not(n or e):
            log.append((t,c,round(s,3),due,'wait',tuple(pending)))
            continue
        a,b,v,p,d,g=terms(normal if n else starter)
        c-=a+b-g
        ok=u[t]<p
        s+=(10-s)*.05 if ok else (-10-s)*.10
        pending.append((t+d,(v if ok else -5)-g))
        log.append((t,c,round(s,3),due,
                    ('N' if n else 'E')+('+' if ok else '-'),
                    tuple(pending)))
    return (H,empty,False,False,log)

for name,case,seeds in [('dev',DEV,range(2000)),
                        ('hold',HOLD,range(2000,4000))]:
    for arm in ARMS:
        out=[run(i,case,arm) for i in seeds]
        print(name,arm,'T',mean(x[0] for x in out),
              'empty',sum(x[1] for x in out),
              'lock',sum(x[2] for x in out),
              'recover',sum(x[3] for x in out))
for seed in range(2000):
    a=run(seed,DEV,'B0'); b=run(seed,DEV,'B3')
    if a[2] and b[3]:
        print('trace',seed,a,b);break
~~~

같은 seed에서는 초기 현금과 평판 및 매일의 난수 u_t가 동일하다. 선택한 계약의 p가 다르면 u_t<p 조건이 달라진다. 하루 단위 이벤트 스트림을 고정하므로 계약 선택 후 난수 호출 개수가 달라져도 뒤의 스트림이 어긋나지 않는다. 이는 제품의 실제 이벤트별 난수 관리까지 검증한 것은 아니다.

실행 결과(각 사례·팔 2,000 에피소드, 확률의 분모는 2,000; 구조적 잠김은 순간 전멸의 부분집합):

| 사례 / 팔 | 제한 평균 미회복 일 | 순간 전멸 건 / % | 구조적 잠김 건 / % | 회복 건 / % |
|---|---:|---:|---:|---:|
| DEV B0 | 10.5350 | 1,707 / 85.35 | 1,707 / 85.35 | 293 / 14.65 |
| DEV B1 | 6.8275 | 769 / 38.45 | 769 / 38.45 | 1,225 / 61.25 |
| DEV B2 | 9.7900 | 1,554 / 77.70 | 1,554 / 77.70 | 446 / 22.30 |
| DEV B3 | 6.6075 | 716 / 35.80 | 716 / 35.80 | 1,276 / 63.80 |
| HOLD B0 | 12.0000 | 2,000 / 100.00 | 2,000 / 100.00 | 0 / 0.00 |
| HOLD B1 | 12.0000 | 2,000 / 100.00 | 2,000 / 100.00 | 0 / 0.00 |
| HOLD B2 | 11.6940 | 2,000 / 100.00 | 1,898 / 94.90 | 102 / 5.10 |
| HOLD B3 | 11.6940 | 2,000 / 100.00 | 1,898 / 94.90 | 102 / 5.10 |

모든 결과는 위 코드가 생성한 가상의 정책 비교이며 실제 플레이어가 2,000명이라는 뜻이 아니다. DEV에서 B3−B0의 순간 전멸 차이는 −49.55%p, 제한 평균 미회복 기간 차이 −3.9275일이다. B1 대비 B3의 추가 개선은 −2.65%p 및 −0.22일에 그친다. HOLD에서 순간 전멸은 100% 그대로, 구조적 잠김만 5.10%p 감소한다. 복구에 성공해도 한때 계약이 전부 닫힐 수 있음을 보여준다. 절대 위험과 회복률 모두 좋지 않아 후보의 자동 채택을 거부해야 한다. 단지 모형 가정이 바뀌면 결론이 달라질 수 있다는 재현 예제이다.

계산으로 원인을 확인할 수 있다. DEV 저등급 계약 M=0.90×34−8−15−0.10×5=7.1 CU/건. HOLD 저등급 계약 M=0.65×47−12−22−0.35×5=−5.2 CU/건이므로 모든 팔에서 M>0 제약을 통과하지 못한다. HOLD 정상 계약은 M=1.75 CU/건에 그치고 지급 지연은 3일이다. B3의 접근 경로는 이름만 존재하고 실제 생존 경로는 아니다. 모든 수식은 §4 및 코드에서 직접 계산된다. HOLD B2와 B3가 같은 것은 버그로 판정하지 않고 이 적격성 조건에서 저등급 계약이 선택 불가능한 결과로 설명한다.

실제 궤적 예(DEV seed 1, 실패 전 현금 65 CU, 실패 전 평판 4; 실패 후 30 CU와 2.6점):

| 시각 | B0 | B3 |
|---|---|---|
| day 0 결정 | 정상 최소 자금 45 CU 부족; 다른 계약 없음. 현금 30, 잠김 | a=20, b=25, g=16. 최소 자금 29 CU 충족. 정상 성공 후 현금 1, 미수금 49, 평판 2.97 |
| day 1 | 구조적 잠김 유지 | 49 수금 후 정상 계약 재성공; 현금 21, 미수금 49, 평판 3.321 |
| day 2 | 미회복 | 49 수금, 현금 70, 평판 3.321, 회복 조건 충족 |

이는 실제 게임 플레이테스트 궤적이 아니라 동일 실패 스냅숏에서 후보 구조만 바꾼 코드 출력이다. 실패 비용 35 CU를 두 팔 모두 부담했고, 기성금은 성공 계약에서 최종 보상과 상계했다. 지급 시점이 바뀌어 가능해진 선택이지 실제 실패가 없어진 것은 아니다.

### 6.3. 실험을 실제 플레이 결과에 연결하기

실무 제품에서의 검증 계획(제안, 이번 보고서에서는 실행하지 않음):

1. 현행 배포판의 페널티·평판·계약 규칙, 맵 버전, NPC 관계, 지급 순서 및 규칙 버전을 읽어 baseline으로 봉인한다. 기존 제품이 이미 일부 접근/기성 규칙을 갖고 있으면 이를 임의 제거하지 않는다.
2. 훈련용 맵의 동일 실패 직전 상태를 복제한다. 실패 실비, 품질·납기 결과, 계약 위반 및 최초 추가 벌금을 고정한다. B0에 비행동적 계측만 추가하여 기존 결과와 같음을 확인한다. 독립 레버로 접근 등급, 대여 가능, 기성 지급, 시정 재평가, UI 안내를 절제 시험한다.
3. 홀드아웃은 튜닝에 쓰지 않은 실제 맵 전체 및 계약 생성 시드, 저자본, 낮은 평판, 기성금 지급 지연, 장비·재고 결손, 반복 실패, 공급 희소 상황을 조합한다. 시나리오 해시 및 판정식을 사전에 봉인한다. 별도 운영 모드/초보·숙련 층을 구분하고 결과를 보며 조정한 사례는 더 이상 held-out로 부르지 않는다.
4. 실제 사람 대상: 동일한 교육과 실패 사건 후 무작위로 규칙을 배정한다. 참가자는 해당 시점 UI에 표시된 정보만 사용한다. 스크립트 실패의 재현성과 실제 자유 플레이에서 발생한 실패의 외적 타당성을 따로 검증한다. 실험 팔 ID, 앱 빌드, 배정/노출 시점, 기록 누락 여부를 유지한다. 플랫폼 운영 선례: https://partner.steamgames.com/doc/store/testing?language=english ; https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/ .
5. 외생 사건은 같은 스냅숏의 시뮬레이션 팔 간 공통 스트림으로 사용하되 사람 간 행동은 동일 난수·동일 경로로 강제하지 않는다. 사람 실험은 배정 단위의 결과를 비교하며 동일 사람의 반복은 군집으로 분석한다.
6. 회복 시간을 시뮬레이션 일, 실제 플레이 분 두 방식으로 저장한다. 관측 창은 실제 계약 지급·갱신 주기에 맞게 사전 정의하고, H 종료 직후 잠김이 이동하는지 더 긴 스트레스 창으로 확인한다. 난이도·성장·맵·NPC 구조로 층화한다.
7. 실패 직후 세션 종료·재시작·크래시·계측 누락은 별도 종단 이벤트를 남긴다. 처리군이 로그를 더 많이 잃으면 회복자만 관측하는 편향이 생길 수 있다. PlayFab SRM 검토 규칙을 참고한다. https://learn.microsoft.com/en-gb/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys .

### 6.4. 계측 스키마와 품질 관리

아래 이벤트 명칭/필드는 제안이며 실제 GameAnalytics 이벤트 스키마를 그대로 복제하지 않는다. 자원 흐름, 진행 시도, 게임 특수 이벤트의 구분은 GameAnalytics 공개 스키마 참고: https://docs.gameanalytics.com/products-and-features/pipeline-iq/data-export/json-schemas/ .

| 이벤트 | 필수 필드 예 | 산출 지표 |
|---|---|---|
| assignment / exposure | 익명 participant_id, episode_id, arm, map_id/hash, build, config_hash, seed, 시각 | 할당/노출 인원 및 SRM |
| failure | failure_id, contract_id, cause, severity, cash_before, physical_loss, contractual_charge, extra_game_penalty, score_before_after, 관련 NPC | 매칭 실패 기준 |
| contract_offer / eligibility | offer_id, npc_id, tier, visible, 가격, 납기, 선행비용, 지급 조건, 기술·현금·평판·기대마진 적격 여부, 차단 사유 | n(t), 순간 전멸, 원인 |
| accept / decline / decision | 선택 계약, 선택하지 않은 표시 대안, 의사결정 시점, 당시 정보 hash, 지연·취소 | 위험 인지 및 행동 |
| resource / settlement | CU, source/sink, 거래 원천 ID, 기성금, 수금 예정·실제 시각, 회수액, 미수/채무 | 유동성·총손실·중복 정산 |
| corrective_action / verify | 사건 ID, 조치, 증빙, 결과, 적격 해제 사유, 검증시각 | 재접근 시간, 시정 성공 |
| recovery / end / quit / restart | 상태·현금·정상 계약 가능 여부·실제 경과 분·시뮬레이션 틱, 종료 사유 | 회복시간·잠김·중단 |

분모 감사: 계획 팔별 배정 확률 π_a, 전체 배정 N, 실제 관측 배정 n_a라면 품질 검사 후보는

$$
\chi^2=\sum_a\frac{(n_a-N\pi_a)^2}{N\pi_a}.
$$

n_a,N은 인원수(또는 사전 정의한 배정 단위)이고 π_a는 무차원. 충분한 기대도수/독립 배정 및 고정된 설계에서 쓰는 일반적인 Pearson 검사 형태이며 이 수식을 PlayFab의 내부 구현과 동일하다고 단정하지 않는다. 할당과 노출, 기록 도착을 별도로 검사하고 유의한 불일치의 원인을 해결한다. 벤더 근거: https://learn.microsoft.com/en-gb/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys . 처리군 중단 자체가 제품 효과일 수 있으므로 무조건 제외하지 않는다.

실험 표본수 및 통계적 합격 기준은 실제 파일럿의 변동과 사전 합의된 최소 중요 효과로 산정한다. 플레이어별 현금·접근·회복 지표의 분모를 배정 실패 에피소드로 고정한다. 시뮬레이션은 같은 시드의 대응 차이와 불일치 쌍을 보고하고, 사람 실험은 배정·군집에 맞는 불확실성 추정을 사용한다. 개발용 및 실제 보류 케이스 결과를 별도 표시. 세션 길이·유지율만 증가한 것을 건전한 회복이라 판정하지 않는다. 근거: https://www.iso.org/standard/63500.html ; https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/ ; 기존 통계 참고 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md .

### 6.5. 채택·무효화 규칙

아래는 제품 소유자가 결정할 판정 계약의 구조이며 숫자 기준은 미확정이다.

- 일차: 회복 전 전체 실행 가능 계약 전멸률과 제한 평균 미회복 시간의 B3−B0 차이 및 불확실성. 전멸 절대 허용 상한 ε와 최소 개선 폭, 회복기간 개선 폭은 사전 합의; TAKT에서 검증된 수치 **not found**.
- 안전: 정상적인 실비, 계약 책임, 품질·법적 제한이 없어지지 않을 것. 현금만 좋아지고 순자산 또는 확정 채무가 악화되거나 지급을 늦춰 H 밖에 몰아넣으면 기각.
- 도전: 정상 계약의 기회비용, 실패 조건부 최종 순손실, 재수행 시간, 전략 변경, 실제 선택의 위험·도전 평가를 별도 측정. 고의로 반복 실패하고 기성금을 받는 정책이 정직한 계약 수행보다 유리하면 무효. 기성금 지급 후 실패/취소/품질 불합격/재시작의 회수 및 중복 지급 테스트 필요.
- 실질 접근: 저위험 일감이 UI에는 있으나 물리·현금·시간·수익 제약상 수행 불가하면 기각. 특히 위 HOLD에서 M_entry<0이면 접근 규칙만 바꾸어 효과가 있다는 강한 주장은 이미 반례가 생겼다.
- 일반화: 한 맵의 평균만 개선되고 미사용 맵의 저자본·낮은 평판·초보층이 전멸하거나 실제 플레이어가 복구 경로를 찾아내지 못하면 채택하지 않는다.
- 데이터 품질: SRM, 처리별 로그 손실, 실패 사건 불일치, 사후 기준 변경, 표본 부족 또는 보류 사례 미실행은 보류 사유. 유의성만으로 도전감 유지와 안전을 증명할 수 없다.

규범·운영 근거: https://www.iso.org/standard/31000 ; https://www.iso.org/standard/75106.html ; https://www.iso.org/standard/63500.html ; https://www.eveonline.com/news/view/standings-and-awoxing-update ; https://www.acquisition.gov/far/part-32 ; https://learn.microsoft.com/en-gb/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys . 수치 및 반례는 이 보고서 §6.2 합성 계산이다.

## 7. 실무 적용과 연구 라이브러리: 무엇을 도메인 보정값으로 등록할 것인가

제안 데이터 구분:

| 값의 종류 | 등록 방식 | 예 |
|---|---|---|
| domain-calibrated | 물리 단위, 관측 조건, 실제 원가/공정 자료와 보정 이력 | 재작업 시간, 폐기 수량, 수리비, 배송 시간, 장비 성능 |
| contractual | 관할·계약 유형·당사자·유효일·조항 및 예외 | 손해 구상, 지급 시점, 품질 기준, 실제 대출 조건 |
| reference-practice | 원문·발행자·판본·분모·적용 조건 및 실제 적용 사례 | Ford Q1 기준, Volvo 8D 기한, FAR 기성률 |
| play-design | 실험 팔, UI 노출, 사용자/맵 집단, 관측 결과, 승인 여부 | NPC 등급 문턱, 추가 벌금, 저등급 보상, 지급 지연 및 난이도 |
| synthetic/unverified | 생성 코드, 시드, 가정, 실제 보정과 구분 | §6.2의 성공률·80% 기성 실험·HOLD의 스트레스 입력 |

각 값의 출처를 연결하되 reference-practice를 실제 TAKT의 domain-calibrated 또는 play-design 채택값으로 자동 승격하지 않는다. 실제 공장 모드에서는 해당 계약·표준·실측 값을 따르고, 게임 모드에서만 가상의 계약 공급·금융·평판 규칙을 노출한다. 참고: https://wiki.transportfever2.com/gamemanual/freegame.html ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-Scorecard-quick-reference-guide_June-2025-FINAL.pdf ; https://www.acquisition.gov/far/part-32 .

학술 방법과 현장 차이: 일반 보고서의 확률 도달가능성이나 평판 모형은 어떤 상태가 위험한지 설명하는 데 유용하다. 실제 공개 공급사 문서는 성과표·예외·격리·시정조치·해제 및 계약 판단 절차를 운영 단위로 명시한다. 게임 운영사는 접근 등급, 장비 대여, 금융 설정 및 후속 패치라는 직접 조정 가능한 레버를 노출한다. 분석 벤더는 배정·사건열·자원흐름·데이터 품질을 계측한다. 이들은 상호 보완적이며, 산업의 규범과 자동 시뮬레이션만으로 인간 플레이 경험을 대체할 수 없다. 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md ; https://www.volvogroup.com/content/dam/volvo-group/markets/master/suppliers/our-supplier-requirements/supply-partner-quality-assurance.pdf ; https://support.eveonline.com/hc/en-us/articles/203217152-Standings ; https://machinations.io/docs/play-modes ; https://docs.gameanalytics.com/products-and-features/pipeline-iq/data-export/json-schemas/ .

연구자의 선택 및 제한: 단일 NPC·고정 제안·단일 스크립트 정책·정수 CU·2단계 비용 및 단순 확률·H=12일·시드 4,000개의 합성 모형은 연구자가 설정했다. 실제 플레이어를 대상으로 조사하거나 TAKT 제품 코드를 검증하지 않았다. 출처의 실제 효과 자료, 게임에 적용할 권장 숫자, 진짜 독립 held-out, 현재 제품 baseline: not found. 웹 검색 일부 URL의 원문 열기/이미지 조회 실패, ISO 전문 미확인, 공개 데이터 파일 미다운로드는 §0과 §5에 명시했다. 본 연구는 새로운 실무 근거와 실행된 합성 반례를 보강한 것이지 제품 배포 결정을 대신하지 않는다.

## 8. 최종 권고 — 이 시각이 우리 사례를 바꾸는 점과 출처

| ID | 우리 사례에서 바꾸는 점 | 근거·남은 검증 | 원문 URL |
|---|---|---|---|
| G102-P01 | 실패 실비를 보존하면서 추가 페널티와 접근·금융 레버를 분리 | 실제 구상 및 계약 금융 구조; 최적 벌금률 not found | https://allisontransmission.bynder.com/m/7f771a4b4b503140/original/6449-supplier-quality-manual-2022-v12_digital_web.pdf ; https://www.acquisition.gov/far/part-32 |
| G102-P02 | 전체 NPC 일괄 차단 대신 관련 계약군별 제한 및 하위 접근 경로 시험 | 운영사 구현 및 문제 개정; 유지율·전멸 효과 not found | https://support.eveonline.com/hc/en-us/articles/203217152-Standings ; https://www.eveonline.com/news/view/standings-and-awoxing-update |
| G102-P03 | 평판 회복을 기다리기만 하는 대신 시정계획·검증·재심사와 연결 | OEM 실무 및 IATF 문제해결; 게임 기간·해제 성공 횟수 not found | https://www.volvogroup.com/content/dam/volvo-group/markets/master/suppliers/our-supplier-requirements/supply-partner-quality-assurance.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/12/IATF-16949-SIs-Dec-2020.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/06/Ford-Scorecard-quick-reference-guide_June-2025-FINAL.pdf |
| G102-P04 | 장비 대여·소량 발주·기성금으로 현금 진입장벽을 낮추되 실패 시 비용 회수 및 정산 유지 | 실제 구현/규범; 최적 기성률·대여비 not found | https://farming-simulator.com/newsArticle.php?country=ro&lang=en&news_id=286 ; https://www.acquisition.gov/far/52.232-16 ; https://origin-www.acquisition.gov/far/32.503-10 |
| G102-P05 | 금융 난이도를 별도 레버로 저장하고 산업/게임 모드를 구분 | 물류 게임 구현; 현실 비용으로 전용 금지 | https://wiki.transportfever2.com/gamemanual/freegame.html ; https://wiki.transportfever2.com/gamemanual/companyandfinances.html |
| G102-P06 | 순간 전멸·구조적 잠김·회복시간을 따로 측정하고 지급 지연/적자 일감을 스트레스 검증 | 본문 실행한 합성 반례, BCMS 및 지급 구조의 유추; 실제 효과 not found | https://www.iso.org/standard/75106.html ; https://www.acquisition.gov/far/part-32 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt-practice.md |
| G102-P07 | 모델 자동 실행 뒤 사람 무작위 플레이테스트와 데이터 품질 검사를 별도로 시행 | 벤더 실제 기능; 사람 매칭 실패 공개 로그 not found | https://machinations.io/docs/play-modes ; https://partner.steamgames.com/doc/store/testing?language=english ; https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/ ; https://learn.microsoft.com/en-gb/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys |
| G102-P08 | 거래·진행·적격성·결정 시점 및 이탈을 사건열로 남기고 실패 에피소드 분모 유지 | 분석 벤더 스키마·사용성 표준; 타 장르 리플레이는 보조 검증만 | https://docs.gameanalytics.com/products-and-features/pipeline-iq/data-export/json-schemas/ ; https://www.iso.org/standard/63500.html ; https://doi.org/10.1038/s41597-023-02510-7 ; https://doi.org/10.5281/zenodo.5503997 |
| G102-P09 | 운영 모드·미사용 맵·악용·저자본 층의 판정 계약을 봉인, 통과 전 기본값 채택 보류 | 위험관리 원칙, 운영사 문제 사례와 합성 HOLD 실패; 합격 상한 not found | https://www.iso.org/standard/31000 ; https://www.eveonline.com/news/view/standings-and-awoxing-update ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt-practice.md |
