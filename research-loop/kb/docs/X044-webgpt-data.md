---
id: X044-webgpt-data
question_id: X044
domain: semiconductor-processes
source: webgpt-data
title: 최종검사 합격품의 잠재 수명 불량
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #21 — 최종검사 합격률과 출하 이후 신뢰성을 분리해야 공정 선택의 장기 비용을 평가할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X044 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X044 데이터·벤치마크 연구보고서 — 전기검사 합격 패키지의 잠재 신뢰성 위험을 검증하는 재사용 가능한 증거

조사일: 2026-11-28. 조사 방식: 일반 채팅에서 웹 검색, 공개 데이터 등록 페이지, 논문 원문/저자 공개본, NASA 기술보고서 및 표, 소프트웨어 문서와 라이선스 확인. 딥리서치 미사용.

비교 기준: 같은 질문의 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X044/webgpt.md (읽은 파일의 blob SHA: 89ff0e152c6e8611fef09107ced57b49e6389b60; blob SHA는 커밋 SHA가 아님). 일반론·기존 CBGA 재계산을 되풀이하지 않고, 이번에는 다운로드 가능한 실측 데이터, 실제 표로 재현 가능한 회귀 케이스, 평가 도구 및 공개 대회, 각 자료의 접근권·결측·오류를 중심으로 추가 조사하였다.

## 0. 요약: 지금 가져올 수 있는 증거와 가져오면 안 되는 결론

**가장 중요한 신규 자료는 gEOL IGBT power cycling 데이터와 SAC105/SAC305 접합부의 회절·EBSD 실측 데이터다. 둘을 하나의 수명 데이터셋으로 합쳐서는 안 된다.** gEOL은 실제 전기적 단선까지의 주기와 전압 열화 경로를 제공하지만 일반 IC의 다이싱·본딩·몰딩 손상과 동일하지 않다. Zhou 등의 자료는 내부 미세조직과 솔더 균열을 검증하지만 완성 패키지의 전기적 생존곡선은 제공하지 않는다. 근거: https://doi.org/10.21227/ksrt-zq09 ; https://doi.org/10.1109/TPEL.2023.3339342 ; https://doi.org/10.17632/k7cz57hz99.1 ; https://doi.org/10.1016/j.msea.2020.140584

| 우선순위 | 증거 자산 | 재사용 가능한 부분 | 절대 사용하면 안 되는 방식 |
|---|---|---|---|
| P0 | gEOL, 8개 실측품, 4개 스트레스, 21.5 MB ZIP | 전압 관측·고장 종점·외삽 대조; §4 수치 테스트 | IGBT 수명을 TAKT 일반 IC 수명으로 전이 |
| P0 | NIST 수명 예제, 175개 표본의 고장/우측검열 시간 | 우도·검열·다중 스트레스 코드 독립 회귀 | 175개의 실제 출하 패키지 실측으로 간주 |
| P0 | NASA–DoD Pb-free 공동시험 PDF | 실제 보드 실장·재작업·합금군·시험 프로파일·집계 실패율 | 혼합 표본의 차이를 조립 손상의 순수 인과효과로 간주 |
| P1 | Zhou 등 SAC105/305 원데이터, CC BY 4.0 | 결정립 배향·재결정·균열의 물리 검증 | 750 cycle의 파괴 관찰을 모두 정확한 전기적 고장시간으로 변환 |
| P1 | PHME 2022 SPI/AOI 대회 | 공정-검사-재작업 관측/판정 계보와 데이터 분할 검증 | 분류 점수를 장기 신뢰성 점수로 대체 |
| P1 | CMT#10-3 power cycling | 변동 스트레스·노출 이력·관측 시점 처리 | 종료 주기를 고장주기로 단정 |
| P1 | lifelines, reliability, scikit-survival, R survival | 독립 통계 구현과 점수 계산 대조 | 소프트웨어 통과를 물리 검증 통과로 표시 |
| P2 | NIST 솔더 물성 DB, NASA isothermal aging, CALCE 결함 DB | 물성 출처 및 독립 손상 계측 계약, 결함 분류 | 손상 크기에서 필드 DPPM을 직접 산출 |

표 출처: gEOL https://vbn.aau.dk/en/datasets/power-cycling-test-dataset-geol-a-gradient-based-end-of-life-crit/ ; NIST https://itl.nist.gov/div898/handbook/apr/section4/apr421.htm ; NASA–DoD https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf ; Zhou https://data.mendeley.com/datasets/k7cz57hz99/1 ; PHME https://phm-europe.org/data-challenge-2022 ; CMT https://doi.org/10.21227/zx0k-ky08 ; 코드 https://github.com/CamDavidsonPilon/lifelines ; https://github.com/MatthewReid854/reliability ; https://github.com/sebp/scikit-survival ; https://cran.r-project.org/web/packages/survival/index.html ; 물성 https://www.nist.gov/publications/database-solder-properties-emphasis-new-lead-free-solders ; NASA https://ntrs.nasa.gov/citations/20000064090 ; CALCE https://calce.umd.edu/defects-database

[확립] 전기적 연속성이 정상이어도 물리적 피로가 관측될 수 있다. 시드 NASA 자료와 후속 NASA Tech Brief가 같은 실험에 대해 뒷받침한다. https://ntrs.nasa.gov/citations/20130010581 ; https://ntrs.nasa.gov/citations/20130013568

[관행] 검열을 포함하는 Weibull/로그정규 수명분석, 가속시험은 사용 가능하나 적용 재료·기구·관측 종점별 검증이 필요하다. https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm

[논쟁/한계] 한 조건의 적합값으로 다른 기구나 구조까지 수명을 일반화할 수 없다. 이번 공개 gEOL 실측의 8개 주기 중 2개로 분포를 보정하고 다른 2개 저온도차 주기를 대조하면 세 가지 고정 가속 후보의 생존 점예측이 관측구간에서 벗어난다(§4; 독립 블라인드 검증이 아닌 사후 계산). 재료의 미세조직 변화에 따라 수정 Coffin–Manson의 적용 자체가 실패할 수도 있다. https://doi.org/10.1109/TPEL.2023.3339342 ; https://doi.org/10.1016/j.microrel.2003.08.015

[제안] 제품별 원시자료가 나오기 전에는 PASS 이후 잠재 손상을 보존하는 구조와 검열 계산만 승인하고, 실제 패키지 절대수명은 미검증으로 둔다. 실제 출하 기능검사 결과, 초기 손상 계측, 동일 개체의 스트레스 이력, 고장 원인 및 정확/검열 수명, 여러 열사이클 조건을 모두 갖춘 공개 일반 IC 패키지 자료: **not found**.

가정: TAKT의 다이싱–다이 부착–와이어 본딩–몰딩–최종 전기검사–마킹/포장 범위를 대상으로 한다. 실제 재료·치수·출하 시험 민감도·임무 열환경은 미제공. 따라서 IGBT(전력반도체 모듈), PCB에 실장된 BGA/CSP의 2차 접합, 솔더 개별 접합과 일반 IC 내부의 1차 접합은 서로 다른 도메인으로 취급한다. 이번 조사에서 정하는 데이터 우선순위, 비교 후보, 검증 시점 및 기각 계약은 제안이며 사용자 지정 제품 사양이 아니다.

## 1. 증거의 분류 — 공개와 검증 가능성을 분리

[제안] 모든 출처를 아래처럼 독립적으로 태깅한다. 인터넷에서 PDF가 보이는 것과 자유롭게 상용 소프트웨어에 복제할 수 있는 것은 다르다. CC BY는 저작자 표시 등 조건을 따르는 라이선스이고 CC BY-NC-SA는 비상업 및 동일조건변경허락 제한이 추가된다. 공식 라이선스 원문: https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc-sa/4.0/

| 증거 등급 | 요구 사항 | 가능한 검증 | 대표 |
|---|---|---|---|
| E1 | 개체별 실제 수명/검열 + 스트레스 정보 + 판독 가능 파일 | 해당 시험품에 한한 통계 외삽 대조 | gEOL, 단 초기 손상 정보 없음 |
| E2 | 물리적 손상 직접 계측 + 실측 조건 | 손상 전이·재료 계수 검증 | Zhou 회절/EBSD, NASA shear |
| E3 | 보고서의 고장 표/곡선·집계 | 일부 회귀/반증, 측정 계약 | NASA–DoD, NASA CCGA |
| E4 | 명시적 예제 또는 합성 벤치마크 | 계산, 단위, 검열, 저장복원 | NIST 수명 예제, 분석식 단위테스트 |
| E5 | 관측·검사·분류 데이터 | 검사 관측 모델, 결측·정보 시점 | PHME 2022 |
| E6 | 논문·소프트웨어·물성 카탈로그 | 재현 방법, 물성 후보, 독립 구현 | Bayerer, lifelines, NIST 물성 |

등급은 데이터의 검증 목적 분류이지 저널 등급이나 신뢰도 순위가 아니다. 같은 원자료에서 생성한 표·그래프·후속 논문은 독립 표본이 아니다. 예를 들어 gEOL 논문과 그 ZIP, NASA 시드와 Tech Brief는 같은 시험을 기술하는 증거 가족으로 관리한다. 출처: https://vbn.aau.dk/en/datasets/power-cycling-test-dataset-geol-a-gradient-based-end-of-life-crit/ ; https://ntrs.nasa.gov/citations/20130010581 ; https://ntrs.nasa.gov/citations/20130013568

## 2. 새로 확보한 실측 데이터 — 수명·손상·측정 종점

### 2.1. gEOL: 실제 고장까지의 전압 열화 (신규, 최우선)

- 등록: Yichi Zhang, Yi Zhang, Huai Wang, 2023, IEEE DataPort, DOI https://doi.org/10.21227/ksrt-zq09
- 대학 공개 다운로드: https://vbn.aau.dk/en/datasets/power-cycling-test-dataset-geol-a-gradient-based-end-of-life-crit/ 의 ZIP 링크. 등록 크기 21.5 MB, 라이선스 CC BY(등록 페이지에서 세부 버전 not found). Excel 파일별 cycle number와 온도 보정된 on-state saturation voltage 두 열, 4조건 8개 개체. 등록 페이지에서 파일 접근 경로와 크기 확인; ZIP 다운로드 후 모든 행을 실제 판독·체크섬 검증하지는 못했다.
- 논문: Yichi Zhang, Yi Zhang, Huai Wang (2024), IEEE Transactions on Power Electronics 39(3), 2927–2931, https://doi.org/10.1109/TPEL.2023.3339342 ; 저자 공개본 https://vbn.aau.dk/ws/portalfiles/portal/734225598/gEOL_A_Gradient-based_End-of-Life_Criterion_for_Power_Semiconductor_Modules.pdf . Table I/II의 이미지 및 텍스트를 확인.
- 자료 대상: 전력반도체 power cycling. 칩 접합 온도 변동 및 전기 전압 관측. 논문이 다루는 주요 열화는 상부 본드 와이어 lift-off와 금속화층 변화. 정확한 개체별 최초 일반 IC 기능검사 합격 여부, 공정 직후의 손상 면적/강도, 합금과 형상 전수, 독립 생산 lot, 개체별 파괴기구 현미경 레이블: not found.

**Table I의 실제 open-circuit 고장 주기.** Tmin은 Tmax−ΔT로 본 조사에서 계산하였다. 온도 차는 K, 절대온도 표기는 아래 표에서 °C, 시간은 초.

| 조건 | ΔTj (K) | Tj,max (°C) | Tj,min (°C, 계산) | ton/toff (s) | 첫 표본 Nf (cycle) | 둘째 표본 Nf (cycle) |
|---|---:|---:|---:|---|---:|---:|
| C1 | 100 | 150 | 50 | 1.5/1.5 | 51341 | 49542 |
| C2 | 50 | 150 | 100 | 1.5/1.5 | 764566 | 785041 |
| C3 | 100 | 125 | 25 | 1.5/1.5 | 86793 | 70866 |
| C4 | 100 | 150 | 50 | 20/20 | 23890 | 20419 |

수치 출처: https://vbn.aau.dk/ws/portalfiles/portal/734225598/gEOL_A_Gradient-based_End-of-Life_Criterion_for_Power_Semiconductor_Modules.pdf (Table I). 자료 등록: https://doi.org/10.21227/ksrt-zq09

**검사 기준과 실제 고장시간의 차이.** 논문 Table II는 실제 open-circuit cycle을 100%로 했을 때 각 EOL 기준에 도달한 주기의 비율을 보고한다. 이를 제품 불량 확률로 해석하면 안 된다.

| 조건/표본 | 전압 5% 상승 기준 EOL / 실제 Nf (%) | 논문 gradient g=3 (%) | g=6 (%) |
|---|---:|---:|---:|
| C1-1 | 68.83 | 95.83 | 98.35 |
| C1-2 | 76.93 | 95.85 | 97.38 |
| C2-1 | not reached | 97.11 | 99.58 |
| C2-2 | 99.59 | 97.00 | 97.83 |
| C3-1 | 81.62 | 91.10 | 96.72 |
| C3-2 | 82.28 | 90.68 | 95.90 |
| C4-1 | 94.27 | 94.99 | 97.23 |
| C4-2 | 96.67 | 94.82 | 96.97 |

출처: 동일 논문 Table II https://vbn.aau.dk/ws/portalfiles/portal/734225598/gEOL_A_Gradient-based_End-of-Life_Criterion_for_Power_Semiconductor_Modules.pdf . C2-1은 단선 전에 고정 5% 문턱에 도달하지 않았다. 이는 관측 기준의 실패 사례이지 전기 기능 최종검사의 false-negative 빈도 측정은 아니다.

관측 정의를 구현할 때 전압 상승률 r_V(n)=100[V(n)−V0]/V0 [%], V는 일정한 측정/온도 보정 정의의 Vce,sat [V], V0 초기 기준전압 [V], n [cycle]. 논문의 gradient 방식은 후기 열화 단계의 변화율을 중기 기준 변화율과 비교한다. 개념적으로 g=(dV/dn)/(dV/dn)_stage2 [무차원], 각 변화율 [V/cycle]. 정확한 smoothing 및 기준 구간 선정은 원논문 알고리즘을 따른다. 상대전압 변화율의 기울기를 쓸 때 두 항의 단위를 동일하게 한다. 논문에서 MATLAB smoothing spline을 사용하나 저자 실행 코드/버전별 파라미터 파일: not found. 온도 보정된 전압을 다시 온도 보정하지 않는다. https://doi.org/10.1109/TPEL.2023.3339342 ; https://vbn.aau.dk/en/datasets/power-cycling-test-dataset-geol-a-gradient-based-end-of-life-crit/

[논쟁/한계] EOL과 실제 기능 상실을 분리하는 검증은 가능하다. 그러나 논문의 8개 표본을 사용해 만든 검출법을 동일 8개로 평가한 값은 별도 제품의 독립 성능이 아니다. 정규화된 x=n/Nf, y=EOL/Nf는 연구 후 계산 가능한 값이며 실제 출하·운전 중 미래 Nf는 관측할 수 없다. 운영용 알고리즘은 과거 관측만 이용해 기울기/기준을 산출해야 한다. [제안] 온라인 평가에는 forward-only smoothing과 과거 시점 재생을 따로 시험한다. 실측 자료의 초기 전기검사 기록 및 raw(미보정) 온도 동시 로그: not found.

### 2.2. CMT#10-3: 동일 전류에서 온도 조건 자체가 이동하는 경우

Yi Zhang (2021), IEEE DataPort, https://doi.org/10.21227/zx0k-ky08 ; 기관 등록 https://vbn.aau.dk/en/datasets/cmt10-3-igbt-power-cycling-data/

- 공개 등록: CC BY 4.0. 1개 IGBT 시험; 압축 용량과 실제 파일 행수 not found. 등록 링크를 통해 입수하며 본 조사에서 바이너리를 전수 판독하지 않았다.
- 초기 ΔTj=100 K, Tmax=150°C, ton/toff=5/5 s, gate voltage 15 V, 전류 44.3 A. 종료 41064 cycles, 약 5일. 종료 시 ΔTj=137 K, Tmax=184°C, on-state voltage 3.7 V. 수치 출처: 등록 페이지 위 URL.
- 초기 스트레스를 끝까지 일정하게 유지했다고 가정하는 모델의 반례 후보. 실제 종료 이유, 같은 개체의 기능 고장 확인, 파괴 분석, 출하 검사 판정: not found. 따라서 41064를 정확 고장시간으로 쓰지 않는다. 종료 사유가 확인될 때까지 관측 종료(unknown endpoint)로 두며 생존이 확인된 경우에만 우측검열로 등록한다.

[제안] 이 자료는 고정 ΔT 모형보다 주기별 Tj,max/min과 실제 노출 이력을 저장하는 엔진의 단위·변동 조건 회귀에 우선 사용한다. gEOL과 같은 기관의 자료라는 이유로 공통 모집단 또는 완전히 독립된 생산 lot로 간주하지 않는다.

### 2.3. Zhou–Lee–Bieler: 실측 미세조직, 별도의 물리 모델 검증

Quan Zhou, Tae-kyu Lee, Thomas Bieler (2020), Mendeley Data v1, https://doi.org/10.17632/k7cz57hz99.1 ; 직접 다운로드 화면 https://data.mendeley.com/datasets/k7cz57hz99/1 . 논문 (2021), Materials Science and Engineering A 802, 140584, https://doi.org/10.1016/j.msea.2020.140584 ; 대학 저장소 https://pdxscholar.library.pdx.edu/mengin_fac/342/

[확립, 이 시험 범위] CABGA 코너 솔더 접합의 SAC305 및 SAC105에 대하여 고에너지 X선 회절과 시험 후 EBSD가 제공된다. 공개 등록 항목은 냉각 중 회절 패턴, 서로 다른 Fable peak-search 조건에서 인덱싱한 결정 배향 로그, TC-750 원시 EBSD 스캔이다. 논문은 10개 추적 접합에서 초기 100 cycle 구간의 결정 배향 변화 및 750 cycle 시험 후 관측한 균열을 다룬다. 원논문과 등록 페이지: https://www.sciencedirect.com/science/article/pii/S0921509320316476 ; https://data.mendeley.com/datasets/k7cz57hz99/1

| 항목 | 재사용 계약 |
|---|---|
| 입수 | Mendeley Data에서 Download All, DOI와 version=1 고정 |
| 라이선스 | CC BY 4.0, 출처 표시. 데이터와 논문의 출판권 구별 |
| 크기 | 추적 접합 10개. 전체 압축 크기/파일 개수/회절 원본 전수 바이트: not found |
| 독립 입력 | 솔더 종류, 결정 배향, 주기/열이력, peak-search 처리조건. 정확한 온도범위/ramp/dwell 전수 확인 not found |
| 독립 출력 | 회절·결정배향, EBSD에서 추출한 결정립/미세조직·관찰 균열 |
| 검증 가능 | 미세조직 관측과 손상 상태가 축적되는지를 비교하는 재료 수준 모델 |
| 검증 불가 | 일반 IC 기능 고장시간, 개체별 출하 검사 민감도, 동일 패키지의 모든 접합의 독립 Weibull 수명, DPPM |

원문과 데이터 링크: https://data.mendeley.com/datasets/k7cz57hz99/1 ; https://doi.org/10.1016/j.msea.2020.140584

[제안] 관찰 면적 A_obs [mm²]에 대해 재결정 면적 분율 f_rx=A_rx/A_obs [무차원], 관찰 경로 길이 L_int [µm]에 대한 균열 투영 길이 비 a_c=L_crack/L_int [무차원]를 정의하고 segmentation 버전 및 관측 위치를 고정한다. 이는 본 조사 제안 지표이며 저자와 같은 분류기를 재현했다는 뜻이 아니다. 2차원 EBSD 영역의 면적비와 3차원 체적비를 동일시하지 않는다. 750 cycle에서 파괴 관찰되었다는 것은 구조적 종점에 대해 T≤750의 current-status 관측일 수 있지만, 정확한 T=750 전기 단선이 아니다. 실제 접합부별 분모와 crack 기준을 확인한 뒤 검열 분류한다. 근거: 동일 실험의 회절/사후 EBSD 비교, https://doi.org/10.1016/j.msea.2020.140584 ; 검열 정의 https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm

추가 참고: Xian 등 (2024), Nature Communications 15, 4258, https://www.nature.com/articles/s41467-024-48532-6 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11106336/ . Sn 기반 솔더의 결정 배향, 재결정 및 미세조직 모델 관련 연구이나 저자의 data/code availability가 요청 기반이다. 직접 다운로드 가능한 CPFE 실행 입력, 전체 데이터 라이선스·크기: not found. 따라서 독립 공개 재현 패키지로 계산하지 않는다.

## 3. NASA 보고서 — 숫자를 얻을 수 있는 표와 얻을 수 없는 원자료

### 3.1. NASA–DoD 공동 Lead-Free Electronics 시험 (신규)

NASA/DoD TEERM 공동 프로젝트, Joint Test Report, 최종판 2011년 12월: https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf ; 2011년 7월 draft: https://ntrs.nasa.gov/api/citations/20110014574/downloads/20110014574.pdf?attachment=true . 발행기관은 NASA–DoD 공동시험팀, 전체 개인 저자 목록은 not found.

접근: 공개 PDF. 최종판 Table 29–31 및 37–42와 관련 Weibull 그래프, §5.4/5.5를 확인 대상으로 삼는다. PDF 판본별 정확한 바이트, 별도 raw resistance event CSV, 개체별 고장·검열 표준 파일 및 보고서별 명시적 재배포 라이선스: not found. NASA 문서 일반의 공개 배포와 개별 자료의 이용권을 구별한다.

[확립, 해당 시험] 최종보고서의 높은 스트레스 시험은 −55/125°C, ramp 5–10°C/min, 고온 dwell 30 min, 저온 dwell 10 min, 4068 cycle 종료로 기술된다. QFN 등 패키지 종류별 차이가 있다. 낮은 조건은 −20/80°C로 별도 시험이며 최종 공동보고서에서 후속 시험이 진행 중이다. 동일 프로젝트의 Thomas Woodrow (2011), SMTA International, 후속 발표 https://doi.org/10.37665/smYHGAO36541 ; 저자 초록 https://www.researchgate.net/publication/398212378_NASADoD_Lead-Free_Electronics_Project_-20AC_To_80AC_Thermal_Cycle_Test 에 11676 cycles까지의 진행이 소개된다. 그러나 양 조건에서 대응되는 개체별 최종 고장/검열 원장은 not found. 따라서 여기서는 NASA–DoD 고→저 수명 holdout에 성공했다고 주장하지 않는다.

2011년 7월 draft Table 18의 **3600 cycle 시점 집계**를 이식용 후보로 발췌했다. 최종판의 4068 cycle 값과 구별한다. n은 표의 시험 구성 분모이며 개별 pin, joint 또는 독립 완성 IC 개수와 반드시 일치하는 것은 아니다. 아래 비율은 f/n을 재계산하여 소수점 첫째 자리로 반올림했다.

| 구성 | 패키지 표기 | 실패 f | 분모 n | f/n (%) |
|---|---|---:|---:|---:|
| manufacture | CLCC20 | 232 | 311 | 74.6 |
| manufacture | QFN20 | 70 | 134 | 52.2 |
| manufacture | QFP144 | 228 | 309 | 73.8 |
| manufacture | PBGA225 | 156 | 279 | 55.9 |
| manufacture | PDIP20 | 160 | 220 | 72.7 |
| manufacture | CSP100 | 175 | 281 | 62.3 |
| manufacture | TSOP50 | 178 | 249 | 71.5 |
| rework | PBGA225 | 27 | 66 | 40.9 |
| rework | PDIP20 | 41 | 60 | 68.3 |
| rework | CSP100 | 31 | 67 | 46.3 |
| rework | TSOP50 | 62 | 99 | 62.6 |

직접 출처: draft Table 18 https://ntrs.nasa.gov/api/citations/20110014574/downloads/20110014574.pdf?attachment=true . 예컨대 PBGA225 156/279 = 55.9139%, 55.9%는 본문 산술이다. 집계 표와 원본 failure-event ledger는 다르다.

**알려진 분석상의 결함/제약.** 최종보고서 §5.4.2의 Weibull 분석에서는 최초 1 cycle 실패를 제외한 플롯이 존재한다. 보드는 일부 부품 실패 후에도 계속 시험하므로 종료 후 단면이 최초 실패 순간의 미세조직을 그대로 나타낸다고 단정할 수 없다. 합금/PCB 마감/재작업 조건이 혼합되어 있어서 위 집계만으로 재작업 손상 효과를 추정할 수 없다. 최종 보고서 표의 이미지 열람 일부가 실패했으며 정확한 각 셀 N1/N10/N63 수치의 전수 추출: not found. 위 draft 표는 최종 결과를 대체하지 않는다. https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf

[제안] 연구 라이브러리에는 source_revision=draft/final, condition_id, assembly/rework, alloy, board_finish, detector_threshold, start_eligibility, excluded_first_cycle, n_at_risk, event_count, cycle_end, endpoint를 필수로 둔다. 제외된 초반 실패를 모르면 최초 전기 합격품의 전체 모집단 생존율을 산출하지 않는다. 재작업 사례를 정상군과 매칭하여 교란 조건을 통제할 독립 원장이 확보될 때까지 인과 비교 보류.

### 3.2. NASA 시드 확인 및 보조 손상시험 (기존과 중복되는 자료는 짧게)

| 자료/발행처 | 접근·라이선스·크기 | 직접 사용할 수 있는 증거 | 결측 및 제한 |
|---|---|---|---|
| Rajeshuni Ramesham, 2012 SPIE Photonics West, NASA 20130010581 | 공개 서지; NTRS Copyright: Other. 저자 공개 사본. PDF 바이트 not found | CCGA1152/1272, 80Pb/20Sn 컬럼, 데이지체인 저항 | 전수 원시 로그/정확 기능고장시간 not found; NASA Tech Brief와 동일 시험 |
| Ramesham, 2013 NASA Tech Brief NPO-48505 | 공개 다운로드 서지, 구체적 재사용 라이선스·크기 not found | −185/125°C, 258·596 cycle 검사, 596까지 연속성 정상이나 CCGA1152 코너 피로 관측 | 596은 정확한 failure cycle이 아님; 독립 표본수 not found |
| Reza Ghaffarian, 1998, JPL, Chip Scale Package Integrity Assessment by Isothermal Aging | NTRS 20000064090, 공개 PDF; Work of the US Gov. Public Use Permitted, 바이트 not found | I/O 40~약300 CSP의 조립 직후 및 최대1000 h 등온노화 shear; −30/100°C, 1500 cycle 전후 tensile | 초록/서지에서 확인. 개체별 힘 수치와 정확 파괴하중 원표는 이번 조사 not found; 수명 원자료 아님 |
| Hodson 등, 2023 NASA/TM-20230014536 | 공개 PDF, 원시 파일·별도 라이선스 not found | 내부 wire bond 환경 전후 pull, 파단 코드, 현미경 | 일반 조사에서 이미 다룸. 제품 출하와 필드 수명 연결 not found |
| Reza Ghaffarian, 2000 NASA/JPL CBGA625 | 공개 PDF, 라이선스·원장 크기 not found | 일반 보고서가 Table 2의 다중 조건 η/β 대조 완료 | 원시 개체별 검열 표 not found; 이번에 동일 계산 반복 안 함 |

행별 출처: https://ntrs.nasa.gov/citations/20130010581 ; https://www.topline.tv/drawings/pdf/CCGA_Library/CCGA_NASA_Ramesham_2011.pdf ; https://ntrs.nasa.gov/citations/20130013568 ; https://ntrs.nasa.gov/citations/20000064090 ; https://ntrs.nasa.gov/citations/20230014536 ; https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf

CCGA를 통한 최소 실측 회귀는 "596 cycle 시점의 전기 연속성 관측=정상, 구조 관측=손상 존재"라는 상태의 동시 기록이다. 596에서 고장이 없다는 이유로 생존확률을 1로 고정하지 않는다. Ghaffarian의 isothermal aging은 초기 손상 또는 잔류강도의 물리적 검증 자료를 추가로 발굴할 가치가 있으나 원시 하중 데이터를 확보하기 전 계수를 만들지 않는다. 해당 시험 전후의 힘 [N] 및 형상별 강도 [MPa]는 각기 다른 관측량이며 둘 사이 변환에는 실제 단면적이 필요하다. 위 NTRS 자료를 근거로 한 설계 제안.

### 3.3. 이미 알려진 자료의 중복·개방성 점검

- Mi, Li, Yang, Peng, Huang (2014), The Scientific World Journal, 807693, SAC305 BGA/FBGA의 구간형·파괴검사 자료 https://doi.org/10.1155/2014/807693 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4121147/ . 일반 보고서가 집계 및 dwell/주파수 불일치 등을 다룸. 별도 raw 개체 로그 not found. 논문의 CC 라이선스와 실험 원자료 이용권을 구별한다. 구간검열 시험 예로만 사용하고 원표 숫자를 개체별 생존 레코드로 임의 확장하지 않는다.
- NASA PCoE IGBT aging https://data.nasa.gov/dataset/insulated-gate-bipolar-transistor-igbt-accelerated-aging ; https://data.nasa.gov/docs/legacy/IGBTAgingData_04022009.zip . 일반 보고서에 있음. ZIP 존재 경로, 6개 시험품이라는 카탈로그 기술은 알려져 있으나 본 조사에서 바이너리 행수, 개별 파일 라이선스, 기구별 정확 TC 고장표: not found.
- Perez-Farre 등 2026 CORA Si IGBT power cycling https://doi.org/10.34810/DATA3204 ; https://dataverse.csuc.cat/dataset.xhtml?persistentId=doi%3A10.34810%2FDATA3204 . 기존 조사 후보. 데이터 등록의 3 DUT와 약 287 MB라는 기술은 있으나 본 조사에서 원파일 다운로드/라이선스 재확인: not found. gEOL과 동일 모델로 자동 통합하지 않는다.
- Xu Long 등 관련 솔더 low-cycle fatigue GitHub https://github.com/zhanqi-syt/solder_joints_fatigue_data . README가 문헌 실측 236개 및 공식 생성 1387개를 구분한다. 원 논문의 상용 출판권과 각 문헌 데이터의 라이선스 및 저장소의 명시적인 재사용 허락: not found. 공식 생성점을 같은 식의 독립 검증으로 사용하지 않는다. 실측만 출처 연구 단위로 분리하고, 같은 논문의 점이 훈련/시험에 흩어지지 않게 한다.

## 4. 신규 수치 벤치마크 — 한 스트레스에서 보정하고 낮은 온도차를 예측

### 4.1. 외부 계수의 실측 범위 및 출처

기존 일반 보고서의 NASA CBGA는 다시 계산하지 않는다. 이번에는 §2.1의 실측 gEOL Table I을 사용한다. 시험 C1의 두 실제 고장 주기만으로 분포를 적합하고 C2를 낮은 온도차 holdout으로 둔다. 독립 계수 후보는 시드의 board solder 계수와 IGBT의 Bayerer 연구에서 가져오고, 수치 계산은 이 채팅에서 SciPy로 실제 실행했다.

| 계수 출처(저자·연도·발행처) | 시험 대상과 범위 | 계수와 사용 제한 | 출처 |
|---|---|---|---|
| Shohji, Mori, Orii, 2004, Microelectronics Reliability 44(2), 269–274 | Sn–37 mass%Pb CSP, 통상 최고온도 약100°C | 수정 CM의 m=0.33, 온도차 수명 지수 −1.9, Q=15.5 kJ/mol(약1864 K 환산). 최고온도 상온·좁은 ΔT에서 미세조직 조대화 없는 파괴는 식이 맞지 않음. 모든 하한온도/원시 고장표/계수 CI not found | https://www.sciencedirect.com/science/article/pii/S0026271403004268 ; https://doi.org/10.1016/j.microrel.2003.08.015 |
| Reinhold Bayerer, Tobias Herrmann, Thomas Licht, Josef Lutz, Marco Feller, 2008, CIPS, Model for Power Cycling lifetime of IGBT Modules | 여러 IGBT 기술·전류·온도·펄스에 대한 회귀. 기구 및 변수 상관에 유의 | Eq.5 Tmax형: ΔT 지수 −3.483 (표에 제시된 불확실성 ±0.263), B=1917 K (±413.137 K), ton −0.438, I −0.717, Vclass −0.751, wire diameter −0.564 | https://www.researchgate.net/publication/224231941_Model_for_Power_Cycling_lifetime_of_IGBT_Modules_-_various_factors_influencing_lifetime |
| 동일 Bayerer Eq.6 | Tmin형. 장시간 펄스·높은 ΔT에서 baseplate 솔더 피로, 저전류 등 다른 지배기구 주의 | ΔT 지수 −4.416 (±0.281), B=1285 K (±269.197 K), ton −0.463, I −0.716, Vclass −0.761, diameter −0.5. 원시 데이터·공분산 파일 not found | 같은 저자 원문 https://www.researchgate.net/publication/224231941_Model_for_Power_Cycling_lifetime_of_IGBT_Modules_-_various_factors_influencing_lifetime ; 서지 https://www.bibliothek.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=4086 |
| Zhang, Zhang, Wang, 2024, IEEE TPEL | C1–C4, ΔTj=50 또는100 K, Tmax=125 또는150°C, ton=1.5 또는20 s | 관측 8개 Nf; 자체 보편 가속지수 추정치는 not found | https://doi.org/10.1109/TPEL.2023.3339342 |

Bayerer 논문에서 저자는 회귀 변수의 상관과 고 ΔT 외삽에 주의를 요구한다(예: Tmax125°C에서 ΔT 약100 K 이상, Tmax150°C에서 약125 K 이상의 외삽은 특히 주의). 모든 재료 조성, 단면·전류의 결합 조건, 해당 gEOL 개체와의 기술 일치: not found. 논문 공개 저자 원고는 보이나 원래 수명시험 전체 데이터 크기 및 재배포 라이선스 not found. 따라서 수치의 ±를 새로운 gEOL 데이터에 대한 예측 신뢰구간으로 오해하지 않는다. 출처: Bayerer CIPS 2008 위 원문.

[관행] 기구별 CM 형태 Nf=C(Δε_p)^(-b), Δε_p 무차원 소성변형률 범위, Nf [cycle], b>0 [무차원], C [cycle]. 온도차를 대리 변수로 쓰는 단순형은 Nf=C_T(ΔT/ΔT_ref)^(-b)이고 C_T [cycle], ΔT_ref [K]를 명시한다. 시드 실측 지수는 특정 솔더 피로에 대한 값이며 전력 모듈 본드의 지수로 채택하는 것은 부당하다. 아래에서는 이를 의도적으로 취약한 negative control로 사용한다. https://doi.org/10.1016/j.microrel.2003.08.015

[관행] Bayerer형의 기준 조건 H 대비 목표 L 가속비(동일 기구, 동일 수명 quantile 가정):

$$
AF_{L/H}=\frac{N_L}{N_H}=
\left(\frac{\Delta T_H}{\Delta T_L}\right)^b
\exp[B(1/T_{*,L}-1/T_{*,H})]
\left(\frac{t_{on,L}}{t_{on,H}}\right)^{-p}
\left(\frac{I_L}{I_H}\right)^{-q}
\left(\frac{V_{class,L}}{V_{class,H}}\right)^{-r}
\left(\frac{d_L}{d_H}\right)^{-s}.
$$

여기서 ΔT [K], T_*는 Tmax 또는 Tmin [K], B [K], t_on [s], I는 bond foot당 전류 [A], V_class는 blocking-voltage class(같은 단위로 비율 계산, 실제 시험 전압과 다름), d는 본드선 직경 [µm], b,p,q,r,s [무차원]. AF가 1보다 크면 L에서 더 많은 사이클을 기대한다. 상수나 단위는 원회귀 정의를 따라야 한다. 출처: Bayerer 원문 위 URL; 관련 변수 설명 https://www.mdpi.com/2079-9292/12/9/2116 .

**식별 한계:** C1에서 전부 같은 스트레스이므로 scale과 shape을 보정할 수는 있어도 b, B, p, q, r, s를 식별할 수 없다. 본 테스트에서는 외부 계수를 고정한다. C1/C2의 t_on과 Tmax는 같지만 ΔT를 변경하기 위한 전류가 동일하다는 증거는 not found. 따라서 아래 M2, M3는 전류 등 미확인 항을 1로 놓은 *축약 모델*이며, 완전한 Bayerer 법칙 검증이 아니다. 낮은 ΔT와 낮은 Tmin은 같은 것이 아니므로 여기서 낮은 스트레스란 낮은 온도차를 뜻한다. C2 Tmin은 오히려 100°C로 상승한다.

### 4.2. 재현 계산

[확립: 통계식] 2-모수 Weibull 생존함수 S(n)=exp[−(n/η)^β], η [cycle], β [무차원]. F(n)=1−S(n); F(η)=1−e^−1≈0.63212. C1의 정확 고장 51341,49542 cycle (검열 없음)으로 위치 0을 고정하여 최대우도 적합. https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.weibull_min.html ; 원자료 https://doi.org/10.1109/TPEL.2023.3339342

본 조사 계산: η_H=50880.36 cycles, β_H=67.2676, median≈50603.89 cycles. 2개 표본이 우연히 가까워 지나치게 큰 shape이 적합된 것으로, 물리적으로 검증된 wear-out shape이 아니다. 후보 세 개는 C2의 데이터로 재적합하지 않고 같은 β를 가정한다.

- M1: board solder의 b=1.9 단순 온도차식, AF=2^1.9.
- M2: Bayerer Tmax형의 축약 후보, Tmax 양쪽 423.15 K이므로 exp 항=1, AF=2^3.483.
- M3: Bayerer Tmin형의 축약 후보, Tmin_H=323.15 K, Tmin_L=373.15 K, AF=2^4.416 exp[1285(1/373.15−1/323.15)].

$$\widehat{\eta_L}=\eta_H AF,\quad \widehat S_L(n)=\exp[-(n/\widehat{\eta_L})^{\beta_H}],\quad
N_p=\widehat{\eta_L}[-\ln(1-p)]^{1/\beta_H}.$$

p는 누적 고장 확률. 아래 N2.5–N97.5는 적합 모수를 고정한 단일 개체의 중앙 95% 수명분포 구간이다. 계수 추정 불확실성까지 포함한 정식 predictive interval은 아니다.

| 후보 | AF | 예측 ηL [cycle] | 예측 S(500000) | 예측 S(700000) | 고정 모수 N2.5–N97.5 [cycle] |
|---|---:|---:|---:|---:|---:|
| M1 CM | 3.7321 | 189892 | ≈0 | ≈0 | 179793–193613 |
| M2 Tmax | 11.1812 | 568902 | 0.999831 | ≈0 | 538645–580050 |
| M3 Tmin | 12.5298 | 637522 | 0.99999992 | 약 1.25×10^-234 | 603616–650014 |
| C2 관측 | — | 추정하지 않음 | 2/2 생존 | 2/2 생존 | 정확 고장 764566, 785041 |

수치 출처: C1/C2 Table I https://vbn.aau.dk/ws/portalfiles/portal/734225598/gEOL_A_Gradient-based_End-of-Life_Criterion_for_Power_Semiconductor_Modules.pdf ; 외부 계수 §4.1 URL. 표의 AF, η, 확률, quantile은 본 조사 계산, 0은 수치 언더플로 또는 표시 정밀도의 근사.

재현 코드(표에서 뽑은 4개 수명만 사용하는 최소 fixture; 본문 안에 제공하며 별도 저장소 파일은 만들지 않는다):

~~~python
import numpy as np
from scipy.stats import weibull_min

H = np.array([51341, 49542])
L = np.array([764566, 785041])  # only used for evaluation
beta, loc, eta = weibull_min.fit(H, floc=0)
AF = {
    "M1": 2**1.9,
    "M2": 2**3.483,
    "M3": 2**4.416 * np.exp(1285*(1/373.15 - 1/323.15)),
}
for name, a in AF.items():
    scale = eta*a
    s = weibull_min.sf([500000, 700000], beta, loc=0, scale=scale)
    q = weibull_min.ppf([.025, .975], beta, loc=0, scale=scale)
    print(name, a, scale, s, q)
print("S_obs_700k", np.mean(L > 700000))
print("exact_lower_95", .025**(1/len(L)))
~~~

[제안 및 반증 결과] 700000 cycle에서 관측 C2 2개가 모두 생존. 독립이고 완전 관찰이라는 조건부 가정에서 2/2 생존의 양측 Clopper–Pearson 95% 구간은 [sqrt(0.025),1]=[0.1581,1]. 이항 확률 P(2 successes|S)=S²를 역산한 본 조사 계산. M1–M3 생존 점예측은 모두 하한 미만이므로 **이 고정 파라미터를 실제 엔진에 그대로 승인하지 않는다**. M1은 500000 cycle에서도 실패한다. 이 결과는 전체 가속식 계열의 통계적 기각이 아니다. 표본 2개, 적합 β 불안정, 전류 미확인, 동일 기구의 파괴분석 원장 not found, 고장모드 변화와 추정오차를 분리할 수 없음. 정식 모수 불확실성 예측구간 및 사전에 봉인된 독립 시험이 필요하다. 이항 구간 근거: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; 가속시험 설계 https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm

관측 C2/C1의 기하평균 수명 비는 약 15.36, 이를 단순 온도차식으로 역산한 효과적 지수는 ln(15.36)/ln2≈3.94이다. 이는 holdout을 이미 사용한 **진단값**으로 새 보정값으로 채택하거나 다음에 같은 C2를 독립 검증으로 재사용하지 않는다. C3(최고온도 변화)와 C4(펄스 길이 변화)는 각각 분리된 탐색 케이스이며 전체 계수 회귀용으로 쓰려면 새로운 별도 holdout이 필요하다. 모든 수치는 Table I에서 계산: https://doi.org/10.1109/TPEL.2023.3339342

## 5. 공정 손상에서 출하 생존으로 이어지는 검증 계약

이 절의 식은 새 데이터셋이 제공하지 않는 연결부를 명시하기 위한 설계 제안이다. 일반 보고서의 상세 유도는 반복하지 않고 각 항에 필요한 증거를 매핑한다.

### 5.1. 출하 관측과 숨은 손상

초기 손상 d (기구별 상태벡터; 각 구성요소의 단위 및 측정방법은 별도), 공정 이력 x, PASS 사건 P, 출하 시점까지 실제 이용 가능한 정보 I_s, 임무 조건 m, 고장시간 T [cycle 또는 h]. 출하품의 조건부 생존 정의:

$$S_{ship}(n|I_s,m)=P(T>n\mid P,I_s,m).$$

$$p(d\mid P,x)=\frac{g(d,x)p(d\mid x)}{\int g(v,x)p(v\mid x)dv},\qquad g(d,x)=P(P\mid d,x).$$

[제안] p(d|x)와 g는 공정 계측/초기 검사-물리 검사 짝자료로 식별하고, S(n|d,m)에는 후속 고장/검열 자료가 필요하다. 두 식은 조건부 확률에 따른 수학적 정의이지 공개 논문에서 추정한 TAKT 계수가 아니다. NASA CCGA 및 PHME 관측의 근거: https://ntrs.nasa.gov/citations/20130013568 ; https://phm-europe.org/data-challenge-2022

| 시점·정보 | 지금 저장할 필드(제안) | 해당 증거 | 식별 불가능한 것 |
|---|---|---|---|
| 조립 완료 | package_id, lot_id, process/history, 관측한 손상 proxy와 단위 | Zhou 원시 미세조직, NASA pull/shear | 개체별 미관측 참 손상 |
| 최초 시험 | 테스트 레시피, 초기 측정, 최초 PASS/FAIL, 검사 민감도 버전 | NASA 연속성; PHME 관측 계보 대리 | 일반 IC의 P(PASS|실제 latent defect) not found |
| 출하 | PASS, ship_time, information_cutoff, 가능한 위험분포와 scope | 조건부 확률 정의 | 미래 실제 Nf, 미래 field return |
| 스트레스 시험 | T_min/max, ramp/dwell, 전압/전류, detector, source unit | gEOL, CMT | 일반 IC 제품별 기구 계수 not found |
| 시험 종료 | (L,R], event/censor, cause, terminal reason, 실패 위치 | NIST 예제, NASA reports | 미관측 실제 정확 고장시간, 미래값 |

출처: https://doi.org/10.17632/k7cz57hz99.1 ; https://ntrs.nasa.gov/citations/20230014536 ; https://phm-europe.org/data-challenge-2022 ; https://doi.org/10.21227/ksrt-zq09 ; https://doi.org/10.21227/zx0k-ky08 ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm

[제안] 초도 합격률=최초 합격 고유 개체 수/최초 검사 고유 개체 수. 출하 임무기한 n의 예상 DPPM=10^6[1−S_ship(n)]으로 분모는 초기 출하 합격 모집단이다. 수율과 DPPM의 분모가 다르다. 현재 일반 IC 조건부 수명 및 DPPM 수치 not found. 재시험 합격을 물리 손상의 복구로 기록하지 않는다.

### 5.2. 경쟁위험과 검열을 다루는 최소 구현

[확립, 조건부 독립] 기구별 누적위험 H_j(n|d) [무차원] 및 hazard h_j=dH_j/dn [cycle^-1 또는 h^-1]에 대해

$$S(n|d)=\exp[-\sum_j H_j(n|d)],\quad S_{ship}(n)=\int S(n|d)p(d|P,x)dd,$$
$$F_j^{CIF}(n|d)=\int_0^n S(u|d)h_j(u|d)\,du.$$

원인별 CIF는 최초 고장 원인이 j일 실제 확률이며 합계가 1−S이다. 독립 잠재시간 또는 조건부 hazard 구조가 필요한 경우 공유 lot/손상·상호작용을 별도로 모델링한다. 출처: https://www.itl.nist.gov/div898/handbook/apr/section1/apr181.htm ; https://lifelines.readthedocs.io/en/latest/fitters/univariate/AalenJohansenFitter.html

[확립] 검열우도 L_i는 종점별로 별개다. 정확 고장 f(n) [cycle^-1], 우측검열 S(C), 구간고장 S(L)−S(R), current-status에서 실패 관측 1−S(C). f는 확률밀도이므로 연속 시간 우도를 이산 cycle의 질량과 혼동하지 않는다. 고장 원인 j가 확인된 정확 연속시간의 밀도는 S(n)h_j(n). C,L,R,n은 동일한 단위. 파괴 관측은 관찰된 물리 종점에만 이 우도를 적용한다. 출처: https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm

[제안] 변동 스트레스에서는 A_j(t+Δt)=A_j(t)+Δn/AF_j(t) [참조 cycle], Δn은 실제 완결 열사이클 수이며 공장 시뮬레이션 tick 수가 아니다. ΔH_j=((A_j+Δn/AF_j)/η_j)^β_j−(A_j/η_j)^β_j, 다음 구간 생존 조건부 고장확률 1−exp(−ΣΔH_j). 출하 시 이미 소비한 등가 노출을 보존하고 같은 생존조건으로 이중 조건화하지 않는다. 이는 같은 기구 및 등가누적 가정에 한정한 설계식. 재현 테스트로 동일조건 AF=1, 역수, ΔH≥0, 동일 경로 스텝분할/저장복원 불변, 원인 CIF 합 확인. 물리적 누적의 순서효과·복구 및 stress interaction 계수 not found. 근거: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr181.htm ; 변동 온도 대리 시험 https://doi.org/10.21227/zx0k-ky08

### 5.3. 독립 holdout과 판정

[제안] 실제 제품의 초기 PASS 모집단으로 조립손상 조건 × 환경 조건 교차시험을 만든다. H에서 수명분포 적합, 가속계수는 독립 다중 스트레스/재료실험에서 미리 결정, L1/L2는 낮은 스트레스의 별도 lot 단위 봉인. 검사 간격, 최초 고장 기준, right/interval censor, 탈락 사유와 원인판정 현미경을 기록한다. 기존의 고온 시험에 드러난 기구와 낮은 스트레스의 기구가 다르면 동일 AF 적용 거절. 증거가 부족하면 통과가 아닌 보류. https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm ; https://doi.org/10.1016/j.microrel.2003.08.015

정확·우측검열의 KM: Ŝ(n)=Π_(n_l≤n)(1−d_l/r_l), r_l 직전 위험집단 개체 수, d_l 해당 고장 개체 수. 동시 신뢰밴드와 점별 CI를 구분하고 묶음 실장품은 board/lot 단위 재표집을 고려한다. 구간검열에는 Turnbull 계열 또는 구간 우도를 사용한다. https://www.itl.nist.gov/div898/handbook/apr/section2/apr215.htm ; https://lifelines.readthedocs.io/en/latest/Survival%20analysis%20with%20lifelines.html

예측 점수(우측검열용 IPCW Brier):
$$BS(t)=\frac1n\sum_{i=1}^n\left[\frac{\mathbf{1}(Y_i\le t,\delta_i=1)\hat S_i(t)^2}{\hat G(Y_i-)}
+\frac{\mathbf{1}(Y_i>t)(1-\hat S_i(t))^2}{\hat G(t)}\right].$$

Y_i=min(T_i,C_i), δ_i 고장표시, G 검열 생존분포, n 고유 평가 개체 수. 좌극한 및 ties 규칙은 구현에 맞추어 고정. BS [무차원]. IPCW의 독립검열 가정과 G>0 및 추적 범위 조건을 확인해야 한다. 낮은 스트레스 검증기간이 고스트레스 검열분포의 관측범위를 넘을 경우 단순 소프트웨어 기본 IPCW를 강제하지 않는다. API https://scikit-survival.readthedocs.io/en/stable/api/generated/sksurv.metrics.brier_score.html ; https://scikit-survival.readthedocs.io/en/stable/api/generated/sksurv.metrics.integrated_brier_score.html

| 게이트 | 승인 필요조건 | 실패 결과 |
|---|---|---|
| D1 분모/종점 | 최초 PASS, 대상·기구·종점·시간축 일치 | 자료 사용 거절 |
| D2 외부계수 | 보정 데이터와 계수 원자료의 관계, 미확인 변수와 범위 명시 | 물리 외삽 보류 |
| D3 holdout | 독립 lot 및 조건 사전 봉인, 미래 정보 미사용 | 회귀/탐색 수준으로 강등 |
| D4 파괴기구 | H/L 단면/SEM/파단코드/전기 종점 일치 확인 | 해당 가속식 거절; 자료 부족 시 보류 |
| D5 생존구간 | 사전 정의된 핵심 시점 및 허용오차에서 관측 CI/예측구간 대조, 충분한 표본 | 불일치 모델 운영 채택 거절; 폭이 커 판단 못 하면 보류 |
| D6 실제 제품 | 일반 IC 초기손상-후속수명 링크, 동일 적용범위 | 절대 DPPM/보증수명 미제공 |

D1–D6는 본 연구가 제안한 승인 계약이지 문헌의 표준 임계값이 아니다. 필요한 실제 허용오차·표본수·임무 범위는 not found. 근거: NIST 검열/시험설계 위 URL; Shohji의 기구변화 반례 위 DOI; §4의 공개 수치 반증.

## 6. 계산과 물리 모델의 오픈소스 독립 검증

### 6.1. 실제 표를 이용한 통계 코드 fixture

NIST/SEMATECH e-Handbook of Statistical Methods, Engineering Statistics Handbook §8.4.2.1, https://itl.nist.gov/div898/handbook/apr/section4/apr421.htm . HTML에서 직접 획득. 표본 175개, 3개 스트레스, 모두 1000 h 종료 또는 전수 실패, 예제는 로그정규-Arrhenius를 가정. 교육용 예제의 실제 제품/재료, 기능검사 이력, 별도 파일 라이선스/바이트: not found. 따라서 실측 제품 검증이 아니라 E4 수치 검증 자료로 둔다.

| 온도 (°C) | 개체 수 | 고장 | 1000 h 우측검열 | 고장시각 [h] |
|---|---:|---:|---:|---|
| 85 | 100 | 5 | 95 | 401,428,695,725,738 |
| 105 | 50 | 35 | 15 | 171,187,189,266,275,285,301,302,305,316,317,324,349,350,386,405,480,493,530,534,536,567,589,598,599,614,620,650,668,685,718,795,854,917,926 |
| 125 | 25 | 24 | 1 | 24,42,92,93,141,142,143,159,181,188,194,199,207,213,243,256,259,290,294,305,392,454,502,696 |

원표: https://itl.nist.gov/div898/handbook/apr/section4/apr421.htm . 여기서 175=100+50+25, 실제 고장 64, 우측검열 111은 본 조사 산술. 온도는 K로 변환하고 수명단위 h 유지. [제안] 이 표의 KM(1000 h)은 각각 0.95,0.30,0.04(모든 검열이 종료에 집중되어 있다는 조건에서 산술 계산). 이를 독립 라이브러리와 엔진의 고장/검열 처리에 공통 gold fixture로 사용. 이 예제의 Arrhenius 회귀는 등온 활성화이며 열사이클 Coffin–Manson의 독립 실험으로 쓰지 않는다.

### 6.2. 코드 카탈로그

소프트웨어 버전/용량은 조회한 등록판 기준이며 해당 버전을 설치하고 전체 테스트를 실행했다는 의미는 아니다. 각 코드와 그 코드 안에 포함된 데이터의 라이선스를 별도로 확인한다.

| 도구 및 출처 | 접근·라이선스·크기 | 검증 가능 | 한계·알려진 문제 |
|---|---|---|---|
| lifelines, Cameron Davidson-Pilon | https://github.com/CamDavidsonPilon/lifelines ; MIT https://github.com/CamDavidsonPilon/lifelines/blob/master/LICENSE ; PyPI 0.30.3, source 690.7 kB, wheel 409.1 kB https://pypi.org/project/lifelines/ | KM, Weibull, AFT, 구간검열, AJ | AFT 문서의 scale 설명 오류 주의: 수식은 S(λ)=e^-1, 즉 63.2% 누적 실패. AJ의 tied times 자동 jitter는 cycle의 관측 정밀도를 바꿀 수 있음 |
| reliability, Matthew Reid | https://github.com/MatthewReid854/reliability ; LGPLv3, 0.9.0 source 267.8 kB https://pypi.org/project/reliability/ | 우측검열 및 가속수명 분포/회귀, 비교 구현 | 일반 구간검열/원인별 경쟁위험의 동일 API 지원 not found; 예제 데이터의 제품과 별도 데이터 라이선스 not found |
| scikit-survival, Sebastian Pölsterl 등 | https://github.com/sebp/scikit-survival ; GPL-3.0-or-later https://github.com/sebp/scikit-survival/blob/main/pyproject.toml ; 설치 바이너리 크기 플랫폼별, 단일 크기 not found | IPCW Brier, 생존 예측 평가 | 우측검열 전제 및 평가시간 범위, 낮은 스트레스 장기 외삽에서 G=0 문제; 일반 구간검열 전수 지원 not found |
| R survival, Terry Therneau 등 | CRAN https://cran.r-project.org/web/packages/survival/index.html ; LGPL ≥2, 확인 버전 3.8-13, 배포 크기 not found | survfit, survreg 및 다중상태/Aalen–Johansen 독립 비교 | R/Python Weibull 모수 정의 변환을 확인; 물리적인 가속 계수와는 별개 |
| SciPy | https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.weibull_min.html ; https://github.com/scipy/scipy/blob/main/LICENSE.txt (BSD 계열), 정확 설치판 크기 not found | §4 고장표 기반 2모수 Weibull 적합 및 sf/ppf | 기본 fit에서 위치 고정과 검열 데이터 표현을 명시해야 함. 전체 검열 검증은 별도 |
| DAMASK | https://crystalplasticity.net/ ; 결정소성 멀티피직스 오픈소스, 해당 패키지 라이선스 원문 https://crystalplasticity.net/development/license.html ; 설치 크기 not found | 결정 배향/응력·변형률의 독립 수치해 비교 후보 | Zhou 자료와 같은 재료·경계의 검증된 공개 솔더 crack 모델 및 입력덱 not found. 이번 조사에서 실행하지 않음 |

lifelines 상세 문서: https://lifelines.readthedocs.io/en/latest/fitters/regression/WeibullAFTFitter.html ; https://lifelines.readthedocs.io/en/latest/fitters/univariate/WeibullFitter.html ; https://lifelines.readthedocs.io/en/latest/fitters/univariate/AalenJohansenFitter.html ; https://lifelines.readthedocs.io/en/latest/Survival%20analysis%20with%20lifelines.html . AFT 설명문 오류는 문서상 표현 문제이며 실행 코드에서 오류를 검출했다는 뜻은 아니다. AJ 문서의 jitter를 이용할 경우 seed, 시간 정밀도, 동시간 이벤트 처리방식을 저장한다. Reliability의 예제 소스 https://github.com/MatthewReid854/reliability/blob/master/reliability/Datasets.py . scikit-survival 점수 정의는 §5.3 링크.

[제안] 서비스에서 라이브러리를 직접 연결하는 것과 외부 회귀 테스트에만 쓰는 것을 구분한다. MIT/BSD 구현을 우선 수치 오라클 후보로 삼고 LGPL/GPL 도구는 별도 테스트 환경 후보로 둔다. 라이선스 준수 방식은 실제 배포 구조와 버전에 맞게 확인한다. 특정 코드의 라이선스가 데이터 출판권까지 보장하지 않는다. 데이터 없이 동일 논문 회귀식만 구현한 코드를 독립 물리검증으로 표시하지 않는다.

## 7. 공개 대회와 물성·결함 참조 라이브러리

### 7.1. PHME 2022 — 검사 판정을 예측하는 실제 PCB 생산 데이터

PHM Europe 2022 Data Challenge, Politecnico di Torino 및 Bitron 생산라인, 대회 책임자 관련 세부 저자: 공식 페이지/저장소 참조. https://phm-europe.org/data-challenge-2022 ; https://github.com/PHME-Datachallenge/Data-Challenge-2022

- 입수: 공개 저장소의 데이터 안내, notebook·평가 스크립트·leaderboard, 등록/비밀번호가 필요한 train/validation 압축 파일 경로. 현재 비밀번호를 얻어 내부 파일을 열 수 있는지 직접 검증하지 못함. 정확 행수·압축 크기: not found. 저장소 표기의 CC BY-NC-SA 4.0; 상업용 재사용은 해당 제한 확인 및 별도 허락 필요.
- [확립] PCB 생산라인의 SPI 솔더페이스트 volume, area, height 등의 특징 및 AOI에서 표시된 결함, 작업자의 육안 판정과 재작업 판정으로 계층 분류. PanelID, FigureID, ComponentID, PinNumber로 연결. 대회 공식 자료와 파일 설명: 위 URL.
- 검증 가능: 공정 측정과 자동검사·사람 확인·repair eligibility의 분리, 관측 시점 재현, 계층 데이터 조인, 검사 대상 선택.
- 검증 불가: 기능검사의 latent false-negative 자체, 장기 신뢰성/출하 이후 failure-time, 일반 IC 내부 본딩·몰딩의 피로 계수. 이러한 자료는 not found.
- 결함 및 편향: AOI 원장은 기계가 표시한 결함의 정보만 포함하므로 무기록=실제 무결함으로 단정하지 않는다. PIN 행 단위 무작위 분할은 동일 PCB 정보가 양쪽에 걸칠 수 있다. [제안] PanelID/board 단위 분할과 시점별 사용 가능 변수 제한. 분류 재현의 공식 점수 상세 재실행 결과: not found. 제품 단위 평가에서 precision=TP/(TP+FP), recall=TP/(TP+FN) (각각 예측 양성/관측 양성 수 분모). 여기서 양성은 관측된 결함 label을 뜻하며 미검출 실제 결함을 확인해 준 정답이 아니다.

[제안] 출하 전 관측 데이터를 평가하는 대회 구조만 도입한다. 장기 생존 비교는 gEOL 등과 별도 판으로 둔다. 초기 기능 PASS, 물리 잠재 손상, 장기 수명 및 스트레스 holdout을 모두 갖춘 공개 전용 경쟁 벤치마크: not found.

### 7.2. NIST 솔더 물성 — 계수의 독립 출처

Smith, Siewert, Stephen, Madeni (2002), NIST, Database for Solder Properties with Emphasis on New Lead-Free Solders. https://www.nist.gov/publications/database-solder-properties-emphasis-new-lead-free-solders ; PDF https://www.msed.nist.gov/solder/NIST_LeadfreeSolder_v4.pdf ; 사업/데이터 접근 https://www.nist.gov/programs-projects/lead-free-solder ; https://www.metallurgy.nist.gov/solder/

공개 PDF/HTML 카탈로그로 접근, PDF 약 1.3 MB라는 배포 정보. 독립 레코드별 재배포 라이선스/전체 machine-readable 원표의 행수 및 크기 not found. 보조 참고 Siewert & Handwerker (2002), NIST SP 960-8, https://doi.org/10.6028/NBS.SP.960-8 ; Gasior, Moser, Debski, Siewert (2010), NIST 및 SURDAT 연계 https://www.nist.gov/publications/integration-nist-and-surdat-databases-theoretical-and-physical-properties-lead-free ; Siewert & Smith (2005), 시험 절차에 따른 물성 산포 분석 https://www.nist.gov/publications/zeroing-lead-free-solder-database

[제안] α(T) [K^-1], E(T) [Pa], creep/fatigue에 해당하는 실제 자료만 재료별로 추출하고 출처 실험의 strain-rate, 시험 온도와 시편 이력을 함께 저장한다. 본 조사에서는 개별 물성 숫자를 PDF 원표에서 전수 재검산하지 않아 제품별 수치 not found. 예를 들어 Δε_th≈(α_1−α_2)ΔT는 무차원 자유 열팽창 차이의 근사량이지 실제 국부 소성 변형률은 아니다. 재료 DB를 수명 정답지로 쓰지 않고 측정 입력에 사용한다. 시험 절차 차이에 관한 근거: 위 NIST 산포 연구.

### 7.3. CALCE Defects Database

University of Maryland CALCE, https://calce.umd.edu/defects-database . 공개 HTML로 조회, 라이선스·총 항목수·파일 크기·일괄 공개 원본 not found. 기판, 솔더, 부품 등에서 결함과 시험/검출의 관계를 질적 표로 제공한다. 이를 기구/검사 종류의 분류 계약과 교육 시나리오 선정에 사용한다. 질적 체크 표시는 검사별 실측 검출확률 g(d,x) 또는 수명계수가 아니다. 특히 "검출 가능"과 "모든 출하품에서 검출됨"은 구별한다. 정량 감도·특이도 및 임무별 hazard not found.

## 8. TAKT 연구 라이브러리로 가져오는 절차 및 재현 패키지 사양

[제안] 출처 레코드와 검증 결과는 구분하여 저장한다. 다음은 구현할 데이터 계약이며 원본 파일을 다운로드했다고 주장하는 것이 아니다.

~~~yaml
source:
  source_id: X044-D01
  family_id: geol_zhang_2023
  doi: 10.21227/ksrt-zq09
  source_url: https://doi.org/10.21227/ksrt-zq09
  landing_url: https://vbn.aau.dk/en/datasets/power-cycling-test-dataset-geol-a-gradient-based-end-of-life-crit/
  source_version: registered_2023
  license_reported: CC_BY
  license_version: unknown
  acquisition_status: metadata_and_paper_table_verified
  file_sha256: null
  data_origin: measured
  observation_unit: power_module_specimen
  domain: IGBT_power_cycling
  initial_functional_pass: unknown
  assembly_damage_measure: null
  endpoint: open_circuit
  time_unit: cycle
  stress_cells: [C1, C2, C3, C4]
  split:
    calibration: [C1]
    external_comparison: [C2]
    exploratory: [C3, C4]
    independent_blinded: false
  restrictions:
    - no_transfer_to_generic_IC_absolute_lifetime
    - raw_zip_not_reanalysed
~~~

단위 및 고장 레코드(제안):

~~~yaml
observation:
  specimen_id: C1-1
  lot_id: unknown
  source_id: X044-D01
  initial_pass: unknown
  Tj_max_C: 150
  delta_Tj_K: 100
  on_s: 1.5
  off_s: 1.5
  last_known_alive_cycle: null
  failure_cycle: 51341
  event_observed: true
  censor_kind: none
  endpoint: open_circuit
  failure_mechanism_confirmed_per_unit: unknown
  future_information_for_prediction: forbidden
~~~

위 예시 실측 숫자 출처: https://vbn.aau.dk/ws/portalfiles/portal/734225598/gEOL_A_Gradient-based_End-of-Life_Criterion_for_Power_Semiconductor_Modules.pdf . 나머지 unknown/null은 이번 조사에서 확인하지 못한 항목. 초기 검사 기록을 false로 만드는 것도, true로 만드는 것도 금지한다.

입수·검증 순서:

1. DOI와 원본 버전, 문헌 가족, 소스 URL, 등록 라이선스, 실제 파일 다운로드 시 SHA-256, 파일 크기, 실제 행수, 열과 단위를 manifest에 기록. 공개 PDF만 얻은 경우 report_only 상태.
2. Table I/II와 gEOL Excel의 row-to-specimen 연결 확인. cycle 누락/중복, 단위, 전압 보정 여부, 종료 레이블 검사. 본문 §4 수치 회귀 재현.
3. NIST 예제의 175개 시간 레코드와 검열을 독립 라이브러리 2개 이상으로 비교하고, KM/Weibull/AFT/interval/competing-risk 합성 fixture를 구분. 샘플 수가 작은 경우 단순 모형의 불안정성과 신뢰구간도 출력.
4. Zhou 데이터의 raw EBSD와 회절/인덱싱 조건을 직접 입수하여 물리 상태 모델의 입력–출력 단위를 매칭. 논문에 이미 있는 그림을 재현한 것을 새로운 독립 실험으로 세지 않는다.
5. NASA PDF 숫자는 표 번호·페이지·판본, 전사자·재확인자, 원래 모집단 분모, 초기 실패 제외를 기록. draft와 final의 집계에 동일 observation_id를 부여하지 않는다.
6. 실제 TAKT 패키지 전기검사·물리검사·lot·시간별 stress·고장분석을 별도 수집한 뒤에만 조건부 생존과 출하 DPPM 보정. 기구 검증과 독립 lower-stress holdout을 통과한 model_id/validity를 부여한다.

출처: 공개 데이터 등록 https://doi.org/10.21227/ksrt-zq09 ; https://doi.org/10.17632/k7cz57hz99.1 ; 통계 예제 https://itl.nist.gov/div898/handbook/apr/section4/apr421.htm ; NASA 판본 https://ntrs.nasa.gov/api/citations/20110014574/downloads/20110014574.pdf?attachment=true ; https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf ; 설계 지침 https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm

### 8.1. 연구판 승인 범위

| 검증 판 | 이번 자료로 승인 가능 | 보류 |
|---|---|---|
| 수학/계산 검증 | NIST fixture, §4의 수치 회귀 기대값, 검열·CIF·단위 테스트 계약 | TAKT 실제 코드 실행은 not found(이번에는 저장소 구현을 수정/실행하지 않음) |
| 전기 관측 모델 | gEOL EOL 종점 구별, NASA 연속성/물리 손상 동시 기록 | 일반 IC 검사 민감도·false-negative 정량 검증 |
| 물리 손상 | Zhou 원데이터 및 NASA 강도시험을 독립 비교 대상으로 등록 | 실제 TAKT 패키지 물성/형상 기반 일치성 |
| 가속수명 | gEOL 고정 축약식의 외삽 실패 회귀 | 원 Bayerer 완전식, 제품별 AF, 진정한 블라인드 L |
| 생산 관측 | PHME 계층 분류 구조·결측 계약 | 실제 파일 접근과 대회 점수 재현, 일반 IC lifetime |
| 출하 위험 | PASS/latent state 분리 설계, 예측값 근거 수준과 적용범위 표시 | 실제 제품의 잔여수명·DPPM·보증 수치 |

## 9. 조사 한계와 미확보 자료 (not found)

- GitHub 기존 일반조사 원문을 먼저 읽었으며 그 NASA CBGA 계산을 다시 쓰지 않았다. 새로 gEOL의 공개 원논문 표와 외부 Bayerer 지수로 보정→holdout 계산을 수행했다. 이 조사는 공개 수명표를 사용한 사후 비교이지 새로운 시험 또는 독립 블라인드 검증은 아니다.
- gEOL의 실제 ZIP, Zhou EBSD/회절 파일, CMT 원파일의 전체 바이너리 다운로드/전수 파싱/체크섬, PHME 보호 파일 입수 및 실행은 not found. 등록 페이지의 접근경로와 라이선스·기재 크기를 확인한 수준과 원문 표의 직접 검토를 구분하였다.
- 시드 NASA는 공식 서지와 저자 공개 사본/후속 Tech Brief를 교차확인. 시드 Shohji 원논문은 출판사 미리보기/초록 및 DOI 확인; 전체 상세 고장시간/온도표 not found. 표의 sign은 식 정의에 맞추어 정규화했다.
- NASA–DoD draft의 표 스크린샷을 검토하였으나 최종판의 일부 표 화면 캐시 오류로 정밀 판독하지 못했다. 최종판의 대응 원장 및 저온도차 완료 원자료 not found. 따라서 draft의 3600 cycle 숫자와 최종 4068 cycle을 구별하고 저온도차 NASA holdout의 성공은 주장하지 않는다.
- NASA 시험 전 전기검사, 독립 손상 크기/강도, 개체 단위 장기 수명·검열, 파괴기구 및 동일 대상 다중 스트레스까지 연결한 공개 일반 IC 데이터 not found. 전력반도체·PCB·솔더 접합은 대리 검증.
- 미확인 데이터 라이선스, DOI의 데이터 버전, 출하 시험 사양, actual package 재료/형상, 임무 환경, 검사 민감도, 확정된 계수와 공분산 not found. 미확인 자료의 재배포/상용 사용 권한을 추정하지 않는다.
- 이번에 선택한 C1/C2, 고정 모수 Weibull, 축약 Bayerer 식, 700000 cycle 평가점, 관측 이항구간과 D1–D6는 본 연구의 명시적 결정이다. C2로 얻은 효과적 지수는 진단이며 재보정하지 않았다. 독립성·모수 불확실성 및 기구 증거 부족으로 §4 결과는 운영 승인 거절/보류이며 법칙 전체 기각이 아니다.

## 10. 최종 요약 — 공개 데이터 관점이 우리 사례를 어떻게 바꾸는가

| ID | 우리 사례에서 바꿀 것 | 근거 URL |
|---|---|---|
| X044-D01 | gEOL 8개 실측을 별도 power-cycling 검증판으로 등록. 초기 검사 통과/관측 EOL/실제 단선을 각각 필드화. 3개 고정 외삽 후보는 §4 반증 회귀로 보존 | https://doi.org/10.21227/ksrt-zq09 ; https://doi.org/10.1109/TPEL.2023.3339342 |
| X044-D02 | PASS 후 손상 리셋 금지. CCGA 596 cycle 연속성 정상+구조 피로를 독립 상태 표현 fixture로 사용 | https://ntrs.nasa.gov/citations/20130010581 ; https://ntrs.nasa.gov/citations/20130013568 |
| X044-D03 | 실제 미세조직/잔류강도와 전기적 고장시간의 증거를 나눠 물리 전이부터 검증 | https://doi.org/10.17632/k7cz57hz99.1 ; https://doi.org/10.1016/j.msea.2020.140584 ; https://ntrs.nasa.gov/citations/20000064090 |
| X044-D04 | 변동 스트레스 및 종료 이유를 기록; 생산 tick과 열사이클, 종료와 고장을 분리 | https://doi.org/10.21227/zx0k-ky08 ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm |
| X044-D05 | NASA 표는 판본·조립/rework·분모·초기 실패 제외와 함께 등록. 저온도차 원장 없이는 NASA 외삽 승인 보류 | https://ntrs.nasa.gov/api/citations/20110014574/downloads/20110014574.pdf?attachment=true ; https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf ; https://doi.org/10.37665/smYHGAO36541 |
| X044-D06 | 물성 DB 및 기구별 계수와 실제 수명 데이터 분리. 기구 이동·온도/전류 범위 불일치 시 해당 가속식 거절 | https://www.nist.gov/publications/database-solder-properties-emphasis-new-lead-free-solders ; https://doi.org/10.1016/j.microrel.2003.08.015 ; https://www.researchgate.net/publication/224231941_Model_for_Power_Cycling_lifetime_of_IGBT_Modules_-_various_factors_influencing_lifetime |
| X044-D07 | 검열 175개 공개 fixture와 오픈소스 독립 통계 오라클 적용; 라이브러리 통과를 실물 검증과 구분 | https://itl.nist.gov/div898/handbook/apr/section4/apr421.htm ; https://github.com/CamDavidsonPilon/lifelines ; https://github.com/MatthewReid854/reliability ; https://scikit-survival.readthedocs.io/en/stable/api/generated/sksurv.metrics.brier_score.html |
| X044-D08 | PHME에서 검사 관측 계보 및 패널 단위 분할을 재사용하되 수명예측으로 오해 금지, NC 제약 확인 | https://phm-europe.org/data-challenge-2022 ; https://github.com/PHME-Datachallenge/Data-Challenge-2022 |
| X044-D09 | 초기 PASS-물리 손상-후속 고장 연결의 제품별 데이터 확보와 독립 낮은 스트레스 holdout 전까지 절대수명·DPPM 미발급 | https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm ; https://ntrs.nasa.gov/citations/20230014536 ; https://doi.org/10.1109/TPEL.2023.3339342 |
