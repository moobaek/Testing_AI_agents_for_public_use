---
id: R014-webgpt
question_id: R014
domain: requirements-engineering
source: webgpt
title: 요구사항 간 변경 영향 분석
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #14 — 개발 단계 재검토와 별개로 요구사항 변경이 다른 요구사항의 의미·조건·수치에 미치는 영향을 추적한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R014 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R014. 요구사항 개정안의 의미 영향 분석 — 요구사항 간 의존성, 조건부 전파, 독립 판정

조사일: 2026-11-29. 범위: inter-requirement change impact analysis (요구사항 간 변경 영향 분석), 즉 승인 전의 변경안이 다른 요구사항의 의미·전제·수치 계약·적용 범위·정합성을 어떻게 바꾸는가. 설계 단계 재개, 코드 수정 범위, 회귀시험 선택은 이 보고서의 산출 대상에서 제외한다.

## 0. 결론과 근거 수준

**권고: 변경안의 전후 의미 차이를 구한 뒤, 타입과 조건이 명시된 요구사항 관계를 따라 영향 후보를 생성하고, 각 후보의 기존 의무가 여전히 성립하는지 검증한다. 발견한 후보를 곧바로 변경 확정으로 취급하지 않는다.** 이를 '요구사항 의미 영향 분석기'라는 별도 기능으로 둔다. 요구사항 자체만을 대상으로 한 Goknil 등의 2014년 연구가 가장 직접적인 출발점이고, Arora 등의 2015년 연구는 아직 관계가 기록되지 않은 자연어 요구사항의 후보 발견을 보완한다. 근거: https://doi.org/10.1016/j.infsof.2014.03.002 ; https://doi.org/10.1109/RE.2015.7320403

중요한 반대 근거도 있다. Goknil 등의 2014년 MoDRE 준실험에서는 TRIC 사용 집단의 F1 우위가 유의하지 않았고 일부 과제의 시간이 더 길었다. 따라서 타입을 붙이기만 하면 인간보다 정확하고 빠르다는 주장은 채택하지 않는다. https://doi.org/10.1109/MoDRE.2014.6890826

| 근거 수준 | 이 조사에서 의미하는 것 |
|---|---|
| 확립(정의·논리·표준) | 명시된 형식 의미에서 논리적으로 도출되는 결과, W3C 권고안, NASA의 공개 요구사항 관리 지침. 현실 프로젝트의 정확도를 보장하는 것은 아님 |
| 실증(범위 한정) | 특정 사례 또는 실험에서 관찰된 수치. 자료·분모·정답 생성 방식과 함께 인용 |
| 실무 지침 | 기준선 통제, 양방향 추적, 검토와 승인 등 기관 지침. 모든 조직에서의 효과를 검증한 실험으로 간주하지 않음 |
| 논쟁적·미확립 | 보편적인 최적 관계 종류, 전파 깊이, 관계별 전파 확률, LLM의 무검토 승인 성능 등. 근거가 없으면 not found |
| 우리 제안 | 아래 데이터 모델, 논리식, 판정 상태, 예시 및 도입 규칙. 문헌을 참고해 설계했지만 원 논문의 표준이나 우리 시스템의 실측 결과가 아님 |

전제: 질문에 제시된 소규모 팀, 최종 인간 판정자, 발화→요구사항→결정→설계 조각→체크리스트→코드→시험→채택 판정 그래프를 사용한다. TBox(클래스/개념), RBox(관계/공리), ABox(개별 사실)를 구분하고 목적별 named graph를 쓰는 것으로 가정한다. 현재 저장소의 요구사항 전수·온톨로지 구현·관계 정답지·현행 지표를 검사한 조사는 아니므로 실제 적용률은 not found. 아래 R-EX 식별자와 수치는 설명용이며 실재 요구사항이라고 주장하지 않는다.

## 1. 질문의 경계: 관계 추적과 의미 영향은 다르다

NASA Systems Engineering Handbook §6.2는 기준선 변경 관리, 상하위 요구사항의 양방향 추적, 요구사항 분해 및 할당, 독립적 추적 검토, 변경 요청에 대한 심사·승인을 다룬다. NASA Software Engineering Handbook SWE-053도 다른 요구사항에 대한 영향 평가를 변경 관리의 일부로 제시한다. 이 지침은 요구사항 수준 분석을 별도로 수행할 근거이나 특정 알고리즘의 우월성 증명은 아니다. https://www.nasa.gov/reference/6-2-requirements-management/ ; https://swehb.nasa.gov/spaces/7150/pages/16449679/SWE-053%2B-%2BManage%2BRequirements%2BChanges

| 구분 | 입력 | 출력 | 이 보고서에서 |
|---|---|---|---|
| 구조적 연결 탐색 | 변경 요구 ID, 링크 | 도달 가능한 노드 집합 | 후보 발굴용 |
| 의미 영향 분석 | 이전/개정 문장, 변경 이유, 조건, 관계, 가정 | 재검토할 요구 ID·문장 위치·이유·대안 | 핵심 |
| 산출물 영향 분석 | 승인된 요구 변경, 설계/코드/시험 연결 | 변경할 산출물 또는 시험 | 제외 |
| 채택 판정 | 의미 영향 보고서, 의사결정 근거 | 승인·거절·조건부 승인·보류 | 마지막 인간 결정 |

'영향'을 두 층으로 정의한다(우리 제안). Review-impact는 기존 요구사항, 가정 또는 계약의 유효성을 다시 판단해야 함이다. Edit-impact는 그 검토 결과로 실제 문구·의미·상태를 바꿔야 함이다. 예를 들어 상위 요구가 완화되더라도 하위 요구는 자발적으로 더 엄격한 기준을 유지할 수 있다. 따라서 review-impact가 곧 edit-impact는 아니다. 과거 커밋에서 함께 수정되었다는 사실도 의미상 변경 필요성의 정답과 동일하지 않다.

질문에 대한 답은 '다시 실행할 단계 목록'이 아니라 '무엇이 이전에는 참이었고, 개정 뒤에는 무엇이 더 이상 보장되지 않으며, 어느 요구의 어느 의무를 누가 선택해야 하는가'이다. 연구의 직접 근거: Goknil et al. 2014, https://publications.uni.lu/bitstream/10993/16320/1/1-s2.0-S0950584914000615-main.pdf ; Arora et al. 2015, https://people.svv.lu/sabetzadeh/pub/RE15.pdf

## 2. 관계의 형식 의미와 전파

### 2.1 문헌의 관계 정의

Goknil, Kurtev, van den Berg, Veldhuis (2011; 온라인 2009), *Semantics of trace relations in requirements models for consistency checking and inferencing*, Software & Systems Modeling 10, 31–54, §4.2. DOI https://doi.org/10.1007/s10270-009-0142-3 ; 공개 원문 https://publications.uni.lu/bitstream/10993/12556/1/art%253A10.1007%252Fs10270-009-0142-3.pdf

원 논문의 요구사항 표기는 $R_i=\langle P_i,S_i\rangle$이다. $P_i$는 요구를 표현한 논리식, $S_i$는 그것을 만족하는 시스템의 집합, $s$는 하나의 시스템이다. 다음은 원 논문의 집합 의미를 동치 기호로 표현한 것이다.

- **requires**: $R_1\ \mathrm{requires}\ R_2 \iff S_1\subsetneq S_2$. 즉 $\forall s\in S_1:s\in S_2$ 및 $\exists s\in S_2:s\notin S_1$. 단순 선행 순서가 아니라 충족의 필요조건이며, 해당 형식화는 진부분집합이어서 비반사적이고 비대칭적이며 추이적이다.
- **refines**: 원 논문은 $P_2=p_1\land\cdots\land p_n\land q_1\land\cdots\land q_m$인 CNF를 대상으로, $P_1=p'_1\land\cdots\land p'_n\land q_1\land\cdots\land q_m$, 각 $p'_j\Rightarrow p_j$, 그리고 $\exists s\in S_2:s\notin S_1$을 요구한다. $n\ge1,m\ge0$, $p_j,p'_j,q_k$는 절(리터럴의 논리합)이다. 단순 함의만으로 동일 속성의 상세화인지 판단할 수 없으므로 치환 조건이 중요하다. 이 정의에서는 refines가 requires를 함의한다.
- **conflicts**: $S_1\cap S_2=\varnothing$ (둘을 동시에 충족하는 시스템이 없음). 개별 요구가 충족 가능하다는 전제하에서 대칭·비반사·비추이이다. 서로 다른 두 조건에 적용되는 의무를 문맥 제거 후 비교해서는 안 된다.
- **contains / partially refines**도 해당 메타모델의 관계이다. 전자는 복합 요구의 구성, 후자는 일부 속성의 상세화이다. 우리 RBox에서 두 관계를 일반적인 part-of나 단순 문서 포함과 혼동하지 않도록 별도로 둔다.

여기서 논리 기호 $\land$는 AND, $\Rightarrow$는 함의, $\subsetneq$는 진부분집합, $\varnothing$는 공집합, CNF는 논리합 절들의 논리곱이다. 원 논문이 적용한 엄격한 정의와 다른 일반적인 requires 관례(단순 $\subseteq$)를 섞으면 순환의 판단이 달라진다. 원문 §4.2, §5 참조: https://publications.uni.lu/bitstream/10993/12556/1/art%253A10.1007%252Fs10270-009-0142-3.pdf

### 2.2 우리 RBox에 넣을 관계 계약

아래는 **현지 설계 제안**이다. 2011년 논문의 5개 타입을 모두 그대로 옮기거나, allocates/constrains가 그 논문의 타입이라고 주장하지 않는다. 관계가 참인 조건과 영향 검사 방향을 분리한다. 기준 모델 $D$는 공통 도메인 법칙, $c$는 활성 문맥, $\varphi_X$는 요구 X가 표현하는 명제이다. $D,c\models\psi$는 해당 문맥의 모든 허용 모델에서 $\psi$가 참이라는 뜻이다.

| 관계와 방향(저장) | 참의 조건/필수 기록 | 어느 변경에서 무엇을 검사할까 |
|---|---|---|
| A requires B (A→B) | $D,c\models\varphi_A\Rightarrow\varphi_B$; B는 A의 필요조건, 진포함을 주장할 경우 별도 반례 | B 강화/삭제/대체 시 A의 필요조건·충족 가능성; A의 변경 시 B가 여전히 필요한지. 자동 역방향 수정 금지 |
| A refines B (하위 A→상위 B) | 상세화 대상 속성 매핑, 함의 및 상위 의무의 보존 증거; 부분 상세화 별도 | B 개정 시 A가 새 의미를 충족하는지; A 개정 시 상위 의무의 누락·약화 여부 |
| A contains B (복합→부분) | 해당 부분이 구성 의무임을 기록, AND/OR 및 완전성 선언 | B 삭제/변경 시 복합 의미 재구성; A 변경 시 해당 부분의 범위 검토 |
| C constrains A (제약→대상) | 동일 측정량 ID, 적용 범위, 단위, 비교연산자, 수식/예산 | C 또는 A의 변경이 허용 영역·여유·상하한에 주는 영향 |
| A conflicts B (대칭) | 같은 활성 문맥에서 $\mathrm{UNSAT}(D\land c\land\varphi_A\land\varphi_B)$; 각 단독 조건 SAT 전제 | 둘 중 하나 개정 시 충돌 생성/해소/잔존 검사. 충돌을 연쇄적으로 전파하지 않음 |
| A allocatesTo B (상위→하위 책임) | 할당 대상과 분배 법칙, 활성 조건. B가 요구 또는 책임 주체인지 명시 | 상위 예산·범위·책임 변경 시 할당의 충분성 검사; B가 요구가 아니면 보고서는 B 관련 의무만 출력 |
| A alternativeTo B / variant group | 공통 목적, 선택 조건, AND/OR/XOR 그룹 ID | 현재 선택에 해당하는지, 대체안 존재·유효성 재평가 |
| A relatedTo B / sharesTopic B | 관련성의 근거만 기록 | 후보 탐색만 허용. 의미 전파나 자동 수정 금지 |
| A assumes K / definesMetric M | 가정 K의 ID·버전 또는 지표 M의 분자·분모·단위·집계창 | 정의/가정 변경 시 A에 해당 의미가 의존하는지 검사 |
| A supersedes B (버전 간) | 같은 논리 ID의 개정 연결, 명시적 split/merge 예외 | 역사 추적 전용. 동일 기준선의 의미 전파 간선으로 사용하지 않음 |

NASA 할당·분해 지침: https://www.nasa.gov/reference/6-2-requirements-management/ ; 엄밀한 관계형 의미 및 잘못된 추론 사례: https://doi.org/10.1007/s10270-009-0142-3 ; 의존성 분류의 모호함: https://doi.org/10.1016/j.infsof.2013.07.001 ; 선택지 형식화의 참고: Benavides, Segura, Ruiz-Cortés (2010), Information Systems 35(6), 615–636, https://doi.org/10.1016/j.is.2010.01.001

allocates의 실무 예시(자체 식): 총 허용 지연 $L$ [ms], 순차 처리 구간별 상한 $l_i$ [ms], 고정 오버헤드 상한 $h$ [ms]이면 $\sum_{i=1}^{n}l_i+h\le L$이라는 충분조건을 등록할 수 있다. $n$은 구간 수이다. 병렬 처리라면 이 합이 실제 경로 계산과 일치하지 않을 수 있으므로 스케줄/경로 모형을 교체한다. 할당 간선만으로 어느 $l_i$를 줄여야 하는지 유일하게 결정되지 않는다.

### 2.3 직접/간접 영향과 전파 방향

$G=(V,E)$, $V$는 고정 기준선의 요구사항·가정·계약 항목, $E$는 타입 있는 관계이다. 변경 시드 집합 $S_0$는 개정안이 직접 수정하는 ID 집합이다. **직접 후보**는 시드와 하나의 활성 의미 관계로 연결된 요구, **간접 후보**는 두 개 이상의 유효한 관계를 통해 연결된 요구이다. 같은 후보가 직접 및 간접 경로를 모두 가지면 고유 ID로 한 번 집계하고 최단 유효 경로 길이와 다른 설명 경로들을 보존한다.

저장 관계 방향과 영향 분석 방향은 다르다. A requires B이면 B를 변경할 때 A를 찾는 역방향 검사도 필요하다. 그러나 A requires B와 B requires C에서 A requires C를 도출할 수 있다는 것과 C의 모든 문구 변경이 A에 영향을 준다는 것은 별개다. 예컨대 A가 필요로 하는 B의 기능 부분과 바뀐 B의 표시 언어 부분이 다르면 영향이 없을 수 있다.

조건부 경로의 우리 제안:

$$
\operatorname{Active}(p,c,\delta)=\bigwedge_{e\in p} g_e(c,\delta_e)
$$

$p$는 순서 있는 간선들의 경로, $g_e$는 해당 간선이 전파 가능한지 검사하는 술어, $\delta_e$는 앞선 전파에서 생성된 변경 조각이다. $g_e$는 적용 변형·모드·속성·변경 종류의 조건을 포함한다. 조건 미확인은 false가 아니라 unknown으로 보존한다. 경로 활성과 실제 수정 필요는 다시 구분한다. 참고: Goknil 2014 §5, https://doi.org/10.1016/j.infsof.2014.03.002 ; Arora 2015 §III–VIII, https://people.svv.lu/sabetzadeh/pub/RE15.pdf

## 3. 실증 연구: 영향 집합과 비교 결과

### 3.1 시드 1 — TRIC 의미 기반 전파의 사례 비교

Arda Goknil, Ivan Kurtev, Klaas van den Berg, Wietze Spijkerman (2014), *Change impact analysis for requirements: A metamodeling approach*, Information and Software Technology 56(8), 950–972. DOI https://doi.org/10.1016/j.infsof.2014.03.002 ; 시드 https://www.sciencedirect.com/science/article/abs/pii/S0950584914000615 ; 공개 저널 원문 https://publications.uni.lu/bitstream/10993/16320/1/1-s2.0-S0950584914000615-main.pdf

122개 요구의 Course Management System(CMS)에서 의미 있는 관계와 변경 분류를 사용하는 TRIC과 RequisitePro의 후보 추적을 비교했다. 원 논문 표 6의 수치를 옮겼다. ct는 속성에 제약 추가, pt는 속성 추가라는 표기이며 실제 영향 수는 저자의 전체 모델 수동 분석 결과다.

| 초기 변경 | RequisitePro 직접 후보 | RequisitePro 거리 5 간접 후보(원 표 명칭) | TRIC 후보 | 실제 영향 |
|---|---:|---:|---:|---:|
| R7, ct | 5 | 72 | 1 | 1 |
| R8, ct | 4 | 73 | 0 | 0 |
| R22, ct | 1 | 2 | 0 | 0 |
| R23, ct | 1 | 2 | 0 | 0 |
| R14, pt | 3 | 79 | 0 | 0 |
| R55, pt | 4 | 50 | 3 | 2 |
| R21, pt | 1 | 2 | 0 | 0 |
| R65, pt | 1 | 2 | 0 | 0 |

출처: 위 원문 표 6, https://publications.uni.lu/bitstream/10993/16320/1/1-s2.0-S0950584914000615-main.pdf

해석: TRIC은 8개 변경 사례에 대해 후보 총 4, 실제 영향 총 3을 찾아냈다(논문이 실제 영향 전체를 찾았다고 보고). 이 표로부터 micro precision=3/4=0.75, micro recall=3/3=1, micro F1=6/7≈0.857을 재계산할 수 있다. 이는 저자 보고 전체 시스템의 일반화 성능이 아니라 이 표의 사건-요구 쌍 합산이며, 양성 사례는 2개뿐이다. RequisitePro 직접/간접 열의 고유 집합 중첩 여부를 확인하지 않은 상태에서 합산 precision을 만들지 않는다.

R7 제약 추가의 경우 직접 연결 5개 중 R16만 후보로 남고 다른 4개는 해당 변경에서 영향 없음으로 식별된다. R16에서도 제약 추가 또는 관계 삭제라는 대안을 분석가가 선택한다. 이 차이가 핵심이다. 단순 링크 따라가기와 달리 무엇을 바꿀 수 있는지 제안한다. 하지만 R55에서 오탐이 1개 발생했고, 링크가 틀리거나 없는 경우 결과가 틀릴 수 있다는 제약을 저자들이 명시한다. 새 요구는 관계 발견이 선행되지 않으면 전파할 수 없다. 근거: 위 원문 §7.3 및 §9, https://doi.org/10.1016/j.infsof.2014.03.002

### 3.2 TRIC 후속 준실험 — 정확도 우위 미확립

Goknil, van Domburg, Kurtev, van den Berg, Wijnhoven (2014), *Experimental Evaluation of a Tool for Change Impact Prediction in Requirements Models: Design, Results and Lessons Learned*, IEEE MoDRE 2014. https://doi.org/10.1109/MoDRE.2014.6890826 ; 원문 https://ris.utwente.nl/ws/portalfiles/portal/5535750/Modre_Paper.pdf

WASP 요구 명세의 71개 요구사항, 석사 학생 21명(Excel 6, RequisitePro 7, TRIC 8), 분석 대상 5개 변경 과제. 도구별로 요구 관계를 작성하게 한 후 영향을 예측하였다. 정답은 명세 작성 전문가 1명과 연구실 인원 3명의 독립 분류·최빈값·불일치 협의를 통해 만들었다. 실제 변경 집합의 과제별 원소 수: 열람한 결과표에서는 not found. 과제별 평균 F1은 다음과 같다(원문 표 VII, IX).

| 과제 | Excel | RequisitePro | TRIC | 논문의 유의확률 p |
|---|---:|---:|---:|---:|
| 1 속성 추가 | .498 | .658 | .593 | .866 |
| 2 속성 삭제 | .499 | .517 | .424 | .584 |
| 3 제약 추가 | .407 | .468 | .507 | .629 |
| 4 속성 삭제 | .407 | .524 | .461 | .717 |
| 5 요구 삭제 | .423 | .528 | .573 | .444 |

출처 https://ris.utwente.nl/ws/portalfiles/portal/5535750/Modre_Paper.pdf

어떤 과제에서도 F1 차이의 통계적 유의성이 확인되지 않았다. 과제 1 평균 시간은 193초/137초/368초(Excel/RequisitePro/TRIC), p<.001이었다. 저자들은 초록에서 5개 중 4개 과제의 시간 차이를 언급하지만 본문 §VII.D는 과제 2의 사후비교 유의성을 지지하지 않고 오탐 가능성을 보고한다. 따라서 과제 1과 본문에서 확인한 4, 5에 대한 지연을 중심으로 해석한다. 학습·관계 모델링 부담, 일부 미완성 링크, 변경 이유의 모호함, 검정력 부족(초록의 평균 54%)이 제한이다. 유의하지 않음은 도구가 동일하다는 증명도 아니다. https://ris.utwente.nl/ws/portalfiles/portal/5535750/Modre_Paper.pdf

우리 결정: 일단 존재하는 그래프를 재사용하는 최소 비용 구현부터 하고, 관계 입력 시간을 포함한 총 작업 비용과 정확도를 로컬에서 측정한다. 그래프가 없는 상태에 비해 항상 시간 절감된다는 성능 목표는 채택하지 않는다.

### 3.3 시드 2 — 관계 유형의 실무 타당성과 모호성

He Zhang, Juan Li, Liming Zhu, Ross Jeffery, Yan Liu, Qing Wang, Mingshu Li (2014), *Investigating dependencies in software requirements for change propagation analysis*, Information and Software Technology 56(1), 40–53. 시드 https://www.sciencedirect.com/science/article/abs/pii/S095058491300147X ; DOI https://doi.org/10.1016/j.infsof.2013.07.001 ; 저자 소속 대학의 서지 https://softeng.nju.edu.cn/faculty/HeZhang/Publications/index.html

실제 산업 프로젝트의 참여자 3명에게 Dahlstedt/Pohl 모델의 25개 관계 유형을 평가했다. 저자가 보고한 결과는 P-model 7개 및 D-model 3개의 관계 유형이 관계 발견에 적용 가능하였고, 변경 전파에 특히 유용한 5개 유형이 있었으며, 겹치거나 모호한 정의와 참여자별 관점 차이가 존재했다는 것이다. 개선 모델은 intrinsic(요구사항에 본질적으로 내재)과 additional(특정 공학 활동에서 부가된 관계)을 구별하고 최초 9개 유형을 제안했다. 근거: https://www.sciencedirect.com/science/article/pii/S095058491300147X

한계: 제공 시드 URL 직접 열기는 403이었고 출판사 공개 초록/도입 및 절 미리보기, 저자 소속기관 서지를 확인했다. 전문 표와 각 유형의 정확한 5개/9개 명칭·개별 빈도·정답 영향 크기·precision/recall 수치는 not found. 따라서 그 다섯 관계 유형이라고 추정한 명단을 쓰지 않고, 연구의 결론만 사용한다. 논문의 분류 제안은 추가 평가가 필요하다는 저자 결론과 일치하게 다룬다.

### 3.4 자연어 변경과 조건 기반 후보 생성 — 실제 정답 집합

Chetan Arora, Mehrdad Sabetzadeh, Arda Goknil, Lionel C. Briand, Frank Zimmer (2015), *Change Impact Analysis for Natural Language Requirements: An NLP Approach*, IEEE RE 2015, 6–15. DOI https://doi.org/10.1109/RE.2015.7320403 ; 저자 공개 원문 https://people.svv.lu/sabetzadeh/pub/RE15.pdf

두 산업 사례의 전문가 정답을 사용했다. A는 위성 지상국 시뮬레이터 모듈 160개 요구 중 실제 이력에서 선택한 9개 변경, B는 공개 3G 모바일 서비스 플랫폼 72개 요구의 전문가 검증 가상 변경 5개이다. A의 원래 14개 시나리오 중 문자 그대로 검색만 필요한 5개는 제외됐다. 다음 표는 원문 Table III의 정답 크기와 조건식 형태이다. NP=noun phrase(명사구), verbatim=문자 그대로의 문자열 일치이다.

| 변경 | 전파 조건(원 표 구조) | 전문가 정답 요구 수 |
|---|---|---:|
| A.1 | NP AND NP | 4 |
| A.2 | NP OR NP | 8 |
| A.3 | NP | 39 |
| A.4 | (NP OR NP) AND NP | 5 |
| A.5 | NP OR NP | 10 |
| A.6 | NP AND NP | 3 |
| A.7 | NP AND NP | 7 |
| A.8 | NP OR NP | 5 |
| A.9 | verbatim AND NP | 3 |
| B.1 | NP AND NP | 2 |
| B.2 | NP | 9 |
| B.3 | NP AND NP AND NP | 1 |
| B.4 | NP AND NP | 1 |
| B.5 | (NP OR NP) AND (NP OR NP) | 9 |

출처 https://people.svv.lu/sabetzadeh/pub/RE15.pdf (Table II–III)

연구는 109개 구문·의미 유사도 조합을 비교했다. 추천 조합의 AUC 개선은 다른 조합 대비 A에서 평균 11%, B에서 평균 4%로 보고했다. 여기의 AUC는 ROC-AUC가 아니라 누적 검토 비율 대 누적 영향 발견 비율의 곡선 아래 면적이다. 정렬 점수의 급락 지점에서 검토를 멈추는 휴리스틱을 제안했다. 구체적으로 내림차순 점수 차의 최대 유의한 봉우리 높이 $h_{max}$의 1/3보다 높은 마지막 봉우리 오른쪽 끝을 cutoff로 사용하며, 0.3 미만 토큰 유사도를 0으로 만든 데서 생긴 마지막 인공 봉우리는 제외한다. 보편적 임계값으로 검증된 것은 아니다. https://people.svv.lu/sabetzadeh/pub/RE15.pdf (§VIII RQ1–2)

결과(원 논문 Fig.12, RQ3):

| 자료 | FP/전체 요구 수(논문 지표) | FN 결과 |
|---|---|---|
| A, 160개 | 시나리오별 1–7% | 9개 모두 영향 요구 누락 없음 |
| B, 72개 | 보통 6–8%, B.2 약 45% | B.5에서 9개 중 1개 누락, 다른 시나리오는 누락 없음 |

주의: 이 FP 비율은 FP/(FP+TN)도, 1-precision도 아니다. 분모는 전체 요구 수다. 위 정답 크기와 누락 결과로부터 사건-요구 쌍 기준 micro recall은 A=84/84, B=21/22, 합계=105/106≈99.06%로 자체 재계산된다. 정확한 FP 원소 수가 각 시나리오에 표 형태로 주어지지 않아 전체 precision은 not found(그림의 근삿값을 정답 숫자로 환산하지 않음). 시드의 포함 관례는 원 연구의 것을 유지한다. 출처 https://people.svv.lu/sabetzadeh/pub/RE15.pdf

실패 원인이 중요하다. B.2는 전파 조건이 너무 일반적이어서 많은 요구가 후보로 나왔다. B.5는 '관광 명소'와 '관심 지점' 간 숨은 is-a 관계를 발견하지 못해 누락했다. B에서는 전문가에게 조건을 직접 확인할 수 없었고 A의 조건 작성 전문가는 논문의 저자였다. 이 결과는 조건과 도메인 용어 관계를 명시할 근거지만 LLM 또는 유사도 단독으로 정답이 보장된다는 근거가 아니다. https://people.svv.lu/sabetzadeh/pub/RE15.pdf

### 3.5 시드 3 — URN 구조적 요구 모델의 변경 영향

Hasan Alkaf, Jameleddine Hassine, Taha Binalialhag, Daniel Amyot (2019), *An automated change impact analysis approach for User Requirements Notation models*, Journal of Systems and Software 157, 110397. DOI https://doi.org/10.1016/j.jss.2019.110397 ; 시드 https://www.sciencedirect.com/science/article/pii/S0164121219301724 ; 기관 기록 https://pure.kfupm.edu.sa/en/publications/an-automated-change-impact-analysis-approach-for-user-requirement/ ; 저널 pre-proof의 공개 HTML 텍스트 https://www.academia.edu/101091670/An_automated_change_impact_analysis_approach_for_User_Requirements_Notation_models

URN은 UCM(Use Case Maps, 시나리오/프로세스 표현)과 GRL(Goal-oriented Requirement Language, 목표와 관계 표현)의 보완적 뷰를 제공한다. 논문은 jUCMNav에서 뷰 내·뷰 간 링크와 데이터 흐름을 따라 modification/addition/deletion의 영향 슬라이스를 만드는 방법을 설명한다. 모의 모델 하나와 공개 실제 명세 세 개를 사용했으며 별도로 참가자 10명의 사용자 연구를 수행했다.

pre-proof §6에서 도구의 결과를 개발에 참여하지 않은 두 전문가의 정답과 비교하여 선택된 사례의 precision/recall 100%를 보고했다. 예시 AEMS GRL의 High Accuracy 변경은 전문가 6개, 도구 6개(표 3). 이 결과는 **선택한 모델 요소에 대한 일치율**이지 실제 자연어 요구 문장의 의미 변경 정답이나 자동 승인 안전성은 아니다. 논문 자체도 모델 및 과제의 복잡성이 높지 않았고 전문가 의견을 정답으로 사용한 제한을 설명한다. 전체 과제별 영향 크기·시간·효과량 표의 안정적인 전문 확인: not found(ScienceDirect 403, pre-proof의 HTML 텍스트 일부 후속 열기 실패). 출처: 위 pre-proof §6–7, https://www.academia.edu/101091670/An_automated_change_impact_analysis_approach_for_User_Requirements_Notation_models

우리 적용: GRL/UCM의 모든 표현을 도입할 필요 없이 이미 있는 목표/의무/조건 그래프에서 특정 타입의 슬라이스를 구현한다. 개발 단계·시험 노드를 슬라이스 결과에 섞지 않는다.

### 3.6 관계 발견 자체의 정확도 — 별도 보완 연구

이 절의 관측 단위는 요구사항 쌍 또는 링크이며, 앞 절의 시나리오별 영향 요구 집합과 다르다.

Deshpande, Motger, Palomares, Kamra, Biesialska, Franch, Ruhe, Ho (2020), *Requirements Dependency Extraction by Integrating Active Learning with Ontology-Based Retrieval*, IEEE RE 2020. 저자 공개 논문 https://roi.shaktilab.org/pdf1.pdf (§IV 및 Table III). OpenReq-DD 구현 https://github.com/OpenReqEU/dependency-detection

| 산업 자료 | 온톨로지 기반 OpenReq-DD, 반복 교차검증 평균 F1 | RD-AL 실험의 보고 수치 | 주의 |
|---|---:|---|---|
| Company A | .85 (SD .07) | 다중분류 .72, 반복 교차검증 .92 (SD .02) | 전체 후보 47,985쌍 중 전문가 초기 표본 273쌍 |
| Company B | .76 (SD .21) | 반복 종료시 F1 .4987, 반복 교차검증 결과 .86(SD .14), 본문 표현은 accuracy | 93개 요구, 초기 전문가 표본 200쌍 |

출처 https://roi.shaktilab.org/pdf1.pdf (원문 p.83, 화면 캡처 확인). SD는 반복 점수의 표준편차. F1과 accuracy를 동일 척도로 취급하지 않는다. A/B에서 전문가 온톨로지 제작 시간이 각각 약 5시간/12시간이었다는 저자 보고 역시 도입 비용에 포함한다. 추출된 간선 수는 전체 참 간선 수가 아니다. 완전한 모든 쌍의 외부 검증 정답은 not found. 이 사례는 온톨로지 사전 및 사람의 반복 라벨링이 도움이 될 수 있다는 후보 근거이고 실제 개정 영향 집합의 재현율 근거가 아니다.

Darif, Niu, Abdellatif, Briand, Ramesh S., Adiththan (2026), *Automating the Detection of Requirement Dependencies Using Large Language Models*, arXiv:2602.22456 v1 (2026-02-25, 프리프린트로 확인, 최종 동료심사 출판 여부 not found). https://arxiv.org/abs/2602.22456 ; 전문 https://arxiv.org/html/2602.22456v1

LEREDD는 RAG와 in-context 예시를 활용하여 타입·판단 이유·신뢰 점수를 반환한다. 3개 시스템에서 813쌍을 주석한 실험에서 평균 accuracy 92.66%, F1 84.33%, no-dependency F1 약 96%를 보고했다. Table I의 라벨별 건수: conflicts 18, details 21, implements 30, is similar 7, requires 95, no dependency 642. 라벨링 대상은 유사도 순으로 선정된 쌍이며 임의의 전체 쌍 표본이 아니다. 독립 주석자 Cohen's kappa .43 후 합의 정답 생성. 따라서 높은 전체 성능을 현재 우리 언어·변경 유형·그래프 전체에 적용할 수 없다. 근거: https://arxiv.org/html/2602.22456v1 (§IV–V)

LLM은 누락된 관계를 제안하고 설명하는 보조자이지 권위 있는 관계를 자동 확정하는 심사자가 아니다. 라벨별 precision/recall, 역방향 오류 및 조건 누락도 측정한다. 현행 소규모 팀의 약한 에이전트가 강한 에이전트 없이 자동으로 모든 의미 영향을 판정하는 정확도: not found.

## 4. 평가 지표: 직접 영향과 간접 영향의 정답지를 분리

MoDRE 논문 §II의 EIS(Estimated Impact Set)와 AIS(Actual Impact Set) 및 표 III의 precision/recall/F1 정의를 출발점으로 한다. https://ris.utwente.nl/ws/portalfiles/portal/5535750/Modre_Paper.pdf

우리 정답은 과거 실제로 수정된 집합만이 아니라 변경안 승인 전에 재검토가 필요했던 요구 집합을 포함한다. 문서 편집 집합과 별도 라벨을 만든다. 다음은 그 목적의 지표 계약이다.

- $U_j$: 변경 시나리오 $j$의 평가 가능한 전체 요구 ID 집합. 시드 요구 제외를 기본으로 사전에 고정한다. 삭제된 시드도 시드로 기록하되 다른 요구 평가의 분모에는 넣지 않는다.
- $A_j\subseteq U_j$: 독립 검토 정답(review-impact). 별도로 $A_j^{edit}$는 실제 수정이 필요하다고 합의한 집합.
- $P_j\subseteq U_j$: 승인 이전 분석기가 제안한 영향 후보 집합(EIS).
- $TP_j=|A_j\cap P_j|$, $FP_j=|P_j\setminus A_j|$, $FN_j=|A_j\setminus P_j|$, $TN_j=|U_j\setminus(A_j\cup P_j)|$. $|\cdot|$는 고유 ID 수.
- Precision $=TP/(TP+FP)$, Recall $=TP/(TP+FN)$, $F_1=2TP/(2TP+FP+FN)$, Fallout(FPR) $=FP/(FP+TN)$.
- $F_\beta=(1+\beta^2)PR/(\beta^2P+R)$, 여기서 $P$는 precision, $R$은 recall, $\beta>0$는 재현율의 상대 가중치(예: 2는 재현율 중시 지표로 우리 실험에서 비교할 수 있는 값이지 검증된 목표가 아님).
- micro 지표는 모든 $j$의 TP/FP/FN을 먼저 합산하고 계산한다. macro 지표는 정의된 시나리오별 지표의 산술 평균이다. 분모 0인 precision/recall은 N/A로 표시하고 개수도 보고한다. 정답도 후보도 없는 사건은 별도의 정확한 무영향 사건률로 센다.

표준적 precision/recall 및 F1의 원문 근거 https://doi.org/10.1109/MoDRE.2014.6890826 ; 본 분모·시드 제외·N/A 정책은 우리 제안이다.

| 추가 측정(우리 제안) | 정의 | 이유 |
|---|---|---|
| 직접/간접 recall | 정답의 직접/간접 부분집합별 TP/정답 크기 | 누락된 다단계 전파 확인 |
| 핵심 누락 수 | $|A_j^{critical}\setminus P_j|$ | 평균 F1에 숨겨진 중요한 의무의 누락 |
| 검토량 | $|P_j|/|U_j|$ 및 확인 시간 [분/변경안] | 실제 사람이 검토해야 하는 부담 |
| 이유 적합률 | 정확한 이유·조건·경로·재검토 조각을 갖춘 TP 수 / TP 수 | ID를 맞혀도 이유가 틀릴 수 있음 |
| 조건 오판율 | 틀린 활성 판정을 한 평가 가능 간선-조건 쌍 / 평가한 간선-조건 쌍 | variant/guard 오류 분리 |
| 관계 품질 | 타입 및 방향이 맞는 간선 precision/recall; 후보 간선·확정 간선 별도 | 영향 집합 지표와 구별 |
| UNKNOWN 수 | 미해결 가정·누락 링크·불명확한 의미 수, 유형별 집계 | 빈 집합을 '안전'으로 오인 방지 |
| 총 분석 비용 | 관계 정비 + 분석기 실행 + 독립 검토 + 인간 결정 시간 [분/변경안] | TRIC 준실험의 도입 부담 반영 |

$A_j^{critical}$은 누락 시 중대한 결과가 나는 것으로 사전에 분류된 정답 요구 집합. 중요도 판단은 사후 누락 결과를 보고 바꾸지 않는다. 직접/간접 정답은 작성된 그래프의 경로만으로 정의하면 빠진 간선을 검출하지 못하므로 독립 검토자가 의미상 최소 설명 경로를 라벨링한다. 경로 누락 상태도 별도로 유지한다.

검증 계획: 실제 과거 요구 변경 전후의 스냅샷을 복원하고, 결과를 가린 채 두 역할의 독립 검토가 재검토/수정/무영향/불명확을 라벨링한다. 하나뿐인 인간은 불일치와 최종 채택을 결정하고 AI 작성자는 자기가 작성한 변경안이나 정답을 승인하지 않는다. A0=시드 1-hop 무타입, A1=전역 도달성, A2=타입+방향, A3=A2+변경조각/조건, A4=A3+누락 링크 후보 탐색, A5=A4+독립 확인으로 비교한다. 모두 동일 기준선, 동일 사건, 동일 정답과 동일 검토 시간 정의를 사용한다. 쌍별 결과를 제시하고 미래 사건을 따로 검증한다. 미리 정하지 않은 깊이/점수 임계값을 결과에 맞춰 재조정한 성능을 독립 검증으로 보고하지 않는다. 우리 팀의 적정 목표 precision/recall·사건 수·허용 시간: not found; 초기에는 실제 분포를 측정하고 인간이 채택 기준을 확정한다.

근거: TRIC 평가 설계 및 제약 https://doi.org/10.1109/MoDRE.2014.6890826 ; 전문가 정답과 조건 https://doi.org/10.1109/RE.2015.7320403 ; 다관점 분류 https://doi.org/10.1016/j.infsof.2013.07.001

## 5. 버전 차분을 의미 차분으로 만드는 구현

### 5.1 입력 구조와 변경 단위

Goknil 등의 2014년 논문 §4, Table 2는 요구/관계의 추가·삭제·갱신과 요구 속성/속성 제약의 추가·변경·삭제를 구분한다. https://publications.uni.lu/bitstream/10993/16320/1/1-s2.0-S0950584914000615-main.pdf

우리 팀은 대화 발화를 그대로 확정 요구로 저장하지 않는다. 발화 원문과 해석된 요구안, 승인된 요구 버전을 서로 다른 노드로 만든다. 다음 필드는 프로젝트용 제안이다.

| 요구 버전의 필드 | 저장 내용 |
|---|---|
| logicalId / revisionId / baselineId | 지속적인 논리 식별자, 불변 버전 식별자, 기준선 |
| statement / sourceUtteranceId / rationale | 문장 원문, 발화 근거, 변경 이유 |
| subjectId / actionId / objectId | 용어집의 개념 ID로 정규화된 주체·행동·대상 |
| modality / scope / guard / quantifier | 의무·금지·허용, 적용 대상, 조건, 전칭/존재 |
| metricId / operator / value / unit / window | 지표의 정의 ID, 비교 연산자, 값, 단위, 시간창 |
| exception / assumptionIds | 예외, 전제의 버전 |
| status / author / source / evidence | 작성/검토/승인 상태와 담당, 출처 및 근거 |
| splitFrom / mergedFrom / supersedes | 문장 분할/병합 및 버전 이력 |

기존 문장과 새 문장이 일치하는지 비교하는 문자 diff는 진입점일 뿐이다. 지속 ID 및 구조화 필드의 의미를 비교하고 문장 위치(또는 조각 ID)를 보고서에 기록한다. 변수 이름 변경은 같은 glossary concept ID가 유지될 때에만 단순 표기 변경 후보이다. 단위 환산은 물리량 차원이 같고 조건/측정 기준도 같을 때 수행한다. 분모 변경, 논리 부정, 모드 조건 변경, 임계값 경계 포함 여부, 정의의 의미 변경, 삭제 및 추가를 분리한다. 문장 분할·병합은 ID 매핑을 확정하기 전까지 unknown. 조건·예외를 추측으로 채워 승인하지 않는다.

자연어 연구의 변경 이유/구문 조건 근거 https://people.svv.lu/sabetzadeh/pub/RE15.pdf ; 변경 종류 근거 https://doi.org/10.1016/j.infsof.2014.03.002

### 5.2 수학적 의미 차분

우리 제안(형식화의 계보는 Goknil 2011, 2014). $B_0$는 이전 승인 기준선, $B_1$은 변경 시드만 적용한 제안 기준선. $\varphi_0,\varphi_1$은 같은 논리 ID의 기존/개정 명제, $D$는 고정 도메인 가정, $c$는 비교할 공통 활성 문맥이다. SAT는 만족하는 모델이 존재, UNSAT는 존재하지 않음을 뜻한다. 먼저 $D\land c$와 비교 대상 요구들의 독립 충족 가능성을 확인한다. 모델이 불충분하거나 풀이기가 지원하지 않으면 UNKNOWN을 반환한다.

$$
Q_+=\operatorname{SAT}(D\land c\land\varphi_1\land\neg\varphi_0)
$$
$$
Q_-=\operatorname{SAT}(D\land c\land\varphi_0\land\neg\varphi_1)
$$

$Q_+$는 새로 허용된 모델의 존재, $Q_-$는 이전 허용 모델 중 새 요구가 금지하는 모델의 존재를 검사한다. 여기서 $\neg$는 부정, $\land$는 논리곱.

| $Q_+$ | $Q_-$ | 판정 |
|---|---|---|
| UNSAT | UNSAT | 해당 문맥에서 의미 동치 |
| UNSAT | SAT | 강화(허용 영역 축소) |
| SAT | UNSAT | 완화(허용 영역 확대) |
| SAT | SAT | 비교 불가/대체(두 방향 모두 차이) |
| UNKNOWN 포함 | — | 미확정; 기계 판정 금지 |

가정 변경은 $D_0,D_1$을 별도로 기록하여 각각의 모델 영역을 비교한다. 모드/대상 변경은 공통 문맥만으로 동치라고 주장하지 않고 이전/새 적용 범위의 차도 별도로 검사한다. 단순 $x\le100$→$x\le80$의 경우, $x$의 단위와 문맥이 일정하면 강화이다. $80<x\le100$은 제거된 허용 영역의 반례다.

관계 A requires B 재검증은 $\operatorname{SAT}(D\land c\land\varphi_A\land\neg\varphi_B')$를 검사한다. SAT면 새로운 B'에 대한 함의를 깨는 반례, UNSAT면 그 범위에서 함의 유지이다. 실제 A의 동시 만족 가능성도 검사하고, 엄격한 requires 타입을 쓸 경우 $\operatorname{SAT}(D\land c\land\varphi_B'\land\neg\varphi_A)$도 필요하다. 반례는 자동 문장 변경 명령이 아니라 독립 검토할 이유다.

충돌은 활성 문맥에서 개별 SAT 및 결합 UNSAT를 비교한다. $D\land c\land\varphi_A\land\varphi_B'$가 UNSAT이면 결합 충족 불가이며, 수정 전에도 동일한 충돌이 있었는지 확인한다. 세 개 이상의 요구 집합이 함께 모순인 경우 쌍별 SAT 검사만으로 충분하지 않다. 변경 연결 그룹의 전체 제약을 검사하여 가능하면 모순 핵(unsat core)을 보관한다. 모순 핵은 해당 불만족의 증거이지 반드시 유일하거나 최소인 것은 아니다.

참고: 관계 형식화 https://doi.org/10.1007/s10270-009-0142-3 ; 선택/구성 가능성 분석 https://doi.org/10.1016/j.is.2010.01.001 ; 변경 형식화 https://doi.org/10.1016/j.infsof.2014.03.002. SAT 식과 상태표는 우리 설계의 논리적 도출이며 논문의 원 실험 알고리즘을 그대로 복제한 것이 아니다.

### 5.3 조건 있는 그래프와 검증 층

W3C RDF 1.1 Concepts (2014)는 default graph와 0개 이상의 named graph로 dataset을 구성한다. SPARQL 1.1 Query (2013) §9는 순서, 역방향, 대안 및 임의 길이 property path를 정의한다. OWL 2 Primer (2012)는 없는 사실을 거짓이라고 보지 않는 열린 세계 가정을 설명한다. SHACL (2017)은 데이터 그래프의 형상 제약 검증과 결과 보고서를 정의한다. 이들 규격은 아래 알고리즘의 요구 영향 자동 판정을 직접 제공하지 않는다.

출처 https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/shacl/

우리 그래프 분리안(기존 TBox/RBox/ABox의 경계를 유지):

| named graph 역할 | 내용 |
|---|---|
| schema | 클래스, 관계 공리, 속성 타입, SHACL shapes 참조 |
| req-baseline/{version} | 승인된 불변 요구 버전 및 용어/가정 버전 참조 |
| dependency-baseline/{version} | 승인된 관계 인스턴스와 조건·정당화 |
| proposed-change/{id} | 변경안의 before/after ID, 필드 diff, 이유, 범위 |
| inferred-impact/{id} | 규칙 실행별 후보, 설명 경로, 반례, 불확실성 |
| analyst-review/{id} | 독립 판단과 사유, 수정 대안, 사람의 최종 채택 |
| discovered-links/{id} | 아직 승인되지 않은 NLP/LLM 관계 후보 |
| audit | 작업 기록/프로비넌스. 의미 전파의 일반 간선으로 사용하지 않음 |

간선을 별도 DependencyAssertion 자원으로 모델링하면 direction, type, sourceRevision, targetRevision, guard, propertyId, provenance, approvalStatus, ruleVersion을 기록할 수 있다. named graph 이름 자체만으로 유효성·권한이 보장되지 않으므로 조회에서 기준선과 승인 상태를 명시한다. 필요하면 별도의 고정 baseline ID를 연결한다.

아래는 조회 예시(자체 SPARQL, URI와 그래프명은 설명용; 실행 검증 not found). 역방향 requires와 양방향 검토할 refines의 직접 후보를 얻되 활성 조건은 애플리케이션이 해석한다. 문자열 유사도 검색이 아니라 요구 버전 IRI를 사용한다.

```sparql
PREFIX re: <https://example.org/re#>
SELECT DISTINCT ?assertion ?other ?kind ?guard ?facet
WHERE {
  VALUES ?changed { <https://example.org/req/R-EX-01/v1> }
  GRAPH <https://example.org/graph/dep/b0> {
    ?assertion a re:DependencyAssertion ;
       re:source ?src ; re:target ?dst ;
       re:kind ?kind ; re:status re:Approved ;
       re:guard ?guard ; re:facet ?facet .
    {
      FILTER(?dst = ?changed)
      VALUES ?kind { re:requires re:refines }
      BIND(?src AS ?other)
    } UNION {
      FILTER(?src = ?changed)
      VALUES ?kind { re:refines }
      BIND(?dst AS ?other)
    }
  }
  FILTER(?other != ?changed)
}
```

이것은 후보 인접 조회의 일부이다. 실제 구현은 타입별 정책에 따라 constraints, conflict, allocation 등 다른 방향도 처리한다. property path만으로 guard/속성의 연쇄와 이유 경로를 자동 판정할 수 없으므로 경로 내 간선 자원을 단계적으로 읽고 조건을 평가한다. SHACL은 필수 ID·타입·단위·조건·근거·상태 누락, 승인자와 작성자 동일 여부 등의 구조적 검사를 담당한다(작성자와 승인자 비교는 예컨대 SHACL-SPARQL 또는 별도 규칙). SHACL 적합성이 요구 의미의 참이나 전파 완전성을 보장하지 않는다.

### 5.4 전파 알고리즘 및 분석가 확인

다음은 프로젝트 제안 의사코드이다. $\delta$는 정규화된 변경 조각, $g$는 누적 조건, evidence는 규칙·문장·간선 버전의 경로를 의미한다.

```text
INPUT  frozen B0, proposed delta, context set C, rule version
1. validate B0/proposal shapes; preserve raw utterance and rationale
2. build B1 overlay; normalize semantic deltas; retain unknowns
3. seed worklist with (changedRevision, delta, context, true, emptyPath)
4. while worklist has states:
     pop (r, d, c, g, path)
     for e in eligible typed incident edges of old OR proposed graph:
       derive guard g' = g AND e.guard AND rule.guard(d,e,c)
       if proved impossible: record exclusion with reason; continue
       if unknown: record conditional review; do not mark confirmed
       check old/new semantics, shared facets, relation and constraints
       record result + path/evidence + proposed requirement alternatives
       if new propagated delta or stronger review obligation:
         enqueue next state if not processed/subsumed
5. solve active constraint/variant groups; attach witness or unknown
6. search uncovered terms, assumptions, metric/role IDs for link candidates
7. independent analyst validates relation and item disposition
8. produce requirement-only report; freeze hash; human decides
```

종료는 단순 방문 노드 집합이 아니라 (논리 ID, 변경 조각의 정규형, 문맥/guard, 관계 규칙 버전) 상태를 기준으로 한다. 동일 상태는 재실행하지 않되 새 조건·더 강한 제약·대체안이 도달하면 다시 평가한다. 유한 상태·단조롭게 커지는 후보 집합일 때에만 고정점 도달을 주장한다. 수치 제약의 반복 갱신이나 예외·삭제가 있는 경우 보장하지 않고 계산 상한 초과를 unknown으로 기록한다. 명시적으로 취소된 간선의 옛 영향도 검사하기 위해 before/after 양쪽 간선을 조회한다. 승인된 기준선과 제안 덧씌우기를 절대 혼합 확정하지 않는다.

검토자는 '연결이 존재한다'가 아니라 '어느 의무가 어떤 변경 조건에서 깨지거나 의미가 바뀌는가'를 확인한다. 후보별 disposition은 needs-edit / review-keep / conflict / assumption-review / conditional / unknown / no-impact 중 하나, 근거와 승인자 버전을 기록한다. 기존 승인된 관계의 수정도 별도 결정 안건이다. 약한 에이전트에는 이미 정해진 필드, 규칙 ID, 단위 및 필수 근거를 주고 빈 칸만 채우게 한다. 애매한 전제를 추측하는 것 대신 not found/unknown을 남기도록 한다.

근거: TRIC의 변경 대안 및 일관성 검사 https://doi.org/10.1016/j.infsof.2014.03.002 ; NLP 조건 https://doi.org/10.1109/RE.2015.7320403 ; NASA의 독립 추적 검토와 승인 https://www.nasa.gov/reference/6-2-requirements-management/ ; SPARQL https://www.w3.org/TR/sparql11-query/

## 6. 반례와 실패 모드

### 6.1 약한 링크와 잘못된 전이

2011년 TRIC의 CMS 사례 §7.1/Table 1에서는 초기 123개 명시 관계에서 238개 관계가 추론되고 32개 모순 부분이 발견되었다. 링크 수정 이후 118개 명시 관계, 112개 추론 관계, 0개 모순 부분으로 보고됐다. 이는 원래 관계 오류가 파급된 사례이지 수정 모델의 모든 사실이 참임을 증명하지 않는다. 예를 들어 과목 구독이 과목 생성 의무를 반드시 필요로 한다는 requires는 이미 만들어진 과목이 있을 수 있다는 반례로 철회했다. 근거 https://publications.uni.lu/bitstream/10993/12556/1/art%253A10.1007%252Fs10270-009-0142-3.pdf

따라서 inferred relation도 입력 근거에 의존한다. 우리 예시: '같은 승인 화면'을 공유한다는 weak link는 승인 정책의 의미 의존을 보장하지 않는다. A conflicts B, B conflicts C에서 A conflicts C는 성립하지 않는다. $x=1$, $x=2$, $x=1$이면 앞의 두 충돌은 성립하지만 처음과 끝은 호환된다. 형식 반례 자체가 금지 규칙의 근거다.

### 6.2 순환

진부분집합 의미의 requires/refines만으로 구성된 동일 문맥의 순환은 그 관계 공리와 모순이다. 그러나 실제 공학 의무는 상호 충족 필요성(동치), 자원 피드백, 모드별 방향 변화 또는 공동 제약을 가질 수 있다. 모든 순환을 삭제하는 대신 SCC(strongly connected component, 상호 도달 가능한 최대 노드 집합)로 묶어 각 관계의 타입·문맥을 확인한다. 동치이면 equivalence 그룹으로 모델링하고, 모순이면 링크/요구를 재검토한다. 서로 다른 가드가 필요한 순환이면 경로가 동시에 활성 가능한지 검사한다. 그래프 도달성 자체는 SPARQL §9가 지원하지만 의미상의 순환 판정은 별도 규칙이다. https://doi.org/10.1007/s10270-009-0142-3 ; https://www.w3.org/TR/sparql11-query/

### 6.3 변형과 대체 선택, 비단조 제약

우리 자체 반례: 요구 A는 '빠른 모드에서 인증 A 또는 인증 B 사용'을 뜻한다. $\varphi_A\Rightarrow(B\lor C)$이지 $\varphi_A\Rightarrow B$와 $\varphi_A\Rightarrow C$는 아니다. B 삭제 후 C가 유효하다면 A를 반드시 수정할 필요는 없고 대체 선택과 조건을 검토한다. XOR 그룹이면 $(B\lor C)\land\neg(B\land C)$이다. 변형 분석의 문헌 기반: Benavides, Segura, Ruiz-Cortés (2010), *Automated analysis of feature models 20 years later: A literature review*, Information Systems 35(6), 615–636. https://doi.org/10.1016/j.is.2010.01.001 ; 저자 연구 저장소 https://www.isa.us.es/featuremodelanalysis/

수치 제약은 한 방향으로 전파하지 않는다. 온도 $T$ [°C]의 요구 $20\le T\le30$, 별도 안전 가정 $T\ge25$에서 상한을 24로 낮추면 결합 모순이다. 반대로 하한을 15로 완화하면 기존 25 이상의 모델은 모두 유지된다. 단위가 같아도 '더 작게'가 항상 개선은 아니다. 세 요구 $x\ge0, y\ge0, x+y<0$은 각각의 두 요구 조합은 충족 가능하지만 전체는 불가능하다(논리 반례). 제약 그룹을 통째로 확인한다.

삭제·예외 도입은 이전 결론을 철회해야 한다. 예를 들어 '모든 요청은 승인 필요'에서 '긴급 복구 요청은 예외'를 도입하면 이전의 전칭 추론을 새 문맥에서는 사용할 수 없다. 이것은 고정 논리계에서 사실만 추가하는 단조 추론과 별개인 버전 교체/기본값 철회 문제이다. 기존 그래프와 추론 결과를 덮어쓰지 말고 새 버전에서 다시 계산한다. OWL 열린 세계 근거: https://www.w3.org/TR/owl2-primer/ ; 프로젝트의 비단조 조건 처리 성능: not found.

### 6.4 링크 누락, 용어 누락, 정답의 한계

Arora 등의 B.5 누락 사례(§VIII)와 Zhang 등의 타입 모호성은 관계가 비어 있어도 실제 영향이 존재할 수 있음을 보여준다. https://people.svv.lu/sabetzadeh/pub/RE15.pdf ; https://doi.org/10.1016/j.infsof.2013.07.001

우리 방어책: 승인된 관계 탐색과 미확정 관계 탐색을 분리한다. 동일 concept ID, 단위/측정량 ID, 역할 ID, 예외 ID, 공통 가정, 상위 목표의 미충족, 동의어/상하위 용어 관계를 조사한다. NLP/LLM은 후보만 만들고 관계 타입·방향·guard·문장 근거를 독립 확인한다. 미정의 용어·새로운 의무·고립 노드·사용되지 않는 상위 요구는 report의 unknown/gap으로 표시한다. 근거 없이 영향 없음으로 처리하거나 단순 키워드가 겹쳤다고 requires로 저장하지 않는다. 관계가 없는 것이 무영향을 증명하지 않는 OWL 의미: https://www.w3.org/TR/owl2-primer/

| 실패 | 잘못된 접근 | 보완 |
|---|---|---|
| 약한 링크 폭발 | relatedTo*를 영향으로 확정 | 링크 타입, 변경 조각, 조건 검사 |
| 순환 | visited(node)만 사용 또는 모두 삭제 | 상태별 방문, SCC와 문맥 제약 |
| OR/XOR | 각 선택지를 모두 필수로 전파 | 그룹 조건 및 구성 가능성 |
| 누락 | 경로가 없으면 무영향 선언 | 공통 가정/용어 기반 독립 탐색, unknown |
| 변경 철회 | 이전 추론을 새 버전에 그대로 사용 | 불변 기준선과 재추론 |
| 상한/하한 교차 | 값 변화 크기만으로 영향 결정 | 제약 충족 가능성 및 반례 |
| 불명확한 정답 | 사후 수정된 파일을 정답으로 사용 | 요구의 재검토/편집 필요성 독립 라벨링 |
| 자동 판정 과신 | LLM 자신감 수치를 확률로 취급 | 교정 실험 전 비확률 점수, 인간 최종 결정 |

표는 우리 제안의 정리이며 근거는 위 각 절의 URL이다.

## 7. 요구사항 전용 영향 보고서 — 실제 적용 양식

### 7.1 고정 머리말

변경안 ID, 발화 원문 ID, 기준선 ID/hash, 제안 버전, 비교 시점, 변경 이유, 작성자, 독립 검토자, 규칙 버전, 용어집 버전, 고려한 문맥/제외 범위, 시드 목록, 직접/간접 후보 수, 미해결 수, 반례 수, 검토 상태, 최종 인간 결정. 작성자와 검토/승인 역할을 분리하고, 독립 검토자가 사람이 아닌 경우에도 최종 인간 판정을 명시한다.

원칙: 문서 길이보다 필수 사실 채움 여부를 검증한다. 미입력·근거 없음·unknown·해당 없음은 서로 다른 값이다. 사실 필드의 존재와 내용의 타당성을 구별한다. 근거: NASA 추적/승인 https://www.nasa.gov/reference/6-2-requirements-management/ ; W3C 검증 보고 https://www.w3.org/TR/shacl/

### 7.2 행 단위 템플릿

| 필드 | 기입 규칙 |
|---|---|
| requirementId@revision / facetId | 재검토할 요구 문장 조각 또는 가정·임계값의 고유 식별자 |
| before / proposed | 기존 문구와 개정안 문구 또는 유지 여부; 모르면 unknown |
| impactKind | 의무 강화/완화/삭제/범위 변경/정의 변경/가정 오류/충돌/할당 불충분/기타 |
| directOrIndirect / evidencePath | 타입·방향·간선 ID·문맥·시드의 연결 경로 |
| reason / violatedCondition | 어느 기존 의미·조건이 새 기준에서 성립하지 않는지 |
| witness / assumption | 반례 모델·불만족 핵 또는 사람 검토 증거, 적용 가정 |
| alternatives | 요구 유지/개정/제약 재배분/관계 재정의 등 선택지 |
| disposition / reviewer / decision | 확정/조건부/유지/미해결 및 검토 이유와 최종 승인 |
| evidenceRefs / ruleId | 원문 위치, 용어·관계·규칙 버전 |

### 7.3 완성 예시(가상, 프로젝트의 실측·현행 정책이 아님)

기준선 B0: 승인 판정 계약에 '일반 작업에서 독립 검토부터 최종 승인까지 총 소요시간은 120초 이하이어야 한다'라는 R-EX-01이 있다고 가정한다. 변경안 C-EX-01은 이를 60초로 강화한다. 전제: 독립 검토 단계와 인간 승인 단계가 순차 실행, 동일 기산점, 오버헤드 상한 10초로 합의된 가상 문맥이다. 숫자는 설명용이고 실제 조직 시간 목표는 not found.

가상의 할당 R-EX-02/03은 각각 상한 70초/40초를 가지고, 가정 A-EX-04가 오버헤드 10초를 선언한다. $70+40+10=120$은 옛 예산에 맞지만 새 예산은 초과한다. $l_{review}+l_{approval}+h\le60$은 새 충분조건이다. 두 하위 상한만으로 실제 실행이 항상 120초라는 뜻은 아니지만 이전 상한의 합으로는 새 SLA 충족을 보장할 수 없다. 또한 R-EX-05의 독립 승인 규칙을 시간 부족 때문에 임의로 제거하는 것은 별도 요구 변경이다.

| 대상 | 경로/종류 | 재검토 이유 | 대안·판정 |
|---|---|---|---|
| R-EX-02@v1: 독립 검토 ≤70초 | 01 allocatesTo 02, 직접 | 개별 상한과 새 총 예산의 정합성/할당 충분성이 깨짐 | 02·03 공동 재배분 또는 01 수정; needs-review |
| R-EX-03@v1: 인간 승인 ≤40초 | 01 allocatesTo 03, 직접 | 합산 상한 120초가 60초 초과 | 공동 재배분; 단독 03의 40초가 반드시 잘못된 것은 아님 |
| A-EX-04@v1: 오버헤드 ≤10초 | 01→02 assumes 04, 간접 가정 | 새 예산에 필요한 여유 산정에서 10초 전제의 타당성 확인 | 가정 확인 후 유지/변경; assumption-review |
| R-EX-05@v1: 작성자는 스스로 승인할 수 없음 | 02 refines 검토 의무, 05 constrains 02, 간접 검토 | 시간 단축을 위한 역할 병합안이 나올 경우 기존 독립성 의무와 충돌 가능 | 역할 분리 유지; 병합 조건부 충돌, 자동 완화 금지 |
| R-EX-06@v1: 긴급 복구 요청에 별도 시간 계약 적용 | variant/guard=emergency | 변경안은 normal만 적용. 긴급 범위도 바꾸는지 불명확하면 조건 확인 | normal-only 확정 시 no-impact; 범위 불명확 시 unknown |
| M-EX-07@v1: 소요시간 기산점=검토 시작 | 01 definesMetric 07, 직접 | 60초의 지표 정의를 이전과 동일하게 유지해야 비교 가능 | 분모/기산점 보존 여부 명시; review-keep |
| R-EX-08@v1: 화면의 상태 색상 | sharesTopic만 존재 | 색 변경 의무는 시간 계약과 관계 없다고 가정 | no-impact, 전파 중단; 근거 기록 |

여기서 M-EX-07은 시간의 기산점/종료점 정의를 가진 지표 계약이며 단일 소요시간의 분모는 없다. 준수율을 따로 정의한다면 분모는 유효 일반 작업 수, 분자는 총 시간 60초 이하인 유효 일반 작업 수로 정한다. 60초 경계는 ≤이므로 포함한다.

예시 보고서에는 개발 단계, 코드를 고칠 파일명, 시험 다시 실행 목록을 넣지 않는다. 최종 안건은 '60초 목표를 채택할 것인지, 기존 독립성을 유지하며 예산을 어떻게 배분할 것인지, 긴급 모드는 범위에서 제외할 것인지'이다. 정답·근거 부족으로 수정안 확정은 보류할 수 있다.

### 7.4 누락 기계 점검과 승인 규칙

우리 제안의 최소 필수사실 목록 $K_j$는 (요구 또는 영향 항목 ID, 전후 문구, 변화 종류, 적용 조건, 방향 있는 경로 또는 미발견 표시, 이유, 근거, 판단자, 판정 상태)의 구체화된 슬롯 집합이다. 충족 슬롯 집합 $F_j$는 값이 존재하며 구조·출처 검사를 통과한 슬롯이다.

$$
C_{facts}(j)=\frac{|F_j\cap K_j|}{|K_j|}
$$

분모는 해당 변경안에서 필수로 정해진 사실 슬롯 수, 분자는 실제 검증 가능한 값이 채워진 필수 슬롯 수다. not found 또는 unknown을 근거 확인 완료로 계산하지 않고, 명시적인 해당 없음은 적용 불가 이유를 확인한 뒤 별도 집계한다. $|K_j|=0$은 N/A로 한다. 100%는 필수 슬롯이 채워졌다는 뜻일 뿐 의미적 정확도·전파 완전성의 증명이 아니다.

승인 게이트(우리 제안): 기준선 일치, 필수 사실 누락 없음 또는 명시적 인간 예외 결정, 핵심 충돌/unknown 처분, 작성자-승인자 분리, 독립 분석 결과의 근거 경로, 사람의 최종 verdict가 필요하다. 게이트가 충족되지 않으면 pending으로 보존한다. 자동으로 새 요구를 채택하지 않는다. 보고서의 이유 적합성은 독립 검토가 확인한다. 권위 지침 https://www.nasa.gov/reference/6-2-requirements-management/ ; 검증 형상 https://www.w3.org/TR/shacl/ ; 구체 게이트는 자체 제안.

## 8. 도입 순서와 비교 실험

1. 최소 구현: 기존 요구/가정/임계값 노드에서 불변 버전과 변경 조각, 승인 관계 타입·방향·조건을 등록하고 one-hop 후보/이유를 출력한다. 전역 relatedTo 추적을 기준 비교로 둔다.
2. 관계 정비: 이미 기록된 상위/하위 의미 및 용어집으로 requires/refines/constraints를 정리한다. 그래프 링크가 단순 작업 이력인지 의미 관계인지 분리한다. 새 타입에는 계약과 반례가 먼저 필요하다.
3. 수치 계약부터 형식화: 범위·비교·단위·합산 예산의 SAT/구간 분석을 도입하고 자연어 판정이 어려운 행은 unknown으로 출력한다.
4. 다단계/변형: guard가 붙은 다중 경로, OR/XOR, 순환과 모순 그룹을 처리한다. 동일한 예시를 기본/긴급/실패 모드에서 각각 실행한다.
5. 링크 후보 자동화: NLP/LLM은 누락 의존성과 정규화 필드 후보를 생성한다. 약한 에이전트가 근거 슬롯을 채우고 독립 검토자가 확인한다.
6. 독립 판정과 실제 채택: 그래프 확정·변경 승인·평가 정답을 각각 분리한다. 저장 전 기존 기준선 변경 여부를 점검한다.
7. 실제 정답지 기반 채택 실험: 위 §4의 A0–A5를 비교하고 direct/indirect, 강화/완화, 단일/복합, 링크 누락, 변형, 순환, 갈등 해소로 층화한다. 보고서에 사건별 |U|, |A|, |P|, TP, FP, FN, 이유 적합률 및 시간의 원자료를 보존한다.

이 순서는 우리 상황에 맞춘 권고이며 보편적 최적 순서 또는 기간·인력 수 산정은 아니다. 근거: 도구 평가의 비용 문제 https://doi.org/10.1109/MoDRE.2014.6890826 ; formal change rules https://doi.org/10.1016/j.infsof.2014.03.002 ; 관계 탐지 https://roi.shaktilab.org/pdf1.pdf ; 기준선 관리 https://www.nasa.gov/reference/6-2-requirements-management/

## 9. 조사 한계, 미확인 사항, 서지

- 시드 3편 모두 DOI와 제목을 확인했다. 제공된 ScienceDirect URL은 직접 열기 403이었다. 첫 번째는 대학 공개 전문, 두 번째는 공개 초록 및 일부 본문 절·저자 서지, 세 번째는 저널 pre-proof HTML 텍스트 및 기관 초록으로 조사했다. 제2 시드 전문과 제3 시드 모든 결과표의 안정적 열람: not found.
- 핵심 PDF 네 편(2011/2014 Goknil, MoDRE, Arora 2015)의 화면 캡처도 시도했으나 cache miss/timeout이었다. 읽을 수 있는 원문 텍스트·표 추출을 이용했으며, Deshpande 2020의 해당 결과 페이지는 화면도 확인했다. 확인하지 못한 값은 만들지 않았다.
- 자동 전파 규칙의 완전성과 전이 확률의 보편값, 최대 탐색 깊이, 모든 한국어 요구에 적용되는 cutoff, AI-agent 위주 소규모 팀에서 독립 재현된 의미 영향 정확도: not found.
- 기존 저장소 그래프의 실제 스키마와 기준선에 대한 적합성 및 위 의사코드 실행 결과: not found(문헌 연구이며 코드 구현을 수행하지 않음).
- 연구 정답은 사례 저자·전문가 판단에 기반한 경우가 많고, 서로 다른 연구의 모집단·시드 포함·라벨 단위·분모가 다르므로 성능 수치를 하나의 통합 정확도로 평균하지 않았다. 엄격한 독립 다기관 복제에서 우위를 확립한 결과: not found.
- 이 보고서의 관계 계약, SAT 분류, named graph 구조, 상태명, 사실 충족률 및 가상 예시는 문헌에서 파생한 자체 제안이다. 원문 정의와 구분하고 운영 채택은 로컬 실증 후 판단한다.

핵심 문헌 및 규격(본문 각 주장에도 URL을 제시함):

| 출처 | 서지 / 원문 |
|---|---|
| Goknil, Kurtev, van den Berg, Veldhuis, 2011 | Software & Systems Modeling 10, 31–54. https://doi.org/10.1007/s10270-009-0142-3 ; https://publications.uni.lu/bitstream/10993/12556/1/art%253A10.1007%252Fs10270-009-0142-3.pdf |
| Goknil, Kurtev, van den Berg, Spijkerman, 2014 | Information and Software Technology 56(8), 950–972. https://doi.org/10.1016/j.infsof.2014.03.002 ; https://publications.uni.lu/bitstream/10993/16320/1/1-s2.0-S0950584914000615-main.pdf |
| Zhang, Li, Zhu, Jeffery, Liu, Wang, Li, 2014 | Information and Software Technology 56(1), 40–53. https://doi.org/10.1016/j.infsof.2013.07.001 ; https://www.sciencedirect.com/science/article/pii/S095058491300147X |
| Goknil, van Domburg, Kurtev, van den Berg, Wijnhoven, 2014 | IEEE MoDRE. https://doi.org/10.1109/MoDRE.2014.6890826 ; https://ris.utwente.nl/ws/portalfiles/portal/5535750/Modre_Paper.pdf |
| Arora, Sabetzadeh, Goknil, Briand, Zimmer, 2015 | IEEE RE, 6–15. https://doi.org/10.1109/RE.2015.7320403 ; https://people.svv.lu/sabetzadeh/pub/RE15.pdf |
| Alkaf, Hassine, Binalialhag, Amyot, 2019 | Journal of Systems and Software 157, 110397. https://doi.org/10.1016/j.jss.2019.110397 ; https://www.academia.edu/101091670/An_automated_change_impact_analysis_approach_for_User_Requirements_Notation_models |
| Deshpande, Motger, Palomares, Kamra, Biesialska, Franch, Ruhe, Ho, 2020 | IEEE RE. https://roi.shaktilab.org/pdf1.pdf |
| Darif, Niu, Abdellatif, Briand, Ramesh, Adiththan, 2026 | arXiv 프리프린트. https://arxiv.org/html/2602.22456v1 |
| Benavides, Segura, Ruiz-Cortés, 2010 | Information Systems 35(6), 615–636. https://doi.org/10.1016/j.is.2010.01.001 |
| NASA | Systems Engineering Handbook §6.2, https://www.nasa.gov/reference/6-2-requirements-management/ ; SWE-053, https://swehb.nasa.gov/spaces/7150/pages/16449679/SWE-053%2B-%2BManage%2BRequirements%2BChanges |
| W3C | OWL 2 Primer (2012), https://www.w3.org/TR/owl2-primer/ ; SPARQL 1.1 Query (2013), https://www.w3.org/TR/sparql11-query/ ; RDF 1.1 Concepts (2014), https://www.w3.org/TR/rdf11-concepts/ ; SHACL (2017), https://www.w3.org/TR/shacl/ |

## 10. 최종 권고 → 근거 대응표

| 우리 시스템에 적용할 권고 | 기대되는 변경 | 출처 URL / 근거 한계 |
|---|---|---|
| 요구사항 수준 의미 영향 보고서를 별도 산출 | 코드/시험 목록이 아닌 요구 의무·가정·임계값 재검토 | https://doi.org/10.1016/j.infsof.2014.03.002 ; https://doi.org/10.1109/RE.2015.7320403 |
| 관계 타입·방향·의미 계약·증거를 저장 | 단순 도달성과 필요조건/상세화/충돌을 분리 | https://doi.org/10.1007/s10270-009-0142-3 ; https://doi.org/10.1016/j.infsof.2013.07.001 |
| 변경 전후 속성/제약 및 변경 이유를 차분 | 같은 요구 ID라도 강화·완화·삭제·조건 변경을 구별 | https://doi.org/10.1016/j.infsof.2014.03.002 ; https://people.svv.lu/sabetzadeh/pub/RE15.pdf |
| 타입 있는 경로와 guard로 직접/간접 후보 생성 | 무의미한 약한 링크 전파 억제 및 설명 가능성 | https://doi.org/10.1016/j.infsof.2014.03.002 ; https://www.w3.org/TR/sparql11-query/ |
| 정답 기반 precision/recall, 총 검토시간 비교 | 실제 영향 누락과 사람의 부담을 동시에 측정 | https://doi.org/10.1109/MoDRE.2014.6890826 ; https://doi.org/10.1109/RE.2015.7320403 |
| 뷰/조건별 슬라이스를 쓰되 자동 확정하지 않음 | 관련 의무의 후보만 선택, 제한된 모델 연구의 과신 방지 | https://doi.org/10.1016/j.jss.2019.110397 |
| 독립 검토와 최종 인간 승인 | 작성자 자기 승인 차단 및 관계 오류 수정 | https://www.nasa.gov/reference/6-2-requirements-management/ ; https://doi.org/10.1016/j.infsof.2013.07.001 |
| 가정·지표·용어 ID 및 관계 후보 탐색 | 숨은 동의어/상하위 개념 및 링크 누락 발견 | https://people.svv.lu/sabetzadeh/pub/RE15.pdf ; https://roi.shaktilab.org/pdf1.pdf ; https://arxiv.org/html/2602.22456v1 |
| OR/XOR 선택 및 제약 그룹 검사 | 대체안과 다중 제약의 모순/해소를 검토 | https://doi.org/10.1016/j.is.2010.01.001 ; https://doi.org/10.1007/s10270-009-0142-3 |
| 기준선 분리와 형상 검증, unknown 명시 | 자동화가 없는 정보를 사실로 만들지 않으며 버전 혼합 방지 | https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/owl2-primer/ ; https://www.w3.org/TR/shacl/ |
| 약한 에이전트는 슬롯과 근거만 채우게 하고 승인 금지 | 보고서 길이가 아니라 필수 사실 충족을 검사 | https://www.w3.org/TR/shacl/ ; https://www.nasa.gov/reference/6-2-requirements-management/ (슬롯 계약과 수치 기준은 자체 제안) |
| 현지 검증 전 범용 성능을 주장하지 않음 | 사례 연구의 긍정 결과와 준실험의 부정 결과를 모두 반영 | https://doi.org/10.1016/j.infsof.2014.03.002 ; https://doi.org/10.1109/MoDRE.2014.6890826 |
