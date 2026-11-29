---
id: R020-webgpt
question_id: R020
domain: requirements-engineering
source: webgpt
title: i*·GRL 행위자 의존성과 목표 절충
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #20 — 인간과 에이전트의 역할 의존성 및 서로 충돌하는 품질 목표를 요구사항의 선택 근거에 연결한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R020 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R020 연구 보고서 — iStar와 GRL로 행위자 의존성·목표 상충·요구사항 선택 근거를 모델링하는 방법

- 조사일: 2026-11-29
- 대상: 소규모 AI 에이전트 중심 개발 관리 시스템, 최종 채택권을 가진 인간 1명, 온톨로지 기반 개발 이력 그래프
- 조사 범위: iStar 2.0, ITU-T Z.151 (2018) GRL, 목표 만족도 평가 연구, 이해도·확장성·의사결정 실증, 기존 그래프에 결합할 최소 설계.
- 방법: 일반 웹 검색으로 공식 명세, 표준 본문, 원저자 공개 논문 및 출판사 공개 초록·본문을 확인하였다. 체계적 문헌고찰의 완전 재현이나 전체 데이터 재분석은 아니다. Deep Research는 사용하지 않았다.
- 판정 구분: **[명세]** 언어 정의 또는 표준 규칙; **[실증]** 해당 표본과 실험에서 관측된 결과; **[관행/방법]** 문헌에서 제안·사용하는 방법이며 효과의 보편적 증명은 아님; **[논쟁/한계]** 가정이나 연구 결과의 불일치; **[우리 제안]** 우리 시스템에 적용하기 위해 새로 정한 규칙으로, 문헌의 직접 명령이나 실측 결과가 아님.
- 가정: 이미 요청, 결정, 설계 조각, 체크 항목, 코드 변경, 테스트 실행 및 채택 판정의 정규 ID가 존재하거나 도입 가능하다. 실제 저장소의 온톨로지 구조나 운영 성능은 이 조사에서 검증하지 않았다. 아래 ID·숫자·역할 명칭은 설계 예시다. 문헌에서 찾지 못한 실험값은 **not found**로 표시한다.

## 0. 요약 및 결론

**채택 권고: iStar의 전략적 의존성(SD) 및 전략적 근거(SR)를 요구사항의 상위 의도 계층으로, GRL의 평가 전략을 대안 선택 근거 계층으로 제한하여 채택하라. 기능 분해, 설계 조각, 실제 실행 이력, 검증 결과는 기존 그래프에 유지하라.**

기능 요구사항 트리는 무엇을 만들지 보여준다. 그러나 누가 그것을 필요로 하며 누가 제공해야 하는지, 왜 다른 대안보다 이 대안이 선택됐는지, 속도와 검증 신뢰가 어떻게 충돌하는지는 별개의 질문이다. iStar는 의도적·사회적·전략적 관계를 표현하려고 설계되었고, GRL은 목표 그래프와 평가 전략을 제공한다. [명세] https://sites.google.com/site/istarlanguage/ ; https://arxiv.org/abs/1605.07767 ; https://www.itu.int/rec/T-REC-Z.151-201810-I/en

그러나 GRL 만족도 점수는 진실이나 성공 확률이 아니다. ITU-T 표준 11.1절은 평가 알고리즘을 하나로 정하지 않으며 확률적 평가는 범위 밖이라고 명시한다. 서로 다른 알고리즘으로 동일 예제 모델을 분석했을 때 결과가 달라진다는 비교 연구도 있다. [명세/실증] https://www.itu.int/rec/dologin_pub.asp?id=T-REC-Z.151-201810-I%21%21PDF-E&lang=s&type=items ; https://doi.org/10.1007/s00766-011-0143-y

따라서 아래 세 가지를 절대로 혼합하지 않는다. [우리 제안]

| 질문 | 표현 방법 | 의미 |
|---|---|---|
| 왜/누가/누구에게 무엇을 의존하는가 | iStar 의도 그래프 | 목적, 책임 기대, 취약점 |
| 어떤 대안이 어떤 목표에 유리한가 | GRL 전략 및 기여 평가 | 가정에 조건부인 판단 보조 |
| 정말 구현되고 시험을 통과했으며 승인되었는가 | 요구-설계-코드-시험-판정 그래프 및 제약 검사 | 실제 증거와 권한에 근거한 결정 |

첫 적용은 설계 조각마다 모든 목표를 만드는 방식이 아니라, 서로 다른 역할 사이의 인계 또는 실질적 대안 상충이 있는 변경에만 의도 계층을 추가하는 방식이다. 특히 자기 승인 금지는 선호가 아니라 강제 제약이다.

## 1. 조사 출처와 언어 선택

### 1.1 지정 시작 출처 확인

| 출처 | 확인 결과 | 용도 |
|---|---|---|
| https://sites.google.com/site/istarlanguage/ | 공식 커뮤니티 페이지에서 Dalpiaz, Franch, Horkoff (2016) 가이드와 튜토리얼 확인 | iStar 2.0 기준선 |
| https://arxiv.org/abs/1605.07767 | 저자 가이드 v3의 정의·메타모델·정합성 규칙 확인 | 2016 가이드 기준; 별도 확장과 혼동 금지 |
| https://www.itu.int/rec/T-REC-Z.151-201810-I/en | 2018-10-14 승인, 페이지에서 In force로 표시 | ITU-T URN 언어 표준 |
| https://www.itu.int/rec/dologin_pub.asp?id=T-REC-Z.151-201810-I%21%21PDF-E&lang=s&type=items | 표준 본문 3, 7, 11절의 검색 가능 텍스트 확인 | GRL 문법·의미·평가 조건 |
| https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics | 원래 페이지 403 접근 거부 | 해당 페이지 본문: not found |
| https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf | IEEE CS SWEBOK v4 계열 공개 PDF 검색 가능 텍스트 확인 | 요구사항 정의·품질·검증·관리의 상위 배경 |

iStar 2.0은 커뮤니티 합의를 정리한 가이드이며 GRL은 ITU-T URN의 하위 표기법이다. 두 언어가 같은 개념적 계열이라고 해서 타입과 평가 규칙을 동일시할 수는 없다. URN의 다른 하위 표기법 UCM(Use Case Maps)은 시나리오 및 운영·기능 요구 분석에 사용된다. [명세] https://arxiv.org/abs/1605.07767 ; https://www.itu.int/rec/T-REC-Z.151-201810-I/en

### 1.2 언제 써야 하는가

| 상황 | 우리 판정 | 이유 |
|---|---|---|
| 단일 행위자, 명백한 입력·출력, 이미 결정된 구현 | 기능 요구 및 체크리스트만 | 추가 의도 모델의 관리비용을 피함 |
| 역할마다 다른 이해관계, 다른 역할의 산출물에 의존 | iStar SD | 책임 기대와 실패 영향을 식별 |
| 동일 목표를 달성할 복수 방법, 품질 영향이 다름 | iStar SR 및 기여 링크 | 선택 근거와 배제한 대안을 보존 |
| 품질 또는 이해관계의 상충을 여러 전략으로 비교 | GRL | 평가의 초기 상태와 기준, 전파 규칙을 명시 |
| 정확한 수용 조건, 금지 조건, 상태 전이, 재현 시험 | 별도 형식 제약·시험·프로세스 모델 | 목표 점수로 필수 조건을 대체하지 않음 |

첫 세 열은 우리 도입 규칙이다. 개념 근거: Dalpiaz et al. (2016) 1, 5–7절 https://arxiv.org/abs/1605.07767 ; ITU-T Z.151 (2018) 1, 7, 11절 https://www.itu.int/rec/T-REC-Z.151-201810-I/en ; SWEBOK v4 Software Requirements https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf

## 2. iStar 2.0: 정확한 타입과 연결 의미

기준 문헌: Fabiano Dalpiaz, Xavier Franch, Jennifer Horkoff (2016), *iStar 2.0 Language Guide*, arXiv:1605.07767v3 (커뮤니티 가이드, 학술지 실증 논문 아님). https://arxiv.org/abs/1605.07767 ; https://sites.google.com/site/istarlanguage/ . 후속 개정 설명: 같은 저자 (2024), *Definition and Use of iStar 2.0*, 수록서 *Social Modeling Using the i* Framework*, pp. 65–81, Springer. https://doi.org/10.1007/978-3-031-72107-6_5

### 2.1 행위자와 의도 요소 [명세]

| 원문 타입 | 한국어 제안 | 의미(원문 의미를 요약) | 우리 예 |
|---|---|---|---|
| Actor | 행위자 | 자율적·능동적 목표 추구 주체; 세부 타입 미정일 때 일반 Actor도 가능 | 개발관리 시스템 |
| Role | 역할 | 특정 맥락의 추상적 행동 특성 | 설계자, 변경 작성자, 검토자 |
| Agent | 구체 행위자 | 실제로 구현·존재하는 행위자 | 사람 H, 실행 에이전트 A |
| Goal | 목표 | 달성 여부를 명확히 판정할 수 있는 상태 | 채택된 요구마다 버전 일치 시험 증거 존재 |
| Quality | 품질 | 어떤 정도로 성취되길 원하는 속성, 정확한 기준이 있을 수도 없을 수도 있음 | 빠른 처리, 이해 용이성, 낮은 수정 비용 |
| Task | 과업 | 목적을 위해 수행하는 행동 | 변경 영향 분석, 독립 시험 |
| Resource | 자원 | 과업에 필요한 물리적·정보적 대상 | 버전 고정 설계 조각, 시험 결과 |

출처: 가이드 2–4절 https://arxiv.org/abs/1605.07767 . 품질은 옛 i*의 softgoal과 일대일 동의어가 아니다. 측정 가능한 품질도 iStar 2.0에서 Quality로 표현할 수 있다. 구체적인 수용 기준은 별도 검증 가능한 Goal 또는 Requirement로 연결한다.

Actor 경계는 그 주체가 원하는 의도와 내부 관계를 담는다. iStar의 Agent는 여기서 LLM에 한정된 용어가 아니며 실제 주체를 뜻한다. 역할 ID와 실행 인스턴스 ID를 구분해야 한다.

행위자 연관 링크는 is-a(일반화/특수화) 및 participates-in(그 외 연관; 구체 행위자가 역할을 맡는 경우 포함)이다. is-a는 역할끼리 또는 일반 행위자끼리 적용되며 구체 Agent를 is-a로 특수화하지 않는다. https://arxiv.org/abs/1605.07767 (§3)

### 2.2 의존성의 5항 구조 [명세]

의존성 하나를 다음 튜플로 표현한다(기호는 우리 표기, 의미와 선택적 끝점은 가이드 §5, §8).

$$D=(a_r,e_r,m,a_p,e_p)$$

- $a_r$: depender, 필요로 하는 행위자.
- $e_r$: dependerElmt, 왜 의존하는지 나타내는 depender 내부 의도 요소. 생략 가능.
- $m$: dependum, 필요로 하는 의도 대상(목표·과업·자원·품질 중 하나).
- $a_p$: dependee, 제공하거나 달성해야 하는 행위자.
- $e_p$: dependeeElmt, 어떻게 제공할지를 나타내는 dependee 내부 의도 요소. 생략 가능.

$a_r\ne a_p$. 끝점이 존재한다면 각각 자기 행위자의 소유 요소여야 한다. 의존 대상은 각 의존 관계마다 고유하다. 내용이나 명칭이 같더라도 독립된 약속은 개별 ID로 표현한다. 목표 의존은 결과를 맡기며 구체 방법 선택은 상대에게 남겨둔다. 과업 의존은 특정 행동, 자원 의존은 정보·물체 제공, 품질 의존은 원하는 속성 수준에 관한 기대를 표현한다. https://arxiv.org/abs/1605.07767

주의: depender에서 dependee로 그린 화살표는 정보의 시간적 이동 방향이나 코드 호출 방향과 같다는 뜻이 아니다. 그것은 누구에게 의존하는가이다. 의존 상대가 이행할 의도가 있다는 모델은 실제로 이행했다는 증거가 아니다.

### 2.3 내부 관계와 평가 의미 [명세]

| 링크 | 허용 방향 또는 구조 | 의미 |
|---|---|---|
| AND-refinement | Goal/Task 자식들 → Goal/Task 부모 | 모든 자식 충족이 부모 충족의 방법; 자식 2개 이상 |
| OR-refinement | Goal/Task 자식들 → Goal/Task 부모 | 적어도 하나의 자식 충족; 포괄 OR, 자식 1개도 가능 |
| NeededBy | Resource → Task | 과업에 자원이 필요 |
| Contribution | Goal/Task/Resource/Quality → Quality | 품질의 만족·부정에 기여하는 증거 |
| Qualification | Quality → Goal/Task/Resource | 해당 품질이 어떤 의도 요소의 속성인지 지정 |

가이드 §6, §8 https://arxiv.org/abs/1605.07767 . Refinement는 하나의 부모와 자식 집합의 n항 관계이며 부모가 동시에 AND와 OR 그룹을 갖지 않는다. 혼합이 필요하면 중간 목표를 추가한다. 충족된 자식 집합을 $C_s$, 전체 자식 집합을 $C$로 두면 AND의 충족 조건은 $C_s=C$, OR의 충족 조건은 $C_s\ne\varnothing$이다. 이 식은 가이드의 충분조건을 집합으로 나타낸 것이며, 관측 안 됨을 실패로 판정하는 규칙이 아니다.

기여의 4개 레이블:

| 기여 | 의미 |
|---|---|
| Make | 만족에 충분한 긍정적 증거 |
| Help | 약한 긍정적 증거 |
| Hurt | 만족에 불리한 약한 증거 |
| Break | 부정에 충분한 부정적 증거 |

기여는 관계 자체의 평가이며 목표나 과업의 완료 상태가 아니다. 또한 동일 쌍에 Qualification과 Contribution을 함께 두지 않는다. 내부 링크는 같은 행위자의 의도 요소 사이에서 사용한다. is-a, participates-in, refinement에는 순환을 허용하지 않으며 Quality의 자기 기여도 금지한다. dependerElmt에는 refinement 또는 contribution이 들어오지 않아야 한다. 가이드 §8 https://arxiv.org/abs/1605.07767

iStar 2.0 코어 가이드는 단일 정량 만족도 전파 공식, 확률 해석, 모든 충돌의 해결법을 규정하지 않는다. 그런 분석은 특정 기법을 선택하고 별도로 버전 고정해야 한다. **iStar 2.0 고유 공식으로 모든 모델의 만족도를 계산하는 표준: not found.** https://arxiv.org/abs/1605.07767 ; Horkoff & Yu (2013) https://doi.org/10.1007/s00766-011-0143-y

### 2.4 표현 뷰

- SD(Strategic Dependency): 행위자 및 의존성만 중심으로 표시.
- SR(Strategic Rationale): 행위자 내부의 목표·과업·품질·자원 및 관계와 외부 의존성까지 표시.
- Hybrid: 관심 행위자만 펼치고 다른 행위자의 내부는 접는 표현.

이들은 별도의 복제 데이터가 아니라 동일 모델을 다른 관점으로 보는 방법이다. [명세] https://arxiv.org/abs/1605.07767 (§7). 우리 시스템에서는 SD 현황판, 변경별 SR 판, 증거 추적판을 원본 ID의 질의 결과로 만들고 뷰에서 별도의 사실을 수정하지 않도록 한다.

## 3. GRL: 표준 의미와 평가 알고리즘의 구별

기준: ITU-T (2018), Recommendation Z.151, *User Requirements Notation (URN) – Language definition*, 3.2, 7, 11.1절. https://www.itu.int/rec/T-REC-Z.151-201810-I/en ; 원문 https://www.itu.int/rec/dologin_pub.asp?id=T-REC-Z.151-201810-I%21%21PDF-E&lang=s&type=items

### 3.1 요소 [명세]

| GRL 타입 | 의미 요약 | iStar 대응 주의 |
|---|---|---|
| Actor | 지식을 이용하여 의도를 추구하고 행동하는 능동적 주체, 이해관계자 또는 시스템 | iStar Role/Agent 구별은 우리 내부 스키마 유지; GRL 핵심 Actor와 완전 동일하지 않음 |
| Goal(hard goal) | 달성할 상태나 조건; 방법을 정하지 않음 | 명확한 달성 조건을 연결 |
| Softgoal | 충족 기준이 명확히 잘리지 않아 충분한 성취를 판단해야 하는 목표 | iStar Quality 중 불명확한 성취 수준에 가까움 |
| Task | 특정 달성 방법, 목표를 실현하는 해결책 | Task |
| Resource | 가용 여부가 핵심인 물리·정보 대상 | Resource |
| Belief | 선택 근거가 되는 도메인에 대한 판단이나 가정 | iStar 2.0 코어의 별도 Belief 타입은 없음; 우리 확장 Rationale/Assumption으로 저장 |
| Indicator | 측정값과 만족도 값의 대응을 나타내는 요소 | 측정 단위 및 변환 함수를 별도 저장 |

출처: Z.151 §3.2, §7.2–7.4 및 indicator 정의, 위 원문 URL. Indicator는 관측값 자체를 그대로 만족도와 동일시하지 않게 해준다. 예를 들어 12초라는 지연 관측과 -20이라는 만족도는 다른 값이다.

### 3.2 분해·의존·기여 [명세]

GRL decomposition은 AND, IOR(inclusive OR), XOR(exclusive OR)를 제공한다. 자식에서 부모로 연결하고 분해 타입은 부모 기준 하나다. AND는 모든 자식 필요, IOR는 하나 이상, XOR는 상호 배타적 대안 가운데 하나다. 분해 자체는 실행 순서를 의미하지 않는다. §7.4.5–7.4.6 https://www.itu.int/rec/dologin_pub.asp?id=T-REC-Z.151-201810-I%21%21PDF-E&lang=s&type=items

Dependency는 depender가 dependee의 제공에 의존한다는 의미이며, 명시적 dependum을 가진 두 링크 또는 축약된 표현으로 모델링 가능하다. §7.4.4. 왜(Why) → 무엇(What) → 어떻게(How)를 서로 다른 행위자 경계와 연결할 수 있다. 의존 상대의 만족도가 의존 주체의 만족도를 제한할 수 있다. Belief를 dependency의 끝으로 쓸 수 없다.

Contribution은 원천 의도 요소/indicator의 만족이 대상 의도 요소에 주는 효과이다. GRL에서는 iStar 2.0과 달리 대상이 softgoal로만 제한되지는 않지만 Resource, Belief, Indicator 또는 Actor를 대상으로 삼을 수 없다. Correlation은 부수 효과를 명시하는 기여 변형이다. §7.4.2–7.4.3.

| 정성 ContributionType | 정의 요약 |
|---|---|
| Make | 충분한 긍정 |
| Help | 불충분한 긍정 |
| SomePositive | 긍정, 강도 미상 |
| Unknown | 부호와 강도 미상 |
| SomeNegative | 부정, 강도 미상 |
| Hurt | 불충분한 부정 |
| Break | 충분한 부정 |

정량 기여 속성 quantitativeContribution은 정수 [-100,100]이다. 정성/정량을 함께 저장할 수 있지만 의미를 일관되게 유지하는 것이 권고된다. SomePositive는 강도를 모르므로 Help보다 반드시 강하다는 뜻이 아니다. Unknown을 0으로 수치 변환하는 구현이 있더라도 실증적으로 효과 없음이 증명된 것은 아니다. 출처 §7.4.2–7.4.3 https://www.itu.int/rec/dologin_pub.asp?id=T-REC-Z.151-201810-I%21%21PDF-E&lang=s&type=items

### 3.3 전략 및 평가 방식 [명세]

EvaluationStrategy는 일부 요소의 초기 만족도(평가) 값을 지정한 집합이다. 표준 §11.1은 정성, 정량, 혼합 방식과 forward(선택한 대안의 결과 전파), backward(목표에 필요한 대안 탐색), mixed(둘의 결합)를 구별한다. Actor 평가, 전체 모델 평가, 초과 성취, 충돌 및 순환 처리 등은 알고리즘에 따라 다르다. 여러 알고리즘을 허용하며 어떤 기법을 쓰는지 기술해야 한다.

표준에서 비초기화 요소는 계산 문맥 초기값 0/None/false로 설정한다. 이는 실제 실패나 성공이라는 뜻이 아니다. 우리 시스템에서는 초기값과 관측되지 않음(not assessed)을 별도 속성으로 보존한다. **표준에 하나의 강제 정량 전파 알고리즘이 있다는 주장은 틀리다.** https://www.itu.int/rec/dologin_pub.asp?id=T-REC-Z.151-201810-I%21%21PDF-E&lang=s&type=items (§11.1)

## 4. GRL의 실제 정성·정량 평가

참고 구현 논문: Daniel Amyot, Sepideh Ghanavati, Jennifer Horkoff, Liam Peyton, Eric Yu, Gunter Mussbacher (2010), *Evaluating goal models within the goal-oriented requirement language*, International Journal of Intelligent Systems, 25(8), 841–877. DOI https://doi.org/10.1002/int.20433 ; 저자 원고 공개 미러(§4.2–4.5, 그림 5–20, 표 2–5) https://www.academia.edu/16180491/Evaluating_goal_models_within_the_goal_oriented_requirement_language . 아래 공식은 이 논문의 예시 알고리즘 계열이며 Z.151의 유일한 필수 평가법이 아니다.

### 4.1 정량 모델 [관행/방법]

전략 $s$에서 노드 $i$의 만족도 $v_i(s)$와 기여 가중치 $w_{ij}(s)$는 무차원 점수(각각 -100..100)이다. $w_{ij}$는 원천 $i$가 대상 $j$에 미치는 기여 수준이다. 평가의 순서는 분해, 기여, 의존 처리이며 초기값으로 고정된 노드는 우선 처리한다.

비초기화 부모 $j$의 분해 자식 집합을 $C_j$로 정의한다.

$$d_j=\min_{i\in C_j}v_i\quad(AND),\qquad d_j=\max_{i\in C_j}v_i\quad(IOR).$$

XOR의 예시 알고리즘도 max로 계산하되 초기/계산 평가가 0이 아닌 자식이 둘 이상이면 경고한다. 이 경고는 XOR 선택의 강제 검증을 대체하지 않는다. 분해가 없으면 이 계산의 중립 시작값은 0이다.

기여 원천 집합 $I_j$에 대해:

$$c_{ij}=\frac{v_i w_{ij}}{100},\quad t_j=\sum_{i\in I_j}c_{ij},\quad z_j=\operatorname{clip}(d_j+t_j,-100,100).$$

여기서 clip(x,l,u)=min(u,max(l,x)); $t_j$는 총 기여, $z_j$는 절단된 중간값이다. 원 논문은 정수 평가를 사용한다. 허용오차 $\tau$는 0..49인 정수이며, 분해 또는 개별 가중 기여가 완전한 긍정/부정을 주지 않았을 때 부분 기여들의 누적을 제한한다. §4.3.2의 설명을 수학적으로 정리하면:

- $H_+$ = ($d_j=100$ 또는 $c_{ij}=100$인 원천 존재), $H_-$ = ($d_j=-100$ 또는 $c_{ij}=-100$인 원천 존재).
- $z_j\ge100-\tau$, $\neg H_+$, $t_j>0$이면 $z_j\leftarrow\max(d_j,100-\tau)$.
- $z_j\le-100+\tau$, $\neg H_-$, $t_j<0$이면 $z_j\leftarrow\min(d_j,-100+\tau)$.
- 그 외에는 $z_j$를 유지.

논문 그림 8의 공개 텍스트에는 oneCont를 나누기 전 곱으로 계산하고 100 여부를 비교하는 표현과, 본문에서 가중 기여 100을 비교하라는 설명 사이에 스케일 모호성이 있다. 따라서 위 수식은 본문 설명에 따른 정규화 해석이다. 실제 도구 구현의 반올림·허용오차 세부 동등성: not found. jUCMNav와 결과 일치를 요구하면 버전 고정 후 골든 케이스로 검증할 것. 출처 https://doi.org/10.1002/int.20433 ; 공개 원고 https://www.academia.edu/16180491/Evaluating_goal_models_within_the_goal_oriented_requirement_language

$j$가 의존하는 대상 집합을 $P_j$라 하면, 그 예시 알고리즘에서

$$v_j=\min\big(\{z_j\}\cup\{v_k:k\in P_j\}\big).$$

따라서 의존 링크는 기여의 가산 방식이 아니라 상한 역할을 한다. 단, 이 min 규칙은 특정 논문 알고리즘의 규칙이며 GRL 자체의 유일한 의존 계산식이 아니다. 초기값이 0인 의존 노드의 양의 만족도가 전달되지 않을 수 있으므로 검증된 의존 계약의 참/거짓 판정과 분리한다.

Actor $a$의 중요도 양수인 내부 요소 집합을 $E_a^+$, 중요도를 $b_i>0$로 두면 논문 §4.3.4의 가중평균은

$$V_a=\frac{\sum_{i\in E_a^+} b_i v_i}{\sum_{i\in E_a^+} b_i}.$$

$b_i$는 중요도이지 기여도 $w_{ij}$가 아니다. 우리 구현에서 분모가 0이면 미평가로 표시한다. 필수 검증 목표의 실패를 평균 점수로 상쇄하지 않는다.

### 4.2 정성 평가 [관행/방법]

Amyot et al. (2010) §4.4는 표 조회, 일부 순서 관계, 기여 합성으로 평가한다. 레이블 S=Satisfied, WS=WeaklySatisfied, N=None, WD=WeaklyDenied, D=Denied, C=Conflict, U=Undecided이다. 정성 레이블은 확률도 실측 성공률도 아니다. 아래는 그 논문의 기여표에서 대표적인 전파 규칙을 요약한 것이다.

| 원천 평가 | Make | Help | Hurt | Break | Unknown |
|---|---|---|---|---|---|
| S | S | WS | WD | D | N |
| WS | WS | WS | WD | WD | N |
| WD | WD | WD | WS | WS | N |
| D | D | WD | WS | S | N |
| N | N | N | N | N | N |
| C 또는 U | U | U | U | U | U |

SomePositive/SomeNegative는 이 예시에서 각각 Help/Hurt와 같은 정성 전파 결과가 나올 수 있다(표 2). 합성 시 분해의 결과도 하나의 입력으로 계산한다. U가 있으면 U; 그 외 S와 D가 모두 존재하면 강한 증거 충돌, WS와 WD는 개수 비교 후 강한 증거 결과와 별도 합성표로 결합한다. 정확한 전체 합성표는 원 논문 §4.4 표 3–4를 사용한다. 이 보고서의 구현 권고는 해당 표 전체의 복제 대신 아래의 보수적 지역 규칙을 사용한다.

[우리 제안] 원천이 실제로 선택/충족되었을 때 Make/Help는 긍정 증거, Hurt/Break는 부정 증거를 각각 보존한다. 선택되지 않은 대안을 자동으로 Denied로 놓지 않고 inactive로 둔다. 양쪽 증거가 동시에 있으면 conflictPresent=true로 표시하고 합성 결과 및 증거 목록을 모두 저장한다. 알려진 증거가 없으면 Unknown, 반대 증거가 없다는 이유만으로 S를 부여하지 않는다. 사람에게 판단이 필요한 U/C를 최종 검토 묶음에 넣는다. 이 지역 규칙은 표준 완전 호환 GRL 알고리즘이 아니라 iStar/GRL의 증거 의미에서 영감을 받은 운영 규칙이다.

출처: https://doi.org/10.1002/int.20433 ; https://www.academia.edu/16180491/Evaluating_goal_models_within_the_goal_oriented_requirement_language ; Horkoff & Yu (2013) https://doi.org/10.1007/s00766-011-0143-y

### 4.3 혼합 평가 [관행/방법]

Amyot et al. (2010) §4.5 표 5에서 사용한 예시 변환은 Make=100, SomePositive=75, Help=25, Unknown=0, Hurt=-25, SomeNegative=-75, Break=-100이다. 이는 보편적인 기여값이 아니고, 논문도 다른 수치 선택이 가능하며 근거 없는 정밀도가 삽입될 수 있다고 경고한다. SomePositive의 범위가 알려지지 않았다는 표준 의미에 특히 주의한다. 우리 시스템은 이 숫자표를 기본값으로 자동 적용하지 않는다. https://doi.org/10.1002/int.20433 ; https://www.academia.edu/16180491/Evaluating_goal_models_within_the_goal_oriented_requirement_language

### 4.4 측정과 점수를 구분하는 Indicator 예시 [우리 제안]

실측 지연 $x$ (초), 목표 $T$ (초), 받아들일 수 없는 상한 $W$ (초), $W>T$인 경우 다음처럼 사전에 정한 간단한 효용 함수를 사용할 수 있다.

$$v(x)=\operatorname{clip}\left(100-200\frac{x-T}{W-T},-100,100\right).$$

이는 작은 값이 선호되는 지표를 무차원 점수로 바꾸는 **우리 예시 함수**이다. 목표 이하 100, 상한 이상 -100, 중간점 0. 이 함수의 모양과 임계값은 이해관계자가 정한다. 실측 없으면 not assessed; 결측값을 0초로 대체하지 않는다. GRL Indicator가 관측값과 만족도를 연결한다는 근거: ITU-T Z.151 §3.2.5 https://www.itu.int/rec/T-REC-Z.151-201810-I/en ; Amyot et al. (2013), *Improved GRL Modeling and Analysis with jUCMNav 5*, iStar workshop, CEUR 978 https://ceur-ws.org/Vol-978/

## 5. 실증 근거: 얼마나 이해하고, 얼마나 확장되며, 결정에 도움이 되는가

아래에서 표본 단위가 사람, 모델, 논문으로 다르므로 수치를 합산하지 않는다. 원문/공개 초록에서 확인한 범위만 보고한다.

| 연구(저자, 연도, 출판처) | 연구 규모 및 설계 | 관측 결과 | 제한 및 URL |
|---|---|---|---|
| Abrahão, Insfran, González-Ladrón-de-Guevara, Fernández-Diego, Cano-Genoves, Pereira de Oliveira (2019), *Information and Software Technology* 116, 106171 | 학생·실무자 184명, 통제실험 1회 및 반복 3회, i*와 value@GRL로 모델 작성 | value@GRL 모델 품질 우세; i* 작성 시간 더 짧음; 일부 실험에서 value@GRL의 사용 용이성·유용성 인식 우세 | value@GRL은 GRL 특수화이므로 순수 GRL이나 iStar 2.0 전체의 우열로 일반화 불가. 세부 효과크기·개별 표본 분할: not found(공개 초록 확인). https://doi.org/10.1016/j.infsof.2019.08.003 ; https://www.sciencedirect.com/science/article/pii/S0950584919301673 |
| Santos, Gralha, Goulão, Araújo, Moreira, Cambeiro (2016), IEEE RE, *What is the Impact of Bad Layout in the Understandability of Social Goal Models?* | 최초 24명, 자료 수집 실패 6명 제외, 분석 18명; 각 4개 모델의 이해 및 결함 검토 과제; 시간·정답·NASA-TLX·시선 추적 | 이해 과제가 결함 검토 과제보다 잘 수행됨. 좋은/나쁜 배치 간 성공률·시간·지각 복잡도에 통계적 유의차 없음 | 작은 편의표본·초심자·유사 규모 모델; 무효 결과는 모든 배치와 대형 그래프에 효과 없음의 증명이 아님. https://docentes.fct.unl.pt/sites/default/files/mgoul/files/re_2016_eyetracker_istar.pdf |
| Horkoff, Yu, Ghose (2010), PoEM, *Interactive Goal Model Analysis Applied – Systematic Procedures versus Ad hoc Analysis* | 개인 사례 10명(두 라운드 6명/4명, 각 절반 체계적 분석), 별도 그룹 사례 대학원생 4명+교수 1명 | 체계적 분석이 모델 반복 수정·추가 도메인 질문을 일관되게 늘린다는 강한 증거 없음. 비체계적 분석에서도 개선 발생 | 탐색적 연구, 통계적 일반화 목적 아님; 그룹 사례는 저자 개입. https://www.cs.toronto.edu/~jenhork/Papers/PoEM10_Horkoffetal.pdf |
| Horkoff & Yu (2013; 온라인 2012), *Requirements Engineering* 18, 199–222 | 도구 3종, 전방 만족도 분석 절차 7종, 예제 목표 모델 3종 | 동일한 모델에서도 알고리즘별 결과와 선호 대안 차이 발생; 저자는 의사결정의 휴리스틱으로 권고 | 모델 비교이지 사람 대상 현장 RCT 아님. https://doi.org/10.1007/s00766-011-0143-y ; https://www.cs.toronto.edu/~jenhork/Papers/GMAnalysisComparisonREJ.pdf |
| Liu, Wang, Zhou, Li (2021), IEEE COMPSAC, pp. 844–853, *Graphical modeling vs. textual modeling: An experimental comparison based on ISTAR models* | 38명 통제실험, piStar 그래픽 작성 vs T-Star 텍스트 작성 | 작성한 노드·관계 개수에서 유의차 없음; 텍스트 작성도 사용 가능 | 개수 차이 없음이 의미적 정확도나 대형 산업 모델 이해도 동등성을 보장하지 않음; 세부 통계 not found. https://doi.org/10.1109/COMPSAC51774.2021.00117 |
| Li, Zhou, Wang, Xiong, Liu, Ge (2025), *Information and Software Technology* 187, 107839 | 학습자 10명, 강의자 3명; Bloom 분류와 근거 이론으로 학습 어려움 분석 | 학습·실습 장벽을 조사하고 지원 도구 요구와 프로토타입을 제안 | 표본은 질적 연구; 도구 사용에 따른 장기 결함 감소 효과는 not found. https://doi.org/10.1016/j.infsof.2025.107839 ; https://www.sciencedirect.com/science/article/abs/pii/S0950584925001788 |
| Lima, Vilela, Gonçalves, Pimentel, Holanda, Castro, Alencar, Leancastre (2016), WER, *Scalability of iStar: a Systematic Mapping Study* | 문헌 119편 매핑 | 확장성 문제와 여러 해결 제안에도 추가 연구 필요하다고 보고 | 논문 수이지 실험 사용자 수가 아님. https://werpapers.dimap.ufrn.br/papers/WER2016/WER_2016_paper_45.pdf |
| Horkoff, Aydemir, Cardoso, Li, Maté, Paja, Salnitri, Piras, Mylopoulos, Giorgini (2019; 온라인 2017), *Requirements Engineering* 24, 133–160 | Scopus 검색 966건, 선별 후 인용 기준을 적용한 최종 246편 문헌 매핑 | GORE 연구 확대와 다수 제안, 분산된 연구 흐름을 보고 | 인용 기준·2015년까지의 검색·연구 질 효과 합산 아님. https://doi.org/10.1007/s00766-017-0280-z ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6555435/ |
| Hirabayashi & Saeki (2026), *IEICE Transactions on Information and Systems* E109-D(9), 1341–1357, *Leveraging an LLM to Generate Goal Models* | GPT-4o로 자연어 → iStar, 문법 유도 후 저품질 요소 탐지/수정; 논문 검색 결과에 초보 작성자 5명 비교 포함. 생성 모델 총 표본 수·탐지/수정 분모 직접 검증: not found | 초록 보고: 첫 과정 문법 오류 없는 모델 76.7%, 다음 과정 탐지율 78.6%, 수정률 100% | 이 비율은 해당 실험에 국한, 전체 의미 적합성 또는 우리 에이전트 성공률 아님. 원문 직접 열기 제한으로 공개 초록·검색 텍스트에 근거. https://doi.org/10.1587/transinf.2025KBP0001 ; https://www.jstage.jst.go.jp/article/transinf/E109.D/9/E109.D_2025KBP0001/_article |

추가 실증 배경: Maté 등의 *Adding semantic modules to improve goal-oriented analysis of data warehouses using I-star* (2014), Journal of Systems and Software 88, 102–111에서는 데이터웨어하우스 모델의 모듈화와 요구 발견·오류 수정 실험을 보고한다. 공개 초록에서 모듈화의 긍정 방향을 확인했으나 참여자 수와 효과량은 이번 조사에서 not found. 다른 도메인에 바로 정량 외삽하지 않는다. https://doi.org/10.1016/j.jss.2013.10.011 ; https://www.sciencedirect.com/science/article/abs/pii/S0164121213002446

### 5.1 증거 강도와 결론

- [실증] 184명 비교 연구는 제한된 언어와 과제에서 모델 품질과 시간 사이 상충을 보였다. 이것은 목표 모델의 정확도를 문서 길이 대신 의미 품질로 평가해야 한다는 설계 방향에 관련된다. 그러나 기능 분해만 쓰는 대조군에 대한 효과는 아니다. https://doi.org/10.1016/j.infsof.2019.08.003
- [실증] 18명 연구는 짧은 교육 후 이해할 수 있어도 결함 검토가 쉽지 않음을 보여준다. 단순히 배치를 정돈했다고 독립 검토의 정확도가 보장되지 않는다. https://docentes.fct.unl.pt/sites/default/files/mgoul/files/re_2016_eyetracker_istar.pdf
- [실증/논쟁] 10명 사례와 7개 알고리즘 비교는 자동 분석이 언제나 더 많은 문제를 찾거나 올바른 선택을 준다는 주장을 지지하지 않는다. https://www.cs.toronto.ca/~jenhork/Papers/PoEM10_Horkoffetal.pdf ; https://doi.org/10.1007/s00766-011-0143-y
- [not found] 단일 인간 최종 승인 + 여러 LLM 에이전트 + RDF 명명 그래프 + 코드/시험 추적의 동일 환경에서 iStar/GRL 도입 전후의 결함률, 채택 정확도, 비용을 측정한 통제 연구.
- [not found] 모델 크기별 보편적인 최대 노드 수, 사람이 반드시 이해할 수 있는 임계 크기, 목표 모델로 발견 가능한 갈등의 일반적 재현율/정밀도.
- [not found] GRL 만족도와 실제 요구사항 충족 확률 사이의 검증된 범용 교정 함수.

결국 기대 효과는 **상충과 의존성의 명시성**이며, 우월한 의사결정 또는 자동 검증 정확도는 우리 환경에서 별도로 실험해야 한다.

## 6. 주요 실패 조건 및 안전한 운영 규칙

### 6.1 주관적 기여값과 순위 뒤집힘

[논쟁/한계] 같은 정성 링크에 임의 수치를 매겨 합산하면 알고리즘과 값 선택에 따라 결과가 달라질 수 있다. Amyot et al. (2010)은 혼합 평가의 거짓 정밀성을 경고하고, Horkoff & Yu (2013)은 여러 도구/절차에서 결과 변동을 보고한다. https://doi.org/10.1002/int.20433 ; https://doi.org/10.1007/s00766-011-0143-y

[우리 제안] 두 대안 A, B의 순위 차이를 $\Delta(w)=V(A;w)-V(B;w)$라 하자. $w$는 기여도 및 중요도에 관한 가정 벡터, $\mathcal W$는 합의 또는 검토된 가능한 값 집합이다. $\min_{w\in\mathcal W}\Delta(w)>0$일 때에만 그 집합 안에서 A의 우세가 강건하다고 한다. $\min\Delta\le0\le\max\Delta$이면 점수 순위가 불확실하거나 동률 가능성이 있으므로 자동 선택하지 않는다. 입력별 출처와 가정 범위가 없으면 not assessed. 독립 범위 전부를 실제 가능한 조합으로 오인하지 않는다.

각 contribution에 sourceID, targetID, qualitativeType, optional numericWeight, justification, evidenceID, authorID, assumptionScope, revision, reviewedBy를 저장한다. 점수의 소수점 자릿수를 늘리는 대신 민감도와 근거를 제공한다.

### 6.2 순환, 상쇄, 중복 경로

iStar 2.0 가이드는 행위자 is-a, participates-in, refinement 순환을 금지한다. GRL 표준은 평가 알고리즘이 순환을 완전/부분 처리할 수도, 비순환을 요구할 수도 있다고 명시한다. https://arxiv.org/abs/1605.07767 ; https://www.itu.int/rec/dologin_pub.asp?id=T-REC-Z.151-201810-I%21%21PDF-E&lang=s&type=items (§11.1)

[우리 제안] 운영 그래프의 의존성은 실제 조직상 순환이 가능하므로 존재만으로 삭제하지 않는다. 다만 평가 전파 그래프와 역할 계층은 DAG(Directed Acyclic Graph)를 요구한다. 강연결요소(SCC: 모든 노드가 서로 방향 경로로 도달 가능한 집합)에서 크기 2 이상 또는 자기 루프가 있으면 평가 차단, 미해결 순환 사유 및 변경안을 표시한다. 의존성의 의미 있는 피드백은 버전/시간을 분리하거나 별도 승인된 고정점 알고리즘을 도입한다.

수학적 반례(우리 예): 반복식 $v^{(k+1)}=-v^{(k)}$, 초기 $v^{(0)}=100$이면 100,-100,100,…으로 수렴하지 않는다. 또 $v=\operatorname{clip}(v,-100,100)$은 그 범위 안의 모든 값이 해라서 유일한 평가가 없다. 고정점 존재·유일성·수렴 보장이 없는데 임의 반복 종료 후 그 값을 진실이라고 할 수 없다.

두 독립적인 강한 기여가 +100, -100이라면 단순 합은 0이다. 그러나 0은 상충이 없다는 뜻이 아니다. 하나의 증거가 두 경로를 거쳐 동일 목표에 합산되는 경우 실제 독립 근거 2개가 아니므로 증거 ID/계통을 보존해 중복을 드러낸다. 단순 합산이 갈등을 상쇄하는 예시 알고리즘에 대한 근거: https://doi.org/10.1002/int.20433

### 6.3 목표 만족도는 확률이 아니다

ITU-T Z.151 §11.1은 확률적 평가를 표준의 범위 밖으로 둔다. https://www.itu.int/rec/dologin_pub.asp?id=T-REC-Z.151-201810-I%21%21PDF-E&lang=s&type=items

[우리 제안] $p=(v+100)/200$으로 점수 범위를 [0,1]로 바꿀 수는 있지만 그것은 단순 선형 변환이다. $v=60$이면 0.8을 산출해도 실제 성공 사건이 80% 확률로 발생한다는 뜻은 아니다. 검증 성공 사건 $Y\in\{0,1\}$, 반복 가능한 관측 모집단 및 관측 기간을 먼저 정의해야 확률을 논할 수 있다. 추정 확률 $\hat p$가 존재한다면 별도 홀드아웃의 관측 결과와 비교하는 교정 실험이 필요하다. 목표·기여 점수에서 확률을 얻는 범용 유효 공식: not found.

예컨대 테스트 통과율은 $n_{pass}/n_{executed}$로 정의할 수 있지만, 해당 시험 집합의 통과 비율일 뿐 미래 채택 성공의 교정된 확률이 아니다. $n_{pass}$는 통과한 시험 수, $n_{executed}$는 실행되어 결과를 얻은 시험 수; 분모가 0이면 undefined다.

### 6.4 과밀 모델과 약한 에이전트

[실증/한계] 확장성은 문헌에서 지속적으로 지적되어 왔고, 배치 개선의 실험 결과도 일률적이지 않다. https://werpapers.dimap.ufrn.br/papers/WER2016/WER_2016_paper_45.pdf ; https://docentes.fct.unl.pt/sites/default/files/mgoul/files/re_2016_eyetracker_istar.pdf

[우리 제안] 그래프 전체를 한 판에 보여주지 않는다. SD에는 해당 요청에 필요한 역할과 dependum만, SR에는 그 결정의 상충과 후보만, 시험판에는 버전 일치 경로만 표시한다. 클릭 시 정규 ID로 확장한다. 고정 노드 개수 임계값의 근거는 not found; 내부 실험으로 사람이 검토 가능한 뷰 밀도를 정한다. 에이전트는 그래프 조각과 유효 타입 열거를 입력으로 받고, 완전한 소설형 설계 문서를 재작성하지 않는다.

## 7. 우리 시스템에 적용할 최소 의도 그래프

이 절 전체는 **[우리 제안]**이다. iStar의 행위자/목표/의존성 및 GRL의 전략/기여/Belief를 차용한 내부 프로파일이며, 전체 표준 호환성을 주장하지 않는다. 근거: https://arxiv.org/abs/1605.07767 ; https://www.itu.int/rec/T-REC-Z.151-201810-I/en ; https://doi.org/10.1002/int.20433

### 7.1 기존 이력과 의도 모델의 분리

| 목적별 명명 그래프 | 내용 |
|---|---|
| urn:dev:schema | TBox/RBox: 클래스, 관계의 domain/range, 열거형, 관계 방향, 규칙 버전 |
| urn:dev:glossary | 표준 용어 ID, 정의, 승인된 별칭 및 금지어 |
| urn:dev:intent | ActorRole, ActorInstance, Goal, Quality, Task, Resource, Dependency, Contribution |
| urn:dev:requirements | Request, Requirement, AcceptanceCriterion, ChecklistItem |
| urn:dev:design | Decision, Alternative, DesignPiece, Assumption, Rationale |
| urn:dev:execution | ChangeSet, CodeArtifact, TestCase, TestRun, Evidence |
| urn:dev:verdict | EvaluationStrategy, Assessment, AdoptionVerdict, Approval, 검증 결과 |

RDF dataset은 기본 그래프와 명명 그래프로 이루어질 수 있다. 명명 그래프의 이름 자체가 권한, provenance 또는 시간 의미를 자동 부여하지는 않으므로 별도 계약으로 명시한다. [표준 근거] W3C, RDF 1.1 Concepts and Abstract Syntax (2014), https://www.w3.org/TR/rdf11-concepts/ ; PROV-O (2013), https://www.w3.org/TR/prov-o/ ; SHACL (2017), https://www.w3.org/TR/shacl/

### 7.2 노드·관계의 최소 구조

| 타입 | 필수 필드 |
|---|---|
| ActorRole | roleID, labelTermID, scope, capabilities, forbiddenActions |
| ActorInstance | instanceID, principalID, roleID, model/tool/run identity, validPeriod |
| Goal | goalID, ownerRoleID, desiredState, acceptanceCriterionID(명확 조건 목표), originRequestID |
| Quality | qualityID, ownerRoleID, qualifiedElementID, description, optional indicatorID |
| Task | taskID, ownerRoleID, actionSpec, expectedOutputType |
| Resource | resourceID, resourceType, versionID, availabilityCondition |
| Dependency | depID, dependerRoleID, optional dependerElementID, dependumID, dependeeRoleID, optional dependeeElementID, contractID |
| Contribution | linkID, sourceID, targetID, signOrType, optional weight, assumptionID, evidenceID 또는 unverifiedReason |
| Decision | decisionID, issueID, candidateAlternativeIDs, selectedAlternativeID, rationaleIDs, decidedBy, state, revision |
| Requirement | reqID, originRequestID, goalID, normativeStatement, acceptanceCriterionIDs, ownerRoleID, revision |
| Evidence | evidenceID, sourceURI, hash, revision, runID, producedBy, timestamp |
| Assessment | strategyID, nodeID, algorithmID, algorithmVersion, inputRevision, evidenceIDs, value, conflictState |
| AdoptionVerdict | verdictID, changeSetID, evaluatedRequirementRevision, testRunIDs, reviewerID, approverID, result, reason |

의존성은 단순 이항 링크 하나가 아닌 식별 가능한 객체로 저장한다. 의존 대상의 만족 계약을 해당 객체에 연결한다. 기여도 역시 부호와 근거가 바뀌므로 식별 가능한 객체다. Goal, Quality, Task, Resource는 iStar에서 차용하였으며 Requirement, Decision 등은 기존 이력 유형이다. Belief는 Assumption/Rationale로 표현한다.

대표 관계 (방향을 고정한 우리 RBox 제안):

| 방향 | 의미 |
|---|---|
| Request → elicitedRequirement → Requirement | 발화에서 도출한 규범적 요구 |
| Requirement → motivatedBy → Goal | 왜 필요한가 |
| Decision → addresses → Requirement | 어떤 요구에 대해 내린 결정인가 |
| Decision → selected → Alternative | 채택 대안 |
| Decision → justifiedBy → Rationale | 선택 근거 |
| Requirement → specifiedBy → DesignPiece | 설계 명세 |
| DesignPiece → implementedBy → ChangeSet | 구현 변경 |
| ChangeSet → modifies → CodeArtifact | 변경 대상 |
| Requirement → verifiedBy → TestCase | 수용 기준 검사 |
| TestCase → executedAs → TestRun | 실제 시험 실행 |
| TestRun → testedRevision → ChangeSet | 시험 대상 고정 |
| AdoptionVerdict → adjudicates → ChangeSet | 변경 채택 판단 |
| AdoptionVerdict → citesEvidence → Evidence | 판정 근거 |
| ActorInstance → plays → ActorRole | 실행 주체와 역할 구분 |

정규 식별자 URI 또는 버전 붙은 ID를 사용하며 텍스트 유사도는 후보 링크 생성에만 허용한다. 정규 링크 확정에는 해당 객체의 버전, 타입, 근거가 필요하다. W3C PROV-O의 Entity/Activity/Agent 및 wasGeneratedBy, used, wasAssociatedWith, wasDerivedFrom 등을 재사용할 수 있다. 표준 근거 https://www.w3.org/TR/prov-o/

### 7.3 실제 의존성 예시: “변경의 작성자가 채택을 승인하지 못하게 해줘”

원 발화를 Request U-020으로 남긴다. 여기서는 다음 행위자 역할을 사용한다(운영 제안).

| 역할 | 의도 | 제공하는 것 |
|---|---|---|
| H: 최종 결정자 | 검증된 변경만 채택, 검토 시간 최소화 | 최종 채택 판정 |
| R: 요구·설계 정리자 | 명확하고 추적 가능한 요구 작성 | 요구·수용 기준·설계 조각 |
| M: 변경 작성자 | 설계에 맞는 변경 작성 | 변경 세트 및 구현 근거 |
| V: 독립 검토자 | 결함 및 미충족 조건 확인 | 독립 검토 의견 |
| T: 시험 실행기 | 동일 버전의 시험 증거 생성 | 재현 가능한 시험 결과 |
| K: 그래프 동기화 역할 | 증거 연결 및 버전 유지 | 정규 링크, 검증 보고서 |

SD 의존성 레코드(각 dependum은 별도 ID):

| 의존 ID | depender | Why | dependum(타입) | dependee | How |
|---|---|---|---|---|---|
| D1 | H | 채택 근거 확보 | 독립 검토 의견(Resource) | V | 변경·증거 검사 |
| D2 | V | 판정 가능한 검토 | 수용 기준(Resource) | R | 발화에서 요구 정제 |
| D3 | V | 변경 검증 | 동일 변경 버전 시험 기록(Resource) | T | 고정된 테스트 실행 |
| D4 | M | 구현 계약 충족 | 버전 고정 설계(Resource) | R | 설계 조각 게시 |
| D5 | H | 추적 가능한 채택 | 증거 경로 확인(Goal) | K | 그래프 동기화 및 검증 |

R, M, V, T, K가 서로 다른 역할이라도 실제 실행 주체가 같은 권한 토큰이나 동일 변경 작성자의 제어 아래 있을 수 있다. 따라서 Role이 다르다는 사실만으로 독립성 판정을 통과시키지 않는다.

SR은 H 경계 내부에서 선택 대안과 목표를 표현한다. 아래 Mermaid는 우리 내부 관계의 설명용 그림으로, 정식 iStar 그림 문법을 재현한 것이 아니다.

```mermaid
flowchart BT
  A["대안 A: 모든 변경 독립 검토"]
  B["대안 B: 위험별 검토 깊이, 모든 변경 독립 승인"]
  G["목표: 독립 승인 확보"]
  Q1["품질: 높은 검증 신뢰"]
  Q2["품질: 짧은 채택 소요"]
  Q3["품질: 낮은 운영 부담"]
  A -->|OR-refinement| G
  B -->|OR-refinement| G
  A -->|Help| Q1
  A -->|Hurt| Q2
  A -->|Hurt| Q3
  B -->|Help| Q1
  B -->|Help| Q2
  B -->|Help| Q3
```

이 예에서 A, B 모두 독립 승인 금지를 깨지 않는다는 조건에서 후보가 된다. 단독 작성자가 자기를 승인하는 대안 C는 점수가 높더라도 제외된다. B가 실제 더 빠르고 신뢰를 유지하는지는 가정이며 실측 not found.

### 7.4 검증 가능한 요구사항·필수 제약으로 변환

R-020-1: 변경 세트의 작성 주체가 동일 변경 세트의 승인 주체가 되면 시스템은 채택을 거부하고 해당 사유를 기록해야 한다.

R-020-2: 채택 판정에는 평가 대상 변경 ID, 요구/설계 버전, 해당 변경 버전의 시험 결과 ID, 독립 검토자 ID, 최종 승인자 ID가 포함되어야 한다.

R-020-3: 필수 추적 경로 중 하나가 없거나 버전이 맞지 않으면 자동 채택하지 않고 pending/blocked로 표시해야 한다.

R-020-4: 이미 채택한 요구/설계/코드 버전이 변경되면 관련 판정은 다시 검증 전까지 stale이어야 한다.

R-020-5: 시스템은 표준 용어 ID 및 관계 타입으로 연결하며 텍스트가 같다는 이유만으로 기존 증거 링크를 대체하지 않아야 한다.

[우리 제안] 수용 시험: 동일 주체로 승인 시도→거부, 다른 ID지만 동일 제어 주체로 승인→거부 또는 독립성 미확인 차단, 다른 주체+유효 검토+정합된 시험→채택 가능, 오래된 시험 SHA→차단, 링크 삭제→차단, 별칭 변경→동일 정규 ID 보존. 마지막 인간의 승인 자체는 별도 권한/판정 사건으로 남긴다. 이는 iStar/GRL의 필수 문법에서 직접 나온 운영 규칙이 아니라, 사용자 요구를 검증 가능하게 변환한 결과이다. SWEBOK 요구사항 검증의 상위 근거 https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf

### 7.5 숫자 예시: GRL 방식으로 대안 비교

실제 연구에서 추정한 계수가 아닌 설명용 가중치다. 대안 A, B의 선택 과업을 100으로 고정하고 비선택 과업은 여기서 비교 목적의 0으로 둔다. 미관측과 비선택은 별도 상태로 보존한다. 분해 없는 세 품질에 대한 직접 기여만 있고 허용오차는 영향을 주지 않는 설정이다.

| 품질 | A 기여/점수 | B 기여/점수 |
|---|---:|---:|
| Q1 검증 신뢰 | +80 | +50 |
| Q2 신속성 | -40 | +40 |
| Q3 운영 부담 경감 | -60 | +30 |

중요도 $(b_1,b_2,b_3)=(5,3,2)$일 때:

$$V_A=\frac{5(80)+3(-40)+2(-60)}{10}=16.$$
$$V_B=\frac{5(50)+3(40)+2(30)}{10}=43.$$

하지만 검증 신뢰의 중요도가 $(20,3,2)$로 바뀌면 $V_A=(1600-120-120)/25=54.4$, $V_B=(1000+120+60)/25=47.2$다. 즉 선호 순위가 뒤집힌다. 이것은 실증된 효용도, 확률도, 시스템 실제 성능도 아니다. 두 전략의 가중치 근거가 없다면 사람에게 상충과 민감도를 보여주고 최종 판단을 보류한다.

## 8. 온톨로지 검증, 알려진 사실 완전성, 약한 에이전트 지원

아래는 구현 프로파일 제안이다. SHACL은 RDF 데이터 그래프에 대해 shape 조건을 검증하는 W3C 표준이며, 필요한 경우 SHACL-SPARQL 제약을 활용할 수 있다. RDF/OWL 추론만으로 누락 데이터가 자동 실패한다고 가정하지 않는다. 출처 https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/rdf11-concepts/

### 8.1 강제 검사 규칙

| ID | 검사 |
|---|---|
| G01 | Dependency는 서로 다른 두 역할, 정확히 하나의 dependum, 유효 계약 ID를 가짐 |
| G02 | 내부 refinement와 contribution의 허용 타입 및 행위자 경계를 iStar 프로파일로 검사 |
| G03 | refinement 순환, 평가 SCC, self-contribution 검사 |
| G04 | 모든 Requirement는 원 Request, 목표, 규범 문장, 수용 기준과 소유 역할을 가짐 |
| G05 | 채택 후보의 Requirement → DesignPiece → ChangeSet → CodeArtifact 및 Requirement → TestCase → TestRun 경로를 ID로 검사 |
| G06 | TestRun.testedRevision이 채택할 변경과 정확히 일치해야 함; 요구·설계 기준 버전도 일치 |
| G07 | 작성자와 승인자의 정규 principalID 및 독립성 정책 검사 |
| G08 | 모든 결정은 선택 대안 및 근거, 배제 대안(있으면), 적용 버전, 최종 권한자를 가짐 |
| G09 | 기여 가중치의 출처/근거/적용 맥락/평가 알고리즘 버전 검사 |
| G10 | 용어의 표준 ID 검증; 신규 용어는 glossary 검토 대기 상태 |

예시 SHACL(우리 네임스페이스를 사용하는 도식적 코드; 실제 저장소에서 실행·검증하지 않음).

```turtle
@prefix ex: <urn:dev:> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:DependencyShape a sh:NodeShape ;
  sh:targetClass ex:Dependency ;
  sh:property [
    sh:path ex:dependerRole ; sh:minCount 1 ; sh:maxCount 1 ;
    sh:class ex:ActorRole ; sh:disjoint ex:dependeeRole
  ] ;
  sh:property [
    sh:path ex:dependeeRole ; sh:minCount 1 ; sh:maxCount 1 ;
    sh:class ex:ActorRole
  ] ;
  sh:property [
    sh:path ex:dependum ; sh:minCount 1 ; sh:maxCount 1
  ] .

ex:ContributionWeightShape a sh:NodeShape ;
  sh:targetClass ex:Contribution ;
  sh:property [
    sh:path ex:weight ; sh:datatype xsd:integer ;
    sh:minInclusive -100 ; sh:maxInclusive 100 ; sh:maxCount 1
  ] .
```

G05–G07에는 그래프 데이터셋 선택, revision 비교, 다중 주체 권한, provenance를 검사하는 별도 검증기가 필요하다. 동일 principalID뿐 아니라 독립성 정책이 충족되는지는 실제 인증·운영 로그가 결정한다. SHACL 문법만으로 권한 분리가 실제 작동한다고 보장할 수 없다.

채택 게이트를 다음과 같이 정의한다.

$$\mathrm{Eligible}(c)=B_{req}\land B_{trace}\land B_{rev}\land B_{test}\land B_{sep}\land B_{review}.$$

$c$는 변경 세트; $B_{req}$ 요구 수용 기준 명시 및 필수 충족, $B_{trace}$ 경로 존재, $B_{rev}$ 버전 정합, $B_{test}$ 해당 필수 테스트 통과, $B_{sep}$ 작성·승인 분리, $B_{review}$ 독립 검토 완료. 각 $B$는 증거 기반 Boolean; unknown은 채택 가능 판정에서는 false 취급하되 실제 상태는 unknown으로 보존한다.

$$\mathrm{Adopted}(c)=\mathrm{Eligible}(c)\land H_{approve}(c).$$

$H_{approve}$는 인간 최종 승인 사건의 유효성. 목표 만족도 점수 $V$는 이 식의 항이 아니다. 그래프에 채택 노드를 작성하는 행위도 권한 확인을 통과해야 한다.

### 8.2 문서 길이가 아닌 알려진 사실 완전성

사용자가 제공한 사실, 승인된 용어, 결정 계약, 확정된 설계 조건을 원천별 정규 factID로 만들고, 해당 요구/설계 조각에 반드시 반영해야 할 목록 $F(r)$을 결정 시점에 고정한다.

$$C_{facts}(r)=\frac{|\{f\in F(r):\exists\;\text{valid coverage link from an artifact to } f\}|}{|F(r)|}.$$

- $r$: 요구사항 버전, $F(r)$: 적용 대상의 필수로 알려진 사실 ID 집합.
- 분자: 문서의 해당 근거 조각과 검증된 coversFact 링크가 존재하고 해당 버전·의미가 일치하는 사실 수. 하나의 사실을 여러 번 써도 한 번만 센다.
- 분모: 고정된 필수 사실 수. 0이면 N/A; 분모를 낮춰 지표를 높이는 변경을 별도 검토한다.
- 모르는 사실 목록은 $U(r)$로 보존한다. $C_{facts}=1$이 미지의 모든 사실을 발견했다는 의미가 아니다.

유사한 방식으로 필수 경로 충족률 $C_{path}=n_{valid}/n_{required}$, 최신 증거 충족률 $C_{fresh}=n_{current}/n_{requiredEvidence}$를 정의한다. 모두 무차원 0..1이며 0 분모는 N/A. 필요한 모든 경로/증거 집합을 사전 고정하고, 유효 경로는 타입 및 revision 조건까지 만족해야 한다. 길이·노드 수를 완전성의 대용으로 쓰지 않는다.

이 세 지표는 본 보고서가 제안하는 지역 지표로, iStar 또는 GRL 표준 공식은 아니다. 목표 기반 요구 완전성에 대한 배경 https://doi.org/10.1016/j.infsof.2019.08.003 ; 제약 검증 https://www.w3.org/TR/shacl/

### 8.3 약한 에이전트의 작업 양식

요청별 생성 작업은 JSON 또는 RDF 조각을 채우는 형태로 제한한다. 예:

```yaml
requestID: U-020
requirementID: R-020-1
ownerRoleID: R
goalID: G-independent-approval
statement: 동일 작성 주체의 자기 승인을 거부해야 한다
acceptanceCriteriaIDs: [AC-deny-self, AC-deny-stale, AC-log-reason]
knownFactIDs: [F-maker-not-approver]
unknowns:
  - id: U-principal-mapping
    question: 여러 에이전트의 권한 주체를 어떻게 동일성 판정하는가
    status: unresolved
alternatives: [ALT-all-review, ALT-risk-tier]
contributions:
  - sourceID: ALT-risk-tier
    targetID: Q-review-time
    type: Help
    weight: null
    basis: 가정, 계측 필요
validation:
  schemaVersion: v1
  state: draft
```

작업 순서: (1) 원 요청과 기존 정규 용어 후보 조회 → (2) 역할/목표/의존성/수용조건 초안 생성 → (3) 타입 및 필수 필드 검사 → (4) 누락만 보완, 없던 근거는 만들지 않고 unknown 표시 → (5) 대안별 긍정·부정 기여 기록 → (6) 설계·코드·테스트 증거 동기화 → (7) 독립 검토 및 인간 최종 판단. 단계별 체크는 자동화할 수 있으나 의미적 불확실성이 남으면 인간의 마지막 결정 묶음으로 전달한다. LLM 모델 생성 연구에서도 문법과 의미 품질 지원의 필요성이 제기되며, 자동 생성의 완전성 보장은 아직 확인되지 않았다. https://doi.org/10.1587/transinf.2025KBP0001 ; https://doi.org/10.1016/j.infsof.2025.107839

## 9. 도입 실험과 채택 기준

[우리 제안] 두 가지 실험 팔을 사전 고정한다. 기준 팔은 기존 요구-설계-코드-테스트 그래프, 실험 팔은 기존 시스템에 최소 SD/SR/GRL 판단 근거를 추가한 것이다. 같은 요청 묶음과 동일 모델 버전·도구·시간 예산·가능한 경우 시드를 사용한다. 채택 판단자는 가능하면 출처 팔을 모르는 상태로 평가한다. 개발 에이전트와 기준 채점 작성자는 분리한다.

| 측정 지표 | 분자/분모 혹은 정의 |
|---|---|
| 의존 누락 검출 재현율 | 참으로 존재하는 의존 결함 중 검출한 수 / 독립 정답 의존 결함 수 |
| 갈등 검출 정밀도 | 독립 평가로 실제 갈등으로 인정된 경고 수 / 전체 경고 수 |
| 수용 조건 정확도 | 독립 채점자가 참으로 인정한 조건 수 / 작성된 조건 수 |
| 알려진 사실 완전성 | 8.2절 C_facts, 요청 버전별 |
| 경로·버전 정합 | 8.2절 C_path, C_fresh |
| 독립성 위반 | 금지된 동일 주체의 채택 시도 중 실제 통과 건수 / 금지 시도 수 |
| 인간 검토 부담 | 요청별 검토 시간(초), 보류/재질문 횟수 |
| 실제 채택 품질 | 독립 정답 기준 적절히 채택 또는 거절한 요청 수 / 판정 가능한 요청 수 |

정답은 사전에 작성하고 반대 대안, 누락 의존, 상충 품질, 오래된 시험, 자기 승인 시도, 이름만 같은 다른 노드를 의도적으로 포함한다. 분모가 0이면 N/A. 시나리오별 표본 수, 실패/미평가 수, 같은 요청의 양 팔 차이를 보고한다. 임의로 정한 표본 크기를 문헌의 검증된 권고값으로 소개하지 않는다. 필요한 효과량과 분산 자료: not found; 첫 파일럿에서 추정하고 본 실험에서 표본을 사전 결정한다.

게이트는 필수 독립성 및 버전 위반이 없는지 확인하며, 새 모델이 인간 검토 부담을 실제 줄이는지와 의미 오류를 더 찾아내는지는 별도 실험 판정으로 판단한다. 긍정 결과가 없다면 역할 의존성 카드 및 선택 근거의 제한 적용만 유지할 수 있다. 연구 배경: Horkoff et al. (2010) https://www.cs.toronto.edu/~jenhork/Papers/PoEM10_Horkoffetal.pdf ; Santos et al. (2016) https://docentes.fct.unl.pt/sites/default/files/mgoul/files/re_2016_eyetracker_istar.pdf ; Abrahão et al. (2019) https://doi.org/10.1016/j.infsof.2019.08.003

## 10. 도구 및 구현 단계

[관행/방법] jUCMNav는 URN/GRL의 공개 모델링·평가 도구로 문헌에 소개되며, 여러 평가 방식을 지원한다. Amyot et al. (2010), https://doi.org/10.1002/int.20433 ; Amyot, Rashidi-Tabrizi, Mussbacher, Kealey, Tremblay, Horkoff (2013), iStar workshop, https://ceur-ws.org/Vol-978/ ; 도구 도움말 https://github.com/JUCMNAV/LEGACY_seg.jUCMNav/blob/master/helpcontent/helponline.html . 이 조사에서는 실제 설치/실행·라이선스 판정·최신 유지보수 상태·버전별 결과 대조를 수행하지 않았다. not found: 기존 RDF 온톨로지에 그대로 가져올 수 있는 공식 완전 호환 변환기.

[우리 제안] 먼저 외부 도구에 시스템 전체를 옮기는 대신 최소 내부 스키마와 검증기를 구현한다. 추후 GRL 교환 형식/도구에 내보내는 어댑터를 별도 검증한다. 구현 순서는 역할/의존성 계약, 요구 수용 조건, 경로 검증, 상충 및 근거 카드, 마지막에 정량 평가 모듈이다. 작은 파일럿에서 도입 비용이 편익을 초과하면 정성 평가까지만 채택한다.

## 11. 근거 수준과 조사 한계

- iStar 2.0 언어와 GRL의 핵심 타입·링크·평가 방식은 명세를 기준으로 확인했다. 표준 전체에 대한 도구 적합성 인증은 하지 않았다.
- GRL 평가의 세부 수식은 2010년 저자 논문 공개 원고의 예시 알고리즘을 확인하여 재표현했다. 2018 표준 Appendix II의 전체 페이지·정량/정성 모든 표 및 현재 도구 소스코드와의 완전 동일성 검증은 not found. 표준 PDF와 일부 저자 PDF의 화면 캡처 접근이 실패했으며 검색 가능한 본문 텍스트를 이용했다. Horkoff & Yu 비교 논문의 첫 페이지는 화면으로도 확인했다.
- 출판사 페이지가 접근을 막은 연구는 공개 초록 또는 저자 원고 범위에 한정했다. 184명 실험 등의 개별 효과량, 분산, 원자료 재분석은 not found.
- 이 조사에서 발견하지 못한 자료는 세상에 존재하지 않는다는 뜻이 아니다. 이 보고서는 검색 기반 서술 조사이며 메타분석이 아니다.
- 본문의 역할 분류, 명명 그래프, 가중치, 검사 코드 및 채택 조건은 내부 설계를 위해 제안한 것이다. 실제 저장소에 적용하거나 테스트한 결과는 아니며, 독립성/버전 정책 및 사전 정답 집합은 사용자 판정이 필요하다.

## 12. 최종 권고 — 우리 경우에 적용할 사항과 근거 URL

| 권고 | 우리 시스템에서 달라지는 것 | 출처 URL |
|---|---|---|
| 기능 분해와 의도 분석 분리 | 기능의 세부 조각은 기존 그래프, 선택 이유와 역할 의존은 SD/SR | https://arxiv.org/abs/1605.07767 ; https://www.itu.int/rec/T-REC-Z.151-201810-I/en |
| 역할/구체 실행 주체 구분 | 역할명과 실제 principalID를 분리하여 승인 제약 적용 | https://arxiv.org/abs/1605.07767 ; https://www.w3.org/TR/prov-o/ |
| 5항 의존 객체 | 왜, 무엇, 누가, 어떻게와 계약을 보존 | https://arxiv.org/abs/1605.07767 ; https://www.itu.int/rec/T-REC-Z.151-201810-I/en |
| 품질과 hard goal 분리 | 발화의 선호를 바로 합격 조건으로 바꾸지 않고 측정·수용 조건을 연결 | https://arxiv.org/abs/1605.07767 ; https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf |
| 정성 기여 우선 | 장단점·미지·갈등을 근거와 함께 기록 | https://doi.org/10.1002/int.20433 ; https://doi.org/10.1007/s00766-011-0143-y |
| GRL 전략을 고정하고 민감도 비교 | 가중치·알고리즘·버전·가정을 기록, 순위 뒤집힘 표시 | https://www.itu.int/rec/T-REC-Z.151-201810-I/en ; https://doi.org/10.1002/int.20433 ; https://doi.org/10.1007/s00766-011-0143-y |
| 점수와 확률을 분리 | 만족도는 선호 판단의 점수로만 저장 | https://www.itu.int/rec/dologin_pub.asp?id=T-REC-Z.151-201810-I%21%21PDF-E&lang=s&type=items |
| 평가 순환 차단 및 근거 중복 표시 | 실제 사회적 피드백은 남기되 평가 DAG와 분리 | https://arxiv.org/abs/1605.07767 ; https://www.itu.int/rec/T-REC-Z.151-201810-I/en |
| 요청별 소형 뷰 | 전체 그래프가 아닌 필요한 역할/결정/시험만 펼침 | https://arxiv.org/abs/1605.07767 ; https://werpapers.dimap.ufrn.br/papers/WER2016/WER_2016_paper_45.pdf ; https://docentes.fct.unl.pt/sites/default/files/mgoul/files/re_2016_eyetracker_istar.pdf |
| 정규 URI와 provenance로 추적 | 문자열 매칭이 아니라 버전 일치 경로와 실제 시험 증거를 검증 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ |
| 알려진 사실 완전성 및 자기 승인 금지 | 길이·가중평균이 아닌 고정 계약과 독립성 강제 게이트(지역 설계 규칙) | https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf ; https://www.w3.org/TR/shacl/ ; https://doi.org/10.1007/s00766-011-0143-y |
| 약한 에이전트에 타입 제한 양식 | 누락 보완은 기계적으로, 확인 불가 사실은 unknown 처리 | https://doi.org/10.1016/j.infsof.2025.107839 ; https://doi.org/10.1587/transinf.2025KBP0001 ; https://www.w3.org/TR/shacl/ |
| 인간 최종 판정 유지, 도입 효과를 자체 실험 | 목표 모델 자체가 채택하는 것이 아니라 증거를 모으고 사람에게 상충을 전달 | https://www.cs.toronto.edu/~jenhork/Papers/PoEM10_Horkoffetal.pdf ; https://doi.org/10.1007/s00766-011-0143-y ; https://doi.org/10.1016/j.infsof.2019.08.003 |
