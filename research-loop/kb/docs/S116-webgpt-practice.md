---
id: S116-webgpt-practice
question_id: S116
domain: semiconductor-processes
source: webgpt-practice
title: 봉지재 충전과 경화 중 유동 정지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MOLD 행의 공정 모델·실측 연결 한계
---
# S116 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S116 보완 연구 — 반도체 봉지재의 젤화 전 금형 충전 판정: 현장 실무·표준·벤더

조사일: 2026-11-29. 범위: 반도체 후공정의 열경화성 에폭시 몰딩 컴파운드(EMC), 특히 트랜스퍼 몰딩과 그 응용인 molded underfill(MUF). 목적: 현장에서 확보 가능한 계측량, 재료 시험 및 장비 사양으로 축약 모델을 식별하고 독립적으로 검증하는 방법을 정리한다. Deep Research를 사용하지 않았다. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S116/webgpt.md 를 GitHub에서 읽고 출처를 비교했다. 기존 보고서의 NIST·Franieck·COMSOL·Kyocera 및 기본 방정식 문헌을 반복 열거하는 대신, 신규 출처인 UTAC의 실제 패키지 실험, Autodesk Moldflow, Moldex3D, Sumitomo Bakelite, Shin-Etsu, Nitto, Besi, TA Instruments, Kistler와 표준 적용 경계를 중심으로 분석한다.

표기: **[확립]** 표준 공개 범위 또는 직접 확인한 물리·실험 결과, **[관행]** 해당 업체가 문서화한 사용 방식(전 산업의 보편 관행이라는 뜻은 아님), **[조건부]** 특정 재료·장비·측정법에 한정된 수치 또는 업체의 자기 보고, **[제안]** TAKT의 설계 및 판정 계약, **[한계/쟁점]** 방법 간 차이·외삽 위험, **not found** 이번 공개 검색에서 확인하지 못한 정보. 표준 전문을 구매하지 않았으며 공개 설명을 근거로 적합성을 논한다. 벤더의 typical value와 성능 홍보를 보증 규격 또는 독립 검증 결과로 격상하지 않는다.

## 0. 결론: 공정 승인에 필요한 것은 '젤 시간' 하나가 아니라 세 종류의 계약이다

**추천:** 기존 S116의 경화도 ODE + 반응성 점도 + 압력 제한형 유동저항망을 그대로 구현 후보로 두되, 현장에서는 다음 세 층을 분리한다.

| 층 | 현장에서 쓰이는 근거 | 우리 모델의 해석 | 판정 |
|---|---|---|---|
| 재료 승인/QC | Spiral flow, hot-plate gel time, 수지 등급별 성형·후경화 조건 | 입고 재료 상태, 시험별 지표 및 범위; 생산 캐비티의 젤 시간으로 직접 변환하지 않음 | 자료형 채택 |
| 공정 물리 | DSC 경화 반응, 전단률·온도별 반응성 점도, 젤 전환율, 사출 및 진공 이력 | 시간 적분으로 충전 전면과 경화의 경쟁 계산 | 구현 후보 채택 |
| 제품/장비 승인 | Short-shot, SAT/CSAM 내부 기포, 금형 온도 및 장비의 압력 상한, 물성 시험 교정·불확도 | 해당 재료·금형·레시피에 대한 홀드아웃과 적용 한계 | 실측 전 승인 보류 |

근거: UTAC, Tamil et al. (2012), Journal of Microelectronics and Electronic Packaging 9, 19–30, https://doi.org/10.4071/imaps.319 및 공개 원문 https://imapsjmep.org/api/v1/articles/40010-molding-flow-modeling-and-experimental-study-on-void-control-for-flip-chip-package-panel-molding-with-molded-underfill-technology.pdf ; Autodesk, Reactive Molding material characteristics (2021 문서), https://help.autodesk.com/cloudhelp/2021/ENU/MoldflowInsight-CLC-Analyses/files/molding-processes/reactive-molding-analyses/GUID-40CC6FE1-1730-47EE-8C7E-70A834116141.html ; ASTM D3123-25 https://store.astm.org/d3123-25.html ; ILAC G8:09/2019 https://ilac.org/publications-and-resources/ilac-guidance-series/ .

가장 중요한 신규 발견은 UTAC의 2012년 자료다. 한 기업의 실제 flip-chip MUF 공정 연구에 DSC 및 레오미터에서 적합한 수치 계수(Table I, II), 실물 short-shot과 계산 전면(Fig. 7, 10), 내부 void의 음향 검사(Fig. 8, 11), 공정 민감도(Fig. 16)가 같이 제시된다. 다만 수지 grade, 원시 곡선의 수치 파일, 절대 short-shot 시간과 실제 플런저 이력, 센서 교정 불확도는 공개되지 않았다. 따라서 이전 보고서보다 실제 제조와 가까운 모델 구성 증거는 강화되지만 완전한 공개 재현 시험으로 승격되지는 않는다. 출처: 위 UTAC 원문 pp. 19–30.

## 1. (a) 공정 경계와 계측: 실제 레시피를 그대로 저장할 것

### 1.1 제조 장비에서 관찰되는 경계

[관행] TOWA의 공식 기술 설명은 플런저로 가열된 수지를 캐비티에 보내는 트랜스퍼 방식과, 다른 가압 구조를 쓰는 압축 방식을 구분한다. 따라서 둘을 같은 금형 유동 어댑터로 승인하지 않는다. 출처: TOWA Corporation, Plastic Molding Technologies, 연도 미표기, https://www.towajapan.co.jp/en/technology/molding/ .

Besi의 Fico AMS-X, AMS-LM, AMS-i 장비 사양에서 펠릿 관리, 여러 플런저, 리드프레임 처리 및 금형의 압력/온도 제한을 확인할 수 있다. AMS-LM은 진공과 vent를 레시피로 제어하며 AMS-i에는 불완전 충전 검사 및 공정 감시 옵션이 명시되어 있다. 출처: https://www.besi.com/products-technology/product-details/product/ams-x/ ; https://www.besi.com/products-technology/product-details/product/fico-ams-lm/ ; https://www.besi.com/products-technology/product-details/product/fico-ams-i/ .

[제안] 실제 레시피의 상태를 다음처럼 구분한다.

~~~text
lot received / storage / conditioning
  -> pellet loaded / preheat / mold close / vacuum
  -> transfer: position or speed command, pressure limit, vent status
  -> fill event (or short shot / flow block / timeout)
  -> packing / in-mold cure / mold open / demold
  -> inspection / optional post-mold cure
~~~

초기 수지 상태는 보관·해동·상온 노출·예열 이력에서 넘겨받는다. 이송 시각 0은 실제 플런저 시작 이벤트로 통일하되 예열을 음의 시각으로 기록한다. 금형이 닫힌 시간, 실제 유동 종료 시간, 보압 시간, 금형 내 경화 및 PMC는 서로 다른 필드로 둔다. Nitto는 PMC 온도에 도달하는 데 걸리는 승온 시간을 권장 유지 시간에 별도로 더하도록 설명한다. 이 예는 특히 '오븐에 넣은 뒤의 시계 시간'과 '재료가 목표 온도에 도달한 뒤의 시간'을 구별해야 하는 근거다. 출처: Nitto Denko, NT-8526 Technical Data Sheet, 2006, p.1, https://www.nitto.com/eu/fr/others/products/semicon/molding/l_semicon/file/l_semicon_001_pdf_NT8526.pdf .

### 1.2 측정 및 원자료 계약

[제안] 아래는 실험실과 생산 장비의 레시피·검사 결과를 같은 물리 시간축에 연결하기 위한 데이터 계약이다. 근거 URL은 측정 방법 또는 해당 제어 항목의 존재를 보여주며, 표의 모든 센서 위치와 데이터 필드를 표준이 강제하는 것은 아니다.

| 대상 | 필요한 관측량, 단위 | 실제 계측 및 기록 방식 | 근거 URL |
|---|---|---|---|
| 금형 | \(T_{w,j}(t)\) [K], 센서 위치 j | 각 히터 구역의 PV와 SV를 분리; 포트·게이트·말단 및 상하 금형에 접촉 온도 측정; 센서 위치·설치 깊이·시간 지연 기록 | https://webstore.iec.ch/en/publication/2521 ; https://www.kistler.com/INT/en/cp/cavity-pressure-and-temperature-sensors-6189a/P0000431 |
| 수지 | \(T_r(t)\) [K], 예열 및 초기 온도 | 펠릿 중심/표면 또는 별도 가열 특성 시험, 캐비티 접촉온도는 벌크 온도와 구분 | https://www.nitto.com/eu/fr/others/products/semicon/molding/l_semicon/file/l_semicon_001_pdf_NT8526.pdf |
| 형상 | \(L,w,h\) [m], \(V_c\) [m³], 범프 배열/수 | CAD/STEP의 실제 금형·기판 stack-up, 장착 부품 제외 후 자유 체적; CMM/광학 단면으로 gap 확인, 공차와 측정 위치 저장 | https://doi.org/10.4071/imaps.319 (Fig.1,6,14) |
| 사출 | 플런저 \(s_p(t)\) [m], \(v_p(t)\) [m/s], 하중 \(F_p(t)\) [N], 압력 \(p(t)\) [Pa] | 장비 이력에서 position/speed, 실제 압력, pressure-limit 활성화, mode 전환 동기화; 포트 압력과 캐비티 센서 값을 분리 | https://doi.org/10.4071/imaps.319 (Fig.14); https://www.besi.com/products-technology/product-details/product/ams-x/ |
| 공기 | \(p_{\rm air}(t)\) [Pa absolute], vent 상태 | 진공 설정·실측 및 밸브 전환 이벤트; 누설 또는 vent 막힘 별도 기록 | https://www.besi.com/products-technology/product-details/product/fico-ams-lm/ ; https://doi.org/10.4071/imaps.319 (Fig.10) |
| 펠릿 | \(m_0\) [kg], lot, 공급 시각 | 저울 및 펠릿 관리 기록, 각 포트 단위; 잔여 cull·runner·flash와 제품 수지의 질량 분리 | https://www.besi.com/products-technology/product-details/product/ams-x/ ; https://www.besi.com/products-technology/product-details/product/fico-ams-i/ |
| 경화 | DSC 발열률 \(\dot q\) [W/kg], \(\alpha\) [1] | 미경화 기준 총 반응열, 잔류 반응열, 시료 온도, 승온 프로그램, baseline, 반복 시험 | https://www.iso.org/standard/88107.html ; https://doi.org/10.4071/imaps.319 |
| 점도 | \(\eta(\dot\gamma,T,\alpha)\) [Pa·s], 전단률 [s⁻¹] | 회전·평행판과 모세관/슬릿 시험을 분리 기록, 시험 온도와 전단률 및 시료 이력; 전단 응력 및 기기 토크 범위 기록 | https://www.iso.org/standard/80003.html ; https://doi.org/10.4071/imaps.319 |
| 젤 | \(G',G''\) [Pa], \(\tan\delta\) [1], \(t_g\) [s] | 다주파 진동 레오미터; hot-plate 경화 지표는 별도 방법 코드로 저장; 열이력 및 time-zero 명시 | https://www.tainstruments.com/pdf/literature/AAN015_V1c_U_Thermoset.pdf ; https://patents.google.com/patent/CN108140620B/en |
| 충전 | 앞면 위치 \(x\) [mm], 충전 면적/체적·완료 시각 | 중단 이송 후 실물 사진·질량·말단 도달 센서; 표면만 관찰했는지 구분 | https://doi.org/10.4071/imaps.319 (Fig.7,10); https://www.besi.com/products-technology/product-details/product/fico-ams-i/ |
| 내부 결함 | void 면적·위치, 가능하면 체적 | SAT/CSAM, 필요 시 단면; 외관 검사와 별개로 등록 | https://doi.org/10.4071/imaps.319 (Fig.8,11,13) |
| 금형 경화 | 실제 이송 끝·보압 끝·금형 개방 시각 [s], 잔류 경화열 | 장비 이벤트·DSC 표본 및 후경화 온도 이력 | https://help.autodesk.com/cloudhelp/2021/ENU/MoldflowInsight-CLC-Analyses/files/molding-processes/reactive-molding-analyses/GUID-40CC6FE1-1730-47EE-8C7E-70A834116141.html ; https://www.nitto.com/eu/fr/others/products/semicon/molding/l_semicon/file/l_semicon_001_pdf_NT8526.pdf |

금형 온도에 센서의 ± 사양을 그대로 부여하지 않는다. 온도 불균일(공간 분포), 제어 오차(설정-실측), 센서 자체 오차, 온도 응답 지연은 각기 다른 값이다. 실제 장비의 recipe CSV, SECS/GEM의 구체적인 태그 이름, 샘플링 주기 및 export 형식: not found. AMS-i의 SECS-GEM 옵션은 인터페이스 지원 가능성이지 내부 센서의 공개를 의미하지 않는다. 출처: https://www.besi.com/products-technology/product-details/product/fico-ams-i/ .

### 1.3 압력 센서의 실제 사양과 불확도 착각

[조건부] Kistler 6189A 복합 센서 데이터시트 000-536e, 05.26, p.1의 명시 범위는 압력 0–2000 bar(0–200 MPa), 선형성 ≤±1% FSO, 금형 쪽 동작 온도 0–200 °C, K형 열전대, 센서 전면 지름 2.5 mm이다. 원문 표 및 페이지 이미지 확인. 이 기종은 열가소성 플라스틱과 엘라스토머 사출 모니터링을 적용 대상으로 설명하므로 반도체 EMC에서 검증된 기종으로 주장하지 않는다. 출처: https://kistler.cdn.celum.cloud/SAPCommerce_Download_original/000-536e.pdf .

[계산] 명목 전체 스케일 200 MPa의 1%는 2 MPa이다. 이 수치는 해당 전체 범위에서의 선형성 명세를 압력 단위로 표현한 예이지 실제 교정 표준불확도나 10 MPa에서의 절대 오차 추정치가 아니다. 만약 10 MPa 주위의 변화량을 구별하려면 해당 범위로 교정한 채널의 비선형성, drift, amp, 온도 의존성 및 장착 효과를 별도로 확보해야 한다. 6189A의 특정 EMC 공정 압력 구간 교정 성적서와 동적 불확도: not found.

IEC 60584-1:2013은 열전대 형별 EMF 함수와 허용차를 제공한다. 장착·DAQ·냉접점 보상 전체의 공정 측정 정확도를 자동 보장하지 않는다. 출처: https://webstore.iec.ch/en/publication/2521 . 해당 장비의 열전대 class 및 교정값: not found.

[제안] 실제 수지-금형 차이를 계산할 때 하나의 표준불확도 \(u_T\)에 모든 오차를 임의로 합치지 말고 원인을 기록한다. 독립 항인 경우 예시:
$$
u_c^2(T)=u_{\rm cal}^2+u_{\rm DAQ}^2+u_{\rm mount}^2+u_{\rm repeat}^2.
$$
단위는 K; 공분산이 있으면 교차항 추가. 공간적 온도 구배는 우선 모델의 경계 조건으로 취급하고 계측기 자체 불확도와 구별한다. ISO/IEC 17025:2017 및 ILAC G17:01/2021의 측정 불확도 지침을 품질 체계로 활용한다. 출처: https://www.iso.org/standard/17025 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ .

## 2. (b) 표준 적용: 표준의 시험 대상이 맞아야 한다

기존 보고서가 정리한 ASTM D3123, ISO 11357-5, ISO 3219-2 등을 기초로 두고 신규 표준의 경계 및 실무 의미를 추가한다. 아래 판은 공개 공식 페이지에서 확인한 판이며, 시험 전문 및 inter-laboratory precision 상세표는 not found.

| 발행기관·규격 | 공개 설명으로 확인한 범위 및 수치 | 이 연구의 적용 |
|---|---|---|
| ASTM D3123-25 (2025), Spiral Flow of Low-Pressure Thermosetting Molding Compounds | 저압 열경화성 성형재의 spiral flow 평가 | 입고 QC 및 상용 시험과 비교. 실제 제품의 충전 시간·젤 전환율을 직접 주지 않음. https://store.astm.org/d3123-25.html |
| ASTM D731-22 (2022), Molding Index of Thermosetting Molding Powder | 시험 압력 3.7–36.5 MPa, 5.3 MPa 미만에서 민감도 저하; 재료별 시험 필요 | 성형성 지표의 추가 선택지. 해당 시험 압력 범위를 EMC 생산 권장치로 사용 금지. https://store.astm.org/d0731-22.html |
| ISO 11443:2021 | 모세관 및 슬릿 다이 유변학, 기기 조건에 따라 점도 10–10^7 Pa·s, 전단률 1–10^6 s⁻¹; 벽 비부착 물질의 전단률·전단점도 계산에는 제한 | 회전 시험 외의 높은 전단률 확인. 이 범위는 시험 장비/방법의 범위이지 모든 EMC가 검증된 범위가 아님. https://www.iso.org/standard/80003.html |
| ISO 11357-5:2025 | DSC 반응 특성 및 전환율 | 열량 기준 경화도. https://www.iso.org/standard/88107.html |
| ISO 3219-2:2021 | 회전/진동 레오메트리 일반 원리 | 기계적 점도와 젤 관측. https://www.iso.org/standard/76033.html |
| IEC 60584-1:2013 | 열전대 EMF 및 허용차 | 교정 추적 및 센서 변환. https://webstore.iec.ch/en/publication/2521 |
| ISO/IEC 17025:2017 | 시험·교정 실험실 역량 및 일관된 운영 | 실험실 및 교정 체계 확인; 인증서만으로 해당 실험의 측정값이 옳다고 하지 않음. https://www.iso.org/standard/17025 |
| ILAC G8:09/2019, G17:01/2021 | 적합 판정 결정 규칙과 시험 측정불확도 | 홀드아웃 허용오차, guard band, 사전 합의된 판정 계약의 참고. https://ilac.org/publications-and-resources/ilac-guidance-series/ |
| ASTM D2471-99 | 2008년 폐지, 공식 페이지상 대체 없음, 적용 혼합물 젤 시간 5분 초과 | 수십 초 EMC에 현행 표준인 것처럼 적용 금지. https://store.astm.org/d2471-99.html |
| ASTM D4217-25 | 열경화성 분체 도료 젤 시간 시험; 경화 시간 결정용이 아님 | 개념 비교만. 반도체 EMC 트랜스퍼 기준으로 전용 금지. https://store.astm.org/d4217-25.html |
| ISO 8130-6:2021 | 분체 도료의 일정 온도 젤 시간 및 batch QC; 15 s 미만 제외 | 도료 시험이며 EMC용 승인 표준이 아님. https://www.iso.org/standard/80810.html |
| ISO 9396:1997 | 페놀 resol의 자동 젤 시간 시험 | 에폭시-페놀 경화제 혼합 EMC 전체와 동일 시험으로 취급하지 않음. https://www.iso.org/standard/25105.html |

ISO 11443:2021의 공식 페이지에는 2026-11-18 개정 예정 단계가 표시된다. 조사일에 확인한 공개판을 명시하고 이후 판 변경 시 시험 계약을 재검토한다. https://www.iso.org/standard/80003.html .

EMMI 1-66 시험은 반도체 봉지재 특허에 인용된 현장 시험 방식으로 확인된다. 다만 EMMI 1-66의 발행기관 원문, 최신 상태·개정판과 구체적 재현성 표: not found. 출처: https://patents.google.com/patent/SG190864A1/en ; https://patents.google.com/patent/CN108140620B/en . 이 시험의 압력·온도·시간을 기록하지 않은 spiral flow 값끼리 직접 비교하지 않는다.

SEMI, JEDEC, VDA, VDI, SAE의 공개 검색 범위에서 특정 EMC 등급의 젤 전환율과 실제 제품의 충전 가능 시간을 일괄 지정하거나 축약 모델의 예측오차를 승인하는 직접 규격: not found. JEDEC 사이트 접근 제한도 있었으므로 규격이 존재하지 않는다고 단정하지 않는다. SEMI/JEDEC 등의 패키지 및 신뢰성 요구를 통과하는 것과 충전-젤 물리모델이 검증되는 것은 별개라는 것이 본 연구의 판정 원칙이다.

### 2.1 현장에서 '젤 시간'이라고 부르는 값의 차이

| 방법 | 시간의 종점 | 시뮬레이터 내 사용 | 출처 |
|---|---|---|---|
| Hot-plate spatula 시험 | 지정 온도 표면에서 재료를 저어 관찰한 경화 종점 | \(t_{g,\mathrm{plate}}\), 입고 QC. 작업자·시료·온도·종점 정의 기록 | https://patents.google.com/patent/CN108140620B/en |
| Curelastometer/torque | 토크가 시험자가 정한 문턱에 도달 | \(t_{\tau,\mathrm{test}}\), 해당 절차에 한정 | https://patents.google.com/patent/JP2012149194A/en |
| 단일 주파수 oscillation | \(G'=G''\), \(\tan\delta=1\) | \(t_{g,\omega}\), 근사적 젤 지표 | https://www.tainstruments.com/applications-notes/gelation-kinetics-from-rheological-experiments/ |
| 다주파수 oscillation | 서로 다른 주파수의 \(\tan\delta\)가 교차하며 주파수 독립적인 순간 | \(t_{g,\mathrm{rheo}}\), 적절한 신호 및 재료에 대한 젤 측정 | https://www.tainstruments.com/pdf/literature/AAN015_V1c_U_Thermoset.pdf |
| DEA | 이온 이동성 신호 및 baseline에서 정의한 경화 진행 지표 | \(a_{\rm DEA}(t)\) 별도 관측; 기계 점도 또는 DSC의 \(\alpha\)와 대응 시험 필요 | https://analyzing-testing.netzsch.com/_Resources/Persistent/c/6/4/6/c6469998652beb50541f96f907ce06662a634f90/AN%20413_Real-Time%20Epoxy%20Cure%20Monitoring%20-%20Kinetics%20Analysis%2C%20Prediction%2C%20and%20Process.pdf |
| 제품 금형의 유동 상실 | 해당 압력, 유로와 레시피에서 유효 전면 진행이 중단 | \(t_{\mathrm{block}}\), 현장 충전 판정에 직접 관련 | https://doi.org/10.4071/imaps.319 ; https://www.moldex3d.com/products/software/moldex3d-ic-packaging/ |

TA Instruments, A.J. Franck, AAN015, 2004, p.5–6 Fig.3–4는 EMC의 복소점도 최솟값과 단일 주파수 교차를 이용한 근사 젤점, PDMS의 다주파수 젤점 예를 구분한다. [한계/쟁점] 주파수 하나에서의 교차는 편리하지만 정확한 네트워크 젤점과 반드시 같지 않다. 특히 고충전 재료는 교차가 명확하지 않을 수 있다는 장비 업체 설명이 있다. 출처: https://www.tainstruments.com/pdf/literature/AAN015_V1c_U_Thermoset.pdf ; Kevin Whitcomb & Tianhong Terri Chen, TA Instruments RH103, 연도 미표기, https://www.tainstruments.com/applications-notes/gelation-kinetics-from-rheological-experiments/ .

## 3. (b) 지배방정식: 상용 CAE와 같은 물성 입력을 받되 계산은 작게

### 3.1 상용 도구와의 교환 계약

[확립/관행] Autodesk Moldflow Insight 2023의 N-th Order Kinetics 문서는 reactive molding 및 microchip/underfill encapsulation에 Kamal 모델을 적용하며, 필요하면 유도시간 모델을 포함한다. 2018 reactive viscosity 문서는 온도·전단률·경화도에 따른 반응성 점도를 사용하고 저전단 항복 거동이 있는 경우 다른 구성식을 사용하도록 구분한다. 2021 재료 특성 문서는 추천 melt/mold 온도, gelation conversion, ejection conversion, 반응성 점도, 밀도, 열용량, 열전도율 등을 명시한다. 출처:
- https://help.autodesk.com/cloudhelp/2023/ENU/MoldflowInsight-CLC-Ref-Materials/files/sim-math-models/GUID-2652FE01-C9A1-4D4B-B38F-D53393A485C7.html
- https://help.autodesk.com/cloudhelp/2018/ENU/MoldflowInsight-Reference/files/GUID-1DAE9674-54CF-49E9-9F8E-FA623A917C9D.htm
- https://help.autodesk.com/cloudhelp/2021/ENU/MoldflowInsight-CLC-Analyses/files/molding-processes/reactive-molding-analyses/GUID-40CC6FE1-1730-47EE-8C7E-70A834116141.html

Autodesk 2018 페이지는 검색 결과의 공식 문서 설명을 확인했지만 재열기 cache miss로 전문 이미지 수식은 not found. 아래 수식은 UTAC 원문 p.21의 실제 이미지로 재확인했다.

DSC가 완전 미반응 동일 lot의 전체 반응열 \(H_{\rm tot}\) [J/kg]을 제공한다면, \(\dot q\) [W/kg]를 발열 양의 방향으로 정의하여
$$
\alpha(t)=\alpha_0+\int_0^t\frac{\dot q(s)}{H_{\rm tot}}\,ds,\qquad
\frac{d\alpha}{dt}=(A_1 e^{-T_{a1}/T}+A_2e^{-T_{a2}/T}\alpha^m)(1-\alpha)^n.
$$
\(t\) [s], \(T\) [K]는 수지 온도, \(A_1,A_2\) [s⁻¹], \(T_{a1},T_{a2}=E_i/R\) [K], \(E_i\) [J/mol], \(R\) [J/(mol·K)], \(m,n,\alpha,\alpha_0\) 무차원. DSC 분모는 같은 재료의 전체 반응열이며 percent와 fraction을 섞지 않는다. 출처: ISO 11357-5:2025 https://www.iso.org/standard/88107.html ; Tamil et al. 2012 Eq. 및 Table I https://doi.org/10.4071/imaps.319 ; Autodesk 2023 위 문서.

[확립된 구성식 계열] UTAC에 쓰인 Cross–Castro–Macosko 점도, p.21:
$$
\eta_0=B_\eta e^{T_\eta/T},\qquad
\eta=\frac{\eta_0}{1+(\eta_0|\dot\gamma|/\tau_*)^{1-n_s}}
\left(\frac{\alpha_g}{\alpha_g-\alpha}\right)^{c_1+c_2\alpha},\quad \alpha<\alpha_g.
$$
\(\eta,\eta_0,B_\eta\) [Pa·s], \(T_\eta\) [K], \(\dot\gamma\) [s⁻¹], \(\tau_*\) [Pa], \(n_s,c_1,c_2,\alpha_g\) 무차원. 경화 ODE의 n과 점도의 \(n_s\)는 다른 기호이다. 출처: https://imapsjmep.org/api/v1/articles/40010-molding-flow-modeling-and-experimental-study-on-void-control-for-flip-chip-package-panel-molding-with-molded-underfill-technology.pdf (p.21 수식·Table II). 이 모델은 항복 응력이 유의하거나 강한 벽면 슬립이 있으면 자동 적용하지 않는다. 근거: Autodesk 위 reactive viscosity 문서 및 ISO 11443:2021 https://www.iso.org/standard/80003.html .

### 3.2 독립 계측에서 유동저항으로

[제안; 기본 유체역학의 축약 가정] 폭 \(w\)가 갭 \(h\)보다 충분히 크고, 저관성·비압축성·벽면 no-slip인 슬릿에서 뉴턴 또는 겉보기 점도 근사로 다음을 사용한다.
$$
Q=\frac{\Delta p}{\mathcal R_h},\qquad
\mathcal R_h=\frac{12\eta_{\rm app}\ell}{wh^3},\qquad
\dot\gamma_{\rm app}=\frac{6Q}{wh^2}.
$$
\(Q\) [m³/s], \(\Delta p\) [Pa], \(\mathcal R_h\) [Pa·s/m³], \(\ell,w,h\) [m], \(\eta_{\rm app}\) [Pa·s], \(\dot\gamma_{\rm app}\) [s⁻¹]. 위 식은 뉴턴 평행판 해 및 대표 전단률의 근사이며 일반화 비뉴턴 유체의 정확한 단면 적분 해가 아니다. 대표 전단률과 점도가 상호 의존하므로 한 스텝 내부에서 해를 반복하거나 검증된 저항표로 푼다. 슬립 및 가열에 의한 시간 의존성을 검토할 근거: ISO 11443:2021 https://www.iso.org/standard/80003.html ; 실제 die 상하 경로를 분리할 근거: UTAC Fig.9 https://doi.org/10.4071/imaps.319 .

포트와 분기마다 \(\sum Q_{\rm in}=\sum Q_{\rm out}\), 비선형 경로의 압력 손실 합으로 압력망을 구성한다. 유량 제어의 명목 \(Q_{\rm cmd}=A_pv_p\), \(A_p\) [m²], \(v_p\) [m/s]. 실제 압력 한계 \(p_{\max}\)에 의해 가능한 유량이 작아지면 명령 유량을 강제로 유지하지 않는다. \(F_p/A_p\) [Pa]는 실제 플런저 하중을 수지 유효 면적으로 나눈 이상적인 값이며 기계 마찰·전달비·러너 손실이 제외되어 있다. 이는 제어식 설계이지 Besi의 내부 제어 알고리즘을 확인한 것이 아니다. 레시피 입력 항목의 실무 근거: UTAC Fig.14 및 Besi https://www.besi.com/products-technology/product-details/product/ams-x/ .

[제안] 실험용 단일 압력 제한 유로의 역검산:
$$
\eta_{\rm app,obs}=\frac{\Delta p_{\rm slit}wh^3}{12\ell Q}.
$$
반드시 실제 슬릿 양단의 차압, 실측 유량, 유로 치수를 쓴다. 포트 입구에서 게이트까지의 총 압력을 넣으면 게이트 손실을 점도에 잘못 포함한다. 이상 근사에서 \(\partial \ln Q/\partial\ln h=3\). 예컨대 동일한 차압·폭·길이·점도에서 갭이 0.10 mm에서 0.09 mm로 바뀌면 유량비는 \(0.9^3=0.729\), 저항비는 약 1.372이다. 이는 UTAC 두 test vehicle의 실제 유량비가 아니라 그 보고서의 갭 크기를 이용한 **가정 계산**이다. 범프·입구·공기 경계를 포함하면 값이 달라진다. 출처(치수): https://doi.org/10.4071/imaps.319 , pp.22–23.

### 3.3 시간 경쟁의 판정과 공정 타이머의 분리

[제안] 캐비티 i의 유효 충전량 \(V_i\) [m³]와 목표 \(V_{c,i}\) [m³]를 두고
$$
f_i=V_i/V_{c,i},\quad V_i(t+\Delta t)=V_i(t)+\int_t^{t+\Delta t}Q_i(s)\,ds.
$$
총 충전율 \(f_{\rm total}=\sum_i V_i/\sum_i V_{c,i}\); 제품 전체의 평균이 높아도 가장 늦은 캐비티 또는 다이 아래 경로의 부족을 숨기지 않도록 \(f_{\min}=\min_i f_i\)와 각각의 미충전 체적 \(V_{c,i}-V_i\)를 같이 출력한다. 노드에서는 용적이 찬 뒤 경로를 재계산해 유량의 손실/초과 충전을 막는다.

$$
t_f=\inf\{t:\forall i,\ f_i(t)\ge1-\epsilon_i\},\qquad
t_g=\inf\{t:\alpha(t)\ge\alpha_g\}.
$$

단일 수지 요소에서 \(t_g\) 정의를 사용하되 여러 수지 요소의 온도·유입 시점이 다르면 각 요소의 젤 시각을 추적한다. 네트워크에서 특정 요소 젤화로 인해 필수 유효 유로가 막힌 첫 시각을 \(t_{g,\rm path}\)라고 하고 단순 전체 최솟값과 구분한다. 실제 운전에서 압력 상한과 유동저항으로 인해 목표 충전이 불가능해진 시각은 \(t_{\rm block}\)으로 따로 둔다. \(t_{\rm limit}\)는 레시피 이송 허용 종료 시각. 부족량, 펠릿 소진, 배기 실패는 젤화 실패와 원인 코드를 분리한다.

$$
M=\min(t_{g,\rm path},t_{\rm block},t_{\rm limit})-t_f\quad[\mathrm{s}].
$$
유한값이 관측/예측되었을 때만 수치 여유로 표시한다. 완전 충전 실패의 \(t_f\)는 관측 우측 검열 또는 미정의로 기록하고 0으로 치환하지 않는다. 모델 판정이 불확실하거나 허용 도메인 밖이면 indeterminate. \(\epsilon_i\)는 실제 제품의 허용 미충전량에서 정한 값; 공통 제품 허용치 not found.

[관행 대비] 벤더 재료 데이터의 성형 시간, 금형 내 cure time, 젤 시간은 서로 다른 시험/제어 수치다. 출처: https://www.sumibe.co.jp/english/question/product/it-materials/ ; https://www.nitto.com/eu/fr/others/products/semicon/molding/l_semicon/file/l_semicon_001_pdf_NT8526.pdf ; Autodesk 2021 material characteristics 위 문서. UTAC Fig.16의 공정 민감도는 짧은 충전과 젤 근처 충전에서 거동이 달라지는 사례다. https://doi.org/10.4071/imaps.319 .

## 4. (c) 생산에서 공개된 숫자와 재료의 독립 물성 계수

### 4.1 제조사 자료: 생산 레시피의 대표 예, 보편 범위 아님

| 제조사/등급, 문서 | 금형 온도 | 성형/금형 경화 시간 | Transfer pressure | Spiral flow 및 PMC | 출처 |
|---|---:|---:|---:|---|---|
| Sumitomo Bakelite SUMIKON EME FAQ, 연도 미표기 | 175 °C | 약 60 s | 약 10 MPa | 맞춤 조건 가능; 세부 grade 물성 not found | https://www.sumibe.co.jp/english/question/product/it-materials/ (Q2,Q7) |
| Shin-Etsu KMC-3000-1, 연도 미표기 | 175 °C | 90 s | not found | 110 cm; 180 °C × 4 h | https://www.shinetsu-encap-mat.jp/e/product/03e.html |
| Shin-Etsu KMC-2285C, 2290-8A, 2300, 2310, 5020 | 175 °C | 120 s | not found | 각각 100,125,90,125,85 cm; PMC 180 °C × 4 h, 5020은 220 °C × 4 h | https://www.shinetsu-encap-mat.jp/e/product/03e.html |
| Shin-Etsu KMC-4885F | 175 °C | 180 s | not found | 100 cm; 180 °C × 4 h | https://www.shinetsu-encap-mat.jp/e/product/03e.html |
| Nitto NT-8526 광반도체 투명 수지, TDS 2006 | 150–160 °C | 90–150 s(1.5–2.5 min) | 3–8 MPa | PMC 150 °C × 2 h 또는 120 °C × 16 h | https://www.nitto.com/eu/fr/others/products/semicon/molding/l_semicon/file/l_semicon_001_pdf_NT8526.pdf (p.1) |

Shin-Etsu의 공개 표는 제시값이 표준값이 아니며 실제 적용 전 시험을 하도록 명시한다. 동일 금형 온도에서도 여러 grade의 성형 시간이 다르고, Nitto는 광학용이라 고충전 EMC와 직접 비교해서 점도를 추정할 수 없다. 위 수치의 조합으로 모든 패키지에 적용 가능한 연속 공정 창을 만들지 않는다. Spiral flow 시험의 상세 조건·통계, 각 상용 등급의 \(\alpha_g\), Kamal·CCM 전체 계수, 실제 충전 시간: not found.

[조건부] Nitto p.2의 일반 물성 시험은 150 °C × 4 min 금형 경화 후 150 °C × 2 h PMC에서 제작한 시편에 관한 것으로, p.1의 생산 추천 성형 시간과 다르다. 시험 시편의 물성 기준을 레시피에 붙일 때 해당 시편 경화 이력을 함께 저장한다. 출처: 위 NT-8526 TDS p.2. PDF 추출 텍스트는 열었으나 페이지 스크린샷 cache miss.

### 4.2 장비 사양: 설비 한계를 물성의 한계와 구별

| Besi 장비 (공식 제품 상세, 연도 미표기) | 최대 transfer pressure | 최대 clamp force | 최대 캐비티 온도 차이(원문 표기) | 최대 플런저 수 | 근거 |
|---|---:|---:|---:|---:|---|
| AMS-X | 15 MPa | 1800 kN | ±2 °C | 12 | https://www.besi.com/products-technology/product-details/product/ams-x/ |
| Fico AMS-LM | 18 MPa | 750 kN | ±2 °C | 10 | https://www.besi.com/products-technology/product-details/product/fico-ams-lm/ |
| Fico AMS-i | 12 MPa(120 bar) | 900 kN | ±2 °C | 10 | https://www.besi.com/products-technology/product-details/product/fico-ams-i/ |

AMS-LM의 진공 사양은 최저 1 torr까지, 즉 약 133 Pa(절대압으로 해석하는 경우)이다. 실제 캐비티 압력 이력이나 기포 발생 기준은 아니다. https://www.besi.com/products-technology/product-details/product/fico-ams-lm/ . 온도 차이 표기를 센서 정확도라고 보지 않는다. 장비 최대 압력은 상용 수지의 생산 권장압과 별개이다. 예를 들어 18 MPa 장비라고 해서 특정 EMC/금형에 18 MPa 사용이 승인되었다는 뜻은 아니다.

[제안] 장비 profile에 \(p_{\max,\rm machine}\), 금형/제품 승인 압력 \(p_{\max,\rm tool}\), 레시피 상한 \(p_{\max,\rm recipe}\)를 각각 두고 세 값이 동일 기준 위치/단위일 경우에만 그 최소를 사용한다. 재료의 시험 도메인은 또 별개이다.

### 4.3 특허가 보여주는 실제 입고 지표의 조건

[조건부] Hengsuo Warwick Electronics의 중국 특허 CN108140620B, 발명자 丁东·金松·陈波·钱莹·贾路方·秦旺洋, 출원 2015, 공개 B판 2021-10-29, Table 1 및 Test method에는 high-power SOIC용 개발 목표가 나온다.

| 물성 | 해당 특허의 목표 범위 | 시험 조건 |
|---|---|---|
| Gel time | 25–45 s | 175±2 °C hot plate, spatula로 작업, 초시계, 종점은 굳음 관찰 |
| Spiral flow | 35–55 inch(88.9–139.7 cm 환산) | 6.9 MPa, 금형 175±2 또는 150±2 °C, 90 s 경화; EMI-1-66으로 표기 |
 
출처: https://patents.google.com/patent/CN108140620B/en . 이는 출원인이 설정한 목표 범위이지 양산 로트 분포 또는 보증 범위가 아니다. 해당 hot-plate의 온도 허용 편차도 전체 측정불확도가 아니다. 방법의 작업자 반복성, 정확한 시료 질량, 계수 공분산: not found. 일본 특허 JP2012149194A(2012)는 다른 방법으로 170 °C의 curelastometer 토크 문턱과 175 °C의 flow tester 점도를 사용한다. 토크 수치 단위 표기의 모호성을 피하기 위해 이 보고서에서 이를 SI 토크 기준으로 변환하지 않는다. 출처: https://patents.google.com/patent/JP2012149194A/en .

**핵심 차이:** QC gel time 수십 초, 제품 성형 60–180 s 사례와 장비 transfer pressure는 서로 다른 관측이다. 위 자료의 수치를 서로 다른 grade에서 가져와 \(t_f=60\) s, \(t_g=25\) s와 같은 가상의 실패 조건을 생성해서는 안 된다.

### 4.4 신규 발견: UTAC의 실험실 물성 계수와 실제 패키지 사진을 한 묶음으로 사용

Jonathan Tamil, Siew Hoon Ore, Kian Yeow Gan, Drake Koh, Michael Gantalao Ti In, Boon Pek Liew, Teck Wah Park, Geraldine Ng, Yong Bo Yang, Daniel Teh, Nathapong Suthiwongsunthorn, Surasit Chungpaiboonpatana (2012), “Molding Flow Modeling and Experimental Study on Void Control for Flip Chip Package Panel Molding with Molded Underfill Technology”, Journal of Microelectronics and Electronic Packaging 9(1), 19–30. 소속 UTAC Singapore. DOI https://doi.org/10.4071/imaps.319 ; 공개 PDF https://imapsjmep.org/api/v1/articles/40010-molding-flow-modeling-and-experimental-study-on-void-control-for-flip-chip-package-panel-molding-with-molded-underfill-technology.pdf .

논문의 Rheokinetic characterization 절 및 p.21의 표·수식을 PDF 페이지 이미지로 대조했다. DSC 승온 시험 5,10,20,40 °C/min, 평행판 점도 시험 승온 10,20,40,60 °C/min 및 전단률 1,2.5,5,10 s⁻¹로 명시된다. 아래 표는 문헌의 적합 계수를 SI 단위로 정리한 것이다. 계수의 단위 변환 이외에 새로 피팅하지 않았다.

| 경화 계수 | Table I 원문 기호/값 | 엔진 단위와 의미 |
|---|---|---|
| m | M = 0.50467 | 무차원 |
| n | N = 1.0207 | 무차원 |
| A1 | A = 1.7751×10³ s⁻¹ | 1775.1 s⁻¹ |
| A2 | B = 1.7746×10⁵ s⁻¹ | 177460 s⁻¹ |
| Ta1 | Ta = 7036.9 K | \(E_1=RT_{a1}\), 약 58.51 kJ/mol |
| Ta2 | Tb = 7037.2 K | \(E_2=RT_{a2}\), 약 58.51 kJ/mol |

| 점도 계수 | Table II 원문 값 | SI 변환 및 의미 |
|---|---|---|
| ns | 0.09683 | 무차원 |
| τ* | 2.000×10³ dyne/cm² | 200 Pa |
| Bη | 6.263×10⁻⁴³ g/(cm·s) | 6.263×10⁻⁴⁴ Pa·s |
| Tη | 4.937×10⁴ K | 49370 K |
| c1 | 1.818 | 무차원 |
| c2 | −5.521 | 무차원 |
| αg | 0.25 | 무차원, 피팅표 값 |

출처: 위 UTAC PDF, 인쇄 p.21 Table I 및 Table II (PDF 3번째 페이지). \(1\ {\rm dyn/cm^2}=0.1\ {\rm Pa}\), \(1\ {\rm g/(cm\,s)}=0.1\ {\rm Pa\,s}\)는 단위 정의에서의 환산이다. \(R=8.314\ {\rm J/(mol\,K)}\)를 사용한 E값은 계산값. Table I의 지수와 Table II의 지수/온도 기호가 같아도 물리량은 다르므로 이름 공간을 분리한다.

[한계/쟁점] Fig.3 그래프의 범례 승온률은 10,58,105,153,200 °C/min으로 보이는 반면 시험 본문은 5,10,20,40 °C/min이라고 한다. Fig.5(b) 그래프의 전단률 축도 실제 시험으로 기재된 1–10 s⁻¹보다 넓다. 저자의 수치 모델 곡선과 직접 측정 범위를 분리할 수 없는 지점은 외삽으로 표시하고, 그래프 범례 전체를 독립 시험 범위로 등재하지 않는다. Fig.4 등온 100–200 °C 곡선 역시 해당 온도에서 모두 독립적으로 실측했다는 근거로 쓰지 않는다. 원시 DSC/레오미터 로그, 데이터별 잔차, 시료 질량·필러 분율, 열 이력과 젤 전환율 0.25의 별도 다주파 실측: not found.

이 사례가 추가하는 것은 단일 MUF Sample A 계수 세트이지 다수 EMC의 통계적 계수 범위가 아니다. 보편적인 \(A_i,E_i,m,n,n_s,\tau_*,B_\eta,c_i,\alpha_g\)의 생산 허용 구간과 grade 간 공분산: not found. 이전 일반 보고서의 다른 계수 집합을 열별로 섞어 단일 가상 재료를 만들지 않는다. 이 값은 unit regression 및 재료 profile import의 기준 사례로만 도입하고 제품 물성 승인은 별도로 한다.

### 4.5 제조사의 권장 조건을 넘어설 때

[관행/실험 보고] UTAC의 Fig.16 공정 민감도 계산은 충전 시간 0.5,1,2 s(해당 재료 젤보다 짧다고 기술) 및 10,20,30 s(젤 근처)를 비교했다. 짧은 구간과 달리 긴 구간에서 void 위치 변화가 크다는 결과를 보고한다. 이것은 수치 해석의 설정값이며 공정별 실측 gel time의 분포가 아니다. 본문은 금형 온도 130,150,170,190,210 °C 비교를 언급하지만 Fig.17 캡션은 130–190 °C 네 개 조건만 표시한다. 실제 공개 그림/본문 불일치로 210 °C 결과를 실측 또는 그림 확인값으로 취급하지 않는다. 출처: 위 UTAC PDF pp.25–26, Fig.16–17.

[제안] 모델 적용 창의 판정을 제품 권장 조건, 시험 도메인, 장비·금형 제약, 형상 근사 조건의 교집합으로 둔다. 정량 문턱은 해당 lot 및 금형에서 확보해야 한다.

| 조건 이탈 | 현장 대응 | 출처 및 제한 |
|---|---|---|
| 저전단 항복 거동, 벽 슬립 | 별도 점도 구성식 또는 특정 유로별 계측 저항 | https://www.iso.org/standard/80003.html ; Autodesk reactive viscosity 2018 위 URL |
| 매우 좁은 갭·범프 불균일, 유동 전면의 재합류 | 다이 위/아래 별도 경로, 필요하면 상세 2D/3D CAE 및 SAT | https://doi.org/10.4071/imaps.319 (Fig.8–13) |
| 진공·벤트 변화 | 공기 압력/유량 경계 및 검사 추가. 하나의 고정 저항으로 흡수 금지 | https://www.besi.com/products-technology/product-details/product/fico-ams-lm/ ; https://doi.org/10.4071/imaps.319 (Fig.10) |
| 충전 전 온도/전단/시간 이력이 시험 밖 | out_of_domain, 물성 시험 추가 | https://www.iso.org/standard/80003.html ; https://www.shinetsu-encap-mat.jp/e/product/03e.html |
| 젤점 이후 및 보압/후경화 | 유동 모델과 이형·잔류 경화·응력 모델을 분리 | https://help.autodesk.com/cloudhelp/2021/ENU/MoldflowInsight-CLC-Analyses/files/molding-processes/reactive-molding-analyses/GUID-40CC6FE1-1730-47EE-8C7E-70A834116141.html |
| 범프 주변 filler segregation 또는 입자 막힘 | 본 모델의 물성 하나로 승인 금지, 필요할 때 별도 실험과 상세 모델 | 보편적인 \(h/d_{\rm particle}\) 승인 임계치 not found; https://www.moldex3d.com/products/software/moldex3d-ic-packaging/ |

## 5. (d) 공개 실험 그림과 데이터의 위치: '그림 있음'과 '재현 가능'은 다르다

### 5.1 UTAC: 두 가지 실제 패키지의 short-shot 및 SAT

| 공개 증거 | 위치 | 알려진 조건 | 재현에 빠진 것 |
|---|---|---|---|
| 형상 및 물성 계수 | 인쇄 p.21 Table I,II, p.22 Fig.6 | test vehicle 1: 다이 0.15 mm, 아래 gap 0.10 mm, mold height 0.53 mm. vehicle 2: 각각 0.15, 0.09, 0.53 mm | 전체 CAD, 게이트/러너 치수 및 공차, 금형 계측 로그 |
| vehicle 1 실물 short-shot | p.22 Fig.7 (PDF 4번째 페이지) T1,T2,T3 | 세 단계 실제 전면 사진과 CAE 대응 그림 | T1–T3 실제 초 단위, shot별 온도/압력/플런저·중단 뒤 열이력 not found |
| vehicle 1 내부 void | p.22 Fig.8, rows 1–4 | SAT 사진과 계산 위치 | SAT 해상도·교정, threshold, 실제 원시 이미지 not found |
| vehicle 2 실물 short-shot | p.23 Fig.10 (PDF 5번째 페이지), T1,T2 | 두 단계 전면, 저자는 높은 진공의 영향을 가능한 원인으로 제시 | vacuum setpoint/actual, 실제 이송 시간 not found |
| vehicle 2 내부 void | p.23 Fig.11; p.24 Fig.13 | CSAM/단면 관련 실제 이미지와 계산 비교 | 원시 픽셀, 검사 반복성, 정량 void 크기 불확도 not found |
| 경화/점도 | p.21 Fig.3,4,5와 Table I,II | 공개 fitted curves 및 적합 계수 | 측정점 원시 표, DSC/레오미터 모델명 및 교정·불확도 not found |

모든 행 원문: https://imapsjmep.org/api/v1/articles/40010-molding-flow-modeling-and-experimental-study-on-void-control-for-flip-chip-package-panel-molding-with-molded-underfill-technology.pdf ; DOI https://doi.org/10.4071/imaps.319 . pp.21–23의 페이지 이미지도 확인했다. Fig.7 및 Fig.10의 상단 열 제목은 실제 배열과 뒤바뀐 것으로 보인다(왼쪽에는 색상 CAE 그림, 오른쪽에는 실물로 보이는 사진). 분류 시 열 제목에 기계적으로 의존하지 말고 그림 자체와 본문 설명을 함께 확인할 것. 이미지 위치·순서를 근거로 삼되 정확한 시간/체적을 발명하지 않는다.

UTAC은 단일 chip 해석 약 50만 mesh, full panel 약 700만 mesh로 설명하며 simplified panel → single package → detailed panel 등의 단계적 해석을 제안한다(Fig.14 및 pp.24,27–29). 이는 TAKT의 저차원 선별 → 상세 확인 전략을 지지하지만, 약 14배의 mesh 수 차이가 곧 14배 실행 속도 차이라는 뜻은 아니다. 실제 소요시간 및 현재 하드웨어 기준 성능: not found. https://doi.org/10.4071/imaps.319 .

### 5.2 장비 업체가 제공하는 경화/젤 그림

| 자료 | 원문 데이터 위치 | 확인한 조건과 활용 | 원자료/불확도 |
|---|---|---|---|
| A.J. Franck, TA Instruments AAN015, 2004 | PDF p.5 Fig.3, p.6 Fig.4 | EMC의 5 °C/min 승온에서 G', G'', 복소점도 및 근사 젤점 그림. Fig.4는 PDMS 다주파 교차의 다른 재료 예. p.5 스크린샷 확인 | 원시 표, EMC grade, 반복수, 측정기 교정 및 정확한 시작온도 not found |
| Whitcomb & Chen, TA Instruments RH103, 연도 미표기 | Fig.1 등온 4개 온도, Fig.2 Arrhenius fit | 상용 2액형 에폭시, 25 mm plate, 초기 gap 1 mm, 0.05% strain, 1 Hz. 근사 gel activation energy 63.6 kJ/mol | EMC 여부 및 제조 grade, 수치 원시 파일, 장비 불확도 not found |
| Mohammed Bouzbib & Elena Moukhina, NETZSCH Application Note 413 (문서 코드 1225) | p.1 Table 1, p.2 Fig.2–3 | DEA 288 Ionic, Idex, 1 kHz, 승온 1,2,3 K/min 이온 점도 곡선. 탄젠트 baseline 및 온도 영향 확인 | 재료가 반도체 EMC라는 증거, 원시 파일, 해당 실험의 교정 불확도 not found |

출처:
- https://www.tainstruments.com/pdf/literature/AAN015_V1c_U_Thermoset.pdf
- https://www.tainstruments.com/applications-notes/gelation-kinetics-from-rheological-experiments/
- https://analyzing-testing.netzsch.com/_Resources/Persistent/c/6/4/6/c6469998652beb50541f96f907ce06662a634f90/AN%20413_Real-Time%20Epoxy%20Cure%20Monitoring%20-%20Kinetics%20Analysis%2C%20Prediction%2C%20and%20Process.pdf

NETZSCH 문서는 공개 PDF 본문을 열었으나 그림 스크린샷은 cache miss. 개별 곡선의 좌표를 추출했다고 주장하지 않는다. TA Fig.3의 복소점도 단위 Pa·s는 정상 전단 점도와 무조건 같다고 가정하지 않는다. 진동 측정의 정의:
$$
\tan\delta=G''/G',\quad |\eta^*|=\sqrt{(G')^2+(G'')^2}/\omega.
$$
\(G',G''\) [Pa], \(\omega=2\pi f\) [rad/s], \(f\) [Hz], \(|\eta^*|\) [Pa·s]. 이 값으로 직접 정상 전단 점도를 대체할 수 있는지 별도 시험한다. 출처: TA AAN015 위 URL; https://www.tainstruments.com/applications-notes/simultaneous-rheology-dielectric-measurements-of-epoxy-curing/ .

참고로 RH103은 등온 젤 시간의 단순 온도 의존성으로 \(t_g=A_g\exp(E_g/(RT))\)를 적합한다. \(A_g\) [s], \(E_g\) [J/mol], \(T\) [K]; 실무에서는 같은 시험 종점의 등온 곡선으로만 평가한다. 그 문서의 63.6 kJ/mol을 고충전 MUF의 경화 활성화 에너지 또는 비등온 젤 적분 계수로 가져오는 것은 금지한다. 이 사례는 값보다 측정법이 중요하다는 근거이다.

### 5.3 데이터 입수와 품질 등급

[제안] 공개 그림은 데이터 품질 C(그림 기반 정성 또는 보조 정량), 시험 조건과 숫자 계수는 B(단위·실험 경계는 있으나 독립 재현에 결측), 교정된 원시 이력과 반복 실험 및 완전한 입력이 있는 경우만 A(검증 후보)로 분류한다. A도 자동 통과는 아니다. UTAC 그림 C, Table I/II B, AAN015 그림 C, 상용 grade의 권장 조건은 B와 구별되는 operating recommendation으로 등재한다. 기존 일반 보고서의 NIST 공개 열량 파일은 별도 경화 검증 자료로 참조할 수 있지만 동일 UTAC MUF 시료라는 증거는 없으므로 결합 모델의 검증에 섞지 않는다. NIST 데이터 https://data.nist.gov/od/id/mds2-2948 ; UTAC https://doi.org/10.4071/imaps.319 .

Moldex3D 고객사 소개는 UTAC가 2009년부터 가상 성형 trial을 운영했다고 설명한다. 이는 기업 사례의 보고이며 독립 대조군이 있는 경제 효과의 증명으로 해석하지 않는다. https://www.moldex3d.com/blog/customer_success/utacs-report-on-molded-underfill-technology-leveraged-on-moldex3d-and-won-best-paper-of-session-in-imaps/ . 상용 소프트웨어는 gate/runner, 충전, void, air vent 및 압력 해석을 별도 기능으로 제공한다. https://www.moldex3d.com/products/software/moldex3d-ic-packaging/ . TAKT의 간단한 충전/젤 모듈이 이 모든 기능을 대체한다고 주장하지 않는다.

## 6. (e) 홀드아웃: 현장 담당자가 실행할 수 있는 판정 계약

### 6.1 공개 자료 홀드아웃의 가능한 범위

[제안] UTAC vehicle 2 Fig.10의 T2 및 Fig.11의 관측값을 향후 독립 평가 담당자가 봉인하고, vehicle 1의 별도 입력/실험 및 Table I,II만 사용하여 모델 구조를 준비한다. 고정된 형상 입력은 die 0.15 mm, underfill gap 0.09 mm, total mold height 0.53 mm이다. 그러나 T2의 실제 시간, 온도, 압력 및 진공 이력 not found이므로 이 상태에서는 정량 홀드아웃 실행 불가. 결과를 보고 시간이나 유량을 역추정한 후 같은 사진을 맞추는 것은 검증이 아니다. 현 공개 자료로는 전면의 진행 순서·상하 경로 분리·void 발생 위치의 정성 비교만 가능하다. 출처: https://doi.org/10.4071/imaps.319 . 본 조사자는 이미 그림을 보았으므로 스스로 완전한 블라인드라고 주장하지 않는다.

공개 데이터의 숫자 보완으로 이전 보고서의 NIST 경화 홀드아웃을 따로 수행할 수 있으나, 이번 시각에서 새로운 동일 EMC/동일 lot의 경화·점도·젤·short-shot·온압 이력 동시 원자료는 not found. 따라서 실제 충전 경쟁 검증을 다음 현장 시험으로 구체화한다.

### 6.2 새로 수행할 현장 blind 시험 — 두 개의 평행 갭을 사용

아래는 [제안] 시험 레시피이며 공개 실험의 실측값이 아니다. UTAC의 갭 크기에서 착안하되 단순 시험 형상으로 축약한다. 실제 장비·금형 안전 승인, 물성 시험 및 독립 pilot으로 측정 가능한 범위인지 확인한 후 평가 레시피를 고정한다. 성형 grade는 동일 lot이며 공개 UTAC Sample A 또는 다른 벤더 제품이라고 추정하지 않는다.

| 항목 | 동결할 입력 / 관측 계약 |
|---|---|
| 형상 | 동일 입구에서 분기하는 두 평행 슬릿, 각각 길이 20 mm, 폭 5 mm; 교정용 gap 0.10/0.10 mm와 검증용 gap 0.10/0.09 mm. 실제 치수 실측값 사용, 각 분기의 vent를 분리. 형상 수치는 제안. 참조: https://doi.org/10.4071/imaps.319 |
| 재료 | 하나의 상용 트랜스퍼 EMC lot. DSC, 레오미터, 다주파 젤, 밀도·열용량을 별도 시험으로 제공. 공급사 recipe와 유효범위 안에서만 시험. |
| 초기 조건 | t=-10 s에서 펠릿 목표 25 °C, 초기 실제 온도·DSC 잔류열 기록. t=-10~0 s 예열. t=0은 플런저 이송 시작. 값은 제안. |
| 금형 이력 | 175 °C 목표, 실제 포트·두 슬릿의 온도 시간 이력을 입력; 온도 안정화 이전의 데이터를 버리지 말고 초기 조건에 반영. 175 °C 선택 참고 https://www.sumibe.co.jp/english/question/product/it-materials/ . |
| 압력 이력 | 각 슬릿 입구의 목표 게이지압: t=0~1 s 선형 0→6 MPa, t=1~20 s 6 MPa 유지, 또는 완전충전 시 종료. 실제 압력 이력으로 예측. 공기 출구는 대기압 유지 및 실측, vent 막힘은 별도 판정. 6 MPa와 20 s는 제안 시험값이지 UTAC/벤더 최적값 아님. |
| 샷 질량 | 두 캐비티 + 별도 실측 runner를 채우기에 충분한 질량을 pilot에서 고정; 실제 g 및 온도별 밀도 제공. 임의 mass로 결과를 조정하지 않음. |
| 반복 및 short-shot | 별도 샷을 2,5,10,15 s에 중단(제안); 각 조건 3회 반복(초기 실험 계획값, 표준 요구 아님). 중단 시점에서의 실제 pressure release 및 후속 이동을 확인. 완전충전 시각, 두 경로의 전면 사진, 각 제품 질량, 독립 말단 압력, 필요 시 단면/SAT 기록. |
| 열 이력에 따른 젤 | 같은 lot의 예열 및 수지 온도 이력을 모사한 별도 레오미터에서 \(t_{g,\mathrm{rheo}}\) 및 DSC 환산 \(\alpha_g\)를 관측. 다른 공급사 hot-plate 수치로 대체하지 않음. |
| 성공 및 경계 사례 | 별도 pilot로 이 레시피가 실제 분류에 유용한지 확인하되 검증 샷은 열람 금지. 가능하면 두 번째 승인 압력/예열 조건에서 젤 근접 또는 실패 사례를 사전 고정. 경계 결과의 공개 전에 모델과 판정 규칙 hash 동결. |

동일 치수/압력 레시피가 어떤 재료에서는 시험 시간 내에 완전히 차고 다른 재료에서는 젤 또는 부족 충전될 수 있다. 이 가능성이 바로 측정 목적이다. 위 계획을 생산 레시피로 적용하거나 실제 안전 한계를 넘어 압력을 올리라는 의미가 아니다. 해당 재료/실험에 대한 고정 실측 이력, 실험 결과, 실제 오차 및 합격 여부: not found. 신규 시험은 미실행이다.

### 6.3 예측량·오차·허용오차를 보기 전에 동결

| 관측량 | 단위 및 분모 | 오차 |
|---|---|---|
| 각 경로의 전면 \(x_i(t_j)\) | mm; CAD 기준 입구에서의 좌표, j는 사전 지정 관측 시각 | \(\hat x_i-x_i\) [mm] |
| 경로별 충전율 \(f_i\) | 실제 유효 캐비티 체적 분모, 일정 갭이면 면적 분율과 일치하는지 확인 | \(100(\hat f_i-f_i)\) percentage points |
| 두 경로의 충전 불균형 | \(D=f_1-f_2\) [1] | \(100(\hat D-D)\) percentage points |
| 충전·젤 시간 | 동일 물리 원점의 s; 미완료는 검열로 기록 | \(e_f=\hat t_f-t_f,\ e_g=\hat t_g-t_g\) [s] |
| 압력 | 독립 말단 센서의 MPa, 입력으로 사용한 입구 센서와 분리 | \(\hat p_{\rm end}-p_{\rm end}\) [MPa] |
| 분류 | 실제 실패를 성공으로 판정한 수 / 실제 실패 샷 수 | false-success rate, 실패 샷이 없으면 undefined |
| 잔류 반응열 | 동일 lot 전체 질량 기준 J/g | \(\hat H_{\rm res}-H_{\rm res}\) [J/g] |

$$
RMSE_x=\sqrt{\frac{1}{N}\sum_{i,j}(\hat x_i(t_j)-x_i(t_j))^2}.
$$
\(N\)은 사전에 정한 유효 경로×시각 관측쌍의 개수; 단위 mm. 반복은 샷 단위 평균과 샷 간 분산을 구분한다. 관측 신호가 없어 비교할 수 없는 샷을 성공으로 대체하지 않는다. 마스크 IoU를 쓰면 분모는 예측·관측 충전 마스크의 합집합 면적(동일 물리 영역 또는 픽셀)이며 표면 면적과 체적·내부 void를 구분한다. 실험 방식의 근거: UTAC Fig.7,8,10,11 https://doi.org/10.4071/imaps.319 .

[제안] 허용오차는 관측을 열기 전에 제품의 최대 허용 미충전량 \(\delta_V\) [mm³], 전면 편차 \(\delta_x\) [mm], 시간 여유 \(\delta_t\) [s], 잘못된 성공판정의 최대 위험 및 의사결정 용도에서 정의한다. 단면 \(w h\) [mm²]가 일정한 슬릿이면 \(\delta_x=\delta_V/(wh)\)로 제품 요구를 변환할 수 있다. 불확도와 요구 공차를 혼합해 더 큰 값으로 느슨하게 만들지 않는다.

ILAC G8:09/2019와 ISO/IEC 17025:2017의 적합 결정 및 측정불확도 체계를 참고하여 다음의 보수적 3상태 규칙을 도입한다(특정 규격의 의무 공식이 아닌 제안).
$$
|e|+U_e\le\delta_{\rm req}\ \Rightarrow\ {\rm pass};\qquad
|e|-U_e>\delta_{\rm req}\ \Rightarrow\ {\rm fail}.
$$
나머지는 indeterminate. \(U_e=k u_e\)는 측정, 독립 입력 전파, 수치오차 등 사전에 정의한 차이의 확장불확도; \(k\) 무차원, \(u_e,e,\delta_{\rm req}\) 단위 동일. 모델 자체의 미지 구조 편향을 계측 불확도에 넣어 통과시키지 않는다. 예를 들어 공학팀이 시험 전 \(\delta_x=1.0\) mm, \(U_e=0.25\) mm를 정했다면 pass는 \(|e_x|\le0.75\) mm이다. 계산 예일 뿐 산업 보편 허용치 또는 실제 계측 결과가 아니다. \(U_e>\delta_{\rm req}\)라면 먼저 계측 능력을 높이거나 판정을 보류한다. 출처: https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.iso.org/standard/17025 .

**계측 불확도 예산에 넣을 항목:** 열전대 교정·응답시간, pressure 채널의 저압 범위 교정 및 증폭기, 샘플링/이벤트 시각 offset, 실제 gap 측량과 열팽창, 중단 뒤 잔여 이동, 이미지 스케일·segmentation 반복성, 반복 샷 변동. 각 항목의 수치화에는 장비별 교정자료가 필요하다. 해당 UTAC 공개 데이터나 신규 시험의 실제 종합 불확도: not found.

사전등록 항목: 재료 lot 및 시험방법 revision, raw file hash, CAD 및 측량 revision, 열/압력/진공 시간축, 학습·검증 분리(shot/lot 단위), 수치 적분 및 시간보간 방법, 목표 관측량, 오류 단위·분모·검열 처리, 공학 허용치, 불확도와 판정 규칙. 단일 샷의 인접 샘플을 랜덤 분리해 독립 홀드아웃이라고 하지 않는다.

## 7. TAKT 구현: 현장과 학술 모델 사이의 간극을 없애는 입력 계약

[제안] 기존 축약 모델에 물성 계수만 넣는 방식보다 다음 세트를 따로 관리하는 것이 이번 실무 시각의 핵심이다.

~~~yaml
model_id: emc_transfer_fill_gel
material_profile:
  supplier_grade: required
  lot_id: required_for_validation
  qc:
    spiral_flow: {value: null, unit: cm, method: null, test_temperature: null,
                  test_pressure: null, cure_time: null}
    gel_hotplate: {value: null, unit: s, method: null, endpoint: null}
  kinetic_model: {params: null, units: null, fit_domain: null, raw_hash: null}
  reactive_viscosity: {params: null, shear_range: null, units: null}
  gel_rheo: {alpha_g: null, method: null, temperature_history: null}
  cure_ejection: {criterion: null, method: null}
tool_profile:
  cad_revision: required
  regions: [pot, runner, gate, cavity_top, cavity_bottom, vent]
  measured_geometry: required_for_validation
  independent_pressure_and_temperature_channels: required_for_validation
  pressure_limit: required
machine_profile:
  plunger_history: required
  control_modes: [speed, position, pressure_limit]
  transfer_pressure_limit: required
  vacuum_history: required_if_applicable
  calibration_refs: required_for_validation
output:
  [fill_by_path, fill_time, gel_time_by_parcel, flow_block_time,
   short_volume, fill_margin, domain_flags, status]
evidence:
  [source_url, raw_file_hash, test_method_revision, measurement_uncertainty,
   holdout_id, judging_contract_hash]
~~~

실제 값이 없는 항목은 null 및 missing evidence로 남긴다. grade가 비어 있으면 generic material을 임의로 넣어 실제 생산 예측이라고 표시하지 않는다. 같은 계수식 구조는 여러 grade에 재사용하되 수치 계수와 유효범위는 별도 version 관리한다. 장비·레시피·수지·형상 변경은 독립적인 변경 원인으로 AMS에 제공한다.

[제안] 세 단계 판정:
1. QC: 성형성/젤 시험이 지정 lot와 방법의 범위 내인지. 벤더 typical은 참고만.
2. 축약 물리: 경화·점도·압력망으로 경로별 충전 및 젤 경쟁 계산, 경계/미판정 상태 노출.
3. 고위험/복잡 사례: 상세 CAE 또는 실제 short-shot 및 SAT로 검증. 양산 승인과 모델 검증을 분리.

실무 근거: Autodesk의 물성 계약 https://help.autodesk.com/cloudhelp/2021/ENU/MoldflowInsight-CLC-Analyses/files/molding-processes/reactive-molding-analyses/GUID-40CC6FE1-1730-47EE-8C7E-70A834116141.html ; UTAC의 단계적 해석 및 실물 비교 https://doi.org/10.4071/imaps.319 ; Moldex3D의 제품 기능 https://www.moldex3d.com/products/software/moldex3d-ic-packaging/ .

시간 적분은 공장 시뮬레이터의 외부 tick과 분리하여 물리 초 단위 substep 또는 사건 탐지로 수행한다. 특히 짧은 충전의 예(UTAC의 수치 연구에서 0.5–2 s) 때문에 외부 tick에만 맞춘 fill/gel 판정을 피한다. 구체적인 모든 EMC에 대한 최적 substep: not found. 시간 간격 절반으로 반복한 수치 수렴과 사건 순서가 허용오차 예산 안에 들어오는지 검증한 뒤 선택한다. 출처(시간 설정 사례): https://doi.org/10.4071/imaps.319 .

## 8. 확립·관행·논쟁의 정리와 조사 제한

- [확립] UTAC 공개 논문에서 독립적인 DSC·레오미터 종류의 시험과 실제 short-shot/SAT 비교가 함께 보고되며, PDF 표에서 하나의 MUF용 계수 세트를 직접 확인했다. 이것은 다른 상용 EMC에 대한 검증이 아니다. https://doi.org/10.4071/imaps.319 .
- [관행] 상용 CAE는 온도·전단·경화도 기반 반응성 점도 및 젤 전환율을 다루며, 제조사는 대표 성형 시간/압력 및 입고 지표를 제공한다. https://help.autodesk.com/cloudhelp/2021/ENU/MoldflowInsight-CLC-Analyses/files/molding-processes/reactive-molding-analyses/GUID-40CC6FE1-1730-47EE-8C7E-70A834116141.html ; https://www.sumibe.co.jp/english/question/product/it-materials/ .
- [한계/쟁점] hot-plate, 토크, 단일 주파수 교차, 다주파수 젤 및 실제 유동차단은 동일 시계 시간이 아니다. 필러와 슬립·항복·복잡 형상을 비롯해 적용 범위를 점검해야 한다. https://www.tainstruments.com/pdf/literature/AAN015_V1c_U_Thermoset.pdf ; https://www.iso.org/standard/80003.html .
- [not found] 동일 상용 EMC grade/lot의 완전한 raw DSC·점도·젤 및 플런저/온압/진공 이력과 실제 short-shot 및 교정 불확도가 전부 공개된 정량 검증 데이터; 보편 계수 범위, 공통 모델 오차 허용치, 생산 장비 내부 제어기의 정확한 동작 및 레시피 export.
- [조사 제한] UTAC p.21–23, TA AAN015 p.5, Kistler p.1의 스크린샷을 확인했다. Nitto 및 NETZSCH PDF 스크린샷과 Autodesk 2018 reactive viscosity 재열기는 접근 오류가 있어 추출 본문 또는 검색 결과에서 확인한 범위만 사용했다. JEDEC 접근 제한, 유료 표준 전문·재현성 상세표·EMMI 원문은 미확보. 모든 표준과 업체에 걸친 완전성은 주장하지 않는다.
- [선택 및 미실행] 위 두 경로 시험 레시피, guard-band 및 품질 등급은 본 연구가 선택한 제안이며 사용자가 별도로 확정한 값이 아니다. 계산 코드를 실행하여 실측 오차를 검증하지 않았고, 새 장비 실험도 수행하지 않았다. 따라서 최종 판정은 **축약 모델과 실무 자료 계약 채택 후보 / 동일 lot 독립 검증과 양산 승인 보류**이다.

## 9. 이 시각이 우리 사례에 바꾸는 것 → 출처

| 변경 권고 | 직접 근거 URL |
|---|---|
| 재료별 QC spiral flow와 hot-plate gel time을 생산 유동 모델의 물성 계수와 분리 | https://store.astm.org/d3123-25.html ; https://store.astm.org/d0731-22.html ; https://patents.google.com/patent/CN108140620B/en |
| 잘못된 젤 시험 표준의 사용 차단(폐지 또는 도료/phenolic resol용) | https://store.astm.org/d2471-99.html ; https://store.astm.org/d4217-25.html ; https://www.iso.org/standard/25105.html |
| 제품별 성형 시간 및 PMC, 온도·압력을 recipe profile에 넣고 보편 기본값으로 합치지 않기 | https://www.sumibe.co.jp/english/question/product/it-materials/ ; https://www.shinetsu-encap-mat.jp/e/product/03e.html ; https://www.nitto.com/eu/fr/others/products/semicon/molding/l_semicon/file/l_semicon_001_pdf_NT8526.pdf |
| 장비 압력·온도·진공·플런저 제한을 재료 데이터와 별도로 저장 | https://www.besi.com/products-technology/product-details/product/ams-x/ ; https://www.besi.com/products-technology/product-details/product/fico-ams-lm/ ; https://www.besi.com/products-technology/product-details/product/fico-ams-i/ |
| 압력·온도 센서 전체 측정계의 교정과 저압 유효 범위 확인 | https://kistler.cdn.celum.cloud/SAPCommerce_Download_original/000-536e.pdf ; https://webstore.iec.ch/en/publication/2521 ; https://www.iso.org/standard/17025 |
| UTAC Table I,II를 단위·부호 보존한 독립 재료 profile import 사례로 채택 | https://doi.org/10.4071/imaps.319 ; https://imapsjmep.org/api/v1/articles/40010-molding-flow-modeling-and-experimental-study-on-void-control-for-flip-chip-package-panel-molding-with-molded-underfill-technology.pdf |
| gelation conversion과 ejection conversion을 별도 상태로, 항복 거동 시 다른 점도식으로 전환 | https://help.autodesk.com/cloudhelp/2021/ENU/MoldflowInsight-CLC-Analyses/files/molding-processes/reactive-molding-analyses/GUID-40CC6FE1-1730-47EE-8C7E-70A834116141.html ; https://help.autodesk.com/cloudhelp/2018/ENU/MoldflowInsight-Reference/files/GUID-1DAE9674-54CF-49E9-9F8E-FA623A917C9D.htm |
| 슬릿 및 회전 점도 시험의 적용 도메인과 저전단/벽 슬립 점검 | https://www.iso.org/standard/80003.html ; https://www.tainstruments.com/pdf/literature/AAN015_V1c_U_Thermoset.pdf |
| 다주파 기계 젤점, 근사 젤점 및 DEA 경화 지표를 별도 저장 | https://www.tainstruments.com/applications-notes/gelation-kinetics-from-rheological-experiments/ ; https://www.tainstruments.com/pdf/literature/AAN015_V1c_U_Thermoset.pdf ; https://analyzing-testing.netzsch.com/_Resources/Persistent/c/6/4/6/c6469998652beb50541f96f907ce06662a634f90/AN%20413_Real-Time%20Epoxy%20Cure%20Monitoring%20-%20Kinetics%20Analysis%2C%20Prediction%2C%20and%20Process.pdf |
| 다이 상하 경로 분리 및 short-shot+SAT 검증, 그림과 실제 원자료의 증거 등급 구분 | https://doi.org/10.4071/imaps.319 ; https://www.moldex3d.com/products/software/moldex3d-ic-packaging/ |
| 홀드아웃 기준 및 계측 불확도를 실험 전에 고정하고 미판정 허용 | https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.iso.org/standard/17025 |
