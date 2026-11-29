---
id: R009-webgpt
question_id: R009
domain: requirements-engineering
source: webgpt
title: 알려진 사실 기준 요구사항 완전성
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #9 — 이미 알고 있는 사실의 명세 누락률을 계산하고 분모를 알 수 없는 경우까지 명시하도록 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R009 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R009 연구보고서 — 알려진 도메인 사실을 기준으로 요구사항 완전성 측정하기

조사일: 2026-11-29. 범위: 대화 기반 소규모 AI 에이전트 개발관리 시스템의 요구사항 공학. 딥리서치 도구 미사용. 일반 웹 검색으로 출판사, 저자 공개본, 대학 저장소, 학회 및 표준 문서를 조사했다. 체계적 문헌고찰의 전수 검색은 아니다.

## 0. 요약 및 판정

**결론: 문서 길이도 요구사항 문장 수도 아닌, 독립적으로 확정한 범위 내 요구사항화 대상 사실의 고유 ID 중 현재 요구사항 집합이 의미상 충족하는 ID의 비율을 측정한다. 단, 이것은 알려진 사실에 대한 상대 완전성이다.**

문헌상 확립된 구분은 개별 문장의 내부적 완결성, 외부 근거에 대한 요구사항 집합의 완전성, 모델의 의미적 완전성, 정확성 및 일관성이 서로 다른 문제라는 점이다. 외부 완전성의 절대 보장은 불가능하다는 것이 핵심이다. 출처: Zowghi & Gervasi (2003), https://doi.org/10.1016/S0950-5849(03)00100-9 ; Arora et al. (2019), https://link.springer.com/article/10.1007/s10664-019-09693-x ; INCOSE (2023), https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2

실험은 모델 기반 누락 단서의 유용성을 지지하지만, 내용의 일부만 빠졌을 때 훨씬 둔감하고, 검토자의 실제 탐지율이나 미래 운영의 완전성까지 보장하지 않는다. 독립 참조 모델과 비교한 실험에서는 입력 문서 커버리지가 높아져도 미래 시스템 기능 커버리지가 감소한 경우도 있었다. 출처: https://link.springer.com/article/10.1007/s10664-019-09693-x ; https://doi.org/10.1007/978-3-319-05843-6_3

본 연구의 적용 제안은 다음과 같다.

- 사실 원장과 요구사항 그래프를 분리하고 평가에 사용할 범위·버전·추론 정책을 미리 동결한다.
- 사실 하나의 고유 식별자를 분모 단위로 삼는다. 행위자·상태·인터페이스·제약·행위·예외의 관계까지 표현하며, 단순 용어 출현을 충족으로 세지 않는다.
- 확인된 사실, 알려진 미확정 사항, 충돌, 범위 제외, 배경 지식(요구사항화 불필요)을 각각 관리한다.
- 요구사항 작성자와 독립적인 검토자가 의미 대응을 승인한다. 작성 에이전트는 점수 분모·판정·근거를 변경하지 못하게 한다.
- 누락된 사실 ID와 출처를 자동으로 반환하고, 약한 에이전트는 근거가 충분한 부분의 초안만 작성한다. 정책 결정이나 미확정 값은 결정 대기로 남긴다.
- 설계·코드·시험·채택 판정은 별도의 단계 지표로 관리한다. 요구사항 커버리지가 높다고 구현이나 시험이 완료되었다고 판단하지 않는다.

이 여섯 조치는 문헌을 우리 상황에 맞춰 조합한 **설계 제안**이며, 이미 우리 시스템에서 실측 검증된 결과가 아니다.

### 0.1 전제, 근거 강도와 제한

사용자가 설명한 개발관리 시스템을 연구 대상으로 삼는다. 발화 → 결정 → 요구사항 → 설계 조각 → 점검 항목 → 코드 변경 → 시험 실행 → 채택 판정의 관계가 그래프에 기록되고, 사람은 최종 판단을 한다고 가정한다. 실제 저장소의 현행 스키마·권한·평가 데이터는 이 조사에서 실측 또는 감사를 수행하지 않았다. 아래 ex: IRI, 상태명, 수치 예제, 통과 조건은 구현 후보이다. TBox(개념 스키마), RBox(관계 규칙), ABox(인스턴스 사실)와 목적별 named graph는 개념적으로 서로 다른 축이며, 기존 용어집과 실제 스키마에 매핑해 사용한다.

판정 표기: **확립** = 표준 정의·논리적 성질·정의상 성립하는 수식; **실증** = 특정 조건의 실험 결과(일반화는 별도); **실무 지침** = 권위 있는 가이드의 권고(효과 크기 보장이 아님); **논쟁/미확립** = 적용 조건이 제한되거나 상반 결과가 있는 주장; **제안** = 본 시스템용 새 규칙. 확인하지 못한 요청 항목에는 not found를 명시한다.

## 1. 의미적 완전성과 구문적 완결성

### 1.1 서로 다른 네 가지 질문

| 검사 관점 | 분모/참조 | 판정 질문 | 실패 예시 |
|---|---|---|---|
| 구문적 적합성(syntactic quality) | 언어·스키마·작성 규칙 | 필수 칸과 식별자 형식이 규칙에 맞는가? | 행위자 없는 문장, 잘못된 ID |
| 내부 완전성(internal completeness) | 현재 명세 자체와 그 내부 참조 | 정의되지 않은 용어, TBD, 빠진 필수 조건이 있는가? | 상태 변경 결과가 정의되지 않음 |
| 외부/의미적 완전성(external/semantic completeness) | 범위 내 관련 도메인 사실·근거 | 필요한 사실이 요구사항 집합에 표현됐는가? | 자기 승인 금지라는 알려진 제약 자체가 없음 |
| 정확성·일관성·검증 가능성 | 외부 근거, 명세 간 관계, 검증 방법 | 표현이 맞는가, 모순은 없는가, 확인 가능한가? | 금지를 허용으로 뒤집음; 테스트 판정 기준 없음 |

이 구분은 완전히 동일한 분류를 뜻하지 않는다. 구문 품질은 표현 언어와 모델의 관계, 내부 완전성은 명세 자체의 충분성, 외부 완전성은 다른 근거와 비교하는 관점이다. Lindland, Sindre & Sølvberg (1994), Understanding quality in conceptual modeling, IEEE Software 11(2), 42–49, https://doi.org/10.1109/52.268955 (원 논문 서지 확인; 의미적/실현 가능한 완전성 설명은 Arora 2019 §2.1.2와 Ferrari 2014 §2에서 확인). Zowghi & Gervasi (2003), Information and Software Technology 45(14), 993–1009, https://doi.org/10.1016/S0950-5849(03)00100-9 ; 공개 저자본 https://opus.lib.uts.edu.au/bitstream/10453/4025/3/2003000440.pdf . 출판사 직접 열람은 403이었으며 공개 저자본으로 보완했다. 2004년 정오표가 존재한다(https://arpi.unipi.it/handle/11568/89581 ); 수정 전문 not found. 따라서 해당 논문의 정리 증명이나 세부 식을 그대로 규범화하지 않는다.

Lindland 계열의 의미적 완전성은 모델이 해당 영역의 옳고 관련된 내용을 빠짐없이 나타내는지에 관한 개념이다. 실현 가능한 완전성(feasible completeness)은 모든 가능한 사실을 포착하는 이상적 요구 대신 노력·효용을 고려하는 제한된 목표다. 이를 이해하기 위한 집합 표현(본 보고서 재표기)은 D를 범위 내 올바르고 관련된 명제 집합, M을 모델에 표현된 의미 명제 집합이라 할 때, 완전성 D ⊆ M, 유효성 M ⊆ D, 양자가 성립하면 M=D이다. 실제 D를 모두 알지 못하면 등식 성립을 입증할 수 없다. 출처: https://link.springer.com/article/10.1007/s10664-019-09693-x (§2.1.2); https://doi.org/10.1109/52.268955 .

### 1.2 표준·실무 지침: 완전성과 단일 문장의 품질을 혼동하지 말 것

INCOSE Requirements Working Group (2023), Guide to Writing Requirements v4, INCOSE-TP-2010-006-04. 판매 페이지에서 2023년 7월 갱신된 v4를 확인했다. 전체 유료 본문이 아니라 공개된 공식 7페이지 요약본을 활용했다. https://portal.incose.org/Web/iCore/Store/StoreLayouts/Item_Detail.aspx?Category=EBOOKS&iProductCode=GUIDEWRITEREQ ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2

| 공식 특성 번호 | 의미(한국어 요약) | 우리 검사 |
|---|---|---|
| C4 Complete | 단일 필요/요구가 출처를 충족하는 데 필요한 역량·특성·제약·조건·품질 요소를 충분히 표현 | 필수 조건, 결과, 제약의 누락 |
| C5 Singular | 한 문장은 한 가지 능력·특성·제약·품질 요소를 표현 | 한 문장 속 독립 의무 분리 |
| C7 Verifiable | 요구 충족을 승인권자가 검증할 수 있는 형태 | 시험 가능한 관측 및 판정 |
| C8 Correct | 원래 필요·근거를 정확하게 표현 | 출처와 방향·범위·값 대조 |
| C10 Complete | 집합이 해당 추상화 수준에서 필요한 기능·성능·상호작용·제약·안전·보안 등의 내용을 충분히 담음 | 사실 목록과 집합 대조 |
| C11 Consistent | 집합에서 중복·충돌·단위·용어를 관리 | 용어집 ID, 모순·중복 점검 |
| C15 Correct | 집합이 출처·상위 요구를 정확히 나타냄 | 전체 의미의 역방향 추적 |

출처: INCOSE 공식 요약본 p.2, 위 URL. 표는 번역·요약이며 공식 영문 전체의 복제가 아니다. 이 자료는 특정 완전성 점수나 보편적 통과 수치를 제공하지 않는다. 그러한 표준 수치: not found.

NASA Systems Engineering Handbook, Appendix C.4는 필요성, 양방향 추적, 고유 식별, 가정, 기능 충분성, 성능 및 내·외부 인터페이스 등을 질문하는 검증 지침을 제공한다. Appendix D는 검증 행렬, F는 기능·시간·상태 분석, L은 인터페이스 명세 개요를 다룬다. 출처: https://www.nasa.gov/reference/system-engineering-handbook-appendix/ . 실무 지침으로 활용하되 NASA의 항공우주 양식을 우리 소규모 팀에 그대로 의무화하지 않는다.

## 2. 측정식: 분모의 정의가 성패를 결정한다

### 2.1 문헌에 존재하는 정량화

Ferrari, Dell'Orletta, Spagnolo & Gnesi (2014), Measuring and Improving the Completeness of Natural Language Requirements, REFSQ, LNCS 8396, 23–38, https://doi.org/10.1007/978-3-319-05843-6_3 ; 저자 공개 전문 https://www.researchgate.net/publication/300027259_Measuring_and_Improving_the_Completeness_of_Natural_Language_Requirements (§4).

논문 식은 다음과 같다.

$$
\mathrm{degCC}(D,I)=\frac{|Q|}{|T|},\qquad
\mathrm{degIC}(D,I)=\frac{|R|}{|U|}.
$$

여기서 D=요구사항 문서, I=입력 문서 집합, T=입력에 표현된 관련 개념 집합, Q⊆T=요구사항에서 표현한 해당 개념, U=입력에 표현된 관련 개념 상호작용 집합, R⊆U=요구사항에 표현된 해당 상호작용. 각 절댓값은 고유 원소 수이며 비율은 무차원(100을 곱하면 %)이다. 저자들은 실제 자동화에서 관련 용어 및 용어 관계를 의미의 근사로 사용한다. 즉 degCC와 degIC를 각각 보고하는 것이 원래 방법이며 둘을 단순 평균한 공식은 아니다. 이는 입력 근거에 대한 역방향 기능 완전성(backward functional completeness)이지 미래 시스템의 전방향 기능 완전성(forward functional completeness)을 보장하지 않는다.

Kaiya & Saeki (2005), QSIC, pp.223–230, https://www.sci.kanagawa-u.ac.jp/info/kaiya/papers/200509-qsic-saeki.html ; (2006), Using Domain Ontology as Domain Knowledge for Requirements Elicitation, IEEE RE, pp.189–198, https://www.sci.kanagawa-u.ac.jp/info/kaiya/papers/200609-re-saeki.pdf . 온톨로지 요소와 요구 문장의 의미 매핑을 구성하고 관계 규칙으로 누락 후보를 제안했다. 2006년 논문 §2.2의 인쇄된 CMP 식은 다음과 같다.

$$
CMP_{\mathrm{printed}} =
\frac{|\{e\in O:\nexists r,\ (r,e)\in L\}|}{|O|}.
$$

O=온톨로지 요소 전체 집합, L=요구 문장 r에서 요소 e로의 매핑 관계. 인쇄된 분자는 **매핑되지 않은 요소**인데, §4의 설명 및 §5 표에서는 매핑 범위가 늘면 완전성이 증가하는 방향으로 해석한다. 원문 내부의 방향 불일치에 주의해야 한다. 별도 정오표 not found. 우리 구현에서는 혼동을 없애고 coverage=매핑·의미충족된 비율, missing ratio=그 여집합으로 명명한다. 또한 저자도 불필요한 온톨로지 요소까지 모두 요구사항으로 만드는 것은 타당하지 않으며 제외가 필요하다고 설명한다(§4 말미).

### 2.2 우리 시스템 지표 계약(신규 제안; 위 문헌에 기반한 재설계)

범위 s=(기능 경계, 릴리스, 기준 커밋, 평가 시점, 목적, 대상 사용자, 추론 규칙 버전). F_s=정규화·중복 제거한 사실 인벤토리. 사실이 단순히 존재한다는 것만으로 요구사항화 대상이 되는 것은 아니다. 의무로 채택된 사실 또는 근거가 있어 정당하게 도출된 의무를 별도 분류한다.

K_s={f∈F_s | f가 승인된 근거에 의해 알려져 있으며 해당 범위에 적용되고 요구사항에 표현되어야 함}. 이를 고정 분모로 사용한다. 의무가 아닌 사실, 범위 밖 사실, 불확실·충돌하는 사실은 별도 상태로 표시한다. 요구사항 집합 R_s는 평가 대상 버전의 활성 요구사항이다. L_s는 검토 완료된 의미 충족 매핑들의 집합이다.

f의 충족 판정 q(f,R_s)는 전체 의미가 승인된 요구사항 한 개 또는 공동으로 의미를 충족하는 요구사항 묶음으로 표현되며, 동일 범위·버전에서 독립 검토가 승인하고 모순이 없을 때 1, 그 외에는 0으로 정의한다. 부분 충족과 모순을 따로 표시하지만 점수에는 0으로 세는 보수적 규칙을 권고한다. 단순한 참조 링크나 키워드 일치만으로 q=1이 되지 않는다.

$$
N_K=|K_s|,\quad N_C=\sum_{f\in K_s}q(f,R_s),\quad
N_M=N_K-N_C.
$$
$$
C_K(s,R_s)=\frac{N_C}{N_K},\qquad M_K(s,R_s)=\frac{N_M}{N_K}=1-C_K.
$$

N_K=평가 범위 내 알려진 의무 사실 수, N_C=의미 충족된 고유 의무 사실 수, N_M=완전 충족되지 않은 고유 의무 사실 수. M_K는 순수 미기재뿐 아니라 부분·모순·검토 미완료를 포함하므로 화면에는 하위 상태를 반드시 나눈다. N_K=0이면 두 비율은 NA(평가 불가), 100%가 아니다. 실제 결측은 N_M 가운데 어느 유형인지 식별해야 한다.

가령 N_K=40, 승인 충족 32, 미기재 4, 부분 2, 충돌 1, 검토 대기 1이면 C_K=32/40=80%, M_K=8/40=20%, 순수 미기재율=4/40=10%이다. 예시 수치는 가상이며 실제 팀 실적이 아니다.

부분·누락 유형별 비율은 각각 n_type/N_K이다. 부분 충족은 요건 구성요소를 먼저 원자화할 수 있다면 원자 단위 점수로 대체하고, 그렇지 않으면 별도 상태로 유지한다. 임의로 0.5점을 부여하지 않는다. 위험도 가중치를 별도로 합의한 경우:

$$
C_w=\frac{\sum_{f\in K_s} w_f q(f,R_s)}{\sum_{f\in K_s}w_f},\quad w_f>0.
$$

w_f는 사전 승인된 무차원 위험 중요도. 분모가 비어 있으면 NA. 가중치와 원시 개수 점수를 병기하고 중요 의무 누락은 전체 가중치에 관계없이 별도 차단한다. 가중치의 경험적 최적값·보편적 합격선: not found. 100% 알려진 의무 충족은 사전 정의한 릴리스 게이트 후보이지 업계 실증 합격선이 아니다.

### 2.3 알려지지 않은 분모, 알려진 미확정 사항

완전성의 실제 전체 분모 D_s(아직 발견하지 못한 관련 의무 포함)를 알 수 없을 때에는 C_K가 전체 재현율과 동일하다고 주장할 수 없다. 출처: https://link.springer.com/article/10.1007/s10664-019-09693-x ; Razniewski, Arnaout, Ghosh & Suchanek (2024), Completeness, Recall, and Negation in Open-world Knowledge Bases: A Survey, ACM Computing Surveys 56(6), Article 150, https://doi.org/10.1145/3639563 ; 공개본 https://arxiv.org/abs/2305.05403 .

| 상태 | 의미 | 분모 처리 | 행동 |
|---|---|---|---|
| KNOWN_REQUIRED | 적용·의무·내용을 근거로 확정 | K_s 포함 | 누락 검사 |
| KNOWN_CONTEXT | 사실이지만 요구사항의 직접 의무가 아님 | 제외, 별도 개수 | 용어집·설계 근거로 연결 |
| KNOWN_UNRESOLVED | 질문이 식별됐으나 값/정책 미확정 | 별도 U_s | 결정 대기 |
| DISPUTED | 근거 간 충돌 또는 적용 여부 논쟁 | 별도 X_s | 독립 판단 |
| NOT_APPLICABLE | 근거 있는 범위 제외 | 별도 E_s | 이유·승인 기록 |
| CANDIDATE | 발견했지만 근거 검증 전 | 별도 P_s | 원문 확인 |
| UNKNOWN_UNENUMERATED | 아직 항목으로 식별하지 못한 사실 | 개수 not found | 탐색 범위·잔여 위험 기록 |

미확정 목록 U_s의 건수 u는 실제 미발견 사실 수와 다르다. 예를 들어 알려진 의무 40 중 32가 충족되고 별도 미확정 질문 10개가 있으면 '80% (32/40), 미확정 10건, 미발견 분모 not found'로 표시한다. 10개 질문이 각각 정확히 하나의 잠재 의무이고 이 목록이 닫혀 있다는 별도의 가정이 없는 한 32/50을 전체 완전성으로 해석할 수 없다.

조건부 경계의 수학적 제안: 참조 K_s가 실제 의무 집합의 부분집합이고, 추가 실제 의무가 최대 B개이며 현재 q 판정에 오류가 없다고 별도로 가정할 때, 실제 완전성 C_true의 가능한 범위는

$$
\frac{N_C}{N_K+B}\le C_{\mathrm{true}}\le
\frac{N_C+B}{N_K+B}.
$$

B=추가 의무의 검증 가능한 상한(개수); 하한은 추가 의무가 모두 미충족, 상한은 모두 충족될 때이다. N_K>0 및 B≥0. B가 없다면 유용한 전역 범위는 not found(자명한 0~1 외에는 보장할 수 없음). 이는 위 가정에서 직접 도출한 식이지 문헌의 경험적 신뢰구간이 아니다. C_K가 반드시 C_true의 하한인 것도 아니다. 미발견 사실이 모두 빠져 있다고 가정하면 오히려 C_K가 상한이다.

별도로 질문 해소율(제안)은 해결된 최초 등록 질문 수/동결한 질문 집합 수이다. 이는 요구사항 의미 완전성과 다르다. 목록을 갱신할 때 신규·폐기·해결 수를 보존한다.

## 3. 실증 연구: 실제 무엇이 측정되었나

### 3.1 Arora, Sabetzadeh & Briand (2019): 도메인 모델 민감도

An empirical study on the potential usefulness of domain models for completeness checking of requirements, Empirical Software Engineering 24, 2509–2539, https://link.springer.com/article/10.1007/s10664-019-09693-x (전문 §§3–5, Figs. 6–7).

| 사례 | 전체 기능 요구 수 | 실험 선택 수 | 전문가 수 | 연구진과의 자료 수집 시간 |
|---|---:|---:|---:|---:|
| A 항공우주 시뮬레이터 | 163 | 35 | 2 | 약 8시간 |
| B 사이버물리 센서 플랫폼 | 212 | 35 | 3 | 약 8시간 |
| C 안전보증 콘텐츠 관리 | 110 | 35 | 3 | 약 6시간 |

연구진 시간은 전문가가 기존 모델을 수정하고 오프라인에서 작업한 시간을 모두 포함하지 않으므로 전체 모델 작성 공수로 해석하지 않는다. 총 8명 전문가, 105개 선택 요구, 각 누락 유형을 무작위 모의실험 100회로 분석했다. 연구진이 요구에서 개념 후보를 얻었으며 전문가에게 원래 선택 요구를 직접 보여주지 않았지만 모델은 기존 산출물과 지식을 사용했다. 완전히 독립된 전역 참조집은 아니다. 출처: 위 논문 §§3–4.

논문 Fig.5의 출력 지표를 수학적으로 다시 쓰면:

$$
y(E)=100\frac{|\mathcal U|+|\mathcal X|}{|D|}.
$$

E=주입한 누락 집합, D=도메인 모델 전체 요소 집합, U=삭제 전 직접 지지를 받았으나 이후 받지 못하는 요소, X=이로 인해 간접 지지를 잃는 암묵 요소(직접 집합과 중복 없이 집계). x=|E|, y=% 지지 상실 요소. 민감도는 y가 x에 따라 증가하는 정도이며 평균 곡선의 기울기로 비교했다. 이것은 '누락을 알아챈 요구사항 건수/실제 누락 요구사항 건수'가 아니다.

| 주입 누락 | 사례 | 평균 모델 요소 지지 상실률 |
|---|---|---:|
| 요구사항 전체 5개 | A | 12.5% |
| 조건 5개 | A | 1.5% |
| 제약 5개 | A | 2.3% |
| 객체 5개 | A | 4.0% |
| 요구사항 전체 10개 | A/B/C | 23.4% / 22.7% / 15.3% |

원문에서는 전체 요구 삭제에 대한 평균 기울기가 조건·제약·객체 삭제 대비 4.4배 높았다. 사례 C에서 개념당 평균 추적 링크는 7.4개(SD 10.9)였고 A 1.5(SD 1.6), B 1.7(SD 2.6)보다 반복 지지가 많았다. 이로 인해 하나의 요구가 빠져도 다른 요구에서 개념이 남아 탐지 단서가 약해질 수 있다. 출처: 동일 원문 §4, Figs. 6–7.

**판정:** 실증된 것은 모델 요소 지지 상실의 민감도다. 인간/에이전트 누락 재현율, 정밀도, 실제 검토 공수 절감: not found(해당 실험이 측정하지 않음). 기능 요구 중심 UML 클래스 다이어그램 결과를 상태·시간 제약·품질·보안 요구로 직접 일반화할 수 없다. 논문 자체가 검토자 대상 후속 실험의 필요성을 명시한다.

### 3.2 Kaiya & Saeki (2006): 온톨로지 기반 유도 실험

IEEE RE 2006, pp.189–198, https://www.sci.kanagawa-u.ac.jp/info/kaiya/papers/200609-re-saeki.pdf (§5, Table 1). 학부생 3명 중 2명이 방법을 사용하고 1명은 자유 방식으로 음악 플레이어의 요구를 확장했다. 참조 온톨로지는 개념 48개, 관계 67개.

| 참가자 | 방법 | 최초→최종 요구 수 | 최초→최종 완전성(논문 표의 %) |
|---|---|---|---|
| S1 | 유도 | 11→39 | 12→46 |
| S2 | 유도 | 11→25 | 11→22 |
| S3 | 자유 | 6→16 | 12→35 |

통제군인 S3도 개선했고 S2의 최종 완전성은 S3보다 낮다. 최초 요구 수는 문장 분해 차이로 서로 다르다. 한 참가자 S1에서는 무모호성 점수도 100→49로 낮아졌다. 위 결과는 소규모 탐색적 사례이며 도메인 요소의 선택과 매핑 방식에 의존한다. 실제 누락 재현율·정밀도·총 소요 시간: not found. §2.2 인쇄 식과 표 방향의 불일치에 유의한다(2.1절).

### 3.3 Ferrari et al. (2014): 길이 통제 실험과 반례

REFSQ 2014, https://doi.org/10.1007/978-3-319-05843-6_3 ; 저자 공개 전문 https://www.researchgate.net/publication/300027259_Measuring_and_Improving_the_Completeness_of_Natural_Language_Requirements (§6, Table 3).

철도 ATS 참조 표준으로부터 용어 67개와 관계 316개를 추출했다. 사전에 만들어진 시스템 참조 모델은 기능 21개·연결된 통신 10개였다. 논문 저자 두 명이 교차 순서로 작성했다. 첫 단계는 1시간, 둘째 단계는 개인별 동일 요구 수에 도달할 때까지 진행했다. 따라서 동일 문장 수에서 정보 커버리지를 비교한 예이다.

| 참가자/요구수 | 도구 | 개념 완전성 degCC | 상호작용 degIC | 전방향 기능 degFEC | 전방향 통신 degLCC |
|---|---|---:|---:|---:|---:|
| A / 36 | 사용 | 68.7% | 17.1% | 47.6% | 40% |
| A / 36 | 미사용 | 52.3% | 12.8% | 61.9% | 50% |
| B / 21 | 사용 | 67.2% | 24.5% | 47.6% | 50% |
| B / 21 | 미사용 | 58.2% | 11.6% | 33.3% | 50% |

degFEC와 degLCC는 각각 참조 기능 및 연결된 통신의 충족을 비교하는 전방향 지표이다. 원 논문의 수치에 따르면 입력 대비 개념 커버리지는 평균 +12.7%p, 상호작용 +8.6%p지만, A의 전방향 기능은 -14.3%p, 통신은 -10%p였다. 두 참가자가 모두 2차 작성 때 전방향 기능이 더 높았으므로 순서 효과를 배제하기 어렵다. 저자도 입력 대비 커버리지와 미래 시스템 완전성의 양의 관계를 확인하지 못했다. 도구로 제안받은 추가 행동의 질적 유용성과 전방향 지표 상승은 별개의 결론이다. 누락 탐지 재현율·전체 투입 공수·2차 실제 시간: not found.

**우리에게 특히 강한 교훈:** 요구 수를 늘리지 않아도 알려진 정보의 커버리지가 향상될 수 있다. 하지만 문서 입력에 대한 비율 상승을 미래 기능의 충분성으로 승격하면 안 된다.

### 3.4 Dalpiaz, van der Schalk & Lucassen (2018): 검토자의 실제 누락 탐지 재현율

Pinpointing Ambiguity and Incompleteness in Requirements Engineering via Information Visualization and NLP, REFSQ 2018, LNCS 10753, 119–135, https://doi.org/10.1007/978-3-319-77243-1_8 ; 저자 공개본 https://webspace.science.uu.nl/~dalpi001/papers/dalp-scha-luca-18-refsq.pdf (§5 및 Table 3, 표 이미지 확인).

자원자 석사과정 학생 8명, 2명씩 4팀, 도구와 종이 검사 각각 2팀. 이벤트 티켓 시스템 사용자 스토리에서 두 세션 비교. 각 세션은 안내 20분, 결함 찾기 20분, 공동 결과 평가 20분이었다. 누락 정의는 다른 사용자 스토리 실현을 방해하는 빠진 스토리였으므로 모든 종류의 요구 누락에 대한 평가가 아니다.

| 세션 | 방법 | 기준 누락 수 | TP | FP | FN | 재현율 | 정밀도 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | 종이 | 9 | 4 | 1 | 5 | 44.4% | 80.0% |
| 1 | 도구 | 9 | 5 | 2 | 4 | 55.6% | 71.4% |
| 2 | 종이 | 5 | 2 | 2 | 3 | 40.0% | 50.0% |
| 2 | 도구 | 5 | 3 | 2 | 2 | 60.0% | 60.0% |

원문은 소수점 세 자리 절사 표기를 사용한 부분이 있어 위 표는 TP·FP에서 재계산한 반올림값이다. 두 세션 합계 재현율(미시 평균, 본 보고서 재계산)은 종이 6/14=42.9%, 도구 8/14=57.1%; 정밀도는 각각 6/9=66.7%, 8/12=66.7%. 합계는 표본 독립성을 증명하지 않으며 비교의 기술적 요약이다. 논문은 누락 재현율 차이에 p=.039, 정밀도 차이에 p=.971을 보고했지만 독립 단위가 매우 적고 공동 판정의 영향을 받을 수 있다. 통계적 유의성을 일반적인 산업 효과로 확대하지 않는다. 동일 20분 검사 예산에서의 결과이며 별도의 모델 준비·도입 비용 절감은 not found. 출처: 위 논문 §5 및 Table 3.

### 3.5 일반 검사 기법의 상반 결과

Porter, Votta & Basili (1995), Comparing Detection Methods for Software Requirements Inspections: A Replicated Experiment, IEEE Transactions on Software Engineering 21(6), 563–575, https://doi.org/10.1109/32.391380 ; 저자 공개본 https://www.cs.umd.edu/users/basili/publications/technical/T101.pdf . 대학원생 48명, 3명씩 16팀, 명세 2개 비교, 검사 및 수집 활동의 시간 제한은 각 2시간이었다. 시나리오 검사에서 전체 결함 탐지가 향상됐지만 단순 체크리스트는 임의 검사 대비 우위가 없었고 회의 추가 순효과도 없었다. 요구사항 누락만의 재현율은 이 보고서에서 검증하지 못함(not found).

Sandahl, Blomkvist, Karlsson, Krysander, Lindvall & Ohlsson (1998), An Extended Replication of an Experiment for Assessing Methods for Software Requirements Inspections, Empirical Software Engineering 3, 327–354, https://doi.org/10.1023/A:1009724120285 ; 저자 연구그룹 서지 https://www.ida.liu.se/labs/pelab/publications.shtml ; 공개 초록/저자본 사본 https://www.academia.edu/15816234/An_extended_replication_of_an_experiment_for_assessing_methods_for_software_requirements_inspections . 학부생 24명 실험에서 검사 방법보다는 어떤 명세를 검사했는지가 결함 탐지율 변동의 더 유력한 설명이었다. 해당 원문 수치의 세부 표와 누락만의 재현율·시간은 not found. 따라서 체크리스트를 도입했다는 사실로 성능 향상을 주장하지 말고, 특정 사실 누락을 반환하는 기계적 검사에 실험을 붙여야 한다.

### 3.6 AI 에이전트의 직접적 근거: Kassab & AbdElhameed (2025)

Detecting and Repairing Incomplete Software Requirements with Multi-LLM Ensembles, IEEE/ACM ASE 2025 NIER, 3845–3849, https://doi.org/10.1109/ASE63991.2025.00328 ; 학회 페이지 https://conf.researchr.org/details/ase-2025/ase-2025-nier-track/13/Detecting-and-Repairing-Incomplete-Software-Requirements-with-Multi-LLM-Ensembles ; 저자 공개 전문 https://www.researchgate.net/publication/400199737_Detecting_and_Repairing_Incomplete_Software_Requirements_with_Multi-LLM_Ensembles (§III–IV, Table I).

네 영역 명세(메탄 감시, 스마트홈, 환자 모니터링, 남극 연구기지)에서 중·고우선순위 요구를 의도적으로 삭제했다. 단일·다중 모델 설정을 비교했다. 저자 제공 평가 데이터 URL https://doi.org/10.5281/zenodo.17037968 (존재는 논문에서 확인; 원시 자료 별도 재분석하지 않음). 각 문서의 전체 요구수·정확한 삭제수·모델별 실제 실행시간 및 금액: not found(이번에 확인한 본문 범위 내).

| 설정 | 평균 재현율 % | SD %p | 추가 제안 plausibility % |
|---|---:|---:|---:|
| Claude Sonnet 4 | 52.5 | 34.0 | 100.0 |
| GPT-4o Mini | 46.3 | 36.8 | 99.0 |
| DeepSeek Chat | 18.6 | 15.4 | 98.8 |
| Claude+GPT 메타 결합 | 78.6 | 8.7 | 95.6 |
| 세 모델 GPT 메타 결합 | 80.6 | 15.3 | 99.2 |
| 세 모델 Claude 메타 결합 | 75.2 | 11.0 | 98.2 |
| 세 모델 다수결 | 61.3 | 34.7 | 97.4 |
| 세 모델 고정 가중 | 44.8 | 30.3 | 98.3 |

위 수치는 원문 Table I의 문서 간 평균과 표준편차이다. 재현율=삭제 항목과 의미 동등한 복원 수/삭제 항목 수. plausibility=삭제목록 밖 추가 제안 중 타당하다고 저자들이 검토한 수/추가 제안 수. 후자는 정답 집합이 없는 상황에서 사용하는 정밀도의 대리지표로, 독립 근거로 확정된 정확성이나 승인 비율과 같지 않다. 원문은 명세에서 생성한 도메인 모델을 사용하는 접근이므로, 원래 명세와 독립된 사실 원장에 대한 외부 완전성 보장으로 해석할 수 없다.

요약: 작은 실험에서 메타 결합이 재현율을 높였으나 다수결·고정 가중의 성능은 낮았다. 에이전트끼리 합의했다는 이유만으로 사실을 승인하는 설계는 피한다. 이 연구는 우리와 유사한 AI 맥락에서 관련성이 높지만, 별도의 승인 원장과 named graph를 사용하는 우리 시스템의 검증 결과는 아니다.

### 3.7 연구별 비교와 근거의 강도

| 연구 | 비교 단위 | 입증한 것 | 입증하지 못한 것 |
|---|---|---|---|
| Arora 2019 | 3 산업 사례, 105 요구 표본 | 모델 요소 지지 상실 민감도 | 실제 검토자 재현율·전체 비용 |
| Kaiya 2006 | 학생 3명 | 의미 매핑과 유도 절차 실행 가능성 | 우위의 일반화, 절대 완전성 |
| Ferrari 2014 | 저자 2명 | 동일 요구수에서 입력 대비 점수 개선 | 전방향 지표 동시 개선 |
| Dalpiaz 2018 | 학생 8명 | 제한된 사용자 스토리 누락의 탐지 성과 | 산업 전반 효과·준비 공수 |
| Porter 1995 / Sandahl 1998 | 학생 48명 / 24명 | 검사 방법에 대한 조건부·상반 결과 | 단순 체크리스트의 보편적 이득 |
| Kassab 2025 | 4개 명세 | 주입 누락의 모델별 및 결합 재현율 | 독립 사실 원장 기반 보장, 운영 승인 품질 |

출처는 각 §3.1–3.6의 논문 URL(https://link.springer.com/article/10.1007/s10664-019-09693-x ; https://www.sci.kanagawa-u.ac.jp/info/kaiya/papers/200609-re-saeki.pdf ; https://doi.org/10.1007/978-3-319-05843-6_3 ; https://doi.org/10.1007/978-3-319-77243-1_8 ; https://doi.org/10.1109/32.391380 ; https://doi.org/10.1023/A:1009724120285 ; https://doi.org/10.1109/ASE63991.2025.00328 ). 이 수치를 합쳐 메타분석하지 않는다. 서로 분모가 다르다.

## 4. 범위가 정해진 사실 인벤토리 구축

이 절은 전부 우리 팀용 제안이다. 근거 원리는 INCOSE C4/C10/C11, NASA Appendix C/F/L, 도메인 모델·온톨로지 연구에 기반한다. https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://www.sci.kanagawa-u.ac.jp/info/kaiya/papers/200609-re-saeki.pdf ; https://link.springer.com/article/10.1007/s10664-019-09693-x .

### 4.1 무엇을 사실로 셀 것인가

사실은 문장 개수가 아니라 동일 의미로 식별할 수 있는 최소한의 평가 의무 단위다. 단순 S-P-O 표현만으로 조건·양화·버전·예외를 담기 어렵다면 사실 자체에 ID를 부여하고 속성을 붙인다. '개발 에이전트', '검토자'라는 개념의 존재와 '변경의 작성자는 동일 변경을 승인하지 못한다'라는 관계는 별개다.

| 분류 | 확인해야 할 범위 | 원자화 기준/검사 질문 |
|---|---|---|
| Actor 행위자 | 사용자, 작성자, 검토자, 최종 결정자, 동기화 실행 주체 | 누가 어떤 행위를 할 권한이 있는가? |
| State 상태 | 발화, 후보, 결정 대기, 채택, 기각, 무효, 재검토 | 시작/종료 상태·전이 조건·금지 전이는? |
| Interface 인터페이스 | 채팅, 저장소, 그래프, 설계 문서, 시험 결과 | 생산자·소비자·입출력·형식·오류 응답은? |
| Constraint 제약 | 승인 분리, 버전, 용어·ID, 성능/권한 | 조건, 비교 대상, 수치, 단위, 적용 범위는? |
| Action 행위 | 발화 수집, 의미 매핑, 결정, 설계, 구현, 검증, 동기화 | 사건·전제·행위·대상·관측 가능한 결과는? |
| Exception 예외 | 실패, 중단, 재시도, 충돌, 누락·실효 | 무엇을 금지하고 어떤 복구/대체/질문을 해야 하는가? |

위 목록은 질문 생성용 범주다. 목록에 예외가 있다고 해서 예외 처리 정책이 이미 확정됐다는 뜻은 아니다. 예를 들어 동기화 실패 시 재시도 횟수는 사용자 설명에서 알 수 없으므로 UNKNOWN이다.

### 4.2 원천을 분리한 추출 절차

1. 범위 문서 작성: 릴리스·유스케이스·포함/제외 모듈·수준·기준 커밋·근거 기준·담당 결정자 명시.
2. 기존 승인 결정(ADR), 업무 규정, 사용자 발화 원문, 인터페이스 계약, 사건 기록, 기존 검증된 요구를 원천 그래프에서 조회한다. 실제 코드·테스트 결과는 현재 동작의 증거로 보되 원하는 동작인지 별도 판정한다.
3. 범주별 발굴: 정상 시나리오와 예외 시나리오, 상태전이, 권한, 데이터 생산/소비 관계를 서로 다른 관점에서 살핀다. 독립 모델링 역할은 현재 요구 초안만을 유일 근거로 사용하지 않는다.
4. 후보 사실 원장에 정규 표현, 원문 위치, 버전·해시, 도출 경로를 저장한다. 동일 의무면 한 canonical ID로 병합하고 반대 주장·다른 조건은 별도 기록한다.
5. 근거의 종류를 관찰 사실(AS-IS), 합의한 의무(TO-BE), 외부 제약, 가정, 질문으로 구분한다. 승인된 의무 또는 승인된 도출 규칙의 적용 결과만 K_s로 승격한다.
6. 독립 검토자는 적용 여부와 표현 필요성을 판단한다. 제외에는 사유, 승인자, 만료 또는 재검토 조건을 부여한다.
7. 인벤토리 버전을 동결하고 요구사항 매핑을 시작한다. 추가 발견은 새 버전으로 제안한다. 약한 모델에게 K_s 자체를 갱신할 권한을 주지 않는다.

### 4.3 최소 사실 레코드 및 용어집

| 필드 | 규칙 |
|---|---|
| factId | 변경 불가능한 고유 IRI; 의미 변경은 새 revision |
| revision / scope / validFrom | 적용 범위 및 유효성; supersedes 링크 |
| category / factKind | Actor/State/Interface/Constraint/Action/Exception; AS_IS/OBLIGATION/ASSUMPTION 등 |
| subjectId / predicateId / objectId 또는 typed value | 용어집 및 RBox의 정규 ID; 단위와 타입 |
| context / trigger / guard / modality / polarity / exception | 조건·전제·의무/금지·양화·예외를 명시; 해당 없으면 승인된 N/A |
| evidenceId / sourceLocator / sourceRevision / hash | 원문 구절의 위치·버전·무결성 |
| epistemicStatus / applicability / requiresRequirement | 알려짐·미확정·충돌, 적용 여부, 요구사항화 여부를 별도 속성으로 관리 |
| criticality / owner / reviewer / reviewedAt | 우선순위와 독립 승인 기록 |
| derivationRuleId | 도출 사실일 때 규칙과 전제 ID 기록 |
| changeImpact | 의존 요구·설계·시험 재검토 트리거 |

canonical identity는 정규화한 의미 키(범위, 주체, 관계, 대상, 조건, 양화/양태, 예외)를 사용하되 자동 문자열 해시만으로 의미 동등성을 확정하지 않는다. 동일한 의무의 여러 근거는 여러 evidence 링크로 보존한다. 버전 변경은 오래된 매핑을 무효화하거나 재검토 대기로 돌린다.

용어집에는 표준 IRI, 한국어 표시명, 영어 이름, 동의어, 정의, 타입, 상위 개념, 폐기/대체 ID, 출처를 둔다. 유사어는 발견 도구일 뿐 동일 ID 판정은 별도 검토한다. W3C SKOS는 개념의 선호/대체 레이블과 매핑에 관한 표준으로 활용 후보이지만 여기서는 SKOS 전문을 검토하지 않았으므로 규범 채택은 별도 확인 필요. 용어 일관성의 직접 지침은 INCOSE C11: https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 .

### 4.4 사용자 설명을 이용한 예제(실제 저장소 현황이 아님)

| 사실 ID | 종류 | 알려진 내용 또는 질문 | 분류 후보 | 요구 초안의 의미 |
|---|---|---|---|---|
| F01 | Actor/Constraint | 변경 작성자와 그 변경 승인자는 달라야 한다 | KNOWN_REQUIRED | 같은 변경에 대한 자기 승인 금지 |
| F02 | Action | 작업마다 개발 기록을 그래프와 동기화 | KNOWN_REQUIRED | 작업 후 기록 동기화 |
| F03 | Interface | 요구·결정·설계·코드·시험의 관계는 그래프 경로를 사용 | KNOWN_REQUIRED | 문자열이 아닌 유형화된 링크로 추적 |
| F04 | Actor | 최종 결정 주체는 사람 | KNOWN_REQUIRED | 사람 최종 판정 기록 |
| F05 | Constraint | 용어와 ID를 용어집으로 통일 | KNOWN_REQUIRED | 정규 ID와 허용 용어 사용 |
| F06 | Exception | 동기화 실패 후 재시도 정책은? | KNOWN_UNRESOLVED | 생성 금지, 질문 카드 |
| F07 | State | 어떤 상태에서 변경 승인이 가능한가? | KNOWN_UNRESOLVED | 결정 대기 |
| F08 | Constraint | 승인 기록의 저장 기간은? | KNOWN_UNRESOLVED | 값 추정 금지 |
| F09 | Context | 시스템은 명명 그래프를 사용한다 | KNOWN_CONTEXT 또는 설계 제약 후보 | 의무 여부를 별도로 확정 |

근거는 사용자가 제공한 이번 연구 질문의 설명이며 외부 문헌 사실이 아니다. 실제 ID와 승인 상태는 예시이다. F01에 대해 '작성자'와 '승인자'라는 단어가 이미 등장하더라도 같은 변경에 대해 두 주체가 달라야 한다는 관계를 표현하지 않았다면 F01은 미충족이다. F02에서 실패 처리가 언급되지 않아도 F06이 아직 미확정이므로 자동으로 재시도 횟수를 발명해서는 안 된다.

### 4.5 요구사항 초안 템플릿과 의미 충족 판정

본 보고서 제안 템플릿:

~~~text
요구 ID / revision:
출처 사실 ID들:
근거 위치 / 원문 hash:
적용 범위:
조건 또는 트리거:
시스템(책임 주체):
의무/금지 + 행위 + 대상:
측정 가능한 결과 / 단위 / 비교 기준:
예외 또는 명시적 N/A:
검증 방법과 예상 결과:
상위 필요 / 결정 ID:
가정 및 미확정 질문:
작성 주체 / 상태: DRAFT
~~~

조건·트리거를 표현하는 것은 요구사항의 내부적 품질에도 중요하다. INCOSE 공식 공개 자료에서는 Mavin 등의 EARS 계열을 소개하며 이벤트, 상태, 비정상 동작, 선택 기능 조건을 구별한다. Mavin, Wilkinson, Harwood & Novak (2009), Easy Approach to Requirements Syntax, IEEE RE 2009; INCOSE 공개 강의 자료 https://www.incose.org/docs/default-source/working-groups/requirements-wg/shared_gtwr/gtwr_characteristics_section_4_050423.pdf?sfvrsn=9a7548c7_2 . 본문은 한국어로 재구성한 프로젝트 템플릿이며 EARS 정식 문법의 그대로 인용은 아니다. 완전한 템플릿이 있어도 별도 요구의 누락은 발견되지 않을 수 있다.

의미 충족 규칙: 근거 의무를 조건 G_f가 참일 때 효과 H_f를 요구하는 것으로 표현하고, 요구 집합의 조건과 효과를 G_r, H_r로 표현했을 때 해당 적용 범위에서 G_f를 충족하는 모든 경우에 의무 H_f가 강제되는지를 확인한다. 논리적 모델이 일관된 경우의 이상적인 판정은 B∧R_s ⊨ obligation(f)로 나타낼 수 있다(B=승인된 배경 도메인/해석 규칙). 그러나 자연어에서 이를 자동 증명하는 일반 절차는 not found. 실무에서는 조건·효과·극성·양화·단위의 필드 비교와 독립 의미 검토를 함께 적용한다. 더 강한 요구가 의미상 충족하더라도 추가 범위를 정당화하는 정확성 검사에 통과해야 한다.

한 요구가 여러 원자 사실을 충족할 수 있고 여러 요구가 합쳐 하나를 충족할 수 있다. 후자의 경우 승인된 공동 충족 집합 ID와 구성 요구 버전을 저장한다. 일부만 남아 있는 경우 전체 충족 판정을 무효화한다.

## 5. 반대 증거, 순환 참조, 개방 세계와 분모 조작

### 5.1 순환 참조로 인한 가짜 완전성

정의상 현재 요구 R에서 사실 F를 추출하고 F를 다시 R에 매핑하면 추출기와 매핑기가 일치하는 만큼 높은 점수를 얻는다. 원래 요구에 없던 독립적인 사실은 분모에 들어오지 않는다. Arora 2019의 스코핑 방식과 Kassab 2025의 생성 모델은 유용한 접근이나 전역 독립 참조집의 존재를 보증하지는 않는다. Ferrari 2014의 전방향 반례도 입력 커버리지의 한계를 보여준다. 출처: https://link.springer.com/article/10.1007/s10664-019-09693-x ; https://doi.org/10.1109/ASE63991.2025.00328 ; https://doi.org/10.1007/978-3-319-05843-6_3 .

제안: 분모의 계보 태그를 독립 근거, 이전 확정 명세, 현재 초안 파생, 코드 관찰, 가정, 미검증 외부 자료로 나눈다. 독립적으로 승인된 원천까지 도달하지 못한 현재 초안 파생 사실은 평가 K_s에 곧바로 넣지 않는다. 이전 버전의 명세는 독립적일 수 있으나 현재 요청과 충돌·노후화할 수 있으므로 적용 판정을 요구한다. 도출 의무가 순환 참조만으로 지지되면 candidate로 유지한다.

### 5.2 개방 세계와 국소 폐쇄의 경계

W3C OWL 2 Primer (2012)는 그래프에 명시되지 않은 것이 거짓이라고 단정하지 않는 개방 세계 관점을 설명한다. RDF 그래프는 트리플 집합이며 RDF dataset은 기본 그래프 및 명명 그래프들로 구성된다. 출처: https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/rdf11-concepts/ . SPARQL의 FILTER NOT EXISTS는 선택한 데이터와 바인딩에서 패턴 매칭이 없는지를 검사한다. 현실에서의 비존재를 증명하는 것은 아니다. 출처: https://www.w3.org/TR/sparql11-query/#negation .

Darari, Nutt, Razniewski & Rudolph (2020, 온라인 공개 2019), Completeness and soundness guarantees for conjunctive SPARQL queries over RDF data sources with completeness statements, Semantic Web, https://doi.org/10.3233/SW-190344 ; 전문 https://journals.sagepub.com/doi/10.3233/SW-190344 (§2.2, Definitions 3–4). 완전성 선언의 의미를 논문 표기 대신 동등한 수학적 표현으로 쓰면, G⊆G' (관측 그래프와 허용 가능한 이상적 확장), P_C=비어 있지 않은 기본 그래프 패턴, Q_C=해당 패턴을 CONSTRUCT하는 질의일 때

$$
(G,G')\models \operatorname{Compl}(P_C)
\quad\Longleftrightarrow\quad Q_C(G')\subseteq G.
$$

즉 해당 선언을 만족하는 확장에서 패턴의 모든 해당 트리플이 G에도 있어야 한다. 선언 그 자체는 실제 세계의 모든 정보를 알아냈다는 증거가 아니며, 선언의 신뢰성과 범위가 전제다. 저자들은 선언을 활용하는 질의 완전성/건전성 추론을 연구했다.

우리 적용: '기준 커밋 b에서 승인된 변경 C의 검토자 기록은 완전하다'처럼 특정 데이터, 패턴, 시점에 한정한다. 해당 근거가 없다면 상태를 UNKNOWN으로 두고 missing link를 기록상 공백이라고만 표시한다. 명명 그래프는 데이터 분리 수단이고 그 자체가 폐쇄 세계 선언이나 접근 제어는 아니다. SPARQL과 SHACL 검사는 고정된 그래프의 무결성을 확인하는 운영 계약으로 쓴다.

### 5.3 중복과 단위 분할

같은 승인 금지 규칙을 10번 적어도 하나의 사실을 10번 충족한 것으로 세지 않는다. 반대로 '승인 금지' 하나의 개념만으로 서로 다른 상태와 권한 조건을 충족했다고 세지 않는다. 동등한 표현은 단일 ID, 의미상 다른 조건은 별도 ID, 파생 사실과 원천 사실의 포함 여부는 사전 규칙으로 결정한다. 세부 단위를 임의로 바꾸면 전후 점수를 비교할 수 없으므로 인벤토리 스키마 버전을 기록한다. Arora 2019에서 반복 참조가 모델 민감도를 약화시킬 수 있었고 INCOSE C11은 중복·일관성을 다룬다. 출처: https://link.springer.com/article/10.1007/s10664-019-09693-x ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 .

### 5.4 버전 변경·분모 변화에 따른 점수 해석

가상 예: v1에서 20/20, v2에서 새 의무 5개를 발견하고 2개만 추가해 22/25가 되었다. 점수는 100%→88%로 내려가지만 이미 표현한 사실 수는 늘었다. 나빠졌다고 단정하지 않는다. 동일 코호트 C_old와 새 인벤토리 C_new, 신규 발견, 범위 제외, 변경/재검토 건수를 동시에 제시한다. 새 사실을 삭제해 점수 올리기, 중복 의무를 쪼개 점수 올리기, 상위 관계만 연결해 세부 누락 숨기기를 금지한다.

기준 집합이 커질 때 남은 사실 수를 통계적으로 추정하는 방법은 개방 세계 KB 분야에 존재하지만(https://doi.org/10.1145/3639563 ), 우리처럼 작은 동적·의존적 요구 사실의 전역 크기를 추정하는 신뢰 가능한 경험식은 not found. 전문가 합의나 여러 LLM의 일치도도 전체 진실의 분모를 알려주지 않는다. 알려진 사실의 목록 완전성은 운영상 주장으로만 관리한다.

## 6. named graph 완전성 검사기 설계

이 절은 구현 제안이다. W3C RDF 1.1, OWL 2 Primer, SPARQL 1.1, SHACL 및 PROV-O의 표준 기능을 조합한다. https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ . 예시 코드는 현재 저장소에서 실행·검증하지 않았다. 실제 그래프 네임스페이스, 권한, 엔진에 맞춘 통합 검증이 필요하다.

### 6.1 데이터 그래프와 쓰기 권한

| 그래프(예시 IRI suffix) | 내용 | 쓰기 역할 |
|---|---|---|
| schema:v1 | TBox/RBox, 용어집 ID/관계 타입 | 스키마 관리자 |
| evidence:b42 | 발화·승인된 결정·계약·관찰 자료의 버전 | 수집 실행기, 변경 이력 보존 |
| facts:b42 | 사실 인벤토리, 근거 연결, 적용/의무 여부 | 사실 검토 역할 |
| scope:b42 | 포함 사실 ID, 기준 커밋/그래프 해시, 폐쇄 선언 | 독립 기준 승인자 |
| req:b42 | 요구사항, 구조 필드, revision | 작성 에이전트(초안) |
| mapping:b42 | 사실별 충족 주장, 대상 요구 버전 묶음, 독립 판정 | 매핑 작성/독립 승인 역할 분리 |
| delivery:b42 | 결정·설계·점검·코드·시험 실행·채택 링크 | 해당 실행기 |
| gap:b42 | 누락·부분·충돌·질문·검사 이력 | 검사 실행기 |
| proposal:b42 | 근거로 뒷받침된 수정 제안 | 보완 에이전트 |
| audit:b42 | 권한 및 판정 이벤트, 변경 전후 해시 | 감사 실행기 |

명명 그래프 IRI가 같더라도 데이터가 변경될 수 있기 때문에 실행 ID·해시·커밋을 함께 보존한다. 증거 데이터에서 비롯한 사실, 승인된 요구, 실제 관찰 동작을 섞어서 덮어쓰지 않는다. 실제 분리 권한은 서버/API 및 저장소 규칙으로 구현한다. PROV-O는 Entity/Activity/Agent, wasDerivedFrom, wasAttributedTo 등 계보 표현을 제공한다(https://www.w3.org/TR/prov-o/ ). 이것만으로 권한 검사가 자동으로 되지는 않는다.

### 6.2 구체적 TriG 데이터 예시

아래 예시는 F01만의 고정 범위와 미검증 초안을 나타낸다. 작성자가 매핑과 요구를 모두 승인하려 하면 점수에 반영하지 않는다. 사용자 설명이라는 근거를 임의 외부 URL로 꾸미지 않고 내부 식별자 ex:utterance1로 표시한다. 운영에서는 원문 위치와 해시의 실제 값이 필수다.

~~~trig
@prefix ex: <https://example.org/re#> .
@prefix g: <https://example.org/graph/> .
@prefix prov: <http://www.w3.org/ns/prov#> .

g:evidence-b42 {
  ex:utterance1 a prov:Entity ;
    ex:locator "source request, maker must not approve" .
}
g:facts-b42 {
  ex:F01v1 a ex:Fact ;
    ex:canonicalId ex:F01 ;
    ex:category ex:Constraint ;
    ex:subject ex:ChangeAuthor ;
    ex:predicate ex:mustNotApprove ;
    ex:object ex:SameChange ;
    ex:epistemicStatus ex:Known ;
    ex:applicability ex:Applicable ;
    ex:requiresRequirement true ;
    ex:critical true ;
    prov:wasDerivedFrom ex:utterance1 .
}
g:scope-b42 {
  ex:B42 a ex:Baseline ;
    ex:includes ex:F01v1 ;
    ex:status ex:Frozen .
}
g:req-b42 {
  ex:R01v1 a ex:Requirement ;
    ex:canonicalId ex:R01 ;
    ex:scope ex:B42 ;
    ex:status ex:Draft ;
    ex:author ex:AgentA ;
    ex:statement "변경 작성자가 같은 변경을 승인하지 못하도록 한다." .
}
g:mapping-b42 {
  ex:M01 a ex:CoverageClaim ;
    ex:scope ex:B42 ;
    ex:fact ex:F01v1 ;
    ex:member ex:R01v1 ;
    ex:author ex:AgentA ;
    ex:status ex:Pending .
}
~~~

여기서 사실의 subject/predicate/object는 예시 의미 구조다. 두 행위자가 동일 변경을 기준으로 비교된다는 의미를 정규식 또는 규칙 구조에서 명시해야 한다. 같은 에이전트가 초안을 만들었다는 정보만으로 의미 충족을 판정하지 않는다. 본 예시의 분모는 1이고 승인 충족은 0이다.

### 6.3 SHACL로 구조 검사, SPARQL로 사실별 빠진 요구 조회

SHACL (W3C Recommendation, 2017)은 shapes graph의 제약에 대해 data graph를 검사한다. sh:minCount는 최소 값 노드 수이고 그 미만이면 검증 결과가 생성된다(https://www.w3.org/TR/shacl/#MinCountConstraintComponent). 원장 자체가 완전하다는 뜻이 아니다.

~~~turtle
@prefix ex: <https://example.org/re#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix prov: <http://www.w3.org/ns/prov#> .

ex:FactShape a sh:NodeShape ;
  sh:targetClass ex:Fact ;
  sh:property [ sh:path ex:canonicalId ;
                sh:minCount 1 ; sh:maxCount 1 ;
                sh:nodeKind sh:IRI ] ;
  sh:property [ sh:path ex:category ; sh:minCount 1 ] ;
  sh:property [ sh:path ex:epistemicStatus ;
                sh:minCount 1 ; sh:maxCount 1 ;
                sh:in (ex:Known ex:Unknown ex:Disputed ex:Candidate) ] ;
  sh:property [ sh:path ex:applicability ;
                sh:minCount 1 ; sh:maxCount 1 ;
                sh:in (ex:Applicable ex:NotApplicable ex:Undecided) ] ;
  sh:property [ sh:path ex:requiresRequirement ;
                sh:minCount 1 ; sh:maxCount 1 ;
                sh:in (true false) ] ;
  sh:property [ sh:path prov:wasDerivedFrom ;
                sh:minCount 1 ; sh:nodeKind sh:IRI ] .
~~~

이 예제는 필수 속성을 보여준다. 실제 적용에서 근거 그래프에 해당 원천이 존재하는지, 정규 ID 유일성, 참조 무결성 및 값·권한 검증을 추가한다. Unknown 상태에는 근거가 '미확정 질문의 출처'일 수 있으므로 알려진 의무와 같은 의미로 해석하지 않는다. 여러 named graph를 SHACL 엔진의 data graph로 넘길 때 필요한 버전 고정 투영/합성 방법을 명시한다. 임의 union default graph 사용은 피한다.

SPARQL 1.1 예시: 동결 범위의 알려진 요구사항화 의무 중 독립 승인된 유효 충족 주장으로 덮이지 않은 사실 ID를 조회한다. 공동 충족 집합의 모든 구성원이 현재 승인 상태여야 한다. 운영에서는 충족 판정 시 사용한 정확한 revision IRI, 승인자의 권한 및 증거 무결성을 추가 검사한다.

~~~sparql
PREFIX ex: <https://example.org/re#>
PREFIX g: <https://example.org/graph/>
PREFIX prov: <http://www.w3.org/ns/prov#>

SELECT DISTINCT ?fid ?f ?kind ?evidence ?critical
WHERE {
  GRAPH g:scope-b42 {
    ex:B42 ex:status ex:Frozen ; ex:includes ?f .
  }
  GRAPH g:facts-b42 {
    ?f a ex:Fact ;
       ex:canonicalId ?fid ;
       ex:category ?kind ;
       ex:epistemicStatus ex:Known ;
       ex:applicability ex:Applicable ;
       ex:requiresRequirement true ;
       prov:wasDerivedFrom ?evidence .
    OPTIONAL { ?f ex:critical ?critical }
  }
  FILTER NOT EXISTS {
    GRAPH g:mapping-b42 {
      ?m a ex:CoverageClaim ;
         ex:scope ex:B42 ; ex:fact ?f ;
         ex:member ?anyMember ;
         ex:status ex:Approved ;
         ex:judgment ex:Full ;
         ex:author ?maker ;
         ex:reviewer ?reviewer .
      FILTER(?maker != ?reviewer)
    }
    FILTER NOT EXISTS {
      GRAPH g:mapping-b42 { ?m ex:member ?member }
      FILTER NOT EXISTS {
        GRAPH g:req-b42 {
          ?member a ex:Requirement ;
                  ex:scope ex:B42 ;
                  ex:status ex:Approved ;
                  ex:author ?ra .
          FILTER(?ra != ?reviewer)
        }
      }
    }
  }
}
ORDER BY ?fid
~~~

쿼리 의미: 외부 NOT EXISTS는 유효 Full 매핑이 없음을 탐지하고 내부 NOT EXISTS는 유효하지 않은 구성 요구가 하나라도 있으면 매핑을 거절한다. 매핑에 최소 한 구성원을 요구한다. 조회 결과는 '미기재, 부분, 대기, 충돌, 승인 무효'의 합집합이며 자동으로 순수 누락이라고 부르지 않는다. 예시 데이터에서는 F01이 반환된다. 의미 충족을 기계적으로 증명하지 않고 ex:judgment Full이라는 독립 승인에 의존한다. Full 승인 주장 자체가 실제 근거와 부합하는지 심사해야 한다. 기술 근거: https://www.w3.org/TR/sparql11-query/#negation 및 https://www.w3.org/TR/sparql11-query/ .

추가 안전조건: 동일 factId에 복수 활성 revision이 없도록 검사, 매핑의 모든 member가 동일 기준 버전에 있는지 확인, 충돌 및 stale 상태가 있으면 Approved/Full 자격을 제거, 리뷰어의 실재 역할과 독립성을 감사 그래프와 서버 권한에서 검증. 단순 author URI 부등식은 별칭 계정이나 동일 실행 주체의 우회를 막지 못한다.

분모 질의는 위 SELECT의 최초 두 GRAPH 패턴으로 COUNT(DISTINCT ?fid)를 계산하고, 누락 수는 위 결과의 고유 fid 수로 계산한다. N_C=N_K-N_M. 기준 그래프를 동일 snapshot으로 읽는다. 다중 evidence 행 또는 다중 requirement 링크가 집계를 부풀리지 않게 DISTINCT canonicalId를 쓴다. 미확정·분쟁 상태는 각각 별도 쿼리로 내보내고, 잘못된 상태로 분모에서 빠진 원장 항목은 SHACL 및 범위 완결성 검토에서 별도 경고한다.

### 6.4 점검표가 반환할 실제 레코드

| 항목 | 반환해야 할 값 |
|---|---|
| gapId / baseline / factId / revision | 무엇이 어떤 기준에 비어 있는가 |
| 유형 | ABSENT / PARTIAL / CONTRADICTS / REVIEW_PENDING / STALE / UNKNOWN / LINK_ONLY |
| 의미 비교 | 빠진 주체·조건·대상·결과·극성 등 구조화된 차이 |
| 근거 | 원천 IRI, 원문 위치, hash, 허용된 도출 규칙 |
| 경로 | 기준→사실→출처, 현재 요구↔매핑→사실(있는 경우) |
| 영향 | 관련 결정, 설계 조각, 코드, 테스트 ID |
| 제안 가능 범위 | 추가 허용 필드, 고쳐서는 안 되는 필드 |
| 검증 | 기대 관측/판정 또는 미확정 질문 |
| 권한·상태 | 작성자, 독립 검토자, 사람 최종 판정 |
| 결과 | 제안 ID, 검토 상태, 채택/기각 이유, 재측정 실행 ID |

LINK_ONLY는 의무와 요구의 단순 링크만 있고 의미 승인 근거가 없는 경우이며 0점이다. known gap과 unknown question을 동일한 '고칠 일'로 섞지 않는다. 결측의 탐지 결과는 저장하되 인간 승인 전 자동으로 사실 원장을 조정하지 않는다.

### 6.5 추적 경로와 설계·코드 드리프트

권고 경로는 다음과 같은 타입이 명시된 관계다(이름은 예시):

~~~text
Utterance -> Decision -> FactRevision <- CoverageClaim -> RequirementRevision
RequirementRevision -> DesignPieceRevision -> ChecklistItem
DesignPieceRevision -> CodeChange -> TestRun -> AdoptionVerdict
~~~

실제 모델은 다대다이며 테스트가 설계가 아니라 직접 요구를 검증하는 경우도 있어 별도의 verifies 관계를 허용한다. 평가 쿼리는 필요한 경로 타입·방향·버전이 정해져 있어야 한다. 단순 도달 가능성(ex:relatedTo*)은 의미 충족으로 세지 않는다. 상위 요구가 채택되어도 하위 설계 조각이 오래된 revision을 구현했다면 stale로 반환한다. 코드 관찰은 설계 사실 확인을 돕되 코드가 이미 그렇게 동작한다는 이유로 요구를 정당화하지 않는다. INCOSE의 일관성·정확성·생애주기 정합 지침과 NASA의 양방향 추적/검증 행렬이 배경이다. https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/ .

단계별 지표(제안): 동일 K_s 분모를 쓰는 C_R(요구 승인), C_D(요구 및 설계 승인), C_I(요구·설계 및 구현 연결 확인), C_T(앞 단계와 유효한 시험 판정 확인), C_A(앞 단계와 최종 채택)를 각각 정의한다. 단계 j에 필요한 이전 관문까지 만족하면 indicator=1, 그 외 0, C_j=합/N_K. 이 정의 아래 C_R≥C_D≥C_I≥C_T≥C_A이다. N_K=0이면 NA. 독립적인 링크 존재율은 다른 지표로 보고한다. 시험 실패와 미실행은 구분한다. 채택 승인 주체와 작성 주체의 동일성은 별도 차단한다.

## 7. 약한 에이전트가 할 일: 근거 기반 제한적 보완

제안되는 최소 작업 프로토콜은 '모르는 것을 채우기'가 아닌 '이미 확인한 사실을 명세의 빈 부분에 옮기기'이다.

~~~text
입력: frozen baseline + gapId + factId/revision + evidence excerpt
      + canonical IDs + 허용 template + allowedWriteFields
1. 기준, 근거 hash, fact 상태를 확인한다.
2. KNOWN_REQUIRED이고 근거가 충분한 경우만 진행한다.
3. ABSENT이면 해당 사실만 표현하는 후보 요구를 생성한다.
   PARTIAL이면 부족한 구조 필드만 수정한다.
   CONTRADICTS/STALE이면 임의 선택하지 않고 독립 검토로 회송한다.
4. 추가 의미, 새 정책, 수치, 예외를 발명하지 않는다.
5. 불명확한 필드는 질문 ID를 생성하고 UNKNOWN을 유지한다.
6. 근거 → 사실 → 제안 요구 revision의 매핑을 DRAFT로 저장한다.
7. SHACL/ID/범위/권한/중복 검사 결과와 수정 diff를 제출한다.
8. 독립 검토자가 의미 충족 및 근거를 판단한다.
9. 사람 최종 채택 후에만 승인 레코드를 기록한다.
10. 같은 기준으로 다시 계산하고 후속 설계·시험 영향 목록을 생성한다.
~~~

출력 계약: proposalId, gapId, factRevision, evidenceRefs, changedFields, proposedRequirement, verificationCandidate, unresolvedFields, status(DRAFT/NEEDS_DECISION). 작성자는 승인 그래프·사실 원장에 직접 쓰지 못하도록 한다. 입력 사실을 근거 없이 재해석하거나 이미 승인된 다른 요구를 삭제하는 변경도 거절한다.

예: F01 자기 승인 금지의 누락에 대해 '시스템은 변경의 작성자가 그 변경의 승인자로 기록되는 것을 허용하지 않아야 한다'라는 초안과 '작성자=승인자 입력 시 승인되지 않는지 검사'라는 시험 후보는 알려진 금지에서 직접 도출된다. 그러나 HTTP 상태 코드나 화면 알림 문구, 예외 승인자의 존재는 근거가 없으므로 미확정으로 남긴다. F06의 재시도 정책은 숫자를 제안해 확정하는 대신 결정 질문만 생성한다. 이 예는 실제 코드 작동에 대한 진술이 아니다.

근거: Kaiya & Saeki의 온톨로지 기반 유도(https://www.sci.kanagawa-u.ac.jp/info/kaiya/papers/200609-re-saeki.pdf ), INCOSE 필요·정확·검증 가능성(https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 ), W3C PROV-O/SHACL/SPARQL(https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ), AI 복원 실험 및 한계(https://doi.org/10.1109/ASE63991.2025.00328 ). 구체적인 약한 에이전트 계약 및 승인 분리로 인한 효과 크기: not found; 우리 실험으로 측정해야 한다.

## 8. 검증 실험과 운영 판단

### 8.1 탐지 평가와 실제 요구 완전성을 분리

독립 검토자가 사전에 동결한 주입 누락 집합 G (gold)와 탐지기가 반환한 고유 gap 사실 ID 집합 P를 사용한다. 매핑 동등성 규칙과 단위를 사전 동결한다.

$$
TP=|P\cap G|,\quad FN=|G\setminus P|,\quad FP=|P\setminus G|.
$$
$$
\mathrm{Recall}=\frac{TP}{TP+FN},\quad
\mathrm{Precision}=\frac{TP}{TP+FP},\quad
F_1=\frac{2TP}{2TP+FP+FN}.
$$

이 식은 판정 단위가 같은 주입 누락 벤치마크에 대한 정의이다. 자연 발생 결함을 별도로 발견하면 그것을 무조건 FP로 확정할 수 없으므로 독립 검토 후 정답 확장분을 별도 기록한다. 분모가 0이면 NA. 단위는 모두 고유 누락 항목 개수, 비율은 무차원. 전체 요구사항 완전성 C_K와 탐지 재현율은 서로 다르다. 출처: Dalpiaz et al. Table 3, https://doi.org/10.1007/978-3-319-77243-1_8 ; Kassab & AbdElhameed §III, https://doi.org/10.1109/ASE63991.2025.00328 .

공수 지표(우리 제안):

$$
E_{\mathrm{total}}=E_{\mathrm{inventory}}+E_{\mathrm{mapping}}+
E_{\mathrm{review}}+E_{\mathrm{repair}}+E_{\mathrm{rerun}}.
$$
$$
\eta=\frac{TP}{E_{\mathrm{total}}},\quad
A_{\mathrm{grounded}}=
\frac{\#\text{독립 검토에서 근거 충족으로 승인된 수정}}{\#\text{제출 수정}}.
$$

E는 사람-분(person-minute)이며 중복 계산하지 않는다. 토큰, 에이전트 비용, 벽시계 시간은 단위가 다르므로 별도 원장으로 측정한다. eta 단위는 정확 탐지 건/사람-분, A는 비율. 실제 비용에는 초기 인벤토리 구축 비용과 유지비용을 포함하고 여러 릴리스에 걸쳐 상각한 결과도 별도 보고한다. 근거 위반율=근거가 지지하지 않는 확정 주장 수/제출된 확정 주장 수로 별도 측정한다.

### 8.2 평가 설계(신규 제안)

| 시험 팔 | 처리 |
|---|---|
| A | 일반 문서 읽기/길이 또는 문장수 기반 현행 검사 |
| B | 개념 존재 및 관계 매핑 |
| C | 동결 사실 인벤토리+구조적 의미 매핑+SPARQL 누락 출력 |
| D | C+근거 제한 보완 에이전트+독립 판정 |

같은 기준 명세/주입 사건을 모든 팔에 사용하고 인간 평가자와 모델 버전, 실행 예산, 반복 조건을 기록한다. 표본은 작업 유형별 실제 과거 요청을 층화하여 선정한다. 표본수는 우리 로그의 분산·목표 효과·검정 계획에서 결정하고 임의 숫자를 문헌 검증값으로 제시하지 않는다(적정 표본 수 not found). 실험 단위는 작업 또는 명세이며 반복 에이전트 호출이나 문장 수를 독립 표본으로 과대 계산하지 않는다.

주입 유형: 전체 의무 삭제, 조건 삭제, 극성 반전, 수치/단위 삭제, 행위자 누락, 상태별 행위 누락, 인터페이스의 방향 변경, 예외 누락, 동의어/ID 오류, stale revision, 작성자 자기 승인, 중복으로 가려진 누락, 존재하지 않는 외부 근거. 일부는 의미 완전성이 아니라 정확성·무결성 검사의 음성 대조군이다. 각 유형의 TP/FP/FN·소요 비용·보완 승인/기각을 따로 집계한다.

검증 시나리오: (i) 모든 사실이 덮이면 gap 0; (ii) 한 사실의 매핑만 제거하면 그 ID 1개 반환; (iii) 요구 전체 삭제와 조건 삭제 모두 검출 가능 여부; (iv) 동의어 교체 후 정규 ID가 유지되면 점수 불변; (v) 중복 문서 추가로 분모/분자 불변; (vi) 빈 분모 NA; (vii) 불확실한 사실 추가로 질문 수 증가, 기존 K_s 점수 불변; (viii) 새 의무 승인 시 새 기준 버전 생성; (ix) 오래된 요구 revision, 자기 승인, 근거 변경 시 충족 취소; (x) 다른 명명 그래프의 무관한 승인 링크로 우회하지 못함; (xi) 복수 요구 중 하나가 폐기되면 공동 충족 무효; (xii) 사실 정의 자체의 오류를 찾아낸 경우 원장 개선과 점수 평가를 별도 기록.

### 8.3 채택 게이트 및 화면

추천하는 운영 게이트(합의 전 후보): 사실 원장/기준·버전 무결성 통과, 중요 의무 미충족 0, 승인 분리 위반 0, 근거 없는 확정 보완 0, 결정 대기 중 출시 차단 질문 0, 유효 테스트 및 승인 경로 확인. 모든 알려진 의무 C_K=100%를 목표로 하더라도 우선순위별 예외 채택은 독립 인간 판정·만료 조건을 별도 기록하고 분모에서 조용히 삭제하지 않는다. 이 수치는 정책 후보이지 실증된 최적 합격선은 아니다.

현황판의 주 표시 예:

~~~text
범위: B42 / fact inventory v7 / req baseline r19
알려진 의무 충족: 32/40 (80%)
미충족: 8 = 미기재 4 + 부분 2 + 충돌 1 + 검토대기 1
미확정 질문: 10 / 범위 제외: 3 / 미발견 의무 전체수: not found
단계별: 요구 32/40 -> 설계 27/40 -> 구현 24/40 -> 시험 21/40 -> 채택 18/40
최근 변경: 신규 사실, 폐기/재검토, 기준 변경 구분
~~~

위 수치는 화면 설계용 가상 예제다. 클릭 시 누락 사실과 출처, 관계 경로 및 수정 가능 여부가 나와야 한다. 문서 분량은 오히려 검토 부담을 보는 보조 자료로만 둔다.

## 9. 확인되지 않은 항목 및 조사 한계

| 항목 | 이번 조사 결과 |
|---|---|
| 요구 길이/문장수와 의미적 완전성의 보편 함수 | not found |
| 모든 산업·모든 요구 유형에서 도메인 모델 누락 탐지 재현율 보장 | not found |
| 2019 Arora 연구의 실제 분석가 누락 탐지 재현율·정밀도·전체 구축 공수 | not found (민감도 실험과 부분 공수만 확인) |
| Kaiya의 인쇄 CMP 방향 불일치에 대한 정오표 | not found |
| 2003 Zowghi & Gervasi의 2004 정오표 수정 전문 | not found (서지 확인) |
| INCOSE v4 유료 원문 전체 | not found (공식 요약본과 판매 페이지 확인) |
| 미래의 모든 도메인 사실의 개수 | not found (국소 참조집 외 절대 분모 없음) |
| 우리 조직의 실제 known fact 총수·탐지율·약한 에이전트 보완 성능·절약 비용 | not found (미실측) |
| 제안 named graph 질의의 저장소 내 실제 실행 결과 | not found (예시 설계만 제시) |
| 가중치 및 합격선에 대한 우리 상황의 외부 실증 기준 | not found |

원문 접근: Arora는 출판사 공개 전문, Zowghi는 대학 공개 저자본, INCOSE는 공식 요약, Kaiya와 Dalpiaz 및 Porter는 저자 공개본, Ferrari와 Kassab은 저자가 공개한 전문, W3C는 공식 표준 문서를 활용했다. 일부 PDF 페이지 이미지 요청은 캐시/내부 오류로 실패하여 텍스트 원문으로 수치를 대조했다. Sandahl 재현 연구의 직접 출판사 전문은 열람 실패했고 공개 초록 및 연구그룹 서지로 확인한 범위만 사용했다. Lindland 원 출판사 전문은 확인하지 못해 서지와 두 후속 논문의 설명을 사용했다. 최근 연구 전수 검토가 아니고, 2025년 연구 데이터의 원시 로그 재현은 수행하지 않았다.

## 10. 결론 및 우리 시스템에 대한 근거-조치 매핑

선택해야 할 것은 더 많은 글을 작성하는 에이전트가 아니라 **확정 사실을 분모로 삼고, 빠진 사실을 ID와 근거로 돌려주는 독립적인 요구사항 완전성 검사기**다. 전체 사실을 알고 있다는 주장 대신 어떤 범위에서 무엇을 알고 있고 무엇을 아직 모르는지 명시한다. 기존 그래프 구조 위에서 초안 작성, 의미 충족 승인, 구현 검증, 최종 채택을 분리하고, 단계마다 사실 단위의 고유 분모를 사용하면 팀이 검증해야 할 빈칸을 구체적으로 다룰 수 있다. 이는 문헌의 확립된 개념을 적용한 설계 제안이며 우리 환경의 실증 검증은 8절에 따라 남아 있다.

| 우리 사례의 권고 | 문헌상 근거 및 출처 URL |
|---|---|
| 구문 검사와 외부/의미 완전성 점수 분리 | Zowghi & Gervasi 2003: https://doi.org/10.1016/S0950-5849(03)00100-9 ; Arora 2019: https://link.springer.com/article/10.1007/s10664-019-09693-x |
| 알려진 개념·상호작용을 분모로 측정, 분량은 보조값 | Ferrari et al. 2014: https://doi.org/10.1007/978-3-319-05843-6_3 |
| 조건·제약·객체·행위·예외를 별도 의무로 원자화 | Arora 2019: https://link.springer.com/article/10.1007/s10664-019-09693-x ; INCOSE 2023: https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 ; NASA: https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 온톨로지 관계로 누락 후보를 생성하고 적용 여부 독립 검토 | Kaiya & Saeki 2005/2006: https://www.sci.kanagawa-u.ac.jp/info/kaiya/papers/200509-qsic-saeki.html ; https://www.sci.kanagawa-u.ac.jp/info/kaiya/papers/200609-re-saeki.pdf |
| 동결·독립 참조 모델 사용, 미래 기능 완전성과 입력 커버리지 구분 | Ferrari 2014: https://doi.org/10.1007/978-3-319-05843-6_3 ; Arora 2019: https://link.springer.com/article/10.1007/s10664-019-09693-x |
| 절대 완전성 주장 금지, unknown 및 폐쇄 선언을 별도로 관리 | https://doi.org/10.1145/3639563 ; https://doi.org/10.3233/SW-190344 ; https://www.w3.org/TR/owl2-primer/ |
| 목적별 named graph와 고정 스냅샷, 타입 관계 경로로 검사 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/sparql11-query/ |
| SHACL 구조 검사 및 SPARQL anti-join으로 구체적 사실 ID 반환 | https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/#negation |
| 근거 계보, 변경 버전, 독립 검토, 작성자 승인 금지 | https://www.w3.org/TR/prov-o/ ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; 승인 분리의 세부 정책은 사용자 조건에 따른 제안 |
| 보완 에이전트에게 근거 있는 필드만 허용하고 미확정은 질문으로 유지 | Kaiya & Saeki 2006: https://www.sci.kanagawa-u.ac.jp/info/kaiya/papers/200609-re-saeki.pdf ; Kassab 2025: https://doi.org/10.1109/ASE63991.2025.00328 ; https://www.w3.org/TR/prov-o/ |
| 주입 누락 재현율·정밀도 및 실제 공수로 비교 실험, 단순 체크리스트의 우위 가정 금지 | Dalpiaz et al. 2018: https://doi.org/10.1007/978-3-319-77243-1_8 ; Porter 1995: https://doi.org/10.1109/32.391380 ; Sandahl 1998: https://doi.org/10.1023/A:1009724120285 ; Kassab 2025: https://doi.org/10.1109/ASE63991.2025.00328 |
