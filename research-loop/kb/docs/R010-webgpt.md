---
id: R010-webgpt
question_id: R010
domain: requirements-engineering
source: webgpt
title: 요구사항 충돌과 일관성 판정
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #10 — 조건·단위·범위가 다른 요구사항을 섣불리 충돌로 판단하지 않으면서 실제 모순을 드러내는 규칙을 마련한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R010 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R010 연구보고서 — 요구사항 충돌·불일치의 조기 탐지, 계량, 협상 및 그래프 관리

조사 기준일: 2026-11-29. 대상: 대화에서 요구를 수집하고 AI 에이전트가 설계·구현·시험을 수행하며 한 명의 인간이 최종 채택을 결정하는 지식 그래프 기반 개발관리 체계.

## 0. 요약 및 판정

**결론: 요구사항 충돌을 문장 간 유사도 분류 문제로만 다루지 말고, 버전이 고정된 요구사항과 도메인 전제의 공동 만족 가능성, 조건부 실현 가능성, 이해관계자의 가치 선택이라는 세 문제로 분리해야 한다.** 본 보고서는 다음의 혼합 체계를 우리 시스템에 권고한다.

1. 대화 원문과 규범적 요구사항을 분리하고, 각 요구사항을 원자적 제약·정량 조건·시간 범위·출처·권한으로 정규화한다.
2. 용어집의 개념 ID와 명시적인 그래프 경로로 비교 후보를 만든다. 규칙과 언어 모델은 후보를 생성하고, 산술 및 논리 제약은 SAT/SMT로 검증하며, 시간 의존적 반응은 상태 전이/실현 가능성 검사로 다룬다.
3. 충돌 시 최소 충돌 집합, 활성 조건, 도메인 전제 버전, 반례 또는 불만족 증거를 기록한다. 충돌을 나타내는 이항 간선만으로는 세 개 이상의 제약이 함께 만드는 충돌을 표현할 수 없으므로 독립된 충돌 사건 노드를 둔다.
4. 탐지율뿐 아니라 비교 범위·미형식화 비율·미해결 충돌·수정 비용을 측정한다. 검사를 하지 않은 영역을 무충돌로 표시하지 않는다.
5. 협상은 대안 생성과 결과의 계산까지 자동화하되, 우선순위 변경·필수조건 완화·잔여 위험 수용·채택은 권한 있는 인간의 판정으로 남긴다. 변경한 에이전트의 자기 승인은 금지한다.

근거: IREB CPRE Glossary (https://cpre.ireb.org/en/downloads-and-resources/glossary), Zowghi & Gervasi (2003; https://doi.org/10.1016/S0950-5849(03)00100-9), van Lamsweerde et al. (1998; https://doi.org/10.1109/32.730542), Junker (2004; https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php), Katis et al. (2022; https://ntrs.nasa.gov/citations/20220007510). 위 다섯 항목은 이 문헌들의 결합에 따른 **프로젝트 적용 제안**이며 우리 체계에서의 실측 성과는 not found.

### 0.1 근거의 등급과 가정

- [정립] 수학적 정의·공개 표준·논리적으로 도출되는 성질. 성립 범위와 전제를 명시한다.
- [실측] 연구자의 특정 데이터와 방법에 대한 측정값. 다른 팀에 대한 보장이 아니다.
- [실무] 전문 기관의 교육·운영 지침 또는 실제 사례에서 쓰인 절차.
- [논쟁/한계] 일반화·형식화의 충실성·분류·가치 판단에 관한 미확정 문제.
- [제안] 우리 그래프에 맞춰 설계한 템플릿·게이트·지표·예제. 예제 수치와 정책은 설명용이지 실측값이나 이미 승인된 규칙이 아니다.
- not found: 본 조사에서 확인 가능한 원문/초록/표에서 요청한 증거를 확보하지 못했다는 뜻이다. 존재하지 않는다는 증명은 아니다.

가정: 하나의 비교 기준선(baseline)에는 같은 요구사항 논리 ID의 활성 버전이 최대 하나 있다. 미래의 조건부 요구와 과거 요구의 버전은 보존하되 현재 적용 여부는 명시한다. 인간이 최종 판단하는 운영 조건을 그대로 채택한다. 실제 코드·온톨로지·기존 충돌 데이터의 전체 실사나 솔버 실행은 하지 않았으므로 아래의 클래스·속성·URI·상태·임계값은 제안이다. 조사 방식은 일반 웹 검색, 출판사 원문, 저자 공개 프리프린트, 공식 규격과 기술보고서 검토이며, 체계적 문헌고찰의 검색 누락률을 보장하지 않는다.

### 0.2 시드 출처 검증

| 시드 | 확인 결과 | 접근 한계 |
|---|---|---|
| https://www.sciencedirect.com/science/article/abs/pii/S0950584903001009 | Didar Zowghi, Vincenzo Gervasi, 2003, Information and Software Technology 45(14), 993–1009, On the interplay between consistency, completeness, and correctness in requirements evolution. DOI https://doi.org/10.1016/S0950-5849(03)00100-9 | 직접 요청 403; 출판사 색인 및 UTS 저자 프리프린트 https://opus.lib.uts.edu.au/bitstream/10453/4025/3/2003000440.pdf 확인. 출판사 정오표 https://doi.org/10.1016/j.infsof.2003.11.005 에서 논리 기호 등의 인쇄 오류 확인. |
| https://link.springer.com/article/10.1007/s10515-024-00452-x | Alexander Elenga Gärtner, Dietmar Göhlich, 2024, Automated Software Engineering 31, article 49, Automated requirement contradiction detection through formal logic and LLMs. | 공개 본문 §4–6 확인. |
| https://cpre.ireb.org/en/downloads-and-resources/downloads | IREB 공식 자료실. CPRE 용어집 https://cpre.ireb.org/en/downloads-and-resources/glossary 및 Brand, Häußer, Steiger, Tesar, Requirements Elicitation Handbook v2.2.0 (2025-08-12), §1.3.2, §4 확인. | 핸드북 URL https://cockpit-v1.ireb.org/media/pages/downloads/cpre-requirements-elicitation-handbook/55b1fceef7-1754985576/advanced_level_elicitation_handbook_en_v2.2.0.pdf |

## 1. 정의: 무엇을 충돌이라 부를 것인가

### 1.1 요구사항의 일관성과 이해관계자 충돌은 같은 개념이 아니다

[실무] IREB의 요구사항 충돌(requirements conflict)은 공동으로 만족할 수 없는 둘 이상의 요구 또는 요구를 둘러싼 둘 이상의 이해관계자의 불일치를 포괄한다. 일관성(consistency)은 요구사항 집합에 모순되는 진술이 없는 정도이고, 협상(negotiation)은 이해관계자가 갈등 해결을 위한 합의에 이르는 과정이다. 따라서 논리적으로 함께 가능한 두 목표도 예산 배분이나 가치 우선순위에 대한 반대가 있으면 협상 대상이다. 출처: https://cpre.ireb.org/en/downloads-and-resources/glossary

[정립/이론] Zowghi와 Gervasi의 3C 틀에서 consistency는 지식 집합 내부의 모순 부재, completeness는 특정 맥락에서 요구하는 지식에 대한 충족, correctness는 형식적 기준 또는 고객의 사업 목표 충족이라는 관점으로 다룬다. 요구를 삭제해 일관성을 회복해도 완전성을 잃을 수 있고, 새 사실을 추가해 완전성을 높이는 중에 충돌이 나타날 수 있다. 프리프린트의 진화 단계 증명 의무를 참조하되 본 보고서는 정오표가 존재하는 출판본의 수식을 그대로 복사하지 않고 아래와 같이 검사 의무를 재정의한다. 출처: https://doi.org/10.1016/S0950-5849(03)00100-9 ; https://opus.lib.uts.edu.au/bitstream/10453/4025/3/2003000440.pdf ; https://doi.org/10.1016/j.infsof.2003.11.005

### 1.2 형식적 작업 정의

[정립] 고전 논리와 제약 충족의 의미에 맞춰 다음 기호를 사용한다. 근거: https://microsoft.github.io/z3guide/docs/logic/propositional-logic/ ; https://doi.org/10.1109/32.730542 ; https://z3prover.github.io/papers/programmingz3

- R = {r₁,…,rₙ}: 같은 기준선에서 비교하는 요구사항 버전의 유한 집합. n=|R|.
- D: 승인된 도메인 전제의 논리식 집합. 물리적 한계, 상태의 배타성, 자원 상한, 정책 불변조건 등을 포함한다.
- φᵢ: 요구사항 rᵢ를 표현하는 논리식. 규범적 요구와 관찰 사실을 섞지 않는다.
- C: 비교할 맥락/경계조건의 논리식. 예: 제품 버전, 시나리오, 작업 상태, 환경 입력, 적용 기간.
- SAT(F): F의 모든 제약을 동시에 만족하는 적어도 하나의 허용된 모형이 존재함. UNSAT(F): 그러한 모형이 없음. ∧는 논리곱, ¬는 부정, ⇒는 함의, ⊨는 의미론적 함의, ⊥는 거짓이다.
- F(R,D,C) = (∧D) ∧ C ∧ (∧ᵢ φᵢ). 문헌의 정의를 우리 버전/맥락 체계에 적용한 표기다. D∧C의 자체 만족 가능성과 도달 가능성을 먼저 확인한다.

| 구분 | 검사 정의(프로젝트 작업 정의) | 해석 및 출처 |
|---|---|---|
| 만족 가능성 satisfiability | SAT(F) | 가능한 조합이 하나 이상. 모든 운영 조건에서 동작 가능하다는 뜻은 아님. https://microsoft.github.io/z3guide/docs/logic/propositional-logic/ |
| 논리적 불일치 logical inconsistency | UNSAT(F) | 명시된 전체 제약을 만족하는 모형 없음. https://doi.org/10.1109/32.730542 |
| 직접 모순 contradiction | D∧C가 가능하고 동일 상태/대상의 φᵢ와 φⱼ가 함께 참일 수 없음. 특히 P와 ¬P. | 단어 반의 관계만으로는 충분하지 않음. https://link.springer.com/article/10.1007/s10515-024-00452-x |
| 비호환 incompatibility | D∧C∧φᵢ∧φⱼ가 UNSAT이면서 각 요구 단독은 SAT; 일반화하면 요구 부분집합에 대해 UNSAT | 명시적 부정 없이도 제약 범위, 자원·시간이 맞지 않으면 발생. https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php |
| 중복 redundancy | 기준선에서 rᵢ를 빼도 D∧C∧(∧ⱼ≠ᵢ φⱼ) ⊨ φᵢ. 즉 그 식과 ¬φᵢ의 결합이 UNSAT. 전제 집합 자체는 SAT이어야 함. | 논리적 중복과 기록상의 동일 출처/이해관계자 중복은 다름. 제거는 별도 결정. https://microsoft.github.io/z3guide/docs/logic/propositional-logic/ |
| 동치 equivalence | D∧C ⊨ (φᵢ ⇔ φⱼ) | 서로 함의. 유사 표현, 단방향 강화와 구별. https://microsoft.github.io/z3guide/docs/logic/propositional-logic/ |
| 조건부 충돌 divergence | 가능한 경계조건 B에서 D∧B∧(∧ᵢ φᵢ)가 UNSAT; 관련 요구 중 하나라도 제외하면 SAT인 최소 집합. | KAOS의 divergence 개념을 정적 표기로 나타낸 것. 원전은 시나리오·시간 위치에서 B의 가능성도 요구한다. https://doi.org/10.1109/32.730542 |
| 이해관계자 갈등 stakeholder conflict | 어떤 이해관계자가 특정 요구 또는 대안에 동의하지 않음. | 의견 불일치는 SAT 여부와 독립적이다. https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 실현 가능성 realizability | 허용 환경 입력의 모든 이력에 대해 요구를 만족하는 인과적 출력 전략이 존재 | 단일 가능한 입력·출력 궤적의 존재보다 강함. https://ntrs.nasa.gov/citations/20220007510 |
| 불완전 completeness gap | 명시해야 하는 알려진 사실/요구가 기준선에 누락됨. | 모순 없음과 별도 검사. https://doi.org/10.1016/S0950-5849(03)00100-9 ; https://cpre.ireb.org/en/downloads-and-resources/glossary |

φᵢ가 조건부인 경우 φᵢ = (gᵢ ⇒ eᵢ)로 나타낼 수 있다. gᵢ는 활성 조건, eᵢ는 의무/효과이다. 둘 다 정적 제약인 단순 사례에서 충돌 검사 조건은 다음과 같다.

    SAT(D ∧ C ∧ gᵢ ∧ gⱼ)
    UNSAT(D ∧ C ∧ gᵢ ∧ gⱼ ∧ eᵢ ∧ eⱼ)

효과별 단독 SAT도 확인한다. 첫 줄은 함께 활성화될 수 있는 맥락이 있다는 의미이며 둘째 줄은 그 맥락을 조건으로 공동 만족 모형이 없다는 의미이다. 그러나 효과와 맥락 사이의 관계가 환경 입력에 따라 변하면 gᵢ∧gⱼ에서 모든 효과가 모순인지를 검사하는 것만으로는 일부 하위 맥락에서의 실패를 놓칠 수 있다. 환경 변수 u와 결정 변수 y를 구분하고 가능한 u 중 공동 출력을 허용하지 않는 값을 찾아야 한다. 정적 근사는 다음과 같다.

    ∃u : A(u) ∧ ¬∃y : [D(u,y) ∧ φ₁(u,y) ∧ … ∧ φₙ(u,y)]

A(u)는 환경 전제, y는 제어 가능한 변수, u는 비제어 입력이다. u에 대한 도달 가능성/유효 범위가 맞는지 확인한다. 시간 문제에서는 현재 및 과거 입력만으로 출력을 정하는 전략 σ를 대상으로 한다.

    ∃ causal strategy σ, ∀ admissible input traces u : (u,σ(u)) ⊨ R

위는 FRET의 실현 가능성 개념을 설명하기 위한 추상 표기이며 FRETish 원문 문법이나 솔버 구현 전체와 동일하지 않다. 출처: https://ntrs.nasa.gov/api/citations/20220007510 ; https://github.com/NASA-SW-VnV/fret/blob/master/fret-electron/docs/_media/exports/realizabilityManual.md

**예제(제안)**: 정상 상태에서 자동 채택을 허용하고 비상 상태에서 금지하는 요구는 normal과 emergency가 상호 배타적이면 모순이 아니다. 반대로 비상 상태와 미리 정의한 자동 채택 허용 조건이 동시 발생하면 명확한 권한 규칙 없이 충돌한다. SAT 결과를 무조건 허용 판정으로 바꾸어서는 안 된다. 출처(기법): https://link.springer.com/article/10.1007/s10515-024-00452-x ; https://doi.org/10.1016/j.infsof.2012.06.013

### 1.3 분류 체계

[제안] 하나의 ConflictRecord에 여러 분류가 붙을 수 있게 한다. 정규화된 분류는 다음과 같다.

| 코드 | 유형 | 검사/해결 방향 |
|---|---|---|
| DIRECT | 동일 대상·동일 조건의 직접 모순 | 부정, 양립 불가 상태/수치 검사 |
| CONTEXT | 서로 다른 조건이 중첩되어 발생하는 충돌 | 조건 교집합과 도달 가능성 검증 |
| RESOURCE | 공유 자원·예산·용량의 초과 | 합계 제약 및 다항 코어 |
| TEMPORAL | 순서, 기간, 상태 전이, 기한 충돌 | 상태 모델/시간 논리 |
| REFINEMENT | 상위 요구의 의무를 하위 설계가 유지하지 못함 | 함의·정제·추적 경로 검사 |
| REDUNDANCY | 동치 또는 다른 요구에 의해 함의되는 중복 | 중복 후보, 별도 병합 판정 |
| TERM_OR_UNIT | 용어 ID/단위/측정 기준 불일치 | 정의 확정 이전에는 UNKNOWN |
| VALUE | 이해관계자 가치, 목적함수, 우선순위 갈등 | 대안 비교·권한 있는 협상 |
| ASSUMPTION | 도메인 전제의 충돌/누락 | 사실의 출처 및 범위 검증 |
| VERSION | 이전·현재 버전의 잘못된 혼합 | 기준선/버전 적용성 수정 |

근거: van Lamsweerde, Darimont, Letier, 1998, IEEE TSE 24(11), 908–926, https://doi.org/10.1109/32.730542 ; Gärtner & Göhlich 2024, https://link.springer.com/article/10.1007/s10515-024-00452-x ; IREB 2025 핸드북 §4, https://cpre.ireb.org/en/downloads-and-resources/downloads . 위 코드들은 문헌 분류를 그대로 전재한 것이 아니라 우리 업무에 맞춘 제안이다.

## 2. 충돌의 양을 어떻게 측정하는가

### 2.1 절대적 개수와 문헌의 불일치 비율

[정립/연구] Anthony Hunter와 Sébastien Konieczny, 2005, Approaches to Measuring Inconsistent Information, Inconsistency Tolerance, LNCS, pp.191–236, §4 Definition 2는 지식 기반 Δ의 비호환 비율을 다음으로 정의한다. https://doi.org/10.1007/978-3-540-30597-2_7 ; 공개 원문 https://www.cril.fr/~konieczny/papers/mek.pdf

    I_ratio(Δ) = |MI(Δ)| / |Δ|

MI(Δ)는 Δ의 포함관계상 최소 불일치 부분집합 전체이고, |·|는 원소 수다. Δ가 비어 있으면 분모 0이므로 NA 처리한다. 값은 충돌 코어 수/논리식 수이지 확률이나 0~1로 제한된 비율이 아니다. 하나의 요구가 여러 코어에 포함될 수 있다. 같은 논리적 내용을 하나의 식에 묶느냐 여러 식에 나누느냐에 따라 달라지는 문법적 민감성도 있다. 이 출처의 단순 비율만으로 중요도나 코어 중첩을 판단하면 안 된다.

[정립/연구] 최소 불일치 집합 개수 I_M=|MI(Δ)|, 문제에 관여하는 논리식 수 I_P=|∪MI(Δ)| 같은 절대 척도도 연구되었다. Hunter & Konieczny, 2008, KR, pp.358–366, https://dblp.org/rec/conf/kr/HunterK08.html ; 관련 척도 정리와 정의 https://ijcai.org/proceedings/2011/438 . 우리 시스템에 그대로 적용할 때는 Δ에 도메인 전제를 포함하는지, 전제를 고정한 채 요구만 세는지를 고정해야 한다.

[제안] 아래부터는 도메인 전제와 맥락을 고정하고 비교 대상 요구사항의 버전 집합 R을 단위로 삼는다. 전제가 자체 불만족이면 이 척도를 계산하기 전에 모델 오류로 처리한다. MI_D,C(R)를 고정 D,C하의 최소 불만족 요구집합으로 정의하고 중복 ID를 제거한다. 여러 맥락에서 동일 코어가 생길 경우 '코어 구조 수'와 '코어×맥락 사건 수'를 분리한다.

### 2.2 프로젝트 대시보드 지표와 분모

[제안] 아래 값은 표준 산업 기준이 아니라 재현 가능한 운영 정의다. 승인 기준선 b, 규칙집 v, 검사 시점 t, 도메인 전제집 d, 맥락집 c를 같이 기록한다. 표의 계산은 고유 ID/버전 단위이며 n은 활성 요구사항 버전 수다.

| 지표 | 정확한 계산식 | 단위·분모 및 해석 |
|---|---|---|
| 전수 쌍 밀도 | d_all = c₂ / [n(n−1)/2] | c₂=확인된 2원 충돌 쌍 수. 무순서 전체 쌍 수가 분모. 전수 확인하지 않았으면 관측 하한 또는 NA. |
| 적격 쌍 밀도 | d_eligible = c₂ / |E| | E=사전 고정한 비교 적격 쌍 집합. 제외 사유/규칙 버전 필요. 미검사 쌍이 있으면 하한. |
| 검사 쌍 충돌 비율 | d_checked = c₂ / |T| | T=판정 가능한 검사 완료 적격 쌍, UNKNOWN 제외. 전수 밀도로 부르지 않음. |
| 적격 비교 완료율 | q_pair = |T|/|E| | 후보 선정률이 아닌 확정 판정률. TIMEOUT/UNKNOWN은 완료 수에 미포함. |
| 형식화 범위 | q_formal = |R_formal|/n | 검증 가능한 형식 변환이 확인된 활성 요구 수/활성 요구 수. 형식화된 일부 문장만 검증하면 별도 표시. |
| 요구 관여율 | d_req = |∪MI_D,C(R)|/n | 하나 이상의 확인된 최소 충돌 코어에 속한 고유 요구 수/활성 요구 수. 불완전 열거이면 관측 하한. |
| 코어 발생 비율 | d_core = |MI_D,C(R)|/n | 최소 코어 수/활성 요구 수. 1 초과 가능. Hunter–Konieczny 비율의 고정 전제 응용. |
| 미해결 관여율 | d_open = |{r∈R : r가 미해결 확인 충돌에 포함}|/n | 활성 요구 중 미해결 충돌에 노출된 비율. 승인 예외와 진짜 수정 완료를 분리한다. |
| 검사 범위별 불명확률 | q_unknown = n_unknown / n_checks | 검사 결과가 UNKNOWN/timeout인 호출 수/전체 수행 호출 수. 호출별 및 요구별로 별도 집계. |
| 제안 대안 해결률 | q_resolution = n_verified_resolved / n_confirmed_due | 관측 기간 내 해결 예정인 확인 충돌 중 판정·재검증 완료 수. 보류, 예외 수용, 단순 기각 제외. |
| 재발률 | q_reopen = n_reopened / n_closed_at_risk | 고정 후속 관측 기간 동안 다시 열린 사건 수/그 기간에 관찰 가능한 종료 사건 수. |
| 알려진 사실 완전성 | q_known = |K_written| / |K_required| | 해당 범위에서 이미 확인하여 쓰기로 한 사실 중 근거와 함께 기록된 사실 수/전체 알려진 필수 사실 수. |

모든 분모가 0이면 NA 또는 not applicable, 결측을 0으로 바꾸지 않는다. E는 비교 우선순위/후보 생성 규칙을 실험 전에 정하고, T는 E의 부분집합으로 관리한다. q_pair=1이라고 해서 E 자체가 완전한 것은 아니다. 겉보기 밀도가 낮아도 코어 크기, 영향 경로, 필수 요구 여부를 별도로 표시한다. 근거: https://www.cril.fr/~konieczny/papers/mek.pdf ; https://doi.org/10.1016/S0950-5849(03)00100-9 ; https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://link.springer.com/article/10.1007/s10515-024-00452-x . 이 운영 지표의 산업 보편 목표치 및 정규화된 충돌 밀도의 공식 표준 임계값: not found.

예시(설명용 산술): n=100, 전체 쌍=4,950, 적격 E=200, 판정 완료 T=120, 확인된 2원 충돌=8이면 d_all의 관측 하한=8/4,950≈0.162%, d_eligible 하한=8/200=4%, d_checked=8/120≈6.67%, q_pair=120/200=60%이다. 6.67%를 전체 요구의 충돌률이라고 쓰면 안 된다. 두 쌍이 아니라 3원 이상 코어가 발견되면 d_req와 d_core에도 별도 반영한다. 숫자는 본 보고서에서 만든 예제이며 외부 실측값이 아니다.

### 2.3 검출기의 성능 정의와 기저율

[정립] 고정된 평가 단위(예: 요구 버전 쌍)와 전문가 판정의 기준 라벨을 사용한다.

    Precision = TP/(TP+FP)
    Recall = TP/(TP+FN)
    F1 = 2·Precision·Recall/(Precision+Recall)
       = 2TP/(2TP+FP+FN)
    Accuracy = (TP+TN)/(TP+TN+FP+FN)
    FPR = FP/(FP+TN)
    prevalence = (TP+FN)/(TP+TN+FP+FN)

TP=실제 충돌을 충돌로 탐지, FP=충돌 아닌 것을 충돌로 탐지, FN=놓친 실제 충돌, TN=충돌 아님을 충돌 아님으로 판정. 분모 0은 NA로 보고한다(원 논문이 0으로 보고했으면 원 보고를 명시). macro-F1은 클래스별 F1 산술평균, weighted-F1은 실제 클래스 표본 수로 가중한 F1 평균이다. 원문 근거: https://link.springer.com/article/10.1007/s10515-024-00452-x ; https://doi.org/10.1371/journal.pone.0344174

[정립/산술] 실제 충돌 비율 π, 재현율 r, 거짓 양성률 f라면 기대 정밀도 p는

    p = rπ / [rπ + f(1−π)].

예시: π=0.01, r=0.8, f=0.02인 가상 조건이면 p≈28.8%. 전부 무충돌이라고 답하는 검출기가 π=0.01에서 정확도 99%를 얻는 것도 가능하다. 이는 위 정의로부터 직접 계산한 예시이며 실측이 아니다. 따라서 낮은 기저율에서는 정확도만으로 채택하면 안 된다.

## 3. 탐지 방법의 평가: 무엇이 어느 정도 검증되었나

### 3.1 대표 실험 및 비용 비교

다음 표의 숫자는 각 연구 원문 또는 연구자가 공개한 초록/보고서의 수치다. 분류 단위와 평가 자료가 서로 다르므로 단일 순위표로 해석하지 않는다. 정밀도·재현율·비용을 원자료에서 확인하지 못한 칸은 not found로 표기했다.

| 연구(저자·연도·발표처) | 방법/자료 | 정밀도·재현율 및 기타 결과 | 비용/검증의 범위 | 출처 URL |
|---|---|---|---|---|
| Gärtner & Göhlich (2024), Automated Software Engineering 31:49 | ALICE: 제어된 자연어, 논리 질문 트리와 GPT-3 비교. 자료 1은 방법 개발용 87쌍, 실제 충돌 61쌍 | ALICE P=83%, R=75%, Acc=72%; GPT-3 단독 P=80%, R=32%, Acc=47% | 개발용 자료라 독립 외부 검증과 다름. 단위 쌍. | https://link.springer.com/article/10.1007/s10515-024-00452-x |
| 같은 연구 자료 2 | 실제 전기버스 요구 1,071쌍, 수동 라벨 | ALICE P=94%, R=60%, Acc=99%; GPT-3 단독 P=0%, R=0%, Acc=97%(논문 보고) | 실제 양성의 40%를 놓침. 단일 연구, 비용 not found | https://link.springer.com/article/10.1007/s10515-024-00452-x |
| 같은 연구 자료 3 | 전기버스 요구 3,916쌍, 전체에 대한 수동 정답 라벨 없음 | ALICE P=86%, GPT-3 P=0%; 전체 재현율 not found | ALICE 약 4시간; GPT-3 약 0.9초/쌍, 약 1시간. 병렬 처리 미사용. | https://link.springer.com/article/10.1007/s10515-024-00452-x |
| Sarwosri, Umi Laili Yuhana, Siti Rochimah (2024), IEEE Access 12, 174330–174342 | 규칙 기반 시스템(RBS)과 클러스터링; 공개 자료 4개 435문장, 비공개 자료 2개 420문장 | RBS 정확도 0.52; Agglomerative/Mean-Shift+RBS의 정확도 개선 23%라고 저자가 보고(상대/절대 구분 not found); P/R not found | RBS 1.6초라는 계산시간, K-means+RBS 시간 97% 감소 보고. 1.6초의 정확한 분모와 하드웨어 및 전체 P/R 표는 확보하지 못함. | https://doi.org/10.1109/ACCESS.2024.3503678 ; https://doaj.org/article/d570c1fcc846418a9139e252776e27ee |
| Luangwiriya & Kongkachandra (2023), ECTI-CIT Transactions 17(1), 82–94 | 개념 그래프, 태국 통신사 과금 시스템에서 NFR XML 프레임 353개 추출 | 프레임 추출 P=0.36, R=0.92, F=0.52. 20개 NFR 관련 대표 충돌, 실제 충돌 2개 NFR 및 잠재 충돌 2개 NFR 보고 | **추출 성능이지 충돌 검출 P/R이 아님**. 충돌 자체의 P/R 및 비용 not found. | https://doi.org/10.37936/ecti-cit.2023171.248531 ; https://ph01.tci-thaijo.org/index.php/ecticit/article/view/248531 |
| Ali, Dalpiaz, Giorgini (2013), Information and Software Technology 55(1), 35–57 | RE-Context, 치매 환자 스마트홈 맥락 목표모형과 SAT 기반 분석 | 불일치 확인 요청 27회 중 수정 필요 3회, 태스크 충돌 29개, 핵심 대안 그룹 192개 중 충돌 그룹 184개. 독립 전체 정답 기준 P/R not found | 참여자가 만든 90노드/25,560 대안 모형 약 30분; 확장 실험 참조. | https://doi.org/10.1016/j.infsof.2012.06.013 ; https://rali.bournemouth.ac.uk/wp-content/uploads/2015/03/Raian_Ali_et_al_IST_Reasoning_With_Contextual_Requirements_Detecting_Inconsistency_and_Conflicts.pdf |
| Escalona, Urbieta, Rossi, Garcia-Garcia, Robles Luna (2013), Journal of Systems and Software 86(12), 3024–3038 | NDT 모델 기반 웹 요구 합의, 스페인 안달루시아 문화유산 Mosaico 실 프로젝트 | 공개 출판사 초록은 탐지 시간 절감 보고. 구체 P/R, 시간 절감 수치 not found | 모델 기반 절차의 실증 사례지만 원문 실험 표 접근 제한. | https://doi.org/10.1016/j.jss.2013.05.045 ; https://www.sciencedirect.com/science/article/abs/pii/S0164121213001337 |
| Katis, Mavridou, Giannakopoulou, Pressburger, Schumann (2022), NASA/TM–20220007510 | FRETish, 실현 가능성 검사, 최소 unrealizable core와 반례. FSM 자동조종 상태기계, Lift Plus Cruise, Infusion_Manager 등 사례 | 형식 모델에 대한 분석. 자연어 전체 충돌 P/R not found | FSM에서 JKind AE-VAL 버전 1,524.82초 대비 Z3 이용 최적화 0.6초 보고. 해당 사례의 솔버 실행 비교이며 사람의 모델링 비용은 별도. | https://ntrs.nasa.gov/citations/20220007510 ; https://ntrs.nasa.gov/api/citations/20220007510/downloads/TechnicalReport__FRET_Realizability_Checking.pdf?attachment=true |
| Fantechi, Gnesi, Passaro, Semini (2023), IEEE RE | GPT-3.5 자연어 요구 불일치, 전문가 판단과 비교한 예비 연구 | 본 조사에서 전체 수치 not found | 저자 기관 초록/공식 학회 초록 확인, 전문 접근 제한. | https://doi.org/10.1109/RE57278.2023.00045 ; https://arpi.unipi.it/handle/11568/1205447 |
| Fantechi, Gnesi, Semini (2025), IEEE RE, pp.519–526 | 규칙 기반 클러스터링+LLM; RE Open Data의 보안 요구 문서에 충돌 주입 | 두 지표 향상 보고, 정확한 P/R not found | 인위적 충돌 주입, 공개 초록 확인; 비용 not found. | https://doi.org/10.1109/RE63999.2025.00062 ; https://conf.researchr.org/details/RE-2025/RE-2025-re-next--papers/19/Combining-Established-and-Emerging-Techniques-to-Detect-Inconsistencies-in-Requireme |
| Wang, Jiang, Bai, Zou, Xue, Zhang, Luan (2026), PLOS ONE 21(3):e0344174 | SBERT+SimCSE 이중 인코더·전이학습, TRAINNLI(30,000), CDN, WorldVista, OPENCOSS 등 | TRAINNLI의 인코더 비교에서 macro/weighted F1 각각 89.6%. 교차 도메인 이진 분류의 weighted P/R/F1은 약 99.8%이나 소수 Conflict 클래스 재현율 저하; 개별 수치 not found | 학습/추론 비용 not found. 해당 논문 본문 검색 색인 확인, 직접 열기는 실패. 데이터·코드 공개 https://doi.org/10.6084/m9.figshare.29589251 | https://doi.org/10.1371/journal.pone.0344174 |
| Hammouda, Aljabari, Hamad, Jarrar (2026), LREC 2026 | AraREQ, LLM 보조 아랍어화 및 수동 증강 약 27,000쌍, 4개 LLM 비교 | few-shot에서 특히 소수 충돌 클래스 개선 보고. 충돌 클래스별 P/R not found | 데이터/코드 공개, 논문 초록 및 연구팀 페이지 확인. 비용 not found. | https://aclanthology.org/2026.lrec-1.553/ ; https://sina.birzeit.edu/ArReqConflicts/ |

자료 공개 범위에 주의한다. ALICE는 전기버스 자료 중 익명화한 210쌍과 별도로 연구용 자료를 제공한다고 본문 §5.1에 설명한다. 따라서 전체 1,071쌍 또는 3,916쌍을 전부 공개 데이터라고 보아서는 안 된다. https://link.springer.com/article/10.1007/s10515-024-00452-x . 한국어의 비정형 채팅 요구와 다항 충돌에 대해 검출기들을 공통 테스트셋에서 재현한 실험, 총 비용(개발자/리뷰어 시간과 API 비용을 포함), 장기간 유지보수 비용 절감의 인과적 비교, 한 명 인간과 여러 에이전트가 공동 작업하는 지식 그래프 환경의 실측: not found.

### 3.2 규칙 기반과 언어 모델의 역할 분리

[실측/해석] ALICE의 핵심은 정형적인 요구 문장 쌍에 대해 대상 일치, 효과 포함관계, 효과 배타성·비호환성, 조건의 존재·동치·동시 성립 여부를 단계적으로 묻는 것이다. 같은 실험에서 LLM 단독은 높은 정확도에도 실제 충돌을 못 찾았다(자료 2). 저자도 다항 충돌의 처리와 상위 수준 요구 검증을 후속 문제로 남겼다. 출처: https://link.springer.com/article/10.1007/s10515-024-00452-x

[제안] 기계적으로 검사할 수 있는 수치·단위·상태 조건은 규칙과 솔버를 우선한다. 약한 에이전트는 템플릿 채움, 개념 후보 찾기, 근거 인용, 누락 필드 제출로 제한한다. 언어 모델의 판단은 candidate 또는 normalization proposal이지 확인 충돌이나 승인으로 기록하지 않는다. 특히 P/R이 낮은 단계의 후보 제거를 되돌릴 수 있어야 한다. 모델 기반 검출이 더 적합한 영역: 동일 출력 변수에 대한 규칙 충돌, 다항 자원 제약, 상위 목표와 하위 정제, 전이 충돌. 순수 분류가 더 적합한 영역: 미정의 용어, 의미상 가까운 요구의 후보 검색, 비정형 발화의 분해. 근거: https://link.springer.com/article/10.1007/s10515-024-00452-x ; https://doi.org/10.1016/j.infsof.2012.06.013 ; https://doi.org/10.37936/ecti-cit.2023171.248531

### 3.3 모델 기반과 솔버 보조의 규모 한계

[실측] Ali 등(2013)의 저자 원문 Fig.17에서 노드/대안 수와 처리 비용을 분리한 예:

| 목표·태스크 노드 수 | 대안(variant) 수 | 대안 도출 ms | 불일치 검사 ms | 핵심 대안 그룹 도출 ms |
|---:|---:|---:|---:|---:|
| 42 | 108 | 273 | 53 | 288 |
| 64 | 2,565 | 1,224 | 1,351 | 23,076 |
| 90 | 15,300 | 7,553 | 3,926 | 100,339 |
| 90 | 25,560 | 10,424 | 12,006 | 1,819,126 |
| 150 | 104,976 | 21,861 | 63,868 | 2,348,941 |

AMD Athlon 64 X2 5000+, RAM 4GB 환경; 변형 모형은 원 모형 부분을 복제해 작성. 대안 개수와 조건 간 관계에 민감하며, 같은 노드 수라도 대안 수가 증가하면 큰 차이가 발생한다. 위 표는 논문의 해당 표 일부 수치를 옮겨 비교한 것이며 현재 하드웨어 예상 시간은 아니다. https://doi.org/10.1016/j.infsof.2012.06.013 ; https://rali.bournemouth.ac.uk/wp-content/uploads/2015/03/Raian_Ali_et_al_IST_Reasoning_With_Contextual_Requirements_Detecting_Inconsistency_and_Conflicts.pdf

[실측/기법] NASA FRET 사례는 환경 입력/시스템 출력 타입 지정, 합성적 분해, 진단용 코어, 반례를 지원한다. 정적 SAT로는 미래 입력과 시간에 의존하는 의무를 충분히 판단하지 못한다. FRET 보고서의 특정 FSM 최적화 0.6초는 다른 모든 모형의 실행시간 상한이 아니다. https://ntrs.nasa.gov/api/citations/20220007510/downloads/TechnicalReport__FRET_Realizability_Checking.pdf?attachment=true

## 4. 우리 개발관리 체계에 적용하는 요구사항 정규화

### 4.1 원문에서 제약으로

[제안] 대화 발화를 원본 노드로 유지하고, 하나의 검증 가능한 의무마다 RequirementVersion 노드를 생성한다. 추출 작업의 목적은 원문의 표현을 예쁘게 고치는 것이 아니라 주어, 의무, 조건, 검증 방법과 누락된 사실을 명시하는 것이다.

템플릿(우리용):

    [scope]에서 [trigger/condition]이 성립하면
    [actor/system]은 [object/quantity]에 대해
    [modality] [comparator, value, unit / required state or action]을
    [temporal scope / deadline / duration] 내에 만족해야 한다.
    검증: [measurement/acceptance predicate].
    전제: [domain fact version IDs].
    출처: [utterance version/span or external clause].
    우선순위/강제력: [hard/soft, priority, authority].

근거: IREB 템플릿·출처·요구사항 품질 용어 https://cpre.ireb.org/en/downloads-and-resources/glossary ; FRETish 구조화 자연어 https://ntrs.nasa.gov/citations/20220009659 ; ALICE 제어된 자연어 https://link.springer.com/article/10.1007/s10515-024-00452-x . 템플릿은 직접 인용이 아니다.

| 필드 | 형식/정규화 규칙 | 누락/오류 처리 |
|---|---|---|
| reqId, versionId | 지속 ID와 불변 버전 ID 분리 | 원문 해시와 버전 생성 활동 저장 |
| sourceUtterance, span | 원문 버전 ID와 문장 위치 | 임의의 근거 생성 금지 |
| subjectId, targetId, propertyId | 용어집의 정규 개념 URI, 인스턴스 식별자 | 매핑이 여러 개면 후보와 UNKNOWN |
| modality | obligation, prohibition, permission, preference, observation 중 선택 | should를 임의로 must로 승격 금지 |
| operator, quantityKind, value, unit | 비교 연산자, 정확한 수치, 단위/차원 | 단위 없는 값 또는 다른 측정 기준은 미정 |
| metricId, aggregation, denominator, population | 지표 정의·집계 방식·분모·표본 범위 | 같은 이름이어도 다른 분모면 비교 보류 |
| conditionAST | 비교식·AND·OR·NOT·열거형·명시적 예외 | 조건 미작성과 무조건 true를 분리 |
| temporalScope | 시작/종료, 포함 경계, 즉시/기한/지속, 기준 시계 | 절대/상대 시각, 현실/시뮬레이션 시간 구분 |
| applicableProduct, release, board, mode | 범위 URI 및 버전 | 범위 미정은 모든 제품이라는 뜻이 아님 |
| priority, hardness, ownerAuthority | hard/soft, 서열, 요구 출처, 결정권자 | 승인되지 않은 기본값은 제안 상태 |
| domainAssumptionIds | 전제 버전, 신뢰 상태, 적용 범위 | 가정의 부재는 부정의 증거가 아님 |
| verificationPredicate, testPlan | 관측/판정 방법과 테스트 ID | 확인 가능한 승인 조건이 없으면 보완 요청 |
| supersedes / refines / exceptionTo | 유형이 구분된 관계, 이전 버전의 종료 시점 | 문자열 비교로 기존 요구를 덮어쓰지 않음 |

측정 단위와 차원 어휘의 근거: QUDT 공식 온톨로지 https://www.qudt.org/ ; provenance 근거 W3C PROV-O https://www.w3.org/TR/prov-o/ ; 구조 검증 W3C SHACL https://www.w3.org/TR/shacl/ . 표의 세부 필드는 프로젝트 제안이다.

### 4.2 수치, 조건, 시간, 우선순위의 실제 정규화

[제안, 예시] 같은 propertyId에 대해서만 비교한다.

- 수량: 2분과 120초는 동일한 시간 단위로 바꿀 수 있다. 하지만 요청당 지연과 배치 완료 시간, 평균과 p95, 비용 원화와 비용 지수는 별개 지표다. 허용구간 Iᵢ, Iⱼ가 같은 측정 대상에 대해 동시에 적용되면 Iᵢ∩Iⱼ=∅가 비호환의 증거다. 온도 등 오프셋이 있는 단위는 곱셈만으로 환산하지 않는다. 일반 선형 변환은 x_canonical=a·x_original+b. a는 환산 계수, b는 오프셋. 근거: https://www.qudt.org/
- 분모: 정시율에서 만료 주문만 분모인지 완료 주문만 분모인지, 비율인지 percentage point 변화인지 정의한다. 원래 사용자 의도 및 지표 버전을 보존한다. 서로 다른 분모의 수치를 같은 변수에 묶지 않는다. 근거(정의/완전성): https://cpre.ireb.org/en/downloads-and-resources/glossary
- 조건: '자동 채택 가능'과 '검증 실패 시 금지'는 전자가 허용인지 의무인지부터 확인한다. permission을 obligation으로 바꾸면 가짜 충돌이 생긴다. gᵢ∧gⱼ의 가능성은 도메인 모델에서 확인한다. 근거: https://doi.org/10.1109/32.730542 ; https://link.springer.com/article/10.1007/s10515-024-00452-x
- 시간: [a,b) 반열린 구간을 내부 기본값으로 제안하되 원문 경계가 닫힌 구간이면 그대로 기록한다. 기한의 기준 이벤트, 시간 단위, 경계 포함 여부, release/version 효력 기간을 저장한다. 시간 t에서 발생한 조건 A에 대해 G(A→F_[0,d] B)는 개념적으로 모든 t에서 A가 발생하면 t~t+d 안에 B가 참이어야 함을 뜻한다. G=항상, F_[0,d]=지정 시간 구간 내 적어도 한 번, d=시간 상한. '한 번', '지속', '상태에 머무는 동안'을 서로 바꾸지 않는다. 시간논리/실현가능성 근거: https://ntrs.nasa.gov/citations/20220007510
- 우선순위: hard는 충족해야 할 제약, soft는 만족을 최대화할 선호, priority는 비교용 서열 또는 승인된 가중치다. 요구의 출처 권한과 심각도도 별도 필드다. 서로 상충하는 hard를 가중치로 몰래 soft로 바꾸지 않는다. 근거: https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php ; https://cpre.ireb.org/en/downloads-and-resources/downloads

### 4.3 제어된 도메인 전제와 사례

[제안] D에는 실제로 채택한 사실만 넣되 불명확한 가정은 가정 노드로 저장하고 실행 시 어떤 변형을 사용했는지 기록한다. 요구의 논리식과 실제 시스템의 관측을 같은 그래프에서 의미 구분 없이 합치지 않는다. 예를 들어 승인 작업자를 actorA와 actorB로 분리하는 것이 단순히 문자열이 다른 두 계정이 아니라 실제로 같은 주체인지 확인할 수 있어야 한다.

예제: r₁=모든 채택에는 작성자와 다른 승인자 필요. r₂=자동 채택 에이전트가 자신의 변경을 승인해야 함. D={해당 작업을 만든 주체와 자동 채택 주체는 동일}. C={최종 채택}. r₁, r₂는 D∧C에서 공동 만족 불가능하다. 해결 후보는 승인 역할 분리, 자동 승인에서 자동 증거 제출로 수정, 명시적인 인간 승인으로 변경이다. C가 단순 초안 작성이면 조건이 달라 결과가 달라진다. 위는 사용자 운영 조건에 따른 구성 예이고 실제 충돌이 이미 존재한다는 진술이 아니다. 근거: https://doi.org/10.1109/32.730542 ; https://www.w3.org/TR/prov-o/

## 5. 최소 충돌 집합과 자동 진단

### 5.1 MUS, UNSAT core, MCS의 구분

[정립] 고정 D,C가 SAT일 때 U⊆R은 다음을 만족하면 MUS(minimal unsatisfiable subset), 즉 포함관계상 최소 불만족 부분집합이다.

    UNSAT(D ∧ C ∧ ∧_{r∈U} φ_r)
    ∀r∈U: SAT(D ∧ C ∧ ∧_{q∈U\{r}} φ_q)

여기서 U는 요구 버전 집합. 최소(minimal)는 어느 원소도 빼지 못한다는 뜻이며, 최소 크기(minimum cardinality)는 모든 MUS 가운데 원소 수가 가장 작은 집합이라는 더 강한 개념이다. 일반 솔버의 UNSAT core는 불만족을 증명하기에 충분한 부분집합일 뿐 자동으로 MUS인 것은 아니다. https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php ; https://cdn.aaai.org/AAAI/2004/AAAI04-027.pdf ; https://z3prover.github.io/papers/programmingz3

MCS(minimal correction subset)는 제거하면 전체가 만족 가능해지는 포함관계상 최소 제거 집합이다.

    SAT(D ∧ C ∧ ∧_{r∈R\M} φ_r)
    ∀m∈M: UNSAT(D ∧ C ∧ ∧_{r∈(R\M)∪{m}} φ_r)

고정 전제 아래 모든 MUS를 적어도 하나씩 건드리는 최소 hitting set을 제거하면 모순이 해소된다. 이는 모든 불만족 집합에 최소 불만족 부분집합이 존재한다는 유한 집합의 성질에서 도출된다. MCS는 제거 후보를 뜻할 뿐 삭제 승인이나 전체 완전성 보장이 아니다. 관련 근거: https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php ; https://doi.org/10.1016/S0950-5849(03)00100-9

### 5.2 실행 알고리즘과 그래프 기반 증분 검사

[제안] Z3 등의 SAT/SMT solver에 불변 전제를 고정하고 각 요구 버전마다 고유 활성 리터럴 aᵢ를 부여한다. SMT에는 aᵢ⇒φᵢ를 등록하고 검사 시 필요한 aᵢ만 assumptions로 활성화한다. core의 리터럴을 버전 URI로 역변환한다. 개념적 절차:

    check_baseline(D,C,R):
        if SAT(D and C) != SAT: return ASSUMPTION_ERROR_OR_UNKNOWN
        result = check(D,C,active_requirement_ids)
        if result == SAT: record SAT witness and scope; return
        if result == UNKNOWN: record timeout/reason; return
        U = solver.unsat_core()
        for r in stable_order(U):
            z = check(D,C,U excluding r)
            if z == UNSAT: U = U excluding r
            if z == UNKNOWN: mark minimality unproven
        verify UNSAT(D,C,U)
        verify SAT(D,C,U excluding r) for every r in U
        persist core, witnesses, model version, status

최소성의 모든 제거 검사에서 SAT가 확인된 경우에만 minimality=VERIFIED. 순서에 따라 다른 MUS가 나올 수 있다. 삭제 기반 축소는 처음 코어 크기 m에 대해 최대 m번의 추가 검사로 축소 시도 가능(최종 재확인 비용은 별도). 계산 시간은 각 SAT/SMT 호출 난이도에 의존한다. QuickXplain(Junker, AAAI 2004)은 분할 정복과 제약 선호 순서에 따른 설명 추출 방법으로, 많은 코어와 완화 후보가 생길 수 있음을 지적한다. https://cdn.aaai.org/AAAI/2004/AAAI04-027.pdf ; https://z3prover.github.io/papers/programmingz3

그래프 경로 후보 생성(제안):

    new RequirementVersion
      -> constrains -> Property/Resource/State
      <- constrains <- active RequirementVersion
    new RequirementVersion
      -> refines / dependsOn -> RequirementVersion
      -> constrains -> shared Property/Resource
      <- constrains <- active RequirementVersion
    changed DomainAssumptionVersion
      <- assumes <- RequirementVersion
      <- affects <- ConflictRecord

공유 자원·타입·별칭·상위 하위 요구·시간 상태의 경로를 포함한다. 단어가 같지 않아도 같은 단위·개념 URI·자원에 닿으면 후보가 된다. 반대로 동음이의어를 URI로 분리한다. 전역 불변조건(예산/권한 등)은 모든 영향 범위에 포함한다. 이름 그래프끼리 무차별 합집합하지 말고 승인 기준선에 지정된 그래프만 사용한다. 독립 부분의 분해가 성립하려면 연결 변수와 전제를 빠뜨리지 않아야 한다. 관련 근거: https://www.w3.org/TR/rdf11-concepts/ ; https://ntrs.nasa.gov/citations/20220007510 ; https://doi.org/10.1016/j.infsof.2012.06.013

### 5.3 쌍 검사만으로 발견되지 않는 예제

[제안, 가상] 병렬 에이전트 작업 3개에 대해 동시에 같은 작업 자원 4단위씩을 보장하라는 r₁:x₁≥4, r₂:x₂≥4, r₃:x₃≥4가 있다고 가정한다. 자원 단위는 임의의 동일 단위이고 D={x₁,x₂,x₃≥0, x₁+x₂+x₃≤10}. C={세 작업이 함께 실행}.

| 검사 | 가능한 값 또는 결과 |
|---|---|
| r₁,r₂ | (4,4,0) SAT |
| r₁,r₃ | (4,0,4) SAT |
| r₂,r₃ | (0,4,4) SAT |
| r₁,r₂,r₃ | 최소 합 12>10, UNSAT |

따라서 {r₁,r₂,r₃}가 MUS이며 어느 쌍도 충돌하지 않는다. 완화안은 하나의 작업을 다른 시간대에 배치, 용량을 12 이상으로 확장(가능성과 비용 확인), 하나의 보장량을 2 이하로 낮춤(권한 확인) 등이 있다. 이 예는 계산을 통해 만든 것이며 실제 장비 자원 규칙이 아니다. 근거: https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php . 불만족에는 만족하는 반례 모형이 존재하지 않으므로 코어와 모순 유도(12>10)를 증거로 보존한다. 이와 별도로 각 요구 제거 시의 SAT witness를 저장해 최소성을 증명할 수 있다.

## 6. 협상: 논리 증명과 가치 결정 분리

### 6.1 실무에서 확인된 절차

[실무] IREB의 Requirements Elicitation Handbook v2.2.0, §4는 충돌 식별, 분석, 해결, 해결 기록으로 업무를 나누며 합의, 타협, 투표, 변형안 정의, 권한자 결정(overruling)을 해결 기법으로 제시한다. §4.4는 전제, 제약, 검토한 대안, 선택 이유, 결정권자 및 기여자를 보존하도록 설명한다. 출처: Anja Brand, Dominik Häußer, Patrick Steiger, Michael Tesar, 2025, IREB Handbook, https://cockpit-v1.ireb.org/media/pages/downloads/cpre-requirements-elicitation-handbook/55b1fceef7-1754985576/advanced_level_elicitation_handbook_en_v2.2.0.pdf

[연구/기법] KAOS의 van Lamsweerde, Darimont, Letier (1998)는 충돌 경계조건과 목표 분석을 통해 목표 수정, 예외, 대상/책임의 특수화 등 해결 변환을 검토한다. https://doi.org/10.1109/32.730542 ; 저자 논문 공개 사본 https://www.panda.sys.t.u-tokyo.ac.jp/kushiro/ReferencePaper/Requirements%20engineering/00730542.pdf . WinWin Spiral Model의 Barry Boehm, Alexander Egyed, Julie Kwan, Dan Port, Archita Shah, Ray Madachy (1998), Computer 31(7), 33–44는 USC 통합 도서관 시스템에 관한 15팀 사례를 제시한다. https://ieeexplore.ieee.org/abstract/document/689675 . 협상 유형별로 일반적인 비용 절감 수치 및 이 프로젝트에 맞는 최적 회의 횟수는 not found.

[제안] 인간 판정자는 매번 코딩 전에 질문을 받는 대신 변경 후보의 의사결정 카드 묶음을 받는다. 다음 단계로 넘겨도 되는 것은 되돌릴 수 있는 초안과 검증 활동뿐이다. 확인된 hard 충돌을 해결하지 않은 채 채택 가능한 설계 기준선으로 승격하지 않는다.

| 해결 유형 | 실무 동작 | 재검증 및 승인 |
|---|---|---|
| NORMALIZE | 오기, 단위 환산, 동일 개념 매핑 수정 | 의미를 바꾸지 않았는지 독립 검토, 재실행 |
| CLARIFY_CONTEXT | 조건을 배타적으로 구분 또는 적용 범위 명시 | 도달 가능성, 경계 사례, 상위 의무 확인 |
| REFINE | 목표를 더 작은 요구로 분해, 순서/책임/변형안 도입 | 부모 의무 유지, 누락 여부 검증 |
| RELAX | 시간·예산·정량 목표 조정 | 원 요구 소유자의 권한과 영향 분석 |
| REPLACE | 다른 해결책 또는 요구 버전으로 대체 | 이전 버전 폐기 효력·새 버전 충족 증거 |
| ACCEPT_RISK | 시간 제한 있는 예외/위험 수용 | 권한·만료·재검사 조건; hard 예외 가능 여부 자체를 사전 정책에 규정 |
| REJECT_CANDIDATE | 가짜 충돌 판정(배타 맥락/파서 오류 등) | 근거 및 가정 저장. 전제가 바뀌면 다시 연다. |
| ESCALATE | 권한 부족 또는 이해관계자 의견 차이 | 결정 대기. 작성 에이전트는 최종 승인 불가. |

근거: https://cpre.ireb.org/en/downloads-and-resources/downloads ; https://doi.org/10.1109/32.730542 ; https://doi.org/10.1016/S0950-5849(03)00100-9 . 위 상태 및 권한 정책은 우리 체계에 맞춘 제안이다.

### 6.2 선택 대안을 수치화하는 법

[제안] hard 제약 H와 soft 요구 S를 분리한다. 가능한 해 x에 대해 soft s의 위반 지시함수 v_s(x)=1(위반), 0(충족), w_s≥0은 사전에 승인한 중요도/페널티다. 가능한 대안에서 아래 최적화 모델을 사용할 수 있다.

    minimize Σ_{s∈S} w_s v_s(x)
    subject to D, C, all h∈H being satisfied

동일 단위가 아니면 각 soft 지표를 사전 정의한 무차원 utility나 명시적 비용으로 바꾼다. H 자체가 UNSAT이면 위 최적화는 해결하지 못하므로 합의/변경 없이는 채택 불가. w_s가 아직 미결이면 임의의 가중치 대신 Pareto 대안을 보여준다. 모든 목적을 최소화하는 표기에서 대안 x가 y를 지배한다는 뜻은 모든 k에 대해 f_k(x)≤f_k(y)이고 적어도 한 k에서 엄격한 부등식이 성립하는 것이다. 비지배 대안들 사이의 최종 선택은 판단 권한 문제다. 위 식은 제약 최적화의 간단한 응용이며 본 프로젝트가 이미 채택한 목적함수는 아니다. 근거: Junker 2004의 선호에 따른 완화 https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php ; Z3 soft constraints 및 optimization 문서 https://docs.rs/z3/latest/z3/struct.Optimize.html ; IREB 협상 https://cpre.ireb.org/en/downloads-and-resources/glossary

예시(가상): 응답 속도와 변경 감사 완전성 간의 선택에서는 원래의 요구, 하한, 비용·효과의 단위, 잔여 위험, 근거의 신뢰 상태, 승인자가 선택할 사항을 함께 제시한다. 예를 들어 일부 비용이 예상값이고 다른 비용이 실측값이라면 둘을 구분한다. 정량 실험이 없어 비용/효과를 계산할 수 없다면 not found로 남기고 필요한 시험을 제안한다.

### 6.3 왜 합의를 논리로 대체할 수 없는가

[논쟁/한계] SAT가 여러 해를 반환해도 어느 해가 공정한지, 사용자에게 가치가 있는지, 불확실성이 있는 비용을 감수할지 답하지 않는다. 같은 이해관계자가 어떤 목표를 포기하는지에 따라 문제는 달라진다. 우선순위가 부여된 논리 모델은 그 우선순위를 전제할 뿐 정당화하지 않는다. 따라서 사전에 위임되지 않은 목표 완화나 권한 변경은 사람에게 올린다. 출처: https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://cpre.ireb.org/en/downloads-and-resources/downloads ; https://doi.org/10.1109/32.730542 ; https://doi.org/10.1016/S0950-5849(03)00100-9 . 에이전트끼리 여러 번 합의하는 것이 독립 인간 검토를 대체할 수 있다는 검증 결과: not found.

## 7. 오탐·미탐·조합 폭발 및 중요한 반대 사례

| 실패 조건 | 오탐/미탐 메커니즘 | 우리 쪽 대응 | 근거 |
|---|---|---|---|
| 상호 배타적인 맥락 | 효과만 보면 반대이나 동시 활성화되지 않음 | 조건 교집합 SAT와 도달 가능성 검사, 동일 시점/객체 확인 | https://doi.org/10.1109/32.730542 ; https://link.springer.com/article/10.1007/s10515-024-00452-x |
| 조건이 전혀 활성화되지 않음 | 함의식이 공허하게 참(vacuous), SAT가 무의미해짐 | guard별 가능성 및 트리거 커버리지 검증 | https://ntrs.nasa.gov/citations/20220007510 |
| 불완전한 전제 D | 누락된 물리·업무 규칙이 실제 충돌을 숨기거나 불가능한 경계조건을 허용 | 출처/버전 있는 전제, 경쟁 가정별 비교, UNKNOWN | https://doi.org/10.1109/32.730542 ; https://doi.org/10.1016/S0950-5849(03)00100-9 |
| 잘못되거나 자체 충돌한 전제 | D가 이미 UNSAT이면 모든 요구 쌍의 검사도 실패 | D 자체 검사; 모델 오류를 요구 충돌과 분리 | https://microsoft.github.io/z3guide/docs/logic/propositional-logic/ |
| 자연어 변환 오류 | 주체·수식 범위·부정·단위·조건 누락 | 원문 span, 정규 표현의 역설명 및 독립 확인 | https://link.springer.com/article/10.1007/s10515-024-00452-x |
| 소수 양성 클래스 | 정확도/weighted F1가 높아도 충돌 재현율 낮음 | 양성별 confusion matrix, 미탐 감사, 도메인별 테스트 | https://link.springer.com/article/10.1007/s10515-024-00452-x ; https://doi.org/10.1371/journal.pone.0344174 |
| 클러스터링·그래프 후보 누락 | 후보로 올라오지 않은 교차 모듈·간접 공유 자원 충돌 | 보수적 블로킹, 교차 클러스터 표본검사, 전역 제약 | https://doi.org/10.1109/ACCESS.2024.3503678 ; https://doi.org/10.1109/RE63999.2025.00062 |
| 다항 충돌 | 모든 쌍 SAT, 전체 UNSAT | 자원·예산·상태 연결요소 단위 검사, MUS | https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php |
| 조합 폭발 | 변형·코어가 지수적으로 증가할 수 있음 | 증분 검사, 시간 제한, 최초 코어와 열거 상태 구별 | https://cdn.aaai.org/AAAI/2004/AAAI04-027.pdf ; https://doi.org/10.1016/j.infsof.2012.06.013 |
| SAT이나 실현 불가능 | 일부 환경에서만 가능, 미래 입력을 알아야 함 | 입력/출력 분리, 인과 전략 실현 가능성 | https://ntrs.nasa.gov/citations/20220007510 |
| 불일치를 없애기 위한 삭제 | 요구 삭제로 일관성 향상, 고객의 알려진 요구 누락 | 3C 검증, 버전 이력/근거와 수용 권한 | https://doi.org/10.1016/S0950-5849(03)00100-9 |
| 가치 갈등 | 수학적 양립이 가능해도 비용·권리·선호의 불일치 | 이해관계자와 권한자 선택 기록 | https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 이전/새 버전 혼합 | 변경 전 요구와 변경 후 요구가 동시에 활성화 | 기준선 활성 버전 선택; migration overlap 별도 명시 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.w3.org/TR/prov-o/ |

조합 수의 계산: n개 요구의 무순서 쌍은 n(n−1)/2, 비어 있지 않은 모든 부분집합 수는 2ⁿ−1이다. 예를 들어 n=1,000이면 전체 쌍 499,500개다. 이는 수학적 계산이며 실제 솔버가 반드시 모든 부분집합을 탐색한다는 뜻은 아니다. MUS 개수 자체가 지수적으로 많아질 수 있어 '모든 코어를 구했다'는 주장에는 종료 상태가 필요하다. 근거: https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php

[논쟁/한계] RDF/OWL의 모델론적 추론만으로 필수 필드 누락을 검출하는 것과, 지정 데이터 그래프에 대한 SHACL 제약 검증은 별개 문제다. 그래프 저장 사실과 외부 솔버가 증명한 논리 명제도 구분한다. 규칙과 제약의 범위에 대한 정확성 없이 지식 그래프 전체의 무충돌을 보장할 수 없다. 근거: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/shacl/ . 자동 형식 변환의 무오류 보증, LLM 합의의 완전성, 모든 값 충돌에 대한 표준 해결 알고리즘: not found.

## 8. 지식 그래프 충돌 기록 설계

### 8.1 스키마·인스턴스·이름 그래프

[정립] W3C RDF 1.1 Concepts and Abstract Syntax (2014)는 트리플 기반 그래프와 기본 그래프 및 이름 그래프를 갖는 데이터셋을 정의한다. 이름 그래프는 구분 가능한 데이터 단위이지만 이름만으로 해당 그래프의 신뢰나 활성 버전이 정해지지는 않는다. PROV-O(2013)는 Entity, Activity, Agent 및 파생/생성/연관 관계를 정의하고, SHACL(2017)은 데이터 그래프를 shapes graph의 조건에 대해 검증한다. 출처: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/

[제안] 기존 스키마(TBox/RBox)와 인스턴스(ABox) 구분을 유지한다. 아래 이름과 관계는 도입 제안이지 기존 저장소의 실제 이름이 아니다.

| 그래프/층 | 주요 기록 |
|---|---|
| Schema (TBox/RBox) | Requirement, RequirementVersion, Condition, DomainAssumptionVersion, ConflictRecord, ConflictCore, DetectionRun, Witness, Alternative, Decision, AuthorityGrant, AdoptionVerdict; 관계 정의 |
| g:utterances | 발화 원문, 작성 주체, 생성 시점, span |
| g:req-baseline | 활성 요구 버전, 정규 AST, 조건, 효력, 원문 연결 |
| g:domain | 도메인 사실·가정·용어집·단위·버전 |
| g:conflict-evidence | 검사, 후보, 코어, 반례·증명, 판정 |
| g:negotiation | 검토 대안·의견·결정·권한·보류 |
| g:design-code-test | 설계 조각·체크리스트·코드 변경·시험·채택 및 추적 관계 |
| g:history | 변경 전 버전, 종료한 충돌 사건, 과거 기준선 및 검증 결과 |

추적 경로: UtteranceVersion → derivedRequirement → RequirementVersion ← affects ← ConflictRecord → resolvedBy → Decision → authorizes → NewRequirementVersion → refinedBy → DesignPieceVersion → implementedBy → CodeChange → verifiedBy → TestRun → judgedBy → AdoptionVerdict. 충돌 발견 당시 설계 조각이 없는 경우 빈 경로를 허용하되, 충돌 해결·승인 이후에는 새 버전에 대한 필수 추적 링크를 확인한다. 위 경로는 RE 추적성과 PROV-O를 우리 도메인에 적용한 제안이다. https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.w3.org/TR/prov-o/

### 8.2 충돌 사건의 필수 레코드

| 필드/관계 | 카디널리티 제안 | 의미 |
|---|---|---|
| conflictId | 1 | 지속 사건 ID; 코어와 별개 |
| affectedRequirementVersion | 1..* | 정확한 버전 URI; 자기모순이면 1, 상호 충돌이면 2 이상 |
| detectedAgainstBaseline | 1 | 검증한 활성 요구 목록/기준선 해시 |
| type, severity | 1..*, 1 | 충돌 유형, 심각도와 이유 |
| applicableCondition | 1..* 또는 explicit Unknown | 충돌하는 조건·경계·시나리오·시간 |
| assumptionVersions | 0..* | 도메인 사실·전제의 버전 목록; 빈 집합도 명시 |
| detectionRun | 1..* | 알고리즘, 규칙, 솔버/모델, 프롬프트 버전, 시간 제한, 결과 |
| coreMembers | 0..* | 최소 또는 미축소 코어와 minimality 상태 |
| witness / proof | 확인 충돌이면 1..* | 조건 모형, UNSAT 증거, 반례 궤적, 최소성 SAT witness, 원본 파일 hash |
| classificationConfidence | 0..1 | 후보 분류기의 점수이며 논리 증명의 신뢰도와 별도 |
| disposition, status | 1씩 | 해결 방식과 수명주기 상태 구별 |
| alternatives | 0..* | 대안별 변경 요구, 영향, 비용, 확인되지 않은 전제 |
| authorityRequired | 1..* | 요구 소유자, 독립 검토자, 최종 채택자 등 권한 역할 |
| raisedBy, changeAuthor, reviewedBy, decidedBy | 각각 기록 | 행위 주체와 실제 동일성 확인 |
| decision, rationale, acceptedRisk, expiresAt | 종료 시 조건부 필수 | 선택 이유·수용 잔여 위험·예외 만료 |
| supersededBy, verificationRun, retestTrigger | 조건부 필수 | 변경 후 버전, 재검증 결과, 자동 재개 조건 |

근거: IREB 2025 §1.3.2, §4.4 https://cockpit-v1.ireb.org/media/pages/downloads/cpre-requirements-elicitation-handbook/55b1fceef7-1754985576/advanced_level_elicitation_handbook_en_v2.2.0.pdf ; NASA FRET https://ntrs.nasa.gov/citations/20220007510 ; W3C PROV-O https://www.w3.org/TR/prov-o/ . 공용 표준이 이 필드를 모두 요구한다는 증거는 not found; 위 표는 본 프로젝트용 합성 설계다.

### 8.3 예시 인스턴스(가상 TriG, 실행·검증하지 않음)

    @prefix ex: <urn:example:re:> .
    @prefix prov: <http://www.w3.org/ns/prov#> .
    @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

    ex:conflictGraph {
      ex:C001 a ex:ConflictRecord, prov:Entity ;
        ex:affects ex:R1v2, ex:R2v1, ex:R3v4 ;
        ex:againstBaseline ex:B017 ;
        ex:underCondition ex:ConcurrentTasks ;
        ex:assumes ex:Capacity10v1 ;
        ex:conflictType ex:Resource ;
        ex:core ex:Core001 ;
        ex:detectedBy ex:Run018 ;
        ex:hasEvidence ex:Proof001 ;
        ex:status ex:Confirmed ;
        ex:disposition ex:Pending ;
        ex:requiresAuthority ex:RequirementOwner, ex:IndependentReviewer,
                             ex:HumanAdopter .
      ex:Core001 a ex:ConflictCore ;
        ex:member ex:R1v2, ex:R2v1, ex:R3v4 ;
        ex:minimality ex:Verified .
      ex:Proof001 a ex:UnsatEvidence ;
        ex:explanation "required capacity >= 12; available capacity <= 10" ;
        ex:hasRemovalWitness ex:WitnessRemoveR1, ex:WitnessRemoveR2,
                             ex:WitnessRemoveR3 .
      ex:Run018 a ex:DetectionRun, prov:Activity ;
        ex:result ex:UNSAT ;
        prov:used ex:B017, ex:Capacity10v1 .
      ex:C001 prov:wasGeneratedBy ex:Run018 .
    }

예시의 ex:Verified는 §5.3의 산술로 확인한 최소성 표시 예시이며 실제 솔버 실행을 주장하지 않는다. 실제 운용에서는 증거 객체(제거별 대입 값/검사 출력/해시), 실제 실행 시간 및 버전 등이 포함되어야 한다. 근거: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://ntrs.nasa.gov/citations/20220007510

### 8.4 검증 정책: SHACL과 솔버 역할을 나눈다

[제안] SHACL Core로 필수 속성·자료형·참조 대상 클래스·카디널리티를 검사한다. SHACL-SPARQL 또는 외부 질의로 조건부 상태와 그래프 경로를 검사한다. 아래는 의미적 규칙 목록이며 구체 구문은 구현할 때 테스트한다.

- status=Confirmed라면 정확한 affectedRequirementVersion, condition, baseline, detectionRun, evidence 필수.
- disposition=Revised라면 교체된 버전과 재검증 결과, 결정자의 authorityGrant 필수.
- status=ResolvedVerified라면 승인된 해결 결정과 현재 기준선에 대한 검증 기록 필수. 새 버전이 다른 충돌을 만들지 않는지 검사한다.
- status=AcceptedException라면 원인 코어를 그대로 보존하고 만료 시점과 재검사 조건을 필수화한다.
- 승인 활동의 실제 agent identity가 변경 작성 agent identity와 같으면 정책 위반. 동일 인간이 요구를 제안한 것과 변경 작성·검토 역할을 맡은 것을 구분한다. 비교할 주체가 없거나 동일성 판정이 미정이면 승인하지 않는다.
- 적용 범위가 바뀌거나 requirement version, domain assumption, rule version, solver/normalizer semantics가 바뀌면 기존 검사 결과를 stale로 표시한다.
- knownFact 목록에 속한 필수 근거가 모두 명시되었는지 검사한다. 장문이라는 이유로 완전성 PASS하지 않는다.

SHACL의 graph conformance와 SAT/SMT의 논리 만족 가능성은 다른 출력이다. 전자는 기록 형상 검증, 후자는 명시된 명제/제약의 검사에 사용한다. 근거: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ ; https://microsoft.github.io/z3guide/docs/logic/propositional-logic/

## 9. 개발 단계별 게이트와 에이전트 업무 분배

[제안] 다음 상태 흐름은 단일 인간이 최종 판정하는 운영 방식에 맞춘 것이다. 중간 단계에서 인간에게 매번 질문할 필요는 없지만 모르는 사항을 조용히 채워 확정하는 것도 금지한다.

| 단계 | 자동 실행 | 통과 조건 및 실패 동작 |
|---|---|---|
| G0 발화 수집 | 원문 노드와 요구 후보, 출처 span 생성 | 원문 유실 금지 |
| G1 정규화 | 용어집 링크, 필수 필드, 조건·단위·시간 AST 추출 | 의미 미정은 UNKNOWN과 질문 목록; 초안 상태 유지 |
| G2 증분 검사 | 새/수정 요구의 영향 경로, 쌍 및 관련 연결요소 검사 | 전제 일관성 및 비교 범위 확인, 후보/UNSAT/UNKNOWN 분리 |
| G3 충돌 진단 | 최소 코어 축소, 조건/반례, 대안 생성 | 확인 충돌·형식화 실패를 근거와 함께 결정 대기 |
| G4 설계 초안 | 각 요구 버전에서 설계 조각과 checklist 도출 | 미해결 hard 관련 조각은 채택 가능한 설계가 아님. 독립 부분 작업은 명시적 범위 내 허용 |
| G5 독립 검토 | 변경 작성자와 다른 검토 주체가 근거 및 영향 검사 | 자기 승인 금지, 규칙집 검사 및 권한 확인 |
| G6 최종 채택 | 인간이 대안·예외·승인 판정, 확정 요구 버전 생성 | 승인된 기준선 및 검증 계약을 확정 |
| G7 동기화·회귀 | 설계·코드·시험·판정 그래프 동기화, 역방향 영향 검사 | 연결 누락·stale·변경 영향은 새 사건으로 기록 |

설계/코드 동기화 뒤에도 과거의 요구 충돌을 다시 검토한다. 요구 버전 변화뿐 아니라 상위 목표, 도메인 전제, 테스트 의미 변경도 재개 사유다. 지표는 기준선별 산출물로 고정해 과거 결과가 자동 덮어쓰기 되지 않게 한다. 근거: https://doi.org/10.1016/S0950-5849(03)00100-9 ; https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.w3.org/TR/prov-o/

약한 에이전트에게 제공할 기계적인 작업 인터페이스(제안):

    normalize_requirement(utteranceVersionId, glossaryVersionId)
    validate_required_fields(requirementVersionId, shapeVersionId)
    enumerate_candidates(requirementVersionId, baselineId, ruleVersionId)
    check_constraints(requirementVersionIds, assumptionSetId, contextId)
    extract_core(detectionRunId, budget)
    build_conflict_record(coreId, evidenceIds)
    submit_alternatives(conflictId, alternativeIds)
    request_adoption(conflictId, authorityRequired)
    replay_resolution(conflictId, newBaselineId)

각 API가 받아야 하는 것은 문자열 제목이 아니라 고유 버전 ID다. 반환값은 SAT/UNSAT/UNKNOWN 및 근거 ID, 검사 범위, 누락 사항으로 구성한다. 최종 결정 API의 권한 검사는 다른 API와 분리한다. 기술 근거: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ ; https://z3prover.github.io/papers/programmingz3

## 10. 우리 체계에서 먼저 할 실증 연구

[제안] 도입은 전체 문서 재작성보다 작고 검증 가능한 기준선부터 시작한다. 자연어 자동 분류기 성능과 그래프 정합성, 형식 검사의 효율성을 분리하는 실험을 설계한다.

### 10.1 비교 팔과 평가 단위

| 팔 | 비교 방식 | 관측 목적 |
|---|---|---|
| A | 독립 리뷰어 또는 기존 프로세스 | 현재 기준선 |
| B | 용어집/문장 규칙 + 그래프 후보 | 저비용 정형 충돌 탐지 |
| C | B + LLM 후보·정규화 | 언어 다양성 보완, 후보 FP/FN |
| D | C + SAT/SMT·시간 검증 + MUS | 다항 충돌·조건부 모순, 진단 증거 |
| E | D + 협상 카드·독립 승인 게이트 | 해결/재검증 및 인간 시간 |

동일 요구 기준선, 동일 원문, 동일 도메인 전제, 동일 예산으로 비교한다. 원자료의 충돌 빈도와 인위 주입 자료의 충돌 빈도를 분리한다. 학습 및 시험 데이터는 같은 요구의 버전/표현 변형이 양쪽에 들어가지 않도록 논리 ID·모듈·프로젝트 단위로 나눈다. 합의하지 못한 라벨은 disputed로 남기고 해결 가능한 단위에서 성능을 계산한다. 근거: https://link.springer.com/article/10.1007/s10515-024-00452-x ; https://doi.org/10.1371/journal.pone.0344174 ; https://doi.org/10.1109/RE63999.2025.00062

### 10.2 시험 시나리오 목록

| 구분 | 예시 | 정답의 핵심 |
|---|---|---|
| 양성 | 같은 지표/분모, 같은 맥락에서 겹치지 않는 구간 | UNSAT 및 해당 두 버전 |
| 양성 | 명시적 반의어 없음, 공유 자원 용량 초과 | 다항 코어 |
| 양성 | 상위 요구의 제한을 하위 요구가 약화 | 정제 실패 증거 |
| 양성 | 환경 입력에 따라 선택 가능한 출력이 없음 | 실현 불가능 반례 |
| 음성 | 정상/비상 조건의 배타성 | SAT 또는 적절한 비교 제외 |
| 음성 | 단위 환산만 다름 | 동치/중복, 충돌 아님 |
| 음성 | 이전 버전과 새로운 승인 버전 | 활성 버전만 검사 |
| 경계 | 단위·분모·조건 누락 | UNKNOWN |
| 경계 | 이해관계자 동의 없음, 논리적으로 SAT | VALUE 사건 |
| 경계 | 두 요구가 모두 참일 수 있지만 일부 입력에 실패 | 부분 맥락에서의 divergence |
| 경계 | 필수 사실 삭제 후 SAT | 일관성만 회복, 완전성 실패 |
| 경계 | 작성 에이전트가 자기 채택을 승인 | 권한 규칙 실패 |

평가 단위는 쌍 분류, 코어 집합, 활성 조건의 올바른 추출, 권한/채택의 적합성으로 나눈다. 다항 검출에서 모든 쌍을 양성으로 라벨하면 잘못된 정답이 된다. 코어 정확 일치율, 양성 코어 재현율 및 요구 관여율을 별도로 측정한다. 예시 코어의 집합 일치도를 Jaccard=|U_pred∩U_gold|/|U_pred∪U_gold|로 정의할 수 있지만 이는 부분 일치 지표일 뿐 진짜 최소 충돌의 증명은 아니다. 두 집합이 모두 비어 분모가 0이면 NA. 근거(최소 코어): https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php ; https://ntrs.nasa.gov/citations/20220007510

### 10.3 실제 비용과 판정 계약

[제안] 각 검사 실행의 비용을 벽시계 시간, 총 CPU 시간, LLM 입력/출력 토큰, 금액, 사람 검토 및 재작업 시간, 미탐으로 인한 후속 설계/코드 수정으로 분리한다. 아래 계산식은 우리 팀용이다.

    Cost_total = Cost_compute + Cost_API + Σ_a t_a·rate_a + Cost_rework

t_a는 사람 a의 작업시간(시간), rate_a는 시간당 비용(원/시간), 나머지는 원으로 통일한다. 동일한 비용이 API와 compute, 검토시간과 rework에 이중 계상되지 않게 한다. 현금 비용과 기회비용도 별도로 표기할 수 있다.

    cost_per_confirmed = Cost_total / N_confirmed
    false_alert_review_time = Σ_{false alerts j} review_time_j

N_confirmed는 독립 검토자가 확인한 고유 충돌 사건 수이며 분모 0이면 NA. time_j는 거짓 경보 j 검토 시간. 사람 작업시간의 병렬 합과 벽시계 시간은 다른 값이다. 분석 비용과 실제 수정 절감의 비교에서는 유사한 작업 난이도·규모를 통제한다. 근거(실측 비용의 필요와 한계): https://link.springer.com/article/10.1007/s10515-024-00452-x ; https://doi.org/10.1016/j.infsof.2012.06.013 ; https://doi.org/10.1109/ACCESS.2024.3503678 . 우리 환경의 허용 비용·검사 제한시간·목표 정밀도/재현율은 not found; 승인 없이 보편 기준을 설정하지 않는다.

권고 판정 게이트(프로젝트 제안): 확인된 미해결 hard 충돌이 활성 기준선에 존재하면 자동 채택 불가, 검사 범위/UNKNOWN이 보고되지 않으면 무충돌 판정 불가, 코어의 의미와 원문 매핑은 검토되어야 함, 권한 없는 예외 금지, 알려진 사실 완전성과 추적 링크 완전성도 기존 기준선보다 악화되지 않는지 확인한다. 차이의 크기와 불확실성은 동일 사례에 대한 반복/짝 비교를 통해 평가한다. 임의로 95% 이상 등의 수치를 산업 기준이라고 설정하지 않는다. 근거: https://doi.org/10.1016/S0950-5849(03)00100-9 ; https://cpre.ireb.org/en/downloads-and-resources/downloads ; https://ntrs.nasa.gov/citations/20220007510

## 11. 증거 공백과 조사 한계

| 요청 항목 | 결과 |
|---|---|
| IREB 및 시드 논문 검증 | 세 출처 확인. ScienceDirect 첫 시드 직접 열기 실패를 저자 프리프린트와 출판사 정오표로 보완. |
| 일반적 논리 불일치 및 최소 집합 정의 | 고전 논리, KAOS, QuickXplain, 불일치 측정 문헌 확인. |
| 자연어 충돌 탐지 P/R | ALICE의 2개 라벨 자료 결과 확인. 다른 방법의 충돌 전용 P/R은 일부만 확인 또는 not found. |
| 형식 검증 P/R | 자연어 전체의 독립 정답 대비 P/R not found. 형식 모형의 판정/실행 시간 사례는 확인. |
| 한국어 대화형 요구의 동일 도메인 벤치마크 | not found. |
| 여러 에이전트 및 한 인간의 실제 협상 비용과 재작업 절감 | not found. |
| 표준화된 요구 충돌 밀도와 산업 합격선 | Hunter–Konieczny의 비호환 비율 존재. 모든 RE 시스템에 통용되는 단일 분모 및 합격선 not found. |
| 의미 변환 오류가 없는 전체 자동 증명 | not found. |
| 그래프 ConflictRecord 표준 전체 필드 | not found. IREB 기록 원칙, FRET 코어·반례, PROV-O/SHACL을 결합해 설계 제안. |
| 원문 접근 | ALICE, NASA 기술보고서, IREB 핸드북, KAOS·QuickXplain·RE-Context·불일치 계량 공개 자료의 텍스트 검토. 일부 PDF 페이지 이미지 호출은 실패하여 텍스트로 확인했다. 일부 IEEE/Elsevier/PLOS 자료는 원문 페이지 직접 접근 실패 또는 공개 초록/색인만 확인하여 수치 제한. |
| 구현 및 검증 | 실제 저장소의 기존 온톨로지, 데이터, 코드에 위 제안을 실행하지 않음. 예시와 지표는 미채택 설계. |

## 12. 최종 권고 — 우리 시스템의 조치와 출처 대응표

| 우선순위(제안) | 우리 시스템에 할 조치 | 근거 URL(원문·공식 자료) |
|---|---|---|
| P0 | 대화 원문과 검증 가능한 원자적 요구 버전의 구분, 3C 검증 | https://doi.org/10.1016/S0950-5849(03)00100-9 ; https://opus.lib.uts.edu.au/bitstream/10453/4025/3/2003000440.pdf ; https://doi.org/10.1016/j.infsof.2003.11.005 |
| P0 | 표준 용어집 ID, 단위·측정 종류·분모·조건·시간의 정규화 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.qudt.org/ ; https://ntrs.nasa.gov/citations/20220009659 |
| P0 | 같은 활성 버전과 실제 맥락만 비교, 조건 중첩 및 도달 가능성 검사 | https://doi.org/10.1109/32.730542 ; https://doi.org/10.1016/j.infsof.2012.06.013 ; https://link.springer.com/article/10.1007/s10515-024-00452-x |
| P0 | 형식 검사 전 전제의 일관성, SAT/UNSAT/UNKNOWN 명시 | https://microsoft.github.io/z3guide/docs/logic/propositional-logic/ ; https://z3prover.github.io/papers/programmingz3 |
| P0 | 이항 비교와 함께 연결요소 전체 제약 검사, MUS 축소 및 최소성 증거 저장 | https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php ; https://cdn.aaai.org/AAAI/2004/AAAI04-027.pdf ; https://z3prover.github.io/papers/programmingz3 |
| P0 | 제안·확인·해결·수용 예외를 분리한 독립 ConflictRecord, 정확한 요구 버전 및 승인자 저장 | https://cockpit-v1.ireb.org/media/pages/downloads/cpre-requirements-elicitation-handbook/55b1fceef7-1754985576/advanced_level_elicitation_handbook_en_v2.2.0.pdf ; https://www.w3.org/TR/prov-o/ ; https://ntrs.nasa.gov/citations/20220007510 |
| P0 | 변경 작성자와 승인자 역할 분리, 승인 권한 검증, 알려진 사실의 누락 검사 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://doi.org/10.1016/S0950-5849(03)00100-9 ; https://cpre.ireb.org/en/downloads-and-resources/glossary |
| P0 | 충돌 밀도, 코어 수, 관여 요구, 완료율, UNKNOWN의 분모를 함께 공개 | https://www.cril.fr/~konieczny/papers/mek.pdf ; https://doi.org/10.1007/978-3-540-30597-2_7 ; https://link.springer.com/article/10.1007/s10515-024-00452-x |
| P1 | 규칙·LLM을 후보 탐지에 활용하되 독립 확인 및 미탐 평가 | https://link.springer.com/article/10.1007/s10515-024-00452-x ; https://doi.org/10.1109/ACCESS.2024.3503678 ; https://doi.org/10.1109/RE63999.2025.00062 ; https://doi.org/10.1371/journal.pone.0344174 |
| P1 | 시간 제약 및 환경 입력/시스템 출력의 실현 가능성 검사, 반례 궤적 보존 | https://ntrs.nasa.gov/citations/20220007510 ; https://ntrs.nasa.gov/api/citations/20220007510/downloads/TechnicalReport__FRET_Realizability_Checking.pdf?attachment=true |
| P1 | 조건별 변형·완화 대안과 trade-off, 비용·가치·잔여 위험을 권한 있는 인간에게 제공 | https://cpre.ireb.org/en/downloads-and-resources/downloads ; https://doi.org/10.1109/32.730542 ; https://ocs.aaai.org/Library/AAAI/2004/aaai04-027.php ; https://ieeexplore.ieee.org/abstract/document/689675 |
| P1 | 이름 그래프·기준선·증거 연결의 구조적 검증, 설계/코드/테스트 재판정 경로 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ |
| P2 | 실제 한국어 요구 데이터와 다항 충돌 실험, 검사·리뷰 비용 및 재발률 측정 | https://link.springer.com/article/10.1007/s10515-024-00452-x ; https://doi.org/10.1016/j.infsof.2012.06.013 ; https://doi.org/10.1371/journal.pone.0344174 ; https://aclanthology.org/2026.lrec-1.553/ |
