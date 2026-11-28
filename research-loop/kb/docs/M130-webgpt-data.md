---
id: M130-webgpt-data
question_id: M130
domain: manufacturing-processes
source: webgpt-data
title: 도장품 냉각의 재도장·취급 가능 온도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COOL_A,SENSOR_PAINT_COOL_B,SENSOR_PAINT_FINAL_COOL 행의 공정 모델·실측 연결 한계
---
# M130 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 코팅 부품 냉각 종료 시각의 재사용 가능한 실험 근거와 검증 자산

조사일: 2026-11-29. 대상: 도장·코팅 후 냉각, 금속 가공, 배터리 부품, 조립 및 이송 공정의 이산시간 물리 모델. 일반 웹 검색과 공개 원 논문·데이터 저장소·공식 코드 문서를 이용했다. Deep Research는 사용하지 않았다.

## 0. 결론 — 공개 자료를 무엇에 쓸 것인가

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M130/webgpt.md 를 master에서 GitHub 플러그인으로 읽었다. 기존 보고서의 도장 알루미늄 자연공랭, 무도장 강제공랭, 분말도장 로 프로파일, 고온 강판 및 IR 보정 사례, 모델 계층과 표준 설명은 반복하지 않고, 그 조사에 없던 재사용 자산을 우선한다.

**추천은 '1상태 열수지 + 필요할 때 두께 방향 다층 모델' 자체보다, 서로 다른 종류의 근거를 분리해서 검증 원장을 만드는 것이다.** 코팅 강판의 CC BY 4.0 원시 온도 파일, 흑연 코팅 알루미늄의 IR 냉각곡선, 공랭 충전층의 교정 열전대·IR 원자료, 금속봉의 열전도/대류 역문제 재현 패키지, MOOSE의 독립 수치 기준시험, FiPy와 ht의 공개 코드가 특히 유용하다. 다만 이 자료들을 합쳐도 동일 산업 부품에서 질량·도막 두께·열물성·풍속 이력·온도·불확도가 모두 알려진 독립 검증을 대체할 수는 없다.

| 구분 | 이번 조사 판정 | 대표 원 출처 |
|---|---|---|
| 가장 가까운 공개 원자료 | 코팅 강판의 온도 이력 XLSX, 방향별 풍속 조건, 무도장 대조군. 실제로 서미스터 사용; 별도 IR 이미지 존재 | https://data.mendeley.com/datasets/gnhjwsf6jf/2 ; https://doi.org/10.1016/j.dib.2020.105445 |
| 가장 가까운 IR 냉각곡선 | GRAPHIT 33 양면 코팅 알루미늄 평판, 수직/수평 자연냉각, Fig. 7. 온도 교정 범위 제시. 원시 배열 및 코드 미공개 | https://doi.org/10.1007/s10921-025-01259-w |
| 산업 형상 후보 | 용융아연도금 강판 냉각탑 DOCX 데이터. 원시표·실측/CFD 구분은 추가 확인 필요 | https://data.mendeley.com/datasets/3954hz2stk/1 ; https://ssrn.com/abstract=4070426 |
| 계측 계약의 최선의 참고 | 공랭 충전층 9회 실험, 다점 교정 TC, IR, 유량·주변환경·설비 입력 시계열 및 알려진 이상치 | https://data.mendeley.com/datasets/3pp86gdvh4/2 ; https://doi.org/10.1016/j.dib.2025.111743 |
| 역추정 재현 | 금속봉 CSV·Excel, Python 추정 코드 별도 DOI. 기판 k와 h를 함께 추정하는 문제 | https://data.mendeley.com/datasets/sbcf36976g/1 ; https://zenodo.org/records/5683312 ; https://doi.org/10.1016/j.dib.2021.107632 |
| 수치 기준시험 | NAFEMS T3 / MOOSE, FiPy 경계조건 및 해석해 비교 | https://mooseframework.inl.gov/releases/moose/2022-06-13/modules/heat_conduction/nafems_t3_verif.html ; https://pages.nist.gov/fipy/en/stable/USAGE.html |
| 독립 경진대회 방식 | NIST AM Bench의 입력 선공개·관측량 정의·결과 평가 방식. 용융/응고 냉각이므로 코팅 후 공랭에는 전이 불가 | https://www.nist.gov/ambench/benchmark-test-data ; https://www.nist.gov/ambench/chal-amb2018-02-cr |
| 산업 코팅 냉각 종료 사건의 독립 실측 벤치마크 | not found — 본 조사에서 요구하는 전체 메타데이터와 원시 시계열, 재사용 권한이 모두 확인된 자료 | 아래 개별 결측표 참조 |

### 0.1 가정, 범위 및 조사의 한계

- 건식 공랭이며 코팅 경화 종료 후 고체 부품의 현열 제거가 기본 적용 범위라고 가정한다. 경화열, 상변태, 분무, 증발, 전기화학 발열은 없는 경우에 한한다. 취급 온도는 사용자가 별도로 승인한 공정 입력이다. ISO 13732-1의 범위는 고온 표면 접촉에 따른 화상 위험 평가이지 모든 제품의 보편적 허용 취급 온도를 정하는 것이 아니다. https://www.iso.org/standard/43558.html
- 문헌 중 정량 자료를 직접 다시 활용할 수 있는 저장소를 우선했다. 저장소의 파일 목록, 본문과 표·그림 위치, DOI, 명시 라이선스를 조사했지만 원시 ZIP/XLSX/DOCX를 실제 다운로드하여 파싱하거나 수치 코드를 실행하지 않았다. 일부 Mendeley, PMC, SSRN, Zenodo 원문 열기는 CAPTCHA/403/cache miss 등으로 실패했다. 해당 자료는 검색에 반환된 저자 원문 텍스트, 데이터 저장소 메타데이터와 출판사/기관 페이지를 교차 확인한 범위만 기록한다. 그림을 직접 디지타이징하지 않았다. 파일 수·바이트·교정 성적서 등 확인되지 않은 항목은 not found. not found는 이번 조사에서 발견/확인하지 못했다는 뜻이지 존재하지 않는다는 증명이 아니다.
- 공개 원자료의 관측값, 저자가 적합한 계수, CFD가 만든 값, 문헌 물성, 본 보고서가 제시한 합성 시험 입력을 다른 근거 등급으로 관리한다. 아래 제안한 분할·임계값·허용오차는 사용자 승인 전 설계안이다. 실제 적합·독립 검증의 합격을 주장하지 않는다.

## 1. 재사용 자산의 판정 기준 및 확보 순서

본 보고서가 제안하는 증거 등급은 E0(해석해/합성), E1(외부 수치해), E2(실측 그래프), E3(실측 숫자 배열), E4(입력·독립 물성·계측 불확도·검증 출력이 별도로 제공되는 실측)이다. 등급은 출처의 지위가 아니라 해당 **검증 주장에 필요한 자료의 충족도**를 나타낸다. 한 데이터셋이 센서 연동에는 E3이면서 산업 도장 부품의 냉각시간 검증에는 E2 미만일 수 있다. 계산 검증과 실험적 검증의 분리 원칙은 ASME V&V 20의 적용 범위와 INL MOOSE의 코드 검증 절차를 참조했다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 ; https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/presentation/index.html

| ID | 자산/유형 | 접근 방법 | 라이선스 | 확인 규모 | 본 공정 적용 우선순위 |
|---|---|---|---|---|---|
| A1 | Silva·Calado 코팅 강판, 원시 실측 XLSX | Mendeley V2 Download All, 논문 Fig.2–10 | CC BY 4.0 데이터 | 도료 5종+무도장 참조, 거리 3종×공기 조건 3종, 조합당 2~3회 실험이라는 저자 설명; 총 파일 수·용량 not found | 1 |
| A2 | Zallinger 등 흑연 코팅 평판 IR, 논문 그림 | Springer Fig.7–9, §3.3 | 논문 CC BY 4.0; 원자료/코드 not found | 수직·수평 두 배치, 1 Hz, 복수 시리즈; 정확한 N not found | 2 |
| A3 | Pan 용융아연도금강 냉각탑 | Mendeley V1 data.docx | CC BY 4.0 | 1.3 MB, DOCX 1개 | 3, 내용 확인 후 |
| A4 | Weber 등 공랭 충전층 | Mendeley V2, 폴더 1~9, 데이터 논문 Table 1/5 | CC BY 4.0 | 실험 9회, 약 60 Hz, 최대 300 min, TC 40개 초과, IR 영상; 총 다운로드 용량 not found | 1, 계측·결함 처리 |
| A5 | Tomanek·Stutts 금속봉 역문제 데이터 | Mendeley V1 CSV/XLSX | CC BY 4.0 | 세 데이터군, 총 CSV 및 행 수 not found | 2, 모델 식별 |
| A6 | oneDkhEstimator 재현 코드 | Zenodo V1.0.0 ZIP | Zenodo Other (Open), 구체적인 재배포 허가 not found | 7.2 kB | 참고/독립 구현 |
| A7 | Erazo-Aux 등 복합재 IR 펄스 냉각 | Mendeley V2 ZIP, 프레임 CSV | CC BY 4.0 | 시퀀스당 약 16–17 s, 120/145 frames/s, 양면; 총 바이트 not found | 3, 공간 온도 관측 |
| A8 | INL MOOSE / NAFEMS T3 | 코드·공식 입력 예제 | LGPL 2.1 (MOOSE; NAFEMS 원 보고서 별도) | 길이 0.1 m, 5/10요소, 32 s, 8 요소 유형의 비교표 | 1, 수치 검증 |
| A9 | NIST FiPy | 공식 문서·설치·코드 | NIST 사용 조건(고지와 면책 보존) | Robin 예제 100셀; 배포본 바이트 not found | 1, 독립 FV 기준 |
| A10 | Caleb Bell 등 ht | PyPI pip install ht, GitHub | MIT | 문서 1.2.0 확인; 정확한 상관식 수·배포 크기 not found | 1, Nu 구현 대조 |
| A11 | AM Bench 2018-02-CR | NIST 공개 도전 과제와 데이터 DOI | NIST 공개자료 사용 조건(해당 자료별 확인) | 3 스캔 조건, 표의 표본 수 참조 | 시험 설계 참고/범위 밖 |
| A12 | Cao steel-strip CFD 재현 자료 | Zenodo 21536576 (2026) | Open 표시, 구체 라이선스 not found | 9,072 HTC 기록→400면; 파일 바이트 not found | 보류, 수치 비교만 |

표의 근거 URL은 각 자산별 아래 상세 절에 명시한다. 1/2/3은 본 연구의 추천 획득 순서이지 원 저자의 순위가 아니다.

## 2. (d) 실측 데이터·그림: 직접적인 코팅 냉각과 산업 근접 자산

### A1. 코팅강판의 원시 온도 데이터 — 우선 획득할 공개 실험

Alvaro Caldeira e Rosa da Silva & Claudinei Rezende Calado (2020), *Data in Brief* 30, 105445, “Thermal and optical behavior dataset of surfaces coated with high reflectance and common materials under different conditions, used in Brazil”. DOI https://doi.org/10.1016/j.dib.2020.105445 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC7132077/ ; 데이터 Silva (2020), Mendeley Data V2 https://data.mendeley.com/datasets/gnhjwsf6jf/2 ; 버전 이력 https://data.mendeley.com/datasets/compare/gnhjwsf6jf .

- 데이터 수집: ABNT 1020 강판에 아크릴 일반 도료 2종, 고반사 안료 도료 3종을 한쪽에 도포한 시편과 무도장 대조판. IR 열원을 판에서 20, 40, 60 cm에 배치하고, 무송풍·정면 1 m/s·측면 1 m/s 조건을 조합했다. 저자는 Fig.2–10에 각 조합의 반복 중 한 실험을 도시했다고 설명한다. 실험 출력은 바깥쪽 도장 표면, 안쪽 표면, 상자 내부 공기의 온도. 주 시간 이력의 센서는 열전대가 아니라 서미스터 및 Arduino Mega 2560이다. https://pmc.ncbi.nlm.nih.gov/articles/PMC7132077/
- 획득: V2 저장소의 Raw temperature data and temperature profile graphs 폴더와 supplemental data를 내려받는다. 논문에서 명시한 예제 파일명은 “Raw temperature data 20cm_no airflow_1”. 동일 XLSX 내 다른 탭에 정리/필터된 온도 표 및 그래프가 있다고 설명한다. Fig.2–10은 가열·냉각 이력, Fig.11은 조건별 요약, Fig.12는 반사율, Fig.14–16 및 Table 2는 별도의 IR 영상과 방사율 설정별 온도 비교이다. Fig.2–10의 원시 서미스터 데이터를 그림에서 재추출하는 대신 원시 XLSX를 우선한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC7132077/ ; https://data.mendeley.com/datasets/gnhjwsf6jf/2
- 라이선스: 데이터 CC BY 4.0, 출처/버전·변경을 표시한다. 원시 파일 전체 개수, 행 수, 용량 및 실제 컬럼명: not found. https://data.mendeley.com/datasets/compare/gnhjwsf6jf ; https://creativecommons.org/licenses/by/4.0/
- 검증할 수 있는 것: 도막 유무와 풍향의 영향, 외표면–내표면–내부 공기의 구분, 열원 중단 전후 시계열 파서, 동일 조건 반복의 분산 추정, 서로 다른 공기 방향의 모델 선택. 열원 OFF 시각·초기온도·경계조건이 확인될 경우 해당 구간의 냉각시각 비교. 독립 열물성을 확인하기 전에는 h와 열용량을 동시에 적합한 결과를 공정의 고유 계수로 승격하지 않는다. 데이터 근거 https://doi.org/10.1016/j.dib.2020.105445 ; 이 보고서의 적용 제안.
- 알려진 문제: 논문 HTML에는 판 높이·길이 0.3 m와 두께 “1.5 m”라는 문구가 있다. 오기일 개연성이 있으나 본 조사에서는 정확한 단위 확인이 안 됐다. 1.5 mm로 조용히 보정하지 않는다. 원시 보충자료·치수 도면 확인 전 질량/체적·Biot 계산 금지. IR 영상은 FLIR E4, 1 m, 방사율 설정 0.85, 무송풍에서 수집된 별도 자료다. 실제 각 도막의 장파장·전반구 방사율 교정으로 간주하지 않는다. 태양/분광 반사율을 열복사 방사율과 혼동하지 않는다. 저자들은 도막 두께를 비슷하게 맞추기 위해 연마했다고 설명하지만 실제 도막 두께 배열, 기판·도막 개별 질량과 c_p, 열원 OFF의 로그, 개별 센서 확장불확도는 not found. 논문이 표시한 주변온도 일부는 대표 대조판 실험에서 가져온 값이므로 실제 파일의 동시 측정 채널과 구분해야 한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC7132077/

판정: 코팅 재료의 냉각 시계열 E3 후보로 매우 유용. **현 상태에서는 절대 냉각시간의 독립 E4 검증으로 승격 불가.** 저자가 정의한 서미스터 관측과 사용자가 요구한 TC/교정 IR 관측을 구분한다. 원시 파일을 실제 확인하기 전 반복 수와 열원 종료 시각을 임의 생성하지 않는다.

### A2. 흑연 코팅 알루미늄 판 — 교정 범위를 제시한 직접 냉각곡선

Philipp Zallinger, Gernot Mayr & Karin Nachbagauer (2025), *Journal of Nondestructive Evaluation* 44, 114, “Determination of Thermal Parameters using Thermography and Data Assimilation and its Application to the Convective Heat Transfer Coefficient”. https://doi.org/10.1007/s10921-025-01259-w ; https://link.springer.com/article/10.1007/s10921-025-01259-w

| 항목 | 확인 내용 |
|---|---|
| 시편 | AW6061-T6 100×100×1 mm 평판, 양면 GRAPHIT 33 흑화 코팅, 지지부 접촉 최소화. §3.1, Fig.2, §3.3 |
| 시작 | 열풍기로 주위보다 약 20 K 가열하고 균온을 위한 지연 이후 냉각 관측. 추가 가열원이 없는 반폐쇄 상자. 수직판과 수평판 |
| 관측 | FLIR X6900sc, 선택 교정 범위 283.15–363.15 K, 적분시간 267.658 µs, ROI 중앙 픽셀 평균, 1 Hz. 주변 공기는 TXDIN1600T 열전대로 관측 |
| 계측 한계 | NETD 0.025 K는 온도 분해능/잡음 지표이며 실제 절대온도 확장불확도가 아니다. 저자가 인용한 흡수율 (91.5±0.3)%를 곧바로 모든 파장·모든 방향의 전반구 방사율로 간주하지 않는다. 절대 교정 성적서 및 부착 TC 교차검증: not found |
| 도막 무시의 근거 | 저자 Eq.(17)에서 확산시간 기판 1.5×10⁻² s, 흑연 도막 1.2×10⁻⁴ s. 이 시험의 도막 동적 모델 생략에 사용. 모든 코팅의 보편 판정이 아님 |
| 원자료 위치 | Fig.7 냉각곡선 및 최초 프레임, Figs.8–9 h 추정곡선, Tables 6–7 반복 추정 표준편차 요약. 본문 Appendix A에 방향별 Nu 식. 원시 이미지/시간-온도 배열·코드: not found |
| 재사용 조건 | 논문 CC BY 4.0(권리 표시 별도 자료 제외); Data Availability 항목은 데이터셋 생성·분석 없음으로 기재되어 있고 Code Availability는 해당 없음으로 되어 있음. 실험 설명과 별개로 재현 원자료가 공개되었다고 해석하지 않는다 |
| 규모 | 수직/수평, 1 Hz, 복수 측정 시리즈. 정확한 실험별 표본 수·파일 크기: not found |

전 행의 출처: https://link.springer.com/article/10.1007/s10921-025-01259-w (특히 §3.1, §3.3, Eq.17, Data Availability, Rights and permissions).

이 자료에서 검증 가능한 것은 얇은 고전도판과 높은 흡수율의 흑화 코팅에서의 자연공랭 곡선 및 방향별 민감도이다. 실제 h는 저자가 IR로부터 상태·파라미터 추정한 결과이고, Fig.8–9의 이론 h 역시 필요한 물성의 실제값이 알려지지 않아 저자 스스로 정성 참조로만 해석한다. 동일 온도 곡선을 추정기 입력 및 검증 출력으로 동시에 사용하면 독립 검증이 아니다. 283–363 K 교정 범위를 넘는 180°C 도장로 출구 온도까지 결과를 외삽할 수 없다. 정확한 h 최소/최대 수치 원표: not found. 그림을 디지타이징한 수치를 독립 h 실측치로 오인하지 말 것. https://doi.org/10.1007/s10921-025-01259-w

추가 한계: 저자의 2차원 판 모델 사용과 논문의 Bi≥1 언급을 일반적인 집중열용량 허용한계로 가져오지 않는다. 작은 두께 방향 구배와 평면 전체의 균온은 다른 가정이다. 적용 대상에서의 허용 오차를 계산 비교로 결정한다. https://ahtt.mit.edu/ ; https://doi.org/10.1007/s10921-025-01259-w

판정: E2. 저자가 공개한 보정 범위와 ROI, 배치가 M130의 실험 계약에 유용하다. 그림 기반 비교의 디지타이징 오차는 별도 기록한다.

### A3. 연속 용융아연도금강 냉각탑 — 산업적 후보이나 데이터 감사를 먼저

Shuhan Pan (2022), “Study on Temperature Field of Hot Galvanized Steel Sheet in Cooling Tower”, Mendeley Data V1, DOI 10.17632/3954hz2stk.1, https://data.mendeley.com/datasets/3954hz2stk/1 . Shuhan Pan & Xing Futang (2022), 같은 제목, SSRN preprint, 14쪽, https://ssrn.com/abstract=4070426 ; https://doi.org/10.2139/ssrn.4070426 .

저장소는 data.docx(1.3 MB)를 원자료·표·그림으로 소개하며 CC BY 4.0을 명시한다. SSRN 초록은 실제 냉각탑 출구의 고온 문제를 대상으로 ANSYS CFX 해석과 실험 비교, 분사 속도와 강대 이송속도의 영향을 다룬다고 명시한다. 독립 학술지 심사·센서 교정·원표 위치·공기 속도/온도 시간 이력·아연층 질량 및 두께·물성의 구체값은 이 조사에서 확인하지 못했다(not found). 원시 DOCX 내용의 실측/CFD 분리가 미확인이다. https://data.mendeley.com/datasets/3954hz2stk/1 ; https://ssrn.com/abstract=4070426

획득 후 수행할 감사(제안): Word의 모든 표와 그림에 원 실험/CFD/상관식/미확인 라벨을 부여하고, 좌표 x와 이동속도 v가 알려진 정상 이송일 때만 t=x/v로 시간 변환한다. 변속이면 x(t)=∫v(t)dt를 사용한다. x [m], v [m/s], t [s]. 시험 설비와 코팅 공정에 따라 열원·상변태가 남는 경우 순수 현열 모델 검증에서 제외한다. 실제 산업 출구온도나 제트 속도 수치를 원시 문서 미확인 상태에서 기입하지 않는다.

판정: E2/E3 미확정. 산업 형상이 가장 가까운 후보 중 하나이나 최종 채택은 data.docx와 입력 이력을 읽은 후 결정한다.

## 3. (a, c, d) 독립 계측 및 모델 식별에 재사용할 자산

### A4. 공랭 충전층의 TC/IR 시계열 — 온도·유틸리티·계측 불확도 계약의 예

Anika Weber, Sebastian Schürg, Timo Roeder, Johannes Grobbel, Martina Neises-von Puttkamer & Christian Sattler (2025), *Data in Brief* 61, 111743, “Experimental dataset of fluid flow and heat transfer in a shallow packed bed at low Reynolds numbers”, https://doi.org/10.1016/j.dib.2025.111743 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC12197885/ ; Mendeley V2 https://data.mendeley.com/datasets/3pp86gdvh4/2 .

실제 공랭 냉각 구간을 포함하는 공개 데이터이며, 코팅판 자체가 아니라 구형 입자 충전층이다. 따라서 고체 표면의 보정·계측 이력·다점 온도 차이·열경계 조건·재현성 검증 패턴에 재사용하되 입자층의 h를 코팅 평판에 이식하지 않는다.

| 항목 | 데이터의 실체 |
|---|---|
| 규모 | 9회 실험, 주변 온도에서 최대 약 773 K까지 가열하고 가열기 OFF 후 거의 주변온도 공기로 냉각. 각 런 전체 최대 300 min, 약 60 samples/s, TC 40개 이상 |
| 원시 이력 | 폴더 1–9의 MeasurementData.CSV: 유량(Nm³/h), TC(°C), 차압(mbar), 송풍기/히터 제어 기록. EnvironmentData.CSV: 주변 환경. 파일 시간 기준은 LabVIEW 시작 시각 |
| IR | Average_PackedBed_SurfaceTemp.asc: 영상 ID/시간 매핑에 필요한 파일과 ROI 평균·최소·최대 온도 및 픽셀 좌표. 원시 IRBIS 및 처리 영상, Fig.28 예시 |
| 독립 보조 자료 | 0_GeneralInformation에 센서·입자·IR 관련 정보, 10_AllPlots에 센서별 전체 그래프와 Plot-all-data.py; 파일 설명은 논문 Table 1 |
| 반복 | 15 및 38 Nm³/h 저·고유량에서 각각 2회 반복 수행, 동일한 베드가 아니라 새로 채움. Table 3 조건. 가열 종료 기준이 본시험과 다를 수 있음 |
| 물성/질량 | 충전높이 0.1 m, 질량 7350±5 g; 입자 물성/방사율은 논문의 Particle Properties 절 및 별도 계측. 단일 코팅판 질량·열물성과 동일하지 않음 |
| 라이선스 | CC BY 4.0, V2를 동결하고 다운로드 파일별 해시 기록 권고. 총 압축 크기·정확 행 수: not found |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC12197885/ (Abstract, Data Description, Table 1/3, Experimental procedure) ; https://data.mendeley.com/datasets/3pp86gdvh4/2 .

계측 정확도는 저자의 Table 5 수치로 한정한다. 이는 장비 정확도 또는 교정 결과이며 모두 동일 포함인자의 표준불확도라고 해석하지 않는다.

| 장비/조건 | 저자 명시 정확도/불확도 | M130에 주는 의미 |
|---|---|---|
| N형 TC 교정, 323–523 K | ±4.57 K | 50°C 부근을 포함하는 낮은 온도 영역에서 센서 한계가 판정 허용오차를 좌우함 |
| N형 TC 교정, 573–823 K | ±2.28 K | 교정 온도 구간마다 달리 적용. 523–573 K 사이에 검증된 연속 보간 범위 not found |
| 방사율 계측용 교정 K형 TC, 423–750 K | ±0.5 K | 별도의 기준 계측기를 사용한 예 |
| 주변온도 센서, 233–398 K | ±0.1 K | 주변 공기 온도와 부품온도 불확도 분리 |
| 유량 센서, 0.3–148 m³/h | ±0.015 Rd ±0.003 FS | Rd는 판독값, FS는 전 범위. 실제 단위 표준상태와 국소속도 환산 필요 |
| IR 카메라 VarioCAM HD head 800 research, 7.5–14 µm | NETD <0.02 K at 303 K; 저자 명시 정확도 ±1 K 또는 ±1% 중 큰 쪽 | 카메라 잡음과 절대온도 정확도를 별도 저장. 퍼센트 적용 기준은 기기 사양 추가 확인 |

모든 수치 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC12197885/ (Table 5 및 Measurement system).

**문서화된 결함**: Fig.37의 ADAM 모듈 일시 전기적 고장으로 약 1500 K까지 이상치가 나타나며 원시자료에서 제거하지 않았다. 냉간 유속 측정은 실제 고온 충전층을 설치하지 않은 조건에서 수행됐다. 입자 사이 TC는 공기와 고체 온도의 혼합에 영향을 받고, 수직 위치의 편차는 최대 ±0.005 m 가능하다. 시험 중 가열기 교체, 비균일 유입 케이스의 불확도를 균일 유입 반복시험에서 차용한 점도 저자가 Limitations에 명시했다. 방사율 시험 중 시편 이동 냉각과 주변 단열재의 영향은 완전히 검증되지 않았다. https://pmc.ncbi.nlm.nih.gov/articles/PMC12197885/

이 데이터에 대한 필수 검사(제안): 원시값 불변, 이상치 flag와 사전 정의된 제외 규칙, 채널·시간 단위 검증, 장치 변경 ID, 풍속과 체적/질량유량 구분, 센서별 위치 기록, 고온/저온 교정구간 검사. 이상치 보정 데이터를 원본으로 덮어쓰지 않는다. IR ROI 최대온도와 개별 TC 최대값을 같은 관측량으로 비교하지 않는다.

판정: E3 및 계측 E4에 근접하는 보조 자산. 충전층 다상 열전달 및 공기 혼합 문제가 존재하므로 본 코팅 공정의 절대 h와 t* 검증으로는 부적합하다.

### A5/A6. 금속봉 온도 이력·물성 추정 코드의 재현 패키지

Lauren B. Tomanek & Daniel S. Stutts (2021/2022), *Data in Brief*, 107632, https://doi.org/10.1016/j.dib.2021.107632 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8813594/ . 관련 원 연구: Tomanek & Stutts (2021), *Applied Thermal Engineering* 184, 116362, https://doi.org/10.1016/j.applthermaleng.2020.116362 ; Tomanek, Stutts, Pan & Liou (2021), *Additive Manufacturing* 39, 101886, https://doi.org/10.1016/j.addma.2021.101886 .

데이터: Tomanek & Stutts (2021), Mendeley Data V1, https://data.mendeley.com/datasets/sbcf36976g/1 . 코드: Zenodo V1.0.0, https://zenodo.org/records/5683312 ; 태그 https://github.com/lbtcn6/oneDkhEstimator/tree/V1.0.0 .

| 항목 | 확인 내용 |
|---|---|
| 입력 | 금속 원형봉을 풍동에 두고 열유속 경계를 가함. 알려진 값으로 센서 간격, 밀도, 비열, 봉 길이·직경, 풍속을 사용. SAE-304, Al6061-T6, 110 Cu-H04, 적층제조 304L 사례 |
| 실험 조건 | 일정 5 m/s에서 경계온도 변화군, 일정 75°C 경계온도에서 풍속 변화군, 적층제조 시편군. 저자가 다룬 열전도율 범위 15–400 W/(m·K) |
| 원표 | 각 CSV에 시간, 열전대 초과온도 θ, 10-bit PWM 전력설정. 파일명 예제 50ss1(50°C, SAE-304, 첫 시험), ss1(75°C 경계, 1 m/s). Excel 결과에는 h,k,Pss와 추정오차, Data article Table 1 변수 정의 |
| 코드 | oneDkhEstimator ZIP 7.2 kB, 2021-11-12 태그 V1.0.0. Zenodo가 제공하는 MD5 89b843c89559f06072ebe6d6b0e60d75 |
| 라이선스 | 데이터 CC BY 4.0; 코드 Zenodo는 Other (Open)이라고만 표시, 상세 허가 not found. MIT로 가정하지 않고 코드는 참고용, 재배포/통합 전에 별도 확인 |
| 크기 | 세 데이터군, 총 실험 수·행 수·CSV 전체 바이트 not found. 개별 열전대의 절대 교정 불확도 및 실제 전력 변환식 not found |

출처: https://doi.org/10.1016/j.dib.2021.107632 ; https://www.sciencedirect.com/science/article/pii/S2352340921009070 ; https://data.mendeley.com/datasets/sbcf36976g/1 ; https://zenodo.org/records/5683312 .

이 패키지가 주는 특별한 장점은 단일 평균 온도에 단일 계수를 적합하는 대신 공간 분해된 열전대 관측으로 k와 h의 분리를 시험한다는 점이다. 저자의 1D 봉 모델을 다음과 같이 나타낼 수 있다(측면 대류, 일정한 단면 및 물성):

$$
\rho c_p A_s\frac{\partial \theta}{\partial t}
=kA_s\frac{\partial^2\theta}{\partial x^2}-hP_s\theta,\quad
\theta=T-T_a,
$$

$$
\alpha=\frac{k}{\rho c_p},\quad b=\frac{hP_s}{\rho c_p A_s}.
$$

여기서 rho [kg/m³], c_p [J/(kg·K)], k [W/(m·K)], A_s 단면적 [m²], P_s 젖은 둘레 [m], h [W/(m²·K)], x [m], t [s], theta [K], alpha [m²/s], b [1/s]. 끝단 열유속은 별도 경계조건. 원 연구의 식(7)–(9) 및 저자 설명: https://doi.org/10.1016/j.dib.2021.107632 . 기판과 도막의 두께 방향 전도 문제와 이 봉의 축방향 전도+측면 대류를 동일 기하로 해석하면 안 된다.

저자 코드는 초기값을 단순 모델로 구하고 최소제곱을 반복해 매개변수를 추정한다. 보고된 95% 신뢰구간은 선형화 Jacobian 공분산에 근거한 파라미터 추정의 불확도이며 독립 실측 센서의 교정 성적서가 아니다. 최적화 초기값, 파라미터 스케일, 모델 구조에 의존한다. 또한 Data article Eq.(1)에서 Churchill–Bernstein식 마지막 괄호의 지수가 음수로 표시되는 반면 표준 원 논문의 식은 양의 4/5 승으로 알려져 있다. 이를 코드의 실제 버그로 단정하지 않고 원식 및 실행 결과 대조 항목으로 등록한다. 원 논문 S. W. Churchill & M. Bernstein (1977), *Journal of Heat Transfer* 99(2), 300–306, https://doi.org/10.1115/1.3450685 ; 데이터 논문 Eq.(1) https://doi.org/10.1016/j.dib.2021.107632 .

판정: 원시 데이터 E3, 재현 코드 후보. 가열 실험/봉 모델이므로 h·k 추정 모듈 시험에만 사용한다. 독립 코팅 부품 냉각 h 범위는 이 자료에서 not found.

### A7. 펄스 열화상 복합재 시계열 — 공간 구배 및 결함 처리

Jorge Erazo-Aux, Humberto Loaiza-Correa, Andres David Restrepo-Giron, Clemente Ibarra-Castanedo & Xavier Maldague (2020), *Data in Brief*, “Thermal imaging dataset from composite material academic samples inspected by pulsed thermography”, https://pmc.ncbi.nlm.nih.gov/articles/PMC7508994/ ; Mendeley V2, https://data.mendeley.com/datasets/v4knrwgj9y/2 .

공개 데이터는 CFRP/GFRP 시편 양면의 플래시 가열 전·가열 중·냉각 열화상이다. 약 16–17 s, 120 및 145 fps, 실험 명목 주변 21°C, 방사율 0.9, 풍속 0 m/s, 카메라 거리 100 cm. ZIP마다 시퀀스·시편·주파수·관측면·프레임 번호의 이름 규칙이 있고, V2에서 헤더가 추가됐다. 데이터 CC BY 4.0. 정확한 총 바이트·프레임 수 및 절대온도 확장불확도 not found. https://pmc.ncbi.nlm.nih.gov/articles/PMC7508994/ ; https://data.mendeley.com/datasets/v4knrwgj9y/2 .

저자들은 낮은 대비·비균일 가열·잡음을 명시한다. 구배가 있는 프레임에서 ROI 평균과 최대값의 차이를 보존하고, 고정된 공간 관측자와 시간축 복원, 프레임 누락 및 센서 응답 어댑터를 테스트하는 데 유용하다. 결함 탐지가 목적이며 장시간 균일 공랭, 기판·도막 열용량 및 산업 취급 시각의 절대 검증에는 부적합. https://pmc.ncbi.nlm.nih.gov/articles/PMC7508994/

보조 계측 도구용 공개 원자료: Glenn Tattersall & Núria Playà-Montmany (2021), Dryad, “Spot size, distance, and emissivity errors in field applications of infrared thermography”, https://doi.org/10.5061/dryad.bk3j9kdb0 . 312.08 KB, BlackBodyTest.csv, BlackbodyTimelapse.csv, BlackbodyLineProfile.csv, EmissivityAngleData.csv 등을 제공한다. 저자는 거리·측정점 크기·방향에 따라 교정 온도원조차 추정오차가 달라짐을 조사했다. 해당 데이터 개별 라이선스 표시는 이번 열린 페이지에서 not found(배포 전 확인). 생물 표면의 방사율 값을 금속 코팅에 적용하지 않고 IR 관측자 결함 시험에만 사용한다. https://datadryad.org/dataset/doi:10.5061/dryad.bk3j9kdb0

## 4. (a) 최소 입력·관측 명세 — 공개 자료로 채울 수 없는 항목을 드러내기

아래는 공통 물리 엔진용 권고 스키마로, 기존 일반 보고서의 상세 계측 설명을 다시 열거하지 않고 실제 데이터 수입 및 보정에 필요한 필드에 집중한다. 자료에 없는 값은 unknown으로 둔다. 기판/도막의 질량·비열·두께·열전도율을 냉각곡선 적합계수로 대체하지 않는 것이 기본 원칙이다.

| 필드(단위) | 독립 계측/입력 계약 | 공개 자산의 현실 및 근거 |
|---|---|---|
| m_s,m_c [kg], rho_s,rho_c [kg/m³] | 도장 전후 건조 시편 계량, 지그·수분·산화 분리; 차분 또는 실제 체적·밀도. 저울 교정 및 반복 불확도 | A1 개별 질량 not found, A4 베드 질량은 있음. https://www.nist.gov/programs-projects/calibration-mass-standards ; https://doi.org/10.1016/j.dib.2025.111743 |
| c_p(T) [J/(kg·K)] 및 k(T) [W/(m·K)] | 기판 등급, 실제 경화 쿠폰, DSC 비열 및 독립 확산율/밀도; k=alpha rho c_p | A5 알려진 입력과 적합 파라미터 구별. A2 Table 1 참조 물성. https://store.astm.org/e1269-24.html ; https://store.astm.org/standards/e1461 ; https://doi.org/10.1016/j.dib.2021.107632 |
| delta_c,delta_s [m] 및 A_j [m²] | ISO 2808 적용 범위 내 건조 도막 다점 측정, 실제 기판 치수, 노출/치구 면 구분 | A1 원문 기판 두께 단위 의심, A2 기판 1 mm. https://www.iso.org/standard/71583.html ; https://doi.org/10.1016/j.dib.2020.105445 ; https://doi.org/10.1007/s10921-025-01259-w |
| T_a(t),T_rad(t) [K] | 주변 공기 센서 및 벽/복사 주변체 구별. UTC/상대시각 및 동기화 | A1 주변온도 참조 곡선, A4 EnvironmentData.CSV. https://pmc.ncbi.nlm.nih.gov/articles/PMC7132077/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12197885/ |
| u(t) [m/s], 방향, Q_air [m³/s] | 실제 위치별 유속 측정 및 팬 설정/유량 별도, 표준상태 유량과 실제 유량 분리 | A1 무풍·정면·측면 1 m/s, A4는 냉간 유속 측정 제약. https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-air-speed ; https://doi.org/10.1016/j.dib.2020.105445 ; https://doi.org/10.1016/j.dib.2025.111743 |
| T_r(t) [K] | 위치/깊이/측정면, 교정·응답·반사·방사율 설정·불확도, 원자료 보존 | A2 IR ROI 평균, A4 TC/IR 다채널. https://doi.org/10.1007/s10921-025-01259-w ; https://doi.org/10.1016/j.dib.2025.111743 |
| fan_power(t) [W], conveyor_speed(t) [m/s] | 실제 전력, 장치 duty 및 유량 맵, 부품 배치·체류·이송 이력 | A4 제어 신호를 실제 W로 변환할 별도 계측 필요; A3 이송 모델 후보. https://doi.org/10.1016/j.dib.2025.111743 ; https://ssrn.com/abstract=4070426 |

공정 시작은 가열원이 제거되어 냉각기 경계가 적용되는 순간이며, 이전 공정의 실제 온도장을 입력으로 넘긴다. 종료 조건은 지정된 접촉면들의 최대 관측 온도가 공정 계약 온도 이하라는 사건으로 정의한다. 로봇·작업자 안전·도막 압흔·포장 기준은 동일 온도라고 가정하지 않는다. 표면이 다시 가열되거나 내부 열원이 있는 부품에는 단조 냉각 사건만으로 반출을 승인하지 않는다. 열전도 근거 https://ahtt.mit.edu/ ; 접촉 위험 표준 범위 https://www.iso.org/standard/43558.html .

## 5. (b, c) 재사용 코드를 이용하는 물리 모델과 유효범위

### 5.1 최소 모델 및 검증 관측량

일정 질량, 균온, 현열, 일정 물성에 대한 합산 열용량과 열수지:

$$
C=m_s c_{p,s}+m_c c_{p,c},\qquad
C\dot T=-\sum_j h_jA_j(T-T_{a,j})-\sum_j\epsilon_j\sigma A_{r,j}(T^4-T_{rad,j}^4).
$$

C [J/K], 질량 m [kg], 비열 c_p [J/(kg·K)], 시간 t [s], T·T_a·T_rad [K], h [W/(m²·K)], A,A_r [m²], epsilon 무차원, sigma=5.670374419…×10⁻⁸ W/(m²·K⁴). 대류와 복사는 별도 열유량 [W]. 단일 큰 등온 복사 주변체 가정이며 복사 면적/형상계수와 치구 접촉이 필요한 경우 별도 항으로 둔다. 방정식 근거: Lienhard & Lienhard, *A Heat Transfer Textbook*, https://ahtt.mit.edu/ ; https://physics.nist.gov/cgi-bin/cuu/Value?sigma ; Zallinger 등(2025) 열수지 경계 https://doi.org/10.1007/s10921-025-01259-w .

복사·발열·접촉이 없고 h,A,C,T_a가 일정한 수치 단위시험의 해는

$$
T(t)=T_a+(T_0-T_a)e^{-hAt/C},
\quad
t_*=\frac{C}{hA}\ln\frac{T_0-T_a}{T_{\lim}-T_a}.
$$

T0>Tlim>Ta, hA>0인 경우. T0≤Tlim이면 초기 열조건 충족, Tlim≤Ta이고 초기 고온이면 순수 대류에서는 유한 도달시간 없음. 로그 분모는 허용 온도와 외기의 차이 [K], 비율 무차원. 구현 시 h와 공기 온도가 틱마다 일정하다면 각 구간의 위 지수해를 이어 붙일 수 있다. 복사가 존재하는 실제 모델은 수치 적분 및 시간 수렴을 검사한다. 출처 https://ahtt.mit.edu/ ; https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/presentation/index.html (검증 절차).

취급시각은 표면 r 집합 R을 명시해서

$$
T_H(t)=\max_{r\in R}T_r(t),\quad
t_*=\inf\{t\ge0:T_H(t)\le T_{\lim}\}.
$$

온도관측자 T_H가 평균, 최대, 특정 TC 위치 중 어느 것인지 고정한다. 공간 구배 및 ROI 관측의 근거: A2 Fig.7, A4 다점 센서와 IR 최대·최소, https://doi.org/10.1007/s10921-025-01259-w ; https://doi.org/10.1016/j.dib.2025.111743 . 사건 정의는 본 보고서의 제안.

균질체의 Biot 선별 및 열확산:

$$
Bi=\frac{hL_c}{k_s},\quad L_c=V/A,\quad Fo=\frac{\alpha t}{L^2},\quad
\alpha=\frac{k}{\rho c_p},\quad \tau_d=L^2/\alpha .
$$

Bi,Fo 무차원, Lc 체적/실제 열교환면적 길이 [m], L은 해당 전도 경로 길이 [m], alpha [m²/s], tau_d [s]. 양면 대칭 평판의 Lc는 반두께이나 비대칭 조건에서는 전도 경로를 별도 정의한다. Bi<0.1은 균질체의 전형적 선별 기준이지 최대 온도/다층 전체 오차 보증이 아니다. Bougeard (2007), *International Journal of Heat and Fluid Flow* 28, 988–1002, https://doi.org/10.1016/j.ijheatfluidflow.2007.01.008 ; https://ahtt.mit.edu/ . A2 Eq.(17)은 도막 확산시간 비교 사례이다. 도막 면적당 열저항 R''_c=delta_c/k_c [m²·K/W], 계면 R''_i를 고려하며, h_eff(R''_c+R''_i)가 무시할 수 없거나 기판/도막 열용량의 영향이 커지면 승격한다. h_eff는 해당 국소 조건에서 선형화한 대류+복사 계수이며 벽과 공기의 온도가 서로 다르면 열유량을 각각 계산한다.

두께 방향 기준모델은 층 i에 대해

$$
\rho_i c_{p,i}\frac{\partial T_i}{\partial t}
=\frac{\partial}{\partial x}\left(k_i\frac{\partial T_i}{\partial x}\right),\quad
-k\nabla T\cdot n=h(T-T_a)+\epsilon\sigma(T^4-T_{rad}^4).
$$

경계 n은 외향 단위법선, 모든 항의 면적당 열유속 [W/m²], x [m]. 계면에 저장이 없으면 열유속 연속이며 유한 접촉저항의 온도 점프는 ΔT=q''R''_i. 셀 중심 유한체적의 직렬 전도 컨덕턴스

$$
G_{ij}=\frac{A_{ij}}{\Delta x_i/(2k_i)+R''_i+\Delta x_j/(2k_j)}
$$

는 W/K, 셀 열용량 C_i=rho_i c_p,i V_i [J/K]. 내부 교환항 G_ij(T_i−T_j)는 합산 에너지에서 쌍별 상쇄해야 한다. 근거 https://ahtt.mit.edu/ ; https://pages.nist.gov/fipy/en/stable/USAGE.html ; https://mooseframework.inl.gov/docs/site/source/kernels/HeatConduction.html . 외부 수치해와의 비교에 사용할 권고 모델이고 실제 계산은 미수행.

### 5.2 계수 범위와 그 증거 등급

이전 M130에서 검토한 두 실험의 수치를 적용 범위 표시용으로만 재기록한다(이번 조사의 신규 발견이 아니다). 신규 자료 중 공개 수치 범위와 조건을 분리한다.

| 계수·변수 | 발표 범위 및 조건 | 증거 유형/실패 경계 |
|---|---|---|
| h, 자연공랭 | 6.2–8.25 W/(m²·K), 기존 흑색 도장 알루미늄판 연구의 역추정 | 적합 결과; 도장·형상·복사 조건 바뀌면 이식 금지. https://peer.asee.org/45192.pdf |
| h, 송풍 | 17–48 W/(m²·K), 기존 무도장 알루미늄 강제공랭 실험 | 실험별 추정; 팬 유동/시편 동일성 미확보. https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf |
| h(T), A2 흑화 알루미늄 | Figs.8–9 시간 가변 추정, 정확한 수치표 not found; 시편 주변 대비 초기 약 20 K | IR 기반 역추정·Nu 추세 비교; 독립 직접 계측 범위 아님. https://doi.org/10.1007/s10921-025-01259-w |
| k, A5 | 실험이 다룬 재료 열전도율 15–400 W/(m·K), 5 m/s와 다른 경계온도/풍속 시험 | 저자의 검토 재료 범위이며 도막 k 범위가 아님. h의 원시 최소/최대 not found. https://doi.org/10.1016/j.dib.2021.107632 |
| 도막 흡수율, A2 | GRAPHIT 33 (91.5±0.3)%, 저자의 인용값; tau_d 1.2×10⁻⁴ s | 해당 흑화 코팅의 특성, 모든 코팅의 열방사율로 사용할 수 없음. https://doi.org/10.1007/s10921-025-01259-w |
| 유동, A1 | 무송풍/정면/측면 1 m/s, 열원 거리 20/40/60 cm | 실험 설정값. h의 독립 범위 및 공정 전체 유효범위 not found. https://doi.org/10.1016/j.dib.2020.105445 |
| h의 공간 분포, A12 | 9,072 CFD 기록을 400면에 사상; 실제 수치 HTC 최솟값/최댓값 not found | 수치해 기반, 산업 계수 직접 실측 아님. https://zenodo.org/records/21536576 |
| 도막 c_p,k, 계면 R'', h(u,T)의 공장 공통 독립 실측 범위 | not found | 쿠폰·설비별 독립 측정 필요 |

관측 한 곡선에서 C와 h를 모두 자유로 두면 순수 대류 해의 시상수 C/(hA)만 결정된다. 같은 배율을 C와 h에 곱해도 곡선이 불변이라는 식별성 결론은 위 해석식에서 바로 유도된다. 초기부터 복사가 중요한 경우 h와 epsilon을 동시에 맞추면 모델 구간에 따라 유사한 온도 곡선을 얻을 수 있으므로 독립 물성과 다조건 관측을 추가한다. 역문제 근거 https://doi.org/10.1016/j.dib.2021.107632 ; https://doi.org/10.1007/s10921-025-01259-w .

### 5.3 코드 A10: ht — 상관식 구현을 독립 비교할 경량 후보

Caleb Bell and Contributors (2016–2025), “ht: Heat transfer component of Chemical Engineering Design Library (ChEDL)”. https://pypi.org/project/ht/ ; https://github.com/CalebBell/ht . PyPI에서 pip install ht, Git에서 버전 고정. MIT 라이선스(면책 포함). 읽은 외부대류/자연대류 문서는 1.2.0; 정확한 릴리스 바이트/전체 상관식 수는 not found.

공식 문서 https://ht.readthedocs.io/en/latest/ht.conv_external.html ; https://ht.readthedocs.io/en/latest/ht.conv_free_immersed.html ; 소스 보기 https://ht.readthedocs.io/en/latest/_modules/ht/conv_free_immersed.html .

$$
Nu_L=hL/k_a,\quad Re_L=uL/\nu_a,\quad Pr=\nu_a/\alpha_a,\quad
Ra_L=\frac{g\beta |T-T_a| L^3}{\nu_a\alpha_a}.
$$

Nu,Re,Pr,Ra 무차원, u [m/s], L [m](형상/상관식별), k_a [W/(m·K)], nu_a,alpha_a [m²/s], g [m/s²], beta [1/K]. h=Nu k_a/L [W/(m²·K)]. 정의/상관식 원문: https://ahtt.mit.edu/ ; Churchill & Chu (1975), *International Journal of Heat and Mass Transfer* 18(11), 1323–1329, https://doi.org/10.1016/0017-9310(75)90243-4 .

문서의 재현 가능한 숫자 예제:

| 함수 | 문서 입력 | 기대 무차원 Nu |
|---|---|---|
| Nu_vertical_plate_Churchill | Pr=0.69, Gr=2.63×10⁹ | 147.16185223770603 |
| Nu_external_cylinder | Re=6071, Pr=0.7, 기본 방법 | 40.38327083519522 |

출처 각각 https://ht.readthedocs.io/en/latest/ht.conv_free_immersed.html ; https://ht.readthedocs.io/en/latest/ht.conv_external.html . 실제 실행·테스트 통과는 not found. Nu는 h가 아니므로 단위 환산 테스트가 별도로 필요하다.

알려진 제약: 외부 평판 함수는 현재 L 및 x 인자를 상관식에서 실제로 사용하지 않는다고 명시하며 전이 Re 기본값 500000을 사용한다. 수직판 선택 함수 역시 기하 H/W를 충분히 검증하는 범용 선택기로 볼 수 없다. 자연대류 수직판 Churchill–Chu는 등온 평판 가정이며 층류–난류를 매끄럽게 연결한다. 함수가 숫자를 반환한다는 사실만으로 실제 팬 제트, 혼합대류, 밀집 적재, 비등온면, 급격한 경계 변화의 유효성을 보장하지 않는다. 해당 버전의 구체적인 미해결 버그 목록은 not found. 공식 이슈 https://github.com/CalebBell/ht/issues ; 문서 https://ht.readthedocs.io/en/latest/ht.conv_external.html ; https://ht.readthedocs.io/en/latest/ht.conv_free_immersed.html .

추천: 공통 엔진의 Nu 결과를 외부 코드와 회귀 비교하고, 상관식 이름·버전·특성길이 정의·물성 평가 온도·범위 체크 결과를 출력한다. 형상에 따라 직접 Method를 동결하고, 단순히 기본 추천 상관식이 반환한 값을 산업 h 실측으로 승격하지 않는다.

### 5.4 빠른 경계 변경과 비균일 유동의 실패 사례 — 모델 선택 시험용

Gaël Maranzana, Sophie Didierjean, Benjamin Rémy & Denis Maillet (2002), *International Journal of Heat and Mass Transfer* 45(16), 3413–3427, https://doi.org/10.1016/S0017-9310(02)00049-2 ; https://www.sciencedirect.com/science/article/pii/S0017931002000492 . 얇은 수직 흑연 호일(0.1 mm 두께, 높이 100 mm, 폭 400 mm)의 계단 Joule 가열 IR 실험에서 저자는 초기 자유대류의 역추정 계수 감소가 t⁻¹ 경향으로 나타나고 단순 초기 전도 예상 t⁻¹/²과 맞지 않는다고 보고했다. 급변 시 정상 대류 상관식으로 순간 열유속을 계산하는 가정의 한계 사례다. 논문 7절 실험 결과, Table 1; 공개 원시 배열·재배포 라이선스·센서 전체 불확도: not found. 가열 실험이며 코팅 후 공랭 계수의 정량 범위로 이식하지 않는다.

D. Bougeard (2007), *International Journal of Heat and Fluid Flow* 28(5), 988–1002, https://doi.org/10.1016/j.ijheatfluidflow.2007.01.008 ; https://www.sciencedirect.com/science/article/abs/pii/S0142727X07000094 . 기준 케이스는 채널 높이 7 mm, 정면 유속 1.5 m/s, 초기 핀 42°C, 입구 22°C, 6.5 s 동안 IR 영상 100개. 면내 전도 및 복사를 고려해 국소 h를 구한 연구로, 두께 방향 균온이라도 핀의 평면 온도 구배는 남는다는 시험 사례다. 불확도 항목은 원문 Table 1; 정확한 수치 및 원 프레임 공개·재사용 허가 not found. 단순 LCM이 공간적으로 균일하다고 간주하는 모델에 대한 범위 밖 점검용이다.

## 6. 수치 벤치마크·독립 솔버

### A8. NAFEMS T3 / MOOSE

National Agency for Finite Element Methods and Standards (1990), *The Standard NAFEMS Benchmarks*, Rev.3. INL MOOSE의 공개 재현 문서 https://mooseframework.inl.gov/releases/moose/2022-06-13/modules/heat_conduction/nafems_t3_verif.html ; 공개 입력 예 https://mooseframework.inl.gov/docs/site/source/kernels/HeatConduction.html ; 코드 https://github.com/idaholab/moose ; 라이선스 설명 https://mooseframework.inl.gov/user_short_workshop/index.html . MOOSE LGPL 2.1, 원 NAFEMS 보고서의 재배포 조건은 별도(not found).

| 조건 | 공개 benchmark 값 |
|---|---|
| 영역 | 길이 0.1 m, 단면 0.01×0.01 m |
| 초기 | 전체 0°C |
| 경계 | 왼쪽 0°C, 오른쪽 100 sin(pi t/40) °C, 측면 단열, 발생열 0 |
| 재료 | k=35 W/(m·K), c_p=440.5 J/(kg·K), rho=7200 kg/m³ |
| 관측 | x=0.08 m, t=32 s의 T |
| 참조 | 36.6°C |
| 비교 결과 | 저차 요소 EDGE2/QUAD4/HEX8 5요소: 40.3°C(10.1%), 10요소: 36.9°C(0.8%). 고차 요소 5/10요소 35.9/36.1°C |
| 입력 | modules/heat_transfer/test/tests/NAFEMS/transient/T3/nafems_t3_quad_template.i (문서 표시 경로), 예제 dt=1 s, end_time=32 s |

표 출처: https://mooseframework.inl.gov/releases/moose/2022-06-13/modules/heat_conduction/nafems_t3_verif.html ; https://mooseframework.inl.gov/docs/site/source/kernels/HeatConduction.html .

검증 가능: 시간변화 경계, 두께 전도 방정식·단위·공간/시간 오차 및 독립 해 비교. 알려진 거친 격자의 큰 오차 자체가 회귀 시험에 유용하다. 보고된 10.1%는 그 온도 기준의 차이를 참조 온도 36.6°C로 나눈 문헌 수치이며 일반 절대온도 상대오차로 재사용하지 않는다. M130은 K 차이를 사용한다. 검증 불가: 도막 열저항, 대류 h, 복사, 취급시간. 이것은 실측이 아닌 E0/E1 수치 기준이다. 필요 시 MOOSE의 별도 해석해 및 manufactured solution 절차 https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/presentation/index.html 을 활용한다. MOOSE 전체 설치본 크기 및 관련 미해결 소프트웨어 결함 not found.

### A9. NIST FiPy — 층별 열전도 독립 유한체적 기준

Jonathan E. Guyer, Daniel Wheeler & James A. Warren (2009), *Computing in Science & Engineering* 11(3), 6–15, “FiPy: Partial Differential Equations with Python”, https://doi.org/10.1109/MCSE.2009.52 ; 공식 문서 https://pages.nist.gov/fipy/en/stable/ ; https://github.com/usnistgov/fipy . 설치는 공식 문서의 Installation 및 버전 고정. NIST 저작물의 미국 내 공공영역 지위와 고지·면책 보존을 요구하는 명시 허용조건 https://pages.nist.gov/fipy/en/stable/LICENSE.html (의존성 라이선스 별도).

Robin 경계 구현 공식 설명 https://pages.nist.gov/fipy/en/stable/USAGE.html 은 -k grad(T)·n=h(T−T_inf)를 Robin 조건으로 매핑하는 방법을 직접 제시한다. 별도의 100셀 예제 https://pages.nist.gov/fipy/en/stable/generated/examples.convection.robin.html 은 정상 advection-diffusion 문제의 해석해 검증이며 **그 자체가 코팅 냉각 문제가 아니다**. 이 예제를 그대로 돌려 M130의 냉각 정확도를 주장할 수 없다. 셀 중심/경계면 온도 구분, 경계 flux 부호 및 소스 항의 중복 적용을 독립 점검한다. 열전도 자체에는 TransientTerm/DiffusionTerm과 자체 열용량/열유속을 일관된 단위로 연결한 별도 예제를 작성한다. 복사 비선형은 별도 구현 및 수렴 확인이 필요하다.

규모: 공식 Robin 예제 100셀, 배포 크기 not found. 관련 구체 미해결 버그 not found. 경계조건 예제와 실제 대상 모델을 혼동하지 않는 것을 채택 조건으로 한다. 수치검증 E0/E1이며 물성·공랭 실측 검증은 제공하지 않는다.

### A12. 공간별 HTC 대 평균 HTC — 새 공개 수치 재현 자료(보류)

Cao (2026-07-24), “Data and Code for Local Thermal-Field Fidelity of a Uniform Heat-Transfer-Coefficient Approximation in Steel-Strip Cooling”, Zenodo V1.0.0, https://zenodo.org/records/21536576 . 저장소 설명상 CFD에서 파생된 HTC 기록 9,072개, 대상면 400개, 좌표 변환/보간, 평균·공간별 HTC, ANSYS MAPDL 열해석 입력과 NodeID 온도 결과 및 그림 생성 스크립트가 있다. 상세 파일 목록 및 크기, 실측 존재 여부, 정식 코드 라이선스, 학술지 출판 정보는 not found. 원 페이지 재열기 cache miss로 파일과 라이선스는 미확인; 검색에 반환된 저장소 설명에만 근거한다.

획득 후 확인할 관측량:

$$
\bar h_A=\frac{\sum_j A_jh_j}{\sum_j A_j},\qquad
e_{\rm spatial}(t)=\max_j|\hat T^{uniform}_j(t)-T^{resolved}_j(t)|.
$$

h [W/(m²·K)], A [m²], e_spatial [K]; 같은 면/시각에 비교. 평균 h가 같은 상황에서도 표면 최대 온도 및 냉각시간이 달라지는지를 확인하는 수치 모델 비교안이다. 실제 온도 관측의 독립 참조가 없는 경우 E1 이상으로 올리지 않는다. MAPDL 의존성을 공개 소프트웨어로 오인하지 않는다.

## 7. 경진대회와 블라인드 검증 운영

### A11. NIST Additive Manufacturing Benchmark (AM Bench)

NIST AM Bench 2018, CHAL-AMB2018-02-CR, https://www.nist.gov/ambench/chal-amb2018-02-cr ; 전체 테스트 목록 https://www.nist.gov/ambench/benchmark-test-data ; 직접 데이터 링크 https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance ; Jarred C. Heigel (2023), NIST AMS 100-53, https://doi.org/10.6028/NIST.AMS.100-53 ; 데이터 설명 기관 페이지 https://www.nist.gov/publications/thermography-single-line-scans-performed-commercial-powder-bed-fusion-machine-additive ; NIST 자료 정책 https://www.nist.gov/open/license .

도전 과제는 특정 고상선 온도에서 일정 온도차만큼 냉각되는 시간으로부터 냉각률을 정의해 결과를 비교한다. 예를 들어 CBM Table 1의 1290°C→1000°C 냉각률은 세 입력 조건별로 표본 수 129, 59, 52와 평균 및 표준편차가 제시된다. 1290→1190°C 비교 표와 AMMT 별도 표도 있다. 열화상 원자료는 NIST PDR의 DOI 연결을 통해 확보한다. 정확한 해당 데이터 용량과 개별 파일 라이선스 예외 not found; NIST 공식 사용조건을 확인한 뒤 내려받는다. 위 온도와 스캔은 용융/응고 근방의 물리이고 M130의 도장 후 공랭 영역이 아니다. 장비간 결과 차이에 대한 논의도 과제 페이지에 명시되어 있어 교차 장비 재현성의 참고 사례가 된다. https://www.nist.gov/ambench/chal-amb2018-02-cr

$$
CR=\frac{T_{\rm upper}-T_{\rm lower}}{t(T_{\rm lower})-t(T_{\rm upper})}\quad[\mathrm{K/s}]
$$

분모는 두 온도 수준 간 경과시간 [s], 냉각률은 양의 크기로 보고한다. 본 프로젝트는 같은 방식으로 관측 온도·두 시간점·표본 수·평균과 분산을 먼저 정의하되 목적 관측량은 t_* [s]로 둔다. 경진대회 방식의 재사용이지 AM Bench 계수를 산업 공랭에 적용하는 것이 아니다. 공식 데이터 관리 페이지는 일부 데이터가 TB 이상이고 SciServer 접근을 제공한다고 설명한다. 이 규모는 전체 AM Bench 일부 자료에 관한 것이고 본 특정 2018 냉각 자료의 크기가 아니다. https://www.nist.gov/ambench/am-bench-data-management-systems

코팅 완료 작업물의 허용 취급 온도 도달시간에 특화된 공개 경쟁/리더보드/입력-숨김 출력 검증 세트: **not found**.

## 8. (e) Held-out 검증 계약 — 실제 공개 자료를 사용할 수 있게 하는 설계

목표는 공개 자료에서 재현 가능성, 독립 검증의 한계, 신규 공장 실측의 필요를 분리하는 것이다. 입력·출력 데이터와 알고리즘을 동시에 읽을 수 있는 연구 데이터로 진정한 사전 블라인드를 주장할 수 없다. 독립 평가자가 온도 출력 파일을 분리하고 모델 개발자는 훈련/검증용 입력만 보도록 한다. 이번 조사에서 실제 파일 분리·실행·합격 판정은 하지 않았다. 아래 조건과 허용 수치는 본 연구 설계 제안으로 사용자 확인 전 확정값이 아니다. 검증 틀 출처 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 ; https://www.nist.gov/ambench/benchmark-test-data .

### 8.1 H0: 미리 정해진 합성·수치 기준(측정 검증 아님)

예제 입력(본 보고서가 만든 합성값): m_s=0.100 kg, c_p,s=500 J/(kg·K), 도막 m_c=0.005 kg, c_p,c=1000 J/(kg·K), A=0.05 m², h=20 W/(m²·K), T0=80°C, Ta=20°C, Tlim=35°C, epsilon=0, 지그 전도/발열 0, 일정 경계. C=55 J/K, hA=1 W/K, tau=55 s, 참조 t*=55 ln(4)=76.246… s. 상기 값은 독립 실측 h/재료 범위가 아니라 수학적 시험 입력이다. 지수해 출처 https://ahtt.mit.edu/ .

공장 스케줄러 반출이 30 s 틱 경계에서만 가능하다고 가정한 **시험 예시**에서는 반출시각이 90 s이고 물리 임계 도달은 약 76.25 s다. 실제 제조 시뮬레이터의 틱은 사용자 제공값으로 교체한다. 실제 반출 틱과 물리 오차를 혼합하지 않는 검증 설계다. 정밀도 예시: 닫힌 형태 해를 사용하는 순수 대류 모델에서 |e_t|≤0.01 s, T(t) 최대오차≤0.001 K(모두 제안값); 그 외 수치 적분은 별도 수렴 계약. H0에 NAFEMS T3를 더한다. T3의 사전 표적 36.6°C, x=0.08 m, t=32 s, 예시 허용 절대오차 0.5 K, 거친 격자의 40.3°C를 통과 처리하지 않는다. 출처 https://mooseframework.inl.gov/releases/moose/2022-06-13/modules/heat_conduction/nafems_t3_verif.html . M130 구현에서 통과 여부 not found.

### 8.2 H1: 공개 코팅 강판 A1의 실험 단위 holdout

| 계약 항목 | 사전 고정 내용 |
|---|---|
| 입력 확보 | Mendeley V2 전체를 독립 평가자가 다운로드, raw temperature XLSX의 시편·반복·거리·풍속·방향·측정 위치·시간·열원 ON/OFF 구간을 확인한다. 실제 기판 두께 및 질량의 오기 여부를 먼저 해결한다. |
| 보정 세트 | 명목 20 cm 무송풍의 지정 첫 실험 및 40 cm 정면 1 m/s 조건 중 지정 첫 반복, 기타 독립 쿠폰 물성. 실제 파일 ID는 원시 자료 확인 후 동결 |
| 비공개 평가 세트 | 40 cm 정면 1 m/s의 나머지 한 반복을 통째로 제외. 방향 일반화 시험은 별도 40 cm 측면 1 m/s 전체를 제외. 해당 파일 존재/완전성은 아직 미검증; 조건 불충족 시 평가 불가 |
| 입력 이력 | 실제 열원 OFF가 확인되는 시각 t=0, 시편 외·내면 초기 T, 공기/벽 온도 및 국소 유속·방향 이력. 열원 OFF 후 추가 흡수열이 없음을 확인; 없으면 전체 가열/냉각을 별도 경계 모델로 |
| 예측 관측량 | 외면 T_out(t), 내면 T_in(t) [K]를 센서 위치대로. 예시 임계값 T_lim=T_a(0)+5 K(안전 기준 아님), 두 관심면의 최대값이 도달하는 t_* [s] |
| 판정 전 필수조건 | 실제 독립 질량/c_p/k, 방사율, 정확한 온도계 교정 불확도 및 초기 상태가 없는 경우 절대 모델 검증 'inconclusive'; 유효계수 적합 모델의 반복성/전이 시험만 보고 |
| 임계점 부재 | 종료까지 기준에 도달하지 않으면 right-censored. 완료시간을 대입하지 않는다. |

자료 조건·원자료 위치의 근거 https://data.mendeley.com/datasets/gnhjwsf6jf/2 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7132077/ . 위 분할과 5 K는 제안값. 온도 출력 미열람 상태에서 숫자 t_*와 오차 계산은 not found. 이 공개자료는 저자 및 평가자에게 이미 알려진 자료이므로 데이터 선별이 개입되었음을 결과에 기록한다.

### 8.3 H2: A4 공랭 충전층 — 데이터 어댑터의 독립 시험

저유량(15 Nm³/h) 반복 조건 중 첫 번째 런을 파서/관측자 검증에 사용하고, 같은 조건 다른 반복 런 전체를 독립 검사로 지정한다. 이후 고유량(38 Nm³/h) 전체를 보정에서 제외하여 경계조건 변경에 대응하는 시험을 추가할 수 있다. 구체 폴더 ID 및 실제 heater OFF 시점은 아직 not found이므로 Table 3과 데이터 파일로 확인한 뒤 파일 ID 동결. H2는 충전층 축약 모델을 별도로 적용하는 경우에만 열응답 검증으로 인정하고 M130 도장판의 독립 열물리 합격으로 집계하지 않는다. 원자료 https://data.mendeley.com/datasets/3pp86gdvh4/2 ; Table 1/3/5 및 Limitations https://doi.org/10.1016/j.dib.2025.111743 .

시험 입력: MeasurementData.CSV의 장치 이력, 환경 CSV의 주변 온도/압력/습도, 표준유량 및 변환 조건, 시작 온도장. 예측 관측은 각 지정 TC 및 IR ROI 평균/최대 [K], 설정 임계온도 도달시간 [s]. 이상치 판정 규칙은 원시 데이터 열람 전에 센서 물리 범위·시간 불연속 기준으로 동결하며 삭제된 데이터 수와 이유도 기록한다. 본시험과 다른 기하·열수지를 쓰는 한 결과를 산업 코팅 h로 전이하지 않는다.

### 8.4 H3: 공개 자료의 결측을 채우는 실제 산업 부품 held-out

H0/H1/H2를 통과하더라도 실제 부품의 냉각 종료시간에 대한 최종 독립 검증이 필요하다. 아래는 기존 M130 일반 보고서의 산업시험을 공개 데이터 관점에서 보완한 시험 계약이며 새 실험은 아직 없다.

| 항목 | 제안 계약 |
|---|---|
| 시편 | 동일 재료·공정에 속한 최소 2개 로트(A 보정, B 검증). 시편 질량, 도막 두께지도, c_p,k,epsilon, 치구 접촉을 독립 측정하여 저장. 실제 수량은 필요한 반복 정밀도에 따라 사전 결정 |
| 이력 | 명목 T0=180°C, 외기/벽 25°C, 0–60 s: 0.3 m/s, 60–120 s: 2 m/s, 이후 4 m/s라는 제안 프로그램. 실제 입력 이력과 초기 온도장은 기록하여 예측 입력으로 제공. 이 수치들은 문헌 검증범위가 아닌 시험 설계값 |
| 기록 | 최소 1 Hz 또는 시간오차 예산이 요구하는 더 빠른 주기. 지정 취급면·앞뒤·내부 및 공기/벽 온도, 속도·팬 실제 W와 장치 설정. TC/IR 교정과 위치/ROI 기록 |
| 출력 | T_H(t) [K], t_* [s], 필요 시 유지시간 완료시각 [s], 장치 전력량 [kWh]. T_lim=50°C는 시험 예시이며 실제 제품 취급기준 아님 |
| 데이터 분할 | 별도 로트 A에서 h(u,T) 또는 쿠폰 조건을 추정하고 B의 온도출력은 평가자만 보유. 모델·파라미터·입력 해시와 판정규칙 동결 후 한 번 실행 |
| 범위 밖 | 실제 h/도막 k 등이 모름, 치구·배치 변경, 미경화/증발/발열/재가열이면 승인 보류. 실제 확장된 적용범위의 실증 결과 not found |

근거는 계측 설계 사례 A1/A2/A4 및 독립 검증 원칙: https://doi.org/10.1016/j.dib.2020.105445 ; https://doi.org/10.1007/s10921-025-01259-w ; https://doi.org/10.1016/j.dib.2025.111743 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

### 8.5 오차·불확도·허용오차를 결과 보기 전에 고정

온도 오차 e_{r,k}는 같은 위치·시간의 예측값−관측값 [K]:

$$
e_{r,k}=\hat T_r(t_k)-T_{r,m}(t_k),\quad
RMSE_T=\sqrt{\frac{\sum_{r,k} e_{r,k}^2}{N}},\quad
E_{\max,T}=\max_{r,k}|e_{r,k}|.
$$

N은 유효 센서-시간 쌍 수. 센서별 RMSE 및 전체 최대도 공개한다. 비균등 샘플은 시간 가중 규칙과 분모를 별도 정의한다. t_* 관측값은 사전 규칙이 허용하는 단조 교차 구간에서만 선형 보간한다.

$$
t_{*,m}=t_i+(t_{i+1}-t_i)\frac{T_i-T_{\lim}}{T_i-T_{i+1}},\qquad
e_t=\hat t_*-t_{*,m}.
$$

온도차 [K], 시간 [s]. e_t<0은 조기 반출 예측. 상대 시간오차는 100|e_t|/t_{*,m} [%], 양의 t_{*,m}일 때만 정의한다. 기준을 넘지 않거나 동일값인 분모, 재가열로 교차가 불분명한 경우 interval-censored/right-censored로 별도 처리한다. 오차 정의는 연구 제안; V&V 참조 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

독립 성분이라는 가정에서 합성 표준불확도

$$
u_{\rm val}^2=u_{\rm meas}^2+u_{\rm input}^2+u_{\rm num}^2,\quad U_{\rm val}=k_{\rm cov}u_{\rm val}.
$$

모든 항은 동일 관측량의 단위 [K 또는 s], k_cov는 포함인자. 상관된 경우 공분산을 더한다. 센서 표준불확도와 교정/제조사 정확도·NETD의 의미를 동일시하지 않는다. 임계 근처에서 일차 오차전파의 시간 성분

$$
u_t^2\approx u_{\rm clock}^2+u_{\rm sample}^2+
\left(\frac{u_T}{|\dot T_H(t_*)|}\right)^2
$$

으로 근사할 수 있으며 분모 기울기 [K/s]가 0에 가까우면 불확도가 급증한다. 근거 NIST TN 1297, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty . A4의 323–523 K TC 정확도 ±4.57 K는 2 K 수준 판정 요구의 계측 설계에 문제가 될 수 있다는 신호다. 이 값을 정규분포 표준편차로 임의 해석하지 않는다. https://doi.org/10.1016/j.dib.2025.111743

| 판정 계약 | 사전 결정 방법 |
|---|---|
| 사용 목적 | 생산 체류시간/버퍼/택트 추정. 화상 안전 인증이 아님 |
| 시간 허용오차 tau_t | 다음 공정의 허용 체류시간 변화, 대기 공간, 택트·비용 리스크로 정함. 예시 30 s; 실제 승인 not found |
| 조기 반출 한도 tau_early | 품질/안전 위험 때문에 별도 한도. 예시 10 s; 실제 제품 안전 승인 not found |
| 온도 허용오차 | 예시 RMSE≤2 K, 최대≤4 K. 센서 불확도가 이미 이를 초과하거나 불확도 의미가 불명확하면 'inconclusive' |
| 보수적 시간 판정 | 사전 계약으로 |e_t|+U_val,t≤tau_t 그리고 −e_t+U_val,t≤tau_early를 선택할 수 있다. 오차와 불확도는 별도로도 보고한다 |
| 수치 예산 | 시간/공간 간격 절반으로 반복하여 수치오차를 검증하고 수치 불확도 몫을 사전 배정. H0과 H1/H3 합격을 구분 |
| 반복 단위 | 온도점 랜덤 분할이 아니라 시험 런/부품/로트 단위 분할. 새로운 형상·풍속·적재는 범위 밖 표기 및 재검증 |

상기 숫자는 공정 목적에 근거해 사용자와 확정해야 할 예시이며 표준의 고정 요구가 아니다. 실제 승인 허용오차·독립 검증 결과 not found. 출처: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

## 9. 적용 방법: 공통 물리 엔진 연구 라이브러리의 증거 원장

본 프로젝트에 추가할 자료 구조 제안(코드 변경이 아님):

- evidence_id, DOI/URL, author/year/venue, dataset_version, archive/file_name, byte_count, sha256, license_id/license_text_url, download_date, measurement_or_CFD_or_analytic, provenance;
- specimen_id, material_id, substrate_mass_kg, coating_mass_kg, thickness_map_m, cp_curve, k_curve, emissivity_total, emissivity_camera, contact_R_m2K_W, geometry_face_id;
- run_id, timestamp_s, source_power_W, fan_power_W, air_velocity_m_s, air_direction, ambient_T_K, wall_T_K, sensor_id, sensor_type, sensor_location_m, observed_T_K, calibration_range, standard/expanded_uncertainty, uncertainty_basis;
- input/output split, calibration_group, heldout_group, no_leakage_rule, model_hash, parameter_hash, solver_version, dt_s, threshold_K, crossing_rule, errors_K_s, censored_flag, domain_flag, reviewer_decision.
- 원본과 변환본 분리. 단위 의심(A1), 이상치(A4), 코드 라이선스 모호(A6), CFD 실측 혼합(A3/A12), 그림 추출(A2), 미검증 Nu 선택(A10)을 상태/검사로 명시.

입력 필드와 알려진 데이터 결함의 근거 https://doi.org/10.1016/j.dib.2020.105445 ; https://doi.org/10.1016/j.dib.2025.111743 ; https://zenodo.org/records/5683312 ; https://doi.org/10.1007/s10921-025-01259-w ; https://ht.readthedocs.io/en/latest/ht.conv_external.html . 스키마는 제안이며 저장소에 구현하지 않았다.

데이터가 공장 시뮬레이션에 제공할 출력은 부품 온도 [K]와 임계 도달시간 [s]이고, 팬 유틸리티는 E_fan=ΣP_fan,n Δt_n/(3.6×10⁶) [kWh]로 따로 계산한다. P_fan [W], Δt [s]. 부품 현열 감소 Q=C(T0−T_end) [J]와 팬 전력량은 같은 양이 아니다. 실제 전력 대신 PWM이나 전압/전류 설정만 존재하는 A4/A5 자료는 변환식이 없으면 W/kWh 검증에서 제외한다. 에너지 보존 근거 https://ahtt.mit.edu/ ; 실제 장치 기록 https://doi.org/10.1016/j.dib.2025.111743 ; https://doi.org/10.1016/j.dib.2021.107632 .

### 9.1 확립된 결과 / 일반 실무 / 불확정·논쟁

| 판정 | 무엇을 인정하는가 |
|---|---|
| 확립 | 열수지, Fourier 전도와 Robin 대류 경계, 일정 계수 집중열용량 지수해, 수치해 수렴·해석해 검증. https://ahtt.mit.edu/ ; https://pages.nist.gov/fipy/en/stable/USAGE.html ; https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/presentation/index.html |
| 일반적인 실무/검증 절차 | 독립 재료 물성, 시편별 계측, 센서 교정·방사율·측정 위치·입력 이력, 불확도 및 결과 재현 기록. https://store.astm.org/e1269-24.html ; https://www.iso.org/standard/71583.html ; https://doi.org/10.1016/j.dib.2025.111743 ; https://www.nist.gov/ambench/benchmark-test-data |
| 조건부/논쟁 | 정상 Nu 상관식의 빠른 과도 적용, 공간 평균 HTC의 국소 최대온도 재현, h와 k/epsilon의 동시 추정의 정확성, 흑화 도막 생략 범위. https://doi.org/10.1016/S0017-9310(02)00049-2 ; https://doi.org/10.1016/j.ijheatfluidflow.2007.01.008 ; https://doi.org/10.1007/s10921-025-01259-w ; https://doi.org/10.1016/j.dib.2021.107632 |
| not found | 전체 메타데이터·교정된 TC/IR 원시 배열·권한·숨겨진 산업 코팅 취급시간 출력·독립 h/k/epsilon를 모두 제공하는 완전한 벤치마크; 현재 엔진에서 이 보고서의 시험 실행/통과 결과; 모든 재료 공통 취급온도 및 보편 h 범위 |

## 10. 이번 시각이 우리 모델·연구 루프에서 바꾸는 것 — 최종 권고와 출처 대응표

| 변경할 항목 | 채택 판단과 재사용 범위 | 전체 출처 URL |
|---|---|---|
| P1. 코팅강판 데이터 V2부터 확보 | CC BY 4.0 원시 XLSX 우선, 두께 오기·센서 유형·입력 결측 감사 후 조건별 holdout | https://data.mendeley.com/datasets/gnhjwsf6jf/2 ; https://doi.org/10.1016/j.dib.2020.105445 |
| P2. 교정 범위와 절대 불확도를 구분한 IR 기준 | GRAPHIT 33 Fig.7의 저온 자연냉각은 그림 기반 부분 검증; 원배열 not found | https://doi.org/10.1007/s10921-025-01259-w |
| P3. 산업 냉각탑 데이터는 별도 사전 감사 | 실측/CFD 분리, 연속 이송 좌표→시간 변환; DOCX 확인 전 계수 미채택 | https://data.mendeley.com/datasets/3954hz2stk/1 ; https://ssrn.com/abstract=4070426 |
| P4. TC/IR·유량·장치 이력 파서를 공개 데이터로 검증 | A4 V2의 원시 이상치와 센서 불확도를 숨기지 않고 계측·결측 계약 작성 | https://data.mendeley.com/datasets/3pp86gdvh4/2 ; https://doi.org/10.1016/j.dib.2025.111743 |
| P5. h와 k를 분리해서 식별하는 모듈 | A5 다점 금속봉 데이터; A6 코드는 라이선스 확인 전 참고용 | https://data.mendeley.com/datasets/sbcf36976g/1 ; https://zenodo.org/records/5683312 ; https://doi.org/10.1016/j.dib.2021.107632 |
| P6. 공간 관측자 및 온도 구배 시험 | A7 프레임 CSV 및 IR 측정오차 자료, 최대온도와 평균 분리 | https://data.mendeley.com/datasets/v4knrwgj9y/2 ; https://doi.org/10.5061/dryad.bk3j9kdb0 |
| P7. 공통 엔진의 전도 계산을 독립 검증 | NAFEMS T3 36.6°C, 격자에 따른 실제 보고 오차 재현; FiPy 별도 Robin 열전도 참조 | https://mooseframework.inl.gov/releases/moose/2022-06-13/modules/heat_conduction/nafems_t3_verif.html ; https://mooseframework.inl.gov/docs/site/source/kernels/HeatConduction.html ; https://pages.nist.gov/fipy/en/stable/USAGE.html |
| P8. 상관식 코드 재사용 및 실패 플래그 | ht MIT, 원 상관식/특성길이/범위 동결; 빠른 과도 및 국소 구배에서 적용 보류 | https://pypi.org/project/ht/ ; https://ht.readthedocs.io/en/latest/ht.conv_external.html ; https://ht.readthedocs.io/en/latest/ht.conv_free_immersed.html ; https://doi.org/10.1016/S0017-9310(02)00049-2 ; https://doi.org/10.1016/j.ijheatfluidflow.2007.01.008 |
| P9. 평균 HTC와 국소 온도 분리 | A12의 수치 비교 패키지는 원파일·라이선스 확인 후 채택. 실측으로 승격 금지 | https://zenodo.org/records/21536576 |
| P10. 결과 비공개 시험 운영 | AM Bench처럼 입력/관측량·분모·오차 계약 사전 확정, 런/로트 단위 holdout, 장비별 불확도 | https://www.nist.gov/ambench/benchmark-test-data ; https://www.nist.gov/ambench/chal-amb2018-02-cr ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 |
