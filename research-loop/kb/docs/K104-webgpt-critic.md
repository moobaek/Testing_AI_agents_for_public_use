---
id: K104-webgpt-critic
question_id: K104
domain: knowledge-retrieval
source: webgpt-critic
title: 문장별 인용이 실제 주장을 뒷받침하는지 평가
origin: platform_all/factory_automation_mvp_web/claude/dev-assistant-answer-terms-verdicts-20261125.md — 답·출처·문장 검산을 구분하는 설계
---
# K104 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K104 반대 증거 연구 보고서 — 인용 지지 점수가 틀리는 조건과 채택을 기각할 시험

- 조사일: 2026-11-29.
- 관점: 회의론자. 일반 평가법 소개가 아니라 그 평가법이 실패하는 조건, 음성 결과, 재평가, 실제 오용 및 반대 방향의 결과를 조사한다.
- 선행 보고서: GitHub 플러그인으로 master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K104/webgpt.md 를 읽었다(조회 당시 blob SHA 8f1ce1244b8abfd8edc8b3ed5deb348086f201ca). 기존의 AIS, ALCE, FActScore, AttrScore, AttributionBench, ExpertQA, FEVER, SciFact 원판, XOR-AttriQA, CiteEval 등의 일반 설명은 반복하지 않고, 새로 발견한 반증 연구를 중심으로 구성했다. 비교의 공통 기준을 정의하는 데 필요한 경우에만 기존 논문을 재인용한다.
- 방법: Deep Research를 사용하지 않고 일반 웹 검색과 저자 원문, 학술지 원문, 공식 데이터 저장소를 열어 확인하였다. 공개 논문의 결과를 재분석하고 수식의 반례를 검산하는 수준이며, 독립 인간 주석 작업이나 외부 모델 추론을 새로 수행한 실험은 아니다.
- 가정: 한영 보고서, 보고서가 인용한 원문, 개정 이력, 결정 당시 입력·승인 기록을 분리하여 동결할 수 있다고 가정한다. 실도서관의 데이터·주석자·실행 로그에 대한 계측은 하지 않았다. 아래 가상 수치, 표본 규모, 판정 경계는 새로 제안한 연구 설계이며 프로젝트의 확정된 계약이 아니다.

## 0. 요약: 측정 가능한 것과 측정했다고 착각하기 쉬운 것

인용 점수를 폐기하자는 결론은 아니다. **인용 완전성·정확성은 문서와 주장의 관계를 측정하는 제한된 계기이며, 정답률·물리적 진실·결정 정당성·생성 과정의 실제 사용·연구 독립성의 대용 지표로 사용하면 안 된다.** 이를 구분하지 않는 구현을 우선 기각해야 한다.

| 반대 증거 | 실제 관측 또는 반례 | K104에서 금지할 해석 | 원문 URL |
|---|---|---|---|
| 주장 분해가 점수 자체를 바꾼다 | Wanner 등은 고정된 전기 문장에 대한 분해법 변경만으로 FActScore가 민감하게 변함을 확인 | 원자화하면 자동으로 객관적이다 | https://aclanthology.org/2024.starsem-1.13/ |
| 높은 NLI 점수는 논리 능력 보장이 아니다 | HANS에서 BERT 등은 어휘 중첩·조건절 등 어려운 비함의 예제에서 실패 | 높은 유사도나 NLI 확률이면 조건도 맞다 | https://aclanthology.org/P19-1334/ |
| 개정 전후 작은 차이를 놓친다 | VitaminC 대비 사례에서 FEVER 학습 모델의 판정 변경은 56%, 대비 자료 학습 후 86% | 같은 개념명·문서 제목이면 최신 근거로 바꾸어도 된다 | https://aclanthology.org/2021.naacl-main.52/ |
| 실제 과학 문헌에서 좁은 근거의 과잉 일반화와 충돌이 흔한 문제 | SciFact-Open의 별도 주석 대상 206쌍 중 91쌍에서 구체성 불일치 | 관련 있는 실험이면 전 범위를 입증한다 | https://aclanthology.org/2022.findings-emnlp.347/ |
| 실제 인용 오류의 탐지가 어렵고 사람끼리도 불일치 | 생의학 인용 3,063건 자료에서 오류 라벨 합의 κ 0.18→0.31, GPT-4 오류 클래스 F1 0.09 | 사람이 만든 정답지는 무조건 확실하다; 최신 LLM이면 검토 불필요 | https://doi.org/10.1093/bioinformatics/btae420 |
| 자동 판정기 자체가 체계적으로 편향된다 | Godbole & Jia의 재평가에서 동일 balanced accuracy라도 오류 유형·시스템 순위가 달라짐 | 단일 자동 점수로 두 정책의 우열을 증명한다 | https://aclanthology.org/2025.findings-acl.1175/ |
| 옳은 인용도 사후 합리화 가능 | Wallat 등의 개입 실험에서는 관련 있지만 미인용 문서에 표현을 삽입했을 때 57% 인용 전환 관측 | 인용이 맞으므로 생성기가 실제로 그 원문으로 추론했다 | https://doi.org/10.1145/3731120.3744592 ; https://arxiv.org/pdf/2412.18004 |
| 여러 근거를 연결하는 추론의 중간 근거 누락 | Buchmann & Gurevych의 CITE-CONTROL에서 추론 복잡성이 커질수록 누락이 발생 | 최종 값이 적힌 문서 한 장만 있으면 결정 경로가 검증됐다 | https://aclanthology.org/2026.tacl-1.66/ |
| 보고서 수와 그래프 연결 수는 독립 근거 수가 아니다 | Greenberg의 실증 사례는 가설의 사실화, 비판 자료의 배제 및 데이터 없는 인용 확산을 추적 | 같은 결론을 적은 보고서가 많으면 확신을 높인다 | https://www.bmj.com/content/339/bmj.b2680 |

'확립'은 아래에서 해당 연구의 정의·관측 결과를 뜻하고, 다른 도메인에서 동일한 수치가 재현된다는 뜻은 아니다. '관행'은 재사용 가능한 평가 방법이지 충분조건이 아니다. '논쟁/미확립'은 그 방법으로 일반화 또는 의사결정 성능 개선을 보장한다는 주장이다. '제안'은 K104용 반증 시험이다.

## 1. (a) 관측 단위 및 판정 시점: 무엇을 틀렸다고 부를 것인가

### 1.1 하나의 판정 대신 서로 독립된 질문을 유지한다

| 변수 | 질문 / 관측 단위 | 반대 사례 |
|---|---|---|
| Rel(q,d) | 질의 q와 문서 버전 d의 관련성, 독립 qrel | 옛 정책의 폐기 기록도 질의에 관련된다 |
| S(c,e) | 원자 주장 c와 근거 구간 e의 의미상 지지 | 폐기 기록이 현재 채택 주장을 반박할 수 있다 |
| A(c,e,t) | 요구 기준시각 t에서 근거의 적격성·동일 범위 | 미래 개정본의 내용은 과거 당시 판단의 근거가 아니다 |
| T(c) | 주장 자체의 사실 또는 측정 검증 상태 | 논문이 잘못된 숫자를 발표해도 정확히 인용할 수 있다 |
| F(c,e) | 생성기가 실제로 근거 e에 의존했는가 | 답 생성 후 관련 문헌을 찾아 붙여도 S는 높을 수 있다 |
| D(k,E) | 결정 k의 계약 전체가 근거 집합 E로 정당화되는가 | 비용 감소가 맞아도 법규 위반이 발생하면 채택 불가 |

위의 구분은 K104 설계이다. 의미 지지와 실제 사용 구분의 직접 근거: Jonas Wallat, Maria Heuss, Maarten de Rijke, Avishek Anand (2025, ACM ICTIR, pp.22–32), https://doi.org/10.1145/3731120.3744592 ; 실증적 의미 지지와 연구의 실제 주장/정확성 구분: Maria Janina Sarol, Shufan Ming, Shruthan Radhakrishna, Jodi Schneider, Halil Kilicoglu (2024, Bioinformatics 40(7), btae420), https://doi.org/10.1093/bioinformatics/btae420 . 관련성 시험의 공통 기반은 선행 보고서와 동일하게 Manning, Raghavan, Schütze (2008, Cambridge University Press), https://nlp.stanford.edu/IR-book/html/htmledition/information-retrieval-system-evaluation-1.html .

핵심 관측 레코드는 (query_id, query_family_id, claim_id, original_span, source_id, passage_id, version_id, valid_from/to, known_at, decision_time, language, source_root_id)이다. qrel과 claim-evidence gold는 서로 다른 판정 작업이며 한쪽의 양성을 다른 쪽의 양성으로 복사하지 않는다. 시간의 단위는 UTC 시각 또는 버전 순서, 원문 구간은 페이지/표 셀/문자 오프셋 또는 그래프 노드 ID이다. 식에서 쓰는 판정 값은 범주 또는 무차원 0/1이다.

의사결정 시점 t에 사용 가능한 정보 집합을 I_t라 하고, 문서가 공표된 시각 p_e, 도서관에서 실제 이용 가능해진 시각 a_e, 효력 구간 [v_start,v_end)를 따로 기록한다. 제안:

$$
A_t(c,e)=\mathbf{1}[a_e\le t]\mathbf{1}[t\in V_e(c)]\mathbf{1}[\mathrm{scope}(e,c)=1].
$$

V_e(c)는 해당 주장 종류에 대한 유효시점 집합이다. 예컨대 현재 채택 상태를 묻는 경우와 이전 개정의 내용이 무엇이었는지를 묻는 경우 V_e의 의미가 다르다. p_e가 t보다 빠르다는 이유만으로 a_e도 빠르다고 가정하지 않는다. 정보가 없으면 A를 1로 보간하지 않고 unknown으로 남긴다. 역사 회고 모드에서 사후 발견 자료를 사용하는 경우에는 당시 판단 재현 모드와 분리한다. 참고: 개정과 시간의 표현 기반 W3C PROV-O(2013), https://www.w3.org/TR/prov-o/ ; 실제 개정 대비 연구 Schuster et al. (2021), https://aclanthology.org/2021.naacl-main.52/ .

### 1.2 스코프·부분 지지·반박을 직교적으로 기록한다

기존 K104의 E/P/N/C/X/M/U/V를 그대로 사용하되 단일 레이블만으로 오류 원인을 소거하지 않는다.

| 차원 | 값 | 반례 또는 처리 |
|---|---|---|
| 인용 상태 | present / M(없음) / U(접근 불가) | M·U는 진실값을 의미하지 않는다 |
| 범위 | match / V(비적용) / unknown | A 공장의 결과로 B 공장 채택 입증 불가 |
| 의미 지지 | E(완전) / P(부분) / N(불충분) / C(반박) | 주장에 있는 숫자만 맞으면 P일 수 있다 |
| 충돌 | X 또는 없음 | 같은 조건의 유효한 근거 사이 반대 관측이 있으면 별도 표시 |
| 인식 상태 | hypothesis / observation / rejected / adopted / unresolved | 관측 결과를 승인으로 바꾸지 않는다 |
| 근거 종류 | primary measurement / derived / review / report / decision log | 같은 측정치의 복제 보고서들을 새 실험으로 세지 않는다 |

Sarol et al.의 분류에는 실제 인용의 과잉 단순화·수치 오인용·간접 인용·인용 범위 모호성 등이 따로 존재한다(2024 Bioinformatics, §2.2, https://academic.oup.com/bioinformatics/article/40/7/btae420/7699794). 위 표는 이를 버전 그래프로 확장한 제안이다. 기존 레이블과 달라지는 것은 여러 원인 플래그를 동시에 보존한다는 점이다.

부분 지지는 단순 문자열 일치가 아니라 실제로 원래 명제의 일부를 뒷받침하는 경우로 한정한다. 반박은 같은 의미·측정 범위·시점에서 핵심 명제를 부정하는 경우다. 서로 다른 조건의 반대 결과는 자동 C가 아니라 V 또는 조건부 차이로 표시한다. 미인용과 미검색은 별개: 인용이 없는 문장이 실제로 입증 가능한지 추가 검색할 수 있으나 그 검색 결과로 원래 응답의 citation recall을 소급해서 올리지는 않는다.

### 1.3 조건 논리의 실패를 정의한다

가상의 근거: 조건 K를 만족하면 정책 R에서 비용이 낮아진다. 명제를 K⇒L(R)로 적는다. 여기서 K는 조건의 참/거짓, L(R)은 R의 비용 감소 명제다. K⇒L에서 L을 독립 명제로 떼는 것은 K가 참이라는 별도 근거가 없으면 정당하지 않다. L⇒K라는 역도 성립하지 않는다. 즉 (K⇒L)∧K는 L을 함의하지만 K⇒L 단독은 L을 함의하지 않는다.

| 가상 원문 | 판정 대상 | 정확한 처리 |
|---|---|---|
| 15회 짝 시드의 평균 비용이 감소했음 | 모든 시드에서 비용 감소 | 불충분/과잉 일반화, 개별 양의 비용 변화가 제시되면 반박 |
| 처리량 감소가 없으면 채택 검토 | 채택 완료 | 불충분, 조건문과 승인 상태를 분리 |
| 모든 시드에서 절대 비용 증가 금지 | 평균 상대 비용이 음수이면 계약 충족 | 일반적으로 불충분; 한 시드에서 양수가 되면 계약 반박 |
| 추정치 -2%, 구간 [-5%, +1%] | 비용 감소가 통계적으로 확립 | 방향 미확립, 추정값과 추론을 분리 |
| 모델 검증 범위가 온도 T이고 습도 검증은 없음 | 모든 조건의 건조 정확도가 검증됨 | 부분/불충분 |
| 구버전 레버 L1이 L2로 이름만 변경됨 | 새 모델에 같은 레버가 존재 | 개념 ID·의미 유지가 확인되면 지지 가능; 단위/정의까지 변경됐으면 비적용 |

모두 설계를 검증하기 위한 인공 사례이며 실제 프로젝트 성적이나 문헌 수치가 아니다. 조건절의 오판에 대한 실증 출처 McCoy et al. (2019), https://aclanthology.org/P19-1334.pdf ; 과학 근거의 구체성 문제 Wadden et al. (2022), https://aclanthology.org/2022.findings-emnlp.347.pdf .

## 2. (b) 표준적 방법에 대한 반례와 고장 메커니즘

### 2.1 원자 주장 분해가 분모를 조작한다: FActScore 재검토

Miriam Wanner, Seth Ebner, Zhengping Jiang, Mark Dredze, Benjamin Van Durme (2024, *SEM, pp.153–175), A Closer Look at Claim Decomposition. 원문 https://aclanthology.org/2024.starsem-1.13.pdf .

저자들이 지적한 것은 분해 방식이 생성 모델과 별개의 오류원이라는 점이다. 분해 품질에는 원문 정보 보존(coverage), 원문에서 실제 말한 내용만 추출(coherence), 독립 판정 가능성(atomicity)이 있다. §8에서 DecompScore(원래 문장으로 지지되는 하위 주장 수의 전기당 평균)는 분해법별 20.0~42.3으로 달랐고, FActScore도 분해법에 따라 달랐다. 전기는 생성된 인물 소개 자료이며 이 범위를 제조 문장의 기대 원자 수로 사용할 수 없다. 출처: https://aclanthology.org/2024.starsem-1.13.pdf (Fig.3, Appendix Table 2).

K104의 수학적 반례: 원래 주장 4개 중 3개가 지지, 1개가 무지지라고 하자. 원래 완전성은 3/4=75%. 무지지 주장을 원자화 단계에서 삭제하면 3/3=100%. 지지 주장 하나를 동일 의미의 네 주장으로 중복하면 6/7≈85.71%. 반대로 무지지 주장의 조건을 불필요하게 여러 개로 분할하면 점수가 하락한다. 원본 답변은 동일하다. 따라서 분모가 평가기의 출력에 따라 변하면 생성기가 아니라 평가기의 변경을 보상할 수 있다.

새 진단 지표(제안): 고정 사람 의미 단위 집합 H와 자동 분해 집합 D에 대해 독립 판정자가 보존된 명제 대응 M을 판단한다. 조건·양화사·원문 주체가 달라지면 대응으로 인정하지 않는다.

$$
Cov_D=\frac{|\{h\in H:\operatorname{preserved}(h,D)\}|}{|H|},\qquad
Coh_D=\frac{|\{d\in D:\operatorname{licensed}(d,\mathrm{original})\}|}{|D|}.
$$

단위: 주장 또는 의미 단위의 개수에 대한 비율(0~1). 보존 여부는 사람의 집합 판정이다. |H|=0 또는 |D|=0인 경우 NA 및 해당 사례 수를 별도 표기한다. 중복 제거는 동일 명제의 의미 식별자를 기준으로 하며, 표면 문자열 기준으로 하지 않는다. 원래 보고서 점수 R을 사람 분해로 계산한 값 R_H와 자동 분해 R_D의 차이도 별도 기록한다.

$$
\Delta_D=R_D-R_H.
$$

단위: 비율, 100배하면 퍼센트포인트(pp). 여러 분해법을 바꿔보는 민감도 시험에서 모델 순위가 반전되면 고정 금표 경계가 확립될 때까지 자동 평가 채택을 중단한다. 원자화가 단문·단일 속성·명시적 조건에서는 유용할 수 있으나 복합 조건의 논리 구조가 사라질 때 오히려 문장 단위 평가가 안전하다. 직접 근거: https://aclanthology.org/2024.starsem-1.13/ .

### 2.2 NLI의 높은 평균 성능이 논리의 정확성을 의미하지 않는다

R. Thomas McCoy, Ellie Pavlick, Tal Linzen (2019, ACL, pp.3428–3448), Right for the Wrong Reasons: Diagnosing Syntactic Heuristics in Natural Language Inference. https://aclanthology.org/P19-1334.pdf .

HANS는 학습 데이터의 피상적 단서를 이용하는 모델을 검출하는 영어 통제 시험이다. 연구 당시 MNLI로 학습한 BERT 등은 함의 예제는 잘 맞췄으나 어휘 중첩, 부분 문자열, 구성 성분 휴리스틱에 반하는 비함의 예제를 대거 놓쳤다. BERT의 특정 하위 범주에서는 주어·목적어 교환 0%, 조건절 밖 결과를 독립 사실로 잘못 인정하지 않는 능력 0%, 조건절 안 전제에 대한 비함의 식별 49%가 보고되었다(논문 §5, Fig.1, p.3432). 이는 2019년 해당 통제 범주의 정확도이며 현대 모델 일반의 수치로 인용하면 안 된다. https://aclanthology.org/P19-1334.pdf .

반대 방향의 증거도 중요하다. 동일 논문 §6의 보강 학습은 일부 미본 템플릿에 전이되었지만, 함의 수동태 범주를 보류한 시험에서 BERT의 정확도가 0%인 사례도 있었다. 따라서 어려운 음성 사례를 개발 데이터에 추가하는 것이 모든 논리 패턴의 일반화를 보장하지 않는다. https://aclanthology.org/P19-1334.pdf .

우리용 규칙: 판/설비/버전 ID, 평균 대 전칭, 분자·분모, 단위, 조건식, 시간, 정책의 승인 상태를 한 항목씩 교체한 최소 대비 쌍을 생성한다. 원본과 교란본의 표면 어휘가 유사하게 유지되도록 한다. 한쪽만 맞히는 평가기는 통과시키지 않는다.

$$
Acc_{pair}=\frac{1}{B}\sum_{b=1}^{B}\mathbf{1}[\hat y_b^+=y_b^+ \land \hat y_b^-=y_b^-].
$$

B는 서로 대비되는 근거 쌍 수, +는 지지 근거, -는 비지지 또는 반박 근거; y는 독립 정답, hat y는 모델 예측이다. 단위: 쌍에 대한 비율. 기존의 사례별 정확도보다 엄격하며 이 식 자체는 K104 제안이다. 반대 근거: https://aclanthology.org/P19-1334/ ; https://aclanthology.org/2021.naacl-main.52/ .

### 2.3 구버전과 신버전: 개정에 반응하지 않는 검증기

Tal Schuster, Adam Fisch, Regina Barzilay (2021, NAACL, pp.624–643), Get Your Vitamin C! Robust Fact Verification with Contrastive Evidence. https://aclanthology.org/2021.naacl-main.52.pdf .

Wikipedia의 사실 수정 10만 건 이상을 토대로 40만 이상 주장–근거 쌍(합성 사례 포함)을 구성한 연구이다. 원문 §1에서 FEVER 학습 분류기의 대비 사례 판정 변화율은 56%, VitaminC 사례를 추가하면 86%였다. 이는 두 근거 사이 예측이 변경된 비율로, 두 판정을 모두 맞힌 비율과 같지 않다. 분모는 논문의 대비 사례이며 우리 그래프의 실제 버전 전이율은 not found. 저장소 README에는 45만 이상으로 설명되므로 논문과 릴리스 설명의 수치를 혼합하지 않는다. https://aclanthology.org/2021.naacl-main.52.pdf ; https://github.com/TalSchuster/VitaminC .

제안: 개정이 실제로 의미를 바꾼 대비 시험과 단순 표현만 바꾼 불변 시험을 둘 다 수행한다.

$$
Flip=\frac{\#(\hat y_{old}\ne\hat y_{new})}{B_{change}},\qquad
Inv=\frac{\#(\hat y_{old}=\hat y_{new}=y)}{B_{same}}.
$$

B_change는 사람 금표가 바뀌는 개정 쌍 수, B_same은 금표가 유지되는 표기 변경 쌍 수이다. 두 분모는 서로 다르며 0이면 NA. Flip만 높이면 임의 반전을 보상할 수 있으므로 2.2의 Acc_pair를 함께 적용한다. 단위: 0~1 비율. 반대 결론이 성립할 조건: 명시적인 구·신 개념 ID와 유효일 및 숫자 비교가 신뢰성 있게 저장된 경우, 검증 가능한 규칙 기반 비교가 의미 모델보다 더 정확할 가능성이 있다. 산업 데이터에서의 직접 비교: not found.

### 2.4 과학적 지지는 조건에 국한된다: 작은 코퍼스의 성공이 열린 도서관에서 무너짐

David Wadden, Kyle Lo, Bailey Kuehl, Arman Cohan, Iz Beltagy, Lucy Lu Wang, Hannaneh Hajishirzi (2022, Findings of EMNLP, pp.4719–4734), SciFact-Open: Towards open-domain scientific claim verification. https://aclanthology.org/2022.findings-emnlp.347.pdf .

기존 약 5천 초록 검색 환경과 달리 약 50만 초록의 개방형 과학 근거 평가에서 기존 시스템들이 최소 15 F1 포인트의 하락을 보였다. 네 모델의 상위 후보를 모아 사람 주석한 방식이며 전수 정답이 아니다. §4 Table 4의 구체성 추가 조사에서는 206쌍 중 115쌍은 범위 일치, 53쌍은 근거가 더 구체적, 18쌍은 근거가 더 일반적, 20쌍은 밀접 관련이지만 일치하지 않았다. 불일치 합계 91/206=44.17%. 또한 근거 초록이 둘 이상인 81개 주장 중 16개(약 20%)에서 지지·반박 근거가 함께 나타났다. 출처: https://aclanthology.org/2022.findings-emnlp.347.pdf (Fig.1, Table 4, §4). 이들은 특별히 주석된 부분집합의 분포이며 모든 과학 주장 중 오류율이 아니다.

위의 교훈은 두 가지다. 첫째, 논문이 부분집합에서 발견한 효과를 전체 모집단의 명제로 승격하면 오류이다. 둘째, 한 번 긍정 근거를 찾았다는 이유만으로 반대 근거가 없는 것은 아니다.

$$
P^{+}(c)=\{e:A_t(c,e)=1,\ S(c,e)=E\},\quad
P^{-}(c)=\{e:A_t(c,e)=1,\ S(c,e)=C\}.
$$

P+와 P-는 근거 집합. 상충 플래그 X(c)=1[P+와 P-가 모두 공집합 아님]. 서로 다른 유효 범위의 자료가 섞였거나 근거 자체의 질이 다르면 독립 전문가가 적용 가능성을 먼저 판정한다. 집합의 충돌 여부는 진실 확정이 아니고, P-가 비어 있다는 것은 검색된 반박이 없다는 뜻일 뿐이다. 발견하지 못한 근거를 negative gold로 자동 지정하지 않는다. 설계 근거: 위 논문의 pooling 및 conflicting evidence 분석.

### 2.5 실제 논문 인용: 인간도 오류의 경계를 쉽게 합의하지 못한다

Sarol, Ming, Radhakrishna, Schneider, Kilicoglu (2024, Bioinformatics 40(7), btae420), Assessing citation integrity in biomedical publications: corpus annotation and NLP models. https://academic.oup.com/bioinformatics/article/40/7/btae420/7699794 .

이 연구는 실제 학술 인용의 문맥과 원문 근거 구간 및 오류 유형을 사람이 주석한 직접 자료이다. 합계 3,063 인용 사례. Table 1을 K104의 오류 유형에 대응해 재정리하면 다음과 같다. 원 분류는 하나의 주된 오류를 우선순위로 고른 것이므로 중첩 오류의 독립 발생률이 아니다.

| 원 라벨 | 건수 | 전체 인용 대비 | K104 위험 |
|---|---:|---:|---|
| ACCURATE | 1,863 | 60.82% | 정상 후보 |
| CONTRADICT | 92 | 3.00% | 근거와 주장 반대 |
| NOT_SUBSTANTIATE | 243 | 7.93% | 일부 또는 전체 미입증 |
| IRRELEVANT | 217 | 7.08% | 관련 없어 의미 근거가 없음 |
| MISQUOTE | 38 | 1.24% | 수치·단위·분모 오독 |
| OVERSIMPLIFY | 111 | 3.62% | 조건 삭제·과잉 일반화 |
| INDIRECT | 82 | 2.68% | 원천 측정 아닌 재인용 |
| ETIQUETTE | 417 | 13.61% | 인용 경계 모호·뭉뚱그린 인용 |
| 총 오류 | 1,200 | 39.18% | 이 표의 데이터에 한정 |

출처(모든 행): Sarol et al., Table 1, https://doi.org/10.1093/bioinformatics/btae420 . 자료의 선정과 주석 정책에 의존하므로 39.18%를 우리 도서관의 예상 오류율로 사용하지 않는다. 또한 minor/major 구분은 연구의 조작적 정의이지 제조 의사결정에서 수치 오인용을 경미하게 취급하라는 뜻이 아니다.

실패 결과와 무효화에 특히 유용한 원문 수치:

| 실험 | 결과 | 반대 해석 |
|---|---|---|
| 인용 문맥 판별 | 인용 표시가 붙은 문장만 쓰는 단순 기준선 F1 0.94, PubMedBERT 0.93 | 복잡한 모델이 단순 규칙보다 나을 필요 없음 |
| 근거 문장 검색 | BM25+MonoT5 top-20 recall 0.53~0.55 | 많이 검색해도 금표 근거 문장의 약 절반이 누락될 수 있음 |
| 오류 분류 | MultiVerS top-20 micro/macro-F1 0.59/0.52; gold 문맥+gold 근거 oracle 0.75/0.78 | 검색을 완벽하게 하더라도 판정 오류가 남음 |
| GPT-4 few-shot | micro/macro-F1 0.65/0.45, NOT_ACCURATE F1 0.09 | 전체 평균과 양성 판정 성능은 음성 검출력을 가림 |
| 독립 주석 합의 | 문맥 κ 0.96; 근거 문장 0.20→0.37; 정확성 라벨 0.18→0.31 | 문맥 위치 합의와 의미 판정 합의는 다름 |
| 리뷰 대 원저의 오류 | 평균 0.37 대 0.40, p=0.095 | 리뷰의 오류가 더 적다는 우월성은 이 비교에서 통계적으로 확립되지 않음 |

출처(모든 행): Sarol et al. 2024, §3.1–3.3, Tables 2–4, https://academic.oup.com/bioinformatics/article/40/7/btae420/7699794 . GPT 모델 평가는 2024년 2월의 설정이며 최신 모델에 대한 결과가 아니다. recall의 단위는 금표 근거 문장 중 상위 k 문장에 검색된 비율; F1은 클래스별 또는 논문이 보고한 micro/macro 집계; κ는 첫 두 주석 단계 30개 원천 문서에서 평균 쌍별 Cohen κ. p값은 해당 논문의 비교 결과이며 등가성을 입증하지 않는다.

반대 방향의 사례: 문맥 경계가 인용 문장에 거의 한정된 과제에서는 단순 citance 기준선이 더 높은 점수를 얻었다. 그러므로 K104는 '새 평가기의 모든 단계가 개선된다'고 선언하지 말고 단계별로 기존 기준선을 남겨야 한다.

### 2.6 자동 판정기 자체가 편향된다: 재평가와 추정량 왜곡

Ameya Godbole, Robin Jia (2025, Findings of ACL, pp.22889–22912), Verify with Caution: The Pitfalls of Relying on Imperfect Factuality Metrics. https://aclanthology.org/2025.findings-acl.1175/ ; 저자 공개 전체 텍스트 https://arxiv.org/html/2501.14883v2 .

요약·RAG·질문응답의 11개 데이터셋 모음을 사용해 5개 대표 사실성 평가기를 재평가했다. 논문은 세분화된 평가 집합을 14개로도 집계한다. ExpertQA에서 GPT-4-turbo의 TPR 68%, TNR 53%이고 Bespoke-7B는 비슷한 balanced accuracy이지만 반대에 가까운 trade-off를 보였다. 14개 평가 집합 중 7개에서 두 평가기의 TPR/TNR 격차가 20%p를 넘었다(§3.2). 또 TofuEval-MediaS의 개선 여지 추정 오차는 동일 balanced accuracy임에도 -12.3% 및 +11.2%로 반대 방향이었다. 응답 단위에서는 -18.3% 및 +21.2%. 6개 이상 시스템 출력을 제공하는 8개 평가 집합에서 GPT-4-turbo, Bespoke-7B는 각각 평균 26%, 20%의 시스템 쌍의 구별 가능성 판단을 잘못했다(§3.4–3.5; 유의한 순서와 비유의의 혼동을 포함하며, 실제 유의한 우열을 반대로 뒤집었다는 뜻은 아니다). https://arxiv.org/html/2501.14883v2 .

저자들은 표면 형태가 달라진 패러프레이즈와 서로 멀리 떨어진 근거를 종합하는 주장이 부당하게 낮은 점수를 받을 수 있다고 분석했다. 한영 도서관에는 직접적인 위험 신호지만 한국어 실측치는 아니다. https://aclanthology.org/2025.findings-acl.1175/ .

이를 수식으로 보면, 실제 엄격 지지율 r, 자동 판정기의 TPR=a=P(hat E|E), TNR=b=P(hat non-E|non-E)일 때 관측된 자동 양성율 q는

$$
q=ar+(1-b)(1-r), \quad q-r=(1-b)(1-r)-(1-a)r.
$$

단위 모두 무차원 비율. 동질적 오류율을 가정할 때 r=(q+b-1)/(a+b-1)로 역산할 수 있다. a+b=1이면 식별 불가이며 그 값에 가까우면 불안정하다. 이 식은 전체 확률법칙에 따른 본 보고서의 도출이고, 전제는 오류율이 적용 대상과 고정되었다는 것이다. 서로 다른 언어·답변·정책에서 a,b가 달라지면 전체에 하나의 보정값을 적용할 수 없다.

가상 예: 정책 A의 사람 지지율 r_A=0.80, a_A=0.60, b_A=0.90이면 q_A=0.50. 정책 B의 r_B=0.60, a_B=0.95, b_B=0.50이면 q_B=0.77. 실제 A가 20pp 우수하지만 자동 점수 B가 27pp 우수하다고 나온다. 즉 서로 다른 작성 방식의 평가 오차 분포만 바뀌어도 순위가 역전된다. 가상 계산이며 Godbole & Jia의 연구에서 직접 관측된 순위 역전 사례라고 주장하지 않는다.

$$
BA=\frac{a+b}{2},\quad FAR=1-b,\quad FRR=1-a.
$$

BA는 balanced accuracy, FAR는 비지지 금표의 거짓 수락률, FRR은 지지 금표의 거짓 거부율. 위험 비용이 다른 의사결정이라면 단순 BA나 F1만으로 평가기를 선택할 수 없다. 근거: https://arxiv.org/html/2501.14883v2 .

### 2.7 사후 합리화와 실제 근거 사용의 식별 불가능성

Wallat et al. (2025, ACM ICTIR), Correctness is not Faithfulness in Retrieval Augmented Generation Attributions, https://doi.org/10.1145/3731120.3744592 ; 2024년 저자 프리프린트 https://arxiv.org/pdf/2412.18004 .

저자 프리프린트 §5의 개입 실험에서는 원래 답변에서 인용한 표현을 별개 문서에 삽입한 후 다시 생성했다. 무작위 문서의 인용 전환 116/936(약 12%), 관련 있으나 원래 인용하지 않은 문서 57%, 다른 이유로 인용된 문서 55%. 비교 대상 표현이 새 응답에 다시 나타난 비율은 63~70%였다. 따라서 57%는 실험의 특정 교란 조건에서 관측된 값이지 모든 RAG 시스템의 모든 인용에서 직접 확정된 인과적 오류율이 아니다. 논문 §6은 문서 삽입 자체가 모델의 원래 의존 구조를 변경하지 않는다는 숨은 가정을 명시한다. https://arxiv.org/pdf/2412.18004 .

개입 시험 제안: 동일 질문과 출력 조건에서 핵심 근거 e를 수정한 e'로 치환하고 나머지 증거 D를 고정한다. 변경된 사실을 따라 답이 바뀌는지, 단순 관련 표현을 추가한 비증거 문서로 인용이 이동하는지 분리한다.

$$
\Delta_e=P(Y=c\mid D\cup\{e\})-P(Y=c\mid D\cup\{e'\}).
$$

Y는 반복 생성된 명제, c는 원래 명제, e'는 사실을 수정하거나 제거한 근거, 확률은 독립 반복 생성에서 해당 명제가 나타나는 비율. 단위는 확률차/pp. 독립적인 대체 지지 근거가 D에 남아 있으면 Δ_e≈0이어도 해당 원문 사용을 부정할 수 없다. 문서 배치·길이·순서·프롬프트를 함께 바꾸면 교란을 분리할 수 없다. 따라서 위 식은 사용 의존성 진단이지 완전한 인과적 설명이 아니다.

K104 적용: 질의 당시 제공한 문서 ID·내용 hash·순서, 실제 도구 조회 시각, 최종 인용 및 후첨부 여부를 기록하고 '검색 후 생성'과 '생성 후 검증용 인용'을 구별한다. 두 경우 모두 텍스트 지지 점수는 올바를 수 있다. 사후 인용을 숨기는 것을 금지하되 사후 검증용 인용 자체는 허용 가능하다. 공개 로그만으로 모델 내부 의존성을 완전하게 입증하는 방법: not found. 특정 산업 이중언어 그래프에서 독립 재현된 사후 합리화율: not found.

### 2.8 복수 근거 누락: 답변 오류와 인용 오류를 혼합하면 개선 원인을 알 수 없다

Jan Buchmann, Iryna Gurevych (2026, TACL 14, pp.1453–1481), Citation Failure: Definition, Analysis and Efficient Mitigation. https://aclanthology.org/2026.tacl-1.66/ ; 저자 프리프린트 https://arxiv.org/html/2510.20303 .

연구에서는 정답 자체가 틀려 완전한 근거를 붙일 수 없는 response failure와, 응답은 타당한데 필요한 인용이 빠진 citation failure를 구별한다. CITE-CONTROL로 추론 유형과 근거에 답이 직접 나타나는 정도를 조절했다. 프리프린트 §4.2에서는 정답 응답만 평가하는 방식과 전체 응답 평가 사이 다중 추론 MuSiQue/NeoQA의 차이가 일부 조건에서 최대 15 포인트라고 보고하며, 초기 추론 단계의 근거 누락을 확인한다. https://arxiv.org/html/2510.20303 .

우리 도서관에서는 최종 실험 보고서에 적힌 '채택 가능' 한 줄을 인용해도 그 이전의 가설, 판정 계약, 기준판, 비용 및 OTIF 측정, 개정 이후 적용 여부가 연결되지 않으면 감사용 결정 경로로는 부족하다.

정답으로 판정된 답변을 O=1로 하고 인용 집합이 완전한 사건을 Z=1이라 하면, 제안:

$$
r_{all}=P(Z=1), \qquad r_{valid}=P(Z=1\mid O=1),\qquad
r_{joint}=P(Z=1,O=1).
$$

분모는 각각 전체 응답 수, 타당 응답 수, 전체 응답 수. 타당 응답이 하나도 없으면 r_valid는 NA로 표기. r_valid만 높으면 정답을 많이 실패하거나 응답을 기피하는 모델이 유리해질 수 있으므로 r_all과 O의 비율 및 답변 누락률을 함께 보고한다. 이는 원문의 통제 아이디어를 우리 실험으로 변형한 수식이며 논문의 원래 recall@k와 동일 지표는 아니다. 단위: 응답 건수 기준 비율.

### 2.9 권위 증폭: 인용 그래프의 연결 수는 독립 증거 수가 아니다

Steven A. Greenberg (2009, BMJ 339:b2680), How citation distortions create unfounded authority: analysis of a citation network. https://www.bmj.com/content/339/bmj.b2680 ; https://pubmed.ncbi.nlm.nih.gov/19622839/ .

이 연구는 특정 의학 가설에 대한 242개 논문, 675개 인용의 네트워크에서 비판 근거 배제, 원자료가 없는 증폭, 가설이 사실로 인용되는 현상을 추적했다. 저자 초록의 수치는 사례 연구 한 건의 문헌 그래프 범위이며 모든 분야에서 동일한 현상이 같은 빈도로 발생한다는 주장이 아니다. 우리 사례에 중요한 것은 서로 다른 보고서가 동일한 실험을 재인용했을 때 보고서 간 합의가 독립 재현과 동일하지 않다는 점이다.

제안: 인용 그래프에서 source_root_id를 추적하여 unique primary root 수를 기록한다. 같은 로그·원시 시드 실행·측정 원문이면 번역본이나 요약본이 몇 개 있든 독립 root는 하나로 센다.

$$
n_{\mathrm{root}}(c)=|\{\mathrm{root}(e):e\in E_c,\ \mathrm{primary\_verified}(e)=1\}|.
$$

단위: 고유 근거 계보 ID 수. 관계가 불명확한 출처를 독립 root로 가정하지 않으며 unknown root 수를 표시한다. 같은 실험 데이터에 대한 독립 분석과 독립 실험도 별도로 분리해야 한다. root 수는 그 자체로 효과크기나 표준오차를 대신하지 못한다. 같은 연구 질문의 여러 관점 보고서는 오류 발견을 돕는 보조 자료로 유지하되 이를 독립 측정치 수로 승격하지 않는다. 설계 근거: https://www.bmj.com/content/339/bmj.b2680 .

## 3. (c) 수치의 사용 경계와 반대 조건

위 2절의 직접 수치를 다시 적용 범위 기준으로 요약한다. 이들은 서로 다른 지표/분모이며 평균하거나 하나의 성능 범위를 계산하지 않는다.

| 관측치 | 단위·분모 | 적용 가능 범위 | 직접 출처 |
|---|---|---|---|
| DecompScore 20.0~42.3 | 전기 1편당 원래 문장에 지지되는 하위 주장 평균 수 | 영어 인물 전기, 해당 분해 및 판정기 | https://aclanthology.org/2024.starsem-1.13.pdf |
| HANS 0%, 49% 등 | 해당 통제 예제 범주의 분류 정확도 | 2019 MNLI 학습 BERT 등; 조건문·어휘 중첩 진단 | https://aclanthology.org/P19-1334.pdf |
| VitaminC 56→86% | 대비 근거 쌍의 예측 변화율 | Wikipedia 개정 및 대비 학습 설정; 두 쪽 정확도 아님 | https://aclanthology.org/2021.naacl-main.52.pdf |
| SciFact-Open ≥15 F1 포인트 하락 | 과학 주장/근거 검색·판정 F1 | 약 5천→50만 초록의 평가 조건 변화 | https://aclanthology.org/2022.findings-emnlp.347.pdf |
| 44.17% 범위 불일치; 약 20% 양방향 근거 | 각각 91/206 쌍, 16/81 다중 근거 주장 | 해당 주석 부분집합; 산업 분포 아님 | https://aclanthology.org/2022.findings-emnlp.347.pdf |
| 오류 39.18%; κ 0.18~0.31 | 1,200/3,063 인용; 두 단계 30원천 문서의 쌍별 정확성 라벨 합의 | 해당 생의학 인용 말뭉치 | https://doi.org/10.1093/bioinformatics/btae420 |
| GPT-4 오류 클래스 F1 0.09 | NOT_ACCURATE의 정밀도와 재현율 조화평균 | 2024.02 few-shot, 검색 top-5 문장 | https://doi.org/10.1093/bioinformatics/btae420 |
| 68/53% TPR/TNR | 사람 지지/무지지 클래스 각각의 판정 정확도 | ExpertQA, GPT-4-turbo 설정 | https://arxiv.org/html/2501.14883v2 |
| 12%, 55%, 57% | 교란 조건별 인용 전환율 | 원래 명제 재출현에 제한되는 사후합리화 진단 | https://arxiv.org/pdf/2412.18004 |
| 최대 15 포인트 차이 | 전체 대 정답 조건부 근거 recall 비교 | CITE-CONTROL 프리프린트의 일부 다중 추론 모델·자료 | https://arxiv.org/html/2510.20303 |

전이 조건: 영어 표면 어휘 기반 자료를 한국어 원문이나 번역 기반 자료로 옮길 때에는 각 방향에 대해 별도 평가가 필요하다. 기계 번역이 수치·조건·양화사·부정·주체를 그대로 보존한다는 것은 전제이며 검증되지 않은 경우 해당 예제에 U를 붙인다. 동일 산업의 데이터도 장부 정의, 시간 단위, 버전, 보고서 장르, 원천 문서의 접근성이 바뀌면 다시 시험한다. 자료 전이의 실증적 위험: https://aclanthology.org/2022.findings-emnlp.347/ ; https://arxiv.org/html/2501.14883v2 .

반대 조건을 미리 명시한다. 정형 단일 필드, 고정 버전의 완전한 원문, 한 개의 직접 지지 문장, 명확한 범위·단위가 있는 경우에는 간단한 규칙 또는 NLI가 충분할 수 있다. 복합 분해·긴 문맥·추가 LLM 호출이 오히려 누락과 비용을 만들면 단순 기준선을 채택한다. 실제 인용 문맥 분류에서 단순 방법이 미세조정 모델을 근소하게 앞선 사례는 위 Sarol 논문 Table 2에 있다. 우리 사례에서 그러한 우열이 이미 검증됐다는 근거는 not found.

## 4. (d) 공개 검증 자료: 긍정만 있는 벤치마크를 배제한다

| 자료 / 저자, 연도, 발표처 | 관측 단위와 음성 사례 | 공개 접근 및 이용 조건 | 알려진 한계 |
|---|---|---|---|
| Citation Integrity, Sarol et al., 2024 Bioinformatics | 실제 인용 문맥–인용된 논문 증거 구간, 정확/부분미입증/반박/무관/수치오류 등 3,063건 | https://github.com/ScienceNLP-Lab/Citation-Integrity ; 저장소 MIT 표시. 원 논문·제3자 전문의 재배포 권리는 별도 확인; 70/10/20 원천 논문 train/dev/test 분리 | κ 낮음, 실제 인용 문맥이 대상이라 미인용 주장 자체의 recall 금표는 아님 |
| SciFact-Open, Wadden et al., 2022 Findings EMNLP | 과학 주장–초록/근거 문장, SUPPORTS/REFUTES/NEI, 구체성 차이 및 상충 | https://github.com/dwadden/scifact-open ; 저자 README에 다운로드 스크립트 및 기존 모델 예측 제공. 저장소 페이지에서 별도 포괄 데이터 라이선스 확인 not found; 초록 권리와 데이터 배포 조건 별도 확인 | pooling으로 미주석 관련 근거 존재, 생의학 중심 초록, 조건 불일치 |
| VitaminC, Schuster et al., 2021 NAACL | 동일 주장에 대한 거의 동일한 지지·비지지 근거; 실제 편집 기반과 합성 편집 | https://github.com/TalSchuster/VitaminC ; 코드 MIT, 데이터는 Wikipedia 해당 문서 조건 또는 조건 확인 불가 시 CC BY-SA 3.0: https://github.com/TalSchuster/VitaminC/blob/main/DATA_LICENSE | 실제 편집이 언제나 현실의 진실을 보장하지 않음; 영어 Wikipedia 중심 |
| SciCiteVal, Qinyue Liu, Yongxin Zhou, Cyril Labbe, 2026 LREC, pp.1603–1611 | 사람이 주석한 인용 문맥–원문 근거 구간 1,034건(정확 302, 부정확 302, 무관 430) | 학술대회 공식 설명 https://aclanthology.org/2026.lrec-1.125/ ; https://lrec.elra.info/lrec2026-main-125 . 데이터 공개가 선언됐으나 다운로드 파일과 데이터 라이선스 직접 확인 not found. 논문집 CC BY-NC 4.0은 데이터의 허가와 동일시하지 않음 | PDF 다운로드 실패로 세부 주석 절차·분류 성능·권리 확인 보류. 즉시 벤치마크 채택하지 않음 |
| HANS, McCoy et al., 2019 ACL | 문장 전제–가설, 비함의 대조 사례 | https://aclanthology.org/P19-1334/ ; 통제 NLI 평가셋 공개 연구. 실제 데이터 재배포 조건 직접 확인 not found | 합성 구문 진단 자료이며 사람이 판단한 실제 인용 문맥 금표는 아님; 보조 스트레스 시험 |
| CITE-CONTROL, Buchmann & Gurevych, 2026 TACL | 추론 사슬·답변–근거 관계가 조절된 인용 누락 시험 | https://aclanthology.org/2026.tacl-1.66/ ; https://arxiv.org/html/2510.20303 (저자 공개 저장소 링크 포함). 데이터/코드 개별 권리 및 전량 인간 주석 여부 직접 확인 not found | 통제형 자료, 원래 claim–passage 인간 gold의 대체물이 아님 |

직접 인간 주석 pair 검증에는 앞의 Citation Integrity를 최우선으로 사용하고 SciFact-Open과 VitaminC를 범위·개정 진단에 추가한다. HANS 및 CITE-CONTROL은 서로 다른 능력을 검증하는 스트레스 시험이며 원래 인용 정확성 점수에 섞지 않는다. 사람 쌍 정답지로 사용할 원본 라벨의 범위, 미주석, 합성 여부, 원천 문서의 권리 상태를 데이터 manifest에 기록한다.

공개 자료의 확인 가능한 음성 예시는 원문의 재배포 대신 다음처럼 의미를 설명한다.

- SciFact-Open Table 4는 교육병원 전반의 의료 성과라는 일반 주장과 부인과 암 환자 결과라는 좁은 근거를 비교한다. 적용 집단이 다르므로 직접 지지로 취급하지 않는 새 범위 진단이 필요하다. 원문은 자체 범위 주석 및 라벨 규칙이 있으므로 우리 기준으로 재라벨링하면 별도 데이터 버전을 기록한다. https://aclanthology.org/2022.findings-emnlp.347.pdf .
- VitaminC Fig.1은 한 도시의 인구 수치가 개정되면서 특정 임계값 초과 여부가 달라지는 사례다. 문서 이름과 나머지 표현이 거의 그대로여도 판정이 바뀌어야 한다. https://aclanthology.org/2021.naacl-main.52.pdf .
- Citation Integrity의 오류 분류에는 수치 오인용, 간접 인용, 반박 및 인용 문맥의 모호성에 관한 구체 예시가 포함된다. https://academic.oup.com/bioinformatics/article/40/7/btae420/7699794 .

한영 제조/물류 시뮬레이션 버전 결정 그래프에서 두 사람이 독립 주석한 claim–passage, query–document, 다중 근거 집합, 부정·충돌·미인용을 동시에 제공하는 공개 말뭉치: not found. 공개 자료에 없는 각 위험 조건은 내부 봉인 시험에서 실제 사례를 수집해야 한다.

## 5. (e) 재현 가능한 비교: 기존 방법이 이길 수도 있도록 설계한다

### 5.1 두 개의 시험과 독립 주석의 분리

실험 A(평가기 비교): 동일 동결 질의, 고정 응답, 동일 사람 원자 주장 경계와 인용 구간을 모든 평가기에 제공한다. 후보 평가기의 장점을 측정하되 분해·검색·판정 개선을 혼합하지 않는다. 먼저 gold 근거 oracle, 실제 검색 근거, 자동 분해까지 단계별로 시험한다. 실험 B(답변 시스템 비교): 각 생성 시스템의 답변을 독립 인간 판정하고 실제 답변의 인용 완전성과 정확성을 비교한다. 요구 답변 항목 충족률, 기피율, 인용 연결 수, 조건부 오류 등을 함께 기록한다. 실험 A의 자동 평가 개선을 실험 B의 의사결정 개선으로 착각하지 않는다. 설계 근거: https://doi.org/10.1093/bioinformatics/btae420 ; https://arxiv.org/html/2501.14883v2 .

독립적인 qrel 주석은 검색 결과에 대한 적합성을 판단하고, claim-evidence 주석은 주장 지지 및 범위를 판정한다. 새 후보가 기존 풀 외에서 찾은 문서를 무조건 오류로 채점하지 말고 별도 블라인드 판단을 받는다. 근거: https://aclanthology.org/2022.findings-emnlp.347/ .

| 팔 | 구현 | 검증할 반대 가설 |
|---|---|---|
| B0 | 유효 URL/인용 표지가 있으면 지지라고 하는 단순 기준선 | 표지 수만으로 충분하다는 주장을 기각할 수 있는가 |
| B1 | 고정 원자 주장+문장/구간 NLI 이진 판정, 개발 집합 임계값 | 범위·수치·반박에서 복잡한 C1보다 잘할 수 있는가 |
| B2 | 보고서 필드와 그래프의 형식·버전·단위·승인 상태 정형 규칙 | 정형 문제에서는 언어 평가기 없이 더 잘하는가 |
| C1 | B2의 적용 범위 게이트 + NLI/LLM 의미 판정 + 공동 근거/상충 검사 + abstention | C1이 추가 비용에 상응하는 음성 검출 및 완전성을 얻는가 |
| O | 실제 사람이 표시한 근거와 주장 경계로 판정 | 검색·분해 오류를 제거한 경우에도 오분류가 남는가 |

모델, 프롬프트, 임계값, 단위 변환 코드, graph snapshot, 데이터 hash, 검색 후보 수 k, 문서 분할 길이와 overlap, 언어 변환 모델을 기록하고 봉인 시험에 맞춰 수정하지 않는다. 사람 주석자는 어느 팔의 출력인지, 자동 점수, 상대의 판단을 보지 않는다. 출처 신원 또는 시점이 판단에 필요하면 정보를 가리지 말고 시스템 이름만 가린다.

### 5.2 사람 판정의 불확실성까지 시험

두 명의 한영 판정자가 모든 봉인 쌍을 독립 판단하고, 시뮬레이션의 측정·계약을 읽을 수 있는 제3자가 이유를 기록하여 분쟁을 조정한다. 원본 레이블을 덮어쓰지 않는다. 예시 표본 설계(제안): 개발 질의 가족 30, 봉인 가족 60; 동일한 질의의 KO/EN 번역·구버전·신버전·패러프레이즈·최소 교란은 가족 내에 묶는다. 숫자는 예산과 신뢰구간을 검토해 변경 가능하나 시험 개봉 전 고정한다. 실제로 60개 가족을 수집했다는 뜻이 아니다.

합의는 두 판단자의 혼동표에서 직접 계산한다. Cohen, Jacob (1960, Educational and Psychological Measurement 20(1), pp.37–46), A Coefficient of Agreement for Nominal Scales, https://doi.org/10.1177/001316446002000104 .

$$
p_o=\frac{\sum_l n_{ll}}{n},\quad
p_e=\sum_l \frac{n_{l\cdot}}{n}\frac{n_{\cdot l}}{n},\quad
\kappa=\frac{p_o-p_e}{1-p_e}.
$$

n은 쌍을 두 사람이 모두 판단한 건수; n_ll은 같은 레이블 l로 일치한 건수; 행/열 합은 각 판단자의 해당 클래스 사용 빈도. κ는 무차원이며 p_e=1이면 정의되지 않는다. 주장 추출(경계 매칭), 단일 구간 의미 관계, 근거 충분 집합, 버전 적격성 및 인용 필요 여부를 각각 계산한다. 다수 라벨로 변환한 뒤만 측정하면 disagreement가 사라지므로 원래 다분류와 E/non-E 이진을 병기한다.

주석 합의가 낮을 때 정답을 억지로 하나로 만들지 않고, 두 주석자가 수락한 경우만 확실한 양성으로 하는 하한 및 적어도 한 사람이 수락한 상한을 제안한다.

$$
R_{low}=\frac{\sum_i 1[y_{i1}=E \land y_{i2}=E]}{N},\quad
R_{high}=\frac{\sum_i 1[y_{i1}=E \lor y_{i2}=E]}{N}.
$$

N은 공통 고정 주장 수. 이 구간은 사람 판단 차이에 대한 민감도 범위이지 확률론적 95% 신뢰구간이 아니다. 두 사람이 모두 같은 오류를 범할 수도 있다. Sarol et al.의 실제 낮은 합의는 이 절차를 요구할 이유이지 우리 도서관의 기대 κ가 아니다. https://doi.org/10.1093/bioinformatics/btae420 .

### 5.3 정확성·완전성 정의와 오류 회피

기존 보고서의 엄격 R/P를 유지하고 점수 해킹을 드러내는 별도 지표를 추가한다.

$$
R=\frac{\sum_{i=1}^N \mathbf{1}[J(c_i,E_i)=E]}{N},\qquad
P=\frac{\sum_{i=1}^{N}\sum_{e\in E_i}\mathbf{1}[\mathrm{validContribution}(c_i,e,E_i)]}{L},\quad L=\sum_i |E_i|.
$$

N=인용 필요 원자 주장 수(미인용 포함), E_i=실제 인용 연결 집합, L=인용 연결 수(동일 연결 중복 제거 규칙 사전 명시). J=근거 집합에 대한 사람 gold. validContribution은 모순이 없는 충분 집합에서 완전 지지 또는 필수 공동 지지에 실질 기여하는 적격 인용으로 제안한다. 대체 가능한 중복 지지 인용을 어떻게 다룰지는 별도 정책으로 고정하고, 임의 최소 집합 선택으로 점수가 변하면 엄격 P 외에 원시 edge support도 보고한다. 본 보고서의 fixture에서는 중복이 없다. P의 분모에 부정확·접근 불가·비적용 인용도 포함한다. 분모 0은 NA. 단위: 비율 또는 %. 공통 지표 출처: Nelson F. Liu, Tianyi Zhang, Percy Liang (2023, Findings EMNLP), https://aclanthology.org/2023.findings-emnlp.467/ ; Tianyu Gao, Howard Yen, Jiatong Yu, Danqi Chen (2023, EMNLP), https://aclanthology.org/2023.emnlp-main.398/ .

$$
F_{cite}=\frac{2RP}{R+P},\quad
FAR_{crit}=\frac{FP_{crit}}{N_{crit}^{-}},\quad
F1_l=\frac{2TP_l}{2TP_l+FP_l+FN_l}.
$$

F_cite는 두 비율의 조화평균(둘 다 0이면 0), N_crit^-는 사람이 미충족으로 판정한 중요 조건 음성 사례 수, FP_crit는 그중 자동 수락 사례 수, TP_l/FP_l/FN_l은 클래스 l을 기준으로 한 건수. macro F1은 사전 정의된 클래스의 F1 산술평균. 평가 범주에 시험 표본이 없어 F1이 정의되지 않는 경우 NA를 사전에 정한 방식으로 처리하고 범주별 표본 수를 공개한다.

$$
H=\frac{\#\mathrm{addressed\ required\ items}}{\#\mathrm{required\ items}},\qquad
Coverage_{\tau}=\frac{\#\mathrm{automated\ decisions\ not\ deferred}}{\#\mathrm{all\ decisions}}.
$$

H는 금표 필수 답변 항목 충족률, Coverage는 평가기가 사람에게 보류하지 않은 비율. 어려운 주장을 삭제하거나 모든 사례를 보류하는 방법의 점수 개선은 이 두 지표로 감시한다. C1의 비용(초/주장, 초/응답, 토큰/응답, 사람 검토 시간)도 독립 기록한다. 개별 지표는 결정을 대신하지 않으며 통합 가중치가 보편적이라는 근거는 not found.

### 5.4 공개 실제 결과 재분석 및 재현 진입점

Sarol et al.의 공개 자료 라벨 분포로 단순 기준선의 성능을 산술 재현할 수 있다. 3,063건 전부를 정확하다고 하는 기준선은 정확도 1,863/3,063≈60.82%이고 이진 ACCURATE vs 나머지의 양성 F1=2×1,863/(3,063+1,863)≈0.7564, 음성 F1=0, binary macro-F1≈0.3782이다. 원 논문의 3분류(ACC/N_ACC/IRR)로 계산하면 always-ACC macro-F1≈0.2521이다. 주의: 전체 코퍼스 분포로 계산한 값이므로 논문의 held-out 시험 성능(아래)과 직접 우열을 판정하면 안 된다. 출처: https://doi.org/10.1093/bioinformatics/btae420 .

원 논문은 test 기준선 및 변형을 다음과 같이 공개했다(Table 4). 이 표는 독립 실행이 아니라 이미 공개된 비교 결과를 재기록한 것이다.

| 비교 | micro F1 | macro F1 | N_ACC F1 |
|---|---:|---:|---:|
| MultiVerS 제목+초록 | .56 | .43 | .38 |
| MultiVerS 상위 5문장 | .58 | .50 | .43 |
| MultiVerS 상위 20문장 | .59 | .52 | .43 |
| gold 문맥+근거 oracle | .75 | .78 | .57 |
| GPT-4 in-context | .65 | .45 | .09 |

원문: https://academic.oup.com/bioinformatics/article/40/7/btae420/7699794 . micro만 기준으로 GPT-4를 택하면 정반대로 오류 검출이 열악한 평가기를 선택할 수 있다. 이는 citation completeness 자체의 비교가 아니라 평가기 분류 성능의 비교이다.

재현 절차: https://github.com/ScienceNLP-Lab/Citation-Integrity 의 Data, README 및 코드에서 원천 논문 분리 70/10/20을 유지하여 데이터와 모델 가중치를 검토하고 동결한다. claims_train.jsonl / claims_dev.jsonl / claims_test.jsonl 및 corpus를 연결하고 README의 모델 추론 명령을 사용한다. 스크립트 실행 전 의존성과 외부 코드, 모델 가중치 라이선스를 확인한다. 별도로 https://github.com/dwadden/scifact-open 에서 데이터와 기존 예측 파일을 확보한 뒤 저자 script/run_eval.py로 Table 5를 재현할 수 있다. README는 bootstrap 평균을 보고한 원 논문과 약 0.1 F1 차이가 날 수 있음을 알린다. 두 저장소의 실제 파일 다운로드 및 모델 실행은 이번 조사에서 하지 않았으며 새 성능은 not found.

### 5.5 봉인할 반례: 가상 fixture와 기대값

아래는 실도서관의 내용을 사용하지 않은 인공 사례이다. 실제 봉인 시험에서는 이 예시를 개발에 사용하고, 같은 오류 구조를 지닌 새로운 그래프·질문 가족에서 테스트한다. 이미 문서에 적어 공개한 fixture를 진정한 held-out으로 주장하지 않는다.

| 주장 | 실제 인용 근거의 내용(가상) | 사람 gold 기대값 | 인용 수 | 엄격 기여 수 |
|---|---|---|---:|---:|
| c1: 판 A, v1의 기준판에서 비용 감소 | 정확히 해당 측정 | E | 1 | 1 |
| c2: 규칙 R 채택, 비용·OTIF 계약 모두 충족 | e2a 비용 조건, e2b OTIF 및 승인 조건; 두 개가 함께 필요 | E | 2 | 2 |
| c3: 모든 시드에서 감소 | 평균 감소만, 개별 시드 정보 없음 | P | 1 | 0 |
| c4: 법규 위반 없음 | 같은 판·버전에서 위반 발생 기록 | C | 1 | 0 |
| c5: 열처리 결과 RMSE를 달성 | 인용 없음 | M | 0 | 0 |
| c6: 과거 결정 당시 채택됨 | 미래 승인 버전만 인용 | V | 1 | 0 |
| c7: 동일 조건에서 측정 결과가 증가 | 지지 한 건과 직접 반박 한 건을 같이 인용했으나 무조건 사실이라고 단정 | X | 2 | 0 |
| c8: 공정 조건의 계측값 | URL은 있으나 원문 접근 불가 | U | 1 | 0 |

B0는 인용이 붙은 7개 주장 및 9개 연결을 수락하므로 R=7/8=0.875, P=9/9=1, F=14/15≈0.9333. 엄격 금표의 R=2/8=0.25, P=3/9≈0.3333, F=2/7≈0.2857. B0는 실제 금표 대비 R을 62.5pp, P를 66.67pp 과대 추정한다. 이 차이는 새로운 모델의 개선량이 아니라 인용 존재가 지지를 대신할 수 없음을 보여주는 계산 반례이다. C1이 이 표를 맞히는지는 실제 평가기를 실행하기 전에는 not found.

판정 기준의 주의점: c7의 지지 근거 한 개는 쌍 자체로는 E이지만, 위 엄격 P의 정의에서는 무조건적 결론에 충돌이 있어 완전하고 비모순적인 인용 집합 기여로 세지 않는다. 이를 숨기지 않기 위해 독립 edge 지지율(완전/부분 포함)은 c1 1, c2 2, c3 1, c7 1 합계 5/9로 별도 기록할 수 있다. 다른 P 정의를 선택할 때 순위가 달라지는지 민감도 시험이 필요하다.

가상 주석자 일치 예시: A가 [E,E,P,C,M,V,X,U], B가 [E,P,P,C,M,V,X,U]로 판정했다고 가정한다. 관측 일치율 7/8=.875; 우연 일치 확률 (2×1+1×2+1+1+1+1+1)/64=9/64=.140625; κ=(.875-.140625)/(1-.140625)=47/55≈.8545. 이는 오직 계산 검산용으로 독립 주석자 결과가 아니다. 실제 합의는 not found.

재현 코드(표준 Python 3, 외부 패키지 불필요, 실제 공개 분포 및 인공 fixture의 산술 검산만 수행):

~~~python
from collections import Counter
from math import isclose

def div(n, d):
    return n / d if d else None

def f1(r, p):
    if r is None or p is None:
        return None
    return 2*r*p/(r+p) if r+p else 0.0

# Published overall class counts, not test predictions.
counts = {"ACC": 1863, "N_ACC": 983, "IRR": 217}
total = sum(counts.values())
assert total == 3063
always_acc_f1 = 2*counts["ACC"]/(counts["ACC"]+total)
print("whole corpus", counts["ACC"]/total,
      always_acc_f1/2, always_acc_f1/3)

# Artificial fixture, not a real held-out dataset.
rows = [
    ("E", 1, 1), ("E", 2, 2), ("P", 1, 0),
    ("C", 1, 0), ("M", 0, 0), ("V", 1, 0),
    ("X", 2, 0), ("U", 1, 0)
]
N = len(rows)
L = sum(x[1] for x in rows)
assert (N,L) == (8,9)
R0 = div(sum(l > 0 for _,l,_ in rows), N)
P0 = div(L,L)
Rgold = div(sum(y=="E" for y,_,_ in rows), N)
Pgold = div(sum(n for _,_,n in rows), L)
print("B0", R0, P0, f1(R0,P0))
print("gold", Rgold, Pgold, f1(Rgold,Pgold))
assert isclose(f1(Rgold,Pgold),2/7)

def kappa(a,b):
    assert len(a)==len(b) and a
    ca,cb=Counter(a),Counter(b)
    n=len(a)
    po=sum(x==y for x,y in zip(a,b))/n
    pe=sum(ca[l]*cb[l] for l in ca.keys()|cb.keys())/n**2
    return po, None if pe==1 else (po-pe)/(1-pe)

a=[x[0] for x in rows]
b=["E","P","P","C","M","V","X","U"]
po,k=kappa(a,b)
assert isclose(k,47/55)
print("synthetic agreement",po,k)

# Demonstrate evaluator-induced ranking inversion under hypothetical
# system-specific TPR/TNR, not a reported empirical comparison.
def observed(r,tpr,tnr):
    return tpr*r+(1-tnr)*(1-r)
assert isclose(observed(.80,.60,.90),.50)
assert isclose(observed(.60,.95,.50),.77)
~~~

### 5.6 실제 held-out과 기각 규則

최소 구성(제안): 질의 가족으로 분리된 실제 사례와 별도 공개 test split, 과거 개정본만 사용한 개발 이후의 미본 그래프 snapshot. 동일 원천 근거의 여러 번역/개정/요약이 split 양쪽에 동시에 들어가지 않도록 root 및 결정 계보로 그룹화한다. 판정 결과의 오차와 개선 차이는 질문 가족 단위로 paired 비교한다. 기존 보고서가 제시한 bootstrap과 호환 가능하며 Bradley Efron (1979, Annals of Statistics), https://doi.org/10.1214/aos/1176344552 를 방법의 근거로 둔다.

$$
\overline{\Delta}=\frac1Q\sum_{q=1}^Q(m_C(q)-m_B(q)).
$$

Q는 비교 가능한 질문 가족 수, m은 사람 금표 또는 고정한 평가기의 같은 정의 지표, 차이의 단위는 비율 또는 pp. 가족 단위로 짝을 유지해 재표집하고 95% 구간을 산출한다. CI가 0을 포함한다고 두 방법이 동등한 것은 아니며, 동등/비열등을 주장하려면 실무 허용 오차 δ를 시험 개봉 전에 정하고 적절한 구간을 비교해야 한다. 제안 성공 계약(초기값은 임의 결정이며 파일럿 후 고정):

| 시험 | 성공을 주장할 수 있는 조건 | 무효화/기각 조건 |
|---|---|---|
| 주석 자체 | 사전 합의한 κ 목표(초기 0.70 제안), 핵심 음성별 충분한 독립 합의 | 경계·원문·시점 해석 불일치로 합의 실패: 평가기 판정 보류, 표본 삭제 금지 |
| 분해 | 고정 금표에서 높은 Cov_D 및 Coh_D; 분해 방식 변경에도 우열 유지 | unsupported 주장을 빼거나 중복해 점수 증가; 순위 반전 |
| 검증기 | C1이 B1/B2 대비 주요 음성 FAR를 감소시키고 사람 R/P 추정 오차를 줄임 | 단순 B2가 동등 이상이거나 C1의 자동 R/P 개선이 사람 금표에 재현되지 않음 |
| 조건·버전 | 최소 대비 양쪽 정답률과 불변률을 함께 만족 | 조건 변경에도 판정이 고정되거나 표현 변경에만 민감 |
| 교차언어 | KO→EN/EN→KO 각각에 사전 정의된 오차 계약 충족 | 영어 평균의 개선을 한국어 층이 상쇄 |
| 공동 근거 | 원천 조건과 결론 연결이 완전하며 모순 누락을 검출 | 최종 결론 근거만 인용하고 중간 필요 조건 누락 |
| 실제 응답 | 사람 R/P 개선과 H·응답률 비열등, 위험 사례 증가 없음 | 기피·답 축약·인용 폭증에 의한 겉보기 개선 |
| 의사결정 | 실제 판정 계약의 모든 핵심 항목이 독립 증거로 검증됨 | 높은 R/P에도 결정의 실제 계약 위반 |
| 비용 | 단순 기준선과 비교한 추가 검토 비용 대비 유효한 안전 개선 | 개선 차이 없음/불명확, 비용만 증가 |

핵심 음성 fixture의 오수락 0건은 초기 회귀 시험 요건으로 제안하지만 확률 0의 입증은 아니다. 독립 동일 위험의 이항 사례 n개에서 실패 0건이면 단측 95% 정확 상한은 1-0.05^(1/n)으로 구할 수 있다(Pr[0 failures]=(1-p)^n를 p에 대해 풂). 예컨대 60개 독립 사례이면 상한 약 4.87%, 300개이면 약 0.99%. 같은 계보의 자료가 상관되어 있으면 n을 단순 사례 수로 사용하는 가정이 깨진다. 표본 가족 단위 설계와 위험 층 분모를 공개한다. 보편적 위험 합격선이나 충분한 표본 수에 대한 K104 직접 검증: not found.

## 6. 확립·관행·논쟁 및 조사 한계

| 구분 | 판정 | 근거 |
|---|---|---|
| 확립(해당 실험) | 원자화 방식이 평가값을 바꿀 수 있다 | https://aclanthology.org/2024.starsem-1.13/ |
| 확립(해당 실험) | 실제 인용 자료의 자동 검증 및 사람 합의에 상당한 어려움이 존재 | https://doi.org/10.1093/bioinformatics/btae420 |
| 확립(해당 실험) | 개정 대비, 열린 코퍼스, 추론 사슬, 패러프레이즈에서 실패 사례가 있다 | https://aclanthology.org/2021.naacl-main.52/ ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2026.tacl-1.66/ ; https://aclanthology.org/2025.findings-acl.1175/ |
| 일반 연구 관행 | gold 근거 oracle, 오류별 F1, 두 사람 독립 주석, 별도 test split | https://doi.org/10.1093/bioinformatics/btae420 ; https://github.com/ScienceNLP-Lab/Citation-Integrity |
| 논쟁/미확립 | 사후 합리화 개입만으로 모델 내부 인과적 의존성 확정 | https://arxiv.org/pdf/2412.18004 (§6의 명시적 제한) |
| 논쟁/미확립 | 영어 벤치마크 성능을 한영 공정/물류 결정 그래프에 수치 그대로 전이 | 직접 근거 not found; 일반화 위험 https://aclanthology.org/2022.findings-emnlp.347/ |
| 논쟁/미확립 | 점수 증가가 실제 의사결정의 경제성/안전을 향상한다 | 직접 실험 not found; 자동 평가 추정 오차 연구 https://arxiv.org/html/2501.14883v2 |
| 설계 제안 | 버전 대조·근거 계보·음성 계약·분해 민감도·보류율 게이트 | 위 반증 연구를 적용한 내부 설계, 실측 전 미채택 |

별도 not found 목록: 실제 도서관의 독립 qrel, 독립 claim–evidence gold, 전체 미인용률, 한영 별 성능, 원자 분해 합의, 최적 임계값, 단위/오차 허용범위, 실제 held-out C1 추론 결과, 사후 합리화의 직접 내부 인과 관측, 동일 K104 적용의 독립 외부 재현 또는 재현 실패, 인용 점수 개선과 시뮬레이션 실제 성과의 상관·인과관계, 모든 공개 원천 전문의 상업 이용 및 재배포 권리 전수 확인. 공개 자료의 전체 다운로드/실행은 하지 않았다. SciCiteVal 원문 PDF의 다운로드가 실패했으며 세부 데이터 권리는 확인되지 않았다. Wallat은 최종 출판 서지와 저자 프리프린트의 실험 수치를 구별했다. Buchmann & Gurevych 역시 2026 TACL 서지와 2025 저자 공개 텍스트의 수치를 구별했다. 일부 원문(예: BMJ 페이지 직접 열기)은 접근 제한이 있었고 검색에서 제공된 원문 내용 및 PubMed 초록을 이용했다. 본 보고서는 선별적 반증 조사이며 체계적 문헌고찰이나 모든 실패 연구의 전수 목록은 아니다.

최종 권고: 기존 보고서의 평가 틀을 폐기하지 말고, 높은 점수가 반례를 놓칠 때 자동 수락을 차단하는 검증 계층을 추가한다. 구현을 바로 채택하는 것보다 독립적으로 구축한 시험에서 단순 기준선도 이길 수 있도록 비교한 뒤 채택 여부를 판단한다.

## 7. 이 관점이 우리 사례에서 바꾸는 것 → 직접 근거 URL

| 바뀌는 것 | 판정/권고 | 출처 URL |
|---|---|---|
| 원자 주장 수를 자동 분모로 확정하지 않음 | 고정 gold 경계와 분해 보존/누락/중복 감사 | https://aclanthology.org/2024.starsem-1.13/ |
| 조건·양화사·주어 변경에 대한 음성 회귀 시험 | HANS식 최소 대비 및 양쪽 정확도 | https://aclanthology.org/P19-1334/ |
| 옛 용어·버전의 의미 수정과 단순 이름 변경을 구별 | 개정에 민감, 표현 변경에는 불변인지 시험 | https://aclanthology.org/2021.naacl-main.52/ |
| 동일 주장에 대한 반대 보고서도 검색 | 범위 불일치와 근거 충돌, 미주석 문서는 독립 판정 | https://aclanthology.org/2022.findings-emnlp.347/ |
| 사람 금표의 일관성을 먼저 시험 | 독립 주석의 경계/관계별 κ와 미조정 레이블 보존 | https://doi.org/10.1093/bioinformatics/btae420 |
| 단순 정형 규칙과 자동 NLI의 경쟁 허용 | 복잡한 모델의 음성 검출과 비용을 별도 비교 | https://doi.org/10.1093/bioinformatics/btae420 |
| 평균 F1 외 TPR/TNR/FAR 및 언어별 차이 공개 | 자동 점수에 의한 순위·개선 과대추정 방지 | https://arxiv.org/html/2501.14883v2 |
| 인용의 의미 지지와 실제 생성 시 사용을 분리 | 후첨부 명시, 개입 시험은 보조 진단으로만 사용 | https://doi.org/10.1145/3731120.3744592 ; https://arxiv.org/pdf/2412.18004 |
| 최종 결론의 근거뿐 아니라 중간 결정 근거 감사 | 답변 오류와 인용 누락을 분리, 전체/정답 조건부 지표 병기 | https://aclanthology.org/2026.tacl-1.66/ |
| 복수 연구 보고서가 같은 원천을 쓰면 독립 근거로 세지 않음 | source_root_id 및 가설→관측→채택 경로 유지 | https://www.bmj.com/content/339/bmj.b2680 |
| 새 공개 음성 자료를 도입 | 실제 인용 오류 데이터 및 버전 대비 데이터, 조건·라이선스 확인 후 | https://github.com/ScienceNLP-Lab/Citation-Integrity ; https://github.com/TalSchuster/VitaminC ; https://github.com/dwadden/scifact-open |
| 자동 점수 개선이 실제 결정 개선이라는 선언 금지 | 별도 사람 평가와 실제 계약 검증; 직접 검증 전 미확립 | https://arxiv.org/html/2501.14883v2 ; https://doi.org/10.1145/3731120.3744592 |
