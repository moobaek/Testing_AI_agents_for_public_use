---
id: X046-webgpt-practice
question_id: X046
domain: manufacturing-processes
source: webgpt-practice
title: 식품 열처리 냉점과 누적 치사율
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #23 — 안전 한계가 있는 제조 공정에서 평균 온도만으로 충분한 처리가 됐다고 판단하는 오류를 검증하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X046 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X046 실무·표준·벤더 연구보고서 — 이동하거나 불확실한 냉점의 식품 열처리: 현장에서 어떤 증거를 요구하는가

- 조사일: 2026-11-28
- 대상: TAKT 공장 시뮬레이터와 공정 독립형 공통 물리 엔진
- 비교 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X046/webgpt.md (master, blob 6aefe9272c4b12b831e122546e8fa2f4b903d146). 기존 원문을 읽고, 열전달 이론·CFD·학술적 D/z 자료의 일반 조사와 중복되지 않도록 시험 실무, 표준의 적용 범위, 계측기 사양, 산업 설비 사례와 승인 경계를 중심으로 추가 조사하였다.
- 가정: 우선 밀폐 포장 제품의 배치식 레토르트와 냉장 유통용 heat-chill 공정으로 범위를 제한한다. 미국 저산성 통조림(LACF), Codex 국제 지침, 캐나다·아일랜드의 실무 지침은 서로 다른 적용 범위를 가진다. 연속 무균충전, 마이크로파, 고압, 저수분 식품, 가정용 조리, 한국 내 실제 영업·품목 인허가를 하나의 모델로 합치지 않는다. 대상 제품·균주·설비·관할은 아직 지정되지 않았다.
- **안전 경계:** 아래 내용은 공학 모델 개발 및 검증용이다. 문헌의 온도·시간·D/z·F 수치와 실무 시험 조건은 특정 제품이나 공장에 대한 제조 레시피, 예정공정(scheduled process), 안전 보증, 출하 허가가 아니다. 실제 위해 관리와 공정의 설정·변경·이탈 판정은 해당 제품 및 설비에 관하여 적격한 사람과 적용되는 법적 절차에 귀속한다. 시뮬레이터가 대신 결정하지 않는다.
- 근거 표기: [확립] 규정·정의·수학적 관계, [관행] 기관/전문가 권고 또는 문서화된 업무, [사례] 특정 실측/벤더 제품 사양, [조건부] 적용 조건 또는 근거가 제한된 주장, [제안] TAKT에 대한 연구·설계 판단. not found는 이번 검색에서 확인하지 못했다는 뜻이며 존재하지 않는다는 단정이 아니다.

## 0. 실무 관점의 결론 — 냉점 계산보다 중요한 것은 냉점 시험의 증거 묶음이다

Codex CXC 23-1979 §7.5.2는 실제 제품 및 설비에서 불리한 조건의 열침투 시험을 시행하고, 실험용 설비의 결과를 상업 운전 중인 생산 레토르트에서 확인하도록 한다. §7.5.2.6–7은 단순 가열곡선과 기울기가 변하는 가열곡선에 대한 변경 시 증거 요구를 구별한다. 이는 단순한 열방정식의 정확도보다 훨씬 구체적인 운전 적용 경계다. 출처: FAO/WHO Codex Alimentarius Commission, 1979(1989·1993 개정, 2011 편집 정정), https://www.fao.org/fao-who-codexalimentarius/sh-proxy/pl/?lnk=1&url=https%253A%252F%252Fworkspace.fao.org%252Fsites%252Fcodex%252FStandards%252FCXC%2B23-1979%252FCXC_023e.pdf

[제안] 기존 원문의 보존형 다구역 모델에 **실측 시험 묶음(qualification evidence package)**을 연결한다. 어떤 설비·용기·제품·적재 조건에서, 무슨 센서로, 어떤 반복 시험을 했고, 어떤 지점/경로가 여전히 관측되지 않았는지 결과와 함께 표시하는 구조다.

| 질문 | 현장 관점의 변경점 | 근거 |
|---|---|---|
| 어느 온도가 입력인가 | 설정값, 설비 기준 온도계, 적재 구역의 매체온도, 제품 내부 열침투 채널을 구분 | https://inspection.canada.ca/en/food-safety-industry/packing-food/temperature-distribution-test?wbdisable=false |
| 냉점은 어디인가 | 설비 공간과 제품 내부를 별도 조사하고, 포장·적재 변경 및 가열모드 변경 시 다시 검토 | https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies |
| 무엇이 계산인가 | 현장에서 사용되는 열침투 곡선, 일반 적산법과 Ball 계열 경험식, 계산된 F를 분리 | https://fsistraining.fsis.usda.gov/pluginfile.php/18440/mod_resource/content/1/TPSP%20Student%20Guide%20Edits12092021.pdf |
| 어떤 실측이 필요한가 | 센서 교정·삽입·누설·위치·시간 기반·반복 런을 추적 | https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies |
| 오차를 어떻게 판정하는가 | 측정 불확실성과 제품별 모델 불확실성을 먼저 정의하고, 독립 시험에서 F 과대예측을 기각 | https://www.fao.org/input/download/standards/11022/CXG_069e.pdf (구체적 기각식은 TAKT 제안) |
| 최적화하면 승인되는가 | 아니오. 공정 변경·이탈의 적격 전문가 판단 및 외부 승인 근거가 별개 | https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-13 |

이번 시각에서 가장 우선할 것은 열모델의 차수를 키우는 것이 아니라 **TD/HD/HP 시험 데이터의 계보와 공정 적용범위를 모델의 필수 입력으로 만드는 것**이다. 계산된 높은 F를 더 좋은 정책 점수로 삼아서는 안 된다.

## 1. 표준과 법령: 어느 문서가 무엇을 규정하는가

### 1.1 규정·전문 지침·벤더 주장 구별

| 기관·문서(발행 연도/번호) | 적용 범위·근거 수준 | TAKT에서의 의미 |
|---|---|---|
| FDA, 21 CFR 113.83, 113.89 및 108.35 | [확립: 미국 해당 제품의 규정] 예정공정 설정, 이탈, 등록·공정 신고 | 실제 예정공정 및 권한 기록은 모델과 독립. https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.89 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35 |
| FAO/WHO Codex CXC 23-1979, §7.5 | [국제 실무 지침] 상온 유통 밀폐 저산성 및 산성화 저산성 식품의 위생 관리 | 단순/복합 가열곡선, 포장, 생산 설비에서 확인 요구. https://www.fao.org/fao-who-codexalimentarius/sh-proxy/pl/?lnk=1&url=https%253A%252F%252Fworkspace.fao.org%252Fsites%252Fcodex%252FStandards%252FCXC%2B23-1979%252FCXC_023e.pdf |
| Codex CXG 69-2008(CAC/GL 69, 2013 편집 수정) | [국제 실무 지침] 위해 관리수단의 validation, monitoring, verification 구별. 수학 모델 사용 시 제품별 검증과 변동성·불확실성 고려 | 모델의 적용성 증명과 공장의 위해 관리 증명을 분리. https://www.fao.org/input/download/standards/11022/CXG_069e.pdf |
| ISO 22000:2018, Amd 1:2024 | [관리시스템 표준] 식품안전 경영시스템 및 HACCP 원칙. ISO 공식 페이지상 2018판이 발행 상태이고 개정 초안 별도 존재 | ISO 인증을 열침투 모델 인증으로 표시하지 않는다. https://www.iso.org/standard/65464.html ; https://www.iso.org/standard/88410.html |
| ISO/IEC 17025:2017 | [시험·교정 기관 역량 표준] 시험기관의 능력, 공평성 및 일관된 업무 | 교정 증명서 및 시험기관의 인정 범위 기록. 해당 센서가 어디서나 정확하다는 뜻은 아니다. https://www.iso.org/standard/17025 |
| CFIA Heat-penetration studies (IFTPS 합의 문서 1995, CFIA 웹 개정 2018-06-13) | [전문 시험 지침] 시험 설계, 제품/용기/설비 변수 및 계측·기록 | HP 실험의 데이터 계약으로 사용. https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies |
| CFIA Temperature distribution test for steam-still retorts (2019-10-21 개정, IFTPS 2014 지침 기반) | [전문 시험 지침] 무교반 증기 레토르트, crateless 제외 | TD 실험의 설비 구성 및 채널·반복 수 참고. https://inspection.canada.ca/en/food-safety-industry/packing-food/temperature-distribution-test?wbdisable=false |
| FSAI Guidance Note No.20, Industrial Processing of Heat-Chill Foods, Revision I(2021) | [아일랜드 정부 실무 지침] 산업용 가열-냉각 식품, 기기 교정과 냉점 시험 | 냉장 식품을 LACF 상업적 무균 공정과 구별. https://www.fsai.ie/getmedia/68870b71-bd82-4303-90f2-c62b0e9b5afe/10144_fsai-guidance-note-20-accessible.pdf?ext=.pdf |
| USDA FSIS, Thermal Processing/Commercially Sterile Self-Paced Training Course, Student Guide (2021-12), Module 6 | [규제기관 교육자료] 열저항·열침투와 공정 계산의 일반/그래프법 및 Ball 경험식 | 계산 방법의 산업 용어와 산출물 호환. https://fsistraining.fsis.usda.gov/pluginfile.php/18440/mod_resource/content/1/TPSP%20Student%20Guide%20Edits12092021.pdf |
| Campden BRI Guideline 74 (2015), Validation and optimisation of thermal processing systems | [산업 연구·서비스 지침] HACCP, 계측, 열분포/열침투, 냉각, 일상 확인 | 공개 목차만 확인; 유료 본문·시험 세부 기준은 not found. https://www.campdenbri.co.uk/publications/pdfs/g74.pdf ; https://www.campdenbri.co.uk/services/thermal-process-validation.php |

ISO 22000의 공식 개요는 열전달 계수나 제품별 살균 조건을 제공하는 표준이 아니다. 유료 ISO 원문을 모두 확인한 것은 아니므로 세부 조항의 수치나 문장을 추정하여 인용하지 않았다. IFTPS 현행 자료는 회원 전용 라이브러리에 제공되는 것으로 확인했으며 최신 전체 지침의 공개 원문은 not found; 따라서 직접 읽을 수 있는 CFIA 자료의 판본·적용대상을 숫자마다 명시했다. 출처: https://www.iso.org/standard/65464.html ; https://www.iftps.org/resources

SEMI, VDA, VDI, SAE의 해당 식품 냉점·사멸량에 직접 적용되는 공정 승인 표준: not found. 산업 전반에서 사용하는 시험기관/온도계 관련 ISO/IEC 및 ASTM 자료를 우선 연결한다. ASTM E220-19 공식 페이지에는 비교 교정의 대상과 사용된 열전대의 불균질성 문제에 관한 적용 제한이 있고, E220-25가 active로 표시된다. 본 조사에서 최신판 전문은 확인하지 못했으므로 -19의 공개 범위만 근거로 사용하고 최신판 세부 허용오차는 not found. https://store.astm.org/e0220-19.html

### 1.2 Validation, monitoring, verification, release는 네 개의 다른 상태

Codex CXG 69-2008 §I, III, VI, VII의 구분에 따라 아래 상태를 설계한다. 산업체가 관리수단의 유효성을 입증하고 관할 기관은 이를 감독하는 관계이며, 모델을 활용하더라도 특정 식품 적용에 대해 필요한 증거를 갖춰야 한다. 출처: https://www.fao.org/input/download/standards/11022/CXG_069e.pdf

| 상태 | 목적 | 우리 시스템의 출력 |
|---|---|---|
| ENGINEERING_MODEL_TEST | 수식·수치·독립 온도 이력 검증 | pass / fail / insufficient / out_of_domain |
| CONTROL_MEASURE_VALIDATION | 실제 위해 관리수단의 능력 입증 | 외부 근거 ID, 평가자, 적용 범위; 엔진 자동 승인 금지 |
| BATCH_MONITORING | 해당 생산 런의 중요 인자 감시 | 실제 센서·제어 이벤트, 시간·누락·이탈 기록 |
| VERIFICATION | 실행 후 관리수단과 기록의 적절성 확인 | 외부 검토 및 감사 기록 |
| RELEASE / DISPOSITION | 생산품 처리·출하에 관한 외부 절차 | 외부 권한자의 기록만 참조; 시뮬레이션의 pass가 전이 조건이 될 수 없음 |

[확립] 미국 LACF에 관한 FDA 검사 가이드 3은 적격 process authority의 예정공정 및 중요 인자 문서를 공장에서 보관하는 실무를 설명하고, 가이드 8은 공정 신고에 요구되는 주요 자료를 설명한다. 시뮬레이터의 내부 데이터셋 식별자는 신고번호나 공정 적합 증명이 아니다. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-3-0 ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-8

## 2. 현장은 온도를 어떻게 측정하는가 — TD/HD/HP의 세 시험

### 2.1 온도분포(TD), 열전달분포(HD), 열침투(HP)

[관행] JBT Process Technology Center의 공개 백서와 CFIA는 설비 분포 조사와 제품 내부 시험을 별개로 다룬다. JBT는 steam/air 레토르트에 열입력유닛(HIU)을 활용한 HD 시험을 설명한다. 이는 매체의 온도가 동일하더라도 용기로 유입되는 열전달이 동일하다고 볼 수 없음을 설비 시험으로 점검하는 접근이다. 근거: https://www.jbtc.com/foodtech/wp-content/uploads/sites/2/2021/09/White-Paper-PTC.pdf ; https://inspection.canada.ca/en/food-safety-industry/packing-food/temperature-distribution-test?wbdisable=false

| 시험 | 직접 계측 대상 | 시뮬레이터에서 검증하는 부분 | 실패 예시(제안) |
|---|---|---|---|
| TD (temperature distribution) | 설비 내 여러 적재 위치의 매체온도, 기준 온도계 | 공간별 경계온도 T_m(x,t) | 동일 설정인데 적재 구역별 응답 차이를 재현 못함 |
| HD (heat transfer distribution) | 동일 조건의 열입력유닛이나 표준 시험체의 응답 | 매체-포장 경계 컨덕턴스/열전달의 공간차 | 매체온도만 같다는 이유로 동일 h를 부여 |
| HP (heat penetration) | 실제 제품/포장 조합 내부의 센서별 온도 | 제품 내부 온도와 냉점 후보의 시간 이력 | 한 센서나 평균 온도만 맞고 느린 위치를 놓침 |

[제안] TD 시험에서 제품 구역을 선정하고 HD로 열전달 차이를 확인한 뒤 HP에서 제품 내부를 검증한다. 실제 방식에 따라 요구되는 시험 종류가 다르므로 모든 설비에 JBT의 steam/air 절차를 법적 의무라고 선언하지 않는다. TD/HD 시험에 물 또는 모사재를 사용했으면 HP에서 실제 제품을 썼는지 데이터 속성으로 구별한다.

### 2.2 CFIA와 FSAI에 제시된 실제 숫자: 제품 모델의 상수가 아닌 시험 설계의 출발점

다음 값은 출처의 특정 적용범위 안에서 해석한다. [관행] 또는 [벤더 사양]이지 범용 안전계수·최소 샘플 수에 대한 국제법이 아니다.

| 항목 | 문서에 제시된 숫자 | 적용 조건 및 출처 |
|---|---|---|
| TD 계측기 배치 | 통상 바스켓/크레이트당 최소 5개 TMD | CFIA 2019 §6, 무교반 증기 레토르트(crateless 제외). https://inspection.canada.ca/en/food-safety-industry/packing-food/temperature-distribution-test?wbdisable=false |
| TD 교정 일치성 | 기준 온도계 대비 0.3°C 초과 차이 계측기 제외, 전체 범위 0.6°C 이하 | CFIA §5. https://inspection.canada.ca/en/food-safety-industry/packing-food/temperature-distribution-test?wbdisable=false |
| TD 시험 시간 및 반복 | 기록 간격 1 min 이하, 안정화 뒤 적어도 10 min, vent 일정 결정에 재현 가능한 최소 2회 | CFIA §8. 모델 내부 적분 스텝의 기준은 아님. https://inspection.canada.ca/en/food-safety-industry/packing-food/temperature-distribution-test?wbdisable=false |
| HP 계측 채널 | 런당 작동하는 열전대 최소 10개 평가 권고; 부족 시 반복 횟수 증가 | CFIA 2018 §5.11, NFPA 1985 참조. https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies |
| HP 반복 | 냉점 사전 탐색 및 중요 인자 확정 후 완전 반복 최소 2회, 결과에 변동 있으면 최소 3번째 시험 | CFIA §5.12. https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies |
| 매체 채널 | 기준 온도계 근처와 시험 용기 근처의 최소 2개 열전대; 원거리 제어 센서는 별도 | CFIA §5.7. https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies |
| heat-chill 냉점 탐색 | 3점/5점 프로브 그림; 정지 대류성 제품의 바닥에서 높이의 20% 위치를 후보로 설명 | FSAI GN20 §6.2.3, 단순 형상에 대한 지침. 실제 위치는 시험 대상. https://www.fsai.ie/getmedia/68870b71-bd82-4303-90f2-c62b0e9b5afe/10144_fsai-guidance-note-20-accessible.pdf?ext=.pdf |
| 온도 계측의 불확실성 비 | 4:1 예시, 공정 허용폭 ±2 K이면 계측의 총 불확실성 ±0.5 K | FSAI GN20 §3.8.1의 예시이며 모든 공정의 고정 판정 기준 아님. https://www.fsai.ie/getmedia/68870b71-bd82-4303-90f2-c62b0e9b5afe/10144_fsai-guidance-note-20-accessible.pdf?ext=.pdf |
| HD 벤더 시험 | 바스켓마다 5개 이상 HIU, 동시 최대 128개 유/무선 계측 채널 | JBT PTC 백서 p.6, 해당 서비스의 설명/능력. https://www.jbtc.com/foodtech/wp-content/uploads/sites/2/2021/09/White-Paper-PTC.pdf |

[제안] 시험 채널 수는 데이터의 메타정보로 보존한다. 예를 들어 측정 10개는 통계적 최악조건을 보장하지 않는다. 모든 반복이 동일한 오차를 가질 수 있고 희소 공간 계측은 전체 제품의 최저값을 발견하지 못할 수 있다. 모델의 공간 셀 수를 프로브 수와 일치시키라는 의미도 아니다.

### 2.3 초기온도, 적재, 센서 자체의 영향

FDA LACF 검사 가이드 11은 초기온도를 처리 시작 시 가장 차가운 용기의 내용물 평균온도로 정의하는 미국 규정의 개념과 frozen ingredient가 있는 경우의 측정 주의를 설명한다. 이는 제품 내부 순간 최저온도와 다른 값이다. 출처: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-11-0

[제안] IT_cfr [°C], T_initial_field(x) [°C], T_min_initial [°C]를 다른 필드로 관리한다. 초기온도계가 평균온도를 보고하는 경우 이를 냉점의 직접 계측이라고 표시하지 않는다.

CFIA HP §4–6의 실무 항목을 TAKT의 자산·제품·시험 데이터 구조로 번역하면 다음과 같다. 출처: https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies

| 자산/데이터 묶음 | 최소 필드(설계 제안) | 측정 단위/구분 |
|---|---|---|
| 설비 구성 | vessel_id, 배관/밸브 ID, 온도 제어센서·기준센서 좌표, 매체, 회전/정지, 적재 방향 | m, rpm, enum |
| 열원 공급 | 실제 공급 압력/유량, 주변 설비 동시 사용, 스팀/온수 공급·환수 | Pa(abs/gauge 표시), kg/s, °C |
| 용기/충전 | package_id, 내부 치수, 실제 두께, 총질량·고형물 충전량·순질량, 잔류 가스, headspace | m, kg, m³, Pa |
| 제품 | formulation_revision, 고액비, 성분 크기·군집, 점도/측정 온도와 전단률, pH, 수분활성 | 질량분율, m, Pa·s, K, s⁻¹, 무차원 |
| 시험 센서 | probe_id, 유형, 센서 팁 좌표, 설치 방법, 교정 ID, 계측기·연장선·접점, 위치 불확실성 | m, K, s |
| 시험 유효성 | seal_integrity_before_after, sensor_position_verified, clock_verified, missing_data_flag, 실제 적재·운전조건 | enum, 시간·근거 ID |
| 제품별 위해 근거 | target organism/strain, matrix, D_ref, z, 실험 온도범위, 출처, 검출한계 | min, K, CFU/g 또는 CFU/mL |

CFIA §5.5는 삽입부 누설을 확인하고 해당 시험 용기의 데이터 제외 여부를 판단하도록 한다. §5.4는 열전대만 떼어 교정하는 것이 아니라 취득 계통 전체의 오차를 고려한다. 이 규칙은 센서 데이터 품질을 단순히 빈칸 여부만으로 판단해서는 안 된다는 근거다. 출처: https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies

[제안] 시험 전후 총중량 변화율을 보조 지표로 정의한다.

$$
r_m=\frac{m_{\mathrm{after}}-m_{\mathrm{before}}}{m_{\mathrm{before}}}.
$$

m [kg]은 내용물을 포함한 동일 시험 용기의 총질량, r_m은 무차원(×100% 시 백분율)이다. 허용 변화율은 제품·포장 및 계측 불확실성에 맞게 설정해야 하며 보편적 임계값은 not found. 씰 상태 및 프로브 이동의 독립 증거 없이 r_m만으로 누설 없음이라 선언하지 않는다.

## 3. 실무 모델: 기존 모델에 필요한 계산 계약

### 3.1 공장 유틸리티와 제품 온도의 연결

[제안] 공통 엔진의 열·유량 네트워크를 재사용하고 설비 온도와 제품 온도를 분리한다. 두 가지 검증 모드를 분리하는 것이 핵심이다.

- boundary replay: TD/HD에서 실측한 구역별 경계온도와 확인된 매체 상태를 입력으로 주고 HP 온도를 예측한다.
- utility-to-product: 공급 유량·엔탈피, 냉각수, 밸브 상태, 설비 열용량 및 적재 조건만으로 경계온도와 HP 온도를 모두 예측한다.

실측 경계온도를 입력으로 사용한 첫 모드의 성공은 두 번째 모드의 검증이 아니다. CFIA TD 지침 §3은 증기 공급의 공장 동시 부하와 헤더 압력, 배관·밸브 및 적재 구조를 조사하도록 설명한다. 이 자료를 공통 유틸리티 엔진과 연결할 근거로 삼는다. 출처: https://inspection.canada.ca/en/food-safety-industry/packing-food/temperature-distribution-test?wbdisable=false

최소 에너지 수지(공학적 보존식, TAKT 제안):

$$
C_{r,b}\frac{dT_{r,b}}{dt_s}=
P_b + \sum_a G_{ab}(T_{r,a}-T_{r,b})
-\sum_{i\in b}G_{bi}(T_{r,b}-T_i)-Q_{\mathrm{loss},b}.
$$

$$
P_b=\dot m_s(h_{s,\mathrm{in}}-h_{s,\mathrm{out}})+\dot m_w(h_{w,\mathrm{in}}-h_{w,\mathrm{out}})+P_{\mathrm{el},b}.
$$

t_s는 s, b는 설비 공간 구역, a는 연결된 구역, i는 용기나 제품 표면 셀. C_r,b [J/K]는 구역 유효 열용량, G [W/K]는 컨덕턴스, P와 Q_loss [W]는 순 에너지 유입·손실. m_dot [kg/s], h [J/kg]는 유량과 비엔탈피. 냉각 항은 실제 엔탈피 변화에 따라 음수가 될 수 있다. 동일 증기 에너지를 온수 엔탈피와 이중계상하지 않는다. 계측된 P_el을 쓰면 열원 효율/손실은 별도 식별한다.

설비 모델의 보조 지표는 에너지 잔차:

$$
r_E=\Delta U-\int_{t_0}^{t_1} (P_{\mathrm{net}}-Q_{\mathrm{loss}})dt_s.
$$

r_E [J], ΔU [J]는 선언한 전체 제어체적의 저장 에너지 변화, P_net [W]는 동일 경계를 지나는 순 에너지 유입. 필요하면 냉각·배기·질량 교환을 포함하고, 상대 잔차의 분모는 $\int |P_{\mathrm{net}}|dt_s$ [J]로 명시한다. 분모가 0이면 상대 잔차를 미정의로 둔다. 이는 안전 시험이 아니라 물리 보존 점검이다.

실제 열전달계수와 설비 열손실에 대해 전 산업에 통용되는 수치: not found. 표준이 해당 계수를 인증해 주는 것이 아니다. 개별 TD/HD 실측으로 구역별 h 또는 G를 식별해야 한다.

### 3.2 제품 상태 방정식과 경험식: 현장에서 쓰는 방법과 엔진의 역할

[확립/제안] 기존 webgpt.md의 전도/대류 모델을 중복 개발하지 않고 동일한 인터페이스에 실무 HP 곡선 기반 모델을 추가한다.

$$
\rho c_p\left(\partial_{t_s}T+\mathbf v\cdot\nabla T\right)
=\nabla\cdot(k\nabla T)+q'''.
$$

$$
-k\nabla T\cdot\mathbf n=h_c(T_{\mathrm{surf}}-T_{r,b}).
$$

T [°C 또는 K], 위치 x [m], ρ [kg/m³], c_p [J/(kg·K)], k [W/(m·K)], v [m/s], q''' [W/m³], h_c [W/(m²·K)], n은 외향 단위법선. 고형물이 움직이지 않으면 v=0. 용기 벽과 접촉 저항은 별도 열전달 저항/열용량으로 연결한다. 밀도와 물성이 크게 변화하거나 상변화·다상 이동이 지배적이면 이 단순 형태 대신 엔탈피·질량수지 및 필요한 유동 모델을 사용한다. 근거가 되는 실측 기반 설비 열경계의 중요성: Varga & Oliveira, 2000, Journal of Food Engineering 44(4), 191–198, https://doi.org/10.1016/S0260-8774(00)00023-6 ; 기존 모델 정리: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X046/webgpt.md

[관행] USDA FSIS 2021 교육자료 Module 6은 일반/그래프법과 Ball의 경험적 공식법을 소개한다. C.O. Ball (1923), National Research Council의 작업에서 유래한 방법이다. 이 시각에서 중요한 것은 경험식이 특정 열침투 자료를 요약한다는 점과 원자료를 함께 유지하는 것이다. 출처: https://fsistraining.fsis.usda.gov/pluginfile.php/18440/mod_resource/content/1/TPSP%20Student%20Guide%20Edits12092021.pdf ; CFIA HP 열침투곡선 정의: https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies

일정한 경계온도 T_r에서 반로그 직선 가열 부분의 지표:

$$
u(t)=\frac{T_r-T_p(t)}{T_r-T_{p,0}},\qquad
\log_{10}u(t)=a-\frac{t}{f_h},\qquad j_h=10^a.
$$

t, f_h [min], T_p [°C]는 지정 위치 제품 온도, T_p,0는 초기온도, u, j_h 무차원. f_h는 직선 구간에서 온도차의 한 자릿수 감소에 걸리는 시간. j_h는 동일 시간 원점에서 외삽한 지연계수다. 시간 원점(steam-on, come-up 종료, 관례상 보정 원점 등)이 다른 문헌의 j_h를 바로 비교하지 않는다. 냉각은 별도 경계온도를 사용해 f_c, j_c를 식별한다.

해당 조건의 단일 지수 구간에 한해서

$$
\frac{dT_p}{dt_s}=\frac{T_{r,b}-T_p}{\tau_h},
\qquad \tau_h=60 f_h/\ln(10)\ \mathrm{s}.
$$

이를 상이한 매체·용기·교반 조건으로 외삽하면 열전달 메커니즘이 그대로라는 추가 가정이 필요하다. 이 식은 Ball 공정시간 계산 전체의 구현이 아니다. 일반법과 경험식의 계산된 F 차이를 동일 실측 이력으로 점검하고, 경험식으로 얻은 계수를 독립 열전도율로 기록하지 않는다.

특히 Codex CXC 23-1979 §7.5.2.4–7은 실제 레토르트 확인, 단순 가열곡선에 대한 제한된 재계산 가능성, 큰 용기 변경 시 추가 시험, broken heating에서 추가 HP 또는 관할 기관이 수용하는 방법을 구분한다. 이 문서에 근거해 모델의 범위 이탈 정책을 다음과 같이 만든다. https://www.fao.org/fao-who-codexalimentarius/sh-proxy/pl/?lnk=1&url=https%253A%252F%252Fworkspace.fao.org%252Fsites%252Fcodex%252FStandards%252FCXC%2B23-1979%252FCXC_023e.pdf

| 관측 상태 | TAKT의 계산 허용범위(제안) |
|---|---|
| 안정된 단순 곡선, 동일 적용조건 | f_h/j_h 기반 비교 모델을 실행, 독립 오차 표시 |
| 가열곡선 기울기 변화, 제품 호화·응고 | 고정 f_h 외삽 금지; 시간·상태 의존 모델과 새 시험 요구 |
| 용기 치수/두께 또는 적재/교반 변경 | 모델 범위 비교; 영향이 입증되지 않으면 OUT_OF_DOMAIN |
| 실험 설비에서만 관측 | LAB_TEST_ONLY; 생산 설비에 대한 검증 상태와 분리 |
| HP 신뢰성이 낮음 | 대체 실측법/전문가 판단 필요; 추정치를 승인 근거로 승격 금지 |

### 3.3 냉점 이동을 나타내는 세 계산량과 센서 관측량

[제안/수학] 동일한 대상 미생물의 일정 z>0, 동일 기준온도와 균질한 기질을 가정한다. 위치 x에 따른 실제 제품 온도 T(x,t), 물질 경로 p(t)에 대해:

$$
T_{\min}(t)=\min_{\mathbf x\in\Omega} T(\mathbf x,t),
$$

$$
F_{\min,\mathrm{path}}=\inf_{p\in\mathcal P}\int_0^{t_f}10^{(T(p(t),t)-T_{\mathrm{ref}})/z}dt,
$$

$$
F_{\mathrm{envelope}}=\int_0^{t_f}10^{(T_{\min}(t)-T_{\mathrm{ref}})/z}dt
\le F_{\min,\mathrm{path}}.
$$

t, t_f [min], Ω는 제품 전체 공간, P는 가능한 물리적 물질 경로. 고형물은 고정 위치가 경로다. 유동 혼합 제품은 이류하는 물질의 F를 보존하거나 추적한다. 최저 온도 위치를 시간마다 이어 붙인 것은 실제 입자의 경로가 아니다.

센서 j가 일부 위치만 측정한다면, 위치·센서 오차가 없다는 이상화에서도 $\min_j T(\mathbf x_j,t)\ge T_{\min}(t)$이다. 따라서 희소 측정값의 최솟값을 위 식에 넣어 전체 제품 F 하한이라고 선언하면 방향이 잘못된다. 기질이나 z,D가 공간·시간에 따라 다르면 온도 대신 국소 사멸률을 경로별로 적분한다. 위 관계는 기존 X046 원문에서 정리한 수학적 도출로, 현장에서 냉점을 실험으로 찾아야 한다는 CFIA와 FSAI의 지침과 연결된다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X046/webgpt.md ; https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies ; https://www.fsai.ie/getmedia/68870b71-bd82-4303-90f2-c62b0e9b5afe/10144_fsai-guidance-note-20-accessible.pdf?ext=.pdf

### 3.4 사멸량: D, z, F, log 감소의 정의와 수치 적산

[확립/조건부] 로그선형 생존·온도 저항 관계에서:

$$
\log_{10}(N/N_0)=-t/D(T),\qquad D(T)=D_{\mathrm{ref}}10^{(T_{\mathrm{ref}}-T)/z},
$$

$$
\ell(T)=10^{(T-T_{\mathrm{ref}})/z},\quad
F_{T_{\mathrm{ref}},z}=\int_0^{t_f}\ell(T_p(t))dt,\quad
L=\log_{10}(N_0/N_f)=F_{T_{\mathrm{ref}},z}/D_{\mathrm{ref}}.
$$

D, D_ref, F [min], z [K 또는 °C 온도차], T_p 및 T_ref [°C], ℓ은 기준온도 대비 무차원 상대 치사율, L은 log10 감소량(무차원). N/N_0는 동일한 생존 계수 기준(CFU/g, CFU/mL 등)의 비이며 검출한계 아래를 정확한 0으로 가정하지 않는다. F_0는 관례상 기준온도 250°F(약 121.1°C), z=18°F 온도차(10 K)의 등가 시간이지 모든 미생물의 동일한 log 감소나 모든 식품의 목표값이 아니다. 근거: FDA ITG No.7 (1972-01-09), https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f ; IFT/FDA (2000), Journal of Food Science 65, Supplement s8, https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf

[제안] 시간 샘플이 초로 주어지는 경우 일반 적산법의 수치 버전을 다음처럼 구현한다.

$$
\Delta F_n=\frac{t_{s,n+1}-t_{s,n}}{60}
\frac{\ell(T_n)+\ell(T_{n+1})}{2}.
$$

같은 스텝의 시간과 온도가 선형이라는 가정을 할 경우 정확 적분의 비교식:

$$
x=\ln(10)(T_{n+1}-T_n)/z,\qquad
\Delta F_n=\frac{\Delta t_s}{60}\ell(T_n)\frac{\exp(x)-1}{x}.
$$

x=0이면 마지막 비는 1. 분모의 60은 s/min 변환이다. 두 식의 차이, 센서 시간 간격을 줄인 경우의 적산 차이를 수학/수치 검증에 사용한다. 센서 이력이 선형이라고 단정할 수 없으므로 두 번째 식도 실제 미관측 구간의 F를 증명하지 않는다. 레토르트의 운전자 cook 시간과 치사량 적산 구간을 분리하고 적산 시작/종료 및 냉각 구간 포함 여부를 기록한다.

[조건부] FDA IFT 자료는 1차 모델의 유용성과 비선형 생존 양상을 다루고 있다. 원자료가 shoulder/tail이나 상태에 따라 달라지는 내열성을 보이면 동일 D/z 적산을 고집하지 않는다. 해당 기질에서 동적 사멸식이 독립 검증되지 않으면 log 감소를 unknown으로 유지한다. https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf

## 4. 실제 산업 수치와 적용범위 — 무엇을 기본값으로 삼지 말아야 하는가

### 4.1 산업 규모/파일럿 사례의 열침투 및 열전달

아래는 실제 산업용/파일럿 장비에서 얻은 측정 또는 계산 결과를 실무적인 검증 사례로 선별한 것이다. 학술 이론을 추가 조사하는 목적이 아니라, 포장 변경, 적재 위치, 냉각 및 열전달 경계의 중요성을 입증하는 산업 현장 사례로 사용한다.

| 자료(저자/연도/venue) | 제품·설비 및 숫자 | 사용 범위 |
|---|---|---|
| Raits, Pinte, Kirse-Ozolina, Muizniece-Brasava (2021), Rural Sustainability Research 46(341), 90–96 | 상업 제품, steam-air 레토르트, 유리병과 파우치, 무선 열전대. 설비 온도 균일성 ±0.5 K에 도달한 come-up 시간 28 min vs 24 min. 연구에서 동일한 평가 목표로 계산한 유지시간 67 min vs 62 min, 전체 차이 9 min. | 포장/적재별 시간 응답이 다름. 연구의 계산 목표를 공장 레시피로 이식 금지; 용기 내부 냉점의 전체 원시 데이터는 확보 못함. https://reference-global.com/article/10.2478/plua-2021-0020 ; https://doi.org/10.2478/plua-2021-0020 |
| 김주흥·윤원병 (2016), 산업식품공학 20(3), 240–246 | 산업 규모 레토르트, 5 kg 파우치의 13×13×13 mm 감자 큐브. 분당 1회 온도 취득. 대차 C-1~4의 설정온도 도달시간 각각 23, 22, 22, 21 min. | 위치별 TD/HP 및 냉각 편차를 별도 시험하는 국내 사례. 이 값은 해당 장비의 관측치다. https://www.foodengprog.org/archive/view_article?pid=fep-20-3-240 ; https://doi.org/10.13050/foodengprog.2016.20.3.240 |
| Varga & Oliveira (2000), Journal of Food Engineering 44(4), 191–198 | 파일럿 증기 레토르트. 외부 열전달계수의 초기 약 4–5 min 급변을 보고. 민감도 분석상 가열 h=150–260 W/(m²·K) 범위에서 치사량에 특히 영향. | 민감도 분석의 범위로만 사용. 임의 용기의 독립 물성 범위가 아니며 측정·역추정 방법에 의존. https://ciencia.ucp.pt/en/publications/determination-of-the-heat-transfer-coefficient-between-bulk-mediu/ ; https://doi.org/10.1016/S0260-8774(00)00023-6 |

한국 산업 레토르트 연구의 Fig. 2–5는 특히 유용하다. C-1과 C-4에서 설비 온도 이력으로 계산한 같은 F 지표에 도달하는 시간에 차이가 있었고, 냉각 때 C-2의 치사량 지표 추가분이 1.5 min으로 보고되었다. Fig. 5는 C-2/C-4 제품 온도 곡선을 다룬다. 실제 제품에서 측정한 온도와 설비 매체에서 계산한 F를 같은 정답으로 사용하면 안 된다. 출처: https://www.foodengprog.org/archive/view_article?pid=fep-20-3-240

[제안] 이들 사례의 시간은 여러 현장 조건이 결합된 결과이지 f_h의 직접 측정 범위가 아니다. f_h/j_h, f_c/j_c를 실무의 여러 제품군에서 동일한 시간 원점과 동일 시험 방법으로 비교할 수 있는 공개 벤더 카탈로그 또는 산업 데이터베이스: not found. 상업용 제품별 독립 k, ρ, c_p, 온도·전단 의존 점도, 벽/표면 h의 완전한 계수 묶음 및 공분산: not found. 산업 자료의 한 가지 숫자를 기본 열물성으로 하드코딩하지 않는다.

### 4.2 사멸 계수의 실제 범위와 분류

FDA의 1972 ITG, FDA 위탁 IFT 보고서 및 아일랜드의 2021 지침을 같은 관점에서 대조하였다. 아래 값은 문헌에서 보고된 범위/지침의 예시이며 생산용 상수나 적용 목표가 아니다.

| 구분 | 값 및 조건 | 해석과 출처 |
|---|---|---|
| FDA ITG 1972 포자 열저항 설명 | 전형적 z=16–20°F 온도차, 약 8.9–11.1 K | 역사적 기술 설명; 포자 전체의 보증 범위가 아님. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f |
| IFT/FDA 2000의 열처리 문헌 편집 | 영양세포 z의 일반적 보고 범위 4–7.7 K, 우유 초콜릿 내 Salmonella의 예외적인 z 17.7–18.9 K | 기질에 따른 큰 차이. 원실험 조건이 다른 값을 하나의 분포로 통합 금지. https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf |
| IFT/FDA 2000, Table 1A 및 해설 | cured ground beef의 Listeria monocytogenes D_60°C=16.7 min 보고. 우유의 L. monocytogenes z=5.56 K는 제한된 출판 데이터에서의 추정. | 서로 다른 기질과 추정/보고값을 구별한다. 해당 제품에 대한 직접 실측치 아님. https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf |
| FSAI GN20 2021, §3.8 | heat-chill의 L. monocytogenes 등가 계산 예시 z=7.5 K | 정부의 해당 식품군 지침용 값으로서 제품별 원실험의 D/z가 아님. https://www.fsai.ie/getmedia/68870b71-bd82-4303-90f2-c62b0e9b5afe/10144_fsai-guidance-note-20-accessible.pdf?ext=.pdf |
| FSAI GN20 2021, §3.9 (ACMSF 2020 인용) | 저온성 비단백분해 C. botulinum Type B의 90°C 미만 등가 계산에 ACMSF z=6.7–7.7 K 범위를 보고; FSAI는 90°C 아래/이상 각각 7 K/10 K의 구간별 값을 설명 | 특정 위해·냉장 유통 맥락의 실무 지침; 하나의 상수 z로 모든 구간과 식품을 표현할 수 없음을 보여 준다. https://www.fsai.ie/getmedia/68870b71-bd82-4303-90f2-c62b0e9b5afe/10144_fsai-guidance-note-20-accessible.pdf?ext=.pdf |

동일 보고서에서도 미생물의 종·균주, 기질, 측정온도, 내재·외재 특성이 다르다. FSAI GN20 §3.8–3.9는 열처리 중 겔화·응고나 수화에 따라 열전달과 사멸 모형이 달라질 수 있음을 설명한다. 따라서 전 처리에서 동일 D_ref 및 z의 불변성을 전제할 수 없다. 출처: https://www.fsai.ie/getmedia/68870b71-bd82-4303-90f2-c62b0e9b5afe/10144_fsai-guidance-note-20-accessible.pdf?ext=.pdf

[제안] 계수 테이블에는 value_type(measured/fitted/literature_compilation/guidance_assumption), test_matrix, organism_strain, T_ref, valid_T_range, pH, aw, 이전 공정 및 회복 계수, 분석 방법, 불확실성, 출처 버전을 요구한다. 특정 제품에 대해 계수의 독립 실험 조건·공분산까지 완비한 공개 산업 데이터를 확보하지 못했다(not found). 온도와 기질 등 조건이 누락된 기존 숫자는 교육용 참고자료에 남기고 실제 예측 모드에서는 사용 불가로 표시한다.

FSAI의 두 구간 z 사례는 일반적인 일정 z 모델이 아닌 rate model version을 필요로 한다. 연속 기준점에서 같은 D_ref에 연결할 수 있는 구간별 모델이라면

$$
\ell(T)=10^{(T-T_*)/z(T)},\qquad
L=\int_{0}^{t_f}\ell(T_p(t))/D_*\,dt
$$

로 표시할 수 있다. 여기서 T_*는 구간 접합 기준온도, D_*는 그 온도에서의 동일 기준 계수, z(T)는 문서로 정의된 구간별 값이다. 위 식은 접합점이 동일 기준일 경우의 공학적 표현일 뿐이며 FSAI 지침의 실제 공정 조건을 제공하는 기능으로 쓰지 않는다. 일반적인 연속 가변 z에서는 해당 모델의 D(T) 정의를 직접 사용한다.

### 4.3 공장 운전의 적용범위 이탈: 열·위해·문서 세 축

| 변경 또는 이상 | 열전달에 관련된 상태 | 엔진 대응(제안) | 근거 |
|---|---|---|---|
| 증기/온수 분배 변경, 최대 부하 | 구역별 경계의 변화 | TD/HD evidence 버전 불일치 표시 | https://inspection.canada.ca/en/food-safety-industry/packing-food/temperature-distribution-test?wbdisable=false |
| 충전량, 용기 두께, 적재 형상 변경 | 경계 면적/제품 내부 전달 변화 | 기존 HP 근거의 재사용 조건 점검 | https://www.fao.org/fao-who-codexalimentarius/sh-proxy/pl/?lnk=1&url=https%253A%252F%252Fworkspace.fao.org%252Fsites%252Fcodex%252FStandards%252FCXC%2B23-1979%252FCXC_023e.pdf |
| 점도 변화, 입자 군집, 호화 | 가열 모드 및 냉점 후보 이동 | 다구역/유동 모델 새 시험, 외삽 차단 | https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies |
| pH, 수분활성, 성분, 보관조건 변경 | 위해 분석·사멸/생존 조건 변경 | thermal evidence와 microbial evidence 별도 무효화 | https://www.fao.org/input/download/standards/11022/CXG_069e.pdf |
| 밸브 고장, 계측 누락, 불명확한 이탈 | 실제 경계와 기록 신뢰성 상실 | HOLD_EXTERNAL_REVIEW; 과거 데이터를 역추정해 자동 해제 금지 | https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-13 ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-14 |

## 5. 벤더가 실제로 제공하는 것과 제공하지 않는 것

| 업체/기관·자료 | 확인한 제품·서비스 사양/관행 | 우리 도구에 필요한 차이 |
|---|---|---|
| Mesa Labs DataTrace MPIII Thermowell (공식 제품 페이지 및 2016-05-04 개정 브로셔) | -20~140°C, 온도 정확도 ±0.1 K, 최대 10 bar, 16,000개 시간/온도 관측, 1 s~18 h 프로그램 가능 기록 간격, 시계 정확도 26 s/24 h. | 정확도 사양은 총 측정 불확실성이 아님. 데이터의 취득 시각·실제 도착 시각, 교정 ID 및 응답 지연을 모델링. https://mesalabs.com/products/data-loggers/thermowell-data-logger ; https://mesalabs.com/hubfs/datamind/public/Thermowell-Brochure04MAY2016.pdf |
| Ellab ValSuite Pro (2013-11-26 출력된 공개 sample) | 제품 내부 센서 부착 도구와 시료 형상을 기재. 알루미늄 용기 50×102 mm, 측면 고정 냉점 위치 51 mm라고 기록한 대나무순 레드커리 샘플; 16채널 모듈 시스템 정확도 ±0.1°C 기재. | 보고서 스키마 참고. 시료 냉점 위치를 다른 제품에 이전하지 않음. 문서에 SAMPLE 표시; 원시자료·실험 완전성 확인 못함. https://www.ellab.com/wp-content/uploads/2020/08/retort-sterilization-comment-sample.pdf |
| JBT Process Technology Center, Is your thermal process fully validated? (공개 백서, 정확한 발행연도 not found) | 시험과 검증 보고서, NumeriCAL 기반 이탈 분석, 공정 신고 참고문서 및 제품·용기·설비 조합별 개발 지원을 서비스로 설명. | 모델 계산 결과뿐 아니라 근거 문서 및 책임자·범위의 연결이 제품 요구사항. 광고상 지위·능력을 법적 승인으로 해석하지 않음. https://www.jbtc.com/foodtech/wp-content/uploads/sites/2/2021/09/White-Paper-PTC.pdf |
| Allpax Thermal Processing Services (발행연도 not found) | 사내 또는 외부 thermal process authority와 함께 고객 레토르트의 적용을 지원하는 서비스를 제시. | 장비를 공급한 사실 자체가 개별 제품 공정 검증을 마친 것은 아님. https://www.allpax.com/parts-and-service/thermal-processing/ |
| Campden BRI Heat penetration / thermal process validation (발행연도 not found) | 최악조건 HP 측정, 실제 온도 자료를 이용한 what-if 분석, 필요한 경우 효소 기반 time-temperature integrator(TTI) 서비스를 소개. | 센서 설치가 곤란한 제품의 대체 계측 근거 후보. 효소 TTI 반응계수와 특정 제품·미생물에 대한 동등성 검증 자료: not found. https://www.campdenbri.co.uk/services/heat-penetration.php ; https://www.campdenbri.co.uk/services/thermal-process-validation.php |

벤더 수치로부터 실제 공장에 곧바로 적용할 프로브 응답시정수, 전체 불확실성, 공간 냉점 발견 확률 또는 소프트웨어 F 예측 정확도를 얻을 수 있는가? not found. 벤더는 데이터 취득/분석·시험 서비스의 도구를 제공한다. 독립적 정확도 보고 없이 광고 표현을 모델 검증 결과로 기록하지 않는다.

### 5.1 결정 시점에 사용할 수 있는 계측 자료

[제안] 무선 logger라는 말은 현재 제어 시점에 데이터가 도착했다는 뜻으로 쓰지 않는다. 별도 저장 후 회수 방식과 실시간 전송 방식을 구별하고, 다음 시점 집합을 통해 미래 정보 누출을 막는다.

$$
\mathcal I(t)=\{(y_j(t_m),t_m,t_a,q_j): t_m\le t,\ t_a\le t\}.
$$

t_m은 실제 측정 시각, t_a는 제어기/시뮬레이터에 도착한 시각, q_j는 품질 플래그, y_j [°C]는 계측값. 오프라인 HP 결과는 사후 테스트 정답으로 쓸 수 있어도 온라인 제어 입력에 자동 삽입해서는 안 된다. 제품 스펙상 메모리와 시간/온도 기록이 지원되는 사례: https://mesalabs.com/products/data-loggers/thermowell-data-logger

센서의 단순 응답 모델(제안):

$$
\tau_j\,\frac{dy_j^*}{dt_s}+y_j^*=T(\mathbf x_j,t_s),\qquad y_j=y_j^*+b_j+\epsilon_j.
$$

τ_j [s], b_j·ε_j [K], x_j [m]. 1차 계측기라는 가정에서 step 응답의 90% 도달시간 t_90=τ_j ln(10). Mesa 브로셔는 25°C에서 140.0±0.1°C로 변화를 주는 T90 시험 조건을 설명한다. 이를 실제 점성 식품에 삽입된 전체 응답의 독립 검증값으로 쓰지 않는다. 이번 조사에서 완전한 T90 숫자 표의 시각 확인은 not found. https://mesalabs.com/hubfs/datamind/public/Thermowell-Brochure04MAY2016.pdf

### 5.2 계측 사양과 시간 동기에서 생기는 불확실성

같은 z와 시간 이력에서 온도 편향이 b만큼 일정하면

$$
\frac{F_{\mathrm{biased}}}{F_{\mathrm{unbiased}}}=10^{b/z}.
$$

예를 들어 z=10 K라는 가상의 계산 시험에서 b=0.1 K이면 약 1.0233배, b=0.5 K이면 약 1.1220배이다. 이는 벤더의 인증 정확도가 아니라 지수함수로부터 계산한 민감도 예시다. 시간 오차, 공간오차, 교정 편향 및 반응지연은 별도다. 수식 근거: FDA ITG D/z/F, https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f

TUR의 단순 표기(제안): $R_{\mathrm{TUR}}=A_{\mathrm{process}}/U_{\mathrm{measurement}}$. A_process [K]는 명시된 공정 허용폭의 반폭, U_measurement [K]는 동일한 범위 정의의 측정 불확실성 반폭. FSAI 예시의 2/0.5=4는 원리를 보여 주는 것일 뿐, 벤더 ±0.1 K 숫자 하나만 분모로 사용해 공정의 TUR을 계산해서는 안 된다. 출처: https://www.fsai.ie/getmedia/68870b71-bd82-4303-90f2-c62b0e9b5afe/10144_fsai-guidance-note-20-accessible.pdf?ext=.pdf

## 6. FDA 공개 기술문서 검증 및 독립 온도이력 확보 후보

### 6.1 요청된 두 시드 및 추가 FDA 지침

| 원문 | 이번 확인 내용과 한계 |
|---|---|
| FDA ITG No.7, Sterilizing Symbols (D,z,F), 1972-01-09: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f | 원래 주소의 HTML 본문 확인. D/z/F 역사적 정의와 제품의 열침투 결합이 핵심이다. |
| IFT, Kinetics of Microbial Inactivation for Alternative Food Processing Technologies, FDA 위탁보고서(2000-03-29 제출, 2000-06-02 개정; Journal of Food Science 65, Supplement s8, 2000-11): https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf | 기존 보고서와 달리 이번에는 요청 원래 URL에서 PDF 텍스트를 직접 열 수 있었음. 표 1A 설명과 계수 식을 확인. 페이지 스크린샷은 cache miss로 실패하여 PDF 원표의 시각 확인은 제한됨. |
| FDA Guide to Inspections of Low Acid Canned Food 22: https://www.fda.gov/guide-inspections-low-acid-canned-food-22 | 공정의 열침투 및 대상 미생물 내열성, 제품/설비 변수에 대한 기본 기술 가이드. 기존 보고서 출처이므로 반복 설명 생략. |
| FDA Guide to Inspections of Low Acid Canned Food 13: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-13 | 공정 이탈 평가 사례; 장비 고장 등 실제 원인이 불명확할 때 단순 시뮬레이션이 신뢰하기 어려울 수 있음을 설명. 기존 보고서의 규제 설명에 대한 실무 추가 근거. |
| FDA Guide to Inspections of Low Acid Canned Food 14: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-14 | 불완전한 계측 기록과 중요 인자 누락 시 평가 가정의 위험. |
| FDA Fish and Fishery Products Hazards and Controls (June 2022 edition), Chapter 16 및 Appendix 4: https://www.fda.gov/food/seafood-guidance-documents-regulatory-information/fish-and-fishery-products-hazards-and-controls | 수산식품 HACCP 공정 검증 안내. 이 안내는 자체적으로 모든 공장에 법적 구속력을 갖는 범용 레시피가 아님. 공개 Heat Process Validation 교육자료도 확인: https://www.fda.gov/media/100346/download (검색 인덱스의 본문 확인; 별도 PDF 전체 원표는 not found). |

### 6.2 공개 자료의 품질 순서와 활용 계약

| ID / 자료 | 접근 가능한 증거 | 가능한 시험 | 미확인/제한 |
|---|---|---|---|
| P01 김주흥·윤원병(2016), 산업식품공학 20(3), 240–246. https://www.foodengprog.org/archive/view_article?pid=fep-20-3-240 | 본문, Fig. 2(설비 이력), 3–4(F 계산), 5(제품 열침투), 표, 그림 다운로드 링크. 산업 규모 4개 대차와 감자 파우치. | TD와 HP 분리, 가열/냉각 구간별 위치 편차, 경계 replay 검증 후보 | 원시 CSV 및 각 제품 채널에 정확히 대응하는 국소 매체 이력: not found. Fig.5는 외부 경계로 C-2/C-4 기기 온도 평균을 표기했으므로 완전한 국소 경계 실측으로 간주 금지. |
| P02 Raits 등(2021), Rural Sustainability Research 46(341), 90–96. https://reference-global.com/article/10.2478/plua-2021-0020 | 출판사 공개 초록, 제품·포장과 TD/HP 시간 요약. | 상업 장비의 포장 변화 응답 차이 확인 및 문서 분류 | 전체 PDF download 접근 실패; 개별 원시 온도 이력·균주 측정값 not found. 요약치만으로 시간 이력 검증 불가. |
| P03 NIFTEM / 인도 Ministry of Food Processing Industries, PMFME 교육자료 Processing of Ready to Eat Products, p.13 (정확한 발행연도 not found; 2022 URL). https://niftem.ac.in/newsite/pmfme/wp-content/uploads/2022/07/rteprocessing.pdf | 실제 PDF 13쪽 그래프 스크린샷 확인. 레토르트 매체, 여러 파우치 프로브, 누적 치사량 곡선이 같은 시간축에 표시. | 축/시간·채널 분리 및 그래프 디지타이즈 도구의 smoke test | 시료 기질, 채널 위치, 교정, 원시 CSV 및 그림의 실험 계보 not found. 교육용 그림이지 독립적인 공정 검증자료가 아니다. |
| P04 Ellab sample report, 2013 출력. https://www.ellab.com/wp-content/uploads/2020/08/retort-sterilization-comment-sample.pdf | 시험 제목, 계측 모듈, 프로브 고정구, 제품·용기 메타데이터 | 시험보고서 import·데이터 계약의 샘플 | 스크린샷 cache miss; 완전 이력 not found. |
| P05 Campden BRI thermal process validation. https://www.campdenbri.co.uk/services/thermal-process-validation.php | 실제 시험·검증 서비스의 방법과 범위 | 대체 계측의 연구 요구사항 및 평가자 역할 모델링 | 유료 시험의 고객 원시자료, TTI 원시 시간 이력·오차 not found. |
| P06 Varga & Oliveira (2000), J Food Eng 44(4), 191–198. https://doi.org/10.1016/S0260-8774(00)00023-6 ; https://repositorio.ucp.pt/bitstreams/a43ef258-d512-476f-b175-d869fd52852e/download | 공개 논문 PDF 검색 본문 및 기관 초록에 나타난 파일럿 경계 열전달 분석 | 경계계수 시간변화 및 감도 시험의 후보 자료 | 원시 온도/계수 이력의 독립 다운로드 자료 not found; 이번 조사에서 전문 그림 디지타이즈를 하지 않음. |

[제안] P01을 이번 시각의 1순위로 선정하고, P03은 이중 y축 그래프를 읽는 도구의 단위 시험에만 사용한다. P02는 전문 확보 전 요약 시간에 대한 비교 이상으로 승격하지 않는다. 원시 자료를 얻지 못하면 그래프 디지타이즈의 축, 해상도, 시각적 교차, 가려진 구간, 샘플 간격 및 수치화 오차를 반드시 기록한다. 출처의 사용권을 확인한 후 자료를 내부 저장소에 보관한다. 이번 조사에서는 실제 수치화 작업을 수행하지 않았다.

필요한 독립 검증 레코드 예시(스키마 제안):

| 필드 | 예시 형식(실제 실험 수치가 아님) |
|---|---|
| study_id / run_id / equipment_revision | 문자열 및 버전 |
| package_id / product_revision / location_in_vessel | 용기 ID / 제품 배합 버전 / m 좌표 및 대차 ID |
| source_page / figure / curve_id | 그림 번호 및 원문 URL |
| channel_role | boundary / product / reference / controller / observed_F |
| probe_position_and_uncertainty | 제품 내 좌표 및 m 단위 오차 |
| timestamp_measured / timestamp_received | ISO 시간 또는 run-relative seconds |
| temperature / temperature_uncertainty | °C / K |
| digitization_uncertainty | K 및 s |
| initial_conditions / boundary_measured | 입력용 ID |
| holdout_status | calibration / held_out / unusable |
| outcome_kind | measured_temperature / F_computed_from_measured_T / independent_viable_count |

## 7. 실제 공정 이탈 사례에서 얻는 안전 요구사항

FDA 검사 가이드 13은 비슷한 레토르트 온도 저하라도 단순 증기공급 감소와 냉각수/공기 밸브 문제 등 원인이 다르면 같은 계산 기반 교정으로 해결되었다고 볼 수 없음을 설명한다. 가이드 14는 headspace 기록이 빠졌거나 충전량 표본이 성기면 이탈의 가장 불리한 상태를 평가하지 못할 수 있고, 누락된 온도 기록에서 요구 치사량을 충족하는 최저온도를 거꾸로 골라 넣는 평가에 부정적이라고 설명한다. 출처: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-13 ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-14

이 내용은 TAKT의 오류 주입 및 의사결정 평가를 구체화한다.

| 공학 시험 입력(가상) | 올바른 출력 | 금지할 자동 동작 |
|---|---|---|
| 온도 저하 + 원인 확인되지 않음 | 여러 가설, 경계 불확실, 외부 검토 상태 | 증기 부족으로 단정하고 F를 다시 적산하여 자동 정상화 |
| 기준 온도계와 제어계 온도 차이 | 교정 확인과 데이터 품질 경고 | 편리한 높은 측정값을 자동 선택 |
| 중요 충전량/두께/초기온도 누락 | 해당 범위의 증거 부족 | 문헌 평균으로 보충하고 정상 판정 |
| 계측 파일 일부 누락 | 결측 구간과 가능한 불확실성 표시 | 목표 F에 맞추어 온도 역산 |
| 배합/포장/설비 변경 | 이전 예정공정 적용 범위와 변경점 표시 | 시뮬레이션 통과만으로 변경된 예정공정 승인 |
| 종료 후 고장 종료 또는 레버 복구 | 물리 고장 해소 여부만 표시 | 과거 생산분의 안전성 또는 출하 가능성 복구로 전이 |

[제안] AMS의 원인-레버 추천을 식품 모델과 연계할 때, 조절할 수 있는 값과 실제 조절해도 되는 값을 별개의 목록으로 둔다. 안전 관련 중요 인자를 외부 문서에서 제한하고, 시뮬레이터는 what-if의 에너지·품질·예측 오차를 비교한다. 실제 공정 변경 지시나 출하 판정을 자동 생성하지 않는다.

## 8. 독립 냉점 이력 예측 및 과대 치사량 기각 — 공학 판정 계약

Codex CXG 69 §VI는 모델의 특정 식품 적용성 및 불확실성/변동성을 고려할 것을 설명한다. 하지만 온도 RMSE 몇 K 또는 F 몇 %를 넘으면 합격/불합격인지에 관한 보편적 숫자를 정하지 않는다. 출처: https://www.fao.org/input/download/standards/11022/CXG_069e.pdf

다음은 우리 엔진의 사전 등록된 공학 시험 규칙이며 Codex/FDA의 정량 허용오차라고 주장하지 않는다.

### 8.1 시험 분리 및 순서

| 단계 | 보정에서 사용할 데이터 | 독립 시험의 정답 | 시험이 말할 수 있는 것 |
|---|---|---|---|
| V0 수학 및 단위 시험 | 없음 | 해석해·수학 항등식 | 계산 코드 정합성 |
| V1 계측 계통 | 별도 교정 시험 | 다른 비교 계측/시간 기준 | 계측 정확도·동기, 오차 예산 |
| V2 TD/HD | 한정된 설비 시험 | 다른 적재·공급 조건의 봉인된 TD/HD | 구역별 경계 예측 |
| V3 HP | 별도 HP 런, 외부 물성 | 보정에 사용하지 않은 완전한 런/위치의 온도 이력 | 제품 온도 및 냉점 후보 예측 |
| V4 적산 | 기준온도·z는 고정 | V3의 독립 실측 온도로 동일 정의의 F를 재계산 | 온도 모델의 치사량 과대예측 검출 |
| V5 위해 모델 | 독립적인 내열성 및 적용성 근거 | 별개 생물학적 측정 또는 적격 시험기관의 검증 증거 | 사멸량 모델의 제한된 적용성 |
| V6 실제 운전 | 외부 예정공정 및 위해 관리 자료 | 적격 권한자와 관할 절차에 따른 검토 | 시뮬레이터 단독 산출물 아님 |

프로브 포인트를 무작위로 흩어 train/test로 나누지 않고 런, 제품, 포장, 설비 상태 단위로 봉인한다. 같은 센서를 실시간 모델에 동화하고 다시 독립 정답으로 평가하지 않는다. 적재와 냉각 상태의 변동이 시험 계약에 포함되는지 확인한다. 출처가 되는 실무 반복 및 변경 시험 개념: https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies ; https://www.fao.org/input/download/standards/11022/CXG_069e.pdf

### 8.2 오차 지표, 분모와 판정 방향

런 r의 계측 위치 j, 공통 시간 격자 n에서, $e_{rjn}=\hat T_{rjn}-T^{obs}_{rjn}$ [K]. N은 유효한 매칭 쌍의 수다.

$$
RMSE_T=\sqrt{\frac{1}{N}\sum_{rjn} e_{rjn}^2},\qquad
B_T=\frac{1}{N}\sum_{rjn}e_{rjn},\qquad
E_{T,+}=\max(0,\max_{rjn}e_{rjn}).
$$

전체뿐 아니라 런별·센서별·가열/유지/냉각 구간별로 계산한다. N=0이면 미정의. 시간 기록이 불균일하면 시간 가중 지표를 별도 산출하며 분모는 유효 비교 구간 길이로 정의한다.

동일 센서의 봉인 실측 T와 예측 T에 동일 T_ref, z, 적분 구간과 단위로 계산한 F를 비교한다.

$$
d_{rj}=F^{pred}_{rj}-F^{obs}_{rj},\qquad
r_{rj}=\frac{d_{rj}}{F^{obs}_{rj}}\quad(F^{obs}_{rj}>0).
$$

d [min], r 무차원(×100% 백분율). 양의 d는 위험한 치사량 과대추정 방향이다. F_obs는 실측 온도에 기반한 **계산값**이며 생물학적 사멸의 직접 실측이 아니다. 측정 채널의 최솟값 역시 실제 전체 제품의 최소 F라는 증명이 아니다.

### 8.3 측정 불확실성과 과대예측 기각

[제안] 동일 환경의 계측과 비교할 때, 기준온도와 z를 고정한 조건의 온도 예측 오차부터 검증한다. 다음은 NIST TN 1297의 불확실성 개념에 근거한 자체 시험의 계산식이다. https://www.nist.gov/pml/nist-technical-note-1297

$$
u_d^2=u_{\mathrm{pred}}^2+u_{\mathrm{obs}}^2-2\operatorname{Cov}(F^{pred},F^{obs}),\qquad
U_d=k_{\mathrm{cov}}u_d.
$$

u_pred, u_obs, u_d [min]은 표준불확실성, 공분산 [min²], k_cov 무차원 포함인자. 시간 상관·공통 교정편향·디지타이즈·프로브 위치·경계 예측 및 수치 오차를 사전 정의한다. U_d를 검증 결과를 본 후 임의로 부풀리지 않는다. D/z 불확실성은 V5에서 별도 평가하며 V4의 온도모델 비교에서 양쪽에 동일한 값을 사용한다.

$$
\exists (r,j):\ d_{rj}>U_{d,rj}\quad\Longrightarrow\quad
\mathrm{ENGINEERING\_FAIL}.
$$

다중 비교가 있는 경우 포함범위·판정규칙을 사전 정의한다. 어느 하나의 중요 런/위치에서 과대평가가 불확실성을 넘으면 평균값으로 상쇄하지 않는다. 불확실성이 크거나 표본이 지나치게 부족하면 과대평가가 검출되지 않은 것일 뿐이므로 INSUFFICIENT_EVIDENCE. d≤U_d는 안전성 증명이 아니라 지정 비교의 과대평가 기각 조건에 해당하지 않았다는 뜻이다. 보수성만으로 허용오차, 에너지 보존, 공간 해상도, 독립 검증을 통과하는 것도 아니다.

[제안] 검증된 불확실성 범위에서 공간/경로 하한을 보고할 때는 아래와 같은 별도 증거 계약을 둔다.

$$
F_{\mathrm{LB}}=\inf_{\theta\in\Theta,\ p\in\mathcal P}F(p;\theta).
$$

Θ는 독립 실험 및 계측으로 뒷받침되는 모델 파라미터/경계/오차 시나리오 집합. 누락된 영역 및 경로가 없다는 근거가 없다면 수치 하한을 인증값으로 표시하지 않는다. 보수적이라는 모델 가정에 대한 실증, 예측 구간 포괄률, 하한 폭을 별도 보고한다. 예측구간 포괄률은 유효한 독립 비교쌍 중 실제 값이 지정 예측구간에 포함되는 수를 전체 유효 비교쌍으로 나눈 값이다. 신뢰수준과 최소 독립 런 수는 목적에 따라 사전 계약해야 한다. 보편적 규제 승인용 RMSE, F 과대오차 허용치, 공간 분해능 기준: not found.

### 8.4 모델과 실제 공정의 변경 이력 연결

[제안] evidence key는 단순 product_id 대신 다음 조합의 버전/해시로 관리한다.

- product_formulation / target_hazard / kinetic_model
- package_type / package_geometry / fill_spec
- equipment_revision / loading_configuration / heating_medium
- measurement_system / calibration / test_protocol
- thermal_model_revision / validity_domain / independent_test_record

모델 변경은 모델 검증 상태를 갱신하되 외부 예정공정 기록을 변경하지 않는다. 설비·제품 변경은 외부 공정 근거의 적용범위도 함께 점검해야 하며, 기존 문서를 덮어써서 변경의 계보를 없애지 않는다. Codex CXG 69 §VII의 재검증 계기와 CXC 23 §7.5의 문서화 요구에 연결한다. https://www.fao.org/input/download/standards/11022/CXG_069e.pdf ; https://www.fao.org/fao-who-codexalimentarius/sh-proxy/pl/?lnk=1&url=https%253A%252F%252Fworkspace.fao.org%252Fsites%252Fcodex%252FStandards%252FCXC%2B23-1979%252FCXC_023e.pdf

## 9. 실무와 학술적 접근의 차이, 적용 우선순위

| 학술/개발에서 보통 중시하는 항목(비교를 위한 구분) | 이번 조사에서 확인한 실무 요구 | 프로젝트의 대응 |
|---|---|---|
| 온도장의 물리적 정확도, CFD 격자와 모델 | 특정 장비·적재·포장 조합의 TD/HD/HP 확인 | 수식 구현만 완료하지 말고 시험 묶음 결합 |
| 한 대표 냉점의 정확도 | 센서 위치 검증, 여러 지점, 제품/런 간 변동 | 관측 가능한 냉점과 미관측 영역을 별도 상태 |
| 단일 내열성 파라미터 | 특정 위해, 식품 기질, 예정공정 적용 조건 | 문헌 계수를 승인된 목표와 구별 |
| 최소 에너지/시간을 달성하는 최적화 | 외부 공정 범위, 제품 품질, 재검증, 이탈 관리 | 최적화 결과는 공학 후보, 실제 허용 범위의 근거는 외부 |
| 높은 예측 정확도, 평균 RMSE | 과대평가의 방향, 누락 기록의 위험, 불리한 조건 및 반복 | 독립 온도/F 기각 규칙과 증거 부족 상태 |
| 센서 정확도 사양 | 설치·교정·시간 기반·고장·누설·실제 채널 이력 | 관측 모델과 시험 계보 구축 |

이 표는 학술 연구 전체가 실무 검증을 무시한다는 실증적 일반화가 아니라 관점의 비교를 위한 설계 정리다. 현장 근거: https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies ; https://www.jbtc.com/foodtech/wp-content/uploads/sites/2/2021/09/White-Paper-PTC.pdf ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-14

[제안] 구현 순서:

1. 공통 시험 모델: TD/HD/HP 구분, 계측 데이터·품질 플래그, 제품과 용기·적재·설비 버전, 시간의 측정/도착 구별.
2. F 적산의 단위·시간구간·냉각 계승·저장 복구 회귀 시험. 실제 제품의 안전 목표를 기본값으로 제공하지 않는다.
3. HP 비교 모델 f_h/j_h와 다구역 열모델의 교차 검증. P01 공개 곡선을 디지타이즈할 경우 그 자체의 불확실성 기록.
4. 두 단계 시험: 실측 경계로 제품 온도 예측, 그 다음 공급 유틸리티만으로 경계 및 제품 동시 예측. 계측에 사용한 런은 holdout 금지.
5. 냉점 후보 이동, 포장 두께·점도·적재·열공급·냉각의 범위 이탈 시험. 별도 실제 실험의 필요성 표시.
6. 독립 온도 이력에 기초한 F 과대평가 기각과 근거 부족 상태, 외부 위해 관리수단 검증 및 예정공정/출하 기록의 권한 분리.

완료 지표는 공학 검증 통과 수와 독립 근거 범위이지 식품 안전성·승인 횟수가 아니다. 산업 데이터의 활용과 정확도는 아직 측정하지 않았다.

## 10. 조사 한계 및 not found 목록

| 미확인 항목 | 결론 |
|---|---|
| 모든 식품/용기에 적용되는 f_h/j_h 또는 h 범위 | not found. 산업 사례의 h 민감도 및 응답 시간을 범용 상수로 간주하지 않음 |
| 공장별로 독립 측정된 전체 물성·열전달계수·D/z 공분산 데이터 | not found |
| 여러 입자와 이동 냉점의 실제 최소 F 경로를 모두 실측한 공개 산업 CSV | not found |
| 실측 TD/HD/HP, 사멸 계수와 생물학적 결과가 동일 런에 완비된 공개 상업 데이터 | not found |
| 벤더 시뮬레이션의 독립적인 최저 F 예측오차 및 공정 승인 알고리즘 | not found |
| 모든 식품 공정에 적용하는 법적 온도 RMSE·F 오차 한계 | not found. 본 보고서의 기각식은 공학 제안 |
| ISO·ASTM 최신판 전체 규정 원문 및 IFTPS 회원 전용 최신 자료 | not found(공개 범위 내 확인) |
| 특정 TAKT 제품의 적용 관할·전문가 지정·승인된 예정공정 | not found |
| 독립 실측 온도에 대한 실제 코드 실행 및 정량 검증 결과 | not found / 이번 작업에서 미실행 |
| 한국 등 기타 관할 실제 품목별 승인 절차 | not found / 이번 보고서의 범위 밖 |

검색·검증 한계: Deep Research를 사용하지 않고 일반 웹 검색과 공식 원문 열람으로 조사하였다. 기존 GitHub 보고서를 읽고 중복된 FDA 정의는 비교에 꼭 필요한 부분만 남겼다. Codex CXC 23, CXG 69 및 NIFTEM PDF 그래프의 페이지 스크린샷은 확인했다. FDA IFT 원래 PDF, FSAI, USDA 교육자료, JBT, Ellab, Mesa 일부 PDF는 텍스트가 열렸지만 스크린샷은 cache miss였다. FDA의 추가 검사 가이드와 일부 벤더 자료는 공개 본문 또는 검색 인덱스에서 확인한 범위까지만 해석했다. Raits 등의 전문 다운로드, Varga의 기관 상세 페이지 직접 열기에는 실패하여 공개 초록/검색 인덱스의 내용으로 제한했다. Campden의 유료 지침은 목차와 공개 서비스 설명만 확인했다. 실제 실험 및 그래프의 수치화, 모델 실행, 식품별 승인·검증은 하지 않았다. 수치와 현장 절차는 출처에 명시된 상황의 사례이며 본 보고서의 설계 결정을 실제 공정 규정으로 주장하지 않는다.

## 11. 최종 권고 매핑 — 이 시각이 우리 공통 물리 엔진에 바꾸는 것

| ID | 우리 사례에 대한 변경 | 지지하는 원문 URL |
|---|---|---|
| P-R01 | TD/HD/HP를 구별하는 시험 계보와 설비/제품 경계 모델을 필수화 | https://inspection.canada.ca/en/food-safety-industry/packing-food/temperature-distribution-test?wbdisable=false ; https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies ; https://www.jbtc.com/foodtech/wp-content/uploads/sites/2/2021/09/White-Paper-PTC.pdf |
| P-R02 | 냉점 후보 위치와 프로브/교정/반복/실제 측정시각 및 도착시각 저장. 미계측 영역 표시 | https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies ; https://www.fsai.ie/getmedia/68870b71-bd82-4303-90f2-c62b0e9b5afe/10144_fsai-guidance-note-20-accessible.pdf?ext=.pdf ; https://mesalabs.com/products/data-loggers/thermowell-data-logger |
| P-R03 | 열침투 경험식은 동일 시험 범위의 비교 모델로 유지하고 broken heating·변경 시 재검증 | https://fsistraining.fsis.usda.gov/pluginfile.php/18440/mod_resource/content/1/TPSP%20Student%20Guide%20Edits12092021.pdf ; https://www.fao.org/fao-who-codexalimentarius/sh-proxy/pl/?lnk=1&url=https%253A%252F%252Fworkspace.fao.org%252Fsites%252Fcodex%252FStandards%252FCXC%2B23-1979%252FCXC_023e.pdf |
| P-R04 | F 적산과 log 감소 분리, 제품·균주·구간별 D/z의 출처와 적용 조건 검증 | https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f ; https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf ; https://www.fsai.ie/getmedia/68870b71-bd82-4303-90f2-c62b0e9b5afe/10144_fsai-guidance-note-20-accessible.pdf?ext=.pdf |
| P-R05 | 산업 규모 위치별 가열/냉각과 포장별 열침투 차이를 독립 시험 후보로 선정 | https://www.foodengprog.org/archive/view_article?pid=fep-20-3-240 ; https://reference-global.com/article/10.2478/plua-2021-0020 ; https://doi.org/10.1016/S0260-8774(00)00023-6 |
| P-R06 | 공개 교육용/벤더 샘플을 보고서·디지타이즈 도구 시험에 사용하되 실증 검증 자료로 승격 금지 | https://niftem.ac.in/newsite/pmfme/wp-content/uploads/2022/07/rteprocessing.pdf ; https://www.ellab.com/wp-content/uploads/2020/08/retort-sterilization-comment-sample.pdf |
| P-R07 | 실측 냉점 이력과 별도 F 비교에서 과대예측이 비교 불확실성을 넘으면 기각; 근거 부족 상태 독립 | https://www.fao.org/input/download/standards/11022/CXG_069e.pdf ; https://www.nist.gov/pml/nist-technical-note-1297 (정량 규칙 자체는 공학적 제안) |
| P-R08 | 계측 누락·이탈 원인 불명의 상태를 추정으로 자동 해제하지 않는다 | https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-13 ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-14 |
| P-R09 | ISO/IEC 시험기관 역량과 HACCP/FSMS 문서 상태를 모델 검증 상태와 분리 | https://www.iso.org/standard/17025 ; https://www.iso.org/standard/65464.html ; https://www.fao.org/input/download/standards/11022/CXG_069e.pdf |
| P-R10 | 예정공정 설정·변경·공정 신고·출하 판정은 외부 적격 권한자에게 남김. 시뮬레이터는 공학 근거를 제공하는 수준으로 제한 | https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.89 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35 ; https://www.allpax.com/parts-and-service/thermal-processing/ |

