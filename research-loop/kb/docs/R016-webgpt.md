---
id: R016-webgpt
question_id: R016
domain: requirements-engineering
source: webgpt
title: 요구사항 우선순위 결정 방법
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #16 — 요구사항 우선순위를 단순 점수 하나가 아니라 비용·가치·필수 제약·의존성의 근거와 함께 결정하게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R016 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R016 연구보고서 — 단일 최종 결정권자와 AI 에이전트 개발팀을 위한 고전적 요구사항 우선순위 결정

조사 기준일: 2026-11-29. 연구 범위: 요구공학(RE), 다기준 의사결정(MCDA), 릴리스 계획, 의사결정 근거의 그래프 기록. 일반 채팅의 웹 검색으로 조사하였다.

## 0. 결론 요약

**채택 권고: 검증 가능한 요구사항 확정 → 비타협 제약 및 MoSCoW 분류 → 가치·노력·위험의 분리 추정 → 누적투표 또는 비용–가치 평가 → 의존성과 예산을 만족하는 후보 조합 → 민감도 분석 → 인간 최종 결정 → 독립 검토 및 채택 판정.**

소규모 프로젝트에서 모든 요구사항을 AHP로 평가하는 것은 기본값으로 권장하지 않는다. AHP의 장점은 상대 선호를 구조적으로 확인하고 불일치를 발견하는 것이다. 하지만 평가 대상 수가 늘면 비교 횟수가 제곱으로 증가한다. 비용–가치법은 가치와 비용의 차이를 드러내지만 의존성을 자동으로 해결하지 않는다. 누적투표(CV)는 한 명의 의사결정자에게도 사용할 수 있는 제한된 가치 예산 배분 방식이며, MoSCoW는 납품의 최소 유효 범위를 구분하는 데 유용하다. 복합 제약 아래에서는 점수의 순서보다 실행 가능 조합이 중요하다. 이는 여러 문헌을 종합한 본 보고서의 **설계 권고**이지, 해당 AI 개발팀에서 이미 검증된 실험 결과가 아니다.

근거: Karlsson & Ryan (1997), https://ieeexplore.ieee.org/document/605933/ ; Karlsson et al. (1998), https://wohlin.eu/ist98-1.pdf ; Karlsson et al. (2007), https://www.wohlin.eu/emse07.pdf ; Berander & Jönsson (2006), https://doi.org/10.1142/S0218194006003026 ; DSDM, https://www.agilebusiness.org/resource/what-is-moscow-prioritization/ ; Greer & Ruhe (2004), https://doi.org/10.1016/j.infsof.2003.07.002 .

핵심 판단은 아래와 같다.

| 질문 | 답변 | 근거 수준 |
|---|---|---|
| 어떤 요구가 빠져서는 안 되는가? | 적용 범위가 확인된 법·안전·보안·무결성 등 비타협 제약과 릴리스 Must를 먼저 구분한다. | 공식 실무 지침 + 프로젝트 설계 권고 |
| 어떤 선택 사항이 더 중요한가? | 동일 추상화 수준에서 누적투표 또는 소수 기준의 AHP로 선호를 표현한다. | 확립된 기법; 비교 우위는 조건부 |
| 무엇부터 구현해야 하는가? | 가치/노력은 참고 지표이며 의존성 그래프, 자원, 시간 제약을 적용한다. | 수리적으로 확립된 제약 모형 + 사례 연구 |
| 점수가 비슷하거나 입력이 불확실하면? | 범위·교차점·후보 집합을 보여 주고 사람에게 판정을 요청한다. | 본 보고서 제안 |
| 에이전트가 결정할 수 있는가? | 증거 수집, 제약 확인, 계산, 대안 생성까지만 기본 위임하고 최종 선택 및 채택 승인은 분리한다. | 프로젝트 정책 제안; 해당 환경 직접 실증 not found |

## 1. 조사 방법, 가정, 근거 분류

### 1.1 대상과 가정

사용자 제공 맥락을 전제로 한다. 채팅 요청을 요구사항으로 정제하고, 결정·설계 조각·체크 항목·코드 변경·시험 실행·채택 판정을 그래프에 저장한다. 단일 인간 최종 결정권자가 있고 AI 에이전트가 주로 작업하며 최종 판단은 인간이 한다. 서로 경쟁하는 목표와 한정된 구현 노력이 존재한다.

- 요구사항의 단위는 독립적으로 가치와 수용 기준을 논의할 수 있는 버전 고정된 항목으로 가정한다. 동일 요구의 설계 조각 및 체크 항목은 요구사항 자체와 동급으로 평가하지 않는다.
- 정해진 릴리스/작업 주기와 예산이 있다고 가정하되, 실제 예산·가중치·필수 요구 목록은 제공되지 않았으므로 모든 예제는 가상이다.
- 구현 노력, 에이전트 실행비, 인간 검토시간 및 달력 시간은 서로 다른 자원으로 취급한다. 예제만 단일 노력 예산을 사용한다.
- 소프트웨어 저장소의 기존 온톨로지 스키마, 실제 요구사항 데이터, 판정 원장에 맞춘 마이그레이션은 이번 조사의 범위가 아니다. 제시하는 클래스·속성 이름은 후보이며 실제 구현 식별자가 아니다.

### 1.2 근거 등급

- **[정의/수리]**: 명시된 전제 아래 재현할 수 있는 정의, 계산식, 정리. 숫자의 경험적 타당성까지 보증하는 것은 아니다.
- **[실증]**: 논문에 보고된 표본·조건·측정 결과. 다른 프로젝트로의 일반화는 별도 문제이다.
- **[실무]**: 기관 핸드북·표준·권고 규칙. 통제 실험에서 효과가 입증되었다는 뜻은 아니다.
- **[논쟁/한계]**: 상충하는 결과, 강한 가정, 순위 역전 또는 확인하지 못한 증거.
- **[제안/예제]**: 해당 프로젝트에 적용하기 위해 본 보고서가 구성한 규칙·수식·예시. 예제 수치는 실제 관측값이 아니다.
- **not found**: 이번 조사에서 해당 결과·세부 데이터·직접 비교 근거를 확인하지 못했음을 뜻한다. 문헌이 전혀 없다는 증명은 아니다.

### 1.3 검색과 원문 접근

제공된 세 출발점(IEEE 605933, Lund 대학 서지, IREB 자료실)을 검증하고, 논문 제목 및 저자 중심으로 후속 비교 실험, HCV, 의존성, release planning, anchoring, rank reversal, RDF/PROV/SHACL을 검색하였다. IEEE 원전 페이지는 로봇 차단이 있었으나 University of Cincinnati 호스팅 논문 사본으로 보완하였다. Lund 서지와 저자 호스팅 전문을 확인했다. IREB 최신 연결 경로 중 하나는 시간 초과되어 동일 버전의 기관 호스팅 대체 PDF를 열었다. PDF의 텍스트 본문·표를 활용했으며 웹 PDF 페이지 스크린샷 요청은 캐시 오류 등으로 실패하였다. 일부 논문은 초록 또는 검색엔진이 노출한 원문 부분만 접근 가능했다. 해당 행에서 이를 명시한다. 체계적 문헌고찰(SLR)을 새로 수행한 것이 아니며 효과크기 메타분석은 하지 않았다.

출발점:
- https://ieeexplore.ieee.org/document/605933/
- https://www.lunduniversity.lu.se/publication/5876962c-9247-4cce-a838-39a02a783e77
- https://cpre.ireb.org/en/downloads-and-resources/downloads
- IREB Handbook 2.1.0: https://cockpit.ireb.org/media/pages/downloads/cpre-requirements-management-handbook/bb31fbe9d6-1730296784/ireb-cpre-handbook-for-requirements-management-en-v2.1.pdf

## 2. 무엇을 우선순위로 삼을 것인가

[실무] Bühne & Herrmann의 IREB Requirements Management Handbook(2.1.0, 2024-04-05, §4.2–4.8)은 우선순위의 목적, 평가 기준과 척도, 평가자, 평가할 산출물의 수준, 기법을 먼저 결정하라고 안내한다. 추상화 수준이 다른 항목을 동일 경쟁 집합에 넣지 않으며, 평가 기준의 지식이 있는 사람과 최종 순위 결정자를 구별할 수 있다. 추적성 그래프는 §6.4.3.5에서 다룬다. 출처: https://cockpit.ireb.org/media/pages/downloads/cpre-requirements-management-handbook/bb31fbe9d6-1730296784/ireb-cpre-handbook-for-requirements-management-en-v2.1.pdf

[제안] 아래 다섯 가지는 별도 속성으로 표현한다.

| 용어 | 정의 | 단위·범위 |
|---|---|---|
| 가치(value) | 정해진 목표 및 시간 범위에서 요구사항을 충족했을 때 기준 상태에 비해 얻는 개선 | 목표별 관측 단위 또는 명시적으로 정규화한 선호 점수 |
| 노력(effort) | 설계·구현·테스트·검토·배포·그래프 동기화까지 소요되는 작업 자원 | 사람-시간, 에이전트 실행시간, 비용 등 별도 차원 |
| 위험(risk) | 불확실한 사건의 발생 가능성, 영향 및 노출 조건 | 확률과 영향 단위를 명시; 단순 서열 척도는 서열로 유지 |
| 제약(constraint) | 허용되는 선택 조합 및 채택 조건을 제한하는 규칙 | 참/거짓/미확인 또는 명시된 수치 경계 |
| 의존성(dependency) | 특정 요구 선택·완료·가치가 다른 요구 또는 선행 조건에 의존하는 관계 | 방향·관계 유형·근거·적용 범위 |

**순위(rank), 선정(selection), 작업 순서(sequence), 채택(adoption)은 별개다.** 순위 1위는 미리 요구된 선행 작업이 완료되지 않으면 먼저 구현할 수 없고, 선정된 작업도 시험을 통과하지 않으면 채택할 수 없다. 비용–가치법과 릴리스 계획을 분리해야 하는 근거: https://homepages.uc.edu/~niunn/courses/RE-refs/AHP-SW97.pdf ; https://doi.org/10.1016/j.infsof.2003.07.002 .

### 2.1 정제 게이트 — 채팅 발언을 요구사항으로 오인하지 않는다

[제안] 원문 발언은 변경하지 않고 Request 노드에 저장한다. 별도 RequirementRevision에 다음 필드를 채운 뒤에만 비교한다.

| 필드 | 작성 규칙 |
|---|---|
| 요구 ID와 버전 | 용어집 URI와 영속 식별자 사용; 이름이 바뀌어도 동일성 유지 |
| 원문 및 근거 | Request URI와 발언 범위 또는 증거 노드로 연결 |
| 목표와 수혜자 | 누구에게 어떤 문제를 해소하는가 |
| 범위·조건 | 기준판/대상 기능/운영 환경 및 제외 범위 |
| 요구 본문 | 조건에서 시스템이 수행해야 할 행위 또는 만족할 상태 |
| 수용 기준 | 측정 지표, 단위, 판정 기준, 시험 방법 |
| 대안 | 기존 상태 유지, 축소 해결, 전체 구현 등 |
| 불명확한 부분 | unknown/notApplicable과 이유를 구별; 없는 근거를 생성하지 않음 |

예: “설계도와 코드가 서로 맞게 해 줘” → “채택 후보의 지정 커밋과 설계 버전을 기준으로 필수 추적 경로가 끊겨 있으면 누락 노드를 보고하고 채택을 보류한다.” 필수 경로의 종류, 어떤 코드 변경이 범위 내인지, 허용 예외를 명시해야 시험 가능하다. 이것은 예시이지 기존 정책 확인 결과가 아니다.

Karlsson & Ryan의 원전도 모호하거나 불완전한 후보를 검토한 다음 가치와 비용을 비교하는 절차를 제시한다. 출처: https://homepages.uc.edu/~niunn/courses/RE-refs/AHP-SW97.pdf ; IREB: 위 핸드북 §4, §6.

## 3. 고전적 기법 5종의 정의와 계산

### 3.1 쌍대 비교와 AHP(Analytic Hierarchy Process)

원전: Thomas L. Saaty, 2008, “Decision making with the analytic hierarchy process”, International Journal of Services Sciences 1(1), 83–98. 출판사 https://www.inderscience.com/offer.php?id=17590 ; 원문 사본 https://dl.icdst.org/pdfs/files1/d01ac8dd0d546988ebe32bc21922c195.pdf . 요구사항 적용: Karlsson, Wohlin & Regnell, 1998, Information and Software Technology 39(14–15), 939–947, https://wohlin.eu/ist98-1.pdf .

[정의/수리] 일반 쌍대 비교는 한 번에 두 대상을 비교한다. 어느 쪽이 더 중요한지만 답하면 서열 정보일 뿐 AHP가 아니다. AHP는 목표·기준·대안의 구조를 정하고, 동일 기준에 대한 비교 강도를 양의 상호 역수 행렬로 표현해 상대 우선순위 벡터를 도출한다.

1. 목표를 정의하고 비교할 대안 $R_1,\ldots,R_n$과 기준을 확정한다.
2. 비교 행렬 $A=(a_{ij})$에서 $a_{ij}$는 동일 기준에서 $R_i$가 $R_j$에 비해 얼마나 우세한지 표현하는 무차원 판단값이다.
3. $a_{ii}=1,\ a_{ji}=1/a_{ij},\ a_{ij}>0$을 만족시킨다. 대각 원소와 역방향은 자동 계산한다.
4. 최대 고유값 $\lambda_{\max}$에 대한 양의 오른쪽 고유벡터 $w$를 구한다.

$$
Aw=\lambda_{\max}w,\qquad
w_i>0,\qquad \sum_{i=1}^n w_i=1.
$$

5. 일관성과 결과 설명을 확인하고 필요 시 원래 비교 판단을 수정한다.

Saaty의 기본 판단 척도(의미를 한국어로 정리, 영어 문장을 그대로 복제하지 않음):

| 강도 | 의미 |
|---|---|
| 1 | 동일 중요도 |
| 3 | 중간 정도 우세 |
| 5 | 강한 우세 |
| 7 | 매우 강한 우세 |
| 9 | 극단적으로 강한 우세 |
| 2, 4, 6, 8 | 인접 판단의 중간값 |
| 1/2,…,1/9 | 반대 방향 우세 |

출처: Saaty(2008), 위 원문 Table 1; Karlsson & Ryan(1997), p.69, https://homepages.uc.edu/~niunn/courses/RE-refs/AHP-SW97.pdf .

정확 고유벡터 대신 Karlsson et al.(1998)이 사용한 정규화 열 평균 근사법은 다음과 같다.

$$
\hat w_i=\frac1n\sum_{j=1}^{n}\frac{a_{ij}}{\sum_{k=1}^{n}a_{kj}}.
$$

근사 방법과 고유벡터 방법은 불일치 행렬에서 동일할 필요가 없다. 알고리즘 버전을 기록하고 근사 결과라면 명시한다.

완전 일관성 조건: $a_{ij}a_{jk}=a_{ik}$, 즉 모든 비교가 어떤 양의 비율 벡터에서 생성될 때 $\lambda_{\max}=n$이다. 일관성 지수 CI와 일관성 비율 CR:

$$
CI=\frac{\lambda_{\max}-n}{n-1},\qquad
CR=\frac{CI}{RI_n}.
$$

$RI_n$은 같은 크기의 무작위 상호 역수 비교 행렬에서 얻은 평균 CI 참조값이다. 무차원이다. Karlsson & Ryan(1997) p.70에 제시된 참조값 중 일부는 아래와 같다.

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| RI | 0 | 0 | 0.58 | 0.90 | 1.12 | 1.24 | 1.32 | 1.41 | 1.45 | 1.49 |

$n=1,2$에서는 RI가 0이므로 CR을 수치로 나누지 않고 notApplicable로 처리한다. 원전의 일반 권고는 CR ≤ 0.10이며 이는 통계적 신뢰수준이나 실제 선호 정확도의 보증이 아니다. RI 표 버전과 판단 원본을 보존해야 한다. 출처: https://homepages.uc.edu/~niunn/courses/RE-refs/AHP-SW97.pdf .

다기준 합성: $g_k$를 기준 $k$의 상대 가중치, $w_{ik}$를 기준 $k$에서 대안 $i$의 지역 우선순위라 하면,

$$
p_i=\sum_{k=1}^{m} g_k w_{ik},\quad
\sum_k g_k=1,\quad \sum_i w_{ik}=1.
$$

이는 보상적 합성이다. 한 기준의 높은 값이 다른 기준의 낮은 값을 상쇄하므로 비타협 제약을 여기에 포함시켜서는 안 된다. 출처: Saaty(2008), https://www.inderscience.com/offer.php?id=17590 ; Dyer(1990), https://doi.org/10.1287/mnsc.36.3.249 .

[예제] A·B·C의 비교 행렬이 아래와 같을 때,

$$
A=\begin{bmatrix}1&2&4\\1/2&1&2\\1/4&1/2&1\end{bmatrix},
\quad w=(4/7,2/7,1/7)^T.
$$

정확 일관 행렬이므로 $\lambda_{\max}=3,\ CI=0,\ CR=0$. 이 예는 사람이 실제 가치의 비율을 정확히 안다는 증거가 아니라 계산 검증용 fixture이다.

평가 부담은 기준 하나에서 $N=n(n-1)/2$. 모든 대안을 $m$개 기준에서 완전 비교하고 기준 자체를 완전 비교한다면 $N_{\mathrm{total}}=m n(n-1)/2+m(m-1)/2$이다. 중복 역수 입력을 제외한 수이다.

| 요구 수 n | 한 기준 비교 수 | 가치·비용 두 독립 행렬의 비교 수 |
|---:|---:|---:|
| 5 | 10 | 20 |
| 8 | 28 | 56 |
| 10 | 45 | 90 |
| 20 | 190 | 380 |
| 50 | 1,225 | 2,450 |
| 100 | 4,950 | 9,900 |

표는 정의에서 산출했다. 근거: https://wohlin.eu/ist98-1.pdf .

[제안] AHP는 경쟁 목표의 가중치 결정이나 동일 수준의 소수 결선 대안 비교에 사용한다. 예를 들어 3~5개 기준/후보를 시작점으로 할 수 있지만 이 수는 프로젝트 운영 제안이며 실증된 최적 컷오프는 not found. 비교 수 제한을 운영자가 정하게 하고 도달 시 누적투표/직접 척도로 전환한다. 일부 비교만 한 경우 임의로 빈 행렬 원소를 1로 채우지 않는다. 희소 비교는 연결성, 추정 알고리즘, 비교 중단 규칙을 별도 검증해야 한다. 실제 도구 사례: https://www.wohlin.eu/emse07.pdf .

### 3.2 비용–가치(Cost–Value) 우선순위법

원전: Joachim Karlsson & Kevin Ryan, 1997, IEEE Software 14(5), 67–74, DOI 10.1109/52.605933. https://ieeexplore.ieee.org/document/605933/ ; 전문 https://homepages.uc.edu/~niunn/courses/RE-refs/AHP-SW97.pdf .

[정의/수리] 원전의 절차는 후보 요구 검토, 고객/사용자 대리인의 상대 가치 비교, 기술 담당자의 상대 구현 비용 비교, 두 벡터의 비용–가치 도식 작성, 이해관계자 토의 및 관리자의 선정이다. AHP를 가치와 비용에 별도로 적용하는 것이 고전 원형이다. 비용–가치법 자체가 하나의 AHP 종합점수인 것은 아니다.

$V_i$를 요구 $i$의 비음수 가치, $E_i>0$를 노력 또는 비용이라고 하자. 동일 후보 집합에 대해 정규화:

$$
v_i=V_i/\sum_j V_j,\quad c_i=E_i/\sum_j E_j,\quad q_i=v_i/c_i.
$$

두 합은 양수여야 한다. 원전에서 $v_i,c_i$는 AHP로 산출한 상대값이다. 양의 실제 추정치로 위와 같이 정규화하는 것은 우리 프로젝트에서 사용할 수 있는 간소화 변형이다. $v_i,c_i,q_i$는 무차원. $V_i/E_i$는 가치단위/노력단위이다. 동일 집합에서 $q_i=(\sum_j E_j/\sum_j V_j)(V_i/E_i)$이므로 비율 순위는 동일하다. 후보 집합이 달라지면 정규화된 값 및 구간 판정의 의미가 달라진다.

원전의 토의용 구간: $q_i>2$ 높음, $0.5\le q_i\le 2$ 중간, $q_i<0.5$ 낮음. 경계 포함은 본 보고서의 명확화이다. 이 구간은 원전 사례를 읽기 위한 구분이지 보편적 사업 승인 임계값이 아니다. 출처: 위 원문 pp.72–73.

[실증] 원전의 통신 소프트웨어 두 사례는 RAN 요구 14개와 PMR 요구 11개를 대상으로 했다. 평가 결과로 특정 요구를 생략한 가상 조합에 대해 각각 가치 94%/비용 78%, 가치 95%/비용 75%를 제시한다. 이는 비교에서 추정한 전체 가치/전체 비용에 대한 비중이며 실제 사후 비용 절감률이나 실측 고객 만족률이 아니다. 저자도 두 사례가 작아 요구 의존 문제가 나타나지 않았고 기법 자체에는 의존성 처리가 없다고 명시한다. 출처: https://homepages.uc.edu/~niunn/courses/RE-refs/AHP-SW97.pdf .

[한계] $E_i=0$일 경우 비율 정의 불가; 비용이 빠진 것인지 진정으로 무상인지 구분한다. 필요한 최소 선행 작업 비용, 공통 인프라, 재작업, 검증 노력을 누락하면 cheap-looking 요구가 과대평가된다. 원전의 의존성 한계: 위 논문 p.73. 계산상 높은 비율이 예산 내 최적의 이산 조합을 보장하지 않음은 §3.5의 제약 모델 및 예제로 증명한다.

[제안] 사람에게는 가치와 노력 각각의 원자료 및 설명과 함께 비율을 보인다. 값이 없으면 0을 대입하지 않는다. 비용–가치 그림은 유용한 시각적 비교이지만 승인 엔진으로 사용하지 않는다.

### 3.3 누적투표(Cumulative Voting, CV / 100-dollar test)

참조: Patrik Berander & Per Jönsson (2006), “Hierarchical Cumulative Voting (HCV) – Prioritization of Requirements in Hierarchies”, International Journal of Software Engineering and Knowledge Engineering 16(6), 819–850, https://doi.org/10.1142/S0218194006003026 ; 저자 학위논문(2007), Ch.2, Ch.6, https://bth.diva-portal.org/smash/get/diva2%3A837070/FULLTEXT01.pdf .

[정의/수리] 하나의 정해진 기준에 대해 각 평가자에게 동일한 점수 예산(일반적 예시 100)을 주고 후보 사이에 분배하게 한다. 점수를 여러 요구에 동시에 줄 수 있고 0도 가능하다. $b_{si}$는 평가자 $s$가 요구 $i$에 배분한 비음수 점수, $B_s$는 개인별 배분 총량이다.

$$
b_{si}\ge0,\qquad \sum_i b_{si}=B_s,\qquad
p_i=\sum_s\alpha_s(b_{si}/B_s),\quad
\alpha_s\ge0,\quad\sum_s\alpha_s=1.
$$

$B_s>0$, $\alpha_s$는 사전에 정한 평가자 가중치. 1인이라면 $\alpha_1=1$이며 $p_i=b_i/100$이다. 정수점 사용 여부는 스키마에서 지정한다. 이 식은 동일 예산/가중치에 대한 일반화된 정규화 집계식이다. 원문은 상대 비율 척도로 활용하는 방법을 다룬다. 다만 배점이 객관적 실제 가치의 비율을 보장하지는 않는다.

[예제] 세 목표(추적성 50, 검증 자동화 30, UI 가독성 20)에 100점을 배분하면 가중치 0.5, 0.3, 0.2이다. 추가 후보를 투입하면 기존의 배점 합도 변할 수 있으므로 후보 스냅숏과 비교 범위를 남긴다. 100점은 실제 돈이나 구현 비용이 아니다. 0점은 해당 후보 집합에서 배정하지 않았다는 의미이고 영구 금지와 다르다.

[정의/수리] 계층 누적투표 HCV: 완전 분해된 트리에서 상위 항목에 배정한 점수를 $H_j$, 그 아래 항목 $i$의 점수를 $L_{ji}$라 하면 지역 점수를 곱한 뒤 정규화한다.

$$
I_{ji}=H_jL_{ji},\qquad p_{ji}=I_{ji}/\sum_{(a,b)}I_{ab}.
$$

원전은 하위 요구가 완전 분해되지 않았을 때 블록 크기 등 보상 인자를 사용하는 대안도 제시한다. 그 경우 $I_{ji}=H_jL_{ji}c_j$, $c_j$는 선택·명시한 보상 인자(예: 비교 블록의 항목 수)이다. 완전 분해와 불완전 분해의 가정이 다르므로 두 식을 혼용하지 않는다. 같은 하위 요구가 여러 부모에 연결될 경우 집계 전 기여 범위를 정하고 중복 가치를 막는다. 출처: Berander 학위논문 2007, §6.2.1, 6.2.4, https://bth.diva-portal.org/smash/get/diva2%3A837070/FULLTEXT01.pdf .

[한계] 배점 필드가 $n$개라는 점에서 AHP의 $n(n-1)/2$와 다르나, 인간이 전체 후보를 고려하고 점수를 재배정하는 인지 부담을 선형 시간으로 단정할 수 없다. 총점 검사만으로 AHP의 CR 같은 비교 불일치를 검출할 수 없다. 상대 배점의 정확도, 많은 항목에서의 재현성과 만족도에 대한 일반적 보장은 not found.

[제안] 우리 경우 CV는 사람의 목표 간 가중치를 끌어내는 기본 도구로 적합하다. 에이전트의 독립 추정은 사람의 가치 투표와 분리한다. 에이전트 복제본 여러 개를 독립 이해관계자 수로 간주하지 않는다. 개별 작업에 배점하는 대신 동일 목표에 대한 기대 효과의 측정 근거를 함께 제공한다. 동일 수준·동일 시간 범위의 비교 집합을 사용한다.

### 3.4 MoSCoW

[실무] Agile Business Consortium(DSDM), 공식 가이드 “What is MoSCoW Prioritization?”, https://www.agilebusiness.org/resource/what-is-moscow-prioritization/ .

| 분류 | 적용 범위 내 의미 | 질문 |
|---|---|---|
| Must Have (M) | 해당 시점에 유효한 솔루션을 제공하기 위한 최소 필수 조건 | 이것이 없으면 해당 납품을 취소/연기해야 하는가? |
| Should Have (S) | 중요하지만 없더라도 운영 가능한 요구 | 불편하더라도 현실적 우회가 있는가? |
| Could Have (C) | 바람직하나 누락에 따른 영향이 상대적으로 적은 요구 | 시간·예산이 남을 때 할 수 있는가? |
| Won't Have this time (W) | 해당 시간 범위에서 하지 않기로 합의한 요구 | 이번에는 제외하고 다음에 재평가할 것인가? |

MoSCoW는 원래 수치 효용을 산출하는 알고리즘이 아니다. M=4, S=3, C=2, W=1로 간격·비율을 가정하여 더하고 나누는 공식은 원전에서 not found. 기간별 분류가 다를 수 있으며, W는 영구 거절과 동일하지 않다.

DSDM은 통상적인 프로젝트/증분의 예정 작업 노력에서 Must는 최대 약 60%, Could는 약 20%를 권고하며 Won't를 분모에서 제외한다. 이를 우리 계산으로 옮기면, 각 분류의 노력 추정치 합을 $E_M,E_S,E_C$라 할 때:

$$
f_M=E_M/(E_M+E_S+E_C),\qquad
f_C=E_C/(E_M+E_S+E_C).
$$

위 비중은 **요구 개수**가 아니라 **노력** 기준이다. 일정·비용·품질이 고정되고 범위에 유연성이 있는 DSDM의 계획 권고이며 임의 팀의 성공 확률이나 법칙으로 해석하지 않는다. 60%를 넘겼다고 실제 안전·법적 의무를 Should로 내려서는 안 된다. 출처: 위 공식 가이드, Balancing the Priorities.

[제안] Must 안에서 '법/안전/보안/데이터 무결성 등의 절대 제약'과 '해당 릴리스의 최소 사용 가능 범위'를 구별한다. 예산보다 의무 및 선행 작업의 총비용이 크면 feasible=false, 인간에게 일정/자원/범위 재결정을 요청한다. 점수에 의해 의무를 포기하는 경로는 없다. 우리 팀에서 MoSCoW 대안의 장기 만족도 또는 비용 효과를 측정한 직접 비교 연구는 not found.

### 3.5 의존성 인지 우선순위 및 제약 기반 릴리스 계획

원전: Pär Carlshamre, Kristian Sandahl, Mikael Lindvall, Björn Regnell, Johan Natt och Dag (2001), Fifth IEEE International Symposium on Requirements Engineering, “An Industrial Survey of Requirements Interdependencies in Software Product Release Planning”, DOI https://doi.org/10.1109/ISRE.2001.948547 ; 논문 검색 노출 본문 https://www.academia.edu/15816277/An_Industrial_Survey_of_Requirements_Interdependencies_in_Software_Product_Release_Plannin . Des Greer & Günther Ruhe(2004), Information and Software Technology 46(4), 243–253, https://doi.org/10.1016/j.infsof.2003.07.002 ; 전문 https://citeseerx.ist.psu.edu/document?doi=39b60d321c1d1668fb73ed2579d3aecd143461ef&repid=rep1&type=pdf .

[실증] Carlshamre 등의 조사에서는 5개 기업·제품에서 각 20개의 고우선 요구(총 100개)를 검토하였고, 약 20%의 요구가 약 75%의 의존성에 관련된다고 보고했다. 독립적인 요구가 적었다는 결과도 보고했다. 이는 표본 내 관찰이며 모든 개발 그래프가 20/75 구조를 가진다는 뜻이 아니다. 원문 직접 열기는 캐시 오류가 발생하여 검색 노출 초록/본문에서 확인했다.

[정의/수리 및 제안] 의존성 인지 순위는 단일 표준 공식이라기보다는 의존성을 모델링한 여러 릴리스 계획 방법을 가리킨다. 우리 시스템에는 다음 방향과 유형을 쓰는 것이 적합하다.

| 그래프 관계 | 의미 | 선택 제약 |
|---|---|---|
| i requires j | i를 제공하려면 j가 먼저 제공되어야 함 | $x_i\le x_j$ (j가 이미 제공된 경우 제외) |
| i togetherWith j | 두 항목은 동일 릴리스에서 함께 제공되어야 함 | $x_i=x_j$ |
| i excludes j | 두 대안은 동시에 제공할 수 없음 | $x_i+x_j\le1$ |
| i benefitsFrom j | 두 항목이 함께 있을 때 추가 가치가 발생 | 결합 변수로 가치 보정; 필수 선행과 다름 |
| i costSharesWith j | 공통 작업이 있어 비용을 공유 | 공통 작업 노드 한 번만 비용 계산 |
| i tracesTo j | 요구–설계/코드/시험 등 추적 관계 | 그 자체로 일정 선행 제약 아님 |

Greer & Ruhe의 EVOLVE는 기술적 선행, 동시 제공, 노력 제약과 이해관계자 선호 등을 모델링하여 후보 릴리스 계획을 생성한다. 아래 단일 릴리스 0–1 모형은 **원 논문의 수식을 그대로 복제한 것이 아니라**, 그 문제 구조를 우리 규모에 맞추어 단순화한 제안이다.

$N$은 선택 후보 집합, $x_i\in\{0,1\}$는 이번 릴리스 선정 여부, $V_i$는 비교 가능한 가치점수, $e_{ir}$는 항목 $i$의 자원 $r$에 대한 노력, $B_r$는 가용 자원량, $M$은 적용 범위에서 반드시 충족할 미완료 요구 집합, $W$는 이번에 제외하기로 한 집합, $D$는 방향 있는 필수 의존 간선 집합이다.

$$
\begin{aligned}
\max_x\quad &\sum_{i\in N}V_ix_i\\
\text{s.t.}\quad
&\sum_i e_{ir}x_i\le B_r\quad \forall r,\\
&x_i=1\quad \forall i\in M,\\
&x_i=0\quad \forall i\in W,\\
&x_i\le x_j\quad \forall(i,j)\in D.
\end{aligned}
$$

이미 채택·검증된 선행 조건은 별도로 확인해 $x_j$ 강제 대신 완료 상태를 참으로 취급한다. 여러 릴리스의 실제 엄격 선행은 완료 시점 또는 릴리스 번호 $t_j<t_i$ 조건을 별도 표현한다. 같은 릴리스에 함께 포함되는 것이 실제 실행 순서를 보장하지 않는다.

가치 상호작용을 고려하려면 $y_{ij}=x_ix_j$인 이진 변수를 두고 $y_{ij}\le x_i,\ y_{ij}\le x_j,\ y_{ij}\ge x_i+x_j-1$을 추가한다. 목적식에 $\sum_{ij}\Delta V_{ij}y_{ij}$를 더한다. $\Delta V_{ij}$는 함께 선정될 때의 증분 가치(상승이면 양수, 중복이면 음수), 단위는 $V_i$와 같다. 공통 구현의 비용은 한 번만 선택되는 작업 변수로 나타내며 별도 복수 자원 제한을 둔다.

[제안] 독립 선호 점수와 기능 의존성을 구별한다. SPARQL 경로로 필수 선행의 전이 폐쇄를 구하되, 소프트 관계까지 무조건 추론하지 않는다. 순환이 발견되면 진짜 동시 제공 묶음인지 잘못된 엄격 선행 간선인지 확인한다. 동시 묶음은 예산 계산 전에 단위로 묶고, 엄격 선행 순환은 판정 보류한다. 위상 정렬은 엄격 선행 DAG에 대해 순서를 정하는 도구이지 가치 최적화 자체가 아니다. 알고리즘: 제약 해결 가능한 후보 조합 생성 → Pareto 열위 제거 → 선택된 집합의 실행 가능 순서 생성. 소수의 이진 후보는 전수 열거할 수 있지만 $2^n$개의 조합이므로 규모가 커지면 MILP/CP 등으로 대체한다. 수리적 근거와 릴리스 제약 모델의 출처: 위 Greer & Ruhe(2004).

## 4. 비교 실증 연구 — 정확도, 확장성, 일관성, 노력, 만족도

### 4.1 원전별 비교 결과

다음은 동일 분모로 다시 계산한 메타분석이 아니라 개별 문헌이 보고한 결과의 비교이다. 표본 수는 참여자 수, 요구사항 수, 프로젝트 수를 혼동하지 않도록 명시한다.

| 저자·연도·학술지/회의 | 표본과 비교 | 주요 결과 | 제한 및 출처 |
|---|---|---|---|
| Karlsson & Ryan, 1997, IEEE Software 14(5) 67–74 | 상업 통신 프로젝트 2개; 요구 14개, 11개 | 추정 가치·비용 차이를 가시화; 가상 선택 94%/78%, 95%/75% | 실제 고객 만족 또는 실현 비용 절감에 대한 통제 실험 아님; 평가자 정확한 수 not found. https://homepages.uc.edu/~niunn/courses/RE-refs/AHP-SW97.pdf |
| Karlsson, Wohlin & Regnell, 1998, Information and Software Technology 39 939–947 | 연구 저자 3명이 전화 시스템 요구 13개에 6기법 적용; 후속 산업 사례 | AHP 신뢰성·오류 내성에 우호적; 시간 부담이 큼. 완전 AHP 78회, 계층 AHP 26회, spanning tree 12회, bubble sort 78회 비교 | 신뢰성과 오류 내성은 주관 평가 포함, 독립된 정답 아님. https://wohlin.eu/ist98-1.pdf ; https://www.lunduniversity.lu.se/publication/5876962c-9247-4cce-a838-39a02a783e77 |
| Lena Karlsson, Thelin, Regnell, Berander & Wohlin, 2007, Empirical Software Engineering 12 3–33, 실험 1 | 16명(박사과정 15명·교수 1명), 8 또는 16개 휴대전화 요구; 수작업 PWC vs Planning Game(PG) | 가치·가격 합 평균: 8개 PG 8.1분 vs PWC 14.2분, 16개 PG 12.0분 vs PWC 26.7분. PG 쉽다는 응답 12/16. 사후 정확도: PG 선호 15/32, PWC 9/32, 동일 8/32(두 기준 응답); p=0.2200 | 정확도는 참가자의 선호 반영 정도; 유의한 정확도 차이 없음. https://www.wohlin.eu/emse07.pdf |
| 동일 논문 실험 2 | 석사과정 30명, 사후 정확도 29명; 도구 지원 PWC(TPWC) vs PG | 두 기준 합 평균 PG 11.3분 vs TPWC 9.4분(약 17% 단축, Wilcoxon p<0.04). 사용 용이성 PG 10/30, TPWC 16/30, 동일 4/30(p=0.2393). 사전 기대 정확도 TPWC 23/30, 블라인드 사후 정확도 PG 29/58, TPWC 22/58, 동일 7/58(p=0.3270). | 도구의 중단 규칙은 대략 2n 비교를 사용; 모든 쌍을 평가하는 AHP와 동일하지 않음. https://www.wohlin.eu/emse07.pdf |
| Scheibmayr, Hildenbrand & Geisser, 2009, AMCIS, paper 735 | 인터넷 기반 실험 199명; AHP, CV, Likert 척도 | 저자 결론: Likert가 단순·빠르고 확장에 유리, 정확도 중시 시 CV가 유력; AHP 확장성 제한 | 학회 공식 초록 확인, 전문 열기 실패. 정확도 세부 정의, 시간 분포, 세부 그룹 수와 만족도 효과크기 not found. https://aisel.aisnet.org/amcis2009/735/ |
| Carlshamre et al., 2001, IEEE RE | 5개 기업/제품×20개 고우선 요구=100개 | 약 20% 요구가 75% 의존성에 관련; 독립 요구가 적음 | 우선순위 기법 정확도 실험 아님. https://doi.org/10.1109/ISRE.2001.948547 ; https://www.academia.edu/15816277/An_Industrial_Survey_of_Requirements_Interdependencies_in_Software_Product_Release_Plannin |
| Greer & Ruhe, 2004, Information and Software Technology 46(4) 243–253 | EVOLVE 예제 프로젝트; 초기 요구 집합 20개 | 선행·동시 제공·노력 및 선호를 포함한 릴리스 후보 최적화 사례 | 최종 사용자 만족의 대규모 비교시험 아님. https://doi.org/10.1016/j.infsof.2003.07.002 |
| Faiza Allah Bukhsh, Zaharah Allah Bukhsh & Maya Daneva, 2020, Computer Standards & Interfaces 69, 103389 | 2007–2019년 문헌 102편을 평가한 SLR | AHP가 널리 연구되고 정확도에 강점이 있다는 종합 결론; 큰 요구 집합 확장성이 문제 | 102는 실험 참가자 수가 아님. SLR 결론은 동일 진실값에 대한 독립 실험의 통합 효과크기와 다름. https://doi.org/10.1016/j.csi.2019.103389 ; https://ris.utwente.nl/ws/portalfiles/portal/264086919/Bukhsh_2020_A_systematic_literature_review_on_r.pdf |

PG는 계획 게임의 분류 및 순서화 변형이지 MoSCoW 자체가 아니다. 그러므로 실험 1·2의 PG 수치를 MoSCoW의 성능으로 전용해서는 안 된다. 실험 2에서 결과가 더 정확할 것이라고 기대한 비율과 블라인드 결과 선택 비율이 다른 점은 예쁜 수치/도구에 대한 기대와 실제 선호 반영이 구분되어야 함을 보여준다. 유의차 미검출은 두 기법이 정확히 같다는 증거가 아니다. 출처: Karlsson et al. (2007), Tables 2–13, https://www.wohlin.eu/emse07.pdf .

### 4.2 측정 항목별 해석

| 측정 항목 | 확인된 사실 | 확인되지 않은 것 |
|---|---|---|
| 정확도 | 서로 다른 기법이 표현한 순위를 인간이 사후 선택하는 실험과 저자의 신뢰성 평가가 존재한다. | 실제 최적 개발 가치에 대한 5개 기법의 공통 gold standard 정확도: not found |
| 확장성 | 완전 AHP 비교 수는 이차 증가하며 실험에서도 수작업 PWC의 시간 증가가 관찰됨 | 우리 그래프와 AI 에이전트 규모에서의 시간·오류 증가 함수: not found |
| 일관성 | AHP는 수학적 CR을 제공한다. CV는 총 배점 제약을 확인할 수 있다. | CR과 실제 릴리스 성공 간의 보편적 상관계수: not found |
| 결정 노력 | 2007년 실험에서 도구 사용 여부가 시간 비교의 방향을 바꿈 | AI 에이전트가 증거 준비를 대행할 때 인간 최종 검토에 걸리는 시간: not found |
| 만족도 | 사용자 편의·기대 정확도·사후 선호 관련 자료가 존재함 | 실제 출시 후 이해관계자 만족도를 동일 척도로 측정한 AHP/CV/비용–가치/MoSCoW/의존성 모형 전체 직접 비교: not found |

근거: https://wohlin.eu/ist98-1.pdf ; https://www.wohlin.eu/emse07.pdf ; https://aisel.aisnet.org/amcis2009/735/ ; https://doi.org/10.1016/j.csi.2019.103389 .

따라서 “AHP가 가장 정확하다”는 SLR 요약과 “도구 지원 PWC가 PG보다 정확하지 않을 수 있다”는 실험 및 “CV가 적절하다”는 AMCIS 실험 결론은 서로 다른 표본·도구·정확도 정의에 조건부인 관찰이다. 보편적 우열을 정할 근거는 not found. 프로젝트의 기본 도구는 평가 부담, 근거 재현성, 필수 제약 준수, 안정성으로 선택하고 직접 검증해야 한다.

## 5. 우리 팀의 가치·노력·위험·제약·의존성 도출 절차

### 5.1 입력 수집과 역할

[실무] IREB Handbook §4는 평가 기준과 평가자 역량을 정의하도록 권고하며, Jørgensen(2004), Journal of Systems and Software 70의 expert estimation 문헌 검토는 과거 기록 활용, 독립적 상향식/하향식 추정, 이유 제시 및 불확실성 평가 등을 제안한다. 출처: https://cockpit.ireb.org/media/pages/downloads/cpre-requirements-management-handbook/bb31fbe9d6-1730296784/ireb-cpre-handbook-for-requirements-management-en-v2.1.pdf ; https://www.sciencedirect.com/science/article/pii/S0164121202001565 .

[제안] 입력 수집의 기본 역할 분담:

| 입력 | 최초 작성자 | 검토/최종 결정 | 질문 및 증거 |
|---|---|---|---|
| 목표/가치 | 분석 에이전트가 관측값·대안 수집 | 인간이 목표·선호 확정 | 기준 상태 대비 무엇이 개선되는가? 수혜자는? 미구현의 결과는? |
| 노력 | 구현 추정 에이전트 | 독립 검토자 | 영향 코드/설계 조각/시험 범위? 과거 유사 작업의 실제 소요량? |
| 위험 | 별도 검토 에이전트 | 인간이 수용 가능 수준 확인 | 실패 시 피해? 가역성? 복구 가능성? 추정 근거? |
| 절대 제약 | 정책·요구 검토 에이전트 | 인간/적법한 권한자 | 적용되는 정책 URI, 버전, 범위, 판정 방법? |
| 의존성 | 그래프 질의/코드 분석 에이전트 | 독립 검토자 | 어떤 선행 요구가 없으면 실제 구현·시험·가치 발현이 불가능한가? |
| 대안 집합 | 계획 에이전트 | 인간 최종 판정 | 보류, 축소, 독립 실행 가능한 조합, 순서 변경 |

평가자는 지식의 출처로 기록하고 실제 승인 권한을 임의 추론하지 않는다. 하나의 모델로 만들어진 여러 답을 독립 관측값처럼 통계 처리하지 않는다.

### 5.2 목표와 가치 척도의 명시

[제안] 기준별 관측값을 먼저 기록한다. 예를 들어 자동화의 가치는 그래프의 노드 수 자체가 아니라 누락 탐지, 수작업 검토 감소, 잘못된 채택 방지 등 목적에 대응하는 관측량으로 설명한다. 구체적인 측정값은 실제 프로젝트에서 구한다.

기준 $k$에서 대안 $i$의 측정값 $z_{ik}$, 사전 고정한 나쁜 기준점 $L_k$와 좋은 기준점 $U_k$($U_k>L_k$)를 사용한다. 편익이 큰 것이 좋은 기준은 $u_{ik}=\operatorname{clip}_{[0,1]}((z_{ik}-L_k)/(U_k-L_k))$, 작을수록 좋은 기준은 $u_{ik}=1-\operatorname{clip}_{[0,1]}((z_{ik}-L_k)/(U_k-L_k))$. 여기서 두 경우 $L_k,U_k$는 각각 수치 하한/상한이다(비용형에서는 낮은 값이 좋은 기준점). clip은 구간 밖의 값에 0 또는 1을 부여하는 함수이며 범위 밖 자료는 별도 경고한다. 선형 효용이 타당할 때만 사용한다.

$$
V_i=100\sum_{k=1}^m g_k u_{ik},\qquad g_k\ge0,\quad\sum_k g_k=1.
$$

$V_i$의 단위는 정의한 0–100 선호점수이며 돈이나 실현 고객 만족 확률이 아니다. 항목 단독 가치의 가산성이 타당하지 않으면 조합 단위 효용 또는 $\Delta V_{ij}$를 사용한다. 기준의 범위가 달라지면 가중치 해석도 달라지므로 $L,U,g$를 같은 정책 버전으로 고정한다. 척도 근거는 IREB 및 AHP의 합성 개념에서 가져오되 이 식과 범위는 우리 프로젝트의 제안이다. 출처: https://www.inderscience.com/offer.php?id=17590 ; https://cockpit.ireb.org/media/pages/downloads/cpre-requirements-management-handbook/bb31fbe9d6-1730296784/ireb-cpre-handbook-for-requirements-management-en-v2.1.pdf .

측정할 수 없는 서열 정보는 낮음/중간/높음이라는 범주로 남긴다. 서열을 1/2/3으로 인코딩하더라도 비율이나 등간 간격이라고 가정하지 않는다. 누적투표나 AHP 판단을 근거로 선호 비율을 표현하더라도 실제 가치의 객관성은 별개이다.

### 5.3 노력과 위험

[제안] 노력은 $E_i=\sum_{a\in A_i}e_a$로 계산한다. $A_i$는 요구 $i$를 만족시키는 작업 집합, $e_a$는 작업 $a$의 동일 자원 단위 노력이다. 여러 요구가 같은 작업을 공유한다면 조합 $S$의 노력은 $E(S)=\sum_{a\in\cup_{i\in S} A_i}e_a$로 계산한다. 서로 다른 단위는 합치지 말고 별도 자원 제약을 둔다. 각 추정은 최소/기준/상한, 유사 작업 참조, 적용할 가정, 사람 검토 시간, 불확실 원인을 기록한다. 최소–상한은 실제 데이터 없이 90% 신뢰구간 등으로 이름 붙이지 않는다.

위험은 발생 가능성과 손실의 별도 표현이 우선이다. 위험 사건 $h$의 발생 확률이 $P_h\in[0,1]$, 발생 시 조건부 평균 손실이 $L_h$이면 단일 사건의 기대 손실 $R_h=P_hL_h$이다. 같은 기간 및 동일 단위의 가산 가능한 손실은 합할 수 있다. 사건이 겹치거나 동일 손실을 중복 집계하면 안 된다. 실제 확률이 없는 낮음/높음 위험 표시는 기대값 산식으로 위장하지 않는다. 미구현 위험과 구현 위험을 분리한다. 필수 제약의 위반은 기대값이나 편익으로 상쇄하지 않는다.

근거: IREB RM Handbook의 2기준 분류 및 위험 설명(위 2024 v2.1.0 PDF); https://www.compliance-technologies.com/DS/ireb-cpre-handbook-for-requirements-management-advanced-level-en-v1.1.pdf (§4.5.6, 이전 버전 참고); Jørgensen의 전문가 추정 검토 https://www.sciencedirect.com/science/article/pii/S0164121202001565 .

### 5.4 민감도 분석과 조합 예제

[예제 — 가상] 이번 릴리스의 예산은 7 effort-unit. M은 비타협 제약으로 선정 필수. 다른 점수는 서로 비교 가능하고 가산 가능하다고 가정한 설명용 수치다. 실제 시스템의 점수나 소요시간은 아니다.

| ID | 내용 | 분류 | 가치점수 | 기준 노력 | 필수 선행 |
|---|---|---|---:|---:|---|
| M | 승인 주체 분리 및 채택 금지 게이트 | Must/절대 | 별도 | 2 | 없음 |
| A | 버전 고정 요구–설계 그래프 경로 인덱스 | Should | 6 | 2 | 없음 |
| B | 변경 영향 자동 분석 | Should | 12 | 3 | A |
| C | 독립 테스트 증거 요약 | Should | 9 | 3 | 없음 |
| D | 표시 형식 개선 | Could | 2 | 1 | 없음 |

M을 빼고 비율만 보면 B=4, A=3, C=3, D=2 가치점수/노력단위. B 단독 선택은 실행 불가능하다. M 선정을 전제로 남은 노력 예산 5 안의 예를 비교한다.

| 조합(모두 M 포함) | 전체 노력 | 선택 요구 가치 합 | 상태 |
|---|---:|---:|---|
| M+A+B | 7 | 18 | 가능, 기준 최적 |
| M+A+C | 7 | 15 | 가능 |
| M+C+D | 6 | 11 | 가능 |
| M+A+D | 5 | 8 | 가능 |
| M+B+D | 6 | 14 | 불가능: A 누락 |
| M+B+C | 8 | 21 | 불가능: 예산 및 A 누락 |

필수 M은 이미 강제로 충족하므로 목적식에서 빼도 모든 가능 조합 간 비교에 영향이 없다. 실제 구현 순서에서는 A를 B보다 앞에 둔다. D의 가치가 작더라도 남은 예산이 있을 때 가치가 있다.

비율 순서에 따른 탐욕 선택이 최적이 아니라는 별도 반례(의존성도 없는 0–1 선택): 예산 10, A 비용 6/가치 13(비율 2.17), B·C 각각 비용 5/가치 10(비율 2). 탐욕법은 A만 선택해 가치 13; 최적 B+C는 가치 20이다. 이는 수리적 반례로 외부 측정 수치가 아니다.

민감도 분석은 다음 규칙으로 수행한다.

1. **노력 변화:** B 노력 범위를 3~4로 가정하면 B=4인 경우 M+A+B 노력 8로 예산 초과한다. C가 기준 3이면 M+A+C는 가능하다.
2. **가치 변화:** $V_B=V_C=9$에서 두 조합 가치가 같고, $V_B<9$이면 다른 모든 조건이 고정된 경우 M+A+C가 선호된다. M+A+B의 기준 가치가 18이라는 이유만으로 자동 선정하지 않는다.
3. **가중치 민감도:** 두 기준만 고려할 때 $d_k=u_{Ak}-u_{Bk}$, $w=g_1$, $g_2=1-w$라면 $\Delta V/100=wd_1+(1-w)d_2$이다. $d_1\ne d_2$에서 동점 가중치 $w^*=-d_2/(d_1-d_2)$; $w^*\in[0,1]$인지 확인한다.
4. **위험/의존 변화:** A가 이미 검증되어 있다면 추가 노력과 가치의 기준 상태를 다시 정의한다. 불확실한 선행 간선을 제외/포함한 두 경우를 분리해 보여 준다.
5. **강건성:** 시나리오 집합 $\Omega$에 대해 각 후보의 자원 제약을 만족하는지 확인한다. 각 시나리오의 최선 가능 가치 $V_s^*$와 선택 조합 가치 $V_s(S)$를 사용해 $Regret_s(S)=V_s^*-V_s(S)$를 계산한다. 최대 후회 $\max_{s\in\Omega}Regret_s(S)$ 및 기준 시나리오 결과를 함께 제시한다. 제약 위반은 큰 벌점으로만 숨기지 말고 별도 불가능 상태로 처리한다.

간격 비교: 가치 $V_i\in[V_i^-,V_i^+]$, 노력 $E_i\in[E_i^-,E_i^+]$, $E_i^->0$, $V_i^-\ge0$라면 단순 비율의 가능한 외접 범위는 $[V_i^-/E_i^+,V_i^+/E_i^-]$이다. 독립 구간 극값을 사용했으므로 상관된 입력에서 과도하게 넓을 수 있다. 범위가 겹친다고 반드시 순위 역전이 발생한다는 의미는 아니며, 겹침은 더 확인할 이유다.

민감도 시나리오의 수나 ±20% 등 고정 변동률에 대한 이 프로젝트 특유의 최적값은 not found. 최초 운영에서는 과거 추정 오차·실제 리스크·사용자가 허용하는 가중치 범위를 이용한다. 위 3~4, 7 등의 수치는 설명용이다. 관련 근거: Greer & Ruhe의 반복적 릴리스 계획 https://doi.org/10.1016/j.infsof.2003.07.002 ; Dyer의 합성 비판 https://doi.org/10.1287/mnsc.36.3.249 ; 전문가 추정 불확실성 https://www.sciencedirect.com/science/article/pii/S0164121202001565 .

## 6. 반대 증거, 오용과 제어 장치

### 6.1 순위 역전(rank reversal)

Valerie Belton & Tony Gear(1983), Omega 11(3), 228–230, “On a short-coming of Saaty's method of analytic hierarchies”, https://doi.org/10.1016/0305-0483(83)90047-6 (서지와 접근 제한 확인; 전문 not found). James S. Dyer(1990), Management Science 36(3), 249–258, “Remarks on the Analytic Hierarchy Process”, https://doi.org/10.1287/mnsc.36.3.249 ; 전문 https://par.cse.nsysu.edu.tw/resource/paper/2017/170214/Remarks%20on%20the%20Analytic%20Hierarchy%20Process.pdf . Saaty(2008)의 설명 및 상대/절대 평가 접근: https://dl.icdst.org/pdfs/files1/d01ac8dd0d546988ebe32bc21922c195.pdf .

[논쟁] AHP의 계층 합성 및 정규화에서 후보 추가/삭제에 따른 순위 변화가 비판되었다. 선호가 실제로 변한 경우와 계산의 정규화 때문에만 순위가 바뀐 경우를 구분한다. 모든 AHP 변형이 항상 순위 역전을 겪는다는 뜻은 아니다.

[수리적 반례 — 본 보고서 계산] 기준 1의 가중치 0.55, 기준 2의 가중치 0.45. A/B의 기준별 비율이 2:1, 1:2이다.

| 후보 집합 | A의 기준1·2 지역값 | B의 기준1·2 지역값 | 합성 A | 합성 B |
|---|---|---|---:|---:|
| A,B | 2/3, 1/3 | 1/3, 2/3 | 0.5167 | 0.4833 |
| A,B,A' (A와 동일한 복제 대안) | 2/5, 1/4 | 1/5, 2/4 | 0.3325 | 0.3350 |

기존 A/B 비교 비율과 기준 가중치는 변경하지 않았다. 각 지역 행렬은 완전 일관적으로 만들 수 있으므로 낮은 CR도 이런 형태의 순위 역전을 막지 못한다.

[제안] 후보 및 기준의 버전 스냅숏을 남기고 의미상 중복 후보를 제거한다. 기존 A/B 비율을 유지한 채 무관/유사 후보 추가·삭제 테스트를 수행한다. 후보가 바뀌어도 비교할 필요가 있는 점수라면 독립적인 고정 척도 평가를 고려한다. 이전 점수와 현재 점수를 같은 절대 측정치로 그래프에 표시하지 않는다. 모든 순위 역전이 오류라고 자동 판정하지 말고 이유를 기록한다.

### 6.2 앵커링(anchoring)과 주관적 추정

[실증] Magne Jørgensen & Dag I. K. Sjøberg(2004), International Journal of Project Management 22(4), 317–325, https://doi.org/10.1016/S0263-7863(03)00085-1 은 고객 기대 비용이 무관한 정보라고 안내하더라도 개발 노력 추정에 영향을 주었음을 보고한다. 원 논문의 정확한 참가자 수는 이번 확인 범위에서 not found.

Erik Løhre & Magne Jørgensen(2016), Journal of Systems and Software 116, 49–56, https://doi.org/10.1016/j.jss.2015.03.015 ; 저자 기관 전문 https://cms.simula.no/sites/default/files/publications/files/lohre_jorgensen_-_anchors_software_estimation.pdf . 전문 개발자 381명을 포함하는 세 실험에서 앵커 영향이 나타났으며, 수치의 정밀도나 출처 신뢰성을 낮추면 그 영향이 작아질 것이라는 가설은 지지되지 않았다. 따라서 낮은 신뢰도의 수치도 초기에 주어졌다는 이유로 판단에 영향을 줄 수 있다.

[제안] 채팅에 포함된 “이건 단순하니까 1시간이면 되지”와 같은 숫자를 노력 추정 에이전트의 초기 입력에서 제외하되 원문은 증거로 보존한다. 가치 평가와 기술 추정을 독립적으로 실시하고, 첫 추정 제출 후에만 서로의 결과를 비교한다. 사람의 선호 및 실제 자원 예산은 이후 계획 단계에 적용한다. 독립 추정 역할을 분리하더라도 같은 모델과 데이터에서 오류 상관이 남는다는 점을 기록한다. 인간·AI 혼합팀에서 이 절차의 개선 효과 크기: not found.

### 6.3 거짓 정밀도 및 이중계산

[정의/제안] 다음은 명시적으로 방지한다.

- 주관적 1–5 등급을 객관적 비율로 해석하거나 소수점 세 자리 순위를 확정하는 행위.
- 원래 가치/비용이 하나의 근거에서 나온 중복 점수일 때 이를 여러 기준에 넣는 행위.
- 불확실 값에 0, 비용에 임의의 작은 양수를 넣어 비율을 만드는 행위.
- 구현 전 검증 준비를 빼고 비용을 계산하거나, 설계 조각과 상위 요구를 중복 집계하는 행위.
- 비용–가치 점수, CV 점수, AHP 종합점수의 서로 다른 분모를 동일 지표로 병합하는 행위.
- 원래 추정이 불리하다는 이유로 기록을 덮어써 원하는 순위를 만드는 행위.

고정 척도 및 가산성의 한계는 Dyer(1990) https://doi.org/10.1287/mnsc.36.3.249 ; IREB Handbook §4 https://cockpit.ireb.org/media/pages/downloads/cpre-requirements-management-handbook/bb31fbe9d6-1730296784/ireb-cpre-handbook-for-requirements-management-en-v2.1.pdf ; 앵커링 실험 https://doi.org/10.1016/j.jss.2015.03.015 에 근거한다. 이 목록 자체는 본 프로젝트를 위한 제어 정책이다.

### 6.4 필수 요구는 거래할 수 없다

[실무/제안] MoSCoW의 Must 의미와 제약 기반 릴리스 계획을 결합한다. 법적 의무, 안전, 권한, 재현 가능한 채택 판정 등에서 필수 조건은 실제 적용 근거가 확인되어야 한다. 보안 제약을 일반 편익에 포함해 평균하는 방식은 금한다. 절대 조건이 적용되지 않는다고 판정하려면 범위와 권한을 확인한다. 필수 요구 전체가 불가능하면 결과는 “불가능/재계획 필요”이다.

다만 프로젝트가 Must라고 붙인 모든 라벨이 외부 법률 수준으로 비타협적인 것은 아니다. 법적/정책적 적용 여부와 특정 릴리스의 최소 기능은 분리하고, 변경 가능 권한과 이유를 기록한다. 우리 팀의 구체적 법·안전 의무 목록은 제공되지 않아 not found. 출처: DSDM https://www.agilebusiness.org/resource/what-is-moscow-prioritization/ ; IREB RM Handbook §4; Greer & Ruhe https://doi.org/10.1016/j.infsof.2003.07.002 .

## 7. 지식 그래프에 기록하는 의사결정 모델

아래는 표준이 그대로 규정한 RE 우선순위 온톨로지가 아니라 본 시스템의 제안이다. 표준적 기반: W3C RDF 1.1 Concepts (2014) https://www.w3.org/TR/rdf11-concepts/ ; PROV-O(2013) https://www.w3.org/TR/prov-o/ ; SHACL(2017) https://www.w3.org/TR/shacl/ ; SPARQL 1.1 Query(2013) https://www.w3.org/TR/sparql11-query/ ; SKOS(2009) https://www.w3.org/TR/skos-reference/ . 요구–산출물 추적성의 RE 근거는 IREB RM Handbook §6, 위 PDF이다.

### 7.1 TBox/RBox/ABox 및 이름 있는 그래프의 분리

[제안] TBox에 클래스, RBox에 관계 및 방향·제약, ABox에 실제 판단·수치·대안의 버전별 인스턴스를 둔다. RDF 데이터셋의 named graph는 그래프 식별자를 제공하지만 그 자체로 변경 불가능성이나 권한을 보장하지 않는다. 저장소 정책으로 승인 그래프와 작업 그래프의 쓰기 권한을 분리한다.

| 이름 있는 그래프 후보 | 기록 |
|---|---|
| g:schema | 클래스, 속성, 관계 정의, SHACL 검증 규격의 참조 |
| g:glossary | SKOS 개념, 정식 명칭, 별칭, 개념 URI, 용어 버전 |
| g:requirements | 원문 Request, RequirementRevision, 목표와 수용 기준, 의존성 증거 |
| g:evaluations | 비교 판단, 배점, 노력·위험 추정, 계산 결과, 입력 버전 |
| g:decisions | 후보 조합, 인간 선택/거절, tie-break, 정책 버전 |
| g:execution | 설계 조각, 체크 항목, 변경 커밋, 실행 환경, 시험 결과 |
| g:adoption | 독립 검토·승인·보류 및 예외 승인, 다음 재평가 조건 |

실제 RBox 구현 이름과 기존 용어집 구조는 조사하지 않았으므로 배치/명명은 마이그레이션 전에 검토할 필요가 있다.

### 7.2 최소 클래스와 관계(후보)

| 클래스 | 필수 데이터·관계 |
|---|---|
| Request | sourceUri, 원문, 기록 시점 |
| RequirementRevision | stableId, version, derivedFrom Request, supports Goal, acceptanceCriterion, scope |
| Goal / Criterion | glossaryConcept, 평가 방향, 단위, 척도, 기준점, 기간 |
| Constraint | appliesTo, sourceEvidence, rule, mandatoryType, verificationProcedure |
| DependencyAssertion | fromRequirement, toRequirement, type, evidence, status, appliesToScope |
| Estimate | subjectRevision, criterion, rawValue 또는 unknownReason, unit, interval, method, agent, evidence |
| Comparison | criterion, leftRevision, rightRevision, judgment, explanation, agent, time |
| Ballot | criterion, candidateSet, pointBudget, allocation, decisionOwner |
| PrioritizationRun | candidateSetVersion, policyVersion, criterionWeights, budget, inputSnapshotHash, calculationMethodVersion, scenarios |
| Alternative | selectedRequirementRevision들, effortByResource, objectiveByScenario, feasibility, rejectedReason |
| ScoreExplanation | contributions, raw inputs, denominator, formulaId, normalizationSet, uncertainty |
| Decision | considers Alternative들, selects 또는 defers, rationale, tieBreak, approver, approvalTime |
| DesignPiece / ChecklistItem / CodeChange / TestRun | trace edges, 버전, commit/hash, 환경, 검증된 결과 |
| AdoptionVerdict | decision, evidenceBundle, author, reviewer, approver, result, reason |

관계는 술어의 의미로 구분한다: derivedFrom, supports, requires, conflictsWith, evaluates, considers, selects, implements, verifiedBy, evidenceFor, adoptedBy 등. 필수 경로를 문자열 검색으로 유추하지 않는다. PROV-O의 prov:Entity, prov:Activity, prov:Agent, prov:wasDerivedFrom, prov:wasGeneratedBy, prov:used, prov:wasAssociatedWith를 재사용할 수 있다. 도메인 특화 술어는 자체 스키마에 매핑한다. 근거: https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/skos-reference/ .

### 7.3 결정준비 기록 템플릿

[제안] 아래는 한 개의 의사결정 패킷 예시. ID와 수치는 가상이다. score/rank와 실제 의사결정을 독립 필드로 유지한다.

~~~yaml
decisionPacket:
  id: PRIO-EXAMPLE-001
  status: readyForHuman
  objective: 선택된 릴리스 범위의 검증 가능 가치 최대화
  horizon: release-example
  candidateSetVersion: set-example-v1
  policyVersion: prioritization-v1-example
  inputSnapshotHash: null # 실제 계산 시 채워야 함; 이 예제에서는 미계산
  references:
    - https://doi.org/10.1109/52.605933
    - https://doi.org/10.1016/j.infsof.2003.07.002
  requiredConstraints:
    - requirementRevision: M-v1
      rule: mustSelect
      evidenceRef: policy-example
  budget:
    effortUnits: 7
  evaluation:
    method: constraint-enumeration-v1
    criteriaVersion: example-criteria-v1
    valueUnit: preference-point
    effortUnit: effort-unit
    unknownPolicy: blockOrInvestigate
  candidates:
    - {id: M-v1, class: Must, effort: 2, objective: excludedConstant}
    - {id: A-v1, class: Should, effort: 2, value: 6}
    - {id: B-v1, class: Should, effort: 3, value: 12, requires: A-v1}
    - {id: C-v1, class: Should, effort: 3, value: 9}
    - {id: D-v1, class: Could, effort: 1, value: 2}
  alternatives:
    - id: alt1
      selection: [M-v1, A-v1, B-v1]
      effort: 7
      value: 18
      feasibility: feasible
      explanation: A의 6점과 B의 12점, M은 공통 필수
    - id: alt2
      selection: [M-v1, A-v1, C-v1]
      effort: 7
      value: 15
      feasibility: feasible
      explanation: A의 6점과 C의 9점
    - id: alt3
      selection: [M-v1, B-v1, D-v1]
      effort: 6
      value: 14
      feasibility: infeasible
      rejectionReason: required A-v1 missing
    - id: hold
      selection: []
      feasibility: infeasibleForRelease
      rejectionReason: M-v1 required
      disposition: deferRelease
  sensitivity:
    - {scenario: B effort 4, alt1: infeasible, alt2: feasible}
    - {scenario: B value 9, alt1: 15, alt2: 15}
  finalDecision:
    selectedAlternative: null
    tieBreak: null
    humanApprover: null
    rationale: null
    state: awaitingHuman
  adoption:
    state: notYetEvaluated
    evidenceBundle: null
~~~

readyForHuman은 실제 환경에서는 해시 및 필수 증거가 검증된 경우에만 부여한다. 위 예제의 null은 예시의 미작성 영역을 드러내기 위한 것이므로 실제 검증기에 넣으면 incomplete가 되어야 한다. 에이전트는 사용자의 서명이나 승인 근거를 생성할 수 없다.

### 7.4 약한 에이전트도 실행할 수 있는 결정 규칙

[제안] 각 단계는 입력·출력·상태와 실패 조건을 기계 검증한다.

| 단계 | 기계 규칙 | 실패 상태 |
|---|---|---|
| 1. 정제 | 원문→요구 버전→목표·수용 기준의 지정 경로 존재 | needsClarification |
| 2. 기준 고정 | 용어 URI, 단위, 범위, 버전, 평가 기준의 방향 존재 | missingDefinition |
| 3. 필수 분류 | Must의 근거, 적용 범위, 최소 제공 조건 확인 | mandatoryUnverified |
| 4. 평가 | 원자료와 산출식, 입력 후보 집합, 평가자, 단위·범위 유효성 | missingEvidence/invalidInput |
| 5. 조합 | 모든 적용 필수 제약, 의존성, 예산을 만족 | infeasible |
| 6. 민감도 | 동일 계산 버전으로 정의된 시나리오 재실행; 역전/불가능 보고 | fragile/needsInvestigation |
| 7. 결정 | 인간 권한, 대안 선택/거절 이유, 입력 스냅숏 고정 | awaitingHuman |
| 8. 실행 | 계획→설계 조각→변경→시험 추적 경로 생성 | traceGap |
| 9. 채택 | 독립 검토, 필수 시험과 실제 커밋의 일치 확인 | adoptionBlocked |

최종 선택 이유는 예를 들어 ‘위험의 상한’, ‘외부 납기’, ‘입력 부족으로 조사 먼저’, ‘가치 동점에서 가역성’과 같은 구조화된 이유 코드와 자연어로 남긴다. 점수 1위와 다른 선택은 허용할 수 있지만 절대 제약 위반은 허용하지 않는다. 작업을 만든 에이전트와 채택 검토자는 달라야 하며 사람 최종 승인 권한은 별도로 검증한다. 동일 권한 주체가 ID만 바꿔 self-approval을 하는 경우도 막도록 실제 principal ID를 사용한다. 독립 검토자의 존재와 독립성 규칙은 프로젝트 요구에서 도출한 것이며 PROV-O 자체가 강제하는 규정은 아니다.

### 7.5 경로 검사 및 완결성

[제안] SPARQL property path를 이용한 의존성 폐쇄 예시(실제 URI로 매핑해야 한다):

~~~sparql
PREFIX ex: <https://example.invalid/re#>
SELECT DISTINCT ?selected ?prerequisite
WHERE {
  GRAPH ex:requirements {
    ?selected ex:requires+ ?prerequisite .
  }
  GRAPH ex:decisions {
    ex:alt1 ex:selects ?selected .
  }
  FILTER NOT EXISTS {
    GRAPH ex:decisions { ex:alt1 ex:selects ?prerequisite }
  }
  FILTER NOT EXISTS {
    GRAPH ex:adoption {
      ?prerequisite ex:verifiedFor ex:baseline .
    }
  }
}
~~~

양의 길이 requires+는 선언된 간선만 따라간다. 실제 운영에서는 이번 범위에서 검증된 hard dependency만 있는 그래프/뷰를 사용하고, 결과가 0개라는 사실은 등록된 경로에 대한 검사 통과일 뿐 미등록 의존성이 없다는 증명이 아니다. 그래프 스냅숏 및 baseline 버전을 쿼리 조건에 포함하고, 변경 커밋/시험 버전이 다르면 stale 처리한다. SPARQL의 표준 문법 근거: https://www.w3.org/TR/sparql11-query/ .

SHACL Core의 minCount/maxCount, datatype, class, nodeKind 등을 사용해 필수 필드와 데이터 타입을 검사하고, 다중 그래프·권한·선행 폐쇄 등 복합 규칙은 SPARQL/애플리케이션 검증기로 실행한다. SHACL은 스키마에 알려진 제약의 충족 여부를 검사할 수 있지만 기록된 사실의 진위를 증명하지 않는다. 출처: https://www.w3.org/TR/shacl/ .

완결성 지표는 문서 길이가 아니다. $F_{req}$는 해당 의사결정에서 정책이 요구하는 필드/관계 인스턴스 집합, $F_{ok}$는 실제로 근거 및 검증 기준을 충족한 그 부분집합이다.

$$
Coverage_{\mathrm{required}}=|F_{ok}|/|F_{req}|.
$$

$F_{req}$가 비어 있으면 분모 0을 notApplicable로 기록하고 정책 오류 여부를 확인한다. 단순 null이나 unknown은 완료로 세지 않는다. 적용되지 않는 필드는 승인된 사유와 함께 분모에서 제외한다. 알려진 사실의 집합 $K$를 독립적 증거/기존 그래프에서 고정하고 그 중 적절한 위치에 근거와 함께 기록된 사실 집합 $K_{recorded}$에 대해 $Coverage_{\mathrm{known}}=|K_{recorded}\cap K|/|K|$를 별도 계산한다. 이 두 비율은 기록 완결성 지표이지 내용의 진실성이나 아직 발견하지 못한 요구의 완전성 점수가 아니다. 지표와 규칙은 본 프로젝트 제안이다.

## 8. 운영 검증 계획 및 채택 판단

[제안] 동일 요청 집합과 같은 정보 스냅숏으로 세 가지 평가 절차(분류만, CV+비용–가치, 제약 모형+민감도)를 비교한다. 결선에서 필요한 경우 AHP를 추가한다. 과거 결정을 그대로 모방하는 것과 실제 성과를 개선하는 것은 분리한다. 가능한 경우 방법 이름/점수 순서를 숨긴 사후 비교를 실시하고 시나리오별 결과를 기록한다. 단일 최종 결정권자의 여러 평가를 여러 사람의 독립 표본처럼 세지 않는다. 이 설계는 Karlsson et al.(2007)의 반복측정·블라인드 사후평가 및 추정 연구에서 영감을 얻은 제안이다. https://www.wohlin.eu/emse07.pdf ; https://www.sciencedirect.com/science/article/pii/S0164121202001565 .

| 측정 항목 | 우리 시스템 지표 정의 |
|---|---|
| 인간 결정 노력 | 패킷 검토 시작부터 인간 결정까지의 활성 검토 시간(분); 대기시간 별도 |
| 평가 비용 | 추정·그래프 조회·최적화에 사용한 실제 에이전트 시간/토큰/비용; 단위별 |
| 요구 순위 일치 | 동점 없는 동일 후보 집합의 두 순위에서 $\tau=(C-D)/(n(n-1)/2)$; C는 일치 순서 쌍, D는 불일치 쌍. 동점은 별도 규약 또는 Kendall tau-b 사용 |
| 선택 안정성 | 두 가능 시나리오의 선택 집합 $S_a,S_b$에 대해 $J=|S_a\cap S_b|/|S_a\cup S_b|$; 공집합/공집합은 별도 상태 |
| 필수 위반 | 선택 조합 중 적용 필수 조건을 위반한 사례 수 / 검사한 선택 조합 수 |
| 노력 추정 오차 | 동일 자원단위·완료 조건에서 $\mathrm{MAE}=\sum_i|E_i^{actual}-E_i^{estimate}|/n$ |
| 판정 번복 | 승인 이후 새 증거로 뒤집힌 결정 수 / 추적 기간 내 승인된 결정 수; 정책/범위 변경 별도 |
| 결과 만족 | 사후 동일 질문에 대한 인간 선호·이유, 실제 목표 달성 지표 별도 |
| 기록 완결성 | §7.5의 두 coverage 및 누락 유형별 수 |
| 채택 독립성 | 승인 주체와 작업 작성자 동일 여부 또는 독립 검토 결여 건수 |

각 지표의 분모 0은 notApplicable, 데이터 미수집은 unknown이다. 모두 이 프로젝트용 운영 정의이며 측정 결과는 아직 not found. 고정 합격 숫자는 제안하지 않는다. 단, 절대 제약 위반은 선택 가능한 후보에서 0건이어야 한다는 설계 불변조건을 적용한다. 변경 전후 비용을 평가할 때 선택한 요구 집합이 달라져 실제 난이도가 바뀌는 점을 기록하고, 작은 표본에서 통계적 우월성을 주장하지 않는다.

## 9. 출처 목록과 확인 범위

| ID | 저자·연도·출처 | URL | 확인 범위 |
|---|---|---|---|
| S01 | Karlsson & Ryan, 1997, IEEE Software 14(5), 67–74 | https://ieeexplore.ieee.org/document/605933/ ; https://homepages.uc.edu/~niunn/courses/RE-refs/AHP-SW97.pdf | PDF 텍스트 원문, 사례 및 CI/CR |
| S02 | Karlsson, Wohlin & Regnell, 1998, Information and Software Technology 39(14–15), 939–947 | https://www.lunduniversity.lu.se/publication/5876962c-9247-4cce-a838-39a02a783e77 ; https://wohlin.eu/ist98-1.pdf | 서지 및 전문 표 |
| S03 | Saaty, 2008, International Journal of Services Sciences 1(1), 83–98 | https://www.inderscience.com/offer.php?id=17590 ; https://dl.icdst.org/pdfs/files1/d01ac8dd0d546988ebe32bc21922c195.pdf | 저자 원문 |
| S04 | Karlsson, Thelin, Regnell, Berander & Wohlin, 2007, Empirical Software Engineering 12, 3–33 | https://doi.org/10.1007/s10664-006-7240-4 ; https://www.wohlin.eu/emse07.pdf | 두 실험의 설계·표·결과 |
| S05 | Berander & Jönsson, 2006, IJSEKE 16(6), 819–850; Berander, 2007, BTH 박사논문 | https://doi.org/10.1142/S0218194006003026 ; https://bth.diva-portal.org/smash/get/diva2%3A837070/FULLTEXT01.pdf | 저자 학위논문 Ch.6, 계산 방법 |
| S06 | Scheibmayr, Hildenbrand & Geisser, 2009, AMCIS 735 | https://aisel.aisnet.org/amcis2009/735/ | 공식 초록, 전문 not found |
| S07 | Carlshamre et al., 2001, IEEE International Symposium on Requirements Engineering | https://doi.org/10.1109/ISRE.2001.948547 ; https://www.academia.edu/15816277/An_Industrial_Survey_of_Requirements_Interdependencies_in_Software_Product_Release_Plannin | 검색 노출 초록/본문, 직접 열기 오류 |
| S08 | Greer & Ruhe, 2004, Information and Software Technology 46(4), 243–253 | https://doi.org/10.1016/j.infsof.2003.07.002 ; https://citeseerx.ist.psu.edu/document?doi=39b60d321c1d1668fb73ed2579d3aecd143461ef&repid=rep1&type=pdf | 원문 텍스트 |
| S09 | Bühne & Herrmann, 2024, IREB Requirements Management Handbook v2.1.0 | https://cpre.ireb.org/en/downloads-and-resources/downloads ; https://cockpit.ireb.org/media/pages/downloads/cpre-requirements-management-handbook/bb31fbe9d6-1730296784/ireb-cpre-handbook-for-requirements-management-en-v2.1.pdf | 기관 PDF §4, §6 |
| S10 | Agile Business Consortium, DSDM MoSCoW 공식 가이드 | https://www.agilebusiness.org/resource/what-is-moscow-prioritization/ | 공식 웹페이지 |
| S11 | Bukhsh, Bukhsh & Daneva, 2020, Computer Standards & Interfaces 69, 103389 | https://doi.org/10.1016/j.csi.2019.103389 ; https://ris.utwente.nl/ws/portalfiles/portal/264086919/Bukhsh_2020_A_systematic_literature_review_on_r.pdf | SLR 전문/초록 |
| S12 | Belton & Gear, 1983, Omega 11(3), 228–230 | https://doi.org/10.1016/0305-0483(83)90047-6 | 서지; 전문 not found |
| S13 | Dyer, 1990, Management Science 36(3), 249–258 | https://doi.org/10.1287/mnsc.36.3.249 ; https://par.cse.nsysu.edu.tw/resource/paper/2017/170214/Remarks%20on%20the%20Analytic%20Hierarchy%20Process.pdf | 비판 논문 원문 |
| S14 | Jørgensen & Sjøberg, 2004, International Journal of Project Management 22(4), 317–325 | https://doi.org/10.1016/S0263-7863(03)00085-1 | 출판사 초록 |
| S15 | Løhre & Jørgensen, 2016, Journal of Systems and Software 116, 49–56 | https://doi.org/10.1016/j.jss.2015.03.015 ; https://cms.simula.no/sites/default/files/publications/files/lohre_jorgensen_-_anchors_software_estimation.pdf | 저자 기관 전문 및 초록 |
| S16 | Jørgensen, 2004, Journal of Systems and Software, 전문가 노력 추정 검토 | https://www.sciencedirect.com/science/article/pii/S0164121202001565 | 출판사 노출 초록/요약 |
| S17 | W3C, RDF 1.1 Concepts (2014), PROV-O (2013), SHACL (2017), SPARQL 1.1 Query (2013), SKOS (2009) | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/skos-reference/ | 공식 표준 문서 |

## 10. 최종 권고와 출처 대응표

최종 선택: 우리 시스템의 기본 우선순위 서비스는 단일 점수 산출기가 아니라 **필수 제약이 분리되고 증거가 버전 고정된 의사결정 패킷 생성기**로 설계한다. 실제 가중치·자원 예산·승인 규칙을 미리 확정한 것으로 간주하지 않으며, 현재 자료로는 AI 중심 단일 인간 개발팀에 대한 직접적인 정량 비교 근거가 not found이다. 이하 권고는 적용 후보이며 채택 판정은 프로젝트 소유자에게 남긴다.

| 번호 | 우리 프로젝트에서 변경할 것 | 채택 제안 및 한계 | 지원 출처 URL |
|---|---|---|---|
| R016-01 | 발언에서 바로 우선순위를 산출하지 않음 | 요구 버전·목표·시험 가능 조건을 먼저 검증 | https://homepages.uc.edu/~niunn/courses/RE-refs/AHP-SW97.pdf ; https://cpre.ireb.org/en/downloads-and-resources/downloads |
| R016-02 | 비타협 조건을 점수에서 분리 | 절대 제약 + 릴리스 Must/S/C/W; 예산 불가 시 재계획 | https://www.agilebusiness.org/resource/what-is-moscow-prioritization/ ; https://doi.org/10.1016/j.infsof.2003.07.002 |
| R016-03 | CV를 기본 선호 수집 수단으로 채택 후보화 | 1인 100점 배분 및 기준별 관측 근거; 객관적 비율로 과해석 금지 | https://doi.org/10.1142/S0218194006003026 ; https://aisel.aisnet.org/amcis2009/735/ |
| R016-04 | AHP의 역할 제한 | 소수의 경쟁 기준 또는 결선 후보; 행렬 원본·CR·비교수 보존 | https://www.inderscience.com/offer.php?id=17590 ; https://wohlin.eu/ist98-1.pdf ; https://www.wohlin.eu/emse07.pdf |
| R016-05 | 비용과 가치의 독립 추정 | 정규화 전후 값·분모·노력의 전체 작업 범위; 순위만으로 선택 금지 | https://ieeexplore.ieee.org/document/605933/ ; https://www.sciencedirect.com/science/article/pii/S0164121202001565 |
| R016-06 | 실제 그래프 간선 기반의 후보 조합 | requires 폐쇄, 자원 제한, 충돌, 결합 가치 및 실행 순서 | https://doi.org/10.1109/ISRE.2001.948547 ; https://doi.org/10.1016/j.infsof.2003.07.002 ; https://www.w3.org/TR/sparql11-query/ |
| R016-07 | 순위 역전·가중치·노력 민감도 | 후보 스냅숏, 값 범위, 교차점, 대안별 강건성 및 인간 tie-break | https://doi.org/10.1016/0305-0483(83)90047-6 ; https://doi.org/10.1287/mnsc.36.3.249 ; https://doi.org/10.1016/j.infsof.2003.07.002 |
| R016-08 | 앵커링과 자기정당화 방지 | 초기 노력 추정 독립화, 불필요한 숫자 차단, 변경 전후 기록 | https://doi.org/10.1016/S0263-7863(03)00085-1 ; https://doi.org/10.1016/j.jss.2015.03.015 |
| R016-09 | 그래프 결정 패킷, 용어 통일, 증거 버전 | PROV-O·SKOS 기반 식별자 및 실제 경로; 결정과 채택 분리 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/rdf11-concepts/ |
| R016-10 | 자동 완결성 및 독립 채택 게이트 | SHACL/경로 검사, 필수 필드 근거, 사람 승인; 자체 승인 분리는 프로젝트 정책 | https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://cpre.ireb.org/en/downloads-and-resources/downloads |
| R016-11 | 실제 사례에서 성과 검증 | 수작업/도구 지원을 구별하고 정확도·시간·실제 성과를 분리; 직접 실증 not found | https://www.wohlin.eu/emse07.pdf ; https://doi.org/10.1016/j.csi.2019.103389 |
