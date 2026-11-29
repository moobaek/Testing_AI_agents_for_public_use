---
id: R019-webgpt
question_id: R019
domain: requirements-engineering
source: webgpt
title: KAOS 목표 분해와 장애물 분석
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #19 — 상위 목적에서 하위 요구사항이 왜 필요해졌는지 목표 분해와 장애물의 근거로 남긴다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R019 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# KAOS 목표 지향 요구공학: 상위 목적에서 검증 가능한 말단 요구와 설계 근거를 도출하는 방법

- 조사일: 2026-11-29
- 연구 질문: KAOS(Goal-Oriented Requirements Engineering)를 채택하면 상위 목적을 구체적 요구로 정제하면서 각 요구의 존재 이유, 책임, 검증 근거를 어떻게 보존할 수 있는가?
- 대상: 대화로 요청을 접수하고 AI 에이전트가 설계·개발·검증을 수행하며 사람이 최종 채택 여부를 결정하는 소규모 개발 관리 시스템.
- 조사 방식: 일반 웹 검색과 저자 공개 논문·기관 서지·공식 표준 열람. 딥리서치 미사용. 아래 사례의 보고 수치와 이 시스템에 대한 설계 제안을 구분한다.
- 근거 수준: **[확립]** 문헌에서 정의·증명한 의미론 또는 표준 명세(경험적 우월성이라는 뜻은 아님); **[관행/관찰]** 실무 가이드·사례에서 보고된 방법이나 수치(일반화 불가); **[제안]** 우리 시스템에 맞춘 도출 규칙·예제·측정식; **[미확립]** 효과·비교우위에 관한 미검증 가설. 확인하지 못한 자료는 **not found**라고 표시한다.

## 0. 결론

KAOS를 요구 문서를 더 많이 작성하는 방법이 아니라 **요구가 성립하는 이유를 나타내는 검증 가능한 목표 정제 그래프**로 채택하는 것이 적합하다. 핵심은 상위 목표 G를 하위 목표들의 집합과 독립적인 도메인 지식 D로부터 논리적으로 도출할 수 있게 하는 것이다. 각각의 말단 목표는 책임 있는 단일 에이전트에 할당하고, 해당 에이전트가 관측하고 통제할 수 있는 상태 및 오퍼레이션으로 연결한다. 장애 분석은 최초 목표의 지나친 이상화와 빠진 요구를 찾는 데 사용한다. 이 구성은 원래 KAOS의 개념 모델, 정제, 책임 할당, 오퍼레이션, 장애 분석에 근거한다. (Dardenne, van Lamsweerde & Fickas, 1993, Science of Computer Programming; https://doi.org/10.1016/0167-6423(93)90021-G ; Ponsard et al., 2005, ENTCS, https://doi.org/10.1016/j.entcs.2004.08.067 ; van Lamsweerde & Letier, 2000, IEEE TSE, https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf)

**우리 사례의 제안:** 요청은 발화 그대로 보존하되 요구와 동일시하지 않는다. 상위 목표, 정제 묶음, 도메인 가정, 기대사항, 말단 요구, 책임, 오퍼레이션, 장애, 해결 대안, 채택 결정, 검증 결과를 서로 다른 노드 종류로 관리한다. 정제의 충분성·일관성·최소성, 말단 실현 가능성, 출처 및 버전의 정합성을 명시적 검토 의무로 둔다. 채택은 독립 검토와 사람이 결정한 증거 묶음에 대해서만 허용한다. 모든 요구의 자연어를 완전히 형식화하기보다 채택 게이트·데이터 무결성·권한 경계처럼 위반하면 큰 문제가 생기는 부분부터 형식화한다. 근거: https://webperso.info.ucl.ac.be/~avl/files/avl-faust-fmics04-v2-1.pdf ; https://aisel.aisnet.org/amcis2010/177/ ; https://docentes.fct.unl.pt/mgoul/files/espadagoulaoaraujocaise2013.pdf

단, KAOS가 LLM 기반 개발 팀에서 오류를 특정 비율로 감소시키거나 약한 에이전트가 자동으로 정확한 모든 요구를 도출한다는 대조 실험은 **not found**. 따라서 이번 제안은 방법론 도입의 근거와 구현 설계이지 효과가 이미 실증된 제품의 성능 보고가 아니다.

## 1. 조사 범위·원전·전제

### 1.1. 씨앗 문헌 확인

| 자료 | 확인한 내용과 접근 수준 | URL |
|---|---|---|
| Axel van Lamsweerde, Goal-Driven Requirements Engineering: the KAOS Approach, UCLouvain 연구 페이지 | 연구 목적과 저자 공개 논문 목록 직접 확인. 정제, 장애, 책임 배정, 충돌, 행동 모델, 도구에 대한 원전으로 연결 | https://webperso.info.ucl.ac.be/~avl/gore.php |
| Axel van Lamsweerde, Requirements Engineering: From System Goals to UML Models to Software Specifications, Wiley, 2009, ISBN 9780470012703 | 씨앗 Wiley 주소 직접 열기 실패했으나 검색 색인 및 UCLouvain 기관 서지에서 동일 저서와 구성 확인. 전체 본문 열람은 not found | https://qa.store.wiley.com/en-us/requirements-engineering-from-system-goals-to-uml-models-to-software-specifications-1st-edition-p-9780470012703 ; https://research.dial.uclouvain.be/entities/publication/ddcd5cbc-c76d-4da2-bd29-509cbf0f9399 |
| IEEE Computer Society, SWEBOK Guide V4.0, Software Requirements | 씨앗 페이지 직접 접근 403, 검색 색인에서 제1장 도출 요구·정형 분석·갈등·검증·추적성·변경 관리 목차 확인. 전체 본문을 읽었다고 주장하지 않음 | https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics |
| Respect-IT, A KAOS Tutorial, v1.0, 2007-10-18 | 실무 튜토리얼 공개 본문, 책임·도메인 가정·목표 모델 확인 | https://www.objectiver.com/fileadmin/download/documents/KaosTutorial.pdf |

SWEBOK은 일반 요구공학 지침을 확인하는 권위 있는 자료이지 KAOS의 특정 논리 공식에 대한 원전은 아니다. KAOS 세부 의미론은 아래 원 논문에서 가져온다.

### 1.2. 가정과 경계

이 보고서에서는 개발관리 시스템의 자동화 부분(요청 정리, 지식 그래프, 작업 오케스트레이션, 검증기, 채택 게이트)을 software-to-be로, 요구를 발화하는 이해관계자와 최종 채택 권한을 가진 사람, 외부 저장소·실행 서비스를 그 환경으로 놓는다. LLM 자체도 개발관리 시스템이 통제할 수 있는 역할·도구·프로세스와 외부에서 제공되는 모델 서비스로 나누어 볼 수 있다. 정확한 경계는 구현 시 승인해야 한다. KAOS의 agent는 인간·장치·프로그램을 모두 포함하는 개념이지 LLM의 동의어가 아니다. (Letier & van Lamsweerde, ICSE 2002, https://doi.org/10.1145/581339.581353 ; Ponsard et al., https://webperso.info.ucl.ac.be/~avl/files/avl-faust-fmics04-v2-1.pdf)

기존 사용자 설명을 프로젝트 전제로 사용하며 실제 저장소의 스키마·코드·권한 체계·실측 성능은 이번 연구에서 감사하지 않았다. 이후 ID(G-0, R-1 등), 스키마 IRI, 가정, 수치 목표는 모두 예시 설계이며 기존 프로젝트의 확정 ID 또는 실측 결과가 아니다.

## 2. KAOS의 정확한 의미론

### 2.1. 개념 사전

[확립] KAOS는 목표, 객체, 에이전트, 오퍼레이션 관점을 연결한다. 객체 모델은 목표가 사용하는 도메인 개념을, 에이전트 모델은 책임과 관측·통제 가능성을, 오퍼레이션 모델은 의도된 상태 전이와 그 제약을 명세한다. 원래 메타모델 자체도 개념과 의미 관계를 그래프로 표현한다. (Dardenne et al., 1993, https://doi.org/10.1016/0167-6423(93)90021-G ; Respect-IT, 2007, https://www.objectiver.com/fileadmin/download/documents/KaosTutorial.pdf ; https://objectiver.com/index.php?id=85)

| 개념 | 문헌 의미를 보존한 정의(한국어 재서술) | 우리 시스템에서의 예 | 원전 |
|---|---|---|---|
| Goal(목표) | 복합 시스템이 충족해야 할 의도된 행동/상태에 관한 규범적 명제. 여러 에이전트가 협력할 수 있으며 추상도는 다양하다 | 모든 채택 변경이 검증된 설계와 일치함 | https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf ; https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf |
| Requirement(요구사항) | 소프트웨어로 구성될 시스템 에이전트의 책임으로 할당된 말단 목표 | 채택 게이트는 승인 근거가 불충분하면 채택 전이를 거부 | https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf ; https://objectiver.com/index.php?id=85 |
| Expectation(기대사항) | 환경 에이전트의 책임으로 할당된 말단 목표. 시스템이 전부 강제할 수는 없다 | 사람은 제안된 선택지의 의미와 위험을 검토하고 판정한다 | https://objectiver.com/index.php?id=85 ; https://www.objectiver.com/fileadmin/download/documents/KaosTutorial.pdf |
| Domain property(도메인 속성/사실) | 소프트웨어가 구현해야 할 의도와 달리 환경에 대해 기술하는 명제. 소프트웨어와 독립적으로 성립하는 도메인 지식 | 저장소의 특정 commit ID가 식별하는 커밋 객체에 관한 검증된 사실 | https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf |
| Domain invariant(도메인 불변식) | 도메인 객체의 모든 관련 상태에서 성립한다고 알려진 성질 | 특정 상태 기계에 독립적으로 성립하는 검증된 상태 제약(해당 제약의 기원을 기록) | https://www.objectiver.com/fileadmin/download/documents/KaosTutorial.pdf |
| Domain hypothesis(도메인 가설/가정) | 도메인 객체에 대해 성립할 것으로 가정하는 속성. 정제의 충분성을 논증하는 전제로 쓰되 사실과 구분한다 | 외부 저장소가 권한 있는 조회에 결국 응답한다 | https://www.objectiver.com/fileadmin/download/documents/KaosTutorial.pdf |
| Agent(에이전트) | 오퍼레이션을 수행하고 객체 상태를 관측·통제할 수 있는 능동적 구성요소(사람/장치/프로그램) | 검증기, 설계 에이전트, 채택 게이트, 최종 판정자 | https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf |
| Responsibility(책임) | 에이전트가 자기 행동을 제한하고 맡은 오퍼레이션을 요구 조건에 따라 수행함으로써 목표를 만족시키겠다는 책임 관계 | 채택 게이트가 거부·허용 전이를 통제 | https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf ; https://doi.org/10.1145/581339.581353 |
| Operation(오퍼레이션) | 객체 상태에 관한 입출력 관계/상태 전이. 도메인 조건과 목표 달성을 위해 추가한 요구 조건을 구분 | ValidateSnapshot, RecordVerdict, Adopt | https://webperso.info.ucl.ac.be/~avl/files/FSE02.pdf |
| Obstacle(장애) | 주어진 도메인에서 가능한 조건으로서 목표의 부정을 함의하는 명제 | 실제로 추적 근거가 불충분한 스냅숏이 채택됨 | https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf |
| Conflict/Divergence(충돌/발산) | 목표들의 동시 만족이 불가능한 경우 또는 특정 가능한 경계 조건에서 불가능해지는 경우 | 즉시 채택과 검증 전 채택 금지의 충돌 | https://doi.org/10.1109/32.730542 |

용어 주의: 2000년 장애 논문은 환경 에이전트에 할당한 말단 목표를 assumption으로 부르기도 한다. 이후 실무 표현인 expectation과 도메인 속성의 hypothesis/invariant를 혼동하지 않도록, 우리 용어집에서는 **기대사항=환경 책임 목표**, **도메인 가정=정제에 사용하는 독립적 기술 명제**, **요구사항=시스템 책임 목표**로 구별할 것을 제안한다. 도메인 가정이 틀릴 가능성을 숨기기 위해 expectation을 domain fact로 승격해서는 안 된다. 근거: https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf ; https://www.objectiver.com/fileadmin/download/documents/KaosTutorial.pdf

### 2.2. 목표 명세와 시간 의미

[확립] KAOS는 목표를 자연어로 정의하고 필요할 경우 시간 논리로 명세한다. Achieve, Maintain, Avoid, Cease는 시간적 행동의 종류를 표현하는 목표 패턴이다. 다음 식은 전역 범위를 명시한 동등한 일반적 표기이다(각 원전의 세부 기호·시간 모델에는 차이가 있음). 출처: van Lamsweerde, RE 2001, https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf ; van Lamsweerde & Letier, TSE 2000, https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf ; Alrajeh et al., ICSE 2012, https://webperso.info.ucl.ac.be/~avl/files/icse12.pdf

| 패턴 | 대표 형식 | 의미 |
|---|---|---|
| Achieve | $$\Box(C\to\Diamond T)$$ | C가 발생한 시점마다 T가 그 시점 또는 이후에 성립 |
| Bounded Achieve | $$\Box(C\to\Diamond_{\le d}T)$$ | C 발생 뒤 d 이내(경계 포함)에 T 성립 |
| Maintain | $$\Box(C\to T)$$ | 모든 관련 시점에서 C이면 T |
| Avoid | $$\Box(C\to\neg T)$$ | C일 때 T가 성립하지 않아야 함 |
| Cease | $$\Box(C\to\Diamond\neg T)$$ | C가 성립하면 결국 T가 해소됨 |

기호: C는 촉발/맥락 조건, T는 목표 상태 명제, □는 모든 현재·미래 시점, ◇는 현재 또는 미래의 어떤 시점, ¬는 부정, →는 함의, d는 비음수 시간 상한이다. 시간 단위(논리 tick, 초, 업무일 등)는 모델마다 지정한다. 일시적인 이벤트는 상태 플래그와 구분한다. Maintain의 예는 조건부 불변식이며 지속 구간이 필요한 Maintain은 until/weak-until 등의 패턴을 사용한다. 실제 정책을 유한 이력으로 검증할 때 아직 기한이 오지 않은 목표는 실패나 성공이 아닌 pending으로 기록하는 것을 제안한다. 무한 미래의 Achieve를 유한 로그에서 항상 판정할 수 있다고 주장하지 않는다.

### 2.3. AND 정제: 논리적 충분성, 일관성, 최소성

[확립] Ponsard, Massonet, Rifaut, Molderez, van Lamsweerde & Tran Van의 *Early Verification and Validation of Mission Critical Systems* (FMICS 2004; ENTCS 133, 2005, pp. 237–254) Definition 2.1은 다음 조건을 준다. 본문 공개판 §2.1: https://webperso.info.ucl.ac.be/~avl/files/avl-faust-fmics04-v2-1.pdf ; 출판본 https://doi.org/10.1016/j.entcs.2004.08.067

$$D,\ G_1,\ldots,G_n\models G \qquad\text{(completeness)}$$

$$D,\ G_1,\ldots,G_n\not\models\bot \qquad\text{(consistency)}$$

$$\forall i\in\{1,\ldots,n\}:\quad D,\ \bigwedge_{j\ne i}G_j\not\models G \qquad\text{(minimality)}$$

정의: G는 상위 목표, G_i는 하위 목표, n은 하위 목표의 수(양의 정수), D는 도메인 이론(명제 집합), ⊨는 가능한 모든 해석/행동에서의 의미론적 함의, ⊥는 거짓/모순, ∧는 논리곱이다. 세 식은 각각 다음 검증 의무와 동등하다.

| 의무 | SAT/모델 검사 관점 | 실패 해석 |
|---|---|---|
| 충분성 | $$D\land\bigwedge_iG_i\land\neg G$$ 가 UNSAT | SAT이면 하위 목표 모두가 성립해도 상위 목표가 실패하는 반례 |
| 일관성 | $$D\land\bigwedge_iG_i$$ 가 SAT | UNSAT이면 모순에서 무엇이든 도출한 공허한 정제 |
| 최소성 | 각 i에 대해 $$D\land\bigwedge_{j\ne i}G_j\land\neg G$$ 가 SAT | UNSAT이면 그 정제 묶음에 i가 불필요하거나 D가 지나치게 강함 |

SAT는 만족하는 해석/행동이 존재한다는 뜻이며 UNSAT은 없다는 뜻이다. 시간 논리 식의 경우 적합한 시간 모델 검사기를 사용해야 한다. 제한된 길이 k에서 반례를 못 찾았다는 사실은 제한 없는 정제 증명이 아니다. 검증 결과에는 모델·범위·solver·판정 버전을 저장한다(우리 제안). 정제는 충분 조건이지 일반적으로 G와 하위 목표 논리곱의 양방향 동치는 아니다. 최소성도 이 정제 묶음 안에서의 논리적 최소성이지 비용 최적성이나 최적 설계의 증명이 아니다.

[확립] Darimont & van Lamsweerde, FSE 1996, pp. 179–190은 검증된 정제 패턴을 재사용해 형식 추론을 지원하는 접근을 제시한다. 패턴 자체의 증명과 그 패턴을 실제 도메인에 적용하는 전제의 확인은 별개다. 원문 기관 초록 및 서지: https://research.dial.uclouvain.be/entities/publication/86835065-9673-45e4-95b8-390c35302c68 ; https://doi.org/10.1145/239098.239131 (기관 첨부 전문은 restricted access).

### 2.4. OR 정제: 대안인 정제 묶음

[확립] OR는 상위 목표를 달성하는 서로 다른 충분한 정제 집합이다. 각 집합 내부에는 AND 정제가 존재할 수 있고, 하나 이상의 대안이 가능하다. KAOS 목표 구조는 공유 하위 목표를 허용하는 AND/OR DAG(방향 비순환 그래프)이다. 출처: https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf ; https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf

$$\forall a\in A:\quad D_a\land \bigwedge_{i\in I_a} G_{a,i}\models G$$

A는 가능한 정제 대안의 집합, a는 대안의 식별자, I_a는 a 내부 하위 목표들의 인덱스 집합, D_a는 해당 대안의 도메인 전제다. 각각의 대안에 충분성·일관성·최소성 검토를 수행한다. 서로 다른 D_a가 필요할 수 있기에 D_a의 실현 가능성·진위를 별도 검토한다. OR를 XOR(정확히 하나)로 간주하지 않는다. 구현 시 선택한 대안만 활성화할 수는 있으나 이는 구성 관리 정책이다. 미선택 대안은 왜 기각했는지와 전제를 보존한다. 다른 대안의 하위 요구를 섞어 모두 충족했다고 계산하면 정제의 의미가 깨진다.

### 2.5. 책임과 실현 가능성

[확립] Letier & van Lamsweerde, *Agent-Based Tactics for Goal-Oriented Requirements Elaboration*, ICSE 2002, pp. 83–93은 목표가 단일 에이전트에 할당될 때까지 정제하고, 그 에이전트가 목표를 실현할 수 있을 때만 책임을 배정한다는 원리를 제시한다. 목표가 에이전트가 관측하거나 통제하지 못하는 변수를 포함하면 추가 정제·에이전트 추가·책임 재할당이 필요할 수 있다. 논문 초록은 상당한 규모의 두 사례에서 적용했다고 보고한다. 전체 원문 링크는 열람 실패하여 실현 가능성의 모든 세부 분류·정리와 사례별 정량치 재검증은 not found. https://doi.org/10.1145/581339.581353 ; https://research.dial.uclouvain.be/entities/publication/bce90b0f-32b2-4546-a319-469a22cad035

[제안] 각 말단에 단일 accountable agent와 별도 수행·검토 역할을 저장한다. 다음은 완전한 KAOS 실현 가능성 정리라기보다 구현 전 필요조건 체크다.

$$M_r\subseteq Mon(a),\qquad C_r\subseteq Ctrl(a)$$

M_r: r을 판단하기 위한 관측 변수/이벤트 집합, C_r: r의 만족을 위해 에이전트가 직접 제어해야 하는 변수·전이 집합, Mon(a)/Ctrl(a): 에이전트 a에게 허용된 실제 관측/통제 인터페이스 집합. 타 에이전트가 제공하는 변수는 인터페이스·기대사항으로 명시한다. 포함 관계가 맞아도 제시간에 행동할 수 있는지, 입력이 최신인지, 다른 책임과 충돌하는지는 추가 검증한다.

예: 설계 작성 에이전트에게 테스트 성공을 보장하라는 목표를 그대로 배정하면 안 된다. 설계 작성자에게는 요구에 맞는 설계 조각 생산을, 실행기에 실제 테스트 결과의 기록을, 검증기에 테스트 적합성 판단을, 게이트에 채택 허용 여부를 각각 배정한다.

## 3. 장애 의미론과 누락 요구 발견

### 3.1. 장애의 정확한 조건

[확립] van Lamsweerde & Letier, *Handling Obstacles in Goal-Oriented Requirements Engineering*, IEEE Transactions on Software Engineering 26(10), 2000, pp. 978–1005, §3.1–3.3. https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf

$$D,O\models\neg G \qquad\text{(obstruction)}$$

$$D,O\not\models\bot \qquad\text{(domain consistency)}$$

O는 도메인 D 안에서 실제 가능한 장애 명제다. 단지 G를 방해할지도 모른다는 자연어 위험 후보는 위 두 조건이 검토되기 전에는 확정 장애가 아니다. O는 G를 위반하기 위한 충분 조건이며, 장애의 부정은 G 달성에 필요한 조건이 된다. 여러 장애의 완전성은 다음과 같이 정의된다.

$$D,\bigwedge_{i=1}^n\neg O_i\models G$$

각 O_i는 G를 방해하는 장애이며, 장애 집합이 도메인에 관해 완전하다면 알려진 모든 장애를 피했을 때 G가 성립한다. 도메인 D의 지식이 빠졌다면 완전성 판단도 상대적이다.

장애 AND 정제는 하위 장애들을 모두 만족하는 행동이 상위 장애를 일으키고 그 행동이 가능해야 한다. OR 장애 정제에서는 각 하위 장애가 독립적으로 상위 장애의 충분 조건이며 각각 도메인과 일관된다. 완전한 OR 장애 정제는 D와 모든 하위 장애의 부정이 상위 장애의 부정을 함의해야 한다. 상호배타성은 필요할 때만 추가한다. 원전 §3.3: https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf

### 3.2. 장애 도출 절차

[확립/관행] 목표의 부정에서 역추론(regression)을 하고 도메인 속성이나 재사용 패턴을 적용하여 더 구체적인 장애를 도출한다. 예컨대 Achieve 목표 $$\Box(C\to\Diamond T)$$ 의 부정은 $$\Diamond(C\land\Box\neg T)$$ 이고, Maintain 목표 $$\Box(C\to T)$$ 의 부정은 $$\Diamond(C\land\neg T)$$ 이다. 목표 달성에 필요한 중간 상태를 찾고 그 부재·지연·잘못된 값·잘못된 주체·지속 실패 등을 조사한다. 원전: https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf ; https://webperso.info.ucl.ac.be/~avl/files/icse12.pdf

[제안] 우리 사례에서 장애 후보를 자동 제안할 때 다음 질문을 고정한다.

| 장애 후보 | 무엇을 검토하는가 | 해결 후보 |
|---|---|---|
| 발화의 대상을 잘못 식별 | 지시 대상의 IRI가 복수인가, 약어가 모호한가 | Glossary ID 후보 표시 및 선택, unresolved |
| 가정이 틀림 | 외부 테스트 실행 결과가 누락되거나 지연되었는가 | 오류/timeout 상태 기록, 재실행 및 보류 |
| 그래프 경로가 끊어짐 | 요구→설계→코드→검증의 특정 구간이 없는가 | 형식 제약, 버전 고정, 빈칸 복구 작업 |
| 허위 경로 | 이름만 같은 코드/테스트 또는 다른 대안·리비전의 연결인가 | 적합한 관계 타입, 출처, 스냅숏 및 대안 범위 검증 |
| 생성자 자기 승인 | 검토자의 실질 주체가 제작자 집합에 포함되는가 | 권한 분리, 독립 검토, 기계적 채택 차단 |
| 설계 변경 후 오래된 테스트 | 현재 commit/design version과 검증 결과가 일치하는가 | 검증 결과 무효화, 영향 범위 재검증 |
| 누락된 알려진 사실 | 기준 사실 집합에 있지만 설계에 반영되지 않았는가 | 결손 목록과 근거를 제시, 명시적 제외의 승인 |
| 사람의 판정 지연 | 사람만 결정할 수 있는데 답이 오지 않는가 | review-ready/보류 유지, 재알림, 절대 자동 승인하지 않기 |

위 목록은 KAOS 장애 패턴을 프로젝트에 적용한 제안으로, 실제 장애 발생 건수·확률은 not found. 빈 경로 자체는 안전 목표의 위반이 아니라 채택 준비 목표의 장애 후보이며, 빈 경로인데 실제 채택한 경우에 안전 목표의 장애가 성립한다.

### 3.3. 해결 전략

[확립] 2000년 원전 §6에는 장애 제거(목표/에이전트 대체, 예방, 목표 비이상화, 도메인 변환), 장애 발생 감소, 장애 허용(복구·완화)이 있다. https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf

| 전략 | 의미 | 우리 적용(제안) |
|---|---|---|
| Prevention | 장애 O=◇OC에 대해 새 목표 □¬OC 도출 | 불완전 증거에 대한 채택 전이 금지 |
| Goal substitution | 해당 장애가 있는 정제 대신 다른 충분한 목표 정제 사용 | 이벤트 누락 시 복구 가능한 저장소 전수 대조 방식을 대안으로 설계 |
| Agent substitution | 수행 책임을 다른 에이전트에 배정하여 장애 제거 | 자유문장 평가를 독립 검증기로 이동 |
| Goal deidealization | 실현 불가능한 이상적 목표를 약화·조건화, 영향을 관련 목표로 전파 | 모든 요청 자동 해결 대신 해석 가능한 요청은 처리하고 나머지는 명시적 보류; 기존 최종 채택 안전 조건은 유지 |
| Domain transformation | 도메인 자체를 바꾸어 장애가 불가능하거나 방해가 되지 않도록 함 | 외부 로그 수집기가 안정적 식별자를 발급하도록 인터페이스 변경 |
| Reduction | 발생 빈도 감소, 완전 제거는 아님 | 모델 출력 검토 훈련·템플릿; 잔여 위험 기록 |
| Restoration | 장애 발생 후 목표 상태를 다시 회복, 예: OC→◇G | 오래된 검증을 폐기하고 다시 검증하여 판정 가능 상태 복구 |
| Mitigation | 발생 시 약화된 목표나 상위 목표를 유지 | 근거 손상 시 보류하고 인간 판정 가능성을 보존; 허위 채택을 허용하는 방식의 완화는 금지 |

OC는 장애의 국소 조건이고 O=◇OC는 어느 시점에 발생하는 장애 명제이다. 복구 목표에는 기한을 넣을 수 있다. 이미 발생한 위반을 복구했다고 과거의 안전 불변식 위반이 사라지지는 않는다. 약화는 이해관계자의 명시적 결정과 새 판정 계약을 요구한다. 장애 해결 링크만으로 실제 위험이 제거된 것으로 집계하지 않는다.

## 4. 공개 KAOS 사례와 평가: 크기, 누락, 비용

### 4.1. 산업 도입 규모와 작성 노력

[관행/관찰] Axel van Lamsweerde, *Goal-Oriented Requirements Engineering: A Roundtrip from Research to Practice*, IEEE RE 2004 기조논문, pp. 4–8, §3 표 1–3. UCL 스핀오프 CEDITI의 약 20건 산업 프로젝트 사례를 보고하며 통신, 철강 생산 관리, 자동차 생산 일정·공장 간 주문 처리, 의료 등의 적용 분야를 열거했다. 아래 7개 익명 프로젝트의 개념 수는 원문의 표 2이다. 출처: https://webperso.info.ucl.ac.be/~avl/files/avl-RE04-Keynote.pdf

| 개념 수(개) | A | B | C | D | E | F | G |
|---|---:|---:|---:|---:|---:|---:|---:|
| Goal | 370 | 56 | 141 | 341 | 640 | 171 | 151 |
| Requirement | 160 | 50 | 164 | 256 | 440 | 311 | 108 |
| Agent | 80 | 24 | 32 | 8 | 315 | 116 | 21 |
| Entity | 240 | 123 | 106 | 102 | 215 | 166 | 127 |
| Association | 90 | 71 | 48 | 13 | 77 | 126 | 5 |
| Operation | NA | 59 | 42 | NA | 86 | 36 | 80 |

원문의 Goal과 Requirement 행을 그대로 구분하였다. Requirement 수가 Goal 수를 초과한 프로젝트도 있다. 이 표의 집계 분류를 재해석하여 말단 목표 비율을 계산하면 안 된다. NA는 원문 표시이며 0이 아니다. 프로젝트별 익명 코드와 산업별 대응, 요구 누락 감소 수, 프로젝트별 구체적 인월은 not found.

같은 논문의 보고에 따르면 중간 규모 프로젝트의 전형적 RE 작업량은 3–8인월(person-month), 1–2명 컨설턴트, 경과 기간 2–5개월, 산출 요구 문서는 전형적으로 100–300쪽이다. 표 3의 활동별 작업량 비중은 인터뷰 16%, 전사·요약·추가 출처 요구 도출 27%, 목표·객체·에이전트·오퍼레이션 모델링 33%, 이해관계자 검증·대안 협상·개정·문서화 9%, 기타 15%이다. 분모는 해당 중간 규모 GORE 프로젝트의 전체 RE 작업량이며 전체 소프트웨어 개발 공수가 아니다. 출처: https://webperso.info.ucl.ac.be/~avl/files/avl-RE04-Keynote.pdf

해석: 방법론 제안자의 산업 경험 보고이며 통제군이 없다. 우리 팀에 3–8인월을 요구하거나 100–300쪽을 목표로 삼을 이유가 아니다. 도메인 난이도·분석가 숙련도 등에 따라 공수가 달라진다는 원문 설명과 함께 읽어야 한다.

### 4.2. 장애 발견 및 조기 검증 사례

| 저자/연도/발표처 | 사례 및 관찰 | 규모·검출 결과·노력 | URL |
|---|---|---|---|
| Dardenne, van Lamsweerde, Fickas, 1993, Science of Computer Programming 20(1–2), 3–50 | 대학 도서관 요구 도출 예제로 메타모델 역방향 탐색과 규칙 설명 | 공개 초록에서 전체 노드 수·검출 건수·공수 not found | https://doi.org/10.1016/0167-6423(93)90021-G |
| van Lamsweerde & Letier, 2000, IEEE TSE 26(10), 978–1005 | London Ambulance Service(LAS) 요구를 재구성하고 말단 목표 장애 도출; 1992년 실패 사건과 사후 비교 | 실제 보고된 문제 유형을 포괄하고 일어나지 않은 추가 문제도 제시했다고 저자 보고. 전체 목표/장애 총수·검출률·인월 not found | https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf |
| Letier & van Lamsweerde, 2002, ICSE, 83–93 | 에이전트 책임 할당 및 실현 가능성 기반 정제 | 두 사례 적용 보고. 전체 노드 수·누락 수·공수 not found(초록 확인) | https://doi.org/10.1145/581339.581353 |
| Ponsard et al., 2004 FMICS/2005 ENTCS 133, 237–254 | 열차 제어 모델을 통해 조기 검증, 모델 검사·SAT, 상태기계 생성, 애니메이션과 테스트 도출 설명 | 열차 지연 목표와 횡단 구간 조건이 불완전할 수 있는 사례를 설명. 단순 장면 생성 수분, 복잡한 전체 트랙 장면 수시간이라는 도구 경험치(애니메이션 장면 설계 시간이지 RE 총공수 아님). 실제 누락 검출 총수 not found | https://webperso.info.ucl.ac.be/~avl/files/avl-faust-fmics04-v2-1.pdf ; https://doi.org/10.1016/j.entcs.2004.08.067 |
| Alrajeh, Kramer, van Lamsweerde, Russo, Uchitel, 2012, ICSE | 모델 검사 반례·긍정 증인·귀납 논리 프로그래밍으로 장애 후보 생성, LAS 예 | §V의 IncidentResolvedByIntervention 예에서는 식 (17)–(22)로 장애 6개를 열거(논문 일부의 수이지 전체 장애 수 아님). 병원 이송 누락, 현장 처치 누락, 자원 사용 누락 등. 수동 분석과 비교하여 추가 세분 장애 및 빠진 도메인 지식 후보 발견. 전체 공수·전체 모델 규모·독립 검출률 not found | https://webperso.info.ucl.ac.be/~avl/files/icse12.pdf |
| Zickert, 2010, AMCIS 2010 Proceedings 177 | 문헌 검토 및 실제 소프트웨어 프로젝트 2건의 KAOS 적용 평가 | 복잡한 작업 특성을 지원하지만 적용 공수가 클 수 있어 투입 노력 대비 지원을 비교해야 한다고 결론. 상세 시간·노드 수·효과 크기 not found(원문 다운로드 실패, 공식 초록 확인) | https://aisel.aisnet.org/amcis2010/177/ |

LAS 사례는 사고 후 이미 알려진 사건을 바탕으로 검토한 사례이므로 사전 예측 정확도의 독립 실험으로 간주하면 안 된다. Alrajeh et al.은 중간 규모 사례에서의 적용과 증명 조건을 제시하지만 도메인 속성 수, 모델 검사 상태 공간, 학습 도구에 의존하며 한 번에 한 목표를 다루는 점을 논의한다. 목표 수에 대한 상한이나 일반적인 시간 성능 보장은 not found. 출처: https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf ; https://webperso.info.ucl.ac.be/~avl/files/icse12.pdf

### 4.3. 목표 모델 구조의 완전성과 복잡성 실측

[관행/관찰] Patrícia Espada, Miguel Goulão, João Araújo, *A Framework to Evaluate Complexity and Completeness of KAOS Goal Models*, CAiSE 2013, §3–4. 저자들은 BARTS(Bay Area Rapid Transit), LAS(London Ambulance Service), ES(Elevator System), Meeting Scheduler, LMS(Library Management System), MSCS(Mine Safety Control System), CPMS(Car Park Management System) 등 7개 기존 사례를 modularKAOS에서 모델링하고 지표를 계산하였다. 출처: https://docentes.fct.unl.pt/mgoul/files/espadagoulaoaraujocaise2013.pdf

| 관찰(§4, 그림 2–3) | 보고된 결과 | 의미 |
|---|---|---|
| 말단 목표와 책임 에이전트 연결 | 약 70% 전반적 수준(저자 서술) | 실제 예제에서도 책임 누락이 있음 |
| 말단 목표와 객체 연결 | 중앙값 10% 미만 | 객체 명세가 초기 목표 모델에서 생략되는 경우 존재 |
| 장애 해결과 연결 | 장애가 존재하는 사례에서 0%–100% | 해결 기록 수준 편차 큼; 장애가 없는 모델은 지표 미정의 |
| 말단 목표와 오퍼레이션 연결 | 각 사례 25% 미만, 중앙값 10% 미만 | 행동 명세가 초기 단계에서 뒤로 미뤄짐 |
| 오퍼레이션과 에이전트 연결 | 7개 중 2개 사례에서 사용 | 이 관계가 모델에 존재하지 않는 경우 많음 |
| 정제 깊이 | 중앙값 약 10, CPMS 13단계 | 표본에서 관찰한 깊이, 권장 기준 아님 |
| 루트 하위 목표 수 | CPMS 200개 초과, 중앙값 50개 미만 | 모델 상세도의 편차 |
| BARTS 그림 1의 국소 예시 | 말단 목표 5개 중 4개에 에이전트 연결 | 완전성 경고의 간단한 예 |

출처(위 표 전체): https://docentes.fct.unl.pt/mgoul/files/espadagoulaoaraujocaise2013.pdf . 원문 그림의 각 시스템별 정밀 숫자는 스크린샷 접근 실패로 막대 높이를 추측하지 않았다. 논문의 공개 텍스트가 직접 제시한 수치만 기록하였다. 전체 장애 수·실제 발견된 요구 누락의 정답 개수·분석 시간은 not found.

이 연구의 중요한 한계: 그래프 내에 존재하는 목표들의 구조를 평가하므로 애초 인터뷰에서 도출하지 않은 목표는 분모에도 없다(§4.4). 문서나 그래프의 높은 구조 점수가 실제 요구 전체의 완전함을 증명하지 않는다. 산업 명세 대표성도 제한된다. 따라서 우리 시스템은 알려진 사실의 독립 분모와 이해관계자 검증을 반드시 결합해야 한다.

#### 논문 표 2의 정확한 구조 지표

아래는 원 논문의 OCL 정의를 비율식으로 옮긴 것이다. 원문은 0~1의 비율을 계산하므로 백분율 표시는 100을 곱한다. 모든 계수는 개수이며 분모가 0이면 미정의(NA)다.

| 원문 약어 | 식 | 분자/분모 정의 |
|---|---|---|
| PLGWA | NLGWA/NLG | 하나 이상의 에이전트가 연결된 말단 목표 수 / 전체 말단 목표 수 |
| PLGWO | NLGWO/NLG | 하나 이상의 객체가 연결된 말단 목표 수 / 전체 말단 목표 수 |
| PLOWS | NLOWS/NLO | 목표 형태의 해결책이 연결된 말단 장애 수 / 전체 말단 장애 수 |
| PLGWOp | NLGWOp/NLG | 하나 이상의 오퍼레이션이 연결된 말단 목표 수 / 전체 말단 목표 수 |
| POpWA | NOpWA/NOp | 에이전트가 연결된 오퍼레이션 수 / 전체 오퍼레이션 수 |

출처: Espada et al., CAiSE 2013, Table 2, https://docentes.fct.unl.pt/mgoul/files/espadagoulaoaraujocaise2013.pdf . PLGWA는 에이전트 존재 여부이지 단일 책임자·권한·실현 가능성의 증명이 아니다. PLOWS 역시 연결의 존재이지 해결의 성공률이 아니다.

### 4.4. 약한 에이전트와 자동 초안 생성에 가까운 증거

[관찰] Keitaro Watanabe, Hiroyuki Nakagawa, Tatsuhiro Tsuchiya, *KAOS Modeling Editor: A tool for semi-automated goal modeling*, ER 2023 Companion, CEUR-WS Vol.3618. 저자들은 자연어 요구 기술로부터 예비 목표 모델을 만들고 사람이 편집하는 도구를 평가하였다. https://ceur-ws.org/Vol-3618/pd_paper_6.pdf

| 요구 사례 | NDCG(원문 보고) | Goals Added | Goals Edited | Relation Edited |
|---|---:|---:|---:|---:|
| Library Management | 0.940 | 1 | 59 | 3 |
| Train Control | 0.710 | 4 | 668 | 13 |
| Meeting Scheduling | 0.529 | 38 | 1554 | 52 |

원문 표 1의 열을 그대로 옮겼다. Goals Edited 등 편집 수치는 본문에서 문자 단위 수치임을 주의시키므로 편집 문자량을 목표 노드 수나 편집 횟수라고 재해석하지 않는다. 평가 텍스트는 477–1080단어, 수동 조정에 걸린 최대 시간이 20–30분 범위라고 보고한다. 자동 모델과 수동 기준 모델의 순위 비교에 NDCG를 사용하였으며 NDCG는 목표의 정제 논리나 전체 요구 발견률을 직접 검증하는 지표가 아니다. 이 논문의 정확한 gain 함수와 cutoff별 원자료는 not found. 사용 코드: https://github.com/OrdinaryHyphen/KAOS-modeling-editor (논문이 제공한 주소, 현재 코드 유지 상태나 라이선스를 별도 감사하지 않음). 출처: https://ceur-ws.org/Vol-3618/pd_paper_6.pdf

해석: 세 사례의 데모이며 현대 LLM 에이전트의 무인 실현 가능성을 검증한 연구가 아니다. 그러나 자동 도출이 실패할 수 있고, 관계 및 빠진 목표의 수동 보정이 필요하다는 증거다. 우리 시스템에서는 약한 에이전트가 목표를 자유 생성하도록만 하기보다 구조화된 슬롯, 패턴, 반례, 검증기 출력에 따라 결손을 채우게 하는 방식을 실험할 가치가 있다. 자동 완성 정확도와 사람 시간의 절감 효과는 우리 데이터에서 측정할 사항이다.

## 5. 실무 적용: 발화에서 목표와 요구사항으로

[확립/관행] GORE에서 WHY 질문은 목표의 상위 이유를, HOW 질문은 달성 경로와 하위 목표를 찾아내는 데 사용한다. 원전 RE 2001은 WHY를 통해 상위 목표를 찾아낸 다음 그 목표에 필요한 빠진 동반 하위 목표를 패턴으로 도출한 예를 제시한다. 원전: https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf ; Respect-IT 튜토리얼: https://www.objectiver.com/fileadmin/download/documents/KaosTutorial.pdf

### 5.1. 제안하는 단계별 파이프라인

| 단계 | 입력 → 출력 | 종료 검사 |
|---|---|---|
| P0 요청 접수 | 발화 원문·시점·발화자 → immutable Request 노드 | 원문/출처 보존, 의도 해석과 원문 분리 |
| P1 의도 해석 | 발화+기존 용어집 → StakeholderObjective 후보·개념 IRI·불확실성 | 모호한 해석을 승인된 요구로 승격하지 않음 |
| P2 상위 목표 정립 | WHY를 반복하여 목적, 범위, 성공 상태 작성 | 목표가 단순 구현 지시가 아닌 의도된 행동인가 |
| P3 목표 정제 | HOW, 반례와 패턴 → AND 묶음과 OR 대안 | 충분성·일관성·최소성, 정제에 쓴 가정이 명시됨 |
| P4 책임 배정 | 관측/통제 인터페이스 → 단일 책임 말단 요구/기대사항 | 목표 달성 주체와 환경 의존성, 모니터링 대상, 통제 권한 확인 |
| P5 장애/충돌 분석 | 목표·가정·시나리오 → 장애/경계 조건·대응 요구 | 후보의 도메인 일관성, 실제 위반 함의, 잔여 위험 기록 |
| P6 오퍼레이션 명세 | 말단 요구 → 상태 전이, pre/post/trigger, 검증 오라클 | 요구를 달성할 수 있는 행동인가, 불필요한 강제는 없는가 |
| P7 설계/개발 | 승인된 또는 명시적 초안 요구 → 설계 조각·작업·코드 및 시험 | 버전 고정된 의미 경로, 증거 갱신 |
| P8 검증/판정 | 증거 스냅숏, 장애, 변경점 → 독립 검토 + 최종 인간 판정 | 승인된 전이 정책·권한·버전·필수 사실 검증 |
| P9 동기화 및 변경 | 실제 커밋/시험/결정 → 그래프 갱신, 영향 노드 재판정 | 실패·중단 작업도 기록, 오래된 증거 자동 만료 |

이 표는 프로젝트 설계안이다. 방법론적 근거: https://doi.org/10.1016/0167-6423(93)90021-G ; https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf ; https://doi.org/10.1145/581339.581353 ; https://webperso.info.ucl.ac.be/~avl/files/FSE02.pdf ; https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf ; https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics

사람이 매 단계 개입해야 한다는 뜻은 아니다. 해석이 불확실할 때는 AI가 대안을 만들고 보류 조건을 기록하며, 최종 판정자에게 확정해야 할 질문과 변경 이유를 모아 보여준다. 명백한 사전 규칙은 자동 확인하고, 새로운 목표 약화·가정 승인·대안 선택에 관한 권한은 명시적으로 정한다.

### 5.2. 정제 패턴: 이정표, 사례 분할, 책임 분할

[확립] 형식 정제 패턴은 검증된 논리 구조를 재사용하는 방식이다(Darimont & van Lamsweerde, FSE 1996, https://doi.org/10.1145/239098.239131). 다음 식은 일반 시간 논리에 맞춰 우리 사례에서 직접 구성한 예로, 원문의 개별 패턴 문장을 그대로 전재한 것은 아니다.

이정표 정제:

$$G=\Box(C\to\Diamond_{\le d}T)$$

$$G_1=\Box(C\to\Diamond_{\le d_1}M),\quad G_2=\Box(M\to\Diamond_{\le d_2}T)$$

$$d_1+d_2\le d$$

M은 중간 이정표, d_1/d_2/d는 동일 단위의 시간 상한. 동일한 요청/버전의 M 및 T임을 정량자·객체 ID로 유지하고, 상태 M의 존재를 다른 요청의 완료와 혼동하지 않으면 G_1과 G_2에서 G를 얻을 수 있다. 예: 요청 등록 → 검증 가능 판정 자료 생성 → 판정 완료. 마지막 단계가 사람의 의사에 의존한다면 기한 내 인간 응답을 소프트웨어 요구로 보장할 수 없다. 응답 없음을 예외 상태로 기록하는 다른 목표와 분리한다.

사례 분할(모든 P의 참/거짓이 판별되는 명제 논리 예):

$$G=\Box(C\to T),\qquad G_1=\Box(C\land P\to T),\qquad G_2=\Box(C\land\neg P\to T)$$

P는 분기 조건. 각 분기를 처리해야 하므로 두 하위 목표는 AND다. P와 ¬P가 OR 대안이라고 하여 하나만 구현하면 안 된다. 데이터 조회 실패로 P의 값을 모른다면 실제 운영 모델에서는 unknown 상태와 처리 규칙을 추가한다.

책임 분할: C를 관측하는 모듈과 T를 통제하는 모듈이 다를 경우 C의 전달, 메시지의 올바름/적시성, 수신 후 전이 책임을 명세한다. 통신이 완벽하다는 가정으로 건너뛰지 않는다. 실현 가능성 기반 정제 근거: https://doi.org/10.1145/581339.581353

### 5.3. 오퍼레이션으로 내리는 정확한 규칙

[확립] Emmanuel Letier & Axel van Lamsweerde, *Deriving Operational Software Specifications from System Goals*, FSE 2002, §3, https://webperso.info.ucl.ac.be/~avl/files/FSE02.pdf

오퍼레이션 op의 발생 술어를 [op], 다음 시점을 X, 모든 자유 변수의 전칭 폐포를 ∀*로 표시한다. DomPre(op)는 해당 오퍼레이션의 도메인 전제, DomPost(op)는 도메인 수준 효과이며, 목표를 만족시키기 위해 추가한 R은 required condition이다. 다음은 Definition 2를 가독성 있게 같은 의미로 옮긴 것이다.

$$R\in ReqPre(op):\quad [\![R]\!]=\forall^*([op]\to R)$$

$$R\in ReqTrig(op):\quad [\![R]\!]=\forall^*((R\land DomPre(op))\to[op])$$

$$R\in ReqPost(op):\quad [\![R]\!]=\forall^*([op]\to X R)$$

ReqPre는 목표 달성을 위한 추가 허용 조건(그 조건만으로 반드시 실행하는 것은 아님), ReqTrig는 해당 조건과 도메인 전제 성립 시 실행 의무, ReqPost는 발생 이후 요구 효과다. 원문의 시간 전이 기호를 X로 표기했다. Definition 3의 올바른 오퍼레이션화 조건은 다음과 같다.

$$[\![R_1]\!],\ldots,[\![R_n]\!]\models G\quad\text{(completeness)}$$
$$[\![R_1]\!],\ldots,[\![R_n]\!]\not\models\bot\quad\text{(consistency)}$$
$$G\models[\![R_1]\!],\ldots,[\![R_n]\!]\quad\text{(minimality)}$$

여기서 R_i는 개별 오퍼레이션에 부여한 요구 조건이다. 정제의 최소성과 달리 위 논문의 오퍼레이션화 최소성은 목표가 요구 조건들을 함의한다는 형식이다. 원문은 책임 에이전트가 관련 상태를 관측·통제하는 전제에서 목표 정제와 달리 오퍼레이션화 정의에 도메인 이론 D를 따로 합치지 않는 점을 설명한다. 이 식을 단순한 코드 함수 존재 여부에 적용하면 안 된다. 단일 목표에서 필요하지 않지만 다른 목표에서 필요한 제약은 그 다른 목표와도 연결한다.

우리 예에서 Adopt라는 전이가 있으면 ReqPre는 검증·승인 조건이며, 사람이 승인 의사를 표시했다는 사실 자체가 무조건 Adopt 실행의 trigger가 되지는 않는다. 정책상 거부/보류도 선택 가능하다. 게이트가 실제 상태 전이를 통제하는 지점에 이를 구현한다.

## 6. 실패 방식과 위험

### 6.1. 부정확한 정제의 반례

[제안, 논리 반례] 상위 목표 G: 모든 채택 변경의 검증 근거가 현재 설계와 코드에 일치한다. 하위 G1: 설계 문서를 작성한다. G2: 테스트를 실행한다. D: 문서와 실행 기록은 각각 존재할 수 있다.

설계가 버전 v2로 바뀌었고 테스트는 v1 코드로 실행되었다고 하자. G1과 G2는 참, G는 거짓이다. 따라서 G1∧G2∧D가 G를 함의하지 않는다. 누락된 하위 조건은 버전 일치 및 현재 테스트 적합성이다. 정제 규칙의 출처: https://webperso.info.ucl.ac.be/~avl/files/avl-faust-fmics04-v2-1.pdf

다른 오류:

| 오류 | 예시 반례/검출 | 교정 |
|---|---|---|
| 단순 활동 분할을 AND 정제로 오인 | 설계·코딩·시험이 모두 끝났지만 요구 대상과 다름 | 결과 상태의 의미론을 명시하고 정제 반례 검사 |
| 불가능한 전제/상충 목표 | 동일 변경을 반드시 채택하고 절대 채택하지 말라는 하위 목표 | 일관성 SAT 검사 |
| 목표의 결론을 가정에 넣음 | D: 모든 그래프가 항상 완전함 | 독립 근거 요구; 제품 책임을 가정으로 숨기지 않음 |
| 불필요한 하위 목표 | 문서 저장을 두 번 같은 의미로 요구 | 하위 목표 하나씩 제거해 최소성 검토 |
| 공허한 참 | 채택 사건이 한 번도 발생하지 않아 모든 채택 안전 규칙이 참 | 실제 정상 채택 시나리오 및 별도의 진행 목표 검증 |
| OR 대안 혼합 | A의 설계와 B의 시험만 통과 | 대안·버전 묶음을 분리 |
| 근거 문서가 풍부하면 충분하다고 판단 | 문장 길이만 증가, 필요한 상태/대상이 누락 | 알려진 사실 및 검증 의무 분모 사용 |
| 근거 없이 자동 증명 | LLM이 논리적 타당하다고 응답했으나 반례 존재 | 기계 증명·제한 검사·사람 검토 구분, 증거와 범위 기록 |

근거: https://webperso.info.ucl.ac.be/~avl/files/avl-faust-fmics04-v2-1.pdf ; https://webperso.info.ucl.ac.be/~avl/files/icse12.pdf ; https://docentes.fct.unl.pt/mgoul/files/espadagoulaoaraujocaise2013.pdf

### 6.2. 도메인 가정의 이상화

[확립] 장애 분석 원전의 착륙 예는 활주로에서 움직이는 항공기라면 바퀴가 돌아간다는 환경 가정을 검토하며 바퀴가 나오지 않음, 잠김, 수막현상 등으로 가정이 실패할 수 있음을 정제한다. 알려진 장애가 완전하려면 추가 도메인 지식이 필요하다. https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf (§3.2)

[제안] 다음 가정은 무조건적인 사실로 승인하지 않는다.

| 흔한 가정 후보 | 실패 예 | 대체 |
|---|---|---|
| 모든 에이전트가 작업 후 자동 동기화 | 작업 중단·커밋 후 크래시 | 커밋/실행 영수증을 독립 확인, 누락 재처리 |
| 같은 이름은 같은 개념 | 동명 함수, 용어 변경, 상충 별칭 | IRI·정규 ID·버전과 용어집 검증 |
| 기록된 테스트가 성공하면 충분함 | 부적절한 테스트나 다른 해시 | 수락 기준, 오라클, 실행 결과 범위 검증 |
| 별도 AI 이름은 독립 검토자 | 동일 실행 주체/자격 증명, 공유 오류 | 권한 주체 검증, 독립 증거, 인간의 최종 판정 |
| 사람은 항상 바로 승인함 | 부재·추가 정보 요구 | 시간 초과 보류 및 가용성 기대사항 |
| 모든 사실이 알려져 있음 | 발화/측정/문서 밖에 존재하는 사실 | known fact 기준선과 unknown 목록 분리, 재도출 |

가정 레코드: ID@version, 문장/논리식, 종류(invariant/hypothesis), 적용 범위, 검증 방법, 증거 링크, 마지막 확인, 상태(verified/assumed/violated/unknown), 위반 시 영향 목표 및 대응. 가정이 깨졌을 때 이전 검증의 무효화를 전파한다.

### 6.3. 목표 갈등과 경계 조건

[확립] van Lamsweerde, Darimont & Letier, *Managing Conflicts in Goal-Driven Requirements Engineering*, IEEE TSE 24(11), 1998, pp. 908–926. https://doi.org/10.1109/32.730542 ; 저자 논문 공개 사본 https://www.panda.sys.t.u-tokyo.ac.jp/kushiro/ReferencePaper/Requirements%20engineering/00730542.pdf

일반 발산(divergence)은 가능한 경계 조건 B가 있을 때 목표 집합이 모순되는 경우다. 원문 §3.3.7 의미를 다음처럼 표기한다.

$$D,B,\bigwedge_{i=1}^nG_i\models\bot$$

$$\forall i:\quad D,B,\bigwedge_{j\ne i}G_j\not\models\bot$$

$$\exists(s,t): (s,t)\models B$$

B는 충돌을 일으키는 경계 조건, s는 가능한 시나리오, t는 시간 위치다. 세 번째 조건은 경계 상황의 실현 가능성을 요구한다. B가 항상 참인 특수한 충돌과 특정 상황에서만 일어나는 발산을 구별한다. 원전은 경계 조건 역추론 및 회피, 복원, 명세 변환 등 대응을 다룬다.

우리 예: G_fast = □(ReadyForReview→◇_{≤d}Adopt), G_safe = □(¬ValidEvidence→¬Adopt). B는 준비 요청이 왔으나 d 동안 검증 근거가 불충분한 경우다. 두 목표의 동시 만족은 B에서 불가능하다. 변경의 목적이 빠른 피드백이라면 G_fast를 □(ReadyForReview→◇_{≤d}(Adopt∨Reject∨Hold))로 재정의하고, Hold에 이유·해결 경로를 붙이는 대안을 협상한다. Adopt가 반드시 요구된 원래 목표가 유지되어야 한다면 이 변경은 정제가 아니라 목표 약화이며 승인해야 한다. d의 실제 수치는 not found/프로젝트 결정 대기.

### 6.4. 지나친 모델링과 경제성

[관찰] Espada et al.은 시스템의 본질적인 복잡성과 모델링 방식으로 인한 부수적 복잡성을 구분하며, 구조적 지표만으로 요구 전체의 완전성을 확인할 수 없다고 지적한다. Zickert의 두 프로젝트 평가 초록도 공수 부담을 보고한다. 장애 분석 원전 §8은 에이전트를 더 세분하면 도출 작업이 늘고, 언제 장애 정제를 그만둘지 결정하기 어렵다는 경험을 기록한다. 출처: https://docentes.fct.unl.pt/mgoul/files/espadagoulaoaraujocaise2013.pdf ; https://aisel.aisnet.org/amcis2010/177/ ; https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf

[제안] 아래 기준으로 모델링을 종료한다. (a) 책임 에이전트·오퍼레이션·검증 오라클이 명확한 말단이면 더 분해하지 않는다. (b) 서로 다른 실패 조건, 책임, 버전 영향, 대안 판정이 없다면 단순 구현 세부를 목표 노드로 만들지 않는다. (c) 치명적인 장애는 예방/해결 및 재검증 의무를 남기고 낮은 위험은 명시적 잔여 위험으로 둔다. (d) 깊이와 분기 수는 탐색 보조 지표이지 최대 3단계, 하위 목표 5개 같은 임의의 통과 기준이 아니다. 우리 팀에서 적절한 정제 깊이, 목표 수 및 투자 대비 이득의 보편적 수치: not found.

## 7. 실제 설계 예: 사람의 최종 채택을 검증 가능한 그래프로 보호

### 7.1. 이해관계자 목적과 정제

[제안] 발화 예시 U-001: "AI들이 작업을 끝내면 설계와 코드와 시험 근거를 확인해서 내가 마지막에 채택 결정하게 해줘. 만든 AI가 승인하면 안 돼."

이 문장은 설계 예시이며 실제 발화를 인용한 것이 아니다.

상위 목표 G-0: **채택된 모든 변경은 검증 가능한 의도, 완전한 최신 근거, 독립 검토, 권한 있는 인간의 동일 증거판에 대한 결정에 근거한다.**

버전이 고정된 증거 스냅숏 b에 관한 술어를 다음과 같이 정의한다.

| 기호 | 의미(모두 b에 상대적) |
|---|---|
| A(b) | b가 채택 전이의 대상이 됨(채택 순간의 이벤트) |
| Q(b) | 채택 범위의 요구가 식별·해석·확인되었고 명시적 수락 기준이 있으며 미해결 해석이 채택을 막지 않음 |
| L(b) | 활성 정제 대안의 모든 필수 말단 요구에 대해 정형 관계와 버전으로 입증된 필요 경로가 있음 |
| V(b) | 설계·코드·테스트 결과 및 필수 사실이 같은 고정 기준과 범위에 맞고 모든 필수 수락 기준을 검증함 |
| F(b) | 승인된 독립 known-fact 기준 집합의 각 필수 사실을 근거와 함께 반영함(승인된 제외는 별도 범위판에 반영) |
| I(b) | 독립 검토자가 제작 주체 집합과 겹치지 않고 유효한 검토 결과를 남김 |
| H(b) | 권한 있는 사람이 동일 b에 대해 명시적으로 adopt라고 결정했으며 해당 정책상 제작자가 아님 |

각 술어는 단지 레코드의 존재가 아니라 검토와 검증 결과가 참이라는 뜻이다. unknown은 참으로 보지 않는다.

$$G_0=\Box\forall b\,[A(b)\to(Q(b)\land L(b)\land V(b)\land F(b)\land I(b)\land H(b))]$$

다음 정제 그래프는 AND 묶음 ref-0을 이용한다. 각 하위 목표는 안전 게이트가 강제할 수 있는 말단 요구(§7.2)와 이를 준비하기 위한 오퍼레이션으로 연결된다. 진행 가능성은 G-7로 분리하고 인간의 실질 결정은 기대사항 E-1에 둔다.

~~~text
U-001 (발화)
  └─ motivates → G-0: 채택 근거의 타당성 보장
       └─ refinement ref-0 (AND)
           ├─ G-1  □(A→Q) 요구 해석·수락 기준 확인
           ├─ G-2  □(A→L) 유효 경로 확인
           │    ├─ ref-2a (OR 대안 A) 동기화 이벤트 + 경로 검사
           │    └─ ref-2b (OR 대안 B) 전수 대조 + 경로 검사
           ├─ G-3  □(A→V) 버전·시험 일치 확인
           ├─ G-4  □(A→F) 필수 사실 반영 확인
           ├─ G-5  □(A→I) 독립 검토 강제
           └─ G-6  □(A→H) 인간의 명시적 결정 강제

G-7: 판정 가능 자료를 만들거나 결손/보류 사유를 기록
   ├─ R-7 (오케스트레이터의 유한 시간 처리)
   └─ E-1 (환경 에이전트: 인간의 실질적 최종 판정; 별도 진행 전제)
O-1: 채택되었으나 해당 버전의 유효 경로 없음
  obstructs → G-2
  resolution → R-2 (채택 전 경로 검사 및 거부)
O-2: 외부 동기화 오류로 판정 자료를 만들 수 없음
  obstructs → 판정 가능 자료 생성 목표
  resolution → R-7 (명시적 보류, 재처리)
~~~

논증: A를 전제로 각 G_i(i=1..6)를 적용하여 여섯 술어를 얻고 논리곱 도입으로 G0을 얻는다. 이 식은 □와 ∀의 범위가 동일하고 b가 같다는 조건에서 정확하다. 일관성은 A와 여섯 술어가 모두 참인 모형(그리고 일반 상태에서는 A가 거짓일 수 있음)으로 추상 수준에서 증명할 수 있다. 최소성은 각 i에 대해 A=true, 해당 술어만 false, 나머지 true인 반례로 추상 명제 수준에서 성립한다(서로 독립으로 취급할 때). 실제 도메인 D가 술어 간 함의를 추가하거나 한 술어의 조합을 불가능하게 만들면 다시 검사해야 한다. 이 논리 예는 실 코드의 정확성 증명이 아니다.

### 7.2. 말단 요구의 실행 가능 명세

다음 R-1~R-6의 책임은 실제 채택 전이 권한이 있는 GateService 하나로 통일한다. 데이터의 생산 책임을 가진 다른 에이전트와 혼동하지 않는다. 예를 들어 검증 결과를 생성하는 Verifier가 채택 권한을 가지는 것은 아니다. 자료 준비 실패는 G-7의 운영 요구로 별도 분리한다.

| ID / 책임 | 요구(채택 시점의 조건) | 관측/통제, 오퍼레이션 | 시험 오라클 |
|---|---|---|---|
| R-1 / GateService | 요청 해석 및 수락 기준 확인이 참인 b만 허용 | 관측: Request, Requirement, 수락 기준 및 상태. 통제: Adopt 거부/허용 | 확인된 요구 없는 b를 넣으면 거부 |
| R-2 / GateService | 활성 말단의 유효 경로 검증이 참인 b만 허용 | 관측: 정제 묶음·경로 검사 증거. 통제: Adopt | 이름만 같은 코드·다른 대안의 경로를 넣으면 거부 |
| R-3 / GateService | 관련 설계, 현재 커밋, 시험 실행, 기준판이 같은 버전/범위일 때만 허용 | 관측: 설계 rev, commit hash, test run, acceptance mapping. 통제: Adopt | 이전 커밋으로 성공한 시험이면 거부 |
| R-4 / GateService | 필수 known-fact 반영 검증이 완료된 b만 허용 | 관측: FactSet 및 대응 문서/예외 증거. 통제: Adopt | 한 필수 사실 누락 시 거부 |
| R-5 / GateService | 검토자와 제작자 집합이 불일치하고 검토가 해당 b에 유효할 때만 허용 | 관측: maker principal 집합, reviewer principal, verdict. 통제: Adopt | 동일 주체의 다른 표시 이름으로 승인 시 거부 |
| R-6 / GateService | 권한 있는 비제작 인간의 동일 b에 대한 adopt 판정이 있을 때만 허용 | 관측: 인증된 결정·스냅숏 digest·역할. 통제: Adopt | 검토 결과만 있거나 인간 판정이 다른 b이면 거부 |
| R-7 / Orchestrator | 접수 후 유한 기한 내 판정 가능 묶음 또는 명시적 hold와 결손 사유 기록 | 관측: 작업 영수증·결손·시간. 통제: 상태 기록·재시도 | 실행 실패/timeout 주입 시 무음 종료 없이 hold |

위 R-1~6는 G-1~6와 같은 안전 명제를 책임 할당으로 말단화한 것이다. 데이터 준비에 필요한 지원 요구도 별도 상위 목표 G-7을 정제하여 배정한다: IntakeAgent는 원문·해석 후보·수락 기준을 저장; SyncAgent는 커밋/결과를 식별하여 동기화; FactVerifier는 각 사실의 근거·대응 조각을 검증; TestRunner는 실제 실행의 결과와 commit hash를 기록; ReviewAgent는 독립 자격으로 결과를 검토하고 서명된 verdict를 발행한다. 이들은 아직 세부 정제 및 가정 검증이 필요한 후보 요구이며 G-7 전체의 충분성이 입증된 것으로 표시하지 않는다.

E-1: 권한 있는 사람이 판정 자료를 읽고 자기 책임으로 최종 채택/거부/보류 결정을 제공한다. 시스템은 서명된 선택을 확인할 수 있지만 실제로 사람이 충분히 이해했음을 직접 보장할 수 없다. 동료 인간이 한 명도 없고 유일한 인간이 제작자까지 된 변경의 경우 이 엄격한 분리 정책에서는 채택을 보류한다. 독립 검토자의 확보 또는 정책 범위 변경은 명시적 결정 대상이다.

### 7.3. 대안 정제

L을 달성하는 두 접근(OR 대안)은 예시이며 각 대안에는 완전한 경로 증명이 필요하다.

| 대안 | AND 하위 목표 후보 | 필요한 가정/검토 |
|---|---|---|
| A: 이벤트 기반 증거 | 동기화 이벤트와 영수증 수집; 누락·중복·순서 역전 복구; 필요한 모든 관계의 출처·대안·버전 검증; 현재 스냅숏으로 경로 검사 | 이벤트의 완전성/복구성, 실제 변경과의 독립 대조, 신뢰 가능한 ID |
| B: 판정 전 전수 재대조 | 실제 저장소/실행 기록 조회; 기준판과 차이 대조; 모든 활성 말단 요구와 대응 조각의 경로 재계산; 출처·버전 검증 | 외부 서비스의 접근 권한·조회 범위 완전성, 재계산 비용 |

각 방식으로 생성된 VerifiedPathSnapshot은 동일한 계약을 만족해야 한다. A가 더 저렴하거나 B가 더 정확하다는 실측은 not found. 선택 결정 DEC-002에는 비교 기준(결손률, 갱신 지연, 검사 비용), 선택/기각 이유, 전제·증거와 판정자를 남긴다. A/B가 둘 다 동일 스냅숏을 검사하는 혼합 방식을 별도 대안으로 모델링할 수 있다.

### 7.4. 장애 증명과 정상·실패 시험

O-1 = ◇∃b(A(b)∧¬L(b)). 정의상 G-2=□∀b(A(b)→L(b))의 부정이므로 O-1은 G-2를 위반한다. 채택 게이트가 고장나거나 우회 가능한 초기 도메인이라면 O-1이 가능한지 증명/재현한다. 올바른 게이트를 구현한 뒤에는 O-1이 일관되지 않도록 만들어 예방을 검증한다. 이때 게이트 동작을 사실 가정 D에 처음부터 포함시켜 장애를 지우면 안 된다.

| 시험 ID | 조건 | 기대 |
|---|---|---|
| T-01 정상 | 여섯 조건 모두 참, 인증된 요청으로 채택 | Adopt 가능(정책상 다른 조건이 있으면 별도 확인) |
| T-02 요구 해석 누락 | Q=false, 나머지 true | 거부 |
| T-03 관계 단절 | L=false | 거부, 결손 위치 표시 |
| T-04 오래된 증거 | V=false(다른 commit의 시험 성공) | 거부, 재검증 필요 |
| T-05 사실 누락 | F=false | 거부, 해당 Fact ID 표시 |
| T-06 자기 승인 | I=false 또는 H=false | 거부 |
| T-07 판정 없음 | H=false | hold; AI 단독 adopt 금지 |
| T-08 조회 실패 | L/V/F 중 하나 이상 unknown | adopt 금지, 결손 사유 기록 |
| T-09 TOCTOU | 확인 후 대상 버전 변경 | 이전 판정 폐기/새 스냅숏 검증 |
| T-10 대안 혼합 | 대안 A의 요구와 B의 시험 조각으로만 경로 형성 | 거부 |
| T-11 정상 외부 장애 | 타임아웃 후 재시도 또는 명시 hold | G-7 요구대로 상태와 이유 저장 |
| T-12 공허한 검증 | 가능한 행동 중 채택 자체가 불가능 | 안전식은 만족할 수 있으나 정상 진행 시험 실패 |

TOCTOU는 검사 시점과 사용/채택 시점 사이 상태가 변하는 문제를 나타내는 약어다. 위 시험은 모두 제안이며 실행 실적이나 검출 성능이 아니다.

### 7.5. 오퍼레이션 명세 예

~~~yaml
operation: Adopt
responsible: GateService
input:
  - snapshotId
  - immutableSnapshotDigest
  - humanVerdictId
domainPre: snapshot exists and transition is defined
requiredPre:
  - Q(b) and L(b) and V(b) and F(b) and I(b) and H(b)
  - evidenceDigest equals snapshotDigest
requiredTrigger: none for mere readiness
requiredPost:
  - adoption record refers to b and verdict
  - approved state for exactly b
  - append evidence/provenance of transition
onRejected:
  - preserve state; record reasons
  - do not convert unknown to verified
~~~

위의 전제 중 소프트웨어가 강제해야 하는 항목은 requiredPre로 유지한다. 검증과 채택 기록이 원자적이거나 고정 스냅숏을 대상으로 이뤄지도록 구현한다. 오퍼레이션화에 대한 검토 의무는 §2.2와 §5.3의 논리에 근거하되 테스트와 설계 검토를 결합한다. 출처: https://webperso.info.ucl.ac.be/~avl/files/FSE02.pdf

## 8. 목표 정제 그래프를 기존 지식 그래프에 넣기

### 8.1. 의미 관계와 저장 경계

[확립] RDF 1.1은 기본 그래프와 이름 있는 그래프의 집합으로 데이터셋을 구성한다. SPARQL 1.1은 property path 및 GRAPH를 정의한다. SHACL은 RDF 데이터 그래프의 구조를 별도 shapes graph로 검증하며 PROV-O는 엔티티, 활동, 에이전트 간 출처 관계를 표현한다. 이것들은 KAOS 자체의 요구 의미론과 별개의 구현 표준이다. W3C Recommendations: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/2017/REC-shacl-20170720/ ; https://www.w3.org/TR/prov-o/

[제안] 기존 TBox(클래스), RBox(관계·의미 제약), ABox(개별 인스턴스)와 목적별 named graph를 존중한다. 실제 기존 접두사와 ID 규칙은 이번 연구에서 확인하지 않았으므로 아래는 매핑 초안이다.

| 노드 | 핵심 관계(방향) | 검토 의무 |
|---|---|---|
| Request | motivates → Goal | 발화의 출처 및 해석 버전 |
| Refinement | parent → Goal, child → Goal, reliesOn → DomainProperty | 하나의 정제 묶음; 부모당 여러 묶음은 OR 대안; 묶음 안의 자식은 AND |
| Requirement / Expectation | responsibility → Agent, operationalizedBy → Operation | 단일 책임, 시스템/환경 구분, 능력 |
| DomainProperty | evidence → Evidence, dependsOn → DomainProperty | 독립 진위, 적용 범위 |
| Obstacle | obstructs → Goal, resolution → Goal/Refinement | 위반 가능성 및 해결 검증 |
| Decision | selects → Refinement, considers → Refinement, rationale → Evidence | 대안 선택·기각 근거, 권한 |
| DesignPiece | realizes → Requirement | 요구 버전 및 설계 버전 |
| CodeRevision | implements → DesignPiece | 실제 파일/함수/리비전과 출처 |
| TestCase | verifies → Requirement | 수락 기준 및 오라클 |
| TestRun | executes → TestCase, testedRevision → CodeRevision | 실제 실행의 결과, 시간, hash |
| Review / Adoption | reviews → Snapshot, decidesOn → Snapshot, verdictBy → Agent | 제작자/검토자/판정자 및 동일 digest |
| ProofObligation | checks → Refinement/Goal/Operation, evidence → Evidence | 검증 종류, 결과와 검증 범위 |

목표·설계·실행·판정 그래프를 구분해 두되 판정 시에는 명시된 버전과 그래프 집합만을 읽는다. 다른 그래프의 동명이인이나 옛 관계를 임의 union하여 충족 판정을 내리지 않는다. named graph 자체는 신뢰나 접근 제어를 부여하지 않으므로 승인된 그래프 집합·쓰기 권한·검증 정책을 별도로 관리한다. 이 표의 관계 이름은 표준 KAOS RDF 온톨로지라고 주장하지 않는다.

### 8.2. TriG 조각

아래는 개념을 보여주는 완전한 구문 조각이지 전체 운영 스키마나 실측 결과가 아니다. 정제 증명은 별도 검증 결과로 남긴다. 예제는 R-2(경로) 하나의 설계·시험 이력을 보여주는 부분 그래프이므로 G-0 채택의 충분한 증거가 아니다.

~~~trig
@prefix : <urn:example:r019:> .
@prefix k: <urn:example:kaos:> .
@prefix prov: <http://www.w3.org/ns/prov#> .

:goals {
  :U001 a k:Request ; k:motivates :G0v1 .
  :G0v1 a k:Goal ; k:version "1" .
  :ref0 a k:Refinement ;
    k:parent :G0v1 ;
    k:child :R1v1, :R2v1, :R3v1, :R4v1, :R5v1, :R6v1 ;
    k:mode k:AND ; k:reliesOn :D1v1 ;
    k:hasObligation :PO1, :PO2, :PO3 .
  :R1v1 a k:Requirement ; k:responsibility :Gate .
  :R2v1 a k:Requirement ; k:responsibility :Gate ;
    k:operationalizedBy :Adopt ;
    k:acceptanceCriterion :AC2 .
  :R3v1 a k:Requirement ; k:responsibility :Gate .
  :R4v1 a k:Requirement ; k:responsibility :Gate .
  :R5v1 a k:Requirement ; k:responsibility :Gate .
  :R6v1 a k:Requirement ; k:responsibility :Gate .
  :Gate a k:SystemAgent .
  :Human a k:EnvironmentAgent .
  :E1 a k:Expectation ; k:responsibility :Human .
  :D1v1 a k:DomainHypothesis ; k:status k:Pending .
  :O1 a k:Obstacle ; k:obstructs :R2v1 ;
    k:resolution :R2v1 .
  :PO1 a k:ProofObligation ; k:kind k:Sufficiency ;
    k:checks :ref0 ; k:status k:Pending .
  :PO2 a k:ProofObligation ; k:kind k:Consistency ;
    k:checks :ref0 ; k:status k:Pending .
  :PO3 a k:ProofObligation ; k:kind k:Minimality ;
    k:checks :ref0 ; k:status k:Pending .
}
:designV3 {
  :DP2v3 a k:DesignPiece ; k:realizes :R2v1 .
  :AC2 a k:AcceptanceCriterion .
}
:executionExample {
  :C7 a k:CodeRevision ; k:implements :DP2v3 ;
    prov:wasAttributedTo :Maker .
  :TC2v1 a k:TestCase ; k:verifies :R2v1 ;
    k:checksCriterion :AC2 .
  :TR2 a k:TestRun ; k:executes :TC2v1 ;
    k:testedRevision :C7 ; k:result k:Pass .
}
~~~

D1은 예시의 미확인 도메인 가정 placeholder이며 실제 정제의 D가 될 자격은 별도로 증명해야 한다. O1의 resolution 링크는 예방 요구가 해당 장애를 다루도록 정한 기록일 뿐 통과 판정이 아니다. 예시 Pass는 가상 데이터이다. 실행 모델에서 실제 변경을 기록하는 엔티티와 활동을 구분하고, 생성자 집합은 커밋 작성자 하나로 축소하지 않는다.

### 8.3. 경로 검사와 구조 검사

[제안] 질문 'R-2는 왜 존재하는가?'는 요구에서 상위 정제의 부모를 따라 요청으로 올라간다. 'R-2가 구현·검증되었는가?'는 역방향 realizes/implements 경로와 해당 테스트를 찾고 버전 및 상태를 검사한다. 예시 SPARQL은 승인된 스냅숏의 데이터 그래프가 별도로 :snapshotB에 구성되어 있다는 가정하에 누락 경로 후보를 찾는다. 모든 경로를 임의 데이터셋 union에서 찾지 않는다.

~~~sparql
PREFIX : <urn:example:r019:>
PREFIX k: <urn:example:kaos:>
SELECT DISTINCT ?r WHERE {
  GRAPH :snapshotB {
    :B k:activeLeafRequirement ?r .
    FILTER NOT EXISTS {
      ?d k:realizes ?r .
      ?c k:implements ?d .
      ?r k:acceptanceCriterion ?ac .
      ?tc k:verifies ?r ; k:checksCriterion ?ac .
      ?run k:executes ?tc ; k:testedRevision ?c ;
           k:result k:Pass .
    }
  }
}
~~~

이 질의는 요구별 하나 이상의 대응 경로 존재만 확인하는 예다. 여러 수락 기준이 있는 경우 (r, ac)별로 전부 검사하고, 활성 대상 코드·리비전 및 영향 범위와 각 run의 연결을 별도 확인해야 한다. 시험 결과의 진위, 요구 만족도, 증거 완전성을 이것만으로 증명할 수 없다. activeLeafRequirement의 생성 자체도 선택한 정제와 대상 범위에 대해 검증해야 한다. SPARQL property path로 상위 목표를 탐색하는 식의 예는 아래와 같다.

~~~sparql
PREFIX k: <urn:example:kaos:>
PREFIX : <urn:example:r019:>
SELECT DISTINCT ?g WHERE {
  GRAPH :snapshotB {
    :R2v1 (^k:child/k:parent)+ ?g .
  }
}
~~~

선택하지 않은 대안까지 탐색하지 않도록 :snapshotB의 구성에 활성 정제만 포함한다. 전체 설계 이력 조회는 별도 그래프를 사용하고 채택 검증과 구분한다.

SHACL 구조 검사 예:

~~~turtle
@prefix k: <urn:example:kaos:> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
k:RequirementShape a sh:NodeShape ;
  sh:targetClass k:Requirement ;
  sh:property [
    sh:path k:responsibility ;
    sh:minCount 1 ; sh:maxCount 1 ;
    sh:class k:SystemAgent
  ] .
~~~

이는 지정 데이터 그래프에서 책임 링크 개수와 클래스만 확인한다. 모니터링 가능성, 의무 논리의 충분성, 다른 이름으로 위장한 같은 제작자, 신뢰성은 별도의 검증이다. SHACL 결과의 conformance와 KAOS 목표의 논리적 만족을 동의어로 쓰지 않는다. 출처: https://www.w3.org/TR/2017/REC-shacl-20170720/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/prov-o/

### 8.4. 정제 검증 의무 레코드(ProofObligation)

| ID | 검사 | 증거 요구 | 실패 처리 |
|---|---|---|---|
| PO-1 | D ∧ children ⇒ parent | UNSAT 증명/검사 결과 또는 근거 있는 검토, 반례 | missing child/invalid refinement |
| PO-2 | D ∧ children 일관 | 만족 모형, 정상 시나리오 | domain conflict |
| PO-3 | 각 하위 목표 제거 반례 | 각 i의 SAT 모형 또는 중복 판정 | 최소성 재검토 |
| PO-4 | 도메인 전제의 독립적 진위 | 출처/측정/범위/위반 시 행동 | assumption unknown/violated |
| PO-5 | 책임의 실현 가능성 | 관측/통제 인터페이스·권한·실행 계약 | 재정제, 재할당 |
| PO-6 | 장애의 위반 함의와 가능성 | 위반 반례, 가능한 시나리오 | 후보 기각/수정 |
| PO-7 | 장애 해결의 유효성 | 새 목표·예방/복구 시험·잔여 위험 | open obstacle |
| PO-8 | 오퍼레이션화 타당성 | pre/post/trigger와 목표 관계, 상태 전이 검증 | 구현/목표 수정 |
| PO-9 | 판정 근거 및 경로의 최신성 | 스냅숏 digest, 실행 ID, 검토자 | stale/hold |

상태는 pending, counterexample, proved, bounded-checked, reviewed, waived 등으로 구별한다. reviewed는 논리 증명과 동등하지 않다. waived는 정책상 허용된 위험/의무 제외의 명시적 결정이며 proved가 아니다. 검증기는 시간 범위·입력 모델 버전·도구 버전·검토 주체를 기록하고 같은 데이터에 대한 판정 재현성을 확보한다. 원전 근거: https://webperso.info.ucl.ac.be/~avl/files/avl-faust-fmics04-v2-1.pdf ; https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf ; https://webperso.info.ucl.ac.be/~avl/files/FSE02.pdf ; https://doi.org/10.1145/581339.581353

## 9. 약한 에이전트를 위한 입력 형식과 완전성 판정

### 9.1. 템플릿 제안

다음은 KAOS 원전 정의에 따른 프로젝트용 레코드이지 표준 파일 형식이 아니다. 근거: https://www.objectiver.com/fileadmin/download/documents/KaosTutorial.pdf ; https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf ; https://webperso.info.ucl.ac.be/~avl/files/FSE02.pdf

~~~yaml
goal:
  id: G-identifier@revision
  sourceRequestIds: []
  intent: intended state/behavior
  mode: Achieve | Maintain | Avoid | Cease
  scope: typed object IDs and version
  trigger: condition
  target: condition
  deadline: explicit value and unit or not-applicable
  formalAssertion: null if not formalized
  terminologyIds: []
  refinementGroupIds: []
  status: proposed
refinement:
  id: RF-id@revision
  parentGoal: G-id@revision
  andChildren: []
  domainPropertyIds: []
  alternativeOf: G-id@revision
  proofObligationIds: []
  selectionDecisionId: null
leaf:
  id: R-id@revision
  kind: requirement | expectation
  accountableAgent: typed single ID
  monitorVariables: []
  controlVariables: []
  operationIds: []
  acceptanceCriterionIds: []
  obstacleIds: []
  designPieceIds: []
  evidenceIds: []
  unknowns: []
~~~

ID@revision은 불변의 버전 식별자, mode는 시간 의미, scope는 대상 및 적용 범위, trigger와 target은 발생 조건 및 달성 상태, acceptance criterion은 독립 시험·검토로 판정할 기준이다. 슬롯에 해당 정보가 없으면 none/not-applicable/unknown을 구별하고 근거 없는 값을 채워서는 안 된다.

약한 에이전트에 대한 프로토콜(제안): (1) 검증기가 오류와 결손의 ID·관계·버전을 반환한다. (2) 에이전트는 승인된 용어집과 원문, 이미 확인한 증거만 읽는다. (3) 새로운 하위 목표·전제·관계 후보를 출력하되 승인 상태를 임의로 바꾸지 않는다. (4) 같은 입력 스냅숏에 대해 검증을 다시 수행한다. (5) 반복 수정해도 해결 못하면 명시적으로 hold한다. 추론 난이도가 큰 경우에는 상위 모델이나 사람에게 근거와 반례를 전달한다. 이 프로토콜의 자동화 성공률은 not found이며 도입 후 측정한다. 유사 자동 초안 도구의 제한 근거: https://ceur-ws.org/Vol-3618/pd_paper_6.pdf

### 9.2. 우리 시스템에서 사용할 완전성 지표

[제안] 논문의 구조 지표를 그대로 참고하되, 우리 요구에 특화된 분모는 문서 작성자가 아니라 기준판에서 독립적으로 정한다. R은 특정 스냅숏 및 선택 대안의 필수 말단 요구 집합, K는 범위가 승인되어 동결된 필수 known-fact 집합, P는 필수 검증 의무 집합, O는 알려진 말단 장애 집합이다. 각 지표는 분모가 0이면 NA이며 100%로 대체하지 않는다. |S|는 집합 S의 원소 개수다.

$$C_{\mathrm{owner}}=\frac{|\{r\in R:\text{exactly one eligible accountable agent}\}|}{|R|}$$

$$C_{\mathrm{path}}=\frac{|\{r\in R:\text{all required typed, version-valid trace links exist}\}|}{|R|}$$

$$C_{\mathrm{fact}}=\frac{|\{f\in K:\text{evidenced, correctly reflected}\}|}{|K|}$$

$$C_{\mathrm{proof}}=\frac{|\{p\in P:\text{required verification kind satisfied on snapshot}\}|}{|P|}$$

$$C_{\mathrm{obstacle}}=\frac{|\{o\in O:\text{resolution verified}\}|}{|O|}$$

$$C_{\mathrm{test}}=\frac{|\{r\in R:\text{all required acceptance criteria pass on current snapshot}\}|}{|R|}$$

| 지표 | 주의 |
|---|---|
| C_owner | 후보 책임자 여러 명이면 통과하지 않는다. 환경 기대사항은 별도 집계 |
| C_path | 연결 문자열이나 경로 존재만으로 통과하지 않고 활성 대안, 버전, 출처, 관계 타입 검사 |
| C_fact | 단순 언급이 아니라 올바른 의미 반영, 중복 문장 추가는 분자 증가 없음 |
| C_proof | required verification kind를 계약으로 명시. bounded-checked를 full proof로 세지 않음 |
| C_obstacle | 단순 대응 링크나 위험 수용을 검증된 해결로 세지 않음. 별도의 accepted residual risk 지표를 사용 가능 |
| C_test | 존재하는 테스트 수나 전체 실행 수 대신 말단 요구별 모든 수락 기준의 현 버전 통과 여부 |

이 지표의 원리는 Espada et al.의 구조적 완전성 지표(https://docentes.fct.unl.pt/mgoul/files/espadagoulaoaraujocaise2013.pdf)와 KAOS 정제/장애 논문에서 착안했지만 위 수식 자체는 우리 시스템 제안이다.

예제: 필수 사실 K={f1,f2,f3,f4}, 증거로 확인된 반영이 {f1,f2,f4}이면 C_fact=3/4=75%이다(가상 산술 예). 문서가 두 배 길어져도 f3이 빠져 있으면 75%다. K 밖에 아직 알려지지 않은 사실은 분모에 들어가지 않으므로 이 수치가 100%라도 전체 요구가 완전하다는 뜻은 아니다. 범위에서 제외하는 사실은 이해관계자의 근거 있는 결정과 기준판 변경을 거치며, 기존 분모를 소급 수정하여 점수를 높이지 않는다.

### 9.3. 판정 게이트와 변경 영향

[제안] 개별 핵심 조건이 거짓 또는 unknown이면 채택하지 않는다. 총점으로 보상하지 않는다.

$$Allow(b)=Q(b)\land L(b)\land V(b)\land F(b)\land I(b)\land H(b)$$

$$EligibleReviewer(b,a)\iff AuthorizedReviewer(a)\land a\notin Makers(b)$$

Makers(b)는 해당 변경 범위의 실제 제작 주체(principal)의 집합이다. 표시 이름이나 LLM 종류가 다른 것만으로 독립성을 보장하지 않는다. 별도 ReviewAgent는 독립적인 권한 및 검토 기준을 가지고 있으나 동일 모델 오류까지 통계적으로 독립이라는 주장은 not found. 승인 게이트와 제작자가 같은 쓰기 권한으로 채택 기록을 조작할 수 있다면 논리 설계의 전제가 깨진다.

변경은 Request, Goal, Refinement, DomainProperty, Requirement, DesignPiece, CodeRevision, TestCase의 버전 변경을 모두 포함한다. 변경된 노드에서 의미가 있는 역/정방향 관계를 따라 영향 후보 집합을 만든 후, 종전 proof/review/test의 stale 여부를 판단한다. 영향을 받는 노드라고 해서 모두 변경해야 한다는 뜻은 아니며 재검증 또는 영향 없음 근거를 기록한다. 원리 근거: https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics ; https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf ; 구현 근거: https://www.w3.org/TR/sparql11-query/

## 10. 도입 실험, 비용 판정, 근거의 한계

[제안] 첫 단계에서는 채택 게이트 한 영역과 이미 끝난 변경 이력을 표본으로 잡아 기준판을 동결한다. 기존 방법과 KAOS-lite(이 보고서의 선택적 적용, 동명의 다른 방법과 동일하다고 주장하지 않음)를 비교한다. 요청 난이도와 유형을 층화하고, 같은 요청 및 독립적인 정답 사실 집합/수락 기준을 사용한다. 에이전트 설정과 실행 예산을 고정·기록하고, 가능하면 평가자는 방법 라벨을 모르게 한다. 동일 요청을 두 방법으로 처리할 때 순서·학습 누출을 통제한다.

$$Recall_{\mathrm{known}}=\frac{TP}{TP+FN},\qquad Precision_{\mathrm{asserted}}=\frac{TP}{TP+FP}$$

TP: 기준판에 있고 정확히 명세된 요구 또는 사실 수, FN: 기준판에 있으나 누락/오류로 대응하지 못한 수, FP: 기준판에 없고 독립 평가자가 부당하거나 잘못 도출된 것으로 판정한 수. 새로운 정당한 요구 후보는 FP로 강제하지 않고 별도 adjudication 집합에 보낸다. 분모가 0이면 NA. 요구와 사실의 점수를 혼합하지 않고 각각 산출한다.

$$T_{\mathrm{human}}=\sum_j t_j,\quad T_{\mathrm{machine}}=\sum_j m_j,\quad
\Delta T_i=T_{i,KAOS}-T_{i,baseline}$$

t_j는 실제 사람의 능동 작업 시간(분), m_j는 기계 실행 시간(분), i는 같은 요청의 비교 짝이다. 경과시간과 기계 총시간은 병렬 실행이 있으면 다를 수 있으므로 별도로 기록한다. 추가 결과로 잘못 채택된 건수/평가한 채택 대상 건수, 필수 경로 누락률, stale 근거 발견률, 장애 주입 검출률, 보류/거부 비율, 재작업 시간을 측정한다. 장애 주입 검출률의 분모는 사전에 정의하고 실제 주입에 성공한 장애 수, 분자는 그 중 규칙대로 검출된 수다. 잘못된 채택을 0건 관찰하더라도 오류 확률 0을 보장하지 않는다.

우선순위: 먼저 의미 경로·버전·책임·채택 게이트를 구현하여 확정적 결손을 찾는다. 이어 장애 분석과 정제 패턴을 추가하고, 위험한 요구에만 논리 검사기를 연결한다. 최종적으로 실제 누락 감소 및 비용이 충분한 경우 더 넓은 영역으로 확장한다.

이 실험 제안은 KAOS의 비용/완전성 평가 한계를 해결하려는 프로젝트 설계이며 효과 수치와 최적 표본 수는 not found. 기존 참고: https://aisel.aisnet.org/amcis2010/177/ ; https://docentes.fct.unl.pt/mgoul/files/espadagoulaoaraujocaise2013.pdf ; https://ceur-ws.org/Vol-3618/pd_paper_6.pdf

### 근거의 한계 및 미확인 항목

| 항목 | 결과 |
|---|---|
| KAOS 목표 정제·오퍼레이션화·장애의 형식 정의 | 원 논문 확인. 정의 자체는 확립, 적용 결과는 별도 |
| 실제 프로젝트 규모 및 공수 | CEDITI 익명 사례 및 전체 작업량 분포 확인. 프로젝트별 상세는 not found |
| 동일 규모 팀에서 KAOS vs 기존 방식의 정량적인 독립 대조 실험 | not found |
| KAOS를 LLM 다중 에이전트 개발 지식 그래프에 적용한 검증된 생산성 수치 | not found |
| LAS 전체 목표/장애 총수, 감지율, 사전 검출 성능 | not found |
| Zickert 평가의 개별 시간 및 모델 크기 | not found(공식 초록만 열람) |
| 1996 정제 패턴 논문, 2002 책임 할당 논문의 공개 전문 | 기관 서지/초록 확인, 전체 전문 not found |
| 공개 사례의 모든 그림·표 이미지 원본 | 일부 PDF 화면 열기 실패; 읽을 수 있는 본문 추출과 성공한 원전 화면을 사용. 판독 불가한 수치 추측 안 함 |
| 보편적 최적 목표 수, 깊이, 문서 길이, 인월, 장애 분석 종료 점수 | not found |
| 현재 프로젝트의 실제 스키마, 버전 체계, 독립 권한 구조, 동시성 제어 | 본 조사에서 감사하지 않음 |
| 예제 코드 및 SHACL/SPARQL의 실제 저장소 실행 결과 | 미실행; 예시와 검토 의무를 제시했을 뿐 구현·채택하지 않음 |

문헌 검색은 지정 씨앗의 논문 목록, KAOS 원 논문, 관련 평가 및 공식 표준을 대상으로 한 서술적 연구다. 체계적 문헌고찰의 포괄성이나 사전등록 검색 프로토콜을 주장하지 않는다. 목표·정제 명세는 기술적으로 강한 근거가 있으나 산업 사례 대부분은 사례 연구/관찰이고, 완전 자동 도출 및 인과적 효과 주장은 제한적이다.

## 11. 우리 사례에 대한 최종 권고와 출처 대응표

| 권고 | 바꾸어야 할 것 | 근거 URL |
|---|---|---|
| R019-01 목표와 요청 분리 | 발화 원문 → 목표 후보 → 수락 기준이 있는 요구. WHY 경로를 보존 | https://doi.org/10.1016/0167-6423(93)90021-G ; https://webperso.info.ucl.ac.be/~avl/files/RE01.pdf |
| R019-02 정제 묶음 노드 도입 | AND 자식 묶음·OR 대안·도메인 전제 및 선택 결정 모델링 | https://webperso.info.ucl.ac.be/~avl/files/avl-faust-fmics04-v2-1.pdf ; https://doi.org/10.1145/239098.239131 |
| R019-03 충분성·일관성·최소성 검사 | 정제별 ProofObligation·반례·증명 범위; 단순 문자열 매칭 폐지 | https://webperso.info.ucl.ac.be/~avl/files/avl-faust-fmics04-v2-1.pdf |
| R019-04 단일 책임과 관측·통제 능력 | 말단의 소프트웨어 책임/환경 기대를 분리하고 실현 가능성 검사 | https://doi.org/10.1145/581339.581353 ; https://www.objectiver.com/fileadmin/download/documents/KaosTutorial.pdf |
| R019-05 실행 조건 명세 | 목표와 오퍼레이션의 pre/post/trigger 및 시험을 연결 | https://webperso.info.ucl.ac.be/~avl/files/FSE02.pdf |
| R019-06 장애·가정 분석 | 목표 부정에서 가능한 장애 도출, 가정의 독립 검증, 해결 증거 | https://webperso.info.ucl.ac.be/~avl/files/TSE-Obstacles.pdf ; https://webperso.info.ucl.ac.be/~avl/files/icse12.pdf |
| R019-07 목표 충돌 경계 명시 | 빠른 채택 vs 검증 필수, 비용·가용성 갈등을 분리하여 협상 | https://doi.org/10.1109/32.730542 |
| R019-08 그래프 의미 경로와 출처/버전 | 명명 그래프 범위 고정, typed path, 증거 스냅숏, SHACL·PROV-O | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/2017/REC-shacl-20170720/ ; https://www.w3.org/TR/prov-o/ ; https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics |
| R019-09 제작/검토/최종 판정 분리 | GateService가 권한과 같은 스냅숏의 독립 검토 및 인간 판정을 검사. 구체 정책은 우리 제안 | https://doi.org/10.1145/581339.581353 ; https://webperso.info.ucl.ac.be/~avl/files/FSE02.pdf |
| R019-10 문서 길이 아닌 알려진 사실 및 의무 | 독립 기준판 분모, 구조적 지표와 의미 검증의 분리, unknown 보류 | https://docentes.fct.unl.pt/mgoul/files/espadagoulaoaraujocaise2013.pdf ; https://webperso.info.ucl.ac.be/~avl/files/icse12.pdf |
| R019-11 약한 AI의 보정 작업 | 패턴·슬롯·결손 검사 결과를 입력으로 주고 근거 없는 자동 완성 금지 | https://doi.org/10.1145/239098.239131 ; https://ceur-ws.org/Vol-3618/pd_paper_6.pdf |
| R019-12 선택적 형식화와 실험 | 중요 채택 규칙부터 적용. 전체 모델링 공수·누락·잘못 채택된 건수의 비교로 확대 여부 결정 | https://webperso.info.ucl.ac.be/~avl/files/avl-RE04-Keynote.pdf ; https://webperso.info.ucl.ac.be/~avl/files/avl-faust-fmics04-v2-1.pdf ; https://aisel.aisnet.org/amcis2010/177/ ; https://docentes.fct.unl.pt/mgoul/files/espadagoulaoaraujocaise2013.pdf |
