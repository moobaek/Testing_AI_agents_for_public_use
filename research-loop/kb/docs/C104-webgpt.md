---
id: C104-webgpt
question_id: C104
domain: environment-energy
source: webgpt
title: 청정실 평균값을 국소 온습도 대신 쓸 수 있는 조건
origin: platform_all/factory_automation_mvp_web/claude/jena-laya-integration-20261010.md — 같은 시점의 실제 국소 관측만 공정에 연결
---
# C104 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C104 · 클린룸 온습도 센서의 공간 대표성 검증

- 연구 대상: 반도체 제조 시뮬레이터, 공통 물리 엔진, AMS 환경 이상 분석
- 조사 기준일: 2026-11-28
- 조사 방식: 일반 채팅 및 직접 웹 검색. Deep Research 미사용.
- 판정: **조건부 모델 도입 권고. 실제 가동 클린룸의 장비 위치 독립 검증은 미완료.**

## 1. 결론과 연구 범위

클린룸의 고정 온습도 센서가 정상이라고 개별 제조 장비와 작업 위치의 공기 상태까지 정상이라고 판정할 수 없다. ISO 14644-3:2019의 범위는 클린룸과 청정 구역의 설치 성능 및 관련 관리 조건 시험이며, 공정·제품 자체의 측정은 제외한다. 따라서 공간 적격성 검증과 공정 위치 대표성 검증을 별도로 수행한다. 출처: https://www.iso.org/standard/14644-3 ; https://www.iest.org/Standards-RPs/ISO-Standards/ISO-14644-Series/ISO-14644-3

장비 열원과 공급·환기 경로에 따른 국소 온도 분포는 실규모 전자산업 클린룸 실험에서 확인되었다. 반면 안정화된 준공 상태에서는 작은 온도 편차가 관찰된 사례도 있다. 두 결과는 모순이 아니라 서로 다른 운전·공간 조건의 결과다. Lin, Tung, Hu, Chen (2011), Building and Environment 46(6), 1235–1242, https://doi.org/10.1016/j.buildenv.2010.10.028 ; Permana, Hidayatulloh, Agharid, Vishwakarma (2026), Energy Engineering 123(11), https://doi.org/10.32604/ee.2026.085663

**권고:** 시설 공조 상태 → 공간 센서 관측값 → 장비별 국소 열·수분 상태 → 공정 노출 및 판정으로 연결하되, 상태와 관측값을 구별한다. 장비 자체의 열·수분 배출량, 급기·배기 및 시설 에너지를 별도 경계에서 보존한다. 근거: ASHRAE Handbook, Clean Spaces, https://handbook.ashrae.org/Handbooks/A23/SI/a23_ch19/a23_ch19_si.aspx ; LBNL Modelica Buildings, https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Fluid_MixingVolumes.html

| 검증 대상 | 권고 판정 |
|---|---|
| 공간 평균 온습도 | 시설 공조 관리용 |
| 장비 주변 온습도 | 개별 공정 영향 평가용 |
| 장비 내부 미세환경 | 별도 경계조건 및 계측 필요 |
| 센서 자체 오차 | 교정 및 동특성 시험으로 분리 |
| 이상 탐지 | 국소 편향·시간 지연·임계값 통과 오류 평가 |
| 공조 에너지 | 시설 경계에서 별도 계량 |
| 보편적 공간 보정계수 | not found |

위 표는 본 보고서의 설계 권고이며 표준의 수치 합격 기준이 아니다. 근거: https://www.iso.org/standard/14644-3 ; https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC006 ; https://handbook.ashrae.org/Handbooks/A23/SI/a23_ch19/a23_ch19_si.aspx

### 1.1 전제 및 근거 등급

- 전제: 대기압 부근의 실내 공기, 통상적 비응축 조건, 일반 온습도 센서의 공간 대표성을 대상으로 한다. 진공 공정실·밀폐 챔버 내부, 웨이퍼 표면 온도, 액체 수분량 및 입자 농도는 별도 물리량이다.
- 전제: 제조공정의 허용 온도·습도 범위 및 허용 검출 지연은 장비·레시피 소유자가 제공해야 한다. C104에 구체적인 계약 값은 주어지지 않았다.
- [확립] 물리식, 발행기관 공식 표준의 확인된 적용 범위, 또는 직접 측정 결과(해당 시험 조건에 한정).
- [관행] 설계 핸드북, 계측 가이드, 작업 높이 매핑, 교정·검교정 등. 보편적인 법적 요구사항 또는 특정 공정 합격 조건과 동일하지 않다.
- [제안] C104에서 사용할 모델·검증 절차·지표·합성 사례. 공개 논문이 그대로 검증했다는 뜻이 아니다.
- [불확실/논쟁적] 모든 장비·운전 상태에 단일 공간 센서 또는 고정 보정량을 적용할 수 있다는 일반화, 특정 환기 방식의 보편적 우월성, 최적 센서 수·거리·알람 지연. 직접 비교의 범위 밖에 있는 주장은 채택하지 않는다.
- not found: 이번 검색에서 해당 조건과 함께 확인할 수 있는 근거를 찾지 못한 항목이다. 존재하지 않는다는 주장과 구분한다.

### 1.2 조사 경로와 한계

ISO/IEST/ASHRAE, NIST·EURAMET, 전자산업 클린룸 실측, 반도체 공조 에너지, 센서 제작사 문서, OSF/Mendeley/Zenodo 공개 데이터 저장소를 검색했다. 검색어의 예: semiconductor cleanroom temperature distribution process tools heat source; cleanroom temperature humidity monitoring spatial dataset; ISO 14644-3 temperature humidity work height; humidity sensor step response; indoor spatial patterns humidity temperature reference. 직접 열람 가능한 원문·표준 소개·데이터 저장소 및 CIPM 논문 PDF의 식을 확인했다. ISO 2019 및 IEST의 유료 전문, 일부 출판사 본문은 접근 제한 또는 fetch 오류로 전문을 확인하지 못했다. 해당 논문은 저자 원문의 공개 초록·섹션 발췌, 기관 서지정보까지만 근거로 사용한다. OSF 파일 자체 다운로드 및 실데이터 수치 재계산은 수행하지 않았다. 따라서 문헌 결과와 아래 직접 계산한 합성 결과를 구분한다.

## 2. (a) 의사결정과 관측 단위

### 2.1 측정대상 정의

[제안] 위치 i에서 공정이 실제 노출되는 공기 온도 T_i(t) [°C]와 상대습도 RH_i(t) [%RH]를 추정하는 문제다. i는 구역 평균이 아니라 특정 장비의 공기 흡입구, 웨이퍼 취급 위치, 작업면 인접 공기 또는 공정이 규정한 미세환경이다. 기준 위치 r의 설치 센서 측정치와 i의 독립 기준계 측정치를 같은 시간대에 쌍으로 저장한다. 관측 단위는 (room_id, zone_id, tool_id, position_id, x,y,z, state, timestamp, variable)이며, 위치 좌표는 m, 시간은 s, RH 차이는 %RH의 퍼센트포인트(pp)로 표시한다.

한 공정의 수용량은 순간 위치값 또는 노출 구간의 평균, 범위 초과시간 등으로 정의한다. 예를 들어 노출 구간 [a,b]에 대해

$$\bar T_i=\frac{1}{b-a}\int_a^bT_i(t)\,dt,\quad D_i=\int_a^b\mathbf1[T_i(t)\notin[L_{T,i},U_{T,i}]\ \text{or}\ RH_i(t)\notin[L_{H,i},U_{H,i}]]\,dt.$$

여기서 a,b [s]는 공정 시작·종료, L,U는 레시피별 하한·상한, D_i [s]는 하나 이상의 환경 변수가 범위를 벗어난 시간이다. 분모는 실제 노출시간이며 양 변수 동시 초과를 이중 합산하지 않는다. 제품 불량률과 D_i를 연결하는 계수는 not found; 별도의 공정 실험이 필요하다.

근거: ISO의 공간 시험과 공정 시험 구분 https://www.iso.org/standard/14644-3 ; ASHRAE의 공정별 허용 환경 차이 https://handbook.ashrae.org/Handbooks/A23/SI/a23_ch19/a23_ch19_si.aspx . 위 노출식은 C104의 제안 정의다.

### 2.2 의사결정 시점에서 이용 가능한 정보

| 입력 | 단위/시점 | 용도 |
|---|---|---|
| 실내 센서 T,RH 또는 이슬점 | °C, %RH, °C; t까지 도착한 측정치 | 기준 공간 관측 |
| 센서 좌표·설치 높이·교정·응답 | m, °C/pp, s; 설치 시 등록 | 관측 모델 |
| 장비 공정 상태 및 열원 | state, W; t까지 확인한 가동 기록·계측 | 국소 열원 |
| 국소 급기·배기 및 기류 | m³/s, m/s; 실측 또는 검증 모델 | 국소 수송 |
| 습기 발생·제거 | kg_water/s | 수분 수지 |
| 공급 공기 T, 습도비, 압력 | °C, kg_water/kg_dry_air, Pa | 시설 경계조건 |
| 레시피 허용 범위 | °C, %RH, s | 정상/경고/알람 판정 |
| 장비 위치 독립 기준계 | °C, %RH; 평가용 | 정답지, 추론에서는 숨김 |

설치 센서의 샘플 시간과 수신 시간을 모두 기록한다. 미래 데이터·검증용 센서·사후 확정된 설비 고장 종류를 운영 시점 모델 입력으로 넣지 않는다. 결측·통신 지연·교정 만료는 별도 상태로 표시한다. 이 표는 C104 데이터 계약 제안이다. 계측 근거: https://www.iso.org/standard/78238.html ; https://www.nist.gov/pml/nist-technical-note-1297 ; https://doi.org/10.1016/j.buildenv.2010.10.028

### 2.3 대표성의 판정

[제안] 공간 센서 r이 장비 위치 i를 대표한다는 말은 지정 운전상태·기간에 대해 |bias|, 오차 분포, 시간 지연, 경보 누락률이 사전 합의 기준 이내이며 그 기준을 독립 시험에서 만족한다는 뜻이다. 상관계수 또는 공조 설정값 일치만으로 통과시키지 않는다. Bland와 Altman (1986), The Lancet 1(8476), 307–310은 측정 방법 간 일치 평가에 상관계수만 사용하는 문제를 지적했다. https://pubmed.ncbi.nlm.nih.gov/2868172/ ; https://doi.org/10.1016/S0140-6736(86)90837-8

## 3. (b) 표준과 현장 계측 방법

### 3.1 표준·가이드 적용 범위

| 문헌 | 확인된 내용 및 적용 | 제한/접근 |
|---|---|---|
| ISO 14644-3:2019, corrected 2020 | 4.2.5 온도, 4.2.6 습도; B.5/B.6 시험 절차. 준공(as-built), 비가동(at-rest), 운전(operational) 상태 구분; 고객의 지정 구역·시간·관리 범위 평가 | 공식 소개 및 공개 발췌 확인, 유료 전문 미확인. 공정 자체 측정 제외. https://www.iso.org/standard/14644-3 ; https://ecommerce.sist.si/catalog/standards/cen/5a2331a7-a3a7-409f-9ed1-d1a853f2f613/en-iso-14644-3-2019 |
| IEST-RP-CC006.4 (2026), Testing Cleanrooms | 설치 성능 시험, 구매 및 수용 계약, 반복 모니터링; 시험 및 한계는 고객·공급자 계약에 따름 | 공식 페이지 확인; 전문 미확인. https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC006 |
| ISO 7726:2025, Ergonomics of the thermal environment | 계측기 특성·측정 방식, 응답 시간과 측정 불확도 개념 | 인간 열환경 기준이지 웨이퍼 공정 합격 기준은 아님. 공식 소개 및 공개 조항. https://www.iso.org/standard/78238.html ; https://www.iteh.asia/catalog/standards/iso/26a819be-eb25-4d0c-9d50-ce6ca80caf95/iso-7726-2025 |
| EURAMET cg-20 v3.0 (2011), Calibration of Climatic Chambers | 공간 불균일, 시간 안정성, 센서 복사 영향, 부하와 프로브 간 차이를 불확도 예산에 포함 | 챔버 교정용 지침, 클린룸에 방법을 유추 적용. https://www.euramet.org/Media/docs/Publications/calguides/EURAMET_cg-20__v_3.0_Calibration_of_Climatic_Chambers.pdf |
| ASHRAE Handbook 2023 HVAC Applications, Ch.19 Clean Spaces | 공정별 환경조건·기류·공조 열원 설계 | 설계 관행 및 기술 설명; 개별 장비의 실측 오차 범위가 아님. https://handbook.ashrae.org/Handbooks/A23/SI/a23_ch19/a23_ch19_si.aspx |
| NIST SP 250-83r1, Meyer, Herman, Miller (2021) | 습도 발생기 및 교정 불확도 | 현장 공간 대표성 보증과 별개. https://doi.org/10.6028/NIST.SP.250-83r1 |
| NIST TN 1297 (1994) | 합성 표준불확도와 공분산 | 통계·교정에 사용. https://www.nist.gov/pml/nist-technical-note-1297 |

구판 ISO 14644-3:2005의 공개 발췌 B.8/B.9에는 작업 높이, 열원 고려, 센서 안정화, 격자 및 측정시간 관련 구체적인 예가 있다. 그러나 해당 판은 2019판으로 대체되었으며 현행 조항에 그대로 유지되는지 확인하지 못했다. 특히 최소 5분, 1분 기록, 벽·천장·바닥으로부터 300 mm 등은 구판 사례이지 현행 규정이라고 인용하지 않는다. 출처: https://studylib.net/doc/27139930/iso-14644-3-2005 ; https://www.iso.org/standard/14644-3 . 현행 B.5/B.6 전문 중 해당 상세 수치의 확인: not found.

### 3.2 위치·높이 매핑

[제안] 위치를 공간 제어 센서, 공급 공기, 작업점, 장비 국소 열원 인접점, 흡입/배기 경계, 반환 공기점으로 구분한다. 수평 격자는 기본으로 하되 고발열 장비, 습식 공정, 문·통로, FFU 경계, 장비 장애물과 반환구의 비균질 영역에는 추가점을 둔다. 같은 x,y 위치에서 작업면 높이, 장비 흡입 높이, 상·하부 층을 비교한다. 배치 높이를 반드시 좌표로 기록하고, 고정 센서 설치 높이만으로 작업 높이를 대신하지 않는다.

센서가 장비 표면의 복사열 또는 직접 접촉의 영향을 받아 공기온도가 아닌 혼합 신호를 내는 경우를 통제한다. 차폐·흡인 방식 및 실제 공기속도를 기록하며 센서가 기류를 교란하지 않도록 한다. 임의의 높이 하나로 적격성을 선언하지 않는다.

근거: 장비 열원과 공기 분포의 실험 https://doi.org/10.1016/j.buildenv.2010.10.028 ; EURAMET의 공간·시간·복사·부하 관련 교정 지침 https://www.euramet.org/Media/docs/Publications/calguides/EURAMET_cg-20__v_3.0_Calibration_of_Climatic_Chambers.pdf ; ISO 7726:2025 https://www.iso.org/standard/78238.html .

인간의 착석/기립 높이는 ISO 7726의 다른 응용이며 제조공정의 샘플 높이 근거로 복사하지 않는다. 보편적 장비당 센서 수, 최대 수평 거리, 센서와 열원 최소 이격 거리: not found.

### 3.3 계측 절차

[제안] (1) 동일 위치에 기준계와 설치 센서를 함께 두고 교정 오프셋과 응답을 확인한다. (2) 고정된 위치의 기준 센서는 계속 기록하고 이동 계측을 할 경우 이동마다 안정화 시간과 시간차를 남긴다. (3) 대표성 검증은 가능한 한 여러 독립 기준계를 동시에 배치한다. (4) 준공/비가동/정상가동/기동/정지/고부하/습식 이벤트를 각각 기록한다. (5) 시계 동기, 데이터 누락, 열원 상태와 풍량 변화, 센서 위치를 함께 남긴다. (6) 일정 기간 훈련용과 보류용 시험을 분리하여 레시피별 합격 기준에 따라 판정한다.

계측기 교정은 NIST 방식과 같이 알려진 온도·수분 상태에서 이루어져야 하고, 교정 불확도와 현장 공간 불확도를 구분한다. https://www.nist.gov/programs-projects/humidity-calibration-services-nist ; https://doi.org/10.6028/NIST.SP.250-83r1 . 표준 적용 상태의 근거 https://www.iso.org/standard/14644-3 . 이 단계의 동시 계측과 보류 시험은 C104 권고다.

## 4. (b) 지배식과 시뮬레이터 축약 모델

### 4.1 온도와 상대습도는 독립 보정 상수가 아니다

[확립] 비응축·대기압 부근의 이상 혼합기체 근사에서

$$RH=100\frac{p_v}{p_{ws}(T)},\qquad w=0.62198\frac{p_v}{p-p_v},\qquad p_v=\frac{pw}{0.62198+w}.$$

p_v: 수증기 부분압 [Pa]; p_ws: 물의 포화수증기압 [Pa]; p: 전체 압력 [Pa]; T: 건구온도 [°C]; w: 습도비 [kg_water/kg_dry_air]. 0.62198은 물과 건조공기의 몰질량 비의 근삿값이다. 엄밀한 습도 계산에는 실제 기체의 enhancement factor를 고려한다. 이슬점 T_d [°C]는 같은 수분 상태에서 포화가 되는 온도이며 근사적으로 p_ws(T_d)=p_v이다. ASHRAE Handbook 2025 Fundamentals, Ch.1 Psychrometrics https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx

Picard, Davis, Gläser, Fujii (2008), Metrologia 45, 149–155, CIPM-2007, Appendix A1.1의 포화압 식:

$$p_{ws}(T_K)=1\,\mathrm{Pa}\,\exp(AT_K^2+BT_K+C+D/T_K)$$

T_K=T+273.15 [K]; A=1.2378847×10^-5 K^-2; B=-1.9121316×10^-2 K^-1; C=33.93711047 (무차원); D=-6343.1645 K. 출처: https://www.nist.gov/system/files/documents/calibrations/CIPM-2007.pdf ; https://doi.org/10.1088/0026-1394/45/2/004 . 원문의 A1.2에 enhancement factor가 별도로 제시되며 본 모델은 정상 실내의 축약 근사로 이를 생략한다.

[유도] 동일 수분량·압력에서 T만 상승할 경우 RH가 감소한다. 국소 기울기는

$$\left.\frac{\partial RH}{\partial T}\right|_{p_v}=-RH\left(2AT_K+B-D/T_K^2\right).$$

가령 23°C, 45%RH에서 수증기압을 유지하며 1 K 상승하면 RH는 약 42.4%RH(약 -2.6 pp)다. 이는 위 식에 대입한 계산 예시이지 공장 실측값이 아니다. 따라서 온도 편차와 습도 편차를 독립 랜덤 노이즈로만 만들지 말고 T,w에서 RH를 재계산한다. 반대로 가습·증발·응축이 있으면 w도 변화해야 한다.

### 4.2 공간 구배

[제안] 두 점 i,j 사이 특정 방향의 유한차분:

$$g_{X,ij}(t)=\frac{X_i(t)-X_j(t)}{\|\mathbf r_i-\mathbf r_j\|},\quad g_{X,z}=\frac{X(x,y,z_2,t)-X(x,y,z_1,t)}{z_2-z_1}.$$

X=T 또는 RH 또는 w; r=(x,y,z) [m]; 분모는 서로 다른 두 좌표의 거리 [m]. T 구배 [K/m], RH 구배 [pp/m], w 구배 [(kg/kg)/m]. 첫 식은 i,j 방향의 부호 있는 차분이지 전체 3D 구배 벡터는 아니다. 측정 높이가 다르면 높이 방향 차를 별도로 기록한다.

공간 범위 및 가중 평균:

$$R_X(t)=\max_iX_i(t)-\min_iX_i(t),\qquad \bar X(t)=\frac{\sum_i a_i X_i(t)}{\sum_i a_i}.$$

a_i는 대표 셀 부피 [m³] 또는 면적 [m²] 등 목적에 따른 고정 가중치; 단순 평균은 모든 a_i가 동일할 때만 해당한다. RH 평균은 지표이지 평균 습도비로 변환되는 물리적 혼합값과 동일하지 않다. 온도·습도 맵을 구분하되 실제 혼합은 질량과 엔탈피로 처리한다. 근거: https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx ; 공간 분포 실측 https://doi.org/10.1016/j.buildenv.2010.10.028 ; 공개 좌표 데이터 https://doi.org/10.3390/data8050082 . 식은 본 보고서 정의.

공간 보간이 필요할 경우 비교 모델에 IDW(inverse-distance weighting)를 포함할 수 있다. 평가 대상 i의 관측을 제외하고, 동시 또는 과거의 센서 j로부터

$$\hat X(\mathbf r_i,t)=\frac{\sum_j d_{ij}^{-a}X_j(t)}{\sum_j d_{ij}^{-a}},\qquad d_{ij}=\|\mathbf r_i-\mathbf r_j\|>0.$$

a>0은 학습 집합에서만 선택하는 무차원 지수이며, 벽·밀폐 미세환경을 가로질러 보간하지 않는다. 이 식은 제안된 보조 기준 모델이다. 보편적인 a 또는 유효 거리는 not found. 공간 좌표 기반 알고리즘 검증용 자료: https://doi.org/10.3390/data8050082

### 4.3 열원과 시설 공급을 연결하는 소구역 모델

[제안] 각 장비 국소 공기를 완전 혼합된 제어체적으로 근사하고, 상위 공간과 국소 공기 사이의 열·수분 교환을 해석한다. 상수 건공기 질량·일정 압력·작은 온도 범위·비응축인 단순 경우:

$$C_i\frac{dT_i}{dt}=\sum_j \dot m_{ji}c_p(T_j-T_i)+\sum_jG_{ij}(T_j-T_i)+Q_{i,air}-Q_{i,cool}.$$

$$M_{da,i}\frac{dw_i}{dt}=\sum_j\dot m_{da,ji}(w_j-w_i)+S_{v,i}-R_{v,i}.$$

- C_i: 국소 공기 및 유효 열질량의 열용량 [J/K]; c_p: 공기 정압비열 [J/(kg·K)]; M_da,i: 제어체적 건공기 질량 [kg].
- dot m_ji: 들어오는 공기 질량유량 [kg/s]; dot m_da,ji: 건공기 유량 [kg_dry_air/s]. 유출입 질량수지를 만족시키는 경우 위 차분형으로 쓸 수 있다.
- G_ij: 고체·경계 열전도 등 별도 유효 열전달 컨덕턴스 [W/K]; 기류에 의해 이미 전달된 열을 중복 등록하지 않는다.
- Q_i,air: 장비·사람 등에서 해당 공기로 유입되는 현열 [W]; Q_i,cool: 해당 구역에서 별도 냉각에 의해 제거되는 현열 [W]. 유입 급기 온도에 냉각 효과가 이미 포함된 경우 중복 차감하지 않는다.
- S_v,i, R_v,i: 증발·가습으로 추가 또는 응축·제습으로 제거되는 물 [kg_water/s].
- t: 물리 시간 [s]. RH는 4.1의 식으로 계산한다. 수분 상변화가 큰 곳에서는 전체 습공기 엔탈피 수지와 잠열을 결합한다.

LBNL의 Modelica Buildings MixingVolume/MixingVolumeMoistAir는 혼합 체적의 질량·에너지 및 수분 교환을 제공한다. 수분 포트의 유량만으로 에너지 입력이 자동 포함되지 않는다는 구현 주의가 명시되어 있으므로 추가/제거된 수분의 엔탈피는 해당 열 포트에 연결한다. 근거: https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Fluid_MixingVolumes.html ; https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.MixingVolumes.MixingVolumeMoistAir.html . 이 식은 해당 보존 원리의 축약형이지 특정 클린룸에 이미 검증된 계수 집합이 아니다.

단일 공간 r과 연결된 국소 구역의 간단한 정상 열편차는 ΔT≈Q_air/K_eff, K_eff=dot m·c_p+G [W/K], 시간상수 τ_loc=C/K_eff [s]. 동일 조건의 정상상태 및 계단응답 시험에서 K_eff 또는 Q_air/K_eff와 τ_loc를 추정한다. 열량이나 유량을 독립 측정하지 않으면 정상편차만으로 Q_air와 K_eff를 각각 식별할 수 없다.

다른 방의 열원·유량·형상으로 계수를 곧바로 이식하지 않는다. 보편적인 Q_air/P_tool, C_i, K_eff, S_v,i, τ_loc 및 높이별 구배 범위: not found. 필요한 입력은 장비별 전력과 냉각수·배기 열량, 풍량, 국소 온습도 동시 측정이다. 발열 경로 분리 근거: https://handbook.ashrae.org/Handbooks/A15/SI/a15_ch18/a15_ch18_si.aspx

### 4.4 센서 응답과 샘플링

[확립/축약] ISO 7726:2025 공개 조항은 단조 계단응답에서 최종 변화의 63%에 도달하는 시간을 시간상수로 설명한다. 응답은 센서 자체뿐 아니라 공기속도·복사·보호 구조 등의 영향을 받는다. https://www.iso.org/standard/78238.html ; https://www.iteh.asia/catalog/standards/iso/26a819be-eb25-4d0c-9d50-ce6ca80caf95/iso-7726-2025

[제안] 1차 관측 모델:

$$\tau_s\frac{ds}{dt}=X(t-d)-s(t),\qquad y(t)=s(t)+b_s+\epsilon(t).$$

X: 실제 위치의 T 또는 RH; s: 지연된 센서 물리상태; y: 센서 표시값; τ_s [s]: 센서 시간상수; d [s]: 별도 수송/통신 순수지연(구분해서 기록); b_s: 정적 교정 편향 [K 또는 pp]; ε: 측정 잡음 [K 또는 pp]. 1차 계단응답의 90% 도달 시간은 -ln(0.1)τ_s≈2.303τ_s, 95%는 약 2.996τ_s이다. 이 관계는 단일 지수응답 가정의 수학적 결과이며 실제 센서가 항상 정확히 만족한다고 가정하지 않는다.

Δt 동안 X가 일정하면 다음의 정확한 이산 갱신식을 쓴다.

$$s_{k+1}=e^{-\Delta t/\tau_s}s_k+(1-e^{-\Delta t/\tau_s})X_k.$$

Δt [s]는 물리 갱신 간격, d가 있으면 과거 입력 버퍼에서 읽는다. 공간 동특성과 센서 동특성은 직렬이지만 동일 파라미터가 아니다. 먼저 동시 위치 계단시험으로 센서 τ_s를 측정하고 나중에 공간 응답 τ_loc를 식별한다. 지연 교정에는 미래 샘플을 쓰지 않는다. 역필터 y+τ_s dy/dt는 잡음을 확대할 수 있으므로 실측 잡음과 함께 평가한 경우에만 적용한다.

[제안] 최초 계측 간격은 min(τ_s/5, 요구 최소 이상 지속시간/5) 이하를 후보로 선정하되 센서의 실제 변환·통신 주기와 시간 동기 정밀도를 함께 확인한다. 이는 공학적 초기 설계 선택이지 ISO 수치가 아니다. 기존 제조 틱이 길면 내부 물리 갱신과 센서 로그를 분리한다. 짧은 이상을 평균해서 지우지 않으며 출력 시점 사이의 이벤트는 구간 보간 또는 검출 불가로 표시한다.

### 4.5 불확도 예산

동일 시각의 국소 기준값 X_ref와 예측값 X_hat의 차 e=X_hat-X_ref. 기준계 자체도 불확도를 가진다. 두 측정 오차의 표준불확도를 각각 u_1,u_2, 공분산을 cov라 하면

$$u_e^2=u_1^2+u_2^2-2\operatorname{cov}(X_1,X_2).$$

추가적인 좌표 오차 u_z [m]와 시간동기 오차 u_t [s]의 일차 근사 기여는 |g_z|u_z, |dX/dt|u_t이다. 독립인 경우 제곱합으로 결합하고, 상관이 있으면 공분산을 포함한다. 확장불확도 U=k_c u_e에서 k_c는 명시한 포함인자다. 물리장 자체의 공간 변동은 교정 오차에 섞지 않고 성능 지표에 별도로 기록한다. 근거: NIST TN 1297, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; EURAMET cg-20, https://www.euramet.org/Media/docs/Publications/calguides/EURAMET_cg-20__v_3.0_Calibration_of_Climatic_Chambers.pdf

## 5. (c) 문헌 수치, 측정 조건 및 이전 가능성

수치의 종류(설계 허용값 / 실제 분포 / 센서 사양 / 교정 불확도)를 반드시 구분한다. 표의 범위를 랜덤 고장 크기나 모든 공간의 합격 기준으로 사용하지 않는다.

| 근거 및 분류 | 보고 수치 | 조건·분모·전이 한계 | 원문 URL |
|---|---|---|---|
| ASHRAE Handbook (2023), Ch.19, 설계 관행 | 흔한 온도 허용 편차 ±0.6 K; 웨이퍼·마스크 작성 구역 정밀도 ±0.06~0.3 K; 전자빔 레티클 작성 ±0.06 K, 투영 노광기 ±0.3 K | 공정별 설계 예시, 측정된 공간 편향의 분포가 아님 | https://handbook.ashrae.org/Handbooks/A23/SI/a23_ch19/a23_ch19_si.aspx |
| 동일 ASHRAE, 설계 관행 | 반도체 클린룸 RH 30~50%RH, 허용 정밀도 폭 0.5~5%RH; 음성 레지스트 35~45%RH 사례 | 공정에 따른 관행, 레지스트 제품별 규격 우선. 절대 %RH 값과 RH 허용 편차 pp 구별 | https://handbook.ashrae.org/Handbooks/A23/SI/a23_ch19/a23_ch19_si.aspx |
| Lin, Tung, Hu, Chen (2011), Building and Environment 46(6), 1235–1242, 실규모 시험 | 4.8×6.3×2.8 m; 목표 23±0.5°C 및 45%RH; 벽 반환 FFU 0.36 m/s, 23.1°C, 120 ACH; FDCU 반환 0.38 m/s, 22.6°C, 130 ACH | ISO 6 비일방향류 실험실, 모형 장비와 공정 장비 열원; 반환 구성에 따라 국소 온도 분포가 달라짐. ACH의 분모는 실내 공기체적, 단위 h^-1. 본문 전체 및 상세 원자료 접근 실패 | https://www.sciencedirect.com/science/article/pii/S0360132310003203 ; https://doi.org/10.1016/j.buildenv.2010.10.028 ; https://hero.epa.gov/reference/2641682/ |
| Permana, Hidayatulloh, Agharid, Vishwakarma (2026), Energy Engineering 123(11), 실측 | Class 100 구역 약 20.3~20.5°C; Class 1000 구역 약 20.6~21.0°C; 양 구역 RH 약 45~49%RH | 준공 상태, 자동 온습도 제어 24 h 이상 안정화, 이중바닥 위 1.2 m에서 측정. 공간별 보고 범위이며 장비 가동 시 지연·국소 편향 아님. CFD 검증은 풍속 중심. | https://www.techscience.com/energy/v123n11/68931/html ; https://doi.org/10.32604/ee.2026.085663 ; https://pure.ul.ie/en/publications/analysis-of-airflow-distribution-in-class-100-and-class-1000-semi/ |
| Tian, Xie, Zhao, Zhao, Sun 등 (2025 온라인/2026 권호), Accreditation and Quality Assurance 31, 27–35, 숙련도 시험 | 54개 기관; 온도 결과의 98.1%, RH 결과의 94.4%가 절대 z≤2; Room A 높이 0.8 m, 안정 후 3회 측정 | 시험기관의 표준 운용·기기 측정 역량; 정상 공정에서 국소 센서의 정확도를 의미하지 않음. z의 분모는 숙련도 평가용 표준편차, 해당 비율의 분모는 각 변수의 평가 결과 수(기관 수와 혼동 금지). | https://link.springer.com/article/10.1007/s00769-025-01689-z |
| Sensirion SHT4x, 데이터시트 v6.6 (2024), 제작사 사양 | RH 응답 τ63=4 s | 25°C, 1 m/s 기류; 센서 실장과 필터에 따른 차이 가능. 실제 클린룸 응답 계수 아님 | https://sensirion.com/media/documents/33FD6951/662A593A/HT_DS_Datasheet_SHT4x.pdf |
| Sensirion SHTC3, 데이터시트 v4 (2022), 제작사 사양 | RH 응답 τ63=8 s, 전형 RH 정확도 ±2 pp, 온도 정확도 ±0.2°C, 온도 τ63 <5~30 s | RH 응답 25°C/1 m/s, 온도 응답은 실장 열전달 의존. 전형 사양을 교정 불확도나 모든 제품의 최대 편차로 사용 금지 | https://sensirion.com/en/media/documents/643F9C8E/63A5A436/Datasheet_SHTC3.pdf ; https://sensirion.com/products/support/faq |
| Vaisala HMD62/HMD60 사용자 가이드, 제작사 사양 | RH T63=15 s(20°C); 0~40°C 및 0~90%RH에서 정확도 ±1.5 pp | 덕트용 계측 사양, 풍속 조건의 동등성 미확인 | https://docs.vaisala.com/r/M212016EN-D/en-US/GUID-AAE538E3-0B69-4C04-A0B6-E36FCE3A145E |
| Vaisala HMP155, 제작사 사양 | RH T63=20 s, T90=60 s; 15~25°C, 0~90%RH에서 정확도 ±1 pp | RH 응답 20°C 정지 공기, 소결 PTFE 필터. 다른 센서 조건과 단순 순위 비교 금지; 1차 모형 T90≈46 s와 사양 60 s의 차이가 있어 단일 지수응답 검증 필요 | https://docs.vaisala.com/r/DOC232783EN-E/en-US/GUID-1B2B7243-E88B-4812-A7ED-805820A9411E |
| Meyer, Herman, Miller (2021), NIST SP 250-83r1, 교정 표준 | 챔버 RH 확장 상대불확도 <0.3%, 이슬점/서리점 -60°C 초과 영역에서 확장불확도 <0.025°C, k=2 | 교정 발생기 성능. RH 45%에서 상대불확도 0.3%는 0.135 pp에 해당한다는 산술 예시이며 현장 전체 불확도 아님 | https://doi.org/10.6028/NIST.SP.250-83r1 ; https://www.nist.gov/programs-projects/humidity-calibration-services-nist |

### 5.1 조건부 이전

Lin 등(2011)의 반환 방식에 따른 분포 차이는 비일방향류, 장비와 공급류 상호작용이 있는 경우의 물리 모델 필요성을 뒷받침한다. Permana 등(2026)의 안정된 준공 상태 수치는 초기 공간 균일성 검증에만 유용하다. 이것을 운영 상태의 장비 열원 켜짐/꺼짐, 설비 내부 미세환경, 복잡한 3D 형상에 이전하지 않는다. 출처는 위 표의 두 DOI.

제작사 RH 계단 응답 예시는 4, 8, 15, 20 s이지만, 시험 속도·필터·설치가 다르므로 이 값들이 모든 클린룸 센서의 4~20 s 분포라는 의미가 아니다. 설치 상태의 응답은 독립 계단시험으로 확인한다. 출처는 위 제작사 데이터시트와 ISO 7726.

다음 조건에서 단순 공간 평균 또는 단일 보정량 모델의 재검증을 요구한다: 열원 상태 변화, 배기·급기 재설정, 장비 재배치·벽체 변경, 다른 높이, 밀폐 또는 반밀폐 환경, 습식 공정의 증발 및 국소 응축, 센서 위치·필터·통신 주기 변경. 이는 모델의 가정과 문헌에서 확인된 열원·환경 의존성을 근거로 한 권고다. https://doi.org/10.1016/j.buildenv.2010.10.028 ; https://www.iso.org/standard/78238.html ; https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx

### 5.2 직접 찾지 못한 범위

| 요구 수치 | 결과 |
|---|---|
| 가동 중 반도체 장비별 방-작업점 온도 편향 분포 [K] | not found |
| 가동 중 반도체 장비별 방-작업점 RH 편향 분포 [pp] | not found |
| 동일 장비의 높이별 동시 T/RH 구배 [K/m, pp/m] 및 신뢰구간 | not found |
| 실제 설치 후 국소 공기 전달 시간·센서 지연의 분리 계수 [s] | not found |
| 공정별 센서 배치 밀도와 알람 검출 오류의 보편적 함수 | not found |
| 공정 장비 발열 중 국소 공기 전달 비율과 습기 발생량의 범용 계수 | not found |
| 개별 공정의 T/RH 초과 노출과 수율·불량의 수치 관계 | not found |
| 허용 공간 대표성 편향·지연의 범용 표준 수치 | not found |

## 6. (d) 공개 검증 자료와 이용 조건

요구하는 완전한 데이터는 다음이 동일 시계로 연결되어 있어야 한다: 실제 가동 반도체 클린룸, 공간 센서, 장비 작업점 독립 기준계(온도 및 RH), 좌표와 높이, 공정 열원/운전 상태, 급기 정보, 센서 동특성·교정, 그리고 공개 원자료 이용조건. 이 모든 조건을 동시에 충족하는 공개 데이터: **not found**. 아래 대체 자료는 같은 등급으로 취급하지 않는다.

| 자료 | 확인된 내용 | 공개 접근·한계 | URL |
|---|---|---|---|
| Lin et al. 2011, Building and Environment | 실규모 비일방향류 클린룸에서 두 환기 구성을 비교, 장비 발열과 국소 온도 분포 관찰 | 출판사 초록·섹션 및 EPA 서지 공개. 동시 방-장비 T/RH 원시 시계열과 재사용 라이선스 not found. 수분 데이터 검증 및 과도응답 지표 산출 불가 | https://doi.org/10.1016/j.buildenv.2010.10.028 ; https://hero.epa.gov/reference/2641682/ |
| Permana et al. 2026, Energy Engineering | 두 청정 구역의 실측 온습도 범위 및 위치별 Figure 4 | 논문은 Creative Commons 공개로 표시, 정확한 라이선스 종류와 원시 파일 공개는 이번 열람에서 확인하지 못함. 준공 상태이며 장비 작업점의 동시 시간열 아님 | https://www.techscience.com/energy/v123n11/68931/html ; https://doi.org/10.32604/ee.2026.085663 |
| Tian et al. 2025/2026, Accreditation and Quality Assurance | 시험기관 현장 측정 절차와 숙련도 결과 | 오픈 액세스 논문, Data availability는 별도 데이터셋이 생성/분석되지 않았다고 명시. 장비 위치 시계열 없음 | https://link.springer.com/article/10.1007/s00769-025-01689-z |
| Botero-Valencia, Martinez-Perez, Hernández-García, Castano-Londono (2023), Data 8(5), 82 | 13개 교정 센서, 두 실내 공간, 약 3915 h의 10 s 기록, 좌표, 공위치 Sample06(약 87 h), 논문 보고 약 5500만 값 | CC BY 4.0. OSF 공개 링크, 논문·데이터 설명 확인; 파일 직접 다운로드 미수행. 실제 클린룸이나 공정 장비 위치의 추적성 기준계는 아님. 같은 높이(천장에서 0.60 m) 설치되어 수직 구배 검증 불가. | https://doi.org/10.3390/data8050082 ; https://doi.org/10.17605/OSF.IO/ZBN8W ; https://osf.io/zbn8w/ |
| Botero-Valencia, Castano-Londono, Marquez-Viloria (2022), Data 7(6), 81 | 12개 교정 센서, 연구실 및 박물관 보관실, 센서별 타임스탬프와 배치도; 박물관 캐비닛·가습기 주변 포함 | CC BY 4.0; Mendeley v2 공개 페이지 확인. 논문의 약 416만 값과 v2 페이지의 2,100,495 값은 설명 범위가 일치하지 않으므로 버전별 파일 수·행 수 검증 필요. 제조 클린룸/장비 실측 아님. | https://doi.org/10.3390/data7060081 ; https://data.mendeley.com/datasets/dxyvxk6h96/2 |
| Henrichs, Stoll, Krupitzer (2025), IEEE ACSOS-C, 85–90 및 Zenodo | 냉장 저장실 9개 DHT22 센서의 온도·습도 시계열, raw/preprocessed 데이터 및 노트북 설명 | 공개 레코드 검색 확인, 직접 열람은 제한되어 라이선스 세부 및 파일 내용 확인 not found. 클린룸 아님. 후보로만 분류 | https://zenodo.org/records/15130001 ; https://doi.org/10.1109/ACSOS-C66519.2025.00033 |

보충 문헌: 한국 극지연구소의 Real-time monitoring of cleanroom laboratories using low cost sensors (2019), 지질학회지 DOI https://doi.org/10.14770/jgsk.2019.55.1.141 ; https://repository.kopri.re.kr/handle/201206/10823 . 두 청정 연구실에 온습도 계측을 포함한 모니터를 설치했지만 이 연구를 장비 작업점 동시 기준 데이터로 사용할 수 있는 원시 파일은 not found.

OSF 2023 자료는 설치 좌표와 공위치 시험이 있어 **소프트웨어 벤치마크 후보**로 우선한다. 공위치 자료로 센서 사이 상대 편차를 평가할 수 있으나 모든 센서가 함께 편향되어 있으면 공통 편향은 알 수 없다. 물리적으로 같은 환경인지와 독립 기준계가 있는지 구별해야 한다. 두 번째 실내 공간을 보류 집합으로 두면 공간 간 전이 성능을 시험할 수 있지만 클린룸 실증으로 승격하지 않는다. 근거: https://doi.org/10.3390/data8050082 ; https://www.nist.gov/pml/nist-technical-note-1297

## 7. (e) 재현 가능한 비교 방법

### 7.1 기준판, 후보, 보류 조건

[제안] 동일 시간·좌표·운전 조건으로 비교한다.

- B0: 기존 공간 센서 T_r,RH_r를 장비 위치에 그대로 적용하는 단일 센서 모델. 설치 센서가 현행에 쓰이는 경우 그것을 기준판으로 고정한다.
- B1: 기존 공간 센서에 학습 기간의 위치별 평균편차를 더하는 정적 보정. 평균편차는 기준계-공간 센서 차의 평균이다.
- M1: 국소 열원·유효 공기교환·수분량으로 T,w를 예측하는 동적 소구역 모델. 별도 센서 관측 모델을 적용한다.
- M2(선택): 사용 가능한 여러 센서의 거리/영역 보간 또는 물리장 보정. 대상 기준계를 입력에서 제외한다.

훈련은 공위치 교정 → 안정화된 기준 조건 → 통제된 장비 발열·습기·공조 변화 순서로 수행한다. 동일 사건을 잘라 무작위로 섞지 말고, 운전 사건·장비·날짜 단위로 분리한다. 보류 사례는 다른 날짜의 고부하 기동/정지, 변경된 공급류, 미사용 작업 높이 또는 새 장비를 포함한다. 검증에 사용한 기준계를 제어 입력에 넣지 않는다. 모델 파라미터, 임계값, 허용 오차, 시각 정렬 규칙은 시험 전에 봉인한다. 근거: https://doi.org/10.1016/j.buildenv.2010.10.028 ; https://doi.org/10.3390/data8050082 ; https://pubmed.ncbi.nlm.nih.gov/2868172/ . 구체적인 분할·모델 선택은 본 보고서의 제안이다.

### 7.2 오차 지표

동시 유효 쌍 N개에 대해 e_k=X_hat,k-X_ref,k (K 또는 pp).

$$Bias=\frac{1}{N}\sum_{k=1}^Ne_k,\quad MAE=\frac{1}{N}\sum_k|e_k|,\quad RMSE=\sqrt{\frac{1}{N}\sum_ke_k^2}.$$

$$s_e=\sqrt{\frac{\sum_k(e_k-Bias)^2}{N-1}}.$$

차이가 대략 정규분포이고 조건이 적절한 경우 일치한계(LoA) ≈ Bias±1.96s_e. 이는 단순 차이 분포에 대한 기술량이며 자기상관된 시간점의 독립 표본 신뢰구간이 아니다. Bland & Altman (1986), The Lancet https://doi.org/10.1016/S0140-6736(86)90837-8 . 장비별·운전상태별·높이별로 보고하며 절대오차 95분위수와 최대 오차, 유효 N 및 누락 수를 함께 기록한다. 불규칙 샘플링의 시간가중 평균은 각 간격 Δt_k로 가중하고 분모는 총 유효시간이다.

시간 지연은 지정 이벤트에서 시작/회복 임계값 통과 시각을 비교한다.

$$\ell_j=\hat t_j-t^{ref}_j.$$

양수는 예측 알람의 지연, 음수는 조기 알람; 단위 s. 시계 오차, 샘플 간격, 감지기의 센서 응답을 함께 보고한다. 기준 이벤트가 존재하지만 예측 교차가 없으면 누락이지 지연 0이 아니다. 대응 이벤트가 없는 추가 예측 교차는 오경보로 별도 집계한다. 충분한 변화가 있는 시계열에는 사전 고정된 탐색 범위에서 detrended 상호상관 최대 시차를 진단용으로 추가할 수 있지만 공통 주기나 추세의 가짜 최대치를 조심하며 임계값 검증에는 시간 정렬로 오차를 지워서는 안 된다.

### 7.3 임계값 통과 오류

변수별 참 초과 A_k=1[X_ref,k<L 또는 X_ref,k>U], 예측 초과 B_k=1[X_hat,k<L 또는 X_hat,k>U]. 예측과 참값에 동일한 경계·동일 지속 조건을 사용한다. 복합 조건은 논리합 또는 레시피 정의를 따른다.

$$FNR=\frac{\sum_k A_k(1-B_k)}{\sum_k A_k},\quad FPR=\frac{\sum_k(1-A_k)B_k}{\sum_k(1-A_k)},\quad TCE=\frac{\sum_k\mathbf1[A_k\ne B_k]}{N}.$$

분모는 각각 참 초과 유효 샘플 수, 참 정상 유효 샘플 수, 전체 유효 쌍 수. 해당 분모가 0이면 NA(평가 불가); 0%로 기재하지 않는다. FNR/FPR/TCE는 비율이며 ×100 하면 %다.

$$D_{miss}=\sum_k\Delta t_k A_k(1-B_k),\quad D_{false}=\sum_k\Delta t_k(1-A_k)B_k.$$

시간 단위는 s; 시간적 초과 판정은 샘플 사이 일정 상태 가정 또는 사전에 정한 보간을 적용한다. 이벤트 단위로는 감지된 기준 이벤트 수 / 전체 기준 이벤트 수, 누락 이벤트 수, 미매칭 예측 이벤트 수, 일치 사건의 시작 및 종료 지연 분포를 별도 제시한다. 임계값 불확도 구간 내 사례는 모호한 것으로 표시하여 모호 사례 포함/제외 두 방식의 민감도를 남긴다. 정의는 본 보고서 제안이며 ISO가 정한 클린룸 공통 알람 수치가 아니다. 근거: ISO의 시간·관리범위 시험 https://www.iso.org/standard/14644-3 ; 측정 일치 https://pubmed.ncbi.nlm.nih.gov/2868172/ ; 불확도 https://www.nist.gov/pml/nist-technical-note-1297

### 7.4 공개 실내 데이터 비교 실행 절차(미실행)

1. OSF https://osf.io/zbn8w/ 에서 Sample06과 좌표가 있는 서로 다른 공간의 파일을 확보한다. 라이선스 CC BY 4.0, DOI https://doi.org/10.17605/OSF.IO/ZBN8W . 버전·해시·출처 표기를 기록한다.
2. 논문의 Table 4와 좌표 표를 사용해 샘플·장소·열 이름을 확인한다. 시간열을 공통 시각으로 정렬하고 보간하지 않은 관측을 기본으로 한다. 데이터 간격 10 s라는 저자 설명에 대해 실제 간격을 확인한다.
3. 공위치 구간으로 B1의 상대 센서 보정만 추정하고, 대상 센서를 제외한 센서 평균 또는 사전에 지정한 하나를 의사 기준으로 정의한다. 이 평균을 추적성 있는 물리 정답으로 부르지 않는다.
4. 첫 공간의 앞쪽 사건 단위 구간에서 B0/B1/IDW의 계수를 고정한다. 남은 사건과 두 번째 공간을 보류하여, 해당 평가 센서는 그 시각의 입력에서 제외한다. 동시 장비 전력·국소 유량이 없으면 M1의 발열 계수를 식별했다고 주장하지 않는다.
5. 공간별 훈련 데이터에서 정의한 임계값을 사전에 고정하거나, 실험적으로 정한 절대값을 사용한다. 클린룸 제품 허용값으로 해석하지 않는다. 7.2–7.3의 수치 및 유효 N을 구한다. 임계 이벤트가 없는 경우 결과는 NA다.
6. 실측 원시 파일을 실행하지 못했으므로 위 데이터에 대한 실제 bias, lag, threshold error 수치: not found. 실데이터 재현 절차이며 결과를 꾸미지 않았다.

자료 출처: Botero-Valencia et al. (2023), Data 8(5), 82, https://doi.org/10.3390/data8050082 . 이 데이터는 공간 알고리즘 회귀 시험용이다.

### 7.5 직접 실행한 합성 보류 사례 (실측 검증 아님)

수학과 구현 검증만을 위해 장비 국소 발열과 RH 변환이 포함된 합성 시험을 이 채팅에서 계산했다. 모델은 물리적으로 타당한 구조를 사용하지만 계수, 열 부하와 경계값은 모두 본 보고서에서 선택한 가상 입력이다. 외부 실측 출처가 없으며 현장 추정치로 전용하지 않는다.

훈련용 가정: 별도 가상 열원 계단시험에서 얻은 후보 계수 gain=1.1 K/kW, τ=50 s를 고정한다. 이 수치는 훈련 데이터에서 실제 추정한 것이 아니라 합성 시험에서 사전 지정한 값이다. 보류 조건의 정답 생성기는 다른 계수 gain=1.2 K/kW, τ=40 s를 사용한다. 후보에는 정답 생성기 파라미터를 전달하지 않는다. 두 모델 모두 q(t), 기준 T_r,RH_r만 이용한다. 기준판 B0는 T_r,RH_r를 그대로 사용한다. 이 비교에는 B1, M2를 포함하지 않았으며 이후 실데이터에서 추가 비교한다.

| 가상 입력 | 값 |
|---|---|
| 시간 | 0~600 s, 10 s 간격, N=61 |
| 공간 온도 | T_r(t)=22.8+0.2 sin(2πt/600) °C |
| 공간 습도 | RH_r=45%RH, 장비 국소 수증기 부분압은 공간과 같다고 가정 |
| 장비 열입력 q | 100≤t<300 s에서 1.0 kW, 380≤t<510 s에서 0.9 kW, 그 외 0 |
| T 기준 | 23.5°C 초과를 이상 |
| RH 기준 | 43%RH 미만을 이상 |
| 초기 국소 온도차 | 0 K |
| 정답 센서 | 잡음·교정오차 없는 이상적인 동시 측정 가정 |

국소 온도차 x에 대해 x_{k+1}=a x_k+(1-a)g q_k, a=exp(-Δt/τ), T_local=T_r+x. RH_local=RH_r p_ws(T_r)/p_ws(T_local). 이 변환식의 출처: https://www.nist.gov/system/files/documents/calibrations/CIPM-2007.pdf ; https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx . 다음 코드는 동일 결과를 재현한다.

```python
import math
import numpy as np

dt = 10
t = np.arange(0, 601, dt)
R = 22.8 + 0.2*np.sin(2*np.pi*t/600)
H = np.full(t.shape, 45.0)
q = np.where((t>=100)&(t<300), 1.0,
             np.where((t>=380)&(t<510), 0.9, 0.0))

def local(gain, tau):
    x = np.zeros(len(t))
    a = math.exp(-dt/tau)
    for j in range(1, len(t)):
        x[j] = a*x[j-1] + (1-a)*gain*q[j-1]
    return R + x

def ps(T_C):
    T = T_C + 273.15
    return np.exp(1.2378847e-5*T*T
                  -1.9121316e-2*T
                  +33.93711047-6343.1645/T)

def rh(T):
    return H*ps(R)/ps(T)

def onset(mask):
    return t[np.flatnonzero(mask & ~np.r_[False, mask[:-1]])]

truth = local(1.2, 40)
m1 = local(1.1, 50)
for name,z,b0,p1,limit,sign in [
    ('T',truth,R,m1,23.5,1),
    ('RH',rh(truth),H,rh(m1),43,-1)
]:
    a = sign*(z-limit)>0
    print(name, 'reference starts:', onset(a))
    for tag,y in [('B0',b0),('M1',p1)]:
        e = y-z
        b = sign*(y-limit)>0
        fn,fp = (a & ~b), (~a & b)
        # N=61 for point metrics; 60 intervals for duration.
        print(tag, 'bias', e.mean(),
              'mae', np.abs(e).mean(),
              'rmse', np.sqrt((e**2).mean()),
              'starts', onset(b),
              'FNR counts', fn.sum(), a.sum(),
              'FPR counts', fp.sum(), (~a).sum(),
              'TCE', (a!=b).mean(),
              'missed seconds', fn[:-1].sum()*dt)
```

실행 결과(소수점 반올림):

| 변수 | 모델 | Bias | MAE | RMSE | 참 초과 중 누락 | 참 정상 중 오경보 | TCE | 미검출 시간 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| T [K] | B0 | -0.6173 | 0.6173 | 0.7521 | 26/26 (100%) | 0/35 | 26/61 (42.62%) | 260 s |
| T [K] | M1 | -0.0570 | 0.0765 | 0.0946 | 5/26 (19.23%) | 0/35 | 5/61 (8.20%) | 50 s |
| RH [pp] | B0 | +1.6326 | 1.6326 | 1.9838 | 28/28 (100%) | 0/33 | 28/61 (45.90%) | 280 s |
| RH [pp] | M1 | +0.1452 | 0.1972 | 0.2429 | 3/28 (10.71%) | 0/33 | 3/61 (4.92%) | 30 s |

| 변수 | 기준 교차시각 [s] | B0 교차시각 | M1 교차시각 [s] | M1 시작 지연 [s] |
|---|---|---|---|---|
| T | 130, 450 | 두 사건 모두 미검출(지연 NA) | 140, 490 | +10, +40 |
| RH | 140, 430 | 두 사건 모두 미검출(지연 NA) | 160, 440 | +20, +10 |

해석: 후보 모델은 이 합성 보류 조건에서 편향과 오차, 누락을 줄였다. 그러나 T 이벤트의 두 번째 시작이 40 s 늦고 RH 이벤트도 최대 20 s 늦으므로 공정 기준이 더 엄격하면 탈락한다. 실제 공간 열수송·센서 응답·다중 습기원·센서 노이즈를 입증한 것이 아니다. 두 사건씩만 있으므로 일반적 성능에 대한 신뢰구간도 제시하지 않는다. 이 결과는 동일 식의 서로 다른 가상 계수로 만든 스트레스 시험이라는 한계를 명시한다.

### 7.6 반증 조건과 채택 계약

[제안] 후보가 기준판보다 개선되는지와 공정의 절대 요구사항을 동시에 검사한다. 허용값은 사전 합의 변수 B_max, E_max, L_max, FNR_max, FPR_max, D_max로 두며 실제 숫자는 공정 소유자가 정한다.

- 국소 편향 |Bias|, MAE 또는 오차분위수, 지연 상위분위수, 임계값 누락률과 미검출 시간이 각각 정해진 기준 이내여야 한다. 한 변수 평균이 다른 변수 실패를 상쇄하지 못하게 한다.
- 특히 기준판보다 RMSE가 작아도 심각 이벤트를 누락하거나 지연이 허용범위를 넘으면 채택하지 않는다.
- 정상 상태에서만 맞고 열원 켜짐·꺼짐 또는 작업 높이 변경의 보류 시험에서 기준을 벗어나면 그 상태·위치의 대표성 주장을 반증한다.
- 공간과 센서 응답을 분리할 수 없거나 기준계 불확도가 판정 폭보다 큰 경우 결과는 미확정으로 분류한다.
- 독립 장비/날짜/이벤트 단위로 쌍을 이루고 오차 차이의 신뢰구간을 사건/날짜 단위 블록 부트스트랩 등으로 계산하는 방안을 권고한다. 인접 시간점을 독립 표본으로 세지 않는다.
- 독립 검증에서 모든 절대·상대 조건을 만족해야 verified_local 조건을 부여하고 그 운전 범위 밖에서는 OOD/unknown으로 표시한다.
- 합성 사례는 단지 코드 회귀 테스트다. 실제 공정별 허용 편향 및 시간지연의 값: not found.

근거: 측정 일치 방법 https://pubmed.ncbi.nlm.nih.gov/2868172/ ; 불확도 평가 https://www.nist.gov/pml/nist-technical-note-1297 ; 시험 수용 기준 계약 https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC006 . 반증 계약의 세부 지표는 본 보고서의 권고안.

## 8. 시설 유틸리티와 국소 공정의 경계 연결

질문의 맥락상 온습도 대표성은 에너지 모델의 입력이기도 하지만, 국소 온습도 관측만으로 시설 에너지 소비를 역산해서는 안 된다.

[확립/관행] ASHRAE Clean Spaces는 장비의 공기·냉각수·배기 열전달 경로를 구별하는 설계 관행을 설명한다. LBNL의 Tschudi, Xu (2003년 기관 기록), Cleanroom Energy Benchmarking Results, ASHRAE Transactions 109 part 2(기관 페이지의 별도 연도 필드에는 2001 표기, 서지 연도 불일치 유의)는 14개 클린룸의 실측 에너지·공기유량을 비교했다. 공정 및 청정도 차이 때문에 면적당 전력만으로 효율성을 단정하기 어렵다. https://eta.lbl.gov/publications/cleanroom-energy-benchmarking-results ; https://handbook.ashrae.org/Handbooks/A15/SI/a15_ch18/a15_ch18_si.aspx

Yin, Liu, Guan, Ma, Zhang (2021), Journal of Building Engineering, 102158, 중국 웨이퍼 클린룸의 공조 측정·연간 모델 연구는 MAU, DCC 및 실내 부하를 공기 유량과 엔탈피 차로 계량한다. 중앙 모니터링 기간은 2018년 12월~2019년 12월이고 계절별 현장 시험을 포함한다. 제안된 시스템의 20.2% 절감은 모델 비교 결과이며, C104의 센서 배치 변경이나 현장 검증으로 얻은 절감이 아니다. https://doi.org/10.1016/j.jobe.2021.102158 ; https://www.sciencedirect.com/science/article/pii/S2352710221000140

[제안] 시설 공급·서비스·에너지 장부를 다음과 같이 독립 측정한다.

$$\dot Q_{air}=\dot m_{da}(h_{in}-h_{out}),\qquad \dot Q_{water}=\dot m_w c_{p,w}(T_{return}-T_{supply}).$$

$$P_{fan}\approx\frac{\Delta p\,\dot V}{\eta_{total}},\qquad E_{elec}=\frac{\sum_k P_{elec,k}\Delta t_k}{3.6\times10^6}\ [\mathrm{kWh}].$$

- h [J/kg_dry_air]: 습공기 비엔탈피; dot m_da [kg_dry_air/s]; Q_air [W]는 공기에서 제거된 열이 양수인 냉각 부호 정의. dot m_w [kg/s], c_p,w [J/(kg K)]는 냉각수 질량유량과 비열, return/supply는 시설 냉각수의 환수/공급 온도 [°C].
- Δp [Pa]는 팬 압력상승, dot V [m³/s]는 해당 팬 체적유량, η_total은 모터 및 팬을 포함한 유효 총효율(무차원). 전력은 직접 전력계로 확인한다.
- P_elec [W], Δt [s]; 3.6×10^6 J/kWh로 환산한다. 전기 에너지와 냉각 열에너지는 서로 다른 장부다.
- 특정 장비당 배분은 공유 시설 전력의 계량 또는 명시한 배부 기준을 통해서만 수행하며 직접 실측과 배부 추정을 구분한다. 냉각 에너지와 냉각기 전력의 합을 전력 비용으로 기록하지 않는다.

물리식의 근거: 습공기 https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx ; 실측 공조 수지 https://doi.org/10.1016/j.jobe.2021.102158 ; 시설 공용 냉각기·펌프 https://eta-publications.lbl.gov/publications/best-practice-energy-efficient . 위 식과 계량 경계 선택은 본 보고서의 구현 권고.

| 경계 | 측정 입력 | 출력 및 단위 |
|---|---|---|
| 장비→국소 공기 | 공정 상태, 국소 공기 유량·T/RH, 장비 전력, 독립 냉각수/배기 | 공기 현열 W, 수분 kg/s, T/RH 노출 |
| 국소→룸 | 공간 교환 유량, 소구역 T,w, 룸 T,w | 열 W, 수분 kg/s |
| 룸→공조 | MAU/FFU/DCC 공급·환류 엔탈피, 유량, 응축수 | 전달 냉각 W, 제습 kg/s |
| 시설→전력 | 팬·펌프·냉각기·재열·가습 장치의 계측 전력 | W 및 kWh, 기간·설비별 합산 |
| 생산 정규화 | 동일 기간 가동·생산량 | kWh/wafer 또는 kWh/공정 처리 단위(분모 정의 필수) |

반도체 장비의 실내 기준 및 작업점 동시 T/RH와 장비 열수요·공조 공급·시설 전력을 모두 연결한 공개 자료: not found. 장비당 보편적인 공조 전력 배부계수: not found. 따라서 C104에서 시설 에너지 절감 수치를 주장하지 않는다.

## 9. TAKT/AMS 및 공통 물리 엔진 적용안

[제안] 다음 데이터 모델은 특정 장비를 하드코딩하는 대신 공간 역할과 연결 관계를 일반화한다.

| 객체 | 주요 필드 |
|---|---|
| AirZone | id, geometry, volume_m3, pressure_pa, T_K, w_kg_per_kg_da, effective_heat_capacity_J_per_K |
| AirExchange | from_zone, to_zone, mass_flow_kg_s, flow_source, validity_range |
| ProcessExposurePoint | tool_id, location_xyz_m, role, air_zone_id, recipe_limits, exposure_interval |
| ProcessHeatMoistureSource | tool_state, Q_air_W, Q_to_water_W, Q_exhaust_W, water_source_kg_s, coefficient_source |
| SensorObservation | sensor_id, position_xyz_m, variable, sample_time, receive_time, tau_s, delay_s, calibration_offset, uncertainty, quality_flag |
| FacilityServiceMeter | boundary_id, flow, enthalpy, electric_power_W, timestamp, attribution_method |
| RepresentativenessVerdict | model_version, reference_id, state_scope, training/holdout IDs, bias, MAE, RMSE, lag, FNR, FPR, uncertainty, validity, evidence URL |

모델 내부 단위는 SI, RH 표시는 %RH, 습도비는 kg/kg_dry_air로 일관되게 사용한다. C104의 증거 상태는 model_formula_supported / empirical_case_reported / surrogate_data_available / synthetic_test_pass_or_fail / real_local_validation_pending으로 분리한다. 구현상 먼저 공간 센서와 장비 국소 상태를 별개 객체로 등록하고, 이후 Modelica 혼합체적 또는 검증된 축약 수지 모델을 연결한다. 상태 저장 시 국소 T,w, 센서 내부 지연상태와 이력 버퍼, 설비 상태, 계수 버전까지 보존한다. AMS 이상 탐지에서는 모델이 공간 평균의 정상과 국소 이상 가능성을 별도로 반환하며, 단일 공조 레버로 자동 연결하기 전에 물리적 원인 및 설비 서비스 경계를 검증한다.

근거: https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Fluid_MixingVolumes.html ; https://doi.org/10.1016/j.buildenv.2010.10.028 ; https://www.iso.org/standard/14644-3 ; https://www.iso.org/standard/78238.html . 필드와 상태 명칭은 프로젝트 적용 제안이며 표준 스키마가 아니다.

## 10. 최종 판정 및 남은 공백

- 확립: 열원과 환기 경로가 국소 T 분포에 영향을 미칠 수 있다는 클린룸 실험, 온도와 RH의 물리적 결합, 계측기의 환경 의존 응답, 교정 불확도 산출.
- 관행: 공정별 허용 환경, 교정된 기기의 작업점 매핑, 여러 운전상태 시험, 시설 부하·공조 서비스 계량.
- 불확실/논쟁적 일반화: 단일 센서의 모든 장비 대표성, 특정 반환 방식의 보편적 우월성, 정적 보정값의 타 공간 이전, 단일 공간 제어값으로 장비별 에너지 또는 불량을 정확히 추정한다는 주장.
- 결정: C104의 모델 구조는 구현 후보로 도입할 수 있으나, 계수는 임의의 공장 공통값으로 승격하지 않는다. 합성 회귀 사례를 통과해도 독립된 가동 클린룸 데이터가 확보되기 전 실측 검증 완료로 표기하지 않는다.
- 한계: 유료 표준 전문 및 일부 논문 전문의 직접 열람 실패, OSF 파일 미다운로드, 실제 방-장비 동시 기준계 원자료 미발견, 실제 설비 계수/합격 임계값 미확정. 합성 예의 시간, 열원, 모델 계수, 임계값은 명시적으로 임의 선택했다. 합성 비교에는 기존 기준판 B0와 동적 후보 M1만 실행했고, B1/M2 및 센서 설치 후 실제 지연 시험은 미실행.

## 11. 권고–출처 URL 대응표

| ID | 권고 | 근거 종류 및 원문 URL | 채택 조건 |
|---|---|---|---|
| C104-R01 | 공간 적격성/개별 공정 대표성 분리 | ISO 14644-3:2019 https://www.iso.org/standard/14644-3 ; IEST https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC006 | 별도 합격 판정 |
| C104-R02 | 열원, 기류, 장비 위치와 높이를 함께 매핑 | Lin et al. 2011 https://doi.org/10.1016/j.buildenv.2010.10.028 ; Permana et al. 2026 https://doi.org/10.32604/ee.2026.085663 ; ISO 7726 https://www.iso.org/standard/78238.html | 가동 상태 독립 기준계 시험 |
| C104-R03 | 센서 공위치 교정과 공간 불균일성 분리 | NIST SP 250-83r1 https://doi.org/10.6028/NIST.SP.250-83r1 ; EURAMET cg-20 https://www.euramet.org/Media/docs/Publications/calguides/EURAMET_cg-20__v_3.0_Calibration_of_Climatic_Chambers.pdf | 교정 이력·불확도 기록 |
| C104-R04 | T,w를 상태로 두고 RH 계산 | Picard et al. 2008 https://doi.org/10.1088/0026-1394/45/2/004 ; https://www.nist.gov/system/files/documents/calibrations/CIPM-2007.pdf ; ASHRAE https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx | 압력·응축 조건 확인 |
| C104-R05 | 국소 열·수분 수지와 소구역 결합 | Modelica Buildings https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Fluid_MixingVolumes.html ; Lin et al. https://doi.org/10.1016/j.buildenv.2010.10.028 | 독립 열원·교환 계수 확인 |
| C104-R06 | 센서 응답과 공간 수송시간 분리, 서브스텝 계측 | ISO 7726 https://www.iso.org/standard/78238.html ; https://sensirion.com/media/documents/33FD6951/662A593A/HT_DS_Datasheet_SHT4x.pdf ; https://docs.vaisala.com/r/DOC232783EN-E/en-US/GUID-1B2B7243-E88B-4812-A7ED-805820A9411E | 실제 실장 상태 계단시험 |
| C104-R07 | 위치별 편향·오차·일치 및 불확도 평가 | Bland & Altman 1986 https://pubmed.ncbi.nlm.nih.gov/2868172/ ; NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty | 독립 쌍 N, 상태·높이별 결과 |
| C104-R08 | 임계 이벤트 누락·지연을 별도 실패 조건으로 등록 | ISO 14644-3 https://www.iso.org/standard/14644-3 ; IEST https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC006 ; 세부 FNR/FPR 정의는 본 보고서 | 공정별 한계 사전 봉인 |
| C104-R09 | 공개 비클린룸 데이터는 알고리즘 벤치마크로만 사용 | Botero-Valencia et al. 2023 https://doi.org/10.3390/data8050082 ; https://osf.io/zbn8w/ ; Botero-Valencia et al. 2022 https://doi.org/10.3390/data7060081 ; https://data.mendeley.com/datasets/dxyvxk6h96/2 | 버전·라이선스·파일 해시 기록, 실제 공정 검증과 구별 |
| C104-R10 | 시설 공조 에너지와 국소 공정열 경계 분리 | Yin et al. 2021 https://doi.org/10.1016/j.jobe.2021.102158 ; LBNL https://eta.lbl.gov/publications/cleanroom-energy-benchmarking-results ; https://eta-publications.lbl.gov/publications/best-practice-energy-efficient | 공조 서비스·전력 별도 계측 |
| C104-R11 | 설계 온습도 범위를 실제 공간 편향 분포로 사용 금지 | ASHRAE Clean Spaces https://handbook.ashrae.org/Handbooks/A23/SI/a23_ch19/a23_ch19_si.aspx ; Permana et al. 2026 https://doi.org/10.32604/ee.2026.085663 | 운전·높이·계측 조건 일치 |
| C104-R12 | 보류 시험에서 실패하는 공간·상태의 대표성 반증, 미검증은 unknown | ISO 14644-3 https://www.iso.org/standard/14644-3 ; Bland & Altman https://doi.org/10.1016/S0140-6736(86)90837-8 ; 공개 자료 https://doi.org/10.3390/data8050082 | 동시 참조 계측 실증. 완전 공개 데이터 not found |
