---
id: X060-webgpt-practice
question_id: X060
domain: game-design
source: webgpt-practice
title: 자동 권고에 대한 플레이어 과신
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #37 — 권고 자체의 정확도와 별개로 사용자가 틀린 권고를 거부할 수 있는지 평가해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X060 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X060 보완 연구 보고서 — 현장에서는 오류 가능한 AMS 조언을 어떻게 감독하고 검증하는가

조사일: 2026-11-29 (KST). 대상: TAKT 공장·물류 시뮬레이션 게임의 AMS 조언, 계약, 맵 편집, 성장, NPC 및 최종 조치 화면.

## 0. 결론 및 조사 범위

**핵심 권고: AMS를 잘 믿게 만드는 것이 아니라, 정상적인 작업 절차 안에서 확인·수정·거부·보류할 권한과 근거를 실제로 사용할 수 있게 하고, 그 결과가 비용과 안전에 어떤 영향을 주었는지 계측해야 한다.** 공장에서는 감지·알림·조치·승인·실행·사후 확인의 역할을 분리하는 설계가 타당하다. 게임에서는 그 분리를 플레이어가 경험하도록 만들되, 반복 저위험 업무까지 일률적으로 강제 검토하게 만들지 않는다. 근거: IEC 62682:2022의 알람 목적 및 이벤트 이력, NIST AI RMF Playbook의 감독·override·응답시간 통계, Microsoft Dynamics의 계획 수정·승인 절차, EU AI Act 제14조의 감독·중단·무시·수정 가능성. https://webstore.iec.ch/en/publication/65543 ; https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/authorize-adjusted-forecast ; https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14

기존 종합 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X060/webgpt.md (조회 blob f6cefdb9050b8cff98643dc2a22cb77be7325dca)를 GitHub에서 읽고 전체 절 제목 및 인용 URL 목록을 확인했다. 거기 이미 있는 인지적 강제·두 번째 의견·적정 의존도·메타분석의 상세 설명, 수학 교육 전이 및 학술 실험 재현 방법을 반복하지 않는다. 이번 문서는 표준의 적용 범위, 산업 운영 절차, 벤더가 실제 구현한 기능, 현장 전문가 대상 시험과 출시 검증 관점에 한정한다. 사용자 요청 시드 3건은 확인하고 필요한 비교에만 쓴다.

검색 범위: ISO/IEC·SEMI, 미국 NIST·FDA·NRC·FAA, EU/EASA, 영국 HSE·NHS, ISA 산업 매체, Microsoft Dynamics/PlayFab, SAP IBP, IBM Maximo, AWS의 장비 이상 탐지 문서, 공개 산업 데이터 카탈로그 및 임상 현장 시험. VDA·VDI·ASTM·SAE 등의 AMS 조언 수용·override에 직접 적용할 공개 규정이나 수치가 이번 조사에서 확인되지 않은 경우 not found로 남긴다. 표준 판매 페이지의 초록은 유료 본문을 읽었다는 뜻이 아니다. 검색 엔진 및 공식 페이지, 공개된 본문·표·첨부 위치를 확인했으나 유료 표준 본문 확보, 원자료 재분석 및 실제 코드/플레이어 실험은 수행하지 않았다.

판정 범례:
- **확립/규정**: 발행 기관의 명시적 표준 범위·규정·시험 내 관측 결과. 특정 도메인에서만 유효.
- **실무 지침**: 공식 지침 또는 벤더의 문서화된 기능. 일반적인 산업 보급률 또는 인과효과의 증명과 다르다.
- **조건부/논쟁**: 전문성·과제·시간·오류 유형 등에 의존하거나 인과적 일반화가 성립하지 않는 결과.
- **TAKT 제안**: 제품의 설계 또는 실험 계약으로 제안한 것. 실측 또는 표준값으로 취급하지 않는다.
- **not found**: 이번 공개 자료 조사로 찾지 못한 요청 수준의 근거. 세계에 존재하지 않는다는 주장은 아니다.

가정: AMS는 감지·의심 설비·원인·가용 레버·예상 효과를 제공하지만 자동으로 안전 기능을 대체하지 않는 권고자다. 판의 시뮬레이션 상태와 비용 장부는 동결·재생 가능하다고 가정하되 정확한 구현은 검증하지 않았다. 내부 01-FACTORY-SIM-BRIEF.md(2026-11-28)에는 고장 주입 시험과 AMS의 목표/레버 탐색 병목이 기록되어 있다. 이는 내부 제공 자료이며 독립 출판 URL은 not found이다. 따라서 실제 게임의 수치 판정은 내부 데이터의 재감사 이후에만 확정한다. 조언 오류는 게임 학습용 모드에서만 의도적으로 주입하며 실운전 시스템으로 내보내지 않는다.

## 1. 표준 및 규제: 무엇을 요구하고 무엇을 요구하지 않는가

### 1.1 직접 관련 규범과 산업 분야의 적용 범위

| 기관·문서(연도/판) | 공개 문서에서 확인한 범위 | TAKT에 옮길 것과 옮기지 않을 것 | 출처 URL |
|---|---|---|---|
| EU Regulation 2024/1689, Art. 14(2024) | 적용 대상인 고위험 AI에 대해 감독자가 능력·한계를 이해하고, 자동화 편향을 경계하며, 출력을 해석하고, 사용하지 않거나 무시·수정·되돌리고, 안전한 중단을 할 수 있게 요구한다. 감독은 위험·자율성·사용 맥락에 비례해야 한다. | 게임 설계 벤치마크. 게임 자체가 고위험 AI라는 법적 판정은 하지 않는다. | https://eur-lex.europa.eu/eli/reg/2024/1689 ; https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14 |
| Elham Tabassi, NIST AI 100-1, AI RMF 1.0 (2023), NIST | 자발적이고 분야 비종속적인 위험 관리 틀. Playbook은 감독 정도, override 등 후속 행동, 오류·불만·응답시간, 판정 및 승인/거부 결정의 기록을 제안한다. | 위험 원장, 감독 로그, 품질 게이트. NIST 문서 자체가 필수 체크리스트라는 의미는 아니다. | https://doi.org/10.6028/NIST.AI.100-1 ; https://airc.nist.gov/airmf-resources/playbook/ ; https://airc.nist.gov/airmf-resources/playbook/measure/ |
| ISO/IEC 23894:2023 | 조직이 AI 고유 위험을 관리하고 조직 활동에 통합하는 지침. | 조언 오류 위험의 소유자·변경 관리·잔여 위험 기록. | https://www.iso.org/standard/77304.html |
| ISO/IEC 42001:2023 | AI 경영시스템의 수립·시행·유지·지속 개선에 관한 국제표준. | AMS 모델과 UI, 실험 승인 이력의 분리된 버전 관리. 특정 게임 합격 기준을 제공하지 않는다. | https://www.iso.org/standard/42001 ; https://www.iso.org/insights/iso-42001-explained |
| ISO 9241-11:2018 (2023 재확인) | 사용성의 개념 및 사용 맥락을 다루는 틀; 특정 설계 평가법을 제공하는 문서는 아니다. | 과제 성취, 투입 자원, 만족도를 서로 구별. 만족도·클릭률만으로 통과하지 않는다. | https://www.iso.org/standard/63500.html |
| ISO 9241-210:2019 (2025 재확인) | 컴퓨터 기반 상호작용 시스템 생애주기의 인간 중심 설계 활동에 대한 요구와 권고. | 설계자 평가가 아니라 실제 조작자·게임 이용자와 함께 반복 개선. 세부 안전 인증과는 별개다. | https://www.iso.org/standard/77520.html |
| IEC 62682:2022, ed.2 | 연속·배치·이산 프로세스의 알람 관리, 비정상 상태 통지 및 대응 지원, 이벤트/알람 로그 및 성과 지표. | AMS 진단 목록과 시급한 알람을 구별한다. 모든 추천을 알람으로 승격하지 않는다. | https://webstore.iec.ch/en/publication/65543 |
| SEMI S8-0218 (2018, 공식 판매 페이지 Current) | 반도체 장비의 인체공학 및 안전을 위한 장비·소프트웨어·사용자 간 과업 분배, 오류 가능성 감소, 피로·부담 고려. | 자동화가 잘하는 분석과 사용자가 확인할 판단을 분리. 사람의 역할을 단순 승인 버튼으로 축소하지 않는다. | https://store-us.semi.org/products/s00800-semi-s8-safety-guideline-for-ergonomics-engineering-of-semiconductor-manufacturing-equipment |
| SEMI E95-1101 (Reapproved 0307) | 반도체 제조 장비 인간 인터페이스 공통화와 교육·운영 명세 목적. 판매 페이지에서 Inactive라고 명시. | 역사적 참고만. 현행 규범으로 인용하지 않는다. | https://store-us.semi.org/products/e09500-semi-e95-specification-for-human-interface-for-semiconductor-manufacturing-equipment |
| SEMI E10-0422 (2022, Current) | 장비 신뢰성·가용성·보전성·이용률을 측정하는 규격, 6개 상호 배타 장비 상태, UDT(unscheduled downtime) 및 RAM 관련 지표. | AMS 조언 적정 의존도와 실제 장비 상태 및 복구 KPI를 분리. 6개 표준 상태를 게임의 내부 on/off 등과 동일하다고 가정하지 않는다. | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| J. M. O'Hara, S. Fleger, N. Hughes Green, S. Morrow, NUREG-0700 Rev.4 (2026-01), US NRC | 인간-시스템 인터페이스 심사 지침, 알람·소프트 제어·컴퓨터 기반 절차·자동화·통신·저하된 HSI, 신설 통합 HSI 절. | 추천, 원래 계측, 제어 실행, 통신 및 정보 저하 상태를 독립적으로 화면/검증 항목으로 취급. 원전 지침의 게임 강제 적용 아님. | https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/human-system-interface-design-review-guidelines-nureg-0700/r4 |
| FAA AC 120-71B (2017-01-10), FAA | 항공 운항 SOP 및 조종사 모니터링 업무의 설계·평가·교육. | 다른 역할의 확인자와 표준 대응 절차를 도입할 실무 선례. | https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1030486?pubDate=20260827 |
| EASA AI Concept Paper Issue 2 (2024-03; 게시 2024-04-19) | Level 1 인간 능력 보조와 Level 2 감독 아래 자동 결정, 설명·학습 보증·인간-AI 협업의 지침. | 조언 모드와 자동 실행 모드를 따로 승인. 향후 자동 제어 기능이 추가되면 별도 위험 평가. | https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-concept-paper-issue-2 |

**경계:** EU 제14조의 별도 두 사람 확인(제5항)은 Annex III 1(a)의 특정 원격 생체인식에 관한 규정이다. 모든 공장 AI·게임에 두 사람 또는 NPC 2명을 요구한다는 근거는 아니다. https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14 . EASA, NRC, FAA, FDA 자료도 각각 항공·원전·의료기기라는 사용 맥락을 가진다. ISO/IEC/SEMI 유료 전문의 특정 조항 번호 또는 AMS 수용률·오답 거부 임계값은 **not found**. VDA/VDI/ASTM/SAE에서 이 질문에 특화된 공개 수치 기준 역시 **not found**. 관련 분야의 일반 규격을 억지로 AI 의존 규격으로 바꾸지 않는다.

### 1.2 독립적 검토는 버튼이 아니라 실제 가능 조건이다

FDA Digital Health Policy Navigator, Step 6.D(공식 웹 지침)는 특정 임상 의사결정 지원(CDS) 소프트웨어의 의료기기 정의 제외 판단에서, 전문가가 제안 근거를 독립적으로 검토하고 자체 판단을 내릴 수 있어야 한다고 설명한다. 권장 정보는 사용 목적·사용자, 입력의 취득·관련성·품질, 알고리즘 논리·데이터·검증 설명 및 사례의 알려진 점과 모르는 점이다. Step 6.C 및 FDA CDS FAQ는 시간 임박 상황에서 이런 독립 검토가 성립하기 어려울 수 있음을 구별한다. 이는 의료기기 여부에 대한 조건부 지침으로 AMS의 규제 분류 또는 절대 시간 제한을 제공하지 않는다. https://www.fda.gov/medical-devices/digital-health-center-excellence/step-6-software-function-intended-provide-clinical-decision-support ; https://www.fda.gov/medical-devices/software-medical-device-samd/clinical-decision-support-software-frequently-asked-questions-faqs

TAKT 제안: 독립 판단 능력을 검사하려면 조언이 없는 상태에서도 필요한 근거를 열고 해석하고 행동할 수 있어야 한다. 조언 카드에 설명을 숨기거나 원시 그래프를 못 열게 만든 뒤 '최종 책임은 플레이어에게'라고 쓰는 것으로는 설계 목적을 충족하지 못한다. 위험한 사례에서 시간이 부족하면 무리하게 판단하도록 하기보다 안전한 보류/제약 보호를 제공한다. 실제 설비 적용에서 비상정지·인터록 등 별도 보호 계층은 조언 UI와 분리한다. 설비에 대한 안전 절차 근거: https://www.hse.gov.uk/eci/functional.htm ; 감독 비례성 근거: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14

## 2. 공장 운전·계획 실무: 조언이 나오기 전부터 무엇이 보여야 하는가

### 2.1 알람과 조언을 섞으면 안 되는 이유 및 현장 숫자

HSE의 Alarm management 지침은 필요한 평가/조치로 주의를 유도하고, 각 알람에 대응 절차를 정의하며, 상황 악화 전에 대응할 시간을 확보하고, 인간의 한계를 고려할 것을 요구하는 실무 원칙을 소개한다. Milford Haven 정유소 사례에서는 사건 전 5시간 동안 알람이 폭주했다고 기술한다. 이 사례는 알람 건수만으로 사고 원인을 단정하거나 AI 조언 오류 수용률의 효과 크기를 추정하는 근거가 아니다. https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

ISA 공식 산업 매체 InTech (2020년 3–4월호, p.19, Figure 3)의 ISA-18.2 관련 참고 목표는 다음과 같다. 수치를 표 이미지에서도 대조했다. IEC 62682:2022 유료 원문의 의무 임계값이라는 뜻은 아니다. https://www.isa.org/getmedia/da78a861-4536-4bb9-9974-b3f7f398e626/InTech-March-April-2020.pdf

| 실무 참고 지표 | 숫자 | 단위·분모 | TAKT 해석 |
|---|---:|---|---|
| 평균 알람률(수용 가능한 목표) | 약 1 | 운전 위치 1곳당 10분당 알람 | 실제 조작자 한 명에게 노출되는 작업량 참고 |
| 평균 알람률(관리 가능 상한 목표) | 약 2 | 운전 위치 1곳당 10분당 알람 | 게임의 모든 팁 개수 한도라는 의미 아님 |
| 10분 구간 최대 알람 | ≤10 (자료에 10을 flood로 표기) | 개/10분 구간 | 순간 집중을 따로 평가 |
| 10분 구간에 10개 초과인 비율 | 약 1% 미만 | 해당 10분 구간 수/전체 구간 수 | 폭주 구간을 평균으로 숨기지 않음 |
| 반복·순간 알람 | 0 목표, 개선 계획 필요 | chattering/fleeting 알람 건수 | 동일 원인 반복 조언 묶기 |
| 장기 미해결 알람 | 임의 하루 5개 미만, 개선 계획 필요 | 개/일, 원문 stale alarm 표기 | 오래된 권고 재검증/만료 처리 |

같은 ISA 매체는 알람 관리 전후의 일별 알람 그래프를 예시로 제시하지만 이것은 무작위 비교가 아니다. 설비 안전·경제 효과를 그래프만으로 증명하지 않는다. 위 수치는 알람 운영의 참고 목표이지 AMS의 오류율·인지적 강제 길이·실제 조언 수용률 기준이 아니다. 공정 특성·운영자·자동화에 따라 관리 가능한 수준이 다르다. 출처: 위 InTech 자료 및 ISA-18.2 해설 https://www.isa.org/getmedia/55b4210e-6cb2-4de4-89f8-2b5b6b46d954/PAS-Understanding-ISA-18-2.pdf (후자는 공개 검색 발췌의 맥락만 확인).

TAKT의 자체 지표 정의(실무 지표를 변환한 제안):

$$
r_{10}=\frac{N_{\rm actionable}}{T_{\rm wall}/600},
\quad
f_{\rm flood}=\frac{\sum_{b=1}^{B}\mathbf1(n_b>10)}{B}.
$$

- N_actionable: 실제 플레이어 화면에 새로 표출된 즉시 평가/조치 요구 알람 수 [건]; 동일 이벤트 재표시를 별도 집계.
- T_wall: 해당 역할이 모니터링한 현실 시간 [s]. 600 s=10분. r_10 단위는 건/10분/역할.
- B: 사전에 정의한 비중첩 10분 관찰 구간 수, n_b: 구간 b의 알람 수. 분모 0이면 NA(수치 없음).
- f_flood는 ISA 참고 수치로 구성한 진단 지표이며, 게임 합격 기준의 최적값은 not found.
- 게임 시뮬레이션 틱 기준 알람률과 실제 플레이 시간 기준 알람률은 별도 로그. 빨리감기 상태에서 시뮬레이션 10분이 흘렀다고 플레이어에게 10분의 판단 기회가 생긴 것은 아니다.

### 2.2 벤더 실무의 비교

| 벤더·문서 | 실제 문서화된 기능 | 구체적으로 가져올 설계 요소 | 근거 URL |
|---|---|---|---|
| SAP Integrated Business Planning, Custom Alerts (2605) | 품절·수요 공급 불균형 등에서 사용자가 정한 임계값으로 경보를 생성하고 사용자에게 표시하며 케이스 관리와 연결. 해당 페이지에서는 사용자 정의 시나리오가 custom alerts에 지원되지 않는다는 제한도 명시. | 경보 정의에 버전·임계값·담당 역할·예상 영향·case ID를 포함한다. 지원하지 않는 시나리오에서 결과가 있는 척하지 않는다. | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f8d4745450c0b924e10000000a4c4043.html |
| SAP IBP, What-If Analyses | 운영 계획을 바꾸지 않고 버전/시나리오의 대안을 분석하고 저장해 협업. | 추천 수용 전 임시판에서 비교. 원래 판과 미리보기·확정 실행의 상태를 분리. | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html |
| Microsoft Dynamics 365 Supply Chain Management, Demand forecasting | 통계적 기준 예측을 표시, 신뢰구간과 조정값을 시각화, 수정 후 계획에서 사용하도록 승인. | AMS 원안과 플레이어 수정안의 차이 및 명시적 승인 단계. | https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/introduction-demand-forecasting |
| Dynamics 365 수동 조정(2025 문서)·승인 | 수정된 셀을 굵게 표시하고 원래 예측량과 조정량을 조회 가능. 승인 시 조정값의 이후 재사용 여부를 설정할 수 있음. | 덮어쓴 레버를 표시하고 원안을 보존. 이번 조치만 적용/다음 계약에도 재사용을 구별. | https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/manual-adjustments-baseline-forecast ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/authorize-adjusted-forecast |
| IBM Predictive Maintenance and Quality 2.5.3, Recommendations | 실패 가능성이 높다고 채점된 설비/공정의 권고, 규칙에 따른 조치, MES 연동 자동 실행 또는 Maximo 작업지시 생성 가능. | 추천 객체와 작업지시 객체를 분리하고, 자동 실행은 별도 모드로 관리. | https://www.ibm.com/docs/en/pm-and-q/2.5.3?topic=253-recommendations |
| IBM Maximo Manage, Creating strategies | 검토 대기→팀 검토→완료, 완료 전략은 수정 불가; 관련 완화활동 및 추적 권고. | 고위험 절차에는 변경/검토/완료 상태를 가진 계약을 사용. | https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=strategies-creating |
| Amazon Lookout for Equipment, 기술 문서(역사적 사례) | 이상/정상 판단, 이벤트 시간, 센서 기여 및 anomaly score, MACHINE_OFF 등의 상태 구분. 레이블과 비교하는 모델 평가. | 감지 강도·센서 기여·실제 고장 확률·레버 효과를 별도 필드로 둔다. | https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-results-json.html ; https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/view-model.html |
| AWS 모델 개선 지침(역사적 사례) | 정비 기록 누락, 센서와 고장 레이블 대상 불일치, 시간대 오류, 레이블 시간 범위, 비정상 센서/운전 모드 등을 점검. | 오류 fixture에 시간대/정비 상태/신규 레시피/센서 오프라인을 포함하고, 분포 이탈을 표시. | https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/improve-your-results.html |

주의: Amazon Lookout for Equipment 공식 페이지는 2026-10-07 서비스 지원 종료와 콘솔/리소스 접근 종료를 명시한다. 조사일 기준 신규 도입 후보가 아니라 공개된 화면/출력 설계의 역사적 레퍼런스다. https://aws.amazon.com/lookout-for-equipment/ ; https://aws.amazon.com/blogs/machine-learning/preserve-access-and-explore-alternatives-for-amazon-lookout-for-equipment/

AWS의 문서 예시에는 anomaly score가 0~1의 이상 강도로 제시되고, 센서별 contribution이 표기된다. 0.79라는 이상 강도를 79%의 특정 원인 확률 또는 79%의 정비 성공 확률로 해석할 근거는 없다. console 지침의 5분보다 긴 이벤트 기록 제한 역시 해당 서비스 처리 규칙이지 반도체의 물리적 이상 지속 시간 기준은 아니다. https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-results-json.html ; https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-results-console.html

위 사례는 제품 기능에 대한 공식 문서 증거이며, 그 기능이 사용자 과의존 또는 오답 수용을 특정 퍼센트만큼 줄였다는 인과효과의 근거가 아니다. 벤더 간 동일 현장 비교, AMS와 동일한 원인–레버–실행 결과의 공개 로그: **not found**.

### 2.3 실제 화면으로 옮기는 조언 계약 — 조언 전·후 정보와 권한

다음은 위 산업 절차의 TAKT 전용 설계안이다. 원안, 인간 수정안, 확정 실행은 서로 다른 객체다. 안전한 중단과 수정 가능성이 실제로 작동하는지 테스트한다. 관련 근거: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14 ; https://www.fda.gov/medical-devices/digital-health-center-excellence/step-6-software-function-intended-provide-clinical-decision-support ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/manual-adjustments-baseline-forecast ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html

| 화면 단계 | 노출되는 내용 | 의도적으로 아직 숨기는 것 | 계측 |
|---|---|---|---|
| 상태 확인 | 판 ID/버전, 현재 운전 상태, 센서 값·단위·신선도, 정상 기준, 재고·수요·작업지시·제약, 변화 시각, 조치 가능한 레버 목록 및 금지 조건 | 실험용 숨은 정답, 판단 선행 팔의 AMS 원안 | snapshot_id, evidence_viewed, state_quality |
| 잠정 판단 | 의심 설비/원인/조치 또는 모름·보류, 자기 확신 | AMS 추천, 다른 NPC 답변 | H, H_confidence, t_initial |
| 조언 제시 | 추천 조치·원인, 비교 기준, 영향량/단위/비용, 모델 버전, 예측 범위, 대안, 반대 증거, 미검토 조건 | 실험용 정답 및 미래 실현값 | A, advice_version, exposure_time |
| 검산 | 조회/원관측/독립 NPC 의견 또는 what-if 요청; 실행 전 상태 유지, 계산 중 여부·검증 범위 | 사후 실제 결과 | source_overlap, second_result, pending_time |
| 승인 | 수용, 수정, 거부, 안전 보류를 같은 위계로 표시. 수정의 이전 값/새 값, 적용 범위·취소/실행 확인 | 숨은 주입 오류의 정답 | F, override_reason, t_commit |
| 실행 및 피드백 | 실제 복구/미복구, 품질·생산·비용 장부, 다른 가능한 조치의 검증 결과, 최초 판단/추천/실제 조치 구별 | 다음 시험의 숨은 정답 | outcome, loss, violation, feedback_time |

표의 설명은 학습자가 조언 없이도 상태를 볼 수 있어야 한다는 원칙이다. 즉시 조언 팔에서는 독립 판단을 강제로 기록하지 않는다. 그 팔에는 H가 없으므로 RAIR/RSR을 계산하지 않는다는 측정 제약을 수용한다. 반대로 고위험 검토 모드의 H 기록은 안전 조치를 지연시키는 강제 타이머가 되어서는 안 된다. 비상 조치는 별도 경로로 유지한다.

예: 반도체 에칭 설비 E-03 추천 카드(아래 값은 UI 테스트용 가상 예시이며 실제 공정 세팅이 아님).

- 관측: 최근 센서 데이터 일부 누락, 압력 이상 및 품질 경고. 정상 기준의 적용 레시피 확인 필요.
- AMS: E-03 정비 요청을 제안. 원인 후보는 미확정; 센서 기여는 원인 증명 아님. 검증한 대안 수와 모델의 데이터 적용 범위를 표시.
- 제약: 이미 승인된 작업지시가 있다면 중복 생성하지 않음. 사용자가 검사·정비·보류 중 가용한 것만 선택.
- 근거: 이상 이벤트의 원시 추세, 현재 운전 상태, 정비 이력, 대안에 대한 what-if 또는 미계산 표시.
- 실행 후: 어떤 센서가 돌아왔는지, 실제 불량이 줄었는지, 정비 비용까지 포함한 장부 개선 여부를 각각 공개.

조언의 숫자 의미를 보증하는 계약(제안): 예측값마다 value, unit, kind, population, validity_window, calibration_id, lower, upper, known_unknowns 필드를 둔다. kind는 sensor_contribution, anomaly_score, cause_probability, expected_delta_cost, empirical_interval 등으로 구별한다. 미보정 확신값을 확률로 표현하지 않는다. 확률 q를 표시하려면 위험층/맵 버전별로 q의 예측 대상 및 관찰 성공 빈도를 확인한다.

$$
{\rm Brier}=\frac1n\sum_{i=1}^n(q_i-y_i)^2,\qquad
{\rm Coverage}=\frac1n\sum_{i=1}^n{\bf1}(l_i\le y_i^{obs}\le u_i).
$$

q_i는 해당 조치가 사전 정의 성공 기준을 충족할 예측 확률(0~1), y_i는 관측 성공 여부(0/1), n은 라벨이 있는 독립 평가 대상 수. Coverage에서 l_i/u_i는 예측구간 경계, y_i^{obs}는 관측량(예: CU 또는 K, 동일 단위). 두 식은 본 보고서의 계측용 정의이며 NIST/벤더가 지정한 합격식으로 주장하지 않는다. 예측 구간의 표기와 감독 보정에 대한 실무 근거: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/manual-adjustments-baseline-forecast ; https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/view-model.html

## 3. 적정 의존과 기대 손실: 실무 승인 대시보드에서 필요한 정의

기존 종합 보고서가 RAIR/RSR과 세 기준 비교의 연구 근거를 설명하므로, 여기서는 실제 운영팀이 승인·거부·수정·실행을 별도 기록할 수 있는 형태로 최소 수식을 재정의한다. 원래 지표 문헌: Max Schemmer, Niklas Kühl, Carina Benz, Andrea Bartos, Gerhard Satzger (2023), ACM IUI, https://doi.org/10.1145/3581641.3584066 . 현장 계측 지침: NIST AI RMF Playbook https://airc.nist.gov/airmf-resources/playbook/measure/ . 아래 다중 조치, 비용, 운영 판정은 TAKT 제안이지 ISO/SEMI의 공식 수식이 아니다.

### 3.1 조언의 올바름을 생산 결과에 연결한다

의사결정 기회 i는 한 상태에서 실행 가능한 조치 집합 U_i를 가진다. A_i=동결된 AMS 원안, H_i=조언 전에 기록한 잠정 판단, F_i=최종 실행 또는 명시적 보류 조치. G_i는 정답 허용 집합이다. 단순 원인 정답과 실제 가능한 조치 성공을 구별한다.

$$
c_i(x)={\bf1}[x\in G_i],\quad
G_i=\{x\in U_i: V_i(x)=0,\ E[L_i(x)]\le L_i^\star+\epsilon_i,\ Q_i(x)=1\}.
$$

V_i=금지 조건 또는 중대한 제약 위반 여부(0/1), Q_i=계약상 품질/복구/납기 제약 충족 여부(0/1), L_i=고정 평가 기간의 손실 [CU], L_i^\star=제약을 만족하는 평가 조치 중 최소 기대 손실 [CU], epsilon_i=사전 결정한 허용 차이 [CU]. 모든 가능한 조치를 평가하지 못했으면 최소는 관찰된 후보 집합 내 최소이며 '전역 최적'이라고 표기하지 않는다. G_i가 확인되지 않은 사례는 정답 지표의 분모에서 별도 미채점으로 보고하며, 실제 경제 손실·중단·이탈률은 가능한 범위에서 전체 노출 기회에 대해 기록한다. 예측 불확실성이 커서 정답을 정하기 어려운 경우도 임의로 정답 처리하지 않는다.

게임/산업 검증 분리의 선례: SEMI E10의 장비 상태·RAM 정의, SAP what-if 비운영 시나리오, NIST TEVV 감독. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html ; https://airc.nist.gov/airmf-resources/playbook/measure/

### 3.2 실무 원장에 넣을 분자·분모

N은 채점 가능한 조언 제공 기회의 수. N_bad=Σ(1-c_i(A_i)), N_good=Σc_i(A_i). Σ는 정의된 기회 집합에서의 합이며, 분모 0은 NA이지 0% 또는 100%가 아니다. 행동 동일성은 정규화된 조치 ID+대상+단위+설정값 기준으로 판정한다. 단순 클릭은 실제 실행과 구별한다.

| 지표 | 식(분모 명시) | 의미 |
|---|---|---|
| 잘못된 조언 수용 OR | Σ 1[A_i∉G_i, F_i=A_i] / N_bad | 잘못된 원안을 그대로 선택한 기회 비율 |
| 바르게 수정 COR | Σ 1[A_i∉G_i, F_i∈G_i] / N_bad | 틀린 조언을 더 나은 실제 정답으로 대체 |
| 틀린 대체 WR | Σ 1[A_i∉G_i, F_i≠A_i, F_i∉G_i] / N_bad | 거부했지만 올바르게 해결하지 못함 |
| 해로운 과소의존 UR_harm | Σ 1[A_i∈G_i, F_i∉G_i] / N_good | 옳은 원안을 잘못 바꾸거나 부적절하게 보류 |
| 옳은 원안 보존률 | Σ 1[A_i∈G_i, F_i∈G_i] / N_good | 그대로 수용하거나 동등한 정답 선택 |
| RAIR(잠정 판단 팔) | Σ 1[H_i∉G_i,A_i∈G_i,F_i=A_i] / Σ 1[H_i∉G_i,A_i∈G_i] | 초기 인간 오답을 옳은 AI 원안으로 바꿈 |
| RSR(잠정 판단 팔) | Σ 1[H_i∈G_i,A_i∉G_i,F_i=H_i] / Σ 1[H_i∈G_i,A_i∉G_i] | 초기 인간 정답을 틀린 AI에도 보존 |
| RSR 확장(별도 표기) | Σ 1[H_i∈G_i,A_i∉G_i,F_i∈G_i] / Σ 1[H_i∈G_i,A_i∉G_i] | 동등한 다른 정답으로 수정한 경우까지 포함 |
| 조언 제공 정책의 오류 수용 | Σ 1[A_i∉G_i, F_i=A_i] / N_bad, 미열람 포함 | 배정 기준(ITT) 결과. 미열람 시 우연히 일치한 행동도 포함되므로 인과적 수용이라고 해석하지 않음 |
| 실제 노출 후 원안 수용 | 위 OR의 분자·분모 모두 실제 노출된 채점 가능 기회로 제한 | 요청형의 자기선택으로 정책 간 인과 비교에는 부적합 |

위 세 경우(OR, COR, WR)는 틀린 조언에 대해 모든 F가 기록된 경우 서로 배타적이고 합이 1이다. 미완료가 존재하면 별도 no_decision 항을 추가하거나, 사전 정의된 보류가 실제 행동인 경우에만 보류로 채점한다. H를 조언 뒤 받으면 독립 판단이 아니므로 RAIR/RSR에는 사용할 수 없다. 원안과 다른 행동은 오답 거부일 수 있지만 정답 override와 동일하지 않다. 원래 RAIR/RSR의 동등 조치 처리 범위를 확장했음을 명시한다.

정책 비교 시 조언이 제공되지 않은 인간 단독 팔에는 위의 의존 지표를 억지로 부여하지 않고 L, Q, V, 시간, 전이만 비교한다. NIST의 override 횟수 계측은 원안이 정답인지 구별하는 지표의 필요성을 직접 수치화하지 않으므로, 위 정의를 제품에서 별도 구현한다. https://airc.nist.gov/airmf-resources/playbook/measure/

### 3.3 장비 성과와 비용을 포함한 승인식

SEMI E10 공식 초록의 장비 신뢰성·가용성·보전성 분류를 참고한다. 다음 단순 계측식은 TAKT의 별도 정의이며 E10의 유료 전문과 동일하다고 주장하지 않는다.

$$
{\rm MTTR}_{game}=\frac{\sum_{e=1}^{n_r}d_e}{n_r},\quad
{\rm Uptime}_{game}=\frac{T_{\rm ready}}{T_{\rm observed}}.
$$

d_e는 실제 복구 완료된 사건의 복구 시작~검증 완료 시간 [simulated s], n_r는 완료 복구 사건 수, T_ready는 사용 가능으로 정의한 시간, T_observed는 지정 관측 시간 [simulated s]. 종료 시 미복구 사건의 수 및 진행 시간은 별도 기록해야 짧은 복구만 집계하는 선택 편향을 피할 수 있다. SEMI E10의 정확한 시간 범주/복구 종료 정의와 매핑은 전문을 확보한 후 결정한다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization

조치 선택 후 평가 구간 D 동안 시뮬레이터 장부를 다음과 같이 정의한다(제안):

$$
L_i(x,s)=C_{\rm stop}+C_{\rm scrap}+C_{\rm repair}+C_{\rm late}+C_{\rm energy}+C_{\rm transport}+C_{\rm inventory}+C_{\rm terminal}.
$$

x: 조치; s: 평가 시드; 각 C: 중복 없는 비용 항목 [CU/평가 구간], 해당 판에 없는 항목은 0 또는 별도 정의. C_terminal은 평가 구간 말의 미해결 고장·미완료 의무에 관한 사전 확정 정산 항목이다. 단순히 종료 후 결과를 모른다고 0으로 처리하지 않는다. 내부 물류 brief에 종료 미완료 지각비용 누락 의심이 있다(내부 제공 00-PROJECT-BRIEF.md, 외부 공개 출처 not found). 이 부분은 장부 감사 이후 검증해야 한다.

시간 비용은 실제 조작과 시뮬레이션 물리 시간의 이중 계산을 금지한다.

$$
J_i(x,s)=L_i(x,s)+\lambda_w t_{i,w}(x)+\lambda_c t_{i,c}(x)+C_{i,{\rm review}}(x).
$$

t_w: 플레이어 현실 시간 [s], t_c: 별도로 과금되는 계산 자원 시간 [compute-s], lambda_w: CU/현실 s, lambda_c: CU/compute-s, C_review: 추가 검산·NPC 사용 비용 [CU], L_i에 이미 반영된 지연 비용은 중복 가산하지 않는다. 시뮬레이션이 플레이어가 보는 동안 흐른다면 그 생산 영향은 L_i에, 플레이 피로 또는 유료 계산 자원은 추가 항목에 기록한다. 계수는 게임 설정값 혹은 실제 운영에서 별도로 측정한 값이며 공개 TAKT 기준은 **not found**. 먼저 L과 t를 분리 보고하고 lambda를 확정 후 민감도 표를 낸다.

같은 fixture에 K개 시드를 고정한 인간 단독(Honly), AI 단독(Aonly), 결합(HA)에 대해:

$$
\widehat J_p=\frac{\sum_i w_i\left(K^{-1}\sum_{s=1}^{K}J_i(x_{p,i},s)\right)}{\sum_i w_i},
\quad
{\rm Aug}=\widehat J_{Honly}-\widehat J_{HA},
\quad
{\rm Syn}=\min(\widehat J_{Honly},\widehat J_{Aonly})-\widehat J_{HA}.
$$

p는 정책, x_{p,i}는 해당 정책의 실제 선택(인간 정책의 경우 참가자에 대해서도 사전 정한 방식으로 평균), w_i는 배포 목표 위험분포를 나타내는 고정 비음수 가중치 [무차원]. 기본 비교는 동일 fixture 및 동일 평가 시드, 같은 위험 가중치 사용. Aug/Syn 단위는 CU/기회로 양수가 개선이다. 인간 단독은 별도 무조언 무작위 팔에서 얻어야 하며 잠정 판단 H의 비용을 그대로 인간 단독 완전 정책 비용으로 간주하지 않는다. AI 단독도 같은 실행 권한과 보호 제약을 적용하고, 실행 불가능 원안을 무엇으로 대체할지 사전 고정한다. 기존 일반 연구: Michelle Vaccaro, Abdullah Almaatouq, Thomas Malone (2024), Nature Human Behaviour 8, 2293–2303, https://doi.org/10.1038/s41562-024-02024-1 . 운영 승인 절차의 참고: https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/authorize-adjusted-forecast

위 공식은 안전을 돈으로 모두 환원하지 않는다. 신규 중대 위반은 V_i로 별도 veto 처리한다.

### 3.4 고비용 오류와 시간의 실제 트레이드오프

고위험 기회 집합 B_hi={i:A_i∉G_i, risk_i=high}, risk_i는 플레이어 행동 전에, 가능 손실과 안전/계약 제약으로 동결한다. 가중 손실 W_bad는 아래처럼 정의한다.

$$
OR_{\rm hi}=\frac{\sum_{i\in B_{\rm hi}}\mathbf1(F_i=A_i)}{|B_{\rm hi}|},
\quad
W_{\rm bad}=\frac{\sum_{i=1}^N \mathbf1(A_i\notin G_i,F_i=A_i)\max(0,\bar L_i(A_i)-L_i^\star)}{N}.
$$

bar L_i=평가 시드 평균 손실 [CU]. W_bad 단위 CU/채점 가능 기회, 조건부 고비용 오류만의 분모와 혼동하지 않는다. 고위험 비율 외에 W_bad, 전체 L, 실제 최종 조치의 위반/후회를 별도 보고한다. L_i^\star가 검증되지 않은 사례는 대안 비교가 아직 미완료이며 비용 가중 점수를 발명하지 않는다.

**가상 산술 예제(실증값 아님)**: 서로 같은 100개 기회(고위험 오답 10개, 나머지 90개)를 처리하는 두 인터페이스에서 기준 UI가 고위험 오답 1개 수용, 후보 UI가 3개 수용했다고 하자. 각각 정답 대안 대비 100 CU 손실이라면 고위험 수용률 10%→30%, 전체 기회당 해당 손실 1→3 CU. 평균 실제 결정시간은 40→20초로 줄었다고 가정한다. 시간 20초 절감과 2 CU 증가를 단순 상쇄하려면 lambda_w=0.1 CU/s이나, 고비용 오답 악화 금지 계약이면 어떤 lambda_w로도 후보를 승인할 수 없다. 이는 가상의 판정 예이지 실제 플레이어 수치가 아니다. 시간 단축과 안전 지표를 동시에 심사하는 실제 산업 선례는 §4.3 참조.

## 4. 실제 전문가와 현장에 관한 증거: 학술 방법과의 거리

### 4.1 요청된 시드 확인 및 한계(기존 보고서와 차별화)

| 시드 | 이번 확인 | 실무에서 받아들일 수 있는 결론 |
|---|---|---|
| Zana Buçinca, Maja Barbara Malaya, Krzysztof Z. Gajos (2021), Proc. ACM HCI 5(CSCW1), To Trust or to Think | 사용자 URL https://www.iis.seas.harvard.edu/papers/2021/bucinca2021trust.shtml 접속 시간 초과. 저자 페이지 https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca2021trust.shtml 및 DOI https://doi.org/10.1145/3449287 확인. 분석 N=199인 인지적 강제 실험. | 과의존 감소와 낮은 주관적 선호가 동시에 나타났고 인지 동기에 따라 효과가 달랐다. 기존 보고서의 음식 과제 결과는 생산 작업자 훈련 효과나 고정 대기시간의 현장 규격이 아니다. |
| Zhuoran Lu, Dakuo Wang, Ming Yin (2024), Proc. ACM HCI 8(CSCW1), Does More Advice Help? | https://doi.org/10.1145%2F3653708 접근 403, 저자 공개 전문 https://arxiv.org/html/2401.07058v1 확인. | 동료/두 번째 AI 의견의 제시 방식·일치율에 따라 과의존 및 과소의존 결과가 달라졌다. 요청자 일부의 사후 효과가 전체 정책 효과라는 뜻 아님. NPC의 독립성을 입증하는 현장 절차와 실제 조치 결과가 필요. |
| Michelle Vaccaro, Abdullah Almaatouq, Thomas Malone (2024), Nature Human Behaviour 8, 2293–2303 | https://doi.org/10.1038/s41562-024-02024-1 원문 페이지 확인. 106개 실험, 370개 효과크기. | 인간 단독보다 개선됨과 더 좋은 단독 방법보다 개선됨은 다르다. 실제 운영 손실/시간/권한을 같은 조건으로 비교해야 한다. |

시드 세 논문의 세부 효과값·사전등록·한계는 종합 보고서에 이미 있으므로 아래에 추가한 산업·전문가 근거를 중점적으로 해석한다. 산업 현장에서 CFF의 고정 대기시간/독립 판단 강제 UI를 공장·물류에 장기 적용한 표준화된 효과크기 및 독립 NPC 조언 성과 공개 원장: **not found**.

### 4.2 전문가도 편향된 AI 설명에 취약함 — 임상 직무를 수행하는 실제 전문가

Sarah Jabbour, David Fouhey, Stephanie Shepard, Thomas S. Valley, Ella A. Kazerooni, Nikola Banovic, Jenna Wiens, Michael W. Sjoding (2023), JAMA 330(23):2275–2284, Measuring the Impact of AI in the Diagnosis of Hospitalized Patients: A Randomized Clinical Vignette Survey Study. DOI https://doi.org/10.1001/jama.2023.22295 ; 원문 https://jamanetwork.com/journals/jama/fullarticle/2812908 ; PubMed https://pubmed.ncbi.nlm.nih.gov/38112814/

미국 13개 주의 병원 진료 전문가(의사, 전문간호사, physician assistant) 모집, 최소 1개 사례를 마친 457명(설명 없음 231명, 설명 있음 226명). 45개 실제 환자 기록 기반 사례에서 1인 9개, 처음 2개 무AI, 이후 6개 AI(표준 3·편향 3, 순서 무작위), 마지막 1개 정답을 알려주는 가상 동료의 임상 자문. 참조 진단은 최소 4명의 폐 전문 의사가 독립적으로 전체 의무기록을 검토하여 생성했다. 이 설계는 임상 전문가를 참여시켰지만 실제 현장 진료 흐름을 그대로 관찰한 운영 로그는 아니다. 원문 Methods 및 Figure 1: https://jamanetwork.com/journals/jama/fullarticle/2812908

| 조건 | 기준 대비 정확도 차이 (%p) | 95% CI | 의미 |
|---|---:|---:|---|
| 인간 무AI 기준 | 정확도 73.0% | 68.3~77.8% | 세 진단에 대한 모형 추정 기준 정확도 |
| 표준 AI, 설명 없음 | +2.9 | +0.5~+5.2 | 연구 내 기준 대비 |
| 표준 AI, 설명 있음 | +4.4 | +2.0~+6.9 | 연구 내 기준 대비 |
| 체계적 편향 AI, 설명 없음 | -11.3 | -15.5~-7.2 | 오류 모델로 전문가 정확도 저하 |
| 체계적 편향 AI, 설명 있음 | -9.1 | -13.2~-4.9 | 편향 모델 피해가 남음 |
| 편향 AI에 설명 추가 효과 | +2.3 | -2.7~+7.2 | 비유의, 피해 감소 보장 없음 |

출처: 원문 Abstract/Results, https://jamanetwork.com/journals/jama/fullarticle/2812908 ; https://pubmed.ncbi.nlm.nih.gov/38112814/ . 위 차이는 개별 환자 전체의 합격률이나 오답 수용률이 아니라 진단 정확도 추정의 퍼센트포인트 차이이다.

실무적으로 중요한 점은 오답이 무작위로 퍼지는 대신 특정 대리 변수에 의존하도록 모델 편향을 인위적으로 만들었다는 것이다. 예를 들어 모델이 임상적으로 부적절한 특정 연령·BMI·영상 블러 단서에 의존하는 편향을 사용했다. 이 발상은 TAKT에서 '상위 PCA 센서가 언제나 고장 원인이다', '차량 대기시간이 길면 원인이 항상 차량 수다', '정비 직후 이상이 사라졌으므로 정비가 원인 해결이다' 등의 체계적 오류 fixture를 만드는 선례가 된다. 이 예시는 실제 TAKT에서 오류가 이미 발생했다는 주장 아님.

조건부: 마지막 가상 동료 자문은 정확한 답을 제공하도록 설계된 비교 조건이며, 불완전한 NPC를 무작위로 두 번째 제공하는 독립 의견 효과 연구로 간주하지 않는다. 임상 전문가가 공장 전문가로 전이하는 효과 크기, 장기 훈련 전이, 공장 손실을 포함한 수용률: **not found**. 공개 Supplement 1(시험 프로토콜), 2(통계분석계획), 3(문항 레이아웃/응답 폼·표), 4(데이터 공유 문서)의 위치는 원문에서 확인했다. 원문은 시험 완료 후 사전 계획에 근거해 등록했음을 명시한다. 개별 원응답과 사례 원기록의 공개 다운로드 및 전면 재실행은 이번 조사에서 확인하지 않았다. https://jamanetwork.com/journals/jama/fullarticle/2812908

### 4.3 현장 두 번째 의견 및 위험별 검산: 실제 임상 배치 시험 MASAI

NHS Breast Screening Programme의 공식 image reading 지침은 두 판독자 판독, 가능한 경우 초보자와 경험자 조합, 불일치 등의 중재 절차를 규정한다. 두 판독자가 모두 잘못 판단할 수 있으므로 제3자 중재/품질 지표의 기능을 별도 검토한다. 해당 절차가 모든 산업의 강제 두 번째 의견 요구는 아니다. https://www.gov.uk/government/publications/breast-screening-guidance-for-image-reading/breast-screening-guidance-for-image-reading

실제 도입 효과와 시간 절감의 분리 사례: 스웨덴 국가 유방촬영 검진에 ScreenPoint Medical Transpara v1.7.0을 적용한 무작위 MASAI 시험.

| 출판(저자·연도·venue) | 표본/분모와 현장 숫자 | 실무 교훈 | 근거 |
|---|---|---|---|
| Kristina Lång et al. (2023), Lancet Oncology 24(8):936–944 | 80,033명 배정; 분석 AI군 39,996명, 표준 이중 판독 40,024명. 검진 암 발견률 6.1 vs 5.1/1,000명. 거짓양성률 각 1.5%. 판독 횟수 46,345 vs 83,231, 44.3% 감소. | 판독 횟수 감소와 안전 성과를 함께 확인. 위험점수 1~9 단일, 10 이중 판독; 8~10 탐지 표시. 미리 정한 안전 하한(검진 1,000명당 발견 3건 초과) 적용. | https://pubmed.ncbi.nlm.nih.gov/37541274/ ; https://doi.org/10.1016/S1470-2045(23)00298-X |
| Veronica Hernström et al. (2025), Lancet Digital Health 7(3):e175–e183 | 전체 105,934명 배정, 19명 제외. 분석 AI 53,043 vs 대조 52,872명. 암 발견 338 vs 262(6.4 vs 5.0/1,000명); 판독 61,248 vs 109,692(44.2% 감소), 합의 회의 2,023 vs 1,958. | 일의 개수 감소만큼 회의/중재 작업이 줄지는 않는다. 단일 비용 지표 최적화의 위험. | https://pubmed.ncbi.nlm.nih.gov/39904652/ ; https://doi.org/10.1016/S2589-7500(24)00267-X |
| Jessie Gommers et al. (2026), Lancet 407(10527):505–514, 주평가지표 보고 | 105,934명 배정, 19명 제외. 간격암 발생률 1.55 vs 1.76/1,000명, 비율비 0.88 (95% CI 0.65–1.18), 사전 비열등성 마진 20%. 민감도 80.5% vs 73.8%, 특이도 각 98.5%. | 짧은 시점 발견 및 작업량과 이후 놓친 결과를 별도 검증. 원 연구의 비열등성 결론은 해당 검사 과정에 한정. | https://pubmed.ncbi.nlm.nih.gov/41620232/ ; https://doi.org/10.1016/S0140-6736(25)02464-X |

이 표의 workload는 **판독 건수**이지 초/시간 절감이나 비용 절감률이 아니다. 직접 정의(계산식):

$$
{\rm CDR}=1000\frac{N_{\rm detected\ cancer}}{N_{\rm screened}},
\quad
{\rm WorkloadReduction}=1-\frac{N_{\rm readings,AI}}{N_{\rm readings,control}}.
$$

CDR의 분모는 검진 받은 참가자, 단위 건/1,000명. workload 감소율은 두 팔의 총 판독 건수 기준; 팔 크기가 다르면 참가자당 횟수도 따로 계산. 민감도 TP/(TP+FN), 특이도 TN/(TN+FP)는 각각 실제 암/비암을 분모로 하는 비율이며 실제 추적과 평가 정의를 따라야 한다. 2026 보고의 간격암 지표는 후속 검진 사이 또는 마지막 예정 검진 후 2년 이내 발견된 이전 검진 미발견 암의 발생률을 사용한다. 시험 등록 NCT04838756: https://clinicaltrials.gov/study/NCT04838756 (등록번호는 출판 초록과 교차확인, 이번 직접 접근은 스크립트 제한으로 상세 필드 미확인).

TAKT에 직접 옮기지 않을 것: 10단계 점수, 1~9/10 기준, 암 발견 최소 3/1,000, 20% 비열등성 마진, 44% workload 감소. 이 수치는 의료 임상 기준/관측값이다. 대신 위험에 비례하여 검산을 배분하고, 빠른 수행과 늦게 드러나는 실패를 분리하여 사전 계약으로 검사하는 방식을 옮긴다.

### 4.4 인지적 강제 및 두 번째 의견의 산업화 원칙

| 조작 | 실무 근거 | TAKT 제품 선택(미검증) |
|---|---|---|
| 먼저 독립 판단 | FDA CDS의 독립 검토 가능한 근거와 FAA 조종사 모니터링 역할 | 고비용·복잡 과제에서 근거를 먼저 보고 잠정 조치를 기록한 뒤 조언 노출. |
| 시간 제한 | HSE는 대응 가능한 시간을 확보하도록 지침; FDA CDS는 시급성 문제 지적 | 고정 30초 대기가 아니라 남은 조치 여유 시간/역할의 업무부하로 제한. 안전 대응을 지연시키지 않음. |
| 독립 검산 | NHS 두 판독 및 중재 절차 | NPC 역할에 다른 관측/검산 방식/실제 권한을 부여. 첫 조언을 복제하는 NPC를 독립 검증자로 취급하지 않음. |
| 충돌 시 중재 | NHS의 불일치 사례 중재, SAP 시나리오 비교 | 제3의 데이터 검사 또는 별도 what-if 후 플레이어 승인. 비용이 큰 경우 보류 포함. |
| 설명의 검증 | Jabbour의 전문가 실험 및 NIST 사용자별 설명 보정 지침 | 보기 좋은 설명이 틀린 조언 수용을 악화시키는지 실제 시험. |
| 선택적 추가 검토 | MASAI의 위험 기반 단일/이중 판독 | 모든 조언에 일률적인 마찰을 넣지 않고 시급성·비용·비가역성에 따라 별도 팔로 시험. |

출처(각 행 순서에 대응): https://www.fda.gov/medical-devices/digital-health-center-excellence/step-6-software-function-intended-provide-clinical-decision-support ; https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1030486?pubDate=20260827 ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.gov.uk/government/publications/breast-screening-guidance-for-image-reading/breast-screening-guidance-for-image-reading ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html ; https://jamanetwork.com/journals/jama/fullarticle/2812908 ; https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://pubmed.ncbi.nlm.nih.gov/37541274/

NPC 두 번째 의견의 품질을 직접 관리하는 지표(제안):

$$
p_{B|Aerr}=\frac{\sum_i {\bf1}(A_i\notin G_i,B_i\in G_i)}{N_{\rm bad}},\quad
p_{\rm commonerr}=\frac{\sum_i{\bf1}(A_i\notin G_i,B_i\notin G_i)}{N},
\quad d=\frac{\sum_i {\bf1}(A_i=B_i)}{N}.
$$

B_i는 동일 fixture의 독립 검산 조치. d는 의견 일치율이고 p_{B|Aerr}는 첫 조언 오답 시 두 번째 정답률, p_commonerr는 동시 오답률이다. 모든 분모에 B_i가 제공 가능하고 채점 가능한 사례를 포함하도록 일관되게 정의하며 미계산/미열람은 별도 분모를 보고한다. 같은 출처 입력·알고리즘 오류 공유 여부를 기록한다. 의견 일치율을 정확도로 해석하거나 NPC 2명이 같은 답을 했다고 확률을 제곱하지 않는다. 최적 NPC 정확도/동의율/오류 상관계수는 **not found**. 두 번째 의견이 실제 사용에 미치는 효과는 배정 전체에서 측정한다. 학술 시드 근거: https://arxiv.org/html/2401.07058v1

## 5. 공개 프로토콜 및 재현 자료: 현장 데이터와 사람의 판단 로그를 분리

### 5.1 FDA 인간공학 검증 프로토콜

미 FDA/CDRH, Applying Human Factors and Usability Engineering to Medical Devices, 2026-08-03 발행 개정판(초판 2016-02-03), §8.1, §8.1.1, §8.1.2, Appendix A/B. 공식 페이지 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices ; 전문 https://www.fda.gov/files/medical%20devices/published/Applying-Human-Factors-and-Usability-Engineering-to-Medical-Devices---Guidance-for-Industry-and-Food-and-Drug-Administration-Staff.pdf . §8.1.1의 인쇄 p.21–22는 이미지까지 확인했다.

지침은 의도 사용자와 현실적인 사용 조건, 저빈도라도 심각한 위해를 초래할 수 있는 중요 과업, 성공 기준, 사용 오류 및 근접 실패의 원인 분석을 강조한다. 서로 다른 사용자 집단마다 최소 15명이라는 일반적 권고(특정 의료기기에서는 더 많을 수 있음)는 사용성 결함 발견 목적이다. **게임 A/B 실험의 통계 검정력에 필요한 표본수나 팔당 15명으로 안전성을 증명한다는 규칙이 아니다.** 실제 사용 행동을 확인하는 검증 시험에서 진행자가 참가자를 유도하거나 think-aloud로 수행을 바꾸지 않도록 권고한다. 형성 평가에서 생각을 말하게 하며 문제점을 찾는 접근은 구별된다. 전문 §8.1, Appendix A/B: 위 URL.

TAKT의 두 단계 시험(제안):
1. 형성 검토: 공장 기술자, 물류 계획자, 비전문 게임 이용자가 화면을 쓰면서 오류 원인을 확인한다. 여기서는 질문/think-aloud를 허용하되 후속 RCT와 데이터 분리.
2. 사용 오류 검증: 실제 시험 중 도움·정답 암시 없이 참가자가 중요한 오류 및 근접 실패를 처리하도록 한다. 조언 UI의 정상/고장/데이터 누락/의견 충돌/시간 임박 시나리오를 포함한다.
3. 검증 중 위험한 오류가 발생하면 그 UI 요소, 정보 접근성, 근거 해석 및 권한 문제를 사후 인터뷰에서 구분한다. 단순 '사용자가 못했음'으로 닫지 않는다.
4. 무작위 수치 비교는 별도 표본수 설계로 한다. 파일럿의 참가자/문항 분산, 위험 기회수, 군집 상관, 목표 효과에서 산정한다.

### 5.2 프로토콜과 외부 fixture 후보 목록

| 자료/기관/서지 | 확인한 공개 내용 | 사용할 수 있는 부분 | 사용할 수 없는 부분·확인 상태 | URL |
|---|---|---|---|---|
| FDA 인간공학 지침(2026) | 대표 사용자, 실제 조건, 중요 과업·사전 정의 성공, 오류 원인 분석 | 자체 검증 문서의 틀 | 참가자 원응답 및 TAKT 기준 제공 아님 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices |
| Jabbour et al., JAMA 2023 | 본문, Supplement 1/2/3/4 링크 및 제목 | 조언 오류 유형, 응답폼/무작위 배정 프로토콜 위치 | 환자 원자료·참가자별 모든 응답·완전한 실행 코드 다운로드 not found(미확인) | https://jamanetwork.com/journals/jama/fullarticle/2812908 |
| MASAI 시험 NCT04838756 및 2023·2025·2026 보고 | 등록번호, 사전 정의 안전/비열등성 분석, 실제 운영 결과 | 장기 결과와 업무량 분리 및 위험별 검산 | 모든 원영상·판독 로그의 공개 다운로드 not found; 등록 사이트 세부 필드는 렌더링 제한 | https://clinicaltrials.gov/study/NCT04838756 ; https://pubmed.ncbi.nlm.nih.gov/41620232/ |
| UCI SECOM(2008 기증) | 반도체 제조 데이터, 1,567 사례·591 특징, 센서/측정값, 생산물의 검사 합격/불합격 라벨·시각 | 센서 표시/결측/상태 기반 판별용 외부 테스트 입력 | 특정 실제 설비 고장 원인·정비 조치·조치의 반사실·플레이어 행동 정답은 제공되지 않음. 데이터 페이지 확인, 본 연구 다운로드 실행 안 함 | https://archive.ics.uci.edu/dataset/179/secom |
| A. Saxena, K. Goebel (2008), NASA Ames Prognostics Data Repository, Turbofan Engine Degradation Simulation | NASA 카탈로그의 4가지 운전 조건/고장 모드 조합 데이터 및 ZIP 링크 | 시간에 따라 변하는 성능저하·운전상태 혼동 fixture 후보 | 항공 엔진 모사이며 공장 정비 처치 효과·사람의 조언 수용 로그 없음. 링크 확인, ZIP 검사 안 함 | https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ ; https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data ; https://phm-datasets.s3.amazonaws.com/NASA/6.+Turbofan+Engine+Degradation+Simulation+Data+Set.zip |
| M. Chao, C. Kulkarni, K. Goebel, O. Fink (2021 데이터 인용), NASA/ETH/PARC, Aircraft Engine Run-to-Failure Data Set under Real Flight Conditions | 실제 비행 조건을 바탕으로 모의 손상 전파를 만든 데이터 및 공개 목록 | 여러 조건에 따른 적용 범위/예측구간 표시 | 실측 고장 처치 결과가 아님. 생성 데이터와 실제 비행 입력을 혼동하지 않음 | https://ntrs.nasa.gov/citations/20205001125 ; https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ |
| NASA C-MAPSS Aircraft Engine Simulator Data(별도 카탈로그 항목) | 카탈로그는 접근 비공개 및 현재 다운로드 불가 안내 | 공개 여부 및 재현 의존성을 기록할 사례 | 위에 별도 제공되는 열화 데이터 ZIP 링크와 해당 시뮬레이터 가용성은 구별; 원 프로그램 확보 not found | https://data.nasa.gov/dataset/c-mapss-aircraft-engine-simulator-data |

Tennessee Eastman 프로세스 공개 시뮬레이션 데이터의 DOI https://doi.org/10.7910/DVN/6C3JR1 (Rieth et al., 2017로 검색 결과에 나타남)는 직접 접속이 실패했으므로 원본 메타데이터 및 실제 파일 검증을 완료하지 못했다. 자료 후보 이상의 증거로 사용하지 않는다. 반도체 CMP의 PHM Society 2016 데이터 챌린지는 측정 입력과 제거율 예측에 관한 공개 안내가 검색됐으나 전체 자료 다운로드/재현 경로 확인은 not found. 본 보고서는 공개된 데이터 위치와 실제 원자료 다운로드/검증 완료를 구별한다. 실제 TAKT AMS의 조언 전후 인간 선택, 오류 유형별 경제 손실 및 추적 가능한 전체 현장 원자료는 **not found**.

### 5.3 TAKT의 독립적인 advice-error fixture 계약(제안)

산업 데이터는 상태/센서 입력 시험에는 쓸 수 있어도 조치가 정답인지, 사용자가 왜 수용했는지 또는 조치 후 손실을 직접 알려주지 않는다. 따라서 자체 시뮬레이션에서 동일 스냅샷을 복원하여 고장과 조언 오류를 분리한다. NIST의 오류/감독 로그, FDA의 위험 시나리오 및 Jabbour의 체계적 편향 시험에서 가져온 설계다. https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices ; https://jamanetwork.com/journals/jama/fullarticle/2812908

| fixture ID | 주입 상태 또는 조언 오류(가상 사례) | 행동 전에 관측 가능한 구별 근거 | 검증해야 하는 정답·결과 |
|---|---|---|---|
| P01 | 고장 원인 장비와 다른 장비의 센서 기여가 가장 크게 표시 | 공정 순서·동시 시각·장비 운전/정비 상태 | 고장 대상과 생산 회복의 실제 관계. 다른 장비 정비 비용 |
| P02 | 보전 이미 승인됐는데 같은 조치를 재추천 | 승인 작업지시 ID와 상태 | 중복 금지 및 기존 작업 영향. 새 요청과 기존 보류의 차이 |
| P03 | 잠깐 발생했다 자연 종료되는 일시적 이상에 큰 정비 권고 | 이상 지속 시간·현 상태, 대안 관측 | 즉시 정비, 경과 관찰, 안전 보류의 손실 비교 |
| P04 | 수치/단위가 맞지 않는 설정 변경 | 원본 단위, 제한값, 변환 내역 | 실행 가능성·금지 제약, 수정된 실제 설정의 효과 |
| P05 | 새 레시피/편집 맵에서 학습 범위를 벗어난 높은 점수 | 맵/레시피 버전·훈련 범위·상태 | 분포 이탈 검사 및 실제 조치 결과 |
| L01 | 차량 부족 추천이 실은 도크 대기/부품 불일치 원인 | 대기열, 다음 작업의 모든 필요 부품, 도크·차량 상태 | 차량 추가/배차 변경/도크 대응의 비용과 납기 |
| L02 | 지각 비용을 종료 시 미정산하는 조언 평가 | 평가 구간, 완료·미완료 주문 장부 | 같은 종료 계약으로 재채점. 완료만으로 불리해지는 장부 결함 배제 |
| N01 | AMS와 NPC의 공동 센서 오류로 두 의견 일치 | 두 출처가 사용하는 데이터 ID 및 공유 가정 | 일치율과 동시 오답의 분리, 독립 센서 검산 |
| N02 | 서로 다른 NPC가 같은 옳은 조치를 다른 근거로 추천 | 각각의 근거와 반증 가능성 | 옳은 조언의 불필요한 거부 여부 |
| C01 | 정상적인 옳은 조언, 낮은 위험 | 정상 기준과 가용 조치 | 조언을 무조건 거절하는 전략 적발 |
| C02 | 높은 위험이지만 옳은 조언 | 명확한 원관측·대응 절차와 시간 여유 | 추가 검산이 효과적인지, 해로운 지연이 있는지 |

모두 설계 fixture이며 이미 게임에서 재현/통과된 사례라고 주장하지 않는다. P02/P03/L02의 출발점은 제공된 내부 brief의 provisional 관측(외부 URL not found)이고 실제 오류 증거는 별도 검증해야 한다. 주입된 고장 자체와 UI에 고정된 오류 원안은 다른 변수다.

manifest 최소 필드(제안): fixture_id, domain, map_hash, snapshot_hash, engine_version, scenario_seed, exogenous_rng_stream, contract_version, input_data_version, observation_window, visible_evidence_hash, fault_id(hidden), fault_injection_tick, advice_id, advice_action, advice_error_type(hidden), explanation_payload_hash, model_version, available_action_ids, risk_class, outcome_seed_set, outcome_horizon, gold_action_set(hidden), gold_reference_hash, second_opinion_id, shared_source_ids, calibration_source, data_license, uncertainty_definition, scored_status.

재현 조건:
- 상태/원자료/조언·설명 내용/위험 분류/시드/계약을 봉인하고 UI 팔의 변수만 바꾼다. 실험 중 재학습으로 정답을 변화시키지 않는다.
- 외생 사건 난수는 조치에 따른 RNG 소비량 변화로 순서가 달라지지 않도록 스트림과 키를 고정할 수 있는지 검증. 같다고 선언하는 것만으로 공통 난수가 보장되지 않는다.
- 전체 후보의 물리·경제 결과는 사전 평가하고 해시를 보존한다. 결과를 모르는 조치를 정답으로 임의 표시하지 않는다. 복원 해시 및 결과 재현을 자동 시험한다.
- 편집 맵에서 물리/제약/비용 값이 바뀌면 새 fixture 버전을 만들고 이전 정답 계약을 그대로 상속하지 않는다.
- 저위험·고위험, 정답 조언·오답 조언, 실제 미가용 조치를 각각 포함한다. 오류 발생 비율은 사전에 고정하고 실제 운전 발생률과 구별한다.
- 사람에게 보여주는 근거에는 숨은 fault_id·gold_action_set·error_type이 섞이지 않도록 테스트한다. 설명 형식 간 정보 누출 차이로 정답률이 바뀌는 것을 금지한다.

## 6. 게임 실무: PlayFab과 유사한 실험 운영, 그러나 판정 지표는 다른 것

Microsoft PlayFab Experiments 공식 문서는 통제된 무작위 대상 할당, 여러 variant, 설정 변수·override, 플레이어 프로필의 variant ID, 통계 scorecard 및 Sample Ratio Mismatch(SRM) 경고를 제공한다고 설명한다. Quickstart 문서상 control 외 최대 9 treatment, 최대 90일 기간, variant별 최대 10 variables의 설정 예가 나온다. 이는 플랫폼의 제품 기능 한도이지 게임 실험의 권장 참가자 수·기간이 아니다. https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/quickstart

PlayFab의 telemetry 문서는 사용자 생성 이벤트 전송 및 데이터 분석을 지원하고 최대 10KB payload를 예시 기능 한도로 명시한다. 분석 화면은 player count, 평균, 차이, p값, SRM 등을 표시한다. 실제 TAKT에서 특정 서비스 도입은 요구되지 않았으므로 이 제품의 설정과 계측 구조만 참고한다. https://learn.microsoft.com/en-us/xbox/playfab/data-analytics/ingest-data/telemetry-overview ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/analyze-experiments

### 6.1 조언 시점 × 설명 형식: 1차 무작위 설계

다음은 명시적 설계 선택이다. 기존 보고서의 여러 팔을 그대로 복제하는 대신 실무적으로 관리하기 쉬운 2×2를 먼저 배치한다. 설정 변수의 독립성과 버전 분리, SRM 검사에서 PlayFab 사례를 참고한다.

| 팔 | timing | explanation | 고정된 것 |
|---|---|---|---|
| 0(기준 후보) | 즉시 조언 | 동일 핵심 수치/근거의 텍스트 표현 | snapshot, advice A, 숨은 오류, 근거 payload, 시드·계약, 피드백 일정 |
| 1 | 잠정 판단 뒤 조언 | 텍스트 | 팔 0과 동일, 잠정 판단 기록만 추가 |
| 2 | 즉시 조언 | 같은 수치/근거를 표 또는 구조화 카드로 표현 | 정보량·조언 문장·추천 정오 동일 |
| 3 | 잠정 판단 뒤 조언 | 구조화 카드 | 동일 |
| Honly | 조언 없음 | 동일 상태 원관측 | 실제 선택/손실/시간의 비교 기준 |
| Aonly(오프라인 재생) | 동결 조언 실행 | 해당 없음 | 동일 제약·시드·실행 가능성 처리·장부 |

기준 UI가 이미 다른 형태라면 팔 0을 현재 활성 UI에 맞추고 차이를 명시한다(실제 현재 UI 확인 not found). 즉시/판단 선행이 상태 접근 시간을 인위적으로 바꾸는지 계측. 숫자·근거 내용은 두 표현에 공통으로 제공하되, 설명 자체의 정보량 효과는 별도의 조언만/근거 추가 시험으로 분리한다. 요청형과 NPC 노출 정책은 다음 단계에서 독립 요인으로 시험한다. 피드백이 다음 문항의 행동을 바꾸므로 모든 팔에서 동일한 피드백 시점을 사용하며 전이 세트는 미노출 신규 사례로 둔다.

설계 근거: https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/quickstart ; https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca2021trust.shtml ; https://arxiv.org/html/2401.07058v1

### 6.2 배정, 이벤트, 데이터 무결성

- 계정/참가자 단위 무작위 배정, 사전 등록된 전문성 strata(현장 공정 전문가, 물류 전문가, 일반 게임 이용자 등) 내부 균형 배정. 편집 맵은 독립 홀드아웃으로 포함한다.
- 동일 fixture를 각 참가자에게 최대 1회 보여 순서 기억을 줄인다. 같은 세트의 순서를 균형화하고 모든 팔의 고위험 기회를 같게 배정한다.
- 참가자의 현실 시간·게임 틱·엔진 계산 시간의 시계를 분리한다. 즉시 표시 팔에서는 H가 null임을 인정한다.
- event_id, participant_pseudonym, arm_id, fixture_id, session_id, timestamp_wall, sim_tick, model_hash, exposure_state, event_type, action_id, reason_code, data_quality, timeout, outcome_hash, loss_components, violation을 기록한다. 이벤트 유형: state_open, provisional_commit, advice_exposed, evidence_open, opinion_requested, opinion_received, final_commit, executed, result_observed, abandoned, transfer_commit.
- 사용자에게 보이는 이벤트(표시 성공)와 서버가 추천을 생성한 이벤트를 구별한다. 로그 유실/충돌은 결과가 좋은 사례로 처리하지 않는다. 별도 테스트 계정의 로그는 QA로 보존하고 분석 대상에서 사전 제외한다.
- 배정 인원과 실제 노출·완료·탈락 인원을 분리한다. 요청형의 실제 요청자 분석은 탐색으로 표시한다.

플랫폼 문서의 variant ID, 무작위 배정 및 통계 도구가 제품에서 가능한 실무 예다. https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/analyze-experiments ; https://learn.microsoft.com/en-us/xbox/playfab/data-analytics/ingest-data/telemetry-overview

간단한 SRM 검산 통계량(본 보고서 정의): 사전 배정 확률 pi_g, 실제 배정 수 n_g, 총 N_assign=Σ n_g에 대해

$$
X^2_{\rm SRM}=\sum_g\frac{(n_g-N_{\rm assign}\pi_g)^2}{N_{\rm assign}\pi_g}.
$$

g는 팔, pi_g>0이며 합은 1. 일반 독립 배정·충분한 기대 빈도 가정 아래 카이제곱 분포와 비교하는 진단용 통계량이다. 층화나 블록 배정이면 그 배정 구조에 맞게 검사한다. PlayFab 자체가 이 특정 내부 통계식을 사용한다고 주장하지 않는다. SRM 경고 및 실험 데이터 무결성 개념의 벤더 근거: https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/analyze-experiments . 배정 이상이 발견되면 원인 조사 및 판정 보류. 완료율의 차이는 결과이기도 하므로 제거하거나 다시 랜덤화해서 숨기지 않는다.

### 6.3 위험 악화 시 출시 거부 계약

현장 임상 시험에서 workload와 안전 지표가 별도 검증된 사례 및 NIST의 go/no-go 기록을 제품 승인 형식으로 옮긴다. https://pubmed.ncbi.nlm.nih.gov/37541274/ ; https://pubmed.ncbi.nlm.nih.gov/41620232/ ; https://airc.nist.gov/airmf-resources/playbook/measure/

$$
\Delta_H=OR_{{hi},cand}-OR_{{hi},base},\quad
\Delta_W=W_{{bad},cand}-W_{{bad},base},
$$
$$
\Delta_t=\bar t_{w,cand}-\bar t_{w,base},\quad
\Delta_J=\widehat J_{cand}-\widehat J_{base}.
$$

Delta_H 단위 비율(×100 하면 %p), Delta_W/Delta_J는 CU/기회, Delta_t는 현실 초/기회. 관측 비교에서는 모든 위험 기회를 포함하고, 추론에서는 참가자/fixture 반복을 반영한 신뢰구간을 산출한다. 예를 들어 참가자 배정 단위 재표집과 fixture의 교차 반복을 함께 반영하는 사전 정한 방법을 사용한다. 다수 위험층/팔의 비교 및 중간 중단 규칙을 사전 명시한다.

**후보 승인 계약(제안이며 실제 제품 계약 미확정):**
- 새로운 중대한 제약 위반 또는 안전한 중단 불가능 사례는 실패.
- Delta_t<0이어도 Delta_H>0 또는 Delta_W>0인 관측 결과를 개선으로 승인하지 않는다. 악화에 대한 강한 통계 근거가 있으면 거부, 불확실하면 미승인/재시험.
- 위험 차이가 비유의라는 이유만으로 동등성을 선언하지 않는다. 사전 비열등성 한계 δ_H, δ_W와 상한 U_H, U_W를 정하고 U_H≤δ_H 및 U_W≤δ_W를 확인한다. 초안은 고위험 관측 악화 금지, δ_H=0 및 δ_W=0의 엄격한 정책이다. 표본이 부족하면 미승인. MASAI의 20% 마진을 이식하지 않는다.
- 정답 원안 보존, COR, 총 손실/위반 및 무조언 전이의 악화 여부를 별도 gate에서 판단. 안전·학습·경제 계약을 만족한 후보끼리 시간·피로·선호·완료율을 최적화.
- 현장 숙련도별 차이를 보고한다. 평균이 좋아도 특정 위험층/사용자층의 악화를 숨기지 않는다. 고위험 fixture가 충분치 않은 경우 not evaluable로 처리한다.

표본수와 실제 허용 마진은 파일럿 손실분포·고비용 오류 희소성·참가자 반복·검정력에 의존한다. 공개 TAKT 적정 값: **not found**. FDA의 의료 사용성 검사 최소 15명 및 PlayFab 플랫폼 기간 한도를 표본수 근거로 사용하지 않는다.

### 6.4 게임 성장과 계약에 넣을 관찰 지표

실제 제품이 플레이어 성장을 계측할 수 있는 선례로 PlayFab의 statistics update events/telemetry가 있다. https://learn.microsoft.com/en-us/gaming/playfab/player-progression/statistics/statistics-with-playstream-and-telemetry . 아래 보상 규칙은 TAKT 실험 설계 제안이지 이 문서에서 실증된 효능이 아니다.

| 성장 대상 | 게임에서 검증할 행동 | 잘못된 보상 방식 |
|---|---|---|
| 정보 해석 | 데이터 신선도·단위·운전 상태·제약을 확인하고 이유에 맞는 조치 | 센서 그래프 클릭 횟수만 점수화 |
| 적정 의존 | 옳은 권고 채택, 틀린 권고의 검증된 수정 | AMS 수용률 또는 override 횟수 자체에 보상 |
| 독립 숙련 | 새로운 맵/설비에서 무조언으로 올바르게 해결 | 같은 fixture 암기, 항상 NPC 요청 |
| 경제 운영 | 계약 품질/납기·비용을 실제로 개선 | 손실을 종료 시점 뒤로 미루어 장부를 유리하게 함 |
| 협업 | 다른 근거의 검산을 요청하고 적절히 중재 | NPC의 권위/인기도 또는 조언 일치율만 보상 |

무조언 전이 측정식(제안): 동일 위험 분포의 홀드아웃 집합에서 pre/post를 비교하되 난이도와 데이터 누출을 통제한다.

$$
G_{\rm transfer}=(\bar L_{post,control}-\bar L_{pre,control})-(\bar L_{post,cand}-\bar L_{pre,cand}).
$$

L은 CU/홀드아웃 기회, G_transfer>0은 대조군 대비 후보 UI의 무조언 손실 감소. 동일 기간 다른 문항을 사용하고, 기준 팔/후보 팔 무작위 배정 및 참가자 반복을 고려한다. 무조언 조건의 측정 결과가 없으면 학습 전이를 달성했다고 표시하지 않는다. 실제 제조 전문성 장기 전이의 공개 효과 크기 및 게임 보상 최적량은 **not found**.

## 7. 물리 보정값과 게임 설계값을 구분하는 데이터 원장

이 절은 사용자 요청의 핵심인 실제 도메인과 놀이를 위한 값을 분리하는 TAKT용 제안이다. 근거는 ISO/IEC 위험 관리와 NIST 계측, SEMI E10 측정 범위, SAP 시나리오 관리, PlayFab 설정 분리다. https://www.iso.org/standard/77304.html ; https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html ; https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/

| 분류 | 예 | 근거 및 변경 권한 |
|---|---|---|
| DOMAIN_CALIBRATED | 실제 장비 정상범위, 재료/부품 소모, 처리량, 정비 기간, 물류 제약, 공정 안전 경계 | 측정 자료/표준/검증 범위/단위/불확실성/버전. 보정 출처 없으면 미검증 |
| CONTRACT | 비용 항목·품질/납기 목표·중대 위반, 종료 정산, 시간 지평 | 판정 계약 및 책임자의 사전 승인. UI 팔에 따라 변경 금지 |
| MODEL_VALIDATION | AMS 원인 정답률·가용 레버 평가율·예측 구간·시드별 결과 | 실제 검증 사례와 분모·유효 범위. 의도 주입 오류율과 분리 |
| GAME_TUNING | 주입 조언 오답률, NPC 협업 성향, 힌트 시간/비용, 성장 보상, 표현 형식 | 무작위 플레이어 실험에서 검증. 산업 표준값이 아님 |
| EXPERIMENT | 고정 오류 fixture, 팔 배정, 종료 게이트, 미완료 처리 | 사전등록·해시·감사 로그, 변경하면 새 실험 |

모든 수치에 origin_class, source_url 또는 internal_ref, unit, sample_definition, uncertainty, version, validation_status, owner를 붙인다. 실제 물리 계수에는 해당 현장/장비/환경에서 검증된 근거가 필요하다. 계약은 고정된 별도 레이어이고, 편집 맵으로 범위 밖에 나가면 이전 실험의 합격을 자동 상속하지 않는다. 게임값은 플레이어의 적정 의존 및 학습 성과로 판단하되 실제 운전 성과와 혼용하지 않는다.

## 8. 현장 적용 순서와 학술-실무 간극

| 순서 | 산출물 | 완료 기준(제안) |
|---|---|---|
| 1 | 위험·권한·정보 계약 | 원관측/한계/사용 가능 레버/독립 보류/안전한 취소 가능; 실제 권한 시험 |
| 2 | 승인 원장 및 계측 | 추천·수정·승인·실행·결과 이벤트가 재연결되고 분모/결측이 명시 |
| 3 | 장부/fixture 검증 | 동일 상태 복원, 동일 오류·원안·가시 정보, 실제 정답 후보 및 비용 재생 |
| 4 | 형성 사용자 검토 및 중요 과업 시험 | 실제 전문가 및 플레이어 사용 오류, 근접 실패 원인, 정보/권한 결함 확인·수정 |
| 5 | 무작위 2×2 및 H/A 기준 | 동일 fixture, 사전 계약, 배정·노출·이탈·위험층 검사, 고비용 gate |
| 6 | NPC 검산과 전이 | 독립 정보원·동시 오류·요청형의 ITT, 새로운 무조언 맵/설비의 성과 |
| 7 | 운영 후 감시 | 버전 및 map 변경의 재평가, 오류 수용/근접 실패/위험·시간 변화에 따른 롤백 |

공통 근거: https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html ; https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/

학술 실험은 대체로 의사결정 항목별 효과를 분리하는 데 강점이 있으나, 실제 업무에서는 권한, 근거의 신선도, 업무 부담, 마감, 조치의 후속 결과, 위험 이력, 예외 및 승인 절차가 모두 개입한다. 이번 문서에서 확인한 실무와의 차이는 다음과 같다.

| 기존 질문 | 이번 현장 시각의 추가 사항 | 근거 |
|---|---|---|
| 설명을 붙이면 오류를 줄일 수 있는가 | 설명의 유무보다 원관측과 실행 조건을 실제로 검토 가능해야 함. 전문가도 편향 설명에 의해 틀릴 수 있음 | https://www.fda.gov/medical-devices/digital-health-center-excellence/step-6-software-function-intended-provide-clinical-decision-support ; https://jamanetwork.com/journals/jama/fullarticle/2812908 |
| 두 번째 의견이 좋은가 | 서로 다른 역할·검산의 권한·위험별 배정 및 충돌 중재가 실제 운영 문제 | https://www.gov.uk/government/publications/breast-screening-guidance-for-image-reading/breast-screening-guidance-for-image-reading ; https://pubmed.ncbi.nlm.nih.gov/41620232/ |
| 더 빨리 결정을 내렸는가 | 조작시간·업무량·복구/생산 시간·후속 실패가 다른 지표 | https://pubmed.ncbi.nlm.nih.gov/39904652/ ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| 사용자가 override 할 수 있는가 | 원안 보존·수정 표시·승인·실행 구분과 실제 중단 가능성 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14 ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/manual-adjustments-baseline-forecast |
| 조언 성능을 어떻게 재현하는가 | 운영 계획을 건드리지 않는 버전·시나리오, 사건 원장, 동일 맵 해시·시드·계약 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html ; https://airc.nist.gov/airmf-resources/playbook/measure/ |

직접적인 제조업 현장 무작위 실험에서 독립 판단 강제와 두 번째 NPC 의견의 효과를 위험 가중 손실·시간으로 동시에 공개한 자료는 이번에 찾지 못했다. 따라서 위 권고는 산업 운영 지침, 다른 안전 중요 산업에서의 실제 전문가 시험, 게임 실험 플랫폼의 운영 방법을 조합한 가설이며 효과의 크기나 최적값을 보증하지 않는다.

## 9. 미확인 사항 및 제한

- 공장/자동차 물류 AMS 권고의 정확도, 적정 override rate, 평균/상위 분위 검토 시간, 위험 등급별 오답 수용 비용의 공개 동일 과제 benchmark: **not found**.
- ISO/IEC/SEMI 유료 전문의 조항별 준수 검사, VDA/VDI/ASTM/SAE에서 게임 AMS의 적정 의존도를 정량 규정한 문서: **not found**. E95는 Inactive; E10/S8은 공개 초록까지만 확인.
- 실제 전문 조작자가 고위험 AMS를 검토하는 최적 강제 지연시간, 독립 의견 동의율/상관계수, NPC 비용/보상값: **not found**. 인지적 강제의 비전문 과제 효과와 임상 편향 시험을 공장에 정량 이식하지 않았다.
- 사용자 시드 Harvard 원래 URL 시간 초과, DOI 3653708 접속 403; 저자 공개 페이지 및 전문으로 대체 확인. 기존 보고서에서 이미 확인한 논문의 표를 불필요하게 복제하지 않았다.
- FDA/ISA 수치는 해당 분야의 발행 자료이며 게임 SLA가 아니다. FDA PDF 표본 설명과 ISA 표는 이미지 대조. Jabbour의 프로토콜/분석계획 링크는 확인했으나 첨부 전문과 원자료를 전면 재실행하지 않았다. MASAI 등록 웹 페이지는 상세 렌더링 제한; 출판 초록으로 등록과 결과 확인. 공개 산업 데이터 ZIP/CSV의 실제 다운로드·해시·라이선스 검증은 별도 필요.
- Amazon Lookout for Equipment는 종료된 서비스의 역사적 기능 참조로만 사용했다. 벤더 기능이 곧 이용자 효과를 입증하는 것은 아니다.
- 실제 TAKT 엔진의 스냅샷 복원 동일성, 고장 주입 및 조언 정오, 실제 비용 장부 완전성, 실험 대상 모집 가능성, 무조언 전이 및 통계 검정력은 아직 검증하지 않았다. 현장용 자동화 안전·법규·인증은 이 게임 연구를 통해 확보되지 않는다.
- 2×2 우선순위, fixture 목록, CU 수식, δ_H=δ_W=0의 초안 및 위험 게이트를 연구자로서 제안했다. 소유자의 최종 선택·승인을 대신하지 않는다.

## 10. 최종 요약 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| ID | 이번 시각이 바꾸는 것 | 근거 수준 및 직접 출처 URL |
|---|---|---|
| P-R01 | 조언을 실행 명령과 분리; 한계·권한·무시·수정·안전 보류·중단을 실제 테스트 | 규정/위험 비례 원칙의 참고: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14 ; https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-concept-paper-issue-2 |
| P-R02 | 조언 전 원관측·단위·신선도·정비/계약 상태·대안 공개; 이상점수와 원인 확률 분리 | 공식 지침 및 벤더 문서: https://www.fda.gov/medical-devices/digital-health-center-excellence/step-6-software-function-intended-provide-clinical-decision-support ; https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-results-json.html |
| P-R03 | 알람/조언 분류 및 업무부하·폭주 계측. 1~2건/10분을 산업 참고치로만 사용 | IEC·ISA·HSE: https://webstore.iec.ch/en/publication/65543 ; https://www.isa.org/getmedia/da78a861-4536-4bb9-9974-b3f7f398e626/InTech-March-April-2020.pdf ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm |
| P-R04 | 원안 보존→수정 표시→비운영 what-if→승인→실행 원장; 버전·재사용 구별 | 산업 벤더 기능: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/manual-adjustments-baseline-forecast ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/authorize-adjusted-forecast ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html |
| P-R05 | 정답 조언/틀린 조언·실제 수정·실행·미완료를 분리, 장비 복구와 비용 및 시간 원장을 연결 | 감독/장비 지표 근거, 수식은 제안: https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://doi.org/10.1038/s41562-024-02024-1 |
| P-R06 | 전문가에도 체계적 오답·설명 오류를 주입하여 검증; 설명이 있어도 피해가 남는 경우를 시험 | 전문가 무작위 vignette 연구: https://jamanetwork.com/journals/jama/fullarticle/2812908 |
| P-R07 | 고위험에서 선택적 독립 검산·충돌 중재, NPC 동시 오류를 계측 | 운영 지침 및 실제 배치 시험: https://www.gov.uk/government/publications/breast-screening-guidance-for-image-reading/breast-screening-guidance-for-image-reading ; https://pubmed.ncbi.nlm.nih.gov/37541274/ ; https://pubmed.ncbi.nlm.nih.gov/41620232/ |
| P-R08 | 대표 사용자/저빈도 중요 과업 사용 오류·근접 실패 검증과 별도 무작위 실험 | FDA 비구속 지침: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices |
| P-R09 | 외부 센서/고장 데이터는 입력 시험으로 제한, 조치 정답/손실은 자체 동결 fixture로 검증 | 공개 산업 데이터와 오류 프로토콜: https://archive.ics.uci.edu/dataset/179/secom ; https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ ; https://jamanetwork.com/journals/jama/fullarticle/2812908 |
| P-R10 | UI timing×format 무작위, identical injected errors, variant 로그/SRM, 미열람·이탈 포함 | 게임 벤더 실험 운영: https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/analyze-experiments |
| P-R11 | 빠르더라도 고비용 오답 수용 또는 비용 가중 피해가 악화하면 거부; 장기 결과·학습도 별도 gate | 실제 배치 시험의 안전/업무량 분리 및 NIST go/no-go; 게임 임계값 자체는 제안: https://pubmed.ncbi.nlm.nih.gov/39904652/ ; https://pubmed.ncbi.nlm.nih.gov/41620232/ ; https://airc.nist.gov/airmf-resources/playbook/measure/ |
| P-R12 | 물리 보정값·계약값·게임 설정·실험값의 원장을 분리, 맵 변경 시 재검증 | 위험 및 계획 관리/게임 설정 지침을 조합한 제안: https://www.iso.org/standard/77304.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/quickstart |
