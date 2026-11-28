---
id: X038-webgpt-practice
question_id: X038
domain: common-engine
source: webgpt-practice
title: 단위는 맞지만 물리량이 틀린 연결
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #15 — 단위 차원만 검사하면 절대온도나 압력 기준처럼 뜻이 다른 물리량을 연결하는 오류를 놓칠 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X038 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X038 보완 연구 — 물리량 의미가 다른 동차원 포트의 오접속 방지: 계측기·산업 통신·상용 시뮬레이터의 계약

- 조사일: 2026-11-28 (KST)
- 시각: 현장 실무 · 표준 · 벤더. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X038/webgpt.md (master, blob 9b7de7c8e63c609201b900d273b3f03771739b28). GitHub 플러그인으로 본문 및 출처 목록을 읽었다. 이미 제시된 VIM/QUDT/FMI/SSP 일반 이론, 사고 사례, 일반 fixture 목록은 재작성하지 않고, 필수 시드 검증과 현장 교차검증에 필요한 부분만 인용한다.
- 표기: **[표준]** 공개 규범/표준기관 설명, **[벤더]** 특정 제품·버전의 문서 또는 명세, **[관측]** 실제 공개 파일/이슈/사례에서 확인한 내용, **[유도]** 출처의 식으로 계산한 값, **[권고]** 우리 엔진의 설계/시험 선택, **not found** 이번 조사에서 근거를 확인하지 못함. 벤더 문서가 보여 주는 동작은 다른 모든 현장에 보편적인 관행이라는 뜻이 아니다.
- 내부 전제: 제공된 2026-11-23 공통 물리 엔진 감사 요약(02-COMMON-ENGINE-BRIEF.md 및 의뢰문)의 진공, 열망, 건조, 배관, 표면반응, 저장/복원 범위와 자체평가 65/100, 실측 피드백 4/10, 독립 정확도 채택 0건을 사용한다. 내부 프로젝트 수치이며 공개 URL: not found. 제품 코드/실제 FMU 바이너리 및 현장 계측 기록은 이 조사에서 실행·검증하지 않았다.

## 0. 실무 결론: 연결 검사보다 더 넓은 '측정·변환 계약'을 갖춰야 한다

선행 보고서의 fail-closed 원칙은 유지하되 이번 시각에서 다음 네 가지를 추가한다.

1. 산업 인터페이스 자체에 변환 가능 여부를 명시하는 선례가 생겼다. IEC 62541-8:2025 제4판은 OPC UA의 Quantity Model을 추가했다. 공개 OPC UA Part 8 v1.05.07 §6에는 수량, 단위, 대체 단위, 변환식, 변환 제한을 별도로 나타내는 모델이 있다. **단위가 맞아도 변환을 금지하거나 제한할 수 있다는 것이 산업 표준의 실제 설계다.** https://webstore.iec.ch/en/publication/82276 ; https://reference.opcfoundation.org/specs/OPC-10000-8/6
2. 상용 시뮬레이터에서 단위 검사가 있어도 자동 차단을 보장하지 않는다. Simulink의 단위 불일치 진단은 문서상 기본 warning이고 none도 가능하다. Simscape는 온도 절대값/차이와 압력 측정 모드를 분리한다. Fluent의 게이지 영점은 주변 대기 자체가 아니라 설정된 operating pressure일 수 있다. 이 설정을 잃은 Pa 신호는 다른 솔버에 직접 투입하면 안 된다. https://www.mathworks.com/help/simulink/gui/unitsinconsistencymessages.html ; https://www.mathworks.com/help/simscape/ug/physical-signal-unit-propagation.html ; https://www.mathworks.com/help/simscape/ref/pressuresensoril.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_op_press.html
3. 계측 데이터의 교정·기준·범위가 보존되어야 한다. 압력 타입, 풀스케일과 읽은 값 대비 정확도, 온도 계수, 교정 이력은 단위 환산과 서로 다른 개념이다. MKS의 실제 절대압 스위치는 압력 범위를 가진 장치지만 출력은 릴레이 상태이다. CAD 형상과 단위만으로 그 출력을 연속 압력 신호라고 결정하면 안 된다. https://www.mks.com/p/141AA-00001AB
4. 공개 FMI Cross-Check는 역사적인 회귀 자료로 활용하되 현재 상호운용 인증으로 간주하지 않는다. 2022-02-10 보관된 저장소에는 동일 ControlledTemperature 예제의 벤더별 CSV와 옵션이 있다. 2026-02-25 FMI 구현 지침 §2.4는 후속 호환성 정보 게시 방식을 권고한다. https://github.com/modelica/fmi-cross-check ; https://modelica.github.io/fmi-guides/main/fmi-guide/

[권고] 엔진의 연결 결과는 적어도 DIRECT / UNIT_CONVERSION / EXPLICIT_ADAPTER / BLOCK_UNKNOWN / REJECT 로 나누고, 변환 제한·기준 상태 변경·계측 출처 변경을 실행 전 검증 및 실행 중 재검증 사유로 삼는다. 아래 구체 설계는 표준 그 자체가 아니라 우리 엔진이 표준보다 엄격하게 취할 정책이다.

## 1. 현장 표준 및 문서 조사표

| 발행자·연도·문서(판/절) | 확인한 산업 적용 범위 | 근거 수준 및 공개 URL |
|---|---|---|
| ISO/TC 12, ISO 80000-4:2019 제2판, Mechanics, Amd 1:2025 존재 | 역학 물리량의 명칭·기호·정의·단위·필요 환산 | [표준] 공식 목록/초록 확인, 개정 포함 유료 본문 미확보: https://www.iso.org/standard/64975.html |
| ISO/TC 12, ISO 80000-5:2019 제2판, Thermodynamics, Amd 1:2025 | 열역학 물리량에 대한 같은 역할 | [표준] 초록/개정 목록만 확인: https://www.iso.org/standard/64976.html ; https://www.iso.org/standard/87102.html |
| IEC TC3/SC3D, IEC TS 62720:2017 제2판 | 제품 데이터 컴퓨터 처리용 단위 식별자·양과 단위의 목록 | [표준] 기술시방서 공식 초록: https://webstore.iec.ch/en/publication/31044 |
| IEC TC65/SC65E, IEC 62541-8:2025 제4판(2025-12-23) | OPC UA Data Access 및 Quantity Model 신설 | [표준] 공식 변경 설명: https://webstore.iec.ch/en/publication/82276 |
| OPC Foundation, OPC 10000-8 v1.05.07, §§5.2, 5.3.2, 5.6.4, 6.3–6.6 | 단위 코드, 수량 모델, 변환식·제한, 의미 변경 | [표준] 공개 본문: https://reference.opcfoundation.org/specs/OPC-10000-8/full |
| OPC Foundation, OPC 30081 PA-DIM, §§4.1, 8.2, 8.5, 8.7–8.9 | 실제 공정 계측 장치의 IEC 61987 사전 참조, 실측/모사값 및 유량 종류 분리 | [표준] 공개 본문: https://reference.opcfoundation.org/specs/OPC-30081/full |
| SEMI, E52-1213 (2014년 7월 철회) | 디지털 MFC용 가스·혼합물 코드 | [표준] SEMI AUX030으로 대체되었다는 공식 고지 확인: https://store-us.semi.org/products/e05200-semi-e52-practice-for-referencing-gases-gas-mixtures-and-vaporizable-materials-used-in-digital-mass-flow-controllers |
| MathWorks, Simulink/Simscape R2026 계열 온라인 도움말; 일부 문서 R2026a 기능 표시 | 단위 진단, 자동/수동 변환, 물리 신호, 센서 모드 | [벤더] https://www.mathworks.com/help/simulink/ug/units-in-simulink.html ; https://www.mathworks.com/help/simscape/ug/thermal-unit-conversions.html ; https://www.mathworks.com/help/simscape/ug/physical-signal-unit-propagation.html |
| Ansys, Fluent 및 Workbench 2025 R2 온라인 도움말(v252), Fluent §9.15; Workbench Expressions, Functions, Quantities, and Units | 계산 기준압과 온도식 해석 | [벤더] https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_op_press.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb2_help/wb2h_expunits.html |
| WIKA, Types of pressure (웹 가이드, 발행연도 not found) | 압력 타입별 센서 선택과 기준 오류 규모 | [벤더] https://www.wika.com/en-us/lp_differential_pressure.WIKA |
| MKS Instruments, 141AA-00001AB (제품 명세, 페이지 저작권 2025, 명세 최초 발행연도 not found) | 반도체/진공 분야 절대압 스위치 | [벤더] https://www.mks.com/p/141AA-00001AB |
| Modelica Association Project FMI + prostep ivip SmartSE, FMI 3.0 Implementers' Guide, main-2e01f0f8fff372671c224bac724ed65bb864e024, 2026-02-25, §§2.4, 4.1 | 산업 경험에 기반한 비규범적 수입/수출 지침과 테스트 | [가이드] https://modelica.github.io/fmi-guides/main/fmi-guide/ |
| NIST OWM, Pressure and Gas Flow Unit Conversions, 2009-04-24, 2025-07-28 갱신 | 진공·가스 유량의 환산 및 기준 조건 | [계량기관] https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions |

이번 질문에서 ISO, IEC, SEMI의 직접 관련 자료를 선택했다. VDA, VDI, ASTM, SAE의 동일 차원 의미 오접속을 공통 엔진에서 차단하는 범용 규범과 수치 합격표는 not found. 이 기관에 그런 자료가 존재하지 않는다는 단정은 아니다. ISO 80000 상세 항목번호와 2025 개정 원문, SEMI AUX030 전체 코드표는 not found이며 유료/미확인 표준의 세부를 추정하지 않았다. 논문보다는 표준, 가이드, 벤더 자료, 공개 시험 기록을 대상으로 하므로 새로운 학술 논문 인용은 하지 않는다.

## 2. 산업 통신 표준을 그대로 읽으면 얻는 추가 요구사항

### 2.1 단위 문자열을 보지 말고 코드 체계와 수량의 연결을 확인한다

[표준] OPC 10000-8 §5.6.4의 EUInformation에는 namespaceUri, unitId(Int32), displayName, description이 있다. 기본 매핑은 UN/CEFACT이고 다른 체계도 namespace로 구별한다. unitId를 제공할 수 없으면 -1을 사용한다. 따라서 표시 문자열이나 ID 정수 하나만을 전역 키로 쓰면 안 된다. https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4

[표준] 제4판에서 추가된 공개 §6 모델은 QuantityType에 Dimension과 ServerUnits를 둔다. ServerUnitType은 UnitSystem 및 ConversionLimit을 갖고 AlternativeUnits를 제시할 수 있다. §6.5에서 EUInformation에서 HasQuantity, HasEngineeringUnitDetails로 의미/단위 정보를 연결한다. §6.3 Table 38은 QUDT, UCUM, IEC CDD, UNECE 등을 외부 식별 체계로 열거한다. 단위 식별자를 기계 처리하려는 IEC TS 62720의 목적과도 부합한다. https://reference.opcfoundation.org/specs/OPC-10000-8/6.3 ; https://reference.opcfoundation.org/specs/OPC-10000-8/6.4 ; https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://webstore.iec.ch/en/publication/31044

[권고] 실제 OPC 장비나 역사 DB에 새 Quantity Model이 항상 있을 것으로 기대하지 않는다. Part 8은 기본 EngineeringUnits도 타입에 따라 선택적이고, AnalogUnitType/AnalogUnitRangeType처럼 특정 타입에서는 필수다. 확장 참조가 없으면 단위만 확인된 것으로 표시하고 의미 계약을 별도로 채운다. https://reference.opcfoundation.org/specs/OPC-10000-8/full (§5.3.2.2–5)

| 현장 입력 | 추출할 정보 | 없을 때 우리 판정 |
|---|---|---|
| OPC UA 일반 AnalogItem | 서버 ID, NodeId/namespace, EngineeringUnits, EURange, 값의 시각·품질 | 포트 의미 불명: BLOCK_UNKNOWN |
| OPC UA Quantity Model | QuantityType ID, Dimension, ServerUnit, ConversionLimit, AlternativeUnits, 외부 사전 ID | 필요한 의미/제한이 확정되지 않으면 차단 |
| PA-DIM 장치 | IEC 61987 IRDI, 장치 타입, ActualValue/SimulationValue, 단위, 운용 설정 | 실제/모사 구별 못 하면 실측 검증에 사용 금지 |
| FMU | 모델 식별자·해시, variable reference, effective type/quantity/unit, relativeQuantity, importer 버전 | 명시적 검토 없는 미정 단위/역할/기준은 차단 |
| CAD/STEP | 부품 ID, face ID, 위치·방향, 프로세스 프로파일, 장치 모델 ID | CAD는 후보 식별까지만; 의미를 지시하는 모델 계약 없으면 차단 |
| 스위치·센서 카탈로그 | 장치/모델·serial, measurement type, 출력 형식, FS/reading, 교정 유효기간, 설치 조건 | 단위가 맞아도 출력 타입·교정이 불명확하면 보류 |

표는 공개 규범과 벤더 장치 모델을 우리 엔진용 계약으로 번역한 제안이다. https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://reference.opcfoundation.org/specs/OPC-30081/full ; https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://www.mks.com/p/141AA-00001AB

### 2.2 ConversionLimit: 차원이 같아도 변환 권한이 없을 수 있다

[표준] OPC Part 8 §6.6.3 Table 56의 열거값과 의미:

| 값 | 규범상 의미(요약) | 우리 엔진 권고 |
|---|---|---|
| NO_CONVERSION = 0 | 값에 대한 변환 허용 안 됨(통계량 등 예시) | 원래 단위/역할 그대로 전달할 수 있는 경우만 별도 심사. 타 단위 요청은 거부 |
| LIMITED = 1 | 서버가 정한 변환 또는 필요한 분야 지식을 갖춘 변환만 | 명시된 AlternativeUnits 또는 검토한 어댑터만 허가 |
| UNLIMITED = 2 | 지정 단위계·코딩 체계의 규칙으로 변환 가능 | 단위 변환 가능이라는 뜻이지 다른 물리량·기준 상태로의 변환 권한은 아님 |

근거: https://reference.opcfoundation.org/specs/OPC-10000-8/full (§6.4.2.3, §6.6.3). [권고] 이를 우리 메타데이터에서 conversionPolicy로 보존한다. QUDT/NIST 환산표가 단위 변환 가능성을 제공하더라도 공급 장치의 제한을 우회하지 않는다. 제한 정보가 아예 없는 일반 FMU는 사내 승인된 프로파일의 명시적 정책으로 채우고 UNKNOWN을 UNLIMITED로 간주하지 않는다.

[표준] §6.6.2 LinearConversionDataType은 InitialAddend, Multiplicand, Divisor, FinalAddend 네 Float 필드를 사용한다. §6.4.2.4는 변환 방향(서버→대체 단위)과 역변환, 또는 MathML 및 역함수 표현을 다룬다. https://reference.opcfoundation.org/specs/OPC-10000-8/full

[유도/구현 규약] 네 필드 의미에 대응하는 affine 표현을 우리 엔진에서 다음과 같이 정규화한다(웹 본문의 공식은 그림으로 제시되어 이 조사에서 그림 자체의 재현은 하지 않았으며 실제 importer 구현 전 원문 식과 대조한다).

$$
y=(x+a)b/c+d,\qquad x=(y-d)c/b-a
$$

x: 원본 단위 수치, y: 대체 단위 수치, a: 원본 단위의 선행 가산, d: 대체 단위의 후행 가산, b/c: 대체 단위/원본 단위 배율. b,c는 유한하며 역변환을 위해 0이 아니어야 한다. 표준의 필드 자료형이 Float라는 점을 보존하고 내부 double oracle과 직렬화 oracle을 나눈다.

$$
A=b/c,\qquad B=aA+d,\qquad y=Ax+B.
$$

NIST 온도식에 대응하는 예:

| 출발→도착 | (a,b,c,d) 예 | (A,B) | x의 역할 |
|---|---|---|---|
| °F→K | (-32,5,9,273.15) | (5/9,255.372222…) | 온도점 |
| °F→K | (0,5,9,0) | (5/9,0) | 온도차 |
| K→°F | (-273.15,9,5,32) | (9/5,-459.67) | 온도점 |
| mbar→Pa | (0,100,1,0) | (100,0) | 같은 압력 타입·기준 |

출처: https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions

[권고] 임의 MathML 수식을 실행하는 대신 첫 단계에서는 승인한 affine 표현만 지원한다. 지원하지 않는 비선형 식은 명시적으로 UNSUPPORTED_CONVERSION 처리한다. 등록된 forward/inverse가 서로 일치하는지 독립 oracle로 비교하고 값의 역할·기준·차원 검증은 수치식 실행 전에 끝낸다.

### 2.3 차원 벡터의 형식은 표준마다 다르다

[표준] OPC 10000-8 §6.6.4는 7개 SI 기본 차원 외에 DimensionlessExponent를 둔다. 구조 필드는 SByte이다. 표준 본문 설명에는 유리 지수가 언급되지만 이 자료형에 비정수 지수를 어떻게 표현할지 이번 조사에서 일반적 매핑은 확인하지 못했다(not found). https://reference.opcfoundation.org/specs/OPC-10000-8/6.6.4

[유도] 엔진 내부 순서 (M,L,t,I,Θ,N,J)에서 아래 지수는 정수·무차원이다. M 질량, L 길이, t 시간, I 전류, Θ 열역학 온도, N 물질량, J 광도. 앞서 읽은 일반 보고서의 순서를 유지한다.

| 종류 | SI 표현 | 벡터 | 의미를 더 구분할 필드 |
|---|---|---|---|
| 온도점/온도차 | K | (0,0,0,0,1,0,0) | point/interval |
| 게이지/절대/차압 | Pa = kg m^-1 s^-2 | (1,-1,-2,0,0,0,0) | datum 및 방향 |
| 토크/에너지 | N·m / J | (1,2,-2,0,0,0,0) | through 변수, 회전축 / work, energy |
| 실제/표준 체적 유량 | m³/s | (0,3,-1,0,0,0,0) | 실제 상태/기준 상태 |
| 장비 개수/분율 | 1 | (0,0,0,0,0,0,0) | count, species 및 분모 |

근거: https://www.iso.org/standard/64975.html ; https://www.iso.org/standard/64976.html ; https://reference.opcfoundation.org/specs/OPC-10000-8/6.6.4 ; https://reference.opcfoundation.org/specs/OPC-30081/8 ; https://modelica.github.io/fmi-guides/main/fmi-guide/

[권고] QUDT, FMI, OPC의 각 차원 구조를 이름으로 해석하여 정규화하되 추가 rad/count 등은 별도 슬롯으로 보존한다. 배열 위치만 맞춘다거나 0으로 채워서 의미 차이를 없애지 않는다. 차원 지수 덧셈은 곱, 뺄셈은 나눗셈에 대응하지만 종류 일치의 증거가 아니다.

### 2.4 동작 중 단위가 바뀌면 이전 승인도 무효화해야 한다

[표준] OPC Part 8 §5.2는 지정된 속성 변경 시 통지에 SemanticsChanged 비트를 세우고, 클라이언트가 해당 속성을 다시 읽은 뒤 값을 처리하도록 권고한다. §5.3.2.2는 EURange나 EngineeringUnits 변경을 구체적으로 다룬다. §6.5.1은 단위가 바뀌면 상세 참조도 바뀌고 클라이언트가 재탐색할 수 있게 한다. https://reference.opcfoundation.org/specs/OPC-10000-8/5.2 ; https://reference.opcfoundation.org/specs/OPC-10000-8/full

[권고] 우리 공통 엔진은 현장 신호를 연결 승인 후 고정했다고 가정하지 말고 다음 상태 전이를 구현한다.

~~~text
DISCOVERED -> METADATA_RESOLVED -> CHECKED -> ACTIVE
ACTIVE + SemanticsChanged/설정 변경/registry 변경
    -> SUSPENDED -> RELOAD_METADATA -> CHECKED
불충분/충돌 -> BLOCKED (solver write 금지)
~~~

저장/복원 시 mapping hash, source artifact hash, datum ID, reference signal timestamp, calibration version, conversionPolicy, semanticRevision을 보관한다. 값의 마지막 숫자만 checkpoint에 남기면 불충분하다. 실측 데이터에는 measured / simulated / derived / commanded의 구분을 추가한다. PA-DIM §8.2에서 ActualValue, SimulationValue, SimulationState를 구별하는 실제 모델이 이에 대한 좋은 선례다. https://reference.opcfoundation.org/specs/OPC-30081/full (§8.2.2–3)

## 3. 상용 시뮬레이터의 실제 검사와 한계

### 3.1 MathWorks: 온도 차이 표기 자체를 분리하되 경고가 실행을 막지는 않는다

[벤더] Simulink 도움말은 absolute 신호용 K, degC, degF, degR와 difference 신호용 deltaK, deltadegC, deltadegF, deltadegR을 분리하고 두 범주 연결 불일치를 감지한다고 설명한다. 한편 미지정 단위의 포트는 다른 지원 단위를 받을 수 있고 기본 inherit는 연결 상대의 단위를 상속한다. 진단 설정 UnitsInconsistencyMsg는 warning(기본값)과 none을 지원한다. https://www.mathworks.com/help/simulink/ug/units-in-simulink.html ; https://www.mathworks.com/help/simulink/gui/unitsinconsistencymessages.html

[벤더] MathWorks의 기존 모델 갱신 예제는 통합 규모가 클 때 자동 환산 대신 명시적인 Unit Conversion 블록을 이용해 관리할 수 있다고 설명한다. 자동 환산은 일부 정수/고정소수점, bus signal 등의 경계에서 지원되지 않는다. 이는 제품 내장 환산을 모든 경계에 일률 적용할 수 없다는 문서화된 제약이다. https://www.mathworks.com/help/simulink/ug/update-existing-models-to-use-units.html ; https://uk.mathworks.com/help/simulink/ug/convert-units.html

[벤더] Simscape의 R2026a 이후 Physical Signal Unit Propagation 문서는 affine 단위가 내부 신호에서 기본 단위로 바뀌는 과정에서 상대 온도를 degC/degF로 지정하면 잘못된 결과가 될 수 있다고 명시한다. Temperature Sensor가 Difference 모드이더라도 B 포트가 Thermal Reference에 연결되어 있다면 실질적으로 절대온도를 측정하는 예가 제시된다. B가 일반 열노드라면 delta 표기가 필요하다. https://www.mathworks.com/help/simscape/ug/physical-signal-unit-propagation.html

[유도] 예를 들어 상승폭 18 °F를 K 차이로 변환하면 10 K이다. 동일 숫자를 온도점으로 변환하면 265.372222… K가 된다. 두 숫자의 차이는 255.372222… K이다. 가산항은 실제 온도 상승이 아니다. MathWorks 문서가 제시하는 오류 유형을 NIST 식으로 독립 계산한 값이다. https://www.mathworks.com/help/simscape/ug/thermal-unit-conversions.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9

[벤더] 압력 센서의 선택 역시 실제 설정과 포트 역할을 바꾼다. Simscape Pressure Sensor (IL), R2020a 도입, pressure_measure의 difference/absolute/gauge 선택에 따라 P/Pa/Pg 출력이 바뀌며 차압은 A가 B보다 높을 때 양수이다. https://www.mathworks.com/help/simscape/ref/pressuresensoril.html

[권고] Simulink나 Simscape의 연결 성공 또는 경고 없음은 우리 엔진의 통과 조건으로 쓰지 않는다. 물리 센서의 mode enum, 연결된 reference block, 버전 및 export manifest를 확보해야 한다. 이름이 P/Pa/Pg인 포트는 역할 후보이지 단독 증거가 아니다. 물리량을 단위 문자열만으로 상속하는 편의 기능은 UI 초안까지만 허용한다.

### 3.2 Ansys Workbench: 식 계산의 온도 해석은 일반 신호 타입과 다르다

[벤더] Workbench v252 Expressions, Functions, Quantities, and Units의 온도 주의 항목은 독립 °C/°F 값은 절대 스케일로 바꾸어 계산하지만 온도와 다른 차원이 결합한 단위(온도 기울기 등)나 온도의 1차가 아닌 거듭제곱 단위는 간격으로 해석한다고 설명한다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb2_help/wb2h_expunits.html

[벤더/유도] 문서 Table 9의 예에서 10[C] × 2는 566.3 K, 다시 섭씨로 표시하면 293.15 °C이다. 10[C/m] × 50[m]는 500 K이다. 이 예는 사용자 의도에 따라 해석이 달라져야 한다는 설명이지 온도점 곱셈을 전부 금지하는 표준 규칙은 아니다. 우리 엔진의 제안은 암묵적인 해석을 하지 않고 point, interval, gradient, ratio 등의 타입을 먼저 결정하는 것이다. 같은 문서 URL: https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb2_help/wb2h_expunits.html

[권고] 열처리 모델의 입력 setpoint와 온도차 PID error를 다른 타입으로 다루고, °C 표시 값을 복사한 뒤 바로 곱/제곱하는 구성은 승인하지 않는다. 명시적 절대 K 정규화 후 물리 모델에서 정의한 식을 실행한다.

### 3.3 Fluent: 게이지압의 datum은 현장 대기와 동일하다고 가정할 수 없다

[벤더] Fluent User's Guide v252 §§9.15.1–3에서 operating pressure는 유동 영역의 절대 압력 수준에 따라 선택하는 계산 설정이며 기본값은 101325 Pa이다. 저마하 압축성 유동에서는 큰 공통 압력 성분을 빼 수치 정밀도를 개선하고, 시변 평균압에는 floating operating pressure도 고려한다. 일부 고마하 상황에서 operating pressure를 0으로 두면 게이지 수치와 절대 수치가 같다. 밀도를 상수로 가정한 경우 밀도 계산에는 operating pressure가 쓰이지 않는다고 설명한다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_op_press.html

[유도] 따라서 세 종류의 참조를 구별해야 한다.

$$
p_{\rm abs}=p_{g,\rm device}+p_{\rm ambient},\qquad
p_{\rm abs}=p_{g,\rm solver}+p_{\rm operating},
$$

$$
p_{g,\rm target}=p_{g,\rm source}+p_{\rm ref,source}-p_{\rm ref,target}.
$$

모든 p의 단위는 Pa, absolute의 기준은 진공, 장치 기준은 제조사 계약, solver 기준은 설정/시간 함수다. Δp=p_A−p_B에서 A/B 순서와 압력 종류(static/total 등)도 맞아야 한다. 출처: https://www.wika.com/en-us/lp_differential_pressure.WIKA ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_op_press.html

| 연결 사례 (합성 입력, 실측 아님) | 올바른 정규화 결과 | 잘못된 방법과 오차 |
|---|---:|---|
| Fluent gauge = 0 Pa, operating = 101325 Pa → absolute | 101325 Pa | 0 Pa 그대로: -101325 Pa |
| Fluent gauge = 0 Pa, operating = 0 Pa → absolute | 0 Pa | 101325 Pa를 자동 추가: +101325 Pa |
| Fluent gauge = 5000 Pa, operating = 200000 Pa → 현장 gauge, ambient = 98000 Pa | 107000 Pa | 5000 Pa 그대로: -102000 Pa |
| 동일 gauge -90000 Pa, 기준 95000 Pa | 5000 Pa(abs) | 표준대기를 일괄 추가하면 11325 Pa, +6325 Pa |
| operating pressure(t0)=100000 Pa, (t1)=105000 Pa, gauge=0 유지 | 절대압 100000→105000 Pa | 옛 기준 캐시 사용 시 t1에 -5000 Pa |

[유도] 위 숫자는 설정을 가정한 산술 예이며 특정 Fluent 유동 해석의 타당성이나 물리적으로 가능한 진공 상태를 검증한 결과가 아니다. 솔버의 유체 상태식·영역별 validity는 별도로 검증한다. 근거: 위 두 벤더 문서.

## 4. 실제 계측기와 공정 데이터에서 발견되는 조건 의존성

### 4.1 WIKA의 현장 오차 경고: 대기 영점을 잘못 쓰는 영향은 센서 소수점 오차와 다르다

[벤더] WIKA 웹 기술 안내는 절대압이 이상적 진공을, 게이지압이 주변 대기를, 차압이 두 압력의 차이를 기준으로 한다고 설명한다. 게이지 센서를 절대압 용도로 잘못 선택할 경우 날씨 때문에 ±30 mbar, 해발 0→2000 m 같은 위치 변경에서는 최대 200 mbar의 추가 오차를 고려하라고 설명한다. 이 수치는 WIKA가 제시한 상황 예시이며 모든 날씨/설치에서의 보장 범위나 확률 분포가 아니다. https://www.wika.com/en-us/lp_differential_pressure.WIKA

[유도] NIST 환산 1 mbar = 100 Pa로부터 ±3000 Pa 및 최대 20000 Pa이다. 진공 목표의 실제 허용공차가 이보다 작은지 여부는 우리 모델별 사전 판정 계약으로 정해야 한다(보편 허용공차 not found). https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions

[권고] gauge+ambient 경로에는 reference 압력의 sensor ID, 위치, 시간, 교정 유효성과 불확실성을 함께 둔다. 만약 표준대기를 시나리오 가정으로 사용한다면 scenario_assumption으로 명시하고 현장 측정이라고 표시하지 않는다. sealed-gauge 모델의 공통 영점값, 압력차 신호의 모든 장치별 허용 기준 범위: not found. 실제 장치별 매뉴얼을 요구한다.

### 4.2 MKS 실제 장치: 풀스케일·설정값 범위·출력 형태가 의미 검사의 일부다

[벤더] MKS 141AA-00001AB 절대 진공 압력 스위치와 141AA-01000AB 동일 계열은 설정점 비교 결과를 릴레이로 전달하는 제품이다. 두 제품의 공개 명세 중 다음을 확인했다. 1000 Torr 모델은 검색 인덱스에 기술 명세가 나타났지만 직접 열기 캐시 오류가 있어 1 Torr 모델을 우선 검증 대상으로 삼는다.

| 필드 | 141AA-00001AB (직접 열어 확인) | 141AA-01000AB (검색 결과 확인) | 원문 |
|---|---|---|---|
| 측정 기준 | absolute | absolute | https://www.mks.com/p/141AA-00001AB ; https://www.mks.com/p/141AA-01000AB |
| full scale | 1 Torr | 1000 Torr | 위 제품별 Technical Specs |
| setpoint range | 0.002–1 Torr | 2–1000 Torr | 위 제품별 Technical Specs |
| 정확도 표시 | ±0.5% of range, 온도 계수 별도 | 동일 표시 | 위 제품별 Technical Specs |
| zero temperature coefficient | ±0.04% FS/°C | 동일 표시 | 위 제품별 Technical Specs |
| span temperature coefficient | ±0.06% setpoint/°C | 동일 표시 | 위 제품별 Technical Specs |
| 운용 온도 | 0–50 °C | 0–50 °C | 위 제품별 Technical Specs |
| 응답 | 0→FS에서 20 ms 미만 | 동일 표시 | 위 제품별 Technical Specs |
| 출력/역할 | 설정점 아래에서 동작하는 릴레이 | 동일 표시 | 위 제품별 Technical Specs |

출처 전체: https://www.mks.com/p/141AA-00001AB ; https://www.mks.com/p/141AA-01000AB . 1 Torr 모델에 대해 문서가 명시한 0.5% of range를 FS의 0.5%로 해석한 예시를 다음과 같이 산출한다. 제조사 시험성적서의 독립 실측 불확실도와 같다는 뜻은 아니다.

$$
e_{FS}=(0.5/100)FS=0.005\ {\rm Torr}\approx0.666612\ {\rm Pa}.
$$

$$
k_0=(0.04/100)FS=0.0004\ {\rm Torr/K}\approx0.053329\ {\rm Pa/K}.
$$

$$
k_s=(0.06/100)p_{\rm set}=0.0006p_{\rm set}/{\rm K}.
$$

FS는 full scale, p_set은 설정점 압력. 온도차에서 1 °C = 1 K이므로 계수 분모는 K로 쓸 수 있다. NIST OWM 1 Torr=133.3224 Pa(표시 정밀도)를 사용. 1 Torr 모델의 setpoint 범위는 약 0.2666448–133.3224 Pa. https://www.mks.com/p/141AA-00001AB ; https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions

[권고] 온도 계수의 기준 교정 온도, 확률 분포, 공분산, 실제 독립 검증 수치는 not found. 온도 계수와 정확도 한계를 임의의 가우시안 표준편차로 환산하지 않는다. 1 Torr 스위치의 0.001 Torr setpoint 요청은 장치 설정 범위 밖이므로 차단한다. 반면 범위 밖 압력을 모델이 예측했다는 이유로 모든 압력 계산을 중단하는 것은 별개 문제이며 그 장치가 설정점 검증을 할 수 없음을 표시한다. 스위치 출력 boolean/enum을 Pa 연속값에 연결하는 것은 단위 체크 전에 signal kind 오류로 차단한다.

[권고] 여기서 중요한 것은 포트 signature를 장치 데이터시트의 행과 연결하는 것이다. 같은 외형·같은 Torr라도 continuous transducer와 threshold switch의 기능은 다르다. 모델 ID와 제조사 명세 버전, output kind, scale, datum, 설정값 범위와 실제 측정 가능한 범위를 분리한다.

### 4.3 실제 체적유량과 정규화 체적유량: 같은 차원, 다른 기준 상태

[표준] PA-DIM §8.7 MassFlowRateVariableType, §8.8 ActualVolumeFlowRateVariableType, §8.9 NormalizedVolumeFlowRateVariableType은 IEC 61987 사전의 ABB290#005, ABB291#005, ABB292#005를 각각 참조한다. 실제 체적과 기준 조건으로 환산한 체적의 종류를 별도로 만든다. 같은 m³/s여도 구별해야 한다. https://reference.opcfoundation.org/specs/OPC-30081/8

[계량기관] NIST OWM은 atm을 포함하는 gas flow 단위 표의 가정을 이상기체, 101325 Pa, 0 °C라고 밝히고, sccm 표기가 다른 온도를 가정할 수 있음을 경고한다. https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions

[벤더] MKS의 Gas Correction Factors 자료는 760 mmHg 및 0 °C를 기준 조건으로 명시한다. 반면 MKS의 일반 Mass Flow Technology 기술 설명은 STP의 일반적 예로 100 kPa, 273.15 K를 쓴다. 이는 문서의 일반 정의와 개별 장비의 설정/교정 조건을 혼동해서는 안 됨을 보여 준다. 어느 제품이 실제로 특정 조건으로 설정되었는지는 개별 교정서 없이는 not found. https://www.mks.com/n/gas-correction-factors-for-thermal-based-mass-flow-controllers ; https://s1.mks.com/mass-flow-technology-technote

[유도] 이상기체 범위에서 물질량 유량 및 기준 변경은

$$
\dot n=\frac{p_{\rm abs} Q}{R T_{\rm abs}},\qquad
Q_B=Q_A\frac{p_A}{p_B}\frac{T_B}{T_A},
$$

$$
\dot m=M_{\rm mol}\dot n
$$

이다. Q는 m³/s, p는 Pa(abs), T는 K, R은 J/(mol K), 몰질량 M_mol은 kg/mol, n-dot은 mol/s, m-dot은 kg/s. 두 Q는 같은 가스 몰유량 및 같은 조성의 표현이다. 기체 비이상성, 습윤/건조 기준 변화, 반응·혼합에 의한 몰수 변화에는 추가 물리 모델이 필요하며 위 식만 전이하지 않는다. 보편 유효 온도·압력 한계 및 가스별 보정계수 범위는 not found. 출처: https://s1.mks.com/mass-flow-technology-technote ; https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions

[유도] 1000 sccm(101325 Pa, 273.15 K)과 같은 몰유량을 100000 Pa, 273.15 K 기준의 cm³/min으로 표현하면 1013.25이다. 두 기준을 같은 이름이라는 이유로 동일시하면 1.325%의 표현 차이가 있다(분모 1000). 101325 Pa, 293.15 K 기준으로 바꾸면 1000×293.15/273.15≈1073.21984이다. 이는 기준 변경만의 영향이며 장치 오차가 아니다. NIST의 위 조건 및 MKS의 공개 기준 사례를 바탕으로 유도한 합성 예이다.

[표준] 반도체용 디지털 MFC의 가스 코드에 관한 SEMI E52는 공식 페이지상 2014년 7월 철회되고 AUX030으로 대체됐다. 그러므로 오래된 매뉴얼의 코드 표가 존재하더라도 최신 표준이라고 표기하지 않는다. https://store-us.semi.org/products/e05200-semi-e52-practice-for-referencing-gases-gas-mixtures-and-vaporizable-materials-used-in-digital-mass-flow-controllers

[권고] 표면 반응/흡착 및 진공/건조 가스 supply 연결에서 speciesId, mixture composition, actual/normalized, p_ref, T_ref, humidity basis, calibrationGas를 구분한다. 단순 sccm→m³/s 환산은 동일 기준 체적 표현에만 허가하고 actual volume 변환은 상태 입력이 명시된 별도 adapter로 둔다. 공급의 시간 변화와 결합할 경우 reference revision 및 시각을 검사한다.

### 4.4 토크와 에너지: 같은 N·m이라고 해도 측정/포트가 다르다

[벤더] Simscape Torque Sensor (AB), R2026a, 각도 기반 회전계의 두 conserving port B/F와 토크 출력 t(N·m)를 정의하며 through 변수이므로 센서를 직렬로 배치하도록 설명한다. 토크 부호와 연결 역할이 실제 모델 계약의 일부이다. https://in.mathworks.com/help/simscape/ref/torquesensorab.html

[가이드] FMI 구현 지침 §4.1.1도 Energy/Torque의 동일 BaseUnit 문제가 단위 검사만으로 해결되지 않는다고 명시한다. https://modelica.github.io/fmi-guides/main/fmi-guide/

[유도] 고정축에서 기계적 일 W[J]는 토크 τ[N·m]를 각도 θ[rad]에 대해 적분한 값이다. 동력 P[W]는 각속도 ω[rad/s]와 토크의 곱이다.

$$
W=\int_{\theta_0}^{\theta_1}\tau(\theta)\,d\theta,\qquad
P=\tau\omega,\qquad W=\int_{t_0}^{t_1}P(t)\,dt.
$$

상수 토크 10 N·m가 동일 방향으로 0.5 rad 회전하면 5 J, 각 변위 0이면 0 J. 10 N·m의 값을 J로 그대로 보내는 것은 물리 모델이 아니라 종류 오류다. 이 계산은 역학 정의에 따른 유도이며 벤더에서 측정된 실험값이 아니다. 출처: https://www.iso.org/standard/64975.html (역학 양의 범위; 상세 조항은 미확보) ; https://in.mathworks.com/help/simscape/ref/torquesensorab.html ; https://modelica.github.io/fmi-guides/main/fmi-guide/ . 필요시 기존 보고서의 공개 QUDT Torque/Energy 레코드를 사용: https://qudt.org/vocab/quantitykind/Torque.html ; https://qudt.org/vocab/quantitykind/Energy

[권고] 토크 타입은 축과 부호, 에너지 타입은 누적/순간 상태 및 기준, 동력 타입은 W와 순간/평균 시간창을 갖는다. 서로 다른 물리량 간에는 별도 physical adapter를 등록하고 그 입력이 모두 있을 때만 연결을 허용한다.

## 5. 필수 시드 확인과 변환표 이전 조건

### 5.1 QUDT: 산업 단위 ID와 연결되는 공통 사전, 그러나 제품별 의미는 별도

[관측] 의뢰의 QUDT 시드 URL에서 QUDT Schema 3.1.11, modified 2026-02-19, creator Ralph Hodgson을 직접 확인했다. hasQuantityKind, hasDimensionVector, isDeltaQuantity, hasReferenceQuantityKind 같은 표현을 제공한다. https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html . 한편 공개 GaugePressure 레코드는 확인 시 3.5.3 vocabulary를 가리킨다. 이는 고정 스키마 3.1.11과 다른 버전이므로 자동으로 섞지 않는다. https://qudt.org/vocab/quantitykind/GaugePressure.html

[표준] OPC UA Part 8 §6.3에서 QUDT를 외부 syntax reference로 명시하므로 산업 측정 노드의 수량 의미를 QUDT와 연결하는 공식적인 접점이 있다. 이는 OPC UA의 모든 제품이 QUDT 매핑을 구현한다는 뜻은 아니다. https://reference.opcfoundation.org/specs/OPC-10000-8/6.3

[권고] 다음 3층을 둔다.

- 표준사전 층: pinned QUDT release, 원본 IEC CDD/UNCEFACT ID, 단위체계와 차원. vocabulary에서 단위의 적용 가능 물리량 목록을 포트의 실제 quantity로 오인하지 않는다.
- 장치/모델 층: vendor/model/revision, variable ID, measurement type, reference source, actual/display unit, valueRole, calibration, conversionPolicy.
- 실행 층: 승인된 mapping 및 변환 플랜, 버전과 해시, 적용한 기준 상태 값·시각, 연결 승인 증거.

QUDT 자체는 이 모든 제품별 메타데이터가 채워졌음을 보장하지 않는다. 실제 현장 전체 태그에 대한 의미 매핑 자동화율 및 사람 검토 시간: not found.

### 5.2 NIST SP 811 및 OWM 표: 상수와 문맥 의존적인 계수 구분

[계량기관] Ambler Thompson·Barry N. Taylor, NIST SP 811(2008), Appendix B.9의 Temperature 및 Temperature Interval 항목을 직접 확인했다. B.9는 온도점의 affine 식과 간격 배율을 분리한다. 별도 OWM 압력·가스유량 표는 2025-07-28 갱신됐다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions

내부 정규화: x_SI=A_u x_u+B_u, 역변환 x_u=(x_SI−B_u)/A_u. A_u 단위는 SI 단위/입력 단위, B_u는 SI 단위이다. 아래 값은 정의 또는 공개 표의 표시값이지 표본 추정으로 얻은 범위가 아니다.

| 대상 | A_u | B_u | 적용 한계 및 원문 |
|---|---:|---:|---|
| °C point→K | 1 | 273.15 K | 상태점, https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| °F point→K | 5/9 | 459.67×5/9 K | 상태점, 같은 B.9 URL |
| °C interval→K | 1 | 0 K | 간격만, 같은 B.9 URL |
| °F interval→K | 5/9 | 0 K | 간격만; B.9 표시값 0.5555556은 반올림, 같은 B.9 URL |
| mbar→Pa | 100 | 0 Pa | 같은 종류·datum, https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions |
| Torr→Pa | 133.3224 | 0 Pa | 해당 표 정밀도, 같은 OWM URL |
| psi→Pa | 6894.757 | 0 Pa | 해당 표 정밀도, 같은 OWM URL |
| atm→Pa | 101325 | 0 Pa | 단위의 정의, 실제 대기압 값 아님, 같은 OWM URL |
| inHg→Pa | 3386.389 (OWM 표) | 0 Pa | B.9의 온도/관용 정의별 행과 구별; 위 B.9 및 OWM URL |

[권고] table transfer 조건:

| 확인할 것 | 조건 충족 시 | 조건 불충족 시 |
|---|---|---|
| 물리량 종류/역할 | 등록된 동치 관계, 동일 point/interval 등 | REJECT 또는 물리 adapter |
| 단위 정의 | 출처의 단위 정의·릴리스·조건·정밀도가 동일 | BLOCK_UNKNOWN |
| 압력 datum | 동일 reference ID 또는 명시적 re-reference 모델 | 직접 변환 금지 |
| 표준 유량 | 같은 p_ref, T_ref, 조성/습윤 기준 | reference-state adapter |
| 센서 교정 | 장치별 보정식·범위·시각 조건을 만족 | 실측 검증 제외/불확실 판정 |
| 환산 책임 | 한 경계에서 딱 한 번 변환하고 역변환 정의됨 | double conversion 또는 무변환 차단 |
| 제한 정책 | 공급자의 conversion policy 허용 | 변환 금지 |

위 표는 NIST와 OPC 및 벤더 사례에서 도출한 사내 규칙이다. 압력의 101325 Pa 단위 정의를 gauge→absolute의 상수로 보편 이전하는 것은 금지한다. B.9 및 OWM 위 URL, https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_op_press.html

### 5.3 FMI: 구현 지침의 관용적 수입과 우리 엔진의 엄격한 연결은 양립한다

[가이드] Modelica Association Project FMI와 prostep ivip SmartSE의 FMI 3.0 Implementers' Guide(2026-02-25 확인본) §4.1은 수출자가 가능한 물리 단위 정보를 생성하고 수입자는 단위를 검사 및 선택적으로 변환하며 잘못된 FMU 메타데이터가 있어 FMU 수정이 어려운 경우 사용자의 override를 지원하라고 권고한다. §4.1.1은 한 쪽 또는 양쪽 BaseUnit이 없으면 값의 동일 연결식을 허용하는 지침도 제공한다. 이 문서는 비규범적 산업 지침이다. https://modelica.github.io/fmi-guides/main/fmi-guide/

[권고] 가져오기와 자동 실행을 분리하면 상호운용성과 의미 안전을 양립시킬 수 있다. 잘못된 FMU를 검사 대상으로 가져오고 수정 제안을 표시하는 것은 허용하되, 자동 연결·실행에는 승인된 보정 계약이 필요하다. 기존 정보가 없는 FMU를 자동으로 dimensionless/identity 처리하지 않는다.

FMI 3.0.2 및 구현 지침 기준으로 canonical 변환은 다음과 같이 정규화한다.

$$
x_{\rm SI}=f\,x+\begin{cases}0 & relativeQuantity=true\\o & relativeQuantity=false.\end{cases}
$$

f는 정준 단위/원래 단위, o는 정준 단위. FMI displayUnit은 원시 API 값의 unit와 구분한다. absolute/relative 간 변환을 이 식의 서로 다른 offset 적용만으로 허가하지 않는다. 같은 차원·역할에서만 변환하며, gauge datum 및 torque kind 등은 별도의 승인된 metadata mapping이 필요하다. 출처: https://fmi-standard.org/docs/3.0.2/ ; https://modelica.github.io/fmi-guides/main/fmi-guide/ (§4.1)

[권고] override에는 원래 선언, 새 선언, 변경 이유, 데이터시트 URL/교정 기록, 승인자, FMU hash, 적용 범위, fixture 결과와 만료 조건을 적는다. override를 원본 정보 삭제나 오류 무시로 구현하지 않는다. 공급자의 경고·수입 허용 기준과 우리 엔진의 실행 승인 기준을 독립적으로 기록한다.

## 6. 공개 상호운용 사례와 conformance: 실제 데이터로 무엇까지 말할 수 있는가

### 6.1 FMI Cross-Check의 동일 예제, 서로 다른 벤더 참조 파일

[관측] 요청의 저장소를 열어 2022-02-10 archive 상태를 확인했다. GitHub 플러그인으로 fmus/2.0/cs/linux64 tree를 조사하고 JModelica.org 1.15 및 MapleSim 2021.2 ControlledTemperature의 설명, 옵션 및 CSV 처음 5행을 읽었다. 이 보고서에서는 FMU 바이너리의 modelDescription.xml을 추출하거나 실제 실행하지 않았다. https://github.com/modelica/fmi-cross-check

| 내용 | JModelica.org 1.15 | MapleSim 2021.2 |
|---|---|---|
| 생성 도구/대상 | MSL ControlledTemperature, gcc 4.7.2 64-bit, linux64 | FMI test suite ControlledTemperature, FMI 2.0 CS, linux64, gcc |
| 옵션 | StartTime=0, StopTime=10 s, StepSize=0.01 s, RelTol=0.0001 | StartTime=0, StopTime=10 s, StepSize=0.001 s, RelTol=0 |
| CSV columns | time, TAmb, TDif, heatCapacitor.T, TRes | time, outputs[1], outputs[2] |
| t=0 | TAmb=293.15, TDif=2.0, TRes=293.15 | outputs[1]=25, outputs[2]=20 |
| t≈0.02 s | TRes=293.34966824 | outputs[2]=20.1997353497 |
| t≈0.04 s | TRes=293.548839967 | outputs[2]=20.3989155473 |

원문 URL (실제 공개 파일):

- https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/JModelica.org/1.15/ControlledTemperature/ReadMe.txt
- https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/JModelica.org/1.15/ControlledTemperature/ControlledTemperature_ref.opt
- https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/JModelica.org/1.15/ControlledTemperature/ControlledTemperature_ref.csv
- https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/MapleSim/2021.2/ControlledTemperature/ReadMe.md
- https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/MapleSim/2021.2/ControlledTemperature/ControlledTemperature_ref.opt
- https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/MapleSim/2021.2/ControlledTemperature/ControlledTemperature_ref.csv

[벤더/표준 라이브러리] Modelica Standard Library 3.2.3 공식 예제 설명은 TAmb=293.15 K, TDif=2 K(TemperatureDifference), TRes=Temperature(K), 목표 온도 25 °C에서 2–8초 사이 50 °C로 증가, 전체 10초를 제시한다. 최신 계열 OpenModelica 생성 문서도 같은 종류 선언을 보여 준다. https://doc.modelica.org/Modelica%203.2.3/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Examples.ControlledTemperature.html ; https://build.openmodelica.org/Documentation/Modelica.Thermal.HeatTransfer.Examples.ControlledTemperature.html

[유도, 조건부] MapleSim outputs[2]가 절대 섭씨 상태이며 JModelica TRes와 동일 변수라는 가정을 세우면 t=0에서는 20+273.15=293.15 K, t=0.02에서 293.3497353497 K, JModelica와의 차는 약 +0.0000671097 K이다. t=0.04에서는 293.5489155473 K, 차 약 +0.0000755803 K. 이는 샘플 CSV에서 온도 스케일 차이가 있을 가능성을 보이는 조건부 산술이지 unit metadata가 확인된 결과가 아니다. 두 exporter의 variable mapping과 단위, 모델 revision, 정확한 시각·보간 및 solver tolerance가 확인되지 않아 합격이나 결함으로 판정할 수 없다. 위 CSV/옵션과 NIST B.9 출처: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9

[관측] 같은 저장소에서 MapleSim 2015.1/ControlledTemperature에는 빈 notCompliantWithLatestRules 표시 파일이 있다. 이는 해당 제출에 표시가 존재한다는 사실만 의미하며 온도 의미 오류의 증거는 아니다. 원인: not found. https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/MapleSim/2015.1/ControlledTemperature/notCompliantWithLatestRules

[권고] 두 벤더 CSV를 바로 숫자 비교하지 말고 먼저 TRes↔outputs[2] 관계를 producer metadata로 확정한다. 특히 TAmb와 TDif가 모두 K 차원을 가졌다는 점을 이용해 서로 연결하면 반드시 실패하는 음성 그래프를 만든다. 기존 공개 파일이 그 음성 그래프를 이미 시험했다는 근거는 not found.

### 6.2 현재 가이드와 OPC 인증은 프로파일 단위이지 우리 의미 시험의 보증이 아니다

[가이드] 2026-02-25 FMI Implementers' Guide §2.4는 Cross-Check archive가 더 이상 사용되지 않고 FMI tools 페이지의 compatibility information으로 대체되었다고 설명한다. 서로 다른 측면을 확인하는 여러 validation 도구 사용도 권고한다. https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://fmi-standard.org/tools/ ; https://fmi-standard.org/validation/

[표준] OPC UA Part 7 §4.2는 ConformanceUnit을 시험 가능한 기능 묶음으로 정의한다. Part 8에는 Data Access Quantities Base, Data Access Alternative Units, Data Access Quantity Syntax Reference 등의 conformance unit 표지가 있고 PA-DIM에도 PressureMeasurementVariable 등 구별된 단위가 있다. 전체 프로파일을 구현한 장비라는 사실과 모든 도메인 의미가 명시됐다는 주장은 구별된다. https://reference.opcfoundation.org/specs/OPC-10000-7/4.2 ; https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://reference.opcfoundation.org/specs/OPC-30081/full

[가이드] OPC Foundation UA Modelling Best Practices §12는 모델 내용과 모델 동작을 각각 시험 가능한 단위로 만드는 접근을 설명한다. 공식 UA Compliance Test Tool은 클라이언트/서버 적합성 시험을 지원하지만 기업 회원 전용 배포 및 비회원 서비스로 제한된다. 이 조사에서 CTT의 개별 테스트 코드와 실제 결과는 확보하지 않았다. https://reference.opcfoundation.org/specs/OPC-11030/12 ; https://opcfoundation.org/developer-tools/certification-test-tools/opc-ua-compliance-test-tool-uactt/

| 확인된 사실/보고 | 범위 | 아직 입증되지 않은 것 |
|---|---|---|
| Simscape 공식 문서가 상대온도의 잘못된 affine 처리 예를 설명 | 오류 가능 조건과 모드 | 현장에서의 발생 건수/고장률: not found |
| WIKA가 잘못 선택한 기준압의 추가 오차를 정량 예시 | 특정 상황의 규모 | 고객 사고 원인 조사·분포: not found |
| FMI archive에 동일 온도 예제의 다른 CSV와 오래된 규칙 비준수 표지 존재 | 제출 자료 관측 | 벤더의 실제 의미 오접속 및 책임: not found |
| FMI·OPC가 기능별 시험/호환성 보고 체계를 제공 | 지원 기능과 실행/모델 적합성 시험 | absolute/gauge, torque/energy의 전체 음성 커버리지와 최신 importer별 합격률: not found |

출처: https://www.mathworks.com/help/simscape/ug/physical-signal-unit-propagation.html ; https://www.wika.com/en-us/lp_differential_pressure.WIKA ; https://github.com/modelica/fmi-cross-check ; https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://reference.opcfoundation.org/specs/OPC-10000-7/4.2

## 7. 우리 엔진에 추가할 typed compatibility predicate — 실무적 승인 계약

[권고] 선행 보고서의 quantity kind/role/reference 검사에 **conversion policy, producer capability, semantic revision, calibration/use context**를 추가한다. 표준의 의무라고 주장하지 않고 공통 엔진의 사내 계약으로 제안한다.

포트 p의 메타데이터를

$$
C(p)=(k,D,u,r,R,s,m,c,v,h)
$$

로 정의한다. k=kind ID, D=차원 벡터, u=실제 수치 단위 ID, r=point/interval/reference-relative/ordinary/boolean 등 값의 역할, R=datum(기준 위치/포트/시간 및 기준 상태 공급자), s=signal/physical port 역할과 shape, m=medium/species/basis, c=conversion policy 및 장치 domain/capability, v=semantic revision, h=근거·registry·artifact hash이다.

두 포트 S와 T의 직접 연결 허용 조건:

$$
\begin{aligned}
Allow(S,T)={}&Known(C_S,C_T)\land Fresh(v_S,v_T)\\
&\land D_S=D_T\land EqKind(k_S,k_T)\\
&\land EqRole(r_S,r_T)\land EqDatum(R_S,R_T)\\
&\land Compatible(s_S,s_T,m_S,m_T)\\
&\land Permitted(c_S,c_T,u_S,u_T)\\
&\land ValidTransform(u_S,u_T,r_S)\land DomainOK.
\end{aligned}
$$

각 술어의 값은 Boolean이며 unknown은 false로 처리한다. EqKind는 승인된 동치/구체적 방향성 규칙만 참; 상위 종류가 같다는 이유로 참이 되지 않는다. EqDatum은 물리적으로 필요한 경우 동일 기준이라는 증거를 요구한다. DomainOK은 연결 시 알고 있는 정적 범위를 검사하고, 런타임 값 및 동적 reference의 domain은 각 step 이전에 검증한다. 단위가 같더라도 Permitted와 나머지 술어를 생략하지 않는다.

직접 허용이 아닌 경우, 별도 adapter A의 입력 계약과 출력 계약을 각각 위 술어로 검증한다. GaugeToAbsolute, AbsoluteToGauge, ReferenceVolumeToActualVolume, RotationalWork 등이 이에 해당하며 실제 reference/회전각/온도/압력을 입력받는다. 임의 텍스트 수식으로 kind 변경을 허용하지 않는다.

~~~text
compile edge(source, sink):
  resolve producer metadata + registry + effective units
  if missing or conflict: BLOCK_UNKNOWN
  if type/shape/kind/role/reference mismatch: REJECT or require named adapter
  if conversion requested and policy forbids: REJECT
  if no approved transform or domain invalid: REJECT
  otherwise create immutable plan (identity or one explicit transform)
  commit graph only after all edges and adapters validate

on sample/change/restore:
  if semantic revision changed or reference stale:
      invalidate plan; quarantine data; revalidate
  if any value/adapter domain invalid: block writes to solver
  else execute the already-approved plan exactly once
~~~

이 알고리즘은 OPC 10000-8의 conversion limits/semantic change, FMI 구현 가이드의 unit metadata/override, Simscape 센서 모드, Fluent operating pressure의 직접적 조합이다. https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://www.mathworks.com/help/simscape/ref/pressuresensoril.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_op_press.html

[권고] 참조압의 불확실성을 별도 관리한다. p_abs=p_g+p_ref라면 선형 결합에서

$$
u_c^2(p_{\rm abs})=u^2(p_g)+u^2(p_{\rm ref})+2\operatorname{cov}(p_g,p_{\rm ref}).
$$

u는 표준불확실성(Pa), 공분산은 Pa²이다. 이는 분산 합 공식의 수학적 유도이며 두 오차 독립성은 자동 가정하지 않는다. WIKA가 제시한 오사용 오차 규모나 MKS 최대 허용오차를 곧바로 u로 간주하지 않는다. 실제 참조 센서 교정기록의 공분산과 적용 조건: not found. 의미가 맞다는 확인과 수치 불확실성 평가를 별도의 게이트로 둔다. 근거: https://www.wika.com/en-us/lp_differential_pressure.WIKA ; https://www.mks.com/p/141AA-00001AB

## 8. 실무 중심 양성·음성 fixture (추가분)

아래 fixture는 실제 공개 문서/CSV를 원천으로 삼아 만든 **새로운 시험 명세와 독립 기대값**이다. 실행 결과가 아니며 저장소에 코드나 별도 fixture 파일을 추가하지 않는다. 각 입력에 완전한 PortContract, source version, semantic revision과 해시를 채우는 작업은 구현 단계에서 필요하다. 기존 일반 보고서의 기초 변환 케이스에 벤더·프로파일·계측·상태변경 케이스를 더한다.

### 8.1 온도 affine/offset 및 실제 신호 모드

| ID | 입력과 타깃 계약 | 기대 결과 | 근거 |
|---|---|---|---|
| V-T01 + | Simscape 18 deltadegF interval→deltaK | 10 K | https://www.mathworks.com/help/simscape/ug/thermal-unit-conversions.html |
| V-T02 + | 18 degF point→K point | 265.372222… K | https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| V-T03 - | 18 deltadegF→K point | E_ROLE; 수치 변환 미호출 | https://www.mathworks.com/help/simulink/ug/units-in-simulink.html |
| V-T04 - | 온도센서 Difference 모드, B가 일반 열노드, source는 degC point라고 선언 | E_METADATA_CONFLICT | https://www.mathworks.com/help/simscape/ug/physical-signal-unit-propagation.html |
| V-T05 + | 동일 Difference 모드지만 B=확인된 Thermal Reference, 20 °C point | 293.15 K; 명시적 모드 mapping 근거 기록 | https://www.mathworks.com/help/simscape/ug/physical-signal-unit-propagation.html |
| V-T06 - | 수입 포트 inherit/empty, sink K | E_METADATA_MISSING, 단위 상속으로 의미 추정 금지 | https://www.mathworks.com/help/simulink/ug/units-in-simulink.html |
| V-T07 - | producer UnitsInconsistencyMsg=none, interval→point | 경고 여부와 무관하게 E_ROLE | https://www.mathworks.com/help/simulink/gui/unitsinconsistencymessages.html |
| V-T08 + | OPC tuple (-32,5,9,273.15), °F point 32→K | 273.15 K, 역변환 32 °F | https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| V-T09 - | tuple V-T08을 interval 18 °F에 재사용 | E_TRANSFORM_ROLE 또는 독립 oracle 불합격(10 K 기대) | 같은 NIST B.9/OPC URL |
| V-T10 - | 같은 kind/unit이지만 °C→K 변환을 FMI importer와 공통 엔진에서 모두 수행 | E_CONVERSION_OWNERSHIP, 20→293.15→566.3 K의 이중 오프셋 금지 | https://modelica.github.io/fmi-guides/main/fmi-guide/ |
| V-T11 + | Workbench gradient 10 K/m × 길이 50 m를 차이 연산 모델에 입력 | 500 K interval | https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb2_help/wb2h_expunits.html |
| V-T12 - | 위 gradient 결과를 절대온도 포트에 무어댑터 연결 | E_ROLE | 같은 Workbench URL |

### 8.2 압력 기준, 가스 유량, 계측 종류와 유효 범위

| ID | 입력과 타깃 계약 | 기대 결과 | 근거 |
|---|---|---|---|
| V-P01 + | Fluent 0 Pa(g), operating 101325 Pa, explicit GaugeToAbs | 101325 Pa(abs) | https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_op_press.html |
| V-P02 + | Fluent 0 Pa(g), operating 0 Pa, explicit adapter | 0 Pa(abs); 단위식 시험만 | 같은 Fluent URL |
| V-P03 - | Fluent g=0 Pa, operating 미상, target absolute | E_REFERENCE_REQUIRED | 같은 Fluent URL |
| V-P04 + | solver g=5000, p_op=200000, ambient=98000 Pa → device gauge | 107000 Pa | 같은 Fluent URL; https://www.wika.com/en-us/lp_differential_pressure.WIKA |
| V-P05 - | V-P04에서 solver gauge를 device gauge로 identity 연결 | E_REFERENCE_MISMATCH | 같은 두 URL |
| V-P06 + | p_op 100000→105000 Pa, g=0, 같은 시간의 reference 입력 | abs 100000→105000 Pa | 같은 Fluent URL |
| V-P07 - | V-P06 restore 후 old reference revision만 사용 | E_STALE_REFERENCE / E_REPLAY_METADATA | 같은 Fluent URL |
| V-P08 + | 차압 센서 A=110 kPa(abs), B=100 kPa(abs), p_A−p_B | 10 kPa | https://www.mathworks.com/help/simscape/ref/pressuresensoril.html |
| V-P09 - | Simscape pressure_measure=difference, 직접 절대압 target | E_ROLE | 같은 Simscape URL |
| V-P10 + | 1 Torr(abs) 설정점, 141AA-00001AB, 승인된 device profile | 약 133.3224 Pa(abs), 범위 내 | https://www.mks.com/p/141AA-00001AB ; https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions |
| V-P11 - | 같은 모델 0.001 Torr setpoint 요청 | E_DEVICE_SETPOINT_RANGE | https://www.mks.com/p/141AA-00001AB |
| V-P12 - | 동일 모델의 relay output을 Pa 연속 압력 sink에 연결 | E_SIGNAL_KIND | 같은 MKS URL |
| V-P13 - | 141AA-00001AB 명세상 운용 온도 51 °C에서 정상 정확도를 보장했다고 처리 | E_DEVICE_DOMAIN (측정 검증 보류) | 같은 MKS URL |
| V-G01 + | 기준 p,T, gas 동일한 1000 sccm→slm | 1 slm | https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions |
| V-G02 + | 1000 cm³/min, 101325 Pa/273.15 K → 100000 Pa/273.15 K 명시 adapter | 1013.25 cm³/min | 같은 NIST URL; https://s1.mks.com/mass-flow-technology-technote |
| V-G03 - | V-G02를 기준 없는 sccm→sccm identity 처리 | E_REFERENCE_MISMATCH | 같은 NIST URL |
| V-G04 - | normalized volume flow→actual volume flow, T/p 없음 | E_REFERENCE_REQUIRED | https://reference.opcfoundation.org/specs/OPC-30081/8 |
| V-G05 - | 같은 sccm이지만 서로 다른 가스/교정 가스 정보가 충돌 | E_MEDIUM / 검토 필요 | https://www.mks.com/n/gas-correction-factors-for-thermal-based-mass-flow-controllers |

표의 '같은 URL'은 해당 문장 바로 앞에서 명시한 원문을 가리킨다. 수치 입력은 합성 시험 입력이며 제조사 제품을 실제로 작동시킨 결과가 아니다.

### 8.3 종류, conversion policy, 상태 변경

| ID | 시험 | 기대 결과 | 근거 |
|---|---|---|---|
| V-K01 + | 동일 축 torque 2 kN·m→N·m | 2000 N·m | https://in.mathworks.com/help/simscape/ref/torquesensorab.html |
| V-K02 - | torque 10 N·m→energy J | E_KIND | https://modelica.github.io/fmi-guides/main/fmi-guide/ |
| V-K03 - | energy 10 J→torque N·m | E_KIND | 같은 FMI Guide URL |
| V-K04 + | explicit RotationalWork, constant torque 10 N·m, 동일 축 0.5 rad | 5 J | https://www.iso.org/standard/64975.html ; 위 Torque Sensor URL |
| V-K05 + | 같은 토크, 각변위 0 | 0 J | 같은 역학 근거 |
| V-K06 - | 축 A torque→축 B torque, frame mapping 없음 | E_FRAME | 위 Torque Sensor URL |
| V-C01 - | OPC ConversionLimit=0, °C point→K point 환산 요청 | E_CONVERSION_FORBIDDEN | https://reference.opcfoundation.org/specs/OPC-10000-8/full |
| V-C02 + | LIMITED=1, 등록된 °C→K AlternativeUnit, point 역할 확인 | 승인된 식으로만 변환 | 같은 OPC URL |
| V-C03 - | LIMITED=1, 서버의 명시 변환과 domain 검토 모두 없음 | E_CONVERSION_NOT_APPROVED | 같은 OPC URL |
| V-C04 - | UNLIMITED=2, torque→energy | E_KIND | 같은 OPC URL 및 https://modelica.github.io/fmi-guides/main/fmi-guide/ |
| V-C05 - | 같은 unitId 정수, namespace 서로 다르고 매핑 없음 | E_UNIT_ID_UNKNOWN | https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4 |
| V-C06 - | a,b,c,d 중 Divisor=0, 또는 NaN | E_INVALID_TRANSFORM | https://reference.opcfoundation.org/specs/OPC-10000-8/full |
| V-C07 - | 양방향 변환이 일치하지 않음 | E_INVERSE_CHECK | 같은 OPC URL |
| V-C08 - | SemanticsChanged 뒤 기존 °C 변환 캐시로 새 K 값을 처리 | 차단·재탐색, stale plan 미실행 | https://reference.opcfoundation.org/specs/OPC-10000-8/5.2 |
| V-C09 + | C08에서 재탐색 및 새로운 의미 승인 후 K 값 293.15 처리 | 293.15 K, 새 revision 로그 | 같은 OPC URL |
| V-C10 - | PA-DIM SimulationState 활성, Value를 실측 ActualValue라고 기록 | E_MEASUREMENT_ORIGIN | https://reference.opcfoundation.org/specs/OPC-30081/full |
| V-C11 - | FMI BaseUnit 미정의, quantity metadata도 없음 | E_METADATA_MISSING; 가져오기만 허용 | https://modelica.github.io/fmi-guides/main/fmi-guide/ |
| V-C12 + | C11에서 승인된 외부 manifest로 원본과 새 의미를 보존하고 필요한 검증 완료 | 명시적 승인 후만 활성 | 같은 FMI Guide URL |

### 8.4 Cross-Check 실제 파일을 이용한 벤더 회귀 설계

| ID | 실제 자료 기반 시험 | 기대 판정 |
|---|---|---|
| CC01 | JModelica TRes와 MapleSim outputs[2]의 열 이름, 실제 FMU XML의 단위/quantity/role, 버전 확인 | 확인된 매핑 전에는 BLOCK_UNKNOWN |
| CC02 | 위 의미가 증명된 뒤에만 참조 CSV를 정규화해 시간축/solver 설정을 맞추어 비교 | 별도 사전 trajectory tolerance 적용; 본 조사 결과로 pass 선언 금지 |
| CC03 | TAmb와 TDif가 모두 K인 MSL 모델에서 온도점→간격 edge, 역방향 edge를 각각 생성 | 두 음성 edge E_ROLE; 상대 온도 offset 경로도 차단 |
| CC04 | 두 벤더의 허용된 온도점 스케일 변환을 일부러 제거/중복 | 음성 또는 수치 oracle 실패 |
| CC05 | old rules marker를 제거하거나 단순 pass로 취급하는 importer 보고서 | 시험 데이터 provenance 불일치로 차단 |

근거 URL: https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/JModelica.org/1.15/ControlledTemperature/ControlledTemperature_ref.csv ; https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/MapleSim/2021.2/ControlledTemperature/ControlledTemperature_ref.csv ; https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/MapleSim/2015.1/ControlledTemperature/notCompliantWithLatestRules ; https://build.openmodelica.org/Documentation/Modelica.Thermal.HeatTransfer.Examples.ControlledTemperature.html ; https://modelica.github.io/fmi-guides/main/fmi-guide/

### 8.5 기계판독 fixture 예시

다음 YAML은 우리 엔진용 예시이다. 출처 기반 합성 기대값과 의미 조건을 함께 기록하며 별도의 실행 파일 생성은 하지 않았다.

~~~yaml
fixtures:
  - id: V-T01
    source: {kind: TemperatureInterval, role: interval, unit: deltadegF, value: 18}
    sink: {kind: TemperatureInterval, role: interval, unit: deltaK}
    expect: {status: UNIT_CONVERSION, value: 10, unit: K}
    oracle: https://www.mathworks.com/help/simscape/ug/thermal-unit-conversions.html
  - id: V-P04
    source: {kind: GaugePressure, unit: Pa, value: 5000, datum: fluent-operating}
    target: {kind: GaugePressure, unit: Pa, datum: ambient-A}
    adapter:
      type: ReReferencePressure
      sourceDatum: {kind: AbsolutePressure, unit: Pa, value: 200000, id: fluent-operating}
      targetDatum: {kind: AbsolutePressure, unit: Pa, value: 98000, id: ambient-A}
    expect: {status: EXPLICIT_ADAPTER, value: 107000, unit: Pa}
    oracle: https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_op_press.html
  - id: V-K02
    source: {kind: Torque, unit: N.m, value: 10, axis: shaft-X}
    sink: {kind: Energy, unit: J}
    expect: {status: REJECT, reason: E_KIND, writeCalls: 0, stepCalls: 0}
    oracle: https://modelica.github.io/fmi-guides/main/fmi-guide/
  - id: V-C01
    source: {kind: TemperaturePoint, unit: degC, value: 20, conversionLimit: 0}
    sink: {kind: TemperaturePoint, unit: K}
    expect: {status: REJECT, reason: E_CONVERSION_FORBIDDEN, writeCalls: 0, stepCalls: 0}
    oracle: https://reference.opcfoundation.org/specs/OPC-10000-8/full
  - id: V-C08
    source: {kind: TemperaturePoint, unit: K, value: 293.15, semanticRevision: 2}
    cache: {sourceUnit: degC, semanticRevision: 1}
    event: SemanticsChanged
    expect: {status: SUSPENDED, reason: E_STALE_PLAN, writeCalls: 0}
    oracle: https://reference.opcfoundation.org/specs/OPC-10000-8/5.2
~~~

[권고] 시험 실행 전에 metadata boilerplate를 실제 registry/장치 ID/버전으로 확장한다. source datum과 target datum의 time/position도 실제 adapter 계약에 추가한다. 누락을 검사하는 음성 시험의 의도적 빈 필드와 일반 예시에서 생략된 boilerplate를 구별한다. 실제 엔진의 오류코드가 위 이름과 다르면 고정된 동치 표로 맞춘다.

### 8.6 합격 계약 및 수치 오차를 별개로 보고

[권고] 정적 구성 시험, 단위 산술 시험, 장치 profile 시험, solver trajectory 및 실측 시험을 다른 성적표로 보고한다.

$$
P_+=\frac{\#\text{승인되고 oracle 값/동작이 일치한 양성}}{\#\text{등록 양성}},
\quad
P_-=\frac{\#\text{실행 전에 올바르게 거부한 음성}}{\#\text{등록 음성}}.
$$

$$
N_{\rm silent}=\#\{\text{금지된 edge인데 solver로 값이 전달된 사례}\},
\quad
C_{\rm meta}=\frac{\#\text{의미·기준·변환정책 확정 포트}}{\#\text{계획 범위의 전체 포트}}.
$$

권고 합격 조건은 필수 양성 및 음성 100%, N_silent=0, 금지 사례에서 write/step 호출 0, 필수 mutation 검출 100%이다. 미실행·자료 미확보를 분모에서 제거하지 않는다. C_meta는 coverage로 따로 표시하고 의미 시험이 100%라도 장치 미등록 구간은 자동 실행 불가로 남긴다.

수치 허용오차는

$$
|y-y^*|\le \epsilon_{\rm abs}+\epsilon_{\rm rel}|y^*|
$$

로 사전 계약한다. y, y*와 ε_abs는 타깃 단위, ε_rel은 무차원. 정의상 정확한 affine 식의 double 계산과 OPC Float 직렬화는 다른 시험이다. Float 변환계수는 실제 저장된 값을 파싱한 oracle과 정확한 정의식 oracle 두 가지를 두어 표현 오차와 구현 오류를 분리한다. 초기 pure-double oracle 정책 예로 ε_abs=10^-9(각 타깃 단위), ε_rel=10^-12를 제안하되 기존 일반 보고서의 합성 산술 정책을 계승한 선택이지 현장 표준이나 센서 합격공차가 아니다. OPC Float 직렬화·솔버 trajectory·실측에는 별도 공차가 필요하다. 보편적인 산업 합격 수치: not found. 근거: https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://reference.opcfoundation.org/specs/OPC-11030/12 ; https://modelica.github.io/fmi-guides/main/fmi-guide/

필수 mutation: unitId namespace 삭제, relativeQuantity 무시, absolute/delta 동일화, offset 적용 순서 변경, display unit 중복, conversion limit 삭제, operating=ambient 자동 추정, old semantic revision 허용, actual/simulated 구분 삭제, torque kind 검사 삭제. 음성 시험은 solver 호출 계측으로 silent invalid를 검출한다.

## 9. 공통 물리 엔진의 실무 도입 순서와 학술적 접근의 간극

| 경계 | 실제 현장 자료가 주는 차이 | 우리 적용 변경 |
|---|---|---|
| 진공 펌프다운 | 센서 datum, FS/reading, relay/continuous, 펌프 설정이 단위표 외 정보 | absolute gauge profile 및 장치 출력 계약 먼저; MKS 설정 범위 fixture |
| 열처리·접촉열망 | Simscape delta/point 모드, Workbench 온도식 해석 | 온도점·차이·기울기·오차 신호를 각각 타입화 |
| 배관·재순환 | Fluent operating pressure는 solver 설정이며 시변 가능 | datum을 시나리오 상태와 함께 저장하고 reference adapter 사용 |
| 건조·흡착·반응 | PA-DIM 및 MFC의 실제/정규 체적과 가스 코드/조건 | p_ref/T_ref/조성/습윤 basis를 연결 전 의무화 |
| 실측 검증 | PA-DIM ActualValue/SimulationValue, 센서 교정·설정 범위 | 실측 출처 gate와 불확실성 기록을 별도로 적용 |
| CAD·STEP | 기계적 연결 위치만으로 계측 장치 출력 종류가 확정되지 않음 | CAD face role에 vendor/device profile을 결합 |
| 모델 조합 및 replay | OPC 의미 변경과 FMI metadata override가 존재 | 승인 plan 무효화·재검증·감사 이력 |

표의 실무 근거: https://www.mks.com/p/141AA-00001AB ; https://www.mathworks.com/help/simscape/ug/physical-signal-unit-propagation.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb2_help/wb2h_expunits.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_op_press.html ; https://reference.opcfoundation.org/specs/OPC-30081/full ; https://reference.opcfoundation.org/specs/OPC-10000-8/5.2 ; https://modelica.github.io/fmi-guides/main/fmi-guide/

[권고] 우선순위 P0: 실제 모델 포트 목록과 effective metadata를 채취하고 NIST/벤더 기반 양성·음성 테스트 실행. P1: QUDT와 IEC/OPC 단위 ID를 연결하는 사내 사전 및 conversionPolicy, 레지스트리 버전 고정. P2: FMI/Modelica 및 자체 모델에 graph compile gate, 명시 adapter와 no-write-on-invalid 계측. P3: 장치 및 PLC/OPC UA 태그에 실측/모사 출처, 센서 종류·교정, 운영 reference signal 및 변경 처리. P4: Cross-Check 재현과 독립 실험 정확도 판정 분리, 공정별 사전 공차 수집. OPC UA를 새 실행 플랫폼으로 바꾸라는 의미는 아니며 향후 실측 수집·연결 계약에 그 모델을 참고하라는 제안이다.

학술적 차원/타입 검증은 정확한 메타데이터가 주어졌다는 가정에서 유용하다. 문서화된 상용 실무의 문제는 바로 그 전제가 항상 보장되지 않는다는 데 있다: Simulink의 경고/상속, FMI의 미정의 BaseUnit 및 override, OPC의 선택적 속성과 변경 통지, 장치별 datum/출력 모드가 그러한 간극을 드러낸다. 이 문서에 근거한 설계상의 비교이며 전체 산업의 사용률 조사나 학술 연구 성과에 대한 일반 순위는 아니다. https://www.mathworks.com/help/simulink/ug/units-in-simulink.html ; https://www.mathworks.com/help/simulink/gui/unitsinconsistencymessages.html ; https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://reference.opcfoundation.org/specs/OPC-10000-8/full

우리 엔진은 미정의 자료를 읽고 보관할 수 있지만 의미 확정 전에는 solver를 구동하지 않는 정책이 필요하다. 교정이 없는 의미 적합 모델과 의미가 맞지만 물리적 정확도가 부족한 모델을 구분하여 보고한다. 자체평가 65/100에서 이번 설계가 어떤 점수를 올리는지, 실험 정확도 채택이 가능한지에 관한 실측 근거는 not found. 현재 과제는 그 평가 이전에 물리적으로 잘못된 연결을 없애는 것이다.

## 10. 조사 한계와 미확인 근거

- ISO 80000-4/-5 제2판 본문과 2025 개정의 항목별 상세, SEMI AUX030 전 가스 코드표, VDA/VDI/ASTM/SAE 범용 의미 연결 검사 규정: not found.
- OPC UA v1.05.07 실제 장비들의 Quantity Model 구현률 및 양성/음성 개별 CTT 커버리지·실행 결과: not found. 규범의 공개 기능 정의는 확인했다.
- FMI importer별 의미 오접속 실패 건수, 2026년 발생률, 모든 벤더의 동차원 오류 검출률: not found. 문서상 오류 가능 조건과 공개 파일의 차이는 확보했으나 독립 사고 통계가 아니다.
- Cross-Check의 두 FMU 원본 XML, 변수 매핑 및 실행 결과: not found/미수행. CSV 앞부분과 옵션만 직접 확인했으며 조건부 온도 정규화 비교는 합격 판정이 아니다. archive 표지의 상세 원인도 not found.
- 특정 sealed gauge 기준압 범위, MKS 실제 개별 교정 기록, 설치 환경별 보정계수/독립 실험 오차, 센서 허용오차의 통계분포: not found. 1000 Torr MKS 제품 페이지 직접 열기는 실패해 검색 인덱스 수치로만 제시했다.
- QUDT 스키마와 공개 vocabulary 버전은 서로 다르게 표시된다. 단일 release RDF 전체의 hash와 변환표 교차검증은 미수행.
- OPC LinearConversion 공식의 웹 도표 자체 재현과 도구별 구현 검증은 미수행; §6.6.2 필드 및 설명에 맞춘 사내 식을 제안했다. 실제 구현 전에 원문 공식과 대조한다.
- 본 보고서의 fixture는 새 시험 계약 및 합성 oracle이며 실제 엔진이나 제품 코드 수정/실행은 하지 않았다. 실험용 수치 tolerance와 제품 승인용 사전 공차는 별도이며 보편적인 산업 기준값을 임의로 추정하지 않았다.

## 11. 이 시각에서 바뀌는 권고 → 지원 출처

| 우리 사례에서 변경할 것 | 근거 URL |
|---|---|
| 종류와 단위뿐 아니라 conversionPolicy(금지/제한/허용)를 저장하고 강제 | https://webstore.iec.ch/en/publication/82276 ; https://reference.opcfoundation.org/specs/OPC-10000-8/full |
| OPC namespace/단위 ID/Quantity 참조와 QUDT·IEC CDD를 버전별 연결 | https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4 ; https://reference.opcfoundation.org/specs/OPC-10000-8/6.3 ; https://webstore.iec.ch/en/publication/31044 ; https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html |
| Simscape absolute/delta, 센서 mode, Workbench 식 해석에 대응하는 negative fixture; 상용 경고를 합격으로 보지 않음 | https://www.mathworks.com/help/simulink/gui/unitsinconsistencymessages.html ; https://www.mathworks.com/help/simscape/ug/physical-signal-unit-propagation.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb2_help/wb2h_expunits.html |
| 주변 대기와 solver operating pressure를 별도 datum으로 명시 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_op_press.html ; https://www.wika.com/en-us/lp_differential_pressure.WIKA |
| 진공 계측기를 pressure type, output kind, FS/reading, 온도 계수, 설정 범위와 함께 등록 | https://www.mks.com/p/141AA-00001AB ; https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions |
| sccm의 표준 상태와 실제 체적, 가스/교정 기준을 분리 | https://reference.opcfoundation.org/specs/OPC-30081/8 ; https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions ; https://www.mks.com/n/gas-correction-factors-for-thermal-based-mass-flow-controllers |
| 실측/모사 구분과 SemanticsChanged 후 재승인, 저장/복원에 metadata revision 보존 | https://reference.opcfoundation.org/specs/OPC-30081/full ; https://reference.opcfoundation.org/specs/OPC-10000-8/5.2 |
| 역사적 Cross-Check의 동일 모델 벤더 CSV를 회귀 자료로 활용하되 실제 XML 의미 확인 전 합격 금지; 현재 compatibility 보고 별도 | https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/JModelica.org/1.15/ControlledTemperature/ControlledTemperature_ref.csv ; https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/linux64/MapleSim/2021.2/ControlledTemperature/ControlledTemperature_ref.csv ; https://modelica.github.io/fmi-guides/main/fmi-guide/ |
| 승인된 override만 허가하고 torque↔energy 등의 동차원 음성 시험에서 무실행 보장 | https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://in.mathworks.com/help/simscape/ref/torquesensorab.html ; https://reference.opcfoundation.org/specs/OPC-11030/12 |
