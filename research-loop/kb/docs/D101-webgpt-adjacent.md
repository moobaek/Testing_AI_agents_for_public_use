---
id: D101-webgpt-adjacent
question_id: D101
domain: development-management
source: webgpt-adjacent
title: 유지보수 변경에서 다시 검토할 개발 단계 고르기
origin: platform_all/factory_automation_mvp_web/claude/vcca-two-modes-design-20261127.md — 기존 제품에 초기 개발 흐름을 반복 실행
---
# D101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D101 연구보고서 — 변경 후 선택적 재검증: 이웃 분야의 위험 기반 보증, 증분 감사, 정보가치와 통계적 위험 제어

- 조사 기준일: 2026-11-29 (한국 시간).
- 조사 범위: 2021–2026년의 발전을 중심으로, 의료기기·제약 제조·금융 모델 위험관리·구조물 유지보수·데이터베이스·통계적 학습·살아 있는 체계적 문헌고찰에서 유사 문제를 다루는 방법을 검토한다. 필요할 때만 선행 개념을 사용한다.
- 조사 방식: 일반 웹 검색, 원 논문 공개본·제정기관 원문·공식 문서·공개 저장소 변경 이력 확인. Deep Research 미사용.
- 선행 보고서 확인: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D101/webgpt.md (master에서 읽은 파일의 blob SHA: 735cf73abac45b0afc6be9327f96ad02619cd8b4). 안전한 회귀 테스트 선택, Bazel, W3C PROV, NASA, SLSA, ADR/RecovAr, SEOSS, Defects4J, SWE-bench, TravisTorrent와 Django #30257 등의 설명은 선행 보고서에 맡긴다. 이하에서는 그 기반을 전제로 새 관점에서 달라지는 결정 규칙을 다룬다.
- 표기: [확립] 명시된 가정 아래 수학적으로 성립하거나 공식 문서에서 직접 확인되는 원칙. [실무] 특정 산업의 지침·운영 설계. [실증] 특정 데이터와 조건에서 관측된 결과. [제안] D101 적용을 위해 새로 구성한 규칙 또는 실험 설계. [미확립] 일반화 또는 적용이 입증되지 않음. not found = 이 조사에서 요청한 증거를 확인하지 못함. 규제기관 지침 자체를 보편 법적 의무로 간주하지 않는다.

## 0. 요약 — 선택적 재검증을 단순한 도달성 문제가 아니라 제한된 보증의 재사용 문제로 바꾼다

**판정: 조건부 채택.** 보수적 영향 그래프는 유지하되, 재검증 선택을 다음 네 단계로 분리한다.

1. 허용된 변경 범위와 적용 맥락을 점검한다. 변경 종류·용도·위험·전제의 변화가 사전 허용 범위를 벗어나면 전체 관련 보증을 다시 평가한다.
2. 직접 및 전이 영향과 출처 상태를 정확하게 증분 계산한다. 이것은 어떤 증거를 다시 볼지 결정하는 계산이며, 물리·기능적 타당성의 증명과 다르다.
3. 변경으로 영향을 받은 영역 내부에서 검사·근거 확인의 순서를 정보가치로 정한다. 위험도가 높거나 필수 검증이면 비용 최적화 대상에서 제외한다.
4. 확률적으로 일부 비필수 검사를 생략하려면 별도 보류 평가와 통계적 위험 제어를 요구한다. 운영 분포 변화와 근거 누락에 대한 중단 장치가 필요하다.

의료기기의 2025년 FDA PCCP 지침은 사전 계획한 변경, 검증·검토 프로토콜 및 영향 평가를 묶는다. 2023년 FDA 모델 신뢰성 지침은 사용 맥락과 모델 의존도·잘못된 결정의 결과를 구별한다. 금융의 2026년 개정 모델 위험 지침은 공유 데이터와 가정에서 생기는 상호의존 위험 및 독립적 검토를 강조한다. 구조물 검사 분야는 관측 결과가 후속 조치를 어떻게 바꾸는지 가치로 평가한다. 증분 뷰 유지와 위험제어 예측은 각각 계산의 정확성과 관측 표본에 근거한 제한적 위험 보장을 제공한다. 이들 원리를 한 시스템으로 합친 D101의 성능은 아직 입증되지 않았다.
출처: https://www.fda.gov/media/166704/download ; https://www.fda.gov/media/154985/download ; https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm ; https://doi.org/10.1016/j.ress.2021.107891 ; https://arxiv.org/abs/2203.16684 ; https://arxiv.org/abs/2208.02814

| 관점 | 가져올 것 | 가져오지 말 것 |
|---|---|---|
| 의료기기·제조 보증 | 사전 승인된 변경 범위, 변경별·누적 영향 평가, 사용 맥락별 신뢰성 목표 | 규제 승인을 받았다는 주장, 허용 범위 내라면 검사 생략 가능하다는 해석 |
| 금융 모델 위험 | 공통 입력·가정으로 인한 집단 위험, 독립적 이의 제기 | 은행 지침이 에이전트 자체에 적용된다는 주장 |
| 구조물 검사·OR | 결과가 실제 행동을 바꾸는지에 따른 정보가치 | 피로 균열·열화율을 소프트웨어 증거의 수명으로 대입 |
| 데이터베이스 | 변경·삭제를 포함한 정확한 증분 뷰 계산, 전수 계산과의 대조 | 저장된 그래프가 완전하다는 가정, 계산 동일성을 제품 타당성과 동일시 |
| 통계·ML | 사전 설정한 위험 목표와 독립 보정, 선택적 답변과 보류 | 평균적 위험 보장을 개별 결정의 무오류 보장으로 확대 |
| 살아 있는 문헌고찰 | 새 근거·정정·철회를 감시하고 영향 있는 주장만 갱신 | 모든 기술 근거에 동일한 만료일 부여 |

각 행의 근거: 의료기기 https://www.fda.gov/media/166704/download ; https://www.fda.gov/media/154985/download ; 금융 https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm ; 구조물 https://doi.org/10.1016/j.ress.2021.107891 ; 데이터베이스 https://arxiv.org/abs/2203.16684 ; 통계 https://arxiv.org/abs/2208.02814 ; 문헌고찰 https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-iv

**핵심 미발견 사항:** 요구사항·테스트·검토 결정·게시 산출물 전 유형에 대한 실제 영향 정답 집합과 근거 현재성 및 사람 검토시간을 함께 제공하는 공개 평가 자료는 not found. 이웃 분야가 보고한 효과 수치를 D101의 예상 절감률로 옮길 근거도 not found. 따라서 수치가 있는 연구는 해당 연구 자체의 관측 단위와 분모로만 보고한다.

## 1. (a) 관측 단위와 결정 시점 — 검사할 대상보다 보증할 주장을 먼저 정한다

### 1.1 가정 및 용어

[제안] 하나의 변경은 고정된 기준선 b0에서 후보 기준선 b1로 이동하는 사건이다. 기준선은 Git 커밋과 외부 의존성·환경·데이터·모델·판정 정책의 불변 manifest를 포함한다. 산출물은 논리 ID를 유지하고 버전을 별도로 식별한다. 프로젝트의 실제 스키마나 운영 성능은 확인하지 않았으며 다음은 설계 제안이다.

| 기호 | 조작적 정의 | 단위 |
|---|---|---|
| c, t_c | 변경 사건과 검토 대상 후보를 고정한 결정 시각 | ID, UTC |
| U_c | 변경 시점에 적격인 기존 및 새 산출물의 전체 목록 | 중복 제거한 논리 ID 수 |
| q | 보증할 주장: 요구·계약·시험 적합성·결정 이유·게시 승인 등의 한 단위 | 주장 ID |
| K_q | 주장 q에 필요한 사용 맥락, 전제, 허용 오차, 검증 계약 | 구조화된 조건 집합 |
| X_c | 실제 영향과 증거 부적격 여부를 나타내는 잠재 상태 | 유한 상태 또는 벡터 |
| I_c^* | 독립 판정으로 재검증 필요성이 확인된 산출물 | ID 집합 |
| S_c | 해당 방법이 적합성을 다시 검증하거나 검증된 승계 조건을 확인한 산출물 | ID 집합 |
| F_c | 결정 시점까지 접근 가능한 정보 | 버전·시각이 고정된 정보 집합 |
| a | 조치: 기존 증거 승계, 부분 검사, 전수 재검증, 보류 등 | 범주 |
| H_c | 변경당 실제 사람이 투입한 활동시간 합계 | 사람·분/변경 |

실제 영향에는 내용 변경뿐 아니라 종전 증거가 새 맥락에서 유효한지 다시 확인해야 하는 경우도 포함한다. 테스트가 최종적으로 같은 결과를 내더라도 재검증 필요성이 있었을 수 있다. 선택 대상에는 기계적으로 검사 가능한 증명서 확인을 포함할 수 있으나, 단순히 연결을 조회한 것을 적합성 확인으로 세지 않는다.

정보의 시점은 다음처럼 분리한다.

- 선택 시점 t_c: 변경 제안·고정 diff·그때까지 존재한 요구와 테스트, 알려진 의존 그래프, 실행환경 명세, 사전에 승인된 허용 범위만 사용한다. 후보 검증 결과와 이후 리뷰·후속 패치는 선택의 정답으로만 사용한다.
- 순차 검사 시점: 최초 선택과 별도로, 새 검사가 실제로 관측된 뒤에만 그 결과를 이용한 다음 조치를 허용한다. 사후에 전체 결과를 읽고 최초 선택이 성공했다고 기록하지 않는다.
- 감사 시점: 과거 결정 당시의 기록 복원과 현재에도 유효한지의 판정을 별개로 한다. 그 이후 새로 얻은 근거는 당시 결정의 원근거로 소급하지 않는다.

관련 원리: FDA의 사용 맥락과 사전 신뢰성 목표, POMDP에서 관측 후 믿음 상태의 갱신. 출처: https://www.fda.gov/media/154985/download ; https://doi.org/10.1016/j.strusafe.2021.102140

### 1.2 의료 모델의 context of use (COU)를 주장 단위에 적용

[실무] FDA, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions (2023년 11월 17일 최종 지침), 특히 V–VI절은 질문, 사용 맥락, 모델 위험, 확보할 신뢰성 증거와 기존 증거의 적절성, 사후 평가를 연결한다. 모델 위험은 모델이 의사결정에 얼마나 큰 영향을 주는가와 잘못된 결정의 결과를 함께 고려한다. 근거의 적절성은 모델의 용도에 상대적이다. 이 지침의 직접 범위는 물리 기반 계산모델 등이며, 일반적인 독립 통계 모델·ML의 보편 보증 절차로 읽어서는 안 된다. FDA가 인용하는 ASME V&V 40-2018의 전문 독립 확인: not found.
출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/media/154985/download

[제안] D101에서는 주장마다 적용 맥락을 명시한다. 예를 들어 같은 시뮬레이션 결과라도 화면 표시 데모, 회귀 시험, 실제 운용 비용 예측의 보증 수준이 서로 다르다는 가정을 둔다. 기존 증거를 그대로 승계하려면 적어도

$$
D_q^{\mathrm{new}}\subseteq D_e^{\mathrm{validated}},\qquad
K_q^{\mathrm{new}}\preceq K_e^{\mathrm{validated}}
$$

가 성립해야 한다. 여기서 D는 입력·조건·대상·버전 조합의 집합, K는 허용오차·검증 엄밀성·위험 분류 등 조건이며, \preceq 는 기존 검증이 새 요구를 충족한다는 프로젝트 정의의 부분순서다. 단위는 집합 또는 범주이고 숫자 비교를 강제하지 않는다. 위 조건은 필요조건이지 충분조건이 아니다. 독립적으로 확인한 입력 동등성, 출처의 무결성, 검사 방법의 적절성, 공유 전제의 보존이 별도로 필요하다.

예를 들어 물리 엔진의 허용 오차가 동일해도 새 사용 목적이 제어 의사결정이면 이전 데모의 증거를 그대로 승격할 수 없다. 반대로 소스가 수정되었다는 이유만으로 검증 범위와 무관한 주장까지 반드시 다시 실험해야 한다고 결론 내릴 수도 없다. 어떤 변경이 관련성을 깨뜨리는지 확인하는 규칙이 필요하다. 이는 FDA COU 원리의 D101 전용 확장이다.
출처: https://www.fda.gov/media/154985/download

### 1.3 무엇을 다시 검증하는가: 변경 계약과 누적 효과

[실무] FDA, Marketing Submission Recommendations for a Predetermined Change Control Plan for Artificial Intelligence-Enabled Device Software Functions (최초 2024년 12월 최종 지침, 2025년 8월 18일 개정)는 PCCP에 계획한 변경의 설명, 변경 구현 및 검증·밸리데이션 프로토콜, 영향 평가를 요구하는 접근을 권고한다. 승인된 PCCP 안의 변경은 해당 조건에 따라 변경마다 별도 시판 전 제출을 피할 수 있지만, 실제 성능 검증이나 위험 평가를 생략하라는 뜻이 아니다. 영향 평가는 각 변경과 누적·상호작용 효과를 다룬다.
출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence ; https://www.fda.gov/media/166704/download ; https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/predetermined-change-control-plans

[제안] 변경계약 M을 사전에 승인한다.

$$
M=(\mathcal{C},\mathcal{D},\mathcal{K},V_{\mathrm{required}},g,\tau)
$$

- \mathcal{C}: 허용된 변경 종류.
- \mathcal{D}: 허용된 용도·입력·환경의 범위.
- \mathcal{K}: 허용된 위험·오차·검증 수준.
- V_required: 필수 검증 항목 집합.
- g: 누적 변경을 포함하여 허용 여부를 판정하는 결정 규칙.
- \tau: 변경계약 버전 또는 명시적인 유효 기간. 모든 근거에 공통 TTL을 강제하지 않는다.

$$
\mathrm{eligible}(c,M)=
\mathbf1\{c\in\mathcal C,\ D_{b1}\subseteq\mathcal D,\
K_{b1}\preceq\mathcal K,\ g(b_{\mathrm{anchor}},b_1)=1\}.
$$

b_anchor는 마지막 독립 전수 확인 또는 계약 승인을 받은 기준선이다. g는 현재 변경 한 건만 보지 않고 앵커 이후의 누적 효과와 공유 전제의 변화를 확인한다. 반환값 0은 계약 밖이거나 입증 부족을 뜻하며, 미확인 상태는 통과로 처리하지 않는다.

이 규칙은 제품의 기존 판정이 바뀌지 않았는지만 비교하는 대신, 판정을 승계할 수 있는 조건을 먼저 검토하게 한다. 허용된 변경 범위 밖이면 전수 또는 상위 범위로 확대하고, 계약 내에서도 필수 검증을 실행한다. 개별 변경의 허용 여부를 합산한다고 전체 안전성이 보장되지는 않는다.
근거: https://www.fda.gov/media/166704/download

## 2. (b) 이웃 산업의 방법과 D101에 전이할 수식

### 2.1 제조 품질 보증: 위험을 파일이 아니라 의도된 사용 기능에 부여

[실무] FDA, Computer Software Assurance for Production and Quality Management System Software, 2026년 2월 3일 최종 지침(2025년 9월 최종 지침을 대체)은 생산 및 품질관리 시스템의 소프트웨어에서 의도된 사용, 해당 사용에 따른 공정 위험, 필요한 보증 활동과 객관적 증거를 연결한다. 기존 보증 자료를 활용할 수 있으며, 위험에 맞는 활동의 엄밀성을 선택한다. 지침의 제조·품질 사례는 방법 설명이며 효과를 계량한 통제 실험이 아니다.
출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software ; https://www.fda.gov/media/188844/download

[실무] ICH Q9(R1) Quality Risk Management의 2023년 개정 지침도 위험 평가에서 주관성 관리와 위험에 비례한 형식성, 명확한 위험 기반 결정을 다룬다. ICH Q12의 제품 생애주기 변경관리도 관련 선행 맥락이나, 이를 D101의 구체 규칙으로 강제하지 않는다.
출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q9r1-quality-risk-management ; https://www.ema.europa.eu/en/scientific-guidelines/ich-q12-technical-regulatory-considerations-pharmaceutical-product-lifecycle-management

[제안] 위험 분류 단위를 파일 → 기능·보증 주장으로 이동한다. 하나의 공용 계산 함수가 보고서의 표시와 승인 판단 양쪽에 쓰이면 해당 기능별 영향 경로를 따로 확인한다.

| 구분 | 예시(가상) | D101 조치 |
|---|---|---|
| 필수 보증 | 안전·보안·금액 계산·대외 공개 허용의 결정적 전제 | 항상 검증, 생략의 위험 보정 대상 제외 |
| 중요 보증 | 모델 설정, 시험 오라클, 성능 판정 | 변경 범위와 공유 전제 확인, 필요한 독립 비교 |
| 낮은 위험 | 의미·계약에 영향 없는 표시 변경 | 동등성 증명 확인 후 기존 증거 승계 후보 |
| 미확인 | 도구 버전, 외부 자료, 간선 누락, 용도 불명 | 안전한 재검증 범위 확대 또는 승인 보류 |

수준 수와 경계는 D101이 정해야 한다. 위 표의 항목을 FDA가 소프트웨어 일반에 의무화했다는 의미가 아니다. 제조 CSA를 적용한 개발 변경당 사람·분 절감률 또는 누락률의 공개 대조 시험: not found.

### 2.2 금융 모델 위험: 공통 원인과 독립적 도전

[실무] 미국 연방준비제도·OCC·FDIC, Revised Guidance on Model Risk Management, 2026년 4월 17일(SR 26-2, OCC Bulletin 2026-13)은 모델 자체의 위험뿐 아니라 집단·상호의존 위험을 고려하고, 모델 위험과 중요성에 비례한 검증·감시·독립적 검토를 강조한다. 공유 데이터와 가정에 의존하는 여러 모델은 함께 영향을 받을 수 있다. 중요한 범위 제한: 해당 지침은 생성형·에이전트형 AI 모델을 적용 범위에서 제외한다. D101의 에이전트 자체에 지침이 직접 적용된다는 주장은 하지 않는다.
출처: https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm ; https://www.occ.treas.gov/news-issuances/bulletins/2026/bulletin-2026-13.html

[제안] 동일 모델·공용 설정·근거 출처·실험 오라클·판정 계약·프롬프트가 여러 산출물에서 공통 사용되면 그래프에 별도의 공유 전제 노드를 만든다. 단지 팀이나 주제별로 독립이라는 가정을 두지 않는다.

각 주장 i의 잘못된 승계 지시자 Y_i \in {0,1}, 단일 실패 손실 w_i (원, 사람·분 상당, 또는 별도의 위험 점수)를 정한다. 단순 가법 손실의 기댓값과 분산은 다음처럼 직접 전개된다.

$$
L=\sum_i w_iY_i,\quad
E[L]=\sum_i w_iP(Y_i=1),
$$

$$
\operatorname{Var}(L)=\sum_i w_i^2\operatorname{Var}(Y_i)
+2\sum_{i<j}w_iw_j\operatorname{Cov}(Y_i,Y_j).
$$

E[L]의 단위는 w와 같으며 분산은 그 제곱 단위다. 공통 원인 때문에 오류가 상관되면 가법 기대손실에도 불구하고 꼬리위험 및 여러 건 동시 실패의 양상이 변한다. 상호작용 손실이 있다면 L 자체도 비가법으로 수정한다. 이 식은 금융 지침에 나온 보정 계수를 옮긴 것이 아니라 공유 위험의 수학적 예시다. 실제 공분산과 꼬리위험 추정값: not found.

독립적 도전(effective challenge)의 D101 대응은 같은 에이전트가 자기 추출 그래프와 자기 승인 이유만으로 정답을 만들지 않도록 하는 것이다. 실패 사례에서 다른 검토자가 원문을 재확인하고, 그래프에 없는 경로를 찾는다. 한 사람 개발 환경에서는 시간차 검토·독립 검사기·고정 검증 계약·독립 데이터가 대안 후보가 될 수 있으나, 조직상 독립 검토와 동등하다는 증거는 not found.
근거: https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm

### 2.3 구조물 검사와 운영과학: 영향 후보에서 정보가치로 검사 순서를 고른다

[실증/방법] Bismut, E. & Straub, D. (2021), Optimal adaptive inspection and maintenance planning for deteriorating structural systems, Reliability Engineering & System Safety 215, 107891. 여러 구성요소가 상호의존하는 구조물의 피로 열화 사례를 대상으로, 관측 후 갱신하는 적응형 검사·유지보수 계획과 정보가치 기반의 검사 대상 선택을 제안한다. 구조물의 검사 결과가 이후 유지보수 결정과 위험 비용을 바꾼다는 설정이다.
출처: https://doi.org/10.1016/j.ress.2021.107891 ; https://portal.fis.tum.de/en/publications/optimal-adaptive-inspection-and-maintenance-planning-for-deterior/

[실증/방법] Morato, P. G., Papakonstantinou, K. G., Andriotis, C. P., Nielsen, J. S. & Rigo, P. (2022), Optimal inspection and maintenance planning for deteriorating structural components through dynamic Bayesian networks and Markov decision processes, Structural Safety 94, 102140. 동적 베이지안 네트워크와 부분관측 마르코프 의사결정과정(POMDP)을 사용해 피로 열화 구성요소의 관측·검사·정비 정책을 비교한다. 2020년 공개 사전본과 2022년 저널 출판을 구분한다.
출처: https://doi.org/10.1016/j.strusafe.2021.102140 ; https://arxiv.org/abs/2009.04547

[실증/방법] Yuan, X., Higo, Y. & Pandey, M. D. (2021), 정보가치에 기초한 열화 시스템의 검사·유지보수 연구, Reliability Engineering & System Safety 216, 107912. 확률적 열화와 관측 정보를 유지보수 의사결정의 경제적 가치와 연결한다. 개별 구성요소별 정보를 단순 독립으로 취급할 수 없는 상황이 전이 관점에서 중요하다.
출처: https://doi.org/10.1016/j.ress.2021.107912

[확립: 주어진 확률·비용 모형 내 의사결정 계산] 검사 j의 관측을 Y_j, 실제 상태 X, 기존 정보 \mathcal F, 조치 a, 손실 함수 \ell(a,X), 검사 비용 k_j라 한다. 한 단계 정보의 순가치를 D101에서 다음으로 정의한다.

$$
\mathrm{NVOI}(j\mid\mathcal F)=
\min_{a\in\mathcal A}E[\ell(a,X)\mid\mathcal F]
-E_{Y_j\mid\mathcal F}\left[
\min_{a\in\mathcal A}E[\ell(a,X)\mid\mathcal F,Y_j]
\right]-k_j.
$$

- 첫 항: 검사를 하지 않을 때의 최적 기대손실.
- 둘째 항: 검사 결과에 따라 조치를 선택할 때의 기대손실.
- k_j: 검사 실행·검토·기회비용.
- 세 항 모두 동일한 비용 단위를 사용한다. 원/변경이나 환산된 사람·분/변경으로 통일하되, 서로 다른 단위를 임의 합산하지 않는다.
- 검사 후에 원래 조치를 여전히 선택할 수 있고 관측의 해석 비용 등이 반영된 모델에서는 순비용을 빼기 전 정보의 기대가치가 음수가 될 이유가 없다. 검사를 실제로 실행해야 할지는 비용과 제약에 달려 있다.

[제안] 그래프 내에서 후보 검사의 순서를 정보가치로 우선순위화한다. 예컨대 하나의 공용 계약 테스트가 여러 하위 승인 판단을 바꿀 가능성이 있으면, 각각의 보고서를 따로 읽는 것보다 먼저 그 테스트를 고려할 수 있다. 다만 필수 검증을 하지 않는 선택을 \mathcal A 에 넣지 않는다. 확률과 비용이 불명확하면 위험 등급 및 검사 범위를 보수적으로 유지하고, 값이 높은 듯 보이는 추정치만으로 선택을 생략하지 않는다.

가상 산술 예시: 변경에서 영향이 있는 상태의 사전확률 0.2, 영향 상태에서 잘못 승계한 손실 100 비용단위, 완전 재검증의 비용 8, 정확한 완전 정보 검사의 비용 2라 가정한다. 정보 없이 최선은 재검증(8), 완전 정보가 있으면 기대 재검증 비용 0.2×8=1.6, 검사비 2를 더해 3.6. 순가치는 8−3.6=4.4 비용단위/변경이다. 이 값은 임의 가정에 대한 계산으로 산업 관측값이 아니다. 검사 정확도가 떨어지거나 의무 검증이라면 값은 달라진다.

여러 검사가 상호작용하면 단순 정렬은 최적 계획이 아닐 수 있다. POMDP 관점의 믿음 상태 갱신은 다음과 같다.

$$
\tilde b(x')=\sum_x T(x'\mid x,a)b(x),\quad
b'(x')=\frac{O(y\mid x',a)\tilde b(x')}
{\sum_z O(y\mid z,a)\tilde b(z)}.
$$

b(x)는 숨은 상태에 대한 확률, T는 조치 이후 상태 전이 확률, O는 검사 결과의 조건부 확률, x,x',z는 상태, y는 관측이다. 확률들은 무차원이며 분모가 0인 관측은 모형 부적합으로 처리한다. 할인율 \gamma 및 비용 최소화 관점에서 예시 가치식은

$$
V(b)=\min_{a\in\mathcal A(b)}
\left\{E_{x\sim b}[c(x,a)]+\gamma\sum_yP(y\mid b,a)V(b_{a,y}')\right\}.
$$

V와 c는 동일 비용 단위, \gamma 는 무차원이다. 유한 검토 예산에서는 남은 검사 시간도 상태에 포함하고 종료 시점을 명시한다.

**전이하지 않는 것:** 물리 구조물은 시간·응력에 따라 열화하는 모델을 가질 수 있지만, 소프트웨어·문헌 근거의 부적격성은 변경 사건, 적용 범위, 출처 정정 등에 의해 달라진다. 물리적 열화 계수, 검사 주기, 피로 확률을 증거의 나이 또는 영향 확률로 그대로 대입하면 안 된다. 구조물 연구에서 얻은 비용 효과를 D101의 사람 검토시간 절감률로 환산할 근거: not found. 위 POMDP의 최적성은 모형이 주어진 경우에 한하며 D101의 확률모형은 아직 미측정이다.
출처: https://doi.org/10.1016/j.ress.2021.107891 ; https://doi.org/10.1016/j.strusafe.2021.102140 ; https://arxiv.org/abs/2009.04547

### 2.4 데이터베이스의 증분 계산 — 현재성 감사 자체의 정확성을 독립 검증

[확립: 정의된 쿼리 내] Budiu, M., McSherry, F., Ryzhyk, L. & Tannen, V. (2022), DBSP: Automatic Incremental View Maintenance for Rich Query Languages, 공개 사전본은 풍부한 쿼리를 스트림의 증분 처리로 변환하는 체계를 제시한다. Budiu, Chajed, McSherry, Ryzhyk & Tannen (2024), ACM SIGMOD Record 53(1), 87–95의 후속 소개도 있다. 데이터 삽입뿐 아니라 삭제·수정, 쿼리 합성 및 재귀의 증분 유지라는 관점이 중요하다.
출처: https://arxiv.org/abs/2203.16684 ; https://doi.org/10.1145/3665252.3665271

D101에 필요한 계산을 다음처럼 나타낸다. G_t=(V_t,E_t)는 시점 t의 형식화된 그래프, 간선 u→v는 v의 타당성 또는 생성이 u에 의존함을 나타낸다. A_{uv}=1이면 영향 전달 가능한 간선이 존재한다. c는 시작 정점 벡터다. 불리언 대수의 최소 고정점은

$$
z^{(0)}=c,\qquad z^{(k+1)}=c\lor A^\top z^{(k)},\qquad
z^*=\operatorname{lfp}(z\mapsto c\lor A^\top z).
$$

벡터는 정점별 0/1, 행렬곱의 덧셈과 곱셈은 각각 OR, AND, k는 전파 단계이다. 변경 전·후 간선의 합집합으로 삭제된 관계의 영향도 확인한 뒤 새로운 상태의 감사 뷰를 계산한다. 이것은 기존 보고서의 전이 폐쇄를 다시 소개하려는 것이 아니라 후술할 증분 유지의 대상 쿼리를 명시한 것이다.

[제안: DBSP 원리를 적용] 버전별 관계 데이터베이스 B_t에 대해 변경 스트림 \Delta B_t=B_t-B_{t-1}을 행별 부호 있는 다중집합으로 표현한다. 삭제는 음수, 삽입은 양수, 수정은 삭제+삽입이다. 초기 상태를 합의하고 누적 연산 I와 차분 연산 D를 정의하면

$$
I(x)_t=\sum_{s=0}^{t}x_s,\qquad D(x)_t=x_t-x_{t-1}.
$$

DBSP의 증분화 형태를 D101 감사 쿼리 Q에 적용하면

$$
Q^\Delta=D\circ Q\circ I,\qquad
I(Q^\Delta(\Delta B))_t=Q(B_t).
$$

B와 Q(B)는 행 집합 또는 가중 행 집합, I와 D의 단위는 행별 정수 중복도다. 기준선 이전의 0 상태 또는 별도 초기화가 일관되어야 한다. 오른쪽 등식은 정의된 입력과 쿼리의 계산 동등성으로 이해한다. 자동으로 찾아낸 모든 간선이 현실의 모든 의존성을 포함한다는 명제가 아니다.
출처: https://arxiv.org/abs/2203.16684

D101의 최소 감사 쿼리:

| Q | 반환 관계 | 증분 이벤트 |
|---|---|---|
| Q_impact | (변경, 영향 후보, 경로 또는 경로 요약) | 간선·노드·규칙·공유 전제 추가/삭제 |
| Q_current | (주장, 적격 근거, 적용성 상태) | 입력 버전·출처 상태·검증 범위·판정 정책 변화 |
| Q_decision | (결정, 적격 근거 묶음, 부족한 증거) | 근거의 대체·철회·추가, 결정 규칙 변경 |
| Q_publish | (게시 대상, 현재성·필수 검증 누락) | 승인·결과·생성 입력 변경 |

매 변경에 증분 뷰를 갱신하고 독립 배치 재계산과 비교하는 속성 시험을 유지한다.

$$
M_{\mathrm{view},t}=\lvert Q^\mathrm{inc}(B_t)\triangle Q^\mathrm{batch}(B_t)\rvert .
$$

\triangle 는 대칭차, M_view의 단위는 불일치 행 수/갱신이다. 다중집합을 유지하는 경우에는 행별 중복도 차이의 절댓값 합을 사용한다. 같은 트랜잭션 경계·정규화·쿼리 버전에서 비교한다. 정확성을 주장하는 쿼리라면 M_view=0이 필요하다. 전수 쿼리도 동일하게 잘못된 현실 모형을 사용하면 둘 다 일치하면서 틀릴 수 있으므로 별도 독립 정답 집합과 대조해야 한다.

AND/OR 구조도 명시한다. 주장 q의 충족 가능한 근거 묶음들을 \mathcal B_q, 각 묶음 b의 필요 증거들을 e라고 하자.

$$
v(q)=\bigvee_{b\in\mathcal B_q}\bigwedge_{e\in b}v(e).
$$

예를 들어 서로 대체 가능한 독립적인 검증 방법은 OR, 한 시험에서 필요한 입력 manifest와 결과·검토 승인은 AND다. 실제 필요조건이나 대체 가능성은 미리 검토된 계약에 기록한다. 동일 원출처에서 파생된 여러 복제물을 독립 검증으로 세지 않는다. 근거 부재·부적격·미확인을 구분하고 unknown이면 자동 승인하지 않는다. 순환하는 주장 A와 B가 서로를 지지하더라도 외부의 적격 근거가 없으면 최소 고정점에서 참을 얻지 못하도록 한다. 참/거짓 이외 unknown을 쓰는 구현은 해당 삼치 논리 및 초기값을 명시하고 독립 참조 구현을 둔다.

예: 근거 e1이 철회될 때 대체 근거 e2가 같은 주장·맥락을 독립적으로 충족한다면, e1 자체의 부적격은 기록하되 주장 q의 보증은 즉시 모두 무효로 만들 필요가 없을 수 있다. 이 경우 대체 범위·독립성·판정 조건 확인은 재검증 작업량에 넣는다. AND 구조라면 필수 증거의 하나가 사라진 것만으로 승계를 보류한다.

**전이 한계:** DBSP를 사용했다고 해서 실험의 반복 가능성, 코드의 적합성, 자연어 추론의 정확성, 사람의 결정을 복원하는 능력이 입증되지는 않는다. 현재성·만료·외부 정정도 B_t에 사건으로 들어와야 한다. 이벤트가 누락되면 정확한 증분 계산도 잘못된 입력의 정답을 계산할 뿐이다. 이 원리의 D101 사람 시간 절감량: not found.
출처: https://arxiv.org/abs/2203.16684 ; https://doi.org/10.1145/3665252.3665271

### 2.5 살아 있는 문헌고찰과 연구 출처 상태: 새 증거가 나오면 언제 다시 판정하는가

[실무] Cumpston, M. & Flemyng, E. (2023년 갱신, Cochrane Handbook for Systematic Reviews of Interventions v6.5, 2024, Chapter IV: Updating a review). 갱신 필요성은 새로운 연구의 존재와 중요성, 방법론·범위의 변화, 결론 또는 확실성에 미칠 영향 등을 고려한다. 갱신할 필요가 없다는 판정과 새로운 검색 결과가 없다는 판정은 동일하지 않다.
출처: https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-iv

[실무] Akl 등 (2024), PRISMA extension for living systematic reviews (PRISMA-LSR), BMJ 387:e079183. 지속 갱신되는 문헌고찰을 위한 보고 항목을 제공하며, 검색·갱신·보고 과정을 명시하는 취지다. 이것은 갱신 주기 자체의 최적값을 보증하는 지침이 아니다.
출처: https://www.prisma-statement.org/lsr ; https://www.bmj.com/content/387/bmj-2024-079183.full.txt

[실무] Crossref의 Retraction Watch 자료 및 Crossmark는 출판 후 철회·정정 등 상태 변경을 추적할 수 있는 공개 인프라다. Crossref는 2023년 Retraction Watch 데이터베이스를 인수했고 2025년 1월 API 통합을 안내했다. 업데이트 정보가 확인된 논문을 찾는 시작점으로 사용하되, 모든 종류의 정정·우려 표명이 완전하게 잡힌다고 가정하지 않는다. 공개 데이터 접근과 원 논문 저작권은 별개다. 원 논문 전문의 자유 재배포 권리: 개별 출판물별 확인 필요.
출처: https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/ ; https://www.crossref.org/blog/retraction-watch-retractions-now-in-the-crossref-api/ ; https://www.crossref.org/crossmark/ ; https://gitlab.com/crossref/retraction-watch-data

[제안] 지식 원장의 시간은 최소 세 가지로 분리한다.

| 시간 | 의미 | 예시(가상) |
|---|---|---|
| t_event | 원출처에서 정정·철회·변경이 발생한 시각 | 표준 개정 공표일 |
| t_ingest | 원장이 그 사건을 발견해 기록한 시각 | 다음 검색에서 발견 |
| t_audit | 해당 증거를 현재 또는 과거 시점에 대해 평가한 시각 | 릴리스 승인 감사 |

발견 지연 d=t_ingest−t_event (시간 또는 일), 감사 지연 t_audit−t_ingest 를 별도로 측정한다. 원출처 상태를 확인할 수 없는 경우 d=0으로 처리하지 않고 NA/unknown으로 둔다. 모든 근거에 공통된 TTL을 부여하지 않는다. 만료일·계약 개정일·주기적 점검 계약이 명시된 경우에만 시간 조건을 직접 사용한다.

하나의 출처가 바뀌었다면 먼저 정정 내용이 주장 범위에 미치는 영향을 찾는다. 철회된 논문의 수치나 결론에 의존하던 주장은 재검증 또는 대체 필요 상태로 바꾸되, 과거 인용 사실과 원문은 삭제하지 않는다. 과거 원문 보존이 적법하고 실제 버전이 확인될 때만 그 원문으로 당시 결정의 이유를 복원한다. 현재의 DOI가 접근 가능하다는 사실은 당시 읽은 내용이나 그 당시 원문 버전을 복원했다는 증거가 아니다.
근거: https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-iv ; https://www.prisma-statement.org/lsr ; https://www.crossref.org/crossmark/

[제안] 결정 복원은 현재 승인과 구분해 최소 다음 결과로 나눈다.

- exact: 당시 원출처 버전·인용 위치·기록된 결정 및 근거 연결이 확인됨.
- partial: 결론은 남아 있으나 당시 사용한 일부 근거나 버전이 확인되지 않음.
- inferred: 후대 자료 또는 추론으로 그럴듯한 이유를 만들었으나 당시 기록 증거가 없음.
- contradictory: 남은 원출처가 기록된 결정의 이유와 충돌.
- not found: 필요한 원기록이 확인되지 않음.

정확한 복원률의 분모는 감사 시작 전에 고정한 결정 건수, 분자는 독립 검토자가 exact로 승인한 건수다. 현재 적합성이 있는지의 비율과 별도로 기록한다. 현재성·과거 결정 복원을 동시에 평가한 에이전트 프로젝트의 공개 절대 정확도: not found.

### 2.6 통계적 학습: 위험 보정된 선택적 재검증

[확립: 조건부 통계 보장] Bates, Angelopoulos, Lei, Malik & Jordan (2021), Distribution-free, Risk-controlling Prediction Sets, Journal of the ACM 68(6)은 보정 데이터를 통해 예측 집합의 위험을 제어하는 방법을 제시한다. Angelopoulos, Bates, Fisch, Lei & Schuster (2024), Conformal Risk Control, ICLR은 교환가능하고 단조인 유계 손실의 기댓값을 제어하는 보정 방법을 제시한다.
출처: https://arxiv.org/abs/2101.02703 ; https://arxiv.org/abs/2208.02814 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html

[제안] 변경 단위의 손실 L_c(\lambda)를 정한다. \lambda 가 커질수록 선택 집합 S_c(\lambda)가 포함 관계상 커지는 정책족을 미리 만든다. 필수 집합은 모든 \lambda 에서 포함한다.

$$
L_c^{\mathrm{miss}}(\lambda)=
\frac{\lvert I_c^*\setminus S_c(\lambda)\rvert}
{\max(1,\lvert I_c^*\rvert)},\qquad
L_c^{\mathrm{any}}(\lambda)=
\mathbf1\{\lvert I_c^*\setminus S_c(\lambda)\rvert>0\}.
$$

두 손실은 각각 실제 영향 산출물 중 누락 비율(변경당 정의, 영향 0이면 0)과 변경당 하나라도 누락한 지시자이며 범위 [0,1]이다. 전체 산출물의 누락비율(미시 평균)과 변경별 누락비율의 평균(거시 평균)을 구분한다. 필수 누락은 별도 절대 기각 규칙으로 둔다.

n개의 보정 변경에서 손실 상한 B=1, 허용 기대손실 \alpha 를 고정한다. Conformal Risk Control의 보정 형태는

$$
\widehat\lambda=
\inf\left\{\lambda:
\frac{\sum_{i=1}^{n} L_i(\lambda)+B}{n+1}\le\alpha\right\}.
$$

교환가능한 손실 함수, 단조 비증가 및 적절한 연속성·실행가능성 등 논문의 조건 아래 새 변경의 손실 기댓값을 제어한다. 실제 누락 정답이 불완전하면 검증할 수 있는 것은 기록된 라벨에 대한 위험일 뿐이다. 보정 집합과 운영 집합에 큰 분포 차이가 있으면 교환가능성이 깨질 수 있다. 보정과 새 표본에 대한 평균 보장은 모든 특정 변경이 안전하다는 보장이나 모든 중요 산출물에 대한 조건부 보장으로 해석하면 안 된다.
출처: https://arxiv.org/abs/2208.02814

[확립: 가설검정 관점] Angelopoulos, Bates, Candès, Jordan & Lei, Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control, Annals of Applied Statistics (2025년 저널 출판, 2021년 사전본)는 보정·다중검정을 이용한 위험 제어 틀을 제시한다.
출처: https://doi.org/10.1214/24-aoas1998 ; https://arxiv.org/abs/2110.01052

D101에서 정책 후보 j=1,...,m을 보정 자료를 보기 전에 정의하고 각 후보에 대해 변경당 하나라도 누락할 확률 R_j에 대한 영가설 H_j:R_j≥\alpha 를 검사한다고 가정한다. 독립·동일분포 이항사건이라는 제한된 설정에서 n개 변경 중 누락 변경이 k_j개라면 보수적 단측 p값은

$$
p_j=\sum_{r=0}^{k_j}{n\choose r}\alpha^r(1-\alpha)^{n-r}.
$$

유효한 p값에 대해 p_j≤\delta/m이면 기각하여 위험 허용 후보로 인정한다. Bonferroni의 합집합 상한으로 동시에 승인된 정책에 대해

$$
P(\text{모든 승인 정책의 }R_j\le\alpha)\ge1-\delta
$$

형태의 보장을 얻는 설계다. \alpha,\delta,p_j 는 무차원, n,k_j,m은 개수다. 정책 후보를 보정 자료에 맞추어 계속 추가하면 별도 유효성 보장이 필요하다. 서로 겹치는 변경·같은 사고의 후속 커밋은 독립 변경으로 간주하지 않는다.

가상 표본 설계(프로젝트 문턱으로 확정하지 않음): \alpha=0.05, m=5, \delta=0.05이면 개별 문턱 0.01. 독립 변경 100건에서 누락 변경 0건이라면 p=0.95^{100}\approx0.00592로 문턱을 통과한다. 0건 관측에서 이 문턱을 충족하려면 n≥ceil(log(0.01)/log(0.95))=90이다. 이는 가정에 따른 산술이지 90건이면 제품의 모든 위험이 보장된다는 의미가 아니다. 모든 유형의 변경을 대표하고 정답이 정확해야 하며 필수 누락 금지는 유지한다.

[확립: 조건부 순차 추론] Howard, Ramdas, McAuliffe & Sekhon (2021), Time-uniform, nonparametric, nonasymptotic confidence sequences, Annals of Statistics는 계속 데이터를 확인하는 상황에서 시간 균일 신뢰구간을 구성한다.
출처: https://doi.org/10.1214/20-AOS1991

$$
P(\forall t\ge1:\theta\in C_t)\ge1-\delta
$$

형태가 목표이며 \theta 는 특정 모형의 모수(예: 변경당 누락률), C_t는 t번째까지의 관측으로 얻은 신뢰집합이다. 정해진 가정·마팅게일 경계에 따른 유효한 방법을 써야 한다. 반복적으로 고정표본 CI를 보다가 유리할 때 승인하는 절차와 구분한다.

[방법/미확립] Gibbs & Candès (2024), Conformal Inference for Online Prediction with Arbitrary Distribution Shifts, Journal of Machine Learning Research 25는 온라인 분포 변화에서 적응적 보정의 성질을 분석한다. 변화가 있는 환경의 위험 모니터링 참고자료이지, D101의 임의 프로젝트·변경 유형에 대한 조건부 무누락 보증이 아니다.
출처: https://www.jmlr.org/beta/papers/v25/22-1218.html

[제안] 위험제어 승계 정책은 처음에는 shadow mode로 작동하고 기존 검증을 줄이지 않는다. 독립 보정과 시간·프로젝트 보류 평가에 성공한 경우만 비필수 부분에 승격한다. 분포 변화, 미확인 의존성, 새로운 도구·판정 계약, 새 유형의 변경이 생기면 위험 보장 적용 범위를 재점검한다. drift 감지가 없었다는 사실만으로 분포 동일성을 증명하지 않는다. 이전 가능한 위험 상한 \alpha 나 실제 보정 손실값: not found.

## 3. (c) 정량 근거의 분모와 이전 한계 — 좋은 숫자를 골라 쓰지 않는다

| 문헌/지침 | 실제 관측·정량 근거 | 단위·분모·조건 | D101 해석 |
|---|---|---|---|
| Kwon & Kim, Scientific Reports 16, 10016 (2026) | coverage 80%에서 전체 예측 대비 유지된 예측의 오류 상대감소 ID 49.6%, OOD 46.7% | 해당 연구의 예측 유지 비율 및 남겨진 표본의 오류율 상대 변화; 의료 예측의 시간 분포 구분 | 어려운 사례를 보류하는 효과의 존재를 보여 주지만 보류 사례의 실제 재검증 비용·누락률과 다름 |
| 같은 연구의 비용 실험 | FN 10, FP 1, defer 2의 가상 비용에서 문턱 0.8 정책 비용 ID 0.5640, OOD 0.7053 | 논문이 설정한 임의 비용단위의 표본당 비용, ID/OOD 비교; 앞 행의 coverage 80% 실험과 동일하다고 볼 수 없음 | 비용비와 분포가 달라지면 이득도 달라질 수 있음; 사람·분으로 전환 불가 |
| PRISMA-LSR, BMJ (2024)에서 인용한 갱신계획 조사 | 76개 LSR 중 33개(43%)가 고정 간격; 이들 간격의 중앙값 3개월, IQR 1–4.5개월 | 76개 조사 대상, 일정 고정인 33개에서의 계획 간격; 실제 업데이트 지연이나 최적 주기 아님 | D101 증거에 3개월 TTL을 붙일 근거가 아님 |
| Silva, Saavedra & Monperrus, GitBug-Java, MSR (2024) | 최종 199개 버그, 55개 공개 저장소; 2023년 대상 변경 | 버그·저장소 수; 안정적인 재현 환경 등을 선별한 벤치마크 | 재현 가능 변경을 평가할 후보; 문서·결정의 영향 정답 수는 아님 |
| 같은 GitBug-Java 구성 과정 | 348개 후보 중 341개 환경 확보; 안정성 확인 이후 선별된 최종 자료 | 선별 과정의 후보 버그 수; 실제 운영 변경에 대한 안정성 비율 아님 | 재현 실패 자체를 기록할 필요. 재현 가능한 것만 포함해 성능을 과장하지 말 것 |
| FDA PCCP (2025), CM&S (2023), CSA (2026), 금융 지침(2026) | 변경당 공통 검토시간 절감률 및 누락률: not found | 지침·절차·예시이지 D101과 동일한 대조 실험이 아님 | 원칙 차용만 가능 |
| 구조물 검사 Bismut·Straub (2021), Morato 등(2022) | 해당 시뮬레이션 사례의 경제적 비교; D101에 공통으로 적용 가능한 정량 범위: not found | 구조물의 열화, 검사 정확도, 정비비 및 위험 가정 | 관측에 따른 조치의 변화와 비용 구성을 차용; 원 비용률 미전이 |
| Conformal Risk Control (2024), Learn then Test (2025), confidence sequences (2021) | 가정 아래 위험을 지정하거나 구간을 유효하게 구성하는 방법 | \alpha,\delta는 설계 목표; D101의 실측 위험이 아님 | 보정 및 감시용. 손실·분모·표본 선택을 별도 결정 |

각 행의 원문 URL:
- Kwon & Kim: https://www.nature.com/articles/s41598-026-40637-w
- PRISMA-LSR: https://www.bmj.com/content/387/bmj-2024-079183.full.txt ; https://www.prisma-statement.org/lsr
- GitBug-Java: https://arxiv.org/abs/2402.02961 ; https://doi.org/10.1145/3643991.3644884
- FDA/금융: https://www.fda.gov/media/166704/download ; https://www.fda.gov/media/154985/download ; https://www.fda.gov/media/188844/download ; https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm
- 구조물: https://doi.org/10.1016/j.ress.2021.107891 ; https://doi.org/10.1016/j.strusafe.2021.102140
- 통계: https://arxiv.org/abs/2208.02814 ; https://doi.org/10.1214/24-aoas1998 ; https://doi.org/10.1214/20-AOS1991

의료 ML의 숫자는 원 논문의 평가에서 정의된 선택적 예측 오류 감소이며 절대 퍼센트포인트 감소가 아니다. 일반적으로 예측의 coverage와 D101의 재검증 선택 비율은 방향이 반대일 수 있다. 예측하는 사례가 많으면 coverage가 높지만, 재검증 선택을 많이 하면 자동 승계 비율은 낮아진다.

$$
\mathrm{AutoReuseCoverage}=
\frac{\sum_c\lvert U_c\setminus S_c\rvert}
{\sum_c\lvert U_c\rvert},
$$

단, 보류 또는 미확인도 선택 집합 밖에 둘 수 있는 구현이라면 자동 승계를 실제로 승인한 집합 R_c를 따로 기록하고 분자에 \sum_c|R_c|를 쓴다. 거짓으로 자동 승계된 비율의 분모는 자동 승계된 산출물 수다. 영향 양성 전체 중 누락 비율의 분모는 영향 양성 산출물 수다. 두 지표를 모두 제시해야 한다. 분모 0이면 NA다.

비용 실험의 수치 0.7053/0.5640−1≈25.1%는 두 논문 관측의 단순 산술 비교로, OOD에서 해당 정책의 비용이 더 높다는 뜻이다. D101의 분포 이동 비용률이 아니다.
출처: https://www.nature.com/articles/s41598-026-40637-w

**논쟁·미확립:** 위험 점수 기반 검사가 모든 개발 산출물에서 그래프 전수 검증만큼 안전하면서 빠르다는 주장, 연령만으로 stale 여부를 결정할 수 있다는 주장, LLM의 자체 신뢰도로 근거 승계를 승인할 수 있다는 주장: 이를 D101에 대해 직접 뒷받침하는 자료 not found. 규제기관 원칙이나 수학적 평균 위험 보장을 인용해서 그러한 실증 결과를 대신할 수 없다.

## 4. (d) 새로운 공개 검증 자료와 독립 보류 사례

### 4.1 GitBug-Java: 변경과 재현 가능한 테스트 실행

[실증/자료] Silva, A., Saavedra, N. & Monperrus, M. (2024), GitBug-Java: A Reproducible Benchmark of Recent Java Bugs, MSR. 논문은 2023년 공개 Java 프로젝트의 버그를 수집해 GitHub Actions 기반 환경 재현과 안정성 검사를 수행하고 최종 199개 버그·55개 프로젝트를 제공한다. 이 자료는 선행 D101 보고서의 Defects4J/SWE-bench와 별도의 신규 후보이다.
출처: https://arxiv.org/abs/2402.02961 ; https://doi.org/10.1145/3643991.3644884 ; https://github.com/gitbugactions/gitbug-java

연관 구현: Saavedra, Silva & Monperrus (2024), GitBug-Actions, ICSE Companion, GitHub Actions의 로컬 재현 도구.
출처: https://doi.org/10.1145/3639478.3640023 ; https://github.com/gitbugactions/gitbugactions

| 항목 | 실제 제공 또는 이용 가능성 | 제한 |
|---|---|---|
| 코드 변경 | 버그·수정 버전 체크아웃, 공개 업스트림 커밋 | 이미 알려진 버그 수정에 치우침 |
| 테스트 결과 | 공개 재현 환경과 테스트 결과 자료, 테스트명 및 실행·실패·건너뜀 등을 구분하는 결과 구조 | 운영 중 모든 테스트의 완전한 이력 아님 |
| 요구사항 | 해당 업스트림 이슈 또는 변경 설명을 별도로 연결할 수 있음 | 모든 버그에서 날짜가 확인된 요구 기록이 존재한다는 보장: not found |
| 리뷰·게시 | 업스트림 PR·릴리스와 연결 가능한 경우 사용 | 전체 결정·출처·정답 집합과 사람 검토시간: not found |
| 접근 | 공개 GitHub 저장소와 문서; 도구 MIT 라이선스 | 각 업스트림 코드·데이터의 재사용 조건은 별도 확인 |
| 실행 조건 | README에 Python 3.11, Poetry, Docker 환경 등 명시; 이미지·데이터 공간 필요 | 현재 로컬 환경에서 전체 실행 가능 여부는 미검증 |

출처: https://github.com/gitbugactions/gitbug-java ; https://github.com/gitbugactions/gitbugactions ; https://arxiv.org/abs/2402.02961

D101 재현 연구에서는 이 데이터에서 모든 버그를 자동으로 전체 산출물 정답으로 사용하지 않는다. 사전에 정한 기준으로 요구 기록이 후보 선택 시점 전에 존재했는지, 어떤 테스트를 재현할 수 있는지, 근거·게시 자료가 존재하는지 확인한다. 접근 실패도 표본 흐름표에 남긴다. 버그 수정 중심 벤치마크이므로 요구 변경만 있는 사례, 리팩터링, 새 기능, 공용 도구 갱신에 대한 일반화는 별도로 검증해야 한다.

### 4.2 보류 사례 후보: jsoup 1.18.2 → XML 속성 검증 수정 (2024년)

[직접 확인] 공개 변경 기록에서 기존 보고서와 중복되지 않는 실제 사례를 선정했다. 이는 2023년 수집 GitBug-Java와 별도의 2024년 사례다. GitBug-Java jsoup 자료 파일의 개별 레코드는 접근 결과 본문이 비어 있어 not found; 다음 사례를 그 벤치마크의 특정 레코드라고 주장하지 않는다.
자료 파일: https://github.com/gitbugactions/gitbug-java/blob/main/data/bugs/jhy-jsoup.json

| 사건 | 확인된 내용 | 출처 |
|---|---|---|
| 요구·결함 보고 | jsoup 이슈 #2235: XML 속성명에 포함된 하이픈 등의 처리가 1.18.2에서 잘못된다는 공개 사용자 보고 | https://github.com/jhy/jsoup/issues/2235 |
| 수정 커밋 | 0a4b830ccb9df906c11d154c774e14fb2eb5deff, XML 속성 유효성 검사 수정. 첫 글자 이후 숫자, 하이픈, 점 허용; HTML 검사 조건 괄호·서식 정리 | https://github.com/jhy/jsoup/commit/0a4b830ccb9df906c11d154c774e14fb2eb5deff |
| 테스트 명세 | 같은 커밋의 XmlTreeBuilderTest.xmlValidAttributes: XML 구문 출력 설정, 허용되는 속성명의 보존 및 부적합한 문자의 변환을 assertion으로 확인 | https://github.com/jhy/jsoup/commit/0a4b830ccb9df906c11d154c774e14fb2eb5deff |
| 변경된 산출물 | CHANGES.md, pom.xml, Attribute.java, XmlTreeBuilderTest.java의 네 파일 | https://github.com/jhy/jsoup/commit/0a4b830ccb9df906c11d154c774e14fb2eb5deff |
| 후속 테스트 보완 | bf13b496cda81630d9bad7bacd1831a6eae77ea7, 숫자가 포함된 네임스페이스 속성을 assertion에 추가. 최초 후보 고정 시점에는 미래 자료이므로 모델 입력으로 금지 | https://github.com/jhy/jsoup/commit/bf13b496cda81630d9bad7bacd1831a6eae77ea7 |
| 릴리스 | 1.18.3 릴리스에서 해당 XML 속성명 오류 수정 공지 | https://jsoup.org/news/release-1.18.3 |
| 변경 범위 참고 | 1.18.2~1.18.3 전체 태그 비교에는 다섯 커밋, 네 변경 파일이 반환됨. 단일 수정 커밋과 전체 릴리스 변경을 혼동하지 않음 | https://github.com/jhy/jsoup/compare/jsoup-1.18.2...jsoup-1.18.3 |
| CI 관측 | 수정 SHA에 대한 GitHub Actions 조회에서 반환 실행 수 0. 실제 당시 CI 성공/실패 및 로그: not found. 조회 시점에 기록이 없다고 실행이 전혀 없었다는 뜻은 아님 | https://api.github.com/repos/jhy/jsoup/actions/runs?head_sha=0a4b830ccb9df906c11d154c774e14fb2eb5deff |
| 접근 조건 | 공개 저장소, jsoup의 MIT 라이선스 조건을 준수하여 코드를 활용 | https://jsoup.org/license ; https://github.com/jhy/jsoup |

요구 보고의 관측(사용자가 버전 간 문제를 보고함), 커밋에 적힌 회귀 테스트의 오라클(기대 결과), 실제 CI 관측을 분리한다. 실제 CI pass를 확인했다고 쓰지 않는다. 변경 파일은 영향 양성 정답의 일부 후보일 뿐이며 기존 파일·문서·후속 결정의 비변경 영향까지 독립적으로 확인해야 한다.

이 사례는 보고서를 작성하면서 내용을 열람했기 때문에 지금 시점에서는 완전한 맹검 보류 사례가 아니다. 실제 실험에서 jsoup 프로젝트 전체를 학습·보정에서 제외하고, 절차 고정 후 외부 평가자가 새 사례를 선정하도록 해야 한다. 이 사례는 재현 절차를 구체화하는 독립 프로젝트 보류 후보 및 설명용 예로 사용한다.

### 4.3 외부 출처 현재성 검증 자료

| 공개 자료 | 제공하는 변화 | 접근 및 제한 |
|---|---|---|
| Crossref Retraction Watch | 논문 철회 등 상태 사건 및 갱신된 자료 | 공식 문서와 CSV 저장소 공개 접근; 자료 자체 조건과 논문 원문 저작권 별개; 모든 정정·누락을 포괄한다는 보장 없음 |
| Crossref Crossmark | 출판 후 업데이트와 출처의 상태 확인 수단 | 참여·기탁 정보의 범위에 의존; 미보고 사건 없음의 증명 아님 |
| FDA PCCP 관련 공개 목록 | PCCP와 규제기관 심사 관련 공개 정보 | 전체 제품의 요구사항·소스·시험·검토 인력 시간의 공개 짝자료: not found |

출처: https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/ ; https://gitlab.com/crossref/retraction-watch-data ; https://www.crossref.org/crossmark/ ; https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/predetermined-change-control-plans

이 자료로 D101의 외부 근거 감사 동작을 검증할 수 있다. 원문에서 어떤 주장·수치를 사용했는지 미리 고정하고 정정·철회 사건의 시간순 재생으로 영향 전파와 historical/current 분리를 시험한다. 현재 데이터베이스 스냅샷만으로 과거 당시 상태를 복원할 수 없는 경우에는 과거 시점 정답을 구성했다고 주장하지 않는다. 전문의 저작권·라이선스·접근 권한은 해당 원출처별로 확인한다. 저작권 있는 원문 전체를 저장소로 복사하지 않고 식별자·필요한 인용 위치·적법한 보존 자료를 사용한다.

## 5. (e) 재현 가능한 비교 — 전체 검사 대비 위험과 사람 시간의 변화

### 5.1 실험 가설·비교군

[제안] 아래는 이웃 분야의 기여를 기존 D101 방법에 추가했을 때 생기는 차이를 확인하는 비교 설계다. 기존 보고서가 이미 정의한 전수·직접·전이 그래프의 일반적 비교를 반복하는 대신, 전이 그래프 이후 단계의 추가 효과를 분리한다.

| 팔 | 변경 단위에서 수행할 절차 |
|---|---|
| A: 전수 기준 | 모든 U_c를 독립 검증. 적격 증거와 결정·게시물 상태를 전체 계산 |
| B: 보수적 전이 그래프 | 기존 D101의 보수적 영향 전파·현재성 보류·미확인 fallback, 전체 감사 뷰 재계산 |
| C: 범위·증분 보증 | B + 사전 변경계약·COU·검증된 대체 근거·정확한 증분 감사. 안전성 검증 없는 가지치기 금지 |
| D: 정보가치 순서 | C + 위험이 낮은 후보 검사의 순차 정보가치 우선순위; 최초에는 필수/영향 후보를 생략하지 않음 |
| E: 통계적 선택 | D + 독립 보정에서 승인된 정책족으로 비필수 검증 일부 생략; 별도 단계로만 평가 |

B 대 A는 기존 방식의 비교, C 대 B는 문맥 보증과 증분 갱신 효과, D 대 C는 확인 순서와 조기 종료·재작업 효과, E 대 D는 확률적 선택의 위험과 추가 시간 절감을 의미한다. 한꺼번에 모든 개선을 합쳐 어느 단계가 효과를 냈는지 알 수 없게 하지 않는다. E가 승인되지 않아도 C와 D를 평가할 수 있다.

전수 A도 인간 판정의 오류가 있을 수 있으므로 gold는 A 출력 자체와 동일시하지 않는다. 독립 검토자가 변경 전후 자료·전체 테스트 결과·원출처·후속 관측을 종합하고, 불일치·미확인에는 별도 판정을 부여한다.
관련 근거: https://www.fda.gov/media/154985/download ; https://www.fda.gov/media/166704/download ; https://arxiv.org/abs/2203.16684 ; https://doi.org/10.1016/j.ress.2021.107891 ; https://arxiv.org/abs/2208.02814

### 5.2 정답과 손실 — 검사 필요성과 검출 실패를 따로 잰다

변경 c의 U_c를 사전에 기록하고 영향 실제 양성 I_c^*를 독립 검토한다. 정답 검토는 파일이 수정되었는지보다, 새 기준선에서 기존 증거 또는 승인의 승계에 필요한 검증이 있었는지에 초점을 둔다. 결과가 동일한 시험을 다시 확인할 필요가 있었다면 영향 양성일 수 있다. 독립적으로 검증된 범위·동등성 확인을 실제로 수행한 항목은 선택 S_c에 포함한다. 사람이 읽지 않았다는 이유로 기계적 검증이 누락인 것은 아니지만, 아무 검증도 하지 않고 자동 current로 표시한 경우와 구분한다.

$$
FN_c=\lvert I_c^*\setminus S_c\rvert,\quad
FP_c=\lvert S_c\setminus I_c^*\rvert,\quad
TP_c=\lvert S_c\cap I_c^*\rvert.
$$

단위는 산출물 ID 수/변경. recall=TP/(TP+FN), precision=TP/(TP+FP), 분모 0이면 NA. 별도로 중요 누락 수 FN_critical과 실제 검사에서 검출하지 못한 결함 수, 유효하지 않은데 current로 표기한 증거 수를 기록한다. 후자는 영향 후보 선택만 정확해도 남을 수 있는 별도 실패다. 출처 복원도 exact/partial/inferred/not found의 혼동행렬을 기록한다.

[제안] 미확인 정답은 거짓 음성 0건으로 대체하지 않는다. gold에서 양성 P_c와 unknown W_c를 구분한 경우 가능한 누락 수의 단순 식별 범위는

$$
\lvert P_c\setminus S_c\rvert\le FN_c
\le\lvert P_c\setminus S_c\rvert+\lvert W_c\setminus S_c\rvert.
$$

이는 각 unknown이 양성 또는 음성일 수 있다고 둔 집합 산술의 한계다. 실제 영향률 추정이 아니라 결측이 결론을 바꾸는지 확인하는 범위다.

### 5.3 사람·분/변경의 측정과 숨은 비용

$$
H_{p,c}=\sum_{r=1}^{R_c}\sum_{j\in J_{r,c}}
(t^{\mathrm{end}}_{r,j}-t^{\mathrm{start}}_{r,j})/60
+H_{p,c}^{\mathrm{maintenance}}.
$$

t는 초 단위 활동 기록, r은 검토자, j는 구간, R_c는 검토자 수, H_maintenance는 해당 변경에 배분된 그래프·보정·감사 시스템 유지의 사람·분이다. 동일 사람이 중첩된 구간은 합집합으로 정규화해 중복 집계하지 않는다. 병렬로 두 사람이 5분씩 일하면 10 사람·분이지 5분이 아니다.

별도 기록: wall-clock 대기 시간(분/변경), CPU·실행 비용, 검사 재작업, 검토 전 증거 수집, 자동 승인 오류 후 수정. 그래프를 만드는 고정 초기 비용은 기간과 변경 수를 명시하여 배분한 값 및 배분 전 값 모두 보고한다. 운영에서 실제 사람이 수행하는 일이 줄었는지 측정해야 한다. 검사 순서 변경만으로 모든 항목을 동일하게 처리한다면 사람 시간은 줄지 않을 수 있으며 이것도 반증 가능 결과다.

### 5.4 실제 보류 프로젝트 및 시험 순서

1. GitBug-Java에서 프로젝트 단위로 학습·보정·보류를 분리한다. jsoup은 전부 보류에 둔다. 커밋 시간이 미래에서 과거로 들어가지 않게 한다. 데이터 수집과 재현 실패의 단계별 건수를 보존한다.
2. 2024년 jsoup 사례는 변경 시점과 독립된 공개 정답 후보가 있으므로 구체 실행 절차를 예시한다. 정책·가중치·허용 문턱은 해당 후보에서 조정하지 않는다. 단, 작성 중 열람한 사례라는 한계를 기록한다.
3. 실제 채택 판정용 최종 보류는 절차 등록 이후 외부 평가자가 고른 새로운 변경을 사용한다. 변경 유형은 버그 수정뿐 아니라 요구 변경, 계약, 출처 정정, 공통 도구 갱신 및 영향 없음도 포함한다.
4. 모든 방법은 동일한 frozen U와 후보, 환경 및 판정 규칙에서 시작한다. 먼저 각 방법의 선택을 봉인한 뒤 전체 검증 결과를 독립 평가자에게 준다.
5. 사람 시간은 가능한 경우 검토자별 방법 순서를 무작위화하고 동일 변경을 반복 검토하며 생기는 학습·기억 효과를 통제한다. 한 명만 있다면 짝 비교의 학습효과 한계를 별도 기록한다.
6. 신규 자료 출처 상태 변화 재생은 사건 당시 또는 기록 당시 기준을 고정하고 당시 알 수 없었던 정보를 선택 입력에서 제외한다.

공개 자료 근거: https://github.com/gitbugactions/gitbug-java ; https://arxiv.org/abs/2402.02961 ; https://github.com/jhy/jsoup/issues/2235 ; https://github.com/jhy/jsoup/commit/0a4b830ccb9df906c11d154c774e14fb2eb5deff ; https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/

### 5.5 jsoup 보류 후보의 재현 명령

다음은 실행 계획이다. 조사 중 GitHub를 통해 실제 patch와 이슈를 확인했으나 JVM 테스트 전체를 실행하지는 않았다. 아래 명령은 환경을 고정한 후 실행하고 각 종료코드·표준 출력·Surefire 결과·JDK 및 Maven 버전을 기록한다. 저장소의 해당 커밋 문서·CI 설정에 맞는 JDK와 도구 의존성부터 확인하고, 자동 환경 복원에 실패하면 별도 실패로 분류한다.

~~~bash
git clone https://github.com/jhy/jsoup.git d101-jsoup
cd d101-jsoup
FIX=0a4b830ccb9df906c11d154c774e14fb2eb5deff
BASE=$(git rev-parse "$FIX^")
git show --stat "$FIX"
git diff --name-status "$BASE" "$FIX"
git worktree add --detach ../d101-base "$BASE"
git worktree add --detach ../d101-fixed "$FIX"
git worktree add --detach ../d101-oracle "$BASE"
java -version
mvn -version

# 원래 기준선 및 후보에서 기존/신규 테스트 전체 실행
(cd ../d101-base && mvn test)
(cd ../d101-fixed && mvn test)

# 별도 오라클 실험: 수정 버전의 테스트만 기준선 복제본에 적용
TEST=src/test/java/org/jsoup/parser/XmlTreeBuilderTest.java
git diff "$BASE" "$FIX" -- "$TEST" > ../d101-test.patch
(cd ../d101-oracle && git apply ../d101-test.patch \
  && mvn -Dtest=XmlTreeBuilderTest#xmlValidAttributes test)

# 수정 코드에서 해당 신규 테스트 실행
(cd ../d101-fixed && mvn -Dtest=XmlTreeBuilderTest#xmlValidAttributes test)
~~~

위의 기대(아직 실제 관측이 아님)는 신규 테스트가 결함을 노출한다면 기준선+신규 오라클에서 fail, 수정 후보에서 pass다. 기준선+오라클 패치의 적용 또는 실행 실패는 재현 실패이며 결함 검출 성공이 아니다. 신규 테스트를 수정 후보의 최초 선택 입력으로 허용하는 것은 후보 diff에 이미 포함된 경우에 한한다. 기준선에 테스트를 이식하는 것은 사후 정답의 검증이지 최초 선택의 입력이 아니다.

선택 팔 A–E가 평가할 U에 요구 이슈·코드·기존 관련 테스트·신규 테스트·결과·릴리스 문안·공용 설정·다른 독립 산출물 등을 넣는다. 각 ID가 가리키는 실제 문서와 버전을 고정하고 검토자가 최초 후보 당시의 자료만 받아 선택하도록 한다. 후속 네임스페이스 assertion과 릴리스 공지는 정답 구성에 별도로 활용하되, 최초 후보 시점에 존재하지 않은 자료는 누출 금지다.

정확한 원문: https://github.com/jhy/jsoup/issues/2235 ; https://github.com/jhy/jsoup/commit/0a4b830ccb9df906c11d154c774e14fb2eb5deff ; https://github.com/jhy/jsoup/commit/bf13b496cda81630d9bad7bacd1831a6eae77ea7 ; https://jsoup.org/news/release-1.18.3

### 5.6 완전히 명시된 최소 계산 예제 — 누락과 검토비용을 함께 보는 법

[제안·가상 데이터] 실제 jsoup의 수치가 아니다. U는 10개의 논리 산출물, C는 변경된 코드, T는 테스트, E는 실행 근거, D는 검토 결정, P는 게시물, F는 대체 증거를 가진 FAQ 주장, V는 결정과 별개인 파생 감사 뷰, R/L/X는 비관련으로 가정한다. 독립 gold를 {C,T,E,D,P}로 설정한다. 그래프는 C→T→E→D→P, E→F, E→V. 이 예에서 B는 모든 전이 대상의 전체 확인을 하고, C는 F의 독립 대체 근거와 V의 정확한 뷰 동등성 확인을 각각 짧은 검증으로 수행한다. 이러한 단축 검증도 S에 포함한다. A의 각 검토 3 사람·분, B의 2분 선별비, C의 3분 범위·증분 유지비와 짧은 검토 1분씩은 모두 임의 가정이다.

~~~python
from collections import defaultdict, deque

U = set("CTEDPFVRLX")
edges = [("C","T"),("T","E"),("E","D"),("D","P"),
         ("E","F"),("E","V")]
gold = set("CTEDP")
seed = {"C"}

def closure(es):
    adj = defaultdict(set)
    for u, v in es:
        adj[u].add(v)
    seen = set(seed)
    todo = deque(seed)
    while todo:
        for v in adj[todo.popleft()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return seen

def evaluate(name, selected, minutes):
    print(name, len(selected), len(gold-selected),
          len(selected-gold), minutes)

base = closure(edges)
evaluate("A", U, 3*len(U))
evaluate("B", base, 3*len(base)+2)
cheap = {"F","V"}
evaluate("C", base, 3*len(base-cheap)+len(base&cheap)+3)

# 연결 D->P가 누락된 경우: 독립 gold는 그대로 유지한다.
broken = [e for e in edges if e != ("D","P")]
evaluate("B_missing", closure(broken), 3*len(closure(broken))+2)

# 계약상 게시물의 연결 검사가 실패했다고 가정: C는 전수로 복귀한다.
evaluate("C_fallback", U, 3*len(U)+3)
~~~

코드에 따른 산술 결과(실행 성능을 관측한 것이 아님):

| 방법 | 선택 ID 수 | FN | FP | 가상 사람·분/변경 |
|---|---:|---:|---:|---:|
| A | 10 | 0 | 5 | 30 |
| B | 7 | 0 | 2 | 23 |
| C | 7 | 0 | 2 | 20 |
| B_missing | 6 | 1 | 2 | 20 |
| C_fallback | 10 | 0 | 5 | 33 |

이 예에서 C는 선택 개수를 줄이지 않고도 검증 방식의 차이로 B보다 3분을 절감한다. 반면 연결이 없고 미확인임을 감지했다면 전수 복귀의 33분이 A보다 느리다. C의 안전한 복귀는 계약에서 게시 연결 누락을 감지할 수 있다는 가정에 의존한다. 감지하지 못하면 C도 P를 놓칠 수 있다. D/E는 확률과 정보가치 측정이 없으므로 가상 성능표에 넣지 않는다.

가상 예제 근거가 되는 원리는 조건부 적합성 보증과 증분 계산이다. 출처: https://www.fda.gov/media/154985/download ; https://arxiv.org/abs/2203.16684

### 5.7 누락 표본 감사: 선택 정책이 보지 않은 부분을 무작위 확인

[제안] 전체를 계속 독립적으로 검증할 수 없을 때 자동 승계된 비필수 항목에서도 무작위 sentinel 감사를 한다. 변경 c에서 생략한 항목 집합 O_c, 개별 항목의 사전에 알려진 양의 감사 포함확률 \pi_i, 실제 감사 결과 y_i=1(재검증 필요) 또는 0으로 정의한다. A_c는 O_c에서 뽑힌 감사 표본이다.

$$
\widehat{FN}_c=\sum_{i\in A_c}\frac{y_i}{\pi_i}.
$$

포함 지시자의 기댓값이 \pi_i이므로, 고정된 생략 집합과 정확한 감사 라벨 아래 위 식의 기댓값은 \sum_{i\in O_c}y_i다. 단위는 추정 누락 ID 수/변경이다. 이는 확률 표본 추출의 역확률 가중 직접 도출이며 모든 i의 양의 포함확률을 필요로 한다. 각 항목의 포함확률·표본 설계를 기록하고 층별로 감사한다. 분산·구간은 실제 표본설계와 변경 간 의존성에 맞춰 산출한다. 특정 품목을 절대 뽑지 않으면 해당 품목의 누락을 추정할 수 없다.

이는 전수 정답을 대체하는 완전한 보증이 아니다. 발견된 중요 누락은 즉시 승인 중단과 원인 조사, 동일 공통 전제에 대한 범위 확대의 근거가 된다. 근거 없는 자동 current를 적발하는 감사에도 같은 설계를 적용할 수 있다. 위험이 허용되는지의 순차 감시는 사전에 선택한 유효한 통계 절차로 수행한다.
관련 통계 참고: https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1214/24-aoas1998

### 5.8 짝 비교 및 반증 조건

$$
\Delta FN_c=FN_{p,c}-FN_{b,c},\qquad
\Delta H_c=H_{p,c}-H_{b,c}.
$$

p는 제안 팔, b는 비교 팔, 단위는 각각 개/변경 및 사람·분/변경이다. N개 보류 변경에서 각 차이의 평균과 불확실성을 보고한다. 동일 프로젝트의 상관된 변경들은 프로젝트 또는 독립 사건·시간 블록으로 묶는다. 고정표본 보정·최종 보류 평가와 운영 중 순차 감시를 구분한다. 시간 절감률은

$$
1-\frac{\sum_c H_{p,c}}{\sum_c H_{b,c}}
$$

로 정의하며 비교 시간 합이 0이면 NA다. 변경별 절감률 단순 평균과 다르다. 정답 unknown 비율, 재현 실패율, 그래프 유지비와 대기시간도 표에 함께 넣는다.

| 주장 | 사전 등록할 반증 또는 중단 조건 |
|---|---|
| C의 증분 뷰가 정확 | 동일 입력·정의의 전수 계산과 한 행이라도 불일치 |
| C의 조건부 승계가 안전 | 허용 범위·대체 근거·동등성으로 통과시킨 항목이 독립 검증에서 부적격 |
| C가 B보다 실용적 | 증분 갱신·범위 확인·유지비를 포함한 실제 사람 시간 개선이 없거나 사전 설정된 최소 이득에 미달 |
| D의 정보가치가 유용 | 실제 결정 변화·검사 결과의 정보가치를 설명하지 못하거나, 순서 변경 비용과 재작업 포함 개선이 없음 |
| E의 확률적 생략이 허용 가능 | 미리 정한 위험 한계를 입증하지 못함, 필수 누락 발생, 보정 가정 붕괴, 독립 보류에서 악화 |
| 출처 감사가 정확 | 정정·철회 및 범위 변경이 전파되지 않거나, 후대 근거를 당시 원근거로 허위 확정 |
| 최종 운영 채택 | 자료 접근 실패·정답 결측이 결론을 바꿀 수준, 또는 효율 개선과 안전 계약을 동시에 확인하지 못함 |

구체 위험 한계·효율 최소 이득은 프로젝트 소유자의 계약으로 확정한다. 본 보고서는 임의 기준을 채택으로 결정하지 않는다. 예제의 α=0.05와 90건, 시간 3분 등은 설명용 계산이다.

반증 자료에는 미연결 게시물, 공용 설정의 누적 변화, 대체 근거가 동일 출처를 공유한 경우, 원문 정정으로 수치만 바뀐 경우, 코드가 같으나 사용 목적이 바뀐 경우, 원래 근거가 없는데 에이전트가 새로운 이유를 만들어낸 경우를 포함한다. 이 중 하나가 실패했는데 일반적 무누락을 주장하면 그 주장을 기각한다.

## 6. 2021–2026 발전의 종합과 적용 순서

| 시기 | 관련 발전 | D101에서 추가되는 능력 |
|---|---|---|
| 2021 | 적응형 구조물 검사, 위험제어 예측 집합, 시간 균일 신뢰구간 | 검사 순서의 경제적 근거, 누락 위험 및 운영 중 감시 |
| 2022 | DBN/POMDP 검사 정책, DBSP 증분화 공개 연구 | 관측 후 의사결정 갱신, 삭제·재귀를 포함하는 감사 계산 |
| 2023 | FDA 계산모델 신뢰성, ICH Q9(R1), Cochrane 갱신 지침 | 사용 맥락별 보증 및 근거 갱신 판단 |
| 2024 | Conformal Risk Control, PRISMA-LSR, GitBug-Java, 초기 PCCP 최종 지침 | 독립 위험 보정, 갱신 보고, 최근 변경 재현, 변경 허용 범위 |
| 2025 | PCCP 개정, Learn then Test 저널 출판, Crossref 철회 정보 API 통합 | 사전 변경관리 계약, 다중 정책 위험 검정, 근거 상태 감시 |
| 2026 | FDA CSA 최종 개정, 미국 은행 모델 위험 지침 개정, 선택적 의료 예측 실증 | 사용 기능별 보증 수준, 공통 원인 위험과 독립 검토, 분포 이동 비용 확인 |

출처(각 연도별):
- 2021: https://doi.org/10.1016/j.ress.2021.107891 ; https://arxiv.org/abs/2101.02703 ; https://doi.org/10.1214/20-AOS1991
- 2022: https://doi.org/10.1016/j.strusafe.2021.102140 ; https://arxiv.org/abs/2203.16684
- 2023: https://www.fda.gov/media/154985/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q9r1-quality-risk-management ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-iv
- 2024: https://arxiv.org/abs/2208.02814 ; https://www.prisma-statement.org/lsr ; https://arxiv.org/abs/2402.02961 ; https://www.fda.gov/media/166704/download
- 2025: https://www.fda.gov/media/166704/download ; https://doi.org/10.1214/24-aoas1998 ; https://www.crossref.org/blog/retraction-watch-retractions-now-in-the-crossref-api/
- 2026: https://www.fda.gov/media/188844/download ; https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm ; https://www.nature.com/articles/s41598-026-40637-w

[제안] 구현 순서의 판단:

첫째, 기존 전이 그래프에 기능·보증 주장 단위의 적용 맥락, 공유 전제, 허용 변경 계약을 추가한다. 계약 범위 밖·누적 영향 미확인은 fallback한다. 그래프의 일반 도달성만으로 현재성을 승계하지 않는다.

둘째, 현재성·근거 묶음·결정·게시 승인 감사 뷰를 증분 유지한다. 해당 쿼리의 독립 전수 계산과 대조한다. 아직 사람 검토 선택을 줄이지 않아도 계산 자체를 검증할 수 있다.

셋째, 외부 원출처의 정정·철회·정책 변경을 이벤트로 받는다. 과거 사실과 현재 적합성을 별도 기록하고 영향을 받는 주장만 연결한다. 모르는 출처 상태는 승인하지 않는다.

넷째, 필수 검증이 보장된 영역에서 정보가치에 따른 순서 및 단축 검증을 비교한다. 실제 비용·관측·후속 조치 데이터를 수집한다. 데이터가 충분하기 전 정량 정보가치를 확정하지 않는다.

다섯째, 확률적 자동 승계는 독립 보정·보류 평가·순차 감시를 통과한 뒤에만 비필수 영역에서 허용한다. 에이전트 점수와 통계적으로 보정된 위험을 혼동하지 않는다.

권고 순서의 근거는 위 분야들의 방법론이며, 실제 소프트웨어 프로젝트에서 이 다섯 단계의 결합 효과를 실증한 자료: not found.

## 7. 조사 한계 및 미확인 항목

- 기존 보고서 원문을 GitHub 플러그인으로 읽고 사용 문헌 및 사례를 확인했다. 이번 보고서에서는 그 자료의 일반 방법론을 재서술하기보다는 2021–2026 이웃 분야에서 새로 검토한 원리와 사례를 우선했다.
- FDA 지침의 원문, 금융 감독 지침, 논문 공개본·출판 정보, 기관 공개 문헌, Crossref 문서, GitHub 공개 이슈·커밋·비교 결과를 확인했다. FDA 계산모델 및 PCCP, CSA PDF의 관련 페이지도 확인했다. ASME 표준 전문과 일부 저널의 전체 유료 본문에 접근하지 못했으므로 확인되지 않은 조항·계수·효과 수치를 쓰지 않았다.
- BMJ 원문 전체의 직접 접근은 제한되어 공개 검색 결과와 공식 PRISMA 자료를 대조했다. 갱신 간격 수치는 인용된 조사에 대한 기술 통계이며 최적 갱신 주기가 아니다.
- 구조물 검사 논문은 해당 모형 및 조건에 대한 근거로 사용했다. 논문 결과를 D101의 직접 비용률로 옮기거나 확인하지 못한 정확한 절감 수치를 채우지 않았다.
- GitBug-Java의 전체 데이터·환경 및 jsoup JVM 시험은 실행하지 않았다. jsoup의 실제 원 CI 결과, 전수 영향 정답, 변경당 사람·분, D101에서의 새로운 팔의 실측 성능: not found. 최소 예제는 계산 재현용 가상 데이터이며 실측 결과가 아니다.
- 2026년 최신 금융 지침은 생성형/에이전트형 AI 모델 자체를 제외한다는 범위 제한을 명시했다. 이 보고서는 규제 준수 판정 또는 의료·금융 사용 승인 자료가 아니다.
- 프로젝트 내부의 실제 그래프·스키마·비용·검증 허용 위험은 확인하지 않았다. 제안 수식·실험 계약·구현 순서는 연구 설계이며 프로젝트 소유자의 최종 채택 결정을 대신하지 않는다.
- 공개 자료에서 요구사항–패치–테스트–검토 결정–게시물의 독립 영향 정답과 사람 시간까지 동시에 제공하는 완전한 벤치마크: not found.
- 출처 보존·이력의 정당한 접근 권한, 출처의 개별 저작권과 데이터 이용 약관을 준수해야 한다. 본 보고서는 URL과 분석을 기록하며 타인의 논문 전문을 복제하지 않는다.

## 8. 최종 대응표 — 이웃 분야 관점이 D101에서 바꾸는 것

| ID | 이번 관점에서 달라지는 권고 | 근거 수준·전이 범위 | 출처 URL |
|---|---|---|---|
| ADJ-01 | 재검증 단위를 파일에서 사용 맥락을 가진 보증 주장으로 확장 | 공식 지침의 COU·신뢰성 원리, D101 확장 | https://www.fda.gov/media/154985/download |
| ADJ-02 | 허용 변경 범위·필수 검증·앵커 이후 누적 효과 계약; 범위 밖이면 확대 | 2025 PCCP 지침, 승인 절차와 검사 생략 구분 | https://www.fda.gov/media/166704/download |
| ADJ-03 | 의도된 기능의 위험에 따라 검사 엄밀성을 결정 | 2026 CSA, 2023 ICH 위험관리 지침 | https://www.fda.gov/media/188844/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q9r1-quality-risk-management |
| ADJ-04 | 공용 데이터·오라클·도구·판정 계약을 공통 원인 노드로 모델링; 독립 검토 | 2026 은행 모델 위험 지침의 유추, 생성형·에이전트 AI 자체 제외 | https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm |
| ADJ-05 | 필수 검증을 보존하면서 정보가치로 검사 순서·순차 조치를 선택 | 구조물의 적응형 검사·POMDP, D101 비용 모형은 별도 추정 | https://doi.org/10.1016/j.ress.2021.107891 ; https://doi.org/10.1016/j.strusafe.2021.102140 ; https://doi.org/10.1016/j.ress.2021.107912 |
| ADJ-06 | 영향·현재성·결정·게시 감사 뷰를 정확하게 증분 유지, 전수 계산과 대조 | DBSP 계산 보장, 의미적 타당성 보장은 아님 | https://arxiv.org/abs/2203.16684 ; https://doi.org/10.1145/3665252.3665271 |
| ADJ-07 | 근거의 정정·철회·중요 새 증거 감시, 일률 TTL 금지, historical/current 분리 | Cochrane·PRISMA-LSR·출판 상태 인프라 | https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-iv ; https://www.prisma-statement.org/lsr ; https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/ ; https://www.crossref.org/crossmark/ |
| ADJ-08 | 확률 기반 생략은 손실·분모 고정, 독립 보정, 보류·다중검정 이후에만 | 조건부 통계 보장, 독립성·교환가능성·유효한 라벨 필요 | https://arxiv.org/abs/2101.02703 ; https://arxiv.org/abs/2208.02814 ; https://doi.org/10.1214/24-aoas1998 |
| ADJ-09 | 운영 중 순차 감시 및 변화 시 위험 보장 재점검, 어려운 항목 보류 | 시간 균일 구간과 온라인 보정, 의료 선택적 예측의 제한된 실증 | https://doi.org/10.1214/20-AOS1991 ; https://www.jmlr.org/beta/papers/v25/22-1218.html ; https://www.nature.com/articles/s41598-026-40637-w |
| ADJ-10 | 최근 변경 벤치마크 및 별도 프로젝트의 요구·patch·테스트를 독립 평가에 활용 | 공개 데이터·변경 이력, 실제 사람 시간/전 영향 gold 미제공 | https://arxiv.org/abs/2402.02961 ; https://github.com/gitbugactions/gitbug-java ; https://github.com/jhy/jsoup/issues/2235 ; https://github.com/jhy/jsoup/commit/0a4b830ccb9df906c11d154c774e14fb2eb5deff ; https://jsoup.org/news/release-1.18.3 |
| ADJ-11 | A–E 짝 비교에서 누락 수, 사람·분/변경, 증분 불일치, 결측·재현 실패를 함께 측정; 안전·효율을 별도 반증 | D101 실험 설계, 위험 기반 검증·증분 계산·통계 방법에 근거 | https://www.fda.gov/media/188844/download ; https://arxiv.org/abs/2203.16684 ; https://doi.org/10.1214/24-aoas1998 ; https://doi.org/10.1214/20-AOS1991 |
