---
id: E103-webgpt-practice
question_id: E103
domain: simulation-evaluation
source: webgpt-practice
title: 지배 비용 항이 다른 시나리오로 정책 효과를 일반화하는 조건
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-boards-20261128.md — 판별 지배 항과 변동성이 달라 한 판의 식을 옮기기 어려움
---
# E103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E103 연구보고서 — 구조가 다른 시뮬레이션 사이의 스케줄링 정책 전이 검증: 현장 실무·표준·벤더

조사일: 2026-11-29. 범위: 생산계획, lot release, 작업/운송 배정, 배차, 산업 DES의 적용 범위·검증·승인 및 비교 실험. 기존 일반편 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E103/webgpt.md (master, blob 0ded2e2f8d0367e1eeadeab5aa0232d792cd3902)을 GitHub 플러그인으로 읽었다. 일반편의 GNN/JSSP·메타학습 VRP·SMT2020·ORTEC·CVRPLIB 중심 문헌 조사와 합성 작업장 실험을 재수록하지 않는다. 여기서는 실무자가 어떻게 시스템을 검증하고, 다른 공장·운영 조건을 구분하며, 사용 승인과 경제적 위험을 관리하는지에 집중한다. 검색 범위는 VDI·ISO·IEC·SEMI·SISO/NIST·FHWA·ASCM의 원 발행처, 상용 시뮬레이터 문서, 산업체 공동저술 사례와 산업 대회, 공개 운영자료이다. Deep Research는 사용하지 않았다.

## 0. 결론과 판정

**현장 관점에서 전이를 입증하는 가장 강한 자료는 한 모델에서 좋은 정책을 발견했다는 사실이 아니라, 서로 다른 사업장/운영 조건마다 독립적으로 기준 모델을 교정하고, 같은 정책을 사전에 정의한 정보와 제약 하에서 검증한 다음, 각 적용 범위를 승인하는 과정이다.**

다음의 서로 다른 증거를 혼합하지 않는다.

| 근거 수준 | 확인된 내용 | E103에 의미 | 출처 URL |
|---|---|---|---|
| 표준/공공 가이드의 명시적 범위 | 물류·생산 시뮬레이션의 준비, 실험, 평가 및 목적별 V&V; KPI 정의 및 단위 | 모델, 정책, 결과의 사용 적합성을 별개로 검토 | VDI 3633-1:2014 https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; ISO 22400-2:2014 https://www.iso.org/standard/54497.html |
| 직접 적용 가능한 인접 산업 지침 | FHWA는 여행 조건(수요·사고·날씨 등)별로 모델을 보정하고 대안×조건마다 반복 실행하며, 실제 조건 빈도로 결과를 합산한다 | 판/시드의 불확실성을 구분하는 운영 절차의 강한 근거 | FHWA, 2019, Traffic Analysis Toolbox III, Ch. 5–6 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm |
| 산업체 공동 실험 | Infineon Dresden은 mix·workload·WIP에 따라 정책 순위와 KPI 우열이 달라짐을 보고 | 조건부 정책 승인을 검토. 산업 전반의 고정 우월성 근거는 아님 | Allgeier et al., 2020, WSC https://www.anylogic.kr/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf |
| 실제 산업 문제의 봉인 평가 | Renault/Dacia의 생산일 자료를 활용한 자동차 순서 결정 대회는 개발 자료와 최종 미공개 자료를 분리 | 사업장 원천과 생산일, 제약 구성까지 기록해야 함 | Solnon et al., 2008, EJOR https://roadef.org/challenge/2005/files/review.pdf |
| 상용 도구 지원 기능 | 실험 시나리오, 입력 수준, 반복, 통계량, 재현 가능한 실험 지원 | 기존 엔진에 실험 관리 계층을 붙이는 설계가 현실적 | https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html ; https://www.simio.com/whitepapers/simio-intelligent-adaptive-process-digital-twin-optimization-and-experimentation |
| 미확립 | 동일 스케줄링 정책이 독립적인 여러 자동차 inbound 물류망과 반도체 공장 모두에서 우월하다는 공개 원시 짝 데이터 및 동일 장부 기반 확증 연구 | not found. 산업 수치로 우리 효과 크기를 대입할 수 없음 | 조사 결과의 부재이며 존재하지 않는다는 증명은 아님 |

[가정/제안] 현재 프로젝트의 판은 하나의 공장/공급망 및 운영 명세, 기준은 현재 사용 중인 정책으로 가정한다. 현장 사용 계획이 없는 게임용 판은 외적 타당성의 실제 공장 표본으로 세지 않는다. 내부 브리프(2026-11-28, 프로젝트 첨부 자료 00-PROJECT-BRIEF.md 및 01-FACTORY-SIM-BRIEF.md)는 프로젝트 현황 설명일 뿐 공개 검증 데이터가 아니다. 물류판의 30초 틱과 Leipzig 24,780틱, 약 8.6일은 해당 내부 가정이다. AMS의 fault 주입은 스트레스 실험의 표집으로 취급한다. 실제 공장 수요·원인별 발생률, paired raw logs, 경제 단가는 이번 조사에서 not found. 사용자의 지시가 없는 선택(개발판/봉인판 구분, 신뢰수준, 예제 정책, 예제 표본 수)은 연구 설계 제안 또는 합성 예제로 표시한다.

이 보고서의 [표준 범위]는 공개 초록/목차에서 확인한 내용이며 전문을 입수하지 못한 유료 규격의 조항을 추정하지 않는다. [실무]는 구체적인 가이드/제품 문서에 나타난 절차 또는 사례이며 업계 보급률을 의미하지 않는다. [조건부/논쟁]은 산업 적용 또는 전이 시 성립 조건이 확인되어야 한다. [제안/직접 계산]은 본 보고서의 설계와 예제이며 표준 강제 사항이나 실측값이 아니다.

## 1. (a) 현장 의사결정의 조작적 정의 및 표준의 역할

### 1.1 검증의 대상과 정보 계약

[표준 범위] IEC 62264-3:2016은 생산운영관리(MOM)의 활동 모델을 다루며 기업 계획/물류와 공정제어 사이의 통합 활동을 기술한다. ISO 23247-2:2021은 제조 디지털 트윈의 엔티티 및 기능 관점 참조 아키텍처를 제공한다. 두 표준은 정책의 실행 및 관측 경계를 설계하는 근거이지 스케줄링 효과의 통계적 보증이 아니다. 출처: IEC https://webstore.iec.ch/en/publication/33511 ; ISO https://www.iso.org/standard/78743.html .

[제안] 현장에서는 추천, 승인, 실제 실행을 구별한다. 다음은 우리 시스템의 구현 계약이다.

$$
I_{srt}=\{X_s,\,O_{sr}(u):u\le t,\,\text{approved plans as of }t\},
\qquad a_{srt}=\pi_\theta(I_{srt})\in A_s(I_{srt}).
$$

s: 구조판, r: 독립 외생 사건 실현(시드 짝), t: 결정 시각(초/분/틱 중 하나를 명시), X_s: 배포 전에 확인 가능한 판 입력, O: 그때까지 공개된 관측, A_s: 실행 가능 행동 집합, θ: 정책 코드/파라미터, a: 선택한 행동. 의사결정 행의 기본키는 (scenario_id, replication_id, policy_id, decision_id). 환경에서 사후에 알려진 원인·미래 실제 주문·난수·실제 고장 종료 시간은 정책 입력에서 제외한다.

| 결정 | 관측 행 | 결정 시점에 쓸 수 있는 정보 | 사후 평가/권한 |
|---|---|---|---|
| 제조 lot release | lot 시작 기회 1건 | 확정 lot, 예정 납기, 현재 WIP, 레시피/설비 호환성, 사전 명목 작업시간 | release/hold 및 수량; 결과는 실제 완료와 지연 |
| 설비 dispatch | 유휴 자원과 가용 작업 집합 1건 | 가용 queue, 현재 상태, setup family, 작업 우선순위 | 설비 배정/순서; 작업 완료/품질 확인 |
| 물류 배차 | 차량 가용/출발 판단 1건 | 재고, 확정 수요, known 도크/운행 제약, 운행시간 예측 | 실행 가능 tour/hold; 결품, 정지, 정시율, 법규 위반 |
| AMS 조치 | 분석 결과로 조치를 선택할 기회 1건 | 당시 신호·설비 상태·승인된 작업·조절 가능한 레버 | 승인/실행/복구를 분리, 실제 원인 라벨은 채점용 |

표는 프로젝트 적용안이다. IEC 활동 경계와 산업 사례의 결정 계약을 참조했다. Infineon의 실제 사례는 작업 시작 lot, 수량, 시점을 제어하고, FIFO 및 동일 setup에 따른 우선순위를 구분했다(Allgeier, Flechsig, Lohmer, Lasch, Schneider, Zettler, WSC 2020, §3, https://www.anylogic.kr/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf). Renault 사례의 계획 순서와 현장 재순서 결정의 제한은 Solnon et al. (2008) §6 참조 https://roadef.org/challenge/2005/files/review.pdf .

실행 불가능한 후보 행동은 현장 운영상 실패로 남긴다. 자동 fallback의 사용 횟수, 승인 거절률, 계산 시간 제한 초과율도 정책별로 측정한다. 평가 arm마다 다른 fallback이나 다른 미래정보를 주지 않는다. 제안이며 관련 근거는 IEC 62264-3 및 ROADEF의 실행 가능성 checker https://roadef.org/challenge/2005/en/sujet.php .

### 1.2 측정 지표의 표준화: 이름이 같아도 분모가 다르면 별개 지표

ISO 22400-2:2014의 공개 초록은 KPI마다 수식, 구성 요소, 시간 거동, 단위/차원, 사용자 및 생산 방식 등을 설명한다고 명시한다. 설비 KPI는 IEC 62264의 work unit을 참조한다. 조사일에는 2014판이 published, 개정안 ISO/PRF 22400-2가 개발 중으로 표시되었다. 공개 초록을 근거로 작성하며 유료 전문의 개별 KPI 식을 확인한 것으로 주장하지 않는다. https://www.iso.org/standard/54497.html ; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/75/87563.html?browse=tc .

SEMI의 공식 안내에 따르면 E10은 설비 상태 및 RAM/가동률의 공통 정의를 제공하고 E79는 설비 생산성을 측정한다. E10의 여섯 상태에 현장 하위 상태를 매핑할 수 있다는 설명은 Pomorski의 SEMI 자료에 있다. E79-0422는 공식 판매처에 현행으로 표시되며, 2026-09-23 개정 활동 보고서는 E10-0422와 E79-0422를 함께 검토 중이라고 한다. https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/02b3ade5fabf203a88258eaa006f4d18%21OpenDocument .

다음 표는 표준의 이름을 빌려 동일하다고 주장하는 대신 우리 장부의 정의를 명시한 것이다. 행별 단위/분모는 [제안]이며 SCOR 행만 해당 가이드의 공식 계산 정의를 요약한다.

| KPI | 계산 정의 | 단위와 분모 | 전이 시 점검 및 출처 |
|---|---|---|---|
| 생산량 | Q_good/H | 양품 개 또는 lot/시간; H는 실제 평가기간 | 품목/lot 크기와 양품 판정 동일. ISO 22400-2 https://www.iso.org/standard/54497.html |
| 가동률(프로젝트 정의) | T_busy/T_eligible | 0~1; 분모는 사전 합의한 대상 설비시간(분), 예정 제외시간 별도 | SEMI E10 상태 분류와 대응표를 만들되 자동으로 동일 지표로 간주하지 않음 https://www.semi.org/en/Standards/CTR_031244 |
| 고장률(프로젝트 관측) | N_failure/E_exposure | 건/설비 운전시간 | 계획정비, 고장 유형 및 노출시간의 분모 고정; 실제 빈도와 주입 빈도 분리. E10 https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics |
| OTIF* (프로젝트) | 100 × N_full,on-time / N_due | %; 평가 창에서 납기가 도래한 작지 수 | 미완료는 분모 포함·분자 제외. 시간창, 부분 납품 정의 기록. SCOR의 더 넓은 주문 정의 비교 https://scor.ascm.org/performance/reliability/RL.1.1 |
| Perfect order fulfillment(SCOR RL.1.1) | 100 × N_perfect/N_orders | %; 전체 주문, 모든 주문행이 perfect인 주문만 분자 | 수량, 납품, 문서, 상태 등 고객 요구 충족. 단순 정시율과 동의어 아님 https://scor.ascm.org/performance/reliability/RL.1.1 |
| 비용 | C_total = C_idle + C_late + C_fleet + C_hold + … | 공통 통화/실행 또는 공통 노출단위; 비용 항목 사전 고정 | ASCM SCOR은 reliability·responsiveness·cost 등 여러 성과 속성을 구분. 우리 비용 장부의 단가와 가중은 별도 https://scor.ascm.org/performance/introduction |
| 의사결정 실패 | N_timeout / N_decision, N_infeasible / N_decision | %; 모든 해당 결정 기회 수 | 계산 제한·fallback·실행 불능을 버리지 않음. 대회 실행 시간 및 checker의 산업 사례 https://roadef.org/challenge/2016/en/finalResults.php ; https://roadef.org/challenge/2005/en/sujet.php |

H는 시간, Q_good은 양품량, T_busy/T_eligible은 동일 시간 단위, E_exposure는 총 노출 설비시간, N은 각 정의에 해당하는 건수. 분모가 0인 셀은 NA와 사유를 기록한다. OTIF*의 개선은 %p, 비용 개선은 비용 단위 또는 기준 대비 상대 %로 구분한다. 이는 지표 정의 자체에서 따르는 산술이다.

특히 정지·지각 장부의 경우 종료 시 미완료 작지가 지각 비용을 아직 지급하지 않았다는 구현 문제를 내부 브리프가 지적한다. 해결 전에는 장부를 일관되게 정산한 민감도 결과를 추가하고 정책 순위가 변경되는지 확인한다. 우리 내부 측정일 뿐 외부 규격의 원가식은 not found. 작업장과 inbound의 비용 단위를 강제로 한 값으로 합치지 않는다.

### 1.3 독립 단위: vendor의 scenario와 우리 판을 분리

FlexSim의 Experimenter는 입력 조합을 scenario, 한 번의 해당 모델 실행을 replication이라 구분한다. 모델 입력만 바뀐 scenario를 다른 독립 공장으로 선언하는 기능은 아니다. https://docs.flexsim.com/en/21.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html ; https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html .

[제안] 다음 키를 사용한다. 현장 데이터 제공자·사업장·기초 그래프가 같은 판의 자식 버전을 원천 계열로 묶는다.

| 키 | 실제 의미 | 독립성 판정 |
|---|---|---|
| source_family_id | 독립 자료를 제공한 사업장/공정 계열 또는 독립 모델 계보 | 새 사업장 전이를 평가할 상위 군집 |
| structural_scenario_id | 공정 경로/차량 적격성/자원/제약 명세의 버전 | 단순 seed나 비용 단가 변경과 구분 |
| operating_condition_id | 수요, mix, 교란, 달력, 계절 등 외생 조건 층 | 같은 구조 안에서 효과 수정 검증 |
| world_id | 사전에 생성한 외생 사건 집합 및 초기 상태 | 정책 팔이 공유, 독립 world끼리 비교 |
| arm_id + baseline_run_id | 적용 정책 및 참조한 기준 실행의 유일 ID | 같은 기준을 복사한 행은 새 표본 아님 |
| event_id | 작지/lot/장애/결정/트럭 운행 | 실행 안의 측정 레코드이며 독립 world 아님 |

FHWA의 조건별 변이와 seed별 변이 구분을 산업 DES에 옮긴 것이다. https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm . 실제 운영일 또는 공장 샘플링으로 대표성을 확정하지 않은 경우 선택한 판 집합에만 결론을 적용한다.

## 2. (b) 표준·실무 방법: 판 구조, 효과 수정, 전이 검증

### 2.1 표준 및 지침의 책임 범위

| 발행기관·연도·자료 | 공개적으로 확인한 적용 범위 | 이 문제에서 사용할 부분 | 명시적 LOSO/전이 합격 수치 |
|---|---|---|---|
| VDI, 2014, VDI 3633 Blatt 1 | 생산·물류·물자 흐름 시뮬레이션의 기본과 연구 수행 | 요구·준비·실행·평가의 절차 | not found(전문 미열람) https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| VDI, 1997, VDI 3633 Blatt 3 | 실험 계획과 평가의 관계 및 입력 품질 | 시험 계획표, 입력 출처, 평가 절차 | not found(전문 미열람) https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 |
| VDI, 2023, VDI 3633 Blatt 13 Entwurf | 데이터부터 모형, 시험 및 결과까지 V&V | 판마다 데이터와 모델 적합성 검토 | 공식 페이지는 draft로 표시; 정식 최종 조항 및 숫자는 not found https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| ISO, 2021, 23247-2 | 제조 디지털 트윈 참조 아키텍처 | 공통 인터페이스와 현장 엔티티 매핑 | not found https://www.iso.org/standard/78743.html |
| ISO, 2014, 22400-2; IEC, 2016, 62264-3 | KPI 및 생산운영관리 활동 | 지표 정의, 의사결정 책임과 경계 | not found https://www.iso.org/standard/54497.html ; https://webstore.iec.ch/en/publication/33511 |
| SEMI E10/E79, 2022 개정판 | 설비 RAM·가동률·생산성 측정 | 고장 노출, 상태, 설비 단위 차이를 명시 | not found https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity |
| SISO CMSD, SISO-STD-008-2010 및 SISO-STD-008-01-2012 | 제조 현장 데이터의 표준 정보 모델(UML/XML) | 공장/설비/공정 입력과 제약의 명세 교환 | 정책 성능의 전이 보증은 not found. Lee, 2015, J. Res. NIST https://doi.org/10.6028/jres.120.016 ; https://www.nist.gov/publications/journey-standard-development-core-manufacturing-simulation-data-cmsd-information-model |
| NASA, 2024, NASA-STD-7009B; 2026, NASA-HDBK-7009B | M&S 생애주기, 프로젝트별 승인 기준과 결과 신뢰성의 관리 | 모델 자격과 개별 결과 승인 분리의 유추 | 제조/물류 필수 규격 아님. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |
| FHWA, 2019, FHWA-HOP-18-036, Traffic Analysis Toolbox III | 조건별 교정, 대안 분석, 반복 수, 빈도 가중 | 우리 시험의 실무 절차에 직접 유용한 인접 분야 사례 | 시드 반복 관련 구체 수치 있음; 다른 공장 LOSO를 강제하는 규정은 아님 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm |

VDA·ASTM·SAE에서 이 질문의 전체 요구(독립 공장/물류 시뮬레이터, 동일 스케줄링 정책, shared baseline 공분산, LOSO와 최악 판 동시구간)를 직접 명시한 공개 규격은 not found. 단순히 분야 명칭이 관련된 규격을 억지로 적용하지 않았다. 표준 전문 적합성 판정/인증은 수행하지 않았다.

### 2.2 가장 직접적으로 유용한 산업 절차: FHWA 2019

[공공 가이드] FHWA는 먼저 수집 데이터로 여행 조건을 구분하고, 각 조건의 대표일과 관측 변화 범위를 이용해 모델을 조정한 다음, 각 대안과 각 조건을 교차하여 실행한다. 조건 자체의 변화는 도로교통의 외생 환경 변화이고 seed 변화는 모델 안 운전자 등의 확률적 변동을 다룬다. 의사결정자의 요구 정확도와 허용오차를 정하고 필요한 반복 수를 계산한다. 출처: FHWA (2019) Ch. 5–6, https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm .

[제안] TAKT에 다음과 같은 승인 절차를 구현한다.

1. 배포 모집단 지정: 공장/물류망/기간/고장 유형/운영조건과 실제 사용 빈도를 결정. 위험 조건은 별도 표시.
2. 정책 비교 전에 각 구조판의 기준 동작을 생산·물류 기록으로 확인. 같은 설비 수가 아니라 병목, 흐름, WIP, 납기 분포, 도크 대기, 정지 사건을 검사.
3. 정책에 허용할 정보 및 행동, 평가 창, 단위, 비용·안전·서비스의 허용 범위를 승인. 현장 책임자 검토 기록 보존.
4. 판별 pilot로 반복 규모 추정. 확증에 사용할 독립 world 집합은 별도 동결.
5. 구조/운영 조건×정책의 차이와 판별 구간을 계산. 조건별 달라지는 효과를 보고하고 실제 빈도 가중 및 위험 조건 시험을 분리.
6. 다른 원천 판에서 봉인 시험. 검증 범위 밖이면 정책 자동 승인 금지, 현행 정책 fallback 또는 현장 검토로 넘김.

이 단계들은 FHWA의 절차를 다른 산업에 옮기고 VDI 실험 계획 및 V&V, NASA 목적별 승인 개념을 결합한 설계안이다. https://ops.fhwa.dot.gov/publications/fhwahop18036/introduction.htm ; https://standards.nasa.gov/node/263 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation .

FHWA의 구체적 반복 수 공식(Ch. 6, 식 15, 20)은 다음과 같다.

$$
N_{\min}=\left\lceil\left(\frac{t_{n_0-1,1-\alpha/2}s}{e|\bar x|}\right)^2\right\rceil.
$$

n_0: 초기 실행 수, s: pilot 결과 표준편차(관심 KPI와 동일 단위), \bar x: pilot 평균, e: 허용 상대 반폭(무차원), t: 양측 t 임계값, N_min: 요구 실행 수(정수). 해당 지침의 초기 실행 4회, 95% 기본 신뢰수준, 교통 분석의 일반적 80–95% 선택, 실제 변화가 아주 작은 교통 조건에서 허용오차 하한 5%는 도로 교통 분야의 지침이다. 예시는 평균 32.7분, SD 1.46분, e=0.05, t=3.182이면 8.07을 올림하여 9회. 출처 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm . 우리 프로젝트의 5% 비용 마진이나 seed 4/9개 합격 규정은 아니다.

[응용] 평균 차이가 0에 가까울 수 있는 짝 비교에는 상대 반폭 대신 절대 반폭 h(비용 단위 또는 %p)를 설정한다.

$$
n_s=\left\lceil(t_{n_0-1,1-\alpha/(2K)}s_{D,s}/h_s)^2\right\rceil.
$$

K는 미리 정한 동시 평가 판 수(한 후보·한 지표의 family), s_D는 시드 짝 차이의 pilot SD, h_s는 의사결정자가 요구한 절대 정확도. 확증 시 구간의 실제 폭을 다시 보고한다. pilot의 SD 자체도 불확실하므로 이 식은 예산 근사이고 확증 표본을 보고 계속 반복을 추가하는 순차시험의 보장은 아니다. 단일 지표가 아니라 필수 지표들 중 가장 요구 수가 큰 경우를 예산 기준으로 삼되 동시추론 family를 별도 정한다. FHWA 가이드의 복제 설계와 FlexSim의 동시 구간 경고를 응용했다. https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm ; https://docs.flexsim.com/en/21.2/Reference/Tools/ExperimenterOptimizer/ExperimenterOptimizer.html .

주의: FHWA Ch. 6의 대안별 분산/두 표본 t 절차를 우리 짝 비교에 그대로 이식하지 않는다. 조건 빈도 가중과 반복 계획은 참고하되 shared baseline과 공통 world의 공분산을 직접 계산해야 한다. 같은 원천 판 내 변형과 여러 독립 공장은 동일하지 않다.

### 2.3 시나리오 설명자와 상호작용 설계

[표준/산업 적용] Lee, Riddick, Johansson (2013), International Journal of Computer Integrated Manufacturing는 CMSD를 생산 현장 관련 엔티티 및 관계 교환에 사용한 사례를 설명한다. Leong, Johansson, Johansson, Lee, Riddick (2008) NIST 수록 사례는 Volvo Trucks에서 CMSD를 두 데이터 시스템과 두 DES 모델 사이 교환 형식으로 사용했다. 이는 독립 모델을 같은 의미로 기술하는 실무 근거이고 동일 정책이 같은 효과를 낸다는 증거는 아니다. https://www.nist.gov/publications/cmsd-manufacturing-simulation-integration-standard-overview-and-case-studies ; https://www.nist.gov/publications/real-world-pilot-implementation-core-manufacturing-simulation-information-model .

[제안] schema는 아래 항목을 입력 manifest와 함께 보존한다. CMSD 호환 여부는 별도 검증한다.

| 구조 설명자 | 예시 정의/단위 | 효과 수정 가설 |
|---|---|---|
| 흐름/연결 | 자원 수, 작업 route 길이(단계), 조립 fan-in(품목 수), 재진입 여부, depot 수 | 특정 점수의 국소 최적이 전체 성능과 일치하지 않을 수 있음 |
| 제품/주문 mix | 제품 종류 수; p_i = 해당 외생 주문 수/전체 외생 주문 수, 합 1 | setup 또는 묶음 처리의 효과 변화 |
| 사전 부하 | \rho_m = \lambda \sum_i p_i E[P_{im}]/c_m | \lambda는 주문/시간, P_im은 주문당 자원 m 명목 처리시간(시간), c_m은 병렬 자원 수; 무차원. 재진입 시 모든 방문시간 포함 |
| 자원 적격성과 병목 | 허용 작업–설비/차량 간선 수, 후보 작업당 적격 자원 수, 명목 용량 | 정책이 선택 가능한 행동 자체가 달라짐 |
| 납기 및 buffer | (납기−release)/명목 처리시간(무차원); buffer 슬롯 수 또는 재고시간 | 제시간 완료 가능한 작업 비중의 변화 |
| 고장 및 외부 교란 | 고장 건/설비 운전시간, MTBF/MTTR(시간), 교통 상태 및 영향 범위 | 고장 대응·재배차 효과의 수정 |
| 관측과 실행 | timestamp 지연(초), 재계획 주기(분/틱), 계산 예산(벽시계 초) | 같은 정책이라도 실행 가능성 차이 |

설명자 수식은 E103 설계 정의이다. 실제 사례에서 이런 요인이 중요했던 근거: Infineon의 mix·부하·설비 적격성 및 setup https://www.anylogic.kr/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf ; Renault의 비율/도장 제약 https://roadef.org/challenge/2005/files/review.pdf ; FHWA의 교통조건 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm .

구조 입력을 정책 실행 후 생성된 WIP, 실제 이용률, 실제 완료량으로 대체하지 않는다. 그것들은 정책의 결과 또는 매개변수일 수 있다. WIP 목표치처럼 사전 설정된 정책 레버는 입력으로 명확하게 분리하고 관측된 WIP와 구별한다.

NIST/SEMATECH e-Handbook, §7.4.3.7의 두 요인 실험은 주효과와 상호작용을 명시한다. https://www.itl.nist.gov/div898/handbook/prc/section4/prc437.htm . 이를 공통 world 짝 비교에 확장한 [제안] 모델:

$$
Y_{asr}=\mu+\alpha_a+\beta_s+\gamma_{as}+b_{sr}+\epsilon_{asr}.
$$

Y는 KPI(예: 비용/run, 정시율 %), a는 arm, s는 구조/조건 셀, r은 world. \mu, \alpha, \beta, \gamma, b, \epsilon은 동일 KPI 단위. b_sr은 공유 외생 세계의 블록 효과. \gamma_as가 정책×조건 상호작용. 독립 world의 차이를 먼저 계산하여 공통 블록을 없앤다. 판마다 이분산이면 별도 분산 또는 cluster 분석을 사용하고 독립 오차 ANOVA를 팔별 로그에 그대로 적용하지 않는다.

$$
D_{sr}=Y_{B,sr}-Y_{A,sr}\quad(\text{비용}),
\qquad D_{sr}=Y_{A,sr}-Y_{B,sr}\quad(\text{서비스}).
$$
$$
\Delta_s=E_rD_{sr},\quad
\widehat\Delta_s=\bar D_s,\quad
\widehat{\operatorname{Var}}(\bar D_s)=s_{D,s}^{2}/n_s.
$$

효과 수정의 간단한 식: 두 구조 설명자 수준 x_0,x_1의 차이

$$
\Gamma=\Delta(x_1)-\Delta(x_0).
$$

\Gamma가 0이 아니면 효과가 그 수준에 따라 변한다. 구조가 서로 독립일 경우 추정 분산은 두 수준 평균 차이의 추정 분산 합; 공통 원천/외생 데이터 공유 시 공분산을 빼야 한다. 다변량 효과 예측의 제안:

$$
\bar D_s=\theta_0+\boldsymbol\theta^\top X_s+u_s+e_s,\quad
\operatorname{Var}(e_s)=v_s,\quad \operatorname{Var}(u_s)=\tau^2.
$$

v_s는 판내 효과 평균 추정 분산, \tau^2는 설명되지 않은 판간 변동(효과 단위 제곱). X는 미리 정한 설명자(표준화 여부와 단위 기록). 소수 구조판에서 설명자 회귀를 과도하게 적합하지 않는다. NIST의 고정 수준 요인 실험과 이 모델의 새 판 외삽은 별개이다. 위 모형의 외삽 보장은 not found. 일반편의 통계적 근거와 구별하여 여기서는 DOE/벤더 적용 방식을 다룬다.

### 2.4 공유 기준판과 과표집을 실험 관리에서 해결하는 방법

[제안] 한 world에서 B, A, C를 비교한다면 원본 B를 immutable reference로 재사용하되 세 실행의 ID를 함께 기록한다. 한 개 기준 복제값을 여러 world의 기준으로 재사용했으면 그 집합 전체를 독립 짝으로 셀 수 없다. 동일 world의 후보 차이는 아래 공분산을 보존한다.

$$
\operatorname{Cov}(B-A,B-C)=\operatorname{Var}(B)-\operatorname{Cov}(B,C)-\operatorname{Cov}(A,B)+\operatorname{Cov}(A,C).
$$

단위는 KPI^2이며 공분산의 선형성에서 나오는 항등식이다. 보고서 표는 arm별 평균 이외에 world별 차이 및 원본 참조 ID를 제공한다. 후보 선택에 쓴 기준 복제와 확증용 기준 복제는 구분한다. 같은 seed 숫자가 같은 외생 사건을 의미하는지 로그로 검사한다. FlexSim의 random stream 및 재현 설정과 실험 결과 데이터베이스는 구현 참고 자료이다. https://docs.flexsim.com/en/21.0/BestPractices/ModelRepeatability/ModelRepeatability.html ; https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html .

FHWA가 조건 빈도에 비례해 각 대안의 결과를 합치는 식(21)을 제공한다. 가중치는 반복 수가 아니라 관측 조건의 일수 비중이다. https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm . E103에서는 다음처럼 응용한다.

$$
p_z=\frac{E_z}{\sum_z E_z},\quad
\widehat\Delta_{\rm deploy}=\sum_z p_z\bar D_z,\quad
\widehat V_{\rm deploy}=\boldsymbol p^\top\widehat{\Sigma}\boldsymbol p .
$$

z: 사업장/운영 조건/고장 원인 사전 층, E_z: 실제 배포 노출량(공장일, 운전시간, 주문 중 하나를 목표에 맞춰 고정), p_z: 목표 모집단 비중, \Sigma: 층별 효과 추정 공분산 행렬. \Delta의 단위는 주지표와 동일하다. 양의 p_z인데 시험이 없는 층은 해당 평균의 식별 불가로 표시한다. 다만 주문 노출의 OTIF를 계산할 때는 주문 수 기반 분모와 공장일 기준 평균을 혼동하지 않는다. 비율은 전체 분자/분모 합으로 추정하는 계약도 별도로 보존한다.

희귀 고장을 균등하게 많이 주입한 평균은 stress-balanced 결과로 따로 명명. 예를 들어 원인 A/B의 실제 비율을 99/1%로 가정하면 동일 표집한 두 층의 단순 평균 대신 0.99\Delta_A+0.01\Delta_B를 계산한다(가상 산술, 실제 고장 비율 not found). p_z 자체가 추정이면 그 불확실성까지 반영한다. 동일 실행에 여러 고장이 들어 있으면 중복 노출을 명시하고 joint condition 또는 world 단위 군집을 쓴다. 위험 조건 성능이 기준 이하인 것을 낮은 배포 가중치로 정당화하지 않는다.

### 2.5 LOSO의 현장 구현과 승인 단계

[도구 기능] scikit-learn의 LeaveOneGroupOut은 하나의 그룹에 속한 모든 표본을 테스트로 보내고 나머지만 훈련에 남긴다. 여러 실험을 그룹으로 구분하는 예가 공식 문서에 있다. https://scikit-learn.org/stable/modules/cross_validation ; https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.LeaveOneGroupOut.html .

[산업 평가 근거] Renault는 공개 A/B 자료로 개발하고 숨겨진 X 자료에 동일 제출 프로그램을 실행하는 절차를 사용했다. 이는 봉인 정책 시험의 현실적 선례다. 하지만 A/B와 X 사업장 출처가 모두 완전히 배타적이라는 뜻은 아니며, X는 최종적으로 공개되었다. 현대 모델 평가에 X를 재사용할 때는 별도의 새 봉인 사례가 필요하다. https://roadef.org/challenge/2005/files/review.pdf ; https://roadef.org/challenge/2005/en/sujet.php .

| 검증 단계 | train/개발 허용 | test에서 허용 | 결과 의미 |
|---|---|---|---|
| 판내 새 seed | 구조와 입력을 알고 정책 개발 | 새 world, 미래 정보 금지 | 동일 판 재현 |
| leave-one-condition-out | 같은 판 다른 외생 조건 | 제외 조건 전체 | 조건 강건성, 구조 전이와 구분 |
| leave-one-structure-out | 다른 구조판 | 제외 구조판의 사전에 사용 가능한 X | 구조 전이 |
| leave-one-source-family-out | 다른 사업장/자료원만 | 제외 원천의 모든 파생 판 | 외적 적용성 평가 |
| 최종 봉인판 | 개발판 내 LOSO, 선택과 파라미터 고정 | 시험 담당자가 공개한 입력과 사전 계약만 | 독립 확증, 결과를 본 후 재튜닝 금지 |

폴드 j의 예측 정책을 \pi^{(-j)}=Fit(D_{g\ne j})로 두고, 시험 지표는 \widehat\Delta_j(\pi^{(-j)},B_j)이다. Fit에는 스케일링, 특징 선택, 임계값 튜닝, 후보 선정, fallback 결정이 포함된다. 그룹 g는 source_family_id 또는 structural_scenario_id. 모델 교정용 현장 입력 사용과 시험 결과를 보고 정책 파라미터를 최적화하는 행위는 분리한다. zero-shot(정책 고정)과 제한된 적응(미리 정한 데이터량/예산으로 갱신)을 다른 실험으로 보고한다. 각 폴드는 다른 정책을 만들 수 있으므로 LOSO의 평균을 최종 고정 정책의 성과로 부르지 않는다. 그룹 split의 근거는 위 scikit-learn 문서, 봉인 평가의 산업 근거는 Renault/Air Liquide 대회 규정 https://roadef.org/challenge/2016/files/Challenge_ROADEF_EURO_AL_2016_rules_120715.pdf .

신규 공장에서는 모델의 현장 KPI 일치 여부를 먼저 확인한다. 그 뒤 정책을 offline replay/시뮬레이션, 필요 시 사람 승인 기반 shadow mode, 제약을 만족한 제한 적용, 운영 후 모니터링으로 단계화한다. 이는 이 프로젝트의 위험 기반 승인 제안이지 위 규격이 이 단계명을 강제한다는 뜻이 아니다. NASA 프로젝트별 승인 기준 및 FHWA 현장 모델 교정 근거 https://standards.nasa.gov/node/263 ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm .

## 3. (c) 실무에서 쓰는 수치와 직접 산업 사례

### 3.1 상용 시뮬레이터: 무엇을 구현하며 무엇을 보장하지 않는가

| 제품/문서(발행자, 공개 버전) | 문서에 실제로 있는 기능 또는 수치 | 전이 평가를 위한 추가 요구 |
|---|---|---|
| AnyLogic Help, Parameter variation 및 API (동적 공식 문서, 별도 연도 not found) | 범위/자유 입력 변화, fixed 또는 variable replications, min/max 반복과 confidence/error 설정, snapshot 시작. API는 80, 90, 95, 98, 99, 99.9% confidence 상수 제공 | arm 공통 사건과 구조 그룹 분할, 다중 비교 family 및 최종 독립 시험은 별도. https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://anylogic.help/api/com/anylogic/engine/ExperimentParamVariation.html |
| FlexSim 23.2 Experimenter 및 21.2 통계표 | 모델 입력 조합·반복·최적화·결과 DB; 90/95/99% 평균 구간 표시 옵션 및 개별 구간과 동시 포함확률 차이 안내 | 그룹별 holdout, 짝 차이, 공유 baseline, 조건 가중을 추가. https://docs.flexsim.com/en/23.2/Reference/Tools/Experimenter/Experimenter.html ; https://docs.flexsim.com/en/21.2/Reference/Tools/ExperimenterOptimizer/ExperimenterOptimizer.html |
| FlexSim Software Primer 5th ed. (벤더 자료) | 일반적 시작점으로 10–30 replications를 언급하되 변동과 시간에 따라 달라진다고 설명 | 이 수치는 보편 표본 수가 아님. 실제 분산 및 허용오차에 맞춰 추정. https://www.flexsim.com/wp-content/uploads/2025/03/FlexSim-Software-Primer_5th-ed.pdf |
| Simio, Intelligent Adaptive Process Digital Twin Optimization and Experimentation, 백서 | 반복 결과의 평균/구간 및 SMORE에서 평균 구간, 분위수, 결과 범위를 구분하여 비교; 통계적 선택 도구 필요성 설명 | 한 모델에서 best scenario 선정과 새 공장 generalization 구분. https://www.simio.com/whitepapers/simio-intelligent-adaptive-process-digital-twin-optimization-and-experimentation |
| Siemens Software, Plant Simulation 29 Experiment Manager 공식 영상 설명, 2025-02-10 | 입력·출력 정의, random seed, observations per experiment, end time, 통계 보고 및 실험 설계 소개 | 공장별 타당성과 새 구조 정책 승인 증거는 별도 필요. https://www.youtube.com/watch?v=HKDhTbohV6M |

도구의 GUI 옵션 존재는 그 방법의 산업 도입률이나 전이 정확도를 입증하지 않는다. 여러 실행이 자동 중단되는 variable replication의 명목 구간도 최종 선택 후 검증 구간과 같다고 가정하지 않는다. 모든 제품의 내부 알고리즘이 우리 CRN/LOSO/최악 판 계약을 자동 지원한다는 근거: not found. FlexSim Primer의 수치와 공식 문서에서 일부 PDF 이미지 조회가 실패하거나 전문을 확인하지 못한 경우에는 공개된 텍스트에 한정했다. 벤더 문서는 기능 근거이지 독립 효과 검증 자료가 아니다.

### 3.2 Infineon Dresden: 전이의 결정적 조건은 mix·workload·제약이다

Allgeier, Henriette; Flechsig, Christian; Lohmer, Jacob; Lasch, Rainer; Schneider, Germar; Zettler, Benjamin (2020), “Simulation-based Evaluation of Lot Release Policies in a Power Semiconductor Facility – A Case Study”, Proceedings of the 2020 Winter Simulation Conference, pp.1503 ff. 대학과 Infineon 공동 연구. 저자 원문 https://www.anylogic.kr/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf ; WSC 공식 목차 https://www.informs-sim.org/wsc20papers/at_a_glance.html .

논문은 실제 pre-assembly 자료를 바탕으로 결정론적 DES를 구현하고 전문가 및 MES 결과와 확인했다. 이전/현행 open-loop release와 closed-loop 정책을 비교한 뒤 product mix·workload·정책의 요인 설계를 수행했다. 공정 세부 경로는 기밀 때문에 생략되어 있다. 이는 실제 자료에 기반한 시뮬레이션 비교이지 현장 A/B 무작위 정책 도입 결과가 아니다.

| 관찰/설계 | 논문 수치·분모·조건 | 해석 |
|---|---|---|
| 모델 구조 | 9개 work center, 60개 tool, 289개 제품 유형, full lot 25 wafers, 운송계 한도 700 lots(§3) | 특정 공장 부분 모델의 명세 |
| 2단계 설계 | 3개 release policy × 3 workload × 2 product mix = 18 구성, 논문 전체 69 parameter variations(§3, §6) | 18 구성/69 변형은 18/69개의 독립 공장이 아님 |
| WIP 범위 | 낮음 10–250, 중간 251–450, 높음 451–700 lots(§4) | 이 사례의 실험 구간일 뿐 다른 판에 적용할 표준 WIP 아님 |
| 저부하 | 납품 신뢰성 100%(§4) | ceiling 때문에 서비스 개선을 구분하기 어려운 조건 |
| high workload/high mix | CONWIP 대비 WR/CONSTWL의 상대 OTD 개선 최대 17.2%/18.8%, tardiness 개선 최대 76%/68.5%(§4) | 각 기준 KPI에 대한 논문 상대 비교, %p가 아니며 전체 평균/CI가 아님 |
| 성능 방향 | 저 WIP에서는 throughput·병목 이용률 기준으로 CONWIP 우세인 조건, 높은 부하/다품종에서는 WR·CONSTWL의 납기 관련 우세 조건(§4–5) | 최적 정책이 평가 지표 및 운영 조건에 의존 |

모든 행의 출처: 위 논문 §3–5 및 결론 https://www.anylogic.kr/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf . 수치는 원문 서술로 확인했다. PDF 페이지 screenshot 요청은 cache miss로 실패했으며 곡선에서 추가 숫자를 추정하지 않았다. AnyLogic의 저자/사례 소개 https://www.anylogic.com/resources/articles/optimizing-semiconductor-production-process-with-simulation-software/ 에서도 mix가 커질 때 정책 차이가 커지고 최선 정책이 workload/WIP에 따라 달라진다는 설명을 확인했다. PDF에 대한 접근 가능한 텍스트와 공식 학회 목차로 보완했다.

[조건부] 이 논문의 release 정보, 결정론적 시간, 병목 및 AMHS 제약을 우리의 확률적 장기 물류/제조판과 동일시할 수 없다. 같은 %를 보장하는 다른 fab·장기 장애 조건·독립 paired CI는 not found. 다만 구조/환경 설명자와 상호작용을 시험해야 한다는 직접 산업 근거로 유용하다.

### 3.3 Renault: 실제 공장 자료로 개발/최종 평가를 구분한 사례

Solnon, Christine; Cung, Van Dat; Nguyen, Alain (Renault); Artigues, Christian (2008), “The car sequencing problem: Overview of state-of-the-art methods and industrial case-study of the ROADEF’2005 challenge problem”, European Journal of Operational Research 191, 912–927, https://doi.org/10.1016/j.ejor.2007.04.033 ; 저자 논문 https://roadef.org/challenge/2005/files/review.pdf .

실제 자동차 순서 문제는 옵션 비율 제약 외에 도장 배치/색상 변경을 포함한다. 당시 Renault의 사내 simulated annealing 해도 비교용으로 제공했다. 기존 생산계획 순서를 생산 6일 전에 산출하고 현장 재순서를 제한하는 사업 조건이 평가의 배경이었다. 논문 pp.920–921, §6. 원문 PDF p.920의 이미지 확인 및 pp.921–922 텍스트 확인.

| 시험 묶음 | 공개된 수치 | 의미 |
|---|---|---|
| A | 16 instances, 6개 공장 자료 | 초기 자격 시험 |
| B | 45 instances, 10개 공장 자료, 3개 목적 우선순위 구성 | 개선 및 튜닝 |
| X | 19 instances, Renault/Dacia 유럽·Mercosur 조립라인의 생산일 자료 | 당시 비공개 최종 평가 |
| X 중 Table 1 예 | 028_2: 65 cars, 6 ratio constraints, 4 colors; 024: 1,319 cars, 18 ratio constraints, 15 colors | 크기·제약이 다른 원천 자료 |
| 실행 조건 | 프로그램당 5회, 회당 10분, 동일 시험 시스템 | 실행예산 통제; 5회는 알고리즘 실행 반복이지 공장 모집단 표본 수가 아님 |

출처: Solnon et al. (2008), §6.1–6.2, Table 1 https://roadef.org/challenge/2005/files/review.pdf . 일부 제약과 목적 순위는 대회를 위해 조정되었고, A/B/X가 사업장 단위로 완전히 분리되었다는 근거는 not found. 동일 도로교통·고장 시계열을 반복하는 DES가 아닌 정적 순서 최적화의 검증 설계 선례로만 사용한다.

원문 목적식의 의미를 유지한 표기:

$$
J(\sigma)=w_{CC}N_{CC}(\sigma)+w_{PR}N_{PR}(\sigma)+w_{NPR}N_{NPR}(\sigma).
$$

\sigma: 자동차 순서, N_CC: 색상 변경 횟수(전날 마지막 차량과의 변경 포함), N_PR/N_NPR: 우선 및 비우선 옵션 비율 제약 위반 수, w: 각 사건당 대회 점수 가중. 세 가중은 1, 10^3, 10^6의 순열이며 우선 제약 가중이 비우선보다 크다. 최적화 점수이지 실제 화폐 원가가 아니다. 출처: 같은 논문 p.920 https://roadef.org/challenge/2005/files/review.pdf ; 공식 checker/문제 정의 https://roadef.org/challenge/2005/en/sujet.php .

TAKT는 이 선례로부터 단순 경제 점수보다 우선순위·위반 계약을 명시할 필요가 있다. 정책이 새 판에서 불가능한 행동을 내놓거나 사전 안전 제약을 위반한 경우 비용 이득과 별개로 실패 처리한다.

### 3.4 기타 벤더 사례와 수치 해석

| 사례 | 보고 수치/비교 | 한계 및 출처 |
|---|---|---|
| Gabriel Goyheix·Maximo Lambruschini(Eurystic), AnyLogic Conference 2021, 금속 mesh 공장 스케줄링 | 생산 10% 증가라는 벤더 보고; 계획 기간 최소 한 달; 스케줄 작성이 며칠에서 몇 시간 이하로 단축되었다고 보고 | 원래 생산량/기간, 다공장 표본, paired CI not found. https://www.anylogic.com/resources/case-studies/production-scheduling-software-tool-for-metal-meshes-factory/ |
| Focus Group, 강관 제조 스케줄링, AnyLogic 사례 페이지(연도 not found) | 조정 작업 3시간→3분; 추가 678톤/주 및 813,000달러/주는 전망치 | 계획 속도와 생산의 예상 효과 구분. 실현된 장기 A/B 효과와 CI not found. https://www.anylogic.com/resources/case-studies/steel-pipe-manufacturing-scheduling-with-simulation-software/ |
| Braden Butkovich·Dominic Finazzo(Bravo Delta), AnyLogic Conference 2023, Mayco 자동차 공급사 | CAD·계획을 사용하여 설비 도입 및 설정 조합의 수요 충족 가능성을 모델에서 확인 | 독립 사업장 전이 효과 크기 not found. https://www.anylogic.com/resources/case-studies/production-planning-optimization-for-an-automotive-supplier/ |
| Intel 부품 수리/예비품, AnyLogic 벤더 사례(연도 not found) | 고장률, 예비품, 수리 용량 변화 시험으로 공급업체 협상 지원 | 여러 공장을 언급하지만 공장별 공개 효과/비용/구간 not found. https://www.anylogic.com/resources/case-studies/simple-simulation-model-helps-intel-avoid-production-plant-downtime/ |

이 사례들은 성공적으로 보고된 도구 활용 또는 운영 결과이지, 실패를 포함한 대표적 업계 표본이 아니다. 사례 수치의 분모가 없는 부분은 임의 복원하지 않았다. 산업 전체의 효과 범위 및 업체 간 효과 순위: not found. 특히 전망과 현장 실적, 모델 점수와 실제 비용을 분리한다.

## 4. (d) 공개 검증 재료: 외부 원천과 사용 조건

다음은 기존 일반편과 다른 자료들이다. 공개 주소 및 데이터 명세를 확인했으나 파일을 실제 다운로드·전체 파싱·실행하지 않았다. 독립 parameterization은 같은 생성기에서 seed만 바꾼 것이 아니라 외부 운영자료 또는 별도 기업/모델로 입력을 만든다는 의미다. 자료가 정적 최적화, 운영 로그 또는 완전 DES인지 구별한다.

| 자료/출처 | 구조·공개 수치 | 접근 조건 | 적용 범위 및 한계 |
|---|---|---|---|
| Renault ROADEF 2005, 실제 여러 조립 공장 순서 자료 | 16/45/19개 A/B/X 인스턴스, 옵션·색상·비율 제약, 과거 baseline 및 checker에 관한 문헌 | 무료 다운로드 링크, Renault는 challenge 및 research purpose 제공 명시. 상업 제품 탑재/재배포 일반 허가 not found | 독립 공장 유래 원천의 순서 결정 검증. 설비 고장/동적 운송/부품 결품 장부는 별도. https://roadef.org/challenge/2005/en/sujet.php ; https://roadef.org/challenge/2005/files/review.pdf |
| Air Liquide, ROADEF/EURO 2016, inventory routing | A/B/X 세트, 사업 및 기술 제약, solution checker. 최종 결과는 30분 CPU 조건, B와 B+X 점수 별도 표시 | 공식 데이터·문제·규정 링크; 참여 프로그램 권리는 팀에 있으며 데이터의 상업 재사용 라이선스 not found | 산업 가스 재고 및 운송 계획이라는 별도 회사/산업 구조. 계획 입력을 확률적 DES에 변환할 때 실제 교란 분포는 not found. https://roadef.org/challenge/2016/en/instances.php ; https://roadef.org/challenge/2016/en/sujet.php ; https://roadef.org/challenge/2016/en/finalResults.php ; https://roadef.org/challenge/2016/files/Challenge_ROADEF_EURO_AL_2016_rules_120715.pdf |
| Merchán, Arora, Pachon, Konduri, Winkenbach, Parks, Noszek (2022), Transportation Science, Amazon/MIT Last Mile Routing Research Challenge | 2018년 미국 5개 대도시 9,184 routes, 개발 6,112/평가 3,072, route/stop/package 속성 | CC BY-NC 4.0, AWS 계정 없이 public bucket 조회 가능; 상업적 사용은 별도 권리 확보 | 서로 다른 도시/배송 station별 운영 자료의 holdout. 주소가 익명화되고 실제 운행의 거리/시간·순서가 존재하나 정적 경로 데이터에 가깝고 자동차 조립 자재 네트워크/실제 대체 정책 결과가 아님. https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://doi.org/10.1287/trsc.2022.1173 ; https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt |
| Olaitan (2018), Mendeley Data V2, Simulation Input Data | 고혼류 제조 실제 4개월, 18,782 items, 도착·공정·처리시간·작업자 및 가용일/시간 | CC BY 4.0, 데이터 출처 표시 | 독립 제조 입력으로 유용하지만 단일 원천. 다른 사업장 또는 두 정책 A/B 실제 실행 자료라고 주장할 수 없음. https://data.mendeley.com/datasets/mfw36tn9xy/2 ; https://doi.org/10.17632/mfw36tn9xy.2 |
| Hoffman, Dadfarnia, Drozdov, Sharp (2022), NIST Simantha | 제조 DES 및 대체 유지보수 정책 반복, 병렬 복제 지원 | NIST 공개 자료 및 소프트웨어 링크. 세부 배포 라이선스/외부 데이터의 권리 확인 후 사용 | 두 번째 독립 실행 구현을 위한 도구. 기본 예제가 독립 실측 공장인지 not found. https://www.nist.gov/services-resources/software/simantha-simulation-manufacturing ; https://doi.org/10.18434/mds2-2530 |
| Li, Jiahang; Li, Xinyu; Gao, Liang (2024), Zenodo v1, FJSP-F benchmark; 대응 논문 Li et al., IEEE TASE | fixture까지 고려한 20 instances, 3 jobs/4 machines/2 fixtures부터 20 jobs/10 machines/12 fixtures까지의 규모 | 공개 ZIP 목록은 확인했으나 재열람 429 오류; 정확한 라이선스 not found | 별도 산업 사례 기반 문제의 자원 적격성 시험. 정적 자료이고 실제 독립 공장 분포 및 동적 고장 정보는 not found. https://zenodo.org/records/11526695 ; https://doi.org/10.1109/TASE.2024.3485810 |

### 4.1 데이터 수용 순서 및 독립성

[제안] Renault 및 Olaitan은 제조 검증의 별개 원천, Air Liquide 및 Amazon은 운송 검증의 별개 원천으로 등록한다. 두 원천의 목적과 행동 공간이 다른 경우 동일 정책 코드를 무리하게 이식하지 말고 공통 정책 개념(우선순위/보류/자원 적격성)을 별도 인터페이스로 제한한다. 정책 가정 및 지표가 맞지 않는 경우 전이 결과를 합치지 않는다.

- Level 0: 외부 문제의 제약 checker와 결과 검증. (정적 산업 문제)
- Level 1: 독립 운영 기록의 입력 분포, 초기 상태 및 기준 운영 KPI 재현. (로그 replay)
- Level 2: 독립적으로 작성한 구조와 교란 모델, 복수 정책의 공통 world 실험. (DES)
- Level 3: 승인된 실제 운영에서 동일 정책의 검증 및 모니터링. (실제 현장)

공개 자료로 Level 0/1을 구성할 수 있지만 위 모든 자료의 Level 2/3 결과는 not found. 자료 원문에 없는 고장 분포 등을 합성 입력으로 추가할 때 synthetic 플래그를 붙이고 현장 실측으로 바꾸어 표현하지 않는다. 파생 판에는 원본 파일의 hash, 다운로드 버전, 라이선스, 변환 코드, 누락/대체 필드, 소스 계열 ID를 보존한다. 이 설계의 출처 근거는 산업 대회의 checker와 NIST CMSD 표준화 및 FHWA의 목적별 교정 https://roadef.org/challenge/2005/en/sujet.php ; https://roadef.org/challenge/2016/en/instances.php ; https://www.nist.gov/publications/cmsd-manufacturing-simulation-integration-standard-overview-and-case-studies ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm .

Amazon 자료의 기존 train/evaluation 구분을 그대로 사용하는 것과 도시/역(station) 전체를 배제하는 검증은 별개다. 공식 주최 측 자료에는 station code, 운행 날짜, 차량 용량, 관측 순서 및 운행시간 등이 있다고 설명한다. https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 . 관측 후 확정된 실제 운행시간을 예측 값으로 누출하지 않는다. CC BY-NC 자료는 commercial TAKT 내 배포를 별도 허가 없이는 계획하지 않는다. 공용 대회 X는 이미 공개되었으므로 새로운 독립 담당자가 선정한 그룹 또는 다른 사업장으로 최종 평가를 구성한다.

### 4.2 외부 실험 실행 명세(제안, 미실행)

제조: Renault 다운로드 페이지에서 instance A/B/X와 checker 버전을 고정한다. 사내 simulated annealing 결과를 활용할 수 있는 경우 기준 정책의 원본으로 보존하되, 파일 가용성과 기준 재현 여부를 확인한다. 동일 제약·시간 예산에서 현행 후보의 정적 sequence generator를 돌린다. 단위는 원문 목적 점수/instance, 위반 건/instance, 벽시계 초/solve. 같은 생산일의 목표 우선순위 변형은 같은 원천으로 그룹화한다. 제약을 맞추지 못하면 infeasible로 보고한다. https://roadef.org/challenge/2005/en/sujet.php ; https://roadef.org/challenge/2005/files/review.pdf .

운송: Air Liquide 데이터 v2 A/B/X와 checker v2.2를 기준으로 한다. 가능한 해의 수송 및 재고 관리 비용/대회 점수와 미실행 건을 분리한다. 실제 계획을 그대로 DES 입력으로 읽을 때 외생 수요 예측과 실제 수요를 구분할 수 없으면 정적 실험으로만 판정한다. 제조 inbound에 없는 탱크/벌크 제약은 adapter의 구조 차이로 문서화한다. https://roadef.org/challenge/2016/en/instances.php ; https://roadef.org/challenge/2016/en/sujet.php .

공개 Amazon 다운로드 경로 예시(자료 페이지에 있는 공식 CLI):

~~~sh
aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/
~~~

출처 https://registry.opendata.aws/amazon-last-mile-challenges/ . 도시 또는 station 단위 group manifest를 만들어 미공개 route 순서를 추론에 주지 않고 사후 평가에만 사용한다. 실제 자동차 inbound에서 동일 policy gain, 공통 장부, 실제 per-seed 차이: not found. 이 보고서에서는 외부 파일 미다운로드이므로 그 실험의 결과 숫자/CI를 제시하지 않는다.

## 5. (e) 재현 가능한 산업형 평가: 최악 판, 기준, 봉인 사례

### 5.1 제품에서 사용할 통계 카드

표준이 보장하는 절차와 통계적 주장 자체를 나눈다. 아래 식은 E103용 설계 및 통계 항등식이며 특정 산업 규격의 인증 수식이 아니다. 근거: FHWA 반복 및 조건별 가중 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm ; NIST의 요인 실험 https://www.itl.nist.gov/div898/handbook/prc/section4/prc437.htm ; FlexSim 동시 구간 경고 https://docs.flexsim.com/en/21.2/Reference/Tools/ExperimenterOptimizer/ExperimenterOptimizer.html .

$$
\bar D_s=\frac{1}{n_s}\sum_r D_{sr},\quad
s_{D,s}^2=\frac{\sum_r(D_{sr}-\bar D_s)^2}{n_s-1},\quad
v_s=s_{D,s}^2/n_s .
$$
$$
L_s=\bar D_s-t_{1-\alpha/(2K),n_s-1}\sqrt{v_s},\quad
U_s=\bar D_s+t_{1-\alpha/(2K),n_s-1}\sqrt{v_s}.
$$

D는 개선(양수가 좋음), n_s는 독립 world 짝 수, K는 동시 비교 구조판 수, \alpha는 family 오류율, v_s는 평균 차이 분산(KPI^2), L_s/U_s는 판별 효과 구간(KPI 단위). Bonferroni 합집합 상계로 각각 유효한 구간이라면 K개 구간이 동시에 참값을 포함할 확률은 적어도 1−\alpha이다. t 구간에는 독립 world 및 평균의 정규 근사 조건이 필요하다. 후보 또는 필수 KPI가 추가되는 경우 family 크기와 검정 방식을 사전에 수정한다. 최악 판 효과 \Delta_min의 구간은 동시에 덮는 사건에서

$$
\Delta_{\min}=\min_s\Delta_s,\quad
[\min_s L_s,\min_s U_s].
$$

이는 시험한 고정 판 집합의 평균 효과 중 최악이다. 한 판에서 최악 seed의 결과, 실제 공장 모집단 전체의 최악, 새 판의 예측구간과 다르다. 실무에서 리스크를 표시할 때 평균의 CI와 run 결과의 분위수(예: 손실의 95번째 백분위)를 분리한다. Simio의 SMORE 설명 https://www.simio.com/whitepapers/simio-intelligent-adaptive-process-digital-twin-optimization-and-experimentation 과 FHWA 2004판에서 최악 실현 결과와 확률적 분위수를 구분하는 절차 https://ops.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm 참고. FHWA 2004의 정규 가정 분위수는 극단적 실제 최악을 보증하지 않는다.

독립적인 교환가능 판을 가정한 단순 모멘트 이질성(설명용):

$$
\hat\mu=\frac{1}{K}\sum_s\bar D_s,\quad
\hat\tau^2=\max\{0,\operatorname{Var}_s(\bar D_s)-K^{-1}\sum_s v_s\}.
$$
$$
SE_{\rm RE}=\sqrt{(\hat\tau^2+K^{-1}\sum_s v_s)/K},\quad
PI_{\rm approx}=\hat\mu\pm t_{.975,K-1}\sqrt{\hat\tau^2+SE_{\rm RE}^2}.
$$

\hat\mu와 \hat\tau 및 PI의 단위는 효과의 단위이며 \hat\tau^2는 그 제곱. Var_s는 K−1 분모의 판평균 표본 분산. 이 모멘트 차감은 판내 추정오차를 빼서 판간 변동의 크기를 보는 설명용 근사이다. 엄밀한 보장 또는 VDI/FHWA 지정 식이 아니다. 통계 배경은 기존 일반편 Higgins, Thompson & Spiegelhalter (2009), JRSS A, https://doi.org/10.1111/j.1467-985X.2008.00552.x (이질성/예측구간에 한해 재인용). 적은 K·비대표 선택·비정규·상관된 판에서는 이 PI의 커버리지를 보장할 수 없다. 판 간 실제 공분산이 있으면 모멘트 식의 독립 가정을 재검토한다. 대표성이 없다면 표본 SD와 관측 판의 동시구간이 일차 결과이고 가상 random-effect PI는 민감도 표시이다.

### 5.2 이 채팅에서 직접 실행한 운송 배차 예제(합성)

목적은 현장 성과 추정이 아니라 **다양한 구조에서 vendor 실험 결과를 어떤 판정으로 연결할지**를 보여주는 것이다. 일반편의 제조 FIFO/SPT 예제와 다른, 동적 주문의 단순 차량 배차 실험을 작성했다. 모든 수치와 파라미터는 합성 상수이며 현장 실측에서 교정한 것이 아니다. 계산은 일반 채팅에서 Python으로 실행했다.

각 실행 100개 주문, 도착 간격 지수 분포(평균 gap 분), 긴 trip 확률 0.35, 명목 운행시간의 0.8~1.2배 균등분포 실제 운행시간(분), 두 종류의 납기 여유를 부여. 각 주문은 차량 한 대를 왕복 동안 점유하고 왕복 종료에 완료를 기록하는 단순 surrogate이며 실제 고객 도착 시점이 아니다. 한 판에서 FIFO(먼저 공개된 가용 주문)와 EDD(납기 빠른 가용 주문)를 동일 외생 주문 목록으로 비교한다. 가용 차량을 ID 오름차순으로 검사하고 tie-break는 주문 ID. 실제 운행시간 난수는 정책 점수에 사용하지 않는다. 후보 선정/튜닝 없이 정책 두 개를 고정했다. 모든 주문을 drain하여 완료하고, 분모는 외생 주문 100개로 고정. 지표는 단순 주문 정시 완료율(%)이다.

| 판 | 차량 수 | 평균 도착 간격(분) | 짧은/긴 왕복 명목 시간(분) | 짧은/긴 납기 여유(분) | 적격성 |
|---|---:|---:|---|---|---|
| 1 개발 | 1 | 12 | 6/20 | 15/70 | 모두 가능 |
| 2 개발 | 2 | 8 | 7/22 | 14/80 | 모두 가능 |
| 3 개발 | 2 | 9 | 8/28 | 18/100 | 긴 주문은 차량 0만 가능 |
| 4 개발 | 3 | 6 | 7/24 | 17/95 | 긴 주문은 차량 0만 가능 |
| 5 봉인 역할 | 2 | 6 | 5/36 | 60/8 | 모두 가능 |

5번은 긴 주문의 명목/실제 운행시간보다 납기 여유가 짧은 극단 조건으로 설계했다. 그런 주문을 우선하는 정책의 위험을 드러내기 위함이다. 실제 공장 고장이나 주문 분포를 추정한 것이 아니며, 개발판과 봉인 역할 판은 동일 연구자가 만든 것이어서 진정한 독립 외부 블라인드가 아니다. 실행 중 파라미터 설계를 탐색했고 최종 합성 예제를 선택했다. 따라서 아래는 확증적 현장 통계가 아니며 신뢰구간은 고정한 최종 예제 설계 조건에서의 계산 시연이다. 배포 정책 우월성으로 일반화할 수 없다.

40개 seed 짝/판, 5판 × 40짝 × 2팔 = 400회 실행. seed = 41000 + 1000*s + r (s=0..4, r=0..39). 독립 의사난수 실현을 서로 다른 seed로 생성. 주지표 정시율의 차이 EDD−FIFO, 단위 %p. 동시 95% 양측 구간은 K=5, df=39, t_{0.995,39}. 동일 100주문을 각 팔에서 비교.

| 판 | FIFO 정시율 % | EDD 정시율 % | D %p | SE %p | 동시 하한 %p | 동시 상한 %p |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 36.275 | 41.525 | 5.250 | 0.722 | 3.295 | 7.205 |
| 2 | 72.450 | 80.975 | 8.525 | 0.682 | 6.678 | 10.372 |
| 3 | 73.000 | 73.125 | 0.125 | 0.518 | −1.277 | 1.527 |
| 4 | 74.900 | 74.350 | −0.550 | 0.147 | −0.949 | −0.151 |
| 5 (held-out 역할) | 20.775 | 10.500 | −10.275 | 1.380 | −14.011 | −6.539 |

출처: 아래 완전 재현 코드의 채팅 직접 실행 결과(반올림 3자리), 외부 출처가 아닌 합성 실험. 추론식 근거는 §5.1의 FHWA/FlexSim 및 통계 배경 자료이다. t 근사이며 distribution 진단 및 선택 편향 보정은 하지 않았다.

| 통계량 | 개발판 1–4 | 전체 1–5(사후 기술) |
|---|---:|---:|
| 균등 판 평균 D, %p | 3.338 | 0.615 |
| 관측 판평균 SD, %p | 4.321 | 7.146 |
| 모멘트 \tau^2, (%p)^2 | 18.348 | 50.424 |
| 모멘트 \tau, %p | 4.283 | 7.101 |
| 가상 교환가능 새 판 PI, %p | [−11.930, 18.605] | [−21.005, 22.235] |

최악 판은 5번이고 시험 집합 최악 효과의 동시구간은 [−14.011, −6.539]%p. 개발판만의 평균은 개선을 나타내지만 4번도 작은 악화가 있다. 개발 판 평균이 전체 양의 성능을 의미하지 않고 최종 5번에서 명백한 악화가 관측된다. 개발판의 근사 PI는 이미 0을 포함하며 5번 결과가 안에 있다고 해서 새 판의 커버리지가 입증되는 것은 아니다.

[직접 계산] 개발판만 대상으로 단순 평균 효과 예측의 LOSO: 아래 각 행의 예측은 제외판 외 3개 평균이며 후보 EDD는 고정이다.

| 제외판 | 예측 D, %p | 관측 D, %p | 관측−예측, %p |
|---|---:|---:|---:|
| 1 | 2.700 | 5.250 | 2.550 |
| 2 | 1.608 | 8.525 | 6.917 |
| 3 | 4.408 | 0.125 | −4.283 |
| 4 | 4.633 | −0.550 | −5.183 |

최종 봉인 역할 판을 제외한 예측 3.3375%p 대비 5번 효과 −10.275%p, 오차 −13.6125%p. 단순 평균 예측의 약점을 확인하는 설명이다. 4개 개발판으로 다변량 효과 수정 회귀를 적합하지 않는다. 새 판에 EDD를 제한하려면 사전 관측 가능한 '명목 trip/납기 여유' 및 적격성 등으로 적용 범위를 설정하고 또 다른 봉인 판에서 검증해야 한다. 개선 후 결과를 본 동일 5번은 새 확증 표본으로 다시 세지 않는다.

### 5.3 전체 재현 코드

Python 3 + SciPy. 외부 자료 불필요. 생성한 주문의 actual duration은 환경 전이에만 사용한다. 수치 출력은 위 표와 일치한다. 개발 중 사용한 별도 탐색 버전은 포함하지 않으며 아래는 위 최종 예제를 정확히 재현하는 코드이다.

~~~python
import random, statistics as st, math, heapq
from scipy.stats import t

# fleet, mean gap(min), nominal short/long trip(min),
# due allowance short/long(min), restricted long trip eligibility
S = [
    (1, 12, (6,20), (15,70), False),
    (2, 8, (7,22), (14,80), False),
    (2, 9, (8,28), (18,100), True),
    (3, 6, (7,24), (17,95), True),
    (2, 6, (5,36), (60,8), False),
]
N=100
R=40

def make(s,r):
    m,gap,nom,allow,restricted=S[s]
    g=random.Random(41000+1000*s+r)
    a=0
    jobs=[]
    for j in range(N):
        a+=g.expovariate(1/gap)
        k=int(g.random()<.35)
        duration=nom[k]*g.uniform(.8,1.2)
        d=a+allow[k]
        jobs.append((a,k,nom[k],duration,d))
    return jobs

def run(s,jobs,rule):
    m,_,_,_,restricted=S[s]
    q=[]
    free=set(range(m))
    done={}
    events=[(a,0,j) for j,(a,*_) in enumerate(jobs)]
    heapq.heapify(events)
    while events:
        now=events[0][0]
        while events and events[0][0]==now:
            _,kind,i=heapq.heappop(events)
            if kind==0:
                q.append(i)
            else:
                free.add(i)
        for truck in sorted(free):
            ok=[j for j in q
                if not restricted or jobs[j][1]==0 or truck==0]
            if not ok:
                continue
            j=min(ok,key=lambda j:(
                jobs[j][0] if rule=='FIFO' else jobs[j][4],j))
            q.remove(j)
            free.remove(truck)
            done[j]=now+jobs[j][3]
            heapq.heappush(events,(done[j],1,truck))
    assert len(done)==N
    return 100*sum(done[j]<=x[4]
                   for j,x in enumerate(jobs))/N

rows=[]
for s in range(len(S)):
    v=[(run(s,j,'FIFO'),run(s,j,'EDD'))
       for r in range(R) for j in [make(s,r)]]
    d=[a-b for b,a in v]
    y=st.mean(d)
    se=st.stdev(d)/math.sqrt(R)
    c=t.ppf(1-.05/(2*len(S)),R-1)
    rows.append((y,se**2))
    print(s+1,st.mean(b for b,a in v),
          st.mean(a for b,a in v),y,se,y-c*se,y+c*se)

for rr in (rows[:4],rows):
    k=len(rr)
    y=[x[0] for x in rr]
    v=[x[1] for x in rr]
    mu=st.mean(y)
    tau2=max(0,st.variance(y)-st.mean(v))
    se=math.sqrt((tau2+st.mean(v))/k)
    pi=t.ppf(.975,k-1)*math.sqrt(tau2+se**2)
    print('summary',k,mu,st.stdev(y),tau2,
          math.sqrt(tau2),mu-pi,mu+pi)
print('LOSO dev',[
    (i+1,st.mean([x[0] for j,x in enumerate(rows[:4])
                 if j!=i]),rows[i][0])
    for i in range(4)])
~~~

### 5.4 실제 프로젝트의 시험 계약과 반증

[제안] 물류와 반도체는 각각 별도 성과 계열로 우선 검증하고 공통 방법(검증 계약)을 재사용한다. 다음의 문턱은 프로젝트 승인 담당자가 정할 값이다. 조사에서 산업 전반 보편 값은 not found.

| 계약 | 합격 조건 제안 | 실패/반증의 의미 |
|---|---|---|
| 기준 재현 | 각 판에서 baseline의 흐름·수요·용량·위반·종료 장부의 알려진 검증 자료 충족 | baseline 자체가 맞지 않으면 정책 전이 비교 무효 |
| 경제성 | cost gain의 사전 지정 비열등성 또는 우월성 구간 | 평균 기준 미달은 불확실/실패; 충분히 음의 상한이면 우월성 반증 |
| 서비스 | 모든 중요 판/원인 층에서 OTIF 개선 하한 ≥ −m_s (%p), m_s는 사전 허용 손실 | 신뢰 하한 미달은 승인 보류; 상한도 −m_s 아래면 손실 반증 |
| 안전/법규 | hard constraint 위반 없음, 실행 불가/timeout 포함 및 별도 위험 검증 | 해당 정책 자동 적용 금지; 시험에서 0건은 위험이 0이라는 증명 아님 |
| 최악 판 | min L_s가 합의 경계 충족 및 독립 봉인판 통과 | 본 예제처럼 전체 평균이 양수라도 범용 채택 기각 |
| 효과 예측 | 사전 X로 새 판 효과 예측, 예측 오차/커버리지 확인 | 신규 독립 판에서 반복적 오판/구간 미포함 시 예측 방법의 적합성 반증 |
| 평가 무결성 | 미래정보 금지, 입력/정책 버전·baseline ID·world hash·실패 실행 보존 | 누출, 재사용 공분산 미처리, 사후 weights 조작이 있으면 평가 설계 무효 |

이 사례에서 5번의 U_s = −6.539%p이므로 예컨대 '모든 판에서 정시율 손실 없음'(m_s=0)이라는 고정 정책 우월/비열등 주장에 반하는 결과다. 합성 모델에서의 반증이고 실제 TAKT의 EDD 성과는 not found. 평가 설계의 기능(평균에 숨은 악화 검출)은 확인했으나 통계적 coverage나 제품의 현장 배포를 검증한 것은 아니다. 근거: §5.1 통계, NASA 승인 기준 https://standards.nasa.gov/node/263 ; FHWA 조건별 모델 검증 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; ROADEF checker와 대안 테스트 https://roadef.org/challenge/2005/en/sujet.php .

## 6. 지식베이스 구현: 현장 증거 카드

[제안] 정책 claim마다 하나의 evidence bundle을 만든다. 입력 교환 스키마는 CMSD를 참고하고 KPI는 ISO 22400 식별자와 자체 지표 버전을 구분한다. 결과에는 FlexSim의 실험 DB와 유사하게 개별 실행을 남긴다. 근거: https://www.nist.gov/publications/cmsd-manufacturing-simulation-integration-standard-overview-and-case-studies ; https://www.iso.org/standard/54497.html ; https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html .

| 자료 객체 | 필수 필드 |
|---|---|
| DeploymentPopulation | population_id, target sites/period, sampling unit, condition/fault strata, exposure unit, weights, 출처, 미관측 strata |
| ScenarioManifest | structural_scenario_id, source_family_id, origin, data license, graph hash, route/eligibility, calendars, demand/fault distributions, calibration evidence, scope and exclusions |
| PolicyContract | policy_hash, baseline_hash, actions, observations, compute budget, adapter, fallback, allowed adaptation, hard constraints |
| MetricContract | metric_version, equation, unit, denominator, cost table, time horizon, incomplete/censor rules, tolerance, direction |
| ExperimentPlan | split manifest, heldout group, frozen config, pilot plan, seed allocation, family, error level, margins, failure handling |
| World | world_id, seed, RNG version, exogenous event hash, initial state hash, origin group |
| Run | arm_id, world_id, baseline_run_id, result hash, engine version, elapsed compute seconds, metrics numerators/denominators, invalid reasons, actions/constraints |
| TransferClaim | per-group n/estimate/SE/CI, fixed-vs-weighted aggregate, heterogeneity, worst bound, prediction/heldout, applicability, uncertainty, source URLs, verdict |
| Review | reviewer role, decision, approved scope, rejected scope, next required evidence, date |

중요한 것은 '판정=passed' 문자열 하나로 끝내지 않는 것이다. 정책이 실제 어느 모집단과 시간 창에서 승인되는지, 분모가 무엇인지, 여러 후보가 같은 기준을 공유하는지, 독립 구조 수와 독립 world 수가 각각 몇인지 즉시 확인할 수 있어야 한다. 실제 계측되지 않은 원인 빈도는 NA 및 stress-only 처리. 현장 자료가 새로 들어오면 이전 전이 claim의 사용 범위를 재검토한다.

## 7. 확인한 것과 찾지 못한 것, 조사 한계

| 질문 | 결론 |
|---|---|
| 제조·물류 시뮬레이션에 V&V/실험 계획을 적용하는 공식 근거 | 확인: VDI 3633, ISO/IEC KPI/인터페이스, NIST CMSD, FHWA 및 NASA 지침. 각 규격의 적용 분야를 구별했다. |
| 동일 원천 내 다양한 조건에서 효과 수정의 산업 증거 | 확인: Infineon의 실제 계획자료 기반 결정론적 DES. 독립 공장 전이/확률적 고장 성과는 not found. |
| 여러 실제 사업장 자료의 개발/봉인 평가 | 확인: Renault 대회. 공장 원천의 완전 배타적 split, 새 공장 온라인 DES의 paired uncertainty는 not found. |
| 실무가 실제 사용하는 반복/CI 수치 | 확인: FHWA와 벤더 예시. 산업 전체 강제 반복 수/최소 공장 수 not found. |
| 일반적인 벤더 성과 수치의 외적 타당성 | 보편 개선율, 표준 오차, 실패 사례까지 포함한 대표 분포 not found. |
| 동일 정책으로 Renault/Air Liquide/Amazon/Olaitan 및 실제 TAKT를 모두 실행한 결과 | not found. 본 보고서는 공개 메타데이터·접근 조건 및 실행 경로를 확인하고 독자적 합성 예제를 실행했으며 외부 benchmark 실행은 하지 않았다. |
| VDA·ASTM·SAE의 직접 LOSO 및 최악 시나리오 승인 규격 | not found. VDI Blatt 13은 공개 페이지에서 draft이고 기타 유료 표준 전문의 적합성은 not found. |
| 사용자 프로젝트의 실제 목표 모집단 및 구조별 빈도 | not found(제공된 브리프는 모델 설명 및 잠정 측정). 임의 가중치로 실제 배포 효과를 만들지 않았다. |
| 모든 외부 데이터의 상업적 배포 허가 | not found. Amazon은 CC BY-NC, Olaitan은 CC BY, Renault는 대회/연구 용도 명시. 다른 원천의 라이선스는 사용 전 별도 확인. |

검색은 일반 웹에서 직접 실시했다. 일부 PDF 이미지 조회 cache miss, AnyLogic 페이지 403 및 Zenodo 429가 있었으며 접근 가능한 공식 색인·논문 텍스트와 발행자 자료로 보완했다. Renault 논문 p.920은 PDF 이미지를 확인했다. 다른 자료의 그림에서 수치를 추정하지 않았다. 원본 파일의 hash/라이선스 문서 전체 및 내부 프로젝트 실행 코드 실사는 하지 않았다. 표준 전문을 구입하거나 인증심사를 실시하지 않았다. 합성 실험은 구조 차이와 최악 판 실패를 시연하도록 설계·탐색 후 선택했으므로 확인적 독립 현장 연구가 아니다. 제조/운송 통합 비용, 조립 동시 충족, 실제 사고·고장 분포, 장부 및 법규는 예제에서 빠졌다. 새로운 외부 사례의 실제 policy transfer 효과와 uncertainty가 본 조사의 남은 핵심 증거 공백이다.

## 8. 최종 권고-근거 대응표 — 이 시각이 우리 사례에서 바꾸는 것

| ID | 적용 변경 | 근거 및 출처 URL |
|---|---|---|
| P01 | 판별 모델 사용 적합성을 먼저 승인하고 정책 승인과 구분 | VDI 3633-1 및 13 draft, NASA 프로젝트별 승인 https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://standards.nasa.gov/node/263 |
| P02 | 의사결정 인터페이스·권한·KPI의 단위와 분모를 판마다 명문화 | IEC, ISO, SEMI, SCOR https://webstore.iec.ch/en/publication/33511 ; https://www.iso.org/standard/54497.html ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://scor.ascm.org/performance/reliability/RL.1.1 |
| P03 | 구조 및 운영 조건을 seed와 별도 등록하고 현장 교정 후 대안×조건 실험 | FHWA 2019 Ch.5–6 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm |
| P04 | 희귀 원인 스트레스 시험과 실제 노출 가중 효과 분리 | FHWA 조건 빈도 가중의 응용 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm |
| P05 | 반복 수는 pilot 변동 및 요구 정확도로 산출, shared baseline/world ID 보존 | FHWA 및 FlexSim 실험 관리 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm ; https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html ; https://docs.flexsim.com/en/21.0/BestPractices/ModelRepeatability/ModelRepeatability.html |
| P06 | mix·workload·적격성·납기 등 사전 설명자와 정책의 상호작용 검증 | Infineon 공동 연구, NIST DOE https://www.anylogic.kr/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc437.htm |
| P07 | leave-one-source-family-out 및 별도 최종 봉인; 실행 예산/제약 동등 | Renault/Air Liquide 산업 대회, scikit-learn https://roadef.org/challenge/2005/files/review.pdf ; https://roadef.org/challenge/2016/files/Challenge_ROADEF_EURO_AL_2016_rules_120715.pdf ; https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.LeaveOneGroupOut.html |
| P08 | 평균·run 분포·최악 판 동시 CI·새 판 예측의 의미를 UI/KB에서 분리 | Simio SMORE, FlexSim 동시 CI 경고, FHWA risk https://www.simio.com/whitepapers/simio-intelligent-adaptive-process-digital-twin-optimization-and-experimentation ; https://docs.flexsim.com/en/21.2/Reference/Tools/ExperimenterOptimizer/ExperimenterOptimizer.html ; https://ops.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm |
| P09 | 독립 제조 자료로 Renault 및 고혼류 로그, 독립 운송 자료로 Air Liquide 및 Amazon 검토. 사용 조건 및 실제 DES 여부 표시 | https://roadef.org/challenge/2005/en/sujet.php ; https://data.mendeley.com/datasets/mfw36tn9xy/2 ; https://roadef.org/challenge/2016/en/instances.php ; https://registry.opendata.aws/amazon-last-mile-challenges/ |
| P10 | 제조 입력 교환과 독립 시뮬레이터 검증을 분리; 외부 데이터의 사후 누출 차단 | NIST CMSD 사례, Simantha https://www.nist.gov/publications/cmsd-manufacturing-simulation-integration-standard-overview-and-case-studies ; https://www.nist.gov/services-resources/software/simantha-simulation-manufacturing |
| P11 | 현장 경제·서비스·법규 계약을 각각 명시, 최악/봉인판 실패 시 범용 채택 금지 | Renault hard/soft 제약 및 FHWA 대안 분석 https://roadef.org/challenge/2005/files/review.pdf ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter6.htm ; 본 보고서 §5 합성 직접 계산 |
| P12 | 벤더 홍보 수치는 모델 전망/현장 실적/확증 비교로 태깅하고 우리 효과의 사전 보장으로 쓰지 않음 | https://www.anylogic.com/resources/case-studies/steel-pipe-manufacturing-scheduling-with-simulation-software/ ; https://www.anylogic.com/resources/case-studies/production-scheduling-software-tool-for-metal-meshes-factory/ |
