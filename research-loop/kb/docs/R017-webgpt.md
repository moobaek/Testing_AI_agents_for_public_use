---
id: R017-webgpt
question_id: R017
domain: requirements-engineering
source: webgpt
title: 비기능 요구사항 분류와 품질 모델
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #17 — 기능·품질·설계 제약을 구분하고 품질 모델 버전에 맞춰 누락된 요구사항 유형을 점검한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R017 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R017 연구보고서 — 기능 요구사항, 품질 요구사항, 설계 제약 및 횡단 관심사의 구분

조사 기준일: 2026-11-29. 대상: 소수 인원·다수 AI 에이전트·최종 인간 판정 방식의 개발 관리 지식 그래프. 목표: 대화에서 발생한 품질 관심사를 검증 가능한 요구사항으로 전환하고, 설계·코드·시험·채택 판정까지 추적하는 분류 체계.

## 0. 결론과 조사 범위

**권고: 기능/비기능 이진 라벨을 핵심 온톨로지의 배타적 최상위 분류로 채택하지 않는다.** 대신 (1) 요구사항 종류, (2) 품질 특성, (3) 적용 대상 및 범위, (4) 표현과 만족 기준, (5) 근거 및 판정 상태를 독립된 축으로 저장한다. 제품 품질 특성은 ISO/IEC 25010:2023, 사용 품질은 ISO/IEC 25019:2023을 기본으로 하며 2011판 및 PROMISE 라벨은 별도의 버전 체계로 보존한다. 기능 적합성도 ISO 제품 품질 모델에 속한다는 점이 중요하다. 품질 특성은 요구사항 종류와 동의어가 아니다. 이 권고는 ISO 표준의 품질 모델, Glinz의 관심사 기반 분류, 실제 산업 요구사항 연구에 근거한 우리 시스템용 설계 제안이다.
근거: https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/78177.html ; https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/RE07_Glinz.pdf ; https://arxiv.org/abs/1611.08868

### 0.1 근거의 강도와 가정

- **[표준]** 특정 판본의 정의와 분류 또는 공식 적용 범위. 표준의 존재가 효과의 실증이나 인증을 의미하지 않는다.
- **[실증]** 논문에 보고된 표본과 실험 조건에서 관찰된 결과. 다른 프로젝트에 그대로 전이하지 않는다.
- **[방법]** 문헌에서 제안하거나 실무에서 사용하는 분석 방법. 보편적 효과는 미확정일 수 있다.
- **[논쟁/한계]** 상충하는 정의, 분류 오류, 일반화 문제 및 검증되지 않은 주장.
- **[우리 제안]** 본 조사에서 설계한 그래프 규칙, 수식, 예제, 임계값 후보. ISO의 강제 조항이나 현재 구현 사실이 아니다.

사용자가 설명한 시스템을 가정한다. 요청은 원문 그대로 보존되고, 요구사항은 승인된 해석이며, 결정과 구현은 별도 객체다. TBox/RBox는 개념·관계 및 제약 스키마, ABox는 개별 요청·설계·시험 등 인스턴스의 집합이라는 작업상 구분을 사용한다. 저장소의 기존 스키마·실제 시험 데이터·승인 권한 구성은 이번 질문에서 감사하지 않았으므로 정확한 기존 필드 및 수치는 not found. 예시의 ID·임계값·그래프명은 채택 전 검토할 제안이다. 문헌 검색은 일반 웹 검색으로 수행했다. 지정 ISO 공식 페이지, 표준 공개 프리뷰, 원저자·대학 보관 논문, 학술지 원문을 대조했다. Zenodo 직접 열기는 429, 2026년 Springer 직접 열기는 cache miss가 발생했으나 검색 색인에 노출된 해당 원문 구절과 DOI/서지 정보를 확인했다. 해당 논문의 복제 패키지 및 Zenodo 원본 tar 파일을 직접 다운로드해 재집계하거나 실행하지는 않았다. 일부 PDF 스크린샷은 cache miss로 텍스트 추출본을 사용했다. 유료 표준 전체 본문 대조 및 공식 한국어 번역 용어: not found. 아래 영문 특성 이름은 확인된 분류 명칭, 한국어는 본 보고서의 설명 번역이며 표준 정의의 전문 전재가 아니다.

## 1. 정의: '무엇을 하는가'만으로 나누면 실패한다

### 1.1 요구사항 종류와 품질 속성은 서로 다른 질문이다

[표준/방법] IREB CPRE Glossary의 시스템 요구사항 분류는 functional requirement, quality requirement, constraint이며, 이들과 프로젝트·프로세스 요구사항을 구별한다. IREB의 비기능 요구사항은 품질 요구사항 및 제약을 포괄하는 용어다. ISO/IEC/IEEE 29148:2018은 요구사항 공학의 생명주기 과정, 정보 항목과 그 내용의 틀을 제공한다. ISO/IEC 25030:2019는 품질 요구사항의 도출·정의·사용·관리 틀로, 특정 품질 척도나 개발 절차를 일률적으로 지정하지 않는다.
출처: https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.iso.org/standard/72089.html ; https://standards.ieee.org/ieee/29148/6937/ ; https://www.iso.org/standard/72116.html

| 종류/역할 | 판정 질문과 의미(한국어 의역) | 예시(우리 제안) | 근거 |
|---|---|---|---|
| 기능 요구사항 FR | 어떤 기능, 결과, 데이터 또는 관찰 가능한 동작이 필요하나? | 요청 ID로 연결된 승인 결정과 시험 목록을 반환한다. | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/RE07_Glinz.pdf |
| 품질 요구사항 QR | 특정 대상의 성질이나 동작 결과가 어느 수준을 만족해야 하나? | 기준 부하에서 조회 응답시간 p95가 합의된 한도 이하다. | https://www.iso.org/standard/72116.html ; https://www.iso.org/standard/78176.html |
| 제약 CON | 기능·품질의 달성에 필요한 것 이상으로 허용 해법의 범위를 제한하나? | 반드시 기존 RDF 저장소의 SPARQL 인터페이스를 사용한다는 승인된 기술 정책. | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/RE07_Glinz.pdf |
| 프로세스 요구사항 PROC | 개발·검토·승인 행위의 수행 규칙인가? | 구현자가 자기 변경을 최종 승인할 수 없다. | https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 프로젝트 요구사항 PROJ | 프로젝트 일정·비용·자원 등 프로젝트 자체의 제약인가? | 이번 작업의 비용·기간 상한을 별도 설정한다. | https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 횡단 관심사 CONCERN | 서로 다른 기능·설계 조각·모듈·관점에 걸치는 관심사인가? | 추적성, 승인 권한, 데이터 무결성, 오류 복구. | https://www.panda.sys.t.u-tokyo.ac.jp/kushiro/ReferencePaper/Requirements%20engineering/01048526.pdf |

횡단 관심사는 종류가 아니라 범위 및 관계다. Rashid, Sawyer, Moreira, Araújo의 Early Aspects: a Model for Aspect-Oriented Requirements Engineering (IEEE RE 2002)에서는 기능·비기능 속성 모두에 걸쳐 관점 간 횡단 문제를 분리하고 조합하는 방법을 다룬다. 예를 들어 승인 권한은 보안에 기여하는 기능, 접근 정책 제약, 승인 절차, 여러 서비스에 적용되는 관심사라는 여러 얼굴을 가진다. 이를 별개 노드와 관계로 표현한다.
출처: https://www.panda.sys.t.u-tokyo.ac.jp/kushiro/ReferencePaper/Requirements%20engineering/01048526.pdf

### 1.2 고전적 이론과 이진 분류에 대한 반례

Martin Glinz, 2007, On Non-Functional Requirements, 15th IEEE International Requirements Engineering Conference(RE'07). 기능 요구사항과 비기능 요구사항의 정의 문제를 구분하고, 시스템 요구사항을 기능, 속성(성능+특정 품질), 제약으로 나눈다. 성능은 시간·속도·용량·처리량 한도와 관련된다. 특정 품질은 신뢰성·보안 등이며 제약은 해법의 범위를 제한한다. 2005년 선행 논문에서는 종류, 표현, 만족, 역할의 네 축을 제안했다.
출처: https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/RE07_Glinz.pdf ; https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/3WCSQ2005.pdf

Glinz의 2007년 표 3에 따른 분류 순서(의역): 먼저 해결 수단에 독립적인 동작·데이터·입력·응답인지, 시간·처리속도·용량·처리량의 제한인지, 특정 품질인지, 그 밖의 물리·법률·설계/구현·인터페이스 등에 관한 제한인지 식별한다. **우리 제안:** 문장 안에 여러 관심사가 있을 때 이 순서를 최초 하나만 택하는 규칙으로 사용하지 말고 절 단위로 반복한다. 먼저 상위 목표와 구체적 구현 수단을 분리한다.
출처: https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/RE07_Glinz.pdf

Eckhardt, Vogelsang, Méndez Fernández, 2016, Are “Non-functional” Requirements really Non-functional?, ICSE 2016. 산업 명세 11개에서 NFR로 기록된 530개를 재분석했다. 396/530(74.7%)이 시스템 동작을 기술하고, 134/530(25.3%)은 표현 관련 측면이었다. 동작 요구사항 중 인터페이스 273/396(68.9%), 아키텍처 85/396(21.5%), 상태 38/396(9.6%)였다. 이 연구는 NFR을 동작과 대립하는 범주로 취급하면 분석·시험 가능성을 놓칠 수 있음을 보여준다. 표본은 이 연구의 명세에 국한되며 모든 산업 NFR의 비율은 아니다.
출처: https://arxiv.org/abs/1611.08868

**반례:** “사용자가 승인하면 결정 이력을 위변조할 수 없게 저장한다.” 승인 및 저장은 기능, 무단 변경 방지는 보안 무결성 목표, 저장 기술이 강제되었다면 별도 설계 제약이다. “응답이 1초 이내”는 관찰 가능한 동작의 시간 제한이므로 동작이라고 모두 FR이 되는 것은 아니다. 1초는 설명용 숫자일 뿐 권장 SLA가 아니다.

### 1.3 요구사항의 질과 제품의 품질도 다르다

[방법/우리 제안] 요구사항 문장이 명확·일관·검증 가능·완전하게 작성됐는가는 요구사항 산출물의 품질이다. 제품이 요구한 신뢰성·성능·보안을 만족하는가는 제품 품질이다. 문장에 품질 라벨을 부여했다고 요구사항이 잘 쓰였거나 제품이 합격한 것은 아니다. ISO/IEC/IEEE 29148은 좋은 요구사항의 구성·특성 및 요구사항 과정에 관한 표준이고, ISO/IEC 25010은 제품 품질 모델이다. 두 평가를 별도의 판정으로 유지한다.
출처: https://standards.ieee.org/ieee/29148/6937/ ; https://www.iso.org/standard/78176.html

## 2. ISO/IEC 25010 판본별 모델

### 2.1 판본과 적용 대상

| 표준 | 상태 및 범위 | 공식 출처 |
|---|---|---|
| ISO/IEC 25010:2011, 제1판 | 철회; 시스템·소프트웨어 제품 품질 8개 특성 및 사용 품질 5개 특성 | https://www.iso.org/standard/35733.html |
| ISO/IEC 25010:2023, 제2판 | 2023-11 발행; ICT 및 소프트웨어 제품 품질 9개 특성 | https://www.iso.org/standard/78176.html ; https://webstore.iec.ch/en/publication/90024 |
| ISO/IEC 25019:2023, 제1판 | 2023-11 발행; 사용 품질 3개 특성, 특정 사용 맥락 전제 | https://www.iso.org/standard/78177.html |
| ISO/IEC 25002:2024, 제1판 | 품질 모델의 개념, 구조, 의미, 사용과 요구·측정·평가 관계 | https://www.iso.org/standard/78175.html |
| ISO/IEC 25030:2019, 제2판 | 품질 요구사항 프레임워크; 2025 확인 | https://www.iso.org/standard/72116.html |

[표준] 2011판을 2023판 제품 품질과 25019 및 25002로 분리했다. 제품의 속성을 평가하는 모델과 실제 사용 조건에서 이해관계자가 얻는 결과의 모델을 섞지 않는다. 제품 품질 모델은 기능 적합성도 포함하지만 개별 기능의 목록과 동일하지 않다.
출처: https://www.iso.org/standard/35733.html ; https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/78177.html ; https://www.iso.org/standard/78175.html

### 2.2 제품 품질 특성 및 하위 특성: 2011 대 2023

아래는 각 판본의 영어 분류 이름을 빠짐없이 열거한 비교표다. 2011은 8개 상위 특성, 하위 특성 합계 31개; 2023은 9개, 합계 40개(표의 항목을 합산). 영문 이름의 철자·하이픈은 표준 공개 프리뷰 기준이며 한국어 표제는 작업 번역이다. 2023 공개 프리뷰 §3 및 Figure 2, 2011 §4.2 Table 4/Figure 4, ISTQB CTAL-TA v4.0 Appendix E를 대조했다.
출처: https://www.iso.org/obp/ui/?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A25010%3Aed-1%3Av1%3Aen ; https://standards.iteh.ai/catalog/standards/iso/8c5bd63e-9e67-4b55-90e3-8cb2b10a2030/iso-iec-25010-2023 ; https://previewnorm.com/iec/ISO%20IEC%2025010-2023%20PDF.pdf ; https://istqb-glossary.page/syllabi/istqb/ctal-ta/ctal-ta_syllabus_en_v4_0.pdf

| 제품 품질 특성(영문·한국어) | 2011 하위 특성 | 2023 하위 특성 | 변화 |
|---|---|---|---|
| Functional suitability / 기능 적합성 | Functional completeness; Functional correctness; Functional appropriateness | Functional completeness; Functional correctness; Functional appropriateness | 명칭 유지 |
| Performance efficiency / 성능 효율성 | Time behaviour; Resource utilization; Capacity | Time behaviour; Resource utilization; Capacity | 명칭 유지 |
| Compatibility / 호환성 | Co-existence; Interoperability | Co-existence; Interoperability | 명칭 유지 |
| Usability → Interaction capability / 상호작용 능력 | Appropriateness recognizability; Learnability; Operability; User error protection; User interface aesthetics; Accessibility | Appropriateness recognizability; Learnability; Operability; User error protection; User engagement; Inclusivity; User assistance; Self-descriptiveness | 명칭 변경; 심미성→참여; 접근성을 포용성과 사용자 지원으로 분리; 자체 설명성 추가 |
| Reliability / 신뢰성 | Maturity; Availability; Fault tolerance; Recoverability | Faultlessness; Availability; Fault tolerance; Recoverability | 성숙성→무고장성 |
| Security / 보안성 | Confidentiality; Integrity; Non-repudiation; Accountability; Authenticity | Confidentiality; Integrity; Non-repudiation; Accountability; Authenticity; Resistance | 공격 저항성 추가 |
| Maintainability / 유지보수성 | Modularity; Reusability; Analysability; Modifiability; Testability | Modularity; Reusability; Analysability; Modifiability; Testability | 명칭 유지 |
| Portability → Flexibility / 유연성 | Adaptability; Installability; Replaceability | Adaptability; Scalability; Installability; Replaceability | 명칭 변경; 확장성 추가 |
| Safety / 안전성 | 해당 없음 | Operational constraint; Risk identification; Fail safe; Hazard warning; Safe integration | 신규 특성 |

출처(표 전체): https://www.iso.org/standard/35733.html ; https://www.iso.org/standard/78176.html ; https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/gso-iso-iec-25010-2025-en.html ; https://standards.iteh.ai/catalog/standards/iso/8c5bd63e-9e67-4b55-90e3-8cb2b10a2030/iso-iec-25010-2023 ; https://istqb-glossary.page/syllabi/istqb/ctal-ta/ctal-ta_syllabus_en_v4_0.pdf

### 2.3 2023 특성의 의미 및 우리 시스템에서의 판정 질문

다음 표는 표준 §3의 취지를 짧게 해설한 것이며 원문 정의를 그대로 옮긴 것이 아니다. 오른쪽은 실제 적용 예제/질문으로서 표준의 강제 시험 기준이 아니다.

| 특성 | 구분 기준 | 그래프 개발관리 적용 |
|---|---|---|
| Functional suitability | 기능 집합이 명시·암묵적 필요에 충분하며 결과가 정확하고 과업에 적합한가? completeness=필요 기능 범위 충족, correctness=정확한 결과, appropriateness=과업 지원. | 요구된 경로 조회 종류를 모두 지원? 올바른 버전의 코드와 시험 반환? |
| Performance efficiency | 시간, 자원 사용, 최대 용량과 관련된 능력. | 조회 지연, 동기화 소요, RAM·토큰 사용량, 저장 가능한 노드 수. |
| Compatibility | 공유 환경에서 공존하며 다른 제품과 정보를 교환하고 사용할 수 있는가? | RDF 내보내기·가져오기 왕복에서 의미 보존; 다른 서비스에 대한 자원 간섭. |
| Interaction capability | 사용자가 인터페이스로 과업을 수행할 수 있도록 돕는 제품 속성. 적합성 인지, 학습, 조작, 오류 예방, 참여, 포용, 지원, 자체 설명. | 승인 화면에서 근거·대안·누락을 알아볼 수 있는가? 잘못된 버튼 클릭 예방? |
| Reliability | 지정 조건에서 기능을 안정적으로 수행. 무고장, 가용, 장애 허용, 복구. | 동기화 실패 후 재시도 및 중복 없는 복구; 스냅샷 복원. |
| Security | 인가에 맞는 접근·데이터 보호 및 공격 방어. 기밀성, 무결성, 부인 방지, 책임 추적, 진정성, 저항성. | 권한 없는 승인·기록 변경 거부, 변경 및 승인 주체 추적, 인증. |
| Maintainability | 지정 유지보수자의 효율적 변경을 지원. 모듈화, 재사용, 분석, 수정, 시험 가능성. | 설계 조각과 모듈 간 영향 범위를 식별하며 변경 후 자동 검증 가능? |
| Flexibility | 변화하는 요구·환경·사용에 맞게 적응·확장·설치·교체 가능한가? | 에이전트·저장소 어댑터 교체; 데이터 양 증가 시 증설 가능? |
| Safety | 사람·재산·환경 등에 대한 용인 불가 피해 위험을 제한하는 제품 능력. 작동 제한, 위험 식별, 안전한 고장 상태, 경고, 통합 안전. | 현장 설비 제어·시뮬레이션 권고가 실제 설비를 변경하는 경우 위험 제한을 검토. 단순 문서 앱의 장애는 자동으로 safety가 아니다. |

출처(표의 개념): https://standards.iteh.ai/catalog/standards/iso/8c5bd63e-9e67-4b55-90e3-8cb2b10a2030/iso-iec-25010-2023 ; https://www.iso.org/standard/78176.html

특히 “완전한 요구사항”과 “기능 적합성의 완전성”을 분리한다. 앞의 대상은 명세의 사실 및 요구사항 집합, 뒤의 대상은 제품의 기능 집합이다. 코드·설계 문서의 동기화는 요구사항을 실현하는 기능일 수도 있고, 관리 품질 목표와 관련된 제약 및 검증 절차일 수도 있다.

### 2.4 사용 품질: 2011과 2023은 다른 분류 체계

[표준] ISO/IEC 25010:2011 §4.1의 사용 품질 모델은 다음과 같다.

| 특성 | 하위 특성 |
|---|---|
| Effectiveness | 별도 하위 특성 없음 |
| Efficiency | 별도 하위 특성 없음 |
| Satisfaction | Usefulness; Trust; Pleasure; Comfort |
| Freedom from risk | Economic risk mitigation; Health and safety risk mitigation; Environmental risk mitigation |
| Context coverage | Context completeness; Flexibility |

출처: https://www.iso.org/obp/ui/?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A25010%3Aed-1%3Av1%3Aen ; https://www.iso.org/standard/35733.html

[표준] ISO/IEC 25019:2023 §3.2의 사용 품질 모델은 다음과 같다. 3개 특성, 하위 특성 10개(3+4+3). 사용 맥락은 전제이므로 변경하면 다시 정의한다.

| 특성 | 하위 특성 | 우리 시스템 적용 질문 |
|---|---|---|
| Beneficialness | Usability; Accessibility; Suitability | 실제 인간 검토자가 정해진 작업을 정확히, 적은 시간·노력으로 마치고 필요 기능을 활용하는가? |
| Freedom from risk | Freedom from economic risk; Freedom from environmental and societal risk; Freedom from health risk; Freedom from human life risk | 잘못된 결정 채택으로 인한 손실 및 실제 현장 사용에서 생길 수 있는 위험을 줄이는가? |
| Acceptability | Experience; Trustworthiness; Compliance | 검토 경험·역량이 축적되고 근거를 검증할 수 있으며 적용 규칙의 준수에 대해 확신하는가? |

출처: https://www.iso.org/standard/78177.html ; https://standards.iteh.ai/catalog/standards/iso/159fa037-06dd-4465-9341-b31c8ffb3dc6/iso-iec-25019-2023

[우리 제안] 조회 API 지연은 제품의 성능 효율성, 사람이 승인 근거를 찾는 데 걸린 시간과 정확도는 사용 품질의 usability 측정 후보이다. 제품에 승인 로그가 있다고 사람의 신뢰성 평가가 합격한 것은 아니다. 실제 사용자, 목표, 작업, 사용 환경을 기록하고 관찰한다. 2011 제품 Usability, 2011 사용 품질의 Flexibility, 2023 제품 Flexibility, 2023 사용 품질 Usability는 이름 또는 유사어만으로 같은 개념이라고 할 수 없다. 사용 품질과 제품 품질을 별도 URI로 보존한다.

## 3. 실증 근거: 누락·비정량화·혼합의 실제 규모

| 연구 및 표본 | 관찰 결과 | 해석과 한계 | 출처 |
|---|---|---|---|
| Cleland-Huang, Settimi, Zou, Solc (2007), Requirements Engineering 12:103–120, 도입부의 별도 공개 SRS 15개 검토 | 거의 전반적으로 품질 요구사항이 부재했다고 보고 | 연구자가 관찰한 공개 명세; 명세의 누락과 실제 구현 부재는 다르다. 정확한 누락 건수/비율 not found. | https://homepages.uc.edu/~niunn/courses/RE-refs/Huang-REJ07.pdf ; https://doi.org/10.1007/s00766-007-0045-1 |
| Olsson, Berntsson Svensson, Regnell (2007), MeReP07, 휴대전화 임베디드 플랫폼 명세 2,113개 | 약 40% NFR, 14% 기능과 비기능 양면, NFR 중 표준 참조 37%, 약 절반에 척도 | 특정 대기업 하위 계약 명세 분석. 14%는 연구의 혼합 명세 결과이며 전 산업 기준 아님. | https://lup.lub.lu.se/search/files/162661943/MeReP_2007.pdf |
| Berntsson Svensson, Olsson, Regnell, An investigation of how quality requirements are specified in industrial practice, 산업 휴대전화 명세 2,178개 | QR 827개(38%), QR 중 56%에 직접 척도 | 위 연구와 유사 도메인/연구진이므로 독립 표본처럼 합산하지 않음. 척도의 존재만으로 검증 가능성을 단정할 수 없음. | https://www.lu.se/publikation/5ef6fc66-f90e-4e98-ae18-e812db134365 |
| Berntsson Svensson, Gorschek, Regnell, Torkar, Shahrokni, Feldt (2012), IEEE TSE 38(4):923–935 | 11개 회사, 제품관리자 11명·프로젝트 리더 11명의 반구조화 면접, QR 선택·우선순위·상충·후속 관리 조사 | 인식 및 실무 차이를 확인하는 연구; 누락률을 직접 측정한 무작위 조사 아님. | https://research.chalmers.se/en/publication/164354 ; https://doi.org/10.1109/TSE.2011.47 |
| Eckhardt, Vogelsang, Méndez Fernández (2016), ICSE, 산업 명세 11개, NFR 530개 | 396개(74.7%)가 동작 관련 | NFR이라는 이름은 시험·동작 모델 사용을 금지할 근거가 아니다. | https://arxiv.org/abs/1611.08868 |
| Olsson, Wnuk, Gorschek, An Empirical Study on Decision making for Quality Requirements (2018 공개 저자본), 한 회사 5년간의 범위 결정 | 명시적 품질 기능이 모든 처리 기능의 4.41% | 기능 단위의 비율이지 제품 요구사항 중 QR 비율이 아님. 묵시적 관심사는 분자에 포함되지 않을 수 있다. | https://gorschek.com/wp-content/uploads/2019/12/An-Empirical-Study-on-Decision-making-for-Quality-Requirements.pdf |
| Olsson, Sentilles, Papatheocharous (2022), Requirements Engineering 27:249–271, 체계적 문헌 검토 | 530편 선별, 84편 포함. 사례 연구 43, 설문 15, 시험 13. 해당 검토에서는 재현 연구 없음. 품질 모델·QUPER·NFR 방법의 긍정 신호는 있으나 연구 규모가 작고 장기 비용·효과 미확인 | 2022년 검토의 포함 기준 내 결론. 이후 분류기 재현 연구가 있다는 사실과 모순되지 않는다. | https://link.springer.com/article/10.1007/s00766-022-00373-9 |

[실증/한계] 조사들은 품질 요구사항이 항상 일정 비율로 누락된다는 결과를 제공하지 않는다. 명세에 QR 문장이 적은 경우, QR이 기능 속에 내재하는 경우, 불명확한 정량화, 품질 목표가 결정/시험/코드에만 나타나는 경우를 서로 분리해야 한다. 연구별 분모가 SRS, 개별 요구사항, 기능, 프로젝트, 인터뷰로 다르다. 이를 하나의 누락률로 합산하는 것은 부적절하다.
출처: https://homepages.uc.edu/~niunn/courses/RE-refs/Huang-REJ07.pdf ; https://arxiv.org/abs/1611.08868 ; https://link.springer.com/article/10.1007/s00766-022-00373-9

## 4. PROMISE NFR 데이터셋: 라벨·분포·분류 성능과 불확실성

### 4.1 원 데이터와 라벨 분포

원 시드 링크는 Jane Cleland-Huang, Sepideh Mazrouee, Huang Liguo, Dan Port, nfr, Zenodo, Version v1, 공개 메타데이터의 발행일 2007-03-17(레코드 생성 2017-02-03)이다. DOI 10.5281/zenodo.268542. F 외에는 NFR로 간주하는 라벨 설명이 있다. 원본 tar를 재집계한 것은 아니며 Hey 등의 NoRBERT 논문 Table I의 원 데이터 분포 및 데이터 게시자 라벨 설명을 대조했다.
출처: https://zenodo.org/records/268542 ; https://publikationen.bibliothek.kit.edu/1000124657/123964583

| 라벨 | 원래 의미 | 개수 | 625개 전체 비율 | 370개 NFR 내 비율 |
|---|---|---:|---:|---:|
| F | Functional | 255 | 40.80% | — |
| A | Availability | 21 | 3.36% | 5.68% |
| FT | Fault tolerance | 10 | 1.60% | 2.70% |
| L | Legal | 13 | 2.08% | 3.51% |
| LF | Look and feel | 38 | 6.08% | 10.27% |
| MN | Maintainability | 17 | 2.72% | 4.59% |
| O | Operational | 62 | 9.92% | 16.76% |
| PE | Performance | 54 | 8.64% | 14.59% |
| PO | Portability | 1 | 0.16% | 0.27% |
| SC | Scalability | 21 | 3.36% | 5.68% |
| SE | Security | 66 | 10.56% | 17.84% |
| US | Usability | 67 | 10.72% | 18.11% |
| NFR 합계 | 11개 유형 | 370 | 59.20% | 100% |
| 전체 | F + NFR | 625 | 100% | — |

비율은 원 표의 개수에서 계산했다: 100 n_c/625 또는 100 n_c/370, n_c는 해당 라벨 수. 반올림 때문에 합이 정확히 100%가 아닐 수 있다.
출처: https://zenodo.org/records/268542 ; https://publikationen.bibliothek.kit.edu/1000124657/123964583

[주의] 이 분포는 샘플의 라벨 분포이지 산업 전체 QR의 발생률이 아니다. 625개 중 NFR 370개를 전부 하나의 NFR로 예측하는 이진 다수 클래스 기준선은 정확도 370/625=0.592이다. 12개 단일 클래스 분류에서 모두 F로 예측하는 기준선은 255/625=0.408이다(원 분포로 계산). PO는 단 한 건이므로 모든 교차검증 fold에 독립 학습·검증 사례를 넣을 수 없다. FT·PO를 제외한 벤치마크 성능은 이들을 검증하지 않은 결과다.

### 4.2 분류 실험의 비교: 동일한 문제가 아니다

| 논문/연도/학술지 | 실험 조건 | 결과(보고값) | 해석 |
|---|---|---|---|
| Cleland-Huang, Settimi, Zou, Solc, 2007, Requirements Engineering 12:103–120 | 표 4; 지시어 기반 다중 후보 분류; Top-15 | Recall 0.7669, Precision 0.1416. 단일 라벨 방식 평균 recall 52%, 다중 후보 방식 76%. | 고재현율 후보 탐색용. 이전 논문의 precision 계산에서 F를 제외한 오류를 이 논문이 정정. |
| Kurtanović, Maalej, 2017, IEEE RE, pp.490–495 | SVM, 불균형 샘플링, 어휘·구문·메타 특징; 원 PROMISE 이진 및 주요 하위 범주 | F/NFR F1 최대 약 0.93, 주요 네 NFR 유형 0.72–0.90(후속 NoRBERT 논문의 비교 결과) | 교차검증의 범위 및 대상 클래스에 의존. |
| Dalpiaz, Dell'Anna, Aydemir, Çevikol, 2019, IEEE RE | 기능과 품질 측면을 독립적으로 재라벨링하고 외부 데이터셋 평가; 17개 해석 가능한 언어 특징 제안 | 학습 데이터에 더 잘 맞는 고차원 단어 특징과 비교하여 미지 데이터에서 일반화가 제한됨을 보임. | 두 측면을 동시에 가질 수 있다. 아래 612개 재라벨 분포 참조. |
| Hey, Keim, Koziolek, Tichy, 2020, IEEE RE, NoRBERT | PROMISE 10-fold F/NFR 및 주요 4종 분류, 프로젝트별 fold 별도 평가 | F/NFR F1 최대 0.94; 10-fold에서 F 0.90/NFR 0.93 결과; 4종 평균 최대 0.87. Table IV의 특정 프로젝트별 fold 설정에서는 0.83. | 여러 과제 중 최고값과 각 클래스·조건을 구별. 작은 클래스 성능은 별도 문제. |
| Dell'Anna, Aydemir, Dalpiaz, 2023(online 2022), Empirical Software Engineering 28:3 | ECSER 재현 연구, 13개 시험 데이터셋에서 isF/isQ 분류 비교 | 일관된 승자 없음. km500 학습 적합 우세, norbert 시험 결과 대체로 우세, ling17 과적합이 가장 작음. | 데이터셋에 따라 결과와 실무 오류 비용이 달라진다. |
| Cleland-Huang, Vierhauser, 2026-10-25, Requirements Engineering 31:23 | V2.2 기반 9개 NFR 유형; 원 분류기, 고전 ML, NoRBERT, 에이전트 방식 및 변형 문장 | NoRBERT F1=0.60, F2=0.60. 에이전트 F1=0.72–0.74, F2=0.73–0.78. 변형 문장 Sonnet F2 0.76→0.71, Fable 0.78→0.75. | 과거 이진 분류 수치와 직접 비교 금지. 유지보수성은 계속 난제; 데이터 오염 통제와 애매한 라벨 문제. |

출처(행 순서): https://homepages.uc.edu/~niunn/courses/RE-refs/Huang-REJ07.pdf ; https://doi.org/10.1109/RE.2017.82 ; https://davidedellanna.com/publications/2019_RE/RE19_Dalpiaz.pdf ; https://publikationen.bibliothek.kit.edu/1000124657/123964583 ; https://link.springer.com/article/10.1007/s10664-022-10243-1 ; https://link.springer.com/article/10.1007/s00766-026-00479-4

2007년 논문의 실험은 대학원 과정 프로젝트 30개 명세를 활용한 일련의 연구와 Siemens Logistics and Automotive의 자유 형식 요구사항 문서에 대한 실험을 포함한다. 같은 논문 Table 4의 Top-5 R/P=0.6564/0.1851, Top-10=0.7423/0.1372, Top-15=0.7669/0.1416, All=0.7392/0.1603이다. 원 논문은 누락을 줄이기 위한 후보 검토를 목표로 삼았고, 다수의 오탐을 감수하였다. 우리 사례에서도 높은 recall이 인간의 검토 시간과 충돌할 수 있으므로 미검토 후보의 양을 함께 측정한다.
출처: https://homepages.uc.edu/~niunn/courses/RE-refs/Huang-REJ07.pdf

2026년 논문은 기존 벤치마크를 재검토하면서 새로운 문장·다른 데이터셋·개발 맥락에서 발생하는 관심사를 탐지하는 문제는 해결되지 않았다고 주장한다. V2.2의 대상은 A,L,LF,MN,O,PE,SC,SE,US의 9종이며 FT/PO 포함 11종 전체 성능이 아니다. 토론 방식은 정밀도/안정성에 이점이 있지만 토론 없는 가벼운 방식에서 재현율/F2 최고값이 나타났다. 다국어 번역을 포함한 의미 보존 변형은 암기를 통제하려는 시도이지 오염 없음의 증명은 아니다. V2.2 원 레코드별 정정 내역, 정확한 각 클래스 support와 전체 혼동 행렬, 신뢰구간 및 복제 패키지 실행 결과: not found(직접 원문 전개·복제 실행을 못했으며 검색 색인 원문 구절만 확인). 이 연구의 핵심은 분류 점수보다 실제 시점에서 누락 품질 관심사를 알려주고 해결하도록 하는 것이다.
출처: https://link.springer.com/article/10.1007/s00766-026-00479-4 ; https://doi.org/10.1007/s00766-026-00479-4

### 4.3 재라벨링: 배타성 가정을 완화하면 달라지는 정답

NoRBERT Table II에 보고된 Dalpiaz 등 재라벨 버전의 분포:

| 분류 | 건수 | 분모 612에 대한 비율 |
|---|---:|---:|
| 기능 측면 있음 F | 310 | 50.65% |
| 품질 측면 있음 Q | 382 | 62.42% |
| F만 OnlyF | 230 | 37.58% |
| Q만 OnlyQ | 302 | 49.35% |
| F와 Q 모두 | 80 | 13.07% |
| 전체 | 612 | 100% |

310=230+80, 382=302+80, 612=230+302+80. 원 625와 다른 612개 버전이므로 원 625의 라벨 오류가 정확히 13건이라고 추론할 수 없다. 재라벨 원자료의 모든 제외 사유를 레코드별로 검증한 결과는 not found.
출처: https://davidedellanna.com/publications/2019_RE/RE19_Dalpiaz.pdf ; https://publikationen.bibliothek.kit.edu/1000124657/123964583

### 4.4 수식과 평가 단위

분류기의 라벨별 true positive(TP_c: 정답도 예측도 c), false positive(FP_c: c 아닌데 c 예측), false negative(FN_c: c인데 미예측), true negative(TN_c: c 아니고 미예측)를 정의한다. 다중 라벨은 각각의 c에 대해 독립적으로 셈한다. 집계 기준을 명시한다.

$$
P_c=\frac{TP_c}{TP_c+FP_c},\quad R_c=\frac{TP_c}{TP_c+FN_c},\quad F_{\beta,c}=\frac{(1+\beta^2)P_cR_c}{\beta^2P_c+R_c}.
$$

$$
F_{1,c}=\frac{2P_cR_c}{P_c+R_c},\qquad
F_{2,c}=\frac{5P_cR_c}{4P_c+R_c}.
$$

P는 정밀도, R은 재현율, F는 조화 평균 기반 척도, β는 재현율 중요도를 조절하는 양수다. F2는 재현율을 더 중시한다. 모두 무차원, 0~1이다. 분모 0이면 본 시스템은 N/A 처리하고 해당 클래스 및 support를 별도 보고한다. 출처(정밀도/재현율의 원 논문 정의 및 분류 평가): https://homepages.uc.edu/~niunn/courses/RE-refs/Huang-REJ07.pdf ; https://link.springer.com/article/10.1007/s10664-022-10243-1 ; https://link.springer.com/article/10.1007/s00766-026-00479-4

$$
F_{\beta,macro}=\frac{1}{|L'|}\sum_{c\in L'} F_{\beta,c},\qquad
P_{micro}=\frac{\sum_c TP_c}{\sum_c (TP_c+FP_c)},\quad R_{micro}=\frac{\sum_c TP_c}{\sum_c (TP_c+FN_c)}.
$$

L'은 점수가 정의된 대상 라벨 집합. micro Fβ는 위 micro P,R을 Fβ식에 대입. 다중 라벨의 완전 일치 정확도는 N개 요구사항에서 정답 라벨 집합 Y_i와 예측 집합 Ŷ_i가 완전히 동일한 경우의 비율: (1/N) Σ_i 1[Y_i=Ŷ_i]. 1[조건]은 조건 참이면 1, 아니면 0이다. micro와 macro는 불균형 데이터에서 서로 다른 질문에 답한다. 단일 클래스 정확도와 다중 라벨 완전 일치는 별도 보고한다.
근거: https://link.springer.com/article/10.1007/s10664-022-10243-1 ; https://publikationen.bibliothek.kit.edu/1000124657/123964583

[우리 제안] 데이터셋 내 검증과 배포 전 별도 시험을 구분하고, 독립 프로젝트/작업 묶음 또는 시간 구간으로 분리한다. ECSER의 degradation 정의는 M_test−M_valid (M은 같은 성능 척도)이며 음수일수록 성능 하락이다. 여러 프로젝트면 평균과 분포를 보고할 수 있다. 모든 분류 결과에 데이터셋 버전·모델 ID·프롬프트 버전·split ID·per-class confusion matrix·지원 건수·반복 실행 변동을 저장한다. 두 독립 검토자의 라벨 불일치도 별도 보존하고 합의 판정에 이르는 근거를 기록한다. 신뢰구간은 독립 프로젝트/요청 묶음을 재표집하는 부트스트랩 등으로 산출할 것을 권고하며, 표본이 매우 적으면 불확실하다고 표시한다. 우리 한국어 대화형 프로젝트의 실제 정밀도·재현율·분류자 합의 수준: not found.
근거: https://link.springer.com/article/10.1007/s10664-022-10243-1 ; https://link.springer.com/article/10.1007/s00766-026-00479-4

## 5. 혼합 요구사항의 실무 분류 및 고수준 목표 분해

### 5.1 문장 처리 알고리즘(우리 제안)

1. 요청 원문(Utterance)과 발화자, 시각, 문맥, 참조 대상을 고정한다. 문장 자체를 승인된 요구사항으로 취급하지 않는다.
2. 사실, 질문, 선호, 목표, 명령, 추측, 승인된 정책을 분리한다. 원문 위치나 해당 발화의 근거 링크를 남긴다.
3. 한 문장 안에서 행위, 조건, 품질 수준, 강제 해법, 업무 절차를 각각 추출한다. 독립적으로 검증할 수 있는 절에 안정적 ID를 할당한다. 같은 조건이 여러 절에 걸치면 조건 노드를 공유한다.
4. 요구사항 종류와 별개로 ISO 품질 속성을 복수 후보로 연결한다. 외부 법규, 프로젝트 기한, 스택 강제 등은 QR로 강제 변환하지 않는다.
5. 고수준 품질 목표는 적용 대상·시나리오·척도·비교 연산·한계·검증 방법을 채워 구체화한다. 아직 목표가 합의되지 않았다면 Goal/Question으로 남긴다.
6. 해법을 제한하는 요구사항과 설계 결정(ADR)을 구분한다. “RDF로 구현”이 사용자의 의무라면 CON, 에이전트가 성능·상호운용성을 달성하기 위해 RDF를 선택한 것이라면 Decision이다.
7. 교차 적용되는 관심사는 Concern과 appliesTo로 표현하고, 원자 요구사항을 각 모듈마다 복제하지 않는다. 다만 각 모듈별 수용 조건이 다르면 하위 요구사항을 추가한다.
8. 제안·검토·채택을 분리하고 최종 판정 전까지 모르는 값은 TBD/unknown 상태로 표시한다. 에이전트는 추정값을 확정값처럼 채우지 않는다.

근거: https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/RE07_Glinz.pdf ; https://www.iso.org/standard/72116.html ; https://arxiv.org/abs/1611.08868 ; https://www.panda.sys.t.u-tokyo.ac.jp/kushiro/ReferencePaper/Requirements%20engineering/01048526.pdf

| 가상 발화 | 분리된 요구사항/결정 후보 | 분류 및 품질 태그 |
|---|---|---|
| 요청부터 시험까지 빨리 찾아줘 | R1: 승인 버전 경로 조회·반환. Q1: 정의된 부하에서 지연 한도 충족. | R1 FR; Q1 QR: performance/time behaviour. |
| 문자열로 맞추지 말고 그래프로 연결해 | C1: 승인된 연결 방식 제약(문자열 매칭만으로 관계를 확정 금지). R2: typed edge traversal. Q2: 오연결 방지 목표. | C1 CON; R2 FR; Q2 functional correctness. |
| 설계와 코드가 어긋나면 안 돼 | Q3: 변경된 설계·코드의 현재 버전 추적 및 불일치 탐지율 목표. R3: 차이 검출 및 검토 요청. P1: 변경 후 동기화. | Q3 QR: functional correctness, maintainability/analysability; R3 FR; P1 PROC. |
| 만든 사람이 통과시키면 안 돼 | P2: 실제 작성자와 승인자 분리. R4: 작성자 주체의 승인 요청 거부. Q4: 우회 경로에서도 권한 위반 0건 목표. | PROC; FR; QR: security/accountability, integrity. |
| 문서는 길지 않아도 빠진 사실이 없어야 해 | Q5: 명시된 필수 사실 집합 대비 문서 충족률. R5: 누락 사실 및 근거 표시. | 산출물 품질/프로세스 척도; 제품의 누락 검출 기능은 FR 및 functional correctness. |
| 용어는 용어집 기준으로 통일해 | P3: 승인된 용어 정책. R6: canonical URI 확인 및 별칭 처리. Q6: 미해결 용어 ID 비율 한도. | PROC/CON(구속력에 따라); FR; QR: correctness/interoperability. |
| 약한 에이전트도 빈칸을 자동으로 채워 | R7: 필수 슬롯·근거 후보·누락 질문 생성. Q7: 잘못된 근거로 채운 비율과 인간 수정 시간 한도. | FR; QR: correctness 및 사용 품질; 기준은 승인 대기. |

위 표는 사용자가 제시한 상황의 예제 분해이다. 근거: https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/RE07_Glinz.pdf ; https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/78177.html ; https://arxiv.org/abs/1611.08868

### 5.2 NFR Framework: 목표를 분해하고 설계 상충을 명시

[방법] Mylopoulos, Chung, Nixon (1992), Representing and Using Nonfunctional Requirements: A Process-Oriented Approach, IEEE Transactions on Software Engineering 18(6):483–497. NFR을 상호 연관된 목표로 나타내고 목표의 정제 및 설계 대안의 기여를 평가한다. 고전적 softgoal은 만족 조건이 아직 정확하게 결정되지 않았거나 정성 판단이 필요한 목표를 표현하는 데 유용하다. softgoal은 중요하지 않은 목표가 아니다. 설계가 품질 목표를 지지하거나 방해하는 관계를 기록할 수 있다.
출처: https://www.cse.msu.edu/~cse870/Materials/GoalModeling/IEEEXplore-NFR-92.pdf

[방법] Li, Horkoff, Borgida, R. Guizzardi, G. Guizzardi, Mylopoulos, Liu (2014), Non-functional Requirements as Qualities, with a Spice of Ontology, IEEE RE 2014, DOI 10.1109/RE.2014.6912271. 품질을 대상과 품질 공간에 대한 요구로 표현하고 모호하고 이상화된 목표를 정제하는 방법을 제안했다. 15개 프로젝트의 370개 NFR로 평가했다. 일정 기간의 가용성을 무조건 보장하는 문장을 조건과 측정 가능한 범위로 정제하는 접근을 지지한다.
출처: https://www.inf.ufes.br/~rguizzardi/publications/li-horkoff-borgida-guizz-guizz-mylopoulos-liu-re2014.pdf ; https://ieeexplore.ieee.org/abstract/document/6912271

[우리 제안] NFR Framework 방식에서 출발하되 관계와 판정 의미를 본 시스템에서 명시한다.

~~~text
G-TRACE: 신뢰할 수 있는 개발 변경 추적 (softgoal)
  AND -> Q-PATH: 현재 버전 typed graph path의 정확성
      -> Q-FRESH: 동기화 지연 한도
      -> Q-REVIEW: 승인 주체 독립성 및 근거 보존
      -> Q-RECOVER: 실패 후 재개·복구
Q-PATH operationalizedBy R-query, R-link-validator
Q-FRESH operationalizedBy R-sync, R-retry
Q-REVIEW operationalizedBy R-authorize, P-separate-review
D-cache contributes positivelyTo Q-FRESH 조회 지연 측면
D-cache contributes negativelyTo Q-PATH 오래된 캐시 위험
D-rebuild contributes positivelyTo Q-PATH
D-rebuild contributes negativelyTo Q-FRESH 작업 지연 측면
~~~

엄밀히는 조회 응답시간(Q-LATENCY)과 동기화 지연(Q-FRESH)을 구분한다. 캐시는 Q-LATENCY에 도움을 줄 가능성이 있으나 Q-FRESH에는 반드시 도움이 되지 않는다. 위 관계는 설계 가설이므로 채택 전 시험으로 교체한다. 실제 효과 값은 not found. AND는 본 시스템에서 모든 하위 의무가 충족될 때만 상위 필수 목표를 충족하는 규칙, OR는 승인된 대체 하위 집합 중 하나를 충족하는 규칙으로 정의한다. 기여 관계는 논증 근거이지 수학적 인과효과나 합격 증거가 아니다. 충돌 시 hard constraint를 위반하는 대안은 비용 이득으로 상쇄하지 않는다. 정성 기여의 부호를 더해 실제 품질의 합격을 판정하지 않는다.
근거: https://www.cse.msu.edu/~cse870/Materials/GoalModeling/IEEEXplore-NFR-92.pdf ; https://www.iso.org/standard/72116.html

### 5.3 SEI 품질 속성 시나리오: 측정 가능하게 만드는 여섯 요소

[방법] Carnegie Mellon SEI의 quality attribute scenario는 자극의 출처, 자극, 환경, 대상, 응답, 응답 척도의 여섯 부분을 명시한다. 응답 척도에 측정값과 만족 기준을 포함하는 예가 SEI Integrability (CMU/SEI-2020-TR-001)에 있다.
출처: https://insights.sei.cmu.edu/documents/2993/2004_017_001_22862.pdf ; https://insights.sei.cmu.edu/documents/1286/2020_005_001_637385.pdf

| 필드 | 의미 | QR-TRACE-LATENCY 가상 사례 |
|---|---|---|
| source | 자극을 발생시킨 주체 | 최종 인간 검토자 |
| stimulus | 시스템에 가해지는 사건 | 승인 화면에서 요청→설계→시험 경로 조회 |
| environment | 응답을 평가할 조건 | 데이터 크기 N, 동시 조회 U, 캐시 상태, 하드웨어·인덱스 버전 고정 |
| artifact | 대상 시스템 또는 요소 | 경로 조회 API와 현재 그래프 스냅샷 |
| response | 요구되는 관찰 가능 동작 | 승인된 정확한 관계 경로 및 근거 반환 |
| response measure | 측정 및 합격 조건 | p95 지연 ≤ T초, 누락 및 오연결 허용 한도는 별도 Q로 정의 |

[우리 제안] 시나리오에서 N, U, T는 실제 부하와 수용 수준을 결정할 파라미터다. 임의 수치를 표준에서 가져왔다는 식으로 기입하지 않는다. N/U/T가 미정이면 표준 분류가 완료되어도 시험 준비 상태는 blocked이다. 예를 들어 N=100,000 노드, U=3 동시 사용자, T=2초라고 적을 수 있지만 이는 가상의 벤치마크 후보이지 조사에서 얻은 운영 한도가 아니다. 실제 요구값: not found.

다음과 같은 원자 품질 요구사항 표현을 권고한다.

~~~text
id: QR-...
revision: ...
kind: QUALITY
qualityConcepts: [<edition-specific concept URI>]
target: <Product/Service/Artifact URI>
source: <actor URI>
stimulus: ...
environment: <Context URI>
response: ...
metric: <Metric URI>
operator: LE | GE | EQ | IN_RANGE | FOR_ALL
threshold: <value and unit> | TBD
denominator: ...
window: ...
aggregation: ...
verificationMethod: <TestSpec URI>
derivedFrom: <Utterance/Goal/Risk URI>
assumptions: [...]
exceptions: [...]
priority: hard | negotiable | informative
status: proposed | reviewed | adopted | superseded | rejected
~~~

문장 템플릿: “[출처]가 [환경]에서 [대상]에 [자극]을 주면, [대상]은 [응답]해야 하고, [측정 방법·분모·기간]으로 측정한 [척도]가 [단위 포함 임계값과 비교 연산]을 만족해야 한다.” 이는 SEI의 시나리오를 우리 요구사항 그래프용으로 확장한 템플릿이다.
근거: https://insights.sei.cmu.edu/documents/2993/2004_017_001_22862.pdf ; https://insights.sei.cmu.edu/documents/1286/2020_005_001_637385.pdf ; https://www.iso.org/standard/72116.html

## 6. 한계: 숨은 품질 요구사항, 낡은 라벨, 분류 개정

### 6.1 명시적 문장의 분류는 누락 발견과 다른 문제

[실증/논쟁] 2007 원 논문은 품질 관심사가 자유 형식 자료와 여러 명세에 흩어진다는 문제에서 출발했다. 2026년 후속 논문은 AI와의 개발 상호작용, 설계 및 구현 과정에서 나타나는 관심사를 제때 드러내고 유지되는 문서와 결정으로 연결하는 연구 의제를 강조한다. 예컨대 문장에서 “보안”이 없다고 보안과 무관하다는 판정을 내릴 수 없고, 기존 코드에 인증이 있다고 요구사항이 합의된 것도 아니다.
출처: https://homepages.uc.edu/~niunn/courses/RE-refs/Huang-REJ07.pdf ; https://link.springer.com/article/10.1007/s00766-026-00479-4

우리 시스템에서 탐색해야 할 후보 신호: 요청에 없는 오류 복구 분기, 성능 제한을 둔 코드, 시험의 경계값, ADR의 접근 제어 결정, 용어집 개정, 장애 보고, 변경된 graph shape, 사용자의 반복적인 수정 요청. 각각 CandidateConcern으로 저장한다. 기존 구현의 동작을 관찰한 사실(ObservedFact)과 그 동작을 요구하는 규범(Requirement)을 분리한다. 구현이 바뀌어도 사용자의 동의 없이 과거 요구사항의 의미를 갱신하지 않는다. 실제 누락 여부는 요구사항 검토와 출처 탐색으로 확정한다.

### 6.2 분류와 표준의 변경: PROMISE → ISO 2023은 매핑 후보일 뿐

[우리 제안] 아래는 초기 교차참조 표다. PROMISE의 라벨은 원 출처 그대로 별도 스킴에 보존한다. ISO 하위 속성과의 관계는 문장의 실제 의미를 검토해야 하며 일대일 확정이 아니다.

| PROMISE | ISO 25010:2023 매핑 후보 | 추가로 검토할 종류/관점 |
|---|---|---|
| F | functional suitability 관련 가능 | FR과 품질 모델의 기능 적합성은 별도 |
| A | reliability/availability | 가용성의 서비스 시간 및 조건 |
| FT | reliability/fault tolerance, recoverability | 장애 유형별 동작 |
| L | 고정 매핑 없음 | 법적 제약 CON, PROC, 25019 compliance |
| LF | interaction capability/user engagement 등 | 실제 UI 동작 FR, 디자인 제약 |
| MN | maintainability 하위 속성 | 수정·분석·시험 시나리오 |
| O | interaction capability/operability, reliability, compatibility 등 | 운영 정책, 환경 제약, 운용 기능 |
| PE | performance efficiency/time behaviour, resource utilization, capacity | 품질의 측정 조건 |
| PO | flexibility/adaptability, installability, replaceability | 환경/플랫폼 제약 |
| SC | flexibility/scalability, performance efficiency/capacity | 증가한 부하에 대한 요구 |
| SE | security 하위 속성 | 보안 기능, 위협, 절차, 제약 |
| US | interaction capability 하위 속성, 25019 usability | 제품 속성인지 사용 결과인지 |

근거: https://zenodo.org/records/268542 ; https://www.iso.org/standard/78176.html ; https://standards.iteh.ai/catalog/standards/iso/8c5bd63e-9e67-4b55-90e3-8cb2b10a2030/iso-iec-25010-2023 ; https://www.iso.org/standard/78177.html

2023판에서 security/resistance, flexibility/scalability, safety 등을 새로 검토해야 한다. 기존 2011 usability/accessibility를 2023 inclusivity 및 user assistance로 분리한 관계는 하나의 동치 URI로 치환할 수 없다. 영어 동일 표기 역시 개정 정의를 재검토한다. PROMISE의 Legal을 ISO 제품 보안이라고 자동 변환해서는 안 된다.
출처: https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/gso-iso-iec-25010-2025-en.html ; https://standards.iteh.ai/catalog/standards/iso/8c5bd63e-9e67-4b55-90e3-8cb2b10a2030/iso-iec-25010-2023 ; https://link.springer.com/article/10.1007/s00766-026-00479-4

### 6.3 모델 기반 분류의 실패 요인과 운영 대응

| 실패 요인 | 대응(우리 제안) | 근거 |
|---|---|---|
| 학습에서 본 프로젝트 문체와 새 프로젝트 문체가 다름 | 프로젝트/시간별 홀드아웃, 한국어 원문 및 대화 문맥 평가 | https://davidedellanna.com/publications/2019_RE/RE19_Dalpiaz.pdf ; https://link.springer.com/article/10.1007/s10664-022-10243-1 |
| 라벨 불균형 | 클래스별 support, recall, precision, F2를 보고. 희소 클래스 시험 추가; 합성 데이터와 실제 테스트를 분리 | https://publikationen.bibliothek.kit.edu/1000124657/123964583 |
| 배타적 라벨의 정답 불일치 | 다중 라벨, 독립 검토 및 이견 보존 | https://davidedellanna.com/publications/2019_RE/RE19_Dalpiaz.pdf ; https://link.springer.com/article/10.1007/s00766-026-00479-4 |
| 장기 사용 공개 데이터의 학습 오염 | 시간 이후 생성된 비공개 평가 사례, 의미 보존 변형, 유사 문장 제거. 변형만으로 오염 배제 불가 | https://link.springer.com/article/10.1007/s00766-026-00479-4 |
| 정답 레이블이 최신 요구·분류 의미를 반영하지 않음 | taxonomyVersion 및 requirementRevision을 분리; 재검토 요청 생성 | https://www.iso.org/standard/35733.html ; https://www.iso.org/standard/78176.html |
| 문장 분류 정확도가 높아도 미기록 요구사항은 입력되지 않음 | 위험·설계 변경·테스트 결과·대화에서 누락 후보 탐색 | https://homepages.uc.edu/~niunn/courses/RE-refs/Huang-REJ07.pdf ; https://link.springer.com/article/10.1007/s00766-026-00479-4 |
| 라벨을 붙이는 사람이 곧 품질 합격 판정자 | 후보 분류·요구 승인·시험 결과·채택 판정을 분리 | https://www.iso.org/standard/72116.html ; https://www.iso.org/standard/78176.html |

## 7. 요구사항 그래프에 적용할 버전형 품질 어휘

### 7.1 개념 스킴과 분류 판정 노드

[우리 제안] 기존 저장소의 URI 정책을 확인하지 않았으므로 아래는 예시 네임스페이스 및 ID다. 다음 스킴은 서로 분리한다. URI는 실 서비스 도메인이나 기존 namespace로 교체할 수 있다.

| 스킴 ID | 개념 | 운영 |
|---|---|---|
| req-kind/v1 | FUNCTION, QUALITY, CONSTRAINT, PROCESS, PROJECT | 원자 요구사항에 종류 부여; 관심사는 별도 |
| iso25010/2011/product | 8+31개 개념 | 동결, 과거 레코드 해석 전용 |
| iso25010/2023/product | 9+40개 개념 | 새 제품 QR의 기본 |
| iso25010/2011/in-use | 5+9개 개념 | 동결 |
| iso25019/2023/in-use | 3+10개 개념 | 사용자·서비스 결과 평가 |
| promise-nfr/v1 | F,A,FT,L,LF,MN,O,PE,PO,SC,SE,US | 벤치마크 원 라벨 |
| local-concern/v1 | TRACEABILITY, DESIGN_CODE_ALIGNMENT, REVIEW_INDEPENDENCE, FACT_COMPLETENESS, GLOSSARY_CONSISTENCY, AGENT_ASSISTANCE 등 | 우리 관심사; ISO 항목과 별도 관계 |
| representation/v1 | BEHAVIOURAL, QUANTITATIVE, QUALITATIVE, PRESCRIPTIVE | 복수 가능 |
| satisfaction/v1 | HARD, SOFT, TBD | 품질의 중요도와 만족 기준을 구분 |

2011 사용 품질 하위 특성 9개는 표 2.4에서 4+3+2로 합산한 수치. 나머지도 해당 특성 목록에서 합산한 것이다.
근거: https://www.iso.org/standard/35733.html ; https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/78177.html ; https://zenodo.org/records/268542 ; https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/3WCSQ2005.pdf

W3C SKOS Recommendation (2009)은 concept scheme, preferred/alternative label, broader/narrower 및 스킴 간 매핑 관계를 제공한다. exactMatch는 전이적이며 closeMatch는 전이적이지 않다. skos:exactMatch는 개념을 무조건 같은 RDF 개체로 합치는 owl:sameAs와 다르다. 개정판 매핑의 기본은 후보/closeMatch 또는 관련관계이며 검토 전 동치 추론을 금한다. 다대다 매핑에는 근거 및 승인 상태가 필요하다.
출처: https://www.w3.org/TR/skos-reference/

~~~turtle
@prefix ex: <https://example.invalid/req/> .
@prefix q23: <https://example.invalid/vocab/iso25010/2023/product/> .
@prefix q11: <https://example.invalid/vocab/iso25010/2011/product/> .
@prefix qu23: <https://example.invalid/vocab/iso25019/2023/in-use/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix dct: <http://purl.org/dc/terms/> .

q23:scheme a skos:ConceptScheme ;
  dct:source <https://www.iso.org/standard/78176.html> ;
  ex:edition "2023" .
q23:performance-efficiency a skos:Concept ;
  skos:inScheme q23:scheme ;
  skos:prefLabel "Performance efficiency"@en, "성능 효율성"@ko .
q23:time-behaviour a skos:Concept ;
  skos:inScheme q23:scheme ;
  skos:broader q23:performance-efficiency ;
  skos:prefLabel "Time behaviour"@en, "시간 동작 특성"@ko .
q11:usability skos:closeMatch q23:interaction-capability .
# 위 closeMatch는 예시 후보; 확정 여부는 별도 MappingAssessment에 기록.
ex:classification-QR17-v1 a ex:ClassificationAssessment ;
  ex:classifiedRevision ex:QR17-r1 ;
  ex:assignedConcept q23:time-behaviour ;
  ex:taxonomyVersion q23:scheme ;
  ex:assessmentStatus ex:Proposed ;
  ex:classifiedBy ex:AgentA ;
  ex:evidence ex:Evidence17 .
~~~

실제 전체 스킴에는 각 영문 명칭, 승인된 한국어 표제, 정의 설명, 출처 URI·판본·절, 상위 URI, 이전/후속 URI, 개정 사유, 도입일과 폐기일을 포함한다. 레이블 문자열과 URI는 구분한다. 약한 에이전트는 용어집의 URI 선택 목록과 별칭을 제공받고, 없으면 신규 용어를 제안할 수 있지만 임의의 URI를 정식 용어로 등록하지 못하게 한다.
근거: https://www.w3.org/TR/skos-reference/

### 7.2 그래프의 노드와 관계

| 노드 종류 | 핵심 필드 및 연결(제안) |
|---|---|
| Utterance | 원문, 발화자, 문맥 ID, timestamp, source |
| RequirementRevision | 안정적 requirementId, revision, kind, target, status, derivedFrom |
| QualityGoal/Concern | 목표, 적용 범위, 위험, 정제 관계 |
| ClassificationAssessment | requirementRevision, concept URI, taxonomyVersion, 분류자, 근거, confidence, 판정, 시각 |
| QualityScenario/MetricSpec | 6개 시나리오 요소 및 단위·분모·연산자·기준·기간 |
| DecisionRevision | 결정 사유, 대안, 제약, 목표 기여, 판정자 |
| DesignPieceRevision/ChecklistItem | 설계 조각의 사실과 검증 의무, 현재 버전 |
| CodeChange/CodeArtifact | 커밋 SHA, 경로 또는 안정적 심볼 ID, 구현 대상 관계 |
| TestSpec/TestRun | 시험 정의 버전, 대상 변경 SHA, 환경, 데이터/seed, 결과, 로그 근거 |
| AdoptionVerdict | 현재 대상 요구사항·결정·변경·시험의 참조와 판정자, 사유 |
| Evidence/ObservedFact | 출처 URL/파일 해시/측정/원문 span, 증거 버전 |
| Gap/Question | 필수 슬롯 또는 관심사 누락 후보, 근거, 해결 방법, 상태 |

관계 방향의 예:

~~~text
Utterance <-derivedFrom- RequirementRevision
RequirementRevision -addresses-> Concern
RequirementRevision -hasClassification-> ClassificationAssessment
ClassificationAssessment -assignedConcept-> QualityConcept
RequirementRevision -hasScenario-> QualityScenario
QualityGoal -refinedInto-> RequirementRevision
RequirementRevision -constrains-> DecisionRevision
DecisionRevision -realizes-> RequirementRevision
DesignPieceRevision -documents-> DecisionRevision
CodeChange -implements-> DesignPieceRevision
TestSpec -verifies-> RequirementRevision
TestRun -executes-> TestSpec
TestRun -testsChange-> CodeChange
AdoptionVerdict -usesEvidence-> TestRun
AdoptionVerdict -rulesOn-> RequirementRevision
Concern -appliesTo-> Artifact/Component/Workflow
~~~

W3C PROV-O Recommendation (2013)의 Entity, Activity, Agent 및 wasDerivedFrom, wasGeneratedBy, wasAssociatedWith 등의 출처 관계를 활용할 수 있다. 이 프로젝트에 필요한 implements/verifies/rulesOn 같은 도메인 술어는 자체 정의한다. 동일 provenance가 존재한다고 자동으로 논리적 실현이나 시험 통과를 의미하지 않는다.
출처: https://www.w3.org/TR/prov-o/

### 7.3 named graph 분리와 버전·판정 통제

[우리 제안] 다음 named graph 구성을 검토한다. 실제 기존 그래프명을 수정하는 작업은 이 보고서 범위 밖이다.

| 이름 예 | 목적 | 쓰기 주체 |
|---|---|---|
| urn:graph:schema:re:v1 | TBox/RBox, 관계/형상 규칙 | 스키마 관리 역할 |
| urn:graph:vocab:iso25010:2023 | 판본 고정 어휘 | 용어 관리 역할 |
| urn:graph:req:baseline:B | 승인된 요구사항 버전 | 승인된 동기화 작업 |
| urn:graph:candidates:task:T | 에이전트 추출·분류·누락 후보 | 작업 에이전트 |
| urn:graph:design:baseline:B | 결정·설계 조각의 버전 | 설계 동기화 작업 |
| urn:graph:implementation:commit:C | 코드 및 시험 근거 | CI/동기화 작업 |
| urn:graph:verdict:baseline:B | 채택 판정 및 증거 | 독립 검토 및 인간 판정 |
| urn:graph:mapping:reviewed:v1 | 판본 간 개념 대응 | 용어 검토 역할 |

Named graph는 의미상 분리 수단이지 그 자체로 보안·인가를 제공한다는 보장이 없다. 승인된 그래프에 후보 에이전트가 직접 쓰지 않도록 서버 권한과 변경 절차를 별도로 구현해야 한다. 작성·검토의 독립성은 사용자 정책이므로 여기서는 규범으로 취급하되 실제 계정 분리 및 강제 메커니즘의 존재는 not found.
근거: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ ; https://www.iso.org/standard/78176.html

### 7.4 갭 채움의 기계적 규칙

W3C SHACL Recommendation (2017)은 RDF 데이터 그래프를 shapes 그래프에 정의된 제약과 대조해 검증하는 언어다. minCount는 필수 슬롯의 존재 확인에 활용하고, SPARQL 기반 검증으로 복합 조건을 검사할 수 있다. SHACL의 구조 검증 통과와 요구사항의 의미적 완전성/제품 합격은 별개다.
출처: https://www.w3.org/TR/shacl/

[우리 제안] 아래는 최소 QR 준비 상태 검증 shape 예시. AdoptedQualityRequirement는 시험 가능한 QR 채택 대상으로 정한 클래스이며 softgoal에는 적용하지 않는다.

~~~turtle
@prefix ex: <https://example.invalid/req/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .

ex:AdoptedQRShape a sh:NodeShape ;
  sh:targetClass ex:AdoptedQualityRequirement ;
  sh:property [ sh:path ex:hasScenario ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:hasApprovedClassification ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:verificationMethod ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:derivedFrom ; sh:minCount 1 ] .
ex:ScenarioShape a sh:NodeShape ;
  sh:targetClass ex:QualityScenario ;
  sh:property [ sh:path ex:stimulusSource ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:stimulus ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:environment ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:target ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:response ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:responseMeasure ; sh:minCount 1 ] .
~~~

추가 실행 규칙: classification의 스킴 판본·검토 상태, metric의 단위/연산자/분모/기준, TBD 금지, source의 실제 존재, 현재 revision, 시험의 환경과 SHA 일치, 승인자와 작성자 집합의 교집합 없음. shape 결과의 focus node 및 path에 근거하여 Gap 노드를 생성한다. 빈칸에 대한 답을 찾는 검색과 승인된 값을 쓰는 행위를 분리한다. SHACL 규칙 예시가 실제 제품에 배치된 것은 아니며 추가 룰은 구현·테스트 대상이다.

## 8. 품질 커버리지 매트릭스 및 검증 척도

### 8.1 품질 분류 × 대상 매트릭스

각 셀은 해당 품질 특성과 대상의 적용성 검토 의무다. S=적용 후보(시나리오 필요), R=위험·문맥에 따라 검토 필요, N/A는 승인된 비적용 근거가 있는 경우만 사용한다. 아래 표는 모두 초기 후보이며 실제 평가 결과가 아니다. 예를 들어 Safety는 소프트웨어가 실제 설비 제어에 연결되는지에 따라 중요도가 달라진다.

| ISO 25010:2023 특성 | 요청·요구 | 결정·설계 | 코드 동기화 | 시험·채택 | 사용자 화면 | 초기 확인할 항목 |
|---|---|---|---|---|---|---|
| Functional suitability | S | S | S | S | S | 누락, 올바른 연결·판정 |
| Performance efficiency | R | R | S | S | S | 처리량, 응답시간, 자원 |
| Compatibility | R | S | S | S | R | 데이터 교환 의미 및 공존 |
| Interaction capability | R | R | R | S | S | 오류 예방 및 자체 설명 |
| Reliability | R | S | S | S | S | 장애, 중복, 복구 |
| Security | S | S | S | S | S | 인가, 무결성, 책임 추적 |
| Maintainability | S | S | S | S | R | 변경 영향, 시험 가능성 |
| Flexibility | R | S | S | S | R | 어댑터 교체, 용량 확장 |
| Safety | R | R | R | R | R | 실제 위해 관련 맥락 식별 |

근거(품질 차원의 출처): https://www.iso.org/standard/78176.html ; https://standards.iteh.ai/catalog/standards/iso/8c5bd63e-9e67-4b55-90e3-8cb2b10a2030/iso-iec-25010-2023

사용 품질은 별도의 매트릭스로 관리한다.

| ISO 25019:2023 | 이해관계자·맥락 예 | 측정 후보 |
|---|---|---|
| Beneficialness | 최종 검토자, 설계 조각 변경 채택 작업 | 올바른 판단 완료율, 완료 시간, 만족도, 접근성 |
| Freedom from risk | 프로젝트 소유자, 변경으로 인한 경제·운영 위험 | 잘못된 승인으로 인한 재작업 비용/사건, 위험 완화 조치 |
| Acceptability | 최종 검토자, 설명과 근거를 검증하는 작업 | 근거 검증 성공, 규칙 준수 확인, 사용 경험 축적 |

근거: https://www.iso.org/standard/78177.html ; https://standards.iteh.ai/catalog/standards/iso/159fa037-06dd-4465-9341-b31c8ffb3dc6/iso-iec-25019-2023

### 8.2 상태 판정 및 분모: 보고서 길이가 아니라 알려진 의무

[우리 제안] baseline b에 대해 검토 의무 O_b를 정의한다. 각 원소 o=(대상 ID, 품질 개념 URI, 적용 문맥 ID, 요구/위험/정책 출처 ID)이며 중복 제거한다. 상위·하위 특성을 동일 의무로 중복 집계하지 않고 승인된 granularity로 동결한다. 상태는 서로 배타적으로 UNKNOWN(적용성 미판정), NA(근거 승인), GAP(적용되나 미정의), SPECIFIED(요구 및 측정 기준 존재), DESIGNED(설계 경로 존재), IMPLEMENTED(현재 코드 연결), VERIFIED(유효한 시험 완료 및 충족), FAILED, STALE, WAIVED(한시적 승인 예외) 등으로 기록한다. 별도로 실제 각 단계 통과 플래그를 저장한다. NA 또는 면제는 VERIFIED가 아니다.

$$
C_{review}=\frac{|O_b\setminus O_{unknown}|}{|O_b|},\qquad
C_{spec}=\frac{|\{o\in A_b: spec(o)=1\}|}{|A_b|}.
$$

O_unknown은 적용 여부 미판정 의무 집합, A_b는 적용성이 승인된 의무 집합(NA 제외, 면제는 적용 의무로 유지). spec(o)=1은 승인 요구와 시나리오 또는 해당 요구 타입의 검증 기준이 갖추어진 경우. unknown이 많으면 C_spec이 높아도 검토 완전성은 낮다.

$$
C_{design}=\frac{\sum_{o\in A_b} design(o)}{|A_b|},\quad
C_{verify}=\frac{\sum_{o\in A_b} verified(o)}{|A_b|},\quad
C_{pass}=\frac{\sum_{o\in A_b} passed(o)}{|A_b|}.
$$

design(o)=1은 현재 요구·결정·설계 연결과 관련 의무가 유효; verified(o)=1은 현재 요구·코드·시험 정의·환경에 맞는 유효한 시험 또는 검토의 최종 결과가 존재(FAIL도 포함); passed(o)=1은 verified(o)=1이며 결과가 PASS. 별도 판정 조건이 필요하면 모든 필수 시험이 충족되도록 정의한다. 분모가 0이면 not applicable로 표시하고 100%로 보고하지 않는다. hard 요구의 FAIL 또는 미확인은 평균으로 숨기지 않는다. 모든 수식은 프로젝트 제안이며 ISO 지정 커버리지 공식은 아니다.
근거: https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/72116.html ; https://www.w3.org/TR/shacl/

사실 완전성은 독립 기준으로 둔다. F_known(b)는 요구사항·결정·설계·코드·시험에서 독립 검토로 확인된 문서화 필수 사실의 집합이다. 문장 개수가 아닌 canonical fact ID와 허용된 근거로 각 사실의 기록 여부를 판단한다.

$$
C_{facts}=\frac{|\{f\in F_{known}(b):documented(f,b)\land supported(f,b)\}|}{|F_{known}(b)|}.
$$

documented는 승인된 현재 산출물에 사실이 기록됐는가, supported는 승인된 근거와 연결되는가를 나타낸다. 사실 집합 자체가 불완전할 수 있으므로 이 지표는 알려진 사실의 충족률이지 세상의 모든 사실에 대한 완전성이 아니다. 별도로 후보 누락 목록 및 unresolved count를 보고한다. 같은 제작자가 분자·분모를 모두 정하고 승인하지 못하게 한다. 이 지표의 실증된 임계값: not found.

### 8.3 요구사항→결정→설계→코드→시험의 정확한 경로

기존 문자열 매칭 대신 typed relation 및 current revision을 조건으로 삼는다. 예시의 관계는 위 7.2절의 방향을 그대로 따른다. baseline, commit, test context, 요구 revision, 시험 정의 revision을 일치시킨다. 단순한 그래프 도달가능성은 잘못된 엣지나 버전의 혼합을 막지 못하므로 적법한 경로의 정의를 둔다.

~~~sparql
PREFIX ex: <https://example.invalid/req/>
SELECT DISTINCT ?r WHERE {
  GRAPH <urn:graph:req:baseline:B> {
    ?r a ex:RequirementRevision ; ex:status ex:Adopted .
  }
  FILTER NOT EXISTS {
    GRAPH <urn:graph:design:baseline:B> {
      ?d ex:realizes ?r .
      ?p ex:documents ?d .
    }
    GRAPH <urn:graph:implementation:commit:C> {
      ?c ex:implements ?p ; ex:commitSha "C" .
      ?t ex:verifies ?r .
      ?run ex:executes ?t ; ex:testsChange ?c ;
           ex:result ex:Pass .
    }
    GRAPH <urn:graph:verdict:baseline:B> {
      ?v ex:rulesOn ?r ; ex:usesEvidence ?run ;
         ex:status ex:Adopted .
    }
  }
}
~~~

이는 설명용 SPARQL 쿼리로, 현재 요구사항 중 적어도 하나의 예시 채택 경로가 없는 것들을 찾는다. 실제 실행 전 B/C를 고정한 baseline/commit에 바인딩하며, 다수 의무 전체 충족, 시험 최신성, 출처 신뢰, 작성자/승인자 분리, 테스트 스킵 여부, 독립 승인 등의 추가 조건이 필요하다. 실제 저장소에서 실행 검증하지 않았다. 다수 의무의 AND 조건은 모든 필수 의무에 대한 NOT EXISTS anti-join 등으로 구현해야 한다. 경로 존재는 시험의 의미적 타당성에 대한 증명은 아니다.
근거: https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/

추적성 지표(우리 제안):

$$
C_{trace}=\frac{|\{r\in R_b:\forall o\in Obligations(r),validPath(o,b)\}|}{|R_b|}.
$$

R_b는 검증 의무가 있는 승인 요구 revision 집합, Obligations(r)는 요구별 필수 의무 집합(비어 있으면 명세 갭), validPath는 해당 의무의 현재 버전, typed edge, 시험 근거, 승인 근거가 모두 일치할 때 참. 분모의 제외와 의무의 중복 제거 기준을 사전에 합의한다.

### 8.4 예시 수용 지표의 정의

아래 모든 지표와 단위·조건은 우리 시스템의 제안이다. 실제 승인 수치/현 운영 측정치 not found. 일반적인 품질 모델과 SEI 응답 척도의 측정·합격 기준 작성법을 적용한다.
근거: https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/72116.html ; https://insights.sei.cmu.edu/documents/1286/2020_005_001_637385.pdf

| ID 및 품질 | 정의/단위 | 합격 조건 후보와 시험 |
|---|---|---|
| M-LATENCY / time behaviour | p95(L)=L_(ceil(0.95n)) (초); L은 동일 부하에서 시도별 지연을 오름차순 정렬, n은 유효 시도 수 | ≤T; 타임아웃·오류는 별도 비율 및 처리 규칙, 성공 요청만으로 지연을 숨기지 않음 |
| M-SYNC / functional correctness, reliability | D=t_graph_visible−t_commit (초), 버전이 관찰 가능해진 시각에서 커밋 시각 차감 | 합의된 D 한도; 실패 및 미동기화 작업을 별도 계수; 동일 시계 기준 |
| M-LINK / functional correctness | 잘못 연결된 edge 수 / 검토한 edge 수; 누락 edge 수 / 독립 기준 필수 edge 수 | 별도 상한; 원문·설계·코드와 독립 비교 |
| M-STALE / maintainability 및 correctness | 현재 기준 revision과 맞지 않는 필수 연결 수 / 검토한 필수 연결 수 | 필수 연결 stale 0을 제안; 검토 범위와 예외 기록 |
| M-AUTH / security | 작성자 포함 주체가 직접 또는 우회 승인에 성공한 횟수 / 실행한 금지 승인 시도 수 | 유효한 금지 시험에서 위반 0건 제안; 시험 범위는 별도 |
| M-AVAIL / availability | 합의된 서비스 관측 기간 내 가용 시간 / 서비스 제공 의무 시간 | A_min 이상; 계획 중단 정책 명시 |
| M-RECOVER / recoverability | 장애 후 복구 소요 초, 복구 후 불일치 수 | 합의된 RTO 및 데이터 손실 허용 기준; 복구 전후 해시 및 의미 검증 |
| M-FACT / 문서 품질 | 위 C_facts (무차원) | 알려진 필수 사실 누락 0 제안; 독립 사실 목록 |
| M-GLOSS / 용어 정책 | 미해결 canonical URI 참조 수 / 검사된 용어 참조 수 | 미해결·오매핑을 별도 계수 |
| M-HUMAN / quality-in-use/usability | 올바른 채택 판정 과업 수 / 지정 과업 수; 완료시간 초/과업; 검토자 만족 | 명시적 사용 맥락 및 정답 판정표, 기준선 대비 시험 |
| M-AGENT / 실무 탐지 성능 | 실제 누락 후보 중 올바르게 제시한 수/확인된 누락 수; 채워진 슬롯의 오류 수/채운 슬롯 수 | 모델별, 작업별 검증; 판단 보류율과 인간 수정량 포함 |

RTO는 합의된 복구 시간 목표. 서비스 제공 의무 시간은 사전 정의한 분모. 값이 0인 분모는 N/A. T, A_min은 별도로 승인해야 할 임계값. percentile 순위 공식은 본 보고서에서 고정한 nearest-rank 방식이며 다른 계산법과 비교 시 명시한다.

## 9. 인간 최종 판정 방식의 도입 절차

[우리 제안] 사용자 요구를 매 단계 사람에게 반복 질문하는 구조가 아니라, 에이전트가 작업을 진행하면서 명확한 근거와 불확실성을 쌓고, 결정권자가 필요한 시점에 판단하는 방식으로 구현한다. 단, 이미 정해진 hard constraint 위반을 최종까지 숨겨서는 안 된다.

| 단계 | 자동 처리 | 사람/독립 검토의 권한 |
|---|---|---|
| 1. 요청 해석 | 원문 보존, 후보 종류 및 품질 태그, 누락 후보 | 중요한 의도 및 기준 결정 |
| 2. 요구 정제 | 원자 절 분해, 시나리오·척도 필드 채우기, 출처 검사 | 수용 기준 또는 예외 채택 |
| 3. 설계 | 목표 분해, 대안 기여·충돌, 결정/설계 조각 연결 | 승인된 제약에 맞는 대안 선택 |
| 4. 구현·동기화 | SHA와 현재 경로 업데이트, 영향 분석 및 stale 검출 | 직접 작성자가 자신을 승인할 수 없음 |
| 5. 시험 | 명세 및 환경 고정, 독립 재검토, 실패/누락 표시 | 현재 버전 근거·잔여 위험 판정 |
| 6. 채택 | 보고서에 알려진 사실, 결격·불확실·경로를 표시 | 최종 채택/반려/보류 |
| 7. 변경 관리 | 표준판·용어·요구·테스트 개정 시 영향 대상 재판정 후보 생성 | 과거 기준 보존, 새 기준선 승인 |

기계적으로 채울 수 있는 내용: 정규화된 URI, 기존 승인된 용어, 이미 확인된 날짜/해시, 해당되는 템플릿과 shape 오류, 연결 가능한 기존 근거 후보. 기계적으로 확정하면 안 되는 내용: 사용자의 미확인 의도, 존재하지 않는 성능 한도, 법규 적용성, 증거 없는 시험 PASS, 근거 없는 NA/면제 및 승인. 이 구분이 없으면 낮은 역량 에이전트가 문서 길이를 늘리면서 실제 갭을 덮을 수 있다.
근거: https://www.iso.org/standard/72089.html ; https://www.iso.org/standard/72116.html ; https://www.w3.org/TR/shacl/ ; https://link.springer.com/article/10.1007/s00766-026-00479-4

### 9.1 파일럿 검증 계획 및 채택 판정 계약

먼저 동일한 동결 요청·설계·코드·시험 사례에서 두 방식(현 분류/새 다축 분류)을 비교한다. 개발 에이전트와 별도 검토자가 정답 후보를 독립 주석하고 차이를 합의한다. 요구 종류와 품질 라벨, 실제 누락, 검증 기준 유무, 잘못된 링크, 잘못된 채택을 독립 결과로 기록한다. 현재 방식 대비 추가로 발견한 확인된 누락 수, 오탐 후보 수, 검토 시간, 수정 시간, 채택 오류, 미확인 수를 보고한다. 독립 프로젝트 및 시간 구간으로 분리하고 같은 요청의 변형이 서로 다른 split에 섞이지 않게 한다. 동일 사례에 대한 짝 비교에서 차이 d_i = M_new,i−M_old,i, 평균 차이 = Σd_i/n (n은 쌍 수)로 산출할 수 있으나 개선 방향은 지표별로 정의한다. 통계적 불확실성과 실무상 최소 개선 기준은 별도 판정 계약으로 정한다.
근거: https://link.springer.com/article/10.1007/s10664-022-10243-1 ; https://link.springer.com/article/10.1007/s00766-026-00479-4

채택 규칙 후보: 구조 검증 통과, hard requirement 위반 없음, 승인자 분리, 새 중요 품질 갭 미해결 없음, 현재 버전에 맞는 근거, 필수 품질 시나리오 통과, 위험한 자동 판정의 증가 없음. 수치 기준은 파일럿 전에 소유자가 정한다. 기준을 만족하지 못하면 보류하고 원인을 기록한다. 이 연구 자체는 실제 그래프 또는 시뮬레이터 코드를 변경하거나 실험한 것이 아니다.

## 10. 근거의 한계 및 미확인 사항

- ISO 공식 공개 초록과 유통기관 프리뷰로 확인한 특성 명칭을 사용했지만, 모든 규범 문장의 정확한 공식 한국어 번역 및 유료 전문 조항 검증: not found.
- Zenodo 원본 tar를 직접 재계산한 라벨별 카운트: not found. 원 데이터 게시자 메타데이터와 NoRBERT Table I의 수를 이용했다.
- 2026 논문 전체 및 복제 패키지 실행 확인: not found. 검색 색인에 노출된 저자 원문 결과를 근거로 사용했으며 직접 열기 실패를 명시한다.
- 본 연구의 사용자 사례에서 FR/QR/CON/PROC 비율, 실제 품질 요구 누락률, 분류 정확도, 사용자별 적정 성능 한도, 비용 편익, 인간 최종 승인 방식의 장기 실증 결과: not found.
- 다축 분류와 버전형 그래프가 요구사항 품질을 향상할 가능성을 뒷받침하는 표준과 방법론은 찾았지만 이 조합이 우리 규모와 한국어 대화형 개발 환경에서 최적임을 입증하는 비교 연구: not found.
- 분류 및 커버리지 제안에서 결정한 상태명, URI, 매트릭스 초기 후보, 수식의 분모, 검증 규칙은 설계 초안이다. 이미 운영되는 기존 스키마와의 호환성을 확인하기 전 자동으로 마이그레이션해서는 안 된다.

## 11. 최종 권고 → 근거 URL 매핑

| ID | 우리 시스템에 대한 권고 | 근거의 성격 | 근거 URL |
|---|---|---|---|
| R017-01 | FR/QR/CON/PROC/PROJ 종류를 독립 관리하고 횡단 관심사는 적용 범위로 관리 | 방법론/표준 용어 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://files.ifi.uzh.ch/rerg/amadeus/publications/papers/RE07_Glinz.pdf ; https://www.panda.sys.t.u-tokyo.ac.jp/kushiro/ReferencePaper/Requirements%20engineering/01048526.pdf |
| R017-02 | 제품 품질 2023판 9개/40개로 스킴 구축; 2011판은 동결 | 표준 | https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/35733.html ; https://standards.iteh.ai/catalog/standards/iso/8c5bd63e-9e67-4b55-90e3-8cb2b10a2030/iso-iec-25010-2023 |
| R017-03 | 사용 품질 25019:2023을 별도로 구축, 맥락·이해관계자 명시 | 표준 | https://www.iso.org/standard/78177.html ; https://standards.iteh.ai/catalog/standards/iso/159fa037-06dd-4465-9341-b31c8ffb3dc6/iso-iec-25019-2023 |
| R017-04 | 기능·품질 혼합 요구를 분해하되 다중 라벨을 보존 | 산업 사례/재라벨 실험 | https://arxiv.org/abs/1611.08868 ; https://davidedellanna.com/publications/2019_RE/RE19_Dalpiaz.pdf ; https://publikationen.bibliothek.kit.edu/1000124657/123964583 |
| R017-05 | PROMISE 원 스킴 및 데이터셋 버전 별도 저장; ISO 변환은 후보 | 원 데이터/표준 개정 | https://zenodo.org/records/268542 ; https://www.iso.org/standard/78176.html ; https://link.springer.com/article/10.1007/s00766-026-00479-4 |
| R017-06 | 목표 분해·기여·충돌·대안을 그래프에 기록 | 고전 NFR 방법/온톨로지 모델 | https://www.cse.msu.edu/~cse870/Materials/GoalModeling/IEEEXplore-NFR-92.pdf ; https://ieeexplore.ieee.org/abstract/document/6912271 |
| R017-07 | 품질 속성 시나리오 여섯 요소 및 척도·한도·단위·분모 필수화 | SEI 방법/품질 요구 프레임워크 | https://insights.sei.cmu.edu/documents/2993/2004_017_001_22862.pdf ; https://insights.sei.cmu.edu/documents/1286/2020_005_001_637385.pdf ; https://www.iso.org/standard/72116.html |
| R017-08 | 숨은 관심사를 대화·설계·코드·시험에서 후보로 탐색; 확인 없이 승인 금지 | 원 논문 및 2026 후속 | https://homepages.uc.edu/~niunn/courses/RE-refs/Huang-REJ07.pdf ; https://link.springer.com/article/10.1007/s00766-026-00479-4 |
| R017-09 | 분류 성능은 미지 작업·시간별 분리, per-class support 및 F2/오탐·누락·검토 시간 보고 | 분류기 실험/재현 | https://publikationen.bibliothek.kit.edu/1000124657/123964583 ; https://link.springer.com/article/10.1007/s10664-022-10243-1 ; https://link.springer.com/article/10.1007/s00766-026-00479-4 |
| R017-10 | 용어 URI·판본·근거·매핑 승인 보존; 무분별한 동치 매핑 금지 | W3C 표준/ISO 개정 | https://www.w3.org/TR/skos-reference/ ; https://www.iso.org/standard/35733.html ; https://www.iso.org/standard/78176.html |
| R017-11 | 스키마·후보·현재 요구·설계·시험·채택 named graph 분리와 typed path 검증 | W3C 표준에 기초한 구현 제안 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/shacl/ |
| R017-12 | 품질 의무 매트릭스와 알려진 사실 커버리지; UNKNOWN/NA/WAIVED/PASS 분리 | 품질 모델 및 자체 지표 | https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/72116.html ; https://www.w3.org/TR/shacl/ |
| R017-13 | 작성자·검토자 분리, 현재 버전 증거 및 최종 인간 채택의 강제 | 사용자 정책, 독립 평가 관점 및 출처 모델 | https://www.iso.org/standard/72116.html ; https://www.w3.org/TR/prov-o/ |
| R017-14 | 약한 에이전트에게 shape 기반 갭과 근거 후보 제공; 모르는 값을 생성하지 않음 | 형상 검증 및 누락 탐색 방법 | https://www.w3.org/TR/shacl/ ; https://link.springer.com/article/10.1007/s00766-026-00479-4 |
| R017-15 | 동결 사례를 이용한 독립 재라벨 및 결과 중심 파일럿으로 채택 | 재현 연구/효과 미확인에 대한 대응 | https://link.springer.com/article/10.1007/s10664-022-10243-1 ; https://link.springer.com/article/10.1007/s00766-022-00373-9 ; https://link.springer.com/article/10.1007/s00766-026-00479-4 |
