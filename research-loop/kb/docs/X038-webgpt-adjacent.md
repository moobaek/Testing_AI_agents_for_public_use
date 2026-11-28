---
id: X038-webgpt-adjacent
question_id: X038
domain: common-engine
source: webgpt-adjacent
title: 단위는 맞지만 물리량이 틀린 연결
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #15 — 단위 차원만 검사하면 절대온도나 압력 기준처럼 뜻이 다른 물리량을 연결하는 오류를 놓칠 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X038 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X038 이웃 분야 · 최근 동향 연구 보고서 — 물리량 의미 안전성을 '컴파일 가능한 계약'으로 바꾸기

- 조사일: 2026-11-28 (KST)
- 대상: 공정 독립 공통 물리 엔진의 CAD/구조화 입력, 외부 FMU 및 자체 축약 모델 합성, 제어·설정값 탐색, 실제 계측 피드백, 저장·복원.
- 조사 방식: 일반 채팅의 웹 검색, 표준 원문·공개 구현 문서·연구 논문 및 저자 공개본 확인. Deep Research 미사용.
- 선행 보고서: master의 research-loop/results/X038/webgpt.md를 GitHub 플러그인으로 읽고 목차와 출처 목록을 확인했다(읽은 blob SHA: 9b7de7c8e63c609201b900d273b3f03771739b28). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X038/webgpt.md
- 범위: 선행 보고서가 다룬 SI/VIM/QUDT/FMI 기본 정의, 변환표 전체, 역사적 우주 탐사 사고, FMI 교차검증 기본 소개 및 기존 fixture 목록은 되풀이하지 않는다. 이번 보고서는 2021–2026년 인접 분야의 새로운 근거, 직접 옮길 수 있는 설계와 옮기면 안 되는 가정, 추가 회귀시험을 다룬다. 시드 자료는 다시 열어 대조했다.
- 표시: **확립** = 표준의 명시 규칙 또는 수학적 귀결, **보고** = 특정 연구 표본·구현에서 관측/보고, **제안** = 우리 시스템에 적용할 설계(아직 구현·채택하지 않음), **논의 중** = 표준화 제안/설계 선택지, **not found** = 이번 공개 조사에서 해당 근거 또는 필요한 원문을 찾지 못함. 숫자 예시는 특별히 명시하지 않으면 합성 시험 입력이지 실측값이 아니다.

## 0. 결론 — 단위 레지스트리가 아니라 의미 컴파일러가 필요하다

새로 확인한 가장 직접적인 선례는 기후·기상 분야의 NetCDF CF 1.11이다. 단위와 물리량 이름만으로는 온도 상태와 차이를 구별할 수 없어 별도 메타데이터를 도입했다. 산업용 OPC UA도 단위 식별자 외에 물리량 모델, 변환 제한 및 의미 변경 통지를 제공한다. C++의 물리량 라이브러리 표준화에서는 2026년에 진짜 영점이 있는 절대량과 임의 원점을 갖는 점, 차이량을 더 엄밀하게 나누는 설계까지 논의됐다. https://cfconventions.org/Data/cf-conventions/cf-conventions-1.11/cf-conventions.html ; https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://www9.open-std.org/JTC1/SC22/WG21/docs/papers/2026/p4185r2.html

**이번 시각에서의 변경점**은 다음과 같다. 단순히 QUDT를 더 많이 수집하거나 온도/압력 예외문을 늘리는 방식이 아니라, (i) 값의 의미에 관한 증거를 타입으로 묶고, (ii) 허용 변환의 범위를 선언하며, (iii) 물리 모델·어댑터의 입출력뿐 아니라 내부 연산과 통계량에도 타입을 전파하고, (iv) 메타데이터가 변경될 때 이미 승인한 연결의 효력을 취소하고, (v) 외부 도구의 적합성 결과와 실제 의미 검증 결과를 분리한다.

| 인접 분야 | 새 근거 | 우리 엔진의 추가 조치 |
|---|---|---|
| 기후/기상·통계 | CF 1.11(2023), 1.12(2024), 온도 역할·통계 연산을 별도 표기 | 역할 불명 차단, 표준편차·분산·복합단위·데이터 패킹 시험 |
| 산업 자동화 | OPC UA Part 8 v1.05.07의 Quantity/Unit, ConversionLimit, SemanticsChanged | 변환 권한, 레지스트리 epoch, 변경 시 재컴파일 |
| 프로그래밍 언어 | mp-units, WG21 P3045·P4185(2024–2026) | 명명된 quantity kind, affine point, 물리 절대량과 차이량의 산술 구별 |
| 로봇·제어 | PhysFRAME(2021), Canelas et al.(2024) | reference를 타입으로 포함, 오접속과 합법적 물리 연산의 진단 분리 |
| 의료 정보 | HL7 FHIR R5(2023), UCUM 2.2(2024), Park et al.(2025) | 측정 대상/방법과 단위 코드를 독립 승인; 이름 매핑 오류 감사 |
| 금융 보고 | XBRL OIM 1.0(2021) | 같은 수치·단위라도 concept, 대상, 기간이 다른 fact 구별 |
| OR·ML | CVXPY DCP, PhySO(2023) | 타입 검사로 후보를 먼저 가지치기; 모르는 의미의 추론값은 승인 아님 |
| 계량학 | 디지털 교정 성적서 DCC의 2025 전기 에너지 사례 | 측정 계약과 모의실험 검증을 따로 기록; 교정 범위 및 유효기간 관리 |

표의 출처는 순서대로 https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html ; https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://mpusz.github.io/mp-units/HEAD/blog/2025/12/24/mp-units-250-released/ ; https://www.open-std.org/Jtc1/sc22/wg21/docs/papers/2026/p3045r10.html ; https://doi.org/10.1145/3468264.3468608 ; https://doi.org/10.1109/ICRA57147.2024.10611413 ; https://hl7.org/fhir/R5/observationdefinition.html ; https://ucum.org/ucum ; https://doi.org/10.3346/jkms.2025.40.e4 ; https://www.xbrl.org/Specification/oim/REC-2021-10-13/oim-REC-2021-10-13.html ; https://www.cvxpy.org/tutorial/dcp/ ; https://arxiv.org/abs/2312.03612 ; https://doi.org/10.1016/j.measen.2024.101501 이다.

이들 분야가 동일한 구현을 사용하는 것은 아니며, 표는 서로 다른 근거에서 가져온 프로젝트 전용 합성 권고다. 제안하는 의미 게이트의 통과는 물리 모델의 실험 정확도 인증과 다르다. 사용자 제공 내부 자료의 65/100 및 실측 피드백 4/10, 독립 실험 정확도 채택 0건은 내부 잠정 평가이며 공개 연구로 확인된 수치가 아니다(내부 02-COMMON-ENGINE-BRIEF.md, 2026-11-28; 공개 URL not found).

## 1. 2021–2026 근거 지도와 확인 수준

| 시기 | 저자·기관, 문헌/버전·발표처 | 확인한 핵심 | 원문 URL |
|---|---|---|---|
| 2021 | Sayali Kate, Michael Chinn, Hongjun Choi, Xiangyu Zhang, Sebastian Elbaum, PhysFRAME, ACM ESEC/FSE 2021 | ROS 참조 좌표계 타입 추론 및 오류 표본; 저자 PDF 원문과 첫 페이지 화면 확인 | https://doi.org/10.1145/3468264.3468608 ; https://hongjun9.github.io/pubs/FSE21_Physframe.pdf |
| 2021 | Paul Warren, Herm Fischer, Mark Goodhand(편집), XBRL International, OIM 1.0 Recommendation, 2021-10-13, §§3.3–3.4, 5 | 사실의 의미·동등성·문맥을 직렬화와 분리; 원문 | https://www.xbrl.org/Specification/oim/REC-2021-10-13/oim-REC-2021-10-13.html |
| 2023 | HL7 Orders and Observations WG, FHIR R5 v5.0.0, ObservationDefinition §8.29 및 Quantity | 관측 종류와 허용 단위의 분리; 원문, ObservationDefinition은 Trial Use | https://hl7.org/fhir/R5/observationdefinition.html ; https://www.hl7.org/fhir/R5/datatypes.html |
| 2023 | CF Community, NetCDF CF 1.11, §3.1.2 | 온도 역할 메타데이터 도입; 표준 HTML 색인 및 1.12 본문 대조 | https://cfconventions.org/Data/cf-conventions/cf-conventions-1.11/cf-conventions.html ; https://cfconventions.org/Data/cf-documents/requirements-recommendations/conformance-1.11.html |
| 2023 | Wassim Tenachi, Rodrigo Ibata, Foivos I. Diakogiannis, Physical Symbolic Optimization, NeurIPS 2023 ML4PhysicalSciences workshop 및 arXiv:2312.03612 | 차원 제약을 식 생성에 직접 사용; 저자 원문 텍스트 | https://arxiv.org/abs/2312.03612 ; https://ml4physicalsciences.github.io/2023/files/NeurIPS_ML4PS_2023_89.pdf |
| 2024 | Paulo Canelas, Trenton Tabor, John-Paul Ore, Alcides Fonseca, Claire Le Goues, Christopher S. Timperley, Is it a Bug?, IEEE ICRA 2024 | 로봇 단위 불일치 분류, 실제 검출 표본; 저자 PDF 원문과 첫 페이지 화면 확인 | https://doi.org/10.1109/ICRA57147.2024.10611413 ; https://clairelegoues.com/assets/papers/canelas2024physunits.pdf |
| 2024 | Gunther Schadow, Clement J. McDonald, UCUM v2.2, 2024-06-17, §§21–26 | 비비율척도, 절차 의존 단위; 원문 | https://ucum.org/ucum |
| 2024 | Brian Eaton, Jonathan Gregory, Bob Drach, Karl Taylor, Steve Hankin et al., CF 1.12, 2024-12-04, CF Community §3.1.2 및 App. C/E | 온도 역할, 통계량, 복합단위 제한; 원문 | https://doi.org/10.5281/zenodo.14275599 ; https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html |
| 2024 | Modelica Association Project FMI, 3.0.2, 2024-11-27, §2.4.9.2 | terminalKind와 matchingRule을 구별; 원문 | https://fmi-standard.org/docs/3.0.2/ |
| 2025 | Kuenyoul Park et al., Journal of Korean Medical Science 40(1):e4, 2025-01-06 (온라인 2024-10-18) | 국내 7개 대학병원 의미 매핑 연구; 저널 원문 | https://doi.org/10.3346/jkms.2025.40.e4 ; https://jkms.org/DOIx.php?id=10.3346/jkms.2025.40.e4 |
| 2025 | Yubo Yang, Jingfen Bai, Xiaomeng Duan, Jing Meng, Hao Chen, Bo Gao, Measurement: Sensors, 101501, 2025 | 전기에너지 기준 계기의 DCC 사례; 논문 색인/초록 확인, 직접 전체 본문 재열기 403 | https://doi.org/10.1016/j.measen.2024.101501 |
| 2025 | mp-units 2.5.0, 2025-12-24, 공식 릴리스 문서 | quantity point 명명, midpoint/lerp 등의 API 변경; 본문 | https://mpusz.github.io/mp-units/HEAD/blog/2025/12/24/mp-units-250-released/ |
| 2026 | Mateusz Pusz et al., WG21 P3045R10, 2026-10-23, LEWG/SG16 제안 | 물리량 라이브러리 설계 변경; 공개 원문 색인 확인, 직접 열기 cache miss | https://www.open-std.org/Jtc1/sc22/wg21/docs/papers/2026/p3045r10.html |
| 2026 | Mateusz Pusz, WG21 P4185R0(2026-05-11), P4185R2(2026-10-23), SG6 | 절대량·차이·점 구별 제안의 변화; 공개 원문 색인 및 문서 메타데이터 확인, 직접 열기 실패 | https://www9.open-std.org/JTC1/SC22/WG21/docs/papers/2026/p4185r0.html ; https://www9.open-std.org/JTC1/SC22/WG21/docs/papers/2026/p4185r2.html |
| 조사 시점 공개판 | OPC Foundation, OPC 10000-8 Part 8 Data Access, v1.05.07, §§5.2,5.6.4,6.4–6.6, Annex C | 산업용 단위·물리량·변환 허가와 변경 통지; full 원문 열람. 각 기능 최초 도입 연도는 not found | https://reference.opcfoundation.org/specs/OPC-10000-8/full |
| 조사 시점 공개 문서 | CVXPY, Disciplined Convex Programming 공식 튜토리얼 | 보수적 정적 인증 및 unknown 사례; 원문. DCP 자체는 2021 이전부터 존재 | https://www.cvxpy.org/tutorial/dcp/ |

중요: 2026년 C++ WG21 문서는 발행된 ISO C++ 표준 자체가 아니다. 개별 제안의 채택·표준 시행 및 실제 생산 적용 범위는 not found. 그 내용을 우리 타입 설계의 가설로 취급한다. 조사 시점에 접근 불가했던 원문은 색인에서 확인된 범위를 넘겨 인용하지 않았다. 시드와 위 표의 기존/신규 문헌을 동일한 증거 등급으로 보지 않는다.

## 2. 기후/기상과 통계 — 단위와 이름이 모두 같아도 오프셋이 다르다

### 2.1 CF 1.11의 직접 선례

[확립] CF 1.11 §3.1.2는 온도 단위가 척도상의 온도인지 온도차인지 나타내는 units_metadata를 도입했다. 세 값은 temperature: on_scale, temperature: difference, temperature: unknown이다. 작성자가 이를 알 수 없거나 다른 메타데이터로 유추할 수 없는 구버전 자료의 경우 unknown으로 해석한다. CF 1.12 §3.1.2, Appendix C/E 및 적합성 문서도 이 역할 구별을 유지하며 표준오차, 범위, 표준편차, 분산 등의 연산 메타데이터와 일관성을 요구한다. https://cfconventions.org/Data/cf-conventions/cf-conventions-1.11/cf-conventions.html ; https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html ; https://cfconventions.org/Data/cf-documents/requirements-recommendations/conformance-1.12.html

[확립] 특히 CF의 예제 3.1은 standard_name이 surface_temperature이고 units도 degC인 두 변수를 온도 상태와 온도 변화량으로 각각 구별한다. 즉, 표준화된 물리량 이름과 단위의 조합만으로도 충분하지 않은 사례가 이미 표준 본문에 존재한다. https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html

[제안] 동일 방식을 FMU sidecar 및 센서 수집 계약에 적용한다. FMI quantity와 QUDT kind가 온도임을 나타내더라도 역할은 별도 확정한다. CF는 unknown 표시나 속성 부재를 표현할 수 있게 하는 교환 표준이다. 우리 엔진은 더 엄격하게 실행 전 역할이 확정되어야 한다고 요구한다. CF 적합 파일이라는 사실만으로 물리 포트 연결을 허용하면 안 된다.

| CF의 개념 | 엔진 매핑(제안) | 연결 전 필요한 증거 |
|---|---|---|
| on_scale | TemperaturePoint, 또는 명시적 절대온도 magnitude | 원래 척도, 기준 영점, 단위 |
| difference | TemperatureDelta | 두 점의 차이/오차/표준편차 등 결과 생성 연산 |
| unknown 또는 해석 불가 | UnknownRole | 추가 계측/모델 메타데이터가 없으면 실행 차단 |
| standard_name | canonicalKind 후보 | 엔진의 검토된 kind 매핑 |
| cell_methods | statistic/aggregation signature | 집계 종류, 시간창, 분모, 대상 |
| standard_error | uncertainty role | 값의 종류와 불확실성의 역할 구별 |

출처: 위 CF 1.12 본문 및 적합성 문서. https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html ; https://cfconventions.org/Data/cf-documents/requirements-recommendations/conformance-1.12.html

### 2.2 통계 연산은 값과 다른 변환 법칙을 가진다

[확립/수학적 유도] NIST SP 811(Thompson & Taylor, 2008), Appendix B.9의 온도점/간격 변환을 바탕으로, 같은 관측값의 척도를 y_i=a x_i+b (a>0)로 바꾼다. 표본 수 n≥2, 평균 m_x, 표본분산 s_x²=Σ(x_i−m_x)²/(n−1), 표준편차 s_x≥0일 때 다음은 직접 대수적 귀결이다.

$$
m_y=a m_x+b,\qquad s_y^2=a^2s_x^2,\qquad s_y=a s_x.
$$

$$
\operatorname{range}(y)=a\operatorname{range}(x),\quad SE_y=a SE_x
$$

마지막 SE는 동일 통계 추정량을 단순 affine 변환한 경우다. n은 무차원, m은 온도점, s/range/SE는 온도차 단위, s²는 온도차의 제곱 단위를 갖는다. 정확한 단위 상수에서 발생하는 반올림과 통계 추정 오차를 혼동하지 않는다. 관측값의 평균과 기준선 대비 편차, 표준편차가 모두 K 또는 degC로 표기되어도 같은 종류의 입력으로 사용하면 안 된다. 근거: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html

합성 검산: 두 온도점 20, 30 °C의 평균은 25 °C=298.15 K, 표본분산은 50 K², 표준편차는 √50 K, 범위는 10 K다. 화씨로 표현한 동일 표본 68, 86 °F의 평균은 77 °F, 표본분산은 162 (°F)², 표준편차는 √162 °F, 범위는 18 °F이다. 표준편차나 잔차에 273.15를 더하면 오류다. 여기서 수치들은 독립 산술 fixture이고 제조 공정의 허용 범위가 아니다.

잔차 정의도 타입을 가진다.

$$
r_i=T_{\mathrm{sim},i}-T_{\mathrm{meas},i},\qquad
RMSE=\sqrt{\frac1n\sum_{i=1}^{n}r_i^2}.
$$

r와 RMSE는 온도차 K, n은 짝지어진 비교 점 수이다. 두 값이 같은 시각·장소·물리량의 온도점이어야 한다. 점의 RMS(원점 의존)와 잔차 RMSE(공통 오프셋 상쇄)는 다르다. 위 식은 NIST 변환의 수학적 결과와 CF의 통계 연산 역할을 근거로 제안한 검증기용 정의다. 온도·수분 실측의 허용 RMSE 자체는 데이터/목적별 사전 승인 대상이며 보편값은 not found.

### 2.3 복합 단위는 때로 변환표로 역산할 수 없다

[확립] CF 1.12는 척도상의 온도에 다른 물리량이 곱해진 경우 그 인자를 따로 알지 못하면 원점이 다른 척도로 변환할 수 없다고 설명한다. https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html (§3.1.2)

직접 유도: T_C의 수치(°C), A(kg/m²), z_C=A T_C가 있을 때

$$
z_K=A(T_C+273.15)=z_C+273.15A.
$$

z_C 단위는 kg·°C/m²(온도점이 포함된 표현), z_K 단위는 kg·K/m²이다. z_C만으로 A를 복원할 수 없으므로 함수 z_K=f(z_C) 하나를 정할 수 없다.

반례: z_C=100이라는 동일 숫자를 A=2 kg/m², T_C=50 °C와 A=4 kg/m², T_C=25 °C가 모두 만든다. 정준 곱은 각각 646.30 및 1192.60 kg·K/m²다. 두 수치가 다르므로 고정 affine 변환으로는 해결되지 않는다.

반대로 열유속 계수 h[W/(m²·K)]와 온도차 ΔT[K]의 곱은 온도차에 대한 올바른 차원 연산이다. h의 단위에 들어 있는 K는 온도 간격이고 절대 온도점의 오프셋을 곱해서는 안 된다. 이 차이는 온도 관련 모든 단위를 정규식으로 치환하는 방식에 대한 결정적 음성 시험이 된다.

[제안] 복합단위의 factor graph를 보존한다. Absolute point가 포함된 곱은 원래 인자가 있는 명시적 연산만 허용하거나 절대온도 K magnitude로 먼저 정규화한 다음 해당 모델의 물리식을 실행한다. 값이 이미 잘못 뭉쳐져 있고 필요한 원소 값이 없으면 E_NONRECOVERABLE_REFERENCE를 반환한다.

### 2.4 데이터 패킹과 물리 단위 변환의 분리

[확립] CF 1.12 §3.1.1 및 §8.1은 scale_factor와 add_offset을 데이터 패킹에 사용하는 표현을 규정한다. https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html

[제안/유도] 센서/파일의 원시 정수 z를 unpack한 온도 수치 x=a_p z+b_p로 해석하고 그 다음 단위 변환 y=a_u x+b_u를 적용한다.

$$
y=a_u a_p z + (a_u b_p+b_u).
$$

a_p는 원시 count당 소스 단위, b_p는 소스 단위, a_u는 타깃/소스 단위, b_u는 타깃 단위다. 가상 fixture로 z=2500 count, a_p=0.01 °C/count, b_p=−5 °C라면 x=20 °C, y=293.15 K이다. z에 먼저 온도 오프셋을 더하거나 패킹과 FMU 변환을 두 번 적용하면 실패해야 한다. 이 값은 교정 계수의 보편 범위가 아니다.

CF의 표준 준수 규칙은 실제 검사 도구에도 반영 중이다. 공개 IOOS compliance-checker 릴리스 색인에는 온도 관련 units_metadata 검사 추가(#1174), 단위 별칭 처리(#1197)가 기록돼 있다. PR 직접 열기는 실패했으므로 해당 기능의 전체 테스트 목록과 실제 통과율은 not found. https://github.com/ioos/compliance-checker/releases ; https://github.com/ioos/compliance-checker/pull/1174 ; https://github.com/ioos/compliance-checker/pull/1197

## 3. 프로그래밍 언어와 형식 검증 — 점, 차이, 진짜 영점, 명명된 종류

### 3.1 mp-units 및 C++ 표준화가 보여주는 한계

[보고] mp-units 2.5.0 공식 릴리스(2025-12-24)는 온도 등의 아핀 점을 나타내는 생성 helper의 이름 변경과 점의 midpoint/lerp 연산을 발표했다. 원점을 명시한 생성과 단위·종류의 타입 안전성은 이 라이브러리의 설계 목표다. https://mpusz.github.io/mp-units/HEAD/blog/2025/12/24/mp-units-250-released/ ; https://mpusz.github.io/mp-units/HEAD/getting_started/faq/

[논의 중] WG21 P3045(2024 첫 제안, 2026-10-23 R10)와 P4185(2026)는 물리량·단위 라이브러리의 표준화 및 수학적 모델을 발전시키고 있다. R2는 실제 영점에 기준한 절대량 산술을 별도로 제안하고, 원점이 있는 점과 차이량에 대한 모델과 조화시키려 한다. 이는 표준화가 완료된 제품 사양이 아니다. 검색 색인에서 확인된 제안의 상태만 기술하며, API 전체와 최종 채택은 not found. https://open-std.org/JTC1/SC22/WG21/docs/papers/2024/p3045r0.html ; https://www.open-std.org/Jtc1/sc22/wg21/docs/papers/2026/p3045r10.html ; https://www9.open-std.org/JTC1/SC22/WG21/docs/papers/2026/p4185r2.html

[제안] 공통 엔진은 특정 C++ 버전을 채택할 필요 없이 아래 세 종류를 중간 표현(IR)에 반영한다. TS/Python/C++ 또는 FMI 외부 실행기에 공통 메타데이터 판정을 적용하는 구조다.

| 표현 | 산술 의미 | 우리 사례 |
|---|---|---|
| Point<K,R> | 원점 R을 참조하는 위치/척도점 | 섭씨 온도점, 주어진 datum에 상대적인 압력 표시 |
| Delta<K> | 두 점의 변위, 차이 | 열 전달의 온도차, 압력차, 제어 오차 |
| Absolute<K> | 물리적으로 정의된 참 영점에서의 크기 | 정준 열역학 온도 K, 진공을 영점으로 하는 압력 |
| Ordinary<K> | 점의 원점 이동과 관계없는 해당 물리량 | 토크, 에너지, 질량유량 |

위 구별은 프로젝트 설계 제안이며 국제 문헌이 위 표의 정확한 내부 ID를 강제한다는 뜻은 아니다. 특히 GaugePressure를 일반적인 Delta<Pressure>로 축약하지 않는다. 값의 reference identity와 어떤 물리적 압력에 대한 표시인지를 보존해야 한다.

### 3.2 아핀 공간에서 적법한 연산

[확립/유도] 좌표변환 y=a x+b에서 두 점의 차이는 y_2−y_1=a(x_2−x_1)이므로 b가 사라진다. 점들의 일반적 선형 결합에서

$$
\sum_i w_i y_i=a\sum_i w_i x_i+b\sum_iw_i.
$$

따라서 점을 점으로 보내는 원점 독립 결합은 Σw_i=1, 차이량으로 보내는 결합은 Σw_i=0이어야 한다(a>0; w_i 무차원). 이것은 단위변환에 관한 조건이지 모든 가중합이 물리적으로 타당하다는 뜻은 아니다. 예를 들어 열혼합에는 질량, 비열, 에너지 보존 등의 별도 조건이 필요하다. 출발 근거: NIST SP 811 Appendix B.9 및 mp-units point 연산 문서. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://mpusz.github.io/mp-units/HEAD/blog/2025/12/24/mp-units-250-released/

[제안] 연산 서명:
- Point−Point → Delta (같은 물리량; 기준 변환 증명 필요).
- Point+Delta → Point; Delta+Delta → Delta.
- Point+Point는 일반 덧셈으로 금지, 명명된 affineAverage로만 허용.
- Absolute의 덧셈·비율·거듭제곱은 해당 물리량과 식의 의미가 정의된 경우만 허용한다. 20 °C/10 °C를 절대온도 비율 2로 취급하는 것은 불가하다. 온도점은 각각 K로 변환하여 293.15/283.15로 계산해야 한다.
- 어떤 점을 절대량으로 추출할 때는 영점 변환을 검토된 함수로 기록한다. 일반 cast 또는 unitless number 추출을 모델 경계에서 금지한다.

이 규칙은 온도점과 온도차를 나눈 선행 보고서를 내부 수식·집계·최적화까지 확장한다. 사용자가 수학적으로 타당한 절대량 산술을 쓰는 것을 막는 것이 목표는 아니다.

### 3.3 단위의 종류와 명명된 물리량의 타입은 별개다

[보고] mp-units의 공식 FAQ 및 설계 문서는 단위 표현만으로 작성한 값과 명명된 물리량을 구별하는 이유를 설명한다. 구체적 종류가 없는 N·m와 J 같은 단위 식을 사용하는 경우, 사용자가 의도한 물리량의 종류가 지정되지 않았을 수 있다. 종류가 있는 torque와 mechanical work로 명시하는 인터페이스가 더 엄격하다. 문서 버전에 따라 개별 API 동작이 다를 수 있으므로 확인한 설계 원칙만 채택한다. https://mpusz.github.io/mp-units/HEAD/getting_started/faq/ ; https://mpusz.github.io/mp-units/latest/users_guide/framework_basics/systems_of_quantities/ ; https://mpusz.github.io/mp-units/HEAD/users_guide/advanced_topics/quantity_spec_conversions/

[제안] 엔진 내부에는 raw numeric, dimension-known quantity, kind-certified quantity를 구분한다. 사용자가 'N.m'만 지정했을 때 registry가 Torque 또는 Energy 중 하나를 자동 확정하지 않는다. FMI XML에 quantity가 없으면 차원 일치로 정지하지 말고 unknown을 반환한다. 명명된 타입의 상하위 관계는 방향을 가진 정책으로 관리한다. 예컨대 승인된 MechanicalEnergy→Energy 일반화가 가능하더라도 Energy→MechanicalEnergy는 물리적 근거 없이 구체화할 수 없다. QUDT의 broader 관계를 기계적 동치로 취급해서는 안 된다. https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://fmi-standard.org/docs/3.0.2/

## 4. 산업 자동화 OPC UA — 변환할 수 있다는 사실과 변환해도 된다는 허가

### 4.1 데이터 모델에서 가져올 것

[확립] OPC UA Part 8 v1.05.07 §5.6.4의 EUInformation은 단위 코드, 코드 체계의 namespace, 표시명 등을 전달하며, §6은 QuantityType과 단위 모델을 추가적으로 제공한다. §5.6.4.4는 UNECE의 동일 이름/기호를 가진 여러 항목을 단위 매핑 표에서 중복 제거한다. 따라서 OPC UA 단위 코드가 맞다고 해서 물리량의 종류가 확정되는 것은 아니다. §6.4.1의 Annotation/Dimension/Dictionary 참조는 단위 외에 물리량 의미를 기록할 위치를 제공한다. https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4 ; https://reference.opcfoundation.org/specs/OPC-10000-8/full

[확립] §6.6.3의 ConversionLimitEnum은 NO_CONVERSION(0), LIMITED(1), UNLIMITED(2)로 구분한다. LIMITED는 지정된 변환 또는 별도 도메인 지식이 있을 때의 제한적 변환이고, UNLIMITED는 단위 체계의 규칙을 사용할 수 있는 경우다. 이것을 물리량의 종류가 다른 것을 무제한 변환하라는 뜻으로 읽으면 안 된다. https://reference.opcfoundation.org/specs/OPC-10000-8/6.6 ; https://reference.opcfoundation.org/specs/OPC-10000-8/full

[제안] source와 sink 모두에 conversionPolicy를 둔다. 엔진이 두 정책의 교집합을 채택하며, NO_CONVERSION은 암묵적 수치 변환을 금지한다. 의미가 동일하고 수치 표현도 동일한 identity 전달의 허용 여부는 별도의 포트 계약으로 명시한다.

| 엔진 정책 | 허용하는 경로 | 금지하는 경로 |
|---|---|---|
| EXACT_ONLY | 의미·단위·기준이 동일한 identity | 자동 배율·오프셋 |
| AFFINE_SAME_ROLE | 동일 kind/role/reference에 대해 검증된 affine | gauge↔absolute, 토크↔에너지 |
| EXPLICIT_ADAPTER | 등록된 reference/물리 모델을 사용한 변환 | 미등록 변환, 인자 자동 대입 |
| UNKNOWN | 없음 | 단위만 같은 후보의 자동 허용 |

위 정책은 OPC의 enum을 문자 그대로 복제한 것이 아니라 우리 요구에 맞춰 더 엄격히 정련한 것이다. 개별 포트에 정책을 선언하지 않았을 때 실행 허가를 기본값으로 두지 않는다.

### 4.2 변환 형식이 달라도 의미를 보존할 수 있어야 한다

[확립] OPC Part 8 §6.6.2의 LinearConversionDataType은 InitialAddend, Multiplicand, Divisor, FinalAddend를 갖는다. https://reference.opcfoundation.org/specs/OPC-10000-8/full

[유도] pre/post addend를 함께 표현하는 식은 다음과 같다.

$$
y=(x+i)m/d+f,\qquad a=m/d,\qquad b=im/d+f.
$$

d≠0, x는 소스 수치, i는 소스 단위, m/d는 타깃/소스 단위, f는 타깃 단위다. affine 정준화 이후 역변환을 할 수 있으려면 a≠0도 필요하다. 온도점 °F→K를 시험할 때 i=459.67 °F(수치 좌표 오프셋), m=5, d=9, f=0 K이면 32 °F→273.15 K가 된다. 같은 단위의 온도차는 i=f=0으로 바꾼 5/9의 배율만 허가한다. NIST의 절대온도/간격 식에서 유도한 예이다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9

[제안] 외부 변환표를 엔진이 받아들일 조건은 (1) 형식과 적용 방향 식별, (2) kind, role, reference 일치, (3) 변환 유효범위와 입력 인자 검증, (4) 수치 상수와 물리 계수 구별, (5) 변환 권한 교집합 확인, (6) 독립 oracle 테스트 통과다. OPC가 Float로 제공하는 계수와 NIST 정확한 유리수/십진수를 동일한 정밀도로 보지 않는다. QUDT의 pre-offset과 FMI의 post-offset을 대응시킬 때도 동일 원칙을 적용한다. 모든 외부 구현의 반올림 오차 상한 및 기기별 변환 오차는 not found.

### 4.3 연결 승인에는 만료 조건이 있다

[확립] OPC Part 8 §5.2의 SemanticsChanged는 메타데이터 변경을 통지하는 기제다. EngineeringUnits 등의 속성이 변경될 때 데이터 소비자가 이전 의미를 계속 사용하는 위험을 다룬다. https://reference.opcfoundation.org/specs/OPC-10000-8/5.2 ; https://reference.opcfoundation.org/specs/OPC-10000-8/full

[제안] 우리 엔진에서는 metadataEpoch 또는 semanticHash를 컴파일된 edge에 결합한다. 런타임 샘플의 출처 메타데이터 버전이 승인 당시와 다르면 해당 연결의 수치 전달을 중지하고 재검증한다. 변경 통지를 받지 못한 경우도 감지할 수 있도록 교환 계약의 epoch/hash와 샘플의 epoch/hash를 대조한다. 이 원리는 계측 연결뿐 아니라 모델 버전, QUDT 매핑, 표시/실제 단위 변경, 체크포인트 복원에 적용한다.

$$
\operatorname{ValidAt}(e,t)=\operatorname{Approved}(e)
\land h_{\rm src}(t)=h_{\rm src}^{*}
\land h_{\rm dst}(t)=h_{\rm dst}^{*}
\land h_{\rm rules}(t)=h_{\rm rules}^{*}.
$$

별표는 승인 시 고정한 의미 서명이다. reference 값의 정상적인 시간 변동은 semanticHash 변경과 구별한다. 같은 승인된 reference 포트에서 새 시각의 유효한 관측을 얻었다면 값만 갱신할 수 있다. 센서 datum이나 단위, 참조 대상 ID가 변경되면 재컴파일 대상이다. 모든 tick에서 전체 RDF 추론을 실행할 필요는 없고, 고정된 계획과 값/시각 유효성만 검사한다. 실제 성능은 not found.

## 5. 로봇·제어·항공 — reference를 값의 숨은 속성에서 타입으로 끌어올리기

### 5.1 로봇 좌표계의 실제 오류 연구(2021)

[보고] Kate et al. (2021), ACM ESEC/FSE, PhysFRAME 연구는 좌표 프레임을 타입으로 분석했다. 180개 공개 ROS 프로젝트에서 190개 불일치 경고를 검토하여 154개 true positive를 보고했다. 개발자에게 보고한 52개 중 18개 응답, 그 중 15개가 인정 또는 수정이었다. 이는 좌표계 관례 및 기술 부채까지 포함한 연구 표본의 결과이다. https://doi.org/10.1145/3468264.3468608 ; https://hongjun9.github.io/pubs/FSE21_Physframe.pdf (§5.2)

직접 계산한 보고 precision은 154/190≈81.05%다. 분모는 도구가 보고하고 검토한 불일치이지 전체 실제 버그 수가 아니다. 따라서 81.05%를 전체 오류 탐지율(recall), 우리 엔진의 오접속 확률 또는 안전성 보증으로 옮겨서는 안 된다.

[제안] reference가 있는 수치는 좌표계와 유사하게 frame/datum type을 갖는다. 강체 변환의 예를 수학적 비유로 쓰면

$$
\mathbf x_B=R_{BA}\mathbf x_A+\mathbf t_{BA},\qquad
\Delta\mathbf x_B=R_{BA}\Delta\mathbf x_A.
$$

R은 무차원 3×3 회전행렬, t와 x는 m의 위치/이동 벡터이며 Δx는 변위이다. 원점의 차이는 점에는 적용되고 변위에는 적용되지 않는다. 이 식은 affine 변환에 대한 수학적 유도이며 PhysFRAME이 압력 게이지에 이 식을 사용한다는 주장은 아니다. 관련 reference 타입 근거: https://doi.org/10.1145/3468264.3468608

압력에서는 기준이 스칼라 datum이다. 두 기준의 절대압력을 r_A(t), r_B(t)[Pa], 같은 절대 물리 상태를 p_abs[Pa]라고 두면

$$
p_A=p_{\rm abs}-r_A(t),\quad
p_B=p_A+r_A(t)-r_B(t).
$$

이는 게이지압의 정의를 대수적으로 변환한 것이다. https://qudt.org/vocab/quantitykind/GaugePressure.html

참조가 동일한 경우 단위 배율 변환을 할 수 있지만 서로 다른 기준 A/B는 명시적인 ReReference adapter만 허용한다. 기준 관측의 위치·시각·유효성 및 상태 소유자를 별도 계약으로 둔다. 참조 그래프의 cycle이 항상 물리적으로 불법이라고 일반화하지 않는다. 실제 압력/유체 모델에는 폐루프 네트워크가 필요하다. 금지하는 것은 기준을 결정할 증거가 없는 순환 정의와 서로 모순된 변환이다. 로봇 프레임 트리의 제약을 유체 배관 그래프에 그대로 복제하지 않는다.

### 5.2 로봇 단위 오류에는 합법적 모델 연산도 섞여 있다(2024)

[보고] Canelas et al. (2024), IEEE ICRA는 Phys 데이터에서 970개 C++ 파일을 조사 대상으로 취하고, 검출된 180개 불일치(115개 파일)를 수동 검토했다. 의도되지 않은 오류, 피할 수 있지만 의도된 사용, 도메인 관례/알고리즘에 따른 불일치를 구별하여 8개 하위 범주를 제시했다. 제어와 차동 구동 등에서 도구의 단순 차원 판단이 의미를 충분히 포착하지 못하는 사례가 있었다. https://doi.org/10.1109/ICRA57147.2024.10611413 ; https://clairelegoues.com/assets/papers/canelas2024physunits.pdf (§§II–III)

[제안] 이 결과를 잘못 해석해 raw connection의 오류를 warning으로 완화하면 안 된다. 논문에서 관측한 관례는 명시적 제어 법칙과 기하학적 계수로 표현하는 것이 우리 엔진에 적합하다.

온도 제어의 합성 예:

$$
e_T=T_{\rm set}-T_{\rm measured},\quad
u=K_P e_T+K_I\int e_T dt+K_D\frac{de_T}{dt}.
$$

T_set과 T_measured는 같은 대상 상태 온도점[K], e_T는 온도차[K], u를 히터 출력 전력[W]으로 정의하면 K_P[W/K], K_I[W/(K·s)], K_D[W·s/K]이다. 이는 식에 대한 차원 유도이며 제조 공정의 실제 제어기 튜닝 상수는 아니다. e_T와 T_set이 동일 K여도 제어 입력의 의미는 다르다. K_P 등 실제 수치 범위, 안정 여유 및 센서 지연에 대한 보편 계수는 not found. 별도의 공정 식별과 제어기 설계가 필요하다.

상태점에서 기준상태를 뺀 deviation 좌표를 쓰는 선형 모델에서는 δx=x−x₀, δu=u−u₀를 저장하고 다음과 같이 표현할 수 있다.

$$
\delta\dot x=A\delta x+B\delta u,\qquad
x=x_0+\delta x.
$$

벡터 성분 x_i의 단위를 U_i, 입력 u_j의 단위를 V_j라고 할 때 A_ij[U_i/(s·U_j)], B_ij[U_i/(s·V_j)]이다. 이는 선택한 선형화 좌표의 수학적 형식이다. operatingPointId 없이 δx를 절대 상태 x로 내보내지 않으며, 선형화 유효 영역은 모델별로 등록한다. 실제 본 엔진의 A,B 계수, 적용 영역은 not found. 제어·단위 불일치 관측 근거: https://clairelegoues.com/assets/papers/canelas2024physunits.pdf (§III.C)

토크와 에너지 역시 제어기/구동 모델을 거쳐야 한다.

$$
W=\int_{\theta_0}^{\theta_1}\tau_\parallel(\theta)d\theta,\qquad
P=\tau_\parallel\omega.
$$

토크 τ[N·m], 각도 θ[rad], 각속도 ω[rad/s], 회전일 W[J], 전력 P[W]이다. 각도는 SI에서 차원 1로 취급되지만 종류와 회전축은 보존한다. 위 식은 고정 축에서 부호가 정의된 회전일 관계다. 일반 3D에서는 벡터와 좌표계, 시간 경로를 일관되게 정의해야 한다. 변환표의 1 N·m=1 J라는 차원 관계가 토크에서 에너지로 가는 함수가 아님을 시험하는 근거다. https://fmi-standard.org/docs/3.0.2/ ; https://mpusz.github.io/mp-units/HEAD/users_guide/advanced_topics/quantity_spec_conversions/

### 5.3 항공의 기준 설정이라는 비유

[확립] 미국 14 CFR §91.121의 2026년 판은 18,000 ft MSL 미만에서 원칙적으로 해당 항로의 최신 보고 altimeter setting(일정 조건 및 예외)을, 그 이상에서는 29.92 inHg 설정을 사용하는 규칙을 명시한다. 이 값은 항공 규정상의 표준화된 설정이며 실제 현장 대기압을 고정하는 물리법칙이 아니다. 원문 색인에 규칙이 확인됐으나 govinfo 직접 열기는 cache miss였다. https://www.govinfo.gov/content/pkg/CFR-2026-title14-vol2/xhtml/CFR-2026-title14-vol2-sec91-121.html ; https://www.law.cornell.edu/cfr/text/14/91.121

[제안] 항공에서 기준 설정과 시점/위치가 의미를 바꾸는 점만 차용한다. 펌프다운 압력 기준에 101325 Pa를 하드코딩하는 것은 항공 규정의 정당한 이식이 아니다. 공장 센서의 reference는 실제 계약 및 계측을 따른다. 표준 대기압은 사용자가 명시적으로 선택한 합성 시나리오의 상수일 때만 허용한다.

### 5.4 기준 변동과 통계적 불확실성

게이지압 측정 g와 기준 측정 r을 합해 절대압 p=g+r를 계산할 때, 표준불확실성 u_g, u_r [Pa] 및 공분산 c_gr[Pa²]가 정의되면 선형식에서

$$
u_p^2=u_g^2+u_r^2+2c_{gr},\qquad
c_{gr}=\rho u_gu_r,\quad -1\le\rho\le1.
$$

이는 선형합의 분산 항등식이다. 두 입력의 독립성이 증명된 경우만 ρ=0을 사용한다. 게이지압을 동일 absolute reference를 공유하는 두 압력의 차이로 구한 경우 상관이 특히 중요하다. 기준 source를 바꿀 때 값뿐 아니라 불확실성 의존관계도 바뀐다. 계량 모델의 권위 근거: JCGM GUM-6:2020(범위: 측정 모델의 개발 및 적합성 검토), https://www.bipm.org/en/doi/10.59161/jcgmgum-6-2020

[제안] referenceMaxAge[s]는 계측/공정 별 승인 값으로 둔다. t_ref≤t_query, t_query−t_ref≤referenceMaxAge이고 위치 및 시간축이 일치해야 한다. 시변 기준에 대한 미래 값 임의 대입을 막는다. 두 입력의 보간이 허용되면 보간법, 자료 범위, 불확실성, interpolation/extrapolation 여부를 표시한다. 모든 공장에 공통으로 적용할 최대 stale 시간, 실제 압력 교정 오차와 상관계수는 not found.

## 6. 의료 및 금융 정보 — 단위 코드와 대상·방법·기준을 분리하라

### 6.1 UCUM 2.2의 변환 가능성 경계

[확립] Schadow & McDonald, UCUM v2.2(2024-06-17), §§21–23은 섭씨와 같은 비비율 척도의 단위를 일반 비율 단위의 곱셈군과 별도로 설명한다. 대응되는 단위와 상호 역함수로 변환을 표현한다. §§24–26은 측정 절차에 의미가 의존하는 임의 단위를 일반 단위처럼 환산할 수 없음을 설명한다. https://ucum.org/ucum

[제안] unit registry는 적어도 ratio / affine point / contextual / arbitrary-procedure / unsupported nonlinear을 구별한다. 고정 배율표가 모든 수치를 포함하는 형태는 사용하지 않는다. 기기에서 오는 arbitrary unit, assay-like index, 장비 상태점수 등을 무차원 물리량으로 간주하여 RH나 질량분율 포트에 연결하지 않는다. 서로 다른 장비의 임의 단위 간 자동 변환 금지. 현재 공장 프로파일에서 이런 신호가 몇 개 존재하는지는 not found.

### 6.2 FHIR: 관측 정의를 먼저 계약한다

[확립] HL7 FHIR R5의 ObservationDefinition §8.29는 관측 종류에 대해 가능한 자료형과 단위 등의 정의를 기술하며, 특정 사용사례를 기술적으로 제약할 때 profile을 사용하는 접근을 명시한다. permittedUnit은 UCUM 코드 선호 바인딩을 가지며, 단위가 지정되면 Quantity 자료형 조건도 만족해야 한다. FHIR Quantity의 단위 code와 system은 표시 문자열과 구별된다. https://hl7.org/fhir/R5/observationdefinition.html ; https://www.hl7.org/fhir/R5/datatypes.html

[제안] 우리 엔진의 공정 adapter는 '관측 정의'와 실제 샘플을 분리한다. 수집 전에 expectedKind, expectedRole, 허용 unit, 대상 asset/face, measurementProcedure, timeWindow, calibrationRef를 결정한다. 수집된 데이터가 단위 및 숫자를 갖고 있더라도 대상, 방법, 역할 중 하나가 바뀌면 기존 검증 baseline으로 취급하지 않는다. FHIR의 임상 개념 체계를 직접 제조에 도입하라는 권고가 아니라 구조를 차용하는 것이다.

### 6.3 의미 매핑 실패의 실증 사례

[보고] Park et al. (2025), JKMS 40(1):e4는 한국 7개 대학병원의 LOINC 매핑을 검토했다. 초록에서 162개의 빈번한 검사를 대상으로 962개 코드 가운데 792개(82.3%)가 일관성 있다고 보고했다. 51개 검사 항목은 검사 속성 또는 단위 등 명시되지 않은 차이 때문에 하나보다 많은 최적 코드가 필요했다. 본문에서는 635개가 최적 코드와 정확히 일치했고, 157개는 차선의 일관된 응답으로 분류됐다. 불일치 코드의 중복 제거 결과 114개 가운데 분석 대상 물질(analyte) 38개(33.3%), 방법 33개(28.9%), 물리량 속성(property) 13개(11.4%)가 보고됐다. 본문의 전체 검사 수 표기와 초록의 표기가 일부 다르므로 962개 코드라는 분모와 분류를 그대로 사용하며 나머지를 임의 보정하지 않는다. https://doi.org/10.3346/jkms.2025.40.e4 ; https://jkms.org/DOIx.php?id=10.3346/jkms.2025.40.e4

직접 산술 비교: 635/962≈66.0%는 정확한 최적 코드 일치 비율이고, 792/962≈82.3%는 연구가 허용한 차선 응답까지 포함한 비율이다. 두 지표는 같은 것이 아니다. 이 연구의 오류율을 공통 물리 엔진으로 외삽할 수 없다.

[제안] 자동 매핑 검증에서 EXACT와 ACCEPTABLE_GENERALIZATION, WRONG, UNRESOLVED를 구별한다. 위험한 직접 edge는 EXACT 또는 별도 승인된 방향성 일반화만 허용한다. 표준 IRI를 붙였다는 사실 자체를 정확한 매핑의 증거로 인정하지 않는다. 검토자가 잘못된 의미를 승인했을 가능성에 대비해 independent oracle/holdout을 유지한다. 공장 표면 반응에서 동일 mol/(m²·s)의 플럭스라도 화학종 A와 B가 다르면 direct 연결은 금지한다. 같은 단위의 수분 질량비와 몰분율도 다른 measurand로 기록한다.

### 6.4 금융 XBRL의 문맥과 동등성

[확립] XBRL International의 Open Information Model 1.0(2021-10-13 Recommendation), §§3.3–3.4,5는 직렬화와 독립적인 보고 사실의 개념을 정의하고, concept·entity·period·unit 등의 문맥 요소를 포함한다. concept는 모든 fact에 필수이며, 다른 차원의 필수성은 각 계약을 따른다. https://www.xbrl.org/Specification/oim/REC-2021-10-13/oim-REC-2021-10-13.html

[제안] 숫자가 100이고 통화가 동일하더라도 매출과 자산, 서로 다른 기간의 실적이 자동으로 동일 fact가 되지 않는 것과 같이, 센서 측정 사실에도 값 외의 식별 키가 필요하다. 관측의 문맥을 다음처럼 정리한다.

$$
\operatorname{FactKey}=(K,\mathrm{role},\mathrm{asset},\mathrm{location},
\mathrm{reference},\mathrm{timeInterval},\mathrm{statistic},\mathrm{procedure}).
$$

여기서 K는 quantity kind ID(온도 단위 K와 다른 기호), 나머지는 정규화한 식별자다. 엔진의 fact equivalence와 numeric equality를 분리한다. XBRL의 dimension은 사실을 식별하는 문맥 축이며 SI의 물리 차원과 다르다. XBRL 파일 형식 또는 재무 환율을 물리 단위에 그대로 도입하지 않는다.

예: 탱크 A 압력 100 kPa와 탱크 B 압력 100 kPa의 numeric equality는 참일 수 있으나 same observation은 아니다. 같은 종류의 다른 위치 값을 사용하는 연결이 필요한 경우 목적이 명시된 경계조건이나 coupling 모델을 통해 허용한다. 서로 다른 asset이라고 모든 유체 연결을 금지하는 정책도 부적절하다. 관측 사실의 동일성과 물리 포트의 호환성을 각각 검사한다.

## 7. 최적화·ML — 안전한 후보 생성과 인증을 분리

### 7.1 운영연구의 보수적 문법 검사

[확립] CVXPY 공식 DCP 문서는 expression tree의 부호 및 곡률을 합성 규칙으로 추론한다. 이 규칙은 보수적이어서 실제로 볼록인 식도 문법으로 증명할 수 없으면 unknown이 될 수 있다. 예를 들어 sqrt(1+square(x))와 동등한 norm 표현은 수학적으로 같은데 인증 결과가 달라질 수 있다. https://www.cvxpy.org/tutorial/dcp/

[제안] 연결 검사에도 이 접근을 적용한다. 의미 UNKNOWN은 물리적으로 반드시 틀린 것이라는 진단이 아니라 안전성을 증명하지 못한 상태다. 자동 실행에서는 차단하되, 사용자가 부족한 증거를 보충할 수 있도록 한다. 이 원칙은 과도하게 제한적인 타입 규칙을 개선할 수 있게 하면서 silent invalid를 막는다. DCP는 단위 종류를 검사해 주는 도구가 아니며, 그 곡률 규칙을 그대로 가져올 수는 없다.

형식화: 후보 edge e=(s,d)를 위해 C(e)∈{PASS, REJECT, UNKNOWN}을 반환하고, 하드 제약을 위반하거나 UNKNOWN이면 최적화용 graph를 만들지 않는다.

$$
\mathcal G_{\rm adm}=\{G:\ \forall e\in E(G),\ C(e)=\mathrm{PASS}\},\qquad
\min_{G\in\mathcal G_{\rm adm},z\in\Omega_G} J(G,z).
$$

G는 모델 합성 그래프, z는 허용 설정값 벡터, Ω_G는 물리적으로 검토된 유효 영역, J는 목적함수다. 잘못된 그래프는 큰 벌점으로 처리할 대상이 아니라 후보 집합에서 제외한다. 그래프 admissibility와 z의 수치 infeasibility, 실행 오류, 측정 검증 실패를 각각 별도 상태로 저장한다.

### 7.2 물리적 기호 회귀(PhySO, 2023)

[보고] Tenachi, Ibata, Diakogiannis의 2023년 Physical Symbolic Optimization(NeurIPS ML4PhysicalSciences workshop, arXiv:2312.03612)은 물리 차원 규칙을 이용해 식 생성 공간을 제한한다. 저자들은 SRBench Feynman benchmark에서 0.1% 초과 잡음이 있는 조건에서의 성능과 10% 잡음 수준에서도 견딜 수 있는 결과를 보고했다. 이는 저자의 연구 표본/벤치마크 주장이지 우리의 단위 의미 오류 검출률이 아니다. 정확한 잡음 생성 정의별 결과와 제조 데이터 전이 성능을 이번 조사에서 재현하지 않았으므로 not found. https://arxiv.org/abs/2312.03612 ; https://ml4physicalsciences.github.io/2023/files/NeurIPS_ML4PS_2023_89.pdf ; https://physo.readthedocs.io/en/latest/r_features.html

차원만의 식 생성 규칙을 보강할 수 있다. D(x)∈Q⁷를 순서 (M,L,T,I,Θ,N,J)의 기본 차원 지수 벡터라고 두면 다음 식은 수학적 차원 대수다.

$$
D(ab)=D(a)+D(b),\quad
D(a/b)=D(a)-D(b),\quad
D(a^r)=r D(a).
$$

토크·에너지는 D=(1,2,−2,0,0,0,0), 압력 상태/차이는 D=(1,−1,−2,0,0,0,0), 온도점/차이는 D=(0,0,0,0,1,0,0)이다. 근거: QUDT 스키마 및 FMI 차원 정의, NIST SI 변환. https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://fmi-standard.org/docs/3.0.2/ ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9

[제안] D 외에 K(종류), R(역할), F(reference/frame), S(대상·화학종·기저), A(연산 서명)의 속성을 expression grammar의 각 node에 전파한다. 이름/설명/LLM/통계 추론은 candidate 생성기로만 쓴다.

$$
\Gamma\vdash e:\langle D,K,R,F,S,A\rangle.
$$

Γ는 검토된 타입 환경, e는 식 또는 adapter 호출이다. 어떤 규칙으로 해당 타입이 나왔는지 proof trace를 남긴다. ML의 confidence가 높다는 이유로 unknown reference나 quantity kind를 자동으로 확정하지 않는다. 차원 제약이 있는 학습기가 의미 일치까지 보장하는 공개 연구 및 우리 엔진에서의 학습 정확도: not found.

### 7.3 최적화와 제어 손실에서 단위 의미를 제거하지 말 것

[제안] 설정값 탐색 objective가 온도 오차, 잔류 수분, 비용을 합산할 경우 기준 scale과 의미를 사전 등록한다.

$$
J=w_T\left(\frac{T-T^*}{s_T}\right)^2+
w_X\left(\frac{X-X^*}{s_X}\right)^2+
w_C\frac{C-C^*}{s_C}.
$$

T,T*는 동일 온도점[K], s_T>0은 온도차[K], X,X*는 동일 dry/wet 등의 기저로 정의된 수분량, s_X>0은 같은 기저의 스케일, C,C*는 같은 화폐/비용 기간, s_C>0은 비용 스케일이다. w들은 무차원 가중치이며 위 식은 예시 설계다. 기준과 가중치는 사용 목적에 따라 고정하며 실제 프로젝트 값을 임의 선정하지 않는다. s_T 또는 s_X의 보편 권장값과 w의 최적값은 not found.

단위 변환에 따른 objective의 수치 불변성을 검증한다. 온도 표현만 C↔F로 바꾸었을 때 T−T*와 s_T가 같은 비율로 변환되면 첫 항은 불변이다. 온도차를 온도점으로 변환하여 오프셋이 들어가면 objective의 의미가 바뀐다. 위 결론은 NIST의 affine 변환에서 유도했다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://www.cvxpy.org/tutorial/dcp/

## 8. 계측 피드백과 교정 — 실측 불확실성은 의미 모호성의 면허가 아니다

[보고] Yang, Bai, Duan, Meng, Chen, Gao (2025), Measurement: Sensors 101501은 전기 에너지 기준 계기의 디지털 교정 성적서(DCC) 사례를 논의했다. 구조화된 교정 결과, 계측량·단위·불확실성 등의 기계판독 및 추적성이 주요 내용이다. 이번 조사에서 원문 색인과 초록은 확인했으나 출판사 직접 열기가 403이었으므로 데이터, 교정 범위, 성능 수치의 상세 재현은 not found. https://doi.org/10.1016/j.measen.2024.101501

[제안] 실제 온도·압력 측정 계약의 최소 필드를 DCC에서 가져온 발상으로 설계한다: deviceId, measurandId, procedureId, calibrationCertificateId/hash, measuredValue, unit/role, reference source, calibration range, uncertainty, coverageFactor, environmental conditions, timestamp, validity. 장치별 교정 범위와 validity는 실제 문서에서 추출하고, 누락된 값은 unknown으로 남긴다.

선형 교정 예시:

$$
x=a_m z+b_m,\qquad y=a_u x+b_u.
$$

z는 raw count, a_m은 측정 단위/count, b_m은 측정 단위, y는 정준 물리값이다. a_m,b_m은 독립 계측으로 얻는 계수이고 a_u,b_u는 단위 정의에서 오는 계수이다. 둘을 같은 registry record로 취급하면 어떤 변경이 교정인지 단위 변경인지 구별할 수 없다. x가 절대온도점인지 온도차인지에 따라 a_u,b_u의 적용 규칙도 달라진다.

두 계수가 고정 상수이고 z에만 표준불확실성 u_z가 있다고 가정하면 u_y=|a_u a_m|u_z이다. a_m,b_m도 불확실하면 공분산 및 감도계수를 포함해 계산해야 한다. 그 일반적 측정 모델 관점의 근거: JCGM GUM-6:2020, https://www.bipm.org/en/doi/10.59161/jcgmgum-6-2020

[제안] unknown role/reference는 계측 수치의 불확실성과 다른 범주다. 의미를 모르는 값을 적당한 큰 분산의 normal noise로 바꾸거나 평균을 내서 연결하지 않는다. 먼저 의미를 확인하고 이후 독립 실험과 사전 합의 tolerance를 적용한다. 계측 오차 허용치가 넓다는 이유로 잘못 적용한 온도 오프셋이 통과해서는 안 된다.

## 9. QUDT·NIST·FMI 교차검증과 인접 분야의 결합

### 9.1 시드 세 곳 재확인 및 역할 분담

| 공개 시드 | 이번 확인 사항 | 이웃 분야와 결합할 위치 |
|---|---|---|
| QUDT OWL schema 3.1.11, 2026-02-19 수정 | quantity kind와 물리 차원/단위의 표현을 제공; 스키마 문서와 전체 vocab snapshot은 구별 | CF role, OPC conversionPolicy, FHIR 관측 definition 및 로봇 reference type을 프로젝트 extension으로 연결 |
| NIST SP 811 2008, Appendix B.9 | 변환 상수와 온도점/온도 간격의 권위 있는 독립 산술 기준 | CF의 집계 통계량, OPC pre/post offset, 복합단위 불가능성의 정답지 |
| FMI Cross-Check | 공개 FMU/결과 저장소; 일반 실행 호환성과 의미 타입 검증은 다른 목적 | 실제 importer matrix에 별도 양성/음성 semantic graph를 추가 |
| FMI 3.0.2, 2024-11-27 §2.4.9.2 | terminalKind 및 matchingRule; 회원 변수 역할 | 포트 단위 계약과 terminal 계약을 두 층으로 분리 |

원문 URL: https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://github.com/modelica/fmi-cross-check ; https://fmi-standard.org/docs/3.0.2/

QUDT의 공개 레코드를 어떤 외부 문서와 동일하다고 가정하지 않는다. 실제 데이터 버전 고정 및 SHA 계산은 구현 작업이며 이번에 실행하지 않았다. QUDT와 CF, UCUM, OPC, FHIR의 모든 항목에 대해 검증된 완전 자동 crosswalk는 not found.

### 9.2 FMI 3 terminal matching의 허용 범위가 의미 게이트보다 넓다

[확립] FMI 3.0.2 §2.4.9.2.2의 matchingRule은 plug/bus/sequence/none을 정의한다. plug는 이름 기반 모든 member의 일치, bus는 일부 member 일치로도 가능, sequence는 순서 기반이다. terminalKind는 선택 속성이며 matchingRule이 맞을 때 다른 또는 미상 종류의 terminal을 도구가 연결할 수 있는 여지를 명시한다. §2.4.9.2.3의 variableKind에는 signal과 inflow/outflow 등 연결 의미가 있다. https://fmi-standard.org/docs/3.0.2/

[제안] 우리 엔진은 일반 FMI importer가 허용하는 것보다 엄격한 domain contract를 선택한다. 예를 들어 둘 다 plug이고 memberName이 temperature, 압력 포트 p와 p가 각각 Pa라도 다음을 확인한다.

1. terminalKind는 도메인에서 검토된 대응표를 사용한다.
2. memberName, 배열 shape, 단위 비교가 끝나도 each member의 quantityKind/role/reference/causality를 검사한다.
3. 물리 연결의 potential/flow/stream 및 signal을 구별한다. 단순 equality와 보존법칙을 바꾸어 적용하지 않는다.
4. bus 연결에서 선택적인 진단 변수는 생략할 수 있지만 의무적인 reference input을 생략하면 E_REFERENCE_REQUIRED다.
5. FMI terminal의 matchingRule은 연결 후보 검색의 증거 중 하나이지 semantic 승인 토큰이 아니다.

이 정책이 모든 FMI 표준 구현에 의무적이라는 주장은 하지 않는다. 도구의 FMI 적합성 실패와 우리 엔진이 강화한 정책에 따른 거부를 별도 결과로 남겨야 한다. 알려지지 않은 terminalKind를 가진 FMU의 실제 2026년 importer별 의미 연결 성공/실패율: not found.

### 9.3 변환표를 재사용할 때의 조건·상수

[확립/유도] 다음 값은 단위 정의 또는 NIST SP 811 Appendix B.9에 의해 산술적으로 정해진다. 물리 공정의 추정 계수 범위와는 구별한다. 정준 온도 K, 정준 압력 Pa로 정한다.

| 변환 | 계수 a | 오프셋 b | 유효 조건 |
|---|---:|---:|---|
| °C 온도점→K | 1 K/°C | 273.15 K | 온도점, 동일 measurand |
| °F 온도점→K | 5/9 K/°F | 459.67×5/9 K | 온도점 |
| Δ°C→ΔK | 1 | 0 K | 온도 간격 |
| Δ°F→ΔK | 5/9 | 0 K | 온도 간격 |
| 분산 (°F)²→K² | 25/81 | 0 K² | 동일 정의의 온도차 분산 |
| kPa→Pa | 1000 Pa/kPa | 0 Pa | 동일 압력 종류/기준 |
| bar→Pa | 100000 Pa/bar | 0 Pa | 동일 압력 종류/기준 |
| standard atm→Pa | 101325 Pa/atm | 0 Pa | 표준 대기 단위 정의, 실측 주변압력 아님 |
| psi→Pa | 6894.757 Pa/psi | 0 Pa | NIST 표 표시 정밀도, 동일 reference |
| gauge→absolute | 단위 정규화 후 1 | r(t) Pa | 일반 단위 변환 아님; 명시된 시변 기준 값 필요 |
| N·m torque→J energy | 해당 없음 | 해당 없음 | 단위 변환 불가; 회전일 모델과 각도 필요 |

근거: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://qudt.org/vocab/quantitykind/GaugePressure.html ; https://fmi-standard.org/docs/3.0.2/ ; https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html

정확한 환산 계수의 범위는 고정된 정의의 singleton이다. 예를 들어 5/9는 학습할 값이 아니다. 단위 변환의 수치 정의가 성립하는 구간과 모델의 물리 적용 범위를 분리한다. 현재의 평형 온도·압력 기반 제조 모델에서는 T_abs≥0 K 및 p_abs≥0 Pa가 기본 도메인 검사 후보이며, 실제 solver는 0에서 정의되지 않는 식이나 더 좁은 범위를 가질 수 있다. 이를 특수 계에서의 모든 열역학적 상태에 일반화하지 않는다. 기기별 교정 slope/intercept 범위, 절대압·온도 허용 영역, stale 시간, 물리 검증 tolerance는 not found.

## 10. 의미 타입 컴파일러: 제안 상세

### 10.1 사전 메타데이터 및 판정 관계

PortContract를 P=(id,D,K,R,U,F,S,A,H,V,Π)로 정의한다.

| 기호 | 필드와 의미 | 출처/설계 이유 |
|---|---|---|
| id | 포트, 모델, 변수 식별자 | FMI 모델 설명 https://fmi-standard.org/docs/3.0.2/ |
| D | 차원 벡터, angle 보조정보 | QUDT/FMI https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html |
| K | 검토된 quantity kind ID, 원본 명칭, mapping provenance | QUDT 및 LOINC 매핑 실패 https://doi.org/10.3346/jkms.2025.40.e4 |
| R | point, absolute, delta, referenced, ordinary 및 통계 역할 | CF §3.1.2 https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html |
| U | 실제 숫자 단위, 표시 단위, 정준 변환 방향 및 정확도 | NIST/FMI https://fmi-standard.org/docs/3.0.2/ |
| F | datum, frame, origin, reference source 및 시각 정책 | PhysFRAME https://doi.org/10.1145/3468264.3468608 |
| S | 대상, 매질·화학종, 분모/기저, 위치, 관측 방법 | FHIR https://hl7.org/fhir/R5/observationdefinition.html |
| A | 연산/포트의 역할, causality, shape, terminal 계약 | FMI 3.0.2 https://fmi-standard.org/docs/3.0.2/ |
| H | schema/registry/mapping/contract 해시 및 metadataEpoch | OPC SemanticsChanged https://reference.opcfoundation.org/specs/OPC-10000-8/5.2 |
| V | 유효 영역, freshness, calibration/uncertainty 정보 | 측정 모델 https://www.bipm.org/en/doi/10.59161/jcgmgum-6-2020 |
| Π | 승인된 변환 정책/연산 목록 | OPC §6.6.3 https://reference.opcfoundation.org/specs/OPC-10000-8/full |

이는 프로젝트 IR 제안으로 QUDT나 FMI의 실제 XML 필드 이름을 그대로 옮긴 것이 아니다. 필수성은 종류별 계약으로 결정하며, 존재 여부와 의미 불명의 경우를 구별한다. 예를 들어 scalar energy의 CAD 좌표 frame이 무관하면 NOT_APPLICABLE로 표시하고, torque의 회전축을 모르는 경우는 UNKNOWN으로 표시한다.

직접 연결 허가는 다음의 독립 술어의 conjunction이다.

$$
\begin{aligned}
C_{\rm direct}(s,d)=&\ Known(s,d)\land D_s=D_d\\
&\land KindCompatible(K_s,K_d)\\
&\land RoleCompatible(R_s,R_d)\\
&\land ReferenceCompatible(F_s,F_d)\\
&\land SemanticContextCompatible(S_s,S_d,A_s,A_d)\\
&\land UnitTransformVerified(U_s,U_d,R_s)\\
&\land PolicyAllows(\Pi_s,\Pi_d)\land VersionValid(H_s,H_d).
\end{aligned}
$$

단순 동일성보다 넓은 KindCompatible은 검토된 방향성 매핑만 허용한다. role/기준의 변경은 direct 호환성에 넣지 않고 명시적 adapter A_f의 계약을 별도로 검증한다.

$$
\Gamma\vdash A_f: (P_1,\dots,P_n)\to P_o,\qquad
\forall i,\ C_{\rm direct}(s_i,P_i)=\mathrm{PASS},\quad
C_{\rm direct}(P_o,d)=\mathrm{PASS}.
$$

Adapter 내부에서 사용되는 법칙, 입력 인자, 도메인, 변환 근거, 물리 상태/시간은 실행 및 replay 계약에 포함한다. Unknown은 Boolean false에 뭉개지 않고 별도 진단 코드를 제공한다. 이 수식들은 인접 분야에서 차용한 프로젝트 설계이며 표준에 동일 수식이 제시돼 있다는 뜻이 아니다.

### 10.2 동작 절차와 진단

~~~text
IMPORT (raw FMI / CAD / measurement metadata)
  preserve source definitions + version
  -> parse dimensions + unit transforms
  -> resolve kind & role & reference & measurand
  -> mark UNKNOWN or CONFLICT explicitly

COMPILE (typed graph)
  for each proposed edge or adapter:
    verify kind/role/reference/context
    verify policy intersection and transform direction
    verify complete required terminal members
    if mismatch -> REJECT, no executable edge
    if unknown  -> BLOCK, report missing evidence
  seal graph + transform plans + registry/mapping hashes

EXECUTE (sealed graph)
  before numeric delivery:
    check valid epoch, runtime domain, reference samples & freshness
    apply approved transform exactly once
    on invalid -> stop affected coupling according to approved atomic policy

RESTORE
  rebind same metadata and reference source/state
  verify exact version or run explicit migration + revalidation
~~~

진단은 차원 불일치와 종류 불일치, 역할 불명, 참조 누락, 잘못된 관측 대상, 단위 정책 제한, metadataEpoch 만료, 복합단위 변환 불가능을 구별한다. 거부 시 시뮬레이션 상태에 어떤 변경도 적용되지 않는 것을 시험한다. 외부 FMU의 메타데이터 추출을 위해 필요한 파일 읽기는 허용되나 semantic compile 실패 후 물리 실행 호출은 금지한다. 이 절차는 CF의 명시 역할, OPC의 변경 통지·변환 정책, FMI terminal contract, DCP의 보수적 인증을 결합한 제안이다.

### 10.3 적용 범위에 대한 결정

- 초기 범위는 스칼라 실수의 SI ratio/affine, 승인된 pressure reference adapter, 토크/에너지 구별, 통계량·제어 입력 타입으로 제한한다.
- 기하학적 CAD/STEP face 접촉은 후보를 생성할 수 있어도 quantity kind를 증명하지 않는다.
- 절대압력과 차압을 구별하되 정상 물리 연결이 요구하는 서로 다른 위치의 압력 포트 간 coupling은 허용한다.
- 비선형 단위와 참조 상태 의존 물성은 검토된 특수 모델을 등록하기 전까지 차단한다. 데이터가 충분하면 차후 확장 가능하다.
- 의미가 확정된 고정 그래프에서 수치변환은 빠른 실행 계획을 사용하고 실시간 메타데이터 변경은 재컴파일한다.

현재 엔진 저장소 전체 구현과 성능을 조사하지 않았으므로 위 설계가 이미 적용됐는지, 어떤 파일에 수정할지, 처리 시간이 얼마인지는 not found.

## 11. 추가 회귀시험 — 기존 fixture에 인접 분야의 실패 경로를 추가

아래 fixture는 선행 보고서의 단순 °C→K, delta, gauge/absolute, torque/energy 테스트를 보완하는 합성 정답지다. 실제 FMU 생성이나 CI 실행은 수행하지 않았다. 모든 양성 사례에는 생략된 메타데이터가 계약에 맞게 존재한다고 가정하고 음성 사례에는 지정된 결함 하나 또는 복합 결함을 명시한다. 산술은 위 식에 따른 계산이다.

### 11.1 CF/통계/패킹

근거: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html ; https://cfconventions.org/Data/cf-documents/requirements-recommendations/conformance-1.12.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9

| ID | 소스 및 상황 | 기대 출력/판정 |
|---|---|---|
| CF-P01 | 32 °F point → K point | 273.15 K |
| CF-P02 | 18 °F difference → K difference | 10 K |
| CF-P03 | 20/30 °C 표본 평균 → K point | 298.15 K |
| CF-P04 | 20/30 °C의 표본분산 → K² | 50 K² |
| CF-P05 | 68/86 °F의 표본분산 162 (°F)² → K² | 50 K² |
| CF-P06 | 범위 18 °F → K interval | 10 K |
| CF-P07 | 25 °C predicted, 20 °C observed → 잔차 | 5 K |
| CF-P08 | packed count=2500, slope .01, intercept −5 °C, 온도점 | 293.15 K |
| CF-P09 | A=2 kg/m², T=50 °C, 명시적 K 변환 후 곱 | 646.30 kg·K/m² |
| CF-N01 | standard_name과 unit은 동일, units_metadata=unknown | BLOCK_UNKNOWN_ROLE |
| CF-N02 | temperature standard_deviation이 on_scale로 선언 | E_STATISTIC_ROLE_CONFLICT |
| CF-N03 | 50 K² variance를 온도차 K 입력에 직접 연결 | E_DIMENSION_OR_STATISTIC |
| CF-N04 | 표준오차 2 °C를 온도점 변환으로 전달 | E_STATISTIC_ROLE_CONFLICT |
| CF-N05 | z_C=100 kg·°C/m², A와 T 인자를 잃음 | E_NONRECOVERABLE_REFERENCE |
| CF-N06 | unpack→unit transform→unit transform 중복 적용 | E_CONVERSION_OWNER 또는 숫자 oracle 실패 |
| CF-N07 | 실제 K 저장값에 °C displayUnit만 있는 상황에서 273.15 중복 | E_DISPLAY_NOT_STORAGE 또는 oracle 실패 |

### 11.2 기준 상태, 산업 자동화, replay

근거: https://qudt.org/vocab/quantitykind/GaugePressure.html ; https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://reference.opcfoundation.org/specs/OPC-10000-8/5.2 ; https://doi.org/10.1145/3468264.3468608

| ID | 소스 및 조건 | 기대 출력/판정 |
|---|---|---|
| REF-P01 | −80 kPa(g), r_A=98 kPa(abs), 명시적 adapter | 18 kPa(abs) |
| REF-P02 | 같은 p_abs=18 kPa, r_B=95 kPa, 명시적 재기준 | −77 kPa(g,B) |
| REF-P03 | g=−80 kPa, r_A(t0)=98 kPa, r_A(t1)=96 kPa, 같은 승인 reference source | p_abs=18,16 kPa |
| REF-P04 | gauge와 기준압의 단위를 함께 kPa→Pa로 정규화 | REF-P03과 물리값 동일 |
| REF-P05 | u_g=20 Pa, u_r=30 Pa, ρ=0 합성 자료 | u_p=√1300 Pa |
| REF-P06 | u_g=20 Pa, u_r=30 Pa, ρ=0.5 합성 자료 | u_p=√1900 Pa |
| REF-N01 | gauge datum A→B direct edge, 값과 단위 동일 | E_REFERENCE_MISMATCH |
| REF-N02 | 기준이 필요하지만 표준 대기 상수로 몰래 대체 | E_REFERENCE_REQUIRED |
| REF-N03 | r의 시각이 허용 freshness 초과 | E_STALE_REFERENCE |
| REF-N04 | r의 datum을 게이지압으로 잘못 선언 | E_REFERENCE_ROLE |
| REF-N05 | g+r<0 Pa(abs), 본 제조 모델의 범위 밖 | E_DOMAIN |
| REF-N06 | r_A를 r_B에 의존, r_B를 r_A에 의존하며 기준 결정 자료 없음 | E_UNRESOLVED_REFERENCE_CYCLE |
| REF-N07 | 복원 시 reference source ID 또는 metadataEpoch 변경 | E_SEMANTIC_EPOCH_MISMATCH |
| REF-N08 | 변환 가능 단위이나 EXACT_ONLY로 선언 | E_CONVERSION_POLICY |
| REF-N09 | OPC 변환 divisor=0 또는 factor NaN | E_INVALID_TRANSFORM |
| REF-N10 | 동일 수치 샘플의 engineering unit이 kPa→Pa로 변경, 기존 승인 유지 | E_SEMANTIC_EPOCH_MISMATCH |
| REF-N11 | 유효한 참조 시점이 없는데 예측 값으로 대체 | E_REFERENCE_TIME_INVALID |

REF-P05/P06의 수치는 실제 센서 불확실성 범위가 아니라 분산 전파 시험 입력이다. 마지막 다섯 시험은 선행 보고서의 단순 압력 단위 환산을 산업 계측의 재검증 문제로 확장한다.

### 11.3 타입 산술·제어·도메인 연산

근거: https://mpusz.github.io/mp-units/HEAD/blog/2025/12/24/mp-units-250-released/ ; https://www9.open-std.org/JTC1/SC22/WG21/docs/papers/2026/p4185r2.html ; https://doi.org/10.1109/ICRA57147.2024.10611413 ; https://fmi-standard.org/docs/3.0.2/

| ID | 입력 | 기대 출력/판정 |
|---|---|---|
| TYPE-P01 | 온도점 20,30 °C, 가중치 0.5/0.5, affineAverage | 25 °C |
| TYPE-P02 | 온도점 20,30 °C, 가중치 −1,+1, Difference | 10 K |
| TYPE-P03 | 20 °C point + 10 K interval | 30 °C point |
| TYPE-P04 | 10 N·m torque와 3 rad, 같은 축, constant torque work model | 30 J |
| TYPE-P05 | 10 N·m torque와 2 rad/s, 같은 축, power model | 20 W |
| TYPE-P06 | T*=30 °C,T=20 °C,K_P=2 W/K, P 제어기 | 20 W |
| TYPE-P07 | 20 °C state point를 absolute magnitude로 명시 추출 | 293.15 K |
| TYPE-N01 | 20 °C와 30 °C point의 raw 덧셈 | E_AFFINE_OPERATION |
| TYPE-N02 | 20 °C/10 °C를 절대 온도비로 처리 | E_POINT_RATIO |
| TYPE-N03 | 명명되지 않은 10 N·m → Torque 포트 | BLOCK_UNKNOWN_KIND |
| TYPE-N04 | 10 N·m Torque → Energy 10 J direct | E_KIND_MISMATCH |
| TYPE-N05 | 10 J Energy → Torque direct | E_KIND_MISMATCH |
| TYPE-N06 | work model에 회전각 또는 축 reference 없음 | E_ADAPTER_INPUT_REQUIRED |
| TYPE-N07 | K_P의 단위 W/K가 아니라 W인데 e_T를 곱함 | E_OPERATOR_SIGNATURE |
| TYPE-N08 | 제어 오차 e_T[K]를 절대온도 상태로 direct 연결 | E_ROLE_MISMATCH |
| TYPE-N09 | 종류가 Energy인 값을 MechanicalEnergy로 근거 없이 다운캐스트 | E_UNAPPROVED_SPECIALIZATION |
| TYPE-N10 | ML 추론이 0.99 confidence로 온도 역할 추측했으나 승인 자료 없음 | BLOCK_UNKNOWN_ROLE |

### 11.4 FMI terminal 및 교차 실행 시험

근거: https://fmi-standard.org/docs/3.0.2/ ; https://github.com/modelica/fmi-cross-check ; https://github.com/modelica/Reference-FMUs

| ID | terminal 구조 | 기대 |
|---|---|---|
| FMI-P01 | plug, 같은 domain terminalKind, 모든 필수 member 의미 일치, °F point→K point | compile PASS, 수치 oracle 일치 |
| FMI-P02 | bus, 진단 member만 누락, 모든 필수 물리 member 있음 | 승인된 선택 member 정책에서 PASS |
| FMI-P03 | sequence, 같은 순서와 shape, 모든 member의 서명 일치 | PASS |
| FMI-P04 | 절대압 reference adapter의 별도 포트와 시변 source가 모두 존재 | PASS |
| FMI-N01 | plug, memberName p 및 Pa 동일, source gauge/sink absolute | REJECT |
| FMI-N02 | plug, memberName T 및 K 동일, source delta/sink point | REJECT |
| FMI-N03 | sequence, shape/count 동일, 한 member torque/energy 의미 교환 | REJECT |
| FMI-N04 | bus, reference member 누락 | REJECT |
| FMI-N05 | terminalKind 미상, matchingRule만 일치 | BLOCK |
| FMI-N06 | variableKind flow와 signal이 단위만 동일 | REJECT |
| FMI-N07 | FMU의 quantity와 QUDT mapping 상충, unit은 정상 | BLOCK_CONFLICT |
| FMI-N08 | exporter 또는 importer 변환을 적용한 뒤 host가 중복 변환 | oracle 실패 |
| FMI-N09 | 외부 도구의 conformance 결과가 PASS이나 계약은 틀림 | 우리 semantic gate는 REJECT |

공개 cross-check의 사례를 새로운 semantic 음성 그래프의 실행 장치와 구별한다. FMI 2 계열에는 3.0 terminal metadata를 기대하지 않고 engine sidecar에서 계약을 표현한다. 실제 수치 사례의 최소 source FMU는 상수/시간함수 출력, sink FMU는 echo 또는 기록, reference FMU는 승인된 시계열을 제공하도록 설계한다. 이 구조를 FMI 2/3, ME/CS(실제 지원되는 조합에 한해), 자체 모델→FMU, FMU→자체 모델 등으로 교차 시험한다. 모든 importer의 terminal/negative conformance 공개 집계값과 이 fixture 실행 결과는 not found.

### 11.5 매핑·거부 경로·의미 보존 변이 시험

의료 데이터의 매핑 실패와 OPC의 의미 변경을 참고한 제안이다. https://doi.org/10.3346/jkms.2025.40.e4 ; https://reference.opcfoundation.org/specs/OPC-10000-8/5.2

| ID | 변이 또는 입력 | 기대 |
|---|---|---|
| MAP-P01 | 별도 단위 별칭이 승인된 동일 kind/role/ref에 대응 | 허용, canonical value 동일 |
| MAP-P02 | 에너지 포트에 명시적으로 승인된 mechanical energy 일반화 | 승인 방향이면 허용 |
| MAP-N01 | QUDT의 같은 차원만 근거로 Torque와 Energy를 동치화 | E_KIND_MISMATCH |
| MAP-N02 | 같은 mol/(m²·s)의 species A 플럭스와 species B 플럭스 직접 연결 | E_SPECIES_MISMATCH |
| MAP-N03 | dry basis와 wet basis 수분 질량분율을 1 단위라며 identity 전달 | E_BASIS_MISMATCH |
| MAP-N04 | 동일한 센서명과 Pa이지만 서로 다른 측정 대상의 관측을 같은 fact로 덮어씀 | E_MEASURAND_IDENTITY |
| MAP-N05 | 미등록 단위 namespace를 등록된 코드와 같은 정수 ID라며 허용 | E_UNIT_NAMESPACE |
| MAP-N06 | 실제 측정 절차에 의존하는 arbitrary unit을 무차원으로 연결 | E_ARBITRARY_UNIT |
| MAP-N07 | metadataEpoch 비교 삭제 mutation | REF-N07/N10 중 하나 이상 실패해야 함 |
| MAP-N08 | 양방향 종류 동치화 mutation | TYPE-N09 실패해야 함 |
| MAP-N09 | ΔT 통계량에 offset을 넣는 mutation | CF-P02/P04/P05/P06 및 N02/N04 검출 |
| MAP-N10 | unknown default allow mutation | CF-N01, TYPE-N10, FMI-N05 검출 |
| MAP-N11 | reference 101325 Pa default mutation | REF-N02 검출 |
| MAP-N12 | 단위 변환 후 해시·provenance 누락 | E_UNAUDITABLE_PLAN |

통계량·관측 자료의 틀린 값이 실제 정상 수치 범위 안에 들어오는 경우도 포함한다. 예를 들어 gauge 0 Pa와 vacuum absolute 0 Pa가 수치상 같다는 것, torque 10과 energy 10이 동일 double이라는 것은 양성 근거가 아니다.

## 12. 판정 계약·측정 가능한 검증 성과

[제안] 공개 conformance의 분모와 제품의 검증 분모를 나눈다. 시험 모음 버전, 실행기 버전, registry 해시, 테스트 상태, 기대 이유 코드, 실제 수치 및 호출 횟수를 저장한다.

$$
Coverage_{\rm kind}=\frac{N_{\rm approved\ required\ ports}}{N_{\rm required\ ports}},\qquad
ExactMappingRate=\frac{N_{\rm correct\ exact\ mappings}}{N_{\rm reviewed\ mappings}}.
$$

$$
PositivePass=\frac{N_{\rm valid\ fixtures\ with\ correct\ values}}{N_{\rm registered\ positive}},\quad
NegativeReject=\frac{N_{\rm invalid\ fixtures\ blocked\ before\ execution}}{N_{\rm registered\ negative}}.
$$

$$
SilentInvalid=N_{\rm invalid\ fixtures\ reaching\ execution},\qquad
MutationKill=\frac{N_{\rm detected\ non-equivalent\ mutants}}{N_{\rm registered\ non-equivalent\ mutants}}.
$$

N은 개수, 모든 비율은 무차원이다. unknown과 미실행을 임의로 분모에서 제거하지 않는다. positive/negative 및 mutation의 성과는 명세된 테스트 집합을 대상으로 하며, 생산 환경에서 미지의 모든 오류를 검출한다는 의미가 아니다. PhysFRAME의 precision과 LOINC 일치율에서 배운 분모 구분을 적용했다. https://doi.org/10.1145/3468264.3468608 ; https://doi.org/10.3346/jkms.2025.40.e4

정확한 환산 oracle은 소수/유리수 표현을 독립 계산한다. 구현값 y와 oracle y*를 비교하는 예시는 다음과 같다.

$$
|y-y^*|\le\epsilon_{\rm abs}+\epsilon_{\rm rel}|y^*|.
$$

ε_abs는 타깃 단위, ε_rel은 무차원이다. ε_abs 및 ε_rel은 변환표 정밀도와 실행기의 부동소수점 정책을 고정한 뒤 사전 승인한다. 보편 제조 검증 허용 오차는 not found. 음성 시험의 기대는 tolerance가 아니라 REJECT/BLOCK 및 실행 side effect 0이다. 최소 목표(제안)는 등록 필수 양성·음성 각각 100%, SilentInvalid=0, 필수 비동등 변이 검출 100%다. 이는 제품의 현재 측정 성과가 아니다.

참고용 위험 추정(통계적 가정하에서만): 만약 독립 동일 분포의 무작위 도전 n개에서 silent invalid가 0개라면 Bernoulli 실패 확률 p에 대해 한쪽 (1−α) 상한은

$$
p_U=1-\alpha^{1/n}.
$$

이는 P(0 failures)=(1−p)^n에서 직접 유도한 것이다. 예를 들어 독립 무작위 도전 100개, α=.05라면 상한은 약 2.95%다. 고정·상관된 mutation fixture에는 이 통계적 보증을 적용하지 않는다. 그러므로 필수 사례 100%를 통과해도 미지의 입력에 대한 실제 오류확률 0이라고 주장할 수 없다. 우리 공통 엔진의 실제 무작위 표본 오류율 및 적절한 샘플링 분포는 not found.

추가 판정 지표: UNKNOWN으로 보류된 후보/전체 후보, 거부 원인별 빈도, 수동 검토 이후 정확/오매핑/미해결 수, 모델 및 importer 조합별 conformance coverage, 승인된 reference source의 재현 성공률. 실제 성능·latency·메모리 비용은 계측해서 결정한다. 외부 논문의 81.05% 또는 82.3%를 목표치로 가져오지 않는다.

## 13. 우리 공통 물리 엔진에서 무엇을 우선 바꿀 것인가

다음은 제공된 공정 범위(진공·열처리·건조·배관·표면 반응·실측 비교)를 바탕으로 한 적용안이다. 실제 코드 파일, 구현된 변수 이름, 모델 정확도 점수는 이번에 확인하지 않았다. 내부 현황의 공개 URL은 not found.

| 우선순위 | 적용 지점 | 조치 | 통과 조건 |
|---|---|---|---|
| P0 | 공통 연결 컴파일러 | kind/role/reference/정준 단위/변환 권한이 모두 확인된 edge만 생성 | 필수 음성 거부, side effect 0 |
| P0 | 진공 pump-down | 기준압의 source·시각·datum을 분리, absolute sink에 gauge 직결 금지 | REF-P/N, vacuum 모델별 도메인 |
| P0 | 열처리와 건조·계측 | 온도 상태/차이/오차/표준편차/분산의 타입 분리 | CF-P/N, TYPE-P/N |
| P1 | 외부 FMI | member별 kind 검사, terminal matching과 별도 gate | importer matrix의 FMI-P/N |
| P1 | 계측 및 replay | metadataEpoch, calibration·reference source, hash 고정 | REF-N07/10, 재검증 수행 |
| P1 | 설정값 탐색 | 타입 적합 그래프만 최적화; 스케일은 역할에 맞게 변환 | objective 단위 표현 불변 |
| P2 | 3D 배관·반응/흡착 | frame·방향·종/분모·표면/체적 역할의 타입 조합 확장 | 공정별 명시 어댑터와 독립 fixture |
| P2 | 학습과 자동 매핑 | ML/이름/형상은 후보 생성, 승인된 mapping만 실행 | 보류 상태 및 오매핑 회귀시험 |
| P3 | 독립 실험 검증 | 교정·측정 계약, 사전 tolerance, 정확도 지표 분리 | 의미 검증 이후 물리 검증 |

출처 및 근거: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html ; https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.1145/3468264.3468608 ; https://doi.org/10.3346/jkms.2025.40.e4 ; https://www.cvxpy.org/tutorial/dcp/ ; https://arxiv.org/abs/2312.03612 ; https://www.bipm.org/en/doi/10.59161/jcgmgum-6-2020

이 제안은 공정별 레버나 형상 패턴의 hard-coded 추천을 늘리려는 것이 아니다. 공정 독립의 타입 언어와 검증된 adapter signature를 먼저 구축하고 각 공정은 선언된 물리 계약을 공급하도록 하는 것이다. 단위 안전성을 고쳐도 미검증 3D elbow 상호작용, 물성 변화, 반응열, 시변 공급 등의 물리 모델 자체가 자동으로 검증되지는 않는다.

## 14. 근거의 경계, 논의 중인 사항 및 not found

**확립된 것:** affine 변환과 점/차이의 서로 다른 산술, 차원 일치가 의미 동일성을 보장하지 않는 사실, CF 1.11/1.12의 role metadata, OPC UA의 단위/물리량 분리와 conversion policy, FMI terminal의 matching 한계, UCUM의 특수·절차 의존 단위 구별. 각 원문은 앞 절에 명시했다.

**특정 환경에서 보고된 것:** 로봇의 참조 프레임 오류와 단위 관례의 실증, 국내 병원 LOINC의 매핑 불일치, PhySO의 합성식 benchmark 성능, DCC의 특정 계측 사례. 다른 산업에 같은 빈도나 효과를 기대할 근거는 없다.

**논의 중 또는 설계 선택:** C++ 2026 제안의 절대량 모델·타입 계층·구체 API, 공통 엔진이 허용할 종류 일반화 수준, unknown의 사용자 해결 방식, 선택형 terminal의 필수 reference 정책, reference freshness·정확도 tolerance. C++ 제안의 최종 채택은 not found.

**검색/확인하지 못한 근거:**
- CF 검사기 PR #1174/#1197 본문과 독립 음성 fixture별 실행 결과: not found(릴리스 색인은 확인).
- WG21 P3045R10 및 P4185R2 직접 원문 열기는 cache miss; 원문 검색 색인 내용만 인용. 최종 채택·실제 생산 적용 수: not found.
- 14 CFR 2026 govinfo 직접 열기 cache miss; 공개 규정 색인과 Cornell 대조 출처로 제한.
- Yang et al. 2025 논문의 상세 계측 계수·범위: not found(출판사 본문 403, 색인/초록 확인).
- 동일 차원인 torque/energy·gauge/absolute·point/delta의 전 산업 생산 오접속 확률: not found.
- 모든 FMI importer별 위 세 종류에 대한 표준화된 공개 negative conformance suite와 통과율: not found.
- 실제 공통 엔진의 의미 매핑 정확도, silent invalid 발생률, 독립 교정계수, 기준압 유효 시간·운영 범위·물리 tolerance: not found.
- QUDT, UCUM, CF, OPC, FHIR의 모든 개념을 동일 의미로 자동 변환하는 검증 완료된 crosswalk: not found.
- 로봇/ML 연구가 제시한 정확도를 공통 물리 엔진으로 직접 이전할 수 있다는 근거: not found.
- 본 문서의 fixture에 대한 실제 FMU/제품 실행 및 성능 실험: 미수행. 이 파일만 작성하며 코드·시험 파일은 변경하지 않는다.

표준의 메타데이터가 허용하거나 권장하는 범위와 프로젝트의 강제 실행 정책은 다르다. 본 문서는 보수적인 허가 정책을 제안했으며 이는 제품 소유자의 확정 결정을 대신하지 않는다.

## 15. 최종 요약 — 이웃 분야 시각이 우리 사례에서 바꾸는 것 → 출처

| 이 시각에서 추가할 변경 | 지지하는 출처 URL |
|---|---|
| 온도점·차이·unknown을 명시하고 통계·복합단위·패킹까지 시험 | https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html ; https://cfconventions.org/Data/cf-documents/requirements-recommendations/conformance-1.12.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| point/delta/absolute 및 명명된 물리량의 타입 산술 도입, torque-energy direct 거부 | https://mpusz.github.io/mp-units/HEAD/blog/2025/12/24/mp-units-250-released/ ; https://www9.open-std.org/JTC1/SC22/WG21/docs/papers/2026/p4185r2.html ; https://fmi-standard.org/docs/3.0.2/ |
| 변환 허가 정책 및 의미 변경 epoch를 계약에 포함 | https://reference.opcfoundation.org/specs/OPC-10000-8/full ; https://reference.opcfoundation.org/specs/OPC-10000-8/5.2 |
| 압력 datum·좌표계·제어 기준을 타입으로 만들고 물리 연산만 명시적으로 허용 | https://doi.org/10.1145/3468264.3468608 ; https://doi.org/10.1109/ICRA57147.2024.10611413 ; https://qudt.org/vocab/quantitykind/GaugePressure.html |
| 측정 대상·방법·시각·교정 정보와 단위 코드 매핑을 분리 검토 | https://hl7.org/fhir/R5/observationdefinition.html ; https://ucum.org/ucum ; https://doi.org/10.3346/jkms.2025.40.e4 ; https://doi.org/10.1016/j.measen.2024.101501 |
| fact identity와 포트 compatibility를 분리하고 문맥을 보존 | https://www.xbrl.org/Specification/oim/REC-2021-10-13/oim-REC-2021-10-13.html |
| 의미 unknown을 실행 전에 보류하고 최적화/ML은 후보 생성으로 제한 | https://www.cvxpy.org/tutorial/dcp/ ; https://arxiv.org/abs/2312.03612 |
| QUDT·NIST·FMI 교차 대조에 terminal 및 semantic 음성 회귀시험을 더하고 물리 실험 정확도와 별도 판정 | https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://github.com/modelica/fmi-cross-check ; https://fmi-standard.org/docs/3.0.2/ |
