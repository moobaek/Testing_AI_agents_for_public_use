---
id: R005-webgpt
question_id: R005
domain: requirements-engineering
source: webgpt
title: 요구사항 모호성·스멜 탐지
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #5 — 문장 스멜을 확정 결함과 구분하고 근거가 있는 수정 후보만 개발 에이전트에 전달한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R005 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R005 연구보고서 — 자연어 요구사항 냄새와 모호성 탐지의 신뢰도: 실제 해석을 바꾸는 결함을 어떻게 구별할 것인가

- 조사일: 2026-11-29
- 연구 질문: 고전적 자연어 요구사항 냄새(requirements smell) 및 모호성 탐지기는 실질적 해석 차이를 얼마나 잘 발견하는가?
- 대상: 대화 발화 → 요구사항 → 결정 → 설계 조각 → 체크리스트 → 코드 변경 → 시험 실행 → 채택 판정을 지식 그래프로 연결하는 소규모 AI 에이전트 개발 관리 시스템.
- 조사 방식: 지정된 세 논문 원문, 관련 학술 논문·대학 공개 저자 원고, 공식 표준·가이드 및 W3C 권고안의 공개 자료를 일반 웹 검색으로 대조하였다. 딥리서치 도구는 사용하지 않았다. 탐색적 문헌 조사이며 완전한 체계적 문헌고찰이나 재현 실험은 아니다.
- 판정 표기: **[실증]** 해당 연구에서 관측한 결과(외적 타당성은 별도), **[관행/표준]** 가이드 또는 표준의 규범적 권고(효과 크기 보증 아님), **[쟁점]** 정의·평가·일반화에 대한 불확실성, **[제안]** 우리 시스템에 적용하기 위한 설계 가설, **not found** 이번 조사에서 확인하지 못한 근거.
- 가정: 원문 발화와 승인 요구사항의 버전은 별도로 저장되고, 용어·설계·시험의 안정된 ID와 관계 타입을 만들 수 있으며, 변경 작성자와 최종 승인자는 구별할 수 있다. 이는 제공된 시스템 설명에 기반한 설계 전제이지 외부 연구의 결과가 아니다. 예제 문장·예제 값·심각도 정책은 모두 이 보고서의 설명용 제안이며 실제 레포에서 검증한 데이터가 아니다.

## 0. 결론

**채택 권고: 냄새 탐지기를 경량 검토 후보 생성기로 채택한다. 의미 판정기나 승인 차단기로 단독 채택하지 않는다.**

1. Femmer 등의 Smella 실험에서 평균 정밀도는 59%, 평균 재현율은 82%였다. 그러나 이 수치는 정의한 냄새에 대한 탐지 성능이다. 실질적으로 해석·합격 조건이 달라지는 결함 전체에 대한 재현율이 아니다. 출처: https://arxiv.org/abs/1611.08847 ; https://doi.org/10.1016/j.jss.2016.02.047
2. Yang 등의 대명사 연구는 독자의 해석 선택 분포를 정답의 일부로 사용했다. 높은 재현율을 얻어도 정밀도는 모호성 허용 임계값에 크게 의존했다. 출처: https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf
3. Gleich 등의 탐지 실험에서는 무엇을 정답으로 인정하느냐에 따라 성능이 크게 바뀌었다. 독립적인 인간 판단과 문장 규칙 준수는 동일한 기준이 아니다. 출처: https://wwwbroy.in.tum.de/publ/papers/REFSQ10.pdf
4. 모호한 문장 수가 실제 장애 수를 직접 예측한다는 보장은 없다. de Bruijn과 Dekkers의 단일 산업 사례가 반례다. 출처: https://doi.org/10.1007/978-3-642-14192-8_21
5. 문헌 전체도 아직 측정 기준의 실증적 정립이 부족하다. Montgomery 등의 체계적 매핑은 105개 연구에서 개선 기법에 비해 품질 속성의 근거 기반 정의·평가 연구가 적음을 지적했다. 출처: https://link.springer.com/article/10.1007/s00766-021-00367-z

[제안] 우리 팀의 목표는 경고 0개인 문서가 아니라 **승인 시점에 중요한 해석의 분기가 해결되고, 누가 무엇을 근거로 결정했는지 추적 가능하며, 검증 가능한 합격 조건이 남아 있는 요구사항**이다. 이에 따라 탐지 결과, 해석 후보, 실제 결함, 해결 여부, 시험·채택 판정을 서로 다른 노드로 관리해야 한다.

## 1. 용어와 분류

### 1.1 모호성, 모호함, 불완전성, 결함의 구별

Kamsties와 Paech(2000, International Conference on System and Software Engineering and their Applications, *Taming Ambiguity in Natural Language Requirements*)는 관련 요구공학 문맥을 아는 독자에게도 복수 해석이 남는 경우를 문제로 삼는다. 문맥은 요구사항 문서, 응용 분야, 시스템, 개발 환경을 포함한다. 이들의 구별에 따르면 genuine ambiguity는 이산적으로 다른 독해를, vagueness는 경계가 흐린 연속적인 독해를, generality는 의도적으로 세부를 정하지 않은 상위 개념을 가리킨다. 출처: https://prof.kamsties.com/download/icssea2000.pdf

Berry, Kamsties, Krieger(2003, *From Contract Drafting to Software Specification: Linguistic Sources of Ambiguity — A Handbook*, 대학 공개 핸드북)는 자연어 명세와 계약의 언어적 다의성 및 작성상 문제를 체계적으로 다룬다. 출처: https://cs.uwaterloo.ca/~dberry/handbook/ambiguityHandbook.pdf

다음 표는 이들 분류와 Femmer(2017)의 냄새 개념을 우리 용어로 재구성한 것이다. 한국어 예문은 창작 예시다. 범주들은 상호 배타적이라고 가정하지 않는다.

| 구분 | 판별 기준 | 예시 | 결함이 아닌 경우/필요한 문맥 | 근거 |
|---|---|---|---|---|
| 어휘적 모호성(lexical ambiguity) | 동일 표현에 복수 의미가 존재 | ‘판을 갱신한다’: 현황판/시뮬레이션 판 | 버전 고정 용어집이 유일한 개념 ID를 지정 | https://prof.kamsties.com/download/icssea2000.pdf ; https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf |
| 통사적 모호성(syntactic ambiguity) | 동일 어휘열이 복수의 문법 구조를 허용 | ‘새 설계와 시험 기록을 표시한다’: 새가 양쪽에 걸리는가 | 두 구조가 같은 객체·동작을 지시 | https://cs.uwaterloo.ca/~dberry/handbook/ambiguityHandbook.pdf |
| 의미적 모호성(semantic ambiguity) | 같은 구조라도 수량·부정·논리·시간 등의 범위가 다름 | ‘모든 에이전트는 하나의 검토를 받는다’: 각자 다른 검토/공통 검토 | 수량화 범위가 정의된 경우 | https://cs.uwaterloo.ca/~dberry/handbook/ambiguityHandbook.pdf ; https://arxiv.org/abs/2109.02063 |
| 화용적 모호성(pragmatic ambiguity) | 상황·공유 지식·의도에 따라 실제 지시나 행동이 달라짐 | ‘기존 방식대로 자동 승인한다’ | 명시적으로 채택한 정책 버전과 적용 범위를 참조 | https://prof.kamsties.com/download/icssea2000.pdf ; https://wwwbroy.in.tum.de/publ/papers/REFSQ10.pdf |
| 지시/대용 모호성(referential/anaphoric ambiguity) | 대명사·지시어 등이 지시하는 선행 대상이 다름 | ‘검토자가 작성자를 확인하고 그 기록을 승인한다’ | 서로 다른 명사구가 동일 개체 ID에 귀속 | https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf |
| 모호함/막연함(vagueness) | 개념은 같지만 경계나 수준의 판정이 불명확 | ‘충분히 빠르게’ | 별도 합격 기준에 측정법·임계값이 있음 | https://prof.kamsties.com/download/icssea2000.pdf ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ |
| 일반성(generality) | 하위 구현 선택을 열어 둔 넓은 표현 | ‘검색 기능을 제공한다’ | 설계 자유가 요구 목적이며 하위 요구에서 합격 조건 규정 | https://prof.kamsties.com/download/icssea2000.pdf |
| 불완전성(incompleteness) | 필요한 사실·조건·관계가 빠짐 | ‘승인 요청을 저장한다’에 저장 실패 대응 없음 | 해당 조건이 적용되지 않거나 다른 승인 요구사항으로 위임됨 | https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ |
| 요구사항 냄새(requirements smell) | 잠재 품질 결함을 가리키는 관측 가능한 표현상 징후 | ‘가능한 한’, ‘적절한’, 불명확한 참조 | 문맥상 타당한 약속 또는 비규범적 설명 | https://arxiv.org/abs/1611.08847 |

[쟁점] 의미·통사·화용의 경계는 연구마다 다를 수 있다. 예를 들어 대명사 문제를 어휘/통사/별도의 지시 범주로 처리할 수 있다. 따라서 분류 ID를 고정하되 복수 태깅을 허용한다. Montgomery 등의 매핑에서 12개 상위 품질 속성과 111개 하위 유형이 식별되었다는 사실은 여러 정의가 공존하는 상황을 보여준다. 출처: https://link.springer.com/article/10.1007/s00766-021-00367-z

### 1.2 고전 냄새 분류: Smella

Femmer, Méndez Fernández, Wagner, Eder(2017, *Journal of Systems and Software*, 123, 190–213, *Rapid quality assurance with Requirements Smells*; 2016 공개 사전원고)는 ISO/IEC/IEEE 29148의 당시 언어 기준을 바탕으로 냄새를 구체화했다. 아래는 논문 §3.2의 분류를 한국어로 요약하고 프로젝트 예시를 추가한 것이다. 이 분류를 현행 ISO 표준의 전문 그대로라고 주장하지 않는다. 출처: https://arxiv.org/pdf/1611.08847 ; https://doi.org/10.1016/j.jss.2016.02.047

| 논문 범주 | 대상 및 탐지 신호 | 우리 예시 | 반드시 확인할 것 |
|---|---|---|---|
| Subjective Language | 주관적 판단에 의존하는 어휘 | 편리하게, 직관적으로 | 사용자군·과업·평가 기준 |
| Ambiguous Adverbs and Adjectives | 정도가 불특정한 부사·형용사 | 거의 항상, 상당히, 최소한의 | 단위·경계·조건 |
| Loopholes | 의무 이행 범위를 약화시키는 표현 | 가능하면, 가급적 | 예외 조건·예외 결정권 |
| Open-ended, Non-verifiable Terms | 검증할 경계가 정해지지 않은 표현 | 충분한, 필요에 따라 | 객관적 합격 조건 또는 정책 링크 |
| Superlatives | 최상급 표현 | 최상의, 가장 효율적인 | 비교 집합·목적함수·제약 |
| Comparatives | 비교급 표현 | 이전보다 빠르게 | 기준 버전·지표·방향·차이 |
| Negative Statements | 제공하지 않을 동작에 대한 부정 | 자동으로 승인하지 않는다 | 필요한 경우 대체 동작·실패 처리; 정당한 금지 조항은 유지 |
| Vague Pronouns | 지시 대상이 불명확한 대명사 | 이것, 해당, 그 | 후보 개체의 구별/동일성 |
| Incomplete References | 따라갈 수 없는 참조 | 위 규칙, 이전 결정 | URI·ID·버전·실제 그래프 해석 가능 여부 |

논문 구현에는 incomplete references가 포함되지 않았다. 그러므로 위 9종 전체에 대해 82%의 재현율을 보였다고 해석하면 안 된다. 출처: https://arxiv.org/pdf/1611.08847

[관행/표준] ISO/IEC/IEEE 29148:2018의 공개 서지 및 범위는 요구공학 과정과 정보 항목을 규정한다. 원문 전문은 이번 조사에서 확보하지 못했다(not found: 유료 본문 전체의 직접 대조). NASA Systems Engineering Handbook Appendix C는 명료성·완전성·일관성·추적성·검증 가능성 등을 체크하도록 권고한다. 출처: https://www.iso.org/standard/72089.html ; https://standards.ieee.org/ieee/29148/6937/ ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/

### 1.3 해로운(nocuous) 모호성과 무해한(innocuous) 모호성

Yang, de Roeck, Gervasi, Willis, Nuseibeh(2011, *Requirements Engineering* 16, 163–189)는 대명사 선행 대상 선택의 인간 판단 분포로 잠재적 위해성을 조작적으로 정의했다. 이 연구의 판정은 실제로 발생한 사고나 비용이 아니라 독자 간 해석 불일치의 지표다. 출처: https://doi.org/10.1007/s00766-011-0119-y ; https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf

논문 §2.2.2를 식으로 옮기면:

$$
p_j=\frac{n_j}{N},\qquad p_{\max}=\max_{j\in A}p_j
$$

$$
\operatorname{Nocuous}_{\tau}(I)=
\begin{cases}
0 & p_{\max}>\tau,\\
1 & p_{\max}\le\tau.
\end{cases}
$$

- I: 평가할 대용 표현 사례; A: 후보 명사구(선행사)의 집합; j: 후보 인덱스; n_j: 후보 j를 선택한 판단 수; N: 해당 사례의 전체 판단 수(확신하지 못함 포함); p_j: 후보 선택 비율(무차원); τ: 모호성 허용을 나타내는 합의 임계값(무차원), 논문의 정의 범위는 0.5 < τ ≤ 1.
- 논문 정의는 엄격한 초과(>)로 서술되어 있다. 단, 논문 Table 11에서 τ=1일 때 baseline precision이 0.80이어서 이 정의를 문자 그대로 적용한 전원 nocuous 판정과 일치하지 않는다. 경계값의 구현 처리(동률·만장일치 포함)를 재현할 코드의 확인: not found. 따라서 본 보고서는 τ=1의 숫자를 구현 기본값으로 사용하지 않는다. 출처: https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf
- [제안] 같은 개체를 가리키는 후보들은 명사구 문자열 수가 아니라 개체 ID별로 먼저 병합한다. 비슷한 뜻이라고 자동 병합하지 않는다. 서로 다른 버전·권한·물리량은 별도 후보로 유지한다.
- [제안] 독자가 같은 해석을 골라도 작성자 의도와 다를 수 있으므로, 독자 간 합의와 승인 의도 일치 여부를 분리한다.

본 연구의 개념에서 출발하되, 우리에게 중요한 것은 해석이 실제 의무·금지·허용·합격 조건·변경 대상에 미치는 차이다. 이를 다음과 같이 별도로 정의한다.

$$
M(r,c)=\mathbf{1}\{\exists i,j\in I(r,c),\; \exists x\in X_c:\; B(i,x)\ne B(j,x)\}
$$

[제안] r은 요구사항 버전, c는 승인된 문맥 스냅숏, I(r,c)는 그 문맥과 양립 가능한 해석의 집합, X_c는 적용되는 입력·상태·시나리오의 집합, B(i,x)는 해석 i에서 x에 요구되는 동작/허용 집합/합격 판정의 의미적 표현이다. 1은 존재, 0은 해당 반례가 발견되지 않았다는 뜻이다. 운영 환경에서 모든 I와 X를 완전하게 열거할 수 있다고 가정하지 않는다. 자동 탐지에 의한 M=0 증명으로 간주하지 않는다. 예컨대 '검토자만 승인'에서 동일 에이전트의 두 역할이 가능하다면 허용 집합이 달라지므로 반례를 작성할 수 있다.

[제안] 세 가지 독립 축을 기록한다.

| 축 | 값 예 | 의미 |
|---|---|---|
| 냄새 존재 여부 | true / false / uncertain | 규칙의 언어적 징후가 실제로 있는가 |
| 문맥상 해석 분기 | distinct / equivalent / unknown | 승인 문맥 적용 후 서로 다른 의미가 남는가 |
| 실질 영향 | material / immaterial / unknown | 구현 또는 시험 결과를 바꿀 반례가 있는가 |

세 축을 구분하는 근거: https://arxiv.org/abs/1611.08847 ; https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; https://doi.org/10.1007/978-3-642-14192-8_21

## 2. 탐지 성능을 어떻게 측정해야 하는가

### 2.1 혼동행렬과 정밀도·재현율

Yang(2011) §7은 precision, recall, F-measure, accuracy를 사용한다. 아래 식은 그 표준 이진 분류 정의를 확장한 것이다. 출처: https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; scikit-learn 공식 지표 문서 https://scikit-learn.org/stable/modules/model_evaluation.html (표준 지표 참조).

먼저 양성의 정의를 고정한다: A 실재 냄새, B 문맥상 nocuous ambiguity, C 실질 영향 있는 결함 중 하나. 하나의 성능값에 섞지 않는다. 단위는 문장/요구사항 버전/텍스트 구간+규칙/개념 쌍 중 하나를 사전 명시한다.

| 실제(독립 판정) / 탐지 | 양성 경고 | 음성/무경고 |
|---|---:|---:|
| 양성 | TP: 참양성 | FN: 거짓음성 |
| 음성 | FP: 거짓양성 | TN: 참음성 |

모든 기호는 고정된 모집단에서 센 건수(정수)이며, 분모가 0일 경우 결과는 N/A로 보고한다.

$$
P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN},\quad FPR=\frac{FP}{FP+TN},\quad FNR=\frac{FN}{FN+TP}
$$

$$
FDR=\frac{FP}{TP+FP}=1-P,\quad
\mathrm{Specificity}=\frac{TN}{TN+FP},\quad
\mathrm{Accuracy}=\frac{TP+TN}{TP+FP+FN+TN}
$$

$$
F_{\beta}=(1+\beta^2)\frac{PR}{\beta^2P+R},\quad
F_1=\frac{2PR}{P+R},\quad F_2=\frac{5PR}{4P+R}.
$$

P, R, FPR(거짓양성률), FNR(거짓음성률), FDR(경고 중 오탐 비율), Specificity(특이도), Accuracy(정확도), Fβ는 무차원; β는 양수의 재현율 선호 가중치. F2에서는 재현율에 더 높은 가중치를 둔다.

**중요:** P=0.59이면 같은 집계 방식의 경고 중 오탐 비율은 0.41이지만, 전체 정상 대상 중 경고 비율인 FPR을 0.41이라고 하면 틀린다. TN을 조사하지 않았다면 FPR을 구할 수 없다. 또한 문헌의 평균 정밀도와 평균 재현율을 대입해 얻은 F1은 각 범주 F1의 평균과 일반적으로 다르다(수학적으로 비선형 평균). 아래 연구별 FPR은 완전 혼동행렬이 확인되지 않은 경우 not found로 표시한다.

[제안] 범주 k의 TP_k, FP_k, FN_k, TN_k를 별도로 저장한다. micro-P=ΣTP_k/(ΣTP_k+ΣFP_k), macro-P=(ΣP_k)/K (정의된 K개 범주), recall도 같은 방식으로 집계한다. 다중 태그 때문에 합계가 실제 요구사항 수와 일치하지 않을 수 있으므로 버전 단위 결과도 따로 보고한다.

### 2.2 낮은 실제 결함 비율에서 오탐이 증가하는 이유

총 평가 대상 N, 결함 사전비율 π=(TP+FN)/N, 검출 민감도 r=R, 거짓양성률 f=FPR라고 정의하면:

$$
P=\frac{r\pi}{r\pi+f(1-\pi)}.
$$

이는 혼동행렬 정의로부터 직접 유도한 식이다(실측이 아님). 예시 가정: 요구사항 1,000건, 실질 결함 비율 5%, 재현율 80%, FPR 10%. TP=40, FN=10, FP=95, TN=855, 정밀도=40/135≈29.63%. 경고 135건 중 95건은 실제 결함이 아니다. 높은 민감도만으로 검토 업무가 줄어든다고 주장할 수 없다. 실질 결함이 희귀할수록 낮은 FPR과 재검토 비용이 중요하다.

### 2.3 주석 일치도와 합의 정답의 함정

Cohen(1960, *Educational and Psychological Measurement* 20(1), 37–46)의 명목 범주 일치도:

$$
\kappa=\frac{p_o-p_e}{1-p_e},\quad
p_o=\frac{\sum_c n_{cc}}{N},\quad p_e=\sum_c p_{1c}p_{2c}.
$$

c는 범주, n_cc는 두 판정자가 동일하게 c로 분류한 수, N은 공통 판정 대상 수, p_1c와 p_2c는 판정자별 c의 주변 비율, p_o는 관찰 일치율, p_e는 독립 주변 분포 가정에서 기대하는 우연 일치율. p_e=1이면 κ는 정의되지 않는다. 출처: https://doi.org/10.1177/001316446002000104

[제안] 주석자는 먼저 독립 평가하고 불일치는 그대로 보존한 뒤 중재한다. 작성자가 주석을 제공할 수는 있지만 자기 변경의 최종 정답/승인을 혼자 정할 수 없다. 원래 일치도와 중재 후 골드를 구별한다. 문장만 본 경우와 그래프 문맥을 본 경우를 별도 세션으로 기록하고, 판정의 근거와 관련 사실 ID를 남긴다.

## 3. 실증 연구 비교

### 3.1 핵심 연구와 결과

수치는 각 연구가 사용한 단위와 정답에 대한 것이다. 서로 다른 실험을 단순 평균하지 않는다. 원문에서 확인하지 못한 경우 not found로 표시하였다.

| 연구(저자, 연도, 학술지/학회) | 평가 대상·정답 | 관측 결과 | 한계/판정 | 원문 |
|---|---|---|---|---|
| Femmer, Méndez Fernández, Wagner, Eder, 2017, JSS | 3개 산업 맥락 및 대학 자료, 정의된 냄새 | 평균 P=0.59, R=0.82 | 해로운 결함 전체의 P/R 및 FPR: not found | https://arxiv.org/abs/1611.08847 ; https://doi.org/10.1016/j.jss.2016.02.047 |
| Yang, de Roeck, Gervasi, Willis, Nuseibeh, 2011, Requirements Engineering | 11개 문서, 후보 선행사 복수인 200개 사례, 독자 선택 | τ=.8에서 P=.5614, R=.9785, F2=.8548 (확장 모델, weak thresholds) | 사전 선별된 대용 사례 내부 성능, FPR: not found | https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf |
| Chantree, Nuseibeh, de Roeck, Willis, 2005, Open University Technical Report 2005/03 (관련 후속 IEEE RE 2006) | 52개 등위접속 사례, 무해한 경우를 양성으로 정의 | 39/52 accuracy=75%; 무해 양성 P=71.4%, R=96.8% | 해로운 양성 P/R로 옮겨 쓸 수 없음; 소표본 | https://oro.open.ac.uk/90165/1/TR2005_03.pdf ; https://doi.org/10.1109/RE.2006.31 |
| Gleich, Creighton, Kof, 2010, REFSQ, 218–232 | 인간 검토 및 작성규칙 기준 영어/독일어 문서 | 원래 인간 기준 영어 P=47%, R=55%; 독일어 P=34%, R=53% | 정답 재정의 시 값 급변; 실질 영향 검증 FPR: not found | https://wwwbroy.in.tum.de/publ/papers/REFSQ10.pdf ; https://doi.org/10.1007/978-3-642-14192-8_20 |
| Osama, Zaki-Ismail, Abdelrazek, Grundy, Ibrahim, 2020, IEEE ICSME, 651–661 | 126개 요구사항, CoreNLP 복수 구문 분석과 점수 필터 | 평균 P=65%, R=99% | 저자 소속 대학 공개 초록에서 확인; 상세 주석 합의·외부 검증·FPR: not found | https://doi.org/10.1109/ICSME46990.2020.00067 ; https://research.monash.edu/en/publications/score-based-automatic-detection-and-resolution-of-syntactic-ambig/ |
| Wang, Manotas Gutiérrez, Winbladh, Fang, 2013, NLDB | 4개 SRS의 용어 및 용어 쌍, 전문가 주석 | 과부하 용어 탐지 테스트 P@10=.2~.6, R@10=.18~.57 | 순위 지표이고 전체 문장 결함 P/R 아님 | https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf |
| de Bruijn, Dekkers, 2010, REFSQ, 233–247 | 네덜란드어 산업 프로젝트 102개 요구사항 및 장애 원인 분석 | 분석한 40개 이슈 중 모호성 원인 1개 | 단일 사례; 일반 위험도 추정 불가 | https://pure.uva.nl/ws/files/9260433/155259_Ambiguity_in_Natural_Language_Software_Requirements_A_Case_Study.pdf |
| Massey, Rutledge, Antón, Swire, 2014, IEEE RE | 17명, 규제 문서 104줄, 인간 평가 | 문단 모호성 여부 Fleiss κ=.0446; 구현 가능 판단 κ=.0052 | 법규 문맥이며 소규모; 인간 골드 자체의 불확실성 | https://userpages.umbc.edu/~akmassey/documents/papers/akmassey-re2014.pdf |
| Fischbach, Frattini, Méndez, Unterkalmsteiner, Femmer, Vogelsang, 2021, PROFES, 85–102 | 요구공학 실무자 104명, 조건절 12개 | 필요조건인지 충분조건인지에 대한 해석 불일치 | 탐지기 P/R 실험은 아님 | https://arxiv.org/abs/2109.02063 ; https://doi.org/10.1007/978-3-030-91452-3_6 |

### 3.2 Smella: 어떤 냄새가 믿을 만한가

[실증] Femmer 등의 §6.2.3–6.2.4는 기술적 정탐과 실무적 관련성을 별도로 평가한다. 정밀도 평가에 616개 경고 표본, 재현율 평가에 약 16,200단어에서 수동 발견한 200개 냄새를 사용했다. 일부 모호성 관련 범주를 재현율 평가에서 묶었다. 최초 Cohen κ=.53에서 분류 기준 조정 후 .72, 별도의 재분류 일치율 88%를 보고했다. 출처: https://arxiv.org/pdf/1611.08847 (Tables 7–9, §6.3).

| 냄새 그룹 | 보고된 정밀도/재현율 | 우리 시스템에서의 처리 제안 |
|---|---|---|
| 주관 표현 | P=.96 | 규범 요구사항이면 기준 존재 확인 |
| 검증 불가 표현, 예외성 표현, 모호한 형용사/부사 | P=.70~.81 | 적용 범위·객관 기준·예외 조건 질의 |
| 비교급/최상급 | P 약 .5; 비교급 R=.95; 최상급 R=.50 | 수치 조건인지, 비교 기준이 빠진 것인지 분리 |
| 부정문/모호한 대명사 | P 약 1/3~1/4; 대명사 최저 | 일괄 경고 차단 금지, 지시 그래프 확인 |
| 평가한 다섯 재현율 그룹 | 평균 R=.82; 네 그룹 .84~.95 | 조사 범위 이외 냄새로 일반화 금지 |
| 불완전 참조 | 구현하지 않음 | 그래프 ID 해석 규칙으로 별도 구현 |

출처: https://arxiv.org/pdf/1611.08847 (수치는 원문 서술의 그룹·반올림을 보존; 표의 모든 범주별 정확한 분자·분모는 이번 조사에서 확인하지 못한 항목은 not found).

[실증] TechDivision 실무자에게 제시한 20건 중 65%는 관련성이 있다고 평가했고, 50%는 조치할 의향, 40%는 즉시 조치할 의향이었다. 사용자 스토리 이유 부분에 있는 경고는 덜 중요하다고 평가되기도 했다. 이는 의견 조사이지 실제 장애 예방 효과나 작업 절감율의 측정이 아니다. 출처: https://arxiv.org/pdf/1611.08847 (§6.2.4).

[해석] 독일어 형태 분석·품사 오류 및 문맥을 무시한 비교 조건은 오탐을 낳았다. 표제어/활용형 분석 실패는 누락을 발생시켰다. 출처: https://arxiv.org/pdf/1611.08847 (§6.2.3). 한국어 채팅의 생략, 프로젝트 약어, 혼합 언어에 똑같은 수치가 적용된다는 근거: not found.

### 3.3 Yang: 합의 임계값에 따른 변화

[실증] Yang 등은 38명의 참여자에게 사례당 최소 13개의 해석 판단을 수집했다. Naive Bayes/WEKA와 선행사 선호 휴리스틱, 명사구 공동지시 분석을 적용하고 5-fold 교차 검증을 수행했다. 출처: https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf (§2.2, §5–7).

| τ | 확장 weak-threshold P | R | F2 | 모든 후보 사례 경고 baseline P | baseline R |
|---:|---:|---:|---:|---:|---:|
| 0.50 | .2405 | .9500 | .5974 | .1000 | 1.0 |
| 0.70 | .4388 | .9841 | .7881 | .3300 | 1.0 |
| 0.80 | .5614 | .9785 | .8548 | .4800 | 1.0 |
| 0.90 | .6737 | .9837 | .9008 | .6250 | 1.0 |
| 1.00 | .8201 | .9937 | .9533 | .8000 | 1.0 |

원문 Table 11에서 발췌한 실험 수치(τ=.50과 1.00은 정의의 경계 문제를 함께 읽어야 함). 출처: https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf

[해석] τ=.8의 모델은 baseline 대비 정밀도 +8.14%p이며 재현율 -2.15%p다(표에서 직접 계산). 높은 τ는 양성 정의 자체를 넓힌다. 그러므로 τ=.9의 정밀도가 τ=.7보다 높다는 이유만으로 운영 모델이 더 우수하다고 볼 수 없다. 서로 다른 정답을 평가하기 때문이다. 사전 선별되지 않은 요구사항 전체에서 후보 추출 누락까지 포함한 end-to-end 재현율: not found.

[실증/한계] 연구에서 공동지시 관계를 무시하면 서로 다른 명사구를 골랐어도 동일한 객체를 지시하는 경우를 해롭다고 잘못 분류할 수 있었다. 설문에서 독자에게 주변 맥락이 제한된 점도 저자들이 명시한 외적 타당성 위협이다. 출처: https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf (§5, §8).

### 3.4 Gleich: 정답 기준을 바꾸면 47%가 95%로 변한다

[실증] Gleich 등은 사람의 표시 집합 E, 도구 결과 T와 best-practice에 근거한 추가/제외 항목(BP+, BP−)을 이용해 성능을 계산했다. 아래는 원문 표에서 일부를 옮긴 것이다.

| 언어 | 참조 기준 | P(%) | 단순 R(%) | 심각도 가중 R(%) |
|---|---|---:|---:|---:|
| 영어 | E | 47 | 55 | 64 |
| 영어 | (E ∪ BP+) ∖ BP− | 95 | 86 | 86 |
| 독일어 | E | 34 | 53 | 52 |
| 독일어 | (E ∪ BP+) ∖ BP− | 97 | 86 | 86 |

E는 인간 검토자가 표시한 집합; BP+는 인간이 표시하지 않았지만 작성 규칙상 문제인 항목; BP−는 사람의 표시가 규칙상 문제라고 보기 어려운 항목; P=정밀도, R=재현율. 출처: https://wwwbroy.in.tum.de/publ/papers/REFSQ10.pdf (§5 및 결과 표).

[쟁점] 규칙에 근거한 항목은 정당한 평가 기준일 수 있으나, 사람이 실제 다르게 해석했는지와는 별개다. 정답에 도구와 유사한 규칙을 추가하면 순환적 평가 위험도 존재한다. 이는 저자 부정행위를 뜻하지 않으며 본 보고서의 평가 설계상 주의다. 원래 기준으로 평가한 결과와 재정의한 결과를 모두 유지하고, 승인자가 실제로 바꾼 합격 조건에 대한 평가를 별도로 수행해야 한다.

### 3.5 용어의 다의성 및 동의어 탐지

Wang 등(2013, NLDB)의 구분: overloaded ambiguity는 한 개념 표현이 복수 의미에 사용됨, synonymous ambiguity는 같은 의미가 서로 다른 표현으로 사용됨. 저자들은 문맥·표현 패턴 등을 사용하여 후보 순위를 만든다. 출처: https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf

| 프로젝트 | 후보 개념 수 | overloaded로 판정 | synonymous 쌍 |
|---|---:|---:|---:|
| PI | 80 | 8 | 9 |
| PII | 66 | 23 | 3 |
| PIII | 143 | 11 | 7 |
| PIV | 57 | 7 | 6 |

출처: 같은 논문 Table 2. 5명 평가자가 교차 평가했고 프로젝트별 최소 3개 판정, 2명 이상 동의하는 방식으로 최종 주석을 만들었다. 인간 주석을 번갈아 기준으로 삼은 MAP@10도 대략 0.5 수준이었다(Table 7). 이는 κ가 아니라 순위 평가 지표다. 출처: https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf

| 테스트 프로젝트 | overloaded 방법 P@10 | R@10 | 비교 baseline P@10 | R@10 |
|---|---:|---:|---:|---:|
| PII | .6 | .26 | .5 | .22 |
| PIII | .2 | .18 | .1 | .09 |
| PIV | .4 | .57 | .1 | .14 |

출처: https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf (Table 4).

순위 지표의 정의(일반적 이진 관련성 평가; 위 연구의 표제와 비교):

$$
P@k=\frac{\sum_{i=1}^k rel_i}{k},\qquad R@k=\frac{\sum_{i=1}^k rel_i}{N_{rel}}.
$$

rel_i=순위 i의 후보가 관련 있으면 1, 아니면 0; k=검토 순위 절단점; N_rel=골드에서 관련 있는 전체 항목 수. AP@k의 정규화 분모는 구현마다 달라질 수 있으므로 우리 실험에서는 AP@k=Σ(P@i·rel_i)/min(k,N_rel), i=1..k를 사전 등록하고 MAP@k는 해당 AP의 평균으로 한다. 이 정규화가 Wang 논문 구현과 정확히 일치하는지: not found. P@10은 10개 후보를 검토하는 데 유용하지만, 모든 용어 결함을 찾았는지의 지표가 아니다.

Ferrari, Esuli, Gnesi(2018, IEEE AIRE, *Identification of Cross-domain Ambiguity with Language Models*)는 분야별 언어 모델의 단어 임베딩 사용 차이를 비교해 서로 다른 분야의 이해관계자가 오해할 수 있는 용어 후보를 추출했다. 출처: https://doi.org/10.1109/AIRE.2018.00011 ; https://openportal.isti.cnr.it/data/2018/401324/2018_401324.postpint.pdf

[제안] '판', '레버', '채택', '결정', '검토', '정지', '정시율'처럼 프로젝트별 개념을 일반 사전과 구분한다. 임베딩·동의어 제안은 사전 편집 후보로만 허용한다. 동일 문자열이 분야별로 다른 ID에 귀속되는 것은 오류가 아니라 명시해야 할 구분일 수 있다. 그 후보를 같은 ID로 통합할 권한은 별도 승인자에게 둔다.

### 3.6 문헌 전체와 데이터셋의 한계

Montgomery, Fucci, Bouraffa, Scholz, Maalej(2022, *Requirements Engineering*, 27, 183–209, DOI 연도 문자열은 2021이나 출판은 2022)는 6개 DB에서 6,905개 문헌을 수집해 105개 1차 연구를 선택했다. 주요 품질 속성은 모호성·완전성·일관성·정확성이며, 품질 정의 및 평가 자체에 대한 실증 연구가 상대적으로 적었다. 출처: https://link.springer.com/article/10.1007/s00766-021-00367-z ; 연구 자료 https://doi.org/10.5281/zenodo.5510222

Ferrari, Spagnolo, Gnesi(2017, IEEE RE, *PURE: A Dataset of Public Requirements Documents*)의 PURE는 79개 공개 요구 문서, 34,268개 문장을 담는다. 원 논문은 후속 주석을 통해 모호성 벤치마크로 활용할 수 있다고 설명한다. 따라서 원시 코퍼스 문장 개수는 모호성 정답의 개수가 아니다. 출처: https://openportal.isti.cnr.it/doc?id=people______::1c36729eeaeb1535fdced46709e11e69

Zhao, Alhoshan, Ferrari, Letsholo, Ajagbe, Chioasca, Batista-Navarro(2021, *ACM Computing Surveys* 54(3), Article 55)는 NLP4RE의 문헌을 체계적으로 매핑한다. 도메인 개념 추출, 언어 문제 탐지, 추적 링크 구축 등은 별개의 NLP 작업으로 다룬다. 출처: https://doi.org/10.1145/3444689

| 데이터 | 적절한 용도 | 이 질문에 대한 결여 |
|---|---|---|
| PURE | 실제 요구 언어에서 후보 검색·빈도·규칙 실험 | 원래 corpus의 실질 영향 골드: not found |
| Yang 200개 사례 | 대용 모호성 분류·합의 연구 | 전 유형, 한국어, 채팅, 그래프의 독립 검증: not found |
| Smella 산업 자료 | 작성 냄새 탐지 효과·오류 분석 | 산업 전체 원시 문서와 gold를 한데 묶은 공개 재현 패키지: not found |
| Wang 4개 프로젝트 | 용어 순위 평가 | 승인·구현 변경 결과까지 연결한 라벨: not found |
| 우리 요구-결정 그래프 | 실제 채택 판단과 문맥을 반영할 수 있는 로컬 골드 후보 | 아직 이 보고서에서 측정하지 않았음 |

출처: 각 데이터셋은 위 원 논문. [쟁점] '공개 자료가 있음'과 '독립 반복 실험이 가능하며 정답도 동일함'은 구분한다. 모든 연구를 통합한 한국어 그래프 기반 실질 결함 탐지기의 일반화된 정밀도·재현율·재작업 감소율: not found.

## 4. 반례와 검출 불가능한 영역

### 4.1 문법적 다중 분석은 실제 결함이 아니다

[실증] de Bruijn과 Dekkers(2010)의 네덜란드 산업 프로젝트에서 파서 Alpino는 94개 요구사항에 복수 파스 트리를 찾았고 7개는 파싱하지 못했다. 40개 이슈(109개 blocking/urgent 이슈 중 일부)를 원인 분석했을 때 모호성에 귀속된 것은 한 건이었다. 단일 사례이며 무작위 표본만으로 구성되지 않았다. 출처: https://pure.uva.nl/ws/files/9260433/155259_Ambiguity_in_Natural_Language_Software_Requirements_A_Case_Study.pdf (Tables 4, 6; §6).

같은 논문의 Table 6을 기준으로 파서·인간 검토가 일치하지 않는 유형도 확인된다. [해석] 파스 트리 수를 바로 위해성 점수로 치환할 수 없다. 동일 의미를 산출하는 문법 해석을 합칠 필요가 있다. 이는 모호성이 위험하지 않다는 일반적 결론도 아니다. 해당 사례의 워크숍, 추가 협의, 사람의 해석 능력 등 다른 통제 방식이 존재했기 때문이다. 출처: https://doi.org/10.1007/978-3-642-14192-8_21

### 4.2 조건절: 어휘가 명확해도 의미가 다를 수 있다

Fischbach 등의 실무자 조사에서 조건절을 필요/충분 조건으로 다르게 이해하는 현상이 관측됐다. 알려진 시스템 문맥이 있어도 불일치가 남았다. 출처: https://arxiv.org/abs/2109.02063 ; https://doi.org/10.1007/978-3-030-91452-3_6

[제안] '검토가 완료되면 채택한다'에 대해, A=독립 검토 완료, B=채택 허용 또는 채택 사건(어느 것인지도 명시 필요)라고 하자.

- 충분 조건: A → B ≡ ¬A ∨ B.
- 필요 조건: B → A.
- 필요충분 조건: A ↔ B ≡ (A → B) ∧ (B → A).
- 시간 관계: A가 B보다 먼저 일어나야 하는지, A가 참인 동안에만 B가 가능한지, A 이후 얼마 안에 B인지 별도 기재.

| A | B | A→B | B→A | A↔B |
|---|---|---|---|---|
| F | F | T | T | T |
| F | T | T | F | F |
| T | F | F | T | F |
| T | T | T | T | T |

T/F는 참/거짓. 논리표는 명제논리의 직접 계산이며, 실제 운영의 시간·사건·권한을 모두 표현하는 모델이 아니다. A=F, B=T는 '검토 없이 채택'을 막을지 결정하는 반례다. 조건문을 무조건 양방향으로 바꾸거나 필요조건을 충분조건으로 바꾸면 안 된다. 우리 시스템은 승인 정책으로 B→A를 확정하고, A만으로 자동 채택되는지는 별도의 의무로 남겨야 한다(제안).

### 4.3 도메인 및 의도 의존성

[실증] Massey 등의 규제 문서 연구에서 17명이 평균 33.47개의 모호성을 표시했으며 분류 체계 커버리지는 97.5%였으나, 구현 가능 여부에 대한 합의는 매우 약했다. 출처: https://userpages.umbc.edu/~akmassey/documents/papers/akmassey-re2014.pdf

[해석] 분류 커버리지가 높아도 중요도 합의가 높다는 뜻이 아니다. 기술자, 업무 사용자, 승인자가 의무의 의미를 다르게 해석할 수 있다. 한 사람만 승인하는 환경에서 사람 수를 늘릴 수 없다면 적어도 복수의 독립 해석 제안, 그 차이를 드러내는 테스트 반례, 실제 승인자의 명시 판정을 분리하여 기록한다. 다만 같은 모델의 에이전트 여러 개를 독립적인 인간 판정자로 간주하지 않는다.

### 4.4 텍스트만 보고 발견할 수 없는 결함

[관행/표준] NASA 체크리스트는 요구 문장 명료성뿐 아니라 시스템 수준, 인터페이스, 필요한 기능, 상위 요구와의 추적, 실행 가능성, 가정 검증을 함께 점검한다. 출처: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/

아래는 우리 시스템에 적용한 반례 유형이다.

| 문장이 깔끔해도 발생하는 결함 | 텍스트 단독 탐지가 실패하는 이유 | 필요한 외부 증거 |
|---|---|---|
| 사용자가 말한 요구 누락 | 없는 문장은 사전에서 찾을 수 없음 | 원발화의 사실 목록·상위 목적·결정 |
| 정확하지 않은 요구 | 문법적으로 명료한 오기 가능 | 승인자 의도, 입력 데이터, 정책 |
| 승인자=작성자 | 역할명은 명확해도 실제 수행 개체가 같을 수 있음 | 사람/에이전트 주체 ID, 위임·권한 |
| 설계와 구현의 불일치 | 설계 문장과 실행 결과가 별개 | 코드 commit/tree hash, 시험 실행 및 설계 버전 |
| 같은 ID의 잘못된 버전 연결 | 문자열 일치 자체는 성공할 수 있음 | 버전·관계 타입·유효 구간 |
| 실제로 불가능한 성능 약속 | 수치가 구체적이어도 자원 제약과 모순 | 측정·물리 제약·실험 |
| 중요한 예외 누락 | 정상경로 기술만으로 환경 예외를 알 수 없음 | 오류 시나리오·운영 조건·과거 실패 |
| 오히려 잘못 정밀화함 | 자동 요약/구조화가 선택을 암묵적으로 확정 | 원발화, 대안 해석, 승인 결정 |

근거 및 응용: https://prof.kamsties.com/download/icssea2000.pdf ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://arxiv.org/abs/2109.02063

**not found:** 고전 자연어 탐지기가 위 모든 그래프/운영 결함을 텍스트만으로 검출한다는 검증; 자동 문장 개작이 승인된 의도를 보존한다는 일반 보장; 냄새 개수와 실제 소프트웨어 장애의 분야 공통 인과 계수.

## 5. 실무 사전과 검사 규칙

[관행/표준] NASA Appendix C는 일관된 용어, 모호한 대명사·불명확한 표현, 검증 불가 어휘, 성능 허용 오차 등을 점검하도록 한다. NASA 용어의 핵심 의무 구분은 shall(요구), will(사실/목적 선언), should(목표)이다. 출처: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/

[제안] 한국어에서는 '-해야 한다'(의무), '-해서는 안 된다'(금지), '-할 수 있다'(허용 또는 능력: 구별), '목표로 한다'(목표), '현재 ~이다'(현황/사실)로 정규화하되 원발화를 보존한다. '해줘', '좋겠어', '이거 해'는 원칙적으로 요구 후보이며 문맥 확인 없이는 의무 강도를 확정하지 않는다.

### 5.1 초기 규칙 등록부

아래는 NASA·Femmer·Yang·Fischbach의 연구에 근거하여 이 보고서가 제안한 규칙이다. 한국어 어휘 목록은 검증된 표준 사전이 아니다. 초기 각 규칙의 신뢰도는 uncalibrated다.

| ID | 탐지 조건(후보) | 오탐을 줄이는 문맥 규칙 | 확인 질문 |
|---|---|---|---|
| L01 vague | 빠르게, 적절히, 충분히, 효율적으로, 안정적, 직관적 | 적용 범위가 일치하는 승인된 측정법/합격 기준이 있으면 연결 | 기준의 지표·단위·임계값은? |
| L02 loophole | 가급적, 가능하면, 필요시, 원칙적으로, 등을 | 의도적 권고/목표인지 명시; 의무라면 허용 예외가 있는지 확인 | 예외를 누가 언제 승인하는가? |
| L03 reference | 이것, 해당, 위, 이전, 기존, 그쪽, 생략된 목적어 | 후보 URI를 조회, 동일 개체·버전이면 중복 제거; 명확한 경우 정보 수준 | 정확히 어떤 ID/버전인가? |
| L04 comparative | 더 빠르게, 개선, 최소화, 최고 | 숫자에 대한 조건/이미 고정된 비교 계약과 구별 | 기준선, 지표, 측정 조건, 최소 개선폭은? |
| L05 conditional | 만약, 경우, 때, 일 때만, 하자마자, 및/또는 | 필요/충분/시간 관계·포함/배타 범위를 후보로 표시 | 반대 조건에서도 허용되는가? |
| L06 negative | 금지, 하지 않는다, 제외 | 안전·권한 등 합당한 금지 규정은 유지 | 금지 시 대체·오류 처리도 필요한가? |
| L07 terminology | 미등록 용어, 동일 표기 복수 URI, 복수 표기 동일 후보 | 도메인·용어집 버전·표현 역할 확인 | 어떤 정의/용어 URI가 맞는가? |
| L08 measurable | 수치 있으나 단위/분모/표본/비교 기준 없음 | 참조한 측정 계약의 필드로 보완 | 측정 방법과 합격 판정은? |
| G01 reference integrity | 참조된 ID/버전/관계가 해석되지 않음 | 명시적 외부 링크·별칭 해석 규칙 사용 | 실제 원본이 무엇인가? |
| G02 conflict | 금지와 허용 또는 상충된 승인 조건 후보 | 적용 범위/유효 기간/버전을 확인 | 우선 적용 규칙은? |
| G03 missing fact | 이미 알려진 적용 가능 사실에 문서 증거 경로가 없음 | 위임·중복·비적용에 대한 승인 기록 확인 | 어느 설계 조각에서 반영했는가? |
| G04 approval separation | 변경 작성 주체와 승인 주체가 동일 | 표시 이름이 아닌 인증된 주체 ID 기준 | 독립 승인자가 있는가? |
| G05 drift | 승인 당시 설계/시험 버전과 현재 대상 변경 불일치 | 영향을 받은 그래프 경로와 테스트 범위 확인 | 재검토 또는 재시험 대상은? |

언어 규칙 근거: https://arxiv.org/pdf/1611.08847 ; https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; https://arxiv.org/abs/2109.02063 ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ . 그래프 규칙은 요구공학 원칙에 대한 자체 설계이며 SHACL·PROV-O 활용 근거: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/

### 5.2 비교급·최상급·수치의 정확한 판정 계약

[제안] '검색을 20% 빠르게'는 다음 중 어느 의미인지 확정해야 한다.

$$
\Delta_{rel}=\frac{T_{base}-T_{new}}{T_{base}},\quad T_{base}>0.
$$

T_base와 T_new는 동일한 입력 집합·환경·측정 정의에서 얻은 지연 시간(예: ms), Δ_rel은 시간 감소율(무차원). 20% 감소가 계약이라면 Δ_rel≥0.20. 처리량 증가(건/s)의 20%와 다르고, '속도 20% 증가'가 지연시간의 20% 감소를 의미한다고 자동 가정하지 않는다. 기준선 T_base=0 또는 분모 미정이면 비교율 N/A.

최상급도 목적을 정한 경우에만 다음 같은 계약을 선택할 수 있다.

$$
a^*\in\arg\min_{a\in\mathcal A}\,J(a)\quad\text{s.t. }g_j(a)\le0\quad (j=1,\ldots,m).
$$

a=후보 정책, A=허용 비교 후보 집합, J=정의·단위를 고정한 목적함수, g_j=제약 함수(각 함수의 정의 단위에서 0을 기준으로 비교), m=제약 수. '가장 효율적'을 이 식으로 바꾸는 것은 자동 수정이 아니라 목적·제약·비교 범위를 승인하는 설계 작업이다. NASA 성능·검증 체크와 Femmer 비교 표현 연구를 적용한 자체 수식 예시다. 출처: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://arxiv.org/pdf/1611.08847

### 5.3 용어집 및 개체 동일성

[관행/표준] W3C SKOS Reference(2009)는 concept, prefLabel, altLabel, hiddenLabel, definition 등 지식 조직 표현을 제공한다. 출처: https://www.w3.org/TR/skos-reference/

[제안] 기존 온톨로지 스키마 수준(TBox/RBox)과 인스턴스(ABox) 구분을 유지하고, SKOS 개념 ID는 용어 표현의 정규화에 이용한다. 실제 요구사항·코드 개체의 동일성 판정은 용어 문자열과 분리한다.

| 필드 | 의미 |
|---|---|
| conceptURI | 안정된 개념 식별자 |
| prefLabel@ko/@en | 언어별 승인 대표 표기 |
| altLabel | 승인 별칭(원문 표기는 그대로 보존) |
| definition | 범위·제외 범위가 있는 정의 |
| domain / scope | 적용 분야·문서 유형·프로젝트 |
| glossaryVersion | 적용된 용어집 버전 |
| approvedBy / evidence | 승인 주체·근거 ID |
| validFrom / supersedes | 적용 시작·이전 버전 링크 |

동일한 표현이 두 conceptURI를 가리키면 L07 후보로 발행한다. 같은 의미의 다른 표현은 승인된 별칭으로 관리하되, 의미 동등성이 확인되기 전에는 owl:sameAs 등 강한 동일성 관계를 자동 생성하지 않는다. 이 규칙은 자체 안전 설계이며 표준의 모든 의미론을 구현한 것은 아니다.

## 6. 심각도 기반 린트와 확인 절차

### 6.1 심각도와 탐지 신뢰도를 구분한다

[제안] confidence(탐지 신뢰도)는 경고가 실제 결함일 가능성이고 severity(심각도)는 해석이 잘못되었을 때의 결과다. 둘은 별도 필드다. 검증되지 않은 모델의 자신감 수치는 확률이 아니다. 고위험 저신뢰 후보도 버리지 말고 사람이 보게 한다. 신뢰도 자체의 보정은 별도 로컬 표본으로 수행한다.

| 등급 | 조건(모두 우리 제안) | 기본 동작 |
|---|---|---|
| S0 blocker | 권한·안전·채택 계약의 실질 분기가 미해결, 또는 하드 불변조건 위반이 증명됨 | 해당 버전 채택 정지, 독립 승인자에게 확인 요청 |
| S1 major | 구현·테스트 합격 조건을 바꿀 가능성이 높고 구체 반례가 있거나 필수 슬롯이 미확정 | 임시 설계 후보는 가능; 최종 채택 전 해결/승인된 예외 필요 |
| S2 minor | 문맥상 의미는 대체로 확정되었지만 참조/작성 표현 개선 필요 | 묶어서 비차단 검토 |
| S3 info | 합당한 문체, 목표/설명 부분, 승인된 동의어 또는 동일 개체 지시 | 표시·근거 보존, 자동 차단 없음 |
| U unknown | 관련 문맥·권한·정답이 부족해 판단 보류 | 문맥 회수 또는 확인 큐; S0/S1 가능성이 있으면 먼저 표시 |

핵심은 승인 전에 S0/S1을 정리하되 '단어가 포함됨'만으로 S0를 주지 않는 것이다. S0의 권한 불변조건처럼 객관적으로 확인 가능한 정책 위반은 언어 경고와 다른 종류의 차단 사건으로 남긴다. 승인자가 문구 유지·예외를 허용하더라도 하드 불변조건(자기 승인 금지 등)은 일반 경고 무시와 동일한 방식으로 우회할 수 없게 한다. 정책 변경이 필요하면 별도 권한의 정책 변경 절차를 따른다.

설계 근거: https://arxiv.org/abs/1611.08847 ; https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; https://wwwbroy.in.tum.de/publ/papers/REFSQ10.pdf ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/

선택적 검토 우선순위의 비용 해석(우리 모델):

$$
V_i=q_i\,a_i\,L_i-C_i.
$$

i=경고 또는 중복을 묶은 이슈, q_i=문맥상 실질 결함 확률, a_i=검토를 통해 해당 손실을 피할 조건부 확률, L_i=미해결 시 기대 손실(비용 단위), C_i=검토·질의 비용(동일 단위), V_i=기대 순편익. 모두 로컬 관측으로 추정할 때만 사용한다. 독립성을 전제하지 않고 a_i는 실질 결함일 때의 조건부 확률로 정의한다. q_i/a_i 자료 없음이면 not found/uncalibrated로 두고 심각도·반례 유무·검토 비용에 따른 순서만 사용한다. 하드 정책 위반은 V_i가 낮아도 예외 처리하지 않는다.

### 6.2 단계별 워크플로

[제안] 인간은 매 단계가 아니라 끝에서 판단한다는 제약을 만족시키기 위해 자동화는 단계별 사실·근거의 수집과 후보 생성에 집중한다.

1. **원발화 봉인:** ChatUtterance에 원문, 대화 맥락 ID, 시간, 출처, hash 저장. 명령, 질문, 의견, 확정된 요구 후보를 구별한다.
2. **요구 후보 생성:** 원발화에서 추출한 사실/의도 후보와 추정 사항을 분리. 확인되지 않은 사실은 unknown으로 보존.
3. **결정론적 린트:** 사전·형태소·규칙 기반으로 span, 규칙 ID, 검출 사유 생성. 원문 수정 금지.
4. **그래프 문맥 조회:** 요구 후보와 상위 목적, 승인 용어, 유효 정책, 기존 결정, 설계 조각, 적용 버전을 관계 타입에 따라 회수. 그래프에 사실이 없으면 없다고 표시하지 사실을 추정해 만들어내지 않는다.
5. **해석 대안 및 반례:** 가능한 서로 다른 해석, 각 근거와 반례, 관련 설계/검증 영향 생성. 대안이 하나밖에 없으면 불확실성이 남는지 표시.
6. **심각도 분류 및 중복 제거:** 동일 결함의 여러 냄새 경고를 issue 하나로 연결. 후보마다 실제 양성 정의와 신뢰도, 예상 영향을 기록.
7. **최종 확인 큐:** 사람에게 S0/S1 우선, 결정 근거와 선택지를 묶어 제시. 선택지는 A/B/둘 다 아님/유보, 또는 근거 링크로 문맥 해결, 의도적 유연성 승인, 경고 기각 등.
8. **새 버전 채택:** 명시적으로 선택된 해석을 새 RequirementRevision에 반영. 승인된 이전 버전을 덮어쓰지 않는다. 작성자와 승인자가 다름을 검증.
9. **설계·시험 연결 및 재판정:** 결정 → 설계 조각 → 코드 식별자 → 해당 코드 버전 시험 결과 → adoption verdict를 연결. 변경이 있으면 영향 경로에서만 재확인하되 다른 경로 영향이 없음을 입증할 수 없으면 범위를 넓힌다.
10. **학습/측정:** 해결, 무해, 오탐, 누락, 유보 및 실제 사후 문제를 별도 기록. 규칙/사전/모델 버전을 변경할 때 기존 골드에 대한 회귀 결과를 남긴다.

근거: 문장 작성/검토는 https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; 경고의 역할과 사용자 피드백은 https://arxiv.org/abs/1611.08847 ; 대안 해석은 https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; 버전·출처 모델링은 https://www.w3.org/TR/prov-o/ ; 제약 검사 구현은 https://www.w3.org/TR/shacl/

### 6.3 경고 카드와 확인 질문의 정확한 데이터 계약

다음 YAML은 프로젝트 제안 스키마의 예시다. 수치는 예시용이며 실제 보고서의 측정 결과가 아니다.

```yaml
findingId: FIND-example-001
requirementRevision: REQ-example@v2
sourceUtterance: CHAT-example
sourceHash: "<actual hash of source revision>"
span:
  start: 9
  endExclusive: 12
  offsetUnit: unicode-code-point
  text: "그 기록"
ruleId: L03
ruleVersion: "0.1"
detectorVersion: "<actual version>"
glossaryVersion: "<actual version>"
contextSnapshot: "<graph snapshot URI>"
contextEvidence:
  - "<URI of approved role/term/decision>"
findingType: referential
technicalSmell: true
interpretations:
  - id: A
    referent: "<review record URI>"
    effect: "approve the review record"
  - id: B
    referent: "<change record URI>"
    effect: "approve the change record"
distinguishingTest:
  precondition: "review record exists; change record unapproved"
  observedDifference: "target of approval differs"
materiality: material_candidate
severity: S1
confidence: uncalibrated
status: pending
question: "승인할 대상은 검토 기록인가, 변경 기록인가?"
maker: "<authenticated actor URI>"
reviewer: null
verdict: null
supersedesFinding: null
```

span은 원문 버전에 대해 [start,endExclusive) 구간으로 지정하며 실제 해시와 문자 오프셋의 일치 검사를 한다. 위 오프셋은 설명용이며 실제 원문이 주어지지 않아 검증되지 않았다. material_candidate는 후보이며 최종 결함 여부를 뜻하지 않는다.

판정 기록 필수 필드: findingId, inputRevision, disposition(confirmed_material / harmless / false_alarm / intentional_flexibility / deferred), reason, chosenInterpretation 또는 why_none, evidence URIs, decisionMaker, decisionTime, scope, resultingRevision(있으면), expiry/reviewTrigger(예외일 때). 원문 주석과 판정 기록은 별도 인스턴스다. '모든 예외 허용' 같은 전역 waiver가 아닌 버전·적용 조건 단위 예외를 제안한다.

### 6.4 요구사항 정규화 양식(제안)

[관행/표준] NASA는 요구 대상과 의무, 검증 가능성, 명시적 가정 및 추적을 점검한다. 출처: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ . INCOSE Requirements Working Group Guide to Writing Requirements v4 개별 요구 표현 특성의 공개 요약은 필요성·적절성·명료성·완전성·단일성·실현 가능성·검증 가능성·정확성·표준 적합성을 구별한다. 출처: https://www.incose.org/docs/default-source/working-groups/requirements-wg/shared_gtwr/gtwr_characteristics_section_4_050423.pdf?sfvrsn=9a7548c7_2

아래 양식은 위 규범을 바탕으로 설계한 우리 양식으로, 표준에 있는 양식을 그대로 인용한 것이 아니다.

```yaml
requirementId: "<stable ID>"
revision: "<immutable revision>"
sourceUtterance: "<URI>"
purpose: "<approved need or goal URI>"
subject: "<actor or system component URI>"
modality: obligation | prohibition | permission | goal
trigger: "<condition or not-applicable>"
preconditions: ["<facts/constraints>"]
action: "<observable behavior>"
object: "<domain concept/entity URI>"
scope: "<applies-to graph URI/version>"
successCriteria:
  - metric: "<metric ID>"
    operator: "<defined comparator>"
    threshold: "<approved value or unresolved>"
    unit: "<unit or dimensionless>"
    measurementProtocol: "<protocol URI>"
exceptions: ["<approved exception URI>"]
verificationMethod: test | analysis | inspection | demonstration
decisionEvidence: ["<decision URI>"]
knownUnknowns: ["<clarification URI>"]
reviewer: "<independent actor URI or pending>"
status: draft | clarification_pending | approved | superseded
```

조건 없는 요구에 trigger가 비적용이면 이유를 남기며, 단위 없는 논리 요구에는 metric/threshold 대신 불변조건과 검증 방법을 참조할 수 있다. 모든 문장을 수치화하는 것은 목표가 아니다. 예: 자기 승인 금지의 합격 기준은 작성 주체 ID와 승인 주체 ID의 불일치 여부라는 불변조건으로 충분할 수 있다. '요구사항의 명료성'을 양식 필드 수로 대체하지 않는다.

## 7. 지식 그래프 구현

### 7.1 스키마와 named graph

W3C SHACL(2017)은 데이터 그래프를 조건이 기술된 shapes graph에 대해 검사하는 언어이며, PROV-O(2013)는 출처·활동·행위자를 표현하는 온톨로지를 제공한다. 출처: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/

다음은 우리 프로젝트 제안이다. 기존 그래프의 실제 관계 이름을 확인한 결과가 아니라 도입용 논리 모델이다.

| 그래프 | 주요 클래스/관계 | 운영 원칙 |
|---|---|---|
| schema | RequirementRevision, Finding, Interpretation, Decision, DesignPiece, TestRun 등; 관계 정의 | TBox/RBox 및 shapes 관리, 버전 고정 |
| source | ChatUtterance, KnownFact, ArtifactSnapshot | 원문 및 출처 불변 |
| requirements | RequirementRevision, derivedFrom, hasCriterion, usesConcept | 초안과 승인 버전 구별 |
| findings | Finding, flagsRevision, hasInterpretation, supportedBy | 경고와 실제 결함 판정 분리 |
| decisions | Decision, resolvesFinding, selectsInterpretation, authorizesRevision | 권한 및 승인 근거 보존 |
| design | DesignPiece, realizesRequirement, recordsFact | 설계 조각의 버전과 적용 사실 링크 |
| implementation | CodeChange, implementsPiece, commitHash, madeBy | 코드 변경과 작성 주체 |
| verification | TestCase, TestRun, verifiesCriterion, executedOn | 시험의 입력·대상 버전 및 결과 |
| adoption | AdoptionVerdict, judgesChange, reviewedBy, usesTestRun | 사람의 최종 판정 및 채택 여부 |

관계 방향은 위 표의 명명 규칙을 따르되 실제 스키마에서 명시적으로 고정한다. named graph 분리 자체가 접근 제어나 무결성을 보장한다고 가정하지 않는다. 검사 범위는 승인된 스냅숏에 포함할 named graphs 및 entailment 정책(추론 적용 여부)을 선언한다.

### 7.2 경로 기반 검사, 자기 승인 방지

[제안] 채택 판정에서 코드 변경까지, 변경에서 설계 조각까지, 설계에서 요구사항 버전까지 이어지는 실제 엣지가 있어야 한다. 시험 실행의 commit hash는 변경을 포함하는 대상 commit과 검증 계약상 일치하거나, 승인된 포함 관계/동등성 증거가 있어야 한다. 단순히 제목이 같은 설계 조각이나 테스트를 선택하지 않는다.

간단한 SHACL-SPARQL 예시(설명용, 실제 저장소에서 실행 검증하지 않음). 동일 인증 주체 ID이면 자기 승인 위반으로 보고한다. 경로가 없을 경우에는 별도의 minCount/class 검사도 필요하다.

```turtle
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix ex: <https://example.invalid/re#> .

ex:AdoptionShape a sh:NodeShape ;
  sh:targetClass ex:AdoptionVerdict ;
  sh:property [
    sh:path ex:reviewedBy ;
    sh:minCount 1 ; sh:maxCount 1 ;
    sh:nodeKind sh:IRI
  ] ;
  sh:property [
    sh:path ex:judgesChange ;
    sh:minCount 1 ;
    sh:class ex:CodeChange
  ] ;
  sh:sparql [
    sh:message "Adoption reviewer must not be a maker of the change." ;
    sh:select """
      PREFIX ex: <https://example.invalid/re#>
      SELECT $this WHERE {
        $this ex:reviewedBy ?actor ;
              ex:judgesChange ?change .
        ?change ex:madeBy ?actor .
      }
    """
  ] .
```

CodeChange에도 madeBy의 필수성·IRI 및 주체 인증 검사를 둔다. 검사는 채택 데이터 그래프와 검증에 필요한 관계를 포함한 스냅숏을 대상으로 한다. 복수의 사용자 계정이 같은 사람이나 동일 자동화 주체를 대리할 경우 IRI 일치만으로는 막을 수 없으므로 인증/대리 주체 관계도 검토해야 한다. SHACL 권고안은 조건 검사의 기반이고 이 제약의 효과가 실험으로 입증됐다는 의미는 아니다. 출처: https://www.w3.org/TR/shacl/

### 7.3 이미 아는 사실의 문서 반영률

[제안] 길이를 기준으로 완전성을 판정하지 않는다. 승인된 특정 요구 범위에 대해 독립적으로 확인한 사실 집합 K를 만든다. 사실은 출처와 승인 상태를 가지며 서로 중복되는 사실을 통합하고, 문서 작성에 적용되지 않는 사실은 근거를 남겨 제외한다.

$$
C_K=\frac{\sum_{f\in K}\mathbf 1[\exists d\in D:\operatorname{covers}(d,f)]}{|K|}.
$$

$$
C_{K,w}=\frac{\sum_{f\in K}w_f\,\mathbf 1[\exists d\in D:\operatorname{covers}(d,f)]}{\sum_{f\in K}w_f}.
$$

K=해당 승인 문맥에서 문서에 반영되어야 하는 알려진 적용 가능 사실 집합, D=대상 설계/요구 문서 조각의 버전 집합, covers(d,f)=유효한 내용·버전·근거 확인을 거친 '반영' 엣지가 존재함, w_f≥0=사전 정의한 중요도 가중치, C_K 및 C_K,w=무차원. 분모 0이면 N/A. 단순 문자열 포함, 자동 생성 링크 개수만으로 covers를 참으로 판정하지 않는다.

추가로 U=미확정 사실 후보 수, B=필수 사실 후보 중 미확정 수, D_missing={f∈K: 반영된 조각 없음}을 보고한다. C_K=1이라고 해서 아직 알아내지 못한 사실이나 새로운 환경 요구까지 완전함이 증명되는 것은 아니다. K 자체의 누락을 별도 감사해야 한다. 근거: NASA 완전성·추적성 검토 https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; SHACL https://www.w3.org/TR/shacl/ . 수식 자체와 운영 정책은 우리 제안이다.

### 7.4 약한 에이전트의 기계적 보완 가능 범위

| 에이전트가 기계적으로 할 수 있게 할 작업 | 기계적으로 해서는 안 될 작업 |
|---|---|
| 알려진 사실 ID를 조회, 빈 슬롯과 누락 관계를 출력 | 알려지지 않은 사실을 만들어 확정 |
| 승인된 대표 용어 URI를 삽입한 수정 후보 생성 | 서로 다른 의미의 용어를 자동 통합 |
| 템플릿의 적용 가능한 항목을 검사 | 형식 일치만으로 요구 승인 |
| 결정·설계·시험 관계 경로와 버전 조회 | 결과가 없는데 통과로 기록 |
| 비교값 누락·반례·확인 질문 카드 작성 | 기준 수치나 사용자 의도를 임의 확정 |
| 누락 사실에 대해 기존 승인 증거가 있는 경우 인용 | 작성자가 자기 산출물 채택 승인 |

약한 에이전트에 대한 실증적 효과 크기와 이 정확한 워크플로의 성공률: not found. 제안 근거: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ ; https://arxiv.org/abs/1611.08847

## 8. 우리 시스템에서 독립적으로 검증할 연구 계획

문헌의 성능 숫자를 서비스 SLA로 삼지 않는다. 아래는 아직 실행하지 않은 사전등록안이다.

### 8.1 골드 구축

- 모집단: 실제 요청/요구사항 버전, 승인·거절·미결을 모두 포함. 초안과 승인본을 구별하고, 언어(한국어/영어/혼합), 요구 종류, 영역, 심각도, 생성 에이전트를 기록.
- 표집: 도구가 경고한 사례와 경고하지 않은 사례를 모두 확률 표집한다. 고위험 사례는 별도 층으로 추가하되 모집단 성능 계산 시 표본 가중치/포함 확률을 명시. 경고에 대한 precision만 조사해서 recall을 추정하지 않는다.
- 평가: 1차 판정자가 원문/문맥을 읽고, 다른 판정자가 독립적으로 대안 해석 및 합격 차이를 평가한다. 한 명의 인간만 있는 현재 조직에서는 에이전트를 보조 판단자로 사용하되 인간-인간 합의 수치로 보고하지 않는다. 가능한 경우 외부 업무 전문가의 소규모 독립 표본을 마련한다. 부족하면 표본과 판정 한계를 명시한다.
- 라벨: smell, nocuous, material, intended flexibility, unknown, severity, alternative interpretations, distinguishing test, human resolution.
- 분리: 유사 문장·같은 요구 버전·같은 대화 묶음을 무작위로 흩뜨리지 않고 그룹/시간 단위로 분리. 고정 평가 집합은 사전 수정에 사용하지 않는다. 사전 및 규칙 버전 고정.
- 오류 분석: POS/형태소 오류, 사전 누락, 조건·부정 범위, 공동지시 실패, 문맥 누락, 올바른 표현, 상위/하위 요구 혼동, 실제 합격 조건 변화, 잘못된 사실 등의 코드로 분류.

이는 우리 실험 설계 제안이다. 기존 문헌의 평가 한계 근거: https://arxiv.org/abs/1611.08847 ; https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; https://link.springer.com/article/10.1007/s00766-021-00367-z ; https://wwwbroy.in.tum.de/publ/papers/REFSQ10.pdf

### 8.2 비교군

| 군 | 처리 | 측정할 가설 |
|---|---|---|
| A | 수동 검토, 도구 없음 | 실제 기준선 비용·발견률 |
| B | 단순 단어 사전 + 정규식 | 저비용 후보 추출 |
| C | B + 문법/대명사/조건 분석 | 언어적 개선 |
| D | C + 승인 그래프·용어·문맥 | 불필요한 경고 감소, 중요한 문맥 결함 발견 |
| E | D + 대안·반례·심각도·확인 큐 | 최종 사람 판정에 유용한지 |

가능하면 같은 요구사항 묶음을 대상으로 평가하되, 동일 판정자가 먼저 본 해석을 기억하는 효과를 줄이도록 순서와 검토자 배치를 설계한다. 독립 골드를 고정하고 동일한 실질 결함 정의를 적용한다. 정책과 사용자 수가 제한돼 완전 통제 실험이 어려우면 전후 비교의 시간/학습 효과를 제한으로 기록한다.

### 8.3 검토 품질과 채택 효과 지표

| 지표 | 정의 | 해석 |
|---|---|---|
| P_smell, R_smell | §2.1 식, 실제 언어 냄새 양성 | 규칙 구현 품질 |
| P_material, R_material | 동일 식, 독립 실질 결함 양성 | 주요 효용 |
| P_S0/S1, R_S0/S1 | 사전 정의한 심각도 양성의 탐지 성능 | 중요한 결함 발견 및 과잉 차단 |
| Alert burden | 중복 제거한 경고 수 / 검토한 요구 버전 수 | 사람의 검토 부담 |
| Review time | 기록된 검토 시간 합 / 완료 검토 건수 (분/건) | 실제 작업 비용 |
| Actionable yield | 확정된 해결 필요 결함 수 / 검토 완료 경고 수 | 조치 가치 |
| Critical escape | 채택 후 발견된 기존 중대 결함 수 / 채택한 요구 버전 수 | 후속 감사 지표; 추적 기간 명시 |
| Clarification completion | 결정으로 해소된 확인 요청 수 / 기한이 도래한 확인 요청 수 | 유보를 성공으로 세지 않음 |
| Override rate | 승인자가 기각·예외 처리한 경고 수 / 판정 완료 경고 수 | 단독으로 품질 실패를 뜻하지 않음 |
| Graph coverage | 완전한 필수 증거 경로가 있는 대상 수 / 해당 의무가 적용되는 대상 수 | 링크 품질, 실제 내용의 진실성은 별도 |
| C_K | §7.3의 알려진 사실 반영률 | 길이 대신 사실 커버리지 |

각 비율은 무차원이고 분모 0은 N/A. 표의 지표 중 P/R 및 품질 원칙은 문헌 근거, 나머지는 이 시스템의 운영 지표 제안이다. 출처: https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; https://arxiv.org/abs/1611.08847 ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/

[제안] 효과 비교에서 독립 표본 수와 신뢰구간을 보고한다. 같은 대화/요구 계열 내부 상관이 있으므로 문장들을 독립 표본처럼 취급한 오차 추정을 피하고 그룹 단위 재표집 등 평가 설계를 미리 정한다. 정책 도입 기준은 팀의 허용할 검토 시간과 놓쳐서는 안 될 결함 범위를 먼저 승인받아 정한다. 59% 또는 82%를 자동 합격선으로 사용하지 않는다. 이 조직의 필요한 표본 수·비용·운영 임계값에 대한 실측: not found.

### 8.4 도입 판정 제안

- 최소 동작: 린트는 승인 원문을 수정하지 않고 후보 카드만 생성할 수 있어야 한다.
- 자동 차단: 텍스트 냄새 존재는 불충분. 승인된 정책의 기계 검사 결과 또는 확인된 S0/S1 미해결 조건에 대해서만 적용한다.
- 단계적 운영: 처음에는 shadow mode에서 사용자에게 영향을 주지 않고 결과를 수집하고, 골드 기반으로 조정한 뒤 실제 검토 큐에 연결한다.
- 개선 판정: 동일 골드/문맥/정답 정의에서 중요 결함 누락과 검토 부담을 함께 비교한다. 한 지표만 개선되어도 나머지가 악화될 수 있으므로 사전 결정 계약으로 판정한다.
- 실패 시: 오탐이 많은 규칙은 severity/표시 조건을 조정하거나 비활성화할 수 있으나 원래 검사와 변경 이유를 보존한다. 승인 요구사항의 의미는 자동 변경하지 않는다.

## 9. 근거의 강도와 not found

### 9.1 확립된 부분, 관행, 쟁점

| 주장 | 판단 | 이유 및 근거 |
|---|---|---|
| 단어·문법 기반 검사가 일부 요구 냄새를 발견한다 | [실증] | 산업·대학 사례에서 탐지 확인 https://arxiv.org/abs/1611.08847 |
| 독자 선택 분포를 이용해 대용 모호성 후보를 순위화할 수 있다 | [실증] | 제한된 대용 사례 연구 https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf |
| 정의와 골드가 달라지면 성능 수치가 달라진다 | [실증] | 동일 도구의 참조 집합 변경 https://wwwbroy.in.tum.de/publ/papers/REFSQ10.pdf |
| 일관된 용어·명료성·완전성·검증 가능성을 검토한다 | [관행/표준] | https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://www.iso.org/standard/72089.html |
| 모든 자연어 모호성을 제거하면 장애가 대폭 감소한다 | [쟁점] | 단일 산업 반례 및 효과 정량 근거 부족 https://doi.org/10.1007/978-3-642-14192-8_21 ; https://link.springer.com/article/10.1007/s00766-021-00367-z |
| 파서/사전 경고가 모두 실질 결함이다 | [반례 존재] | 파스 트리와 독자 해석의 차이 https://pure.uva.nl/ws/files/9260433/155259_Ambiguity_in_Natural_Language_Software_Requirements_A_Case_Study.pdf |
| 그래프 문맥을 이용한 후보 축소가 이 시스템에서 얼마나 개선되는가 | [제안/미검증] | 문맥의 역할에 관한 근거 https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; 로컬 검증 필요 |
| 약한 에이전트가 구조적 누락을 자동 보완하고도 승인 의도를 유지한다 | [제안/미검증] | 구조 검사 기반은 https://www.w3.org/TR/shacl/ ; 정확한 효과는 not found |

### 9.2 이번 조사에서 확인하지 못한 사항 및 조사 한계

| 요청 근거 | 상태 |
|---|---|
| 지정 3개 원문 서지와 핵심 결과 | 확인 |
| ISO/IEC/IEEE 29148:2018 유료 전문 문구와 조항별 대조 | not found (공식 공개 서지/범위, NASA와 INCOSE 공개 가이드로 보완) |
| 지정 논문 PDF 표의 이미지 대조 | 웹 페이지 스크린샷 호출은 cache miss로 실패; 공개 PDF의 추출 텍스트 및 논문 서지로 검증 |
| Yang 임계값 1.0과 엄격 초과 정의의 구현상 처리 | not found |
| Osama 2020의 원문 상세 주석 절차, 외부 검증과 FPR | not found (대학 공식 논문 레코드의 초록 수치만 사용) |
| 각 연구 모든 범주의 원시 혼동행렬 및 TN | not found; FPR을 1−precision으로 대체하지 않음 |
| 한국어 자연어 요구사항, 채팅 발화와 named graph를 포함한 end-to-end 독립 벤치마크 | not found |
| 고전 탐지기의 복제 실패율, 해석 오류가 실제 장애로 이어지는 보편적 확률 | not found |
| 승인 문장 자동 개작의 의미 보존과 실제 재작업 감소의 보편적 효과 크기 | not found |
| 본 프로젝트의 실측 정밀도·재현율·오탐률·검토시간·인과 효과 | not found; 연구 계획만 제안 |
| 제안한 스키마·SHACL·질문 큐의 실제 저장소 실행 | 수행하지 않음; 코드와 데이터는 설계 예시 |

'not found'는 이번 공개 자료 조사에서 확보하지 못했다는 뜻이며, 해당 연구나 데이터가 세계 어디에도 없음을 뜻하지 않는다. 문헌 수치의 편향(표본·문맥·양성 정의·판정자·언어·도구 버전)을 감안한다. 이 보고서가 제시한 S0~S3, 데이터 스키마, 가중식 및 규칙 ID는 사용자에게 승인받은 기존 규격이 아니라 이 연구에서 제안한 선택이다.

## 10. 최종 권고 — 우리 사례에 적용할 변경과 출처 매핑

| 권고 | 우리 개발 관리 시스템에서 바뀌는 것 | 근거 URL |
|---|---|---|
| 요구 냄새와 실질 해석 결함을 분리 | Finding → Interpretation → Decision → RequirementRevision을 분리하고 각각 판정 | https://arxiv.org/abs/1611.08847 ; https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf |
| 사전/규칙 검사는 후보 생성기로 사용 | L01~L08 경고를 주석으로 저장, 언어 신호만으로 채택 차단 금지 | https://arxiv.org/pdf/1611.08847 ; https://wwwbroy.in.tum.de/publ/papers/REFSQ10.pdf |
| 대명사와 생략 대상을 그래프에서 해석 | 선행 대상 개체 URI 및 버전 확인; 실제 동일 대상이면 근거와 함께 병합 | https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; https://www.w3.org/TR/skos-reference/ |
| 비교급 및 최상급은 기준선을 확인 | 기준 버전·지표·분모·측정 조건·목적함수·제약을 계약에 연결 | https://arxiv.org/pdf/1611.08847 ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ |
| 조건절의 필요/충분·논리 범위를 확정 | 서로 다른 합격 판정을 만드는 반례 테스트를 확인 큐에 추가 | https://arxiv.org/abs/2109.02063 ; https://doi.org/10.1007/978-3-030-91452-3_6 |
| 용어집은 버전·개념 ID 기반으로 관리 | 한국어/영어 별칭과 다의 개념을 구별하고 사람이 병합 승인 | https://www.eecis.udel.edu/~yuewang/paper/nldb2013.pdf ; https://doi.org/10.1109/AIRE.2018.00011 ; https://www.w3.org/TR/skos-reference/ |
| 알려진 사실 반영률·미확정 사실을 따로 측정 | C_K와 미확정/미반영 목록을 유지하고 문서 길이를 완전성으로 사용하지 않음 | https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://www.w3.org/TR/shacl/ |
| 코드·설계·시험의 경로와 버전 검사 | 이름 유사도 대신 명시적 관계와 출처·시험 실행 대상 검증 | https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ |
| 자기 승인 금지 | 작성/채택 행위자를 별도 ID로 기록, 승인 불변조건으로 검증(우리 정책) | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ |
| 심각도·근거·인간 override | 같은 결함을 묶고 반례·선택지·기각 이유·승인된 예외를 버전별 보존 | https://arxiv.org/abs/1611.08847 ; https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; https://doi.org/10.1007/978-3-642-14192-8_21 |
| 정답의 정의와 주석 불일치 보존 | smell/해석 분기/실질 영향의 혼동행렬을 각각 평가, 골드 재정의 전후 수치 공개 | https://doi.org/10.1177/001316446002000104 ; https://wwwbroy.in.tum.de/publ/papers/REFSQ10.pdf ; https://userpages.umbc.edu/~akmassey/documents/papers/akmassey-re2014.pdf |
| 로컬 독립 평가 후 채택 | 경고·무경고 표본을 모두 감사하고 실제 중요 결함 발견률과 사람의 검토 시간 비교 | https://link.springer.com/article/10.1007/s00766-021-00367-z ; https://arxiv.org/abs/1611.08847 ; https://openportal.isti.cnr.it/doc?id=people______::1c36729eeaeb1535fdced46709e11e69 |
