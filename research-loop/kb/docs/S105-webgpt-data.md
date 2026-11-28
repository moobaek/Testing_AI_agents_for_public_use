---
id: S105-webgpt-data
question_id: S105
domain: semiconductor-processes
source: webgpt-data
title: 식각 깊이와 패턴 밀도에 따른 속도 변화
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PLASMA_ETCH 행의 공정 모델·실측 연결 한계
---
# S105 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S105 연구 보고서 — 개구 면적률별 식각 깊이 모델의 재사용 가능한 검증 근거

조사일: 2026-11-29. 관점: 공개 데이터, 벤치마크, 오픈소스, 재현 패키지 및 경진대회. Deep Research 미사용.

## 0. 결론 및 기존 조사와의 차이

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S105/webgpt.md (master, blob SHA 7a7f713a9891930f3e75538c02cd4cd96a6f7dac)를 GitHub 플러그인으로 읽었다. 그 보고서는 Mogab형 고갈 수지, 공간 microloading, Coburn–Winters형 ARDE, Sun/Hill/Yeom/Abrokwah 등의 그림을 상세 검토했다. 이번에는 이론 재서술보다 실제 다운로드 단위, 데이터의 계보, 검증 가능한 관측량, 사용 허가, 독립 검증의 조건을 우선한다.

**새로 발견한 핵심 자원은 2025년 Chemnitz/Fraunhofer Bosch 식각 데이터(7.9 GB), 2022년 Goodwin의 나노포어 원자료 패키지(51.0 MB), 2026년 He 등의 밀도 교차 실험, ViennaPS 및 TU Wien의 재현 패키지이다.** 이들은 서로 대체할 수 없다.

- 실제 장비 입력 이력 → 최종 실측 깊이: Sayyed 데이터. 다만 독립 개구율 실험임은 확인되지 않았다.
- 고정 직경에서 피치를 달리할 수 있는 실제 마스크와 SEM: Goodwin. 모든 피치의 깊이가 개별 수치·레시피·좌표에 연결된 테이블인지는 확인하지 못했다.
- 같은 CD에서 밀도를 독립 변경한 최신 연구: He 등. 공개 그림은 있으나 원자료는 저자 요청 방식이다.
- 주어진 입구 플럭스에서 형상 수송·표면반응을 계산하는 수치 참조: ViennaPS. 실측의 대체물이 아니다.
- 독립적인 기체 전자 충돌 단면적: LXCat/NIST. 웨이퍼 바닥 반응 확률과는 다른 계층이다.

출처: https://doi.org/10.5281/zenodo.17122442 ; https://doi.org/10.5281/zenodo.7293051 ; https://doi.org/10.1088/1361-6528/acc034 ; https://doi.org/10.1002/advs.76723 ; https://doi.org/10.1016/j.softx.2025.102453 ; https://doi.org/10.48436/azegw-xq879 ; https://www.nist.gov/publications/electron-interactions-sf6

**판정:** 축약 모델 구현 및 데이터 수집은 채택 권고. 밀도·폭·실측 유량/RF 이력·독립 물성·깊이·계측 불확도가 같은 레코드에서 모두 충족되는 공개 데이터셋은 **not found**. 실제 다운로드·수치 재실행·새로운 wafer holdout 시험은 본 조사에서 수행하지 않았다. 논문 및 저장소 공개 메타데이터로 확인한 범위와 제3자 코드의 보고값을 구별한다.

가정: TAKT의 DUV 후 식각과 공통 물리 엔진에 적용할 첫 실험계는 Si 건식 SF6 계열 및 Bosch DRIE로 한정한다. 산화막/금속/게이트 등의 나노 공정에 이 레시피를 이식하지 않는다. 공정의 재료 변화, 실제 물리 시간, 상태 저장·복원은 프로젝트 설명에 따른 요구 사항이다. 제품 허용차는 제시되지 않았으므로 승인 수치는 제안으로만 남긴다.

증거 분류(본 보고서의 등록 규칙): E1 = 공개 물리 실측 원자료, E2 = 출판 그림/표의 실측, E3 = 계산 코드/합성·참조해, E4 = 외부 공개 코드의 자체 성능 보고, E5 = 교정/재료 자료. 공개 열람과 공개 라이선스는 별개다. 독립 식별값과 적합값을 별도 필드로 보존한다. not found는 검색 범위에서 미확인이지 존재하지 않음을 증명하지 않는다.

## 1. 자원 카탈로그: 무엇을 받을 수 있는가

| ID | 자원, 저자/연도/발표처 | 취득 방법 및 규모 | 권리 | 실제로 검증 가능한 것 / 불가 사항 |
|---|---|---|---|---|
| D01 | Sayyed, Seifert, Zieger, Schwarzenberg, Deshmukh, Haase, Langer (2025), Zenodo v1, Chemnitz ZFM/Fraunhofer ENAS | https://zenodo.org/records/17122442 에서 파일별 다운로드, 7.9 GB | CC BY 4.0, 대학 서지 확인 https://www.archiv.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=42040 | E1. 가스/공정 시계열과 wafer 깊이 지도, 장비 상태 변동. 독립 밀도 sweep 및 기기 불확도 not found |
| D02 | Goodwin (2022), Zenodo v1; Goodwin, Harteveld, de Boer, Vos (2023), Nanotechnology 34, 225301 | https://zenodo.org/records/7293051 , 51.0 MB; TIFF 및 Origin 프로젝트 | 논문 CC BY, 데이터 레코드의 구체적인 라이선스 문자열은 not found(접근 제한). 원본 재배포 보류 | E1/E2. SEM 기반 형상과 레시피 연결 후보, 고정 CD·다른 피치의 마스크. 모든 피치별 depth table not found. https://doi.org/10.1088/1361-6528/acc034 |
| D03 | He, Chen, Wen, Jin, Wang (2026), Advanced Science 13(57), e76723 | https://doi.org/10.1002/advs.76723 , Fig.3, Table S1; 원 데이터 저자 요청, 공개 파일 크기 not found | 논문 OA; 원자료 라이선스 not found | E2. 밀도/CD 분리, 깊이 편차의 조건별 범위 및 모델 적용 한계; 절대 깊이 배열과 독립 계측 불확도 not found |
| D04 | Baklykov, Andronic, Sorokina, Avdeev, Buzaverov, Ryzhikov (2021), Micromachines 12, 534 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8151951/ Table 1–4, 단면 그림; 원 파일 규모 not found | 공개 논문; 별도 데이터 패키지 라이선스 not found | E2. 폭, 선 간격 및 절단용 추가 개구가 depth/cycle에 미치는 영향, 측정 개입의 부작용 |
| D05 | Kim & Lee (2022), Micro and Nano Systems Letters 10, 12 | https://link.springer.com/article/10.1186/s40486-022-00155-6 Fig.2–5 및 Table 1–3, 원자료는 요청 | 공개 논문; 원자료 크기·라이선스 not found | E2. 홀/트렌치와 공정 단계 변화에 따른 프로파일. 폭과 수밀도가 동시에 바뀌므로 독립 밀도 계수에는 부적합 |
| C01 | Reiter & Filipovic (2025), SoftwareX 32, 102453, ViennaPS | https://github.com/ViennaTools/ViennaPS , https://pypi.org/project/ViennaPS/ ; 소스 또는 wheel, 고정 버전 전체 설치 크기 not found | 4.3.0부터 GPL-3.0, 이전 MIT, 의존성 별도 | E3. ray tracing 수송, 식각 형상, 표면 피복. 실제 장비 Q/P→flux 매핑과 wafer 고갈의 실측 검증은 별도 |
| C02 | Filipovic, Reiter, Haslhofer (2026), TU Wien 데이터 저장소, Surface chemistry as data for level-set simulation of etching and deposition | https://researchdata.tuwien.ac.at/records/azegw-xq879 ; 11.6 MiB, 소스·출력·그림 재현 스크립트 | 코드 GPL-3.0 또는 GPL-3.0-or-later, 지정 결과/데이터 CC BY 4.0 | E3. 8개 화학 모델, 동일 입력에 대한 수치 참조. 논문은 레코드 설명상 투고 상태; 실측 데이터셋이 아님 |
| C03 | cpngfan-ui, Bosch Etch Virtual Metrology, GitHub (2026년 8월 자료 확인 기록) | https://github.com/cpngfan-ui/bosch-etch-virtual-metrology ; 데이터는 D01 별도, 88 wafer, 10 lot, 81-feature 스키마; 코드 압축 크기 not found | MIT 코드, 원 데이터 CC BY 4.0 | E4. lot holdout, 전처리 누수 점검, 평균 깊이 baseline; 밀도 인과효과는 불가 |
| C04 | ryanlai666, Plasma_Etch_VM, GitHub | https://github.com/ryanlai666/Plasma_Etch_VM ; D01 별도, 88 label, 10 lot; 코드 규모 not found | 데이터 CC BY 4.0, 코드 자체 라이선스 not found | E4. sensor/OES 비교, 불확도·lot grouped CV; 독립 외부 test 없음. 라이선스 확인 전 코드 재사용 금지 |
| C05 | KLayout, 공개 레이아웃 도구 | https://github.com/KLayout/klayout , https://www.klayout.org/downloads/master/doc-qt5/code/class_Region.html ; 배포 크기 not found | GPL-3.0 | E3. GDS 개구율 계산의 독립 기하 참조. 식각률 검증 불가 |
| C06 | Lucas H. Gabrielli, gdstk 1.0.2 (2026), PyPI | https://pypi.org/project/gdstk/ ; 소스 tar.gz 326.1 kB, wheel 플랫폼별 상이 | Boost Software License 1.0 | E3. GDS/OASIS 및 Boolean polygon 계산. mask/식각 물리 검증 불가 |
| P01 | LXCat Plasma Data Exchange Project; Biagi/Magboltz 및 기여자 데이터 | https://master.lxcat.net/home/index.php ; https://us.lxcat.net/contributors/ ; Biagi 목록 SF6 50개 항목, 파일 바이트 수 not found | 공개 조회/다운로드; 데이터별 약관 확인, 일괄 재배포 라이선스 not found | E5. 전자 충돌 단면적·수송, 기체 반응률 계산 입력. 고체 표면 수율은 검증 불가 |
| P02 | Christophorou & Olthoff (2000), Journal of Physical and Chemical Reference Data 29(3), Electron Interactions With SF6 | https://www.nist.gov/publications/electron-interactions-sf6 ; 논문 PDF 제공, 다운로드 규모 not found | 별도 수치 파일 라이선스 not found | E5. SF6 전자 충돌·swarm 자료의 평가. RF 장비 해리율 및 표면 반응률 직접 검증 불가 |

표의 정확한 코드/데이터 분류는 본 연구의 판정이다. 각 자원의 크기는 원 저장소가 표시한 값 또는 저자가 공개한 표본 수이며 다운로드 후 산출한 측정이 아니다. 아래에서 한계와 구체적인 파일 위치를 설명한다.

## 2. (a) 최우선 실측 데이터: D01 Bosch 멀티모달 자료

### 2.1 공개 파일과 취득 순서

Sayyed et al.(2025), A Multi-Model Dataset for BOSCH Plasma-Etching: Optical Emission Spectra, Process Parameters, and Wafer Measurements for Data-Driven Plasma Modeling, Zenodo v1 (2025-09-15). DOI https://doi.org/10.5281/zenodo.17122442 ; 파일 목록 https://zenodo.org/records/17122442 ; 기관 확인 https://www.archiv.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=42040 .

원 저장소가 제공하는 파일:

| 파일 | 크기 | 우선 용도 |
|---|---:|---|
| Readme.pdf | 359.7 kB | 원 데이터 정의 및 단위 |
| Wafer_layout.pdf | 25.4 kB | 측정 위치와 마스크 형상 해석 |
| Lot_status.xlsx | 12.0 kB | lot 및 conditioning 계보 |
| Dictionary_process.nc | 88.1 kB | 공정 채널 decoding |
| Process_data.nc | 8.8 MB | 공정 시간 이력, 첫 실험의 핵심 |
| Si_Oxide_etch_89_points.csv | 647.8 kB | Si 깊이, 산화막 두께, step height, 위치별 최종 관측 |
| Si_Oxide_etch_9_points.csv | 47.0 kB | 9점 계측 자료(별도 관측 설계, 89점과 무조건 합치지 않음) |
| Dictionary_OES.nc | 89.9 kB | OES 채널 decoding |
| Day_2024_07_02.nc 등 10개 일별 .nc | 각 476.3–833.6 MB | OES time×wavelength, 필요시 후순위로 다운로드 |

출처: https://zenodo.org/records/17122442 . 기록된 MD5의 예: Process_data.nc = 4567d24ec2125102a2e5129203ba31fa, 89점 CSV = 446e75b040eea37b634eeb8f763a62fc, Dictionary_process.nc = 0dde5a3a913eb1fa8512ef2f8748fb34. 파일 목록의 checksum과 수집 파일을 대조하고, 내부 manifest에는 SHA-256도 추가할 것을 권고한다.

직접 다운로드 URL 예: https://zenodo.org/records/17122442/files/Process_data.nc ; https://zenodo.org/records/17122442/files/Si_Oxide_etch_89_points.csv ; https://zenodo.org/records/17122442/files/Dictionary_process.nc ; https://zenodo.org/records/17122442/files/Lot_status.xlsx ; https://zenodo.org/records/17122442/files/Wafer_layout.pdf . 다운로드 링크의 구성은 레코드 및 파일명에 근거한 접근 경로이며 이번 세션에서 파일 바이트는 받아 검증하지 못했다. 레코드 검색 색인에서 목록은 확인했으나 직접 열람 시 429, Readme PDF 직접 접근 시 cache miss였다.

원 데이터 기술: OES 185–884 nm, 3648 파장 채널, 명목 25 Hz; 공정 장비 변수 31개, 5 Hz. 9점 및 89점 wafer 계측. 실험의 본래 목적은 챔버 conditioning 조건의 영향 조사였으며, 그 인과적 결론은 원 저자도 미확정이라고 밝혔다. https://zenodo.org/records/17122442

### 2.2 데이터 계보, 실제 표본 수와 결측

제3자 공개 코드 C03의 데이터 구조 문서가 원 데이터와 조인 결과를 구체적으로 점검했다(독립 재검산은 하지 않음): https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md .

| 측정 단위 | 규모 | 해석 |
|---|---:|---|
| wafer 공정 run | 96 | 10개 날짜/lot |
| 완전 89점 맵과 조인된 wafer | 88 | 지도 없는 8개 run은 별도 보존 |
| site row | 7,832 = 88×89 | wafer 88개 안의 공간 관측; 독립 wafer 7,832개가 아님 |
| 장비 샘플 | 약 3,200/wafer, 5 Hz | 시계열; 각각을 독립 최종 깊이 라벨로 처리하면 안 됨 |
| 공정 반복 | 명목 100 etch/passivation cycles/run | 시간 단계 및 실제 cycle 감지의 기준 |
| 원 데이터 post-oxide fit 결측 | 157 sites, 20 wafers | 보간이 최종 Si depth 라벨에도 전파됨 |

출처: https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md ; https://github.com/cpngfan-ui/bosch-etch-virtual-metrology . lot 7의 손상 wafer 4장은 usable process record가 없었다고 이 문서는 보고한다. 8개의 미조인 run은 2024-07-02_07, 2024-08-21_09, 2024-08-22_05–10이다. 이들의 무작위 결측 여부는 not found. 동일 날짜와 conditioning이 거의 결합되어 있으므로 상태 변화 효과를 causal coefficient로 해석하지 않는다.

원 89점 테이블의 계보(단위 μm):

$$h_{\rm Si}=z_{\rm step}-t_{\rm ox,post},\quad
\Delta t_{\rm ox}=t_{\rm ox,pre}-t_{\rm ox,post}.$$

z_step은 남은 마스크 상부에서 식각 Si 표면까지의 step height, t_ox는 산화막 두께다. 필드명은 각각 stepheight, postox_thickness, preox_thickness, si_etch, oxide_etch. 예측 대상은 Si 제거 깊이지 남은 wafer 두께가 아니다. postox_thickness_nan에는 실패한 원 fit이 결측으로 남고, postox_thickness는 보간 완료값이다. preox_thickness 역시 15개 직접 계측 위치에서 역거리 보간되었다고 제3자 문서가 명시하지만 행별 직접/보간 플래그는 없다. 원자료를 취득한 뒤 반드시 이를 재검증한다. 출처: https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md .

불확도 전파(본 보고서의 수식):

$$u_h^2=u_z^2+u_{t}^2-2{\rm Cov}(z_{\rm step},t_{\rm ox,post}).$$

각 표준불확도의 단위는 μm, 공분산은 μm²이다. 보간된 행은 별도의 보간 오차 및 공간 상관을 반영해야 한다. 실제 profiler 교정값, 광학막두께 fit uncertainty, 보간 error covariance는 **not found**. 157개 결측을 메운 값에 독립 실측 라벨과 같은 가중치를 자동 부여하지 말 것. 모든 행과 직접 post-oxide fit이 있는 행만 사용한 결과를 함께 기록할 것을 권고한다. 일반 불확도 근거: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E .

### 2.3 입력–출력 인터페이스: 무엇이 측정되고 무엇이 없는가

| 입력/출력 | 본 엔진의 필수 단위·정의 | 공개 자료 대응 / 미확인 |
|---|---|---|
| Q_s(t) | species별 표준 체적 유량 sccm, 실제 readback 및 setpoint 구분 | D01 process dictionary에서 확인할 대상. 제3자 README에는 두 가스 flow readback의 예가 있음. 정확한 원 채널명·MFC calibration 및 표준 상태는 이번 조사에서 not found |
| P_src(t), P_bias(t) | 각각 W, forward/reflected/absorbed 구분 | 장비 데이터 dictionary와 실제 장비 태그로 매핑. 모든 RF readback과 절대 보정 여부 not found |
| p(t), T(t) | Pa, K; 실제 챔버 압력·척 온도·시편 온도 구분 | 31개 채널의 원 명세를 직접 대조하기 전에는 존재 및 보정 여부를 확정하지 않음 |
| elapsed time | 초; 실제 timestamp, phase duration, transition, 전체 경과 및 활성 시간 구분 | 5 Hz 원 시계열; 명목 cycle과 실제 전환을 따로 저장 |
| f_i, F_W | 열린 투영 면적 / 해당 기준 면적 | Wafer_layout.pdf는 있으나 위치별 정확한 f_i와 독립 density sweep 확인 not found |
| h_i | μm; 식각 전 기준면에 대한 제거 깊이 | 89점 CSV의 si_etch 및 stepheight/oxide thickness 계보 |
| c_F(t) | m⁻³, 절대 F 밀도 | OES intensity가 직접 c_F는 아님. 절대 농도 보정 및 time-resolved F flux not found |

공개 근거: https://zenodo.org/records/17122442 ; https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md ; https://github.com/cpngfan-ui/bosch-etch-virtual-metrology ; 가스 유량 기준상태: https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards .

공정 경계는 현상 후 마스크 준비 완료 → gas/RF/pressure phase 실행 → 식각 종료 → 별도 후처리/계측으로 나눈다. D01의 output은 후단 계측이며 in-situ depth(t)가 아니다. 매 timestamp마다 동일한 최종 깊이를 관측한 것처럼 학습시키면 의사 반복이다. 처리 물질량은 고정 수직 단면인 경우에만 V_removed = Σ_i A_open,i (h_i−h_i,0) [m³]로 근사한다. taper·측벽 침식·mask loss의 변화가 있으면 프로파일 적분이 필요하다. 후자의 검증에 Goodwin과 ViennaPS 사용을 권고한다. 출처: https://doi.org/10.1088/1361-6528/acc034 ; https://doi.org/10.1016/j.softx.2025.102453 .

공급 몰유량은 이상기체 기준 상태에서 다음과 같이 환산한다.

$$\dot n_s=\frac{p_{\rm ref}}{R T_{\rm ref}} Q_s\,\frac{10^{-6}}{60}.$$

Q_s [cm³/min at reference state], p_ref [Pa], T_ref [K], R [J/mol/K], 결과 mol/s. 종별 기준상태는 장비 MFC에 맞춰야 한다. RF 순전력 후보는 동일 측정면의 P_fwd−P_refl [W], RF 에너지는 적분값 [J]이다. 실제 플라즈마 흡수전력으로 동일시하지 않는다. 장비 채널 단위의 원 데이터 확인이 전제다. 출처: https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://www.nist.gov/pml/sensor-science/fluid-metrology/research-updates-gas-flow-semiconductor-manufacturing ; https://doi.org/10.3390/coatings11091025 .

## 3. (d) 독립 밀도 실험에 가까운 새로운 데이터 및 그림

### 3.1 D02 Goodwin: 원본 SEM과 피치 설계

Goodwin, M. J.; Harteveld, C. A. M.; de Boer, M. J.; Vos, W. L. (2023), Deep reactive ion etching of cylindrical nanopores in silicon for photonic crystals, Nanotechnology 34, 225301. 논문 DOI https://doi.org/10.1088/1361-6528/acc034 ; 공개 저자기관 PDF https://ris.utwente.nl/ws/portalfiles/portal/309982451/Goodwin_2023_Nanotechnology_34_225301.pdf ; 공개 자료 https://doi.org/10.5281/zenodo.7293051 .

시편은 1×2 cm Si piece, 50 nm Cr mask, 11종 직경에 각 최대 7종 pitch를 둔 easycleave 구조이다. Fig.1에는 320 nm aperture, 600 nm/500 nm 두 피치와 84.5° 격자각이 명시된다. carrier wafer의 Si 식각을 억제하도록 resist를 입힌 실험계다. 측정은 JEOL JSM 7610F Plus FEG-SEM 단면과 ImageJ 분석을 사용했다(논문 §2.1–2.2). 이는 D01에서 확인되지 않은 고정 직경·독립 pitch 조건을 실물 패턴으로 제공한다.

equal pitch p인 마름모 격자 한 셀과 원형 구멍에서 기하적으로

$$f=\frac{\pi d^2}{4p^2\sin\alpha},\qquad AR=\frac{h}{d}.$$

d,p [동일 길이 단위], α는 두 축 사이 각도, f와 AR 무차원. Fig.1 명목 d=320 nm, α=84.5°를 쓰면 p=600 nm일 때 f≈0.224, p=500 nm일 때 f≈0.323이다(본 계산; 두 primitive vector 길이가 동일하다는 가정). 이는 마스크 예시의 기하 개구율이지 최종 측정 깊이가 아니다. Fig.2는 최대 깊이 x_max, 중간 지름 d_mid, 바닥 지름 d_bot, 마스크 지름 d_mask 정의를 제공한다. 저자의 AR 정의 x_max/d_mid를 엔진의 초기 mask AR h/d_mask와 섞지 않는다.

원자료 위치(레코드 공개 목록):

| 파일/그림 | 크기 또는 조건 | 검증 가능 |
|---|---|---|
| fig_1.tif | 1.7 MB | 마스크 aperture/pitch 기하 |
| d(x) by 2r.opju | 73.2 kB | Origin 프로젝트; 직경–깊이 관계 추출 후보, 내부 데이터 열은 직접 미열람 |
| fig_7_b.tif, fig_8_a.tif–fig_8_d.tif, fig_9_a.tif–fig_9_c.tif | 각각 약 1.7 MB | SEM 기반 profile 및 형상 변형 관측 |
| fig_10_a.tif, fig_10_b.tif, fig_11_a.tif, fig_11_b.tif | 각각 약 1.7 MB | 공정 단계/입력 변화의 프로파일 비교 후보 |
| 논문 Table 2(부록) | 그림별 nominal recipe | 그림 번호를 key로 가스, 전력, 압력, 시간, cycle 수를 연결 |

출처: https://zenodo.org/records/7293051 ; https://doi.org/10.1088/1361-6528/acc034 . 데이터 레코드는 51.0 MB로 표시되지만 모든 파일의 다운로드 및 내부 배열 판독은 수행하지 않았다. PDF 텍스트 및 캡션은 확인했으나 PDF screenshot 요청은 cache miss였다. 공개 원본의 독립적인 픽셀 스케일 불확도, 단면 위치 편차, 원 wafer/run ID, 고정 직경별 각 pitch의 절대 깊이 raw table은 not found. 데이터 패키지 자체의 라이선스가 명시적으로 확인되기 전에는 재배포하지 않는다.

논문 Table 1이 요약한 조건: C4F8 200 sccm, SF6 65 sccm, ICP deposition/etch 1500 W, 13.56 MHz, CCP deposition 0 W/etch 60–90 W, 10°C, deposition 1.6 s, etch 1.5–4.0 s, deposition pressure 20 mTorr, etch pressure 13–26 mTorr. Table 1 cycle 범위 100–180이며, Table 2의 Fig.12에는 200-cycle 사례도 기재되어 있어 요약 범위를 전체 논문의 절대 상한으로 사용하지 않는다. boost step은 etch 시간의 일부이며 중복 합산하지 않는다. 저자는 최적화 후 280–500 nm 직경, 약 7 μm 깊이, AR 14–25 사례를 보고한다. 이는 측정 장비/마스크/레시피에 한정된 관측값이다. https://ris.utwente.nl/ws/portalfiles/portal/309982451/Goodwin_2023_Nanotechnology_34_225301.pdf

권고: 우선 원 TIFF로 profile extraction adapter를 만들고, dmask·dmid·dbot·xmax·단면 위치·원 그림/recipe ID를 출력한다. SEM scale bar 또는 metadata로 pixel→nm 환산, 복수 판독자 및 반복 측정으로 판독 산포를 기록한다. 같은 피치/직경의 image가 recipe별로 구분되지 않으면 보류. 여러 피치의 절대 깊이표가 없다는 이유로 Fig.1의 마스크 SEM 자체를 etch depth의 참값으로 사용해서는 안 된다.

### 3.2 D03 He 등: 실제로 밀도를 분리한 2026년 연구

He, S.; Chen, L.; Wen, B.; Jin, Y.; Wang, W. (2026), Pattern-Aware Intelligence Enables Nondestructive, Rapid Quantification of High-Aspect-Ratio Silicon Etching, Advanced Science 13(57), e76723. 원문 https://doi.org/10.1002/advs.76723 ; 저자기관 서지 https://ir.pku.edu.cn/handle/20.500.11897/800856 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13383699/ .

§5.1에는 200 mm wafer, pattern linewidth 2–50 μm, density 1–84%, SPTS-Omega LPX, SF6 700 sccm, C4F8 300 sccm, source RF 2500 W, bias 150–250 W, 50/100/150 cycles가 보고되어 있다. Table S1은 패턴 배열 조건의 위치다. §2.3 및 Fig.3(a,b)에서는 동일 linewidth의 패턴을 골라 1% density 기준으로 deviation heatmap을 계산한다.

- 20% 부근에서 깊이 편차가 비선형적으로 증가하기 시작했다는 저자 관측; 20% 아래는 대체로 5% 안쪽, 84% 사례에서 17% 초과. 저자 자신이 이후 모델의 적용 범위를 density 20% 미만으로 제한한다.
- 5%는 해당 장비의 wafer uniformity 맥락에서 저자가 사용하는 값이다. SEM scale calibration 표준불확도 5%라는 뜻은 아니다.
- Fig.3(b)는 상대 편차 지도다. 참조 1% 조건에서의 절대 깊이 및 전체 원시 배열이 공개되어 있지 않으면 이를 임의로 μm로 바꾸지 않는다.

출처: https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.76723?af=R ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13383699/ .

비교를 위한 프로젝트 정의(저자 원 코드의 정확한 구현과 동일하다고 가정하지 않음):

$$D_f(w,f)=100\frac{h(w,f)-h(w,0.01)}{h(w,0.01)}.$$

깊이 h는 μm, 분모는 동일 CD/recipe의 1% density에서 양의 깊이, 결과 %. Fig.3의 deviation이 절대값을 사용하는지, 평균/반복값을 어떻게 계산했는지는 raw figure data로 대조해야 한다. 부호를 모르는 heatmap에서 정상/역 loading 부호를 재구성하지 않는다.

논문 §2.4는 같은 wafer 안의 구조들을 pair로 만들어 15,000개 샘플 쌍을 구성하고, 명백한 이상 프로파일을 제거하기 위해 각도 85–90°, scallop width/depth 3 μm 이내 등의 제한을 두었다고 보고한다. Discussion에서 별도 verification wafer 및 936 test pairs, 소·중·대 aperture를 나눈 cross-scale 검증을 보고한다. 이 수는 독립 wafer 수가 아니다. 이상 구조를 제거한 모형은 그 자체로 이상 발생률을 검증할 수 없다. 또한 낮은 밀도에서 검증한 예측기를 고밀도에 외삽하지 않는다. 출처: https://doi.org/10.1002/advs.76723 .

가용성: Data Availability Statement는 합리적 요청 시 교신 저자가 자료를 제공한다고 명시한다. 즉시 다운로드 가능한 원 SEM, 점별 depth table, 학습/분할 코드와 weights, 독립 calibration certificate, 실제 가스/RF/time history 파일 및 공개 데이터 라이선스는 **not found**. 공개 Fig.3의 상대값을 E2로 등록하되, 저자 요청으로 D03-full을 확보하기 전에는 E1로 승격 금지. 보고된 예측 정확도는 새로운 레시피의 실제 etch depth 오차(μm)로 해석하지 않는다.

### 3.3 D04 Baklykov 등: 간격과 측정 절차가 만들어내는 교란

Baklykov et al.(2021), Self-Controlled Cleaving Method for Silicon DRIE Process Cross-Section Characterization, Micromachines 12(5), 534. https://doi.org/10.3390/mi12050534 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8151951/ .

Table 2–4는 target linewidth W=2,5,10,20,50 μm, 길이 1000 μm, 선 간격 비 W:D=1:1 또는 1:10, transverse/dashed cleaving structures를 비교한다. Table 1은 Oxford PlasmaPro100에서 3단계 Bosch 조건으로 ICP 1200–1500 W, RF 5/50/5 W, 압력 20/30/40 mTorr, C4F8/SF6/O2 혼합을 제공한다. 상세 가스별 sccm, cycle phase elapsed time 및 instrument uncertainty는 not found.

평행한 긴 선이 주기적으로 반복되고 D가 막힌 간격이라는 기하 정의가 성립할 때 f=W/(W+D), 즉 두 nominal 밀도는 0.5, 1/11≈0.0909이다. 추가 cleave opening이 실제 local density와 수송 경계를 바꾸므로 이것이 wafer 전체 또는 교차부의 정확한 f라는 뜻은 아니다.

표에 기재된 값은 h/N_cycles [μm/cycle]이다. 다음은 일부 셀의 비교(절대 깊이 표가 아니라 publication table에서 그대로 확인 가능한 수치):

| target width | W:D=1:1, dashed ref, Table 3 | W:D=1:10, dashed ref, Table 4 | W:D=1:1, transverse 50 μm, Table 3 |
|---:|---:|---:|---:|
| 5 μm | 0.292 | 0.287 | 0.237 |
| 20 μm | 0.411 | 0.417 | 0.519 |
| 50 μm | 0.527 | 0.523 | 0.533 |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC8151951/ (Tables 3–4). 저자는 잘못된 auxiliary line 설계가 목표 트렌치 교차부에 Si build-up 및 프로파일 측정 교란을 만든다고 실험적으로 보고한다. Table 3의 2 μm target 일부는 broken이므로 깊이 0으로 imputing하지 않는다.

V=h/N_cycle이므로 초기 깊이가 0이며 실제 cycle 수를 확인하면 h=NV로 복원할 수 있다. 그러나 서로 다른 cycle 수, 종점, 위치, 파손을 확인하지 않은 rate table을 절대 깊이 holdout으로 간주하지 않는다. 높은 nominal f의 값이 모든 W에서 낮지 않다는 이 예시는 단조 depletion만으로 모델을 맞추기 전에 auxiliary geometry와 위치를 통제해야 한다는 증거다. 해당 값의 부호만으로 플라즈마 역로딩 기구를 확정할 수 없다. 데이터의 독립 반복수 및 계측기 불확도는 not found. E2 형상·관측계 stress test로 사용한다.

### 3.4 D05 Kim & Lee: 혼동 변수 진단에 적합한 자료

Kim, T.; Lee, J. (2022), Optimization of deep reactive ion etching for microscale silicon hole arrays with high aspect ratio, Micro and Nano Systems Letters 10, article 12. https://doi.org/10.1186/s40486-022-00155-6 ; https://link.springer.com/article/10.1186/s40486-022-00155-6 .

Fig.2는 nominal 60-cycle 표준 레시피에서 hole diameter와 areal number density가 같이 변화하는 실험이다. 원형 aperture이고 수밀도가 n [개/mm²], d [μm]라면 f=nπ(d×10⁻³)²/4. 아래 계산은 도형의 비중첩과 같은 기준 면적을 가정한 본 보고서의 유도치다.

| d [μm] | 원문 n [mm⁻²] | 계산한 f |
|---:|---:|---:|
| 0.79 | 4.8×10⁵ | 약 0.235 |
| 1.09 | 2.7×10⁵ | 약 0.252 |
| 1.49 | 1.2×10⁵ | 약 0.209 |
| 1.90 | 8×10⁴ | 약 0.227 |

출처: https://link.springer.com/article/10.1186/s40486-022-00155-6 Fig.2 및 Results. **수밀도(개수/mm²)는 개구 면적률이 아니다.** 이 실험은 개구율이 비슷한 상태에서 diameter 및 수밀도가 동시에 바뀐 사례에 가까우므로, 단순 수밀도 회귀를 독립 depletion coefficient로 오해하면 안 된다. 트렌치는 길이가 필요하기 때문에 hole 공식으로 f를 계산하지 않는다.

Fig.5 및 Table 3의 최적화 사례는 200-cycle, 1.3 μm hole, 1.8×10⁵ mm⁻², 깊이 26.3 μm, AR≈20, 저자 정의 면적 감소 21%다. 레시피 Table 1–2와 그림을 묶어 형상/공정 조건의 검증 후보로 등록한다. 원자료는 reasonable request 조건, 공개 CSV와 라이선스, 기기 calibration uncertainty는 not found. 출처: 위 논문 Availability of data and materials 및 Results.

### 3.5 기존 자료의 최소 연결 및 부족한 공개 근거

기존 보고서의 D1 Jensen & Hansen(2002), ECS, 고정 15 μm 트렌치와 밀도 5–35%, Fig.2–3은 정상/역 loading 부호 시험에 계속 필요하다. https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf . Sun et al.(2004) MRS의 Fig.2는 낮은 AR·고정 hole 크기·wafer 개구율 스윕, Hill et al.(2004) Hilton Head Fig.4–6은 실제 layout/깊이 지도 후보다. 원시 CSV, 불확도, 라이선스는 원 보고서에서 미확인으로 기록되었다. https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/sun-drie-mrs2003-final.pdf ; https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/hill-paper-hiltonhead2004.pdf . 기존 근사 판독값을 새 실측이라고 중복 등록하지 않는다.

| 요구 조건 | D01 | D02 | D03 | D04/D05 |
|---|---|---|---|---|
| 실제 gas/RF/time 시계열 | process trace 있음, 개별 RF 태그 확인 전 | nominal recipe | nominal 조건 | nominal 일부/표 |
| 고정 폭에서 밀도 독립 변경 | not found | 마스크 설계 있음; 대응 깊이표 미확인 | Fig.3에 있음 | D04 간격 변경 가능하나 추가 형상 교란; D05 교란 |
| 원본 데이터 획득 | CSV/NC 공개 | TIFF/OPJU 공개 목록 | 저자 요청 | 표/그림; 원자료 요청 또는 not found |
| 절대 depth | 89점 파생 Si 깊이 | SEM으로 측정 후보 | 상대편차 중심, 원 배열 not found | depth/cycle 또는 SEM |
| 독립 기기 불확도 | not found | not found | not found | not found |
| 동일 재료/동일 장비 독립 G, tau, k_s, surface yield | not found | not found | not found | not found |

따라서 이 표의 서로 다른 열을 연결해 하나의 완전한 동시 관측을 만든 것처럼 취급하지 않는다.

## 4. (b,c) 오픈소스와 물성 자료를 이용한 축약 모델 검증

### 4.1 3단계 모델 구조 및 재현해야 할 수식

최초 compact model은 기존 보고서와 호환하는 저 AR 공급–소비/형상 수송형으로 둔다. 단일 반응종, 음이 아닌 소비 및 고정 단면 가정이다.

$$V\dot c=G(t)-Vc/\tau_0-\sum_i k_s A_{o,i} c_i K_i,\quad
c_i=c\,g_i(f_{\rm eff,i}),\quad
\dot h_i=\chi c_i K_i.$$

V [m³]는 유효 챔버 부피, c 및 c_i [particles/m³]는 챔버/영역 입구 농도, G [particles/s]는 생성량, tau_0 [s]는 기본 손실 수명, k_s [m/s]는 표면 소비의 유효 속도, A_o [m²]는 열린 투영 바닥 면적, g_i [무차원]는 공간 고갈 보정, K_i [무차원]는 형상별 전달/반응의 유효 배율, χ [(m/s)/(particles/m³)]는 반응종 농도를 깊이 속도로 변환하는 계수. 식은 프로젝트용 축약 제안이며 기하 및 화학을 연결한 일반 보존계다. 근거: https://doi.org/10.1149/1.2133542 ; https://doi.org/10.1063/1.101937 ; https://doi.org/10.1116/1.1830495 .

K=1, g=1이고 입력 및 면적이 일정하면 R(A)=R0/(1+B_A A), B_A=k_s tau_0/V [m⁻²]. 공개 깊이만으로 G, tau_0, k_s, χ를 독립 식별할 수 없다는 점은 이 식에서 바로 드러난다. 따라서 D01 wafer depth 평균 회귀에 성공해도 독립 물성 확보가 된 것은 아니다.

형상 transport용 첫 후보 K(a)=1/(1+γ a), a=h/w (무차원), γ≥0(무차원 유효 적합 계수). 이는 Coburn–Winters 계열의 감소 전달률을 계산하기 위한 후보이지 모든 형상 및 반응조건에서 성립하는 보편 공식이 아니다. K의 실제 전달 정의는 ray crossing 및 바닥 sticking의 유무로 구분한다. 출처: https://doi.org/10.1063/1.101937 ; https://doi.org/10.1149/2.006405ssl ; 수송 수치 참조 https://viennatools.github.io/ViennaPS/examples/ .

입구 농도와 K의 매 단계 계산을 분리하고, 시간 경계에서 gas/RF phase, 보호막 상태, 목표층 소진을 반영한다. 고 AR, polymer clear 제한, 이온/중성 혼합 영역에서는 깊이 단일 상태만으로 충분하지 않다. D02의 SEM 및 C01/C02의 형상 모델을 검증 오라클 후보로 둔다. https://doi.org/10.1088/1361-6528/acc034 ; https://doi.org/10.1116/1.2013317 .

### 4.2 C01 ViennaPS: 모델의 수치적 참조이지 장비 digital twin이 아님

Tobias Reiter, Lado Filipovic (2025), ViennaPS: A flexible framework for semiconductor process simulation, SoftwareX 32, 102453. https://doi.org/10.1016/j.softx.2025.102453 ; https://github.com/ViennaTools/ViennaPS ; https://viennatools.github.io/ViennaPS/ ; https://viennatools.github.io/ViennaPS/examples/ .

설치 경로: Python은 pip install ViennaPS; C++은 git clone 후 CMake -DVIENNAPS_BUILD_EXAMPLES=ON으로 examples build. 현재 문서는 C++20/OpenMP, VTK 9+, Embree 4+ 및 ViennaTools 의존성을 안내한다. 실행 인터페이스는 domain, process model, duration 지정 후 apply; domain을 변경하므로 before/after를 독립 저장한다. CPU를 기준 검증기로 먼저 사용하고, 실험적 GPU 경로는 별도 비교한다. 근거: https://viennatools.github.io/ViennaPS/process/ ; https://github.com/ViennaTools/ViennaPS .

라이선스가 중요하다. 현재 공식 README와 문서는 4.3.0 미만 MIT, 4.3.0부터 GPL-3.0이라고 명시한다. 신규 버전에 있는 예제나 코드를 과거 MIT 소스에 포함된 것으로 간주하지 않는다. ViennaRay/LS/Core/HRLE 등의 현재 의존성, 선택적 NVIDIA OptiX의 별도 조건도 확인한다. 폐쇄형 TAKT 배포에 코드 직접 편입하기 전에 버전과 의존성 단위로 라이선스 검토; 일단 연구용 외부 실행 및 결과 비교 후보로만 등록한다. 외부 프로세스로 실행한다는 사실 자체가 모든 라이선스 문제를 해결한다고 단정하지 않는다. https://github.com/ViennaTools/ViennaPS/blob/master/README.md ; https://github.com/ViennaTools/ViennaPS/blob/master/THIRD_PARTY_LICENSES.md .

| 예제/소스 위치 | 검증 입력 | 검증 출력 | 한계 |
|---|---|---|---|
| examples/neutralTransportCylinder (releases 안내) | cylinder 길이, 지름, sticking 및 입구 분포, rays | transmission probability | 참조 모델과 같은 반사·흡수·출구 조건에서 비교. 실험 아님 |
| Hole Etching / SF6O2Etching | opening geometry, F/O/ion flux, ion energy/angular distribution | 시간별 etch surface, 깊이, 측벽 | upstream Q[sccm], RF[W] → 입구 flux 변환 모델은 별도 |
| Bosch Process | passivation/etch sequence, 초기 mask 및 기하 | profile, scallop, emulation 대 physical 모델 | Bosch 장비 고유 recipe의 독립 검증은 아님 |
| GDS Reader | layout layer, DBU, region | 읽은 기하와 면적 | 현상 후 실제 CD·마스크 손상은 별도 |
| 일반 tests | timeStepRatio, ray count, grid resolution | 수치 반복성과 회귀 | CTest 성공은 wafer accuracy 합격 아님 |

출처: https://viennatools.github.io/ViennaPS/examples/ ; https://github.com/ViennaTools/ViennaPS/releases ; https://viennatools.github.io/ViennaPS/models/prebuilt/SF6O2Etching.html ; https://viennatools.github.io/ViennaPS/process/ . 고정 release의 archive byte size, 해당 개구율별 공인 벤치마크 결과 및 실행 시간은 not found.

neutral transport test를 설계할 때 uniform-weight 입사 ray N 중 바닥 도달 수 n_b의 비를 T_b=n_b/N으로 정의한다. ray weight가 다르면 가중 도달 합/가중 입사 합으로 정의한다. 독립 동일 Bernoulli 단순 샘플링이면 u_MC≈sqrt(T_b(1−T_b)/N); ray splitting 및 가중치/상관이 있으면 반복 seed 기반 불확도를 사용해야 한다. 본 프로젝트에서 geometry, aspect ratio, 벽 반사 법칙을 통일하고 a sweep에 대해 K 후보를 적합한 뒤 미사용 a로 교차검증한다. 바닥에서 실제 제거된 Si 원자당 수율과 T_b를 동일시하지 않는다. 출처(수송 구현): https://github.com/ViennaTools/ViennaPS/releases ; https://viennatools.github.io/ViennaPS/models/prebuilt/SF6O2Etching.html .

### 4.3 물성 범위 대신 코드에 있는 계수의 출처와 단위를 검증

ViennaPS SF6/O2 모델은 Belen, Gomez, Kiehlbauch, Cooperberg, Aydil (2005), JVST A 23(1), 99–113 https://doi.org/10.1116/1.1830495 및 후속 SF6/O2 논문(2005), JVST A 23(5), 1430–1439 https://doi.org/10.1116/1.2013317 계열이다. 원 논문의 기관 초록은 plasma diagnostics로 일부 flux/energy를 제약하고 sticking, chemical rate constant, ion-enhanced yield처럼 직접 얻기 어려운 파라미터는 profile 적합으로 결정했다고 명시한다. https://experts.umn.edu/en/publications/feature-scale-model-of-si-etching-in-sf-sub6sub-plasma-and-compar/ ; https://experts.umn.edu/en/publications/feature-scale-model-of-si-etching-in-sf-sub6subo-sub2sub-plasma-a/ . 그러므로 구현 기본값은 독립 물성의 계측 범위가 아니다.

아래는 ViennaPS 문서의 일부 기본값이며 그 목적은 코드 재현/단위 감사이다(독립 측정 범위 아님).

| 변수 | 문서 기본값 | 사용 제한 |
|---|---:|---|
| beta_E, beta_P | 0.7, 1.0 | F/O sticking, 무차원, 모델 기본값 |
| Substrate.rho | 5.02×10²² atoms/cm³ | Si 원자 수밀도 |
| Substrate.Eth_sp, Eth_ie | 20, 15 eV | sputtering/ion-enhanced threshold, 모델 기본값 |
| Ions.meanEnergy, sigmaEnergy | 100, 10 eV | 가정된 분포의 평균/표준편차, 해당 장비 실측 범위 아님 |
| Substrate.k_sigma, beta_sigma | 300, 0.05 (문서 scale 10¹⁵/cm²/s) | 표면 반응/재결합 모델 입력 |

출처: https://viennatools.github.io/ViennaPS/models/prebuilt/SF6O2Etching.html . 문서의 flux 단위 설명에는 /s² 표기가 있으나 입사 입자 flux의 물리 차원은 particles/(area·time)이어야 한다. 문서에 표기된 ionFlux 12, etchantFlux 1800, passivationFlux 100을 원 코드의 scaling과 unit 정의 확인 없이 SI로 확정 변환하지 않는다. 이 표기 불일치는 구현 감사 대상으로 기록한다. 원 코드 컴파일 및 값 대조는 수행하지 않았다.

표면 피복 θ_F, θ_O를 쓰는 원리(공식 문서와 일관된 차원으로 표현):

$$N_s\dot\theta_F=\beta_F\Gamma_F(1-\theta_F-\theta_O)-kN_s\theta_F-2Y_{ie}\Gamma_I\theta_F,$$
$$N_s\dot\theta_O=\beta_O\Gamma_O(1-\theta_F-\theta_O)-bN_s\theta_O-Y_O\Gamma_I\theta_O,$$
$$R=\frac{kN_s\theta_F/4+Y_p\Gamma_I+Y_{ie}\Gamma_I\theta_F}{N_{\rm Si}}.$$

N_s [sites/m²], θ [fraction], beta [dimensionless sticking], Γ [particles/m²/s], k,b [s⁻¹], Y [removed particles/incident particle; term별 정의], N_Si [Si atoms/m³], R [m/s]. 문서의 pseudo-steady coverage는 dθ/dt≈0 가정이다. 고속 phase 변화나 polymer layer가 별도 상태인 경우 동일 가정이 타당한지 검증해야 한다. 출처: https://viennatools.github.io/ViennaPS/models/prebuilt/SF6O2Etching.html ; https://doi.org/10.1116/1.1830495 .

독립 측정된 surface sticking/rate/yield의 장비별 범위 및 동일 recipe에서의 covariance: **not found**. 범위 대신 위 코드는 구조 검증과 synthetic parameter sweep에만 사용한다.

### 4.4 C02 TU Wien 재현 패키지 — 작은 용량의 고가치 수치 근거

TU Wien repository DOI https://doi.org/10.48436/azegw-xq879 ; 레코드 https://researchdata.tuwien.ac.at/records/azegw-xq879 . 레코드 설명상 Filipovic, Reiter, Haslhofer의 npj Computational Materials 투고 연구와 동반한 결과물이다. 동료평가 완료 여부 not found.

| 파일 | 크기 | 내용 |
|---|---:|---|
| README.md | 6.0 KiB | 환경/정의 |
| ViennaPS.zip | 601.4 KiB | commit 1a2dabde, cpc-deposit branch |
| ViennaChem.zip | 73.4 KiB | commit 6d64b40 |
| reproduce.zip | 1.7 MiB | run_simulations.sh, REPRODUCE.md, 그림과 수치 산출 스크립트 및 cache |
| runs.zip | 9.2 MiB | 저장된 initial/stepN/final VTK PolyData, volume mesh, logs |

총 11.6 MiB. SF6/O2 Si hole etch, fluorocarbon SiO2 etch with polymer deposition 등을 포함한 8개 chemistry의 계산 결과를 제공한다. h_y050은 oxygen fraction 0.50 사례, suffix _r2, _r3는 반복 실행이다. 이 값은 density=0.50가 아니다. 같은 출력에서 그림과 수치 재생은 가능하다고 저자가 설명하지만 verification 그림은 compiled example이 필요하다. ray tracer의 stochastic variation과 반복 실행 시간도 명시된다. 코드 GPL-3.0/이후판, 지정 출력과 figure data CC BY 4.0. 개별 LICENSE.md를 확인 후 이용한다. 출처: https://researchdata.tuwien.ac.at/records/azegw-xq879 .

권고: 우선 runs.zip+reproduce.zip의 결과를 다운로드해 mesh를 surface adapter로 읽고, origin plane과 unit, final bottom point를 고정 규칙으로 추출한다. 동일 입력으로 compact prediction과 full-model reference를 각각 기록한다. 같은 코드에서 생성한 파라미터/프로파일을 다시 학습해 얻은 agreement는 software cross-check이지 실험 holdout이 아니다. 이 레코드의 검색 색인에서 목록과 설명은 확인했으나 직접 다운로드 요청은 cache miss였다. 전체 package 실행, 실제 산출 파일의 내용 및 공개 peer review는 미검증.

### 4.5 P01/P02 독립 기체 자료

LXCat은 전자·이온 충돌 단면적 및 수송 데이터를 제공한다. contributor 목록의 Biagi에는 SF6 50개 항목이 표기되고, SF6 데이터는 Magboltz 10.6 (2014-02)에서 옮겼다는 설명이 있다. 원본과 LXCat의 energy resolution 차이에 따라 낮은 E/N에서 계산 drift velocity가 약 1% 달라질 수 있다는 contributor 주의가 있다. 이를 etch depth 오차 1%로 해석하지 않는다. https://us.lxcat.net/contributors/ ; https://master.lxcat.net/home/index.php . API 사용 시 토큰 및 약관 동의 등 절차를 확인한다: https://future.lxcat.net/docs/5-developer ; https://future.lxcat.net/api-doc/cross-section-set . 정확한 선택 데이터의 파일 규모와 일괄 재배포 라이선스는 not found.

NIST의 Christophorou, L. G.; Olthoff, J. K.(2000), Electron Interactions With SF6, J. Phys. Chem. Ref. Data 29(3), https://www.nist.gov/publications/electron-interactions-sf6 는 전자 산란·이온화·부착·중성 해리·전자 drift/diffusion의 평가 자료이다. 이 자료는 후보 충돌 단면적 검증의 출발점이다. 각 반응 채널별 숫자 배열 및 uncertainty는 원 테이블을 직접 취득하기 전에는 확정하지 않는다.

반응 r의 에너지별 단면적 σ_r(E) [m²], 전자 에너지 E [J], 전자질량 m_e [kg], 정규화한 전자 에너지 분포 p_E(E) [J⁻¹]를 쓰면

$$k_r=\int_0^\infty \sigma_r(E)\sqrt{2E/m_e}\,p_E(E)\,dE,\qquad G_F=V\sum_r\nu_{F,r}n_e n_{\rm parent,r}k_r.$$

k_r [m³/s], n_e,n_parent [m⁻³], ν_F,r [F atoms/reaction], G_F [atoms/s]. 이는 충돌 자료를 compact chamber source term으로 연결하는 제안식이다. 전력과 유량만으로 p_E, n_e, 벽 손실이 독립 결정되지 않는다. 장비별 이를 동시에 검증하는 자료는 not found. rate/transport 계산 참고: G. J. M. Hagelaar & L. C. Pitchford (2005), Plasma Sources Science and Technology 14, 722, LXCat contributor의 BOLSIG+ 안내 https://us.lxcat.net/contributors/ .

## 5. 기하 개구율의 오픈소스 benchmark

개구율은 레이아웃에서 계산할 수 있는 입력이다. 본 프로젝트는 먼저 동일 mask의 independent implementation 결과를 대조하고, 그 뒤 실제 현상 CD 계측을 적용한다.

$$f_i=\frac{|(\bigcup_j O_j)\cap R_i\cap W|}{|R_i\cap W|},\qquad
F_W=\frac{\sum_i A_i f_i}{\sum_i A_i}.$$

O_j는 열린 마스크 polygon, R_i는 겹치지 않는 region, W는 활성 wafer 경계, |·| [m²], f_i 및 F_W 무차원. wafer edge clip, mask polarity, hierarchical transform, dummy pattern을 기록한다. 분모가 0인 영역은 undefined로 처리한다.

KLayout Region.area 및 Boolean 연산: https://www.klayout.org/downloads/master/doc-qt5/code/class_Region.html . 문서에서 area의 merged semantics와 rasterize의 중복 polygon 계산이 다르므로 rasterize 전에 merge 필요함을 확인했다. DBU는 길이의 database unit이며 area는 DBU²로 해석해야 한다. with_density는 tile size와 tile step 및 0–1 density 범위를 명시한다: https://klayout.org/downloads/master/doc-qt5/about/drc_ref_layer.html . 코드 GPL-3.0 https://github.com/KLayout/klayout/blob/master/LICENSE .

gdstk는 GDSII/OASIS와 Boolean polygon 연산을 지원하며 Boost Software License 1.0이다. https://heitzmann.github.io/gdstk/ ; https://pypi.org/project/gdstk/ . permissive 라이선스가 필요한 geometry adapter 후보로 우선 평가하되, 설치 버전과 polygon precision 및 원호 다각형 근사 오차를 기록한다.

다음은 출판 데이터가 아니라 프로젝트에서 만들 것을 제안하는 합성 benchmark. 면적비의 참값은 아래 기하 정의로부터 해석적으로 계산 가능하다. 구현 코드가 없어도 수식 검증이 가능하고, 실제 wafer depth와는 독립이다.

| case | 입력 | 정확/기대 참값 |
|---|---|---|
| GEO-1 | 100×100 μm tile, 10×100 μm opening 3개, 비중첩 | f=0.3 |
| GEO-2 | 100×100 μm tile, [0,40]×[0,100] 및 [20,60]×[0,100] μm overlap | union f=0.6, 개별 면적 합 0.8은 실패 |
| GEO-3 | tile이 active wafer 경계 밖 일부 포함 | 실제 교차 면적을 분모로 사용, 빈 교차는 undefined |
| GEO-4 | 같은 직경의 두 원형 배열, 서로 다른 pitch | 원형 격자식 f와 polygon 면적 차이를 사전 해상도에 맞춰 평가 |
| GEO-5 | 동일 mask, 다른 hierarchy·단위 또는 tile grid | 물리 단위 변환 결과 일치, kernel grid 변화에 의한 오차는 별도 수렴 확인 |

설계 근거: https://www.klayout.org/downloads/master/doc-qt5/code/class_Region.html ; https://heitzmann.github.io/gdstk/ ; 실제 피치 설계 https://doi.org/10.1088/1361-6528/acc034 . 이 benchmark는 아직 파일로 생성/실행하지 않았다.

## 6. 공개 재현 코드의 성능과 알려진 결함

### 6.1 C03: 실제 D01 자료의 wafer 평균 depth baseline

https://github.com/cpngfan-ui/bosch-etch-virtual-metrology 의 README와 data/DATA_STRUCTURE.md는 다음 실행 흐름을 제공한다. Python 3.11+, editable install, scripts/download_zenodo.py, bosch-vm prepare, run, sensitivity. 설정 experiments/mean_si_etch/config.yaml, results 및 tests를 검토한다. raw 파일은 Zenodo에서 받아 checksum을 검증한다. 코드 MIT, 데이터를 포함하지 않는다.

저장소 자체 보고(동일 공개 데이터의 10 lot leave-one-lot-out, 내부 튜닝도 lot 단위, wafer mean silicon depth):

| 모델 | macro-lot MAE [μm] | pooled RMSE [μm] |
|---|---:|---:|
| Elastic Net | 0.0921 | 0.1151 |
| PLS | 0.1112 | 0.1415 |
| Cycle-feature Ridge | 0.1239 | 0.1556 |

출처: https://github.com/cpngfan-ui/bosch-etch-virtual-metrology . 이 수치는 저자의 공개 코드 보고값이며 본 조사에서 실행해 재현하지 않았다. 해당 repo는 peer-reviewed article이 아닌 GitHub 프로젝트로 분류한다. MAE의 분모는 lot별 wafer 수이며 lot 평균에 동일 가중치를 주는 정의다.

$$MAE_{\rm macro}=\frac1L\sum_{\ell=1}^{L}\frac1{n_\ell}\sum_{i\in\ell}|\hat y_i-y_i|,\quad
RMSE_{\rm pooled}=\sqrt{\frac{\sum_i(\hat y_i-y_i)^2}{\sum_\ell n_\ell}}.$$

y [μm]는 wafer 89점 depth 산술평균, L=10, n_l은 lot의 label wafer 수. 89점의 공간 편차는 이 평균 지표에 의해 사라질 수 있다. 이 코드는 full run trace를 사용하는 사후 가상계측이며 식각 전 미래 입력 최적화의 causal forward model이 아니다. 밀도·형상 효과를 학습할 입력이 있는지 확인 전에는 B_A 또는 ARDE 계수의 근거가 될 수 없다.

### 6.2 C04: 다른 모델이 동일 데이터에서 제공하는 대조

https://github.com/ryanlai666/Plasma_Etch_VM 은 cycle count×learned etch rate 구조, sensor/OES 비교 및 lot-held-out interval을 보고한다. 코드 라이선스 not found; README/DATA.md/REPORT.md는 열람 후보이고 직접 편입하지 않는다. 저자 보고에서 hybrid RMSE 0.123 μm, 기본 ridge RMSE 0.172 μm, 90% interval 실제 coverage 0.93이 제시되지만 hybrid 후보는 초기 결과를 본 뒤 추가했고 외부 시험은 없다. C03과 데이터가 동일하므로 두 논문 독립 replicate처럼 세지 않는다. source: https://github.com/ryanlai666/Plasma_Etch_VM .

예측구간의 경험 coverage는 N개의 target 중 lower_i≤y_i≤upper_i인 수/N이다(무차원). 구간 폭은 평균 (upper−lower) [μm]. 소수 lot의 coverage는 불안정할 수 있다. 모델 예측구간은 기기 교정 불확도를 대체하지 않는다. 실제 재현 실행, CI 수치 및 모델 파일의 정확한 hash는 not found.

### 6.3 경진대회 검색의 결과

S105와 동일한 문제(독립 open-area fraction×AR sweep, 유량/RF/time history, 실측 깊이, 독립 계수, measurement uncertainty)의 공개 leaderboard 및 competition train/test archive는 **not found**.

공식 PHM Society 2016 CMP Data Challenge는 다른 물질 제거 공정의 평가 설계 참고로만 검토했다. https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf 의 공개 설명에 training/test/validation 분리, MSE 90%와 physics modeling 10% 평가, 배포 링크가 명시된다. CMP는 플라즈마 식각이 아니므로 S105 물리 검증에 사용하지 않는다. 다운로드 현재 유효 여부, ZIP 크기와 데이터 라이선스는 not found; PDF의 검색 추출본만 확인했고 원본 수치표 분석은 하지 않았다. 이 경진대회의 평가 구조에서만 참고할 사항은 모델 변경 전 hidden label을 유지하는 것이다.

## 7. (e) held-out 검증 계약 — 실측, 수치, 형상 세 층

### 7.1 H1 공개 실제 wafer lot 보류 (즉시 사용할 수 있는 설계)

목적은 D01 공개 실제 wafer의 입력 history → 최종 Si 깊이 예측. 출처 및 조인: https://zenodo.org/records/17122442 ; https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md .

| 필드 | 고정할 값/방법 |
|---|---|
| benchmark_id | S105-H1-BOSCH-LOT8-v1 (제안) |
| input record | 날짜 2024-08-07, lot 8, 3×SiO2 conditioning, 10개의 완전 지도 보유 run이라는 공개 data dictionary 기준 |
| training | 나머지 9 lot의 최대 78 matched wafer; 실제 missingness, conditioning, 시간축을 사전 기록 |
| holdout input history | Process_data.nc + Dictionary_process.nc에서 experiment_key로 모든 5 Hz 시간 및 장비 채널, gas/RF/pressure tags를 원 정의에 따라 추출; Lot_status.xlsx와 wafer layout; 실제 100-cycle 경계 감지. D01의 가스/RF 개별 raw values는 직접 미열람이므로 숫자를 임의 입력하지 않음 |
| 모델 초기 상태 | training에서 고정한 initial state 추정 규칙, mask/recipe ID; holdout depth 또는 post-etch oxide로 역추정 금지 |
| 출력 | 10 wafer 각각 89 site 최종 Si 제거 깊이 [μm], wafer mean 및 공간 profile; f_i가 확인되지 않으면 density 검증 출력은 UNOBSERVED |
| 참값 | 89점 CSV 중 holdout lot, y=stepheight−postox_thickness; 별도 sealed copy, 원 raw/보간 여부 및 결측을 보존 |
| 시간 누수 | full trace 기반 사후 예측인지, recipe setpoint만으로 사전 예측인지 별도 task ID로 구별 |
| 현재 상태 | 공개 dataset의 구성만 확인, 실제 label value 및 모델 예측을 봉인·계산·비교하지 않음; 공개 결과가 이미 있으므로 진정한 신규 독립 물리 시험 아님 |

출처: 동일 D01 및 C03. 이 선택은 연구자가 제안한 lot 분할이며 사용자가 승인한 분할은 아니다. 다른 코드의 전체 lot 결과를 이미 읽었으므로 이 시험을 완전한 미지 연구대상 선택으로 표현하지 않는다. 사전 예측 성능은 외부 공개 label에 접근하지 않는 실행자가 봉인하여 평가한다. 실제 공정 불확도와 사용 목적의 공차가 제공되지 않으면 합격이 아니라 score-only/inconclusive를 부여한다.

H1은 밀도 실험을 대체하지 않는다. 같은 wafer의 89개 위치가 모두 같은 geometry이면 spatial uniformity와 상태 drift만 확인할 수 있다. mask map을 확보하여 f 및 AR이 서로 독립 변화한다는 증거를 얻기 전에는 S105 밀도 인과효과 시험으로 승격 금지.

### 7.2 H2 고정 폭의 밀도 교차 보류 (신규 제작 또는 D03 원자료 확보 필요)

목적은 loading와 ARDE의 분리 검증. He 2026의 실제 pattern density/CD 교차 설계 및 Goodwin의 fixed-diameter pitch mask를 참조한다. https://doi.org/10.1002/advs.76723 ; https://doi.org/10.1088/1361-6528/acc034 .

다음 수치는 검증 계획의 제안이며 수행된 공개 실험이라고 주장하지 않는다.

| 항목 | 실험 계약 제안 |
|---|---|
| geometry | 평행 모니터 trench 폭 10,20,40 μm 및 별도 주변 dummy 개구로 local f 변경. 기준 region 1%, calibration f=5,15%, holdout f=10,25,50%; 전체 wafer F_W는 동일하게 유지하는 arm과 다른 F_W arm을 별도로 제작 |
| 조작 분리 | 동일 monitor w에서 f만 변경, 다른 w를 동일 f에서 교차; position/die 및 run 순서 블록화. f의 기준 면적, dummy 배치, edge mask를 동결 |
| recipe | He의 출판된 nominal 조건 SF6 700 sccm, C4F8 300 sccm, source RF 2500 W, bias 150–250 W는 장비별 참고 조건이지 현재 장비에서의 실행 처방이 아님. 실제 장비 승인 recipe를 먼저 선정하고 각 phase의 setpoint/readback, RF forward/reflected, p, T, transition, elapsed seconds를 입력 파일로 봉인 |
| input history | run 시작/종료, 단계 번호, 각 timestamp의 가스/전력/압력/온도와 initial depth/geometry, mask stack, conditioning. 50/100/150 cycle 수준의 비교 후보는 출처 근거, 정확한 He phase duration은 not found. 실험 승인 전 이를 지어내지 않음 |
| target | h(w,f,t_end) [μm], 동일 w/recipe의 밀도 대비 Δh [μm], profilometer 또는 SEM의 독립 교정 및 반복 판독 |
| split | 전체 holdout wafer, pattern group 또는 recipe run을 분리; 같은 wafer에서 생성한 pair가 calibration/holdout으로 넘어가지 않도록 원 wafer ID로 그룹화 |
| 독립 계수 | low-load radical source/decay, flat coupon reaction 및 geometry transmission 실험을 depth holdout과 분리. 원자료에서 독립 파라미터가 없으면 effective fit으로 기록 |
| 판정 | positive depletion model의 방향성 위반/고밀도 외삽 실패를 숨기지 않고 OUT_OF_DOMAIN 또는 model fail 판정 |

D03가 요청으로 제공하는 raw table에 실제 absolute depth, history, tool calibration이 모두 있으면 H2의 일부를 공개 자료 기반 holdout으로 대체할 수 있다. 요청 및 확보는 하지 않았다. 실제 실험 H2 결과 not found.

### 7.3 H3 수치 검증 및 상태 복원

한 단계 안에 K가 고정이고 c가 정상일 때 U=χc_i [m/s]가 일정하며 K=1/(1+γh/w)인 경우:

$$h_{n+1}+\frac{\gamma}{2w}h_{n+1}^2=h_n+\frac{\gamma}{2w}h_n^2+U\Delta t.$$

양의 근을 선택하며 γ=0일 때 h_{n+1}=h_n+UΔt. 이는 위 축약식에서 직접 적분한 manufactured solution이다. 다른 phase에서는 단계 경계에서 갱신한다. 농도 수지의 상수 λ, G/V에서 c의 exponential update 또한 분석해로 검증할 수 있다. 근거: 기존 S105 모델 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S105/webgpt.md ; 전달 참조 https://doi.org/10.1063/1.101937 .

| 시험 | 기대 |
|---|---|
| N01 low AR | A_o 및 c로부터 단조 depletion 가정의 해석해와 수치 일치 |
| N02 transport | 동일 geometry/입구 조건/벽 반사를 설정하고 ViennaPS ray diagnostic과 K의 held-out a 비교 |
| N03 multi-phase | C02 저장 mesh/로그와 동일 case input의 profile 요약량을 대조; code/reference discrepancy만 기록 |
| N04 time refinement | Δt/2 및 필요시 Δt/4에서 차이가 사전에 정한 수치 오차 예산 아래인지 확인 |
| N05 snapshot | phase, c, depth, mask/polymer, random seed 및 time cursor 저장·복원 뒤 동일 history 재실행 |
| N06 geometry conservation | f∈[0,1], active volume 비음수, 생성−배출−벽−표면 소비−재고 변화의 잔차 단위 particles 및 영역별 volume 변화 m³ |

출처: https://viennatools.github.io/ViennaPS/process/ ; https://github.com/ViennaTools/ViennaPS/releases ; https://researchdata.tuwien.ac.at/records/azegw-xq879 . 합성 및 코드 참조값을 실제 wafer truth 테이블에 넣지 않는다.

### 7.4 오차, 분모 및 사전 허용차

h_i^p, h_i^m를 동일 위치 및 기준면의 예측/측정 깊이 [μm]라고 하자. N은 사전에 정의한 유효 측정 위치 또는 독립 구조 수이며 missing/failure 규칙을 동결한다.

$$e_i=h_i^p-h_i^m,\quad
MAE=N^{-1}\sum_i|e_i|,\quad
RMSE=\sqrt{N^{-1}\sum_i e_i^2},\quad Bias=N^{-1}\sum_i e_i.$$
$$e_{\Delta,ij}=(h_i^p-h_j^p)-(h_i^m-h_j^m),\quad
NRMSE=100\,RMSE/h_{\rm target}.$$

e, MAE, RMSE, Bias, e_Δ 모두 μm; NRMSE는 사전 양의 목표 깊이 h_target [μm]를 분모로 한 %. wafer, lot, site의 평가 grain을 명시한다. H1의 wafer map을 pooling한 값과 lot 평균을 별도로 보고, H2는 같은 폭·같은 run 대비를 별도 점수화한다.

불확도: 독립 항일 때 u_val²=u_exp²+u_input²+u_num² [μm²], 상관이면 공분산을 포함한다. U=k_cov u_val [μm]. 측정 오차, 이미지 판독, 보간 오차, 모델 parameter uncertainty(입력에 포함하는 경우 중복 금지)를 분리한다. 검증 discrepancy 자체를 u_val에 더해 오차를 숨기지 않는다. 근거: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012 https://doi.org/10.59161/JCGM106-2012 .

허용차는 아래 절차로 사전 결정한다(프로젝트 제안, 표준이 정한 식각 공차 아님).

1. 실제 다음 공정의 허용 깊이 편차 δ_product 및 지역 간 편차 허용량을 먼저 문서화한다. 모델 몫 δ_h 및 δ_Δ [μm]를 제조 책임자와 분배한다. 이 프로젝트 실제 수치는 not found.
2. calibration/independent uncertainty 자료만으로 실험을 설계하고, 허용차·포함인자·표본 단위·결측/정지 판정·모델 버전·입력 hash·holdout IDs를 outcome 열람 전에 고정한다. 공개 baseline 0.0921 μm MAE를 공차로 복사하지 않는다.
3. 보수적 acceptance의 예: |e|+U≤δ이면 pass, |e|−U>δ이면 fail, 나머지는 inconclusive. 밀도 대비 e_Δ도 별도 적용한다. 다중 지점의 동시 판단 규칙은 사전 결정한다. density 효과보다 measurement uncertainty가 크면 이를 구별할 수 없다는 결론이지 pass가 아니다.
4. 수치 검증의 목적 예시로 시간/격자 오차 예산을 δ_h의 10% 이하에 배정할 수 있다(임의 설계 예시이며 공인 기준 아님). 가령 모델 오차 예산 1 μm를 제품 측에서 먼저 정했다면 수치 오차 예산 0.1 μm. 결과가 나쁘다고 δ를 재조정하지 않는다.

원리 참고: https://doi.org/10.59161/JCGM106-2012 ; https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf . 실제 instrument certificate를 얻기 전에는 수치 합격과 실측 정확도 합격을 구별한다.

## 8. 연구 라이브러리 운영과 검증 불가 사항

권고 manifest(본 프로젝트의 새 스키마 제안):

- source_id, DOI, author/year/venue, url, version/commit, license_scope(code/data/article), obtained_at, source_hash, local_hash, original_file, row/figure/table locator.
- evidence_kind: MEASURED_DIRECT, MEASURED_DERIVED, IMPUTED, DIGITIZED, NUMERICAL_REFERENCE, SYNTHETIC, REPORTED_SCORE; 위 값은 서로 다른 분류.
- tool_id, wafer/lot/run/region/feature_id, material/mask_stack, actual CD, pitch, local/global open fraction and denominator, stage timestamp, measurement method, instrument calibration, uncertainty/covariance.
- coefficient origin: independent_measured, literature_assumed, fitted_to_depth, code_default, unavailable; unit, reference condition, valid window 및 parameter correlation.
- evaluation manifest: train/holdout separation, frozen inputs/model/config, result hash, scoring rule, actual error, pass/fail/inconclusive 및 OOD reason.

이 스키마의 근거: D01의 실제 join과 보간 계보 https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md ; D02의 geometry/profile https://doi.org/10.1088/1361-6528/acc034 ; C02의 versioned reproducibility https://researchdata.tuwien.ac.at/records/azegw-xq879 ; 불확도 https://doi.org/10.59161/JCGM100-2008E .

확립: 동일 입력과 정의에서의 기하·수지 차원, 위에 제시한 실제 출판 관측 및 공개 파일 구조. 일반 관행: 표준상태·계측 추적성, 버전/원시 데이터 보존, lot holdout과 별도 profile 관측. 조건부: 단조 depletion/ARDE, SF6/O2 모델의 반응/피복 파라미터, 서로 다른 장비 간 계수 전이. 논쟁 또는 미확립: 고밀도에서의 정확한 우세 기구, 보편적 20% 경계, 범용 AR 제한, 보편적 RF/flow→radical 관계. 근거: https://doi.org/10.1002/advs.76723 ; https://doi.org/10.1116/1.2013317 ; https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf .

명시적인 not found:
- 개구율·AR 독립 sweep에서 개별 지점 raw depth와 완전한 실측 gas/RF history 및 traceable instrument uncertainty를 제공하는 공개 download: not found.
- 해당 장비의 G(Q,P,p,T), wall loss lifetime, 독립 F sticking/Si yield, spatial length 및 covariance 전체: not found.
- D02 data package의 정확한 라이선스와 각 피치별 깊이 raw row의 mapping: not found.
- D03 공개 원 데이터와 code, 실제 phase seconds 및 측정 불확도: not found.
- 완전한 S105 공인 competition instance/leaderboard: not found.
- 신규 wafer를 봉인한 후 실행한 이번 프로젝트의 독립 검증 결과 및 승인 tolerance: not found.

조사 한계 및 선택: 직접 파일의 다운로드·checksum 재검증, 원 SEM의 픽셀 측정, C01/C02의 빌드/실행, D01 label의 새로운 평가를 하지 않았다. Zenodo 직접 열람과 TU Wien 레코드 직접 접근은 각각 rate-limit/cache 오류가 있어 검색 색인의 원 저장소 메타데이터 및 기관/논문 페이지를 사용했다. Goodwin의 PDF 원문 텍스트와 Table locator는 확인했으나 PDF screenshot 시도는 실패했다. D01의 세부 row count와 보간 결함 및 baseline 성능은 공개 제3자 저장소의 보고이며 별도 검산이 필요하다. 일부 출판사 본문은 색인된 원문 발췌와 기관 서지로 확인했다. 위 사실을 확인되지 않은 원시 계측값으로 보충하지 않았다. Si DRIE를 먼저 선택하고, D01 mean/site/lot 검증과 별도의 density 검증을 분리하는 결정은 본 조사자의 제안이다.

## 9. 최종 권고 — 이 관점이 우리 프로젝트에서 바꾸는 것

| ID | 우리 사례에서 바뀌는 구현·검증 항목 | 지원 출처 URL |
|---|---|---|
| S105-DATA-01 | 첫 실측 파이프라인은 Bosch NC/CSV, checksum, 89점 Si 깊이와 장비 이력의 조인으로 구축. 개구율 검증과는 분리 | https://zenodo.org/records/17122442 ; https://www.archiv.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=42040 |
| S105-DATA-02 | 보간 라벨 및 결측 wafer 표시, 88개 wafer/10 lot 단위 평가, pseudo-replication 금지 | https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md |
| S105-DATA-03 | Goodwin TIFF 및 그림별 Table 2를 형상/nominal recipe 검증 후보로 등록; data license 및 피치별 depth mapping 확보 전 재배포/밀도 인증 보류 | https://zenodo.org/records/7293051 ; https://doi.org/10.1088/1361-6528/acc034 |
| S105-DATA-04 | He Fig.3과 Table S1을 독립 밀도 교차 실험 설계 및 OOD 시험 근거로 채택. 20%를 범용 법칙으로 사용 금지, 원자료 요청 필요 | https://doi.org/10.1002/advs.76723 |
| S105-DATA-05 | density와 number density를 분리하고, cleaving/dummy pattern의 교란까지 geometry에 기록 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8151951/ ; https://doi.org/10.1186/s40486-022-00155-6 |
| S105-DATA-06 | gdstk로 개구율 구현 후보, KLayout으로 독립 기하 교차 확인. polygon union/clip 및 DBU 검사 | https://heitzmann.github.io/gdstk/ ; https://www.klayout.org/downloads/master/doc-qt5/code/class_Region.html |
| S105-DATA-07 | ViennaPS Neutral Transport/Hole/Bosch를 외부 수치 참조로 사용. 버전별 MIT/GPL 및 의존성 검토, 실측과 구분 | https://github.com/ViennaTools/ViennaPS ; https://github.com/ViennaTools/ViennaPS/releases ; https://doi.org/10.1016/j.softx.2025.102453 |
| S105-DATA-08 | 11.6 MiB 재현 패키지의 mesh/log 및 pinned source로 수치 회귀 benchmark 구축 | https://doi.org/10.48436/azegw-xq879 |
| S105-DATA-09 | code default는 독립 물성 아님. LXCat/NIST의 기체 자료와 표면 계수/장비 계측을 계층별 분리 | https://viennatools.github.io/ViennaPS/models/prebuilt/SF6O2Etching.html ; https://doi.org/10.1116/1.1830495 ; https://us.lxcat.net/contributors/ ; https://www.nist.gov/publications/electron-interactions-sf6 |
| S105-DATA-10 | lot-held-out 평균 깊이 baseline과 공간/밀도 대비의 물리 검증을 각각 등록. 제3자 점수는 재현 전 성능 주장 금지 | https://github.com/cpngfan-ui/bosch-etch-virtual-metrology ; https://github.com/ryanlai666/Plasma_Etch_VM |
| S105-DATA-11 | 정상 및 역 loading은 기존 그림으로 부호 스트레스 시험, 새 고정 폭×밀도 wafer의 미열람 holdout으로 절대 오차 확인 | https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf ; https://doi.org/10.1002/advs.76723 |
| S105-DATA-12 | 제품 공차에서 허용오차를 사전에 배정, 독립 측정 불확도 없으면 미확정; 공인 S105 competition 부재를 명시 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf |
