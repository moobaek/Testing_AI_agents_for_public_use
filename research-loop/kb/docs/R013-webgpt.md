---
id: R013-webgpt
question_id: R013
domain: requirements-engineering
source: webgpt
title: 공개 요구공학 데이터셋 적합성
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #13 — CoEST·PURE·PROMISE처럼 목적이 다른 자료를 구별해 적합한 평가 데이터와 잘못된 평가 분모를 식별한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R013 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 요구사항 공학 공개 데이터셋의 과업별 타당성 및 에이전트 개발관리 벤치마크 설계

조사일: 2026-11-29. 범위: 요구사항 추적 링크 복원, 요구사항 추출, 기능·품질 속성 분류, 요구사항 문장 품질 검출, 누락 탐지, 대화–요구사항 근거 연결. 원 논문, 저자 공개본, 데이터 공개 페이지, 공식 규격을 우선 조사하였다.

## 0. 결론 및 조사 범위

**공개 요구사항 문서가 있다는 사실과 공개 정답지가 있다는 사실을 구분해야 한다.** PURE는 문서 코퍼스이고, PROMISE NFR은 이미 추출한 요구사항의 범주 분류 자료이고, CoEST 계열은 특정 버전의 두 종류 산출물 사이의 링크 정답을 갖는 자료이다. 2023년 공개된 Zenodo 7867846은 추적 자료에서 가져온 요구사항의 부분 요소를 주석한 자료이며, 독립적인 전체 링크 정답지 자체는 아니다. 각각의 자료가 지원하는 과업이 다르므로 하나의 성능 점수로 통합할 수 없다.

근거: https://zenodo.org/records/7118517 ; https://zenodo.org/records/268542 ; https://zenodo.org/records/7867846 ; https://zenodo.org/records/5449353 ; https://doi.org/10.1109/RE.2017.29 ; https://doi.org/10.1109/ICSME52107.2021.00008

우리 시스템에 추천하는 최소 벤치마크 묶음은 다음과 같다.

| 과업 | 우선 자료 | 평가할 수 있는 것 | 평가할 수 없는 것 |
|---|---|---|---|
| T1 추적 링크 복원 | CoEST 파생 FTLR 4개 프로젝트 | 요구사항–코드 링크 순위 및 복원 | 발화에서 채택 판정까지의 전체 경로 |
| T2 요구사항 추출 | ReqORNot 공개 Dronology 부분 + 자체 독립 주석 PURE | 요구사항과 비요구사항의 구별, 문장 추출 | 자연 발화에서 모든 암묵 요구를 발견하는 능력 |
| T3 기능·품질 속성 분류 | PROMISE NFR, Hey 등의 요소 단위 주석 | 기능성/품질 측면 및 세부 범주 | 문장이 정확하고 완전하며 검증 가능한지 |
| T4 문장 결함 | ARTA 수작업 smell 주석 | 특정 문장 품질 결함 후보 | 요구사항 전체 집합의 의미적 완전성 |
| T5 누락 탐지 | Luitel 등의 PURE 은닉 실험 + 자체 사실 삭제 정답 | 은닉된 용어·사실의 재발견 | 실세계에서 누구도 아직 모르는 요구사항 |
| T6 발화 근거 연결 | Inter2US 공개 2개 자료 | 대화 조각 또는 설명 조각이 스토리를 지지하는지 | 실제 설계·테스트·승인 결과 |
| T7 지식 그래프 및 승인 규칙 | 자체 고정 정답, Dronology 구조 참고 | 유형 지정 경로, 사실 충족, 역할 분리, 버전 일치 | 공개 자료만으로 우리 시스템의 업무 효과 일반화 |

각 행의 근거: https://zenodo.org/records/5449353 ; https://github.com/a66as/REFSQ2023-ReqORNot ; https://zenodo.org/records/7118517 ; https://zenodo.org/records/268542 ; https://zenodo.org/records/7867846 ; https://zenodo.org/records/4266727 ; https://arxiv.org/html/2308.03784 ; https://zenodo.org/records/20596692 ; https://dronology.info/datasets/ ; https://www.w3.org/TR/shacl/

**근거 구분:** [확립] 정의, 규격, 산술적으로 도출되는 사실 및 해당 버전 원문 표의 관측값. [연구결과] 특정 자료·실험에서 연구자가 보고한 값으로서 일반화 미보장. [관행/제안] 재현성 및 우리 시스템 적용을 위한 설계 선택. [논쟁/제한] 주석의 주관성, 표본 편향, 정의 및 측정의 한계. not found는 이번 조사에서 해당 수준의 공개 근거를 확인하지 못했다는 뜻이며 존재하지 않는다는 단정이 아니다.

가정: 사용자 발화와 요구사항, 채택된 결정, 설계 조각, 체크리스트, 코드, 시험 결과, 채택 판정은 각각 독립적 ID와 버전을 가진다. 공개 코퍼스 대부분은 영어이고 일부 이탈리아어 원문의 번역본이다. 우리 업무에 적용할 때 언어 및 도메인 전이 성능을 별도로 확인한다. 본 보고서는 벤치마크의 선정과 실험 계약을 제공한다. 원시 ZIP 전체를 내려받아 독립적으로 전수 재집계하거나 학습을 실행하지는 않았다. 아래 수치는 논문 표와 공개 레코드에서 확인한 값 또는 그 값으로부터의 명시적 계산이다. Zenodo의 일부 직접 접근/API 호출은 429 응답으로 제한되었고, 일부 논문은 공개 초록/저자본/색인까지만 확인했다. 원시 파일 검증 및 개별 원천 문서 재배포 권리 확인은 도입 전 필수다.

## 1. 무엇을 정답으로 부를 것인가

### 1.1 코퍼스와 라벨

[확립/운영 정의] IREB의 용어집은 요구사항을 이해관계자의 필요, 시스템이 가져야 할 능력·속성, 또는 그 문서화된 표현의 관점에서 구분한다. 추적성은 요구사항을 그 기원 및 구현·관련 산출물과 관계 지을 수 있는 성질이다. 여기서는 데이터셋 사용 계약을 다음과 같이 정의한다. 이는 IREB 문구의 직역이 아니라 벤치마크용 구체화다. 근거: https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.w3.org/TR/prov-o/

| 용어 | 본 보고서의 정밀한 운영 정의 |
|---|---|
| corpus (코퍼스) | 원천 문서 또는 산출물 집합. 출처·문서 ID·판본·언어·원본 바이트를 유지한다. 라벨의 존재는 조건이 아니다. |
| labeled example (라벨 예제) | 정해진 단위 x, 적용 과업 t, 라벨 y, 라벨 규칙 버전, 주석 근거, 출처를 묶은 관측치. 예: 문장 하나와 req/nonreq 판정. |
| artifact (산출물) | 요구사항, 스토리, 설계, 파일, 클래스, 함수, 테스트 케이스 등 후보 끝점으로 삼은 버전 지정 개체. 문장 수와 파일 수는 서로 다른 단위다. |
| gold standard (기준 정답) | 지정 범위·관계 의미·판본에서 독립 주석 또는 승인 절차로 확정한 기준. 'gold'는 무오류를 뜻하지 않는다. |
| gold trace matrix (기준 추적 행렬) | 소스 산출물 집합 S, 대상 T, 관계 타입 r의 각 허용 후보 쌍에 대해 근거 있는 연결 여부를 기록한 행렬 또는 동등한 간선 목록. |
| negative (음성 예제) | 같은 과업·범위에서 해당 관계 또는 속성이 성립하지 않음을 확인한 예제. 단순 미주석 쌍과 다르다. |
| unknown (미판정) | 성립과 불성립 모두 확인되지 않은 후보. 평가에서 명시적으로 제외하거나 별도 불확실성으로 처리. |
| annotation agreement (주석자 일치도) | 동일 평가 단위에 독립적으로 부여한 주석의 일치 정도. 정확도와 별개다. |

추적 복원의 형식화. $S_p$는 프로젝트 p의 소스 집합, $T_p$는 같은 프로젝트·릴리스의 대상 집합, $r$은 링크 유형, $U_{p,r}\subseteq S_p\times T_p$는 타입·범위 제약을 통과한 후보 공간이다.

$$g_{p,r}:U_{p,r}\rightarrow\{1,0,?\}$$

1은 확인 연결, 0은 확인 비연결, ?는 미판정이다. $G^+=g^{-1}(1)$, $G^-=g^{-1}(0)$, $G^?=g^{-1}(?)$는 서로소이며 합집합은 U이다. 0/1의 완전한 행렬과 양성 링크만 나열한 정답 파일은 다르다. 완전하다고 연구자가 가정할 때만 $G^-=U\setminus G^+$를 사용한다. 그렇지 않으면 이 차집합은 미확정 후보이다. 원 논문이 폐쇄세계 평가를 채택했다면 재현 점수에는 그 가정을 적고, 자체 운용 정답에는 미판정을 유지한다. 근거 및 비교: https://doi.org/10.1109/ICSME52107.2021.00008 ; https://arxiv.org/html/2510.08622 ; https://www.w3.org/TR/rdf11-concepts/

### 1.2 과업 단위별 양성·음성의 의미

| 과업 | x | y=양성의 의미 | y=음성의 의미 |
|---|---|---|---|
| 추적 | (요구사항@버전, 코드@버전, r) | 실제 r 관계 있음 | 독립 검토로 r 관계 없음 |
| 추출 | 원천 텍스트의 문장/구간 | 요구사항을 표현하는 구간 | 배경, 대화 인사 등 정의상 요구 아님 |
| 분류 | 이미 확정한 요구사항/요소 | 해당 속성 또는 유형을 가짐 | 그 속성이 없음 |
| 결함 검출 | 문장·결함 종류 쌍 | 규칙에 해당하는 결함 | 충분한 문맥에서 해당 결함 없음 |
| 누락 | 원천 사실–설계 문서 쌍 | 사실은 요구되나 대상에 빠짐 | 사실이 충족됨 또는 정의에 따라 해당 없음 |
| 근거 연결 | 발화 구간–스토리 쌍 | 발화 구간이 스토리를 지지 | 그 구간은 스토리를 지지하지 않음 |

분류에서 보안 라벨이 없는 문장은 비요구사항이 아니다. 기능적 요소의 음성은 반드시 품질적 요소인 것도 아니다. 누락에서 입력에 없던 임의 사실은 바로 요구사항이 되지 않는다. 이는 서로 다른 과업 계약에서 도출한 논리적 결과이며, 실제 주석 예는 https://zenodo.org/records/268542 ; https://zenodo.org/records/7867846 ; https://github.com/a66as/REFSQ2023-ReqORNot ; https://arxiv.org/html/2510.08622 에서 확인할 수 있다.

### 1.3 독립 주석과 일치도

[확립] Artstein & Poesio (2008), Computational Linguistics 34(4), 555–596, 주석자 일치도 연구. https://aclanthology.org/J08-4004/

두 주석자 A, B가 동일한 n개 단위에 서로 독립적으로 범주를 지정할 때:

$$p_o=\frac{\sum_c n_{cc}}{n},\quad p_e=\sum_c\frac{n_{c\cdot}}n\frac{n_{\cdot c}}n,\quad \kappa=\frac{p_o-p_e}{1-p_e}.$$

$n_{ij}$는 A가 i, B가 j를 부여한 항목 수, $c$는 범주, $n_{c\cdot},n_{\cdot c}$는 주변합이다. $\kappa$는 Cohen's kappa이다. $p_e=1$이면 분모가 0이므로 정의되지 않는다. 셋 이상 주석자는 고정 주석자 수의 Fleiss kappa 또는 결측을 다룰 수 있는 Krippendorff alpha 등 데이터 구조에 맞는 계수를 사용한다.

$$\alpha=1-\frac{D_o}{D_e}.$$

$D_o$는 관측 불일치도, $D_e$는 주어진 주변 분포에 따른 기대 불일치도이다. 명목 척도의 불일치 함수는 같은 범주에서 0, 다른 범주에서 1이다. $D_e=0$일 때 이 식으로 정의할 수 없다. 다중 라벨은 라벨별 이진 일치도와 전체 라벨 집합 일치를 분리한다. 원시 주석자별 분포, 주석 항목 수, 일치도 산출 범위, 결측 및 합의 절차를 기록한다. 합의 이후 일치도만 내면 독립 일치도를 측정한 것이 아니다. 희귀 클래스에서는 주변분포의 영향도 고려해야 한다. 위 근거와 Dente 등의 실제 사례 https://arxiv.org/html/2510.08622 ; Hey 등의 실제 사례 https://doi.org/10.1109/RE59067.2024.00024 참조.

[제안] 요구 발화→요구사항 추출의 주석자는 작성 에이전트와 분리하고, 서로 결과를 보지 않고 판정한다. 불일치 원인을 범위·의미·버전·근거 부족으로 나누어 제3 검토 또는 사람 최종 판정에 올린다. 합의되지 않은 것을 0으로 바꾸지 않는다. 하나의 보편적 합격 kappa 임계값을 요구사항 공학 전 과업에 적용할 근거는 not found.

## 2. 사용자 제공 세 시드 자료 검증

### 2.1 PURE — 비주석 원문 코퍼스

Ferrari, Alessio; Spagnolo, Giorgio Oronzo; Gnesi, Stefania (2017), PURE: A Dataset of Public Requirements Documents, IEEE 25th International Requirements Engineering Conference (RE), 502–505. 논문: https://doi.org/10.1109/RE.2017.29 ; 저자 공개본: https://www.researchgate.net/publication/320028192_PURE_A_Dataset_of_Public_Requirements_Documents ; 데이터: https://zenodo.org/records/7118517

| 항목 | 확인 결과 |
|---|---|
| 고정 판본 | v2.0, 2018-09-12 |
| PDF | 79개 요구사항 문서 |
| 문장 | 34,268개 (문헌의 집계) |
| XML | 19개 문서의 구조화 부분집합, XSD 포함 |
| 출처 | 인터넷상 공개된 이질적 도메인의 요구사항 문서 |
| 라벨 분포 | 요구/비요구 문장, 요구사항 품질 라벨, 링크 양성/음성: not found |
| 라이선스 | 레코드 표기 CC BY 4.0; 개별 원천 문서의 권리 및 재배포 허가 전수 확인: not found |
| 주석자 일치도 | 일반적인 문장 추출 및 링크 정답 일치도: not found |

출처: https://zenodo.org/records/7118517 ; https://doi.org/10.1109/RE.2017.29

문서의 문장 수는 정제된 요구사항 수가 아니다. 목차, 제목, 설명, 표, 중복 표현 등을 포함할 수 있다. XML 19개는 PDF와 별개의 프로젝트가 아니므로 양쪽을 train/test에 나눠 넣으면 안 된다. 원 논문도 서로 추적 관계를 가지는 산출물의 집합이 제공되지 않는다는 점을 지적한다. 따라서 PURE 자체로 실제 추적 링크 복원 성능을 평가하면 안 된다. 단, 요구사항 구간을 별도로 주석한 뒤 추출 평가, 문장 형식/용어 사전 분석, 누락 주입 실험에는 쓸 수 있다. 근거: 위 논문, https://arxiv.org/html/2308.03784

### 2.2 PROMISE NFR — 범주 분류 자료

Cleland-Huang, Jane; Settimi, Raffaella; Zou, Xuchang; Solc, Peter (2006), The Detection and Classification of Non-functional Requirements with Application to Early Aspects, IEEE RE, 36–45, https://doi.org/10.1109/RE.2006.65 ; 확장 논문 (2007), Requirements Engineering 12, 103–120, https://doi.org/10.1007/s00766-007-0045-1

데이터: https://zenodo.org/records/268542 ; DOI https://doi.org/10.5281/zenodo.268542 ; 색인 교차 확인: https://explore.openaire.eu/search/result?pid=10.5281%2Fzenodo.268542

레코드 v1은 2007-03-17자이며 등록 저자는 논문 저자 명단과 별도로 Jane Cleland-Huang, Sepideh Mazrouee, Huang Liguo, Dan Port로 표시된다. 대학원 학생들의 15개 프로젝트 명세에서 추출된 625개의 요구사항 문장이다. 원 자료는 255개 F, 370개 NFR이다. 직접 레코드 요청은 429로 제한되어 색인 및 논문과 비교했다. 레코드별 정확한 재배포 라이선스와 독립 주석 일치도: not found.

| 기호 | 레거시 범주 | 건수 |
|---|---|---:|
| F | Functional | 255 |
| A | Availability | 21 |
| FT | Fault tolerance | 10 |
| L | Legal | 13 |
| LF | Look and feel | 38 |
| MN | Maintainability | 17 |
| O | Operational | 62 |
| PE | Performance | 54 |
| PO | Portability | 1 |
| SC | Scalability | 21 |
| SE | Security | 66 |
| US | Usability | 67 |
| 합 | 전체 | 625 |

분포 원 자료를 사용한 국내 실험의 표와 논문을 대조: https://ktsde.kips.or.kr/pub-reader/1073 ; https://doi.org/10.1109/RE.2006.65 ; https://zenodo.org/records/268542

[확립/산술] 전체를 단일 다수 클래스 F로 예측하는 12범주 정확도는 $255/625=40.8\%$, F/NFR 이진 분류에서 전부 NFR로 예측하는 정확도는 $370/625=59.2\%$이다. PO가 1개뿐이므로 전체 레이블을 train/test 모두에 포함시키는 독립 분할은 불가능하다. 분할마다 지원 건수와 계산 불가능한 지표를 공개한다.

[논쟁/제한] 기능 요구와 품질 요구의 배타적 이분법은 문장 안에 기능·품질이 섞이는 상황을 다루기 어렵다. PROMISE의 NFR 라벨은 오류 판정 라벨이 아니다. 동일한 문장이 보안 기능과 성능 제한을 동시에 표현할 수 있다. 현재 ISO/IEC 25010:2023의 제품 품질 모델과 레거시 범주는 동일한 체계가 아니다. 옛 클래스 ID와 현대 용어 매핑을 별도 관리하되 원 정답을 덮어쓰지 않는다. 근거: Hey, Keim, Koziolek, Tichy (2020), NoRBERT, IEEE RE 169–179, https://doi.org/10.1109/RE48521.2020.00028 ; https://github.com/tobhey/NoRBERT ; https://www.iso.org/standard/78176.html

### 2.3 Zenodo 7867846 — 요구사항 요소의 세부 주석

Hey, Tobias; Keim, Jan; Corallo, Sophie (2024), IEEE RE, 155–167. https://doi.org/10.1109/RE59067.2024.00024 ; 저자 공개 논문과 Table I·II: https://publikationen.bibliothek.kit.edu/1000170117/152716343 ; 데이터 v1 (2023-04-26): https://zenodo.org/records/7867846 ; 후속 재현 패키지: https://zenodo.org/records/10990763

문장을 더 작은 요구사항 요소(requirement element, ReqE)로 분해하고, 기능 측면 및 세부 관심사를 표시한다. 논문에서 기능 측면(F)은 시스템 기능과 관련한 표현을 식별하고, Function은 기능 자체, Behavior는 자극에 대한 반응 또는 동작, Data는 데이터 항목·구조, UserRelated(UR)는 사용자 관련 행위·기능을 구분한다. 품질적 측면(Q)은 F의 단순 보수 집합이 아니다. 정확한 라벨 지침 및 재현 자료는 해당 논문과 패키지를 사용한다.

| 원천 프로젝트 | 요구사항 | 요소 ReqE | F | Function | Behavior | Data | UR |
|---|---:|---:|---:|---:|---:|---:|---:|
| eTour | 58 | 571 | 457 | 299 | 342 | 186 | 279 |
| iTrust | 131 | 336 | 311 | 179 | 164 | 169 | 205 |
| SMOS | 67 | 522 | 386 | 243 | 293 | 276 | 251 |
| eAnci | 139 | 1290 | 874 | 570 | 561 | 328 | 672 |
| LibEST | 52 | 565 | 404 | 209 | 290 | 205 | 5 |
| 총계 | 447 | 3284 | 2432 | 1500 | 1650 | 1164 | 1412 |
| PNFR 추가 포함 논문 표 | 691 | 3908 | 2741 | 1707 | 1763 | 1221 | 1412 |

표 출처: https://publikationen.bibliothek.kit.edu/1000170117/152716343 (Table I). 관심사 라벨은 중복 가능하다. F가 없는 852개 요소를 모두 품질 요구로 해석하지 않는다. Q의 독립 분포: not found. PNFR 추가분은 표상 624요소로, 625개 원문 문장과 단위 및 버전이 다르며 단순 합산 금지. LibEST의 UR 양성은 5개뿐이므로 해당 프로젝트에서의 해당 라벨 성능은 특히 불안정하다.

논문은 독립 주석 후 의견 조정을 수행했으며 Krippendorff alpha를 F 0.897, Function 0.742, Behavior 0.887, Data 0.785, UR 0.905로 보고한다. 이는 이 코퍼스의 주석 프로토콜에서 나온 결과이지 모든 문장의 객관적 품질을 보증하지 않는다. SMOS, eAnci 등 번역 자료 및 동일 프로젝트에서 파생한 요구사항·코드 링크의 중첩을 관리해야 한다. 데이터 자체의 정확한 라이선스: not found. 근거: 위 Table I·II, https://zenodo.org/records/7867846

[연구결과/제한] 세부 기능 요소 필터를 자동 추적 복원에 사용한 실험에서는 기본 FTLR 설정 대비 F1 변화가 크지 않은 경우가 있었으며, 골드 요소 분류와 자동 요소 분류의 효과가 다르다. 정답 요소가 있어도 링크 복원의 정확성이 자동으로 확보되는 것은 아니다. 원 논문의 세부 수치와 설정을 재현하되 테스트 프로젝트에서 임계값을 최적화한 점수를 일반화 점수로 부르지 않는다. https://doi.org/10.1109/RE59067.2024.00024 ; https://zenodo.org/records/10990763

## 3. 추적 링크 복원: CoEST와 실제 정답 행렬의 후보

### 3.1 CoEST 계열 FTLR 재현 자료

Center of Excellence for Software and Systems Traceability (CoEST) 원천 자료 위치: http://coest.org/ . 원래 포털의 가용성이 변할 수 있으므로 실제 실험은 고정된 재현 패키지를 기준으로 삼는 편이 안전하다.

Hey, Tobias; Chen, Ke; Weigelt, Sebastian; Tichy, Walter F. (2021), Fine-grained Traceability Link Recovery Using Requirement Parts, IEEE ICSME, 12–22. https://doi.org/10.1109/ICSME52107.2021.00008 ; 저자본 https://publikationen.bibliothek.kit.edu/1000140404/134392428 ; v4 자료 https://zenodo.org/records/5449353 ; 코드 및 변형 https://github.com/tobhey/finegrained-traceability

다음은 해당 논문 표의 특정 Java 코드 대상 판본이다. 산출물의 단위는 요구사항 파일 또는 요구사항, 대상으로 정한 코드 산출물이며 AST 함수 단위로 임의 재분할하지 않는다.

| 프로젝트 | 소스 S | 대상 T | 확인 양성 L | S×T (계산) | 미표시 후보 S×T−L (계산) | 밀도 L/(S×T) (계산) |
|---|---:|---:|---:|---:|---:|---:|
| eTour | 58 | 116 | 308 | 6,728 | 6,420 | 4.58% |
| iTrust | 131 | 226 | 286 | 29,606 | 29,320 | 0.966% |
| SMOS | 67 | 100 | 1,044 | 6,700 | 5,656 | 15.58% |
| eAnci | 139 | 55 | 567 | 7,645 | 7,078 | 7.42% |

출처: https://publikationen.bibliothek.kit.edu/1000140404/134392428 (Table I); 산술 열은 이 표로부터 계산한 전체 직교곱 예시이다. 원 논문의 밀도와 일부 차이가 있을 수 있다. 후보에서 제외된 비코드 파일, 해석 단위 및 판본의 차이를 원시 자료에서 확인해야 한다. 위 미표시 후보 수는 독립적으로 판정된 음성 수가 아니다. 확정 음성의 전체 개수 및 프로젝트별 독립 주석 일치도: not found.

iTrust의 JSP 포함 여부, 이탈리아어 원본과 번역본 등 변형이 저장소에 존재한다. 요구사항 및 코드가 같은 프로젝트에서 나오므로 변형을 별개 프로젝트로 나누면 누설이 된다. 기존 연구에서는 eTour 링크 308과 309 등 다른 수치가 보이는 사례가 있다. 판본을 기록하지 않고 합치지 않는다. 근거: https://github.com/tobhey/finegrained-traceability ; https://doi.org/10.1016/j.jksuci.2024.102118

원천 연구 예: Gethers et al. (2011), IEEE International Conference on Software Maintenance (ICSM), https://doi.org/10.1109/ICSM.2011.6080780 . 원천 프로젝트 각각의 정확한 배포 권리 및 원본 링크 검토자 전수 내역: not found. 재현 코드의 라이선스와 수록 데이터 원 저작권은 별개다.

[제안] 네 프로젝트에 대해 한 프로젝트씩 외부 테스트로 두고 나머지 프로젝트에서 학습·개발한다. 하이퍼파라미터 조정도 바깥 테스트와 분리한다. 프로젝트 간 전이와 동일 프로젝트에서의 복구 실험은 별도 리포트다. 검색 랭킹(TF-IDF 또는 BM25)과 학습 랭커, 그래프 보조 방식, LLM 검토 방식을 동일 후보 집합·출력 예산으로 비교한다.

### 3.2 LibEST 및 기타 정답 자료

Moran, Kevin; Palacio, Daniel; Bernal-Cárdenas, Carlos; Poshyvanyk, Denys; McCrystal, Adam; Shenefiel, Christopher; Johnson, Carl (2020), Improving the Effectiveness of Traceability Link Recovery using Hierarchical Bayesian Networks, ICSE. 학회 자료: https://2020.icse-conferences.org/details/icse-2020-papers/104/Improving-the-Effectiveness-of-Traceability-Link-Recovery-using-Hierarchical-Bayesian ; 저자 재현 자료 https://gitlab.com/SEMERU-Code-Public/Data/icse20-comet-data-replication-package

LibEST의 Hey 2024 요소 주석 원천은 52개 요구사항을 포함한다. 별도 Sense-traceability 재현 자료의 LibEST 요구사항–테스트 케이스 변형에는 후보 1,092개와 양성 352개가 명시되어 있다(미표시 740개, 계산). 정확한 요구사항–코드 대상 개수, 이 변형과 Hey의 동일 버전 여부, 원본 라이선스, 독립 음성 판정 범위: not found. https://github.com/WM-SEMERU/Sense-traceability ; https://zenodo.org/records/7867846

이 자료는 테스트 케이스 연결의 후속 벤치마크 후보이다. Req→Code와 Req→Test는 서로 다른 관계이므로 점수도 구분한다. LibEST에서 서로 다른 데이터셋의 수를 결합하여 가상의 정답 행렬을 만들면 안 된다.

### 3.3 Dronology — 그래프 구조가 우리 사례와 가까운 공개 프로젝트

Cleland-Huang, Jane; Vierhauser, Michael; Bayley, Sean (2018), Dronology: An Incubator for Cyber-Physical System Research, ICSE-NIER. 프로젝트 데이터 페이지: https://dronology.info/datasets/ ; 추적 정보 모델: https://dronology.info/traceability/ ; https://dronology.info/research/datasets/

Dataset 01 (2018-05-23)는 요구사항, 설계 정의, 작업, 코드 및 관련 링크가 있는 연구 자료다. Jira에서 관리한 링크와 커밋 식별자에 기반한 기록 등이 포함되므로 단순 문서 비교보다 그래프 모델과의 대응을 조사하기 좋다.

별도 후속 연구의 Dronology 추적 벤치마크 표에는 Req→Code 99 소스, 423 대상, 602 양성, DD(Design Definition)→Code 211 소스, 423 대상, 740 양성이 보고된다. 이것은 원 프로젝트의 모든 릴리스에 공통된 수치가 아니며 해당 연구 변형의 값이다. https://www.mdpi.com/2078-2489/17/6/541 (2026, Information 17(6), 541; 해당 변형 원시 파일과 저자 상세: not found). 원본 Dataset 01 전체의 링크 유형별 전수 재집계 및 개별 데이터 라이선스: not found.

[제안] Dronology를 첫 그래프 import 시험으로 사용한다. 이미 제공된 명시 ID 관계를 읽어 오는 ingestion과, 그 ID 관계를 숨겨 의미로 복원하는 recovery를 분리한다. 명시 ID를 노출하여 정답을 찾아낸 모델을 의미 기반 링크 복원 모델이라고 부르지 않는다. 반대로 실제 운영에서는 ID·스키마·경로가 확보되어 있으면 문자열 추정보다 그 관계를 이용하는 것이 목적에 적합하다.

## 4. 요구사항 추출 및 대화 근거 연결

### 4.1 ReqORNot

Bashir, Muhammad; Abbas, Muhammad; Saadatmand, Mehrdad; Enoiu, Eduard Paul; Bohlin, Markus; Lindberg, Pernilla (2023), REFSQ, 105–121. https://doi.org/10.1007/978-3-031-29786-1_8 ; 저자 PDF https://www.es.mdh.se/pdf_publications/6625.pdf ; 공개 저장소 https://github.com/a66as/REFSQ2023-ReqORNot

| 자료 | 단위 | 요구 | 비요구 | 총계 | 가용성 |
|---|---|---:|---:|---:|---|
| 산업 입찰 문서 자료 | 문장 | 1,680 | 1,293 | 2,973 | 원문 공개 여부 not found |
| Dronology 추출 자료 | 텍스트가 있는 항목 | 99 | 280 | 379 | 공개 파생 자료 |
| Dronology 초기 항목 | 원천 항목 | — | — | 398 | 19개 텍스트 없는 항목 제외 |

원 논문의 원천과 전처리 단위: https://www.es.mdh.se/pdf_publications/6625.pdf ; https://github.com/a66as/REFSQ2023-ReqORNot . Dronology 379항목은 별도 문장 분할에서 533문장으로 변환된다. 항목 분포와 문장 분포를 동일시하지 않는다. 문장 단위 최종 클래스별 독립 재집계 및 공개 파생 주석의 정확한 재배포 라이선스: not found.

[제한] Dronology는 항목의 원래 유형(requirement, design definition, task 등)을 활용한 파생 라벨이므로, 설계나 작업에 쓰인 요구형 문장을 음성으로 처리할 위험이 있다. 유형 표시를 입력으로 남겨 두면 문제 자체의 정답을 노출하게 된다. 산업 문서에 대한 좋은 결과가 공개 Dronology 또는 자연 채팅으로 그대로 전이된다는 증거는 아니다.

[제안] PURE의 문서 중 서로 다른 프로젝트를 표집하여 원천 문장 또는 구간별로 요구/비요구/문맥 필요를 독립 주석한다. 한 문장이 여러 요구를 포함하면 여러 span과 하나 이상의 원자 요구사항 ID를 연결한다. ReqORNot은 초기 분류 회귀 시험, PURE 자체 주석은 장문 추출 외부 시험, 사내 채팅은 업무 언어 시험으로 분리한다.

### 4.2 Inter2US: 인터뷰–스토리 연결이라는 직접적 벤치마크

Dente, Francesco; Dalpiaz, Fabiano; Papotti, Paolo (2026), Automated Alignment Between Elicitation Interviews and Requirements, IEEE RE:Next!, 526–533. https://doi.org/10.1109/RE68928.2026.00055 ; 저자 원문 https://arxiv.org/html/2510.08622 ; 대학 기록 https://research-portal.uu.nl/en/publications/automated-alignment-between-elicitation-interviews-and-requiremen/ ; 데이터·재현 코드 https://zenodo.org/records/20596692

전체 연구는 17개 프로젝트 자료(비공개 수업 프로젝트 15, 공개 2)를 다루며, 네 자료에서 일부 후보 쌍을 수작업 주석하였다. 공개로 재현 가능한 범위는 두 자료이다.

| 자료 | 전체 스토리 | 전체 조각 | 전체 가능한 쌍 (계산) | 주석 쌍 | 양성 | 음성 |
|---|---:|---:|---:|---:|---:|---:|
| Public Interview (공개) | 37 | 132 | 4,884 | 180 | 74 | 106 |
| System Description (공개) | 115 | 37 | 4,255 | 580 | 302 | 278 |
| Student Project 1 (비공개) | 53 | 386 | 20,458 | 287 | 109 | 178 |
| Student Project 2 (비공개) | 44 | 408 | 17,952 | 236 | 88 | 148 |

출처: https://arxiv.org/html/2510.08622 Table I·II. 공개 주석 합계 760쌍, 양성 376, 음성 384 (계산). 나머지 후보를 음성으로 간주하면 안 된다. 자료에는 인터뷰의 3개 발화 턴 단위 겹침 창과 자연어 시스템 설명이 혼재한다. 후자는 실제 대화가 아니다. 음성은 수작업 주석에서 나온 것이지만 유사도 중심 후보 선택을 했으므로 전체 후보 모집단을 대표하지 않는다. 원 연구의 표본 50쌍, 주석자 3명에 대한 Fleiss kappa는 0.470이다. 공개 두 프로젝트만의 별도 kappa 및 데이터별 라이선스: not found. 출처: 위 원문 §V, §VII.

다음은 논문의 이진 지지 관계 정의를 집합 표기로 표현한 것이다. C는 발화 조각 집합, S는 스토리 집합, $X(c,s)$는 조각 c가 스토리 s를 지지하면 1, 그렇지 않으면 0인 매처다.

$$F_{\rm faithfulness}=\frac{|\{s\in S:\exists c\in C,\ X(c,s)=1\}|}{|S|},$$

$$C_{\rm coverage}=\frac{|\{c\in C:\exists s\in S,\ X(c,s)=1\}|}{|C|}.$$

[연구결과] 연구는 주석된 쌍 분류에서 약 0.86 macro-F1을 보고한다. 이것은 임의의 산업 인터뷰 또는 우리 시스템 전체의 점수가 아니다. 모델이 만든 $X$를 이용한 faithfulness/coverage는 검증된 사실 개수를 직접 세는 것과 다르며, 상호 겹치는 조각과 근거 없는 스토리, 인터뷰 밖에서 합법적으로 추가된 요구사항을 구별해야 한다. 논문은 유사도 기반 후보 축소도 다루므로, 소형 에이전트를 위한 후보 추천→독립 확인 구조의 좋은 출발점이다. https://arxiv.org/html/2510.08622 ; https://www.eurecom.fr/en/publication/8900

[제안] 이 자료를 공개 첫 근거 연결 벤치마크로 채택하되, 두 프로젝트뿐이므로 하나를 개발용, 다른 하나를 테스트용으로 쓰거나 서로 바꾸어 별도 보고한다. 같은 인터뷰의 겹치는 발화 조각을 train/test로 분산하지 않는다. 새 채팅으로부터 원자 요구를 작성하는 과업은 별도 정답 필요. 데이터의 직접 재배포 권리 확인 전에는 레지스트리에 링크와 메타데이터만 기록한다.

### 4.3 추가 후보

| 자료 및 저자 | 공개 단위 및 내용 | 적합 과업 및 주의 |
|---|---|---|
| REConSum, Spijkman, de Bondt, Dalpiaz, Brinkkemper (2023), REFSQ 122–139 | 요구 인터뷰 요약 연구의 도구 및 예제; 전체 공개 프로젝트 및 독립 요구 라벨 건수 not found | 인터뷰 요약 후보, 채택된 요구사항 추출 정답과 동일시 금지. https://doi.org/10.1007/978-3-031-29786-1_9 ; https://github.com/RELabUU/REConSum |
| Wei, Courbis, Lambolais, Xu, Bernard, Dray (2022), 공개 프랑스어 앱 리뷰 자료 | 3개 건강·운동 앱의 6,000개 수작업 분류 리뷰. feature request, bug report, rating, experience 등; 상세 분포·IAA·라이선스 not found | 발화형 피드백의 분류 전이 후보. 채택된 요구사항 또는 정확한 연결 행렬 아님. https://zenodo.org/record/7261876 |
| Dalpiaz 사용자 스토리 코퍼스 | 22개 스토리 집합, 집합당 50개 이상으로 설명됨. 전수 합계 not found. | 사용자 스토리 형식·일관성 연구. 독립 결함 정답 없음. https://zenodo.org/records/13880060 ; https://data.mendeley.com/datasets/7zbk8zsd8y/2 |
| Šenkýř/Kroha 계열 결합 코퍼스 | PURE, Hayes, Dalpiaz 등에서 파생된 자료. 독립 프로젝트별 건수·독립 정답 not found. | 문서 취득 후보. 원천 중첩 검사 필수. https://zenodo.org/records/7897601 |

## 5. 품질 속성 분류와 문장 품질 결함

### 5.1 PROMISE_exp 및 NoRBERT

Lima, Valle, Costa, Lira, Gadelha (2019), SBES, 427–436. https://doi.org/10.1145/3350768.3350776 . 확장 PROMISE 자료는 원 PROMISE에 추가 요구사항을 결합했다. 공개 미러의 표에 나타난 분포는 다음과 같다. 미러는 원 논문의 주석 권위와 동일하지 않으므로 수치 검증 및 권리 확인 후 사용한다. https://github.com/AleksandarMitrevski/se-requirements-classification

| F | A | FT | L | LF | MN | O | PE | PO | SC | SE | US | 총계 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 444 | 31 | 18 | 15 | 49 | 24 | 77 | 67 | 12 | 22 | 125 | 85 | 969 |

프로젝트 개수는 후속 문헌의 47개 설명과 미러의 추가 프로젝트 설명이 일치하지 않을 수 있으므로 확정하지 않는다. 원 저자 제공 최종 파일의 정확한 프로젝트 집계, 주석 신뢰도, 배포 라이선스: not found. 관련 후속 문헌: https://www.sciencedirect.com/science/article/pii/S2666827023000105

NoRBERT 자료는 F/Q 분류의 재해석 및 자동 분류 성능을 비교하는 데 유용하다. Hey, Keim, Koziolek, Tichy (2020), IEEE RE. https://doi.org/10.1109/RE48521.2020.00028 ; https://github.com/tobhey/NoRBERT ; https://zenodo.org/records/3837375 . 구체적인 재주석 파일을 선택한 뒤 범주별 원시 분포를 새로 집계한다. 본 조사에서 해당 모든 파일의 전수 재집계: not found.

[제안] 원 PROMISE와 확장/재주석판을 별개의 독립 테스트 자료로 쓰지 않는다. 동일 요구사항의 기존·새 라벨 차이를 분석하는 별도 연구로는 유용하다. 모델의 범주 분류 성능과 용어 매핑의 정확성을 분리한다.

### 5.2 ARTA — 문장 smell과 시험 가능성

Zakeri-Nasrabadi, M.; Parsa, S. (2024), Neural Computing and Applications, https://doi.org/10.1007/s00521-024-09730-x ; 저자 공개본 https://arxiv.org/abs/2403.17479 ; 데이터 v1.0.0 (2020-11-10) https://zenodo.org/records/4266727 ; 코드 https://github.com/m-zakeri/ARTA/

| 분할 | 요구사항 | 프로젝트 |
|---|---:|---:|
| DS1 | 985 | 6 |
| DS2 | 1,092 | 8 |
| DS3 | 1,522 | 6 |
| DS4 | 1,153 | 4 |
| 합계 | 4,752 | 24 |

공개 데이터 설명에는 9종 요구사항 smell의 수작업 주석과 1,000개 단어 사전의 분류가 포함된다. 각 smell 양성·음성 분포, 독립 주석자 일치도, 데이터 라이선스: not found. 코드 저장소의 MIT 표기는 코드에 해당하므로 데이터 전체에 자동 적용하지 않는다. 출처: https://zenodo.org/records/4266727 ; https://github.com/m-zakeri/ARTA/

[제안] 원시 수작업 주석만 gold로 사용한다. 도구가 생성한 smell 검출 결과, 사전 매칭 결과, 도구의 파생 testability 수치로 모델을 학습시키고 다시 같은 결과로 검증하면 순환 검증이다. 실제 독립 검토자의 시험 가능성 판정과 별도로 비교한다. 품질 결함 9종의 상세 원본 라벨명 및 문서별 분포는 패키지 로더에서 확정하도록 한다(본 조사에서 전수 확인 not found).

우리 업무에는 명확한 대상, 조건, 행동, 출력, 측정 기준, 예외 및 용어 ID 같은 검증 가능성 필드를 추가한다. 이 필드의 결손은 명시적 스키마 규칙으로 검증하되, 그 필드에 적힌 문장이 실제로 맞는지는 독립 의미 검토 대상이다. 근거: https://cpre.ireb.org/en/downloads-and-resources/glossary ; https://www.w3.org/TR/shacl/

## 6. 누락 검출: 무엇이 빠졌다는 정답을 구성할 것인가

### 6.1 PURE 기반 은닉 실험

Luitel, Dipeeka; Hassani, Shabnam; Sabetzadeh, Mehrdad (2023), Using Language Models for Enhancing the Completeness of Natural-language Requirements, REFSQ, 87–104. https://doi.org/10.1007/978-3-031-29786-1_7 ; 확장 연구 Improving Requirements Completeness: Automated Assistance through Large Language Models, arXiv:2308.03784, https://arxiv.org/html/2308.03784 ; 저자 재현 자료 https://bit.ly/REJ-BERT-2023

[연구결과] PURE에서 40개 명세, 약 23,000개 이상의 문장, 15개 도메인을 사용한다. 문서 20개씩의 분리 집합을 두어 설정 개발 및 외부 문서 평가를 한다. 평가에서는 50:50 및 90:10 공개/은닉 비율, 문서별 5회 반복을 사용한다. 원문 은닉 실험의 지표를 구분하여 적는다.

$h_1$은 공개 부분, $h_2$는 은닉 부분, Lem은 표제어화 함수, U는 중복 제거 함수, C는 공통 단어와 불용어의 집합이다.

$$X=U(Lem(h_1)),\quad Y=U(Lem(h_2)),\quad N=(Y\setminus X)\setminus C.$$

D는 정제되고 중복 제거된 예측 용어 집합, $m(a,b)$는 원 연구에서 단어 임베딩 cosine similarity가 0.85 이상인 대응을 뜻한다.

$$Accuracy_{\rm term}=\frac{|\{d\in D:\exists n\in N,\ m(d,n)\}|}{|D|},$$

$$Coverage_{\rm term}=\frac{|\{n\in N:\exists d\in D,\ m(d,n)\}|}{|N|}.$$

이 Accuracy는 이진 분류 정확도 $(TP+TN)/N_{\rm examples}$와 다르다. 하나의 예측과 하나의 실제 용어 사이에 일대일 대응만 강제하지 않으므로 일반적인 exact-set F1과도 다르다. 출처: https://arxiv.org/html/2308.03784 §5.5

필터 전 외부 테스트 문서에서 50:50일 때 Coverage 40.04%, Accuracy 12.11%, 90:10일 때 Coverage 39.25%, Accuracy 2.25%를 보고한다. 유사어의 유용성에 대한 별도 40건 평가에서는 두 평가자의 Cohen kappa 0.44로 나타났다. 이는 좋은 후보를 제안할 수 있어도 검토 비용이 남고, 의미상 동일하다는 정답이 주관적일 수 있음을 보여준다. 출처: https://arxiv.org/html/2308.03784 §6–7

[제한] 원래 빠짐없이 옳았던 요구사항 집합이 보장된 것이 아니다. 숨긴 용어를 찾는 것과 요구사항·예외·수치·제약의 의미를 복원하는 것은 다르다. 저자도 실제 도메인 전문가가 발견한 진짜 누락으로 실험하지 못한 한계를 밝힌다. 도메인 전문가의 완전한 실세계 누락 정답 공개 자료: not found.

### 6.2 도메인 모델과 조건 기반 누락 검출

Arora, Chetan; Sabetzadeh, Mehrdad; Briand, Lionel (2019), An empirical study on the effects of domain modeling on the incompleteness of requirements, Empirical Software Engineering 24, 2509–2539. https://doi.org/10.1007/s10664-019-09693-x ; 공개 저자 자료 https://orbilu.uni.lu/handle/10993/38815

연구는 세 산업 도메인에서 도메인 모델을 활용해 전체 요구사항 누락과 세부 표현 부족을 시뮬레이션한 실험을 보고한다. 감도가 누락 유형에 따라 다르며, 알려진 도메인 사실이 있다는 전제에 의존한다. 원시 산업 자료, 완전히 공개된 확정 누락/비누락의 개수와 라이선스: not found.

조건형 요구사항의 누락 검출에 관한 2021 Applied Sciences 연구 역시 후보로 볼 수 있다. https://doi.org/10.3390/app11177892 . 조건 표현 또는 반대 조건이 없다고 해서 항상 오류라는 규칙을 일반화할 수는 없다. 의도적 예외, 적용 대상 외 상태, 사전조건을 별도로 정의해야 한다. 공개 정답 파일과 독립 검토자 수: not found.

### 6.3 우리 시스템의 완전성은 사실 집합의 충족률로 정의

[제안] 특정 요청 r과 채택된 결정 d에 대해 기준 스냅샷 v에서 승인된 원자 사실 집합을 $K_{r,d,v}$로 둔다. 각 사실은 주체 ID, 관계, 목적어/값, 단위, 조건, 범위, 출처 ID와 버전을 가진다. 문서 D의 각 사실 표현과 독립 근거 판정을 거쳐 K 중 실제 충족된 사실의 집합을 W라 한다.

$$Completeness(D;K)=\frac{|K\cap W|}{|K|},\quad O(D;K)=K\setminus W.$$

$O$는 알려진 사실 중 누락된 사실의 집합이다. K가 비어 있으면 점수를 not applicable로 두고 분모와 함께 보고한다. 해당 없음으로 독립 판정한 사실은 사전 규칙에 따라 K에서 제외한다. 아직 몰랐던 요구는 K에 없으므로 이 값으로 측정할 수 없다.

잘못 표현된 사실의 집합 C, 근거가 없는 주장 집합 H도 별도로 기록한다. 보완 에이전트가 추가한 원자 주장 집합 A와 그중 검증된 주장 집합 $A_{\rm supported}$에 대해:

$$Precision_{\rm add}=|A_{\rm supported}|/|A|.$$

누락을 맞힌다면서 허구를 추가하는 것을 막기 위해 완전성, 모순 건수, 근거 없는 추가율을 함께 본다. 한 문장을 길게 반복하여도 새로운 사실을 충족하지 않으면 분자는 증가하지 않는다.

예: 발화가 "오류가 나면 다시 시도하고 세 번 실패하면 사용자에게 알려줘"이며, 채택 결정이 "3회에는 최초 시도를 포함하지 않는다"라고 확정되었다고 가정한다. K에는 재시도 조건, 횟수 기준, 최초 시도 제외, 한계 도달 시 알림 등이 포함된다. 설계에 "실패시 재시도"만 있으면 앞의 한 사실을 충족했더라도 나머지 사실이 빠져 있다. 같은 문구를 반복한 장문은 통과하지 않는다. 예시는 본 보고서가 만든 가상 사례다.

이 설계의 출발 근거: https://arxiv.org/html/2308.03784 ; https://orbilu.uni.lu/handle/10993/38815 ; https://arxiv.org/html/2510.08622 ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/

## 7. 평가 공통 계약 및 과업별 수식

### 7.1 이진 판정

TP는 실제 양성으로 확인되며 모델도 양성인 수, FP는 확인 음성인데 양성 예측한 수, FN은 확인 양성인데 음성 예측한 수, TN은 확인 음성인데 음성 예측한 수다. 미판정 ?는 이 네 수에서 제외한다. 후보를 생략한 모델이 자동으로 TN을 얻지 않도록 평가 후보 목록 및 기권 처리를 사전 고정한다.

$$P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN},$$

$$F_1=\frac{2PR}{P+R}=\frac{2TP}{2TP+FP+FN},\quad Accuracy=\frac{TP+TN}{TP+TN+FP+FN}.$$

분모가 0이면 수치 대신 NA를 기본으로 하고, 도구가 0을 반환하는 관행을 재현할 때에는 별도 표기한다. 지표의 근거: https://arxiv.org/html/2308.03784 §5.5 ; https://doi.org/10.1109/ICSME52107.2021.00008 ; https://nlp.stanford.edu/IR-book/

클래스 집합을 $\mathcal C$라 하면 macro-F1은 클래스별 $F_{1,c}$의 산술 평균이다. micro-F1은 클래스별 TP, FP, FN을 합산한 뒤 F1 수식에 대입한다. 다중 라벨은 각각 이진 판정한다. 평가 클래스의 정의, 결측 분모 정책 및 라벨별 지원 수를 공개한다.

### 7.2 링크 순위 및 후보 축소

하나의 질의 소스 s에 대한 대상 순위 $t_1,\ldots,t_m$가 있다고 한다. $rel_i=1$은 $t_i$가 기준 양성 링크임을 뜻하고, $L_s$는 해당 소스의 전체 기준 양성 링크 수이다.

$$P@k(s)=\frac{\sum_{i=1}^k rel_i}{k},\quad R@k(s)=\frac{\sum_{i=1}^k rel_i}{L_s}.$$

$$AP(s)=\frac{1}{L_s}\sum_{i=1}^{m} P@i(s)\,rel_i,$$

$$MAP=\frac{1}{|Q_+|}\sum_{s\in Q_+}AP(s).$$

$Q_+$는 기준 양성 하나 이상을 가진 평가 질의 집합. 반환한 대상 수가 k보다 적으면 부족한 위치를 미검색으로 계산한다는 계약을 명시한다. 양성이 없는 질의의 AP는 정의하지 않고 그 개수, 기권, 오검출을 별도 보고한다. 순위 tie의 처리 순서를 고정한다. 정답 목록에 있는 양성 중 검색에 누락된 것은 AP 분모에 남긴다. 근거: https://nlp.stanford.edu/IR-book/ ; https://doi.org/10.1109/ICSME52107.2021.00008

검색기가 후보 부분집합 B만 다음 단계에 전달하면:

$$Recall_{\rm blocking}=\frac{|B\cap G^+|}{|G^+|},\quad Reduction=1-\frac{|B|}{|U|}.$$

전체 링크 복원은 후보 축소 단계의 손실을 극복할 수 없으므로, 이를 별도 보고한다. $B$가 작은 소형 에이전트의 성능은 전체 후보를 읽는 에이전트와 동일한 비용으로 비교하지 않는다. 근거: https://arxiv.org/html/2510.08622

[제안] 불완전한 정답에서, 예측 양성 중 확인 양성 수 a, 확인 음성 수 b, 미판정 수 u라 하면 실제 precision은 다른 정보가 없다는 조건에서

$$a/(a+b+u)\le P_{\rm true}\le (a+u)/(a+b+u).$$

이는 미판정을 모두 비연결 또는 모두 연결로 놓은 극단으로부터의 산술적 범위이며 신뢰구간이 아니다. Recall의 실제 분모는 숨은 양성 개수에 의존하므로 완전성 가정 없이 정확한 실제 recall을 제시할 수 없다. 알려진 gold 대비 recall과 확인된 쌍 precision, 미판정 후보 수를 분리한다. hard negative는 텍스트가 유사해도 의미상 관계가 없는 것을 검토하여 등록한다.

### 7.3 추출·품질·누락 평가 계약

| 과업 | 1차 지표 | 보조 지표와 주의 |
|---|---|---|
| 문장 추출 | 요구/비요구 macro-F1 | 각 클래스 P/R, 문서별 값, 문맥 필요 분포 |
| span 추출 | exact-span P/R/F1 | 겹침 기반 점수 별도, 문자 오프셋 또는 토큰 기준 명시 |
| 유형 분류 | macro-F1 | micro-F1, 클래스별 지원·혼동 행렬, 희귀 클래스 |
| smell 검출 | smell별 P/R/F1, macro | 사전 규칙과 실제 사람 판정 분리, false alert/문서 |
| 링크 | MAP, R@k | P@k, PR 곡선, 후보 밀도, 기권, 실제 검토 수 |
| 누락 | 사실 ID 집합의 P/R/F1 | 남은 사실 수, 근거 없는 추가, 모순, 문서별 completeness |
| 발화 정렬 | 쌍 macro-F1 | faithfulness, coverage, 후보 축소 손실 |
| 그래프 검증 | 규칙별 위반 탐지 P/R | 경로 유형·버전·주체 적합, 승인 위반 수 |

출처 및 설계 근거: https://doi.org/10.1109/ICSME52107.2021.00008 ; https://github.com/a66as/REFSQ2023-ReqORNot ; https://zenodo.org/records/4266727 ; https://arxiv.org/html/2308.03784 ; https://arxiv.org/html/2510.08622 ; https://www.w3.org/TR/shacl/

Exact span에서는 정규화하기 이전 원문 오프셋을 비교한다. 예측 구간과 정답 구간의 일대일 대응을 사용하고 같은 gold를 두 번 TP로 계산하지 않는다. 허용 겹침 기준과 의미 동등성 판정은 검증 전에 고정한다. 분류형 점수와 순위형 MAP은 동등한 수치가 아니다.

[제안] 시간·토큰·인간 검토 비용도 함께 기록한다. 예컨대 총 토큰/확정 TP, 검토한 후보 수/확정 TP, 오류 수정 후 재검증 성공 수/수정 대상 수, 후보당 처리시간을 측정한다. 분모가 0인 경우 NA. 임계값과 시간 예산은 개발 집합에서 고정하고 테스트에서 재조정하지 않는다. 반복 시드는 프로젝트 내부의 변동을 보여주고 프로젝트 간 독립성을 늘려주지는 않는다.

## 8. 타당성을 깨뜨리는 대표적 실패 모드

### 8.1 비연결 prose만으로 진짜 링크 복원을 평가할 수 없다는 이유

동일 텍스트 집합 X에 대해 서로 다른 실제 링크 행렬 $G_1\ne G_2$가 가능하다. 입력 텍스트만 보아 결정한 함수 f(X)는 동일 입력에서 하나의 결과를 내므로, 어느 행렬이 실제 관계인지 확인할 외부 정보가 없으면 f(X)가 맞는지 구별할 수 없다. 이는 평가의 식별 불가능성이지 언어 모델이 전혀 후보를 추천할 수 없다는 뜻은 아니다.

PURE 문서끼리 의미 유사성이 높은 두 문장을 연결하거나 LLM이 생성한 링크를 정답으로 다시 평가하는 것은 기존 추적 링크의 복원을 입증하지 않는다. 해당 연결은 새로운 가설이다. 원 논문이 이런 자료의 추적 연구 제한을 지적한 이유와 일치한다. https://doi.org/10.1109/RE.2017.29

### 8.2 오류 목록

| 실패 | 부풀려지는 것 또는 손상 | 대응 |
|---|---|---|
| 미표시를 모두 참 음성으로 처리 | 진짜 양성 누락, precision/recall 오해 | 1/0/? 상태 분리, 필요시 폐쇄세계 재현 결과 별도 |
| 무관한 타 프로젝트 쌍만 음성으로 채움 | 너무 쉬운 분류 | 같은 프로젝트·타입의 hard negative 독립 주석 |
| 자동 규칙 결과를 정답으로 사용 | 규칙 재현이 실제 정확성처럼 보임 | 원시 사람 라벨 보존, 규칙별 기준 독립 |
| 주석·답안 경로·정답 IDs를 입력에 남김 | 직접 정답 노출 | 의미 복원에서는 숨김, 실제 ID ingestion은 독립 과업 |
| 같은 요구사항의 번역/변형/요소를 분산 | 문서·프로젝트 누설 | 원천 ID와 근접 중복 그룹 단위 분할 |
| 동일 프로젝트의 스냅샷을 무작위로 섞음 | 미래 정보 및 버전 누설 | 신규 프로젝트 평가 또는 시간순 전진 평가 |
| 시험 프로젝트에서 임계값 튜닝 | 낙관적 시험 성능 | nested group split, dev만 사용 |
| 이미 라벨된 요구사항만 보고 추출 성공 주장 | 추출 과업 미측정 | 배경·무관 문장 포함한 원문 필요 |
| 레거시 NFR 분류를 품질 결함으로 해석 | 측정 구성 개념 불일치 | 유형·속성·결함 스키마 분리 |
| 숨긴 용어를 찾았다고 누락 요구 전체 충족 주장 | 의미적 완전성 과대평가 | 사실 단위 정답 및 실제 후속 수정 검증 |
| LLM이 생성하고 같은 LLM이 골드를 판정 | 독립성이 약하고 오류 공유 가능 | 별도 검토자·블라인드 주석·사람 심사 |
| 공개 테스트가 모델 사전학습에 포함 | 외부 테스트 독립성 미확정 | 모델별 시점·출처 기록, 신규 사내 고정 gold 추가 |

근거: https://doi.org/10.1016/j.patter.2023.100804 (Kapoor & Narayanan, 2023, Patterns, 데이터 누설과 재현성); https://doi.org/10.1145/3458723 (Gebru et al., 2021, Communications of the ACM, Datasheets for Datasets); https://doi.org/10.1109/RE48521.2020.00028 ; https://arxiv.org/html/2510.08622 ; https://arxiv.org/html/2308.03784 ; https://www.w3.org/TR/prov-o/

[논쟁/제한] 공개 자료로 특정 모델을 평가할 때 학습 자료에 그 공개 데이터가 없었다는 확증은 대부분 확보하기 어렵다. 우리 에이전트별 사전학습 중복 여부: not found. 이를 확인하지 못한 상태에서 'unseen test'라고 무조건 부르지 않는다. 프로젝트 외부 평가와 사전학습 오염 여부는 별개다.

## 9. 재현 가능한 취득, 판본 고정, 중복 제거, 분할

### 9.1 취득 레지스트리 초기값

아래 MD5는 게시 레코드에서 읽은 배포 메타데이터다. 본 조사에서 직접 다운로드하여 계산한 값이 아니다. SHA-256, 압축 내부 구성 전수 점검, 정제 후 샘플 수는 향후 importer가 계산해야 한다. 데이터 링크와 권리는 동일한 항목이 아니며, ZIP이 보인다고 재배포가 허용된 것은 아니다.

| registry ID | 고정 레코드/버전 | 배포 파일·게시 MD5 | 데이터 권리 상태 |
|---|---|---|---|
| PURE-2018-V2 | https://zenodo.org/records/7118517 | requirements.zip bc319fe28619f6290badff328ca159dd; requirements-xml.zip c81235c40f88a2c947ae66e0eddad585; XSD f44c255db9414afb7c39265697abcb33 | 게시 CC BY 4.0; 원천 개별 권리 검토 |
| PNFR-2007-V1 | https://zenodo.org/records/268542 | nfr.tar c3e68d6c9c84b44b5636383b353a522e | not found; 보류 |
| REQE-2023-V1 | https://zenodo.org/records/7867846 | 게시 MD5 44be17683bf380ab9f123993cc5484b3; 정확한 내부 파일 전수 not found | not found; 보류 |
| REQE-2024-REPL | https://zenodo.org/records/10990763 | Supplementary_Material.zip ffa0bf370d74a06544cfbc9b47ed0db9 | not found; 보류 |
| FTLR-2021-V4 | https://zenodo.org/records/5449353 | ftlr.zip 02f8a62b30de2b5eb898cb8adafeeeb4 | 원천 데이터 권리 not found; 보류 |
| DRONOLOGY-D01 | https://dronology.info/datasets/ | Dataset 01 (2018-05-23); hash not found | 데이터 권리 not found; 보류 |
| REQORNOT-2023 | https://github.com/a66as/REFSQ2023-ReqORNot | Git commit SHA를 취득 시 고정; 현 해시 not found | not found; 보류 |
| ARTA-2020-V1 | https://zenodo.org/records/4266727 | ARTADataset_release1.zip 92a09adc5e4b9cd96370e7f09fe466d2 | 코드와 데이터 별도, 데이터 not found |
| OMISSION-PURE-2023 | https://bit.ly/REJ-BERT-2023 | 패키지 확정판 및 hash not found | not found; PURE 상속 검토 |
| INTER2US-2026 | https://zenodo.org/records/20596692 | inter2us-635C.zip 7e2d969a32396b83f62289fa689720db; README.md 10885de96fc9140d56894cbed69479d6 | 공개 2자료 권리 not found |
| PNFR-EXP-2019 | https://doi.org/10.1145/3350768.3350776 | 미러 https://github.com/AleksandarMitrevski/se-requirements-classification ; 정본 hash not found | not found; 보류 |
| LIBEST-COMET-2020 | https://gitlab.com/SEMERU-Code-Public/Data/icse20-comet-data-replication-package | 판본·해시 not found | not found; 보류 |

Zenodo 이용 시 concept DOI(전체 버전)와 version DOI(특정 레코드)를 구분하고, 실제 record JSON을 저장한다. https://developers.zenodo.org/ ; https://help.zenodo.org/docs/deposit/describe-records/licenses/ ; https://creativecommons.org/licenses/by/4.0/

### 9.2 재현용 취득 절차 예시

[제안] 각 레코드에 대해 (1) 메타데이터 저장, (2) 승인된 권리 확인, (3) 다운로드, (4) 게시 MD5 대조 및 SHA-256 생성, (5) 안전한 압축 해제, (6) 원문 불변 저장, (7) parser 버전과 정제 규칙 고정, (8) 프로젝트·문서·산출물·라벨 수 재집계, (9) 원천 중복 그룹 생성, (10) 분할 manifest 및 평가 계약 고정. 네트워크 실패, 권리 미확인, 해시 불일치는 성공으로 처리하지 않는다.

다음은 로컬에서 사용할 제안 명령(실행 결과 아님). 최초 레코드 확인 이후 권리 승인된 파일에만 실제 다운로드를 진행한다.

~~~bash
set -euo pipefail
record=7118517
mkdir -p "raw/$record"
curl --fail --location --retry 3 \
  "https://zenodo.org/api/records/$record" \
  -o "raw/$record/record.json"
# 다운로드 URL 및 게시 checksum 확인
jq -r '.files[] | [.key,.checksum,.links.self] | @tsv' \
  "raw/$record/record.json"
# 권리 확인 이후, 위 API 응답에서 얻은 정확한 URL을 사용
# curl --fail --location "$APPROVED_FILE_URL" -o "$APPROVED_LOCAL_PATH"
# md5sum "$APPROVED_LOCAL_PATH"
# sha256sum "$APPROVED_LOCAL_PATH"
# Git 자료는 git rev-parse HEAD와 원격 URL을 manifest에 기록
~~~

API 근거: https://developers.zenodo.org/ ; Git 판본 기록 근거: https://git-scm.com/docs/git-rev-parse

### 9.3 데이터셋·산출물·주석의 최소 스키마

아래는 우리 레지스트리에서 사용할 제안 템플릿이다. 실제 수치가 아닌 미확정 필드를 null로 두어 정답인 것처럼 소비하지 않는다.

~~~yaml
dataset_id: FTLR-2021-V4
registry_schema: "1.0"
source:
  record_url: https://zenodo.org/records/5449353
  paper_url: https://doi.org/10.1109/ICSME52107.2021.00008
  version: "4"
  retrieved_at: null
  raw_file: ftlr.zip
  publisher_md5: 02f8a62b30de2b5eb898cb8adafeeeb4
  local_sha256: null
  lineage_root: CoEST
rights:
  data_license: "not found"
  upstream_license: "not found"
  redistribution_status: pending_review
  permitted_uses: []
task:
  id: T1
  source_type: Requirement
  target_type: CodeArtifact
  relation: implements
  candidate_rule_version: "pending"
  annotation_unit: pair
  gold_policy: original_positive_links
  unlisted_policy: unknown
  explicit_negative_count: null
  annotator_agreement: null
counts:
  status: reported_not_recounted
  projects: 4
  project_rows:
    - {project_id: eTour, sources: 58, targets: 116, gold_positive: 308}
    - {project_id: iTrust, sources: 131, targets: 226, gold_positive: 286}
    - {project_id: SMOS, sources: 67, targets: 100, gold_positive: 1044}
    - {project_id: eAnci, sources: 139, targets: 55, gold_positive: 567}
processing:
  parser_commit: null
  normalization_version: null
  dedup_manifest_sha256: null
  split_manifest_sha256: null
  evaluator_commit: null
  state: metadata_only
~~~

~~~yaml
# artifact
artifact_id: "dataset:project:artifact-type:source-id@version"
project_id: null
document_id: null
source_snapshot_id: null
lineage_group_id: null
raw_sha256: null
text_sha256: null
language: null
source_locator: null
# labeled example / trace assertion
example_id: null
task_id: T1
source_artifact_id: null
target_artifact_id: null
relation_type: null
label: unknown
label_origin: null
evidence_locator: null
evidence_span: null
annotation_guideline_version: null
annotator_id: null
adjudicator_id: null
adjudication_status: pending
split_group_id: null
split: null
~~~

label_origin은 manual_independent, project_record, derived_rule, synthetic_holdout, model_generated 등을 구별한다. 파생 규칙과 모델 생성 라벨은 별도의 약한 감독/훈련 그래프에 저장하고 gold와 섞지 않는다. 근거: https://doi.org/10.1145/3458723 ; https://www.w3.org/TR/prov-o/

### 9.4 중복 제거와 분할

[제안] raw bytes SHA-256과 정규화 텍스트 SHA-256은 모두 보존한다. 정규화는 NFC, 줄바꿈 및 연속 공백 같은 표현상의 차이를 통제하되 숫자·부정·단위·조건·ID의 의미를 파괴하지 않는다. PDF/XML, 문장/구간, 원문/번역, 원 PROMISE/확장 PROMISE, 동일 프로젝트의 여러 공개 버전, 대화 겹침 창을 lineage root에 연결한다. 근접 중복은 토큰 n-gram Jaccard 또는 MinHash 후보로 검출하고 사람이 경계 사례를 판정한다. 임계값은 고정된 보편값이 아니라 개발 자료에서 선택하고 기록한다.

$$J(A,B)=\frac{|A\cap B|}{|A\cup B|},$$

A,B는 문서/문장의 정규화된 n-gram 집합이다. 정확 중복이나 근접 중복을 발견했다고 모두 삭제하면 희귀 유형이나 정상적인 반복 요구가 사라질 수 있으므로 중복 처리 목적을 분리한다. 평가 분할에서 같은 원천 그룹이 양쪽에 들어가는 것을 우선 차단한다.

$$Groups(train)\cap Groups(dev)=Groups(train)\cap Groups(test)=Groups(dev)\cap Groups(test)=\varnothing.$$

그룹은 프로젝트 및 원천 중복 그룹의 제약을 동시에 만족하게 만든 연결 성분으로 정의한다. 이 조건을 지킬 수 없으면 분할 자체를 불가능하다고 기록한다. 출처: https://doi.org/10.1016/j.patter.2023.100804 ; https://doi.org/10.1145/3458723 ; https://arxiv.org/html/2510.08622

| 벤치마크 | 권장 분할 | 이유 |
|---|---|---|
| CoEST FTLR | leave-one-project-out (4개 고정 프로젝트) | 교차 프로젝트 복원 |
| REQE | leave-one-project-out (5개 프로젝트) | 같은 요구사항에서 나온 요소를 격리 |
| PROMISE | project ID group CV, 소수 라벨 지원수 표시 | 학생 프로젝트 문체 및 템플릿 누설 방지 |
| PURE 자체 추출 | 원천 문서/프로젝트 disjoint | PDF, XML, 파생 문장 동일 그룹 |
| Dronology | 시간순 snapshot 또는 독립 프로젝트 외부 비교 | 한 프로젝트 내부 무작위 분할은 전이 시험 아님 |
| ARTA | 24개 프로젝트 그룹 분할, 정답 확인 후 | 문서·프로젝트별 공통 문체 |
| Luitel | 문서 분리 및 숨김 seed 고정 | 동일 원문이 개발과 테스트에 동시에 노출되지 않도록 |
| Inter2US | 공개 두 프로젝트 단위, 상호 교대 또는 하나 고정 | 겹치는 창·동일 스토리 누설 방지 |
| 내부 채팅 | 요청 묶음/작업·모듈/시간 버전 그룹 | 후속 정답과 미래 코드 노출 방지 |

비교는 같은 고정 split과 seed, 동일 계산/후보 예산을 사용한다. paired delta를 프로젝트 단위로 계산하고 각 프로젝트 값과 평균을 제시한다. 독립 프로젝트가 매우 적은 경우 불확실성이 크므로 독립성이 낮은 문장만을 부트스트랩해 좁은 신뢰구간을 만들어 내지 않는다. 여러 문서/프로젝트가 충분히 확보되면 그룹 단위 재표본추출을 사용한다. 제안의 근거: https://doi.org/10.1016/j.patter.2023.100804 ; https://doi.org/10.1109/RE59067.2024.00024

## 10. 에이전트 개발관리 지식 그래프에 적용할 계약

### 10.1 관계와 그래프 구분

[확립] RDF 1.1은 RDF 그래프와 명명 그래프로 구성되는 데이터셋을 정의하고, SPARQL은 속성 경로를 질의할 수 있으며, SHACL은 RDF 데이터의 shape 제약 위반을 검증할 수 있다. PROV-O는 생성 활동과 개체, 행위자, 출처 관계 표현을 제공한다. 근거: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/

[제안] TBox/RBox/ABox와 목적별 명명 그래프를 유지한다. 아래 관계명은 시스템의 기존 용어집과 매핑할 제안 예이며 확정된 표준 관계명이 아니다.

| 그래프 | 역할 |
|---|---|
| schema | 타입, 관계의 domain/range, 역관계, 허용 경로 |
| evidence | 원 요청 발화, 원천 위치, 스냅샷, 사실 ID |
| development | 결정, 설계 조각, 체크리스트, 코드 및 실행 기록 |
| candidate | 모델이 추론한 후보 링크 및 제안 수정 |
| benchmark_gold | 독립 주석·근거·판본·판정 |
| evaluation | 예측·실험 ID·점수·분할 manifest |
| adoption | 최종 승인 주체, 버전, 판정 이유 |

골드 그래프 접근은 평가기에만 허용한다. 단순 프롬프트로 읽지 말라고 지시하는 데 그치지 않고 시험용 그래프 조회 범위를 제한한다. 원천 데이터에 있는 명시 ID를 인덱싱하는 정상 실행과 평가에서 숨겨야 할 정답 간선의 범위를 구분한다.

가상 경로:

~~~text
Utterance@v
  -elicits-> Requirement@v
  -resolvedBy-> Decision@v
  -realizedBy-> DesignPiece@v
  -implementedBy-> CodeChange@commit
  -verifiedBy-> TestRun@run
  -judgedBy-> AdoptionVerdict@v
DesignPiece@v -requiresCheck-> ChecklistItem@v
TestRun@run -tests-> ChecklistItem@v
~~~

SPARQL의 개략적인 검증 예(제안 namespace는 실제 스키마에 맞춰야 한다):

~~~sparql
PREFIX ex: <https://example.org/reqbench/>
SELECT ?req ?test
WHERE {
  GRAPH ex:development {
    ?req ex:resolvedBy/ex:realizedBy/
         ex:implementedBy/ex:verifiedBy ?test .
  }
}
~~~

경로 존재는 그래프에 기록된 관계의 존재만 증명한다. 간선이 사실인지, 연결된 코드가 해당 요구를 충분히 구현했는지, 시험이 적합한지 자체를 증명하지 않는다. SHACL shape 또는 추가 SPARQL로 타입, 동일 기준판, 버전, 관계 중복 및 필요한 증거를 검사하며 의미 판정은 독립 검토한다. 버전이 다르면 임의로 동일 ID로 합치지 말고 supersedes 등 별도 관계를 둔다.

### 10.2 승인 분리, 설계–코드 이탈, 기계적 보완

[제안] 각 변경 c에 maker(c), reviewer(c), approver(c), testedCommit(c), adoptedCommit(c) 및 requirementVersion(c)를 기록한다. 검토 역할은 작성 역할과 독립해야 하며 최종 사람 승인 주체가 마지막 판단을 한다.

$$ValidApproval(c)=[maker(c)\ne reviewer(c)]\land[maker(c)\ne approver(c)]\land[testedCommit(c)=adoptedCommit(c)]\land EvidenceOK(c).$$

대괄호는 조건이 참이면 true인 논리식, EvidenceOK는 필요한 골드 아닌 실제 작업 증거·체크리스트·허용 경로가 검증됐음을 의미한다. 단순 에이전트 이름을 바꿔 동일한 작성 결과를 자기 검토하는 경우를 독립 검토로 간주하지 않는다. 자동 판정과 사람 최종 채택을 서로 다른 activity로 기록한다.

이탈 감지는 코드 변경에 연결된 이전 설계/결정 버전과 현재 코드 해시, 시험 대상 커밋의 불일치를 찾아 별도 상태로 만든다. 근거 부족이면 rejected로 단정하지 않고 needs_review로 표기한다. glossary의 canonical ID로 용어를 매핑하되 원문 표현을 유지한다. 의미가 불명확하면 매핑 후보와 신뢰 근거를 함께 저장한다.

작은 에이전트는 먼저 사실 슬롯 및 필요한 경로를 조회하여 누락 목록을 받는다. 근거가 확보된 슬롯만 채우고, 나머지는 not found 또는 unresolved로 넘긴다. 모델이 만들어 낸 후보와 독립 검토자 판정이 별개 노드로 남는다. 공개 RE 자료는 이런 승인 절차의 효과에 대한 완전한 벤치마크는 아니다. 공개된 전체 발화–결정–설계–코드–시험–사람 최종 채택 정답, 작성자/승인자 독립 판정 포함 자료: not found.

근거: https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://arxiv.org/html/2510.08622

### 10.3 자체 정답 시험 구성

| 시험군 | 입력 | 독립 정답 | 실패 예 |
|---|---|---|---|
| E1 발화→요구사항 | 채팅 묶음 | span+원자 요구+근거 ID | 희망/질문을 확정 요구로 잘못 채택 |
| E2 결정→설계 | 고정 결정 및 사실 K | 사실별 충족/누락/모순 | 장문 설계에 필수 예외 누락 |
| E3 설계→코드 | 기준 스냅샷+후속 변경 | 타입 지정 양성·음성·미판정 링크 | 문자열이 같은 다른 모듈 연결 |
| E4 코드→시험 | 동일 변경 커밋, 테스트 기록 | 적합 테스트 링크·버전 | 오래된 통과 테스트를 재사용 |
| E5 승인 | 역할·채택 기록 | 규칙별 참 위반 | maker가 reviewer/approver |
| E6 용어 통일 | 별칭, 원문, glossary 버전 | 올바른 개념 ID 또는 unresolved | 서로 다른 의미의 동형 단어를 합침 |
| E7 보완 | 실제 누락 또는 인위적 삭제 | 누락 사실 ID와 수정 후 기준 | 근거 없는 내용으로 슬롯 채움 |

실제 관측 결함과 인위적 주입 결함을 섞어 하나의 점수로 보고하지 않는다. 원자 사실은 삭제되기 전에 고정하고, 삭제 후에도 남은 문장에 같은 뜻이 있는지 확인한다. 잘못된 방향/관계/버전의 링크, 자기 승인, 용어 혼용, 불필요한 중복처럼 다양한 음성을 포함한다. 정답 검사기의 검증을 위해 일부 잘못된 답을 의도적으로 주입하는 unit test도 추가한다.

실제 채택된 수정 결과까지 평가하려면 최초 오류, 추천, 적용된 수정, 재검증, 판정이라는 시간순 기록이 필요하다. 그 전체를 공개 자료로 대체할 수 없으므로 내부 독립 gold가 필수라는 것이 본 보고서의 판단이다.

## 11. 데이터셋 선택 행렬과 도입 순서

표의 적합 등급은 본 보고서의 제안이다. ◎는 해당 과업의 핵심 주석이 있음, △는 파생·부분 정답이나 추가 주석 필요, —는 해당 과업 정답이 없음, ?는 확인 불가를 의미한다. 라이선스 검증은 모든 등급과 독립적인 gate다.

| 자료 | 추적 T1 | 추출 T2 | 속성 T3 | 결함 T4 | 누락 T5 | 발화 T6 | 우선순위 |
|---|---|---|---|---|---|---|---|
| FTLR 2021 | ◎ | — | — | — | — | — | 1 |
| PURE | — | △ | △ | △ | △ | — | 1 |
| PROMISE | — | — | ◎ | — | — | — | 1 |
| REQE 7867846 | △ | △ | ◎ | — | — | — | 1 |
| ReqORNot | — | ◎/△ | — | — | — | — | 1 |
| Inter2US | △ | △ | — | — | △ | ◎ | 1 |
| ARTA | — | — | — | ◎ | — | — | 2 |
| Luitel PURE | — | — | — | — | ◎(주입 용어) | — | 2 |
| Dronology | ◎/△ | △ | — | — | △ | — | 2 |
| LibEST | ◎(변형별) | — | △ | — | — | — | 2 |
| PROMISE_exp | — | — | ◎ | — | — | — | 3 |
| 자체 독립 gold (신규) | ◎ | ◎ | ◎ | ◎ | ◎ | ◎ | 필수 |

근거: https://zenodo.org/records/5449353 ; https://zenodo.org/records/7118517 ; https://zenodo.org/records/268542 ; https://zenodo.org/records/7867846 ; https://github.com/a66as/REFSQ2023-ReqORNot ; https://zenodo.org/records/20596692 ; https://zenodo.org/records/4266727 ; https://arxiv.org/html/2308.03784 ; https://dronology.info/datasets/ ; https://gitlab.com/SEMERU-Code-Public/Data/icse20-comet-data-replication-package ; https://doi.org/10.1145/3350768.3350776

[제안] 도입의 순서: 우선 레지스트리 및 라이선스 상태를 고정하고, 단순 TF-IDF·사전 규칙·다수 클래스와 모델을 비교하는 공개 기준 실험을 구현한다. 다음 단계에서 ARTA·누락 주입·Inter2US로 과업을 확장하고, Dronology import와 내부 결정·설계·코드의 경로 검증을 붙인다. 마지막으로 공개 자료와 별개인 시간 고정 내부 gold로 업무 전체를 비교한다. 합격 임계값은 기존 시스템과 비용·위험·사람 검토 능력에 따라 사전등록해야 한다. 모든 RE 과업에 통용되는 F1 합격 숫자나 공개 데이터셋 최소 크기: not found.

## 12. 조사 한계와 도입 시 확인할 사항

1. 논문·데이터 레코드의 표를 기준으로 실제로 보고된 수를 정리했고, 직접 압축 파일 전수 다운로드, 중복 정제, 원시 gold 재집계, 학습·실행은 하지 않았다. 레코드 MD5는 게시 메타데이터이며 SHA-256 검증은 미완료다.
2. 일부 Zenodo 응답 429, 논문 전체 접근 제한, 원 데이터 저작권 정보 불충분 때문에 일부 파일·라이선스·저자·분포는 not found로 남겼다. 특히 직접 확인하지 못한 음성을 만들어 채우지 않았다.
3. FTLR, REQE, PROMISE_exp, NoRBERT 등의 파생 관계가 있어 독립 코퍼스 합계는 본문 표를 단순 합산해 얻을 수 없다. 원시 파일을 이용한 중복률 전수 계산: not found.
4. 분류 라벨은 자료의 원래 시대·도메인·주석 목적에 종속된다. 한영 혼합 업무 채팅과 실제 개발 승인 그래프에 대한 외적 타당성은 아직 검증하지 않았다.
5. 본 보고서의 T1–T7 구분, 그래프 이름, 사실 충족 공식, 분할 방식, registry schema, 도입 우선순위는 사용자 상황에 맞춘 제안이다. 기존 저장소의 실제 온톨로지·코드와 대조하지 않았고 규격 그 자체라고 주장하지 않는다.
6. 공개 자료만으로 실제 요구사항의 전수 누락과 승인된 개발 전체 경로를 독립 판정할 수 있는 단일 gold: not found. 반드시 내부 기준 정답을 보완해야 한다.

## 13. 최종 권고–근거 대응표

| 우리 사례에 적용할 권고 | 직접 근거 URL |
|---|---|
| 문서 코퍼스와 과업별 gold를 분리하고 PURE를 추적 정답으로 쓰지 않는다. | https://doi.org/10.1109/RE.2017.29 ; https://zenodo.org/records/7118517 ; https://zenodo.org/records/5449353 |
| 추적 복원은 FTLR 프로젝트별 링크 기준으로 MAP·R@k 및 명시 음성/미판정을 관리한다. | https://doi.org/10.1109/ICSME52107.2021.00008 ; https://zenodo.org/records/5449353 ; https://nlp.stanford.edu/IR-book/ |
| 발화→요구사항 근거 연결은 Inter2US 공개 두 자료에서 먼저 시험하고 내부 채팅 gold로 확장한다. | https://doi.org/10.1109/RE68928.2026.00055 ; https://arxiv.org/html/2510.08622 ; https://zenodo.org/records/20596692 |
| 추출은 원문에서 요구와 비요구를 구분하도록 ReqORNot과 자체 PURE 주석을 사용한다. | https://doi.org/10.1007/978-3-031-29786-1_8 ; https://github.com/a66as/REFSQ2023-ReqORNot ; https://zenodo.org/records/7118517 |
| F/NFR·요소 분류와 실제 품질 결함을 분리하고 레거시 라벨을 유지한다. | https://zenodo.org/records/268542 ; https://zenodo.org/records/7867846 ; https://doi.org/10.1109/RE48521.2020.00028 ; https://www.iso.org/standard/78176.html |
| 문장 smell은 ARTA 수작업 주석을 사용하고 자동 규칙의 출력과 분리한다. | https://zenodo.org/records/4266727 ; https://doi.org/10.1007/s00521-024-09730-x |
| 누락 검출은 은닉 용어 복원과 알려진 사실 K의 충족률을 분리한다. | https://arxiv.org/html/2308.03784 ; https://doi.org/10.1007/978-3-031-29786-1_7 ; https://doi.org/10.1007/s10664-019-09693-x |
| 독립 주석·불일치·합의 전 IAA를 기록한다. | https://aclanthology.org/J08-4004/ ; https://doi.org/10.1109/RE59067.2024.00024 ; https://arxiv.org/html/2510.08622 |
| 원천 계보 및 판본·해시를 기록하고 문서/프로젝트 disjoint split과 중복 검사를 강제한다. | https://doi.org/10.1016/j.patter.2023.100804 ; https://doi.org/10.1145/3458723 ; https://developers.zenodo.org/ |
| Dronology로 유형 지정 연결 구조를 참고하되 의미 복원과 명시 ID import를 별도 시험한다. | https://dronology.info/datasets/ ; https://dronology.info/traceability/ |
| 스키마·사실·후보·gold·실행·승인을 서로 다른 목적 그래프로 분리한다. | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ |
| 문자열 매칭 대신 유형 지정 경로, 증거 및 판본을 검증하고 작성/승인 역할 제약을 독립 검사한다. | https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ |
| 공개 테스트 점수는 내부 실제 채택 효과를 대신하지 못하므로 사내 독립 gold 및 후속 시험을 둔다. | https://arxiv.org/html/2510.08622 ; https://arxiv.org/html/2308.03784 ; https://doi.org/10.1016/j.patter.2023.100804 |
