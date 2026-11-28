---
id: E101-webgpt-practice
question_id: E101
domain: simulation-evaluation
source: webgpt-practice
title: 원인별 균등 표본을 운영 분포로 환산하기
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 62핀의 원인 비율이 전체와 다름
---
# E101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E101 보완 연구 — 현장 실무에서 원인 균등 고장 시험을 배포 성능으로 환산하는 방법

조사일: 2026-11-29. 대상: TAKT 공장 시뮬레이터의 AMS 종단 간 진단·조치 평가. 이 보고서는 기존 일반 조사와 별도로 **현장 실무·표준·벤더** 관점에서 작성했다. 기존 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md (master, 확인한 blob 379c0b8005dd22e961b3346c2f8fd17b3bb8341e)의 표집 이론, TEP, RCAEval, SECOM, MetroPT 상세 검토는 반복하지 않는다. 이번 조사에서는 산업 표준 발행처, 국방 시험 지침, 벤더 문서, 산업 운영 기록 및 실무 평가 사례를 우선하였다. Deep Research는 사용하지 않았다.

## 0. 판정 요약

**채택 권고: 희귀 원인 균등 시험을 없애지 말고, FMEA 기반 시험 범위 확인용 장부와 발생률 가중 현장 성능 장부를 분리한다. 별도 현장 발생 원장으로 가중치를 만들고, 공통 기준판과 핀의 의존성을 보존한 실행 군집 단위 불확실성 및 배포 조건 보류 시험을 붙인다.**

직접적인 공학적 선례가 있다. 미국 국방부 MIL-STD-2165(1985), Task 203 및 Appendix A는 시스템 내장 시험(BIT)의 탐지 성능 및 탐지된 고장에 대한 격리 성능을 실패 발생률로 가중하는 접근을 제시한다. 원인이 얼마나 자주 발생하는지가 현장 진단 성능에 영향을 준다는 점을 산업 시험 요구사항 수준에서 다룬 선례다. 현재 관련 MIL-HDBK-2165의 공식 DLA 등록은 1995년 본문 및 2024년 재확인 상태를 보여 준다. 단, 1985년 표준의 구체 문구를 현재 핸드북의 의무 조항이라고 간주하지 않는다. 출처: https://www.dsiintl.com/wp-content/uploads/2017/04/mil_std_2165.pdf ; https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=121172 .

반도체 SEMI E10은 설비 상태와 RAM(신뢰성·가용성·정비성) 분모를 정하고, ISO 14224는 설비·고장·정비 자료 수집 범위를 제공한다. IEC 60812와 AIAG/VDA FMEA는 위험과 원인 범위 관리에 적합하다. 이 표준들이 원인 균등 AMS 시험의 배포 가중 성능 신뢰구간을 직접 규정하는 것은 아니다. 출처: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.iso.org/standard/64076.html ; https://webstore.iec.ch/en/publication/26359 ; https://www.aiag.org/training-and-resources/manuals/details/FMEAAV-1 .

현장 FDD(고장 탐지·진단) 비교의 구체적인 예도 있다. Lin, Kramer, Granderson(2020), Building and Environment 168의 세 알고리즘 시험에서는 고장 입력 47개와 정상 입력 28개에서 탐지율 70~94%, 정확 진단율 51~66%, 오경보율 36~86%를 보고했다. 진단율의 분모가 고장 입력 전체라는 점이 중요하다. 이는 특정 HVAC 일 단위 시험 결과이지 반도체 장비의 보편 목표치가 아니다. 출처: https://doi.org/10.1016/j.buildenv.2019.106505 ; https://eta-publications.lbl.gov/sites/default/files/granderson_-_building_fault_detection_and_diagnostic.pdf (Fig. 4).

| 근거 등급 | 이번 조사 결과 | 채택 범위 |
|---|---|---|
| 확립된 공학·통계 절차 | 발생률 가중 탐지/격리, 상태·사건 분모 정의, 복합 표집의 가중치 및 PSU 분산 | 평가 계약에 채택. MIL-STD-2165, SEMI E10, ISO 14224, SAS/STAT SURVEYMEANS |
| 공개 산업 실무 사례 | 고장·정상·심각도별 시험, 실제 고장 보고 비중, 벤더 모의 다중 고장 분류, FMEA-MSR | 시험 계획 및 기록 형식에 채택; 수치 자체의 전이는 금지 |
| 조건부·미해결 | 주입 사례와 배포 고장 간 조건부 진단 성능 일치, 적은 독립 군집의 CI 보장, 동시 고장과 자연 복구의 귀속 | 독립 보류판 및 실제 로그 필요 |
| not found | 실제 반도체 제조에서 원인 균등 시험을 실제 발생률로 보정하고, 시드/핀 군집과 기준·후보 짝 결과 및 경제적 해결까지 공개한 완전한 사례 | TAKT가 자체 구축해야 할 검증 원장 |

출처: https://www.dsiintl.com/wp-content/uploads/2017/04/mil_std_2165.pdf ; https://www.iso.org/standard/64076.html ; https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm ; https://faultdetection.lbl.gov/data/ ; https://eta.lbl.gov/publications/empirical-analysis-prevalence-hvac ; https://www.mathworks.com/help/predmaint/ug/multi-class-fault-detection-using-simulated-data.html .

### 범위와 가정

첨부 01-FACTORY-SIM-BRIEF.md(2026-11-28, 잠정 내부 자료)에 따르면 AMS 평가에는 62핀·81채점 가능 사건, 탐지 59/65, 장비 14/71(복수 허용 42/71), 원인 8/71, 연결 레버 7/71, 실제 해결 0/81이 있다. 별도 목표 시험은 설비 6, 소모품 5, 사람 4, 사건 3, 차량 2의 총 20건 및 물리 평가 60회이다. 직접 정비가 물리적으로 해결한 설비 고장과 경제성 계약 통과 여부도 구별되어 있다. 이 자료의 공개 URL: not found. 내부 잠정 계측이며 산업 실측으로 인용하지 않는다.

가정: 배포의 첫 대상은 실제 공장이 아니라 고정된 버전의 TAKT 운영판 모집단이다. 실제 공장에 대한 주장은 별도의 현장 검증이 필요하다. 본 연구가 권고하는 기본 성능 단위는 고장 에피소드, 군집 단위는 서로 독립인 외생 시나리오/실행 묶음이다. 운영자의 대응 부담은 별도 시간·기회 분모로 관리한다. 아래 계산 예시의 수치는 직접 만든 합성 입력이며 AMS의 측정치가 아니다.

## 1. (a) 실무 표준에서 무엇을 결정하고 측정하는가

### 1.1 표준·가이드별 적용 경계

| 발행 주체·문서 | 확인한 적용 범위 | TAKT에서 바뀌는 것 / 범위 밖 | 출처 URL |
|---|---|---|---|
| ISO 17359:2018, Condition monitoring and diagnostics of machines — General guidelines | 설비 상태감시 프로그램 수립 지침 | 상태감시 시험계획의 상위 구조. 희귀 원인 재가중 수식에 대한 직접 조항은 not found | https://www.iso.org/standard/71194.html |
| ISO 13379-1:2025, Data interpretation and diagnostics techniques, Part 1 | 입출력을 측정·관측할 수 있는 설비 시스템 진단 개념, 기술 특성, 개발·선택 지침 | AMS에서 관측→진단을 기능 명세로 분리. 2012판은 폐지되었으므로 최신 공개 등록 2025판을 기준으로 한다 | https://www.iso.org/standard/88027.html ; https://www.iso.org/standard/39836.html |
| ISO 13374-1:2003 | 상태감시/진단 데이터의 처리·통신·표시 소프트웨어 지침 | 입력, 판단, 표시 및 근거를 재생 가능한 인터페이스로 고정 | https://www.iso.org/standard/21832.html |
| ISO 14224:2016, petroleum/petrochemical/natural gas | 설비 분류·특성, 고장 원인·결과, 정비 조치·자원·정지 등의 표준 자료 수집 | 별도 실패·정비 원장 구조를 참고. 반도체 산업에 직접 적용되는 표준은 아니며 분석방법 및 직접비용의 완전한 규정도 아님 | https://www.iso.org/standard/64076.html |
| SEMI E10-0422 (2022), RAM and utilization | 반도체 설비의 6가지 상호 배타적 기본 상태와 RAM·가동률 지표, 일부 MTBF/MCBF/MWBF의 불확실성 방법 | 상태 분모와 설비별 노출량 원장. AMS 원인 진단율이나 그 CI의 규격은 아님. 2026년 개정 작업 제안은 현행 규격과 구별 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/02b3ade5fabf203a88258eaa006f4d18%21OpenDocument |
| IEC 60812:2018, FMEA/FMECA | 고장 모드, 영향, 원인 및 중요도 분석. 하드웨어·소프트웨어·인간 행동·인터페이스 포함 | 주입 시험의 원인 목록과 중요도 분류. 중요도 또는 RPN을 실측 발생률로 해석하지 않는다 | https://webstore.iec.ch/en/publication/26359 |
| AIAG & VDA FMEA Handbook (2019 초판, 발행처의 2022 인쇄본) | DFMEA, PFMEA, FMEA-MSR(모니터링 및 시스템 응답); 7단계 방식, Action Priority | 현장 실패·응답 범위 및 개선 조치 근거를 문서화. 발생 등급을 사건 비중으로 자동 변환하지 않는다 | https://blog.aiag.org/new-aiag-vda-fmea-handbook-and-trainings-available ; https://www.aiag.org/training-and-resources/manuals/details/FMEAAV-1 |
| IEC 62682:2022 | 제어 시스템/HMI의 경보와 운전자 대응, 경보·이벤트 로그·이력 및 성능 지표; 연속·배치·이산 공정 | AMS 경보 원장과 진짜 고장 원장을 분리. 오경보 및 대응 지연을 별도 확인 | https://webstore.iec.ch/en/publication/65543 |
| ISO/IEC TS 4213:2022 | ML 분류 성능 측정 방법론. 조사일에 DIS 4213 후속안 개발 중 | 분류 혼동행렬과 성능 보고에 적용 가능. 진단→물리 조치 경제성, 군집 포함확률의 세부 의무는 공개 초록으로 확인 불가 | https://www.iso.org/standard/79799.html ; https://www.iso.org/standard/89455.html |
| ANSI/ASHRAE 207-2025 | 공조 외기냉방 장치의 FDD 실험실 시험 방법. 센서/액추에이터 통신, 댐퍼·액추에이터 반응 및 위치 등 특정 기능 | 합격 시험을 구체 고장군·시간 조건에 한정하는 선례. 장기 고장 또는 공장 전체의 배포 정확도로 해석 금지 | https://www.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes |
| NIST AI RMF 1.0 (2023), Measure | 시험·평가·검증·확인(TEVV)의 기록, 배포 유사 조건 성능, 불확실성 및 운영 모니터링 | 평가 계약의 사전 명세, 독립 검토, 실제 배포 후 검증 | https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ |
| MIL-HDBK-2165 (1995, 2024 validation) / 역사적 MIL-STD-2165 (1985) | 시험성 프로그램, BIT, 격리 및 성능평가. 과거 STD에서 실패율 가중 탐지 및 격리를 명시 | 원인 발생률 가중 지표의 직접 공학 선례. 군 장비의 인증 규격을 TAKT에 그대로 부과하지 않음 | https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=121172 ; https://www.dsiintl.com/wp-content/uploads/2017/04/mil_std_2165.pdf |

ASTM·VDI에서 TAKT와 같은 원인 균등 종단 진단 시험의 표집확률·시드 군집 CI를 직접 규정한 공개 조항: not found. SAE의 직접적인 산업 기술 논문은 2.3절 참조. 공개 초록만 확인한 유료 표준의 세부 조항·필수 수치·준수 판정은 not found이며, 위 표의 TAKT 적용은 권고이지 표준 인증 주장이 아니다.

### 1.2 세 종류의 성능 계약: 무엇을 현장에서 구별할 것인가

| 계약 | 적격 단위·분모 | 성공·실패의 판단 | 현장 대응 |
|---|---|---|---|
| FMEA 검증/스트레스 | 계획서가 지정한 고장 조건, 강도, 동시 발생 조합별 주입 에피소드 | 해당 실패 모드를 탐지하고 올바른 장비/원인/응답을 내는가 | 드문 위험을 놓치지 않기 위한 시험 커버리지 |
| 배포 진단 | 고정 관측 기간의 모든 적격 고장 에피소드(경보 미발생 포함) | 정해진 시간 내에 자동 탐지→장비→원인 정답 | 무작위 배포 고장 한 건당 정확 진단 가능성 |
| 배포 개입 | 같은 사건 전체, 또는 정책별 전체 운영 시간/노출량 | 실행 가능한 조치, 자연 복구 대비 추가 물리 회복, 경제·안전 계약 | 실제 성공한 해결 건수 및 불필요한 개입 방지 |
| 정상 감시 | 정상 장비시간, 정상 의사결정 기회 | 오경보, 불필요한 정비/권고 | 경보 과부하와 운영 부담 |

표는 본 보고서의 설계 권고다. 근거: IEC 60812의 위험분석 https://webstore.iec.ch/en/publication/26359 ; IEC 62682의 경보 관리 https://webstore.iec.ch/en/publication/65543 ; LBNL FDD의 탐지와 진단 분리 https://doi.org/10.1016/j.buildenv.2019.106505 ; NIST Measure https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ .

현장 기준 진실은 센서 이상과 고장 원인과 수리의 구별에서 시작한다. LBNL 시험은 물리 조건을 기준 진실로 삼는 경우(밸브 누설 등), 거동을 기준으로 삼는 경우(동시 냉난방 등), 결과를 기준으로 삼는 경우(과도 에너지 등)를 구분한다. 이 구분을 AMS에 옮기면 PCA 이상 신호는 관측 증상, 실제 소모품 열화는 조건, 수율 저하는 결과이다. 증상 맞힘만으로 원인 맞힘이나 해결을 인정해서는 안 된다. 출처: Lin, Kramer, Granderson, 2020, Building and Environment 168, 3.2.1절 https://eta-publications.lbl.gov/sites/default/files/granderson_-_building_fault_detection_and_diagnostic.pdf .

### 1.3 결정 시각 및 관측 단위 계약

아래는 ISO 상태감시 지침, IEC 경보 이력, NIST TEVV 및 FDA 진단 평가 가이드를 TAKT에 맞게 옮긴 데이터 계약이다. FDA(2007), Statistical Guidance on Reporting Results from Studies Evaluating Diagnostic Tests는 이진 의료 진단 기기의 비구속적 지침으로, 참조 표준과 대상 모집단, 실제 사용 조건, 제외 사례, 희귀 조건의 보강 표집을 구별한다. 특히 선별된 보강 양성 사례를 다른 결과와 단순 합치는 데 주의를 준다. 의료 규제가 공장에 적용된다는 의미는 아니다. 출처: https://www.iso.org/standard/88027.html ; https://webstore.iec.ch/en/publication/65543 ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda .

| 개체 | 관측 단위·키 | 무엇이 알려져 있는가 |
|---|---|---|
| 노출 원장 | (설비, 운영판, 관측 기간, 상태) | 장비 사용시간, 생산/정지/정비 상태, 운전 조건 |
| 고장 원장 | event_id, onset, end, 장비, 원인/메커니즘, 심각도 | 진실은 채점기에만 제공. 외부 현장에서는 정비 검증 및 담당자 판정 필요 |
| 경보/의사결정 | pin_id, decision_time, alarm_id, event_ids | 당시 센서, 장비 상태, 정비 승인, 실제 조치 가능 목록, 계산 예산 |
| 조치 결과 | event_id × arm_id, intervention_id, evaluation_deadline | 물리 복구, 기준 대비 개선, 비용 및 안전 결과, 자연 회복 여부 |
| 1차 표집 단위 | parent_state_id, scenario, seed_pair_id, exogenous_run_id | 동일 초기 상태·외생 궤적을 공유하는 모든 핀/팔을 한 군집으로 관리 |

결정 함수를 다음으로 고정한다(설계 정의).

$$a_{im}=f_m(\mathcal I(t_i),B_i), \qquad \mathcal I(t_i)=\{x(s):s\le t_i,\; \text{당시 승인/정비/운전 정보}\}.$$

i는 고장 에피소드, m은 정책, t_i는 배포 가능한 호출 규칙에 따른 최초 결정 시각(초 또는 시뮬레이터 틱), x(s)는 해당 시각까지 실제 이용 가능한 관측, B_i는 계산 및 개입 예산(초, 조치 후보 수, 비용 등). 진실 원인·향후 기록·성공한 what-if의 미래 결과는 채점 전용이다. oracle 핀을 알고 실행하는 시험과 자동 호출 시험을 별도로 표시한다. 근거: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ .

한 고장의 반복 핀·센서 수·물리 재평가 횟수는 시험 관측량이지 고장 사건 수가 아니다. 기준과 후보가 다른 RNG 소비 순서를 갖는 경우에도 동일 외생 시나리오와 사건 정렬을 검증해야 한다. 재사용 기준이 단지 고정 정책 객체인지, 같은 난수 실행의 측정 결과까지 공유하는지 구분한다. 후자이면 해당 군집과 비교 계열을 공동 보존한다. 이 구체 규칙은 본 보고서의 설계 선택이며 분산 처리의 실무 근거는 SAS/STAT의 PSU 기반 추정이다. https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm .

### 1.4 지표 정의와 서로 다른 분모

고장 사건 i에서 D_i(탐지), E_i(장비 정답), C_i(원인 정답), L_i(실행 가능한 레버), P_i(기준 대비 추가 물리 복구), K_i(경제·안전 통과)를 0 또는 1로 정의한다. 모두 무차원이며 시한과 정답 매칭 규칙을 동결한다.

$$Y_i^{diag}=D_i E_i C_i,\quad
Y_i^{strict}=D_i E_i C_i L_i P_i K_i,\quad
Y_i^{outcome}=P_iK_i.$$

이는 이 프로젝트의 엄격한 경로 정의이며 보편 표준 수식이 아니다. 물리적 회복과 정확한 원인 경로는 분리 보고한다. 단계 조건부 통과율의 분모는 동일 사건 집합에서 이전 단계까지 통과한 수다. 명세에서 정한 무응답·시간 초과는 실패, 참조 진실이 유실된 사건은 missing으로 표시하여 누락 규모와 민감도를 별도 공개한다. 근거: LBNL 시험 Fig. 4 및 식 (1)–(7) https://doi.org/10.1016/j.buildenv.2019.106505 ; FDA의 불확정 결과 제거 금지 권고 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda .

정상 기회까지 포함한 탐지 지표(사전에 기회를 정의할 것):

$$TPR=\frac{TP}{TP+FN},\quad FPR=\frac{FP}{FP+TN},\quad
PPV=\frac{TP}{TP+FP},\quad FAR_T=\frac{FP}{T_{normal}}.$$

TP/FN은 실제 고장 기회의 탐지/미탐지 수, FP/TN은 실제 정상 기회의 잘못된 탐지/정상 판정 수(건). 모든 비율은 무차원, FAR_T는 오경보 건/정상 장비시간. 무응답 상태가 존재하면 위 2×2 표에 무조건 합치지 말고 실패로 매핑하는 규칙 또는 별도 상태를 명시한다. LBNL은 no detection을 별도 범주로 제시했다. 원인별 민감도 s_h의 모집단 PPV는 단일 이진 조건에서 실제 유병/발생 기회 비율 p와 FPR f를 사용하면 다음과 같다.

$$PPV=\frac{p s}{p s+(1-p)f}.$$

이는 조건부 확률의 항등식이다. p는 모든 적격 기회 중 실제 고장 기회 비율, s=TPR, f=FPR이며, 고장 내부 원인 비중 p_h와 다른 수치다. FDA는 민감도·특이도와 분자/분모, 양측 95% CI 및 대표성을 보고하도록 권고한다. 다중 표본을 환자 한 명에서 얻는 경우에는 그 문서의 단순 독립 표본 계산 가정을 적용하지 않는다. 출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; https://eta-publications.lbl.gov/sites/default/files/granderson_-_building_fault_detection_and_diagnostic.pdf .

## 2. (b) 현장 발생률·표집확률·다중 원인·공통 기준판

### 2.1 원인 비중은 정비 원장에서 만든다: FMEA 위험 등급과 분리

SEMI E10의 상태 및 사용량 측정과 ISO 14224의 설비/고장/정비 기록을 참조하여, 모든 적격 고장에 대해 설비, 운전 모드, 고장 시각, 원인, 발생 노출량을 기록한다. 고장 이벤트의 시작과 반복 알람을 구별할 것. 출처: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.iso.org/standard/64076.html .

서로 배타적인 원인 h 및 운전층 j에 대해, 운영 기간에 발생한 에피소드 건수 N_hj와 적격 장비 노출량 T_j(장비시간)를 얻는다고 가정한다.

$$\widehat\lambda_{hj}=N_{hj}/T_j,\quad
p_{hj}=N_{hj}/\sum_{h',j'}N_{h'j'}.$$

lambda는 관측 기간 평균 사건 발생률(건/장비시간)이며 수명 분포의 순간 위험률과 동일하다고 가정하지 않는다. p_hj는 전체 적격 고장 중 비중(무차원). 다른 목표 운전량 T_j^*에 대해 층내 발생률의 전이를 가정할 때에만

$$p_{hj}^*=\frac{\widehat\lambda_{hj}T_j^*}{\sum_{h',j'}\widehat\lambda_{h'j'}T_{j'}^*}.$$

위 식은 동일 노출 정의로부터의 산술적 추정 제안이다. 반복 고장이 많은 설비의 발생 건당 평균과 설비당 동일 평균을 바꾸어 쓰지 않는다. 서로 다른 설비 유형이나 운전 모드에서 하나의 노출 정의가 부적절하면 분모를 별도로 두고 목표 층 비중을 명시한다. 실제 생산 장비시간 가중과 원인 발생 건수 가중을 혼동하지 않는다.

예: FMEA의 안전 중요도 9, 발생 등급 3, 검출 등급 4 같은 점수에서 3을 실제 사건의 30%로 해석하지 않는다(숫자는 단순 예시). AIAG/VDA(2019)의 공식 소개는 S/O/D 표 개정 및 Action Priority 방식을 강조하며, 그 등급을 관측 발생 확률로 변환하는 일반식은 not found. 위험 기반 시험 할당은 필요하더라도 현장 빈도 가중치가 아니다. 출처: https://blog.aiag.org/its-here...claim-your-copy-of-the-new-aiag-vda-fmea-handbook-today ; https://webstore.iec.ch/en/publication/26359 .

### 2.2 실패율 가중과 격리 범위: 국방 시험성 선례

미 국방부 MIL-STD-2165(1985), Task 203.2.6과 Appendix A 50.5의 요구조건 설명은 BIT의 탐지율을 개별 품목의 실패율로 가중하고, 이미 탐지된 실패 집합에서 단일 교환품 또는 일정 크기 이하의 ambiguity group으로 격리하는 비율 역시 실패율에 따라 가중하도록 설명한다. 현재 핸드북 등록과 역사적 본문은 별개 출처다. https://www.dsiintl.com/wp-content/uploads/2017/04/mil_std_2165.pdf ; https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=121172 .

이를 AMS의 사건 단위로 단순화한 계산 계약:

$$F_D=\frac{\sum_h\lambda_h d_h}{\sum_h\lambda_h},\qquad
F_{I,k\mid D}=\frac{\sum_h\lambda_h b_{hk}}{\sum_h\lambda_h d_h},\qquad
F_{D,I,k}=\frac{\sum_h\lambda_h b_{hk}}{\sum_h\lambda_h}.$$

lambda_h는 동일 노출 단위의 층별 실패 발생률 또는 목표 기간 기대 건수, d_h는 탐지 성공 비율, b_hk는 탐지되면서 정답이 크기 k 이하의 유효한 격리 후보 집합에 포함되는 비율, k는 교환품/장비 후보 수(건). 0 ≤ b_hk ≤ d_h ≤ 1. F는 무차원이며 분모가 양수일 때만 정의된다. 첫째는 전체 탐지, 둘째는 탐지된 고장에 조건부인 격리, 셋째는 전체 고장에 대한 결합 성공이다. 후보 집합은 실제 조치할 수 있는 품목 수준으로 제한한다. AMS에서는 후보 안에 정답이 있어도 실제 시간 안에 평가하지 못했으면 L/P를 따로 채점한다. 이 식은 역사적 시험성 접근을 프로젝트에 옮긴 단순화로, MIL 규격의 원식 전체를 인용한 것이 아니다.

항공 분야 사례: Peter B. Lakey(1996), SAE Technical Paper 961269, Reliability, Maintainability, Supportability & Logistics Conference는 탐지·격리·오경보와 탐지/격리 시간 요구를 정비성(MTTR)과 연결하는 절차를 설명한다. Vasanth Thanigaivelu, Samir Choksi(Rolls-Royce, 2017), SAE Technical Paper 2017-01-2051, AeroTech Congress & Exhibition은 복잡한 제어시스템 BIT 성능을 개발 단계에서 정량화하려는 BEA를 보고했다. M. Wohlthan, G. Pirker, I. Sauperl, A. Wimmer 외(2017), SAE Symposium on International Automotive Technology 2017, Technical Paper 2017-26-0326은 엔진 시험대에서 모의 고장과 실제 운영 시험을 다루었다. 세 논문의 유료 상세표에서 보편적 표본 수와 AMS 비교에 사용할 가중 CI를 확인한 것은 아니다. 출처: https://doi.org/10.4271/961269 ; https://doi.org/10.4271/2017-01-2051 ; https://doi.org/10.4271/2017-26-0326 .

### 2.3 포함확률을 적용하는 운영 방식

시험을 단순히 설비/소모품/사람/사건/차량 동일 할당으로 구성한 뒤 테스트셋 평균을 계산하는 것과, 배포 사건 원장에서 알려진 확률로 뽑는 것은 구별된다. FDA 가이드는 대표성을 잃은 희귀 양성 보강의 단순 합산 위험을 지적한다. SAS/STAT SURVEYMEANS는 가중치, 층, PSU 및 유한모집단 보정/반복분산을 실무 분석 인터페이스로 구현한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; https://support.sas.com/documentation/cdl/en/statug/66103/HTML/default/statug_surveymeans_syntax01.htm ; https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm .

고정 모집단 U의 사건 수 N, 선택된 사건 집합 S, 포함 확률 pi_i=P_design(i∈S)>0(무차원), 정책 m의 성공 Y_im(0/1)을 기록한다. 기존 E101의 추정량을 현장 분석 시스템에 적용하는 요약:

$$w_i=1/\pi_i,\qquad
\widehat A_m^{HT}=\frac1N\sum_{i\in S}w_iY_{im},\qquad
\widehat A_m^{ratio}=\frac{\sum_{i\in S}w_iY_{im}}{\sum_{i\in S}w_i}.$$

N이 알려진 확률표본에서 첫째는 설계상 불편; 둘째는 비율 추정량으로 일반적으로 정확히 불편하지 않다. 자세한 이론과 원전은 기존 E101 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md 참조. 실무 구현의 새로운 근거는 위 SAS 문서다.

원인/운영 조합을 배타적 층 h로 만들고 목표 비중 p_h를 별도 원장에서 고정한다면, 층 내부의 포함확률을 반영한 성공률 r_mh의 표준화:

$$\widehat r_{mh}=\frac{\sum_{i\in S_h}w_iY_{im}}{\sum_{i\in S_h}w_i},\qquad
\widehat A_m^P=\sum_h p_h\widehat r_{mh},\quad
\widehat A_m^{bal}=\frac1H\sum_h\widehat r_{mh}.$$

H는 층 수. p_h 합은 1; A와 r은 비율(100A는 %). 개선량은 같은 표본의 차이 d_i=Y_i1-Y_i0를 사용한 A_1-A_0(100배는 %p). 임의 선택한 극단 고장만으로 층내 대표성을 보장할 수 없다. 특히 포함확률 0인 미지원 층 또는 알려지지 않은 표집 절차의 실제 배포 정확도는 not found. 추정하지 못한 질량 p_missing을 남겨 둔다. Y가 0~1이면 관측층의 가중합 a에 대한 식별 범위는 [a,a+p_missing], 이는 최악/최선에 따른 대수적 경계이지 CI가 아니다. 원인 비중도 추정치이면 독립 로그나 공동 반복표집으로 그 불확실성을 포함한다.

운영 시점별 가중치 버전을 고정하고 다음을 구별한다.

| 자료원 | 사용 | 사용하지 말 것 |
|---|---|---|
| 정상 운영 전체 고장 원장 | N_h/N, 기간·모드별 발생 비중 | AMS 경보만 모아 미탐지 사건 분모를 없애기 |
| 희귀 원인 할당 시험 | 원인별 능력, 실패 사례, 최소층 성능 | 할당량을 현장 비중으로 주장 |
| 설계 포함확률 | 알려진 선택 경로의 역확률 가중 | 발생 확률과 포함확률을 같은 값으로 저장 |
| FMEA 중요도 | 스트레스 시험 우선순위, 안전 가드레일 | 등급을 직접 빈도/정확도로 해석 |

근거: ISO 14224 https://www.iso.org/standard/64076.html ; FDA 가이드 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; SAS/STAT https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm ; AIAG/VDA https://www.aiag.org/training-and-resources/manuals/details/FMEAAV-1 .

### 2.4 동시 고장과 반복 핀: 산업 원장 및 벤더 구현

NERC GADS(발전설비 가용성 자료)는 이벤트와 주원인 및 추가 작업을 구분한다. 2020 FAQ 010-ER은 07 이벤트 레코드에 최대 99개 레코드가 연결될 수 있고, contribution code로 주원인·부원인·기타 작업을 구별하는 사례를 설명한다. 강제 정지는 주원인 하나, 계획/정비 정지는 복수 주원인 가능; 이 구분은 발전소의 특정 보고 규칙이며 AMS의 자연법칙은 아니다. 공개 원인 코드 집계는 원인별 이벤트/설비 집계와 MW 및 MWh 손실을 제공하며 직접 설비 식별 정보는 포함하지 않는다. 출처: https://www.nerc.com/globalassets/programs/rapa/gads/conventional/conventional_gads_faq_010-er.pdf ; https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system/gads-conventional/gads-cause-code-reports .

TAKT 적용: event_id는 독립 레코드, event_cause(event_id, cause_id, role)는 다대다 연결, pin_event(pin_id,event_id)는 교차 테이블로 둔다. 한 사건에 주원인과 기여 원인이 있을 때에는 원인 집합을 기록하되 주원인/복합 층 등 배타적인 집계용 키를 별도로 만든다. 한 핀이 설비+소모품 두 고장에 해당할 수 있으며 반복 핀은 동일 사건에 연결한다. 복합 사건을 한 건으로 정의할 것인지 두 원인 사건의 동시 발생으로 정의할 것인지는 채점 전 고정하고 두 모집단을 혼합하지 않는다.

MathWorks의 왕복 펌프 다중 고장 예제는 누설·막힘·베어링 마찰의 세 플래그를 결합하여 0~7의 단일 다중 클래스 코드를 만든다. 0은 정상, 나머지는 단일·쌍·삼중 조합이다. 예제는 같은 결함 상태/강도에서도 잡음이 달라 반복 모의를 할 수 있음을 보여준다. 출처: https://www.mathworks.com/help/predmaint/ug/multi-class-fault-detection-using-simulated-data.html .

$$h=I_A+2I_B+4I_C,\quad I_j\in\{0,1\}.$$

I는 정답 고장 여부, h는 배타적인 코드(무차원 ID). 실제 AMS의 여러 원인을 모두 조합하면 희귀 셀과 빈 셀이 생길 수 있으므로 코드 수가 늘어나는 것을 고려한다. 복합 셀을 실제 원장으로 정의하고, 부분 정답은 따로 보고할 것을 권고한다.

$$Y_i^{exact}=1(\widehat G_i=G_i),\quad R_i=\frac{|\widehat G_i\cap G_i|}{|G_i|},\quad
Q_i=\frac{|\widehat G_i\cap G_i|}{|\widehat G_i|}.$$

G_i는 정답 원인/장비 집합, Ghat은 예측 집합, R은 원인 집합 재현율, Q는 후보 집합 정밀도(각 분모는 집합 원소 건수); 비어 있는 분모는 사전에 규칙을 명시하고 정상 기회를 별도로 처리한다. exact는 동시에 모든 원인을 맞혔을 때만 1. scikit-learn의 multilabel accuracy_score는 정확한 집합 일치를 사용하며 sample_weight를 받는다. 그러나 점수 함수 자체가 복합 표집 분산을 제공하는 것은 아니다. DSI의 eXpress 용어집 역시 단일 고장 격리 가정이 동시 다중 고장의 정확한 격리를 보장하지 않는다는 한계를 설명한다. 출처: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html ; https://www.dsiintl.com/express-on-line-help/glossary_of_testability_terms.htm .

원인별 추출 경로가 중첩되는 경우 사건을 두 번 세지 않는다. 예를 들어 같은 사건 i에 대해 A 경로 선택 확률 a_i, B 경로 선택 확률 b_i, 공동 선택 확률 c_i가 있으면, 전체 포함확률은 pi_i=a_i+b_i-c_i이다. 독립적으로 선택할 때만 c_i=a_i b_i이다. 이는 합집합 확률의 항등식이다. 원인 경로를 두 번 적용하면 표본이 부풀려질 수 있다. 실제 pi_i가 복잡한 핀 선택 알고리즘에서 재현되지 않으면, 운영 원장 고정→군집 선택→고유 사건 선택의 재설계가 우선이다. 근거: 기존 E101의 포함확률 논의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md ; NERC 이벤트-기여 원인 원장 https://www.nerc.com/globalassets/programs/rapa/gads/conventional/conventional_gads_faq_010-er.pdf .

### 2.5 표준 오차를 계산하는 실제 소프트웨어와 공유 기준

SAS Institute, SAS/STAT 14.1 User's Guide, The SURVEYMEANS Procedure의 Taylor 분산 공식은 설계 가중 잔차를 PSU별 합산한 후 층별 분산을 합친다. 자유도는 층화된 경우 PSU 수-층 수, 비층화된 경우 PSU 수-1로 정의한다. 문서는 복합 표집에서 1차 표집단위를 지정할 수 있게 한다. 출처: https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm .

동결된 p_h로 사후층화하는 본 프로젝트의 간단한 비층화 독립 PSU 예(1차 추출 비율이 작거나 독립 실행을 생성하는 경우):

$$S_h=\sum_g W_{gh},\quad
\widehat\delta_h=\frac{\sum_g D_{gh}}{S_h},\quad
\widehat\Delta=\sum_h p_h\widehat\delta_h,$$

$$W_{gh}=\sum_{i\in(g,h)}w_i,\quad
D_{gh}=\sum_{i\in(g,h)}w_i(Y_{i1}-Y_{i0}),$$

$$u_g=\sum_h p_h\frac{D_{gh}-\widehat\delta_h W_{gh}}{S_h},\quad
\widehat{SE}=\sqrt{\frac{G}{G-1}\sum_g u_g^2},\quad
CI_{95\%}=\widehat\Delta\pm t_{G-1,0.975}\widehat{SE}.$$

g는 독립 실행 군집(PSU), G는 군집 수, W는 가중 사건수, D는 가중 성공 건수 차이, S_h는 층별 가중 사건 분모, u_g는 비율 차이의 선형화 기여(무차원); SE와 CI도 비율 단위이다. G>1 및 모든 양의 p_h에 S_h>0이 필요하다. 이 식은 층별 비율 추정의 1차 선형화와 비층화 PSU 분산 공식을 결합한 계산이며 SAS의 모든 복합 설계 기능과 동일하다는 뜻이 아니다. 층화된 PSU 추출, 비복원 대량 추출, 2단계 표집, 추정 p_h 및 적은 군집은 별도 설계 분산/반복 가중치를 사용한다. 실제 보장되는 작은 군집의 최소 개수는 not found. SAS 근거: https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm ; https://support.sas.com/documentation/cdl/en/statug/63033/HTML/default/statug_surveymeans_a0000000215.htm .

실무 교차 확인용 SAS 예(설계 가중치 w가 주어지고 PSU가 독립인 경우 단순 가중 비율 평균; 사후층화 p_h 고정에 따른 분산은 calibration/poststrat을 반영하거나 위 식으로 별도 검산):

~~~sas
data paired;
  set event_pairs;
  d = success_new - success_base;
run;
proc surveymeans data=paired mean stderr clm;
  /* STRATA design_stratum; 실제 PSU 추출이 층화된 경우 */
  cluster parent_run;
  weight design_weight;
  var success_base success_new d;
run;
~~~

SAS/STAT은 상용 도구 예시로서 실제 제품을 실행한 것은 아니다. 출처: https://support.sas.com/documentation/cdl/en/statug/66103/HTML/default/statug_surveymeans_syntax01.htm ; https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm .

같은 기준을 후보 1, 2가 공유할 경우 군집 기여 u_g1,u_g2를 같은 g에서 산출한다. 두 개선 차이의 공분산은 비층화 선형화의 경우 G/(G-1) × sum_g u_g1 u_g2. 후보 비교의 분산은 V1+V2-2Cov12. 각 개선량을 독립 관측치처럼 메타 집계하지 않는다. 기준 결과가 고정된 단일 측정에서만 반복 제공되는 경우 그 기준에 조건부인지 아니면 기준의 변동까지 포함하려는지 명시한다. 모든 기준/후보/정상 기회를 한 군집으로 묶어 반복 추출하는 방식으로 공동 불확실성을 계산할 수도 있다. 공식은 SAS의 PSU 잔차합 분산으로부터 확장한 것이다. 출처: https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm .

학습/검증 분할도 같은 문제다. MathWorks cvpartition은 R2025a부터 같은 그룹 조합을 동일 fold에 두는 기능을 제공한다. 해당 API는 그룹과 일반 층화 변수를 동시에 지정하지 못하므로 그룹별 맞춤 분할을 검토한다. scikit-learn StratifiedGroupKFold는 그룹을 분리하면서 클래스 비중의 균형을 시도한다. 이것은 희귀 층이 모든 fold에 반드시 포함된다는 보장이 아니다. TAKT에서는 동일 외생 실행·공통 초기 상태 및 파생 what-if가 train/test를 넘나들지 않게 하고, 다른 판 또는 운영 모드 전체를 보류한다. 출처: https://www.mathworks.com/help/stats/cvpartition.html ; https://scikit-learn.org/stable/modules/cross_validation .

## 3. (c) 실제 실무 수치와 전이 조건

### 3.1 수치 근거표

| 원자료·발행처 | 공개된 수치·분모 | 무엇을 의미하는가 / 전이 제한 | URL |
|---|---|---|---|
| Lin, Kramer, Granderson(2020), Building and Environment 168, LBNL FDD 시험 | 고장 일 단위 입력 47, 정상 28, 합계 75; 세 알고리즘 TPR 70~94%, FPR 36~86%, 정확 진단 51~66%, 오진 13~21%, 진단 없음 0~6% | Fig. 4의 진단율 분모는 고장 47개 입력. 탐지율과 정확 진단율이 크게 다름. 독립 설비 사건 수와 군집 CI는 이 수치만으로 알 수 없음 | https://doi.org/10.1016/j.buildenv.2019.106505 ; https://eta-publications.lbl.gov/sites/default/files/granderson_-_building_fault_detection_and_diagnostic.pdf |
| 같은 연구의 FDD 현장 비용/절감 조사 | 26개 조직, 550개 건물, 97백만 ft²에서 중앙 에너지 절감 8%; 27개 조직의 비용 중앙값: 구축 $8/감시점, 연 소프트웨어 $2.7/감시점, 연 노동 $8/감시점; 감시점 규모 중앙값 약 1,300 | 경제 결과는 건물 운영 자료이며 알고리즘 정확도 또는 반도체 회피 비용으로 전이하지 않음 | https://flexlab.lbl.gov/publications/building-fault-detection-and |
| Crowe, E.; Chen, Y.; Reeve, H.; Yuill, D.; Ebrahimifakhar, A.; Chen, Y.; Troup, L.; Smith, A.; Granderson, J. (2023), Science and Technology for the Built Environment, 산업 FDD 발생 보고 연구 | 다년간 HVAC 장비 60,000대 초과, 고장 유형 90개 초과; AHU 유형 21개가 조사 AHU 중 적어도 20%에 보고됨; 18개 AHU 고장은 관측 기간 중 20% 넘게 지속; 어느 날의 보고 고장 보유 AHU 약 40%, air terminal unit 약 30% | 경보/진단 보고 비중 및 지속성, 정비로 확인한 독립 고장 에피소드 빈도는 아님. 대상 장비, 업체의 검출 룰 및 노출 조건에 종속 | https://doi.org/10.1080/23744731.2023.2263324 ; https://eta.lbl.gov/publications/empirical-analysis-prevalence-hvac |
| Ebrahimifakhar, Yuill, Smith, Granderson, Crowe, Chen, Reeve(2021), International High Performance Buildings Conference | 수천 건물의 익명 자료, 약 10^6개 규모의 고장 보고 레코드; 여러 AFDD 제공사 분류 통합 | 보고 레코드 수는 독립 고장/건물 수가 아님. 현장 분류 정합과 측정 정의의 사례 | https://eta.lbl.gov/publications/analysis-automated-fault-detection |
| MathWorks 왕복 펌프 예제(웹 문서, 확인한 코드) | 원인 세 가지, 정상 포함 8조합, 각 그룹 nPerGroup=100 또는 20; 5분할 중 첫 검증 fold의 전체 accuracy 0.9062, missed-fault 관련 예제 식 결과 1 | 본문 125개/그룹·총 1,000회라는 설명과 실제 코드 100개/그룹·800회(소규모 160회) 불일치. 90.62%는 표시된 예제 검증값이며 산업 실측 아님 | https://www.mathworks.com/help/predmaint/ug/multi-class-fault-detection-using-simulated-data.html |
| FDA(2007), 진단시험 보고 가이드의 계산 예 | 220명 중 실제 양성 51, 음성 169; 민감도 44/51=86.3% (95% CI 74.3~93.2%), 특이도 168/169=99.4% (96.7~99.9%) | 단일 표본/개인으로 가정한 예시. AMS의 반복 핀 CI로 복사 불가; 분자·분모와 구간 보고 형식만 전이 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda |
| NERC GADS 공식 운영 원장 | 5,000기 초과 발전설비 운영 이력, 2013-01-01부터 20 MW 이상 conventional 설비 보고 의무 | 명시한 대상 모집단 및 상태 자료의 사례. 발전소 고장 분포는 반도체 공장에 전이 불가 | https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system/gads-conventional/data-reporting-instructions--templates |

숫자는 연구가 측정한 서로 다른 양을 구별해 제시했다. 절감 8%를 정확도 8%p 개선으로 해석하거나, 하루 고장 보고 장비 비율 40%를 신규 원인 사건 40%로 해석하지 않는다. 위 각 URL이 수치 및 적용 범위 근거다. 모든 원인·산업에서 달성해야 할 종단 해결률, 표준 최소 시험 시드 개수, 62핀으로 필요한 정밀도를 보장하는 기준: not found.

### 3.2 벤더 예제에 대한 실제 감사

MathWorks 예제는 leak, blocking, bearing flag를 결합하고 2차 다항 커널 SVM을 5-fold 분할 중 한 fold에서 검증한다. 검증 코드의 전체 accuracy는 혼동행렬 대각합/전체이고 결과는 0.9062다. 설명은 fault presence 100%라고 하지만 실제 식은 다음이다.

$$1-\frac{\sum_{h>0}M_{h0}}{\sum_{h,j} M_{hj}}.$$

M_hj는 실제 h/예측 j의 건수, 0은 정상. 식은 **미탐지 수를 전체 입력 수로 나눈 비율의 보수**로, 일반적인 고장 조건부 재현율의 분모 sum_{h>0,j}M_hj와 다르며 FP도 빼지 않는다. 예제에서 미탐지 0이라는 결과와 별개로, 일반적인 고장 검출 정확도를 계산할 때에는 위 식을 그대로 복사하면 안 된다. 또한 결함 그룹 생성에서 severity 배열 첫 값이 정상에 해당할 수 있고 실제 flag가 threshold로 정의되므로 그룹 할당량과 최종 label 수가 항상 같지 않다. 소프트웨어 문서의 설명과 실행 코드를 대조해야 한다. 출처: https://www.mathworks.com/help/predmaint/ug/multi-class-fault-detection-using-simulated-data.html (fault parameter variations, CombinedFlag, confusion matrix 코드).

이 예제의 또 하나의 교훈은 전체 탐지와 다중 원인 정확 일치가 다르다는 점이다. 막힘과 막힘+베어링의 신호 스펙트럼이 유사해 오분류되는 사례를 벤더가 보여준다. TAKT의 fishbone 그룹이 유사 원인을 갖는 경우에도 관측 가능한 증상으로 실제 원인/조치의 구별이 가능한지 별도 시험해야 한다. 완전한 외부 실측 검증, 배포 발생률, 독립 군집별 CI: not found. 출처: 같은 MathWorks 예제 https://www.mathworks.com/help/predmaint/ug/multi-class-fault-detection-using-simulated-data.html ; DSI의 single/multiple fault isolation 설명 https://www.dsiintl.com/express-on-line-help/glossary_of_testability_terms.htm .

### 3.3 전이 조건과 실무-학술 격차

현장에서 정량 목표는 시험 종류, 설치 장비, 실제 운전/정비 규칙에 따라 계약한다. 예를 들어 ASHRAE 207-2025의 공개 범위는 외기냉방 장치 및 순간/단기 조건이고, FDA 가이드는 대상 사용 환경에 대표성을 요구하며, NIST Measure 2.3은 배포 유사 조건에서 성능을 입증하도록 한다. 출처: https://www.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ .

| 비교 | 실무 자료에서 확인 | TAKT가 추가할 방법 |
|---|---|---|
| 시험 범위 | FMEA 및 특정 장비/고장 기능 시험, 정상 및 다양한 강도 | 원인×상태×심각도×조합의 범위 및 미검증 질량 |
| 진실 자료 | 설비/고장/정비 사건 기록, 시험 조건 ground truth | 주입 ID는 채점 전용, 실제 현장은 독립 정비 확인 |
| 발생률 | 실패율 가중 시험성 선례, 운영 설비/원인 집계 | 배포 원장 p_h와 표집확률 pi_i 분리, 대표성 확인 |
| 분산 | SEMI E10은 특정 RAM 지표 불확실성, SAS는 복합 표집 분산 | AMS 종단 짝차이에 맞는 PSU·공유 기준 공분산 |
| 보류 | 벤더 group-fold, NIST 배포 유사 평가 | 외생 실행·상태·판 단위 보류 및 전이 오차 검정 |
| 경제성 | 산업 FDD 절감과 비용, 정비성 요구 | 정확 진단, 물리 추가 회복, 경제적 통과를 각각 보고 |

출처: https://webstore.iec.ch/en/publication/26359 ; https://www.iso.org/standard/64076.html ; https://www.dsiintl.com/wp-content/uploads/2017/04/mil_std_2165.pdf ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm ; https://www.mathworks.com/help/stats/cvpartition.html ; https://flexlab.lbl.gov/publications/building-fault-detection-and ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ .

위와 같은 절차와 사례는 실제 문서로 확인했으나 업계 전체의 채택 비율은 not found. 공학 표준에서 커버리지를 시험하는 관행과 학술 통계의 모집단 추정을 같은 수준의 증거로 볼 수 없다. 원인 발생 비중만 이동하고 층내 조건부 성공률이 유지되는 경우에는 재가중이 타당하나, 새 레시피·센서·승인 상태·고장 지속시간·동시 원인 패턴이 변화하면 층내 분포까지 달라질 수 있다. 이는 보류 시험에서 확인해야 할 가정이다. 데이터의 배포 이전/이후 검증 원칙 근거: https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ .

## 4. (d) 공개 검증 자료: 대표 발생 기록과 층화 시험 기록을 분리해서 사용

### 4.1 산업 운영 원장 자료

| 공개 자료 및 발행자 | 분모·대표성의 근거 | 접근·한계 |
|---|---|---|
| NERC GADS Cause Code Reports, 연도별(2025 및 2024 보고서 2026-10-21 갱신) https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system/gads-conventional/gads-cause-code-reports | 원인별 이벤트와 설비 수 집계, MW/MWh 손실. GADS conventional 20 MW 이상 보고 의무 등 범위는 https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system/gads-conventional/data-reporting-instructions--templates | 연간 집계 파일 공개. 장비 직접 식별 정보 제외; 개별 업체 원장 및 짝지은 알고리즘 진단 결과 not found. 파일 자체의 재배포 라이선스와 정확한 원인별 건수는 이번에 내려받아 재계산하지 못함(not found). |
| NERC Generating Unit Statistical Brochures https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system/gads-conventional/generating-unit-statistical-brochures | 연간 및 5년 집계, 사건 보고 설비만 포함한 버전과 무사건 설비까지 포함한 버전을 별도로 제공 | 공개 통계. 둘을 비교하면 분모 선택의 중요성을 검증할 수 있다. AMS 사건별 정답 및 표집확률 not found. |
| NERC GADS 원인 기여 FAQ https://www.nerc.com/globalassets/programs/rapa/gads/conventional/conventional_gads_faq_010-er.pdf | 사건 식별, 사건 크기, 주원인 및 추가 작업 분리. 최대 99개 연결 레코드 | 공개 FAQ; 개별 운영 원장 아님. 추가 원인 코드는 선택적으로 보고되므로 동시 원인 완전성이 보장되지 않는다. |
| Crowe 외(2023), LBNL의 상용 FDD 운영 자료 분석 https://eta.lbl.gov/publications/empirical-analysis-prevalence-hvac | 60,000대 초과, 90여 유형의 다년간 보고; 장비 단위 및 시간 지속 비중의 실무 근거 | 공개 연구 요약·논문; 개별 상용 FDD 업체별 원시 진단/정비 일치 자료, 사건 포함확률, 원장 라이선스 not found. 보고된 fault는 실제 미탐지까지 포함하는 참조 진실이 아니다. |
| U.S. DOE Form DOE-417, 전력 긴급 사건·교란 보고 https://doe417.energy.gov/ | 과거 연도 보고 사건 데이터 표 공개 | 정해진 보고 대상으로 제한. 모든 고장 모집단·진단 정확도가 아니며 AMS 판의 가중치로 사용하지 않는다. 해당 파일별 재배포 조건 not found. |

NERC 공식 페이지의 보고용 접근은 등록 주체 및 인증서 요건이 있다(https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system). 공개 집계 페이지 열람과 개별 기업 데이터 이용 권한을 혼동하지 않는다. 이 자료는 **배포 분모 원장이 무엇을 기록해야 하는가**를 검증하는 사례이며 제조 진단 성능을 검증하는 완전한 정답지는 아니다.

### 4.2 고장·정상·강도·조합이 기록된 평가용 자료

DOE 및 Berkeley Lab의 FDD 데이터 공개 사이트는 여러 HVAC 시스템에 대해 고장/정상 구간의 ground truth와 시계열을 제공한다. Granderson, Lin, Harding, Im, Chen(2020), Scientific Data 7:65, 원 데이터 논문은 계절, 운전 조건, 고장 강도, 실제 제어 시스템에서 얻을 수 있는 계측량을 포함하는 모의/실험 자료를 설명한다. 출처: https://eta-publications.lbl.gov/publications/building-fault-detection-data-aid ; https://faultdetection.lbl.gov/data/ .

| 평가 자료 | 확인한 자료 단위와 수치 | 접근 및 한계 |
|---|---|---|
| LBNL RTU https://faultdetection.lbl.gov/dataset/rtu/ | 시뮬레이션·실험실·현장 자료 구분; 모의 zip 74 CSV, 10개 고장 유형과 강도, 7 정상 사례; 전체 페이지의 시간 범위 1~183일, 1분 샘플링 | CSV 다운로드 전에 이름·조직·이메일·업종 등의 입력 및 쿠키가 필요하다고 표시. 파일별 재배포 라이선스 not found. 파일 한 개의 고장 조건이 독립 현장 사건 1건이라는 보장은 없음. |
| LBNL Dual-duct AHU https://faultdetection.lbl.gov/dataset/simulated-dd-ahu-dataset/ | HVACSIM+ 모의 56 CSV, 15개 고장 유형 및 강도, 1개 정상 사례, 365일·1분 간격·114개 측정 변수(페이지 Data Details) | 동일 설비 모형의 장기 시계열. 사이트 등록 입력·쿠키 방식. 원인 자연 발생 비중과 진짜 동시 고장의 다중 실측 not found. |
| LBNL 다른 유형 https://faultdetection.lbl.gov/data/ | single-duct AHU 5개 고장 유형, chiller plant 7개, boiler 5개; 각각 365일 모의로 설명 | 시험 범위와 계측 항목의 검증용. 자연 발생 사건의 대표 표본으로 간주하지 않는다. |
| Lin, Kramer, Granderson(2020) 실제 세 알고리즘 시험 https://doi.org/10.1016/j.buildenv.2019.106505 ; https://eta-publications.lbl.gov/sites/default/files/granderson_-_building_fault_detection_and_diagnostic.pdf | 47 고장 입력과 28 정상 입력의 탐지/진단 집계(Fig. 4), Tables 4–6은 알고리즘 결과·날짜·진단 목록의 사례 기록 | 논문은 공개 연구기관 사본. 상용 FDD 제공사의 전체 개별 예측, 군집 ID, 포함확률, 조치 후 결과 및 재배포 권한 not found. |
| MathWorks 모의 펌프 https://www.mathworks.com/help/predmaint/ug/multi-class-fault-detection-using-simulated-data.html | 다중 조합·강도·잡음·정상, 구성 스크립트와 혼동행렬 계산 코드 | 공개 HTML, 재실행에 MATLAB/Simulink 및 해당 툴박스와 지원 파일 필요. 소프트웨어 라이선스 및 모델 접근을 확인해야 함. 별도 현장 발생 자료는 not found. |

공개 LBNL 자료의 구조적 장점은 원인 유형과 강도 및 정상 구간을 명시한 inventory와 CSV의 결합이다. 원인 균등 시험 파이프라인의 입력, 층화 집계, 보류 설비/강도 및 실제 운전 조건 평가를 구축할 수 있다. 다만 자연 고장 원장을 얻었다는 뜻은 아니며, 가중치 p_h를 LBNL 파일 수의 비중으로 정하지 않는다. 이번 조사에서는 CSV와 NERC 스프레드시트 원자료를 내려받아 원인별 건수 및 모델 예측을 재검산하지 않았다. 공개 평가 결과와 함께 실제 발생률, 포함확률, 군집 ID, 물리·경제적 해결을 모두 담은 반도체 산업 자료: not found.

### 4.3 LBNL 사례를 TAKT 채점 계약으로 옮기기

LBNL(2020) 시험 절차는 driving conditions·fault type·intensity로 시나리오를 정하고, 한 평가 결과를 산출할 input sample을 정의하며, ground truth와 실제 알고리즘 출력으로 지표를 계산한다. 원인 목록에 정답이 있으면 정확 진단으로 인정하는 시험 기준도 보여 준다. 출처: https://eta-publications.lbl.gov/sites/default/files/granderson_-_building_fault_detection_and_diagnostic.pdf (2절, 3.2.1 및 Fig. 4).

| 알고리즘 | 탐지/고장 47 | 오경보/정상 28 | 정확 진단/고장 47 |
|---|---:|---:|---:|
| APAR instantiation | 70% | 36% | 51% |
| FDD offering 1 | 83% | 75% | 66% |
| FDD offering 2 | 94% | 86% | 66% |

원자료 Fig. 4의 반올림된 비율을 전재한 요약이다. 정확 진단은 true positive 이후 평가되지만 표시된 분모는 47 전체다. 따라서 탐지율 94%인 시스템과 83%인 시스템이 정확 진단율에서 동일할 수 있다. 추가로 최고 탐지율이 최고 오경보율과 함께 나타난다는 것이 이 시험의 사례다. 이 집계값을 독립 일/설비/건물 표본으로 간주해 이항 신뢰구간을 만드는 것은 적절한 군집 정보 없이 정당화되지 않는다. 출처: https://eta-publications.lbl.gov/sites/default/files/granderson_-_building_fault_detection_and_diagnostic.pdf (Fig. 4, 3.2.2). TAKT는 원인별 집합 정확도와 실제 시도 가능한 top-k, 물리·경제 결과를 더 엄격히 분리하고, 보고서에 가중 분모와 군집 수를 추가한다.

## 5. (e) 재현 가능한 비교: 불균등한 군집 크기·복합 고장 층의 사례

### 5.1 시험 계획

이 절은 본 보고서에서 새로 만든 합성 예제다. 기존 일반 보고서의 두 원인·일정 군집 크기 예제를 재사용하지 않는다. 표준/벤더의 현장 평가 계약을 숫자로 재현하는 것이며 실제 공장/AMS 성능 검증은 아니다.

- A: 설비 단일 고장, B: 소모품 단일 고장, C: 동시 설비+소모품 고장 에피소드. 다른 원인은 이 교육용 모집단의 범위 밖으로 가정한다. 실제 TAKT에서는 반드시 전체 원인 및 미지원 층을 포함한다.
- 목표 배포 원장에서 A/B/C 비중이 70/20/10%라고 가정한다. 이는 임의 값으로 실제 비중 not found.
- D(균등 검증판): 독립 외생 실행 10개, 군집 내부 사건 수는 서로 다르고, 합계 A/B/C가 각 30건이다. 기준/후보는 같은 사건에 대해 동결된 진단 계약을 적용한다.
- H(보류판): D와 다른 외생 실행 10개, 총 120건, A/B/C=84/24/12. 실측이 아닌 목표 비중을 맞춘 독립 합성 자료다. 이 예시는 고장 조건부 성능만 평가한다. 정상 오경보와 조치 계약을 확인하지 않으면 실제 운영 승인 불가.
- 각 군집은 한 실행 묶음이며, D/H는 서로 독립으로 가정한다. 층 내부 사건의 1차 표집 설계 가중치는 동일(1)이고 목표 비중을 고정해 표준화한다. 군집 수 10은 통계적 권장 최소치가 아니라 계산 예시.
- 기준 정책은 현 운영 버전, 후보는 같은 입력에서 향상된 진단 정책으로 가정. Y=1은 사전 고정된 자동 탐지+장비+원인 정확 진단이며 C에서 정답 집합 전체가 일치해야 한다. 엄격한 조치 성능에도 동일 추정 절차를 별도로 적용할 수 있다.

설계 근거: MIL 시험성의 실패율 가중 https://www.dsiintl.com/wp-content/uploads/2017/04/mil_std_2165.pdf ; MathWorks 다중 조합 https://www.mathworks.com/help/predmaint/ug/multi-class-fault-detection-using-simulated-data.html ; NIST 배포 조건 검증 https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; SAS PSU 분산 https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm .

### 5.2 입력 원장(재현용)

각 행의 nA,nB,nC는 군집 내 고장 사건 수, bA,bB,bC는 기준 성공 수, cA,cB,cC는 후보 성공 수다. 같은 D 또는 H 행에서 두 팔은 짝이며, D의 행 번호와 H의 같은 번호는 서로 다른 실행이다. 개별 사건의 짝 전이표까지 보존하지 않은 합성 집계이므로 McNemar 등 사건별 전이 분석은 불가능하지만, 군집별 합과 층별 차이 분산에는 충분하다.

| D 군집 | nA | nB | nC | bA | bB | bC | cA | cB | cC |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 3 | 2 | 3 | 1 | 0 | 3 | 2 | 1 |
| 2 | 2 | 4 | 3 | 2 | 1 | 1 | 1 | 3 | 2 |
| 3 | 3 | 2 | 4 | 2 | 1 | 1 | 2 | 2 | 3 |
| 4 | 4 | 3 | 3 | 3 | 2 | 1 | 2 | 3 | 2 |
| 5 | 2 | 3 | 4 | 2 | 1 | 1 | 2 | 2 | 3 |
| 6 | 3 | 4 | 2 | 3 | 2 | 0 | 2 | 3 | 1 |
| 7 | 4 | 2 | 3 | 3 | 1 | 1 | 2 | 1 | 2 |
| 8 | 2 | 4 | 4 | 1 | 2 | 0 | 2 | 3 | 2 |
| 9 | 3 | 3 | 2 | 3 | 1 | 1 | 2 | 2 | 1 |
| 10 | 3 | 2 | 3 | 2 | 1 | 0 | 2 | 2 | 2 |
| 합계 | 30 | 30 | 30 | 24 | 13 | 6 | 20 | 23 | 19 |

| H 군집 | nA | nB | nC | bA | bB | bC | cA | cB | cC |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 2 | 1 | 6 | 1 | 0 | 5 | 1 | 1 |
| 2 | 14 | 4 | 2 | 12 | 2 | 1 | 10 | 3 | 1 |
| 3 | 7 | 2 | 1 | 5 | 1 | 0 | 5 | 2 | 1 |
| 4 | 7 | 2 | 1 | 6 | 0 | 0 | 5 | 1 | 0 |
| 5 | 7 | 2 | 1 | 6 | 1 | 0 | 5 | 2 | 1 |
| 6 | 14 | 4 | 2 | 11 | 2 | 1 | 10 | 3 | 1 |
| 7 | 7 | 2 | 1 | 6 | 1 | 0 | 5 | 1 | 1 |
| 8 | 7 | 2 | 1 | 5 | 1 | 0 | 6 | 1 | 0 |
| 9 | 7 | 2 | 1 | 6 | 0 | 1 | 5 | 2 | 1 |
| 10 | 7 | 2 | 1 | 6 | 1 | 0 | 5 | 1 | 0 |
| 합계 | 84 | 24 | 12 | 69 | 10 | 3 | 61 | 17 | 7 |

### 5.3 계산 결과(직접 실행)

D의 균등 표집 비중 q=(1/3,1/3,1/3)이고 목표 p=(0.7,0.2,0.1)이므로 점추정 재가중 계수 p/q는 (2.1,0.6,0.3)이다. H에서는 q=p. 계산은 층별 분모를 유지한 사후층화 비율 차이의 선형화(2.5절)를 사용한다. 단순 사건 이항 CI는 사용하지 않는다. 입력·코드는 아래에 수록했으며 외부 실측 수치가 아니다. 분산 계산의 실무 참고: https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm .

| 판 | 층 | 기준 성공/분모 | 후보 성공/분모 | 개선 %p |
|---|---|---:|---:|---:|
| D | A | 24/30 = 80.00% | 20/30 = 66.67% | -13.33 |
| D | B | 13/30 = 43.33% | 23/30 = 76.67% | +33.33 |
| D | C | 6/30 = 20.00% | 19/30 = 63.33% | +43.33 |
| H | A | 69/84 = 82.14% | 61/84 = 72.62% | -9.52 |
| H | B | 10/24 = 41.67% | 17/24 = 70.83% | +29.17 |
| H | C | 3/12 = 25.00% | 7/12 = 58.33% | +33.33 |

| 평가 | 기준 성공률 | 후보 성공률 | 개선 %p | 군집 SE (%p) | 양측 95% CI (%p) |
|---|---:|---:|---:|---:|---:|
| D 원인 균등 | 47.78% | 68.89% | +21.11 | 3.85 | [12.41,29.81] |
| D 배포 가중 | 66.67% | 68.33% | +1.67 | 5.26 | [-10.23,13.57] |
| H 원인 균등 | 49.60% | 67.26% | +17.66 | 5.70 | [4.77,30.55] |
| H 배포 가중 | 68.33% | 70.83% | +2.50 | 2.64 | [-3.46,8.46] |

각 판 10군집, 비층화 PSU 자유도 9, t_(9,0.975) 약 2.262. D 배포 가중 기준의 95% CI [59.26,74.07]%, 후보 [60.79,75.87]%; H의 기준 [64.30,72.36]%, 후보 [66.41,75.25]%. 기준·후보 개별 CI를 빼서 차이 CI를 만들지 않고, 같은 군집에서 차이 자체의 분산을 계산했다. D에서 균등 성능 향상은 크게 보이지만 배포 가중 및 H 직접 추정은 모두 0을 포함한다. 또한 원인 A 성능이 악화되므로 A가 중요한 운영/안전 요구라면 전체 평균과 별도로 판정한다.

p 민감도: D의 Delta(p)=(-4/30)p_A+(10/30)p_B+(13/30)p_C, p_A+p_B+p_C=1. B:C=2:1을 고정하면 Delta(p_A)= (11-15p_A)/30. 개선의 점추정 부호가 바뀌는 p_A는 11/15≈73.33%이다. 목표 70%와 가까우므로 p_A의 추정 오차 자체도 중요하다. 이 경계는 합성 자료 계산이며 현장 원인 빈도가 아니다.

### 5.4 재현 코드

다음 코드를 NumPy/SciPy로 실행했다. 동일 사건의 성공 집계로부터 가중 평균·짝차이·군집 SE를 검산할 수 있다. 군집별 사건 수가 달라도 정확한 층별 분모를 사용한다.

~~~python
import numpy as np
from scipy.stats import t

D = np.array([
 [4,3,2,3,1,0,3,2,1],
 [2,4,3,2,1,1,1,3,2],
 [3,2,4,2,1,1,2,2,3],
 [4,3,3,3,2,1,2,3,2],
 [2,3,4,2,1,1,2,2,3],
 [3,4,2,3,2,0,2,3,1],
 [4,2,3,3,1,1,2,1,2],
 [2,4,4,1,2,0,2,3,2],
 [3,3,2,3,1,1,2,2,1],
 [3,2,3,2,1,0,2,2,2]])
H = np.array([
 [7,2,1,6,1,0,5,1,1],
 [14,4,2,12,2,1,10,3,1],
 [7,2,1,5,1,0,5,2,1],
 [7,2,1,6,0,0,5,1,0],
 [7,2,1,6,1,0,5,2,1],
 [14,4,2,11,2,1,10,3,1],
 [7,2,1,6,1,0,5,1,1],
 [7,2,1,5,1,0,6,1,0],
 [7,2,1,6,0,1,5,2,1],
 [7,2,1,6,1,0,5,1,0]])

def evaluate(a, p):
    n, b, c = np.hsplit(a, 3)
    N = n.sum(axis=0)
    G = len(a)
    assert G > 1 and np.all(N > 0)
    assert np.all((0 <= b) & (b <= n))
    assert np.all((0 <= c) & (c <= n))
    assert np.isclose(p.sum(), 1) and np.all(p >= 0)

    def calc(z):
        r = z.sum(axis=0) / N
        est = p @ r
        u = ((z - n*r) / N * p).sum(axis=1)
        assert np.isclose(u.sum(), 0)
        se = np.sqrt(G/(G-1) * np.sum(u**2))
        half = t.ppf(.975, G-1)*se
        return np.array([est,se,est-half,est+half])*100

    # rows: baseline, candidate, paired delta
    # columns: estimate, SE, CI low, CI high
    return np.stack([calc(b),calc(c),calc(c-b)])

for name, a in [('D',D),('H',H)]:
    for p in [np.ones(3)/3, np.array([.7,.2,.1])]:
        print(name, p, np.round(evaluate(a,p), 3))

# Optional: independent cluster bootstrap percentile CI.
# If a replicate lacks a positive-mass stratum, the estimate is undefined.
def cluster_bootstrap(a,p,B=10000,seed=101):
    rng = np.random.default_rng(seed)
    estimates, invalid = [], 0
    for _ in range(B):
        z = a[rng.integers(0,len(a),len(a))]
        n,b,c = np.hsplit(z,3)
        if np.any(n.sum(0)==0):
            invalid += 1
            continue
        estimates.append(100*p@((c-b).sum(0)/n.sum(0)))
    if invalid:
        return {'invalid_replicates':invalid,'ci':None}
    return {'invalid_replicates':0,
            'ci':np.quantile(estimates,[.025,.975])}

# Optional sensitivity: leave out a whole run, not an event or one arm.
for a in (D,H):
    d = [evaluate(np.delete(a,g,axis=0), np.array([.7,.2,.1]))[2,0]
         for g in range(len(a))]
    print('leave-one-cluster-out point range',min(d),max(d))
~~~

위 본문 표는 실제 실행한 선형화 계산만 보고하였다. 부트스트랩 및 leave-one-out 보조 코드는 추가 실행 방법이며 그 결과를 이 보고서에서 검증했다고 주장하지 않는다. 일반 복합확률표집을 정확히 복제하는 부트스트랩은 설계에 맞춘 가중치와 PSU 층화를 추가해야 한다. 10개 군집의 nominal 95% 포함률이 실제로 95%라는 검증: not found. SAS 문서: https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm .

### 5.5 보류 결과 및 반증 계약

방법 검증과 후보 정책 검증은 서로 다르다. D의 균등 개선이 양수라는 것은 보강 표본에 대한 증거이며 배포 개선을 입증하지 못한다. 배포 가중 차이 D=+1.67%p, H=+2.50%p로 근사하지만 둘 다 넓은 구간이다. 독립 D/H 가정에서 전이 차이 e=Delta_H-Delta_D=+0.83%p, SE_e=sqrt(5.26²+2.64²)≈5.88%p라는 단순 합성 계산이 가능하다. 유효 자유도 또는 공동 부트스트랩으로 허용 전이 오차 대비 검증해야 한다. 가령 허용 전이 오차를 ±5%p로 정한다고 해도 이 예시의 불확실성으로 동등성을 증명할 수 없다. ±5%p는 예시이고 승인된 값 not found.

| 주장 | 시험 및 기각/보류 조건 |
|---|---|
| 가중치가 배포 성능을 재현한다 | 독립 보류 원장의 직접 성능과 가중 예측 차이가 사전 허용 오차를 체계적으로 초과하면 층내 전이 가정 또는 가중치 구축을 반증. 허용 범위 내임을 입증할 정밀도가 없으면 보류 |
| 군집 분산 추정이 타당하다 | 알려진 모의 모집단에서 전체 확률표집을 반복하여 편향과 nominal CI 반복 포함률을 측정; 목표에 미달하면 설계/분산 구현 재검토 |
| 후보가 기준보다 개선된다 | 사전 최소 개선량을 delta_min이라 할 때 하한이 delta_min을 넘지 않으면 개선 채택 보류. 상한이 0 미만이면 악화의 근거. 별도 중요한 원인층/안전 제한을 충족하지 않으면 전체 개선과 무관하게 실패 |
| 정상 운영도 보존된다 | 정상 노출 대비 오경보/불필요 정비/위험 및 비용의 가드레일 실패 시 배포 불가 |
| 실제 현장 전이 | 비선별 실제 현장 원장과 독립 검증이 없는 경우 시뮬레이터 결과로만 표시. 실제 제조 현장 성능 not found |

이 기준은 TAKT 판정 계약 제안이다. NIST의 배포 조건/불확실성 평가, FDA의 외적 타당성·대표성 보고, SAS의 표집 설계 분산 근거: https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm .

## 6. TAKT/AMS 적용 — 연구 원장과 승격 기준

기존 내부 20건 목표 시험을 배포 분포로 재사용하지 않는다. 설비 6건에서 물리 회복이 5건이어도, 승인된 정비 조치·경제성 제약과 실제 자동 조준이 다른 계약이다. 81개 채점 가능 사건에 대한 종단 점수는 0/81이지만, 62핀이 독립이라는 가정 또는 59/65와 14/71 등의 분모를 연쇄 곱할 근거는 not found. 현재 성능의 실제 배포 가중 정확도 및 짝차이 CI는 원장 재구성 전에는 not found. 내부 자료: 01-FACTORY-SIM-BRIEF.md, 공개 URL not found.

### 6.1 구현할 최소 원장

| 레코드 | 반드시 필요한 필드 | 실무 근거 |
|---|---|---|
| exposure | population_id, site/board, equipment, state, operating_time, observed_from/to, coverage_version | SEMI E10의 상태·RAM 분모 https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| failure_event | event_id, onset/end, equipment, failure_mode, cause_set, primary_cause, contribution, severity, label_source, verified | ISO 14224 및 NERC 기여 코드 https://www.iso.org/standard/64076.html ; https://www.nerc.com/globalassets/programs/rapa/gads/conventional/conventional_gads_faq_010-er.pdf |
| alarm_decision | pin_id, decision_time, available_data_hash, observed_state, pending_maintenance, candidate_budget, alarm_id, event links | IEC 62682 https://webstore.iec.ch/en/publication/65543 |
| trial_sampling | frame_id, cluster_id, parent_state_id, seed_pair_id, event_id, cause/operating stratum, selection path, pi, p, weight source, duplicate key | SAS 복합표집 및 FDA 시험 모집단 구별 https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda |
| paired_outcome | 동일 event_id/parent × arm, baseline_hash, policy version, D/E/C/L/P/K, action_time, no_response_reason, physical/economic result, censoring, label_version | 국방 시험성 및 LBNL 평가 절차 https://www.dsiintl.com/wp-content/uploads/2017/04/mil_std_2165.pdf ; https://doi.org/10.1016/j.buildenv.2019.106505 |
| claim | estimand, target_population, valid window, inclusion design, p source/version, N by cause, n pins, G clusters, comparator, split, weights, effect, interval, method, scope, unsupported mass, acceptance rule | NIST TEVV https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; SAS https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm |

여러 연구가 공통 기준을 사용하면 claim에 공유 baseline_hash뿐 아니라 실제 기준 실행 ID와 독립 군집 집합, 비교 계열 ID도 저장한다. 그래야 이미 평가한 후보를 탐색 후 선택하더라도 보류 데이터에서 독립 검증할 수 있다. FMEA-MSR는 조치와 위험 검토의 이력을 관리하는 참고이며, 구체적인 AMS acceptance gate는 프로젝트가 정해야 한다. 출처: https://www.aiag.org/training-and-resources/manuals/details/FMEAAV-1 ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ .

### 6.2 권고 순서

1. 운영 원장과 스트레스 시험 원장을 분리. 전체 운전 시간과 모든 적격 고장(미탐지 포함), 동시 원인 및 원인 미확정 질량을 먼저 계측한다.
2. 판정 시각·사용 가능 입력·장비 후보/레버 예산·정답 및 제외/자연 회복 규칙을 동결한다.
3. 희귀 원인을 더 많이 뽑되 포함확률을 기록하는 재현 가능한 표집 계획을 시행한다. 표집을 확률 설계로 만들 수 없으면 조건부 스트레스 시험으로만 등록한다.
4. 동일 외생 실행의 기준/후보 전체를 보존하고 사건별 짝차이 및 독립 PSU를 기록한다.
5. 원인별 분자·분모, 균등과 발생률 가중 지표, 정상 오경보, 추가 물리 해결과 경제성의 각 CI를 공개한다. 작은 군집·불확실한 원인 빈도에 대한 민감도를 확인한다.
6. LBNL 등의 독립 공개 입력을 이용해 평가 계약·코드·조합 점수의 동작을 검증한다. 실제 TAKT 운영 비중의 보류판을 미리 지정하여 동일 계약으로 비교한다.
7. 사용 조건 밖의 평가를 일반화하지 않고 운영 로그에서 분포와 성능을 재검증한 뒤 주장 범위를 승격한다.

절차 근거: https://www.iso.org/standard/64076.html ; https://webstore.iec.ch/en/publication/65543 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm ; https://faultdetection.lbl.gov/data/ ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ .

## 7. 조사 한계 및 미확인 사항

- 기존 E101을 GitHub에서 읽고 신규 근거 중심으로 작성했다. 검색 범위는 ISO/IEC/SEMI, AIAG/VDA, DLA/MIL, SAE, ASHRAE, NIST, FDA, SAS/MathWorks, NERC, DOE/LBNL이다. 전 세계 현장 표준 전체를 체계적으로 전수 조사한 것은 아니다.
- ISO/IEC/SEMI/AIAG/VDA/ASHRAE 유료 규격은 발행 기관 공개 초록·범위·공식 소개를 확인했다. 열람하지 못한 상세 규범 조항에 대해 단정하지 않았다. MIL-STD-2165의 역사적 PDF 원문 텍스트를 확인했고 현재 MIL-HDBK의 DLA 등록을 별도 확인했으나 DLA의 원문 이미지 링크 접근은 실패했다. 역사적 표준, 현재 핸드북, 계약상 인증 의무를 구별했다.
- LBNL 시험의 Fig. 4/본문과 NERC FAQ의 PDF 텍스트를 확인했다. LBNL, NERC, 역사적 MIL PDF의 페이지 이미지 스크린샷 접근은 cache miss로 실패해 본문 텍스트·추출 표 및 공식 등록/요약을 근거로 삼았다. 이미지 수치까지 독립 대조했다고 주장하지 않는다.
- 공개 LBNL CSV와 NERC 집계 파일의 원시 행 및 상용 진단 예측을 내려받아 모델 재실행·전수 집계하지 않았다. 데이터 원장 접근과 공개 라이선스의 정확한 범위가 확인되지 않으면 not found로 기록했다.
- 실제 TAKT/반도체 제조 배포 모집단의 원인 발생률, 표집 포함확률, 원인별 조치의 독립 짝 결과, 독립 군집 수, 실제 종단 해결·경제 가중 효과, 보편 최소 표본 수: not found.
- 합성 계산은 A/B/C 70:20:10, 두 판 각 10개 군집 및 엄격한 진단 정답을 임의 선택하여 직접 계산했다. 이는 새 방법의 재현 예제이지 실제 현장 정확도나 후보 채택의 근거가 아니다. 실제 확률 표집의 반복 포함률을 시험하지 않았고, 부트스트랩 보조 코드는 실행 결과를 보고하지 않았다. 실제 사전 판정 한계 및 보류 데이터는 프로젝트 승인 필요.
- 근거의 강도: 직접 산업 시험성 가중 선례와 복합표집 소프트웨어의 존재는 확인. TAKT와 동일한 종단 간 제조 평가에 대한 직접 외부 실증은 not found. 임의로 수치를 채우지 않는다.

## 8. 최종 대응표 — 현장 실무 관점에서 우리 사례에 바뀌는 것

| ID | 우리 사례에 바뀌는 것 | 직접 근거 URL |
|---|---|---|
| E101-P01 | 실패 원인 발생률 가중 탐지율·격리율과 균등 커버리지를 별도로 표시 | https://www.dsiintl.com/wp-content/uploads/2017/04/mil_std_2165.pdf ; https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=121172 |
| E101-P02 | SEMI 상태 분모와 설비/고장/정비 원장으로 목표 모집단·노출량을 구축 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.iso.org/standard/64076.html |
| E101-P03 | FMEA 위험 등급과 원인 표집 할당, 실제 발생 빈도를 분리 | https://webstore.iec.ch/en/publication/26359 ; https://blog.aiag.org/new-aiag-vda-fmea-handbook-and-trainings-available |
| E101-P04 | 고장 사건·경보·기여 원인·핀을 별도 ID로 기록하여 중복 방지 및 조치 시각 고정 | https://webstore.iec.ch/en/publication/65543 ; https://www.nerc.com/globalassets/programs/rapa/gads/conventional/conventional_gads_faq_010-er.pdf ; https://www.iso.org/standard/88027.html |
| E101-P05 | 원인 보강표본은 알려진 포함확률·별도 p로 재가중하고 대상 모집단을 명시 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; https://support.sas.com/documentation/cdl/en/statug/66103/HTML/default/statug_surveymeans_syntax01.htm |
| E101-P06 | 공통 기준/후보의 짝차이를 실행 PSU 단위로 보존하고 군집 분산 및 공유 공분산 계산 | https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm |
| E101-P07 | 동시 고장 집합 정확도, 후보 크기·정밀도, 조건부 격리를 구별 | https://www.mathworks.com/help/predmaint/ug/multi-class-fault-detection-using-simulated-data.html ; https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html ; https://www.dsiintl.com/express-on-line-help/glossary_of_testability_terms.htm |
| E101-P08 | 진단율 분모를 탐지율과 구별하고 정상 오경보를 함께 측정 | https://doi.org/10.1016/j.buildenv.2019.106505 ; https://eta-publications.lbl.gov/sites/default/files/granderson_-_building_fault_detection_and_diagnostic.pdf |
| E101-P09 | 산업 운영 집계와 공개 주입 시험의 역할을 분리: 발생률 원장 참고 vs 진단 코드 검증 | https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system/gads-conventional/gads-cause-code-reports ; https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system/gads-conventional/generating-unit-statistical-brochures ; https://faultdetection.lbl.gov/data/ ; https://eta.lbl.gov/publications/empirical-analysis-prevalence-hvac |
| E101-P10 | 그룹 단위 보류 및 배포 유사 조건 독립 시험으로 전이 실패 검증; 지식베이스에 분모/가중치/CI/범위 동봉 | https://www.mathworks.com/help/stats/cvpartition.html ; https://scikit-learn.org/stable/modules/cross_validation ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ |
