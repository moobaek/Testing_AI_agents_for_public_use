---
id: X038-webgpt
question_id: X038
domain: common-engine
source: webgpt
title: 단위는 맞지만 물리량이 틀린 연결
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #15 — 단위 차원만 검사하면 절대온도나 압력 기준처럼 뜻이 다른 물리량을 연결하는 오류를 놓칠 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X038 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X038 연구 보고서 — 차원이 같은 물리량의 의미적 오접속 방지: QUDT·SI·FMI 기반 연결 계약과 시험 설계

- 조사일: 2026-11-28 (KST)
- 대상: 공정 독립 공통 물리 엔진의 CAD/구조화 입력 → 물리 모델 선택 → 모델 합성 → 설정값 탐색 → 계측 비교 → 상태 저장·재현 경계
- 조사 방식: 일반 웹 검색 및 공개 표준, 온톨로지 레코드, 공식 시험 저장소, 연구 논문 원문 확인. Deep Research 미사용.
- 판정 분류: **확립**(표준·정의·수학적 귀결), **보고**(출처가 있는 특정 관측/시험/이슈), **권고**(우리 엔진을 위한 설계 또는 시험), **not found**(이번 조사에서 필요한 근거를 확인하지 못함).
- 범위 가정: 우선 실수 스칼라 물리량, FMI 2/3 수치 포트, Modelica의 물리 커넥터 및 자체 compact 모델을 대상으로 한다. 일반적인 비선형 단위, 화학종·벡터의 모든 조합과 임의 CAD 형상에서의 물리적 타당성까지 자동 인증한다는 주장은 하지 않는다. 아래 fixture는 구현 가능한 시험 명세 및 독립 산술 정답지이며 실제 대상 엔진에서 실행한 결과가 아니다.

## 0. 결론

**차원 일치는 연결 허가의 필요조건일 뿐 충분조건이 아니다.** 물리량 종류(quantity kind), 값의 역할(절대 상태/차이/기준 상대값), 참조 상태(reference state), 물리적 포트 역할 및 단위 변환 계약까지 검사해야 한다. 국제 계량 용어집 VIM 3판 §1.2, §1.7은 비교 가능한 물리량의 종류와 기본량 지수로 표현하는 차원을 구별한다. FMI 3.0.2도 동일 BaseUnit을 갖는 에너지와 토크를 단위 검사만으로 분별할 수 없다고 명시한다. https://jcgm.bipm.org/vim/en/1.2.html ; https://jcgm.bipm.org/vim/en/1.7.html ; https://fmi-standard.org/docs/3.0.2/

권고하는 구조는 QUDT를 의미 식별자/차원/단위 데이터의 출발점으로 사용하고, NIST SI를 산술 변환 독립 정답지로 사용하며, FMI/Modelica의 메타데이터를 정규화하는 **공통 엔진의 엄격한 연결 검증기**를 별도로 두는 것이다. 모르는 의미는 추정하여 실행하지 않고 차단한다. 의미를 바꾸는 연산은 이름과 입력이 명시된 별도 물리 모델/어댑터로만 표현한다. 이 권고는 FMI가 quantity 문자열을 표준화하지 않았다는 한계와 QUDT의 구체적 분류를 근거로 한다. https://fmi-standard.org/docs/3.0.2/ ; https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html

| 연결 | 차원 | 권고 판정 | 근거 |
|---|---|---|---|
| 25 °C 절대 상태 → K 절대 상태 | 동일 | 298.15 K, 감사 기록 있는 단위 변환 | https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| 25 °C 차이 → K 차이 | 동일 | 25 K, 오프셋 미적용 | https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| 25 °C 차이 → K 절대 상태 | 동일 | 거부; 기준 온도가 있는 별도 연산 필요 | https://fmi-standard.org/docs/3.0.2/ |
| 0 kPa(g) → 절대 Pa | 동일 | 직접 연결 거부; 실제 기준 압력 입력이 있는 명시적 어댑터만 허가 | https://qudt.org/vocab/quantitykind/GaugePressure.html |
| 10 N·m 토크 → 10 J 에너지 | 동일 | 거부; 회전각 등의 물리적 연산 필요 | https://qudt.org/vocab/quantitykind/Torque.html ; https://qudt.org/vocab/quantitykind/Energy ; https://fmi-standard.org/docs/3.0.2/ |
| 압력 Pa → 온도 K | 다름 | 거부 | https://fmi-standard.org/docs/3.0.2/ |

위 판정은 단위 표준이 강제하는 모든 도구의 실제 동작이라는 뜻이 아니다. 우리 엔진에 제안하는 강화된 정책이다.

## 1. 조사 배경과 확인한 1차 출처

프로젝트가 제공한 내부 요약에 따르면 현재 검증 범위는 진공 펌프다운, 접촉 열망, 다공성 제품 건조, 고정 총유량에서의 일부 배관 손실, 입구 습도 시나리오 및 표면 반응/흡착이다. 자체 평가 65/100, 불확실성·실측 피드백 4/10, 독립 실험 정확도 채택 0건이라는 수치는 프로젝트 내부 잠정 자료다. 공개 논문으로 확인된 수치가 아니다. 내부 출처: 사용자 제공 X038 연구 의뢰 및 02-COMMON-ENGINE-BRIEF.md(2026-11-28, 2026-11-23 감사 요약); 공개 URL: not found.

본 연구에서 먼저 확인할 문제는 오접속으로 인해 물리 검증 자체가 무효화되는 것을 막는 것이다. 변환의 정확성과 물리 모델의 정확성은 별개 검증 대상으로 유지한다.

| 출처 | 버전/저자·발행처·절 | 확인 내용/제한 | 원문 URL |
|---|---|---|---|
| VIM | JCGM 200:2012, 3판, §1.2, §1.7 | 종류와 차원의 구별 | https://www.bipm.org/en/doi/10.59161/jcgm200-2012 ; https://jcgm.bipm.org/vim/en/1.2.html ; https://jcgm.bipm.org/vim/en/1.7.html |
| SI Brochure | BIPM, 9판(2019, 2026 업데이트) | SI의 최신 권위 기준을 확인할 입구 | https://www.bipm.org/en/publications/si-brochure ; https://doi.org/10.59161/AUEZ1291 |
| NIST SP 811 | Ambler Thompson, Barry N. Taylor, 2008판, Appendix B.3, B.7, B.9 | 단위별 환산과 반올림, 온도 및 온도 간격 별도 표 | https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| QUDT | Ralph Hodgson(스키마 creator), QUDT OWL Schema 3.1.11, 2026-02-19 수정 | 물리량·단위·차원 관계, 속성; 질의의 시드 URL 확인 | https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html |
| FMI | Modelica Association Project FMI, 3.0.2, 2024-11-27, §2.4 공통 XML 스키마 UnitDefinitions/TypeDefinitions | 단위 메타데이터, 오프셋, relativeQuantity 및 종류 이름 한계 | https://fmi-standard.org/docs/3.0.2/ |
| Modelica | Modelica Association, Language Specification 3.6, §9.2–9.3 | 연결 집합, flow, quantity 일치 | https://specification.modelica.org/maint/3.6/connectors-and-connections.html |
| SSP | Modelica Association Project SSP, 2.0 문서(2024-12-20), §4.5.2.1, §5.3.2 | 변환 순서, suppressUnitConversion | https://ssp-standard.org/docs/2.0/ |
| Cross-Check | FMI Steering Committee, Cross-Check Rules v4.1 §§7,9,10 | 공개 FMU와 결과, 제출 기준, 커버리지 한계 | https://github.com/modelica/fmi-cross-check ; https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md |
| Reference FMUs | Modelica Association, 공개 저장소 | 실행/디버그용 수제 FMU | https://github.com/modelica/Reference-FMUs |
| 상호운용 연구 | Christian Bertsch, Awad Mukbil, Andreas Junghanns, 2017, 12th International Modelica Conference, pp.533–540, DOI 10.3384/ecp17132533 | 실제 import 시험, 커버리지 및 음성 시험 한계 | https://doi.org/10.3384/ecp17132533 ; https://2017.international.conference.modelica.org/proceedings/html/submissions/ecp17132533_BertschMukbilJunghanns.pdf |

시드 세 곳 모두 열어서 확인했다. QUDT 개별 리소스 URL은 조회 시점에 따라 표시되는 vocabulary 버전이 서로 달랐다. 따라서 이 표의 3.1.11 스키마를 모든 후속 레코드의 버전으로 간주해서는 안 된다. 후속 개별 레코드의 관측은 §5에서 별도로 표시하고, 실제 배포는 단일 릴리스의 전체 RDF 그래프를 고정하도록 권고한다. FMI 3.0.2를 검토 기준으로 택한 것이지 모든 대상 FMU의 실제 버전 또는 2026-11-28 최신 버전을 확정한 것이 아니다.

## 2. 물리량 종류, 차원, 값의 역할과 사전 메타데이터

### 2.1 물리량의 차원은 분류의 일부다

[확립] VIM §1.2의 kind와 §1.7의 dimension은 구별된다. SI 차원은 기본량의 거듭제곱으로 나타낸다. https://jcgm.bipm.org/vim/en/1.2.html ; https://jcgm.bipm.org/vim/en/1.7.html

본 보고서의 엔진 내부 순서를 (M,L,T,I,Θ,N,J)로 고정하자.

$$
D(q)=(d_M,d_L,d_T,d_I,d_{\Theta},d_N,d_J)
$$

$$
\dim q=M^{d_M}L^{d_L}T^{d_T}I^{d_I}\Theta^{d_{\Theta}}N^{d_N}J^{d_J}.
$$

여기서 M 질량, L 길이, T 시간, I 전류, Θ 열역학 온도, N 물질량, J 광도이며 각 지수는 무차원이다. 마지막 기호 J는 광도 차원이고 에너지 단위 joule의 기호 J와 문맥상 구별한다. 차원 연산은 곱/몫/거듭제곱에 대해 다음과 같다.

$$
D(xy)=D(x)+D(y),\qquad
D(x/y)=D(x)-D(y),\qquad
D(x^r)=rD(x).
$$

이것은 차원의 계산이며 결과의 quantity kind를 자동으로 유일하게 결정하는 연산은 아니다. https://jcgm.bipm.org/vim/en/1.7.html ; https://qudt.org/pages/QUDToverviewPage.html

| 물리량 | SI 단위 | D=(M,L,T,I,Θ,N,J) | 필요한 추가 의미 |
|---|---|---|---|
| 절대 열역학 온도 | K | (0,0,0,0,1,0,0) | 상태점; absolute zero |
| 온도 차이 | K | (0,0,0,0,1,0,0) | 구간/벡터; 두 온도의 차 |
| 절대압 | Pa | (1,-1,-2,0,0,0,0) | 진공 영점 |
| 게이지압 | Pa | (1,-1,-2,0,0,0,0) | 주변 또는 센서 기준 압력 |
| 차압/압력 손실 | Pa | (1,-1,-2,0,0,0,0) | 두 위치와 방향 |
| 토크 | N·m | (1,2,-2,0,0,0,0) | 회전축/방향, 토크 종류 |
| 에너지 | J | (1,2,-2,0,0,0,0) | 에너지 종류, 필요시 기준 |
| 주파수 | Hz | (0,0,-1,0,0,0,0) | 주기 수 |
| 각속도 | rad/s | (0,0,-1,0,0,0,0) | 각 변화; FMI의 추가 rad 지수 보존 |

차원 표는 SI 기본량 정의 및 QUDT 레코드/FMI의 예에서 산출했다. https://jcgm.bipm.org/vim/en/1.7.html ; https://qudt.org/vocab/quantitykind/TemperatureDifference.html ; https://qudt.org/vocab/quantitykind/GaugePressure.html ; https://qudt.org/vocab/quantitykind/Pressure ; https://qudt.org/vocab/quantitykind/Torque.html ; https://qudt.org/vocab/quantitykind/Energy ; https://fmi-standard.org/docs/3.0.2/

FMI의 rad 지수는 별도 필드로 유지한다. QUDT dimensionvector 문자열은 FMI 필드 순서와 다르며 D0 등의 추가 표지를 포함한다. 원시 문자열을 비교하거나 8번째 지수를 조용히 버리지 않는다. 버전별 파서로 SI 7지수를 매핑하고 추가 각도/무차원 의미는 별도 검사한다. 정확한 유리수 지수 지원은 내부 정책으로 가능하나 FMI XML이 지원하는 지수 범위로 직렬화할 수 없는 모델은 별도 보존하거나 거부한다. https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://fmi-standard.org/docs/3.0.2/

### 2.2 온도: 절대값과 차이량은 다른 타입

[확립] NIST Appendix B.9는 Temperature와 Temperature Interval을 별개 항목으로 둔다. QUDT에는 TemperatureDifference가 있고 같은 K, °C, °F가 차이량 단위로도 쓰인다. 그러므로 문자열 K 또는 °C만으로 absolute/delta를 결정할 수 없다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://qudt.org/vocab/quantitykind/TemperatureDifference.html

[권고] 내부에는 최소한 TemperaturePoint와 TemperatureInterval 두 개의 타입을 둔다. 입력의 섭씨 상태점은 해당 온도 스케일상의 위치이고, delta는 두 상태점 사이의 차이다. 절대 온도라는 용어는 섭씨 값까지 포함하는 상태점 역할을 말한다. 열역학 절대온도 수치의 정준 단위는 K이다.

허용 연산:
- Point − Point → Interval (같은 물리적 종류, 적절한 좌표 변환 후).
- Point + Interval → Point; Point − Interval → Point.
- Interval + Interval → Interval.
- Point + Point 또는 Point의 임의 원점 의존 연산은 일반 연산자로 허가하지 않는다. 평균은 정규화한 절대 상태점의 가중합으로서 가중치 합 1 등의 별도 의미가 있는 연산으로 구현 가능하다.

근거는 affine 온도 변환으로부터의 수학적 귀결이다. 예를 들어 20 °C와 30 °C의 평균은 25 °C이지만 단순 합을 또 다른 온도점이라고 취급하면 원점 변경에 불변하지 않다. 모델의 절대온도 비율이나 물리적 상태식은 K에 정규화하고 해당 식의 도메인을 검사한다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://fmi-standard.org/docs/3.0.2/

### 2.3 압력: 단위 배율과 기준 영점은 분리

[확립] QUDT GaugePressure의 정의는 절대압과 주변 대기압의 차이다. delta 표시가 적합하다고 설명한다. Pressure 레코드는 압력과 응력을 별개의 개념으로 설명한다. https://qudt.org/vocab/quantitykind/GaugePressure.html ; https://qudt.org/vocab/quantitykind/Pressure

[권고] 압력 포트는 AbsolutePressure, GaugePressure, DifferentialPressure/PressureDrop으로 명시한다. AbsolutePressure는 프로젝트 내부 식별자이며 QUDT의 동일 이름 IRI가 반드시 존재한다는 뜻이 아니다. 해당 IRI 레코드는 이번 조회에서 접근되지 않았으므로 not found. 내부 AbsolutePressure를 QUDT Pressure와 진공 reference의 조합으로 표현하는 것을 권고한다.

| 역할 | 정의 | 기준 메타데이터 |
|---|---|---|
| absolute | 진공 영점의 압력 | vacuum_zero |
| gauge | 절대압 − 명시된 기준 압력 | ambient 또는 지정 reference port ID, 위치·시각·출처 |
| differential | p_A − p_B | high/low 또는 from/to port ID, 순서, 동일 시각 |
| pressure drop | 모델이 정의한 방향의 차압 | 입구/출구, 유량 방향 및 모델 정의 |

Pa, bar, psi의 변환은 배율을 바꾸는 것이고 게이지→절대는 기준을 더하는 별도의 연산이다. NIST 표에서 1 atm = 101325 Pa는 정의된 표준 대기의 단위 환산이다. 임의의 현장 대기압이 항상 101325 Pa라는 뜻이 아니다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://qudt.org/vocab/quantitykind/GaugePressure.html

단위 이름 bar(g), barg, psig 등의 표기에서 reference 역할 후보를 해석할 수는 있지만 실제 reference 값과 위치를 추론해서는 안 된다. sealed gauge 등 다른 datum의 센서는 제조사 설명/계측 계약을 확인할 때만 연결 허용한다. 관련 센서별 보편 기준값 범위: not found.

### 2.4 연결 전에 반드시 알고 있어야 할 정보

다음은 프로젝트 전용 PortContract 설계 권고다. FMI는 declaredType, quantity, unit, displayUnit, relativeQuantity, causality, variability 등 일부를 제공하지만 공정별 기준 상태와 의미를 모두 보장하지 않는다. https://fmi-standard.org/docs/3.0.2/ ; https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://specification.modelica.org/maint/3.6/connectors-and-connections.html

| 필드 | 의미 / 결측 시 정책 |
|---|---|
| portId, componentId, variableRef | 원본 모델·변수 및 고유 식별자. 필수 |
| sourceArtifactHash, sourceSchemaVersion | FMU/CAD/모델의 버전과 해시. 재현 가능해야 함 |
| quantityKindId | 정규화한 URI 또는 버전 있는 내부 ID. Unknown은 자동 연결 차단 |
| sourceQuantityText | 원본 문자열 보존; 공통 ID 매핑은 등록·검토된 규칙만 |
| dimensionVector, dimensionBasisId, angleExponent | 차원 기반/순서, FMI rad 보조지수. 상충 또는 불명확하면 차단 |
| unitId, sourceUnit, toCanonical | 수치의 실제 단위, 스케일 및 오프셋 방향. 누락/불일치 차단 |
| valueRole | point / interval / reference_relative / ratio / ordinary. 필요한 포트에 필수 |
| reference | 기준 유형, ID, 차원, 수치 공급원, 좌표·위치, 시각 정책, 상태 해시 |
| causality, portRole | 신호 source/sink 또는 물리 potential/flow/stream, 경계조건 역할 |
| shape, frame, orientation | 스칼라/벡터/텐서, 좌표축, 방향, 부호 |
| medium, species, compositionBasis | 필요한 유체·물질·화학종과 dry/wet, 질량/몰 기준 |
| domain, min, max, validTime, uncertainty | 사용 가능 영역, 수치·계측 유효 범위와 불확실성 |
| provenance, approval | 원문 URL, 릴리스, 출처 등급, 검토자/매핑 승인 및 규칙 버전 |

온도, 압력, 습도, 농도처럼 같은 차원/단위를 공유하는 포트에서도 필드에 명시적 의미가 있어야 한다. 예를 들어 물질량 분율과 질량 분율은 단순 무차원이라고 연결하지 않는다. 내부 compact 모델도 FMU와 동일 계약을 적용한다.

CAD face의 위치/형상은 연결 후보를 제시하는 입력으로 제한한다. inlet/outlet, 표면 열유속, 반응 플럭스 등의 실제 물리량은 모델/공정 명세에서 서명된 메타데이터로 확정해야 한다. 자동 형상 인식 성공과 의미 검증 성공은 서로 다른 결과로 기록한다.

## 3. 수학적 모델과 변환 계수, 적용 조건

### 3.1 공통 affine 변환

[확립 및 유도] 같은 종류/역할/기준의 단위 u, v에 대해 수치 x_u, x_v를 정의한다. 정준 단위 c에 대한 변환을 다음과 같이 한 방향으로 고정한다.

$$
x_c=a_u x_u+b_u,\qquad x_c=a_v x_v+b_v.
$$

따라서

$$
x_v=\frac{a_u}{a_v}x_u+\frac{b_u-b_v}{a_v},\qquad a_u,a_v\ne0.
$$

a_u의 단위는 canonical unit/source unit, b_u는 canonical unit이다. 양의 배율을 갖는 이 보고서의 기본 SI 변환 whitelist에서는 a_u>0을 요구한다. 일반적으로 affine 역변환 자체에는 비영 배율이 필요하다.

구간 값에서는 같은 스케일에 대해 두 점을 빼면

$$
\Delta x_c=a_u\Delta x_u,\qquad \Delta x_v=\frac{a_u}{a_v}\Delta x_u.
$$

근거: NIST B.9 온도와 온도 간격 공식, FMI 3.0.2의 BaseUnit 변환. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://fmi-standard.org/docs/3.0.2/

### 3.2 계수표 — 정의된 환산 상수와 측정 계수를 혼동하지 말 것

아래는 NIST 2008판 Appendix B.9의 변환식으로부터 정규화한 계수이다. 온도는 K, 압력은 Pa를 정준 단위로 택했다. exact는 정의상 정확하다는 의미이며 부동소수점 연산이 무오차라는 의미가 아니다. NIST 표에 반올림되어 제시된 값은 별도로 표시한다.

| 입력 수치/역할 | a (정준단위/입력단위) | b (정준단위) | 정확성·적용 조건 |
|---|---:|---:|---|
| K, point | 1 | 0 K | 정확 |
| °C, point | 1 K/°C | 273.15 K | 정확, 온도점 |
| °F, point | 5/9 K/°F | 459.67×5/9 K (=255.372222…) | 정확한 유리수 식, 온도점 |
| °R, point | 5/9 K/°R | 0 K | 정확 |
| K 또는 °C, interval | 1 | 0 K | 정확, 차이량 |
| °F 또는 °R, interval | 5/9 | 0 K | B.9 간격 표의 0.5555556 대신 위 온도점 식에서 도출한 정확한 비 |
| Pa | 1 | 0 Pa | 같은 압력 의미/기준 |
| kPa | 1000 Pa/kPa | 0 Pa | 정확, SI prefix |
| bar | 100000 Pa/bar | 0 Pa | 정확 |
| atm (standard) | 101325 Pa/atm | 0 Pa | 정확, 표준 대기 단위 |
| psi | 6894.757 Pa/psi | 0 Pa | NIST 표에 표시된 정밀도; 실제 reference 값 아님 |
| inHg (32 °F) | 3386.38 Pa/inHg | 0 Pa | NIST 해당 조건의 표기값 |
| inHg (60 °F) | 3376.85 Pa/inHg | 0 Pa | 다른 정의 조건의 표기값 |
| inHg conventional | 3386.389 Pa/inHg | 0 Pa | conventional 정의, 위 두 값과 구별 |

모든 행의 원문: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; 반올림·역변환: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors

온도 변환을 구체적으로 쓰면

$$
T_K=t_C+273.15=(t_F+459.67)\frac59,\qquad t_F=\frac95t_C+32.
$$

$$
\Delta T_K=\Delta t_C=\frac59\Delta t_F,\qquad
\Delta t_F=\frac95\Delta t_C.
$$

기호 T_K, t_C, t_F는 각 단위에서의 수치이고 Δ는 차이값이다. 식은 해당 스케일의 변환이며 어떤 장치가 해당 온도 전 범위에서 작동한다는 보장은 아니다. 일반 공정 열역학 온도점 T_K>=0을 기본 도메인으로 검사하고, 진공·열처리·건조 각 모델의 유효 범위는 독립적으로 관리한다. 음의 온도차는 유효할 수 있다. 예외적인 물리 체계에 대한 자동 지원은 범위 밖이다.

변환 상수는 실험적 파라미터의 확률 범위가 아니다. 공통 엔진 모든 설비에 공통인 허용 온도/압력 범위, 센서 오프셋 보정계수의 분포, 측정 불확실성의 보편 값: not found. 특정 센서·모델의 데이터시트/교정값을 별도로 받아야 한다.

### 3.3 QUDT와 FMI는 오프셋의 기록 위치가 다르다

[확립: 실제 레코드 및 FMI 명세 대조] QUDT DEG_F 레코드의 conversionMultiplier는 0.5555555555555555555555555555555556, conversionOffset은 459.67이다. DEG_C는 1 및 273.15다. https://qudt.org/vocab/unit/DEG_F ; https://qudt.org/vocab/unit/DEG_C

QUDT의 위 레코드와 NIST의 온도식이 일치하는 해석은 다음의 pre-offset 형식이다. QUDT 공개 이슈 #1365에도 동일 형식이 제시되어 있으나 이슈 제안 자체는 표준이 아니다. https://github.com/qudt/qudt-public-repo/issues/1365 ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9

$$
x_c=m_u(x_u+o_u),\quad a_u=m_u,\quad b_u=m_u o_u.
$$

$$
x_v=\frac{m_u}{m_v}(x_u+o_u)-o_v.
$$

m_u는 정준단위/입력단위, o_u는 입력단위에서의 오프셋이다. delta는 오프셋 항을 제거한다. 이는 위의 온도 레코드에서 검증된 매핑이며 모든 QUDT의 비선형/특수 리소스를 affine로 해석해도 된다는 뜻이 아니다.

FMI 3.0.2 UnitDefinitions에서 BaseUnit은 다음 post-offset 형식이다.

$$
x_{base}=f\,x_{unit}+\begin{cases}
0 & \text{relativeQuantity=true}\\
b & \text{relativeQuantity=false}
\end{cases}
$$

즉 f는 FMI factor, b는 FMI offset이다. https://fmi-standard.org/docs/3.0.2/

| 0 °F 온도점 예 | 정상 정준값 K | 결함 |
|---|---:|---|
| QUDT pre-offset: (0+459.67)×5/9 | 255.372222… | 없음 |
| FMI post-offset: (5/9)×0+255.372222… | 255.372222… | 없음 |
| QUDT offset을 그대로 FMI offset으로 복사 | 459.67 | 잘못된 오프셋 규약 |
| delta 0 °F에 QUDT 절대 오프셋 적용 | 255.372222… | 구간의 0을 보존하지 않음 |

위 수치 예는 공개 계수로부터의 독립 산술 계산이다. https://qudt.org/vocab/unit/DEG_F ; https://fmi-standard.org/docs/3.0.2/ ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9

추가 주의: FMI 3에서 DisplayUnit의 일반적인 방향은 unit → display 값이고 BaseUnit의 방향은 unit → base 값이다. 같은 offset 이름이어도 방향과 단위가 다르다. inverse DisplayUnit도 별도 규칙이 있으므로 affine whitelist에 넣지 않는다. FMI get/set은 변수의 unit 값으로 취급하고 displayUnit은 사용자 표현으로 분리한다. https://fmi-standard.org/docs/3.0.2/

예를 들어 변수 unit이 K, displayUnit이 °C이면 사용자가 입력한 25 °C는 한 번만 298.15 K로 변환해서 전달한다. FMU에서 나온 298.15를 298.15 °C로 해석하거나 오프셋을 다시 더하면 결함이다.

### 3.4 압력 기준 변환과 시변 기준

[확립 및 유도] 압력 수치를 같은 단위인 Pa에 맞춘 뒤 기준을 적용한다.

$$
p_g(t,\mathbf{x})=p_{abs}(t,\mathbf{x})-p_{ref}(t,\mathbf{x}_{ref}),
$$

$$
p_{abs}=p_g+p_{ref}.
$$

서로 다른 기준 a,b를 가진 gauge 좌표 사이에서는

$$
p_{g,b}=p_{g,a}+p_{ref,a}-p_{ref,b}.
$$

차압은 다음이다.

$$
\Delta p_{AB}=p_A-p_B,\qquad\Delta p_{BA}=-\Delta p_{AB}.
$$

p_g, p_abs, p_ref, Δp 모두 Pa이고 t는 s, 위치 벡터 x는 m이다. 기준의 시간과 위치는 실제 센서/공정 계약에 따른다. 이 식의 근거는 QUDT GaugePressure 정의와 단위 환산이다. https://qudt.org/vocab/quantitykind/GaugePressure.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9

[권고] 정준 변환 API에서 게이지압의 숫자를 Pa로 바꿀 수는 있어도 그 값을 암묵적으로 절대압 타입으로 만들지 않는다. 별도 노드 gaugeToAbsolute(gauge, referenceAbsolute) 또는 reReferenceGauge(gaugeA, referenceA, referenceB)만 참조 상태를 바꾼다. 예를 들어 -90 kPa(g)와 명시적 p_ref=101325 Pa를 넣으면 11325 Pa(abs)다. 그러나 p_ref=95000 Pa이면 결과는 5000 Pa(abs)다. 음의 게이지압은 정상일 수 있으나 이 단순 진공 모델에서 음의 절대압은 거부한다. 실제 진공 펌프/게이지의 허용 범위는 장비별 입력이 필요하다.

시변 공급에서 기준 신호가 누락, stale, 미래 시점, 다른 datum이거나 restore 때 재현되지 않으면 계산을 거부한다. 유효 시차 및 보간 방식은 실제 sampling/공정 계약으로 사전 정의하며 공통 허용 시차 수치는 not found.

### 3.5 불확실성 전파 및 적용 범위

[수학적 유도/권고] 변환 계수가 정확하고 x의 표준불확실성을 u(x)로 둔다면

$$
u(y)=|a|u(x),\qquad y=ax+b.
$$

기준 압력이 독립 측정값이 아닐 수 있으므로 공분산 항을 유지한다.

$$
u^2(p_{abs})=u^2(p_g)+u^2(p_{ref})+2\operatorname{cov}(p_g,p_{ref}).
$$

각 u의 단위는 Pa, 공분산은 Pa². 기준과 게이지 측정이 독립이라는 근거가 있을 때만 공분산을 0으로 둔다. 교정 계수 a,b 자체도 불확실하면 Jacobian J와 공분산 행렬 Σ로 1차 근사 u²(y)=JΣJᵀ를 사용한다. 비선형/상관/큰 오차에서 1차 근사가 충분하다는 보장은 없다. 이 식들은 affine 관계의 분산 정의에서 얻은 유도이며 센서 보증값이 아니다. 단위 변환식 근거: https://fmi-standard.org/docs/3.0.2/ ; https://qudt.org/vocab/quantitykind/GaugePressure.html

[권고] 변환표 전이 조건:

1. 같은 종류 및 같은 물리 역할인가?
2. 동일한 reference, medium, 조성 기준, 단위 정의의 조건인가?
3. 계수와 offset의 수치 방향·정밀도·차원이 일치하는가?
4. 상대량에는 오프셋이 제거되고 상태점에는 적용되는가?
5. affine 변환이 적용 가능한가? 역수/로그/상태의존 변환은 별도 모델인가?
6. 센서/공정 영역과 모델 파라미터 유효범위가 만족되는가?

NIST B.9의 물기둥·수은주 조건별 값처럼 표기 이름이 비슷해도 정의 조건이 다르면 전이하지 않는다. NIST B.7의 반올림 규칙과 각 계수의 exact 여부를 저장하고, 단위 표시 반올림은 계산 마지막에 실시한다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors

## 4. 연결 판정식과 구현 구조

### 4.1 타입이 있는 호환성 술어

[권고] PortContract를 다음처럼 축약한다.

$$
P=(k,d,u,r,\rho,\gamma,s,\Omega,\pi)
$$

k: quantity kind ID, d: 차원, u: 단위 ID 및 변환, r: valueRole, ρ: 기준 계약, γ: 포트 역할 및 방향, s: shape/frame/medium/species, Ω: 유효 영역, π: 출처/버전.

자동으로 허용하는 직접 연결 술어:

$$
C(P,Q)=K(P,Q)\land D(P,Q)\land R(P,Q)\land F(P,Q)
\land S(P,Q)\land U(P,Q)\land V(P,Q).
$$

| 술어 | 판정 |
|---|---|
| K | 승인된 정규화 종류가 정확히 같거나 검토된 동치 mapping |
| D | 동일 차원 기반으로 정규화된 지수 일치; 추가 rad/ratio 의미 확인 |
| R | 동일 값 역할과 기준, 참조 식별자 및 의미 일치 |
| F | 포트 방향·causality·potential/flow/stream 대응이 유효 |
| S | shape, frame, orientation, medium/species, normalization basis 호환 |
| U | 양 끝 단위 정의가 검증되었으며 동일 정준 단위로 변환 가능 |
| V | 사전 도메인/범위/시각 정책과 출처 및 변환 규칙이 유효 |

K는 동일 차원에서 유도하지 않는다. QUDT exactMatch도 모든 관계를 무조건 equivalence closure하는 대신 버전과 목적을 검토해 매핑을 승인한다. broader 또는 specializationOf는 종류가 동일하다는 뜻으로 사용하지 않는다. 특정 소비자 포트가 상위 개념을 의도적으로 허용한다면 acceptedKinds를 명시적으로 열거하고 그 모델의 계약을 시험한다.

F는 신호와 물리적 양방향 연결을 구별한다. Modelica 3.6 §9.2는 potential 동일 및 flow 보존식의 생성과 연결 집합의 non-empty quantity 속성 일치를 규정한다. 따라서 FMU 신호 edge의 output→input 규칙을 그대로 물리 양방향 connector에 적용하지 않는다. https://specification.modelica.org/maint/3.6/connectors-and-connections.html ; https://fmi-standard.org/docs/3.0.2/

정적 계약에서 결정할 수 없는 시변 값은 검증 가능한 runtime guard가 있을 경우에만 조건부 승인한다. 단, reference 공급원/단위/역할/오차 정책 자체가 없는 경우는 조건부가 아니라 차단이다. 성공 상태와 실패 상태를 다음처럼 분리한다.

| 결과 | 의미 |
|---|---|
| ALLOW_IDENTITY | 의미와 표현 동일; identity 적용 |
| ALLOW_UNIT_CONVERSION | 의미와 기준 동일, 승인된 수치 변환만 수행 |
| ALLOW_EXPLICIT_ADAPTER | 명시된 별도 노드의 입출력 계약 전체가 통과 |
| BLOCK_MISSING_METADATA | 자료 보강 전에는 실행 불가 |
| REJECT_INCOMPATIBLE | 종류·역할·기준·차원·방향 등 불일치 |
| REJECT_RUNTIME_DOMAIN | 승인한 edge이지만 현재 값/시각/범위가 위반 |

이 상태 분류와 술어는 프로젝트 설계안이며 FMI/QUDT 규정 자체는 아니다. 근거: https://jcgm.bipm.org/vim/en/1.2.html ; https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://fmi-standard.org/docs/3.0.2/

### 4.2 검사 순서와 예외 정책

~~~text
compileGraph(graph, registrySnapshot):
    for every port:
        resolve raw metadata + declaredType + approved component manifest
        require explicit semantics; distinguish missing from false/zero
        check registry ID, dimensions, numeric unit conversion, provenance
        verify conflicts; no last-writer-wins across inconsistent sources

    for every proposed edge:
        require both contracts complete
        require matching dimension basis and exponents
        require approved kind compatibility
        require same value role and reference contract
        require compatible connector role, frame, medium, shape and direction
        require approved finite nonzero conversion; check allowed transform type
        construct auditable conversion with fixed version and runtime guard

    for every explicit adapter:
        validate all adapter input contracts and output contracts
        require reference inputs for reference transformations
        require signed model definition and valid domain policy

    if any error:
        reject whole graph transaction; no FMU instantiate/set/step
    return immutable compiled connection plan

executeStep(plan, time, state):
    evaluate required source values and reference signals
    preflight finite values, time alignment, reference validity
    apply conversion exactly once, check result domain
    if any error: no partial update; abort step or restore consistent checkpoint
    write approved values and advance
    emit result provenance and guard verdicts
~~~

중요: 실제 솔버가 한 번 실행된 뒤에야 출력을 얻을 수 있는 결합은 전체 상태의 원자적 preflight가 어려울 수 있다. 해당 경우 어떤 FMU 상태를 rollback할 수 있는지 capability를 검사하고, rollback 불가 구성은 검증 모드에서 실행 경계/실패 정책을 따로 정의한다. 음성 연결 fixture는 그래프 컴파일 단계 거부로 정의하여 이 문제와 분리한다. FMI complete state API는 지원 여부와 제약을 확인해야 한다. https://fmi-standard.org/docs/3.0.2/

진단 예:

~~~text
E_KIND_MISMATCH: Motor.shaftTorque -> Heater.energyInput
  source: Torque, N.m, (1,2,-2,0,0,0,0)
  target: Energy, J, (1,2,-2,0,0,0,0)
  dimension_match=true
  reason=quantity kind mismatch
  suggestion=explicit rotational-work model, not a unit converter

E_REFERENCE_REQUIRED: Chamber.gaugePressure -> Pump.absolutePressure
  source: GaugePressure, kPa, ambient@chamber
  target: AbsolutePressure, Pa, vacuum_zero
  suggestion=GaugeToAbsolute with approved referenceAbsolute port
~~~

원칙: warning만 남기고 실행하는 fallback, missing quantity를 단위로 추론하여 자동 승인, 알 수 없는 단위의 factor=1 처리, 임의 기준 대기압, 자동 오프셋 제거 등은 금지한다.

### 4.3 물리적 변환 어댑터는 단위 변환기가 아니다

예를 들어 토크와 에너지는 같은 차원을 공유하더라도 다음과 같이 별개의 물리적 연산이 필요하다.

$$
\tau=\mathbf r\times\mathbf F,\qquad
W=\int_{\theta_1}^{\theta_2}\tau_{\parallel}(\theta)\,d\theta.
$$

τ는 N·m, r은 m, F는 N, θ는 rad, W는 J. 일정 축·일정 토크의 특수한 경우 W=τΔθ이고 예를 들어 10 N·m에 2 rad를 적용하면 20 J다. 일반 토크 벡터를 적분할 때는 축/회전 경로 및 부호가 명시되어야 한다. 이 예는 단위 환산이 아니라 회전 일의 모델이며 QUDT Torque 정의와 Energy 정의에서 구별하는 물리량에 부합한다. https://qudt.org/vocab/quantitykind/Torque.html ; https://qudt.org/vocab/quantitykind/Energy ; https://fmi-standard.org/docs/3.0.2/

동일한 원칙은 pressure→mass flow, 열유속→총 열량, 상대습도→수분량에도 적용한다. 명시적 모델은 추가 입력(형상/면적/시간/유체 상태/조성 등)을 요구할 수 있으므로 단위 변환기와 섞지 않는다. 추가 모델의 실제 계수와 타당 범위는 이번 X038의 범위 밖이며 not found.

## 5. 공개 QUDT와 FMI를 어떻게 가져올 것인가

### 5.1 QUDT: 버전을 고정한 의미 레지스트리

[확립] 시드의 QUDT OWL Schema 문서 헤더는 versionIRI http://qudt.org/3.1.11/schema/qudt 및 2026-02-19 수정 메타데이터를 제공한다. 스키마와 단위 어휘는 분리되어 있다. https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://qudt.org/doc/2026/02/DOC_VOCAB-QUANTITY-KINDS-ALL.html

공개 문서로 확인할 수 있는 주요 구성:

| QUDT 개념/속성 | 엔진에서의 활용 |
|---|---|
| qudt:QuantityKind | 의미 식별자 |
| qudt:hasQuantityKind | 단위/물리량과 종류의 관계; 연결 승인에 단독 사용 금지 |
| qudt:applicableUnit | 종류에 해당하는 단위 후보 |
| qudt:hasDimensionVector | 차원 정보 |
| qudt:conversionMultiplier, qudt:conversionOffset | 변환 계수; 실제 규약과 데이터 검증 필요 |
| qudt:isDeltaQuantity | 값이 변화/차이를 나타내는 역할의 단서 |
| qudt:exactMatch | 검토된 매핑 후보 |
| qudt:hasReferenceQuantityKind | 참조 종류에 관한 단서; 실측 reference 값·시각 자체를 의미하지 않음 |

스키마 근거: https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; delta 설명: https://www.qudt.org/doc/2025/08/DOC_SCHEMA-SHACL-QUDT.html

실제 공개 레코드 관측:

| 레코드 (URI local name) | 원문에서 확인한 핵심 | 주의 |
|---|---|---|
| Torque | Energy와 같은 dimensionvector A0E0L2I0M1H0T-2D0; MomentOfForce exactMatch | 3.1.9 표시. https://qudt.org/vocab/quantitykind/Torque.html |
| Energy | 동일 dimensionvector, 에너지 종류 및 J 등의 단위 | 3.4.0 표시. https://qudt.org/vocab/quantitykind/Energy |
| TemperatureDifference | A0E0L0I0M0H1T0D0, °C/°F/K 등 허용 | 3.0.0 표시. https://qudt.org/vocab/quantitykind/TemperatureDifference.html |
| GaugePressure | Pressure의 하위 종류; 주변 대기 기준, delta 단서 | 공개 페이지의 단위 목록은 종류의 완전한 판정기가 아님. https://qudt.org/vocab/quantitykind/GaugePressure.html |
| Pressure | force/area, pressure와 stress의 차이 | https://qudt.org/vocab/quantitykind/Pressure |
| DEG_C | multiplier=1, offset=273.15 | 개별 공개 레코드 관측; 현재 SI 정의는 BIPM을 우선함. https://qudt.org/vocab/unit/DEG_C |
| DEG_F | multiplier≈5/9, offset=459.67, scalingOf K | 3.2.1 표시. https://qudt.org/vocab/unit/DEG_F |
| AbsolutePressure | 같은 이름의 개별 QUDT 레코드 직접 접근 | not found; 내부 Pressure+vacuum reference로 표현 권고 |
| ThermodynamicTemperature | 버전된 vocabulary 목록에 이름 확인; 개별 페이지 직접 조회 실패 | 개별 그래프 상세 not found. https://www.qudt.org/doc/DOC_VOCAB-QUANTITY-KINDS.html |

따라서 웹 화면의 서로 다른 릴리스 정보를 한 라이브러리 스냅샷으로 합치지 않는다. production registry 구축 시 정한 release tag에서 schema, unit, quantitykind, dimensionvector 그래프를 함께 가져오고 파일별 SHA-256을 저장한다. 서로 다른 버전의 public record를 읽어 비교한 것은 문헌 조사이지 고정 릴리스 데이터의 무결성 시험 완료가 아니다. QUDT 공개 저장소: https://github.com/qudt/qudt-public-repo

QUDT가 어떤 단위의 가능한 종류를 여러 개 열거할 수 있다는 점도 중요하다. 단위 목록에서 하나를 고르는 것은 물리적 의미의 확인이 아니다. 실제 GaugePressure 페이지에도 다양한 압력 단위가 표시된다. 단위→종류 역추론은 후보 생성까지만 사용한다. https://qudt.org/vocab/quantitykind/GaugePressure.html ; https://qudt.org/vocab/quantitykind/TemperatureDifference.html

권고: SHACL 등 구조 검증과 애플리케이션의 폐쇄적 호환성 판정을 분리한다. 예를 들어 QuantityKind 값이 존재한다는 구조 검사와, 두 포트가 동일한 참조를 가진다는 edge 검사를 모두 실시한다. RDF/OWL의 관계가 단순히 존재한다고 해서 연결의 안전성을 보증하지 않는다. QUDT SHACL 자료: https://www.qudt.org/doc/2025/08/DOC_SCHEMA-SHACL-QUDT.html

### 5.2 FMI: 실제 수치 표현과 엔진 의미를 각각 보존

[확립] FMI 3.0.2의 공통 XML 스키마에서 unit은 값의 수치 표현, BaseUnit은 지수/배율/오프셋, quantity는 물리량 이름, relativeQuantity는 offset 처리와 관련된다. quantity 문자열이 표준화되어 있지 않고, 두 FMU의 양쪽 BaseUnit이 있을 때 지수를 비교하며, factor/offset 차이는 변환하거나 오류로 처리할 수 있다. 한쪽 BaseUnit이 없을 때 값 전달을 허용하는 FMI 규칙도 있다. 우리 엔진은 이 허용 경로를 자동 합성에서 더 엄격하게 제한한다. https://fmi-standard.org/docs/3.0.2/

[권고] FMI import 과정:
1. modelDescription.xml을 읽고 version별 스키마를 검증한다.
2. 변수의 declaredType 및 변수 자체에 정의된 속성을 해당 FMI 버전의 상속/재정의 규칙으로 해석한다. 원시 값과 유효 값을 분리한다.
3. unit/displayUnit/relativeQuantity/quantity를 읽고 BaseUnit 수치를 엔진의 post-offset 형식으로 정규화한다.
4. 공급자 모델의 승인된 manifest에서 부족한 의미(기준 압력, 온도 역할 등)를 채운다. 결측 정보와 명시적 false를 구별하고 FMI 기본값이 의미 확인을 대신하지 않게 한다.
5. FMI quantity 문자열 Torque, MomentOfForce, Energy 등의 매핑은 공급자/표준 라이브러리 버전별로 관리한다. 승인되지 않은 사용자 문자열은 추측으로 연결하지 않는다.
6. FMI 메타데이터와 manifest/QUDT가 충돌하면 실패로 처리하고 원본을 변경하지 않는다.
7. 검증된 edge plan만 fmi get/set에 전달한다. 실제 FMI 2/3 지원은 별도 importer별 테스트를 수행한다.

FMI 2 세부 릴리스 문서를 이번 검색에서 안정적으로 열지 못했다. FMI 2.0.4 원문 링크 직접 열기: not found. 따라서 위의 상세 XML/공식은 확인한 FMI 3.0.2를 기준으로 하고, FMI 2 실제 적용 시 해당 버전 공식 스키마와 fixture를 추가 확인한다. 참고: https://fmi-standard.org/docs/3.0.2/ ; https://fmi-standard.org/

Modelica 3.6 §9.3은 non-empty quantity 속성이 있는 연결 집합 변수들의 quantity 일치를 규정한다. 하지만 해당 규칙이 개별 FMU의 모든 포트 의미를 대체하지는 않는다. Modelica Standard Library 단위 사용자 안내 역시 N·m만으로 물리량을 정할 수 없음을 설명한다. https://specification.modelica.org/maint/3.6/connectors-and-connections.html ; https://git.openmodelica.org/Documentation/Modelica%40master.Units.UsersGuide.HowToUseUnits.html

### 5.3 SSP와 이중 변환 방지

[확립] SSP 2.0 §4.5.2.1 및 §5.3.2는 자동 단위 변환과 LinearTransformation의 적용 순서 및 suppressUnitConversion 옵션을 설명한다. 자동 변환을 억제하지 않으면 먼저 단위 변환이 적용되고 이후 선형 변환이 적용될 수 있다. https://ssp-standard.org/docs/2.0/

[권고] 변환 책임자를 한 곳으로 고정한다. 예를 들어 엔진이 변환을 담당하면 SSP 경로에서 그 edge의 중복 변환을 막고, SSP가 변환을 담당하면 엔진은 계약 검증 및 수치 oracle 비교만 한다. suppressUnitConversion은 의미 검사 자체를 생략하라는 플래그가 아니다. 사용자 수동 선형변환도 종류나 기준을 변경하는 우회로로 허용하지 않는다.

## 6. 공개 실패 사례와 conformance 범위

### 6.1 실제 사고: 동일 차원이라도 변환 누락은 중대한 오류

[보고] NASA Mars Climate Orbiter Mishap Investigation Board, Phase I Report(1999-11-10); NASA Lessons Learned 641(1999-11-30). 지상 소프트웨어의 impulse 단위와 인터페이스 계약의 SI 단위가 달랐다. 이 사례는 같은 물리량/차원에서 단위 계수가 누락된 사례이지 토크-에너지처럼 종류가 다른 사례는 아니다. NASA는 잘못된 단위 사용을 핵심 원인으로 기록했다. https://llis.nasa.gov/lesson/641 ; https://science.nasa.gov/mission/mars-climate-orbiter/

교훈: 숫자·차원 검사에 추가하여 인터페이스 계약과 변환을 end-to-end로 시험한다. 이것을 우리 엔진에서의 예상 사고 빈도나 손실 규모로 외삽하지 않는다.

### 6.2 QUDT 데이터의 실제 공개 이슈

[보고/논의] Vladimir Alexiev, 2026-02-11, QUDT public repository issue #1365, reciprocal conversions. 작성자는 API gravity 레코드에 0 multiplier 문제와 affine만으로 표현하기 어려운 역수 기반 변환을 보고하고 보완 방안을 제안했다. 이슈는 공개 요청이지 본 보고서에서 검증한 최종 수정 릴리스가 아니다. https://github.com/qudt/qudt-public-repo/issues/1365

[권고] 단위 ontology도 신뢰하되 검증해야 한다. 유효하지 않은 multiplier=0, 비유한 계수, 역함수 부재, 기준 미정의를 importer가 거부하도록 한다. QUDT와 FMI의 pre/post offset 차이도 실제 °F oracle을 이용해 회귀 검사한다. 특정 릴리스에서 #1365 수정이 완료되었는지 여부: not found.

### 6.3 FMI Cross-Check 저장소와 시험의 한계

[확립/공개 시험] 사용자 시드 https://github.com/modelica/fmi-cross-check 의 README는 FMI 1.0/2.0, ME/CS 및 여러 플랫폼의 FMU와 결과를 포함하는 구조를 설명하며, 조회한 README에는 절차 재작업 중 저장소가 임시 archive 상태라는 안내가 있다. 원문: https://github.com/modelica/fmi-cross-check/blob/master/README.md

Cross-Check Rules v4.1 §9의 제출/결과 형식:
- exporter가 제공하는 FMU 및 reference trajectory, 옵션, 필요한 경우 입력 trajectory를 기준으로 importer의 재현성을 확인한다.
- exporter는 주장하는 플랫폼·variant마다 최소 세 FMU를, importer의 green status 기준은 적어도 세 exporter에서 각각 세 FMU라는 형태의 최소 조합이다.
- Reference FMUs의 결과 보고는 별도 요구이며 보고한다고 해서 모두 통과해야 한다는 의미는 아니다.
- 결과 상태는 passed/rejected/failed 파일로 기록한다. v4.1은 importer의 출력 CSV 제출 의무를 제거했다.

근거: https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md

따라서 green status를 모든 feature/모든 의미 연결 조합의 증명으로 사용하지 않는다. 개별 모델 및 importer/exporter 버전, FMI type, OS/arch, 입력, tolerance를 고정해야 한다.

### 6.4 연구 논문의 실제 conformance 결과

[보고] Christian Bertsch, Awad Mukbil, Andreas Junghanns (2017), Improving Interoperability of FMI-supporting Tools with Reference FMUs, Proceedings of the 12th International Modelica Conference, Prague, pp.533–540, §2.1–2.3 및 §4.2–4.3, DOI 10.3384/ecp17132533. 원문: https://2017.international.conference.modelica.org/proceedings/html/submissions/ecp17132533_BertschMukbilJunghanns.pdf ; https://doi.org/10.3384/ecp17132533

| 논문이 보고한 내용 | 조건 및 해석 |
|---|---|
| 10개 importer 도구, ME/CS 각각 11개 reference FMU, 200개 초과 simulation model 설정/실행 | Windows 64-bit 중심, 당시 FMI 2.0 |
| ME에서 Boolean/Integer 호출 순서 관련 오류가 5개 도구에서 관측 | 이산 입력을 continuous-time mode에서 설정하는 등 |
| CS에서 2개 도구가 real.fmu의 get/set 호출 순서 규칙 위반 | 당시 CS의 호출 순서 시험 |
| 초기 연구의 reference FMU는 양성 사례 위주 | §2.2는 거부되어야 할 음성 FMU를 초기 범위에서 제외한다고 설명 |

위 표 전체 출처: 위 논문의 §2.2, §4.2, §4.3. 논문 원문에 대한 웹 screenshot은 캐시 오류로 열지 못했으나 PDF 텍스트 원문과 표·절을 확인했다. 이것은 2017년 당시의 도구·시험이지 2026년 최신 도구의 오류율이 아니다. 동일 차원 종류 불일치의 오접속 비율이나 °F offset 오류율을 조사한 실험으로 해석하지 않는다.

### 6.5 직접 사용할 수 있는 공개 시험 후보

| 후보 | 공개 자료가 확인해 주는 것 | X038에서의 사용/한계 |
|---|---|---|
| FMI Cross-Check legacy FMU/결과 | 실제 교환 포맷과 도구 조합 | 실행 경로 regression; semantic rejection 시험으로 간주하지 않음. https://github.com/modelica/fmi-cross-check |
| Dymola 2019FD01 및 MapleSim 2021.2 ControlledTemperature | Altair 공개 검증 README의 FMI 2.0 ME/CS 호환 목록 | 온도 관련 회귀 후보. 해당 모델의 내부 포트와 offset 음성 시험을 확인하지 못했으므로 not found. https://github.com/altairengineering/fmus |
| CoupledClutches | 위 Altair README의 두 exporter 테스트 모델 목록 | 회전계 모델 회귀 후보; torque→energy 거부 coverage는 not found. https://github.com/altairengineering/fmus |
| Reference-FMUs Feedthrough | 공개 저장소의 변수형 전달 시험 | 자체 typed port fixture의 실행 템플릿 후보. https://github.com/modelica/Reference-FMUs |
| BouncingBall, Dahlquist, Stair, StateSpace | 공개 저장소의 이벤트, 시험식, 배열 등 예제 | 별도 runtime/solver/상태 시험으로 활용. https://github.com/modelica/Reference-FMUs |
| FMI validation tools: FMU Check, fmusim, FMPy, FMI-VDM-Model | 공식 페이지가 서로 다른 검증 범위를 이유로 복수 도구 사용을 권장 | XML/정적·실행·형식 검사를 조합. https://fmi-standard.org/validation/ |

ControlledTemperature/CoupledClutches는 공개 vendor의 결과 목록 확인까지이며 legacy 저장소의 특정 binary/modelDescription.xml/개별 결과 파일을 내려받아 대조하는 단계는 수행하지 못했다. Legacy 저장소 특정 사례 디렉터리 접근도 실패했다. 독립 실행 시험 결과 및 offset/pressure/torque의 전용 public negative fixture: not found.

### 6.6 확립·관행·미확인 내용의 경계

| 구분 | 판단 |
|---|---|
| 확립 | VIM의 kind/dimension 구분, SI 변환식, FMI BaseUnit/relativeQuantity 규약 |
| 보고 | NASA 단위 누락 사건, QUDT 이슈, 2017년 FMI 도구별 제한 |
| 도구 관행/표준 허용 | display 단위 사용, Cross-Check의 선택된 모델 실행, 단위 메타데이터를 제공하지 않는 경로 |
| 프로젝트 권고 | Unknown 차단, 참조 ID 요구, 직접 연결은 같은 kind/role/reference만, 명시적 adapter, 고정 registry |
| not found | 세 가지 의미 오류의 전체 산업 발생률, 모든 FMI importer의 최신 semantic rejection 커버리지, 단일 ontology 기반의 완전한 안전성 보증, 각 센서의 계측 정확도 및 전 공정에 적용되는 공통 허용범위 |

근거: https://jcgm.bipm.org/vim/en/1.7.html ; https://fmi-standard.org/docs/3.0.2/ ; https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md ; https://github.com/qudt/qudt-public-repo/issues/1365 ; https://doi.org/10.3384/ecp17132533

## 7. 실행 가능한 양성·음성 fixture 명세

### 7.1 시험 설계 규칙과 정답의 독립성

[권고] fixture를 다음 세 층으로 나눈다.

A. Registry/수학 단위 시험: 입력/출력 수치는 NIST 공식과 독립 유리수 계산으로 작성. 동일 라이브러리에서 생성한 expected를 그대로 expected와 비교하지 않는다.

B. Graph compile 시험: 각각 유효한 두 component라도 edge의 의미가 잘못되면 거부해야 한다. FMI XML schema가 유효하다는 것과 연결 그래프가 유효하다는 것은 다르다.

C. 실행/통합 시험: 승인한 edge는 실제 FMI get/set 또는 compact model까지 올바른 값을 전달하고, 실패한 edge는 호출·상태·ledger에 부작용을 남기지 않아야 한다.

음성 fixture의 합격 조건은 오류가 나도 수치 실행을 계속하는 것이 아니라 올바른 이유로 실행을 차단하는 것이다. 근거: FMI 단위 검사 한계 및 Reference FMU 연구의 시험 범위. https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.3384/ecp17132533

### 7.2 필수 fixture — 온도 affine/offset

P는 양성 허용, N은 음성 거부를 나타낸다. 모든 숫자는 NIST B.9 식으로부터 계산한 합성 입력/기대값이며 실험 데이터가 아니다. 각 행의 공통 독립 출처: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; FMI 역할 근거: https://fmi-standard.org/docs/3.0.2/

| ID | 소스 | 타깃/조건 | 기대 결과 |
|---|---|---|---|
| T-P01 | 0 °C point | K point | 273.15 K |
| T-P02 | 25 °C point | K point | 298.15 K |
| T-P03 | 32 °F point | °C point | 0 °C |
| T-P04 | 212 °F point | K point | 373.15 K |
| T-P05 | −40 °F point | °C point | −40 °C |
| T-P06 | 0 °F point | K point | 459.67×5/9 =255.372222… K |
| T-P07 | −273.15 °C point | K point, 변환층 경계 | 0 K; 장치 모델 허용은 별도 |
| T-P08 | 10 °C interval | K interval | 10 K |
| T-P09 | 18 °F interval | K interval | 10 K |
| T-P10 | −18 °F interval | K interval | −10 K |
| T-P11 | 0 °F interval | K interval | 0 K |
| T-P12 | 30 °C point − 20 °C point | typed subtraction | 10 K interval |
| T-P13 | 20 °C point + 10 K interval | typed addition | 303.15 K point |
| T-P14 | source unit=K, displayUnit=°C, API 값 298.15 | K point sink | 298.15 K 그대로 |
| T-N01 | 10 K interval | K point | E_ROLE_MISMATCH |
| T-N02 | 25 °C point | °C interval | E_ROLE_MISMATCH |
| T-N03 | 25 °C role unknown | K point | E_METADATA_MISSING |
| T-N04 | source point, target relativeQuantity=true | K interval/point 모순 | E_ROLE_MISMATCH 또는 E_METADATA_CONFLICT |
| T-N05 | QUDT DEG_F offset 459.67을 FMI post-offset으로 그대로 복사 | 0 °F point | registry oracle 불일치, E_CONVERSION_CONFLICT |
| T-N06 | 0 °C interval에 +273.15 적용하는 변이 | K interval | fixture 실패 및 E_CONVERSION_CONFLICT |
| T-N07 | −274 °C point | 일반 열역학 K 모델 | E_DOMAIN (−0.85 K) |
| T-N08 | K point + K point | 일반 덧셈 | E_OPERATION_KIND |
| T-N09 | FMI variable unit=K인데 displayUnit °C를 실제 unit으로 다시 환산 | K point | 이중 변환 탐지 |
| T-N10 | NaN 또는 Inf | 온도점 sink | E_NONFINITE |

### 7.3 필수 fixture — 압력 기준

아래는 QUDT GaugePressure 정의 및 NIST 단위표에서 유도한 합성 시험이다. 101325 Pa, 95000 Pa, 98000 Pa 등의 기준은 fixture에서 명시한 값이며 특정 실제 공장의 측정값은 아니다. 출처: https://qudt.org/vocab/quantitykind/GaugePressure.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9

| ID | 입력 | 조건 | 기대값/판정 |
|---|---|---|---|
| P-P01 | 1 bar(abs) | Pa(abs) 같은 vacuum reference | 100000 Pa |
| P-P02 | 50 kPa(g) | 같은 ambient@A 기준의 bar(g) | 0.5 bar(g) |
| P-P03 | 0 kPa(g) | explicit GaugeToAbsolute, p_ref=101325 Pa | 101325 Pa(abs) |
| P-P04 | −90 kPa(g) | p_ref=101325 Pa | 11325 Pa(abs) |
| P-P05 | −90 kPa(g) | p_ref=95000 Pa | 5000 Pa(abs) |
| P-P06 | 120 kPa(abs) | explicit AbsoluteToGauge, ref=98000 Pa | 22 kPa(g) |
| P-P07 | 20 kPa(g), ref A=100000 Pa | explicit ReReference, ref B=95000 Pa | 25 kPa(g,B) |
| P-P08 | p_A=120000 Pa(abs), p_B=100000 Pa(abs) | explicit Differential(A,B) | 20000 Pa |
| P-P09 | 동일 p_A,p_B, 순서 반전 | Differential(B,A) | −20000 Pa |
| P-P10 | gauge=−50 kPa, ref(t0)=100000, ref(t1)=95000 | 두 시점에서 명시적 reference 신호 | 50000, 45000 Pa(abs) |
| P-P11 | 10 psi(abs) | Pa(abs), NIST 표 계수 고정 | 68947.57 Pa (표 정밀도) |
| P-N01 | 0 Pa(g) | Pa(abs) 직접 edge, ref 없음 | E_REFERENCE_REQUIRED |
| P-N02 | 0 Pa(g) | Pa(abs) 직접 edge, ref 값은 있음 | E_EXPLICIT_ADAPTER_REQUIRED |
| P-N03 | 10 kPa(g,A) | 10 kPa(g,B), 서로 다른 datum 직접 edge | E_REFERENCE_MISMATCH |
| P-N04 | −90 kPa(g) | reference 미확인인데 101325 자동 가정 | E_REFERENCE_REQUIRED |
| P-N05 | pressure drop A→B | absolute pressure sink | E_KIND_OR_ROLE_MISMATCH |
| P-N06 | p_g=−110 kPa, p_ref=100 kPa | 명시적 adapter 결과 −10000 Pa(abs) | E_DOMAIN |
| P-N07 | ref의 단위/종류가 K point | GaugeToAbsolute | E_DIMENSION_MISMATCH |
| P-N08 | ref(t0), 현재 t1, 허용된 freshness 위반 | 시변 기준 | E_STALE_REFERENCE |
| P-N09 | 10 kPa, 압력 역할 미상 | Pa(abs) sink | E_METADATA_MISSING |
| P-N10 | A→B pressure drop | B→A pressure drop, 방향 변경 어댑터 없음 | E_ORIENTATION_MISMATCH |
| P-N11 | restore 후 ref source 버전/ID가 바뀜 | replay | E_REFERENCE_SNAPSHOT_MISMATCH |
| P-N12 | 1 inHg, 정의 조건 미상 | Pa | E_UNIT_DEFINITION_AMBIGUOUS |

### 7.4 필수 fixture — 에너지와 토크 등 동일 차원

출처: https://qudt.org/vocab/quantitykind/Torque.html ; https://qudt.org/vocab/quantitykind/Energy ; https://fmi-standard.org/docs/3.0.2/

| ID | 입력 | 타깃/조건 | 판정 |
|---|---|---|---|
| K-P01 | 2 kN·m 토크 | N·m 토크, 동일 축 | 2000 N·m |
| K-P02 | 2 kJ 에너지 | J 에너지 | 2000 J |
| K-P03 | FMI MomentOfForce → Torque | 승인된 동치, 동일 frame/role | 허용, identity |
| K-P04 | 10 N·m, 2 rad | 명시적 constant-axis rotational-work adapter | 20 J |
| K-N01 | 10 N·m 토크 | J 에너지 | E_KIND_MISMATCH |
| K-N02 | 10 J 에너지 | N·m 토크 | E_KIND_MISMATCH |
| K-N03 | N·m, quantity 미상 | torque sink | E_METADATA_MISSING |
| K-N04 | torque 축 X | torque 축 Y, frame transform 없음 | E_FRAME_MISMATCH |
| K-N05 | rotational frequency Hz | angular velocity rad/s, 직접 edge | E_KIND_MISMATCH 또는 E_DIMENSION_MISMATCH(rad) |
| K-N06 | Pa stress tensor | Pa scalar pressure | E_KIND/SHAPE_MISMATCH |
| K-N07 | 변환 coefficient a=0 또는 NaN | 정준 변환기 | E_INVALID_CONVERSION |
| K-N08 | metadata dimensionvector가 unit 정의와 상충 | 어떤 정상 sink든 | E_METADATA_CONFLICT |
| K-N09 | QUDT broader만 일치하는 서로 다른 kind | implicit edge | E_KIND_MISMATCH |
| K-N10 | source unknown kind, unit만 일치 | target unknown/known | E_METADATA_MISSING |

### 7.5 최소 기계판독 fixture 예시

아래 JSON은 테스트 데이터 구조 제안이다. 실제 repository에는 이 보고서만 저장하며 별도 테스트 파일이나 제품 코드를 변경하지 않는다. kind는 프로젝트 내부 ID로, URI mapping은 registry에서 검증한다.

~~~json
{
  "registry": "pinned-registry-version-and-sha256",
  "basis": ["M","L","T","I","Theta","N","J"],
  "cases": [
    {
      "id": "T-P06",
      "source": {"kind":"TemperaturePoint","unit":"DEG_F","role":"point","value":0},
      "target": {"kind":"TemperaturePoint","unit":"K","role":"point"},
      "expect": {"status":"ALLOW_UNIT_CONVERSION","exactRational":"45967/180","unit":"K"}
    },
    {
      "id": "T-N01",
      "source": {"kind":"TemperatureInterval","unit":"K","role":"interval","value":10},
      "target": {"kind":"TemperaturePoint","unit":"K","role":"point"},
      "expect": {"status":"REJECT_INCOMPATIBLE","reason":"ROLE_OR_KIND_MISMATCH","setCalls":0,"stepCalls":0}
    },
    {
      "id": "P-P04",
      "source": {"kind":"GaugePressure","unit":"kPa","role":"reference_relative","referenceId":"ambient-A","value":-90},
      "adapter": {
        "type":"GaugeToAbsolute",
        "reference": {"kind":"AbsolutePressure","unit":"Pa","role":"point","referenceId":"vacuum_zero","definesReferenceId":"ambient-A","value":101325}
      },
      "target": {"kind":"AbsolutePressure","unit":"Pa","role":"point","referenceId":"vacuum_zero"},
      "expect": {"status":"ALLOW_EXPLICIT_ADAPTER","value":11325,"unit":"Pa"}
    },
    {
      "id": "P-N01",
      "source": {"kind":"GaugePressure","unit":"Pa","role":"reference_relative","value":0},
      "target": {"kind":"AbsolutePressure","unit":"Pa","role":"point","referenceId":"vacuum_zero"},
      "expect": {"status":"BLOCK_MISSING_METADATA","reason":"REFERENCE_REQUIRED","setCalls":0,"stepCalls":0}
    },
    {
      "id": "K-N01",
      "source": {"kind":"Torque","unit":"N-M","role":"ordinary","value":10,"axis":"shaft-X"},
      "target": {"kind":"Energy","unit":"J","role":"ordinary"},
      "expect": {"status":"REJECT_INCOMPATIBLE","reason":"KIND_MISMATCH","setCalls":0,"stepCalls":0}
    }
  ]
}
~~~

T-P06의 45967/180은 459.67×5/9를 정확히 분수화한 값이다. 샘플에서 metadata boilerplate는 생략했으며 실제 시험 생성기가 명시적으로 확장해야 한다. reason의 우선순위는 테스트 ID별 고정 계약으로 정의한다. 차원과 role과 kind가 동시에 틀린 경우에도 fail-closed여야 하며, 위 표의 OR는 하나 이상의 진단을 허용하는 설명이다. 실제 CI에서는 primary reason과 추가 reason 목록을 일관되게 정의한다.

### 7.6 FMI XML 메타데이터 최소 양성/음성 케이스

FMI 3.0.2 형식의 다음은 설명용 modelDescription.xml 부분 조각이다(완전한 FMU 아님). 실제 fixture는 유효한 전체 XML, ModelStructure 및 FMU 구현을 생성하고 해당 버전 XSD로 검증한다.

~~~xml
<UnitDefinitions>
  <Unit name="K">
    <BaseUnit K="1"/>
    <DisplayUnit name="degC" factor="1" offset="-273.15"/>
  </Unit>
  <Unit name="degC">
    <BaseUnit K="1" factor="1" offset="273.15"/>
  </Unit>
  <Unit name="degF">
    <BaseUnit K="1" factor="0.5555555555555556" offset="255.3722222222222"/>
  </Unit>
  <Unit name="Pa">
    <BaseUnit kg="1" m="-1" s="-2"/>
  </Unit>
  <Unit name="J">
    <BaseUnit kg="1" m="2" s="-2"/>
  </Unit>
  <Unit name="N.m">
    <BaseUnit kg="1" m="2" s="-2"/>
  </Unit>
</UnitDefinitions>
<TypeDefinitions>
  <Float64Type name="AbsDegC" quantity="ThermodynamicTemperature" unit="degC" relativeQuantity="false"/>
  <Float64Type name="DeltaDegC" quantity="TemperatureDifference" unit="degC" relativeQuantity="true"/>
  <Float64Type name="TorqueType" quantity="Torque" unit="N.m"/>
  <Float64Type name="EnergyType" quantity="Energy" unit="J"/>
</TypeDefinitions>
~~~

근거: https://fmi-standard.org/docs/3.0.2/ ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9

각 FMI 테스트에서는 source FMU는 상수 또는 시간 함수로 출력하고 sink FMU는 입력을 echo한다. 같은 XML BaseUnit을 공유하더라도 선언한 종류/역할이 다른 두 FMU의 연결 시도는 graph compile에서 실패해야 한다. 압력의 gauge/absolute reference는 위 FMI XML 단위만으로 충분히 표현되지 않으므로 별도 manifest 또는 명시된 reference 포트가 필요하다. XML 파서 자체가 의미 오류를 알아서 거부할 것이라고 가정하지 않는다.

### 7.7 수치 tolerance 및 mutation 시험

[권고] 정확한 유리수/십진 연산 oracle을 독립 구축한다. IEEE 754 double 실행값의 비교 조건은

$$
|y-y_*|\le\epsilon_{abs}+\epsilon_{rel}|y_*|.
$$

y는 실행값, y_*는 독립 기대값, ε_abs는 타깃 단위, ε_rel은 무차원. 초기 합성 fixture용 제안: K, Pa, J, N·m 등 해당 정준 단위에서 ε_abs=10^-9, ε_rel=10^-12 (각 단위별로 ε_abs를 명시). 이 값은 정밀 double 산술 변환을 검사하기 위한 프로젝트 시험 정책이지 NIST의 계측 공차가 아니고, 반올림된 계수 사용 시 같은 고정 계수 oracle과 비교한다. 실제 물리 실험 합격 tolerance와 구분한다. NIST B.7 출처: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors

음성 fixture는 수치 오차 허용이 아니라 판정 및 호출 횟수로 평가한다.

추가 property-based/mutation 시험 권고:
- 같은 역할 및 기준으로 u→v→u 왕복 시 오차 한계 내 원복.
- 세 단위 u→v→w와 u→w의 결과 일치.
- 차이량의 0은 변환 후에도 0, interval 부호 보존.
- 두 온도점의 차이를 변환한 결과와 변환 후 뺀 결과 일치.
- 게이지압과 reference를 함께 바꾸더라도 동일 물리 상태를 나타내면 절대압 불변.
- 압력 차이의 from/to 반전 시 부호 반전.
- quantity kind 비교 삭제, dimension 비교 삭제, reference 비교 삭제, relativeQuantity 무시, 오프셋 순서 반전, display 변환 중복, fallback factor=1, NaN 허용 등의 변이를 주입하고 대응 fixture가 반드시 실패하는지 확인.
- 오류를 반환해도 그 전에 FMU set/step이나 상태/ledger mutation을 했다면 실패.
- registry, mapping, importer 버전 변경 및 replay 시 재검증.

수학 속성은 §3 공식에서 유도했다. 시험 방법의 근거: https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.3384/ecp17132533

### 7.8 합격 지표 및 공개 conformance와의 구분

다음 분모를 각각 고정하여 보고한다.

$$
\mathrm{PositivePass}=\frac{\#\text{허용되고 값까지 맞은 양성 사례}}{\#\text{등록 양성 사례}},
$$

$$
\mathrm{NegativeReject}=\frac{\#\text{정해진 오류로 실행 전 차단한 음성 사례}}{\#\text{등록 음성 사례}},
$$

$$
\mathrm{SilentInvalid}=\#\text{잘못된 연결이 조용히 실행된 사례},
$$

$$
\mathrm{MutationKill}=\frac{\#\text{시험에서 검출된 의도적 결함 변이}}{\#\text{등록된 유효 결함 변이}}.
$$

프로젝트의 초기 합격 계약으로 필수 양성 및 음성 각각 100%, SilentInvalid=0, 필수 변이 검출 100%, compile 단계 거부 시 instantiate/set/step 호출 0회를 제안한다. 실행하지 못한 테스트는 pass로 간주하지 않는다. 이 목표는 보고서가 제안한 회귀 게이트이며 현재 실측 성과가 아니다.

별도 지표: importer별 FMI static/ME/CS 적합성, registry coverage (의미 확정된 필요 포트 수/전체 필요 포트 수), physical-validation coverage (사전 tolerance에 따라 독립 실험 비교가 완료된 사례/계획된 사례). 분모에 실험하지 않은 영역을 임의로 제거하지 않는다.

공개 Cross-Check 또는 Reference FMUs의 통과는 이 semantic gate의 자동 통과가 아니다. https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md ; https://fmi-standard.org/validation/ ; https://doi.org/10.3384/ecp17132533

## 8. 우리 공통 물리 엔진 적용 및 단계별 작업

### 8.1 엔진 경계별 적용

다음은 제공된 내부 검증 범위를 토대로 설계한 권고다. 특정 물리 모델이 현재 어떤 포트/코드를 실제 사용하고 있는지까지는 저장소 구현을 검토하지 않았으므로 not found.

| 프로젝트 물리 | 위험한 동일 단위 연결 | 권고 |
|---|---|---|
| 진공 pump-down | gauge Pa, absolute Pa, pressure loss Pa | 압력 종류 및 reference 포트; 펌프 곡선의 압력 datum 명시 |
| 접촉 열망/열처리 | K 온도점 ↔ K 차이 | 열망 상태점과 온도차를 타입으로 분리 |
| 건조·잠열 | kg/kg dry-basis ↔ wet-basis 또는 dimensionless fraction | 조성/분모 기준 필수; 별도 물리 어댑터 |
| 재순환 배관망 | section pressure drop ↔ static absolute pressure | 방향 및 연결 위치와 reference 지정 |
| 입구 습도 시나리오 | 상대습도 fraction ↔ 수분 질량분율 | quantity kind/medium/reference 조건 분리 |
| 표면 반응/흡착 | 같은 단위의 서로 다른 species flux | species, surface/volume basis, 방향 및 부호 |
| CAD/STEP 연결 | 기하학적 인접 ↔ 물리적 포트 호환 | shape/face 후보와 port contract 승인 분리 |
| 저장/복원 및 설정값 탐색 | restore 후 변환표/기준압 변경 | registry hash, conversion plan, reference history 및 adapter state 저장 |

의미 검사 일반 근거: https://jcgm.bipm.org/vim/en/1.2.html ; https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://fmi-standard.org/docs/3.0.2/

압력 기준을 포함한 coupling은 solver 상태와 구분하여 관리하되 checkpoint에 함께 묶는다. 상태 저장 시 registryVersion, registryHash, sourceArtifactHash, portContractHash, adapter parameters, reference time series/snapshot ID, 마지막 conversion plan의 hash를 기록한다. 이를 재현하지 못하면 기존 검증 결과를 재사용하지 않는다. FMI state API 자체의 지원은 FMU capability와 실행 방식에 따라 검사한다. https://fmi-standard.org/docs/3.0.2/

설정값 탐색기는 invalid edge 또는 metadata missing을 infeasible numerical candidate와 구별하여 최적화 이전에 표시해야 한다. 잘못된 온도 단위/압력 의미를 가진 모델의 objective가 우연히 좋은 값이라도 채택하지 않는다.

### 8.2 단계별 구현 권고

P0 — 의미 안전 게이트: 현행 모델 포트 목록을 작성하고 TemperaturePoint/Interval, Absolute/Gauge/DifferentialPressure, Torque/Energy를 우선 등록. 명확한 단위라도 의미 누락 시 차단하고 NIST 독립 oracle로 offset 오류를 검출한다.

P1 — 공통 레지스트리: QUDT 단일 릴리스 고정, 온도/압력/회전계 whitelist, source-to-canonical 변환 규약, versioned mapping, SHACL 구조검사 및 typed compatibility gate. registry 변경마다 fixture 재실행.

P2 — FMI/Modelica/SSP 통합: 실제 importer의 effective metadata 추출, 변환 책임자 단일화, reference adapter 명시화, 원자적 graph compile, FMI get/set 계측 및 negative graph test. Modelica potential/flow/stream 계약과 일반 신호 계약 구분.

P3 — 프로세스 및 replay 확장: 습도/수분 함량의 분모, 화학종 및 표면/체적 기준, 임의 3-D geometry의 frame/orientation까지 확대. time-varying reference의 stale policy 및 snapshot replay 검증.

P4 — 실측과 불확실성: 실제 압력 기준 센서 및 온도 보정의 교정 정보, 측정 시각, 불확실성/상관관계, 모델별 사전 tolerance를 수집. 물리 모델 오차와 단위/의미 오류를 독립적으로 판정.

이 우선순위는 프로젝트가 명시적으로 결정한 로드맵이 아니라 X038 조사에 따른 제안이다. 특히 의미 안전 시험을 모두 통과해도 공통 엔진의 65/100 자체평가가 자동으로 올라간다는 근거는 없으며 실험 정확도 검증과 별개다.

## 9. 근거의 한계 및 not found

- 특정 QUDT release 전체 데이터의 다운로드·해시 확인 및 SHACL 실행: not found/미수행. 개별 웹 레코드는 서로 다른 버전으로 표시됨.
- QUDT AbsolutePressure 개별 IRI의 직접 접근 및 ThermodynamicTemperature 상세 레코드: not found. 동일 이름을 임의로 표준 IRI로 가정하지 않음.
- 모든 gauge 센서의 실제 reference 조건, 교정계수 및 허용 온도·압력 범위: not found.
- FMI 2.0.4 원문의 안정적 조회: not found. 상세 규칙은 FMI 3.0.2 기준.
- 공개된 온도 offset, pressure-reference 및 torque-energy 전용 음성 FMU 연결 시험 세트와 정확한 importer별 결과: not found. Cross-Check 및 Altair 공개 사례의 목록/규칙은 확인했으나 binary/개별 결과 재현은 미수행.
- 실제 2026년 FMI 도구의 의미 오접속 발생률/공통 물리 엔진의 silent invalid rate: not found.
- 본 보고서 fixture의 대상 엔진 실제 실행, 성능 및 계측 정확도: 미수행. 산술 기대값과 시험 명세만 제공함.
- 논문 PDF 본문의 텍스트는 확인했으나 screenshot 조회 오류 발생. 확인하지 못한 세부는 추정하지 않음.

## 10. 최종 권고 → 지원 근거 URL

| 우리 엔진 권고 | supporting source URL |
|---|---|
| 차원과 quantity kind를 독립적으로 비교하고 토크↔에너지를 거부 | https://jcgm.bipm.org/vim/en/1.7.html ; https://qudt.org/vocab/quantitykind/Torque.html ; https://qudt.org/vocab/quantitykind/Energy ; https://fmi-standard.org/docs/3.0.2/ |
| 절대 온도점과 온도차를 분리하고 delta에는 offset 미적용 | https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://qudt.org/vocab/quantitykind/TemperatureDifference.html ; https://fmi-standard.org/docs/3.0.2/ |
| 게이지↔절대압은 명시적 reference 및 별도 adapter로만 변환 | https://qudt.org/vocab/quantitykind/GaugePressure.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| QUDT release 고정, pre-offset을 FMI post-offset으로 정규화하고 °F oracle 검증 | https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://qudt.org/vocab/unit/DEG_F ; https://qudt.org/vocab/unit/DEG_C ; https://fmi-standard.org/docs/3.0.2/ |
| 변환표 정의 조건·정밀도·상태 의존성 확인 | https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://github.com/qudt/qudt-public-repo/issues/1365 |
| Modelica 연결 역할, FMI 신호, SSP 변환 책임 분리 | https://specification.modelica.org/maint/3.6/connectors-and-connections.html ; https://fmi-standard.org/docs/3.0.2/ ; https://ssp-standard.org/docs/2.0/ |
| Cross-Check를 참고하되 양성/음성/변이 테스트로 별도 gate | https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md ; https://github.com/modelica/Reference-FMUs ; https://doi.org/10.3384/ecp17132533 ; https://fmi-standard.org/validation/ |
| SilentInvalid=0을 설계 게이트로 두고 실험 정확도와 분리 | https://llis.nasa.gov/lesson/641 ; https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.3384/ecp17132533 |
