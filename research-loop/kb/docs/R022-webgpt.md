---
id: R022-webgpt
question_id: R022
domain: requirements-engineering
source: webgpt
title: 요구사항 변이와 재사용
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #22 — 공통 요구사항을 복제해 분기하는 대신 적용 조건과 변이 제약을 붙여 검증 가능한 재사용을 가능하게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R022 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R022 연구 보고서 — 소프트웨어 제품군 요구공학: 공통성, 가변성, 재사용 요구사항 패턴 및 에이전트 안전 파생

조사일: 2026-11-29  
범위: 고전적 Software Product Line Engineering(SPLE)의 요구공학을 소규모 AI 에이전트 중심 개발 관리 지식 그래프에 적용하는 방법.

## 0. 결론과 판정 기준

**채택 권고: 기능 모델(feature model)과 요구사항 패턴 원장을 분리하고, 버전이 고정된 구성(configuration)을 통해서만 요구사항 인스턴스를 파생한다.** 기능 모델은 어떤 제품이 허용되는지를, 요구사항 원장은 각 제품이 어떤 의무를 만족해야 하는지를 표현한다. 각각의 파생 결과에 적용 조건, 매개변수 값, 근거, 시험 계약, 결정 및 원천 버전을 붙인다. 사람이 마지막에 승인하는 방식이라도 중간의 구조 검사와 논리 검사는 자동으로 수행하며, 근거 없는 값과 적용 여부를 에이전트가 임의로 확정하지 못하게 한다.

이는 FODA의 공통성·가변성 분석, SEI의 계획된 핵심 자산 재사용, PLUSS의 기능 모델과 자연어 요구사항 결합, PABRE의 패턴 메타모델, 온톨로지 기반 요구사항 파생 사례를 합성한 **우리 시스템용 설계 제안**이다. 문헌에 이 전체 설계가 그대로 검증됐다는 주장은 하지 않는다. 출처: https://www.sei.cmu.edu/library/feature-oriented-domain-analysis-foda-feasibility-study/ ; https://sei.cmu.edu/library/variability-in-software-product-lines/ ; https://doi.org/10.1016/j.jss.2008.07.046 ; https://doi.org/10.1007/978-3-642-14192-8_10 ; https://etd.lib.metu.edu.tr/upload/12614615/index.pdf

핵심 결정은 다음과 같다.

| 질문 | 판정 |
|---|---|
| 공통 요구사항을 제품별로 복사하는가? | 원천 ID와 버전을 공유하고 제품별 인스턴스를 파생한다. 편집용 독립 복제는 예외로 기록한다. |
| 선택 기능을 곧바로 요구사항으로 취급하는가? | 아니다. 기능과 검증 가능한 의무의 관계는 명시적 다대다 연결이다. |
| SAT가 통과하면 제품이 맞는가? | 아니다. 허용 조합이라는 뜻일 뿐이며 맥락, 의무, 설계, 시험, 실제 증거는 별도 검사 대상이다. |
| 패턴을 인스턴스화한 에이전트가 승인하는가? | 아니다. 파생자·검토자·최종 채택자를 기록하고 분리한다. |
| 요구사항을 많이 만들면 완전한가? | 아니다. 독립적으로 기록된 기대 의무 집합과의 대조로 판단한다. |
| 재사용의 산업 근거가 있는가? | 있다. 다만 도메인별 관찰 결과이며 초기 구축 비용과 안전한 최종 승인률까지 일반화할 수 없다. |

### 0.1 증거 분류와 조사 방법

- **[정립]** 명시적 의미론, 표준의 규범적 개념, 정의로부터 증명 가능한 논리 결과.
- **[관행]** 문헌이나 공식 도구가 제시한 방법과 산업 현장에서 관찰한 실무. 관찰 범위를 넘는 인과적 주장은 하지 않는다.
- **[관찰]** 특정 실험·사례의 수치. 표본, 분모, 측정 대상을 명시한다.
- **[논쟁/한계]** 맥락 의존성, 측정 부족, 대안이 유리한 조건, 일반화되지 않은 효과.
- **[제안]** 우리 지식 그래프를 위해 새로 정의한 규칙, 이름, 수식, 예시 및 판정 계약. 출처는 설계의 기반이지 이 설계 자체의 실증 결과가 아니다.
- **not found**: 이번 조사에서 원문 또는 검증 가능한 해당 근거를 찾지 못함. 부재가 증명되었다는 의미가 아니다.

일반 웹 검색으로 SEI 기술보고서, 학술 출판사 및 대학 저장소의 원문·공개 초록, W3C 권고, IREB 공식 자료 목록을 조사했다. 검색 주제는 FODA, formal feature semantics, PLUSS, ontology requirements reuse, feature inspection effort, clone-and-own comparison, configuration evolution, PABRE, EARS, contextual variability이다. 체계적 문헌고찰의 전수검색이나 메타분석으로 주장하지 않는다. PDF 텍스트 원문을 확보한 자료의 페이지 이미지 확인도 시도했으나 스크린샷 호출은 캐시 오류로 실패했다. 특히 2009 PLUSS 논문의 표 전문과 IREB RM 핸드북 본문은 접근되지 않아 수치나 조문을 추정하지 않았다.

### 0.2 우리 상황에 대한 가정

사용자가 제공한 상황을 연구의 전제로 사용한다. 한 사람이 최종 결정을 맡고 여러 에이전트가 요청→결정→설계 조각→체크 항목→코드→시험→채택 기록을 만든다. 이 흐름과 그래프의 존재는 외부 실증 사실로 취급하지 않는다.

제품군은 반드시 다른 판매 제품일 필요가 없다고 가정한다. 같은 개발 관리 시스템의 배포 환경, 기능 조합, 연결 방식, 승인 정책도 관리 대상 구성으로 볼 수 있다. 다만 실제로 반복되는 구성 차이가 없는 일회성 요청은 제품군의 공통 자산으로 승격하지 않는다. 아래의 예시 ID, 기능, 비용 변수, 허용 정책은 설명을 위한 신규 제안이며 현재 저장소의 실제 구현 상태를 확인한 결과가 아니다.

## 1. 원전과 개념의 계보

| 문헌(저자, 연도, 출판처) | 확인한 내용 | 원문/공식 URL |
|---|---|---|
| Kang, Cohen, Hess, Novak, Peterson, 1990, CMU/SEI-90-TR-021, FODA Feasibility Study | 도메인 범위, 공통·차별 기능, 필수·선택·대안 | https://insights.sei.cmu.edu/documents/1011/1990_005_001_15872.pdf |
| Bachmann & Clements, 2005, CMU/SEI-2005-TR-012, Variability in Software Product Lines | 핵심 자산, 가변 부분의 격리, 변이 메커니즘, 자산 의존 및 생산 계획 | https://insights.sei.cmu.edu/documents/753/2005_005_001_14600.pdf |
| Pohl, Böckle, van der Linden, 2005, Springer, Software Product Line Engineering | 도메인/응용 공학과 가변성 관리의 체계 | https://doi.org/10.1007/3-540-28901-1 |
| Batory, 2005, SPLC, LNCS 3714, 7–20 | 기능 모델·문법·명제논리 변환, SAT 검사 | https://www.cse.chalmers.se/research/hats/sites/default/files/BatoryFeatureModels.pdf |
| Schobbens, Heymans, Trigaux, Bontemps, 2007, Computer Networks 51(2), 456–479 | 기능 도표의 일반 의미론 | https://doi.org/10.1016/j.comnet.2006.08.008 |
| Eriksson, Börstler, Borg, 2009, Journal of Systems and Software 82(3), 435–447 | 제품군 자연어 요구 명세, PLUSS, 산업 비교 | https://doi.org/10.1016/j.jss.2008.07.046 |
| Benavides, Segura, Ruiz-Cortés, 2010, Information Systems 35(6), 615–636 | 기능 모델 자동 분석의 연산과 연구 계보 | https://doi.org/10.1016/j.is.2010.01.001 |
| Franch, Palomares, Quer, Renault, De Lazzer, 2010, REFSQ, LNCS 6182, 85–90 | 소프트웨어 요구사항 패턴 메타모델 | https://doi.org/10.1007/978-3-642-14192-8_10 |
| Karataş, 2012, Middle East Technical University 석사논문 | 온톨로지 기반 산업 요구사항 파생과 수정률 | https://etd.lib.metu.edu.tr/upload/12614615/index.pdf |
| IREB, CPRE Requirements Management Handbook v2.1.0 및 syllabus | 공식 자료 목록과 요구 관리 학습 범위의 확인 | https://cpre.ireb.org/en/downloads-and-resources/downloads#cpre-requirements-management-handbook |

시드 출처 세 개의 확인 결과: SEI 보고서는 대체 공식 원문 URL로 전문 확보, ScienceDirect의 PLUSS 논문은 출판사 초록·본문 일부 확보(표 전문 not found), IREB 다운로드 센터는 접근했고 Requirements Management Handbook 영문 v2.1.0 링크 확인(핸드북 본문은 다운로드 시간초과). IREB 자료 목록을 SPL 실증 근거로 사용하지 않는다.

## 2. 공통성과 가변성을 표현하는 고전적 모델

### 2.1 범위, 공통성, 변이, 제품군 공학

[정립/관행] FODA는 관련 시스템의 도메인을 분석하여 공통적인 특징과 차별적인 특징을 도출한다. 원전의 예는 윈도 관리 시스템이다. SEI에서는 제품군 전체에 쓰도록 의도한 핵심 자산(core asset)에 미리 계획된 가변성을 부여한다. Pohl 등의 체계에서는 도메인 공학(domain engineering)이 재사용 자산과 허용 변이를 만들고, 응용 공학(application engineering)이 이를 이용하여 개별 제품을 도출한다. 출처: https://insights.sei.cmu.edu/documents/1011/1990_005_001_15872.pdf ; https://insights.sei.cmu.edu/documents/753/2005_005_001_14600.pdf ; https://doi.org/10.1007/3-540-28901-1

[제안] 우리 시스템에서는 다음 층을 구분한다.

| 개념 | 우리 시스템의 정의 | 예시 |
|---|---|---|
| 제품군 범위 Scope | 모델이 의도하는 제품 및 구성의 경계 | 승인·증거 추적 기능이 있는 개발 관리 도구 |
| 기능 Feature | 제품을 구별하거나 공통으로 분류할 수 있는 선택 단위 | 원격 동기화, 오프라인 저장, 시험 실행 |
| 요구사항 Requirement | 검증 가능한 시스템 의무의 단위 | 실패한 동기화가 채택 상태를 변경하지 않을 것 |
| 가변점 VariationPoint | 무엇을 어느 범위에서 다르게 선택할지 정한 위치 | 저장·동기화 방식 |
| 변이 Variant | 가변점을 해결하는 선택지/구체적 실현 | 로컬 파일, 원격 서비스 |
| 구성 Configuration | 특정 제품을 위해 확정한 선택·미선택 및 매개변수 바인딩 | 로컬 파일 + 시험 실행 |
| 패턴 RequirementPattern | 반복 의무를 도출하기 위한 구조화된 규칙과 슬롯 | 변경 제작자와 채택자가 달라야 함 |
| 요구사항 인스턴스 | 패턴·적용 조건·구성·슬롯 값이 특정 버전에서 결정된 의무 | 구성 LOCAL@1에 대한 승인 분리 의무 |
| 제품 전용 요구사항 | 현 제품에는 적용하되 제품군 자산으로 아직 승격되지 않은 의무 | 특정 배포 고객의 특수 절차 |

주의: FODA의 기능과 SEI의 자산 내부 가변점은 관점이 다르다. 기능을 개념 계층에서 관리하되 실제 설계 조각과 코드의 가변 위치를 별도 노드로 연결한다. 의무 문장의 '선택 사항'과 기능 선택의 optional을 혼동하지 않는다.

### 2.2 기능 모델의 형식 의미론

[정립] Batory(2005)와 Schobbens 등(2007)의 명제논리 의미론을 바탕으로, 이 보고서에서는 유한 트리 및 불리언 기능을 아래처럼 정규화한다. 문헌의 수식 표기 자체를 복사한 것이 아니라 동일한 선택 의미를 명시한 것이다. 출처: https://www.cse.chalmers.se/research/hats/sites/default/files/BatoryFeatureModels.pdf ; https://doi.org/10.1016/j.comnet.2006.08.008

기능 집합 F = {f1, …, fn}; 각 기능 f에 대해 x_f ∈ {0,1}이다. 1은 선택, 0은 미선택. 루트 r는 x_r = 1. 모든 기능 관계와 추가 제약의 논리곱을 Φ라 한다. 완전한 구성 c는 모든 변수에 값을 지정한 벡터다.

$$
V(\Phi)=\{c\in\{0,1\}^{n}\mid c\models\Phi\}.
$$

V는 유효한 구성 전체의 집합이며, c ⊨ Φ는 해당 할당에서 Φ가 참이라는 뜻이다. 아래 p는 부모, a와 b는 자식 또는 별도 기능, G는 같은 부모 아래의 자식 집합, k는 |G|, l과 u는 선택 수의 하한·상한(정수)이다. 부등식은 선택 수에 대한 논리 제약이다.

| 관계 | 정확한 의미(이 보고서의 정규화) | 주의 |
|---|---|---|
| 부모 필수 | x_r = 1 | 루트를 선택 |
| 필수 자식 a | x_a ↔ x_p | 부모가 선택된 경우 필수. 부모 자체가 선택되지 않을 수 있다. |
| 선택 자식 a | x_a → x_p | 부모 선택 시 a는 자유로울 수 있으나 다른 제약이 강제할 수 있다. |
| AND 그룹 G | 모든 a ∈ G에 대해 x_a ↔ x_p | 모든 자식 선택 |
| 대안 XOR | 모든 a ∈ G에 대해 x_a → x_p; Σx_a = x_p | 부모가 선택되면 정확히 하나 |
| 포함 OR | 모든 a ∈ G에 대해 x_a → x_p; x_p ≤ Σx_a ≤ kx_p | 부모 선택 시 하나 이상 |
| 일반 [l,u] 그룹 | 모든 a ∈ G에 대해 x_a → x_p; lx_p ≤ Σx_a ≤ ux_p, 0 ≤ l ≤ u ≤ k | 부모가 미선택이면 모두 0 |
| requires(a,b) | x_a → x_b ≡ ¬x_a ∨ x_b | 방향성 있음. b→a를 뜻하지 않음 |
| excludes(a,b) | ¬(x_a ∧ x_b) | 동시 선택 금지. 둘 다 미선택은 가능 |
| 복합 제약 | 예: (x_a ∧ x_b) → x_d | 이항 간선만으로 일반 조건을 표현하지 못함 |

명제논리 연결자 ¬는 부정, ∧는 논리곱, ∨는 논리합, →는 함의, ↔는 양방향 함의다. SAT(φ)는 φ를 만족하는 할당이 존재한다는 판정이다. SMT/CSP는 형식과 구현에 따라 불리언 밖의 숫자·열거형·단위가 정규화된 변수 및 제약에 활용할 수 있다. 수치의 차원 일치 여부는 별도 타입 검사 대상으로 둔다. 자동 분석의 연구 개관: https://doi.org/10.1016/j.is.2010.01.001

유효성 검사:

$$
\operatorname{ValidFull}(c,\Phi)\iff c\models\Phi.
$$

부분 구성 q는 선택값 또는 미선택값이 명시된 일부 변수들의 리터럴 집합 L(q)로 표현한다. 빈 리터럴 집합의 논리곱은 참이다.

$$
\operatorname{Extendible}(q,\Phi)\iff
\operatorname{SAT}(\Phi\land\bigwedge_{z\in L(q)}z).
$$

부분 구성에 SAT가 성립해도 완전한 구성이 아니다. 예를 들어 데이터 저장 방식이 미결정인 경우 로컬 파일과 원격 저장 중 하나를 자동으로 선택할 권한이 생기는 것은 아니다.

[정립] 오류 진단은 만족 가능성으로 명확히 정의할 수 있다. 아래의 core 및 dead 검사는 먼저 Φ 자체가 만족 가능해야 의미가 있다. Φ가 거짓인 경우 모든 기능이 논리적으로 강제되는 공허한 진리를 피한다. 출처: https://doi.org/10.1016/j.is.2010.01.001 ; https://www.cse.chalmers.se/research/hats/sites/default/files/BatoryFeatureModels.pdf

| 연산 | 수식 | 결과 해석 |
|---|---|---|
| 공집합/void 모델 | ¬SAT(Φ) | 제품을 하나도 만들 수 없음 |
| 죽은 기능(dead) | ¬SAT(Φ ∧ x_f) | 어떤 유효 제품도 f를 선택하지 못함 |
| 코어 기능(core) | ¬SAT(Φ ∧ ¬x_f) | 모든 유효 제품에서 f 선택 |
| 거짓 선택(false optional) | SAT(Φ ∧ x_p) ∧ ¬SAT(Φ ∧ x_p ∧ ¬x_f), f가 선택 자식 | 선택 표기지만 부모가 활성인 한 강제 |
| 중복 제약 | ¬SAT(Φ_without_i ∧ ¬φ_i) | 해당 제약 제거가 유효 구성 집합에 영향 없음 |
| 조합 충돌 | ¬SAT(Φ ∧ L(q)의 논리곱) | 부분 구성도 확장 불가 |
| 구성 차이 | V_old ∖ V_new, V_new ∖ V_old | 삭제·추가된 허용 구성(공통 기능 ID/영역으로 정렬 후 비교) |

죽은 기능이 반드시 모델링 오류인 것은 아니다. 폐기 예정 기능이나 일시적 제품 정책으로 의도할 수 있으나, 이유·기한·담당자를 기록해야 한다. 오류 설명에 SAT 충돌 코어를 활용하되 반환 코어가 최소라고 보장하지 않는다. 이 두 항목은 우리 검증 정책 제안이다.

### 2.3 가변점과 바인딩 시점(binding time)

[관행] SEI 보고서 §2는 핵심 자산의 가변 부분을 격리하고, 그대로 재사용·매개변수화·조립·대체·템플릿·상속·생성 등 자산에 맞는 실현 방식을 논한다. 공통 자산에 미리 마련된 부분을 제품 개발 시 결정하도록 한다. 과도한 가변성은 자산을 만들고 사용하는 양쪽의 비용을 증가시키는 문제가 있다. 출처: https://insights.sei.cmu.edu/documents/753/2005_005_001_14600.pdf

[제안] 우리의 BindingTime은 선택이 확정되는 시점으로 정의한다. 바인딩을 늦추는 것과 선택을 영원히 미결정으로 두는 것을 구분한다. 아래 열거값은 우리 시스템의 구현용 분류이지 SEI의 고정 표준 열거형이 아니다.

| 바인딩 시점 | 대상 예시 | 지나면 금지할 일 |
|---|---|---|
| domain-baseline | 제품군 공통 승인 의무, 제약, 패턴 정의 | 승인된 정책을 구성에서 임의로 제거 |
| application-design | 저장 방식, 외부 연결, 필요한 의무 및 시험 | 설계/시험 계약 없이 선택을 변경 |
| build | 컴파일 옵션, 배포 산출물 생성 선택 | 이전 시험 결과를 새 빌드에 자동 승계 |
| deployment | 배포 환경 ID, 정책값, 실제 플러그인 가용성 | 잘못된 환경을 기본값으로 승인 |
| run-time | 허용된 모드 또는 기능 플래그 상태 | 런타임 조건에 필요한 의무를 빌드 시 삭제 |

가변점에 허용 선택 집합, 그룹 선택 수, 바인딩 마감, 결정 권한, 선택과 미선택의 근거 및 변경 영향 범위를 함께 저장한다. 런타임 변이는 지원 가능한 모든 모드와 전이를 검사한다. 모드별 요구사항은 실행 도중 조건부로 활성화되어야 하며, 빌드 당시 꺼져 있었다는 이유로 검증 의무를 제거하지 않는다.

### 2.4 공통 의무와 변이 의무를 논리적으로 구분

[제안] 제품군 버전 v의 허용 구성·맥락·매개변수 전체를 Ψ_v(c,e,b)라고 하자. c는 기능 선택, e는 배포/운영 맥락(법적 관할, 인터페이스 버전, 대상 시스템 등), b는 확정한 매개변수 값 벡터다. 패턴 p의 적용 술어 A_p(c,e,b)는 해당 패턴의 의무가 필요한지를 결정한다.

$$
\operatorname{Common}(p,v)\iff
\operatorname{SAT}(\Psi_v)\land\neg\operatorname{SAT}(\Psi_v\land\neg A_p)
$$

$$
\operatorname{Variable}(p,v)\iff
\operatorname{SAT}(\Psi_v\land A_p)\land
\operatorname{SAT}(\Psi_v\land\neg A_p)
$$

$$
\operatorname{Unreachable}(p,v)\iff
\operatorname{SAT}(\Psi_v)\land\neg\operatorname{SAT}(\Psi_v\land A_p)
$$

같은 패턴이 모든 구성에서 적용되는지와 문장 및 슬롯 값이 모든 구성에서 동일한지는 다른 문제다. 공통 패턴이라도 응답 시간 값은 제품별로 다를 수 있다. 외부 맥락의 가능한 영역이 정의되지 않았다면 공통성은 증명할 수 없고 unknown으로 기록한다. 제품 전용 의무는 패턴 카탈로그에 없을 수 있으며 별도 집합으로 다룬다. 이 정규화는 FODA와 SEI 및 기능 분석의 의미론을 요구사항에 확장한 자체 제안이다. 기반: https://insights.sei.cmu.edu/documents/1011/1990_005_001_15872.pdf ; https://doi.org/10.1016/j.is.2010.01.001 ; https://etd.lib.metu.edu.tr/upload/12614615/index.pdf

## 3. 산업 사례: 수치, 측정 조건, 비용 및 일관성

### 3.1 가장 직접적인 요구사항 파생 근거 — 온톨로지 기반 사례

[관찰] Elif Kamer Karataş, 2012, METU 컴퓨터공학 석사논문, An Ontology-Based Approach to Requirements Reuse Problem in Software Product Lines, 제4장 표 4.1·4.2(인쇄면 39쪽) 및 제5장. 두 산업 제품의 요구사항을 온톨로지에서 자동 파생하고 수동으로 검토·수정한 사례다. 도메인 구성 개념, 요구사항, 관계와 조건을 연결해 명세를 만든다는 점에서 우리 목적과 직접 관련된다. 출처: https://etd.lib.metu.edu.tr/upload/12614615/index.pdf ; 공식 저장소 https://open.metu.edu.tr/handle/11511/21735

| 원문 표의 지표 | FCS-P1 | FCS-P2 | 원문의 분모/의미 |
|---|---:|---:|---|
| 최초 요구사항 명세 요구사항 수 | 264 | 304 | 제4장 원문에 보고된 명세 수 |
| 자동 파생 요구사항 비율 | 81.71% | 84.38% | 전체 요구사항 대비 파생 요구사항 |
| 수동 수정된 파생 요구사항 비율 | 25.57% | 18.50% | 파생 요구사항 대비 수동 수정된 파생 요구사항 |
| 삭제 수정 비율 | 1.82% | 4.76% | 파생 요구사항의 전체 수정 대비 삭제 수정 |
| 문법·문장 수정 비율 | 23.52% | 19.04% | 전체 수정 대비 구문 관련 수정 |
| 개념 이름 수정 비율 | 66.66% | 78.57% | 전체 수정 대비 명칭 수정 |
| 의미 수정 비율 | 15.68% | 7.14% | 전체 수정 대비 의미 수정 |

위 수치는 원문 그대로이며, 수정 유형 비율의 합이 100%를 초과한다. 따라서 서로 배타적인 분할이나 독립적인 요구사항 개수로 취급하지 않는다. 원문만으로 유형의 정확한 중복 처리 방식 및 원시 로그를 재현할 수 있는 자료: not found. 삭제 비율을 모든 자동 파생 요구사항의 오탐률로 해석하지 않는다. 최초 명세 개수와 백분율을 임의로 곱해 정수 원시 건수를 만들지도 않는다.

제4장 지표 정의를 이 보고서의 표기로 나타내면, 전체 요구사항 수 N, 파생 요구사항 수 D, 수정된 파생 요구사항 수 U일 때 D/N×100과 U/D×100이다. 수정 유형 k의 건수 M_k, 해당 연구에서 센 전체 수정 건수 M을 사용하면 M_k/M×100이다. 단 원문의 수동 수정 및 유형 중복 때문에 각 지표의 실제 카운팅 규칙을 우리 시스템과 동일하다고 전제하지 않는다.

[논쟁/한계] 연구자는 다른 도메인의 접근법과의 직접 비교가 어렵고, 해당 수치는 문서 파생 범위를 측정할 뿐 요구사항 품질 개선량을 측정하지 못한다고 명시한다(제5장). 초기 모델링 인시, 전체 RE 시간 절감의 대조군, 독립 품질 평가, 모든 도메인에 통용되는 재사용률: not found. 그러므로 80%를 목표 승인률로 옮기면 안 된다. https://etd.lib.metu.edu.tr/upload/12614615/index.pdf

후속 동료평가 논문: Elif Kamer Karataş, Barış İyidir, Ayşenur Birtürk, 2014, IEEE ICDM Workshops, 832–839, Ontology-based Software Requirements Reuse: Case Study in Fire Control Software Product Line Domain. 요구사항 정의와 구성 기반 재사용을 산업 프로젝트에 적용했다는 초록을 확인했다. 본문 표의 독립적 추가 수치: not found. 석사논문과 중복될 수 있어 독립 복제 실험으로 세지 않는다. https://doi.org/10.1109/icdmw.2014.57 ; https://avesis.metu.edu.tr/yayin/ed3107e2-3630-4018-ba16-5b00bc4d7a01/ontology-based-software-requirements-reuse-case-study-in-fire-control-software-product-line-domain

### 3.2 PLUSS — 요구 명세 자체의 산업 비교

[관찰] Magnus Eriksson, Jürgen Börstler, Kjell Borg, 2009, Journal of Systems and Software 82(3), 435–447. 스웨덴 방산 산업의 두 제품군, 총 8개 제품 인스턴스를 과거 clone-and-own 방식의 경험과 비교했다. 자연어 요구사항 명세의 가변성을 기능 모델로 관리하고 DOORS 도구 지원을 구현했다. 해당 산업 환경에서는 새 접근이 과거 방식보다 낫다고 저자들이 판단했다. 무작위 배정 실험이 아니라 기존 프로젝트 경험을 비교한 사례이며, 비용과 품질의 인과 추정 및 정확한 재사용률·모델링 인시·불일치 감소량은 공개 미리보기에서 not found. 출처: https://www.sciencedirect.com/science/article/abs/pii/S0164121208001830 ; https://doi.org/10.1016/j.jss.2008.07.046

앞선 PLUSS 연구 Eriksson, Börstler, Borg, 2005, SPLC, LNCS 3714, 33–44는 기능과 유스케이스 및 유스케이스 실현을 통합한다. 도구 확장 보고 Eriksson, Morast, Börstler, Borg, 2005, ASE는 DOORS와 Rational Rose를 연결한다. 현 시스템에 대한 교훈은 요구사항 명세만 생성하는 도구보다 후속 설계/실현 연결을 같이 관리하는 것이다. 출처: https://doi.org/10.1007/11554844_5 ; https://doi.org/10.1145/1101908.1101955

### 3.3 기능 명세 검사의 실제 비용과 비일관성

[관찰] Iuri Santos Souza, Gecynalda Soares da Silva Gomes, Paulo Anselmo da Mota Silveira Neto, Ivan do Carmo Machado, Eduardo Santana de Almeida, Silvio Romero de Lemos Meira, 2013, Journal of Systems and Software 86(5), 1172–1190. 산업 제품군 재공학에서 기능 명세 검사의 비적합과 작업 시간을 분석했다. 불완전성과 모호성이 주요 비적합이고, 수정 단계가 노동 집약적이라는 결과를 보고했다. 원문 재게시본 표 14의 일부를 아래에 제시한다. 출처: https://doi.org/10.1016/j.jss.2012.11.044 ; 원문 재게시본 https://www.academia.edu/100320283/Evidence_of_software_inspection_on_feature_specification_for_software_product_lines

| 하위 도메인 | 기능 수 | 비적합 수 | 계획(min) | 준비(min) | 회의(min) | 수정(min) | 검증(min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| A Patient | 4 | 4 | 120 | 36 | 75 | 40 | 25 |
| B Reception | 22 | 33 | 120 | 200 | 408 | 1520 | 95 |
| C Doctor's office | 23 | 31 | 120 | 130 | 228 | 480 | 53 |
| D Billing | 8 | 20 | 120 | 201 | 78 | 377 | 40 |
| E Scheduling | 4 | 8 | 120 | 96 | 96 | 472 | 27 |
| F Supply management | 11 | 13 | 120 | 157 | 201 | 460 | 40 |
| G Inventory | 3 | 3 | 120 | 163 | 210 | 272 | 40 |
| H Purchase management | 8 | 7 | 120 | 112 | 120 | 70 | 30 |
| I Laboratory | 9 | 18 | 120 | 156 | 180 | 360 | 40 |

표의 시간은 기능 모델의 최초 구축 전체 시간이 아니라 기능 명세 검사 작업별로 기록한 effort의 분 단위 값이다. B의 1520분이 모델링 초기 비용이라는 해석은 틀리다. 원문 재게시본에 접근했으나 출판사 표 전문은 403으로 미확보였다. 이 데이터는 비용의 구체적 관찰이지만, 전체 SPL 초기 투자비·사람별 투입량·검사 후 모든 비적합이 제거됐는지에 대한 검증량은 not found. 우리에게는 자동으로 찾기 쉬운 누락/타입/경로/제약 오류를 먼저 검사하여 의미 판단에 필요한 검토를 남겨야 한다는 시사점을 준다.

### 3.4 기타 산업 연구의 비교 및 근거의 강도

| 연구(저자/연도/출판처) | 관찰과 맥락 | 수치의 의미/한계 | URL |
|---|---|---|---|
| Silva, Silveira Neto, O'Leary, Almeida, Meira (2014), JSS 88, 189–206 | SME의 scoping 및 RE 질적 사례. 긴 반복 주기와 비효율적 소통·낮은 유연성이 노력과 동기에 악영향 | 공통 자산 구축 비용과 재사용률의 직접 수치 not found. 대기업의 절차를 그대로 강제할 이유가 없음 | https://doi.org/10.1016/j.jss.2013.10.040 |
| Echeverría, Pérez, Panach, Cetina (2021), Information and Software Technology 130, 106444 | BSH 인덕션 조리기 소프트웨어 엔지니어 10명(각 방식 5명, 4개 작업), SPL이 효과성·효율·만족도에서 우세. 일상에서 다른 방식을 쓰던 집단에게 반대 방식을 적용 | 과제별 성공 하위 작업의 비율(effectiveness) 100%인 관측: SPL 15/20, CaO 10/20. 한 사람이 4과제를 수행한 반복 관측이며 서로 독립인 20명이 아님. RE 재사용률 아님. 장기 구축비 not found | https://doi.org/10.1016/j.infsof.2020.106444 ; https://www.uv.es/joigpana/Files/Journals/IST2021_An_empirical_study_of_performance_using_Clone.pdf |
| Berger, Steghöfer, Ziadi, Robin, Martinez (2020), Empirical Software Engineering 25, 1755–1797 | 12개 산업 사례(개발 사용 사례 9개, 도구 사례 3개). 7개 개발 사례에서 clone-and-own 사용. 요구사항·시험의 가변성 관리에 대한 증거는 적음 | 성숙 조직을 목적 표집한 질적 연구. 업계 전체 보급률이 아니며 요구사항/시험 재사용률 not found | https://doi.org/10.1007/s10664-019-09787-6 |
| Palomares, Quer, Franch (2017), Empirical Software Engineering 22(6), 2719–2762 | 실무 경력 있는 요구공학자 71명 응답. 복사 후 수정이 흔하며 정규화된 재사용은 상대적으로 덜 보편적 | 설문 응답, 인지된 이점은 품질 개선 실험이 아님. 모델링 비용·효과의 인과 추정 not found | https://doi.org/10.1007/s10664-016-9485-x ; https://hdl.handle.net/2117/125135 |
| Abbas, Ferrari, Shatnawi, Enoiu, Saadatmand, Sundmark (2022 온라인, 2023 권호), Requirements Engineering 28, 23–47 | Alstom 철도 도메인에서 요구사항 유사도와 연결된 코드 유사도의 상관 측정 및 전문가 토의 | 상위 30~50쌍 평균 Spearman ρ: pBERT 0.60, FastText 0.59, 전처리 TF-IDF 0.58, JSI 0.521. 해당 환경에서는 적어도 60%의 경우 80% 이상 유사한 소프트웨어 후보 검색 가능하다는 관찰. 코드 유사도가 재사용 안전성이나 의무 동일성을 뜻하지 않음 | https://doi.org/10.1007/s00766-021-00370-4 |
| Nieke, Sampaio, Thüm, Seidl, Teixeira, Schaefer (2021 온라인, 2022 권호), Software and Systems Modeling 21, 225–247 | 4개 대규모 산업 제품군에서 버전 변화에 따른 구성 진화 안내 | ERP의 특정 extract evolution 사례에서 기존 방식이 감지하지 못하는 제품 행동 변화에 해당하는 구성이 최대 55.3%. 최대 사례이며 전체 평균 아님. 실제 운영 장애율 아님 | https://doi.org/10.1007/s10270-021-00906-w |
| Alférez, Bonifácio, Teixeira, Accioly, Kulesza, Moreira, Araújo, Borba (2014), Requirements Engineering 19, 355–376 | 위기관리 시스템 예제의 여러 릴리스에서 PLUSS, Model Templates, MSVCM, VML4RE 비교. 조립형 방식의 모듈성·안정성 잠재력 | 산업 운영 전체 비교가 아닌 예제 기반 측정. 전사 품질 향상률 not found | https://doi.org/10.1007/s00766-013-0184-5 ; https://leopoldomt.github.io/assets/pdf/2014-re.pdf |

[한계] Barros-Justo, Benitti, Cravero-Leal, 2018, Computer Standards & Interfaces, 소프트웨어 패턴과 실제 RE 활동의 매핑 연구에서는 3,070개 검색 결과에서 22개 연구를 선정하고 327개 패턴을 확인했다. 효과 측정 방식이 달라 연구 간 비교가 곤란하고 실환경의 엄격한 평가가 부족하다고 지적했다. 출처: https://doi.org/10.1016/j.csi.2017.12.001

종합 판정: 요구사항 수준의 직접 파생률, 과제 수행 성공률, 코드 유사도, 진화 시 탐지 가능 구성을 각각 다른 열로 저장해야 한다. 동일한 분모로 합산하거나 평균을 내지 않는다. AI 에이전트 중심 소규모 팀에서 동일 스키마를 도입한 대조 실험, 에이전트 등급에 따른 최종 채택률, 모델 구축 비용의 통합 추정치: not found.

## 4. 요구사항 패턴과 매개변수의 실무 설계

### 4.1 패턴과 문장 템플릿은 다르다

[관행] PABRE는 요구사항 패턴의 구조·관계·분류를 메타모델로 다루고 카탈로그 및 관리·인스턴스 작성 도구를 제공한다. 고정 부분과 확장 부분, 매개변수, 제약을 구분할 수 있는 패턴을 설계하는 근거다. Franch 등(2010), REFSQ; UPC GESSI 공식 연구 페이지. https://doi.org/10.1007/978-3-642-14192-8_10 ; https://gessi.upc.edu/en/tools/tool-pages/pabre-system ; https://upcommons.upc.edu/server/api/core/bitstreams/63962092-d243-40bc-ae9a-7a15ac474cc2/content

[관행] Mavin, Wilkinson, Harwood, Novak, 2009, IEEE RE, 317–322, EARS는 항공 엔진 제어 규정에서 요구 문장을 구조화하는 방식으로 제안됐다. 창안자의 공식 안내에는 사전조건 0개 이상, 트리거 최대 1개, 시스템명 1개, 응답 1개 이상의 규칙이 있다. 출처: https://doi.org/10.1109/RE.2009.9 ; https://alistairmavin.com/ears/

다음은 EARS 의미를 보존한 자체 한국어 슬롯 표기다(원문 문장 복제가 아님).

| 문장 유형 | 정규화된 템플릿 |
|---|---|
| 상시(ubiquitous) | [시스템]은 [응답]해야 한다. |
| 상태(While) | [상태]가 유지되는 동안 [시스템]은 [응답]해야 한다. |
| 사건(When) | [트리거]가 발생하면 [시스템]은 [응답]해야 한다. |
| 선택 기능(Where) | [기능]을 갖는 제품에서 [시스템]은 [응답]해야 한다. |
| 비정상(If/Then) | [비정상 조건]이면 [시스템]은 [대응]해야 한다. |
| 복합 | [상태]에서 [트리거]가 발생하면 [시스템]은 [응답]해야 한다. |

본 시스템에서는 하나의 의무에 하나의 검증 판정이 가능하도록 응답을 분할하는 추가 규칙을 권고한다. 원 EARS가 여러 응답을 허용한다는 점과 구별한다. EARS의 Where는 제품 기능 적용 조건을 문장으로 표현할 수 있지만, 텍스트만으로 구성 유효성·슬롯 타입·버전 및 시험 범위를 해결하지는 않는다. PABRE/EARS 패턴의 사용 자체가 우리 시스템의 안전성을 증명한다는 증거: not found.

### 4.2 우리 패턴 레코드의 필드

[제안] 패턴 버전 P_v는 다음 튜플이다.

$$
P_v=(id,v,scope,A,D,S,T,O,Q,E,B,L)
$$

| 기호 | 의미 |
|---|---|
| id, v | 안정된 패턴 ID와 불변 리비전 |
| scope | 적용 제품군, 지원 기능 모델 범위 |
| A | 적용 술어(구성, 맥락, 버전, 매개변수) |
| D | 전제·필요한 데이터 및 의존 의무 |
| S | 슬롯 스키마(타입, 단위, 허용값, 필수 여부, 바인딩 시점, 근거 정책) |
| T | 구조화된 문장 템플릿(AST) |
| O | 의무의 의미(주체, 상태, 트리거, 응답, 수치, 관찰 기간, 예외) |
| Q | 검증 계약: 시험 템플릿 및 합격 조건 |
| E | 원천 URL/문서 버전/문단/검증 자료/근거 결정 |
| B | 바인딩 마감과 권한 |
| L | 생명주기: proposed, approved, deprecated, withdrawn 및 유효 구간 |

패턴은 의무 자체가 아니라 의무를 생성하는 규칙이다. 패턴에서 원천과 함께 가져오는 의무와 특정 제품에서 새로 정한 의무를 혼합하지 않는다.

| 슬롯 예시 | 타입/도메인 | 근거 |
|---|---|---|
| targetSystem | 등록된 System IRI | 제품 구성 |
| artifactKind | 승인 용어집의 열거값 | 용어집 버전 |
| requiredReviewerRole | 역할 IRI | 승인 정책 결정 |
| timeout | 정수 또는 실수 + ms | 합의된 성능 요구사항, 단위와 범위 포함 |
| schemaVersion | 불변 버전 IRI | 빌드/구성 명세 |
| sourceRevision | Git commit 또는 원천 문서 리비전 IRI | 저장소 조회로 확인한 값 |
| externalAuthority | 승인된 규정 또는 계약 IRI | 유효 기간 및 관할 근거 |

위 슬롯의 실제 허용 범위는 제품군 책임자가 승인할 사안이다. timeout의 산업 기본값, 허용 가능한 재검토 기한 및 최적 슬롯 수: not found. 값이 없으면 미결정 상태를 생성하고 렌더링에서 빈칸을 숨기지 않는다.

### 4.3 적용 술어와 의무의 분리

[제안] 기능 모델은 feature 선택의 합법성을 결정하고, 적용 술어는 승인된 패턴의 대상 여부를 결정한다. 런타임 trigger는 별도다.

예시: P-APPROVAL-SEP@1

- Scope: 변경 제작·채택을 지원하는 개발 관리 제품군.
- A: feature.adoption = true AND context.governance = separation_of_duties.
- 슬롯: targetSystem, changeId, makerPrincipal, approverPrincipal, artifactHash, reviewEvidenceId.
- 의무: targetSystem은 변경의 제작자와 채택 승인자의 실제 주체가 다르고, 해당 변경 해시에 대한 독립 리뷰 근거가 존재하는 경우에만 채택을 기록해야 한다.
- 검증 계약: 같은 주체의 채택 시도가 거부되는지, 승인된 리뷰가 없는 경우 거부되는지, 변경 해시가 바뀐 후 이전 리뷰가 무효로 처리되는지, 유효한 독립 승인만 기록되는지.
- 적용 조건이 거짓이면 이 패턴에서 생성된 의무는 해당 구성의 의무 목록에서 제외한다. 그러나 제품군의 별도 공통 승인 의무는 그대로 적용한다.
- 출처는 사용자 제공의 승인 분리 요구와 본 보고서의 자체 설계. 일반 근거: PABRE 패턴, SEI 가변성 및 W3C PROV-O. https://doi.org/10.1007/978-3-642-14192-8_10 ; https://insights.sei.cmu.edu/documents/753/2005_005_001_14600.pdf ; https://www.w3.org/TR/prov-o/

적용 술어의 값은 true, false, unknown의 세 상태를 갖는다. 결정되지 않은 사실을 false로 치환하지 않는다. 한 접근은 완성 가능한 모든 맥락에서 참이면 true, 모두 거짓이면 false, 둘 다 가능하면 unknown이다. K는 확인된 부분 구성 및 사실의 제약 집합이다.

$$
K'=\Psi_v\land K
$$

$$
\begin{array}{ll}
A=T & \operatorname{SAT}(K')\land\neg\operatorname{SAT}(K'\land\neg A)\\
A=F & \operatorname{SAT}(K')\land\neg\operatorname{SAT}(K'\land A)\\
A=U & \operatorname{SAT}(K'\land A)\land\operatorname{SAT}(K'\land\neg A)
\end{array}
$$

K'가 UNSAT면 적용 판정 자체가 invalid_context이다. 술어 계산이 타임아웃되거나 필요한 외부 사실이 유효 기간을 지나면 unknown으로 둔다. 단 외부 사실이 명시적으로 확인되어야 하는 안전 게이트는 논리적으로 이미 결정되는 적용 여부와 별도로 검사한다. 불확실한 술어가 하나라도 의무의 유무에 영향을 준다면 최종 승인을 보류한다. 적용 false는 시험 pass가 아니며 해당 조건에 대한 not_applicable 증거를 남긴다. 이 삼상 정책은 본 보고서의 제안이다.

### 4.4 파생 함수와 제품 전용 요구사항

[제안] 유효한 완전 구성 c, 맥락 e, 슬롯 값 b에 대해 카탈로그 C_v에서 요구사항을 파생한다.

$$
R_v(c,e,b)=\{\operatorname{Instantiate}(p,c,e,b)\mid p\in C_v,\ A_p(c,e,b)=T,\ \operatorname{SlotsOK}(p,b)\}\cup R_{local}
$$

여기서 C_v는 고정된 패턴 리비전 집합, R_local은 승인된 제품 전용 요구사항 집합이다. 파생할 수 없는 적용 true 의무는 사라지지 않고 unresolved obligation으로 원장에 남긴다. 패턴이 반복 대상 개체를 받는 경우 개체 ID마다 인스턴스를 하나씩 생성하고 요구되는 개체의 전체 집합을 먼저 동결한다.

Instantiation은 자연어 생성 모델의 자유로운 보완이 아니라 구조적 AST 치환과 규칙 실행이어야 한다. 같은 입력과 버전으로 재실행하면 같은 의미 및 정규화 결과를 얻는다. 지역 요구사항이 패턴과 충돌할 경우 자동 덮어쓰기하지 않으며, 적용 술어의 교집합에서 두 의무가 동시에 만족 가능한지 검사한다. 자동 논리화가 불가능한 자연어 의무의 충돌은 별도 독립 검토 대상으로 둔다. 이 방식의 기반은 SEI, PABRE, PLUSS 및 Karataş이다. https://insights.sei.cmu.edu/documents/753/2005_005_001_14600.pdf ; https://doi.org/10.1007/978-3-642-14192-8_10 ; https://doi.org/10.1016/j.jss.2008.07.046 ; https://etd.lib.metu.edu.tr/upload/12614615/index.pdf

## 5. 실패 양상과 방어: 반대 증거까지 포함

### 5.1 논리 검증의 범위 밖에 있는 실패

| 실패 | 무엇이 잘못되는가 | 우리의 방어 규칙 | 근거 |
|---|---|---|---|
| 불법 기능 조합 | 필수 부모, XOR, requires/excludes 위반 | 모델 자체 SAT 및 완전 구성 검증, 충돌 제약 ID 표시 | https://www.cse.chalmers.se/research/hats/sites/default/files/BatoryFeatureModels.pdf |
| 죽은 기능/거짓 선택 | 선택 가능하다고 표시한 항목이 실제로 불가능하거나 강제됨 | 모델 버전마다 오류 리포트, 의도적인 제한은 결정 노드로 남김 | https://doi.org/10.1016/j.is.2010.01.001 |
| 암묵적 맥락 | 배포 환경·권한·고객 계약 등이 생략된 채 복사됨 | 적용 술어와 근거가 있는 맥락 스냅숏 강제, unknown 보류 | https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/MaRK09.pdf ; https://doi.org/10.1016/j.infsof.2011.01.001 |
| 행동/품질 상호작용 | 기능 선택은 유효해도 권한, 상태 전이, 성능이 충돌 | 설계·시험·품질 계약을 독립 검사, 조합/전이 시험 | https://doi.org/10.1007/s10664-019-09787-6 |
| clone-and-own 표류 | 이전 문장을 수정한 각 사본에서 변경이 서로 다르게 진행됨 | 출처 리비전, 승인된 로컬 예외, 영향 분석, 파생 재실행 | https://doi.org/10.1016/j.jss.2008.07.046 ; https://doi.org/10.1007/s10664-019-09787-6 |
| 오래된 의무 | 폐기 정책·변경된 규정·지원 종료 인터페이스의 의무 재사용 | validFrom/validUntil, supersedes, 의무의 유효 맥락·출처 버전 확인 | https://doi.org/10.1007/s10270-021-00906-w |
| 이름이 같은 다른 의미 | 서로 다른 시스템의 timeout, 상태, ID가 같은 글자로 표기 | 용어집 개념 ID, 단위, 비교 연산, 범위 검사 | https://doi.org/10.1007/s00766-021-00370-4 |
| 원천 패턴의 결함 | 한 번 잘못 정의한 의무가 많은 구성으로 전파됨 | 패턴 승격 독립 리뷰, 기존 인스턴스 역방향 영향 추적, 회귀 검증 | https://etd.lib.metu.edu.tr/upload/12614615/index.pdf |
| 자기 승인 | 제작자가 자기 변경의 최종 채택을 기록 | 실제 주체 ID와 권한 검사, 리뷰 대상 해시 고정 | 사용자 제공 요구; 출처 모델링 기반 https://www.w3.org/TR/prov-o/ |
| 무의미한 완전성 | 생성된 문장 수를 분모로 다시 쓰면 누락이 보이지 않음 | 독립 기대 의무 집합을 먼저 만들고 원천 근거와 대조 | https://doi.org/10.1016/j.jss.2012.11.044 ; https://etd.lib.metu.edu.tr/upload/12614615/index.pdf |

[관찰/한계] Stoiber & Glinz, 2009, MaRK 워크숍, Modeling and Managing Tacit Product Line Requirements Knowledge는 대규모 제품군의 통합 규칙이 전문가의 암묵지와 회의에 남아 있는 사례를 다뤘다. 명시적 통합 조건과 선택 제약을 모델링하는 접근을 제안하지만, 일반적인 비용 절감률이나 무결성 보장 수치는 not found. https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/MaRK09.pdf

[관찰/한계] Nieke 등의 진화 연구에서는 구성의 형식적 유효성을 복구해도 행동이 보존되지 않을 수 있었다. 앞서 확인한 최대 55.3%는 특정 ERP 기능 추출 연산의 사례이고 모든 기능 모델 갱신에 대한 실패 확률이 아니다. https://doi.org/10.1007/s10270-021-00906-w

### 5.2 오히려 clone-and-own이 적절할 수 있는 조건

[관행/논쟁] BSH 비교 연구의 실제 조직은 SPL을 기본으로 사용하면서도 개발 시간이 짧거나 비상업적 프로토타입 또는 재사용 전망이 낮은 경우 CaO를 활용했다. Berger 등의 산업 사례도 플랫폼 전환·도구 통합의 어려움을 확인했다. SEI는 과도하거나 잘못된 변이 메커니즘의 비용을 경고한다. 출처: https://www.uv.es/joigpana/Files/Journals/IST2021_An_empirical_study_of_performance_using_Clone.pdf ; https://doi.org/10.1007/s10664-019-09787-6 ; https://insights.sei.cmu.edu/documents/753/2005_005_001_14600.pdf

[제안] 제품군으로 승격하지 말아야 할 경우는 반복 수요가 없는 실험, 제품 경계와 용어가 안정되지 않은 경우, 공통성과 변이를 구별할 수 없는 경우, 예상 유지 비용이 이익보다 큰 경우다. 그때도 원천 ID/버전, 분기 이유, 예외 만료, 후속 승격 검토만은 기록한다. 기술 부채를 없애겠다는 이유로 필요하지 않은 기능마다 가변점을 만들지 않는다.

## 6. 구체적 지식 그래프 스키마 — TBox, RBox, ABox

[제안] RDF 데이터셋에는 기본 그래프 및 이름 있는 그래프를 둘 수 있으며, OWL은 클래스와 관계의 형식 의미를 표현한다. SHACL은 RDF 데이터의 조건 검증, PROV-O는 유래·활동·주체 표현, SPARQL은 그래프 패턴과 명명 그래프 및 경로 질의를 제공한다. 이는 각 표준의 역할이고 아래 스키마는 자체 설계다. 출처: W3C, RDF 1.1 Concepts(2014) https://www.w3.org/TR/rdf11-concepts/ ; OWL 2 Primer(2012) https://www.w3.org/TR/owl2-primer/ ; SHACL(2017) https://www.w3.org/TR/shacl/ ; PROV-O(2013) https://www.w3.org/TR/prov-o/ ; SPARQL 1.1(2013) https://www.w3.org/TR/sparql11-query/

### 6.1 그래프의 책임

| 이름 있는 그래프의 목적(예시 IRI) | 소유하는 사실 |
|---|---|
| urn:kg:schema:re:v1 | TBox 클래스, RBox 관계·타입·의미 정의 |
| urn:kg:shapes:re:v1 | SHACL 제약, 요구 의무 데이터 계약 |
| urn:kg:glossary:v7 | 개념 ID, 동의어, 금지 혼동, 정규 단위 |
| urn:kg:family:dev:v3 | 제품군 범위, 기능/가변점/변이/제약 리비전 |
| urn:kg:patterns:v5 | 승인 패턴 리비전, 적용 술어, 슬롯, 시험 계약 |
| urn:kg:config:local:v2 | 완전/부분 구성, 선택·미선택·맥락·값과 증거 |
| urn:kg:derived:local:v2 | 파생 의무 인스턴스, derivation manifest, 적용 판단 |
| urn:kg:work:task123 | 요청, 결정, 설계 조각, 체크, 변경, 시험 실행 |
| urn:kg:verdict:task123 | 독립 검토와 최종 판정, 주체/해시/적용 구성 |
| urn:kg:history:events | 변경 이력, 폐기·승계·무효화 사건 |

IRI는 식별자 예시이며 기존 이름 정책의 개정을 의미하지 않는다. 이름 있는 그래프 자체만으로 불변성, 출처 신뢰, 권한을 보장하지 않으므로 저장소 접근 제어와 서명 또는 해시·스냅숏 정책을 별도로 둔다.

### 6.2 TBox 클래스 및 필수 속성

| 클래스 | 필수 필드 및 의미 |
|---|---|
| ProductFamilyRevision | familyId, revisionId, scope, status, contentHash, approvedBy |
| FeatureRevision | featureId, revisionId, familyRevision, termIRI, description |
| VariationPointRevision | id, parentFeature, minSelection, maxSelection, bindingTime, owner, allowedVariant |
| VariantRevision | variantId, resolvesVariationPoint, selectionFeature, realizationLink |
| ConstraintRevision | constraintId, AST, referencedFeatureIds, rationale, sourceEvidence, severity |
| PatternRevision | patternId, revisionId, scope, applicabilityExpr, lifecycle, slotSpec, templateAST, obligationSpec, testContract, sourceEvidence |
| ParameterSpec | slotId, datatype, dimension, allowedValues/range, required, defaultPolicy, sourcePolicy, bindingTime |
| ConfigurationRevision | configId, familyRevision, completeFlag, featureAssignments, contextSnapshot, parameterBindings, status |
| FeatureAssignment | featureRevision, selectedValue(true/false/unknown), decision, evidence |
| ContextFact | contextKey, typedValue, source, observedAt, validUntil, status |
| ParameterBinding | slotSpec, typedValue, unit, valueEvidence, decidedBy, boundAt |
| ApplicabilityEvaluation | patternRevision, configRevision, inputHash, outcome, ruleVersion, evidence |
| RequirementInstance | instanceId, patternRevision 또는 localOrigin, configRevision, targetEntity, normalizedObligation, templateVersion, applicabilityEvaluation, bindings |
| DerivationActivity | used family/config/pattern/glossary/solver versions, generated result, derivationHash, actor |
| RequirementObligation | subject, condition, trigger, response, comparator, limit, unit, observationScope, exception |
| DesignPieceRevision | designId, revisionId, realizes requirement, variant predicate, contentHash |
| CheckItemRevision | checkId, required evidence type, verifies requirement/design |
| CodeChange | changeId, baseCommit, resultCommit, implements design, makerPrincipal |
| TestContract / TestRun | testId, required assertions, target requirement, configRevision, artifactHash, run status, observed value/evidence |
| AdoptionVerdict | verdictId, subjectHash, configRevision, status, reviewerPrincipal, approverPrincipal, reasons, evidence |
| SourceEvidence / GlossaryConcept | immutable ref, source URL/path, revision/hash, concept ID, status, provenance |
| OpenObligation / MigrationDecision | missing slot/evidence/conflict or changed obligation, owner, status, explicit resolution |

TBox와 RBox의 기존 용어를 재정의하지 않는다. 요구사항 패턴은 스키마 정의를 따르는 도메인 자산이므로 일반적으로 ABox의 버전 인스턴스로 저장한다. 특정 패턴을 OWL 클래스화하더라도 DSL 술어 실행이 OWL 추론으로 자동 대체되는 것은 아니다.

### 6.3 RBox — 관계의 방향, 다중성 및 증거

| 관계(주어 → 목적어) | 의미 |
|---|---|
| familyRevision hasFeature featureRevision | 모델 내 기능 포함 |
| feature hasChild feature | 계층 구조(별도 그룹 제약) |
| variationPoint hasVariant variant | 가변점의 후보 |
| constraint referencesFeature feature | 식에서 참조하는 기능 |
| pattern hasApplicability expression | 적용 조건 AST |
| pattern hasSlot parameterSpec | 매개변수 스키마 |
| pattern hasSource evidence | 원천 의무 근거 |
| config conformsTo familyRevision | 구성의 검증 대상 버전 |
| config hasAssignment featureAssignment | 명시 선택/미선택 |
| config hasContextFact contextFact | 맥락 값 및 증거 |
| binding bindsSlot parameterSpec | 정확히 어떤 슬롯에 바인딩 |
| evaluation evaluatesPattern patternRevision | 적용 판단 대상 |
| evaluation forConfiguration configRevision | 적용 판단 구성 |
| requirement instantiates patternRevision | 원천 패턴의 불변 리비전 |
| requirement hasBinding binding | 사용 값과 출처 |
| requirement derivedFrom sourceEvidence | 직접 근거 |
| request motivates decision | 사용자의 발화 근거 |
| decision authorizes requirement | 확정 의무 |
| design realizes requirement | 설계 조각이 실현하는 의무 |
| check verifies requirement/design | 검사할 계약 |
| code implements design | 구현 연결 |
| testRun executes testContract | 실행한 시험 |
| testContract verifies requirement | 시험 대상 의무 |
| testRun testedChange codeChange | 실제 시험한 변경 |
| verdict judges requirement/change | 독립 판정 대상 |
| verdict usesEvidence testRun/review | 채택 근거 |
| newRevision supersedes oldRevision | 개정 관계, 동일성 아님 |
| instance needsReview migrationDecision | 재검토 사유 |

requires/excludes는 단순 제약에 대해 RDF 간선으로 표시할 수 있으나, 복합 논리 제약의 원천은 ConstraintRevision.AST로 유지한다. 관계를 표시하기 위해 문자열 또는 동일 제목으로 연결을 생성하지 않는다. 근거 없이 transitiveProperty나 owl:sameAs를 부여하지 않는다.

### 6.4 ABox 예시(TriG 구조; 구현 후보, 실행 미검증)

아래 예시는 논리 제약 AST를 읽기 쉬운 문자열로 축약한 것이다. 실제 구현은 문자열을 임의 평가하지 말고 승인된 타입 있는 AST로 파싱·정규화해야 한다. IRIs, 버전 및 값은 가상이다.

    @prefix ex: <urn:re:> .
    @prefix prov: <http://www.w3.org/ns/prov#> .
    @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

    <urn:kg:family:dev:v3> {
      ex:Family3 a ex:ProductFamilyRevision ;
        ex:hasFeature ex:Root3, ex:Local3, ex:Remote3, ex:Audit3, ex:Adopt3 .
      ex:StorageVP3 a ex:VariationPointRevision ;
        ex:minSelection 1 ; ex:maxSelection 1 ;
        ex:hasVariant ex:Local3, ex:Remote3 ;
        ex:bindingTime ex:ApplicationDesign .
      ex:Constraint9 a ex:ConstraintRevision ;
        ex:referencesFeature ex:Adopt3, ex:Audit3 ;
        ex:expr "Adopt implies Audit" .
    }
    <urn:kg:patterns:v5> {
      ex:ApprovalSep1 a ex:PatternRevision ;
        ex:status ex:Approved ;
        ex:scope ex:Family3 ;
        ex:applicabilityExpr "Adopt AND governance=separation_of_duties" ;
        ex:hasSlot ex:ChangeHashSlot ;
        ex:testContract ex:ApprovalNegativeTest1 ;
        ex:hasSource ex:PolicyDecision1 .
      ex:PolicyDecision1 a ex:SourceEvidence .
    }
    <urn:kg:config:local:v2> {
      ex:LocalCfg2 a ex:ConfigurationRevision ;
        ex:conformsTo ex:Family3 ;
        ex:hasAssignment ex:RootYes, ex:LocalYes, ex:RemoteNo,
          ex:AuditYes, ex:AdoptYes ;
        ex:hasContextFact ex:GovFact2 .
      ex:RootYes ex:feature ex:Root3 ; ex:selectedValue true .
      ex:LocalYes ex:feature ex:Local3 ; ex:selectedValue true .
      ex:RemoteNo ex:feature ex:Remote3 ; ex:selectedValue false .
      ex:AuditYes ex:feature ex:Audit3 ; ex:selectedValue true .
      ex:AdoptYes ex:feature ex:Adopt3 ; ex:selectedValue true .
      ex:GovFact2 ex:contextKey ex:Governance ;
        ex:typedValue ex:SeparationOfDuties ;
        ex:source ex:PolicyDecision1 .
    }
    <urn:kg:derived:local:v2> {
      ex:Eval123 a ex:ApplicabilityEvaluation ;
        ex:evaluatesPattern ex:ApprovalSep1 ;
        ex:forConfiguration ex:LocalCfg2 ;
        ex:outcome ex:True .
      ex:Req123 a ex:RequirementInstance ;
        ex:instantiates ex:ApprovalSep1 ;
        ex:forConfiguration ex:LocalCfg2 ;
        ex:hasApplicabilityEvaluation ex:Eval123 ;
        prov:wasGeneratedBy ex:Derive123 .
      ex:Derive123 a prov:Activity ;
        prov:used ex:ApprovalSep1, ex:LocalCfg2, ex:Family3 .
    }
    <urn:kg:work:task123> {
      ex:Request123 ex:motivates ex:Decision123 .
      ex:Decision123 ex:authorizes ex:Req123 .
      ex:Design123 ex:realizes ex:Req123 .
      ex:Check123 ex:verifies ex:Req123 .
      ex:Change123 ex:implements ex:Design123 ;
        ex:makerPrincipal ex:MakerA ; ex:artifactHash "illustrative-hash" .
      ex:Test123 ex:executes ex:ApprovalNegativeTest1 ;
        ex:testedChange ex:Change123 ;
        ex:forConfiguration ex:LocalCfg2 ;
        ex:artifactHash "illustrative-hash" .
      ex:ApprovalNegativeTest1 ex:verifies ex:Req123 .
    }

이 예시는 필수 필드 전체를 채우지 않은 설명용 초안이다. 실제로는 맥락 증거의 리비전, 슬롯 바인딩, 시험 assertion, 설계 해시, 각 활동의 주체와 판정 결과가 채워져야 하며, 예시 자체를 approved 인스턴스로 사용해서는 안 된다.

### 6.5 OWL, SHACL, SAT, 그래프 질의의 역할을 혼합하지 말 것

[정립] OWL의 개방 세계 가정에서는 데이터에 적히지 않은 명제가 자동으로 거짓이 되지 않는다. SHACL은 명시적 데이터에 대한 제약 검사 도구다. SPARQL의 그래프 패턴·경로는 관계의 존재를 찾는다. 출처: https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/

[제안] 각 검증 계층의 책임을 고정한다.

| 계층 | 가능한 판정 | 판정할 수 없는 것 |
|---|---|---|
| RDF/OWL | 클래스·관계 의미 및 추론, 불일치 일부 | 누락된 업무 사실을 자동으로 거짓 처리 |
| SHACL | 필수 필드, 타입, 다중성, 정규화된 닫힌 검증 범위 | 모든 복합 기능 조합의 만족 가능성 또는 현실 타당성 |
| SAT/SMT/CSP | 유한한 표현에서 구성 및 논리적 조건 검증 | 기록되지 않은 현실 조건, 자연어 의무의 의미 전체 |
| SPARQL | 지정 버전·그래프에서 요구→설계→코드→시험의 경로 검사 | 경로가 실제로 의미론적으로 참인지 자동 보증 |
| 시험 러너 | 특정 구성/해시에서 assertion의 통과 여부 | 시험하지 않은 모든 맥락의 보증 |
| 독립 검토/인간 | 의무 의미, 필요성, 예외 승인, 최종 채택 | 없는 증거를 있다고 간주할 권한 없음 |

SHACL 예시: 실제 스키마에 맞춰 수정 필요.

    @prefix sh: <http://www.w3.org/ns/shacl#> .
    @prefix ex: <urn:re:> .

    ex:DerivedRequirementShape a sh:NodeShape ;
      sh:targetClass ex:RequirementInstance ;
      sh:property [
        sh:path ex:forConfiguration ;
        sh:minCount 1 ; sh:maxCount 1 ;
        sh:class ex:ConfigurationRevision
      ] ;
      sh:xone (
        [ sh:property [
          sh:path ex:instantiates ;
          sh:minCount 1 ; sh:maxCount 1 ;
          sh:class ex:PatternRevision
        ] ; sh:property [ sh:path ex:localOrigin ; sh:maxCount 0 ] ]
        [ sh:property [
          sh:path ex:localOrigin ;
          sh:minCount 1 ; sh:maxCount 1
        ] ; sh:property [ sh:path ex:instantiates ; sh:maxCount 0 ] ]
      ) ;
      sh:property [
        sh:path ex:normalizedObligation ;
        sh:minCount 1 ; sh:maxCount 1
      ] .

이 형태는 의무 인스턴스가 파생형 또는 제품 전용형 중 정확히 하나인지를 검사한다. 승인된 패턴 사용 여부, 버전 적합, 슬롯 개별 근거, 적용 true는 추가 제약과 도메인 검증기가 확인해야 한다. 위 코드의 실제 러너 실행 결과: not found(본 연구에서 구현 실행하지 않음).

### 6.6 경로 검증 — 문자열 매칭 금지

[제안] 다음 SPARQL은 지정 구성에서 요구사항 인스턴스, 승인 결정, 설계, 코드 변경, 시험 계약, 실행한 변경을 결합한다. 전역 UNION 그래프가 아니라 승인된 그래프 스냅숏을 고정한다. 예시 결과에는 시험 pass, 채택자, 모든 기대 시험의 완전성 검사도 추가해야 한다.

    PREFIX ex: <urn:re:>
    SELECT DISTINCT ?req ?decision ?design ?change ?test
    WHERE {
      GRAPH <urn:kg:derived:local:v2> {
        ?req a ex:RequirementInstance ;
          ex:forConfiguration ex:LocalCfg2 ;
          ex:hasApplicabilityEvaluation ?ev .
        ?ev ex:outcome ex:True .
      }
      GRAPH <urn:kg:work:task123> {
        ?request ex:motivates ?decision .
        ?decision ex:authorizes ?req .
        ?design ex:realizes ?req .
        ?change ex:implements ?design ; ex:artifactHash ?hash .
        ?contract ex:verifies ?req .
        ?test ex:executes ?contract ;
          ex:testedChange ?change ;
          ex:forConfiguration ex:LocalCfg2 ;
          ex:artifactHash ?hash .
      }
    }

질의의 관계 의미는 RBox에 고정한다. 경로의 존재와 유효한 증거의 존재를 구별한다. 한 시험 통과가 여러 의무를 증명하려면 시험 계약에 각 의무별 assertion이 명시되어 있어야 한다. 코드의 함수 이름과 문서 제목이 유사해도 직접 연결할 권한은 없다. Abbas 등의 철도 사례에서 유사도는 후보 검색을 지원했으나 상관은 완전하지 않았고 전문가들도 의존성과 시험 가능한 링크 단위를 중요하게 지적했다. 출처: https://doi.org/10.1007/s00766-021-00370-4 ; https://www.w3.org/TR/sparql11-query/

## 7. 에이전트가 안전하게 인스턴스화하는 규칙

[제안] 강한 에이전트는 새 패턴 및 예외를 제안할 수 있고, 약한 에이전트는 이미 승인된 패턴의 슬롯을 읽고 메울 수 있다. 어느 쪽도 근거 없이 의무를 변경하거나 자기 변경을 채택하지 못한다. 사용자의 human-on-the-loop 운영을 유지하면서도 구조적 게이트를 서버에서 집행한다.

| 순서 | 기계적 규칙 | 실패 상태 |
|---|---|---|
| R1 요청 기록 | 원 발화, 요청자, 범위, 근거를 보존하고 요구 후보와 분리 | missing_request_evidence |
| R2 해석 | 결정이 확정된 의무와 아직 합의되지 않은 후보를 구분 | needs_decision |
| R3 버전 고정 | family, configuration, catalogue, glossary, policy, solver 버전 및 hash 고정 | stale_baseline |
| R4 기능 검증 | SAT(Φ), 부분 구성 확장 가능성 및 마감 시 완전 구성 확인 | invalid_model/invalid_configuration |
| R5 적용 판정 | 모든 카탈로그 패턴에 T/F/U 기록, 근거 유효 기간 확인 | unknown_applicability |
| R6 슬롯 채움 | 타입·단위·범위·허용 목록·결정 권한 및 값의 출처 검사 | unbound/invalid_parameter |
| R7 결정적 파생 | 구조화 템플릿 치환, 원천 의무 보존, 인스턴스 ID 생성 | unresolved_obligation |
| R8 설계/시험 계약 파생 | 정확한 의무 ID를 설계 조각 및 검증 계약에 연결 | missing_design/test_contract |
| R9 충돌 검사 | 같은 구성에서 동시에 적용되는 의무의 형식 충돌 및 자연어 독립 검토 | obligation_conflict |
| R10 빌드/시험 검증 | 코드·시험·구성·원천 버전 및 해시 일치, 기대 assertion 결과 확인 | stale_or_failed_test |
| R11 독립 검토 | 제작 주체와 검토 주체 및 승인 주체의 권한·이해관계 검사 | self_approval |
| R12 채택 | 인간이 근거와 미해결 사항을 보고 결정, 서버가 불변 기록 생성 | blocked / rejected / adopted |
| R13 동기화 | 작업 종료 시 그래프 반영 및 누락 경로 검사, 영향받은 이전 판정 재검토 | sync_error / needs_review |

기계적 처리와 승인 권한의 구분은 이 프로젝트의 요구에 맞춘 것이다. 기반: SEI의 attached process, PABRE, 온톨로지 파생, W3C PROV-O, SHACL. https://insights.sei.cmu.edu/documents/753/2005_005_001_14600.pdf ; https://gessi.upc.edu/en/tools/tool-pages/pabre-system ; https://etd.lib.metu.edu.tr/upload/12614615/index.pdf ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/

### 7.1 안전한 파생의 의사 코드

    derive(config, catalogue, baseline):
        verify_hashes_and_permissions(baseline)
        verify_scope(config, baseline)
        require(valid_model_and_configuration(config))
        freeze_expected_target_entities(config)
        for pattern in approved_revisions(catalogue, baseline):
            outcome = evaluate_applicability(pattern, config)
            record_outcome(pattern, config, outcome)
            if outcome is UNKNOWN:
                record_open_obligation(pattern, "applicability")
                continue
            if outcome is FALSE:
                record_not_applicable(pattern, config)
                continue
            for target in expected_targets(pattern, config):
                bindings = lookup_authorized_facts(pattern.slots, target)
                if not valid_and_complete(bindings):
                    record_open_obligation(pattern, target, "slots")
                    continue
                result = deterministic_substitution(pattern, bindings)
                record_instance(result, provenance=baseline)
                derive_expected_test_contracts(result)
        add_authorized_product_specific_obligations()
        validate_shapes_constraints_and_known_fact_coverage()
        detect_conflicts_and_missing_paths()
        return draft_with_blockers

    adopt(change, review, human, frozen_baseline):
        require(no_blocking_open_obligation)
        require(all_expected_checks_pass_on_current_hash)
        require(review.hash == change.hash)
        require(review.configuration == change.configuration)
        require(review.principal not in makers_of(change))
        require(human.principal not in makers_of(change))
        require(human.is_authorized_final_approver)
        require(current_baseline == frozen_baseline)
        record_immutable_verdict(change, review, human)

에이전트 두 실행이 다른 문자열 ID를 가진다고 독립적인 것은 아니다. 제작자·검토자 비교는 실제 인증된 principal ID와 변경 공동 제작자 집합을 사용한다. 같은 모델 계열의 에이전트를 분리 실행하는 것의 통계적 독립성 및 검토 정확도: not found. 독립 역할은 거버넌스 통제이며 오류 독립성의 보장은 아니다.

사람이 본문을 직접 만든 경우 같은 사람이 최종 채택할 수 없다는 사용자 원칙과 충돌한다. 자동 승인 대신 별도 승인권자를 지정하거나 명시적으로 차단·정책 예외 검토 대상으로 둔다. 정책을 우회하도록 에이전트가 주체 ID를 바꾸면 안 된다.

### 7.2 버전 식별과 재현 가능 파생

[제안] 안정 ID는 의미적 계보이고 revisionId는 내용 버전이다. 인스턴스의 identity와 content hash를 구분한다. 해시 입력에는 정규화된 패턴, 구성, 근거 및 슬롯 값, 용어집, 파생 알고리즘의 버전, 대상 개체 ID를 포함한다. 사용 해시 함수 및 직렬화 방법은 구현 시 정해 버전 관리한다.

$$
d=H(\operatorname{CanonicalSerialize}(familyRev,configRev,patternRev,
glossaryRev,ruleRev,targetId,bindings,evidenceRev))
$$

d는 derivation digest, H는 프로젝트가 채택하는 해시 함수다. 문자열 단순 연결은 필드 경계가 모호하므로 정규화된 구조와 타입을 포함한다. 실제 보안 설계에서 필요한 서명·접근권한은 별도 검토 사항이다.

[관찰] Nieke 등은 기능 모델, 자산 및 매핑의 변화가 구성의 행동을 바꿀 수 있다고 지적하고 구성 진화 지침을 제안했다. https://doi.org/10.1007/s10270-021-00906-w

변경 작업의 규칙은 다음과 같다.

1. 새 리비전을 만든다. 이전 원천/인스턴스/판정은 역사 스냅숏으로 보존한다.
2. 기존 기능 ID와 새 ID의 분할·합병·이름 변경 매핑을 명시한다. 이름 변경을 무조건 동등으로 가정하지 않는다.
3. 이전 및 신규 구성 모델의 유효 구성 차이와 적용 술어 차이를 비교한다.
4. 각 구성에서 추가·제거·의미 변경·근거 변경 의무를 보고한다. 의미 변경이 판별되지 않으면 재검토 대상으로 기록한다.
5. 원천 패턴·제약·용어집·인터페이스·코드·시험 계약 변경의 역방향 링크를 이용하여 영향받은 의무와 채택 판정을 찾는다.
6. 기존 증거는 유효 범위와 해시가 일치할 때만 재사용한다. 새 요구사항을 오래된 시험으로 통과 처리하지 않는다.
7. 마이그레이션 결과에 의도 보존 여부, 예외 결정, 재검증 및 독립 채택 기록을 남긴다.

의무의 추가/제거:

$$
\Delta R^+=Keys(R_{new})\setminus Keys(R_{old}),\quad
\Delta R^-=Keys(R_{old})\setminus Keys(R_{new})
$$

$$
\Delta R^\sim=\{k\in Keys(R_{new})\cap Keys(R_{old}):
SemHash_{new}(k)\ne SemHash_{old}(k)\}
$$

Keys(R)는 안정적인 의무 계보와 대상 개체를 합한 키 집합. SemHash는 해당 리비전의 구조화된 의무 의미에 대한 해시이며 의미적 동등성의 충분조건으로 함부로 간주하지 않는다. 의미 외 근거/시험/구성 범위 변경은 별도 digest 차이로 표시한다. 해시 일치가 실제 코드 행동의 일치를 증명하는 것은 아니다.

## 8. 검증 예시: 유효 구성, 누락, 실패, 만료

[제안] 작은 가상 제품군으로 테스트를 작성한다. 실제 기존 코드에 적용한 결과가 아니라 신규 스키마의 판정 예시다.

기능 F = {Root, Local, Remote, Audit, Adopt}; Root=1; 저장 방식은 Local XOR Remote; Audit와 Adopt는 Root의 선택 자식이며 Adopt → Audit. 예시에서는 네 선택 변수의 관계만 고려한다.

$$
\Phi = Root \land (Local+Remote=Root)\land(Audit\to Root)
\land(Adopt\to Root)\land(Adopt\to Audit).
$$

Local/Remote 선택지 2가지와 Audit/Adopt 허용 조합 (0,0), (1,0), (1,1) 세 가지이므로 유효 구성은 2×3=6개다. 이 수치는 가상 수식에서의 조합 계산이지 산업 데이터가 아니다.

| 구성 또는 상태 | 기능 검증 | 적용/의무 검증 | 최종 기대 판정 |
|---|---|---|---|
| Local=1, Remote=0, Audit=1, Adopt=1, 승인 맥락 확인 | 유효 | P-APPROVAL-SEP 적용 T | 관련 시험 및 독립 승인 없으면 blocked |
| Local=1, Remote=1 | 불법 | 불필요 | invalid_configuration |
| Adopt=1, Audit=0 | 불법 | 불필요 | invalid_configuration |
| Local=1, Audit=0, Adopt=0, Remote=0 | 유효 | 승인분리 패턴 F | 해당 패턴 not_applicable, 다른 공통 의무는 검사 |
| 저장 방식 미결정 | 확장 가능 | 완전하지 않음 | binding 마감 시 blocked |
| Adopt=1, Audit=1, governance 미기록 | 유효 | P-APPROVAL-SEP U | blocked |
| 패턴 T, makerPrincipal 값 없음 | 유효 | 슬롯 미결정 | unbound, 채택 금지 |
| makerPrincipal=approverPrincipal | 유효 | 승인 분리 위반 | rejected |
| 독립 리뷰 존재, 시험 hash가 구버전 | 유효 | 오래된 시험 근거 | stale_test |
| 적용 정책 원천 만료, 신규 결정 없음 | 유효할 수 있음 | 근거 만료 | needs_review |
| 제품 고유 의무와 공통 의무 충돌 | 유효할 수 있음 | 의무 충돌 | blocked |

정량 테스트에서 적용 술어가 겹치는지 확인하는 방식:

$$
Overlap(p,q)=SAT(\Psi_v\land A_p\land A_q).
$$

Overlap이 참이라는 사실만으로 충돌이라고 하지 않는다. 동일 맥락과 시간·주체에서 각각의 의무 O_p, O_q를 형식화할 수 있다면 다음을 검사한다.

$$
SAT(\Psi_v\land A_p\land A_q\land O_p\land O_q).
$$

이 식이 UNSAT이고 Overlap이 참이면 동시 적용 범위에서 의무가 양립할 수 없음을 나타낼 수 있다. 반대로 SAT가 참이어도 일부 다른 적용 맥락에서는 충돌할 수 있으므로 전체 조건을 보장하려면 모든 관련 구성/맥락에서 의무의 충족 가능성을 분석해야 한다. 자연어·시간적 요구의 의미를 완전하게 논리화할 수 없으면 unknown과 독립 검토를 남긴다. 이러한 형식 검사는 Batory 및 자동 분석에서 출발한 자체 확장이다. https://www.cse.chalmers.se/research/hats/sites/default/files/BatoryFeatureModels.pdf ; https://doi.org/10.1016/j.is.2010.01.001

## 9. 완전성·재사용·경제성의 측정 계약

### 9.1 요구사항 완전성: 문서 길이를 사용하지 않는다

[제안] 한 구성 c에 대해 E_known(c)는 요청·결정·승인 패턴·외부 의무 목록을 독립적으로 대조해 동결한 기대 의무 집합이다. 단순히 생성된 요구사항 목록에서 E_known을 역산하면 분모가 자기참조한다. U_app(c)는 적용이 미확정인 패턴·대상 쌍, E_written(c)는 정규화된 실제 작성 의무의 집합이다. 일치 판단은 안정 ID, 구성, 대상 개체, 적용 술어, 근거, 슬롯 및 의미 검토를 사용하며 문자열 동일성에 의존하지 않는다.

$$
Coverage_{known}(c)=\frac{|E_{known}(c)\cap E_{written}(c)|}{|E_{known}(c)|}
$$

교집합은 승인된 의미 대응 관계로 정의한 일치 집합이다. 작성 의무 하나를 여러 기대 의무에 중복 계상하지 않도록 원자화한다. E_known이 비어 있으면 비율은 N/A이고, unknown은 별도 보고하며 최종 승인을 차단할 수 있다. 알려진 사실의 완전성은 독립 목록의 품질에 한정되며 미발견 의무가 없다는 증거가 아니다.

$$
Missing(c)=E_{known}(c)\setminus E_{written}(c).
$$

$$
Unjustified(c)=E_{written}(c)\setminus E_{known}(c).
$$

Unjustified는 반드시 삭제해야 할 오류가 아니라 추가 발견 또는 근거 누락 후보다. 새 의무를 원천 목록에 승격하는 절차를 밟아야 한다. 문서 파생률이 품질을 대신하지 않는다는 근거: https://etd.lib.metu.edu.tr/upload/12614615/index.pdf ; 불완전성이 주요 검사 비적합으로 나타난 근거: https://doi.org/10.1016/j.jss.2012.11.044

### 9.2 재사용 및 품질 지표

아래 지표는 자체 운영 계약이며, 기존 연구의 수치를 그대로 목표로 하지 않는다. N은 승인 요구사항 인스턴스 수, D는 승인 패턴에서 파생한 인스턴스 수, M은 해당 파생 인스턴스 중 의미·값·표기 수정 등이 있었던 인스턴스 수다. 수동 작업의 종류는 별도로 기록한다. 원천이 승인된 상태였는지 여부도 검사한다.

| 지표 | 수식 및 분모 | 해석 |
|---|---|---|
| 순수 파생률 | D/N | 승인된 전체 인스턴스 중 승인 패턴에서 파생된 비중 |
| 무수정 파생률 | (D−M)/N | 전체 승인 인스턴스 중 수정 없이 파생한 비중 |
| 파생 수정률 | M/D | 파생 인스턴스 중 수동 수정이 발생한 비중 |
| 사전 파생 커버리지 | 초안에서 파생된 기대 의무 수/동결 기대 의무 수 | 승인 전에 누락을 확인 |
| 판정된 적용률 | (n_T+n_F)/(n_T+n_F+n_U) | 검사 대상 패턴-대상 쌍 전체 중 적용 여부가 확정된 비율 |
| 유효 경로 커버리지 | 요구된 관계 경로가 유효한 의무 수/경로가 요구되는 의무 수 | 단순 링크 개수가 아닌 구성·버전 일치 여부 |
| 시험 의무 커버리지 | 모든 기대 assertion이 일치·통과한 의무 수/시험 증거가 필요한 적용 의무 수 | 해시·구성 및 시험 계약 일치 |
| 유출 불일치율 | 채택 후 발견된 의미 또는 버전 불일치 인스턴스 수/채택 인스턴스 수 | 동일 관찰 기간과 탐지 절차를 기록 |
| 자동 차단 정확도 | TP/(TP+FP) | 독립 판정상 오류가 있는 차단을 TP, 오류 없이 차단된 것을 FP로 정의 |
| 자동 오류 검출률 | TP/(TP+FN) | 오류인데 차단하지 못한 것을 FN으로 정의 |

모든 분모가 0이면 N/A이며 0% 또는 100%로 임의 치환하지 않는다. 무수정 파생률을 높이기 위해 필요한 수정이나 새로운 의무를 숨기면 지표 오용이다. 구성 조합별 오류율은 구성이 실현 가능한지 먼저 판정해야 한다. 승인률과 검출률은 분리한다.

출처/기반: Karataş의 자동 파생 및 수정 비율 https://etd.lib.metu.edu.tr/upload/12614615/index.pdf ; Echeverría 등의 효과성·효율 측정 https://doi.org/10.1016/j.infsof.2020.106444 ; Nieke 등의 진화 및 구성 변화 https://doi.org/10.1007/s10270-021-00906-w

### 9.3 모델링 비용과 손익분기점

[관행] Clements, McGregor, Cohen, 2005, CMU/SEI-2005-TR-003, SIMPLE(Structured Intuitive Model for Product Line Economics)은 제품군 선택과 핵심 자산 구축의 비용·이익 추정을 지원하는 경제 모델이다. 출처: https://www.sei.cmu.edu/library/the-structured-intuitive-model-for-product-line-economics-simple/ ; https://doi.org/10.1184/R1/6585293.v1

[제안] 아래는 SIMPLE의 원식을 인용한 것이 아니라 우리 팀에서 계측 가능한 단순 손익 비교식이다. H0는 초기 모델링·용어 통일·자동 검사 구현 및 검토 비용(인시), h_c는 기존 방식에서 구성/요청 1건당 평균 RE+설계+검증+변경 처리 비용(인시), h_p는 패턴 방식의 동일 범위 1건당 비용(인시), H_m(N)은 N건까지 패턴/모델 유지·마이그레이션 추가 비용(인시)이다. 동일한 완료 조건에서 비교한다.

$$
C_{clone}(N)=Nh_c,\quad C_{pattern}(N)=H_0+Nh_p+H_m(N).
$$

$$
Benefit(N)=C_{clone}(N)-C_{pattern}(N).
$$

H_m(N)=Nm으로 근사하면 m은 요청당 추가 유지 인시이고 h_c>h_p+m일 때 첫 손익분기 정수는

$$
N_{BE}=\left\lceil\frac{H_0}{h_c-h_p-m}\right\rceil.
$$

분모가 0 이하이면 이 근사에서는 유한 손익분기점이 없다. H0, h_c, h_p, m의 우리 프로젝트 실제 값 및 신뢰구간: not found. 따라서 예시 가정치를 실제 연구 수치로 만들지 않는다. AI 호출 비용, 인간 검토시간, 재작업, 경과시간을 다른 단위로 합산하지 않는다. 원화 총비용으로 비교할 때는 각각의 명시적 단가를 적용해 같은 통화로 변환한다.

## 10. 도입 및 검증 계획 — 작은 범위에서 시작

[제안] 전사 제품군 모델을 한 번에 만들지 않는다. 이미 반복되는 변경 유형에서 원천 요구사항과 다른 환경에 적용되는 조건을 추출하는 방식으로 시작한다. SME에서 소통·반복 주기·유연성 문제가 관찰됐고, SEI도 모든 자산에 대한 중앙 가변성 정보 수집과 유지의 어려움을 지적했다. https://doi.org/10.1016/j.jss.2013.10.040 ; https://insights.sei.cmu.edu/documents/753/2005_005_001_14600.pdf

| 단계 | 최소 산출물 | 완료 계약 |
|---|---|---|
| 1 범위 동결 | 제품군 범위, 반복 요청 분류, 용어집, 최소 기능 모델 | 한 허용 구성과 한 불법 구성의 의미를 사람이 확인 |
| 2 패턴 등록 | 승인 분리, 근거 링크, 실패 처리, 버전 동기화 등 반복 의무 후보 | 각 패턴의 적용 조건/근거/검증 계약이 존재 |
| 3 검증기 구현 | SHACL, feature SAT, 적용 술어, 슬롯 타입 검사 | 알려진 유효·불법·누락·unknown 사례를 기대대로 구분 |
| 4 요구사항 파생 | 버전 고정 입력, 결정적 생성, 의무 및 열린 일 원장 | 같은 입력에 동일 정규 결과, 원천 추적 가능 |
| 5 설계·코드·시험 연결 | 정확한 경로, 시험 해시, 독립 검토 원장 | 문자열 매칭 없이 path gate가 작동 |
| 6 진화 | 새 기능 및 원천 정책 버전 변경, 영향 목록, 재판정 | 역사 보존과 현재 재검토 상태가 분리 |
| 7 비교 실험 | 기존 방식과 패턴 방식의 동일 요청 묶음 및 독립 판정 | 사전 등록 지표·분모·관찰 기간으로 비용과 품질 비교 |

실험에서는 기존 요구와 제품 구성을 고정한 케이스를 양쪽 방식에 동일하게 제시한다. 중복된 동일 케이스를 여러 독립 관측처럼 처리하지 않는다. 에이전트 버전과 자원 한도를 기록하고, 기존 방식과 새 방식의 최종 채택 기준을 동일하게 한다. 인간이 사전에 기대 의무와 오류 정답지를 작성하여 생성 문서로부터 독립시킨다. 테스트에는 허용 조합, 불법 조합, 누락 근거, 용어 혼동, 알려진 의무 누락, 구버전 의무, 원천 결함, 자기 승인, 요구-코드 표류를 포함한다. 특히 약한 에이전트가 슬롯을 채울 수 없는 경우의 unknown 반환률과 위험한 추정률을 함께 측정한다. 이는 실험 계획 제안으로서 아직 프로젝트에서 실행된 결과는 not found.

### 10.1 수용 기준의 예시

수치 목표를 외부 연구에서 가져오지 않고 논리적 불변 조건을 먼저 채택할 것을 권고한다.

- 모든 채택된 변경의 실제 principal과 코드 해시·구성·요구 인스턴스·설계·시험 원천을 확인한다.
- 유효하지 않은 완전 구성은 채택하지 않는다. 미결정 적용 또는 필수 슬롯은 명시적으로 보류한다.
- 원천 패턴 자체를 수정한 에이전트에게 해당 변경 승인 권한을 부여하지 않는다.
- 적용하지 않는 의무도 해당 구성에서의 제외 근거를 기록한다.
- 모델 구축 인시, 유지 인시, 인간 검토시간 및 재작업을 따로 측정한다.
- 과거 판정은 삭제하지 않고, 변경으로 인해 현재 기준에서 재검토가 필요하다는 상태를 부여한다.

이 불변 조건들은 설계자 판단이며 사용자 최종 승인 전에는 실제 제품의 확정 사양이 아니다.

## 11. 남은 증거 공백 및 해석상의 경계

| 요청한 증거 | 현재 판정 |
|---|---|
| PLUSS 산업 비교의 정확한 재사용률·작성 시간·일관성 개선 표 | not found — 출판사 공개 초록과 일부 절만 확인 |
| 온톨로지 요구사항 파생 실증 수치 | 확인 — 두 산업 명세의 81.71%, 84.38%, 수동 수정률 25.57%, 18.50% |
| 온톨로지 방식 초기 구축비 및 품질 개선량의 대조군 | not found |
| 산업 기능 명세의 검사 작업별 비용 | 확인 — Souza 등의 표 14, 초기 모델링 전체 비용과 다름 |
| 서로 다른 제품군에 공통 적용 가능한 투자비·재사용률 범위 | not found |
| 규정이 바뀌어 오래된 의무를 잘못 재사용하는 직접 사고의 정량 빈도 | not found — 기능·행동 진화 및 맥락 연구로 위험을 설명하되 사고율로 해석하지 않음 |
| 현재 IREB RM 핸드북 본문 조문 | not found — 공식 자료 목록 및 버전만 확인, PDF 접근 실패 |
| AI 중심 소팀의 패턴 자동 채택 효과 및 약한 모델의 슬롯 채움 성능 | not found |
| 본 보고서의 SHACL·SPARQL·SAT 예제를 실제 저장소에서 실행한 결과 | not found — 설계 예시이며 코드 변경·실행 안 함 |
| 독립 에이전트 리뷰가 인간 리뷰를 대체할 수 있다는 근거 | not found |

## 12. 최종 권고와 근거 연결표

| 우리 시스템에 적용할 권고 | 판정 및 이유 | 직접 근거 URL(전체) |
|---|---|---|
| 제품군 범위를 먼저 정하고 공통/변이/제품 전용 의무를 구분 | 채택 권고 — 도메인 공학과 응용 공학을 분리 | https://www.sei.cmu.edu/library/feature-oriented-domain-analysis-foda-feasibility-study/ ; https://doi.org/10.1007/3-540-28901-1 |
| 기능 선택을 부모 조건·XOR/OR·requires/excludes의 논리식으로 표현 | 채택 권고 — 정규 의미론과 구성 검사 | https://www.cse.chalmers.se/research/hats/sites/default/files/BatoryFeatureModels.pdf ; https://doi.org/10.1016/j.comnet.2006.08.008 |
| void, dead, false optional, 부분 구성 확장 가능성을 자동 검사 | 채택 권고 — 알려진 분석 연산 | https://doi.org/10.1016/j.is.2010.01.001 |
| 가변점, 변이 메커니즘, 바인딩 마감 및 사용 절차를 기록 | 채택 권고 — 계획된 핵심 자산의 가변 부분 격리 | https://insights.sei.cmu.edu/documents/753/2005_005_001_14600.pdf |
| 기능과 자연어 요구사항을 정확한 ID로 연결 | 채택 권고 — PLUSS의 산업 적용과 요구 기반 코드 재사용 연구 | https://doi.org/10.1016/j.jss.2008.07.046 ; https://doi.org/10.1007/s00766-021-00370-4 |
| 패턴에 적용 술어, 슬롯 타입, 시험 계약 및 원천 리비전을 부여 | 채택 권고 — PABRE와 EARS를 확장 | https://doi.org/10.1007/978-3-642-14192-8_10 ; https://gessi.upc.edu/en/tools/tool-pages/pabre-system ; https://doi.org/10.1109/RE.2009.9 |
| 약한 에이전트는 승인된 자산에서만 결정적으로 파생, unknown이면 열린 일 생성 | 시범 채택 — 온톨로지 기반 파생 사례의 유용성과 수동 수정의 필요성을 반영 | https://etd.lib.metu.edu.tr/upload/12614615/index.pdf ; https://doi.org/10.1109/icdmw.2014.57 |
| 기능 유효성과 맥락/행동 타당성을 별도 검사 | 채택 권고 — 암묵지와 구성 진화에 의한 행동 변경 위험 | https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/MaRK09.pdf ; https://doi.org/10.1016/j.infsof.2011.01.001 ; https://doi.org/10.1007/s10270-021-00906-w |
| TBox/RBox와 ABox를 분리하고 명명 그래프에 버전과 출처 보존 | 구현 검토 — 표준 기반 자체 모델 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/prov-o/ |
| SHACL로 형태, SAT로 구성, SPARQL로 경로를 검사 | 구현 검토 — 서로 다른 의미와 검사 범위 | https://www.w3.org/TR/shacl/ ; https://www.cse.chalmers.se/research/hats/sites/default/files/BatoryFeatureModels.pdf ; https://www.w3.org/TR/sparql11-query/ |
| 제작자와 검토자/최종 승인자를 실제 principal로 분리 | 채택 권고 — 사용자 요구의 서버 강제 규칙, PROV는 출처 표현의 기반 | https://www.w3.org/TR/prov-o/ |
| 버전 변경 시 의무의 추가/제거/변경 및 영향 경로를 재판정 | 채택 권고 — 구성 유효성 복구만으로 행동 보존이 안 됨 | https://doi.org/10.1007/s10270-021-00906-w |
| 문장 수가 아닌 독립 기대 의무 커버리지 및 수정률로 평가 | 채택 권고 — 불완전성과 자동 파생률의 한계 | https://doi.org/10.1016/j.jss.2012.11.044 ; https://etd.lib.metu.edu.tr/upload/12614615/index.pdf |
| 초기·유지 비용을 계측하고 반복 수요가 없는 경우 CaO 예외 허용 | 채택 권고 — 보편적 손익분기점 없음 | https://doi.org/10.1184/R1/6585293.v1 ; https://doi.org/10.1016/j.infsof.2020.106444 ; https://doi.org/10.1007/s10664-019-09787-6 |
| 소규모부터 시범 적용하고 사용자 최종 판정 유지 | 시범 채택 — SME의 실제 병목과 제한된 증거 | https://doi.org/10.1016/j.jss.2013.10.040 ; https://doi.org/10.1007/s10664-016-9485-x |
