---
id: X035-webgpt-practice
question_id: X035
domain: factory-sim
source: webgpt-practice
title: 교대근무 피로와 작업 오류
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #12 — 잔업으로 늘어난 가용 인력이 품질과 안전에 미치는 역효과까지 반영할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X035 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X035 현장 실무 연구 보고서 — 작업자 피로를 교대 운영·인간공학·안전관리·작업 품질과 연결하는 방법

**조사일:** 2026-11-28  
**대상:** TAKT 공장 시뮬레이터 / AMS  
**관점:** 현장 실무 · 표준 · 벤더. 일반 웹 검색과 GitHub 플러그인 사용, Deep Research 미사용.  
**판정:** 교대 규칙 검사 및 작업 노출 원장 채택 / 일정 위험 선별 도구 비교 채택 / 반도체별 오류·생산성 계수 실측 전 보류.

## 0. 결론 및 기존 조사와의 차이

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X035/webgpt.md 의 본문, 목차 및 출처 목록을 GitHub에서 읽었다. 기존 보고서가 수면의 two-process model, 근육 피로 3CC, 생산계획 연구, 교대 메타분석, 의료 실험, FIPS/UMP 및 동적 위험식의 기초를 상세히 다루므로 본 보고서는 이를 재서술하지 않는다. 추가 조사 대상은 산업의 작업 설계 표준, 근무시간 관리 기준, 현장 적용 사례, 시간관리·인간공학·피로위험관리 소프트웨어, 실제 운영 데이터에 기반한 검증 절차다. 사용자 지정 OSHA/NIOSH 및 일부 필수 비교 문헌은 예외적으로 재확인한다.

**현장형 권고는 개인의 피로를 추측하는 시스템이 아니라, 피로 위험을 발생시키는 업무 설계와 배치 조건을 관리하는 시스템이다.** SEMI S8은 반도체 설비의 인간-기계 작업 분담과 오류 방지 및 부담 저감을 다루고, ISO 10075-2는 기술·조직·사회적 작업 설계에 따른 과부하와 과소부하 방지를 다룬다. HSE는 근무표 변경의 위험 평가, 초과근무 및 교대 교환 기록, 적정한 작업부하를 권고한다. 근거: https://store-us.semi.org/products/s00800-semi-s8-safety-guideline-for-ergonomics-engineering-of-semiconductor-manufacturing-equipment ; https://www.iso.org/standard/76686.html ; https://www.hse.gov.uk/humanfactors/topics/fatigue.htm .

TAKT에서 우선 분리해야 할 네 가지 층은 다음과 같다.

| 층 | 실무 입력 | 출력 | 사용하지 말아야 할 해석 |
|---|---|---|---|
| A. 규칙 및 근무표 | 교대·휴게·콜아웃·자격·실제 근로시간·대체인력 | 규칙 위반, 위험평가 필요, 커버리지 부족 | 규칙 충족 = 피로 없음 |
| B. 노출 및 회복기회 | 연속 작업시간, 수동 작업·경보 부담, 실제 보호휴게, 교대 이력 | 직무별 노출 상태, 회복기회, 일정 상대위험 | 근무 외 시간 = 실제 수면 |
| C. 공정 수행 | 작업기회 및 검사 결과, 수동 처리시간, 개입 및 차단 | 작업별 오류확률·재작업·양품·대기 | 피로지수 = 불량확률 혹은 생산속도 |
| D. 운영 개선 | 자격, 위험관리 정책, 임금, 수요·설비 상황 | 대체 인력, 보호휴게, 인계, 순환, 설비/UI 개선 등 비교 | 자동 인사평가, 개인 진단 |

이 표는 TAKT 설계 제안이다. 실무 기반 근거는 HSE의 근무표 관리 https://www.hse.gov.uk/humanfactors/topics/good-practice-guidelines.htm , IEC의 경보관리 https://webstore.iec.ch/en/publication/65543 , IAI의 현장 피로위험관리 지침 https://international-aluminium.org/wp-content/uploads/2024/03/final_guidelines_for_developing_fatigue_risk_mana.pdf , SAP의 시간/임금 항목 https://help.sap.com/docs/PRODUCT_ID/d3bc4479e3344626be836c03a5c6962f/233ac2531bb9b44ce10000000a174cb4.html 이다.

**내부 전제:** 사용자 제공 계측(62개 판단 시점, 평가 가능 이벤트 81개, 감지 59/65, 정답 설비 14/71·복수 42/71, 원인 8/71, 레버 7/71, 해결 0/81; 정답 설비 직접 정비 5/5, 최상위 의심 설비 정답 16/92, what-if 79초/120초 예산)은 문헌 데이터가 아니다. 본 연구의 결과로 이 수치가 개선됐다고 말할 수 없다. 사람 이동·짧은 사건의 자연종료, 소모품 레버 부재, 설비 정비 조준 문제는 피로와 구분한다. 내부 자료는 공개 URL not found.

## 1. 표준과 지침: 피로를 어느 객체의 속성으로 정의해야 하는가

### 1.1 반도체 및 인간공학 표준

표준은 발행기관의 공개 카탈로그/초록을 근거로 범위를 판정한다. 유료 원문을 구매하거나 조항별 인증을 검토한 것은 아니다. 따라서 초록에서 확인되지 않은 수치나 의무 조항을 만들지 않는다.

| 발행기관·연도·표준 | 공개 범위에서 확인한 내용 | TAKT 설계상 반영 | 정확한 반도체 피로계수 / 근무표 기준 |
|---|---|---|---|
| ISO 6385:2016, Ergonomics principles in the design of work systems | 사람, 장비, 환경 및 조직을 아우르는 작업체계 설계 원칙 | 작업장, 자원, 과업, 장비, 조직 제약을 별개로 모델링 | not found. https://www.iso.org/standard/63785.html |
| ISO 10075-1:2017 | 정신적 부하의 원인과 결과에 관한 개념·용어 구분 | 외부 과업 요구와 수행 부담 상태를 혼동하지 않음 | not found. https://www.iso.org/standard/66900.html |
| ISO 10075-2:2024 | 작업·장비·로봇·자율시스템 및 조직적 설계; 과도하거나 부족한 정신적 부하 방지. 인사 선발/교육이나 측정법 자체는 범위 밖 | 경보 폭주뿐 아니라 장시간 단조 감시도 별도 노출 유형으로 둠 | not found. https://www.iso.org/standard/76686.html |
| ISO 10075-3:2004 | 정신적 작업부하 측정법 및 측정기기의 요건 | 센서나 설문과 실제 오류를 연결하는 독립 측정 검증 | 공정별 도구·한계값 not found. https://www.iso.org/standard/27571.html |
| SEMI S8-0218 (2018), Safety Guideline for Ergonomics Engineering of Semiconductor Manufacturing Equipment | 인간과 하드웨어·소프트웨어의 작업 분담, 오류 저감, 설비의 사용자 적합성, 운전·유지보수·서비스의 인간공학 | 노동 자원이 개입하는 작업만 따로 모델링하고 설비/UI 개선을 대안에 포함 | not found. https://store-us.semi.org/products/s00800-semi-s8-safety-guideline-for-ergonomics-engineering-of-semiconductor-manufacturing-equipment |
| IEC 62682:2022, Management of alarm systems for the process industries | 제어시스템 및 HMI를 통한 경보의 관리; 연속·배치·이산 공정에 적용 가능 | 경보 도착, 우선순위, 대응 지연, 동시처리 및 정상 복귀를 작업기회로 계측 | 피로와 경보 오류의 함수 not found. https://webstore.iec.ch/en/publication/65543 |

SEMI의 Kevin Nguyen(2025), Standards Watch는 S8-0218 개정 작업 및 2025년 초기 투표의 검토 미통과를 보고했다. 현재 확인한 SEMI 스토어에서는 S8-0218이 current로 표시된다. 개정 제안은 발효 표준으로 간주하지 않는다. https://www.semi.org/en/standards-watch-2025-apr/major-revision-to-S2-S8-S10 . OSHA도 SEMI 등의 산업 지침을 OSHA 규정과 구별한다. https://www.osha.gov/semiconductors/standards . SEMI E95(HMI), S2(설비 EHS), S7(자격 평가), S10(위험평가)도 관련 후보이지만 공개 확인 범위로부터 피로모델 조항을 추출하는 것은 **not found**. https://www.semi.org/en/products-services/standards/safety ; 위 SEMI S8 카탈로그.

**결정:** 사람의 상태를 유일한 원인으로 지정하지 않는다. 같은 숙련도 및 근무표에서도 조작 UI, 자동화 수준, 작업 빈도, 동시요구, 조작 자세, 인터록 등의 차이가 결과를 변경할 수 있는 구조를 만든다. 표준은 설비/과업 설계의 근거이지 위험률의 수치 근거가 아니다. VDA·VDI·ASTM·SAE에서 공개 확인 가능한 반도체 작업자 교대별 오류·회복 통합 산식을 찾지 못했다(not found). 모든 단체의 유료 표준 전수조사는 하지 않았다.

### 1.2 산업안전의 기본 구조: FRMS

FRMS(fatigue risk management system, 피로위험관리 체계)는 여기서 공장 단위의 책임·규칙·예방조치·기록·검토 과정을 가리킨다. API가 정유·석유화학에 제시한 RP 755는 근로자·감독자·관리자의 역할과 위험관리 절차를 다룬다. Safe Work Australia는 2025년 9월 19일 Managing the risk of fatigue at work 모범 실무규범을 공개했다. 국제알루미늄협회(IAI) 2020 지침도 위험원 파악, 신고, 대책, 사후 평가를 다룬다. 자료: https://www.api.org/products-and-services/standards/important-standards-announcements/recommended-practice-755 ; https://www.safeworkaustralia.gov.au/doc/model-code-practice-managing-risk-fatigue-work ; https://international-aluminium.org/wp-content/uploads/2024/03/final_guidelines_for_developing_fatigue_risk_mana.pdf .

TAKT에 대한 제안은 다음과 같다. 관리자 역할은 개인의 사생활을 조사하는 역할이 아니라, 근무표 충돌·교대 부족·휴게 미실행·고위험 업무 동시 발생을 확인하고 권한이 있는 조치를 선택하는 역할이다. 현장 피로 신고가 있다면 건강 상세는 수집하지 않고, 업무상 이용 가능한 승인된 상태(대체 인력 필요, 특정 작업 커버리지 필요 등)만 별도 경로로 전달한다. 신고가 없는 경우 피로가 없다고 추정하지 않는다. 위험도 출력은 팀/직무/일정 수준의 계획 도구이며 개인 고용·임금·징계·성과 순위를 결정하는 데이터로 사용하지 않는다.

### 1.3 실제 운영에서 사용하는 숫자: 법규, 권고, 사내 중단 기준을 구별

| 관할/자료 | 근무표에 적용하는 수치·조건 | 지위 및 해석 | 출처 URL |
|---|---|---|---|
| 영국 HSE, Good practice guidelines (HSG256, 2006 기반; 웹페이지 2024-10-30) | 초과근무 포함 12 h 이내, 야간 또는 고부담·단조·위험·안전중요 업무는 8 h 이내를 지향. 연속 근무 5–7일 이내, 긴/야간/이른 교대 2–3개 연속 이내. 2–3일 또는 3–4주 단위 회전, 그 외에는 순방향 고려 | 일반 권고 목표. 업종별 적합성 판단 필요, 보편 법정한계나 피로 임계값 아님 | https://www.hse.gov.uk/humanfactors/topics/good-practice-guidelines.htm |
| HSE, 같은 지침 | 주야 전환 시 2회의 온전한 밤 수면 기회 고려, 규칙적 휴게, 인수인계 시간 확보 | 실제 수면은 관측하지 못하므로 근무표의 시간 기회만 평가 | https://www.hse.gov.uk/humanfactors/topics/good-practice-guidelines.htm |
| API RP 755 제2판, 2019년 공식 fact sheet (정유/석유화학 등 process safety-sensitive 업무) | 정상 운전: 인계·연장 포함 교대 14 h, work-set 92 h(고정 주간은 105 h까지 가능). 중단정비(outage) 교대 14 h, work-set 182 h | 산업 표준 요약에 따른 범위; 반도체에 그대로 적용 금지 | https://www.api.org/-/media/apiwebsite/products-and-services/api_standards%20fact%20sheet%20for%20downstream_r01.pdf |
| API RP 755 제2판 fact sheet | 정상 운전 work-set 종료에 근무 외 34 h 이상, 야간이 4개 이상이면 46 h 이상; outage 후 34 h 이상. 예외 중 고위험: 단일 교대 18 h 초과, 휴식 8 h 미만 복귀 또는 work-set 내 14 h 초과 교대 반복 | 예외 위험평가·완화조치 문서 및 감독 승인, 콜아웃 시간 포함. 안전 허가의 자동 근거 아님 | https://www.api.org/-/media/apiwebsite/products-and-services/api_standards%20fact%20sheet%20for%20downstream_r01.pdf |
| Alcoa 자체 FRM 표준 (2018년 도입, IAI 2020 보고) | 교대 12 h 초과 또는 정해진 7일 근무주 60 h 초과에 stop criteria 및 대응 | 회사 자체 위험관리 기준, 정부 법정 기준 아님 | https://international-aluminium.org/wp-content/uploads/2024/03/final_guidelines_for_developing_fatigue_risk_mana.pdf |
| 대한민국 근로기준법 제54조, 조사일 2026-11-28 기준 | 근로시간 4 h인 경우 30 min 이상, 8 h인 경우 1 h 이상을 근무 중에 자유 이용 가능하도록 부여 | 법 규칙 예시. 국가법령정보센터에 4 h 근로 시 명시적 요청에 따른 예외를 도입하는 2026-12-10 시행 예정 문구도 별도로 표시되어 있으므로 날짜에 따른 규칙 버전 분리 | https://www.law.go.kr/LSW/lsInfoP.do?ancNo=21533&ancYd=20260407&efYd=20261008&lsiSeq=285279 |
| 대한민국 근로기준법 제56조 | 연장근로 가산 50% 이상, 야간(22:00–06:00) 가산 50% 이상; 휴일근로 8 h 이내 50%, 초과분 100% 이상 가산 | 통상임금 기준. 법 적용 범위·예외·단체협약 및 임금 계산 방식은 사업장별 확인 | https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1012828203 |

API 웹스토어는 제2판의 2026-06-26 reaffirmed 표시를 제공한다. 위 숫자는 그 유료 본문을 확인한 값이 아니라 2019년 공식 요약에서 읽은 값이다. https://www.apiwebstore.org/standards/755 . HSE는 API 기준을 영국에 적용하더라도 법규 및 HSG256 위험관리 관행을 따라야 하며, 시간이 한계에 가까워지는 상황은 추가 위험평가의 계기로 해석해야 한다고 경고한다. https://www.hse.gov.uk/humanfactors/resources/api-fatigue-standard.htm .

규칙 프로파일은 법역, 업무 범위, 적용일, 기준 종류(법적 의무/현장 내부 hard limit/가이드의 권고 경고), 예외 권한, 증거 URL을 갖도록 한다. 정유의 14 h와 HSE의 8 h를 같은 조건으로 평균하지 않는다. 우리 대상 사업장에 적용되는 단체협약, 실제 임금 단가, 교대 형태, 예외 및 최소인력은 **not found**. 게임에서 이들 수치를 시나리오로 시험할 수 있지만 적법성 자동 보증 기능은 아니다.

## 2. 스케줄러 입력과 현장의 실제 계측

### 2.1 계획 근무표와 실제 근무표의 이중 장부

HSE는 초과근무, 교대 교환, 호출근무 등을 기록하고 통제하도록 안내한다. SAP의 Time Management 문서는 전체 실제 시간을 기록하는 positive recording과 계획 대비 편차만 기록하는 negative recording을 구별한다. 시간데이터에 따라 급여 유형 및 초과근무/교대 변경 수당을 처리한다. 근거: https://www.hse.gov.uk/humanfactors/topics/fatigue.htm ; https://help.sap.com/docs/SUPPORT_CONTENT/erphcm/3354684687.html ; https://help.sap.com/docs/PRODUCT_ID/d3bc4479e3344626be836c03a5c6962f/233ac2531bb9b44ce10000000a174cb4.html .

실무형 인터페이스는 다음처럼 제한한다(제안).

| 데이터 객체 | 필수 필드·단위 | 목적 |
|---|---|---|
| PlannedRoster | role_slot, team, planned_start/end [UTC timestamp], timezone, 업무별 자격, planned_break [interval] | 계획된 커버리지와 규칙 검증 |
| ActualDuty | actual_start/end, holdover, call-out, shift_swap, paid/unpaid, source/status | 실제 근무시간, 추가 요청, 장부 차이 |
| TaskExposure | task family, equipment, activity start/end, 작업량 [건], active/monitor/wait/relieved, 경보 수, 작업 특성 | 피로 위험과 수행의 연결 |
| BreakEvent | 시작/종료, 완전 업무 해제, 중단과 재개, relief role | 실제 보호휴게만 회복 기회로 구분 |
| Handoff | 인계 대상, 기간, 양측 자격, open items [건], 인계 확인 여부 | 인계 누락, 인계 비용과 중복 인력 |
| QAOpportunity | 기회 ID, 결과 종류, 검사 여부, 최초 오류·차단·검출, 검출시각, 최종결과 | 정상 기회 포함 분모, 오류와 불량을 분리 |
| FatiguePolicy | source URL, scope, effective date, rule, severity, exception/approval | 규칙 평가의 재현 |
| RateCard | 통화/유효기간, 직무·수당·유급휴게·교대 비용 | 비용 비교 |

스케줄러는 이 자료의 필요한 범위만 사용한다. SAP 제품에서 더 넓은 HR 정보를 관리할 수 있다는 사실은 TAKT에서 불필요한 건강/가족/연령/웨어러블 정보 수집을 정당화하지 않는다. 익명화된 운영 슬롯과 직무별 자격, 업무 노출, 회복 기회로 계획한다. 실제 수면·질환·복약·신체 능력·심리 상태의 개인 추론은 하지 않는다. 시뮬레이션의 가상 작업자 집단은 조건에 따른 공통 분산을 사용할 수 있지만 현실 직원과 연결하지 않는다.

### 2.2 규칙 계산식: 이력의 정의부터 맞춘다

모든 시간은 [h]로 환산하고 실제 시각 경과와 현지 시계 시각을 구분한다. 교대 s의 시작 a_s, 종료 b_s, 작업 중 실제 업무 해제 구간 집합 B_s, 이전 실제 업무 종료 b_{s-1}을 사용한다. 다음은 TAKT 설계 정의다.

$$
L_s=b_s-a_s,\qquad
B_s^{rel}=\sum_{r\in B_s}\operatorname{duration}(r),\qquad
D_s=\max(0,L_s-B_s^{rel}),\qquad
G_s=a_s-b_{s-1}.
$$

- L_s: 출근~퇴근 범위 [h], D_s: 업무 해제 구간을 제외한 시간 [h]; 유급시간은 별도 산정.
- B_s^{rel}: 실제 업무에서 해제된 시간의 합 [h]; 겹치는 구간은 합집합으로 계산한다.
- G_s: 근무 간격 [h], 실제 수면시간이 아님. 교대 사이 콜아웃이 있으면 마지막 실제 근무로 수정한다.
- 연장·인계·호출을 넣는 정책의 기준 시간은 각 rule profile의 정의에 따라 계산한다. API의 work-set을 일반적인 달력 주간과 동일하게 취급하지 않는다.

직무 j의 시간 t에서 자격 있는 인력 커버리지를

$$
K_j(t)=\sum_i I[\text{qualified}_{ij}\land \text{available}_{ij}(t)]
$$

로 정의한다. K_j [명], I [0 또는 1], q_j(t) [명]는 업무별 최소 필요 인원. 모든 t에서 K_j(t)≥q_j(t)가 필요한 작업에는 커버리지 제약을 적용한다. 여러 설비를 동시에 맡길 수 있는 한도는 별도 자원 제약으로 두어 하나의 작업자가 여러 설비에 무한 중복 계산되지 않게 한다. 보호휴게 시 자원 해제와 대체 투입을 함께 처리한다. 근거가 되는 운영 지침: https://www.osha.gov/worker-fatigue/prevention ; https://www.hse.gov.uk/humanfactors/topics/good-practice-guidelines.htm ; API 공식 fact sheet 위 URL. 정확한 반도체 공정의 q_j 및 동시 감시 한도는 **not found**.

주의: 단순 근무길이 D_s가 같아도 작업 노출이 다르다. 자동식각 중 무호출 상태와 다중 설비 경보 처리, 현미경 검사 및 반복 포장은 같은 활동이 아니다. 호출을 받을 의무가 있는 대기나 인계·보호구 착탈은 실제 보호휴게와 구분한다. 법적 근로시간 인정 및 급여 여부는 활동의 피로모형과 별도 판정한다.

## 3. 실무에서 실제로 쓰인 위험지수와 축약 피로모형

### 3.1 HSE Fatigue and Risk Index(FRI): 공개 수식과 기준의 의미

MB Spencer, KA Robertson, S Folkard (2006), *The development of a fatigue/risk index for shiftworkers*, HSE Research Report RR446, QinetiQ / Simon Folkard Associates. 공개 원 보고서 사본: https://fatiguemanagersnetwork.org/wp-content/uploads/Health-and-Safety-Executive_Fatigue-Risk-Index-for-Shift-Workers.pdf .

RR446의 Appendix C.4와 D.4에 있는 최종 형태:

$$
FI=100\{1-(1-C_F)(1-J_F-T_F)\},\qquad RI=C_R J_R T_R.
$$

원문에서 C, J, T를 양쪽 지수에 공통 표기하나, 여기서는 혼동 방지를 위해 F/R 첨자를 추가했다. C는 앞선 근무표의 누적 영향, J는 직무/휴게 영향, T는 교대 시간대 및 길이 영향이다. FI의 항은 확률 스케일, FI는 0–100점으로 교대 평균 KSS(Karolinska Sleepiness Scale) 8 또는 9의 예측 확률에 100을 곱한 것; RI는 해당 보고서의 기준 교대 대비 평균 상대 사고위험이다. FI=30이 30% 제품불량을 뜻하지 않으며 RI=2는 모든 반도체 작업에 오류가 2배라는 뜻이 아니다.

Appendix D.4는 주간 2개·야간 2개·휴무 4일의 반복 일정, 교대 전환 07:00/19:00, 통근 40 min, 중간 정도 업무, 2 h마다 15 min 휴게 및 가장 긴 4 h 연속 구간 다음 30 min 휴게를 정규화 조건으로 사용하고 24주 평균 RI를 1로 맞춘다. 다만 본문 §2.4에는 08:00/20:00이라는 서로 다른 시작시각이 적혀 있다. 재현 시 Appendix D.4의 조건과 실제 배포 계산기의 기본값을 비교해 명시하고 차이를 숨기지 않는다. 이는 권장 근무표가 아니라 역사적 정규화 기준이다.

보고서 Appendix D는 연속 교대 후 위험의 회복, 휴게 길이별 위험 변화 및 업무량-위험 관계에 직접 자료가 부족한 곳에서 FI 기반 관계를 대신 사용했다. 예컨대 9 h 미만 휴식의 손실 1 h당 6% 위험 증가를 가정했다. 이 수치는 **실무 계산기에서 채택한 가정**이지 반도체 측정계수나 보편적 생리 법칙이 아니다. 원보고서 URL 위와 동일.

Network Rail은 HSE가 기존 Excel FRI를 철회한 이유로 구형 플랫폼, 제한에 대한 이해 부족 및 부적절한 일정의 정당화 사례를 들며, 2023-09-01자로 계산기 xlsm 접근을 제공한다. https://safety.networkrail.co.uk/fatigue-improvement-programme/ . ORR(철도 규제기관)은 HSE 웹사이트 철회가 2021년 6월이었다고 확인하고 도구 출력만으로 안전을 보증할 수 없다고 안내한다. https://www.orr.gov.uk/managing-rail-staff-fatigue/13-appendix-d-benefits-and-limitations-fatigue-risk-assessment-tools .

**채택:** FRI를 외부 비교용 일정 선별 기준으로만 사용한다. 실제 코드 통합 전 단위·초기 이력·정규화·기본값·저작권·매크로 실행 안전을 확인한다. FRI 공식 계산기와 동등한 TAKT 구현, 반도체 작업별 RI 변환 검증 및 실행 테스트는 **not found / 미실시**.

### 3.2 실무형 경량 대리 상태: 현장 관측에 맞춰 만들 것

기존 보고서의 상세 생리모형을 대체하지 않고, 구현을 위한 현장 데이터 계약만 추가한다. 다음 수식은 본 보고서의 제안이며 API, HSE, SEMI 또는 벤더가 검증한 그대로의 공식이 아니다. 입력 근거: HSE 근무표 위험요인 https://www.hse.gov.uk/humanfactors/topics/fatigue.htm ; ISO 정신적 작업 설계 https://www.iso.org/standard/76686.html ; NIOSH 작업관련 피로 https://www.cdc.gov/niosh/fatigue/about/ .

작업 슬롯 i의 노출 축 k(예: 물리 반복, 지속 감시, 조작/인지 요구)를 별도로 두고 상태 z_{ik}∈[0,1]를 사용한다. 한 상태가 지속되는 구간 Δt[h]에서:

$$
z'=\begin{cases}
1-(1-z)e^{-a_{jk}w_{ik}\Delta t}, & \text{부담 노출}\\
z e^{-r_{mk}\Delta t}, & \text{회복 기회}
\end{cases}
$$

a_{jk}, r_{mk} [h^-1]는 업무군별 누적과 모드별 회복 대리계수, w_{ik} [무차원]는 관측 가능한 작업 노출 강도. 해당 축에 부담도 회복 기회도 없으면 상태 유지. 한 축의 작업전환이 다른 축의 휴식은 아닐 수 있다. 작업 간 누적은 앞 교대 상태와 실제 근무 이력을 이어 사용하며 교대가 끝날 때 모든 z를 0으로 초기화하지 않는다. 회복기회 동안 개인 실제 수면을 예측하지 않는다. 현실 값이 없는 a,r,w는 **not found**이므로 먼저 계측과 합성 시나리오만 사용한다. 이 단순 형태는 데이터가 지지하지 않으면 폐기하며 업무 중 회복이 동시에 필요한 경우 기존 일반 보고서의 동시 누적/회복 모형과 비교한다.

측정 지표는 업무 특성에 따라 선택한다. 예를 들어 반복 수동 작업은 처리시간 및 동작 반복·하중, 판단 업무는 경보 대응 지연 및 잘못된 처리, 검사 업무는 독립 재검 결과와 누락률이다. NIOSH는 열노출 업무에 작업/휴식 조정, 보호구·작업강도 및 환경에 따른 휴게 고려를 안내하므로 고온 구역이나 보호복 노출은 해당되는 경우에만 별도 입력/제약을 둔다. https://www.cdc.gov/niosh/heat-stress/recommendations/ . 상기 지표에서 z로 바꾸는 공정별 실측 변환식은 **not found**.

### 3.3 작업별 위험과 피로지수의 연결은 실측 계층에서만 한다

일회성 판단/조작 오류에 대해서는 시프트 점수가 아니라 작업기회 q를 분모로 하는 모델을 권고한다.

$$
\operatorname{logit} p_q=\theta_{j(q),0}+\sum_k\theta_{j(q),k}z_{ik}(t_q)
+\gamma_{j(q)}g(c_q)+\boldsymbol\delta_{j(q)}^\top x_q,
\qquad
p_q=(1+\exp(-\operatorname{logit} p_q))^{-1}.
$$

p_q: 업무 기회 q의 특정 오류 확률, j: 작업 종류, c_q: 현지 시간대, g: 시간대 범주 또는 주기 함수, x_q: 작업량·제품·장비/UI·인계 등의 관측 조건, θ,γ,δ: 회귀계수(입력 단위에 대응). 오류 결과별로 모델을 구분한다. 동일 업무에 위험지수와 그 구성 변수들을 동시에 무검증 투입하지 않는다.

연속 감시 업무의 단위시간 위험 λ_j(t) [h^-1]에는, 조건부 위험모형을 사용하는 경우,

$$
\lambda_j(t)=\lambda_{j0}(t)\exp(\boldsymbol\beta_j^\top\boldsymbol z_i(t)+\boldsymbol\eta_j^\top x(t)),
\qquad
P(\text{구간 내 첫 사건})=1-\exp\!\left(-\int_t^{t+\Delta t}\lambda_j(u)\,du\right).
$$

구간 내 λ 일정이면 1−exp(−λΔt). 위 식은 TAKT 제안의 확률 정의/수학적 관계이지 산업 표준의 피로계수 공식이 아니다. 업무 기회에 한 번 발생시키는 오류와 같은 사건을 매 tick hazard로 또 발생시키지 않는다. 사건 발생, 감지, 인터록 차단, 재작업, 불량 도달을 구별한다.

구현 예: 피로 시나리오에서 알람 확인시간이 늘어나는 가설과 recipe 입력 오류가 증가하는 가설을 각각 테스트한다. 위험만 증가하고 수동 작업시간은 그대로일 수 있고, 재검이 늘어 처리시간이 늘어날 수도 있다. 실제 업무 데이터 없이 어느 경우라고 확정하지 않는다. IEC 경보 관리 및 SEMI 인간공학의 근거: https://webstore.iec.ch/en/publication/65543 ; https://store-us.semi.org/products/s00800-semi-s8-safety-guideline-for-ergonomics-engineering-of-semiconductor-manufacturing-equipment .

**not found:** 반도체 공정별 θ/β/회복율, 보호휴게 1분당 오류감소량, 야간의 보편적 생산성 저하율, 피로로부터 파티클·막두께·식각률·본딩 불량으로 바로 연결되는 식. 이 공백을 임의 숫자로 채우지 않는다.

## 4. 현장 소프트웨어는 어떤 기능을 제공하는가

다음 표는 제품 공식 설명 및 공개 문서를 기준으로 한 기능 비교다. 도구 구매 권고나 독립 성능 인증이 아니며, 모델 내부 코드·라이선스·API 접근 여부는 공개 정보 범위에서 확인했다.

| 도구/발행사 | 실무 입력 및 기능 | 우리 설계에 가져올 부분 | 남아 있는 검증 |
|---|---|---|---|
| SAP ERP HCM Time Management | 실제/계획 근무시간, 출퇴근, 편차, 시간유형과 급여 처리 | 교대 근태와 작업 노출을 별도로 보관; 실제 수당 장부 | 피로·작업별 오류 확률 모형 not found. https://help.sap.com/docs/SUPPORT_CONTENT/erphcm/3354684687.html ; https://help.sap.com/docs/PRODUCT_ID/d3bc4479e3344626be836c03a5c6962f/233ac2531bb9b44ce10000000a174cb4.html |
| InterDynamics FAID Quantum | 근무시간 피로 노출 예측/분석 및 과업 위험, 허용 수준 구성; 벤더는 두 개의 검증된 생체수리 모형을 사용한다고 소개 | 예정/실제 일정의 위험 선별 및 조치 지원을 별도 기능으로 | 반도체 공정별 현장 검증, 전체 공개 코드 not found. https://www.interdynamics.com/fatigue-risk-management-solutions/fatigue-risk-management-products/faid-quantum-software/ |
| Fatigue Science ReadiAnalytics Simulate (Stephanie Malago, 2022-05-06 문서) | UI/CSV/반복 교대패턴 입력; 가정한 수면 프로파일로 SAFTE 기반 시계열 및 시간대별 히트맵 비교 | 계획표 A/B를 경량 실행하여 위험 집중 구간 표시; 가정 명시 | 사용자 개인 수면 예측은 사용하지 않음. 반도체 오류 보정·독립 재현 코드 not found. https://help.fatiguescience.com/en/articles/6148486-introduction-to-simulate-the-readianalytics-feature-providing-instant-insights-into-fatigue-in-schedules |
| Fatigue Science ReadiSupervise | 시간별 예상 위험, 감독자 알림, 휴게 등 개입 기록; 시간관리/근태 연계 및 선택적 웨어러블 | 위험 시점과 실제 운영 조치의 로그 | 개인 위험점수 자동 배치 및 웨어러블 기능은 TAKT 범위에서 제외. https://fatiguescience.com/how-it-works |
| Siemens Tecnomatix Jack / Task Simulation Builder | 수동 조작의 자세·도달·하중·반복·회복 요구 분석, MTM-1 시간평가 기능 소개; 2013년 Jack 8의 fatigue analysis 기능 | 수동작업 인간공학 검토를 별도 어댑터로 두고 자동장비 처리시간과 분리 | 전 교대 수면피로 및 반도체 결함 예측 성능 not found. https://blogs.sw.siemens.com/tecnomatix/how-to-reduce-workplace-injuries-with-jack-human-simulation-software/ ; https://blogs.sw.siemens.com/tecnomatix/Jack-Version-8-is-now-available/ |
| HSE FRI / Network Rail 배포 | 근무표·휴게·작업 특성에서 FI와 RI를 분리해 산출 | 규칙 엔진과 별개로 역사적 벤치마크 | 철회·오용 경고, 자동 안전 승인 금지. https://safety.networkrail.co.uk/fatigue-improvement-programme/ |

SAP와 Siemens는 각각 시간/임금 처리와 인간공학 검토의 대표 사례이지 SAFTE와 동일한 종류의 도구가 아니다. FAID/Readi의 모델 성능은 벤더 설명만으로 공장 품질 예측이 검증됐다는 뜻이 아니다. 기존 보고서의 공개 R 코드 FIPS는 별도 연구 비교 도구로 유지하고, 이번 조사에서는 다른 실무형 계산기 공개 접근 경로 및 FRA 검증 보고서를 추가한다.

### 4.1 벤더 사례에서 배울 것과 버릴 것

- Fatigue Science의 Juanicipio 광산 사례는 24시간 생산, 12 h 주야 교대, 153명에게 ReadiWatch를 지급한 운영 및 특정 점수 70 미만 시 지하 업무 대신 지상 업무 배정을 보고한다. 이는 벤더 사례이며 광산의 운영기준이다. 그 임계값의 반도체 적합성, 독립 대조시험 및 생산수율 분모가 있는 결과는 **not found**. 개인 웨어러블과 선별을 복사하지 않고 위험 시점의 대체 역할과 개입 기록 구조만 참고한다. https://resources.fatiguescience.com/case-studies/juanicipio-underground-readi .
- Ok Tedi Mining 사례에서는 635명 이상, 5개 운영부문, 33대의 24시간 운행 차량에 대한 피로 위험관리 적용이 소개된다. 사용자 수는 적용 규모이며 감소한 사고의 수나 모델 정확도가 아니다. 표준화된 반사실·사고노출 분모는 **not found**. https://resources.fatiguescience.com/case-studies/ok-tedi-readi .
- CIRCADIAN의 알루미늄 제련소 컨설팅 사례는 8 h 교대에서 12 h로의 변경을 노사 협의 과정에서 비교했다. 작업부하, 환경 노출, 회복을 포함한 일정 변경 검토라는 업무 흐름에 가치가 있으며, 해당 사례에서 원시 작업별 오류·회복 데이터와 독립 검증된 감소율은 **not found**. https://ipv4.circadian.com/case-study-smelting .

**실무와 학계의 차이:** 일정 규칙 검사, 위험 집중 구간 표시, 기록 가능한 개입, 직무 인간공학 평가가 벤더·기관의 실제 공개 산출물이다. 이를 작업별 불량확률과 노동 처리율을 자동 도출하는 하나의 수학 모형으로 합칠 근거는 이번 조사 범위에서 **not found**. 학술 모형의 정교한 잠재 상태보다 운영 데이터의 분모·업무 경계·실제 개입 가능성이 먼저다.

## 5. 산업 운영 사례와 보고된 사고/오류 수치

### 5.1 Alcoa: 근무시간 트리거와 현장 조치가 결합된 사례

IAI, *Guidelines for Developing Fatigue Risk Management (FRM) Systems*, November 2020, p. 9의 Alcoa 사례. https://international-aluminium.org/wp-content/uploads/2024/03/final_guidelines_for_developing_fatigue_risk_mana.pdf .

2018년 12월 전사 표준 안내 이후 사업장 차이 분석, 대책 비용 산정과 교육을 수행한 것으로 보고된다. 12 h 교대/60 h 주간 기준 초과 시 감독자의 확인, 예방 대책 등을 요구하는 자체 운영 기준이 포함된다. 실제 교대-오류 원자료와 시행 전후 노출당 상해율, 독립 대조군 효과는 **not found**. 따라서 사례에서 직접 채택할 것은 규칙 버전, 예외 검토, 감독자 대응, 개선안 비용 장부 및 추적이다. 과거의 산업 사고에 피로가 기여할 수 있다는 사실만으로 특정 사건의 모든 원인을 피로로 귀속하지 않는다.

### 5.2 미국 광업: 대규모 상해 기록의 근거와 한계

Lee S Friedman, Kirsten S Almberg, Robert A Cohen (2019), *Occupational and Environmental Medicine*, 76(6):389–395, DOI 10.1136/oemed-2018-105558. 공개 원문: https://pmc.ncbi.nlm.nih.gov/articles/PMC6585269/ ; https://doi.org/10.1136/oemed-2018-105558 .

| 자료 및 조건 | 보고치 | 해석 |
|---|---:|---|
| MSHA Part 50, 미국 광산 1983–2015, 근무 시작 후 9 h 이상에서 발생한 상해 | 52,206건, 전체 분석 상해의 9.6% | 9 h 이상에 노출된 정상 노동시간을 분모로 한 오류 확률이 아님 |
| 9 h 이상에서의 상해 비중, 1983년 vs 2015년 | 5.5% → 13.9% | 시간대·장시간 근무 구성과 산업변화가 혼재 |
| 장시간 근무 중 상해의 사망 결과 보정 OR | 1.32 (95% CI 1.18–1.48) | 이미 발생한 상해의 중증 결과 관련 오즈비 |
| 장시간 근무 중 상해의 복수 근로자 부상 결과 보정 OR | 1.73 (95% CI 1.58–1.89) | 전체 작업기회에 대한 사고율의 배수가 아님 |

원문 관찰자료는 근무 시작과 사건시각으로 경과시간을 구성한다. 실제 휴게, 정상 교대별 위험 노출 및 사생활/수면이 모두 측정된 것이 아니다. 해당 논문은 광산의 상해 관련 자료이고 반도체 검사나 recipe 조작의 위험으로 전이할 수 없다. 근거 질: 대규모 산업 행정자료를 활용한 후향 관찰연구, 직접적인 피로 원인 분리 및 과업별 제품 품질 보정 불가. 원문 위 URL.

### 5.3 철도: 산업 수준의 피로 모델 검증을 실제로 어떻게 수행했는가

Steven R. Hursh, Thomas G. Raslear, A. Scott Kaye, Joseph F. Fanzone Jr. (2008), *Validation and Calibration of a Fatigue Assessment Tool for Railroad Work Schedules, Final Report*, FRA DOT/FRA/ORD-08/04. 원문 및 카탈로그: https://railroads.fra.dot.gov/sites/fra.dot.gov/files/fra_net/2899/ord0804.pdf ; https://railroads.fra.dot.gov/elibrary/validation-and-calibration-fatigue-assessment-tool-railroad-work-schedules-final-report .

| 보고서의 검증 정보 | 수치·의미 |
|---|---|
| 비교 | 인적 요인 사고 400개와 비인적 요인 사고 1,000개에 앞선 30일 근무 이력 |
| 노출 분모 | 57,000개 이상 근무 시작, 100만 개 이상 30분 근무 구간을 모델 점수로 분류 |
| 인적 요인 사고 위험과 SAFTE effectiveness 점수의 관계 | r = −0.93, p < 0.01 |
| 비인적 요인 사고 위험과의 관계 | r = −0.14, p > 0.05 |
| 보고서의 운영상 해석 | effectiveness 70 미만에서 인적 요인 사고 위험의 신뢰할 만한 상승을 관찰; 이 점수에서 모든 업무가 안전하지 않다고 단정하지 않음 |

위 수치는 FRA 보고서의 집계 및 검증 결과이며 임상 진단이나 개별 작업 오류 확률이 아니다. 특히 해당 노출은 사고에 연계된 이력의 표본이라는 제한이 있다. TA​​KT가 가져올 것은 점수별 노출분모를 갖는 검증과 인적/비인적 원인의 분리다. 고장·소모품 등 독립적으로 주입한 사건을 피로와 아무 관련 없는 음성대조로 활용하면, 모든 설비 이벤트를 피로로 설명하는 모델을 탐지할 수 있다. 개별 원인 라벨은 실제 분석에 사후 오라클로만 사용한다. 반도체에 대한 threshold 70, 공개 사고 연계 전체 근무표 및 전체 구현 소스는 **not found**.

FRA의 Thomas Raslear (2013), DOT/FRA/ORD-13/33, *Criteria and procedures for validating biomathematical models of human performance and fatigue*는 해당 여객 철도에 대한 근무표 분석 모델의 과학적 유효성 평가와 위험 일정 식별 절차를 제시한다. 산업 규제기관이 검증 모델을 요구하는 선례이지만 철도 규정을 반도체 의무로 전이하지 않는다. https://railroads.fra.dot.gov/elibrary/criteria-and-procedures-validating-biomathematical-models-human-performance-and-fatigue .

### 5.4 사용자 지정 OSHA/NIOSH 및 의료 비교: 수치를 운영계수로 바꾸지 않는다

지정한 3개 URL은 모두 열어 확인했다. OSHA의 Overview는 연장·불규칙 근무의 위험과 교육/예방, NIOSH Fatigue and Work(2026-07-14 표시)는 비표준 일정 외에 물리/정신 작업 요구·열·스트레스 및 주의·판단에 미치는 영향을 제시한다. https://www.osha.gov/worker-fatigue ; https://www.cdc.gov/niosh/fatigue/about/ . NIOSH 간호 교육 문서의 2022-04-28 검토 표시도 확인했다.

| 자료 | 공표된 수치 | 증거 성격 / 전이 제한 |
|---|---|---|
| OSHA Hazards | 주간 대비 저녁 +18%, 야간 +30% 사고/상해율; 12 h/일 근무 관련 상해 위험 +37% | 기관의 문헌 요약, 각각의 비교군·분모 원저에 한정. https://www.osha.gov/worker-fatigue/hazards |
| NIOSH 의료 안전문화 모듈 2 | 주간 대비 야간 +28%, 저녁 +15% 사고/오류 위험 | 의료 교육용 요약. OSHA와 수치가 다르며 같은 모형 계수 아님. https://www.cdc.gov/niosh/learning/safetyculturehc/module-2/9.html |
| NIOSH 간호 교대 교육, 2020 | 가능하면 14–16시, 교대 9시간 이후, 특히 야간 02–06시의 고부담 작업을 줄이도록 권고 | 의료 운영 권고 시점이며 피로 발생을 보장하거나 반도체의 업무 금지 시간을 의미하지 않음. https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod5/13.html |

의료의 정책 비교에서는 Landrigan 등의 2004년 연구(NEJM 351:1838–1848)와 2020년 ROSTERS 연구(NEJM 382:2514–2523)의 결과 방향이 달랐다. 앞선 일반 보고서에서 수치를 이미 검토했으므로 본 보고서의 추가 의미는 교대 단축과 동시에 인원/인수인계/담당 업무량이 변경되면 정책 전체의 결과가 달라질 수 있다는 점이다. 원저: https://doi.org/10.1056/NEJMoa041406 ; https://doi.org/10.1056/NEJMoa1900669 . 환자일당 의료 오류와 반도체 로트당 조작 오류 간 검증된 환산식은 **not found**.

### 5.5 어떤 수치를 신뢰할 것인가

| 자료 종류 | 상대적 증거 가치 | 사용처 |
|---|---|---|
| 법규/발행기관 표준 | 적용범위와 조항에 관한 권위, 인과효과 계수에 대한 증거는 아님 | 하드 규칙 및 위험 평가 |
| HSE/OSHA/NIOSH 지침 | 예방 방향과 현장 경고 | 일정·작업 위험 선별 |
| FRA 산업 검증, MSHA 관찰연구 | 구체적 분모·비교군·검증 대상에서 해석 가능, 업종 전이 한계 | 외부 벤치마크와 검증 방법 |
| 산업협회/기업 사례 | 실제 운영 프로세스의 존재와 적용 규모 | 조치 흐름·검토 기록 |
| 벤더 소개 | 기능 설명, 독립 결과 보증 아님 | 인터페이스·시나리오 설계 |
| 반도체 업무별 오류·회복 원자료 | 직접적인 보정에 필요한 증거 | 공개 데이터 not found |

이는 본 보고서의 증거 분류이며 기관이 매긴 등급표가 아니다. 출처는 각 앞 절의 자료다.

## 6. 공개 데이터와 재사용 가능 코드 — 기존 조사에 추가하는 후보

| 후보 | 공개 접근과 실제 활용 가능성 | 제약 | 출처 |
|---|---|---|---|
| MSHA Open Government Data, 사고/상해/질병 | 2000년 이후 사고 보고 자료. Form 7000-1 출처, document number 식별자, 상해 유형·손실일수 등 | 사고 없는 작업기회 없음. 광업 자료이며 반도체 오류가 아님 | https://arlweb.msha.gov/opengovernmentdata/ogimsha.asp ; https://catalog.data.gov/dataset/msha-accident-injuries-data-set |
| MSHA Part 50 사고 파일 및 고용시간 파일 | 연도별 raw 파일, 고용정보와 사고정보 별도 제공. 2026년 3분기 파일의 2026-11-19 갱신 표기 | 사업장/기간별 총 노동시간과 근무 시작 후 경과시간별 노동시간을 혼동하지 않음. 스키마와 누락 먼저 확인 | https://arlweb.msha.gov/STATS/PART50/p50y2k/AITABLE.HTM ; https://arlweb.msha.gov/STATS/PART50/p50y2k/AETABLE.HTM |
| NIOSH Mining Data & Statistics | 산업 부문별 노동시간·상해율 및 상해 비용 도구 | 근무표별 오류 보정에 필요한 정상 노출기회는 not found | https://www.cdc.gov/niosh/mining/data-stats/ ; https://www.cdc.gov/niosh/mining/data-stats/methodology.html |
| FRA 2008 검증 및 2019 유지보수 작업자 연구 | 공개 보고서의 검증 설계·집계 결과. 2019년 보고서는 10개 철도사의 사건 관련 10일 근무 일정 자료를 사용 | 원시 기록의 공개 다운로드 링크 not found | https://railroads.fra.dot.gov/elibrary/validation-and-calibration-fatigue-assessment-tool-railroad-work-schedules-final-report ; https://railroads.fra.dot.gov/elibrary/data-analysis-maintenance-way-worker-fatigue |
| Network Rail의 FRI Excel xlsm | 공식 산업 운영자 페이지의 첨부에서 다운로드 접근 경로 확인 | 구형/철회 도구. 매크로 및 독립 재현 검증·재배포 권리 미확인 | https://safety.networkrail.co.uk/fatigue-improvement-programme/ |
| Readi/FAID/FAST/Jack | 제품 및 검증 문서 공개; 실행 가능한 전체 공개 원코드·재현환경은 이번 조사에서 not found | 기능의 존재와 코드 재사용 가능성을 구분 | https://help.fatiguescience.com/en/articles/6148486-introduction-to-simulate-the-readianalytics-feature-providing-instant-insights-into-fatigue-in-schedules ; https://www.interdynamics.com/fatigue-risk-management-solutions/fatigue-risk-management-products/faid-quantum-software/ ; https://railroads.fra.dot.gov/elibrary/validation-and-calibration-fatigue-assessment-tool-railroad-work-schedules-final-report ; https://blogs.sw.siemens.com/tecnomatix/Jack-Version-8-is-now-available/ |
| 기존 보고서의 OSHA ITA 및 FIPS | 기존에 정리한 공개 데이터와 R 연구 모형 | 이번에는 새로운 데이터 다운로드/코드 실행 안 함; 허가·모델 출력·적용성 별도 검증 | https://www.osha.gov/itadata ; https://github.com/humanfactors/FIPS ; https://doi.org/10.21105/joss.02340 |

**분모 검산 방법:** 사건이 발생한 행만 이용하는 다음 값은 사건의 구성 비율이다.

$$
F_{\mathrm{late}}=\frac{N_{\mathrm{incident,\ elapsed}\ge h_0}}{N_{\mathrm{incident,\ all}}},
$$

h_0 [h]는 정의한 교대 경과시간 기준. 반면 다음 값은 위험 노출당 사고율이다.

$$
\widehat\lambda_b=\frac{N_{\mathrm{incident},b}}{H_b},\qquad
RR_{b/r}=\frac{N_b/H_b}{N_r/H_r}.
$$

H_b [person-hours]는 정상 근무까지 포함하여 경과시간/위험점수/업무 b에 해당하는 실제 노출 합, N_b는 같은 범위 사건 수. 기준 r의 노출이나 사고가 0인 경우 유한 RR을 임의 생성하지 않는다. H_b가 없으면 해당 구간 위험률은 **not found**. 이 정의는 제안된 검산이며 FRA의 노출대비 사건 검증 및 MSHA 보고자료 구조를 참고한다(위 URL).

원시 파일 다운로드 및 모델 적합/코드 실행은 이 보고서에서 수행하지 않았다. MSHA가 공개 데이터임을 확인했어도 바로 반도체 작업 오류용 훈련 데이터라는 뜻이 아니다. 실제 반도체 근무표·휴게·정상/오류 기회·검사·품질을 함께 가진 공개 데이터와 그러한 데이터로 독립 검증을 마친 생산용 피로 오류 코드: **not found**.

## 7. 노동시간·품질·안전을 장부에서 분리

### 7.1 시간 유형 및 비용

SAP의 급여 문서는 시간 임금유형(기본, 초과, 보너스, 교대 관련 보상 등)을 구분한다. 근거: https://help.sap.com/docs/PRODUCT_ID/d3bc4479e3344626be836c03a5c6962f/233ac2531bb9b44ce10000000a174cb4.html . 다음은 TAKT 장부 정의다.

$$
C_{\rm labor}=\sum_i\int_{0}^{T}\left[w_i(t)I_{\rm paid}(i,t)+\sum_{\ell}v_{i\ell}(t)I_\ell(i,t)\right]dt
+C_{\rm contract}+C_{\rm training}.
$$

T[h]는 지평, w_i[통화/h]는 기본 시간 단가, I_paid는 유급 구간의 지시함수, v_iℓ[통화/h]는 실제 정책에 따라 부과되는 추가 단가(연장·야간·휴일 등), I_ℓ는 적용 지시함수, 추가 고용/교육의 비용은 이미 임금에 포함되지 않은 부분만 합산. 실제 합산·가산방식은 법역 및 사업장 규칙에 따르며 유급휴게가 있다면 생산량 0이라도 노동비가 발생한다. 예를 들어 적용 대상 한국 사업장의 제56조 최소 야간 가산을 시간당 통상임금 w의 0.5w로 별도 기록할 수 있다(22–06시, 적용 조건 전제; 법령 URL https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1012828203 ).

전체 시간 장부에서 다음 등식을 확인한다.

$$
H_{\rm scheduled}+\Delta H_{\rm actual}=H_{\rm manual}+H_{\rm monitoring}+H_{\rm handoff}+H_{\rm waiting}+H_{\rm breaks}+H_{\rm other}.
$$

각 항은 중복 없는 인시 [person-hours]; 교대 밖 콜아웃, 결근, 인계 초과는 ΔH_actual에 반영. 유급 여부와 작업 여부는 서로 다른 축이다. 이 등식은 모델의 회계 검산이다.

### 7.2 오류가 발생했을 때 품질과 비용 연결

작업 j의 기회당 초기 오류율 e_j = E_j/N_j, 차단율 b_j = B_j/E_j, 불량 도달율 d_j = D_j/N_j. E_j: 정의한 초기 오류 건수, B_j: 그 오류 중 인터록/확인으로 차단한 건수, D_j: 최종 결함에 도달한 작업 기회, N_j: 해당 정의의 전체 작업기회. 동일 로트에 여러 오류가 날 수 있으므로 로트 불량률은 로트 단위 별도 분모를 사용한다. 검사가 누락된 경우 error_observed=0으로 대체하지 않는다.

$$
C_{\rm quality}=C_{\rm scrap}+C_{\rm rework}+C_{\rm retest}+C_{\rm containment}+C_{\rm escaped\ defect}.
$$

예상 손실을 선별에 쓰려면 작업기회 q의 상호 배타적인 결과 경로 o를 정의하여

$$
\mathbb E[C_{\rm quality}\mid \text{plan}]=\sum_q\sum_o P(o\mid q,\text{plan})\,c_{qo}
$$

로 계산한다. 각 c_{qo} [통화]에는 이미 다른 비용 장부에 있는 인건비·설비 정지비를 중복 포함하지 않는다. 이 식은 모델 설계이지 공개 원가값이 아니다. SEMI의 오류 방지 및 인간-기계 분담 원칙과 IEC의 경보 대응 구조가 계측 설계의 근거다. https://store-us.semi.org/products/s00800-semi-s8-safety-guideline-for-ergonomics-engineering-of-semiconductor-manufacturing-equipment ; https://webstore.iec.ch/en/publication/65543 .

안전상 제약과 경제 판단을 구별한다. 법적·현장 hard limit, 안전중요 업무 커버리지, 승인 없는 예외는 비용 이득으로 상쇄하지 않는다. 상해 예상값은 별도 노출 지표로 두고 임의 화폐가치로 안전 위반을 최적화하지 않는다. NIOSH는 위험원 제거 및 공학적 통제를 행정적 대책보다 우선 고려하는 인간공학 통제 계층을 제시한다. https://portugues.cdc.gov/niosh/ergonomics/ergo-programs/implement.html .

노동 단가, 품질 비용, 공정별 오류 확률 및 검사 누락률은 사업장 자료가 없으므로 **not found**.

## 8. 반도체 12단계에 대한 작업 설계 적용

다음은 실제 특정 fab에서 확인한 직무 목록이 아니라 사용자 제공 12단계에 대한 **계측 후보**다. 실제 자동화 수준, 장비 종류 및 표준작업서에 따라 삭제/수정한다. 공통 근거는 SEMI S8, ISO 10075-2, IEC 62682, Siemens Jack 문서이며 각 공정의 피로 인과계수는 **not found**. https://store-us.semi.org/products/s00800-semi-s8-safety-guideline-for-ergonomics-engineering-of-semiconductor-manufacturing-equipment ; https://www.iso.org/standard/76686.html ; https://webstore.iec.ch/en/publication/65543 ; https://blogs.sw.siemens.com/tecnomatix/how-to-reduce-workplace-injuries-with-jack-human-simulation-software/ .

| 공정 | 노동 개입 후보 | 노출 및 오류 분모 후보 | 가능한 운영·설계 레버 후보 |
|---|---|---|---|
| Clean | 로트 확인, 투입, 용액/상태 확인 및 경보 대응 | 로딩·확인·조작 건 | 로트 대조, 적격 대체, 자동 인터록 |
| Resist coat | recipe 선택/확인, 소모품 교환, 상태감시 | recipe 개입 및 교환 건 | 선택 UI 개선, 교환 시 인계/확인 |
| DUV exposure | 작업 큐·lot/reticle 확인 및 예외 대응 | 설정 및 확인 기회 | 권한/검증, 예외의 이중 확인 |
| Develop | 장비 상태/설정 확인, 로트 이동 | 설정·이송 기회 | 표준화, 작업 분담 |
| Plasma etch | recipe 확인, 경보 분류·대응 | 개입 건, 감시시간 및 경보 건 | 경보 정비/대응 커버리지 |
| Post-etch metrology | 샘플링·측정·판정·재측정 | 판정 건, 독립 재검의 정답 분모 | 반복 검사 분산, 판정 UI 개선 |
| Dicing | 로딩·정렬 확인, 날 교체·예외 처리 | 설정·교체·확인 기회 | 적격 작업자, 표준확인 |
| Die attach | 수동 공급·설정·품질확인 | 개입 및 검사 건 | 보조기구·업무 순환 |
| Wire bonding | 설정·검사·경보 대응 | 입력/판정/대응 기회 | 시각 부담 완화, 작업 교대 |
| Molding | 투입·전환·유지보수 | 준비/변경 건, 필요한 경우 열 노출시간 | 보조 장치, 구역별 보호휴게 |
| Final electrical test | 검사 프로그램·결과 분류·예외 처리 | 판정·재검·설정 기회 | 검사 규칙/확인, 고부담 판단 분산 |
| Mark & pack | 식별·표시·포장·출하 대조 | 표시/포장/대조 건 | 바코드·자동 대조, 반복부담 경감 |

물리 엔진의 자동 반응시간, 온도곡선, 에칭률을 피로지수로 직접 낮추지 않는다. 설비의 실제 작업 시작을 위한 노동자 자원 조건, 수동 준비시간, 개입 오류나 검출 지연을 연결한 뒤 물리적 결과를 모델링한다. 작업자가 완전 휴게에 들어가도 자동 설비가 자율 운전 가능한지 여부는 표준작업 절차에 따라 결정한다. 자동운전의 노동 커버리지나 작업별 허용 인원은 **not found**.

## 9. 실무적 인력 배치 시험과 홀드아웃 검증

### 9.1 먼저 실무 기준판을 구축

현재 가동 중인 계획/실제 근무표를 기준 A로 기록한다. HSE가 권하는 위험평가 및 업무량/근무시간 관리와 IAI의 기준선 및 개선대책 계획을 참고하되, 본 절의 시험 팔·통계 판정은 TAKT 제안이다. 출처: https://www.hse.gov.uk/humanfactors/topics/fatigue.htm ; https://international-aluminium.org/wp-content/uploads/2024/03/final_guidelines_for_developing_fatigue_risk_mana.pdf .

| 시험 팔 | 변경 | 반드시 비교·기록할 항목 |
|---|---|---|
| A | 현행 근무표/배치 | 수요·제품·실제 근태·휴게 준수·기초 품질 |
| B | 8 h vs 12 h 등 허용되는 교대 대안 | 같은 외생 수요, 가능하면 같은 과업 노출 및 자격, 인계 횟수와 유급인시 |
| C | 보호휴게 및 적격 relief 자원 | 실제 휴게율, 동시간 감시 커버리지, 대기와 노동비 |
| D | 연속 고부담 업무 분산, 업무 교대 | 부담 종류가 달라지는지, 교대 후 교육/인계 비용, 처리량 |
| E | 초과근무 대신 인력 충원/대체 | 실제 duty 이력, 숙련 자격, 수당, 양품 및 납기 |
| F | 경보 합리화·검증 UI·공학적 보조장치 | 업무기회 및 실제 오류·차단·누락, 장비 상태와 설치비 |

위험성이 높거나 위법한 배치는 실제 현장 시험으로 강제하지 않는다. 모든 비교에는 실제 수요와 품질 요구를 동일하게 유지하고, 자격·안전 제약을 먼저 확인한다. 사람이 적게 작업해서 오류 건수도 줄어든 경우를 품질 향상으로 판정하지 않는다.

동일 외생 수요를 유지하는 정책 총효과와 동일 1인당 작업 노출 조건에서의 기전 비교를 분리한다. 전자는 실제 인원 변화에 따른 부하 변화까지 포함하고 후자는 피로에 대한 측정 가설을 평가한다. 외생 수요와 제품·설비 난수를 대응시켜 동일 시드 쌍으로 비교한다. 실제 완료 업무가 달라진 경우 두 팔을 동일한 관측 기회라고 억지로 만들지 않는다. 의료 ROSTERS 시험의 업무량 문제에서 얻은 교훈: https://doi.org/10.1056/NEJMoa1900669 .

### 9.2 규칙 검증, 모델 검증, 운영 성과 검증은 다른 단계다

1. **규칙 엔진:** 근무시간, 자정 횡단, 초과근무, 교대 사이 긴급 호출, 휴게 중 호출, 인계 초과시간, 정책 버전 및 예외 승인에 대한 테스트. 규칙 불충족은 조치가 필요한 조건이지 작업자의 생리 상태의 판정이 아니다.
2. **모델 적합:** 직무별 정상 기회와 오류 기회, 작업량 및 실제 보호휴게 기록을 가지고 모델을 학습한다. 정확히 같은 종류의 과업에서 노출 수준별 오류/처리시간 차이를 확인한다. 실측 수면정보 없이 일정 수준 모델로 제한한다.
3. **홀드아웃:** 교대/팀/날짜 단위로 분리하여 후속 교대 전체를 미사용 자료로 유지한다. 하나의 교대의 업무를 임의로 train/test에 섞지 않는다. 미래 교대 및 학습에서 드문 업무 조합은 별도 OOD(범위 외) 표시.
4. **대안 운영 검증:** 후보를 선택한 시드와 최종 평가 시드를 분리한다. 독립 시드 쌍에서 비용, 작업별 오류, 양품·미완료, 납기, 위험 노출, 커버리지, 휴게 준수를 비교한다. 실제 공장 검증은 승인된 운영 변경을 관찰하고 안전 요건을 우선한다.
5. **감사:** 효과가 없거나 자료가 부족할 때에는 미검증으로 표시하며, 안전에 필수인 조치를 제거하지 않는다.

FRA가 인적 요인 사고와 비인적 요인 사고를 대비하고 노출분모를 사용한 방법은 작업 특이적 모델을 검증할 실무 선례다. https://railroads.fra.dot.gov/elibrary/validation-and-calibration-fatigue-assessment-tool-railroad-work-schedules-final-report .

### 9.3 보편 배수를 기각할 수 있는 시험 계약

M0 = 작업별 기준 오류·처리시간, 피로 항 없음. M1 = 모든 업무에 같은 시간대/교대 길이 배수. M2 = 일정·노출·작업별 회귀. M3 = 일정·누적 상태·작업별 위험 모형. 외부 FRI는 별도 선별 benchmark. 모델들은 이 연구의 제안이다.

업무 j와 검증 셀 b(교대 종류, 실제 휴게 이후 노출, 부하 수준 등)의 정상/오류 기회를 포함해,

$$
\mathrm{Observed}_{jb}=\frac{\sum_{q\in jb}y_q}{N_{jb}},\qquad
\mathrm{Predicted}_{jb}=\frac{\sum_{q\in jb}\widehat p_q}{N_{jb}},
$$

$$
\Delta_{jb}=\mathrm{Observed}_{jb}-\mathrm{Predicted}_{jb},\qquad
\mathrm{Brier}_j=\frac{1}{N_j}\sum_{q\in j}(y_q-\widehat p_q)^2 .
$$

y_q[0/1]는 사전 정의한 오류 발생(관측 불완전이면 별도 표식), N은 해당 기회의 수. Δ는 확률 차이, Brier는 무차원 손실. 시간 지표의 MAE는 예측과 실측 시간 차의 절댓값 평균 [min 또는 h]으로 별도 보고한다. CI는 교대 또는 사업장 등 상관을 고려한 단위로 계산한다. 규칙 위반률은 교대수 분모와 실제 위반시간을 함께 제시한다.

가상의 판정 계약: 업무 j별 허용오차 ε_j, 비용/양품/납기 비교 한계, 요구 표본수와 OOD 조건을 사전 합의한다. 충분한 자료에서 M1의 직무별 보정 오차가 허용오차를 벗어나거나 사전 비교 기준을 충족하지 못하면 reject. 적합 자료가 없으면 not found/inconclusive이지 합격이 아니다. M3가 M0 또는 M2보다 실제로 잘 맞지 않으면 단순 모형을 유지한다. 전체 평균만 맞고 특정 업무의 오류를 잘못 예측하는 모델은 채택하지 않는다. ε_j와 요구 표본수 및 현재 모델 정확도는 **not found**.

정책 평가에서 위험만 줄이면서 생산을 멈추는 편법을 막기 위해 정지·미완료·재작업·양품·유급인시·보호휴게·안전 위반을 함께 기록한다. 계획을 모두 처리하지 못하면 지평 끝 미완료 작업을 별도 장부에 남긴다. 같은 시드 r의 차이 Y_{B,r}−Y_{A,r}를 비용·품질·안전별로 기록하고 짝별 차이의 평균과 불확실성을 보고한다. 안전상 하드 제약은 평균비용 개선으로 상쇄할 수 없다.

## 10. AMS 연결과 현장 대응: 위험 요인을 레버와 연결하되 책임을 자동 귀속하지 않기

사용자 제공 AMS는 감지와 원인 후보 순위, 원인 군집, 확률나무, 레버 추천을 수행한다. 현재 what-if의 시간이 약 79초여서 120초 예산으로 평가 가능한 후보가 사실상 하나라는 조건을 고려한다. 피로 모듈을 추가한다고 이 원인 순위 문제가 해결된다고 주장하지 않는다.

제안하는 두 단계 평가:

- **1단계(경량 선별):** 계획 근무표·자격·커버리지·휴게 및 실제 시간 규칙으로 불가능한 후보를 제외하고, 직무 노출과 검증된 국소 위험 모델만으로 각 후보의 위험/비용 변화 구간을 계산한다. 근무표 변경에 따라 현재 수행 중인 작업과 인계도 검토한다. 근거가 없는 국소 계수는 null로 두고 순위를 억지로 정하지 않는다. 계획표를 별도로 비교하는 ReadiAnalytics의 운영형 기능과 HSE 위험관리 절차가 참고 사례다. https://help.fatiguescience.com/en/articles/6148486-introduction-to-simulate-the-readianalytics-feature-providing-instant-insights-into-fatigue-in-schedules ; https://www.hse.gov.uk/humanfactors/topics/fatigue.htm .
- **2단계(재시뮬레이션):** 살아남은 후보를 물리/생산 시뮬레이터에서 비교한다. 새로운 후보의 선별 속도와 정확도, 기존 79초 대비 개선량은 실험 전 **not found**. 선택한 후보의 재실행 결과를 기준판과 비교하고 실제 조치에 필요한 승인 및 비용을 별도 검증한다.

| AMS 노드/판정 | 추가하거나 분리할 현장 정보 |
|---|---|
| 운영 상태 | 설비 상태 외에 역할별 커버리지, 계획/실제 교대 및 호출 |
| 센서 패턴 | 업무 경보의 빈도·대기·미해결 시간, 확인 작업의 횟수; 건강/생체센서 미수집 |
| 원인/확률나무 | schedule exposure, workload, HMI/설비 설계, handoff, 자격/커버리지와 비인적 원인을 구분 |
| 레버 후보 | 보호휴게 확보, 자격 있는 대체, 업무량 분산, 작업 전환, 인계/확인, 알람 및 UI 개선 |
| 결과 | 위험 노출 감소, 미래 예방, 실제 발생 오류 차단, 물리적 고장 제거, 자연 종료 별도 계측 |
| 추천 불가 | 계수 불명, 대체 인력 없음, 위험 제약 위반, 현재 조치 중복 등 명시 |

짧게 자연 종료하는 사람 이동·사건·차량 이벤트를 피로회복 또는 레버 성공으로 계산하지 않는다. 이미 잘못 처리된 작업을 미래 휴게로 소급해 복구할 수 없다. 오류 예방을 평가할 때는 공통 수요/노출의 반사실 비교를 사용한다. 사내 잠정 계측에 기반한 설계 제안이며 AMS의 실제 원인 순위와 레버 해결률이 얼마나 향상되는지는 **not found**.

## 11. 실무 수용 시험과 도입 단계

| 수용시험 | 통과 기준(설계 계약) |
|---|---|
| 규칙 버전 | 동일 시각/관할/업무에 동일 버전, 법규와 권고의 판정을 분리 |
| 계획-실제 차이 | 인계 초과/콜아웃/교환이 실제 근무 및 회복 기회에 일관 반영 |
| 보호휴게 | 실제 업무 해제와 호출 대기 구분; 인력 부족 시 무조건 휴게 성공으로 기록하지 않음 |
| 직무 자격과 자원 | 같은 역할 슬롯의 중복 배치/최소 자격 위반 방지 |
| 축약 모델 | 상태 범위·시간 단위·구간 분할·snapshot/restore 검산, 계수 없으면 null |
| 업무 사건 | 하나의 조작 오류를 tick과 작업 기회 양쪽에서 중복 발생시키지 않음 |
| 장부 | 유급휴게 및 추가 인력 비용, 재작업 비용과 기존 노동·정지비 중복 방지 |
| 안전 및 품질 | 보호휴게 위반/자격/법적 제한 선 통과; 작업별 정상 기회 포함 품질 검증 |
| 시간 제약 | 실제 120초 안에서 후보 선별+검증 횟수와 선택 성능 측정 |
| 운용 감사 | 근거, 불확실성, 적용 가능한 레버, 조치 전후 기록 및 승인; 개인 건강 판단 배제 |

우선 구현 순서: (P0) 근무표·자격·보호휴게·수당 원장과 규칙 프로파일 → (P0) 작업 기회와 결과 분모 기록 → (P1) 일정 선별과 작업별 회귀/누적모형의 합성 테스트 → (P1) 현장 자료로 작업별 홀드아웃 보정 → (P2) AMS 레버 연결·성능검증. 표준준수 인증, 생산용 모델의 합격 또는 실증 효과를 주장하는 단계가 아니다. 실제 데이터에서 불확실성이 해소되지 않으면 게임 시나리오로 남긴다.

## 12. 확인하지 못한 증거 및 조사 한계

| 필요한 자료 | 상태 |
|---|---|
| 12개 반도체 공정의 실제 수동/자동 작업 분담 및 공정별 인력 기준, 교대표 | not found |
| 직무·업무 노출·실제 보호휴게별 오류율·처리시간·회복계수 | not found |
| 산업표준 또는 벤더로부터 직접 얻은 반도체 피로-품질 변환 공식 | not found |
| 해당 사업장의 적용 법규 예외/노사협약/임금 및 품질 원가 | not found |
| 범용 교대 배수가 반도체 작업별 정확도를 충족한다는 근거 | not found |
| FRMS 도입 효과를 TAKT에 적용할 수 있는 원시 실험 데이터 | not found |
| FRA/FAID/SAFTE/Readi/Jack의 완전 공개 구현 및 TAKT에서의 성능 | not found |
| FRI 계산기의 로컬 실행·원문 재현 및 수치 비교 | 미실시 |
| 새로운 운영 모델을 실제 시뮬레이터에 구현·검증한 결과 | 미실시 |
| AMS 원인/레버/해결률 개선 수치 | not found |

일반 검색으로 확인한 서술형 조사이며 체계적 전수 조사나 산업 현장 인터뷰를 수행하지 않았다. 기존 일반 보고서에서 다룬 학술 문헌은 필요한 비교에만 인용했다. ISO/IEC/SEMI/API의 유료 표준 전문은 미열람이며 공개 초록, 공식 소개, fact sheet 범위에 제한했다. RR446, API 2019 fact sheet, IAI 2020 보고서, FRA 2008 보고서는 웹의 PDF 텍스트를 열고 관련 절을 확인했지만 페이지 스크린샷 호출은 cache miss로 실패했다. 따라서 표/수식/수치는 텍스트 추출에서 확인 가능한 범위만 사용했다. 일부 SAP 도움말은 재열기에서 본문이 읽히지 않아 검색에 노출된 공식 문서 텍스트를 사용했다. 벤더 사례는 홍보 자료, 규제기관/산업협회 자료는 공개 지침 또는 보고자료의 지위로 표시했다. 공개 데이터 파일을 다운로드해 원자료 분석하지 않았고 도구/코드를 실행하여 검증하지 않았다. 근무표 모델·상태식·업무 매핑·시험 팔·AMS 조치는 본 보고서가 선택한 설계 제안이며 실증된 반도체 모델로 표시하지 않는다.

**결론:** 일반 보고서의 작업별 동적 모형 위에 이번 실무 관점의 핵심인 근무시간 규칙, 실제 휴게·인계·자격 커버리지, 업무별 노출 원장, 도구별 출력 구분 및 현장 대응 기록을 추가한다. 외부 위험점수나 근무표 기준으로 사람의 생산성을 자동 할인하지 않는다. 독립 검증된 작업별 오류 데이터가 없으면 실제 품질 효과는 미검증으로 표시한다.

## 13. 최종 대응표 — 이 관점이 우리 사례에서 바꾸는 것

| TAKT/AMS 변경 권고 | 뒷받침하는 출처 URL |
|---|---|
| 사람 탓이 아니라 설비/UI·과업·조직을 별개 노드로 모델링 | https://www.iso.org/standard/63785.html ; https://www.iso.org/standard/76686.html ; https://store-us.semi.org/products/s00800-semi-s8-safety-guideline-for-ergonomics-engineering-of-semiconductor-manufacturing-equipment |
| 법규·권고·회사 트리거의 별도 버전 및 위험평가/예외 승인 | https://www.hse.gov.uk/humanfactors/topics/good-practice-guidelines.htm ; https://www.hse.gov.uk/humanfactors/resources/api-fatigue-standard.htm ; https://www.api.org/-/media/apiwebsite/products-and-services/api_standards%20fact%20sheet%20for%20downstream_r01.pdf |
| 실제 근무시간/수당과 보호휴게/업무 노출의 이중 장부 | https://help.sap.com/docs/SUPPORT_CONTENT/erphcm/3354684687.html ; https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1012828203 ; https://www.osha.gov/worker-fatigue/prevention |
| 피로지수 FI, 상대위험 RI와 과업 오류확률을 분리; 외부 도구는 선별용 | https://fatiguemanagersnetwork.org/wp-content/uploads/Health-and-Safety-Executive_Fatigue-Risk-Index-for-Shift-Workers.pdf ; https://safety.networkrail.co.uk/fatigue-improvement-programme/ |
| 경보·수동 조작·인계·검사 기회를 별도 기록, 장비의 물리 반응시간을 피로로 할인 금지 | https://webstore.iec.ch/en/publication/65543 ; https://blogs.sw.siemens.com/tecnomatix/how-to-reduce-workplace-injuries-with-jack-human-simulation-software/ |
| 위험 시간대에 대체인력·휴게·업무 분산 및 개입 로그 | https://international-aluminium.org/wp-content/uploads/2024/03/final_guidelines_for_developing_fatigue_risk_mana.pdf ; https://help.fatiguescience.com/en/articles/6148486-introduction-to-simulate-the-readianalytics-feature-providing-instant-insights-into-fatigue-in-schedules |
| 교대별 정상 노출시간/작업기회 확보, 사고 비중·오즈비를 위험률로 오인하지 않기 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6585269/ ; https://arlweb.msha.gov/opengovernmentdata/ogimsha.asp |
| 미사용 교대와 인적/비인적 음성대조, 작업별 오류 보정 실패 시 보편 배수 거부 | https://railroads.fra.dot.gov/elibrary/validation-and-calibration-fatigue-assessment-tool-railroad-work-schedules-final-report ; https://railroads.fra.dot.gov/elibrary/criteria-and-procedures-validating-biomathematical-models-human-performance-and-fatigue |
| 동일 수요와 실제 업무량을 구분해 배치 계획 검증, 안전 먼저 | https://doi.org/10.1056/NEJMoa1900669 ; https://www.safeworkaustralia.gov.au/doc/model-code-practice-managing-risk-fatigue-work |
| 개인 수면/건강의 추론 및 개인 위험 점수에 의한 자동 인사결정 금지(우리 설계 제한) | https://www.cdc.gov/niosh/fatigue/about/ ; https://www.iso.org/standard/76686.html |
