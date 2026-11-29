---
id: R024-webgpt
question_id: R024
domain: requirements-engineering
source: webgpt
title: 요구사항 용어집과 통제 어휘
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #24 — 동일 개념의 명칭과 식별자를 통일하되 의미가 다른 유사 용어를 무리하게 합치지 않도록 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R024 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R024 연구 보고서 — 요구사항 공학의 통제 용어집: 개념 식별자, 동의어, 문맥 및 변경 통제

- 조사일: 2026-11-29
- 대상: 대화로 요구를 받고, AI 에이전트가 설계·구현·검증을 수행하며, 마지막에 인간이 채택 여부를 판정하는 지식 그래프 기반 개발관리 시스템.
- 연구 질문: 정당한 동의어·도메인별 의미는 보존하면서 용어와 식별자의 불일치를 어떻게 예방할 것인가?
- 방법: 일반 웹 검색으로 시드 문헌, 요구사항 공학 실증 논문, 용어학 표준, 다국어 용어 추출 연구, RDF/SKOS/SHACL/PROV 표준을 확인한 서술형 문헌 조사. 체계적 문헌고찰 또는 메타분석은 아니다.
- 표기: **[표준]** 명시된 규범 또는 모델의 규칙, **[실증]** 연구에서 관찰된 결과, **[관행]** 가이드가 권고하는 방법, **[제안]** 우리 시스템에 적용하기 위해 새로 설계한 규칙, **[한계]** 확인되지 않았거나 일반화하기 어려운 사항. 표준 준수와 인과적 효과의 입증은 별개다.
- 가정: RDF 데이터셋에 TBox/RBox/ABox와 목적별 named graph를 두고, 요구사항·설계 조각·코드·테스트의 버전을 식별할 수 있다고 가정한다. 실제 저장소 스키마와 기존 승인 흐름은 이 조사에서 검증하지 않았으므로 아래 클래스/속성/ID는 구현 제안이며 현행 이름이라고 주장하지 않는다.

## 0. 요약 및 결론

용어집을 문자열 치환 사전이 아니라 **개념 등록부(concept registry) + 용어 별칭 등록부 + 문맥별 사용 기록 + 버전별 검증 계약**으로 설계하는 것이 핵심이다. 요구사항의 내용과 코드 심볼은 개념 ID 또는 산출물 ID를 명시적으로 참조한다. 검색은 다양한 표현을 받아들이되 채택되는 설계·요구사항은 승인된 의미와 표기 정책을 따른다.

[표준/관행] IREB는 용어집을 특정 도메인의 관련 용어 정의 모음으로 다루며 동의어·동음이의어·약어·상호참조를 포함할 수 있다고 설명한다. INCOSE GtWR v4 R4는 정의된 용어, R36은 수명주기 산출물 전체의 용어·단위 일관성을 요구사항 작성 규칙으로 제시한다. SKOS는 개념을 식별하고 언어별 레이블을 관리할 수 있다. 출처: https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 ; https://www.w3.org/TR/skos-reference/

[실증] Arora 등(2017)의 산업 사례는 후보 추출에서 높은 재현율과 낮은 정밀도가 공존할 수 있음을 보여준다. 따라서 후보 생성과 승인된 의미의 병합은 다른 작업이다. 출처: https://orbilu.uni.lu/bitstream/10993/28943/1/ASBZ_TSE_Manuscript_revised.pdf

[제안] 약한 에이전트에게 의미 자체를 발명하게 하지 말고, 조회 결과·문맥·출처·누락 슬롯을 채우게 한다. 미확정 개념은 후보로 저장하고, 문자열 유사도나 다수 에이전트의 합의만으로 개념을 병합하지 않는다. 변경 작성자와 검토자, 최종 채택자를 기록하고 작성자의 자기 승인을 차단한다. 이 제안의 우리 시스템 대상 효과 크기: not found.

## 1. 시드 문헌 검증 및 근거의 범위

| 시드 | 확인 내용 | 접근 및 사용 범위 |
|---|---|---|
| IREB, CPRE Online Glossary | Glossary, Homonym, Synonym, Requirements Management, Requirements Conflict 등 | 공식 온라인 원문 열람. https://cpre.ireb.org/en/downloads-and-resources/glossary |
| Chetan Arora, Mehrdad Sabetzadeh, Lionel Briand, Frank Zimmer, 2017, IEEE Transactions on Software Engineering 43(10), 918–945 | Automated Extraction and Clustering of Requirements Glossary Terms | 저장소 서지 및 저자 원고 열람. https://orbilu.uni.lu/handle/10993/28943 ; https://doi.org/10.1109/TSE.2016.2635134 ; https://orbilu.uni.lu/bitstream/10993/28943/1/ASBZ_TSE_Manuscript_revised.pdf |
| INCOSE Requirements Working Group, Guide to Writing Requirements v4, 2023 | 공식 판매 페이지에서 판본 확인. 공식 7쪽 요약에서 R4/R6/R36–39 확인 | 유료 전체판은 직접 열람하지 못함. 전체판 세부 규칙 원문: not found. https://portal.incose.org/Web/iCore/Store/StoreLayouts/Item_Detail.aspx?Category=EBOOKS&iProductCode=GUIDEWRITEREQ ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 |

추가 근거는 ISO 1087:2019, ISO 704:2022, ANSI/NISO Z39.19-2005(R2010), SKOS(2009), RDF 1.1(2014), SHACL(2017), PROV-O(2013), 요구사항 용어 추출·모호성·약어 실증 논문, ACTER 다국어 연구다. ISO 공식 페이지는 서지/초록과 공개된 일부 정의를 확인했으며 유료 표준 전체를 검증하지는 않았다. 일부 논문의 PDF 화면 요청은 캐시 오류로 실패하여 추출된 본문과 표를 이용했다. INCOSE 요약 규칙 페이지는 화면으로도 확인했다. 아래 정의는 저작권상 장문 원문 복제가 아니라 조항을 참조한 한국어 의미 번역과 명시적으로 표시한 운영 정의다.

## 2. 개념과 용어의 구분

### 2.1 정의

| 대상 | 정의 및 사용 규칙 | 예시(설계용 가상 예) | 근거 |
|---|---|---|---|
| 개념(concept) | 대상에서 추상화한 특징들의 고유한 결합으로 형성되는 지식 단위. 이름 자체와 별개다. | 채택 판정이라는 개념 | ISO 1087:2019 §3.2.7, https://www.iso.org/standard/62330.html ; https://standards.iteh.ai/catalog/standards/iso/3be3cd08-943b-4d38-898d-e5e7ce36141e/iso-1087-2019 |
| 지칭(designation) | 특정 분야에서 개념을 나타내는 기호적 표현. 용어·고유명·기호 등을 포괄한다. | 채택, adoption, 기호 | ISO 1087 §3.4.1, 위 표준 미리보기 URL |
| 용어(term) | 일반 개념을 언어적 수단으로 표현한 지칭. 단일어·복합 표현 등이 가능하다. | 채택 판정, adoption verdict | ISO 1087 §3.4.2, https://standards.iteh.ai/catalog/standards/iso/3be3cd08-943b-4d38-898d-e5e7ce36141e/iso-1087-2019 |
| 권장어(preferred term) | 해당 개념을 대표하는 일차 용어로 선택된 표현. 언어별로 관리한다. | 채택 판정 | ISO 1087 §3.4.18–21, https://previewnorm.com/iso/ISO%201087-2019%20PDF.pdf ; https://www.iso.org/standard/62330.html |
| 허용어(admitted term) | 권장어와 동의 관계에 있지만 대표로 선택되지 않은 용어. | 검토 결과의 채택 판정과 완전히 같은 의미로 확정된 별칭 | ISO 1087 §3.4.20, https://previewnorm.com/iso/ISO%201087-2019%20PDF.pdf |
| 비권장어(deprecated term) | 사용을 권장하지 않는 지칭. 프로젝트 정책상 과거 문서 해석과 검색에는 남길 수 있다. | 이전 이름 | ISO 1087 §3.4.21, https://www.iso.org/standard/62330.html ; https://www.nordterm.net/filer/publikationer/guider/Guide_to_Terminology.pdf |
| 동의어(synonym) | 같은 언어에서 같은 개념을 지칭하는 다른 표현. 제한된 문맥에서만 치환 가능하다면 준동의어로 분리한다. | 동일 개념에 대한 승인된 별칭 | ISO 19146의 ISO 1087-1 인용 정의, https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A19146%3Aed-2%3Av1%3Aen ; https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 동음이의어(homonym) | 동일한 표기(IREB의 정의 기준)를 가지면서 의미가 다른 용어. | 판(개발 관리 화면) / 판(물류 시뮬레이션 시나리오) | https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 다의어(polysemy) | 하나의 언어 표현에 서로 연관될 수 있는 여러 의미가 대응하는 경우. 운영에서는 동음이의어와 마찬가지로 문맥으로 개념을 구분한다. | 상태: 설비 운전 상태 / 개발 작업 상태 | https://www.w3.org/TR/skos-primer/ ; https://link.springer.com/article/10.1007/s10579-019-09453-9 |
| 식별자(identifier) | [운영 정의] 정해진 네임스페이스에서 하나의 자원을 지속적으로 가리키는 값. 표기나 의미의 설명과 달리 참조의 안정성을 담당한다. RDF의 IRI와 별도 사람이 읽는 코드를 구분한다. | urn:vcca:concept:C-000041 / C-000041 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/skos-primer/ |
| 통제 어휘(controlled vocabulary) | [의미 요약] 선택·통제된 용어와 필요한 관계를 갖는 어휘 체계. NISO는 목록, 동의어 링, 분류체계, 시소러스 등을 대상으로 한다. | 승인된 도메인 개념 목록과 레이블 정책 | https://www.niso.org/publications/ansiniso-z3919-2005-r2010 |
| 용어집(glossary) | 특정 분야에서 중요한 용어들의 정의 모음. | 개발관리 도메인 용어집 | https://cpre.ireb.org/en/downloads-and-resources/glossary |

주의: INCOSE GtWR의 "concept"는 시스템 수명주기에서 문제에 대응하는 방안의 표현을 가리키는 문맥을 갖는다. 이는 용어학의 개념 정의와 무조건 병합할 수 없다. 출처: INCOSE 요약 p.1, https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2

### 2.2 관계의 수학적 모델 [제안]

$C$ = 개념 ID 집합, $L$ = 언어 태그 집합, $S$ = 문맥(도메인·프로젝트·문서 종류 등의 승인된 범위) 집합, $V$ = 불변 용어집 릴리스 집합, $A$ = 별칭 사용 기록 집합.

별칭 관계를 $M_v \subseteq A \times C$로 둔다. 별칭 기록 $a$는 표기 $w(a)$, 언어 $\ell(a)$, 적용 범위 $s(a)$, 허용 상태 $q(a)$, 유효 버전을 가진다. 동일 표기의 서로 다른 별칭 기록은 서로 다른 개념에 연결될 수 있다.

- 동일 개념의 다른 승인 별칭: $M_v(a_1)=M_v(a_2)=c$.
- 동일 문자열이지만 다른 개념: $w(a_1)=w(a_2)$ 및 $M_v(a_1)\ne M_v(a_2)$.
- 후보 해석 집합 $H_v(w,\ell,s)=\{c\in C\mid \exists a:(a,c)\in M_v,\ w(a)\simeq w,\ell(a)=\ell,\ s\text{와 }s(a)\text{가 호환}\}$.
- $\simeq$는 검색용 정규화 문자열 비교이며 의미 동일성의 증명이 아니다.
- $|H|=0$: 미등록. $|H|=1$: 단일 후보(정책과 문맥 일치 검증 필요). $|H|>1$: 문맥 추가 또는 사람 판정. 명시적이고 검증된 concept ID가 있으면 그 ID를 우선한다.

SKOS의 규칙 S14는 한 자원에서 같은 언어 태그에 권장 레이블을 최대 하나로 제한한다. S13은 prefLabel, altLabel, hiddenLabel의 쌍별 배타성을 정의한다. 서로 다른 개념에 같은 레이블이 붙는 일을 전역 금지하는 규칙은 아니다. 우리 정책은 채택된 개념에서 필수 지원 언어의 권장어를 정확히 하나로 강화한다. 표준 근거: https://www.w3.org/TR/skos-reference/#labels

### 2.3 용어집과 온톨로지, 식별자 사전은 다른 층이다

[제안] 용어집은 사람이 사용하는 개념과 명칭의 합의; TBox는 클래스·형식 제약의 모델; RBox는 속성 관계의 모델; ABox는 실제 요구사항·설계·테스트 등 자원과 사실의 기록이다. SKOS concept를 OWL class로 일괄 변환하지 않는다. 필요하면 명시적 ex:denotesClass, ex:denotesProperty를 사용한다. 또한 변수 이름이나 API 키는 용어와 같은 문자열이더라도 개념 ID와 별도의 기술적 식별자다. 출처(모델의 토대): https://www.w3.org/TR/skos-primer/#secskosowl ; https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/rdf11-concepts/

예: 문서에서 C-000041을 참조할 수 있고 클래스 ex:AdoptionVerdict와 연결할 수 있으며, 실제 결정 DEC-000017은 그 클래스의 인스턴스일 수 있다. 어느 것도 서로의 ID를 대신하지 않는다.

## 3. 계측: coverage, inconsistency, review agreement

### 3.1 후보 추출 정확도 [기존 척도]

동일한 데이터셋, 토큰화/표기 정규화 기준 및 평가 단위(고유 용어 문자열, 등장 위치, 또는 개념-의미 쌍)를 고정한다. $G$는 독립 검토로 확정한 정답 집합, $E$는 도구가 추출한 후보 집합이다.

$$TP=|E\cap G|,\quad FP=|E\setminus G|,\quad FN=|G\setminus E|.$$
$$P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN},\quad F_1=\frac{2PR}{P+R}.$$

$P$는 정밀도, $R$은 재현율, $F_1$은 조화평균이다. 모두 무차원이고 백분율로 표시할 때 100을 곱한다. 분모가 0인 경우 본 보고서의 운영 정책은 N/A(해당 없음)로 보고하고 개수도 표시한다. 근거: Arora et al., 2017, §5.5.2, https://orbilu.uni.lu/bitstream/10993/28943/1/ASBZ_TSE_Manuscript_revised.pdf

검토 목록 순위의 상위 $k$개만 보는 경우:

$$P@k=TP_k/k,\qquad R@k=TP_k/|G|.$$

$TP_k$는 상위 $k$개 중 정답인 후보 개수이며, 실제 반환 개수가 $k$ 미만일 때의 정책도 별도 기록한다. 근거: Wang et al., 2013, §6.1, https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf

### 3.2 커버리지 및 불일치 [프로젝트 운영 척도]

아래는 우리 시스템을 위한 조작적 정의다. IREB/INCOSE가 이 이름의 공식을 표준화했다고 주장하지 않는다. 정의된 용어의 사용, 일관성, 모호성 통제라는 원칙에 대응한다. 근거: https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 ; https://www.w3.org/TR/shacl/

릴리스 $v$와 검토 코퍼스 $D$를 고정한다. $U$는 독립 검토로 정한 통제 대상 용어 등장 위치들의 집합이다. 위치는 문서/버전/범위/스팬으로 식별하며 일반 접속사 등은 포함하지 않는다. $K$는 독립 검토가 필요하다고 결정한 개념 집합이다. $R_D$는 채택 후보인 요구사항 개정본 집합, $J$는 독립 검토로 확인한 참조 필요 위치 집합이다. $ok(u)$는 정확한 승인 개념과 버전·범위가 확인된 경우 1, 아니면 0이다.

| 지표 | 정확한 운영 공식 | 해석/분모 |
|---|---|---|
| 개념 커버리지 | $Cov_C=|\{c\in K:c\text{가 승인된 정의를 갖고 }v\text{에 존재}\}|/|K|$ | 독립적으로 확인된 필요한 개념 수 |
| 등장 위치 커버리지 | $Cov_U=\sum_{u\in U}ok(u)/|U|$ | 같은 단어 반복도 각각 계산 |
| 요구사항 완전 참조율 | $Cov_R=|\{r\in R_D:\text{필요 개념이 모두 정확히 연결되고 누락 없음}\}|/|R_D|$ | 요구사항 수. 참조 불필요 판정의 근거를 따로 기록 |
| 기계적 해소율 | $Cov_M=|\{u\in U:\text{자동 조회 결과 단일 승인 후보로 해결}\}|/|U|$ | 정확성 검토와 별도 보고 |
| 미등록률 | $I_0=|\{u\in U:|H_v(u)|=0,\text{유효한 명시 참조 없음}\}|/|U|$ | 표준 용어집 밖에 있는 대상 위치 |
| 미해결 모호율 | $I_A=|\{u\in U:\text{복수 해석이 남고 유효한 명시 참조 없음}\}|/|U|$ | 정당한 동음이의어의 존재 자체는 오류가 아님 |
| 비허용 표기율 | $I_L=|\{u\in U:\text{연결 개념은 맞지만 이 문서 종류의 표기 정책 위반}\}|/|U|$ | 원문 채팅과 인용은 별도 정책 |
| 의미 오연결률 | $I_W=|\{u\in U:\text{제출된 concept ID가 정답 의미와 다름}\}|/|U|$ | 자동 린터만으로 모든 오연결을 발견할 수 없다 |
| 참조 ID 결함률 | $I_{ID}=|\{j\in J:\text{ID 누락, 미존재, 타입 오류 또는 잘못된 버전·스코프}\}|/|J|$ | 식별자를 사용해야 할 위치 |
| 종합 불일치율 | $I_{any}=|\{u\in U:\text{하나 이상의 용어 결함}\}|/|U|$ | 중복 결함은 한 번만 세며, 종류별 수치도 함께 보존 |
| 정의 슬롯 완전성 | $Cov_F=\sum_{c\in C_v}\sum_{f\in F_c}present(c,f)/\sum_{c\in C_v}|F_c|$ | $C_v$는 검토 개념 집합, $F_c$는 적용되는 필수 사실/필드 집합, $present$는 근거와 값이 있고 검증됐을 때 1 |
| 잘못된 병합률 | $I_{merge}=|\{(a,b)\in B:g(a)\ne g(b)\}|/|B|$ | $B$는 동일 개념이라고 승인한 별칭쌍, $g$는 독립 판정 정답 concept ID |
| 재정의 충돌률 | $I_{conf}=|\{(r,c)\in Q:\text{요구사항과 정의의 제약이 충돌}\}|/|Q|$ | $Q$는 검토 대상 요구사항-개념 쌍. 미판정 쌍은 별도 공개 |

권장어 채택률은 표기 정책을 강제하는 문서에 한정해 $1-I_L$와 관련된 지표를 둘 수 있지만, $I_L$가 다른 결함을 포함하지 않으므로 전체 의미 정확도와 동일하지 않다. 자동 후보 집합만 분모로 쓰면 누락 용어는 계산에서 사라진다. 따라서 gold 검토 표본과 실제 린터 통과율을 반드시 분리한다. 단위와 분모는 위에서 정한 것이며, 산업계 공통 표준식이나 검증된 합격률: not found.

예시(가상): 독립 검토가 확인한 위치 100개 중 90개가 정확하게 연결되어 있으면 $Cov_U=90/100=0.90$. 한 위치에서 미해결 모호성과 ID 누락이 동시에 발생한 경우 두 종류의 결함 수에는 각각 반영하지만 종합 결함 위치에는 한 번만 반영한다. 미판정 위치는 누락하지 않고 별도 표시하며, 0/0은 합격으로 환산하지 않는다.

### 3.3 검토자 일치도

Cohen, Jacob (1960), A Coefficient of Agreement for Nominal Scales, Educational and Psychological Measurement 20(1), 37–46. 두 검토자가 동일한 $N$개 후보를 상호배타적·포괄적 범주 $k=1,\ldots,K_0$에 독립적으로 분류할 때:

$$p_o=\frac{\sum_k n_{kk}}{N},\quad p_e=\sum_k\frac{n_{k\cdot}}{N}\frac{n_{\cdot k}}{N},\quad \kappa=\frac{p_o-p_e}{1-p_e}.$$

$n_{ij}$는 검토자 A가 범주 $i$, B가 범주 $j$를 준 항목 개수, $n_{k\cdot}$와 $n_{\cdot k}$는 행·열 합이다. $p_o$는 관찰 일치율, $p_e$는 주변 분포의 독립 가정하 예상 일치율이다. $p_e=1$이면 산출 불가. 출처: https://doi.org/10.1177/001316446002000104 ; 저자 자신의 설명 https://garfield.library.upenn.edu/classics1986/A1986AXF2600001.pdf

자유 추출에서 서로 발견한 항목의 집합 $A_1,A_2$ 자체를 비교할 때는 다음과 같이 계산한다.

$$F_{\mathrm{agree}}=\frac{2|A_1\cap A_2|}{|A_1|+|A_2|}.$$

이 값은 합의된 후보 목록에 대한 분류 kappa와 다른 척도다. 포함/제외, 동일/별개/불확실, 번역 일치/부분/불일치의 과제를 각각 평가하고, 범주별 분포와 혼동행렬을 같이 제시한다. 서로 다른 프롬프트를 쓴 두 AI의 일치도를 독립된 인간 전문 검토의 일치도로 간주하지 않는다. 근거: Rigouts Terryn et al., 2020, §4.2, https://link.springer.com/article/10.1007/s10579-019-09453-9 ; https://doi.org/10.1177/001316446002000104

### 3.4 유지비용 [제안]

$$H_{\mathrm{cycle}}=H_{\mathrm{extract}}+H_{\mathrm{define}}+H_{\mathrm{review}}+H_{\mathrm{impact}}+H_{\mathrm{migrate}}+H_{\mathrm{retest}}.$$
$$h_{\mathrm{accepted}}=H_{\mathrm{cycle}}/N_{\mathrm{accepted}},\qquad h_{\mathrm{change}}=H_{\mathrm{cycle}}/N_{\mathrm{changes}}.$$

각 $H$는 사람이 소비한 시간을 분 단위 또는 시간 단위로 측정하되 통일한다. $N_{\mathrm{accepted}}$는 신규 승인 개념/별칭 건수, $N_{\mathrm{changes}}$는 처리된 변경 요청 수. 자동 처리시간 및 모델 비용은 인간 시간과 별도 기록한다. 보류와 반려도 노력에 포함한다. 사람의 시간 감소율은 기준 작업시간 $H_b>0$일 때 $(H_b-H_{\mathrm{new}})/H_b$로 계산한다. 자동화의 실제 장기 비용 절감률이나 손익분기점: not found. 유지관리의 필요성 근거: https://www.niso.org/publications/ansiniso-z3919-2005-r2010 ; 검토 노력의 사례: https://link.springer.com/article/10.1007/s10579-019-09453-9

## 4. 실증 연구: 정확도·검토·유지 노력

### 4.1 요구사항 용어 추출

**Arora, Sabetzadeh, Briand, Zimmer (2017), IEEE Transactions on Software Engineering 43(10), 918–945.** DOI: https://doi.org/10.1109/TSE.2016.2635134 ; 저자 원고: https://orbilu.uni.lu/bitstream/10993/28943/1/ASBZ_TSE_Manuscript_revised.pdf

[실증] Fig.12의 막대값(정수 반올림 근사)과 Table 2/실행시간표에 근거한 결과:

| 사례 | 요구문 수 | 정답 용어 수 | REGICE 후보 수 | 정밀도 % | 재현율 % | F1 % | TextRank P/R/F1 % |
|---|---:|---:|---:|---:|---:|---:|---|
| A | 380 | 140 | 604 | 21 | 94 | 35 | 22 / 70 / 34 |
| B | 110 | 51 | 91 | 51 | 92 | 66 | 49 / 49 / 48 |
| C | 138 | 200 | 630 | 29 | 94 | 45 | 31 / 64 / 42 |

원문에는 A/B/C의 미검출 8/4/12건과 TextRank 대비 A/C 재현율 차이 약 23.6/29.5%p가 서술된다. 필터 확대는 추가 오탐 773건을 수반할 것으로 보고되었다. 따라서 단순한 높은 재현율의 지표는 전체 용어집 정확도가 아니다. 특히 Fig.12에서 정밀도가 낮았던 사례에 기존 문서에 정의된 표현을 제외하는 암묵적 기준이 존재했다. 모든 후보를 자동 확정하면 안 된다는 해석을 지지한다.

[한계] 논문 정답은 사례별 전문가가 확인한 목록이다. 관련어 군집의 정답에는 상위 개념·속성·형제 개념 등이 포함된다. 따라서 related-term clustering은 동의어 동일성의 검증 실험이 아니다. 출처: 같은 원고 §§5.4–5.6.

**Dwarakanath, Ramnani, Sengupta (2013), 21st IEEE International Requirements Engineering Conference (RE), 314–319.** Automatic Extraction of Glossary Terms from Natural Language Requirements. https://doi.org/10.1109/RE.2013.6636736 ; 원문 https://www.researchgate.net/profile/Anurag-Dwarakanath/publication/261384614_Automatic_extraction_of_glossary_terms_from_natural_language_requirements/links/558f968b08ae15962d8b130f/Automatic-extraction-of-glossary-terms-from-natural-language-requirements.pdf

[실증] 5개 실제 요구사항 문서, Table 1–2. 명사구와 동사를 모두 선택하는 기준선과 비교했다.

| 평가 과제 | 제안법 | 기준선 또는 세부 P/R |
|---|---:|---:|
| Entity list 평균 F1 | 0.84 | 0.75 |
| Action list 평균 F1 | 0.86 | 0.50 |
| 접속 구조 모호성 해소 | P 1.00 | R 0.03 |
| 형용사 수식 모호성 해소 | P 0.73 | R 0.43 |
| 추상 명사 판별 | P 0.66 | R 0.73 |
| 과정 명사 판별 | P 0.65 | R 0.74 |

일반어의 과잉 검출, 문맥에 따라 달라지는 단어의 의미 문제가 남았다. 용어의 의미 자체는 수동 작성 대상으로 가정했다. [한계] 단위와 정답이 REGICE와 달라 두 논문의 F1을 직접 비교해 도구 우열을 정할 수 없다. 표의 요구사항 총합 표기가 개별 열 합과 일치하지 않아 총 요구사항 수는 인용하지 않았다.

**Gemkow, Conzelmann, Hartig, Vogelsang (2018), 26th IEEE International Requirements Engineering Conference (RE), 412–417.** Automatic Glossary Term Extraction from Large-Scale Requirements Specifications. https://doi.org/10.1109/RE.2018.00052 ; 학회 목록 https://www.re18.org/acceptedPapers.html

[한계] 서지와 후속 논문이 설명하는 관련성·특이성 필터를 확인했으나 이 조사에서 공개 원문 결과표를 열람하지 못했다. 논문 직접 검증 P/R, 검토 시간, 일치도: not found. 후속 연구의 설명: https://doi.org/10.1016/j.infsof.2023.107203

### 4.2 모호성 및 약어의 검출

**Yue Wang, Irene L. Manotas Gutiérrez, Kristina Winbladh, Hui Fang (2013), Natural Language Processing and Information Systems (NLDB).** Automatic Detection of Ambiguous Terminology for Software Requirements. https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf

[실증] 실제 프로젝트 4개 중 PI는 파라미터 조정, PII–PIV는 시험에 사용했다. Table 3/4의 제안 결합 방식 All의 상위 10개 평가:

| 시험 프로젝트 | 동일 표기의 다중 의미 P@10 / R@10 | 다른 표기의 동일 의미 P@10 / R@10 |
|---|---|---|
| PII | 0.60 / 0.26 | 0.20 / 0.66 |
| PIII | 0.20 / 0.18 | 0.30 / 0.42 |
| PIV | 0.40 / 0.57 | 0.30 / 0.50 |

판정에는 5명의 훈련된 평가자가 참여했고 프로젝트/모호성 종류별 최소 3개 판정을 확보, 2명 이상이 표시한 경우를 정답으로 삼았다. 이는 합의 결정 규칙이지 kappa가 아니다. 정량적 검토자 일치도: not found. [한계] 상위 후보 순위의 실용성은 자동 병합의 정확성과 다르며, 상기 정밀도는 전자동 변경에 부족할 수 있다.

**Hussein Hasso, Katharina Großer, Iliass Aymaz, Hanna Geppert, Jan Jürjens (2023), Information and Software Technology 159, 107203.** Enhanced abbreviation–expansion pair detection for glossary term extraction. https://doi.org/10.1016/j.infsof.2023.107203 ; 저자 원고 https://www.uni-koblenz.de/de/informatik/ist/juerjens/team/katharina-grosser/publikationen/eaep-dectection/%40%40display-file/file

[실증] 약어-풀네임 목록을 이용한 합성 실험과 실제 요구문에 약어를 주입한 실험을 구분해야 한다.

| 실험 | 측정 결과 |
|---|---|
| 약어 감지, 목록 기반 전체 방식 | P 0.956, R 0.937, F1 0.947 |
| 소문자 약어 감지 | P 0.919, R 0.836, F1 0.875 |
| 변형 PROMISE, 단순 ILLOD 파일럿 | 약어 발견 29/30, 올바른 풀네임 후보 25/29, 전체 재현율 25/30 |
| 합성 AEP 분류 | ILLOD+ A F1 0.956–0.971 (논문 Table 4의 실험 조건별 값); FastText 의미 분류 F1 0.417–0.642 |

AEP는 abbreviation-expansion pair다. 약어와 풀네임을 찾는 방법은 의미 유사도만으로 충분하지 않음을 보여준다. [한계] 합성 후보 목록과 주입 실험의 성능을 우리 프로젝트의 자연 발생 약어, 한영 혼용, 코드 심볼에 그대로 적용할 수 없다. AEP 그룹에 올바른 확장이 들어 있다는 결과도 후보 중 하나를 선택했다는 뜻은 아니다.

### 4.3 검토자 일치도와 노력: 직접·간접 근거

| 연구 | 실제 확인한 근거 | 확인하지 못한 항목 |
|---|---|---|
| Arora et al. 2017 | 사례별 전문가 인터뷰 1회, 회당 최대 1시간으로 제한; A/B/C 각각 20/27/20개 군집 검토. Fig.21의 정의 작성 도움에 대한 동의(강한 동의+동의) 100%/77.7%/90%. | 여러 독립 검토자의 일치도, 전후 유지비 절감: not found. https://orbilu.uni.lu/bitstream/10993/28943/1/ASBZ_TSE_Manuscript_revised.pdf |
| Wang et al. 2013 | 복수 검토자의 판정과 투표를 사용. 동의어 모호성 판정에 문맥 검토가 더 필요하다는 평가자 의견. | kappa, 인시 절감률: not found. https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf |
| Ayla Rigouts Terryn, Véronique Hoste, Els Lefever (2020), Language Resources and Evaluation 54, 385–418 | 다국어 용어 주석 파일럿에서 평균 type F-score 0.641→0.895, 공통 주석의 레이블 kappa 0.749→0.927. 후속 독립적인 지침 비교는 개선이 더 작았다. | 동일 표본 재검토 효과를 제거한 위 개선 폭, 우리 RE 유지비: not found. https://link.springer.com/article/10.1007/s10579-019-09453-9 |
| 같은 ACTER 연구 | 이상적인 조건에서 약 800토큰에 137개 주석을 붙이는 데 약 10분(재검토 제외). | 운영 용어집의 승인·이관·회귀시험 전체 노력: not found. https://doi.org/10.1007/s10579-019-09453-9 |

ACTER의 수치는 요구사항 특화나 한국어 실험이 아닌 인접 분야 근거다. 파일럿의 동일 자료 재사용 및 사전 논의는 일치도 개선을 과대평가할 수 있다. 다국어 일치도와 RE 실무의 이해관계자 승인 일치도를 혼동하지 않는다.

추가로 Ayla Rigouts Terryn (2026), LREC, Large Language Models Are Good Term Extractors: A Systematic Evaluation의 학회 초록에서 GPT-5/Mistral의 ACTER 용어 추출 F1 0.36–0.72를 확인했다. 학회 원문 PDF 열람은 실패했으므로 세부 조건별 값, 에이전트의 채택 정확도는 not found. https://aclanthology.org/2026.lrec-1.605/

### 4.4 근거 판정

| 주장 | 판정 |
|---|---|
| 용어집에 대한 일관된 정의 및 표기 정책이 필요하다 | 표준/관행. IREB 및 INCOSE 공개 가이드. https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 |
| 후보 추출과 관련어 제시는 검토를 보조할 수 있다 | 제한적 실증. Arora 사례. https://doi.org/10.1109/TSE.2016.2635134 |
| 일반적인 의미 유사도만으로 약어를 검출할 수 있다 | 반대 근거 존재. Hasso et al. https://doi.org/10.1016/j.infsof.2023.107203 |
| 상세 지침을 주면 항상 높은 검토자 일치도를 보장한다 | 입증 안 됨. ACTER의 통제 실험에서 개선은 제한적. https://doi.org/10.1007/s10579-019-09453-9 |
| 용어집을 도입하면 설계-코드 불일치나 결함이 특정 비율 감소한다 | 우리 유형의 소규모 AI 중심 팀을 대상으로 직접 검증한 효과: not found |
| 한영 용어의 자동 병합을 일정 유사도 임계값으로 안전하게 처리할 수 있다 | 보편적으로 검증된 임계값: not found |
| 정기 유지관리 인시/ROI에 대한 장기 추적 자료 | 이 조사에서 해당 운영 모델의 정량 자료: not found |

## 5. 실무 구축 절차

ISO 704:2022의 공개 설명은 대상·개념·정의·지칭의 연결 및 정의 작성 원칙을 다루며, ANSI/NISO Z39.19는 범위, 동형이의어, 관계, 구성, 시험, 유지관리를 다룬다. IREB의 온라인 용어집과 INCOSE 규칙을 요구공학 기준으로 결합한다. 출처: https://www.iso.org/standard/79077.html ; https://www.niso.org/publications/ansiniso-z3919-2005-r2010 ; https://www.anzsi.org/wp-content/uploads/2019/05/z39-19-2005r2010.pdf ; https://cpre.ireb.org/en/downloads-and-resources/glossary

### 5.1 범위와 수집

[제안] 초기에는 기존 승인 용어와 기존 ID를 먼저 동결하고 재판정하지 않는다. 공통 개발관리, 물류 시뮬레이션, 공장 분석, 공통 물리처럼 의미 소유권이 구분되는 개념 스킴을 만든다. 대화와 산출물은 해당 도메인으로 태깅하되 불확실하면 후보 상태로 둔다.

용어 원천 우선순위: (1) 승인된 프로젝트 용어/결정과 정의, (2) 도메인 외부 표준 또는 명세, (3) 시스템의 구조화된 스키마·API·코드의 실제 사용, (4) 요구사항·설계·테스트의 근거 문맥, (5) 사용자 원문 및 에이전트 제안. 충돌할 때 조용히 상위 우선순위로 덮어쓰지 않고 충돌 건으로 남긴다.

후보 생성 단계는 다음과 같이 설계한다.

1. 원문을 불변 보존하고 문서 ID·개정·해시·문장/스팬·화자·도메인·언어를 붙인다.
2. 승인된 별칭과 기존 ID를 찾아 정확한 후보를 붙인다. 형태소 분석과 명사구·동사·복합어 추출, 약어와 괄호 표현, 도메인 사전, 코드 AST/스키마 경로, 정규식 ID 검출을 별도 통로로 실행한다.
3. 한국어 조사/띄어쓰기, 영문 단복수, 대소문자 등을 검색용 형태로 정규화한다. 대소문자 민감한 심볼은 그대로 보존한다. 일반 문장, 코드, 인용, URL, 경로, 값 리터럴을 구분한다.
4. 동일 후보를 중복 제거하고 등장 위치는 모두 보존한다. 빈도와 특이성은 검토 순서만 결정한다. 처음 한 번 등장했더라도 안전·계약·단위·ID에 관련된 개념은 삭제하지 않는다.
5. 문자열 유사도, 문맥 유사도, 약어 규칙은 related candidate edge를 생성할 수 있으나, 동일 concept ID라는 사실을 생성하지 못한다.
6. 후보에 기존 concept ID 조회 결과, 대안, 실제 사용문, 정의의 출처, 충돌 여부를 붙인다.

근거: 요구사항 특화 후보 추출 및 클러스터링 https://doi.org/10.1109/TSE.2016.2635134 ; 약어 분리 처리 https://doi.org/10.1016/j.infsof.2023.107203 ; 문맥별 오류 https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf . 한국어/AST 결합 알고리즘과 후보 점수 자체는 우리 구현 제안이며 성능 수치 not found.

### 5.2 정의 템플릿

[제안] 정의는 동일 개념이 허용하는 범위에 대한 합의다. 사용 예시를 정의의 대체물로 쓰지 않는다. 가능하다면 상위 개념 + 구별 특성으로 정의하고, 대립 개념/비예시를 함께 작성한다.

~~~yaml
concept_id: C-000041
scheme: dev-management
revision: 1
preferred:
  ko: 채택 판정
  en: adoption verdict
definition:
  ko: "개발 변경의 증거를 기준으로 채택 여부를 기록하는 판정."
  en: "A verdict recording whether a development change is adopted against evidence."
scope: "개발관리/최종 평가"
kind: "decision-type"
broader_concept_id: C-000040
distinguishing_characteristics:
  - "대상 변경의 개정본에 연결된다"
  - "판정과 판정 근거가 연결된다"
includes: ["채택 결정", "반려 결정"]
excludes: ["테스트 개별 실행의 성공 여부", "후보 검토자의 의견"]
aliases:
  - text: "adoption verdict"
    lang: en
    role: preferred
  - text: "채택 판정"
    lang: ko
    role: preferred
status: candidate
source_refs: ["<실제 source IRI를 채운다>"]
owner_role: "domain-steward"
proposal_by: "<agent IRI>"
review_by: null
approved_by: null
change_request_id: "<change IRI>"
~~~

위 값은 가상 설계 예시이며 기존 프로젝트가 승인한 용어가 아니다. 필수 슬롯은 개념 ID, 버전, 언어별 권장어, 정의, 범위, 유형, 출처, 상태, 작성자 및 승인 기록이다. 조건부 슬롯은 상위 개념, 단위, 분모, 적용 조건, 예시/비예시, 별칭, 연관관계, 교체 관계 등으로 유형별 의무 여부를 지정한다. null, unknown, not-applicable은 구별하고 사유가 없는 빈 값은 합격시키지 않는다.

정의에 행위 요구, 특정 구현 또는 현재 코드의 버그를 몰래 넣지 않는다. 예컨대 "합격은 테스트가 PASS인 것"처럼 채택의 정의를 임의로 바꾸지 않는다. 변경이 요구사항인지 개념 설명인지 판정한다. 정의 출처 및 방법의 토대: https://www.iso.org/standard/79077.html ; https://www.nordterm.net/filer/publikationer/guider/Guide_to_Terminology.pdf ; https://www.w3.org/TR/skos-reference/#documentation

### 5.3 이해관계자 확인과 동의어 판정

[제안] 후보 표기와 기존 개념을 비교할 때 다음 질문에 답한다.

- 각각 가리키는 대상의 범위와 배제 대상이 같은가?
- 전제조건·상태 전이·단위·시점·책임 주체가 같은가?
- 서로 바꿔 쓴 문장이 같은 요구와 같은 테스트 판정을 낳는가?
- 과거에는 같았지만 지금 의미가 갈라졌거나 그 역은 아닌가?
- 번역 또는 약어가 도메인마다 다른 대상을 가리키지 않는가?
- 두 개념에 서로 다른 정의가 필요한 반례가 하나라도 있는가?

반례가 존재하면 병합 금지. 정보가 부족하면 pending. 승인 분류는 신규 개념, 기존 개념의 허용 별칭, 금지/비권장 별칭, 모호한 표현, 외부 개념 매핑, 단순 오기, 비통제 일반어, 결정 보류 중 하나로 기록한다. 에이전트는 제안·증거 수집·검사만 수행하고, 별개의 검토자와 인간 채택자가 차이를 확인한다. 두 사람의 검토가 불가능하더라도 독립된 검토 에이전트의 의견을 인간 전문 검토와 동등하다고 표기하지 않는다.

근거: NISO 동의어·동형이의어 정책 https://www.anzsi.org/wp-content/uploads/2019/05/z39-19-2005r2010.pdf ; Wang et al. 문맥 검토 https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf ; SKOS 관계 https://www.w3.org/TR/skos-reference/ ; 승인 추적 모델 https://www.w3.org/TR/prov-o/

### 5.4 한영 용어 및 식별자 운영

[제안] 언어마다 권장어를 하나씩 두되 의미가 완전히 일치하는 번역만 같은 concept ID에 붙인다. 완전 대응이 없으면 별개의 개념과 번역 관계/차이 설명을 둔다. 예를 들어 영어 release가 소프트웨어 배포인지 주문 방출인지 문맥을 명시한다. 한국어 발화의 조사와 구어 표현은 원문에서 유지하되 의미 참조는 구조화한다.

IREB는 번역에서 생기는 해석의 여지를 줄이기 위해 정의를 영어로 제공한다는 방침을 설명한다. 우리 팀은 이것을 그대로 강제하지 않고, 한영 정의의 권위 원문과 번역 검토 기록을 갖는 것으로 수정한다. 출처: https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.w3.org/TR/skos-primer/ ; https://link.springer.com/article/10.1007/s10579-019-09453-9

식별자는 전역 자원 IRI와 사람이 읽는 짧은 ID를 분리한다. REQ, DEC, DESIGN, CHECK, TEST, CONCEPT, ALIAS의 타입/네임스페이스 등록부를 둔다. 기존 코드/API의 이름은 별도 SymbolBinding으로 관리하고 새 권장어와 일치하도록 이름 변경을 강제하지 않는다. 외부 계약 이름은 호환성 정책을 따른다. Unicode NFC 등 검색용 정규화와 원본 ID의 비교 규칙은 별도 버전으로 고정한다. 구체적 ID 형식의 산업 최적값: not found. 근거: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/skos-primer/

## 6. 실패 사례와 반대 증거를 우리 시스템에 대입

아래는 연구가 지적하는 문제와 가상 프로젝트 예시를 결합한 위험 분석이지, 실제 저장소에서 발견한 결함 목록은 아니다.

| 위험 | 예시 | 금지/대응 | 근거 |
|---|---|---|---|
| 잘못된 동의어 병합 | 검증(verification)과 타당성 확인(validation)을 모두 "검사"로 병합 | 의미 및 판정 조건을 구분하고 개념 ID 유지 | https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 동일 표기 다의성 | 개발 현황판과 물류 시뮬레이션 판 | 두 개념/두 범위. 미해결 사용은 경고/차단 | https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf |
| 연관어의 병합 | 설계 조각과 그것을 참조하는 요구사항 | related 관계만 부여; 군집을 synonym으로 변환 금지 | https://doi.org/10.1109/TSE.2016.2635134 ; https://www.w3.org/TR/skos-reference/ |
| 약어 충돌 | ID, AMS, KPI 등 도메인별 확장 혼재 | 대문자/이니셜 규칙과 문맥 판정을 분리 | https://doi.org/10.1016/j.infsof.2023.107203 |
| 번역 모호성 | requirement/need, validation/verification | 번역 정의와 적용 범위를 별도로 검토. 부분 일치는 exactMatch 금지 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.w3.org/TR/skos-reference/#mapping |
| 의미 변화 | 동일 이름의 KPI에서 분모가 바뀜 | 개념/정의의 의미 변경, 새 의미 ID 및 기존 기준 보존 | https://www.w3.org/TR/prov-o/ ; https://www.niso.org/publications/ansiniso-z3919-2005-r2010 |
| 정의와 요구 충돌 | 용어집은 채택 판정에 검토 근거가 필요하다는데 요구사항은 미검토 상태에서 채택하도록 서술 | 충돌 노드 기록, 변경 계약 승인 전 채택 금지 | https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 문자열 중복에 의한 ID 오연결 | 동일한 함수명이나 작업 번호가 다른 패키지/버전에 존재 | 네임스페이스, 타입, 개정본, 그래프 경로 검증 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/shacl/ |
| 의미의 전이적 확산 | A≈B, B≈C라는 유사도 결과를 A=C로 확정 | close/related를 동일성으로 추론하지 않음. exactMatch도 검토된 외부 대응만 | https://www.w3.org/TR/skos-reference/#mapping |
| 커버리지 착시 | 린터가 찾은 단어만 분모에 넣어 100% | 독립 표본에서 누락 확인; 미판정 분리 | https://doi.org/10.1109/TSE.2016.2635134 |
| 유지관리의 역효과 | 사소한 표기 수정도 전부 최종 인간 승인 대기 | 위험 기반 배치 검토. 단순 오기와 의미 변경을 분리 | https://www.niso.org/publications/ansiniso-z3919-2005-r2010 ; https://doi.org/10.1007/s10579-019-09453-9 |

[표준] SKOS S42–46: exactMatch는 closeMatch의 하위 속성이며 대칭·추이적이다. closeMatch는 대칭이지만 추이성은 지정되어 있지 않다. exactMatch는 broadMatch와 relatedMatch에 배타적이다. 이 관계들은 개념 스킴 사이 매핑에 쓰인다. OWL sameAs는 단순 검색 유사도를 표현하는 용도로 적절하지 않다. 출처: https://www.w3.org/TR/skos-reference/#mapping ; https://www.w3.org/TR/owl2-syntax/

[한계] 같은 문자열을 사용해도 요구사항의 숫자 제약, 행동 순서, 의미 문맥이 틀릴 수 있다. 용어집은 모호성 감소의 한 수단이지 요구사항의 모든 의미 충돌에 대한 자동 판정기가 아니다. INCOSE R27/R34/R35와 같은 조건·검증가능성 규칙 및 별도 행동 모델/테스트가 필요하다. 출처: https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2

## 7. 온톨로지 구현 제안

### 7.1 모델 및 named graph

[표준] W3C RDF 1.1 Concepts and Abstract Syntax (2014)는 그래프와 이름 있는 그래프의 데이터셋을 정의한다. SKOS는 개념·레이블·정의·관계를, SHACL은 RDF 그래프의 구조 제약 검사, PROV-O는 출처 및 활동/주체 관계를 제공한다. 출처: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/

[제안] 다음 이름은 실제 저장소에 있는 이름이 아닌 예시다.

| 그래프 | 포함하는 것 | 권한/판정 |
|---|---|---|
| schema/tbox | Concept, ConceptRevision, TermAlias, TermUse, GlossaryRelease, GlossaryChange, RequirementRevision 등 | 승인된 스키마 |
| schema/rbox | usesConceptRevision, aliasOf, resolvesTo, derivedFrom, defines, denotesClass, referencesArtifact 등 | 관계의 정의 |
| glossary/release/v1 | 승인된 개념 버전/별칭/스코프·SKOS 투영 | 릴리스 불변 |
| glossary/candidates | 미등록 표현, 유사 후보, 제안 변경, 근거 스팬 | 자동 추가 가능, 운영 조회에는 미승인으로 표시 |
| requirements/revisions | 발화, 요구사항 개정본, TermUse, 정규화된 표현 | 원문 보존 및 채택 이력 |
| development/trace | 결정→설계→코드 심볼/커밋→테스트→판정 | 동기화 작업 후 검증 |
| glossary/audit | 검토·승인·이관·반려·예외 기록 | 작성자와 승인자 구분 |
| validation/reports | SHACL 결과, 린터 결과, 검토 통계 | append-only 권고 |

named graph는 그 자체가 권한 통제나 이력 불변성을 보장하지 않는다. 저장소 권한과 릴리스 생성 절차로 이를 구현한다. RDF 데이터셋에서 어느 그래프를 검사 대상으로 선택할지는 명시적으로 결정해야 한다. 출처: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/shacl/

### 7.2 레코드의 최소 스키마

| 타입 | 필수 필드/관계 | 제약 |
|---|---|---|
| Concept | conceptId, scheme | 전역 유일 ID; 재사용 금지 |
| ConceptRevision | revisionId, ofConcept, definition, status, scheme, validFrom, sourceRef, owner | 정의·범위의 불변 개정, 하나의 릴리스에서 동일 개념의 활성 개정본 최대 하나 |
| TermAlias | aliasId, ofRevision, literalForm, language, scope, aliasRole, usagePolicy, status, sourceRef | 별칭당 개정본 하나, 역할·유효성·스코프 명시 |
| GlossaryRelease | releaseId, immutable digest, included revisions, approved decision | 승인된 특정 조합의 재현 가능 스냅샷 |
| RequirementRevision | reqId, revisionId, body, textHash, inRelease, domain, termUses, sourceUtterance | 원문과 정규 표현을 분리; 개정본 ID 고정 |
| TermUse | useId, inRequirementRevision, span, surface, language, resolvedConceptRevision, matchedAlias, resolutionStatus | 문자열이 아니라 해당 의미 개정본에 직접 참조 |
| SymbolBinding | bindingId, repo, revision/commit, symbolPath, symbolType, denotesConcept or artifactId | 코드 심볼과 자연어 용어를 구별 |
| GlossaryChange | changeId, kind, previous/new revision, proposedBy, reviewedBy, adoptedBy, evidence, impact, status | 작성자 자기 승인 금지, 의미 변경 영향 분석 필수 |
| Exception | exceptionId, ruleId, scope, justification, expiry, approvedBy | 무기한 전역 예외 금지 |

별칭 역할과 사용 허용 상태를 분리한다. 예: preferred/admitted/hidden/abbreviation/legacy는 역할이고 active/deprecated/rejected/candidate는 상태다. SKOS 투영에서는 승인된 대표 표현을 prefLabel, 허용 대체 표현을 altLabel, 숨은 검색 표현을 hiddenLabel로 제공한다. 상세 별칭 노드 모델은 SKOS-XL 또는 자체 확장으로 구현할 수 있다. 아래 ex 스키마는 자체 확장안이다. 근거: https://www.w3.org/TR/skos-reference/#xl ; https://www.w3.org/TR/skos-primer/ ; https://www.w3.org/TR/prov-o/

### 7.3 TriG 예제

다음은 테스트 가능한 방향을 보여주는 예시이며 기존 네임스페이스와 병합하거나 실제 저장소에서 실행하지 않았다. 개념 IRI는 안정적으로 유지하고 개정본 IRI를 별도로 고정한다. SKOS 레이블은 릴리스마다 생성한 투영으로 취급하여 서로 다른 버전의 레이블을 무조건 합집합으로 검사하지 않는다.

~~~trig
@prefix ex: <https://example.invalid/vcca/schema/> .
@prefix c: <https://example.invalid/vcca/concept/> .
@prefix rev: <https://example.invalid/vcca/concept-revision/> .
@prefix a: <https://example.invalid/vcca/alias/> .
@prefix r: <https://example.invalid/vcca/requirement-revision/> .
@prefix u: <https://example.invalid/vcca/use/> .
@prefix g: <https://example.invalid/vcca/graph/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

g:glossary-v1 {
  ex:devScheme a skos:ConceptScheme .
  ex:simScheme a skos:ConceptScheme .
  ex:release1 a ex:GlossaryRelease ;
      ex:includesRevision rev:C000041v1, rev:C000042v1, rev:C000043v1 .

  c:C000041 a skos:Concept ;
      ex:conceptId "C-000041" ;
      skos:inScheme ex:devScheme ;
      skos:prefLabel "채택 판정"@ko, "adoption verdict"@en ;
      skos:altLabel "채택결정"@ko ;
      skos:definition "개발 변경의 채택 여부를 기록하는 판정."@ko .

  rev:C000041v1 a ex:ConceptRevision ;
      ex:ofConcept c:C000041 ; ex:revisionNumber 1 ;
      ex:status ex:Approved ; ex:scope ex:Development ;
      ex:definition "개발 변경의 채택 여부를 기록하는 판정."@ko ;
      ex:sourceRef ex:decisionExample .

  a:A0001 a ex:TermAlias ;
      ex:ofRevision rev:C000041v1 ;
      ex:literalForm "채택 판정"@ko ;
      ex:aliasRole ex:Preferred ; ex:scope ex:Development ;
      ex:status ex:Approved ; ex:sourceRef ex:decisionExample .

  a:A0002 a ex:TermAlias ;
      ex:ofRevision rev:C000041v1 ;
      ex:literalForm "채택결정"@ko ;
      ex:aliasRole ex:Admitted ; ex:scope ex:Development ;
      ex:status ex:Approved ; ex:sourceRef ex:decisionExample .

  c:C000042 a skos:Concept ;
      ex:conceptId "C-000042" ;
      skos:inScheme ex:devScheme ;
      skos:prefLabel "현황판"@ko ;
      skos:altLabel "판"@ko .

  c:C000043 a skos:Concept ;
      ex:conceptId "C-000043" ;
      skos:inScheme ex:simScheme ;
      skos:prefLabel "시뮬레이션 판"@ko ;
      skos:altLabel "판"@ko .

  rev:C000042v1 a ex:ConceptRevision ;
      ex:ofConcept c:C000042 ; ex:revisionNumber 1 ;
      ex:status ex:Approved ; ex:scope ex:Development ;
      ex:definition "개발 상태를 모아 표시하는 화면."@ko ;
      ex:sourceRef ex:decisionExample .

  rev:C000043v1 a ex:ConceptRevision ;
      ex:ofConcept c:C000043 ; ex:revisionNumber 1 ;
      ex:status ex:Approved ; ex:scope ex:Simulation ;
      ex:definition "물류 시뮬레이션의 시나리오 단위."@ko ;
      ex:sourceRef ex:decisionExample .

  a:A0003 a ex:TermAlias ;
      ex:ofRevision rev:C000042v1 ;
      ex:literalForm "판"@ko ; ex:scope ex:Development ;
      ex:aliasRole ex:Admitted ; ex:status ex:Approved ;
      ex:sourceRef ex:decisionExample .

  a:A0004 a ex:TermAlias ;
      ex:ofRevision rev:C000043v1 ;
      ex:literalForm "판"@ko ; ex:scope ex:Simulation ;
      ex:aliasRole ex:Admitted ; ex:status ex:Approved ;
      ex:sourceRef ex:decisionExample .
}

g:requirements {
  r:R0123v1 a ex:RequirementRevision ;
      ex:glossaryRelease ex:release1 ;
      ex:scope ex:Development ;
      ex:body "채택 판정을 기록해야 한다."@ko ;
      ex:hasTermUse u:U0123a ;
      prov:wasDerivedFrom ex:utteranceExample .

  u:U0123a a ex:TermUse ;
      ex:inRequirement r:R0123v1 ;
      ex:surface "채택 판정"@ko ;
      ex:offsetStart 0 ; ex:offsetEnd 5 ;
      ex:resolvedConceptRevision rev:C000041v1 ;
      ex:matchedAlias a:A0001 ;
      ex:resolutionStatus ex:Resolved .
}
~~~

스팬은 Unicode 코드포인트 기준 시작 포함/끝 제외로 제안했다. 실제 구현은 원문 해시와 오프셋 계약을 검증하고 UTF-16 등의 다른 표현에서 변환해야 한다. 예제는 핵심 관계만 보이고 모든 레코드의 승인·필수 언어 레이블·별칭 투영을 완전히 작성한 릴리스는 아니다. 실제 릴리스 검증 시 누락된 레코드는 실패한다.

### 7.4 경로 기반 요구사항 참조

개념 참조의 기계적 경로를 다음처럼 정의한다.

~~~
UtteranceRevision
  <- derivedFrom - RequirementRevision
  - hasTermUse -> TermUse
  - resolvedConceptRevision -> ConceptRevision
  - ofConcept -> Concept
  - inScheme -> ConceptScheme

RequirementRevision
  - addressedBy -> DecisionRevision
  - realizedBy -> DesignPieceRevision
  - implementedBy -> CodeChangeRevision
  - verifiedBy -> TestResultRevision
  - judgedBy -> AdoptionVerdictRevision
~~~

첫 경로는 어휘 연결이고 두 번째 경로는 개발 추적 연결이다. 둘은 별도 간선으로 기록하며 같은 레이블을 사용한다는 이유로 요구사항-설계-코드를 연결하지 않는다. 질의는 요구사항의 개정본과 릴리스 그래프를 선택한 뒤 경로를 따라간다. 근거: IREB traceability/requirements management https://cpre.ireb.org/en/downloads-and-resources/glossary ; RDF https://www.w3.org/TR/rdf11-concepts/ ; provenance https://www.w3.org/TR/prov-o/

예시 SPARQL: 채택 전 참조 개정본이 선택한 릴리스에 없거나 승인 상태가 아닌 경우 탐지. ex:glossary-v1은 예시 데이터셋의 고정 그래프이며 실제 다중 릴리스 환경에서는 릴리스 매니페스트에 해당 그래프 IRI를 저장하고 선택한다.

~~~sparql
PREFIX ex: <https://example.invalid/vcca/schema/>
PREFIX g:  <https://example.invalid/vcca/graph/>

SELECT ?req ?use ?rev WHERE {
  GRAPH g:requirements {
    ?req a ex:RequirementRevision ;
         ex:glossaryRelease ?release ;
         ex:hasTermUse ?use .
    OPTIONAL { ?use ex:resolvedConceptRevision ?rev }
  }
  FILTER (!BOUND(?rev) || NOT EXISTS {
    GRAPH g:glossary-v1 {
      ?release ex:includesRevision ?rev .
      ?rev a ex:ConceptRevision ; ex:status ex:Approved .
    }
  })
}
~~~

SPARQL 표준: W3C SPARQL 1.1 Query Language, https://www.w3.org/TR/sparql11-query/ . 위 질의는 필수 필드/정답 의미/스팬 완전성을 전부 검증하지 않으며 구조 제약과 별도 검사로 보완한다.

### 7.5 SHACL 및 린터

[표준] SHACL Core의 cardinality, datatype, class, nodeKind, uniqueLang 등을 이용할 수 있다. 전역 유일성·승인 관계·문맥 충돌처럼 여러 노드가 필요한 제약은 SHACL-SPARQL 또는 애플리케이션 질의로 구현한다. 출처: https://www.w3.org/TR/shacl/

~~~turtle
@prefix ex: <https://example.invalid/vcca/schema/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

ex:ConceptShape a sh:NodeShape ;
    sh:targetClass skos:Concept ;
    sh:property [
      sh:path ex:conceptId ;
      sh:minCount 1 ; sh:maxCount 1
    ] ;
    sh:property [
      sh:path skos:prefLabel ;
      sh:minCount 1 ; sh:uniqueLang true
    ] ;
    sh:sparql [
      sh:message "Preferred, alternative and hidden labels must not overlap." ;
      sh:select """
        PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
        SELECT $this WHERE {
          { $this skos:prefLabel ?label ; skos:altLabel ?label }
          UNION
          { $this skos:prefLabel ?label ; skos:hiddenLabel ?label }
          UNION
          { $this skos:altLabel ?label ; skos:hiddenLabel ?label }
        }
      """
    ] .

ex:TermUseShape a sh:NodeShape ;
    sh:targetClass ex:TermUse ;
    sh:property [
      sh:path ex:inRequirement ;
      sh:minCount 1 ; sh:maxCount 1 ;
      sh:class ex:RequirementRevision
    ] ;
    sh:property [
      sh:path ex:resolvedConceptRevision ;
      sh:minCount 1 ; sh:maxCount 1 ;
      sh:class ex:ConceptRevision ; sh:nodeKind sh:IRI
    ] ;
    sh:property [
      sh:path ex:matchedAlias ;
      sh:minCount 1 ; sh:maxCount 1 ;
      sh:class ex:TermAlias
    ] .
~~~

위 SHACL은 승인용 그래프 뷰에 적용할 최소 예시다. 초안/후보 그래프는 다른 shape를 사용하여 unresolved 상태를 합법적으로 보존한다. uniqueLang은 언어 태그가 없는 레이블을 모두 금지하지 않으므로 별도 languageIn/언어 태그 필수 규칙이 필요하다. 릴리스별 projection, 스키마 타입, 요구사항 그래프를 결합한 명시적 검증 뷰를 사용하며 구 릴리스의 레이블과 무조건 합치지 않는다. 작성 예시는 실행 검증하지 않았고 실제 데이터셋에서 테스트해야 한다.

| 린터 ID | 검사 조건 | 등급/자동 수정 정책 |
|---|---|---|
| G001 | 전역 ID 중복, 등록되지 않은 타입/네임스페이스, ID 재사용 | ERROR. 자동 ID 생성/재할당 금지 |
| G002 | concept ID 또는 revision 없음, 릴리스에 미포함, 대상 타입 불일치 | ERROR |
| G003 | 지원 언어별 권장어 정확히 하나, 레이블 역할 배타, 유효 언어 태그 | ERROR |
| G004 | 적용 범위에서 둘 이상 의미가 후보이고 명시 해소 없음 | ERROR(채택 후보), WARN(발화/초안) |
| G005 | 단일 개념의 비권장 별칭이 통제 산출물에서 사용됨 | 정책별 WARN 또는 ERROR; 원문/인용 보존 |
| G006 | alias의 대상 개정본, TermUse의 대상 개정본, 릴리스가 불일치 | ERROR |
| G007 | 정의/범위/근거/승인 정보가 비어 있음 | ERROR; 초안은 missing fact 슬롯 생성 |
| G008 | 정의와 요구사항의 명시된 단위·상태·유형·수치 제약이 충돌 | 구조적으로 확실한 충돌 ERROR; 자연어 추론은 REVIEW_REQUIRED |
| G009 | 기존 의미의 정의를 덮어씀 또는 변경 사유/영향 기록 없음 | ERROR |
| G010 | proposedBy와 승인 주체 동일, 승인되지 않은 변경, 승인 대상 해시 불일치 | ERROR |
| G011 | 원문 버전/해시/스팬 불일치; 참조 대상이 텍스트에서 실제로 존재하지 않음 | ERROR |
| G012 | 신규 도메인 후보가 등록부에 없음 | REVIEW_REQUIRED; 미확정 상태로 유지 |
| G013 | 미해결 참조/정의 변경 이후 테스트 검토·재판정 없음 | ERROR(영향받는 채택 판정) |
| G014 | 외부 스킴 closeMatch/relatedMatch를 동일 ID로 변환 | ERROR |
| G015 | 정규화로 코드 식별자 대소문자 또는 원래 값이 바뀜 | ERROR; 원본 보존 |

정책의 ERROR는 해당 채택을 막는다는 뜻이며 WARN은 기록과 검토 대상으로 남긴다는 뜻이다. REVIEW_REQUIRED는 자동 판단이 충분치 않아 최종 승인 전 판정이 필요한 경우다. 단순 표기 수정도 의미와 문맥이 독립적으로 확정된 경우에만 자동 제안한다. 자동 수정 후 원문과 정규 표현, 테스트 및 승인 대상 해시를 보존한다. 근거: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/prov-o/ ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 . 위 린터 번호와 등급은 우리 정책 제안이다.

## 8. 버전 관리와 변경 절차

[제안] 개념 ID는 뜻을 가리키고 개정본 ID는 당시 정의를 가리킨다. 릴리스는 당시 승인된 개정본과 별칭 조합을 가리킨다. 용어집은 한 개의 논리적 승인 등록부를 유지하되 도메인별 스킴 및 버전별 named graph를 허용한다.

| 변경 종류 | ID 정책 | 영향 처리 |
|---|---|---|
| 표기 오기 정정 | 기존 concept ID, 신규 개정본 | 검색/문서 투영 갱신, 의미 동일 검토 |
| 권장어 교체 | 기존 concept ID, 신규 개정본 | 구 권장어의 admitted/deprecated 상태와 유효 범위 기록 |
| 동의어 신규/폐기 | 기존 개념 ID, 별칭 개정 | 기존 문서 해석은 구 릴리스에서 유지 |
| 정의 명료화 | 의미가 동일함을 반례 검사 후 같은 ID의 새 개정 | 재검토 범위 지정 |
| 실제 의미 변경 | 새 개념 ID | 기존 의미를 유지하고 요구·테스트 이관을 명시적으로 승인 |
| 개념 분할 | 원래 ID 보존/폐기, 새 ID 복수 | one-to-many 분할은 각 사용 위치를 재해소 |
| 중복 개념 병합 | 양쪽 ID 유지, 승인된 대표/교체 관계 | 의미 동일성과 과거 참조 이관을 따로 검사 |
| 코드/API 이름 변경 | 개념 ID 유지; 코드 바인딩 개정 | 호환성과 테스트, 외부 계약 검증 |

출처(변경·이력 원리): https://www.niso.org/publications/ansiniso-z3919-2005-r2010 ; https://www.w3.org/TR/skos-primer/ ; https://www.w3.org/TR/prov-o/ . 위 세부 ID 정책은 표준의 필수 요구가 아니라 우리 제안이다.

워크플로: proposed → evidence-complete → independently-reviewed → approved/rejected/deferred → published → impact-checked. 단, 채택에 영향을 주는 변경은 영향 검토/이관/재검증 계획을 approved 이전에 확보하고, 공개 전에 해당 릴리스의 검증 결과를 확인한다.

1. 제안 생성: 기존·신규 값, 의미 차이, 사례/반례, 변경 이유, 작성자 ID 기록.
2. 영향 분석: concept ID 및 conceptRevision의 역방향 참조를 통해 영향받는 요구사항, 설계 조각, 코드 바인딩, 체크리스트, 테스트 및 채택 판정을 목록화한다. 이름 검색은 누락 탐지 보조로만 활용한다.
3. 검토: 작성자가 아닌 주체가 정의, 대안, 반례, 이관 계획을 검토한다. 동일 주체의 다른 역할 이름만으로 승인 독립성을 만족시키지 않는다.
4. 인간의 최종 판정: 변경 전후 차이, 미해결 사례, 영향받는 ID, 회귀 시험, 해시를 근거 카드로 표시한다. 승인은 해당 스냅샷 해시에 결합한다.
5. 발행: 불변 릴리스·개정본 및 변경 이력, 대체 링크, 롤백 대상 릴리스를 기록한다. 새 커밋이나 내용 변경으로 승인 해시가 달라지면 이전 승인을 사용하지 않는다.
6. 동기화: 작업 종료 후 변경된 산출물의 graph edge와 필수 검사 결과를 등록한다. 동기화 실패는 성공으로 간주하지 않는다.
7. 재판정: 기존 채택 판정을 지우지 말고 새 릴리스에서 재검토 필요 상태를 부여한다. 과거 판정의 기준은 과거 릴리스와 함께 유지한다.

PROV-O의 Entity/Activity/Agent, wasDerivedFrom, wasGeneratedBy, wasAssociatedWith 등을 출처 표현에 재사용할 수 있다. 자기 승인 금지와 감사 정책 자체는 프로젝트 제안이다. 출처: https://www.w3.org/TR/prov-o/ ; https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.w3.org/TR/shacl/

## 9. 약한 에이전트도 수행할 수 있는 운영 계약

[제안] 에이전트에게 개방형 "용어집을 알아서 완성하라"가 아니라 고정된 입력·출력 계약을 제공한다.

~~~yaml
input:
  artifact_revision_id: "<ID>"
  glossary_release_id: "<ID>"
  domain_scope: "<ID>"
  raw_text: "<원문>"
output:
  matched_uses:
    - surface: "<원문 스팬>"
      start: 0
      end: 0
      concept_revision_id: "<확정 후보 ID 또는 null>"
      candidate_ids: []
      alias_id: "<ID 또는 null>"
      evidence_refs: []
      status: "resolved|unknown|ambiguous"
  missing_facts:
    - field: "<필드>"
      reason: "<찾지 못한 근거 또는 충돌>"
  proposals: []
  lint_issues: []
~~~

실제 값이 0, null, 빈 목록인 상태는 예시 플레이스홀더로서 실행 결과로 제출하지 않는다. resolver는 검색만 수행하는 기능, propose는 후보 그래프 쓰기, review는 검증, publish는 승인된 변경의 발행으로 분리한다. 약한 에이전트는 불확실성을 unknown/ambiguous로 정확하게 기록하는 것이 임의의 ID를 채우는 것보다 낫다. 완전성은 알려진 필수 사실과 검증된 근거 슬롯의 충족 여부로 판정하며 글자 수는 평가하지 않는다.

### 9.1 INCOSE 규칙의 우리 단계 배치

| 공개 요약 규칙 | 의미 번역 | 적용 위치 |
|---|---|---|
| R4 Defined Terms | 요구·필요에 사용된 용어를 관련 용어집/데이터 사전에 정의 | 요구 정제 및 채택 전 G002/G007 |
| R6 Common Units of Measure | 수치에 적절하고 일관된 단위를 명시 | 지표 개념 및 요구의 단위 제약 |
| R36 Consistent Terms and Units | 수명주기의 요구·모델·산출물이 프로젝트 온톨로지의 용어·단위와 일관 | 설계/코드 바인딩/테스트 검토 |
| R37 Acronyms | 약어를 쓰면 수명주기 산출물에서 일관되게 사용 | AEP 검출 및 alias 승인 |
| R38 Abbreviations | 요구 및 모델 등의 산출물에서는 축약 표현 사용을 피함 | 통제 문서 렌더링, 원문은 보존 |
| R39 Style Guide | 프로젝트 전반의 작성 지침 사용 | 버전화된 린터·작성 지침 |

출처: INCOSE Requirements Working Group, 2023, GtWR v4 Summary Sheet, p.3, https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 . 규칙 명칭은 원문이고 설명은 한국어 의미 번역이다. 약어를 금지하는 정책을 원문 채팅·기존 API까지 무차별 적용하는 것은 우리에게 맞지 않으므로 채택 산출물에 한정한다.

## 10. 검증 계획, 도입 순서, 보류 사항

### 10.1 시험 설계 [제안]

기존 승인 용어집과 요구/설계/코드 표본을 동결한다. 의미 유형별로 정상 사례, 드문 용어, 동음이의어, 준동의어, 한영 번역, 약어 충돌, 구 의미와 새 의미, 도메인 혼합, 잘못된 ID, 유효한 legacy 이름, 정의-요구 충돌을 사전에 선정한다. 후보 추출에 사용하지 않은 독립 표본에 평가하고, 가능한 경우 서로의 판단을 모르는 검토자가 기준을 기록한다. 정답이 불확실한 경우 다수 의견을 정답으로 덮어쓰지 말고 보류하여 합의 이후 별도 평가한다.

| 비교 팔 | 구성 | 측정 |
|---|---|---|
| A 기준 | 기존 문서/용어 사전과 수동 작업 | 기존 결함률·사람 시간 |
| B | 승인 ID+정확 매칭+스코프 | 누락과 참조 오류 |
| C | B+NLP/약어 후보+LLM 후보 | 후보 P/R/F1, 검토 시간 |
| D | C+버전/SHACL/영향 분석 및 별도 승인 | 채택 후 오연결, 의미 변경 누락, 회귀 검사 |

동일 문서·개정과 기준을 사용하고 검토 순서에 의한 학습 효과를 통제한다. 후보 추출과 승인 오류를 각각 기록한다. 자동 검출만을 정답으로 삼지 않는다. 통계 단위는 문서, 요구사항, 등장 위치를 별도로 보고하며 표본 수와 결측을 명시한다. 연구 설계의 토대: https://doi.org/10.1109/TSE.2016.2635134 ; https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf ; https://doi.org/10.1007/s10579-019-09453-9

### 10.2 필수 회귀 시험 [제안]

| 시험 | 입력 | 기대 결과 |
|---|---|---|
| T01 | 한 개념의 승인된 두 별칭 | 동일 concept ID, 표기 정책만 별도 검사 |
| T02 | 같은 표기의 다른 두 도메인 | 범위 없이 자동 병합 실패; 각각 적절한 범위에서 해소 |
| T03 | closeMatch 체인 | 자동 동일성 추론 없음 |
| T04 | 새 의미를 옛 개념 ID에 덮어쓰기 | 변경 차단 |
| T05 | 과거 요구사항 개정본 열기 | 과거 정의/별칭 재현 |
| T06 | 존재하는 ID지만 잘못된 개념에 연결 | 독립 의미 검토에서 탐지; 단순 구조 검증 통과 가능성 명시 |
| T07 | 동일 이름의 다른 코드 심볼 | repo/commit/경로에 의해 구분 |
| T08 | 승인자와 작성자 동일 | 발행 실패 |
| T09 | 요구가 승인된 정의와 수치/단위 충돌 | 충돌 노드 생성 및 채택 차단 |
| T10 | 필수 근거 누락 및 모호한 발화 | 미확정 상태 유지, 임의 보완 금지 |
| T11 | 새로운 버전의 다른 의미가 사용 중인 테스트에 영향 | 역방향 참조 목록과 재검증 계약 생성 |
| T12 | 미등록 희귀 용어가 자동 추출에서 탈락 | 독립 검토로 FN에 계상 |
| T13 | 원문 한글 스팬과 코드 단위의 오프셋 불일치 | G011 오류 |
| T14 | 개정 후 기존 승인 해시를 제출 | G010 오류 |
| T15 | 비권장 구 이름을 역사 인용에서 사용 | 보존, 신규 통제 문서에서는 정책에 따라 경고/차단 |

합격 기준은 프로젝트 결정으로 설정해야 한다. 초기 제안은 채택할 스냅샷에 미해결 ERROR가 0건이고, 해당하는 필수 참조 및 필수 사실의 구조적 누락이 0건인 조건이다. 이는 관측한 범위 안의 규칙 준수 판정이지 모든 의미가 실제로 맞다는 보증이 아니다. 목표 재현율·정밀도·kappa·인시 절감률의 외부 표준 임계값: not found.

### 10.3 적용 순서

첫 단계는 승인 용어집/ID 스키마와 기존 표현의 인벤토리, 릴리스 기준, 스코프를 확정하는 것이다. 다음은 요구사항 개정본의 TermUse 참조와 구조 린터, 개발 추적 경로의 영향 분석이다. 그 후 후보 추출·약어 감지와 독립 검토용 근거 카드, 마지막으로 버전별 자동 투영·회귀 시험을 추가한다. 의미 병합 자동화는 검증된 국소 규칙 이외에는 도입하지 않는 것을 권장한다.

추가 조사 필요: 한국어 요구사항의 용어-의미 연결 실험, 한영·코드 혼합 문서의 검토자 간 일치도, 소규모 AI 중심 팀의 장기 유지 비용, 의미 변경이 실제 결함과 설계-코드 불일치에 미치는 인과 효과, 기존 저장소 데이터와의 스키마 호환성. 모두 현재 직접 검증 결과는 not found. 이번 보고서는 설계 제안이며 실행·벤치마크나 현행 ontology 감사 결과가 아니다.

## 11. 우리 사례에 대한 권고–근거 URL 대응표

| 권고 | 적용 결과 | 근거 URL |
|---|---|---|
| 용어 대신 개념을 중심으로 등록하고 안정적 ID를 부여 | 한 의미에 여러 표현을 허용하고 참조 유지 | https://www.iso.org/standard/79077.html ; https://www.w3.org/TR/skos-primer/ ; https://www.w3.org/TR/rdf11-concepts/ |
| 언어·도메인별 권장어와 허용/비권장 별칭을 관리 | 채택 문서의 표기는 일관되지만 검색과 역사 해석은 유지 | https://www.w3.org/TR/skos-reference/#labels ; https://www.nordterm.net/filer/publikationer/guider/Guide_to_Terminology.pdf |
| 동음이의어와 준동의어를 범위로 분리 | 문맥 없이 이름만으로 병합 금지 | https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf ; https://www.niso.org/publications/ansiniso-z3919-2005-r2010 |
| 후보 추출은 재현율 중심, 승인 및 병합은 별도 정밀 검토 | 후보 누락과 잘못된 개념 확정을 구별 | https://doi.org/10.1109/TSE.2016.2635134 ; https://doi.org/10.1109/RE.2013.6636736 |
| 약어 특화 후보 탐지 | 코드/영어 이니셜을 의미 유사도로 일괄 처리하지 않음 | https://doi.org/10.1016/j.infsof.2023.107203 |
| 독립 검토 표본과 검토 지침 및 일치도 측정 | 에이전트의 일치가 정답임을 가정하지 않음 | https://doi.org/10.1177/001316446002000104 ; https://doi.org/10.1007/s10579-019-09453-9 |
| 요구·설계·코드·테스트 전체에 용어/단위 정책 적용 | 단계별 정의 및 참조 오류 검출 | https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 |
| SKOS 개념 모델과 OWL 클래스의 역할 구별 | 어휘 체계와 형식 제약의 혼동 방지 | https://www.w3.org/TR/skos-primer/ ; https://www.w3.org/TR/owl2-syntax/ |
| 요구사항 개정본→TermUse→ConceptRevision의 그래프 경로 | 문자열 추적 대신 의미 ID와 버전을 직접 연결 | https://www.w3.org/TR/rdf11-concepts/ ; https://cpre.ireb.org/en/downloads-and-resources/glossary |
| SHACL 검증과 응용 린터의 역할 분리 | 구조적 위반 자동 차단, 의미 충돌은 근거 검토 | https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/skos-reference/ |
| 변경 제안/독립 검토/채택/발행 이력 및 릴리스 고정 | 작성자 자기 승인 차단과 과거 판정 재현(프로젝트 정책) | https://www.w3.org/TR/prov-o/ ; https://www.niso.org/publications/ansiniso-z3919-2005-r2010 |
| 의미 변경·분할·병합 시 영향 목록과 재판정 | 기존 요구와 테스트를 조용히 덮어쓰지 않음 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/skos-reference/#mapping ; https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 필수 사실의 충족으로 완전성 검사, 누락·보류 별도 집계 | 길이 대신 명시적 슬롯·근거와 독립 표본 사용 | https://www.w3.org/TR/shacl/ ; https://doi.org/10.1109/TSE.2016.2635134 |
| 장기 유지비를 실제 프로젝트에서 측정 | 외부 연구의 추출 F1을 ROI로 오인하지 않음 | https://doi.org/10.1007/s10579-019-09453-9 ; https://www.niso.org/publications/ansiniso-z3919-2005-r2010 |
