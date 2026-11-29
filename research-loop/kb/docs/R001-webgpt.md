---
id: R001-webgpt
question_id: R001
domain: requirements-engineering
source: webgpt
title: 대화에서 검증 가능한 요구사항 도출
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #1 — 채팅 원문과 해석·확정된 요구사항을 분리해 출처가 살아 있는 요구사항 도출 절차를 마련한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R001 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R001 연구보고서 — 비정형 발화에서 근거가 보존되는 검증 가능 요구사항으로

조사일: 2026-11-29  
대상: 사람이 최종 판정을 맡고 여러 AI 에이전트가 설계·개발·시험을 수행하는 소규모 개발관리 시스템.  
연구 질문: 인터뷰 및 채팅의 발화를 어떻게 명시적이고 독립 검증 가능한 요구사항으로 바꾸되, 요구자의 의도를 몰래 만들어 내지 않을 것인가?

## 0. 요약 및 판정

**결론: 발화의 자동 요약기가 아니라 근거가 보존되는 요구사항 도출·확정 파이프라인을 구축해야 한다.**

원본 발화, 발화의 의미에 대한 후보 해석, 명시화한 요구사항, 설계 선택, 검증 기준, 요구자의 의미 확인, 구현 검증 결과, 최종 채택 판정을 서로 다른 객체로 보관한다. 원문에 없는 의미를 발견하는 활동 자체는 금지하지 않는다. 다만 그 의미를 질문·가정·제안·파생 요구사항으로 기록하고, 권한 있는 출처의 확인 또는 명시적인 위임 규칙 없이는 원문에 명시된 요구로 승격하지 않는다.

- **정립된 원칙(표준·권위 있는 지침):** IREB는 암묵적 바람을 명시적인 요구사항으로 전환하는 과정과 출처 식별, 갈등 해결을 가르친다. NASA는 이해관계자 기대와 기술 요구사항을 구분하고, 후자의 명료성·추적성·검증 가능성 및 가정의 확인을 요구한다. 출처: https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20AL/cpre_elicitation_syllabus_en_3.2.pdf ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/
- **실증 결과(해당 실험에 한정):** 최초 아이디어와 인터뷰 후의 요구사항은 크게 다를 수 있다. Ferrari 등(2022)의 연구에서는 보존율 30–38%, 기존 범주에서 새로운 내용으로 구체화된 비율 54–62%, 새로운 기능 범주 12–20%라는 각각의 95% 신뢰구간을 보고했다. 이는 정상적인 공동 창작의 가능성을 보여주지만, 새 내용 모두가 실제 요구자의 의도였다는 증명은 아니다. https://link.springer.com/article/10.1007/s00766-022-00383-7
- **실무 권고:** 개방형 탐색 → 구체 사례 → 반례·예외 → 중립적 재진술 → 독립 검토 → 묶음 확인의 순서로 진행한다. 이를 매 발화마다 의무적으로 사람이 승인하는 방식이 아니라, 미해결 쟁점만 최종 판정함에 올리는 방식으로 구현한다. 근거: https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf ; https://opus.lib.uts.edu.au/handle/10453/122408
- **논쟁적·미확립:** 모든 상황에서 가장 좋은 질문 순서, 모든 요구를 수집했다고 보장하는 종료 조건, 약한 AI 모델이 자동으로 의도를 정확히 복원한다는 보편적 성능 수치: not found. 그래프·제약 검사는 증거 누락과 상태 위반을 막는 장치이지 의미 정확성의 보증이 아니다.

핵심 설계는 다음 다섯 가지를 분리하는 것이다.

1. 증거가 존재한다.
2. 증거로부터 특정 해석을 제안할 수 있다.
3. 권한자가 그 해석을 확인했다.
4. 그 해석이 명시적이고 검증 가능한 요구사항으로 정식화되었다.
5. 특정 버전의 구현이 검증을 통과하고 채택되었다.

어느 단계도 다음 단계를 논리적으로 자동 보장하지 않는다. 위 구분은 프로젝트용 설계 제안이며, NASA의 요구사항 타당성 확인 및 검증 지침과 Gotel–Finkelstein의 명세 전후 추적성 구분에서 유도했다. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://discovery.ucl.ac.uk/749/1/2.2_rtprob.pdf

## 1. 조사 방법, 범위, 근거의 등급

딥리서치 도구 없이 일반 웹 검색으로 지정 자료와 저자 원문, 기관 저장소, 표준 공개 페이지를 탐색했다. 검색 범위: requirements elicitation interview, ambiguity, tacit knowledge, interview review, novice mistakes, interview effectiveness, analyst experience, prototype, requirements traceability, EARS, LLM clarification, RDF provenance, text annotation, SHACL. 문헌의 초록과 방법·결과·한계·표를 가능한 범위에서 대조했다. 체계적 문헌고찰의 사전 등록이나 모든 데이터베이스 검색을 수행한 것은 아니므로, 이 보고서를 전수 검색이나 메타분석으로 취급하지 않는다.

| 등급 | 의미 |
|---|---|
| S — 규범·지침 | 표준 또는 권위 있는 기관의 공개 정의·권고. 효과크기를 입증한 실험과는 다르다. |
| E — 직접 실증 | 요구사항공학 또는 소프트웨어 생성에 대한 관찰·통제실험·준실험. 결과는 해당 모집단과 과업에 한정한다. |
| X — 인접 분야 실증 | 질문·기억 등에 대한 실험. 전이 가능성은 가설이지 직접 RE 효과크기가 아니다. |
| P — 프로젝트 제안 | 아래 스키마, 상태, 코드, 수식, 운영 기준. 실제 팀 검증 전에는 확정된 사실이 아니다. |
| N — 미확인 | not found: 이번 조사에서 필요한 직접 자료 또는 수치를 확보하지 못했다. |

### 1.1 지정 출처 검증

| 지정 출처 | 확인 결과 |
|---|---|
| IREB Elicitation Syllabus v3.2: https://cockpit.ireb.org/media/pages/downloads/cpre-requirements-elicitation-syllabus/a411224bf5-1733311665/cpre_elicitation_syllabus_en_3.2.pdf | 직접 접속은 로그인으로 전환되었다. GASQ 배포 사본에서 표지와 본문을 확인했다. Anja Brand, Dominik Häußer, Kim Lauenroth, Hans van Loenhoud, Patrick Steiger, IREB, v3.2.0, 2024-06-18. https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20AL/cpre_elicitation_syllabus_en_3.2.pdf |
| Ferrari, Spoletini, Debnath, 2022, Requirements Engineering 27:489–519 | 공개 원문 열람. https://link.springer.com/article/10.1007/s00766-022-00383-7 |
| NASA Systems Engineering Handbook §4.2 | NASA 공식 HTML 열람. §4.1 및 Appendix C–E도 함께 확인. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/ ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |

가정(P): 현재 팀에는 발화·개발 기록·온톨로지·목적별 named graph를 저장할 수 있는 구조가 이미 있다고 전제한다. 실제 저장소의 기존 클래스 URI, 인증 체계, 상태 전이 코드와 맞물리는지는 이 연구에서 검사하지 않았다. 제안 URI와 상태명은 예시이며 기존 체계를 덮어쓰는 지시가 아니다. 사람이 최종 승인자라는 운영 원칙은 과제에서 제공된 전제다. 표본이 인간 학생 중심인 연구를 AI 에이전트 성능으로 환산하지 않는다.

## 2. 개념 정의와 경계

### 2.1 요구, 필요, 요구사항은 동의어가 아니다

IREB CPRE Glossary의 requirement는 이해관계자가 인지한 필요, 시스템이 갖춰야 할 능력 또는 속성, 그리고 이를 문서화한 표현이라는 세 가지 뜻을 수용한다. 따라서 본 보고서는 혼동을 피하려고 운영 데이터 모델에서는 셋을 분리한다. ISO/IEC/IEEE 29148:2018 공개 용어 정의 및 SEBoK의 stakeholder needs 설명도 필요와 설계 입력 요구사항을 연결하는 근거다. https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec-ieee%3A29148%3Aed-2%3Av1%3Aen ; https://sebokwiki.org/wiki/Stakeholder_Needs_and_Requirements

아래 한국어 정의는 원문을 그대로 번역한 표준 문구가 아니라, 출처의 개념을 반영해 프로젝트에서 사용할 수 있도록 정식화한 작업 정의(P)다. 특히 Request의 범위는 프로젝트 정의이며 단일한 보편 표준 정의는 not found.

| 개념 / 권장 클래스 | 작업 정의 | 구분 예 | 근거 |
|---|---|---|---|
| 이해관계자(Stakeholder) | 대상 시스템의 특성·결과에 이해관계 또는 권한이 있는 개인이나 조직 | 요청자, 사용자, 보안 담당, 운영자, 최종 승인자 | https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec-ieee%3A29148%3Aed-2%3Av1%3Aen |
| 발화(Utterance) | 특정 행위자가 특정 시점에 생산한 변경 불가능한 원문 기록 | 채팅 메시지 또는 인터뷰 전사본의 버전 | 프로젝트 정의; https://www.w3.org/TR/annotation-model/ |
| 요청(Request) | 발화 가운데 어떤 조치, 검토, 변경, 질문 또는 목표를 전달하는 것으로 식별된 언어 행위 | “판에 새로고침 붙여 줘” | 프로젝트 정의; https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20AL/cpre_elicitation_syllabus_en_3.2.pdf |
| 이해관계자 필요(StakeholderNeed) | 사용 맥락에서 이해관계자가 달성해야 할 목적 또는 필요로 하는 능력 | 최신 변경 결과를 확인할 수 있어야 한다 | https://sebokwiki.org/wiki/Stakeholder_Needs_and_Requirements ; https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/ |
| 요구사항(RequirementVersion) | 대상 시스템 또는 담당 주체에 부과할 명시적이고 검증 가능하도록 정식화된 의무·능력·제약의 버전 | 정해진 이벤트 후 기준 데이터의 상태를 표시해야 한다 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 가정(Assumption) | 해석이나 계획이 의존하지만 현재 사실 또는 합의로 확립되지 않은 명제 | “자동 갱신만 있으면 된다”라는 잠정 해석 | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 근거 이유(Rationale) | 왜 이 필요·요구사항·결정이 필요한지에 관한 설명 및 그 정당화의 참조 | 오래된 정보를 보고 승인하지 않기 위해서 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 출처(RequirementsSource) | 요구사항 도출에 쓰인 사람·문서·기존 시스템·관찰 등 | 메시지, 사용자 인터뷰, 승인된 정책, 실험 로그 | https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 출처 이력(SourceProvenance) | 어느 자료의 어떤 버전·구간이 어떤 활동·행위자를 거쳐 해당 기록의 생성에 쓰였는지의 이력 | U-42@1의 구간과 변환 활동 및 검토자의 식별자 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/annotation-model/ |
| 해석 후보(Interpretation) | 발화가 뜻할 수 있다고 제시된 명제. 아직 권한 있는 의미 확인과 구분됨 | 새로고침 버튼일 수도, 자동 갱신일 수도 있음 | 프로젝트 정의; https://doi.org/10.1007/s00766-016-0249-3 |
| 결정(Decision) | 명시한 쟁점에 대해 권한자가 특정 대안·범위·제약을 선택하거나 거절한 기록 | 버튼과 자동 갱신 중 선택, 요구 변경 승인 | 프로젝트 정의; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 검증 기준(AcceptanceCriterion) | 관측 입력·조건·기대 결과·합격 판정을 명시한 검사 가능한 명제 | 지정한 기준 버전의 상태와 표시 값이 일치함 | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 용어(Term) | 범위 내에서 단일 식별자로 관리하는 뜻과 허용 별칭의 기록 | adoption verdict와 단순 test pass를 구분 | https://cpre.ireb.org/en/downloads-and-resources/glossary |

의도 확인과 사실 확인을 구분한다. 사용자가 “이전에도 동작했어”라고 발화했다는 사실은 원본 메시지로 입증된다. 실제 이전 동작은 이전 버전 실행 로그·테스트·코드로 별도 확인해야 한다. 권한자가 “앞으로 그렇게 해 줘”라고 확인한 것은 새로운 규범을 확립할 수 있으나, 과거 사실의 진위를 소급해서 보장하지 않는다. 이것은 PROV의 출처 표현과 NASA의 검증 구분을 활용한 프로젝트 정책(P)이다. https://www.w3.org/TR/prov-o/ ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/

### 2.2 세 층의 검증

| 검사 | 질문 | 판정 산출물 |
|---|---|---|
| 요구사항 문장 검토(requirements verification) | 문장과 집합이 올바르게 구성되었는가? 모호성·충돌·빈칸이 있는가? | 품질 검사 결과, 미해결 사항 |
| 요구사항 타당성 확인(requirements validation) | 명시화한 것이 이해관계자의 필요와 합의된 범위를 제대로 반영하는가? | 의미 확인, 승인/수정/거절 |
| 제품 검증(product verification) | 특정 구현 버전이 해당 요구사항과 합격 기준을 만족하는가? | 테스트·분석·검사·시연의 결과 |

ISO/IEC/IEEE 29148:2018 §3.1.26의 requirements verification은 요구사항 자체의 well-formed 여부를 확인하는 뜻이다. NASA Appendix C–E는 요구사항 품질 점검과 제품 검증 매트릭스, 별도의 타당성 확인 계획을 구분한다. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec-ieee%3A29148%3Aed-2%3Av1%3Aen ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/

프로젝트에서는 이 세 판정 및 마지막 채택을 같은 done 필드에 압축하지 않는다. 구현 테스트가 성공해도 잘못 정식화된 요구사항을 검증했을 수 있다. 반대로 요구자의 의미가 분명해도 구현은 아직 실패할 수 있다.

## 3. 실증 연구: 질문·인터뷰·재검토는 얼마나 도움이 되는가

### 3.1 직접 연구 비교표

| 연구(저자·연도·발표처) | 표본/설계 | 관찰된 결과 | 한계 |
|---|---|---|---|
| Ferrari, Spoletini, Debnath (2022), Requirements Engineering 27:489–519. https://link.springer.com/article/10.1007/s00766-022-00383-7 | 분석가 역할 30명, 가상의 고객 인터뷰 후 user story 작성, 유사 앱 탐색 후 확장 | 최초 아이디어의 범주와 내용이 그대로 보존된 비율 30–38%, 기존 범주에서 구체화 54–62%, 새로운 범주 12–20% (95% 신뢰구간, §4.1.1) | 실제 정확도, 이해관계자 승인율, 현업 AI 효과크기는 측정하지 않음 |
| Ferrari, Spoletini, Gnesi (2016), Requirements Engineering. https://doi.org/10.1007/s00766-016-0249-3 ; 저자 원문 https://iris.cnr.it/retrieve/38ee790c-9c4e-4758-9aae-6c87ab3bde7f/prod_353983-doc_114973.pdf | 고객–분석가 인터뷰 34건 | 모호성을 해석 불명료, 복수 이해, 잘못된 의미 확정, 올바른 의미 확정으로 분류. 모호성이 암묵지 발견 계기가 될 수 있음 | 사례 기반 분류. 보편적 오류율이나 인과 효과가 아님 |
| Spoletini, Ferrari, Bano, Zowghi, Gnesi (2018), REFSQ, LNCS 10753:101–118. https://opus.lib.uts.edu.au/handle/10453/122408 ; 원문 https://iris.cnr.it/bitstream/20.500.14243/360679/1/prod_403399-doc_140432.pdf | 학생 42명, 인터뷰 녹음 및 분석가 자신의 재검토, 다른 검토자의 재검토 | 발견한 모호성 중 인터뷰 단계에서 32%, 재검토에서 68%가 발견된 것으로 보고. 두 검토자의 발견 내용도 서로 달랐음 | 분모는 연구 중 발견된 모호성이지 존재하는 모든 모호성이 아님 |
| Bano, Zowghi, Ferrari, Spoletini, Donati (2019), Requirements Engineering 24:259–289. https://doi.org/10.1007/s00766-019-00313-0 ; 원문 https://openportal.isti.cnr.it/data/2019/411068/2019_411068.postprint.pdf | 첫 코호트 110명/28팀, 다음 138명/34팀. 역할극 기반 인터뷰 | 오류 유형 34개, 상위 범주 7개. 질문 작성·누락·순서의 어려움은 후속 코호트의 세 차례 인터뷰에서 쉽게 개선되지 않음 | 학생 연구, 자동화된 에이전트에 직접 전이 불가 |
| Rueda, Panach, Distante (2020), Information and Software Technology 126:106361. https://doi.org/10.1016/j.infsof.2020.106361 ; 원문 https://www.uv.es/777DB0%2BNCctPQs%3D/Files/Journals/IST_2020Requirements_elicitation.pdf | 3년/4회 반복, 학생 167명, 최대 6명 팀 단위, 비구조화 인터뷰/JAD/종이 프로토타입 비교 | 프로토타입은 요구 수가 많고, JAD는 중복이 적으며 기록 시간이 길고, 비구조화 방식은 기록이 빠르나 중복이 많았음. 완전성 차이는 유의하지 않음(p=0.17) | 학생·모의 고객, 집단 실험 단위, 낮은 검정력; 요구 수 증가와 완전성 개선을 동일시할 수 없음 |
| Aranda, Dieste, Panach, Juristo (2023), IEEE Transactions on Software Engineering 49(4), 2088쪽부터. https://www.uv.es/joigpana/Files/Journals/TSE2023.pdf | 준실험 12회, 124명, 친숙/비친숙 영역, 정확히 도출한 개념·규칙·프로세스 측정 | 비친숙 영역에서 인터뷰·RE·개발·직업 경험과 효과성의 관계가 확인되지 않음. 친숙 영역에서는 인터뷰 경험에 양의 효과, 직업 경험에 음의 효과, RE 경험의 양의 효과는 검정력 부족 | 준실험의 교란 및 범위 한계; 경력의 무효를 보편화할 수 없음 |
| Gotel, Finkelstein (1994), 1st IEEE International Conference on Requirements Engineering, 94–101. https://doi.org/10.1109/ICRE.1994.292398 ; 원문 https://discovery.ucl.ac.uk/749/1/2.2_rtprob.pdf | 100명 넘는 실무자 대상 복수 조사 기법, 37명/5개 사이트 포커스 그룹 포함 | 명세 이전(pre-RS) 추적성과 명세 이후(post-RS) 추적성을 구분하고 전자의 부족을 주요 문제로 보고 | 오래된 연구이며 현대 RDF·에이전트의 효과에 관한 실험 아님 |
| Mu, Shi, Wang, Yu, Zhang, Wang, Liu, Wang (2024), Proceedings of the ACM on Software Engineering 1(FSE), article 103. https://doi.org/10.1145/3660810 ; 저자 사전 공개본 https://arxiv.org/abs/2310.10996 | 실제 응답자 10명; MBPP-sanitized, MBPP-ET 코드 생성 벤치마크 | GPT-4 MBPP-sanitized Pass@1 70.96%→80.80% (+9.84%p), 서로 다른 코드의 동작 비교로 모호성을 탐지하여 질문 | 짧은 프로그래밍 과제이며 테스트 예시를 보고 응답한 참가자. 실제 개발관리 요구자의 잠재 의도 검증과 동일하지 않음 |

JAD(Joint Application Design)는 역할이 정해진 협업 인터뷰 방식, paper prototyping은 종이 모형을 고객에게 보여주며 요구를 대조하는 방식이다. 비구조화 인터뷰는 사전에 고정된 역할이나 절차 없이 수행하는 비교 조건이다. 이 정의는 Rueda 등 실험에서 사용한 의미다. https://doi.org/10.1016/j.infsof.2020.106361

### 3.2 2022년 연구를 정확하게 읽는 법

Ferrari 등 논문의 §3.3에서 분석가별 산출 user story 수를 T, 최초 내용과 직접 대응하는 수를 e, 최초 기능 범주 안에서 새로운 내용을 추가한 수를 en, 새로운 기능 범주의 수를 n이라 정의한다. 원문의 계산식:

$$
c=\frac{e}{T},\qquad r=\frac{en}{T},\qquad v=\frac{n}{T}.
$$

c는 conservation rate, r은 refinement rate, v는 novelty rate다. 해당 연구의 상호 배타적 분류라면 e+en+n=T이므로 c+r+v=1이다. 백분율은 각각 100을 곱한다. 역할에 대해서도 별도 분모 $T_\rho$를 사용한다. 앱 탐색 이후의 새로운 범주 비율은 $v^{App}=a/S$로 정의한다. a는 그 분석가의 새 범주에 속한 두 번째 단계 story 수, S는 그 단계 전체 story 수다. https://link.springer.com/article/10.1007/s00766-022-00383-7

위 결과는 최초 발화를 빠짐없이 복사하는 것이 요구사항 도출의 전부가 아니라는 근거다. **보존율은 precision도 recall도 아니다.** 새롭게 구체화한 요구가 실제로 정당했는지, 요구자가 사후 수용했는지와는 별개다. 이 논문으로부터 에이전트에게 원문 이외의 내용을 자동 승인하는 권리를 부여할 수 없다.

실무 적용(P): 최초 발화와 직접 대응하는 것, 새 정보를 추가하는 것, 완전히 새로운 필요를 제안하는 것을 같은 후보군에서 명시적으로 구별한다. 내용의 종류와 승인 상태는 독립 필드다. 예컨대 새 기능 범주도 요청자의 확인을 받으면 confirmed가 될 수 있다.

### 3.3 인터뷰 방식의 정량 평가 및 무효 결과

Rueda 등(2020) §4.5, Table 2의 기준 답안(instructors' solution)을 G, 그 답안과 일치한다고 판정된 요구사항 수를 M, 답안에 없으나 적절하게 명시한 요구사항 수를 A, 잘못 명시한 요구사항 수를 W, 기준 답안의 총 요구사항 수를 N=|G|라 두면, 연구에서의 계산식은 다음과 같다.

$$
Completeness=100\frac{M}{N},\qquad
Quality=100\frac{M+A-W}{N},\qquad
Efficiency=\frac{Quality}{OverallTime}.
$$

분자·분모 단위는 요구사항 개수, Completeness 및 Quality는 백분율 스케일, Efficiency는 사용하는 시간 단위당 Quality다. 원 연구의 Quality는 일반적인 분류 정확도와 다르고 A 때문에 100을 넘을 수 있다. 원 논문의 Table 8에서 Completeness 전체 요약은 평균 65.28, 표준편차 19.30, p=0.17이다. 방법 간 Quality 차이 역시 유의하다고 확인하지 못했다. https://www.uv.es/777DB0%2BNCctPQs%3D/Files/Journals/IST_2020Requirements_elicitation.pdf

따라서 비구조화 인터뷰가 언제나 최선 또는 최악이라는 결론은 지지되지 않는다. IREB 역시 상황에 맞는 기법 조합을 권고한다. 프로젝트에서는 자유 발화를 입구로 허용하고, 이후 구조화된 슬롯 검사와 사례·반례 검토를 도입하는 혼합 방식이 타당한 검증 대상이다. https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20AL/cpre_elicitation_syllabus_en_3.2.pdf

### 3.4 질문 기술 각각에 대한 근거의 강도

| 방법 | 사용 목적 | 확인된 근거 | 개별 효과크기 |
|---|---|---|---|
| 개방형 질문 | 최초 문제·목표·업무 맥락 탐색 | IREB §3.1.1 및 handbook의 질문 유형 지침 https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20AL/cpre_elicitation_syllabus_en_3.2.pdf | 실제 RE에서 다른 조건을 통제한 단독 효과: not found |
| 폐쇄형 확인 질문 | 명시된 해석·수치·대안에 대한 확인 | IREB handbook §3.1.1 https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf | 의도 정확도 향상량: not found |
| 중립적 재진술 및 인터뷰 기록 회람 | 잘못된 해석·누락에 대한 정정 요청 | IREB handbook §3.1.1, p.68의 검토 권고; Ferrari 등 2016의 잘못된 의미 확정 사례 https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf ; https://doi.org/10.1007/s00766-016-0249-3 | 단독 무작위 대조 효과: not found |
| 독립적인 재검토 | 인터뷰 중 놓친 쟁점의 후속 질문 생성 | Spoletini 등 2018의 42명 연구 https://opus.lib.uts.edu.au/handle/10453/122408 | 연구 내 발견 모호성 비율 68%가 재검토 단계에 해당; 전체 모호성의 절대 발견율은 not found |
| 시나리오·프로토타입 | 해석을 구체적 행동으로 외화 | Rueda 등 2020, 167명 https://doi.org/10.1016/j.infsof.2020.106361 | 요구 수에는 차이, 완전성의 유의한 개선은 확인 못 함 |
| 구현 후보의 동작 불일치 활용 | 해석 차이가 결과에 영향을 주는지 확인 | ClarifyGPT, Mu 등 2024, 10명 실사용 응답 https://doi.org/10.1145/3660810 | 벤치마크 Pass@1은 개선, 본 시스템의 요구 타당성 개선폭은 not found |

### 3.5 유도 질문 및 기억 왜곡: 인접 분야의 근거

Loftus와 Palmer(1974), Journal of Verbal Learning and Verbal Behavior 13(5):585–589, 두 실험은 질문 표현에 따라 사고 장면에 대한 기억 응답이 달라질 수 있음을 보인다. 직접 RE 연구가 아니라 X 등급이다. https://doi.org/10.1016/S0022-5371(74)80011-3 ; 원문 https://gwern.net/doc/psychology/cognitive-bias/1974-loftus.pdf

두 번째 실험에서 150명은 세 집단 50명씩 나뉘었다. 일주일 후 영상에 존재하지 않았던 유리 조각을 보았다고 응답한 사람은 강한 충돌 표현 집단 16/50, 일반 충돌 표현 집단 7/50, 대조군 6/50이었다(원문 Table 2). 각각 32%, 14%, 12%다. 이 수치는 요구사항 인터뷰의 기억 오류율이 아니고, 중립적인 질문과 시점별 기록을 권고하는 간접 근거로만 사용한다. 동일한 응답 차이는 기억 변화와 응답 편향을 둘러싼 해석 문제가 있다는 점도 명시한다.

## 4. 발화에서 요구사항을 도출하는 실제 절차

이 절은 P 등급 운영 설계다. 출처의 원칙을 소규모 에이전트 팀의 절차로 바꾼 것으로, 개별 단계에 직접 검증된 효과율은 없다.

### 4.1 작업 순서

| 단계 | 입력 → 산출 | 에이전트 행동 / 금지 사항 | 근거 |
|---|---|---|---|
| 0. 준비 | 변경 대상, 용어집, 현행 기준선, 관련 권한·출처 목록 | 기존 결정과 정의를 조회한다. 문자열 유사도 검색은 후보 발견에만 쓰고 의미 동일성 판정에 사용하지 않는다. | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 1. 원문 보존 | 메시지 → UtteranceVersion + SourceSpan | 발화자·시각·메시지 ID·해시·인용 구간을 저장. 오타를 고쳐 원문을 덮어쓰지 않는다. | https://www.w3.org/TR/annotation-model/ ; https://www.w3.org/TR/prov-o/ |
| 2. 발화 행위 구분 | 원문 → Request/Need/FactClaim/Question/Proposal | 관측·불만·질문·지시·선호를 구별. 명령문이라고 반드시 제품 요구사항으로 처리하지 않는다. | https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/ ; https://sebokwiki.org/wiki/Stakeholder_Needs_and_Requirements |
| 3. 복합 요청 분할 | 요청 → 원자 의미 단위 | 하나의 독립 판정이 가능한 의무로 나눈다. 공통 조건·범위·부정을 잃지 않는다. | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 4. 해석 작성 | 원자 단위 → 해석 후보, 필요한 용어·조건·가정 | 발화에 없는 수치·빈도·화면 위치·정책을 확정하지 않는다. | https://doi.org/10.1007/s00766-016-0249-3 |
| 5. 구체화 | 후보 → 요구사항 후보 및 합격 기준 | 주체·조건·행동·대상·판정 기준을 채우고 빠진 내용을 Unknown으로 명시한다. | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://doi.org/10.1109/RE.2009.9 |
| 6. 독립 재검토 | 원문 + 후보 → 오류·쟁점 | 생성자는 승인하지 못하게 한다. 검토자는 원문을 직접 읽고 누락·추가·반례를 점검한다. | https://opus.lib.uts.edu.au/handle/10453/122408 ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 7. 확인 묶음 | 쟁점 + 후보 버전 → 질문·응답·의미 확인 | 답이 필요한 쟁점을 모아 제시하고 권한자의 명시적 답을 보존한다. | https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf |
| 8. 기준선 | 확인·검증 가능한 후보 → confirmed 및 baselined | 의미 확인과 제품 채택은 별도. 미해결 고위험 사항은 기준선 승격 금지. | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 9. 개발 연결 | 버전이 고정된 요구 → 결정/설계/체크/코드/시험/채택 | 명시적 관계와 실제 Git commit·시험 run ID를 기록한다. | https://discovery.ucl.ac.uk/749/1/2.2_rtprob.pdf ; https://www.w3.org/TR/prov-o/ |

### 4.2 복합 요청을 분리하는 규칙

하나의 문장에 하나의 독립 판정 가능한 의무가 들어가도록 한다. NASA Appendix C가 단일 사고, 주어·서술어 및 식별 가능성을 점검하는 지침을 제시한다. https://www.nasa.gov/reference/system-engineering-handbook-appendix/

분리 절차(P):

1. 문장을 절 단위로 자르기 전에 주체, 술어, 목적어, 부정, 조건, 범위, 양화(모든/일부), 시간, 선택지를 표시한다.
2. 별개의 실패 판정을 할 수 있는 동작이면 분리한다. A는 합격이고 B는 실패할 수 있는지를 질문한다.
3. 공통 조건을 자식마다 보존한다. '승인 후 A와 B'는 승인 후 A, 승인 후 B로 만들되 두 동작 사이의 원자성 요구가 확인되면 부모의 결합 제약도 남긴다.
4. 'A 또는 B'는 의무 두 개로 변환하지 않는다. OR인지 XOR인지 알 수 없으면 선택/모호성 노드를 유지한다.
5. 'A하지 않으면 B'에서 조건과 부정을 잃지 않는다.
6. 중복 제거 전 의미·범위·버전의 동일성을 검토한다. 같은 문구로 서로 다른 시스템 수준의 요구를 가리킬 수 있다.
7. 하나의 요구를 여러 출처에서 지지할 수 있고, 하나의 출처가 여러 요구를 지지할 수 있다. 1:1 대응을 강제하지 않는다.

예: “승인되지 않으면 판에 표시하지 말고 기록은 남겨.” 두 후보의 공통 조건은 미승인이다. 표시 금지와 기록 보존을 분리하되, '판'이 특정 화면인지 모든 화면인지, 기록의 범위와 보존 기간은 질문 대상으로 둔다. 분할하는 순간 의미가 바뀌었으면 분할을 되돌린다.

### 4.3 질문 계층: 빈칸에 따라 질문을 만들고, 답을 몰래 채우지 않기

| 질문 유형 | 예시 | 기록 대상 |
|---|---|---|
| 개방형/문제 | 지금 어떤 상황에서 결과가 불편하거나 잘못되는가? | 실제 사례, 목표, 출처 |
| 탐색/왜 | 이 동작이 필요한 이유는 무엇인가? | Rationale 또는 별개 Need |
| 범위/대상 | '판'은 어느 판과 어떤 상태를 가리키는가? | 용어 URI, 대상 |
| 구체적 관측 | 성공한 경우 화면이나 로그에 무엇이 달라지는가? | 관측치, 합격 기준 |
| 시간·수치 | 언제부터 언제까지이며 측정 기준·단위는 무엇인가? | 경계, 단위, 분모, 허용치 |
| 예외/반례 | 데이터 갱신이 실패하거나 일부만 바뀐 경우는 어떻게 처리하는가? | 예외 상태·대체 경로 |
| 비교·선택 | 수동, 자동, 양쪽 또는 다른 방식 중 무엇이 필요하며 이유는? | 대안·선택·권한 |
| 재진술 확인 | 제가 이해한 것은 A이며 B는 아직 결정되지 않았다는 뜻이다. 고칠 부분이 있는가? | 확인한 정확한 후보 버전 |

질문을 생성할 때 먼저 현재 증거에서 이미 답이 있는지 확인한다. 질문의 전제를 명시하고, 알려진 사실과 아직 미결인 내용을 함께 보여준다. '자동 갱신이 좋으시죠?'와 같이 특정 답을 전제로 한 질문은 피한다. 필요한 숫자가 없을 때 예시 숫자를 답으로 기록하지 않는다. 출처: IREB handbook의 인터뷰 수행 및 기록 검토 지침 https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf ; 질문 표현 영향에 대한 간접 근거 https://doi.org/10.1016/S0022-5371(74)80011-3

### 4.4 재진술 규칙과 요구사항 템플릿

재진술 카드(P):

~~~yaml
candidate_id: R-042
revision: 1
source_span_ids: [S-01, S-02]
quoted_text: 원문을 그대로 참조
interpretation: 의미를 유지한 재진술
unchanged_constraints: []
new_claims: []
assumptions: []
alternative_interpretations: []
unresolved_questions: []
verification_criterion_ids: []
author_id: agent-elicitor
reviewer_id: null
confirmation_id: null
~~~

문장 작성에는 NASA의 단일 의무, 일관된 용어, 수치와 허용오차, 검증 방법 지침 및 EARS의 구조화 문장 원리를 이용할 수 있다. Mavin, Wilkinson, Harwood, Novak (2009), 17th IEEE International Requirements Engineering Conference, 317–322. https://doi.org/10.1109/RE.2009.9 ; 원문 https://ccy05327.github.io/SDD/08-PDF/Easy%20Approach%20to%20Requirements%20Syntax%20%28EARS%29.pdf ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/

아래는 EARS의 다섯 유형을 기반으로 작성한 한국어 프로젝트용 문장 규약이며 원문 문장의 장문 복제는 아니다.

| 유형 | 프로젝트용 규약 | 기계적 질문 |
|---|---|---|
| Ubiquitous | [시스템]은 [응답]해야 한다. | 상시 적용인가? |
| Event-driven (WHEN) | [사전조건]에서 [이벤트]가 발생하면 [시스템]은 [응답]해야 한다. | 이벤트의 발생 기준은? |
| State-driven (WHILE) | [상태]인 동안 [시스템]은 [응답]해야 한다. | 상태의 진입/이탈은? |
| Unwanted behavior (IF/THEN) | [원하지 않는 조건]이면 [시스템]은 [대응]해야 한다. | 실패 관측과 복구는? |
| Optional feature (WHERE) | [선택 기능]을 포함하는 경우 [시스템]은 [응답]해야 한다. | 기능 활성화의 범위는? |

템플릿 적용은 내용을 자동으로 참으로 만들지 않는다. 성능 목표, 데이터 보존, 권한 또는 처리 순서가 실제로 요구되었는지 별도 확인한다. EARS 연구의 항공 분야 사례를 일반 챗봇 의도 정확도에 대한 보편 수치로 환산하는 근거는 not found.

합격 기준의 구조(P):

$$
Pass_r(x)=\begin{cases}
1,& P_r(x)\land O_r(x)\in A_r\\
0,& P_r(x)\land O_r(x)\notin A_r\\
NA,& \neg P_r(x)\ \text{또는 유효한 관측 불가}
\end{cases}
$$

여기서 r은 요구사항 버전, x는 테스트 입력·환경·시스템 버전의 묶음, P_r은 적용 조건, O_r은 관측 결과, A_r은 허용 결과의 집합이다. NA는 합격이 아니다. 관측이 누락되면 검증 상태를 unknown 또는 error로 남긴다. 예컨대 수치형 합격 기준은 $L\le y\le U$로 표현하되 y의 단위·측정 위치·환경·시간 창, L과 U의 근거가 있어야 한다. 범주형 또는 구조형 요구에는 숫자를 억지로 부여하지 않는다. 이 수식은 NASA Appendix D의 검증 매트릭스 원리를 형식화한 본 프로젝트 제안이며 NASA 원문 수식은 아니다. https://www.nasa.gov/reference/system-engineering-handbook-appendix/

### 4.5 확인 방법: 사람이 매 단계에 개입하지 않는 방식

다음 두 종류를 구분한다.

- 의미 확인: 이 후보 버전이 해당 요구자의 발화와 합의된 필요를 나타내는가?
- 구현 채택: 이 요구 및 설계에 대한 특정 구현·시험 결과를 채택하는가?

프로젝트 정책(P): 사람이 모든 슬롯을 입력할 필요는 없다. 에이전트가 검증 가능한 후보와 짧은 차이 카드, 쟁점 목록을 만들고 판정자가 최종 확인한다. 발화 자체에 명시적으로 권한 있는 명령 및 필요한 세부가 모두 들어 있거나, 사전에 승인된 정책이 특정 결정을 위임하는 경우는 원문 및 위임 정책에 연결된 확인 활동으로 처리할 수 있다. 다만 단순히 에이전트가 높은 신뢰도를 부여한 것은 위임이 아니다.

묶음 확인에서 개별 요구 ID와 revision/hash를 제시한다. 판정은 confirm / correct / reject / defer로 기록한다. 수정은 새로운 revision을 만들고 새 의미 확인을 요구한다. 응답이 없으면 deferred 또는 needsClarification이지 confirmed가 아니다. 사람이 “전체 승인”을 눌렀더라도 승인 대상 버전 목록과 예외를 봉인해야 한다. 의미 확인 이전의 탐색 작업은 가설 기반 샌드박스 작업으로 별도 표시할 수 있으나 채택된 구현으로 오인하지 않게 한다.

근거: IREB handbook의 면담 후 기록 검토, NASA의 가정 확인 및 stakeholder validation, Gotel–Finkelstein의 명세 전 추적성. https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://discovery.ucl.ac.uk/749/1/2.2_rtprob.pdf

## 5. 실패 모드와 반대 증거

| 실패 모드 | 발생 예 | 감지 및 방지 규칙(P) | 근거 |
|---|---|---|---|
| 유도 질문 | “5초면 충분하죠?”를 물은 후 5초를 고객 요구로 확정 | 수치가 먼저 누가 제안한 것인지 기록. 개방형 질문 후 필요한 경우 선택지·기타·미정 제공 | https://doi.org/10.1016/S0022-5371(74)80011-3 |
| 조기 해결책 고정 | “최신 상태를 보자”를 WebSocket 도입으로 변경 | 필요와 해결책을 분리. 기술 제약이 진짜 의무일 때만 출처를 첨부해 요구로 기록 | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 의미 없는 구체화 | “빠르게”를 근거 없이 200ms로 변환 | 측정 대상·기준·환경·허용치를 미정 상태로 보존 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 암묵적 의미 확정 | 분석가에게 익숙한 단어를 동일 의미로 가정 | 용어집 확인 및 의미 범위 기록; 대안 해석의 결과를 비교 | https://doi.org/10.1007/s00766-016-0249-3 |
| 누락 | 질문 대상의 정상 경로만 기록, 실패·권한·복구는 무시 | 슬롯별 applicable/unknown/notApplicable 검토 | https://doi.org/10.1007/s00766-019-00313-0 ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 모순된 기억 | “이전에는 X였다”라는 후속 발화를 기존 기록 위에 덮어쓰기 | 과거 증거와 현재 주장 모두 보존하고 같은 대상·시간 범위인지 확인, 로그 대조, 새 결정으로 처리 | https://www.w3.org/TR/prov-o/ ; https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 분석자 자신이 만든 해석에 고착 | 같은 에이전트가 자기 요약에 합격을 부여 | 검토 역할·실행 권한을 분리하고 원문에서 독립적으로 누락과 추가를 검사 | https://opus.lib.uts.edu.au/handle/10453/122408 |
| 인터뷰 반복만으로 숙련 보장 | 질문을 여러 번 했으므로 완전하다고 간주 | 독립 검토와 채점 기준을 사용하며 반복 횟수를 성과로 삼지 않음 | https://doi.org/10.1007/s00766-019-00313-0 ; https://www.uv.es/joigpana/Files/Journals/TSE2023.pdf |
| 문서 장황함을 완전성으로 오인 | 긴 설명이 있으나 필수 정책 1개 누락 | 기준 사실·의무 집합과 의미 단위로 대조 | https://doi.org/10.1016/j.infsof.2020.106361 |
| 프로토타입 유도 | 첫 화면 모형이 유일한 설계인 듯 질문 | 대안과 무설계 시나리오를 남기고 모형은 제안 증거로 구분 | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://doi.org/10.1016/j.infsof.2020.106361 |
| 자동 생성 코드 일치로 의도 확정 | 여러 모델이 모두 동일한 잘못된 해석을 구현 | 일치는 확인 질문의 우선순위를 낮출 수 있지만 의미 확인의 증거는 아님 | https://doi.org/10.1145/3660810 |
| 문자열 기반 연결 | 제목이 유사한 시험을 자동 통과 근거로 연결 | 정확한 버전 IRI와 관계·run·commit을 검증. 근거 없는 연결은 후보로만 남김 | https://discovery.ucl.ac.uk/749/1/2.2_rtprob.pdf ; https://www.w3.org/TR/sparql11-query/ |

반대 증거를 읽는 핵심: 조사한 Rueda 등의 연구에서는 완전성과 품질의 방법 간 차이가 유의하지 않았고, Aranda 등의 연구는 경험이 효과성을 일률적으로 향상시킨다는 가정을 지지하지 않았다. 따라서 강한 에이전트나 많은 질문을 쓰기만 하면 자동으로 문제가 해결된다고 주장하지 않는다. https://doi.org/10.1016/j.infsof.2020.106361 ; https://www.uv.es/joigpana/Files/Journals/TSE2023.pdf

## 6. 채팅→요구사항 지식 그래프 설계

### 6.1 표준에서 재사용할 것과 새로 정의할 것

W3C PROV-O(2013, 편집자 Lebo, Sahoo, McGuinness)는 Entity, Activity, Agent 및 파생·생성·귀속 관계를 표현한다. Web Annotation Data Model(2017)은 텍스트 구간을 선택하는 방법을 제공한다. RDF 1.1 Concepts(2014)는 default graph 및 named graphs의 데이터셋을 정의하고, SHACL(2017)은 RDF 그래프 제약 검사를, SPARQL 1.1(2013)은 그래프 패턴 및 경로 질의를 지원한다. https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/annotation-model/ ; https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/

이 표준들이 개발 요구사항의 의미를 자동으로 확정하거나 named graph에 승인 의미를 부여하는 것은 아니다. 아래 프로젝트 클래스와 관계, 게이트는 신규 제안(P)이다.

| 그래프 | 담는 것 | 권한/변경 정책(P) |
|---|---|---|
| urn:re:tbox | 클래스, 속성, 정의, 의미 제약 | 스키마 관리자, 버전 관리 |
| urn:re:rbox | 관계의 역관계·포함·허용 관계 규칙 | 스키마 관리자 |
| urn:re:shapes | SHACL shapes 및 상태 검사 | 검토 정책 관리자 |
| urn:re:source | 원문·문서 버전·발화 구간 | append-only, 내용 변경 시 새 버전 |
| urn:re:glossary | Term ID, 정식 표기, 별칭, 정의, 적용 범위 | 용어집 담당자의 승인 |
| urn:re:candidate | 추출 요청, 해석, 후보 요구, 가정·쟁점 | 생성·검토 에이전트 |
| urn:re:decision | 의미 확인·갈등 조정·설계 결정 | 권한 있는 확인자만 확정 |
| urn:re:baseline | 활성 요구사항 버전 및 기준선 ID | 승인 게이트만 작성 |
| urn:re:delivery | 설계 조각·체크 항목·코드 변경·시험 | 개발 동기화 및 테스트 실행기 |
| urn:re:verdict | 독립 검증·채택·거절·유보 | 최종 승인 정책 |

ABox는 위 그래프들에 들어가는 인스턴스 사실들의 층이다. 그래프 이름만으로 쓰기 권한이 생기지 않으므로 저장소 API에서 행위자 권한과 상태 전이를 강제해야 한다.

### 6.2 최소 클래스와 필수 필드

| 클래스 | 필수 정보 | 특이사항 |
|---|---|---|
| UtteranceVersion | messageId, revision, contentHash, rawText 또는 보호된 저장소 URI, actorId, timestamp | 불변 원문 버전 |
| SourceSpan | sourceVersion, start, end, exact 또는 원문 조회 가능한 선택자, normalization | 시작 포함, 끝 제외 |
| Request | requestId, sourceSpan, speechAct, extractionActivity | 지시/질문/불만 등 |
| Need | needId, subject, desiredOutcome, context, source | 의도 후보 가능 |
| Interpretation | interpretationId, statement, originKind, source, author, status | 복수 후보 허용 |
| RequirementVersion | stableId, revision, text, subject, modality, response, conditionMode, scope, source/derivation, status | 동일 ID의 새 버전 관리 |
| FactClaim | claimId, proposition, timeScope, source, evidenceStatus | 발화 내용과 사실 검증 구별 |
| Assumption | assumptionId, proposition, owner, impact, status, resolutionCriterion | 출처 없는 잠정 명제 |
| Rationale | rationaleId, explanation, supportRef, originKind | 이유와 의무 구분 |
| Clarification | questionId, targetRevision, slot, questionText, alternatives, status, owner | 답변 구간을 연결 |
| Confirmation | confirmationId, targetRevision, targetHash, actor, authorityRef, outcome, responseSpan | 확인 대상 고정 |
| Decision | decisionId, alternatives, selected, rationale, authority, targetRevision | 요구 선택/설계 선택 유형 분리 |
| AcceptanceCriterion | criterionId, appliesToRevision, verificationMethod, precondition, observable, expected, oracleRef | 시험/분석/검사/시연 |
| Review | reviewId, targetRevision, reviewer, issues, outcome, evidence | 작성자와 구별 |
| Term | termId, canonicalLabel, definition, aliases, scope, version | 단어가 아니라 의미 ID |
| DesignPiece / ChecklistItem / CodeChange / TestCase / TestRun / AdoptionVerdict | 각 고유 ID와 정확한 버전, 작성/실행자, 증거 | 실제 실행과 문서의 분리 |

조건이 없다고 확인한 경우 conditionMode=unconditional로 기록한다. 적용 조건을 아직 모르면 unknown으로 저장한다. null을 무조건 참으로 해석하지 않는다. 필수 정보의 exact field 범위는 요구 유형별 shapes에서 결정한다.

### 6.3 관계: 출처 이력과 업무 관계를 섞지 않는다

| 방향 | 관계 | 의미 |
|---|---|---|
| Request → SourceSpan | hasSourceSpan | 해당 요청을 뒷받침하는 실제 원문 구간 |
| Interpretation → Request | interprets | 해당 요청에 대한 가능한 해석 |
| Interpretation → Need | identifiesNeed | 해석이 제시하는 필요 |
| RequirementVersion → Interpretation | formalizes | 후보 해석을 명시적 의무로 정식화 |
| RequirementVersion → RequirementVersion | refines / supersedes | 구체화 또는 버전 대체; 서로 다른 뜻 |
| RequirementVersion → SourceSpan | supportedBy | 특정 주장 근거의 구간 |
| RequirementVersion → Assumption | dependsOnAssumption | 가정의 타당성에 의존함 |
| RequirementVersion → Rationale | hasRationale | 존재 이유 |
| Clarification → RequirementVersion | clarifies | 쟁점이 걸린 정확한 버전 |
| Clarification → SourceSpan | answeredBy | 답변의 구간 |
| Confirmation → RequirementVersion | confirmsVersion | 확인 대상으로 특정한 버전 |
| Review → RequirementVersion | reviewsVersion | 검토 대상 |
| RequirementVersion ↔ RequirementVersion | conflictsWith | 동일한 적용 맥락에서 양립 불가하거나 조정 필요 |
| RequirementVersion → Term | usesTerm | 용어 ID와 버전 연결 |
| Decision → RequirementVersion | decidesOn | 결정 대상 |
| DesignPiece → RequirementVersion | realizes | 설계가 반영하려는 요구 |
| ChecklistItem → RequirementVersion | checks | 검토 항목 |
| CodeChange → DesignPiece | implements | 구현하려는 설계 조각 |
| AcceptanceCriterion → RequirementVersion | criterionFor | 합격 기준의 대상 |
| TestCase → AcceptanceCriterion | evaluatesCriterion | 검증 대상으로 삼은 기준 |
| TestRun → TestCase | executes | 실행한 테스트 버전 |
| TestRun → CodeChange 또는 BuildArtifact | testedArtifact | 시험 대상의 실제 버전/커밋 |
| AdoptionVerdict → RequirementVersion | adjudicates | 채택 판정 대상 |
| AdoptionVerdict → TestRun | citesRun | 판정이 인용한 시험 결과 |

추가로 모든 파생 객체는 필요에 따라 prov:wasDerivedFrom, prov:wasGeneratedBy, prov:wasAttributedTo를 사용한다. 예를 들어 wasDerivedFrom은 파생 관계이지 semantic entailment 또는 approvedBy와 동일하지 않다. 해석 오류가 있어도 실제 파생되었다는 이력은 참일 수 있다. https://www.w3.org/TR/prov-o/

관계 방향을 고정하면 역방향 조회가 가능하다. 모든 의미 관계에 임의의 추이성을 부여하지 않는다. 예컨대 설계가 요구를 realizes하고 코드가 설계를 implements한다고 해서 요구사항이 검증되었다고 추론하지 않는다. 시험 실행과 결과가 따로 존재해야 한다.

### 6.4 원문 구간의 정확성

W3C Web Annotation §4.2.4–4.2.5에 따라 텍스트 구간은 Unicode 코드 포인트로 계산한다. start는 포함, end는 제외한다. quote selector의 exact는 정규화된 선택 텍스트이고 prefix/suffix로 주변 맥락을 추가할 수 있다. position selector는 원문 변경에 취약하므로 프로젝트는 불변 버전과 내용 해시를 함께 보관한다. https://www.w3.org/TR/annotation-model/

프로젝트 규약(P): 원문 원시 바이트의 SHA-256과 UTF-8 디코딩 후 NFC 등 명시된 정규화 표현의 해시를 각각 보관할 수 있다. 선택자는 합의된 표현에서 계산하고 원시 원문은 그대로 보존한다. JavaScript UTF-16 code unit 오프셋과 Unicode 코드 포인트를 혼용하지 않는다. 정규화 정책을 변경하면 selector 버전도 바꾼다.

검증 조건(P), U는 지정 버전의 정규화된 텍스트, i와 j는 코드 포인트 오프셋:

$$
0\le i<j\le |U|_{\mathrm{cp}},\qquad
\mathrm{slice}_{\mathrm{cp}}(U,i,j)=q.
$$

q는 exact quote이다. 이 식은 위치와 인용의 일치를 검증할 뿐, 인용이 후보 해석의 모든 의미를 지지하는지는 판단하지 않는다.

### 6.5 상태 전이와 출처 유형

상태(P)는 하나의 필드에서 뒤섞지 않는다.

~~~text
elicitationStatus:
  candidate -> needsClarification -> candidate -> confirmed
  candidate -> confirmed
  candidate/needsClarification -> rejected
  candidate/needsClarification -> deferred
  confirmed -> superseded  (새 revision은 candidate부터)

reviewStatus: pending | passed | failed | stale
baselineStatus: unbaselined | baselined | superseded
verificationStatus: notRun | pass | fail | inconclusive | stale
adoptionStatus: undecided | adopted | rejected | deferred
~~~

originKind(P):
- explicit: 원문이 의무의 의미 요소를 명시한다.
- clarified: 질문에 대한 권한 있는 응답이 의미를 보강한다.
- derived: 승인된 부모 요구·규칙에서 논리적으로 도출했으며 변환 규칙 및 전제를 명시한다.
- proposed: 분석가/에이전트의 새로운 제안. 확인 전에는 요구자 의무가 아니다.
- externalConstraint: 확인된 정책·법령·표준·계약에서 비롯됨. 버전, 적용성, 권한을 함께 기록한다.

originKind와 상태는 독립적이다. explicit이더라도 가정과 애매한 범위가 남으면 candidate일 수 있다. proposed도 적절히 확인되면 confirmed가 될 수 있다.

승격 게이트(P):

$$
Ready(r)=S(r)\land W(r)\land C(r)\land Q(r)\land I(r)\land V(r).
$$

- S: 정확한 출처/파생 경로와 모든 중요 의미 슬롯에 대한 근거가 있다.
- W: 요구 유형에 맞는 well-formed 검사에 합격했다.
- C: 필요한 의미 확인이 버전과 권한에 맞는다.
- Q: 해결되지 않은 차단 질문·충돌·가정이 없다.
- I: 독립 검토가 유효하며 작성자와 검토자의 권한 분리 조건을 만족한다.
- V: 검증 기준·검증 방법이 정의되었다. 이 단계에서는 제품 테스트 실행을 요구하지 않는다.

Ready가 참일 때만 기준선 편입을 허용한다. 별도의 채택 게이트는 Ready 및 현행 기준선, 실제 구현·시험 증거, 승인자의 권한을 검사한다. 어떤 한 요소가 unknown이면 Ready를 거짓으로 처리하며 unknown의 원인은 기록한다. 이는 NASA의 지침에서 유도한 정책이며 국제 표준에 이 논리식이 그대로 존재한다는 뜻이 아니다. https://www.nasa.gov/reference/system-engineering-handbook-appendix/

## 7. 기계적 검사 예시 (P, 실행 전 검증 필요)

### 7.1 SPARQL: 실제 관계를 따라 증거 누락을 찾기

아래 질의는 예시 URI 체계에서 기준선 요구가 요청 원문으로 이어지지 않는 경우를 찾는다. 그래프를 구분하여 질의한다. 원문에서 직접 도출되는 채팅 요구에 대한 검사로 한정하고, 외부 규정 및 부모 파생 요구에 대해서는 별도 분기 규칙을 추가해야 한다. 문자열 포함 여부로 연결하지 않는다.

~~~sparql
PREFIX re: <urn:re:vocab:>
SELECT DISTINCT ?r WHERE {
  GRAPH <urn:re:baseline> {
    ?r a re:RequirementVersion ;
       re:originChannel re:Chat ;
       re:baselineStatus re:Baselined .
  }
  FILTER NOT EXISTS {
    GRAPH <urn:re:candidate> {
      ?r re:formalizes ?i .
      ?i re:interprets ?req .
      ?req re:hasSourceSpan ?span .
    }
    GRAPH <urn:re:source> {
      ?span a re:SourceSpan ; re:sourceVersion ?u .
      ?u a re:UtteranceVersion .
    }
  }
}
~~~

명세 이후의 검증 추적성은 예를 들어 아래와 같이 조사한다. 이 질의가 반환하는 것은 기준선 요구에 유효한 통과 시험이 누락된 후보이며, 요구사항의 채택 판정은 별도 게이트에서 한다. 기준선 해시는 실제 시험 환경의 대상 artifact와 매칭되어야 한다.

~~~sparql
PREFIX re: <urn:re:vocab:>
SELECT DISTINCT ?r ?criterion WHERE {
  GRAPH <urn:re:baseline> {
    ?r a re:RequirementVersion ;
       re:baselineStatus re:Baselined ;
       re:targetArtifact ?artifact .
  }
  GRAPH <urn:re:delivery> {
    ?criterion a re:AcceptanceCriterion ; re:criterionFor ?r .
  }
  FILTER NOT EXISTS {
    GRAPH <urn:re:delivery> {
      ?case re:evaluatesCriterion ?criterion .
      ?run a re:TestRun ; re:executes ?case ;
           re:testedArtifact ?artifact ; re:result re:Pass ;
           re:validity re:Current .
    }
  }
}
~~~

위 질의는 criterion 자체가 하나도 없는 요구를 찾지 못하므로 별도의 NOT EXISTS 검사로 이를 검출한다. 또한 동일한 시험 버전, 무효화 규칙, 필수 실패·충돌 시험 유무까지 추가 검사해야 한다. 그래프 사이의 관계를 조회할 때 default graph가 자동으로 union이라고 가정하지 않는다. 표준 근거: https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/rdf11-concepts/

### 7.2 SHACL: 확인된 요구의 필수 필드 검사

SHACL 자체는 사실의 진위나 의미 일치를 검증하지 않는다. 다음은 미확정 후보까지 막지 않고 confirmed 상태의 구조 조건만 검증하는 예시다. 애플리케이션은 검토할 named graphs의 일관된 snapshot을 data graph로 구성하고 상태·권한 검사를 별도로 수행한다.

~~~turtle
@prefix re: <urn:re:vocab:> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

re:ConfirmedRequirementShape a sh:NodeShape ;
  sh:targetClass re:RequirementVersion ;
  sh:or (
    [ sh:not [
        sh:property [
          sh:path re:elicitationStatus ;
          sh:hasValue re:Confirmed
        ]
      ]
    ]
    [
      sh:property [
        sh:path re:stableId ; sh:minCount 1 ; sh:maxCount 1
      ] ;
      sh:property [
        sh:path re:revision ; sh:minCount 1 ; sh:maxCount 1 ;
        sh:datatype xsd:integer
      ] ;
      sh:property [
        sh:path re:subject ; sh:minCount 1 ; sh:maxCount 1
      ] ;
      sh:property [
        sh:path re:response ; sh:minCount 1 ; sh:maxCount 1
      ] ;
      sh:property [
        sh:path re:conditionMode ; sh:minCount 1 ; sh:maxCount 1 ;
        sh:in (re:Conditional re:Unconditional)
      ] ;
      sh:property [
        sh:path [ sh:inversePath re:confirmsVersion ] ;
        sh:minCount 1 ; sh:class re:Confirmation
      ]
    ]
  ) .
~~~

추가 shapes: 모든 상태의 elicitationStatus 단일성, 조건부 요구의 trigger/condition 존재, 출처 유형별 관계, 의미 슬롯별 provenance, review/confirmation revision hash 일치, 미해결 conflict, verification criterion의 역관계 최소 수. SHACL-SPARQL 또는 서비스 게이트에서 인가된 actor, 작성자!=검토자, 검토자!=변경 작성자 규칙을 확인한다. 사람과 AI의 서로 다른 표시 이름만으로 독립성을 판정하지 않는다. 위 코드는 이 조사에서 실제 RDF 엔진에 실행해 검증하지 않았으며 완제품으로 사용하지 말고 fixture와 부정 테스트를 먼저 만든다. https://www.w3.org/TR/shacl/

## 8. 약한 에이전트가 그대로 따를 수 있는 예시

다음 대화는 설명용으로 새로 만든 가상의 대화이며 실제 사용자 발화나 확정된 프로젝트 요구가 아니다.

U-001@1 (human-stakeholder): “판을 새로고침하고 바뀐 칸은 표시해 줘.”

원문 저장 표현(따옴표 제외): 판을 새로고침하고 바뀐 칸은 표시해 줘.

Unicode code point 위치(0-based, 끝 제외): span S-001=[0,9) '판을 새로고침하고'; span S-002=[10,21) '바뀐 칸은 표시해 줘'. 마침표는 위치 21이다. 이 위치는 예시의 NFC 텍스트를 기준으로 수동 계산한 것으로 실제 저장 시 기계적으로 검증한다.

| 슬롯 | R-101@1: 갱신 | R-102@1: 변경 표시 |
|---|---|---|
| 원문 | S-001 | S-002 |
| 행위 | 판 갱신 | 바뀐 칸 표시 |
| 시스템 주체 | 개발관리 화면이라는 해석 후보 | 개발관리 화면이라는 해석 후보 |
| 대상 | 판: 정확한 Term ID 미확인 | 칸: 정확한 Term ID 미확인 |
| 조건 | 수동/자동/양쪽 미정 | 갱신 시점과 비교 기준 미정 |
| 응답/결과 | 갱신 결과를 보여줌: 해석 후보 | 바뀐 칸을 구별 가능하게 표시: 해석 후보 |
| 미정 합격 기준 | 어느 데이터 버전과 일치? 실패 시? | 변경의 정의? 비교할 이전 상태? |
| originKind | explicit + 일부 슬롯 interpretation | explicit + 일부 슬롯 interpretation |
| 상태 | needsClarification | needsClarification |

약한 에이전트 금지 사례: '5초 간격 자동 갱신', '빨간 테두리', 'LocalStorage에 이전 상태 저장', '새로고침 버튼은 오른쪽 상단'을 요구사항으로 적지 않는다. 그러한 내용은 원문에 없으며 구현 제안으로는 기록할 수 있다.

### 8.1 확인 질문 묶음 예시

| ID | 질문 | 해결할 슬롯 |
|---|---|---|
| Q1 | 갱신 대상 판은 무엇이며, 어떤 동작이나 시점에 갱신해야 하는가? | 대상, 트리거 |
| Q2 | '바뀐 칸'은 무엇을 기준으로 달라진 칸인가? | 비교 대상, 변경 판정 |
| Q3 | 갱신 실패나 일부 데이터 미수신 때는 어떻게 보여야 하는가? | 예외 |
| Q4 | 변경 표시는 사용자가 구별할 수 있으면 되는가, 특정 표시 방식도 필수인가? | 합격 기준, 설계 제약 |

가상의 후속 응답 U-002@1: “현황판에서 사용자가 갱신을 눌렀을 때 서버의 성공 응답을 반영해. 직전 성공 갱신의 칸 상태와 비교하고 상태가 다른 칸만 변경으로 표시해. 실패하면 직전 성공 상태를 유지하고 오류를 알려 줘. 표시 색은 맡길게.”

이 답변도 문장별·의미별 출처 구간으로 나눈다. 예제에서는 S-003(트리거/성공 데이터), S-004(비교 기준/표시), S-005(실패 대응), S-006(색상 위임)이라 명명하고 실제 offset과 해시는 시스템이 계산한다고 가정한다. 기존 용어집에서 '현황판', '칸 상태', '성공 갱신'의 의미가 일치하는지 확인한다.

### 8.2 정식화한 후보 및 검사

| 후보 버전 | 후보 요구사항 | 검사 가능한 관측 |
|---|---|---|
| R-101@2 | 현황판은 사용자의 갱신 요청에 대한 유효한 서버 성공 응답이 있을 때 해당 응답에 정의된 칸 상태를 반영해야 한다. | 초기 상태 A와 성공 응답 B를 준비하고 화면의 칸별 상태 값이 B와 일치하는지 검사 |
| R-102@2 | 현황판은 성공 갱신 시 직전 성공 갱신에서 기록한 상태와 현재 상태가 다른 칸을 변경으로 표시해야 한다. | 직전 {c1:A,c2:B}, 현재 {c1:A,c2:C}이면 c2만 변경 표시인지 검사 |
| R-103@1 | 갱신 실패 시 현황판은 직전 성공 상태를 유지해야 한다. | 실패 응답 후 상태가 이전 성공 상태와 동일한지 검사 |
| R-104@1 | 갱신 실패 시 현황판은 사용자에게 실패 발생을 알려야 한다. | 실패 상태에서 사용자가 관측할 수 있는 오류 표시가 존재하는지 검사 |

추가 쟁점: 최초 갱신에 비교 기준이 없는 경우, 새 칸/삭제 칸, 서로 다른 갱신 요청의 경합, 부분 성공의 정의는 아직 알 수 없다. 예시는 이들을 발화에서 몰래 만들어 내지 않는다. 해당 상황이 적용 범위에 포함된다면 차단 질문으로 남겨 최종 확인받는다. 해당 범위를 제외하기로 합의하면 제한된 적용 범위를 명시한다. 색은 위임된 설계 결정일 뿐 빨강 또는 특정 RGB가 요구사항은 아니다.

R-102@2의 합격 기준 예(P):

$$
D=\{c\in C\mid s_{\mathrm{prev}}(c)\ne s_{\mathrm{now}}(c)\},\qquad
Pass=(M=D).
$$

C는 직전/현재의 공통 칸 ID 집합(추가·삭제 칸은 별도 미해결), s는 해당 용어집 버전에서 정의한 상태 값, D는 변경 집합, M은 실제 화면에서 변경으로 표시된 칸 ID 집합이다. 단위는 칸 ID; 숫자 허용오차 없음. 첫 갱신에 prev가 없으면 아직 합격 기준을 적용할 수 없다. 이 수식은 예시 요구를 테스트하기 위해 만든 것이지 기존 프로젝트의 합격 규칙은 아니다.

### 8.3 인스턴스 연결 예시(TriG)

~~~trig
@prefix re: <urn:re:vocab:> .
@prefix ex: <urn:re:example:> .
@prefix prov: <http://www.w3.org/ns/prov#> .

<urn:re:source> {
  ex:u001v1 a re:UtteranceVersion, prov:Entity ;
    re:rawText "판을 새로고침하고 바뀐 칸은 표시해 줘." ;
    prov:wasAttributedTo ex:stakeholder .
  ex:s001 a re:SourceSpan ;
    re:sourceVersion ex:u001v1 ;
    re:start 0 ; re:end 9 ; re:exact "판을 새로고침하고" .
  ex:s002 a re:SourceSpan ;
    re:sourceVersion ex:u001v1 ;
    re:start 10 ; re:end 21 ; re:exact "바뀐 칸은 표시해 줘" .
}
<urn:re:candidate> {
  ex:req02 a re:Request ; re:hasSourceSpan ex:s002 .
  ex:i02 a re:Interpretation ;
    re:interprets ex:req02 ;
    re:statement "판의 변화가 있는 칸을 구별해 표시한다." .
  ex:r102v1 a re:RequirementVersion ;
    re:stableId "R-102" ; re:revision 1 ;
    re:formalizes ex:i02 ;
    re:supportedBy ex:s002 ;
    re:elicitationStatus re:NeedsClarification ;
    prov:wasDerivedFrom ex:u001v1 ;
    prov:wasAttributedTo ex:elicitor .
  ex:q02 a re:Clarification ;
    re:clarifies ex:r102v1 ;
    re:questionText "바뀐 칸을 어느 상태와 비교하는가?" ;
    re:status re:Open .
}
~~~

이 스니펫은 읽기 쉬운 최소 예시라서 timestamp, hash, 권한 참조 등 실제 데이터의 필수 필드는 생략되었다. confirmed가 아니며 기준선 그래프에는 넣지 않는다. SHACL 검사 대상의 완전한 fixture는 아니다. 후속 응답을 추가해 새 r102v2를 만들 때 ex:r102v2 re:supersedes ex:r102v1, 질문의 answeredBy, 새 출처, 확인 활동을 연결한다. W3C 데이터 모델 및 출처: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/annotation-model/

### 8.4 에이전트 기계 절차

~~~text
FOR each incoming utterance:
  save immutable source version
  identify minimal meaningful spans
  classify each span: request / fact claim / question / other
  retrieve relevant approved glossary and baseline by graph IDs
  split independently testable obligations; preserve conditions and OR
  FOR each candidate:
    populate slots only from source, approved term, or approved rule
    for each slot store support reference and origin kind
    mark missing information UNKNOWN
    if source and candidate disagree: create issue
    if alternatives cause different acceptance outcomes: create clarification
    if new constraint is suggested: store PROPOSED, not CONFIRMED
    generate criterion draft and one negative test where applicable
  ask separate reviewer to compare original spans and candidates
  queue unresolved blocking clarifications with proposed alternatives
  assemble confirmation packet keyed by version and content hash
  IF authorized confirmation and all gates pass:
    baseline the exact confirmed version
  ELSE:
    keep candidate / needsClarification / deferred
  never write adoption verdict from the authoring identity
~~~

검토자가 독립적으로 본 결과와 작성 후보를 비교하도록 두 단계를 둔다. 동일 모델·동일 프롬프트·동일 출처에서 동일한 오류를 만들 가능성은 남으므로 진정한 통계적 독립성은 not found. 권한 분리·원문 재검토·재현 가능한 검사라는 좁은 목표를 먼저 검증한다. 근거: https://opus.lib.uts.edu.au/handle/10453/122408 ; https://doi.org/10.1145/3660810

## 9. 명확화 트리거와 종료 규칙

| 트리거 ID | 조건(제안) | 처리 |
|---|---|---|
| CL-01 | 지시 대상 대명사나 별칭의 Term ID가 하나로 정해지지 않음 | 어떤 대상을 의미하는지 질의 |
| CL-02 | 필수 주체·범위·조건·응답 슬롯에 unknown | 슬롯별 질문 생성 |
| CL-03 | '빠르게/적절하게/알아서/최대한'의 객관적 판정이 없음 | 사례, 관측치, 수치/범주 기준 질의 |
| CL-04 | 문장의 AND/OR/NOT 및 시간 순서에 여러 의미 | 독립 의무와 결합 제약 확인 |
| CL-05 | 제안된 기술이나 숫자가 원문과 승인된 제약에 없음 | assumption 또는 proposed로 분리 |
| CL-06 | 동일 범위·시간에서 서로 양립 불가한 두 명제 발견 | Conflict 노드, 양 출처 및 조정 권한 연결 |
| CL-07 | 적용 가능한 실패·경계 사례에서 합격 판정이 달라짐 | 차이를 보여주는 구체 사례 질의 |
| CL-08 | 새로운 구현이나 설계로 기존 요구/정책 변경 가능성이 있음 | 영향 경로 조회, 승인 대상 묶음 |
| CL-09 | 원본 메시지/문서의 버전·해시가 맞지 않음 | 추적성 오류; 원본 복구, 재검토 |
| CL-10 | 검증 기준이 에이전트가 현재 작성한 구현 결과에서만 유도됨 | 독립 oracle 또는 권한 있는 기준 확인 |

근거: IREB §3.3.3(전환 과정의 정보 손실·왜곡 발견 시 추가 도출), Ferrari 등 모호성 연구, NASA Appendix C, ClarifyGPT 동작 비교, W3C Annotation. https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20AL/cpre_elicitation_syllabus_en_3.2.pdf ; https://doi.org/10.1007/s00766-016-0249-3 ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://doi.org/10.1145/3660810 ; https://www.w3.org/TR/annotation-model/

질문 우선순위(P): 안전·보안·권한·데이터 손실·외부 비용·비가역 결정과 직접 연결되면 blocking, 해석에 따라 구현 검증 결과가 달라지면 blocking, 단순 문장 표현 차이면 nonblocking으로 분류할 수 있다. 승인된 범위에서 가역적 탐색을 진행하더라도 후보 상태를 유지한다. 특정 임계값이나 질문 수를 표준의 권위로 강제하지 않는다.

종료 조건(P): 이번 범위에서 모든 후보가 confirm/reject/defer 중 하나로 처리되고, 기준선에 들어갈 버전에 열린 차단 쟁점이 없으며, 유효한 합격 기준과 출처가 있고, 독립 검토가 끝나면 현재 도출 사이클을 종료한다. '모든 이해관계자의 모든 잠재 의도 발견'을 주장하지 않는다. 이후의 새 발화·새 자료가 기존 해석과 충돌하면 변경 사이클을 개시한다.

## 10. 완전성·정확성 평가: 글자 수가 아닌 확인 가능한 사실

### 10.1 사실 기준표와 분모를 먼저 봉인

연구 실험에서 기준 요구 목록과 산출물을 비교하는 접근을 사용한 Rueda 등 및 Aranda 등의 근거가 있다. https://doi.org/10.1016/j.infsof.2020.106361 ; https://www.uv.es/joigpana/Files/Journals/TSE2023.pdf

프로젝트 측정(P): 실제 발화 묶음별로 권한 있는 요구자와 독립 검토자가 작성한 reference fact/obligation set G를 버전 고정한다. 각 단위는 ID, 정규화된 명제, 범위, 근거 구간을 가진다. 알려진 요구만 G에 포함하고, 아직 모르는 잠재 요구를 평가자가 발명하지 않는다. 후보 산출물의 의미 단위 E와 일대일 의미 매칭(중복 방지)을 수행하되 정당한 분할·병합의 경우 합의된 원자 의미 집합으로 환산한다. 문자열 유사도만으로 정답 처리하지 않는다.

| 기호 | 뜻 |
|---|---|
| TP | G 중 산출물에 정확하게 반영된 고유 의미 단위 수 |
| FN | G 중 누락되거나 실질적으로 틀려 반영되지 않은 고유 의미 단위 수 |
| FP | 승인된 범위·출처에 맞지 않는데 실제 의무로 기재한 의미 단위 수 |
| E | 평가할 산출물의 주장 또는 의무 집합; 후보 제안과 확정 의무는 별도 평가 |
| G | 고정한 기준 사실/의무 집합 |
| K | 해당 유형에서 요구되는 적용 가능한 정보 슬롯 집합 |
| K_f | 출처 있는 올바른 값으로 채운 슬롯 집합 |

$$
Recall_{known}=\frac{TP}{TP+FN},\quad
Precision=\frac{TP}{TP+FP},\quad
F_1=\frac{2TP}{2TP+FP+FN}.
$$

$$
SlotCoverage=\frac{|K_f|}{|K|}.
$$

각 지표는 무차원이며 백분율로 표현 시 100을 곱한다. 분모가 0이면 NA로 기록한다. Unknown은 K_f에 포함하지 않고, NotApplicable은 적용 제외 사유가 확인된 경우에만 K에서 뺀다. 새 제안은 별도 집합으로 평가한다. 근거와 명확한 미승인 상태를 갖춘 proposed를 거짓된 확정 요구(FP)로 채점하지 않되, 승인되지 않은 것을 의무로 승격하면 FP로 센다.

예시(P): 기준 의무 10개 중 8개 올바르게 작성, 2개 누락, 승인되지 않은 의무 3개 추가라면 Recall=8/10=80%, Precision=8/11≈72.73%, F1=16/21≈76.19%. 문서가 길어도 이 값들은 변하지 않는다. 산출물이 길고 같은 사실을 중복 설명해도 고유 의미 단위는 한 번만 인정한다.

### 10.2 그래프·승격·검증 지표

| 지표(P) | 정의 | 분모/주의 |
|---|---|---|
| ProvenanceCoverage | 유효한 출처 또는 승인된 파생 경로가 있는 중요 의미 슬롯 수 / 근거가 필요한 전체 중요 슬롯 수 | 단순 링크 개수로 계산 금지 |
| SilentInventionRate | 근거·위임·확인 없이 확정된 의미 단위 수 / 전체 확정 의미 단위 수 | 신규 제안 자체와 혼동 금지 |
| OpenBlockingRate | 열린 차단 쟁점을 가진 후보 버전 수 / 평가 대상 후보 버전 수 | deferred 포함 여부 사전 선언 |
| ConfirmedWithoutReviewRate | 독립 검토가 유효하지 않은 confirmed 버전 수 / confirmed 버전 수 | 권한과 revision을 함께 검사 |
| KnownFactRecall | 정확히 기록한 기준 사실 수 / 기준 사실 전체 수 | 알 수 없는 사실은 분모에 넣지 않음 |
| RequirementCriterionCoverage | 적용 가능한 필수 합격 기준을 모두 가진 활성 요구 버전 수 / 활성 요구 버전 전체 수 | 하나만 연결된 복수 기준 요구는 미충족 |
| VerifiedCoverage | 모든 필수 기준에 현행 artifact의 유효한 합격 증거가 있는 활성 요구 버전 수 / 활성 요구 버전 전체 수 | 테스트 미실행·무효·NA를 합격으로 보지 않음 |
| ClarificationYield | 권한 있는 답변으로 닫힌 서로 다른 쟁점 수 / 답변을 받은 질문 수 | 여러 쟁점을 닫는 질문 때문에 1 초과 가능; 효율 지표 |
| HumanEffort | 최종 확인 및 정정에 사용한 사람의 총 시간 / 평가 대상 요청 수 | 분 또는 초/요청 |
| ReopenRate | 범위 확정 후 의미 오류 때문에 재개방한 요구 버전 수 / 해당 기간 확정 버전 수 | 요구자의 새 선호로 인한 정상 변경과 분리 |

프로젝트의 불변식으로 SilentInventionRate=0, ConfirmedWithoutReviewRate=0을 목표로 둘 수 있다. 이는 도구가 강제할 운영 정책 제안이며 실증적으로 달성된 수치가 아니다. 실제 숨은 오류는 독립 정답표가 없으면 발견할 수 없으므로 측정상 0이 진정한 오류 0을 증명하지 않는다. 관측 분모·기준선 버전·데이터셋 및 평가 절차를 함께 공개한다.

### 10.3 우리 팀에서 검증할 비교실험

P 등급, 아직 실행하지 않음:

- 동일한 이전 대화 및 용어집 snapshot을 사용해 요청별 짝을 구성한다. A: 기존 에이전트 방식. B: 구조화된 후보/원문/질문/독립 검토 방식. C(선택): B에서 독립 검토를 제거해 추가 기여를 평가.
- 쉬운 모델과 강한 모델의 조건을 별도로 층화한다. 훈련·예시·실제 평가 요청을 분리하고 정확한 기준 사실 목록은 생성 에이전트에게 제공하지 않는다.
- 무작위 순서 또는 독립 세션을 사용하여 정답 누출을 막는다. 같은 과업에 대한 인간 검토는 서로 다른 방식을 알지 못하도록 가능한 범위에서 눈가림한다.
- 1차 평가: SilentInventionRate, KnownFactRecall. 2차 평가: 수정 횟수, 사람 검토 시간, 질문 적중도, 처리 지연. 성능 개선 폭과 허용 비용은 실험 전에 권한자가 결정한다.
- 요청 단위를 독립적 비교 단위로 두고, 동일 요청의 여러 재실행을 서로 독립적인 표본으로 간주하지 않는다. 표본 크기는 사전 파일럿 분산과 관심 효과에 따라 계획한다. 적절한 팀 전용 표본 수, 최소 효과 및 검정력 자료는 not found.
- 처음부터 명시된 요구, 누락 슬롯, 애매한 별칭, AND/OR, 모순된 발화, 과거 사실 주장, 근거 없는 수치 제안을 의도적으로 포함한 부정 사례를 테스트한다.
- 차단 트리거가 너무 많은 오경보를 내면 질문 부담이 커질 수 있다. B가 정확도에서는 개선되더라도 사람이 과도하게 개입해야 한다면 채택 조건을 다시 검토한다.

연구 기반: Rueda 등의 비교 실험 및 무효 결과, Ferrari 등의 내용 변화 분석, ClarifyGPT의 대상 질문 효과. https://doi.org/10.1016/j.infsof.2020.106361 ; https://link.springer.com/article/10.1007/s00766-022-00383-7 ; https://doi.org/10.1145/3660810

## 11. 근거가 부족한 부분, 적용 한계 및 미확인 사항

| 질문 | 조사 결과 |
|---|---|
| 모든 인터뷰와 채팅에 적용되는 최적 개방형/폐쇄형 질문 비율 | not found |
| 질문 하나당 요구사항 정확도 증가의 보편 수치 | not found |
| 재진술 확인이 단독으로 정확도를 높이는 대규모 산업 무작위 실험 | not found |
| 모든 잠재 요구사항의 참값 또는 절대 완전성을 계산하는 일반 알고리즘 | not found |
| 독립적인 두 AI 에이전트의 검토가 인간 독립 검토와 같은 효과를 갖는다는 직접 연구 | not found |
| 이 프로젝트의 ontology/named graph 기반 절차가 무단 의도 추가를 완전히 없앤다는 실증 | not found |
| 기존 저장소의 실제 URI·shape·동기화 로직과 이 제안의 호환성 | not found — 코드 조사 및 실행은 이번 과제에서 하지 않음 |
| 동일 스키마를 낮은 성능의 에이전트가 사용할 때의 절대 오류율 | not found — 별도의 비교실험 필요 |
| 본 프로젝트에서 사용자 1명의 묶음 확인에 필요한 최적 질문 수·시간 | not found |
| ISO/IEC/IEEE 29148:2018의 유료 전체 표준 조항 원문 대조 | not found — 공개 용어 페이지와 기관 지침만 사용 |
| IREB 원래 cockpit 링크의 PDF 직접 열람 | not found — 같은 v3.2.0의 GASQ 배포 PDF로 대체 |
| 일부 PDF 페이지의 시각적 확인 | 웹 PDF 스크린샷을 요청했으나 여러 서버의 cache miss로 실패. 추출 본문을 읽었고, Gotel 및 Loftus의 해당 일부 페이지는 화면도 확인했다. 나머지는 원문 텍스트에 근거하며 표 이미지에서 추정한 수치는 사용하지 않았다. |

일반화 한계: 학생이 모의 고객과 인터뷰한 연구가 많고 각 연구는 표본 단위, 의도 기준, 결과 측정 방식이 다르므로 하나의 효과크기로 합산하지 않았다. 스키마의 필수 필드, 전이 정책, 역할 분리 및 질의 코드는 제안으로서 아직 구현 검증이나 사용자 채택 판정을 받지 않았다. 위 예시는 기존 개발관리 시스템이 이미 그렇게 동작한다고 주장하는 것이 아니다.

## 12. 추가 구현 순서와 추천–근거 대응표

도입 순서(P): 먼저 원문과 구간, 후보 상태 및 슬롯별 근거를 저장하고, 다음으로 독립 검토와 확인 묶음을 적용한다. 이후 요구사항 버전과 설계·시험의 경로를 연결하고, 기준 사실 평가를 도입한다. 마지막으로 실제 비교실험 결과를 보고 자동화 범위를 늘린다. 처음부터 기존 스키마 전체를 교체하지 않고 기존 용어와 클래스의 의미 매핑을 검토한다.

| 우리 시스템에 적용할 권고 | 판정/우선순위(P) | 직접 근거 URL |
|---|---|---|
| 발화, 필요, 정식 요구, 이유, 가정, 출처를 서로 다른 노드로 저장 | 즉시 설계 검토 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sebokwiki.org/wiki/Stakeholder_Needs_and_Requirements |
| 원본 발화와 텍스트 구간을 버전·코드포인트·해시로 보존 | 우선 구현 | https://www.w3.org/TR/annotation-model/ ; https://www.w3.org/TR/prov-o/ |
| 원문 보존·구체화·새로운 제안의 종류와 승인 상태를 분리 | 우선 구현 | https://link.springer.com/article/10.1007/s00766-022-00383-7 |
| 하나의 판정 가능한 의무 단위로 복합 요청 분할, 조건/부정/결합 제약 유지 | 우선 구현 | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://doi.org/10.1109/RE.2009.9 |
| 원문에 없는 수치·기술·정책은 제안·가정·질문으로만 보존 | 우선 구현 | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://doi.org/10.1007/s00766-016-0249-3 |
| 개방형 탐색 후 구체 사례와 중립적 재진술로 묶음 확인 | 우선 적용 후 실측 | https://www.gasq.org/files/content/gasq/downloads/certification/IREB/IREB%20AL/cpre_elicitation_syllabus_en_3.2.pdf ; https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf |
| 작성자가 아닌 별도 검토자가 원문에서부터 오류·누락·모호성을 검사 | 우선 적용, AI 전이 검증 필요 | https://opus.lib.uts.edu.au/handle/10453/122408 ; https://doi.org/10.1007/s00766-019-00313-0 |
| 상충하는 과거 발화·현재 발화는 보존하고 증거 및 결정 권한으로 조정 | 우선 적용 | https://www.w3.org/TR/prov-o/ ; https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://doi.org/10.1016/S0022-5371(74)80011-3 |
| 구조화 문장과 독립 합격 기준을 요구, 수치 강제는 하지 않음 | 우선 구현 | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://doi.org/10.1109/RE.2009.9 |
| 명세 전·후를 함께 추적하고 동일 문자열 대신 버전 ID 및 관계로 검증 | 우선 구현 | https://discovery.ucl.ac.uk/749/1/2.2_rtprob.pdf ; https://www.w3.org/TR/sparql11-query/ |
| 스키마/인스턴스/목적별 그래프 및 SHACL 검사, 상태 승격 권한 분리 | 설계 검증 후 도입 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ |
| 용어집 URI를 정식화된 의미 슬롯에 연결하고 별칭 혼동은 질문으로 처리 | 우선 구현 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://doi.org/10.1007/s00766-016-0249-3 |
| 알려진 사실 기준표로 recall/precision/슬롯 완전성을 측정하고 길이 기준 폐기 | 파일럿 | https://doi.org/10.1016/j.infsof.2020.106361 ; https://www.uv.es/joigpana/Files/Journals/TSE2023.pdf |
| 경력/모델 성능/질문 횟수만 믿지 않고 동일 요청 짝 비교로 효과 검증 | 파일럿 | https://www.uv.es/joigpana/Files/Journals/TSE2023.pdf ; https://doi.org/10.1007/s00766-019-00313-0 |
| 서로 다른 실행 결과로 모호성 질문을 유도하되 일치한 코드로 의미 확인을 대체하지 않음 | 선택적 실험 | https://doi.org/10.1145/3660810 ; https://arxiv.org/abs/2310.10996 |
