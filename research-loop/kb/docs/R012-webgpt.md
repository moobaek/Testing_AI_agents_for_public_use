---
id: R012-webgpt
question_id: R012
domain: requirements-engineering
source: webgpt
title: 요구사항 추적 링크 복원 평가
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #12 — 기존 기록에서 빠진 추적 링크를 후보로 복원하되 실제 그래프 경로의 근거를 확인한 뒤에만 확정한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R012 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R012 연구 보고서 — 요구사항 추적 링크 복원(Traceability Link Recovery): 고전 정보검색, 지도학습, 검증 및 후보 간선 대기열

조사일: 2026-11-29  
범위: 요구사항→설계, 요구사항→코드, 요구사항→시험의 사후 복원. 상위→하위 요구사항 및 이슈→코드 연구는 비교 근거로만 별도 표시한다.

## 0. 요약 및 최종 판정

**채택 권고: TF-IDF/VSM을 투명한 기본선으로 구현하고, LSI와 도메인 용어 확장, 확인된 그래프 경로를 이용한 재순위화, 충분한 판정 데이터가 있을 때 지도학습을 비교한다. 그러나 모든 출력은 후보 간선이며, 정당한 근거와 독립 판정 없이 확정 그래프에 승격하지 않는다.**

- [확립] 검색 알고리즘의 관련성 점수, 링크의 의미적 정당성, 구현·시험의 실제 성공은 서로 다른 개념이다. Hayes, Dekhtyar, Sundaram의 RETRO 연구는 후보 생성과 분석가의 후보 판정을 별도 과정으로 다룬다. https://digitalcommons.calpoly.edu/csse_fac/97/
- [실증] 요구→설계의 NASA CM-1 실험에서 TF-IDF로 재현율 약 75%, 정밀도 20%인 운용점이 보고되었다. 즉 찾을 수는 있으나 상당한 오탐 검토가 필요하다. https://doi.org/10.1109/TSE.2006.3 ; 저자 원고 https://citeseerx.ist.psu.edu/document?doi=9fd7a66ff0052c80fe82dbe9871c3ba6dcf5ce7f&repid=rep1&type=pdf
- [실증] 2024년 13개 데이터셋 재현 비교에서 일부 전통 IR 강화 모델의 최적 F1은 0.0861~0.5763에 분포했다(본문에 나열된 개별 데이터셋 최고값의 최솟값~최댓값, 모집단 성능 범위가 아님). 지도학습 Random Forest+SMOTE도 특정 CoEST 데이터셋에서 F1 0.8146을 기록했으나 평가 조건과 이미 존재하는 라벨이 다르므로 무라벨 복원과 동일시할 수 없다. https://doi.org/10.1016/j.jksuci.2024.102118
- [실증] REFSQ 2025 상위·하위 요구사항 등 6개 데이터셋에서 VSM 평균 F1 0.339, LSI 0.305, 임베딩 검색만 0.387, GPT-4o CoT+RAG 0.451. 그러나 MODIS에서는 VSM 0.333이 해당 RAG 0.255보다 높았고 F2의 평균 향상은 통계적으로 유의하지 않았다. https://publikationen.bibliothek.kit.edu/1000178589/156854596
- [실증] 사람이 검토한다고 무조건 정확해지지 않는다. Cuddeback 등(2010)은 요구→시험의 후보 행렬을 검토한 26명 실험에서 시작 행렬의 품질에 따라 개선 또는 악화하는 현상을 관찰했다. https://doi.org/10.1109/RE.2010.35
- [우리 설계 제안] 검색은 누락을 발견하는 센서, 검증은 링크의 뜻을 판정하는 별도의 게이트, 채택은 책임 있는 승인 활동이다. 현재 그래프에 없는 간선은 거짓이 아니라 미확인일 수 있다. 운영 중 새 링크는 원래 작업의 증거를 자동 수집해서 기록하고, 복원기는 과거의 누락·드리프트·정합성 결함을 찾는 오프라인 보조 수단으로 운용한다.

우리 시스템에서 한국어 대화 원문을 요구사항으로 간주하거나, 높은 검색 유사도를 구현 증명으로 간주하거나, 코드/시험/설계를 만든 에이전트가 자기 작업에 관한 후보를 승인하도록 허용하는 것은 채택하지 않는다. 이 원칙은 문헌의 특정 보장값이 아니라 사용자가 제시한 제약을 반영한 설계 결정이다.

## 1. 조사 범위, 자료 검증 및 근거의 등급

### 1.1 조사 방법

일반 웹 검색으로 고전 RETRO 및 VSM·LSI, CoEST 데이터셋과 링크 유형, 지도학습·클래스 불균형, 전문가 검토 실험, 2024년 재현 연구, 2025년 REFSQ 및 ICSE 재현 패키지, 정보검색 평가 표준 문헌, W3C 그래프 표준을 찾았다. 접근 가능한 저자 원고, 출판사 HTML 본문, 공개 재현 패키지 README 및 데이터 기록을 열어 비교했다. 검색 스니펫만으로 전 수치가 확인되지 않는 경우 별도로 표시하였다. 본 조사는 독립적인 학습·실행 재현이 아니라 문헌 조사이다. 일부 PDF의 페이지 이미지 요청과 출판사 개별 표 요청은 접근 오류를 반환하였으므로 텍스트 추출에서 명확히 확인한 숫자만 사용했다. 정확한 그림의 수치를 추정하지 않았다.

표기: [확립] 정의·공식·명시적 표준 또는 반복 확인된 기본 원리; [관행] 문헌에 등장하는 유용한 방법이나 널리 쓰이는 선택으로서 우리에게 성능을 보장하지 않음; [실증] 특정 연구의 특정 데이터·조건에서 관찰한 결과; [논쟁/한계] 상충·미확인·일반화 불가; [제안] 우리 시스템 설계 및 시험 계약, 문헌의 직접 결론은 아님. 수치 미확인 사항은 **not found**로 명시한다.

가정: 사용자가 기술한 그래프에는 불변의 요구사항 ID 및 버전, 결정·설계 조각·체크리스트·코드 변경·시험 실행·채택 판정이 있을 수 있다. 실제 저장소의 데이터 스키마와 성능은 이 연구에서 분석하지 않았으므로 아래의 관계명, 그래프명, 필드명, k 값은 구현 후보이며 현행 스키마가 아니다. 주된 평가 단위는 동일 스냅샷에서의 방향 있는 유형화 링크다. 요구사항 하나가 여러 설계·코드·시험과 연결되거나 한 대상이 여러 요구사항에 기여하는 경우를 허용한다.

### 1.2 지정 시드 3건의 실제 성격

| 자료 | 확인 결과 | 주의 |
|---|---|---|
| Jane Huffman Hayes, Alex Dekhtyar, Senthil Karthikeyan Sundaram, 2006, IEEE Transactions on Software Engineering 32(1), 4–19 | RETRO, 동적 후보 링크 생성, 분석가 피드백, 후보 목록 품질 측정 | 원문 링크의 다운로드는 403; DOI 및 다른 공개 저자 원고로 교차 확인. https://digitalcommons.calpoly.edu/csse_fac/97/ ; https://doi.org/10.1109/TSE.2006.3 |
| Tobias Hey, 2023, Zenodo v1, Dataset for Requirements Classification in Traceability Link Recovery Datasets | eTour, iTrust, SMOS, eAnci, LibEST의 요구사항 부분에 대한 기능/품질 및 기능·동작·데이터·사용자 관련 분류 라벨. 이탈리아어 요구사항 영어 자동 번역본 포함 | 링크 정답지가 아니라 **요구사항의 부분 분류 정답지**다. 이를 링크 정답으로 간주하지 말 것. https://zenodo.org/records/7867846 |
| Tobias Hey, Dominik Fuchß, Jan Keim, Anne Koziolek, 2025, REFSQ, 381–397 | 상위–하위 요구사항 및 규제 코드 연결에 대한 RAG 비교, 데이터·실험 설정·결과 공개 | 여기서 CCHIT의 regulatory code는 소프트웨어 소스 코드가 아니다. 요구→설계/코드/시험 성능으로 바꾸어 인용하지 말 것. https://github.com/ardoco/Replication-Package-REFSQ25_Requirements-TLR-via-RAG ; https://doi.org/10.1007/978-3-031-88531-0_27 ; https://publikationen.bibliothek.kit.edu/1000178589/156854596 |

## 2. 무엇을 복원하고 무엇을 증명해야 하는가

### 2.1 추적성과 후보/확정 링크

[확립] 요구사항 추적성은 요구사항의 생애를 기원에서 개발·사용으로, 또는 반대로 따라갈 수 있는 성질이다. Gotel, Finkelstein (1994), An Analysis of the Requirements Traceability Problem, IEEE ICRE, 94–101. https://doi.org/10.1109/ICRE.1994.292398 . NASA Software Engineering Handbook SWE-047은 추적 데이터를 변경 영향·시험 선택에 활용하고 SWE-059는 소프트웨어 요구사항과 설계의 양방향 추적성을 요구한다(해당 NASA 프로그램의 적용 규칙이지 모든 민간 프로젝트에 강제되는 법규는 아니다). https://swehb.nasa.gov/pages/viewpage.action?pageId=16456171 ; https://swehb.nasa.gov/pages/viewpage.action?pageId=44040528

[제안] 원천 집합을 R, 대상 집합을 A_t라 두고 관계 유형 t에 대해 후보 공간을 U_t = R × A_t로 정의한다. 실제로 존재 가능한 버전·스키마 조건이 있으면 U_t를 그 조건을 만족하는 부분집합으로 제한한다. 각 링크는 (r, t, a, version_r, version_a, snapshot)으로 식별한다. 같은 문자열을 공유하는 두 노드를 동일 노드로 병합하지 않는다.

| 용어/관계 | 우리 시스템의 계약 | 무엇이 아닌가 |
|---|---|---|
| candidate / 후보 | 검색기가 정한 잠정적 연결 제안 | 확인, 구현 완료, 시험 통과 |
| confirmed / 확정 | 관계 의미와 두 버전이 명시되고, 독립적인 판정 및 근거가 있는 연결 | 검색 점수에 따른 자동 승격 |
| rejected / 기각 | 구체적인 근거로 해당 버전·관계를 부정 | 모든 미래 버전에 대한 부정 |
| unknown / 미확인 | 근거 부족·아직 미검토·판정 보류 | 음성 라벨 또는 결함 확정 |
| stale / 재검토 대상 | 한쪽 버전/근거가 바뀌어 현재 유효성을 재확인해야 함 | 기존 판정 이력을 삭제 |
| specifiedByDesign | 요구의 조항이 설계 조각의 책임·인터페이스·규칙에 배정됨 | 단순히 같은 모듈명 언급 |
| implementedBy | 요구의 규범적 동작에 해당 코드 단위가 실질적으로 기여함 | 같은 파일이 변경되었다는 사실만으로 만족 입증 |
| verifiedBy | 시험 정의·검증 기준이 요구의 검증 조건을 점검하도록 배정됨 | 시험 통과 및 완전한 검증과 동일 |
| executedAs | 시험 정의의 특정 버전이 특정 실행에 사용됨 | 실제 결과가 성공했다는 주장 |
| adoptedBy | 권한 있는 판정 활동이 근거를 검토하여 채택함 | 작성자의 자체 선언 |

관계의 이름은 제안이며 NASA 추적성 안내, 후보/판정 분리의 RETRO 및 출처 기록을 위한 PROV-O를 설계 근거로 사용한다. https://swehb.nasa.gov/pages/viewpage.action?pageId=16456171 ; https://digitalcommons.calpoly.edu/csse_fac/97/ ; https://www.w3.org/TR/prov-o/

RTM(Requirements Traceability Matrix)은 요구사항 추적 행렬이다. 그래프를 사용할 때에도 관계 타입별 행렬로 사영할 수 있다. 행은 요구사항 버전, 열은 대상 버전, 값은 확정/기각/미확인 또는 후보 점수로 구분한다. 이진 행렬의 빈칸을 운영 그래프에서 곧바로 false라고 해석하지 않는다.

### 2.2 요구사항 추적과 검색의 차이

[관행] 요구사항 문장을 질의, 설계 조각·코드·시험 문서를 검색 대상 문서로 변환할 수 있다. https://doi.org/10.1109/TSE.2006.3

[한계] 코드 식별자가 의미 있는 도메인 용어를 표현한다는 전제는 고전 코드–문서 복원 연구의 출발점이다. 추상 이름, 생성 코드, 라이브러리 호출, 간접적 구현, 부정 또는 수치 제약에서 쉽게 무너질 수 있다. Antoniol, Canfora, Casazza, De Lucia, Merlo (2002), Recovering Traceability Links between Code and Documentation, IEEE TSE 28(10), 970–983. https://doi.org/10.1109/TSE.2002.1041053 ; https://hiper.cis.udel.edu/lp/lib/exe/fetch.php/courses/other-traceability-antonioltse.pdf

예를 들어 요구사항 '작성자가 자기 변경을 승인할 수 없어야 한다'와 코드 'approveChange'는 검색상 유사해도 후자가 작성자 승인을 허용한다면 충족 관계가 거짓이다. 반대로 공통 권한 검사 함수 'checkActor'는 요구에 쓰인 명사가 없어도 실제 구현을 담당할 수 있다. 이 예시는 설명을 위한 가상 예이며 실제 우리 코드 분석 결과가 아니다.

## 3. 고전 IR 및 지도학습 방법의 정의와 공식

### 3.1 TF-IDF와 벡터 공간 모델(VSM)

[확립] Manning, Raghavan, Schütze (2008), Introduction to Information Retrieval, Cambridge University Press, ch. 6, 8, 9, 18. https://nlp.stanford.edu/IR-book/information-retrieval-book.html

아래는 재현 가능한 한 가지 표준 TF-IDF 변형(자연로그 또는 밑을 고정한 로그)을 명시한 것이다. 모든 논문의 TF-IDF가 같은 변형이라고 주장하지 않는다.

$$
tf_{w,d}=\operatorname{count}(w,d),\qquad
df_w=|\{d\in D:tf_{w,d}>0\}|,\qquad
idf_w=\log(N/df_w).
$$

$$
v_{w,d}=tf_{w,d}\,idf_w,\qquad
s_{VSM}(q,d)=\frac{\sum_w v_{w,q}v_{w,d}}
{\sqrt{\sum_w v_{w,q}^2}\sqrt{\sum_w v_{w,d}^2}}.
$$

- D: 인덱스의 대상 문서 집합; N=|D|; w: 어휘 항목; d: 대상 문서; q: 요구사항 질의. df와 tf는 개수, IDF 및 cosine은 무차원.
- 동일 어휘·동일 IDF를 질의와 대상에 사용한다. df=0인 질의 토큰은 이 변형에서는 인덱스 어휘에 없으므로 제외한다. 영벡터는 점수 0/검색 불능으로 별도 표기한다.
- 변형 실험: 로그 TF는 tf>0일 때 1+log(tf), 그 외 0; 평활 IDF는 log((1+N)/(1+df))+1 등. 반드시 식·어휘·토큰화·로그 밑·평활·L2 정규화 유무를 설정에 기록한다.
- 이 비음수 TF-IDF 변형에서 cosine은 0~1이고 높은 값은 각도상 가까운 정도를 의미한다. '0.8'은 정확도 80%가 아니다.

[제안] 요구사항 명사, 행위 동사, 제약 값, 식별자, 설계 책임, 코드 식별자·주석·문자열, 시험명·준비·행동·assert를 필드별로 분리해 두고, 원문 필드와 용어 확장 필드를 따로 실험한다. 예를 들어 필드 점수의 가중합 s(q,d)=Σ_j w_j s_j(q,d), w_j≥0, Σ_j w_j=1. 가중치는 개발 검증 집합에서만 선택하며 초기값은 동일 가중치로 시작한다. 이 가중합은 우리 제안이지 위 문헌의 최적값이 아니다.

### 3.2 LSI/LSA(잠재 의미 색인/분석)

[확립] 문서 벡터로 구성한 단어×문서 행렬 X ∈ R^(m×n)을 특이값 분해한다. m=어휘 수, n=문서 수. https://nlp.stanford.edu/IR-book/information-retrieval-book.html (ch. 18)

$$
X=U\Sigma V^\top,\qquad X_h=U_h\Sigma_h V_h^\top.
$$

h는 남길 특이 방향 수(1≤h≤rank(X)), U_h·V_h는 각각 상위 h개 방향, Σ_h는 양의 특이값을 담은 대각행렬. 일관된 한 가지 투영 규약으로 문서와 질의 모두 z_d=U_h^T x_d, z_q=U_h^T x_q를 구해 cosine(z_q,z_d)로 비교한다. 다른 규약인 Σ_h^(-1) U_h^T q와 V_h의 문서 좌표를 사용할 수도 있으나 두 규약을 혼합하지 않는다. LSI의 좌표에는 음수가 있을 수 있다.

[한계] h와 용어 전처리에 민감하고, 희귀한 제약·고유 식별자가 소실될 수 있다. RETRO에서 TF-IDF가 LSI보다 좋은 결과를 낸 사례가 존재한다. https://doi.org/10.1109/TSE.2006.3 . 따라서 h 선택과 성능 향상은 사전 가정하지 않는다.

### 3.3 지도학습 분류/랭킹

[관행] 기존 확정 및 기각 링크가 있으면 요구–대상 쌍의 특징 x∈R^p로 이진 레이블 y∈{0,1}을 예측할 수 있다. Wang 등(2024)은 IR 기반 방법과 Random Forest, 로지스틱 회귀, SVM, Naive Bayes, voting 등 기계학습을 비교했다. https://doi.org/10.1016/j.jksuci.2024.102118

[제안] 설명 가능한 첫 지도학습 기본선은 정규화 로지스틱 회귀:

$$
\hat p_i=\sigma(b+\beta^\top x_i),\quad
\sigma(z)=1/(1+e^{-z}).
$$

$$
\mathcal L=-\sum_{i=1}^{n}\omega_{y_i}[y_i\ln\hat p_i+(1-y_i)\ln(1-\hat p_i)]
+\lambda\|\beta\|_2^2.
$$

i는 판정된 쌍, n은 학습 쌍 수, x_i는 특징 벡터, β는 계수, b는 절편, ω는 클래스 가중치(음이 아닌 값), λ는 정규화 강도, p̂는 모델 출력이다. 지도학습의 일반 배경은 https://nlp.stanford.edu/IR-book/information-retrieval-book.html ch. 13–15 및 https://doi.org/10.1016/j.jksuci.2024.102118 . 랜덤 포레스트는 여러 결정나무 예측의 집계, SVM은 특징 공간의 분리 경계에 기반한다. 이들 역시 랭킹이나 후보 선별만 담당하며 확정 권한은 없다. 확률로 해석하려면 별도 검증 집합의 보정과 Brier/reliability 평가가 필요하다. 이 프로젝트에 적합한 보정 오차 허용치는 not found.

추천 특징(제안): TF-IDF cosine, LSI cosine, ID 토큰 일치(누출 통제 실험에서 별도 사용), 용어집 개념 중첩, 명사·동사 일치, 산출물 필드 일치, 정적 호출·의존 인접성, 버전이 맞는 확정 경로, 작업 시점 차이. 모든 특징은 예측 시점에 이용 가능한 것만 허용한다. 이미 검증된 경로가 후보 자신 또는 그 역방향·파생 경로를 포함하지 않는지 확인한다.

### 3.4 전처리와 검색 개선

[관행] RETRO는 thesaurus와 관련성 피드백을 평가했고, Hey 등(2021)은 요구사항의 템플릿 필드 및 코드 메서드 단위, 주석과 호출 관계의 사용을 비교했다. Gao 등(2022)은 요구–코드에 공통 등장하는 단어쌍으로 IR을 보강했다. https://doi.org/10.1109/TSE.2006.3 ; https://publikationen.bibliothek.kit.edu/1000140404/134392428 ; https://doi.org/10.1145/3551349.3556948

| 단계 | 우리 제안 |
|---|---|
| 원문 확보 | 채팅 발화는 그대로 보존하되, 승인된 검증 가능 요구사항을 별도 인덱싱; 모호성·미결 조건은 표시 |
| 정규화 | Unicode·대소문자 정책 고정, camelCase 및 snake_case 분리, 원래 심볼도 보존, 한국어 형태소·영어 혼합 처리; 품사 필터로 부정·조건·수치·단위·API 이름을 잃지 않기 |
| 용어집 | 동의어·약어·표준 ID·상위/하위 개념을 구분; 확장 근거와 용어집 버전 기록 |
| 분할 | 요구 조항, 설계 조각, 함수/클래스, 시험 시나리오/단언을 단위로 하며 원문 위치·상위 ID 기록 |
| 범위 | 관계 타입, 모듈, 스냅샷, 생존 기간으로 후보 공간 제한; 모듈을 넘는 링크를 위한 전역 탐색 통로 유지 |
| 순위 | 필드별 VSM, LSI, 보강 모델을 독립 비교; 점수 척도 혼합 시 순위 결합/검증 보정 |
| 재순위 | 확인된 의존관계·설계 배정·호출·실행 근거를 사용; 공통 유틸리티 및 다중 호출 허브의 무차별 전파를 제한 |
| 결과 | 근거 구절, 일치 토큰, 관계 유형, 버전, 재현 가능한 후보 점수 및 순위 저장 |

한국어/영어 혼합의 실제 최적 형태소 분석기, 적정 필드 가중치, LSI 차원 수, 용어집 확장 효과는 우리 데이터로 측정하기 전까지 not found. 관련 연구의 영어/이탈리아어와 Java 코퍼스를 그대로 일반화하지 않는다. https://publikationen.bibliothek.kit.edu/1000140404/134392428

## 4. 평가 공식: 검색과 확정을 분리하라

[확립] 표준 검색 평가 근거: Manning 등(2008), ch. 8, https://nlp.stanford.edu/IR-book/information-retrieval-book.html ; Wang 등(2021), 식 (1)~(4), https://doi.org/10.1631/FITEE.2000126

U: 고정한 후보 쌍 공간, G⊆U: 판정된 양성 정답 집합, S⊆U: 점수 임계값이나 top-k로 선택한 후보. 완전히 판정된 시험 집합에서 TP=|S∩G|, FP=|S\G|, FN=|G\S|, TN=|U\(S∪G)|. 미확인 쌍이 존재하는 경우 FP·TN을 실제 음성으로 해석할 수 없으며, §7의 별도 보고 규칙을 적용한다.

| 지표 | 정의 | 뜻 |
|---|---|---|
| Precision(정밀도) | P=TP/(TP+FP) | 후보 가운데 정답인 비율 |
| Recall(재현율) | R=TP/(TP+FN) | 정답 가운데 후보로 발견한 비율 |
| F1 | 2PR/(P+R)=2TP/(2TP+FP+FN) | P,R 조화평균 |
| Fβ | (1+β²)PR/(β²P+R) | β>1이면 재현율 중시. F2=5PR/(4P+R) |
| Accuracy | (TP+TN)/|U| | 전체 판정의 맞은 비율. 불균형에서 오해 가능 |
| Selectivity | |S|/|U| | 전체 공간 중 분석가에게 제시한 비율 |
| P@k(q) | Σ_(i=1)^k rel_q(i)/k | 상위 k개 중 정답 비율 |
| R@k(q) | Σ_(i=1)^k rel_q(i)/g_q | 해당 질의 정답 중 상위 k에 들어간 비율 |
| Hit@k(q) | 1[Σ_(i=1)^k rel_q(i)>0] | 정답 하나라도 발견했는지 |
| MRR | (1/Q)Σ_q 1/r_q | 첫 정답의 역순위 평균; 없으면 0 |
| AP(q) | (1/g_q)Σ_(i=1)^n P@i(q)rel_q(i) | 정답이 등장하는 순위들의 정밀도를 전체 정답 수로 나눈 값 |
| MAP | (1/Q)Σ_q AP(q) | 질의별 AP의 산술 평균 |

rel_q(i)∈{0,1}: 요구 q의 i번째 후보의 관련 여부; g_q: q의 전체 정답 수; n: 해당 질의의 전체 랭킹 길이; k: 사전 지정 순위 한도; r_q: 최초 정답의 순위; Q: 집계에 포함한 질의 수. 모두 무차원. 상위 k가 실제 후보 수보다 크면 실제 제공된 길이 또는 k로 패딩하는 규칙을 미리 고정한다(우리 제안은 k로 패딩, 별도 실제 길이 보고). g_q=0인 경우 AP 및 R@k는 정의하지 않고 양성 질의 집계에서 제외, 무링크 질의에 대한 오제안률을 별도 집계한다. 분모가 0인 P, F 등의 경우 NA로 기록하고 정책상 필요한 경우 0을 보고하는 규약을 함께 공개한다. 동점은 안정적인 ID 순서 또는 사전 등록된 동점 처리 규칙을 사용한다. MAP와 글로벌 쌍 랭킹의 AP를 혼용하지 않는다. 전체 쌍의 TP/FP/FN을 합치는 micro와 요구사항별 수치의 산술 평균인 macro를 구분한다.

[제안] 예시: 정답 순위가 1,4,6이며 전체 정답이 3개이면 P@5=2/5, R@5=2/3, Hit@5=1, AP=(1/1+2/4+3/6)/3=2/3. 한 개를 찾은 Hit@5는 링크 전체가 복원되었다는 뜻이 아니다. 예시는 수학적 계산이다.

완전히 판정된 U라면 모든 쌍을 제안하는 기본선에서 R=1, P=ρ=|G|/|U|, F1=2ρ/(1+ρ); 아무 쌍도 제안하지 않는 기본선에서 Accuracy=1−ρ, R=0. 이 식은 위 정의에서 유도된다. 예: 100×100 쌍 중 정답 50개이면 ρ=0.005, 전부 기각해도 accuracy=99.5%이나 정답 복원은 0개다. 불균형에서 PR 곡선을 우선하는 근거: Saito, Rehmsmeier (2015), PLOS ONE 10(3), https://doi.org/10.1371/journal.pone.0118432 .

후보 생성 후 검증 단계의 재현율은 R_end = R_retrieval × R_validation|retrieved로 분해할 수 있다(동일 정답 집합, 검증 단계가 후보 밖을 추가하지 않는 경우). 그러므로 후보 누락은 완벽한 후단 분류기로도 구제할 수 없다. 단, 사람이 독립 탐색으로 추가한 링크는 별도 경로로 계수한다. [제안] 최종 확정 집합과 후보 집합을 동일 정답에 비교하여 각각의 P/R/F1 및 검토 부담을 보고한다.

## 5. 공개 데이터셋과 실험 결과

### 5.1 요구→설계와 요구→시험: 고전 RETRO 및 CRT

Hayes, Dekhtyar, Sundaram (2006), IEEE TSE 32(1), 4–19. 논문 DOI https://doi.org/10.1109/TSE.2006.3 ; 공개 저자 원고 https://citeseerx.ist.psu.edu/document?doi=9fd7a66ff0052c80fe82dbe9871c3ba6dcf5ce7f&repid=rep1&type=pdf (4.1, 4.4절). Haijuan Wang, Guohua Shen, Zhiqiu Huang, Yaoshen Yu 등(2021), Frontiers of Information Technology & Electronic Engineering 22(7), 957–968, Analyzing close relations between target artifacts for improving IR-based requirement traceability recovery. https://doi.org/10.1631/FITEE.2000126 ; https://www.fitee.zjujournals.com/en/article/doi/10.1631/FITEE.2000126 (Table 1, Fig. 5–8). Cuddeback, Dekhtyar, Hayes (2010), IEEE RE, 231–240, https://doi.org/10.1109/RE.2010.35 ; https://users.csc.calpoly.edu/~dekhtyar/publications/RE2010.pdf (III-B).

| 데이터와 출처 | 원천→대상 | 원천 수 | 대상 수 | 정답 링크 수 | 전체 쌍 중 정답 비율(계산) |
|---|---|---:|---:|---:|---:|
| CM-1, Hayes 2006 저자 원고 | 요구→설계 요소 | 235 | 220 | 361 | 0.698% |
| MODIS, Hayes 2006 | 상위→하위 요구 | 19 | 49 | 41 | 4.404% |
| CM1-NASA, Wang 2021 | 요구→설계 | 235 | 220 | 353 | 0.683% |
| EasyClinic, Wang 2021 | use case→시험 사례 | 30 | 63 | 63 | 3.333% |
| iTrust, Wang 2021 | use case→클래스 코드 | 36 | 106 | 174 | 4.560% |
| GANNT, Wang 2021 | 상위→하위 요구 | 17 | 69 | 68 | 5.797% |
| Pine, Wang 2021 | 요구→use case | 49 | 51 | 250 | 10.004% |
| BlueJ formatter, Cuddeback 2010 | 요구→시스템 시험 | 32 | 17 | 23 | 4.228% |

비율은 링크 수/(원천 수×대상 수)×100이며 외부 보고 숫자가 아니라 각 논문 표에서 계산한 것이다. CM1의 361과 353을 임의로 하나로 고치지 않았다. 왜 다른지 정확한 버전 차이·정제 규칙은 not found. REFSQ 2025의 CM1 22×53, 45 링크는 또 다른 상위–하위 요구 데이터이며 이 설계 자료와 합치지 않는다.

[실증] RETRO는 TF-IDF, TF-IDF+thesaurus, LSI, LSI+thesaurus를 반복 피드백 조건에서 비교했다. CM-1은 높은 재현율을 얻을 때 정밀도가 크게 희생되는 경향이 있었다. 저자 원고가 명시한 결과:

| 데이터/설정 | P | R | F 또는 기타 |
|---|---:|---:|---|
| CM-1 TF-IDF 운용점 A | 약 0.42 | 0.60보다 약간 높음 | F1 정확값 not found |
| CM-1 TF-IDF 운용점 B | 약 0.20 | 약 0.75 | 위 근사값으로 계산한 F1 약 0.316 |
| CM-1 TF-IDF 저선택성 운용점 | not found | 약 0.85 | selectivity 5~6% |
| CM-1, 피드백 실험 | TF-IDF 최고 0.55, LSI 최고 0.38 | 해당 최고 P의 정확한 R not found | 공통 고정 임계값 F1 not found |
| MODIS TF-IDF | not found | not found | 비제로 필터 조건에서 F2 약 0.20~0.30에서 약 0.60~0.70으로 향상 |
| MODIS TF-IDF+thesaurus | not found | not found | F2 약 0.35~0.40에서 약 0.78~0.86으로 향상 |

출처: https://citeseerx.ist.psu.edu/document?doi=9fd7a66ff0052c80fe82dbe9871c3ba6dcf5ce7f&repid=rep1&type=pdf (4.4절). 해당 연구의 F는 β=2이므로 F1 표와 직접 비교하지 않는다. 저자의 결과는 정답 기반 피드백을 이용하는 실험으로 실사용자의 오판을 자동 반영한 성능과 동일하지 않다.

[실증] Wang 등(2021)은 RETRO의 TF-IDF/VSM에서 시작하고 대상 간 텍스트 관계를 보강하는 IR_CRT를 연구했다. EasyClinic, CM1, Pine, GANNT, iTrust에 대한 PR 곡선과 MAP를 제시했으며 동일 재현율에서 비교한 정밀도 개선을 보고했다. GANNT의 MAP는 0.57(기본 VSM)→0.59(IR_CRT)이다. EasyClinic 설정별 IR_CRT MAP는 그림 6에서 약 0.6324~0.660으로 보고되었다. EasyClinic의 고정 VSM MAP 및 CM1의 정확한 절대 MAP는 이번 그림 접근에서 not found. Fig. 7의 그림을 읽지 못했으므로 보간해서 숫자를 만들지 않았다. https://doi.org/10.1631/FITEE.2000126 ; https://www.fitee.zjujournals.com/en/article/doi/10.1631/FITEE.2000126

[한계] BlueJ 실험은 분석가 행태를 보기 위해 미리 여러 정밀도·재현율 수준의 후보 RTM을 만들었다. 따라서 위 23개 링크 데이터의 TF-IDF/LSI 기본선으로 이 실험의 초기 P/R을 인용하는 것은 잘못이다. 시험 링크에 대해 현대 독립 재현 연구가 동일 데이터와 고정 버전을 사용한 절대 F1 비교는 이번 조사에서 not found. https://users.csc.calpoly.edu/~dekhtyar/publications/RE2010.pdf

### 5.2 요구→코드: CoEST의 실험별 버전

Tobias Hey, Fei Chen, Sebastian Weigelt, Walter F. Tichy (2021), IEEE International Conference on Software Maintenance and Evolution (ICSME), Improving Traceability Link Recovery Using Fine-grained Requirements-to-Code Relations, https://doi.org/10.1109/ICSME52107.2021.00008 ; https://publikationen.bibliothek.kit.edu/1000140404/134392428 (Tables I–II). 아래는 그 연구의 선택 데이터이며 다른 연구 버전과 혼합하지 않았다.

| 데이터 | use case→대상 | 요구 수 | 대상 수 | 정답 수 | 모든 쌍 제안 P/F1(논문 Table I 보고값) | 대상 중 정답 연결이 있는 비율 |
|---|---|---:|---:|---:|---|---:|
| eTour | Java 클래스 등 | 58 | 116 | 308 | 0.046 / 0.088 | 0.767 |
| iTrust | Java만, JSP 제외 | 131 | 226 | 286 | 0.010 / 0.020 | 0.385 |
| SMOS | Java 클래스 등 | 67 | 100 | 1044 | 0.159 / 0.274 | 0.684 |
| eAnci | Java 클래스 등 | 139 | 55 | 567 | 0.074 / 0.137 | 1.000 |

주의: SMOS의 표 보고 P=0.159, F1=0.274는 표의 67×100 및 1044로 단순 재계산한 P≈0.156, F1≈0.270과 다르다. 논문 원보고값을 표시했고 정확한 평가 공간 차이의 원인은 not found. eAnci 또한 보고 버전에 따라 139 또는 140개 요구가 등장한다. 데이터 파일·필터를 고정하지 않은 비교는 금지한다.

| 데이터 | FTLR 기본 P/R/F1/MAP | + UCT + MC + CD P/R/F1/MAP |
|---|---|---|
| eTour | .287/.455/.352/.330 | .405/.565/.472/.471 |
| iTrust | .151/.297/.200/.227 | .180/.322/.231/.258 |
| SMOS | .417/.140/.209/.398 | .451/.288/.352/.442 |
| eAnci | .215/.125/.158/.142 | .294/.220/.252/.150 |
| 데이터별 F1 산술 평균 | .230 | .327 |

출처: Hey 등(2021), Table II, https://publikationen.bibliothek.kit.edu/1000140404/134392428 . UCT=use case template structure, MC=method comments, CD=call dependencies. p=0.0278(논문에서 사용한 paired t-test)로 세 특징 결합의 개선을 보고했으나 CD 단독의 평균 F1은 .229로 기본 .230보다 낮았다. 따라서 호출관계를 넣으면 무조건 향상한다고 할 수 없다. FTLR는 고전 순수 TF-IDF VSM이 아니라 세분화된 요구–코드 관계 및 임베딩을 쓰는 방법이다.

### 5.3 고전 VSM/LSI의 코드 링크 직접 기본선: TAROT

Hui Gao, Hongyu Kuang, Kexin Sun, Xiaoxing Ma, Alexander Egyed, Patrick Mäder, Guoping Rong, Dong Shao, He Zhang (2022), Using Consensual Biterms from Text Structures of Requirements and Code to Improve IR-Based Traceability Recovery, ASE ’22, article 114. https://doi.org/10.1145/3551349.3556948 ; https://d-nb.info/1362599573/34 ; 재현 자료 https://github.com/huiAlex/TAROT .

TAROT은 요구 텍스트와 코드 텍스트에 공통되는 두 단어 조합(biterm)을 이용해 원문 코퍼스 및 IR 점수를 보강한다. Table 1의 iTrust는 34개 평가 요구, 실행 클래스 137개, 정답 255개이며 메서드 추적을 클래스 수준으로 집계했다. GanttProject는 16개 요구, 실행 클래스 124개, 정답 315개. 이 숫자는 §5.2의 iTrust와 다르다.

| 데이터(ASE 2022 Table 1) | 평가 요구/실행 클래스/RTM 링크 | 링크 유형의 성격 |
|---|---|---|
| iTrust | 34 / 137 / 255 | use case→클래스 |
| GanttProject | 16 / 124 / 315 | use case→클래스 |
| Maven | 36 / 82 / 151 | 이슈→변경 클래스 기반 |
| Pig | 87 / 289 / 547 | 이슈→변경 클래스 기반 |
| Infinispan | 232 / 319 / 1116 | 이슈→변경 클래스 기반 |
| Seam2 | 189 / 150 / 463 | 이슈→변경 클래스 기반 |
| Drools | 183 / 248 / 841 | 이슈→변경 클래스 기반 |
| Derby | 390 / 611 / 2315 | 이슈→변경 클래스 기반 |
| Groovy | 104 / 100 / 180 | 이슈→변경 클래스 기반 |

출처 https://d-nb.info/1362599573/34 (Table 1, §4.1). 이슈–변경 클래스는 확정된 규범적 요구를 해당 클래스가 만족한다는 관계와 구분한다.

| 데이터 | 순수 VSM MAP | TAROT+VSM MAP | 순수 LSI MAP | TAROT+LSI MAP |
|---|---:|---:|---:|---:|
| iTrust | .5843 | .6212 | .5917 | .6150 |
| GanttProject | .4979 | .5409 | .5172 | .5525 |

출처: https://d-nb.info/1362599573/34 (Table 2, 원표 백분율을 0~1로 변환). iTrust에서 baseline 대비 MAP 상승은 VSM +3.78%p, LSI +2.33%p(계산). 연구는 여러 모델·데이터의 평균 향상도 보고하지만 개별 순위가 개선되는 것이 운영에서 높은 precision을 보장하지 않는다. 예컨대 iTrust의 LSI 비교 p=0.06이므로 통상 α=.05에서는 유의하지 않다(원표 비교의 F-measure 검정). 이 자료의 MAP를 다른 연구의 F1과 비교해 승자를 정할 수 없다.

### 5.4 2024 재현 연구: 작은 데이터셋 및 큰 데이터셋에서 다르게 나타나는 결과

Bangchao Wang, Zhiyuan Zou, Hongyan Wan, Yuanbang Li, Yang Deng, Xingfu Li (2024), An empirical study on the state-of-the-art methods for requirement-to-code traceability link recovery, Journal of King Saud University – Computer and Information Sciences 36, 102118. https://doi.org/10.1016/j.jksuci.2024.102118 ; 공개 HTML https://link.springer.com/article/10.1016/j.jksuci.2024.102118

13개 데이터셋에서 6개 방법 계열을 재현 비교했다. Appendix B와 본문은 평가 샘플 공간 및 기존 방법의 편차를 보여 준다. 다음은 Appendix B.2에 명시된 전체 공간 및 정답 수이다.

| 데이터 | 쌍 공간 | 정답 링크 수 | 양성 비율(논문) |
|---|---:|---:|---:|
| iTrust | 14950 | 314 | 2.100% |
| eTour | 6728 | 309 | 4.592% |
| SMOS | 6633 | 1044 | 15.739% |
| eAnci | 7700 | 567 | 7.364% |
| Lynx | 26820 | 507 | 1.890% |
| Pooka | 26820 | 1053 | 3.926% |
| SIP | 145222 | 871 | 0.600% |

Appendix의 집계는 개별 재현 실험의 정확한 전처리·분할과 반드시 동일하지 않다. Albergate/EasyClinic 등의 이 실험 버전 원천/대상/링크 수 및 순수 VSM/LSI의 전 셀 점수는 이번 접근에서 not found. 표 11~13의 개별 HTML 표 요청이 실패해 본문에 명시된 결과를 옮겼다.

| CoEST | IR 계열 본문 최고 F1 | 선택 임계값(보고된 경우) | 지도학습 RF+SMOTE 본문 보고 F1 |
|---|---|---|---:|
| Albergate | CRT+LSI .3780 | .08 | .3584 |
| EasyClinic | CRT+VSM .5763 | .06 | not found |
| SMOS | CRT+VSM .3406 | .31 | .8146 |
| eTour | FTLR .3520 | not found | not found |
| iTrust | TAROT+LSI .5125 | .03 | .5558 |
| eAnci | not found | not found | .7515 |

출처: https://link.springer.com/article/10.1016/j.jksuci.2024.102118 §4.5.1–2. CRT=close relations between target artifacts, TAROT=consensual biterms, FTLR=fine-grained traceability link recovery, RF=Random Forest, SMOTE=합성 소수 클래스 과표본화. Albergate는 논문의 상세 본문이 CRT+LSI라고 쓰지만 절 요약은 CRT+LDA라고 쓰는 불일치가 있다. 개별 표를 재확인하지 못했으므로 이 표에서는 본문과 일치시켰으며 어느 것이 맞는지는 not found. 지도학습 행은 동일한 무라벨 전체 공간 비교가 아니다. 임계값 최대 F1은 테스트 정답을 보고 선택했다면 배치 전의 성능 보장이 아니라 낙관적 상한에 가까운 비교다.

| 큰 데이터 | 본문에서 보고한 최고 IR 방법 | F1 |
|---|---|---:|
| Derby | Conpos+LSI | .1000 |
| Pig | Conpos+LSI | .1670 |
| Seam2 | Conpos+LSI | .0861 |
| Drools | TAROT+VSM | .1670 |
| Groovy | TAROT+LSI | .3814 |
| Infinispan | TAROT+LSI | .2881 |
| Maven | TAROT+LSI | .3110 |

출처: 동일 논문 §4.6. 지도학습의 프로젝트별 전 수치, 신뢰구간, 교차 프로젝트 일반화 표는 not found. 임계값 0.05~0.14는 해당 연구의 선택된 모델/데이터에 대한 분석 제안이지 우리 검색 점수에 그대로 쓸 공통 기준은 아니다. 이 논문 자체도 클래스 균형화 효과가 모델별로 다르고, 작은 데이터에서 동사 공통 여부로 필터링하는 Conpos가 실제 양성을 제거할 수 있다고 분석했다. https://link.springer.com/article/10.1016/j.jksuci.2024.102118

### 5.5 2025 REFSQ: 고전 기본선과 현대 RAG 및 재현 실패

Hey, Fuchß, Keim, Koziolek (2025), REFSQ 31st, LNCS, 381–397, https://doi.org/10.1007/978-3-031-88531-0_27 ; 본문 https://publikationen.bibliothek.kit.edu/1000178589/156854596 (Tables 1,3 및 §4); 패키지 https://github.com/ardoco/Replication-Package-REFSQ25_Requirements-TLR-via-RAG ; https://zenodo.org/records/14779458 .

| 데이터 | 원천→대상 | 원천 수 | 대상 수 | 링크 수 | VSM F1/F2 | LSI F1/F2 | IR-only F1/F2 | GPT-4o CoT F1/F2 |
|---|---|---:|---:|---:|---|---|---|---|
| CCHIT | 요구→규제 코드 | 116 | 1064 | 587 | .190/.259 | .186/.203 | .175/.164 | .200/.158 |
| CM1-NASA | 상위→하위 요구 | 22 | 53 | 45 | .429/.451 | .374/.413 | .436/.541 | .519/.565 |
| Dronology | 상위→하위 요구 | 99 | 211 | 220 | .519/.552 | .487/.503 | .497/.600 | .575/.620 |
| GANNT | 상위→하위 요구 | 17 | 69 | 68 | .344/.374 | .326/.387 | .544/.544 | .574/.556 |
| MODIS | 상위→하위 요구 | 19 | 49 | 41 | .333/.273 | .292/.307 | .188/.229 | .255/.197 |
| WARC | 상위→하위 요구 | 63 | 89 | 136 | .221/.303 | .165/.207 | .485/.590 | .584/.616 |
| 산술 평균 | — | — | — | — | .339/.369 | .305/.337 | .387/.445 | .451/.452 |

출처: https://publikationen.bibliothek.kit.edu/1000178589/156854596 , Table 1 및 3. VSM 및 LSI의 각 데이터 최적화 조건과 새 데이터 운영 임계값이 같은 것은 아니다. IR-only는 임베딩 후보 검색만 하는 실험 기준이며 순수 VSM이 아니다. CoT=chain-of-thought 프롬프트 유형의 명칭이다.

논문은 검색 결과에서 후보 네 개(k=4)를 사용했다. README의 CCHIT 설정 예는 text-embedding-3-large와 mock classifier를 사용한 retrieval-only 형태이며 TP=92, FP=372, FN=495, P=.1983, R=.1567, F1=.1751이다. https://github.com/ardoco/Replication-Package-REFSQ25_Requirements-TLR-via-RAG . 후보 464개를 검토해 정답 92개에 도달한다는 결과이고, 587개 전 정답을 회수한 결과가 아니다.

[논쟁/한계] 논문은 비교 대상 WQI, S2Trace, Task-CLS, Task-RANK 등의 이전 방법을 직접 재현하지 못하여 발표 수치를 인용했다. F2에서 Task-CLS는 CM1에 .605로 RAG 최선 .580보다 높았으며, 평균 F2 향상의 Wilcoxon signed-rank 검정은 유의하지 않았다. MODIS에서는 순수 VSM이 더 나았다. 자료의 정답과 코드가 공개된 것과 독립 재현 성공은 구분해야 한다. https://publikationen.bibliothek.kit.edu/1000178589/156854596

### 5.6 최근 추가 근거와 외삽의 한계

Dominik Fuchß, Tobias Hey, Jan Keim, Haoyu Liu, Niklas Ewald, Tobias Thirolf, Anne Koziolek (2025), ICSE, 1396–1408, LiSSA: Toward Generic Traceability Link Recovery Through Retrieval-Augmented Generation, https://doi.org/10.1109/ICSE55347.2025.00186 ; https://ardoco.de/c/icse25 ; https://github.com/ArDoCo/Replication-Package-ICSE25_LiSSA-Toward-Generic-Traceability-Link-Recovery-through-RAG . 요구–코드, 문서–코드, 아키텍처 문서–모델이라는 서로 다른 과제를 비교하였고, 코드 관련 과제에서 성능 향상을 보고했지만 실용 수준에 도달하기 위한 추가 연구가 필요하다고 명시했다. 아키텍처 문서–모델은 요구–설계와 완전히 동일한 문제가 아니다. 패키지에는 Req2Code 및 SAD 결과 Excel과 유의성 검정 자료가 존재한다. 이번 조사에서는 Excel 전 셀과 해당 데이터 링크 개수를 재실행하거나 확인하지 못했으므로 정밀한 수치 비교 not found.

2026년 Information and Software Technology 193, 108045, Synergistic enhancement of requirement-to-code traceability: A framework combining large language model based data augmentation and an advanced encoder. https://doi.org/10.1016/j.infsof.2026.108045 ; https://www.sciencedirect.com/science/article/pii/S0950584926000340 . 출판사 초록은 데이터 증강과 인코더를 통한 교차 프로젝트 성능 향상을 보고한다. 그러나 이번 접근에서 원문의 프로젝트별 절대 수치, 학습/평가 분리 규칙 및 저자 목록을 충분히 확인하지 못했으므로 not found로 남긴다. 우리 도메인에 대한 외부 검증의 근거로 채택하지 않는다.

Tobias Hey, Julian Frattini (2026), How Requirements Quality Makes (or Breaks) Traceability Link Recovery, arXiv:2606.11834 (프리프린트), https://arxiv.org/abs/2606.11834 . 2개 데이터셋에서 189개 use case의 28종 품질 결함을 주석하고 5종 복원 접근을 실험한 결과, 일부 결함은 성능에 불리하지만 구현 상세를 포함하는 등 일부 결함은 오히려 복원 성능에 유리할 수 있다고 보고했다. 따라서 '추적 검색이 잘 되는 문서'와 '좋은 요구사항'은 동일하지 않을 수 있다. 정식 출판 및 개별 결함 효과 크기의 충분한 확인은 not found.

## 6. 분석가 피드백과 독립 링크 판정

### 6.1 Rocchio 관련성 피드백

[확립] Manning 등(2008), ch. 9, https://nlp.stanford.edu/IR-book/information-retrieval-book.html ; Hayes 등(2006), https://doi.org/10.1109/TSE.2006.3 .

표준 centroid 방식의 Rocchio:

$$
q' = \alpha q + \frac{\beta}{|D_+|}\sum_{d\in D_+}v_d
-\frac{\gamma}{|D_-|}\sum_{d\in D_-}v_d.
$$

q=기존 질의 벡터, q'=갱신 벡터, D_+=독립적으로 관련 판정된 문서 집합, D_-=독립적으로 비관련 판정된 문서 집합, v_d=문서 벡터, α·β·γ=비음수 가중치. 한 집합이 비면 해당 항을 0으로 하고 비음수 VSM에서 음수 성분을 0으로 자를지 정한다. RETRO 구현의 변형과 상기 표준식의 구체적 계수가 반드시 같은 것은 아니다.

[제안] 미확인 후보는 음성 피드백에 사용하지 않는다. 높은 점수만 자동 양성으로 간주하는 pseudo-relevance feedback은 초기 오탐을 증폭할 수 있으므로 운영 기본선에서는 끈다. 용어집·확정 라벨만 사용한 피드백과 무피드백을 비교한다. 피드백 실험에서는 첫 순위와 갱신 순위를 각각 보존한다.

### 6.2 사람이 판정하면 충분하다는 주장은 성립하지 않는다

Cuddeback, Dekhtyar, Hayes (2010), Automated Requirements Traceability: The Study of Human Analysts, IEEE RE, https://doi.org/10.1109/RE.2010.35 ; https://users.csc.calpoly.edu/~dekhtyar/publications/RE2010.pdf . 두 대학 26명(논문 표본; 학위논문의 표본과 구분), 32개 요구·17개 시스템 시험·23개 검증 링크. 초기 품질이 낮은 후보 행렬은 큰 개선을 보였지만 높은 초기 정확도의 행렬은 사람이 올바른 링크를 제거하거나 잘못된 링크를 추가하여 악화될 수 있었다. 결과는 P=R 부근으로 이동하는 경향을 관찰했다. P=R은 TP가 0이 아닐 경우 제안 링크 수와 정답 링크 수가 같은 상태이지 정답 집합 자체가 일치하는 상태가 아니다.

Alex Dekhtyar, Olga Dekhtyar, Jeff Holden, Jane Huffman Hayes, David Cuddeback, Wei-Keat Kong (2011), On Human Analyst Performance in Assisted Requirements Tracing: Statistical Analysis, IEEE RE, 111–120. https://doi.org/10.1109/RE.2011.6051649 ; https://selab.netlab.uky.edu/homepage/publications/RE2011-human-analyst.pdf . 12개월간 두 장소, 세 추적 과정에 대한 분석에서 초기 P/R이 정확도 변화의 가장 강력한 예측 인자로 나타났다. Table VI의 조정 R²는 ΔP=.454, ΔR=.444, ΔF2=.288, 각 p=.0001. 초기 P/R의 최종 R 및 최종 F2 설명력은 낮았으며 이는 좋은 초기 후보가 항상 좋은 최종 결과를 보장하지 않는다는 주의의 근거다. 이 표는 학생 및 당시 환경의 결과이므로 AI 에이전트 자체검토 성능으로 외삽하지 않는다.

[제안] 작성자(creator), 검색기(generator), 독립 검증자(reviewer), 최종 채택자(approver)를 분리한다. 같은 사람이 최종 채택자로 참여하는 것은 허용하되 그 사람이 직접 작성한 대상 변경의 독립 검증을 생략하지 않는다. 두 LLM 세션이 같은 원문을 읽고 같은 점수를 내는 것만으로 독립적인 증거 두 개로 계산하지 않는다. 작성자가 승인 토큰이나 확정 그래프 쓰기 권한을 가지지 않게 하는 것은 애플리케이션/DB 권한 제어 규칙으로 구현한다.

| 유형 | 승격에 필요한 실질 근거(우리 계약) | 승격에 불충분 |
|---|---|---|
| 요구→설계 | 요구 조항·수치·조건을 설계 책임/인터페이스/불변식에 대응시키고 버전이 같은 공식 결정 또는 설계 조각 증거 | 제목 일치, 단순 용어 공존 |
| 요구→코드 | 소스 스팬/심볼·commit hash와 요구 조항 대응, 확인된 설계 배정 및 실제 함수/호출/데이터 경로 또는 직접 행위 검토 | 동일 커밋에서 수정, 파일명 일치, 같은 주석 |
| 요구→시험 | 시험 정의의 입력/행동/기대 결과/단언이 요구의 조건 및 값과 대응 | 같은 모듈을 실행, coverage만 증가 |
| 시험→실행 | 정확한 시험 ID·버전·실행 환경·대상 commit·로그·종료 결과 | 최신 빌드가 성공했다는 말 |
| 시험 실행→채택 근거 | 판정 기준에 맞는 결과, 결과 파일 해시, 독립 검토, 대상 버전 일치 | 시험이 한번 통과했다는 사실만으로 모든 요구 만족 |

시험 실패여도 요구를 점검하도록 구성된 시험 정의에는 유효한 verifiedBy 링크가 있을 수 있다. 실패 여부는 실행 판정에 기록한다. 반대로 통과한 테스트가 검증 기준을 충분히 점검하지 않으면 요구 만족의 증거가 아니다. 설계·코드·시험 관계의 완전성을 분리하라는 근거: NASA SWE-047, https://swehb.nasa.gov/pages/viewpage.action?pageId=16456171 .

## 7. 실패 조건: 클래스 불균형, 불완전 정답, 누출, 교차 프로젝트 전이

### 7.1 불균형

위 CoEST 데이터의 낮은 양성 비율은 전체 쌍 정확도의 위험을 보여 준다. 불균형에서는 PR 곡선 및 실제 양성율을 보고한다. https://doi.org/10.1371/journal.pone.0118432 ; https://doi.org/10.1016/j.jksuci.2024.102118

[제안] 학습에서 음성 다운샘플링, 클래스 가중치, SMOTE는 각각 독립 팔로 비교한다. SMOTE는 학습 fold 내부에서만 실행한다. 평가 집합은 원래의 클래스 비율을 유지한다. 과표본화 전후의 확률은 서로 다를 수 있으므로 실제 평가 환경의 별도 보정이 필요하다. 관련 공식 문서: https://imbalanced-learn.org/0.14/common_pitfalls.html . 링크가 없는 것으로 보이는 미확인 쌍을 전부 음성으로 취급하는 기본선은 명시적으로 noisy-negative 실험으로만 격리한다.

### 7.2 불완전 gold standard

Hey 등(2021, Table I) 및 Hey 등(2025, Table 1)은 낮은 artifact coverage가 미구현 또는 불완전 문서, 혹은 불완전 정답지를 반영할 수 있다고 지적했다. https://publikationen.bibliothek.kit.edu/1000140404/134392428 ; https://publikationen.bibliothek.kit.edu/1000178589/156854596

Buckley, Voorhees (2004), Retrieval Evaluation with Incomplete Information, ACM SIGIR, https://www.nist.gov/publications/retrieval-evaluation-incomplete-information : 기존 IR 지표가 상당히 불완전한 관련성 판정에 강건하지 않음을 실험으로 보이고 더 강건한 측정법을 제시했다. 링크 정답을 모두 알 수 있다고 가정한 결과의 한계를 우리 평가에 반영한다.

[제안] G+ 확정 양성, G− 명시 기각 음성, G? 미판정으로 나눈다. S 후보에서 a=|S∩G+|, b=|S∩G−|, u=|S∩G?|라 하면 검토된 후보 정밀도는 a/(a+b), 미판정률 u/(a+b+u), 전체 후보의 가능한 실제 정밀도 하한/상한은 a/(a+b+u), (a+u)/(a+b+u)이다(기존 판정이 옳고 미판정의 진위만 불명인 경우). 분모 0은 NA. 알려진 정답 재현율 |S∩G+|/|G+|은 전체 실제 정답 재현율의 보편적인 하한도 상한도 아니다. 미확인 양성이 S 안팎 어디에 분포하는지 모르기 때문이다. 랭킹 평가에서는 후보 풀에 여러 모델의 상위 결과와 무작위/낮은 점수 쌍을 섞어 판정하고, 평가 정답이 업데이트될 때 버전과 이전 성능을 함께 보존한다. 미판정 전부 음성 가정의 기존 지표와 위 판정 기반 수치를 병기한다.

### 7.3 교차 프로젝트 전이와 leakage

[논쟁/한계] 한 프로젝트 안에서 링크 쌍을 무작위로 나눠 train/test 하면 같은 요구와 코드가 학습/시험 양쪽에 반복 등장할 수 있다. 평가가 답하려는 질문이 새 프로젝트 또는 미래 요구라면 이 방식은 해당 질문에 답하지 못한다. 일반 누출 통제 근거 https://scikit-learn.org/stable/common_pitfalls.html ; TLR 비교에서 IR과 ML 검증 표본의 차이 https://doi.org/10.1016/j.jksuci.2024.102118 .

우리 시스템은 에이전트가 동일한 요구·설계·코드 주석을 복제해서 쓰는 구조이므로 다음을 특히 차단해야 한다(제안).

| 누출 통로 | 방지 |
|---|---|
| 명시 trace ID/정답 파일 | 복원 실험 입력에서 숨긴 링크를 노출하는 요구 ID·주석·RTM·역간선·생성된 검색 캐시 제거. 생산 운용에서 합법적으로 이용할 ID 기반 경로는 별도 조건 |
| 시간 누출 | 요구 수정·코드 구현·시험 결과가 미래에 생겼다면 예측 스냅샷에 포함 금지 |
| 그래프 경로 누출 | 삭제한 간선의 inverse, 복사본, materialized path, derived triple, 증거 문서 및 벡터 인덱스에 정답이 남지 않도록 함 |
| 동일 변경군 누출 | 요구·결정·설계·코드·시험의 동일 작업/버전 계보를 그룹으로 묶어 분할 |
| 중복 | 템플릿·거의 같은 문장·코드 복제는 그룹화하거나 중복 제거; 분리 전 점검 |
| 하이퍼파라미터 | 모델, 차원, top-k, 임계값, 필드 가중치를 validation만 보고 결정 |
| 학습 전처리 | 지도학습의 어휘/정규화/PCA/feature selection/SMOTE를 train 내부에서 fit; 시험 쌍은 transform만 |
| 무지도 인덱스 | 실제 복원 시점에 대상 코퍼스 전체가 제공되는 것은 정당한 transductive retrieval 조건일 수 있다. 라벨·미래 자료를 쓰는 것과 구분하고 비교 팔에서 동일하게 적용 |
| 사전학습/LLM | 공개 CoEST 정답 또는 소스를 모델이 과거에 보았는지 확인하기 어려움. 내부 시간 고정 자료에서 별도 측정; 정확한 학습 오염 범위 not found |

교차 프로젝트 프로토콜은 leave-one-project-out, 신규 모듈 holdout, 과거→미래 시계열 holdout을 각각 별도 평가한다. 기존 라벨을 일부 활용하는 in-project supervised 결과와 zero-shot IR을 동일한 학습 비용이라고 간주하지 않는다. 우리 한국어–영어 혼용 개발관리 그래프에 대한 교차 프로젝트 수치, 필요한 최소 라벨 개수, 안전한 공통 임계값은 not found.

### 7.4 유사성이 정당성의 증거가 되지 않는 대표 조건

- 같은 용어를 쓰는 반대 요구, 권한의 허용/금지, 상·하한과 단위, 시간/순서 제약.
- 코드가 공통 유틸리티에 의존해 있지만 해당 요구의 책임을 어디에서 이행하는지 불명.
- 설계가 계획을 설명할 뿐 구현되지 않았거나, 이전 버전의 코드에만 대응.
- 테스트가 관련 API를 호출하지만 필요한 assert가 없거나 mock으로 실제 조건을 대체함.
- 후보 간선이 다른 후보 간선의 경로를 통해 자기 자신을 뒷받침하는 순환.
- 자동 생성 에이전트가 요구에서 동일 어휘를 가져와 설계·코드·시험 명칭에 반복했지만 의미는 불일치.

위는 우리 도메인에서의 실패 가설 및 검증 사례다. 단순 IR의 어휘 의존 근거는 Antoniol 등(2002) https://doi.org/10.1109/TSE.2002.1041053 ; Wang 등(2021) https://doi.org/10.1631/FITEE.2000126 ; 요구 품질과 복원 성능의 불일치에 대한 최근 예비 연구 https://arxiv.org/abs/2606.11834 .

## 8. 우리 그래프를 위한 오프라인 복원 벤치마크

이 절 전체는 구현 권고이며 내부 성능의 관측 결과가 아니다. 문헌은 방법의 근거이고 수치 목표는 우리의 계약으로만 설정한다.

### 8.1 데이터와 세 가지 평가 체계

| 벤치마크 | 목적 | 정답 및 분할 |
|---|---|---|
| B0 외부 공개 | IR·지표 구현 검증 | MODIS/CM1(정확한 버전 선택), EasyClinic UC→TC, eTour/SMOS/iTrust 코드. 버전, 크기, SHA, 파일 목록, 라벨 목록 공개 |
| B1 내부 은닉 | 기존 확정 링크 복원 능력 | 동결한 버전의 독립 확인 링크를 일부 은닉. 원문·코드·시험은 남기되 정답 노출/파생 간선 제거. 링크 유형별·작업군별·무작위와 저유사성/긴 경로 strata |
| B2 내부 실제 누락 | 현재 운영의 검토 부담 및 정답지 결함 측정 | 미확인 후보 풀을 독립 판정하고 낮은 순위 및 무작위 표본도 조사; 미확인률과 새로 발견한 양성 기록 |
| B3 시간·프로젝트 전이 | 미래/새 모듈의 실용 성능 | 과거 승인 스냅샷으로 학습, 이후 스냅샷의 요구–대상 링크 평가; leave-one-subsystem-out, 프로젝트별 결과 |

B1의 인공 삭제는 실제 누락과 같은 분포라는 보장이 없다. B2가 실제 누락 검증이고 B1은 통제된 복원 시험이다. 정답을 단순히 기존 그래프에서 복사하는 것만으로 독립 판정을 대신하지 않는다. 공통 benchmark 철학 및 공개 평가 자료: https://doi.org/10.1016/j.jksuci.2024.102118 ; https://github.com/ardoco/Replication-Package-REFSQ25_Requirements-TLR-via-RAG ; 불완전 평가 근거 https://www.nist.gov/publications/retrieval-evaluation-incomplete-information .

### 8.2 실험 팔과 비용

| 팔 | 방법 | 비교 목적 |
|---|---|---|
| A0 | 무작위 랭킹(고정 seed) 및 모든 쌍/전부 기각 | 무정보 기본선과 불균형 점검 |
| A1 | 원문 TF-IDF/VSM | 투명하고 재현 가능한 최소 기본선 |
| A2 | LSI | 잠재 의미 투영의 추가 가치 |
| A3 | VSM+용어집/필드/biterm 확장 | 도메인 정규화 효과 |
| A4 | A3+확정 구조 경로의 재순위 | 실제 구조 증거의 추가 효과 |
| A5 | 로지스틱 회귀/RF | 검토 라벨을 사용할 때의 성능·비용 |
| A6 | 임베딩/LLM 재순위 또는 RAG | 더 높은 비용과 변동성을 감수할 가치가 있는지 |
| A7 | A4/A5/A6에 독립 판정 게이트 | 전체 확정 품질 및 노동 비용 |

동일 스냅샷·후보 공간·판정 풀·분할로 비교한다. 초기 제안 top-k={1,3,5,10,20}, 후보 수 또는 검토 시간의 공통 예산 B를 적용하고 별도의 threshold sweep 및 PR curve를 기록한다. k는 논문에서 검증한 보편적 기준이 아니며 운영 평가에서 결정한다. 모든 방법에서 top-k는 요구당 k인지, 전체 k인지 명시한다. 2024 연구의 global top-200 결과를 요구당 top-200으로 해석하지 않는다. https://doi.org/10.1016/j.jksuci.2024.102118

통제된 B1에서는 요구별 AP·R@k 및 micro P/R/F1을 관계 유형별로 보고한다. 독립 판정 후 확정 집합에 대해서도 같은 정답의 P/R/F1을 구한다. 실제 운영 B2에서는 미확인률과 검토된 후보 정밀도를 함께 공개한다. 위험도가 높은 요구사항, 짧은 요구, 구현 상세 없는 요구, 희귀 용어, 간접 호출, 코드와 같은 어휘를 쓰는 오답, 변경 후 stale 링크를 별도 strata로 보고한다.

비용 지표(제안):

$$
Y_{review}=N_{confirmed\ true}/N_{reviewed},\quad
C_{true}=T_{review}/N_{confirmed\ true},\quad
Load=N_{reviewed}/N_{queries}.
$$

N_confirmed true=독립 기준에 의해 참으로 검증된 승격 수, N_reviewed=검토한 후보 수, T_review=실제 검토 시간(분), N_queries=검토 대상 요구 수. Y_review와 Load는 비율 또는 건/요구, C_true는 분/확정 참 링크. 분모 0은 NA. 검색 실행시간, 인덱싱 시간, 메모리, LLM 호출·토큰 비용도 별도 기록한다. 성능 차이는 동일 질의/작업군의 paired 비교로 추정하고 그룹 단위 bootstrap 등의 구간을 산출하며 분할·seed·사전 등록된 검정·표본 크기를 기록한다. 실제 우리 프로젝트의 표본 크기·필요 반복 수·비용 허용치는 not found.

### 8.3 평가 계약(예시)

도입 초기에는 수치 목표를 무리하게 논문 평균으로 정하지 않는다. 다음은 안전 불변식 및 실험 판정 규칙(제안)이다.

- 확정된 정답 링크를 숨겼을 때 검색기는 해당 링크를 최대한 적은 후보 수로 회수해야 한다. 비교의 주지표는 고정 B에서 R@k/micro recall과 검토 비용, MAP는 보조 지표.
- 기존 확정 링크를 파괴하지 않는다. 후보 그래프의 어느 트리플도 확정 경로 질의에 섞이지 않는지 테스트한다.
- 후보 점수만으로 승격되는 사례=0, 작성자 본인의 승격 승인=0, 근거 없거나 버전 불일치한 승격=0은 구조적 필수조건이다(실측 수치가 아니라 사전 계약). 위반 시 성능과 무관하게 실패.
- 새 후보 누락률 및 오류율은 테스트 정답으로 측정하며 0건 관측은 실제 위험 0의 증명이 아님을 명시한다.
- 방법 채택은 A1 대비 B1/B2/B3의 paired 성능과 검토 비용, 위험 링크 성능을 보고 최종 사람이 판정한다. 적절한 비열등 마진·최소 표본·통계 임계값은 실제 운영 비용과 표본을 보고 사전 합의한다.

## 9. 후보 간선 대기열과 그래프 구현안

### 9.1 이름 그래프 및 권한

[확립] W3C RDF 데이터셋의 이름 그래프, SPARQL의 GRAPH 및 property path는 명시된 그래프와 관계를 대상으로 질의할 수 있다. W3C SPARQL 1.1 Query Language (2013), §9 및 §13, https://www.w3.org/TR/sparql11-query/ ; W3C PROV-O (2013), https://www.w3.org/TR/prov-o/ ; W3C SHACL (2017), https://www.w3.org/TR/shacl/ . SHACL은 데이터의 형태/제약을 검사하지만 그 자체로 요구사항의 실제 구현을 증명하거나 쓰기 권한을 통제하지는 않는다.

[제안] 아래 그래프명을 논리적 용도 예로 한다. 물리 구현은 현행 그래프에 맞춰 조정한다.

| 그래프 | 내용 | 쓰기 권한 |
|---|---|---|
| g:schema | TBox/RBox 타입 및 관계 의미, 허용 방향, 버전 계약, shapes | 스키마 관리자 |
| g:artifacts | 버전별 요구·결정·설계 조각·체크리스트·코드·시험 정의 | 기록 동기화기 |
| g:evidence | commit, 소스 스팬, 테스트 실행·로그, 독립 근거·PROV | 증거 수집기, 변경 불가 이력 |
| g:candidates | 후보 assertion 노드, 특징/점수, 후보 상태 | 복원기·대기열 서비스 |
| g:adjudication | 독립 리뷰 및 사람의 채택/기각/보류 이력 | 권한이 부여된 판정 서비스 |
| g:confirmed | 현재 확정된 버전 간 관계만 | 승격 게이트 단독 |
| g:history | superseded/stale/rejected 판정, 시점별 유효 기간 | 감사 전용 기록 서비스 |

후보를 만들 때 (r, implementedBy, c)라는 실제 triple을 후보 그래프에 그대로 넣어 union default graph나 추론기가 확정 사실로 오인하지 않게 한다. 대신 LinkCandidate라는 명시적 노드를 만들어 관계 의미를 proposal 필드로 저장한다. 모든 운영 확인 질의는 명시적으로 g:confirmed에서 읽으며, 후보 그래프와의 union 및 추론 스코프를 차단한다.

### 9.2 후보 스키마 및 증거 템플릿

아래는 예시 TriG이며 실제 ID가 아니다. 관계 네임스페이스는 프로젝트 스키마에 맞춰 확정한다. PROV-O의 Entity/Activity/Agent를 재사용하는 배경은 https://www.w3.org/TR/prov-o/ .

```trig
@prefix ex: <urn:trace:> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
ex:candidates {
  ex:candidate-001 a ex:LinkCandidate, prov:Entity ;
    ex:source ex:R-012-v3 ;
    ex:target ex:CodeUnit-17-v8 ;
    ex:proposedRelation ex:implementedBy ;
    ex:snapshot ex:snapshot-20261129 ;
    ex:sourceHash "example-source-hash" ;
    ex:targetHash "example-target-hash" ;
    ex:retriever ex:tfidf-v1 ;
    ex:score "0.72"^^xsd:decimal ;
    ex:rank "3"^^xsd:integer ;
    ex:status ex:Proposed ;
    prov:wasGeneratedBy ex:recovery-run-001 .
}
```

score/rank 등은 가상 예시이며 .72라는 값은 승격 기준이 아니다. 실제 hash에는 검증 가능한 원문·commit·빌드·실행 데이터 식별자를 사용한다.

대기열 필수 필드(제안): candidateId, sourceId+version+hash, targetId+version+hash, relationType, snapshotId, modelId/configHash, feature contributions, rank, generatorId, generatedAt, evidenceRefs(근거마다 type, 위치, 버전, 작성자, 출처 계보), reviewerId, reviewVerdict, reasonCode, missingEvidence, decisionId, adjudicationTimestamp, supersedes. 생성 시 근거가 없는 경우 evidenceRefs 빈 목록은 허용하지만 승격에 필요한 증거가 비어 있으면 fail-closed.

약한 에이전트에게 줄 기계적 작업 템플릿:

```text
후보 ID:
원천 요구 ID@버전/조항:
대상 유형 및 ID@버전/스팬:
관계 유형:
검색 점수/순위(참고용):
근거 1 (원문 위치, 해시, 관련 조항):
근거 2 (독립 경로 또는 행위 결과):
반대 증거/미충족 조건:
필수 항목의 빈칸:
판정 제안: SUPPORTS / CONTRADICTS / INSUFFICIENT
작성자/검토자 식별:
```

빈칸은 not found/INSUFFICIENT로 채우고 없는 자료를 발명하지 않는다. 에이전트는 판정 제안을 반환할 수 있지만 채택을 직접 확정하지 않는다.

### 9.3 상태 전이 및 승인 불변식

PROPOSED → EVIDENCE_PENDING → REVIEW_READY → REVIEWED → CONFIRMED / REJECTED / DEFERRED. 어느 상태에서든 대상 버전 불일치 시 STALE. 기존 확정은 새 버전에서 자동 상속하지 않고 검증 계약에 따른 재판정 또는 유효성이 증명된 새 assertion을 발행한다. REJECTED 및 DEFERRED도 근거와 판정 버전 보존.

승격 함수(제안):

$$
Promote(c)=TypeOK(c)\land VersionOK(c)\land ProvenanceOK(c)
\land Corroborated(c)\land Independent(c)\land Adopted(c).
$$

TypeOK=스키마가 허용한 원천/대상/관계 및 필수 필드 충족; VersionOK=원천·대상·근거 hash가 스냅샷과 일치; ProvenanceOK=근거의 원본·생성 활동·책임자와 재조회 위치가 추적 가능; Corroborated=검색 출력 이외의 실질 증거가 있고 관계 유형별 검증 규칙 충족; Independent=작성자와 검토자 분리 및 자기 증거 순환 부재; Adopted=권한 있는 최종 승인 활동이 정확한 후보 버전에 존재. 모두 참이어야 한다. similarity와 model confidence는 이 식의 승인 항이 아니다. 독립적인 실질 근거가 여러 종류 필요할지는 관계 유형 및 위험도별 계약으로 정하며, 서로 복제된 근거는 한 종류로 계산한다. 관련 근거: https://doi.org/10.1109/RE.2010.35 ; https://swehb.nasa.gov/pages/viewpage.action?pageId=16456171 ; https://www.w3.org/TR/prov-o/

승격은 transaction 내에서 버전 재검사, 독립 판정·권한 검사, 확정 간선 쓰기, 판정 이력 저장, 후보 상태 갱신을 원자적으로 처리하도록 설계한다. 중복 승격의 멱등 키는 (sourceVersion, relationType, targetVersion, snapshot/policyVersion). SHACL의 minCount, class, datatype, nodeKind 및 SPARQL constraint로 필수 필드와 관계 타입을 검사할 수 있다. 실제 권한·작성자 분리·TOCTOU 검사는 서비스 권한/트랜잭션에서 처리한다. https://www.w3.org/TR/shacl/

### 9.4 그래프 경로 질의와 드리프트 탐지

[제안] 확정 설계 경로와 확정 구현 경로가 존재하더라도 요구–코드 직접 관계를 자동 승격하지 않는다. 부분 기여, 공통 구현, 다대다 관계의 의미 차이가 있기 때문이다. 경로를 직접적인 요구–코드 후보의 **검토 증거**로 사용할 수 있으며, 공식적인 경로 존재 여부는 별도의 derived view로 반환한다.

```sparql
PREFIX ex: <urn:trace:>
SELECT DISTINCT ?r ?design ?code WHERE {
  GRAPH ex:confirmed {
    ?r ex:specifiedByDesign ?design .
    ?design ex:realizedBy ?code .
  }
  FILTER NOT EXISTS {
    GRAPH ex:confirmed { ?r ex:implementedBy ?code }
  }
}
```

위는 스키마가 동일 스냅샷의 버전 노드로 구성된 경우의 예시다. 여러 스냅샷을 한 그래프에 저장하면 snapshot 조건을 명시적으로 추가해야 한다. 이 질의 결과는 누락 확정이 아니라 가능한 연결의 검토 대상이다. GRAPH/property path와 FILTER NOT EXISTS의 명세: https://www.w3.org/TR/sparql11-query/

필수 개발 이벤트마다 이전/현재 스냅샷의 확정 간선을 비교한다. 변경한 요구의 근거가 만료되면 영향 후보로 표시하고 해당 변경이 설계/코드/시험에 반영됐는지 확인한다. 검색 시 문자열이 바뀌었더라도 불변 ID와 버전 계보로 연결한다. 반대로 동일한 ID의 새 버전에 기존 승격을 무조건 복사하지 않는다.

커버리지 지표(제안):

$$
Coverage_t=\frac{|\{r\in R_{app,t}:\exists a, (r,t,a)\in E_{confirmed,current}\}|}{|R_{app,t}|}.
$$

R_app,t=관계 t가 필요한 현재 승인 요구의 집합; E_confirmed,current=현재 유효한 확정 간선 집합. 분모 0은 NA. 이는 적어도 한 연결이 있는 요구의 비율이지 요구의 모든 조항이 완성된 비율이 아니다. 별도의 clause coverage를 정의한다. 각 요구 조항 u에 필요한 사실/검증 항목 집합 F_u를 독립적으로 등록하고, 현재 근거로 확인된 항목 F'_u에 대해 fact completeness(u)=|F'_u∩F_u|/|F_u|. 미지의 사실을 모두 안다는 주장은 하지 않는다. F_u가 빈 경우 NA. 문서 글자 수나 검색 점수로 완전성을 대신하지 않는다.

## 10. 운영 절차와 남은 검증

1. 사용자의 채팅 원문은 원본으로 보존하고 독립적으로 명확한 행위·조건·수치·검증 기준을 갖는 승인 요구사항으로 정제한다. 원문–요구 추적은 작성 근거로 기록한다.
2. 설계·결정·체크리스트·코드·시험의 버전 및 링크를 작업 과정에서 생성하여 그래프에 동기화한다. 명시적으로 증거가 있는 링크는 정규 검증을 거치고, 사후 복원만 기다리지 않는다.
3. 누락/드리프트 스캔은 확정 관계의 부재나 버전 변경을 찾아 질의를 생성한다. 후보 생성기는 읽기 전용 확정 스냅샷을 사용한다.
4. VSM/LSI 및 필요시 보강·지도학습이 후보를 정렬하고 검색 근거를 저장한다. 독립 에이전트가 원문 위치, 구조, 행위 근거를 수집하고 반대 증거를 조사한다.
5. 사람은 최종 검토에서 후보의 링크 의미 및 증거를 보고 채택/기각/보류한다. 같은 문서의 반복 읽기, LLM의 높은 confidence 등은 단독 승격 근거로 인정하지 않는다.
6. 채택 후에만 확정 그래프 갱신. 버전이 바뀌면 재검토. 확정 그래프에 대한 coverage 및 작업 영향 경로를 재계산한다.
7. 독립 벤치마크에서 후보 성능과 최종 확정 성능을 모두 측정하며, 실패 원인을 분리한다: 정답 누락, 후보 생성 누락, 잘못된 관계, 버전 불일치, 근거 부족, 검토자 오판, 승인 정책 위반.

실제 개발관리 시스템의 데이터 건수, 확정 링크 수, 한국어 IR 점수, 기존 그래프의 라벨 정확도, 실제 사람-에이전트 독립 검토 시간, 위험 유형별 허용 FP/FN, 교차 프로젝트 성능, 정확한 적정 k 및 threshold는 not found. 본 보고서에는 직접 수행한 모델 재현 실험이나 사용자 저장소에 대한 구현 변경은 없다.

## 11. 최종 권고 ↔ 출처 매핑

| 우리 적용 권고 | 근거의 성격 및 출처 URL |
|---|---|
| 후보 생성과 확정/검증을 분리; 유사도로 자동 승격 금지 | 고전 RETRO의 후보 판정 분리 및 분석가 연구: https://digitalcommons.calpoly.edu/csse_fac/97/ ; https://doi.org/10.1109/RE.2010.35 |
| 관계별 버전 고정, 양방향 추적, 요구→설계→코드·시험 경로 관리 | NASA 추적성 지침: https://swehb.nasa.gov/pages/viewpage.action?pageId=16456171 ; https://swehb.nasa.gov/pages/viewpage.action?pageId=44040528 |
| TF-IDF/VSM 먼저, LSI 비교; 코드/시험/설계는 각기 별도 검색 | 고전 수학 및 실증: https://nlp.stanford.edu/IR-book/information-retrieval-book.html ; https://doi.org/10.1109/TSE.2006.3 ; https://doi.org/10.1631/FITEE.2000126 |
| 용어집·필드 분해·코드 의존의 재순위화를 ablation으로 평가 | FTLR 및 TAROT: https://publikationen.bibliothek.kit.edu/1000140404/134392428 ; https://doi.org/10.1145/3551349.3556948 ; https://zenodo.org/records/7867846 |
| 지도학습은 확정/기각 라벨에만 학습하고 분리된 평가; RF/로지스틱 회귀 비교 | 2024 재현: https://doi.org/10.1016/j.jksuci.2024.102118 ; 누출 방지: https://scikit-learn.org/stable/common_pitfalls.html ; https://imbalanced-learn.org/0.14/common_pitfalls.html |
| P/R/F1/MAP/R@k, 작업 예산과 실제 양성율 동시 보고 | IR 평가: https://nlp.stanford.edu/IR-book/information-retrieval-book.html ; 불균형: https://doi.org/10.1371/journal.pone.0118432 |
| 미확인 링크를 음성 정답으로 단정하지 말고 후보 풀을 독립 재판정 | 불완전 relevance 평가: https://www.nist.gov/publications/retrieval-evaluation-incomplete-information ; 낮은 artifact coverage: https://publikationen.bibliothek.kit.edu/1000140404/134392428 ; https://publikationen.bibliothek.kit.edu/1000178589/156854596 |
| 동일 프로젝트 랜덤 분할과 미래/신규 모듈/교차 프로젝트 결과 분리 | 누출 방지 일반 원리: https://scikit-learn.org/stable/common_pitfalls.html ; 실험 조건 차이: https://doi.org/10.1016/j.jksuci.2024.102118 |
| 사람이 검토하는 최종 결과도 측정; 작성자≠검토자 및 최종 채택 게이트 | 인간 오판 실증: https://doi.org/10.1109/RE.2010.35 ; https://doi.org/10.1109/RE.2011.6051649 ; 독립 역할 분리는 우리 계약 |
| 오프라인 인공 은닉과 실제 누락 검토를 병행; 외부 벤치마크 버전·코드·설정 보존 | 공개 재현 연구: https://doi.org/10.1016/j.jksuci.2024.102118 ; https://github.com/ardoco/Replication-Package-REFSQ25_Requirements-TLR-via-RAG |
| RAG/LLM은 선택적 보조 후보 분류기이며 고전 기본선을 제거하지 않음 | 평균 향상 및 실패/비유의성: https://publikationen.bibliothek.kit.edu/1000178589/156854596 ; https://doi.org/10.1109/ICSE55347.2025.00186 |
| 후보·근거·판정·확정 그래프를 분리하고 그래프 질의·형상 검증·권한 게이트로 강제 | W3C 규격 기반 우리 구현 제안: https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ |
| 검증 가능한 요구 조항과 알려진 사실 목록 기준으로 완전성을 측정, 길이/유사도와 분리 | 요구 추적 및 시험의 관계: https://swehb.nasa.gov/pages/viewpage.action?pageId=16456171 ; 요구 품질과 검색 성능의 차이(2026 프리프린트): https://arxiv.org/abs/2606.11834 ; 구체 지표는 우리 제안 |
