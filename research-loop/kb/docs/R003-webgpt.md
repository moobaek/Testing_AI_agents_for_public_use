---
id: R003-webgpt
question_id: R003
domain: requirements-engineering
source: webgpt
title: 요구사항 문장 품질 규칙
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #3 — 에이전트가 작성하는 요구사항을 문장 길이가 아니라 검증 가능한 품질 규칙으로 검사하게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R003 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R003 · 요구사항 및 요구사항 집합의 품질 기준
## 구어 요청에서 검증 가능한 명세로: ISO 29148, INCOSE GtWR, 실증 근거 및 그래프 기반 품질 관문

조사 기준일: 2026-11-29. 일반 웹 검색 및 원문 열람으로 조사. Deep Research 미사용.

## 0. 결론과 적용 범위

요구사항 문장의 작성 품질, 원래 의도에 대한 정확성, 요구사항 집합의 완전성, 실제 구현의 충족 여부를 서로 다른 품질 관문으로 관리해야 한다. 잘 쓴 문장을 만들었다고 해서 올바른 제품을 정의했거나 구현했다고 판정해서는 안 된다. ISO/IEC/IEEE 29148:2018 §5.2.5, §5.2.6, §3.1.25–26 및 INCOSE GtWR v4의 검증·타당성 확인 구분이 이 결론의 규범적 근거다.
- https://www.iso.org/standard/72089.html
- https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf
- https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf

**권고하는 5개 관문(우리 시스템의 제안이며 표준의 공식 단계 명칭이 아니다).**

| 관문 | 검사 대상 | 통과의 의미 |
|---|---|---|
| G1 형식 | 필수 항목, 용어, 식별자, 문장 구조 | 구조가 갖춰졌다 |
| G2 의미 | 원 요청의 의도, 필요성, 단일성 | 합의한 의무를 정확히 표현한다 |
| G3 집합 | 누락, 충돌, 중복, 전체 실현 가능성 | 선언한 범위에서 요구사항들이 함께 성립한다 |
| G4 추적 | 요청 → 요구사항 → 결정 → 설계 → 코드 → 검증 | 버전 고정된 증거 경로가 존재한다 |
| G5 채택 | 독립 검토, 시험 증거, 최종 승인 | 해당 버전의 변경이 채택되었다 |

각 관문은 독립적으로 판정한다. 하나라도 불충족인데 평균 점수가 높다는 이유로 통과시키지 않는다. 약한 에이전트는 알려진 사실의 전사와 결정론적 수정은 수행하되, 알려지지 않은 사실을 만들어 채우지 않는다.

가정: 질문에 제시된 소규모 AI 중심 개발팀, 원 발화 기록, 설계 조각, 온톨로지 스키마(TBox), 관계 정의(RBox), 인스턴스(ABox), 용도별 명명 그래프, 작업 뒤 동기화 및 최종 인간 판정을 전제로 한다. 실제 저장소의 현행 온톨로지·권한 구현을 감사한 것은 아니다. 아래 클래스·필드·임계값·ID는 도입 후보이며 이미 승인된 정책이 아니다.

증거 등급: **[규범]** 국제표준이 규정하거나 권고하는 내용, **[실무]** 전문기관의 지침 및 산업 적용 사례, **[실증]** 특정 표본·실험에서 측정한 결과, **[한계/논쟁]** 일반화가 어려운 결과·반례·미해결 논점, **[제안]** 우리 프로젝트의 설계안. 규범의 존재와 그 규범의 인과적 효과에 대한 증거는 다르다. 수치가 없는 곳은 not found로 표시한다. 아래 사례의 수치는 명시한 경우에만 가상의 예시이다.

## 1. 원문 확인과 판본 통제

| 자료 | 확인 사항 | 출처 |
|---|---|---|
| ISO/IEC/IEEE 29148:2018, Systems and software engineering — Life cycle processes — Requirements engineering, 제2판 | 2018년 11월 발행. ISO 카탈로그에는 2024년 재확인 및 개정 예정 단계가 표시된다. §5.2.5 개별, §5.2.6 집합, §5.2.7 언어, §5.2.8 속성 | https://www.iso.org/standard/72089.html ; https://doi.org/10.1109/IEEESTD.2018.8559686 |
| ISO 29148 본문 공개 열람본 | §5.2.5–7의 영문을 대조. 공식 ISO 판매처가 아닌 미러이고 페이지 스크린샷은 로딩 실패하여 추출 텍스트를 대조했다. 정식 유료 원문으로 재확인 권고 | https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf |
| INCOSE Requirements Working Group, Guide to Writing Requirements v4, 2023 | 공식 상점의 완전판은 유료/회원 제공. 공개 Summary Sheet, INCOSE-TP-2010-006-04, June 2023, 7쪽 중 정의·특성·규칙과 교차표 확인. p.2–3 페이지 이미지도 대조 | https://portal.incose.org/Web/iCore/Store/StoreLayouts/Item_Detail.aspx?Category=EBOOKS&iProductCode=GUIDEWRITEREQ ; https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf |
| Montgomery, Fucci, Bouraffa, Scholz, Maalej (2022), Requirements Engineering 27:183–209 | 제시된 논문은 제목에 empirical research가 있으나 일차 실험이 아니라 체계적 매핑 연구. 온라인 출판 2022-02-15 | https://link.springer.com/article/10.1007/s00766-021-00367-z |
| NASA Systems Engineering Handbook, Appendix C, D | 작성·검토 체크리스트 및 검증 행렬의 공개 실무 지침 | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://www.nasa.gov/reference/appendix-d-requirements-verification-matrix/ |

ISO의 특성 이름과 INCOSE의 C/R 번호는 판본에 고정한다. 정의와 규칙의 상세 본문을 무단 전재하는 대신 공식 용어명 및 한국어 의미를 보존하고, 정확한 조항·페이지를 표시한다. 전체 INCOSE 유료판의 상세 예외·부록까지 확인했다는 주장은 하지 않는다: not found(공개 완전판).

### 1.1 요구사항과 발화의 구별

INCOSE v4 Summary Sheet p.1은 기대(needs)와 합의된 의무(requirements), 그리고 문장(statement)과 문장에 속성들을 붙인 표현(expression)을 구분한다. ISO §5.2.3은 초기 기대의 분석 및 변환을 다룬다. [규범/실무] https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf ; https://www.iso.org/standard/72089.html

우리의 용어 제안:
- 발화(Utterance): 사용자가 실제 말한 원문과 문맥. 변경하지 않는 증거.
- 요청(Request): 발화에서 분리한 해결할 문제·희망·질문. 의무 확정 전 상태 포함.
- 필요(Need): 특정 이해관계자가 기대하는 목적·능력.
- 요구사항(Requirement): 시스템 또는 담당 주체가 충족해야 할 합의된 의무. 기능·품질·제약을 포함.
- 요구사항 문장: 의무를 기술한 문장. 표현: 문장 + 근거, 출처, 검증 방법, 적용 조건 등의 속성.
- 설계 결정(Decision): 의무를 충족시키기 위해 선택한 해법 또는 승인한 제약.
- 설계 조각(DesignPiece): 설계 결정의 구체적 기술 단위.
- 사실(Fact): 증거가 붙은 명제. 추정·가정·요구사항·결정을 사실과 혼동하지 않는다.
- 검증(verification): 명시된 규정·요구사항의 충족 증거 확인. 요구사항 검증은 문장과 집합의 품질 확인.
- 타당성 확인(validation): 이해관계자의 실제 의도와 목적에 맞는지 확인. 요구사항 타당성 확인과 제품 타당성 확인을 별도 기록한다.
- 기준선(baseline): 승인되고 변경 이력이 관리되는 특정 요구사항 버전 집합.

표준의 verification/validation 구별 근거: ISO §3.1.25–26, §3.1.36–37; NASA Appendix C–E. https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/

## 2. ISO 29148:2018의 정확한 특성 목록

### 2.1 개별 요구사항 9개 — §5.2.5

[규범] 영문 명칭은 해당 판본의 명칭이다. 한국어 정의는 의미를 유지한 요약 번역이다. 출처(전체 표): https://www.iso.org/standard/72089.html ; 본문 §5.2.5, 인쇄면 12–13: https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf

| ISO 명칭 | 권고 한국어 | 의미 | 우리 검사 질문 |
|---|---|---|---|
| Necessary | 필요성 | 삭제하면 다른 요구사항으로 채울 수 없는 결손이 생기며 현재 적용된다 | 제거했을 때 어떤 상위 목적이 깨지는가? |
| Appropriate | 적절성 | 대상 계층에 맞는 추상도와 상세도이며 불필요한 설계 제약을 피한다 | 이 의무는 사용자·시스템·구성요소 중 어느 수준인가? |
| Unambiguous | 비모호성 | 의도된 해석이 하나로 정해진다 | 둘 이상의 실행 가능한 해석이 있는가? |
| Complete | 완전성 | 해당 의무를 이해하는 데 필수 정보가 갖춰져 있다 | 누가, 무엇을, 언제, 어느 범위에서 수행하는가? |
| Singular | 단일성 | 한 가지 능력·특성·제약·품질 요인을 기술한다 | 서로 독립적인 여러 의무를 함께 담았는가? |
| Feasible | 실현 가능성 | 비용·일정·기술 등 제약 안에서 허용 가능한 위험으로 실현할 수 있다 | 근거 있는 구현 후보와 비용·제약 평가가 있는가? |
| Verifiable | 검증 가능성 | 해당 계층에서 실현 여부를 증명할 수 있다 | 판정 방법과 기대 결과가 있는가? |
| Correct | 정확성 | 변환의 출처인 필요를 정확하게 나타낸다 | 요구사항이 원 의도를 변조·누락·과잉 확장하지 않았는가? |
| Conforming | 규칙 적합성 | 적용되는 승인된 양식과 작성 규칙에 맞는다 | 현재 카탈로그·템플릿 버전에 적합한가? |

중요한 구분:
- singular은 조건을 하나로 제한한다는 뜻이 아니다. ISO §5.2.5 Note 2는 하나의 기능·품질·제약에 여러 적용 조건을 둘 수 있음을 명시한다.
- verifiable은 반드시 숫자가 들어가야 한다는 뜻이 아니다. 수치화는 검증성을 높이지만, 접근 거부나 상태 전이처럼 명확한 이산 판정도 검증할 수 있다.
- appropriate에는 해법 독립성이 포함되지만 상위 설계 결정에 따라 하위 요구사항이 구체화되는 것은 허용된다(§5.2.7).
- traceable, atomic, testable, modifiable, prioritized, implementation-free는 중요한 실무 용어이지만 2018판 §5.2.5의 아홉 개 공식 이름에 임의로 추가하거나 대체하지 않는다. 추적성·속성은 §3.1.23, §5.2.8 등 다른 부분에서 다뤄진다.
출처: https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf

### 2.2 집합 수준 5개 — §5.2.6

| ISO 명칭 | 의미 | 단일 문장 검사로 충분한가? |
|---|---|---|
| Complete | 범위에 필요한 능력·특성·제약·품질이 충분히 표현되고 미해결 TBx가 해소됨 | 아니오 |
| Consistent | 중복·충돌·불필요한 겹침 없이 용어와 단위 체계가 일관됨 | 아니오 |
| Feasible | 전체 의무를 동시에 제약 내에서 실현할 수 있음 | 아니오 |
| Comprehensible | 해당 대상에 기대하는 바와 상위 시스템과의 관계를 이해할 수 있음 | 아니오 |
| Able to be validated | 집합을 만족하면 제약 내에서 실제 필요를 달성할 수 있는지 확인 가능 | 아니오 |

TBx는 TBD(To Be Defined), TBS(To Be Specified), TBR(To Be Resolved) 등을 포괄하는 미확정 표시다. ISO §5.2.6은 진화 중 TBx를 허용하되 집합을 완전하다고 판정하려면 해결해야 한다고 구분한다. 따라서 초기 탐색 단계에서 빈칸이 있다고 요청을 버리는 것과, 완료 선언 때 빈칸을 허용하는 것은 별개의 문제다. [규범] https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf

예: 코드 작업 요청마다 테스트 1개를 붙인다고 해서 삭제·권한·장애 복구·중복 이벤트 처리 등 선언한 시스템 범위 전체가 검증되었다고 볼 수 없다. 이는 본 보고서의 설명용 반례다.

### 2.3 INCOSE v4 C1–C15의 대응

| 범위 | INCOSE 특성 | ISO 대응 |
|---|---|---|
| 개별 | C1 Necessary, C2 Appropriate, C3 Unambiguous, C4 Complete, C5 Singular, C6 Feasible, C7 Verifiable, C8 Correct, C9 Conforming | §5.2.5의 9개 |
| 집합 | C10 Complete, C11 Consistent, C12 Feasible, C13 Comprehensible, C14 Able to be validated | §5.2.6의 5개 |
| 집합 | C15 Correct | INCOSE v4가 별도로 명시; ISO §5.2.6의 독립 목록 항목은 아님 |

INCOSE p.2는 개별·집합을 모두 변환의 결과 및 합의된 의무라는 관점으로 설명한다. C15는 필요·출처·상위 요구사항에서 변환된 집합이 출처를 정확하게 나타내는지를 묻는다. 한 문장씩 올바른 것과 집합 전체가 원 의도에 정확한 것은 동일한 검사가 아니다. https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf

## 3. INCOSE Guide to Writing Requirements v4: 42개 작성 규칙

[실무] 공개 Summary Sheet p.3의 R1–R42를 번호대로 보존했다. 규칙 명칭의 의미를 한국어로 기술하고 우리 검사 방식을 덧붙였다. D = 구조화된 데이터에서 결정론적으로 검사 가능한 부분, W = 경고/휴리스틱, H = 의미 검토. D는 원문의 의미 자체가 아니라 명시된 스키마에서 검증할 수 있는 부분이라는 의미이다. 아래 전체 표의 원출처: https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf (p.3–4). p.4 교차표의 R14 주제 표기는 p.3 및 이미지의 문장부호 규칙과 불일치해 보인다. 여기서는 p.3의 규칙 본문을 우선했다.

| 번호 | 품질 초점 / 규칙 의미 | 우리 적용 |
|---|---|---|
| R1 | 정확성: 합의된 문장 패턴 | D: 타입별 패턴 ID |
| R2 | 능동 표현, 책임 주체 명시 | D/W: actorId 필수, 문장 분석 |
| R3 | 주체와 동작의 적절한 대응 | D/H: 허용 타입과 실제 책임 |
| R4 | 용어 정의 | D: termId 및 용어집 버전 |
| R5 | 영어 정관사 중심의 지시 대상 명확화 | W: 한국어에서는 특정 대상 ID로 대체 |
| R6 | 일관된 측정 단위 | D: quantity와 unitId, 차원 일치 |
| R7 | 모호한 수식어·수량 표현 회피 | W: 빠르게, 적절히, 충분히 |
| R8 | 모호한 면책·회피 표현 회피 | W: 가능하면, 필요할 때 |
| R9 | 범위가 열린 나열 회피 | W: 등, 기타, 포함하되 제한하지 않음 |
| R10 | 간결성: 불필요한 부정사·능력 표현 제거 | W: 불필요한 이중 표현 |
| R11 | 조건·한정절 구별 | D/W: condition AST 별도 슬롯 |
| R12 | 비모호성: 문법 | W: 언어별 문법 검사 |
| R13 | 철자 | W: 용어집 기반 검사 |
| R14 | 문장부호 | W: 언어별 검사 |
| R15 | 논리식 표현 관례 | D: AND/OR/XOR/NOT 구조 |
| R16 | 부정 표현 회피 | W/H: 실제 금지·안전 제약은 예외 |
| R17 | 슬래시 기호 회피(단위·분수 제외) | W: 명시적 논리 연산자로 전환 |
| R18 | 단일성: 한 문장·한 의무와 관련 조건 | D/H: obligation 1개, 의미 분해 검토 |
| R19 | 여러 절을 결합하는 접속 표현 회피 | W: 그리고/또는/하지만/이후 |
| R20 | 목적·이유 표현의 의무 문장 혼입 회피 | D/W: rationale 별도 |
| R21 | 부수 설명을 괄호로 넣는 관행 회피 | W: 속성 또는 정의로 분리 |
| R22 | 집합 구성원을 명시적으로 열거 | D/H: 집합 정의 또는 버전 참조 |
| R23 | 복잡한 행위에 보조 도식·모델·인터페이스 통제 문서 | D/H: 모델 ID와 일치 확인 |
| R24 | 완전성: 모호한 대명사 회피 | W: 그것, 해당, 이거 |
| R25 | 제목에만 의존해 의무 해석하지 않기 | D/H: 독립 렌더링 검사 |
| R26 | 현실성: 달성 불가능한 절대 표현 회피 | W/H: 범위·근거 없는 100% |
| R27 | 조건의 적용성 명시 | D: condition 또는 unconditional |
| R28 | 복수 조건의 논리 구조 명시, 조건 하나에 행동 여러 개를 나열하지 않기 | D/H: 단일 의무에 조건 트리 |
| R29 | 유일성: 요구사항 분류 | D: typeId 필수 |
| R30 | 같은 의무의 중복 표현 방지 | D/H: 정규 구조 동일성/의미 검토 |
| R31 | 추상화: 정당화되지 않은 구현 제약 배제 | H: designConstraint라면 근거 필수 |
| R32 | 전칭 양화: 대상 하나하나를 명확히 표현 | D: forall 및 domain |
| R33 | 허용 범위·공차 명시 | D/H: 연산자, 경계, 단위, 근거 |
| R34 | 정량화: 측정 가능한 성능 목표 | D/H: metric, 대상, 표본, 판정값 |
| R35 | 시간 의존성 명시 | D/H: trigger, start/end, deadline, timebase |
| R36 | 언어 통일: 용어·단위 일관성 및 온톨로지 일치 | D: 식별자·정의 버전 |
| R37 | 두문자어 일관성 | D/W: glossary alias |
| R38 | 불필요한 약어 회피 | W: 승인 용어집 예외 |
| R39 | 프로젝트 작성 지침 준수 | D: styleVersion |
| R40 | 소수 표기 및 유효 자릿수 일관성 | D: 표기·정밀도 규칙 |
| R41 | 모듈성: 관련 요구사항 그룹화 | D/H: 그룹 ID 및 의존관계 |
| R42 | 집합 구조·양식 준수 | D: set schema |

R18/19와 R15/28을 함께 적용해야 한다. 복합 조건을 무조건 분리하면 의미가 바뀐다. R26과 R32 역시 모순이 아니다. 달성 근거 없는 무한 범위 절대 주장을 피하되, 명확히 정의된 유한 대상 집합에 대한 전칭 의무는 보존할 수 있다. R31은 근거 있는 설계 제약을 예외로 한다. R23의 보조 모델은 복잡성을 숨기는 제목 참조가 아니라 의미를 명시하는 보조 증거여야 한다. 이상의 해석은 표의 원규칙에 대한 프로젝트 적용이다.

영어의 a/the, 부정사, 접속사 등의 규칙을 한국어 문자열 금지로 그대로 구현하지 않는다. 예를 들어 한국어에서 주어가 생략된 발화는 원문으로 보존하되 정규 표현의 주체 슬롯을 채우는 방향이 적합하다. 정규 표현에서 R14나 R19 검사로 탐지했다고 원문의 논리 결함까지 확정하지 않는다.

## 4. 실증 근거: 무엇이 측정되었으며 무엇이 아닌가

### 4.1 연구 결과 표

| 연구(저자·연도·학술지/학회) | 설계·관측 결과 | 한계 및 우리 의미 | URL |
|---|---|---|---|
| Montgomery, Fucci, Bouraffa, Scholz, Maalej (2022), Requirements Engineering 27:183–209 | 6개 학술 DB, 검색 6,905편 중 105개 일차 연구; 12개 품질 속성·111개 하위 유형. 정의 14편, 개선 79편, 기존 접근 평가 14편(중복 허용) | 품질 개선 도구 연구가 우세하다. 각 규칙의 독립적 인과 효과는 입증되지 않음 | https://link.springer.com/article/10.1007/s00766-021-00367-z |
| Femmer, Méndez Fernández, Wagner, Eder (2017), Journal of Systems and Software 123:190–213 | Smella, 산업 3개 및 대학 맥락 사례; 평균 precision 59%, recall 82%, 변동 큼 | 경고 도구이지 최종 심사 대체가 아님. 출판사 전문 접근 403, 저자 학위논문의 수록 논문 요약 대조 | https://doi.org/10.1016/j.jss.2016.02.047 ; https://mediatum.ub.tum.de/doc/1346242/445192.pdf |
| Femmer (2017), Requirements Engineering Artifact Quality: Definition and Control, TUM 학위논문 | 특정 산업 작성 지침 기준의 약 52%가 완전 또는 좋은 휴리스틱으로 검사 가능하다는 추정 | 특정 지침에서의 추정이며 전체 ISO 기준의 자동 검사율로 일반화 불가 | https://mediatum.ub.tum.de/doc/1346242/445192.pdf |
| Lucassen, Dalpiaz, van der Werf, Brinkkemper (2016), Requirements Engineering 21:383–403 | AQUSA v1; 18개 기업 1,023개 user story. 탐지기가 한 개 이상 결함으로 표시한 story의 세트 평균 56%; micro recall 93.8%, precision 72.2% | 56%는 탐지 결과이지 실제 결함 발생률이 아니다. 의미 기준을 제외한 부분 검사. v2 예측 97.9%/84.8%는 기존 자료를 수동 보정한 예상치이며 독립 재시험 결과가 아님 | https://link.springer.com/article/10.1007/s00766-016-0250-x |
| Mavin, Wilkinson, Harwood, Novak (2009), IEEE RE | EARS, 항공 엔진 규정 변환 사례. Table 2: 원 발췌 36개 → 변환 47개, 평균 36.9 → 25.6 단어 | 단위 분해와 간결성의 사례. 개수·길이 감소/증가만으로 정확성·결함 감소의 독립적 인과 입증 불가 | https://doi.org/10.1109/RE.2009.9 ; https://www.researchgate.net/publication/224079416_Easy_approach_to_requirements_syntax_EARS |
| Fischbach, Frattini, Mendez, Unterkalmsteiner, Femmer, Vogelsang (2021), PROFES | 104명 RE 실무자, 12개 조건문 해석 설문. 충분조건·필요충분조건, 시간 해석의 불일치; 시스템 지식이 있어도 불일치 지속 | 조건절을 형식화할 때 원 의도 확인이 필요. 조건문 자동 번역이 유일 정답이라고 볼 수 없음 | https://arxiv.org/abs/2109.02063 ; https://doi.org/10.5281/zenodo.5070235 |
| Méndez Fernández 외 (2017), Empirical Software Engineering 22:2298–2338, NaPiRE | 10개국 228개 기업 대상 설문. 미완전/숨은 요구사항 109(48%) 응답, Table 9 | 응답자가 지목한 문제 빈도이지 결함 발생률, 규칙별 인과 효과가 아님 | https://doi.org/10.1007/s10664-016-9451-7 ; https://elib.uni-stuttgart.de/bitstream/11682/8847/3/EMSE-D-15-00239_postprint.pdf |
| Basili 계열 PBR 연구, Computer 33(7):73–79 (2000) | NASA GSFC 전문 개발자 25명 대상 연구 요약; 관점 기반 읽기가 낯선 도메인에서 결함 탐지 개선 | 독립적인 사용자·설계자·시험자 관점의 장점. 해당 개선은 AI 검토자 독립성 실험이 아님 | https://doi.org/10.1109/2.869376 ; https://www.cs.umd.edu/~basili/publications/journals/J79.pdf |
| PBR 재현 연구 (2006), Empirical Software Engineering 11:119–142 | 두 문서 중 한 문서에서 관점 기반 읽기가 체크리스트보다 효과적이지 않았고 두 관점의 발견 결함 집합이 겹침 | 에이전트 수만 늘려서는 안 됨. 실질적 관점의 차이가 중요하다는 가설 | https://www.cs.umd.edu/~basili/publications/journals/J101.pdf |
| Lubos, Felfernig, Tran, Garber, El Mansi, Erdeniz, Le (2024), IEEE RE, 389–397 | LLM과 평가자: 독립 조건 Stopwatch κ=0.4028, DigitalHome κ=0.0486; LLM 판단 공개 후 각각 0.7545, 0.2223 | 평가자에게 답을 먼저 보여주면 독립 일치도와 비교할 수 없음. 일치도는 정확성 아님 | https://doi.org/10.1109/RE59067.2024.00046 ; https://arxiv.org/abs/2408.10886 |
| Paiva, Canedo, Rocha Filho (2026), Requirements Engineering 31, article 7 | OSS 5개 저장소 제목 150개, 2개 LLM×3개 프롬프트, 후보 900개. 독립 인간 평가 50개 표본·5명 | 고품질로 보이는 문장 생성과 원 의도 보존은 다르다. 제목만으로 필요성·정확성 등 전체 특성을 검증하지 않음 | https://link.springer.com/article/10.1007/s00766-026-00462-z |
| Walia, Carver (2009), Information and Software Technology 51:1087–1109 | 요구사항 결함의 원인인 오류를 분류하기 위한 문헌 149편 검토 | 문장 결함과 발생 원인을 별도 분류해야 함. 직접적인 작성 규칙별 효과 연구는 아님 | https://doi.org/10.1016/j.infsof.2009.01.004 |
| Ferrari, Spoletini, Gnesi (2016), IEEE RE | 고객-분석자 인터뷰 34건에서 모호성을 유발한 발화 조각을 분석 | 발화 단계의 문제는 명세 린트만으로 처리하기 어려움 | https://doi.org/10.1109/RE.2016.25 ; https://openportal.isti.cnr.it/doc?id=people______%3A%3Aae0b84432a9951b198ec46f94fe941db |

주의: 위 목록은 일반 검색으로 확인한 대표 증거이며 새 체계적 문헌고찰이 아니다. 학위논문이나 일부 논문의 접근 가능한 초록·저자 공개본을 사용한 경우를 구분했다.

### 4.2 단일성 검사의 오탐과 미탐

Lucassen 외(2016) §5–6에서 원자성·형식 위반으로 탐지된 건의 약 50–60%가 오탐인 범주가 있었다. 원자성 탐지의 실제 반례에는 R&D Manager 같은 역할명 안의 기호(38건), 여러 조건 안에 동사가 등장하는 경우(14건), 품사 분석기의 동사 오분류 등이 포함된다. 단순히 접속사 또는 동사 수로 차단하면 개선보다 새 오류가 발생할 수 있다. https://link.springer.com/article/10.1007/s00766-016-0250-x

이는 원자성 자체가 무의미하다는 결론이 아니다. 그 특성을 표면 문자열 규칙으로 구현하는 데 한계가 있다는 뜻이다. 구조화된 의무를 1개로 제한하고 조건을 별도 구조로 보존하되, 의미 수준의 분해 타당성은 별도로 확인하는 방식을 제안한다.

### 4.3 평가자 간 일치도: 가장 중요한 2026년 직접 근거

Paiva 외(2026)의 연구는 우리 문제와 매우 가깝다. OSS issue 제목이라는 짧은 입력을 명세로 변환하고, ISO 기준 중 3개를 LLM과 독립 인간이 평가했다. §4.6에 따르면 다섯 인간 평가자에게 보정 훈련을 실시한 뒤 50개를 독립 평가했는데도 ordinal Krippendorff α는 0.150–0.394에 그쳤다. 검증 가능성이 최저, 단일성이 최고였다. https://link.springer.com/article/10.1007/s00766-026-00462-z

| 품질 특성 | 인간 평균과 LLM의 Spearman ρ | p | 인간 중앙값과 LLM의 ±1점 일치율 |
|---|---:|---:|---:|
| 비모호성 | 0.326 | 0.021 | 84% |
| 검증 가능성 | 0.424 | 0.002 | 96% |
| 단일성 | 0.488 | <0.001 | 72% |

같은 연구의 정확히 같은 점수 일치율은 34–42%, 인간 평가자별 LLM과의 평균 quadratic-weighted κ 범위는 0.286–0.372였다. LLM은 인간 중앙값보다 평균 0.16–0.36점 높게 평가하는 경향을 보였다(5점 척도). 이 수치는 순위 상관과 점수 일치, 정확성이 별개의 것임을 보여준다. https://link.springer.com/article/10.1007/s00766-026-00462-z

2024 Lubos 외 실험의 κ=0.0486은 **인간 대 LLM 독립 판정**의 값으로 기록한다. 이를 인간-인간 일치도라고 잘못 옮기지 않는다. LLM 판단을 먼저 제공한 조건의 κ 상승도 진실과의 일치 증가를 증명하지 않는다. https://arxiv.org/abs/2408.10886

### 4.4 정립·실무·논쟁·미발견의 구별

| 질문 | 판정 |
|---|---|
| 아홉 개 개별 특성을 준수할 것인가? | [규범] ISO 29148이 제시한다. https://www.iso.org/standard/72089.html |
| 형식·표현 규칙 자동 검사로 일부 결함을 찾아낼 수 있는가? | [실증] 예. Smella, AQUSA에 사례가 있다. https://doi.org/10.1016/j.jss.2016.02.047 ; https://link.springer.com/article/10.1007/s00766-016-0250-x |
| 모든 접속사 제거가 결함률을 줄이는가? | [한계] 단순 탐지 오탐/미탐과 조건 해석 불일치가 확인됨. https://link.springer.com/article/10.1007/s00766-016-0250-x ; https://arxiv.org/abs/2109.02063 |
| 42개 규칙 각각의 결함률 감소, 신뢰구간, 비용 효과 | not found: 규칙별 독립 대조 실험의 완전한 수치표 |
| ISO 개별 9개·집합 5개 전체에 대한 보편적 인간 평가자 일치도 | not found: 확인한 직접 연구는 일부 속성 또는 다른 평가 설계에 한정됨 |
| 규칙 준수 문장과 코드 결함률의 일반적 인과적 관계 | not found: 규칙별 통제 실험에 근거한 보편적 효과량 |
| 한국어 구어→RDF/명명 그래프→AI 개발→인간 최종 채택의 종단 결함률 | not found |
| 필요성·적절성·실현 가능성을 문장만으로 자동 평가하는 검증된 기준 | not found |
| 표준이 요구하는 보편적 요구사항 최대 단어 수, 문서 페이지 수, 린트 합격 점수 | not found |
| 약한 에이전트의 자동 보완이 강한 에이전트의 의미 검토를 대체한다는 연구 | not found |

규칙은 계약에 필요한 명세의 품질 관례로 받아들이되, 모든 규칙의 경제적 효과가 독립 실험으로 입증되었다고 간주하지 않는다.

## 5. 재작성 예시: 발화를 의미를 잃지 않는 명세로

이 절의 문장·ID·수치는 모두 설명용 창작 예시이며 승인된 요구사항이나 실제 측정값이 아니다. 적용 방법의 근거는 ISO §5.2.4–7, INCOSE R1/R18/R19/R27/R28/R31/R33–35, NASA Appendix C이다.
https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf ; https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/

| 기준 | 비정형 발화 | 재작성 예시 | 확인해야 할 점 |
|---|---|---|---|
| 원자성(atomicity, 실무 표현) | 작업 끝나면 그래프도 갱신하고 알림도 보내줘 | REQ-101: 작업 완료가 기록되면 동기화 서비스는 해당 작업 결과를 그래프에 등록해야 한다. REQ-102: 동기화 성공이 기록되면 알림 서비스는 해당 작업의 완료 알림을 생성해야 한다. | 두 동작 사이 의존성이 정말 성공 후 알림인지, 실패 알림도 필요한지 확인. 원 요청에 없던 조건은 후보로 표시 |
| 필요성 | 모든 판에 애니메이션 넣어줘 | 필요 후보: 판의 갱신 상태를 사용자가 식별할 수 있어야 한다. 승인 후보: 판은 마지막 갱신 시각을 표시해야 한다. | 애니메이션은 목적이 아니라 해법일 수 있음. 사용자 확인 전 삭제하거나 대체하지 않기 |
| 단일성 | 검토자가 아니고 테스트도 실패하면 승인 막아 | 한 의무: 판정 서비스는 승인 요청의 자격 조건과 시험 조건이 충족되지 않은 경우 승인 상태 전이를 거부해야 한다. | AND/OR 중 무엇을 뜻하는지 미확정. 표현의 논리부터 결정 |
| 실현 가능성 | 아무리 커도 즉시 그래프 뽑아줘 | 그래프 조회 서비스는 지정된 데이터 규모 및 실행 환경에서 합의한 응답시간 한계를 충족해야 한다. | 규모, 캐시 상태, 하드웨어, 임계값 TBx. 측정 근거 없이 1초로 고치지 않기 |
| 정량화 | 설계도 판 빨리 열려야 해 | (가정 예시) 정의된 환경 E에서 1,000개 노드의 판 조회 요청 100회 중 p95 응답시간은 2.0 s 이하여야 한다. | E, 타이머 시작/끝, 실패 포함 규칙, 표본·백분위 정의, 2초 근거 승인 필요 |
| 해법 독립성 | SPARQL 정규식으로 요청이랑 코드 연결해 | 추적 서비스는 선택한 요구사항에서 승인된 관계 경로를 통해 연결된 구현 증거의 식별자를 반환해야 한다. | SPARQL은 설계 후보, 정규식은 원 요청과 충돌할 수 있음. 명시적 기술 의무라면 제약으로 별도 기록 |
| 검증 가능성 | 승인 못 하게 잘 막아 | 판정 서비스는 변경 제작자가 제출한 동일 변경 버전의 채택 승인 요청을 거부해야 한다. | 실제 승인 권한이 있는 모든 경로(API, CLI 등)의 범위를 정한다 |
| 용어 통일 | 여행표/작업함/작업표 연결 | 작업함(정의된 termId)의 항목과 해당 요구사항 버전의 연결을 표시한다. | 세 표현이 동의어인지 다른 개념인지 용어집 담당자가 결정 |

필요성 검토에서는 제거 반례를 작성한다. 예: 승인자의 독립성을 없앴을 때 자기 변경을 스스로 채택할 수 있다는 금지 위반이 발생한다. 반면 특정 CSS 애니메이션 제거가 승인된 목적의 달성을 방해하지 않는다면 요구사항이 아니라 설계 선택으로 분리할 수 있다. 단, 고객이 해당 애니메이션 자체를 계약 조건으로 지정했다면 유지할 수 있다.

정량화는 숫자를 만드는 행위가 아니라 판정 의미를 확정하는 행위다. 위 p95 예에서 정렬된 관측시간을 t_(1) ≤ … ≤ t_(n)라 하고 nearest-rank 방식으로 p95 = t_(ceil(0.95 n))로 정의할 수 있다. n은 유효 관측 수, t는 초, ceil은 올림이다. n=100이면 95번째 관측값이다. 이는 프로젝트 제안 정의이며 유일한 백분위 구현이 아니다. 타임아웃을 누락하거나 빠른 요청만 취하면 지표가 달라지므로 관측 모집단·실패 처리도 판정 계약에 고정한다.

### 5.1 EARS 기반의 구조화 템플릿

Mavin 외(2009)의 EARS 원논문은 상시·이벤트·상태·비정상 동작·선택 기능에 대한 간단한 구조로 요구사항을 표현한다. https://doi.org/10.1109/RE.2009.9 ; https://www.researchgate.net/publication/224079416_Easy_approach_to_requirements_syntax_EARS

아래는 원문의 문장 패턴을 참고한 한국어 프로젝트 템플릿(원문 전재가 아님).

| 유형 | 우리 템플릿 |
|---|---|
| 상시 | [주체]는 [의무]를 수행해야 한다. |
| 사건 | [사건]이 발생하면 [주체]는 [의무]를 수행해야 한다. |
| 상태 | [상태]인 동안 [주체]는 [의무]를 수행해야 한다. |
| 비정상 | [비정상 조건]이 성립하면 [주체]는 [대응 의무]를 수행해야 한다. |
| 선택 | [기능/구성]이 적용된 경우 [주체]는 [의무]를 수행해야 한다. |
| 복합(우리 확장) | [적용 구성]에서 [상태]이고 [사건]이 발생하면 [주체]는 [의무]를 수행해야 한다. |

슬롯: subject=책임 시스템/주체의 식별자, condition=논리적 적용 조건, event=사건의 발생, state=상태 유지 조건, obligation=한 의무의 의미 구조, object=대상, criterion=판정식/기대 상태. 근거·시험 방법·검증 환경·출처는 별도 속성으로 둔다. 조건이 없으면 빈 문자열이 아니라 명시적인 TRUE를 사용한다.

## 6. 잘 형성된 문장이 틀리는 사례와 분해의 의미 변화

아래 논리식은 원문에서 인용한 데이터가 아니라 직접 구성한 반례·정의다. 조건문의 해석 위험에 대한 실증 근거: Fischbach 외(2021) https://arxiv.org/abs/2109.02063 . 설계 제약과 정확성의 구별 근거: ISO §5.2.5–7 https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf .

### 6.1 형식 검사에 합격해도 틀린 요구사항

| 원래 의도 | 잘 구성됐으나 잘못된 문장 | 오류 |
|---|---|---|
| 작업 결과가 실패하면 실패 기록도 보존 | 동기화기는 성공한 작업의 결과만 그래프에 저장해야 한다 | 범위 축소 및 실패 이력 소실 |
| 제작자 자신은 승인할 수 없음 | 판정기는 제작 에이전트가 제출한 모든 변경을 자동 승인해야 한다 | 금지 방향 역전 |
| 최신 승인된 설계가 보이게 | 판은 가장 최근 수정된 설계를 표시해야 한다 | 수정 시각과 승인 상태 혼동 |
| 관계 경로 기반 연결 | 검색기는 요구사항 문자열을 포함하는 코드 파일을 반환해야 한다 | 명칭 검색을 의미 관계로 오인 |
| 실험 비용을 낮추기 | 시스템은 각 실험에서 반드시 하나의 후보만 검증해야 한다 | 목표를 임의 해법으로 고정 |
| 알려진 사실이 설계에 기록되었는지 확인 | 모든 설계 문서는 2,000자 이상이어야 한다 | 완전성의 대리변수가 목적을 대체 |

문장 형태만 봐서는 어느 것이 정확한지 판정하기 어렵다. 반드시 출처 버전, 의도, 반례, 적용 범위를 확인한다.

### 6.2 AND 조건을 분해하면 더 강한 의무가 된다

A=제작자와 승인자가 다름, B=필수 시험 통과, C=채택 상태 전이. 정리된 원 의미가 (A ∧ B) → C라고 가정한다. 이를 A → C, B → C 두 요구사항으로 쪼개면 다음 차이가 발생한다.

| A | B | C=0일 때 원 식 허용? | C=0일 때 분리식 둘 모두 허용? |
|---:|---:|---|---|
| 0 | 0 | 예 | 예 |
| 0 | 1 | 예 | 아니오 |
| 1 | 0 | 예 | 아니오 |
| 1 | 1 | 아니오 | 아니오 |

여기서 A,B,C는 참=1/거짓=0의 불리언, ∧는 논리곱, →는 함의다. 원래는 두 조건이 모두 성립해야 의무가 발생하지만, 잘못 분리하면 하나만 성립해도 의무가 발생한다. 더구나 승인 금지의 계약이라면 적절한 방향은 C → (A ∧ B)이다. 조건을 만족해도 인간이 기각할 수 있는 정책에서는 (A ∧ B) → C를 요구하면 안 된다.

### 6.3 충분조건과 필요조건

- A → C: A는 C의 충분조건.
- C → A: A는 C의 필요조건.
- A ↔ C: 양방향 모두. ↔는 필요충분조건.
- ¬A → ¬C: A가 없으면 C 금지. 고전 불리언 논리에서 C → A와 동치.
- 승인 허용 조건은 승인 의무가 아니다. 허용(permission), 의무(obligation), 금지(prohibition)를 모델에 구별한다.

예: 시험 통과 시 승인 요청을 접수할 수 있다와 시험 통과 시 승인해야 한다는 다르다. 승인 지연·기각 가능성을 보존한다.

### 6.4 OR, 트랜잭션, 시간 및 양화의 반례

| 원 요구 | 부주의한 분리 | 보존해야 할 구조 |
|---|---|---|
| 장애 시 재시도 또는 관리자 알림 중 하나 | 재시도해야 한다 + 알림을 보내야 한다 | OR/XOR 구분. A∨B는 하나 이상, XOR는 정확히 하나 |
| 변경 내용과 해당 증거를 원자적으로 기록 | 변경 내용 기록 + 증거 기록 | 동일 트랜잭션·실패 롤백이라는 단일 불변조건. 분리 후 독립 시험만 하면 중간 상태를 놓침 |
| 코드 반영 후 시험을 실행 | 코드 반영 + 시험 실행 | 버전 동일성 및 시간 순서 |
| 각 변경에는 해당 버전의 시험 증거가 존재 | 변경이 있다 + 시험 증거가 있다 | ∀x∈Changes ∃e∈Evidence: matches(e,x); x와 e 사이 관계를 보존 |
| 모든 작업이 끝난 뒤 집합을 판정 | 각각 작업 종료 후 판정 | 집합 완료와 개별 완료의 차이 |
| 실패하지 않으면 재시도하지 않음 | 부정문 금지 때문에 항상 재시도 | 금지·예외 의미를 보존. 문체 규칙을 예외 처리 |

∀는 모든, ∃는 존재, ∈은 집합 소속이다. matches(e,x)는 증거 e가 변경 x의 요구사항·구현 버전과 맞는 관계를 뜻한다.

시간 예시: 사건 A 발생 시각 t_A 뒤 t_B−t_A ≤ Δ이며 t_B ≥ t_A인 B를 요구할 수 있다. t_A,t_B,Δ는 같은 기준시계의 초 단위 값이고 Δ는 승인된 최대 지연이다. B의 누락도 실패 처리한다. 단순한 A→B는 시각·순서를 표현하지 못한다.

### 6.5 분해 전후의 동치 판정

원 의미를 F, 분리한 의무들을 F_1,…,F_k, 적용 도메인 제약을 D라고 하면 분해의 안전 조건(프로젝트 제안)은

$$D\models F\leftrightarrow\bigwedge_{i=1}^{k}F_i$$

이다. k는 분리 의무의 수, ⊨는 논리적 함의, ∧는 모든 하위 의무의 논리곱. 검사 가능한 유한 불리언 모델에서는 D ∧ (F XOR (F_1 ∧ … ∧ F_k))를 만족하는 사례가 있는지 찾는다. 사례가 존재하면 분해는 의미 동치가 아니다. 복잡한 상태·시간·트랜잭션은 실제 시스템 모델을 필요로 한다. 형식화되지 않은 구어 발화에 이 조건을 자동 적용해 동치를 증명했다는 주장을 하지 않는다.

반대로 A→(B∧C)와 (A→B)∧(A→C)는 고전 불리언 논리에서 동치이다. 그러나 같은 트랜잭션·시간·객체 결속 등 별도의 의미가 있다면 그 조건도 명시적으로 함께 모델링해야 한다.

## 7. 그래프 기록 설계: TBox/RBox/ABox와 목적별 명명 그래프

[제안] 현재 시스템의 실제 URI 및 스키마는 확인하지 않았으므로 아래는 후보이다. RDF 그래프 검증은 W3C SHACL Recommendation(2017), 경로 질의·그래프 선택은 SPARQL 1.1 Recommendation(2013), 출처 기록은 PROV-O Recommendation(2013)을 활용한다. https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/prov-o/

### 7.1 객체 및 관계

| 객체 | 핵심 속성 | 관계 예시 |
|---|---|---|
| Utterance | id, 원문, 발화자, 시각, 대화 참조 | hasRequest |
| RequestVersion | stableId, version, scope, sourceSpan | derivedFrom Utterance |
| NeedVersion | 목적, 이해관계자, 근거 | derivedFrom RequestVersion |
| RequirementVersion | id, version, pattern, statement, obligation, condition, kind, level | derivedFrom Need/RequirementVersion |
| DecisionVersion | 대안, 채택 이유, 권한, 의존관계 | addresses RequirementVersion |
| DesignPieceVersion | 내용, hash, version | realizes DecisionVersion |
| ChecklistItemVersion | 검토 기준, 적용 대상, 판정 | checks RequirementVersion 또는 DesignPieceVersion |
| CodeChange | commit SHA, 경로, 심볼 ID | implements DesignPieceVersion |
| VerificationCaseVersion | 입력, 기대 출력, 판정식, 적용 조건 | verifies RequirementVersion |
| TestRun | 실행 환경, 코드 SHA, 데이터 hash, 실제 결과, 로그 참조 | executes VerificationCaseVersion; tests CodeChange |
| AdoptionVerdict | 판정, 검토자, 승인자, 근거, 시간 | judges RequirementSetVersion 또는 ChangeVersion |
| GlossaryTermVersion | canonicalId, 정의, aliases, unit/dimension | usedBy 요구사항·설계 |
| RuleVersion / Finding | 규칙 버전, 평가기 버전, 결과, 설명, 증거 | appliesTo; evaluatedBy; basedOn |
| FactVersion | subject, predicate, object/value, 출처, 상태 | documentedBy DesignPieceVersion |
| OpenIssue / Exception | 미확정 슬롯, 근거, 담당, 위험, 해소 조건 | blocks / waives |

하나의 안정 ID와 여러 버전 URI를 분리한다. 채택이나 검증은 안정 ID만 가리키지 않고 승인한 정확한 버전을 가리킨다. 개정 전 승인·검증 이력을 보존하되 새 버전에서 자동 상속된 PASS로 간주하지 않는다.

명명 그래프 제안:
- g:schema(TBox), g:relations(RBox), g:glossary:{version}, g:rules:{version}
- g:request:{id}:{version}, g:spec:{baseline}, g:design:{snapshot}
- g:implementation:{commit}, g:verification:{run}, g:review:{snapshot}
- g:fact:{snapshot}, g:issues:{snapshot}, g:provenance:{snapshot}

명명 그래프는 출처·범위·버전 분리에 도움이 되지만 이름만으로 그 내용의 진실성이나 변경 불변성이 보장되지는 않는다. 버전 고정, 해시, 권한 통제, 출처 확인을 별도 설계한다. RDF/SHACL의 검증은 명시한 데이터 그래프와 shapes graph에 한정된다. https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/prov-o/

### 7.2 정규 요구사항 레코드 예시

```yaml
id: REQ-APPROVE-001
version: 1
status: candidate
level: system
kind: behavioral-constraint
source:
  utteranceId: UT-EXAMPLE-001
  sourceSpan: "제작자가 자신의 변경을 승인하지 않도록"
  needId: NEED-INDEPENDENCE-001@1
patternId: CONDITIONAL@1
actorId: SYSTEM-VERDICT-SERVICE
condition:
  operator: EQ
  left: approval.requesterPrincipalId
  right: change.makerPrincipalId
obligation:
  modality: MUST
  action: REJECT
  object: approvalRequest
statementKo: "승인 요청자의 주체 ID와 변경 제작자의 주체 ID가 같으면 판정 서비스는 승인 요청을 거부해야 한다."
rationale: "제작과 승인 분리"
glossaryVersion: glossary@1
ruleCatalogue: R003-Q@0.1.0
assumptions: []
verification:
  method: test
  caseId: VC-APPROVE-001@1
  expected: approvalDenied
  subjectVersion: REQ-APPROVE-001@1
semanticReview: pending
```

이 레코드는 발화 자체를 확정 명세로 올리지 않고 candidate로 보존한다. 사용자-프로세스-모델의 ID 매핑(동일 에이전트가 이름만 바꾼 경우 포함)과 다중 제작자, 승인 API 외 우회 경로는 추가로 정의할 사항이다. 신원 기반 검사에서 문자열 ID의 단순 불일치는 충분하지 않다. 실제 인증 주체와 권한 관계를 고정한다. NIST SP 800-53 Rev.5 AC-5의 직무 분리 및 접근 권한 분리 원칙 참고: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

### 7.3 경로 검사: 문자열이 아닌 관계

권고 경로(관계의 방향을 아래처럼 정의하는 경우):

RequirementVersion ← addresses — DecisionVersion ← realizes — DesignPieceVersion ← implements — CodeChange ← tests — TestRun — executes → VerificationCaseVersion — verifies → RequirementVersion

요구사항 버전과 연결된 설계·코드·시험 증거가 존재할 뿐 아니라 해당 TestRun이 동일 요구사항을 검증하는 CaseVersion을 실행했는지 확인한다. 다른 요구사항의 통과한 시험을 연결하여 경로의 빈칸을 메우지 않는다.

SPARQL 예시(가상의 URI, 명시적으로 구성한 검증 스냅샷에 대한 질의). 채택 대상 개별 구현 의무의 부적합 경로를 찾는다. 실제 데이터에서 여러 변경의 조합을 요구하는 경우 coverage를 별도로 검사해야 한다.

```sparql
PREFIX ex: <https://example.invalid/vcca/>
SELECT DISTINCT ?r WHERE {
  GRAPH ex:sealedSnapshot {
    ?r a ex:RequirementVersion ;
       ex:inScope ex:BaselineCandidate ;
       ex:requiresImplementation true .
    FILTER NOT EXISTS {
      ?d ex:addresses ?r .
      ?p ex:realizes ?d .
      ?c ex:implements ?p ; ex:commitSha ?sha .
      ?v ex:verifies ?r .
      ?run ex:executes ?v ;
           ex:tests ?c ;
           ex:testedCommitSha ?sha ;
           ex:result ex:Pass .
    }
  }
}
```

?sha는 동일한 RDF 값으로 결합되는 commit SHA이다. 실서비스에서는 그래프별 출처를 보존한 스냅샷을 물질화하거나 GRAPH 절을 명시한다. 임의 default union에 기대지 않는다. 검증 결과의 부재는 현실 세계의 미구현을 증명하는 것이 아니라 현재 선언한 스냅샷에서 증거 경로가 없음을 의미한다. SPARQL 문법과 부정 존재 검사 근거: https://www.w3.org/TR/sparql11-query/

### 7.4 SHACL Core 형식 검사 예시

```turtle
@prefix ex: <https://example.invalid/vcca/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:RequirementShape a sh:NodeShape ;
  sh:targetClass ex:RequirementVersion ;
  sh:property [
    sh:path ex:statementKo ; sh:minCount 1 ; sh:maxCount 1 ;
    sh:datatype xsd:string ; sh:minLength 1
  ] ;
  sh:property [
    sh:path ex:actor ; sh:minCount 1 ; sh:maxCount 1 ;
    sh:nodeKind sh:IRI
  ] ;
  sh:property [
    sh:path ex:obligation ; sh:minCount 1 ; sh:maxCount 1 ;
    sh:class ex:Obligation
  ] ;
  sh:property [
    sh:path ex:source ; sh:minCount 1 ; sh:nodeKind sh:IRI
  ] ;
  sh:property [
    sh:path ex:ruleVersion ; sh:minCount 1 ; sh:maxCount 1 ;
    sh:nodeKind sh:IRI
  ] .
```

이는 개수·타입 검사 예시일 뿐 의미적 단일성, 필요성, 실현 가능성을 검증하지 않는다. 문자열 1글자 이상 검사도 비어 있는 슬롯 탐지의 예일 뿐 문장 완전성의 점수가 아니다. W3C SHACL https://www.w3.org/TR/shacl/

## 8. 버전형 품질 규칙 카탈로그: R003-Q@0.1.0

[제안] 표준 명칭/판본, 실제 검사항목 ID, 검사 알고리즘을 분리한다. 규칙이 바뀌면 과거 결과가 새 규칙의 결과로 바뀌지 않도록 검사 시점의 버전과 입력 hash를 보존한다.

등급 D=정해진 입력과 알고리즘에서 결정적 판정, W=발견 후보 경고, H=문맥/증거에 대한 독립 검토. B=채택 차단, Wn=경고(검토 필요), Hn=미판정 상태에서 채택 차단. 단, 적용 제외 N/A는 범위·이유와 승인 근거가 있어야 한다. 아래 카탈로그의 번호와 정책은 우리 제안이다.

| ID | 대상/기준 | 판정 방법 | 등급/차단 | 외부 규범 대응 |
|---|---|---|---|---|
| Q01 | 출처 | source URI, 원문 위치, 출처 hash 존재 및 해석 가능 | D/B | ISO Correct/Necessary |
| Q02 | 식별·버전 | stableId/version 유일, 변경 이전 버전 보존 | D/B | ISO §5.2.8 |
| Q03 | 양식 | 허용 pattern과 kind, actor·obligation 필수 | D/B | ISO Conforming, INCOSE R1–3 |
| Q04 | 용어 | termId 및 glossaryVersion 해석, 폐기어 상태 확인 | D/B | R4,R36–40 |
| Q05 | 단일성 | obligation 노드 정확히 1개 | D/B | C5,R18 |
| Q06 | 의미 분해 | 독립 의무·조건·결합 표현, 분해 동치 반례 | W/Hn | R15,R18–19,R28 |
| Q07 | 적용 조건 | TRUE 또는 well-typed AST; 각 참조 정의 | D/B | R11,R27–28,R32 |
| Q08 | 표면 모호성 | 버전 고정 한국어 경고 사전·토큰 검사 | W/Wn | R7–10,R17,R19,R24 |
| Q09 | 논리 해석 | 충분/필요/양방향, OR/XOR, 금지, 시간, 양화 검토 | H/Hn | R15,R27–28,R32,R35 |
| Q10 | 필요성 | 근거 존재 + 삭제 반례 또는 상위 의무/법적 제약 확인 | D+H/Hn | C1 |
| Q11 | 수준 적절성 | 계층·대상 타입 일치; 정당화 없는 구현 강제 검토 | D+H/Hn | C2,R31 |
| Q12 | 의무의 완전성 | 종류별 필수 슬롯·환경·조건·대상·범위 채움 | D+H/Hn | C4,R23–25,R27 |
| Q13 | 측정 계약 | 수량·단위·차원·경계·비교자·표본·결측 처리 | D+H/Hn | R6,R33–35 |
| Q14 | 실현 가능성 | 비용·시간·기술·위험 근거의 존재 및 평가 | H/Hn | C6,C12 |
| Q15 | 검증 가능성 | case/method/expected와 의무의 의미 대응, 실행 가능성 | D+H/Hn | C7 |
| Q16 | 정확성 | 원 요청/필요/상위 버전과 의미 비교 | H/Hn | C8,C15 |
| Q17 | 미확정 | 적용 TBx가 열려 있는 기준선 채택 차단 | D/B | ISO §5.2.6 Complete |
| Q18 | 중복 | 정규화된 구조의 동일 hash 경고, 의미 중복 검토 | D+H/Hn | C11,R29–30 |
| Q19 | 집합 충돌 | 동일 대상·겹치는 조건의 상반 의무 또는 교집합 없는 범위 | D 제한적+H/Hn | C11 |
| Q20 | 집합 범위 | 승인된 need/기능/경계/의도 시나리오별 대응 증거 | D+H/Hn | C10,C14,C15 |
| Q21 | 공동 실현 | 전체 용량·예산·시간·보안의 동시 제약 검사 | H/Hn | C12 |
| Q22 | 집합 가독성 | 구조·그룹·관계·독립 렌더링과 검토 가능성 | D+H/Hn | C13,R41–42 |
| Q23 | 증거 경로 | 버전 고정 typed path 및 필요 경로의 집합 coverage | D/B | ISO §3.1.23 |
| Q24 | 드리프트 | 변경의 영향 범위 및 최신 승인/시험 증거 유효성 | D+H/Hn | 추적성 및 형상 관리 |
| Q25 | 자기 승인 금지 | 작성/제작 주체 집합과 채택 승인 주체의 불일치 강제 | D/B | 프로젝트 직무 분리 정책 |
| Q26 | 알려진 사실 기록 | 필수 사실 집합의 증거와 설계 조각의 연결 | D+H/Hn | C4,C10,C15 |
| Q27 | 예외 | 승인자·근거·범위·만료·완화 조치 검증 | D+H/Hn | ISO tailoring 개념, 프로젝트 정책 |

외부 기준 전체 표의 대응 근거: ISO §3.1.23, §4.5, §5.2.5–8 https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf ; INCOSE v4 pp.2–4 https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf ; NASA Appendix C/D https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; NIST AC-5 https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final .

카탈로그 항목 레코드:

```yaml
ruleId: Q13
version: 0.1.0
catalogueVersion: R003-Q@0.1.0
sourceStandard: ISO/IEC/IEEE 29148:2018
sourceClause: "5.2.5 Verifiable"
sourceGuide: INCOSE GtWR v4
sourceRules: [R6, R33, R34, R35]
applicableTo: quantitative-requirement
detector: quantity-contract-check@1
severity: blocking
mode: deterministic-plus-semantic-review
positiveFixtures: [Q13-pass-01]
negativeFixtures: [Q13-fail-missing-unit, Q13-fail-unknown-population]
exceptionPolicy: requires-independent-approval
```

규칙 버전, 실행기 hash, 적용 범위, 예외 정책, 반례 fixture, 원문 URL, 승인 결정을 필수 속성으로 보존한다. 카탈로그 개정은 기존 요구사항을 자동 수정하지 않는다. 이전 검사와 신규 검사의 차이를 영향 보고서로 만든다.

## 9. 결정론적 린트 및 독립 인간 검토

### 9.1 처리 순서

1. 발화 원문과 문맥을 불변 기록한다. 요청/질문/선호/사실/제약을 후보 분류한다.
2. 요청의 필요 및 후보 의무를 추출한다. 변환된 모든 정보에 근거 링크, 추정 상태 또는 TBx를 부여한다.
3. 정규 구조에서 문장을 생성한다. 용어·단위·양식·조건 AST의 형식을 린트한다.
4. 의미 검토 에이전트는 제작자 판정을 보지 않고 원 발화와 후보 문장을 비교한다. 분해의 반례·추가/누락 의도를 작성한다.
5. 집합 검토는 상위 필요 coverage, 충돌, 누락, 양립 가능성을 검사한다.
6. 기준선 후보에 설계·시험의 계획 경로를 생성한다. 코드/시험은 해당 작업 수행 후 실제 증거로 연결한다.
7. 동기화 직후 설계-코드-시험 드리프트를 검사한다.
8. 인간에게 미해결 문제·대안·근거·독립 검토 결과를 모아 제공한다. 인간은 최종 채택·기각·보류를 결정한다.

근거: INCOSE의 변환/검증 구분 https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf ; ISO §5–6 https://www.iso.org/standard/72089.html ; 독립·공개 후 평가 차이 https://arxiv.org/abs/2408.10886 .

### 9.2 기계 검사 결과의 의미

| 상태 | 정의 |
|---|---|
| PASS | 검사에 필요한 증거가 있고 해당 검사 기준을 만족함 |
| FAIL | 명시적 위반 증거가 있음 |
| UNKNOWN | 정보나 의미 판정이 부족함 |
| NA | 규칙이 해당 요구사항 종류/범위에 적용되지 않으며 이유가 기록됨 |
| WAIVED | 승인된 제한적 예외, 원 FAIL/UNKNOWN과 구별해 보존 |
| STALE | 요구사항·증거·용어집·규칙 버전이 바뀌어 재평가가 필요함 |

형식 PASS와 의미 PASS를 따로 기록한다. 필수 검사에 UNKNOWN 또는 STALE가 있으면 자동 채택하지 않는다. 검사기 장애, 타임아웃, 그래프 적재 실패는 PASS가 아니라 UNKNOWN/실행 오류이다.

다음은 동일 입력 스냅샷·카탈로그·실행기·토큰화·단위 사전에서 재현 가능한 규칙의 예다.
- 필수 속성, 타입, 카디널리티, 정규화 ID/버전, URI 존재 검사.
- 같은 명명 스냅샷에서 허용 간선만 이용한 경로 검사.
- 단위 사전 차원과 변환계수, 수치 비교자의 범위·포함 경계.
- 정규화된 구조의 동일성. 의미 동치 여부는 일반적으로 별도 판단.
- 적용 조건이 겹치는 제한된 수치 구간의 교집합 검사.
- 동일 주체 ID의 직접 자기 승인 차단(실제 인증·권한 모델이 정의되어야 함).
- 예정된 검증 증거의 필수 조건과 실행 SHA 일치 검사.

표면 문장 분석은 경고: '등', '빠르게', '적절히', '가급적', '항상', '및', '또는', '/', 괄호. 허용 사전의 고유명·단위·정의된 상태·금지 표현은 제외한다. 규칙마다 matched span과 개선 후보를 남긴다. 검색 결과를 곧바로 결함으로 확정하지 않는다. 근거: AQUSA 오탐 사례 https://link.springer.com/article/10.1007/s00766-016-0250-x .

### 9.3 약한 에이전트의 보완 가능 범위

| 결손 | 자동 보완 가능 | 제한 |
|---|---|---|
| ID 형식/버전 누락 | 예: 저장소 발급기로 생성 | 의미 관계를 새로 추정하지 않기 |
| 이미 정의된 용어의 별칭 | 예: 승인된 유일 매핑 사용 | 다의어는 후보 및 UNKNOWN |
| 근거에 존재하는 사실의 미기재 | 예: 정확한 출처 span과 연결하여 전사 | 문맥이 다르면 검토 |
| 누락된 필수 조건 | 근거에 동일 조건이 명시된 경우만 | 없는 조건을 창작하지 않기 |
| 요구사항 간 참조 | 확정된 관계를 복사 | 이름 유사성으로 연결 확정 금지 |
| 성능 목표/단위 | 근거에 승인된 목표가 있을 때만 | 수치·공차·측정 모집단을 임의 결정 금지 |
| 잘못된 요구사항 분리 | 논리 구조가 고정되어 동치를 검사할 수 있는 범위 | 원 의미 불명확하면 검토 |

기계적인 복구와 의미 있는 결정은 다른 작업 타입으로 기록한다. 문장 생성 에이전트가 판정 상태를 직접 PASS로 변경할 권한을 갖지 않도록 권한을 분리한다. 이 정책은 제안이며 자동 보완 효과량 not found.

### 9.4 사람의 검토가 필요한 예외

| 검토 예외 | 검토자가 결정할 질문 | 처리 |
|---|---|---|
| 필요성이 불명확 | 제거하면 실제로 무엇이 깨지는가? | 목적 확인 또는 기각 |
| 목표가 충돌 | 성능, 비용, 정확성 중 무엇을 양보하는가? | 대안/우선순위 결정 |
| 조건 해석 불일치 | 필요조건인가, 충분조건인가, 둘 다인가? | 진리표·반례 승인 |
| 합법·안전·보안의 부정 의무 | 금지를 긍정문으로 변환하면 의미를 잃는가? | 원 의미 보존, 문체 예외 |
| 요구한 구현 기술 | 계약 제약인지 에이전트가 선택한 구현인지? | 근거 있는 designConstraint로 승격 |
| 여러 동작의 결속 | 트랜잭션·공통 대상·순서·동일 버전을 보존하는가? | 그룹 불변조건·공동 시험 |
| 미확정 성능치 | 무엇을 어디서 어떻게 측정하는가? | 탐색 허용, 채택 기준선의 해당 슬롯 차단 |
| 그래프에 없는 원 의도 | 원문에서 실제로 확인 가능한가? | 추정과 사실 분리, 사용자 결정 후보 |
| 심각한 드리프트 | 명세 변경인지 구현 오류인지? | 재판정 및 영향 분석 |

제작자=검토자=승인자 한 에이전트라는 구조를 금지한다는 프로젝트 전제에 맞게, 다른 이름의 같은 에이전트 또는 같은 인증 주체는 독립으로 보지 않는다. 검토자는 원문과 후보만 보고 먼저 결함을 작성하고, 그다음 제작자의 근거를 열어 비교한다. 최종 승인자는 제작에 참여한 주체와 분리하며 최종 인간이 직접 제작에도 참여한 경우에는 독립 승인자를 확보할 때까지 채택 보류하도록 권고한다. 이는 NIST 직무분리의 일반 원칙을 차용한 우리 정책으로 ISO 29148 자체가 AI 제작자-승인자 분리를 명시한다는 뜻은 아니다. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final ; https://arxiv.org/abs/2408.10886

예외 레코드는 ruleVersion, targetVersion, 위반 유형, 근거, 적용 범위, 위험, 대안, 만료/재검토 조건, 승인 주체를 담는다. 예외가 원 판정을 삭제하지 않게 한다. 자기 승인, 증거 위조, 의도적으로 숨긴 미확정 정보는 현 정책상 면제 불가로 권고한다.

## 10. 완전성·결함·검증 성과를 측정하는 식

이 절의 coverage, gate, drift 지표는 프로젝트 제안 정의로서 ISO의 공식 수식이 아니다. 표준은 개념 및 검토 관점을 제공한다. https://www.iso.org/standard/72089.html ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/

### 10.1 알려진 사실의 완전성: 문서 길이를 쓰지 않는다

스냅샷 b에서 해당 설계 범위의 기록 의무가 승인된 사실 집합을 K_b, 동일 범위·버전의 설계 조각에 정확한 출처와 함께 기록된 사실의 부분집합을 W_b라 하면,

$$C_{known}(b)=\frac{|K_b\cap W_b|}{|K_b|}.$$

| 기호 | 의미 |
|---|---|
| b | 버전 고정 기준선 |
| K_b | 기록이 필요하다고 사전 확정된 알려진 사실의 고유 ID 집합 |
| W_b | 문서화되었고 내용 일치와 증거가 검토된 사실 ID 집합 |
| |·| | 중복 없는 원소 개수 |
| C_known | 무차원 비율, 0–1 |

단순 documentedBy 링크만 존재하면 W_b에 포함하는 것이 아니라 문서의 의미·버전 일치가 검토되어야 한다. 예를 들어 K_b=10개, 기록 확인 8개이면 0.8이며 문서 길이와 무관하다. K_b가 비어 있을 때는 N/A로 보고 분모 0을 100%라고 하지 않는다. K_b가 작은 것으로 조작되지 않도록 누가 언제 어떤 범위에서 선정했는지 보존한다. 아직 알려지지 않은 사실이나 잠재 니즈에 대한 완전성은 이 식으로 주장할 수 없다.

동시에 Unsupported = |W_claimed \ K_b|를 기록할 수 있다. W_claimed는 설계에 사실로 주장된 고유 명제 집합이며 차집합은 해당 기준선의 승인된 사실에 없는 후보이다. 이 값이 곧 거짓말 수는 아니다. 신규 사실 후보의 근거 확인을 요청하는 수치이다.

### 10.2 필요·추적·검증 coverage

$$C_{need}=\frac{|\{n\in N: \operatorname{covered}(n)\}|}{|N|},\qquad
C_{path}=\frac{|\{r\in R_{impl}:\operatorname{pathOK}(r)\}|}{|R_{impl}|}.$$

$$C_{verify}=\frac{|\{r\in R_{due}:\operatorname{evidenceOK}(r)\}|}{|R_{due}|}.$$

N=선언 범위에서 승인된 필요의 집합, R_impl=구현 증거가 필요한 요구사항 버전 집합, R_due=해당 채택 관문에서 검증을 완료해야 하는 요구사항 버전 집합. covered는 필요를 충분히 표현하는 요구사항들의 의미 검토까지 통과했다는 판정, pathOK는 허용된 버전 고정 경로가 존재하고 필요 연결이 빠지지 않았다는 판정, evidenceOK는 필요한 검증 케이스 전체에서 해당 구현 버전에 적용되는 유효한 합격 증거가 있다는 판정이다. 모두 무차원 비율, 분모 0은 N/A.

도달 가능한 간선 하나가 있다와 필요를 충분히 충족한다는 다르다. 계획된 경로와 실행된 경로도 분모를 구별한다. 단계별 coverage를 별개로 보고하고 같은 요구사항이 여러 테스트와 연결될 때 분자에서 중복 계산하지 않는다. 근거: NASA Requirements Verification Matrix https://www.nasa.gov/reference/appendix-d-requirements-verification-matrix/ ; ISO 추적 개념 https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf .

### 10.3 드리프트와 승인

$$C_{stale}=\frac{|\{r\in R_{affected}:\operatorname{stale}(r)\}|}{|R_{affected}|}.$$

R_affected=변경된 설계·코드·용어·규칙의 명시된 영향 경로로부터 도달하는 요구사항 버전 집합. stale=요구되는 증거의 버전·유효성·검토 상태가 일치하지 않음. 0은 알려진 영향 집합에서 낡은 증거가 없음을 뜻하며 미발견 영향이 없다는 증명은 아니다.

채택 관문(제안): b에 대해 적용되는 차단 검사 집합 B_b, 원 제작 주체 집합 M_b, 승인 주체 a_b, 인간의 채택 의사 H_b를 정의한다.

$$Adopt(b)=H_b\land(a_b\notin M_b)\land\bigwedge_{q\in B_b}resolved(q,b).$$

H_b=인간이 해당 버전의 채택을 명시적으로 승인했으면 참. resolved=해당 검사가 PASS이거나 예외 허용 규칙에 대해 현재 유효한 독립 승인 예외가 존재. 자기 승인·증거 위조·필수 근거 부재는 예외 불가 권고. 이 식은 성공률 목표가 아니라 논리적 정책이다. 표준 근거가 아니라 프로젝트의 요구에 대한 구현 제안이며 직무 분리 원칙 참고: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

### 10.4 린트 성능 및 결함률

독립적으로 라벨링한 평가 단위(예: 요구사항 버전×규칙×해당 결함 위치)를 먼저 고정한다. TP=실제 결함을 탐지, FP=비결함을 결함으로 탐지, FN=실제 결함을 놓침, TN=비결함을 비결함으로 판정. UNKNOWN은 분리 보고하고 몰래 제외하지 않는다.

$$Precision=\frac{TP}{TP+FP},\quad Recall=\frac{TP}{TP+FN},\quad F_1=\frac{2TP}{2TP+FP+FN}.$$

$$FalsePositiveRate=\frac{FP}{FP+TN},\quad Accuracy=\frac{TP+TN}{TP+FP+FN+TN}.$$

모든 값은 무차원, 분모 0은 N/A. precision과 1−FPR은 서로 다른 지표다. 예: TP=80, FP=20, FN=20이면 precision=recall=F1=0.8. 이 값은 가상 예시이며 실험 결과가 아니다. 연구의 micro 평균은 합산된 TP/FP/FN으로, macro 평균은 세트별 지표 평균으로 계산한다. AQUSA 연구의 측정 방식 및 차이: https://link.springer.com/article/10.1007/s00766-016-0250-x .

결함 지표 제안:

$$D_{req}=\frac{|\{r\in R: d(r)>0\}|}{|R|},\quad Density_{100}=100\frac{\sum_{r\in R}d(r)}{|R|}.$$

R=평가한 요구사항 버전 집합, d(r)=독립적으로 확정된 고유 결함 건수. D_req는 결함을 하나 이상 포함한 요구사항의 비율, Density_100은 요구사항 100개당 결함 건수이며 100을 초과할 수 있다. 도구 경고 수는 확정 결함 수와 따로 기록한다. 생성 후 결함률, 린트 수정 후 결함률, 구현 이후 원 요구 오류로 인한 재작업을 별도 계측한다. 집합 결함의 경우 세트당 충돌 수/미커버 필요 수 등 분리 지표를 사용한다.

### 10.5 독립 평가자 일치도

Cohen (1960), Educational and Psychological Measurement 20:37–46. 두 평가자가 같은 평가 단위에 범주 라벨을 붙일 때:

$$\kappa=\frac{p_o-p_e}{1-p_e},\qquad p_e=\sum_{j=1}^{m}p_{1j}p_{2j}.$$

p_o=실제 일치 비율, m=범주 수, p_1j와 p_2j=평가자 1,2가 범주 j를 부여한 주변 비율, p_e=주변 분포로 계산한 우연 일치 기대 비율. p_e=1이면 식 정의 불가. 출처: https://doi.org/10.1177/001316446002000104 .

다수 평가자·서열 점수에는 ordinal Krippendorff α를 사용할 수 있다.

$$\alpha=1-\frac{D_o}{D_e}.$$

D_o=선택한 거리 함수에 의한 관측 불일치, D_e=주변 분포에서 기대되는 불일치; 같은 단위, D_e=0이면 일반식 정의 불가. 거리 함수와 결측 처리 규약을 고정한다. Krippendorff (2011), Computing Krippendorff's Alpha-Reliability, https://repository.upenn.edu/asc_papers/43 ; 적용 실례: https://link.springer.com/article/10.1007/s00766-026-00462-z .

일치도는 진실을 증명하지 않는다. 두 평가자가 같은 오류를 범할 수 있으며 한쪽 판단을 다른 쪽에 먼저 제공하면 독립성이 사라진다. 평가 데이터 원본, 독립 결과, 합의 후 라벨, 이견 해소 이유를 모두 보존한다. https://arxiv.org/abs/2408.10886

## 11. 우리 개발 환경에서의 검증 실험 설계

[제안] R003-Q 초기 도입의 효과를 아직 측정하지 않았으므로 수치를 약속하지 않는다. 기존 작업 이력을 사용하되 동일 작업의 변형본이 학습·검증 세트에 동시에 들어가지 않도록 원 요청 기준으로 분리한다.

| 실험 팔 | 처리 |
|---|---|
| A 기준 | 현재 구어 요청→명세 흐름 |
| B 구조화 | 승인된 템플릿·필수 슬롯·용어집·출처 링크 |
| C 자동 검사 | B + 결정론적 graph lint 및 표현 경고 |
| D 독립 검토 | C + 원문 대조 의미 검토·집합 검토 |
| E 인간 최종 검토 | D + 최종 인간의 예외/선택/채택 |

동일 원 요청에서 나온 후보를 짝으로 비교한다. 요청별로 길이, 결함 유형, 품질 위험, 언어, 시스템 계층을 기록한다. 평가자는 어떤 팔인지 가급적 가린다. 코드 작성 이전에 요구사항 결함을 확정하고, 이후 실제 채택에서 오류가 발생한 경로를 연결해 추적한다. 검사기가 찾아낸 경고만 골라 평가하지 않고 모든 표본의 독립 검토를 수행한다.

주요 결과:
- 확정 의미 결함률, 의도 추가·누락·반전 건수.
- 개별/집합의 결함별 precision·recall 및 미판정율.
- 잘못 분리한 요구사항 수, 교정에 든 시간.
- 알려진 사실 coverage, 필요·경로·시험 coverage.
- 채택 뒤 요구사항 오류로 인한 재작업 및 채택 취소 건수.
- 인간 검토 시간(초/요청), 에이전트 검토 비용, 보류 건수, 예외 수.
- 승인자 독립 여부 및 위반 사례.
- 평가자 간 κ/α, 판정이 바뀐 근거.

요구사항 품질 점수의 평균만 보고 정책을 고르지 않는다. 같은 오류라도 위험이 다르므로 심각도별 결과를 병기한다. A~E 팔은 프로젝트 도입 효과를 추정하기 위한 설계이지 기존 연구가 동일 파이프라인의 효과를 증명했다는 의미가 아니다. 비교 실험의 시사점: https://link.springer.com/article/10.1007/s00766-016-0250-x ; https://link.springer.com/article/10.1007/s00766-026-00462-z ; https://www.cs.umd.edu/~basili/publications/journals/J101.pdf .

## 12. 도입 순서와 판단하지 않은 사항

우선순위 제안:
1. 원문·필수 구조·버전 ID·용어 ID·TBx·승인권한부터 고정한다. 이는 의미를 추론하지 않고도 검사 가능한 영역이다.
2. 원자성을 접속사 개수 대신 구조화된 의무 1개와 조건 AST로 검사한다. 의미가 변하는 분해를 반례 시험으로 막는다.
3. 원 요청에서 요구사항·결정·설계 조각·코드·시험·판정으로 이어지는 버전 고정 typed path를 적용한다.
4. known-fact coverage 및 집합의 필요 coverage를 분리 계측하고 변경 뒤 드리프트를 추적한다.
5. 제작자가 작성한 후보를 다른 검토자가 원문에서 독립적으로 재해석하고, 인간에게 이견·미확정·위험·예외만 모아서 최종 판정하도록 한다.
6. 과거 작업 샘플에서 자체 결함률과 검토 비용을 계측한 뒤 경고 규칙의 차단 승격 여부를 결정한다.

조사의 제한 및 독자 확인 사항: ISO 공식 페이지는 판본과 범위를 확인하는 데 사용했고 상세 조항은 공개 미러 추출 본문을 대조했다. 해당 미러 스크린샷은 실패했다. INCOSE 전체 유료판은 열람하지 못했으며 공식 공개 Summary Sheet의 번호·규칙·특성·페이지 이미지를 근거로 했다. 모든 영문 규칙·정의를 그대로 전재하지 않았으며 한국어 요약과 번호를 제공했다. Smella의 출판사 본문 접근은 제한되어 저자 학위논문 수록 요약을 함께 참고했다. 개별 규칙마다 통제된 인과 효과와 보편적 적정 임계값은 not found. 제안 카탈로그, 그래프 URI, 양식, 예시 수치, 채택 관문은 우리 상황에 맞추어 작성한 설계안이며 저장소 구현에 반영하거나 실행 시험한 것은 아니다. 기존 사용자 정책의 실제 권한 구현 및 용어집도 감사하지 않았다.

## 13. 최종 권고-출처 대응표

| 우리 시스템에 적용할 권고 | 근거 원문 URL |
|---|---|
| 개별 9개와 집합 5개를 따로 판정하고 집합 정확성 C15를 추가 검토 | https://www.iso.org/standard/72089.html ; https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf ; https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf |
| 발화·필요·합의된 의무·설계 해법·속성을 분리하고 출처를 보존 | https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf ; https://doi.org/10.1109/RE.2016.25 |
| INCOSE 42개 규칙 번호와 판본을 고정하고 한국어 룰은 별도 버전 관리 | https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf |
| 조건·의무를 슬롯으로 관리하고 단일성은 조건 개수와 구별 | https://doi.org/10.1109/RE.2009.9 ; https://arxiv.org/abs/2109.02063 |
| AND/OR/XOR, 필요·충분조건, 시간 및 범위 보존; 분해 동치 반례 검사 | https://arxiv.org/abs/2109.02063 ; https://doi.org/10.5281/zenodo.5070235 |
| 접속사·대명사·절대 표현은 경고로 시작, 의미 판단 없이 차단 금지 | https://link.springer.com/article/10.1007/s00766-016-0250-x ; https://doi.org/10.1016/j.jss.2016.02.047 |
| 모호한 숫자 대신 측정 대상·조건·단위·허용 범위·판정 방법, TBx를 명시 | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf |
| 요구사항에서 불필요한 해법 지정은 분리하되 근거 있는 제약 유지 | https://iso.ieclist.ink/iso/ISO%20IEC%20IEEE%2029148-2018%20PDF.pdf ; https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf |
| TBox/RBox/ABox와 버전 고정 명명 그래프를 사용하여 typed path 및 증거 검사 | https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/prov-o/ |
| 검증 케이스·판정값·코드 버전의 관계를 검증 행렬 대신 그래프 경로로 보존 | https://www.nasa.gov/reference/appendix-d-requirements-verification-matrix/ ; https://www.w3.org/TR/sparql11-query/ |
| 알려진 사실 coverage를 문서 길이와 구별, 집합 완전성은 별도 검토(수식은 자체 제안) | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://www.incose.org/wp-content/uploads/legacy/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf |
| 결정론적 린트와 의미 검토를 분리하고 UNKNOWN/STALE를 채택 통과로 계산하지 않음 | https://link.springer.com/article/10.1007/s00766-021-00367-z ; https://mediatum.ub.tum.de/doc/1346242/445192.pdf ; https://www.w3.org/TR/shacl/ |
| 제작자와 승인자 권한 분리 및 검토 에이전트의 독립 사전 평가 | https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final ; https://arxiv.org/abs/2408.10886 |
| 에이전트 수가 아니라 독립 관점의 보완성을 검사 | https://www.cs.umd.edu/~basili/publications/journals/J79.pdf ; https://www.cs.umd.edu/~basili/publications/journals/J101.pdf |
| 평가자 일치도와 정답 정확성을 분리, 자체 자료에서 규칙별 정밀도·재현율·결함률 측정 | https://doi.org/10.1177/001316446002000104 ; https://repository.upenn.edu/asc_papers/43 ; https://link.springer.com/article/10.1007/s00766-026-00462-z ; https://link.springer.com/article/10.1007/s00766-016-0250-x |
| 모든 규칙의 효과가 입증되었다는 가정 없이 검토 부담과 품질 효과를 비교 | https://link.springer.com/article/10.1007/s00766-021-00367-z ; https://doi.org/10.1007/s10664-016-9451-7 |
