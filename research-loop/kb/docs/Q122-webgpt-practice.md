---
id: Q122-webgpt-practice
question_id: Q122
domain: simulation-evaluation
source: webgpt-practice
title: 정책 채택 판정의 보호 지표 — 비열등 한계와 「새 막힘」 규칙
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q122 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q122 실무 연구 보고서 — 비용 개선, 서비스 비열등성, 신규 차단 무관용을 운영 가능한 판정 계약으로 만드는 방법

- 조사일: 2026-11-29
- 대상: TAKT의 물류 배차 정책 및 공장/AMS의 조치 정책에 대한 채택·보류·거부·배포중단 판단.
- 기존 보고서: master의 research-loop/results/Q122/webgpt.md를 GitHub 플러그인으로 읽었다(원문 blob cfc57a931133e17fecf0b4b51177d2359dd5d1ac). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q122/webgpt.md
- 범위: 기존 보고서의 FDA 비열등성 이론, Spotify 다중 지표 판정, CRN, 층화 추정, 다중검정 및 통계 라이브러리 설명을 되풀이하기보다 실제 제품 문서·품질 및 위험 관리 표준·운영 사례·공개 규제기관 판정 기록에서 새 근거를 찾는다. 필요한 수식은 독립적으로 사용할 수 있도록 간결히 재정의한다.
- 표기: **[확립]** 가정이 명시된 수학적 관계; **[표준/지침]** 해당 발행기관의 명시적 요구 또는 권고(적용 범위 안에서만); **[현장 사례]** 기업·규제기관이 공개한 사례 또는 제품의 동작; **[논쟁/선택]** 조직마다 다른 판단 또는 이전 가능성이 확인되지 않은 방법; **[제안]** TAKT를 위한 설계, 승인된 현재 사양이나 실측 결과 아님; **not found** 공개 원문에서 근거를 찾지 못했거나 확인할 수 없었음.
- 내부 자료: 첨부 00-PROJECT-BRIEF.md, 01-FACTORY-SIM-BRIEF.md(2026-11-28, 프로젝트 AI의 잠정 요약). 공개 URL은 not found. 현재 엔진 소스, 전체 계측 로그, 판별 배포 비중, 계약의 승인 수치 및 실제 보류판 실행 결과는 이번 작업에서 확인되지 않았다. 기존 보고서와 내부 자료가 제시한 구조를 가정할 뿐 실제 공장 효과를 입증하지 않는다.
- 방법: 일반 웹 검색, 공식 표준 소개·공개 전문, 벤더 기술 문서, 업계 엔지니어링 글, 규제기관 공개 시험 기록 조사. Deep Research 미사용. 일부 원문 접근 제한은 마지막에 적었다.

## 0. 결론: 통계적 채택과 운영 중단은 서로 다른 계약이다

현장에서 얻을 가장 중요한 추가 사항은 세 가지다.

1. **판정 계약을 배포 제어기로 구현한다.** 비용 우월성·서비스 비열등성·절대 서비스 하한·신규 차단 작지 0건·데이터 신뢰성·보류판을 필수 조건으로 지정하고, 운영 중에는 별도의 감시/중단 조건과 복구 절차를 둔다. Eppo의 NI 검정 및 결정 설정, Argo Rollouts의 성공/실패/미결정 상태, LaunchDarkly의 회귀 감지와 롤백이 구현의 참조 사례다. https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/ ; https://docs.geteppo.com/administration/recommended-decisions/ ; https://argo-rollouts.readthedocs.io/en/latest/features/analysis/ ; https://launchdarkly.com/docs/home/releases/managing-guarded-rollouts
2. **허용폭 세 종류를 분리한다.** (i) 비교 정책의 평균 성능 허용 손실(NI margin), (ii) 기준도 후보도 지켜야 할 절대 서비스 목표(SLO), (iii) 절대 금지 위반/신규 차단의 허용 건수 0. 여기에 계측 오류에 관한 품질 허용범위(QTL)를 별도로 추가한다. Google SRE의 오류 예산과 ICH E6(R3)의 critical-to-quality 위험 통제가 서로 다른 역할의 실제 사례다. https://sre.google/workbook/error-budget-policy/ ; https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106_ErrorCorrections_2025_1024.pdf
3. **시뮬레이션의 사용 적합성 검증은 정책의 우월성 판정에 선행한다.** NASA-STD-7009B는 의도된 사용, 사용의 중요도, 검증·타당화·불확실성·민감도에 대한 승인 기준의 기록을 요구한다. 예쁜 p-value가 장부 결함, 미래 정보 누출, 모델의 적용 범위 밖 사용을 구제하지 못한다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

[제안] 실무 판정의 산출물은 단순 ACCEPT 표식이 아니라 **적용 가능한 판/고장/부하 범위 + 계약 버전 + 근거 원장 + 롤백 대상 + 만료/재검증 조건**이다. 비용이 낮아도 중요 작지를 하나 새로 차단한 정책은 승인하지 않는다. 안전 관측이 0건이라 해도 위험확률 0을 입증했다고 쓰지 않는다. 고객 서비스 목표나 정책 성능 경계를 통과하지 못한 경우와 데이터 자체가 무효인 경우는 서로 다른 작업함으로 보낸다.

## 1. (a) 결정의 운영 정의 및 정보 경계

### 1.1 실무의 서로 다른 세 시점

[현장 사례] Microsoft ExP는 실험 중 데이터 품질, 전체 목표(OEC), 기능/진단, 가드레일 지표를 구분하며 출시 이후에도 재현 및 결과 공유를 권한다. Bing의 사례에서는 예상 밖의 큰 지표 움직임을 새로운 사용자 표본으로 재실험한 후 판단했다. 출처: Microsoft Research, Patterns of Trustworthy Experimentation, During-Experiment Stage (2021) 및 Post-Experiment Stage (2021-12-24), 기업 엔지니어링 가이드. https://www.microsoft.com/en-us/research/?p=720145 ; https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/

| 시점 | 결정 | 알고 있는 정보 | 허용되지 않는 정보/행위 |
|---|---|---|---|
| 설계/개발 | 어떤 레버와 후보를 시험할지 | 개발판, 과거 기준판, 물리 및 비용 모델, 사전 관측 | 봉인판의 결과를 탐색에 재사용 |
| 실행 중 | 배차, 작업 시작, 유지보수, 폴백 | 현재 시각까지 공개된 주문·센서·재고·트럭·승인 상태, 사전 설정/예측 | 미래 외생 난수의 실제 값, 고장 주입 정답, 시뮬레이터의 숨은 수명 |
| 판정/승인 | 어느 정책 버전을 어느 범위에서 채택할지 | 봉인한 계약, 완결되고 감사된 확인 로그, 불확실성, 예외·위반 목록 | 관측 결과에 맞춘 margin, 분모, 대상 판, 시드, 계약 방향의 변경 |
| 제한 배포/운영 | 노출 확대, 중단, 폴백 | 관측 가능한 실시간 지표, 안전 이벤트, 실제 시행된 정책 버전 | 미래 정상화를 가정한 위반 무시, 미수집 신호를 0으로 해석 |

이 표는 [제안]이며 Microsoft의 실험 단계와 Argo/LaunchDarkly의 배포 수명주기에서 착안했다. https://argo-rollouts.readthedocs.io/en/latest/features/analysis/ ; https://launchdarkly.com/docs/home/releases/managing-guarded-rollouts

온라인에서 정책은 다음 함수로 제한한다.

$$a_t=\pi_v(I_t),\qquad I_t=\{x:\operatorname{available\_at}(x)\le t,\ x\in\mathcal A_v\}.$$

\(t\): tick(내부 물류판은 30초/tick), \(a_t\): 결정, \(\pi_v\): 후보 버전 v, \(\mathcal A_v\): 사전 승인된 필드 허용집합, \(I_t\): 해당 순간 실제로 사용 가능한 정보. 예측 결과는 입력의 가용 시점과 모델 버전을 기록하고 실제 미래 trace와 분리한다. 평가자는 완료 이후 정답 로그를 볼 수 있으나 후보가 이를 입력으로 받으면 INVALID이다. [제안, 출처는 운영 설계의 참조] https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/ ; NASA-STD-7009B §4.2.1, https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

### 1.2 배포 모집단: 판의 개수가 아니라 적용 범위와 노출량

[제안] 계약에는 다음 네 종류의 인구/노출을 분리해서 등록한다.

| 목적 | 모집단/표본 | 분모 | 사용 |
|---|---|---|---|
| 배포 평균 효과 | 목표 분포 \(P_*\): 판×부하×운전상태×고장 유형×기간 | 독립 세계의 노출, 또는 명시된 주문/시간 가중 분모 | 비용/서비스 개선의 통계적 주장 |
| 중요 층 보호 | 조립 핵심 품목, 심각한 고장군, 고부하 등 사전 선언 층 | 해당 층의 독립 실행 | 층별 비열등성·절대 하한 |
| 스트레스/경계 시험 | 극단 재고, 드문 원인, 거의 만차, 복구 직전 등 의도적 생성 | 테스트 케이스 및 위반 목록 | 안전 결함 탐지; 모집단 확률로 환산 금지 |
| 제한 배포 | 실제 또는 현실과 연결된 대상 판/공장/기간의 승인된 노출 | 관측 대상 작지, 가동 시간, 독립 현장 블록 | SLO 감시 및 롤백 |

외생 주문과 고장을 생성하기 전에 목표 가중치 \(W_h=P_*(H=h)\)를 정한다. 실제 운영 빈도가 없다면 업무 책임자가 명시한 가상 분포에 대해서만 결과를 주장한다. 가중치의 근거, 측정 기간, 갱신 조건을 등록한다. 판 균등 추정, 주문당 추정, 고장당 추정은 목적이 다르다. 5개 판을 다 시험했다는 사실이 전 세계 자동차 공장 모집단을 대표하는 것은 아니다. TAKT 실제 \(W_h\): not found.

[현장 사례] DoorDash의 지역×시간 단위 실험에서는 배달 건별 무작위화가 네트워크 상호작용을 무시할 수 있으므로 무작위화 단위에 맞춰 집계한다. 주문량이 다른 단위의 효과를 단순평균하는 결과와 배달 건 가중 결과가 다를 수 있음을 실무진이 명시했다. 이 차이가 TAKT에서 판당/주문당 성능을 구별해야 할 직접적인 산업 근거다. Carla Sneider, Yixin Tang (2019), DoorDash Engineering, https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/ ; DoorDash Engineering (2018), https://careersatdoordash.com/blog/switchback-tests-and-randomized-experimentation-under-network-effects-at-doordash/

### 1.3 독립 단위와 재사용 기준판을 원장 수준에서 관리

[제안] 기본 독립 단위는 외생 입력을 함께 공유한 기준/후보 한 세계 짝이다. 전체 판이 서로 다른 외생 스트림으로 생성되고 상태/캐시를 공유하지 않는다는 조건에서 서로 다른 세계를 독립으로 취급한다. 같은 세계에서 여러 트럭·주문·고장·틱을 관측하거나 같은 스냅샷에서 여러 후보를 평가하면 독립 짝이 늘지 않는다. 같은 외생 충격을 여러 판에서 재사용하면 상위 충격 블록을 군집으로 저장한다.

기준판 재사용은 계산 절약으로 허용하되 기준 실행을 신규 독립 자료로 복사하지 않는다.

- world_block_id: 독립 외생 세계/상위 공통 충격의 ID.
- baseline_run_id: 봉인한 기준의 실행 ID. 여러 후보가 같은 기준을 참조할 수 있다.
- scenario_id, fault_stratum, seed, trace_hash, start_state_hash, horizon, ledger_version: 일치 검사 대상.
- candidate_hash, action_log_hash, cohort_hash, metric_version, validity_reason: 정책 및 평가 추적성.
- comparison_family_id, selection_split, holdout_access_log: 여러 후보 탐색/확인 결과의 구분.

공유 기준의 간단한 수학적 결과:

$$D_{ki}=Y_{ki}-Y_{0i},\qquad \mathrm{Cov}(D_{ki},D_{\ell i})=\mathrm{Cov}(Y_{ki},Y_{\ell i})-\mathrm{Cov}(Y_{ki},Y_{0i})-\mathrm{Cov}(Y_{\ell i},Y_{0i})+\mathrm{Var}(Y_{0i}).$$

\(k,\ell\): 후보 번호, \(i\): 독립 세계, \(Y\): 비용 또는 서비스 측정값. 공분산 단위는 \(Y\)의 단위 제곱이다. 이것은 공분산의 대수적 전개이며, 공유 기준만으로 항상 특정 부호의 상관을 단정할 수 없다. 따라서 후보 수만큼 n을 늘리거나 서로 독립인 p-value로 다루지 않는다. 후보를 선택한 뒤 새로운 확인 세계에서 단일 후보로 판정하는 것이 구현상 단순하다. 이 원장 설계는 DoorDash의 군집 단위 사례, Microsoft의 결과 보관 및 재실험 관행을 TAKT에 적용한 것이다. https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/ ; https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/ . 공유 기준을 쓰는 자동차 inbound 기업의 실제 원시 실험 로그: not found.

## 2. (b) 산업 표준 및 가이드: 무엇을 강제하고 무엇을 정하지 않는가

### 2.1 표준의 역할과 적용 한계

| 발행기관/문서·연도 | 확인된 범위 및 실무 역할 | TAKT에 가져올 항목 | 직접 규정하지 않는 항목 |
|---|---|---|---|
| NASA, NASA-STD-7009B, Standard for Models and Simulations (2024-03-05), §4.1.1.1–.5, §4.3.8 | 의도된 사용·중요도·기술 지표·V&V/불확실성/민감도 기준 기록, 결과 전달 시 미충족 및 가정 위반 등의 경고 | 모델 신뢰성 승인과 정책 효과 승인 분리 | 자동차 물류 OTIF 허용폭, 공통 시드 n | 
| NASA, NASA-HDBK-7009B (2026-02-03) | 위 표준의 구현을 지원하는 지침 | 활동별 증거 수집·검토 방법 선택 | 특정 통계 검정이나 범용 판정 수치 |
| ISO 31000:2018, Risk management — Guidelines | 위험 식별·평가·처리·감시·소통의 일반 지침(인증용 아님) | 위험 소유자·허용수준·재검토·잔여 위험 등록 | 0건이 곧 무위험이라는 규칙 |
| ISO 2859-1:2026, ed.3, Sampling procedures for inspection by attributes | AQL에 기반한 속성검사 로트별 샘플링 및 합격/불합격 전환 체계 | 표본 규모·합격 수에 따른 위험 이해 | 소프트웨어 정책의 평균 비용/NI 기준; p=0 보증 |
| ISO 26262-4:2018, Road vehicles — Functional safety — Part 4 | 도로 차량의 안전 관련 E/E 시스템 개발, 안전 요구사항, 통합 시험 및 안전 타당화 범위 | 운영상 안전 요구사항을 정상 성능과 구별한다는 개념 | 일반 물류 배차 정책을 ISO 26262 적합하다고 인증 |
| SEMI E10 및 E79 계열, SEMI 공식 해설 | 장비 상태의 공통 분류, 신뢰성·가용성·정비성·활용률 지표와 장비 생산성 연계 | AMS의 운전상태 기반 분모, 공급업체와 통일된 지표 사전 | 모든 공정에 같은 비열등성 margin |
| ICH E6(R3), Guideline for Good Clinical Practice, Step 4 final 2025-01-06, 2025-10-24 오류 수정, §3.10–3.11 | 위험 비례 품질 관리, critical-to-quality 요소, 필요한 경우 사전 품질 허용범위, 일탈 평가와 보고, 감사 | 계측/무결성 기준과 품질 일탈 관리, 승인 책임 분리 | 제조 시뮬레이터의 임상 규제 적합성 |

표의 직접 출처(각 행 순서):
- NASA-STD-7009B 전문: https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; 공식 상태: https://standards.nasa.gov/standard/NASA/NASA-STD-7009
- NASA-HDBK-7009B 공식 문서 소개: https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009
- ISO 31000:2018: https://www.iso.org/standard/31000
- ISO 2859-1:2026: https://www.iso.org/standard/2859-1
- ISO 26262-4:2018: https://www.iso.org/standard/68386.html
- SEMI 공식 해설: https://www.semi.org/en/Standards/CTR_031244
- ICH E6(R3): https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106_ErrorCorrections_2025_1024.pdf ; FDA 2025-09 최종 지침 상태: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e6r3-good-clinical-practice-gcp

[표준/지침의 한계] ISO 2859-1의 공식 카탈로그는 2026-01 발행 3판과 1999판 대체를 명시한다. ISO 26262-4는 안전 관련 E/E에 관한 것이지 일반적인 명목 성능을 다루는 문서가 아니다. 해당 ISO 및 SEMI 표준의 구매 전문을 이번 조사에서 열람하지 않았으므로 특정 세부 조항이나 숫자를 추정해서 인용하지 않는다. VDA QMC Automotive SPICE의 공식 발행 페이지도 확인했으나 본 문제의 비용/NI/신규 차단 계약을 규정하는 해당 표준의 조항은 not found. https://vda-qmc.de/en/automotive-spice/automotive-spice-veroeffentlichungen/ . VDI, ASTM, SAE, IEC의 이 문제를 직접 규정하는 공개 원문 또는 검증된 공통 수치: not found. 표준 명칭의 수를 늘리는 것보다 적용 근거가 확인된 문서만 채택한다.

### 2.2 NASA식 두 개의 승인: 엔진 신뢰성과 정책 선택

[표준/지침] NASA-STD-7009B §4.1.1.5 [M&S 43]은 검증, 타당화, 불확실성, 민감도 및 평가 수준 기준의 기록을 요구한다. §4.1.1.1 [M&S 40]은 의도된 사용을 기록하도록 한다. §4.3.8 [M&S 32]는 미충족 기준·가정 위반·한계 위반·실행 경고를 의사결정자에게 전달하도록 한다. 여기서 NASA 프로그램에 적용되는 shall을 TAKT의 법적 요구사항으로 오해하지 않는다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

[제안] 이 구조를 다음과 같이 이전한다.

- **M&S-VALID**: 엔진이 동일 외생 trace를 재현하고 장부/단위/분모/물리 제약이 유효하며, 의도한 사용 범위에 대한 검증 수준이 충분한가?
- **POLICY-PASS**: 유효한 모델 안에서 비용 절감과 모든 필수 서비스 및 안전 조건을 충족하는가?
- **DEPLOY-READY**: 모델과 정책에 대한 제한사항을 현장 운영자가 승인했고, 감시/롤백/복구 경로와 현장 검증 계획이 있는가?

M&S-VALID가 false면 정책 비교 자체가 INVALID이다. 물류 장부의 종료 미완료 지각 비용처럼 결과가 모델 정의에 민감하면 양 팔에 동일한 장부를 적용해 재검증한다. 검증된 모델 내부 우월성은 실제 공장에 대한 우월성의 충분조건이 아니다. 실제 공장 검증에 필요한 운영 로그/허용오차: not found.

### 2.3 ICH GCP에서 가져올 품질 허용범위(QTL)와 일탈 처리

[표준/지침] ICH E6(R3) §3.10.1은 시험 안전과 신뢰성에 중요한 위험을 식별하고 발생가능성·검출가능성·영향을 평가하며, 필요한 경우 사전 허용범위를 설정하고 그 범위를 벗어난 경우 체계적 문제와 조치 필요성을 조사하도록 한다. §3.10.1.6은 중요 품질 문제 및 시정 조치 보고, §3.11.2는 감사의 독립성 개념을 다룬다. ICH 2025, 공식 전문 pp.27–29. https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106_ErrorCorrections_2025_1024.pdf

이 QTL은 후보의 성능 허용폭과 다르다. 예를 들어 계측 실패로 작지의 상태가 확인되지 않은 2건은 후보 서비스의 실제 실패인지 알 수 없다. 이를 0으로 대체하면 안전 검사가 통과하기 쉽다. 반대로 실제 관측된 신규 차단은 계측 오류가 아니라 정책 위반일 수 있다.

| 제안 품질 변수 | 정의/분모 | 예시 허용범위 | 이탈 시 |
|---|---|---|---|
| 짝 매칭률 \(q_p\) | 양 팔의 세계/trace/초기상태/코호트 일치 짝 수 / 계획된 짝 수 | 1.0 | INVALID, 원인 수정 |
| 안전 상태 관측률 \(q_s\) | 양 팔 모두 blocked 상태 및 ID를 검증할 수 있는 기회 수 / 사전 고정 기회 수 | 1.0 | 관측 불충분, INVALID |
| 비용 대사 오차 \(e_c\) | 전체 비용과 항목별 원장 합의 절대차(비용 단위/실행) | 구현 단위의 정확한 대사, 부동소수점이면 사전 정의 오차 | INVALID |
| 미래 정보 누출 \(n_l\) | 허용되지 않은 입력 접근 이벤트 수 | 0건 | INVALID 및 보류판 오염 조사 |
| 정책 폴백 | 사전 정의 폴백 또는 행동 거부 건수 / 계획된 의사결정 기회 수 | 별도 서비스 지표 | 실패 실행을 제거하지 말고 원래 배정 정책의 효과에 포함 |

수치는 프로젝트 [제안], 표준이 지정한 숫자가 아니다. 정확한 계측 스키마와 허용할 부동소수점 오차는 not found. 실제로 수집되지 않은 안전 상태의 양을 승인권자 재량으로 0으로 바꿀 수 없게 한다.

## 3. (b) 벤더와 온라인 실험 운영 사례

### 3.1 Eppo: 비열등성 통과를 보는 방법

[현장 사례] Eppo, Running Non-inferiority Tests (온라인 문서, 발행연도 not found)는 더 큰 값이 좋은 지표에서 허용 손실을 \(-c\)로 놓고 신뢰구간 하한이 그 경계를 넘는지 확인하는 방법을 설명한다. 기본 양측 95% CI의 하한은 단측 alpha 0.025 검정과 대응하고, 단측 alpha 0.05를 사용하려면 양측 90% CI에 대응하도록 설정한다. 문서 예시에서는 매출 영향 구간 하한 -4.40%를 -5% 허용폭과 비교하면 통과하지만 -3%와 비교하면 불충분하다. 이는 제품 문서의 설명용 예이지 고객 실측 또는 일반 매출 기준이 아니다. https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/

[현장 사례] Eppo는 관리자 결정 기본값, 일반/NI 시험 설정과 출시/연장/논의/미출시 상태를 제공한다. 고정 표본 방식에서는 결과를 본 후 단순 연장하는 결정을 이해관계자 논의로 바꾸는 동작도 문서화한다. 또한 지표를 개체 단위와 집계 정의로 관리하고, 여러 실험에 공통 지표를 포함할 수 있다. https://docs.geteppo.com/administration/recommended-decisions/ ; https://docs.geteppo.com/data-management/metrics/

중요한 차이: 벤더의 경고 상태 표시(하한이 허용폭을 침범함)와 강한 악화 증거(상한마저 허용폭 밖임)는 다르다. CI가 NI 경계를 가로지르면 NI 입증이 안 되었을 뿐 악화 확정은 아니다. TAKT의 통과/보류/거부 상태는 이 차이를 표시해야 한다.

### 3.2 Microsoft Bing: 성능의 가중 합과 엄격한 guardrail은 같지 않다

[현장 사례] Microsoft Research, Patterns of Trustworthy Experimentation: Post-Experiment Stage (2021-12-24)는 OEC가 좋아지고 페이지 응답 시간이 악화될 수 있는 충돌에서 지표 간 사전 합의된 가중치를 활용하는 Bing의 접근을 소개한다. 조직 공통의 가중치 합의가 출시 결정을 빠르게 할 수 있으나 표준화된 하나의 교환 방식은 없다고 설명한다. https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/

[현장 사례] Katja Kevic, Brendan Murphy, Laurie Williams, Jennifer Beckmann (2017), Characterizing Experimentation in Continuous Deployment: A Case Study on Bing, IEEE/ACM ICSE-SEIP. 2014년 이후 21,220개 실험 분석, 평균 전체 과정 42일, 개별 반복 실험 1~2주, 최종 전체 사용자 출시 33.4%를 보고했다. 이는 한 성숙한 온라인 서비스의 관측치이고 TAKT의 검정력·소요 기간·승인율 기준으로 이전할 수 없다. https://www.microsoft.com/en-us/research/publication/characterizing-experimentation-in-continuous-deployment-a-case-study-on-bing/

[논쟁/선택] 가중합 \(\mathcal U=\sum_j w_j z_j\)는 교환 가능한 경제 목표의 우선순위를 정하는 선택이다. \(z_j\)는 단위 정규화한 성능(또는 비용), \(w_j\)는 사전 승인 가중치. 그러나 신규 차단 1건을 더 큰 비용 절감으로 보상할 수 있는 식이다. 이를 안전 판정으로 그대로 쓰지 않는다. TAKT에서는 가중합을 안전 제약을 만족한 후보들 사이의 탐색·순위화에만 선택적으로 사용한다. safety veto는 계약의 바깥에서 독립적으로 적용한다. 실제 승인된 가중치: not found. 근거 및 차이: Microsoft 위 가이드; ISO 31000 https://www.iso.org/standard/31000

### 3.3 LaunchDarkly: 배포 중 regression threshold는 승인 NI margin과 다르다

[현장 사례] Diane Lu (2025-05-07), Defining regression thresholds for guarded rollouts, LaunchDarkly 기술 블로그. 오류율이 작을수록 좋고 기준 오류율이 5%일 때 회귀 임계값을 상대 10%로 두면 임계 오류율은 5.5%이다. 기본 회귀 임계값 0%라는 설명도 있다. https://launchdarkly.com/blog/defining-regression-thresholds-for-guarded-rollout/

$$r_{\rm harm}=\frac{e_1-e_0}{e_0},\qquad e_1>(1+\tau)e_0\ \text{if}\ r_{\rm harm}>\tau.$$

\(e_a\): 해당 팔에서 오류를 한 번 이상 경험한 적격 대상 수/해당 팔 적격 대상 수(비율), \(e_0>0\), \(\tau\): 사전 상대 손실 허용값. 위 식은 임계값의 정의이며 실제 경보는 벤더가 사용하는 순차 검정의 증거를 요구한다. 기준 오류율 0에서는 비율이 정의되지 않는다. 기준에서 관측 0이 흔한 신규 차단 및 법규 위반에는 이러한 상대 백분율을 적용하지 않는다.

[현장 사례] LaunchDarkly는 회귀 감지 시 자동 롤백 설정, 표본비 불일치 또는 종료 시 표본 부족에 대한 자동 롤백을 설명한다. 관리 문서에는 경보를 사람이 무시하거나 감시를 중단할 수 있는 동작도 있다. https://launchdarkly.com/docs/home/releases/managing-guarded-rollouts . 해당 기능의 제공 범위는 일부 플랜이며 기업 계약 조건에 의존한다. https://launchdarkly.com/docs/home/releases/errors

[확립/제안] 악화가 양수인 지표의 신뢰구간 \([L,U]\)와 허용폭 \(m\)에 대해 고정시점의 예로:

| 조건 | 비열등성 승인 | 악화 경보 |
|---|---|---|
| \(U<m\) | 통과 | 같은 임계값에서는 경보 없음 |
| \(L>m\) | 통과 아님, 허용폭 초과 증거 | 악화 경보 |
| \(L\le m\le U\) | 입증 불충분 | 악화 확정도 아님 |

경보 부재 \(\neg(L>m)\)는 승인 \(U<m\)과 동치가 아니다. 동등 경계의 처리 규칙은 보수적으로 사전 선언한다. 반복 관측 경보의 구간은 별도의 순차법으로 보정되어야 한다. 특정 벤더의 신뢰수준/순차 계산법을 TAKT에 그대로 이식할 근거: not found. 근거: Eppo NI 문서 https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/ ; LaunchDarkly 임계값 문서 https://launchdarkly.com/blog/defining-regression-thresholds-for-guarded-rollout/

### 3.4 DoorDash: 네트워크 의존성을 실제 데이터에서 검증한 사례

[현장 사례] Carla Sneider, Yixin Tang (2019), Experiment Rigor for Switchback Experiment Analysis, DoorDash Engineering은 몇 주간의 실제 배송 자료를 지역×시간 블록으로 재배정하고 A/A와 알려진 효과를 주입한 A/B를 모의하여 네 방법을 비교했다. 개별 배송 t 검정의 false-positive rate가 0.62, 다층모형(MLM)의 false-positive rate가 0.03이고 power가 0.93이었다고 보고한다. 기업의 자체 실험 자료·정상분포 효과 주입 조건에 대한 수치로서 다른 군집 구조에 일반화할 수 없다. https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/

[현장 사례] 2018년 DoorDash 글은 실제 배차 계열의 switchback을 대략 도시 단위 및 30분 창에서 운영한 배경을 설명한다. 이는 지역·시간에 따른 간섭과 통계적 정밀도를 고려한 특정 선택이다. https://careersatdoordash.com/blog/switchback-tests-and-randomized-experimentation-under-network-effects-at-doordash/ . 물류판의 재고·공급 부족이 여러 시간 지속되는 경우 30분=60틱을 복사하는 것은 부적절할 수 있다. TAKT의 전환 후 이월효과 길이와 적합한 창: not found.

[확립] 단순 예로 크기 \(m_b\)가 동일한 군집 내 결과의 등분산 \(\sigma^2\) 및 상관 \(\rho\)가 일정하고 군집 간 독립일 때, 표본평균의 분산은 독립 개체 가정 대비 \(DE=1+(m_b-1)\rho\)배이다. \(m_b\): 군집 내 관측 개수, \(\rho\): 군집 내 상관계수(무차원), \(DE\): 설계 효과. 대수적 유도는 군집 내 \(m_b\)개 분산 항과 \(m_b(m_b-1)\)개 공분산 항을 합산하는 것이다. 불균등 크기·시계열·비율 지표에는 이 단순 수식을 적용하지 않는다. DoorDash 사례의 분산/ICC 설명: https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/

[제안] TAKT에서는 네트워크 전체를 두 번 재생할 수 있기 때문에, 처음부터 짝지은 독립 세계를 기본 단위로 사용한다. 실제 연결 배포에서 통제·처치가 같은 재고/트럭/설비를 공유한다면 세계 단위 실험으로 주장한 효과를 개별 차량 랜덤화에 그대로 옮기지 않는다. 현장 전환 실험은 별도의 간섭 및 잔류효과 설계가 필요하다.

## 4. (b) 정책 판정 계약의 수학 및 운영 상태

### 4.1 주 지표, 비열등성, 절대 하한의 산식

[제안] 기존 연구의 완결 장부 정의는 재사용하되 이 보고서에서는 구현 인터페이스를 명시한다. 동일 외생 주문 코호트와 동일 평가기간에서 \(C_{ahi}\)는 팔 \(a=0\) 기준, \(a=1\) 후보, 층 \(h\), 독립 세계 \(i\)의 총비용(비용 단위/실행)이다. 미완료 작지 지각 누적, 정지, 트럭, 재고를 공통 버전으로 대사한다. \(Y\)는 같은 세계의 평가변수이다.

비용 목표를 기대 비용의 상대 절감 \(r\ge0\)으로 정한 경우:

$$D^C_{hi}=C_{1hi}-(1-r)C_{0hi},\quad \Delta_C=\sum_h W_h E[D^C_{hi}\mid h].$$

\(r\)는 무차원, \(E_*C_0>0\)을 가정한다. \(r=0\)은 단순 우월성. 단측 상한 \(U_C<0\)을 요구하면 최소 절감률 조건을 만족한다는 통계적 증거가 된다. 이 대비는 개별 실행의 상대 변화율 평균과 다르다.

정시율은 사전 고정한 해당 기간 납기 작지 집합 \(J_{hi}\), 크기 \(N_{hi}\)로 계산한다.

$$O_{ahi}=\frac{K_{ahi}}{N_{hi}},\qquad K_{ahi}=\sum_{j\in J_{hi}} 1[c_{aj}\le d_j].$$

\(K\): 정시 완료 건, \(N\): 적격 작지 건수, \(c_{aj}\): 완료 tick(미완료는 무한대), \(d_j\): due tick. \(O\)는 비율이며 \(100O\)는 %, 두 비율의 차이에 100을 곱하면 pp. \(N=0\)이면 정의 불능이며 100%로 대체하지 않는다. 취소·미완료·폴백 등의 처리 원칙은 계약에 고정한다. 내부에서 OTIF라 부르는 작지 정시 완료율은 고객별 실물 수량 충족까지 확인하는 지표와 혼동하지 않는다.

$$D^O_{hi}=O_{0hi}-O_{1hi},\quad \Delta_O=\sum_h W_h E[D^O_{hi}\mid h].$$

서비스 NI는 \(H_0:\Delta_O\ge m_O\)에 대해 \(U_O<m_O\). \(m_O>0\)는 허용 손실(비율)이다. 절대 서비스 하한 \(s_O\)는 별개로 \(L_{O_1}\ge s_O\)를 요구한다. \(L\)은 단측 하한이다. 실제 운영 SLO의 관측창 결과와 오프라인 기대 정시율의 하한은 서로 다른 판정 대상으로 등록한다.

[예시] 기준 90%, 후보 89%이면 악화 1pp, 기준 대비 상대 악화 \(1/90=1.11\%\). 기준 자체가 SLO 미달이라면 NI가 통과해도 절대 하한은 실패할 수 있다. 이 값은 산술 예시이지 현장 기준이 아니다. 비열등성의 실제 제품 정의: https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/ ; 상대 임계값 예: https://launchdarkly.com/blog/defining-regression-thresholds-for-guarded-rollout/ ; SLO/오류 예산: https://sre.google/workbook/implementing-slos/

### 4.2 분모, 추정 및 불확실성의 실제 구현

[확립/제안] 독립 층 내부의 짝 차이에 대해 \(\bar D_h=\sum_i D_{hi}/n_h\), \(s_h^2=\sum_i(D_{hi}-\bar D_h)^2/(n_h-1)\)로 두면, 독립 층과 사전 고정된 가중치에서 다음은 분산 추정식이다.

$$\hat\Delta=\sum_h W_h\bar D_h,\quad SE=\sqrt{\sum_h W_h^2s_h^2/n_h}.$$

\(n_h\): 독립 세계 짝 수, \(s_h\): 짝 차이의 표준편차(지표 단위), \(SE\): 효과 추정의 표준오차(동일 단위). 균질 단일 층의 독립 정규 짝 차이에는 Student t 구간 \(U=\bar D+t_{1-\alpha,n-1}s/\sqrt n\)를 쓸 수 있다. 여러 층의 t 근사는 자유도 및 포함률을 검증하고, 공유 세계나 강한 왜도/희귀 사건은 검증된 블록 재표집 또는 별도 모형을 써야 한다. 동일 기준판을 후보마다 복제한 행 수를 n으로 사용하지 않는다. 층의 추정법 선택과 수식은 기존 보고서에 더 자세히 설명되어 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q122/webgpt.md . 현장 군집 및 분모 의존성 근거: https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/ .

주문량 가중 정시율이 의사결정에 더 적합하면:

$$O_a^{\rm order}=\frac{\sum_h W_h E[K_{ahi}\mid h]}{\sum_h W_h E[N_{hi}\mid h]}.$$

공통 코호트의 \(N\)에 대해 \(E_*[K_0-K_1-m_ON]<0\)인지를 검정하면 이 비율 차이의 NI 경계를 직접 다룰 수 있다. 분모가 정책에 의해 바뀌는 경우에는 이 등식의 조건이 성립하지 않으므로 대상 코호트를 다시 고정하거나 별도 estimand를 선언한다. 비용/서비스 모두 비교의 단위 및 분모가 일치하는지 품질 관문에서 먼저 검사한다.

[제안] 과대표집 예: 정상층이 목표 90%, 희귀층 10%일 때 표본을 각각 20짝 수집했다고 50:50 평균을 전체 배포 효과로 기록하지 않는다. 비용 차이가 -5 및 +1이라면 배포 가중 평균은 -4.4 비용/실행, 표본 균등 평균은 -2이다. 이는 가상 예이다. 희귀층의 손실을 배포 평균으로 덮을 수 없도록 중요 층 NI/절대 하한을 별도로 둔다.

### 4.3 신규 차단 무관용: 순변화가 아닌 작지 식별자

[제안] blocked는 단순히 아직 끝나지 않거나 대기 중이라는 뜻과 구분하여 사전 정의한다. 예를 들어 정책의 결정 때문에 정상적으로 처리 가능한 작지가 계약상 정한 기한/종료까지 실행 불가능 상태가 된 경우를 검사하되, 정확한 blocked 상태 전이와 관측 창은 프로젝트 책임자의 확인이 필요하다. 현재 엔진의 승인된 정의: not found.

$$B_{ahi}=\{j\in J_{hi}: \operatorname{blocked}_{a}(j)=1\},\quad V_{hi}=|B_{1hi}\setminus B_{0hi}|.$$

\(B\): 사전 고정 적격 ID 집합 중 blocked로 판정된 작지의 집합, \(V\): 후보에서 새로 차단된 서로 다른 작지 수(건/짝). \(J\)는 안전 목적에 맞게 release/due 및 관측 시점을 고정한다. OTIF 코호트와 달라야 하면 별도 safety_cohort를 선언한다. 기준에서 차단된 작지를 구제한 수 \(R_{hi}=|B_{0hi}\setminus B_{1hi}|\)와 신규 차단 \(V\)를 둘 다 저장하며 \(R\)로 \(V\)를 상쇄하지 않는다.

$$\mathrm{PASS}_{\rm veto}\iff \sum_{h,i}V_{hi}=0\ \land\ \sum_{h,i}L^{\rm prohibited}_{hi}=0.$$

\(L^{\rm prohibited}\): 계약에서 정한 법규·물리·품질의 절대 금지 위반 발생 건수(건/실행). 신규 위반뿐 아니라 후보의 절대 금지행위 자체를 금지해야 할 항목은 기준에도 발생했다는 이유로 면제하지 않는다. 비교 차단 ID는 원인 조사 대상으로 보관하고, 동일 세계의 반사실 비교는 실제 운영에서 동시에 관측 불가능하다는 점을 명시한다. 현장에서는 차단의 절대 관측·안전 불변식·비교 실험을 별도로 운용한다.

예: \(B_0=\{A,B,C\}\), \(B_1=\{D\}\). 순차단은 2건 감소했지만 \(V=1\)이므로 거부. 비용을 50% 절감해도 결과는 같다. 이 규칙은 프로젝트 제안이며 자동차 제조사의 동일 ID 무관용 표준 수치: not found. 위험 구분의 근거: https://www.iso.org/standard/31000 ; https://www.iso.org/standard/68386.html ; 운영 실패 우선 원칙의 사례: https://argo-rollouts.readthedocs.io/en/latest/features/analysis/

### 4.4 품질 표본검사 관점의 0건: 어떤 위험을 남기는가

[확립] NIST/SEMATECH e-Handbook of Statistical Methods, §6.2.3.2, Choosing a Sampling Plan with a given OC Curve (온라인 핸드북, 페이지 발행연도 not found)는 로트가 표본보다 충분히 크고 독립 이항 근사가 가능한 경우 합격확률을 다음처럼 계산한다. https://itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm

$$P_{\rm accept}(p;n,c)=\sum_{d=0}^{c}\binom nd p^d(1-p)^{n-d}.$$

\(p\): 독립 표본 단위의 결함 발생확률, \(n\): 검사 단위 수, \(c\): 허용 결함 수, \(d\): 관측 결함 수. 합격확률은 무차원이다. NIST의 설명 예는 \((n,c)=(52,3)\)이며 결함률 1–12%에 대한 OC를 계산한다. 이 로트 사례는 자동차 정책의 안전 요구값이 아니다.

무관용 \(c=0\)을 위 식에 대입하면:

$$P_{\rm accept}(p;n,0)=(1-p)^n,\qquad p_U=1-\alpha^{1/n}\quad (d=0).$$

후자는 0건 관측에 대한 단측 exact 이항 상한이다. \(n\): 독립적이고 같은 배포 분포에서 뽑은 세계 수로, 사건 지표는 \(1[V_i>0\ \lor\ L^{\rm prohibited}_i>0]\)이다. \(\alpha\): 상한의 단측 오류 수준. 행·틱·작지 수가 아니라 실험 설계가 독립임을 뒷받침하는 단위여야 한다.

| n (독립 세계) | 실제 세계 위험이 1%일 때 0건으로 통과할 확률 | 0건 관측 시 단측 95% 위험 상한 |
|---:|---:|---:|
| 15 | 86.01% | 18.10% |
| 30 | 73.97% | 9.50% |
| 100 | 36.60% | 2.95% |
| 299 | 4.95% | 0.997% |

표는 NIST 식에서 직접 계산한 예시이며 제품 데이터가 아니다. 위험 허용값 \(p_{\max}=1\%\)와 \(\alpha=.05\)를 사전 정한 가상 경우에는 \(n\ge\lceil\log(\alpha)/\log(1-p_{\max})\rceil=299\)가 필요하다. \(\alpha=.025\)라면 368이다. \(p_{\max}\)를 0으로 지정하면 유한한 무결함 표본만으로 확률 0을 입증할 수 없다.

[제안] 이 때문에 0건 veto는 필수 관측 규칙이고, 필요한 안전 위험 상한은 별도 입증 조건이다. 독립 세계 기준의 위험 목표는 소유자가 승인한다. 희귀층 과대표집에서는 각 층 \(h\)에 \(\alpha_h\)를 미리 배분하여 0건 상한 \(u_h=1-\alpha_h^{1/n_h}\)를 구한다. \(\sum_h\alpha_h\le\alpha\)이면 합집합 부등식으로 동시 상한을 보수적으로 확보하고, 고정 \(W_h\)에 대해 \(p_*\le\sum_hW_hu_h\)를 주장할 수 있다. 개별 중요 층의 상한은 따로 보고한다. 스트레스판에서 한 건 발생하면 모집단 위험을 추정할 수 없더라도 veto 실패이다. 해당 층에 노출이 전혀 없으면 상한을 0으로 쓸 수 없다. 실제 \(p_{\max}\), \(\alpha_h\), 독립 세계 확보 가능량은 not found.

[논쟁/선택] ISO 2859-1의 AQL 표본검사와 신규 차단 무관용은 서로 다른 목적이다. AQL 기반 로트 합격은 일정한 소비자/생산자 위험을 수반하는 샘플링 체계이며, 0건을 표본에서 관측했다는 사실은 무결함의 절대 보증이 아니다. 위험도가 큰 불변식은 실행 제약·검증된 안전 폴백과 결합해야 한다. https://www.iso.org/standard/2859-1 ; https://itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm

### 4.5 최종 결합 규칙 및 다중 후보

[제안] 한 후보에 대한 승인 계약을 다음과 같이 구성한다.

$$A=Q\land M\land C\land \bigwedge_{g\in G}N_g\land\bigwedge_{s\in S}F_s\land Z\land R\land H.$$

\(Q\): 계측/분모 품질, \(M\): 모델 사용 적합성, \(C\): 주 비용 경계 통과, \(N_g\): 각 필수 NI 지표 통과, \(F_s\): 절대 서비스 하한 또는 중요 층 조건, \(Z\): 모든 필수 시험에서 무관용 0건, \(R\): 요구된 위험 상한 및 노출 충분성, \(H\): 봉인 확인 집합의 완결. 각 항은 불리한 증거가 아니라 충분한 통과 증거가 필요하다. 하나라도 false 또는 확인되지 않으면 자동 ACCEPT하지 않는다. 근거: Eppo NI/decision 설정 https://docs.geteppo.com/administration/recommended-decisions/ ; Argo Rollouts 판정 상태 https://argo-rollouts.readthedocs.io/en/latest/features/analysis/ ; NASA 모델 수용 기준 https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf .

[확립] 사전에 한 후보를 고정하고 모든 필수 통계검정을 통과해야 승인하며 각각의 귀무 경계에서 오류수준이 alpha 이하이면, 적어도 하나의 귀무가 참일 때 잘못 승인할 확률은 그 참인 검정이 잘못 통과할 확률보다 클 수 없다. 이는 기존 보고서의 교집합-합집합 검정 논리를 재사용한 것이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q122/webgpt.md . 반면 여러 후보 중 하나를 합격시키거나 지표 중 유리한 것만 선택하거나 보류판을 반복 엿보는 것은 다른 오류 관리 문제이다. 공유 기준은 상관을 만든다. 실무에서는 탐색과 독립 확인을 분리하거나 사전 지정한 후보 가족의 보정을 적용한다. 동시에 여러 지표의 구간을 개별 주장으로 공개하는 경우 동시 구간의 범위도 명시한다. 모든 지표가 동시에 통과할 확률(검정력)은 개별 검정력만으로 보장되지 않는다. 표본 계획은 전체 계약 기준으로 모의 검증한다.

| 상태 | 의미 | 조치 |
|---|---|---|
| INVALID | 데이터/모델/평가 프로토콜이 결함 또는 확인 불능 | 계측/엔진 원인 조사; 결과를 성능 근거에서 제외하되 기록 보존 |
| REJECT | 검증된 신규 차단·절대 금지 위반, 또는 사전 정의한 유해 증거 | 후보 승인 금지, 원인 분석 |
| INCONCLUSIVE | 비용/NI/절대 하한/노출량 중 하나라도 입증 부족 | 배포 보류; 고정 표본이면 새 승인된 시험으로 |
| ACCEPT_IN_SIM | 정해진 시뮬레이터 사용 범위와 고정 계약에서 전 관문 통과 | 별도 운영 배포 준비 |
| DEPLOYED_LIMITED | 제한 승인 및 감시 하의 운영 | 경보 시 노출 확대 금지 |
| ROLLED_BACK | 운영 중 사전 중단 조건 또는 안전 위반 확인 | 복구 정책 실행 및 사건 기록 |

INVALID와 REJECT가 함께 발생하면 둘 다 원인 코드로 저장하고 노출은 즉시 중단한다. 오류가 있다고 안전 사건을 삭제하지 않는다. 이 상태명은 TAKT 제안으로, Argo/Eppo 제품 상태명과 일치할 필요는 없다.

## 5. (c) 공개된 수치 및 전이 조건

실무 수치 중 무엇이 실제 관측이고 무엇이 설명 예인지 분리했다. 아래 수치들은 각각 단위와 대상이 다르며 통합 범위로 해석하지 않는다.

| 자료/저자·연도·발표처 | 공개 수치/판정 | 적용 조건·TAKT에 이전할 수 있는 부분 |
|---|---|---|
| Eppo, Running Non-inferiority Tests, 제품문서(연도 not found) | 예시 매출 NI 허용 손실 5% 또는 3%, CI 하한 -4.40%; 단측 alpha .025와 양측 95% CI 대응 | 방향·구간·경계 비교만 이전. 매출 상대 5%를 OTIF 5pp로 복사 금지. https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/ |
| Diane Lu, LaunchDarkly, 2025 기술 블로그 | 예시 기준 오류 5%, 상대 회귀 임계값 10%이면 5.5%; 기본 0% 상대 임계값 설명 | 순차 회귀 경보의 상대 정의만 이전. 기준 0건 및 NI 승인에는 다른 규칙. https://launchdarkly.com/blog/defining-regression-thresholds-for-guarded-rollout/ |
| Steven Thurgood, Google SRE Workbook, 2018, Appendix B | 예시 99.9% SLO → 0.1% 오류예산, 4주 100만 요청 → 1,000건; 4주 초과 시 주요 예외 이외 출시 중단; 단일 사건 20% 초과 시 사후검토 | 절대 서비스 한계/기간·권한·중단 규칙만 이전. 요청당 오류와 제조 작지/법규 위험은 다름. https://sre.google/workbook/error-budget-policy/ |
| Sneider & Tang, DoorDash Engineering, 2019 | 자체 모의 검정에서 배송별 FPR 0.62, MLM FPR 0.03, power 0.93; 2018 기술 글에서 통상 30분 switchback | 실제 자료의 의존성 검증 절차를 이전. 관측 수치·시간 창은 해당 시장 및 분석 가정에 한정. https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/ ; https://careersatdoordash.com/blog/switchback-tests-and-randomized-experimentation-under-network-effects-at-doordash/ |
| Kevic et al., ICSE-SEIP 2017, Bing 현장 연구 | 21,220개 실험, 전체 평균 42일, 반복 단위 1–2주, 최종 전체 출시 33.4% | 검토/반복 비용과 출시율을 추적하는 관행. 시뮬레이션의 최적 n이나 기간은 아님. https://www.microsoft.com/en-us/research/publication/characterizing-experimentation-in-continuous-deployment-a-case-study-on-bing/ |
| FDA CDRH, IN.PACT SFA Extended follow-up PAS, 최종 보고 2018-06-15 접수 | 사전 안전 NI margin 10 percentage points에 해당하는 비율 차이, 24개월 유효성 우월성; 상세 §5.1 | 안전성과 유효성을 별개 endpoint로 사전 규정하는 실제 사례. 환자 endpoint의 허용폭을 물류에 이전하지 않음. https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma_pas.cfm?c_id=3172&t_id=536524 |
| NIST/SEMATECH e-Handbook §6.2.3.2 | OC 예시 n=52, c=3, p=1–12% | 허용 건수와 샘플 규모가 합격 위험을 결정하는 식. 로트검사 기준을 정책 인증으로 간주 금지. https://itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm |
| Argo Rollouts, 분석 문서, 온라인(연도 not found) | 예시 canary 20%/5분, 성공률 ≥0.90과 실패율 조건 <0.50 사이의 미결정, dry-run | 상태 기계와 모니터링·중단 구조만 이전. 해당 수치는 문서 예제로 실제 운영 기준이 아님. https://argo-rollouts.readthedocs.io/en/latest/features/analysis/ |
| ISO 2859-1:2026 / SEMI / NASA | 이 문맥에 적용할 OTIF 허용폭, 비용 개선 최소치, 희귀 차단 허용 위험률에 대한 공통 수치 not found | 사업/안전 책임자 승인 및 실험 계획 필요. https://www.iso.org/standard/2859-1 ; https://www.semi.org/en/Standards/CTR_031244 ; https://standards.nasa.gov/node/263 |

### 5.1 규제기관이 공개한 실제 복합 평가 사례: IN.PACT SFA

[현장 사례] FDA의 Post-Approval Studies Database의 IN.PACT SFA Extended f/u 기록은 의료기기의 비교 시험에서 안전성과 유효성을 분리해 제시한다. FDA 기록의 최종 보고 접수일은 2018-06-15이다. ClinicalTrials.gov 등록 NCT01175850에는 실제 등록 인원 331명, 두 단계의 무작위 비교 시험이 기술된다. https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma_pas.cfm?c_id=3172&t_id=536524 ; https://clinicaltrials.gov/study/NCT01175850

| FDA 공개 결과 | 후보 DCB | 기준 PTA | 판정 |
|---|---:|---:|---|
| 주 유효성(24개월 primary patency) | 108/156, 69.2% | 48/95, 50.5% | 차이 +18.7pp, 95% CI [6.3,31.1]pp, 우월성 p=.005 |
| 주 안전성(정해진 30일 사망 및 24개월 절단/재혈관화 사건이 없는 복합 endpoint) | 173/198, 87.4% | 74/106, 69.8% | 차이 +17.6pp, FDA 기록의 95% CI 하한 8.5pp(NI), NI p<.001 |
| 안전 NI 경계 | — | — | 사전 정의 10% margin; 비율 차이 방향에서 -10pp에 해당. |

출처: FDA CDRH 위 PAS 기록의 Final Safety Findings, Final Effect Findings, Study Strengths & Weaknesses. FDA는 안전성과 유효성 목표를 충족했다고 기록하는 동시에 선별된 시험 모집단의 일반화 한계를 명시한다. 이 표의 분모는 각 endpoint별 공개 분석 분모이며 최초 등록 인원과 다르다. 여기서 보고된 NI 하한 8.5pp와 별도 우월성 양측 CI 하한 7.7pp를 혼동하지 않는다. 개별 환자 시간-사건 데이터와 결측 처리 상세를 이 공개 요약에서 재구성할 수는 없다: not found.

[제안] 이 사례의 중요한 교훈은 **주 지표 우월성 + 별개의 안전 NI + endpoint별 실제 분모 + 일반화 제한의 기록**이다. 모든 안전 위험을 NI로 허용한다는 근거가 아니다. TAKT에서 금지 법규 위반/신규 차단에 대해서는 별도의 무관용 규칙이 필요하다.

### 5.2 우리 계약의 숫자를 승인받는 방법

[제안] 아래는 현장 책임자가 margin을 정할 때 사용하는 계산 틀이며 수치를 권위 있는 표준으로 위장하지 않는다.

1. 요구 최소 절감률 \(r\): 기준 대비 평균 운영 비용 절감액이 도입/유지 비용 및 전환 위험을 정당화하는지 평가한다. 일회성 도입비 \(F\)(비용 단위), 평가 기간에 기대되는 독립 회계 기간 수 \(M\), 기간당 요구 추가 순이익 \(b\)라면 단순한 기간당 최소 절감액 후보는 \(F/M+b\)이다. 실제 할인율·부하 차이 및 잔존 비용은 별도 비용모형이 필요하다. 실제 \(F,M,b,r\): not found.
2. 정시율 허용폭 \(m_O\): 계획된 배포 코호트의 기준 실패/지연 허용 건수와 고객 SLA를 근거로 한다. 계획 적격 작지 \(N_*\), 최대 추가 지연 \(A_{\max}\)건이면 단순 비율 예시는 \(m_O=A_{\max}/N_*\). 단 이 식은 계획 규모가 고정이고 주문가중 목표인 경우이며 세계 평균과 혼용하지 않는다. 예: 1,000건당 추가 5건이면 0.5pp(가상). 실제 고객·조립 차질의 허용건수: not found.
3. 절대 하한 \(s_O\): 계약된 서비스 수준, 운영 기간, 코호트, 계산 지연/결측 처리의 합의가 필요하다. 기준도 못 지키는 하한이 있는 경우 단순 비용 절감으로 규칙을 완화하지 않는다. 실제 SLA: not found.
4. 금지 위반 허용건수: 요구사항대로 0(계약 제안). 신규 blocked 정의, 심각도, ID 일치, 감시, 행동 금지 및 복구를 안전·물류 책임자가 승인한다.
5. 잔여 세계 위험 \(p_{\max}\): 0건 관측 외에 확률 상한을 요구할 것인지와 허용 수치를 위험 소유자가 정한다. 실제 기준 not found.

이 설계는 Eppo의 사전 허용폭, Google SRE의 서비스목표 합의, ISO 31000의 위험 처리 원칙과 ICH E6(R3)의 사전 품질범위를 연결한다. https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/ ; https://sre.google/workbook/implementing-slos/ ; https://www.iso.org/standard/31000 ; https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106_ErrorCorrections_2025_1024.pdf

## 6. 배포 중 감시: 오류 예산과 안전 veto를 구별

### 6.1 SRE 오류 예산을 서비스에만 적용

[현장 사례] Steven Thurgood (2018), Example Error Budget Policy, Google SRE Workbook, O'Reilly, Appendix B는 SLO를 지키는 동안 일반 출시를 진행하고 이전 4주 예산을 초과하면 정해진 예외 외의 변경을 중단하는 예시를 제공한다. https://sre.google/workbook/error-budget-policy/

$$b=1-s,\qquad B=N b,\qquad \operatorname{burn}=\frac{E/N}{1-s}\ (N>0,\ s<1).$$

\(s\): 목표 서비스 성공률, \(b\): 허용 실패 비율, \(N\): 지정 창의 적격 기회 수, \(E\): 실패 수, \(B\): 허용 실패 건수(실제 정수 처리 사전 규정), burn: 실패율이 예산 실패율의 몇 배인지. 예: \(s=.999,N=10^6\)이면 \(B=1000\); 오류 1,200건이면 burn=1.2(산술 예). 이 식은 위험 허용 확률의 신뢰구간이 아니라 관측 서비스 소진을 나타낸다.

TAKT는 서비스에 대해 허용폭 NI와 SLO를 동시에 갖되 SLO에 의해 절대 실패율을 관리한다. 예산이 남아 있어도 신규 차단이나 법규 위반의 허용건수는 늘지 않는다. \(s=1\)인 금지 위반에는 burn의 분모가 0이므로 이 지표를 적용하지 않는다. [제안] 비용과 서비스는 운영 창, 중요 작지는 사건 기반 즉시 중단으로 별도 처리한다.

### 6.2 Argo Rollouts 방식으로 판정 계약을 실행 가능한 정책으로

[현장 사례] Argo Rollouts, AnalysisTemplate/AnalysisRun 문서는 성공/실패 조건, Inconclusive, Dry-Run, 여러 분석 측정 및 롤백을 기술한다. 특히 실패 한도를 위반하면 성공 조건을 만족해도 실패가 우선하고, dry-run은 결과를 기록하지만 출시 결정을 막지 않는다. NaN을 성공 조건으로 허용할 수 있는 예시와 조기 종료 시 동작상의 주의도 문서화되어 있다. https://argo-rollouts.readthedocs.io/en/latest/features/analysis/ ; https://argoproj.github.io/argo-rollouts/FAQ/

[제안] 이 아이디어를 차용한 계약 구조(Argo의 원본 스키마가 아니라 TAKT 자체 사양 예시):

~~~yaml
contract_id: Q122-PRACTICE-v0-draft
approval: proposed_not_approved
purpose: dispatch_policy_acceptance_in_sim
baseline:
  active_policy_hash: REQUIRED
  sealed_run_registry: REQUIRED
candidate:
  policy_hash: REQUIRED
  selector_frozen_before_holdout: true
population:
  stratum_weights: REQUIRED_APPROVED
  independent_unit: world_block
  allocation: stratified_paired
  stress_cases_not_population_estimates: true
  heldout_scenarios_and_trace_hashes: REQUIRED_SEALED
quality:
  pair_match_rate: 1.0
  safety_observation_rate: 1.0
  forbidden_future_input_count: 0
  ledger_version: REQUIRED
  ledger_reconciliation_tolerance: REQUIRED
  invalid_if_missing_or_nan: true
primary:
  metric: total_cost_complete_ledger
  direction: lower
  minimum_relative_saving: 0.02   # example, not approved
  alpha_one_sided: 0.025          # example
  estimator: paired_population_contrast
guardrails:
  - metric: order_on_time_rate
    margin_loss_pp: 1.0           # example
    absolute_floor_pct: 95.0      # example
    scope: population_and_named_critical_strata
hard_veto:
  new_blocked_order_ids: 0
  prohibited_event_count: 0
  matching: immutable_exogenous_order_id
  applies_to: all_evaluated_worlds_and_stress_cases
risk_evidence:
  pmax_per_independent_world: 0.01 # example, not approved
  upper_bound_method: exact_binomial_or_valid_stratified
  adequate_exposure_required: true
monitoring:
  diagnostic_only_metrics: [dock_wait_time, empty_return_ticks]
  safety_event: stop_and_fallback
  missing_critical_telemetry: stop_and_invalidate
  relative_regression_alert: sequential_rule_required
  slo_window_and_budget: REQUIRED_APPROVED
  rollback_policy: REQUIRED_VERIFIED
decision:
  all_required_gates: true
  states: [INVALID, REJECT, INCONCLUSIVE, ACCEPT_IN_SIM]
  deploy_requires_separate_approval: true
~~~

Argo 자체의 기능을 그대로 호출한다고 가정하지 않는다. 그 구현에서는 조기 종료나 NaN 처리의 성공 허용 등 설정이 존재하므로 TAKT의 필수 guardrail에는 fail-closed 처리를 명시적으로 구현·검증한다. 일반 진단 지표만 dry-run에 넣는다. 물류 물리상 이미 배송을 시작한 트럭, 예약된 도크, 가동 중 배치의 부작용을 이전 정책 전환만으로 원상복구할 수 없으므로 안전한 인계와 잔존 상태의 처리도 정의한다. 자동 롤백의 실제 TAKT 구현 및 실세계 검증: not found. 출처: https://argo-rollouts.readthedocs.io/en/latest/features/analysis/ ; https://launchdarkly.com/docs/home/releases/managing-guarded-rollouts

### 6.3 승인·권한과 변경관리

[제안] 역할은 실험 설계자, 모델/계측 검토자, 현장 서비스 소유자, 안전·규제 책임자, 승인자, 운영 복구 책임자로 구분한다. 1인 개발 체제에서도 역할별 체크 및 승인 기록은 별도 남긴다. 승인 수치 변경은 새 contract_version과 새 확인 집합을 요구한다. 결과가 불리하다는 이유로 보류판을 개발판으로 이름만 변경하고 같은 데이터로 확인하지 않는다. 발견된 결함은 영향을 받은 과거 결과를 표시하고 현재 기준으로 재판정한다. 근거: ICH의 품질 위험·독립 감사 https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106_ErrorCorrections_2025_1024.pdf ; NASA 기록/기술 검토 https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; Google의 승인·재검토 예시 https://sre.google/workbook/error-budget-policy/

## 7. (d) 공개 자료·벤치마크·오픈소스 및 접근 조건

| 자료 | 공개 범위 | 이용 조건/라이선스 | 우리 시험에 쓸 부분과 한계 |
|---|---|---|---|
| FDA IN.PACT SFA PAS | 공개 규제기관의 NI 및 우월성 요약, 분모·CI·한계 | 웹 열람 가능; 환자별 데이터/개별 재배포 조건 not found | endpoint 별 원장·판정 보고 양식. 원자료 없는 CI 독립 재현은 불가. https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma_pas.cfm?c_id=3172&t_id=536524 |
| ClinicalTrials.gov, NCT01175850 및 API/다운로드 | 공개 시험 등록/요약 기록, 검색·CSV/JSON 등 다운로드 | 무료 접근, 출처·처리일·변경사항 표시, 제3자 권리 등 이용조건 준수. https://clinicaltrials.gov/terms-conditions | 계획된 비교/모집단/endpoint 및 결과 데이터 사전 구조. 참가자별 실험자료 제공과 동일하지 않음. https://clinicaltrials.gov/study/NCT01175850 ; https://clinicaltrials.gov/data-api/how-download-study-records |
| Argo Rollouts | 공개 Kubernetes progressive delivery controller, CRD, 예제와 코드 | Apache-2.0 (공개 Go 모듈 및 GitHub); 버전 고정 및 라이선스 확인. https://pkg.go.dev/github.com/argoproj/argo-rollouts ; https://github.com/argoproj/argo-rollouts | 상태 기계, dry-run, 실패 우선, 수동 판단, 분석 결과 저장. 통계 추정 엔진 자체가 아님. https://github.com/argoproj/argo-rollouts/blob/master/docs/features/analysis.md |
| NIST/SEMATECH e-Handbook | OC 산식, 수치 예제 및 도표 공개 | 열람 가능; 별도의 재사용 조건 이번 조사 not found | 0건 합격확률 및 위험 상한 단위 테스트. 로트 예제이지 배포 세계 데이터 아님. https://itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm |
| Google SRE Workbook, 2018 Appendix B | 서비스 오류예산·승인·중단 정책의 공개 예 | 원문 페이지 CC BY-NC-ND 4.0 명시. 그대로 수정/상업 이용 시 별도 권리 검토 | 개념 참조, 우리 계약은 독자 작성. 실제 고객별 오류 데이터 not found. https://sre.google/workbook/error-budget-policy/ |
| NASA-STD-7009B, NASA-HDBK-7009B | NASA 공식 사이트에서 공개 열람 | NASA 페이지는 public internet access 표시; 개별 자료 재사용 권리 별도 확인 | M&S 사용 적합성과 정책 성과의 증거 요구 분리. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |
| Eppo·LaunchDarkly | 제품 문서 공개 | 상용 서비스/플랜에 따름, 동일 통계 엔진 OSS 및 일반적 고객별 원자료 not found | NI 화면, 경보, 설정·승인 흐름의 참조. https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/ ; https://launchdarkly.com/docs/home/releases/errors |
| DoorDash·Bing | 공개 현장 사례 및 분석 결과 | 실험의 주문/사용자별 원시 로그와 이용 라이선스 not found | 네트워크 독립 단위와 A/A·효과 주입 검증, 운영 비용의 참조. https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/ ; https://www.microsoft.com/en-us/research/publication/characterizing-experimentation-in-continuous-deployment-a-case-study-on-bing/ |
| ISO/SEMI 표준 | 공식 소개 공개, 전문은 별도 구입/권한 필요 | ISO 2859-1:2026 카탈로그에 CHF 227 표시(열람 당시); 계약/세부 라이선스 별도 확인 | 표준 용어 및 적용 범위 확인. 표준 전문 없는 세부 수치 인용 금지. https://www.iso.org/standard/2859-1 ; https://www.semi.org/en/Standards/CTR_031244 |

동일 자동차 공급망 정책에 대해 기준-후보 짝, 과대표집된 고장 분포, 신규 차단 ID, 비용, NI margin, 보류판을 모두 제공하는 공개 벤치마크와 재사용 라이선스: not found. 공개 임상 자료를 물류 성능의 실측으로 대체하지 않는다.

## 8. (e) TAKT 재현 시험: 기준판·봉인판·반증 기준

### 8.1 목표와 설계

[내부] 프로젝트 브리프에는 Leipzig 물류판이 24,780틱, 틱 30초, 빈 복귀 제거 비교 15짝이라는 잠정값이 있다. AMS의 고장 해결 평가는 여러 원인과 시드에 걸친다. 공개 URL 및 원자료: not found. [제안] 지금 활성화된 정책을 baseline으로 봉인하고, 예를 들어 빈 복귀 제거/새 배차 후보의 정확한 hash를 사전 고정한다. 비용 비교의 평가기간과 장부 버전을 양 팔에 동일하게 적용한다. AMS에도 같은 계약 스키마를 적용하되 서비스 지표·노출의 정의는 별도 확정한다.

| 세트 | 제안 설계(실제 실행 아님) | 목적 | 결과의 사용 |
|---|---|---|---|
| D: 개발 | EU-LEIPZIG, 독립 외생 시드와 층별 고장/부하 | 후보 탐색, 효과/분산 추정, 검정력 계획 | 채택 증거로 재사용 금지 |
| C: 내부 확인 | 동일 배포 범위의 미사용 독립 세계, 미리 봉인 | 비용/NI/절대 하한/무관용 검정 | 사전 선언 계약의 확인 |
| H: 범위 확인 | 예를 들어 후보 설계에서 제외한 Mikawa 판 또는 미사용 고장 유형, 새 시드/trace | 일반화 실패 탐지 및 범위 주장 확인 | 해당 판이 목표 모집단에 있다면 사전 정의한 층 조건 적용; 아니라면 별도 적용 범위 |
| S: 안전 스트레스 | 레어 원인/재고경계/상류 단절/도크 포화, 각 사례에 기준·후보 | 신규 차단, 법규, 폴백의 경계 검증 | 평균 효과/위험분포와 혼합 금지; 한 건 veto |
| A/A: 품질 | 동일 기준 정책 양 팔 및 동일 trace, 후보와 독립 | 장부·ID·누출·캐시·이벤트 검증 | 실패 시 모델/실험 무효 |
| O: 제한 운영 | 적용 범위를 별도 승인한 후 shadow 또는 안전한 테스트 환경부터 | 운영 계측과 복구·경보 유효성 | 실제 적용 적합성, 통계 시뮬레이션과 별도 |

Mikawa를 예시로 지정했을 뿐 이 판이 실제로 미사용 상태인지 확인하지 못했다: not found. 이미 튜닝에 사용했다면 진정한 보류판이 아니므로 새 조건을 봉인한다. 여러 판에서 동일 상위 외생 충격을 쓰면 그 블록 전체를 D/C/H 중 하나에만 배정한다. 여러 후보를 선별한 기준판은 탐색 원장에만 쓰고 확인용 새 기준 실행을 한다. 계산 절약을 위해 확인 집합에서도 사전 지정된 가족 내 기준을 공유할 수 있지만 선택 및 다중성 계획을 별도 지정해야 한다.

실제 DoorDash는 기존 배송 자료로 A/A와 효과 주입 모의 검증을 수행했고, Microsoft는 재무작위화한 표본에서 재현한다는 원칙을 문서화했다. TAKT의 위 설계는 이러한 실무에 맞춘 제안이다. https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/ ; https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/

### 8.2 가상 수치 시험: 희귀 층이 평균에 가려지는 경우

[제안] 다음 고정 fixture는 실제 시뮬레이션 결과가 아닌 판정기 테스트이다. 정상층/희귀층의 배포 가중치 0.9/0.1, 표본 각 n=20, 기준 비용 100 비용/실행, 최소 절감률 r=.02, 기준 정시율 .960(적격 작지 1000건당 960건), NI 손실폭 .010, 절대 정시율 하한 .950을 가정한다. 각 세계의 짝 비용 차이 및 정시율 손실은 아래 값의 ± 변동을 교대로 갖게 만든다. 한 층에 대한 t 분위수 \(t_{.975,19}\approx2.093024\). 여러 층 합성의 상한 계산은 이 fixture에서만 보수적 예시로 동일 분위수를 사용하며 실제 층화 검정에서 이 방식의 보편적 오류율을 보증하지 않는다.

| 층/집합 | W | 비용차 평균 ± 교대변동 | 정시율 손실 평균 ± 교대변동 | 신규 차단 |
|---|---:|---|---|---:|
| C 정상 | .9 | -5 ±2 | .002 ±.004 | 0 |
| C 희귀 | .1 | +1 ±2 | .016 ±.004 | 0 |
| H 별도 판 | 해당 층 | -6 ±2 | .012 ±.004 | 0 |
| S 스트레스 | 모집단 가중 없음 | 예시: -20 | 예시: -.010 | 1 |

- C의 배포 비용 변화 평균 -4.4, 목표 대비 대비값 평균 -2.4. 예시 가중 SE 약 .416, 상한 약 -1.53 → 주 비용 목표 통과.
- C의 정시율 손실 배포 평균 .0034, 상한 약 .00514 → 모집단 NI 통과. 그러나 희귀층 평균 손실 .016, 상한 약 .01792 → 중요 층 NI 불통과. 희귀층 후보 절대 정시율 하한 약 .94208 → .950 SLO 하한 불통과.
- H의 비용은 통과하더라도 손실 상한 약 .01392 → NI 불통과.
- S에서 새 차단 작지 1건 확인 시 다른 비용 절감으로 상쇄 금지.
- C 40짝의 0건을 IID 동일 배포 위험으로 단순 계산하지 않는다. 층별 20짝 0건이며, 동시 오류 .025를 두 층에 .0125씩 배분한 경우 각 상한은 약 .197이다. 허용 세계 위험 .01(예시)을 입증하지 못한다. 모집단 가중이 알려져도 희귀 중요 층의 위험을 감추지 않는다.

수치는 아래 코드와 NIST 이항 OC 산식에서 계산한 가상 값이다. 근거: https://itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm ; Eppo NI 구간 해석 https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/ ; DoorDash 군집/단위 사례 https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/

### 8.3 재현 코드(표준 Python, 외부 의존 없음)

이 코드는 계약 수치·산식·판정 우선순위를 시험하기 위한 결정론적 고정 fixture이다. 실제 표본이나 독립성, 실제 시뮬레이션 실행 결과를 생성하지 않는다. t 분위수는 n=20, 단측 .025 고정용 상수이다. 실제 엔진에서는 승인된 통계 라이브러리의 자유도/방법, 실제 원장 검증 및 위험 표본을 연결해야 한다. 층별 무결성·표본 크기·값 범위를 확인하는 fixture이며 생산 환경용 완제품은 아니다.

~~~python
import math
from statistics import mean, stdev

N = 20
T19 = 2.0930240544  # t(.975, 19); fixed for this fixture only
R = .02
M = .01
SLO = .95
W = [.9, .1]
ALPHA_SAFETY = .025
P_MAX = .01

def fixture(center, amplitude):
    return [center + (-amplitude if i % 2 == 0 else amplitude)
            for i in range(N)]

def upper(x):
    assert len(x) == N and all(math.isfinite(v) for v in x)
    assert stdev(x) > 0
    return mean(x) + T19 * stdev(x) / math.sqrt(N)

def lower(x):
    return -upper([-v for v in x])

def weighted_upper(groups, weights=W):
    # Fixed arithmetic regression fixture, not a generic validated CI.
    assert len(groups) == len(weights)
    assert math.isclose(sum(weights), 1)
    assert all(w >= 0 for w in weights)
    assert all(len(g) == N and all(math.isfinite(x) for x in g)
               and stdev(g) > 0 for g in groups)
    est = sum(w * mean(g) for w, g in zip(weights, groups))
    se = math.sqrt(sum(w*w*stdev(g)**2/N
                       for w, g in zip(weights, groups)))
    return est + T19 * se

def zero_upper(n, alpha):
    assert n > 0 and 0 < alpha < 1
    return -math.expm1(math.log(alpha)/n)

def new_blocked(eligible, b0, b1):
    if not (b0 <= eligible and b1 <= eligible):
        raise ValueError("cohort mismatch")
    return b1-b0

def decision(quality, model, violations, cost_ok, ni_ok,
             floor_ok, risk_ok, holdout_ok, material_harm=False):
    # In the real orchestrator, preserve all reason codes concurrently.
    if not quality or not model:
        return "INVALID"
    if violations > 0 or material_harm:
        return "REJECT"
    if not all((cost_ok, ni_ok, floor_ok, risk_ok, holdout_ok)):
        return "INCONCLUSIVE"
    return "ACCEPT_IN_SIM"

cost_normal = fixture(-5, 2)
cost_rare = fixture(1, 2)
cost_h = fixture(-6, 2)
contrasts = [[d + R*100 for d in g] for g in [cost_normal,cost_rare]]
harm_normal = fixture(.002,.004)
harm_rare = fixture(.016,.004)
harm_h = fixture(.012,.004)

cost_u = weighted_upper(contrasts)
otif_u = weighted_upper([harm_normal,harm_rare])
rare_u = upper(harm_rare)
rare_floor = lower([.960-x for x in harm_rare])
holdout_u = upper(harm_h)
risk_u = sum(w*zero_upper(N,ALPHA_SAFETY/2) for w in W)

assert cost_u < 0
assert otif_u < M
assert rare_u > M and rare_floor < SLO
assert upper([d+R*100 for d in cost_h]) < 0
assert holdout_u > M
assert risk_u > P_MAX
assert new_blocked({"A","B","C","D"},{"A","B","C"},{"D"}) == {"D"}

assert decision(True,True,0,True,True,True,False,True) == "INCONCLUSIVE"
assert decision(True,True,1,True,True,True,True,True) == "REJECT"
assert decision(False,True,0,True,True,True,True,True) == "INVALID"
assert decision(True,True,0,True,True,True,True,False) == "INCONCLUSIVE"
# All booleans true is a mocked complete-proof state, NOT real evidence.
assert decision(True,True,0,True,True,True,True,True) == "ACCEPT_IN_SIM"

print("cost_u",cost_u,"otif_u",otif_u,"rare_u",rare_u)
print("rare_floor",rare_floor,"heldout_u",holdout_u,"risk_u",risk_u)
for n in (15,30,100,299):
    print(n, .99**n, zero_upper(n,.05))
~~~

실제 구현에는 안전 관측률과 계획 ID 집합을 확인한 뒤 계산한 건수, 안전 샘플의 독립성 증거가 필요하다. 위 decision의 risk_ok를 수동으로 true로 만드는 것은 실험 검증이 아니다. 단위 fixture에 대한 수치 및 논리 확인과 실제 engine run에 대한 검증은 다른 기록으로 저장한다.

### 8.4 반증 시험: 무엇이 나오면 방법을 폐기하거나 적용 범위를 줄이는가

| 시험 | 주입 또는 비교 | 기대 | 반증/실패의 의미 |
|---|---|---|---|
| P01 A/A 및 완전성 | 기준 정책 양 팔, trace·초기상태 동일, 장부 ID 대사 | 상태/장부 동일(결정론적 가정), 신규 차단 0 | 다르면 실험기 INVALID. 모델 적합성 재검토 |
| P02 비용과 NI 충돌 | 비용 감소, 정시율 악화 구간이 허용폭을 넘음 | 자동 채택 금지 | 비용 단독 통과 시 판정기 무효 |
| P03 경보와 NI의 차이 | CI가 허용폭을 가로지름 | 경보 없음일 수 있어도 승인 보류 | 경보 없음=PASS라면 실무 설계 무효 |
| P04 신규 작지 | 기존 3건 차단을 구제하고 다른 작지 1건 차단 | REJECT | 순감소를 근거로 통과하면 안전 veto 무효 |
| P05 희귀층 과대표집 | §8.2 가중 평균과 층별 악화 | 전체 통과 가능하나 중요 층 실패 | 배포비중 대신 표본비중 사용 또는 중요 층 은폐는 무효 |
| P06 공유 기준 복제 | 같은 world_block 1개를 K개 후보/1000개 주문 행으로 늘림 | 독립 세계 수 변하지 않음 | n 부풀리거나 SE가 인위적으로 축소되면 무효 |
| P07 계측 중단 | 후보의 blocked 상태/로그 일부 누락, NaN, 미래 trace 접근 주입 | INVALID/노출 중지 | 미수집을 0건으로 간주하면 계약 무효 |
| P08 봉인 확인 | 미사용 판/부하/고장 유형에서 동일 기준/후보 재실행 | 사전 선언 조건 통과 | 통과 못하면 주장한 배포 범위에 승인하지 않음; 원인 분석 |
| P09 위험량 | 독립 세계 수가 적은 0건 관측과 충분한 0건 fixture 비교 | 위험 상한 별도 표시 | 0건을 확률 0 또는 노출량 무관 PASS로 표시하면 무효 |
| P10 폴백·복구 | 정책 장애/강제 롤백 시 이미 진행 중인 배차, 배치 처리 | 안전한 인계·상태 및 사건 기록 | 롤백 명령 성공만으로 복구 성공으로 표시하면 무효 |
| P11 허용범위 재정의 | 데이터 확인 후 margin/대상층 변경 시도 | 기존 계약 결과 유지, 새 버전 필요 | 사후 조건 완화로 이전 승인 생성하면 무효 |
| P12 운영 감시 | 실제 서비스 예산 초과 또는 안전 사건 및 계측 단절 | 사전 중단 및 담당자 통지 | 승인 상태가 운영 중 안전 위반을 덮으면 무효 |

P01–P07, P09–P12는 판정기/계측/운영 제어의 반증 시험이다. P08은 후보와 특정 범위에 대한 효과 주장의 실패이며, 반드시 통계 방법의 오류를 뜻하지는 않는다. P01의 실행 비결정성 허용 시 별도의 확정된 재생 오차 검증이 필요하다. 실제 물류판의 반증 시험 실행 결과: not found.

### 8.5 실무 방식의 검정력 교정

[제안] DoorDash 방식과 유사하게 이미 검증된 개발 세계 요약 또는 합성 분포에 알려진 효과를 주입해 판정기의 false-accept/false-reject를 모의 점검한다. 시드 블록 단위의 상관을 유지하며 비용/NI 경계에 놓인 가상 귀무, 비용만 개선, 중요 층만 악화, 신규 차단, 잘못된 기준 재사용, 계측 결측 등을 독립 실험 단위에서 생성한다. 목표 배포 가중치와 과대표집 비율을 별도로 바꾼다. 후보 여러 개를 탐색하면 선택 과정까지 포함한다.

$$\hat P_{\rm false\ accept}=\frac{K_{\rm false\ accept}}{M_{\rm sim}},\quad
\hat P_{\rm accept\ good}=\frac{K_{\rm accept\ good}}{M_{\rm sim}}.$$

\(M_{\rm sim}\): 각각의 사전 선언 모의 상황에서 독립적인 전체 실험 횟수, \(K\): 해당 조건에서의 결정 횟수. 확률 추정치의 이항 구간도 함께 기록한다. 예시 모의 횟수 10,000 및 목표 alpha .025는 연구 설계 후보이지 산업 기준이 아니다. 고정 Monte Carlo 오차와 검정력을 고려해 횟수를 승인한다. 잘못된 채택률의 단측 하한이 계획 수준보다 높으면 판정기 방법을 반증하며, 사전 정의된 유용한 후보의 검정력이 부족하면 표본 계획을 변경하고 새 확인 자료를 확보한다. 근거: DoorDash 실험 사례 https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/ ; NIST 이항 확률 https://itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm . 이 모의 실험의 실제 수행 결과는 not found.

## 9. 지식베이스의 최소 증거 레코드와 화면에 표시할 것

[제안] NASA 기록 요구, Microsoft 실험 아카이브, Eppo의 공통 metric과 Argo 분석 템플릿을 참고하여 판정 계약을 독립 버전 객체로 만든다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/ ; https://docs.geteppo.com/data-management/metrics/ ; https://argo-rollouts.readthedocs.io/en/latest/features/analysis/

| 객체 | 필수 필드 예시 |
|---|---|
| Contract | version, purpose, responsible_approver, approval_time, population, scope, metric_role, margin, direction, confidence, alpha, risk_limit, validity criteria, stopping_rule |
| Metric | metric_id/version, numerator/denominator, unit, direction, cohort, missing rule, source ledger, expected_effect, interval method, absolute vs relative flag |
| World/Run | world_block_id, stratum, weight, split, exogenous_trace_hash, baseline_run_id, arm_hash, initial_hash, horizon, engine_hash, eligibility |
| GateResult | effect, interval, n_independent, n_observations, n_exposures, df, threshold, pass/pending, data_quality, safety_upper, failed_ids, evidence_hash |
| Rollout | approved_scope, release_stage, observed SLO window, regression_rule, fallback_policy_version, telemetry state, rollback_reason, postmortem |
| Decision | state, all_reason_codes, human approval, scope/expiry, open risks, heldout evidence, contract_version, parent/invalidated decision |

운영 화면에는 다음을 한 판정 카드에서 확인할 수 있도록 한다. 주 비용의 점추정·단측 상한·최소 절감 경계, 각 가드레일의 방향·허용폭·절대 하한·분모, 신규 차단 목록 및 실제 독립 세계 수·위험 상한, 과대표집과 배포 가중치, 보류판 결과, 데이터 품질 상태, 제한 배포 가능 범위를 표시한다. 경보 없음, 근거 불충분, 통과, 위반을 서로 다른 상태로 보인다. 계약의 수치 및 상태 전이는 사용자 승인 없이 사후 변경하지 않는다.

## 10. 학술 방법과 실무의 차이 및 조사 한계

| 쟁점 | 현장에서 확인한 것 | Q122에서 선택할 방법 |
|---|---|---|
| 여러 성능 목표 | Microsoft는 사전 합의 가중치 방식도 소개 | 위험/법규/신규 차단은 하드 veto. 비용·교환 가능한 지표만 사전 가치 판단. https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/ |
| NI 판정 | Eppo는 CI와 허용폭을 비교하도록 안내 | NI 입증과 단순 비유의성을 구분. https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/ |
| 연속 감시 | LaunchDarkly, Argo는 회귀 감지/중단/롤백을 구현 | 사전 승인 검정과 순차 중단 검정 분리. https://launchdarkly.com/blog/defining-regression-thresholds-for-guarded-rollout/ ; https://argo-rollouts.readthedocs.io/en/latest/features/analysis/ |
| 군집/공유 시스템 | DoorDash는 네트워크 단위 및 모의 분석의 오류율을 평가 | 독립 세계를 먼저 선언하고 필요시 군집 모형을 별도 검증. https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/ |
| 허용범위 | ICH는 중요한 품질 위험의 사전 범위·일탈 조사; SRE는 서비스 오류 예산 | QTL, NI margin, SLO, hard veto를 분리. https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106_ErrorCorrections_2025_1024.pdf ; https://sre.google/workbook/error-budget-policy/ |
| 0건의 의미 | NIST의 OC는 허용건수와 표본 수에 따른 합격 위험을 명시 | 0건 veto와 위험 상한을 모두 저장; 0위험 단정 금지. https://itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm |
| 모델 신뢰성 | NASA는 의도된 사용과 V&V/불확실성 기준을 기록 | 모델 검증 실패와 후보의 정책 검정 실패를 분리. https://standards.nasa.gov/node/263 |
| 규제 실제 사례 | FDA PAS의 유효성 우월성과 안전 NI 및 분모 공개 | 두 지표의 공동 성공 기준 및 일반화 한계를 기록; 수치 직접 이전 금지. https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma_pas.cfm?c_id=3172&t_id=536524 |

**확립(조건부)**: 독립 이항 표본의 OC 및 0건 상한; 가중 추정의 분산식의 전제; NI 구간과 악화 경보의 논리 차이; 단일 사전 선택 후보에서 모든 적법한 필수 검정을 동시에 통과하는 규칙의 오류 제어.  
**현장 관행**: Eppo의 NI 판단, Microsoft의 여러 종류 지표 및 재실험, DoorDash의 네트워크 블록 분석, Google의 오류예산, LaunchDarkly/Argo의 단계적 배포 중단, ICH의 QTL 및 NASA의 M&S 수용 기준. 위 각 절의 URL 참조.  
**논쟁/선택**: 실제 NI 허용폭과 비용 절감 목표, 절대 서비스 하한, 가중합이 허용되는 지표, 실제 중요 층, 검정력 및 노출량의 비용 균형, 자동 중단 후 사람의 승인 권한. 보편적 숫자는 없다.  
**not found**: 자동차 제조/반도체 전 공정 공통의 NI 폭과 신규 차단 세계 위험률; TAKT 배포 비중·정확한 blocked 정의·운영 SLA·실제 원시 로그·실제 엔진 검정 결과; 직접 비교 가능한 공개 정책 원자료; 현장 벤더의 내부 원시 실험 자료·통계 엔진 전체 구현 및 이용 조건; ISO/SEMI 구매 전문의 상세 수치.  

접근 한계: 기존 보고서는 GitHub에서 읽고 장절 및 URL 목록을 확인했다. NASA-STD-7009B는 공개 PDF 본문과 해당 조항의 페이지 이미지까지 확인했다. ICH E6(R3) 최종 전문 텍스트 §3.10.1을 확인했으나 페이지 이미지 요청은 캐시 오류로 실패했다. ISO, SEMI는 공식 공개 소개 범위만 검토했다. DoorDash 2019 글은 본문을 열어 검토했고, 2018 글은 검색 색인에 나타난 기술 설명을 사용했으나 직접 재열람이 캐시 오류였다. ClinicalTrials.gov 개별 페이지 및 조건 페이지의 직접 렌더링이 제한되어 공식 검색 색인과 FDA 직접 열람 기록을 함께 사용했다. 날짜가 명시되지 않은 벤더 온라인 문서는 임의 연도를 부여하지 않았다. 자료를 완전한 체계적 문헌고찰로 간주할 수 없고, 실제 TAKT 엔진과 Python fixture를 이번 조사에서 실행한 것은 아니다. 모든 새 margin, 가중치, 위험한계, 보류판 및 상태명은 명시된 가상 예시/설계 제안이다.

## 11. 최종 매핑: 이 관점에서 우리 사례가 어떻게 바뀌는가

| ID | 현장 관점에서 추가·변경할 계약 요소 | 근거 URL |
|---|---|---|
| P-R01 | 비용/필수 NI의 채택 증거와 배포 중 회귀 경보를 분리 | https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/ ; https://launchdarkly.com/blog/defining-regression-thresholds-for-guarded-rollout/ |
| P-R02 | 상대 NI 허용폭, 절대 서비스 목표/오류예산, 안전 무관용을 각각 기록 | https://sre.google/workbook/error-budget-policy/ ; https://www.iso.org/standard/31000 |
| P-R03 | 신규 차단 ID 집합차이 및 절대 금지 위반 0건 veto; 0건 위험 상한 별도 | https://itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm ; https://www.iso.org/standard/2859-1 ; https://argo-rollouts.readthedocs.io/en/latest/features/analysis/ (ID 차이는 프로젝트 제안) |
| P-R04 | 신뢰성·검증·타당화·의도된 사용 범위가 정책 검정보다 먼저 | https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf |
| P-R05 | 독립 세계/군집과 기준판 참조 ID, 배포/희귀층의 추정 분모를 구분 | https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/ |
| P-R06 | 중요 계측의 QTL, 결측·장부 오류·미래 정보 누출을 fail-closed 처리 | https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106_ErrorCorrections_2025_1024.pdf ; https://argo-rollouts.readthedocs.io/en/latest/features/analysis/ |
| P-R07 | 장비 상태와 RAM/생산성 분모 사전 정의 | https://www.semi.org/en/Standards/CTR_031244 |
| P-R08 | 유효성/안전 별도 endpoint·경계·분모·일반화 제한을 저장 | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma_pas.cfm?c_id=3172&t_id=536524 ; https://clinicaltrials.gov/study/NCT01175850 |
| P-R09 | 탐색과 보류판 재현 분리, A/A·알려진 효과 주입으로 판정기 오류 검증 | https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/ ; https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/ |
| P-R10 | 승인, 제한 노출, 미결정, 강제 중단/폴백의 실행 가능한 상태 기계 및 증거 원장 | https://docs.geteppo.com/administration/recommended-decisions/ ; https://github.com/argoproj/argo-rollouts ; https://sre.google/workbook/error-budget-policy/ |
| P-R11 | 위험 기준/사업 허용폭/모집단이 미확정이면 보류, 임상·온라인 사례 숫자 복사 금지 | https://www.iso.org/standard/31000 ; https://docs.geteppo.com/guides/advanced-experimentation/non-inferiority-tests/ ; https://standards.nasa.gov/node/263 |
