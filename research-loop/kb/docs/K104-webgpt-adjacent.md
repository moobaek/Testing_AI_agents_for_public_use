---
id: K104-webgpt-adjacent
question_id: K104
domain: knowledge-retrieval
source: webgpt-adjacent
title: 문장별 인용이 실제 주장을 뒷받침하는지 평가
origin: platform_all/factory_automation_mvp_web/claude/dev-assistant-answer-terms-verdicts-20261125.md — 답·출처·문장 검산을 구분하는 설계
---
# K104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K104 이웃 분야 연구 보고서 — 인용을 넘어 판정 가능한 근거를 만드는 방법

조사일: 2026-11-29 (KST). 조사 기간은 주로 2021–2026년이다. 대상은 한영 연구 도서관의 질문별 복수 보고서, 버전이 있는 시뮬레이션 의사결정 그래프, 그리고 사람이 독립적으로 판정하는 질의–문서 및 주장–근거 정답지다.

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K104/webgpt.md (읽은 blob SHA: 8f1ce1244b8abfd8edc8b3ed5deb348086f201ca)를 먼저 조회했다. 기존 문서의 AIS, ALCE, FActScore, CiteEval, 일반 인용 recall/precision, PROV-O, SKOS, FEVER, SciFact 원판, XOR-AttriQA 등은 재설명하지 않는다. 본 보고서는 금융, 의료, 법률, 과학 수치 검증, 모델·시뮬레이션 신뢰성, 통계적 위험 제어에서 가져올 **추가 설계와 검증 근거**에 한정한다.

조사 방법: 일반 웹 검색 및 출판사, 학회, 공공기관, 저자 데이터 설명서 확인. Deep Research 미사용. 아래의 [확립]은 해당 문헌/표준의 실제 내용 또는 그 연구 조건에서 관찰된 결과, [관행]은 해당 분야에서 명문화되거나 사용되는 방법, [제안]은 이를 K104에 전이한 미검증 설계, [미확립]은 일반화가 확인되지 않은 주장이다. 실제 내부 qrel, 독립 사람 정답지, 모델 예측 로그에는 접근하지 않았으므로 사내 성능 수치는 **not found**. 숫자가 있는 예시는 공개 결과 재계산 또는 가상 검산으로 명시한다.

## 0. 핵심 결론 — 검색 적중에서 판정급 근거로

가장 직접적인 최근 이웃 분야 근거는 Park et al. (2026, FinNLP)의 금융 사실 검증이다. 150개 금융 주장과 전문가 감사 750쌍을 조사한 결과, 관련성 있는 근거 중 66.5%는 판정에 충분하지 않았으며, 주장 수준에서 충분 근거를 확보한 비율은 관련 근거 확보율보다 40.0 퍼센트포인트 낮았다. 동일 후보 풀과 검증기를 고정해 비교했는데 충분성에 맞춘 학습이 두 재순위 모델 중 하나에서는 유리했고 다른 하나에서는 명확하지 않았다. 이는 관련 문서 검색과 판정 가능한 근거 찾기를 따로 평가할 직접적 이유다. 단, 논문 초록과 학회 서지의 확인 결과이며 원문 PDF 접근은 실패했다. https://aclanthology.org/2026.finnlp-1.32/

이 결과를 프로젝트에 그대로 숫자로 적용할 수는 없다. 그러나 다음 구조적 변경을 시험할 가치가 높다.

| 분야 | 실제로 다루는 문제 | K104의 추가 설계 |
|---|---|---|
| 금융 검증 | 관련성, 기간 유효성, 충분성의 차이 | 관련도 점수와 판정급 근거 확보율을 분리 |
| 임상 근거평가 | 대상/개입/비교/결과/기간과 근거 확실성 | 측정 조건을 보존한 주장, 별도 근거 품질 축 |
| 계약·판례 | 예외, 정의, 복수 조항, 유효 범위 | 조건·예외를 함께 읽는 규칙 검증, 문단 정답지 |
| 과학·경제 시계열 | 범위가 다른 연구, 모순, 시간 구간, 표·그래프 | 조건 한정 지지, 계산 증명서, 시계열 구간 정답지 |
| 항공우주 모델·시뮬레이션 | 목적별 모델 신뢰성과 승인 기준 | 출처 지지와 모델 검증·채택을 별도 상태로 관리 |
| 통계/ML | 자동 판정의 오류 위험과 보류 비용 | 오류율-처리율의 관계를 계측하고 봉인 자료로 보정 |

위 표의 전이 근거: https://aclanthology.org/2026.finnlp-1.32/ ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14 ; https://stanfordnlp.github.io/contract-nli/ ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html

**[제안] 인용 평가기를 결정 그래프의 채택 판정기로 사용하지 않는다.** 인용이 정확하다는 것은 출처가 주장하는 바가 맞게 전달됐다는 뜻이지, 그 출처의 실험 설계가 타당하거나 결정이 현재 조건에서 승인됐음을 보증하지 않는다. 이 구분은 금융의 판정급 근거, 의료의 근거 확실성 평가, NASA의 모델 사용 목적별 신뢰성 평가와 호환된다.

## 1. (a) 관측 단위와 결정 시점 정보: 각 분야에서 빌려올 정의

### 1.1 의료의 PICOT을 공장·물류에 대응시킨다

[관행] Cochrane Handbook v6.5 (2024), Schünemann, Higgins, Vist, Glasziou, Akl, Skoetz, Guyatt, Ch.14는 결과별 근거 확실성을 평가한다. 의료에서 환자군·개입·비교·결과가 질의 범위와 다른 경우 간접성(indirectness)을 고려한다. Zhang et al. (2025, Scientific Data)의 CliniFact는 임상시험 등록 정보에 결과 측정 기간을 결합한 PICOT 유형의 주장을 구축했다. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14 ; https://www.nature.com/articles/s41597-025-04417-x

[제안] 의료의 환자군을 공장/판/제품/시나리오, 개입을 정책 또는 레버로 바꾼다. 이름은 의료의 약어를 내부에 강제하지 않는다.

| 구성 | 의미 및 단위 | 가상 오류 |
|---|---|---|
| P | 판 ID, 제품/설비, 시나리오, 대상 시드 모집단 | 다른 판의 결과를 전용 |
| I | 개입 규칙과 파라미터, 코드 버전 | 같은 이름의 이전 구현 |
| C | 기준 정책, 비교 방식, 동일 시드 여부 | 서로 다른 기준선 |
| O | 결과 항목, 수치, 단위, 집계 분모, 불확실성 | %와 pp, 평균과 모든 시드 혼동 |
| T | 물리시간 구간, 실험 종료 조건, 자료 공개·승인·효력 시점 | 후속 결과를 당시 결정 근거로 사용 |
| S | 주장 유형 및 상태: 제안/측정/재판정/채택/기각/미해결 | 측정을 채택으로 승격 |
| X | 환경 경계 및 예외, 예: 도크 제한, 가동 상태 | 예외가 적용되는 경우까지 일반화 |

주장 c를 튜플 c=(P,I,C,O,T,S,X,Q)로 저장한다. Q는 양화사(평균, 하나라도, 모든, 특정 하위집단 등)다. 각 슬롯은 주장에 실질적으로 필요할 때만 요구한다. 필드가 비어 있다는 이유로 임의의 모든 경우에 적용된다고 해석하지 않는다.

근거의 관측 단위는 e=(문헌ID, 버전, 구간ID, 원자료 참조, 공개시각, 수집시각, 효력구간, 언어)로 한다. 구간은 텍스트 문장뿐 아니라 표 셀·머리글·각주·차트 구간·시뮬레이션 결정 노드·경로를 포함할 수 있다. 비교 기준은 원자료의 실제 조건과 해당 인용 시점에 이용할 수 있었던 스냅숏이다. 이는 PICOT과 시계열 구간 주석을 전이한 제안이다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11739414/ ; https://aclanthology.org/2025.emnlp-main.1519/

### 1.2 검색 적격성, 의미 지지, 결정 가능성을 다른 관측으로 둔다

| 독립 관측 | 관측 단위 | 판정자에게 제공하는 정보 | 무엇을 정답으로 하지 않는가 |
|---|---|---|---|
| 검색 qrel | 질의 q × 문서버전 d | 질의의 의도, 기준 시점, 원문 | 생성 모델이 선택한 인용을 정답으로 사용하지 않음 |
| 근거 쌍 | 원자 주장 c × 구간 e | 주장, 원문 및 필요한 문맥, 동일한 시점 계약 | 검색 순위나 모델의 자신감 |
| 공동 지지 | c × 근거 집합 E | 서로 연결되는 구간, 동일 대상/버전, 계산 입력 | 여러 관련 문단이 있다는 사실 |
| 근거 품질 | c × 연구 또는 실험 설계 | 방법·조건·표본·불확실성 | 문장의 단순 함의 여부 |
| 결정 권한 | c × 결정 그래프 스냅숏 | 승인 기록, 적용 범위, 예외, 폐기/대체 관계 | 보고서에서 제안했다고 채택으로 취급 |

[확립] COLIEE 2025 법률 경진대회는 판례 검색(Task 1), 판례 구간 함의(Task 2), 법조문 검색(Task 3), 법조문 기반 참/거짓 판정(Task 4)을 별개의 과제로 설계했다. Goebel, Kano, Kim, Kwan, Rabelo, Satoh, Yamada, Yoshioka (2026), The Review of Socionetwork Strategies 20, 183–213. https://link.springer.com/article/10.1007/s12626-026-00199-9

[제안] 금융 근거 정의를 참고해 다음 조건을 명시적으로 결합한다. 이 식은 Park et al. 논문의 원문 공식이 아니라 본 도서관의 제안이다.

$$
D(c,E,t)=\mathbf{1}[J_{\rm support}(c,E)=E]\,
\mathbf{1}[A(E,t)=1]\,
\mathbf{1}[M(c,E)=1]\,
\mathbf{1}[V(c,E,t)=1].
$$

D는 엄격한 판정급 **지지**(0/1), J_support의 E는 완전 지지 레이블(근거 집합 E와 기호의 의미가 다르다), A는 접근/이용 가능성, M은 대상·측정 조건·단위 일치, V는 버전·효력·결정 시점 적격 여부다. 각각 무차원 지시함수다. 하나라도 확인되지 않으면 자동 채택에 사용할 D를 1로 하지 않고 원인 레이블을 보관한다. 반박에 대해서도 동일한 적격성 검사를 수행하되 support를 contradiction으로 바꾼 별도 D_minus를 기록한다. 서로 적격한 지지와 반박이 모두 있으면 충돌, 출처를 못 찾았으면 불충분이며, 둘을 혼동하지 않는다.

여기서 판정급 지지는 **근거 품질과 별도**다. Park et al.의 정의는 출처 신뢰성까지 포함하지만 K104에서는 의미 지지의 오류와 출처 품질 오류를 구분하기 위해 분리한다. 예를 들어 원문이 실제로 주장한 수치는 맞게 인용되었지만 검증되지 않은 실험에서 나온 것이라면 D=1이어도 승인 불가일 수 있다. https://aclanthology.org/2026.finnlp-1.32/ ; https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14

### 1.3 시간 계약: 현행, 당시, 회고가 다른 문제

[확립] COLIEE 2025의 일본 법령 과제는 일본어·영어 데이터를 제공하고 시험 문제 공개 전 모델의 출시 시점을 제한하여 오염을 줄이는 규칙을 도입했다. https://pmc.ncbi.nlm.nih.gov/articles/PMC13095985/

[제안] 그래프에서 시점 t의 결정에 허용하는 자료는 다음과 같다.

$$
\mathcal E_t=\{e: t_{\rm observed}(e)\le t,\ 
 t_{\rm accessible}(e)\le t,\ 
 t_{\rm from}(e)\le t<t_{\rm to}(e)\}.
$$

시각은 동일 시간대의 timestamp, 종료 시점은 배타적이다. t_observed는 최초 자료 수집 또는 결과 관측 시점, t_accessible은 시스템에서 실제 이용 가능했던 시점, [t_from,t_to)는 해당 규칙의 효력 구간이다. 과거 실험의 관측 결과는 규칙 효력과 다르게 영구적으로 역사 자료일 수 있으므로 이 경우 효력 필드를 실험 적용 버전으로 해석한다. 현재 효력이 없는 자료도 역사 질의에는 관련성이 있다. 회고 모드에서는 사후 자료를 허용하지만 사후임을 표시한다. 원본에 이력이 없으면 not found로 남기고 사후 복원과 실제 당시 정보를 혼합하지 않는다.

법률에서의 출시일 제한을 지식 그래프 및 언어 모델 전체의 역사적 지식 통제로 오해해서는 안 된다. 실제 당시 모델 가중치와 사전학습 자료까지 동결했는지는 별도 검증 사항이다.

## 2. (b) 원자 주장, 부분 지지, 모순, 미인용 — 분야별 방법과 수식

### 2.1 과학: 특정 조건의 지지와 일반 주장의 지지를 구분

Wadden, Lo, Kuehl, Cohan, Beltagy, Wang, Hajishirzi (2022, Findings of EMNLP), SciFact-Open은 원판의 제한된 코퍼스를 50만 초록 규모로 확장하고 4개 모델의 상위 후보를 모아 사람에게 판정하도록 했다. 검증한 206개 주장-초록 쌍 중 91개(44%)의 구체성 수준이 맞지 않았다(Table 4). 그중 근거가 더 좁은 경우 53개, 더 넓은 경우 18개, 가까운 다른 주제를 다룬 경우 20개였다. 81개의 복수 근거 보유 주장 가운데 16개에는 지지·반박 양쪽 근거가 있었다. https://aclanthology.org/2022.findings-emnlp.347.pdf

[제안] 범위 집합 C_c를 주장이 적용된다고 선언하는 조건의 집합, C_e를 근거가 실제로 다루는 조건 집합으로 놓는다.

- 전칭 주장: 근거 집합이 동일 측정 정의와 관계를 함의하는 범위에서 C_c가 그 합집합에 포함되어야 한다. C_e가 C_c의 엄격한 부분집합이면 부분 지지 또는 범위 불일치다.
- 존재 주장: 조건 교집합 내의 실제 지지 사례 한 건이 존재하면 성립할 수 있다. 단 그 사례의 대상과 값이 주장의 정의를 만족해야 한다.
- 평균 주장: 단순 집합 포함 여부로 충분하지 않다. 원래 모집단, 가중치, 표본 구성, 통계량의 정의가 필요하다.
- 일반 조건 R이 동일하더라도 그 조건 밖 사례를 반박으로 세지 않는다. 반박은 같은 조건에서 주장과 양립할 수 없는 결과인 경우로 한정한다.

이 규칙들은 위 SciFact-Open의 specificity 오류를 내부의 조건·시드·판 문제로 전이한 것이다. 구체적 하위 사례가 관찰되지 않은 판 전체의 결과를 논리적으로 결정하지 않으며, 서로 다른 모집단 결과는 동시에 참일 수 있다.

부분 지지 진단을 위해 원자 주장의 필수 슬롯을 K(c), 근거가 실제 지지한 슬롯을 K_s(c,E)라 하면

$$
p_{\rm slots}(c,E)=\frac{\sum_{k\in K_s(c,E)} w_k}{\sum_{k\in K(c)} w_k},
\quad w_k>0.
$$

w_k는 사전에 정한 무차원 가중치다. 점수 범위는 0–1. 슬롯이 전부 일치하더라도 서로 다른 실험의 수치와 조건을 잘못 이어붙이는 경우가 있으므로 p_slots=1은 충분 지지의 필요조건일 수 있으나 일반적 충분조건은 아니다. 필수 관계와 양화사를 함께 확인한다. 가중치는 품질 진단용이며 기존 엄격 인용 완전성의 분자에는 부분 지지를 넣지 않는다. 검증된 범용 가중치는 not found.

### 2.2 법률: 예외가 있는 규칙은 짧은 단일 문단 NLI로 해결되지 않는다

Koreeda & Manning (2021, Findings of EMNLP), ContractNLI는 607개 NDA와 17개 고정 가설을 제공한다. 문서 수준의 지지/반박/미언급 판정과 불연속 근거 구간의 선택을 함께 다룬다. 특히 예외에 의한 부정이 어렵고, 근거 구간이 최대 9개인 사례도 보고되었다. 저자들은 시작-끝 토큰 하나를 고르는 대신 각 구간의 다중 레이블 분류를 제안한다. https://aclanthology.org/2021.findings-emnlp.164/ ; https://aclanthology.org/2021.findings-emnlp.164.pdf

[제안] 가상 규칙으로 조건 K이고 예외 X가 없을 때만 레버 A를 허용한다고 하자.

$$
\operatorname{permit}(A,s,v) =
\operatorname{active}(v)\land K(s)\land \neg X(s)\land \operatorname{approved}(A,v).
$$

s는 해당 결정의 상태, v는 규칙 버전. 각 항은 참/거짓/미확인 삼값을 가질 수 있으며, 위 식은 모두 확인된 경우의 논리식이다. 미확인 X는 거짓으로 간주하지 않는다. 문서에 금지 예외를 포함한 별도 항이 있을 때 기본 허용 문장만 인용한 것은 충분하지 않다. 문장별로 출처가 실제로 말한 내용을 표시하고, 집합 판정에서 예외와 승인 상태를 확인한다.

다중 근거 선택을 위한 OR-of-AND 표현:

$$
G(c)=\{G_1,\ldots,G_m\},\qquad
H(c,E)=\mathbf 1[\exists j:G_j\subseteq E].
$$

G_j는 사람이 판정한 충분한 근거 집합 한 가지, m은 알려진 대안 집합 수다. H는 알려진 충분 집합 회수의 0/1 지표. 알려진 G가 불완전할 수 있으므로 H=0인 새로운 충분 근거는 사람에게 추가 검토 요청한다. 전체 문서에서 검색하지 못했다는 사실이 예외가 없음을 증명하지 않는다.

프로젝트에서는 규칙 전문, 정의, 예외, 변경 승인 기록 및 해당 실험 버전의 근거 경로를 하나의 후보 묶음으로 가져오는 실험을 추천한다. 계약 조항의 법적 효력 추론을 제조 안전성 자체에 적용하는 것은 부적절하다. https://stanfordnlp.github.io/contract-nli/ ; https://coliee.org/COLIEE2025/tasks/task2

### 2.3 임상: 주장에 인용이 있더라도 근거의 확실성은 낮을 수 있다

[관행] Cochrane Handbook은 특정 결과의 전체 근거 확실성을 4등급(high, moderate, low, very low)으로 다루고 비뚤림 위험, 불일치, 간접성, 부정확성, 출판 편향을 검토한다. 이것은 NLI 판정 등급이 아니다. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14

[제안] 인용 정확성은 원문과의 의미 관계로 평가하고, 물리 검증이나 결정 채택에는 별도 체크리스트를 둔다.

| 임상 근거평가의 축 | 제조·물류에 빌려올 질문 |
|---|---|
| 비뚤림 위험 | 비교군·시드·실험 계획이 고정되었나? 선택된 성공 사례만 보고했나? |
| 불일치 | 다른 판·시드·보고서의 결과는 같은 범위에서 양립하는가? |
| 간접성 | 대상 장비/운영점/조건/결과 지표가 이번 결정과 같은가? |
| 부정확성 | 표본이 부족하거나 오차 구간이 채택 경계를 가로지르는가? |
| 보고 편향 | 실패/미완료/미측정 결과도 장부에 포함됐는가? |

이는 GRADE 자체의 자동 적용이나 의학적 증거 등급을 제조 분야에 부여한다는 의미가 아니다. 독립 실험/재현/현장 측정의 품질과 원문의 지지 관계는 따로 저장하고 결정 시 사람이 검토한다. 등급별 제조 수용 한계: not found.

Liu et al. (2024, JAMIA Open 7(1), ooae021)의 CliVER는 PICO 구조를 활용해 관련 임상시험 초록을 찾고 문장과 support/refute/neutral 분류를 연결했다. CoVERt에는 15개 약물 주장과 사람이 선정·라벨링한 96개 임상시험 초록이 포함되었다. 이 구조는 조건 기반 후보 선택의 실증적 사례이지, K104의 모델 성능 보장은 아니다. https://academic.oup.com/jamiaopen/article/7/1/ooae021/7612234

### 2.4 수치·표·시계열: 출처 구간과 계산 경로를 함께 증명

Chen et al. (2021, EMNLP), FinQA는 금융 전문가가 작성한 금융 보고서 질의–답과 계산 프로그램을 제공한다. 표와 문장이 함께 필요한 수치 추론을 평가한다. Strong & Vlachos (2025, EMNLP), TSVer는 실제 주장에 대한 시계열 근거, 기간, 판정과 수치 기반 정당화를 주석했다. Ho et al. (2026, LREC), SciClaimEval은 출판된 과학 논문에서 추출한 실제 주장을 사용하고 반박 사례의 일부는 주장 대신 표/그림 근거를 변경하는 방식으로 만들었다. 표를 이미지·LaTeX·HTML·JSON으로 표현하며 전문가 검증을 거친 1,664개 표본을 소개했다. https://aclanthology.org/2021.emnlp-main.300/ ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://aclanthology.org/2026.lrec-1.864/

[제안] 원자료 수치 x_0,x_1이 같은 단위로 측정되고 x_0≠0일 때 변화율은

$$
r=100\frac{x_1-x_0}{x_0}\quad[\%].
$$

비율 p_0,p_1이 [0,1]일 때 차이는

$$
d=100(p_1-p_0)\quad[\mathrm{pp}].
$$

예를 들어 가상의 정시율 0.80에서 0.84는 +4 pp 또는 상대 +5%다. 두 주장을 구분하고 분모, 기준선, 대상 주문 정의, 표의 행·열·단위, 필요한 각주를 보존한다. 서로 다른 판/시드 또는 끝나지 않은 작업의 처리 방식이 다른 집계표는 직접 산술 비교에 사용할 수 없다.

실측 오차 허용과 반올림 허용은 구분한다. 원문에서 선언한 반올림 정밀도에 따른 허용오차를 δ_r, 단위 변환 후 재계산 값을 x_hat, 주장 값을 x_c라 하면 수치 일치의 진단은

$$
I_{\rm num}=\mathbf 1[|x_c-\hat x|\le\delta_r].
$$

x_c, x_hat, δ_r는 동일 물리 단위. δ_r를 성능을 높이려고 사후에 키우지 않는다. 측정의 신뢰구간이 넓다는 사실은 원문 수치를 잘못 인용해도 된다는 뜻이 아니다. 표에서 반올림된 입력만 있으면 원자료의 재계산 구간을 기록하며 판정이 불가능하면 불충분으로 둔다.

시계열 근거가 맞는 기간을 찾았는지 확인하는 K104 보조 지표:

$$
J_T=\frac{|T_g\cap T_p|}{|T_g\cup T_p|}.
$$

T_g는 사람이 판정한 동일 시계열의 유효 시간 구간(이산 틱 또는 동일 간격 표본의 집합), T_p는 인용된 구간. 분자·분모는 틱 수(또는 연속 시간 길이)를 동일 단위로 사용한다. 합집합 공집합이면 NA. 서로 다른 series ID인 경우 J_T=0으로 처리한다. 복수 대안이 있으면 사람에게 확인된 대안 가운데 최대 점수를 보조 진단으로 기록한다. TSVer의 시간 범위 주석에서 영감을 받은 자체 IoU이며 TSVer 공식 TSCS 점수와 동일하지 않다.

계산 증명서 레코드(제안): claim_id, formula_id, input_cell_ids, source_version, range, unit_conversion, denominator_definition, missing_value_rule, result, rounding_rule, calculation_code_hash. 출처에 계산 입력이 실제로 있고 계산 프로그램이 재현될 때만 이를 공동 충분 근거로 인정한다. LLM이 계산을 설명했다고 결과가 검증된 것은 아니다.

### 2.5 금융: 적격 근거의 확보·순서·활용을 분리한다

Park et al. (2026, FinNLP, 394–402)은 같은 후보 풀과 검증기를 놓고 관련성 학습과 판정급 근거 학습을 비교했다. 이 비교에서 모델에 따라 충분 근거 순위 개선 여부가 달랐으며 최종 검증 성능 증가는 제한적이었다. https://aclanthology.org/2026.finnlp-1.32/

이를 적용한 세 가지 K104 지표(모두 제안):

$$
A_{\rm rel}@k=\frac1N\sum_{i=1}^N\mathbf 1[\exists e\in L_i^k:\operatorname{rel}(c_i,e)=1],
$$

$$
A_{\rm suff}@k=\frac1N\sum_{i=1}^N\mathbf 1[\exists E\subseteq L_i^k:D(c_i,E,t_i)=1],
$$

$$
U_{\rm suff}=\frac{\sum_{i=1}^N\mathbf 1[D(c_i,E_i^{\rm cited},t_i)=1]}
{\sum_{i=1}^N\mathbf 1[\exists E\subseteq L_i^k:D(c_i,E,t_i)=1]}.
$$

N은 정답과 후보가 동결된 평가 주장 수, L_i^k는 주장 i의 상위 k개 후보 구간, E_i^cited는 그 후보에서 실제로 인용한 구간 집합이다. rel은 claim–passage 주제 관련성(0/1), D는 1.2의 판정급 지지다. 모두 무차원 비율. U_suff는 분모 0일 때 NA이며, 분자에 후보 풀 외 인용을 넣지 않는다. 질의–문서 qrel은 별개로 남긴다. 반박에 대해서도 D_minus 버전의 확보율을 계산한다.

A_rel−A_suff는 관련성만으로는 가려지는 근거 결핍을 보여 준다. A_suff가 낮으면 검색/자료 자체의 문제, 충분 근거가 있는데 U_suff가 낮으면 선택·사용 문제를 의심하고 사람 검토를 실시한다. 후보 풀에 정답이 없으면 검증기 탓으로만 돌리지 않는다. 단 A_suff의 실측 역시 사람 정답지에 누락이 있으면 편향되므로 신규 근거를 심사한다.

### 2.6 통계·제어: 오류 위험이 높은 자동 승격을 보류한다

NASA-STD-7009B (2024-03-05)와 NASA-HDBK-7009B (2026-02-03)는 모델·시뮬레이션의 개발 및 사용 단계, 프로젝트별 수용 기준과 신뢰성 평가를 위한 규정·구현 안내를 제공한다. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009

[제안] 검증 결과가 정책 채택으로 이어지는 경우, 의사결정 비용에 따른 선택적 자동 판정을 도입한다. 문헌의 요구를 NASA 인증으로 오인하지 않는다.

$$
a^*(x)=\arg\min_{a\in\{\mathrm{pass},\mathrm{reject},\mathrm{review}\}}
\sum_y L(a,y)P(y\mid x).
$$

x는 근거/조건 검사 특징, y는 독립 사람 정답, a는 행동, L(a,y)는 프로젝트가 정하는 오류 또는 사람 검토 비용(예: cost unit/건). P는 보정된 조건부 확률이며 NLI의 원시 softmax를 그대로 확률 보장으로 사용하지 않는다. 실제 손실 단가와 허용 위험은 not found.

자동 통과 임계값 τ에서 통과 지시함수 gτ(x), 사람 정답 y=1은 판정급 지지, 그렇지 않으면 y=0이라 두면

$$
\operatorname{coverage}(\tau)=\frac{\sum_i g_\tau(x_i)}{n},
\qquad
\widehat R_{\rm accept}(\tau)=
\frac{\sum_i g_\tau(x_i)(1-y_i)}{\sum_i g_\tau(x_i)}.
$$

n은 모든 평가 대상 주장 수, 분모가 0인 통과 오류율은 NA다. 이 오류율은 통과한 것 중 잘못된 비율이지 반박을 얼마나 놓쳤는지를 나타내는 전체 반박 recall은 아니다. 위험-처리율 곡선을 모두 공개한다. 모순·예외·미래 버전·미승인 항목에는 별도 고위험 veto를 둔다.

Angelopoulos, Bates, Fisch, Lei, Schuster (2024, ICLR), Conformal Risk Control은 단조 유계 손실의 기대 위험을 제어하는 방법을 제안했다. Angelopoulos, Bates, Candès, Jordan, Lei (2025, Annals of Applied Statistics), Learn then Test는 다중 가설검정으로 보정 문제를 다룬다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://arxiv.org/abs/2110.01052 ; https://www.gsb.stanford.edu/faculty-research/publications/learn-then-test-calibrating-predictive-algorithms-achieve-risk

직접 전이의 한계: 통과 조건부 위험의 경험적 비율은 일반적으로 τ에 대해 단조인 점별 손실이라는 보장이 없다. CRC의 보장을 임의로 선언하지 않는다. 교환가능성, 보정/시험 데이터 분리, 손실의 조건이 맞는지 검토하고 고정 τ에서는 독립 시험의 이항 상한을 먼저 사용한다. 동일 질문의 번역·여러 구간은 상관되므로 독립 표본 건수로 부풀리지 않는다.

예시: 독립적이며 동일한 오류확률 p를 가진 통과 사례 m개에서 오류가 0개이면 한쪽 95% 정확 이항 상한은

$$
p_U=1-0.05^{1/m}.
$$

이는 (1-p_U)^m=0.05에서 도출된다. m=59이면 p_U≈4.95%, m=299이면 약 1.00%이다. 해당 수치는 사내 검증 결과가 아니라 수식 예시이며 목표 5%, 1%도 사용자 승인 기준이 아니다. m은 통과한 독립 사례 수이지 모든 후보 구간 수가 아니다. 여러 임계값을 같은 시험에 맞추거나 공통 시나리오의 상관 표본을 독립이라고 간주하면 이 보장을 적용할 수 없다. 출처: NIST 정확 이항 신뢰 한계, https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm ; 보정 전이 근거 https://arxiv.org/abs/2110.01052

## 3. (c) 최근 보고된 수치와 전이 한계

다음은 서로 다른 분모·과제를 가진 보고값이다. 이 표를 종합 벤치마크 리더보드로 쓰지 않는다. F1, macro-F1, 정확도, 근거 확보율, 카파는 서로 다른 지표다. pp는 퍼센트포인트이며 0–1 F1에 100을 곱한 값의 차이는 F1 포인트로 표기한다.

| 연구(저자/연도/venue) | 발표 수치와 분모/조건 | 전이 가능성과 제한 |
|---|---|---|
| Koreeda & Manning, 2021, Findings EMNLP, ContractNLI | NDA 607문서; 423/61/123 문서 학습/개발/시험; 문서마다 17 고정 가설, 시험은 2,091 문서–가설 조합; 학습 문서 평균 77.8 후보 구간; 근거 최대 9개 | 예외와 복수 문단 평가. 동일 고정 가설을 반복하는 영어 NDA 결과를 열린 한영 질문으로 일반화 불가. https://aclanthology.org/2021.findings-emnlp.164.pdf |
| Sarrouti, Ben Abacha, Mrabet, Demner-Fushman, 2021, Findings EMNLP, HealthVer | 14,330개의 사람 판정 COVID-19 주장–근거 쌍, 지지·반박·중립; 공식 저장소 2021년 기준선 T5 F1 79.60, accuracy 80.69, SciBERT F1 77.21, accuracy 78.11 (100점 척도, 저자 공개 기준선) | 실제 질의 기반 음성 사례. COVID 관련 영어 및 검색 후보 분포 한정. https://aclanthology.org/2021.findings-emnlp.297/ ; https://github.com/sarrouti/HealthVer |
| Wadden et al., 2022, Findings EMNLP, SciFact-Open | 279 주장, 50만 초록; 91/206=44.2% 구체성 불일치, 16/81=19.8% 복수 근거 주장 중 충돌; Table 5 예: MultiVerS F1 72.5→52.4, ParagraphJoint 69.1→50.3, 전체 약 15–30 F1 포인트 저하 | 작은 후보 집합과 확장 연구 도서관의 성능을 따로 측정. 코퍼스 pooling 때문에 미판정 문서가 남아 있음. https://aclanthology.org/2022.findings-emnlp.347.pdf |
| Liu et al., 2024, JAMIA Open, CliVER | CoVERt의 15 주장, 96 임상시험 초록; Table 3 근거 분류 모듈 CoVERt macro-F1 0.81(PubMedBERT), 0.88(RoBERTa), 0.89(T5), 0.92(다수결); 논문은 다른 SciFact 개발 자료에서도 실험 | 분류 모듈 수치이지 실제 검색 및 문헌 선정 전체 파이프라인의 오류율이 아님. 좁은 데이터·초록·의료 조건. https://academic.oup.com/jamiaopen/article/7/1/ooae021/7612234 |
| Zhang et al., 2025, Scientific Data 12:86, CliniFact | Table 6 1,970 쌍(시험 394); Table 8 BioBERT accuracy 80.2%, macro-F1 74.7%; fine-tuned Llama3-70B 53.6%, 38.1%; BioBERT evidence precision 72.8%, recall 87.6% | 전문 소형 분류기의 기준선 중요성. 임상 레이블 inconclusive는 직접 반박과 동일하지 않음. https://pmc.ncbi.nlm.nih.gov/articles/PMC11739414/ |
| Strong & Vlachos, 2025, EMNLP, TSVer | 304 실제 주장(개발 24, 나머지 시험 280), 41 팩트체크 기관, 400 시계열; κ=0.77 verdict; Gemini-2.5-Pro verdict accuracy 63.57% (Table 2). PDF Table 2 Ev²R 47.36, ACL 초록은 48.63으로 불일치 | 시계열 구간·판정·정당화 분리. 수치 비교만 자동 성공을 보장하지 않음. Ev²R 값의 차이는 미해결로 표시. https://aclanthology.org/2025.emnlp-main.1519/ ; https://aclanthology.org/2025.emnlp-main.1519.pdf |
| Magesh, Surani, Dahl, Suzgun, Manning, Ho, 2025, Journal of Empirical Legal Studies 22:216–242 | 사전등록한 실제 법률 질의 연구에서 당시 3개 상용 법률 RAG 도구의 hallucination 빈도 17–33% (질의 응답 기준, 논문 정의) | 생성 답변의 정확/근거 오류 위험 예시이며 직접 citation precision이 아님. 현재 제품 성능이라고 주장하지 않음. https://doi.org/10.1111/jels.12413 ; https://law.stanford.edu/publications/hallucination-free-assessing-the-reliability-of-leading-ai-legal-research-tools/ |
| Peng et al., 2025, SemEval Task 7; JU_NLP 팀 Nayak et al. | JU_NLP 팀 success@10 0.79 단일언어, 0.62 교차언어(질의당 상위 10개 기존 팩트체크 검색 성공률) | 옛 용어/번역 표현 재검색의 비교군으로만 활용. 검색 성공은 인용 지지와 다름. 한국어 제조 자료에서의 성능 not found. https://aclanthology.org/2025.semeval-1.323/ ; https://aclanthology.org/2025.semeval-1.271/ |
| Goebel et al., 2026, The Review of Socionetwork Strategies, COLIEE 2025 | 판례 검색 최고 F1 0.3604, 판례 문단 함의 최고 0.3195, 법령 참/거짓 최고 정확도 0.9041; 법령 검색 시험 73질문 중 55개 단일조문, 17개 두 조문, 1개 세 조문 | 법령 참/거짓 성능이 판례 근거 위치 정확도를 보장하지 않음. 과제와 데이터 분모가 다름. https://link.springer.com/article/10.1007/s12626-026-00199-9 |
| Ho et al., 2026, LREC, SciClaimEval | 180편, ML/NLP/의학, 1,664 표본, 11개 다중모달 모델 비교; 초록은 특히 그림에서 인간과의 격차를 보고 | 표·그림 변형 음성 사례. 원문 실측 반박과 인위적 변형을 구별. 정확한 모델별 수치 not found(이번에는 초록 중심). https://aclanthology.org/2026.lrec-1.864/ |
| Park, Kim, Choi, Zubiaga, 2026, FinNLP | 150 주장, 750 전문가 감사 쌍; 관련 쌍 중 불충분 66.5%, 주장 수준 충분 근거 확보율과 관련 근거 확보율 차이 40.0 pp; 두 reranker 중 하나에서만 명확한 개선 | 가장 직접적인 인접 분야. 분모가 되는 관련 쌍의 원시 건수·세부 주석 지침·원자료 라이선스는 not found(원문 열람 실패). https://aclanthology.org/2026.finnlp-1.32/ |
| Usmanova, Iklassov, Leippold, Usbeck, 2026, EMNLP | 9개 시스템, 4개 데이터셋 비교; SciFact 최고 모델 macro-F1 0.70이 ClimateCheck에서 0.31; 검색 근거를 gold로 교체하면 검증 정확도 +14–22 포인트 보고 | 초록 확인 결과. 근거 검색과 검증기 오라클 비교에 활용. 모델/분야 바뀌면 순위도 바뀌므로 K104 성능 추정에는 부적합. https://aclanthology.org/2026.emnlp-main.1915/ |

### 3.1 2021–2026년 변화의 의미

- 2021년: 도메인 내부에 특화된 긴 문서·실제 의료 주장·수치 프로그램 정답지가 등장(ContractNLI, HealthVer, FinQA). 위 표의 세 출처.
- 2022년: 작은 후보 집합에서 큰 연구 코퍼스로 확장하자 범위 불일치 및 음성 풀의 문제가 드러남(SciFact-Open). https://aclanthology.org/2022.findings-emnlp.347/
- 2024–2025년: 도메인 조건, 시계열 근거의 선택, 모델에 대한 위험 보정, 단일언어/교차언어의 별도 평가를 강화(CliVER, CliniFact, TSVer, CRC, SemEval). https://academic.oup.com/jamiaopen/article/7/1/ooae021/7612234 ; https://www.nature.com/articles/s41597-025-04417-x ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://aclanthology.org/2025.semeval-1.323/
- 2026년: 판정급 근거의 별도 학습, 다양한 증거 형태, 도메인 교차 검증을 대상으로 한 연구와 시뮬레이션 신뢰성의 실무 안내가 발표됨. https://aclanthology.org/2026.finnlp-1.32/ ; https://aclanthology.org/2026.lrec-1.864/ ; https://aclanthology.org/2026.emnlp-main.1915/ ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009

[미확립] 위 변화가 제조 시뮬레이션 지식 그래프의 검증 정확도를 일정 수치만큼 개선한다는 독립 자료는 not found. 도메인별 관찰값을 합쳐 평균 정확도 또는 보편적 임계값으로 제시하지 않는다.

## 4. (d) 공개 검증 자료와 접근 조건

기존 보고서의 직접적인 인용 벤치마크를 대체하지 말고 아래 자료를 추가 스트레스 시험으로 사용한다. 공개 논문·공개 저장소·상업 재배포 가능 여부는 서로 다르다. 데이터가 원 논문, 법률 문서, 소셜 자료의 일부를 포함할 경우 원문별 권리를 별도 확인한다.

| 자료 | 사람 라벨 및 음성 예제의 형태 | 접근 및 권리 / 한계 |
|---|---|---|
| HealthVer | 실제 검색 문구 기반 주장–논문 근거 문장, 사람이 support/refute/neutral 분류. 반박과 관련 있지만 불충분한 근거 | https://github.com/sarrouti/HealthVer ; https://aclanthology.org/2021.findings-emnlp.297/ . 공개 자료 및 코드. 별도 데이터 라이선스의 명확한 표기 not found; 재배포 전에 확인. COVID 중심, 참/거짓 일반화 금지 |
| ContractNLI | 문서–가설 E/C/NotMentioned, 지지·반박의 문자 offset 구간, 복수 근거/예외 포함. 미언급은 구간 없음 | https://stanfordnlp.github.io/contract-nli/ (다운로드, JSON 형식 및 데이터 CC BY 4.0 명시); https://aclanthology.org/2021.findings-emnlp.164/ . 모든 미선택 구간이 사람 판정 무지지인 것은 아니며 제공 정답은 문서 수준. 고정 가설이며 공개 페이지의 설명상 각 문서 단일 annotation_set |
| SciFact-Open | 주장–초록, 근거 문장/지지·반박, pooled 후보와 추가적인 구체성 불일치 및 수정 주장 | https://github.com/dwadden/scifact-open ; https://github.com/dwadden/scifact-open/blob/main/doc/data.md ; https://aclanthology.org/2022.findings-emnlp.347/ . 저자 스크립트로 공개 데이터 및 모델 예측 내려받기. 명확한 전체 코퍼스 재배포 라이선스 not found. 풀 외 미판정 자료를 자동 음성으로 사용하지 말 것 |
| CliVER/CoVERt | 15개 PICO 주장, 96개 사람이 골라 라벨링한 임상시험 초록, 지지/반박을 포함 | https://academic.oup.com/jamiaopen/article/7/1/ooae021/7612234 (본문 Data availability에서 본문·보충 자료 안내). 보충 파일의 독립 라이선스·전체 구간 단위 파일 구성 not found. 표본 작고 COVID 약물 중심 |
| CliniFact | 임상시험 등록 결과로 구성한 claim–abstract, evidence/inconclusive/NEI. 시험 레이블 수 113/54/227. 수작업 검증 절차와 자동 데이터 구축을 결합 | https://github.com/ds4dh/CliniFact ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11739414/ (Data Records에서 Figshare 및 CSV 분할 안내). 저장소 README MIT 표기; 데이터셋/원 초록별 권리까지 동일하다고 단정하지 않음. 전수 독립 인간 span 주석 데이터가 아님. 직접 반박 대용 불가 |
| COLIEE 2025/2026 | 판례 문단 entailment 정답, 법조문 관련성 및 법령 질문 참/거짓; 비선택 구간은 엄격한 부정 근거로 곧바로 해석 불가 | https://coliee.org/COLIEE2025/tasks/task2 ; https://coliee.org/data-request . 이전 대회 자료도 신청서 절차 필요. 공개 설명은 있지만 무조건 즉시 다운로드 가능한 데이터 아님. 2026 등록 종료, 신청 약관 확인 필요 |
| TSVer | 실세계 주장, 시계열 파일, 기간, verdict, 정당화. 사람/LLM 보조 주석 및 반박 사례 | https://github.com/marekstrong/TSVer/blob/main/README.md ; https://aclanthology.org/2025.emnlp-main.1519/ . 저자 작업 CC BY-SA 4.0, 원 시계열 이용 조건 별도 확인. test 유래 합성 주장은 시험 학습에 금지. 텍스트 claim–passage의 직접 대체가 아니라 수치/구간 검증 |
| SciClaimEval | 전문가 검증한 논문의 주장–표/그림 근거. 반박 일부는 근거를 편집해 생성 | https://aclanthology.org/2026.lrec-1.864/ ; https://sciclaimeval.github.io/ . 공유과제 홈페이지는 전체 자료 공개 예정일 2026-12-11 명시(조사일 이후); formal test의 전면 공개 확인은 not found. 개발 자료와 논문 원판/공유과제 버전을 구별 |
| 금융 decision-grade | 750 전문가 감사 claim–passage, 관련하지만 불충분한 음성 사례가 핵심 | https://aclanthology.org/2026.finnlp-1.32/ . 원문 PDF 접근 실패, 실제 파일 다운로드 URL 및 이용 조건 not found. 따라서 지금 실행 가능한 공개 gold로 분류하지 않음 |
| FinQA | 금융 전문가 질의–응답 및 정답 계산 프로그램, 문장/표 근거 | https://github.com/czyssrs/FinQA ; https://finqasite.github.io/about.html (데이터 CC BY 4.0); https://aclanthology.org/2021.emnlp-main.300/ . 직접적인 인간 E/P/C claim–passage 음성 라벨은 not found; 산술 진단에만 사용 |

### 4.1 실제 도서관에 필요한 하드 네거티브 설계

다음은 외부 자료의 오류 유형을 가져와 생성한 가상 사례 설계다. 가공 사례는 synthetic이라는 provenance를 명시하고 실제 사람 판정 자연 오류와 분리 보고한다.

| 양성에서 변경할 요소 | 예상 판정 | 이웃 분야 근거 |
|---|---|---|
| 판 하나에서 측정한 평균을 전체 판 모든 시드 결과로 변경 | 부분/범위 불일치 | SciFact-Open https://aclanthology.org/2022.findings-emnlp.347/ |
| 기본 허용 조항을 그대로 두고 예외 조항이 적용되는 상황으로 변경 | 반박 또는 불충분 | ContractNLI https://aclanthology.org/2021.findings-emnlp.164/ |
| 실험 수치는 그대로 두고 분모·기준 정책·단위를 변경 | 수치/조건 불일치 | FinQA https://aclanthology.org/2021.emnlp-main.300/ |
| 옳은 시계열이지만 평가 기간을 한 구간 이동 | 시간 불일치 | TSVer https://aclanthology.org/2025.emnlp-main.1519/ |
| 구버전 제안 노드를 현재 채택 노드로 바꿈 | 버전/상태 불일치 | COLIEE https://link.springer.com/article/10.1007/s12626-026-00199-9 ; NASA https://standards.nasa.gov/node/263 |
| 올바른 제목의 관련 보고서에서 방법 설명만 인용 | 관련되지만 판정 불충분 | Park et al. https://aclanthology.org/2026.finnlp-1.32/ |
| 동일 수치/언어 번역을 유지하되 부정·조건·양화사 변경 | 부분 또는 반박 | ContractNLI https://stanfordnlp.github.io/contract-nli/ ; 다국어 검색 참고 https://aclanthology.org/2025.semeval-1.323/ |
| 여러 보고서에 재인용된 동일 실험을 독립 실험으로 서술 | 근거 품질/독립성 불충분 | Cochrane https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14 |

실험 구성에서는 실제 신규 검색 결과, 기존 지지 사례, 관련 무지지 사례, 명시 반박, 접근 불가 및 미인용을 함께 표본화한다. 사후에 유리한 음성 사례만 선택하지 않는다. 판정자가 무엇이 변경됐는지 알면 쉽게 맞출 수 있으므로 합성 변형 여부와 정답 라벨을 가린 상태에서 사람이 검증한다. 한영 동등성은 번역을 보여주는 것만으로 가정하지 않고 원문과 번역을 대조할 수 있는 판정자를 둔다.

## 5. (e) 재현 가능한 기준선 비교 및 무효화 계약

### 5.1 비교 실험 두 층 — 자동 평가기와 답변 시스템을 혼동하지 않음

이웃 분야 근거를 받아 기존 K104의 평가 설계에 다음 실험을 추가한다. 아래 표의 모든 설정은 신규 제안이다.

| 팔 | 평가 방법 | 고정되는 입력 | 관측할 차이 |
|---|---|---|---|
| B0 | 링크 존재/검색 관련성만 사용 | 동일 응답과 동일 인용 | 지지 없이 링크만 있는 경우 |
| B1 | 고정 NLI/LLM의 원자 주장–단일 구간 또는 연결된 구간 전체 함의 판단 | 같은 후보, 같은 모델 버전, 같은 원자 주장 경계 | 의미 판정의 기준선 |
| C1 | B1+PICOT/범위/버전/예외 검사, 필요 근거 집합 및 수치 계산 검사 | B1과 동일 후보 풀과 입력, 동일 모델 | 구조적 추가 검사만의 효과 |
| C2 | C1+판정급 근거 재순위 및 예외·표 검색 | 최초 검색 후보 풀, top-k 예산, 검증기 동일 | 검색 순서 및 근거 확보/사용 |
| O | 독립 사람이 선정한 gold 근거로 B1/C1 실행 | 동일 주장과 검증기 | 검색 문제와 검증기 문제의 분리 |
| N | 근거 없음/무관 후보의 진단용 통제 | 주장만 또는 셔플 근거 | 내용 사전지식·표면 신호에 의한 통과 검사 |

A 실험은 기존 응답의 사람 정답에 대해 평가기 B0/B1/C1을 비교한다. B 실험은 실제 새로운 답변의 인용 품질 B1/C2를 비교하고 모두 독립 사람 판정으로 점수화한다. 동일 인용에 다른 자동 점수를 부여했다고 답변이 좋아진 것으로 해석하지 않는다. Park et al.의 후보/검증기 통제, Usmanova et al.의 gold-evidence 교체 비교가 이 추가 설계를 지지한다. https://aclanthology.org/2026.finnlp-1.32/ ; https://aclanthology.org/2026.emnlp-main.1915/

### 5.2 공개 held-out에서 실제 발표 숫자로 기준선 재계산

새 공개 자료 중 CliniFact의 Table 6은 시험 394쌍의 evidence=113, inconclusive=54, NEI=227을 제공한다. 학습에서도 NEI가 632/1260으로 최대 라벨이므로 학습 기준 다수 클래스 NEI로 고정한다. 시험에 대해 항상 NEI를 예측하는 기준선의 정확도:

$$
Acc_{B_{\rm maj}}=227/394=0.57614.
$$

3-class macro-F1은 클래스별 F1을 균등 평균한다.

$$
F1_k=\frac{2TP_k}{2TP_k+FP_k+FN_k},\qquad
F1_{\rm macro}=\frac{1}{3}\sum_k F1_k.
$$

항상 NEI이면 NEI TP=227, FP=167, FN=0, 나머지 클래스 F1=0이므로 macro-F1=(454/621)/3≈0.24369. 본문 Table 8의 실제 저자 BioBERT 결과와 비교:

| 팔 | 시험 쌍 수 | accuracy | 3-class macro-F1 |
|---|---:|---:|---:|
| 다수 클래스 항상 NEI (공개 라벨 분포 산술 재계산) | 394 | 57.61% | 24.37% |
| BioBERT (저자 발표) | 394 | 80.2% | 74.7% |
| Llama3-70B fine-tuned (저자 발표) | 394 | 53.6% | 38.1% |

출처: Zhang et al., 2025, Scientific Data, Tables 6, 8, https://pmc.ncbi.nlm.nih.gov/articles/PMC11739414/ . 차이는 BioBERT와 단순 기준선의 정확도 약 +22.59 pp, macro-F1 +50.33 포인트. 신뢰구간과 짝별 유의성은 해당 모델의 개별 예측 없이는 산출하지 않았다. 이는 이웃 분야의 판정기 비교이며 본 프로젝트의 citation completeness/precision이 아니다. 임상시험 기반 자동 구축·수작업 확인 자료인 만큼 독립 신규 인간 정답지로의 전이 검증이 필요하다.

공개 검증 재현의 추가 경로: SciFact-Open 저자 저장소의 설명에 따라 데이터/원 모델 예측을 고정 SHA로 내려받은 후 script/run_eval.py로 Table 5를 재현할 수 있다. 저자는 원 논문의 1,000회 부트스트랩 집계와 직접 평가값에 약간의 차이가 있을 수 있다고 명시했다. https://github.com/dwadden/scifact-open . 이번 조사에서는 데이터 다운로드와 모델 재추론을 하지 않았으며 재현 가능한 절차만 제시한다.

ContractNLI의 추가 봉인 비교는 고정 시험 123문서×17 가설을 사용한다. 학습에서 가설별 다수 라벨을 기준선으로 계산하고 시험에서는 가설과 문서만 입력한다. 구간 다중 선택은 독립적으로 precision/recall을 보고한다. 모든 미선택 구간을 확정 반박으로 사용하지 않는다. https://stanfordnlp.github.io/contract-nli/ ; https://aclanthology.org/2021.findings-emnlp.164.pdf

### 5.3 내부 사람 정답지: 질문 가족별 분리

[제안] 파일럿은 120 질문 가족(옛 용어, 조건/예외, 실측·표·계산, 미해결 주장 각 30가족)을 예시로 한다. 이는 검정력으로 최적화한 표본 크기가 아니며 확정 요구사항도 아니다. 각 가족의 KO/EN 표현과 방향(KO→KO, KO→EN, EN→KO, EN→EN)을 구분한다. 각 가족에 대응하는 개별 보고서/원천 문헌의 버전과 그래프 스냅숏을 고정한다.

개발 40, 임계값 보정 40, 봉인 40 가족을 초기 배분 예로 제안한다. 판별력이 충분하지 않거나 고위험 오류의 상한이 넓으면 새 가족을 수집한다. 자연 오류의 실제 분포와 고위험 하드 네거티브를 균형화한 진단 분포는 다르게 집계한다. 쌍 수나 가상 음성의 비율을 모집단의 실제 발생률로 해석하지 않는다.

독립 주석은 두 단계다.

1. 사람 A/B가 모델 답변, 서로의 라벨, 검색 순위를 모르는 상태에서 질의–문서 qrel을 각각 작성한다. lexical/dense/그래프/번역 등 서로 다른 방법의 후보를 합치고 임의 표본과 신규 후보도 검토한다.
2. 별도 사람 A/B 또는 역할을 교차 배치한 동일 사람이 새로 무작위화한 주장–구간 및 충분 근거 집합을 원문·정의·조건·버전·계산 입력에 따라 독립 판정한다. 인용 없는 검증 필요 원자 주장도 반드시 추출한다.
3. 불일치 발생 시 조정자 C가 원래 두 판정을 보존한 뒤 사유를 기록하고 gold를 확정한다. 버전·언어·원자화·조건·반올림·모순의 각 사유별 건수를 공개한다. 조정된 gold끼리 합의율을 계산하지 않는다.
4. 동일 질문의 변형, 동일 실험/결정 계보, 같은 논문의 번역/재인용이 서로 다른 split을 건너지 않도록 family_id와 experiment_id, source_family_id를 사용한다. graph snapshot, 모델/prompt hash, 후보 목록, 정확한 top-k, raw predictions, annotator log, adjudication log를 고정한다.

SciFact-Open의 pooling 및 불완전 qrel 문제, COLIEE의 분리 및 시험 오염 통제, TSVer의 개발 도메인 분리와 합성 시험 유래 자료의 주의사항을 적용했다. https://aclanthology.org/2022.findings-emnlp.347/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13095985/ ; https://github.com/marekstrong/TSVer/blob/main/README.md

### 5.4 점수의 정의와 가상 봉인 fixture

원래 K104의 완전성/정확성을 유지하면서 C1의 **판정급 변형**을 추가한다. ALCE/Liu의 표준식과 동일하다고 부르지 않는다. 기존 정의의 비교 근거: https://aclanthology.org/2023.findings-emnlp.467/ ; https://aclanthology.org/2023.emnlp-main.398/ . 이번 보고서에서 추가한 적격성 개념의 근거: https://aclanthology.org/2026.finnlp-1.32/

$$
R_{\rm cit}=\frac{\sum_{i=1}^N \mathbf 1[J_i=E]}{N},\quad
R_{\rm decision}=\frac{\sum_{i=1}^N D(c_i,E_i,t_i)}{N},\quad
P_{\rm decision}=\frac{\sum_{i,j} u_{ij}}{L}.
$$

N은 검증 필요 주장 수(무인용 포함), L은 모든 실제 claim–citation 연결 수(부적절한 것 포함), E_i는 해당 주장의 실제 인용 집합, J_i는 사람의 문맥적 완전 지지 판정, D는 적격성까지 통과한 경우 1이다. u_ij=1은 해당 인용이 적격하며 D=1인 주장에 대해 단독 충분 지지를 제공하거나 사람이 확인한 최소 충분 집합에 실제 기여하는 경우다. 무관/중복/접근 불가 및 채택 불가 충돌 상태의 엣지는 이 엄격 변형에서 0이다. 중복 제거 정책은 평가 전 고정하고 원래 링크 개수도 보존한다. 의미상 개별 인용이 지지하지만 전체가 충돌하는 경우 별도의 의미 precision 및 양방향 판정으로 진단한다.

$$
F_{\rm decision}=\frac{2 R_{\rm decision}P_{\rm decision}}{R_{\rm decision}+P_{\rm decision}}.
$$

분모가 없는 R/P는 NA로 보고하고, 둘 다 정의되어 합이 0이면 F=0이다. 점수는 0–1 또는 100점 척도. 부분 지지를 평균한 점수는 별도 진단이며 엄격 R의 분자를 늘리지 않는다.

아래 8개의 가상 held-out 회귀 fixture는 실제 내부 관측이 아니다. B0는 인용이 있는 모든 주장을 완전 지지로 추정한다. C1-gate 열은 위에서 정의한 결정 논리에 사람 골드 슬롯을 입력한 결과다. 자연언어 모델의 자동 분류 결과가 아니며 오직 계측기 단위 테스트다.

| 주장 ID / 예시 | 인용 연결 수 | 사람 기준 판정(설계상 정답) | B0 통과 | C1-gate 통과 | C1 유효 연결 수 |
|---|---:|---|---:|---:|---:|
| C1 가상 판의 특정 기준 대비 비용 결과, 정확한 표 | 1 | E | 1 | 1 | 1 |
| C2 한 판 결과를 모든 판에 일반화 | 1 | P/범위 | 1 | 0 | 0 |
| C3 조건 K에서만 허용, 정의와 승인 구간을 함께 인용 | 2 | E(공동) | 1 | 1 | 2 |
| C4 과거 결정에 미래 채택 버전 인용 | 1 | V | 1 | 0 | 0 |
| C5 원자료가 비용 감소 주장을 동일 범위에서 반박 | 1 | C | 1 | 0 | 0 |
| C6 미해결 결론을 확정이라고 말하며 무인용 | 0 | M | 0 | 0 | 0 |
| C7 표 셀과 분모/기간 정의를 함께 사용한 계산 | 2 | E(공동) | 1 | 1 | 2 |
| C8 충분한 측정 자료와 무관한 추가 인용 | 2 | E + 불필요 링크 | 1 | 1 | 1 |
| 합계 | 10 | 4개 엄격 지지 / 8개 | 7 | 4 | 6 |

산술 결과: B0가 링크 존재를 지지로 대체하면 R=7/8=87.5%, P=10/10=100%, F=14/15=93.33%. 사람 골드로 정한 엄격 R_decision=4/8=50%, P_decision=6/10=60%, F_decision=6/11=54.55%. 두 값의 차이는 답변 개선이 아니라 **잘못된 평가기 정의가 지지율을 부풀리는 반례**다. 추가 회귀 fixture에서 같은 범위의 E와 C 근거가 공존하면 X로 기록하고 양쪽의 정확한 의미 판정은 보존하되 자동 채택은 보류한다.

### 5.5 주석자 합의, 오류 검출, 보정

Cohen (1960, Educational and Psychological Measurement), 카파 원전: https://doi.org/10.1177/001316446002000104 . 같은 관측 단위에 대한 두 독립 주석자가 n개를 판정할 때

$$
p_o=\frac{1}{n}\sum_{i=1}^n\mathbf1[a_i=b_i],\quad
p_e=\sum_\ell \frac{n_{A,\ell}}n\frac{n_{B,\ell}}n,\quad
\kappa=\frac{p_o-p_e}{1-p_e}.
$$

n_A,l과 n_B,l은 각 라벨의 횟수, p_o와 p_e는 관측·우연 일치율이다. 분모가 0이면 NA. qrel 라벨 합의와 주장–근거 레이블 합의를 따로 계산하고 구간 선택은 구간 집합 F1/IoU도 기록한다. TSVer가 보고한 verdict κ=0.77은 해당 LLM 보조 주석 방법과 과제에서의 값일 뿐 우리 자료의 합격선이 아니다. https://aclanthology.org/2025.emnlp-main.1519/

고위험 false pass를 다음처럼 분리한다.

$$
FAR_{\rm critical}=\frac{\#\{\text{사람이 고위험 비지지로 판정했으나 자동 통과}\}}
{\#\{\text{사람이 고위험 비지지로 판정한 주장}\}}.
$$

이는 2.6의 통과 조건부 위험과 분모가 다르다. 고위험은 동일 범위 직접 반박, 결정 시점에 없는 자료, 의무적 예외 위반, 분모/단위 변경 등 사전 고정된 범주다. 분모가 작으면 0건도 정밀한 추정을 보장하지 않는다.

### 5.6 재현용 산술 및 지표 코드

다음은 공개 집계와 가상 fixture를 독립적으로 재계산하고, 향후 실제 사람이 판정한 행을 입력하는 예시다. 표준 라이브러리만 필요하며 외부 파일이나 모델을 실행하지 않는다. 위 공개 집계와 가상 fixture의 수치는 직접 산술 검산했지만 실제 공개 파일을 로드하거나 NLI 모델을 실행한 결과는 아니다.

~~~python
from collections import Counter
from math import log, ceil

# 공개 CliniFact Table 6. 실제 예측 파일이 아닌 라벨 분포 복원.
counts = {"EVIDENCE": 113, "INCONCLUSIVE": 54, "NEI": 227}
gold = [lab for lab, n in counts.items() for _ in range(n)]
pred = ["NEI"] * len(gold)  # 학습 최대 클래스
def macro_f1(gold, pred, labels):
    assert len(gold) == len(pred)
    out = []
    for lab in labels:
        tp = sum(g == p == lab for g, p in zip(gold, pred))
        fp = sum(g != lab and p == lab for g, p in zip(gold, pred))
        fn = sum(g == lab and p != lab for g, p in zip(gold, pred))
        d = 2*tp + fp + fn
        out.append(2*tp/d if d else 0.)
    return sum(out)/len(out)

assert len(gold) == 394
print("CliniFact majority", sum(g == p for g,p in zip(gold,pred))/len(gold),
      macro_f1(gold,pred,counts))

# (claim_id, all links, D: strict accepted, useful links)
fixture = [
    ("C1", 1, 1, 1), ("C2", 1, 0, 0), ("C3", 2, 1, 2),
    ("C4", 1, 0, 0), ("C5", 1, 0, 0), ("C6", 0, 0, 0),
    ("C7", 2, 1, 2), ("C8", 2, 1, 1),
]

def ratio(x,y):
    return x/y if y else None

def f1(r,p):
    if r is None or p is None:
        return None
    return 2*r*p/(r+p) if r+p else 0.

def citation_scores(rows, link_only=False):
    assert len({row[0] for row in rows}) == len(rows)
    N = len(rows)
    L = sum(row[1] for row in rows)
    if link_only:
        r = ratio(sum(row[1]>0 for row in rows),N)
        p = ratio(L,L)
    else:
        assert all(0 <= u <= links and (d or u==0)
                   for _,links,d,u in rows)
        r = ratio(sum(row[2] for row in rows),N)
        p = ratio(sum(row[3] for row in rows),L)
    return r,p,f1(r,p)

print("B0", citation_scores(fixture, True))
print("strict fixture", citation_scores(fixture))
assert citation_scores(fixture)[:2] == (0.5, 0.6)

def kappa(a,b):
    assert len(a)==len(b) and len(a)>0
    n=len(a)
    ac,bc=Counter(a),Counter(b)
    po=sum(x==y for x,y in zip(a,b))/n
    pe=sum(ac[k]*bc[k] for k in set(ac)|set(bc))/(n*n)
    return po,None if pe==1 else (po-pe)/(1-pe)

# 실제 시험에는 adjudication 이전의 독립 주석자 파일에서
# (claim_id, evidence_id, version) 기준으로 join한 값을 넣는다.
# 예시일 뿐 실제 합의 수치는 제공하지 않는다.
print("0 errors, one-sided upper bound",
      [(m,1-0.05**(1/m)) for m in (59,299)])
print("required independent pass count if no errors",
      [(r,ceil(log(0.05)/log(1-r))) for r in (.05,.01)])

# 실제 평가기의 예측과 사람 골드는 같은 ID, 버전, 구간을 join해야 한다.
# 검증 데이터와 임계값 보정 데이터를 섞지 않는다.
~~~

수식 및 공개 집계 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11739414/ ; https://doi.org/10.1177/001316446002000104 ; https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm

### 5.7 성공/실패 계약 및 전이 판정

다음 수용 조건은 사용자 승인 없이 제안한 초기 연구 계약이다. 시험 이전에 중요도, 허용차, 검정력에 따라 고정한다. 독립 검증이 없으면 자동 채택이 아닌 보조 검토에만 사용한다.

| 검증 질문 | 지표 및 시험 | 제안 방법의 무효/보류 조건 |
|---|---|---|
| 사람 간 판정 정의가 일치하는가? | 원래 독립 라벨의 κ, 일치율, 라벨별 혼동표; 원자화 및 구간 선택 합의 | 예를 들어 사전등록 κ 0.70에 미달하거나 중요 C/V 라벨 합의가 낮으면 금방 모델을 바꾸기보다 gold 지침 수정, 새 시험 필요. 수치는 제안이며 보편 표준 아님 |
| 의미·적격 검사가 실제 검증기 품질을 높이는가? | 고정 인용에서 B1/C1의 E vs non-E macro-F1, 고위험 false pass, 사람 R/P와 자동 R/P의 오차 | 독립 held-out 가족에서 C1이 유의미한 개선 없이 오류만 늘리거나 반박/예외 위반을 통과시키면 우월성 주장 기각 |
| 적격 근거 재순위가 실제 답변을 개선하는가? | 동일 후보 풀, 같은 k에서 A_rel, A_suff, U_suff, 인간 R/P 및 답변 요구 항목 충족률 | 충분 근거 확보만 늘고 실제 인용이 개선되지 않음, 또는 인용 정밀도/필수 답변 내용 저하로 recall만 상승하면 채택 보류 |
| 신규 판/언어/버전에도 유지되는가? | KO↔EN 방향별, 구용어·예외·실측·미해결 층별 점수와 그래프 버전 외부 홀드아웃 | 영어 또는 한 판에서만 개선되는 경우 범용 평가기 채택 기각 |
| 자동 승격이 안전한가? | 사전에 고정한 허용 위험에 대해 독립 통과 표본의 상한; coverage 동시 기록 | 위험 상한이 계약보다 높거나 coverage가 실용적 최저 기준 미달이면 사람이 검토. 전부 보류하여 위험 0이라고 주장하지 않음 |
| 실제 성능 향상이 반복되는가? | 오라클 근거 실험, 후보 순서만 바꾸는 제거 실험, 의미 검사/계산/버전 각 제거 실험 | 개선이 출처 문구 암기, 번역 중복, 미래 자료 누출, 더 큰 후보 예산 등 교란으로 설명되면 방법 개선 주장을 기각 |

짝 비교에서 질문 가족을 단위로 집계하고 부트스트랩 구간과 원시 건수를 함께 공개한다. 두 팔이 모두 같은 표본을 사용하되 번역과 같은 결정 계보의 군집을 통째로 재표집한다. 모델에 따라 재순위 학습 효과가 다르다는 2026 금융 연구와 도메인에 따라 모델 순위가 변하는 2026 교차 벤치마크 연구가 이러한 보류 조건의 근거다. https://aclanthology.org/2026.finnlp-1.32/ ; https://aclanthology.org/2026.emnlp-main.1915/ ; 짝 부트스트랩의 통계적 배경 https://doi.org/10.1214/aos/1176344552

## 6. 조사 한계 / not found

| 요청 근거 | 상태 |
|---|---|
| 관련성과 판정급 충분성 분리의 최근 금융 실증 | 발견: Park et al. 2026의 학회 초록과 서지. PDF 접근 실패, 세부 표/원자료 이용 약관 not found |
| 예외·복수 문단의 인간 근거 정답지 | 발견: ContractNLI, COLIEE(자료 신청 필요). 별도의 K104 규칙 그래프 정답지는 not found |
| 과학 범위 불일치·상반된 근거의 인간 분석 | 발견: SciFact-Open Table 4/5, PDF 페이지 이미지와 텍스트 확인 |
| 표·시계열 계산 및 근거 구간 주석 | 발견: FinQA, TSVer, SciClaimEval. TSVer Ev²R 초록과 PDF 수치 불일치의 원인 not found |
| 2026 교차 도메인 자동 검증 비교 | Usmanova et al. 학회 초록 확인. 원문 상세 접근 실패; 모델별 개별 예측과 실행 재현 not found |
| SciClaimEval 전체 공유과제 데이터 | 공식 공개 예정 2026-12-11. 조사일 현재 공개 완료 not found |
| 출처의 지지·반박이 실제 물리적 진실 또는 정책 경제 효과를 보장한다는 자료 | not found |
| 한영 구용어·조건·그래프 버전 및 의사결정 상태를 포함한 공개 산업 gold | not found |
| 실제 K104 독립 사람 합의, qrel/claim-evidence gold, 모델별 R/P, 보정 임계값, 실제 held-out 비교 결과 | not found |
| 모든 공개 데이터셋의 원문 재배포·상업 사용 권한 전수 확인 | not found. 확인 가능한 공식 표기만 기재 |
| 적격 근거 등급의 산업 공통 합격선 및 최적 오류비용 | not found. 본문 수치 예시는 제안 또는 산술 검산 |

이번 보고서는 전수 문헌고찰이나 직접 모델 실행의 결과가 아니다. 기존 보고서에서 이미 다룬 일반 방법은 필요한 수식 및 비교 정의에서만 참조했다. 새로운 문헌으로 선정한 것 중 원문에 접근하지 못한 것은 접근 한계를 표기했다. 표의 원천 수치는 해당 저자들의 실험 조건에 국한되며 특히 2026 금융 연구의 전체 주석 규칙과 원시 분모를 추측하지 않았다. 프로젝트가 요청하지 않은 구체 설계(슬롯, 판정급 변형 지표, 120가족 예시, 손실과 자동 통과 계약)는 모두 검증 대상인 제안이다.

## 7. 이웃 분야 시각이 우리 사례를 바꾸는 점 → 출처

| ID | K104에 추가할 권고 | 근거 URL |
|---|---|---|
| K104-A01 | 질의–문서 관련성과 주장–근거의 판정급 충분성을 독립 gold로 두고 확보·순서·사용을 따로 측정 | https://aclanthology.org/2026.finnlp-1.32/ ; https://link.springer.com/article/10.1007/s12626-026-00199-9 |
| K104-A02 | 의료 PICOT을 대상/정책/비교/결과/기간/상태/예외로 변환해 원자 주장의 의미와 범위 보존 | https://www.nature.com/articles/s41597-025-04417-x ; https://academic.oup.com/jamiaopen/article/7/1/ooae021/7612234 |
| K104-A03 | 근거의 구체성, 양화사, 범위 불일치와 동일 범위 모순을 구분하고 공개 과학 음성으로 검증 | https://aclanthology.org/2022.findings-emnlp.347.pdf ; https://github.com/dwadden/scifact-open |
| K104-A04 | 규칙 본문과 정의·예외·승인을 함께 검색하고 사람에게 충분 근거 집합을 판정하도록 함 | https://aclanthology.org/2021.findings-emnlp.164/ ; https://stanfordnlp.github.io/contract-nli/ ; https://coliee.org/COLIEE2025/tasks/task2 |
| K104-A05 | 표/그래프/시계열의 구간, 단위, 분모, 계산 프로그램을 근거로 저장 | https://aclanthology.org/2021.emnlp-main.300/ ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://aclanthology.org/2026.lrec-1.864/ |
| K104-A06 | 의미상 인용 지지, 근거 품질, 물리 모델 신뢰성, 승인 계약을 별도 상태로 관리 | https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14 ; https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |
| K104-A07 | 옛 용어와 한영 검색을 같은 질문 가족으로 봉인하고 방향별 성능, 원문 근거 판정을 별도 계측 | https://aclanthology.org/2025.semeval-1.323/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13095985/ |
| K104-A08 | 단순 기준선, 고정 NLI, 구조적 검증, 판정급 재순위, gold-evidence 오라클을 같은 입력에서 비교 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11739414/ ; https://aclanthology.org/2026.finnlp-1.32/ ; https://aclanthology.org/2026.emnlp-main.1915/ |
| K104-A09 | 사람의 독립 합의와 조정 전 라벨을 남기고 무인용/반박/조건 위반을 분모에서 누락하지 않음 | https://doi.org/10.1177/001316446002000104 ; https://aclanthology.org/2025.emnlp-main.1519/ ; https://aclanthology.org/2023.findings-emnlp.467/ |
| K104-A10 | 자동 통과에 대해 오류 위험과 coverage의 trade-off를 보정·독립 시험하고 실패 시 검토로 전환 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://arxiv.org/abs/2110.01052 ; https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm |

