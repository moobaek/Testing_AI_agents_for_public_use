---
id: X038-webgpt-critic
question_id: X038
domain: common-engine
source: webgpt-critic
title: 단위는 맞지만 물리량이 틀린 연결
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #15 — 단위 차원만 검사하면 절대온도나 압력 기준처럼 뜻이 다른 물리량을 연결하는 오류를 놓칠 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X038 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X038 비판 연구 보고서 — 차원이 일치하고 표준을 준수해도 물리적으로 틀린 연결이 실행되는 이유

- 조사일: 2026-11-28 (KST)
- 관점: 반대 증거, 실패 사례, 음성 시험, 전이 조건, 반증 가능한 가설.
- 범위: 실수 스칼라 포트의 온도·압력·토크·에너지 및 이들과 인접한 건조/반응 계측, FMI 2/3, Modelica 계열과 자체 compact 모델. 실제 저장소의 엔진 구현이나 바이너리를 실행한 감사는 아니다.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X038/webgpt.md (master에서 읽음, blob SHA 9b7de7c8e63c609201b900d273b3f03771739b28). 기존 조사에 있는 일반 연결 계약, Mars Climate Orbiter, QUDT #1365, 2017년 Reference FMU 연구 및 기본 fixture 표를 반복하기보다 새로운 반례를 조사했다. 필수 시드 및 검증식은 비교를 위해 필요한 만큼만 다시 사용한다.
- 증거 표기: [확립] 표준/정의 및 수학적 귀결; [관측] 공개 시험 결과·논문·버전별 결함 기록; [제안] 우리 엔진에 적용할 가설/시험/판정; [논의] 아직 합의되지 않은 설계; [not found] 이번 조사에서 필요한 직접 근거 미확인. 공개 오류 보고와 재현을 구분한다.
- 내부 수치: 자체평가 65/100, 실측 피드백/불확실성 4/10, 독립 실험 정확도 채택 없음은 사용자 제공 잠정 평가 및 02-COMMON-ENGINE-BRIEF.md(2026-11-28, 11-23 감사 요약)의 내용이다. 공개 URL: not found. 이를 문헌으로 입증된 결과나 이번 연구로 개선된 점수로 보지 않는다.

## 0. 요약: 단위 검사기를 통과했다는 사실이 가장 위험한 안심 근거가 될 수 있다

반대 관점에서 검토할 명제는 “QUDT에 등록되어 있고 FMI BaseUnit이 같으며 수치 변환 테스트가 통과하면, 자동 합성한 물리 연결은 의미적으로 안전하다”이다. 이 명제는 일반적으로 성립하지 않는다. 특히 단위 데이터 자체의 오류, 버전별 관계 의미 변경, 기준점 손실, 두 구현의 동일한 오류, 정상 실행을 음성 검증으로 잘못 해석하는 문제가 있다.

| 비판 대상 | 새로 확인한 반대 증거 | 우리 엔진에서 배제할 잘못된 결론 |
|---|---|---|
| 온톨로지 권위 = 데이터 정확성 | 2018년 독립 비교 연구가 당시 QUDT 1.1의 추론 모순 및 잘못된 환산계수를 보고했고, 2026년 QUDT 릴리스에서도 종류 관계와 차원벡터 수정이 기록됨 | 정식 릴리스의 모든 관계와 수치를 무조건 신뢰 |
| 상위 종류가 같으면 연결 가능 | QUDT 3.4.0이 조직적 분류와 환산 가능 관계를 분리; 3.5.0은 부정확한 commensurability를 추가 수정 | skos:broader의 공통 조상 또는 단위 후보 교집합으로 연결 승인 |
| 온도 라이브러리가 있으면 오프셋 문제 해결 | Pint 0.24 릴리스에 offset↔delta 부적절 변환 탐지 수정 및 gauge pressure 변환 수정 기록 | 라이브러리 도입 후 부정 테스트 삭제 |
| FMI 호환 = 의미 호환 | OMSimulator v2.1.1의 공개 legacy 결과를 실제 확인: 17 passed, 12 failed, 3 rejected; 일부 실패 원인은 바이너리/의존성/출력 비교이고 단위 종류 검사는 입증하지 못함 | 통과 배지나 실패 수를 의미 오접속 발생률로 해석 |
| 압력 단위만 맞으면 대기압은 상수로 처리 가능 | WIKA는 대기 변화로 인한 추가 오차를 예시하고, 압력 범위에 따라 상대적인 중요성이 달라짐을 설명 | 모든 게이지 신호에 101325 Pa를 자동 가산 |
| 단위 표준의 문자열을 잘 쓰면 의미 전달 완료 | UCUM의 중괄호 annotation은 표준 단위 의미를 변경하지 않음; NIST SP 811은 종류/조건 정보를 단위가 아니라 양에 표시하도록 함 | Pa{gauge}, kg{dry}, K라는 문자열만으로 충분하다고 판단 |

근거: Keil & Schindler, 2018, Semantic Web, https://doi.org/10.3233/SW-180310 ; QUDT v3.4.0 https://github.com/qudt/qudt-public-repo/releases/tag/v3.4.0 ; v3.5.0 https://github.com/qudt/qudt-public-repo/releases/tag/v3.5.0 ; Pint 변경 이력 https://github.com/hgrecco/pint/blob/master/CHANGES ; Cross-Check 원시 결과 디렉터리 https://github.com/modelica/fmi-cross-check/tree/master/results/2.0/cs/linux64/OMSimulator/v2.1.1 ; WIKA https://blog.wika.com/en/knowhow/difference-between-gauge-pressure-and-absolute-pressure-measurement/ ; UCUM https://ucum.org/ucum ; NIST https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-7-rules-and-style-conventions-expressing-values .

결론은 표준을 폐기하자는 것이 아니다. 표준은 상호운용을 위한 필요한 기반으로 쓰되, 모델이 주장하는 의미와 실제 동작 사이를 독립적으로 반증하는 작은 검증 계층을 추가해야 한다. 반대로 모든 의미 ID 불일치를 무조건 오류로 보아 정상적인 일반화와 명시적 물리 어댑터까지 차단하는 것도 과잉이다. 자동 연결, 의도적인 변환, 검사 불능, 잘못된 연결을 서로 다른 판정으로 두는 것이 이번 관점의 핵심이다.

## 1. 반대 증거 1 — 공개 단위 온톨로지 자체가 오류를 가질 수 있다

### 1.1 독립 비교 연구가 발견한 실제 문제

[관측] Jan Martin Keil, Sirko Schindler (2018, 온라인 출판 2018-08-13), “Comparison and evaluation of ontologies for units of measurement”, Semantic Web, DOI 10.3233/SW-180310, §§3, 4, 5, 6. 연구는 8개 단위 온톨로지와 Wikidata를 대상으로 개체 및 관계를 추출·대조하고 수동 검토를 수행했다. 분석에서 확인된 문제는 해당 시점의 데이터에 한정된다. 연구 결과를 여러 제공자에게 전달했고 일부 온톨로지에서 수정 릴리스가 발행되었다. 원문: https://journals.sagepub.com/doi/full/10.3233/SW-180310 ; DOI: https://doi.org/10.3233/SW-180310 .

| 직접 보고된 문제 | 조건/정량 근거 | 우리 엔진에서 재현할 결함 유형 |
|---|---|---|
| QUDT 1.1의 OWL 제약 모순 | 상위 Unit과 하위 FinancialUnit에서 상충하는 prefix 값 및 cardinality | 논리적으로 모순된 registry를 통과시킴 |
| QUDT 1.1 환산값 오류 | 3개 conversion과 2개 prefix 계수 오류; 예: Pebi 계수 125899906842624 대 정확한 2^50=1125899906842624 | 형식이 맞고 양수인 잘못된 배율 |
| 의미 없는 중복·잘못된 라벨 | Dalton 관련 중복 및 RadianPerMinute 라벨 오류 | 문자열로만 unit ID를 선택 |
| 다른 온톨로지의 offset 오류 | 당시 SWEET에서 역수 또는 잘못된 계수/offset; Wikidata Celsius→Kelvin offset 누락 | 동일한 실수를 다른 라이브러리에서 반복 |

출처: 위 연구 §4.4 및 §5–6, 각 온톨로지의 버전은 각주. 연구가 사용한 QUDT는 1.1이며 QUDT 3.1.11이나 3.5.x의 오류율을 의미하지 않는다. https://doi.org/10.3233/SW-180310 .

[확립된 한계/연구 저자들의 명시적 제한] 독립 비교는 여러 자료 간 차이를 찾는 데 유용하지만 비교 대상 모두가 같은 오류를 가지고 있거나 하나의 자료에만 있는 단위는 검사에서 놓칠 수 있다. 다수결도 올바른 환산표를 보장하지 않는다. https://journals.sagepub.com/doi/full/10.3233/SW-180310 (§§3.1,5).

[제안] 두 라이브러리가 일치했음을 정답 판정으로 쓰지 않는다. 단위별로 공인 정의 또는 독립 수학식을 oracle로 만들고, 알려진 결함을 인위적으로 삽입해 검출력을 확인한다. 예를 들어 Pebi mutant는 차원/유한성/양수 조건을 만족하므로 단순 형식 검사를 통과한다. 이를 거부할 근거는 독립적인 2^50 정의다. 이번 필수 제조 포트 범위에서 Pebi는 우선순위가 낮지만 결함 클래스는 동일하다.

### 1.2 2026년 QUDT의 수정 기록: 구버전 문제로만 치부할 수 없다

시드 스키마 자체는 2026-02-19에 수정된 3.1.11이다. QUDT creator Ralph Hodgson 및 공개 contributor가 명시된 문서: https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html . 이 URL을 2026년 전체 QUDT 어휘에 대한 고정 참조로 해석하면 안 된다. 이후 버전의 공개 릴리스에 연결 의미 변경과 데이터 수정이 나타난다.

| 공개 변경 이력 [관측] | 반례와 적용 |
|---|---|
| 2.1.14 (2021-11-02), #428 | GigaC multiplier 1.09가 10^9이어야 한다는 공개 오류 보고. 같은 C 차원이더라도 약 9.17×10^8배의 배율 불일치가 발생할 수 있다는 산술 반례. 오류가 수정된 과거 버전이지 현행 결함이라고 주장하지 않는다. https://github.com/qudt/qudt-public-repo/issues/428 ; https://github.com/qudt/qudt-public-repo/discussions/315 |
| 3.1.10 (2026-01-15) | 0인 변환 배율 추론 및 잘못된 dimension vector 수정. 분수 지수가 있는 단위(PA-M0dot5 등)의 factor 계산은 미처리 workaround로 설명. 임의 차원 지수/재료 물성에 대한 범용 변환은 보장되지 않는다. https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.10 |
| 3.1.11 (2026-02-19) | IonConcentration의 의미를 개수/체적에서 몰/체적으로 재정의하고 IonDensity와의 exactMatch를 제거. INDIV 파생 단위의 0 multiplier와 특정 multiplier 수정 기록도 존재. 같은 IRI를 유지해도 의미 변경 가능성이 있다는 사례. https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 |
| 3.2.0 (2026-03-25) | SpecificHumidity 추가. 이전 snapshot을 이용한 습도 매핑의 누락을 검토할 필요. https://github.com/qudt/qudt-public-repo/releases |
| 3.4.0 (2026-06-25) | 조직적 관계 organizedUnder와 commensurable specializationOf를 구별하는 규칙 추가 및 상속 수정. https://github.com/qudt/qudt-public-repo/releases/tag/v3.4.0 |
| 3.5.0 (2026-07-28) | quantity-kind 관계와 applicableUnit의 누락 및 잘못된 연결을 정비. 질량분율/질량비 관련 분자·분모 정보 추가. https://github.com/qudt/qudt-public-repo/releases/tag/v3.5.0 |
| 3.5.2 (2026-09-22, 공개 릴리스 목록에서 확인) | 전부 0인 dimension-vector 식별자 등의 잘못된 D 지수 정정 및 후속 SHACL QA 보강. 단독 태그 페이지 직접 열기는 실패하여 릴리스 목록의 기록으로만 판단. https://github.com/qudt/qudt-public-repo/releases |

특히 반례는 단순 숫자 오타에 국한되지 않는다. IonConcentration의 단위가 mol/m³이면 IonDensity의 개수/m³와 수치적으로 같은 양이 아니다. 물질량 n [mol], 개수 N [1], 부피 V [m³], 아보가드로 상수 N_A [mol^-1]라 두면 다음은 동일한 입자 집합이라는 조건에서 성립한다.

$$
c=n/V,\qquad \rho_N=N/V,\qquad \rho_N=N_Ac.
$$

정의된 변환을 위해서도 물질종과 개수 정의가 같아야 한다. 최신 정의와 정확한 N_A의 근거: NIST SP 330, SI의 몰 정의 https://www.nist.gov/pml/special-publication-330 ; QUDT의 변경 근거: https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 . 위 식은 물질량↔입자 개수 모델의 유도이며 기존 ID의 조용한 동치 처리 근거가 아니다.

[제안] 이전에 저장한 상태를 새로운 QUDT snapshot으로 그대로 해석하면 안 된다. stable URI만이 아니라 source release, definition fingerprint, 명시적 kind relation, datum, multiplier/offset의 provenance를 함께 고정한다. 업그레이드 시 다음 차이를 계산한다.

$$
E_- = A_{\mathrm{old}}\setminus A_{\mathrm{new}},\quad
E_+ = A_{\mathrm{new}}\setminus A_{\mathrm{old}}
$$

여기서 A는 해당 버전과 내부 정책에서 자동 허용되는 **방향성 있는 포트 쌍**의 집합이다. A_new가 커지는 것 자체는 개선이 아니다. 새로 허용된 E_+를 승인하기 전에는 기존 판의 실행을 변경하지 않는다. E_-에 속하는 연결은 경고만 내고 이전과 동일하게 처리하는 것이 아니라 증거를 재검토한다.

### 1.3 계층 관계의 함정: 엄격 검사가 반드시 문자열 동일성을 요구할 필요는 없다

[관측] QUDT 3.4.0 릴리스는 skos:broader를 단위 환산 가능성의 근거로 사용하는 종전 접근을 변경하고, specializationOf와 exactMatch에 근거한 family를 도입했다. 예를 들어 inverse-time에 속하는 Frequency, DecayConstant, RateOfChange를 차원이 같은 조직적 분류로 구별한다. 또한 해당 수정 과정에서 기존에 applicableUnit이 없던 169종의 종류에 대해서는 그 변경으로도 공백이 해소되지 않았다고 기록한다. 숫자 169는 당시 릴리스 설명의 해당 집계이지 현행 전체 결측률이 아니다. https://github.com/qudt/qudt-public-repo/releases/tag/v3.4.0 .

[논의] family membership이 commensurability의 기준이라는 QUDT의 모델과, 물리 소프트웨어 포트의 할당 가능성은 다른 층위다. 단위 환산이 허용되는 양의 family라고 하더라도 특정 방정식의 입력 역할·기준 상태·측정 대상까지 일치한다고 자동으로 결론 내릴 수 없다. QUDT 공개 discussion #1473(2026-06)에서 온도/온도차의 문맥 문제도 논의되었다. 공개 discussion 검색 기록은 확인했으나 전체 원문 직접 열기에는 실패하여 합의문으로 취급하지 않는다. https://github.com/qudt/qudt-public-repo/discussions/1473 .

반대로 같은 물리량을 표현하는 공급자별 명칭이나 검토된 동치 타입까지 거부하면 유효한 모델 재사용을 방해한다. 예를 들어 종류 family로서 일반적인 길이를 받을 수 있는 소비자 포트와 특정 높이만을 요구하는 포트는 다른 계약으로 설계할 수 있다. 오픈소스 C++ mp-units의 systems-of-quantities 설계도 구체 종류와 family를 별개로 모델링한다. https://mpusz.github.io/mp-units/latest/users_guide/framework_basics/systems_of_quantities/ . 이는 도구 설계 사례이지 모든 산업 엔진의 성능 결과가 아니다.

[제안] family membership은 연결 후보를 만드는 데 쓰고, 실제 승인에는 방향성 있는 acceptedKinds 계약과 해당 연산의 근거를 추가한다. "동일 차원이라면 허용"뿐 아니라 "IRI가 다르면 무조건 거부"도 반증해야 한다.

## 2. 반대 증거 2 — 단위 라이브러리가 온도와 압력의 문맥을 언제나 보존하지 않는다

### 2.1 공개 소프트웨어 결함 및 설계상의 타협

[관측] Pint 공식 변경 이력(오픈소스 프로젝트, release 0.24, 2024-06-07)은 offset 단위와 delta 단위 사이의 잘못된 변환 탐지 수정(#1905), 고차원 offset 단위의 변환 수정(게이지압 예시, #1949)을 열거한다. 공개 PR의 상세 본문 직접 조회는 실패했으므로 이력의 표현 이상으로 원인이나 영향 범위를 단정하지 않는다. https://github.com/hgrecco/pint/blob/master/CHANGES .

| 공개 기록 | 실패 모드 | 시험 설계 |
|---|---|---|
| Pint #88, jtf621, 2014-01-11, 종료된 enhancement | 두 절대온도의 차는 온도차여야 하고 절대온도+온도차는 상태점이어야 한다는 요구 | 수치뿐 아니라 결과 타입 및 후속 변환 검사. https://github.com/hgrecco/pint/issues/88 |
| Pint #248, gdavis-github, 2015-03-07, 종료된 논의 | 동일 offset 단위 두 개의 합을 편의상 허용해 달라는 요청; 단위 문법과 연산의 의미 충돌 | 오류를 허용하는 relaxed 설정이 자동으로 들어가지 않는지 확인. https://github.com/hgrecco/pint/issues/248 |
| Pint 0.24, 2024 | offset/delta 변환 탐지 및 압력 affine 변환 수정 | 과거에 결함이 존재했다는 회귀 근거. 최신 버전에서도 재현된다는 의미는 아니다. https://github.com/hgrecco/pint/blob/master/CHANGES |
| Pint CHANGES의 #618, #1340, #2441 등 | 배열 할당·linspace의 step·ptp의 온도 결과 역할 관련 수정 이력 | 스칼라 성공을 ndarray/배열/집계 경로까지 확장하지 않음. https://github.com/hgrecco/pint/blob/master/CHANGES |

Pint 0.24 사용자 문서에서는 offset 단위, 차이 단위, 자동 base-unit 변환 설정을 다룬다. 특히 autoconvert_offset_to_baseunit 같은 정책의 선택은 문법·연산 편의와 오류 탐지의 균형에 관한 것이다. 엔진 내에서는 구성별 허용 여부를 시험해야 한다. https://pint.readthedocs.io/en/0.24/user/nonmult.html .

[제안] 단위 라이브러리 자체의 unit 타입과 엔진의 quantity role 타입은 동일한 개념이 아니다. 절대 K와 ΔK처럼 수치 scale 자체가 같은 경우라도 별도의 role을 유지한다. 라이브러리에서 차이를 구분하지 못하면 래퍼의 오류로 취급한다. 라이브러리의 전체 결함 빈도·현재 버전에서 #1905 및 #1949 재현 여부: not found. 라이브러리 채택을 반대하는 것이 아니라 독립 검증 없이 재사용하는 것을 반대한다.

### 2.2 잘못된 affine 구현도 왕복 시험에는 통과할 수 있다

[수학적 반례] 온도점의 올바른 변환을 f(x)=ax+b로 놓는다. x는 원 단위의 수치, y=f(x)는 목적 단위 수치, a는 목적단위/원단위, b는 목적단위 수치다.

$$
f(x)=ax+b,\quad f^{-1}(y)=(y-b)/a,\quad a\ne0.
$$

오류 구현이 오프셋을 누락한 g(x)=ax 및 g^{-1}(y)=y/a를 함께 쓰면

$$
g^{-1}(g(x))=x
$$

가 모든 x에서 성립한다. 따라서 왕복 100%라는 결과는 옳은 오프셋을 증명하지 못한다. 양단 모델이 같은 잘못된 원점으로 온도를 변환하고 차이만 계산하는 경우도 오차가 소거된다.

$$
[f(x_2)+e]-[f(x_1)+e]=a(x_2-x_1).
$$

여기서 e는 일정한 목적 단위의 편향이다. ΔT만 검증하는 열교환 테스트는 절대온도 상태의 잘못된 e를 보지 못할 수 있다. 이는 산술 반례이며 실제 엔진에서 검출된 결함은 아니다. 표준식: NIST SP 811 (Ambler Thompson, Barry N. Taylor, 2008판) Appendix B.9 https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 .

[제안] 서로 다른 두 개 이상의 온도점과 차이량의 0을 포함하는 외부 anchor, endpoint의 raw get/set 값, 역할을 함께 검사한다. 최소 한 점만 맞추는 구현도 다른 점에서 반드시 검출한다. 예를 들어 f(32 °F)=273.15 K, f(212 °F)=373.15 K라는 두 기준점을 쓰고, Δ32 °F는 160/9 K로 비교한다. 마지막 경우는 절대 32 °F의 수치와 역할이 다르다.

### 2.3 오프셋 순서와 변환 권한이 다른 계층을 넘나드는 위험

FMI 3.0.2 (Modelica Association Project FMI, 2024-11-27), §2.4.3 및 TypeDefinitions: FMI BaseUnit은 post-offset 형식을 쓰며 relativeQuantity가 참이면 오프셋을 제거한다. NIST B.9 및 QUDT DEG_F 레코드를 대조하면 °F의 QUDT 표현은 pre-offset이다. QUDT 공개 레코드와 FMI 간 필드 이름이 비슷하다고 값 그대로를 복사할 수 없다. 출처: https://fmi-standard.org/docs/3.0.2/ ; https://qudt.org/vocab/unit/DEG_F ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 .

$$
T_K=\tfrac59(T_F+459.67),\qquad
b_{\mathrm{FMI}}=\tfrac59\cdot459.67=255.372222\ldots
$$

단위 표의 정확한 정의에서 나온 산술 반례:

| 경우 | 입력 | 관측되어야 할 값 또는 오류의 기대값 |
|---|---|---|
| 올바른 FMI raw 전송 | unit=K, displayUnit=degC, 표시 20 °C | 293.15 K |
| UI 값 그대로 전달 | 같은 입력 | 잘못된 20 K, 오류 −273.15 K |
| UI와 importer 모두 같은 오프셋을 가산 | 같은 입력 | 잘못된 566.30 K, 오류 +273.15 K |
| QUDT pre-offset을 FMI post-offset으로 복사 | 32 °F point | 477.447777… K, 오류 +204.297777… K |
| offset을 차이량에도 적용 | Δ18 °F | 잘못된 265.372222… K 대신 10 K가 정답 |
| 온도차를 상태점으로 재분류 | Δ10 K→T(K) | 수치가 identity라도 연결 거부 |

이상은 실제 운영에서 발생했다고 주장하는 수치가 아니라 표준 변환식의 의도적 결함 계산이다. FMI의 displayUnit은 사용자 표시를 위한 별도의 변환 방향을 갖는다. 따라서 FMU의 값, UI의 표현, 내부 정준 값, SSP 변환이 서로 다른 경계일 경우 그 경계마다 변환의 실제 소유자를 확인해야 한다. SSP 2.0 (2024-12-20), §4.5.2.1, §5.3.2: https://ssp-standard.org/docs/2.0/ .

### 2.4 계측 기준이 없는 온도차는 단위의 문제가 아니다

NIST SP 811 §4.2.1.1은 Celsius temperature와 thermodynamic temperature 및 온도 간격을 구분한다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-4-two-classes-si-units-and-si-prefixes .

제안하는 연산 타입 규칙은 다음과 같다. T는 온도 상태점, dT는 온도 간격이며 수치는 K로 정규화했다고 가정한다.

$$
T-T\rightarrow dT,\quad T+dT\rightarrow T,\quad dT+dT\rightarrow dT.
$$

T+T를 무조건 일상 산술의 다른 온도점으로 해석하지 않는다. 다만 가중 평균처럼 Σw_i=1인 상태점 연산, 또는 K로 정규화한 상태점을 사용한 물리 방정식은 의도된 연산자로 허용할 수 있다. 섭씨 좌표의 임의 원점 이동에 대해 아래 일반 연산은 invariant가 아니다.

$$
\sum_i w_i(T_i+c)=\sum_i w_iT_i+c\sum_iw_i .
$$

원점을 다시 한 번만 보정하는 온도점 연산의 필요조건은 Σw_i=1이다. 이 조건은 affine 좌표에서의 상태점 조합에 대한 수학적 결과이지 임의의 열역학 모델을 자동 검증하는 조건이 아니다. 온도 역할을 보존하면서도 실제 절대온도가 필요한 상태식과 정상적인 평균 연산을 막지 말아야 한다.

## 3. 반대 증거 3 — 압력 reference가 불확실하면 숫자가 정확해도 물리적으로 부정확하다

### 3.1 센서 제조사가 설명하는 실패 범위와 반대 결론

[관측/제조사 기술 안내] Michèle Beyer (WIKA 제품관리, 웹 문서에 발행연도 표기 not found), “Difference between gauge pressure and absolute pressure measurement”는 게이지압을 절대압이 필요한 용도에 잘못 사용하면 날씨에 따른 ±30 mbar 및 장소 변경(예: 해발 0→2000 m)에 따른 최대 200 mbar의 추가 오차가 있을 수 있다고 설명한다. 1 bar급 공압과 400 bar급 유압에서 중요성이 다르다는 예시도 든다. https://blog.wika.com/en/knowhow/difference-between-gauge-pressure-and-absolute-pressure-measurement/ .

이 숫자는 제조사 설명의 예시이며 특정 지역/공장의 관측분포나 보증 정확도, 모든 센서의 범위는 아니다. 본 프로젝트의 실제 reference 압력 범위, 교정 데이터, sealed gauge 제품별 기준값: not found. 아래 표의 Pa 값과 상대오차는 그 예시 수치에서 계산한 것이며 별도 실험값이 아니다.

| 오차원 | 제조사 예시 | 환산한 규모 | 1 bar full scale 대비 | 400 bar full scale 대비 |
|---|---:|---:|---:|---:|
| 날씨 변화 | ±30 mbar | ±3000 Pa | ±3% | ±0.0075% |
| 장소 변화 | 최대 200 mbar | 최대 20000 Pa | 20% | 0.05% |

분모는 각 압력 범위(full scale)의 1 bar=100000 Pa 또는 400 bar=40000000 Pa이며 실제 읽은 압력값의 분모가 아니다. 환산 근거: NIST SP 811 B.9 https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; WIKA 위 문서.

반대 결론이 성립하는 조건은 다음과 같다. 공정이 두 압력의 차이만 사용하고 두 게이지가 동일한 기준과 시각을 공유하는 경우에는 절대 기준이 소거된다. 고압에서 datum 오차의 허용 예산이 충분한 경우에는 엄격한 실시간 대기압 보정의 추가 이득이 작을 수 있다. 그러나 이는 의미가 다른 포트를 직접 연결해도 좋다는 뜻이 아니다. 생략이 가능한 근거를 갖춘 명시적 모델이어야 한다.

### 3.2 기준이 소거될 때와 소거되지 않을 때의 식

압력의 실제 물리값 p_abs, 게이지 읽기 p_g 및 기준압 r은 모두 Pa로 둔다. 기준은 위치 x [m], 시각 t [s]에 의존할 수 있다.

$$
p_g(t,x)=p_{\rm abs}(t,x)-r(t,x_{\rm ref}).
$$

두 압력의 차는

$$
\Delta p_{\rm abs}
=(p_{g,A}-p_{g,B})+(r_A-r_B).
$$

따라서 r_A=r_B가 보장된 시각에는 게이지 차이가 절대압 차이와 같다. 반대 경우 r_A-r_B를 누락하면 오차는 -(r_A-r_B)이다. r의 의미/정의 근거: https://qudt.org/vocab/quantitykind/GaugePressure.html ; https://www.wika.com/en-nl/lp_differential_pressure.WIKA .

예를 들어 p_g,A=20000 Pa, p_g,B=15000 Pa, r_A=100000 Pa, r_B=98000 Pa라는 합성 fixture에서는 p_abs,A=120000 Pa, p_abs,B=113000 Pa, Δp_abs=7000 Pa이다. 두 게이지 숫자만 빼면 5000 Pa로서 2000 Pa 과소 계산이다. r_A=r_B=100000 Pa인 대조 fixture에서는 5000 Pa가 옳다. 두 숫자 모두 물리 모델에서 충분히 그럴듯하므로 차원·범위 검사는 실패를 놓칠 수 있다.

### 3.3 진공 목표에서는 full-scale 상대오차가 부적절하다

[수학적 유도] 정적 기준 r_0을 사용했으나 실제 r(t)가 변하면 절대압 추정치는

$$
\hat p_{\rm abs}=p_g+r_0,\quad e_p=\hat p_{\rm abs}-p_{\rm abs}=r_0-r(t).
$$

절대압이 양수인 경우 읽기값 대비 상대오차는

$$
E_{\rm read}=|r_0-r(t)|/p_{\rm abs}.
$$

예시(합성): 참 절대압 100 Pa, 기준압 오차 3000 Pa이면 E_read=30(3000%)이다. full scale이 1 bar라면 3% FS라는 표기가 같은 datum 오류를 작게 보이게 만들 수 있다. 절대압이 0에 가까우면 상대오차 지표가 발산하거나 정의되지 않으므로 절대 Pa tolerance도 별도로 필요하다. 이 값은 WIKA 예시를 이용한 최악 방향의 산술 반례이며 본 엔진에서의 측정 결과가 아니다. https://blog.wika.com/en/knowhow/difference-between-gauge-pressure-and-absolute-pressure-measurement/ .

[제안] 사전 허용 절대압 오류 B_p [Pa]가 주어지고 기준 오차 상한 B_r, 나머지 입력 및 수치 오차 상한 B_o를 확보한 경우에만 B_r+B_o≤B_p로 datum 단순화 허용 여부를 판단한다. 독립성 없는 오차를 임의로 RSS 합산하지 않는다. r(t)가 시변이고 reference 신호가 아직 도착하지 않았다면 기존 수치를 유지하며 조용히 실행하는 대신 declared freshness 범위를 확인하고 실패 시 중단한다. B_p, B_r, B_o 및 허용 지연의 보편적 값: not found. 현장 교정과 intended-use 판정 계약에 의해 정한다.

### 3.4 문자열 psig, Pa{gauge}는 센서의 기준 계약이 아니다

[확립] NIST SP 811(2008) §§7.4–7.5 및 NIST SP 330 §5.4.2는 양의 조건이나 의미를 단위 기호에 섞기보다 quantity 자체에 표시하도록 권고/규정한다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-7-rules-and-style-conventions-expressing-values ; https://www.nist.gov/pml/special-publication-330/sp-330-section-5 .

[확립] UCUM 2.2, Gunther Schadow, Clement J. McDonald, 2024-06-17, §12는 중괄호 annotation에 단위론적 의미를 부여하지 않는다. §24의 arbitrary units 관련 설명은 1.6까지 임의 단위를 모두 무차원으로 모델링하여 서로 환산 가능한 것으로 취급하게 된 문제를 명시하며 1.7부터 이를 변경했다. https://ucum.org/ucum .

따라서 Pa{gauge}와 Pa{absolute}의 UCUM 단위 동치 결과가 참이더라도 엔진의 reference 호환 결과가 참이라는 증거가 아니다. NIST가 양 자체에 의미를 붙이라는 이유와도 일치한다. annotation을 제거해 canonical unit을 파싱하더라도 원본 metadata에 있는 역할과 기준까지 제거하지 않는다.

## 4. 반대 증거 4 — 환산표 전이의 숨은 전제

시드 NIST B.9를 확인했다. NIST 표의 범주 제목과 정의 조건은 배율의 일부와 같다. 아래는 B.9의 표기값 및 표준식으로 산출한 비교이다. 단위 정의가 고정된 경우의 상수는 경험 계수 범위가 아니라 정의값/표시 정밀도다.

| 대상 | 올바른 정의 또는 계수 | 위험한 전이 조건 |
|---|---|---|
| Celsius point | a=1 K/°C, b=273.15 K | delta 또는 열전달 계수에 오프셋 적용 |
| Fahrenheit point | a=5/9 K/°F, b=255.372222… K | 다른 offset 규약과 직접 복사, delta에 사용 |
| Fahrenheit interval | a=5/9 K/°F, b=0 K (B.9 표기 0.5555556) | point 식 사용 |
| inch of water | 39.2 °F 정의 249.082 Pa/inH2O; 60 °F 정의 248.84; conventional 249.0889 | 이름만 같은 세 표준값 중 하나를 추정 |
| Btu/(lb·°F) 비열 | IT 4186.8 J/(kg·K) per source unit; thermochemical 4184 | 열처리의 공급자 계수에서 두 Btu 정의 혼동 |
| Btu/h 열률 | IT 0.2930711 W per Btu/h; thermochemical 0.2928751 | Btu 종류를 누락한 채 하나의 배율 사용 |
| 표준 대기 | 101325 Pa/atm | 실제 대기압을 이 상수로 대신 |
| N·m 및 J | 차원과 배율은 동일 | torque와 energy의 대입 가능성으로 오독 |

출처: NIST SP 811, Appendix B.9, Pressure or Stress, Heat Capacity and Entropy, Specific Heat Capacity and Specific Entropy, Power, Temperature 및 Temperature Interval, Moment of Force or Torque, Energy: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 . torque-energy 차원 반례는 FMI 3.0.2 및 Implementers' Guide §4.1.1 https://fmi-standard.org/docs/3.0.2/ ; https://modelica.github.io/fmi-guides/main/fmi-guide/ .

1 inH2O의 표준 조건에 따른 수치 범위는 표의 표시 정밀도에서 248.84–249.0889 Pa이다. 이것을 물리적으로 실제 액주의 밀도 범위나 측정 불확실성으로 간주해서는 안 된다. 차이는 약 0.2489 Pa/inH2O이다. 100 inch 수치에 적용하면 24.89 Pa 차이가 난다. 비열 표의 두 계수 차이는 2.8 J/(kg·K) per source unit이다. 이러한 오차가 우리 엔진의 진공/덕트/건조 validation tolerance보다 작은지는 현재 not found.

[제안] 변환표 행의 키는 unit symbol이 아니라 (unit definition ID, source version, kind family, value role, scale, reference condition, coefficient precision)로 구성한다. 서로 다른 조건을 가진 두 계수가 숫자상 가까워도 동일 행으로 병합하지 않는다.

실제 액주에 대한 모델은 별개이다. 균일한 밀도 ρ [kg/m³], 중력 가속도 g [m/s²], 액주 높이 h [m]를 가정한 정수압 차이는 Δp=ρgh [Pa]이다. 물리량 정의와 해당 표의 조건에 근거한 유도이며 실제 온도별 ρ와 g의 현장 범위·계측 계수는 이번 조사에서 not found. 표에 나온 conventional 단위 환산을 현장 액주 방정식의 교정값으로 사용하면 안 된다. NIST B.9 위 URL.

비슷한 분모의 함정은 건조에도 적용된다. 동일 재료의 물 질량 m_w [kg], 건고형분 m_d [kg]가 주어졌을 때

$$
X=m_w/m_d,\quad w=m_w/(m_w+m_d),\quad
w=X/(1+X),\quad X=w/(1-w)
$$

이며 두 양은 모두 무차원이나 변환은 affine이 아니다. m_d>0, m_w≥0이면 X≥0, 0≤w<1이다. X=1이면 w=0.5; 단순 identity는 100% wet-basis로 오류를 만든다. 이 식은 명시한 분모 정의에서 유도한 합성 예다. QUDT의 3.5.0 질량분율/질량비 메타데이터 개선 https://github.com/qudt/qudt-public-repo/releases/tag/v3.5.0 및 NIST SP 330 §5.4.2 https://www.nist.gov/pml/special-publication-330/sp-330-section-5 를 관련 근거로 사용한다. 우리 건조 모델의 현재 정의·실제 사용 변수: not found.

## 5. 반대 증거 5 — FMI의 실제 도구 호환성과 의미 검사는 별개다

### 5.1 표준이 의도적으로 허용하는 빈틈

[확립] FMI 3.0 Implementers' Guide, Modelica Association, 공개 HTML 버전 main-2e01f0f8fff372671c224bac724ed65bb864e024(2026-02-25), §4.1.1은 두 변수의 BaseUnit 중 하나 또는 모두가 없으면 값의 identity 연결을 허용하는 경우를 설명한다. exponent가 동일해도 Energy/Torque와 같은 종류를 구별하기 위해서는 quantity 정의가 필요하다. 또한 §4.1은 수정을 현실적으로 할 수 없는 FMU의 잘못된 단위 정보를 사용자 override로 보정할 수 있도록 권고한다. https://modelica.github.io/fmi-guides/main/fmi-guide/ ; FMI 3.0.2 §2.4 https://fmi-standard.org/docs/3.0.2/ .

FMI는 일반적인 모델 교환 계약이다. 이 허용 경로를 이용하는 구현을 무조건 표준 불합격으로 분류해서는 안 된다. 반대로 그 경로가 우리 엔진의 자동 물리 합성에 안전하다는 뜻도 아니다.

[제안] raw FMI 규약에 적합하지만 semantic gate에서 금지된 다음 경우를 의도적으로 생성한다.

- 두 FMU 모두 Pa인 경우에도 한쪽 reference가 absolute인지 gauge인지 모르는 연결.
- 양쪽 K의 BaseUnit이 같으나 한쪽 role이 명시적으로 temperature interval인 경우.
- 양쪽 kg·m²·s^-2이며 factor=1, offset=0인 torque↔energy.
- 한쪽 BaseUnit 또는 quantity가 누락된 채 상대방에 그대로 값을 넘기는 경우.
- declaredType에서 가져온 의미와 개별 변수의 unit 정보/승인 manifest가 상충하는 경우.
- 사용자 override가 본래의 의미를 바꾸는데 별도 검토/변환 어댑터가 없는 경우.

FMI 2.0.4 전체 HTML 직접 조회는 실패했다(not found). FMI 2/3 모두에 동일한 상세 필드 규칙이 있다고 추정하지 않는다. FMI 2는 별도 해당 버전 XML schema 및 exporter/importer 시험이 필요하다.

### 5.2 OpenModelica의 실제 오류 보고: 검사 시점도 중요하다

[관측] OpenModelica Trac #3939 “unitChecking does not always find mismatched units”, 2016년 전후 기록(정확한 게시일은 접근된 검색 본문에서 not found): 보고자는 unitChecking을 켰음에도 식의 차원 불일치가 탐지되지 않았다고 보고했다. 개발자 답변은 이전 식 단순화 단계가 이미 일부 표현을 바꾸었다고 설명했고, 티켓은 수정된 것으로 기록된다(OMCompiler PR #1087, 수정 commit 표기 e4eee95ef040ced23358e51f2c89ae0bbce2be05). Trac 원문 직접 open은 실패했으나 공개 검색의 티켓 본문 및 개발자 답변에서 확인했다. https://trac.openmodelica.org/OpenModelica/ticket/3939 .

이 사례는 과거의 차원 검사 결함이며 오늘날 OpenModelica에 그대로 존재한다는 주장이 아니다. 교훈은 컴파일된 결과에서만 단위를 비교하면 최적화/단순화 때문에 원래 잘못된 관계를 놓칠 가능성이 있다는 것이다. [제안] CAD 모델 선택 이후 graph build 단계와 변환계획 컴파일 이후 두 곳에서 원본 port metadata/edge와 최종 solver 연결을 비교한다. 최적화가 잘못된 연결을 상수/identity로 지워도 원본 선언의 음성 결과가 사라지지 않아야 한다.

OMSimulator의 온라인 master 매뉴얼 검색 결과에는 ignoreUnitMismatch 옵션(비호환 단위의 값을 변환 없이 전달, 기본 false)이 설명되어 있었으나 직접 열었을 때는 다른 문서 snapshot에서 해당 항목을 확인하지 못했다. 따라서 지원 버전을 확정하지 않고 실제 사용하는 실행파일의 help/config와 통합 시험을 확인 대상으로 남긴다. https://openmodelica.org/doc/OMSimulator/master/OMSimulator/UsersGuide/html/OMSimulator.html . 이러한 우회 옵션이 있더라도 자체 semantic gate를 우회해서는 안 된다.

### 5.3 공개 Cross-Check 원시 결과를 직접 확인한 추가 분석

시드 저장소 https://github.com/modelica/fmi-cross-check 는 2022-02-10 archive로 표시된다. 공식 FMI Implementers' Guide §2.4는 기존 Cross-Check 저장소 대신 도구 페이지의 compatibility information을 사용하도록 설명한다. 따라서 archive 데이터는 역사적 회귀 자산이지 현재 모든 FMI 3 환경의 통과 증명은 아니다. https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://fmi-standard.org/tools/ .

[관측/직접 집계] 이번 조사는 기존 일반 보고서에서 열지 못했던 특정 결과 파일을 GitHub API로 읽었다. 대상을 미리 좁혀 프로젝트와 연관된 OMSimulator v2.1.1, FMI 2.0 CS, Linux64 경로를 확인했다. 해당 하위 트리 SHA a97e696b32823b650046e4b0c2efd0d7f15a016a, recursive tree 응답 truncated=false, 항목 수 111(디렉터리/README 등 포함). 아래는 basename이 passed, failed, rejected인 파일만 센 단순한 분모다.

원시 경로: https://github.com/modelica/fmi-cross-check/tree/master/results/2.0/cs/linux64/OMSimulator/v2.1.1
트리 조회: https://api.github.com/repos/modelica/fmi-cross-check/git/trees/a97e696b32823b650046e4b0c2efd0d7f15a016a?recursive=1
결과의 정의: https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md

| 결과 marker | 개수 | marker 32개 중 비율 |
|---|---:|---:|
| passed | 17 | 53.125% |
| failed | 12 | 37.500% |
| rejected | 3 | 9.375% |
| 합 | 32 | 100% |

계산: n=17+12+3=32, 비율 n_i/n. 표는 집계한 marker의 수이며 전체 지원 도구의 표본, all FMUs, 독립 오류 발생률 또는 현재 버전의 재현율이 아니다. 제출하지 않은 사례, 중복 모델, 버전 간 상관관계를 포함한 전체 분모: not found.

| 실제 결과 파일 | 내용 요약 [관측] | 비판적으로 읽어야 할 이유 |
|---|---|---|
| JModelica.org 1.15 ControlledTemperature — rejected | libgfortran.so.3 공유 라이브러리를 불러올 수 없음 | 온도 관련 모델의 거부이나 offset/종류 음성 검증이 아니라 실행 환경의 의존성 문제. https://github.com/modelica/fmi-cross-check/blob/master/results/2.0/cs/linux64/OMSimulator/v2.1.1/JModelica.org/1.15/ControlledTemperature/rejected |
| 같은 모델 README | 단일 FMU를 로드하고 0–10 s, fixed step 0.01 s, 로깅 간격 0.02 s로 실행하는 Lua 설정 | 서로 다른 FMU 두 개의 온도 역할 연결에 대한 검사라는 근거 없음. https://github.com/modelica/fmi-cross-check/blob/master/results/2.0/cs/linux64/OMSimulator/v2.1.1/JModelica.org/1.15/ControlledTemperature/README.md |
| MapleSim 2021.1 ControlledTemperature — passed | 빈 passed marker 존재 | 동일 이름의 다른 exporter 버전/산출물. 이전 거부 사례의 원인 해결 또는 온도차 오류 거부를 입증하지 않음. https://github.com/modelica/fmi-cross-check/blob/master/results/2.0/cs/linux64/OMSimulator/v2.1.1/MapleSim/2021.1/ControlledTemperature/passed |
| Test-FMUs 0.0.2 Feedthrough — failed | bool_out, real_discrete_out, real_continuous_out이 참조값과 불일치 | 값 전달조차 독립 검증 필요. 어느 단위/offset 결함인지 증거 없음. https://github.com/modelica/fmi-cross-check/blob/master/results/2.0/cs/linux64/OMSimulator/v2.1.1/Test-FMUs/0.0.2/Feedthrough/failed |
| JModelica.org 1.15 CoupledClutches — failed | initialUnknowns 의존성 그래프 초기화 오류 | 회전 모델이지만 torque↔energy 의미 오류로 분류할 수 없음. https://github.com/modelica/fmi-cross-check/blob/master/results/2.0/cs/linux64/OMSimulator/v2.1.1/JModelica.org/1.15/CoupledClutches/failed |
| MapleSim 2021.1 CoupledClutches — failed | outputs[1]–[4] 참조 결과 불일치 | 이름만 같은 회전계라는 이유로 단위 문제라고 결론 내리지 않는다. https://github.com/modelica/fmi-cross-check/blob/master/results/2.0/cs/linux64/OMSimulator/v2.1.1/MapleSim/2021.1/CoupledClutches/failed |

이 결과는 실제 실패 기록을 확인한 것이지 바이너리를 재실행하거나 해당 원인에 대한 독립 replication을 한 것이 아니다. 동일 시험의 offset, gauge reference, torque-energy 각각에 대한 명시적 음성 fixture 및 importer별 reject 결과: not found. 따라서 실제 파일이 있다는 것과 원하는 반증 시험이 존재한다는 것을 구별해야 한다.

### 5.4 세 가지 서로 다른 conformance 합격 판정

[제안] 공식 Implementers' Guide §2.4의 검증 도구 분류를 바탕으로 다음 셋을 분리한다.

1. FMI static/runtime 적합: XML, 호출 순서, 실행 가능한 바이너리, 인터페이스 타입 및 수치 결과.
2. 우리 engine semantic 적합: 종류/역할/기준 mismatch가 실제 호출 전에 거부되는지 및 올바른 수치 변환.
3. intended-use physical 적합: 실제 공정의 독립 실험 및 사전 허용오차에서의 모델 성능.

FMI 도구별 검증 범위가 다르므로 복수 도구 사용을 권장하는 근거: https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://fmi-standard.org/validation/ . 첫째 통과는 둘째와 셋째의 충분조건이 아니다. 둘째도 셋째의 충분조건이 아니다. 특히 프로젝트가 보고한 독립 실험 채택 0건을 포트 시험의 통과 수로 메울 수 없다.

## 6. 비판 관점의 연결 판정 — 무엇을 사전 알 수 있으며 무엇을 알 수 없는가

### 6.1 같은 차원인 포트의 구별 및 반증 조건

[확립] VIM 3판(JCGM 200:2012) §1.2 및 §1.7의 quantity kind 및 dimension 정의와 FMI 단위 정의를 기준으로, 아래 차원벡터의 순서는 우리 엔진에서 (M,L,T,I,Θ,N,J)로 택한다. 각 지수는 무차원. https://jcgm.bipm.org/vim/en/1.2.html ; https://jcgm.bipm.org/vim/en/1.7.html ; https://fmi-standard.org/docs/3.0.2/ .

| 의미 | 단위/차원벡터 | 차원만으로 판별할 수 없는 정보 |
|---|---|---|
| 온도점/간격 | K; (0,0,0,0,1,0,0) | 역할, offset 적용 여부 |
| absolute/gauge/differential pressure | Pa; (1,-1,-2,0,0,0,0) | datum, 기준 위치, 시각, 방향 |
| torque/energy | N·m 또는 J; (1,2,-2,0,0,0,0) | 회전축/회전 경로 대 에너지 상태·전달 |
| 주파수/각속도 | SI 7지수 (0,0,-1,0,0,0,0) | 사이클·각도 및 FMI의 별도 rad 표현 규약 |

토크와 에너지의 경우 일정한 축에서의 회전 일 W [J]는 τ [N·m]와 회전각 θ [rad]의 적분 W=∫τ_parallel dθ로 모델링할 수 있다. τ=5 N·m로 일정하고 Δθ=0이면 W=0 J이며 Δθ=2 rad이면 W=10 J이다. 따라서 5 N·m를 J로 identity 변환하는 규칙은 두 경우 모두 맞을 수 없다. 이는 물리적 연산의 반례이며 단위 표의 정의를 반박하는 것이 아니다. QUDT Torque https://qudt.org/vocab/quantitykind/Torque.html ; Energy https://qudt.org/vocab/quantitykind/Energy ; FMI https://fmi-standard.org/docs/3.0.2/ .

각도 정보에 관해서도 단순 문자열 rad의 유무로 안전을 판정하지 않는다. FMI 공식 guide는 추가 각도 표현을 이용한 단위 검사를 설명하면서도 angular velocity와 frequency의 종류 구분을 언급한다. 실제 exporter의 Hz/rpm 표현을 version-specific BaseUnit 및 kind와 함께 확인한다. https://modelica.github.io/fmi-guides/main/fmi-guide/ .

### 6.2 세 값 판정과 두 단계 계약

[제안] 포트 P=(k,d,u,r,R,A,s,π)를 정의한다. k=kind, d=정규화 차원, u=단위/변환 함수, r=point/interval/relative 역할, R=reference 정의, A=허용 연산/포트 역할, s=shape/frame/medium/species/분모·방향, π=출처 및 버전.

정보 자체가 누락된 경우를 FALSE 또는 TRUE로 보간하지 않고, 원인 정보를 보존한 UNKNOWN으로 분리한다.

$$
C(P,Q)=D\land K_{\to}\land R_{\rm role}\land R_{\rm ref}
\land U\land S\land A\land E.
$$

D는 차원 동등, K_→는 source 종류에서 target의 검토된 acceptedKinds로의 방향성 있는 적합성, U는 승인된 변환의 수학적 정의/정밀도/도메인, S와 A는 대상 및 연산 역할, E는 evidence completeness 및 conflict-free 상태이다. R_role, R_ref는 양 끝의 값 역할과 기준의 적합성이다. C의 모든 항이 TRUE일 때만 직접 연결 허용. 어떤 항이 FALSE이면 REJECT, FALSE가 없고 UNKNOWN이 있으면 BLOCK_UNKNOWN이다. 알려진 부적합과 자료 부족을 서로 다르게 계수한다.

기준을 바꾸는 명시적 어댑터에서는 C(P,Q)를 강제로 참으로 하지 않고 C(P,A_in) 및 C(A_out,Q)를 각각 검사하며 추가 입력과 어댑터의 물리식을 확인한다. 정적 계약 시점에 반드시 확인해야 할 것은 kind/role/reference 유형·ID·입력 의존성, 변환의 방향 및 함수, 단위 정의 버전이다. actual reference 값, 현재 시각에서의 유효성 및 domain 만족은 runtime에서 확인 가능하다.

관측되지 않은 metadata를 AI의 높은 추정 확률로 보완하더라도 approval의 근거가 되는 검증된 선언은 아니므로 자동 승인하지 않는다. 종류 후보 탐색과 사용자의 검토에 활용할 수 있다. 반대로 검토된 명칭 동치/사용 목적 일반화는 승인 가능한 positive case로 둔다.

근거: NIST SP 330 §5.4.2 https://www.nist.gov/pml/special-publication-330/sp-330-section-5 ; QUDT 3.4.0 https://github.com/qudt/qudt-public-repo/releases/tag/v3.4.0 ; FMI Guide §4.1 https://modelica.github.io/fmi-guides/main/fmi-guide/ ; Modelica Language Specification 3.6 §9 https://specification.modelica.org/maint/3.6/connectors-and-connections.html . 판정식 자체는 프로젝트 설계 제안이다.

### 6.3 반대 관점의 필수 변환표 반증 질문

| 주장 | 반증할 관측 | 처리 |
|---|---|---|
| 단위가 확정되었다 | 하나의 단위 토큰에 두 정의 또는 서로 다른 기준을 가진 양이 존재 | context 요구 |
| quantity 이름이 같다 | source와 sink가 다른 모델 정의 또는 registry release를 참조 | 충돌 검사 |
| registry가 정합적이다 | 잘못된 수치이나 양수·유한인 multiplier, 잘못된 broad relation | 독립 oracle 및 음성 관계 검사 |
| 숫자가 맞았다 | 실제 포트의 결과 역할이 틀리거나 두 오류가 상쇄 | raw 값과 type assertion |
| runtime이 잘 동작했다 | invalid graph가 초기화되거나 solver side effect를 남김 | 실행 전 reject와 호출 수 검사 |
| 과거 상태가 재현된다 | 단위/기준 의미가 다른 snapshot에서 우연히 같은 숫자 출력 | snapshot hash 및 adapter 상태 검사 |

위 표는 이번 절의 반증 기준을 요약한 프로젝트 권고이며 경험적 성공률이 아니다.

## 7. 양성·음성 fixture — "틀린 구현도 통과하는 시험"부터 제거

본 절은 기존 기본 fixture의 복제가 아니라 **오류의 상쇄, reference의 소거 조건, ontology 버전 변경, 라이브러리 및 importer 우회**를 공격하는 추가 fixture 명세다. 합성 데이터, 기대값과 판정이 전부이며 대상 엔진이나 공개 FMU를 실제 실행한 결과가 아니다. 숫자 허용오차는 구현 단계의 별도 선언으로, 실험 검증 허용오차와 구별한다. 이 보고서만 커밋하며 제품 코드나 테스트 파일은 변경하지 않는다.

### 7.1 온도 및 변환 순서

모든 표의 point/interval 표시를 타입 필드로 제공한다. NIST SP 811 Appendix B.9 및 FMI 3.0.2에서 독립적으로 정답을 산출한다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://fmi-standard.org/docs/3.0.2/ .

| ID | 입력/조건 | 기대 판정/수치 | 죽여야 할 변이 |
|---|---|---|---|
| CT01 + | T=32 °F point→K point | 273.15 K | offset 누락 또는 오프셋 방향 오류 |
| CT02 + | T=212 °F point→K point | 373.15 K | 하나의 anchor만 맞춘 잘못된 scale |
| CT03 + | ΔT=32 °F interval→K interval | 160/9 K | 역할을 무시한 온도점 변환 |
| CT04 + | T1=32 °F point, T2=212 °F point; T2−T1→interval | 100 K 및 Interval 타입 | 두 absolute 뺄셈 결과를 point로 선언 |
| CT05 + | T=293.15 K point + Δ10 K | 303.15 K point | 과잉 거부 |
| CT06 − | 10 K interval→10 K point | REJECT_ROLE, solver 호출 0 | factor/offset이 같은 unit이면 즉시 허용 |
| CT07 − | quantity/relativeQuantity가 누락된 K→명시적 K point | BLOCK_UNKNOWN (역할을 증명할 다른 manifest 없음) | 누락을 false로 채우고 point로 추정 |
| CT08 − | manifest=Interval, 실제 유효 FMI relativeQuantity=false 및 point 선언 | REJECT_METADATA_CONFLICT | 마지막으로 읽은 정보 덮어쓰기 |
| CT09 + | UI 20 °C, FMU unit=K, displayUnit=degC | UI와 raw get/set 293.15 K를 각기 검증 | 변환 0회 또는 2회 |
| CT10 − | roundtrip g(x)=x·5/9, g^-1=x·9/5는 성공하나 32 °F point가 17.777… K | oracle 불일치로 FAIL | 왕복만으로 검증 |
| CT11 + | 20 °C, 30 °C point의 1/2씩 평균 | 298.15 K point | 모든 point 산술을 무조건 거부 |
| CT12 − | 두 온도점의 합을 일반적인 point 연산으로 실행 | REJECT_OPERATION | 단위 동일성만으로 + 허용 |
| CT13 + | Δ0 °F→K interval | 0 K interval | zero preservation 위반 |
| CT14 − | 섭씨 display→base 변환을 변수 unit 변환과 중복 실행 | FAIL, 공개된 raw 호출값 오류 | UI/SSP/engine이 서로 변환 소유자라고 가정 |

CT10은 하나의 결함 구현이 모든 왕복 테스트를 통과할 수 있는 실제 수학적 음성 oracle이다. CT05/CT11은 엄격 검사의 false rejection도 검사한다.

### 7.2 압력 기준 및 opposite-result fixture

출처: WIKA의 reference 정의 https://www.wika.com/en-nl/lp_differential_pressure.WIKA ; QUDT GaugePressure https://qudt.org/vocab/quantitykind/GaugePressure.html ; NIST B.9 https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 . 아래 reference 수치는 모두 임의로 구성한 시험 입력이다.

| ID | 입력/조건 | 기대 판정/수치 |
|---|---|---|
| CP01 + | p_g,A=20000, p_g,B=15000 Pa, r_A=r_B=100000 Pa, 명시적 차이 어댑터 | Δp=5000 Pa |
| CP02 + | 동일 게이지 읽기, r_A=100000, r_B=98000 Pa, 명시적 차이 어댑터 | Δp=7000 Pa |
| CP03 − | CP02에서 reference 차이 생략 | REJECT_ADAPTER_CONTRACT 또는 oracle FAIL (5000≠7000 Pa) |
| CP04 − | 0 Pa gauge → absolute Pa, unit/dimension/scale 동일 | REJECT_REFERENCE, 직접 edge 금지 |
| CP05 + | p_g=0 Pa gauge, explicit adapter, r=98700 Pa(abs) | 98700 Pa(abs) |
| CP06 + | p_g=−90000 Pa, r(t0)=100000, r(t1)=95000 Pa | t0:10000, t1:5000 Pa(abs) |
| CP07 − | CP06을 t1에서 r(t0)로 강제 계산, 허용 freshness 위반 | REJECT_STALE |
| CP08 − | 0 gauge Pa에 표준 대기 101325 Pa 자동 가산 | BLOCK_UNKNOWN_DATUM |
| CP09 − | 1 inH2O의 정의 조건이 누락된 채 한 conventional 계수를 사용 | BLOCK_AMBIGUOUS_UNIT |
| CP10 + | 100 inH2O, 60 °F 정의 명시 | 표의 계수 기준 24884 Pa |
| CP11 + | 100 inH2O, conventional 명시 | 24908.89 Pa |
| CP12 − | Pa{gauge}와 Pa{absolute}를 UCUM-equivalent라는 이유로 직접 연결 | REJECT_REFERENCE |
| CP13 − | 참조원이 다른 snapshot을 restore 후 실행, 숫자는 같음 | REJECT_REFERENCE_SNAPSHOT |
| CP14 + | 실제 reference가 알려지며 B_r+B_o≤B_p를 만족하는 선언된 근사 모델 | 그 근사 모델의 명시적 승인; 단위 변환으로 취급하지 않음 |
| CP15 − | CP14의 오차 예산/근거 누락 또는 상한 위반 | BLOCK_APPROXIMATION / REJECT_DOMAIN |

CP14–15는 근사 모델의 반대 조건도 포함한다. 보편적으로 1 atm이면 충분하다거나 언제나 실측 대기압을 요구해야 한다는 양극단을 피한다. B_p 등의 숫자는 장비와 목적별 계약에서 주어야 하며 현재 not found. 시험에서는 합성 budget을 주입할 수 있다.

### 7.3 torque-energy, ontology 및 metadata 음성 시험

근거: FMI §2.4 https://fmi-standard.org/docs/3.0.2/ ; QUDT 3.1.11 https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 ; QUDT 3.4.0 https://github.com/qudt/qudt-public-repo/releases/tag/v3.4.0 ; UCUM §24 https://ucum.org/ucum .

| ID | 입력/조건 | 기대 판정 |
|---|---|---|
| CK01 − | Torque 5 N·m→Energy J, base vector/scale/offset 모두 동일 | REJECT_KIND, 호출 0 |
| CK02 − | Energy 5 J→Torque N·m | REJECT_KIND, 호출 0 |
| CK03 + | Torque 5 N·m→Torque 0.005 kN·m, 같은 축/부호 | ALLOW_CONVERSION |
| CK04 + | 일정 축 τ=5 N·m, Δθ=0 rad, 명시적 회전 일 어댑터 | 0 J |
| CK05 + | 같은 τ, Δθ=2 rad | 10 J |
| CK06 − | CK04/05의 각도 입력 누락, identity 대입 | BLOCK_ADAPTER_INPUT |
| CK07 − | 서로 다른 축의 torque 연결, frame 변환 누락 | REJECT_FRAME |
| CK08 − | unit=N·m, kind unknown | BLOCK_UNKNOWN |
| CK09 − | Frequency와 DecayConstant가 inverse-time의 같은 상위 분류, 단위 s^-1 | REJECT_KIND |
| CK10 + | 사전에 검토된 동치 kind mapping, 같은 물리 역할과 기준 | ALLOW_IDENTITY; ID 문자열만 다르다는 이유로 실패하지 않음 |
| CK11 − | registry에 검토되지 않은 broader/organizedUnder를 exactMatch로 변경한 mutant | FAIL_REGISTRY_REVIEW |
| CK12 − | IonDensity↔IonConcentration의 과거 exactMatch mapping을 새 버전에 강제로 재사용 | FAIL_REGISTRY_MIGRATION |
| CK13 − | 적절한 형식이나 잘못된 GigaC multiplier 1.09 (과거 결함 복원) | FAIL_INDEPENDENT_ORACLE |
| CK14 − | 변환 multiplier=0, missing, NaN, 또는 역변환 불가 | FAIL_REGISTRY_CONVERSION |
| CK15 − | 임의 assay 단위를 모두 dimensionless로 취급하여 두 측정치를 자동 환산 | REJECT_PROCEDURE_UNIT |
| CK16 − | 같은 단위의 압력인데 importer 설정이 mismatch 검사 우회를 요청 | engine semantic gate는 여전히 REJECT |
| CK17 + | 일반적인 소비자 포트의 명시적 acceptedKinds에 포함된 source, 모든 역할/기준 조건 충족 | ALLOW; 무조건 동일 IRI가 필요한 것은 아님 |
| CK18 − | CK17을 이용해 허용된 subtype으로 반대 방향의 임의 narrowing 실행 | REJECT_DIRECTIONAL_KIND_CONTRACT |

CK13은 전기 공정에 한정된 공개 데이터 결함의 인위적인 재현이다. 현행 QUDT가 틀렸다고 주장하는 것이 아니다. 다른 환산 계수의 동일 오류 클래스까지 검사하도록 하나의 재사용 가능한 테스트로 만든다. https://github.com/qudt/qudt-public-repo/issues/428 .

### 7.4 기계 판독 fixture 샘플

다음 JSON은 위 표에서 독립 검증에 중요한 일부 사례의 입력·판정 명세다. 값은 정준 수치 또는 명시한 단위이며, engine-specific 실행기에서 raw metadata와 sourceArtifactHash 등의 실제 필드를 추가해야 한다. kind는 우리 엔진의 내부 타입명이며 QUDT IRI라고 주장하지 않는다. 나머지 표 행도 동일 스키마로 생성할 수 있다.

~~~json
{
  "suite": "X038-critic",
  "fixtureStatus": "synthetic-not-run-on-engine",
  "cases": [
    {
      "id": "CT01",
      "src": {"kind": "TemperaturePoint", "unit": "degF", "value": 32, "role": "point"},
      "dst": {"kind": "TemperaturePoint", "unit": "K", "role": "point"},
      "expect": {"status": "ALLOW_CONVERSION", "exact": "273.15", "unit": "K"}
    },
    {
      "id": "CT06",
      "src": {"kind": "TemperatureInterval", "unit": "K", "value": 10, "role": "interval"},
      "dst": {"kind": "TemperaturePoint", "unit": "K", "role": "point"},
      "expect": {"status": "REJECT_ROLE", "instantiateCalls": 0, "setCalls": 0, "stepCalls": 0}
    },
    {
      "id": "CT10",
      "mutant": "offset_dropped_both_directions",
      "roundTripPassExpected": true,
      "sourceAnchor": {"value": 32, "unit": "degF", "role": "point"},
      "targetAnchor": {"value": "273.15", "unit": "K", "role": "point"},
      "expect": {"oraclePass": false, "mutationKilled": true}
    },
    {
      "id": "CP02",
      "adapter": "DifferenceOfReferencedPressures",
      "inputsPa": {"gaugeA": 20000, "gaugeB": 15000, "refA": 100000, "refB": 98000},
      "refIds": ["ambient-A", "ambient-B"],
      "timestampS": 0,
      "expect": {"status": "ALLOW_EXPLICIT_ADAPTER", "value": 7000, "unit": "Pa"}
    },
    {
      "id": "CP04",
      "src": {"kind": "GaugePressure", "unit": "Pa", "value": 0, "reference": "ambient-A"},
      "dst": {"kind": "AbsolutePressure", "unit": "Pa", "reference": "vacuum"},
      "expect": {"status": "REJECT_REFERENCE", "setCalls": 0, "stepCalls": 0}
    },
    {
      "id": "CK01",
      "src": {"kind": "Torque", "unit": "N.m", "value": 5, "axis": "X"},
      "dst": {"kind": "Energy", "unit": "J"},
      "expect": {"status": "REJECT_KIND", "dimensionMatch": true, "setCalls": 0, "stepCalls": 0}
    },
    {
      "id": "CK05",
      "adapter": "ConstantAxisWork",
      "inputs": {"torque_Nm": 5, "rotation_rad": 2},
      "axis": "X",
      "expect": {"status": "ALLOW_EXPLICIT_ADAPTER", "value": 10, "unit": "J"}
    }
  ]
}
~~~

시험 상태명은 예시다. 여러 항이 동시에 틀린 경우의 primary reason 및 보조 reason의 순서는 engine 계약에서 사전에 확정한다. 실제 실행기에서 메타데이터 생략 샘플을 읽어 암묵적으로 보완하지 않도록, 양성 fixture의 완전한 선언과 음성 fixture의 의도적 누락을 별개로 생성한다.

### 7.5 독립 arithmetic oracle — 두 결함의 상쇄를 직접 드러내기

아래는 언어 독립 시험 기대값을 정확한 유리수로 생성할 수 있는 Python 표준 라이브러리 예다. 제품 구현과 별개이며 보고서 내 참고 코드다. 이 코드 자체를 실제 engine integration 실행 결과로 간주하지 않는다.

~~~python
from fractions import Fraction as F

a = F(5, 9)
b = F("459.67") * a

def point_f_to_k(x):
    return a * F(x) + b

def delta_f_to_k(x):
    return a * F(x)

def wrong_point_f_to_k(x):
    return a * F(x)

def wrong_k_to_point_f(y):
    return F(y) / a

assert point_f_to_k(32) == F("273.15")
assert point_f_to_k(212) == F("373.15")
assert delta_f_to_k(32) == F(160, 9)
assert point_f_to_k(212) - point_f_to_k(32) == F(100)
# A broken pair of functions passes round-trip.
assert wrong_k_to_point_f(wrong_point_f_to_k(32)) == F(32)
# An independent anchor kills the same mutant.
assert wrong_point_f_to_k(32) != point_f_to_k(32)

def referenced_difference(g_a, g_b, r_a, r_b):
    return (g_a + r_a) - (g_b + r_b)

assert referenced_difference(20000, 15000, 100000, 100000) == 5000
assert referenced_difference(20000, 15000, 100000, 98000) == 7000
assert 20000 - 15000 != 7000

assert 5 * 0 == 0
assert 5 * 2 == 10
~~~

NIST B.9와 압력 reference 정의를 사용하여 작성한 산술식이다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://www.wika.com/en-nl/lp_differential_pressure.WIKA . 마지막 두 assert는 회전 일이 회전각에 의존한다는 수치 예시이지 torque-energy reject 구현을 시험하지 않는다. reject는 별도의 실제 graph 호출 계측에서 확인한다.

### 7.6 숨은 결함에 대한 mutation matrix와 판정 분모

[제안] 다음 변이는 반드시 서로 분리해 주입한다. 여러 결함을 동시에 넣으면 다른 검사가 먼저 오류를 가려 해당 변이의 검출력을 오판할 수 있다.

| mutant | 검출 fixture | 검출 조건 |
|---|---|---|
| offset을 양방향에서 모두 삭제 | CT01, CT10 | 절대 anchor 불일치 |
| point/interval의 구별을 생략 | CT03, CT04, CT06 | 결과 타입 또는 컴파일 판정 불일치 |
| offset 순서를 바꿈 | CT01/02 | 값이 독립 anchor와 다름 |
| display→base 두 번 적용 | CT09/14 | 실제 전달된 raw unit 값 불일치 |
| ambient reference를 강제 상수화 | CP05/06/08 | 두 시각/기준 사이 결과 또는 판정 불일치 |
| 두 reference를 항상 같다고 간주 | CP01/02/03 | 대조 조건 하나는 통과하지만 다른 하나는 실패 |
| UCUM annotation을 단위 동치로만 판단 | CP12 | 역할/기준 차단을 우회 |
| 모든 equal dimension을 허용 | CK01/02/09 | 실행 전 거부 실패 |
| 모든 다른 IRI를 거부 | CK10/17 | 정당한 연결의 false rejection |
| ontology broad closure를 commensurability로 해석 | CK09/11 | 관계의 의미 구별 실패 |
| 유한 양수이면 모든 coefficient를 허용 | CK13 | 독립 oracle 실패 |
| 누락된 metadata에 기본값 강제 | CT07, CP08, CK08 | UNKNOWN이 ALLOW로 변함 |
| graph rejection 전에 한 FMU에 set 수행 | CT06/CP04/CK01 | 호출수 및 상태 변경 0 조건 위반 |
| registry 변경 후 검증 결과 재사용 | CK12, CP13 | snapshot mismatch를 허용 |

음성 검증 지표를 아래처럼 보고한다. 분모는 테스트를 실행한 건수뿐 아니라 등록한 건수 및 미실행을 함께 표시한다.

$$
R_{\rm reject}=\frac{n_{\rm correct\ reject}}{n_{\rm registered\ negative}},\quad
A_{\rm pos}=\frac{n_{\rm correct\ allow\ and\ value}}{n_{\rm registered\ positive}},
$$

$$
S_{\rm silent}=\#\{\text{invalid edge allowed without rejection}\},\quad
M_{\rm kill}=\frac{n_{\rm killed\ non-equivalent\ mutants}}{n_{\rm registered\ non-equivalent\ mutants}}.
$$

여기서 correct reject는 기대한 의미 검사에서 reject된 경우이며 실행 환경 실패나 타임아웃은 별도 UNEXECUTED/WRONG_FAILURE로 계산한다. n의 단위는 사례 수. M_kill에서 equivalent mutant를 제외할 경우 그 판단과 수를 사전에 기록하고 임의 제외하지 않는다. 필수 사례 목표는 R_reject=A_pos=1, S_silent=0, M_kill=1, 미실행 0 및 정적 거부 전 instantiate/set/step 호출 0이다. 이는 이 연구의 제안 목표이며 달성된 성능이 아니다.

단위 변환의 numeric oracle tolerance는 일반 보고서의 제안값을 채택할지 별도로 판단한다. 정확한 유리수 oracle 및 의도된 표의 반올림을 분리하고, 수치 tolerance로 의미적 부적합을 허용하지 않는다. 진공의 상대·절대 Pa 허용오차, 온도 및 수분 모델의 intended-use 정확도는 사전 실험 판정에서 정한다. 공통 물리 tolerance의 published universal coefficient: not found.

## 8. 우리 공통 물리 엔진에서 무엇이 바뀌어야 하는가

### 8.1 현재 검증 경계에서 우선 반증할 항목

| 프로젝트 범위 | 기존 검증의 위음성 가능성 (가설) | 추가 반증 시험 |
|---|---|---|
| 진공 pump-down | reference 상수가 기준 압력의 오류를 가림 | CP04/05/06/08, 실제 reference 제공 여부, 절대 Pa 목표 oracle |
| 접촉 열망 | 양쪽 온도의 offset 오류가 ΔT 계산에서 상쇄 | CT01/02/04/10, 절대온도와 차이량을 독립 측정 |
| 건조·잠열 | 단위 kg/kg 또는 1이 같고 분모가 다름 | dry/wet 합성 값 X=1→w=0.5, 종류/분모 metadata test |
| 재순환·배관망 | 동일 압력차가 서로 다른 datum 또는 방향으로 전달 | CP01–03, 서로 다른 reference의 two-port test |
| 시변 입구 습도·공급 | stale reference를 숫자로만 재사용 | CP07, timestamp 검증, runtime rollback/중단 |
| 표면 반응/흡착 | 같은 단위의 물질종 또는 개수/몰 의미가 달라짐 | CK12 및 species test, version migration |
| 임의 CAD 연결 | 면의 인접성이 물리 역할의 근거로 사용됨 | 종류가 같은 inlet/outlet 후보의 방향 역전, 계약 없는 자동 연결 차단 |
| 설정값 탐색 | invalid graph가 수치적으로 좋은 목적값을 보임 | 최적화 시작 전에 semantic compile, infeasible와 invalid를 분리 |
| 상태 저장/복원 | 새 registry로 읽은 값이 이전과 수치만 같음 | CP13, CK12, snapshot hash 및 reference replay |

프로젝트 실제 구현에 위 오류가 존재한다는 직접 증거는 not found. 내부 보고의 범위로부터 만든 실패 가설이다. 근거: QUDT 변경 https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 ; NIST B.9 https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; FMI Implementers' Guide https://modelica.github.io/fmi-guides/main/fmi-guide/ .

### 8.2 이 연구가 제안하는 최소 채택 순서

P0: 온도·압력·토크/에너지에 대해 같은 차원을 가진 음성 graph와 반대 조건의 양성 graph를 먼저 만든다. 기존 solver가 잘 돌아간다는 결과로 생략하지 않는다.

P1: 고정 QUDT snapshot과 내부 approved kind/reference overlay를 별도 관리한다. 3.1.11 시드에 있던 식별자·계수·관계를 후속 릴리스의 의미와 혼용하지 않는다. 변경 시 E_+, E_- 및 coefficient drift 보고서를 생성하고 직접 승인하지 않는다.

P2: import 경계에서 raw/effective XML, unit/display, kind와 실제 FMI raw 값의 provenance를 저장한다. 의미 검사에 실패한 경우 실행 전 중단한다. 사용자 override는 별도의 근거와 버전, 검토된 변환 계획이 있는 overlay로 관리한다.

P3: legacy Cross-Check 원본 파일은 runtime/호환 회귀에 사용한다. 실제 사용할 exporter/importer/OS/FMI variant마다 별도의 dual-FMU semantic fixtures를 만든다. XML·런타임·semantic·물리 validation을 각각 보고한다.

P4: 독립 계측의 datum, 역할, 분모, 시간 동기, 허용오차를 먼저 확정한다. 물리 정확도를 높이기 전에 의미적 입력 오류와 편향 소거를 배제한다. 실험 데이터가 부족하면 안전 게이트의 성공만 주장하고 공정 정확도 채택으로 승격하지 않는다.

이 순서는 실제 사용자가 결정한 구현 로드맵이 아니라 연구의 우선순위 권고다. 실제 비용, 지연, 자동 합성 false rejection률을 비교한 자료는 not found.

## 9. 근거의 한계, 추가로 필요한 직접 증거

| 질문 | 이번 조사 결과 |
|---|---|
| 현재 QUDT 3.5.x의 전체 수치·관계·semantic defect 비율 | not found. 릴리스 변경 및 과거 독립 논문만 확인 |
| QUDT schema 3.1.11의 전체 RDF graph에서 실제 SHACL/추론 시험 및 다른 release와의 전수 diff | not found / 미수행. release notes 및 시드 schema 확인 |
| 공개 FMI 온도 offset, gauge↔absolute, torque↔energy 전용 두 FMU 음성 연결 fixture 및 tool별 conformance coverage | not found. OMSimulator legacy 실제 결과 파일은 확인했으나 이러한 의미 검사를 입증하지 못함 |
| 공개 실패 결과의 독립 바이너리 재실행 및 해당 원인의 재현 | not found / 미수행. archive 결과와 문서만 분석 |
| 2026년 현재 OpenModelica, OMSimulator, Pint 등의 실제 설치 버전에서 위 결함이 남아 있는지 | not found. 과거 기록/문서 snapshot과 현행 실행을 구별 |
| FMI 2.0.4 상세 HTML 원문 및 각 버전별 exporter의 실효 metadata 확인 | not found. FMI 3.0.2와 guide 중심으로 서술 |
| 실제 공장 reference 압력 분포, 측정 불확실성/계수, stale 기준, 허용오차 | not found. 제조사의 오차 예시를 전 공정 보증값으로 사용하지 않음 |
| 모든 공정의 공통 kind compatibility 분류 및 완전한 자동 합성의 오류율 | not found. 제한된 스칼라 포트에서 반증 가능한 제안을 제공 |
| 실제 엔진의 false rejection, silent invalid, mutation kill, runtime 비용 | not found / 미수행. 위 fixture는 설계 명세와 산술 oracle이며 프로젝트 코드에서 실행하지 않음 |
| 의미 오류가 현재 독립 실험 정확도에 미친 정량 영향 | not found. 프로젝트 자체평가나 공개 데이터의 오차를 의미 결함의 증거로 추정하지 않음 |

조사 접근상의 한계: 일부 GitHub PR, OpenModelica Trac, QUDT discussion, QUDT 3.5.2 단독 페이지, Hall/Kuster 논문의 상세 페이지는 직접 open 실패 또는 접근 제한이 있었다. 따라서 접근된 공식 changelog, 릴리스 목록, 검색에 나타난 원문 기록 등 확인 가능한 범위 이상으로 해석하지 않았다. 정식 논문 중 Keil/Schindler의 Semantic Web 본문은 확인했다. 참고할 수 있는 대안적 제안으로 B. D. Hall, M. Kuster (2022), “Representing quantities and units in digital systems”, Measurement: Sensors 23, 100387, DOI 10.1016/j.measen.2022.100387은 디지털 metrology layer에서 aspect/value/scale을 구별하는 설계를 제안한다. 상세 본문 접근은 403이었으므로 초록 이상의 결과나 수치를 주장하지 않는다. https://www.sciencedirect.com/science/article/pii/S2665917422000216 ; https://doi.org/10.1016/j.measen.2022.100387 .

본 조사에는 Deep Research를 사용하지 않았다. 공개 웹 검색과 GitHub connector의 기존 보고서 및 legacy 결과 파일 조회만 수행하였다. 실측 정확도 및 엔진 구현 검증을 완료했다는 주장을 하지 않는다.

## 10. 최종 권고 — 이 관점에서 우리 사례가 달라지는 점 → 지원 출처

| 우리 사례에서 바꿀 것 | 지원 출처 URL |
|---|---|
| ontology를 검증 대상 데이터로 취급; 제3의 독립 수치 oracle 및 known-bad mutant 추가 | https://doi.org/10.3233/SW-180310 ; https://github.com/qudt/qudt-public-repo/issues/428 |
| broader/organizedUnder로 자동 환산 금지; kind family와 방향성 있는 포트 계약 분리, registry 업그레이드 시 승인 관계 diff | https://github.com/qudt/qudt-public-repo/releases/tag/v3.4.0 ; https://github.com/qudt/qudt-public-repo/releases/tag/v3.5.0 ; https://mpusz.github.io/mp-units/latest/users_guide/framework_basics/systems_of_quantities/ |
| 온도차 및 절대 anchor를 분리하고, 양방향 offset 오류 상쇄·배열·display 이중 변환 시험 | https://github.com/hgrecco/pint/blob/master/CHANGES ; https://pint.readthedocs.io/en/0.24/user/nonmult.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| 진공·배관에서 reference의 실제 공급/오차 예산 확인; 같은 기준의 소거를 별도 양성 사례로 | https://blog.wika.com/en/knowhow/difference-between-gauge-pressure-and-absolute-pressure-measurement/ ; https://www.wika.com/en-nl/lp_differential_pressure.WIKA |
| Pa{gauge}, K, kg/kg처럼 의미를 숨기는 문자열을 별도 계약으로 대체 | https://ucum.org/ucum ; https://www.nist.gov/pml/special-publication-330/sp-330-section-5 |
| 실제 legacy FMI 결과는 환경/수치/metadata 실패로 분류; semantic 음성 coverage는 별도 측정 | https://github.com/modelica/fmi-cross-check/tree/master/results/2.0/cs/linux64/OMSimulator/v2.1.1 ; https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://fmi-standard.org/validation/ |
| torque→energy 직접 대입을 거부하되 명시적 회전 일 모델과 정상 동치 연결은 허용 | https://fmi-standard.org/docs/3.0.2/ ; https://qudt.org/vocab/quantitykind/Torque.html ; https://qudt.org/vocab/quantitykind/Energy |
| registry/기준/변환계획까지 저장·복원하고 의미 미확인 시 물리 정확도 승격 금지 | https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 ; https://modelica.github.io/fmi-guides/main/fmi-guide/ |
