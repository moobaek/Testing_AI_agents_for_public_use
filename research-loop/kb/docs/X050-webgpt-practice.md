---
id: X050-webgpt-practice
question_id: X050
domain: quality-metrology-maintenance
source: webgpt-practice
title: 예방정비로 절단된 고장 데이터의 평가
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #27 — 정비 때문에 고장이 관측되지 않는 설비를 정상 표본으로 간주해 예지 모델을 과대평가하지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X050 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X050 현장 실무 · 표준 · 벤더 연구 보고서 — 예방정비가 고위험 설비를 먼저 제거할 때 예후 알고리즘의 검증 계약

조사일: 2026-11-28. 범위: 제조설비, 소모성 부품, 차량 및 유사 산업자산. 기존 일반 조사인 research-loop/results/X050/webgpt.md를 GitHub에서 직접 읽었다(기존 blob SHA ebabafe8bc3bc92a4a6940f52c0148064c345173). 기존 조사에 있는 반사실 예측 이론, Scania·광산 사례, Noot 등의 상세 수치, NASA 전체 목록을 반복하지 않고, 실제 정비업무·규격·상용 도구의 데이터 계약과 기존 조사에 없었던 운영 사례를 우선했다. 다만 질문의 필수 정의·수식과 두 지정 출처는 비교 가능성을 위해 최소한으로 다시 제시한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X050/webgpt.md .

근거 표기: **확립** = 공식 규격 공개 범위에서 확인된 사항, 명시한 가정하의 수학적 관계 또는 원자료에 보고된 사실. **통상/벤더** = 제품 문서나 산업 사례에서 확인되는 업무 방식이며 전 산업 채택률을 의미하지 않는다. **조건부/논쟁** = 검열기전, 외삽, 라벨 정의에 따른 판단. **제안** = TAKT에 적용할 시험·계측·판정 계약으로, 산업 규격의 의무나 실제 측정값이 아니다. **not found** = 이번에 확인한 공개 자료에서 해당 근거를 찾지 못함. 규격의 전문을 구매하지 않았으므로 공개 초록·공개 미리보기에서 확인되지 않은 조항을 의무사항으로 인용하지 않는다.

## 0. 결론: 예후 성능, 정비 실행 성과, 품질 계측 검증을 각각 인수해야 한다

현장에서 사용 가능한 예후 도구가 이미 고장확률을 정확히 보정해 준다고 가정하면 안 된다. 실제 CMMS/EAM에서는 달력·운전량·상태 경보로 작업지시를 발생시키며, 신뢰성 도구에서는 고장과 중도 관측종료(suspension)를 구별하고 Weibull/Kaplan–Meier/Cox 분석을 수행한다. 반도체 분야의 설비 상태·가용성·정비시간·생산성 계측은 SEMI E10/E79의 별도 업무 영역이다. 이 세 가지를 통합하여 무정비 반사실 고장 위험의 보정 점수까지 보증한다는 표준 또는 벤더의 공개 검증 계약은 **not found**. 근거: IBM Maximo https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-creating-preventive-maintenance ; Minitab https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/supporting-topics/basics/data-censoring/ ; MathWorks https://www.mathworks.com/help/predmaint/ref/covariatesurvivalmodel.html ; SEMI https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics .

이번 관점의 신규 발견:

| 발견 | 의미 | 출처 |
|---|---|---|
| ISO 13381-1:2025 제3판 | 예후의 입력·과정·사용자 요구를 공통화할 표준 기반이 있다. 예후·권고·사후 평가를 구별한다. | https://www.iso.org/standard/88029.html?browse=ics |
| ISO 14224:2016 | 장비·고장·정비 데이터의 분리 수집이 명시된다. 직접 비용이나 분석 방법 전체는 범위 밖이다. | https://www.iso.org/standard/64076.html |
| 실운영 이동식 작업장비: 658대, 12종 부품, 7,896개 기록, 부품별 검열률 74~96% | 높은 검열은 현실적인 시험 조건이다. 다만 이 수치는 예방정비만의 비율이 아니다. | https://www.nature.com/articles/s41598-022-12572-z |
| 실운영 선박 O-ring: 예방교체 기준 4,000 h에서 1,000 h로 변경 | 같은 종류의 장비도 정비정책 변경만으로 관측 고장 분포와 최적 정비주기 추정이 달라진다. | https://doi.org/10.3390/s22041432 |
| MathWorks 합성 FD001 예제의 마지막 예측점 RMSE 24.9944 cycles | 벤더의 작동 예제는 재현 가능한 시작점이지만 실운영 검열 평가가 아니다. | https://www.mathworks.com/help/deeplearning/ug/sequence-to-sequence-regression-using-deep-learning.html |
| SEMI E10/E79/E116 | 정비로 고장이 사라져도 정비 중 생산능력이 소모되는 사실을 상태별 시간 및 산출량으로 추적할 수 있다. | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |

**TAKT 권고(제안):** ① EAM 수준의 예측·경보·정비 결정·승인·실행·분해확인 로그를 만든다. ② 규격 및 벤더의 검열 입력 형식으로 기준 생존모형을 만든다. ③ 그 위에 별도의 조건부 IPCW 평가기를 두고 검열 없는 숨은 정답으로 인수 시험한다. ④ 설비 시간 상태와 실제 양품 생산량을 별도 계약으로 평가한다. ⑤ 위험도가 높은 자산의 미개입 확률이 0이면 그 영역의 무정비 예후 점수는 산출 불가로 남긴다. 이 조합은 제안이며 이를 한꺼번에 규정하는 공개 산업 규격은 not found.

## 1. 표준 지도: 현장에서 무엇을 규정하고 무엇을 규정하지 않는가

| 발행기관·판본 | 확인된 공개 범위 | X050 적용 해석(제안) | 확인된 한계 | 원문 URL |
|---|---|---|---|---|
| ISO 13381-1:2025, Prognostics — Part 1: General guidelines and requirements | 예후 개발·적용, 필요한 자료 및 과정, 사용자·공급자 공통 개념 | 고장 기준, 예측 시각, 예측 기간 및 미래 사용조건을 예후 명세로 버전 관리 | 조건부 IPCW 공식, 공통 Brier 합격선의 명시: not found | https://www.iso.org/standard/88029.html?browse=ics |
| ISO 17359:2018, General guidelines | 모든 기계에 적용 가능한 상태감시 프로그램의 일반 절차 | 상태감시 대상, 운전 상태, 측정 방법의 기준선을 고정 | 예방정비 정보성 검열을 보정한 예후 검증 조항: not found | https://www.iso.org/standard/71194.html |
| ISO 13374-1:2003, Data processing, communication and presentation | 상태감시·진단 정보 소프트웨어에 대한 일반 지침 | 센서 데이터 처리와 예후·정비 권고 사이의 인터페이스 분리 | 인과 추정·IPCW 구현 방법: not found | https://www.iso.org/standard/21832.html |
| ISO 14224:2016, Collection and exchange of reliability and maintenance data | 석유·석유화학·가스 산업의 설비·고장·정비자료와 고장원인, 결과, 자원, 정지시간 수집 | 제조업에 사건분류 구조를 차용하되 반도체의 의무 규격이라고 하지 않음 | 직접비용, 시험실·제조 시험 데이터, 분석·활용 방법 전반은 적용범위 밖 | https://www.iso.org/standard/64076.html |
| IEC 61649:2008, Weibull analysis | 시험·운영 중 수명, 사이클, 응력 등의 표본에서 신뢰성 분석의 해석적·그래프 방법 | censoring을 명시한 기준 Weibull 적합 및 확률출력 | 실제 PM 정책에 따른 누락 무정비 수명을 자동 식별하는 방법: not found | https://webstore.iec.ch/en/publication/5698 |
| IEC 60300-3-11:2009, Reliability centred maintenance | RCM을 이용한 고장관리 정책 개발, 다양한 산업 적용 | 기능고장 모드별로 점검·예방정비 정책을 나누고 정책 버전 저장 | 모델별 IPCW/Brier 합격 기준: not found | https://webstore.iec.ch/en/publication/1296 |
| SAE JA1011_202411, Evaluation Criteria for RCM Processes | 물리 자산 관리의 RCM 과정 평가 기준, 2024-11-05 개정 | 고장과 기능손실을 먼저 정의하고 정비 정책의 정당성 및 제약 기록 | 관측 전 제거 자산의 반사실 라벨 표준: not found | https://saemobilus.sae.org/standards/ja1011_202411-evaluation-criteria-reliability-centered-maintenance-rcm-processes |
| ISO 55001:2024, Asset management system requirements | 자산관리 체계, 자산의 성과·위험·지출의 균형 | 예후 정확도와 자산 관리 성과의 판단 계약 분리 | 산업 공통 RUL 오차·비용 합격값: not found | https://www.iso.org/standard/83054.html ; https://committee.iso.org/sites/tc251/home/projects/published/iso-55001.html |
| SEMI E10-0422 | 반도체 장비 RAM·이용률, 기본 설비 상태 및 실패·정비 지표 | 계획/비계획 정지, 생산 및 다른 상태에 머문 시간을 독립 계측 | 부품의 잠재 열화시간과 장비의 설비 상태가 동일하다는 규정은 아님 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| SEMI E79-0422 | 반도체 장비 생산성·OEE 계측 | 정비를 실제 생산 손실과 함께 비교 | 예후 알고리즘 통계 점수의 규격 아님 | https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity |
| SEMI E116, Equipment Performance Tracking | 모듈·장비의 자동 상태변화, 상태별 시간, 작업 차단 사유 보고 | 정비가 차지한 자원·시간을 예후 결과와 별도로 기록 | 무정비 고장 반사실 제공 규격 아님 | https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |
| ISO 22514-7:2026, Capability of measurement processes | 측정시스템·측정과정이 특정 측정 작업을 충족하는지 불확도 기반 검증 | 상태 센서와 독립 참조계측을 각각 검증 | 복잡한 다차원 센서에 동일 수치 기준을 기계적으로 적용하지 않음 | https://www.iso.org/standard/89276.html |
| AIAG MSA-4 (2010), Measurement Systems Analysis | 자동차 산업의 측정시스템 품질 평가 실무 매뉴얼 | 제품 편차와 검사기 오차를 분리하는 시험 설계 | 이번에 전문 미열람, 특정 GR&R 합격 기준의 원문 검증: not found | https://www.aiag.org/training-and-resources/manuals |
| ASTM E2862-23, Probability of Detection Analysis for Hit/Miss Data | 크기가 알려진 결함과 이진 검사결과로 특정 검사 조건의 검출확률 분석 | 검사의 선택·검출확률을 분리하여 실제 고장 라벨의 질 검증 | 일반 공장 예후 Brier 규격이나 예방정비 보정법 아님 | https://store.astm.org/e2862-23.html |

판본 주의: ISO 13381-1은 2025년 9월 발행 제3판, ISO 22514-7은 2026년 9월 제3판으로 2021판을 대체했다. SEMI E10/E79는 공개 상점에 0422판이 표시되며 2026-09-23의 개정 활동보고서 Doc 7521은 개선 제안이지 새로운 발행 규격이 아니다. 출처: https://www.iso.org/standard/88029.html?browse=ics ; https://www.iso.org/standard/89276.html ; https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/02b3ade5fabf203a88258eaa006f4d18%21OpenDocument ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity .

ISO 13381-1의 공개 미리보기에는 상태감시에서 문제 탐지, 원인 진단, 예후, 조치 권고, 사후 검토를 구별하고 이전 운전노출, 정비, 검사, 고장까지의 기록을 활용하는 방향이 제시된다. 공개 열람 가능한 데이터 요구사항도 설계 정보, 관측대상 모집단, 측정 파라미터, 고장 기준, 경보 및 정지 한계, 과거·현재·미래 운전/정비 상황을 열거한다. 따라서 조치에 의해 없어진 고장을 사후 경보 성능과 동일시하지 않는 것이 자연스럽다. 근거: https://standards.theiteh.com/catalog/standards/iso/4443924f-f0ad-4118-9fc4-d53a04f6d162/iso-13381-1-2025 ; https://www.iso.org/standard/88029.html?browse=ics . 마지막 문장은 적용 해석이다.

VDA/VDI에서 이 질문의 핵심인 예방개입 정보성 검열의 알고리즘별 비교 평가 및 IPCW·Brier 합격값을 직접 규정한 공개 원문: not found. SAE·IEC의 RCM 및 AIAG의 MSA는 각각 정비 정책과 계측 검증을 위한 참고이지 그러한 근거의 대체물이 아니다.

## 2. 실제 작업 흐름을 바탕으로 한 사건 정의 및 정보 계약

### 2.1 CMMS는 고장 예측기가 아니라 실제 정책의 기록원이다

IBM Maximo Manage 공식 제품 문서(버전 CD, 개별 페이지 발행연도 not found)는 누적계(운전시간·주행거리), 게이지(압력·진동·온도 등), 특성계(오일색 등)를 구별한다. 설정한 경보 한계 및 작업 한계에 따라 조치가 생성될 수 있으며, PM 작업은 달력과 사용량 중 하나 또는 둘 다로 발생할 수 있다. 정비 주기는 직전 작업의 예정 시작 시각 또는 완료 시각을 기준으로 설정할 수 있다. 작업지시는 경보를 해소하는 작업을 생성하는 과정이지 물리적 실패시각의 원자료라는 의미가 아니다. 출처: https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=module-meters ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=monitoring-condition-measurement-point-field-rules ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-creating-preventive-maintenance ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-defining-frequency-meter-based-preventive-maintenance ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-work-orders .

**현장형 사건 사전(제안)**: 한 자산에 여러 수리·교체가 가능하므로 asset_id만으로 수명을 연결하지 말고 component_installation_id를 둔다. 고장 정의는 부품·고장모드별로 사전 고정한다. 직접 기능손실과 제품 품질규격 위반, 상태경보, 교체는 서로 다른 코드다.

| 이벤트 | 판정/정보 시각 | 무정비 예후 채점에서의 처리 |
|---|---|---|
| ALARM | 경보 발행, 한계값 및 버전 | 관측 이력. 고장 아님 |
| INSPECT | 검사 시행, 결과가 이용 가능해진 시각, 장비/검사계획 ID | 실제 상태를 더 알게 됨. 검사만으로 검열하지 않음 |
| FUNCTIONAL_FAIL | 독립 기준에 의해 기능고장 확인 | 대상 고장 관측; 발생시간 불확실하면 구간 기록 |
| PM_DUE | 달력·계량 주기 도래 | 당시 알려진 정책 입력 |
| PM_APPROVAL | 조치 승인 시각, 정책 및 근거 | 이후 승인정보를 과거 예측에 역주입 금지 |
| PM_EXEC | 운전정지·탈거·수리·교체·재가동 시각 | 원래 수명 추적이 끝난 시점에 우측 검열; 이미 고장이 확인되었다면 고장 유지 |
| TEARDOWN | 탈거 후 독립 검사, 마모·결함량, 검사불확도 | 해당 시점 건강상태 참조; 미래 무정비 실패시각 아님 |
| GAUGE_CAL | 교정 전·후, 기준기, 불확도 | 센서 모델만 갱신; 부품의 물리적 나이를 자동 초기화하지 않음 |
| ADMIN_END | 관측창 종료·전송 중단·추적 상실, 사유 | 정비와 별개 검열 |
| RETURN_TO_SERVICE | 작업완료 및 가용 복귀 | 새 부품이면 새 설치 episode, 부분수리는 별도 상태전이 |

표의 참고 범위: ISO 14224의 장비·고장·정비 분류 https://www.iso.org/standard/64076.html ; ISO 13381-1의 예후 입력 https://www.iso.org/standard/88029.html?browse=ics ; IBM 경보 및 작업 생성 https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=module-condition-monitoring ; Minitab 검열 분류 https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/supporting-topics/basics/data-censoring/ . 이벤트 코드 및 시각 세분화는 제안이며 표준 원문 코드를 복제한 것이 아니다.

작업지시가 승인되었지만 실행 전인 자산을 바로 제거한 것으로 기록하면 잘못된 검열 시간이 된다. 반대로 정비를 위해 이미 운전을 중단하여 목표 부하경로가 바뀌었는데 탈거 완료까지 관측 중이라고 두면 목표 반사실에 불일치가 생길 수 있다. 목표 no-intervention이 처음 위반된 시점을 기록하고 승인, 운전정지, 제거를 모두 보관해야 한다(제안; 조건부 검열기전의 이론 참고 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; IBM 작업지시 문서 위 URL).

### 2.2 현장 이벤트에 매핑하는 예측 목표

시간 단위를 운전 h 또는 cycle로 지정한다. 달력시간은 정비 예약·생산능력 계산에 별도로 유지한다. s는 예측 발행 시점, u=s+h는 사전에 고정한 마감시점이다. h는 미래 기간이며 단위는 시간축과 동일하다. H_i(s)는 당시 실제로 이용 가능했던 센서값, 검사결과, 누적노출, 예정·승인 정비, 생산 스케줄, 알려진 인력·부품 가용성 등이다. 미래 교체 이유, 실제 검사 결과, 숨은 물리상태 또는 미래 센서·RUL을 입력할 수 없다. 이 정의는 ISO 13381-1 데이터 요구와 Maximo의 시간·계량·상태 조건을 TAKT 계약으로 옮긴 것이다. https://www.iso.org/standard/88029.html?browse=ics ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-creating-preventive-maintenance .

| 예측 대상 | 정의 | 예방교체가 발생하면 |
|---|---|---|
| 무정비 위험 r_i^0(s,h) | 예측시점 이후 정의된 예방개입을 하지 않을 때 u까지 원래 부품의 목표고장 확률 | 원래 수명은 우측 검열; 조건부 식별 필요 |
| 현 정책 첫 사건 F의 누적발생확률 | 현 정책에서 u까지 첫 사건이 고장일 확률 | 예방교체는 경쟁 사건 |
| 현 정책 작업량 | u까지 PM 또는 CM 작업이 필요한 확률/건수 | 예방정비가 관측된 목표 사건 |
| 정책 효과 | 유지/교체에 따른 비용·고장·양품량의 차이 | 개입 자체를 포함하여 시뮬레이션 |

공식 정비 정책의 고장 관리 및 자산 가치 목적: https://webstore.iec.ch/en/publication/1296 ; https://www.iso.org/standard/83054.html . 위 예측대상 분리는 적용 정의이며 반사실 식별 이론은 기존 보고서가 인용한 https://link.springer.com/article/10.1007/s10654-020-00636-1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ 에 근거한다.

예후 모형은 원래 부품을 교체하지 않았을 경우의 고장 위험을 높게 예측할 수 있다. 실제 정책이 이 부품을 교체하여 고장이 없었다면 그 위험이 틀렸다는 증거는 아니다. 동시에 교체 자체가 실제 고장을 피했다는 독립 증명도 아니다. 정보성 검열: 작업자가 고위험 자산을 우선 제거할 때 관측된 종료 사건의 분포가 목표 모집단과 달라지는 현상. 선택에 영향을 준 당시의 센서, 경보, 작업자 판단, 계획을 기록해야 하고, 관측되지 않은 판단이 남으면 통계 보정에 가정이 필요하다. 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; 실제 높은 검열과 집단혼합 문제 https://www.nature.com/articles/s41598-022-12572-z .

### 2.3 검사기 오차와 물리 고장의 분리: 표준에 따른 참조계측 계층

ISO 22514-7:2026은 특정 측정 작업에 필요한 측정능력 검증을 다루며 불확도 성분의 결합을 사용한다. ASTM E2862-23은 참 결함 크기가 정량화된 시편과 hit/miss 검사의 관계를 분석한다. 두 규격을 예후 모델에 그대로 적용하는 것이 아니라 독립 참조 라벨의 질을 점검하는 별도 계측 계층으로 사용한다. 출처: https://www.iso.org/standard/89276.html ; https://store.astm.org/e2862-23.html .

**제안 수식**(단순 선형 계측 모델과 독립 성분 가정):

$$z_{ij}=a_j x_i+b_j+\epsilon_{ij},\qquad y_i^{ref}=x_i+\epsilon_i^{ref}.$$

x_i는 실제 제품 특성 또는 부품 마모량, z_ij는 일상 계측기 j의 관측, y_ref는 독립 참조계측이다. 같은 단위를 사용하면 a_j는 무차원, b_j·epsilon·x·z·y_ref는 해당 물리 단위(예: µm, Pa, °C 차이 등)다. 참조계측도 오차가 있으므로 완전한 물리 진실과 구분한다. 독립 불확도 성분 u_j에 대해

$$u_c=\sqrt{\sum_j u_j^2},\qquad U=k u_c.$$

u_c는 결합표준불확도, U는 확대불확도, k는 선택한 무차원 포함인자다. 상관 성분이 있으면 공분산을 포함해야 한다. 이 식은 독립 성분인 특수 경우이며 ISO 22514-7의 모든 CMS/CMP 계산식이라는 뜻이 아니다. 근거 범위: https://www.iso.org/standard/89276.html ; 자동차 측정시스템 실무 참고 https://www.aiag.org/training-and-resources/manuals . 특정 반도체 설비의 독립 오차계수와 허용 비율: not found.

검출확률의 단순 적용:

$$POD(d)=P(D=1\mid d,\mathrm{inspection\ setup}),\quad \widehat{POD}(d)=\frac{\#\text{참 결함 d 그룹 중 검출}}{\#\text{참 결함 d 그룹 중 검사}}.$$

d는 독립 측정된 결함 크기(예: µm), D는 검출 여부(0/1). 이 비율은 구간별 기술통계이며 표준의 공식 전체 POD 회귀를 대신하지 않는다. ASTM E2862의 조건인 이진 검출, 정확하게 정량화된 결함 크기, 적절한 GLM 적합을 따로 확인해야 한다. https://store.astm.org/e2862-23.html .

검사 빈도가 달라지면 최초 발견 시간이 달라질 수 있으므로 마지막 독립 정상 확인 L과 첫 독립 고장 확인 R을 둘 다 저장한다. $L<T\le R$의 구간 검열과 실제 조치시각은 다르다. 상용 도구도 정확 고장, 우측, 구간, 좌측 검열을 구별한다. 출처: https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/supporting-topics/basics/data-censoring/ ; https://help.reliasoft.com/weibull/content/alta_data_types.htm .

## 3. 실제 도구의 지원 기능과 통계적으로 추가 구현할 부분

### 3.1 신뢰성/예후 소프트웨어 비교

| 도구 및 공식 문서 | 실제로 제공하는 기능(공개 확인) | X050에서 오용을 막는 조건 |
|---|---|---|
| Minitab Reliability/Survival | 정확 고장·검열 컬럼; 우측/임의 검열 분포 분석; 다중 고장모드; 적은 고장 또는 무고장 시 형상 가정을 사용하는 Weibayes | censoring flag는 어떤 이유로 제거됐는지를 알려주지 않는다. 형상 가정의 출처·민감도를 보고한다. | 
| ReliaSoft Weibull/ALTA | suspension을 마지막 비고장 관측시간으로 입력, 좌측·구간 검열 지원 | ALTA 예제는 가속 시험이지 상태 기반 현장 제거 검증 아님 |
| JMP Survival | 독립 경쟁원인별 생존분포 추정 및 다른 원인의 종료를 검열로 처리 | 독립 경쟁원인이라는 전제와 실제 현 정책의 누적발생확률을 혼동하지 말 것 |
| MathWorks Predictive Maintenance Toolbox | reliabilitySurvivalModel(수명분포), covariateSurvivalModel(비례위험), CensorVariable, predictRUL | censoring 입력은 개입 정책의 반사실 예후 평가를 보증하지 않음 |
| IBM Maximo Manage | 게이지/계량/달력 조건, 경보·작업지시 생성, 예정 정비 | 정책로그의 업무 원천. 실제 실행/독립 고장 확인/선택 확률을 추가 수집 |
| R pec | 시간별 Brier, 검열분포 추정, calibration, 재표집 검증 | 정적 검열 공변량 비교에 사용; 시변 정책확률의 순차곱은 별도 검증 |
| Python lifelines | CoxTimeVaryingFitter의 start/stop, id, event, 시변 weights_col | 가중치를 넣을 수 있다는 것만으로 올바른 IPCW 평가가 되지 않음 |

행별 출처(벤더/프로젝트 공식 문서, 개별 발행연도 미표시 페이지는 not found):
- Minitab: https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/how-to/nonparametric-distribution-analysis-right-censoring/before-you-start/data-considerations/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/how-to/nonparametric-distribution-analysis-arbitrary-censoring/before-you-start/data-considerations/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/supporting-topics/basics/reliability-analysis-with-few-or-no-failures/
- ReliaSoft: https://help.reliasoft.com/weibull/content/alta_data_types.htm
- JMP 19.1: https://www.jmp.com/support/help/en/19.1/jmp/competing-causes.shtml
- MathWorks: https://www.mathworks.com/help/predmaint/ref/reliabilitysurvivalmodel.html ; https://www.mathworks.com/help/predmaint/ref/covariatesurvivalmodel.html
- IBM: https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=module-condition-monitoring ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-creating-preventive-maintenance
- Thomas A. Gerds, CRAN pec version 2025.06.24, 2025-07-24 등록: https://cran.rstudio.com/web/packages/pec/ ; https://search.r-project.org/CRAN/refmans/pec/html/pec.html ; https://search.r-project.org/CRAN/refmans/pec/html/ipcw.html ; https://search.r-project.org/CRAN/refmans/pec/html/calPlot.html
- lifelines 0.30.3: https://lifelines.readthedocs.io/en/latest/fitters/regression/CoxTimeVaryingFitter.html .

공개 벤더 문서에서 X050와 같은 위험 기반 예방정비 환경에서 완전자료 진실 대비 보정 Brier 순위가 일치한다는 수치: not found. 도구의 기능 지원과 실제 고객의 사용 빈도·인수 결과를 구별한다.

### 3.2 생존우도: 벤더 입력 파일의 공통 표현

T_i^0는 원래 부품을 정의된 방식으로 계속 운전했을 때의 고장 시각, C_i는 그 경로의 개입/추적 종료 시각, Y_i=min(T_i^0,C_i), delta_i=1이면 고장 확인, 0이면 검열. 관측 당시 위험집합과 동시사건 처리 순서를 고정한다. t는 h 또는 cycle, f(t)는 밀도(단위 1/h 또는 1/cycle), S(t)는 생존확률, lambda(t)는 위험률(단위 1/time), theta는 모수.

조건부 비정보성 검열 가정하의 우도:

$$L(\theta)=\prod_{i=1}^n f_\theta(Y_i\mid X_i)^{\delta_i} S_\theta(Y_i\mid X_i)^{1-\delta_i}.$$

고장 데이터는 밀도, 검열 데이터는 해당 시점까지의 생존확률을 제공한다. 구간 고장의 우도는 $S(L_i)-S(R_i)$, 지연 진입 e_i가 있으면 진입까지 생존에 조건화하여 $S(e_i)$로 나눈다. NIST Engineering Statistics Handbook §8.4.1.2 https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; Minitab 입력 형식 https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/supporting-topics/basics/data-censoring/ ; IEC 61649 https://webstore.iec.ch/en/publication/5698 .

Weibull 기준 모델:

$$S(t)=\exp[-(t/\eta)^\beta],\quad \lambda(t)=(\beta/\eta)(t/\eta)^{\beta-1}.$$

eta는 척도(시간), beta는 형상(무차원). 동일 사용조건·해당 모델 가정에서 설치 후 s까지 생존한 자산의 h 기간 위험은

$$r(s,h)=1-S(s+h)/S(s).$$

벤더의 Cox 비례위험 대조식:

$$\lambda(t\mid x)=\lambda_0(t)\exp(b^\top x).$$

lambda_0는 기저위험률, b의 단위는 각 x 성분의 역수, b^T x는 무차원. 입력은 당시 알 수 있는 covariate이어야 한다. 근거: IEC 61649 https://webstore.iec.ch/en/publication/5698 ; MathWorks https://www.mathworks.com/help/predmaint/ref/reliabilitysurvivalmodel.html ; https://www.mathworks.com/help/predmaint/ref/covariatesurvivalmodel.html .

**실무의 특수 경우**: Minitab은 무고장 우측 검열 자료에 역사적 Weibull 형상값을 주고 MLE를 쓰는 Weibayes 절차를 설명한다. 문서 예에서는 무고장일 때 척도의 50% 하한을 추정값으로 사용하는 방법을 제시한다. 이는 정보가 없는 모수를 자동 복원하는 결과가 아니라 외부 형상 가정을 사용한 추정이다. 50%를 예후 서비스의 신뢰수준 또는 보편 기준으로 적용하지 않는다. https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/supporting-topics/basics/reliability-analysis-with-few-or-no-failures/ .

예방정비와 고장이 같은 관측 위험에 의존하면 단순 검열 우도만으로 무정비 생존분포를 식별한다는 보장은 없다. 생존 우도, 검열 모형, 평가기를 따로 버전 관리한다. https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

### 3.3 IPCW 및 시간별 calibration: 실무 입력 계약

다음 식은 일반 조사와 같은 기준을 유지하되 CMMS의 의사결정 이력과 대조할 수 있게 표시한다. $n_s$는 s에 추적 중이고 아직 대상 고장 또는 대상 예방개입이 없었던 설치 episode 수, u=s+h. $\hat r_i$는 s에 동결된 무정비 고장확률(0~1). G_i(v)는 s부터 v까지 해당 반사실에 맞춰 관측이 지속될 확률. 독립적인 행정 종료도 포함할 수 있다. 아래 식은 연속 시간 표기이고, tick 구현에서 개입이 고장판정 전이면 해당 tick의 관측 가능 확률에 그 결정까지 포함한다.

$$w_i^F(u)=\frac{\delta_i I(s<Y_i\le u)}{\widehat G_i(Y_i^-)},\qquad w_i^S(u)=\frac{I(Y_i>u)}{\widehat G_i(u)}.$$

분자 I는 조건의 지시함수, 두 w와 G는 무차원. 경계에서 고장 또는 관측완료가 포함되는 순서는 구현 규약으로 별도 명시한다. 검열되었고 u의 결과가 불명인 사례는 점수의 분자에 0을 기여하지만 원래 위험집합 분모에서는 제거하지 않는다.

결정 시점 k의 미개입 및 관측지속 조건부확률을 $a_{ik}=P(\text{계속 관측}\mid\text{직전 위험집합},H_i(k^-))$로 정의하면, 순차 정책 아래

$$\widehat G_i(v)=\prod_{s<k\le v}\widehat a_{ik}.$$

이산 결정이 없는 tick은 a=1(다른 검열이 없다면), 이 값은 실제 결정 이전 정보로 계산한다. 기록된 무작위 PM 선택확률이 있는 합성 실험에서는 예를 들어 a=1-p_PM을 이용할 수 있다. 별도의 추적손실이 있으면 그 선택과 사건 순서를 조건부 확률에 포함한다. 실제 CMMS의 결정론적 threshold 또는 사람 판단에는 이 확률이 원래 존재하는 로그 항목이라고 가정하지 않는다.

$$BS_{\rm IPCW}(s,h)=\frac1{n_s}\sum_i [w_i^F(u)(1-\hat r_i)^2+w_i^S(u)\hat r_i^2].$$

완전자료에서는

$$BS_0(s,h)=\frac1{n_s}\sum_i[I(T_i^0\le u)-\hat r_i]^2.$$

낮을수록 좋은 무차원 점수. 완전자료 BS는 [0,1], 비정규화 IPCW의 유한표본 추정량은 반드시 그 범위 안이라는 보장은 없다. Brier 적분평균의 계약은 $IBS=(h_b-h_a)^{-1}\int_{h_a}^{h_b}BS(s,h)\,dh$이며 h_a<h_b이고 시간 구간과 적분 grid를 사전 고정한다. pec의 crps/ibs 함수는 곡선 면적을 제공하므로 사용 버전의 적분 정규화와 TAKT 정의의 일치 여부를 단위시험한다. 출처: Gerds·Schumacher(2006), Biometrical Journal 48:1029–1040 https://pubmed.ncbi.nlm.nih.gov/17240660/ ; Gerds의 pec 공식 문서 https://search.r-project.org/CRAN/refmans/pec/html/pec.html ; https://search.r-project.org/CRAN/refmans/pec/html/crps.html ; Keogh·van Geloven(2024), Epidemiology 35:329–339 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ . 기존 보고서의 이론 원문을 최소 재사용했다.

현장용 calibration 표(제안): 예측 위험 구간 B_g에 속하는 모든 eligible 자산 수를 n_g라 하고

$$\bar r_g=\frac1{n_g}\sum_{i\in B_g}\hat r_i,\quad \hat o_g=\frac1{n_g}\sum_{i\in B_g}w_i^F(u),\quad \hat e_g=\hat o_g-\bar r_g.$$

$\bar r_g$는 평균 예측확률, $\hat o_g$는 Horvitz–Thompson식 보정 관측 위험, $\hat e_g$는 보정오차(확률 또는 100배하여 %p). 빈 구간은 NA. n_g를 실제 관측고장 수로 대체하지 않는다. 가중치가 불안정하면 추정 위험이 범위를 넘을 수 있어 정규화한 민감도와 함께 표시하되 추정값의 불안정을 숨기지 않는다. pec calPlot은 예측 위험에 대한 quantile/nearest-neighbor 방식, KM/Aalen–Johansen 또는 pseudo-value 방법을 제공한다. 이 함수가 시변 개입의 모든 조건부 가중을 처리한다고 가정하지 않는다. https://search.r-project.org/CRAN/refmans/pec/html/calPlot.html ; https://search.r-project.org/CRAN/refmans/pec/html/ipcw.html .

가중 진단의 정의(제안):

$$ESS=\frac{(\sum_i w_i)^2}{\sum_i w_i^2},\quad w_i=w_i^F+w_i^S.$$

분모가 0인 경우 정의되지 않는다. ESS의 단위는 유효 episode 수에 해당하며, 전체 n_s, 관측 실패 수, 실제 검열률, 위험구간별 G 최솟값·분위수·최대 가중치와 함께 보고한다. 무정비 경로 G=0이면 역확률 보정 불가능. 조건부 교환가능성(미기록 원인 없음), 일관성, 양의 확률 및 검열모형 타당성이 필요하다. 실제 산업에서 ESS 최소값, 허용 최대 IPCW, 예후 horizon별 보편 Brier 합격 수치: not found. 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; 구현 비교 https://search.r-project.org/CRAN/refmans/pec/html/ipcw.html .

### 3.4 현장에서 쓰는 경보 평가와 예후 평가의 차이

AWS의 과거 Amazon Lookout for Equipment 문서는 이상구간 시작·종료 두 timestamp를 라벨로 받았다. 종료는 최초 이상 인지 또는 정비 사건일 수 있다. 평가에서 라벨 내 이상을 발견한 이벤트 수, 라벨 밖 경보, forewarning time을 제공했다. 벤더 문서 예시는 이상 7건 중 6건 감지 및 감지된 6건의 평균 선행시간 32 h이다. 이는 문서의 설명용 예시이지 실제 고객 성과가 아니다. 출처: https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/labeling-data.html ; https://docs.aws.amazon.com/lookout-for-equipment/latest/userguide/view-model.html ; https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/evaluating-output.html .

이를 TAKT가 차용할 때의 정의:

$$Recall_{\rm labeled}=\frac{\#\text{정의한 창 안에서 경보된 라벨 사건}}{\#\text{평가 가능 라벨 사건}},\quad
Lead_{\rm detected}=\frac{\sum_{j\in D}(t_{\rm label,end,j}-t_{\rm alarm,first,j})}{|D|}.$$

D는 감지된 라벨 사건 집합. 첫 식은 무차원, 둘째는 h 또는 cycle. D가 비면 lead time은 NA. 단순 예에서 recall=6/7, 평균 lead=32 h이나 실제 미래 물리 고장까지의 시간이 아니라 라벨 종료까지의 선행시간이다. 미검출 사건을 평균 lead time 분모에서 제외한다는 사실을 따로 기록하고, 무라벨 경보를 물리적으로 거짓 양성이라고 단정하지 않는다. AWS는 미기록 정비, 운전상태 변화, 라벨 시간대 불일치, 센서 무결성 등의 확인을 권고했다. https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/improve-your-results.html .

주의: 이 서비스는 AWS 공식 종료 목록에서 2026-10-07 지원 및 서비스 종료로 확인된다. 신규 채택을 권하는 것이 아니라 과거 현장 평가 인터페이스의 문서화된 설계 사례로만 사용한다. https://docs.aws.amazon.com/general/latest/gr/full_shutdown_services.html?trk=article-ssr-frontend-pulse_little-text-block .

## 4. 실제 수치: 합성 데모, 실운영 fleet, 정책 민감도를 분리한다

### 4.1 벤더 합성 예제의 공개 예측 점수

MathWorks, R2026b 문서, Sequence-to-Sequence Regression Using Deep Learning. C-MAPSS FD001을 사용한 LSTM 튜토리얼. 100개 완전 훈련 궤적, 100개 부분 시험 궤적과 마지막 RUL 참값을 사용한다. RUL 목표를 150 cycles에서 상한 처리하고 시험 목표에도 같은 상한을 적용한다. 문서의 실행 예시는 마지막 관측점 RMSE 24.9944 cycles이다. 출처: https://www.mathworks.com/help/deeplearning/ug/sequence-to-sequence-regression-using-deep-learning.html .

$$RMSE=\sqrt{\frac1{100}\sum_{i=1}^{100}(\widehat R_{i,\rm last}-R_{i,\rm last}^{\rm clipped})^2}.$$

R과 Rhat은 cycles, 분모는 마지막 관측점 하나씩의 시험 엔진 수이다. 이 점수는 벤더 문서에 나타난 실행값이지 우리 재실행의 결과가 아니다. 150 상한을 둔 학습/시험 목표가 실제 원래 수명 전체의 회귀오차와 다르다. 자연수명보다 먼저 예방교체하는 현장 정책의 censoring rate와 IPCW 검증 결과: not found. 이 데모의 목적은 baseline 코드 재현이며 정확도 보증이 아니다.

MathWorks covariateSurvivalModel의 배터리 방전 예에서는 제조사, 부하, 온도를 포함한 비례위험 모형으로 30 h 사용 배터리의 RUL 예시 출력 38.332 h를 제시한다. 해당 훈련 예에는 censor variable이 없다. 따라서 이것도 검열된 실차 fleet의 실제 예측 오차나 교체 정책의 성능으로 인용할 수 없다. 출처: https://www.mathworks.com/help/predmaint/ref/covariatesurvivalmodel.html .

기존 일반 보고서는 Noot·Martin·Birmele(2025, International Journal of Prognostics and Health Management 16(2))의 인공 검열 학습 민감도(0/20/50/70/90% 및 FD별 RMSE)를 이미 조사했다. 본 관점에서는 표 전체를 반복하지 않는다. 무작위 학습 절단과 운영 정책의 정보성 시험 검열을 동일시하지 말아야 한다. https://doi.org/10.36001/ijphm.2025.v16i2.4260 ; https://papers.phmsociety.org/index.php/ijphm/article/view/4260 .

### 4.2 산업 운영 사례 A: 이동식 작업장비 부품의 높은 검열

Zhen Yang, Juho Kanniainen, Tomi Krogerus, Frank Emmert-Streib(2022), “Prognostic modeling of predictive maintenance with survival analysis for mobile work equipment”, Scientific Reports 12, 8529. 원문 https://www.nature.com/articles/s41598-022-12572-z ; https://doi.org/10.1038/s41598-022-12572-z .

| 관찰 항목 | 발표 수치·내용 | 해석 |
|---|---|---|
| 장비 수 | 658대 | 서로 다른 기계 |
| 선별 부품 유형 | 12종 | 전문가가 빈번히 교체되는 독립 부품을 선택 |
| 전처리 후 사건 기록 | 7,896개 = 658×12 | 고장/교체 관측과 우측 검열을 포함 |
| 부품별 censoring 비율 | 74~96% | 분모 각 부품의 658개 기록, 전체 예방정비 비율 아님 |
| 비모수 위험률 추정의 분석 끝 | 위험집합에 최소 10개가 남는 시점 | 논문이 사용한 muhaz의 설정, 산업 표준 최소값 아님 |

근거: 원문 전처리 절, Figure 5, 비모수 위험률 추정 절 https://www.nature.com/articles/s41598-022-12572-z .

연구는 설치일부터 첫 유지보수일까지의 기간을 사건의 대리로 사용하고, 첫 교체 이후 이력 및 모호한 좌측/구간 검열을 필터링했다. 실제 운전시간이 아닌 날짜 차이를 사용한 점과 작업 부하의 다양성이 제한이다. 저자들은 많은 검열 및 서로 다른 집단 때문에 KM 곡선의 말단과 모수모형 해석이 어려울 수 있음을 보고했다. 다양한 비모수 위험률과 Weibull/일반화 감마 등 적합을 비교했지만, 독립 검증된 제거 부품의 반사실 RUL을 확보한 것이 아니다. 원문 동일 URL.

X050의 변경(제안): 검열률 시험 상단을 적어도 90% 및 그 이상 상황까지 포함하여 지지 영역 소실을 확인한다. 이 연구의 74~96%는 장비 유형별 우측 검열 비율의 사례 근거이지 우리 공장의 PM 비율 또는 고장확률 보정 성능을 의미하지 않는다. 시간가변 위험 기반 검열에 따른 알고리즘별 Brier 보정 오차와 순위 역전 수치: not found.

### 4.3 산업 운영 사례 B: 실제 선박 엔진 O-ring 교체 정책의 변경

Antonio Sánchez-Herguedas, Angel Mena-Nieto, Francisco Rodrigo-Muñoz, Javier Villalba-Díez, Joaquín Ordieres-Meré(2022), “Optimisation of Maintenance Policies Based on Right-Censored Failure Data Using a Semi-Markovian Approach”, Sensors 22(4), 1432. 원문 https://doi.org/10.3390/s22041432 ; https://www.mdpi.com/1424-8220/22/4/1432/pdf?version=1645578942 ; 서지 https://pubmed.ncbi.nlm.nih.gov/35214334/ .

스페인 연안감시 선박의 디젤 엔진 냉각 crossover O-ring 실제 이력. 처음에는 4,000 운전 h 예방교체 정책(A)이었으나 1,000 h(B)로 변경했다. B에서는 대상 고장모드 7건, 예방정비 관련 조기 검열 25건, 1,000 h 예방주기 완료 87건을 표 3~4에 보고한다. 다른 고장모드 2건은 대상에서 제외했다. 그러므로 이 표에 기록된 대상 episode 119건을 기준으로 계산한 검열 비율은 (25+87)/(7+25+87)=112/119 ≈ 94.12%이다. 표의 관측시간은 운전 h이며 서로 다른 부품/수명 기록의 합계이지 119척이라는 뜻이 아니다. 수치 원문: 위 PDF p.5 Tables 3–4. PDF 스크린샷 시도는 cache miss였으나 웹 추출 표 텍스트와 저널 서지에서 확인한 값만 사용했다.

연구는 실제 운영 이력에서 정책별 수명 자료의 차이를 확인하는 데 더해, 별도의 인공 검열 및 모형 기반 최적주기 추정 실험을 했다. 다음은 Table 7의 수치이며 실제 정책을 각각 적용하여 전수 비용이 개선되었다는 현장 A/B 실험 결과가 아니다. A는 논문의 비교 기준 사례이고 모든 원래 부품의 미개입 반사실이 관측되었다는 의미는 아니다.

| Table 7 사례 | Weibull 형상(무차원) | 척도(h) | 모형 최적 PM 주기(h) |
|---|---:|---:|---:|
| A (표의 uncensored 기준) | 2.36 | 1317 | 1059 |
| C-1 (1000 + censored) | 2.79 | 1149 | 822 |
| C-2 (1000 + censored) | 3.34 | 715 | 418 |
| C-3 (1000 + censored) | 2.76 | 1042 | 705 |
| D-2 (900 + censored) | 2.94 | 991 | 656 |

출처: https://www.mdpi.com/1424-8220/22/4/1432/pdf?version=1645578942 , Table 7 (p.12). 논문의 Discussion에는 C/D 사례 명칭과 일부 주기값의 대응이 표와 다르게 나타나는 부분이 있으므로 표 자체의 수치를 명시하고 모형 결과를 다른 사례에 단정적으로 연결하지 않았다. Table 8의 경제 추정은 실제 현금 절감의 독립 사후 계측과 다르므로 여기서 ROI 근거로 사용하지 않는다.

Fig. 4의 인공 검열 시간 900, 1000, 2500 h에 대한 최적주기 추정값은 각각 656, 705, 899 h이다. 이 값들은 논문의 특정 모형·자료 조건에서의 민감도이며 Brier나 RUL 정확도는 아니다. 출처: 같은 PDF Figure 4 및 Discussion. 논문의 약 75% 범위 또는 20~30% 주기조정 경험적 규칙은 해당 모델의 사례 결론이다. 이를 보편적인 검사/예방정비 임계값으로 전용하지 않는다. 출처: https://pubmed.ncbi.nlm.nih.gov/35214334/ ; https://doi.org/10.3390/s22041432 .

X050 적용: 실제 운영 자료에서 확인되는 높은 검열률과 정책변경의 결과를 이용하여 시험용 정책축을 설정하되, 정비 간격 최적화와 예측기의 공정한 보정점수 복원을 별도 평가한다. 위험점수에 의존하는 개입 확률, 자연 고장의 숨은 정답, 실제 IPCW에 의한 성능 순위 복원: not found.

### 4.4 현업 신뢰성 자료의 크기와 접근: OREDA

OREDA 공식 산업 컨소시엄 사이트는 조회 당시 43년 이상 축적, topside 장비 21,000개, 고장 기록 47,000개, 정비 기록 87,000개를 제시한다. 이는 기관이 게시한 자료 규모 수치로, 날짜별 원시 레코드를 검증한 결과나 검열률이 아니다. 출처: https://oreda.com/ .

ISO 14224가 규정하는 장비/고장/정비 데이터 형식과 결합해 현장 라벨 사전의 참고로 삼을 수 있다. 공개 원시 자산별 관측 이력, 개입 확률 및 제거 뒤 자연 고장시각, 예후 모델별 점수는 이번 공개 조사에서 not found. OREDA의 집계 기록 수를 독립 생존 episode 수로 간주하지 않는다. 출처: https://www.iso.org/standard/64076.html ; https://oreda.com/ .

### 4.5 수치 근거를 한눈에 구분

| 근거 | 데이터 성격 | 검열/개입 수치 | 실제 예후 예측 성능 | 반사실 보정 순위 검증 |
|---|---|---|---|---|
| MathWorks FD001 데모 | 합성 | 100개 부분 시험 궤적; 위험 기반 PM 검열률 not found | RMSE 24.9944 cycles(상한 150) | not found |
| Yang 외(2022) | 실운영 정비기록 | 74~96% 부품별 검열 | 생존·위험률 적합 비교; RUL 검증 RMSE not found | not found |
| Sánchez-Herguedas 외(2022) | 실제 정비자료 + 인공 검열/최적화 | 4000→1000 h 정책; B의 표에서 계산한 94.12% | 최적 PM 간격 민감도(표 7), 예후 RMSE/Brier not found | not found |
| OREDA | 산업 집계 | 실제 검열률 not found | not found | not found |
| N-CMAPSS | 합성 + 실제 비행조건 | 실제 PM 기록 not found | 일반 조사 참조 | 실제 운영 반사실 순위 not found |

행별 URL: https://www.mathworks.com/help/deeplearning/ug/sequence-to-sequence-regression-using-deep-learning.html ; https://www.nature.com/articles/s41598-022-12572-z ; https://doi.org/10.3390/s22041432 ; https://oreda.com/ ; https://www.mdpi.com/2306-5729/6/1/5 .

이 표는 같은 지표로 평가된 모델의 리더보드가 아니다. 숫자가 공개되었다는 이유로 합성 RMSE와 실운영 검열률, 모형의 최적 정비주기를 한 척도로 비교하면 안 된다.

## 5. 공개 NASA/PHM 자료: 현장형 인수 시험에 사용할 수 있는 것

### 5.1 두 지정 출처 검증

Arias Chao, Kulkarni, Goebel, Fink(2021), “Aircraft Engine Run-to-Failure Dataset under Real Flight Conditions for Prognostics and Diagnostics”, Data 6(1), 5. DOI https://doi.org/10.3390/data6010005 ; 지정 원문 https://www.mdpi.com/2306-5729/6/1/5 ; NASA 서지 https://ntrs.nasa.gov/citations/20210020068 . 지정 MDPI 링크 직접 열기는 429였고 검색 색인에 제공된 원문 §2.3과 NASA 공식 서지 및 PHM 공식 목록을 교차 확인했다.

N-CMAPSS의 최초 논문 명세는 8개 데이터셋, 128개 엔진, 7종 고장모드, HDF5다. 실제 비행조건을 사용하지만 엔진의 열화·고장 궤적은 합성이다. 원문과 PHM 저장소에서 실제 예방정비 결정확률, 현장 작업지시 사유, 제거 이후 자연수명의 독립 관측은 not found. 논문 명세와 배포 ZIP의 전체 종료 사유가 완전히 일치하는지는 실제 파일을 열어 검증해야 한다. URL: https://www.mdpi.com/2306-5729/6/1/5 ; https://data.phmsociety.org/nasa/ .

PHM Society 공식 NASA PCoE 미러 https://data.phmsociety.org/nasa/ 를 직접 열었다. 자료 6번은 C-MAPSS, 17번은 N-CMAPSS이며 대부분은 예후 알고리즘 개발용 시계열이다. PHM08 Challenge의 시험 RUL은 제공하지 않는다고 명시하므로 숨은 정답을 직접 계산해야 하는 검증에는 완전 궤적을 확보한 부분을 사용한다. 출처: 위 저장소. 기존 일반 조사에서 각 NASA 후보의 상세 개수 및 배열 설명을 다루었으므로 다시 전체 목록을 옮기지 않는다.

### 5.2 표준 관점에서 자료를 분류하여 라이브러리에 등록

| 자료 | 공개 공급자·연도·종류 | 독립 판정 정보 | 검열·현장 라벨의 제한 | 용도/URL |
|---|---|---|---|---|
| C-MAPSS | Saxena·Goebel, NASA, 2008, 합성 | 완전 훈련 궤적 및 일부 시험의 RUL | 계획된 시험 절단은 실제 예방교체 로그가 아님 | 검열 평가기 단위시험. https://data.phmsociety.org/nasa/ ; https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data |
| N-CMAPSS | Arias Chao 외, NASA/ETH/PARC, 2021, 합성+실비행 입력 | 생성기 수명과 건강상태 | 작업지시·정비 사유·정비 후 결과 not found; 제공 EOL과 기능고장 기준을 별도 감사 | 운전조건이 다양한 검열 시험. https://www.mdpi.com/2306-5729/6/1/5 ; https://phm-datasets.s3.amazonaws.com/NASA/17.+Turbofan+Engine+Degradation+Simulation+Data+Set+2.zip |
| NASA Milling | Agogino·Goebel, 2007, 실험 | 인서트 마모 VB | 생산현장 개입 라벨 not found; 완전 기능고장 여부를 개별 판정해야 함 | 센서 예후와 독립 마모 검증. https://data.phmsociety.org/nasa/ |
| NASA CFRP | Saxena, Goebel, Larrosa, Chang, Stanford/NASA, 실험; 저장소 발행연도 not found | 주기적 X-ray 내부 손상 자료 | 실제 설비 정비 정책 및 제거 후 수명 not found | 독립 참조계측 검증. https://data.phmsociety.org/nasa/ |
| GE Research·University of Tennessee Knoxville servomotor dataset | 산업·대학 공동 제공, PHM Society, 공개 페이지 연도 not found; Simulink 합성 | 연속 degradation value DV, 4개 상태(LN/LO/MED/HI), 전류·회전속도 등 | 공개 설명의 자연 고장시간 및 정비 이력 not found | 간헐 운전 설비, 잠재 상태와 관측의 분리. https://data.phmsociety.org/servomotor_dataset/ |
| PHM North America 2024 Data Challenge | PHM Society, 2024, 헬리콥터 터빈 상태 평가 | 실제 출력 토크와 설계 토크 비교, 정상/이상 상태 및 torque margin 확률분포 | 7개 자산 중 4개 학습, 3개 시험/검증; 학습 순서를 섞고 ID를 제거; 연속 고장 수명과 정비 사유 not found | 독립 상태 판정·미지 자산 일반화 시험. https://data.phmsociety.org/phm2024-conference-data-challenge/ |

GE/UTK 자료는 기계의 간헐 운전을 표현한다는 점이 TAKT 설비의 off/idle/ramp/operation 분리 연구에 유용하다. PHM 공개 설명에서는 저항 토크의 잠재 열화량을 모형화하며 다운로드가 21.3 GB라고 표시한다. 잠재 DV는 예후 입력에 허용하지 않고 평가/참조 전용으로 제한한다(제안). 자료가 run-to-failure의 완전 수명을 보장한다는 근거는 not found. 출처 https://data.phmsociety.org/servomotor_dataset/ .

2024 PHM Challenge의 공식 상태 기준:

$$Margin(\%)=100\frac{\tau_{\rm measured}-\tau_{\rm target}}{\tau_{\rm target}}.$$

tau_measured는 측정 토크, tau_target은 해당 운전조건의 설계 목표 토크, 둘은 같은 토크 단위를 사용한다. 분모는 설계 목표 토크(0이 아닌 경우), 출력은 %. 대회 규정은 이 기준과 확률분포 예측 및 자산 단위 holdout을 결합한다. 출처: https://data.phmsociety.org/phm2024-conference-data-challenge/ . 토크 측정불확도 및 예방 개입 후의 무정비 수명은 not found. 상태 추정 정답과 RUL 정답의 등급을 구별하는 좋은 실무적 예이다.

**데이터 등급 제안**: A=목표 실패 endpoint까지 완전 궤적, B=부분 수명이지만 독립 RUL 하한 또는 참값, C=독립 상태·마모·품질 측정은 있으나 수명 불명, D=CMMS 작업/정비기록만. 별도로 S(합성)/L(실험실)/O(운영)를 붙인다. N-CMAPSS는 종료 기준을 감사한 해당 완전 궤적만 A-S, PHM 2024는 상태 측정용 C, GE/UTK는 C-S, 운영 교체 로그는 독립 실패 여부가 없으면 D-O. 이 등급은 표준 원문 분류가 아니라 라이브러리 인수 규약이다. 위 자료별 URL이 근거다.

## 6. 실제 정비를 재현하는 로그 기반 인공 검열 시험

기존 일반 조사에는 독립 무작위 검열, 위험기반 확률정책, 결정론 정책, 은닉 변수 조건의 수학적 실험 설계가 있다. 이번에는 IBM 작업지시 방식, IEC/SAE RCM, 실운영 정비주기 변화, SEMI 설비상태 분류를 반영한 추가 업무 시나리오를 제안한다. 위험한 실설비에 정비를 유보하여 고장을 기다리라는 의미가 아니다. 모든 의도적인 미개입·정비 지연 시험은 완전 궤적 재생 또는 시뮬레이터에서만 실행한다. 근거: https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-creating-preventive-maintenance ; https://webstore.iec.ch/en/publication/1296 ; https://saemobilus.sae.org/standards/ja1011_202411-evaluation-criteria-reliability-centered-maintenance-rcm-processes ; https://doi.org/10.3390/s22041432 .

### 6.1 원장 3개와 장비별 분리

1. **sealed truth:** 원래 완전 궤적, endpoint 정의/종류, 실제 benchmark EOL, 숨은 상태, 데이터 해시. 평가 권한만 접근.
2. **observation mirror:** 검열 시점까지 제공 가능한 운전·센서·검사 정보, 독립 참조계측의 실제 공개 시각. 검열 이후 데이터 및 전체 궤적으로 만든 정규화 통계 금지.
3. **work-order replay:** 당시의 decision time, action eligibility, 경보, 정책 버전, PM due, 승인 및 실행시간, 실제 선택 행동, 선택확률과 난수키, 차단/지연 이유.

학습/튜닝/시험은 행 단위가 아닌 물리 자산/설치 episode 그룹 단위로 분할하고, 동일 장비의 복수 예측은 동일 그룹에 둔다. 산업 공급자 자료의 독립 자산 평가 사례: https://data.phmsociety.org/phm2024-conference-data-challenge/ . 입력과 작업 이력의 범위는 ISO 13381 및 IBM 문서를 참고한 제안이다. https://www.iso.org/standard/88029.html?browse=ics ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=module-meters .

### 6.2 인공 검열 정책을 현장 작업 흐름으로 변환

| 시험 팔 | 행동·기록 방법(제안) | 무엇을 검증하는가 |
|---|---|---|
| W0 완전 관측 | 정비 선택 없음, 원본 끝까지 관측 | 정답 기준 |
| W1 달력/운전량 PM | 자산별 예정 주기 a_PM를 사전에 등록; 도래 시 작업 생성, 실행 시 원래 궤적 종료 | 고정 검열, 계획 입력의 시간 누수 |
| W2 상태 기반 PM | 경보 위험점수 z, 경고/작업 한계, 작업 생성 및 실제 선택확률 로그 | 정보성 검열 보정 |
| W3 자원 제약 PM | 승인 후 정비인력·부품·장비가 가용할 때 실행; 미실행 및 대기 이유 기록 | 승인과 실행 시간 차이, 조건부 검열 |
| W4 검사 변경 | 샘플링 간격·검출확률 및 계측오차를 바꾸되 참 물리 궤적 고정 | 경보/발견 차이와 진짜 고장 차이의 분리 |
| W5 강제 정비 | 미리 정의한 필수 조건이면 반드시 정지·교체, p=1 | G=0에서 미식별 판정 |
| W6 미기록 판단 | 작업자만 본 위험 변수의 영향을 가상 정책에 넣고 평가 로그에서는 의도적으로 제외 | 조건부 IPCW가 가정 위반을 자동 치유하지 않는지 |
| W7 재설정/부분수리 | 완전 궤적을 잘라내는 시험이 아니라 별도 시뮬레이터 분기 | 실제 정비효과·생산능력 평가; 검열 시험과 구분 |

정책 업무형태의 근거: https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-creating-preventive-maintenance ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=monitoring-condition-measurement-point-field-rules ; https://webstore.iec.ch/en/publication/1296 ; https://store.astm.org/e2862-23.html . 통계 가정 검증 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

W2의 확률 로그 예:

$$p_{ik}=p_{\min}+(p_{\max}-p_{\min})\{1+\exp[-(\alpha+\beta z_{ik}+\gamma^\top c_{ik})]\}^{-1}.$$

z_ik는 관측된 위험 proxy(표준화된 무차원), c_ik는 당시 사용시간·예약·인력 등의 기록(변수별 단위 명시), alpha/beta/gamma는 선형 예측자를 무차원으로 만드는 계수, p는 각 결정 기회의 조건부 개입확률이다. 0<p_min<p_max<1인 확률 정책과 p=1 강제 정책을 별도로 실험한다. 확률정책 난수는 episode 및 결정 시점으로 고정한다. 승인/실행 시각이 다른 W3에서는 실행 선택이 결정되는 실제 위험집합에 맞춰 G를 계산한다. 식·계수·정책은 연구 제안이며 IBM이나 RCM이 확률적 정비를 요구한다는 뜻이 아니다.

검열 목표 축(제안)은 0%, 25%, 50%, 75%, 90%, 95%로 둔다. 분모는 최초 해당 시험의 원래 eligible episode 수, 분자는 목표 사건 관측 전에 종료된 episode 수이다. 실제 달성률은 행정종료·계획 PM·경보 PM·기타로 나누어 다시 기록한다. 높은 검열 구간의 실무 근거는 Yang 외의 74~96%와 Sánchez-Herguedas 외의 B 자료이고 낮은 비율 및 구체 grid는 설계값이다. https://www.nature.com/articles/s41598-022-12572-z ; https://doi.org/10.3390/s22041432 . 실운영 반도체 예방정비 비율의 표준 수치로 채택할 근거: not found.

시험용 정책은 미래 고장시각, 원래 RUL, N-CMAPSS 잠재 건강변수 등을 사용하지 않는다. W6은 의도적으로 위반하는 별도 음성 대조다. 가중 평가기는 미개입 확률이 0인 부분의 정답을 출력하지 않는다.

### 6.3 평가 팔·순위 기각 규칙

동일한 예측시점 및 목표기간에 대해 다음을 비교한다. 먼저 모델 자체를 동결하여 평가기 편향과 학습 효과를 분리한다. 그 후 별도의 실험에서 검열-aware 재학습 민감도를 비교한다.

| 평가 팔 | 점수 |
|---|---|
| E0 | 봉인된 완전자료의 BS/IBS·calibration, 가능하면 RUL RMSE |
| E1 | 결과가 판명된 경우만의 complete-case BS 및 고장관측건만의 RMSE |
| E2 | 부당하게 정비일을 고장일 또는 정상 라벨로 만든 음성 대조 |
| E3 | KM의 주변 G를 사용한 IPCW |
| E4 | 관측 당시 정비 관련 변수에 조건화한 G의 IPCW |
| E5 | 실제 로그된 가상정책의 참 순차확률을 사용한 IPCW |
| E6 | 가중 제한·라벨 모호성·부분집합·숨은 변수에 대한 민감도 |

참조 구현은 CRAN pec의 KM/조건부 censoring 방법 https://search.r-project.org/CRAN/refmans/pec/html/ipcw.html ; Brier/재표집 https://search.r-project.org/CRAN/refmans/pec/html/pec.html 이다. 실제 시변 정비확률 순차곱은 별도로 인수 시험한다. 반사실 평가의 가정 참고 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

**현장형 단위시험 예시(모든 수치는 직접 설계, 실제 fleet 결과가 아님).** 1주 horizon에 고위험 20개, 저위험 80개를 둔다. 해당 완전 궤적의 horizon 결과는 고위험 전부 고장, 저위험 전부 생존으로 구성한 인위적 단위시험이다. 이 층은 정책 결정 당시 관측 가능한 risk proxy로 구분한다. 정비정책은 고위험층 90%를 해당 고장 전 예방교체하고 저위험은 교체하지 않는 것으로 한다. 이번 단위시험의 실현값은 고위험 2개와 저위험 80개가 판명된 경우이다. A와 B는 확률 예측기 두 개다.

| 층 | 위험집합 | 참 고장 여부 | 관측 판명 | G | 예측 A | 예측 B |
|---|---:|---:|---:|---:|---:|---:|
| 고위험 | 20 | 1 | 2 | 0.1 | 0.8 | 0.4 |
| 저위험 | 80 | 0 | 80 | 1.0 | 0.25 | 0.05 |

$$BS_A^0=(20\cdot0.2^2+80\cdot0.25^2)/100=0.058.$$
$$BS_B^0=(20\cdot0.6^2+80\cdot0.05^2)/100=0.074.$$
$$BS_A^{CC}=(2\cdot0.2^2+80\cdot0.25^2)/82=5.08/82\approx0.06195.$$
$$BS_B^{CC}=(2\cdot0.6^2+80\cdot0.05^2)/82=0.92/82\approx0.01122.$$
$$BS_A^{IPCW}=(2\cdot10\cdot0.2^2+80\cdot0.25^2)/100=0.058.$$
$$BS_B^{IPCW}=(2\cdot10\cdot0.6^2+80\cdot0.05^2)/100=0.074.$$

| 평가 | A | B | 선택 |
|---|---:|---:|---|
| 완전 기준 | 0.058 | 0.074 | A |
| Complete-case | 0.06195 | 0.01122 | B(역전) |
| Oracle IPCW | 0.058 | 0.074 | A(복구) |

이는 §3 식에서 직접 계산한 평가기 테스트 벡터이다. 계산 근거: https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://search.r-project.org/CRAN/refmans/pec/html/pec.html . 임의의 실제 시드에서 정확히 2개가 관측된다는 보장은 없다. G가 0이면 복구 불가이다.

반복 시험 b=1,...,B에서 $\Delta_b^{E}=BS_{A,b}^{E}-BS_{B,b}^{E}$라고 한다. 분모 B는 평가 가능한 반복 수, 전체 예정 반복 수 및 미식별 반복 수도 별도로 명시한다.

$$\mathrm{ReversalRate}(E)=B^{-1}\sum_b I(\Delta_b^{E}\Delta_b^{0}<0).$$

$|\Delta^E-\Delta^0|$의 편차, 점수별 편향, calibration 편차, rank reversal rate를 함께 기록한다. 모든 비교는 동일 자산 및 정책 시드의 paired 차이로 계산한다. 신뢰구간은 episode 그룹 재표집으로 만들고 horizon과 판정 오차폭은 사전 등록한다(제안). N-CMAPSS 실제 재생 결과, 이 단위시험 이외의 보정기의 점수·순위 복구 결과: not found(이번에는 파일의 실제 실행을 하지 않았다).

판정 계약(제안):
- E1이 E0에서 통계적/실질적으로 구별되는 모델 순위를 반대로 만들면 complete-case를 공식 채점기로 기각.
- 역전이 없어도 E1의 일반적 타당성이 입증된 것은 아니다.
- E4가 지지 영역에서 E0와 맞지 않으면 선택모형/시간축/누수/라벨을 점검. E5가 실패하면 먼저 채점 구현과 정책 로그를 점검.
- G=0 또는 미기록 교란 조건을 정상 통과 처리하면 검증 실패.
- 참 점수를 알 수 있는 합성 평가의 허용 편향, 신뢰구간 폭, 최대 가중·최소 ESS의 수치 기준은 실험 전 사용자가 정해야 한다. 산업 공통 기준: not found.

## 7. 반도체 공장의 실제 정비 용량 계약: 예후 점수로 경제성을 대체하지 않는다

SEMI E10은 설비 상태와 RAM/이용률, E79는 생산성/OEE, E116은 자동 상태 추적 및 차단 사유의 보고를 위한 표준이다. 공개 E10 개요는 비계획 정지(UDT)를 설비 실패상태로 정의하고 MTBF, MCBF, MWBF, MTTR, MTTPM, MTOL 등의 항목을 열거한다. 여기서 말하는 장비 실패상태는 X050의 원래 부품 물리 기능고장과 반드시 일대일 대응하지 않으므로 각각의 ID와 시점을 연결한다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking .

SEMI의 설명 자료는 주요 상태 및 하위 상태를 매핑하여 장비·사용자 간 공통 지표를 계산하는 방식을 설명한다. E10에서 나온 시간자료는 E79 생산성과 연계된다. https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics . 주의: 아래 식은 E10/E79 규격 전문의 정식 산식이라고 표시하지 않고 TAKT 내부 회계 정의로 채택한다. 정식 E10/E79 지표를 외부 공장 자료와 비교하려면 유료 전문에서 시간상태 포함/제외 및 멀티모듈 규칙을 대조해야 한다.

### 7.1 정비·생산원장 산식(제안)

선택한 기간 H와 장비/모듈에 대해 계획 생산가능 시간 집합을 P, PM 정지 집합 M, CM 정지 집합 F, 기타 차단 집합 B라고 한다. 모든 시간은 동일 달력 h. PM과 CM이 겹치거나 여러 모듈이 한 장비에 있으면 집합 합집합과 장비/라인 수준 규칙으로 중복 계산을 방지한다.

$$D_{\rm PM}=|P\cap M|,\quad D_{\rm CM}=|P\cap F|,\quad A_{\rm line}=\frac{|P\setminus(M\cup F\cup B)|}{|P|}.$$

D는 h, A는 무차원 가용시간 비율, 분모 |P|=0이면 NA. 라인 A는 병목과 모듈 의존성을 반영한 라인 상태를 먼저 결정해야 한다. 여러 설비의 A를 단순 평균해 라인 생산능력이라고 하지 않는다.

$$MTTPM_{\rm internal}=\frac{\sum_{j=1}^{N_{\rm PM}}d_{{\rm PM},j}}{N_{\rm PM}},\qquad
MTTR_{\rm internal}=\frac{\sum_{j=1}^{N_{\rm CM}}d_{{\rm CM},j}}{N_{\rm CM}}.$$

N_PM과 N_CM은 정의한 관측창에서 완료된 작업 건수, d는 실제 작업 또는 자원 점유시간 중 사전 정의한 동일 시간 범위(h), 평균 단위 h/건이다. 창 끝 미완료 작업의 점유시간은 A 및 비용에서 즉시 기록하고, 작업완료 평균의 검열 처리 및 완료건 분모를 별도 공개한다. SEMI의 MTTPM/MTTR 정의와 동일성은 전문 확인 전에는 주장하지 않는다.

$$Q_{\rm good}=Q_{\rm processed}-Q_{\rm reject},\quad
Throughput_{\rm good}=\frac{Q_{\rm good}}{|P|}.$$

Q는 제품 수 또는 웨이퍼 수(기준 단위 고정), throughput 단위 개/h. 불합격 판정과 실제 참조 불량률을 분리하고 재작업·중복 처리 수량 규약을 명시한다.

$$J_\pi=C_{\rm PM}+C_{\rm CM}+C_{\rm inspection}+C_{\rm scrap}+C_{\rm schedule}+C_{\rm other}.$$

C는 동일 화폐 또는 게임 비용단위; 계획·비계획 정지 시간으로 인한 증분 비용을 해당 장부에 포함하되 동일 생산손실을 지각·폐기·매출 기회손실로 중복 합산하지 않는다. 정책 비교는 $\Delta J=J_{\rm candidate}-J_{\rm current}$ 및 $\Delta Q_{\rm good}$를 함께 보고한다. 이 비용 장부는 연구 제안이며 ISO 14224는 직접 비용 자료를 적용범위에서 제외하므로 실제 정비비와 생산손실 계수는 ERP/공장 독립계측으로 확보해야 한다. 근거: https://www.iso.org/standard/64076.html ; https://www.iso.org/standard/83054.html ; https://www.semi.org/en/Standards/CTR_031244 ; 실제 선박 연구의 비용·정비시간 결합 https://doi.org/10.3390/s22041432 .

### 7.2 경보가 유용해도 정비 작업이 불가능할 수 있다

정비 레버가 이미 승인되어 있거나 자원이 없으면 새 예후 권고가 현 상태에서 실행 가능하지 않을 수 있다. 작업지시 생성, 승인, 정비 시작, 실제 자원 점유, 재가동을 별도 사건으로 기록하는 이유다. IBM Maximo의 PM 일정과 작업지시 구조 참고: https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-defining-frequency-meter-based-preventive-maintenance ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-work-orders .

본 프로젝트의 내부 공장 브리프(01-FACTORY-SIM-BRIEF.md, 2026-11-28, 잠정값)에 따르면 이미 승인된 소모품 정비가 일부 사건에서 조정 레버를 없앴고, 물리적으로 고장을 해소해도 경제 조항을 통과하지 못한 사례가 있었다. 내부 브리프의 공개 URL: not found. 이 수치를 외부 실증 근거로 사용하지 않는다. 다만 본 연구의 적용 판단은 그러한 경우를 모델 정확도 실패와 실행가능성 실패로 분리하는 것이다.

정책 시험을 위한 가동능력 예시(제안; 실제 공장 수치 아님): 계획 40 h의 단일 장비, PM 2 h, CM 3 h, 중복 없음, 기타 차단 없음이라면 내부 A=(40-2-3)/40=87.5%. PM 5 h, CM 0 h라면 A도 87.5%다. 두 정책의 가용시간이 같다고 해서 같은 비용·같은 품질·같은 일정 성과를 의미하지 않는다. 작업별 인력/부품/생산량을 별도 비교해야 한다. 지표 구조의 참고: https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics . 계산은 위 내부 정의의 설명용 예다.

실제 정비 후 새 수명이나 부분수리의 회복 정도, 독립 품질/생산 측정치 없이 N-CMAPSS 궤적의 단순 절단만으로 이 비용과 생산능력을 추정하는 것은 불가능하다. 정비를 수행한 분기와 수행하지 않은 분기를 동일 초기 물리상태와 동일 외생 난수로 재실행하고, 수리의 효력·실행 비용·다운타임을 각각 독립 검증한다(제안). 목표 정책의 비교와 별도 산업 자산관리 요구: https://www.iso.org/standard/83054.html ; https://webstore.iec.ch/en/publication/1296 .

## 8. 현장-학술 간극 및 미확인 항목

| 현장 실무에서 공개 확인된 것 | 논문 방법론에 필요한데 부족한 것 | X050 처리 |
|---|---|---|
| EAM의 계량·상태 한계·작업지시 | 의사결정 당시의 확률, 미기록 작업자 판단 | 정책 버전/변수/선택 로그 추가; 불명은 불명으로 유지 |
| 신뢰성 도구의 censoring flag | 목표별 검열 기전과 실제 자연고장 반사실 | 검열 사유 및 목표 명세 별도 관리 |
| RUL 벤더 데모의 RMSE | 정보성 시험 검열에서 무편향성 및 순위 복원 | 완전 궤적 oracle와 검열 평가기 분리 |
| 과거 AWS 라벨 기반 경보와 선행시간 | 물리 독립 고장 기준·위험 확률 calibration | 경보 KPI와 생존확률 KPI의 분리 |
| SEMI RAM·생산성 | 정비가 없었을 때 미래 고장과 실제 정책 비용의 인과 효과 | 정비 분기와 생산능력 계약 분리 |
| 검사계측 규격 | 실제 자연고장시각 및 제거 후 미래 수명 | 마모·토크 등 참조 상태와 RUL 진실을 다른 등급으로 관리 |

출처: https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=module-condition-monitoring ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/supporting-topics/basics/data-censoring/ ; https://www.mathworks.com/help/deeplearning/ug/sequence-to-sequence-regression-using-deep-learning.html ; https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/labeling-data.html ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://www.iso.org/standard/89276.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

근거 강도:
- **확립:** ISO/IEC/SEMI의 공개 범위와 벤더의 입력 지원, 실제 데이터셋의 명시된 규모·정비 주기 및 검열률, 적절한 가정의 생존우도/IPCW 수학적 구조.
- **통상/벤더 사례:** 시간·사용량·상태 기반 PM 작업지시 및 경보 선행시간, RAM/생산성 지표의 별도 운영, Weibull/KM/Cox 사용 가능성. 실제 채택률이나 모든 공장의 성과를 입증하는 자료는 not found.
- **조건부/논쟁:** 검열 보정이 현장 고위험 자산의 사라진 고장시간을 재구성할 수 있는 범위, 교체 주기 최적화 결과의 이전 가능성, 정비 라벨을 고장 대리로 이용할 수 있는 범위. 보정은 식별 가정에 의존한다.

명시적 not found 목록: ISO/IEC/SEMI/SAE/VDA/VDI에서 IPCW 기반 무정비 Brier의 보편 인수 임계치; 실제 예방정비 fleet의 완전 반사실 RUL 전수 관측; 실제 반도체 설비의 위험별 정비 선택확률과 검열보정 전후 모델 순위 공개 비교; N-CMAPSS의 현장 작업지시 승인/실행/탈거 라벨; 운영별 보편 적정 검열률 및 최소 ESS; 우리 시뮬레이터의 독립 정비효력, 계측 불확도, 비용·생산능력 계수. 이 부재는 존재하지 않는다는 단정이 아니다.

조사 제한: Deep Research를 사용하지 않고 일반 채팅 웹 검색 및 GitHub 파일 조회로 수행했다. 기존 보고서에서 사용한 핵심 이론·지정 seed는 필요한 부분만 재사용했다. 유료 규격 전문 미열람, N-CMAPSS/PHM ZIP의 다운로드·해시·전수 라벨 검사 및 벤더 예제의 로컬 실행은 하지 않았다. MDPI 지정 seed의 직접 열람 429는 검색 색인과 NASA/PHM 자료로 보완했다. 선박 O-ring 논문 PDF의 스크린샷 요청은 cache miss였으므로 공개 추출 텍스트의 표만 인용하고 사례명 불일치를 표시했다. 본 보고서의 인공 검열 정책 및 단위시험 이외 수치는 출처가 명시된 외부 관측·모형 결과이며, 단위시험은 산술 검증 벡터이지 실제 알고리즘 실행 실적이 아니다.

## 9. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 우선순위 | 변경 권고(제안) | 근거 URL |
|---|---|---|
| P0 | ISO 14224형 장비·고장·정비 원장에 설치 episode 및 사유·시각을 추가 | https://www.iso.org/standard/64076.html ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-work-orders |
| P0 | 예측 발행 시점·경보 한계·예정/승인/실행 정보를 동결하고 목표 실패를 사전 명세 | https://www.iso.org/standard/88029.html?browse=ics ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=monitoring-condition-measurement-point-field-rules |
| P0 | IEC/벤더와 호환되는 우측·구간 검열 컬럼 및 생존 기준모형 구현 | https://webstore.iec.ch/en/publication/5698 ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/supporting-topics/basics/data-censoring/ ; https://www.mathworks.com/help/predmaint/ref/covariatesurvivalmodel.html |
| P0 | 주변/조건부/정책확률 IPCW Brier와 calibration을 별도 평가기에서 검증, G=0 영역은 판정 유보 | https://search.r-project.org/CRAN/refmans/pec/html/ipcw.html ; https://search.r-project.org/CRAN/refmans/pec/html/pec.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ |
| P0 | 달력/사용량/상태/자원 제약 정비를 완전 궤적에 재생하고 고검열 90~95% 포함; 완전자료 순위 역전 시 complete-case 기각 | https://www.nature.com/articles/s41598-022-12572-z ; https://doi.org/10.3390/s22041432 ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-creating-preventive-maintenance ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ |
| P0 | NASA/PHM 자료에 endpoint·관측·정비 라벨 등급을 부여하고 완전 궤적만 숨은 채점 정답에 사용 | https://data.phmsociety.org/nasa/ ; https://www.mdpi.com/2306-5729/6/1/5 ; https://ntrs.nasa.gov/citations/20210020068 |
| P1 | 독립 측정시스템 검증·마모·토크 참조계측을 수명 정답과 분리하고 검사 빈도/검출률 시험 | https://www.iso.org/standard/89276.html ; https://store.astm.org/e2862-23.html ; https://data.phmsociety.org/phm2024-conference-data-challenge/ |
| P1 | 경보 적중·선행시간은 보조 KPI, 무정비 예후 위험과 별도. 과거 AWS 인터페이스는 참고만 | https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/evaluating-output.html ; https://docs.aws.amazon.com/general/latest/gr/full_shutdown_services.html?trk=article-ssr-frontend-pulse_little-text-block |
| P1 | SEMI E10/E79/E116형 장비·모듈 시간 원장 및 정비 자원·양품량·비용을 별도 정책 판정에 사용 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://www.iso.org/standard/83054.html |
