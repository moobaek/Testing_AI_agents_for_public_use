---
id: X043-webgpt-data
question_id: X043
domain: semiconductor-processes
source: webgpt-data
title: 웨이퍼·패키지 열변형 이력
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #20 — 열 이력을 반영한 변형 예측이 없으면 후공정의 이송·정렬 실패를 물리적으로 설명하기 어렵다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X043 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼·패키지 열기계 휨: 재사용 가능한 검증 자산 조사

조사일: 2026-11-28. 범위: 전공정 연속 박막/웨이퍼, 후공정 접착·몰딩·경화·리플로우·취급 과정에서의 변형, 열이력 및 잔류 곡률. 본문은 X043의 일반 조사와 달리 **공개적으로 입수할 수 있는 수치 데이터, 실험 재현 자료, 벤치마크와 코드의 역할 및 한계**에 집중한다.

선행 조사 읽음: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X043/webgpt.md (master에서 읽은 파일의 blob SHA: 877d95c26227d26ad3ba6c1f811ceb0b6fc60d0b). 기존 조사에 나온 CLT 이론, Chen의 Prony 표, Bigl의 두께 비교 및 Ozaki/Tsai의 실험값은 이 보고서에서 재료 일반론으로 반복하지 않는다. 기존의 NIST 2025 데이터는 실제 파일 사전·버전·해시·다운로드 단위를 새로 확인하므로 다시 사용한다.

방법: 딥리서치 미사용. 일반 웹 검색으로 기관/저널/저장소/대회 공식 페이지를 찾고, GitHub 플러그인으로 선행 보고서 및 NIST의 실제 데이터 사전과 JSON 배포 메타데이터를 읽었다. 데이터 파일 존재 확인과 실제 원수치 분석 완료를 구별한다. 일부 PMC·보충자료·PDF 열람 및 PDF 그림 스크린샷은 차단/실패했고, NIST 개별 CSV를 웹 도구에서 직접 읽지 못했다. 그러므로 아래에서는 확인한 메타데이터와 공개 본문·기관 기록만 인용하고 CSV 열의 실제 값, 원시점 개수, 독립 반복 수 또는 그래프 추출 결과를 지어내지 않는다. 자체 열기계 코드를 실행하거나 실제 가열 적합 후 냉각·두께 예측을 수행하지 않았다. 아래 수치 검산은 명시적인 공개값 또는 가상 기준문제에서의 산술 유도다. 공개 데이터와 코드의 라이선스는 별개이며, 저장소에 보인다는 이유만으로 기업 제품에 통합 가능한 것으로 판단하지 않는다.

## 0. 요약: 무엇이 기존 조사에서 바뀌는가

가장 큰 추가 증거는 2026년 NIST의 **경화 일정 A/B/C별 잔류응력 및 열사이클 자료(TM01, mds2-4101)**이다. 특히 CTE용과 잔류응력용으로 나뉜 Stress Bench CSV가 일정별로 동일 SHA-256이라는 사실을 파일 메타데이터에서 확인했다. 이들을 독립적인 6개 시험으로 세면 검증이 과대평가된다. 대신 독립 TMA/DIC/DSC 자료와 같은 일정의 곡률 응답을 구분해 적합 및 시험한다. 출처: https://doi.org/10.18434/mds2-4101 ; https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-4101.json ; https://doi.org/10.1109/ECTC51846.2026.00275 .

두 번째 추가 증거는 실제 웨이퍼 성장 중 응력-두께 데이터를 배포한 Cambridge 연구 자료와 열응력·온도 의존 물성을 다룬 ACS 보충자료이다. 후자는 그림/표 공개 여부와 별개로 보충자료 라이선스 및 원파일 구성을 재확인해야 한다. 출처: https://doi.org/10.17863/CAM.91676 ; https://doi.org/10.1088/1361-6641/acb9b6 ; https://doi.org/10.1021/acsami.4c03166 ; https://doi.org/10.1021/acsami.4c03166.s002 .

세 번째는 산업 데이터 수량과 실제 다운로드 권한을 분리하는 것이다. iNEMI는 다수 패키지 데이터를 축적했지만 공개 전체 원자료·재현 덱을 찾지 못했다. ECTC의 휨 학생 대회도 공개 문제는 있으나 공개 정답 데이터·채점기를 확보하지 못했다. 공개 FE 구현·단위시험은 이용할 수 있으나 패키지 실험을 대체할 수 없다. 출처: https://www.inemi.org/iNEMI/News/INEMI%20Warpage%20Characterization%20Project%20Accumulates%20Warpage%20Data%20to%20Assist%20Manufacturers%20in%20the%20Desig.aspx ; https://ectc.net/authors/files/75ECTC2025_StudentsCompetition_Ch1.pdf ; https://mooseframework.inl.gov/releases/moose/2024-11-11/source/materials/GeneralizedMaxwellModel.html .

**판정 제안:** 독립 물성 파이프라인과 열사이클 검증 자산을 일부 확보했다. 동일 재료·실측 초기 곡률·가열/냉각 이력·복수 실측 두께·실제 취급 여유 및 공개 이용 허락을 한꺼번에 충족하는 범용 패키지 데이터세트는 not found. 연구용 모델의 코드 검증을 즉시 시작할 수 있지만 실측 적합 또는 공장 투입 승인으로 승격하지 않는다.

### 0.1 증거 수준과 용어

- [확립] 공개 기관/논문/저장소에 명시된 내용, 해당 실험에서 관찰된 현상 또는 수학적으로 유도되는 결과.
- [관행] 문헌이나 도구가 사용하는 방법으로, 다른 재료·공정에 보편 적용한다는 뜻은 아님.
- [조건부/미해결] 관측에서의 역추정, 수치해석 결과, 공개 권리 또는 데이터 범위가 불명확한 경우.
- [제안] 이번 보고서에서 정한 TAKT 구현 및 검증 설계. 사용자의 승인된 판정 계약은 아님.
- 데이터 종류: R=다운로드 가능한 실험 수치/원시자료 목록 확인, P=그림/표에서 추출 필요, S=공개 수치 기준문제/코드, I=역추정·해석 파생 데이터, A=공개 설명만 확인. R이라고 해도 파일의 개별 행까지 읽었다는 뜻은 아님. not found는 이번 검색·접근 범위에서 확인하지 못함.

## 1. NIST CADRE: 데이터 패키지를 직접 등록할 수 있는 핵심 공급원

### 1.1 입수·버전·권리·수량

공식 데이터 탐색기 https://pages.nist.gov/CHIPS-AWACKSM-data/web/index.html ; 사전 및 메타데이터 GitHub https://github.com/usnistgov/CHIPS-AWACKSM-data ; 공식 NIST 공개 라이선스 https://www.nist.gov/open/license .

[확립] 탐색기 저장소의 데이터 사전과 각 DOI 배포 JSON을 대조했다. 아래 수량은 JSON의 components에서 downloadURL을 가지며 파일명이 .sha256으로 끝나지 않는 항목을 세고, 알려진 size를 합한 값이다. README, 그림, 원본, 처리 결과, 압축파일을 포함하므로 실험 개수나 유효 데이터 점 수가 아니다. 데이터베이스에 동일 해시를 가진 다른 경로가 있음을 별도 확인했다. GB는 10^9 B, MB는 10^6 B 기준이다. GitHub 저장소는 데이터 목록/탐색기이며 수십 GB 원파일 전체를 git clone하는 것이 아니다. 각 JSON의 downloadURL, checksum, size로 필요한 파일만 내려받는다.

| 자산 | DOI·재료/종류 | 확인한 버전 | 비체크섬 파일 수 / 바이트 합 | 배포 메타데이터 URL |
|---|---|---|---|---|
| D01 | https://doi.org/10.18434/mds2-3698 ; EW8002 상용 encapsulant, R/I | 1.0.2 | 33 / 2,664,323,184 B | https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-3698.json |
| D02 | https://doi.org/10.18434/mds2-4101 ; TM01 모델 에폭시, R/I | 1.0.0 | 79 / 82,876,415,747 B | https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-4101.json |
| D03 | https://doi.org/10.18434/mds2-3702 ; SF5021 액상 encapsulant, R/I | 1.0.3 | 8 / 5,305,821 B | https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-3702.json |
| D04 | https://doi.org/10.18434/mds2-4059 ; TM01 등 이질 에폭시, BLS·기계 물성, R/I | 1.0.0 | 72 / 18,863,261 B | https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-4059.json |
| D05 | https://doi.org/10.18434/mds2-3725 ; 에폭시 분광/경화/온도 사이클, R/I | 1.1.1 | 36 / 총 바이트 not found(35개 size 미기재) | https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-3725.json |

라이선스: 다섯 JSON의 license가 모두 https://www.nist.gov/open/license 를 가리킨다. 해당 조건에서 미국 연방정부 저작물의 미국 내 저작권 부재와 국외 이용·배포·변형의 무상 허락을 설명하며, 출처 표시·변경 사항 명시 및 제3자 권리 예외를 확인해야 한다. 모든 협력기업 물성 또는 장비 소프트웨어를 무제한 사용할 수 있다는 보증은 아니다. 코드/장비 처리 프로젝트/원본 DIC 이미지의 세부 권리 및 제품 적용 시 제3자 조건은 각 파일 README와 라이선스 확인 전 not found. 원천 기관의 명시 조건을 보존하고, 단순히 CC0로 재표기하지 않는다.

### 1.2 D02: 경화 이력에 따라 잔류응력이 달라지는 2026년 실측 (우선순위 1)

**1차 논문:** Polette Centellas, Ran Tao, Andrew Korovich, Alexander Landauer, Amanda Forster, Siena Iavarone-Garza, Dante Ribeiro, Huong Giang Nguyen, Jan Obrzut, Stian Romberg, Christopher Soles (2026), IEEE 76th Electronic Components and Technology Conference (ECTC), DOI https://doi.org/10.1109/ECTC51846.2026.00275 ; NIST 공개 본문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=961676 . 데이터 https://doi.org/10.18434/mds2-4101 ; 실제 사전 https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/DataDictionary_mds2-4101.csv .

[확립: 해당 실험] 재료 TM01은 bisphenol F diglycidyl ether(DGEBF)와 diethyl toluene diamine(DETDA)의 화학양론 혼합 모델 수지다. 경화 일정 A/B/C에 대한 conversion prediction, DSC, TMA, DIC, stress bench, 유전 응답, 수분 자료가 분리되어 있다. 공개 본문상 미경화 재료 DSC는 40–315 °C, 1/3/5/10/20 °C/min 조건을 사용한다. 온도 및 열유속의 계측 정밀도/정확도 표기 약 ±1%, ±3%는 해당 DSC의 기술 조건이며 모든 측정의 총 불확도를 의미하지 않는다. (출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=961676 ; https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-4101.json .)

[확립: 형상·측정] Stress Bench는 약 100 mm 지름, 약 300 µm 두께의 Si 위에 약 12 µm의 스핀코팅 에폭시를 형성하고, 약 4–5 mm × 80–90 mm의 스트립 시편을 한쪽 고정하여 광학 곡률을 계측한다. 시편 온도는 열전대로 측정하며 MOS 곡률 분해능은 1.6×10^-4 m^-1으로 보고한다. 110 °C에서 약 5 min 조건화 후 40–70 °C 사이를 10 °C/min로 10회 사이클링하고 약 30 °C로 내려간 마지막 5 min에서 잔류응력을 평가한다. 이것은 완전한 자유 300 mm 재구성 웨이퍼의 높이장이 아니라 박막-기판 스트립 응답이다. 분해능을 곧바로 표준불확도나 설비 허용치로 사용해서는 안 된다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=961676 .

| D02 공개 파일군 | 어떻게 구하는가 | 역할 |
|---|---|---|
| 주 설명 | https://data.nist.gov/od/ds/ark:/88434/mds2-4101/README.txt ; https://data.nist.gov/od/ds/ark:/88434/mds2-4101/RS_data_SBA/RS_SBA_readme.txt | 시편, 컬럼, 단위와 실험 조건 해석. 개별 파일 본문 직접 열람 미완. |
| 일정 A 응력/곡률 자료 31,225 B | https://data.nist.gov/od/ds/ark:/88434/mds2-4101/RS_data_SBA/ResidStressData_ThermalCycling_CureScheduleA.csv | 같은 시편의 첫 가열로 초기상태 제한 적합, 이후 냉각/사이클/잔류 홀드아웃 후보. |
| 일정 B 31,908 B | https://data.nist.gov/od/ds/ark:/88434/mds2-4101/RS_data_SBA/ResidStressData_ThermalCycling_CureScheduleB.csv | 경화 일정 전이 후보. |
| 일정 C 31,730 B | https://data.nist.gov/od/ds/ark:/88434/mds2-4101/RS_data_SBA/ResidStressData_ThermalCycling_CureScheduleC.csv | 경화 일정 전이 후보. |
| 독립 TMA A/B/C 28,075 / 28,078 / 28,093 B | https://data.nist.gov/od/ds/ark:/88434/mds2-4101/CTE_data_TMA/TMA_data_for_TM1_CureScheduleA.csv ; https://data.nist.gov/od/ds/ark:/88434/mds2-4101/CTE_data_TMA/TMA_data_for_TM1_CureScheduleB.csv ; https://data.nist.gov/od/ds/ark:/88434/mds2-4101/CTE_data_TMA/TMA_data_for_TM1_CureScheduleC.csv | 독립 열팽창 데이터. 곡률에서 역산한 CTE를 대신 물성 train에 사용하지 않기 위한 후보. |
| DIC / DSC / CKM | https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/DataDictionary_mds2-4101.csv ; https://data.nist.gov/od/ds/ark:/88434/mds2-4101/CTE_data_DIC/CTE_DIC_readme.txt ; https://data.nist.gov/od/ds/ark:/88434/mds2-4101/CP_data_DSC/CP_DSC_readme.txt ; https://data.nist.gov/od/ds/ark:/88434/mds2-4101/CP_data_CKM/CP_CKM_readme.txt | DSC 5개 ramp, DIC temp_strain CSV·MAT·이미지 등, CKM 일정별 예측 txt. CKM은 모델 출력이지 독립 측정 아님. |

파일 크기는 NIST JSON에서 읽은 바이트다. 응력 3개 + TMA 3개의 합계는 179,109 B(README·DIC·DSC 제외)로, 우선 탐색할 부분집합만 명시한 것이다. 수치 원본의 행 수·열 이름·결측률·실제 시간열·독립 반복수는 직접 다운로드 및 검사 전 not found. 데이터 출처: https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-4101.json .

**확인된 중복과 데이터 누출 위험.** 같은 일정의 CTE_data_SBA와 RS_data_SBA 파일은 NIST 배포 JSON에 동일 바이트 수 및 동일 SHA-256이 기재되어 있다.

| 일정 | 두 경로에 동일한 SHA-256 |
|---|---|
| A | e8de04fb6ab007f6f30f09f5839b9724454ba8b398fc956480da7ed7981cf6b7 |
| B | ebac8e69ada016af8e6a61c2691099b62aa3efba98af35269db40dd8dc4f9549 |
| C | 23be5926152e82d26915dd47fb72bcf93dbd4a1da83245eff9433c6416bda781 |

메타데이터 출처: https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-4101.json . CTE 사본의 직접 링크(비교 대상): https://data.nist.gov/od/ds/ark:/88434/mds2-4101/CTE_data_SBA/CTEStressData_ThermalCycling_CureScheduleA.csv ; https://data.nist.gov/od/ds/ark:/88434/mds2-4101/CTE_data_SBA/CTEStressData_ThermalCycling_CureScheduleB.csv ; https://data.nist.gov/od/ds/ark:/88434/mds2-4101/CTE_data_SBA/CTEStressData_ThermalCycling_CureScheduleC.csv .

[제안] 파일별 독립 train/test를 만들지 말고 해시와 specimen/schedule/time lineage로 중복을 합친다. 이 사실은 데이터 제공자가 오류를 범했다는 뜻이 아니라 같은 계측으로 다른 물성량을 산출할 수 있다는 뜻이다. 다운로드 후 실제 바이트 해시도 다시 검증한다. 서로 동일한 크기의 데이터나 같은 시편의 다른 파생량은 독립 검증 점으로 가산하지 않는다.

### 1.3 D02: 공개 숫자로 할 수 있는 제한적 검산과 범위

논문이 보고한 약 30 °C의 잔류응력은 다음과 같다. 이 응력은 광학 곡률로부터 Stoney 변환한 값이며 독립 응력계의 직접 측정값이 아니다. 원문에서 사용한 기판 biaxial modulus 181 GPa 및 박막의 CTE 역산용 biaxial modulus 가정 3.1 GPa, Si CTE 약 2.6×10^-6/K의 적용 조건을 구분한다. 에폭시 CTE에 대해 논문이 인용하는 일반 범위 60–80 ppm/K은 TM01 모든 경화도에 대한 보증 범위가 아니다. TMA 일정 차는 약 3 ppm/K 이내라고 보고되지만 곡률법은 더 큰 차이를 보일 수 있다. 이 자료에서 일정별 독립 반복 모집단의 통계적 불확도는 not found. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=961676 ; https://doi.org/10.1109/ECTC51846.2026.00275 .

| 경화 일정 | 보고 잔류응력 MPa | 근사 곡률 변화 크기 m^-1 (본 보고서 계산) | A와 동일한 응력이라고 가정한 기본선의 절대오차 MPa |
|---|---:|---:|---:|
| A | 9.39 ± 0.09 | 0.0415 | 0 |
| B | 8.52 ± 0.11 | 0.0377 | 0.87 |
| C | 12.02 ± 0.07 | 0.0531 | 2.63 |

논문 보고 숫자 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=961676 . ±가 나타내는 원문의 통계 집계 범위와 신뢰구간을 재현할 개별 시계열 검사는 미완; 독립 lot 간 표준편차로 취급하지 않는다.

계산식(얇은 연속 막 Stoney 크기 근사):

$$
|\Delta\kappa|=\frac{6h_f|\sigma_f|}{M_s h_s^2},\qquad
M_s=\frac{E_s}{1-\nu_s}.
$$

여기서 막/기판 두께 $h_f,h_s$ [m], 막 응력 $\sigma_f$ [Pa], 기판 등가 이축 탄성률 $M_s$ [Pa], 곡률 변화 $\Delta\kappa$ [m^-1]이다. 해당 논문의 근사 형상 12 µm/300 µm와 181 GPa를 대입하면 1 MPa당 약 0.00442 m^-1이다. 계산값은 부호가 없는 추정 곡률 변화량이지 원시 곡률 관측이나 총 잔류 곡률이 아니다. 원 실험의 고정 경계와 막 형상에 맞춘 적용 확인이 선행되어야 한다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=961676 .

온도 이력/경화에 무관하게 A의 잔류응력을 재사용하는 기각용 기본선은 B에서 약 10.2%, C에서 약 21.9% 오차가 생긴다(분모 각 실측 응력 절댓값). 이는 공개 endpoint의 제한적 비교이며 가열로 적합한 모델의 냉각 예측 성공/실패 판정은 아니다. 물성·경화 및 지지 상태가 동시에 바뀔 수 있으므로 일정만의 단일 기작을 입증하지 않는다.

[조건부] 논문은 경화 예측 A/B가 유사한 높은 conversion(약 94.5%/94.3%)을 보이지만 vitrification 이후 모델 과대 예측 가능성을 논의한다. 변환율 예측 데이터가 있다고 잔류응력의 원인을 하나로 식별했다고 할 수 없다. 동일 경화 상태에서 초기 응력/자연기준온도까지 독립적으로 알려진 전체 공정 기록은 not found. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=961676 .

### 1.4 D01: 기존에 찾았던 2025년 EW8002 데이터의 실제 다운로드 단위 (우선순위 2)

Centellas et al. (2025), IEEE 75th ECTC, “Advanced Metrology Suite for Linking Residual Stress to Fundamental Properties of Thermoset Packaging Materials”, https://doi.org/10.1109/ECTC51687.2025.00078 ; NIST 발표 https://www.nist.gov/publications/advanced-metrology-suite-linking-residual-stress-fundamental-properties-thermoset ; 데이터 https://doi.org/10.18434/mds2-3698 ; 사전 https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/DataDictionary_mds2-3698.csv .

| 다운로드 파일 | 바이트 | 용도 |
|---|---:|---|
| https://data.nist.gov/od/ds/ark:/88434/mds2-3698/Stress_bench_data/Fig%205a%20-%20Curvature%20of%20conditioned%20thin%20film.csv | 188,480 | 조건화된 막의 곡률 응답 |
| https://data.nist.gov/od/ds/ark:/88434/mds2-3698/Stress_bench_data/Fig%205b%20-%20Curvature%20of%20unconditioned%20thin%20film.csv | 238,605 | 비조건화 막 응답; 수분/이력 대조 |
| https://data.nist.gov/od/ds/ark:/88434/mds2-3698/Rheology_data/Fig%203%20-%20Moduli%20during%20ramp%2C%20hold%2C%20and%20cool.csv | 36,061 | ramp/hold/cool 동안 계측한 modulus 관련 데이터 |
| https://data.nist.gov/od/ds/ark:/88434/mds2-3698/README.txt | 13,564 | 실험 메타데이터·처리 조건 확인 |

출처: https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-3698.json . 사전에는 DSC conversion XLSX, OWCh(optimally windowed chirp) modulus 자료, conditioned/unconditioned stress bench와 수분 sorption/desorption, DIC 처리 MAT 및 MatchID 보정/이미지 쌍 아카이브가 별도 기재되어 있다. 압축된 이미지가 전체 용량의 큰 부분을 차지한다는 기관 설명: https://doi.org/10.18434/mds2-3698 .

[제안] 위 첫 세 개 데이터와 DSC/README부터 내려받는다. D01은 동일 상용 수지의 경화·수분·완화 효과를 분리하는 후보이며 D02와는 재료가 다르다. D01의 modulus를 D02의 TM01 Prony 계수로 복사하지 않는다. conditioned와 unconditioned가 동일 초기 상태 또는 같은 specimen이라는 보장은 not found. 원시 이미지 처리의 MatchID 등 상용 도구 의존 여부와 완전한 재현 스크립트 라이선스는 not found. 영상 원본이 공개되어도 모든 장비 보정 과정이 독립 재현된 것은 아니다.

### 1.5 보조 물성 공개 데이터 D03–D05

| 자산 / 1차 연구 | 다운로드 및 사용 | 할 수 없는 검증 / 주의 |
|---|---|---|
| D03. A. P. Kotula, R. Tao, J. Tu, Y. Lee, G. A. Holmes (2025), IEEE ECTC, “Advanced Characterization of the Cure Kinetics of a Liquid Encapsulant”, https://doi.org/10.1109/ECTC51687.2025.00303 ; https://doi.org/10.18434/mds2-3702 | SF5021, 7개 XLSX 및 설명 파일이 있는 배포 목록. 예: https://data.nist.gov/od/ds/mds2-3702/Figure%201-Conversion%20rate.xlsx ; https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/DataDictionary_mds2-3702.csv . DSC 잔류열, FTIR, Raman, rheo-Raman으로 경화도와 점탄성 측정 동기화 시험. | 별도 재료. wafer/package 곡률, 공정 후 취급 여유, 동일 재료의 복수 두께 실험 not found. 경화 모델 출력과 실측 반응률을 분리. |
| D04. NIST BLS 데이터 (2026), https://doi.org/10.18434/mds2-4059 ; 논문 서지/venue not found | TM01 및 filler 포함 에폭시의 국부 물성 계측. 예제 Python notebook https://data.nist.gov/od/ds/ark:/88434/mds2-4059/PythonCodeForPlotting/LoadDataExample.ipynb (534,711 B), zip https://data.nist.gov/od/ds/ark:/88434/mds2-4059/PythonCodeForPlotting/LoadDataExample.zip (455,240 B). 사전 https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/DataDictionary_mds2-4059.csv . | BLS 고주파 물성은 공정 시간대 평형/저주파 Prony 완화와 같지 않다. 비교용 DMA/nanoindentation 자료를 사용하되 TM01이라는 명칭만으로 D02와 동일 lot·경화상태라고 간주 금지. |
| D05. S. Engmann et al. (2025), IEEE ECTC, https://doi.org/10.1109/ECTC51687.2025.00288 ; https://doi.org/10.18434/mds2-3725 | BLS/LFR 시간축·온도축·스펙트럼, 경화/후경화 온도 사이클, 이질 경화도 시편. 사전 https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/DataDictionary_mds2-3725.csv ; 예 https://data.nist.gov/od/ds/ark:/88434/mds2-3725/Fig4/Fig4a_temperaturePlot.txt . | 기계 relaxation 검증과 분광 계측 재현에 보조적; 직접 package warp나 clearance not found. 파일 전체 크기 not found. |

D03–D05의 라이선스 및 파일 수는 §1.1의 배포 메타데이터 기준이다. D01–D05의 정확한 독립 시편 수, 샘플링 주기 및 누락/중복 행, 계측 총 불확도, 일부 원자료의 수치 범위는 not found(원파일 검사 미완). 확인하지 않은 값을 물성 라이브러리에 기본값으로 넣지 않는다.

## 2. 전공정 공개 성장/온도 데이터: 잔류 곡률의 이력성과 두께 전이

### 2.1 D06. Cambridge GaN-on-Si 성장응력 자료

1차 연구: A. Ghosh, A. M. Hinz, M. Frentrup, S. N. Alam, D. J. Wallis, R. A. Oliver (2023), Semiconductor Science and Technology 38, 044001, https://doi.org/10.1088/1361-6641/acb9b6 ; 공개 원문 https://orca.cardiff.ac.uk/id/eprint/156931/3/Ghosh_2023_Semicond._Sci._Technol._38_044001.pdf . 기관 데이터 https://doi.org/10.17863/CAM.91676 ; https://www.repository.cam.ac.uk/items/274ec892-0f6d-4642-b057-5e7c712504c8 .

- 유형 R/I. 기관 레코드의 다운로드 파일은 XLS 형식이며 CC BY 4.0 표시. 열람 목록에 549.5, 483.5, 572, 32.5, 31 KB 크기의 파일들이 보인다. 숨겨진 추가 목록 및 전체 데이터 바이트 합·행 수 not found. 명시된 DOI와 다운로드 파일명을 보존하며 라이선스 https://creativecommons.org/licenses/by/4.0/ 에 따라 출처, 변경을 표시한다.
- [확립: 실험 조건] Si(111) 지름 150 mm, 두께 1 mm, 연구에 사용한 탄성 입력 E=160 GPa, ν=0.22; 성장 고온 조건(통상 1000 °C 이상, 초기 preheat 1100 °C). Figure 2와 Table 1을 같이 읽어 성장 중 stress-thickness와 실온 bow를 구분한다. 출처 https://doi.org/10.1088/1361-6641/acb9b6 ; https://orca.cardiff.ac.uk/id/eprint/156931/3/Ghosh_2023_Semicond._Sci._Technol._38_044001.pdf .
- [조건부] 공개 자료의 Expt/Fit 계열은 독립 응력 센서와 별개가 아니라 측정 곡률 기반 응력-두께 및 적합 계열일 수 있다. 온도 변경에 의한 불연속을 제거한 성장 데이터만으로 실제 시간-온도 전체 냉각을 복원하면 안 된다. 실제 절대 초기 곡률과 모든 단계의 전체 T(t), withheld cooling 원수치 not found. 출처 https://doi.org/10.17863/CAM.91676 ; https://doi.org/10.1088/1361-6641/acb9b6 .

| 공개 논문 Table 1의 비교점 | AlN nucleation layer | 실온 bow(논문 convex 표기) | 해석 |
|---|---:|---:|---|
| A13 | 150 nm | 30 µm | 기준 |
| B13 | 250 nm | 42 µm | 다른 성장 두께/이력 비교 |

수치 출처 https://orca.cardiff.ac.uk/id/eprint/156931/3/Ghosh_2023_Semicond._Sci._Technol._38_044001.pdf . 두께 150→250 nm에 bow 30→42 µm, 비율 1.4(본 보고서 계산, 42/30). 이는 AlN nucleation 조건이 변화한 성장 실험이지 기존 막을 기하학적으로 두껍게만 만든 단순 열팽창 검증은 아니다. 다른 epi 층 형성/응력 이력이 연동될 수 있다. [제안] A13 성장 응력 법칙 적합 후 B13을 holdout으로 쓰되 공정 차이를 입력으로 주고 실온 endpoint만 평가한다. 전체 냉각 곡선의 실측 적합이라고 주장하지 않는다.

응력-두께 $S_f=\int_{film}\sigma(z) dz$ [N/m]; GPa·µm로 저장된 값의 변환은 1 GPa·µm=1000 N/m. 얇은 연속막의 Stoney 극한에서 $\Delta\kappa\simeq-6S_f/(M_s h_s^2)$ (위쪽 막이 인장이고 §5 부호 convention을 사용할 때). 원자료의 convex/concave 및 부호와 동일한 기준면에서만 비교한다. 직접 스트레스 프로파일을 알 수 없는 경우, 동일 $S_f$를 만드는 두께 방향 응력 분포는 무수히 존재한다. 출처/유도 근거 https://doi.org/10.1088/1361-6641/acb9b6 ; https://doi.org/10.1016/S0022-5096(99)00070-8 .

### 2.2 D07. 다층 박막의 온도 의존 물성 및 보충자료

Yang, Winkler, Karimzadeh et al. (2024), ACS Applied Materials & Interfaces 16, 31729–31737, “A Practical Approach for Determination of Thermal Stress and Temperature-Dependent Material Properties in Multilayered Thin Films”, https://doi.org/10.1021/acsami.4c03166 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11194766/ ; 보충자료 DOI https://doi.org/10.1021/acsami.4c03166.s002 ; https://acs.figshare.com/articles/dataset/A_Practical_Approach_for_Determination_of_Thermal_Stress_and_Temperature-Dependent_Material_Properties_in_Multilayered_Thin_Films/26006866 .

[확립: 실험·자료 설명] 공개 논문은 다층 박막의 온도 의존 응력/물성 결정에 곡률과 해석을 사용한다. MOS 3점 지지 및 20–600 °C, 2 K/min의 가열 조건과 20 °C 기준 상대 곡률, 20/100/200/300/400/500/600 °C의 평가점 및 보충 Table S1–S3를 확인했다. 출처 https://doi.org/10.1021/acsami.4c03166 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11194766/ . 보충자료의 실제 파일 구성, 파일 크기, 실제 데이터 열·수치 개수는 접근 실패로 not found.

[조건부] 본문 CC BY 4.0 표기와 별개로 보충자료 검색 카탈로그에는 CC BY-NC 4.0 표시가 있다(https://datasetcatalog.nlm.nih.gov/dataset?q=0000652675). Figshare 원페이지에서 이를 다시 확인하기 전 상용 배포 권한 not found. 비상업 조건 https://creativecommons.org/licenses/by-nc/4.0/ 이 적용된다면 상업 이용에는 별도 권리 확인이 필요하다. 논문과 데이터 라이선스를 분리하여 기록한다.

[제안] 이 자산은 온도에 따른 유효 탄성률/팽창 계수와 다층 해석 비교에 활용하되, 동일 곡률에서 역추정한 물성으로 그 곡률 자체를 재현하는 것은 적합이다. 냉각 branch 및 20 °C의 절대 초기 곡률을 독립 검증할 수 있는 원시자료 not found. 온도별 곡률 점을 7개 서로 독립된 specimen으로 세지 않는다.

## 3. 패키지 산업 벤치마크 및 공개 문제: 접근성에 따른 등급

### 3.1 B01. iNEMI Package Warpage Characterization / Prediction

공식 1차 프로젝트 기록:
- https://www.inemi.org/iNEMI/News/INEMI%20Warpage%20Characterization%20Project%20Accumulates%20Warpage%20Data%20to%20Assist%20Manufacturers%20in%20the%20Desig.aspx
- https://www.inemi.org/iNEMI/Projects/Completed/Warpage%20Characteristics%20of%20Organic%20Packages%20Phase%204
- https://www.inemi.org/iNEMI/Projects/Completed/Package%20Warpage%20Prediction%20and%20Characterization%20Phase%205

[확립: 기관 보고] 약 15,000 데이터점, 56개 패키지, 16개 패키징 기술이 축적되었다고 iNEMI가 보고한다. 이는 기관이 집계한 Phase 4 데이터 규모이지 지금 공개 CSV로 다운로드할 수 있는 수량이 아니다. 공개 기사 Figure 1–3은 요약/비교 그림이다. Phase 4의 Jenn An Wang 발표(2020, IMPACT-EMAP, bi-material strip)와 Phase 5의 Jennan Wang 발표(2021-05-13, ICEP)가 관련 비교 사례다. 출처는 위 공식 프로젝트 기록.

[관행/조건부] 다중 솔버 비교 및 thermal/viscoelastic model 상호 비교는 유용하지만 기관이 다루는 PVTC(pressure-volume-temperature-cure) 및 Cu-mold strip의 경계/시편 문제는 별도 검증 항목이다. 저온 솔더를 사용한다고 전체 공정 접합점에서 휨이 항상 감소하는 것은 아니다. 해당 온도·구조에 따라 판단해야 한다. 출처: 위 Phase 4/5 기록 및 공식 기사.

| 취득 가능성 | 라이선스 | 규모/단위 | 사용할 범위 | 한계 |
|---|---|---|---|---|
| A/P, 공식 기사·발표 목록. 전체 데이터 및 덱은 프로젝트 주체에게 접근 요청 | 원자료 재배포 라이선스 not found | 기관 집계 15,000점/56 packages/16 technologies; 공개 정량 점 수 not found | 기술군·측정 관측량·경계조건·코드 비교 실험 설계 | 전체 signed warp(T)·두께별 원자료·채점기·입력 deck·프로젝트별 독립 반복수 not found |

[제안] 산업 데이터를 자체 훈련 세트 목록에 등록하지 말고 “접근 요청 대기”로 등록한다. 권리 확보 전 공개 데이터 보유량 및 실험 검증 커버리지에 산입하지 않는다.

### 3.2 B02. 2025 ECTC 학생 대회의 공개 휨 문제

IEEE ECTC 75th (2025), Students Competition Challenge 1 공개 문제지: https://ectc.net/authors/files/75ECTC2025_StudentsCompetition_Ch1.pdf . 관련 논문 Safia Benkoula et al. (2023), IEEE ECTC, https://doi.org/10.1109/ECTC51909.2023.00037 .

[확립: 공개 문제] PCB에 장착되는 optical MEMS die 및 adhesive 층, 온도 이력, 기계적 장착조건을 고려하여 변형 모델링과 휨 저감 설계를 요구하는 과제다. 입수 단위는 공개 문제 PDF; 기계 판독 가능한 입력 deck, 센서 로그, 정답 CSV, 시험 데이터 split, 순위별 오차, 소프트웨어 라이선스는 not found. 공개 문제 PDF의 재배포 권리 및 원본 시편의 물성·두께 범위 not found. PDF 스크린샷 접근 실패로 그림에만 있는 치수를 임의 전사하지 않았다.

[제안] 문제지의 시나리오를 자체 benchmark 요구사항으로 활용하되 공개 정답이 없는 대회를 정량 데이터 벤치마크로 집계하지 않는다. adhesive 이력과 장착조건을 누락하는 모델이 어떤 출력을 낼지 확인하는 설계 과제로 분류한다.

### 3.3 B03. NIST AM Bench: 다른 산업에서의 blind benchmark 운영 예

공식 AM-Bench 2022-01: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; 공개 측정 및 challenge 결과 https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results ; 직접 데이터 링크/인용 가이드 https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance ; 잔류 변형·부분 분리 관련 데이터 후보 https://doi.org/10.18434/mds2-2711 . 기관 NIST, AM Bench 2022. 개별 데이터 저자, 파일 크기와 해당 DOI의 명시 라이선스 상세 not found(배포 시 확인). 오래된 자료의 링크 갱신 여부는 https://www.nist.gov/ambench/benchmark-test-data 참조.

[확립: benchmark 유형] IN718 적층제조 bridge 구조 등 다양한 형상·잔류 변형/변형률을 예측하는 challenge를 운영한다. [제안] 이는 반도체 재료의 물성 학습 데이터가 아니라 build plate 부분 분리 등 구속 해제, 형상/상태 변화 뒤의 잔류 변형, 예측을 측정 공개 전에 고정하는 운영 방식의 참고 자산이다. 금속 분말 용융의 물성·잔류응력을 Si/EMC 모델에 이전하지 않는다. 공정별 데이터와 solver verification의 결합 방식만 참조한다. 현 조사에서 공개 반도체 휨 경쟁용 표준 전체 train/test 파일과 leaderboard not found.

### 3.4 B04. 선행 보고서의 논문 그림을 제한적으로 재사용

이미 확보한 사례를 신규 데이터세트로 중복 계산하지 않는다. 필요한 그림/표를 아래와 같이 데이터 입수 계획으로만 지정한다.

| 기존 논문(저자/연도/venue) | 추출할 자산 | 권리·크기·한계 |
|---|---|---|
| Ozaki et al. (2015), JIEP 18, 486–494, https://doi.org/10.5104/jiep.18.486 ; https://www.jstage.jst.go.jp/article/jiep/18/7/18_486/_pdf/-char/en | Fig. 12–13 Si-UF와 첫 가열/냉각의 부호 있는 곡률/휨 및 이력 대조 | P; 공개 PDF는 이용 가능하나 수치 CSV·그림 파생자료 배포 라이선스·정확한 추출 점 수 not found. |
| Tsai, Wang, Liu (2021), Materials 14, 3723, https://doi.org/10.3390/ma14133723 | Fig. 10–15의 온도별 공간 형상/국부 곡률 및 가역 대조 | P; MDPI 논문 라이선스 표기 확인 후 그림 파생 이용. 실측 원배열·시간열 not found. |
| Bigl et al. (2017), Materials 10, 1287, https://doi.org/10.3390/ma10111287 | Fig. 3a의 725/400 µm Si, Cu 박막 5 µm의 실측 두께 비교. | P; 10×10 mm 쿠폰 가열 범위 실온–50 °C의 두께 테스트. 원시 냉각/정확한 시간열 not found. 기존 보고서의 두께 반례를 유지. |
| Chen et al. (2022), Materials 15, 1683, https://doi.org/10.3390/ma15051683 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8911451/ | 공개 물성 표 및 공정별 endpoint. 별도 FE 두께 변형 케이스는 synthetic reference | P/I; 원시파일 저자 요청 조건, 공개 덱/복수 실측 두께 냉각 not found. |
| van Dijk et al. (2022), Microelectronics Reliability 135, 114585, https://doi.org/10.1016/j.microrel.2022.114585 | 200 mm Si/EMC 열사이클 및 두께 후보 | A/P; 원자료·접근 가능한 전체 그림·재현 deck·라이선스 not found. |
| Shih et al. (2023), Materials 16, 4291, https://doi.org/10.3390/ma16124291 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10304058/ | 시드 2의 실온 휨 FE/실험 한 점 및 별도의 신뢰성 조건 | P; 보드 압축/열사이클은 자유 패키지 연속 휨 데이터와 다름. 자유 휨 냉각 및 복수 두께 원파일 not found. |

시드 1 Praful & Bailey, Frontiers in Electronics 5(2024 권호, 2025 공개), https://www.frontiersin.org/journals/electronics/articles/10.3389/felec.2024.1515860/full 은 review로서 산업 조건과 측정법·참고문헌을 찾는 색인이다. 독립 원자료 또는 license가 명시된 재현 package가 아니다. 시드 2 PMC 본문은 직접 접근 차단되어 DOI와 선행 보고서의 원문 확인 결과를 구별했다. 이 보고서는 추가로 시드 2의 원자료를 확보했다고 주장하지 않는다.

## 4. 오픈소스 코드 및 공개 FE/수학 기준문제

원칙: 수치 코드의 정답은 해당 방정식·경계조건의 정답이지, 실제 재료·제품의 검증 결과가 아니다. 아래 코드는 실제 설치/실행하지 않았으며 공개 문서/저장소 기준으로 분류했다. 외부 코드와 데이터의 최신 버전/해시 및 라이선스 원문을 도입 전 고정한다.

| ID / 출처 | 얻는 방법·라이선스·규모 | 검증 가능한 항목 | 결함/검증 불가 |
|---|---|---|---|
| O01 pyvisco, Martin & Springer (2022), software project; https://github.com/NatLabRockies/pyvisco ; https://pyvisco.readthedocs.io/en/latest/readme_link.html ; https://pypi.org/project/pyvisco/ | Python 패키지 및 예제, BSD-3-Clause. PyPI/저장소에서 version 및 examples release 파일 선택. 공개 PyPI 2.1.3(2026-06-29); 배포별 바이트, 예제별 행 수 not found. 예제 데이터 재배포 조건 별도 확인. | time-temperature superposition, 주파수/시간 master curve, Prony 계수 및 분기 축소, 예제/ANSYS APDL verification 자료와 단위 비교. | 곡률/적층/경화/구속해제 모델 자체 아님. 동일 재료의 실제 냉각 검증 데이터 없음. 선형 점탄성 가정; 전 경화 범위 외삽 금지. |
| O02 MOOSE, INL; GeneralizedMaxwellModel 공식 릴리스 문서 https://mooseframework.inl.gov/releases/moose/2024-11-11/source/materials/GeneralizedMaxwellModel.html ; https://github.com/idaholab/moose | LGPL-2.1 계열(https://github.com/idaholab/moose/blob/next/LICENSE); 릴리스 2024-11-11의 문서와 테스트. 저장소 전체 크기 및 로컬 환경 실행 시간 not found. | 문서의 gen_maxwell_relax.i 및 gen_maxwell_driving.i 등 한 HEX8 요소 기반 테스트 입력을 사용한 constitutive update/완화 비교. | 실제 wafer geometry/deck 아님. LinearViscoelasticityManager 및 시간 적분 방식을 맞춰야 한다. 물성 입력 이름 creep_viscosity가 실제 어떤 단위의 파라미터인지 버전 코드/문서 확인(완화시간과 Pa·s를 혼동 금지). driving eigenstrain을 자동으로 일반 thermal free strain으로 간주 금지. |
| O03 FEniCS numerical tours, Jérémy Bleyer, 공개 교육 문서 https://comet-fenics.readthedocs.io/en/latest/demo/viscoelasticity/linear_viscoelasticity.html ; https://comet-fenics.readthedocs.io/en/latest/demo/thermoelasticity/thermoelasticity.html | notebook/py 다운로드. 문서 CC BY-SA 4.0 표기; 코드 파일별 license는 배포 원문 확인. 선형 점탄성 예제 직사각형 mesh, 기본 50 time steps, 탄성·완화/creep/recovery 기준. 파일 총크기 not found. | 공개 약형식의 내부상태/시간 적분 및 열-탄성 해석 비교. FEniCSx 후속 예제 https://bleyerj.github.io/comet-fenicsx/tours/nonlinear_problems/linear_viscoelasticity_jax/linear_viscoelasticity_jax.html ; https://bleyerj.github.io/comet-fenicsx/tours/multiphysics/thermoelasticity_weak/thermoelasticity_weak.html . | 두 교육 예제를 연결한 자유 적층판 열사이클 FE reference는 not found. 고정된 측면 등의 원 경계조건을 free wafer로 오독 금지. 실제 silicon/EMC 물성 사용 안 함. |
| O04 eLamX², TU Dresden, Andreas Hauffe 및 개발팀; https://tu-dresden.de/ing/maschinenwesen/ilr/lft/elamx2/elamx?set_language=en ; https://github.com/AndiMb/eLamX2 | Java 도구, GPL-3.0, 공개 v3.0.0(2025-02-15). release별 크기 not found. 논문/venue not found. | 복합재 적층판의 ABD/열·습기 하중 계산을 별도 구현과 교차 검산. | Maxwell 내부상태, 경화 수축 및 웨이퍼 큰 변형 검증용 정답 아님. GPL 코드의 직접 내장과 별도 검증 실행을 구분한다. |
| O05 WebPlotDigitizer, Ankit Rohatgi, https://github.com/automeris-io/WebPlotDigitizer | 공개 프론트엔드 저장소 AGPL-3.0, clone/build 또는 독립 실행 경로 확인. 서비스의 AI Assist 등 전 기능이 오픈소스라는 증거 not found. 전체 소스/릴리스 크기 not found. | 논문 그림의 픽셀-축 캘리브레이션 및 좌표 추출(출처·수동 수정 기록 포함). | 원시 실측을 생성하는 장비 아님. 그림 해상도 및 overlap 오차, 그림과 도구의 별도 라이선스. AGPL 서비스/제품 내장 조건 확인. |

O01의 예제 및 PyPI의 특정 최신 버전은 설치 성공을 의미하지 않는다. 위 오픈소스 라이선스는 각 저장소·공개 페이지에서 확인한 범위이며 파일별 제3자 부품·라이브러리의 완전한 SBOM 및 이용 가능 판정은 not found. 기업 제품에 코드를 직접 합치기보다 별도 reference runner로 먼저 실행하는 방식을 권고한다. MOOSE/pyvisco/FEniCS를 모두 도입하라는 뜻이 아니라 가장 작은 독립 검산 경로를 택한다.

### 4.1 신규 wafer/package FE 공개 덱의 부재

검색 범위에서 실측과 일치하는 완전한 공개 상용 패키지 FE deck(mesh, 좌표, 온도 경로, stage activation, stress-free state, Prony, 구속, solver 버전, 실측 원수치)이 모두 제공되는 사례 not found. iNEMI 프로젝트 및 Chen/Ozaki/Shih 논문의 공개 그림을 이용해 deck을 새로 구성할 수는 있으나, 그것은 original reproducibility package가 아니라 별도의 재구성이다. 근거 https://www.inemi.org/iNEMI/Projects/Completed/Package%20Warpage%20Prediction%20and%20Characterization%20Phase%205 ; https://doi.org/10.3390/ma15051683 ; https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.3390/ma16124291 .

[제안] 아래 §5.4의 유도값을 먼저 코드 검산에 쓰고, 공개 MOOSE 등으로 독립 FE 기준을 새로 작성·고정한다. 실제 제품이 크거나 변형 모드가 saddle/국부 굽힘이면 shell 또는 3D benchmark를 만들되 측정 ROI/경계조건과 맞춘다. FE 결과와 일치하는 것은 numerical verification이고 실측과 일치하는 것만 experimental validation이다.

## 5. 검증 라이브러리로 옮길 축약식과 재현 가능한 기준값

기존 보고서의 CLT–Maxwell 모델을 바꾸지 않고 데이터 관점에서 필요한 입력/출력과 검산식만 정리한다. 확립된 적층판 이론의 근거: A. T. Nettles (1994), NASA RP-1351, https://ntrs.nasa.gov/citations/19950009349 ; S. Timoshenko (1925), JOSA 11, 233–255, https://doi.org/10.1364/JOSA.11.000233 ; 선형 점탄성 코드 참조 https://mooseframework.inl.gov/releases/moose/2024-11-11/source/materials/GeneralizedMaxwellModel.html ; WLF Williams, Landel, Ferry (1955), JACS, https://doi.org/10.1021/ja01619a008 .

### 5.1 공정 직전 입력과 독립성

| 요구되는 입력/상태 | 우선 데이터/획득 경로 | 이 자료에서 확인하지 못한 것 |
|---|---|---|
| 층 순서 및 두께 h_i [m], 좌표/기판 결정방향, 다이 면적/형상 | D02의 스트립 치수, D06 성장 wafer·AlN variant, B04 실험 논문. 실제 공정은 CAD/단면 계측. https://doi.org/10.18434/mds2-4101 ; https://doi.org/10.1088/1361-6641/acb9b6 | TAKT 각 실제 layer thickness 및 tolerance not found |
| 무응력 기준 T_sf,i [K], layer birth, 경화도 및 열이력 T_i(t) [K] | D02 DSC/일정/Stress Bench, D03 경화 동기화. https://doi.org/10.18434/mds2-4101 ; https://doi.org/10.18434/mds2-3702 | curvature=0인 평탄 온도가 각 층의 무응력 온도임을 입증하는 데이터 not found. 실제 제조 전 응력 상태 not found |
| E(T), ν(T), CTE α(T) [Pa,1,K^-1], Prony E_m, τ_m [Pa,s] | 독립 D02 TMA/DIC, D01 rheology, D04 비교 물성; pyvisco로 적합. https://doi.org/10.18434/mds2-4101 ; https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.18434/mds2-4059 ; https://github.com/NatLabRockies/pyvisco | 동일 조성·경화도·lot의 모든 온도별 물성 및 relaxation time window not found |
| 독립 경화수축/수분 이력, 초기 곡률 | D01 DIC/수분/Stress Bench, D02 일정별 CTE·잔류응력. https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.18434/mds2-4101 | 모든 층의 초기 eigenstrain과 Maxwell 분기 초기상태의 독립 계측 not found |
| step 직전/직후 곡률·높이, 지지·중력·measurement side 및 ROI | D02 cantilever, D06 성장 wafer, B04 그림. https://doi.org/10.18434/mds2-4101 ; https://doi.org/10.17863/CAM.91676 ; https://doi.org/10.3390/ma14133723 | 실제 척, 로봇 자세, 최소 clearance 및 반복 측정 not found |

[제안] layer thickness는 매 단계 계측/변경값을 상태에 반영한다. 층 추가/제거와 지지 해제, 건조/경화 후에는 이전의 이력 상태를 재평형하고, 새 층의 무응력 기준은 형성시점을 명시한다. 초기 곡률 하나를 가지고 각 층의 무응력 온도, 초기응력, 경화수축을 동시에 자유 적합하지 않는다. 단일 관측은 여러 응력 분포와 양립하기 때문이다(§5.2 식의 적분). 상태 초기화가 필요한 경우 새로운 specimen ID와 초기 상태의 불확도를 기록한다.

### 5.2 적층판 force/moment balance

z를 기준면에서 위 방향, $\epsilon(z)=\epsilon_0+z\kappa$, 높이장의 부호는 $w_{xx}=-\kappa_x,\ w_{yy}=-\kappa_y$로 고정한다. 완전 접착, 선형화 작은 변형, plane stress, 자유 얇은 판 또는 명시 외력의 가정이다.

$$
\epsilon_i^*(t)=\epsilon_i^{birth}+\int_{\text{thermal path}}\alpha_i(T,q_i)dT
+\epsilon_i^{cure}(q_i)+\epsilon_i^{hyg}+\epsilon_i^p ,
\quad e_i=\epsilon_0+z\kappa-\epsilon_i^*.
$$

$$
A=\sum_i\int_{z_{i-1}}^{z_i}\bar Q_i dz,\quad
B=\sum_i\int z\bar Q_i dz,\quad
D=\sum_i\int z^2\bar Q_i dz ,
$$

$$
N^*=\sum_i\int\bar Q_i\epsilon_i^* dz,\qquad
M^*=\sum_i\int z\bar Q_i\epsilon_i^* dz,\qquad
\begin{bmatrix}A&B\\ B&D\end{bmatrix}
\begin{bmatrix}\epsilon_0\\\kappa\end{bmatrix}
=\begin{bmatrix}N^{ext}+N^*\\ M^{ext}+M^*\end{bmatrix}.
$$

여기서 $\epsilon_0,\epsilon^*,e,q$ 무차원(경화도 q 0–1), $\kappa$ [m^-1], $z,h_i$ [m], $T$ [K], $\alpha$ [K^-1], $\bar Q$ [Pa], $N$ [N/m], $M$ [N], A/B/D 각각 [N/m], [N], [N·m]. 자유 판에서 외부 힘/모멘트 resultant는 0이다. 기준온도나 layer birth가 바뀌면 $\epsilon^*$의 경로 정의도 일관되게 갱신한다. 평탄한 관측이 무응력을 의미하지 않음은 $N,M$이 층응력의 적분값이라는 사실에서 직접 유도된다. 출처 https://ntrs.nasa.gov/citations/19950009349 .

### 5.3 점탄성 완화 및 독립 물성 적합

[확립/관행] 작은 변형 선형 점탄성의 일반화 Maxwell 표현:

$$
\sigma=Q_\infty e+\sum_m s_m,\qquad
\dot s_m+\frac{s_m}{a_T(T)\tau_m}=Q_m\dot e,\qquad
\xi(t)=\int_0^t \frac{du}{a_T(T(u))}.
$$

$s_m$ [Pa], $Q_m,Q_\infty$ [Pa], $\tau_m$ [s], $a_T$ 무차원, $\xi$ [s]. 온도/경화도에 따라 물성이 변화하는 경우 일정 branch 강성 및 열유변학적 단순성 가정의 유효 범위를 별도로 검사한다.

$$
\log_{10}a_T=-\frac{C_1(T-T_{ref})}{C_2+T-T_{ref}},
$$

WLF $C_1$ 무차원, $C_2,T,T_{ref}$ [K], 동일한 기준온도/로그 및 이동방향으로 관리. 독립 DMA의 저장·손실 modulus(선형 영역, $\omega$ [rad/s]):

$$
E'(\omega)=E_\infty+\sum_m E_m\frac{(\omega\tau_m)^2}{1+(\omega\tau_m)^2},\qquad
E''(\omega)=\sum_m E_m\frac{\omega\tau_m}{1+(\omega\tau_m)^2}.
$$

$E',E'',E_\infty,E_m$ [Pa], $\omega=2\pi f$ ($f$ [Hz]). 이 식을 DMA/Rheology에 적합하고, 곡률은 그 후의 검증값으로 사용한다. shear와 tensile 데이터를 같은 modulus로 사용할 때에는 재료 isotropy와 Poisson/체적 거동 및 측정 주파수 차이를 확인한다. D01/D02/D03의 물성은 서로 다른 수지임을 유의한다. 출처 https://doi.org/10.1021/ja01619a008 ; https://pyvisco.readthedocs.io/en/latest/readme_link.html ; https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.18434/mds2-4101 ; https://doi.org/10.18434/mds2-3702 .

[제안/유도] 일정 강성·환산시간 선형 변형률 스텝에서

$$
x_m=\frac{\Delta\xi}{\tau_m},\quad r_m=e^{-x_m},\quad
b_m=\frac{1-r_m}{x_m},\quad
s_m^{n+1}=r_m s_m^n+b_m Q_m(e^{n+1}-e^n).
$$

$x_m,r_m,b_m$ 무차원. $x_m\to0$에서 $b_m\to1$. 이 관계를 각 적분점의 ABD 평형에 넣고 $\epsilon_0,\kappa$ 해를 구한 후 내부 상태를 갱신한다. 일정 경화와 강성, ramp가 환산시간에 대해 선형인 조건에 한정된 적분 유도다. 온도 구배/경화 변화가 크면 substep/별도 constitutive update. 수치 구현을 외부 MOOSE/pyvisco/FEniCS constitutive 예제와 검산. 근거 https://mooseframework.inl.gov/releases/moose/2024-11-11/source/materials/GeneralizedMaxwellModel.html ; https://comet-fenics.readthedocs.io/en/latest/demo/viscoelasticity/linear_viscoelasticity.html .

[조건부] E_m, τ_m 전체 시간대의 독립 계측을 곡률 하나로 얻을 수 없다. 시편별 온도 이력이 없으면 Prony coefficient 추정에 사용하지 않는다. D04의 분광 주파수의 modulus를 공정 시간의 평형값으로 변환할 관계가 검증되지 않으면 out-of-domain 표시한다. D02에 필요한 동일 경화도별 전체 시간-온도 shift 계수 실측: not found.

### 5.4 독립 해석식으로 생성하는 synthetic benchmark (실험 아님)

[제안] 아래 수치는 특정 반도체 재료의 값이 아니라 공개 이론에서 유도한 검산 입력/정답이다. 공통 커널의 단위·레이어 순서·부호·두께·snapshot 상태 오류를 식별하기 위한 작은 기준문제다. 수치 코드는 아직 실행하지 않았다.

**S01: 같은 이축 탄성률의 이중층, 무구속.** h_s=h_f=100 µm, E/(1-ν) 동일, 상층 CTE가 하층보다 10 ppm/K 크며 ΔT=100 K, 초기 무응력. 두께가 서로 다른 경우에도 같은 이축 탄성률을 유지한다. 힘·모멘트 적분으로

$$
\kappa=\frac{6h_sh_f}{(h_s+h_f)^3}(\epsilon_f^*-\epsilon_s^*),\quad
\epsilon_f^*-\epsilon_s^*=10^{-5}\times100=0.001.
$$

h_s,h_f [m], $\kappa$ [m^-1]. 동일 온도로 복귀, 비가역 항 없음이면 $\kappa=0$. 작은 기울기의 원호 현 길이 L [m]에서 중앙–끝단 높이 차 크기 $|\kappa|L^2/8$ [m].

| 케이스 | 입력 | 유도 정답 |
|---|---|---|
| S01a | 100/100 µm, +100 K | +7.5 m^-1; L=2 mm일 때 3.75 µm |
| S01b | 100/200 µm, +100 K (나머지 동일) | +4.444444… m^-1; L=2 mm일 때 약 2.222 µm |
| S01c | 층 순서 반전, S01a와 같은 조건 | −7.5 m^-1 |
| S01d | 온도 복귀, 완전 탄성 | 0 m^-1 (무응력 시작 가정) |

근거/유도 https://ntrs.nasa.gov/citations/19950009349 ; https://doi.org/10.1364/JOSA.11.000233 . 실제 wafer 측정 정답이 아니며 한 방향 현 높이를 패키지 전체 PV warp로 바꾸지 않는다.

**S02: 고정 변형률 완화의 단일 branch.** 교육용 점탄성 예제 계수 E∞=70 GPa, E1=20 GPa, η1=1 GPa·s(https://comet-fenics.readthedocs.io/en/latest/demo/viscoelasticity/linear_viscoelasticity.html )를 스칼라 1D 모형의 입력으로 선택하고 ε=0.001 계단 하중을 부여한다. τ=η1/E1=0.05 s. 유도한 $\sigma(t)=[70+20\exp(-t/0.05)]$ MPa. 따라서 σ(0+)=90 MPa, σ(0.05 s)≈77.3576 MPa, σ(∞)=70 MPa. 실제 예제의 공간 경계조건·plane stress의 모든 출력과 같다는 뜻은 아니다. 시간 단위와 상태 보존 테스트용 별도 1D 정답이다.

**S03: 온도·형성 이력 보존.** S01에 독립 측정 또는 synthetic으로 명시한 Maxwell branch/고유변형률을 한 층에만 넣고 heat/hold/cool, 중간 snapshot 후 continue를 계산한다. snapshot은 $\kappa,T$만이 아니라 적분점 $s_m,e_{old},q,\epsilon^*$, 환산시간, 층 활성 상태, 구속 및 solver 버전까지 저장한다. 같은 스텝 분할/입력에서 연속 실행과 재개 실행의 일치, force/moment residual 및 timestep 수렴을 검증한다. 수치 정답 덱은 새로 만들어야 하며 공개 검증 완료 S03: not found. 근거 https://mooseframework.inl.gov/releases/moose/2024-11-11/source/materials/GeneralizedMaxwellModel.html ; https://ntrs.nasa.gov/citations/19950009349 .

## 6. 실험 데이터 적합·숨긴 냉각·두께 시험 계약

### 6.1 다운로드 및 데이터 관리 (제안)

1. 먼저 D02의 6개 작은 CSV 및 README, 독립 DSC/TMA/DIC processed data를 가져온다. D01 곡률·rheology 및 README도 별도로 등록한다. 다운로드 경로는 §1에서 명시했으며 라이선스 원문, DOI·version·SHA-256, 다운로드 시각, 원본 파일 byte size를 manifest에 포함한다.
2. 실제 해시 확인 및 중복 제거. 파일 행과 specimen ID 매핑, 측정법, 온도/시간 단위, ROI, 경계, 초기값, 경화 및 수분 조건을 기록한다. raw, processed, derived, simulated, digitized를 구분한다. 시간축 없음/열전대 온도 없음/부호 불명은 결측 플래그로 남긴다. 원본의 누락 값을 0으로 채우지 않는다.
3. 논문 그림은 공개 원본의 그림/축/단위를 확인한 뒤 WebPlotDigitizer 등으로 추출한다. 독립 두 번 축 캘리브레이션, 곡선 겹침, line width, 픽셀 해상도 및 읽기 불확도를 기록한다. 냉각과 가열이 겹친 부분을 같은 점으로 이중 집계하지 않는다. 원 그림과 변환 코드의 이용 허락을 분리한다.
4. 같은 specimen/cycle/lot의 점을 무작위 행 분할하지 않는다. 열사이클 시간 순서, 일정, 두께 또는 lot 전체를 숨기는 split을 만든다. D02 중복 SHA-256 파일을 서로 다른 split에 넣지 않는다. 외부 실측에 적합된 파라미터를 데이터세트 출처와 연결한다.
5. 모델 파일 및 test manifest, 허용치와 구속 조건을 결과 열람 전에 동결한다. 온도만 보고 응력 초기화하는 baseline과 상태보존 모델의 차이를 검증한다.

실행 기준 출처: https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-4101.json ; https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-3698.json ; https://github.com/automeris-io/WebPlotDigitizer ; https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results .

권고 데이터 스키마(설계 제안): source_doi, source_url, license_url, version, artifact_sha256, specimen_id, lot_id, material_id, cure_schedule, geometry_id, boundary_id, instrument_id, measured_quantity, value, unit, uncertainty, t_s, T_K, cycle_id, branch, layer_stack_id, roi_id, sign_convention, source_kind, independent_of, split, model_version. 각 step의 초기/종료 상태 및 실제 시간 로그를 별도 보존한다. 계측된 stress와 곡률 파생 stress를 서로 다른 measured_quantity로 구분한다.

### 6.2 무엇으로 적합하고 무엇을 가릴 것인가

| 검증 계획 ID | train/calibration | 숨긴 시험 | 실제 가능한 범위 및 데이터 출처 |
|---|---|---|---|
| V01 독립 재료 | D02 DSC 5개 ramp 중 사전에 정한 일부 ramp; TMA/DIC; D01 OWCh의 적합용 subset을 해당 재료에만 적용 | 같은 재료의 남긴 ramp/주파수/온도/hold; modulus 또는 conversion 결과 | q 및 α, Prony 파이프라인. 자료마다 서로 다른 재료. 정확한 split은 파일 실측 구조 확인 후 고정. https://doi.org/10.18434/mds2-4101 ; https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.18434/mds2-3702 |
| V02 경화 이력·냉각 | D02 일정 A의 첫 40→70 °C 가열 데이터(실제 시간열/구간 존재 확인 후), 독립 A TMA/DSC 고정 | A 최초 냉각, 이후 9개 사이클 전체 및 마지막 30 °C endpoint; B/C 일정 전체 응답(경화/온도 입력만 변경) | 동일 곡률에서 파생된 CTE/응력을 독립 train으로 쓰지 않음. 110 °C 조건화 기록 및 초기상태 확보가 전제. https://doi.org/10.18434/mds2-4101 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=961676 |
| V03 환경 이력 | D01 독립 rheology/DSC/DIC/수분 실측, conditioned 일부 가열 | 다른 condition의 온도 경로·잔류곡률. 시편 대응 확인 후 | 다른 condition의 초기 moisture를 입력하지 못하면 수분 영향 검증은 보류. https://doi.org/10.18434/mds2-3698 |
| V04 성장 두께 | D06 A13의 성장 자료 일부/독립 실험 설정 | B13 전체 성장 curve 및 room-temperature bow | 두께+성장 이력 변화; 순수 두께 외삽이 아님. https://doi.org/10.17863/CAM.91676 ; https://doi.org/10.1088/1361-6641/acb9b6 |
| V05 순수 실측 두께 후보 | Bigl 725 µm wafer heating | 400 µm 기판의 전체 가열 curve, Ozaki 냉각은 다른 case ID | 실측 두께 반례에 유용하지만 냉각과 같은 재료/시편 검증을 한 세트로 합치지 않는다. https://doi.org/10.3390/ma10111287 ; https://doi.org/10.5104/jiep.18.486 |
| V06 패키지 전이 | 동일 패키지의 독립 물성·첫 가열/초기 측정 | 같은 패키지 냉각, 동일 배합의 실측 두께 variant, 다른 지지/온도 이력 | Ozaki/Tsai 그림, van Dijk 후보. fully paired public raw dataset not found. https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.3390/ma14133723 ; https://doi.org/10.1016/j.microrel.2022.114585 |
| V07 FE 및 clearance | S01–S03 및 별도 FE reference deck | nonlinear/contact/large deflection 및 실제 handling poses | 제품 공차 및 실측 gap 필요. 공개 실제 handler의 안전 여유 검증 not found. https://mooseframework.inl.gov/releases/moose/2024-11-11/source/materials/GeneralizedMaxwellModel.html ; https://www.frontiersin.org/journals/electronics/articles/10.3389/felec.2024.1515860/full |

D02의 B/C 입력 경화 일정과 독립 물성 사용은 허용하되, B/C의 곡률·응력 endpoint를 모델 튜닝에 사용하면 경화 이력 holdout은 폐기하고 새 테스트를 동결해야 한다. D02의 파일 숫자와 결과를 새 표에 적었다는 이유로 fit이 수행된 것은 아니다. 이 보고서 작성 중 실제 적합/숨긴 예측 수행: not found(미실행).

### 6.3 목적함수, 지표, 기각 기준

[제안] 가열 데이터 H와 독립 물성 제한 $\Omega$를 이용한 최소 목적함수:

$$
\hat\theta=\arg\min_{\theta\in\Omega}
\frac{1}{n_H}\sum_{j\in H}\frac{(\hat\kappa_j-\kappa_j^{obs})^2}{u_{\kappa,j}^2}
+\lambda\sum_p\left(\frac{\theta_p-\theta_p^{ind}}{u_{\theta,p}}\right)^2 .
$$

$n_H$는 유효 가열 관측점 수, $\kappa$와 표준불확도 $u_\kappa$ [m^-1], $\theta_p^{ind}$ 독립 물성값 및 $u_{\theta,p}$ 동일 단위, $\lambda$ 무차원. 불확도 0이나 미확인 값을 가중치 분모로 사용 금지. 공분산/시간 상관성을 추정할 수 있으면 가중치를 조정한다. 제안식이며 논문에서 제공한 성능 보증식은 아니다. 데이터 독립성 근거 https://doi.org/10.18434/mds2-4101 ; 물성 적합 참고 https://pyvisco.readthedocs.io/en/latest/readme_link.html .

$$
RMSE_\kappa=\sqrt{\frac{1}{n}\sum_{j=1}^n(\hat\kappa_j-\kappa_j)^2},\quad
H(T)=\kappa_{cool}(T)-\kappa_{heat}(T),\quad
A_H=\int_{T_{lo}}^{T_{hi}}|H(T)|dT .
$$

$n$은 숨긴 유효 관측점 수(같은 ROI/성분 및 branch), RMSE와 H [m^-1], $A_H$ [K/m]. 공통 온도범위, 대응 cycle/시편만 사용하며 시간경로를 무시하고 여러 cycle을 합치지 않는다. 잔류 곡률 변화:

$$
\Delta\kappa_{res}=\kappa(T_0,t_{after})-\kappa(T_0,t_{before})
$$

동일 제품·측정면·ROI·구속·온도·대기시간 정의의 값 [m^-1]. 상대오차는 $|\hat y-y|/|y|$ (y의 측정 불확도를 넘는 절댓값이 분모인 경우만). 허용치와 측정 분해능은 구분한다.

| 기각 기준 | 판정 방식(제안) | 근거/미확인 |
|---|---|---|
| 곡률 부호·역전 | $|\kappa_{obs}|>u_{obs}$인 중요 구간에 대해 predicted sign 반대 또는 sign crossing의 존재/순서 오류면 기각 또는 보류. 실제 허용온도 오차는 사전 정의 | Ozaki/Tsai의 히스테리시스/역전 사례 https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.3390/ma14133723 |
| 냉각/히스테리시스 | 냉각 RMSE, 잔류값, 루프 크기 및 부호를 함께 확인. 가역 대조군에 허위 loop 또는 비가역 시편에 loop 소실이면 해당 범위 불합격 | https://doi.org/10.18434/mds2-4101 ; https://doi.org/10.3390/ma14133723 |
| 두께/형상 외삽 | 동일 재료 coefficient를 고정하고 실제 두께만 대입하는 시험과 성장/경화 변화 입력 시험을 분리. 관측된 부호/순서/크기 허용치 위반 시 범위 확대 금지 | https://doi.org/10.3390/ma10111287 ; https://doi.org/10.17863/CAM.91676 |
| 초기 상태 | pre-step measured κ/height 및 thermal/mechanical histories 없는 시편의 전체 state validation을 보류. 여러 초기응력이 같은 κ에 대응 | https://ntrs.nasa.gov/citations/19950009349 ; https://doi.org/10.18434/mds2-4101 |
| 취급 안전 | 실제 척/카세트/로봇 geometry로 gap map을 계산. 불확도 보수 경계 이하의 예측은 승인 금지; 관측 위험을 안전으로 분류한 경우 기각 | https://www.frontiersin.org/journals/electronics/articles/10.3389/felec.2024.1515860/full ; https://doi.org/10.1016/j.microrel.2022.114641 . 실제 설비 허용 간격 not found |

handling clearance 정의(제안):
$$
g_{min}=\min_{x\in\mathcal R,\ s\in\mathcal P}g(x,s),\quad
g_{lower}=\widehat g_{min}-U_g,\quad
f_{false\ safe}=\frac{\#\{\mathrm{predicted\ safe,\ observed\ unsafe}\}}{\#\{\mathrm{observed\ unsafe}\}}.
$$
$x$는 제품/설비 접촉 가능 위치, s는 실제 자세, $\mathcal R$은 영역, $\mathcal P$는 평가 자세 집합, g, g_min, g_lower, U_g [m]은 간격 및 불확도 경계. 승인된 설비 최소 요구 간격 g_req [m]에 대해 $g_{lower}\ge g_{req}$일 때만 안전 분류를 검토한다. 실제 위험 시험 수 0이면 false-safe 분모가 0이므로 평가 not found이지 오류율 0이 아니다. 실제 한계는 공차, 지그, 로봇 운동, 제품 변형/자세에서 받아와야 한다. 문헌상의 warp 경험칙을 실제 handling gap으로 대체 금지.

## 7. 라이브러리 구축 판정: 자산 등록과 검증 승격을 분리

[제안] 내부 기록에서 R/D/S/P의 자산 등급과 PASS/FAIL/NOT_EVALUATED/OUT_OF_DOMAIN를 독립 필드로 둔다. R은 공개 배포 원본이 있음이라는 뜻이지 품질 합격이 아니다. 예상 데이터 volume이 크면 먼저 checksum 및 CSV/README만 사용하고, 시편 대응과 불확도를 확인한 후 필요한 DIC 이미지 다운로드를 요청한다. D02 전체 82.88 GB라는 수치는 압축·다양한 계측 자료를 포함한 메타데이터 합계이므로 원활한 로컬 사용을 보장하지 않는다(https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-4101.json).

| 우선순위 | 자산 등록 | 첫 판정 | 현재 상태 |
|---|---|---|---|
| P0 | D02 6개 CSV, README, DSC/DIC/TMA 사전, checksum/독립성 | 해시 중복 제거, 동일 재료 일정 A 가열 train / A 냉각 및 B/C holdout | 배포 메타데이터 확인; 다운로드·열/행·적합 미실행 |
| P0 | O01/O02 및 S01/S02 | 독립 물성 적합 파이프라인, 단위/부호/완화/레이어 두께 정답 | 공개 코드·문서 확인, 설치·실행 not found |
| P1 | D01 EW8002 | conditioned/unconditioned 데이터, ramp/hold/cool rheology, 수분 교란 분리 | 파일 목록 확인, 원자료 수치 검사 미완 |
| P1 | D06 + B04 Bigl/Ozaki | 두께 외삽, 성장 history와 냉각 경로 구별 | 공개 자료 및 그림 확인; 곡선 디지털화 not found |
| P2 | D03/D04/D05 | 경화·BLS·DMA/TMA 변환 및 독립 검증 | 물성 자산 후보, 동일 재료/이력의 모델 변수 매핑 미완 |
| P2 | B01/B02/B03 | 산업 접근 요청 및 공개 benchmark 방식 재현 | 전체 원자료 및 상용 package deck not found |
| P3 | 실제 TAKT specimen·설비 도면·센서·공정 기록 | 패키지 전이와 clearance 판정 | 사용자 실측 not found |

근거 URL은 각 ID의 상세 항목 및 다음 최종 표를 따른다. 권고 우선순위는 가용성·검증 독립성에 근거하여 이번 조사자가 정한 것이며 확정 개발 일정은 아니다. 구현 완료/성능 점수/실험 합격 주장 없음.

**종합 결론:** 이론 채택보다 중요한 현재 병목은 동일 재료의 독립 계수와 초기 상태, 부호·시간이 있는 관측량, 실제 두께 및 handling gap의 동시 확보이다. NIST 2026 TM01의 공개 일정별 자료는 2025 EW8002와 별개의 중요한 진전이다. 하지만 기존 NIST 경로에 같은 물리 계측이 다른 이름으로 들어 있다는 것을 확인했으므로 데이터 수를 과대 계상해서는 안 된다. 광학 곡률을 입력으로 역산한 CTE/응력을 다시 곡률 독립 검증이라고 부르지 않는다. 공통 물리 엔진은 stateful CLT–Maxwell 커널의 수학 검산, 독립 물성 추정, 숨긴 냉각, 실측 두께, 실제 설비 여유를 서로 다른 판정 칸으로 관리하는 것이 적합하다. 이 보고서의 신규 공개 원시파일의 행 단위 검증 및 FE/적합 실행은 미완이며, 독립 실험 전체 합격은 not found.

## 8. 최종 권고 → 우리 사례에서 바뀌는 점 → 출처

| 우리 사례에서 바뀌는 점 | 출처 URL |
|---|---|
| A/B/C 경화 이력 및 냉각 데이터를 첫 실험 검증 후보로 등록하고 동일 SHA-256의 CTE·응력 사본을 deduplicate | https://doi.org/10.18434/mds2-4101 ; https://github.com/usnistgov/CHIPS-AWACKSM-data/blob/nist-pages/web/data_dicts/mds2-4101.json ; https://doi.org/10.1109/ECTC51846.2026.00275 |
| 독립 TMA/DIC/DSC와 곡률에서 역산한 물성을 구분하고 EW8002/TM01/SF5021을 다른 material ID로 관리 | https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.18434/mds2-3702 ; https://doi.org/10.18434/mds2-4101 ; https://doi.org/10.18434/mds2-4059 ; https://doi.org/10.18434/mds2-3725 |
| 전공정 성장응력 및 두께 변화 실측을 추가하되 성장/경화 이력과 순수 형상 두께 전이를 별도 검증 | https://doi.org/10.17863/CAM.91676 ; https://doi.org/10.1088/1361-6641/acb9b6 ; https://doi.org/10.3390/ma10111287 |
| 가열 데이터 또는 보충자료가 공개되어도 냉각·초기 절대곡률·상용 이용 권리를 별도 확인 | https://doi.org/10.1021/acsami.4c03166 ; https://doi.org/10.1021/acsami.4c03166.s002 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0000652675 |
| pyvisco로 독립 완화계수 적합 검산, MOOSE/FEniCS/eLamX²로 구성식·ABD 검산; 실제 FE validation과 분리 | https://github.com/NatLabRockies/pyvisco ; https://mooseframework.inl.gov/releases/moose/2024-11-11/source/materials/GeneralizedMaxwellModel.html ; https://comet-fenics.readthedocs.io/en/latest/demo/viscoelasticity/linear_viscoelasticity.html ; https://github.com/AndiMb/eLamX2 ; https://ntrs.nasa.gov/citations/19950009349 |
| iNEMI 15,000점은 접근 요청으로만 등록, ECTC 문제와 AM Bench의 운영 방식은 참고하되 공개 wafer 정답으로 집계하지 않음 | https://www.inemi.org/iNEMI/News/INEMI%20Warpage%20Characterization%20Project%20Accumulates%20Warpage%20Data%20to%20Assist%20Manufacturers%20in%20the%20Desig.aspx ; https://ectc.net/authors/files/75ECTC2025_StudentsCompetition_Ch1.pdf ; https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results |
| 그림 추출/원시 계측을 구별하고 냉각, 두께, 부호, hysteresis, clearance 각각의 실패를 기각으로 기록 | https://github.com/automeris-io/WebPlotDigitizer ; https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.3390/ma14133723 ; https://doi.org/10.3390/ma10111287 ; https://www.frontiersin.org/journals/electronics/articles/10.3389/felec.2024.1515860/full |
| 데이터와 코드의 라이선스·버전·원본 해시 고정, 상용 제품 통합 전 권리 별도 심사 | https://www.nist.gov/open/license ; https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc/4.0/ ; https://github.com/idaholab/moose/blob/next/LICENSE ; https://github.com/AndiMb/eLamX2 |
