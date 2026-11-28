---
id: X033-webgpt-practice
question_id: X033
domain: simulation-evaluation
source: webgpt-practice
title: 다수 정책 비교의 승자 편향
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #10 — 여러 후보 중 우연히 좋아 보인 하나를 채택하는 오류를 줄이기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X033 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 다수의 배차·정비 후보 중 하나를 고를 때 개선량의 과장을 방지하는 현장 실무 계약

조사일: 2026-11-28. 기존 X033 일반 보고서와 중복을 줄이기 위한 보완 조사. 일반 웹 검색, 표준 발행기관의 공식 서지·공개 범위, 벤더 매뉴얼·공개 교재, 산업 적용 사례, 통계 소프트웨어 API 및 별도 합성 실험으로 구성했다. Deep Research는 사용하지 않았다.

## 0. 실무 결론과 이번 시각의 범위

**제품의 Best Solution 표시를 배포 승인으로 해석하지 말고, 후보 탐색 → 경쟁 후보 집합 → 선택 → 독립 확증 → 출시 판정으로 나누어라.** 특히 반복 수의 상한을 소진했을 때는 한 개를 강제로 고르는 대신 가능한 최선 집합을 유지하는 것이 중요하다. Simio의 공개 교재는 바로 이러한 실제 조작 절차와, 반복을 늘려도 최선 하나를 결정하지 못하는 사례를 보여 준다. 산업 통계의 확인실험 원칙은 NIST/SEMATECH의 공정개선 핸드북에 명시되어 있다. 근거: https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html ; https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm .

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X033/webgpt.md (master의 읽은 blob SHA 0f228eeb06ed7a8416a3568738e79949ecf8431d)는 R&S 정리, KN/Rinott/GSP/FBKT, CRN, 선택 편향, 공개 PRS/SimOpt, 32개 팔 합성 실험을 이미 상세히 다룬다. 이번 보고서는 정리의 재전개 대신 실제 제품이 어떤 입력을 요구하고 무엇을 표시하며 어떤 절차를 사용자에게 맡기는지, 그리고 프로젝트의 검수 계약에 무엇을 추가해야 하는지 다룬다. 기존 수치표를 다시 사용하지 않는다. 새 합성 실험은 벤더의 사용 방식에 착안해 상위 4개 강제 축소, 제한된 반복과 전체 후보 평가, 표본 과표집을 비교한다. 상용 프로그램을 실행한 결과로 간주해서는 안 된다.

| 현장에서 나누어야 할 결정 | 필요한 증거 | 안 되는 보고 |
|---|---|---|
| 계산상 가장 좋아 보이는 안 찾기 | 후보 이력, 평균, 반복 수, 최대 시나리오 수/시간 | Best Solution = 참 최선 |
| 경쟁 후보 압축 및 순위 판단 | 후보군의 다중비교, IZ, PCS/PGS 또는 가능한 최선 집합 | 개별 95% CI = 95% 최선 선택 |
| 기존 운영안 교체 승인 | 잠긴 새 독립 세계에서 기준판과 선택된 한 안의 효과·보호조건 | 선택 점수 그대로 확증 효과 |
| 위험 고장에 대한 승인 | 고장별 분모, 배포 빈도, 위험 상한/하위 꼬리 | 과표집한 결과를 실제 발생률로 해석 |
| 분석 절차 출시 | 진실을 아는 시험 셀에서 잘못된 선택/승인율 및 구간, 중단/보류율 | 통과 사례만 선정 |

표는 본 보고서의 제안이며 다음 자료를 결합했다. https://www.simio.com/whitepapers/simio-intelligent-adaptive-process-digital-twin-optimization-and-experimentation ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/anova/supporting-topics/multiple-comparisons/what-is-hsu-s-mcb/ ; https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .

### 0.1 증거 표기, 제약 및 가정

- [표준] 공식 발행기관 공개 설명에서 확인한 적용 범위; 전문이 유료일 경우 세부 조항을 추정하지 않는다. 초안은 확정 표준과 구별한다.
- [벤더 기능] 공식 매뉴얼/백서/교재에 설명된 기능. 전체 산업의 사용률이나 벤더의 독립 검증 결과를 뜻하지 않는다.
- [실무 사례] 산업 파트너 또는 현장 문제를 다룬 공개 사례의 자체 보고치. 인과적 실물 공장 효과와 구별한다.
- [확립/계산] 명시된 모형에서 성립하는 통계식 또는 그 산술적 유도. [조건부] 다른 분포·의존성·예산으로 옮길 때 별도 검증이 필요하다.
- [권고] 우리 평가 원장에 적용하기 위한 설계 선택. 법규·표준의 의무 조항이라는 뜻이 아니다.
- [자체실험] 본 채팅에서 실제 실행한 합성 Monte Carlo. 수치의 진실·분모·코드가 아래에 있으며 실물 공장 수치는 아니다.
- not found: 이번 조사 범위와 접근 가능한 원문에서 확인되지 않음. 해당 표준이나 근거가 전 세계에 존재하지 않는다는 결론은 아니다.

프로젝트 자료: 00-PROJECT-BRIEF.md, 01-FACTORY-SIM-BRIEF.md, 02-COMMON-ENGINE-BRIEF.md(2026-11-28, 내부 잠정 검토, 공개 URL: not found). Leipzig의 한 런은 24,780틱, 1틱은 30초, 기준판을 공유한 짝 비교 및 비용·정시율·법규·막힌 작지 계약이 존재한다. AMS 평가 약 79초/후보, 의사결정 예산 120초는 내부 보고치이지 외부 벤치마크가 아니다. 실험마다 판/고장 빈도, 운용 모집단 가중치, 후보별 실제 실행시간, 공분산, 코드의 확증 시드 접근권한은 not found. 합성 실험의 32개, 10/40/80회, δ=.5, 오류 상한 5% 등은 승인받지 않은 제안값이다.

## 1. 산업 표준과 가이드: 표준으로 보장받을 수 있는 것과 없는 것

| 발행기관·문서·연도 | 공개 범위에서 확인한 내용 | 이 연구에 적용하는 방법 / 범위 제한 | 공식 URL |
|---|---|---|---|
| VDI 3633 Blatt 3, 1997-12, Experimentplanung und -auswertung | 물류·물자 흐름·생산 시뮬레이션의 실험 준비와 분석을 연계한다. 준비 및 입력 자료의 질이 결과 분석의 효율과 신뢰성을 좌우한다는 취지 | 실험 전에 분석 계획을 작성. 구체적인 PCS 기준, 반복 횟수, 동시구간 조항의 원문은 유료로 not found | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 |
| VDI 3633 Blatt 2, 2026-02 초안, Requirements documentation | 시뮬레이션 서비스의 발주자와 수행자가 요구, 기여, 성공 측정을 합의하도록 요구사항 작성의 과정을 설명 | 연구 소유자가 최소 경제적 이득, 안전 제약, 평가 예산에 서명하고 수행자는 동일한 계약으로 결과 제공. 열람한 것은 명시적으로 Draft; 최종 조항 not found | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation |
| VDI 3633 Blatt 13, 2023-02 초안, V&V | 데이터, 모델, 실험, 결과 분석까지 적합성·정확성을 다루는 공개 설명 | 순위 절차의 검증과 배포 현장의 타당성 검증을 구별. 확정판의 PCS·holdout 규정 not found | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| ISO 3534-3:2013, DOE vocabulary | 실험계획 용어; 공개 범위가 연속 단일 응답, 선형 기대 구조, 정규 등분산 오차를 전제하는 용어·분석에 관한 것임을 밝힘 | 실험 단위와 반복, 블록, 요인·응답 용어 통일. 이분산·복합 고장 사건의 R&S 적합성 인증은 아니다 | https://www.iso.org/standard/44245.html |
| ISO 16336:2014, robust parameter design | Taguchi 계열의 강건 설계 및 SN 비를 통한 잡음 조건 민감도 감소 지침; 2025 재확인 표기 | 부하·수요·고장 조건을 잡음 요인으로 설계. SN 최대화와 기대비용 최소화는 다른 목적일 수 있으므로 사전 선언. PCS 보장 not found | https://www.iso.org/standard/56183.html |
| ISO 16269-6:2014, statistical tolerance intervals | 모집단의 정해진 비율을 정해진 신뢰수준으로 포함하는 통계적 허용구간; 정규 및 연속분포 비모수 방법 | 평균의 CI와 하위 성능·개별 세계 위험을 구분. 희귀 고장 혼합의 정규 허용구간을 자동 사용하지 않음 | https://www.iso.org/standard/57191.html |
| ASTM E1169-21(2026), Conducting Ruggedness Tests | 통제 가능한 시험법 요인 변동을 통계 실험으로 바꾸고 측정 결과 영향을 평가하는 절차의 공개 범위 | RNG, 초기화, 실행순서, timeout 등의 교란이 결과를 바꾸는지 별도 강건성 시험. 본래 시험법 평가이며 R&S 알고리즘 인증은 아님 | https://store.astm.org/e1169-21r26.html |
| NASA-STD-7009B, 2024-03-05; NASA-HDBK-7009B, 2026-02-03 | 모델·시뮬레이션의 개발과 사용에서 신뢰성 확보, 프로젝트별 허용기준 정의·승인; 핸드북은 구현 지침 | intended use와 승인자의 판정기준, 모델·실험·결과의 신뢰성 문서화. NASA 적용 문서로 제조사 의무 규격이 아님 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |
| IEC 60812:2018, FMEA/FMECA | 고장형태·영향·원인과 처리 우선순위의 계획, 문서화, 유지 | AMS 고장 목록/중대도/대응 레버의 사전 계층화. 위험 순위와 배포 확률을 혼동하지 않음. PCS 규정 not found | https://webstore.iec.ch/en/publication/26359?trk=article-ssr-frontend-pulse_little-text-block |
| SEMI E10-0422, RAM and Utilization | MTBF·MCBF·MWBF, uptime, MTTR·MTTPM 등 장비 신뢰성/가용성/보전성·이용률 정의. 공개 상품 설명은 §9/Appendix 1에 특정 신뢰성 지표의 불확실성 방법이 있음을 명시 | 정비 정책 KPI의 상태·노출 분모를 고정하고 비용/해결률과 구분. 전문의 해당 수식·다수 정비 후보 선택 조건 not found | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| SEMI E79, Equipment Productivity, SEMI 공개 교육 | OEE와 처리량 등 장비 생산성 지표와 E10의 역할을 설명 | 정비의 가동성 개선이 수율·생산성·비용 개선과 같은지 별도 확인. 복수 후보 PCS 규정 not found | https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics |
| ISO 2859-1:2026, lot-by-lot attribute acceptance sampling | AQL 기반 속성 검사 샘플링; 공식 상품 설명에 검사 수준 및 수락/거부 계획 소개 | 절차 오류 검수에 수락/거부 기준 사전 합의라는 개념만 차용. AQL 표를 시뮬레이션 후보 선택에 직접 적용하지 않음 | https://www.iso.org/standard/2859-1 |

추가로 VDA/AIAG의 FMEA 공개자료 및 SAE J1739 방향을 검색했다. IEC의 공식 2018판 FMEA 공개 범위로 필요한 위험 분류 근거를 확보했으나, SAE/VDA의 제조 시뮬레이션 수십 후보 R&S에 대한 수치형 PCS 규정, 전체 산업에서 의무 적용하는 5% 거짓 선택 상한 및 보편적 시드 수: not found. ISO/IEC/SEMI/VDA/VDI/ASTM/SAE 어디에도 없다고 단정하는 것은 아니다. VDI Blatt 2/13은 확인한 페이지의 초안 상태를 그대로 기록한다. NASA 문서는 공식 설명만 인용했고, 이 보고서는 인증 심사를 대체하지 않는다.

### 1.1 공개 실무 지침의 강한 근거: 실험 블록과 확인실험

NIST/SEMATECH e-Handbook §5.3.3.2는 잡음 요인을 통제 가능한 블록에 묶는 DOE를 설명한다. 반도체 예에서는 주입량 4수준을 furnace run 3개에 각각 배치해 12회 측정한다. 독립 세계를 12개로 착각하는 것이 아니라 3개 furnace run의 블록 효과를 분석한다는 구조가 중요하다. 이는 TAKT에서 한 외생 세계를 여러 정책으로 되감아 비교하는 것과 구조적으로 유사하다(단, 이 NIST 사례는 시뮬레이터 난수 알고리즘의 보장을 주는 것은 아님). https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm .

같은 핸드북 §5.4.6은 최적 설정을 원 실험에 포함했어도 확인실험을 실시하도록 안내하며, 산업 환경에서 변동 추정을 위해 최소 3회 확인실험을 계획할 것을 권한다. 이것은 공정 DOE 지침이지, 32개 팔 중 최선 선택을 3회 시드로 95% 확증한다는 뜻이 아니다. 재현 가능한 초기화·관측 지평·설비 설정을 유지하고 외생 세계는 새로 생성하는 우리 방식은 이 원칙의 적용이다. https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm .

## 2. 벤더 기능 비교: 탐색, 정밀도, 최선 선택, 확인실험은 다른 단추다

### 2.1 Simio: 통계적 경쟁 집합을 제품 UX에서 따로 제공한다

Simio LLC의 공개 백서는 KPI 평균, 평균의 CI, 분위수, 범위를 표시하는 SMORE plot을 초기 분석에 쓰고, Subset Selection으로 경쟁 후보를 줄인 다음 Select Best Scenario using KN 또는 GSP를 이용하는 흐름을 설명한다. OptQuest는 별도의 최적화 검색을 담당한다. 여러 목적을 가중하거나 frontier를 탐색하는 기능도 있다. https://www.simio.com/whitepapers/simio-intelligent-adaptive-process-digital-twin-optimization-and-experimentation .

Jeffrey S. Smith와 David T. Sturrock, Simio and Simulation: Modeling, Analysis, Applications, 7th ed., 2024-08(2025-01-13 개정), Simio v17 이상을 대상으로 하는 공개 교재: https://textbook.simio.com/SASMAA7/ . Chapter 5/9의 KN 플러그인 설명에서 한 번에 한 응답을 대상으로 신뢰수준, IZ, 반복 한도를 입력하며 후보의 쌍별 차이 분산을 사용하는 순차 제거를 설명한다. 반복 상한에 이르면 살아남은 복수 후보를 유지한다. https://textbook.simio.com/SASMAA7/ch-intermediate-modeling.html ; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html .

| Simio UI 기능 | 실무 목적 | 우리에게 필요한 추가 제한 |
|---|---|---|
| Controls, Responses, Objective | 후보 정의와 KPI 선택 | 생성된 모든 후보 버전, 목표 가중치·제약 동결 |
| SMORE plot | 평균·변동·분위수를 동시에 보고 추가 실험을 계획 | 그림의 개별 CI 겹침을 최선 또는 동등성의 검정으로 해석하지 않음 |
| Subset Selection | 가능한 최선 집합과 탈락 집합 | 경쟁 집합의 범위를 명시하고 미탈락=개선 입증으로 표시 금지 |
| Select Best Scenario using KN | IZ와 신뢰수준에 따른 반복 배분 및 탈락 | 선택 자료 독립성/공분산 조건, 상한 소진 기록; 반환 복수 후보면 보류 |
| Select Best Scenario using GSP | 대규모 후보의 병렬 선택 | GSP 구현 버전과 CRN 적합성·분산 조건 별도 검증 |
| OptQuest | 파라미터의 적응적 탐색 | 탐색은 E; 동결 후 새 S로 평가; 최종 H는 별도로 |

근거: 위 공식 백서 및 7판 ch.5/9. 벤더 문서의 알고리즘 설명으로 기능 존재를 확인했으며, 소스 코드의 정확한 구현이나 보장 수치의 독립 검증은 not found. KN 원전 Kim & Nelson (2001), ACM TOMACS 11(3):251–273, https://doi.org/10.1145/502109.502111 는 기존 보고서의 이론 부분을 참조한다.

### 2.2 실제 숫자가 공개된 Simio 교재와 사례

| 구분 | 후보/반복 예산 및 실제 관찰 | 해석 가능한 범위 | URL |
|---|---|---|---|
| Simio 7판 ch.9.1, 병원 자원 배분 교육 모형 | 두 번째 OptQuest의 최대 시나리오 25, 초기 각 10회. 경쟁 집합 5개; 추가 40회씩으로 50회/팔에서 4개. KN 100회 한도 뒤 001·016·011 세 안이 남음 | 상한에서 유일 최선 미확정. 교육 모형이며 산업 PCS 측정은 아니다 | https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html |
| 같은 모형의 001번 | 초기 평균 비용 지표 20.798 → 추가 평가 21.045. 차이 +0.247, 초기 대비 +1.19%(본 보고서 산술). TC는 비용/10,000으로 스케일한 값 | 검색 점수의 낙관성 가능성을 보여 주는 구체적 사례; 독립 holdout 효과량이라고 할 수 없다 | https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html |
| Simio Workbook 6판 ch.10 재고·공급망 | 재주문점 200/300/400 × 주문상한 600/700/800 = 9안; 초기 10회, KN 최소 반복 10회로 올라가는 실습, 예시 IZ=5. 별도 실습에서 OptQuest 5회 이후 상위 10안을 유지하고 IZ=1로 KN 재평가 | 교육적 운용값; 재고/서비스 응답 스케일을 구별해야 함. top-10 축소가 전체 후보 최선을 보존하는 보장은 별도 필요 | https://textbook.simio.com/Workbook6/inventories-supply-chains-and-optimization.html |
| Jose E. Linares Blasini, Sonia M. Bartolomei Suarez, Wandaliz Torres-Garcia, WSC 2019 산업 파트너 문제, Simio 공개 사례 | 실공장 20대 장비 모형과 실험용 10대 모형; 후자 주문 186건, 품번 93개. 7가지 배차/작업 순서 규칙을 비교했다고 설명. 완료시간 CI 반폭 1시간을 위해 600회 초과 반복 후 Least Setup Time을 선택 | 사례의 반복 횟수와 시간 정밀도에 대한 저자 보고. 600회가 각 팔인지 총량인지, 정확한 신뢰수준, 공분산, PCS, 봉인 확증은 not found | https://www.simio.com/case-studies/simulation-model-risk-based-scheduling-tool-for-high-mix-and-low-volume-manufacturing-facility-with-sequence-dependent-setup-times ; https://informs-sim.org/wsc19papers/at_a_glance.html |
| Minitab Hsu MCB 설명의 반도체 메모리 칩 교육 예 | 생산라인 4개 × 20개 표본. 각 평균 4.85, 10.05, 7.45, 1.20(응답시간 단위 not found); 1·4번 간 우열을 확정 못하고 2·3번은 더 느린 것으로 분석 | 최선 관측 평균과 경쟁 집합을 다르게 보여 주는 통계 패키지 예제. 실제 공장 실측이나 PCS는 not found | https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/anova/supporting-topics/multiple-comparisons/what-is-hsu-s-mcb/ |

산업 사례의 벤더 페이지는 7개라고 쓰고 본문 괄호 안에는 6개 명칭만 열거한 뒤 Least Setup Time을 별도로 서술한다. 완전한 시드별 원자료와 순위표는 not found. WSC 목록에서 발표 제목과 저자를 확인했으나 연결된 PDF가 다른 철강 사례로 열리고 화면 조회도 실패했으므로, 이 사례의 숫자는 벤더 게시물에서 확인되는 범위에만 의존했다. 교재 예제는 실측 공장의 재무효과가 아니다. 저자·연도·발행처가 표시되지 않은 벤더 페이지의 날짜는 not found로 둔다.

### 2.3 AnyLogic/OptQuest, FlexSim: 신뢰수준과 계산 상한이 있다고 PCS가 생기는 것은 아니다

| 벤더/문서 | 제공하는 실험 설정 | 사용 시 주의 | URL |
|---|---|---|---|
| AnyLogic Desktop, Optimization | fixed 또는 OptQuest variable replication; 최소/최대 반복, confidence level, error percent, 고정/임의/사용자 RNG. 확률적 응답의 요구조건을 반복평균에 적용할 수 있음 | 목적함수 평균 정밀도와 다중 후보 선택 오류는 별개. 평균이 제약을 만족하는 것과 모든 세계에서 제약 만족도 별개 | https://anylogic.help/anylogic/experiments/optimization.html |
| AnyLogic API ExperimentMultipleRuns | variable replication용 confidence enum에 80/90/95/98/99/99.9%, errorPercent와 min/max 입력 | 가능한 입력값이며 산업 권장 PCS 목록이 아님. Genetic 엔진은 variable replication 미지원이라는 desktop 문서 설명 | https://anylogic.help/api/com/anylogic/engine/ExperimentMultipleRuns.html ; https://anylogic.help/anylogic/experiments/optimization.html |
| AnyLogic Reproducible model runs | custom RNG를 새 런 전 초기화, 변경되는 static 값 주의, 병렬 최적화의 결과 순서에 따른 재현성 차이 설명 | 난수 manifest만으로는 부족; 상태 복원·코드 버전·스케줄러·실행 순서 기록 | https://anylogic.help/anylogic/stochastic/reproducible.html |
| FlexSim 20.2 Experimenter and Optimizer | wall time 초, max solutions, 복수 반복 최소/최대, error percent, 검색 순서 재현 옵션, 상태 저장/복원 | 물리 시간과 계산시간 구분. wall hit 뒤 활성 평가 종료 방식; 실시간 hard deadline과 다르다 | https://docs.flexsim.com/en/20.2/Reference/Tools/ExperimenterOptimizer/ExperimenterOptimizer.html |
| FlexSim 22.0 Experimenter | Fixed number / Objective Confidence Met / Best Outside Confidence; Repeatable Search | 열람 가능한 레거시 검색 문서상 조기 중단 방식. 이 방식의 보정된 family-wise PCS 정리와 현재 버전의 세부 구현 not found | https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html |
| FlexSim 21.2 Experimenter and Optimizer | 90/95/99% 평균 CI 선택, 데이터 요약; 동시에 모든 평균을 포함할 확률은 개별 구간과 다르다는 경고 | 각 팔 CI만 반환하면 여러 팔 중 선택에 관한 별도 동시 추론 필요 | https://docs.flexsim.com/en/21.2/Reference/Tools/ExperimenterOptimizer/ExperimenterOptimizer.html |

AnyLogic 공식 문서의 검색 본문은 확인했으나 직접 열람에서 일부 403 응답을 받았고, FlexSim 레거시 주소는 현재 직접 열면 legacy 안내로 리디렉션된다. 이 항목들은 인덱스에 남은 공식 문서 설명이며 최신 설치판의 동작을 독립 검증하지 않았다. 확인된 벤더 수치와 공식 API 값은 기능 설정 예이지 산업 전반 실사용 분포가 아니다. 설치 고객의 실제 PCS 및 사용자별 반복 수 분포: not found.

[실무와 학술의 틈] OptQuest/유전 탐색은 대규모 검색 공간에서 성과 좋은 안을 찾는 도구다. KN은 정의된 유한 경쟁 후보의 통계적 선택을 다루고, 결과를 정밀하게 추정하는 반복 종료는 또 다른 문제다. Simio의 위 백서와 교재는 이 기능들을 분리한다. 검색 자료를 R&S에 다시 쓰는 위험은 일반 보고서와 별도로 David J. Eckman, Shane G. Henderson (2018), ACM TOMACS 28(3), Article 18, “Reusing search data in ranking and selection: What could possibly go wrong?” 저자 공개 초록에서도 명시된다. 검색 중 관측 성과로 다음 안을 만들어 낼 때 고정 후보를 전제로 한 통계 보장이 깨질 수 있다. https://people.orie.cornell.edu/shane/ . 그러므로 사용설명서의 top-N 수동 축소를 그대로 전체 후보군 95% PCS 보장으로 표시해서는 안 된다.

## 3. 우리 현장 계약: 후보 family, 공유 블록, 예산, 정보 및 봉인

### 3.1 발주자와 수행자가 합의하는 실험 요청서

다음은 VDI 요구사항/실험 지침 및 NASA 허용기준 개념을 우리에게 적용한 제안이다. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .

| 요구 필드 | 기록할 실무 값 | 누가 확인하는가(제안 역할) |
|---|---|---|
| intended use / population | 적용 판, 시간대/부하, 고장 발생률, 운용 시작 상태, horizon, 목표 가중치 출처 | 현장 소유자 |
| family / baseline | 켜져 있는 배차·정비 버전, 후보 전체 목록 k, 탐색 과정에서 시험한 모든 설정과 변경 이력 | 분석자 |
| response / constraints | cost 단위/런, OTIF 분모, 안전/경제 기준, 말단 장부 처리, 결측·실패 정책 | 소유자+검수자 |
| experiment unit | 독립 world_id, snapshot lineage, RNG stream별 seed, block manifest, 캐시 기준판 해시 | 실행기 |
| information at selection | 시점별로 볼 수 있는 관측값, 고장 라벨/미래 이벤트 금지 여부, 정책·점수 코드 hash | 검수자 |
| selection budget | 총 팔 평가 수, 독립 세계 수, n0, n_max, 실제 CPU/wall-clock, 후보 제거 규칙, tie-break, 시간 초과 규칙 | 실행기 |
| claim | δ(선택 허용오차), 최소 채택 개선 m, 목표 PCS/PGS, α, 경쟁 후보 미해결 시 보류 | 소유자 |
| locked holdout | 아직 공개하지 않은 H seed hash, 접근자, 잠금/열람 기록, 고정 승자 hash 및 평가 규칙, 기준판 hash | 독립 검수자 |
| result | 선정 점수와 확증 효과 분리, CI, 실제 반복, 안전 위반, 출시/보류/무효 및 원자료 링크 | 검수자 |

E(후보 개발·탐색), S(동결 family 평가와 선택), H(동결 선택안과 기준판의 확증) 세 구역을 분리한다. 서로 다른 수십 후보마다 홀드아웃을 따로 열고 그중 좋은 것만 공개하면 새 다중선택이 생긴다. 승자가 H에서 실패하면 같은 H로 차순위를 채택하지 않는다. H를 연 뒤 모델, 지표, 비용 가중치, 종료 지평, 후보 자체를 수정하면 해당 H를 탐색자료로 강등한다. 구체적 접근 통제와 무효화는 프로젝트 제안이다. 근거: https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; https://people.orie.cornell.edu/shane/ .

AMS에서는 미래 고장 원인을 알고 올바른 장비로 정비하는 oracle과, 운영 시점의 센서·알람만 보는 실제 AMS 전체 정책을 분리한다. 여러 번의 what-if에서 참 고장을 찾아낸 비율과 실제 시간 제한 내 개선은 다른 추정 대상이다. 내부 실행시간 약 79초/후보 및 예산 120초에 따르면 순차 32팔을 한 사건에서 직접 모두 평가하는 데 약 2,528초(42.1분)가 필요하다(오버헤드 제외 자체 계산; 공개 URL not found). 따라서 오프라인의 여러 고장 세계로 **후보 생성·탐색·실제 온라인 시간 제한·보류까지 포함한 정책 전체**를 팔로 평가한다. 실시간 시뮬레이션의 현재 상태 기반 의사결정과 설계 최적화 구분에 대한 실무 참고: https://www.simio.com/whitepapers/simio-intelligent-adaptive-process-digital-twin-optimization-and-experimentation .

### 3.2 공유 기준판과 과표집을 실험 설계에서 다루는 최소 공식

[확립/정의] 비용 최소화에서 개선량을 양수로 통일한다.

\[
D_{isb}=C_{0sb}-C_{isb}, \qquad \Delta_i=\sum_s w_s E[D_{isb}\mid s],
\qquad \sum_s w_s=1.
\]

$i$는 후보, 0은 기준판, $s$는 판×부하×고장 층, $b$는 독립 외생 세계 블록이다. $C$와 $D$의 단위는 비용 단위/고정 지평 실행. $w_s$는 배포 확률로 무차원. $n_s$는 해당 층의 독립 블록 수이지 틱·트럭·작지 수가 아니다. 같은 run에서 파생한 여러 고장 이벤트를 독립으로 계산하지 않는다. 독립 층에서 층별 평균/분산을 쓰면

\[
\widehat\Delta_i=\sum_s w_s\bar D_{is},\quad
SE_i=\sqrt{\sum_s w_s^2 S_{is}^2/n_s},
\quad
S_{is}^2=\frac{\sum_b(D_{isb}-\bar D_{is})^2}{n_s-1}.
\]

같은 세계에서 여러 층을 평가한 경우에는 층 간 공분산을 포함한다. 무작위 층 추출 확률 $q_s$를 사용하면 $w_s/q_s$의 중요도 가중치가 필요할 수 있으며, 고정 층화 표본의 분산식과 혼동하지 않는다. 위 식은 기대값과 분산의 선형결합에서 유도한 것이며 기존 보고서 §2를 참조한다. 블록의 실무 근거: https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm ; https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 .

공유 baseline에서는 다음 항등식으로 기준판이 한 번만 관측된 의존성을 표현한다.

\[
\operatorname{Var}(D_i)=\sigma_0^2+\sigma_i^2-2\sigma_{0i},
\qquad \operatorname{Cov}(D_i,D_j)=\sigma_0^2-\sigma_{0i}-\sigma_{0j}+\sigma_{ij}.
\]

$\sigma_{ij}$는 같은 외생 세계의 두 비용 공분산(비용 단위 제곱). 후보 간 $D_i-D_j=C_j-C_i$에서 공통 기준이 상쇄된다. 따라서 독립 그룹에 적용하는 t/ANOVA를 그대로 붙이지 않는다. 공유 세계를 행, 팔을 열로 저장하고 쌍별 차이에서 표준오차를 구한다. RNG는 수요, 여행시간, 고장, 정비 지속시간, 정책 내부 난수 등으로 분리하고 스냅샷 부모와 스트림 위치를 함께 기록한다. 단순 동일 시드 숫자만으로 CRN이 제대로 정렬됐다고 선언하지 않는다. https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://anylogic.help/anylogic/stochastic/reproducible.html .

정시율은 내부 정의대로 $OTIF=N_{\text{due and closed on time}}/N_{\text{due}}$이며, 분모는 지평 내 기한 도래한 전체 작지 수(미완료 포함)다. 두 팔의 run 비율 차이는 100을 곱해 %p 단위로 보고한다. 실행별 평균과 작지별 합산 비율은 서로 다르므로 계약서에 하나를 고정한다. 비용 장부의 말단 미완료 지각료 0 문제는 내부 의심 사항으로, 고르기 전에 장부 버전을 정하거나 민감도를 함께 표시한다. 이 프로젝트 정의/버그의 외부 URL은 not found(00-PROJECT-BRIEF.md). 장부의 올바른 목적을 먼저 확인해야 한다는 관련 실무 근거: https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .

### 3.3 예산은 팔 평가 수와 독립 블록 수를 분리한다

완전 블록에서 후보 $k$개와 기준 1개를 $n$세계에서 계산하면 $B=(k+1)n$회. 동일 세계 기준 캐시를 재사용한 추가 비용은 후보 $kn$회이며 캐시 적중이 독립 표본을 늘리지는 않는다. 순차 탈락은 $\sum_i n_i$에 실제 기준판 실행수를 더해 기록한다. 시간 기준으로는 실제 총 CPU초 및 벽시계초, 실패와 재시도까지 분리한다. FlexSim 문서의 wall time/max solutions, Simio의 replication limit처럼 두 상한을 서로 바꾸어 쓰지 않는다. https://docs.flexsim.com/en/20.2/Reference/Tools/ExperimenterOptimizer/ExperimenterOptimizer.html ; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html .

## 4. 순위·선택 및 동시 추론: 벤더의 숫자를 우리 판정에 연결

### 4.1 95%라는 숫자가 의미하는 서로 다른 사건

\[
i^*=\arg\max_i\Delta_i,\quad
R=\Delta_{i^*}-\Delta_I,\quad
PCS=P(\Delta_I=\max_i\Delta_i),\quad PGS_\delta=P(R\le\delta).
\]

$I$는 무작위 선택 결과, $R$은 비용 단위/런의 선택 손실(regret), $\delta$는 같은 단위의 최소 구별 가치. 유일 최선이 2위보다 적어도 δ만큼 좋은 preference zone에서 PCS 보장을 요구하는 것이 고전적 IZ 설계다. PGS는 실제 최선과 δ 이내의 선택을 허용하는 별도 사건이다. 전체 동률이면 어느 팔을 골라도 참 최선이므로 정확 선택 실패율은 0; 그렇다고 개선 입증이 된 것은 아니다. 고전적 IZ와 PGS의 차이에 대한 공개 출판 정보: David J. Eckman & Shane G. Henderson (2021), ACM TOMACS 31(2), Article 7, https://doi.org/10.1145/3432754 . 비용 관점의 regret 관련 Stephen E. Chick & Yaozhong Wu (2005), Operations Research 53(5):867–878, https://pubsonline.informs.org/doi/10.1287/opre.1040.0187 . Simio 사용자 입력은 https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html .

| 95%가 붙은 값 | 수학적 사건 | 잘못된 대체 |
|---|---|---|
| 평균 CI | $P(\mu\in CI(X))\ge .95$ (반복 표본) | 다음 세계 95%가 구간 안에 있다 |
| 동시 CI | $P(\forall j:\theta_j\in CI_j)\ge .95$ | 각 팔 CI가 95%이면 자동 성립 |
| 통계적 tolerance interval | $P_X[P_Y(Y\in T(X))\ge p]\ge .95$ | 평균의 신뢰구간 |
| PCS/PGS | 반복된 선택에서 참 최선/δ-good 선택 | 개별 평균 CI의 신뢰수준 |
| 기준판 대비 확증 | 선택된 고정 승자의 새 표본에서 $H_0:\Delta_I\le m$ 오류 제어 | 다른 모든 후보보다 최고라는 증거 |

ISO 16269-6의 모집단 포함 비율 및 신뢰수준: https://www.iso.org/standard/57191.html ; Minitab family error 정의: https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/general-linear-models/ ; Simio 선택 기능: https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html .

### 4.2 독립 그룹용 Dunnett와 쌍 비교 보정

[벤더 기능/확립] Minitab의 일반선형모델 다중 비교는 기준 대조군에 대해 Dunnett, 모든 쌍에 대해 Tukey 등을 제공한다. JMP도 Dunnett, Hsu MCB, Bonferroni, Games–Howell을 사용 목적별로 구분한다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/general-linear-models/ ; https://www.jmp.com/en/statistics-knowledge-portal/inferential-statistics/hypothesis-testing/multiple-comparisons .

독립·정규·등분산 그룹의 전통적 Dunnett 통계량은

\[
t_i=\frac{\bar Y_i-\bar Y_0}{\sqrt{MSE(1/n_i+1/n_0)}}.
\]

$MSE$는 풀링된 잔차분산, $n_i$와 $n_0$는 각 독립 그룹 표본수, $t_i$는 무차원. 공통 기준 평균에서 유도된 통계량의 상관을 고려해 다변량 t 분포의 임계값 $c$를 정한다.

\[
P(\max_{1\le i\le k}|T_i|\le c)=1-\alpha.
\]

그러면 각 대비의 CI는 추정 차이 ± $c$×SE. MathWorks multcompare의 공식 설명 및 SciPy의 원전 Dunnett 구현과 가정: https://www.mathworks.com/help/stats/multiple-comparisons.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html ; Charles W. Dunnett (1955), JASA 50(272):1096–1121, https://doi.org/10.1080/01621459.1955.10501294 .

**경고:** TAKT의 공통 시드 블록은 SciPy의 독립 그룹 가정을 만족하지 않는다. 여러 그룹을 같은 기준과 비교하는 데 생기는 상관을 Dunnett가 처리하더라도, 그룹 사이의 CRN 의존성까지 일반적으로 처리하는 것은 아니다. 원 자료를 팔별 독립 배열로 넣지 말라. 선형 블록 모형에서 적합한 공분산과 자유도로 일반선형 대비를 구성하거나, 단순하고 검수 가능한 paired Bonferroni를 먼저 사용한다. R multcomp의 일반 선형 대비 문서: https://cran.r-project.org/web/packages/multcomp/refman/multcomp.html .

[확립, 가정 명시] 고정된 $n$개의 독립 세계에서 $D_{ib}$가 정규이면 개별 paired t 구간이 유효하다. $k$개 후보의 기준 대비 일측 동시 하한과 양측 구간은

\[
L_i=\bar D_i-t_{1-\alpha/k,n-1}S_i/\sqrt n,\qquad
CI_i=\bar D_i\pm t_{1-\alpha/(2k),n-1}S_i/\sqrt n.
\]

Bonferroni 합집합 경계는 팔 사이 독립성을 요구하지 않지만 각 주변 구간의 타당성을 요구한다. 가족을 모든 쌍으로 정할 때는 쌍 수 $k(k-1)/2$ 또는 일측 방향이 모두 필요한 경우 $k(k-1)$에 맞춰 오류를 나눈다. 자료를 보고 family나 반복 종료시점을 바꾸면 고정 표본 구간의 보장을 그대로 사용하지 않는다. Minitab 공식 계산 및 지정 논문의 CRN/Bonferroni 설명: https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/general-linear-models/ ; https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 .

[자체 계산] 후보가 32개면 기준 비교 32개, 후보끼리 무방향 비교 496개, 방향 대비 992개다. 단지 32개의 독립 5% 검정을 할 경우 적어도 한 번 거짓 양성이 생길 확률 $1-(1-.05)^{32}=80.63\%$. 실제 공유 기준판의 의존성이 있는 결과에 이 숫자를 그대로 적용해서는 안 되며, 합성 실험에서 별도 측정한다. 32개 기준 대비 일측 Bonferroni의 개별 오류는 .05/32=.0015625; 992개 방향 비교에서는 .05/992≈.0000504. 이는 정리의 산술 적용이지 산업 권장 반복 수가 아니다.

### 4.3 가능한 최선 집합과 δ-good 인증의 안전한 대안

Hsu MCB 기능은 비교대상을 관측 최대/최소가 아니라 나머지의 참 최선과의 차이로 추론하려는 도구다. 통계적으로 탈락하지 않은 후보와 실제 같은 후보는 구별한다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/anova/supporting-topics/multiple-comparisons/what-is-hsu-s-mcb/ .

우리의 간단한 구현은 모든 방향 차이 $\Delta_i-\Delta_j$에 대해 일측 하한 $L_{ij}$를 계산한다. 후보 $i$에 대해 어떤 $j$의 $L_{ji}>0$이면 i는 유일 최선이 될 수 없다는 증거로 사용할 수 있다. 또한

\[
\forall j\ne i:\quad L_{ij}\ge-\delta
\]

가 성립하면 동시구간의 유효 사건에서 후보 i는 δ-good이다. 유일 최선 인증을 요구하면 모든 $L_{ij}>0$. 어느 인증도 되지 않으면 잠정 1위와 경쟁 집합을 출력하되 인증을 보류한다. 이는 Bonferroni 동시 하한으로부터 직접 유도한 보수적 방법이며 KN 자체가 아니다. 기존 1995 논문 F. J. Matejcik & B. L. Nelson, Operations Research 43(4):633–640, “Two-Stage Multiple Comparisons with the Best for Computer Simulation”은 최선 대비 CI에 대한 두 단계 설계, B. L. Nelson & F. J. Matejcik, Management Science 41(12):1935–1945는 CRN과 IZ/다중비교를 결합한 두 절차를 다룬다는 출판사 초록을 재확인했다. https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 ; https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 . 본문의 수치표를 새로 검증하지 못했으므로 1995년 논문의 상세 PCS/반복 예산은 not found(기존 일반 보고서와 동일한 한계).

### 4.4 선택 편향과 새 시드 확인

[확립/유도] $I=\arg\max_i\widehat\Delta_i(S)$이고 각 추정이 고정 후보에 대해 불편하면

\[
E[\widehat\Delta_I-\Delta_I]
=E[\max_i\widehat\Delta_i]-E[\Delta_I]\ge0.
\]

이는 $E[\max_i\widehat\Delta_i]\ge \max_i\Delta_i\ge E[\Delta_I]$에서 성립한다. 독립 H를 사용하고 선택 I의 확증 평균이 조건부 불편하면

\[
E[\widehat\Delta_I(H)-\Delta_I\mid I]=0.
\]

다만 확증 자체를 통과한 경우만 모아서 평균하면 추가 조건부 선택 편향이 발생할 수 있다. 통과·보류 모두 기록한다. 일반 이론은 기존 X033에 있고 실무상 관측 사례는 §2.2의 20.798→21.045이다. 관련 자료: https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html ; https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; https://pubsonline.informs.org/doi/10.1287/mnsc.1050.0451 (James E. Smith & Robert L. Winkler, 2006, Management Science 52(3):311–322).

승자만 동결한 뒤 H에서 $L_H=\bar D_H-t_{1-\alpha_H,n_H-1}S_H/\sqrt{n_H}>m$이고 보호조건도 충족하면 채택한다. α_H는 일측 승인 오류 예산, $m$은 경제적으로 최소 의미 있는 비용 절감. 예를 들어 선택에 α_S=.025, 확증에 α_H=.025를 할당하면 두 오류 사건의 합집합은 각 보장이 실제 성립할 때 .05 이하로 상계된다. 이는 예시 배분이다. 단, R&S 오류와 보호조건의 가설 방향, 실패 판정, 여러 지표의 복합 구조를 먼저 정의하지 않으면 이 합계를 인증으로 사용할 수 없다. 복수 지표가 모두 통과해야 하는 고정 intersection-union 승인과, 여러 유리한 지표 중 하나만 선택해 통과시키는 합집합 승인은 서로 다르다. 본 보고서는 제약을 고정하고 선택 후 유리한 지표로 전환하지 않는 방식을 권고한다. 통계 다중비교 및 확인실험 실무 근거: https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/general-linear-models/ ; https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm .

## 5. 수치적 예산 계획 및 전이 한계

### 5.1 평균 정밀도와 선택 정밀도의 비용은 다르다

[확립/근사] 고정 표본 정규 근사에서 평균 CI 반폭 목표 $h$라면

\[
n\simeq (z_{1-\alpha/2}\sigma_D/h)^2.
\]

독립 블록의 paired 차이 표준편차 $\sigma_D$ 및 목표 반폭 $h$는 비용 단위/런. 다중 비교에는 $\alpha/k$ 등의 조정이 필요하다. 일측 기준 개선의 검정력 $1-\beta$에 대한 계획 근사는 참 이득 $\Delta>m$에서

\[
n_H\simeq \left(\frac{(z_{1-\alpha_H}+z_{1-\beta})\sigma_D}{\Delta-m}\right)^2.
\]

$\beta$는 해당 효과에서 놓칠 확률, 표본이 작거나 분산을 추정할 때는 t/모의 전력 분석으로 재산정한다. 두 식은 정규평균의 표준오차와 임계값으로 직접 유도한 계획식이다. 공통난수와 다중비교의 정밀도 설계 근거: https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/general-linear-models/ .

[자체 계산 예시] $\sigma_D=2$ 비용 단위/런, $\Delta-m=0.5$, 일측 $\alpha_H=.025$, 검정력 .8이면 $n_H=\lceil(1.96+.8416)^2(2/.5)^2\rceil=126$. 같은 효과에서 $\sigma_D=1$이면 32. 실제 분산은 not found. δ를 절반으로 줄이면 동일 분산과 임계값에서 필요한 반복이 약 4배가 되는 것은 위 식의 산술 결과다. 따라서 Simio의 10회 초기값이나 NIST의 3회 확인실험을 그대로 예산으로 승인하지 않는다.

### 5.2 공개 PCS와 표본 예산의 증거 경계

| 무엇을 찾았나 | 확인 수치 또는 not found | 전이 한계 |
|---|---|---|
| 상용 KN의 실습 반복 수 | 10회 초기, 100회 상한에서 3안 미해결 | 실제 산업 고객들의 반복 분포, 독립 검증된 PCS not found; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html |
| 제조 스케줄 사례 | 7개 규칙, 600회 초과, CI 반폭 1시간 | seed별 데이터·PCS 및 tail 검증 not found; https://www.simio.com/case-studies/simulation-model-risk-based-scheduling-tool-for-high-mix-and-low-volume-manufacturing-facility-with-sequence-dependent-setup-times |
| AnyLogic 공식 API 설정 | 80/90/95/98/99/99.9% 신뢰수준 | 특정 후보 선택 PCS가 아님; https://anylogic.help/api/com/anylogic/engine/ExperimentMultipleRuns.html |
| NIST 산업 확인실험 지침 | 적어도 3회 | mean/분산 추정과 예측 확인을 위한 최소 조언; 수십 팔 PCS와 별개; https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm |
| BMW/Škoda/Toyota/Hyundai 실제 배차 정책의 다수 후보 PCS, SEMI 정비 레버별 PCS 및 전체 계산 예산 | not found | 실물 결과로 일반화할 근거 없음 |
| 새 합성 시험 | §7의 10,000회 macro 반복에서 실제 PCS/오류, 지정 seed에서 새 H 효과 | 합성 세계에 한정; 상용 프로그램 성능 측정 아님 |

고장 손실의 희귀 꼬리나 강한 비대칭 출력에서는 적은 표본에서 분산 추정이 불안정하고, 짝 차이의 정규성 역시 보장되지 않는다. SciPy의 독립 Dunnett는 명시적으로 독립·정규·등분산을 전제한다. ISO 16269-6도 정규 및 연속분포의 비모수 방법을 구별한다. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html ; https://www.iso.org/standard/57191.html . 이는 곧 제조 시뮬레이션의 임의 heavy tail에 대하여 표준 도구가 보장을 준다는 뜻이 아니다. §7에서 모든 후보 평균이 같지만 한 후보만 희귀 대손실인 실제 반례를 계산했다.

[실무 제안] SEMI RAM 측정값이나 FMEA 우선도는 고장 스트레스 설계에 유용하나, 우선도 점수는 발생확률 $w_s$와 다르다. 실제 빈도는 장비 상태시간·작업량·관측 기간을 함께 기록해 별도로 추정한다. 위험 층을 의도적으로 많이 생성해도 모집단 효과 추정에는 실제 목표 확률을 사용한다. 확률 미상인 층은 conditional stress 결과로 별도 보고하며, 평균 개선 주장에 임의 빈도를 넣지 않는다. 근거: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://webstore.iec.ch/en/publication/26359?trk=article-ssr-frontend-pulse_little-text-block .

안전 제약에서 표본 내 위반 0회는 위험 0%의 증명이 아니다. 독립 Bernoulli 세계 $n$개 중 위반 0회일 때 단측 exact upper bound는 $u=1-\alpha^{1/n}$. 예컨대 .05에서 80개 무위반이면 3.68%이며 1% 이내를 확인하려면 299개 이상의 무위반 독립 세계가 필요하다(자체 계산). 단, 위험 조건이 설계상 항상 충족되어야 하는 법규라면 확률적 합격률을 법규 위반 허용으로 바꿔서는 안 된다. 이항 구간 구현: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html ; https://docs.scipy.org/doc/scipy-1.13.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html .

## 6. 공개 절차·벤치마크 구현 및 검수 방법

학술 원전 코드(PR S, SimOpt 등)의 상세 비교는 기존 보고서 §6에 이미 있다. 이번에는 현장 도구의 비교 검수와 새 공개 구현을 추가한다.

| 도구/저자/연도(확인 범위) | 재현 가능한 기능 또는 예제 | 적용/검증 한계 | URL |
|---|---|---|---|
| Simio, Smith & Sturrock 2024/2025 공개 7판 ch.5/9 | KN add-in, Subset Selection, OptQuest, 사용자가 재현할 수 있는 교재 모델/절차 | 교재의 25안/100반복 결과를 비교 체크; 상용 알고리즘 소스 및 독립 PCS not found | https://textbook.simio.com/SASMAA7/ ; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html |
| Simio Workbook 6판 | 9안 재고 실습, KN, OptQuest, 다목적 제약 | 운영자가 직접 해 볼 실무 비교 예제; 저자/판의 날짜 및 실제 PCS는 이 장의 확인 범위에서 not found | https://textbook.simio.com/Workbook6/inventories-supply-chains-and-optimization.html |
| Kotlin Simulation Library (KSL), Manuel D. Rossetti의 공개 저장소 | 여러 시뮬레이션 결과의 MCB, paired differences 및 screening 설명; GPL-3.0 | 공개 교재의 MultipleComparisonAnalyzer는 사용자가 δ를 지정하는 형태이며 PCS/분포를 자체적으로 가정하지 않는다고 설명. 임의 δ만 입력해 통계적 coverage가 생긴다고 해석 금지. 코드와 라이선스 검토 후 독립 비교기 사용; 실제 실행 not found | https://github.com/rossetti/KSL ; https://rossetti.github.io/KSLBook/05-Chapter5.html |
| R multcomp, Hothorn/Bretz/Westfall (2008), Biometrical Journal 50(3):346–363 | glht, 일반 선형 가설, 동시 CI·검정, 예제. 공개 매뉴얼에서 모델 계수/공분산과 대비를 확인 가능 | block 또는 cluster 모형과 분산 구조를 별도로 정확히 지정해야 함. 현재 보고서에서 R 패키지는 실행하지 않음 | https://cran.r-project.org/web/packages/multcomp/refman/multcomp.html ; https://doi.org/10.1002/bimj.200810425 |
| SciPy stats.dunnett, 원전 Dunnett 1955 JASA | 단일 단계 기준 대조군 다중 비교, adjusted p-value/CI | 독립 그룹 전용 비교 기준. paired CRN 자료의 검수에는 paired 차이 구현을 사용 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html |
| SciPy stats.binomtest / beta / t | 정확 이항 CI와 임계값 계산; 본 보고서의 독립 합성 audit에서 t, beta 실행 | 계산이 정확해도 입력 독립성·오류 사건 정의가 옳아야 함 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html ; https://docs.scipy.org/doc/scipy-1.13.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html |
| PRS, 공개 GSP/KT/FBKT 소프트웨어 | Java/Python 병렬 R&S | 기존 보고서에서 이미 소개, 이번에는 비교 대상으로만 유지. 라이선스/실제 실행/CRN 호환 확인 not found | https://github.com/simulation-optimization/PRS |
| SimOpt, Eckman/Henderson/Shashaani, 2023 INFORMS Journal on Computing | 시뮬레이션 최적화 실험 테스트베드 | 기존 보고서에서 이미 소개, 구현 비교용. 실제 TAKT adapter 및 이번 채팅 실행 not found | https://github.com/simopt-admin/simopt ; https://doi.org/10.1287/ijoc.2023.1273 |

검수 단계(권고): (a) 개별 mean/paired variance를 분석기와 소수 손계산으로 대조, (b) 다중비교 대비 방향과 임계값 일치, (c) 고정 후보군의 유효 seed와 실패·중도탈락 원장 확인, (d) 진실을 갖는 모형에서 PCS/PGS 및 확증 오류율을 독립 macro 반복, (e) 같은 입력을 벤더 프로그램에 넣어 재현할 때는 버전과 설정 및 결과를 함께 보관. 실무 사례의 model file로 벤더 결과를 실제 실행·검증하는 것은 not found. 현재 채팅의 검증은 공개 SciPy 기반 자체 기준 구현이다.

## 7. 별도 합성 실험 — 상위 N 강제 축소, 새 시드와 희귀 고장

### 7.1 실험 조건과 알고리즘

[자체실험] 벤더 교재의 10회 초기 반복과 수동 상위안 축소에서 착안했다. 기존 X033 합성 실험과 독립된 root 730330–730334를 사용. Python NumPy 2.3.5, SciPy 1.17.0. 각 셀 10,000번 독립 macro 반복, 후보 32개와 기준 1개. 진실을 알고 있는 대용 모형이며 Simio/OptQuest/KN을 실행한 것이 아니다. 생성식은

\[
D_{ib}=\mu_i+\epsilon_{ib}-\epsilon_{0b}, \quad
\epsilon_{ib}\overset{iid}{\sim}N(0,1).
\]

$D$는 합성 비용 개선 단위/런. $\epsilon_0$ 공유로 서로 다른 개선 추정치의 상관은 .5, 각 $D_i$ 분산 2이며 후보 간 차이 분산 2. $\delta=.5$. 모든 표본의 참 평균은 아래와 같다.

| 셀 | 참 평균 |
|---|---|
| equal | 전 후보 0 |
| near | 1번 +.1, 나머지 0 |
| gap | 1번 +.5, 나머지 0(IZ 경계) |
| clear | 1번 +.7, 나머지 0(δ 초과) |
| rare | 모두 0; 단 1번에 $1-200B_b$ 추가, $B_b\sim Bernoulli(.005)$, 평균 0 |

rare는 참 평균 0인 후보가 거의 모든 세계에서 +1을 얻되 확률 .005에서 −199를 추가로 받는 합성 고장이다. 해당 후보의 분산은 정규항의 2와 충격 분산 $200^2(.005)(.995)=199$의 합인 201. 정상성 가정 밖인 혼합분포로 일부 세계에 큰 손실이 숨어 있는 경우다. 실제 고장률·손실값이 아니라 반례용 임의 숫자다. H 80세계에서 희귀 충격이 한 번도 발생하지 않을 확률은 $.995^{80}\approx 0.670$. 새 시드 자체가 꼬리를 관측해 줄 보장은 없음을 보이기 위한 모형이다.

| 절차 | 선택 규칙 | 승인 규칙 | 개념상 총 평가 예산(기준 포함) |
|---|---|---|---:|
| A (나이브) | 10개 공유 블록에서 32개 중 최고 평균 | 동일 표본 일측 t, α=.05 | 33×10=330 |
| B (강제 축소) | 10블록에서 상위 4개 강제 유지; 새 40블록으로 4개 중 최고 | 고정 승자만 새 H 80짝, α_H=.025 | 330+5×40+2×80=690 |
| C (전체) | 별도의 80블록에서 전체 32개 중 최고 | 고정 승자만 새 H 80짝, α_H=.025 | 33×80+2×80=2,800 |

B의 상위 4개는 본 보고서의 고정 휴리스틱이지 Simio Subset Selection이 아니다. C는 추가 진단으로 모든 방향 대비 992개의 일측 paired Bonferroni 하한(α=.025)을 구해 δ-good 인증 여부도 기록한다(이 인증이 없는 때에도 실험에서 잠정 최고는 선택하므로 인증 결과와 승인 결과는 다르다). A도 비교용으로 새로운 H 추정치를 계산하지만 A의 승인에는 사용하지 않는다. 아래 벡터화 구현은 재현과 공정한 audit 비교를 위해 B 단계 및 H에서도 전체 배열을 생성하고 선택된 값만 사용한다. 따라서 표의 예산은 실제 현장 구현에서 선택된 팔만 호출할 때의 횟수이며 이 합성 배열의 물리 연산 횟수와 다르다. 동일 macro 내 세 절차가 같은 H 세계를 공유하지만 각 절차의 S/E와 H는 독립이고, 절차 비교 간 의존성을 무시하지 않는다.

프로젝트 내부 79초/평가를 그대로 순차 적용하면 A 약 7.24시간, B 약 15.14시간, C 약 61.44시간(자체 산술; 공개 URL not found). 이 숫자는 오프라인 계산 계획 비교이며 실제 엔진 속도/병렬 자원 또는 120초 온라인 평가를 보장하지 않는다.

### 7.2 실제 실행 결과: 선택, 승인, 편향

아래 %의 분모는 각 셀 10,000 macro 반복 전체다. PCS는 동률 포함 실제 참 최선 선택률; PGS는 1−$P(R>\delta)$; 거짓 승인은 선택한 후보의 참 개선이 0 이하인데 승인한 사건의 무조건부 빈도다. 승인율과 구분하며, 정확 최선이 아닌 0.1 차이 선택은 near에서 δ-good이다. bias는 선택 추정량−참 평균의 반복 평균(합성 비용 단위/런).

| 셀 | 절차 | PCS % | PGS % | 승인 % | 거짓 승인 % | 선택 bias | 독립 H bias |
|---|---|---:|---:|---:|---:|---:|---:|
| equal | A | 100 | 100 | 36.64 | 36.64 | .6626 | −.0004 |
| equal | B | 100 | 100 | 2.28 | 2.28 | .1642 | −.0003 |
| equal | C | 100 | 100 | 2.30 | 2.30 | .2293 | −.0012 |
| near | A | 5.93 | 100 | 36.54 | 34.11 | .6565 | −.0004 |
| near | B | 8.71 | 100 | 2.84 | 2.12 | .1603 | −.0027 |
| near | C | 14.82 | 100 | 3.88 | 2.32 | .2216 | .0009 |
| gap | A | 33.62 | 100 | 43.29 | 25.89 | .5643 | −.0010 |
| gap | B | 63.24 | 100 | 56.27 | .72 | .0676 | −.0009 |
| gap | C | 98.31 | 100 | 86.34 | .03 | .0073 | −.0012 |
| clear | A | 55.58 | 55.58 | 51.08 | 18.24 | .4291 | .0000 |
| clear | B | 83.27 | 83.27 | 83.14 | .44 | .0248 | −.0002 |
| clear | C | 99.96 | 99.96 | 99.31 | 0 | −.0011 | .0003 |
| rare | A | 100 | 100 | 67.02 | 67.02 | 1.0118 | .0066 |
| rare | B | 100 | 100 | 50.21 | 50.21 | .7820 | −.0037 |
| rare | C | 100 | 100 | 45.05 | 45.05 | .7435 | −.0134 |

모든 수치는 아래 재현 코드로 실제 계산한 것으로 공개 외부 데이터는 아니다. 사용한 t와 beta 함수의 공식 참고: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/general-linear-models/ .

별도 확인:
- B의 첫 10블록에서 참 최선 1번이 상위4에 없었던 비율: near 79.67%, gap 34.90%, clear 16.54%. 그 뒤 아무리 정확한 평가나 H를 해도 제거된 최선은 복구되지 않는다.
- C의 δ-good 동시 하한 인증 횟수: equal 111, near 166, gap 7,141, clear 9,811, rare 6,667 / 각 10,000. 잘못된 δ-good 인증은 이 다섯 셀에서 0회였으나 rare의 참 평균은 모두 동일하므로 δ-good이 무조건 맞는 셀이다. rare에서 인증률이 높아진 것을 heavy-tail 보장의 입증으로 오해하지 않는다. 참 최선에 크게 뒤지는 rare 팔을 포함한 별도의 stress suite가 필요하다.
- H 추정량의 평균 bias는 0에 가깝지만 rare의 거짓 승인율은 크게 높다. 평균 추정의 불편성과 신뢰구간의 coverage는 별개의 성질이다.
- gap에서는 2위도 δ 이내로 정의했기 때문에 PGS=100%인 동시에 PCS가 낮을 수 있다. 이는 데이터 오류가 아니라 두 기준의 정의 차이이다.

### 7.3 상한 초과 절차 기각 — 단순 성공률이 아니라 오류율의 CI

출시 검수용 오류 상한 5%를 가정했다. equal/rare의 거짓 승인, gap/clear의 정확 선택 실패, clear의 δ-bad 선택을 A/B/C 각각 검사하여 15개 audit cell을 구성했다. (A에는 실제 H 승인 대신 동일 표본 승인.) C의 표본 n과 오류 상한은 본 보고서에서 정한 시험 설정으로, C가 수학적으로 모든 모형에서 해당 상한을 보장한다고 선언한 것은 아니다.

오류수 $x$와 독립 macro 반복 $N$에서 $\widehat p=x/N$. 15개 셀에 대한 동시에 보수적인 양측 Clopper–Pearson 경계는 꼬리 $a=.05/(2\times15)$를 사용:

\[
L=Q_{\mathrm{Beta}(x,N-x+1)}(a),\quad
U=Q_{\mathrm{Beta}(x+1,N-x)}(1-a)
\]

$x=0$일 때 $L=0$, $x=N$일 때 $U=1$. $Q$는 beta 분포 분위수. $L>.05$이면 해당 상한 주장을 기각, $U\le.05$이면 해당 셀 통과, 나머지는 미결. 이항 CI의 근거 Clopper & Pearson (1934), Biometrika 26(4):404–413 및 SciPy 공식 exact 설명: https://docs.scipy.org/doc/scipy-1.13.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html . 가족 조정은 위 §4의 Bonferroni. 서로 겹치는 사건의 audit에 대해서도 합집합 상계는 사용할 수 있다.

| 오류 셀 | A: 오류수 / 동시 CI % / 판정 | B: 오류수 / 동시 CI % / 판정 | C: 오류수 / 동시 CI % / 판정 |
|---|---|---|---|
| equal 거짓 승인 | 3664 / [35.23,38.07] / 기각 | 228 / [1.87,2.75] / 통과 | 230 / [1.88,2.78] / 통과 |
| rare 거짓 승인 | 6702 / [65.63,68.39] / 기각 | 5021 / [48.74,51.68] / 기각 | 4505 / [43.59,46.52] / 기각 |
| gap 정확 선택 실패 | 6638 / [64.98,67.76] / 기각 | 3676 / [35.35,38.19] / 기각 | 169 / [1.34,2.10] / 통과 |
| clear 정확 선택 실패 | 4442 / [42.96,45.89] / 기각 | 1673 / [15.65,17.85] / 기각 | 4 / [.005,.141] / 통과 |
| clear δ-bad 선택 | 4442 / [42.96,45.89] / 기각 | 1673 / [15.65,17.85] / 기각 | 4 / [.005,.141] / 통과 |

동일 clear 오류가 두 정의에서 일치해 중복 셀로 계산되었으며 가족 조정은 그만큼 보수적이다. near의 정확 선택률을 95% 조건으로 기각하지 않았다(IZ preference zone 밖). C가 몇 개 정규 셀을 통과했어도 rare의 승인 오류는 기각되므로 모든 운영조건에 대한 단일 통과 스탬프를 부여하지 않는다. 실제 배포에는 모델 버전별로 독립한 검수 suite를 구성하고, 불합격 분석을 보고 튜닝했으면 새로운 출시 판정 suite에서 재검증해야 한다.

### 7.4 독립 seed로 실제 승자 1개의 확증 예

[자체실험] 앞의 10,000회 macro suite에 사용하지 않은 별도 roots 730380–730382. 전체 후보 32개를 80개 선택 블록에서 평가한 뒤 승자와 기준만 새로운 80쌍에서 평가. $m=0$, α_H=.025 일측 하한은 양측 95% CI의 하한과 같다.

| 진실 | 선택 후보 ID(1부터) | 선택 개선 | 새 H 개선 | H 양측 95% CI | 승인 |
|---|---:|---:|---:|---|---|
| equal | 7 | .23203 | −.18136 | [−.44667,.08395] | 보류 |
| near | 10 | .24666 | −.11921 | [−.46253,.22412] | 보류 |
| clear | 1 | .56351 | .76113 | [.43901,1.08326] | 승인 |

이 세 번은 보장 추정용 표본이 아니라 하나의 실제 선택-확증 흐름을 보이는 예시다. clear는 기준 대비 개선의 증거이며 32개 중 유일 최선 인증과는 구분한다.

### 7.5 알려진 희귀 고장 확률을 사용하는 층화 확증의 추가 검산

[자체실험] rare 셀을 대상으로 별도 root 730390, 전체 32안 80개 선택 블록, 확증에서도 전체 80개를 쓰되 정상층 64, 희귀층 16의 독립 세계로 강제 할당. 모집단 확률은 합성 진실인 .995/.005를 그대로 사용한다. 후보1의 층별 개선평균은 +1과 −199이므로 가중 진실은 0; 다른 후보도 0. 층별 정규 paired 차이에서 $\alpha_H/2=.0125$의 일측 t 하한을 만든 후

\[
L_H=.995L_{\mathrm{normal}}+.005L_{\mathrm{rare}}
\]

로 결합한다. 두 층의 주변 하한이 동시에 유효한 사건에서 총 기대 개선 하한도 유효하다. 이 접근은 외부 분포의 정확한 가중치가 주어졌다는 강한 가정하에서 보수적이다. 결과: 10,000회 중 거짓 승인 119(1.19%); 개별 양측 95% exact CI [0.987%,1.422%]; H 평균 bias −.00055. 이 별도 추가 시험의 CI는 앞 15개 audit 가족과 별개이며 통합 동시 승인 주장을 하지 않는다. 현장 희귀 확률을 모르거나 층 내 손실도 heavy-tail이면 이 보장을 이전하지 않는다. 특히 미관측 고장 유형은 가중치를 임의로 0으로 놓지 않는다.

### 7.6 재현 코드 — 실제 실행한 합성 시험

아래는 주 실험에 사용한 코드이며 출력은 §7.2~7.3의 표와 일치한다. 숫자 및 모형의 출처는 자체 계산, 계산법 공식 참고는 https://docs.scipy.org/doc/scipy-1.13.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html .

~~~python
import numpy as np
import scipy
from scipy.stats import t,beta

R=10000; k=32; n0=10; n1=40; n2=80; nh=80; delta=.5; ah=.025
def bounds(x, R, tail=.025):
    return (beta.ppf(tail,x,R-x+1) if x else 0,
            beta.ppf(1-tail,x+1,R-x) if x<R else 1)

def run(case, seed):
    g=[np.random.default_rng(x)
       for x in np.random.SeedSequence(seed).spawn(5)]
    mu=np.zeros(k)
    mu[0]={'equal':0,'near':.1,'gap':.5,'clear':.7,'rare':0}[case]
    def draw(r,n,b):
        z=r.normal(size=(b,n,k+1))
        d=z[:,:,1:]-z[:,:,:1]+mu
        if case=='rare':
            d[:,:,0]+=1-200*(r.random((b,n))<.005)
        return d
    out=np.zeros((3,10))
    for start in range(0,R,100):
        b=min(100,R-start); ix=np.arange(b)
        a=draw(g[0],n0,b); am=a.mean(1)
        top=np.argsort(-am,axis=1)[:,:4]
        s=draw(g[1],n1,b); sm=s.mean(1)
        c=draw(g[2],n2,b); cm=c.mean(1)
        ws=[am.argmax(1),top[ix,sm[ix[:,None],top].argmax(1)],cm.argmax(1)]
        ds=[a,s,c]
        h=draw(g[3],nh,b)
        for j,(w,d) in enumerate(zip(ws,ds)):
            sel=d[ix,:,w]; avg=sel.mean(1); truth=mu[w]
            hs=h[ix,:,w]; hm=hs.mean(1)
            hold=hm-t.ppf(1-ah,nh-1)*hs.std(1,ddof=1)/np.sqrt(nh)>0
            naive=avg-t.ppf(.95,d.shape[1]-1)*sel.std(1,ddof=1)/np.sqrt(d.shape[1])>0
            app=naive if j==0 else hold
            bad=mu.max()-truth>delta+1e-12
            exact=truth==mu.max()
            cert=np.zeros(b,dtype=bool)
            if j==2:
                dif=sel[:,:,None]-d
                L=dif.mean(1)-t.ppf(1-.025/(k*(k-1)),n2-1)*dif.std(1,ddof=1)/np.sqrt(n2)
                cert=np.all(L>=-delta,axis=1)
            out[j]+=[exact.sum(),bad.sum(),(app & (truth<=0)).sum(),
                     app.sum(),np.sum(~np.any(top==0,axis=1)),
                     np.sum(avg-truth),np.sum(hm-truth),cert.sum(),
                     np.sum(cert & bad),np.sum(~exact)]
    return out

print('numpy',np.__version__,'scipy',scipy.__version__)
res=[]
for i,case in enumerate(['equal','near','gap','clear','rare']):
    a=run(case,730330+i); res.append(a)
    print(case)
    for j,v in enumerate(a):
        print(j,[int(x) for x in v[:5]],np.round(v[5:7]/R,4),
              [int(x) for x in v[7:]])
# 15 pre-defined audit comparisons
for i,metric in [(0,2),(4,2),(2,9),(3,9),(3,1)]:
    for j in range(3):
        x=int(res[i][j,metric]); lo,hi=bounds(x,R,.05/(2*15))
        print('audit',i,metric,j,x,round(lo,5),round(hi,5),
              'reject' if lo>.05 else 'pass' if hi<=.05 else 'undecided')
~~~

추가 독립 확인 및 층화 검산 코드(별도 root 사용):

~~~python
import numpy as np
from scipy.stats import t,beta
R=10000; k=32; nh=80
for case,gap,root in [('equal',0,730380),('near',.1,730381),
                      ('clear',.7,730382)]:
    a,h=[np.random.default_rng(s)
         for s in np.random.SeedSequence(root).spawn(2)]
    mu=np.zeros(k); mu[0]=gap
    z=a.normal(size=(80,k+1))
    d=z[:,1:]-z[:,:1]+mu; w=d.mean(0).argmax()
    y=h.normal(size=(nh,2)); y=y[:,1]-y[:,0]+mu[w]
    m=y.mean(); se=y.std(ddof=1)/np.sqrt(nh)
    print(case,w+1,round(d.mean(0)[w],5),round(m,5),
          round(m-t.ppf(.975,nh-1)*se,5),
          round(m+t.ppf(.975,nh-1)*se,5))

a,h=[np.random.default_rng(s)
     for s in np.random.SeedSequence(730390).spawn(2)]
count=0; bias=0; n0=64; n1=16
for start in range(0,R,100):
    b=min(100,R-start)
    z=a.normal(size=(b,80,k+1)); d=z[:,:,1:]-z[:,:,:1]
    d[:,:,0]+=1-200*(a.random((b,80))<.005)
    w=d.mean(1).argmax(1)
    y0=h.normal(size=(b,n0,2))
    y0=y0[:,:,1]-y0[:,:,0]+(w==0)[:,None]
    y1=h.normal(size=(b,n1,2))
    y1=y1[:,:,1]-y1[:,:,0]-199*(w==0)[:,None]
    m=.995*y0.mean(1)+.005*y1.mean(1)
    L=.995*(y0.mean(1)-t.ppf(1-.025/2,n0-1)*y0.std(1,ddof=1)/np.sqrt(n0)) \
      +.005*(y1.mean(1)-t.ppf(1-.025/2,n1-1)*y1.std(1,ddof=1)/np.sqrt(n1))
    count+=(L>0).sum(); bias+=m.sum()
print('stratified',count,bias/R,
      beta.ppf(.025,count,R-count+1),beta.ppf(.975,count+1,R-count))
~~~

## 8. 지식베이스에 추가할 실무 검수 게이트

기존 보고서의 통계 원장과 중복되지 않도록, 이번에는 벤더처럼 선택 상태와 별도의 검수 승인 상태를 보이는 기능을 제안한다. 근거: https://www.simio.com/whitepapers/simio-intelligent-adaptive-process-digital-twin-optimization-and-experimentation ; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .

| 게이트 | 들어오는 증거 | 나가는 결과 | 막아야 할 상태 |
|---|---|---|---|
| G0 요구 합의 | 대상 모집단, 독립단위, 시뮬레이터·장부 해시, δ/m/α, 예산, 정보 집합 | approved_experiment_plan | 정의 없는 비용 % 개선 |
| G1 탐색 | 모든 시험 후보, 탐색 로그, 실제 예산 | candidate_family_frozen | 탐색 기록 삭제 또는 미래 정보 사용 |
| G2 선택 | 동결 S, 공통 seed manifest, paired 차이, 가능 최선 집합, 종료 사유 | selected_provisional / unresolved_set / exhausted | 강제 top-N을 전체 PCS로 표시 |
| G3 홀드아웃 | 선택자 고정 hash, 이전 미사용 H, 승인 기준, 독립 표본 | confirmed_against_baseline / not_confirmed / invalidated | same-H 차순위 탐색 |
| G4 절차 검수 | 합성 진실, 오류수·분모·동시 CI, 스트레스 셀 및 실패 | validated_for_declared_cells / rejected / inconclusive | heavy-tail 불합격 숨김 |
| G5 출시 | G3/G4, 실물 모델 적합성, 위험/경제 판정, 검수 서명 | 승인·보류·조건부 사용 | 한 모형에서의 개선을 실제 공장 확정 효과로 홍보 |

지식베이스에서는 다음 세 주장에 서로 다른 evidence_id를 부여한다: (1) "후보를 선택했다"; (2) "선택안이 기준보다 개선됐다"; (3) "절차의 오류율이 지정 범위에서 기준을 만족했다." 각 claim에 population_id, family_id, seed_manifest_id, sampling_unit, denominator, method_version, uncertainty_type, confidence_level, selection_budget, information_cutoff, external_validity_scope를 묶는다. VDI 요구사항과 NASA 신뢰성 개념을 옮긴 제안이지 실제 저장소 코드나 온톨로지의 현재 구현을 읽어 확인한 것은 아니다.

### 8.1 배차·정비의 화면 및 현장 운영 예

- 배차: 비용 단위/런의 절감, 정시율 %p, 위반 세계 비율 및 발생 횟수, 미완료 작지 수를 병렬 표시. 한 번의 장부 버전을 고정한 상태에서 경쟁 후보와 확증 승자를 구별한다.
- 정비: 먼저 FMEA식 고장 유형과 중대도·설비 상태 노출을 정의하고, 실제 120초 내 후보를 평가하는 전체 정책을 오프라인에서 비교. 물리 해결, 경제 계약, no-action/timeout을 서로 다른 상태로 기록. 발생확률이 알려지지 않은 희귀 스트레스 셀은 별도 분모를 보여 준다.
- 평균 CI/미래 결과 분포/동시 차이 CI를 별도 화면 항목으로 한다. 단순히 선택 점수에 '95%' 배지를 달지 않는다.
- 비용 차이가 δ 이내인지 판단하지 못하면 경쟁 집합과 보류 사유를 보여 준다. 사용자에게 개별 안을 추천해야 할 때는 사전 tie-break(낮은 추가비용/더 단순한 운영 등)를 정하고, 그것이 통계적 유일 최선은 아니라고 표시한다.

자료의 근거: https://www.jmp.com/en/statistics-knowledge-portal/inferential-statistics/hypothesis-testing/multiple-comparisons ; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm .

## 9. 조사 한계와 채택 전 결정해야 할 것

1. VDI 3633, ISO, IEC, ASTM, SEMI의 유료 전문 조항은 확인하지 못했으며 공개 발행자 설명을 사용했다. VDI 3633 Blatt 2/13은 확인 페이지의 초안 상태다. R&S를 의무화한 자동차/반도체 전용 표준, 정확한 산업 PCS 실측 분포, 법정 오류 기준: not found.
2. 지정 두 논문은 공식 출판사 서지/초록을 확인했다. 상세 원문 예제의 PCS/표본 예산 수치는 not found. 이를 기존 보고서에서 반복하거나 추정하지 않았다.
3. Simio 7판 HTML 및 벤더 사례, Minitab, SciPy, VDI, NIST 등의 공개 페이지를 열어 내용 확인. AnyLogic 직접 열람 일부 403, FlexSim 레거시 페이지 리디렉션, KSL 교재 직접 열람 cache miss(공식 검색 본문 및 저장소 설명은 확인). Simio Reference Guide PDF 및 WSC 사례 연결 PDF의 화면 조회를 시도했으나 실패했고, WSC 연결 PDF 내용도 다른 사례였다. 따라서 해당 PDF의 표를 근거로 삼지 않았다.
4. Simio/AnyLogic/FlexSim/PRS/KSL/R multcomp 자체를 설치·실행하지 않았다. 공개 코드 존재 및 기능 확인과 실제 검증을 구별한다. 현장 사례의 반복 수를 그대로 도입하는 것은 권고하지 않는다.
5. 자체 실험은 32개 팔, 고정 시드, 정상과 단일 희귀 혼합, 후보군의 강제 축소, 독립 홀드아웃을 검산했다. 순차 KN/GSP의 독립 구현이나 실제 TAKT 엔진, 정비 중단의 상관, 고장 유형별 배포 가중치 추정오차 및 실제 시간 제한을 시험하지 않았다. δ-bad rare 인증의 별도 대손실 평균 차이 셀은 아직 not found.
6. α=.025/.05, δ=.5, 후보 k=32, 10/40/80 반복 및 층 가중치는 조사자가 설정한 합성 조건이다. 실제 사업상 최소 개선, 법규 보호조건의 정의, 배포 모집단, 선택/확증/검수 예산, 보류 허용 여부는 프로젝트 소유자가 승인해야 한다.
7. 실무 근거의 수치(예: Simio의 10·100회, NIST의 3회, 600회 초과)는 서로 다른 목적과 사례의 수치이다. 동일한 신뢰수준이나 표본 수라도 독립단위와 대상 모수가 다르면 보장이 다르다. 수치가 부족한 항목은 not found로 남겼다.

## 10. 이 시각이 우리 프로젝트에 바꾸는 것 → 근거 URL

| 적용 권고 | 실무 의미 | 근거 URL |
|---|---|---|
| 요구·판정 계약을 실험 전에 봉인 | 데이터/모델/결과의 의도된 용도 및 평가 책임을 명시 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| 공유 기준판은 독립 세계 블록으로 관리 | 같은 시드/스냅샷을 별도 표본으로 세지 않음 | https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm ; https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://anylogic.help/anylogic/stochastic/reproducible.html |
| 탐색, subset, R&S, 승인 버튼 분리 | 상한 소진 시 경쟁 집합 또는 보류, top-N 휴리스틱의 보장 제한 | https://www.simio.com/whitepapers/simio-intelligent-adaptive-process-digital-twin-optimization-and-experimentation ; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html ; https://people.orie.cornell.edu/shane/ |
| 목적·IZ·예산·95%의 의미를 화면에 별도 표기 | 평균 정밀도/PCS/PGS/동시 CI/모집단 포함 비율 구별 | https://anylogic.help/api/com/anylogic/engine/ExperimentMultipleRuns.html ; https://www.iso.org/standard/57191.html ; https://doi.org/10.1145/3432754 |
| 독립 Dunnett를 CRN 원자료에 그대로 쓰지 않음 | paired Bonferroni 또는 적절한 블록 대비 구현 검증 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html ; https://cran.r-project.org/web/packages/multcomp/refman/multcomp.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/using-fitted-models/how-to/comparisons/methods-and-formulas/general-linear-models/ |
| 잠긴 새 시드에서 고정된 승자를 확증 | 선택 단계 성과와 독립 개선 추정을 분리, 차순위 재선택 금지 | https://www.itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; https://textbook.simio.com/SASMAA7/ch-advanced-modeling.html |
| 고장 위험·빈도·장비 지표 분리 | RAM/FMEA 기반 분류와 실제 가중치 출처, 희귀 꼬리 스트레스 검수 | https://webstore.iec.ch/en/publication/26359?trk=article-ssr-frontend-pulse_little-text-block ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.iso.org/standard/56183.html |
| 공개 구현으로 절차 검산 및 오류 상한 기각 | 오류수/독립 반복/동시 CI, 통과 범위를 제한; rare 불합격을 숨기지 않음(§7 자체실험) | https://github.com/rossetti/KSL ; https://cran.r-project.org/web/packages/multcomp/refman/multcomp.html ; https://docs.scipy.org/doc/scipy-1.13.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html ; https://store.astm.org/e1169-21r26.html |
