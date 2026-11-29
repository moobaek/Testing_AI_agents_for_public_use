---
id: R015-webgpt
question_id: R015
domain: requirements-engineering
source: webgpt
title: 요구사항 변동성과 범위 팽창 지표
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #15 — 수정·구체화·신규 범위를 구분한 변동성 지표로 개발 범위가 실제로 커지는지 확인한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R015 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R015 연구보고서 — 요구사항 변동성(Requirements Volatility)과 범위 잠식(Scope Creep)의 분리 계측

조사일: 2026-11-29. 대상: 대화로 요청을 받고 AI 에이전트가 설계·구현·검증을 수행하며 사람이 최종 채택을 결정하는 소규모 개발관리 시스템. 일반 웹 검색으로 학술 원문, 저자 소속기관 저장소, NASA 지침, PMI 문헌 및 W3C 명세를 확인했다. 딥리서치는 사용하지 않았다.

## 0. 요약 및 판정

**채택 권고: 요구사항 변경 자체를 실패 지표로 사용하지 말고, 변경량·약속된 범위의 증감·승인 여부·재작업 비용을 서로 독립된 축으로 계측한다.**

변경의 발생은 정보가 새로 밝혀지는 과정이기도 하다. 범위 잠식은 합의된 범위를 넘어서는 기능·작업이 적절한 승인 및 비용·시간·자원 영향 검토 없이 진행되는 문제로 정의하는 것이 이 시스템에 적합하다. PMI가 게재한 2009년 실무 논문 역시 승인된 범위 확대와 범위 잠식을 구별한다(https://www.pmi.org/learning/library/top-five-causes-scope-creep-6675). NASA의 SWE-200은 요구사항의 추가·삭제·수정 추세를 수집하도록 하고, SWE-053은 변경 통제를 요구한다. 두 지침을 함께 적용하면 계측과 승인 판단을 분리할 수 있다(https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695533/SWE-200%2B-%2BSoftware%2BRequirements%2BVolatility%2BMetrics ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges).

실증 결과는 조건부다. 호주 프로젝트 설문에서는 변동성 및 일정·예산 준수 사이에 음의 상관이 관찰되었지만, 금융 IT 포트폴리오에서는 높은 순성장률에도 성공한 프로젝트가 있었다. 초기 요구 도출 실험에서는 정제 자체가 상당량의 요구사항을 차지했다. 이 셋은 서로 다른 구성개념과 모집단을 측정하므로 모순으로 간주하거나 하나의 인과계수로 합치면 안 된다(https://opus.lib.uts.edu.au/bitstream/10453/2350/3/2004003534.pdf ; https://doi.org/10.1016/j.scico.2008.04.003 ; https://doi.org/10.1007/s00766-022-00383-7).

우리 시스템의 결론은 다음과 같다.

- 대화 발화는 요청 원본이며, 채택된 검증 가능 요구사항과 동일하지 않다.
- 원래 약속한 범위에 대한 오기 수정, 이미 합의된 의무의 명료화, 설계 조각 분할은 새로운 제품 의무를 만들어내지 않을 수 있다. 그럼에도 발생한 재작업은 숨기지 않는다.
- 새 범위를 제안하거나 실험하는 것은 허용한다. 승인되지 않은 변경이 실제 채택·배포·유효 기준선에 반영되는 경우는 별도로 경보한다.
- 사람이 매 단계 승인할 필요는 없다. 최종 채택 시점에는 정확한 변경 집합과 영향, 증거, 승인 권한을 함께 확인한다.
- 프로젝트별 임의 임계치보다 계측 누락, 승인 위반, 비교 가능한 기초 자료의 유무를 먼저 검증한다.

위 다섯 문장은 적용 설계 제안이다. 이 시스템의 실제 변경 건수, 비용 효과, 요구사항 단위별 위험 임계값: not found(내부 원장 실측을 제공받지 않았음).

## 1. 조사 범위 및 근거 수준

'확립'은 수학적 정의, 명시적인 표준/기관 요구, 또는 특정 연구가 실제로 보고한 결과를 뜻한다. 특정 연구에서 확인된 사실을 모든 프로젝트의 법칙으로 확대하지 않는다. '실무'는 표준·가이드의 운영 방식 또는 이 시스템의 설계 권고다. '논쟁/불확실'은 외적 타당성, 인과성, 보편적 임계값 등에 관해 근거가 부족하거나 상반되는 경우다. 아래의 새 산식과 RDF 스키마는 별도 표기가 없는 한 연구자가 제안하는 내부 계측 계약이지 국제표준의 의무 산식이 아니다.

### 1.1 지정 시작 자료 검증

| 자료 | 서지 및 확인 범위 | 접근 및 한계 |
|---|---|---|
| S1 | Shouki A. Ebad (2017), Towards Measuring Software Requirements Volatility: A Retrospective Analysis, Malaysian Journal of Computer Science 30(2), 99–116 | 지정 랜딩 주소 https://borneojournal.um.edu.my/index.php/MJCS/article/view/7033 직접 열기 실패. 대학 동일 논문 PDF https://ijeas.um.edu.my/index.php/MJCS/article/download/7033/4680 본문 및 식 (1), Fig. 2, 한계 확인. DOI https://doi.org/10.22452/mjcs.vol30no2.3 |
| S2 | Sharon McGee, Des Greer (2012), Towards an understanding of the causes and effects of software requirements change: two case studies, Requirements Engineering 17, 133–155 | 지정 원문 HTML 열람, 방법·분류·결과·한계 확인. https://link.springer.com/article/10.1007/s00766-012-0149-0 |
| S3 | Susan Ferreira, James Collofello, Dan Shunk, Gerald Mackulak (2009), Understanding the effects of requirements volatility in software engineering by using analytical modeling and software process simulation, Journal of Systems and Software 82(10), 1568–1577 | 지정 출판사 주소 https://www.sciencedirect.com/science/article/pii/S0164121209000557 직접 열기 403. 출판사 검색 노출 본문, ASU 서지 https://asu.elsevierpure.com/en/publications/understanding-the-effects-of-requirements-volatility-in-software-/ 및 논문 복제본 https://www.academia.edu/24031727/Understanding_the_effects_of_requirements_volatility_in_software_engineering_by_using_analytical_modeling_and_software_process_simulation 의 Table 5 교차 확인. DOI https://doi.org/10.1016/j.jss.2009.03.014 |

추가 검색은 requirements volatility, requirements churn, scope creep, requirements change taxonomy, function point growth, requirements change rework, empirical null results, requirements elicitation evolution, NASA baseline/traceability, RDF provenance/validation 등을 대상으로 했다. 체계적 문헌고찰(PRISMA)이나 메타분석이라고 주장하지 않는다. 일부 PDF 페이지 이미지 조회가 실패해 추출 본문을 사용했고, APSEC 2002 PDF의 조사 방법 및 결과 설명 페이지는 이미지도 확인했다. 비공개 원자료에 대한 독립 재현은 not found.

### 1.2 용어집 및 계측의 경계

| 용어 | 여기서 고정할 정의 |
|---|---|
| 발화 Utterance | 사람이 또는 지정 요청자가 남긴 원문. 변경하지 않는 증거 |
| 요청 Request | 발화로부터 분리한 문제·의도·요청 사항. 아직 의무가 아닐 수 있음 |
| 요구사항 Requirement | 합의 대상으로 관리되는 검증 가능한 제품 의무. 제안과 채택을 구분 |
| 범위 의무 Scope obligation | 합의된 수준에서 독립적으로 추가·제거 가능한 제품 행동/제약/인수 의무 |
| 기준선 Baseline | 특정 시점에 승인된 요구사항 버전과 범위 의무 집합, 해당 승인 및 측정 규약을 참조하는 불변 스냅숏 |
| 변경 묶음 Change set | 하나의 의사결정에 대해 함께 제안·검토·채택되는 논리적 변경의 집합 |
| 변경 원자 Change atom | 변경 묶음 안에서 하나의 계측 단위에 대해 하나의 연산과 의미 분류를 갖는 기록 |
| 변동성 Volatility | 명시된 관측 구간에서 요구사항 변화의 빈도 및 크기 |
| 총변경량 Gross churn | 추가·삭제·수정의 누적량. 부호 상쇄하지 않음 |
| 순성장 Net growth | 시작 대비 끝의 범위 크기 증감 |
| 범위 잠식 Scope creep | 적절한 권한의 범위 변경 승인 및 영향 검토 없이 범위를 넘어선 실제 작업·효력 발생. 이 보고서의 운영상 정의 |
| 재작업 Rework | 이미 수행한 산출물·작업을 바꾸거나 폐기하고 다시 수행한 노력. 새 기능의 최초 구현과 구분 |

NASA 요구사항 관리의 계층적 분해·추적·기준선 통제 원칙: https://www.nasa.gov/reference/6-2-requirements-management/ . 범위 잠식 정의의 실무 근거: https://www.pmi.org/learning/library/top-five-causes-scope-creep-6675 . 변화량과 크기의 구별 근거: https://link.springer.com/article/10.1007/s00766-012-0149-0 . 표의 프로젝트 고유 개체명과 운영 정의는 제안이다.

제품 범위(무엇을 납품할 것인가)와 프로젝트 작업 범위(이를 위해 무엇을 할 것인가)는 따로 기록한다. 예컨대 테스트 자동화 추가는 제품의 외부 행동을 바꾸지 않아도 승인된 작업 계획 밖의 노력일 수 있다. 반대로 제품의 성능 제한을 완화하면 요구사항 개수는 그대로지만 약속된 품질 의무는 변한다. 각 원자에 제품범위·작업범위 축을 명시해야 한다.

## 2. 경쟁 정의와 수식

### 2.1 단위와 경계

구간 W=[s,e), 길이 T=e-s(일 또는 주, 명시), 기준선 B0의 의무 집합을 R0, 시작·끝 활성 의무 집합을 Rs, Re라 둔다. N0=|R0|, Ns=|Rs|, Ne=|Re|. |X|는 집합 X의 원소 수. A,D,M은 W 동안 실제 효력이 발생한 추가, 삭제, 실질 수정 원자 수. 동일 의무의 반복 수정은 사건마다 한 번씩 세며, 한 변경 묶음의 여러 문구·속성 수정은 동일 의무에 대한 수정 한 번으로 정규화한다. 별도 S(순수 분할/병합), V(표현·버전만 바뀐 사건), X(분류 미결정)를 유지한다. 이러한 정규화는 본 프로젝트 제안이다. NASA는 항목 수와 변경 종류, 계측 시점을 명확히 하도록 권고한다(https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604413/Metrics%2B-%2BSoftware%2BMetrics%2BReport?showCommentArea=true&showComments=true).

요구사항 개수는 크기와 같지 않다. 기능점(FP) 등의 외부 크기 측정법을 사용하거나 사전에 고정한 의미상 의무 단위를 보조로 쓴다. 본 시스템에서 문서 조각 수, 그래프 노드 수, 커밋 수, 토큰 수는 제품 범위 단위가 아니다. 고정 가중치 w(r)는 단위당 사전 선언한 범위 점수(무차원)이며, 실제 시간·비용은 별도 계측한다. 기능점 자료의 실례: Kulk & Verhoef (2008) https://doi.org/10.1016/j.scico.2008.04.003 . 가중치의 최적값: not found.

### 2.2 주요 경쟁 산식

| 명칭·정의 | 식(분자/분모) | 단위 및 한계 | 출처 또는 판정 |
|---|---|---|---|
| 단순 추가·삭제·수정 | A, D, M | 건/W; 반복 발생 보존 | NASA SWE-200 https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695533/SWE-200%2B-%2BSoftware%2BRequirements%2BVolatility%2BMetrics |
| 총변경량 | C=A+D+M | 건/W; 모든 변경을 불량으로 뜻하지 않음 | NASA 분류를 이용한 본 계측 계약, 같은 URL |
| 기준선 대비 변동성 | RV0=100(A+D+M)/N0 | %; 100 초과 가능, 반복 사건 포함 | NASA SWE-053 §7.3의 기준선 상대 식 https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges |
| 구간 시작 대비 변동성 | RVs=100C/Ns | %/W; 급성 변화에 민감, 창마다 분모 달라짐 | 제안; SWE-200의 기간별 계측 취지, 위 URL |
| 순증가 건수 | G=A-D=Ne-Ns | 의무 수; 동일 단위/포함 규칙, 의미 보존 분할과 재분류 별도라는 조건 | 항등식; 시작·끝 크기 비교의 관련 실증 https://doi.org/10.1016/j.scico.2008.04.003 |
| 순성장률 | g=100(Ne-Ns)/Ns | %; 수정 및 상쇄되는 변화에 둔감 | 같은 URL의 크기 변화 개념을 적용한 정의 |
| 변경된 고유 기준선 의무 비율 | H0=100|{r∈R0: W에서 r이 수정·삭제됨}|/N0 | %; 0–100, 신규 의무는 별도 | 제안; NASA 안정성 계측 https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695533/SWE-200%2B-%2BSoftware%2BRequirements%2BVolatility%2BMetrics |
| 버전 두 개 간 추가/삭제 비율 | J=100|Rs△Re|/|Rs∪Re| | %; 중간 변경 및 수정 누락 | Ebad 2017 식을 집합으로 재표현 https://doi.org/10.22452/mjcs.vol30no2.3 |
| 버전 두 개 간 수정 포함 비율 | Jm=100(Aend+Dend+Mend)/|Rs∪Re| | %; 동일 ID의 끝 상태 기준 수정만 포함, 각 의무 한 번 | 제안; Ebad 원식과 구별 |
| 시간 보정 사건율 | F=C/T | 건/일 또는 건/주 | 제안; NASA 기간 계측 |
| 노출량 보정 | I=100C/E, E=∫_s^e N(t)dt | 100 의무-일당 사건; 분모가 창 내부에서 변할 때 활용 | 제안; 직접 검증 문헌 not found |
| 복합 월간 순성장률 | r=100[(S_e/S_s)^(1/m)-1] | %/월, 크기 S>0, m>0개월 | Kulk & Verhoef 2008 식 (3),(4) https://doi.org/10.1016/j.scico.2008.04.003 |
| 비용 상대 변동성 | RVcost(r)=100Σ(Crev-Cunused)/C0(r) | %; 변경 규모·추정 비용 기준, 횟수 지표와 다름 | McGee & Greer 2012 §3.2.2 https://link.springer.com/article/10.1007/s00766-012-0149-0 |

기호: △는 대칭차, ∪는 합집합. Aend=|Re\Rs|, Dend=|Rs\Re|, Mend는 양쪽에 존재하는 동일 의무 중 의미가 달라진 고유 수. N(t)는 시간 t에 활성인 계측 의무 수, E는 의무×일(주 단위라면 의무×주). S_s,S_e는 동일 방식으로 계측한 시작·끝 기능 크기(예 FP), m은 관측 기간의 월 수. Crev는 수정된 작업의 비용, Cunused는 이전 추정 중 아직 쓰지 않아 대체 가능한 부분, C0(r)는 해당 요구사항의 초기 비용 추정(같은 단위; 예 인일). 합계는 변경별. 분모 0, 데이터 누락 또는 기준선이 아직 없는 경우 0%가 아니라 NA/not found로 표시한다.

**Ebad 원식의 정확한 해석.** 논문의 변수 O=이전 버전 UC(use case) 수, N=새 버전의 신규 UC 수, R=이전 버전에서 제거된 UC 수이며 식 (1)은 RV=(N+R)/(N+O), O>0, N≥0, 0≤R≤O. 이 값은 0~1의 비율로, 위 표 J는 이를 백분율로 표현한 것이다. 수정 유형을 인식하지만 원식에서 제외했다. JHotDraw 5.1→5.2는 (19+18)/(130+19)=0.25, 5.2→5.3은 (63+29)/(131+63)=0.47(논문 Fig.2의 반올림). 단일 프로젝트의 후향적 UC 역추출 및 아키텍처 안정성 결과와의 일치만 확인했으며, 수정·버그 수정 혼입을 연구 자체가 한계로 제시한다. 따라서 이 시스템에서 수정까지 포함한 Jm을 Ebad가 검증했다고 주장할 수 없다. 원문: https://ijeas.um.edu.my/index.php/MJCS/article/download/7033/4680 .

**Kulk/Verhoef의 순성장과 총변경량 차이.** 같은 크기에서 요구사항을 대량 교체하는 경우에도 끝점 크기만 사용한 복합 성장률은 0이다. 복합 월간율은 다음과 같다.

$$S_e=S_s(1+r/100)^m,\qquad r=100[(S_e/S_s)^{1/m}-1]$$

이 식의 'volatility'는 여기서 말하는 gross churn이 아니라 부호가 있는 순성장률이다. 2개월 동안 100→120→100이면 최종 r=0, 하지만 총 크기 이동은 40이다. 중간 기록을 보존해야 한다. 원문 §3: https://research.vu.nl/ws/files/100776041/221015.pdf .

**비용 상대 지표.** McGee/Greer는 단순 변경 횟수 대신 요구사항의 처음 추정 비용을 기준으로 변화량을 정의했다. 우리 시스템에서는 예정된 새 기능의 최초 구현과 기존 산출물의 재작업을 별도 필드로 저장하고, 시간·토큰·컴퓨팅 비용의 서로 다른 단위를 더하지 않는다. 동일 단위의 비용 원장으로 변환하는 경우에만 합산한다. 원문: https://link.springer.com/article/10.1007/s00766-012-0149-0 .

### 2.3 수치 예시(가상 데이터, 외부 실증값 아님)

기준선과 시작 모두 100개의 고정 범위 의무. 7일간 A=8, D=5, M=12. 그 중 12번 수정은 9개 의무에 일어났으며, 삭제한 5개와 겹치지 않는다고 가정한다. 신규 8개도 모두 남아 있다. 끝은 103개. 분할·병합 3건 및 포맷 수정 10건은 독립 기록한다.

- C=25건, RV0=25%, g=+3%, H0=14%.
- F=25/7=약 3.57건/일.
- 끝점 수정이 9개이면 Jm=100×(8+5+9)/(100+8)=20.37%. J=12.04%. 반복 수정 3건 차이는 사건 원장에만 나타난다.
- 한 문장을 10개로 분할하더라도 의무의 의미 집합이 그대로라면 범위 크기는 증가하지 않는다. 문서 구조 변경만 보고한다.
- 신규 8개 중 6개가 권한에 의해 승인되었고 2개가 무승인으로 실제 채택되었다면 승인 확대 6, 무승인 확대 2다. 승인된 삭제가 5이면 승인 순변화 +1, 무승인 순변화 +2로 합계 +3이다.

원래 요구사항이 0개인 신규 프로젝트는 발생 건수만 집계하고 비율은 NA. 고정 분모와 이동 분모를 함께 표기하며 기준선 ID·창 길이·계측 버전을 보존한다.

## 3. 경험적 근거: 규모와 결과, 반대 증거

### 3.1 연구 비교표

| 저자·연도·학술지/학회 | 연구 설계·모집단 | 결과 및 효과 크기 | 해석·제한 |
|---|---|---|---|
| Zowghi & Nurmuliani, 2002, APSEC | 호주 기업 430곳 설문 발송, 회신 92, 적격 완료 52 프로젝트; 최근 종료 프로젝트에 관한 회상 설문 | 변동성 vs 일정 준수 r=-0.41, p<0.004; 예산 준수 r=-0.31, p<0.05 (Table 2) | 일정·예산 결과는 0/1, RV는 PCA 기반 설문 구성개념. 인과 효과나 변경 1건당 비용 아님. https://opus.lib.uts.edu.au/bitstream/10453/2350/3/2004003534.pdf ; https://doi.org/10.1109/APSEC.2002.1182970 |
| Nurmuliani, Zowghi & Fowell, 2004, ASWEC pp.28–37 | 산업 변경요청 기록 사례 | 고객/시장 변화, 개발자의 제품 이해 증가, 조직 정책 등이 원인; 명세 완료와 기능 명세 검토 시 변동성 증가 | 변경의 이유와 시기를 구분해야 함. 원문 PDF 접근 제한; 상세 효과 계수 not found. https://opus.lib.uts.edu.au/handle/10453/2603 ; https://doi.org/10.1109/ASWEC.2004.1290455 |
| McGee & Greer, 2012, Requirements Engineering | 정부 부문 단일 개발 프로젝트, 16개월, 240 요구사항, 연관된 두 사례 분석, 282 변경 기록 | 전체 4,222 인일 중 변경 관련 2,405.5 인일(비율 약 57.0%, 본 보고서 계산); 의존도와 비용 상대 변동성 Spearman rho=0.587, p<0.01. 업무 복잡성과 유의 관계 없음; 업무 신규성 vs 전체 변동성 rho=0.08, p>0.05 | 57%는 원 논문의 변경 비용 집계 비율이며 순수 낭비 또는 초과비용의 인과 추정 아님. 두 사례는 같은 프로젝트 자료이며 독립 반복 아님. https://link.springer.com/article/10.1007/s00766-012-0149-0 |
| Kulk & Verhoef, 2008, Science of Computer Programming 72(3), 136–175 | 은행·보험의 저위험 IT 하위 포트폴리오 84개, 합계 약 16,500 FP | 성공 프로젝트 중 월간 순성장률 5% 초과 사례가 21% 이상. Table 5 부호 있는 월간율 중앙값 0%, 평균 0.903%, 사분위 -3.553%~+3.708% | 규모·기간·조직 하위 집단에 따라 결과가 달라짐. 저위험 표본 선택, 생존/선택 편향. 보편적 5% 실패선의 반증 사례이지 5% 안전선 아님. https://research.vu.nl/ws/files/100776041/221015.pdf ; https://doi.org/10.1016/j.scico.2008.04.003 |
| Ferreira, Collofello, Shunk & Mackulak, 2009, Journal of Systems and Software | 설문 기반 시스템 다이내믹스 모형, 기준과 변동성 위험 실현 각각 100회 실행 | 아래 표 참조. 크기, 인일, 기간, 결함밀도 증가 | 실제 200개 프로젝트의 관측이 아니며 모형 가정·입력분포에 조건부. https://doi.org/10.1016/j.jss.2009.03.014 ; https://www.academia.edu/24031727/Understanding_the_effects_of_requirements_volatility_in_software_engineering_by_using_analytical_modeling_and_software_process_simulation |
| Ferreira, Shunk, Collofello, Mackulak & Dueck, 2011, Journal of Software Maintenance and Evolution 23(5), 375–393 | 프로젝트 관리자와 개발 실무자 300명 이상 설문 | 일부 RE 기법·성숙도와 변동성 관련. 일부 유형의 프로토타입은 기대와 달리 후반 변동성이 높은 것과 연관 | 개별 효과 크기 및 조정 모델 전문 확인 not found; 2009 논문과 동일 연구계열로 독립 재현 취급 금지. https://doi.org/10.1002/smr.515 ; https://asu.elsevierpure.com/en/publications/reducing-the-risk-of-requirements-volatility-findings-from-an-emp/ |
| Peña & Valerdi, 2015, Systems Engineering 18(1), 59–70 | 문헌 및 5개 워크숍 전문가 판단, COSYSMO 맥락 | 기능 크기·재작업 노력, 생애주기 후반 및 변경 유형의 영향이 다를 수 있음 | 현장 무작위 실험 아님. 적용 가능한 유형별 인일 계수 not found. https://doi.org/10.1111/sys.21288 ; https://experts.arizona.edu/en/publications/characterizing-the-impact-of-requirements-volatility-on-systems-e/ |
| Weiss & Basili, 1985, IEEE Transactions on Software Engineering SE-11(2) | SEL 5개 프로젝트에 계측법 적용, 그중 3개 자료 보고; 코드 기준선 이후 시험 이전 변경 | 전체 변경의 75% 초과가 1일 이하; 변경 요구가 많아도 요구 오해의 빈도가 그에 비례해 증가하지 않았음 | 전체 소프트웨어 변경의 통계이지 요구사항 변경만의 통계가 아님. 역사적 모집단. https://www.cs.umd.edu/users/basili/publications/journals/J24.pdf |
| Ferrari, Spoletini & Debnath, 2022, Requirements Engineering 27, 489–519 | 가상 고객과의 면담 및 앱스토어 탐색, 분석자 역할 참가자 30명 실험 | 면담 후 스토리 중 기존 내용 보존 30–38%, 정제 54–63%, 완전히 새로운 아이디어 12–20%로 보고; 앱스토어 탐색 후 이전에 없던 범주 최대 42% | 초기 요구 도출의 공동 생성 효과; 실제 납기/원가 효과는 측정하지 않음. https://link.springer.com/article/10.1007/s00766-022-00383-7 |
| Ebad, 2017, MJCS | JHotDraw 3개 버전 | UC 추가·삭제 상대 변화량 0.25→0.47 | 수치 일관성의 제한적 검증, 재작업·비용 예측 효과 not found. https://ijeas.um.edu.my/index.php/MJCS/article/download/7033/4680 |
| Stark, Oman, Skillicorn & Ameele, 1999, Journal of Software Maintenance: Research and Practice 11(5), 293–309 | 유지보수 릴리스 관리 사례(초록 확인) | 승인 후 추가·삭제·수정의 비용·일정·품질 영향 관리 강조 | 정확한 표본·효과 크기 원문 검증 not found. https://onlinelibrary.wiley.com/doi/abs/10.1002/%28SICI%291096-908X%28199909/10%2911%3A5%3C293%3A%3AAID-SMR198%3E3.0.CO%3B2-R |

### 3.2 S3 시뮬레이션 결과를 실제 관찰 효과와 분리

Ferreira et al. (2009) Table 5의 평균과 표준편차(SD). 시작 규모 400 FP, 계획 일정 408일. 각 조건 100회 시뮬레이션. 아래 변화율은 보고된 평균에서 본 보고서가 계산했다: Δ%=100(변동성 조건 평균-기준 조건 평균)/기준 조건 평균.

| 지표 | 기준 평균 (SD) | 변동성 조건 평균 (SD) | 평균 상대 차이 |
|---|---:|---:|---:|
| 최종 기능점 | 400 (0) | 499.9 (82.0) | +24.98% |
| 개발 노력 인일 | 4107.6 (35.9) | 6208.2 (1398.1) | +51.14% |
| 총 기간 일 | 452.4 (4.3) | 634.0 (132.8) | +40.14% |
| 릴리스 결함/FP | 0.753 (0.013) | 0.894 (0.075) | +18.73% |

변동성 조건에서 최종 크기는 382~788.3 FP로, 모든 실행에서 범위가 증가한 것은 아니었다(93/100은 증가). 이 결과는 변동성 위험 요인들을 켠 모형의 동작을 정량화한다. 범위 증가, 재작업, 압력, 사기 등의 경로가 동시에 달라졌으므로 변동성 한 단위의 고립된 인과효과로 읽지 않는다. 모델에서 비용은 사람의 노력 인일이며, AI 실행 비용이나 총 재무 비용이 아니다. 원문 Table 5 https://www.academia.edu/24031727/Understanding_the_effects_of_requirements_volatility_in_software_engineering_by_using_analytical_modeling_and_software_process_simulation ; 출판사 DOI https://doi.org/10.1016/j.jss.2009.03.014 .

### 3.3 상반되는 결과의 올바른 해석

1. 일정 준수와 음의 상관이 있다는 연구는 높은 순성장률에도 성공하는 프로젝트가 존재한다는 연구와 동시에 참일 수 있다. 첫 연구는 설문 RV와 이진 결과를, 후자는 시간 보정된 기능점 순성장을 분석한다. 규모·기간·모집단도 다르다(위 Zowghi 2002 및 Kulk 2008).
2. 단일 프로젝트 McGee/Greer에서 조직·비전 요인의 변경당 중앙 비용이 명세·해결책 요인보다 큰 방향이었지만 조직 대 비전 차이는 유의하지 않았다(p>0.05). 명세 명료화는 건수가 많아도 비용 구조가 다를 수 있다. 업무 복잡성·기술 복잡성·신규성의 결과도 일관되지 않는다. 의존도가 상대적으로 일관된 상관 요인이었을 뿐 보편적 예측 법칙은 아니다(https://link.springer.com/article/10.1007/s00766-012-0149-0).
3. 초기 탐색과 후반 채택 변경은 분리한다. 초기 요구의 큰 변화를 관찰한 Ferrari 2022와 후기 변경을 주의하라는 NASA 지침은 적용 시점이 다르다. 새 지식 자체를 페널티로 삼으면 사용자 의도를 충족하지 못할 가능성이 있으므로, 본 프로젝트는 학습 사건을 긍정·부정 판정 없이 별도 표시한다(https://doi.org/10.1007/s00766-022-00383-7 ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695533/SWE-200%2B-%2BSoftware%2BRequirements%2BVolatility%2BMetrics).

확립: 특정 연구의 수치와 표준의 요구. 실무: 비용·시기·승인·의존성을 함께 기록하는 것. 논쟁: 임계값을 넘으면 반드시 실패한다는 주장, 모든 변화의 비용이 같다는 주장, 높은 변동성의 제거가 항상 성과를 개선한다는 주장. 특히 AI 중심 소규모 인간 최종 판정 조직에 대한 직접적인 인과계수 및 독립 재현 결과: not found.

## 4. 변경 이유·승인·분할·버전 분류

### 4.1 문헌 분류의 이식

McGee & Greer (2012)의 변경 원천 다섯 영역은 시장(Market), 조직(Organisation), 비전(Vision), 명세(Specification), 해결책(Solution)이다. 시장·조직은 외부/고객 조직 상황, 비전은 해결할 문제·제품 방향, 명세는 이미 정해진 문제의 이해 및 명세 개선, 해결책은 기술적 구현 변화에 가깝다. 이 논문의 범주와 Nurmuliani 사례의 변경 이유는 일대일이 아니다. 원인과 결과를 분리한다. https://link.springer.com/article/10.1007/s00766-012-0149-0 ; https://opus.lib.uts.edu.au/handle/10453/2603 .

우리 시스템은 다음 다차원 분류를 채택하는 것이 좋다. 각 차원은 독립이며, 변경 원자는 하나의 의미 효과를 갖는다. 복합 변경은 원자로 분해한다.

| 차원 | 값 | 판단 근거 |
|---|---|---|
| 원천 sourceDomain | MARKET, ORGANISATION, VISION, SPECIFICATION, SOLUTION, UNKNOWN | 왜 변화가 시작되었는가; 복수 보조 원천 허용 |
| 이유 reason | NEW_NEED, PRIORITY_SHIFT, REGULATION, DISCOVERY, OMISSION, ERROR, AMBIGUITY, DESIGN_IMPROVEMENT, REDUNDANCY, UNKNOWN | 이유와 관측 증거 |
| 연산 op | ADD, DELETE, MODIFY, SPLIT, MERGE, METADATA, RESTORE | 버전·계측 단위의 상태 전이 |
| 의미 효과 semanticEffect | EXPAND, REDUCE, SUBSTITUTE, CORRECTION, CLARIFICATION, STRUCTURAL, UNKNOWN | 제품 의무의 변화 |
| 승인 approvalState | PROPOSED, APPROVED, REJECTED, DEFERRED, REVOKED, UNKNOWN | 해당 변경 묶음/해시/버전에 대한 유효 결정 |
| 효력 implementationState | DRAFT, SANDBOX, INTEGRATED, RELEASED, BASELINED, REVERTED | 실제 언제 어디에 효력이 발생했는가 |
| 시기 phase | DISCOVERY, BASELINED, DESIGN, IMPLEMENTED, VERIFIED, ADOPTED | 변화 직전 산출물 성숙도, 릴리스별 |
| 작업 종류 workType | FIRST_IMPLEMENTATION, REWORK, VERIFICATION, DISCOVERY, GOVERNANCE, UNKNOWN | 시간/비용 귀속 |

근거: 문헌의 원천 및 이유 분류는 McGee/Greer와 Nurmuliani, 승인·기준선 처리는 NASA, 실제 운영 코드는 자체 제안이다. https://www.nasa.gov/reference/6-2-requirements-management/ ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges .

### 4.2 명료화·오류수정·확대의 판정 계약

기준선이 정한 제품 행동의 의무를 O_before, 변경 후 의무를 O_after로 표기한다. 이들은 실행 가능 인수 조건과 범위 제약으로 표현되는 의미 단위 집합이다. 단순 텍스트 집합이 아니다. 증거와 검토에 따라 등가 관계를 판단한다. 기계적 의미동치 판정의 완전한 알고리즘: not found.

| 상황 | 의미 효과 | 승인의 처리 |
|---|---|---|
| 이전 합의에서 요구한 CSV 내보내기의 필드명 오기 수정 | CORRECTION | 이전 승인 원본·오기 증거, 변경 버전 검토 |
| 이미 합의된 계산식의 단위를 명시하고 기존 합격 판정이 그대로 | CLARIFICATION | 이전 의도 및 인수 조건의 등가 증거 |
| CSV에 더해 XLSX, 이메일 전송 추가 | EXPAND | 새 인수 의무 및 영향 승인 필요 |
| 합의된 95% 정확도에서 90%로 완화 | REDUCE 또는 품질의무 변경 | 요구 개수 변화 없더라도 승인 필요 |
| CSV를 PDF로 교체 | SUBSTITUTE | 제거와 추가 의미를 둘 다 기록, 승인 필요 |
| 한 요구를 여러 검증 조각으로 쪼갬 | STRUCTURAL | 부모·자식 계승, 등가/커버리지 검증, 범위 증감 0 |
| 누락된 안전 의무의 발견 | 근거 있으면 CORRECTION 또는 EXPAND | 법규·상위 의무의 이전 유효 시점 확인, 비용 발생은 별도 |
| 의도 증거 없이 에이전트가 편의를 위해 추가 기능 구현 | EXPAND 또는 UNKNOWN | 격리 상태이면 제안/실험; 실제 채택되면 승인 위반 또는 미확정 경보 |

CORRECTION은 원문 기준선의 잘못된 표현 또는 구현이 이미 승인된 의도에 맞도록 돌아오는 경우다. 그 이전 의도는 날짜가 있는 발화·결정·상위 요구·검증 규칙으로 입증해야 한다. "버그 수정"이라고 스스로 라벨링한 것만으로는 충분하지 않다. 새로 발견된 필요라도 이전 범위 의무에서 파생된다고 입증되지 않으면 신규 범위 후보로 남긴다. CLARIFICATION은 기존 의무와 인수 판정이 의미상 같거나 이미 승인된 미해결 세부 결정을 명시하는 경우다. 후자의 경우 불확실성 해소로 별도 표시하며 이전 승인의 위임 한계를 확인한다. 수정이라도 실제 재작업 비용은 기록한다. 의미 효과 판정 규칙은 본 보고서 제안이며, 구별의 문헌 근거는 McGee/Greer의 vision/specification 구별, Ferrari의 refinement/novelty 구별이다(https://link.springer.com/article/10.1007/s00766-012-0149-0 ; https://doi.org/10.1007/s00766-022-00383-7).

### 4.3 범위 승인과 최종 인간 판정

NASA의 요구사항 관리 프로세스는 승인된 기준선에 대한 변경 영향 평가 및 승인 권한을 제시한다(https://www.nasa.gov/reference/6-2-requirements-management/). Scrum Guide 2020(Schwaber & Sutherland)은 목표를 지키면서 학습에 따라 제품 책임자와 범위를 명료화·재협상하는 운영을 허용한다(https://scrumguides.org/scrum-guide.html). 우리 팀은 이 원칙을 CCB를 크게 조직하지 않고 적용한다.

권고 상태 전이: 요청 → 요구 초안 → 변경 묶음 → 영향 분석 → 격리 구현/시험 → 독립 검토 → 인간 채택/보류/반려 → 유효 기준선. 자동 실험은 승인된 작업 예산·권한 안에서 진행 가능하되 실제 배포/기준선/사용자 의무의 효력은 인간 결정 또는 사전에 문서화한 위임 정책을 통과해야 한다. 사용자의 '변경 제작자와 승인자가 달라야 한다'는 제약을 강제한다.

승인 객체에는 approverID, role, authorityPolicyVersion, decisionTime, changeSetDigest, priorBaselineID, candidateBaselineID, cost/schedule/quality/security impact, accepted trade-off, evidence IDs, expiry/revocation을 저장한다. 승인 해시가 달라지면 재승인한다. 최종 승인이 늦게 이루어진 경우 과거 미승인 실효 구간을 삭제하지 않는다. 독립 검토가 끝났다고 인간의 범위 승인까지 완료된 것으로 간주하지 않는다. 이 상세 계약은 자체 설계 제안이다.

### 4.4 분할·병합·이름 변경·삭제의 정규화

불변 requirementID와 버전별 revisionID를 분리한다. 측정 수준을 기준선에서 잠근다. requirementID는 논리적 동일성을 나타내고, scopeUnitID는 계측 대상인 상위 의무를 나타낸다. 요구사항을 두 조각으로 분할할 때 두 자식이 원래 의무의 인수조건을 모두 커버하고 새로운 의무를 만들지 않으면 원래 scopeUnitID를 유지한다. 병합 시에는 기존 단위들을 alias로 지우지 않고 mapping을 보존한다. 서로 다른 두 의무를 한 문장으로 합쳐도 의무 두 개를 유지한다. 중복 의무로 판명된 경우 기준선 단위의 오류수정 사건과 이전 계산에 대한 재표시를 남긴다.

버전 생성 사건과 제품 의미 사건을 별도 계측한다. 재생성/서식/용어 표준화만 이루어지면 METADATA 또는 STRUCTURAL. 삭제는 tombstone/invalidation을 남겨 이전 상태를 복원 가능하게 한다. 삭제 후 재도입은 새 의미 추가 또는 RESTORE로 기록하고 기존 이력을 연결한다. 대체는 동일 개수일지라도 제품 의무의 추가·제거를 각각 기록한다. 이벤트와 최종 스냅숏 간 관계는 W3C PROV-O의 Entity, Activity, Agent, wasRevisionOf, wasGeneratedBy, used, wasInvalidatedBy 등을 활용한다. https://www.w3.org/TR/prov-o/ . 범위 단위 계승은 PROV-O가 직접 정의하지 않는 도메인 확장이다.

## 5. 지표 게임 및 통계적 함정

다음은 일반적 위험을 본 시스템의 산식에 대입해 구성한 실패 시나리오와 대응이다. 특정 AI 팀에서 이 조작의 발생률이나 손실 실측값: not found.

| 실패·조작 방법 | 왜 잘못되는가 | 차단·검증 |
|---|---|---|
| 요구 쪼개기 | 큰 요구 1건을 100건으로 만들면 분모·추가수 왜곡 | 고정 scopeUnitID, 요구 조각/의무 집계 이원화, 의미 커버리지 검토 |
| 병합·이름 변경으로 변경 숨김 | ID만 새로 주거나 하나로 합치면 수정/삭제를 은폐 | 이전 버전·계승 관계 필수, 문구 유사도는 후보 생성에만 사용 |
| 분모를 계속 키움 | 기준선 10개에 10변경은 100%, 끝의 20개를 분모로 하면 50% | 고정 N0와 창 시작 Ns 모두 보고, 분모·범위·기간 표기 |
| 기준선 재설정 | 불리한 누적값을 릴리스 기준선 갱신으로 지움 | 최초 릴리스 약속과 현재 승인 기준선 동시 유지, 변경 연결 |
| 순증가만 사용 | 20 추가·20 삭제면 0%, 재작업은 클 수 있음 | C와 g 및 중간 사건 기록 |
| 스냅숏만 비교 | 중간 수정·철회·복구 누락 | append-only 원장, endpoint와 event 지표 병행 |
| 생존자 편향 | 완료·채택된 항목만 집계하면 반려/폐기/실패 작업 누락 | 모든 제안, 시도, 삭제, 취소 포함; 생산 효력과 시도 분리 |
| 정제=새 범위 | 학습을 억제하거나 반대로 신규 의무를 정제로 숨김 | 의미 변화·인수 조건·원천 승인 근거를 독립 검토 |
| '수정' 남용 | 신규 역할·품질·지원 환경을 기존 ID 수정으로 감춤 | 의미 효과 축과 의무 변경 원자를 별도 계산 |
| 재작업 명칭 변경 | '새 구현'으로 비용 분류 바꿈 | 이전 작업 산출물/실행에 대한 재작업 링크, 미귀속 별도 표시 |
| 한 사건 중복 동기화 | 에이전트가 같은 결과를 반복 보고해 건수 증가 | 안정적 eventID+idempotency key, 원본 커밋/버전 해시 |
| 늦은 승인 소급 | 과거 위반이 오늘 승인으로 사라짐 | 효력시간·기록시간·승인시간 분리, 과거 경보 불변 |
| 무승인 고의 미기록 | 요구 그래프에는 없으나 코드에 새 행동 구현 | 배포/테스트/코드 변경에서 역추적, 미확인 변경 별도 조사 |
| 문서 길이 보상 | 텍스트 많이 쓰면 완전성 높다고 오판 | 알려진 사실의 필수 필드·근거 충족률을 측정 |
| 성공 기준의 사후 변경 | 종료 후 납기·비용 목표 재정의 | 원래 계획·승인 변경 계획·실적 3개 보존 |

문헌 근거: NASA의 계측 단위·기준선·추적 규칙(https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604413/Metrics%2B-%2BSoftware%2BMetrics%2BReport?showCommentArea=true&showComments=true ; https://www.nasa.gov/reference/6-2-requirements-management/), Ebad의 수정 누락 및 버그 혼입 한계(https://ijeas.um.edu.my/index.php/MJCS/article/download/7033/4680), Kulk의 끝점 성장률·중간 churn 구별(https://doi.org/10.1016/j.scico.2008.04.003), Ferrari의 요구 정제 관찰(https://doi.org/10.1007/s00766-022-00383-7). 표는 그 근거에서 파생한 방어 설계이며 각각의 공격을 실증한 연구라고 주장하지 않는다.

## 6. 그래프 기반 변경 원장

### 6.1 TBox/RBox/ABox 설계 제안

기존 온톨로지의 클래스와 관계 명칭이 확정되었다는 가정은 하지 않는다. 아래는 매핑할 논리 스키마다. TBox는 클래스·제약, RBox는 관계의 의미, ABox는 인스턴스이며 프로젝트의 기존 명칭과 URI를 사용한다.

| 노드 종류 | 식별자/주요 속성 |
|---|---|
| Utterance, Request | 원문 ID, 발생시각, 원문 해시, 발화자 |
| ScopeUnit, Requirement, RequirementRevision | 고정 의무 ID, 논리 ID, 버전 ID, 원문/검증 규칙, 의무 계층, 상태, hash |
| Baseline | baselineID, 이전 baselineID, 유효시각, 승인 버전의 집합, metricSpecVersion |
| ChangeSet, ChangeAtom | eventID, idempotencyKey, changeSetDigest, op, reason, sourceDomain, semanticEffect, before/after, scopeUnit, effectiveAt, recordedAt |
| Decision, Review | makerID, reviewerID, approverID, 역할, decisionTime, verdict, exactDigest, 권한 정책 버전 |
| DesignPieceRevision, ChecklistItem | 대상 요구 버전, 기준·검증 계약 버전, 설계 조각 hash |
| CodeChange, TestRun, Adoption | commit/tree hash, 코드 단위, 테스트 입력/실행 결과 및 hash, 실제 채택 버전 |
| EffortRecord | 원장 행 ID, 시간/비용 단위, 작업 유형, 사건에 배분된 양 |
| Evidence, GlossaryTerm | 출처 URL/내부 URI, 원문 시각 및 hash, 통제 용어 IRI |

관계 방향 제안: Utterance ← derivedFrom — Request ← addresses — RequirementRevision ← targets — ChangeAtom; ChangeSet → hasAtom → ChangeAtom; Decision → approves → ChangeSet; Baseline → includesRevision → RequirementRevision; DesignPieceRevision → satisfies → RequirementRevision; CodeChange → implements → DesignPieceRevision; TestRun → verifies → RequirementRevision, TestRun → testsCommit → CodeChange; Adoption → adopts → ChangeSet, Adoption → adoptsCommit → CodeChange. RequirementRevision → prov:wasRevisionOf → RequirementRevision; ChangeAtom → beforeRevision/afterRevision; RequirementRevision → realizesScopeUnit → ScopeUnit. 각 속성의 방향·domain/range를 용어집과 스키마에 잠근다. 삭제는 beforeRevision 필수, afterRevision은 없을 수 있다. ADD는 반대다. SPLIT/MERGE는 복수 before/after와 계승 mapping을 갖는 묶음으로 정규화한다.

RDF dataset은 default graph와 named graph들의 집합이다. 이름만으로 신뢰·권한·유효 시점이 결정되는 것은 아니므로 명시적으로 기술하고 접근권한을 적용한다. W3C RDF 1.1 Concepts: https://www.w3.org/TR/rdf11-concepts/ ; PROV-O: https://www.w3.org/TR/prov-o/ .

권고 목적별 named graph: urn:vcca:schema, urn:vcca:glossary, urn:vcca:requests, urn:vcca:requirements, urn:vcca:ledger, urn:vcca:decisions, urn:vcca:design, urn:vcca:code, urn:vcca:tests, urn:vcca:adoptions, urn:vcca:baselines, urn:vcca:metrics. 이름은 예시이며 현재 저장소의 실제 URI로 주장하지 않는다. 그래프 내부의 항목 존재와 증거의 유효성은 별도 확인한다.

### 6.2 최소 변경 카드(필수 필드 계약)

    event_id: CE-0001
    change_set_id: CS-0001
    measurement_contract: RV-1
    prior_baseline: B-001
    scope_unit_id: SU-042
    before_revision: REQ-042-v3
    after_revision: REQ-042-v4
    source_request: REQUEST-098
    source_utterance: UTTERANCE-021
    op: MODIFY
    source_domain: SPECIFICATION
    reason: AMBIGUITY
    semantic_effect: CLARIFICATION
    evidence: [EVIDENCE-001, EVIDENCE-002]
    acceptance_before: AC-042-v3
    acceptance_after: AC-042-v4
    equivalence_evidence: REVIEW-001
    maker_id: agent-1
    independent_reviewer_id: agent-2
    approval_decision_id: DECISION-101
    approval_digest: sha256:<canonical-change-set>
    effective_at: <UTC datetime>
    recorded_at: <UTC datetime>
    impacted_design: [DP-042-v5]
    impacted_code: [COMMIT-...]
    regression_test_runs: [RUN-...]
    effort_refs: [EFFORT-...]
    adoption_ref: ADOPT-...
    completeness_status: COMPLETE | INCOMPLETE | UNKNOWN

값들은 예시이며 실제 레포에 있는 ID라고 주장하지 않는다. maker/reviewer/approver는 안정적 주체 ID로 비교하며 역할 이름만으로 독립성을 보장하지 않는다. 승인 없는 제안은 decision_id를 가짜로 채우지 않고 PENDING/UNKNOWN을 명시한다.

### 6.3 그래프 질의 및 불변 조건

SPARQL 1.1의 property path, GRAPH, COUNT DISTINCT 등을 활용해 URI 경로로 추적한다(https://www.w3.org/TR/sparql11-query/). SHACL은 data graph와 shapes graph를 입력으로 검증 보고서를 낸다(https://www.w3.org/TR/shacl/). 본 예시는 스키마에 맞춰 구현해야 할 미실행 설계다. 의미 판정 및 신뢰 가능한 원장 입력은 별도의 검토가 필요하며, SHACL 통과가 현실의 완전성을 증명하지 않는다.

원장 집계 예시(UTC 7일 창; 이 날짜는 예시일 뿐 실제 작업 집계 아님). effectiveAt, effect, approvalAtEffect 등은 이전 이벤트와 승인 이력으로 계산하여 고정된 원장 행에 저장한 단일값이라고 가정한다.

    PREFIX ex: <urn:vcca:>
    PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
    SELECT ?effect ?approval (COUNT(DISTINCT ?atom) AS ?events)
    WHERE {
      GRAPH <urn:vcca:ledger> {
        ?atom a ex:ChangeAtom ;
              ex:effectiveAt ?t ;
              ex:semanticEffect ?effect ;
              ex:approvalAtEffect ?approval ;
              ex:measurementContract ex:RV1 .
        FILTER(?t >= "2026-11-16T00:00:00Z"^^xsd:dateTime &&
               ?t <  "2026-11-23T00:00:00Z"^^xsd:dateTime)
      }
    }
    GROUP BY ?effect ?approval
    ORDER BY ?effect ?approval

집계 전에 SHACL로 단일 범주/효력시각을 강제한다. 사전 계산 승인 상태는 승인 결정, 역할, 해시, 승인시점, 철회 여부를 원본 그래프에서 재산출한 결과와 대조한다. 결측값을 가진 이벤트를 단순 WHERE 조인으로 누락하지 않는다. 아래 별도 검사 결과를 분모 대사와 대시보드에 추가한다.

    PREFIX ex: <urn:vcca:>
    SELECT ?atom WHERE {
      GRAPH <urn:vcca:ledger> {
        ?atom a ex:ChangeAtom .
        FILTER NOT EXISTS { ?atom ex:semanticEffect ?effect }
      }
    }

채택된 코드 변경에서 요구사항까지의 예시 경로: 코드→설계→요구 버전→범위 의무. 여러 named graph에 걸친 경로는 단일 GRAPH 속성 경로에 기대지 말고 명시적으로 조인하거나 허용된 그래프의 합집합을 구성한다. 무조건 문자열 비교 또는 전체 그래프 합집합을 통한 권한 우회는 금지한다.

    PREFIX ex: <urn:vcca:>
    SELECT DISTINCT ?commit ?piece ?req ?scope WHERE {
      GRAPH <urn:vcca:adoptions> { ?adopt ex:adoptsCommit ?commit . }
      GRAPH <urn:vcca:code> { ?commit ex:implements ?piece . }
      GRAPH <urn:vcca:design> { ?piece ex:satisfies ?req . }
      GRAPH <urn:vcca:requirements> { ?req ex:realizesScopeUnit ?scope . }
    }

이 질의는 연결된 것만 반환하므로 전체 채택 commit 집합에서 반환 commit 집합을 빼서 미연결 항목을 별도로 검사한다. 하나라도 경로가 있다고 전체 변경이 커버된 것은 아니므로 실제 세분화된 변경 단위에서도 동일 검사를 한다.

필수 검증 규칙(자체 설계):
- 변경 원자에 eventID와 계측 계약, 의미 효과, 원천, 연산, 효력 상태를 정확히 하나씩 부여한다. UNKNOWN은 허용하되 경보.
- ADD/DELETE/MODIFY의 before/after cardinality는 각각 (0,1),(1,0),(1,1). SPLIT/MERGE는 별도 cardinality 및 lineage 규칙.
- 채택은 실제 요구 버전, 설계 조각, 코드 해시 및 적용 가능한 테스트 결과를 연결해야 한다. 산출물 비적용의 경우 이유를 기록.
- 승인자≠제작자 및 권한 정책의 요구 조건. 해시 일치, 결정 시간이 효력 시간보다 늦지 않음, 효력 시점 철회되지 않음.
- 승인 결정은 대상 변경 묶음의 exact digest를 포함하고 다른 버전에 자동 상속되지 않는다.
- 동일 사건 재수집은 upsert가 아니라 동일 내용 확인 및 idempotent ingest. 정정 사건은 별개 기록.
- 삭제된 의무의 과거 증거를 물리 삭제하지 않고 무효화/종료로 표현한다.
- C, A, D, M 및 구조/메타데이터/미분류 건수의 대사; 기준선 멤버십과 재생된 스냅숏의 대사.
- 명료화/분할로 선언한 변경에서 검증 의무 확대 또는 감소 증거 발견 시 자동 채택 금지.
- 약한 에이전트는 검증 실패 항목·필드·경로·근거 후보를 받아 빈칸을 채운다. 알려지지 않은 사실은 추측하지 않고 UNKNOWN으로 남긴다.

## 7. 대시보드와 승인 상태의 이원 원장

### 7.1 네 가지 핵심 표시와 보조 분류

기준선 B0의 단위를 고정하고, 구간 W의 유효 원자 집합 L(W)를 쓴다. 각 원자 i의 범위 증가량 a_i≥0, 제거량 d_i≥0을 고정 단위로 저장한다. 수정은 새 의무가 없는 경우 a_i=d_i=0; 대체는 양쪽이 양수일 수 있다. 구체적인 기능점 또는 고정 점수로 같은 식을 사용한다면 단위를 표기한다. p_i=1은 효력 발생 시 유효 범위 승인이 존재하고 영향 검토가 완료되었다는 뜻, p_i=0은 승인 없음/반려/만료/해시 불일치가 입증된 경우, p_i=?는 증거 미완전. 제품·작업 범위 각각 산출한다.

$$A_{approved}=\sum_{i\in L(W):p_i=1} a_i,\quad D_{approved}=\sum_{i\in L(W):p_i=1} d_i$$

$$A_{unapproved}=\sum_{i\in L(W):p_i=0} a_i,\quad D_{unapproved}=\sum_{i\in L(W):p_i=0} d_i$$

$$G_{approved}=A_{approved}-D_{approved},\quad U_{gross}=A_{unapproved}+D_{unapproved}$$

$$U_{baseline}=100U_{gross}/N_0,\quad U_{share}=100U_{gross}/\sum_{i\in L(W)}(a_i+d_i)$$

Ubaseline은 기준선 대비 무승인 의미 이동량, Ushare는 전체 의미 이동 가운데 확인된 무승인 비율이다. UNKNOWN의 a,d 합도 별도 계산하고 반드시 표시한다. 분모 0이면 NA. 승인 여부의 미확정 사례까지 포함해 하한 U_gross와 상한 U_gross+U_unknown을 표시할 수 있다(잠재 무승인 위험 범위이지 통계적 신뢰구간이 아님). 승인된 확대, 감소, 대체를 상쇄한 순증가와 총 이동을 모두 보여준다.

정제·수정 표시:

$$K=\sum_{i\in L(W)}1[effect_i=CORRECTION],\quad Q=\sum_{i\in L(W)}1[effect_i=CLARIFICATION]$$

1[조건]은 조건이 참이면 1, 아니면 0인 지시함수. 단위 건/W. 미분류 건수 X 및 STRUCTURAL, METADATA도 별도 계산한다. 확인된 scope creep의 의미는 실효가 발생한 무승인 범위 확대(양의 a_i)이며, 무승인 제거·교체는 broader scope movement로 함께 경보한다. 단위 변경 없이 인수 의무가 달라진 미승인 MODIFY는 count 기반 U_gross에 반영되지 않을 수 있으므로 무승인 의미 수정 건수를 독립 지표로 추가한다. 확실한 승인 위반과 승인 정보 미수집을 분리한다.

모든 산식은 자체 권고. 원천은 NASA의 A/D/M 계측·승인 변경 관리 및 PMI의 범위 잠식 구별, Ebad와 Kulk의 규모 변화 계측이다. https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695533/SWE-200%2B-%2BSoftware%2BRequirements%2BVolatility%2BMetrics ; https://www.nasa.gov/reference/6-2-requirements-management/ ; https://www.pmi.org/learning/library/top-five-causes-scope-creep-6675 ; https://doi.org/10.22452/mjcs.vol30no2.3 ; https://doi.org/10.1016/j.scico.2008.04.003 .

### 7.2 개발관리 현황판 화면 구성

| 칸 | 보여줄 값 | 판정 및 클릭 시 증거 |
|---|---|---|
| 승인된 확대 | Aapproved, Gapproved, 계획 변경 인일/기간 | 승인·변경 근거·기준선 차이 |
| 오류 수정 | K, 기존 의무로 돌아온 변경, 재작업 인일 | 기존 의도 원본·오류 증거·시험 |
| 명료화/학습 | Q, 미결정 해소, 탐색 중 변경 | 정제/신규 이유, 기존 인수조건 대비 |
| 무승인 범위 이동 | Aunapproved, Dunapproved, 무승인 의미 수정 건, 최초 효력시간 | 승인 위반 대상 ID·실제 배포/채택, 회복 상태 |
| 미확정 | 분류·승인 UNKNOWN, 불완전 행 | 증거 미수집과 위반 구별 |
| 총변동/순성장 | A,D,M,C,RV0,RVs,H0,g,F,I, 분모와 구간 | 사건별 원장, 기준선, 계측 계약 |
| 분할·버전 이벤트 | SPLIT/MERGE/METADATA, 조각 수 vs 의미 의무 수 | lineage mapping, 동치 검토 |
| 재작업·비용 | 기존 설계·코드·시험의 재작업, 최초 구현 노력, AI 비용/인간 시간 별도 | 실제 작업 기록 및 귀속 근거 |
| 드리프트 | 채택 코드의 미연결 변경, 변경된 요구 버전에 대한 오래된 검증, 설계 미갱신 | 영향 경로·정확한 해시·시험 실행 |
| 처리 흐름 | 제안·보류·반려·격리 실험·채택, 미결정 경과일 | 요청에서 결정까지 경로 |
| 데이터 품질 | 필수 사실 충족률, 원장 대사 오차, 마지막 동기화 시각 | 규칙 실패 및 누락 필드 |

색 규칙(제안): 확인된 승인 위반은 빨간색, 미확정은 회색 또는 황색, 적절히 승인된 확대는 중립/승인 상태 색으로 표시한다. 총변동량이 증가했다는 이유로 적색 표시하지 않는다. 추세선에는 고정 기준선과 이동 창을 함께 보여주고 원시 건수도 함께 표기한다.

### 7.3 완전성·재작업·일정/비용 산식

필수 필드 집합 F_i는 해당 이벤트 유형·시점의 스키마가 요구하는 사실 단위 집합(중복 없이 정의)이며, valid(i,f)=1은 사실 f의 형식·값·필요 근거가 검증됐음을 의미한다.

$$Completeness=100\frac{\sum_i\sum_{f\in F_i} valid(i,f)}{\sum_i|F_i|}$$

미확인 필드·근거 부재는 0, 정당한 비적용은 F_i에 넣지 않되 이유와 적용 규칙을 보존한다. 단순 문서 길이·노드 수는 완전성 점수로 사용하지 않는다. 핵심 승인/추적 규칙 하나라도 위반되면 평균이 높아도 채택 금지. 이는 우리 시스템의 내부 계약이며 데이터에 아직 없는 사실의 진실성까지 보장하지 않는다. SHACL 형식 검증의 근거 https://www.w3.org/TR/shacl/ .

노력은 동일 단위로 기록한다. 작업 j의 노력 h_j(인간 시간 h, AI 실행 시간 h, 또는 화폐 비용 중 하나의 계측 항목)와 각 사건으로의 귀속 분율 b_ji∈[0,1]을 정의하고, Σ_i b_ji≤1을 강제한다.

$$E_{rework}=\sum_{j:\,workType_j=REWORK} h_j,\quad E_i=\sum_j b_{ji}h_j$$

$$ReworkShare=100E_{rework}/E_{all}$$

Eall은 같은 기간·동일 단위·동일 작업 범위의 모든 노력. 미귀속 h_j(1-Σ_i b_ji)는 숨기지 않는다. 설계, 코드, 시험을 다시 만들 때 각각 실제 비용 항목만 집계하며, 동일 실행 기록이 여러 의무에 연결되어도 분할 귀속한다. AI 토큰·API 요금·인간 검토 시간·벽시계 시간을 무단 합산하지 않는다. 변경 자체의 비용 및 rework 관리 근거: https://link.springer.com/article/10.1007/s00766-012-0149-0 ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695533/SWE-200%2B-%2BSoftware%2BRequirements%2BVolatility%2BMetrics .

완료한 릴리스에 대해 처음 계획 기간 T0>0, 최종 승인 계획 Ta>0, 실제 기간 Tact(모두 동일 시작점, 일 단위)를 저장한다.

$$ScheduleOverrun_0=100(T_{act}-T_0)/T_0,\quad ScheduleOverrun_a=100(T_{act}-T_a)/T_a$$

비용도 같은 식으로 C0, Ca, Cact를 사용(동일 범위·화폐/인일 단위). 승인으로 변화된 목표 대비와 원래 약속 대비를 모두 보고한다. 종료하지 않은 프로젝트는 종료 결과 비율을 확정하지 않고 현재까지 실적·예측·미완료 상태로 표시한다. 이중 기준은 자체 권고, 기존 일정·비용 성과 정의의 관련 근거 https://opus.lib.uts.edu.au/bitstream/10453/2350/3/2004003534.pdf .

### 7.4 가상 원장 예시

| 원자 | 범위 이동 a,d | 연산 | 의미 효과 | 효력 시 승인 | 재작업(예시 인시) |
|---|---|---|---|---|---:|
| CE1 | 1,0 | ADD | EXPAND | APPROVED | 0 |
| CE2 | 0,0 | MODIFY | CORRECTION | APPROVED | 3 |
| CE3 | 0,0 | MODIFY | CLARIFICATION | APPROVED | 1 |
| CE4 | 0,0 | SPLIT | STRUCTURAL | APPROVED | 0 |
| CE5 | 1,0 | ADD | EXPAND | UNAPPROVED | 0 |
| CE6 | 0,1 | DELETE | REDUCE | APPROVED | 2 |
| CE7 | 0,0 | MODIFY | CLARIFICATION | UNKNOWN | 1 |
| CE8 | 미확정 | MODIFY | UNKNOWN | UNKNOWN | 미확정 |

앞 7개 중 범위 증가 승인 1, 감소 승인 1, 승인 순성장 0, 무승인 확대 1, 수정 3, 순수 분할 1, 명료화 2, 오류수정 1이다. 확인 가능한 재작업 7 인시. CE8은 0으로 간주하지 않는다. 미완전 원장에서는 총변동량/재작업을 확정값으로 표시하지 말고 확인된 하한 및 누락 상태를 명시한다. 이 가상 예시는 외부 자료와 무관한 설계 검산용이다.

## 8. 실증 검증 계획과 도입 순서

1차: 릴리스 기준선, 계측 단위, 변경 원자, 승인 정책의 버전을 먼저 봉인한다. 과거 발화·결정·설계·커밋을 재연결할 때 증거가 없는 구간은 UNKNOWN. 새 작업부터 전수 원장을 수집하고 데이터 품질 칸을 우선 공개한다. 기존 그래프가 자동으로 모든 이벤트를 담고 있다는 가정은 금지한다.

2차: 다음 반례 테스트를 자동화한다. (a) 같은 의무를 1→10 조각으로 분할, 범위 순증가 0; (b) A=20,D=20, 순성장 0이나 C≥40; (c) 문서 서식 변경은 메타 이벤트만; (d) 수정 반복은 사건 카운트 증가, 고유 의무 수 변화 없음; (e) 추가 후 삭제는 끝점 차이 0이지만 원장에는 남음; (f) 동일 eventID 재동기화 시 지표 불변; (g) 승인 해시 불일치/제작자 자기 승인 차단; (h) 사후 승인에도 과거 경보 보존; (i) 0 분모 NA; (j) 수집 누락은 0이 아닌 UNKNOWN; (k) 제품 의무의 단순 텍스트 유사성이 승인 관계를 만들지 않음; (l) 기준선 재생성으로 기존 누적 지표가 지워지지 않음; (m) 분할로 위장한 새로운 성능·기능 의무를 EXPAND로 판정. 각각 기대값과 근거를 독립 테스트로 등록한다. 이 목록은 제안이며 테스트 실행 결과는 not found.

3차: 실제 완료·중단·보류 릴리스까지 포함하여 변화량과 재작업·납기 관계를 추정한다. 먼저 계측 단위별 사건 수와 분포, 단계별 비용, 분모·누락을 공개한다. 가능한 비교 설계는 릴리스 수준 분석 또는 동일 기준선의 반복 작업 분석이다. 예시 회귀 계약:

$$Y_j=\beta_0+\beta_A A_j/N_{0j}+\beta_D D_j/N_{0j}+\beta_M M_j/N_{0j}+\beta_U U_j/N_{0j}+\gamma^\top Z_j+\epsilon_j$$

j는 릴리스 또는 동일 정의의 작업 묶음, Y_j는 재작업 인일 또는 일정 초과율, U_j는 확인된 무승인 범위 이동(단위 수), Z_j는 사전에 정의된 규모·기간·변경 시기·의존도·에이전트/도구 버전 등의 공변량, β와 γ는 계수, ε는 오차. U와 A/D가 겹치므로 해석상 필요하면 승인/미승인/미확정 원자를 배타 범주로 분리해 설계를 다시 정의한다. 작은 표본에서 변수 과다·동시성·자기상관을 주의하고 표본 수·불확실성·결측을 보고한다. 이 식은 후보 분석 설계로, 추정 계수·실제 예측 성능은 not found. 연구적 동기: Zowghi & Nurmuliani 2002의 상관/로지스틱 분석 https://opus.lib.uts.edu.au/bitstream/10453/2350/3/2004003534.pdf ; McGee & Greer 2012의 의존성 결과 https://link.springer.com/article/10.1007/s00766-012-0149-0 .

성공의 목표는 요구 변화량 0이 아니다. 승인된 학습과 범위 협상은 허용하면서, 무승인 실효의 감소, 누락 없는 기록, 설계-코드-검증 불일치의 감소, 재작업 영향의 투명성, 실제 인수 조건 충족을 각각 판단한다. 절대 변동성 상한은 아직 정하지 않는다. 승인 위반은 하나라도 추적·조치하는 정책으로 정할 수 있지만 이는 문헌의 통계적 위험 임계값이 아니다.

## 9. 남은 근거 공백 및 한계

- AI 에이전트 중심·인간 최종 판정 개발팀의 변화 유형별 인과 비용 계수: not found.
- 정제/수정/확장 및 승인 여부를 완전히 자동 판정하는 검증된 범용 의미 알고리즘: not found.
- 같은 원장 규칙을 적용한 업계 공통 정상 변동성·정상 재작업 임계값: not found.
- 순수 분할/병합을 포함하는 표준화된 범용 요구사항 의미 크기 단위 및 정량 보정식: not found.
- 지정 S1과 Kulk PDF의 페이지 이미지 조회 실패, 텍스트 원문 확인. S3 출판사 직접 접근 제한으로 공개 복제본 및 ASU 서지 사용. Nurmuliani 2004 PDF 직접 접근 제한으로 저자 소속기관 초록 사용. Weiss PDF 페이지 이미지 조회 실패, 추출 원문 사용. Stark 1999, Peña/Valerdi 2015 및 Ferreira 2011의 세부 자료는 확인 가능한 초록/기관 자료 범위로 제한. 수치 원자료, 독립 재현 및 세부 효과를 확인 못한 경우 표에 명시했다.
- 본 보고서는 문헌 근거와 자체 제안을 구별했다. 실제 프로젝트의 기존 URI, 데이터 구조, 권한·채택 파이프라인, 비용 원장은 검사하거나 수정하지 않았다. 그래프 및 SPARQL은 미실행 설계 예시. 7일 창, 고정 범위 단위, 승인 상태·색·이벤트 구조 등은 초기 채택 후보이지 이미 합의된 정책이 아니다.

## 10. 권고와 근거 URL 매핑(최종)

| 우리 시스템에 적용할 권고 | 근거 URL(직접 근거 또는 유도한 근거) |
|---|---|
| A/D/M 및 기준선 대비 RV를 분리 보고 | https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695533/SWE-200%2B-%2BSoftware%2BRequirements%2BVolatility%2BMetrics ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges |
| gross churn, 순증가, 끝점 변화, 시간 보정 지표를 함께 제공 | https://doi.org/10.22452/mjcs.vol30no2.3 ; https://doi.org/10.1016/j.scico.2008.04.003 |
| 보편적 5%/월 실패선 금지, 규모·기간과 분모 표시 | https://research.vu.nl/ws/files/100776041/221015.pdf |
| 일정·비용 위험을 계측하되 상관을 인과로 오해하지 않음 | https://doi.org/10.1109/APSEC.2002.1182970 ; https://doi.org/10.1016/j.jss.2009.03.014 ; https://doi.org/10.1111/sys.21288 |
| 초기 요구 도출·학습을 기준선 이후 무승인 확대와 분리 | https://doi.org/10.1007/s00766-022-00383-7 ; https://scrumguides.org/scrum-guide.html |
| 변경 원천과 이유 및 의미 효과를 분리 | https://link.springer.com/article/10.1007/s00766-012-0149-0 ; https://opus.lib.uts.edu.au/handle/10453/2603 |
| 승인된 확대는 범위 잠식과 구별, 영향 검토와 최종 권한 승인 | https://www.pmi.org/learning/library/top-five-causes-scope-creep-6675 ; https://www.nasa.gov/reference/6-2-requirements-management/ |
| 분할·병합·버전 ID·삭제 이력 보존, 범위 단위 별도 | https://www.w3.org/TR/prov-o/ ; https://www.nasa.gov/reference/6-2-requirements-management/ ; https://ijeas.um.edu.my/index.php/MJCS/article/download/7033/4680 |
| 의존 경로로 영향 분석, 수정된 요구·설계·코드·시험 추적 | https://link.springer.com/article/10.1007/s00766-012-0149-0 ; https://www.nasa.gov/reference/6-2-requirements-management/ ; https://www.w3.org/TR/sparql11-query/ |
| named graph별 원장·증거, 버전/활동/주체 provenance | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/prov-o/ |
| 약한 에이전트의 기계적 빈칸 채우기와 구조 검증 | https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ |
| 재작업 노력과 신규 범위 구현 비용, 비용 추정 기준선 분리 | https://link.springer.com/article/10.1007/s00766-012-0149-0 ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695533/SWE-200%2B-%2BSoftware%2BRequirements%2BVolatility%2BMetrics |
| 성공 사례만으로 임계치/비용 계수를 추정하지 않음 | https://doi.org/10.1016/j.scico.2008.04.003 ; https://opus.lib.uts.edu.au/bitstream/10453/2350/3/2004003534.pdf |
| 모든 변경을 대형 위험으로 보지 않고 승인·비용·재작업·검증에 따라 판단 | https://www.cs.umd.edu/users/basili/publications/journals/J24.pdf ; https://doi.org/10.1007/s00766-022-00383-7 ; https://link.springer.com/article/10.1007/s00766-012-0149-0 |
