---
id: S111-webgpt-practice
question_id: S111
domain: semiconductor-processes
source: webgpt-practice
title: 평탄화 제거율과 슬러리 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CMP 행의 공정 모델·실측 연결 한계
---
# S111 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S111 — CMP 웨이퍼 제거량·슬러리 사용량: 현장 실무, 표준 및 벤더 관점

조사일: 2026-11-29 (KST). 대상: TAKT 제조 시뮬레이터의 개별 공정 물리 검증 라이브러리.

## 0. 결론과 기존 조사와의 차이

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S111/webgpt.md 를 GitHub 플러그인으로 읽었다. 기존 조사의 Preston 식, 유량 제한 함수, 동적 가용도, 연구용 데이터 및 일반 불확도 설명을 다시 문헌 조사하지 않고, 이번에는 SEMI 공급자 CoA 및 장비 데이터 계약, 실제 장비·재료 회사의 공개 레시피 시험, 공정 제어 특허, 현장 계측기의 사양, 산업체 주도 검증 사례로 보강한다. Deep Research는 사용하지 않았다.

**판정: 기존 평균 제거 모델은 유지하되 현장판의 기본 계수는 레시피별 기준 제거율과 유량 응답표로 한다. 패드 홈 깊이 및 컨디셔닝 상태, 리테이닝 링 상태, 슬러리 배치와 공급 방식이 달라지면 동일한 계수로 계산하지 않는다. 슬러리 사용량은 독립 유량 적산으로 계산하며 실제 유량과 설정값을 분리한다.**

| 새로 확인한 현장 증거 | 우리 설계에 대한 함의 | 근거 |
|---|---|---|
| Ebara는 전면 압력 분포와 국소 연마계수를 분리하여 연마 프로파일을 추정하는 방법을 제시 | 압력 전달 모델과 막 제거 모델을 별도 어댑터로 둠 | https://patents.google.com/patent/US7361076B2/en |
| TSMC의 레시피 전환 사례는 monitor wafer에서 얻은 기준 제거율과 변수별 경험적 보정의 곱 사용 | 물리 기반과 레시피 응답표를 경쟁 모델로 검증 | https://patents.google.com/patent/US20060116785A1/en |
| Applied Materials의 공개 출원에서 동일 제거율을 얻기 위한 유량이 패드 홈 깊이에 따라 달라짐 | 유량 포화 파라미터를 패드 상태와 결합 | https://patents.google.com/patent/US20120009847A1/en |
| Araca의 공개 실시예에서 동일 유량 및 연마 조건에서도 공급 방식에 따른 제거율 차이 | 공급 방식·패드 조합을 coefficient key로 등록 | https://patents.google.com/patent/US20120220206A1/en |
| SEMI C96/C98/C99/C101은 슬러리 물성 시험 및 공급자–사용자 간 데이터 전달에 초점 | CoA 정보와 현장 희석 후 상태를 함께 보존 | https://store-us.semi.org/products/c09600-semi-c96-test-method-for-determining-density-of-chemical-mechanical-polish-cmp-slurries ; https://store-us.semi.org/products/c09800-semi-c98-guide-for-chemical-mechanical-planarization-cmp-particle-size-distribution-psd-measurement-and-reporting-used-in-semiconductor-manufacturing ; https://store-us.semi.org/products/c09900-semi-c99-test-method-for-determining-conductivity-of-chemical-mechanical-polish-cmp-slurries-and-related-chemicals ; https://store-us.semi.org/products/c10000-semi-c101-test-method-for-determining-ph-of-chemical-mechanical-planarization-cmp-slurries-and-related-chemicals |

### 증거 등급 및 가정

- [확립] 정의, 단위 관계, 공개 표준의 실제 적용 범위, 출처에 명시된 해당 실험 결과. 후자의 확립은 그 시험 조건 안에서만 성립한다.
- [현장 관행/사례] 장비사·소모품사·소자 제조사의 장비 설명, 시험 절차, 공개 특허 실시예. 특허가 실제 양산 적용을 입증하거나 표준이 되는 것은 아니다.
- [조건부/논쟁] 동일 변수의 영향이 패드·소재·운전 조건에 따라 달라지거나 공개 정보가 충분하지 않은 주장.
- [제안] TAKT용 설계, 추정식, 실험 계약. 인용한 자료는 제안의 근거이며 제안 자체가 표준 조항이라는 의미가 아니다.
- not found: 이번 조사에서 요구한 수준의 공개 증거를 확보하지 못함. 비공개 fab 자료가 존재하지 않는다는 뜻이 아니다.

첫 구현은 회전식 단일 막 blanket oxide wafer로 가정한다. 200 mm 장비 사례를 초기 검증 후보로 선택하지만 TAKT의 실제 wafer 크기나 재료를 확정하지 않는다. 내부 프로젝트 설명상 CMP는 현재 대표 12단계 공정에 명시되지 않으므로 신규 공정 어댑터의 제안이다. 수율, 결함, dishing/erosion 및 패턴 단차 검증은 평균 막 제거량 합격과 별개다. 실제 장비의 안전 운전 범위와 사내 레시피를 제공받지 않았으므로 공개 시험 조건은 참고 사례이며 그대로 장비에 실행할 처방이 아니다.

## 1. (a) 공정 경계: 설비 레시피·물리 시간·계측을 어떻게 분리하는가

### 1.1 장비에서 관찰되는 단계

[현장 사례] Applied Materials의 Reflexion LK는 300 mm용 다단 연마 플랫폼으로, 연속 3 platen 연마 및 통합 후세정·건조와 in situ endpoint/profile 제어를 소개한다. Ebara는 endpoint를 감지하는 방법으로 모터 토크, 광학, 와전류를 설명한다. 장비가 실제로 사용한 값과 독립 실측 오차는 제품 소개 페이지에 공개되지 않았다. 출처: Applied Materials, Reflexion LK CMP, 제품 페이지(발행일 미표기, 검색 인덱스 원문 발췌 확인; 직접 재열람 HTTP 403), https://www.appliedmaterials.com/us/en/product-library/reflexion-lk-cmp.html ; Ebara, Strategic Table of Technological Capabilities, End Point Detector/Cleaning, https://www.ebara.com/global-en/technical-personnel/ .

[제안] 단일 wafer의 공정 상태를 다음처럼 나눈다. 각 구간의 시작·종료를 실제 event timestamp로 저장한다. 물리 모델은 platen/step마다 별도 recipe를 받는다.

| 단계 | 막 제거 계산 | 유량·비용 기록 | 입력 |
|---|---|---|---|
| 투입/이송/장착 | 0 (이 모델 범위) | 필요한 경우 별도 준비 소비 | wafer_id, head/platen_id |
| 프라임/유량 안정화 | 접촉 전에는 기계적 제거 0 | 슬러리 소비 가능 | 밸브, 실제 유량, 농도 안정 여부 |
| 접촉·연마·endpoint 대기 | 실제 접촉 기간 적분 | 노즐 공급량 적산 | P, v, q, step |
| overpolish | 별도 막·종료 규칙 적용 | 적산 지속 | endpoint 시각, 하층 상태 |
| 접촉 해제·rinse·세정·건조 | 본 연마 모델 종료 | 물과 슬러리 구분 | 분리된 cleaning recipe |
| 패드 conditioning | wafer 유무에 따라 연마와 동시에 또는 별도 | 자산 시간, 슬러리/DIW 별도 | disk_id, 누적 사용, conditioning 상태 |

근거: Araca의 wafer 사이 conditioning 및 dummy 안정화 사례 https://patents.google.com/patent/US20120220206A1/en ; Ebara 장비 및 후세정 설명 https://www.ebara.com/global-en/technical-personnel/ . 상태 기계는 우리 설계다. 장비 점유시간과 실제 막 제거 시간을 동일하게 취급하지 않는다.

### 1.2 실측 계약: 하중·속도·유량·시간

| 입력 또는 출력 | 실무에서 이용할 관측과 구별해야 할 값 | 근거 및 공개 범위 |
|---|---|---|
| 하중 및 압력 | 설정 chamber/zone/ring pressure와 실제 wafer force를 구분. 교정된 force sensor와 known area로 평균 압력, commissioning용 pressure map으로 분포를 확인. | Ebara 특허 https://patents.google.com/patent/US7361076B2/en ; Tekscan wafer polishing application https://www.tekscan.com/applications/wafer-polishing-evaluation |
| 압력 분포 | Tekscan I-Scan 사례는 헤드와 wafer 사이의 분포 시각화를 소개. 별도 센서를 삽입한 검사와 정상 습윤 회전 상태의 접촉압은 동일하다고 가정하지 않는다. | https://www.tekscan.com/pressure-mapping ; https://www.tekscan.com/applications/wafer-polishing-evaluation |
| 상대속도 | platen/head의 실제 회전속도와 방향, 중심 간 거리 및 sweep을 측정/로그 수집. rpm을 m/s 대신 사용하지 않음. | Ebara의 속도·연마계수 설명 https://patents.google.com/patent/US7361076B2/en |
| 슬러리 유량 | setpoint와 실제 flow signal을 분리. POU filter 이후, dispense 이전 유량계 설치 예. 밸브 command, 유량 및 누적 부피를 동기화. | Entegris (2004), Flowmeters and Flow Controllers in CMP Slurry, Fig.1–2, https://www.entegris.com/content/dam/shared-product-assets/sensing-and-control/whitepaper-entegris-flowmeters-and-flow-controllers-in-cmp-slurry-1632.pdf |
| 연마시간 | 실제 접촉 구간, endpoint 및 추가 연마를 구분. 제어 wafer의 두께 전후 차 및 실제 연마시간으로 MRR 측정. | Chuang & Chen (2006), TSMC 특허, https://patents.google.com/patent/US20060116785A1/en |
| 막 두께 | 같은 좌표의 전후 박막 두께. 광학 stack model, wafer notch 방향, 측정 제외 영역 저장. | Kukita et al. (2021) F80 사용 https://patents.google.com/patent/US20210261820A1/en ; KLA Filmetrics F54-XY 제품 설명 https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f54-xy |
| 소모품 상태 | pad/ring groove depth, pad/disk 교체, break-in, conditioner 사용, slurry lot 및 dilution. | Applied Materials https://patents.google.com/patent/US20120009847A1/en ; GlobalFoundries https://patents.google.com/patent/US9242338B2/en ; Araca https://patents.google.com/patent/US20120220206A1/en |

[정의/제안] wafer nominal area A=πR² [m²], 순 wafer force F [N], nominal 평균압력 P=F/A [Pa]. 리테이닝 링 하중이 F에 섞이면 안 된다. 예를 들어 200 mm wafer, 3.3 psi=약 22.75 kPa에서 F≈715 N이라는 계산은 nominal 원 면적과 균일 하중을 가정한 환산이다. 이 값은 Araca의 실제 force sensor 측정값이 아니다. 단위 환산과 실험 압력 근거: https://patents.google.com/patent/US20120220206A1/en .

각 위치 x에서의 회전 상대속도(강체 운동학, 본 모델 정의):

$$
v(\mathbf{x},t)=\left\|\omega_p\hat z\times(\mathbf{x}-\mathbf c_p)-\omega_w\hat z\times(\mathbf{x}-\mathbf c_w)-\dot{\mathbf c}_w\right\|,\qquad \omega_i=\frac{2\pi n_i}{60}.
$$

v [m/s], ω [rad/s], n [rpm], 중심 c와 위치 x [m], head 이동속도 dcw/dt [m/s]. 부호는 회전방향. 반경 격자 사용 시 wafer가 회전하며 통과하는 pad 위치를 반영한 시간 평균 또는 시간적분을 사용한다. 근거: Ebara의 실제 전면 압력 및 국소 상대속도를 이용하는 모델 https://patents.google.com/patent/US7361076B2/en ; Tokyo Seimitsu/Kumamoto University의 압력 분포 적분 사례 https://doi.org/10.1149/2.0021511jss .

CMP 특정 head load sensor, 회전 encoder의 모델·교정 성적서 및 운전 중 실접촉압 절대 불확도: not found. Tekscan 공개 소개의 시각화 기능을 습식 회전 조건에서 검증된 정확도 수치로 해석하지 않는다.

### 1.3 유량계를 실제로 고르는 기준

Entegris, NT Integrated Flow Controller Model 6500, 데이터시트 p.2 및 사용자 설명서: https://www.entegris.com/content/dam/product-assets/ntintegratedflowcontrollersmodel6500/datasheet-nt-integrated-flow-controller-1867.pdf ; https://www.entegris.com/content/dam/product-assets/ntintegratedflowcontrollersmodel6500/userguide-nt-integrated-flow-controller-5422.pdf . 데이터시트 p.2는 이미지로도 확인했다. 아래 값은 해당 제품의 사양이며 CMP 레시피 자체의 안전 범위가 아니다.

| 항목 | 벤더 공시 조건/수치 |
|---|---|
| 유량 정확도 | 20–100% FS 구간 ±1% FS, 10–20% FS 구간 ±2.5% FS |
| 반복성 | 같은 두 구간에서 각각 ±0.5% FS, ±1% FS |
| 교정 유체 | 23°C DI water |
| 유량 응답시간 | 10→95% full scale 전환에서 3 s 미만(데이터시트); 설명서는 안정 구간에서 시험 |
| 낮은 유량 | 0–10% FS 정확도 미규정(설명서) |
| 유체 온도 범위 | 10–65°C(센서/컨트롤러 제품 사양) |

출처: 상기 데이터시트 및 설명서(설명서의 낮은 유량 조건은 검색 인덱스에 노출된 원문 참조). 제품별 실제 측정 범위 예에는 0–250 및 0–500 mL/min이 있다. https://www.entegris.com/shop/en/USD/products/fluid-management/process-monitoring/process-control/integrated-flow-controllers/NT-Integrated-Flow-Controllers-Model-6500/p/NTIntegratedFlowControllersModel6500?variant=6500T6F4D30LP7U3 .

[제안/환산 예] 500 mL/min FS의 경우, DI water 사양을 기준으로 150 mL/min(30% FS)에서 ±5 mL/min, 75 mL/min(15% FS)에서는 ±12.5 mL/min이다. 각각 설정 유량 대비 약 3.3%, 16.7%이다. 이는 사양 한계의 산술 환산이지 실제 slurry 표준불확도가 아니다. 60 s 공급 동안 일정 편차가 있었다고 가정하면 같은 수치의 mL 적산 편차가 생긴다. 따라서 slurry starvation을 검사하려고 유량을 낮출 때 센서의 정상 계측 영역도 함께 확인해야 한다. 센서의 응답시간 3 s를 pad/wafer 계면의 slurry 교체 시간상수로 사용하면 안 된다. 실제 slurry의 점도, 밀도, 온도 및 펌프 맥동을 포함한 교정 불확도는 not found.

[현장 사례] 위 Entegris 2004 백서 Fig.1은 오리피스 전후 차압 이용 방식을 소개하고 Fig.2는 filter 하류의 설치를 보여준다. 단순 계측 관계를 q=Cq√(P1−P2)로 쓸 수 있다(q [m³/s], P1,P2 [Pa], Cq [m³ s⁻¹ Pa⁻¹/²], 실제 센서 보정식의 상세 계수 not found). 이 압력은 공급 배관의 차압이며 wafer 접촉압 P와 별개다. 공급 계측 교정은 실제 slurry 채취 질량/밀도/시간의 독립 확인으로 보완하도록 제안한다. 근거: https://www.entegris.com/content/dam/shared-product-assets/sensing-and-control/whitepaper-entegris-flowmeters-and-flow-controllers-in-cmp-slurry-1632.pdf ; SEMI C96 https://store-us.semi.org/products/c09600-semi-c96-test-method-for-determining-density-of-chemical-mechanical-polish-cmp-slurries .

### 1.4 박막 두께의 실제 계측과 불확도

KLA Filmetrics F54-XY-200/300 제품 페이지는 spectral reflectance 방식의 자동 맵핑, 직교·극좌표·사용자 지정 점 및 이력 저장, 기준 표준을 소개한다. 기본 F54-XY 구성의 공개 측정 범위는 20 nm–50 µm, UV 구성 4 nm–35 µm, 재료 및 objective 의존 조건이다. 제품 설명에 맵 취득 속도는 최대 초당 2점으로 제시된다. 이 수치들은 해당 벤더의 소개이며 wafer CMP 제거량 불확도를 직접 의미하지 않는다. 출처(검색 인덱스 원문, 재열람 cache miss): https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f54-xy .

실사용 계측실 사례: Purdue Birck Nanotechnology Center, Richard Harlan, Filmetrics F54 장비 운영 페이지는 특정 구성의 accuracy를 1 nm와 0.2% 중 큰 값(재료 의존), precision 0.02 nm(1 µm SiO₂/Si의 100회 측정, 20일간 1σ 평균), stability 0.05 nm(20일간 일평균의 2σ)로 제시한다. 이 수치의 의미가 서로 다르다는 점을 참고한다. 발행연도 not found, 재열람 cache miss로 검색 인덱스 본문만 확인. https://purdue.atlassian.net/wiki/spaces/BNCWiki/pages/688160814/Filmetrics%2BF54 .

[제안] 예로 hpre=1,000 nm와 hpost=850 nm라면 위 accuracy 사양의 단순 계산은 각각 2 nm, 1.7 nm이고 두 오차가 최악 방향이면 차이의 사양 한계 합은 3.7 nm이다. 0.02 nm 반복성이 150 nm 제거량의 전체 불확도를 뜻하지 않는다. 동일 장비·좌표의 공통 오차가 상쇄될 수도 있으나 독립 검증 필요. 이는 가상 계산이며 실제 CMP 데이터의 uncertainty가 아니다.

$$
D_j=h_{pre,j}-h_{post,j}\ [nm],\qquad
u^2(D_j)=u^2(h_{pre,j})+u^2(h_{post,j})-2\,cov(h_{pre,j},h_{post,j}).
$$

u는 표준불확도[nm], cov는 공분산[nm²]. 실제 paired wafer의 계측기 calibration, optical stack 설정, 좌표 재등록 오차, 공정 자체 반복산포를 별도로 기록한다. 불확도 판정의 일반 근거: JCGM 106:2012 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; ISO/IEC 17025:2017 https://www.iso.org/standard/17025 .

## 2. (b) 표준의 범위와 현장 모델의 지배식

### 2.1 공식 표준에서 실제로 얻는 것은 제거계수보다 계측 계약

| 문서 / 발행 기관·연도 | 공개 초록에서 확인한 적용 대상 | TAKT에 반영할 항목 (제안) | URL |
|---|---|---|---|
| SEMI C96-1121 (2021) | CMP slurry density, bench metrology와 CoA 보고 온도/자릿수 | density, 온도, 밀도 측정법 | https://store-us.semi.org/products/c09600-semi-c96-test-method-for-determining-density-of-chemical-mechanical-polish-cmp-slurries |
| SEMI C98-1219 (2019) | CMP slurry 입도분포 PSD의 측정 결과 보고 가이드. 특정 기법 하나를 강제하지 않음 | PSD 방식, 분포 및 배치 CoA, 희석 조건 | https://store-us.semi.org/products/c09800-semi-c98-guide-for-chemical-mechanical-planarization-cmp-particle-size-distribution-psd-measurement-and-reporting-used-in-semiconductor-manufacturing |
| SEMI C99-1121 (2021) | slurry 및 post-CMP 화학액의 conductivity, probe 교정 및 온도 | conductivity, 온도, calibration id | https://store-us.semi.org/products/c09900-semi-c99-test-method-for-determining-conductivity-of-chemical-mechanical-polish-cmp-slurries-and-related-chemicals |
| SEMI C101-0621 (2021) | slurry 및 post-CMP 화학액 pH 측정/CoA 및 시료 준비 | pH, sample method, 온도, CoA | https://store-us.semi.org/products/c10000-semi-c101-test-method-for-determining-ph-of-chemical-mechanical-planarization-cmp-slurries-and-related-chemicals |
| SEMI E125-1225 (2025) | 장비 구성·가용 데이터의 self-description | sensor path, unit, 의미, 모듈 식별자 | https://store-us.semi.org/products/e12500-semi-e125-specification-for-equipment-self-description-eqsd |
| SEMI E134-1225 (2025) | event, exception, trace 등을 이름 붙인 data collection plan으로 취득 | 레시피 trace plan, event join, 시작/종료 | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management |
| SEMI E90/E157 및 관련 EDA 목록 | substrate tracking, module process tracking | wafer/platen/step 연결 | https://www.semi.org/en/products-services/standards/information_and_control |
| ISO/IEC 17025:2017 | 시험·교정기관의 역량, 공평성 및 일관성 | 교정 성적서, 시험 방법, 결과 추적성 | https://www.iso.org/standard/17025 |
| JCGM 106:2012 | 측정불확도를 고려한 적합성 판단 | 오차 허용치 및 decision rule 사전 명세 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| Global ACI-TECH-1-002 (G), 2026-06-26 | ISO/IEC 17025에 따른 decision rule 및 적합성 진술 가이드 | 사용 목적과 오판 위험 합의 | https://global-aci.org/en/global_aci-documents/?cat_id=5 |

과거 ILAC G8:09/2019의 역할도 공식 페이지에서 확인 가능하다: https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ . SEMI E134의 산업 구현 사례(PEER Group)는 trace/event/alarm별 계획을 설명한다. https://www.peergroup.com/definition-of-standard/semi-e134/ . 이것은 제품 설명이며 해당 CMP 장비가 반드시 그 모든 센서를 노출한다는 뜻은 아니다.

표준 전문은 구매 대상인 경우 공개 초록까지만 확인했다. 위 표의 데이터 구조는 제안이지 해당 표준의 필수 필드 목록을 전재한 것이 아니다. ISO/IEC, SEMI, ASTM, VDA/VDI, SAE에서 모든 CMP 재료의 Preston 계수, slurry starvation 함수, 보편적인 q50, 제거율 공차를 직접 규정하는 공개 문서: not found. 기존 조사에서 다룬 SEMI MF576/ASTM F576 박막 타원편광계 표준은 유지하되 본 보고서에서는 중복 검토하지 않았다. https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry .

### 2.2 실제 장비용 모델의 핵심: 기준 제거율, 압력 전달, 경험 보정

[현장 사례] Kunihiko Sakurai, Tetsuji Togawa, Yoshihiro Mochizuki, Akira Fukuda, Hirokuni Hiyama, Kazuto Hirokawa, Manabu Tsujimura, Ebara, 2008, US7361076B2, Method for estimating polishing profile or polishing amount, polishing method and polishing apparatus. Claim 1과 Fig.6–7은 설정 배면 압력으로부터 전면 압력을 계산하고 미리 얻은 연마계수 분포와 Preston 관계를 결합하는 방법이다. 연마 전후의 표면 형상을 비교해 계수를 구하는 절차가 별도 제시된다. https://patents.google.com/patent/US7361076B2/en .

[제안 P1] 단일 막, 정해진 레시피에 대하여:

$$
r_j=\chi K_c\,p_jv_j\,g_c(q,s),\qquad
p_j=G_{tool,j}(\mathbf P_{zone},P_{ring},s_{ring},s_{pad}).
$$

rj [m/s]는 양의 제거속도, χ [-]는 실제 연마 활성 상태, Kc [Pa⁻¹]는 레시피 c의 기준 조건에서 calibration wafer로 식별한 Preston 계수, pj [Pa]는 전면 유효 nominal 압력, vj [m/s]는 상대속도, q [mL/min]는 공급 유량, g [-]는 공급 응답 보정, s는 pad 상태 등이며 G는 교정 또는 계산한 pressure transfer 함수다. j는 공간 cell 또는 평균 모델의 단일 cell. 기준 유량·패드 상태에서 g=1로 정규화한다. Ebara 방식과 Applied Materials pad-depth 관련 출원의 실무적 구조를 반영한 제안이다. https://patents.google.com/patent/US7361076B2/en ; https://patents.google.com/patent/US20120009847A1/en .

[제안 P2] 독립 공간 압력 데이터가 없고 동일 장비의 한 레시피만 평가할 경우 reference-rate response model을 우선 비교한다.

$$
r=\chi r_{ref,c}\,g_P(P)\,g_V(v)\,g_Q(q,s),\qquad g_P(P_{ref})=g_V(v_{ref})=g_Q(q_{ref},s_{ref})=1.
$$

rref,c [m/s]는 별도 monitor wafer 측정 기준값. gP,gV,gQ는 무차원. 좁은 범위에서 gP=P/Pref, gV=v/vref이면 Preston과 일치한다. 실제 물리적 v를 산출할 수 없고 rpm response table만 있으면 gV(v) 대신 gn(n)으로 명명한다. 이는 특정 장비의 레시피 surrogate이지 SI 속도를 포함한 Preston 물성 검증이 아니다. 세 함수의 분리 가능성은 교차 sweep으로 검증해야 한다.

[현장 사례] Yen Chuang, Ming-Sen Chen (2006), TSMC, US20060116785A1 (등록 US7333875B2), Method of predicting CMP removal rate for CMP process in a CMP process tool. Table 1, Figs.5–7, Table 2의 Mirra dielectric 예에서 control wafer로 얻은 기준 MRR에 경험적 전환 인자를 적용한다. 한 번에 한 변수씩 바꾸어 응답을 구하고 곱을 구성하는 방법이다. https://patents.google.com/patent/US20060116785A1/en .

이를 우리 엔진의 단위 일관된 표기(원문 수치식의 전사 아님)로 표현하면:

$$
F(P,q,n)=f_P(P)f_Q(q)f_n(n),\quad C_{A\rightarrow B}=\frac{F(P_B,q_B,n_B)}{F(P_A,q_A,n_A)},\quad \widehat{MRR}_B=MRR_A C_{A\rightarrow B}.
$$

f는 각 변수에 대한 상대응답 함수(무차원으로 정규화), C [-], MRR_A/B [nm/min]. 이 방법은 비슷한 물성을 가진 film 간 공정 전환에 적용하는 사례이며 특허의 원문 수식에는 지수부 괄호의 텍스트 변환 모호성이 있어 수치 계수를 이식하지 않는다. 원문 Fig.5–7과 식 (1)을 함께 확인해야 한다. 독립 예측 오차의 raw 실측표는 not found. 이 사례를 실제 현행 TSMC 양산 알고리즘이라고 단정하지 않는다.

### 2.3 포화: 현장 데이터에서는 pad-dependent table이 첫 후보

[제안] 공급 부족 구간에서 증가하고 이후 평탄해지는 경우 다음 후보 중 교정 자료와 held-out 결과로 선택한다.

$$
g_Q(q,s)=\frac{f(q;s)}{f(q_{ref};s_{ref})},\qquad
f(q;s)=\frac{q}{q+q_{50}(s)}.
$$

q, qref, q50 [mL/min], f [-], s는 소모품 상태. q50은 점근 제거율의 절반에 해당하는 **경험적 유량**이다. baseline normalization 때문에 q50이 기준유량의 절반이라는 뜻이 아니다. 신선 공급 이용률이 미계측이면 q50은 nominal 공급에 대한 apparent 계수다.

데이터가 적고 관측 plateau가 뚜렷할 때에는 다음 단순 모델을 먼저 평가한다.

$$
f(q;s)=\min(q/q_s(s),1),\quad q_s>0.
$$

또는 각 pad 상태에서 측정한 q_i와 r_i를 구간선형 보간한다.

$$
R(q;s)=R_i(s)+\frac{q-q_i}{q_{i+1}-q_i}[R_{i+1}(s)-R_i(s)],\quad q_i\le q\le q_{i+1}.
$$

R [nm/min]. 같은 P,v,막 및 소모품 상태를 전제하며 외삽 금지. 보간표를 gQ로 쓸 때에는 R(qref;sref)로 나눈다. 포화식은 보편 법칙이 아니라 후보이며 실제 q=0에서의 잔류 slurry·화학 제거를 증명하지 않는다. q50의 별도 독립 측정 범위 및 q50–pad 깊이 관계의 보편적 식은 not found. 근거: Menk et al. (2012), Applied Materials의 groove depth–flow–oxide removal 사례 https://patents.google.com/patent/US20120009847A1/en ; Borucki et al. (2012), Araca 공급 방식 sweep https://patents.google.com/patent/US20120220206A1/en .

[조건부] 위 분리형 모델을 모든 P와 v에 적용할 수는 없다. TSMC의 출원 자체가 하중과 속도에도 비선형 경험 응답을 사용한다. Rohm and Haas의 산업 발표 또한 conditioning 강도와 slurry에 따라 압력/속도 응답이 달라지고 일부 속도에서 최대 제거율 이후 감소를 논의한다. 따라서 monotone q 모델은 실제 q sweep에서 성립할 때만 선택한다. https://patents.google.com/patent/US20060116785A1/en ; A. Scott Lawing (2004), Pad Conditioning Effects in Chemical Mechanical Polishing, NCCAVS CMPUG, 2004-05-05, https://nccavs-usergroups.avs.org/wp-content/uploads/CMPUG2004/CMPUG_05_2004_Lawing.pdf .

### 2.4 wafer당 두께·재료 제거 및 slurry 비용

[정의/제안] 한 물리 step k의 실제 시간 Δt [s]에 대해 (r 단위 m/s):

$$
\delta h_{j,k}=\min(h_{j,k},\max(0,r_{j,k}\Delta t)),\qquad h_{j,k+1}=h_{j,k}-\delta h_{j,k}.
$$

$$
D_j=10^9(h_{j,0}-h_{j,end})\ [nm],\quad \overline D=\sum_j w_jD_j,\quad MRR=\frac{60\overline D}{T_{polish}}\ [nm/min].
$$

wj [-]는 동일 측정 규약 또는 면적 가중치, 합 1. Tpolish [s]는 접촉·연마 시간. 실제 막의 제거체적은 ∑Ajδhj [m³], 질량은 밀도 ρf [kg/m³]와 곱한다. 층을 다 제거하면 step을 분할해 다음 막으로 전환하거나 다음 막 coefficient not found인 경우 모델 범위 초과로 기록한다. 근거: Ebara의 polishing amount와 rate 계산 https://patents.google.com/patent/US7361076B2/en ; Kukita 등의 실측 MRR 정의 https://patents.google.com/patent/US20210261820A1/en .

$$
B_{disp}=\sum_k q_{actual,k}\Delta t_k/60\ [mL/wafer],\quad B_{pol}=\sum_k\chi_k q_{actual,k}\Delta t_k/60.
$$

qactual [mL/min]. Bdisp는 해당 wafer에 귀속된 공급량, Bpol은 접촉 중 공급량. 시작/정지 transient는 실측 시계열의 적분을 사용한다. 혼합 스키드의 원액 및 물의 유량을 독립 계측하면 Bconc, Bwater를 각각 적분하며 비용은 원액·첨가제·물의 구매 단가와 배부 기준에 따라 산정한다. 원액 기준과 희석 완성액 기준의 L/wafer를 혼용하지 않는다. 별도의 prime/run-off/공용 공급은 설비 장부에 저장 후 명시적 배부. 슬러리의 유효 접촉 분율을 공급비용에 곱하여 실제 구매량을 낮추지 않는다. 근거: Entegris POU 공급 계측 https://www.entegris.com/content/dam/shared-product-assets/sensing-and-control/whitepaper-entegris-flowmeters-and-flow-controllers-in-cmp-slurry-1632.pdf ; Araca의 1:1 희석 시험 https://patents.google.com/patent/US20120220206A1/en . 공용량 배부 정책은 우리 제안이다.

## 3. (c) 실제 공개 수치·계수·운전 영역

### 3.1 Applied Materials: pad groove depth에 따라 포화 위치가 바뀌는 사례

Gregory E. Menk, Stan D. Tsai, Sang J. Cho, Sivakumar Dhandapani (2012), Applied Materials, US20120009847A1, Closed-loop control of CMP slurry flow. 공개 특허출원이며 페이지에 abandoned 상태로 표시된다. Fig.6 및 그 설명에 다음 근사값이 명시되어 있다. https://patents.google.com/patent/US20120009847A1/en .

| 공급 q [mL/min] | 홈 깊이 30 mil, oxide MRR [nm/min] | 홈 깊이 40 mil, oxide MRR [nm/min] |
|---:|---:|---:|
| 100 | 약 120 | not found (본문 수치) |
| 200 | 약 175 | 약 140 |
| 300 | 약 180 | 약 160 |
| 400 | not found (본문 수치) | 약 175 |

단위 변환: 1 Å=0.1 nm, 1 mil=25.4 µm. 30 mil=762 µm, 40 mil=1,016 µm. 이 표는 Fig.6을 설명하는 특허 본문의 근사 Å/min을 nm/min으로 환산했다. 출처: 위 URL, Fig.6 설명.

[계산/해석] 30 mil에서는 100→200 mL/min에서 기울기 약 0.55 (nm/min)/(mL/min), 200→300에서는 0.05로 감소한다. 40 mil에서는 200→300에서 0.20, 300→400에서 0.15이다. 같은 약 175 nm/min을 얻기 위한 공급량이 이 예에서 200 대 400 mL/min으로 달라진다. 60 s 동안 그 유량을 공급한다는 가상의 비교에서는 200 대 400 mL/wafer이다. 이는 실측 wafer당 총 소비량이 아니라 본문 MRR과 유량에 대한 단위 계산이다. 데이터가 pad wear에 따른 qtable(s)를 지지하지만 다른 recipe에서도 같다는 증거는 아니다.

특허는 groove depth 측정과 경험적 look-up table로 유량을 갱신하는 폐루프 방식을 설명한다. 시험의 P,V, slurry formulation, wafer별 raw, 반복수, 기기 불확도: not found. 따라서 이 자료로 SI Kp 또는 고유 q50을 식별하지 않는다. 40 mil에서 plateau 자체가 확인되지 않은 범위를 억지로 포화 적합하지 않는다. https://patents.google.com/patent/US20120009847A1/en .

### 3.2 Araca: nominal pressure·회전·유량·시간이 모두 공개된 공급 방식 시험

Leonard John Borucki, Yasa Adi Sampurno, Ara Philipossian (2012), Araca, US20120220206A1 (등록 US8845395B2), Method and device for the injection of CMP slurry, Practice Examples 1–3, 4–6 및 Comparative Experiments 1–3, 7–9. https://patents.google.com/patent/US20120220206A1/en .

공개 조건: APD-800, 200 mm TEOS SiO₂, 3.3 psi, platen/head 30/31 rpm, 60 s, SS25 fumed silica slurry DI water 1:1 희석, ex situ conditioning, Dow IC-1000 pad 및 3M A2810 disk. 신규 패드의 conditioning 및 dummy wafer를 통한 COF 안정화 후 flow 조건마다 두 rate wafer를 연마하고 reflectometer 지름 방향 스캔으로 평균 제거율을 구했다. 그룹 4–6은 groove-2 pad와 다중 inlet의 조합으로 바뀐다. 정확한 raw 좌표와 uncertainty는 없다. (특허 본문에 groove 명칭이 k-groove/groove-1로 나타나므로 그룹 1은 실시예 번호와 자산 식별을 함께 보관할 것.)

| q [mL/min] | injector 1–3 [nm/min] | center 비교 1–3 [nm/min] | injector 4–6 [nm/min] | center 비교 7–9 [nm/min] |
|---:|---:|---:|---:|---:|
| 100 | 155.1 | 117.0 | 123.6 | 111.9 |
| 150 | 161.3 | 131.9 | 131.8 | 116.8 |
| 200 | 165.5 | 135.7 | 133.8 | 121.3 |

출처: 위 특허 각 실시예 본문; Å/min을 nm/min으로 환산. 수치는 그룹 평균이지 wafer 2개의 독립 관측 행이 아니다. 원문에 표가 아니라 실시예 문장으로 수록되어 있다.

[계산] 그룹 1의 200 mL/min 기준 Rref=165.5 nm/min일 때 gQ(100)=0.9372, gQ(150)=0.9746, gQ(200)=1. 같은 center 비교의 기준 Rref=135.7에서 각각 0.8622, 0.9720, 1. 동일 100 mL/min에서 injector1의 MRR은 center1의 약 1.326배이다. 100–200 mL/min만으로 q=0 응답이나 plateau의 위치를 검증하지 못한다. 특히 원문의 물을 사용한 장치 예비시험 범위(50–300 mL/min 및 10–80 rpm)를 oxide 제거 검증 범위로 확대할 수 없다. 출처: https://patents.google.com/patent/US20120220206A1/en .

[제안] 이 자료는 정적 평균 제거율 LUT의 초기 회귀·보간 시험에 가장 유용하다. 그러나 실제 상대속도 계산에 필요한 축 중심 및 sweep 이력, 압력 분포, 측정 uncertainty not found. 따라서 독립적으로 측정된 Kp[Pa⁻¹]가 아니라 recipe MRR 및 gQ를 등록한다. 1 min 동안 공급량은 100/150/200 mL라는 명목 계산이며 프라임·배관 잔류·기타 실제 총 소비량 실측은 not found.

### 3.3 TSMC Mirra: 실무적인 보정 범위와 레시피 전환

Yen Chuang, Ming-Sen Chen (2006), TSMC, US20060116785A1, Table 1–2 및 Fig.5–7. https://patents.google.com/patent/US20060116785A1/en .

| 공개 recipe 예 | platen rpm | nominal pressure [psi] | slurry [mL/min] | ILD 기준 전환인자 |
|---|---:|---:|---:|---:|
| ILD | 63 | 4 | 150 | 1 (정의) |
| STI | 63 | 4.2 | 200 | 1.12 |
| IMD | 108 | 4.6 | 100 | 1.41 |

원문 서술의 단일변수 sweep: P=3–6 psi(n=63 rpm, q=150 mL/min), q=50–250 mL/min(P=4.2 psi, n=63 rpm), platen=30–130 rpm(P=4.2 psi, q=150 mL/min). Claim 13은 전환용 값 범위를 약 3.5–5.5 psi, 80–200 mL/min, 40–130 rpm으로 표현한다. 이 둘은 실험한 축의 범위와 청구항의 값 범위이며 동일한 교차 실험 운전 포락선은 아니다. 기준 MRR 및 전환 뒤 실측 오차의 완전한 원시표 not found. 출처: 위 URL, Results of Transferring CMP Processes in a Rotary CMP Process Tool, Table 1–2, Claim 13.

[현장과 연구의 차이] 특허는 daily/semi-daily 또는 wafer 수 기준 monitor sequence 및 해당 결과를 사용한 전환을 제시한다. 장비별 monitor wafer를 다시 측정하여 계수 drift에 대응하는 방식과, 일정 Kp를 공장 전체에 전이하는 모델은 구분해야 한다. 특허에 기재된 생산성 효과의 정량적 독립 검증 not found. https://patents.google.com/patent/US20060116785A1/en .

### 3.4 슬러리·컨디셔닝이 달라지면 계수는 바뀐다

Kukita, Tomomi; Iwano, Tomohiro; Matsumoto, Takaaki; Hasegawa, Tomoyasu (2021), Showa Denko Materials(현재 Resonac 명의), US20210261820A1, Table 1 / CMP Evaluation. https://patents.google.com/patent/US20210261820A1/en .

공개 비교는 Applied Materials MIRRA, blanket CVD oxide 2 µm, IC1010, pressure 13 kPa(원문 병기 2.0 psi, 두 수치는 반올림 차이 있음), wafer/platen 93/87 rpm, 200 mL/min, 60 s, abrasive content 0.1 mass%에서 실시했다. 연마 후 세정·건조하고 Filmetrics F80으로 전후 두께 차이를 측정한다. Table 1의 Examples 1–5의 MRR은 각각 450, 401, 410, 457, 388 nm/min이다. 비교 실시예의 MRR은 표에 비어 있다. wafer 직경, 축간 거리, raw map, 계측불확도, 반복수 not found(해당 CMP Evaluation의 공개 범위). 따라서 388–457 nm/min을 이 recipe family의 사례 범위로 보관할 수 있으나 Kp 범위로 바꾸거나 Araca의 수치와 직접 우열 비교할 수 없다. 출처: 위 URL.

A. Scott Lawing (2004), Rohm and Haas Electronic Materials CMP Technologies, NCCAVS CMPUG 발표, Pad Conditioning Effects in Chemical Mechanical Polishing, 슬라이드 'Polish Rate, Slurry and Conditioning / Steady-State Polishing with 100% In Situ Conditioning'. https://nccavs-usergroups.avs.org/wp-content/uploads/CMPUG2004/CMPUG_05_2004_Lawing.pdf . 압력–제거율 그래프(V=30 m/min=0.5 m/s), 속도–제거율 그래프(DF=6 psi)는 conditioning 강도 및 fumed/colloidal slurry의 영향을 비교한다. 낮은 강도의 conditioner와 fumed slurry에서 속도 증가에 따른 비선형/최대값 사례를 제시한다.

[잠정 그래프 환산, 낮은 신뢰도] 해당 발표의 공개 그림 추출 결과에서 P≈6 psi, V=30 m/min의 여러 계열 제거율은 약 135–190 nm/min으로 읽힌다. 이 점들을 단순 Preston으로 환산하면:

$$
K_{app}=\frac{MRR\cdot10^{-9}/60}{P\,v}\ [Pa^{-1}],\quad P=6(6894.76)\ Pa,\ v=0.5\ m/s.
$$

Kapp≈1.09×10⁻¹³–1.53×10⁻¹³ Pa⁻¹. 이 범위는 해당 그래프의 근사 ordinate를 이용한 **본 보고서의 추정**, 동일 압력/속도에서의 조건별 apparent 계수이며 벤더가 독립 측정하여 발표한 Kp 범위가 아니다. PDF 스크린샷 요청은 cache miss로 실패하여 그래프 수치의 픽셀 대조는 하지 못했다. 원시표, 상세 recipe, 계측 uncertainty not found. 정량 승인 자료로 채택하지 않고 재확인 대기 상태로 둔다. https://nccavs-usergroups.avs.org/wp-content/uploads/CMPUG2004/CMPUG_05_2004_Lawing.pdf .

추가 vendor 반례: Entegris (2021–2022), Silicon Carbide (SiC) Slurries, 데이터시트 p.2, https://www.entegris.com/content/dam/product-assets/siliconcarbidesicslurries/datasheet-siliconcarbidesicslurries-A4.pdf . Si-face batch 1.5–2.5 µm/h, single-wafer 8–10 µm/h, poly SiC 2–5 µm/h라는 벤더 제시 범위가 있다(각각 약 25–41.7, 133–166.7, 33.3–83.3 nm/min). 성능 그래프의 압력×속도 축은 arbitrary units이므로 SI Kp는 not found. 이 데이터는 SiC 기판 연마용이며 oxide film 모델의 계수로 사용하지 않는다. PDF 그림 스크린샷은 cache miss였으므로 표 텍스트 및 축 설명까지만 확인했다.

### 3.5 운전 포락선의 판정: 알려진 범위와 보편 범위를 구별

| 조합 | 공개 자료로 주장할 수 있는 범위 | 넘어가면 |
|---|---|---|
| Araca 그룹 1 | 동일 장비/재료/소모품, 3.3 psi, 30/31 rpm, 60 s의 q=100/150/200 mL/min 사례 | 새로운 P,V, q<100 또는 >200, 다른 pad/공급 방식, transient는 물리 검증 not found |
| Applied Materials groove case | 30/40 mil의 명시된 각 q점에서 oxide rate 근사 비교 | 미공개 P,V, pad 조합에서 SI Kp로 전이 금지 |
| TSMC Mirra | 각 축의 단일 변수 sweep 및 위 세 레시피의 전환 인자 | 전 범위 Cartesian product, 다른 막, 다른 설비, 상호작용은 별도 검증 |
| Lawing | 발표의 conditioning별 P,v 경향과 잠정 환산 | 원표 없는 Kp 숫자 정량 승인 금지 |
| Resonac | 13 kPa 병기 조건, 93/87 rpm, q=200, 60 s의 다섯 slurry 사례 | pressure/flow sweep 없음; 혼합비 및 제품 전이 금지 |

출처는 각 행의 §3.1–3.4와 동일: https://patents.google.com/patent/US20120220206A1/en ; https://patents.google.com/patent/US20120009847A1/en ; https://patents.google.com/patent/US20060116785A1/en ; https://nccavs-usergroups.avs.org/wp-content/uploads/CMPUG2004/CMPUG_05_2004_Lawing.pdf ; https://patents.google.com/patent/US20210261820A1/en .

[제안] 운전 포락선은 독립적으로 승인된 레시피별 영역, 계측 가능 영역, 모델 검증 영역의 교집합으로 둔다. clamp하여 그럴듯한 값을 반환해 검증 영역을 확대하지 않는다. 교차 실험이 없으면 단일 축 데이터로 다변수 전체 영역을 자동 승인하지 않는다. 제품 도달 막이 바뀌거나 pad/disk 교체, ring wear, dilution/CoA 변경, endpoint 모드 변경, sensor invalid 등의 경우 coefficient revision을 재확인한다.

독립적 SI Preston 계수의 직접 측정 범위, 독립적인 slurry starvation의 q50 및 응답시간상수, pressure×flow×velocity 교차 운전 영역 전체에 대한 산업 공개 표준: not found. 위의 근사 Kapp, 상대응답, MRR 사례를 이를 대신하는 보편 물성으로 사용하지 않는다.

## 4. (d) 공개 두께 맵, load/flow sweep, 계측 불확도의 증거 감사

### 4.1 가장 가까운 산업체 공간 검증 자료: Tokyo Seimitsu

Takashi Fujita (Tokyo Seimitsu Co., Ltd.), Junji Watanabe (Kumamoto University), 2015, Pressure Distribution Control on Surface Conformable Polishing in Chemical Mechanical Planarization, ECS Journal of Solid State Science and Technology 4(11), P5008–P5015, DOI https://doi.org/10.1149/2.0021511jss . 공개 본문: https://pdfs.semanticscholar.org/912e/f5c1fc5cb5806e80c74b6d327fd571720ce0.pdf .

벤더와 대학의 공동 연구이지만 목적이 새 장비 구조의 실제 제거 프로파일 확인이므로 이 관점의 산업 사례로 채택했다. triple layer pad와 base plate curvature를 이용한다. Table II (P5013) 공개 조건: 200 mm thermal oxide, Sumitomo SP2000, pad rotation 0.75 s⁻¹=45 rpm, wafer rotation 0.5 s⁻¹=30 rpm, nominal pressure 28 kPa(4 psi 병기), Fujibo nonwoven impregnated polyurethane pad 1.27 mm, SS25 fumed silica 1:1 diluted, q=1 L/min, 연마 150 s. Asahi Diamond Industrial #100 diamond conditioning retaining ring. 출처: 위 원문 Table II. 따라서 일정 공급 가정의 명목 접촉 중 부피는 2.5 L/wafer이며 직접 적산 실측값은 아니다.

| 원문 위치 | 실제로 제공하는 정보 | 사용할 수 없는 정보 |
|---|---|---|
| Fig.12 및 Eq.1–4, P5012 | pad 압력 band를 wafer 반경별 유효 압력으로 적분하는 방법 | raw SI wafer contact pressure 시계열 |
| Fig.13–14, P5012–P5013 | 0/400 µm convex base plate의 형상, 압력 분포 및 histogram | 재현 가능한 모든 원시 pixel 배열 |
| Fig.15, P5013 | 반경별 정규화 pressure integration, 두 상태의 1σ 비균일도 | 절대 동적 접촉압 |
| Fig.16 및 측정 위치 그림, P5013 | 49개 측정점, 5 mm edge exclusion, 반경별 제거편차(%) | 원시 전후 두께[nm]와 좌표별 absolute removal CSV |
| Eq.7–8, Fig.17, P5014 | pressure integration과 제거량 비균일도의 관계 | 완전한 pressure×flow 교차 실험 |
| Table II, P5013 | 위 레시피 조건 | wafer별 실제 유량 로그, thickness instrument uncertainty |

원문 위치: https://pdfs.semanticscholar.org/912e/f5c1fc5cb5806e80c74b6d327fd571720ce0.pdf (인쇄 P5013은 PDF 6번째 페이지; P5014는 7번째 페이지). PDF의 스크린샷 재확인은 두 페이지 모두 cache miss였고 본문·표·그림 추출 정보로 확인했다. 계측기 절대 불확도와 paired raw map은 not found.

[확립/해당 사례의 정의] 원문 식 (3), (7), (8):

$$
P_k=\sum_i p_i\frac{\delta_{i,k}}{\pi},\qquad
\overline R=\frac1n\sum_k R_k,\qquad
RNU=\frac{\sqrt{\frac1n\sum_k(R_k-\overline R)^2}}{\overline R}.
$$

pi는 pad pressure band의 평균압력 [Pa 또는 원문 정규화 단위], δi,k [rad]는 wafer 반경 k에 대한 해당 band의 각도 가중 구성요소, Pk는 반경별 적분 유효압력(입력 압력과 같은 단위), Rk는 실제 제거량(같은 두께 단위), n은 포함점 수. RNU는 무차원이며 100RNU가 %. 분모는 n이지 n−1이 아니다. 이 논문 규약을 재현할 때 일반 조사의 표본 표준편차 기반 WIWNU와 혼합하지 않는다. Fig.16에서 400 µm convex의 제거량 비균일도 10.79%, 0 µm convex 2.27%로 표기된다(그림 추출 기준). 원문 Fig.17은 해당 장비 조건의 압력 비균일도와 제거 비균일도 간 상관계수 0.99 및 회귀식 Y=0.8937X+2.2277을 제시한다(X,Y는 그림 규약의 signed non-uniformity [%], 통상 음이 아닌 RNU 정의와 구분). 이 회귀식은 네 조건의 사례적 관계이며 다른 polishing head의 전이 계수가 아니다. 출처: https://doi.org/10.1149/2.0021511jss ; 상기 원문 Fig.15–17.

이 자료의 장점은 독립 압력 관측 및 실제 두께 제거 프로파일의 연결이다. 단점은 q가 고정되어 있으며 압력의 **공간분포 변경**을 시험했지 nominal load×slurry flow factorial을 측정한 것이 아니라는 점이다. 2D raw map이나 절대 두께 오차 검증에는 채택할 수 없다.

### 4.2 추가 현장 자료의 위치와 증거 한계

| 자료·발행 주체·연도 | 그림/표의 위치 | 데이터 종류 및 결손 | URL |
|---|---|---|---|
| Menk et al., Applied Materials, 2012 | Fig.6 및 설명 | pad 홈별 q–oxide MRR, 평균 근사 수치; P sweep, 2D map, 계측 불확도 not found | https://patents.google.com/patent/US20120009847A1/en |
| Borucki et al., Araca, 2012 | Practice Examples 1–6, Comparative Experiments 1–3 및 7–9 | reflectometer diameter scans 평균, q sweep; raw scans, paired maps 및 uncertainty not found | https://patents.google.com/patent/US20120220206A1/en |
| Chuang & Chen, TSMC, 2006 | Table 1–2, Fig.5–7 | load, flow, platen speed를 각각 sweep한 상관식; 교차 sweep raw wafer maps 및 uncertainty not found | https://patents.google.com/patent/US20060116785A1/en |
| Lin, Wang, Rao, Lu, See, GlobalFoundries, 2016, US9242338B2 | Fig.2, Fig.4 | ring life에 따른 edge drift, ring pressure 기준 +1/+2 단위의 정규화 blanket removal profile; 절대 pressure 및 절대 nm 원표/flow sweep/uncertainty not found | https://patents.google.com/patent/US9242338B2/en |
| Sakurai et al., Ebara, 2008 | Fig.6–7, Claim 1 | 실측 전후 형상과 pressure transfer를 사용해 계수 식별하는 절차; 수치 raw map not found | https://patents.google.com/patent/US7361076B2/en |
| Kukita et al., Showa Denko, 2021 | CMP Evaluation, Table 1 | slurry 조성별 평균 MRR, F80 명시; load/flow sweep 및 map not found | https://patents.google.com/patent/US20210261820A1/en |
| Tekscan, 제품 응용 문서, 연도 미표기 | Wafer Polishing Evaluation 페이지의 2D/3D 압력 예 | 압력 맵 장비 응용 이미지; 제거 두께 맵이 아니며 정량 불확도 not found | https://www.tekscan.com/applications/wafer-polishing-evaluation |

**종합 판정: nominal load와 slurry flow의 교차 sweep, wafer_id별 전후 동일 좌표의 2차원 absolute thickness map, 실제 입력 이력 및 해당 실험의 계측기 불확도를 동시에 제공하는 공개 산업 데이터셋은 not found.** 위 자료의 일부를 결합해 가짜 교차 실험을 만들지 않는다. 기존 일반 조사에서 사용한 연구용 데이터와 이번 벤더 자료의 측정 정의가 일치할 때만 비교한다. 광학 mapper가 실제로 존재한다는 사실로 위 실시예의 raw map·계측 uncertainty를 복원할 수 없다.

### 4.3 현장에 요청할 최소 원자료 형식

[제안] 다음 항목을 EDA와 계측실 export에서 연결한다. 근거: SEMI E125/E134의 공개 범위 https://store-us.semi.org/products/e12500-semi-e125-specification-for-equipment-self-description-eqsd ; https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; KLA mapper의 위치/이력 기능 https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f54-xy .

| 테이블 | primary key 및 필수 필드 |
|---|---|
| wafer_run | run_id, wafer_id, lot_id, tool/head/platen, recipe revision, film stack, pad/ring/disk ids, CoA id |
| trace | run_id, timestamp_s, contact state, zone P set/actual, F actual if available, platen/head rpm actual, center/sweep, slurry q set/actual, nozzle id, endpoint/alarm |
| pad_state | asset_id, event time, groove depth and method, accumulated polish time, conditioning settings, break-in |
| slurry_batch | slurry_id, lot, dilution basis, density, PSD method, pH, conductivity, temperature, CoA link |
| thickness_points | wafer_id, stage=pre/post, x_mm, y_mm, notch registration, h_nm, method, optical model, edge mask, instrument id |
| measurement | instrument id, calibration date, range, unit, standard uncertainty, covariance group, standard/reference id, raw file hash |
| validation | run_id, model/parameter version, fit/holdout role, frozen prediction, uncertainty model, decision-rule id |

좌표 맵의 이미지와 수치 배열은 별도 저장한다. 센서가 노출되지 않는 입력은 null/NOT_MEASURED이지 0이나 setpoint 복사본이 아니다. 위 필드명은 표준의 공식 명명 규칙이 아니라 우리 엔진 계약이다.

## 5. 독립 계수 교정 및 현장과 학술 접근의 차이

### 5.1 독립 측정과 추정 계수를 구별한다

[제안] 교정 순서: (1) 실제 force 및 pressure transfer, rpm·offset, q·온도, 박막 계측기의 추적성을 먼저 확립; (2) 특정 film/pad/conditioning/slurry lot에서 기준 wafer를 연마해 rref 또는 K를 식별; (3) 서로 다른 q를 별도 wafer로 sweep하여 gQ; (4) 별도 P,V sweep 및 교차 조건으로 separability 검사; (5) pad depth 및 ring의 상태 변화에 대한 교정; (6) 모델 동결 후 새 wafer·다른 날짜의 검증. 실제 실험 수준과 반복 수는 허가받은 레시피와 사전 표본수 설계로 확정한다. 이 순서는 Araca dummy stabilization과 실험, TSMC monitor sequence, Ebara coefficient identification을 결합한 설계다. https://patents.google.com/patent/US20120220206A1/en ; https://patents.google.com/patent/US20060116785A1/en ; https://patents.google.com/patent/US7361076B2/en .

기준 공급 조건에서 검증된 정적 Preston 후보의 별도 calibration wafer i에 대해:

$$
X_i=\int p_i(t)v_i(t)\,dt,\qquad \widehat K=\frac{\sum_i w_iX_iD_i}{\sum_i w_iX_i^2}.
$$

Xi [Pa·m], Di [m], wi는 미리 정한 비음수 가중치(동일 가중 또는 두께 관측의 역분산), K [Pa⁻¹]. 이는 영절편 최소제곱의 계산 결과이며 독립 holdout이 아니고 고유 물성 직접 측정도 아니다. 압력 전달 보정 G와 K를 동일 제거량만으로 동시에 맞추면 두 효과를 분리하지 못할 수 있다. q table도 동일한 P,V 및 recipe 하에서 얻어야 한다. 충분한 유량 쪽 표본이 없다면 q50 및 점근 K를 함께 식별했다는 주장 금지.

분리형 P2의 상호작용 여부는 교차 실험에서 다음 잔차로 검사하도록 제안한다.

$$
e_{PQ}(P_i,q_j)=R_{obs}(P_i,q_j)-R_{ref}g_P(P_i)g_Q(q_j)
$$

Robs, Rref 및 ePQ [nm/min]. 속도·pad 조건은 고정. 단일 축 실험으로 얻은 함수와 완전히 별도로 이 교차 cell들을 검증한다. 유량이 낮을 때 압력 응답의 기울기가 변하면 interaction table 또는 별도의 regime로 승격한다. 원문 TSMC의 단일 변수 곱 방법을 검증 가능한 형태로 제한한 제안이다. https://patents.google.com/patent/US20060116785A1/en .

### 5.2 산업의 관심사와 연구의 관심사를 섞지 않는 규칙

| 주제 | 공개 현장 사례가 강조하는 것 | 연구용 compact model이 추가 입증해야 할 것 |
|---|---|---|
| 제거율 | monitor wafer 및 레시피 전환 인자 | 독립 물리 계측, 미사용 조건의 absolute nm 오차 |
| 유량 절감 | pad groove와 공급 방식별 경험표 | 실제 적산 mL 및 부족/충분 공급의 적용 범위 |
| 균일도 | ring/zone 압력 조정 및 endpoint/profile 제어 | 동일 위치의 pre/post map, 압력 전달식 및 공간 오차 |
| 슬러리 품질 | CoA 및 POU 물성·공급계측 | 독립 물성 변화가 제거 반응에 미치는 영향, 불확도 |
| 빠른 보정 | 기준 wafer 재계측 및 룩업 | 버전 동결·검증 분리·재교정 후 새 holdout |

근거: TSMC https://patents.google.com/patent/US20060116785A1/en ; Applied Materials https://patents.google.com/patent/US20120009847A1/en ; GlobalFoundries https://patents.google.com/patent/US9242338B2/en ; Ebara https://patents.google.com/patent/US7361076B2/en ; SEMI C98 https://store-us.semi.org/products/c09800-semi-c98-guide-for-chemical-mechanical-planarization-cmp-particle-size-distribution-psd-measurement-and-reporting-used-in-semiconductor-manufacturing . 이는 현장 자료의 사례와 우리의 검증 요구를 비교한 것이지 산업 전체를 대상으로 조사한 보급률 통계가 아니다. 업체별 실제 적용률·절대 오차·비용 절감률 not found.

## 6. (e) Held-out 검증: 무엇을 입력하고 어떤 단위로 사전 판정하는가

### 6.1 H-P1 — 공개 실시예로 보간 코드 확인(회고적, blind 아님)

Araca Practice Examples 1–3의 q=100,200 mL/min 평균값을 calibration table의 양 끝으로 사용하고, q=150 행을 계산 예에서 제외한다. 위에서 이미 전체 수치를 읽었으므로 이 시험은 진정한 blind validation이 아니라 계산 재현 예시다. 근거: https://patents.google.com/patent/US20120220206A1/en .

입력 이력: 200 mm TEOS oxide, APD-800, 3.3 psi, platen/head 30/31 rpm, SS25 1:1 dilution, 해당 그룹 injector/pad, contact_on=1, q=150 mL/min, t=0–60 s. 실제 ramp와 priming 로그 not found; nominal 일정값 가정이다.

$$
\widehat{MRR}(150)=155.1+(165.5-155.1)\frac{150-100}{200-100}=160.3\ nm/min.
$$

60 s에서 Dhat=160.3 nm, Bhat=150 mL(polish only). 보고된 MRR=161.3 nm/min이므로 평균 제거량 proxy의 signed error eD=−1.0 nm, eMRR=−1.0 nm/min이다. 실제 Bobs 및 Ue not found. n=2 wafer 평균값의 uncertainty나 합격 기준을 알지 못하므로 이 작은 오차로 물리 검증 합격을 선언하지 않는다. 동일 방법을 center mode에 적용하면 126.35 nm/min, 보고값 131.9 nm/min, 오차 −5.55 nm/min이다. 이는 평균값 보간의 산술 비교이며 압력·속도 변화 예측의 검증이 아니다.

### 6.2 H-P2 — 새 wafer, 미공개 결과, 일정 공급과 이력 변경 비교

[제안] 동일 Araca recipe 및 설비 안전 승인, 신규 독립 wafer, 재교정 및 별도 결과 보관을 전제로 다음 시험을 사전등록한다. 공개 표를 실험 범위 선택의 참고로만 사용한다. https://patents.google.com/patent/US20120220206A1/en .

A군은 q=175 mL/min에서 60 s, B군은 두 구간의 flow를 바꾼다. C군은 B군과 같은 총량의 일정 유량 비교. P, n 및 공급 장치/패드 상태는 동일하게 고정한다. 각 군의 실제 trace는 독립적으로 수집하고 서로 다른 wafer를 사용한다.

| 군 | nominal 시간 [s] | pressure [psi] | platen/head [rpm] | q [mL/min] | 비고 |
|---|---|---:|---|---:|---|
| A | 0–60 | 3.3 | 30/31 | 175 | 신규 정상상태 보간 검증 |
| B | 0–20 | 3.3 | 30/31 | 125 | 낮은 공급 구간 |
| B | 20–60 | 3.3 | 30/31 | 175 | 높은 공급 전환 |
| C | 0–60 | 3.3 | 30/31 | 158⅓ | B와 명목 총량 동일 |

레시피 및 q 범위 근거는 위 Araca 사례; 125,175,158⅓과 전환 시간은 이번에 선택한 **가상 신규 시험 스케줄**, 원문 실험 결과가 아니다. 실제 입도·CoA·패드상태 및 구동 이력을 재현할 수 없으면 다른 장비에서 별도 fit 후 같은 구조만 시험한다. 유량 제어기의 response와 pad 계면의 response를 구분한다. 사전 conditioning과 초기 공급 상태를 log로 동결한다.

공개 표의 세 점을 임시 static LUT로 사용한 예측(실제 검증에서는 현장 calibration wafer로 다시 산출한 값을 동결):

$$
R(125)=158.2,\quad R(175)=163.4\ [nm/min].
$$

$$
\widehat D_A=163.4\ nm,\quad \widehat B_A=175\ mL,
$$

$$
\widehat D_B=\frac{20(158.2)+40(163.4)}{60}=161.6667\ nm,\quad
\widehat B_B=\frac{20(125)+40(175)}{60}=158.3333\ mL.
$$

C군에서는 q=158⅓이므로 150–200 구간 보간으로 Dhat_C=162.0 nm, Bhat_C=158.3333 mL이다. 이들 숫자는 §3.2 원문 평균값을 사용한 정적 모델의 **명목 예측**이며 실제 센서 입력으로 재계산할 경우 값이 달라질 수 있다. 실제 새 wafer의 관측, 오차, pass/fail: not found. B군과 C군 차이의 예측이 작다고 해서 transient가 없다고 판정하지 않는다. q 이력 전환에 따른 잔차가 크다면 기존 조사의 동적 가용도 모델을 후보로 다시 평가하되 별도 응답 측정으로 시간상수를 얻는다. 공급 컨트롤러 반응 예: https://www.entegris.com/content/dam/product-assets/ntintegratedflowcontrollersmodel6500/datasheet-nt-integrated-flow-controller-1867.pdf .

### 6.3 H-P3 — pressure×flow 교차 검증 및 공간 검증

[제안] 장비 소유자가 승인한 nominal Plo,Pmid,Phi와 qlo,qmid,qhi 조합에서 일부 교차 cell을 완전히 숨긴다. 예시 계획은 3×3 cell 중 가운데 Pmid의 q sweep 및 가운데 qmid의 P sweep으로 분리 모델을 식별하고 네 모서리 cell은 다른 wafer로 검증한다. 반복수·압력 실제값은 사내 안전 recipe와 사전 통계 설계로 결정한다. 이 값들이 아직 없으므로 특정 psi를 허가된 것처럼 작성하지 않는다. 결과가 좋은 cell만 골라 보고하지 않는다. TSMC Fig.5–7의 단일 변수 방법을 교차 검증으로 보강하는 설계다. https://patents.google.com/patent/US20060116785A1/en .

공간 검증은 Tokyo Seimitsu 사례의 49점/5 mm edge exclusion과 동일한 규약을 적용한 **별도 장비 재현 시험**을 후보로 삼는다. 해당 논문의 Fig.16만 사용하면 정규화 profile의 percentage-point error는 비교 가능하나 absolute nm map error는 계산 불가. 실제 절대 전후 map을 별도 취득해야 한다. 근거: https://doi.org/10.1149/2.0021511jss .

### 6.4 사전 오차 계약 및 계측 불확도

[제안] independent wafer i에 대해 공동 일차 관측량을 평균 제거량 D_i[nm/wafer]와 실제 nozzle 공급량 B_i[mL/wafer]로 선언한다. 보조 지표는 MRR[nm/min], WIWNU[%], 지도상의 개별 위치 제거량[nm] 및 필요시 endpoint time[s]이다.

$$
e_{D,i}=\widehat D_i-D_i\ [nm],\quad
e_{B,i}=\widehat B_i-B_i\ [mL],\quad
RMSE_D=\sqrt{\sum_i e_{D,i}^2/N_w}.
$$

Nw는 독립 검증 wafer 수이며 스캔 point 수가 아니다. RMSE_D [nm]; RMSE_B는 같은 식에 eB를 넣어 [mL]. biasD=∑eD/Nw [nm], biasB [mL]. 상대 오차는 관측량이 양이고 충분히 클 때만 분모 D_i 또는 B_i를 명시하여 보고한다. map RMSE는 사전 고정한 Np개 대응 좌표를 분모로 한다.

$$
RMSE_{map}=\sqrt{\frac1{N_p}\sum_j(\widehat D_j-D_j)^2}\ [nm],\quad
e_{NU}=\widehat{WIWNU}-WIWNU\ [percentage\ points].
$$

[제안] JCGM 106과 ISO/IEC 17025의 decision rule 개념을 적용해 소유자가 모델의 사용 목적에 따른 허용치 TD[nm], TB[mL], 필요시 Tmap[nm]을 결과 보기 전에 승인한다. 예: 실제 제품 두께 허용 범위에서 모형 오차에 할당할 부분, 소비량 재고 판단에서 허용할 편차를 산출한다. 실제 공장 수치 TD/TB not found. 5% 또는 10 nm 같은 임의 숫자를 산업 표준으로 인용하지 않는다. 출처: https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.iso.org/standard/17025 ; Global ACI decision-rule 가이드 https://global-aci.org/en/global_aci-documents/?cat_id=5 .

독립 calibration·input uncertainty·반복성·시뮬레이터 시간 분할 오차를 사용해 결과 개봉 전에 예측과 관측 차의 불확도 계산 방법을 고정한다. 예측-관측 오차의 확장불확도:

$$
U_e=k_u\sqrt{u_{\widehat y}^2+u_y^2-2\,cov(\widehat y,y)}.
$$

u는 표준불확도(관측량 단위), ku는 사전 선택한 coverage factor, Ue는 같은 단위의 확장불확도. 사양 FS error나 precision을 별도 근거 없이 곧바로 u로 바꾸지 않는다. 계측 bias와 공통 상관이 있으면 반영한다.

판정 계약의 보수적 예(우리 정책 제안, 표준이 이 식을 그대로 강제하는 것은 아님):

$$
PASS:\quad |e_D|+U_{e,D}\le T_D\quad \land\quad |e_B|+U_{e,B}\le T_B.
$$

어느 한 지표라도 |e|−Ue>T이면 FAIL; 나머지 경계 영역은 INCONCLUSIVE. 예를 들어 실제 요구사항에서 TD=10 nm, UeD=3 nm가 주어진 가상의 경우 |eD|≤7 nm이면 D 지표에 대해 pass, |eD|>13 nm이면 fail, 그 사이는 inconclusive다. 이는 설명용 수치이며 실제 검증의 threshold가 아니다. 계측이 허용치보다 부정확하면 기준을 사후 넓히지 말고 계측을 개선하거나 미판정 상태를 유지한다.

validation 대상과 통계 단위, repeat 수, primary metric, 결측·알람·endpoint 처리, 비교 모델, recipe/asset versions, data hashes, Ue 산정법, 허용치, 합격 규칙을 먼저 등록한다. 독립 evaluator가 새 측정 결과를 보관하고 예측 동결 후 공개한다. 실패 뒤 fitting한 모형은 다른 wafer로 재검증한다. 실제 합격 여부 not found(현장 실행 없음).

## 7. 엔진 도입 계약과 남은 검증

[제안] recipe key는 최소 (film_stack_id, tool_id, head/platen, pad_id와 groove bin, conditioner state, ring state, slurry formulation/lot, dilution, nozzle mode, temperature regime)로 둔다. 변수 중 교정 자료가 없는 축은 모델 입력으로는 저장하되 효과를 계산했다고 주장하지 않는다. 표의 근거는 각각 Applied Materials pad-depth, GlobalFoundries ring-age, Araca nozzle/conditioning, Showa Denko slurry 사례다. https://patents.google.com/patent/US20120009847A1/en ; https://patents.google.com/patent/US9242338B2/en ; https://patents.google.com/patent/US20120220206A1/en ; https://patents.google.com/patent/US20210261820A1/en .

| 개발 단계 | 필요한 입력/테스트 | 인정할 수 있는 주장 |
|---|---|---|
| P0 | Q 적산, 명목 부피, 단계 경계, 단위·비음수·재생 시험 | 계산 장부가 맞음 |
| P1 | Araca의 동일 recipe MRR LUT 및 §6.1 회귀 | 공개 평균값의 재현/보간 코드 |
| P2 | 실제 calibration wafer의 pressure, speed, flow 및 held-out H-P2/P3 | 사전에 정한 조건 안에서 평균 제거·소비 물리 정확도 |
| P3 | 독립 pressure transfer, 반경/2D pre/post map, ring/pad state 및 공간 검증 | 검증된 공간 프로파일만 |
| P4 | 실제 multilayer/pattern, endpoint 및 결함 계측 | 해당 확장 기능의 별도 검증 범위 |

코드 테스트에는 q=0에서 공급 장부 증가 없음, 접촉 전 prime에서 연마 제거 0 및 소비 발생, time-step 경계 분할, 상태 save/restore 시 h/B/recipe position의 동일성, 층 경계 도달 시 처리, invalid sensor/out-of-envelope flag를 포함한다. 엔진 테스트와 실물 검증을 분리한다. 사용자의 내부 실제 recipe와 검증 규약이 없으므로 임의 구현·실행은 하지 않았다.

### 조사 결손 및 독립성

- 산업 공개 자료의 실제 full 2D paired raw thickness map × load/flow sweep × input trace × uncertainty: not found.
- 실제 slurry 조건에서 사용 중인 pressure/load, encoder, 유량계 및 두께계의 결합 불확도 성적서: not found. 공개 데이터시트는 계측 설계 참고만 가능하다.
- 모든 CMP 공정에 전이 가능한 Preston Kp, 공급 포화 q50, pad wear–q50 상관식 및 보편적 endpoint 합격 공차: not found.
- 업체 특허의 실시예는 신규 현장 독립 검증에 해당하지 않으며 현재 제품에 그 특허의 특정 알고리즘이 적용되는지도 not found.
- 유료 표준 전문은 미열람. 일부 제품 페이지는 검색 인덱스의 원문 발췌만 확인했고 직접 재열람이 실패했다. Lawing 발표, SiC 데이터시트, Fujita/Watanabe의 그림은 텍스트/그림 추출 내용을 확인했으나 스크린샷 요청은 cache miss여서 raw 픽셀 대조를 완료하지 못했다. Entegris 유량 컨트롤러 사양 및 유량계 백서의 해당 페이지는 이미지로도 확인했다. 이 차이를 증거 등급에 반영했다.
- 새로운 실물 시험을 실행하거나 실제 모델 소스 및 데이터로 검증하지 않았다. 200 mm oxide, Araca 사례, LUT를 초기 기준으로 선정한 것과 가드밴드 판정 및 미사용 교차 cell 계획은 본 보고서의 가정·제안으로서 소유자 승인에 종속된다.

## 8. 최종 표 — 현장 실무·표준·벤더 관점에서 우리 사례에 달라지는 것

| 권고 | 우리 사례에 바꾸는 점 | 근거 URL |
|---|---|---|
| PR-01 | Preston 단일 계수 외에 monitor wafer 기준 MRR과 recipe별 응답표를 경쟁 모델로 둔다. | https://patents.google.com/patent/US20060116785A1/en |
| PR-02 | pressure transfer와 국소 연마를 분리하고 ring wear를 자산 상태에 포함한다. | https://patents.google.com/patent/US7361076B2/en ; https://patents.google.com/patent/US9242338B2/en ; https://www.tekscan.com/applications/wafer-polishing-evaluation |
| PR-03 | pad 홈 깊이 및 공급 방식에 종속된 q-response를 저장한다. 보편 q50의 강제 채택 금지. | https://patents.google.com/patent/US20120009847A1/en ; https://patents.google.com/patent/US20120220206A1/en |
| PR-04 | 실제 유량 적산과 설정값을 분리하고 저유량 FS 정확도·응답을 점검한다. | https://www.entegris.com/content/dam/product-assets/ntintegratedflowcontrollersmodel6500/datasheet-nt-integrated-flow-controller-1867.pdf ; https://www.entegris.com/content/dam/shared-product-assets/sensing-and-control/whitepaper-entegris-flowmeters-and-flow-controllers-in-cmp-slurry-1632.pdf |
| PR-05 | slurry CoA와 실제 희석·사용 상태, 밀도·PSD·pH·전도도를 버전과 함께 저장한다. | https://store-us.semi.org/products/c09600-semi-c96-test-method-for-determining-density-of-chemical-mechanical-polish-cmp-slurries ; https://store-us.semi.org/products/c09800-semi-c98-guide-for-chemical-mechanical-planarization-cmp-particle-size-distribution-psd-measurement-and-reporting-used-in-semiconductor-manufacturing ; https://store-us.semi.org/products/c09900-semi-c99-test-method-for-determining-conductivity-of-chemical-mechanical-polish-cmp-slurries-and-related-chemicals ; https://store-us.semi.org/products/c10000-semi-c101-test-method-for-determining-ph-of-chemical-mechanical-planarization-cmp-slurries-and-related-chemicals |
| PR-06 | wafer/platen/recipe의 실측 trace를 동일 시간축으로 연결한다. | https://store-us.semi.org/products/e12500-semi-e125-specification-for-equipment-self-description-eqsd ; https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://www.semi.org/en/products-services/standards/information_and_control |
| PR-07 | Fig.16의 49점 profile은 공간 검증의 부분 증거만 인정한다. 별도 absolute pre/post map 요청. | https://doi.org/10.1149/2.0021511jss ; https://pdfs.semanticscholar.org/912e/f5c1fc5cb5806e80c74b6d327fd571720ce0.pdf ; https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f54-xy |
| PR-08 | Araca 보간 예제를 코드 시험으로, 새 wafer 및 pressure×flow 교차 cell을 실제 holdout으로 구별한다. | https://patents.google.com/patent/US20120220206A1/en ; https://patents.google.com/patent/US20060116785A1/en |
| PR-09 | 오차 허용치·불확도·판정 규칙을 결과 확인 전에 동결하고 독립 검증 미실행은 미판정으로 둔다. | https://www.iso.org/standard/17025 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://global-aci.org/en/global_aci-documents/?cat_id=5 |
