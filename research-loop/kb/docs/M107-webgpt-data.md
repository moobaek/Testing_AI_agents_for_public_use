---
id: M107-webgpt-data
question_id: M107
domain: manufacturing-processes
source: webgpt-data
title: 자용로의 정광 물질수지와 열수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — COPPER_FLASH_SMELTER 행의 공정 모델·실측 연결 한계
---
# M107 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M107 추가 연구보고서 — 동 자용제련 매트 수율: 재사용 가능한 데이터와 검증 자산

조사일: 2026-11-29. 범위: 황화동 정광의 flash smelting furnace(FSF), 매트·슬래그·가스·분진 분기와 공급 물질수지. 기존 일반 조사에서 이미 제시한 INCO Copper Cliff, Atlantic Copper, 2020년 0.5 atm 상평형 및 표준 목록을 반복하지 않고, 추가 데이터 자산의 입수·재사용·검증 범위를 감사한다. 기존 파일을 GitHub 플러그인으로 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M107/webgpt.md, 당시 blob 59cba451e8f8adc28a79e1fda7742a019ebbf0a0). Deep Research 미사용.

## 0. 결론 — 전체 공정의 공개 정답지와 부분 물성의 공개 정답지는 다르다

가장 가치 있는 신규 발견은 Aidar Argyn의 2008년 METU 석사논문이다. 터키 Samsun Eti-Bakır의 2007년 12월~2008년 5월에 걸친 **월별 산업 집계 6건**과 같은 기간의 프로그램 계산 6건, 알고리즘 부록을 공개한다. 이 자료는 매트 질량, Cu 품위, 정광 종류별 투입·분석값, 플럭스·연료·분진·공기·배가스를 동시에 비교할 수 있어 기존 M107 자료의 보완재다. 다만 원시 센서 이력이 아니며, 데이터 재배포/소스 코드의 오픈소스 라이선스는 not found. 실제 매트 수율 예측에 사용할 경우 미계측 산소·재고·열손실을 명시해야 한다. 원문: https://open.metu.edu.tr/handle/11511/17710 ; https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf (부록 A, C).

더욱 중요한 발견은 본 조사에서 위 6개월의 공개 표를 구리수지로 재검산했을 때 처음 네 달의 표상 상대 잔차는 절댓값 0.027% 미만인 반면, 2008년 4월과 5월에는 각각 약 -0.925%, -3.296%라는 점이다. 닫히는 월도 계량값의 독립성이나 불확도를 입증하지는 않는다. 닫히지 않는 월은 임의 보정하지 말고 독립 검증의 데이터 품질 사례로 남긴다. 수치의 출처 및 계산은 3절.

2024년 Tian 등의 논문은 Cu-Fe-O-S-SiO₂-Al₂O₃-CaO 계에서 매트와 슬래그를 시료 ID로 연결할 수 있는 20쌍의 평형 조성 및 표준편차를 제공한다(CC BY 4.0). 이는 화학적 Cu 분배와 CaO 효과의 별도 검증에 적합하며 실제 로의 출탕량이나 동반 손실을 검증하지는 못한다. https://doi.org/10.3390/su16020890

결론적인 채택 계층(제안):

| 검증 계층 | 재사용 자료 | 판정 |
|---|---|---|
| V0 코드/단위/물질 보존 | 화학량론으로 만든 합성 fixture, JANAF의 순물질 열화학 참고값 | 구현 테스트 가능 |
| V1 화학 평형·분배 | Tian 2024의 20쌍, Chen 2020의 0.1 atm 자료 | 실험 조건 한정 부분 검증 가능 |
| V2 공정 전체 집계 | Eti-Bakır 월별 6쌍, 기존 INCO/Atlantic Copper | 일부 관측량·수지 재현 가능, 완전 독립 예측은 보류 |
| V3 과도응답·실제 시간 tick | 동기화된 feed–O₂–탭–가스–냉각–재고 이력 | 공개 적격 데이터 not found |
| V4 공장 전체 유틸리티 규모 | Zenodo의 LCI, 독일 UBA 운전 자료 | 규모/경계 상식 점검, FSF 매트 수율 검증 불가 |

여기서 [확립]은 보존법칙이나 특정 조건의 관측값, [통상]은 실제 보고된 모델링·계측 방법, [조건부]는 추정·공정 의존·독립성이 확인되지 않은 결과, [제안]은 이 프로젝트의 판단 규칙과 자체 유도식이다. not found는 이번 공개 검색에서 확인하지 못했다는 의미이며 비존재의 증명이 아니다.

## 1. 자료 탐색과 재사용 계약

### 1.1 검색 방법 및 범위

영어·중국어 질의로 copper flash smelting, matte grade, material/heat balance, industrial data, dataset, supplementary, code, benchmark, flash furnace, copper matte slag equilibrium, 铜闪速熔炼、冰铜品位、物料平衡、离线数学模型를 조합하여 대학 저장소, 학술 출판사, 정부 기술보고서, GitHub, Zenodo 및 NIST 공식 페이지를 찾았다. 원 논문과 PDF의 검색 가능한 본문 및 표를 열어 확인했다. Eti-Bakır 및 Tian, UBA PDF의 스크린샷 요청은 웹 도구의 cache miss로 실패했다. 따라서 표 수치는 반환된 텍스트 표를 근거로 사용하며 최종 기계 판독용 데이터셋에 옮기기 전에 원 PDF의 시각적 재대조가 필요하다. 일부 MDPI/Zenodo/PMC 본문 직접 요청은 429 또는 접근 제한이 있었으므로 검색에서 반환된 표·기관본 또는 메타데이터에 의존한 곳을 표시한다. 파일을 직접 다운로드하여 프로그램을 실행하거나 원자료를 전부 전사한 것은 아니다. 검색 결과의 재사용성은 아래에서 권리와 접근성을 분리한다.

### 1.2 근거 카드 형식 [제안]

각 자료는 source_id, full_url, author/year, revision, table/page, acquisition_date, license_document, license_data, license_code, boundary_id, measured_or_calculated, aggregation_interval, units, denominator, input_fields, withheld_outputs, uncertainty, missing, checksum, admissible_use를 기록한다. 논문 공개 열람, 데이터 재배포, 소프트웨어 사용·수정·배포 허용은 서로 다른 속성이다. 이번 보고서의 derived 수치와 합성 사례는 공개 표 또는 수식으로부터 생성한 것이며 원시 기록으로 등록하지 않는다. 라이선스가 확인되지 않은 자료는 URL 및 위치와 최소한의 계산·인용만 보존하고 원자료 번들링을 보류한다.

## 2. 신규 자산 목록: 입수 방법·권리·규모·검증 가능성

| ID | 자료 및 출처 | 얻는 법 / 권리 / 규모 | 검증 가능 | 한계 또는 확인된 결함 |
|---|---|---|---|---|
| D01 | Argyn, A. (2008), METU M.Sc., Material and Heat Balance Calculations of Eti-Bakır Plant by Computer. https://open.metu.edu.tr/handle/11511/17710 | index.pdf 다운로드. 논문 128쪽(본문 표기), 6개월 산업표 A.1–A.6, 계산표 A.7–A.12, C 알고리즘. 명시적 데이터/코드 라이선스 not found | 매트 월 합계, 품위, 구리 장부, 공정·연료 입력의 비교, 계산식 역구현 참고 | 4/5월 Cu 잔차, 기기별 불확도 및 동기 시계열 없음, 분진 Cu가 일정값으로 기재, 공기 경계 다름 |
| D02 | Tian, M.; Wang, Qiongqiong; Wang, S.; Wan, X.; Wang, Qinmeng; Guo, X. (2024), Sustainability 16(2), 890. https://doi.org/10.3390/su16020890 | HTML/PDF Table 2–5, 논문 13쪽, 20개 시료의 매트/슬래그 쌍. CC BY 4.0, 데이터는 본문에 포함된다고 명시. 별도 기계 판독 CSV/실험점별 raw EPMA not found | 실리카 포화 평형 조성, Cu 분배, CaO 조건 변화, 표준편차 | 실험실 평형, 소량 및 정해진 가스분압, 전체 로 출탕량·열손실·침강 검증 불가 |
| D03 | Chen, M.; Avarmaa, K.; Klemettinen, L.; Shi, J.; Taskinen, P.; Jokilaakso, A. (2020), Metallurgical and Materials Transactions B 51, 1552–1563. https://doi.org/10.1007/s11663-020-01874-0 | Aalto 기관본 PDF 1.13 MB, CC BY; https://research.aalto.fi/en/publications/experimental-study-on-the-phase-equilibrium-of-copper-matte-and-s/ ; 전문 Tables I–II 및 실측 상조성 표/그림. 별도 CSV 및 독립 실험 수의 전수 확인 not found | 0.1 atm SO₂에서 가스 설정–조성 관계, 평형 시간 의존성 | 기존 보고서의 0.5 atm 논문과 같은 연구계열이므로 완전히 독립적인 연구팀 아님, 평형 실험만 검증 |
| D04 | Rentz, O.; Krippner, M.; Hähre, S.; Schultmann, F. (1999), Report on Best Available Techniques (BAT) in Copper Production, DFIU/UBA 최종 초안, https://www.umweltbundesamt.de/sites/default/files/medien/publikation/long/2560.pdf | PDF §3.1.1.1, Table 3-2 인쇄면 272쪽. 1개 제련소의 전형적 범위/집계, 파일 바이트 및 데이터 재배포 라이선스 not found | 고품위 운전창 및 공기/슬래그 조성의 규모 점검 | 본문과 표 공기 유량 수치의 기준 차이 미해결, 동기 feed와 매트 질량 미공개, 전체 수지 불가 |
| D05 | Lai, F. (contact), 2025, Zenodo v1, Life cycle inventories of global metal and mineral supply chains. https://doi.org/10.5281/zenodo.15075067 ; 연계 논문 Lai et al. (2026), Resources, Conservation and Recycling 226, 108709. https://doi.org/10.1016/j.resconrec.2025.108709 | https://zenodo.org/records/15075067 에서 Cu_LCIs_BW_Final_v2.xlsx (87.2 kB, MD5 bb3adfa4acddc29c354df6671b148a24), 전체 공개 파일 1.7 MB. CC BY 4.0. 전체 연구 212 LCI/47개 금속 및 흑연, PGM 8개 비공개 | 동 생산 공급망 유틸리티/환경 장부의 규모 점검, Brightway 형식 재사용 | FSF+후속 정련 경계일 수 있음. 이 조사에서 실제 xlsx 셀은 미열람, 특정 항목의 값·행 수 not found. 산업 타임라인이 아님 |
| D06 | Sibarani, D.; Kuva, J. (2020), Metal discs, Fairdata. https://doi.org/10.23729/73f17c08-6040-4c2e-94a9-793efa9faf94 ; Sibarani, Hamuyuni, Luomala, Lindgren, Jokilaakso (2020), JOM 72, 1927–1934 | https://research.aalto.fi/en/datasets/metal-discs/ ; https://etsin.fairdata.fi/dataset/177167b2-56ed-4b03-bdb2-55579c215cb1 ; 요청 fairdata-pas@gtk.fi, preview https://doi.org/10.23729/eb1eeec0-8fd9-4ce9-a1c2-76792d7103e5 ; 3종 시료 XCT, 용량 not found, 라이선스 unspecified | 응고된 매트/슬래그 미세구조, 포함물과 열물성 연구의 보조 근거 | 조건부 접근. 고온 용융 평형·매트 생성 수율·동적 분리 계수와 동일하지 않음 |
| D07 | Lichovník, M. (2025), copper slags quantitative mineralogy companion dataset, Zenodo. https://zenodo.org/records/14769822 | v1, CC BY 4.0; 참조물질 분석, 입도, XRD 등 시트. 파일 크기·전체 행 수 이번 검색 not found | 슬래그 고체 광물/원소분석 데이터 처리 검증 | 제련소 유입–유출 짝 데이터 아님; 용탕 매트 회수율로 환산 불가 |
| D08 | NIST-JANAF Thermochemical Tables, SRD 13, 1998, https://doi.org/10.18434/T42S31 | https://janaf.nist.gov/ ; https://janaf.nist.gov/janaf4pdf.html ; 1,700종 이상(도움말 https://janaf.nist.gov/help.html), 순물질 종별 표. NIST SRD 권리 조건 적용, 전체 재배포 허용 not found | 종별 기준 엔탈피·열용량·온도보간 검산 | 순물질 표가 다성분 매트/슬래그의 활동도나 초과혼합 엔탈피를 제공하는 것은 아님 |
| S01 | Otis, R.; Liu, Z.-K. (2017), pycalphad, Journal of Open Research Software 5(1), 1. https://doi.org/10.5334/jors.140 | https://github.com/pycalphad/pycalphad ; https://pycalphad.org/docs/latest/ ; pip install pycalphad, MIT. 고정 버전 압축 크기 및 전용 FSF test 수 not found | TDB/DAT 기반 다상 Gibbs 최소화, 상 생성/소멸 수치 비교 | 공개 솔버와 이 공정 전용 검증 DB는 별개; Cu-Fe-S-O-Si 전체 비이상 용액의 재배포 가능 DB not found |
| S02 | Piro, M.H.A.; Simunovic, S.; Besmann, T.M.; Lewis, B.J.; Thompson, W.T. (2013), Computational Materials Science 67, 266–272. https://doi.org/10.1016/j.commatsci.2012.09.011 | https://github.com/ORNL-CEES/thermochimica ; BSD-3-Clause, Fortran, BLAS/LAPACK, make test 및 ./run_tests. 저장소에 data/inputs/outputs/test. 정확한 배포 크기·FSF 전용 test 수 not found | 독립 평형 솔버, 원소수지와 T/P/조성 인터페이스, JSON 출력 | 실시간 용탕 거동이 아닌 평형 계산. 데이터 파일의 별도 권리 및 동일 DB 지원 확인 필요 |
| S03 | FactSage FTsulf/FToxid/FactPS, https://www.factsage.com/facthelp/FSNew_Databases.htm ; https://www.crct.polymtl.ca/fact/documentation/FSData.htm | 상업용 데이터베이스 문서 공개; 솔버/DB 취득은 해당 계약. DB 파일 크기/재배포 권리 not found | 라이선스 확보 시 평형 비교용 독립 계산 기준 | 오픈소스 아님, 산업 측정 정답도 아님; DB/모델 버전 및 상 선택 영향 |
| P01 | Ren et al. (2025), Transactions of Nonferrous Metals Society of China 35(12), 4281–4293, https://doi.org/10.1016/S1003-6326(25)66944-5 | https://tnmsc.csu.edu.cn/EN/10.1016/S1003-6326%2825%2966944-5 ; 초록과 서지 확인; 출판사는 Creative Commons 공개로 표시하나 세부 라이선스 종류/원자료 크기/실행 코드 not found | 평형 계산과 기계적 동반 보정의 분리 필요성을 확인하는 보고된 숫자 | 완전한 입력표나 불확도·재현 패키지 확보하지 못함; 직접 benchmark fixture 등록 보류 |

별도 독립 경쟁/대회에서 동기화된 FSF feed, O₂, 매트·슬래그 질량·품위와 판정 스크립트를 함께 배포한 사례: not found. 전용 Kaggle/UCI/Zenodo 공정 시계열 및 완전한 FSF 오픈소스 공정 코드(물성 DB 포함): not found. 일반 CALPHAD 솔버 또는 슬래그 분석 데이터가 존재한다는 사실로 이 공백을 메우지 않는다.

## 3. 최우선 산업 데이터 — Eti-Bakır 6개월 수지 감사 (a,d)

### 3.1 원자료 위치, 측정 성격, 입수 절차

Aidar Argyn (2008), Middle East Technical University, 석사논문, pp. 51–83 물질/열수지, pp. 97–100 비교, Appendix A pp. 113–118 산업 6개월 및 계산 6개월, Appendix B pp. 119–123 X-ray analysis, Appendix C pp. 124–128 알고리즘. 기관 레코드 https://open.metu.edu.tr/handle/11511/17710 ; 전문 https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf .

[확립/조건부] 논문은 공장 자료를 이용한 Visual Basic–Excel 프로그램을 기술한다. Table 4.1에 정광/슬래그 정광/플럭스/분진/갈탄/천연가스/매트/슬래그/출구 분진의 대표 조성을 제공한다. 부록 A.1–A.6은 Industrial data로 명시하지만 원시 유량계 로그인지, 보정된 생산 장부인지, 산술 역산이 섞였는지는 개별 셀별로 확인되지 않는다. 매트·슬래그·분진 질량 및 조성의 기기 교정 성적, 분석 반복 수, 월말 로 재고, 측정 공분산, 각 월 산소 농도는 not found. Table 3.1의 전형 운전 범위와 월별 실제 계측값을 혼합하지 않는다. 출처 위 PDF pp. 42–47, 51–59, 97, 113–118.

입수 시 PDF의 A.1–A.6만 observed_reported로, A.7–A.12는 author_calculated로 분리하고 표 안의 빈칸을 null로 둔다. 예를 들어 분진 22% Cu가 모든 달의 출입에 기재되어 있다는 것이 독립 시료에서 정확히 같은 Cu 농도를 측정했다는 증거는 아니다. 플럭스·갈탄의 월별 미분석 Cu를 확정 0으로 바꾸지 않는다. 부록 A 월별 입력 정광의 합에는 slag concentrate를 포함하므로 신선 원광 분모가 아니다.

### 3.2 6개월 수율과 Cu 수지 재계산

[제안/자체 계산] 본 표는 원자료의 단순 재출력이 아니라 각 달 원료 종류별 질량·Cu 분석값을 곱해 더하고 출력도 같은 방식으로 합산한 파생 데이터이다. 분진 Cu 질량은 원표 기재 22%를 적용했다. 그 외 Cu 미분석 입력(플럭스·갈탄 등), 배가스 기체상 Cu, 재고 변화는 포함하지 않은 **부분 잔차**다.

$$
F_b=\sum_{i\in\{Kure,MurgulConc,MurgulOre,SlagConc\}}m_i,\quad
C_{in}^{listed}=\sum_i m_i x_{Cu,i}+m_{dust,in}\,0.22
$$

$$
C_{out}^{listed}=M_m G_m+M_s G_s+m_{dust,out}\,0.22,\quad
r_{Cu}=C_{in}^{listed}-C_{out}^{listed},\quad
\delta_{Cu}=100r_{Cu}/C_{in}^{listed}
$$

$$
Y_b=M_m/F_b,\quad R_{Cu,m}^{listed}=M_mG_m/C_{in}^{listed},\quad
D_{app}=G_m/G_s.
$$

m, M, F 단위 t/월, x와 G는 t Cu/t stream(표의 wt%/100), C와 r은 t Cu/월, δ와 100R은 %, Y_b는 t matte/t concentrate blend(슬래그 정광 포함, 별도 투입 분진·플럭스·연료 제외), D_app는 무차원. 명칭 app는 벌크 출력 조성에서 유도한 값으로 화학 평형 D_eq와 구분한다. 입력 분모가 다르므로 기존 보고서의 신선 건조 정광 수율과 직접 비교 금지. 건량 보정 및 외부/내부 분진의 경계 정의는 원표에서 재구성 가능한 수준을 넘어서는 부분이 있어 not found로 기록한다.

| 월(표) | F_b (t) | M_m (t) | Y_b (t/t) | Cu 입력(t) | Cu 출력(t) | r_Cu (t) | δ_Cu (%) | R_Cu,m (%) | D_app |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2007-12 A.1 | 16685.11 | 6988.33 | .41884 | 3476.09 | 3476.63 | -0.54 | -0.0156 | 83.41 | 17.07 |
| 2008-01 A.2 | 20304.02 | 8260.37 | .40683 | 4220.89 | 4222.00 | -1.11 | -0.0263 | 85.80 | 26.90 |
| 2008-02 A.3 | 20334.88 | 8557.55 | .42083 | 4310.70 | 4310.10 | +0.61 | +0.0141 | 87.75 | 34.80 |
| 2008-03 A.4 | 23076.14 | 9751.00 | .42256 | 4862.96 | 4863.01 | -0.05 | -0.0011 | 89.09 | 48.82 |
| 2008-04 A.5 | 22248.18 | 9639.00 | .43325 | 4720.36 | 4764.01 | -43.65 | -0.9247 | 89.44 | 46.11 |
| 2008-05 A.6 | 21309.22 | 10017.00 | .47008 | 4664.79 | 4818.56 | -153.77 | -3.2964 | 92.92 | 48.62 |

모든 표의 원자료: Argyn (2008), pp. 113–115, A.1–A.6, https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf ; 계산은 본 조사에서 JavaScript로 수행, 표시 반올림. 앞 네 달의 수지 일치는 매우 강하지만 데이터의 독립성까지 증명하지 않는다. 4월/5월은 배출 Cu가 더 큰데, 미기재 입력, 로 내 Cu 재고 감소, 집계 기준 불일치, 샘플링/기기 오차, 인쇄나 전사 오류 가능성을 구별할 자료가 없다. 특정 원인 단정 not found. 특히 4월 표에는 Murgul Ore 및 Slag Conc.의 질량이 동일하게 2433.87 t로 기재되어 있어 원 PDF 대조 대상이지만, 동일값이 곧 오류임을 의미하지는 않는다.

물질수지 조정 전에 반드시 원표(raw_reported)와 파생표(derived)를 보존한다. 폐쇄를 위해 출력량을 다시 맞춘 데이터(reconciled)는 검증 정답으로 쓰지 않는다. 모든 입력/출력 Cu 질량이 독립 측정된 것인지 not found. 이 사례는 폐쇄 잔차를 먼저 공개하는 데이터 품질 시험으로 유효하다.

### 3.3 공정 계측에서 새로 배울 수 있는 것

[통상] Eti-Bakır는 반응용 공기와 연료연소 공기를 분리하는 계산, 건조 정광의 연속 이송, 분진 회수·재투입, 탭 슬래그의 후속 부유선별을 기술한다. Table 3.1에 공급 35–40 t/h, 반응용 공기 온도 350–400°C, 배가스 SO₂ 8–12%, 매트 품위 45–50%, 슬래그 Cu 0.8–2%가 제시된다(현장 전형 범위, 동시에 측정된 독립 시계열이 아님). Appendix A에서 41.49–44.43 wt% 매트와 최대 2.43 wt% 슬래그 Cu가 보이므로 전형 범위를 절대 물리 법칙으로 사용하지 않는다. 동일 출처 §3.2.2, Table 3.1 및 A.1–A.6: https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf .

[제안] 공정 경계와 검증에 필요한 관측 계약:

| 스트림 | 필수 필드(계측 제안) | Eti-Bakır 공개 수준 |
|---|---|---|
| 정광·슬래그 정광 | 총질량 kg, 습량/건량, Cu/Fe/S/Si 원소, 광물별 질량분율, 시간정렬된 대표 시료 | 월 질량 및 일부 Cu/Fe/S/SiO₂, Table 4.1 대표 조성; 월별 수분·광물과 기기 불확도 not found |
| 플럭스·갈탄·가스연료 | kg 또는 Nm³, 조성, 수분, 온도, 발열량, 각 feed clock | 월 총량, 대표 조성; 월별 분석과 오차 not found |
| 산소 및 공기 | 산소 순도 y_O2, 가스별 적산 유량, 표준 T/P와 습도, 공정·연료·누설 공기 분리 | process air 체적, 모델의 연소별 공기량; 월별 산소 순도 및 실제 연료별 공기 not found |
| 매트·슬래그·분진 | 탭 질량, 시료/분석값, 온도, 재고 시작·종료, 회수 루프 | 월 합계, 일부 assay; 탭별 기록/재고/오차 not found |
| 배가스 | 동일 단면 총유량, O₂/SO₂/N₂/CO₂/H₂O, 먼지, 온도/압력/습도 | 월 체적 및 전형 SO₂, 동시 월별 성분 및 단면/표준조건 불확도 not found |
| 열교환·전력 | 냉각수 유량·ΔT, 벽면 열손실, 연료 사용량, 초기/종료 용탕 엔탈피 | 계산식 및 연료 총량; 독立 열손실·온도 시계열 not found |

출처: Argyn (2008), Tables 3.1, 4.1, A.1–A.12 및 §§4.2, 5.2, https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf . 계측 제안과 표의 사실을 구별한다.

### 3.4 프로그램 재현 자산과 원문의 주의점

Appendix C는 Visual Basic 알고리즘을 인쇄한 형태다. 별도 .xls/.bas 실행 파일, 버전 고정 저장소, 원자료 자동 판독 스크립트 및 라이선스: not found. 따라서 코드 전체를 복제하지 말고 식을 독립 구현한 뒤 논문의 A.7–A.12 결과를 비교하는 것이 바람직하다. Chapter 4에서는 97% Cu 회수를 매트 산정의 가정으로 사용하고, 특정 슬래그 SiO₂/Fe 질량비 0.7, 반응 과잉공기 5%, 출구/입구 분진비 1.15 등을 사용한다. 이들은 독립 실험에서 추정된 범용 계수가 아니다. 원문의 매트 질량 식은 1000 kg/t concentrate 기준, Cu 19.62 wt%, 목표 매트 45 wt%를 주면 약 423 kg/t이 되는 역문제식이다. 실제 목표와 관측 매트 품위를 예측기 입력으로 쓰는 경우 독립 순예측이 아니다. §5.7은 저품위 매트 45% Cu 및 해당 설비 조건에 맞춘 프로그램임을 명시한다. 출처 https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf (§§4.1.1–4.1.10, 5.7, Appendix C).

Table 5.4에서 저자는 평균 산업 집계와 계산 매트 질량의 차이를 0.44%로 보고한다(8868.88 대 8829.42 t), 슬래그는 6.53%, off-gas는 4.9%. 이를 독립 정확도라고 해석할 수 없다. 6개월에 대한 평균 비교 및 현장 기반 가정으로 만든 모델이고, 비교표의 process air는 계산표의 전체 air blast와 분모/경계가 다르다. Table 5.2의 air blast는 process + 연료연소분의 합인데 Table 5.4의 비교 계산값은 process + lignite combustion에 해당하는 것으로 산술상 확인된다(천연가스 연소분 제외). 원문 수치를 자동 수집할 때 이 차이를 필드명/경계로 저장한다. 출처 위 PDF Tables 5.1–5.4, pp. 97–99.

[자체 계산] D01의 월별 벌크 D_app 범위 17.07–48.82와 출구/입구 분진비 1.077–1.166(표 기재 질량으로 계산)은 저품위 현장 보정의 후보일 뿐, V1 평형계수로 고정하지 않는다. 2008년 4~5월은 구리수지 결함이 있어 추정값을 직접 보정에 넣지 않는다. 모든 달의 반응 시간 및 독립적으로 계측한 분진 발생율·동반 액적률·열손실의 신뢰구간 not found.

## 4. 화학 평형의 재현 패키지 — 독립 연구팀의 20쌍 데이터 (b,c)

### 4.1 Tian et al. (2024) 데이터 구조 및 실험 범위

Miao Tian, Qiongqiong Wang, Songsong Wang, Xingbang Wan, Qinmeng Wang, Xueyi Guo (2024), Multiphase Equilibrium Relationships between Copper Matte and CaO-Al2O3-Bearing Iron Silicate Slags in Combined Smelting of WEEE and Copper Concentrates, Sustainability 16(2), 890, https://doi.org/10.3390/su16020890 ; https://www.mdpi.com/2071-1050/16/2/890 ; 공개 PDF 사본 https://www.wisdomlib.org/uploads/journals/mdpi-sust/2024-volume-16-issue-2--2071-1050-16-2-890-.pdf .

[확립(조건 한정)] 1300°C, pSO₂=0.1 atm, silica/tridymite 포화, Al₂O₃ 약 5 wt%, CaO 명목 5 또는 10 wt%의 실험. Table 2는 목표 매트 품위별 CO–CO₂–SO₂–Ar 공급 및 목표 산소·황 분압을, Table 3은 EPMA 검출한계를, Tables 4–5는 같은 20개 sample ID의 상조성 및 표준편차를 제공한다. Table 4/5의 정규화된 산화물 및 Cu/S 원소 컬럼은 서로 중복될 가능성이 있으므로 원소/산화물 basis를 구분한다. Table 4 원 분석합은 97.08–100.66 wt%이다. 이 자료의 처리에서는 unknown 잔량을 억지로 S/Fe에 배분하지 않고 원 분석합도 함께 보관한다. 본문 Data Availability Statement는 데이터가 논문 내에 있다고 설명한다. CC BY 4.0. 원시 EPMA 점별 측정/공분산/질량수지용 전체 상량 not found.

[확립(표 수치)] Tables 4–5에서 Cu matte 59.90–76.23 wt%, 용해 Cu slag 0.21–0.88 wt%이다. CaO 약 5% 계열과 약 10% 계열을 분리하면 단순 전역 D가 부적절함을 검산할 수 있다. 표의 계산된 lg[p(O₂)/P°] 범위는 -8.14~ -7.58, P°는 논문 기준압력이다. 유입 가스 혼합 설정으로 계산된 pO₂를 직접 실측된 로의 pO₂로 취급하지 않는다. 출처 위 논문 Tables 2–5.

$$
D_{Cu}^{eq}=\frac{x_{Cu,m}}{x_{Cu,s}^{diss}}.
$$

분자·분모의 x는 각 상의 Cu 질량분율, D 무차원. D는 Cu 원소의 상별 질량농도 비이지 Cu의 매트 회수율이 아니다. 아래는 일부 시료의 원표 값과 본 조사 산출 예이다.

| 시료 ID | log10(pO₂/P°) | CaO 명목 wt% | Cu matte wt% | Cu slag wt% | D_eq(계산) |
|---|---:|---:|---:|---:|---:|
| 1 | -8.14 | 5 | 59.90 ± .60 | .33 ± .03 | 181.5 |
| 4 | -8.07 | 5 | 62.17 ± .37 | .32 ± .04 | 194.3 |
| 10 | -7.58 | 5 | 75.73 ± .18 | .88 ± .06 | 86.1 |
| 11 | -8.14 | 10 | 63.11 ± .29 | .21 ± .04 | 300.5 |
| 13 | -8.07 | 10 | 66.39 ± .35 | .25 ± .05 | 265.6 |
| 20 | -7.58 | 10 | 76.23 ± .24 | .79 ± .04 | 96.5 |

출처: https://doi.org/10.3390/su16020890 , Tables 4–5, 계산은 분자/분모 그대로 나눔. ±는 논문의 분석 표준편차이지 전체 계측 정확도/신뢰구간/공장 운전 변동이 아니다. Table 3의 Cu EPMA 검출한계는 매트 309 ppm, liquid slag 219 ppm; 219 ppm=0.0219 wt%. 검출한계는 표준불확도와 다른 개념이며, 0.21 wt% 수준에서도 분모의 측정 불확도가 D의 오차에 크게 영향을 준다.

[제안] pO₂, T, pSO₂, 포화상, Al₂O₃ 및 CaO를 키로 사용하여 보간하되 매트 품위 자체가 정답인 예측에서는 실측 매트 품위를 입력 피처로 사용하지 않는다. 20개 시료를 무작위 행 분할하면 같은 가스 조성·같은 명목 플럭스 조건의 반복 시료가 학습과 검증에 동시에 들어갈 수 있다. 조건별 그룹을 통째로 분리한다. 5% CaO 계열을 교정, 10% 계열을 다른 조성 조건의 challenge로 사용하는 경우 5% 자료만으로 CaO 효과를 학습할 수 없다는 점을 명시한다. CaO 계수는 독립 DB/다른 연구의 데이터에서 미리 정하거나 해당 결과를 외삽 실패 사례로 둔다. 이 실험의 포화조건·온도·분압을 벗어난 범용 D 계수 not found.

### 4.2 비교할 다른 공개 실험: Chen et al. (2020)

Chen, Avarmaa, Klemettinen, Shi, Taskinen, Jokilaakso (2020), Metallurgical and Materials Transactions B 51, 1552–1563, https://doi.org/10.1007/s11663-020-01874-0 ; https://link.springer.com/article/10.1007/s11663-020-01874-0 .

[확립(실험 조건)] 약 0.1 g 매트와 같은 양의 슬래그, 1300°C, SO₂ 분압 0.1 atm, 고순도 혼합 가스, 실리카 도가니, 가스 질량유량 제어기, 보정 S형 열전대, 급랭 후 EPMA. 실험은 2, 4, 6 h 평형화 비교를 포함한다(Fig.2). 이 시간을 산업용 반응/침강 시간상수로 가져오지 않는다. 재료/가스 표와 실측 상조성, 온도 및 조성 기준을 별도로 추출한다. 기관본 CC BY, 파일 1.13 MB: https://research.aalto.fi/en/publications/experimental-study-on-the-phase-equilibrium-of-copper-matte-and-s/ .

Tian의 조건에서 Chen의 독립 자료와 비교할 때 CaO/Al₂O₃, SiO₂ 포화, 가스분압을 동일하게 맞추어야 한다. 두 연구의 조건을 동일하다고 가정한 평균 D는 부적절하다. 추가로 기존 보고서가 이미 인용한 spinel 포화 연구는 기관본 라이선스가 CC BY-NC-ND로 기재되어 있어 상업 게임/라이브러리 재배포에 공개 열람과 별개의 제약이 있다. 원문: Chen, Avarmaa, Taskinen, Michallik, Jokilaakso (2023), Mineral Processing and Extractive Metallurgy Review 44(4), 313–324, https://doi.org/10.1080/08827508.2022.2047966 ; https://research.aalto.fi/en/publications/investigation-on-the-matteslagspinelgas-equilibria-in-the-cu-fe-o/ . 기존 출처이므로 새 증거 건수로 세지 않는다.

### 4.3 화학적 용해와 기계적 동반의 구별

[조건부] Ren, H.-c. 외 10인 (2025), Transactions of Nonferrous Metals Society of China 35(12), 4281–4293, https://doi.org/10.1016/S1003-6326(25)66944-5 ; https://www.sciencedirect.com/science/article/pii/S1003632625669445 ; https://tnmsc.csu.edu.cn/EN/10.1016/S1003-6326%2825%2966944-5 . 초록에서 평형 slag Cu 0.32 wt%, 기계적 동반 보정 후 1.03 wt%, 산업값 1.13 wt%를 제시한다. 이는 해당 연구의 세 값이며 보편적인 동반량이나 정확도의 근거가 아니다. 초기화 개선 Newton-Raphson 31회 외부 반복도 해당 알고리즘 결과이고 tick 실행시간 또는 검증 속도를 의미하지 않는다. 완전 입력 이력 및 원표 위치, 보정 교정/검증 분할, 라이선스 세부 종류 및 코드 not found.

[제안/유도] f는 채취된 벌크 슬래그 중 동반 매트 질량분율, x_s^diss는 순수 슬래그의 화학 용해 Cu 분율, G_m은 동반되는 매트의 Cu 분율일 때

$$
x_{Cu,s}^{bulk}=(1-f)x_{Cu,s}^{diss}+fG_m,\qquad
f=\frac{x_{Cu,s}^{bulk}-x_{Cu,s}^{diss}}{G_m-x_{Cu,s}^{diss}}.
$$

모두 무차원 kg/kg, 단 G_m > x_s^diss, 0≤f≤1. f가 범위 밖이면 이 2상 혼합 모델과 계측이 맞지 않는다. Ren의 0.32/1.03/1.13만으로 실제 매트 품위 및 f가 없는 상태에서 f를 추정하지 않는다. 입력 Cu를 한번 손실로 빼고 다시 벌크 슬래그 Cu에서 중복 차감하지 않는다. Tian의 EPMA에서 선택한 액상 부분 D_eq를 Eti-Bakır의 벌크 D_app에 곧장 적용하지 않는 것이 핵심이다.

## 5. 데이터와 솔버를 결합한 축약 모델: 실행 가능한 검증식 (a,b)

다음은 기존 M107의 자세한 공정 설명을 다시 쓰기 위한 것이 아니라 신규 데이터 각각이 어떤 식의 어떤 항을 검증하는지 명시하는 구현 계약이다. 수식은 제어용적 보존 및 상평형 정의에서 유도한 제안이다. 실제 수지 계산의 선행 자료: Argyn (2008), https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf ; Bacedoni et al. (2020), Metals 10, 1229, https://doi.org/10.3390/met10091229 (기존 조사); Tian (2024), https://doi.org/10.3390/su16020890 .

### 5.1 입력과 원소·열 장부

$$
m_{j,k}=\int_{t_k}^{t_{k+1}}\dot m_j(t)dt,\quad
m_{j,dry}=m_{j,wet}(1-w_j),\quad
B_{e,j}=m_{j,dry}x_{e,j,dry}.
$$

m kg/tick, dot m kg/s, w 습량 기준 물 질량분율, x 건량 기준 원소 질량분율, B kg element/tick. 건량 환산 시 물의 H/O를 다른 스트림에 기록한다. 가스 표준체적을 사용한다면

$$
n_{O_2,k}=\frac{P_N\,V_{N,k}\,y_{O_2}}{R T_N}.
$$

n kmol O₂/tick, P_N kPa, V_N m³/tick, R=8.314462618 kPa·m³/(kmol·K), T_N K, y_O2 무차원 몰분율. 실제 표준상태 정의가 다르면 환산한다. 공기 전체량과 순 O₂량을 혼동하지 않는다. 월 집계의 process air 체적만 있는 D01에서 유입 순 O₂의 실제 양을 복원할 수 있는 교정된 기기 기록 not found.

$$
I_{e,k+1}-I_{e,k}=\sum_{j\in in}m_{j,k}x_{j,e}-\sum_{j\in out}m_{j,k}x_{j,e}
$$

$$
\Delta U_k=\sum_{j\in in}m_jh_j-\sum_{j\in out}m_jh_j+Q_{ext,k}-Q_{loss,k}.
$$

I kg element, U MJ, h MJ/kg(동일 기준의 생성 엔탈피+현열+상전이+필요 시 혼합 엔탈피), Q MJ/tick, Q_loss 양수=외부로 빠지는 열. h에 화학적 생성 엔탈피를 포함하면 반응열을 별도로 또 더하지 않는다. 연료를 스트림에 포함할 때도 같은 원칙. 냉각수 열량 Q_cool=∫dot m_w c_p(T_out-T_in)dt (dot m_w kg/s, c_p MJ/(kg K), T K). 비정상 조건에서 ΔU, ΔI를 0으로 놓지 않는다. V0 합성 데이터는 정확한 보존을, D01은 부분 Cu 잔차를, D08은 순물질 h(T) 차이를, 실제 전체 로 엔탈피·냉각 계측은 not found.

### 5.2 최소 반응 행렬 및 평형 폐쇄

[제안] n_i kmol chemical species, A_ei 원소 원자수(무차원), B_e kmol atoms. 축약 모델의 반응 결과를 n_out≥0로 풀고 A n_out = B_in−ΔB_inventory를 만족시킨다. 매트 Cu₂S/FeS, 슬래그 FeO/Fe₃O₄/SiO₂, 가스 SO₂/O₂/N₂, 필요 시 Cu 산화물, 연료 생성물 및 분진을 명시한다. 단순 시험의 가정: Cu 손실 없음, 철은 matte FeS 또는 slag FeO, 모든 제거 S는 SO₂, N₂ 및 SiO₂ 비반응. 가용 산소 원자 kmol O_A, 반응계 Cu·Fe·S 원자 kmol 각각 C,F,S일 때,

$$
a=C/2,\qquad
b=\frac{rF+2(S-a)-O_A}{r+2},\qquad
c=F-b,\quad g=S-a-b.
$$

a,b는 각각 Cu₂S, FeS kmol; c 슬래그 내 Fe 원자 kmol; g SO₂ kmol; r은 슬래그 Fe 원자당 O 원자 수(FeO=1, Fe₃O₄=4/3, 화학량론적 극한). 물리 가능한 해는 a,b,c,g≥0. 계산값이 범위 밖이면 종 추가 혹은 INVALID_DOMAIN을 반환하고 물질을 clip하지 않는다. M_m=aW_Cu2S+bW_FeS (kg), W kg/kmol, G_m=CW_Cu/M_m (kg Cu/kg matte). 동 회수율은 별도 Cu 출력/입력 비로 계산한다. 실공장에서는 평형 산소량과 반응 산소 이용량, 타 상 조성 및 동반 손실이 필요하므로 이 식은 수치 테스트 또는 선언된 이상 가정 범위의 모형일 뿐이다.

[제안] 필요 시 국소 평형 응답표를 오프라인에서 생성한다.

$$
G^\star(T,P,\mathbf B)=
\min_{\mathbf n\ge0,\;A\mathbf n=\mathbf B}\sum_{\phi}\sum_i n_i^\phi\mu_i^\phi(T,P,\mathbf x^\phi).
$$

G J, μ J/mol, 위 식을 실제 적용할 때 n과 B를 mol 단위로 일치시키거나 μ를 J/kmol로 바꾼다. T K, P Pa, x 몰분율. 화학 퍼텐셜 모델이 있어야 하며 단순 순물질 Gibbs 합만으로는 비이상 매트/슬래그를 표현할 수 없다. pycalphad 및 Thermochimica의 계산 방법 참고: https://doi.org/10.5334/jors.140 ; https://doi.org/10.1016/j.commatsci.2012.09.011 . 비교 대상 Tian의 상조성/분배계수는 평형 검증이며 D01의 월별 탭 수율은 공정 모델 검증이다.

### 5.3 합성 fixture — 원자료 없이 실행 가능한 불변량 시험

[제안/화학량론] 아래는 실측이 아닌 제작한 시험이다. 2 kmol CuFeS₂, 2.5 kmol O₂, 0.5 kmol SiO₂를 입력한다고 가정한다. 초기 재고 0, FeO 상 가정, Cu 및 분진 손실 없음, N₂ 없음. 1 kmol Cu₂S, 1 kmol FeS, 1 kmol FeO, 2 kmol SO₂, 0.5 kmol SiO₂가 출력이어야 한다. Cu 2, Fe 2, S 4, O 6, Si 0.5 kmol atoms가 양쪽에 같다. O₂=1 kmol이면 Cu₂S 1, FeS 2, SO₂ 1; O₂=4 kmol이면 Cu₂S 1, FeO 2, SO₂ 3(실리카 통과). 그 이상이면 L0에서 미반응 O₂ 출력 등의 처리가 필요하므로 기본 완전 소모 가정하에서는 out-of-domain. 몰질량은 https://www.ciaaw.org/atomic-weights.htm 를 참고해 버전 고정하고 합성 사례의 kg를 생성한다. 합성 fixture는 증명 가능한 보존 시험이지 산업 정확도 검증이 아니다.

추가 시험: (i) feed 질량 및 산소·플럭스를 같은 양수 배율로 바꾸면 무열손실 정상 화학량론 해도 선형 배율 변화, (ii) 시간 tick을 두 조각으로 나눈 합계와 동일 정적 입력 한 구간의 합계 비교(동일 가정에 한정), (iii) 저장–복원 후 재고와 누적 출탕량 재현, (iv) 탭이 재고를 넘으면 차단, (v) 모든 성분의 wt%와 mol% 혼동을 실패로 처리. V0 수치 허용오차는 자료의 실측 오차와 별도로 설정한다.

## 6. 공개 소프트웨어/열화학: 바로 가져올 수 있는 것과 아닌 것

### 6.1 오픈소스 평형 솔버

S01 pycalphad: Otis & Liu (2017), Journal of Open Research Software 5(1), article 1, https://doi.org/10.5334/jors.140 . 공식 https://github.com/pycalphad/pycalphad 및 https://pycalphad.org/docs/latest/ . MIT. TDB 및 ChemSage DAT 판독과 다성분/다상 Gibbs 최소화가 문서화돼 있다. pip 설치 후 버전·DB 해시·상 이름을 고정한다. 이번 조사는 저장소/문서 확인이며 실제 FSF 입력 실행 not found. 가져온 TDB 파일에서 해당 황화물·산화물 액상 모델 지원 여부와 단위, 같은 reference state, 상 안정성, 적절한 miscibility gap을 확인해야 한다. 일반 합금용 예제 DB의 원소 목록에 Cu/Fe가 있더라도 S/O/Si를 동시에 포함하는 실제 매트/슬래그 DB가 있다는 증거가 아니다.

S02 Thermochimica: Piro et al. (2013), Computational Materials Science 67, 266–272, https://doi.org/10.1016/j.commatsci.2012.09.011 . https://github.com/ORNL-CEES/thermochimica 의 README, LICENSE 및 test/inputs/outputs 구조를 확인. BSD-3-Clause. Fortran/BLAS/LAPACK을 갖추고 git clone, make test, ./run_tests; 입력 스크립트 및 JSON 출력을 이용할 수 있다. 해당 저장소의 테스트 통과와 산업 FSF의 정확도를 동일시하지 않는다. 모든 동 정광 광물 및 다상 용액에 적합한 DB, 측정 정답과 짝지은 FSF 입력, 두 솔버의 수치 합의에 대한 공개 재현 패키지는 not found.

[제안] 두 솔버를 동일 T, P, 원소 벡터 및 **같은 권리의 동일 DB**에서 비교한다. 서로 다른 DB를 사용하면 수치 풀이 차이와 물성 차이를 분리하지 못한다. 비교 산출물은 stable phases, mass fraction, chemical potential, elemental residual, solver convergence, wall_time, model/db version. 독립 실측과 별도 표를 유지한다. 솔버의 source license가 DB의 배포 권리를 부여하지 않는다.

### 6.2 순물질 열화학 기준표와 권리

NIST-JANAF Thermochemical Tables, SRD13, 최종 내용 갱신 1998, https://doi.org/10.18434/T42S31 ; https://janaf.nist.gov/ . 1,700개 이상 화학종의 표(https://janaf.nist.gov/help.html), 원소별 PDF(https://janaf.nist.gov/janaf4pdf.html). FeO, Fe₃O₄, FeS의 상별 엔트리는 공식 인덱스에서 확인 가능: https://janaf.nist.gov/name.html ; https://janaf.nist.gov/tables/S-index.html . 액체/고체/기체 표를 다른 종으로 취급한다. 사용하려는 Cu₂S·황동광 등 모든 종의 고온 액상/비이상 용액 데이터 완비 여부 및 이번 조사의 수치별 불확도 not found.

$$
h_i(T)=\frac{\Delta_f H_i^\circ(T_0)+[H_i^\circ(T)-H_i^\circ(T_0)]}{W_i}
$$

분자의 Δ_f H 및 H는 kJ/mol, W_i kg/mol이면 h kJ/kg이며 MJ/kg로 바꾸려면 1000으로 나눈다. h의 상변태 기준을 통일하고 혼합 초과 엔탈피를 별도로 취급한다. 같은 식의 2개 온도 차이를 기준표와 비교하는 V0/V1 단위 테스트를 권장한다. 상전이 구간 단순 선형 보간과 외삽은 금지하거나 플래그를 남긴다. 공개 열람은 재배포 허용과 다르며 NIST SRD 권리·조건은 https://www.nist.gov/srd/public-law ; https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications 에서 확인한다. 원자료 전체를 저장소에 복제하거나 상용 게임에 번들링하기 전에 권리 확인이 필요하다.

### 6.3 상업 DB와 공개 모델의 경계

FactSage 공식 변경 이력에 따르면 8.2(2022)의 FTsulf와 FToxid 개정 모델은 슬래그–매트–합금 간 금속 분배 계산을 다룬다. 구형 FTmisc의 matte/sulfide 시스템은 FTsulf로 이동 또는 대체됐다고 명시된다. https://www.factsage.com/facthelp/FSNew_Databases.htm ; https://www.crct.polymtl.ca/fact/documentation/FSData.htm ; https://www.crct.polymtl.ca/fact/documentation/FToxid/FToxid_documentation.htm . FAQ는 권장 조성 범위 바깥 결과에 C flag가 표시될 수 있고 부적절한 slag 상 선택이 잘못된 계산을 만들 수 있음을 경고한다. https://www.factsage.com/facthelp/faq.htm .

[제안] 산업 DB를 사용할 권리가 있을 경우만 offline response surface를 계산한다. DB 원자료를 재배포하지 않고 내보낸 수치표도 계약상 파생 결과 재배포가 허용되는지 확인한다. solver_version/database_version/phase_selection/domain_flag와 함께 표를 동결한다. DB 계산값은 code-to-code verification이고 계측 정답은 아니다. 전용 공개 재현 가능 full thermodynamic database와 라이선스는 not found.

## 7. 추가 산업 범위와 간접 자료: 어디까지 검증 가능한가 (c,d)

### 7.1 독일 UBA 자료

Rentz, Krippner, Hähre, Schultmann (1999), Report on Best Available Techniques in Copper Production, DFIU, 독일 연방 환경청 위탁, https://www.umweltbundesamt.de/sites/default/files/medien/publikation/long/2560.pdf , §3.1.1.1, Table 3-2 (인쇄 272쪽), 회사 정보 1998 등 인용. 1개 NA 현장 운전정보로 정광 Cu 30–34%, blast 400–420°C, O₂ 부화 >45 vol%, 매트 Cu 60–65 wt%, 매트 1200°C, 슬래그 Cu 1–3 wt%, Fe 37–42 wt%, SiO₂ 30–32 wt%를 제시. 표/본문의 유량은 각각 420 m³/min 및 500 Nm³/min으로 단위·운전조건이 다르므로 동일 조건이라고 강제하지 않는다. 측정 기기 모델·교정 및 불확도, 동기 매트/슬래그 질량과 배가스 조성·열손실 및 정확한 캠페인 시간 이력 not found. 전체 수율 검증을 허가하지 않고 고품위 제련 조건의 범위 경고 시험으로만 사용한다. 이 출처는 1999년 보고서이며 현재 NA 또는 Aurubis 운전 조건을 주장하지 않는다.

### 7.2 LCI를 공정 시뮬레이터의 유틸리티 점검에 쓰는 방법

Lai et al. (2026), Resources, Conservation and Recycling 226, 108709, https://doi.org/10.1016/j.resconrec.2025.108709 ; 자료 https://zenodo.org/records/15075067 ; flash furnace cathode production/refining 항목의 별도 등록 https://clic.psi.ch/datasets/copper-production-and-refining-cathode-pyrometallurgical-flash-furnace/ . Zenodo 레코드에서 파일 크기, 이름, 형식, 권리 및 체크섬을 확인했다. 실제 스프레드시트 개별 수치는 읽지 못했으므로 임의의 에너지/가스 계수 값을 제시하지 않는다.

[제안] LCI의 기능단위가 kg cathode라면 FSF 수율 분모 kg concentrate와 다르다. 공정별 경계가 분리된 경우에 한해

$$
e_{\mathrm{FSF}}=\frac{E_{\mathrm{FSF}}}{F_{\mathrm{dry}}},\quad
e_{\mathrm{route}}=\frac{\sum E_{\mathrm{route}}}{M_{\mathrm{cathode}}}.
$$

E kWh, F/M kg, e kWh/kg 해당 분모. LCI가 제련+전로+전해 및 공급망을 포함하면 e_route를 e_FSF로 사용할 수 없다. 환경 배분, 부산물 크레딧과 물리적 에너지수지를 구분한다. 파일 권리 CC BY 4.0. 설치용 LCI를 가져오더라도 캠페인별 연료·O₂로부터 매트를 예측하는 정답 데이터가 아니라는 점을 기록한다.

### 7.3 공개된 연구 규모가 곧 공개 데이터 규모는 아니다

曾省光(Zeng Shengguang) (2022), 闪速炉炼铜离线冶金数学模型软件的开发, 有色金属(冶炼部分), 2022(03), 18–21, https://mete.cbpt.cnki.net/portal/journal/portal/client/paper/6f3b5b427020bd33a379f5c7bacba6dc . 초록은 2년간 600여 세트 이상에서 기존 온라인 제어 시스템의 계산값과 오프라인 모델 계산값의 조작변수 차이가 0.02% 이내라고 보고한다. 독립 매트 생성 질량의 실측 오차가 아니다. 원시 600세트 다운로드, 라이선스, 코드, 동기화된 출력 및 불확도는 not found.

阳春华(Yang Chun-hua), 谢明(Xie Ming), 桂卫华(Gui Wei-hua), 彭晓波(Peng Xiao-bo), 铜闪速熔炼过程冰铜品位预测模型的研究与应用, 학술지 공식 페이지 https://xk.sia.cn/cn/article/id/11 ; https://xk.sia.cn/article/id/11 . 초록은 단독 메커니즘 모형의 단순화와 학습 모형의 낮은 일반화 성능을 보고한다. 개별 원자료/코드 라이선스/공개 크기/검증 세트 not found. 원문 발행 연도·권호를 이번 조사에서 공식 서지 전체로 확인하지 못했으므로 not found로 둔다.

Development and Application of an Optoelectronic Sensor for Flame Monitoring of a Copper Concentrate Flash Burner (2025), https://pmc.ncbi.nlm.nih.gov/articles/PMC12074218/ . 검색에 노출된 Data Availability Statement는 산업 기밀로 원자료가 쉽게 제공되지 않는다고 설명한다. 본문 직접 열람은 recaptcha에 막혔다. 저자·권호 및 다운로드 자료 크기/코드 라이선스 세부는 이번 조사 not found. 실제 flame 센서 이력 및 feed/매트 정답이 있어야 V3에 해당하며, 논문의 그래프만으로 V3을 승인하지 않는다.

## 8. 홀드아웃 재현 계약 (e)

### 8.1 E1 — Eti-Bakır 월 단위 challenge: 2008년 5월

[제안] 미래 구현 검증을 위해 A.1–A.5를 개발/검토, A.6(2008년 5월)을 잠긴 출력으로 둔다. 그러나 이 조사자가 결과를 이미 읽었고 5월의 Cu 수지 이상을 발견한 상태이므로 진정한 미열람 사전등록 홀드아웃이 아니다. 따라서 **공개 회고적 benchmark/challenge**로 명명하며 최종 실증 승인은 새 미열람 캠페인으로 수행한다.

A.6의 입력 기록 위치는 p.115, https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf . 아래는 입력 벡터를 재현할 최소 발췌. Cu/Fe/S/SiO₂ wt%, 질량 t/월. 전체 월별 시간 이력 not found.

| 원료 | t | Cu wt% | Fe wt% | S wt% | SiO₂ wt% |
|---|---:|---:|---:|---:|---:|
| Küre concentrate | 9935.84 | 18.13 | 34.90 | 36.12 | 2.12 |
| Murgul concentrate | 8043.37 | 22.99 | 32.05 | 30.20 | 2.44 |
| Murgul ore | 1516.52 | 7.97 | 35.00 | 38.00 | 6.00 |
| Slag concentrate | 1813.49 | 29.55 | 29.41 | 12.74 | 12.73 |

별도 플럭스 3529.80 t, input dust 1625 t (Cu 22% 기재), 갈탄 783.56 t, 천연가스 824000 Nm³, process air 25379736 Nm³. 이 값은 월 적산 입력이지 30초/시간별 실제 분포가 아니다. 표준체적 조건, 산소 농도, 연료 공기 및 로 재고는 원문 A.6에서 not found. 운전창을 대표 조성 또는 정상 공기로 가정해 채운 경우 assumed-input run으로 라벨링하고 실제 관측 입력이 아니라고 명시한다.

평가자가 봉인할 관측값은 매트 질량 10017 t/월, Cu 43.27 wt%, 슬래그 11146.63 t/월, Cu 0.89 wt%, 출구 분진 1750 t/월, off-gas 43150000 Nm³/월. 동일 출처 A.6. 예측기는 위 출력 값을 입력받아서는 안 된다. 온도나 SO₂를 목표값으로 제어했다면 목표와 실제 결과를 구별한다.

실제 시계열 미확보 때문에 본 사례는 단일 월 집계 스텝으로만 검증한다. 매트 탭과 내부 생성의 차이 및 월말 재고가 불명확하여 physical closure 시험은 blocked. 일정한 월 평균 유량을 생성해 매 tick에 공급할 수는 있지만 그 시계열은 합성이다. V3 승인 금지.

### 8.2 비교용 아주 단순한 수율 기준선의 계산

[자체 계산/제안] 본문 3.2의 처음 다섯 달을 사용하여 단순 상수 수율 기준선(정광 혼합물 분모)을 정의한다.

$$
\hat Y_0=\frac{\sum_{k=1}^{5}M_{m,k}}{\sum_{k=1}^{5}F_{b,k}}
=0.4208178545\ {\rm t/t},\quad
\hat M_{m,6}=\hat Y_0 F_{b,6}.
$$

A.6의 F_b=21309.22 t이므로 예측 8967.30 t, 관측 10017 t, signed error -1049.70 t, 수율 오차 -0.04926 t/t(약 -4.93 percentage points), 질량 상대오차 약 -10.48%. 출처 A.1–A.6 https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf ; 본 조사에서 JavaScript 산술 실행. 표의 물질수지 이상과 관측 불확도가 있는 사례라 물리 모델의 성능 통과/실패로 해석하지 않는다. 이것은 비교용 기준선을 계산한 것이지 완전 물질·열 모델을 구현 실행한 것이 아니다. 또한 처음 다섯 달 중 4월 데이터도 Cu 잔차 이상이 있어, 실제 모델 교정 시 해당 월은 사전에 정한 규칙으로 보류하거나 별도 민감도 분석에 사용해야 한다. 고정 수율 모델과 물리 모델을 같은 자료·같은 허용 기준에서 비교하되 과적합 여부와 입력 결측을 별도로 보고한다.

### 8.3 E2 — 독립 상평형 연구의 부분 홀드아웃

Tian Table 2의 5개 가스 설정에서 예를 들어 log pO₂/P°=-8.07 조건의 CO/CO₂/SO₂/Ar 유량은 22/68/45/265 mL/min이다(계산된 목표 가스 설정, Table 2). 1300°C, pSO₂=0.1 atm, 실리카 포화, 명목 10% CaO+5% Al₂O₃의 시료 13–14를 조건 단위로 잠근다. 입력 혼합물 제조 조건과 전체 가스 이력은 논문의 실험절 및 Table 2를 참조하며, 개별 시간 로그나 실제 상 질량은 not found. 비교량은 Table 4의 매트 조성(wt% 및 wt%-point 오차), Table 5의 용해 Cu(wt% 및 wt%-point), D_eq(무차원). 실측 Cu 품위와 실제 equilibrium slag 조성을 설명변수로 사용하는 조건부 분배 비교와 feed/가스에서 모든 조성을 푸는 순문제를 구분한다. 목표 산소분압을 맞춘 가스 혼합을 산소 kg/t feed로 환산해 실제 FSF 운전점으로 오용하지 않는다. 가스 유량 수치와 실험 관측 위치: https://doi.org/10.3390/su16020890 , Tables 2–5.

원문 데이터가 이미 노출되어 있으므로 구현자는 별도 독립 평가자에게 출력 잠금을 맡긴다. 데이터 사용 허용 조건과 교정된 parameter hash를 저장한다. 현장급 D_eq의 모델 오류는 검증 실험의 조건 범위를 벗어나는 경우 extrapolation으로 별도 기록한다.

### 8.4 수용 허용오차는 결과 확인 전에 결정

[제안] 주요 평가지표를 고정한다.

$$
e_j=\hat y_j-y_j,\quad
MAE=\frac{1}{N}\sum_{j=1}^N|e_j|,\quad
RMSE=\sqrt{\frac{1}{N}\sum_{j=1}^N e_j^2}.
$$

N은 독립 평가 구간 또는 조건별 시료 수, tick 수가 아니다. e/MAE/RMSE는 관측량과 같은 단위. y=M_m이면 t/월 또는 kg/tap, y=G_m이면 wt%-point(질량분율로 계산하면 100을 곱함), y=Y_b이면 t/t, y=Q이면 MJ, y=D이면 무차원. 계량기 또는 EPMA 측정불확도는 상대 %인지 절대 wt%-point인지 구분한다.

$$
u_r^2=J_r\Sigma J_r^T,\quad
u_Y^2=u_M^2/F_b^2+M_m^2u_F^2/F_b^4-2M_m\,\mathrm{cov}(M_m,F_b)/F_b^3.
$$

J_r는 원소 잔차의 입력·출력 변수에 대한 Jacobian, Σ는 해당 변수의 공분산, u_r t Cu, u_Y t/t. D=m/s로 정의했다면 1차 근사에서

$$
u_D^2\approx u_m^2/s^2+m^2u_s^2/s^4-2m\,\mathrm{cov}(m,s)/s^3
$$

m,s는 동일 단위의 Cu 상농도; u는 해당 표준불확도; 표준편차만 있고 표본 수·공분산·편향이 없으면 완전 불확도 계산 불가. 예시로 Tian sample 1의 표준편차를 독립 표준불확도로 간주하는 제한 가정에서 59.90/0.33≈181.5, u_D≈16.6이지만 이는 분석 산포를 단순 전파한 값일 뿐 확정된 계측 정확도가 아니다. 데이터 출처 https://doi.org/10.3390/su16020890 ; 일반 불확도 전파 근거 NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty (기존 조사).

T_y는 후속 전로의 재료 공급 오차 허용량, 매트 품위 허용편차, 슬래그 Cu 손실의 경제적 영향으로부터 **검증 결과를 읽기 전에** 정한다. 예를 들어 생산 계획 담당자가 허용할 매트 공급 부족량을 kg/탭 또는 t/월로 먼저 선언한다. 실제 현장의 산업 수용 T_y 및 계측 불확도 수치는 not found. 사전 계약에 두 가지 수준을 권장한다: (1) 수치 불변량 오차(별도 절대/상대 허용치), (2) 물리 예측 오차. V2에 PASS를 부여할 때 비교 불확도 U_val과 요구 허용오차 T_y를 함께 사용한다(본 프로젝트 제안): |e|+U_val≤T_y이면 PASS, |e|−U_val>T_y이면 FAIL, 그 외 INCONCLUSIVE. 필수 입력 누락 또는 U_val/T_y 미정은 BLOCKED/INCONCLUSIVE로 유지한다. 임의 5%나 기존 논문의 0.44%를 그대로 채택하지 않는다.

### 8.5 미래의 진짜 홀드아웃에 필요한 신규 계측

[제안] 새 캠페인 하나를 모델 동결 후 제공하는 계약을 만든다. 측정 기간의 start/end inventory, timestamp, 건조 정광 kg 및 광물/원소분율, 실제 산소·공기량과 농도, 플럭스·연료, 분진·환류, 탭 kg·품위, 배가스 성분·유량·온도 및 냉각수 열량, 각 기기 calibration/uncertainty를 제공한다. 산술적으로 수지가 닫히도록 보정한 출력과 실제 독립 계측 출력을 별도 컬럼에 저장한다. 월별 데이터에서 무작위 행 분할하지 않으며, 동일 캠페인의 입력과 출력 시점 지연 및 재고를 보존한다. 독립 시간 이력으로 사전 평가한 공개 캠페인 not found.

## 9. 구현에 적용할 재현 패키지와 검증 상태

[제안] 아래 구성은 이 보고서의 제안 구조이며 이번 커밋에서 별도 파일이나 코드를 만들지 않는다. 소스 파일과 라이선스 확인 후 다음과 같이 준비한다.

- manifest: 원출처 URL, 원 표/페이지, source hash, 권리, 단위와 경계, 날짜, missing mask.
- raw_reported: 인용 허용 데이터만, 관측/계산/가정 값 타입 구분.
- derived: 원소별 잔차, apparent D, 수율 및 계산 스크립트. D01의 A.1–A.6 파생표와 계산식부터.
- fixtures: V0 합성 화학량론 및 null/negative/inventory/단위 테스트.
- equilibrium: Tian 20쌍과 Chen 다른 실험 자료, condition_group, 원분석합, 불확도.
- forward/validation: 잠긴 test input, prediction hash, evaluator가 보유한 truth, pre-registered tolerance, 결과·잔차.
- solver: source release/commit, DB revision/rights, phase selection, convergence, 실행환경 및 reproducible build.
- report: PASS/FAIL/INCONCLUSIVE/BLOCKED, 검증 범위, 단위, 사용 목적.

공통 엔진의 공정 어댑터가 개별 workpiece 상태를 보존하는 방식으로는 연속 용탕을 물리적으로 구별되는 정광 입자의 일대일 결과라고 해석하기 어렵다. 따라서 투입 lot ID는 질량·원소 원장 추적에 사용하고, 용탕의 혼합/출탕은 reservoir와 이벤트로 분리한다(설계 제안). 생성 매트와 출탕 매트의 차이는 재고로 남기고 실제 공정 tick·혼합·침강 계수가 없는 경우 V3을 승인하지 않는다. 공정과 탭 배경: https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf ; https://doi.org/10.3390/met10091229 .

제안 단계별 결정: V0 구현 가능(합성 fixture), V1 부분 실측 자료 사용 가능(Tian/Chen), V2 월 집계의 품질 감사 가능(실제 전체 순문제 정확도 보류), V3/V4 중 V3 공정시간 검증 불가 및 V4 LCI 규모 점검만 가능. 공개 산업 대회, 다운로드 가능한 원시 furnace history, 정확도가 독립 검증된 완전한 FSF 오픈소스 소프트웨어, 자유 배포 가능한 전체 DB 및 월별 기기 불확도: not found. 본 조사에서 표의 구리수지와 기준선은 실제 계산했으나 새 솔버를 실행하거나 보정·검증을 완료하지 않았다.

## 10. 이 관점이 우리 프로젝트의 결정을 바꾸는 부분 — 최종 매핑

| ID | 우리 경우 바뀌는 결정 | 근거 URL |
|---|---|---|
| M107-D-R01 | 기존 INCO/AC 외에 Eti-Bakır 월별 6건을 추가. 산업표와 저자 계산표를 별도 자산으로 저장 | https://open.metu.edu.tr/handle/11511/17710 ; https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf |
| M107-D-R02 | 원소 잔차를 먼저 공개. 2008년 4~5월의 음의 Cu 잔차는 임의 수정 금지; 월말 재고·계측 자료 없이는 정답 승인 보류 | https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf (A.1–A.6, 본 조사 산술) |
| M107-D-R03 | 벌크 분배계수와 평형 분배계수 분리, CaO 및 pO₂ 조건별 20쌍 표로 화학적 Cu 분배 검증 | https://doi.org/10.3390/su16020890 ; https://doi.org/10.1007/s11663-020-01874-0 |
| M107-D-R04 | 화학 용해 및 기계적 동반 모델을 별도 시험. 두 값을 동시에 한 경험계수에 흡수하지 않음 | https://doi.org/10.1016/S1003-6326(25)66944-5 ; https://doi.org/10.3390/su16020890 |
| M107-D-R05 | 순물질 엔탈피/단위 테스트와 실제 용액 DB 및 공장 열수지 검증을 분리, 라이선스 확인 | https://janaf.nist.gov/ ; https://www.nist.gov/srd/public-law ; https://www.factsage.com/facthelp/FSNew_Databases.htm |
| M107-D-R06 | pycalphad/Thermochimica를 오프라인 평형 계산 후보로 검토하되 실제 동 제련 DB 없이 정확도 승인 금지 | https://github.com/pycalphad/pycalphad ; https://doi.org/10.5334/jors.140 ; https://github.com/ORNL-CEES/thermochimica ; https://doi.org/10.1016/j.commatsci.2012.09.011 |
| M107-D-R07 | 유틸리티 입력·출력 경계 명시, UBA 및 Zenodo LCI는 산업 운전 규모 확인에만 사용 | https://www.umweltbundesamt.de/sites/default/files/medien/publikation/long/2560.pdf ; https://zenodo.org/records/15075067 ; https://doi.org/10.1016/j.resconrec.2025.108709 |
| M107-D-R08 | 월별 홀드아웃은 공개 회고적 benchmark, 30초 등 공정 tick의 검증은 차단. 사전 허용오차·미열람 관측량·동일 clock 확보 후 승인 | https://open.metu.edu.tr/bitstream/handle/11511/17710/index.pdf ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| M107-D-R09 | 데이터·코드·문헌의 권리를 각각 기록. CC BY 자료 우선, 권리 불명 원자료나 상업 DB는 번들링 보류 | https://doi.org/10.3390/su16020890 ; https://zenodo.org/records/15075067 ; https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications |
