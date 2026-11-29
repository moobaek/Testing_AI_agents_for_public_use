---
id: R002-webgpt
question_id: R002
domain: requirements-engineering
source: webgpt
title: 암묵 요구와 빠진 질문 찾기
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #2 — 알려진 사실을 빠뜨리는 문제와 아직 결정되지 않은 문제를 구분해 약한 에이전트도 질문을 보충할 수 있게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R002 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R002 연구 보고서 — 암묵지와 놓친 상황을 드러내는 고전적 요구사항 도출 및 그래프 기반 미지사항 관리

조사 기준일: 2026-11-29. 대상: 소규모 AI 에이전트 중심 개발 관리 시스템. 딥리서치 도구를 사용하지 않고 일반 웹 검색 및 원문 열람으로 조사하였다.

## 0. 결론 및 적용 범위

**결론: 모든 요구사항을 한 사람이 미리 알고 있다는 전제를 버려야 한다.** 도출 과정은 이미 존재하는 지식을 옮기는 작업인 동시에, 서로 다른 출처를 대조하고 새로운 요구를 공동으로 형성하는 작업이다. Ferrari, Spoletini, Debnath(2022)는 모의 고객과 분석가의 인터뷰 및 경쟁 앱 조사를 통해 이를 실증했다. Arora, Sabetzadeh, Briand(2019)는 도메인 모델이 요구사항의 누락에 대한 단서를 제공하지만 외적 완전성을 절대적으로 판정할 수 없다고 설명한다. https://link.springer.com/article/10.1007/s00766-022-00383-7 ; https://link.springer.com/article/10.1007/s10664-019-09693-x

우리 시스템에서는 다음 원칙을 채택할 것을 제안한다. 이는 본 보고서의 설계 제안이며, 기존 시스템에서 검증된 기능이라는 뜻이 아니다.

1. 발화 원문을 보존하되 발화 자체를 승인된 요구사항으로 취급하지 않는다.
2. 자유 서술 → 주제별 누락 탐색 → 실제 작업 재현 → 예외 시나리오 → 도메인 모델 차이 검사 순으로 도출하되 반복 가능하게 한다.
3. 누락을 발견하면 즉시 인간에게 묻지 말고 승인된 기록·용어집·코드·시험·이전 결정에서 먼저 증거를 찾는다. 단, 현행 코드의 행동은 원하는 행동을 입증하지 않는다.
4. 이미 정해진 사실이 문서에 빠졌는지, 사실 자체가 아직 확인되지 않았는지, 아예 결정되지 않은 선택인지 구분한다.
5. 발견된 미지사항은 그래프 노드가 되고, 질문·출처·영향 범위·해결 책임·보류 사유·승인 기록을 연결한다.
6. 마지막 인간 검토에는 해결할 가치가 높은 진짜 결정, 출처 충돌 및 중요한 미해결 위험만 올린다. 제작 에이전트는 자기 산출물을 채택 판정하지 않는다.

근거: IREB의 도출 및 출처 관리 지침 https://www.gasq.org/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf ; NASA 요구사항 검증 체크리스트 및 TBD/TBR 관리 https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; W3C RDF 검증 https://www.w3.org/TR/shacl/ ; 그래프 질의 https://www.w3.org/TR/sparql11-query/ . 특정 AI 다중 에이전트 구현의 효능 자체는 not found.

### 0.1 가정과 증거 등급

- 의사결정권자는 인간 한 명이며, 업무 지식의 유일한 소유자는 아니다. 운영 사용자, 인터페이스 계약, 장애 기록, 외부 규범 및 기존 승인 자료를 별도 출처로 취급할 수 있다고 가정한다.
- 기존 온톨로지의 TBox/RBox/ABox 및 용도별 named graph 구조를 유지한다. 이하 클래스·관계 이름과 알고리즘은 확정된 저장소 스키마가 아니라 제안이다.
- 도출은 요구의 발견·명료화·공동 형성이고, 승인·설계 선택·구현·검증·채택과는 별도의 활동이다.
- [확립/규범]은 공식 표준·정의 또는 명확한 논리적 구분, [실증]은 연구에서 실제 관측한 결과, [실무]는 전문 지침 및 방법, [조건부/논쟁]은 일반화 제한 또는 상반된 결과, [제안]은 우리 시스템에 맞춘 규칙이다.
- 문헌에 있는 수치와 본 보고서의 예시 수치를 구분한다. 본 보고서의 비율·질문 예산·정렬 식은 별도 표시가 없으면 현장 추정값이 아니다.

### 0.2 시드 문헌 접근 확인

| 시드 | 확인 결과 | 사용 범위 |
|---|---|---|
| IREB CPRE Elicitation syllabus 3.2 | 지정 주소 직접 열기는 로그인으로 리디렉션. 검색 색인에는 3.1절 내용이 나타남. IREB 저자의 공식 핸드북 v2.1 공개 배포본을 별도 열람 | 기법 정의와 실무 절차; syllabus 3.2 전체 원문 직접 검증은 not found |
| Burnay 등(2014), Information Systems | ScienceDirect 직접 열기 403. 공동저자 사이트에서 논문 PDF 원문 확인, 표 2·5 및 연구 절차 확인 | ETM과 표본 수, 자발적 공개 성향 |
| Arora 등(2019), Empirical Software Engineering | 출판사 오픈액세스 본문 열람 | 도메인 모델 누락 단서, 내적·외적 완전성, 민감도 |

원래 URL: https://cockpit.ireb.org/media/pages/downloads/cpre-requirements-elicitation-syllabus/a411224bf5-1733311665/cpre_elicitation_syllabus_en_3.2.pdf ; https://www.sciencedirect.com/science/article/pii/S0306437914000908 ; https://link.springer.com/article/10.1007/s10664-019-09693-x

대체 원문: https://www.gasq.org/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf ; https://ivanjureta.com/wp-content/uploads/2021/08/What-stakeholders-will-or-will-not-say.pdf

PDF 본문 텍스트는 열람하였으나 웹의 페이지 이미지 확인 요청은 캐시 오류로 실패하였다. 따라서 그림의 눈대중 판독값은 정량 결론에 사용하지 않았다. 일부 유료 논문은 출판사 초록까지만 확인했으며 해당 위치에 표시한다. 이번 조사는 체계적 문헌고찰(PRISMA)이나 메타분석이 아니다.

## 1. 정의: 무엇을 발견하고 무엇을 결정하는가

### 1.1 고전적 정의와 우리 시스템의 운영 정의

IREB CPRE 온라인 용어집의 요구사항 도출 정의는 가용 출처에서 요구사항을 찾고 포착하고 통합하며, 필요하면 재구성 또는 생성하는 과정이라는 취지다. https://cpre.ireb.org/en/downloads-and-resources/glossary . Ferrari, Spoletini, Gnesi(2016), Requirements Engineering, DOI 10.1007/s00766-016-0249-3의 연구에서 암묵지는 고객이 보유하지만 분석가에게 전달하지 않는 지식으로 정의된다. https://iris.cnr.it/retrieve/38ee790c-9c4e-4758-9aae-6c87ab3bde7f/prod_353983-doc_114973.pdf

Burnay, Jureta, Faulkner(2014), Information Systems 46:61–81은 주제가 질문 없이 자발적으로 공유되는지와 질문을 해야 공유될지를 구별한다. 여기서 implicit은 해당 정보의 중요도가 낮다는 뜻이 아니라 자발적으로 말하지 않는 성향이다. https://doi.org/10.1016/j.is.2014.05.006

| 개념 | 정의 또는 운영 판정 | 예시 | 등급 및 근거 |
|---|---|---|---|
| 암묵지(tacit knowledge) | 특정 출처가 가지고 있으나 분석 과정에서 아직 전달하지 않은 지식. 숙련 행동에서 드러나는 판단 단서도 포함하도록 운영 | 실패한 시험은 채택 전에 다시 확인한다는 실제 습관 | [실증/제안] https://doi.org/10.1007/s00766-016-0249-3 ; https://ieeexplore.ieee.org/abstract/document/31053/authors |
| 암묵적 요구(implicit requirement) | 적용되는 기대·제약이 아직 명시되지 않은 상태. 발화에 전제된 뜻이 반드시 확정 요구라는 의미는 아님 | '다시 실행'이 기존 결과 덮어쓰기를 금지한다는 뜻인지 확인 필요 | [실무/제안] https://doi.org/10.1016/j.is.2014.05.006 ; https://www.gasq.org/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf |
| 미발견 요구(undiscovered requirement) | 현재 도출 결과에 나타나지 않은 필요 또는 제약의 후보. 전체 집합은 관측 불가능 | 처음에는 아무도 생각하지 않은 교차 작업 충돌 | [제안] 보편 표준의 동일 명칭·분모 정의는 not found. 근거 https://link.springer.com/article/10.1007/s10664-019-09693-x |
| 미명세 요구(unspecified requirement) | 기존에 있어야 할 요구 문장 전체의 누락 | 동기화 실패 후 재처리 규칙 자체가 없음 | [실증] https://link.springer.com/article/10.1007/s10664-019-09693-x |
| 불충분 명세(under-specified requirement) | 요구는 존재하지만 세부 조건·제약·대상 등이 빠짐 | 재시도한다는 규칙에 횟수·중단 조건·재시도 대상이 없음 | [실증] https://link.springer.com/article/10.1007/s10664-019-09693-x |
| 미결정 사항(undecided matter) | 권한 있는 출처도 아직 원하는 정책이나 값을 확정하지 못한 선택 | 동기화 재시도 최대 횟수를 새로 선택해야 함 | [제안] NASA TBD/TBR 참고 https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 이해관계자(stakeholder) | 시스템 또는 개발 결과에 이해관계가 있는 사람·조직·역할. 실제로 대표되는 범위는 식별·확인해야 함 | 소유자, 실행자, 검토자, 유지보수자, 외부 계약 관리자 | [실무] https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://discovery.ucl.ac.uk/id/eprint/744/ |

중요: 암묵지의 존재 여부는 관찰자 관점에 상대적이다. 사람이 명확히 기억하지 못할 수도 있고 아직 아무도 결정하지 않았을 수도 있다. 기록이 없다는 이유로 둘을 동일시하지 않는다. 특히 새로운 정책의 창출을 기존 사실의 복원으로 표기하면 출처가 왜곡된다. https://link.springer.com/article/10.1007/s00766-022-00383-7

### 1.2 내적 완전성과 외적 완전성

Arora 등(2019)의 구별: 내적 완전성은 명세 자체를 기준으로 한 완결성이고, 외적 완전성은 관련 외부 출처를 기준으로 필요한 정보가 명세에 포함되었는지의 문제다. 외적 완전성은 모든 관련 출처가 식별되었는지 자체를 알 수 없으므로 절대적인 보장이 불가능하다. https://link.springer.com/article/10.1007/s10664-019-09693-x

[제안] 다음 세 가지 판정은 서로 대체하지 못한다.

- 구조 완전성: 정의된 슬롯, 그래프 연결 및 상태 기록이 모두 있는가?
- 근거 완전성: 확인 가능한 알려진 사실과 승인된 결정이 해당 요구·설계에 반영되었는가?
- 탐색 충분성: 정해진 역할·상황·기법을 실제로 조사했으며, 남은 위험을 표시했는가?

모두 통과해도 미발견 세계 전체에 대한 완전성은 입증하지 않는다. '100% complete' 대신 '범위 S, 기준판 v, 알려진 사실 x/y 반영, 중요 미해결 z건'을 표시한다.

### 1.3 이해관계자 커버리지: 사람 수가 아니라 역할×상황×출처

Sharp, Finkelstein, Galal(1999), DEXA Workshop pp.387–391은 이해관계자 식별 자체가 별도의 문제임을 다루고 식별 접근을 제안한다. https://discovery.ucl.ac.uk/id/eprint/744/ . IREB 핸드북은 직접 영향, 상위 조직의 간접 영향, 더 넓은 환경의 이해관계자 등을 구분하는 동심원 모델과 우선순위 설정을 소개한다. https://www.gasq.org/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf . NASA SEH 4.1은 이해관계자와 사용 시나리오 식별을 요구 정의의 출발점으로 둔다. https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/

[제안] 사람 한 명이 여러 역할을 겸해도 그래프에서 역할을 별도로 만들며, AI 페르소나가 생성한 답을 실제 전문가의 증언으로 세지 않는다.

| 역할/관점 | 대표 출처 후보 | 확인할 질문 |
|---|---|---|
| 요청자·제품 소유자 | 원 발화, 채택 결정, 목표 문서 | 해결할 문제, 성공 조건, 제외 범위 |
| 실제 개발·운영 사용자 | 과거 실행 기록, 실제 작업 재현, 장애 티켓 | 우회 절차, 중단·재개·반복 작업 |
| 독립 검토자 | 검토 결과, 반려 사유, 판정 계약 | 무엇이 불충분한 증거인가 |
| 코드/데이터 관리자 | 스키마, 저장소 계약, 버전 이력 | 권한, 원본성, 동기화, 복구 |
| 인터페이스 상대 시스템 담당 | API 계약, 실제 응답, 호환성 테스트 | 재시도, 순서, 버전, 오류 |
| 보안·감사·규범 관점 | 권한 정책, 규정 원문, 감사 요구 | 금지 행동, 예외 승인, 보존 의무 |
| 영향을 받으나 말할 기회가 없는 역할 | 인접 업무·수신자·유지보수자 인터뷰 또는 자료 | 전가되는 비용·위험, 인수 조건 |

각 출처의 권한, 직접성, 유효 버전 및 확인 시간을 적는다. 외부 규범이나 기술 문서는 이해관계자 개인이 아니라 별도의 증거 출처이다.

## 2. 측정: 분모가 없는 완전성·포화도 주장 금지

### 2.1 포화도 원 연구

Hennink, Kaiser, Marconi(2017), Qualitative Health Research 27(4), 논문 Code Saturation Versus Meaning Saturation에서 25개 심층 인터뷰를 분석했다. 주제 코드의 범위를 발견하는 데 9개 인터뷰, 의미를 충분히 이해하는 데 16–24개 인터뷰가 필요했다. 이것은 해당 질적 보건 연구에서 나온 결과이며 소프트웨어 요구사항 도출의 필요한 인터뷰 수가 아니다. https://escholarship.org/uc/item/2q0136v7 ; https://doi.org/10.1177/1049732316665344

Guest, Namey, Chen(2020), PLOS ONE 15(5):e0232076은 서로 다른 기존 인터뷰 데이터셋 3개에 부트스트랩 분석을 수행하여 새 정보 비율을 보고하는 방법을 제안했다. 연구에서 시험한 base size는 4, 5, 6개 인터뷰, run length는 2, 3개 인터뷰이며, 제시한 새 정보 임계값은 0% 또는 5% 이하이다. 이 임계값은 확률적 보장이 아니다. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0232076

논문의 순차 계산을 집합 표기로 나타내면 다음과 같다.

$$
B=\left|\bigcup_{i=1}^{b} C_i\right|,\qquad
N_j=\left|\left(\bigcup_{i=j}^{j+r-1}C_i\right)\setminus\left(\bigcup_{i=1}^{j-1}C_i\right)\right|,\qquad
S_j=100\frac{N_j}{B}.
$$

- $C_i$: i번째 인터뷰에서 코딩된 고유 주제 집합.
- $b$: 최초 기준 인터뷰 수(base size).
- $r$: 후속 연속 인터뷰 수(run length).
- $j$: 후속 창 시작 인덱스($j>b$).
- $B$: 초기 b개 인터뷰에서 확인한 고유 주제 수, 단위 개.
- $N_j$: 이번 창에서 이전에 없었던 고유 주제 수, 단위 개.
- $S_j$: 새 정보 비율(%). 기준 분모 B를 고정한다. B=0이면 계산 불능.
- 논문 예: B=37, N=7이면 약 19%; 다음 창에서 N=4이면 약 11%. 기준 5% 이하에는 모두 미달한다.

출처: 위 논문 Methods, Fig.1–3 및 계산 예시 https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0232076 . 이는 원 방법의 수학적 재표현이며 코드 포화도를 보는 지표이다. 우리 그래프의 의미 포화도는 별도로 측정한다.

### 2.2 우리 시스템에 맞는 지표 명세

아래 식은 [제안]이다. 분모의 스냅숏 버전, 조사 범위, 포함/제외 근거, 마지막 갱신 시간을 함께 저장한다. 분모가 0이면 NA로 표시하고 100%로 만들지 않는다. 집합 크기 |X|의 단위는 개, 비율은 0~1(표시할 때 100을 곱해 %)이다. 근거: 외적 완전성의 상대성 https://link.springer.com/article/10.1007/s10664-019-09693-x ; 포화도 분모 설정 https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0232076 ; NASA 검증 매트릭스 https://www.nasa.gov/reference/system-engineering-handbook-appendix/ .

| 지표 | 산식 | 분자 / 분모와 해석 |
|---|---|---|
| 역할 접촉 커버리지 | $C_R=\lvert R_c\rvert/\lvert R\rvert$ | 유효 증거를 확보한 역할 / 식별된 관련 역할. 인터뷰 요청만 보낸 역할 제외 |
| 역할별 출처 적절성 | $C_A=\lvert R_a\rvert/\lvert R\rvert$ | 권한·전문성을 확인한 출처로 커버된 역할 / 관련 역할. 에이전트 추정만으로 충족 불가 |
| 상황 커버리지 | $C_X=\lvert X_c\rvert/\lvert X\rvert$ | 실제 검토한 역할×시나리오×상태 셀 / 사전에 적용 가능하다고 판정한 셀. 적용 불가 N/A는 근거와 함께 분모에서 제외 |
| 주제 탐색률 | $C_T=\lvert T_c\rvert/\lvert T\rvert$ | 근거 확인 또는 실제 질문이 수행된 주제 / 현재 적용 가능한 주제. 답이 불명이어도 탐색 수행은 인정 |
| 주제 해결률 | $C_{TR}=\lvert T_r\rvert/\lvert T\rvert$ | 적절한 증거로 확인 또는 권한 있는 결정으로 해결한 주제 / 적용 주제 |
| 알려진 사실 기록 완전성 | $C_K=\lvert K_w\rvert/\lvert K\rvert$ | 현재 승인된 사실 중 적절한 요구·설계 조각에 기록 또는 유효한 참조로 연결된 사실 / 해당 범위의 독립적으로 열거된 승인 사실 |
| 필수 슬롯 채움률 | $C_F=\lvert F_v\rvert/\lvert F\rvert$ | 실제 값·증거·단위 등 적절한 내용을 가진 필수 슬롯 / 적용 가능한 필수 슬롯. TBD 등록 자체는 실제 값 충족이 아님 |
| 검증 경로 커버리지 | $C_V=\lvert V\rvert/\lvert Q\rvert$ | 올바른 버전의 검증 기준과 시험·검사 경로가 존재하는 승인 요구 / 검증 대상 승인 요구. 시험 실행 및 통과율은 별도 |
| 신규 발견 밀도 | $Y=\lvert U_{new}\rvert/h$ | 새로 확인된 중복 제거 중요 정보 수 / 실제 인간 또는 분석가 시간 h(시간). 두 종류 시간을 섞지 않음 |
| 질문 해결 수율 | $Y_q=\lvert U_{resolved}\rvert/n_q$ | 질문으로 해결된 고유 미지사항 수 / 실제로 질문한 횟수. 여러 미지사항을 해결할 수 있어 1 초과 가능 |
| 중요 미해결 수 | $N_H=\lvert\{u\in U_{open}:severity(u)=high\}\rvert$ | 높은 위험의 열린 항목 개수; 비율로 희석하지 않음 |

R은 역할, R_c는 조사된 역할, R_a는 권한을 확인한 출처로 대표되는 역할, X는 적용 셀, X_c는 검토 셀, T는 주제, T_c/T_r는 각각 탐색/해결 주제, K는 기준판에서 열거된 승인 사실, K_w는 기록된 사실, F/F_v는 필수/검증된 슬롯, Q는 승인 요구, V는 검증 경로가 있는 Q의 부분집합, U_new/U_resolved는 신규/해결 미지사항 집합, U_open은 열린 항목이다.

모든 지표의 모수는 현재 발견된 범위이다. 아직 식별되지 않은 역할과 상황은 분모에 포함할 수 없다. 독립 감사에서 추가 발견되면 새 분모 버전을 만들고 과거 수치를 덮어쓰지 않는다.

의미 포화도 대리지표: 새 주제 코드 수와 별도로 기존 주제에 추가된 (조건, 예외, 권한, 경계값, 결과) 원자적 사실 수를 같은 창 방식으로 센다. 예를 들어 '재시도'라는 코드가 반복되어도 취소 중 재시도, 중복 방지, 중간 성공이 새롭게 발견되면 의미 포화되지 않았다. Hennink 등의 개념을 개발에 적용한 것이며 직접 검증된 소프트웨어 포화 공식은 not found.

## 3. 어떤 도출 기법이 실제로 효과가 있는가

### 3.1 주제 지도: 무엇을 묻지 않으면 말하지 않는가

Burnay, Jureta, Faulkner(2014), What stakeholders will or will not say, Information Systems 46:61–81. https://doi.org/10.1016/j.is.2014.05.006 ; 원문 https://ivanjureta.com/wp-content/uploads/2021/08/What-stakeholders-will-or-will-not-say.pdf

[실증] 벨기에·룩셈부르크의 5개 프로젝트에서 주제 30개를 구성했다. 일반 탐색 설문은 초청 100명 중 51명 응답, IT 프로젝트 이해관계자 경험이 없는 11명을 제외한 40명으로 분석했다. 소셜 네트워크라는 특정 영역에서 학부생 204명을 대상으로 별도 설문을 수행했다. 논문에서 ETM은 범주형 응답에 대한 대응분석을 이용해 자발 공유 성향을 시각화한다. 이 실험은 '주제 가이드 사용군이 더 완전한 명세를 만든다'는 무작위 통제 비교가 아니다.

표 5에서 확인한 일부 항목(전체 40명 기준), A=자발 공유한다고 응답, B=명시적 질문이 있어야 공유한다고 응답. 비율은 B/40의 본 보고서 계산이다.

| 원 논문 주제 ID | 주제(요약 번역) | A | B | B/40 |
|---|---|---:|---:|---:|
| I1 | 시스템 사용자 | 36 | 4 | 10% |
| A2 | 시스템이 필요한 이유 | 38 | 2 | 5% |
| A3 | 시스템의 주 목적 | 35 | 5 | 12.5% |
| R1 | 적용 법규 | 12 | 28 | 70% |
| R3 | 관행·전통 | 15 | 25 | 62.5% |
| L2 | 반복 경향 | 9 | 31 | 77.5% |
| L5 | 조직의 역사·변화 | 5 | 35 | 87.5% |
| A5 | 비전·전략 | 13 | 27 | 67.5% |
| C1 | 동료 간 관계 유형 | 7 | 33 | 82.5% |
| C5 | 요청자와 공급자의 관계 | 6 | 34 | 85% |
| G3 | 관련 모니터링 지표 | 16 | 24 | 60% |
| G5 | 조직 특유의 사실 | 4 | 36 | 90% |

출처: 논문 표 2 및 표 5. https://ivanjureta.com/wp-content/uploads/2021/08/What-stakeholders-will-or-will-not-say.pdf

해석: 명시적 질문을 요하는 성향과 실제 위험은 다른 변수다. 법규나 관계처럼 덜 이야기하는 항목을 능동적으로 묻되, 위 표의 수치를 우리 개발 시스템의 질문 성공확률로 이식하지 않는다. 자기보고 설문, 제한된 산업 표본이라는 한계가 있다.

[제안] 기존 ETM의 여섯 범주에서 영감을 받은 우리 주제 가이드. 원 논문의 30개 주제를 전사한 것이 아니라 프로젝트용 재구성이다.

| 범주 | 우리 시스템 질문의 초점 |
|---|---|
| 대상(Items) | 행위자, 객체 ID, 저장 위치, 입력과 결과, 외부 시스템 |
| 규칙(Rules) | 권한, 불변식, 용어, 금지 동작, 규범, 승인 절차 |
| 상황(Localization) | 재실행, 시간·순서, 중단, 동시 실행, 과거 상태 |
| 활동(Activity) | 목표, 기대 효과, 대상 사용자, 실패 정의, 제외 범위 |
| 관계(Connection) | 책임, 요청-처리-승인 경계, 시스템 의존성, 영향 전파 |
| 세부 맥락(Granularity) | 지표 분모, 허용 오차, 특별 사례, 환경, 자료 신뢰도 |

가이드는 필수 주제와 탐색 주제를 구별한다. 가이드에 없는 주제를 입력하는 통로를 마련하고, 실제 도출에서 발견된 신규 범주를 버전 관리한다.

### 3.2 구조화 질문 및 면담 비교

| 저자·연도·발표처 | 비교 및 표본 | 결과 | 한계·원문 |
|---|---|---|---|
| Browne & Rogich, 2001, Journal of Management Information Systems 17(4):223–249 | 새로운 요구 도출 프롬프트 대 5W1H형 대 의미 기반 질문 | 새로운 프롬프트 방식이 요구 수량을 더 많이 도출 | 공식 초록 확인. 정확한 군별 n, 평균 및 효과 크기 not found. https://jmis-web.org/articles/134 ; https://doi.org/10.1080/07421222.2001.11045665 |
| Davis, Dieste, Hickey, Juristo, Moreno, 2006, IEEE RE | 선행 실증 연구의 체계적 검토 | 면담, 특히 구조화된 면담에 유리한 잠정 증거. 카드 분류·순위화·think-aloud는 비교에서 덜 효과적인 경향. 중간 표현물의 유의한 이득은 확인되지 않음 | 많은 원 실험이 재현되지 않았다는 저자 경고. https://doi.org/10.1109/RE.2006.17 ; https://ebse.webspace.durham.ac.uk/ebse-bibliography/effectiveness-of-requirements-elicitation-techniques-empirical-results-derived-from-a-systematic-review/ |
| Rueda, Panach, Distante, 2020, Information and Software Technology 126:106361 | 167명, 4회 실험, 학생 개발팀 단위 배정. 비구조화 면담/JAD(역할 분담)/종이 프로토타입 | 총 요구 수에 차이(p=0.02). 기능 요구(p=0.68), 비기능 요구(p=0.10), 완전성(p=0.17), 품질(p=0.59)은 유의한 차이 미확인. JAD는 중복 감소·기록 시간 증가, 비구조화는 빠르지만 중복이 많음 | 교사 정답 기준, 작은 팀 단위 표본, 낮은 검정력. https://doi.org/10.1016/j.infsof.2020.106361 ; https://www.uv.es/777DB0%2BNCctPQs%3D/Files/Journals/IST_2020Requirements_elicitation.pdf |
| 2023, Information and Software Technology 164:107324, UREM 연구 | GUI 사용성 질문을 의사결정 트리로 안내 vs 비구조화, 22명 및 26명 규모 실험 | 도출 및 사용성 지침 활용 효과 향상, 효율·만족도 감소 미확인 | 출판사 초록 수준. 저자 전체 명단·효과 크기·군별 평균은 not found. 사용성 영역으로 제한. https://doi.org/10.1016/j.infsof.2023.107324 ; 데이터 https://doi.org/10.5281/zenodo.7646554 |

Rueda 등의 표 5·8·9에서 전체 평균 총 요구 수 23.48(표준편차 6.30), 완전성 65.28%(표준편차 19.30), 품질 68.82(표준편차 25.76)로 보고된다. 각 군 평균이 아니라 통합 기술통계이다. 원 연구 완전성은 교사 해답 중 식별된 요구의 비율이고, 품질은 다음과 같은 점수이다.

$$
Completeness=100\frac{M}{N},\quad Quality=100\frac{M+P-W}{N}.
$$

N: 교사 해답의 요구 수. M: 교사 해답과 부합하는 요구 수. P: 교사 해답에는 없으나 적절히 도출된 요구 수. W: 교사 해답에 있지만 부정확하게 도출된 요구 수. 단위 개, 결과 %로 표현한 점수이며 Quality는 반드시 100 이하인 확률이 아니다. 출처: 논문 4절 및 결과 표 https://www.uv.es/777DB0%2BNCctPQs%3D/Files/Journals/IST_2020Requirements_elicitation.pdf .

[조건부] 요구가 더 많이 나온다는 사실과 완전성 또는 정확성이 더 높다는 주장을 분리해야 한다. 위 p값은 귀무가설을 기각하지 못한 결과이지 세 방법의 동등성 입증이 아니다. 초기 검토의 프로토타입 효과 미확인과 2020년 연구의 수량 차이는 모순을 무조건 의미하지 않는다. 측정 대상이 다르다.

### 3.3 모호성, 실제 경험 및 공동 형성

Ferrari, Spoletini, Gnesi(2016), Requirements Engineering, Ambiguity and tacit knowledge in requirements elicitation interviews. 34회 고객-분석가 모의 면담을 분석해 모호성을 불명확성, 여러 해석, 잘못된 해소, 올바른 해소라는 네 유형으로 정리했다. 모호성이 공개적으로 탐색되면 숨은 지식의 발견 단서가 될 수 있음을 사례로 제시했다. 특정 도출률 개선값을 추정한 통제 실험은 아니다. https://doi.org/10.1007/s00766-016-0249-3 ; https://iris.cnr.it/retrieve/38ee790c-9c4e-4758-9aae-6c87ab3bde7f/prod_353983-doc_114973.pdf

Ferrari, Spoletini, Debnath(2022), Requirements Engineering 27:489–519은 학생 분석가 58명을 모집하고 초록에서 분석 대상 30명을 명시한다. 가상 고객 면담과 경쟁 앱 검색 후 요구 목록을 비교하였다. 아래 수치는 원문 서론 및 결과 요약의 범위이며 실제 현업의 확률이 아니다.

| 분석 대상 | 보고된 결과 |
|---|---|
| 면담 후 user story 중 기존 고객 아이디어가 이미 담긴 비율 | 30–38% |
| 기존 아이디어를 구체화하는 story 비율 | 54–63% |
| 완전히 새로운 아이디어 story 비율 | 12–20% (초록의 상한 표현은 21%) |
| 면담 후 새 역할에 대한 보고 범위 | 18–29% |
| 앱 조사로 추가한 story 중 면담 결과와 다른 주제 | 28–42% |

출처 https://link.springer.com/article/10.1007/s00766-022-00383-7 . 각 범위는 연구의 분류와 분석 방식에 따른 보고값이며 별개의 극단을 더해 100%가 되어야 하는 상호배타 단일 표라고 간주하지 않는다. 앱 조사는 새로운 기능을 발상하게 할 수 있으나 기존 고객의 암묵지를 회수했다고 해석하면 안 된다.

우리 사례: 경쟁 제품 또는 에이전트가 '승인 철회' 기능을 떠올렸다면 CandidateRequirement로 등록하고 기원은 proposal로 남긴다. 기존 승인 기록에 철회 절차가 실제로 존재하면 known fact의 누락으로 전환할 수 있다.

### 3.4 관찰·맥락적 탐구(contextual inquiry)

[실무] IREB 핸드북 3.1.2의 구별은 다음과 같이 요약된다. 현장 관찰은 실제 환경에서 간섭하지 않고 관찰하며, 도제 방식(apprenticing)은 전문가에게 일을 배우고, 맥락적 탐구는 실제 업무 환경에서 수행 중인 일을 보며 대화하여 그 의미를 확인한다. 관찰에서 파생한 요구는 검토가 필요하며 초보 분석가가 전문가의 전략을 지나치게 단순화할 위험이 있다. https://www.gasq.org/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf

[실증/사례] 항공 교통 관제의 민족지적 관찰을 요구사항 과정에 통합한 1993년 ISRE 연구는 사회학자와 소프트웨어 엔지니어의 협업, 실제 관제 업무 분석을 프로토타입에 반영하는 과정을 보고했다. 직접적인 면담 대 현장 관찰의 통제군별 정확한 개선율 not found. https://doi.org/10.1109/ISRE.1993.324821 ; https://experts.illinois.edu/en/publications/integrating-ethnography-into-the-requirements-engineering-process/

Klein, Calderwood, MacGregor(1989), IEEE Transactions on Systems, Man, and Cybernetics 19(3):462–472, Critical Decision Method는 실제 사건을 다시 살피면서 전문가가 무엇을 단서로 판단했는지, 어떤 구별·전형성 판단을 했는지 알아내는 방법을 제시한다. https://ieeexplore.ieee.org/abstract/document/31053/authors

[제안] 우리 시스템에서 업무 재현을 관찰하는 방법:

1. 가장 최근의 실제 완료·실패 작업 하나를 골라 원 발화, 명령, 상태 전이, 동기화 기록, 검토 반려 및 재시도 기록을 시간순으로 재생한다.
2. 실제로 행한 것(ObservedBehavior), 당사자가 설명하는 이유(Claim), 앞으로 요구할 것(CandidateRequirement)을 각각 기록한다.
3. 결정 직전에 어떤 증거를 봤는지, 다른 선택지가 무엇이었는지, 무엇이 잘못되면 중단하는지 사건 중심으로 질문한다.
4. 성공 사례만 선택하지 말고 실패·취소·동시 작업·복구 사례를 별도로 탐색한다.
5. 해당 행동의 정상성/적합성은 원 승인 정책 또는 책임 있는 출처가 확인한다. 관찰은 묵시적 제약의 단서이지 규범의 자동 승인이 아니다.

원 방법의 근거: https://ieeexplore.ieee.org/abstract/document/31053/authors ; https://openaccess.city.ac.uk/id/eprint/15203/ ; https://www.gasq.org/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf

### 3.5 시나리오 워크스루: 현장과 회의실 비교

Seyff, Maiden, Karlsen, Lockerbie, Grünbacher, Graf, Ncube(2009), Requirements Engineering 14(2):91–111. Exploring how to use scenarios to discover requirements. 항공기 관리(VANTAGE)와 직장 학습(APOSDLE) 두 프로젝트를 대상으로 비교했다. https://doi.org/10.1007/s00766-009-0077-9 ; 저자 최종 원고 https://openaccess.city.ac.uk/id/eprint/15203/1/REJRE07081125CRO.pdf

| 관측 | 수치 | 분모 및 범위 |
|---|---:|---|
| VANTAGE 회의실 워크스루 | 32, 28, 16, 12건(평균 22건) | 표 3의 서로 다른 시나리오 4개 |
| VANTAGE 현장 워크스루 | 59건 | 표 3의 다른 시나리오 1개 |
| 전체 대체 흐름에서 나온 요구 | 4/147건 | 위 5개 시나리오, 표 3 |
| APOSDLE 회의실 생산성 | 5.8건/시간 | 분석가 및 기록자 참여 시간 |
| APOSDLE 현장 ISN | 8.3건/시간 | 분석가 참여 시간 |
| APOSDLE 현장 CNM | 6.2건/시간 | 분석가 참여 시간 |
| APOSDLE 반복 현장 워크스루 | 약 18% 초과 의미 중복, 80% 초과 신규 | 해당 현장 워크스루에서 나온 요구 |

출처: 표 3 및 논문 §5–7. https://openaccess.city.ac.uk/id/eprint/15203/1/REJRE07081125CRO.pdf

[조건부] 현장에서 새로운 역할과 이전 면담에서 드러나지 않은 정보가 발견되었지만, 두 프로젝트에서 변수 통제가 부족하고 현장 조사가 워크숍 다음에 수행되었다. 따라서 현장 방식이 항상 우월하다는 인과적 효과 크기는 not found. 특히 표 3의 59 대 22는 다른 시나리오 비교라 2.68배 효과라고 발표해서는 안 된다. 대체 흐름 검토가 시간 부족으로 뒤로 밀린 점은 우리에게 직접적인 경고다.

## 4. 예외, 행위자, 인터페이스, 제약, 부정 사례를 찾는 규칙

### 4.1 정상 흐름을 먼저 고정하되 예외 전용 시간을 확보

Maiden, Minocha, Sutcliffe, Manuel(1999), Interacting with Computers 11(6):645–664, CREWS–SAVRE는 정상 시나리오에 generic, permutation, problem exceptions를 넣어 요구사항의 정확성과 누락을 탐색하는 도구를 제안한다. 출판사 초록 및 서지에서 확인했으며 정량적 개선율 not found. https://doi.org/10.1016/S0953-5438(98)00048-4 ; https://academic.oup.com/iwc/article-abstract/11/6/645/768440

[제안] 시나리오 템플릿(원 논문 템플릿 전사 아님):

| 필드 | 기록 규칙 |
|---|---|
| Scenario ID / version | 용어집 URI와 안정적 ID 사용 |
| Goal / scope | 무엇을 달성하는지, 제외 범위 |
| Primary actor / supporting actors | 역할과 실행 주체를 별도로 연결 |
| Trigger / preconditions | 시작 이벤트와 반드시 참인 조건 |
| Initial state | 기준판, 데이터·코드·설계 버전 |
| Normal flow | 순서 있는 원자적 사건과 책임 주체 |
| Alternative flow | 정상 목표를 다른 경로로 달성 |
| Exception flow | 실패·중단·복구·보상, 시작 조건 |
| Postconditions | 성공/실패 후 보장할 상태와 불변식 |
| Observable outputs | 로그, UI, DB, 이벤트, 검증 기준 |
| Unresolved / sources | 열린 항목 및 원 출처, 적용 범위 |

각 단계마다 다음 변형 연산을 적용한다. 일반 예외, 순서 변화 및 문제 영역별 예외를 이용한다는 근거는 CREWS–SAVRE이고, 아래 표는 우리용 구체화다. https://doi.org/10.1016/S0953-5438(98)00048-4 ; NASA 오류 검출 및 복구 체크리스트 https://www.nasa.gov/reference/system-engineering-handbook-appendix/

| 변형 | 질문 | 사례 |
|---|---|---|
| 생략 | 이 단계가 수행되지 않으면? | 테스트 결과 미기록 |
| 중복 | 두 번 수행되면? | 같은 작업의 동기화 중복 |
| 순서 변경 | 먼저/나중에 실행하면? | 코드 갱신 전에 채택 판정 |
| 지연·중단 | 응답이 없거나 중간에 끊기면? | 그래프 기록 도중 연결 끊김 |
| 데이터 변형 | 비어 있음, 경계, 잘못된 단위·ID이면? | 구 버전의 설계 ID, 없는 시험 데이터 |
| 행위자 변경 | 다른 역할이 실행하면? | 제작자가 직접 채택 |
| 환경 변경 | 다른 버전·권한·동시 작업이면? | 두 에이전트가 같은 결정 수정 |
| 후속 영향 | 성공처럼 보이나 일부만 반영되면? | 코드 성공, 그래프 부분 커밋 |
| 금지 사례 | 어떤 상태는 절대 관측되어선 안 되는가? | 실패 시험을 통과로 표시 |
| 복구 불가 | 재실행으로 해결하지 못하면? | 증거 원본 손실 |

모든 조합의 무제한 생성은 하지 않는다. 실제 발생 기록, 시스템 경계, 영향 심각도, 상호작용을 기준으로 선택하고 검토하지 않은 조합을 명시한다. 예외를 정상 흐름 뒤에 자동으로 배치하지 않고 중요한 예외를 별도 검토한다.

### 4.2 목표에 대한 장애물 분석

van Lamsweerde, Letier(2000), IEEE Transactions on Software Engineering 26(10):978–1005, Handling Obstacles in Goal-Oriented Requirements Engineering은 이상화된 목표·환경 가정에 반하는 장애물을 예상하고 대응 요구를 도출하는 방법을 제시한다. https://doi.org/10.1109/32.879820 ; https://research.dial.uclouvain.be/entities/publication/de49727c-3abf-4113-8b8d-8b24334e4f7e

[제안] 그 개념의 단순한 논리 표현(원 논문의 전체 시간 논리 형식을 재현한 것은 아님):

$$
D\land O\models\neg G
$$

D: 명시한 도메인 가정의 논리식 집합, O: 발생 가능한 장애 조건, G: 달성 목표, $\models$: 모든 해당 모델에서 논리적으로 함의함. D와 O 자체의 만족 가능성도 검사해 모순에서 나온 무의미한 함의를 제외한다.

예: 목표 G='검토된 최신 변경만 채택된다'. 장애 O='검토가 끝난 후 대상 커밋이 바뀌었는데 기존 승인을 새 커밋에 적용'. 대응 요구 후보: 승인을 대상 커밋과 설계 기준판에 묶고, 현재 기준판과 불일치하면 무효화. 장애 O가 실제 가능한지 코드·계약·시험으로 확인하며, 불가능하다는 판정에도 근거가 필요하다.

보안 관점의 부정 시나리오는 Sindre, Opdahl(2005), Requirements Engineering 10(1):34–44의 misuse case 접근을 참고한다. 원문 전체는 접근하지 못해 사례 수 또는 효과 비교는 not found. https://doi.org/10.1007/s00766-004-0194-4 ; SEI survivable systems 지침 https://resources.sei.cmu.edu/asset_files/TechnicalNote/2003_004_001_14153.pdf

### 4.3 인터페이스·제약·부정 요구 문장

NASA SEH Appendix C·D·F는 인터페이스·성능·환경·보안·오류 처리·복구·검증 가능성 및 상태 분석을 검토하는 지침을 제공한다. https://www.nasa.gov/reference/system-engineering-handbook-appendix/ . [제안] 각 변경이 가로지르는 인터페이스에 대해 다음 슬롯을 적용한다.

~~~text
InterfaceContract:
  from / to / owner / version
  request_schema / response_schema / identifiers / units
  allowed_states / ordering / concurrency
  error_classes / timeout / retry / idempotency
  authentication / authorization / audit
  partial_failure / compensation / reconciliation
  acceptance_test / evidence / unresolved
~~~

정량 제약은 값만 적지 않고 단위, 비교 연산자, 측정 위치, 시작·끝 시점, 표본 집합, 집계법, 실패 처리, 근거를 함께 적는다. 값이 아직 결정되지 않았으면 TBD를 등록하고 임의 숫자로 채우지 않는다.

요구사항 문장 템플릿(우리 제안):

~~~text
[조건/상태/사건]일 때 [책임 시스템]은 [관측 가능한 행동 또는 제약]을 만족해야 한다.
성공 판정: [관측량] [연산자] [값 및 단위] [측정 범위/집계]
실패 판정: [금지 상태 또는 반례]
출처: [승인 사실/결정 URI 및 버전]
검증: [검증 기준 ID와 시험 유형]
미결: [Unknown ID 또는 없음]
~~~

부정 사례(negative case)는 허용되지 않아야 할 입력·행동·상태의 구체 사례로 사용한다. 실패가 기대되는 테스트도 명시된 결과를 확인하면 테스트 자체는 통과이다. 예: 동일 제작 주체의 승인 시도 → 요청 거절 및 감사 기록 보존. 성공 흐름의 테스트만으로 금지 조건을 검증했다고 볼 수 없다. 이 형식은 본 보고서의 제안이며 NASA 지침의 요구와 검증 분리, 오류 복구 검토를 응용했다. https://www.nasa.gov/reference/system-engineering-handbook-appendix/

## 5. 포화·체크리스트·전문가 부재·질문 남용의 한계

### 5.1 포화의 한계

[실증] Pitts, Browne(2004), Journal of Management Information Systems 21(1):203–226은 실무 분석가 54명의 실험에서 탐색 중단 휴리스틱이 도출 결과와 연관되며 일부 규칙은 더 높은 수량과 완전성을 가져온다고 보고한다. 군별 효과 크기 원문 not found(공식 초록 확인). https://doi.org/10.1080/07421222.2004.11045795 ; https://www.jmis-web.org/articles/775

[조건부] 동일 사람과 같은 종류의 기록만 계속 읽으면 새 주제가 나오지 않을 수 있다. 그러나 아직 질문하지 않은 역할과 상황이 있으면 중단 판정은 부당하다. Hennink의 코드/의미 구별과 Guest의 분모 고정 방식은 이런 문제를 완전히 제거하지 않는다. https://doi.org/10.1177/1049732316665344 ; https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0232076

중단 규칙 [제안]: 범위별 위험을 고려하여 다음을 모두 확인한다.

- 모든 필수 주제·인터페이스·고위험 예외에 확인 또는 명시적인 미해결 상태가 있다.
- 미해결 고위험 사실/정책이 채택을 막는 경우 승인을 금지한다.
- 새로운 출처 유형과 상황을 충분히 조사했는지 독립 검토한다.
- 최근 탐색 창의 새 코드 및 새 의미 정보 비율을 기록한다.
- 인간 질문 예산이 소진되면 '예산 종료'로 표시하지 '포화'로 표시하지 않는다.
- 재개 조건(새 장애, 새 역할, 새 의존성, 정책 버전 변경)을 저장한다.

일반 소프트웨어 개발의 보편적 포화 임계값과 적정 면담 횟수: not found. 사람 한 명을 여러 차례 면담한 것을 독립 표본 여러 명으로 간주하지 않는다.

### 5.2 체크리스트 편향, 오정보와 유도 질문

Appan, Browne(2012), MIS Quarterly 36(1):85–106의 실험은 분석가가 오정보를 주입할 때 사용자가 제공하는 요구의 정확성이 낮아지고 면담 방식이 설문보다 오정보에 더 취약한 결과를 보고했다. https://aisel.aisnet.org/misq/vol36/iss1/8/ ; https://doi.org/10.2307/41410407 . 정확한 효과 크기 및 AI 분석가로의 외적 타당도는 not found.

[제안] 따라서 질문은 세 단계로 한다: 자유 회상 → 중립적인 확인 → 가능한 대안/추천의 제시. 추천이 섞이면 답의 기원이 달라졌음을 기록한다. '기존 승인을 자동 철회해야 하지요?'보다 '승인 이후 대상이 변경된 경우 기존 승인의 상태는 어떻게 되나요? 현행 정책이 있나요?'가 적절하다. 체크리스트에서 마지막에 '이 범주 외에 문제되는 상황이 있는가?'라는 개방형 질문을 허용한다. 답변자가 모른다고 표시하는 것도 합법적인 결과다.

### 5.3 전문성 부재 및 관찰의 실패

IREB는 도메인 초보자가 전문가 행동을 관찰할 때 복잡한 판단 전략을 단순화할 위험을 지적한다. https://www.gasq.org/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf . Seyff 등은 현장에서 관찰자 추론과 문서 확보가 달랐으며 통제되지 않은 변수 때문에 결과를 주의해 해석해야 한다고 밝힌다. https://openaccess.city.ac.uk/id/eprint/15203/1/REJRE07081125CRO.pdf

전문가가 부재하면 우리 시스템에서 (a) 계약·규범·승인된 자료를 대체 근거로 조사, (b) 현재 시스템 행동을 재현, (c) 권한 있는 결정권자에게 위험을 제시, (d) 그래도 알 수 없는 사실은 UnavailableKnowledge로 보존한다. 외부 자료의 유효 조건이 현재 시스템에 맞지 않으면 추정으로만 기록한다. 여러 에이전트가 같은 추정을 반복해도 독립 전문가 증거가 되지 않는다. 전문가 검토를 AI 역할극으로 완전히 대체할 수 있다는 통제 실증은 not found.

### 5.4 과도한 질문

질문 자체의 개수, 문서 길이, 에이전트의 합의율을 목표 지표로 삼지 않는다. Rueda 등의 연구에서 기법별 수량과 기록 시간의 차이가 완전성 차이와 일치하지 않았으며, Appan 등의 실험은 질문 과정 자체가 정보를 왜곡할 가능성을 보여준다. https://doi.org/10.1016/j.infsof.2020.106361 ; https://aisel.aisnet.org/misq/vol36/iss1/8/

[제안] 사람에게 한 번에 보내는 질문은 상위 위험 및 결정 권한을 기준으로 묶는다. 동일 사실을 이미 다른 출처에서 확인했다면 묻지 않는다. 인간이 모르는 질문은 반복하지 말고 적절한 출처로 이관하거나 증거 부족으로 보류한다. 보편적인 최적 질문 수/시간은 not found.

## 6. 그래프 기반 미지사항 원장

### 6.1 왜 단순 텍스트 체크가 아닌 그래프인가

Arora 등(2019)은 세 산업 영역에서 전문가의 UML 클래스 도메인 모델과 자연어 기능 요구를 비교하고, 요구 문장 전체 또는 세부 요소를 무작위로 누락시키는 모의 실험을 수행했다. 도메인 모델 요소가 명세에서 지지되지 않게 되는 정도는 누락 증가와 대체로 선형 관계였고, 전체 요구 누락에 대한 민감도는 세부 누락 대비 4배 이상이었다. 이는 누락 단서를 모델에 보존할 잠재력이지, 분석가가 실제로 찾아낸 누락의 재현율이 아니다. 실제 인간이나 AI의 활용 효과를 측정할 후속 연구가 필요하다. https://link.springer.com/article/10.1007/s10664-019-09693-x

[제안] 도메인 모델 요소 집합 M, 요구 표현이 의미적으로 지지하는 부분집합 supp(R)으로 다음 경보를 정의한다.

$$
U_M=M\setminus supp(R),\qquad D_M=\frac{|U_M|}{|M|}
$$

U_M: 현재 요구에 근거가 연결되지 않은 모델 요소. D_M: 해당 모델 버전의 미지지 요소 비율. supp(R)은 문자열 출현이 아니라 승인된 의미 연결과 요구의 범위를 검사해 계산한다. 개념·속성·관계가 요구가 아닌 용어집이나 외부 문서로 충분히 정의될 수도 있으므로 U_M을 자동 결함으로 확정하지 않는다. 이 식은 논문의 관점을 RDF 그래프에 적용한 프로젝트 제안이다.

W3C OWL 2는 개방세계 해석을 사용하므로 어떤 진술이 그래프에 없다는 것이 그 진술의 거짓을 뜻하지 않는다. SHACL은 주어진 RDF 그래프를 명시 조건에 대조해 검증하는 표준이다. SPARQL의 NOT EXISTS는 지정된 질의 패턴의 부재를 확인할 수 있다. PROV-O는 출처·생성 활동·행위자를 표현하기 위한 어휘를 제공한다. https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/prov-o/

따라서 요구사항의 슬롯이 필수인데 값이 없다는 사실은 닫힌 검증 범위에서 '기록되지 않음'을 판정하는 것이다. 현실에서 그 값이나 요구가 존재하지 않는다는 결론을 내리지 않는다.

### 6.2 원장의 분류 체계

[제안] 미지사항을 다음 유형으로 분리하고 발견 단계의 미분류 상태를 허용한다.

| type | 판정 조건 | 조치 | 닫는 증거 |
|---|---|---|---|
| MissingKnown | 범위·버전이 일치하는 승인 사실/결정이 있는데 필요한 문서에 빠짐 | 약한 에이전트가 근거 기반 보완 | 원 출처 링크 + 기록 검증 |
| KnownUnverified | 실제 사실은 존재할 것으로 보이나 신뢰할 출처가 아직 없음 | 문서·로그·실험·전문가 탐색 | 확인 자료 및 권한/조건 |
| TacitCandidate | 관찰 또는 모호한 발화가 숨은 지식을 시사 | 재현·중립적 질문·대조 | 증언/자료 및 의미 확인 |
| Undecided | 해당 정책의 확정 여부를 조사했으며 권한 있는 출처가 아직 결정하지 않았음을 확인 | 대안·영향·추천을 인간에게 제시 | 권한 있는 Decision 노드 |
| Conflict | 적용 가능한 서로 충돌하는 주장/결정이 존재 | 적용 범위·우선순위·해소 결정 | 충돌 해소 근거 |
| UnavailableKnowledge | 필요한 정보의 출처를 구하지 못하거나 질문할 수 없음 | 출처 탐색 중단 사유·위험 기록 | 출처 확보 또는 위험 인수/범위 축소 |
| DiscoveryCandidate | 예상하지 못했던 역할/상황/새 요구 후보가 발견됨 | 탐색·검토·분류 | 채택/반려 또는 사실 확인 |
| Unclassified | 위 분류를 할 근거조차 부족 | 출처 탐색을 우선 수행 | 분류 근거 |

위 분류는 문헌 표준의 그대로인 분류가 아니다. Arora의 외적 완전성, Ferrari의 공동 형성, NASA의 TBD/TBR 목록 및 OWL 개방세계 구별을 종합했다. https://link.springer.com/article/10.1007/s10664-019-09693-x ; https://link.springer.com/article/10.1007/s00766-022-00383-7 ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://www.w3.org/TR/owl2-primer/

### 6.3 노드·간선·버전·그래프

아래는 제안 스키마이다. 사용자 기존 TBox/RBox/ABox와 용도별 named graph에 추가할 수 있는 형태로 표현하되 실제 클래스명과 충돌 여부는 구현 전에 확인해야 한다.

| 구분 | 클래스/객체 | 의미 |
|---|---|---|
| 출처 | Utterance, SourceArtifact, Observation, Claim, Evidence | 발화, 자료, 관측, 주장, 주장의 지지 증거 |
| 업무 | StakeholderRole, Actor, Scenario, ScenarioStep, Interface, Term | 역할, 실제 주체, 상황, 단계, 계약, 정규 용어 |
| 요구와 선택 | RequirementCandidate, Requirement, Decision, Unknown, Assumption, Option | 후보, 승인 요구, 결정, 미지사항, 가정, 대안 |
| 개발 | DesignPiece, ChecklistItem, CodeRevision, TestCase, TestRun, AdoptionVerdict | 설계 조각부터 시험·채택 판정까지 |
| 탐색 | Question, Answer, Investigation, ElicitationSession, ScopeSnapshot | 질문과 답, 조사 기록, 포화 계산 단위, 범위 기준판 |
| 버전·출처 | version, validFrom, sourceHash, author, reviewer, confidenceBasis | 유효 버전, 근거 원본 및 행위자 |

핵심 관계(방향 고정):

~~~text
Utterance --elicits--> RequirementCandidate
Claim --supportedBy--> Evidence
Evidence --fromSource--> SourceArtifact
RequirementCandidate --raises--> Unknown
Unknown --about--> RequirementCandidate | ScenarioStep | Interface | Term
Unknown --addressedBy--> Question | Investigation
Question --hasAnswer--> Answer
Answer --supportedBy--> Evidence
Unknown --resolvedBy--> Evidence | Decision
RequirementCandidate --acceptedAs--> Requirement
Requirement --authorizedBy--> Decision
Requirement --specifiedBy--> DesignPiece
DesignPiece --checkedBy--> ChecklistItem
DesignPiece --implementedBy--> CodeRevision
Requirement --verifiedBy--> TestCase
TestCase --executedIn--> TestRun
TestRun --testedRevision--> CodeRevision
AdoptionVerdict --judges--> CodeRevision
AdoptionVerdict --usesEvidence--> TestRun
Decision --supersedes--> Decision
Claim --contradicts--> Claim
~~~

관계의 의미를 RBox 및 프로젝트 규칙으로 확정하고, 실제 버전 노드로 연결한다. PROV-O에서 사용할 수 있는 prov:wasDerivedFrom, prov:wasGeneratedBy, prov:wasAttributedTo 등의 속성은 해당 표준의 정의에 맞게만 재사용한다. https://www.w3.org/TR/prov-o/

권장 named graph: glossary/schema, raw observations, candidate claims, approved baseline, work products, test evidence, unknowns. 그래프 이름 자체를 진실성·권한·접근 제어의 증명으로 사용하지 않으며 읽기/쓰기 권한을 별도로 강제한다. SPARQL 데이터셋의 named graph 질의를 참고한다. https://www.w3.org/TR/sparql11-query/

### 6.4 Unknown 레코드와 상태 전이

~~~yaml
id: U-001
about: urn:re:scenario:sync-failure
slot: urn:re:slot:recovery-policy
scopeVersion: baseline-EXAMPLE-v1
type: Unclassified
status: open
question: "부분 기록 상태에서 동기화를 재개할 때 어떤 결과가 보장되어야 하는가?"
discoveredBy: investigation-id
evidenceFor: []
evidenceAgainst: []
searchedSources: []
expectedSourceTypes: [approved-policy, failure-log, maintainer]
authorityRole: product-owner
impactPaths: []
severity: high
blocking: true
options: []
responsibleAgent: elicitor
createdAt: "<timestamp>"
dueOrReviewTrigger: "<milestone or event>"
resolution: null
~~~

위는 합성 예시이다. 기존 프로젝트의 실제 미지사항 번호나 확정 정책이 아니다.

상태와 타입은 별개의 필드: open → investigating → awaiting_source / awaiting_decision / proposed_resolution → resolved / rejected / deferred. 승인 사실과 코드 버전이 변경되면 reopened 전이. deferred는 해결이 아니다. Unknown 노드의 삭제보다 상태 전이·원본 보존을 우선한다. N/A는 근거와 적용 범위를 명시한 별도 판정으로 저장한다.

NASA의 미완결 요구 목록은 TBD/TBR, 해소 책임과 시점을 관리하도록 지침을 제공한다. 본 상태 체계는 그 지침을 응용한다. https://www.nasa.gov/reference/system-engineering-handbook-appendix/

### 6.5 SHACL/SPARQL로 기계적인 누락 확인

아래 Turtle은 예시이며 실제 온톨로지에 대한 실행 검증은 하지 않았다. sh:minCount는 지정된 데이터 그래프의 값 개수를 검사한다. SHACL Recommendation https://www.w3.org/TR/shacl/ .

~~~turtle
@prefix ex: <urn:re:> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:UnknownShape a sh:NodeShape ;
  sh:targetClass ex:Unknown ;
  sh:property [
    sh:path ex:about ; sh:minCount 1
  ] ;
  sh:property [
    sh:path ex:scopeVersion ; sh:minCount 1 ; sh:maxCount 1
  ] ;
  sh:property [
    sh:path ex:unknownType ; sh:minCount 1 ; sh:maxCount 1 ;
    sh:in (ex:MissingKnown ex:KnownUnverified ex:TacitCandidate
           ex:Undecided ex:Conflict ex:UnavailableKnowledge
           ex:DiscoveryCandidate ex:Unclassified)
  ] ;
  sh:property [
    sh:path ex:status ; sh:minCount 1 ; sh:maxCount 1
  ] ;
  sh:property [
    sh:path ex:responsibleAgent ; sh:minCount 1
  ] ;
  sh:property [
    sh:path ex:discoveredBy ; sh:minCount 1
  ] .
~~~

다음 쿼리는 미지사항 확정이 아닌 누락 후보를 반환한다. 승인 사실이 요구하는 명세 위치가 현재 기준판에 명시되어 있다고 가정한다. 예시 URI를 실제 그래프 URI로 바꾸고 추론 범위를 고정한다.

~~~sparql
PREFIX ex: <urn:re:>
SELECT DISTINCT ?fact ?piece WHERE {
  GRAPH <urn:g:approved> {
    ?fact a ex:ApprovedFact ;
          ex:mustAppearIn ?piece ;
          ex:inBaseline ex:CurrentBaseline .
  }
  FILTER NOT EXISTS {
    GRAPH <urn:g:design> {
      ?piece ex:documentsFact ?fact ;
             ex:inBaseline ex:CurrentBaseline .
    }
  }
}
~~~

경로 검사는 버전 일치와 간선 유형을 함께 검증한다. 아래는 단순 후보 탐지 예시이며 실제 시스템의 동시 변경이나 다대다 매핑의 모든 의미를 보장하지 않는다.

~~~sparql
PREFIX ex: <urn:re:>
SELECT DISTINCT ?req WHERE {
  GRAPH <urn:g:approved> {
    ?req a ex:Requirement ;
         ex:inBaseline ex:CurrentBaseline .
  }
  FILTER NOT EXISTS {
    GRAPH <urn:g:design> {
      ?req ex:specifiedBy ?piece .
      ?piece ex:implementedBy ?rev ;
             ex:inBaseline ex:CurrentBaseline .
    }
    GRAPH <urn:g:test> {
      ?req ex:verifiedBy ?case .
      ?case ex:executedIn ?run .
      ?run ex:testedRevision ?rev ;
           ex:outcome ex:Passed .
    }
  }
}
~~~

SPARQL 1.1의 GRAPH 및 FILTER NOT EXISTS 구문 출처: https://www.w3.org/TR/sparql11-query/ . 적용 가능한 검증법이 테스트 외에 검사·분석·시연인 경우 별도 경로를 허용한다. 상위 요구가 직접 코드 조각을 갖지 않는 경우 분해 관계를 따라 할당된 하위 요구를 검사하도록 별도 규칙이 필요하다. NASA의 검증 매트릭스는 여러 검증 방법을 다룬다. https://www.nasa.gov/reference/system-engineering-handbook-appendix/

## 7. 다음 질문 알고리즘 — 기계적 보완과 인간 결정의 분리

### 7.1 행동 종류의 우선 라우팅

[제안] 에이전트는 다음 순서로 처리한다.

~~~text
for each request:
    preserve original utterance and exact source reference
    identify relevant roles, objects, interfaces, scenarios
    load approved facts and decisions for current scope/version
    run topic/slot/path checks and exception generation
    register unresolved candidates with stable IDs
    for each candidate:
        search glossary, approved facts, decisions, artifacts and tests
        classify using evidence, not absence of a triple alone
        if MissingKnown and current authoritative source is unique:
            generate bounded documentation patch with source links
            submit to independent verifier
        elif conflicting applicable sources:
            route to conflict analysis / authorized reviewer
        elif evidence may exist:
            choose investigation of source or non-leading question
        elif truly undecided:
            build decision packet with options and consequences
        else:
            keep open, record unavailable source and risk
    validate all added nodes, versions, paths and provenance
    recompute coverage and open-risk counts
    rank remaining investigations/questions
    batch only authorized high-value decisions for human review
    if budget exhausted:
        record stop reason and residual risk; do not declare complete
~~~

자동 보완은 '문서 작성' 권한에 한정하며 요구 승격과 채택은 별도 권한 검증을 거친다. 새 요구의 의미가 기존 승인 사실로부터 논리적으로 유일하게 결정되지 않으면 문장 자동 채움만으로 해결하지 않는다. 규칙 및 출처 근거: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://link.springer.com/article/10.1007/s00766-022-00383-7

### 7.2 다음 질문/조사 순위 공식

이 식은 [제안]이며 보편적으로 검증된 RE 공식은 아니다. 지표값은 초기에는 사람이 정의한 순서형 평가에서 시작하고 실제 자료로 보정한다.

$$
W(u)=s(u)\,[1+\log(1+d(u))]\,a(u)
$$

$$
Score(q)=\frac{\sum_{u\in U(q)} p_{qu}W(u)}{c_h(q)+\lambda c_a(q)+\epsilon}.
$$

- u: 열린 미지사항 노드; q: 질문 또는 조사 행동.
- U(q): q가 해결할 수 있는 열린 미지사항의 중복 제거 집합.
- s(u): 영향 심각도 점수(프로젝트가 사전에 정의, 무차원).
- d(u): 현재 그래프의 지정된 영향 경로로 도달한 고유 하위 산출물 수. 순환은 방문 집합으로 제거. 많이 연결됐다고 실제 영향이 크다고 단정하지 않는다.
- a(u): 긴급도·적용성 가중치(무차원, 정책으로 설정).
- p_qu: q 수행 시 u를 해결할 가능성(0~1). 이력 없는 경우 미보정 추정값이라고 표시.
- c_h(q), c_a(q): 각각 인간 시간, 에이전트·조사 시간(분). 병렬 수행 시 측정 규칙을 고정.
- λ: 에이전트 시간의 인간 시간 환산 가중치(무차원).
- ε: 분모가 0이 되는 것을 막는 양의 최소 비용(분).
- W의 단위는 정의한 위험 점수, Score 단위는 환산 분당 위험 점수.

고위험 차단 항목은 위 점수만으로 뒤로 밀리지 않도록 우선 제약으로 둔다. 해당 사실을 확인할 수 있는 질문만 선택한다. 정책 결정권자가 아닌 사람에게 결정을 요구하지 않는다. 질문을 합치면 U(q)의 중복을 제거하고 사람의 예상 시간을 다시 추정한다. 동일한 답을 다시 묻는 행동은 새 출처/범위 변화가 없으면 후보에서 제외한다.

ETM 연구의 자발적 공유 비율은 주제 누락 탐색의 선행 단서로만 쓰며 p_qu에 그대로 대입하지 않는다. 위 알고리즘의 근거는 누락 단서, 정보 중단 규칙, 주제 지도에 관한 연구이지 이 수식 자체에 대한 검증은 아니다. https://doi.org/10.1016/j.is.2014.05.006 ; https://doi.org/10.1080/07421222.2004.11045795 ; https://link.springer.com/article/10.1007/s10664-019-09693-x

대안: 확률 자료가 없으면 수치 점수의 허위 정밀도를 피하고 (차단 여부, 심각도, 기한, 출처 확인 가능성, 예상 질문 비용, 안정적 ID) 사전식 정렬을 사용한다. 확률 모형과 단순 정렬 중 우월한 방식은 우리 조건에서 not found.

### 7.3 질문 패킷

~~~text
Question ID / Unknown ID
현재 확인한 사실: (출처 URI와 버전)
빠진 정보: (정확한 슬롯)
유형: MissingKnown / KnownUnverified / Undecided / ...
왜 필요한가: (영향 경로 및 위험)
질문: (중립적인 한 문장)
가능한 답: 기존 근거 위치 / 모름 / 해당 없음 / 선택 대안
대안의 영향: (미결정에만 사용)
결정 권한: (역할)
후속 처리: (기록 보완, 검증, 결정 생성, 보류)
~~~

[제안] 실제 질문 예:

| 미지사항 | 부적절한 질문 | 권장 질문 |
|---|---|---|
| 용어의 기존 의미 | 이 뜻으로 정할까요? | 승인된 용어 정의가 있나요? 확인 가능한 근거는 어디인가요? |
| 실패 규칙 누락 | 재시도 횟수는 몇 회로 할까요? | 기존 실패·복구 계약이 있나요? 없다면 어떤 실패를 막아야 하나요? |
| 진짜 정책 미결 | 현재 정책은 자동 재시도죠? | 재시도 정책이 미정입니다. 수동/자동 대안의 영향은 이렇습니다. 어느 정책을 채택하나요? |
| 전문가 부재 | 그래도 숫자를 말해 주세요 | 확인할 수 있는 책임자나 자료가 있나요? 없다면 미확인으로 보류하겠습니다. |

근거: 오정보 실험 https://aisel.aisnet.org/misq/vol36/iss1/8/ ; 모호성을 단서로 사용하는 연구 https://doi.org/10.1007/s00766-016-0249-3 .

### 7.4 약한 에이전트에 대한 실행 계약

[제안] 고난도 자연어 판단을 모든 에이전트에 맡기지 말고 다음 작업을 분리한다.

| 담당 역할 | 입력 | 허용 작업 | 금지 |
|---|---|---|---|
| 탐색기 | 요청, 주제·시나리오 목록, SHACL 결과 | 누락 후보 등록, 출처 수집 | 미확인을 승인 사실로 변경 |
| 기계적 보완기 | MissingKnown + 권한 있는 단일 근거 | 슬롯 채움, 용어 정규화, 정확한 연결 추가 | 근거 없이 정책·값 선택 |
| 설계 작성기 | 승인 요구, 결정, 보류된 조건 | 설계 조각 생성 및 영향 분석 | 미결 항목 은폐 |
| 독립 검증기 | 변경 전후 그래프, 기준판, 시험 증거 | 연결·내용·버전 검증, 반례 생성 | 자기 작성물을 채택 승인 |
| 인간 결정권자 | 진짜 미결정과 충돌·중요 위험 패킷 | 정책 선택 및 최종 채택/반려 | 확인하지 않은 사실을 확인으로 기록 |

위 분리는 사용자 운영 제약에 따른 설계다. NASA 검증과 추적성 지침은 참고 가능하지만 동일 AI 역할 분리의 효과 크기는 not found. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.nasa.gov/reference/6-2-requirements-management/

제작자와 검토자는 Agent ID뿐 아니라 동일 실행 계보, 프롬프트/자료 의존성을 기록한다. 다른 Agent ID로 불렀다는 사실만으로 독립적인 지식 증거가 생기지는 않는다. 채택 검사는 대상 커밋·기준판·시험 결과 및 실제 권한을 대조한다. 변경 주체가 자기 변경을 승인할 수 없다는 것은 우리 시스템의 정책 가정이다.

## 8. 적용 사례 — '개발 기록을 작업 끝에 자동으로 동기화해 줘'

다음은 합성 사례로 실제 프로젝트의 현재 스키마나 구현 상태가 아니다.

| 발견 단계 | 단서 | 원장 상태 | 후속 |
|---|---|---|---|
| 발화 | 작업 끝의 의미 불명확 | TacitCandidate | 완료·실패·취소에 대한 기존 상태 정의 검색 |
| 용어집 대조 | 종료 상태의 승인 정의를 발견했다고 가정 | MissingKnown | 원본 정의 URI를 설계 조각에 연결 |
| 시나리오 변형 | 동기화 중 프로세스 종료 | DiscoveryCandidate | 부분 기록과 재개 흐름 검토 |
| 현행 코드 재현 | 재실행 시 현재 코드가 같은 노드를 추가한다고 관측했다고 가정 | KnownUnverified 또는 Conflict | 관찰과 원하는 정책을 분리, 기존 중복 방지 결정 확인 |
| 인터페이스 계약 | 동일 작업 키를 사용한다는 기존 계약을 발견했다고 가정 | MissingKnown | 계약 기반 테스트 조건 보완 |
| 재시도 정책 | 최대 재시도 정책이 미정임을 소유자가 확인했다고 가정 | Undecided | 대안 및 영향 제시 |
| 채택 검토 | 실제 시험이 최신 커밋이 아니라 이전 커밋을 검증 | 명시적 경로 위반 | 새 시험 수행, 판정 보류 |
| 종료 | 일부 미지사항은 출처가 없고 위험이 낮음 | deferred 또는 UnavailableKnowledge | 미해결 상태·위험·재개 조건 보존 |

합성 요구 후보:

- 동기화 대상 작업은 승인된 작업 식별자를 통해 요청·결정·설계·코드·시험·판정의 출처 경로를 유지해야 한다.
- 동기화 시도 실패로 일부 결과만 저장된 경우 허용할 상태와 재개 방법을 별도 결정해야 한다.
- 판정은 검증한 코드·설계·요구 버전을 식별해야 한다.
- 변경 제작자가 해당 변경의 채택을 승인하는 요청은 시스템이 거절하고 기록해야 한다.

이 중 정책 선택이 필요한 문장은 승인 결정 전 후보로 남겨야 한다. 사례의 수치와 상태를 실측으로 보아서는 안 된다. 근거: https://www.nasa.gov/reference/6-2-requirements-management/ ; https://www.w3.org/TR/prov-o/ ; https://doi.org/10.1016/S0953-5438(98)00048-4 .

## 9. 우리 시스템에서 검증할 실험

[제안] 기존 방식 대비 그래프 도출 방식의 실제 효능을 검증할 수 있도록 기준판·실험 계획을 먼저 고정한다. 현재 프로젝트에서 이러한 비교를 수행한 결과는 not found.

### 9.1 실험 설계

- 대조군 A: 발화와 기존 개발 관리 절차.
- 실험군 B: 주제 가이드 + 그래프 슬롯·경로 검사 + 시나리오 예외 검사 + 미지사항 분류.
- 추가군 C(자원이 허용되면): B + 업무 재현·외부 출처 확인.
- 동일 초기 요청, 동일 기준판, 동일 제공 자료와 예산, 같은 모델 구성 또는 차이를 기록한 조건으로 비교한다.
- 알려진 누락은 독립적으로 만든 기준 답안에서 삭제 주입한다. 전체 요구 누락, 세부 조건 누락, 링크 누락, 출처 충돌 및 진짜 미결정을 구분한다.
- 기준에 없는 신규 요구는 독립 평가자가 필요성·정확성·중복 여부를 평가한다. 기준 답안에 없다는 이유만으로 오답 처리하지 않는다.
- 자연발생 장애·미발견 상황은 이후 재검토에서 발견된 것만 측정하며 미발견 요구 전체에 대한 재현율이라고 부르지 않는다.
- 사람과 에이전트의 시간을 별도로 기록하고 시험 실행은 대상 코드 버전에 묶는다.
- 평가자는 가능한 한 기법 라벨을 가린 결과물을 비교하고, 동일 주체가 작성과 채택을 하지 않게 한다.

실험 발상 근거: Arora 등의 누락 주입 https://link.springer.com/article/10.1007/s10664-019-09693-x ; Rueda 등의 비교 실험 https://doi.org/10.1016/j.infsof.2020.106361 ; Ferrari 등의 신규 요구 분류 https://link.springer.com/article/10.1007/s00766-022-00383-7 .

### 9.2 판정 지표 및 분모

$$
Recall=\frac{TP}{TP+FN},\quad Precision=\frac{TP}{TP+FP},\quad
F_1=\frac{2TP}{2TP+FP+FN}.
$$

TP: 알려진 누락을 정확한 대상·유형으로 탐지한 고유 건수. FN: 주입된 누락 중 미탐 건수. FP: 독립 판정에서 누락이 아닌 것으로 확인된 경보 건수. 단위 개, 각 비율은 0~1, 분모가 0이면 NA. 동일 누락을 여러 경로가 발견해도 한 건으로 센다. 미판정 경보는 별도 수로 보고하며 FP나 TP로 임의 분류하지 않는다.

$$
Err_{type}=\frac{n_{wrong}}{n_{adjudicated}},\quad
FalseDecisionRate=\frac{n_{unauthorized}}{n_{resolved}},\quad
Burden=\frac{t_{human}}{n_{requests}}.
$$

n_wrong: 원장 유형 오분류 건수; n_adjudicated: 유형 독립 판정 완료 건수. n_unauthorized: 인간 결정이나 출처가 필요한데 자동 확정한 해결 건수; n_resolved: 해당 실험 팔의 전체 해결 건수. t_human: 인간의 실제 소요 시간(분); n_requests: 작업 요청 수. Burden 단위 분/요청. 추가로 고위험 미해결 건수, 사실 기록 완전성, 경로·용어 일치율, 중복률, 부정확한 신규 요구 수를 보고한다.

모든 식은 실험용 운영 정의이며 현장 실측 수치가 아니다. 기준 답안 누락 실험은 원 논문에서 사용한 모델 민감도와 다르게 실제 탐지 정확도를 평가하기 위한 제안이다. https://link.springer.com/article/10.1007/s10664-019-09693-x

짝 비교의 기술 통계 제안: 같은 요청 i에 대해 차이 $\Delta_i=m_{B,i}-m_{A,i}$ 및 평균 $\bar\Delta=n^{-1}\sum_{i=1}^{n}\Delta_i$를 보고한다. m은 동일 분모를 적용한 지표, n은 평가 가능한 요청 짝 수. 낮은 것이 좋은 지표는 부호 해석을 반대로 한다. 요청 간 의존성이 있는 경우 독립 표본으로 간주하지 않는다. 데이터와 검정 계획이 없으므로 현재 효과 크기, 신뢰구간, 표본 수 요구량은 not found.

### 9.3 통과 조건

숫자 임계값을 문헌에서 가져오지 않는다. 먼저 현행 기준판을 실행해 인간 부담과 오류를 계측하고, 독립 판정 계약에 허용 가능한 차이와 금지되는 손실을 명시한다. 핵심은 요구 수 증가가 아니라 알려진 누락 감소, 무단 결정 감소, 중요한 예외의 확인, 정확한 추적 경로, 같은 인간 부담에서의 유효 정보 증가이다. 고위험 승인 위반은 별도 차단 조건으로 정의한다.

## 10. 근거 공백과 적용 판정

| 질문 | 판정 |
|---|---|
| 모든 요구사항의 절대 완전성을 증명할 방법 | not found; 외적 완전성은 상대적임. https://link.springer.com/article/10.1007/s10664-019-09693-x |
| 5W1H, ETM, contextual inquiry, observation, scenarios를 동일 과제·표본에서 비교한 보편적 순위 | not found |
| ETM의 30개 주제를 사용하면 누락이 몇 % 감소하는가 | not found; 해당 연구는 공유 성향 측정. https://doi.org/10.1016/j.is.2014.05.006 |
| 면담 포화의 보편적 숫자 | not found; 다른 영역의 질적 연구 수치를 전용할 수 없음. https://doi.org/10.1177/1049732316665344 |
| 도메인 모델로 AI 에이전트가 실제 누락을 찾아내는 재현율 | not found; 기존 연구는 단서의 민감도. https://link.springer.com/article/10.1007/s10664-019-09693-x |
| 전문가 없이도 AI 역할극이 동등한 정확성을 내는지 | not found |
| 최적 질문 예산 및 우선순위 가중치 | not found; 자체 계측 필요 |
| 본 보고서의 원장 타입, SPARQL 예시 및 다음 질문 공식이 현재 저장소에서 실행되는지 | not found; 제안 스키마이며 코드 실행 및 검증을 하지 않음 |

정리: 주제별 질문, 작업 재현, 시나리오 변형, 도메인 모델 대조가 서로 다른 종류의 단서를 발견하도록 조합하는 것이 합리적이다. 단순히 질문의 수나 명세 길이를 늘리는 것은 검증된 완전성의 대리변수가 아니다. 한 명의 소유자가 마지막에 결정하는 운영에서는 특히 기계적으로 복원할 수 있는 기존 사실을 먼저 해소하고, 사람만 결정할 수 있는 질문과 위험을 분리해서 제시하는 구조가 적절하다. 근거는 위 비교 실험과 표준 지침이며 해당 시스템에서의 효능은 별도 실험으로 검증해야 한다.

## 11. 우리 사례의 권고 → 직접 근거 URL

| 권고 | 근거와 적용 수준 | 출처 URL |
|---|---|---|
| 발화와 승인 요구를 분리하고 공동 형성된 요구를 후보로 관리 | Ferrari 등, 2022 실증; IREB 정의 | https://link.springer.com/article/10.1007/s00766-022-00383-7 ; https://cpre.ireb.org/en/downloads-and-resources/glossary |
| 주제 지도 기반으로 법규·관행·관계·지표 등 말하지 않는 분야 탐색 | Burnay 등, 2014 설문 결과; 범용 효과 크기는 미검증 | https://doi.org/10.1016/j.is.2014.05.006 ; https://ivanjureta.com/wp-content/uploads/2021/08/What-stakeholders-will-or-will-not-say.pdf |
| 역할별 출처, 관점, 범위를 관리 | Sharp 등, 1999 및 NASA SEH; 역할 커버리지 식은 자체 제안 | https://discovery.ucl.ac.uk/id/eprint/744/ ; https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/ |
| 구조화 질문에 자유 탐색과 중립적 확인을 결합 | Browne & Rogich, 2001; Davis 등, 2006; Appan & Browne, 2012 | https://jmis-web.org/articles/134 ; https://doi.org/10.1109/RE.2006.17 ; https://aisel.aisnet.org/misq/vol36/iss1/8/ |
| 요구 수와 품질·완전성을 별도 계측 | Rueda 등, 2020; 일부 지표에서 차이 미확인 | https://doi.org/10.1016/j.infsof.2020.106361 |
| 모호한 발화와 실제 판단 사건을 탐색 단서로 사용 | Ferrari 등, 2016; Klein 등, 1989 | https://doi.org/10.1007/s00766-016-0249-3 ; https://ieeexplore.ieee.org/abstract/document/31053/authors |
| 현장 재현, 관찰, 시나리오 워크스루를 조합 | Seyff 등, 2009 사례; IREB 실무 지침 | https://doi.org/10.1007/s00766-009-0077-9 ; https://www.gasq.org/files/content/gasq/downloads/certification/IREB/advanced_level_elicitation_handbook_en_v2.1.pdf |
| 정상과 예외, 금지 사례를 별도로 도출 | CREWS–SAVRE, 장애물 분석, misuse case | https://doi.org/10.1016/S0953-5438(98)00048-4 ; https://doi.org/10.1109/32.879820 ; https://doi.org/10.1007/s00766-004-0194-4 |
| 코드/의미 포화 및 분모 고정, 예산 종료와 포화 구별 | Hennink 등, 2017; Guest 등, 2020; Pitts & Browne, 2004 | https://doi.org/10.1177/1049732316665344 ; https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0232076 ; https://doi.org/10.1080/07421222.2004.11045795 |
| 알려진 사실 누락·미결정·충돌을 분리한 원장 | Arora 등, 2019; NASA TBD/TBR; 자체 분류 | https://link.springer.com/article/10.1007/s10664-019-09693-x ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 그래프 부재를 현실의 부재로 오판하지 말고 범위별 구조 검증 | OWL 2, SHACL, SPARQL W3C 권고 | https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ |
| 출처·작성자·승인 기준판 및 요구-설계-코드-시험 경로 보존 | PROV-O, NASA 요구 관리 및 검증 | https://www.w3.org/TR/prov-o/ ; https://www.nasa.gov/reference/6-2-requirements-management/ ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 다음 질문은 영향·출처·권한·비용 순으로 라우팅하고 실제 효능을 실험 | 본 보고서 제안, ETM 및 중단 행동 연구 기반; 직접 검증은 not found | https://doi.org/10.1016/j.is.2014.05.006 ; https://doi.org/10.1080/07421222.2004.11045795 ; https://link.springer.com/article/10.1007/s10664-019-09693-x |
