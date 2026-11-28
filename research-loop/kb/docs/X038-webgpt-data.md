---
id: X038-webgpt-data
question_id: X038
domain: common-engine
source: webgpt-data
title: 단위는 맞지만 물리량이 틀린 연결
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #15 — 단위 차원만 검사하면 절대온도나 압력 기준처럼 뜻이 다른 물리량을 연결하는 오류를 놓칠 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X038 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X038 보완 연구 보고서 — 의미적으로 올바른 단위 연결을 검증하는 재사용 가능한 외부 정답지와 시험 자산

조사일: 2026-11-28 (KST)  
조사 방법: 일반 채팅에서 웹 검색, 공식 문서·릴리스·공개 이슈·원본 코드/데이터 조회, GitHub 플러그인으로 파일 읽기 및 직접 커밋. Deep Research 미사용.  
시각: **공개 데이터 · 벤치마크 · 오픈소스**. 단위 이론 자체의 재조사는 최소화하고, 다운로드할 수 있는 근거, 검증 가능한 범위, 라이선스, 결함과 재현 방법에 집중한다.

## 0. 요약 및 기존 보고서와의 차이

기존 X038 일반 조사 원문을 master에서 확인했다. 기존 문서는 이미 VIM, NIST SP 811, QUDT, FMI 3.0.2, Modelica, SSP, Cross-Check, Reference FMUs의 개념과 연결 계약, 양성·음성 fixture, 변이 시험을 충분히 설명한다. 따라서 이번 보고서는 그 설명을 재작성하지 않고 외부 자료를 실제 테스트 자산으로 가져오는 방법과 보완 근거를 제시한다.

기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X038/webgpt.md (조회 blob SHA: 9b7de7c8e63c609201b900d273b3f03771739b28).

**핵심 발견**:

- QUDT v3.1.11에는 실제로 고정 가능한 배포 ZIP이 있고, 릴리스 변경 기록에는 잘못된 0 multiplier, 차원·종류 매핑 오류 수정 이력이 있다. 따라서 온톨로지를 정답지 그 자체로 간주하지 않고 버전 고정 및 독립 정답지 비교 대상으로 취급한다. https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11
- UCUM Functional Tests의 공개 XML을 실제로 조회하여 주석 밖 case 요소 573개를 계수했다. 이 중 수치 변환 30개는 parser/환산의 외부 회귀 사례이지 온도 역할이나 압력 datum 연결의 검증 세트가 아니다. https://github.com/FHIR/Ucum-java/blob/master/src/test/resources/UcumFunctionalTests.xml
- CF Metadata Conventions 1.11 이후의 온도 역할 메타데이터는 실측 파일에 동일한 단위·변수명이라도 별도 의미가 필요하다는 실용적 선례다. 특히 unknown인 경우 정확한 변환을 보장할 수 없다는 점이 중요하다. https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html
- UnitsNet의 ReferencePressure 구현과 TemperatureDeltaTests, mp-units의 이름 있는 quantity kind 및 quantity point는 자체 엔진 테스트를 만드는 구체적인 코드 참고 자료다. 그러나 라이브러리의 기본값·암묵 변환 허용 범위까지 따라서는 안 된다. https://github.com/angularsen/UnitsNet/blob/master/UnitsNet/CustomCode/Wrappers/ReferencePressure.cs ; https://github.com/angularsen/UnitsNet/blob/master/UnitsNet.Tests/CustomCode/TemperatureDeltaTests.cs ; https://mpusz.github.io/mp-units/latest/getting_started/faq/
- FMI Cross-Check에서 Dymola 2019FD01의 두 FMI 2.0 CS 사례의 실제 CSV 및 옵션 파일을 읽었다. 온도 사례 10,038행, 회전계 사례 1,522행이다. 단, FMU의 이용 조건은 Cross-Check 시험 목적에 제한되며 일반 오픈소스 모델로 재배포할 수 있다고 해석해서는 안 된다. https://github.com/modelica/fmi-cross-check/tree/master/fmus/2.0/cs/win64/Dymola/2019FD01 ; https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt

결론은 하나의 변환 라이브러리를 신뢰하는 대신 **(A) 권위 있는 수치 정답지, (B) 버전 있는 의미 데이터, (C) 서로 다른 구현의 독립 비교, (D) 명시적인 거부 사례, (E) 실제 FMU 경계의 end-to-end 회귀**를 독립적인 검증 장부로 관리하는 것이다. 이 구성은 제안이지 우리 엔진에서 시험을 실행하여 통과했다는 주장이 아니다.

### 0.1 검증 현황과 증거 등급

프로젝트 제공 조건: CAD/STEP 및 구조화 입력 → 모델 합성 → 설정값 탐색 → 상태 복원. 진공, 열처리, 건조, 일부 배관, 반응/흡착을 검증 중이다. 자체 성숙도 65/100, 불확실성·계측 피드백 4/10, 독립 실험 정확도 채택 0건은 내부 잠정 평가이며 공개 데이터가 아니다. 내부 출처: 사용자 의뢰 및 02-COMMON-ENGINE-BRIEF.md; 공개 URL: not found.

| 구분 | 이 보고서에서의 의미 |
|---|---|
| 확립 | 공식 규격, 정의된 환산식, 그 식의 산술 귀결 |
| 관측 | 공개 파일 원문, 릴리스 API 메타데이터, 사례 수·CSV 행을 실제 조회하여 얻은 내용 |
| 보고 | 개발자 공개 이슈·변경 기록에 나타난 특정 버전의 문제, 독립 재현은 별도 |
| 권고 | 우리 엔진용 fixture/합격 기준/보관 정책. 외부 규격의 요구사항과 구별 |
| not found | 조사 범위에서 해당 정답·자료·라이선스·범위 등을 확인하지 못함 |

본 연구에서 GitHub 원문 텍스트와 메타데이터는 직접 읽었으나 바이너리 FMU/ZIP 자체를 다운로드하여 실행하지 않았다. 패키지의 실제 설치·빌드·시험 통과율도 측정하지 않았다. 파일 크기와 공개 테스트 개수는 성능이나 물리 실험 정확도와 무관하다.

## 1. 자산 목록: 무엇을 얻고 무엇을 입증하는가

아래 크기는 확인된 자료만 기록한다. 저장소 크기와 설치 크기, 서로 다른 라이선스의 구성물 크기를 섞지 않는다. 날짜가 없는 이동 브랜치는 조사 시점 관측일만 기재하고 실제 도입 때 커밋 고정을 요구한다.

| ID / 자산 | 획득 위치 및 기준 버전 | 라이선스 / 규모 | 검증 가능한 것 | 검증 불가 / 알려진 제약 |
|---|---|---|---|---|
| D01 QUDT RDF | v3.1.11 (2026-02-19) https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 | CC BY 4.0, QUDT.org 표시; 배포 ZIP 11,231,555 bytes | 종류·단위·차원·계수 후보, SHACL 구조, 릴리스 간 차이 | 실제 datum, 종류 추정의 정당성, 현장 정확도; 릴리스 수정 이력 존재 |
| D02 NIST SP 811 B.9 | Thompson & Taylor, 2008판, Appendix B.9 HTML https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 | 공개 정보 정책 https://www.nist.gov/copyrights-disclaimers ; 공식 기계 판독 시험 데이터 크기 not found | 정의된 환산식 및 표기 정밀도 | 센서 기준압, 온도 의미 자동 분류, 최신 물리 상수 전체 |
| D03 UCUM Functional Tests | FHIR/Ucum-java의 XML https://github.com/FHIR/Ucum-java/blob/master/src/test/resources/UcumFunctionalTests.xml | Eclipse Public License(공식 설명); 주석 제외 573 case 요소 | 문자열 문법, 배율, 차원 계산의 공개 회귀 | 온도점/차이, gauge/absolute, torque/energy 거부의 완전성 |
| D04 CF metadata | CF 1.13 §3.1.2, §3.3, standard name table v95(2026-09-16) https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html ; https://cfconventions.org/Data/cf-standard-names/current/build/cf-standard-name-table.html | 공개 문서·XML; 정확한 재배포 라이선스 및 v95 전체 XML 크기 not found | 온도점/차이/unknown, 변수 의미와 단위 분리, 측정 불확실성의 단위 역할 | 제조 공정의 전체 의미 체계, 기준압 계약, 물리 모델 정확도 |
| D05 QUDTLib Java | https://github.com/qudtlib/qudtlib-java | Apache-2.0 코드; README 약 400 kB jar, 1,745 units, 881 quantity kinds, 29 prefixes | QUDT 데이터 사용 및 수치 변환의 구현 비교 | QUDT와 독립 데이터가 아님; 개별 수치/종류 거부 범위 별도 검증 |
| D06 Pint | https://github.com/hgrecco/pint ; https://pint.readthedocs.io/en/stable/user/nonmult.html | BSD 3-clause 형태; 특정 배포 크기·테스트 수 not found | 온도 offset/delta 산술 및 예외, 수치 변환 비교 | 모든 quantity kind, 모든 reference, 단위만으로 의미 확정 불가 |
| D07 mp-units | https://github.com/mpusz/mp-units ; https://mpusz.github.io/mp-units/latest/getting_started/faq/ | MIT; 크기·시험 수 not found | C++ 이름 있는 quantity kind, quantity point, 컴파일 거부의 설계 참고 | 외부 FMU XML 동적 import의 의미 보증; 이름 없는 단위의 유연성 |
| D08 UnitsNet | https://github.com/angularsen/UnitsNet | MIT No Attribution(확인 소스); ReferencePressure.cs 193 lines/8.84 KB, TemperatureDeltaTests.cs 4,849 bytes | 게이지/절대/진공 참조 압력 및 별도 delta 타입 시험 | 기본 1 atm 사용 경로, 시변 datum 관리 및 모든 동적 연결 검증 |
| D09 UCUM-LHC | https://github.com/lhncbc/ucum-lhc | BSD 기반 조건 + UCUM/LOINC 해당 조건; 배포 크기 not found | JS 단위 parser·변환과 UCUM 시험 적용 | 의미 호환성, datum, 공정별 모델 정확도 |
| D10 JSR 385 TCK | https://github.com/unitsofmeasurement/unit-tck | BSD 3-clause 형태; 시험 수·jar 크기 not found | Java 단위 API 구현의 프로파일별 적합성 시험 | 우리 엔진의 종류·참조 거부 적합성과 동치 아님 |
| D11 FMI Cross-Check legacy | https://github.com/modelica/fmi-cross-check | 제공 FMU는 Cross-Check 시험 목적 제한. 전체 유일 사례 수 not found; §5에 실제 두 사례 크기 | 기존 exporter/importer 실행 경계, 공개 reference trajectory | 같은 차원 의미 오류 음성 시험, 현장 센서 실험 |
| D12 Reference FMUs | https://github.com/modelica/Reference-FMUs | BSD-2-Clause; README 기준 이름 있는 모델 8종, 전체 바이너리 수·크기 not found | FMI 2/3 포트, 실행 및 state save/restore 템플릿 | Feedthrough에는 직접 필요한 단위·종류·참조 시험이 없음 |
| D13 FMPy | https://github.com/CATIA-Systems/FMPy | BSD-2-Clause 코드, 일부 GUI 자료 별도; 설치 크기 not found | FMU 정보, XML 및 Python 실행 비교, 공개 테스트 harness | import 성공이 의미 연결 성공이라는 증거 아님 |
| D14 UDUNITS-2 | https://github.com/Unidata/UDUNITS-2 | 공개 소스 및 라이선스 파일 존재; 이 조사에서 정확한 라이선스·크기 not found | C API의 문자열·단위·수치 비교 후보 | 온도 의미 가정, 참조 역할·종류 분리 |
| D15 SSP schema/tests | https://github.com/modelica/ssp-standard ; https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_ssp.py | SSP XSD BSD-2-Clause, 문서 CC BY-SA 4.0; 예제 테스트 파일 157 lines/7.33 KB | SSP 파싱/구성 실행 및 단위 이중 변환 시험의 기반 | 전용 음성 offset·datum fixture 공개 여부 not found |

라이선스 원문: https://github.com/qudt/qudt-public-repo/blob/v3.1.11/LICENSE.md ; https://ucum.org/docs/functional-tests ; https://ucum.org/license ; https://github.com/qudtlib/qudtlib-java/blob/main/LICENSE ; https://github.com/hgrecco/pint/blob/master/LICENSE ; https://github.com/mpusz/mp-units ; https://github.com/lhncbc/ucum-lhc/blob/master/LICENSE.md ; https://github.com/unitsofmeasurement/unit-tck/blob/master/LICENSE ; https://github.com/CATIA-Systems/FMPy/blob/main/LICENSE.txt ; https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/ssp-standard . 도입 시 소스, 데이터, 바이너리 각각의 조건과 버전별 원문을 다시 확인해야 한다. 특히 QUDT/UCUM의 어휘는 코드와 별개의 조건을 포함할 수 있다.

## 2. D01/D02: 공개 단위 데이터와 독립 산술 기준

### 2.1 QUDT 배포물의 재현 가능성

시드 문서의 헤더에서 Ralph Hodgson(creator), QUDT OWL Schema 3.1.11, 2026-02-19 수정 및 version IRI를 확인했다. https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html

기존 보고서가 서로 다른 버전의 개별 vocabulary 페이지를 관측했던 문제를 해결하기 위해 **최신이라고 주장하지 않고 동일 버전의 release를 선택**한다.

| 항목 | 관측값 |
|---|---|
| 고정 release | v3.1.11, GitHub 표시 short commit 65c8fbf, 2026-02-19 |
| 다운로드 자산 | qudt-public-repo-3.1.11.zip |
| asset API size | 11,231,555 bytes |
| 라이선스 | 해당 tag의 LICENSE.md에서 CC BY 4.0, QUDT.org attribution 확인 |
| LICENSE blob SHA | 99cd9a997c945f0f236683a67c2485fa1d0abdaa |
| ZIP SHA-256 | not found (미다운로드, 계산 미수행) |
| RDF triple, unit, kind, dimension vector 실제 개수 | not found (배포 ZIP을 파싱하지 않음) |

출처: https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 ; https://api.github.com/repos/qudt/qudt-public-repo/releases/tags/v3.1.11 ; https://github.com/qudt/qudt-public-repo/blob/v3.1.11/LICENSE.md

공식 README는 OWL 또는 SHACL 일체형 TTL을 읽는 방식을 제시한다. 직접 다운로드 링크: https://github.com/qudt/qudt-public-repo/releases/download/v3.1.11/qudt-public-repo-3.1.11.zip ; README: https://github.com/qudt/qudt-public-repo/blob/v3.1.11/README.md ; DOI 식별자: https://doi.org/10.25504/FAIRsharing.d3pqw7 .

재현 절차(권고; 이번 조사에서 실행한 shell 명령이 아님):

~~~sh
curl -fL https://github.com/qudt/qudt-public-repo/releases/download/v3.1.11/qudt-public-repo-3.1.11.zip -o qudt-3.1.11.zip
sha256sum qudt-3.1.11.zip
unzip -l qudt-3.1.11.zip
unzip -q qudt-3.1.11.zip -d qudt-3.1.11
find qudt-3.1.11 -name '*.ttl'
~~~

ZIP 내부의 실제 상대 경로는 not found이므로 압축 해제 목록에서 확인한다. OWL 및 SHACL 그래프를 무분별하게 union하고 개수를 중복 집계하지 않는다. 같은 릴리스의 schema, unit, quantity kind, dimension vector, 필요한 prefix를 함께 읽고 서로 다른 그래프 provenance를 보존한다.

예시 SPARQL(우리 엔진용; 실행 미수행):

~~~sparql
PREFIX qudt: <http://qudt.org/schema/qudt/>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
SELECT ?kind ?unit ?dimension ?a ?o
WHERE {
  ?kind rdf:type qudt:QuantityKind ;
        qudt:hasDimensionVector ?dimension ;
        qudt:applicableUnit ?unit .
  OPTIONAL { ?unit qudt:conversionMultiplier ?a }
  OPTIONAL { ?unit qudt:conversionOffset ?o }
}
~~~

주의: 결과가 모든 kind 또는 단위의 완전한 목록이라는 보장은 없다. direct assertion과 추론을 분리하고 필요한 역관계/상속 처리 규칙을 버전 고정한다. 하나의 단위에 대응하는 종류 후보가 여럿일 때는 단일 선택으로 축소하지 않는다. 실제 질의 결과 수 not found. 근거: https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://github.com/qudt/qudt-public-repo/blob/v3.1.11/README.md .

### 2.2 릴리스 기록을 결함 회귀 데이터로 활용

공개 변경 기록은 단위 지식 데이터의 버전 차이가 단순 설명문 수정 이상임을 보여 준다. 아래는 유지관리자가 보고한 변경이고, 이 조사에서 이전/이후 TTL을 실행하여 비교한 결과는 아니다.

| 변경 기록 | 보고된 수정 | 우리 fixture로 변환 |
|---|---|---|
| v3.1.10, 2026-01-15 | 잘못된 0 conversionMultiplier 추론, 차원 벡터 오류 수정; 비정수 지수 PA-M0dot5 등 계산 문제는 우회 처리 | 0 계수/분수 지수 지원 여부와 격리; 차원 basis 일치 검사 |
| v3.1.11, 2026-02-19 | INDIV 유도 단위의 잘못된 0 multiplier 및 MegaPA-M-dot5 계수 수정; IonConcentration과 IonDensity의 exactMatch 제거 | multiplier 무효값 음성 사례; mol/volume vs number/volume 관계의 버전 차이 검사 |
| v3.5.0, 2026-07-28 | quantity kind commensurability 및 applicableUnit 정리, BIT/BYTE의 저장·계수 의미와 SHANNON의 정보 엔트로피 구분 변경 | 데이터 종류의 의미 변화에 따른 기존 매핑 재심사; 구버전/신버전 혼용 거부 |
| issue #1176, 2025-04-16 | 온도 등 스케일·단위 표현을 두고 Hall 등의 접근과 QUDT의 관계가 공개 논의됨 | ontology 모델링 합의를 가정하지 않고 독립 온도 역할 fixture 유지 |

출처: https://github.com/qudt/qudt-public-repo/releases ; https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.10 ; https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 ; https://github.com/qudt/qudt-public-repo/releases/tag/v3.5.0 ; https://github.com/qudt/qudt-public-repo/issues/1176 .

[권고] release migration을 코드 라이브러리 업그레이드와 동일하게 취급한다. 단위 종류/계수/정의가 변경될 때 이미 승인된 공정 포트와 과거 결과도 affected로 표시한다. QUDT의 문제를 모두 해결하는 패치라고 주장하지 않는다.

### 2.3 NIST 정답지의 작은 독립 부분집합

NIST SP 811: Ambler Thompson, Barry N. Taylor, Guide for the Use of the International System of Units (SI), 2008판, Appendix B.9. 원문 HTML은 온도점, 온도 간격, 압력, 일·에너지, moment of force를 분리해 나열한다. 출처: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 .

자료 이용은 NIST의 공개 정보 정책 및 개별 표시를 따른다. https://www.nist.gov/copyrights-disclaimers . NIST 표 전체를 공식 CSV/JSON conformance corpus로 제공하는 위치와 테스트 개수: not found. 필요한 일부 계수 및 식만 사람이 독립 검토하여 테스트 oracle로 옮긴다.

정준 단위 c에서의 수치 y와 원 단위 수치 x에 대해

$$
y=a_u x+b_u,\qquad
x_v=\frac{a_u}{a_v}x_u+\frac{b_u-b_v}{a_v}.
$$

온도 간격은 동일 스케일의 두 상태점 차로 계산하므로

$$
\Delta x_v=\frac{a_u}{a_v}\Delta x_u.
$$

a_u는 정준 단위/원 단위, b_u는 정준 단위. 정준 온도 K, 정준 압력 Pa로 선택한다. 다음은 문서의 정의/식에서 도출한 수치 정답지이지 물성 실험의 피팅 계수가 아니다.

| 입력 및 역할 | a_u | b_u | 독립 정답 / 적용 범위 |
|---|---:|---:|---|
| °C 상태점 | 1 K/°C | 273.15 K | −40 °C = 233.15 K |
| °F 상태점 | 5/9 K/°F | (459.67×5/9) K | 32 °F = 273.15 K |
| °C 간격 | 1 K/°C | 0 K | 0 °C 차이 = 0 K 차이 |
| °F 간격 | 5/9 K/°F | 0 K | 18 °F 차이 = 10 K 차이 |
| kPa → Pa | 1000 Pa/kPa | 0 Pa | 같은 종류·datum |
| bar → Pa | 100000 Pa/bar | 0 Pa | 같은 종류·datum |
| standard atm → Pa | 101325 Pa/atm | 0 Pa | 정의된 단위이지 실제 환경압 아님 |
| psi → Pa | 6894.757 Pa/psi | 0 Pa | NIST 표의 유효 자리; 원정의 정밀도와 구분 |
| inHg(32 °F) → Pa | 3386.38 Pa/inHg | 0 Pa | 이 정의 조건 한정 |
| inHg(60 °F) → Pa | 3376.85 Pa/inHg | 0 Pa | 다른 정의 조건 |
| conventional inHg → Pa | 3386.389 Pa/inHg | 0 Pa | conventional 조건 |

출처 전체: 위 NIST B.9. Fahrenheit 간격의 정확한 비율 5/9는 온도점 식에서 산출한 것으로 표에 표시된 0.5555556의 유효 자리와 구분한다. 계수에 대한 물리적 온도·압력 범위는 정의상의 단위 변환에는 별도 실험 범위가 없고, 센서 및 모델의 유효 영역은 별도이다. 개별 센서의 교정 계수 범위: not found.

### 2.4 표현별 계수 방향의 회귀

기존 보고서에 있는 QUDT의 pre-offset 표현과 FMI BaseUnit post-offset 표현의 차이를 독립 oracle로 고정한다. QUDT에 기록한 offset o가 입력 수치 단위일 때, 정규화식은 y=a(x+o), 따라서 b=ao이다. QUDT 버전의 실제 정의를 확인한 변환에만 적용한다.

FMI BaseUnit은 y=factor*x+offset 방향이다. DisplayUnit의 계산 방향은 BaseUnit과 별개이므로 화면 단위와 전송 값 단위를 구별한다. 출처: https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://qudt.org/vocab/unit/DEG_F ; https://fmi-standard.org/docs/3.0.2/ .

예를 들어 Fahrenheit의 pre-offset 459.67을 FMI의 post-offset 값에 그대로 복사하면 32 °F에서 틀린 결과를 낸다. 32×5/9+459.67 ≈ 477.4478 K로, 273.15 K와 차이 약 204.2978 K다. 이는 공식에서 계산한 합성 변이 시험의 기대값이지 보고된 실측 사고가 아니다.

정답지를 QUDT에서 자동 생성한 값만으로 만들면 QUDT 자체 오류를 놓칠 수 있다. NIST 표에서 별도 전사한 exact rational, decimal, 반올림 범위를 유지한다. 동일 자료 계통을 사용한 QUDTLib와 엔진의 일치는 독립적인 데이터 정확도 검증으로 계산하지 않는다.

## 3. D03/D04: 공개 기계 판독 conformance 데이터와 메타데이터 사례

### 3.1 UCUM Functional Tests — 실제 XML 계수

Grahame Grieve 및 기여자(Gunther Schadow, Lloyd Mackenzie 등), 2009 최초 버전, 공식 페이지 이력에는 2010/2014 수정이 기록되어 있다. 공식 페이지는 Eclipse Public License와 시험 세트 conformance의 범위를 설명한다. https://ucum.org/docs/functional-tests ; 옛 첨부 목록: https://ucum.pragmaticdata.com/trac/wiki/FunctionalTests .

FHIR/Ucum-java의 공개 XML 원문을 GitHub 플러그인으로 읽었다. 원문 blob: 76a7fb03cb1009639786955a53c1a6426383cb8d. https://github.com/FHIR/Ucum-java/blob/master/src/test/resources/UcumFunctionalTests.xml .

이 XML의 주석을 제외하고 각 섹션의 case 태그 개수를 세었다. XML parser로 실행한 결과가 아니라 텍스트 계수라는 점을 명시한다.

| 섹션 | 주석 제외 case 요소 수 | 쓰임새 |
|---|---:|---|
| validation | 529 | 문법 양성·음성, parser |
| displayNameGeneration | 9 | 사람이 읽는 명칭, 의미 판정과 분리 |
| conversion | 30 | 수치 환산 및 동치 단위 |
| multiplication | 2 | 복합 단위 연산 |
| division | 3 | 복합 단위 나눗셈 |
| 전체 | 573 | 유일 ID 개수 또는 전부 실행한 시험 수와 다를 수 있음 |

원문 텍스트 길이 36,779 JavaScript 문자열 code units. 정확한 저장 바이트 크기는 해당 조회에서 not found. 공식 옛 첨부 페이지의 다른 두 파일 표시 크기는 각각 34.9 KB, 35.3 KB이므로 동일 blob의 크기라고 단정하지 않는다. 출처: https://ucum.pragmaticdata.com/trac/wiki/FunctionalTests ; https://github.com/FHIR/Ucum-java/blob/master/src/test/resources/UcumFunctionalTests.xml .

획득 예:

~~~sh
curl -fL https://raw.githubusercontent.com/FHIR/Ucum-java/master/src/test/resources/UcumFunctionalTests.xml -o UcumFunctionalTests.xml
sha256sum UcumFunctionalTests.xml
~~~

위 URL은 이동 브랜치이다. 실제 재현 시 blob SHA 또는 확정 커밋과 일치하는 파일을 고정한다. 정식 UCUM 정의 데이터의 라이선스와 시험 XML 라이선스는 구분한다. https://ucum.org/license ; https://ucum.org/docs/functional-tests .

몇 가지 직접 관측한 수치 사례를 짧게 재구성하면 다음과 같다.

| 원문 ID | 입력 | 기대값 | 엔진 적용 |
|---|---|---|---|
| 3-102 | 6.3 mm | 0.0063 m | prefix 배율 |
| 3-105 | 6.3 s/mm | 6300 s/m | 역차원 배율 |
| 3-106 | 6.3 s/mm² | 6,300,000 s/m² | 지수에 따른 배율 |
| 3-113 | 6.3 × 4 s/m | 25 s/m | 원문 표기 자리와 정확 산술 25.2 구별 |
| 3-114 | 6.30 × 4 s/m | 25.2 s/m | 유효자리 차이 |
| 3-129 | 1.2 g·m | 1.2 m·g | 곱 표현 순서 무관 |
| 1-102 | m/ | invalid | 파서에서 차단 |

각 사례 원문: https://github.com/FHIR/Ucum-java/blob/master/src/test/resources/UcumFunctionalTests.xml . XML은 기대값을 표현하는 방식과 일정 정밀도의 허용에 관한 설명을 포함한다. 3-113과 3-114는 문자열의 유효 자리 계약을 고려해야 한다는 좋은 예이며, 수치 커널의 무반올림 정답을 25로 고정해야 한다는 뜻은 아니다. 원문에 기재된 30개 conversion 사례를 검토한 결과 온도점/온도 간격 분리, 게이지 datum 또는 토크-에너지 연결의 거부 사례는 not found. 별도 양성·음성 데이터를 만들어야 한다.

### 3.2 UCUM-LHC — JS 구현과 실제 결함 기록

NLM의 LHNCBC 공개 구현은 JS 기반 UCUM 검증/변환 도구이다. 획득 및 설치 경로: https://github.com/lhncbc/ucum-lhc ; 라이선스: https://github.com/lhncbc/ucum-lhc/blob/master/LICENSE.md . BSD 기반 조건과 포함된 UCUM/LOINC 데이터의 별도 권리 조건이 명시되어 있다. 코드와 데이터 배포를 같은 것으로 보지 않는다.

공개 CHANGELOG(maintainers, 2026)를 조사하면 v7.1.7에는 위 FHIR/Ucum-java XML 기반 시험 추가가 기록되어 있고, v7.1.8에는 Cel 같은 special unit에 지수를 붙인 잘못된 단위 처리 및 pH의 중의적 코드 검증 수정, v7.1.6에는 일부 잘못된 한 글자 단위 무한 루프 수정이 기록되어 있다. 2025-05-05 v7.1.3에는 suggest=true인 경우 잘못된 괄호 앞뒤 unit이 valid로 보고되던 수정이 기록되어 있다. 출처: https://github.com/lhncbc/ucum-lhc/blob/master/CHANGELOG.md .

[보고] 해당 변경 기록은 parser 결함이 실제 발생했음을 보여 준다. 이것은 특정 버전의 보고이며 우리 엔진이나 모든 라이브러리의 결함 발생률이 아니다. 특히 suggested correction을 자동 승인 경로로 사용하지 않는다.

[권고] TS/JS 환경에서 이 자산을 후보 parser로 사용하더라도 parseValid와 semanticConnectAllowed를 별도 필드로 반환한다. offset special unit의 지수 처리, 무한 루프 제한, 수정 제안이 있어도 fail-closed를 유지하는 회귀 시험을 등록한다. 패키지별 전체 공개 테스트 개수와 런타임 성능: not found.

### 3.3 CF Metadata Conventions — 단위가 아니라 데이터 의미를 저장하는 사례

CF community, NetCDF Climate and Forecast Metadata Conventions 1.13, §3.1.2 Temperature units, §3.3 Standard Name 및 Appendix C. 공식 HTML: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html ; conformance 요구: https://cfconventions.org/Data/cf-documents/requirements-recommendations/conformance-1.13.html .

이 문서가 특히 유용한 이유는 1.11에서 도입한 units_metadata가 같은 온도 단위를 쓰는 값의 역할을 분리하기 때문이다.

| CF metadata 값 | 의미 | 우리 엔진 매핑 제안 |
|---|---|---|
| temperature: on_scale | 온도 스케일의 값 | TemperaturePoint 또는 명시적 온도 상태 |
| temperature: difference | 온도 차이 | TemperatureInterval |
| temperature: unknown 또는 결측 | 온도 역할을 확정하지 못함 | Unknown; 자동 온도 연결 차단 |

CF 예제 3.1의 두 변수는 같은 standard_name 및 degC를 사용하지만 의미가 다르다. 이는 단위와 quantity kind가 있어도 point/delta를 별도 저장해야 한다는 독립적인 데이터 교환 사례다. CF 문서는 unknown이면 변환의 정확성을 보장할 수 없다고 설명한다. 과거 1.11 이전 파일에 해당 필드가 없을 수 있다는 점도 중요하다. 출처: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html ; https://cfconventions.org/Data/cf-documents/requirements-recommendations/conformance-1.11.html .

또한 CF는 표준오차 modifier 등 온도 불확실성과 차이량의 해석을 따로 명시한다. 열 센서 25 °C ± 2 °C라는 예에서 중앙값은 298.15 K, 불확실성은 2 K이지 275.15 K가 아니다. 이는 위 온도식에서 도출한 합성 정답이다.

복합 단위는 더 까다롭다. 예를 들어 on-scale °C와 kg/m²의 곱 z를 이미 합성하여 보관한 경우

$$
z_C=m_A t_C,\qquad z_K=m_A(t_C+273.15)=z_C+273.15m_A,
$$

m_A는 kg/m², t_C는 °C 수치, z_C는 kg·°C/m²이다. 원래 m_A 값이 없으면 z_C만으로는 K를 사용하는 결과를 얻을 수 없다. 이는 CF §3.1.2의 곱 온도 예시와 일치한다. 온도차와 달리 상태점의 복합 단위는 별도 원인 변수를 요구하거나 거부해야 한다. https://github.com/cf-convention/cf-conventions/blob/main/ch03.adoc .

CF standard name table v95(2026-09-16)는 이름, 대표 단위, 설명을 제공하며 공식 표는 XML을 원본으로 한다. 획득 위치: https://cfconventions.org/Data/cf-standard-names/current/build/cf-standard-name-table.html ; 원본 설명: https://github.com/cf-convention/cf-convention.github.io/blob/main/faq.md . current URL은 이동하므로 사용 시 v95 고정 URL/해시를 확보한다. 해당 릴리스 XML 실제 크기, entry/alias 수 및 재배포 조건 확인: not found.

[권고] 공정 센서 CSV/JSON/FMU manifest도 센서 이름에 기대지 말고 standardName 또는 등록 kind, 역할, 참조 ID, 시각, 불확실성의 역할을 별도 칸에 저장한다. CF가 기후·지구과학 자료를 다루므로 제조 물리 전반의 vocabulary로 그대로 채택하지 않는다.

## 4. D05–D10/D14: 재사용 구현의 장점과 경계

### 4.1 QUDTLib Java — 같은 데이터, 다른 구현

README의 관측 수치: 약 400 kB jar, unit 1,745개, quantity kind 881개, prefix 29개. 이는 README가 설명하는 라이브러리 규모이지 QUDT v3.1.11의 실측 개수가 아니다. Apache-2.0 소스. https://github.com/qudtlib/qudtlib-java ; https://github.com/qudtlib/qudtlib-java/blob/main/LICENSE .

획득은 Maven의 io.github.qudtlib:qudtlib 또는 소스 빌드이다. README에는 QUDT release 또는 tag/revision에서 빌드하는 방법, BigDecimal DECIMAL128 사용, unit/quantity kind 조회 API가 설명되어 있다. 실제 라이브러리 버전을 고정한 실행 결과: not found. 예: README의 38.5 °C → 101.3 °F를 NIST oracle로 독립 계산하여 비교한다. 출처: https://github.com/qudtlib/qudtlib-java .

[권고] qudtlib의 변환기가 우리 변환기와 같은 결과를 주는지 검사하되 같은 ontology에서 발생한 공통 계수 오류를 검출한 것으로 간주하지 않는다. Data generation과 application conversion을 나눠 QUDT snapshot이 바뀔 때 차이를 기록한다. 단위에 해당하는 종류 후보를 조회하는 기능과 edge를 허가하는 기능은 별개의 정책이어야 한다.

### 4.2 Pint — offset 오류를 재현 가능한 테스트로 전환

Hernan E. Grecco 및 기여자, Pint Python package, 저작권 파일 2012–; BSD 3-clause 형태. 출처: https://github.com/hgrecco/pint/blob/master/LICENSE ; 문서: https://pint.readthedocs.io/en/stable/user/nonmult.html .

Pint 문서는 offset unit에서의 산술 모호성을 오류로 처리하는 동작과 autoconvert_offset_to_baseunit 설정에 따라 허용되는 동작이 달라짐을 설명한다. 온도 간격을 위한 delta unit 및 두 상태점의 차이 결과도 지원한다. 설정에 따라 복합 degC 표현을 delta로 파싱하는 방식도 설명한다. 따라서 설정값을 테스트 환경과 함께 고정한다. 근거: https://pint.readthedocs.io/en/stable/user/nonmult.html .

공개 이슈의 재현 가치:

| 사건 | 관측된 내용 / 한계 |
|---|---|
| zobac, 2024-03-07, Pint #1949 | 0.22에서 되던 custom gauge-pressure 단위 변환 일부가 0.23으로 업데이트 후 DimensionalityError가 났다고 보고 |
| 입력 정의 | 일부 단위에 offset 101325 Pa(또는 해당 기준 단위로 환산한 수치)를 추가한 사용자 정의 단위 |
| 구체적인 재현 호출 | 1 atm을 inHg_gauge로 변환하는 예 |
| 상태 | 이슈 closed, #1952 연결 표시; PR 원문 안정 조회 실패, 수정된 배포 버전과 우리 환경에서의 재현 결과 not found |

원문: https://github.com/hgrecco/pint/issues/1949 ; 연결 PR: https://github.com/hgrecco/pint/pull/1952 . 이 문제는 정상 변환을 거부하는 회귀 사례이지 조용히 틀린 수치를 반환한 사고라는 뜻이 아니다. 사용자 예제의 고정 1 atm은 특정 가정하의 테스트용 datum이지 현장 일반값이 아니다.

[권고] 이 이슈의 최소 재현을 외부 라이브러리 회귀군으로 보관하고, 실제 엔진은 시변 reference를 별도 신호로 전달한다. custom unit offset으로 현장 기준압을 상수화하지 않는다. Pint의 is_compatible_with 결과나 차원만으로 torque와 energy를 구분하지 않는다. 전체 테스트 수/실제 설치 크기와 이 문제의 현대 버전 실패율: not found.

### 4.3 mp-units — 강한 타입 검사에서도 의미 없는 수치를 주면 허용될 수 있음

Mateusz Pusz 및 기여자, mp-units(C++20 이후), MIT. 공개 코드: https://github.com/mpusz/mp-units ; quick start(v2.4): https://mpusz.github.io/mp-units/2.4/getting_started/quick_start/ ; 현재 FAQ: https://mpusz.github.io/mp-units/latest/getting_started/faq/ .

공개 FAQ의 핵심은 이름 없는 N·m, J와 이름이 선언된 torque/mechanical_work의 구별이다. 문서 예에서 이름 없는 단위는 차원이 동일하므로 결합을 허용할 수 있으나 이름 있는 두 종류는 컴파일 검사로 구분한다. 버전별 암묵 변환 정책의 차이를 볼 수 있으므로 최신 페이지와 개발 HEAD를 혼용하지 않는다. 참고: https://mpusz.github.io/mp-units/HEAD/getting_started/faq/ .

이 자산은 다음 시험의 설계 템플릿이다.

~~~cpp
// 개념 예시; 선택한 mp-units 릴리스의 API에 맞춰 빌드해야 함.
auto tau = isq::torque(40 * N * m);
auto work = isq::mechanical_work(40 * J);
// 기대: 타입이 명시된 tau + work 컴파일 실패.
// 기대: 단위만 있는 표현이 라이브러리에서 통과하더라도
//       우리 엔진의 자동 연결 게이트는 unknown kind로 거부.
~~~

공개 FAQ 및 quantity specification conversions 설명: https://mpusz.github.io/mp-units/latest/getting_started/faq/ ; https://mpusz.github.io/mp-units/HEAD/users_guide/advanced_topics/quantity_spec_conversions/ .

상태점의 origin과 quantity point 또한 pressure datum의 내부 모델링에 참고 가능하다. 실제 시변 압력 센서 참조의 외부 FMI 연결 테스트는 not found. 특히 C++ 컴파일 성공으로 Python/TypeScript에서 import한 동적 모델의 타입 안전을 증명할 수 없다. 라이브러리 비교표는 유지관리자의 설명이지 모든 후보에 대한 독립 검증 연구가 아니다.

### 4.4 UnitsNet — 압력 reference와 온도차의 직접 코드 근거

Andreas Gullberg Larsen 및 기여자, UnitsNet, 확인 소스 MIT No Attribution. 공개 저장소 README는 master가 v6 prerelease를 대상으로 한다고 설명하므로 release 또는 commit 고정이 필요하다. https://github.com/angularsen/UnitsNet .

**ReferencePressure.cs** (193 lines, GitHub 화면 8.84 KB): https://github.com/angularsen/UnitsNet/blob/master/UnitsNet/CustomCode/Wrappers/ReferencePressure.cs .

코드는 absolute, gauge, vacuum을 분리하고 atmosphericPressure를 받는 생성자와 기본 1 atm을 사용하는 생성자를 둔다. 참조 간 변환은 absolute를 중간 값으로 사용한다. 절대압이 음수가 되는 입력에는 오류를 내는 분기가 있다. 같은 단위 내 환산의 핵심은 다음과 같이 정리된다.

$$
p_{abs}=p_g+p_r,\quad p_g=p_{abs}-p_r,\quad
p_{vac}=p_r-p_{abs}.
$$

모든 값 단위 Pa 등 동일 단위로 맞춘 뒤 적용한다. p_r은 해당 측정의 기준 압력이다. 여기서 vacuum은 해당 코드의 부호 정의이며 모든 제조사 표기를 대표하지 않는다. 이 식과 구현 근거: 위 ReferencePressure.cs.

[중요한 한계] 기본 1 atm을 제공하는 생성자는 해당 프로젝트의 사용 편의 정책이다. 우리 엔진의 자동 연결에서는 기본값 사용을 금지한다. 또한 atmosphericPressure 값 하나와 별도로 reference identity, 측정 위치, 시각, 불확실성, replay 이력을 보존해야 한다. 이들은 공개 구현을 그대로 사용하는 것이 아니라 우리 시스템의 요구를 추가하는 것이다. 해당 wrapper의 현장 오차·동적 reference 검증 데이터: not found.

**TemperatureDeltaTests.cs**: 공개 파일 blob SHA 72d0cafa0fce751cde047a56d745e09679bf59b0, 4,849 bytes. https://github.com/angularsen/UnitsNet/blob/master/UnitsNet.Tests/CustomCode/TemperatureDeltaTests.cs . 원문은 xUnit 시험 및 단위별 환산 기대값을 제공한다. 몇 가지 재구성:

| 소스 시험에서 추출한 연산 | 독립 기대값 | 어떤 의미를 검사하는가 |
|---|---:|---|
| 1 K 온도차 → °C 온도차 | 1 °C | offset 없음 |
| 1 K 온도차 → °F 온도차 | 1.8 °F | 역배율 |
| 10 J/(kg·K) × 6 K 간격 | 60 J/kg | 차이량과 비열역학 타입의 곱 시험(원문의 타입은 SpecificEntropy) |
| 3 kJ/K × 7 K 간격 | 21 kJ | Entropy × TemperatureDelta의 타입·산술 |
| 0.001 °C 간격 × 2 /°C | 0.002 | 열팽창계수 × 온도차 |
| 20 K 간격 / 2 s | 10 °C/s | 온도 변화율 |

이 표는 코드의 타입 및 산술 회귀를 설명하며 특정 열역학 과정에서 SΔT가 항상 실제 열량/에너지와 같다는 물리 법칙을 주장하지 않는다. 원문: 위 TemperatureDeltaTests.cs. 모델의 구성식에 대한 물리적 검증은 별도다.

[권고] 생성된 단위별 테스트의 구조처럼 새 단위/종류가 추가될 때 필요한 fixture가 비어 있으면 CI가 실패하게 한다. 양성만 있는 생성 테스트에서 끝나지 말고 동일 차원의 종류 불일치 fixture도 반드시 생성한다.

### 4.5 JSR 385 TCK 및 UDUNITS-2

Java Units of Measurement TCK의 라이선스 파일(Jean-Marie Dautelle, Werner Keil, Otavio Santana, 2005–2024)은 BSD 3-clause 형태다. https://github.com/unitsofmeasurement/unit-tck/blob/master/LICENSE . README는 Maven/Gradle dependency로 TCK를 연결하고 ServiceConfiguration을 구현하며 MINIMAL, FORMAT, BASE_QUANTITY, QUANTITY, QUANTITY_FORMAT, SPI, FULL 프로파일로 시험 범위를 구분한다고 설명한다. https://github.com/unitsofmeasurement/unit-tck .

이는 우리 엔진의 conformance profile을 명시적으로 분리하는 참고 자료다. TCK의 실제 현재 case 수, torque와 energy 간 모든 명시/암묵 변환 음성 시험, 동적 압력 datum 지원 범위는 not found. Java API 적합성 통과를 공장 물리 연결 허가와 동일시하지 않는다.

Unidata UDUNITS-2는 C library와 unit database, unit 문자열과 수치 변환 도구를 제공한다. https://github.com/Unidata/UDUNITS-2 . CF 문서는 순수 온도 단위와 복합 온도 단위를 UDUNITS가 다르게 가정하는 경우를 설명한다. https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html . 따라서 이를 독립 환산 비교에 사용할 수 있으나 실제 데이터 역할이 불명확한 경우의 기본 가정을 제품 연결 정책으로 승격하지 않는다. 이번 조사에서 구체적인 라이선스 원문, 버전별 단위 DB 크기, dedicated negative test 수는 not found.

## 5. D11–D13/D15: FMI 상호운용 시험을 실제 파일 수준으로 검토

### 5.1 Cross-Check 이용 조건과 시험 자산

Modelica Association FMI Cross-Check legacy 저장소에는 FMU, reference/input CSV, 옵션, importer 결과 및 검사 스크립트가 공개되어 있다. README 관측상 Cross-Check 절차 개편 중 임시 archive 상태라는 안내가 있다. https://github.com/modelica/fmi-cross-check ; 규칙 v4.1: https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md .

LICENSE.txt를 직접 읽었다. 공개 FMU의 사용 목적은 FMI Cross-Check 시험으로 제한되어 있고, 그 외 권리는 일반적으로 제공 업체에 유보되어 있다. 해당 파일의 재배포·변형·제품 번들 포함 허용 여부는 개별 조건을 추가 확인해야 한다. https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt . 따라서 Reference FMUs(BSD)와 Cross-Check vendor binary(시험 용도 제한)를 명확히 구별한다.

Git tree API의 recursive 조회는 55,381개 tree/blob 레코드를 반환했으나 truncated=true였다. 이 수를 저장소 총 파일 수나 유일 benchmark 수라고 제시하지 않는다. 출처: https://api.github.com/repos/modelica/fmi-cross-check/git/trees/master?recursive=1 . 전체 사례 수, 완전한 최신 importer별 의미 커버리지: not found.

### 5.2 실제 FMI 2.0 CS 사례 A: ControlledTemperature

Modelica Standard Library 모델, Dymola 2019FD01, FMI 2.0 CS, win64 저장 경로(README는 win32/win64 표기), FMUChecker 2.0.2b3. README의 Known Errors 란은 비어 있다. 이것은 무결함 검증을 의미하지 않는다.

원문 디렉터리: https://github.com/modelica/fmi-cross-check/tree/master/fmus/2.0/cs/win64/Dymola/2019FD01/ControlledTemperature

| 파일 | GitHub contents metadata size (bytes) | 내용 확인 |
|---|---:|---|
| ControlledTemperature.fmu | 1,779,536 | 바이너리 미다운로드 |
| ControlledTemperature_ref.csv | 399,144 | CSV 원문 읽음, header 제외 10,038행 |
| ControlledTemperature_ref.opt | 75 | 실행 옵션 확인 |
| ReadMe.txt | 438 | 모델, exporter, 플랫폼, 검사기 확인 |

API: https://api.github.com/repos/modelica/fmi-cross-check/contents/fmus/2.0/cs/win64/Dymola/2019FD01/ControlledTemperature?ref=master ; CSV: https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/win64/Dymola/2019FD01/ControlledTemperature/ControlledTemperature_ref.csv ; 옵션: https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/win64/Dymola/2019FD01/ControlledTemperature/ControlledTemperature_ref.opt ; 설명: https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/win64/Dymola/2019FD01/ControlledTemperature/ReadMe.txt .

CSV 헤더: time, heatCapacitor_T, switch_Controll. 첫 행 time=0, heatCapacitor_T=20, switch_Controll=0. 마지막 행 time=10, heatCapacitor_T=49.277008056640625, switch_Controll=0. CSV는 해당 두 변수의 단위나 quantity kind를 헤더 자체로 확정해 주지 않는다. 따라서 20을 Celsius인지 Kelvin인지 자동으로 추정하지 않는다.

CSV blob SHA: 3409629ec8c66a0683dbee9a880bbdc9d7a4bce1. 옵션의 StartTime=0, StopTime=10, StepSize=0, RelTol=1e-4, OutputIntervalLength=0.001이다. StepSize=0을 0초 고정 step 실행이라고 해석하지 않고 Cross-Check 규칙과 사용 도구가 해석하는 기본값/옵션으로 처리한다. 출력 행 수가 균일 격자의 단순 계산과 다르므로 실제 CSV 시각을 그대로 사용한다. 이벤트 여부 및 내부 적분 방식 세부: 바이너리 미조회로 not found.

[검증 가능] importer가 주어진 FMU를 실행하여 공개 trajectory를 재현하는지, metadata를 읽어 기록하는지. [검증 불가] 해당 FMU의 offset unit 선언, 온도점/간격 오접속 거부 및 실험 온도 정확도. 이들은 modelDescription.xml 추출 및 별도 fixture가 필요하다.

### 5.3 실제 FMI 2.0 CS 사례 B: CoupledClutches

동일 exporter Dymola 2019FD01, FMI 2.0 CS, win64 저장 경로. 원문 디렉터리: https://github.com/modelica/fmi-cross-check/tree/master/fmus/2.0/cs/win64/Dymola/2019FD01/CoupledClutches .

| 파일 | size (bytes) | 내용 확인 |
|---|---:|---|
| CoupledClutches.fmu | 1,816,763 | 바이너리 미다운로드 |
| CoupledClutches_in.csv | 32,739 | 존재·크기 확인, 내용 전체 미조회 |
| CoupledClutches_ref.csv | 149,202 | CSV 원문 읽음, header 제외 1,522행 |
| CoupledClutches_ref.opt | 76 | 옵션 읽음 |
| ReadMe.txt | 432 | 설명 읽음 |

API: https://api.github.com/repos/modelica/fmi-cross-check/contents/fmus/2.0/cs/win64/Dymola/2019FD01/CoupledClutches?ref=master ; CSV: https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/win64/Dymola/2019FD01/CoupledClutches/CoupledClutches_ref.csv ; input: https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/win64/Dymola/2019FD01/CoupledClutches/CoupledClutches_in.csv ; 옵션: https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/win64/Dymola/2019FD01/CoupledClutches/CoupledClutches_ref.opt ; README: https://github.com/modelica/fmi-cross-check/blob/master/fmus/2.0/cs/win64/Dymola/2019FD01/CoupledClutches/ReadMe.txt .

헤더: time, J1_w, J2_w, J3_w, J4_w. 첫 행 (0,10,0,0,0), 마지막 행의 time=1.5, J1_w=3.245373010635376, 나머지 세 값은 2.465193510055542. CSV 자체에 단위 메타데이터가 없어 각속도 단위는 XML 없이 확정하지 않는다. CSV blob SHA ca228afce363b8c45503b4165a164e8050c54f3e. 옵션 StartTime=0, StopTime=1.5, StepSize=0, RelTol=1e-4, OutputIntervalLength=0.001.

[검증 가능] 입력 trajectory 및 회전계 결과의 실행 비교. [검증 불가] torque와 energy를 연결하는 오류를 importer가 거부하는지 여부. 공개 결과 파일에서 torque/energy 종류 음성 사례, 실제 XML의 unit/quantity declarations, 이 사례를 우리 importer로 실행한 결과: not found.

### 5.4 Reference FMUs는 수정 가능한 최소 사례의 출발점

Modelica Association Project FMI, 공개 Reference FMUs 소스 BSD-2-Clause. README 모델 목록: BouncingBall, Dahlquist, Feedthrough, Resource, Roberts, Stair, StateSpace, VanDerPol. 획득: https://github.com/modelica/Reference-FMUs ; releases: https://github.com/modelica/Reference-FMUs/releases .

Feedthrough의 실제 FMI2.xml과 FMI3.xml을 GitHub에서 읽었다.

| 항목 | FMI 2.0 소스 | FMI 3.0 소스 |
|---|---|---|
| 파일 | https://github.com/modelica/Reference-FMUs/blob/main/Feedthrough/FMI2.xml | https://github.com/modelica/Reference-FMUs/blob/main/Feedthrough/FMI3.xml |
| 조회 blob SHA | 866a755387d987d71444d3288ed105575e778909 | ed4d33910d20c6efa50d2eefae41fee38d2b0c88 |
| 기능 | ME/CS, 여러 변수 타입 및 상태 저장 관련 capability | ME/CS, 상태 저장·serialize capability, event mode 등 |
| unit fixture | UnitDefinitions 및 특정 offset/datum/kind 연결을 위한 선언을 확인하지 못함 | UnitDefinitions 없는 Feedthrough 템플릿 |

그대로 받아 수치 전달을 시험하고, BSD 라이선스 조건을 유지한 파생 fixture에서 단위 정의, 타입 선언, 참조 manifest를 추가하는 것이 좋다. 기존 원본을 변경하지 않으며 동일 수치 결과를 산출하는 원본과 파생본을 분리한다. 각 버전의 modelDescription.xml schema를 따로 적용한다. 참고: https://fmi-standard.org/docs/3.0.2/ ; https://github.com/modelica/Reference-FMUs .

빌드 예(README 근거, 실행하지 않음):

~~~sh
git clone https://github.com/modelica/Reference-FMUs.git
cd Reference-FMUs
# 도입 시 검토한 release tag 또는 commit을 checkout
cmake -B build .
cmake --build build
~~~

FMU 수와 바이너리 크기, 이번 환경에서 빌드 성공 여부: not found.

### 5.5 FMPy 및 SSP 재현 경계

FMPy는 FMI 1/2/3, ME/CS 실행 기능을 제공하는 Python 도구이다. 코드 BSD-2-Clause, GUI 자료 일부는 별도 라이선스. https://github.com/CATIA-Systems/FMPy ; https://github.com/CATIA-Systems/FMPy/blob/main/LICENSE.txt .

공개 release v0.3.23 기록에는 pytest로 테스트 변환, Reference FMUs 0.0.37 사용이 명시되어 있다. https://github.com/CATIA-Systems/FMPy/releases/tag/v0.3.23 . 이처럼 runner와 FMU 버전을 함께 기록한다. 특정 release의 모든 시험을 통과했다는 주장은 하지 않는다.

FMPy tests/test_ssp.py는 환경변수 SSP_STANDARD_DEV에 의존하여 해당 예제를 읽고, 일부 사례는 win32가 아니면 skip하도록 작성되어 있다. 실제 파일 GitHub 표시 157 lines, 7.33 KB. https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_ssp.py . 예제의 skip은 통과가 아니다.

SSP 표준 소스는 XML schema BSD-2-Clause, 문서 CC BY-SA 4.0으로 배포한다. https://github.com/modelica/ssp-standard . SSP 2.0은 자동 unit conversion과 별도 transformation을 다루므로 변환을 두 번 적용하는 오류를 별도 회귀로 검사한다. https://ssp-standard.org/docs/2.0/ .

[권고] 실행 실험의 단위는 (runner version, FMU hash, XML hash, FMI version, ME/CS, OS/arch, input hash, reference hash, options hash, license) 튜플이다. FMPy로 dump와 simulation을 수행하더라도 의미 연결의 allow/deny는 제품 게이트에서 별도 검증한다.

### 5.6 연구/공개 상호운용 시험 결과의 해석

기존 X038이 인용한 Christian Bertsch, Awad Mukbil, Andreas Junghanns (2017), Improving Interoperability of FMI-supporting Tools with Reference FMUs, Proceedings of the 12th International Modelica Conference, pp. 533–540, DOI 10.3384/ecp17132533은 당시 실제 tool별 검증과 positive 사례 중심의 한계를 보고했다. 이번에는 기존 보고서에 있는 수치를 반복하지 않고 공개 소스와 actual artifact 확인을 추가했다. https://doi.org/10.3384/ecp17132533 .

공개 benchmark 제출 및 적합성 시험은 실험 재현의 좋은 수단이나 경쟁 순위 또는 모든 의미 연결을 포괄한 평가와는 다르다. 오프셋/기준압/토크-에너지 semantic rejection을 함께 평가하는 공개 challenge/competition, 공개 leaderboard와 개별 negative test corpus: **not found**. 특정 최신 FMI importer의 실제 silent invalid rate도 not found. Cross-Check를 그러한 대회로 오인하지 않는다.

## 6. 공개 자산을 우리 엔진의 판정 명세로 연결하는 방법

이 절의 연결 정책과 테스트 데이터는 본 연구의 제안이다. 기존 X038의 predicate 전체를 반복하는 대신 외부 자료가 판정 항목별로 어떻게 들어오는지 구체화한다.

### 6.1 연결 메타데이터와 차원

차원 벡터 basis를 (M,L,T,I,Θ,N,J_lum)로 선언하고, FMI의 rad 지수 등 추가 표지를 별도로 보존한다. 다음은 공식 단위식으로부터의 산술 값이다.

| 쌍 | D | 필수 추가 증거 |
|---|---|---|
| K 온도점 / K 온도간격 | (0,0,0,0,1,0,0) | QUDT kind 후보, CF/FMI의 valueRole |
| Pa 절대압 / Pa 게이지압 / Pa 차압 | (1,-1,-2,0,0,0,0) | kind + reference identity + 방향 + 시간 |
| J 에너지 / N·m 토크 | (1,2,-2,0,0,0,0) | 이름 있는 kind + 축/shape |
| kg/kg dry / kg/kg wet | (0,0,0,0,0,0,0) | 분모 및 물질 기준 |

근거: https://jcgm.bipm.org/vim/en/1.7.html ; https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html ; https://fmi-standard.org/docs/3.0.2/ ; https://mpusz.github.io/mp-units/latest/getting_started/faq/ .

최소 호환성 술어(권고):

$$
C(s,t)=D(s,t)\land K(s,t)\land R(s,t)\land U(s,t)\land F(s,t)\land M(s,t).
$$

D: 정규화 차원 일치, K: 승인 kind 관계, R: 값 역할 및 datum/방향, U: 허가된 단위 변환과 그 유효성, F: causality 및 물리 포트의 역할, M: 필수 metadata 완결·충돌 없음. Boolean true는 필수 증거가 모두 있는 경우에만 부여한다.

| predicate | 외부 자산으로 검사할 수 있는 부분 | 외부 자산에 없는 내부 계약 |
|---|---|---|
| D | QUDT dimensionvector, FMI BaseUnit, UCUM 문법/차원 | basis 매핑, 추가 angle 의미 |
| K | QUDT kind 및 mp-units typed 예제 | 모델 manifest의 실제 kind, 명시적 승인 mapping |
| R | CF 온도 metadata, FMI relativeQuantity, UnitsNet 참조 분리 | reference sensor ID, 실제 기준값·시각·방향 |
| U | NIST 수치표, UCUM, Pint/QUDTLib | 변환 책임자·표 버전·오차 정책 |
| F | FMI causality, Modelica connector 역할 | 실제 face/port 관계 |
| M | QUDT SHACL, FMI XSD, CF conformance | 결측 거부 및 여러 공급자의 metadata 충돌 |

관련 원문: https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://ucum.org/docs/functional-tests ; https://fmi-standard.org/docs/3.0.2/ ; https://specification.modelica.org/maint/3.6/connectors-and-connections.html ; https://cfconventions.org/Data/cf-documents/requirements-recommendations/conformance-1.13.html ; https://github.com/angularsen/UnitsNet/blob/master/UnitsNet/CustomCode/Wrappers/ReferencePressure.cs .

### 6.2 참조 상태와 계수 이전 가능성

게이지압의 보정이 시간에 따라 달라지는 경우

$$
p_{abs}(t)=a_g x_g(t)+p_r(t).
$$

x_g는 원 단위의 게이지 수치, a_g는 Pa/원 단위, p_r(t)는 Pa이다. 다른 reference A,B 사이를 바꾸는 식은 동일 물리 상태와 동일 시각에 대해

$$
p_{g,B}=p_{g,A}+p_{r,A}-p_{r,B}
$$

이다. 이 식은 UnitsNet의 absolute 중간 변환과 QUDT GaugePressure의 정의에서 유도한 것이다. 출처: https://github.com/angularsen/UnitsNet/blob/master/UnitsNet/CustomCode/Wrappers/ReferencePressure.cs ; https://qudt.org/vocab/quantitykind/GaugePressure.html .

실측 압력의 불확실성을 고려할 때 두 입력을 단순 합하는 선형 변환이라면

$$
u^2(p_{abs})=u^2(p_g)+u^2(p_r)+2\operatorname{cov}(p_g,p_r).
$$

u는 표준불확실성 Pa, cov는 Pa²이다. 이는 합의 분산 전개로부터 나온 수학적 귀결이다. 둘이 독립일 때만 공분산 항이 0이다. 이 식의 시험용 수치는 본 보고서에서 생성할 수 있지만 실제 센서 공분산, 유효 범위, 불확실성의 공개 paired dataset은 not found. 수치 전환만으로 공통 엔진의 실험 정확도를 인정하지 않는다.

변환표 이전 조건: (1) kind·role 동일, (2) unit definition 및 reference convention 동일, (3) coefficient 방향·정밀도 일치, (4) 필요 시 상태 의존 입력과 domain을 모두 보유, (5) 버전 고정. 조건을 충족하지 못하는 inHg 정의 혼용, 온도 복합 단위, 참조압 생략은 reject 또는 explicit adapter 대상으로 한다. 근거: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://github.com/qudt/qudt-public-repo/releases ; https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html .

## 7. 새로 구축할 공개 근거 기반 fixture — 최소 확장 세트

아래는 기존 원문의 대규모 fixture 목록을 다시 나열하는 대신, 새로 발견한 외부 자산과 결함을 직접 연결한 추가 시험이다. 수치는 NIST/CF/공개 코드에서 도출하거나 명시적으로 선택한 합성 입력이다. 실제 엔진 실행 결과가 아니다.

양성은 의미 계약이 확인되고 수치까지 맞아야 한다. 음성은 실행 전 또는 명시한 runtime guard에서 실패해야 한다. runtime domain은 필요 시 정준 단위에서 판단한다.

| ID | 입력 및 상황 | 기대 결과 | 원천 근거 |
|---|---|---|---|
| DT-01 | CF 온도 on_scale, 25 °C | 298.15 K | https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| DT-02 | 동일 standard_name/degC, role difference, 25 °C | 25 K 차이 | 위 CF 및 NIST URL |
| DT-03 | 동일 standard_name/degC, role unknown/결측 | BLOCK_METADATA, 값 전송 0회 | 위 CF URL |
| DT-04 | 25 °C 상태 ± 2 °C 표준불확실성 | 298.15 K ± 2 K | 위 CF 및 NIST URL |
| DT-05 | 18 °F 차이 | 10 K 차이 | https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| DT-06 | 32 °F 상태점에 QUDT pre-offset을 FMI post-offset으로 복사한 변이 | 오차 검출, 배포 차단 | https://qudt.org/vocab/unit/DEG_F ; https://fmi-standard.org/docs/3.0.2/ |
| DT-07 | 온도 상태와 kg/m²의 곱만 입력 | BLOCK_NEEDS_COMPONENTS (온도 원점 이동 시) | https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html |
| DT-08 | 20 K 차이 / 2 s | 10 K/s | https://github.com/angularsen/UnitsNet/blob/master/UnitsNet.Tests/CustomCode/TemperatureDeltaTests.cs |
| DT-09 | delta_degC와 온도점 연결, 라이브러리 relaxed 옵션 on | 엔진 의미 게이트 REJECT_ROLE 유지 | https://pint.readthedocs.io/en/stable/user/nonmult.html |
| DP-01 | gauge −90 kPa, reference 100 kPa(abs) | 10 kPa(abs), 명시적 adapter | https://github.com/angularsen/UnitsNet/blob/master/UnitsNet/CustomCode/Wrappers/ReferencePressure.cs |
| DP-02 | 동일 gauge −90 kPa, 다른 reference 95 kPa(abs) | 5 kPa(abs) | 위 UnitsNet URL |
| DP-03 | gauge −90 kPa, reference 없음, 라이브러리 기본 1 atm | BLOCK_REFERENCE, 기본값 미적용 | 위 UnitsNet URL |
| DP-04 | gauge −105 kPa, ref 100 kPa(abs) | 결과 −5 kPa(abs), vacuum pump domain REJECT | 위 UnitsNet URL |
| DP-05 | 같은 p_abs=120 kPa, ref A=100, ref B=95 kPa | gauge A=20 kPa, gauge B=25 kPa; 직접 연결 거부, explicit adapter 허가 | 위 UnitsNet URL |
| DP-06 | gauge −90 kPa 고정, ref t0=100, t1=95 kPa | 10, 5 kPa(abs); restore 후 재현 | 위 UnitsNet URL |
| DP-07 | DP-06에서 t1에 t0 참조 사용(허용 freshness 위반) | E_STALE_REFERENCE | 위 UnitsNet URL; 시간 정책은 제안 |
| DP-08 | Pint 0.22/0.23 issue 재현 | 회귀 결과 기록; 성공 여부를 단정하지 않음 | https://github.com/hgrecco/pint/issues/1949 |
| DK-01 | 이름 있는 torque 40 N·m → energy 40 J | REJECT_KIND | https://mpusz.github.io/mp-units/latest/getting_started/faq/ |
| DK-02 | 이름 없는 N·m → 이름 있는 Torque | BLOCK_METADATA(라이브러리 허용 여부와 무관) | 위 mp-units URL |
| DK-03 | 40 N·m 일정 축 토크, 명시적 회전각 2 rad | work 80 J; 직접 변환 불허 | https://qudt.org/vocab/quantitykind/Torque.html ; https://fmi-standard.org/docs/3.0.2/ |
| DU-01 | UCUM 3-106, 6.3 s/mm² | 6,300,000 s/m² | https://github.com/FHIR/Ucum-java/blob/master/src/test/resources/UcumFunctionalTests.xml |
| DU-02 | UCUM 1-102 m/ | parser REJECT | 위 UCUM XML URL |
| DU-03 | Cel을 special unit인 채로 거듭제곱, UCUM 문법 경로 | parser REJECT | https://github.com/lhncbc/ucum-lhc/blob/master/CHANGELOG.md |
| DU-04 | 변환 multiplier 0인 레코드 | registry REJECT; 참조 불가 단위를 지원한다고 표시하지 않음 | https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 |
| DU-05 | QUDT의 구버전 IonConcentration/IonDensity exactMatch를 신버전 mapping에 혼용 | registry migration BLOCK | 위 QUDT 릴리스 URL |
| DU-06 | 1 inHg의 32 °F와 60 °F 정의 혼용 | E_UNIT_DEFINITION_AMBIGUOUS | https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| DF-01 | FMI2 Feedthrough 파생본의 declaredType 단위, source degC point → sink K point | 독립 oracle과 일치, offset 1회 | https://github.com/modelica/Reference-FMUs/blob/main/Feedthrough/FMI2.xml ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| DF-02 | FMI3 Feedthrough 파생본의 같은 K 차원, relativeQuantity 불일치 | compile REJECT, FMU 호출 0회 | https://github.com/modelica/Reference-FMUs/blob/main/Feedthrough/FMI3.xml ; https://fmi-standard.org/docs/3.0.2/ |
| DF-03 | FMI3 파생본에서 gauge Pa → absolute Pa, BaseUnit 동일 | reference 없으면 REJECT | 위 FMI3 source/spec URL ; https://github.com/angularsen/UnitsNet/blob/master/UnitsNet/CustomCode/Wrappers/ReferencePressure.cs |
| DF-04 | FMI3 파생본에서 torque/energy BaseUnit 동일 | REJECT_KIND | https://fmi-standard.org/docs/3.0.2/ ; https://mpusz.github.io/mp-units/latest/getting_started/faq/ |
| DF-05 | SSP 자동 변환 + 엔진 변환을 둘 다 적용한 변이 | 중복 변환 검출 | https://ssp-standard.org/docs/2.0/ |
| DF-06 | 동일 snapshot을 복원했으나 QUDT/manifest hash가 달라짐 | replay 계약 불일치로 차단 | https://github.com/qudt/qudt-public-repo/releases ; https://github.com/modelica/Reference-FMUs/blob/main/Feedthrough/FMI3.xml |

위 표의 “위 URL”은 해당 그룹의 같은 명시된 원문을 지칭한다. 재현 패키지에는 각 fixture에 실제 URL 전체를 저장한다. DF는 공개 완성 fixture가 아니라 Reference FMUs를 바탕으로 새로 만들어야 할 시험이다.

### 7.1 기계 판독 가능한 시험의 예

아래 JSONL 6행은 최소 형태의 제안이며 제품 코드나 별도 테스트 파일을 실제 생성/수정하지 않았다. 데이터 출처는 각 행에 직접 기록한다. 포트 metadata boilerplate는 실제 구현에서 반드시 추가한다.

~~~jsonl
{"id":"DT-01","from":{"kind":"TemperaturePoint","unit":"degC","role":"point","value":25},"to":{"kind":"TemperaturePoint","unit":"K","role":"point"},"expect":{"status":"ALLOW","value":298.15},"source":"https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9"}
{"id":"DT-03","from":{"kind":"Temperature","unit":"degC","role":"unknown","value":25},"to":{"kind":"TemperaturePoint","unit":"K","role":"point"},"expect":{"status":"BLOCK_METADATA","setCalls":0,"stepCalls":0},"source":"https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html"}
{"id":"DP-02","from":{"kind":"GaugePressure","unit":"kPa","value":-90,"referenceId":"ambient-B"},"adapter":{"type":"GaugeToAbsolute","referenceId":"ambient-B","referenceValue":95000,"referenceUnit":"Pa"},"to":{"kind":"AbsolutePressure","unit":"Pa","referenceId":"vacuum"},"expect":{"status":"ALLOW_EXPLICIT_ADAPTER","value":5000},"source":"https://github.com/angularsen/UnitsNet/blob/master/UnitsNet/CustomCode/Wrappers/ReferencePressure.cs"}
{"id":"DP-03","from":{"kind":"GaugePressure","unit":"kPa","value":-90},"to":{"kind":"AbsolutePressure","unit":"Pa","referenceId":"vacuum"},"expect":{"status":"BLOCK_REFERENCE","setCalls":0,"stepCalls":0},"source":"https://github.com/angularsen/UnitsNet/blob/master/UnitsNet/CustomCode/Wrappers/ReferencePressure.cs"}
{"id":"DK-01","from":{"kind":"Torque","unit":"N.m","value":40,"axis":"X"},"to":{"kind":"Energy","unit":"J"},"expect":{"status":"REJECT_KIND","setCalls":0,"stepCalls":0},"source":"https://mpusz.github.io/mp-units/latest/getting_started/faq/"}
{"id":"DU-04","registryEntry":{"unit":"test-fixture","multiplier":0},"expect":{"status":"REJECT_INVALID_CONVERSION"},"source":"https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11"}
~~~

정답지는 test generator와 production converter가 같은 구현을 호출하지 않도록 한다. 이 예시의 status 문자열은 프로젝트 제안이며 기존 에러 코드 계약에 맞게 매핑할 수 있다.

### 7.2 실제 라이브러리와 비교하는 절차

1. 권위 수치 oracle은 NIST에서 독립 전사한 fraction/decimal로 계산한다.
2. UCUM XML은 데이터 파일 그대로 별도 runner에서 읽고 parser/conversion별 합격 수를 기록한다. 정밀도는 해당 fixture 계약에 맞춘다.
3. QUDT snapshot을 파싱하고 동일한 tag에서 unit 및 quantity kind graph를 읽는다.
4. 가능한 경우 Pint/UCUM-LHC/UDUNITS와 같은 독립 데이터 계통의 환산 결과를 비교하고, QUDTLib는 동일 데이터 계통의 구현 비교로 분류한다.
5. mp-units/UnitsNet의 타입 분리와 reference 계산 사례를 제품의 negative edge test로 이식한다.
6. FMI 2/3 Feedthrough 파생 FMU source/sink를 만들고 XML 및 manifest를 함께 고정한다.
7. 실제 Cross-Check 사례의 라이선스/플랫폼을 확인한 뒤 별도 회귀 프로파일에서 reference trajectory를 비교한다.
8. parser 성공 또는 external runner의 성공을 semantic success로 대체하지 않고, 거부 사례에서 get/set/step/상태 변경을 계측한다.

근거: https://ucum.org/docs/functional-tests ; https://github.com/qudt/qudt-public-repo/blob/v3.1.11/README.md ; https://github.com/qudtlib/qudtlib-java ; https://pint.readthedocs.io/en/stable/user/nonmult.html ; https://github.com/lhncbc/ucum-lhc ; https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md .

### 7.3 사전에 고정할 평가 지표

다음은 본 프로젝트의 제안 기준이지 공개 표준이 보장하는 산업 합격률이 아니다.

$$
A=\frac{n_{positive,correct}}{N_{positive}},\qquad
R=\frac{n_{negative,blocked}}{N_{negative}},\qquad
S=n_{negative,executed},
$$

$$
M=\frac{n_{mutants,killed}}{N_{valid\ mutants}},\qquad
C_{meta}=\frac{n_{ports,complete}}{N_{ports,required}}.
$$

양성 correct는 정확한 허용 판정과 기대 수치 비교를 모두 만족해야 한다. 음성 blocked는 기대하는 단계에서 실행 전에 차단되거나 명시된 runtime guard가 원자성 계약을 준수한 경우에만 센다. S는 조용히 잘못 실행된 사례 수; N은 사전 등록 분모, skip도 별도로 계수한다. A=R=1, S=0, 필수 M=1을 초기 gate로 제안한다. 미실행 테스트는 pass가 아니다.

수치 비교는

$$
|y-y_*|\le \epsilon_{abs}+\epsilon_{rel}|y_*|
$$

로 하고 epsilon_abs는 타깃 단위, epsilon_rel은 무차원이다. 정확한 산술 fixture의 오차 정책과 공개 Cross-Check reference trajectory의 허용 기준, 실제 계측의 불확실성/물리 정확도 기준을 각각 별도 설정한다. 단위 정의가 정확한 경우의 합성 float64 tolerance 초기안으로 1e-9 (해당 단위), 1e-12 (상대)를 제안하지만 실험 공차가 아니고 현재 제품에서 측정한 값도 아니다. NIST 표가 반올림된 경우 그 정밀도에 맞춘 별도 oracle을 사용한다.

Cross-Check trajectory에서 동일 시각의 값 비교가 가능할 때에 한해 다음을 별도 보고한다.

$$
RMSE=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2}.
$$

n은 실제로 정렬한 표본 수, RMSE는 변수의 단위이다. 이벤트 전후 같은 시각의 중복과 불연속 값 처리, 보간 정책을 사전에 정한다. 이 식은 단순 비교 지표이며 Cross-Check 공식 pass 알고리즘과 같다고 주장하지 않는다. Cross-Check의 규칙 및 옵션: https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md . 일반 FMI 3.0.2 규격: https://fmi-standard.org/docs/3.0.2/ .

변이 시험의 우선 대상은 QUDT 0 multiplier 허용, offset 순서 오류, delta offset 적용, default 1 atm 추가, gauge reference ID 삭제, kind 비교 삭제, parser correction 자동 승인, SSP 이중 변환, skip=pass, metadata 누락 허용이다. 관련 공개 실패의 구체적 근거: https://github.com/qudt/qudt-public-repo/releases ; https://github.com/hgrecco/pint/issues/1949 ; https://github.com/lhncbc/ucum-lhc/blob/master/CHANGELOG.md ; https://mpusz.github.io/mp-units/latest/getting_started/faq/ ; https://ssp-standard.org/docs/2.0/ .

## 8. 엔진 재현성, 실험 정확도 및 도입 순서

### 8.1 재현 패키지의 매니페스트

다음 구조는 향후 구현 권고이며 이번 커밋에는 보고서만 추가한다.

~~~text
evidence/
  source-lock.json          # URI, license, commit/tag/blob SHA, sha256, size
  oracle-nist.jsonl         # 독립 전사 및 반올림/역할 계약
  ucum/                     # 원본 XML + count manifest + 실행 결과
  qudt/                     # 단일 release graph 및 mapping diff
  cf-metadata/              # 역할/unknown/불확실성 fixture
  typed-connect/            # positive, negative, mutants
  fmi2/ fmi3/               # 공개 BSD 템플릿 기반 파생 모델 + metadata
  cross-check-local/        # 사용 조건을 확인한 외부 FMU 경로; 무단 재배포 금지
  results/                  # tool versions, platform, denominators, pass/fail/skip
~~~

실제 hash를 얻지 못한 자료는 not found 상태로 기록하고 검증용 artifact lock을 완료했다고 주장하지 않는다. public URL만 있고 다운로드 가능한 binary가 없거나 라이선스가 미확정이면 후보 상태에 둔다. 원천별 라이선스 근거는 §1 및 https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt 참조.

### 8.2 우리 프로젝트에 미치는 영향

| 공정/엔진 경계 | 추가 증거와 실험 |
|---|---|
| 진공 pump-down | UnitsNet 참조 분리식에서 가져온 합성 압력 fixture, 기준압 누락/시변 참조 및 restore 시 검사 |
| 접촉 열망/열처리 | CF 역할 metadata, UnitsNet TemperatureDelta, NIST offset oracle로 열역학 온도점과 차이량 분리 |
| 다공성 건조 | 온도 uncertainty의 role 및 물질량/질량분율 기준 관리. CF와 QUDT 구조는 참고하되 건조 자체의 정확도 증거 아님 |
| 배관 네트워크 | 절대압과 section pressure drop의 부호 및 방향 분리. UCUM을 parser 회귀에 사용 |
| 반응/흡착 | QUDT 릴리스의 ion concentration/ion density 수정 사례에서 같은 계열 이름의 mapping 변경을 검출; 실제 species/flux 계약 별도 |
| CAD/STEP → model composition | geometry가 제시한 연결 후보에 의미 계약을 필수 부여. unit library 또는 XSD 통과만으로 승인하지 않음 |
| 설정값 탐색·저장/복원 | 고정 registry, reference, FMU/source manifest의 해시와 실행 결과를 함께 관리 |
| 실측 피드백 | 온도점과 표준불확실성의 변환 분리 및 reference sensor 불확실성/시간 보존. 실제 장비 교정·실험은 별도 수행 |

관련 근거: https://github.com/angularsen/UnitsNet/blob/master/UnitsNet/CustomCode/Wrappers/ReferencePressure.cs ; https://github.com/angularsen/UnitsNet/blob/master/UnitsNet.Tests/CustomCode/TemperatureDeltaTests.cs ; https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html ; https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 ; https://ucum.org/docs/functional-tests ; https://fmi-standard.org/docs/3.0.2/ .

### 8.3 우선순위

P0: NIST 독립 산술 oracle, CF metadata 역할, explicit reference 및 named kind를 우선 고정. mandatory negative fixture를 통해 silent invalid=0의 설계 목표를 CI로 검사.

P1: QUDT v3.1.11 ZIP을 실제 확보하여 checksum, class/entry count, 필요한 kind/unit whitelist, 릴리스 변경점의 회귀 확인. UCUM XML 573 case 요소의 실행 프로파일 및 분모를 고정.

P2: UnitsNet/MP-units의 타입·참조 설계를 참조해 runtime typed validator를 작성하고, 별도 라이브러리 변환기를 oracle과 대조. 서로 다른 데이터 계통을 구별.

P3: BSD Reference FMUs에서 FMI 2/3 양성·음성 파생 사례를 빌드하여 실제 importer에 연결. FMPy는 검증용 비교 실행기, SSP는 변환 책임 중복 확인.

P4: vendor Cross-Check 사례는 이용권과 플랫폼이 허용되는 환경에서만 실행 회귀. 실제 공장 실측의 pressure datum, 교정 이력, 물성 및 이전에 정한 허용오차로 물리 정확도를 독립 평가.

위 우선순위는 사용자가 별도 확정한 일정이 아니라 보고서의 권고다. 이 작업의 통과만으로 성숙도 65/100을 몇 점 올릴 수 있는지 또는 독립 실험 정확도 0건을 변경할 수 있는지는 not found.

## 9. 공개 자료의 한계 및 미확인 항목

| 요청 범주 | 조사 결과 |
|---|---|
| QUDT 고정 release의 실제 SHA-256, TTL 전체 triple/kind/unit 개수, SHACL 실행 결과 | not found; asset API와 tag/license만 확인 |
| NIST B.9의 공식 기계판독 conformance corpus, 전수 행 count, 모든 공정 센서의 보편 계수 범위 | not found |
| UCUM XML | 실제 원문과 태그 계수 확인, XML 시험 실제 실행 결과 not found; 세 가지 의미 오류의 전용 negative coverage not found |
| CF | 온도 metadata 규약과 공개 table 확인; 고정 v95 XML 파일 개수/크기/정확한 재배포 라이선스 확인 not found |
| Pint gauge offset 회귀 | 공개 이슈 확인; PR 상세 안정 조회 및 수정 release와 현재 버전 실험 결과 not found |
| mp-units, UnitsNet, QUDTLib, TCK, UDUNITS | 공개 코드/문서 일부 확인; 전체 conformance case 수, 설치 및 실행 성능, 독립적인 실패율 not found |
| FMI Cross-Check | 실제 옵션/CSV, 파일 크기 확인; binary XML 추출, 실행 결과, 현재 importer별 정확한 semantic rejection coverage not found |
| SSP/FMI conformance | offset, gauge datum, torque vs energy 세 범주를 통합한 공개 전용 negative FMU fixture, competition/leaderboard not found |
| 실제 압력 센서의 paired gauge/reference/absolute 데이터와 동시각 교정·불확실성 | 요청된 모든 필드를 갖춘 공장용 공개 실험 corpus not found |
| 우리 공통 엔진 자체의 실행 결과, 성능, 실측 정확도, 기존 코드 포트 현황 | 미수행/not found |

이번 자료 선택은 공개적으로 읽을 수 있는 소스/데이터를 중심으로 한 것이다. 일부 web URL은 캐시 오류였지만 GitHub 플러그인으로 해당 파일의 정확한 경로 및 본문을 조회한 경우는 그 근거를 명시했다. 조회하지 않은 바이너리 또는 패키지의 실행 결과를 추정하지 않았다. not found는 제한된 이번 조사에서 확인되지 않았다는 뜻이지 자료가 세상에 존재하지 않는다는 단정이 아니다.

## 10. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것

| 권고 / 우리 엔진에서 바꾸는 것 | 지원 원문 URL |
|---|---|
| QUDT를 버전 고정된 의미 데이터로 가져오고 0 multiplier·kind 매핑 변경을 CI에서 검사 | https://github.com/qudt/qudt-public-repo/releases/tag/v3.1.11 ; https://github.com/qudt/qudt-public-repo/releases/tag/v3.5.0 ; https://github.com/qudt/qudt-public-repo/blob/v3.1.11/README.md |
| NIST 독립 수치 정답지로 QUDT/FMI offset 방향·정의 조건 차이를 검사 | https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://fmi-standard.org/docs/3.0.2/ |
| 573개 UCUM XML case 요소를 parser/환산 회귀의 별도 프로파일로 편입하고 의미 gate와 분리 | https://github.com/FHIR/Ucum-java/blob/master/src/test/resources/UcumFunctionalTests.xml ; https://ucum.org/docs/functional-tests ; https://github.com/lhncbc/ucum-lhc/blob/master/CHANGELOG.md |
| 온도 role unknown은 차단하고 표준불확실성 및 온도차에는 offset을 적용하지 않음 | https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html ; https://cfconventions.org/Data/cf-documents/requirements-recommendations/conformance-1.13.html ; https://github.com/angularsen/UnitsNet/blob/master/UnitsNet.Tests/CustomCode/TemperatureDeltaTests.cs |
| 게이지/절대압의 reference 포트를 필수화하고 라이브러리 1 atm 기본값 금지 | https://github.com/angularsen/UnitsNet/blob/master/UnitsNet/CustomCode/Wrappers/ReferencePressure.cs ; https://github.com/hgrecco/pint/issues/1949 |
| 이름 있는 torque/energy 타입을 구별하고 단위만 있는 포트도 자동 연결 거부 | https://mpusz.github.io/mp-units/latest/getting_started/faq/ ; https://fmi-standard.org/docs/3.0.2/ |
| BSD Reference FMUs 기반 FMI2/3 자체 negative fixture를 만들어 실제 호출까지 계측 | https://github.com/modelica/Reference-FMUs/blob/main/Feedthrough/FMI2.xml ; https://github.com/modelica/Reference-FMUs/blob/main/Feedthrough/FMI3.xml ; https://github.com/CATIA-Systems/FMPy |
| Cross-Check 실제 두 CSV를 실행 회귀로 사용하되 vendor FMU의 이용 제한 및 실험 정확도와의 차이를 유지 | https://github.com/modelica/fmi-cross-check/tree/master/fmus/2.0/cs/win64/Dymola/2019FD01/ControlledTemperature ; https://github.com/modelica/fmi-cross-check/tree/master/fmus/2.0/cs/win64/Dymola/2019FD01/CoupledClutches ; https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt |
