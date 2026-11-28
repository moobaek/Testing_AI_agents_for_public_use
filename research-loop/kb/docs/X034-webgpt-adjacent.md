---
id: X034-webgpt-adjacent
question_id: X034
domain: factory-sim
source: webgpt-adjacent
title: 재진입 팹의 공정 대기시간 제한
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #11 — 단순 생산량 최적화가 공정 사이 허용 대기시간 위반으로 수율을 떨어뜨리는 상황을 모델링해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X034 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X034 — 최대 공정 간 대기시간을 만료·투입 허가·품질 처분·강건 제어로 바라보기

조사 기준일: 2026-11-28. 조사 방식: 일반 채팅에서 공개 웹 검색, 출판사/저자/공식 기관 문서의 직접 열람 및 GitHub 플러그인으로 기존 보고서 확인. Deep Research 미사용. 이 글은 동일 질문에 대한 '이웃 분야 · 최근 동향' 편이며, 반도체 CQT의 기본 서베이를 다시 작성하지 않는다.

## 0. 핵심 결론 및 기존 보고서와의 차이

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X034/webgpt.md (master에서 확인한 blob add4d8ad5572ec39f5e6f8ef738cf66afa95975f)는 재진입 경로, 시간 링크, 보류, 재작업, Erlang-C 근사, SMT2020 CQT 연구 및 PySCFabSim 정적 코드 감사, 1–24시간 연구용 파라미터, FIFO 비교, 종료 코호트, AMS 통합과 판정 계약을 이미 다룬다. 이를 전제로 하고 이번에는 새로운 문헌과 타 분야의 해결 구조를 조사했다. 기존 출처와 중복되는 것은 요청받은 세 가지 공개 벤치마크의 확인과 최소 연결에 한정한다.

**권고:** TAKT의 CQT를 단일 긴급도 점수로 만들지 말고, ① 의약품처럼 근거가 있는 시간·환경·품질 규정과 처분 권한을 정의하고, ② 혈액제제처럼 잔여 수명과 폐기·미공급을 함께 계상하고, ③ 실시간 컴퓨팅처럼 투입 허가와 실제 스케줄링을 분리하며, ④ 철강·확산 공정의 제약계획처럼 실행 가능성이 있는 작은 후속 일정만 계획하고, ⑤ 통계적 예측구간과 분포 이동 진단으로 불확실성을 정량화한다. 이후 경제성과 처리량을 보류 제품 믹스에서 평가한다.

핵심 차이는 다음과 같다.

| 이웃 분야 | 우리 문제가 추가로 얻는 것 | 그대로 이식하면 안 되는 것 |
|---|---|---|
| 제약 GMP 및 식품 시간-온도 관리 | 승인된 제한의 근거, 기준 이벤트, 환경 이력, 검역/처분의 분리 | 약품·식품의 실제 시간 한계, 법적 의무를 반도체 사양으로 복사 |
| 혈소판 재고 최적화 | 잔여 수명별 상태, 오래된 재고 우선 소비와 투입량의 분리, 폐기와 미충족의 동시 목적 | 교환 가능한 제품의 oldest-first 우월성을 reentrant fab에 적용 |
| OS 실시간 스케줄링 | admission control과 EDF, 자원 수요 상계, 과부하 검출 | 선점 가능한 CPU의 마감 보장 정리를 배치·셋업·고장 팹에 적용 |
| 철강 연속주조/확산 공정 OR | 배치 호환성·최대 대기·후속 예약, LP/CP feasibility 검사와 후보 수리 | 정적·결정론 일정이 확률적 가동 중에도 반드시 실현된다고 가정 |
| 강건 MPC·통계 ML | 재계획, 불확실성 집합, 꼬리위험, calibration과 shift 대응 | 예측구간의 평균 보장 = 개별 로트 품질 승인이라는 오해 |
| 제약 강화학습·근사 DP | 오프라인 학습한 저비용 점수, 실제 가능한 레버만 선택 | 위반 비용을 낮추기 위해 사양/분모/처분을 바꾸는 보상 최적화 |

근거: FDA Q7A https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q7a-good-manufacturing-practice-guidance-active-pharmaceutical-ingredients ; Abouee-Mehrizi et al. (2022) https://doi.org/10.1111/poms.13795 ; Linux kernel https://docs.kernel.org/scheduler/sched-deadline.html ; Kim et al. (2026) https://doi.org/10.1016/j.ejor.2025.11.023 ; Micheli et al. (2022) https://doi.org/10.1109/CDC51059.2022.9992469 ; Huang & Ontañón (2022) https://doi.org/10.32473/flairs.v35i.130584 .

근거의 등급을 구분한다. **확립**은 수학적 정리의 명시된 가정 하의 성질, 또는 공식 규정/문서가 실제로 정한 내용이다. **관행/지침**은 적용 산업의 제도적 방식이며 반도체에 직접 적용되는 법규가 아니다. **조건부 실험**은 특정 연구의 데이터·목적·비교군에서 얻은 결과이다. **제안**은 TAKT에 이식할 설계로 아직 구현·검증된 사실이 아니다. **not found**는 이번 조사에서 요청된 종류의 자료를 확보하지 못했다는 의미이지 자료가 세계에 존재하지 않는다는 뜻이 아니다.

내부 조건(사용자 제공): 12구역 반도체 라인, 62 고정 시점/81 채점 가능 사건, 검출 59/65 → 설비 14/71(복수 허용 42/71) → 원인 8/71 → 레버 7/71 → 해결 0/81, what-if 약 79초/의사결정 예산 120초, 직접 유지보수 5/5, top1 실제 설비 16/92. 외부 공개 검증 URL: not found. 이 보고서는 AMS 기존 병목을 Q-time 추가만으로 해결할 수 있다고 가정하지 않는다. 반도체 라인의 시간 해상도는 초 단위 모델을 제안할 뿐 내부 실제 tick 길이·실험 지평을 임의 확정하지 않는다.

## 1. 의약품 및 식품: 최대 대기시간과 처분을 어떻게 검증하는가

### 1.1 의약품 GMP의 보류시간(hold time): 시간값을 결정하는 쪽과 운영하는 쪽의 분리

FDA가 발행한 ICH Q7A(2001년 8월 최종 가이드), §8.2는 제조 지시의 시간 제한을 준수하고, 일탈을 문서화·평가하며, 다음 공정을 기다리는 중간체를 적합한 조건에서 보관하도록 권고한다. §14.1–14.3은 기준 미충족 물질을 식별·격리하고 최종 처분을 기록하며, 확립된 공정의 반복(reprocessing)과 다른 절차에 의한 재작업(reworking)을 구별한다. 후자의 경우 부적합 사유 조사와 적합성 평가가 수반된다. 출처(공식 지침, §8.2, §14): https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q7a-good-manufacturing-practice-guidance-active-pharmaceutical-ingredients .

WHO TRS 992 Annex 4(2015), General guidance on hold-time studies는 보류시간을 결정할 때 각 제조 단계의 보관 조건과 품질 시험 결과를 함께 다루도록 안내한다. https://www.who.int/docs/default-source/medicines/norms-and-standards/guidelines/distribution/trs992-annex4.pdf (공식 지침 검색 전문에서 확인; 이번에는 PDF 별도 시각검증하지 않았으므로 아래 핵심은 ICH/FDA를 우선한다).

**최근 진전:** ICH Q1 Stability Testing of Drug Substances and Drug Products, 2025-04-11 Step 2 공개 협의 초안 §9.1–9.4는 중간체의 처리시간과 보류시간을 구분하고, 온도·습도·빛·운반, 누적 보류 평가를 검토하도록 한다. §9.2의 30일(고형 제제 전체 제조 과정) 및 24시간(비고형/무균 제제)의 예시는 장기 보류를 뒷받침하는 자료 제출 논의의 예이지 모든 제제에 공통인 허용시간이 아니다. §9.3에서 이화학적 안정성과 미생물 관리의 독립 한계가 있다면 더 짧은 한계를 사용하도록 제안한다. 이 문서는 2025년 초안이지 확정 의무라고 표현할 수 없다. 공식 원문 p.39–42: https://database.ich.org/sites/default/files/ICH_Q1EWG_Step2_Draft_Guideline_2025_0411.pdf . 최종 Step 4 채택 여부를 뒷받침할 별도 확인 자료: not found.

TAKT로 이식할 규칙(제안):

| 필드 | 내용 | 검증/권한 |
|---|---|---|
| specification_id/revision | 제품, 공정방문, 레시피, 기준 시작/종료 이벤트, 허용시간 | 품질 책임자 승인, 정책 레버와 분리 |
| validity_envelope | 온도·습도·분위기·보관 용기·이동 조건과 단위 | 실측 검증 자료, 적용 범위 |
| quality_endpoint | 다음 공정 적합성, 입자·막·CD 등 해당 사양, 시험 방법 | 구체적인 공정별 독립 시험 필요 |
| cumulative_history | 활성 링크별 elapsed, 실제 환경 노출 이력, 시도 계보 | 재작업 때에도 이전 이력 보존 |
| disposition_policy | quarantine, retest, approved reprocess/rework, scrap, 승인 특채 | 적합한 권한과 원인 증거, 용량 소비 |
| evidence_status | approved, provisional, benchmark_only, unknown | 미확인 값을 생산 규정으로 승격 금지 |

시간 초과는 적합성에 대한 의사결정 사건이지 자동으로 결함 센서값을 만드는 물리 법칙이 아니다. 품질 시험과 판정이 없는 로트는 출하 가능으로 계산하지 않는다. 일반 hold를 해도 재료가 실제로 보존된다는 보장이 없으므로 시계를 일시정지시키지 않는 것을 기본 가정으로 한다. 검증된 환경에서만 명시적 예외를 설정한다. 이식 근거는 위 Q7A/ICH 문서이며 팹 제품별 실제 승인 예외값은 not found.

### 1.2 식품 시간-온도 조건: 동일 물질도 조건에 따라 다른 제한

FDA Food Code 2022(2023-01-18 판), §3-501.19의 time as a public health control에는 조건부 최대 4시간과 6시간 규칙이 있다. 예를 들어 일반 4시간 조건은 냉장관리에서 꺼낼 때 5°C 이하 또는 온장관리에서 꺼낼 때 57°C 이상, 조건별 별도 예외가 있으며, 표시된 시한 내 사용 또는 폐기하도록 한다. 냉장 6시간 방식은 시작 시 5°C 이하, 보류 중 21°C 초과 금지 등 조건이 추가된다. FDA Food Code는 지방·주 등 관할기관이 채택할 수 있도록 제공되는 모델 코드이며 전 세계 산업에 직접 효력이 있는 법으로 간주하지 않는다. 출처 §3-501.19, Chapter 3 pp.31–32: https://www.fda.gov/files/food/published/FDA-FoodCode2022-FullDocument-01182023_0.pdf ; 지위: https://www.fda.gov/food/fda-food-code/food-code-2022 .

이 예에서 가져오는 것은 수치가 아니라 '기준 시각, 환경 조건, 만료 규칙, 이력 없음의 처분'을 한 묶음으로 관리한다는 설계다. 두 조건이 서로 다른 시간 상한을 가진다는 사실은 팹에서도 시간만 독립적으로 바꾸는 레버가 위험할 수 있음을 보여주는 유추이지, 반도체 보존 효과의 실험 증거는 아니다.

### 1.3 물리적 열화와 관리상 Q-time의 이중 표현

제안: 공정별 hard rule과 실험으로 확인된 열화 함수가 있다면 따로 보존한다.

$$ D_{ih}=A_{ih}+Q_{ih}^{approved},\qquad z_{ih}(t)=\int_{A_{ih}}^t k_h(T(u),RH(u),e(u),r_i)\,du. $$

i는 로트, h는 제약 링크, A는 기준 시각[s], Q는 승인 한계[s], D는 마감[s]. T는 온도[K], RH는 상대습도(0–1), e는 보존 분위기/상태, r은 레시피, z는 누적 열화 지표(무차원으로 정규화한 예), k는 그 증가율[s^-1]. 이는 누적 노출을 표현하기 위한 일반적 제안식이며 특정 산화·레지스트·접착 공정에 대해 검증한 반응식이 아니다.

$$ \mathrm{eligible} = \mathbf1(t\le D_{ih})\mathbf1(\text{environment within approved envelope})\mathbf1(\text{required quality authorization}). $$

실제 처분은 이를 포함한 해당 제품 명세에 따른다. z가 작게 추정되었다는 이유만으로 승인된 Q를 초과한 로트를 자동 해제하지 않는다. 여러 품질 속성의 실험적 한계가 있으면 각각의 제약을 동시에 관리할 수 있다(ICH 초안의 여러 안정성 기준 유추). 팹용 k(T,RH,e,r), z 임계값, 보존 중 시계 정지·감속에 대한 독립 자료: **not found**. 초기 TAKT는 hard clock과 환경 이력부터 구현하고 검증된 물리 엔진 프로필이 있는 경우에만 열화 상태를 추가하는 것이 타당하다. 근거와 한계: https://database.ich.org/sites/default/files/ICH_Q1EWG_Step2_Draft_Guideline_2025_0411.pdf .

## 2. 혈액제제 재고: 잔여 수명, 방출, 폐기, 부족의 결합

### 2.1 규정으로 정의한 실제 만료와 재고 정책의 구분

미국 21 CFR §610.53(2024년 판)은 전혈/혈액 성분별 보관온도와 dating period를 구별한다. 예시로 20–24°C에 보관하는 혈소판은 채혈일로부터 5일이고, 다른 보관온도는 FDA 승인/허가된 채집·가공·보관 시스템 사용 지시를 따른다. 이는 혈액제제 규정의 값이며 웨이퍼 공정 제한과 무관하다. https://www.govinfo.gov/content/pkg/CFR-2024-title21-vol7/xhtml/CFR-2024-title21-vol7-part610-subpartF.html .

Abouee-Mehrizi, Mirjalili, Sarhangian (2022), Production and Operations Management 31(10), Data-driven platelet inventory management under uncertainty in the remaining shelf life of units: 주기적 재고 검토, 수요 및 도착 재고의 잔여 수명 불확실성, oldest-unit-first-out을 가정하며 관측 특징의 선형 함수로 목표 재고량을 설정하고 폐기와 부족의 가중 비용으로 학습한다. 캐나다 두 병원의 역사적 의사결정과 비교한 표본 외 사례에서 fixed-initial-age 모형의 만료율 감소는 각각 53%, 93%, 부족률 감소는 82%, 99%로 보고됐다. 이는 서로 다른 두 병원의 상대 감소율이며 절대 퍼센트포인트, fab 위반 감소율, 실제 도입 무작위 실험 효과가 아니다. 강건 모형은 대안 잔여 수명 분포에서 더 안정적이었다고 보고한다. 출판사 초록과 서지: https://journals.sagepub.com/doi/10.1111/poms.13795 ; 전문 접근 제한. 분모의 세부 수치와 원자료는 이 페이지에서 확인되지 않아 not found.

2023년 Dillon, Vauhkonen, Arvas, Ihalainen, Vilkkumaa, Oliveira, European Journal of Operational Research 310(2), 640–654, Supporting platelet inventory management decisions: What is the effect of extending platelets’ shelf life?는 분산 의사결정 주체의 확률적 재고관리 모형과 큰 현실 시나리오를 위한 분해 알고리즘을 제시했다. https://doi.org/10.1016/j.ejor.2023.03.007 . 출판사 초록 확인, 전문 재개방 403. 사양을 임의 연장하라는 뜻이 아니라 규정이 외생적으로 바뀌는 경우의 네트워크 영향을 운영 모형이 평가하는 구조를 참고할 수 있다.

2025년 온라인 공개/2026년 권호 Abouee-Mehrizi, Mirjalili, Sarhangian, INFORMS Journal on Computing 38(1), 207–231, Platelet Inventory Management with Approximate Dynamic Programming는 의사결정 의존 잔여 수명 불확실성을 포함한 할인 무한지평 MDP를 구성하고 가치함수를 기저함수의 선형 결합으로 근사, 시뮬레이션 기반 정책 반복을 사용했다. 저자 초록의 실제 병원 데이터 표본 외 평가에서 조정 후 온라인 계산이 몇 초이며 역사적 만료율/부족률보다 모두 50% 이상 낮았다고 보고한다. 이는 해당 재고 모델/사례의 결과이며 동일 런타임이 TAKT에서도 가능하다는 근거는 없다. DOI https://doi.org/10.1287/ijoc.2023.0245 ; 공개 소프트웨어/데이터 스냅숏 https://github.com/INFORMSJoC/2023.0245 (README 확인; 데이터 전체 내용·개별 환자 trace 공개 여부는 not found).

### 2.2 FIFO와 FEFO를 구분해야 하는 이유

FIFO는 대기열 도착 순, FEFO(first-expire-first-out)는 만료 절대시각 순이다. 여기서는 서로 다른 잔여시간이 있는 로트를 다루기 위한 정의다. 같은 시작 시각 관계, 같은 시간 한계에서만 두 규칙이 같은 정렬을 보장한다. 예를 들어 합성 입력 A: 대기열 도착 t=0분, 마감 90분, B: 도착 10분, 마감 35분, 현재 t=20분이면 FIFO는 A, FEFO는 B를 고른다. 두 로트가 다른 후속 설비를 필요로 한다면 마감이 더 이른 로트를 먼저 보내는 것이 반드시 전체 위반을 최소화하지 않는다. 혈소판 연구는 oldest-unit-first-out을 모형의 가정으로 쓰므로 FEFO가 모든 팹에서 최적이라는 정리가 아니다. 근거: https://doi.org/10.1111/poms.13795 ; 차이는 위 정의에서 직접 도출.

아래는 잔여수명 재고 모형을 참조한 우리 DES의 축약 검산식이다. 시간 구간을 동일한 폭 Δ[s]로 나누고 단일 링크, 교환 가능한 재고, Δ의 끝에서 나이가 증가하는 특수 경우로 한정한다.

$$ y_{r,t}=x_{r,t}+a_{r,t}-u_{r,t},\quad 0\le u_{r,t}\le x_{r,t}+a_{r,t}, $$
$$ x_{r-1,t+1}=y_{r,t}\quad(r=2,\ldots,R),\qquad e_t=y_{1,t}. $$

x는 구간 시작 시 r구간 남은 웨이퍼 수, a는 같은 구간에서 들어온 수, u는 사용량, y는 남은 수, e는 만료 수, R은 최대 잔여구간 수다. 구간 내 정확한 만료 경계 사건은 DES에서 따로 처리한다. 이 식은 재고 보존의 이산화 예시일 뿐 실제 여러 time-link나 부분 재작업의 상태방정식이 아니다. 팹에서는 r뿐 아니라 (제품, 방문, 시도, 자격 설비, 활성 링크 벡터, 보류 상태, 수량)를 유지한다.

비용 대리식(제안):

$$ J_{per}=\sum_t(c_e e_t+c_b b_t+c_h\sum_r y_{r,t}) $$

b_t는 해당 기간 신규 미충족 수량(또는 미충족 재고를 쓰면 기간당 비용으로 명시), c_e·c_b는 화폐/웨이퍼, c_h는 화폐/(웨이퍼·구간). 폐기만 줄이는 정책은 u를 0으로 만들 수 있으므로 b를 반드시 함께 측정한다. 실제 혈소판 비용 가중치를 우리에 옮길 근거는 not found. 이식의 근거는 두 비용을 함께 목적에 넣고 잔여 수명을 상태로 관리하는 2022 및 2025/26 연구 https://doi.org/10.1111/poms.13795 ; https://doi.org/10.1287/ijoc.2023.0245 .

### 2.3 운영 가치의 온라인 근사

혈액제제의 ADP 구조를 우리 상태 x_t에서 후속 용량의 기회비용을 추정하는 방식으로 옮길 수 있다.

$$ \widehat V_\theta(x)=\sum_{j=1}^K\theta_j\phi_j(x),\qquad
a_t=\arg\min_{a\in \mathcal A_{legal}(x_t)}
 \{c(x_t,a)+\gamma\,\widehat{\mathbb E}[\widehat V_\theta(X_{t+1})\mid x_t,a]\}. $$

V 및 c는 동일한 비용 단위, γ는 무차원 할인계수(유한지평의 경우 시간 종속 V 및 할인/종단 규정 명시), φ는 활성 마감 여유 분포, 설비군 잔여 작업량, 가용시간, 재작업 대기량, offered backlog 등의 특징, θ는 학습계수. A_legal은 자격·처분·자원 조건을 만족하는 실제 행동이다. 이것은 ADP 일반 구조를 본 문제에 적용한 제안식이며 해당 논문의 혈소판 정책을 그대로 재현한 식은 아니다. 주의: x가 reentrant 경로와 활성 링크를 누락하면 근사 가치가 같아 보여도 실제 제약 위험은 다르다. 학습 및 보정은 오프라인에 두고 현재 79초 what-if 예산에서 후보를 줄이기 위한 목적으로만 사용한다. 실제 성능 및 런타임: not found. https://doi.org/10.1287/ijoc.2023.0245 .

## 3. 실시간 컴퓨팅 및 OR: 방출 가능성을 먼저 검사하고 실행 순서를 나중에 결정

### 3.1 EDF와 admission control — 기초 원리와 한계

Linux kernel SCHED_DEADLINE 공식 문서 §1–4는 earliest deadline first(EDF)와 constant bandwidth server(CBS)를 결합해 태스크의 실행시간·주기·마감을 관리하고, 보장을 위해 admission control이 필요함을 설명한다. 주기/최소 간격 P_j와 실행 요구 C_j가 알려진 이상적인 경우 M개 CPU에서 필요한 총 이용률 조건은

$$ U=\sum_j C_j/P_j\le M. $$

C_j, P_j는 동일 시간 단위, U는 CPU 사용량(무차원), M은 CPU 수. 단일 선점 CPU, 독립 주기/산발 태스크, 상대 마감=주기 등의 제한된 모델에서 EDF 이용률 기준이 강력하지만 다중 CPU·임의 마감·비선점·잠금 상황에서는 단순 U 상한만으로 충분하지 않다. 출처(공식 구현 문서, §§3–4 및 그 인용문헌): https://docs.kernel.org/scheduler/sched-deadline.html . 기초 개념으로서 사용하며 2021년 이후에 처음 발명됐다는 뜻이 아니다.

TAKT 대응: Q-time 입구에서 새로운 로트를 허가하는 admission과 이미 활성화된 로트의 dispatch를 구별한다. 후속 설비가 과부하라면 긴급 로트를 앞세우는 것만으로 모든 제약을 지킬 수 없다. CPU에서 사용되는 하드 실시간 보장을 그대로 이식할 수 없는 이유는 fab에는 재진입, 다수 자원, 자격 제한, 비선점 배치, 운반, 셋업, 예상하지 못한 설비 장애가 있기 때문이다. 따라서 EDF는 비교군이지 안전 증명 자체가 아니다.

### 3.2 후속 설비 용량의 필요조건: 빠르게 후보를 탈락시키기

제안: 현재 t에서 링크 h의 target 시각 마감 D_ih, 해당 target 이전에 반드시 필요한 최소 하류 시간 \(\underline P^{after}_{ik,h}\)을 사용하여 방문 k의 완료 상한을 만든다.

$$ \bar C_{ik}=\min_{h\in H(i,k)}(D_{ih}-\underline P^{after}_{ik,h}),\quad s_{ik}(t)=\bar C_{ik}-t-\underline P^{rem}_{ik}. $$

H(i,k)는 해당 방문 이후까지 활성인 시간 링크 집합, \(\underline P^{rem}_{ik}\)은 현재부터 방문 k 완료까지 최소 실행시간[s], s는 낙관적 slack[s]. h가 없으면 이 점수의 상한을 +∞로 두고 별도의 납기/기아 방지로 처리한다. 중간처리·운반 등은 두 시간 항에서 중복하지 않는다. s<0이면 해당 경로의 시간 준수는 이 하한 모델에서 이미 불가능하다. s≥0이라고 준수가 보장되는 것은 아니다. 아직 anchor가 발생하지 않은 링크는 가상 anchor 시각으로 계산하되 실제 관측 마감과 구별한다.

설비군 g의 시간 창 [u,v]에서 반드시 처리되어야 하는 방문 집합 K_g(u,v)를 정의한다. 집합에는 가장 이른 실행 가능 시간이 u 이상이고 가장 늦은 완료가 v 이하이며 해당 자원군에 필수 할당되는 작업을 포함한다.

$$ \sum_{(i,k)\in K_g(u,v)} \underline p_{ikg}
       \le A_g(u,v),\qquad
 A_g(u,v)=\int_u^v n_g^{available}(s)\,ds. $$

p는 낙관적 처리 요구[설비·초], A는 가용 설비·초, n은 해당 시각 가용 설비 수. 배치 공유 작업의 p는 개별 웨이퍼 처리시간을 단순 더하지 않고 필요한 배치 수의 하한이나 자원 점유의 안전한 하한으로 산출한다. 대체 가능 자원은 임의로 하나에 고정해 필요조건으로 해석하지 않는다. 이미 예약한 작업과 신규 후보의 수요 중복을 제거한다. 알려진 PM, 기존 작업의 점유 구간을 뺀 A를 쓰는 경우 그 점유 요구를 좌변에서 다시 빼지 않는다.

이 검사는 낙관적 하한으로도 수요>용량이면 후보가 불가능하다고 제거하는 용도다. 반대로 보수적인 긴 처리시간/짧은 가용시간을 넣으면 불가능 증명이 아니라 위험 선별이 된다. 이 구별은 매우 중요하다. 후속 시간 창·호환 배치·순서는 다음 CP/LP에서 확인한다. 출처와 유추: https://docs.kernel.org/scheduler/sched-deadline.html ; https://doi.org/10.32604/cmes.2026.076245 . 이 검사의 TAKT false rejection 및 속도: not found.

### 3.3 철강 연속주조의 최근 OR: 후보 생성과 제약계획의 결합

Kim, Choi, Moon, Lee, Lee, Pinedo (2026년 6월 권호), European Journal of Operational Research 331(3), 706–718, Iterated greedy algorithm with constraint programming for scheduling steelmaking-continuous casting process는 제강-연속주조를 하이브리드 flow shop 변형으로 취급한다. 같은 cast에 속한 작업은 마지막 공정에서 같은 주조기를 사용해 중간 유휴 없이 연속 처리해야 한다. 목적은 조기·지연·대기시간 가중합. CP 하위문제와 CP 기반 large neighborhood search를 결합해 기존 MIP 기반 matheuristic보다 좋은 실험 성능을 보고했다. 출판사 초록/서지 https://doi.org/10.1016/j.ejor.2025.11.023 ; https://www.sciencedirect.com/science/article/abs/pii/S0377221725009336 (전문 접근 403, 비교 개선의 정확한 수치 not found).

중요한 차이: 철강의 한 cast 안에서는 연속 주조가 요구되지만 우리의 모든 time-link가 no-wait인 것은 아니다. 팹에서는 같은 제품이어도 Q가 다르고 batch qualification이 달라질 수 있다. 그러므로 cast grouping 자체가 아니라 '국소 조합 탐색 → 제약으로 검증 → 이웃 후보 수리'라는 구조를 옮긴다.

### 3.4 2026년 직접 관련 연구: 엄격한 QTL의 확산 공정

Chen, Qiao, Zhang, Liu, Shao, Zhan (2026-04-27 권호), Computer Modeling in Engineering & Sciences 147(1), 16, Modeling and Optimization of Diffusion Process Scheduling under Strict Queue Time Constraints in Semiconductor Manufacturing. https://www.techscience.com/CMES/v147n1/67118/html ; https://doi.org/10.32604/cmes.2026.076245 .

원문 §1, §3, §4 확인. 논문이 모델링한 시스템은 wet bench group과 furnace group의 배치 처리이며 A→B, A→B→B 경로를 포함한다. DBSA로 배치 구성·설비 할당·순서를 탐색하고, LP로 시작/완료시각이 QTL을 만족하는지 검사한다. 불가능한 경우 배치 재구성과 순서 변경으로 복구를 시도한다. 테스트는 실제 OWB-MF 운영 파라미터를 바탕으로 합성 생성된 인스턴스이며 원시 팹 trace가 아니다. 극단 시험에서는 QTL=0도 설정했다. 비교에서 GA, MixPSO, GWO 대비 평균 cycle time 감소의 최대치로 각각 17.75%, 19.19%, 9.21%를 보고했다. 비교 대상은 FIFO가 아니고, 처분 비용을 동반한 확률적 전체 팹 실험이 아니다. 원문 §4의 개별 표가 이미지로 제공되어 여기서는 승인된 공정별 QTL 숫자 및 데이터 다운로드를 확인하지 못했다: not found.

TAKT 이식 제안: 작은 계획 창에서 배치 할당 및 순서를 후보 생성기로 정하고, 고정된 순서에 대해 시간차 제약을 푼다. 방문 a,b의 시작 S, 완료 C=S+p, 다음 공정 이동 하한 d, Q는 시간[s]이라고 두면

$$ S_b\ge S_a+p_a+d_{ab},\qquad S_b\le S_a+p_a+Q_{ab}. $$

선행/시간 링크뿐 아니라 고정 설비 순서에서의 setup, PM, 배치 동시 시작/완료도 차분 제약 형태로 넣는다. 간선 제약 \(S_v-S_u\le b_{uv}\)만 남은 특수 경우에는 음수 사이클 여부로 feasibility를 검사할 수 있다(두 방향 부등식으로 변환 후 합산하면 음수 사이클이 모순을 일으킨다는 대수적 성질). 일반적인 배치 선택, 겹치는 PM, 동적 장애는 별도 분기나 CP/LP가 필요하다.

의사결정 시점에 가능한 schedule certificate(설비·시간 예약 계획)를 만든 뒤 첫 행동만 실행한다. 실제 고장 후 예약이 무효가 되면 재계획, 대체 설비 또는 품질 처분으로 진행한다. deterministic certificate는 계획 조건의 가능성이지 확률적 현실에 대한 보장이 아니다. 논문 개선율을 TAKT의 예상 성능으로 사용하지 않는다. 근거: https://doi.org/10.32604/cmes.2026.076245 ; https://doi.org/10.1016/j.ejor.2025.11.023 .

## 4. 제어·통계: 위반 확률, 시간에 따른 재계획, 분포 이동

### 4.1 MPC와 분포강건 제약(DRO)

Micheli, Summers, Lygeros (2022), 61st IEEE Conference on Decision and Control, 4788–4793, Data-driven distributionally robust MPC for systems with uncertain dynamics는 제한된 데이터로 시스템·교란의 불확실성을 다루는 유한지평 제어를 연구했다. Wasserstein ambiguity set에서 최악 분포의 목적 및 CVaR 제약을 다루며 특정 선형 시스템/볼록 비용 구조에서 유한차원 문제를 유도했다. 논문 사례는 단순한 수치 closed-loop simulation이지 팹이 아니다. 출처 https://doi.org/10.1109/CDC51059.2022.9992469 ; 기관 서지/초록 https://www.research-collection.ethz.ch/items/452626c1-5c5d-4fab-ba12-28c45a80dad3 .

Chen, Kuhn, Wiesemann (2022 online, 2024 권호), Operations Research 72(1), 410–424, Data-Driven Chance Constrained Programs over Wasserstein Balls는 Wasserstein ball에 대한 chance-constrained optimization의 이론적 구성에 해당한다. https://doi.org/10.1287/opre.2022.2330 . Dai, Zhao, He, Du, Zhong, Li, Qian (2024), Chinese Journal of Chemical Engineering 69, 152–166, Data-driven Wasserstein distributionally robust chance-constrained optimization for crude oil scheduling under uncertainty는 원유 증류 수요 불확실성을 고려한 스케줄링에 같은 도구를 적용했다(초록 확인). https://doi.org/10.1016/j.cjche.2023.12.007 . 화학공정의 파라미터/성능을 fab으로 복사하지 않는다.

우리 제안식: 상태 X_t에 관측되는 WIP, 마감, 예약, 설비, hold, 환경을 포함하고 미래의 공정·셋업·이동·고장을 \(\xi\)라 둔다. a_{0:K-1}는 계획 기간의 release/dispatch 행동열이다.

$$ \min_{a_{0:K-1}\in \mathcal A_{\rm legal}}\ \sup_{P\in\mathcal P_\varepsilon}\mathbb E_P[J(X_t,a,\xi)] $$
$$ \text{s.t.}\quad \sup_{P\in\mathcal P_\varepsilon}
 P\!\left(\max_{(i,h)\in\mathcal H}(E_{ih}-D_{ih})>0\right)\le \alpha. $$

E와 D는 target 및 deadline[s], \(\mathcal H\)는 평가할 링크 집합, α는 허용 예측 위험(무차원; 품질 사양이 아님), \(J\)는 비용, \(\mathcal P_\varepsilon=\{P:W_c(P,\widehat P_n)\le\varepsilon\}\)는 경험분포 \(\widehat P_n\) 주변의 분포 집합이다. W_c의 거리 단위는 선택한 ground cost에 따르므로 다양한 공정 변수는 명시적으로 정규화한다. \(\varepsilon\)는 데이터의 강건성 반경이며 단위도 W_c에 따른다. 위 식은 일반적인 robust chance constraint의 TAKT 목적 표현이지 저자들의 정확한 시스템 행렬이나 증명된 tractable 변환을 재현한 것이 아니다.

초과량의 꼬리위험을 제어하려면 \(Z=\max_{ih}(E_{ih}-D_{ih})\) [s]에 대해 다음 CVaR 형태를 후보로 삼을 수 있다.

$$ \mathrm{CVaR}_{\beta}(Z)=\inf_{\eta\in\mathbb R}
 \left[\eta+\frac{1}{1-\beta}\mathbb E (Z-\eta)_+\right],\quad 0<\beta<1. $$

β는 신뢰 수준, η와 CVaR는 초. CVaR가 작다는 것과 모든 로트 위반 확률이 0이라는 것은 다른 주장이다. 확률 제약은 승인 규정에 대한 사전 위험 제어이고 실제 위반은 1장/기존 보고서의 처분으로 처리한다. β, α, ε의 실제 승인값: not found. 일단 empirical scenario + 여유시간 모델을 구현한 뒤 불확실성 반경의 가치가 있는지 테스트할 것을 권고한다. 해당 MPC 문헌의 선형·볼록 가정은 DES의 사건 순서 변화에 그대로 성립하지 않으므로 정리의 보장을 주장하지 않는다.

### 4.2 Conformal prediction: 평균 예측보다 상단 꼬리를 쓰되 보장 범위를 명시

Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR, Conformal Risk Control. https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf ; https://github.com/aangelopoulos/conformal-risk . 원문 §1.1 식 (3)–(4)와 스크린샷 직접 확인.

먼저 TAKT의 일방향 split conformal 응용 제안: 고정된 시간 예측기 \(\widehat T(x,a)\)의 보정 데이터 n개에서 잔차 \(r_j=T_j-\widehat T(x_j,a_j)\) [s]를 구한다. 오름차순 정렬하여

$$ k=\lceil(n+1)(1-\alpha)\rceil,\quad q=r_{(k)},\quad U(x,a)=\widehat T(x,a)+q. $$

k>n이면 \(q=+\infty\)로 둔다. 보정·신규 사례가 교환 가능하고 예측기가 보정 전에 동결된 등 표준 가정에서 \(P(T_{new}\le U)\ge1-\alpha\)라는 주변적(marginal) 예측 보장을 얻는다. 분포가 동일한 독립 표본이라는 가정은 교환 가능성의 충분조건 중 하나다. 이 방법은 특정 제품 또는 매우 높은 부하의 각 로트에 대한 조건부 보장이 아니다. 원문과 보장 범위: Barber, Candès, Ramdas, Tibshirani (2023), Annals of Statistics 51(2), 816–845, https://doi.org/10.1214/23-AOS2276 ; Angelopoulos et al. 위 ICLR.

활성 링크라면 \(U(x,a)\le D-t\), 신규 링크는 전체 anchor→target 경과 예측구간의 상한을 Q와 비교하는 방식으로 방출을 선별할 수 있다. 여러 h의 동시 실패는 개별 보장과 다르다. 한 로트/한 시나리오 단위 최대 정규화 잔차를 보정하거나 명시적 위험 예산 분배를 사용한다. 예측기가 좋은 것과 방출 정책의 폐루프 위험이 낮다는 것은 별개다. 방출로 선택된 사례의 조건부 위반율은 주변적 보장에서 자동으로 유도되지 않는다.

ICLR 2024 논문의 일반화는 보정 손실 \(L_j(\lambda)\)가 λ에 대해 비증가하고, 교환 가능하며, 상한 B를 가지는 경우 다음 형태를 사용한다.

$$ \widehat R_n(\lambda)=n^{-1}\sum_{j=1}^n L_j(\lambda),\qquad
\widehat\lambda=\inf\left\{\lambda:\frac{n}{n+1}\widehat R_n(\lambda)+\frac B{n+1}\le\alpha\right\}. $$

논문의 가정(λ_max에서 목표 손실 달성 가능 등) 하에서 새 손실의 기대값을 α 이하로 제어한다. 손실이 비단조이면 이 공식은 일반적으로 보장하지 않는다. λ는 보수성 파라미터이며, 단위는 정의하는 loss/threshold에 따른다. 이론 근거 https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf .

**핵심 제한:** '방출을 더 많이 막을수록 전체 폐루프 위반 비용이 감소한다'는 단조성은 fab에서 자동으로 성립하지 않는다. 막힌 로트, 신규 경쟁, starving, 다른 활성 링크의 만료, 재작업 피드백 등이 바뀐다. CRC를 적용한다면 동결된 예측기의 단조 손실(예: 고정 관측 사례의 상단 미포함) 또는 가정을 확인한 보정 문제에만 적용한다. 정책을 바꿔 수집한 데이터에 그대로 적용하지 않고, 최종 비용/처리량 검증을 별도로 한다. 법적·품질 허가 α는 별도이며 이 이론이 결정하지 않는다.

### 4.3 2021–2023 분포 이동 대응과 폐루프의 선택편향

Gibbs & Candès (2021), NeurIPS 34, Adaptive Conformal Inference Under Distribution Shift는 예측 오차가 실현될 때 장기적인 coverage 빈도를 목표에 맞추는 온라인 적응을 제안했다. 원문 식 (2):

$$ \alpha_{t+1}=\alpha_t+\gamma(\alpha-\mathrm{err}_t),\qquad
\mathrm{err}_t=\mathbf1(Y_t\notin C_t). $$

t는 레이블이 관측되는 업데이트 순서, γ>0은 적응률, α는 목표 미포함 비율. 원문 설정의 장기 빈도 성질은 개별 순간·제품 그룹에 대한 준수 보증과 다르다. https://proceedings.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf .

Barber et al. (2023), Annals of Statistics는 가중 quantile과 무작위화로 교환 가능성이 깨지는 경우의 coverage 손실을 연구했다. 특정 데이터 이동에서 더 강건한 방법이지만 임의의 미지 분포에 대해 완벽한 조건부 보장을 제공한다고 해석할 수 없다. https://doi.org/10.1214/23-AOS2276 ; 저자 공개 원고 https://arxiv.org/abs/2202.13415 .

TAKT 이식: 제품 믹스가 바뀌거나 설비 장애율이 변할 때 coverage, 위험 reliability, 미방출 비율을 각각 모니터링하고 재보정 트리거를 둔다. 검증 대상은 (i) 시간 예측이 잘 맞는가, (ii) 방출 정책의 실제 첫 시도 위반·양품량이 개선되는가, (iii) 재작업 및 backlog 부담이 줄었는가이다.

실제 운전에서는 reject/hold했던 로트가 '그 시점에 방출됐더라면' 초과했을지를 관측할 수 없다. 실제 방출 로트만의 위험 보정은 행동에 따른 선택편향을 가질 수 있다. 시뮬레이터에서는 동일 관측 상태의 반사실 branch를 평가할 수 있으나 실제 산업 인과 효과의 대체 증거는 아니다. 안전하지 않은 실제 제품의 임의 방출 실험을 권고하지 않는다. 고정 정책의 shadow evaluation, 승인된 데이터 범위와 별도 holdout을 먼저 수행한다. 분포 이동 조건에서 이 절차의 fab 성능: not found. 방법의 기반: 위 2021/2023/2024 논문.

## 5. 신규 팹 실증 자료: 2024 디지털 트윈의 강점과 오탐 문제

May, Kiefer, Lanza (2024), Winter Simulation Conference, Digital Twin Based Uncertainty Informed Time Constraint Control in Semiconductor Manufacturing, pp.1943–1951 부근, https://informs-sim.org/wsc24papers/con249.pdf ; IEEE https://ieeexplore.ieee.org/abstract/document/10838845 .

이 논문은 기존 일반 서베이의 May, Oberst, Lanza (2024) 저널 논문과 별개의 자료다. 팹 지식 그래프 기반 DES 스냅숏에서 복수의 Monte Carlo rollout으로 transition-time 분포를 예측하고, 허용 위험을 넘는 로트의 gate release를 보류하는 방법을 제시했다. §3–4에서 실제 제어 시스템과 연결되지 않은 연구이며, 후속 gate 선택을 무한 재귀 시뮬레이션하지 않기 위한 단순화를 명시한다. §5는 수개월의 산업 팹 ex-post 자료를 사용했고 simple time constraints와 timelink areas로 범위를 제한했다. §6에 실제 팹 통합은 후속 과제라고 명시한다.

Table 1(p.1950) 원문 숫자(스크린샷으로 확인):

| 예측 | 실제 위반 | 실제 준수 |
|---|---:|---:|
| 위반 | 21 | 681 |
| 준수 | 10 | 2983 |

아래는 원문 값의 직접 계산(논문이 각 비율을 모두 인쇄했다는 뜻은 아님).

| 지표 | 식 | 값(반올림) |
|---|---|---:|
| 전체 관측 건수 | 21+681+10+2983 | 3695 |
| 실제 위반 비율 | 31/3695 | 0.84% |
| 위험 감지 재현율 | 21/31 | 67.74% |
| 위험 감지 정밀도 | 21/702 | 2.99% |
| 정상 오탐률 | 681/3664 | 18.59% |
| 위험 예측 비율 | 702/3695 | 19.00% |
| 위험 탐지 1건당 정상 오탐 | 681/21 | 32.43 |

출처 및 분모: https://informs-sim.org/wsc24papers/con249.pdf Table 1. 건수는 논문 분류 평가 사례이며 고유 로트 수 또는 독립 run 수로 간주하지 않는다. 논문은 67% 이상 위반 방지 가능성을 주장하지만 이 값은 과거 위반에 대한 사전 식별의 ex-post 평가에 근거한다. 관찰된 prospective 전체 위반 감소/경제 효과와 동일하지 않다. 저자는 많은 false positive를 인정하고, 다른 비제약 로트를 처리하며 재평가함으로써 처리량 손실을 완화할 수 있다고 논의한다. 납기 효과 평가 및 산업 실시간 통합은 이후 과제다. 공개 원시 MES trace, 독립 보류 믹스의 전체 비용 및 처리량, TAKT 120초 예산에 해당하는 실제 계산시간은 not found. 출처: 같은 논문 §5–6.

이 연구가 보여주는 결정적인 차이는 AMS에서 '위반을 찾았다'와 '실제로 경제적 손실 없이 해결했다' 사이의 거리가 매우 크다는 점이다. 원문은 위반 예측 방법에 관한 근거이지 기존 AMS 퍼널의 특정 원인이 해결됐다는 증거가 아니다.

### 5.1 경제학적 해석: 거짓 양성의 기회비용

다음은 위 confusion matrix를 활용한 합성 단일결정 계산이다. 실제 위반을 보류해 완전히 피한 이득 \(B_v\)[화폐/건], 정상 사례를 잘못 막는 기회비용 \(C_f\)[화폐/건]이 각각 일정하고 true positive 보류의 부가비용은 B_v에서 이미 차감했다고 가정한다.

$$ \Delta \Pi=21B_v-681C_f. $$

양의 기대 개선을 위해 \(B_v/C_f>681/21\simeq32.43\)이 필요하다(C_f>0). 보류해도 완전 예방하지 못하면 실제 방지확률 p와 후속 비용을 반영해야 한다. 이 비율은 경제계수의 실측값이 아니라 단순 분류표를 비용에 연결한 계산이다. false positive 681건이 모두 장시간 hold가 된다는 가정도 하지 않는다. 짧은 재평가의 실제 비용과 다른 로트 처리로 인한 기회비용은 DES에서 계측한다. 원문 수치 https://informs-sim.org/wsc24papers/con249.pdf ; 실제 B_v, C_f, 예방확률 not found.

일반화한 제안: 위반 시 조건부 처분 비용 \(c_v(x)\), 안전 보류로 생기는 납기/용량 비용 \(c_w(x)\), 방출/대기 각각의 위험 \(p_R,p_W\)에 대해,

$$ \Delta J_{R-W}=(p_R-p_W)c_v-c_w+\Delta C_{other}, $$

다른 비용 차이를 \(\Delta C_{other}\)로 정의하면 ΔJ>0은 보류가 낮은 비용일 가능성을 나타낸다. c_v는 불량·검사·재작업·폐기의 실제 조건부 기댓값이며 모든 위반을 1회 폐기로 가정하지 않는다. p_W도 이미 활성인 다른 링크 때문에 0이라고 가정하지 않는다. hard safety/품질 승인 제약은 이 비교의 바깥에서 먼저 적용한다. 이 경제식은 보고서의 제안이며 실측 원가와 적용 가능성은 not found. 같은 연구의 오탐 문제와 혈소판의 부족/만료 공동 목적이 구조를 뒷받침한다. https://informs-sim.org/wsc24papers/con249.pdf ; https://doi.org/10.1111/poms.13795 .

## 6. 기계학습: 일반화, 행동 마스킹, 실행가능성 검사

Huang & Ontañón (2022), International FLAIRS Conference Proceedings 35, A Closer Look at Invalid Action Masking in Policy Gradient Algorithms는 게임의 복잡한 행동공간에서 무효 행동을 마스킹하는 접근의 이론적 정당화와 실험을 보고했다. https://doi.org/10.32473/flairs.v35i.130584 (학회 초록 확인; DOI 전문 재개방 403). TAKT에는 '자격 없음, 승인 없는 특채, 이미 승인된 유지보수 중복, 완료된 로트 재방출' 같은 물리적/업무적 무효 행동을 먼저 제거하는 구조만 우선 가져온다. 예측 위험이 높다고 반드시 법적으로 무효인 행동은 아니므로 deterministic invalid mask와 확률 위험 gate를 분리한다.

정의상 유효 행동 집합 M(x)에서만 softmax를 재정규화한 제안 예:

$$ \pi(a|x)=\frac{\exp z_a(x)\mathbf1(a\in M(x))}
                  {\sum_{b\in M(x)}\exp z_b(x)}. $$

z는 무차원 logit. M이 빈 경우에는 정상 dispatch를 강제하지 말고 운영자 에스컬레이션, 안전 대기 또는 승인된 처분의 별도 상태 전이로 보낸다. 마스크가 정확한 상태·권한 정보에서 계산되어야 한다. 마스크는 장애에 따른 미래 위험을 제거하는 보증이 아니다.

Iklassov, Medvedev, Solozabal, Takac (2022 최초 공개), Learning to generalize Dispatching rules on the Job Shop Scheduling, arXiv:2206.04423, https://arxiv.org/abs/2206.04423 는 문제 크기와 인스턴스에 대한 일반화, 어려운 사례 재학습의 curriculum, 작업 순서에 대해 equivariant하고 크기에 독립적인 학습 구조를 연구했다. 초록이 보고한 Taillard/Demirkol 인스턴스 평균 optimality gap은 각각 19.35→10.46%, 38.43→18.85%였다. 이는 해당 결정론 JSP makespan 벤치마크의 gap이며 팹 위반율이 아니다. 저자 공개 원고의 제목/버전 표기 차이가 있으며 최종 학술 게재 서지와 세부 gap 분모의 재검산은 이번 조사에서 not found; preprint로 취급한다. 이 연구가 시사하는 것은 제품 조합과 규모를 바꾸어 학습/시험해야 한다는 점이지 성능 숫자의 전용이 아니다.

TAKT 제안:

- 경로를 방문 노드·활성 time link·자격 설비·배치 호환 관계의 그래프로 제공한다. 같은 설비의 여러 방문을 합치지 않는다.
- 특징의 물리 단위와 의미를 고정하고 제품 ID만 외우는 점수 모델을 피한다. 그래프 모델은 후보 정렬의 선택적 확장이다.
- 조건을 만족하는 실제 후보를 전부 생성하되, 각 후보의 slack·필수 자원 용량·예측 상단·기대 비용으로 평가 순서를 결정한다. 고정 top-k 설비라는 규칙을 먼저 넣지 않는다.
- 단일 정밀 rollout 결과는 결정 근거 한 건이지 충분히 보정된 확률 추정이 아니다. 후보가 없으면 없음으로 명시한다.
- 운영자/환경 사건의 자기 종료를 유지보수 성공으로 잘못 보상하지 않도록 동일 상태에서 행동과 무행동을 쌍 비교한다. 이미 승인된 PM을 또 추천하는 무효 행동을 제외한다.

이 제안의 근거는 위 action masking 논문, 일반화 연구 및 ADP https://doi.org/10.1287/ijoc.2023.0245 이다. 실제 TAKT 모델 학습·속도·성능은 not found.

## 7. 공개 벤치마크와 산업 trace의 역할 재분류

사용자가 준 세 시드 URL을 모두 열어 확인했다. 수치·코드 재감사는 기존 보고서 §3–4를 참조하고 여기서는 서로 다른 검증 책임을 할당한다.

| 자료 | 확인된 내용 | 이번 관점에서의 사용 | 근거 URL |
|---|---|---|---|
| Kopp, Hassoun, Kalir, Mönch (2020), IEEE TSM 33(4), 522–531, SMT2020 | 공개 HVLM/LVHM 및 각각 engineering lot 확장 모델 | 고정 제품 혼합 및 재진입 자원 구조, 다른 믹스의 외부 시험 | https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; https://doi.org/10.1109/TSM.2020.3001933 |
| PySCFabSim-release (Kovács et al., 2022, ASMC) | SMT2020 사용, FIFO/CR dispatch 재현 shell script 공개 | FIFO 기준의 정확한 의미, 시간 시계 불변성, 자체 구현과 교차 검산; 처분 모델 유무를 따로 감사 | https://github.com/prosysscience/PySCFabSim-release ; https://doi.org/10.1109/ASMC54647.2022.9792520 |
| Lee, Song, Chang, Park (2022), SMAT2022 README | SMT2020 4종에 AMHS 속성을 확장한 Excel 데이터 | 운반·포트·차량·혼잡이 시간 예측을 무너뜨리는지 별도 검증 | https://github.com/kwoo-lee/SMAT2022/blob/main/README.md |
| May, Kiefer, Lanza (2024), WSC | 수개월 산업 ex-post 팹 자료의 분류표 | 예측/행동 분리, 오탐 비용 민감도 검증의 외부 참고 | https://informs-sim.org/wsc24papers/con249.pdf |
| Chen et al. (2026), CMES | 실제 운영 파라미터 기반 합성 OWB-MF 문제, LP feasible scheduling | 국소 제약 solver와 배치 grouping 검증, no-wait 극단 테스트 | https://doi.org/10.32604/cmes.2026.076245 |
| Abouee-Mehrizi et al. (2025 online/2026), IJOC | 혈소판 ADP 연구의 코드/데이터 스냅숏 | 별도 만료 재고 테스트로 비용 및 상태 로직의 독립 교차 검산 가능성 | https://github.com/INFORMSJoC/2023.0245 ; https://doi.org/10.1287/ijoc.2023.0245 |

수치의 해석:

- 기존 보고서가 PySCFabSim LVHM 파일에서 정적 분석한 QTC 1–24 h는 benchmark input이다. 이 범위를 이번 조사에서 새로 측정한 것은 아니며, 실제 공정 자격 승인 규정으로 간주하지 않는다. 원본 코드·데이터 https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM ; 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X034/webgpt.md .
- 최근 2026 확산 공정 연구의 QTL=0은 모델 스트레스 조건이며 실제 팹이 모든 공정에 no-wait를 강제한다는 의미가 아니다. https://www.techscience.com/CMES/v147n1/67118/html .
- 혈소판 5일, 식품 조건부 4/6시간은 각 산업의 규정·모델 코드 사례다. 웨이퍼의 유효 Q-time 범위가 아니다. https://www.govinfo.gov/content/pkg/CFR-2024-title21-vol7/xhtml/CFR-2024-title21-vol7-part610-subpartF.html ; https://www.fda.gov/files/food/published/FDA-FoodCode2022-FullDocument-01182023_0.pdf .
- 제품별 실제 공정 사양, 승인된 hold pause, lot disposition matrix, 양품 수율에 대한 시간별 물리 측정치, fab 원시 trace의 공개 다운로드: **not found**. May et al.의 수개월 데이터 설명은 공개 trace 자체가 아니다.
- 공정별 Q-time, 실제 위반 후 재작업 횟수/성공률/폐기 비용, 산업 FIFO 대 queue-aware의 동일 사양·동일 수요·동일 처분 조건의 prospective holdout 결과: **not found**.

실제 benchmark 실행은 하지 않았다. 기존 보고서의 정적 코드 감사 지적을 해소했다고 주장하지 않는다.

## 8. TAKT 구현 규격: 공정 시계는 정확하게, 행동 평가는 싸게, 처분 비용은 완전하게

### 8.1 세 층으로 분리한 설계

| 층 | 상태/행동 | AMS 및 공통 엔진 연결 |
|---|---|---|
| 품질 규정 및 재료 이력 | 제품/레시피/visit/attempt별 절대 deadline, 환경 이력, 승인 처분, 양품 자격 | 센서 PCA가 삭제할 수 없는 직접 계산 상태, 검증된 물리 엔진 프로필만 선택 |
| 운영 제어 | safe release, 자격 설비 선택, 배치 타이밍, 운반 우선순위, 승인된 rework routing, 예약 | 실제 가능한 레버 생성; CP/LP와 위험 모델의 후보 평가 |
| 경영 평가 | offered 수요, 좋은 산출, 재작업 설비·인력·재료·에너지, scrap, backlog/hold, terminal 부담 | 동일 코호트 장부로 paired action/no-action 평가, 경제적 해결과 물리적 처분 분리 |

재진입 경로는 기존 보고서처럼 방문 및 attempt ID로 유지한다. 같은 설비를 반복 방문하더라도 링크는 서로 다른 기준 사건이다. 시작·완료 사건의 차이를 통일하기 위해 기본 end→start이면

$$ C_{ik}=S_{ik}+p_{ik},\qquad S_{i,k+1}\ge C_{ik}+d_{ik},\qquad S_{ib}-C_{ia}\le Q_{ih},\quad a<b. $$

각 항 단위 s. 앞의 선행 제약은 물리 시간, 마지막은 승인된 품질 제약이다. 이동 d는 최소 물리 이동시간 또는 실제 경로에서 관측된 이동시간을 명시한다. 기준 사건이 다른 제약은 별도로 정의한다. 초과는 대상 이벤트가 없더라도 마감 이후 즉시 기록한다. 기준 사건이 미발생이면 아직 실제 마감은 모르며, 계획의 가상 마감과 구별한다. Engineering hold는 clock reset이 아니다. 재작업은 승인된 루트로만 돌아가며 기존 위반 이력을 삭제하지 않는다. 처분은 여러 분야의 원칙을 옮긴 제안으로서 출처: 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X034/webgpt.md ; Q7A https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q7a-good-manufacturing-practice-guidance-active-pharmaceutical-ingredients ; 2026 Chen et al. https://doi.org/10.32604/cmes.2026.076245 .

### 8.2 재작업 피드백의 throughput 계산: 네트워크 방문률로 일반화

다음은 혈소판의 물량 보존과 steel/fab의 자원 제약을 결합한 보고서의 확장 수학 모델이다. 정상상태를 가정하고 재작업·정상 후속 경로·hold 검사 방문을 하나의 transient routing matrix R에 넣는다. R_ab는 방문 상태 a 완료 후 상태 b로 이동할 확률(무차원), \(\mathbf e\)는 외생 방문 도착률의 열벡터[lot/h]. 상태는 제품·방문·attempt 등 충분한 조건으로 구분한다.

$$ \mathbf v=\mathbf e+R^\top\mathbf v,\qquad
 \mathbf v=(I-R^\top)^{-1}\mathbf e,\quad \rho(R)<1. $$

v는 총 방문률[lot/h], ρ는 spectral radius. 행 합은 1 이하이고 남는 확률은 최종 양품 또는 scrap 등 흡수 처분으로 나간다. 역행렬은 기하급수 합으로부터 도출되며, 조건은 유한 기대 재방문 수를 위한 것이다. 실제 배치 용량, 부하에 따라 변화하는 분기확률, 비정상 운영은 이 정적 평균의 가정을 벗어나므로 수식은 검산/축약용이지 DES 대체가 아니다.

$$ \rho_g^{load}=\frac{\sum_a v_a b_{ag}}{M_g A_g},\qquad
 TH_{good}=\sum_a v_a p_{a\to good} \bar q_a. $$

b_ag는 방문 a당 자원군 g의 평균 자원시간[machine-h/lot], M_g는 설비 수, A_g는 가동가능 비율(0–1). 분자는 평균 요구 machine-h/h, 분모는 공급 machine-h/h. 배치 공유 시간을 방문별로 배분한 b의 합이 실제 점유시간과 같아야 한다. p_{a→good}은 해당 방문에서 최종 양품으로 흡수될 확률, q̄는 그 조건에서의 평균 양품 웨이퍼/lot, TH_good 단위 wafer/h. \(\rho_g^{load}<1\)은 일정 평균 부하가 공급을 넘지 않는 조건이며 모든 기한 준수의 충분조건이 아니다.

합성 예시: 외부 100 lot/h, 정상 방문당 1회 같은 설비군을 사용, 방문 후 재작업 확률 r=0.10 또는 0.20이고 나머지는 즉시 양품, 재작업 재실패도 동일 확률이라는 특수 가정에서 \(\lambda_{visit}=100/(1-r)\). 각각 111.11, 125 lot-visits/h가 필요하다. 차이는 13.89 lot-visits/h이며 실제 용량이 115 visits/h라면 후자는 평균 처리 요구가 용량보다 크다. 이 수치는 합성 검산 예시일 뿐 fab 실측 재작업률이 아니다. 폐기를 넣으면 양품량은 더 낮아질 수 있고, 무한 재작업 허가는 현실 제약이 아니다. 실제 정책별 R, b, A, 양품 확률은 not found. 설계 근거: 배치·QTL 연구 https://doi.org/10.32604/cmes.2026.076245 ; 재고 폐기·부족 연구 https://doi.org/10.1111/poms.13795 ; 실시간 자원 수요 https://docs.kernel.org/scheduler/sched-deadline.html .

유한 지평의 정확한 DES 처리량 손실은 동일 offered cohort에서 FIFO 대비 양품 완료의 차이로 측정한다.

$$ TH_g^{\pi}(H)=G^{\pi}(H)/H,\qquad
 \Delta TH_{loss}=TH_g^{FIFO}(H)-TH_g^\pi(H). $$

G는 final quality disposition을 통과한 웨이퍼 수, H는 평가 시간[h]. 차이가 음이면 정책의 양품 처리량이 높다는 뜻이다. 다른 믹스 간 절대 수율을 무리하게 비교하지 않고 동일 믹스 짝 안에서 계산한다. 유한지평 후 잔여 물량을 포함한 cohort fulfillment도 별도 보고한다.

### 8.3 비용 장부와 중복 계상 방지

제안:

$$ J = c_{mat}N_{scrap} + C_{rw}^{direct}+C_{inspect}+C_{hold}
     +C_{operation}+C_{delay}+C_{terminal}. $$

각 항은 화폐. N_scrap은 폐기 웨이퍼 수, c_mat는 회수액을 차감한 해당 단계 재료/기존 투입 가치 단가; 기존 C_operation에 포함한 누적 가공비를 scrap 가치로 다시 더하지 않는다. C_rw^direct는 재작업 직접재료·전력·추가 노동 등 다른 항에 없는 증분만 포함한다. 실제 재작업은 설비를 점유하여 이후 일반 로트에 지연·처리량 변화가 생기도록 한다. 장부에 기회비용을 별도 shadow price로 더할 때 이미 발생한 양품 손실/지연 비용과 중복하지 않는다. C_hold는 시간에 따른 실제 보관/검사 대기 비용, C_terminal은 평가 시점 이후 남은 상태의 공통 처리 방식(고정 drain, 보수적 추정 혹은 구간)을 사전에 선언한다. 단순 합산의 비용 구성은 제안이며 실제 단가/재작업 성공률·hold 지속시간 분포는 not found. 참고: https://doi.org/10.1111/poms.13795 ; https://informs-sim.org/wsc24papers/con249.pdf ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q7a-good-manufacturing-practice-guidance-active-pharmaceutical-ingredients .

### 8.4 120초 예산의 후보 선별

현재 79초/후보라는 내부 측정으로는 같은 비용의 순차 완전 평가를 여러 개 수행하기 어렵다(120/79의 정수부 1; 입출력 오버헤드 제외). 실제 팹 평가 속도 개선률은 not found. 다음은 구현 제안이다.

1. 현재 시점에서 규정상 가능한 모든 release/dispatch/hold/rework/maintenance 후보를 생성, 무효 마스킹.
2. 낙관적 최소 처리시간 및 필수 설비 용량 검사로 불가능 후보 제거.
3. 제약 창의 CP/LP 또는 빠른 대리 모델로 실행 가능한 예약 후보와 예측 상단을 생성.
4. 예측 불확실성 및 비용 차이가 큰 후보를 우선해 제한된 고충실도 rollout 예산을 배정. 예산이 모자라면 위험·가치 미판정으로 표시하고 안전 fallback.
5. 실제 제약에 합격한 행동만 실행, 관측 상태 변화에 따라 재계획. 기존 AMS의 79초 평가기가 전체 시뮬레이션이라면 국소 검사와 비용을 따로 계측한다.
6. action/no-action의 반사실 비교에서 실제 faults가 자연 해소된 경우 유지보수나 방출 정책의 공로로 자동 귀속하지 않는다.

근거: https://docs.kernel.org/scheduler/sched-deadline.html ; https://doi.org/10.32604/cmes.2026.076245 ; https://doi.org/10.32473/flairs.v35i.130584 ; https://doi.org/10.1287/ijoc.2023.0245 ; https://informs-sim.org/wsc24papers/con249.pdf .

## 9. 검증 설계: held-out product mix에서 FIFO와 queue-aware release 비교

기존 보고서의 짝 비교·종료 장부 규정을 반복하기보다는 이웃 분야가 추가한 검증 조건을 명시한다. 아래는 사전등록 실험 계획이며 실행 결과가 아니다.

### 9.1 정책 팔과 모드

| 팔 | release | dispatch | 의미 |
|---|---|---|---|
| A | 기존 일반 release/FIFO | FIFO | 기준; 합법·품질 처분·동일 가용 자원은 그대로 |
| B | A와 동일 | FEFO 또는 slack | 순위만 변경한 효과 |
| C | deadline-aware gate(용량+시간 예측) | FIFO | release 자체의 효과 |
| D | C와 동일 | FEFO/slack + feasible reservation | release와 dispatch 결합 |
| E (선택) | calibrated 또는 DRO gate | D와 동일 | 확률보정/강건성의 추가 효과 |

각 팔의 안전·품질 처분 정책 및 사양은 동일하다. FIFO의 정확한 event tie-break도 사전 선언한다. 연구용 mode 0은 위반 플래그만으로 문헌 재현, mode 1은 hold/rework/scrap 및 실제 재진입 용량·비용을 모두 켠 최종 판정이다. mode 0에서만 좋아지는 정책을 채택하지 않는다. 근거: admission/EDF 분리 https://docs.kernel.org/scheduler/sched-deadline.html ; expiry/shortage 공동 목적 https://doi.org/10.1111/poms.13795 ; CP/LP https://doi.org/10.32604/cmes.2026.076245 .

### 9.2 분포 이동과 보정의 세 데이터 집합

- Train: 고정 개발 제품 믹스·가동률·운반·고장·처분 시나리오로 surrogate/ADP/정책을 학습.
- Calibration: 훈련과 독립인 시드/코호트에서 위험 예측의 quantile, threshold를 고정. 같은 시드와 설비 고장을 공유한 수백 로트를 독립 calibration 사례로 부풀리지 않는다. run/독립 시나리오 또는 그룹 단위 보정의 목표를 명시한다.
- Final test: 개발 및 보정에서 제외한 제품 믹스 전체, 신규 비율/경로 및 자격·병목·AMHS 운반 변동. 최종 시험 후 임계값을 조정하면 새로운 test가 필요하다. 저부하만 통과하고 높은 부하에서 실패하는 결과를 평균으로 가리지 않는다.

모든 정책 팔은 공통 수요/초기 WIP/외생 고장/PM을 동일 seed pair에서 유지한다. 재작업으로 추가 발생한 설비 작업은 내생 변화이므로 동일 횟수로 강제하지 않는다. 난수 키를 외생 사건/로트/방문/시도에 안정적으로 매핑하는 방식을 권고한다. shift 대응 근거 https://doi.org/10.1214/23-AOS2276 ; https://proceedings.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf ; 일반화 https://arxiv.org/abs/2206.04423 .

### 9.3 분모, 비용, 예측 보정

| 지표 | 정의 | 해석 |
|---|---|---|
| 첫 시도 만료 | fixed offered cohort의 최초 링크 위반 로트 수 / 대상 offered 로트 수 | 미방출·censored 수를 동시에 보고 |
| link 위반율 | 판정 가능 link attempt 위반 수 / 판정 가능 attempt 수 | 재작업이 분모를 늘릴 수 있으므로 별도 보조 |
| released risk | 방출된 코호트의 관측된 위반 수 / 관측된 released 수 | 선택 효과 및 관측창 설명 |
| 좋은 산출 | final good wafer / offered wafer, 또는 good wafer/h | safe wait 포함한 총 지연·부족과 함께 |
| 재작업 | 재작업 attempt·wafer 및 추가 machine-h, 검사·인력시간 | 비용/용량에 귀속, scrap과 구분 |
| 폐기 | scrap wafer/offered wafer | 최초 offered 수량 보존 |
| 보류 부담 | safe wait 및 engineering hold의 wafer·h, 종료 미출고 | 품질 hold와 운영 gate 분리 |
| 예측 precision/recall | TP/(TP+FP), TP/(TP+FN) | 2024 산업 예시와 같이 모두 필요 |
| 확률 보정 | Brier score \(n^{-1}\sum_j(\widehat p_j-v_j)^2\), bin별 관측율/예측율 | v는 위반 0/1, n은 명시한 평가 사례; 실제 경제성은 별도 |
| 상단 coverage | \(n^{-1}\sum_j 1(T_j\le U_j)\) | 전체 및 믹스별, 불확실/미관측을 별도 |
| J 및 J/good | 완전 비용 및 양품당 비용 | good=0이면 나눗셈 불가 표시 |

각 정의는 우리 실험 계약이다. 분류 지표의 외부 근거 https://informs-sim.org/wsc24papers/con249.pdf ; 보정 https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf ; 부족/폐기 https://doi.org/10.1111/poms.13795 . 초기 WIP를 포함하고 신규 도착·양품·폐기·미방출·진행중 수량의 보존을 확인한다.

### 9.4 드문 위반을 평가할 수 있는 반복 수

합성 통계 검산: 독립 Bernoulli 사례 n개에서 관측 위반이 0회일 때, 정확한 단측 \(1-\delta\) 상한은

$$ p_U=1-\delta^{1/n}. $$

이는 \(P(0|p)=(1-p)^n\)을 δ로 놓아 도출한다. 예로 δ=0.05에서 상한을 1% 이하로 내리려면 \(n\ge\ln(0.05)/\ln(0.99)\), 올림 299개의 독립 사례가 필요하다. 0.1% 이하라면 2995개다. 동일 run의 수백 링크는 독립 사례가 아닐 수 있으며, 이 식을 그대로 run 내 로트에 적용하지 않는다. 이 수치는 실제 팹 목표를 정한 것이 아니라 독립 표본에서 zero violation이 얼마나 약한 증거가 될 수 있는지를 보여주는 계산 예시다. 실제 반복 수는 paired variance 및 의미 있는 효과 크기로 pilot에서 산정한다. 통계적 보정의 교환 가능성/가정 출처 https://doi.org/10.1214/23-AOS2276 .

### 9.5 채택/기각 계약

동일 holdout mix m의 짝 s에서 정책 P와 A를 비교한다.

$$ d_V=V_A-V_P,\quad d_G=TH_{good,P}-TH_{good,A},\quad d_J=J_P-J_A,\quad d_T=CT_P-CT_A. $$

V는 고정 코호트 위반 지표, G는 양품/h, J는 비용, CT는 offered 도착→양품 시간(미완료는 censored 및 backlog 지표). 개선 한계 ε_V와 비열등 한계 δ_G,δ_J,δ_T는 사전에 정의한다. 실제 허용 한계 not found. 독립 seed pair의 차이를 통계 단위로 사용하고, paired CI 또는 적절한 짝 단위 재표본화로 방향과 불확실성을 보고한다. 여러 중요 제품 믹스의 결과를 숨기지 않는다.

| 판정 | 통과 조건(사전 고정 한계) |
|---|---|
| 위반 감소 | \(LCB(d_V)>\epsilon_V\); 미방출 또는 미판정 분모 조작으로 설명되지 않음 |
| 양품 처리량 | \(LCB(d_G)\ge-\delta_G\) |
| 경제성 | \(UCB(d_J)\le\delta_J\); 순비용 절감 목표라면 UCB<0 |
| 전체 지연 | \(UCB(d_T)\le\delta_T\), 미출고/backlog와 정시율도 함께 통과 |
| 처분 피드백 | mode 1에서 hold, 재작업의 공유 용량, scrap 및 terminal 비용 반영 후에도 위 조건이 성립 |
| 분포 이동 | 보류 제품 믹스별 허용 범위, 예측 보정과 기권율/오탐 비용을 함께 검증 |

특히 다음은 기각 또는 채택 보류이다. (i) FIFO 대비 위반이 줄어도 rework/capacity를 켜면 경제·양품·위반 개선이 사라진다. (ii) hold로 수요를 숨긴다. (iii) 개발 믹스만 성능이 좋다. (iv) 사양을 완화하거나 미승인 재작업으로 성능을 만든다. (v) 위험을 줄이는 효과의 신뢰구간이 사전 기준을 확인하지 못한다(이 경우 효과 없음의 증명이라기보다 불확실). (vi) 예측기의 coverage가 유지되더라도 폐루프 위반이나 비용을 개선하지 못한다. (vii) 위험 예측이 좋은데 평가 시간이 예산을 넘겨 실제 행동에 사용할 수 없다. 이 모두는 본 연구의 제안 계약이며 실험 결과는 **not found**. 근거: https://informs-sim.org/wsc24papers/con249.pdf ; https://doi.org/10.1111/poms.13795 ; https://doi.org/10.1214/23-AOS2276 ; https://doi.org/10.32604/cmes.2026.076245 .

### 9.6 추가 단위/변형 테스트(합성)

| 시험 | 예상 결과 |
|---|---|
| FIFO≠FEFO | 앞서 든 A/B 예처럼 절대 마감이 뒤집히면 서로 다른 순위 |
| admission 필요조건 | 필수 용량이 알려진 최선 가용량보다 크면 release 후보 제외 |
| batch 호환 | 함께 처리 불가한 로트를 한 배치로 묶은 허위 certificate는 기각 |
| 계획 무효화 | 예약 뒤 실제 PM/고장이 생기면 재계획; 원래 마감 삭제 금지 |
| expiry vs hold | 일반 hold 중 시간 경과, 환경 검증 없이 시계 정지 불가 |
| rework accounting | 방문률 증가에 따른 다음 일반 로트의 지연을 실제로 발생시킴 |
| unknown spec | 연구용 값만 있을 때 approved 사양으로 표시하거나 특채하지 않음 |
| risk selection | 보정 데이터 전체 vs 방출 데이터의 분모와 coverage 구분 |
| shift | held-out mix에서 예측 상단 실패 증가 시 경고/재보정 제안; 규정 변경 없음 |
| never release | 위반 수만 적어도 good output/미출고/비용에 의해 기각 |
| economic double-count | 직접 재작업비와 기존 가공비 중복 여부, throughput 손실의 기회비용 중복 여부 검산 |

이 시험은 우리가 추가하는 모델 계약이며 문헌 수치나 실행 결과가 아니다. 관련 근거는 각 절의 출처를 따른다.

## 10. 2021–2026 동향 정리, 근거 수준 및 남은 공백

| 연도 | 대표 자료(저자/venue) | 변화 및 이식 가능성 | 확인 수준 |
|---|---|---|---|
| 2021 | Gibbs, Candès, NeurIPS 34, Adaptive Conformal Inference | 변동 데이터에서 장기 coverage 적응; 상태/제품 이동 알림 | 원문 식/이미지 https://proceedings.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf |
| 2022 | Abouee-Mehrizi, Mirjalili, Sarhangian, POM 31(10) | 잔여수명 불확실성, 폐기·부족 비용, 표본 외 검증 | 출판사 초록 https://doi.org/10.1111/poms.13795 |
| 2022 | Micheli, Summers, Lygeros, IEEE CDC | 데이터 기반 robust MPC/CVaR, 재계획 개념 | 기관/출판사 초록 https://doi.org/10.1109/CDC51059.2022.9992469 |
| 2022 | Huang, Ontañón, FLAIRS 35 | 무효 행동 마스킹 | 학회 초록 https://doi.org/10.32473/flairs.v35i.130584 |
| 2022 | Iklassov, Medvedev, Solozabal, Takac, arXiv | 일반화 중심 dispatch 학습 | preprint https://arxiv.org/abs/2206.04423 |
| 2023 | Barber, Candès, Ramdas, Tibshirani, Annals of Statistics 51(2) | 교환 가능성 이탈과 가중 보정 | 저자 원고/저널 서지 https://doi.org/10.1214/23-AOS2276 |
| 2023 | Dillon et al., EJOR 310(2) | 분산 혈소판 재고 확률계획 | 출판사 초록 https://doi.org/10.1016/j.ejor.2023.03.007 |
| 2024 | Chen, Kuhn, Wiesemann, Operations Research 72(1) | 데이터 기반 분포강건 확률제약 | 출판사 서지 https://doi.org/10.1287/opre.2022.2330 |
| 2024 | Dai et al., Chinese Journal of Chemical Engineering 69 | 원유 일정의 Wasserstein 강건 확률제약 | 출판사 초록 https://doi.org/10.1016/j.cjche.2023.12.007 |
| 2024 | Angelopoulos, Bates, Fisch, Lei, Schuster, ICLR | bounded monotone loss의 conformal risk control | 원문 식/이미지 https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf |
| 2024 | May, Kiefer, Lanza, WSC | 지식 그래프 DES rollout, 산업 ex-post 오탐/감지 검증 | 원문 및 Table 1 이미지 https://informs-sim.org/wsc24papers/con249.pdf |
| 2025 | ICH Q1 Step 2 draft | 중간체의 환경 및 누적 보류시간 검증 | 공식 초안 p.39 이미지 https://database.ich.org/sites/default/files/ICH_Q1EWG_Step2_Draft_Guideline_2025_0411.pdf |
| 2025 online / 2026 issue | Abouee-Mehrizi, Mirjalili, Sarhangian, IJOC 38(1) | decision-dependent shelf life의 ADP 및 공개 소프트웨어 | 초록, README https://doi.org/10.1287/ijoc.2023.0245 ; https://github.com/INFORMSJoC/2023.0245 |
| 2026 | Kim, Choi, Moon, Lee, Lee, Pinedo, EJOR 331(3) | 철강 기다림/연속처리의 CP 기반 이웃 탐색 | 출판사 초록 https://doi.org/10.1016/j.ejor.2025.11.023 |
| 2026 | Chen, Qiao, Zhang, Liu, Shao, Zhan, CMES 147(1) | 실제 파라미터 기반 합성 확산 스케줄링, DBSA+LP+regrouping | 공개 전문 HTML https://doi.org/10.32604/cmes.2026.076245 |

조사의 한계 및 연구자가 선택한 범위: 제약이 비슷한 의약품·식품·혈액·실시간 OS·철강·확률제어·ML을 중심으로 선정했다. 각 분야의 포괄적인 체계적 문헌고찰이나 모든 2026년 결과의 완전 수집을 주장하지 않는다. 일부 출판사 전문 접근이 제한되어 초록의 내용만 사용했다(혈소판 2022/2025, 철강 2026, MPC/원유 DRO 등). Food Code는 공식 PDF 텍스트로 확인했으며 스크린샷은 해당 조항 페이지와 일치하지 않아 시각 검증으로 간주하지 않는다. ICH 초안, May의 분류표, ICLR 공식, Gibbs의 식은 원문 스크린샷 확인. 2026 Chen 논문의 공개 HTML 및 방법·실험 단락을 읽었으나 개별 표 이미지의 QTL 원자료는 확인하지 못했다. 공개 원시 팹 trace, 실제 승인 Q-time·재작업 및 경제계수, 최종 holdout 결과, TAKT 실행 및 속도 개선 측정은 not found. 기존 일반 서베이의 원본 파일을 수정하지 않았고 이번 작업은 새로운 관점의 설계·실험 계약 제안이다.

## 11. 최종 요약표 — 이 관점이 우리 사례에서 바꾸는 것 → 출처

| TAKT/AMS에서 바꿀 것 | 근거 원문 URL |
|---|---|
| Q-time을 승인된 시간·환경·품질 명세로 관리하고 hold, reprocess/rework, scrap 권한을 독립시킨다. 정책의 위험 임계값은 사양과 분리한다. | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q7a-good-manufacturing-practice-guidance-active-pharmaceutical-ingredients ; https://database.ich.org/sites/default/files/ICH_Q1EWG_Step2_Draft_Guideline_2025_0411.pdf |
| FIFO와 FEFO를 구분하고 잔여 수명·폐기뿐 아니라 미충족 수요, 양품 처리량까지 함께 계산한다. | https://doi.org/10.1111/poms.13795 ; https://doi.org/10.1016/j.ejor.2023.03.007 |
| release admission과 dispatch를 별도 레버로 두고, 필수 시간 창의 용량 필요조건으로 불가능 후보를 제거한다. | https://docs.kernel.org/scheduler/sched-deadline.html |
| 후속 배치·예약 후보는 작은 CP/LP로 검사하고 불가능하면 재구성한다. 고장 후 재계획하며 hard guarantee를 과장하지 않는다. | https://doi.org/10.1016/j.ejor.2025.11.023 ; https://doi.org/10.32604/cmes.2026.076245 |
| 분포강건 위험/예측 상단을 사용하되 가정·보정·폐루프 위험을 분리한다. | https://doi.org/10.1109/CDC51059.2022.9992469 ; https://doi.org/10.1287/opre.2022.2330 ; https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf |
| 오탐의 기회비용·보류시간·재평가를 측정한다. ex-post 67% 감지를 실제 생산 개선율로 쓰지 않는다. | https://informs-sim.org/wsc24papers/con249.pdf |
| 무효 행동은 마스킹, 유효 후보의 가치는 오프라인 ADP/surrogate로 정렬하고 소수의 정밀 평가를 수행한다. | https://doi.org/10.32473/flairs.v35i.130584 ; https://doi.org/10.1287/ijoc.2023.0245 |
| 보류 믹스에서 보정, 실제 위반, 비용·처리량을 따로 검증하며 재작업·공유 용량을 켜면 개선이 사라지는 정책은 채택하지 않는다. | https://doi.org/10.1214/23-AOS2276 ; https://proceedings.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf ; https://arxiv.org/abs/2206.04423 ; https://informs-sim.org/wsc24papers/con249.pdf ; https://doi.org/10.1111/poms.13795 |
