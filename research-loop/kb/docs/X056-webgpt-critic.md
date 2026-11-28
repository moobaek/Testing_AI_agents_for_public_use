---
id: X056-webgpt-critic
question_id: X056
domain: knowledge-retrieval
source: webgpt-critic
title: 온톨로지 정렬의 논리 충돌과 버전
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #33 — 서로 다른 산업의 용어를 연결할 때 비슷한 뜻을 완전한 동치로 바꾸어 잘못된 추론을 만들지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X056 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 독립 제조 온톨로지 정렬의 반증 보고서 — 논리적으로 정합한 오답, 잘못된 정답지, 버전이 바뀐 관계

조사 기준일: 2026-11-29. 질문 X056의 일반 조사인 research-loop/results/X056/webgpt.md(master)를 GitHub에서 읽었다. 이미 다룬 표준 설명, 도구 나열, OAEI 2025 전체 순위, 클래스 동치의 단순 충돌 예시를 다시 전개하지 않는다. 여기서는 그 보고서의 권고가 **실패할 조건, 실제 반례, 관측된 음성 결과, 평가의 순환성, 구현상 기각 기준**만 보완한다. 일반 웹 검색으로 원 논문과 공식 결과를 확인했으며 Deep Research는 사용하지 않았다.

## 0. 판정 요약

**정합한 정렬이 정확한 정렬이라는 가정도, 의미상 맞는 대응이 언제나 병합 가능하다는 가정도 기각한다.** 특히 Pesquita 등(2013)의 수동 검토에서는 OAEI 생의학 기준 정렬의 repair 과정에서 실제 의미상 옳은 대응이 제거되었고 동치를 포함 관계로 바꾸는 수정도 상당수 잘못되었다. 정확성을 희생해서 정합성을 얻은 결과를 다음 모델의 정답지로 사용하면 평가까지 오염된다. 출처: https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf

| 일반적 기대 | 반대 증거 또는 반례 | 우리 자료집에서의 판정 |
|---|---|---|
| 논리 복구가 틀린 매핑을 제거한다 | 맞는 매핑을 제거하는 복구도 정합성을 회복한다 | repair를 승인이나 원본 변경으로 간주하지 않는다 |
| 높은 OAEI 점수가 제조 분야 전이를 뒷받침한다 | 기준 정렬의 관계 분포 및 도메인 차이가 매우 크다 | 관계별·버전별 별도 정답지가 필요하다 |
| 사람이나 LLM에게 검토시키면 항상 개선된다 | 오라클 오류 및 전파, 검토자 불일치, 특정 후보에서 낮은 민감도 | 검토자도 별도 평가하고 부정·보류를 허용한다 |
| confidence=1이면 확정이다 | SSSOM 개발 문서의 생략 기본값과 실제 판정 확률은 다른 개념이다 | 명시된 확신도·기본값·보정 확률을 분리한다 |
| 클래스 불충족이 없으면 관계도 안전하다 | 잘못된 속성 동치가 속성 외연을 공집합으로 만들고도 명명 클래스는 충족 가능할 수 있다 | 속성 사용 가능성 및 금지된 함의도 검사한다 |
| 완전한 출처 필드를 채우면 근거가 충분하다 | 필드가 있어도 서로 다른 버전·맥락의 문헌이나 같은 원천의 번역을 중복 증거로 연결할 수 있다 | 출처 해석·버전 적합성·독립성까지 검증한다 |

근거(각 행 순서): https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf ; https://oaei.ontologymatching.org/2025/beyondequivalence/index.html ; https://oaei.ontologymatching.org/2025/results/interactive/ ; https://openaccess.city.ac.uk/id/eprint/36838/ ; https://mapping-commons.github.io/sssom/dev/confidence-model/ ; https://www.w3.org/TR/owl2-direct-semantics/ ; https://doi.org/10.1093/database/baac035 . 마지막 두 항목은 해당 표준의 의미에서 도출한 프로젝트 반례/검사 제안이다.

범위와 가정: TBox/RBox/ABox를 분리 관리하며, 논리적으로 활성화한 OWL 공리와 검색을 위한 비논리적 매핑을 구별한다고 가정한다. 실제 제조 온톨로지의 보류 릴리스, 운영 중 매핑 파일, 전문가 정답지, 독립 query–document 및 claim–evidence 판정은 제공되지 않았다. 해당 실측은 not found. 제6절에서는 별도로 구성한 작은 유한 모델의 전수 열거를 실제 실행했다. 전체 OWL DL 추론기나 외부 매처를 실행한 실증이라고 주장하지 않는다. 모든 수치는 원 논문의 실험, 공식 표에서의 계산, 합성 반례, 판정 계약의 제안값으로 구분한다. not found는 이번 조사에서 확인하지 못했다는 뜻이다.

## 1. 논리 repair에 대한 가장 강한 직접 반증

### 1.1 OAEI의 기준 정렬 자체를 복구했더니 무엇이 사라졌는가?

Catia Pesquita, Daniel Faria, Emanuel Santos, Francisco M. Couto (2013), To repair or not to repair: reconciling correctness and coherence in ontology reference alignments, Ontology Matching Workshop (OM 2013). 원문: https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf .

이 연구는 기존 UMLS 기반 FMA–NCI, FMA–SNOMED, SNOMED–NCI 정렬을 일관된 참조 정렬로 만들기 위해 삭제하거나 동치에서 한 방향 포함으로 바꾼 매핑을 생의학 배경이 있는 두 연구자가 검토했다. 다음은 원문 Table 2의 선택 수치를 분모를 드러내어 재계산한 결과다. 애매한 판정은 정확/오류 비율 분모에서 제외한다.

| 온톨로지 쌍 | 삭제가 옳음/판정 완료 | 옳은 매핑을 삭제 | 동치→포함 수정이 옳음/판정 완료 | 잘못된 관계 수정 | 삭제+수정 중 옳은 비율 |
|---|---:|---:|---:|---:|---:|
| FMA–NCI | 60/87 | 27/87 = 31.0% | 8/38 | 30/38 = 78.9% | 54.4% |
| FMA–SNOMED | 19/65 | 46/65 = 70.8% | 2/95 | 93/95 = 97.9% | 13.1% |
| SNOMED–NCI | 42/84 | 42/84 = 50.0% | 4/95 | 91/95 = 95.8% | 25.7% |

출처: https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf (Table 2). 전체 삭제/변경이 아니라 논문에서 검사한 표본이다. 첫 번째 쌍의 삭제 중 미결 6, 변경 중 미결 3; 두 번째 쌍에서 각각 1, 5; 세 번째 쌍에서 각각 16, 5이다. 원문 표의 괄호는 잘못 변경한 것 중 실제로 동치가 맞았던 사례 수를 의미한다. 원문은 여러 쌍의 결과를 집약하여 경고했지만 이 표에서는 각 표본의 분모로 직접 계산했다.

특히 FMA–NCI의 예에서 ALCOMO와 LogMap은 서로 다른 공리를 제거했다. FMA의 Fibrillar Actin/Actin과 NCI의 대응 개념들은 생의학적으로 동치라고 볼 수 있으나 두 온톨로지의 상위 분류와 배타 제약을 함께 적용하면 충돌한다. 즉 문제의 원인이 매핑인지, 양쪽의 모델링 관점인지, 특정 원본 공리인지 논리 설명만으로는 확정할 수 없다. 같은 연구의 Table 4에서는 여러 복구법의 출력 차이를 McNemar exact test로 비교했으며, FMA–NCI의 ALCOMO 대 LogMap-Repair의 양측 p값은 2.80×10^-4였다. 이것은 출력 차이의 증거이지 어느 방법의 실제 의미가 옳은지의 검정이 아니다. 출처: https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf (Figures 1–2, Tables 2–4).

**반대 결론이 성립하는 조건:** 두 연구자가 같은 장비를 정확히 가리킨다는 사실을 인정하더라도, 한 분야가 장비를 물리 자산으로 다른 분야가 기능적 역할로 모델링했다면 전역 클래스 동치는 발행하지 않을 수 있다. 검색 탐색을 위한 정확한 교차 참조의 보존과 논리 병합의 거부가 동시에 옳을 수 있다. 충돌을 피하려고 무조건 한 방향으로 바꿔 저장하는 것은 근거 없는 새로운 주장이다.

### 1.2 최소 삭제 문제는 의미 판정 문제가 아니다

형식 기반 repair를 다음과 같이 적는다. 이는 기존 repair 접근의 구조를 우리 프로젝트의 판정 변수로 다시 표현한 것이다. Faria, Pesquita, Mota, Martins, Couto 등, Ontology Alignment Repair through Modularization and Confidence-Based Heuristics (2015), PLOS ONE 10(12), e0144807, https://doi.org/10.1371/journal.pone.0144807 ; 원문: https://pmc.ncbi.nlm.nih.gov/articles/PMC4692440/ .

$$
D^*=\arg\min_{D\subseteq M}\sum_{m\in D}w_m,\quad
\text{subject to }\operatorname{Coherent}(O_A\cup O_B\cup(M\setminus D)).
$$

M은 후보 매핑 공리 집합, D는 비활성화 후보 집합, w_m은 동일 척도의 비용(예: 제거를 원치 않는 가중치, 무차원으로 정의 가능)이다. w_m=1이면 삭제 수 최소화다. Coherent는 클래스 충족성 검사이며 본 제품에서는 일관성도 별도로 요구한다. 최적해가 여러 개이면 논리적 충족성만으로 올바른 해를 정할 수 없다.

최소 충돌 집합 H_j⊆M은 전체 충돌 공리 중 매핑 부분을 모아 정의한다(원본 공리가 고정되고 기본 병합이 일관되며 정합적이라는 전제). 각 H_j에 대해 D∩H_j≠∅이면 알려진 충돌 집합의 매핑을 적어도 하나 비활성화한다. 이 hitting-set 제약은 정확도에 대한 제약이 아니다. H_1={m1,m2}, H_2={m1,m3}인 합성 반례에서 m1이 옳고 m2,m3가 오답이라면 최소 삭제는 옳은 m1 하나를 제거한다. 반대로 올바른 정리는 m2,m3 두 개를 제거하는 것이다. 이를 구분할 독립 판단이 없으면 confidence 기반 최소화도 보장이 없다. 수식과 반례는 직접 도출이며 기반 연구: https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf ; https://doi.org/10.1371/journal.pone.0144807 .

따라서 다음 지표를 repair 전후로 별도 보고한다(프로젝트 제안).

$$
L_{\rm correct}=\frac{|D\cap G_+|}{|D\cap(G_+\cup G_-)|},
\quad
R_{\rm remove}=\frac{|D\cap G_-|}{|M\cap G_-|}.
$$

G_+는 독립 의미 판정에서 옳은 후보, G_-는 틀린 후보. L_correct는 판정된 삭제 중 맞는 매핑의 비율, R_remove는 처음 존재했던 확인된 오류 가운데 비활성화한 비율이다. 단위는 매핑 수/매핑 수, 분모 0이면 NA. 미판정 삭제는 별도 집계한다. 변경된 술어는 기존 주장 삭제+새 주장 생성으로 기록해 각각 판정한다. 원본 ontology 제약 수정은 별도의 소유자 승인 사항이다. 품질 평가에 repair 알고리즘이 스스로 만든 gold를 쓰지 않는다.

## 2. 동치 오용과 버전 유지에 대한 반증

### 2.1 OWL의 개체 동일성은 근사 링크의 대용품이 아니다

Harry Halpin, Patrick J. Hayes, James P. McCusker, Deborah L. McGuinness, Henry S. Thompson (2010), When owl:sameAs isn't the Same: An Analysis of Identity in Linked Data, ISWC 2010, pp.305–320. 이들은 Linked Data에서 동일성의 강한 의미와 실제 사용 사이의 차이를 논의하고 표본 링크를 조사했다. https://dspace.rpi.edu/items/9b1c4b6d-dacc-4c25-a040-da68c3d9b1c2 .

Joe Raad, Wouter Beek, Frank van Harmelen, Nathalie Pernelle, Fatiha Saïs (2018), Detecting Erroneous Identity Links on the Web Using Network Metrics, ISWC 2018. 연구는 네트워크 구조로 오류 후보를 우선순위화했다. 원문 Table 1의 200개 링크는 error degree 구간별로 40개씩 뽑은 층화 표본이었다. 97개 동일, 6개 연관되나 별개, 6개 무관, 91개 판단 불가로 평가했다. 판단 가능한 109개 중 12개가 틀렸으나, 미결이 91/200 = 45.5%이며 구간별 동일 표본 수로 뽑았으므로 12/109를 전체 웹 동일성 오류율로 일반화할 수 없다. 높은 점수가 오류를 확정하지도 않는다. 저자들은 희소 네트워크에서 실제로 올바른 링크가 높은 오류 점수를 받는 사례도 관찰했다. 출처: https://research.vu.nl/ws/files/75391299/Raad2018_Chapter_DetectingErroneousIdentityLink.pdf ; https://doi.org/10.1007/978-3-030-00671-6_23 .

형식적 파급 위험(프로젝트 합성 반례): 서로 정확하게 연결된 개체 동치 성분 C1, C2의 크기를 각각 a,b개라고 하자. 잘못된 sameAs 하나가 두 성분을 잇고 전이적 동일성의 폐쇄를 취하면 두 성분의 서로 다른 쌍에 최대 a×b개의 추가 무방향 동일성 대응이 생긴다. 예시 a=20,b=30이면 600개다. 이는 오류율 추정이 아닌 조합론적 상한/예시이며 다른 연결이 없다는 가정이다. OWL의 개체 동일성 의미: https://www.w3.org/TR/owl2-direct-semantics/ .

제조 적용: 설비 현물 ID, 시뮬레이션 복제 개체 ID, 공정 템플릿 ID, 측정의 센서 채널 ID, 의사결정 기록 ID를 동일한 것으로 합치지 않는다. '같은 설비 유형', '동일한 태그명', '동일한 시드의 대체 실험', '같은 주장에 대한 번역'은 각각 다른 관계다. 그래프의 높은 연결성 또는 많은 출처를 진짜 동일성의 증거로 간주하지 않는다.

### 2.2 동일한 URI도 버전 안정성의 보증이 아니다

Julio Cesar dos Reis, Cédric Pruski, Marcos Da Silveira, Chantal Reynaud-Delaître (2014), Understanding semantic mapping evolution by observing changes in biomedical ontologies, Journal of Biomedical Informatics 47, 71–82. 2009–2011 공식 SNOMED CT–ICD-9-CM 매핑의 변화를 조사해 개념 변화와 매핑의 적응 필요성을 분석했다. 출처: https://doi.org/10.1016/j.jbi.2013.09.006 ; https://pubmed.ncbi.nlm.nih.gov/24076436/ . 제조 용어의 변동률은 이 연구로 추정할 수 없다: not found.

같은 연구진의 DyKOSMap (2015), Journal of Biomedical Informatics, 공식 매핑을 다음 버전으로 적응시키는 평가에서는 다음 릴리스의 공식 매핑조차 완전한 gold가 아니라고 지적했다. 개념 양끝이 함께 변한 conflict 사례 및 KOS 변화와 무관한 공식 정정 매핑을 해당 평가 정답지에서 제외했다. 즉 버전 적응 알고리즘의 성능은 가장 어려운 충돌 조건까지 전부 검증한 결과로 읽으면 안 된다. 출처: https://doi.org/10.1016/j.jbi.2015.04.001 ; https://www.sciencedirect.com/science/article/pii/S1532046415000684 (§5.3).

이는 다음 두 유형을 구분할 근거다.

- URI, 레이블, 상하위 구조가 바뀐 경우: diff가 매핑 재검토를 촉발할 수 있다.
- URI와 레이블은 그대로인데 정책·분모·단위·실험 범위·정의가 달라진 경우: 단순 ontology diff만으로는 충분하지 않다. 반대로 설명의 문장 수정만 있고 논리 의미가 그대로라면 모든 기존 매핑을 폐기하는 것도 비용이 큰 과잉 반응이다.

후자는 우리 프로젝트의 요구에서 도출한 시험 가설이다. 변경 유형별 민감도와 거짓 경보율, 양쪽이 동시에 바뀐 경우의 독립 제조 실측: not found. 과거 버전의 의미를 유지한 채 현재 검색에 노출하려면 원본 버전, 매핑 작성 당시 버전, 현재 검토 버전과 유효 문맥을 각각 확인한다. 해당 정책의 근거: https://obofoundry.org/principles/fp-019-term-stability.html ; https://doi.org/10.1093/database/baac035 .

### 2.3 동일성 검사에서 빠지기 쉬운 RBox 조건

OWL 2 Direct Semantics(W3C, Motik, Patel-Schneider, Cuenca Grau 편집, 2012): https://www.w3.org/TR/owl2-direct-semantics/ . 객체 속성 p,q의 외연은 해석 I의 개체 영역 Δ^I에 대한 순서쌍의 집합이다. equivalentProperty는 p^I=q^I를, inverseOf는 p^I={(y,x):(x,y)∈q^I}를 요구한다. 도메인·레인지 공리는 제약 위반 경고만이 아니라 개체 유형을 함의하는 공리다. 개체가 두 배타 타입에 속하도록 만들면 모순이 된다. 하지만 관계를 사용하는 개체가 하나도 없다면 오류를 숨긴 모델이 존재할 수도 있다. 데이터 속성에도 원소 값 동일성이라는 강한 조건이 있으므로 단위 환산식을 관계 동치로 바꾸면 안 된다.

| 후보(합성) | 사전 검토에서 드러내야 할 조건 | 정합성만으로 탐지 가능한가 |
|---|---|---|
| 수행한다 / is executed by | 인자 방향, inverse인지 equivalent인지, 필수 참여 관계 | 아닐 수 있음(6절 실행) |
| 시간당 처리량 / 배치당 처리량 | 수치형, 단위, 집계 기간, 분모 | 단위 표현 없으면 아닐 수 있음 |
| 어떤 공정의 레시피 / 사용한 레시피 | 계획과 발생 사건의 서로 다른 시간·기수 | 아닐 수 있음 |
| 장비의 원인 / 장비에서 관측된 증상 | 인과 vs 관측, 방향, 실험으로 검증했는지 | 아닐 수 있음 |
| 동일한 자산 태그(다른 공장) | 명명 기관, 현물 ID, 버전, ABox 개체 동일성 | 명시적 구별이 없다면 아닐 수 있음 |

표는 이 질문을 위한 반례이며 외부 제조 사고 통계가 아니다. 근거: https://www.w3.org/TR/owl2-direct-semantics/ .

## 3. OAEI의 도메인 전이, 관계 유형, 평가 정답지의 한계

### 3.1 정답지 생성 방식이 평가를 좌우한다

Jérôme Euzenat, Maria-Elena Roșoiu, Cássia Trojahn (2013), Ontology matching benchmarks: Generation, stability, and discriminability, Journal of Web Semantics 21, 30–48. 원문: https://exmo.inria.fr/files/publications/euzenat2013a.pdf ; DOI: https://doi.org/10.1016/j.websem.2013.05.002 .

이 연구는 OAEI의 옛 Benchmark를 여러 시드 온톨로지와 생성 방식으로 비교했다. 반복 생성에 대한 결과는 평균 표준편차 1%p 미만으로 안정적이었지만, 기존 서지 도메인에 편향이 있었고 시드 온톨로지 간 전체 방법 순위는 유지되지 않았다. 원문 §4.5–4.7의 핵심은 **반복이 안정적이라는 사실과 도메인 사이의 순위 전이 가능성이 별개**라는 점이다. 연구 결과의 범위는 당시 Benchmark 설계이며 OAEI 2025 모든 트랙이 편향됐다는 입증은 아니다. 현대 LLM 매처의 전체 재현 실패율: not found.

외부 gold를 우리 검토자에게 먼저 보여준 뒤 정답을 묻거나, 시험용 온톨로지와 정의를 보고 임계값을 수정하거나, 동일 원천의 번역을 train/test 양쪽에 놓으면 평가의 독립성이 약해질 수 있다. 위 연구와 Pesquita 연구에 근거한 시험 설계상의 반증 가설이다. 공개 데이터만으로 재현 가능한 회귀와 숨겨진 제조 쌍에서의 전이 성능을 분리한다.

### 3.2 2025 산업 분류: 평균 F1 이전에 관계 분포를 볼 것

공식 Beyond Equivalence 트랙은 동치, 상위, 하위, 부분 중첩, 배타의 구분을 명시한다. 일반 보고서에는 정확도 순위가 이미 있으므로 여기서는 공식 데이터 소개 표의 정답 구성 자체를 살핀다. 아래의 합계는 공식 표에 숫자가 명시된 네 종류의 합계이며 배타 표본의 개별 수는 해당 표에서 not found. 출처: https://oaei.ontologymatching.org/2025/beyondequivalence/index.html .

| 데이터셋 | 동치 | 상위 | 하위 | 중첩 | 동치 비율(네 유형 합계 기준) |
|---|---:|---:|---:|---:|---:|
| GPC–UNSPSC | 255 | 1377 | 250 | 17738 | 1.30% |
| GPC–UNSPSC+ | 381 | 3306 | 1293 | 23600 | 1.33% |
| ETIM–eClass | 2371 | 380 | 636 | 291 | 64.46% |
| eClass–UNSPSC | 329 | 1533 | 351 | 55573 | 0.57% |
| eClass–GPC | 251 | 431 | 1199 | 11014 | 1.95% |

직접 계산식: f_eq=N_eq/(N_eq+N_sup+N_sub+N_overlap), 단위는 대응 건수/대응 건수. N은 해당 표의 개별 관계 정답 수다. 5개 데이터셋 행을 단순 합산하면 동치는 3,587/122,559≈2.93%, 중첩은 108,216/122,559≈88.30%이다. 변형 데이터셋이 서로 겹치므로 122,559개가 모두 독립 사례라는 의미가 아니다. 출처: https://oaei.ontologymatching.org/2025/beyondequivalence/index.html (원표 계산).

관계 혼동이 전혀 없고 모든 동치를 찾는다는 가정에서도, 동치만 출력하는 방법의 관계 정확 일치 micro recall은 이 표의 네 유형 전체에 대해 해당 동치 비율보다 높아질 수 없다(다른 유형을 전혀 맞히지 못한다는 정의). 반대로 ETIM–eClass처럼 동치 비중이 큰 표에서는 그 접근이 유리할 수 있다. 관계별 coverage가 낮은 방법을 보편적으로 나쁘다고 판정할 수도 없다. 단, 필요한 관계를 안 내는 방법은 해당 과업을 완수한 것이 아니다.

2025 결과의 반대 증거: 산업 5개 쌍 macro 기준 정확 일치 최고 F1 9.13%, 부분 점수 최고 F1* 12.66%(MDMapper); 같은 방법의 STROMA/TaSeR 정확 일치 23.67%, F1* 20.93%이다. Matcha는 산업에서 F1 0.14%, STROMA/TaSeR에서 12.06%였다. ETIM–eClass MDMapper의 P=96.77%, R=28.55%, F1=44.09%와 eClass–UNSPSC의 P=11.56%, R=0.11%, F1=0.21% 사이의 차이는 같은 시스템의 전이 한계를 보여준다. 모두 주최 측 공식 웹 수치(%)다. 공식 결과: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html . 전체 데이터셋의 관계별 독립 P/R/F1 행렬 및 배타/속성 inverseOf의 별도 점수는 not found. raw alignment가 공개되어 있으나 이번 조사는 이를 전부 내려받아 재채점하지 않았다.

isAmong은 분류 개념의 후손 집합이 겹치는 정도를 계산하는 부분점수다. 그 점수로 검증된 전역 OWL 동치를 의미하지 않는다. 특히 서로 다른 제조 공정 상태, 연속 물리량의 변환, 공정 조건부 인과 관계는 제품 분류의 후손 집합 모델에 곧바로 환원되지 않는다. 출처: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html . 데이터셋 자체는 공개 Zenodo 링크를 제공하나 eClass에서 유래한 데이터의 사용에는 별도 라이선스 조건이 있다: https://oaei.ontologymatching.org/2025/beyondequivalence/index.html .

### 3.3 관계 분류기의 실제 혼동행렬: 동치 과잉과 희귀 관계

Sven Hertling, Heiko Paulheim (2023), Transformer based Semantic Relation Typing for Knowledge Graph Integration, ESWC 2023, TaSeR 원 논문: https://2023.eswc-conferences.org/wp-content/uploads/2023/05/paper_Hertling_2023_Transformer.pdf . 모델 공개: https://huggingface.co/dwsunimannheim/TaSeR .

2025의 STROMA/TaSeR 계열을 이해하는 데 도움이 되는 별도의 2023 연구다. Table 4의 DistilBERT 혼동행렬에서 WDS 훈련과 WDS+Wikidata 훈련을 비교한다. 표의 원소 수를 직접 합산해 관계별 재현율을 계산했다. 주의: 후보가 주어진 관계 유형 분류의 결과로, 전체 후보 생성까지 포함한 OAEI 2025 점수가 아니다.

| 실제 관계 | 사례 수(행 합) | WDS 정답/행 | WDS+Wikidata 정답/행 |
|---|---:|---:|---:|
| 동치 | 725 | 654/725 = 90.2% | 298/725 = 41.1% |
| subclass | 620 | 428/620 = 69.0% | 475/620 = 76.6% |
| superclass | 597 | 358/597 = 60.0% | 386/597 = 64.7% |
| part of | 3 | 0/3 | 0/3 |
| has part | 25 | 0/25 | 13/25 = 52.0% |
| cohyponym | 16 | 1/16 | 0/16 |

출처: https://2023.eswc-conferences.org/wp-content/uploads/2023/05/paper_Hertling_2023_Transformer.pdf (Table 4). WDS에서는 실제 subclass 173건, superclass 202건을 동치로 예측했다. 동치 예측 열의 1,060건 중 654건이 정답(P≈61.7%), 동치 R≈90.2%. WDS+Wikidata에서는 동치 P=298/350≈85.1%, R≈41.1%다. 데이터 추가가 모든 관계의 성능을 동시에 개선하지 않았다는 직접 증거다. 희귀 관계의 표본 수가 너무 작아 안정적인 순위를 주장할 수 없다.

관계별 혼동행렬 C_{r,s}=#(정답 r, 예측 s)를 정의하면 P_r=C_{r,r}/Σ_t C_{t,r}, R_r=C_{r,r}/Σ_s C_{r,s}, F1_r=2P_rR_r/(P_r+R_r)이다. no-match/abstain 및 정답 미결은 별도 열로 분리한다. 임의 후보가 하나도 없으면 해당 관계 재현율에서 놓친 gold를 포함해야 한다. 이 수식은 표의 직접 계산 및 프로젝트의 확장이다. 동치 오염률은 실제 비동치가 동치로 승인된 건수/판정 완료된 동치 승인 건수로 따로 보고한다. 우리 제조 사례의 partOf, hasPart, 실제 원인, 역속성 및 조건부 논리의 실측값: not found.

### 3.4 실제 의료 데이터 응용에서도 도메인과 gold가 바뀌면 결과가 달라진다

Philip van Damme, Jesualdo Tomás Fernández-Breis, Nirupama Benis, Jose Antonio Miñarro-Gimenez, Nicolette F. de Keizer, Ronald Cornet (2022), Performance assessment of ontology matching systems for FAIR data, Journal of Biomedical Semantics 13:19. https://doi.org/10.1186/s13326-022-00273-5 ; https://link.springer.com/article/10.1186/s13326-022-00273-5 .

희귀 질환 실제 사용 사례에서 AML 2.0, FCA-Map, LogMap 2.0을 NCIt, SNOMED CT, ORDO에 적용했다. 상위 계층 기반 필터는 전체 온톨로지 평가에서 P/F1을 대체로 0.01–0.05 높였으나 reference를 이용해 만든 상위 매핑의 의존성과 불완전한 reference 문제가 남는다. 합의 투표에서 모든 시스템이 선택한 대응만 유지하면 일반적으로 precision은 높아지고 recall은 떨어졌다. 합의 정렬에 상위 계층 필터를 추가했을 때 F1 향상은 0.01 이하였다. 이는 모든 추가 필터가 큰 개선을 준다는 가정에 대한 작거나 사실상 미미한 효과의 사례다. 모듈화가 구조 기반 매처 성능을 개선하는지 악화하는지는 이 연구에서 시험하지 않았다. 출처: https://link.springer.com/article/10.1186/s13326-022-00273-5 (Tables 8–12, Discussion).

의학에서도 특정 검색 응용에서는 과정과 그 결과를 연결하는 것이 유용할 수 있으나 전역 동치는 다른 문제라는 저자들의 논의가 있다. 제조에서 IOF/BFO 등 상위 체계로 타입을 점검하는 것은 후보 검토에 유익할 수 있지만, 여러 모델이 공유하는 상위 정렬이 독립 의미 정답이라는 가정은 검증해야 한다. 실제 IOF 기반 정렬의 필터 제거 효과와 우리 한영 제조판의 순위 전이: not found.

### 3.5 표준 데이터와 실제 도구의 검증 범위

2025 공식 결과 인덱스는 preliminary 결과를 트랙별로 공개하고 대부분 MELT를 사용하며 일부는 SEALS/HOBBIT을 사용한다. https://oaei.ontologymatching.org/2025/results/ . 공통 순위가 모든 종류의 정렬 능력을 의미하지 않는 이유를 기준으로 필요한 트랙만 선정한다.

| 공개 트랙 및 확인 위치 | 실패 조건 / 제품에 곧장 이전할 수 없는 부분 |
|---|---|
| Anatomy https://oaei.ontologymatching.org/2025/results/anatomy/ | 클래스 동치 위주; 부분 정렬·RBox·한국어 버전 변화는 별도 |
| Conference https://oaei.ontologymatching.org/2025/results/conference/ | 기준 정렬 불확실성과 confidence 처리; 정합성/보수성 구분 |
| Beyond Equivalence https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html | 관계 빈도 편향, 제품 분류와 공정 의미 차이 |
| Bio-ML https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html | 의료 도메인, global vs local ranking; 관계별 보류 버전 성적 없음 |
| MultiFarm https://oaei.ontologymatching.org/2025/results/multifarm/ | 같은 체계의 번역과 별개 체계의 한영 개념 정렬은 다름 |
| Interactive https://oaei.ontologymatching.org/2025/results/interactive/ | 이상적 검토자와 실제 오류 검토자는 다름 |
| Knowledge Graph https://oaei.ontologymatching.org/2025/results/knowledgegraph/ | 속성/개체별 점수와 관계 술어별 정확도는 다름 |
| Complex https://oaei.ontologymatching.org/2025/results/complex/ | 부분 표현 유사도는 전체 제약의 동치 증명이 아님 |
| Pharmacogenomics https://oaei.ontologymatching.org/2025/results/pharmacogenomics/ | n항 관계와 단순 매핑은 다름 |

이 표는 트랙별로 실증해야 할 위험의 지도이지 새로 수행한 전체 성능표가 아니다. 일부 트랙 결과 페이지(Anatomy 포함)는 이번 열람 시 직접 접근이 실패했으며 기존 보고서와 결과 인덱스에서 경로를 확인했다. 해당 페이지의 수치를 새로 전재하지 않는다. 공개 결과를 동일 환경에서 독립적으로 완전 재실행하여 논문 순위를 반증한 2025 제조·다국어 연구: not found. 이전 연도 연구에서 발견된 평가 취약성을 현재 방법에도 가설로 적용하되 현재 시스템의 오류율로 둔갑시키지 않는다.

## 4. confidence, 오라클, provenance: 사람 검토도 예외가 아니다

### 4.1 사람이 판단한다는 말의 숨은 가정

OAEI 2025 Interactive 공식 결과는 이상적인 오라클과 오류가 있는 모의 오라클의 영향을 구분한다. Anatomy에서는 오류 0일 때 ALIN의 F-measure가 0.913→0.932, LogMap은 0.880→0.912였다. 그러나 Conference에서는 오라클 오류율이 0.2일 때 두 시스템의 precision이 비대화형 성적보다 내려갔고 ALIN의 recall은 더 낮은 오류율에서도 하락했다. 연구진은 오라클 오류의 효과가 ALIN에서는 선형, LogMap에서는 초선형(supralinear) 양상을 보였다고 기술한다. 이는 사람이 개입하면 항상 더 정확해진다는 주장의 반례다. 이 조건의 오류율은 실측 사람 오류율이 아니라 대회가 조작한 입력이다. 출처: https://oaei.ontologymatching.org/2025/results/interactive/ (Anatomy/Conference discussion).

2026년 별도 연구: Sviatoslav Lushnei, Dmytro Shumskyi, Severyn Shykula, Ernesto Jiménez-Ruiz, Artur d'Avila Garcez (2026), Large Language Models as Oracles for Ontology Alignment, EACL 2026, https://openaccess.city.ac.uk/id/eprint/36838/ ; 저자 원고 https://openaccess.city.ac.uk/id/eprint/36838/1/EACL_2026_LLMs_Oracles_Ontology_Alignment.pdf . 2025 대회에 제출했던 시스템을 포함하는 후속 분석이며 2025 공식 결과와 동일한 측정이 아니다.

Table 3은 LogMap이 불확실하다고 판단한 일부 매핑에 Gemini 2.5 Flash 기반 오라클을 적용한 결과다. 민감도 Se=TP/(TP+FN), 특이도 Sp=TN/(TN+FP), Youden index J=Se+Sp−1. TP 등은 **오라클에 전달된 후보 집합** 안의 이진 판정 개수이며 전역 정렬의 TP와 다르다. Se/Sp는 [0,1], J는 [-1,1], 단위 없음.

| 과업(선택) | 양성/음성 후보 | 기존 LogMap Se/Sp | LLM Se/Sp | LLM J |
|---|---:|---:|---:|---:|
| NCIT–DOID | 364/492 | 1.000/0.000 | 0.849/0.697 | 0.546 |
| FMA–NCI | 410/475 | 0.705/0.726 | 0.761/0.684 | 0.445 |
| FMA–SNOMED | 831/621 | 0.941/0.225 | 0.480/0.853 | 0.333 |
| 논문 9개 과업 평균 | 원문 집계 | 0.852/0.242 | 0.822/0.728 | 0.550 |

출처: https://openaccess.city.ac.uk/id/eprint/36838/1/EACL_2026_LLMs_Oracles_Ontology_Alignment.pdf (Table 3). 평균적으로 음성 판별이 개선되었지만 양성 판별 민감도는 낮아졌고 FMA–SNOMED에서 큰 하락이 나타났다. 오라클의 좋은 평균이 옳은 매핑 보존을 보장하지 않는다. 논문의 실제 인간 전문가와 직접 비교한 사용자 실험은 미실시다. 데이터 누출 실험에서는 NCIT–DOID URI 쌍만 제시한 판정의 J≈0.01로 강한 정답 누출 증거를 찾지 못했다. 이는 제한된 음성/미검출 결과이며 LLM이 학습 중 기준 정렬을 보지 않았다는 증명이 아니다(원문 §§5,7). 한국어 제조 관계 및 새 버전의 human/LLM 독립 비교는 not found.

따라서 검토자에게 모델 confidence를 보여주는 사전 승인 화면과, 평가자가 모델 점수를 보지 않고 원본을 읽는 독립 gold 작성 화면을 분리한다. 먼저 고유 후보를 뽑고 작성자와 검토자를 분리한다. 불일치는 독립 심사 및 미결 상태를 남긴다. 여러 사람이 같은 제안의 복사본을 읽고 동의한 것은 독립 판정 수로 중복 집계하지 않는다.

### 4.2 confidence의 기본값, 반대 매핑과 calibration 실패

Matentzoglu, Balhoff, Bello 등(2022), A Simple Standard for Sharing Ontological Mappings (SSSOM), Database 2022:baac035, https://doi.org/10.1093/database/baac035 . SSSOM 1.0 명세: https://mapping-commons.github.io/sssom/1.0/Mapping/ . 개발 문서의 confidence model은 명시되지 않은 경우 추정 알고리즘이 1.0을 기본값으로 취급하도록 설명한다(긍정 및 부정 매핑). 이는 규약상의 기본값이며 경험적 100% 신뢰성과 무관하다. reviewer_agreement와 mapping confidence의 의미도 구별되어 있다. 출처: https://mapping-commons.github.io/sssom/dev/confidence-model/ . 개발 문서와 고정 1.0 버전을 구별해 읽는다.

다음은 설계용 단순 반례다. 열 개의 후보가 confidence 미기재이고 변환 과정에서 1.0으로 채워졌는데 실제 독립 판정이 절반만 옳다면, 그 10건의 정답률은 0.5이고 단일 bin ECE=|1−0.5|=0.5이다. 원래 값의 미기재 상태를 보존하지 않으면 추정값과 진짜 입력값의 구별이 사라진다. 또한 confidence=0.99인 부정 매핑은 긍정 동치의 신뢰도 0.99와 반대 의미다. NOT equivalent가 disjoint를 뜻하지도 않는다. 두 개념이 일부 겹치면 동치가 거짓이어도 배타는 거짓이다(집합 의미론). 출처: https://mapping-commons.github.io/sssom/dev/confidence-model/ ; https://www.w3.org/TR/owl2-direct-semantics/ .

Calibration의 전이 실패: Yaniv Ovadia, Emily Fertig, Jie Ren, Zachary Nado, D. Sculley, Sebastian Nowozin, Joshua Dillon, Balaji Lakshminarayanan, Jasper Snoek (2019), Can you trust your model's uncertainty? Evaluating predictive uncertainty under dataset shift, NeurIPS 32. 일반 분류 문제의 분포 변화에서 통상적인 사후 보정이 충분하지 않은 결과를 보고했다. https://proceedings.neurips.cc/paper_files/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html . 온톨로지 정렬 자체의 calibration 전이율을 측정한 논문이 아니므로 간접 근거로 사용한다.

우리 경우에는 다음 차이를 반드시 구분한다.

$$
p_i=P(Y_i=1\mid s_i,r_i,d_i,v_i,c_i),\qquad
BS_g=\frac1{n_g}\sum_{i\in g}(p_i-y_i)^2,
$$

여기서 s는 원시 점수, r은 술어, d는 도메인, v는 버전 조합, c는 적용 문맥, y_i∈{0,1}은 독립 평가에서 전체 관계 주장이 맞는지를 나타낸다. g는 사전 고정된 그룹이며 n_g는 판정 완료 건수, BS_g는 무차원 [0,1]. confidence가 비어 있어 통계적으로 p가 없는 건수, 판단 미결 건수, negative 관계의 오탐을 각각 공개한다.

$$
ECE_g=\sum_b\frac{n_{gb}}{n_g}|\bar p_{gb}-\bar y_{gb}|,
\quad
\operatorname{Coverage}_g(\tau)=\frac{\#(p_i\ge\tau)}{n_g},
\quad
\operatorname{Risk}_g(\tau)=\frac{\sum_{i:p_i\ge\tau}(1-y_i)}{\#(p_i\ge\tau)}.
$$

b는 확률 구간, n_{gb}는 그 표본 수. 분모 0이면 NA; coverage/risk는 보정 점수와 판정이 있는 그룹 내부 값이므로 원후보 전체 대비 점수 결측률도 함께 보고한다. ECE 구간과 임계값은 test 공개 전에 동결한다. 전체 ECE가 작은 경우에도 희귀한 속성 관계 또는 구버전 그룹의 위험은 클 수 있다. 예를 들어 서로 다른 그룹에 같은 p=0.5를 주고 두 그룹이 각각 전부 정답과 전부 오답이면 균등 합산 ECE=0, 각 그룹 ECE=0.5다. 직접 도출한 반례다. ECE/사후 보정의 배경: Chuan Guo, Geoff Pleiss, Yu Sun, Kilian Weinberger (2017), ICML, https://proceedings.mlr.press/v70/guo17a.html ; 분포 이동의 반증: https://proceedings.neurips.cc/paper_files/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html .

오류를 한 건도 관측하지 않았다는 결과에도 유한 표본 문제가 있다. 독립 동일 분포 Bernoulli 위험 q라는 가정에서 n번 모두 무오류일 확률은 (1−q)^n이다. 단측 95% 상한은 q_U=1−0.05^(1/n); 예컨대 n=100이면 약 2.95%이다. 이는 이항식에서 직접 도출한 수학 예시이며 실측이 아니다. 같은 오류 원천이나 온톨로지 쌍 내 연관된 사례를 n개의 독립 관측으로 간주하면 이 보장은 적용되지 않는다. 실제 위험 허용값/필요 표본수는 not found. 운영의 무오류 hard gate는 미관측 위험이 0임을 주장하지 않는다.

### 4.3 provenance가 있어도 은폐가 가능한 SSSOM 한계

SSSOM 논문은 2022년 당시 데이터 모델의 단순성과 표현력 사이의 한계를 직접 논의했다. 단순 행으로 담기 어려운 조건부 매핑, 복합 표현, 여러 판단 규칙의 조합, 서로 영향을 주는 메타데이터가 문제다. 출처: https://doi.org/10.1093/database/baac035 (Discussion and limitations). 따라서 SSSOM이 전달하는 메타데이터가 곧 독립적인 증명 객체인 것은 아니다.

병합 사전 검토 화면에는 다음을 한꺼번에 표시하도록 제안한다. 모든 필드가 표준 필수라는 뜻이 아니다. 본 제품의 stricter profile이다.

| 표시 대상 | 구체적인 거짓 합격 사례 | 판정 |
|---|---|---|
| 양끝 IRI 및 클래스/개체/객체·데이터 속성 타입 | 같은 CURIE가 서로 다른 prefix map에 의해 다른 IRI로 해석 | 원본 절대 IRI 및 prefix map 해시가 없으면 격리 |
| 양끝 release/version, 원본 정의/상위 구조 | 현재 버전으로 덮어 써 과거에 어떤 의미였는지 확인 불가 | 과거 스냅샷 복원과 독립 승인 |
| predicate 및 방향, polarity | Not을 잃거나 broad를 exact로 승격 | 필드 및 원본의 의미 차이를 diff로 검증 |
| 조건 및 적용 시각, 단위·분모 | 'idle 상태에서만'이 comment에 남고 활성 동치는 모든 상태에 적용 | 조건 누락 시 fail closed; 원래 주장 원장 보존 |
| confidence, 보정기·검토자, 점수 유래 | default 1.0, raw similarity, 인간의 합의율을 같은 값으로 합침 | 점수 타입·출처별 분리 |
| evidence locator, claim revision, 판단 이유 | URL은 존재하나 반박 문헌을 지지 근거로 잘못 표시 | 독립 claim–evidence 판정 |
| mapping assertion/revision ID, 활성 bridge axiom ID | repair가 제거된 후보를 파일에서 지우고 출처도 소실 | 비활성 상태와 이유를 원장에 유지 |

근거: https://mapping-commons.github.io/sssom/1.0/Mapping/ ; https://doi.org/10.1093/database/baac035 ; https://mapping-commons.github.io/sssom/dev/confidence-model/ ; https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/prov-o/ . 표의 오류는 설계용 합성 예시로 외부 SSSOM 구현 전체의 실제 결함이 아니다.

특히 provenance 완전성은 필드 채움 비율이 아니라 추적 가능한 레코드의 비율로 측정한다. E(m)은 원본 온톨로지 두 버전+매핑 술어/방향/부정+근거 버전/위치+작성·검토와 수정 이력을 재조회 가능한 상태인지를 뜻한다. Trace(m)은 활성 공리부터 원본 주장 ID로 되돌아갈 수 있고 그 주장이 같은 scope인지 확인한 경우 1이다.

$$
P_{\rm trace}=\frac{\sum_{m\in M_{\rm accepted}}E(m)Trace(m)}{|M_{\rm accepted}|},
\quad
P_{\rm ledger}=\frac{\#\text{입력 주장 중 원장에 수정·격리 상태까지 남은 주장}}{\#\text{입력 주장}}.
$$

단위는 주장 수/주장 수, 분모 0은 NA. 빈 승인 집합은 자동 합격 아님. 입력의 동일 의미 중복과 서로 다른 출처는 assertion ID 기준으로 보존하고, 기각된 주장도 검색에서 무조건 사라지지 않게 한다. 두 지표는 프로젝트 판정 계약이다.

## 5. 독립 qrels 및 claim–evidence: 검색 성공이 추론 성공을 숨기는 경우

Chris Buckley, Ellen M. Voorhees (2004), Retrieval Evaluation with Incomplete Information, SIGIR 2004, pp.25–32, https://doi.org/10.1145/1008992.1009000 ; NIST 출처 https://www.nist.gov/publications/retrieval-evaluation-incomplete-information . 불완전한 관련성 판정에 기존 검색 지표가 견고하지 않음을 실험적으로 보고했다. 따라서 제안 모델의 새 검색 결과가 기존 pool 바깥에 있을 경우 미판정을 곧바로 거짓으로 세면 개선을 벌점화할 수 있다. 이는 매핑의 incomplete gold 문제와 구조가 비슷하다. 실제 독립 제조 정답지 규모와 미판정률은 not found.

두 모델 A,B의 검색 결과를 독립 평가자가 판정 완료하기 전, k개 반환 결과 중 관련 문서 a, 판정된 비관련 b, 미판정 u이고 a+b+u=k라면, 실제 Precision@k의 관측자료만으로 가능한 단순 범위는

$$
\frac{a}{k}\le P@k\le\frac{a+u}{k}.
$$

단위는 문서 수/문서 수. gold의 전체 관련 문서 수를 모르면 진짜 recall은 계산할 수 없다. 이 수식은 미판정 각각이 관련/비관련일 수 있다는 전제에서 직접 도출했다. 예를 들어 a=3,b=2,u=5,k=10이면 precision 범위는 0.30–0.80이다. 미판정을 배제하고 3/5=0.60을 쓰면 판정 완료 표본의 정밀도이지 전체 precision은 아니다.

별도로, 대칭/포함 관계를 entailment로 평가하는 semantic precision/recall 접근에서는 논리적으로 틀린 gold의 closure도 문제다. 일관성 없는 OWL 온톨로지는 모델이 없기 때문에 표준 모델론적 entailment에서는 어떤 공리도 공허하게 따라온다. 따라서 아래 지표는 **두 closure 모두 일관성 있고 비교할 어휘 범위가 고정**된 경우에만 해석한다.

$$
P_{\rm sem}=\frac{|\{m\in M:O\cup G\models m\}|}{|M|},
\qquad
R_{\rm sem}=\frac{|\{g\in G:O\cup M\models g\}|}{|G|}.
$$

O=원본 합집합, M=예측 매핑, G=독립 정답 매핑이다. 매핑 건수 비율, 분모 0은 NA. 불충족 명명 클래스를 통해 공허한 subclass 함의가 생기는 경우도 제외하거나 실패로 보고한다. 정확한 술어 평가와 별도로 산출한다. 관련 연구: Matching disease and phenotype ontologies in the ontology alignment evaluation initiative, Journal of Biomedical Semantics (2017), https://pmc.ncbi.nlm.nih.gov/articles/PMC5712086/ (semantic P/R equations 2–3); 형식 근거 https://www.w3.org/TR/owl2-direct-semantics/ .

아래는 TAKT 자료집과 그래프에 적용하는 합성 반례다. 문서 관련성 평가와 주장 지지 여부를 독립 라벨링한다. 실제 프로젝트 성적이 아니다.

| 질의 | 모델이 찾아온 관련 자료 | 검색 판정과 주장 판정의 분리 |
|---|---|---|
| 현행 지각 비용에 미완료 작업이 포함되는가 | 이전 비용 장부의 지각 정의 | 역사 자료로 관련되나 현행 주장 지지는 outdated/insufficient |
| 조건을 만족하면 정지 비용이 줄어드는가 | 다른 가동 모드의 효과가 양수인 보고서 | 주제 관련, 조건 외 효과는 out of scope |
| 잔류 수분 목표를 만족했는가 | 기준 건량/습량이 다른 표 | 수치가 비슷해도 분모 불일치로 지지하지 않음 |
| 제안한 레버가 원인을 제거했는가 | 원인 후보의 상관관계 및 검색 결과 | 관측 상관이 실제 개입 결과의 증거가 아님 |
| 아직 미결인 가설에 대한 반대 증거는? | 동일 제목의 세 번역/요약 보고서 | 번역·파생본은 독립 실험 세 건이 아님; 원본 반박과 미결 보존 |

평가용 데이터는 mapping gold, query–document qrels, claim–evidence 판정을 각각 작성하며 모델을 운영하는 사람과 독립 평가자를 분리한다. 근거 label은 지지/반박/불충분/조건 외/구버전/미결로 분리하는 프로젝트 계약이다. 근거 위치는 원문 문장 또는 표/행·열·측정 데이터·버전까지 고정한다. 이 접근의 간접 근거: David Wadden 등(2020), Fact or Fiction: Verifying Scientific Claims, EMNLP, https://aclanthology.org/2020.emnlp-main.609/ ; David Wadden 등(2022), SciFact-Open, Findings of EMNLP, https://aclanthology.org/2022.findings-emnlp.347/ .

오류 숨김을 방지할 추가 지표(프로젝트 제안):

$$
P_{\rm evidence|found}=\frac{\#\text{검색 성공 사례 중 정확한 주장·근거 판정}}{\#\text{검색 성공 사례}},
\qquad
R_{\rm refute}=\frac{\#\text{정확히 회수·판정한 반박 근거 쌍}}{\#\text{독립 gold 반박 근거 쌍}}.
$$

분모는 각각 검색 성공 질의 건수(질의별 정확 여부를 사전 정의), 주장–근거 쌍 건수다. 미결/구버전/문맥 외를 지지로 잘못 분류한 건수, 검색 성공과 근거 성공이 불일치한 건수를 별도 표시한다. 전체 nDCG/Recall가 올라가더라도 R_refute나 근거 precision이 떨어진다면 승격을 거부할 수 있어야 한다. 검색 목적으로 승인한 근사 연결이 논리적으로 강한 주장을 만들어내지 않도록 실행 경로를 구별한다.

## 6. 실제로 실행한 합성 보류 버전 반증: 속성 동치, 클래스 충족성, 공집합 함정

### 6.1 시험 명세

실제 보류한 제조 온톨로지와 전문가 판정은 not found(자료 미제공). 일반 조사에서 명명 클래스 중심의 충돌 예시는 이미 실행했으므로, 이번에는 객체 속성의 방향 변화 및 존재 제약을 이용한 별개의 합성 시험을 구성하여 Python으로 실행했다. 이는 새로 작성한 명세와 유한 모델 계산이며 외부 관측 결과가 아니다.

A-v1/A-v2에서는 공통 타입 Asset(A), Event(E), RunningAsset(R), 객체 속성 p를 사용한다. 설명을 단순화하기 위해 양쪽이 이미 검증한 Asset/Event 타입 앵커만 공유한다고 가정한다. B-v1에는 p와 같은 방향의 q를, 보류 B-v2에는 동일한 q IRI를 역방향으로 재사용한 고의 결함을 넣었다. A와 B의 원본 공리는 고정한다.

- A: Asset∩Event=∅, RunningAsset⊆Asset, p⊆Asset×Event. 선택적인 강한 조건 RunningAsset⊆∃p.Event.
- B-v1: q⊆Asset×Event.
- B-v2: q⊆Event×Asset.
- 구버전 승인 m_old: p≡q.
- 신버전에서 올바른 후보(이 시험의 의미 gold로 직접 설정): p≡q^-1.
- 비교 방법: 무매핑, 구버전 동치 승격, 역속성으로 검토 후 수정, 필수 존재 제약을 빠뜨린 논리 검사.

OWL 집합 의미 근거: https://www.w3.org/TR/owl2-direct-semantics/ .

형식적 증명: B-v2에서 p=q라고 하면 p⊆(A×E)∩(E×A)=∅. 따라서 p와 q는 공집합이어야 한다. R⊆∃p.E를 포함하면 R도 공집합이므로 RunningAsset이 불충족이다. 존재 제약을 제외한 모델에서는 p=q=∅가 가능하며 R은 공집합일 필요가 없다. 클래스 정합성만으로는 이 잘못된 매핑을 놓친다. 올바른 역속성 매핑 p=q^-1은 이 충돌을 일으키지 않으며 A와 E에 각각 하나의 개체를 둔 모델에서 R과 p의 비공집합 증인을 구성할 수 있다. 이는 임의 영역에서도 성립하는 위의 형식적 함의와 두 개체 모델의 충족 증인으로 입증한다.

### 6.2 재현 코드(실행한 Python 열거의 논리와 동일)

~~~python
from itertools import product
D = range(2)
masks = range(4)
edges = list(product(D, repeat=2))

def members(x):
    return {i for i in D if x >> i & 1}
def pairs(x):
    return {e for i, e in enumerate(edges) if x >> i & 1}

def check(version, mapping, require):
    models = 0
    possible = set()
    nonempty = {"p": False, "q": False}
    for A, E, R in map(lambda x: tuple(map(members, x)),
                       product(masks, repeat=3)):
        if A & E or not R <= A:
            continue
        for p, q in map(lambda x: tuple(map(pairs, x)),
                        product(range(16), repeat=2)):
            if any(x not in A or y not in E for x, y in p):
                continue
            src, tgt = (A, E) if version == 1 else (E, A)
            if any(x not in src or y not in tgt for x, y in q):
                continue
            if require and not all(any(x == r and y in E
                                       for x, y in p) for r in R):
                continue
            if mapping == "eq" and p != q:
                continue
            if mapping == "inv" and p != {(y, x) for x, y in q}:
                continue
            models += 1
            possible.update(n for n, v in
                            [("Asset", A), ("Event", E),
                             ("RunningAsset", R)] if v)
            nonempty["p"] |= bool(p)
            nonempty["q"] |= bool(q)
    return (models, sorted({"Asset", "Event", "RunningAsset"} - possible),
            nonempty)

for v, m, r in [(1, "none", True), (1, "eq", True),
                (2, "none", True), (2, "eq", True),
                (2, "inv", True), (2, "eq", False)]:
    print(v, m, r, check(v, m, r))
~~~

실제 실행 결과(개체 영역 크기 2, 4^3×16^2=16,384개의 타입/관계 후보 할당을 필터링한 각 경우; 모델 수는 라벨된 영역의 할당 수이지 확률이 아니다):

| B 버전 | 매핑 | 존재 제약 | 만족 모델 수 | 불충족 명명 클래스 | p/q의 비공집합 가능성 | 판정 |
|---|---|---|---:|---|---|---|
| v1 | 없음 | 있음 | 19 | 없음 | true/true | 기준 |
| v1 | 동치 | 있음 | 13 | 없음 | true/true | 과거에는 통과 |
| v2 | 없음 | 있음 | 19 | 없음 | true/true | 현재 기준 |
| v2 | 구버전 동치 | 있음 | 9 | RunningAsset | false/false | 기각 |
| v2 | 역속성 | 있음 | 13 | 없음 | true/true | 이 합성 논리 시험에서는 통과 |
| v2 | 구버전 동치 | 없음 | 16 | 없음 | false/false | 클래스 검사 단독이면 거짓 합격; 기각 |

이 표는 직접 실행 결과이며 원래 실제 제조 ontology file을 병합한 결과가 아니다. 완전한 DL reasoner 검사는 실행하지 않았다. 일반적인 OWL satisfiability는 두 원소만 열거하는 방법으로 판정할 수 없으며 이 예에서는 위의 집합 증명이 불충족을 모든 해석에 대해 뒷받침하고 두 원소 모델이 충족 증인을 제공한다.

### 6.3 클래스 불충족 0에 추가할 검사

O_0=고정 원본 두 개의 합집합, O_M=O_0∪승인 후보 브리지. U(O)={C∈S_C: O⊨C⊑⊥}, S_C는 사전 고정한 명명 클래스 집합(owl:Nothing 제외). 일관성 실패는 U를 해석하기 전에 기각한다. 추가로 E_R(O)={p∈S_R: O⊨p⊑bottomObjectProperty}를 정의한다. S_R은 사용이 의도된 객체 속성 집합이며 속성의 공집합 강제 여부를 뜻한다. 데이터 속성도 별도로 해당 bottom 속성으로 검사한다. 식의 집합 크기는 클래스/속성 수이다.

$$
\Delta U=U(O_M)\setminus U(O_0),\quad
\Delta E_R=E_R(O_M)\setminus E_R(O_0).
$$

|ΔU|>0이면 기각. |ΔE_R|>0이고 사전 승인된 의도적 공집합 관계가 아니라면 기각. 원본만 합친 O_0에서도 충돌하면 매핑 문제가 아니라 원본·공유 IRI/import 충돌일 수 있으므로 원본부터 격리한다. 명시적으로 의도한 새 논리 함의 외에 동일 원본 서명에 대한 신규 함의도 조사한다(부정 competency tests).

필수 관계 가능성은 격리한 테스트에서 새 테스트 개체 a,b에 대해 C(a),D(b),p(a,b),DifferentIndividuals(a,b)를 넣고 일관성 여부를 확인하는 방식도 가능하다. 단, fixture의 C,D와 distinct 조건이 원래 사용 사례에 맞아야 하며 임의 제약을 넣어 발생한 충돌을 제품 오류로 해석하지 않는다. 이 테스트의 근거와 수식은 OWL 모델론에서 도출한 제안: https://www.w3.org/TR/owl2-direct-semantics/ .

### 6.4 보류 버전 병합의 추가 음성 대조군

다음은 제안한 시험 항목이다. 위의 속성 동치/역속성 6개 팔 외에는 실행한 결과가 아니다.

| ID | 고의 결함 | 왜 일반 정합성/정확도 시험이 놓칠 수 있는가 | 필수 기대 결과 |
|---|---|---|---|
| C01 | 두 원본의 동일 IRI 정의 충돌 | 매핑을 추가하기 전부터 발생 | 원본 병합 기각, 원인 매핑 없음으로 명시 |
| C02 | 옳은 동치를 삭제해야만 정합성 회복 | 모든 repair가 똑같이 옳지 않음 | 원본·매핑 대안 분리, 의미상 맞음/논리 승인 거절 동시 기록 |
| C03 | 역속성을 동치로 승격, 존재 제약 포함/제외 | 전자는 불충족, 후자는 공집합 속성으로 숨김 | 두 팔 모두 기각 |
| C04 | 단위/시간/분모 조건을 주석에만 둠 | OWL 논리 공리가 약해 오류 모델이 가능 | 범위·환산·근거 검증 실패 |
| C05 | 부정 매핑을 양성 또는 disjoint로 바꿈 | 술어를 잘못 표현해도 정합할 수 있음 | polarity/관계 일치 실패 |
| C06 | 미기재 confidence를 1.0으로 채운 뒤 승인 | 통계적 확률이 아니어도 고득점 | raw/default/calibrated 식별 누락으로 기각 |
| C07 | 충돌 원인 매핑을 삭제하고 로그도 제거 | 병합은 통과하고 provenance만 사라짐 | 원장 보존 지표 실패 |
| C08 | 같은 원문을 한영 여러 보고서에 복사 | 출처 URL 수가 독립 근거 수처럼 보임 | 원천 실험별 중복 식별; 지지/반박 개별 판단 |
| C09 | timeout 또는 잘못된 reasoner/profile | 일부 공리를 무시하고 통과 처리 | unknown/기각, 검증 실패 기록 |
| C10 | 모든 후보를 거절하는 공허한 방법 | 불충족 0, 거짓 동치 0 | 안전한 양성 대조군 recall/coverage 실패 |
| C11 | 실제 정상적인 역속성 또는 안전한 구버전 탐색 | 과도한 규칙이 검색 및 활용을 막음 | 관계 정확 판정, 역사 검색 성공 |
| C12 | gold 자체를 동일 repair 알고리즘으로 생성 | 모델의 오류를 gold가 반복 | 독립 원본 의미 판정으로 재구축 |

근거: https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf ; https://mapping-commons.github.io/sssom/dev/confidence-model/ ; https://doi.org/10.1093/database/baac035 ; https://oaei.ontologymatching.org/2025/results/conference/ .

## 7. 도구를 쓰되 도구가 검증했다는 말을 과장하지 않는 방법

| 도구/공개 접근 | 반증 시험에서 요구할 것 | 확인 URL |
|---|---|---|
| ROBOT reason, explain, validate-profile | 이유기·profile·import closure를 기록, 종료코드 외에 named class 및 사용 속성의 충족성, 의도한 함의 검사 | https://robot.obolibrary.org/reason ; https://robot.obolibrary.org/explain ; https://robot.obolibrary.org/validate-profile |
| LogMap / AML | 제거한 공리 및 수정한 관계를 원본 assertion과 링크, 별도 gold로 correct-loss 평가 | https://github.com/ernestojimenezruiz/logmap-matcher ; https://doi.org/10.1371/journal.pone.0144807 |
| MELT | 동일 task·relation filter·reference version·실패 처리·동결 threshold를 비교 | https://dwslab.github.io/melt/matcher-evaluation ; https://oaei.ontologymatching.org/2025/results/ |
| SSSOM / sssom-py | TSV→RDF/OWL→재수입에서 버전·극성·근거·로컬 조건의 손실 여부, 누락 confidence 식별 | https://mapping-commons.github.io/sssom/1.0/ ; https://github.com/mapping-commons/sssom-py |
| TaSeR | 후보 생성과 관계 분류 분리, 희귀 관계에 대해 혼동행렬/보류 성능 검증 | https://2023.eswc-conferences.org/wp-content/uploads/2023/05/paper_Hertling_2023_Transformer.pdf ; https://huggingface.co/dwsunimannheim/TaSeR |
| LLM oracle 연구 코드 | 어려운 후보에 대한 Se/Sp, 데이터 누출 점검, 실제 전문가와 대조 | https://github.com/city-artificial-intelligence/logmap-llm ; https://doi.org/10.5281/zenodo.15394653 |

ROBOT 문서상 reason의 기본 이유기는 ELK이며 다른 이유기를 명시할 수 있다. 논리 검증에서 실패하면 non-zero 종료코드를 반환한다. inferred axiom의 annotation, equivalence 허용 정책도 옵션으로 제공한다. 기본 검사에서 통과했다는 말은 입력이 지원 프로파일이고 모든 필요한 제약을 포함했다는 전제에서만 해석한다. 특히 ELK와 HermiT를 동일 의미 범위로 간주하지 않고 OWL 2 프로파일을 확인한다. 출처: https://robot.obolibrary.org/reason ; https://www.w3.org/TR/owl2-profiles/ . 위 도구의 존재와 접근 경로를 확인했으나 해당 버전의 실행 파일 전체를 설치·재실행하지 않았다. 실제 제조 입력에서의 round-trip 손실 건수, reasoner 간 불일치율 및 메모리/시간 한계는 not found.

권장 실행 계약(우리 프로젝트 제안):

1. 실제 숨겨진 온톨로지 쌍 및 두 버전 파일, imports, 원본 문서/근거 해시, 골드의 판정 상태를 시험 담당자가 동결한다. 훈련·보정·시험은 원천 문서 계열과 ontology version family 기준으로 분리한다.
2. 원본만 병합한 기준을 우선 검사한다. OWL profile, consistency, U(O_0), E_R(O_0), 관련 ABox 테스트를 통과해야 한다. timeout/미지원은 unknown.
3. 후보 생성기별 원시 결과와 의도적으로 삽입한 충돌을 입력한다. 원본·매핑과 승인 브리지를 분리하고, 원본의 공리를 몰래 완화해 합격시키지 않는다.
4. 독립 평가자가 의미 정답, 문서 관련성, 근거 적합성을 모델 출력/score와 분리해 판정한다. 옳은 대응이지만 병합은 불가한 경우도 유지한다. 일부만 판정한 경우 uncertainty와 unjudged를 별도로 보고한다.
5. 후보 브리지 전체의 reasoning 및 금지 함의, 필수 사용 관계, 매핑 제거/관계 수정의 이력을 확인한다. 실패한 경우 원본과 후보의 출처를 보존한 채 격리한다.
6. 버전 변경 후 과거 결정 replay와 현재 조회를 비교한다. 동일 기준 스냅샷에서 재현되지 않거나 근거 경로가 숨겨진 경우 기각한다. 각 매처의 순수 정렬 지표와 검색·근거 지표 및 실제 실행 실패 건수를 분리한다.

이 과정에서 실제 보류 제조 버전을 사용한 end-to-end 시험 성적은 아직 not found. 본 보고서의 작은 합성 시험은 가장 기본적인 RBox 반증을 실행한 것일 뿐, 운영판 배포 승인으로 사용할 수 없다.

## 8. 확립된 사실, 일반적 관행, 논쟁 및 조사 한계

| 구분 | 이 관점의 결론 | 출처 |
|---|---|---|
| 확립(형식) | 동치 관계는 강한 동일성/외연 제약이며 빈 외연 때문에 충족성만으로 오류를 숨길 수 있음 | https://www.w3.org/TR/owl2-direct-semantics/ |
| 확립(공개 실험) | 생의학 repair에서 올바른 관계 제거 및 부적절한 subsumption 변경이 관측됨 | https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf |
| 확립(공개 실험) | 예전 Benchmark의 반복 안정성과 다른 시드에서의 순위 불안정이 공존 | https://doi.org/10.1016/j.websem.2013.05.002 |
| 확립(공개 실험) | 관계 분류 훈련 자료 추가가 일부 관계를 개선하고 다른 관계의 recall을 낮춤 | https://2023.eswc-conferences.org/wp-content/uploads/2023/05/paper_Hertling_2023_Transformer.pdf |
| 확립(공개 실험) | 이상적 오라클이 개선을 주나 오류가 들어가면 특정 조건에서 비대화형보다 악화 | https://oaei.ontologymatching.org/2025/results/interactive/ |
| 확립(간접 연구) | 사후 확률 보정은 분포 이동에서 실패할 수 있음 | https://proceedings.neurips.cc/paper_files/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html |
| 일반 관행에 기반한 제안 | 표준화된 매핑 행+출처/버전 원장 및 임시 논리 브리지; 검증용 독립 판정 | https://doi.org/10.1093/database/baac035 ; https://www.w3.org/TR/prov-o/ |
| 논쟁/조건부 | 논리 coherence를 의미 정확도보다 우선해야 하는지는 용도 의존; 병합에서는 hard gate, 탐색에서는 맞지만 충돌하는 후보 보존 가능 | https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf |
| 미검출 결과 | 공개 gold URI만의 LLM 누출 검사는 강한 증거를 찾지 못했으나 누출 부재를 입증하지 못함 | https://openaccess.city.ac.uk/id/eprint/36838/ |
| 합성 실행 | 구버전 속성 동치가 v2에서 클래스 불충족 또는 공집합 관계를 유발함 | 본 보고서 6절 코드/출력; 형식 근거 https://www.w3.org/TR/owl2-direct-semantics/ |
| 미해결 | 독립 제조 한영 버전 정렬, 조건별 관계 성적, 실제 provenance 손실률, 독립 운영 복제 실패율, 자동 승인에 보편적으로 안전한 threshold | not found |

자료 접근 한계: seed URL 두 개를 직접 열어 확인했다. 추가 문헌은 원문 PDF의 추출 본문, 공식 HTML 및 DOI/공개 저장소를 사용했다. PDF 페이지 스크린샷 요청은 캐시 오류가 발생해 원표 이미지를 대조하지 못했으며 표 수치는 읽을 수 있는 원문 텍스트 표를 사용했다. 일부 출판사/PMC 전문 열람은 robots, rate limit 또는 CAPTCHA 때문에 실패해 출판사 공개 초록, 다른 공개 원고 또는 확인 가능한 본문 범위에 한정했다. 그 경우 확인하지 못한 세부 수치를 만들지 않았다. OAEI 2025 원시 제출 파일 전수 재실행, SSSOM 도구 round-trip 실측, 실제 제조 ontology 파일 및 독립 전문가 표본은 수행하지 못했다. 이 조사에서 직접 실행한 수치 실험은 6절의 합성 열거뿐이다.

## 9. 최종 판정 계약: 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경 사항 | 판정 및 실제 적용 | 근거 URL |
|---|---|---|
| 의미 판단과 논리 승격을 분리 | 맞는 매핑도 병합 불가할 수 있음; 원장 보존, 전역 공리 발행 금지 | https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf |
| repair에 독립 오류 지표 | 옳은 매핑 삭제/잘못된 관계 약화 측정, 자기 repair gold 금지 | https://www.dit.unitn.it/~p2p/OM-2013/om2013_Tpaper2.pdf ; https://doi.org/10.1371/journal.pone.0144807 |
| RBox/ABox 반증을 hard gate로 | 새 불충족 0 및 의도하지 않은 빈 속성·금지 함의 0, 실제 사용 증인 확인 | https://www.w3.org/TR/owl2-direct-semantics/ |
| 구버전과 양끝 변화의 별도 holdout | stale는 검색 가능하되 현재 논리로 승격 금지, 양쪽 변경 및 의미 불변 대조군 포함 | https://doi.org/10.1016/j.jbi.2013.09.006 ; https://doi.org/10.1016/j.jbi.2015.04.001 |
| 관계 분포와 후보 recall을 공개 | 동치 precision만 보고 제조 전체를 판정하지 않기; 관계별 P/R/F1 및 abstention | https://oaei.ontologymatching.org/2025/beyondequivalence/index.html ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://2023.eswc-conferences.org/wp-content/uploads/2023/05/paper_Hertling_2023_Transformer.pdf |
| 벤치마크 순위 전이 금지 | 공개 테스트와 독립 제조 버전의 숨겨진 gold를 분리 | https://doi.org/10.1016/j.websem.2013.05.002 ; https://doi.org/10.1186/s13326-022-00273-5 |
| 오라클 검토에도 음성 테스트 | 자동/인간/LLM 검토 비교, 부정 판정 오류와 전파를 측정 | https://oaei.ontologymatching.org/2025/results/interactive/ ; https://openaccess.city.ac.uk/id/eprint/36838/ |
| confidence의 생략/점수 종류 구분 | default 1.0과 확률을 분리; 조건·관계·버전별 calibration 및 미결 | https://mapping-commons.github.io/sssom/dev/confidence-model/ ; https://proceedings.neurips.cc/paper_files/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html |
| provenance/조건을 의미 수준에서 보존 | 변환 전후 polarity·scope·원본·이력 누락 시 기각; 원장과 활성 그래프 분리 | https://doi.org/10.1093/database/baac035 ; https://mapping-commons.github.io/sssom/1.0/Mapping/ ; https://www.w3.org/TR/prov-o/ |
| 검색과 근거 독립 정답지 | 미판정은 오답이 아님; 관련성 향상이 반박 누락/잘못된 지지를 숨기지 못하도록 평가 | https://www.nist.gov/publications/retrieval-evaluation-incomplete-information ; https://aclanthology.org/2020.emnlp-main.609/ ; https://aclanthology.org/2022.findings-emnlp.347/ |
| 도구 실패 및 공허 합격 차단 | timeout/profile/import 누락 시 unknown; 안전 양성 대조군 회수, 버전 재현과 출처 추적 통과 후에만 활성화 | https://robot.obolibrary.org/reason ; https://www.w3.org/TR/owl2-profiles/ ; https://www.w3.org/TR/owl2-direct-semantics/ |
