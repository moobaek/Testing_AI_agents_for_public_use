---
id: C101-webgpt-data
question_id: C101
domain: environment-energy
source: webgpt-data
title: 압축기 부하·무부하 사이클의 비에너지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AIR_COMPRESSOR 행의 공정 모델·실측 연결 한계
---
# C101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C101 — 압축공기 공급 단위당 전기에너지: 공개 데이터·벤치마크·오픈소스에 의한 모델 검증

조사일: 2026-11-29. 조사 방식: 일반 채팅에서 직접 웹 검색, 원 출판사·연구기관·데이터 저장소·제조사 자료·공개 소프트웨어 문서 및 이슈 목록 대조. Deep Research 미사용.

## 0. 결론: 하나의 데이터세트가 아니라 검증 가능한 관측량별 자산 묶음을 구성한다

기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C101/webgpt.md)를 GitHub에서 조회하여 구성 및 출처 목록을 확인했다. 기존 보고서의 ISO/DOE 기본 정의, Kaeser SFC 90·DSG 140-2A, Vyas 모델, Arda 공장 전후 비교, Del Monte 시간별 표는 재서술하지 않는다. 중국 산업단지 IES 자료는 기존 발견이므로 파일 인벤토리 확인에만 보충적으로 사용한다. 이번 조사의 새로운 중심은 **ORNL MEASUR 계산 라이브러리, Atlas Copco의 복수 압력 정속 제품표 및 VSD 부분부하표, MetroPT 계열, 공장 말단 공압 계측과 LEADI 재현 패키지**다.

권고: 압축기 패키지의 유량–전력 맵과 유한상태 제어, 저장조 공기 질량수지를 공통 엔진에 두고, 각 공정 포트의 전달량과 압력, 별도 보조기기 전력을 연계한다. MEASUR의 평균 사이클 모델을 수치 비교 기준으로 삼되 정격표·원시 계측과 구별한다. https://industrialresources.ornl.gov/measur/suite/docs/group__load__unload__compressor__assessment ; https://www.iso.org/standard/46580.html?browse=tc

| 확인할 대상 | 가장 직접적인 새 자산 | 판정 |
|---|---|---|
| 패키지 전부하·무부하 계수 및 압력 조건별 변화 | Atlas Copco G 55, 100/125/150 psig CAGI 시트 | 제조사 선언치로 정적 검증 가능; 독립 인수시험 원시 로그 not found |
| VSD 유량 범위 및 전력 보간 | GA55VSD+ 및 GA22VSDS-150 C90의 Section 8 | 정적 보간·단위 시험 가능; 과도 제어 검증 불가 |
| 제어 방식별 부하 사이클의 수치 구현 | ORNL MEASUR-Tools-Suite | 공개 코드/문서 기준의 교차검증 가능; 실측 정확도 보증 아님 |
| 저장조 압력·실제 부하 상태·유량 이력 | MetroPT/MetroPT2 | 수송 설비의 실측, 압력·상태 부분 검증 가능; 전류를 kW로 대체할 수 없음 |
| 공정 레시피 상태와 공압 관측 연동 | Stržinar 등, 실제 제조 EOL 시험기 | 상태와 압력·전류의 동기 시험 가능; 실제 유량 및 압축기 전력은 not found |
| 공정 말단 누설 및 소비량 이력 | Titova·Kosturkov LEADI | 논문에 공개 원자료/코드 DOI가 있음; 실제 파일 접근·라이선스 확인은 이번 조사에서 실패 |
| 시설 단위 실측 동기 전력·유량·압력으로 독립 SEC 검증 | 신규 완전 공개 자산 not found | 별도 공급 경계 실측 확보 필요 |

근거: https://www.atlascopco.com/en-us/compressors/cagi-data-sheets ; https://github.com/ORNL-AMO/MEASUR-Tools-Suite ; https://doi.org/10.1038/s41597-022-01877-3 ; https://zenodo.org/records/7766691 ; https://doi.org/10.1016/j.dib.2024.110619 ; https://doi.org/10.3390/machines14091063 .

증거 등급을 독립적으로 유지한다. E0 = 공개 표준/정의 및 해석적 보존 시험, E1 = 구현 교차검증, E2 = 제조사 선언 또는 집계 보고, E3 = 해당 관측량의 실측 시계열과 명시된 경계, E4 = 미사용 실측 결과에 대한 사전 판정 계약을 만족한 독립 검증. 이 구분은 이 보고서가 정한 관리 규칙이다. 동일 소스에서 나온 입력과 결과를 다시 읽는다고 E4가 되지 않는다. 코드가 공개되어 있다는 사실과 상업적 재배포 가능한 라이선스, 물리적 모델의 정확도도 별개다.

가정: 기존 C101이 선택한 건조공기 기준 100 kPa(abs), 293.15 K를 프로젝트 내부 단위로 유지한다. 각 공개 자료의 원래 기준 상태가 확인되기 전에는 그 상태를 임의로 덮어쓰지 않는다. 틱 길이는 엔진의 입력이며 아래 30초 예시는 계산 시험용이다. 상용 게임에 데이터/코드를 포함하려는 경우 사용 허락을 별도로 검토한다. 비교 원칙의 근거: https://www.iso.org/standard/44769.html ; https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

## 1. 공개 자산 지도 — 파일, 권리, 접근 및 검증 가능한 범위

| ID | 자료·연도·제공처 | 취득 위치 및 규모 | 라이선스·접근 상태 | 검증 용도와 제한 |
|---|---|---|---|---|
| A01 | Atlas Copco G 55, 2025-10-27, CAGI format | 제품 목록에서 G55 공랭식 100/125/150 psi; 확인한 3종 각각 1쪽 표 | 공개 PDF, 데이터 재배포 라이선스 not found; preliminary | Q_L, P_L, P_U, 압력별 선언점; 같은 일련번호를 동일 흡입상태에서 시험한 raw map은 아님 |
| A02 | Atlas Copco GA55VSD+, 2020-11-30 | 공랭식 102 psig, 1쪽, 양의 유량 6점 및 zero flow | 공개 PDF; 재배포 라이선스 not found | 고정 압력 VSD 맵; 기동 및 저유량 제어 이력 없음 |
| A03 | Atlas Copco GA22VSDS-150 C90, 2021-11-11 | 공랭식, 시트 본문 102 psig, 1쪽, 양의 유량 6점 및 zero flow | A02와 동일 | 두 번째 용량군; 링크/모델명/시험압력 구분 필요 |
| A04 | US DOE/ORNL MEASUR Tools Suite, UT-Battelle | GitHub C++/WASM, include/src/tests/docs, npm 배포 | 자체 permissive license, LICENSE.txt; 소스·문서 열람 확인 | 제어별 수치 비교, 단위·회귀 시험; 실측 원시 데이터나 과도 해석 보증 아님 |
| A05 | Veloso, Ribeiro, Gama, Pereira (2022), Scientific Data 9:764, MetroPT | Zenodo DOI 10.5281/zenodo.6854240; 2022년 1~6월, 논문 기준 10,979,547점, 20변수, 1 Hz | 논문 CC BY 4.0, 해당 데이터 레코드 라이선스 및 파일 바이트 크기 not found(접근 제한) | 공압 패널 유량, 저장압, 상태/전류; 직접 전력·공장 말단 수요 없음 |
| A06 | Veloso, Gama, Ribeiro, Pereira (2022), MetroPT2 V2, Zenodo | 2.9 GB, dataset_train.csv 1.6 GB 및 MetroPT2.csv 1.2 GB; 7,116,940 instances, 21 attributes | Open 표기; 공개 페이지의 License 값 미노출로 정확한 조건 not found | 2022-04-28~07-28 계측, 1 Hz 표기; A05와 중첩 가능 |
| A07 | Davari, Veloso, Ribeiro, Gama, UCI MetroPT-3 (2021 인용, 2023 기증) | MetroPT3(AirCompressor).csv 208.2 MB, 설명 PDF 79.3 KB, 1,516,948행 및 15특징 | CC BY 4.0 | 압력과 모드 재생; 정량 연속유량 대신 펄스, 전류만 기록; 1/0.1 Hz 표기 충돌 |
| A08 | Stržinar, Pregelj, Petrovčič, Škrjanc, Dolanc (2024), Data in Brief 55:110619 / Mendeley v2 | 7일, 약 150개 가공품, 24단계, 3,674구간, 100 Hz; CSV/pickle | CC BY 4.0; 바이트 크기와 파일별 목록 not found | 공정 상태와 압력 응답·액추에이터 전류 검증; 유량·공급기 전력 없음 |
| A09 | Titova, Kosturkov (2026), Machines 14(9):1063, LEADI | 논문 §2, §3; 전 303,266/후 302,400점, 2초 간격; Zenodo 데이터·코드 DOI | 원 논문 검색 본문 확인; 두 레코드의 실제 파일·라이선스·바이트 크기 not found | 공정 포트 수요·압력·누설 관련 관측, 전력 SEC 없음 |
| A10 | Yuan, Lin, Wang, Mao, Zhang (2024), IES Zenodo v2 | 63.3 MB; preair_G.xlsx 194.8 kB, preair_P.xlsx 336.0 kB, micro_ele.csv 10.3 MB 등 | Open 표기, 정확한 라이선스 값 not found | 산업단지 유량/압력 수요 후보; 전력의 압축기 귀속 미확인 |
| A11 | Johnson, Kirner, Grollmisch, Liebetrau (2020), Inter-Noise, IDMT-ISA-COMPRESSED-AIR | Fraunhofer 사이트에서 Zenodo 7551606, 5,592 음원, 30초 파일, 48 kHz/32 bit mono | CC BY-NC-ND 4.0, 비상업·변경 배포 제한; 바이트 크기 not found | 누설 소리 분류 검증만 가능, 유량·kWh 환산 근거 아님 |
| A12 | Buciakowski (2026), Mendeley v2, 열회수 동특성 | 30/75/110 kW 압축기 실험장치 3종, README 및 시계열; 파일 수/기간/바이트 크기 not found | CC BY-NC 4.0로 검색 메타데이터 확인; 실제 파일 미확보 | 향후 열회수 결합 모델 후보; FAD·전력 대응 채널 확인 not found |
| A13 | DOE CCMS 인증 데이터 | 제품별 인증 레코드 다운로드 서비스 | 공개 검색 서비스, 압축기 추출본 및 재사용 라이선스 not found | 카탈로그 집합 검증 후보, 시계열 또는 독립 계측 아님 |
| A14 | Benedetti 등 (2017/2018), 산업 감사 기반 연구 | Energy Procedia 105:3112–3117 및 Applied Energy 연구 | 논문/기관 초록 공개, 원 설문 XLS/공장별 원시계측 not found | 집단 벤치마크의 품질 점검; 개별 공장 동적 모형 시험 불가 |

각 자산의 직접 위치:
- A01: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/ct-usa-documents/cagi-sheets-g37-through-g75/G%2055%20-%20100psi%20-%20Air%20Cooled.pdf ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/ct-usa-documents/cagi-sheets-g37-through-g75/G%2055%20-%20125psi%20-%20Air%20Cooled.pdf ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/ct-usa-documents/cagi-sheets-g37-through-g75/G%2055%20-%20150psi%20-%20Air%20Cooled.pdf
- A02: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga37lvsd-75vsdplus/GA55VSD%2B-%20102psi%20Air%20Cooled.pdf
- A03: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsds/GA22VSDs%20150%20-%20102psi%20Air%20Cooled.pdf
- A04: https://github.com/ORNL-AMO/MEASUR-Tools-Suite ; https://industrialresources.ornl.gov/measur/suite/docs/ ; https://www.npmjs.com/package/measur-tools-suite
- A05: https://www.nature.com/articles/s41597-022-01877-3 ; https://doi.org/10.5281/zenodo.6854240
- A06: https://zenodo.org/records/7766691
- A07: https://archive.ics.uci.edu/dataset/791/metropt%2B3%2B ; https://doi.org/10.24432/C5VW3R ; https://doi.org/10.1109/DSAA53316.2021.9564181
- A08: https://data.mendeley.com/datasets/ypzswhhzh9/2 ; https://doi.org/10.1016/j.dib.2024.110619 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/
- A09: https://www.mdpi.com/2075-1702/14/9/1063 ; https://doi.org/10.5281/zenodo.22255804 ; https://doi.org/10.5281/zenodo.22256029
- A10: https://zenodo.org/records/13927178 ; https://github.com/Lirdon/TSTGCN
- A11: https://www.idmt.fraunhofer.de/en/publications/datasets/isa-compressed-air.html ; https://zenodo.org/record/7551606
- A12: https://data.mendeley.com/datasets/j8z7hp3kr2/2 ; https://doi.org/10.17632/j8z7hp3kr2.2
- A13: https://www.regulations.doe.gov/certification-data/
- A14: https://doi.org/10.1016/j.egypro.2017.03.653 ; https://doi.org/10.1016/j.apenergy.2017.07.100 ; https://doi.org/10.1016/j.apenergy.2018.02.139

위 표에서 Open은 접근 상태이지 자유 이용 허락이라는 뜻이 아니다. 실제 데이터 파일을 내려받아 SHA-256·내용·시간열을 검사한 작업은 이번 보고서에서 시행하지 않았다. 표의 규모는 공개 레코드 또는 논문 선언값이다. 제조사 PDF의 페이지 스크린샷 호출은 접근 오류로 실패하여 검색 가능한 원문 텍스트와 항목 번호, 비에너지의 재계산을 대조했다. 원본 이미지와 계측 로그의 대조는 후속 검수 항목으로 남긴다.

## 2. (a) 측정 경계와 데이터 호환 규약

### 2.1 무엇을 측정하는가

프로젝트 내부에서 정의하는 경계는 다음 네 가지다. 표준의 공급/전달/수요 구분은 기존 C101의 기반이며, 이번 표는 공개 자산을 실제 입력 및 관측값에 연결한 것이다. 표준 및 공개 시험법: https://www.iso.org/standard/46580.html?browse=tc ; https://www.iso.org/standard/44769.html ; https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 .

| 경계 | 분자 | 분모 또는 부수 관측 | 실제 공개 자료에서 대응하는 열 |
|---|---|---|---|
| 압축기 패키지 | 패키지 입력 실전력 kW, 적산 kWh | 출구 FAD, 흡입 절대압·온도·습도, 토출 압력 | A01~A03 항목 3/4/8/9/10/11 등(양식에 따라 다름); 실제 흡입 상태별 원시 로그 not found |
| 건조 후 공급/저장 | 패키지와 별도 건조·보조기기의 전력 | 공급 유량, 저장압·온도, 퍼지량 | A05/A06 pneumatic panel Flowmeter, Reservoirs, TOWERS; kW 및 퍼지 유량은 별도 필요 |
| 공정 포트 | 공유 전력의 명시된 배부량 또는 독립 전력 | 실제 전달량, 압력, 품질, 요구량 | A09 Q[L/min], P[bar]; A08 압력·공정 step, 전류; 서로 다른 설비이므로 조인 금지 |
| 공장 전체 | 시스템 경계 안의 합산 실전력 | 전달 공기량의 합, 누설·퍼지·저장량 변화 | A10의 공기 유량/압력 파일 후보; 전력 매핑 not found |

위 대응 근거: https://www.atlascopco.com/en-us/compressors/cagi-data-sheets ; https://doi.org/10.1038/s41597-022-01877-3 ; https://doi.org/10.3390/machines14091063 ; https://doi.org/10.1016/j.dib.2024.110619 ; https://zenodo.org/records/13927178 .

FAD는 압축기 출구에서 공급한 공기를 명시된 흡입 상태의 체적으로 환산하는 시험량이다. A01은 ISO 1217 Annex C, A02/A03은 Annex E에 따른 패키지 토출단 계측 및 ACFM의 흡입조건 기준을 주석 a에 명시한다. 공압 센서의 고압 라인 실제 체적과 이미 표준화된 유량은 구별한다. https://www.iso.org/standard/44769.html ; https://www.atlascopco.com/en-us/compressors/cagi-data-sheets ; https://www.nrel.gov/docs/fy21osti/77820.pdf .

기호와 단위(이 보고서의 내부 규약):

| 기호 | 단위 | 정의 |
|---|---|---|
| p_1,p_2 | Pa(abs) | 압축기 흡입·토출 절대압 |
| p_g,p_atm | Pa | 게이지압과 대기 절대압, p_abs=p_g+p_atm |
| T_1,T_r | K | 흡입온도와 기준온도 |
| phi | 1 | 상대습도(0~1) |
| p_sat(T) | Pa | 포화 수증기압 |
| q_a,q_r | m³/s | 현지 실제 체적유량과 기준체적유량 |
| Q_L | m³(ref)/s | 전부하 기준유량 |
| P_L,P_U,P_O | kW | 전부하, 안정 무부하, 정지/대기 패키지 실전력 |
| m,V_s,T_s | kg,m³,K | 저장조 건조공기 질량, 유효 기하 체적, 온도 |
| q_d,q_del,q_leak,q_purge | m³(ref)/s | 수요 요청, 실제 전달, 누설, 퍼지 |
| x_Q,f_L | 1 | 평균 유량/정격 용량, 부하시간/창 전체시간 |
| E,V_r,SEC | kWh,m³(ref),kWh/m³(ref) | 실전력 적분, 통과 기준체적, 비에너지 |

이상기체 건조공기 질량수지로부터(도출식; 기준 상태 선택은 프로젝트 규약):

$$
p_{da}=p_{abs}-\phi p_{sat}(T),\qquad q_r=q_a\frac{p_{da}}{p_r}\frac{T_r}{T}.
$$

계량기가 이미 기준상태 유량을 출력하면 이 환산을 중복 적용하지 않는다. p_r=100000 Pa(abs), T_r=293.15 K는 본 프로젝트 내부의 선택이며 원래 계량기 조건이 아니다. 압축기 흡입 유량의 보정에 필요한 원 시험 온도·습도·대기압과 수분 처리 정보가 없으면 원래 단위로 보존하고 내부 기준체적을 추정하지 않는다. 근거: https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 .

### 2.2 원자료 수집 시 계측 계약

다음 항목은 자료를 다운로드한 뒤 작성할 데이터 매니페스트의 제안이다.

| 데이터 | 필수 메타데이터 | 공개 자산의 대표 함정 |
|---|---|---|
| 전력 | 3상 실전력/적산 kWh, CT/PT, 교정, 경계, 동기시각 | MetroPT의 한 상 전류 A는 kW가 아님 |
| 유량 | 측정 단면, 실제/표준 체적 또는 질량, 기준 p/T/RH, 양방향 여부, 계기 범위 | A09의 Standard L/min을 배관압으로 다시 보정하지 않음 |
| 압력 | 센서 위치, 게이지/절대, 교정·FS, 단위 | A01 카탈로그 psig, A05의 bar는 명시된 압력 정의를 확인해야 함 |
| 모드 | loaded/unloaded/off, VFD speed, 타이머, 신호 극성 | MetroPT의 COMP와 DV_electric 논리 의미가 다름 |
| 수요 | 포트별 요청/전달량, 최소 서비스 압력, 공정 상태 | A08 step별 압력은 유량이 아님 |
| 시각 | 시간대, 시작/끝 convention, 실제 delta, 중복/누락 | UCI MetroPT-3 샘플링 서술 상충 |
| 품질 | 노점, 입자/오일 등급 및 허용 조건 | 공개 자산 전체에서 동기 품질 이력 not found |

근거: A09 §2.1–2.2 https://doi.org/10.3390/machines14091063 ; A05 Methods https://doi.org/10.1038/s41597-022-01877-3 ; A07 Variables https://archive.ics.uci.edu/dataset/791/metropt%2B3%2B ; A08 Specifications table https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/ ; 미국 DOE 시험 절차 https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; 품질 분류 https://www.iso.org/standard/46418.html .

부하율 정의는 두 개를 분리한다.

$$
x_Q=\frac{\sum_k q_{r,k}\Delta t_k}{Q_L\sum_k\Delta t_k},
\qquad
f_L=\frac{\sum_k \Delta t_{L,k}}{\sum_k\Delta t_k}.
$$

같은 정속 압축기의 안정한 L/U 사이클, q_U=0 및 일정 Q_L 조건에서는 두 값이 같지만 VSD·블로다운·저장 변화가 있는 수요 경계에서는 반드시 같지 않다. 모터 전류비 I/I_r, 회전수비도 별도 변수다. ORNL의 제어별 모델과 MetroPT 실제 신호의 구분 근거: https://industrialresources.ornl.gov/measur/suite/docs/topics ; https://doi.org/10.1038/s41597-022-01877-3 .

## 3. (b) 구현 재사용: ORNL MEASUR-Tools-Suite를 독립 계산 기준으로

### 3.1 도구와 설치 경로

DOE의 MEASUR는 과거 AIRMaster+ 등의 기능을 통합한 도구다. ORNL은 무료 웹·오프라인 데스크톱 버전과 공개 소스를 제공한다. 구 AIRMaster+ 및 LogTool은 DOE 페이지상 레거시 도구로 분류된다. 2025년 이후 유지보수 정책 및 실제 파일별 이용 조건은 공식 페이지에서 확인한다. https://www.energy.gov/cmei/ito/measur ; https://industrialresources.ornl.gov/measur/ ; https://www.compressedairchallenge.org/toolbox .

우선 재사용 대상은 UI 전체가 아니라 계산 엔진 https://github.com/ORNL-AMO/MEASUR-Tools-Suite 이다. README는 C++ 네이티브 및 WASM/Node, npm 설치 방법을 제공한다. 2018 UT-Battelle 저작권 및 자체 permissive 라이선스가 명시되며 수정·배포 시 LICENSE.txt의 전체 조건을 보존해야 한다. SPDX 식별자, 이번 조사에서 확인한 고정 커밋의 SHA와 전체 clone 바이트 크기: not found. 현재 브랜치의 문서와 배포 패키지가 서로 다른 버전일 수 있으므로 사용 시 고정한다. 구 AMO-Tools-Suite는 2025-01-30 archive 처리되었고 후속 저장소로 전환을 명시한다. https://github.com/ORNL-AMO/MEASUR-Tools-Suite/blob/develop/LICENSE.txt ; https://github.com/ORNL-AMO/AMO-Tools-Suite ; https://www.npmjs.com/package/measur-tools-suite .

| 재사용할 지점 | 소스/문서 위치 | 우리 검증 대상 |
|---|---|---|
| load_unload_compressor.h | include/compressedAir/assessment | 사이클 평균 P(Q), 블로다운과 저장 용량 영향 |
| start_stop_compressor.h | 같은 디렉터리 | 완전 정지형 평균 에너지 |
| vfd_compressor.h | 같은 디렉터리 | 최소·중간·최대 유량 anchor 및 경계 |
| centrifugal_compressor.h | 같은 디렉터리 | blow-off, modulation, useful/bypass flow 분리 |
| compressor_catalog.h, compressor.h | 같은 디렉터리 | 카탈로그 구조, 유량/전력 기준과 제어 유형 |
| tests, BUILD.md, bindings-wasm | repository root | 테스트·빌드·WASM API 확인 및 버전 고정 |

원문: https://industrialresources.ornl.gov/measur/suite/docs/dir_240bb1aceb5e5d2d6f6015e71145a984 ; https://industrialresources.ornl.gov/measur/suite/docs/namespacecompressed__air_1_1assessment ; https://github.com/ORNL-AMO/MEASUR-Tools-Suite .

공개 문서상 API 목록에는 LoadUnload, ModulationUnload, BlowOff, ModulationWithoutUnload, StartStop, VariableDisplacementUnload, MultiStepUnloading, Vfd 등 제어 타입이 있다. TypeScript 엔진에서는 npm 패키지의 WASM 호출과 자체 수치 모델을 동일 입력에서 비교할 수 있다는 설계 제안이다. 빌드 또는 테스트 실행, 개별 실제 API 호출, 테스트 통과 수치: not found(미실행). 소스: https://industrialresources.ornl.gov/measur/suite/docs/namespacecompressed__air_1_1assessment ; https://github.com/ORNL-AMO/MEASUR-Tools-Suite .

### 3.2 평균 사이클을 이용한 코드 비교식

ORNL Load/Unload Compressor Assessment Model 문서에 따르면 주기 내 여러 구간의 소비 에너지를 합산한다. 일정 수요 Q에서 저장조의 압력 감소 시간과 블로다운 구간은 다음과 같다(원문은 미국 단위계). https://industrialresources.ornl.gov/measur/suite/docs/group__load__unload__compressor__assessment .

$$
t_U=\frac{60V_s(P_{UL}-P_{FL})}{Q P_{atm}},\quad
t_{bd}=\min(t_{bd,set},t_U),\quad
\tau_{bd}=\frac{t_{bd,set}}{\ln(1/\epsilon)}.
$$

여기서 V_s는 ft³, Q는 ACFM, P_UL과 P_FL은 psig, P_atm은 psia, t 및 tau는 초다. 문서의 epsilon=0.02는 legacy decay tolerance(코드상 상수)이지 독립 측정된 압축기 물성 상수가 아니다. 무차원 변환을 정확히 유지한다. 예컨대 동일 온도·건조공기 조건으로 체적을 통일한 SI식은 $t_U=V_s\Delta p/(q_1p_1)$이며 여기서 V_s[m³], q_1[m³/s] 및 p_1과 Δp[Pa]를 사용한다. 흡입온도와 저장온도가 다르면 질량으로 표현한 별도 식을 쓴다. 근거: 동일 ORNL 문서 및 https://www.iso.org/standard/44769.html .

평균 전력의 기본 계산은 다음과 같다(에너지 적분의 직접 유도).

$$
E_c=\frac{\sum_{j}P_j t_j}{3600},\qquad
\bar P_c=\frac{3600E_c}{\sum_j t_j}.
$$

j는 modulation, blowdown, off-load, reload, pump-up 등 구간이다. 실제 블로다운 전력이 시간 함수라면 해당 구간 P_j t_j를 적분으로 대체한다. ORNL 문서는 역으로 평균 전력에서 유량을 찾을 때 76 유량점을 샘플링해 6차 곡선을 적합한다. 이 역함수는 회귀 근사이며 원래 함수의 전역 일대일성을 증명하지 않는다. https://industrialresources.ornl.gov/measur/suite/docs/group__load__unload__compressor__assessment .

같은 문서의 modulation stage 모델을 보존하면 다음과 같다.

$$
P_m=P_{floor}+(P_{max}-P_{floor})(Q/Q_{FL})^n,\quad
P_{floor}=f_{P,FL}P_{max}.
$$

P_m, P_floor, P_max는 kW, Q와 Q_FL은 같은 체적유량 단위, f_P,FL은 무차원, n=1(modulation) 또는 2(variable displacement)이라는 구현 선택이다. 지수의 제조사별 독립 측정 분포와 범용 적합성: not found. https://industrialresources.ornl.gov/measur/suite/docs/group__load__unload__compressor__assessment .

우리 쪽 장부에서 각 틱은 내부 상태천이로 분할하고 $E_k=\sum_j P_{k,j}\Delta t_{k,j}/3600$ [kWh], $V_k=\sum_j q_{r,k,j}\Delta t_{k,j}$ [m³(ref)]로 기록한다.

$$
SEC_W=\frac{\sum_{k\in W}E_k}{\sum_{k\in W}V_k}.
$$

분모 0인 창의 SEC는 undefined로 남기며 전력 손실은 사라지지 않는다. q_r=0으로 정지 및 무부하를 같은 상태로 표시하지 않는다. 근거: https://www.iso.org/standard/66998.html ; https://industrialresources.ornl.gov/measur/suite/docs/topics .

저장조의 등온 초기 모델(프로젝트 제안)은 $\rho_r=p_r/(R_{da}T_r)$, $m_{k+1}=m_k+\rho_r\Delta t_k(q_{in}-q_{del}-q_{leak}-q_{purge})$, $p_{s,abs}=mR_{da}T_s/V_s$다. 습공기의 전체 압력과 건조공기 분압은 혼동하지 않는다. 상태 제어는 p_low에서 load, p_high에서 unload, 타이머에 따라 stop이라는 별도 제어 블록으로 구성한다. 일정 수요의 정상 사이클에서 ORNL 평균 전력과 비교하고, 변화하는 수요·시퀀싱·다중 저장조에 대해서는 독립 계측을 요구한다. 근거: https://industrialresources.ornl.gov/measur/suite/docs/group__load__unload__compressor__assessment ; https://doi.org/10.1038/s41597-022-01877-3 .

### 3.3 알려진 결함 및 재사용 시 금지사항

- 2026-09-08 MEASUR-Tools-Suite 공개 이슈 목록 #401은 compressed_air_leak_survey의 bag-method 연간 전력량과 비용 출력이 문서 단위 대비 1000배 작다는 보고를 담고 있다. 해당 개별 이슈 본문 열기는 실패했으므로 수정 여부 및 영향 버전은 not found. 이슈 목록의 open 표기만 확인했다. https://github.com/ORNL-AMO/MEASUR-Tools-Suite/issues ; https://github.com/ORNL-AMO/MEASUR-Tools-Suite/issues/401 .
- #379 Compressor Refactor and Documentation 및 #355 CA Operating Cost Calculator도 공개 이슈 목록에서 확인된다. 이슈 존재가 계산 전체의 실패를 뜻하지 않는다. https://github.com/ORNL-AMO/MEASUR-Tools-Suite/issues ; https://github.com/ORNL-AMO/MEASUR-Tools-Suite/issues/379 ; https://github.com/ORNL-AMO/MEASUR-Tools-Suite/issues/355 .
- 문서 기반 독립 차원검사: https://industrialresources.ornl.gov/measur/suite/docs/group__compressed__air__reduction__electricity__formula 는 P_specific을 kW/100 scfm, C를 ft³/year로 설명하면서 표시 수식에는 제어 보정 백분율 /100과 60에 의한 변환만 보인다. 이 두 변수 설명을 문자 그대로 적용하면 추가적인 /100(100 scfm 단위 변환)이 필요하다. 실제 코드 입력이 이미 kW/scfm으로 변환되는지 여부는 확인하지 않았으므로 코드 버그로 단정하지 않는다. kW/100 cfm과 kW/cfm을 섞는 회귀 시험을 작성해야 한다.
- 기본 compressor catalog의 모든 레코드가 직접 실측인지, 출처별 독립성, 데이터 행 수 및 개별 시험 불확실성: not found. 따라서 기본값을 새 관측치로 승격하지 않는다. https://industrialresources.ornl.gov/measur/suite/docs/topics .
- 버전을 고정하지 않고 최신 npm 결과를 정답으로 쓰는 것, 문서 식만 보고 transient 시뮬레이터 전체를 검증했다고 주장하는 것, 입력/출력의 단위를 바꿔도 동일하다고 가정하는 것은 금지한다(프로젝트 권고).

## 4. (c) 신규 제품 성능표 — 계수, 범위, 정적 검증 숫자

### 4.1 A01 G 55: 3개 압력 정격의 공개 선언점

Atlas Copco (2025-10-27), G 55, 단단 스크류·공랭식·75 hp, Preliminary Data, CAGI fixed-speed sheet, 항목 3~13. 다음 표는 새로 확인한 100/125/150 psig 문서의 해당 항목을 비교한 것이다. 175 psi 링크는 존재하지만 직접 읽기 실패하여 수치는 not found.

| p_FL (psig) | p_max,full flow (psig) | Q_L (acfm) | P_U (kW, zero flow) | P_L (kW) | Specific power (kW/100 cfm) | isentropic efficiency (%) |
|---:|---:|---:|---:|---:|---:|---:|
| 100 | 107 | 384.9 | 13.7 | 64.7 | 16.8 | 79.06 |
| 125 | 132 | 353.9 | 12.9 | 65.0 | 18.4 | 81.78 |
| 150 | 157 | 330.9 | 12.1 | 66.4 | 20.1 | 82.43 |

출처(각 행 순서대로):
- https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/ct-usa-documents/cagi-sheets-g37-through-g75/G%2055%20-%20100psi%20-%20Air%20Cooled.pdf
- https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/ct-usa-documents/cagi-sheets-g37-through-g75/G%2055%20-%20125psi%20-%20Air%20Cooled.pdf
- https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/ct-usa-documents/cagi-sheets-g37-through-g75/G%2055%20-%20150psi%20-%20Air%20Cooled.pdf

계산된 무부하 비 a=P_U/P_L은 0.2117, 0.1985, 0.1822(약 18.2–21.2%)이다. 이는 G 55의 세 선언 사양 범위이지 모든 압축기의 측정 분포가 아니다. 같은 모델명이나 75 hp라도 압력 등급별 실제 구성과 동일 일련번호 시험인지를 확인할 수 없다. 따라서 압력 간 보간은 아래 검증용 surrogate 시험으로만 쓴다.

같은 ACFM 기준체적에서 full-load 비에너지는 $SEC_L=P_L/(60Q_L\cdot0.028316846592)$이다. 계산상 각각 약 0.0989, 0.1081, 0.1181 kWh/m³(inlet). 이 값들은 원래 흡입조건을 공통 100 kPa/20°C로 변환한 값이 아니다. 차이의 원인은 전력과 용량 양쪽의 변화에 있으며, 압력만 변화시키는 실제 한 대의 민감도라는 주장은 미확정이다.

CAGI 주석 e는 이 유량 구간(53~529.7 cfm)에 유량 ±5%, specific energy ±6%, zero-flow power ±10% 허용공차를 제시한다. 이 공차는 제조사 선언/제품 시험의 허용범위이지 계측기의 표준불확실성이나 통계 신뢰구간이 아니다. 제조사 PDF는 데이터가 독립 검증된 결과가 아니라는 고지를 포함한다. CAGI 프로그램은 참여 업체에서 무작위로 장비를 선정하여 시험하는 제도이며 프로그램 참여와 모든 선언점의 독립 확인은 같지 않다. https://www.cagi.org/performance-verification/ ; 위 세 PDF의 주석 및 허용공차 표.

### 4.2 A02/A03 VSD: 서로 다른 용량군을 이용한 맵 검증

Atlas Copco (2020), GA55VSD+, 단단 공랭식, 102 psig, 항목 8/9. 원문 추출값을 유량 순서 및 P/Q로 대조했다.

| Q(acfm) | P(kW) | 산출 100P/Q (kW/100 acfm, 약) |
|---:|---:|---:|
| 55.5 | 12.4 | 22.34 |
| 85.5 | 16.8 | 19.65 |
| 140.5 | 25.0 | 17.79 |
| 178.6 | 30.7 | 17.19 |
| 355.6 | 59.8 | 16.82 |
| 398.8 | 67.7 | 16.98 |

원문: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga37lvsd-75vsdplus/GA55VSD%2B-%20102psi%20Air%20Cooled.pdf .

Atlas Copco (2021), GA22VSDS-150 C90, 단단 공랭식, 원문 항목 3은 102 psig. 웹 목록의 150 psi 링크 및 모델 suffix와 실제 시험 압력은 다르게 기록되어 있으므로 URL/모델명에서 압력을 추정하지 말고 항목 3을 사용한다.

| Q(acfm) | P(kW) | 산출 100P/Q (kW/100 acfm, 약) |
|---:|---:|---:|
| 34.3 | 6.4 | 18.66 |
| 55.5 | 9.7 | 17.48 |
| 98.4 | 16.4 | 16.67 |
| 119.7 | 19.7 | 16.46 |
| 142.3 | 23.4 | 16.44 |
| 176.4 | 29.1 | 16.50 |

원문: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsds/GA22VSDs%20150%20-%20102psi%20Air%20Cooled.pdf . 위 마지막 열은 반올림된 입력전력과 유량으로 재계산했기 때문에 원문 specific power 표시와 소폭 다를 수 있다.

두 자료에서 최소 용량비는 각각 55.5/398.8=0.1392, 34.3/176.4=0.1944. zero-flow 항목은 둘 다 0.0 kW로 표시되나 주석 c는 측정 no-load power가 1% 미만이면 0 또는 유의하지 않음으로 보고할 수 있다고 설명한다. 따라서 0을 모든 유량 0 구간의 정확한 실측 전력으로 강제할 수 없다. 실제 standby 시간·start energy·최소 속도 이하의 제어 및 과도전력: not found. 원문 PDF 두 건, 항목 9/주석 c 참조.

이산시간 VSD의 정적 맵은 원래 단위에서 인접 관측점 $(Q_i,P_i)$ 사이에서

$$
\widehat P(Q)=P_i+\frac{Q-Q_i}{Q_{i+1}-Q_i}(P_{i+1}-P_i),\qquad Q_i\le Q\le Q_{i+1}.
$$

보간식의 단위는 Q_i와 Q가 같고 P_i와 P가 kW다. 위 두 공개 맵에서는 55.5~398.8 acfm 및 34.3~176.4 acfm, 각 102 psig 선언조건의 양의 유량 범위만 보간한다. zero-flow와 첫 양의 유량점 사이를 직선으로 연결하여 임의 저유량 효율을 산출하지 않는다. 두 모델의 동일 일련번호 흡입 온도·습도별 교차 맵, 과도전력, 제어 로그 및 제조사 원시험 계측 불확실성: not found. 공차는 Annex E 표에 따르며 17.6~53 cfm 유량 ±6%/비에너지 ±7%, 53~529.7 cfm ±5%/±6%로 각 자료에 기재된다. 출처: 위 두 PDF 주석 d.

### 4.3 추가 카탈로그 수집 전략과 공개 라이선스

Atlas Copco의 제품 페이지는 여러 정속·VSD 계열, 복수 압력 및 공랭/수랭 구성을 나열한다. CAGI 참여사 디렉터리는 여러 제조사 및 냉동식 건조기 시트 링크를 제공한다. 이들 소스에서 전체 기계 모델별 파일을 모아 회사/모델/압력/냉각/오일 방식/버전 단위로 나눌 수 있다. 이번 보고서는 5종 시트만 원문 수치 확인했으며 전체 카탈로그 수와 일괄 재배포 허락, 독립 시험 장비별 raw table은 not found. https://www.atlascopco.com/en-us/compressors/cagi-data-sheets ; https://www.cagi.org/performance-verification/ .

DOE CCMS는 제조사가 제출한 인증정보의 검색 및 다운로드 서비스다. 현재 기본 모델 중 제출 시점 조건을 만족하는 인증 자료가 공개된다는 설명과 데이터 정확성에 대한 DOE 보증 부재가 명시된다. 압축기 범주에서 확보 가능한 정확한 컬럼/행 수 및 실제 다운로드 파일, 권리 조건: not found(제품 목록 열기 403). 이 데이터는 제조사 시트와의 교차 대조 후보이지 서로 독립된 현장 실측의 반복은 아니다. https://www.regulations.doe.gov/certification-data/ ; https://www.regulations.doe.gov/certification-data/products.html .

## 5. (d) 실제 측정 시계열과 재현 패키지

### 5.1 A05/A06 MetroPT: 저장·부하 상태를 직접 관찰하는 자료

Veloso, B., Ribeiro, R.P., Gama, J., Pereira, P.M. (2022), The MetroPT dataset for predictive maintenance, Scientific Data 9, 764. 논문 Methods, Fig.1(압축기 공기 공급 장치 구성), Figs.2–3(정상 아날로그/디지털 시계열), Table 2 및 Figs.6–8(고장 이력), Data Records, Code availability를 참고한다. 데이터 DOI: https://doi.org/10.5281/zenodo.6854240 ; 논문: https://doi.org/10.1038/s41597-022-01877-3 .

실제 운행 철도 차량의 공기 생산 장치(APU) 자료다. 압축기 압력 TP2, 패널 압력 TP3, 저장조 압력 Reservoirs, 유량 Flowmeter(m³/h), 오일온도, 모터 전류, 밸브/건조탑 상태를 기록한다. 압력 하강에 대응하는 MPG 및 LPS 신호가 있다. 논문 설명의 부하 전류 약 7 A, 무부하 약 4 A, 정지 약 0 A, load trigger 8.2 bar와 경보 7 bar는 해당 장치의 예로만 사용한다. 제조 공장의 압축기 정격 전력비로 이전하지 않는다. https://doi.org/10.1038/s41597-022-01877-3 , Methods.

센서 기종의 원문 위치: Methods의 Analog sensors 및 References 4–7(압력 IFM PT5414, 온도 WIKA TC12-M, 유량 IFM SD6500, 전류 LEM AT-B420L). 해당 장치에 대한 실제 교정 성적서, 현장 설치/기준 상태의 불확실성 및 동기 오차 budget: not found. 기종의 일반 카탈로그 공차가 개별 실제 시험 교정값과 같다고 가정하지 않는다. https://www.nature.com/articles/s41597-022-01877-3 .

MetroPT2 V2는 원문 페이지에서 2022-04-28~07-28, 1 Hz 및 7,116,940점이라고 설명한다. 파일의 메타데이터는 dataset_train.csv MD5 83c713c0f8a6c2f24418cca999b2a8eb, MetroPT2.csv MD5 056e04fd1874eaef4697d6b6657502c3 이다. 두 파일은 중복 가능성을 검사하기 전 독립 반복으로 세지 않는다. 2022-06-04 10:19:24.300~14:22:39.188 공기 누설과 2022-07-11 10:10:18.948~07-14 10:22:08.046 오일 누설 이력은 해당 페이지 Failure Information에 있다. https://zenodo.org/records/7766691 .

검증할 수 있는 것: 압력밴드에서 모드 전환의 방향, 정상 사이클 주기, 저장조 압력 및 상태 시계열, 공급 장치 패널 유량 응답, 누설 사건 구간에서 공급 부족 신호. 검증할 수 없는 것: 실제 유용한 모든 말단 소비량, 건조기 퍼지 유량, 시설 전체 전력, 제조 공장 전력 SEC 및 일괄 수요 프로파일의 보편 대표성. 특히 Flowmeter가 압축기 공급측에 있으면 소비측 수요로 입력할 수 없다. 공급 유량을 입력으로 주는 조건부 저장압 시험은 제어기의 자체 유량 예측 시험과 분리한다. 출처: https://doi.org/10.1038/s41597-022-01877-3 ; https://zenodo.org/records/7766691 .

A05 Zenodo 원 파일 페이지 접근은 429로 실패했고 A06은 파일 목록만 열람했다. A05/A06 데이터 레코드의 정확한 라이선스 값은 not found(논문 라이선스와 혼동 금지). 규모 및 기간의 독립 재검사도 not found.

### 5.2 A07 UCI MetroPT-3: 공개 상태기계 회귀 자산

Davari, N., Veloso, B., Ribeiro, R.P., Pereira, P.M., Gama, J. (2021), Predictive maintenance based on anomaly detection using deep learning for air production unit in the railway industry, IEEE DSAA, DOI https://doi.org/10.1109/DSAA53316.2021.9564181 . UCI 자료 인용은 Davari, Veloso, Ribeiro, Gama (2021), Dataset DOI https://doi.org/10.24432/C5VW3R . 기증일 2023-03-21. 원 데이터: https://archive.ics.uci.edu/dataset/791/metropt%2B3%2B .

데이터 설명은 2020년 2~8월, 15개 센서 및 1,516,948행, 레코드별 timestamp를 명시한다. 다운로드 또는 ucimlrepo fetch_ucirepo(id=791) 사용 가능. 정확한 취득 경로 및 라이선스(CC BY 4.0)는 UCI 페이지 Dataset Files/License에 있다.

중요한 자료 결함: 같은 페이지 상단은 1 Hz logging, Additional Variable Information은 0.1 Hz sampling으로 표기한다. 고장 보고 표에는 #1 번호 중복 및 두 번째 고장의 날짜와 maintenance 날짜 서술 불일치가 있다. 즉 10초/1초 간격이나 모든 고장 시각의 정합성을 설명 페이지에서 그대로 확정하면 안 된다. timestamp 차이의 분포, 중복, 빠진 구간을 먼저 검사하고 원 기록자 확인을 거친다. https://archive.ics.uci.edu/dataset/791/metropt%2B3%2B .

Caudal Impulse는 디지털 펄스 신호이며 A05의 아날로그 Flowmeter(m³/h)와 동일 컬럼이 아니다. 펄스당 부피 K[m³/pulse], 손실 펄스 처리 및 샘플링 방식이 없다면 $V=K N$의 N[pulse]를 올바르게 적분할 수 없다. 해당 K: not found. 동일하게 단상 전류로 $P=\sqrt{3}U_{LL}I\cos\theta/1000$ [kW]를 얻으려면 균형 3상 가정에서 선간전압 U_LL[V], 전류 I[A], 실제 역률 및 왜곡을 고려해야 한다. 특히 무부하 역률을 모르면 4/7을 무부하 전력비로 변환할 수 없다. 직접 실전력·전압·역률 이력: not found. 근거: UCI Variables 및 https://bptraining.ornl.gov/wp-content/uploads/2022/09/Compressed-air-sourcebook-by-DOE_3rd-Edition.pdf ; https://industrialresources.ornl.gov/measur/suite/docs/topics .

공개 권리가 명시된 상태기계 재생 테스트용으로는 유용하다. 제조 공장에 해당 압력밴드나 누설량을 직접 적용하는 것은 금지한다.

### 5.3 A08 실제 제조 공정의 공압 및 전류 시그니처

Žiga Stržinar, Boštjan Pregelj, Janko Petrovčič, Igor Škrjanc, Gregor Dolanc (2024), Time series insights from the shopfloor: A real-world dataset of pneumatic pressure and electrical current in discrete manufacturing, Data in Brief 55, 110619, DOI https://doi.org/10.1016/j.dib.2024.110619 . 데이터 v2 https://data.mendeley.com/datasets/ypzswhhzh9/2 (CC BY 4.0); 논문 공개 위치 https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/ .

유럽의 소형 전동 구동부 EOL 테스트 설비에서 공압선 압력, 설비 액추에이터 집합 전류, 내부 step 전환을 동기 계측하였다. 7일, 약 150개 제품, 24 step 및 3,674 labeled segments, 100 Hz라는 규모는 논문 초록/Specifications table의 설명에 근거한다. CSV 또는 pickle을 다운로드하여 사용한다. Mendeley 레코드의 개별 파일명, 전체 크기, 해당 압력/전류 계기의 교정 불확실성: not found(파일 목록 미표시, 논문 본문 열기는 접근 제한). https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/ ; https://data.mendeley.com/datasets/ypzswhhzh9/2 .

우리에게 직접 가치가 있는 것은 공정 상태별 압력 변화와 전류 시그니처의 고빈도 정렬이다. 예컨대 제품 단위 시퀀스에서 각 step의 체류시간·압력 최저값·압력 강하 회복시간을 검증할 수 있다. 단, 그 신호는 압축공기 유량이 아니며 전류는 공장 공급기 전력이 아니다. P(t)나 Q(t) 모델의 수치 계수 학습 자료로 사용하려면 추가 유량계와 공급기 실전력 동기 측정이 필요하다. 동일 제품의 인접 segment를 무작위 train/test로 나누지 않고 제품 또는 연속 날짜 단위로 보류한다(검증 설계 제안).

### 5.4 A09 LEADI: 공정 포트의 직접 유량 측정, 사전 분할 및 계측 불확실성

Tanya Titova, Rosen Kosturkov (2026), LEADI: Operating-Mode-Aware Machine Condition Monitoring for Leak-Related Energy Anomalies—A Before-and-After Maintenance Study of a Single Production Asset, Machines 14(9), 1063. https://doi.org/10.3390/machines14091063 ; https://www.mdpi.com/2075-1702/14/9/1063 .

논문 §2.1은 생산 설비에서 동일 계측 체계로 전후 두 기간을 관찰했다고 기술한다. SMC PFMB7202-F06-F 열식 유량계(Standard reference condition, 4–20 mA), SMC ISE30A 압력센서, CS Instruments 로거, 2초 기록 간격을 명시한다. 전 2019-06-14~21, 303,266 레코드, 후 2019-08-27~09-03, 302,400 레코드. 논문 Fig.1은 1분 중앙값으로 시각화한 Q/P, Fig.2 계측 경계, Fig.4 일별 중앙값, Fig.5 유량 분포이다. 계산에는 원래 2초 자료가 사용되었다고 보고한다.

저자가 지정한 데이터/코드 DOI: https://doi.org/10.5281/zenodo.22255804 ; https://doi.org/10.5281/zenodo.22256029 . 논문은 익명화된 Q/P 원자료 및 공개 코드, 입력 CSV 두 파일의 SHA-256 확인, Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0 등의 환경을 기술한다(§2.7, Data Availability Statement). 두 레코드 열기는 실패했으므로 실제 파일·해시 값·라이선스·파일 크기와 코드 실행 재현: not found. 논문에 기재된 공개 선언과 실제 다운로드 성공을 구별한다.

계측 불확실성이 비교적 명시적인 자료다. §2.7의 PFMB7202 nominal 20~2000 L/min, ±3% FS는 ±60 L/min의 카탈로그 표시 한계로 해석한다. 저자들은 이것이 두 시기 차이의 표준불확실성이나 CI가 아님을 명시한다. 동일 계측계의 공통 offset과 drift를 구별하기 위한 표현은 다음과 같다(논문의 개념식을 재표현).

$$
\tilde Q_c=(1+\epsilon_g)Q_c+b+d_c+\eta_c,
$$

여기서 c는 campaign, Q와 Qtilde, b, d_c, eta_c는 L/min, epsilon_g는 공통 상대 gain 오차다. b는 두 campaign의 차이에서 상쇄될 수 있지만 d_c의 차이는 교정 이력 없이는 확인할 수 없다. 압력센서의 실제 교정 및 campaign 간 drift 계수: not found. https://www.mdpi.com/2075-1702/14/9/1063 , §2.7.

저자들은 동일 168시간(7일) 관측창에서 소비량 4743.8→3373.0 m³, 감소량 1370.8 m³(28.90%)를 보고했고, 진단 적합 상태의 일별 대표 유량 차이 122.0 L/min(95% day-block bootstrap CI 114.6~132.3)을 제시했다(§3.1). 이 신뢰구간은 날 사이의 변동을 반영하는 통계량이지 교정 불확실성을 포함한 완전한 계량학적 신뢰구간이 아니다. $|\delta|=60$ L/min 차등 drift 가정의 결정론적 감도 예시는 차이가 62~182 L/min으로 바뀐다는 것이다. 실제 drift 값을 측정한 것이 아니다. 출처: https://doi.org/10.3390/machines14091063 .

원 논문의 분석은 1~5일 학습/보정, 6~7일 보류를 사용했다. 60분 창에서 전 19/19, 후 0/17 적합창의 이상 판정, 전체 창 대비 적합창 coverage 39.6%/35.4%. 단순 5분위수 comparator는 47/48 대 1/48을 보고했다. 즉 이 자료는 특정 기계의 비교 가능한 조건에서 공기 소비량 차이를 검증하는 데 적합하지만 전체 시간의 완전한 진단이나 보편 누설 검출은 검증하지 않는다. 소스: 동일 논문 Abstract, §4.2.

본 연구의 핵심은 저자들이 압축기 스테이션 SEC를 실측하지 않았다고 명시한 점이다. $\Delta E=SEC_{assumed}\Delta V$는 시나리오 값일 뿐 실측 전력 절감이 아니다. 두 기간 사이 실제 생산 믹스 및 전체 공급 시스템 상태와 모든 환경조건의 동기 측정도 없고, 저부하 상태가 PLC로 독립 확인된 것이 아니다. 따라서 공정별 수요 곡선 후보와 누설 관측량 검증에는 사용하되 전력 모델 E4는 부여하지 않는다. https://doi.org/10.3390/machines14091063 , §4.2 및 Conclusions.

### 5.5 A10 기존 IES 데이터 후보의 보충: 공장 경계 열 매핑

Yuan 등 (2024), Data for an IES from a real industrial park, Zenodo v2 DOI 10.5281/zenodo.13927178. 기존 C101에서 이미 찾은 자료라 중복 설명은 피하고 이번에 확보한 파일 식별 정보만 남긴다. https://zenodo.org/records/13927178 .

| 파일 | 저장소 표시 크기 | MD5 | 재사용 판정 |
|---|---:|---|---|
| preair_G.xlsx | 194.8 kB | a70d5d322672df8be938a850c6d79ffb | 공기 유량 열 후보 |
| preair_P.xlsx | 336.0 kB | 2f5aff2892f4d64ea0d1a163aa5c76b4 | 공기 압력 열 후보 |
| micro_ele.csv | 10.3 MB | 74ef6d239cd48d7d233a42869b048175 | 전기 계통 데이터 후보, 압축기 분기 계량인지는 미확인 |
| ele_volt.xlsx | 3.6 MB | f4991eebd1f7044fe8888da7038a597a | 전압 데이터 후보 |

모든 열의 물리 단위, 참조 상태, 스테이션 위치, 시간대, 압축기 공급전력 대응 및 계측기 정확도는 not found(실제 XLSX/CSV 내용 미열람). 권리란의 라이선스 값도 웹 추출에서 미노출이다. 공개된 저장소는 해당 자료를 중국 산업단지의 운영 이력 및 T-STGCN용 pickle 형식이라고 설명한다. 코드 링크 https://github.com/Lirdon/TSTGCN 은 시공간 모델용 후보이며 라이선스·구체 구현·실행 결과는 미확인. 피클은 역직렬화하기 전에 출처·무결성을 확인하고 가능한 한 CSV/XLSX부터 읽는 것이 프로젝트 규칙이다.

### 5.6 보조 자료와 제외 기준

A11: David Johnson, Jakob Kirner, Sascha Grollmisch, Judith Liebetrau (2020), Compressed Air Leakage Detection Using Acoustic Emissions with Neural Networks, Inter-Noise 2020. Fraunhofer의 실험 공압 네트워크에서 세 가지 누설 유형 및 다섯 가지 잡음 조건, 4개 마이크를 사용한 공개 음원이다. 5,592 파일, 48 kHz/32 bit, 30초 음원, 평가 목적 CC BY-NC-ND 4.0. https://www.idmt.fraunhofer.de/en/publications/datasets/isa-compressed-air.html ; https://zenodo.org/record/7551606 . 실제 다운로드는 429로 실패했다. 소리 기반 누설 분류를 별도 AMS 과제로 평가할 수 있으나 음향 dB를 압축공기량 또는 전기에너지로 직접 바꾸는 개별 측정 교정식과 대응 정량 유량/전력: not found. 상용 재배포 및 변경된 음원 공유에 주의.

A12: Mariusz Buciakowski (2026-09-30), Experimental Dataset for Dynamic Identification of Heat Recovery Systems in Air Compressors, Mendeley Data v2. 세 실험 설비의 압축기 정격은 30/75/110 kW. 저장소 메타데이터가 CC BY-NC 4.0 및 변수 단위와 Python 처리 README를 제시한다. https://data.mendeley.com/datasets/j8z7hp3kr2/2 ; https://doi.org/10.17632/j8z7hp3kr2.2 . 페이지 열기 오류로 실제 파일과 채널은 미확인이다. 열회수 모델 후속 후보일 뿐 현재 C101 압축공기 전달 SEC의 직접 검증 자산으로 채택하지 않는다.

A14: Benedetti, M., Bertini, I., Bonfà, F., Ferrari, S., Introna, V., Santino, D., 등 (2017), Energy Procedia 105, 3112–3117, DOI https://doi.org/10.1016/j.egypro.2017.03.653 ; Benedetti, Bonfà, Bertini, Introna, Ubertini (2018), Applied Energy, 436–448, DOI https://doi.org/10.1016/j.apenergy.2017.07.100 ; Salvatori, Benedetti, Bonfà, Introna, Ubertini (2018), Applied Energy 217, 266–280, DOI https://doi.org/10.1016/j.apenergy.2018.02.139 . 이탈리아의 에너지 감사 자료를 기반으로 실제 운전 조건에 맞춘 벤치마킹을 구축하려는 연구들이다. 기관의 설명은 명목 데이터와 실측의 구분 및 수집 한계를 강조한다. 원 설문 및 공장별 원시 파일과 배포 허가 not found. https://iris.enea.it/handle/20.500.12079/4454 ; https://art.torvergata.it/handle/2108/194609 . 따라서 통계적 비교를 위한 자료 품질 원칙으로 참고하지만 공개 raw instance로 등록하지 않는다.

대회/경진대회: 직접적인 압축공기 전달량–전력 SEC 물리모델의 공개 competition(공통 입력 이력·정답 kWh/유량·고정 metric·제출 리더보드·재현 라이선스 모두 갖춤)은 not found. MetroPT는 공개 이상 탐지 및 예지보전 benchmark로 소개되지만 C101 전력 SEC 대회가 아니다. https://archive.ics.uci.edu/dataset/791/metropt%2B3%2B ; https://doi.org/10.1038/s41597-022-01877-3 . 자료를 수집했다는 이유만으로 다른 목적의 분류 정확도를 전력 모델 검증 점수로 가져오지 않는다.

## 6. (e) held-out 시험 계약 — 실제 입력, 관측량, 오차 단위와 사전 합격선

### 6.1 시험 H1: 새 공개 압력 선언점의 보간 검사

A01의 G 55 100·150 psig만 보정에 쓰고 125 psig 시트를 평가에 쓰는 정적 surrogate 시험을 구성한다. 125 psig를 외삽하지 않는다. 이 시험은 제품군 내 선언점 재현이지 동일 일련번호의 물리적 압력 보정 정확도 평가가 아니다. 원문 수치를 이미 열람했으므로 진정한 blind 실행이 아니라 공개 계산 예이다.

| 입력/예측 | 사전 계약 예시 |
|---|---|
| 입력 이력 | 30초 틱 120개, 총 1시간; 전부하 유지, 125 psig, 동일 표시 ACFM 기준; 측정된 수요량은 입력하지 않음 |
| 학습점 | 100 및 150 psig의 Q_L,P_L,P_U |
| 출력 | Q_L(acfm), P_L(kW), P_U(kW), 1시간 E(kWh), V(m³(inlet)), SEC(kWh/m³(inlet)) |
| 제외 | 125 psig의 Q_L,P_L,P_U는 계수 학습 금지 |
| 비교 | 125 psig 시트에 기재된 선언값 |
| 합격 계약 | 모델 사용 목적에 따라 미열람 시험 전 결정; 예로 Q 5%, P_L 5%, P_U 10%, SEC 6% 상대 절대오차. 이 숫자는 프로젝트의 예시이며 ISO의 합격 규격이라는 뜻이 아님 |

출처: A01 세 시트(§4.1의 3개 완전한 URL) 및 https://www.cagi.org/performance-verification/ . 계산 규칙은 연구자의 선택이다.

중간 압력 선형 보간: $\hat Q=357.9$ acfm, $\hat P_L=65.55$ kW, $\hat P_U=12.9$ kW. 원문 125 psig의 Q=353.9 acfm, P_L=65.0 kW, P_U=12.9 kW. 오차는 +4.0 acfm(+1.13%), +0.55 kW(+0.85%), 0 kW. 전부하 1시간이면 E 예측 65.55 kWh, 선언치 65.0 kWh. SEC는 같은 원래 체적 기준으로 약 0.1078 대 0.1081 kWh/m³. 이 결과는 정적 선언값에 대해서만 예시 tolerance 안에 있는 것으로 계산된다. 시험값을 이미 본 상태이고 실제 장비 변동 및 측정 불확실성을 반영하지 못했으므로 E4 pass로 기록하지 않는다.

### 6.2 시험 H2: VSD 부분부하 맵의 실제 값 보류

A03 GA22VSDS의 34.3, 55.5, 119.7, 142.3, 176.4 acfm만 학습하여 98.4 acfm 점을 보류한다. 이 경우 예측 전력 $\hat P=9.7+(19.7-9.7)(98.4-55.5)/(119.7-55.5)\approx16.382$ kW, 선언치 16.4 kW, 오차 -0.018 kW(약 -0.11%). 양의 유량 범위의 단일 보간점이다. 입력: 102 psig, 30초 틱 20개, 각 틱 98.4 acfm. 예측 10분 에너지 약 2.730 kWh, 선언값 기반 2.733 kWh. 다른 부하 지점 및 다른 제품을 통째로 보류하는 별도 시험이 필요하다. 출처: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsds/GA22VSDs%20150%20-%20102psi%20Air%20Cooled.pdf .

실제 시험 전에 tolerance를 정한다. 예시로 MAE ≤ 0.5 kW, 에너지 상대 오차 ≤ 5%를 둘 수 있으나 사용 목적과 계측 불확실성을 고려하여 결정할 값이지 이 보간 결과에 맞춰 사후 확정하는 값이 아니다. 현재는 공개 표의 계산 예이므로 E2 수준이다.

### 6.3 시험 H3: 실측 계측 자료 기반 압력·모드 재생

A05/A06 MetroPT 계열 중 라이선스와 입력 열 정의를 확인한 버전을 하나만 선정한다. 예시로 A06의 2022-04-28 이후 5월 자료를 학습 후보로, 2022-06-01~03의 연속 구간을 정상 평가 후보로, 2022-06-04 10:19:24.300~14:22:39.188을 누설 스트레스 평가 후보로 고정한다. 실제 파일에 해당 구간이 존재하는지 및 정상 분류는 다운로드 후 확인하고, 평가 결과를 보기 전에 최종 범위와 제외 이유를 잠근다. 날짜 출처 및 고장 구간: https://zenodo.org/records/7766691 .

| 항목 | 계약 |
|---|---|
| 입력 이력(조건부 상태시험) | 관측 p(t), 초기 모드, 독립적으로 확인한 압력밴드/시간 정책; p(t)는 입력이므로 압력 예측 정확도를 주장하지 않음 |
| 예측 관측량 | load/offload/off 모드, 천이 시점(초), 각 상태 체류시간(초), 전류 class(별도 관측 모델) |
| 참조 | DV_electric, COMP 및 모터 전류 조합, 압력 신호와 모순 시 ambiguous 처리 |
| 결합 저장시험 조건 | V_s,T_s, 독립 공급·수요/누설·퍼지 입력 이력 및 초기 p_s가 있어야 함 |
| 출력(결합일 때만) | 저장압 bar, 최소압 bar, 미충족 시간 s, 공급유량 m³/h 및 적산량 m³ |
| 금지 | A05 공급 유량을 공정 수요라 간주, 모터 전류를 전력 kW로 변환하여 참값으로 쓰기, 전압/역률 임의 설정 |
| 사전 합격선 제안 | 계측/샘플링 해상도 확인 후 전환 지연 ≤ 2 sampling intervals, 상태 macro-F1 ≥ 0.90, 압력 RMSE ≤ 0.2 bar(결합 재생에서만, 목적이 허용할 때) |

위 합격 숫자는 사전 등록을 위한 가상의 프로젝트 예시다. 기존 MetroPT 논문은 C101 에너지 정확도의 이런 합격 기준을 지정하지 않는다. 참조: https://doi.org/10.1038/s41597-022-01877-3 ; https://zenodo.org/records/7766691 .

상태 라벨 자체가 압력 신호로 추정되어 모드와 독립이 아닐 수 있으므로 조건부 제어 로직 시험과 완전 물리 예측을 구별한다. 독립 수요 이력, 저장조 체적, 압축기 실제 전력, PVT 조건과 충분한 계측 불확실성을 모두 확보한 결합 시험 실행 결과: not found.

### 6.4 시험 H4: 실측 공정 포트 수요와 고장 조건

A09는 원 저자와 같은 1~5일 보정, 6~7일 보류를 사용할 수 있는 후보이다. Q(t)[standard L/min], P(t)[bar] 2초 이력과 캠페인별 초기 시간만 이용하고 상태/누설 계수를 평가창에서 고치지 않는다. 단, 단순히 관측 Q(t)를 수요 입력으로 공급 시뮬레이터에 주는 경우 수요 모델을 검증한 것이 아니며 압력 예측에 관측 압력을 입력하면 압력 검증이 아니다. 논문에서 정량 SEC가 없으므로 에너지 시험으로 판정하지 않는다. https://doi.org/10.3390/machines14091063 .

수요 모델을 직접 검증하려면 입력은 해당 창의 공정 레시피/PLC 상태, 압력·서비스 조건, 독립적으로 식별한 step별 유량과 누설 계수다. 출력은 2초 q[L/min], 창별 전달량[m³], 저부하 유량 기준 차이[L/min], 압력 응답[bar] 중 모형에서 예측한 값이다. PLC 이력이 공개되지 않았으므로 완전한 process-demand 모형 시험은 not found. 공개 Q/P 이력을 내려받을 수 있을 경우에는 입력 수요 리플레이와 저부하 통계 재현을 먼저 실시한다.

사전 허용한계 예: 공정별 48 h 전달체적의 오차 10%, 포트 유량 MAE의 절대 한계는 해당 유량계 및 공정이 구별해야 할 수요 크기에 따라 별도 합의. ±60 L/min FS 한계를 그대로 random standard deviation으로 두지 않는다. 데이터 레코드 접근·라이선스 확인, raw code 실행 및 held-out 예측 결과: not found. 출처: https://doi.org/10.3390/machines14091063 ; https://doi.org/10.5281/zenodo.22255804 ; https://doi.org/10.5281/zenodo.22256029 .

### 6.5 최종 H5: 공장 전체 SEC의 진정한 held-out 검증

이 시험은 C101이 궁극적으로 필요한 수준이다. 위 어느 자료도 단독으로 충족한다고 확인하지 못했다. 실제 공장 측정 필요.

- 학습: 공급기별 여러 부하·토출 압력의 독립 성능 계측, 별도 건조기 kW, 누설/퍼지 계측, storage V/P/T, 제어 정책과 모드 타이머를 식별한다.
- 평가 입력: 새로운 연속 운전일의 공정별 q_request 또는 독립 측정 수요, 환경 흡입 p/T/RH, 제어 설정, 초기 저장질량과 모드. 평가 kW/헤더압/공급 전달량은 별도 평가자가 보관한다. 조건부 모델일 경우 관측 q/pressure를 어디에 주었는지 기록한다.
- 평가 출력: 압축기별 및 시설 평균 P[kW], E[kWh], q[m³(ref)/s], V[m³(ref)], SEC[kWh/m³(ref)], 최소 서비스압[bar], 미충족량[m³(ref)] 및 지속시간[s].
- 저유량·최소 속도·수요 펄스·장비 조합 변경·누설/퍼지 등 다수 상태의 조건을 포함한다. 종료 저장량 차이는 별도 표시하고 같은 상태의 비교가 아니면 정상화 해석을 제한한다.

시험 계획의 근거: https://www.iso.org/standard/46580.html?browse=tc ; https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; https://doi.org/10.3390/machines14091063 . 공개 완전 평가 케이스 및 실제 H5 결과: not found.

오차·불확실성 식(일반 정의 및 이 보고서의 판정 제안):

$$
MAE_y=\frac{\sum_i\Delta t_i|\hat y_i-y_i|}{\sum_i\Delta t_i},\quad
RMSE_y=\sqrt{\frac{\sum_i\Delta t_i(\hat y_i-y_i)^2}{\sum_i\Delta t_i}},
$$

$$
RE_E=100\frac{\hat E-E}{E},\quad
RE_{SEC}=100\frac{\widehat{SEC}-SEC}{SEC}.
$$

MAE/RMSE는 y와 같은 단위, Δt_i[s]는 시간 가중치, RE는 %, E와 SEC의 분모는 각각 양수인 창에 한정한다. 기기별 실전력 및 유량의 상대 표준불확실성으로부터, 상관을 고려한 비에너지의 일차 근사:

$$
\left(\frac{u(SEC)}{SEC}\right)^2 =
\left(\frac{u(E)}{E}\right)^2+
\left(\frac{u(V)}{V}\right)^2-
2\frac{\operatorname{cov}(E,V)}{EV}.
$$

u는 표준불확실성, E[kWh], V[m³], cov(E,V)[kWh·m³]. 비율형 metric의 불확실성은 교정, 설치, 기준상태, 시간 정렬, 표본 추출과 독립성의 조건에 의존한다. 근거: JCGM 100:2008 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; 실제 계측 불확실성 논의 https://doi.org/10.3390/machines14091063 .

응용 요구로부터 사전에 T_app을 정한다. 예를 들어 실제 비교 정책의 작은 에너지 차이가 중요하면 10% SEC 오차는 너무 클 수 있다. 비교 차이의 확장불확실성 U_diff가 있을 때 보수적 규칙 $|e|+U_{diff}\le T_{app}$이면 pass, $|e|-U_{diff}>T_{app}$이면 fail, 나머지는 inconclusive. 이 계약은 프로젝트 제안이지 표준 자체가 정한 유일한 판정이 아니다. 파일 hash·입력 기간·계수·관측량·허용오차를 미리 고정하고, 평가 시 재학습을 금지한다. 현재 공장의 실제 허용오차: not found.

## 7. 재현 패키지 구조와 데이터의 승격 규칙

이번 조사에서 권고하는 라이브러리 등록은 raw 파일을 무조건 복제하는 방식이 아니라 출처와 권리를 함께 보관하는 방식이다(프로젝트 제안).

| 레코드 | 핵심 필드 |
|---|---|
| EvidenceAsset | assetId, DOI/URL, title, authors, year, venue, version/ref, exact table/figure/file, downloadTime, license, redistributionAllowed, byteSize, hash, accessStatus |
| MeasurementChannel | channelId, location, unit, actual/reference state, sensorModel, range, full-scale/reading accuracy, calibration, time convention, deltaT, boundary |
| MapPoint | model id, pressure variant, cooling, p_discharge, suctionState, Q, P, mode, reported tolerance, evidence type, source locator |
| ValidationCase | input asset/hash, held-out time/point ids, independent coefficient source, target channel, initial state, allowed envelope, error metric, acceptance threshold, uncertainty rule, evaluator |
| Result | observed/predicted, errors, exclusions, conservation residual, version, pass/fail/inconclusive, evidence grade |

수집 후의 검사 순서를 제안한다: 라이선스/버전 → 원시 자료 hash → 열과 단위 정의 확인 → timestamp 차이 및 중복 → 압력 게이지/절대 변환 → 원래 유량 기준상태 → 기기와 계측 경계 매핑 → 결측 처리 → 물리 보존 검사 → train/holdout 분할 → 고정된 평가. 시간 재표본은 평균값만 보존하는 것이 아니라 적산량과 에너지의 합이 보존되도록 한다. 압력과 모드에는 최소·최대 및 체류시간도 저장한다. 이를 보증할 근거가 되는 문제는 MetroPT-3의 시간 정의 충돌, Atlas 시트 링크/시험 압력 차이, LEADI 계측 공차와 통계 CI의 차이다. https://archive.ics.uci.edu/dataset/791/metropt%2B3%2B ; https://www.atlascopco.com/en-us/compressors/cagi-data-sheets ; https://doi.org/10.3390/machines14091063 .

실무 도입 순서:
1. A01~A03으로 원단위 성능맵과 E/V 장부의 정적 계산 테스트를 만든다. 제조사 원자료의 배포 허락이 불명확하면 URL·최소 수치 시험 벡터·출처만 보존하고 원 PDF를 제품에 넣지 않는다.
2. MEASUR의 해당 버전·라이선스를 고정하여 주기 평균/단위 교차검증을 수행한다. 자체 상태기계와 과도구간은 별도 상태/시간 계약을 둔다. #401 영향 여부 및 100 cfm 차원검사를 포함한다.
3. A07처럼 권리가 확인된 시계열로 상태 전환과 시간 리샘플링을 검증한다. A05/A06 유량이 확보되면 압력·공급량 결합 일부를 추가한다.
4. A08은 공정 step adapter, A09는 실제 말단 유량 이력의 부분 검증에 이용한다. 동일 기계 자료가 아니므로 단순 합성 조인을 물리 실측이라고 부르지 않는다.
5. 시설 공급 및 공정 전달의 동기 Q/P/kW를 확보하고 H5를 수행할 때에만 실제 에너지 단위당 전달량의 물리 검증을 승격한다.

이 순서의 자료 근거는 §1 자산 지도와 §6 검증 계약이다.

## 8. 확립·통상 실무·미확정 및 조사 한계

| 판정 | 주장 및 적용 범위 | 근거 |
|---|---|---|
| 확립(정의) | SEC는 동일 경계·동일 시간창에서 에너지 적분을 전달 기준체적 적분으로 나눈 값; 0 유량의 에너지도 분자에 남는다 | https://www.iso.org/standard/66998.html ; https://www.iso.org/standard/46580.html?browse=tc |
| 확립(자료의 존재) | 정속과 VSD 공개 선언점에서 유량별 비에너지는 동일하지 않으며 zero-flow 표기 해석도 장비별이다 | https://www.atlascopco.com/en-us/compressors/cagi-data-sheets |
| 확립(관측 정의) | MetroPT는 압력/전류/모드, 일부 버전은 연속 유량을 관찰한다. 직접 실전력과 동일하지 않다 | https://doi.org/10.1038/s41597-022-01877-3 ; https://archive.ics.uci.edu/dataset/791/metropt%2B3%2B |
| 통상 실무 | 제어별 성능곡선과 평균 사이클을 적용하고 저장/압력밴드를 고려한다 | https://industrialresources.ornl.gov/measur/suite/docs/group__load__unload__compressor__assessment |
| 통상 실무 | 공개 계산 코드 비교 및 별도 실측 보류 시험의 분리 | https://github.com/ORNL-AMO/MEASUR-Tools-Suite ; https://doi.org/10.3390/machines14091063 |
| 미확정 | 같은 모델명의 압력 등급별 선언점이 한 기기의 압력 변화 응답을 완전히 대표한다 | A01 §4.1 세 PDF; 동일 일련번호 시험 not found |
| 미확정 | 실제 공정 압력 시그니처로 유량·에너지까지 정확히 복원 가능 | https://doi.org/10.1016/j.dib.2024.110619 ; 직접 유량 및 전력 not found |
| 미확정 | 누설 감소량이 시설 전력 절감량에 비례하며 측정으로 확인되었다 | https://doi.org/10.3390/machines14091063 ; 실제 공급 SEC 미측정 |
| not found | 전체 H5를 만족하는 공개 독립 raw dataset 및 SEC 전용 공개 대회 | 본 조사 범위에서 미발견; 부품별 자산은 §1 |
| not found | 모든 제품의 흡입 T/RH·압력·제어별 독립 계수 범위와 원시 과도전력/기동에너지 | A01~A03 표는 고정 조건 선언치; https://www.atlascopco.com/en-us/compressors/cagi-data-sheets |

공개 원문 접근 한계: CAGI PDF 5종의 페이지 스크린샷은 도구 오류로 실패하여 원문 텍스트·항목 및 수치 재계산에 의존했다. 175 psi 및 일부 VSD PDF 접근이 실패했다. LEADI 본문 검색에서 데이터/코드 DOI 및 실험 상세가 확인되었으나 DOI 레코드를 열지 못했다. MetroPT A05 및 Fraunhofer Zenodo 일부는 429, DOE CCMS 제품 목록은 403, 일부 출판사 본문은 403 또는 captcha였다. 실제 데이터 파일 내용/해시/라이선스 값, MEASUR의 설치·코드 실행, 독립 블라인드 검증을 완료했다고 주장하지 않는다. 직접 보류 예 H1/H2는 공개 선언점의 수치 재계산이다. 라이선스가 명시되지 않은 자료는 not found로 남겼고 논문 CC BY를 데이터 및 코드에 자동 확대하지 않았다.

연구자가 별도로 결정한 항목: 기존 C101 내부 기준체적 유지, 등온 저장 모델, 선형 보간, 검증 등급, 예시 tolerance와 평가 기간. 실제 공장의 수요/계측 및 합격 기준이 주어지면 바꿔야 할 선택이다. 수치 출처와 원자료 확보 상태를 분리하는 것이 이 관점의 핵심이다.

## 9. 우리 사례에서 바뀌는 사항 → 근거 URL (최종표)

| ID | 우리 사례에 대한 변경 권고 | 근거 URL |
|---|---|---|
| C101-D01 | G 55 세 압력 시트로 Q_L/P_L/P_U가 서로 별개인 압력별 선언점 시험 추가; 제품 변형을 한 기기의 실측으로 간주 금지 | https://www.atlascopco.com/en-us/compressors/cagi-data-sheets ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/ct-usa-documents/cagi-sheets-g37-through-g75/G%2055%20-%20125psi%20-%20Air%20Cooled.pdf |
| C101-D02 | GA55VSD+ 및 GA22VSDS에서 실제 최소 유량 범위와 zero-flow 표기의 조건을 테스트; 범위 밖 별도 상태 | https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga37lvsd-75vsdplus/GA55VSD%2B-%20102psi%20Air%20Cooled.pdf ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsds/GA22VSDs%20150%20-%20102psi%20Air%20Cooled.pdf |
| C101-D03 | ORNL MEASUR C++/WASM을 평균 부하 사이클의 코드 비교 기준으로 도입하고 버전·라이선스 고정 | https://github.com/ORNL-AMO/MEASUR-Tools-Suite ; https://industrialresources.ornl.gov/measur/suite/docs/group__load__unload__compressor__assessment |
| C101-D04 | MEASUR bag-method의 단위 이슈 및 kW/100 cfm 차원 시험을 회귀 세트에 포함; 수정 상태 확인 전 자동 신뢰 금지 | https://github.com/ORNL-AMO/MEASUR-Tools-Suite/issues/401 ; https://industrialresources.ornl.gov/measur/suite/docs/group__compressed__air__reduction__electricity__formula |
| C101-D05 | MetroPT에서 저장압/밸브/전류 모드 재생, timestamp 실간격 점검; 전류를 kW로 사용 금지 | https://doi.org/10.1038/s41597-022-01877-3 ; https://archive.ics.uci.edu/dataset/791/metropt%2B3%2B ; https://zenodo.org/records/7766691 |
| C101-D06 | 제조 EOL 자료를 공정 상태/압력 adapter 검증에 연결하고 제품 단위 보류 분할; 유량 추정은 별도 측정 | https://data.mendeley.com/datasets/ypzswhhzh9/2 ; https://doi.org/10.1016/j.dib.2024.110619 |
| C101-D07 | LEADI를 포트 유량 수요 및 불확실성 검토 후보로 추가; 공개 패키지 실제 취득과 권리 확인 전 미확보 표시 | https://doi.org/10.3390/machines14091063 ; https://doi.org/10.5281/zenodo.22255804 ; https://doi.org/10.5281/zenodo.22256029 |
| C101-D08 | IES는 원 시트 단위/시간/계량기 귀속 확인 뒤 시설 수요 replay 후보로 승격 | https://zenodo.org/records/13927178 |
| C101-D09 | 누설 음원 및 열회수 데이터는 별도 과제 후보; C101 직접 전력 SEC 검증 점수에서 제외 | https://www.idmt.fraunhofer.de/en/publications/datasets/isa-compressed-air.html ; https://data.mendeley.com/datasets/j8z7hp3kr2/2 |
| C101-D10 | 제조사 허용공차·계기 FS/reading accuracy·통계 CI를 다른 필드로 저장하고 실제 독립 H5 합격선을 평가 전 확정 | https://www.cagi.org/performance-verification/ ; https://doi.org/10.3390/machines14091063 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
| C101-D11 | 실제 시설 경계의 동기 공급·전달량/압력/실전력 자료를 추가 계측하기 전 전체 C101 독립 정확도 검증 완료로 판정하지 않음 | https://www.iso.org/standard/46580.html?browse=tc ; https://www.nrel.gov/docs/fy21osti/77820.pdf ; https://doi.org/10.3390/machines14091063 |
