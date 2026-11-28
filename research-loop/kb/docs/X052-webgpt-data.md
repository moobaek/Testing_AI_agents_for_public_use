---
id: X052-webgpt-data
question_id: X052
domain: environment-energy
source: webgpt-data
title: 재이용수 오염 축적과 막 성능
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #29 — 재이용률을 높여도 오염물 축적이나 막 성능 저하가 발생할 수 있어 물 수지와 품질을 함께 계산해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X052 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 용수 재이용 루프의 재현 가능한 근거: 공개 실험 데이터, 기준 모델, 산업 장부 및 검증용 사례

조사 기준일: 2026-11-28. 목적은 물 재이용 모델의 설계 일반론을 반복하는 것이 아니라, TAKT의 공장 유틸리티와 공통 물리 엔진에 사용할 수 있는 외부 시험자료의 출처·접근권·크기·검증 능력·한계를 확정하는 것이다.

기존 보고서 확인: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X052/webgpt.md (master, 읽은 blob SHA 28ff6ecdc4decb0056e8e95fd2a476424d67c76e). 기존 보고서는 Lee 등의 UF/RO 파일럿, Kim 등의 spike 실험, Lee 등의 막 재생, PUB/SEMI 지침, TMAH 벤치 및 생활하수 CCRO 표를 이미 다룬다. 본 보고서는 이들을 직접 재현에 필요한 접근성 확인용으로만 인용하고, 별도의 원자료 저장소, 독립 계수 시험, 동적 운전 실험, 후단 농축수 처리 실험, 오픈소스 및 산업 계량 자료를 우선한다.

조사 방법 및 한계: 일반 웹 검색으로 DOI, 공식 저장소, 코드 문서, 공개 정부 자료 및 산업 공시를 교차 확인했다. 원자료 다운로드 링크 또는 파일 목록의 존재를 확인한 것과, 파일을 실제로 내려받아 실행·검증한 것은 다르다. 이번에는 ZIP/XLS/CSV 바이너리의 내부 행과 해시를 검증하거나 외부 솔버를 실행하지 않았다. RSC 보충 PDF 및 Chandler 예산 PDF는 텍스트 표를 확인했고 페이지 스크린샷 호출은 캐시 오류로 실패했다. ScienceDirect 일부 논문은 403 또는 캐시 오류, OSF는 본문 파싱 불가, PMC/MDPI 일부는 접근 제한이 발생하여 출판사 색인, 공개 데이터 논문 및 기관 페이지로 교차 확인했다. 관찰하지 못한 원시 데이터, 실제 재현 결과, 라이선스 세부 조건은 not found로 표시한다. 실제 팹의 POU 수질 허용치, 수요 시간열, 폐수처리 용량 및 단가는 제공되지 않았다고 가정한다.

판정 구분: [확립] 보존법칙·정의·공개된 사실; [실측] 특정 장치·실험 조건의 측정; [관행] 설계·계측 및 검증 절차; [조건부] 모델 선택, 외삽 또는 일반화의 불확실성; [사례] 기업·운영기관 자체 보고; [제안] 본 연구의 시험·데이터 설계, 미실행. 공개 접근 가능과 자유로운 상업적 재배포를 구별한다. URL은 각 항목에 전문으로 적는다.

## 0. 결론 — 데이터 접근성과 물리적 직접성을 독립적으로 평가

지금 당장 구축할 수 있는 것은 **여러 층의 부분 검증 벤치마크**다. 완전한 반도체 팹의 디지털 트윈 검증을 주장할 수는 없다.

- 가장 먼저 받을 동적 원자료: Villez 등(2020)의 DOE/ORNL CCRO 계측 패키지 350.63 MB, CC BY 4.0, 7개 ZIP. 정상제어·개루프·ESC·MPC·Bayesian optimization 및 공통 메타데이터가 분리돼 있다. https://data.openei.org/submissions/6474
- 가장 작은 동적 실험 입구: Sitterley, Jenne, Binger(2025)의 NREL 파동 압력 RO 실험, 17.72 MB, CC BY 4.0. 정상·램프·사인·실제 파동 형태 모사 입력의 CSV가 있다. https://mhkdr.openei.org/submissions/649
- 개별 막 계수의 독립 시험: Armstrong, Vickers, Coronell(2022)의 두 상용막과 NaCl, As(III), As(V), B 실험, Excel 원자료/분석자료 및 R 의사코드. https://doi.org/10.1016/j.dib.2022.108538 ; https://osf.io/pu5aj/
- 오픈소스 계산 기준: WaterTAP의 RO 0D/1D, 압력·에너지·비용; EPANET/MSX의 배관·탱크·다종 수질 전달; PHREEQC의 수용액 화학 및 침전 가능성. 이들은 코드 검증에 유용하되 실제 반도체 오염물의 보정 없이 정확도를 보증하지 않는다. https://github.com/watertap-org/watertap ; https://www.epa.gov/water-research/epanet ; https://github.com/USEPA/EPANETMSX ; https://www.usgs.gov/software/phreeqc-version-3
- 실제 반도체 농축수의 외부 처리 제약을 새로 보여 주는 사례: Gibson 등(2026)의 실제 재이용 RO 농축수에 대한 생물학적 영양염 제거 저해 연구 및 공개 보충 PDF. https://doi.org/10.1039/D5EW00501A ; https://www.rsc.org/suppdata/d5/ew/d5ew00501a/d5ew00501a1.pdf
- 산업 경계: Chandler의 Intel 농축수 재이용 시설 예산·실적 및 대만 과학단지 방류수 CSV 등은 공장 외부의 규모와 경계 확인에 쓸 수 있다. https://www.chandleraz.gov/sites/default/files/2021-22_Adopted_Budget_Book.pdf ; https://data.gov.tw/en/datasets/7529

**not found:** 동일 팹·동일 시간축에서 레시피별 수요, 신수·회수수·농축수, TMAH/요소/B/PFAS/금속 등 종별 유입·투과·농축 농도, 막의 식별 및 열화·세정, 수질 승인 시각, 전력과 비용까지 공개 다운로드 가능한 종합 원시 데이터. 또한 위 데이터를 사용한 실제 TAKT 실행 결과, 표준화된 팹 물 재이용 대회 정답 파일 및 공인 합격 오차는 not found.

## 1. 데이터 레지스트리와 재사용 자격

각 자료에 세 가지 독립 속성을 붙인다. A(접근): 파일 직접 공개 / 표·그림 공개 / 요청 전용 / not found. T(전이): 반도체 동일 목적 / 막 단위 부분 전이 / 배관 또는 화학 모형 / 외부 집계. V(검증): 측정 검증 / 다른 솔버 교차 검증 / 합성 불변식 / 참고 규모. 이 등급은 본 보고서의 제안이며 출판사의 품질 등급이 아니다.

### 1.1 실제 파일 또는 실행 예제가 있는 핵심 목록

| ID | 자료·저자/기관·연도 | 취득 방법 / 크기 | 라이선스 / 사용 가능성 | 검증 대상 및 알려진 결함·한계 |
|---|---|---|---|---|
| A01 | Villez 등, ORNL·NAWI, 2020, OEDI DOI 10.7481/1963162 | https://data.openei.org/submissions/6474 의 7 ZIP, 총 350.63 MB | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ | CCRO 동적 계측·제어. 실험별 열·시각·유량계 경계 확인 필요. 팹의 TMAH/요소/PFAS 데이터 아님. 정확한 행 수·누락·동일 사건 중복 not found |
| A02 | Sitterley, Jenne, Binger, NREL 2025, MHKDR | https://mhkdr.openei.org/submissions/649, 17.72 MB/7 자원 | CC BY 4.0 | 변동 압력/유량에 대한 RO 응답, 정상 및 동적 비교. 시작·정지·실험 사이 구간이 제거됨. 해수용 장치이며 장기 파울링·팹 수질 검증 불가 |
| A03 | Armstrong, Vickers, Coronell, Data in Brief 44 (2022) 108538 | https://osf.io/pu5aj/ Excel 1개, 논문 설명 기준 10 시트, 2종 막×2 반복×8 압력 조건의 구조; 바이트 크기 not found | 논문 CC BY-NC-ND 4.0; OSF 원자료 자체 라이선스 not found | 막 투과계수, 농도분극 가정오차, 붕소/비소/NaCl의 농도 비교. 실험실 횡류 조건. 독립 막 장기 운전이나 복합 반도체 폐수 아님. https://pmc.ncbi.nlm.nih.gov/articles/PMC9436753/ |
| A04 | Abdelmoez, Elbadawe, Abdelgawad, Mendeley Data v1 (2026) | https://data.mendeley.com/datasets/jvg8bnfz9f/1, 파일 목록 페이지, 개수/용량/행 수 not found | CC BY 4.0 | 해수 전처리의 SDI, 탁도, 염·경도 측정; SDI 개선과 염 제거의 구별. RO 막 장기 열화나 투과수·농축수 전량 수지 not found |
| A05 | Sim, Mauter, NAWI/OEDI 2020 | https://data.openei.org/submissions/6464, XLSX 30.51 kB + DOCX 48.83 kB, 79.34 kB | CC BY 4.0 | 미국 음용 재이용 시스템의 공정열차·용량·원수 유형. 2020년 시점, 계획/실증/운영 혼재, 약품 종류·투여량이 누락될 수 있음. 실측 연속 시계열 아님 |
| A06 | 대만 중부·남부 과학단지 환경 관리 기관 | https://data.gov.tw/en/datasets/41343 ; https://data.gov.tw/en/datasets/7529, CSV 링크, 크기/행 수 not found | Taiwan Open Government Data License 1.0, https://data.gov.tw/license | 공단 집합 방류수질. 팹별 원수/막/회수수의 내부 값 아님; 제공 시점·항목 확인 필요 |
| A07 | 대만 산업단지 관리국 방류수질 자료 | https://data.gov.tw/en/datasets/22371, CSV, 행 수 not found | 동일 정부 개방 라이선스 | 수온·pH·전도도 등 외부 경계. 카탈로그 설명의 41 처리장/34 연속계측은 자료 설명 당시 관리 범위이지 모든 CSV 행의 보장 아님 |
| A08 | US EPA ECHO ICIS-NPDES DMR | https://echo.epa.gov/tools/data-downloads ; 연도별 ZIP FY2024 약 612 MB, FY2025 약 565 MB(페이지 당시 표시) | 공개 정부 자료, 개별 재배포 권리/제3자 자료 조건은 not found | 허가 배출점별 보고 농도·부하·유량 등 해당 보고 항목. 업종/허가/배출점 연결 필요. 내부 막 성능·일일 공정수요를 대신하지 못함. 파일은 갱신됨 |
| A09 | EPA Seth 등 2016, 네트워크 오염원 식별 연구의 계산 패키지 | https://catalog.data.gov/dataset/dataset-for-testing-contamination-source-identification-methods-for-water-distribution-net ; https://pasteur.epa.gov/uploads/149/Dataset_A-pg4z_TestSourceInversion_Haxton_20160728.zip ; 1 ZIP, 크기 not found | https://pasteur.epa.gov/license/sciencehub-license.html (카탈로그 명시; 전문 세부권리는 별도 확인) | 센서·시간창·관측오차에 따른 수질 경보 재현; 합성 네트워크 결과이지 RO의 실측 제거율 아님 |

A01~A09의 바이트 값은 저장소 표시값이며 압축 해제 크기 또는 독립 표본 수가 아니다. 데이터 보존과 재배포에 필요한 라이선스 및 해시를 실제 다운로드 단계에서 확인해야 한다. 논문에서 보고된 수치가 공개되어 있다는 사실은 원본 표 전체의 재배포 허락과 별개다.

## 2. 우선 도입할 원자료: 측정된 동적 거동

### 2.1 A01 — NAWI CCRO 센서·액추에이터 원자료

정식 인용: Kris Villez, Dhrubajit Chowdhury, Alexander Melin, Tazhi Cath, Tani Cath, Aurora Waclawski, Mandy Hering, Derek Weix, Junho Lee, Molly Klanderman (2020), Oak Ridge National Laboratory, Open Energy Data Initiative, NAWI Seedling Project: Foundational Control Methods for Water Treatment Systems - Online Actuator and Sensor Data. DOI https://doi.org/10.7481/1963162 ; 원본 https://data.openei.org/submissions/6474. 저장소는 2023년 제출 및 2025년 갱신을 표시하며, 인용 연도는 저장소 권고의 2020년을 사용한다.

[확립: 파일 목록] 저장소에 표시된 자원은 다음과 같다. 메타데이터부터 받고, 본 파일의 README를 따라 단위를 확인한다. 모든 크기 및 목적의 출처: https://data.openei.org/submissions/6474.

| 파일 | 표시 크기 | 내용 | 우리 시험에서 사용할 부분 |
|---|---:|---|---|
| Global Meta Data.zip | 7.49 MB | 공통 장치/계측 메타데이터 | 배관·채널·단위·모드 매핑 |
| Dataset 1 Conventional Operation.zip | 467.03 kB | 기존 피드백 제어 운전 | 작은 최초 기준 시험 |
| Dataset 2 Open Loop Experiments.zip | 5.04 MB | 개루프 운전 | 유량과 조작값 변동의 식별 |
| Dataset 3 ESC Experiments.zip | 90.99 MB | 극값 탐색 제어 | 농축수 한도·회수량·목적함수 비교 |
| Dataset 4 Open Loop Experiments.zip | 34.84 MB | 시스템 식별용 개루프 시험 | 별도 운전 구간 검증 |
| Dataset 5 Model Predictive Control.zip | 85.74 MB | MPC 실험 | 상태 예측·제약 만족·복원 |
| Dataset 6 Bayesian Optimization.zip | 126.08 MB | BO 운전 | 정책 비교 및 관측에 따른 목표 갱신 |

이 자료를 원자료 후보 1순위로 하는 이유는 합성 RO 최적화가 아니라 실제 순환·배출 사이클의 센서/조작값을 제공하는 데이터 레지스트리이기 때문이다. 다만 현재 단계에서는 모든 열을 직접 읽지 않았으므로 종별 feed/permeate/reject 농도, 전력계 단위, 샘플링 간격, 누락률을 확인했다고 주장하지 않는다. 데이터 내 각 실험과 아래 논문의 그림/시계열 사이 일대일 대응도 not found. 논문 자체의 자료 제공 문구가 request-only인 경우 독립 OEDI 패키지가 존재한다는 이유만으로 모든 원자료가 공개됐다고 바꾸면 안 된다.

연계 실측 연구:
- Dhrubajit Chowdhury, Aurora Kuras, Tani Cath, Amanda S. Hering, Alexander Melin, Tzahi Y. Cath, Kris Villez (2025, online 2024), Water Research X 26, 100279. https://doi.org/10.1016/j.wroa.2024.100279 ; https://www.ornl.gov/publication/autonomous-online-optimization-closed-circuit-reverse-osmosis-system ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11648806/
- [실측] 위 연구에서는 농축수 처리비와 에너지의 상대비를 변화시키며 한계 전도도 설정값을 조정했다. Fig. 6에서는 15 사이클 후 비용 조건을 10배 바꾸었고, 약 70 사이클/35시간 후 새 운전점에 접근하여 비용 등가 성능지표 15.5에서 14.5 kWh/m³로 개선했다고 보고했다. 이는 전력 SEC만의 변화가 아니라 비용 가중 지표다. 해당 수치를 팹의 순전력 절감률로 대입할 수 없다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11648806/
- Dhrubajit Chowdhury 등 (2025), Water Supply 25(4), 727–748, Closing the loop: model-predictive control for a closed-circuit reverse osmosis system. 저자들은 필터링 구간의 최대 3시간 예측을 목표로 하며, feed 농도 및 제약을 변경한 실험에서 주기적 파라미터 갱신과 유량의 의도적 변동이 식별에 중요하다고 설명한다. https://www.ornl.gov/publication/closing-loop-model-predictive-control-closed-circuit-reverse-osmosis-system
- [조건부] 특정 CCRO에서 제어가 성과를 냈다는 사실은 다른 수질과 막 구성에서 동일한 최적 한계 전도도/비용 절감이 성립한다는 근거가 아니다. 더구나 전도도는 비이온성 요소와 개별 TMAH, PFAS 등 모든 종의 농도를 알려주지 않는다. 기존 반도체 실험에서 서로 다른 제거 거동이 보고됐다. https://doi.org/10.1016/j.desal.2025.119115 ; https://doi.org/10.1016/j.dwt.2026.101772

[제안] 기존 제어를 A01-1의 검증 기준으로, 개루프 하나를 보정용, 나머지를 동결된 모델의 홀드아웃으로 사용한다. ESC/MPC/BO 결과는 정책 검증의 후보이며, 그 사건의 미래 품질·결과를 보정에 넣지 않는다. 실제 사건의 공통 초기 상태를 복구해 비교한다. 원자료를 검토한 뒤 사건 ID와 split을 사전 등록한다.

### 2.2 A02 — NREL 동적 RO 시험: 유량과 압력이 변할 때 rejection을 고정해도 되는가

정식 인용: Kurban A. Sitterley, Zachary Binger, Dale Scott Jenne (2025), Comparing Constant and Transient Membrane Transport Parameters for Use in Wave Desalination Models, Membranes 15(8), 243, https://doi.org/10.3390/membranes15080243 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12388823/ . 데이터: Sitterley, Jenne, Binger (2025), MHKDR, NREL, https://mhkdr.openei.org/submissions/649.

파일: Steady-State Data.zip 510.26 kB, Trapezoidal Wave Form Ramping Data.zip 6.57 MB, Sinusoidal Wave Form Data.zip 6.24 MB, WEC-Sim simulation Wave Form Data.zip 1.99 MB, README.rtf 17.91 kB, PFD PNG 198 kB, 논문 PDF 2.22 MB. 저장소 Download All Resources 총 17.72 MB/7 자원 표시. CSV의 내부 행 수와 각 열의 단위는 실제 파일 검사 전에는 not found. 출처: https://mhkdr.openei.org/submissions/649 .

[실측] 원논문 Table 2의 정상상태 압력별 관측 일부를 단위 검산용으로 정리한다. flux 단위 LMH=L/(m²·h), NDP=net driving pressure(순구동 압력). 회수율과 배제율의 분모가 다르며, 500 psi와 900 psi의 행을 모두 사용해 압력에 따른 고정 계수 가정을 검증할 수 있다.

| 공급 압력 psi | NDP psi | 물 투과계수 LMH/psi | 물 flux LMH | 물 회수율 % | 염 배제율 % | 유효 투과수 염 농도 mg/L |
|---:|---:|---:|---:|---:|---:|---:|
| 500 | 39.2 | 0.121 | 4.7 | 3.0 | 98.1 | 770 |
| 600 | 107.3 | 0.109 | 11.7 | 6.6 | 99.1 | 375 |
| 700 | 182.7 | 0.104 | 18.9 | 9.6 | 99.4 | 260 |
| 800 | 259.3 | 0.100 | 25.9 | 12.0 | 99.5 | 210 |
| 900 | 332.7 | 0.099 | 32.9 | 14.2 | 99.6 | 180 |

출처: Sitterley 등(2025), Table 2, https://pmc.ncbi.nlm.nih.gov/articles/PMC12388823/ . 표는 원문의 평균/대표값 일부를 독자적 시험표로 정리한 것으로, 전체 원자료가 아니다. 해당 표에서 물 투과계수 1.44~1.75 LMH/bar, 염 투과계수 0.090~0.119 LMH가 보고됐다. 오차막대·나머지 조건은 원표 확인. 해수 파일럿의 낮은 단일 통과 회수율, 순구동압력, 막 상태가 반도체 UF+RO의 고회수 운전과 다르므로 절대 계수를 전이하지 않는다.

[계산: 실제 표를 사용한 작은 홀드아웃 예시, 동적 실험 아님] 700 psi 행에서 얻은 A=0.104 LMH/psi를 고정하고, 나머지 행에 대해 $J_v=A\,NDP$를 계산했다. NDP는 해당 행의 측정 기반 보고값을 입력으로 사용하므로 독립 삼투압 예측 시험은 아니다.

| 홀드아웃 압력 psi | 고정 A로 계산한 Jv LMH | 보고된 Jv LMH | 예측−측정 LMH |
|---:|---:|---:|---:|
| 500 | 4.0768 | 4.7 | -0.6232 |
| 600 | 11.1592 | 11.7 | -0.5408 |
| 800 | 26.9672 | 25.9 | +1.0672 |
| 900 | 34.6008 | 32.9 | +1.7008 |

네 점 MAE = (0.6232+0.5408+1.0672+1.7008)/4 = 0.983 LMH. 근거 및 원 입력: https://pmc.ncbi.nlm.nih.gov/articles/PMC12388823/ . 이는 같은 장치의 다른 압력 조건에서 단순 모델의 편향을 찾는 계산이다. 막 재질 간 독립 검증 또는 TAKT 코드 실행 결과가 아니다. 최종 합격 허용오차는 not found. 이 표만으로 압력 의존 계수의 일반 법칙이나 원인 기작을 확정할 수 없다.

[실측/조건부] 저자들은 정상 구간에서 추정한 상수 또는 순구동압력 함수의 물/염 투과계수를 램프 실험에 적용해 비교했다. 변화하는 계수 모델은 물 flux 예측을 개선했고 유효 투과수 염 농도에는 상수 모델과 비슷한 예측 성능을 보였다고 설명한다. 특정 시스템 보정이 필요하다. 출처: https://pubmed.ncbi.nlm.nih.gov/40863604/ . [알려진 데이터 제약] 저장소는 시작·정지 및 실험 간 기록을 잘라냈다. 따라서 기동/정지 초기조건 검증에 사용하지 말아야 한다. https://mhkdr.openei.org/submissions/649

[제안] 실제 CSV를 받으면 정상 구간만으로 A/B 추정, 전체 램프를 사건 단위 홀드아웃으로 사용, 유량과 염 농도 예측을 별개 점수로 기록한다. 사인/WEC 형태는 추가 외삽 시험이다. 입력 유량·압력과 농도 spike는 별개의 자극이다. 이 자료에 반도체 종별 feed spike가 있는 것으로 간주하지 않는다.

### 2.3 A03 — 단일막 계수 및 농도분극 가정의 오차 측정

Mikayla D. Armstrong, Riley Vickers, Orlando Coronell (2022), Data in Brief 44, 108538. https://doi.org/10.1016/j.dib.2022.108538 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9436753/ . 연계 연구: 동일 저자 (2022), Journal of Membrane Science, 120856, https://doi.org/10.1016/j.memsci.2022.120856 .

직접 데이터: https://osf.io/pu5aj/ ; https://doi.org/10.17605/OSF.IO/PU5AJ . 논문 본문에는 Open Science Framework의 Excel 파일 Reference_and_simplified_membr_transport_properties_DIB.xls를 내려받으라고 되어 있다. 출판사 검색 결과의 외부 저장소 라벨에는 ORNL-DAAC라고 표시된 것도 있으나, 본문 Specifications Table의 정확한 OSF DOI와 주소를 우선한다. 이번 접근에서 OSF 파일 트리와 라이선스는 not found. 논문 자체는 CC BY-NC-ND 4.0: https://creativecommons.org/licenses/by-nc-nd/4.0/ . 따라서 논문/표의 영리 재배포와 데이터의 별도 권리를 구분하여 승인 전 원파일을 제품에 포함하지 않는다.

[실측] Hydranautics의 ESPA3 및 SWC4+ 두 상용막을 실험실 물로 33 bar에서 24시간 압밀한 뒤 4.14~33 bar의 8 압력 조건(각 조건 3시간)에서 횡류 시험했다. NaCl은 전도도, As(III)/As(V)는 HPLC-ICP-MS, B는 비색 분석으로 정량했다. 압력 센서, 투과수 질량 및 시간으로 flux를 구하고 물질전달계수는 R 4.1.3의 비선형 적합으로 구했다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC9436753/ (Specifications Table).

시트 구조: 4개 raw(ESPA3_1_raw 등), 4개 analyzed, 막별 avg_selectivity 2개. 원시 시트는 압력·투과 유량·유입/투과 농도; 분석 시트는 flux, rejection, osmotic pressure, CP, A/B 및 가정별 오차; 평균 시트는 반복의 평균·표준편차를 기록한다. 데이터 논문 1절 참조: https://pmc.ncbi.nlm.nih.gov/articles/PMC9436753/ . 데이터 파일 자체의 누락 셀/실측 포인트 수는 not found.

실험 자료에 대한 최소 수식(원문의 Table 4와 단위계):

$$
A=J_v/(\Delta P-\Delta\pi),\qquad R_i=1-C_{p,i}/C_{f,i}
$$

$$
B_i^{\rm ref}=\frac{J_v(1-R_i)}{R_i\exp(J_v/k_i)}
$$

여기서 A [LMH/bar], B와 Jv 및 k [LMH], 압력 [bar], C는 동일 물질 및 농도 기준, R 무차원이다. reference B 수식은 해당 논문의 농도분극 포함 해석식을 표현한 것이며 모든 복합막에 보편 적용되는 독립 측정값은 아니다. $R=0$일 때 역산 특이점, 낮은 투과 농도가 정량한계에 근접할 때 큰 상대오차가 생길 수 있다.

비교용 단순화: CP 무시 및 R≈1을 분극 근사에 사용하면 $B^{(1)}=J_v(1-R)/R$, 고정 CP 계수 1.2를 적용하면 $B^{(2)}=B^{(1)}/1.2$. 상대오차는 $(B^{(s)}-B^{ref})/B^{ref}$로 정의한다. 동일 Jv·R을 사용하면 CP 무시와 reference의 비는 $\exp(J_v/k_i)$이므로 단순화가 계수 추정에 직접 영향을 준다. 출처/수식: https://pmc.ncbi.nlm.nih.gov/articles/PMC9436753/ . k가 같은 농도 데이터를 통해 적합됐다면 reference도 계산된 추정량이며 완전한 독립 관측이 아니다.

[제안] 막 한 반복으로 적합하고 다른 반복에서 관측 농도·flux를 예측한다. 압력 한 구간을 홀드아웃하고 CP=1, CP=1.2, 물질전달식의 세 모델을 비교한다. B 및 As 종의 예측은 서로 분리한다. NaCl이 맞는다는 이유로 urea, TMAH, PFAS에 동일 B를 적용하지 않는다. 반도체 혼합 feed의 유기물·금속 상호작용은 별도 자료가 필요하다. https://doi.org/10.1016/j.desal.2025.119115

## 3. 추가 공개 자료: 전처리·막 후보 DB·실제 반도체 농축수 후단

### 3.1 A04 전처리와 막 상태의 분리

Wael Abdelmoez, Ahmed Elbadawe, Ahmed Abdelgawad (2026), Pilot-Scale Experimental Data for Zeolite-Based Pretreatment in Seawater Reverse Osmosis Systems, Mendeley Data v1, DOI https://doi.org/10.17632/jvg8bnfz9f.1 ; https://data.mendeley.com/datasets/jvg8bnfz9f/1 .

[실측 자료 설명] 응집 강화·다층여과·제올라이트·복합 UF 처리 경로에서 원수/처리수의 SDI, 탁도, 전도도, TDS, 온도, pH, 경도, 알칼리도, Cl, SO4 등을 비교한다. 데이터 등록자는 제올라이트/복합 처리가 SDI는 크게 줄이지만 염도 계열 지표 영향은 제한적이라고 설명한다. 파일의 실제 수치 범위·RO 막 열화 시간 계수·에너지 계측 not found. CC BY 4.0. 원수 종류는 해수이므로 CMP 슬러리, 유기성 고농도 배수에 그대로 적용하지 않는다. 용도는 전처리의 입자 제거와 용질 제거를 분리하는 검증 후보로 제한한다. 원자료 목록 URL 위 참조.

### 3.2 OMD — 막 계수의 검색과 데이터 오류 추적

Open Membrane Database (OMD): https://www.openmembranedatabase.org/ ; https://www.openmembranedatabase.org/about-the-open-membrane-database/ .

[공개 DB] RO 및 유기용매 저항 NF(SRNF) 막의 성능, 재질, 문헌/특허/제품자료를 수록한다. 사이트는 두 분야 합산 14,500+ 막을 표시한다. 이것이 반도체용 RO만의 표본 수, 독립 막 수 또는 공개 원자료 행 수를 의미하지 않는다. 접근은 사이트의 OMD4RO 탐색/검색을 사용한다. 전체 데이터 덤프의 용량·정확한 RO 행 수·일괄 재배포 라이선스 및 API 스키마는 이번 검색에서 not found. 상업적 사용 전 개별 원출처와 DB 조건을 확인한다.

[알려진 결함] OMD 홈페이지에는 2025-07-03 표시의 농도분극 계산기 수식 오류 공지가 있다. 수정 여부와 영향을 받는 DB 버전은 not found. 계산기의 이전 값과 데이터베이스 자체의 모든 관측이 틀렸다고 확대 해석하지 않는다. https://www.openmembranedatabase.org/ . [제안] OMD를 막 재질·실험 조건·원논문 후보를 찾는 검색색인으로 사용하고 수치 자동 수입 전에 A03과 같은 실제 측정표/코드를 통해 단위 및 식을 검산한다.

### 3.3 반도체 ROC가 후단 처리 능력을 바꾸는 실제 연구 — 새로운 직접 근거

Willow Gibson, Edward Black, Cynthia K. Brinkman, Erik R. Coats (2026), Assessing the impact of semiconductor wastewater on biological nutrient removal wastewater treatment, Environmental Science: Water Research & Technology 12, 866–883, https://doi.org/10.1039/D5EW00501A ; https://pubs.rsc.org/en/content/articlehtml/2026/ew/d5ew00501a .

[실측] 연구는 반도체 폐수 재이용에서 나온 실제 RO 농축수(ROC)가 생활하수 자원회수 처리장의 생물학적 영양염 제거에 미치는 영향을 벤치와 파일럿으로 비교했다. 농축수 도입 시 해당 파일럿에서는 질산화가 소실되고 방류 인이 570% 증가했으며, glycogen accumulating organisms의 상대 비율이 약 7배 상승했다고 보고했다. 이 수치는 해당 실험의 상대 변화이지 모든 처리시설의 보편적인 임계값이 아니다. 저자들은 급성 영향을 다뤘고 하수망 희석·완화 및 처리장별 추가 연구가 필요하다고 명시한다. 출처: https://doi.org/10.1039/D5EW00501A .

공개 재현 자원: RSC Supplementary information PDF 4613K (출판사 표시), https://www.rsc.org/suppdata/d5/ew/d5ew00501a/d5ew00501a1.pdf . 목차와 텍스트에서 Table S1 LC/MS 조건, Table S2 표적 대사체 목록, Fig. S1–S2 시간별 대사체 추이(MLSS 및 내부표준 warfarin 정규화), S3–S8 heatmap·상관 순위를 확인했다. 본문 저자명 Gibson과 보충 PDF 표기 Crites가 다르므로 DOI/파일 경로로 연결하고, 사유는 not found. PDF에는 RSC 저작권 표시가 있다. 독립적인 전체 원시 LC/MS 파일, ROC 조성·투입·유량·전력의 동시 CSV, 보충파일의 자유로운 재배포 라이선스는 not found. PDF 스크린샷은 캐시 실패로 그림 수치 전사를 하지 않았다.

[조건부] 보충 PDF는 메커니즘 연구와 후단 실패 모드의 근거이지만, 시계열에 실제 독성 성분별 dose-response 계수를 주는 것은 아니다. 특정 종이 원인이라고 확정하거나 570%를 단일 고정 증가율로 코딩하지 않는다.

[제안] 팹 회수 모듈과 외부 처리장 수용능력을 독립 상태로 분리한다. 농축수 유량 한도가 충족돼도 생물 처리 능력이나 방류 수질이 악화되는 시나리오를 후보 탈락으로 분류한다. 실제 농축수 조성-부하-질산화/인 제거의 시간열을 요청해 별도의 검증 세트로 만든다. 기존 일반 보고서에 없던 중요한 반도체 직접 실측 근거다.

### 3.4 실제 반도체 데이터 접근성 재확인

| ID/자료 | 공개 수치 또는 규모 | 접근 및 권리 / 검증의 공백 |
|---|---|---|
| S01 Jonghun Lee, Deokhwan Kim, Sangwon Kim 등(2025), Desalination 613, 119115 | 실제 반도체 UF+2단 RO, >75% 회수, DOC 0.5 mgC/L. UPW 제조 실험은 별도 후단 경계 | 명시적으로 요청 제공. 원시 행 수·파일 크기·재사용 라이선스 not found. https://www.sciencedirect.com/science/article/pii/S0011916425005910 ; https://doi.org/10.1016/j.desal.2025.119115 |
| S02 Deokhwan Kim 등(2026), Desalination and Water Treatment 326, 101772 | 실제 폐수 +5/+50/+500 mg/L 첨가. +500 mg/L에서 최종 TMAH 1.4, Ca 4.1, B 4.3 mg/L 보고 | OA 논문, 원시 데이터는 요청 제공. CC 세부 라이선스와 원자료 별도 권리·크기 not found. 공개 조건/끝점은 시험 목표, 연속 spike replay 원시값 아님. https://doi.org/10.1016/j.dwt.2026.101772 ; https://www.sciencedirect.com/science/article/pii/S1944398626001463 |
| S03 Chulmin Lee, Masamitsu iiyama, Seong Min Kang (2026), Journal of Water Process Engineering, 109481 | 막 재생, flux 95–100% 회복 보고, 2024-12~2025-06 7개월 현장 추적, rejection와 압력차 확인 | 직접 본문 403, 검색 색인에서 초록/일부 본문 확인. 전체 운전 원시 파일·크기·코드·재배포권 not found. UPW 원수 기반이며 고농도 반도체 폐수 RO와 구별. https://www.sciencedirect.com/science/article/pii/S2214714426000395 ; https://www.sciencedirect.com/science/article/abs/pii/S2214714426000395 ; https://doi.org/10.1016/j.jwpe.2026.109481 |
| S04 Yujae Jeon, Duc Anh Nguyen, Hongrae Im, Hyewon Jeon, Am Jang (2026), Journal of Water Process Engineering, 110790 | 실제 반도체 RO 745일, 14 ML 모델 비교, 80.3% 자료 유지율, 4,908개의 계산된 feasible condition | 새로 발견한 산업 운전 데이터 연구. 원문 접근 캐시 오류, 출판사 검색 결과에서 확인. 원시 데이터와 학습 코드 공개 여부·라이선스·행 단위 표본 크기 not found (요청 제공이라고 단정하지 않음). 4,908은 실측 반복 수가 아님. https://www.sciencedirect.com/science/article/pii/S2214714426013486 ; https://www.sciencedirect.com/science/article/abs/pii/S2214714426013486 ; https://doi.org/10.1016/j.jwpe.2026.110790 |
| S05 Xylem, Liquid Assets: Boosting semiconductor industry resilience through water reuse solutions | 산업 솔루션 사례 페이지 | 기업 자체 기사, 직접 열람. 학술 검증에 쓸 원시 파일·코드·라이선스·측정 불확실성 not found. https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/ |

S01~S03/S05는 기존 보고서의 핵심 근거이므로 재설명하지 않았다. S04는 실무적으로 중요하다. 단, 80.3% 자료 유지율은 그 연구의 정제 결과이지 우리 데이터에 적용할 결측 삭제 기준이 아니다. [제안] S04 저자에게 원시·정제 후 데이터, 제외된 사건 ID와 제외 사유, train/test split, 모델 설정 및 랜덤 시드를 함께 요청한다. 이상 운전·막 열화 기간을 정제에서 제거하면 정상 모델이 개선되더라도 라우팅 안전 검증에는 불리할 수 있으므로 별도 평가한다.

요청 전용 자료는 접근 요청을 실제 전송한 것이 아니며 승인된 것도 아니다. 데이터 사용 목적, 기업 기밀 삭제 범위, 라이선스, 논문 표와 연결되는 식별자, 공정 위치와 단위, 시간대, 검출한계, calibration/hold-out 분리 가능성을 확인해야 한다.

## 4. 산업 시설 및 공단 경계의 공개 실적을 물/비용 장부와 연결

### 4.1 Chandler — Intel 농축수 처리 시설의 물량, 비용, 계획/실적 구분

City of Chandler, FY2021–22 Adopted Budget, Public Works & Utilities, cost center 3930 Ocotillo Brine Reduction Facility(OBRF), 인쇄 페이지 493–494, https://www.chandleraz.gov/sites/default/files/2021-22_Adopted_Budget_Book.pdf .

[사례: 시정부 보고] OBRF는 Intel Fab 12/22/32/42의 산업 폐수 흐름 2.65 MGD를 대상으로 RO, lime softening, ion exchange 및 brine concentrator를 사용한다. 처리수는 대수층 충전 또는 Intel 산업용으로 반환된다. 목표와 실적은 구분해야 한다. MGD는 백만 US gallon/day, MG는 백만 US gallon. 출처: 위 PDF p.493. 공개 다운로드 PDF 한 개, 크기 not found; 데이터 라이선스/원시 계측 파일 not found. 표 텍스트 직접 확인, 스크린샷 캐시 실패.

| 지표 | FY2018–19 실제 | FY2019–20 실제 | FY2020–21 연말 추정 | FY2021–22 계획 |
|---|---:|---:|---:|---:|
| 산업 폐수 회수율 % | 92.0 | 93.5 | 93.5 | 93.0 |
| 재충전 또는 재이용 처리량 MG | 306 | 795 | 750 | 600 |
| 수질 시험 건수 | 1,134 | 5,000 | 4,900 | 4,600 |

출처: 위 p.493. 2018–19 값은 공사로 인한 4개월 정지 영향; 2020–21 연말 추정은 일부 실제·일부 추정의 혼합; 2021–22 감소 계획은 Intel 자체 물처리 시설 가동과 연결된다고 각주가 설명한다. 연간 값으로 순간 수리 성능·고장률·물질별 배제율을 역산하지 않는다.

[사례] 같은 비용 중심 3930의 FY2019–20 실제 총지출은 USD 7,550,406 (p.494), 당시 재충전 또는 재이용량 795 MG (p.493). 단순한 예산장부 집약도:

$$
I_{\rm accounting}=7{,}550{,}406/(795\times10^6)\ {\rm USD/US\,gal}
\approx0.009497\ {\rm USD/US\,gal}
$$

이는 약 USD 9,497/MG, 동일 출처 수치의 계산이다. 물 처리 단위 비용의 단순 회계비이며 시설 전체 LCOW, 전력단가, RO 제품수만의 OPEX 또는 절감수의 한계 비용이 아니다. 분자에 인건비·용품·유틸리티 등과 일부 비용 항목이 포함되고 분모는 대수층 재충전과 재이용을 합친다. 실측 kWh/종별 잔류 농도는 이 표에서 not found. 실제 비용과 계획 비용을 섞지 않는다.

Intel의 별도 공개 사이트는 2024년 Ocotillo 캠퍼스의 물 절약량 3,314 MG/year, 사용량 2,488 MG/year, 전력 사용량 2,111,443 MWh/year를 표시한다. https://www.exploreintel.com/ocotillo?v=8e3ea34 . [사례] 캠퍼스 전체 지표이며 시정부 OBRF의 기간 및 경계와 다르다. 이를 OBRF의 물 처리 SEC로 계산하면 잘못된다. 기업 웹 페이지, 공개 다운로드 원계량 CSV 및 재사용 라이선스 not found.

### 4.2 A05 — 음용 재이용 시설 공정열차·처리용량

Alison Sim, Meagan Mauter (2020), U.S. Indirect and Direct Potable Water Reuse Systems (2020), NAWI, OEDI, https://doi.org/10.7481/1787485 ; https://data.openei.org/submissions/6464 .

[공개 자료] 두 파일로 시설의 계획/가동/실증 여부, 물 원천, 용량, 처리열차, 근거를 함께 기록한다. 규모/라이선스는 1.1 참조. 이 자료의 용도는 공장 설계의 candidate topology를 외부 공정열차와 대조하고 유량 분모의 단위를 비교하는 것이다. 2020년 자료라 증설과 운전 상태 변경이 가능하고 처리열차 내 약품 정보가 누락될 수 있다고 저장소가 설명한다. 액상 농도와 전력·막 열화 로그는 이 목록의 목적이 아니며 실제 팹의 계수로 이전하지 않는다.

### 4.3 A06~A08 — 방류수질 공개 데이터 및 산업 분류

대만 정부 자료 취득:
- 南部科學園區 폐수처리장 방류수질: https://data.gov.tw/en/datasets/7529 에서 CSV. Tainan/Kaohsiung 단지 집합 경계. 카탈로그는 매월 15일 갱신 설명을 포함한다.
- 中部科學園區 방류수질: https://data.gov.tw/en/datasets/41343 ; 시설 기본정보 https://data.gov.tw/en/datasets/41300 . CSV 링크 제공, 기관·시설 식별 연결 후보.
- 산업단지 수질: https://data.gov.tw/en/datasets/22371 . 전도도·수온·pH 공개 설명.
- 대만 환경부 실시간 공개 포털 https://cwmspublic.moenv.gov.tw/Default_Eng.aspx 은 특정 시설/산업단지의 연속계측을 공개한다. 역사 CSV 내보내기 및 개별 팹 농도 시계열은 not found.

세 정부 카탈로그의 명시 라이선스는 Open Government Data License v1.0, https://data.gov.tw/license . 실제 다운로드한 행 수·시간범위·누락 및 중복, 각 화학종의 보고 단위와 시설별 연계 정확도는 not found. CSV가 공개됐다는 이유로 막에 들어가기 전 유입수 또는 재이용 가능한 품질이라는 해석은 금지한다. 방류수는 이미 다른 폐수와 혼합·처리되었을 수 있으며 시설·경계 매핑이 필요하다.

미국 EPA ECHO: https://echo.epa.gov/tools/data-downloads 의 ICIS-NPDES permit limit 및 DMR을 연도/관할구역으로 받는다. 필요 시 해당 허가의 개별 DMR 내보내기를 사용한다. 업종 코드로 후보를 찾은 뒤 시설의 FRS ID, NPDES ID, outfall ID, parameter code, monitoring period, 통계 항목, units를 대조하는 것을 제안한다. 자료는 주기적으로 업데이트되며 일부 파일은 Excel에 부적합한 크기다. 실제 팹 목록과 불소/질산/금속 항목이 함께 있는 행 수는 not found. 간접 배출/외부 처리로 넘어간 부하가 모든 직접 방류 DMR에 나타나리라 가정하지 않는다.

[제안] A06~A08은 외부 방류 경계의 부하 분포·품질 위반 검사 후보이며, RO의 feed spike 실측 정답은 아니다. 날짜·장치 경계·분석 종이 일치하지 않으면 서로 다른 소스의 농도와 유량을 곱해 질량을 만들지 않는다.

## 5. 오픈소스와 벤치마크 인스턴스 — 코드 정확도와 실측 정확도 분리

### 5.1 O01 WaterTAP: 물질수지/RO/에너지/비용의 독립 계산기

공급: NAWI Water treatment Technoeconomic Assessment Platform. https://www.nawihub.org/knowledge/watertap/ ; https://github.com/watertap-org/watertap . LICENSE https://github.com/watertap-org/watertap/blob/main/LICENSE.md ; pyproject https://github.com/watertap-org/watertap/blob/main/pyproject.toml 는 BSD-3-Clause로 선언한다. 저장소의 DOE 관련 권리·기여 조건까지 확인한다. 취득은 공식 저장소 clone, 릴리스 https://github.com/watertap-org/watertap/releases 및 설치 문서의 의존성 경로를 사용한다. 현재 설치 파일 바이트 크기 및 실행된 시험 수 not found. 재현용 버전은 1.7.0 문서에 맞는 tag를 사전에 고정하는 것을 제안한다. 실제 설치 및 실행은 이번에 하지 않았다.

[확립: 코드 명세] RO 0D는 단일 액상, 정상상태, 등온, SD/SKK 식 및 flat-sheet/spiral wound 구성 등을 지원한다. 동적 막 상태와 holdup은 지원하지 않는다는 명시가 있다. A/B·투과압력·막 면적을 지정해야 하며 농도분극과 압력손실을 계산하면 추가 기하 조건이 필요하다. https://watertap.readthedocs.io/en/stable/technical_reference/unit_models/reverse_osmosis_0D.html ; https://github.com/watertap-org/watertap/blob/main/docs/technical_reference/unit_models/reverse_osmosis_0D.rst .

실행 가능한 비교 예제:
- RO with energy recovery (ERD 없음/pressure exchanger/pump-as-turbine). https://watertap.readthedocs.io/en/1.5.0/technical_reference/flowsheets/RO_with_energy_recovery.html
- Seawater RO 전체 flowsheet, 전처리 및 폐기 경계: https://github.com/watertap-org/watertap/blob/main/docs/technical_reference/flowsheets/seawater_RO_desalination.rst ; 코드 https://github.com/watertap-org/watertap/blob/main/watertap/flowsheets/seawater_RO_desalination/seawater_RO_desalination.py
- 단일 RO Python 실행 안내: https://github.com/watertap-org/watertap/blob/main/docs/how_to_guides/how_to_run_models_in_a_py_script.rst

[예제 명세, 실측 아님] 위 ERD 예제 문서의 기본 입력은 feed 0.001 m³/s, NaCl/TDS 질량분율 0.035, T=298 K, 막 물 투과계수 $4.2\times10^{-12}$ m/(Pa·s), 염 투과계수 $3.5\times10^{-8}$ m/s, 막 면적 50 m², 펌프 효율 0.8 및 압력 70×10⁵ Pa 등이다. 출처: https://watertap.readthedocs.io/en/latest/technical_reference/flowsheets/RO_with_energy_recovery.html . 이를 실제 반도체 막 실측값이나 대상 팹 운전 창으로 사용하지 않는다. 동일 예제 입력을 코드와 자체 compact model에 주어 $Q_p,Q_c,C_p,C_c$ 및 펌프 에너지의 일치를 검사할 수 있다.

[모델 식/검증] 물과 용질 flux의 compact SD 형태:

$$
J_v=A(\Delta P-\Delta\pi),\qquad J_i=B_i(C_{m,i}-C_{p,i}),\qquad C_{p,i}=J_i/J_v
$$

A [m/(Pa·s)], Jv [m/s], B_i [m/s], C [kg/m³], J_i [kg/(m²·s)], ΔP와 Δπ [Pa], $C_m$은 막 표면의 농도, Cp는 투과수 농도. WaterTAP 구현은 물의 질량 flux를 쓰는 경우 밀도를 곱한다. C_m과 bulk feed를 혼동하면 농도분극 효과가 사라진다. SKK 옵션은 반사계수·대류항을 포함하므로 같은 입력 정의로 비교해야 한다. 출처: https://github.com/watertap-org/watertap/blob/main/docs/technical_reference/unit_models/reverse_osmosis_0D.rst .

[모델 비용] WaterTAP 기본 RO 비용식은 $C_{\rm cap}=A_m c_m$, $C_{\rm repl,yr}=f_{\rm repl}A_m c_m$. $A_m$ [m²], $c_m$ [USD_2018/m²], $f_{\rm repl}$ [1/year]. 문서는 일반 막 $c_m=30$, 고압 막 $75$, 교체율 0.2/year라는 기본값을 제공한다. 이는 계산용 파라미터이지 2026년 반도체 조달 실거래가가 아니다. 펌프 전력은 펌프 비용 모형에서 별도 산정한다. https://watertap.readthedocs.io/en/stable/technical_reference/costing/reverse_osmosis.html . 문서 인용 원연구: Bartholomew, Siefert, Mauter (2018), Environmental Science & Technology 52, 11813–11821, https://doi.org/10.1021/acs.est.8b02771 ; Lu 등 (2007), Journal of Membrane Science 287, 219–229, https://doi.org/10.1016/j.memsci.2006.10.037 .

[알려진 결함/버전] 릴리스 노트에는 Davies activity coefficient 오류, surrogate crystallizer 분자량/물 스케일링/누락 계수 수정 등이 기록돼 있다. https://github.com/watertap-org/watertap/releases . 해당 오류가 모든 RO 예제에 영향을 준다는 증거는 not found. 그러나 버전·물성 패키지·solver·scaling 고정 없이 참조 결과를 바꾸면 회귀 시험이 무의미해진다.

[제안] WaterTAP은 오프라인 oracle 및 초기 운전 가능 영역 산출에 활용하고, 실시간 틱의 저장조·막 오염 상태·CIP·품질 분석 지연은 공통 엔진의 별도 상태로 둔다. WaterTAP 0D의 dynamic=False를 true로 바꾸는 것만으로 막 열화 시뮬레이터가 되는 것이 아니다. 실제 계산 속도와 통합 성공 여부 not found.

### 5.2 O02 EPANET / MSX / WNTR: 수질 전파와 공유 배관의 수요 충족

EPA, EPANET 2.2 공식 배포: https://www.epa.gov/water-research/epanet . EPA 안내에서는 public domain으로 명시하며 2020-07-23의 설치본 3.5 MB, 비설치 ZIP 2.84 MB, toolkit 847 KB를 제공한다. EPANET-MSX 2.0은 다종 수질 모형, MIT 라이선스의 저장소 https://github.com/USEPA/EPANETMSX/ 에서 CMake 빌드, EPANET2 engine 2.2 이상 필요. MSX 빌드 크기·우리 환경의 실행 여부 not found.

WNTR 문서 예제는 Net3.inp 네트워크에 Net3_arsenic.msx 모델을 붙이고 EpanetSimulator로 각 노드/링크/종의 수질 결과를 산출한다. https://usepa.github.io/WNTR/waterquality_msx.html . WNTR의 해당 버전 전체 코드 배포권 및 크기는 이번 검색에서 not found; EPANET/MSX의 라이선스와 동일하다고 가정하지 않는다.

[제안] 이 예제를 실제 공장 배관으로 착각하지 말고, 동일 간선 유량·저장조 부피·수요 패턴·수질 step 입력에서 혼합·전달지연 및 품질 검사 결과가 일치하는지 확인한다. 공정 장비별 밸브·급수 수요에 따른 전달 서비스와 전체 네트워크 계량을 비교한다. 막 분리, 실제 TMAH 반응, 입자 부착, UPW 초미량 화학까지 자동 예측하는 도구는 아니다. 수질 전달/배관 해석과 제거율 모델의 역할을 분리한다. 알려진 기능적 제약은 MSX 버전 호환 조건이며 개별 오류는 해당 저장소 issue 및 릴리스에서 대상 버전별 확인해야 한다.

### 5.3 O03 PHREEQC: 농축 과정의 화학종·침전 가능성 판정

Parkhurst, D. L., Appelo, C. A. J. (2013), USGS Techniques and Methods book 6, chap A43, 497 p., https://doi.org/10.3133/tm6A43 . USGS PHREEQC v3 공식 소스, 배포본, 수질 DB, examples, IPhreeqc 및 PhreeqcRM: https://www.usgs.gov/software/phreeqc-version-3 ; https://water.usgs.gov/water-resources/software/PHREEQC/ . 공개 USGS 배포 및 user rights notice 링크가 제공된다. 본 배포물의 모든 제3자 DB와 코드에 적용되는 라이선스 전문 및 정확한 소스 압축 크기는 not found; 예제는 별도 확인 후 포함한다.

공개 Example 1, speciation: https://water.usgs.gov/water-resources/software/PHREEQC/documentation/phreeqc3-html/phreeqc3-63.htm . 출력은 수용액 농도/활동도, 이온강도, 전하수지, 광물 포화지수 등을 포함한다. 이 도구는 원수 조성, pH, 온도, 적절한 평형 DB를 입력받는 화학 계산기다. [확립: 정의]

$$
SI_m=\log_{10}(IAP_m/K_m),\qquad IAP_m=\prod_i a_i^{\nu_{i,m}}.
$$

SI는 무차원, IAP는 활동도 곱, K는 같은 기준의 평형 상수, $a_i$는 무차원 활동도, $\nu_{i,m}$는 광물 반응식의 화학양론 계수이다. SI>0은 해당 DB/조건에서 과포화, 실제 침전 속도나 막에 쌓인 질량의 직접 측정은 아니다. 출처: USGS Example 1 및 https://doi.org/10.3133/tm6A43 .

[제안] Ca/알칼리도/황산/불소/실리카 등의 농축 후 화학적 운전창을 검사하고, 용질 고체화 시 고체 상태의 질량을 보존한다. pH를 단순 가중평균하거나 전도도만으로 종별 포화지수를 계산하지 않는다. 실제 실리카-유기물 혼합 파울링, TMAH/PFAS의 필요한 화학종/반응계수와 그 독립 검증은 not found. 기본 PHREEQC DB에 모든 필요한 물질이 존재한다고 가정하지 않는다.

### 5.4 공개 경쟁/재현 시험 — 무엇을 벤치마크라고 부를 것인가

- US DOE Water Security Grand Challenge의 Solar Desalination Prize 및 Water Resource Recovery Prize는 실제 기술 경쟁 사례다. https://www.energy.gov/water-security-grand-challenge/prizes-and-competitions . 전자는 태양열 담수화 원형, 후자는 생활하수 자원회수 기술 중심이다. 공동 팹 feed-water spike / rejection 저하 정답 데이터, 종별 품질·비용 채점 파일, 재배포 라이선스 및 표본 수는 not found. 대회가 존재한다는 이유로 모델 재현 자료가 있는 것으로 분류하지 않는다.
- Avi Ostfeld 등 (2008), The Battle of the Water Sensor Networks (BWSN), Journal of Water Resources Planning and Management 134(6), 556, https://doi.org/10.1061/(ASCE)0733-9496(2008)134:6(556) ; EPA 설명 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10077WZ.TXT . 2006년의 수질 센서 배치 비교 대회이며 두 네트워크 규모는 EPA 설명에서 약 100 및 12,000 노드. 원래 대회 배포본의 직접 취득·데이터 라이선스는 not found. 처리막 성능, 실제 반도체 물질, 전력 비용 검증에는 부적합.
- A09 Seth, Klise, Siirola, Haxton, Laird (2016), EPA/ASCE, https://doi.org/10.1061/(asce)wr.1943-5452.0000619 ; https://catalog.data.gov/dataset/dataset-for-testing-contamination-source-identification-methods-for-water-distribution-net . 이는 실제 내려받을 수 있는 별도 재현 패키지다. 벤치마크 네트워크와 계산된 결과를 통해 관측 지연·측정오차·시간창 및 false positive/negative를 평가할 수 있다. 실측 농도 시계열이 아니므로 AMS의 수질 관측 로직 시험으로만 사용한다.

[제안] 반도체 직접 경쟁 benchmark가 없는 경우 A01/A02/A03의 공개 시험파일과 O01/O02/O03의 고정 예제로 자체 회귀 suite를 구성한다. 합성/측정/코드 비교를 별도 결과 타입으로 명시한다. 공인 대회 성적과 자체 테스트 성적을 혼동하지 않는다.

## 6. 공통 검증 규격 — 원자료로 확인할 물리량과 분모

이 절의 식은 전체 물 재이용 모델의 재설명이 아니라 서로 다른 파일·솔버를 같은 비교 단위로 만드는 검증 계약이다. [확립] 수지는 WaterTAP 문서 및 DuPont 자료의 보존형 경계에 기반한다. https://watertap.readthedocs.io/en/stable/technical_reference/unit_models/reverse_osmosis_0D.html ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf .

### 6.1 유량 및 오염종 수지 정렬

[제안] Q [m³/h], C [mg/L=g/m³], 시간 [h], V [m³], M [g]로 정규화한다. 물/용질량은 원본 샘플 시각과 구간 경계를 일치시켜 적분한다. 농도만 평균 내어 유량가중 결과라고 부르지 않는다.

$$
V_s=\sum_k Q_{s,k}\Delta t_k,\quad
L_{s,i}=\sum_k Q_{s,k} C_{s,i,k}\Delta t_k,\quad
\bar C_{s,i}^{(Q)}=L_{s,i}/V_s
$$

s는 stream ID, i는 화학종, k는 시간 구간, L은 질량[g]. V=0이면 농도 지표를 undefined로 둔다. feed·permeate·concentrate가 모두 있고 누락된 저장/세척 유출이 없다면:

$$
\epsilon_V=V_f-V_p-V_c-\Delta V,\qquad
\epsilon_i=L_{f,i}-L_{p,i}-L_{c,i}-\Delta M_i
$$

흡착·반응·침전·기상 이동이 있으면 해당 부하를 추가한다. 단순 막 모델에서 보존성 종의 합성 시험은 수치 허용오차 이내여야 한다. 실측은 관측 오차와 시각 불일치까지 포함하므로 동일한 판정 오차를 강제하지 않는다.

$$
y=V_p/V_f,\quad R_i=1-\bar C_{p,i}^{(Q)}/\bar C_{f,i}^{(Q)},\quad
\phi_i=L_{p,i}/L_{f,i}=y(1-R_i)
$$

y는 물 회수율, R은 농도 배제율, φ는 질량 기준 투과율. 이들은 서로 다른 KPI다. 정체 구간·세정·배출 단계에서는 외부 경계가 달라지므로 CCRO 사이클 전체와 여과 구간의 recovery를 따로 계산한다. 관련 원자료 https://data.openei.org/submissions/6474 ; 정상막 농도 기준 https://pmc.ncbi.nlm.nih.gov/articles/PMC9436753/ .

### 6.2 막 오염과 rejection 변화의 식별

[관행/조건부] 동일 막·온도·NDP 조건에서의 flux로 A_eff 변화를 추적하고 동일 화학종의 유입/투과 농도로 B_i 또는 R_i 변화를 추적한다. 고정 압력만으로 파울링과 농도분극을 구분할 수 없다. A03의 가정 비교와 A02의 압력 변화 시험이 그 이유를 보여 준다. https://pmc.ncbi.nlm.nih.gov/articles/PMC9436753/ ; https://doi.org/10.3390/membranes15080243 .

[제안] 내부 열화 상태 F≥0을 무차원 유효 저항 증가로 정의한 초기 축약 모델:

$$
A_{\rm eff}(t)=A_0/(1+F(t)),\qquad
\dot F=k_{\rm dep}J_v C_{\rm foul}-k_{\rm clean} u_{\rm CIP}F
$$

여기서 A0는 기준 물 투과계수, Jv [m/h], $C_{\rm foul}$ [g/m³]는 별도로 측정한 오염원 지표, $k_{\rm dep}$ [m²/g], $k_{\rm clean}$ [1/h], $u_{\rm CIP}$는 0~1의 세정 활성 표시다. 이 식은 파울링 기작의 확정이 아니라 후보 축약식이다. 고형·흡착 질량을 별도 원장에 보관하며 F 자체를 질량으로 간주하지 않는다. Rejection 변화는 독립 변수 $B_i(t)$ 또는 $s_i(t)=1-R_i(t)$로 둔다. $k_{\rm dep}, k_{\rm clean}$ 및 B_i 장기 변화의 동일 반도체 feed 독립 측정 범위: not found. S03의 막 재생 데이터 접근과 A04 전처리 자료가 보정 후보이나 계수의 직접 대체는 불가하다.

### 6.3 에너지·비용과 품질 승인

[확립: 정의/단위 환산] 펌프 전력의 이상적인 수력 관계를 효율로 보정할 경우:

$$
P_{\rm elec,kW}=\frac{Q_{\rm m^3/h}\Delta P_{\rm bar}}{36\eta},\qquad
SEC=\frac{\sum_{k}P_k\Delta t_k}{V_{\rm qual}}
$$

P[kW], η 무차원, SEC[kWh/m³]이고 전력계가 있는 경우 측정 전력을 우선한다. 36은 bar 및 h의 단위 환산. $V_{\rm qual}$은 실제 적합 목적지에 공급된 물량[m³], 단순 RO permeate 생산량과 다를 수 있다. 처리장 전체 열차, 펌프, UV/EDI, CIP 및 농축수 후처리의 전력/열은 범위를 표시하고 이중 청구하지 않는다. WaterTAP의 펌프/ERD 비교 및 별도 비용 경계: https://watertap.readthedocs.io/en/latest/technical_reference/flowsheets/RO_with_energy_recovery.html ; https://watertap.readthedocs.io/en/stable/technical_reference/costing/reverse_osmosis.html .

[제안] 신수 절감 $\Delta V_F=V_F^{baseline}-V_F^{policy}$, 비용 $\Delta C=C^{policy}-C^{baseline}$, 에너지 $\Delta E=E^{policy}-E^{baseline}$는 각 공장 경계의 동일 생산량·동일 기간·초기/기말 재고 조건에서 계산한다. 재이용수 공급량을 신수 절감으로 그대로 간주하지 않는다. 각 사용처 d에 품질 한도 $C_{i,d}^{max}$와 최신 승인 관측을 지정하고, 위반 또는 관측 미확보 시 해당 물량을 적합 서비스로 인정하지 않는다. 적용 규격은 실제 팹에서 확보해야 한다. 공개 표준 안내 https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; https://store-us.semi.org/products/f06300-semi-f63-guide-for-ultrapure-water-used-in-semiconductor-processing . POU 실측 전체 사양과 오차는 not found.

시설 수용능력은 물량 $Q_{\rm reject}\le Q_{\rm treatment}^{max}(t)$ 및 종별 부하 $L_{i,{\rm reject}}/\Delta t\le L_i^{max}(t)$ 외에 전처리·생물 처리의 운영 상태를 포함한다. 실제 임계값은 대상 팹/후단 처리장에서 측정하기 전까지 not found. 반도체 ROC 실증의 저해 사례: https://doi.org/10.1039/D5EW00501A .

## 7. 재현 계획: 실제 측정, 계산 기준, 합성 시험을 별도 운영

### 7.1 데이터 계약과 스냅샷

[제안] 다음 구조를 공통 엔진에 연결한다. 원자료에 해당 필드가 없다면 결측을 명시하며 보간은 별도 파생 파일로 둔다.

| 묶음 | 필수 키와 단위 | 검증 파일 또는 근거 |
|---|---|---|
| provenance | dataset_id, DOI, version, filename, SHA256, source_row, source_URL, license, acquisition_date, raw/derived flag | A01/A02/OEDI·MHKDR |
| 라우팅/서비스 | stream, source, destination, recipe, request_Q, delivered_Q, qualified_Q, timestamp, tank V, mode | A01 및 O02; 레시피 수요의 공개 실측 not found |
| chemistry | species_id, phase, concentration_basis, C, sample_time, available_time, LOD/LOQ, uncertainty | A03 및 S02, 공단 DMR |
| membrane | membrane_id, area, TMP, NDP, T, Q_f/Q_p/Q_c, rejection_i, mode, flux, CIP history | A01/A02/A03/S03 |
| 에너지·비용 | meter_id, boundary_id, power_kW, energy_kWh, electricity tariff, chemicals, disposal cost, currency/year | A01 README 검사 필요, O01 계산, Chandler 집계 |
| 폐기/재고 | reject flow, aqueous mass_i, adsorption/solid mass, export, discharge quality, storage capacity | S01/S02 및 ROC 저해 연구, O03 |

참고 URL: https://data.openei.org/submissions/6474 ; https://mhkdr.openei.org/submissions/649 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9436753/ ; https://doi.org/10.1016/j.dwt.2026.101772 ; https://doi.org/10.1039/D5EW00501A ; https://www.epa.gov/water-research/epanet .

snapshot에는 탱크 V/M, 배관 내 transport state, 막 F 및 B_i, 이온교환/흡착제 잔존 용량, CIP/배수 모드, pending 분석 결과와 시각, 누적 에너지·물·오염 부하, 정책 입력을 포함한다. restoration 전후 같은 사건 입력에서 값과 ledger가 일치하는지 측정한다. 미래의 분석 결과를 과거 의사결정에 노출하지 않는다.

### 7.2 실측 기반 시험 계획

| 시험 ID | calibration | 홀드아웃 및 정답 | 판정/현 상태 |
|---|---|---|---|
| T01 RO 정상 계수 | A03 한 반복/일부 압력 | 다른 반복·압력의 Cp_i/Jv | 공개 데이터 논문 및 파일 링크 확보, 실제 Excel 재현 미실시 |
| T02 동적 압력/유량 | A02 steady-state | ramping, 이후 sine/WEC; flux/유효 투과 염농도 | 실측 링크 및 정적 계산 완료, 연속 CSV 실행 미실시 |
| T03 CCRO 순환/배출·feed 변화 | A01 정상+개루프 | 다른 개루프, 제어 파일에서 관측 수질 및 처리량·에너지 열을 확인한 뒤 사용 | 공개 다운로드 링크 확보, 논문별 사건 매핑 not found |
| T04 실제 반도체 농도 spike | S02 정상 유입 및 unit process 계수 | +5/+50/+500 mg/L의 단계별 관측; 최종 +500의 TMAH 1.4/Ca 4.1/B 4.3 mg/L | 공개 보고 끝점 확보, 시간별 원자료는 request-only |
| T05 실제 반도체 막 열화/배제 저하 | S03 또는 S04 정상 막/운전 기간 | 별도 막 열화·CIP 전후 feed/permeate/retentate와 flux | 동시 측정 시계열 not found, S04 코드/원자료 미확인 |
| T06 농축수의 후단 실패 | 실제 ROC 유입 전의 처리장 상태 | ROC 도입 후 질산화·인 방류 관측 | 실측 보고 및 PDF 보충자료 확보, 원시 CSV not found |
| T07 공장 장부 | 동일 기간 시설 경계 | Chandler 회수/처리량·비용, A06~08 배출점 기록 | 시설 규모/집계 검산 후보, 제품수 수질 및 SEC 검증 불가 |
| T08 솔버 교차 검사 | O01 동일 feed·막·압력·면적 | O01 RO/ERD 출력과 자체 코드 | 계산 검증용, 실제 코드 실행 미실시 |
| T09 전달·수질 경로 | O02 Net3 + MSX | 혼합·이동 시간·수질 경보 | 계산 검증용, 실제 코드 실행 미실시 |
| T10 과포화·침전 | O03 Example 1 및 지정 DB | 물성·종별 분포·SI 및 고체수지 | 계산 검증용, 반도체 물질별 동역학 not found |

근거: T01 https://osf.io/pu5aj/ ; T02 https://mhkdr.openei.org/submissions/649 ; T03 https://data.openei.org/submissions/6474 ; T04 https://doi.org/10.1016/j.dwt.2026.101772 ; T05 https://doi.org/10.1016/j.jwpe.2026.109481 ; https://doi.org/10.1016/j.jwpe.2026.110790 ; T06 https://doi.org/10.1039/D5EW00501A ; T07 https://www.chandleraz.gov/sites/default/files/2021-22_Adopted_Budget_Book.pdf ; https://data.gov.tw/en/datasets/7529 ; https://echo.epa.gov/tools/data-downloads ; T08 https://watertap.readthedocs.io/en/1.5.0/technical_reference/flowsheets/RO_with_energy_recovery.html ; T09 https://usepa.github.io/WNTR/waterquality_msx.html ; T10 https://water.usgs.gov/water-resources/software/PHREEQC/documentation/phreeqc3-html/phreeqc3-63.htm .

### 7.3 보존과 품질의 합성 회귀 정답 — reduced rejection 테스트

[제안/계산: 실측 아님] 실제 반도체 T04/T05의 시간열을 확보하기 전에는 다음처럼 구조 검증만 한다. 기존 보고서의 단일 장치 시나리오를 반복하지 않고, 내부 순환을 포함한 외부 경계의 누적 질량과 처리용량을 시험한다.

가정: 단일 보존성 종, 외부 신규 유입 Qe=100 m³/h, 외부 Ce=10 또는 50 mg/L, 장치 회수율 y=0.8, 농축수 재순환 r=0.5. 장치 외부 신수와 재이용 feed는 서로 다르므로 이 시험의 Qe를 팹 전체 신수 취수와 동일시하지 않는다. 최대 장치 유량 115 m³/h, 가상 제품수 품질 한도 1 mg/L, 농축수 외부 처리량 상한 15 m³/h, 외부 농축 처리 농도 상한 200 mg/L로 가정. 모두 가상의 시험 값이다.

$$
Q_f=Q_e/[1-r(1-y)],\quad Q_p=yQ_f,\quad
Q_{\rm purge}=(1-r)(1-y)Q_f.
$$

$$
C_f=C_e\frac{1-r(1-y)}{1-r[1-y(1-R)]},\quad
C_p=(1-R)C_f,\quad
C_c=\frac{1-y(1-R)}{1-y}C_f.
$$

수지는 정상상태, 순간 막 저장/반응 없음에서 유도한다. 외부 잔차 $Q_e C_e-Q_p C_p-Q_{\rm purge} C_c=0$이어야 한다. 근거식 https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf .

| 경우 | 외부 Ce mg/L | R | 장치 Qf m³/h | 제품 Cp mg/L | 외부 농축 Cc mg/L | 판정 |
|---|---:|---:|---:|---:|---:|---|
| 정상 | 10 | 99% | 111.111 | 0.1786 | 88.5714 | 두 품질 및 용량 통과 |
| feed spike | 50 | 99% | 111.111 | 0.8929 | 442.8571 | 제품 적합, 농축 한도 위반 |
| 배제 저하 | 10 | 95% | 111.111 | 0.8654 | 83.0769 | 적합, 정상보다 제품 농도 상승 |
| 복합 spike+저하 | 50 | 95% | 111.111 | 4.3269 | 415.3846 | 양쪽 품질 불합격 |

모든 행에서 Qp=88.8889, purge=11.1111 m³/h로 외부 물수지가 닫힌다. 예를 들어 복합 사건은 $88.8889\times4.3269+11.1111\times415.3846\approx5000$ g/h로 외부 유입 질량과 같다. 표시 반올림으로 작은 잔차가 생긴다. 회수율은 같아도 품질은 다르다. 이 정상상태 정답은 연속 spike의 과도응답을 예측하지 않는다. 동적 시험에서는 탱크와 관로의 저장량을 포함하고, 입력 사건 후 도달시간·최고농도·회복시간을 비교해야 한다.

추가 음성 시험: r→1, R=1, Ce>0이면 보존성 용질의 외부 제거 경로가 사라지므로 유한 농도의 정상상태를 반환하지 않아야 한다. 유량 상한을 105 m³/h로 낮추면 위 모든 행은 장치 용량 위반으로 거부돼야 한다. 처리량을 줄여 물 수지·수질 조건을 만족시키더라도 동일 공정 수요를 충족했는지 검사한다. 이는 가상의 회귀 기준이지 실제 팹 안전 수치가 아니다.

### 7.4 농도 replay의 판정 지표

[제안] 관측 C 및 예측 C_hat의 단위 일치 후, 물질 i의 유효 측정값 n_i를 분모로 사용한다.

$$
MAE_i=\frac{1}{n_i}\sum_k|\hat C_{i,k}-C_{i,k}|,\quad
RMSE_i=\sqrt{\frac{1}{n_i}\sum_k(\hat C_{i,k}-C_{i,k})^2}
$$

$$
e_{{\rm peak},i}=|\max_k\hat C_{i,k}-\max_k C_{i,k}|,\qquad
e_{{\rm load},i}=\left|\sum_k(\hat Q_k\hat C_{i,k}-Q_k C_{i,k})\Delta t_k\right|.
$$

MAE/RMSE/peak의 단위는 해당 C 기준, load 오차는 g. 최고값 도달시각/초과 지속시간[h], 질량 잔차와 센서 관측 지연을 별도로 출력한다. 수질 판정 false negative rate는 실제 한도 위반 사건 중 모델/정책이 적합으로 분류한 건수의 비율; false positive rate는 실제 적합 사건 중 부적합 판정의 비율이다. 이벤트의 정의와 n을 먼저 고정한다. 분모가 0이면 미정의. 관측 부재를 적합으로 채우지 않는다. 외부 계측오차 시험의 참고: https://catalog.data.gov/dataset/dataset-for-testing-contamination-source-identification-methods-for-water-distribution-net .

LOD/LOQ 이하 자료는 숫자 0이 아니라 검열 관측으로 유지하고, 구간의 상한 및 불확실성에 따라 라우팅을 보수적으로 제한한다. 원자료에서 LOD를 확보하지 못했다면 별도 품질 플래그를 준다. 적합수 기준, 동적 농도 허용오차, 처리비 허용범위는 대상 팹 계약에서 사전 확정한다. 공인 보편 허용오차는 not found.

[실패 계약] 물질/물 수지 불일치, 음수 물량·질량, 한도 위반 물량을 적합 서비스로 청구, 처리장 수용 한도 초과, 무승인 경로로 전달, 기말 농축 폐기물을 미처리하여 얻은 가짜 절감은 가격이 낮아도 탈락시킨다. 실측 재생 원자료를 얻기 전에는 T04/T05를 실제 통과로 표시하지 않는다. 품질 제약/폐수 후단 근거: https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; https://doi.org/10.1039/D5EW00501A ; https://doi.org/10.1016/j.dwt.2026.101772 .

## 8. 연구 라이브러리에 적재할 순서 및 재현 패키지

[제안] 원자료를 모두 저장소에 커밋하는 것이 아니라, 출처별 권리와 실제 재현성이 검증된 것을 등록하고 파일은 불변 버전으로 외부 또는 사내 승인 저장소에 보관한다. 이 조사 자체에서는 대상 저장소의 코드나 데이터를 설치·변경하지 않는다.

| 순서 | 등록 및 실행 계획 | 성공의 증거 | 막히면 |
|---|---|---|---|
| P0 | A01 Global Meta Data+Dataset 1, A02 README+Steady-State, A03 OSF 데이터 확보 | 해시, 라이선스, 파일 구조/컬럼/단위, 실제 읽힌 행 수 | 접근·권리 오류를 별도 상태로 기록 |
| P1 | A03 및 A02 정적/동적 비교 | 보정 시트와 독립 홀드아웃, flux/Cp, 농도분극 비교 | 실측 입력 누락이면 예측 검증 보류 |
| P2 | A01 개루프 및 제어 시계열 | CCRO 사이클 water/solute ledger, 배출/전력·품질, restore replay | 관측이 없는 종과 성능을 명시 |
| P3 | WaterTAP, EPANET-MSX, PHREEQC 버전 고정 | 실행 환경 잠금, 모델별 입출력 JSON, solver status, 회귀 오차 | 환경·수렴·기능 제약 기록 |
| P4 | S01–S04 및 Gibson ROC의 원자료 요청; A06–A08 산업 자료 확보 | 동기화된 유량/종별 농도/막 상태/전력/후단 처리 관측 및 재사용 허락 | request-only 또는 not found를 유지 |
| P5 | 공장 수요 및 품질 계약으로 실제 검증 | 동일 초기·기말 조건, 품질 위반 없는 적합수·절수·에너지·비용 비교 | 전체 팹 정확도 승인 금지 |

재현 패키지의 추천 폴더(본 보고서의 제안; 실제 생성한 구조 아님):

    manifest.json                 # DOI, license, sha256, version, boundary
    raw/                          # 승인된 불변 원자료, 비공개 자료 제외
    schema/                       # units, species basis, detection limits
    transform/                    # 원 행 -> 표준화 행의 추적 가능 변환
    splits/                       # 사건/막 ID별 calibration / heldout
    cases/                        # measured / solver-oracle / synthetic 구분
    predicted/                    # 사전 동결 출력
    verdict/                      # quality gate, water/solute residuals, SEC
    environment.lock              # solver versions / options / seeds
    README.md                     # 재현 방법 및 알려진 결함

각 실험에서는 원본 데이터 해시와 예측 파일 해시를 구분하며, 원자료를 후처리했으면 변환식, 제외 사유와 대상 행 ID, 단위 변경을 기록한다. 데이터가 추후 수정돼도 종전 검증 결과를 조용히 덮어쓰지 않는다. CC BY 4.0 출처는 attribution·라이선스 링크·변경 표시를 보존한다. https://creativecommons.org/licenses/by/4.0/ . A03의 논문 라이선스와 raw 데이터 권리는 별도 확인한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC9436753/ .

[판정] 이번 조사에서 계산한 정상 막 홀드아웃 표와 합성 정상 수지 예시는 연구 보고서 내 계산이며, 원자료 기반 소프트웨어 실행이나 검증 합격 성과가 아니다. 실제 데이터 취득 후 각 T01–T10의 경계를 확인하고 독립 실측 및 다른 솔버의 결과를 별도로 관리해야 한다. 최종 채택 판정: 공개 자료 기반 부분 검증 suite 설계 채택 권고; 실제 반도체 팹의 종별 동적 재이용 loop 정확도, 최적 회수율, 유틸리티 절감 예측은 검증 보류.

## 9. 이 시각이 우리 사례에서 바꾸는 것 — 최종 출처 대응표

| 변경/권고 | 채택 범위와 남은 한계 | 근거 URL |
|---|---|---|
| 실제 동적 계측을 첫 기준 시험으로 도입 | A01 CCRO 개루프/정상/제어를 분리; 팹 전체 정답으로 사용 금지 | https://data.openei.org/submissions/6474 ; https://doi.org/10.1016/j.wroa.2024.100279 |
| 압력·유량 변동에 고정 A/B 및 변화 계수 비교 | A02 정상 보정, 램프 홀드아웃; 반도체 절대 계수 전이 금지 | https://mhkdr.openei.org/submissions/649 ; https://doi.org/10.3390/membranes15080243 |
| 붕소 등 물질별 계수 및 CP 가정 검증 | A03 반복/압력의 독립 검증, 원자료 사용권 확인 후 도입 | https://osf.io/pu5aj/ ; https://doi.org/10.1016/j.dib.2022.108538 |
| 전처리, 막 성능, 화학적 과포화의 상태를 분리 | SDI와 이온 제거를 동일시하지 않음; 장기 파울링 계수는 not found | https://data.mendeley.com/datasets/jvg8bnfz9f/1 ; https://www.usgs.gov/software/phreeqc-version-3 |
| WaterTAP은 정상상태 계산 기준으로 도입 | 0D/1D 및 비용, 실시간 열화/홀드업은 별도 구현 | https://github.com/watertap-org/watertap ; https://watertap.readthedocs.io/en/stable/technical_reference/unit_models/reverse_osmosis_0D.html |
| 공통 배관·다종 수질의 전달 시험을 분리 | EPANET/MSX의 계산 결과를 이용하되 실제 막 제거율 검증은 아님 | https://www.epa.gov/water-research/epanet ; https://github.com/USEPA/EPANETMSX ; https://usepa.github.io/WNTR/waterquality_msx.html |
| 농축수의 외부 처리 능력을 정책의 하드 제약으로 추가 | 실제 ROC의 생물 처리 저해 근거; 팹별 임계값은 추가 계측 | https://doi.org/10.1039/D5EW00501A ; https://www.rsc.org/suppdata/d5/ew/d5ew00501a/d5ew00501a1.pdf |
| 산업 경계의 회수율·비용·방류수질을 별도 시험 | 집계 장부만 검산; 캠퍼스 총전력으로 RO SEC 추정 금지 | https://www.chandleraz.gov/sites/default/files/2021-22_Adopted_Budget_Book.pdf ; https://www.exploreintel.com/ocotillo?v=8e3ea34 ; https://data.gov.tw/en/datasets/7529 ; https://echo.epa.gov/tools/data-downloads |
| 실제 반도체 spike/배제 저하의 원시 시계열을 우선 요청 | 공개 끝점과 request-only raw 구별, 745일 연구의 코드·자료 공개 미확인 | https://doi.org/10.1016/j.desal.2025.119115 ; https://doi.org/10.1016/j.dwt.2026.101772 ; https://doi.org/10.1016/j.jwpe.2026.109481 ; https://doi.org/10.1016/j.jwpe.2026.110790 |
| 절수 후보는 보존·품질·서비스·후단 능력을 통과해야만 비교 | 합성/솔버/실측 검증의 승격을 분리, 동시 공개 팹 원자료 not found | https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; https://data.openei.org/submissions/6474 ; https://doi.org/10.1039/D5EW00501A |

