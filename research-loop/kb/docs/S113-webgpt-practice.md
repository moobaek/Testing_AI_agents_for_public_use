---
id: S113-webgpt-practice
question_id: S113
domain: semiconductor-processes
source: webgpt-practice
title: 웨이퍼 절단 조건과 가장자리 깨짐
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_DICING 행의 공정 모델·실측 연결 한계
---
# S113 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼 블레이드 다이싱 가장자리 치핑 — 생산 레시피, 계측, 검사 규격 중심의 축약 모델

조사일: 2026-11-29. 대상: TAKT 반도체 제조 시뮬레이터의 다이싱 공정 어댑터 및 검증 라이브러리.

## 1. 결론: 생산 적격성이 확인된 레시피별 치핑 위험 모델부터 구축

기존 일반 조사본을 GitHub master에서 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S113/webgpt.md (blob SHA 81dd00a2c61a5aa5036af8aa43f2a5c5e1a24a4f). 그 보고서의 미변형 절삭두께, 취성 파괴식, Poisson/Weibull 후보, 탄성 기초 모델 및 논문 데이터 재현을 되풀이하지 않는다. 이번 문서의 중심은 현장에 존재하는 레시피 승인, 블레이드 상태, 테이프 성적서, kerf check, 다이 검사와 출하 판정이다.

**핵심 권고:** 단결정 Si의 기계식 절단을 대상으로, 생산 레시피와 공구·지지 상태에 조건부인 **거리 기반 치핑 폭 구간별 발생률 모델** 또는 **표준 길이당 경험적 최대 폭 분포 모델**을 먼저 구현한다. 표면별로 계측 가능한 결과와 실제 회로 보호 영역의 침입 여부를 출력하고, 검사기의 검출 특성은 물리 모델과 분리한다. 물리 이론은 변수 선정과 적용 범위 제한을 돕는 보조 모델로 유지한다. 확률식은 본 보고서의 구현 제안이지 벤더 표준식이 아니다.

근거는 다음과 같다.

- **공통 실무를 뒷받침하는 직접 사례:** DISCO의 2020년 기업 보고서는 고객 실물 시험절삭으로 공구·회전·이송·급수 방향과 온도·고정 조건을 선택하는 업무를 설명하며 당시 약 260명, 연간 5,000회 이상의 시험절삭을 보고한다. 회사 자체 보고이지 산업 전체 통계는 아니다. https://www.disco.co.jp/eg/ir/library/doc/dar/dar2020.pdf
- **생산 검사 규격의 직접 사례:** STMicroelectronics의 Imaging 제품은 재구성 웨이퍼의 전수 자동 광학검사와 이상 발견 시 사람의 재판정을 명시한다. 치핑 허용은 회로 주변 링과의 위치 관계도 고려한다. https://www.st.com/resource/en/technical_note/tn1497-reconstructed-wafer-specifications-for-visual-inspection-and-packing-stmicroelectronics.pdf
- **조건부 실측:** DISCO ZH05의 Si 실험은 블레이드 농도, 마모, 초기 안정화에 따라 하면 치핑의 집계 지표가 달라지는 것을 보여 준다. https://www.disco.co.jp/eg/products/blade/zh05.html
- **미확립/not found:** ISO/IEC/SEMI/VDA/VDI/ASTM/SAE에서 Si blade dicing의 보편적 치핑 크기 분포, tape modulus에서 치핑 폭으로의 전달계수 또는 모든 고객·장비에 통용되는 불량 폭/모델 허용오차를 정한 규격은 이번 공개 검색에서 not found. 각 기관에 그러한 자료가 존재하지 않는다는 뜻은 아니다.

가정: 일반적인 tape-frame 장착, 물을 사용하는 회전 다이아몬드 블레이드, 직선 스트리트 절삭. 실제 TAKT 제품의 웨이퍼 두께, street/guard 구조, 설비 기종, 시간 간격 및 불량 허용치가 지정되지 않았으므로 이를 임의로 확정하지 않는다. 공정의 물리 시간은 초 단위로 저장한다. SiC, GaAs, 유리, 레이저, DBG, 복합 low-k/금속 적층은 다른 recipe family로 취급한다. DISCO의 절단 방식 구분: https://disco.co.jp/eg/solution/library/dicing/basic.html

### 1.1 증거 등급과 조사 제한

| 구분 | 의미 | 이번 조사에서의 사용 |
|---|---|---|
| S | 표준 발행기관의 원문/공식 범위 | 계측 정의, 품질 판정 틀. 유료 전문을 읽지 않은 경우 공개 범위만 인용 |
| V | 생산자·장비·소모품 회사의 기술자료 | 특정 조건의 시험결과, 장비 사양, 운영 관행; 광고 수치가 보편 법칙은 아님 |
| P | 제조사 공개 특허 실시예 | 특정 재료·레시피의 재현 후보와 계측법; 독립 검증 또는 양산 성능 보증이 아님 |
| F | 현장 서비스/공용 팹의 SOP | 해당 시설의 절차 및 설정범위; 산업 전역의 규범이 아님 |
| D | 본 보고서 설계 제안/계산 | 출처의 적용 목적을 근거로 별도 제안하며 아직 검증되지 않음 |

ISO 22514-7의 2026년판과 ISO 10012의 2026년판은 공식 공개 페이지에서 발행 상태를 확인했다. 유료 표준 전문, 고객별 품질 계약서, 벤더 내부 시험절삭 원장 및 교정 성적서는 확보하지 않았다. 문헌을 읽은 뒤 설계한 검증 절차를 기존의 블라인드 검증 성공으로 주장하지 않는다. 딥리서치 도구는 사용하지 않았다.

## 2. (a) 공정 경계와 작업자 관점의 입력 계측

### 2.1 공정 이벤트 계약

Fraunhofer ENAS의 dicing 서비스 안내는 테이프 장착, 필요시 표면 보호, 진공 척과 정렬, 레시피 입력, 자동 절단의 순서를 설명한다. DISCO 장비 안내는 Z축별 kerf check 및 절단수 유량의 설정·감시를 소개한다. https://www.enas.fraunhofer.de/en/departments/SP/services/dicing.html ; https://disco.co.jp/eg/products/dicer/dfd6340.html

이를 TAKT에 적용하는 제안은 다음과 같다.

| 이벤트 | 상태 입력 | 상태 변화/출력 |
|---|---|---|
| incoming | wafer ID, 두께 지도, 회로/스트리트 CAD, 기존 결함 | 검사 기준선 및 좌표 확정 |
| mount/align | tape ID/lot, lamination 조건, 척 진공, 프레임, 노치 | 지지 조건 및 정렬 변환 확정 |
| setup/precut/dress | 공구 ID, 외경·폭·노출량, 결합재, 누적 거리, 드레싱 | 공구 상태 갱신, 교체/정비 시간·비용 |
| Z1/Z2 cut | 실제 위치·속도·회전·깊이·급수 이력 | 기하학적 절단 진행, 표면/측면별 결손 및 균열 사건 |
| clean/dry | 세정·건조 상태 | 관측 준비, 절단 손상과 세정 중 손상 구분 |
| on-tape inspection | kerf 영상, AOI recipe, 검사 대상 | 치핑 분포, 미검출 여부, wafer/die map |
| UV/expand/pickup | UV dose, 팽창, 핀 및 픽업 이력 | 별도 파손·die fly·픽업 실패; 절삭 결과에 소급 귀속 금지 |
| post-pick inspection | 측면/하면 영상, 필요시 굽힘강도 | 최종 분류 및 다음 공정으로 전달 |

DISCO의 DIS100은 픽업 후 측면의 두께/상하면 치핑 및 뒷면 거칠기, 옵션에 따른 굽힘 강도 평가를 제공한다. 따라서 절단 직후와 픽업 후 관측을 동일한 라벨로 섞지 않는다. https://www.disco.co.jp/eg/products/inspection/dis100.html

DISCO의 full cut은 고정재까지 절삭하고, half cut은 기판 일부를 제거한다. 후자는 DBG의 별도 공정 흐름에 사용될 수 있다. 동일한 die 면에서 여러 pass의 영향을 중복 집계하지 않도록 pass ID를 부여한다. https://disco.co.jp/eg/solution/library/dicing/basic.html

### 2.2 입력 및 계측 수단

아래 측정 절차의 구체적 센서 조합·로그 구조는 설계 제안이다. 장비 사양값과 실제 센서 측정값, 교정 불확도를 각각 보존한다.

| 입력/기호 | 단위 | 현장 계측 및 데이터 계약 | 근거 |
|---|---|---|---|
| 국소 웨이퍼 두께 T_w(x,y), TTV | µm | 장착 전 비접촉 두께측정; 좌표 변환 후 국소 Z 기준에 사용. 초박형/적층은 별도 적격성 확인 | https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning |
| 위치 x,y,z, 채널·방향 | mm, degree | wafer center 및 노치 등 기준으로 map과 이미지 정합; z의 원점은 공정별 명시 | https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system |
| 블레이드 외경 D, 내경 D_i, 폭 b, 노출량 e | mm/µm | 모델명·lot·실측 치수와 사용 후 치수 분리, 원주 위치별 폭/런아웃, 비접촉 setup 또는 교정된 측정기 | https://www.disco.co.jp/eg/products/blade/nbczh.html ; https://disco.co.jp/eg/products/dicer/dfd6340.html |
| 연마재 mesh, 농도 C, bond | 표기 등급 | SKU의 mesh 및 농도와 실측 입도·활성 입자 수를 다른 필드로 저장; 동일 mesh를 동일 입자 형상으로 간주 금지 | https://www.disco.co.jp/eg/products/blade/zh05.html |
| 스핀들 n, 이송 v, 실제 경로 x(t) | rpm, mm/s, mm | 명령값과 encoder/tachometer 피드백, 접촉 여부, 속도 가감속 기록; 위치와 영상 동기화 | https://disco.co.jp/eg/support/manual_dl/shopping/sample/UHFSTEA054A__.PDF |
| 깊이 a, tape penetration p | µm | wafer 상면, blade 외경/Z setup, tape 접착층·지지층의 기준면을 각각 정의; 단면 또는 시험편으로 확인 | https://disco.co.jp/eg/solution/library/dicing/basic.html ; https://patents.google.com/patent/US20140322528A1/en |
| 절단수 Q_cut, 스핀들 냉각수 Q_sp, 온도·압력 | L/min, °C, MPa | 별도 유체 회로별 유량계·온도계·압력계, 필요시 채취 부피/시간으로 교차 검증. 노즐 위치와 양측 유량도 기록 | https://disco.co.jp/eg/support/manual_dl/shopping/sample/UHFSTEA054A__.PDF ; https://disco.co.jp/eg/products/accessory/dtu162.html |
| 테이프 지지층/접착층 두께 t_f,t_a | µm | 공급사 성적서와 실측값; DAF 존재 여부 및 두께 별도 | https://www.adwill-global.com/en/tape/dicing-d-detail.html ; https://www.furukawaelectric.com/uvtape/en/technology/dicing.html |
| 박리력 P, 접착층 G', G'' | N/25 mm 또는 Pa | 박리각·속도·기판·UV 이력, 동적 전단 시험의 온도/주파수. 박리력에서 강성을 계산하지 않음 | https://store.astm.org/standards/d3330_d3330m ; https://patents.google.com/patent/JP4550680B2/en |
| 공구 상태 | m, line, µm, A | 누적 실제 재료 접촉 길이, pass 수, 공구 노출/마모, 드레싱 및 pre-cut 이력, 스핀들 부하(물만 흐를 때의 기준 부하 포함) | https://www.disco.co.jp/eg/products/blade/zh05.html ; https://www.disco.co.jp/eg/solution/library/dicing/dicing_thin.html |
| 검사 recipe | µm/pixel, 검사면, 검사 위치 | 광학계·조명·렌즈·초점·threshold·기준선·검사 영역과 영상 처리 버전 | https://www.disco.co.jp/eg/products/manual_dl/book_kerfcheck.html ; https://hu-brain.co.jp/en/products/visual-inspection-equipment-for-wafer-chips-after-dicing/ |

측정 변수의 기본 관계(정의/단위 변환):

$$
v_s=\pi D n/60,\qquad f_{\rm rev}=60 v/n,\qquad \Delta L=\int_t^{t+\Delta t}I_{\rm cut}(s)|v(s)|\,ds.
$$

여기서 D[m], n[rpm], v_s[m/s], v[mm/s], f_rev[mm/rev], I_cut은 재료와 접촉하는 동안 1인 무차원 지시자, ΔL[mm]. f_rev는 단순한 회전당 이송거리이지 입자당 절삭두께가 아니다. n=0인 상태에서 f_rev를 계산하지 않는다.

완전 관통 절삭의 단순 수직 기하:

$$
p=a-T_w,\qquad r_p=p/(t_a+t_f).
$$

a와 T_w는 동일 상면 기준의 µm. 별도 DAF/보호층이 있는 경우 실제 층별 두께를 빼야 하며 p가 음수면 미관통이다. 특허의 base-film surface 기준 20 µm와 tape top 기준 30 µm는 기준이 다르므로 변환하지 않고 합치면 안 된다. https://patents.google.com/patent/US20140322528A1/en ; https://patents.google.com/patent/WO2016111283A1/en

$$
Q_{\rm measured}=60V_{\rm collected}/\Delta t,\qquad
V_{\rm cut}=\int Q_{\rm cut}(t)\,dt/60 .
$$

수집 부피 V_collected[L], 수집시간 Δt[s], 유량 Q[L/min], 사용 부피 V_cut[L]. 스핀들 냉각수·세정수·절단수의 순환 유량과 보충수량은 다른 장부에 기록한다. 순환 시스템의 사례: https://disco.co.jp/eg/products/accessory/dtu162.html

**검사기 인식 문제:** DISCO의 kerf check 안내는 블레이드 폭에 맞는 kerf 폭 검색 범위, 반사 때문에 어둡게 보이지 않는 kerf, TEG나 웨이퍼 끝에서의 검사 위치를 확인하도록 한다. 따라서 kerf check 실패 이벤트가 곧 실제 파손 이벤트를 의미하지 않는다. https://www.disco.co.jp/eg/products/manual_dl/book_kerfcheck.html

## 3. (b) 현장 규격, 치핑 지표, 축약 방정식

### 3.1 표준과 품질 규격의 역할 구분

| 문서/발행처·연도 | 확인된 적용 내용 | TAKT에 적용할 사항 및 범위 제한 |
|---|---|---|
| SEMI M20-0215 (2021 재승인), wafer coordinate system | 웨이퍼 물리 좌표와 site/pattern/yield map의 연결 | 결손 위치, 칩 ID, 회로/링의 변환; z 기준면 별도. https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system |
| SEMI MF1530-0707 (2024 재승인) | 깨끗하고 건조한 wafer의 비접촉 두께·평탄도; 대략 100 µm 이상, 직경 50 mm 이상 | 25 µm 초박형에 적격성 없이 적용 금지. 기존 일반 보고서와 겹치므로 적용범위 확인만 재인용. https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning |
| IEC TR 62258-3:2010, good practice in handling, packing and storage | 다이 취급/보관의 권고 기술보고서; 기존 일반 조사본이 검토 | 절단과 취급 손상 분리; 보편적인 치핑 분포 표준은 아님. https://webstore.iec.ch/en/publication/6666 |
| ASTM E1951-14(2019), microscope magnification calibration | 현미경의 배율·사진/영상 및 레티클 교정, 기준 척도의 추적성 | 실측 이미지의 µm/pixel 교정 절차 근거. 전문 유료. https://store.astm.org/standards/e1951 |
| ISO 10012:2026 (2판) | 측정 결과의 신뢰성과 목적 적합성을 관리하는 측정관리 시스템 | 계측기 ID, 교정상태, 측정 이력 및 승인 관리. https://www.iso.org/standard/10012 |
| ISO 22514-7:2026 (3판) | 측정시스템/공정의 특정 측정업무 적합성 평가, CMS/CMP 또는 QMS/QMP | 치핑 폭과 같이 정의된 측정량에 MSA; 단순 1차원 측정 중심이므로 영상 분할/복합 좌표는 추가 검증. https://www.iso.org/standard/89276.html |
| ISO 14253-1:2017 (2023 확인) | GPS 치수 검사에서 측정 불확도를 고려한 적합/부적합 판정 | 개별 치핑 폭이 합의한 치수 사양인 경우의 판정 원칙으로 활용; 반도체 전용 규격 아님. https://www.iso.org/standard/70137.html |
| JCGM 106:2012, BIPM | 측정 불확도와 생산자·소비자 오판 위험을 고려한 적합성 평가 | 불량 판단과 불확실 판정을 분리. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| MIL-STD-883-2 Change 1 (2022), Method 2010.14 (2014), §3.1.3 | 군용 microcircuit의 scribing/die 결함 검사 | 활성 회로 침입·금속 근접·균열 방향/길이 판정; commercial 모든 제품에 적용 금지. https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf |
| STMicroelectronics TN1497 Rev.3 (2024), §1 Table 1 | Imaging 제품의 재구성 wafer AVI 기준 | 제품별 guard geometry와 앞/뒤면 별도 기준을 모델에 연결. https://www.st.com/resource/en/technical_note/tn1497-reconstructed-wafer-specifications-for-visual-inspection-and-packing-stmicroelectronics.pdf |

VDA/VDI/SAE의 다이싱 치핑 물리계수, JEDEC/SEMI의 보편적 절삭치핑 합격 폭, ISO가 정한 치핑 분포의 Weibull shape: not found. 이 공정에서 직접 필요한 규격 대신 단순히 표준 명칭을 추가하는 것은 피한다.

### 3.2 실제 제품 판정 기준은 하나의 µm 수치가 아니다

**ST 사례(V):** STMicroelectronics, 2024, Technical Note TN1497 Rev.3, p.2, Fig.1 및 Table 1. Imaging 제품의 재구성 wafer에 대해 100% AVI를 하고 기준 초과 관측이 있으면 wafer를 보류하여 작업자가 검토한다. 상면은 aluminum delimiting ring 바깥의 4 µm guard band 침입이 불합격 조건이다. 이 4 µm는 blade의 kerf edge에서부터 허용되는 보편적 치핑 폭이 아니다.

하면 항목은 원문이 문자 그대로 Z 깊이 ≤75 µm, Y 폭 ≤30 µm를 reject라고 쓴다. PDF 페이지 이미지를 확인해도 같은 부등호이다. 일반적인 최대허용 결손 개념과 모순될 수 있으나 임의로 ≥로 바꾸지 않는다. 좌표·부등호의 의도는 발행자 확인이 필요하며 이번 조사에서 not found. 그 전에는 해당 하면 판정 규칙을 비활성화한다. X 방향을 중요하지 않다고 기재한 것 역시 이 제품 문서에 한정한다. 출처: https://www.st.com/resource/en/technical_note/tn1497-reconstructed-wafer-specifications-for-visual-inspection-and-packing-stmicroelectronics.pdf

**MIL 사례(S):** 미국 국방부 DLA 배포 MIL-STD-883-2 Change 1, Method 2010.14 §3.1.3, method 내부 p.24. Class S와 B 모두 활성 회로 영역 내 chipout/crack을 제한한다(문서의 예외 및 적용조건 있음). 예로 Class S의 균열 길이 3 mil 및 동작 금속 근접거리 0.25 mil 기준과 Class B의 균열 5 mil 기준이 다르다. 1 mil = 25.4 µm이므로 76.2 µm, 6.35 µm, 127 µm이다. 이 수치는 균열 길이 또는 근접거리 기준이지 절삭 가장자리 치핑 폭 사양이 아니다. 출처: https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf (본문 열람; PDF 페이지 이미지 요청은 cache miss).

실제 다이 처리업체 Micross는 군용 IC 검사에 Method 2010, discrete device 검사에 MIL-STD-750의 Methods 2072/2073을 사용하는 관행, AOI와 수동 현미경 검사 서비스를 설명한다. https://micross-2023-wf.luxson.com/die-and-wafer-solutions/wafer-processing/visual-inspection

**모델에서의 기하학적 판정안(D):** 절삭면상의 정상 기준 경계 B_s, 결손 영역 C_i, 회로/guard 영역 G를 저장한다.

$$
w_i=\max_{x\in C_i}d_\perp(x,B_s),\qquad
r_i=1[C_i\cap G\ne\varnothing].
$$

w_i[µm]는 다이 내부 방향의 최대 침입 폭, d_perp[µm]는 기준선에 대한 내부 방향 거리, r_i는 보호 영역 침입 여부. 균열은 면적 0인 선 또는 3차원 결함으로 별도 저장한다. 고정된 guard 여유 m_s[µm]인 직선 구간에서는 w_i≥m_s를 단순화된 판정 후보로 쓸 수 있으나 경계와 불등호는 제품 계약에 따라 결정한다. 근거: ST TN1497 Fig.1/Table 1 및 MIL Method 2010.14(위 URL).

### 3.3 관측량과 분모

| 지표 | 정의 | 단위와 분모 |
|---|---|---|
| 치핑 사건 수 | N_{f,s} | 개; 지정 표면 f와 가장자리 s의 관측 마스크 안에 있는 독립된 결손 |
| 사건 밀도 | N_{f,s}/L_{f,s} | 개/mm; 실제 검사한 edge length의 합 |
| 개별 폭의 경험 CDF | F_obs(w)=Σ_i 1(w_i≤w)/N | 무차원, 검출된 사건 N; N=0일 때 미정의 |
| 구간 최대 | M_j=max(w_i) | µm, 고정된 검사 길이 L_0의 구간 j; 미검출일 때 M_obs=0 및 censor flag |
| 네 변 평균 최대 | A_j=(M_{j,1}+M_{j,2}+M_{j,3}+M_{j,4})/4 | µm, 완전히 관측된 한 다이 네 변 |
| 표본 평균 | y=Σ_j A_j/N_d | µm, 검사한 다이 N_d |
| 공정 관리 지표 | y_3=mean(Y)+3s_Y | µm; 원자료 Y 및 표본 SD 계산 규칙 확인 필요 |
| 치핑 불량률 | N_fail/N_inspected | 비율; 다이 단위, 검사 제외/미검출을 별도 표기 |
| die fly | N_lost/N_expected | 비율; 예상 다이 중 탈락, 치핑 불량률과 구분 |
| pickup 성공률 | N_success/N_attempt | 비율; 픽업을 실제 시도한 다이 |

위 정의는 TAKT 측정 계약이며, 아래 벤더의 상이한 집계량을 비교하기 위한 것이다. Furukawa 특허 JP2006282794A는 네 변의 최대치 평균을 다시 50개 칩에서 평균하는 방식을 사용한다. Denka WO2016111283A1은 50개 픽업된 칩의 뒷면 네 변을 검사하고 최대 결손의 크기 등급을 사용한다. DISCO ZH05 차트의 표기는 Xbar+3s이다. 원자료의 단위/분모가 공개되지 않은 차트에 일반적인 정의를 적용하더라도 확인 전 동일 관측량으로 간주하지 않는다. https://patents.google.com/patent/JP2006282794A/en ; https://patents.google.com/patent/WO2016111283A1/en ; https://www.disco.co.jp/eg/products/blade/img/zh05_2.png

### 3.4 제안 1: 구간별 경험적 발생률(원본 AOI 사건 데이터가 있을 때)

기존 보고서의 parametric point-process 모델과 호환되되, 아직 분포 모양이 확인되지 않은 생산 초기에는 폭 bin을 먼저 사용한다. 고정된 검출폭 이상의 b_k=[l_k,u_k) [µm], 면 f, 승인 recipe r, 상태 z에서 누적한 학습 길이 L_{rfz}[mm]와 bin별 사건수 N_{rfzk}[개]로

$$
\widehat\lambda_{rfzk}=N_{rfzk}/L_{rfz}\quad[\mathrm{개/mm}].
$$

한 time step에서 새로 절삭한 가장자리 길이 ΔL[mm]에 대해

$$
\mathbb E[\Delta N_{fk}]=\widehat\lambda_{rfzk}\Delta L .
$$

검출된 폭에 대해 조건부 빈 비율 p_k=N_k/ΣN_k. bin별 발생률을 사용하면 Weibull/lognormal을 사전 확정할 필요가 없다. 데이터에 독립 희귀 사건 근사가 적합하다는 시험을 통과했을 때만 ΔN_k~Poisson(λ_kΔL)로 샘플링한다. w_lim이 bin 경계와 정확히 일치할 경우 그 이상 bin의 λ 합을 Λ_>라 하면 제안 모델의 초과 사건 확률은

$$
P_{\rm exceed}=1-\exp[-\sum_j \Lambda_{>,j}\Delta L_j].
$$

bin 안의 임계폭에서는 bin 내부 분포가 없으므로 초과확률 상·하한만 계산한다. 동일 cut이 만드는 양쪽 edge의 결함이 상관될 수 있으므로 독립이 검증되지 않으면 두 edge를 별도 독립 다이로 증식시키지 않는다. 필요시 wafer/lot 단위의 경험적 block resampling을 사용한다. 이 식은 확률 가정의 귀결이며 산업 표준의 지배방정식이 아니다. 근거가 되는 현장 관측 방식: Camtek post dicing https://www.camtek.com/solution/post-dicing/ 및 Furukawa JP2006282794A https://patents.google.com/patent/JP2006282794A/en

### 3.5 제안 2: 검사 구간 최대치의 경험분포(최대값만 있을 때)

검사 길이가 같은 L_0[mm]의 양의 구간 및 무검출 구간에 대해

$$
\widehat G_{rfz}(m)=\frac{1}{J}\sum_{j=1}^J 1[M_j\le m].
$$

J는 관측구간 수이고 검출한계 및 측정면이 동일해야 한다. 시뮬레이터 틱에서 구간 길이 L_0가 찰 때 해당 경험분포를 표본추출하고 부분 구간을 상태로 유지한다. 동일 wafer의 여러 구간이 독립이 아닌 경우 실제 joint block을 표본추출한다. 독립이고 동일 조건인 J개 구간을 합칠 때만 Pr(M_total≤m)=G(m)^J이다. 길이가 다른 최대값은 원자료 없이 변환하지 않는다. 누적 거리에 따른 상태 전이는 4절에서 다룬다.

공개 ZH05 그림처럼 Xbar+3s만 있는 경우에는 λ, G, 불량률을 역산할 수 없다. 우선 y_3 자체를 보조 관측량으로 예측하는 recipe lookup 또는 회귀만 허용한다. y_3는 정규성 검증 없이 99.7% 분위수나 최대치로 해석할 수 없다. 입력 이력과 면별 집계량의 일치가 먼저다. 벤더 그래프: https://www.disco.co.jp/eg/products/blade/img/zh05_2.png

### 3.6 테이프 효과 — 측정 물성과 회귀 효과의 분리

현장의 tape 선택은 절단 시 다이 고정, UV 전후 박리, 얇은 웨이퍼 또는 금속 뒷면과의 적합성을 함께 고려한다. LINTEC과 Furukawa의 공급사 자료는 여러 제품군을 구분한다. https://www.adwill-global.com/en/tape/dicing-d-detail.html ; https://www.furukawaelectric.com/uvtape/en/technology/dicing.html

박리력의 폭 정규화는 단순 변환이다.

$$
P_\ell=F_{\rm peel}/b_{\rm specimen}.
$$

F_peel[N], b_specimen[m], P_l[N/m]. N/25 mm의 수치는 40을 곱하여 N/m; mN/25 mm의 수치는 0.04를 곱하여 N/m. 접착력은 전단 탄성률 G'[Pa]가 아니므로 단위가 다르다. 실제 공정에서 붙이는 기판, UV 상태, 각도, 속도, 온도를 고정한다. 표준: https://store.astm.org/standards/d3330_d3330m

동적 전단의 물성 정의(선형 점탄성, 정현파 입력의 측정량):

$$
\gamma=\gamma_0\sin\omega t,\quad \tau=\tau_0\sin(\omega t+\delta),
\quad G'=(\tau_0/\gamma_0)\cos\delta,\quad G''=(\tau_0/\gamma_0)\sin\delta .
$$

γ는 전단변형률, τ[Pa]는 응력, ω[rad/s]는 각주파수, δ[rad]는 위상차. Furukawa JP4550680B2는 1 Hz, 5°C/min, ARES 전단 방식으로 접착제 G'를 측정한 후 70°C 값을 비교했다. https://patents.google.com/patent/JP4550680B2/en

본 보고서의 제안은 tape_id/lot를 먼저 범주형 효과로 유지하고, 여러 물성 수준에서 독립 실험이 있을 때에만

$$
\log(\lambda_{fk}/\lambda^*_{fk})
=\beta_{P,fk}\log(P_\ell/P^*)+
\beta_{G,fk}\log(G'/G^*)+
\beta_{p,fk}(r_p-r_p^*)+\beta_{a,fk}\log(t_a/t_a^*)
$$

등의 부분 모델을 적합하는 것이다. 별표는 동일 기준 recipe의 양수 값, β는 무차원 경험계수. 상/하면의 계수는 다를 수 있으며 부호를 강제하지 않는다. 본 식의 β 범위, UV 후 G'를 UV 전 절단에 사용할 수 있는 변환계수, 박리력에서 치핑 폭으로의 보편적 함수: not found. 계수가 없으면 tape 범주별 empirical table의 직접 측정 이외에는 예측하지 않는다.

## 4. (c) 현장 수치와 실제 적용 창

### 4.1 장비 입력 가능 범위, 실제 사례 범위, 적격 운전 범위는 다르다

| 출처·기종·조건 | 공개 수치 | 해석 |
|---|---|---|
| DISCO DAD341/DAD381 Technical Reference, 2002-05, DAD341 A-4/A-8 | X축 입력 0.1–400 mm/s, wheel coolant 설정 0.2–4.0 L/min(cover 의존), 공급 압력 0.3 MPa ±0.01 MPa, 실온+2°C ±1°C; 별도의 spindle coolant 1.5 L/min | 하드웨어 입력/유틸리티 사양. 치핑 최적 범위 아님. https://disco.co.jp/eg/support/manual_dl/shopping/sample/UHFSTEA054A__.PDF |
| DISCO DTU162 | spindle 냉각수 6 L/min, cutting water 10 L/min; 정확도 보증에 필요한 냉각수 20–25°C, 절단수 20–27°C 및 스핀들 설정과 2°C 이내 | 온도조절/순환 장치의 라인 사양이며 개별 노즐의 유량 아님. https://disco.co.jp/eg/products/accessory/dtu162.html |
| Fraunhofer ENAS, DAD-2HTM/DFD6340 서비스 | blade 2–3 inch, 두께/절단 폭 선택 15–500 µm, 기판 최대 약 4 mm, 정렬 정확도 1–2 µm | 여러 재료와 연구·시제품 서비스 조건. 특정 Si recipe의 허용치 및 광학 치핑 계측 불확도가 아님. https://www.enas.fraunhofer.de/en/departments/SP/services/dicing.html |
| University of Kansas Nanofabrication Facility, DAD-3221 SOP, 2022-03-25, §3 | X 0.1–800 mm/s, spindle 3,000–40,000 rpm; Si용 Z09: OD 51.4 mm, 폭 40 µm, mesh #2000, 농도 90, 최소 노출 0.7 mm; 최대 Si 두께 750 µm | 해당 시설의 설정범위와 보유 블레이드. Si의 치핑 약 20 µm라는 시설 설명은 양쪽 절삭면의 단순 참고치이고 통계량/합격 규격은 불명. https://nanofab.ku.edu/sites/nanofab/files/files/SOPs/Wafer%20Dicer%20SOP%20v.1.pdf |
| DISCO Thin Wafers, photos 1/2 | dry-polished Si 25 µm, #2000 대 #4800 | #4800에서 하면 치핑 개선을 정성 비교. 미세 입도에 따른 막힘 위험과 step cut 필요도 명시. https://www.disco.co.jp/eg/solution/library/dicing/dicing_thin.html |
| DISCO ZH05, Si+oxide 6 inch, full cut 깊이 400 µm | 30,000 rpm, 60 mm/s, 농도 50/70/90/110/130 비교 | 특정 vendor 시험점. 모든 조합에 대한 유효 범위 아님. https://www.disco.co.jp/eg/products/blade/zh05.html |
| Furukawa 특허 JP4550680B2, DAF 포함 Si | 6 inch, 100 µm, DAD-340, 40,000 rpm, 100 mm/s, 물 20 mL/s=1.2 L/min, tape 30 µm 관입, 5×5 mm die | 실시예 조건; 일반 thin Si 공정 보증 아님. https://patents.google.com/patent/JP4550680B2/en |
| Denka WO2016111283A1, §2 | DAD341, OD 55.56 mm, ID 19.05 mm, 폭 35 µm, 40,000 rpm, 100 mm/s, tape penetration 30 µm, 1.0 L/min, 25°C, 1 mm square die | 공급사 실험 레시피. https://patents.google.com/patent/WO2016111283A1/en |
| DISCO GaAs application | mesh #4000–5000, 농도 50/70, 1–10 mm/s, 20,000–30,000 rpm | GaAs 전용 예. 얕은 tape 절입이 하면 품질에 유리하다는 벤더 설명을 Si로 일반화하지 않음. https://www.disco.co.jp/eg/solution/library/dicing/gallium.html |

DAD341 PDF와 KU SOP는 텍스트를 확인했으나 페이지 이미지 요청은 cache miss. 원문 수치는 장비 설치/안전 지침 대신 쓰지 말고 해당 설비의 정식 사양서를 확인해야 한다.

운전 범위의 구분(D):

- equipment_envelope: 제조사 기종별 허용 설정 및 인터록.
- qualified_envelope: 동일 재료/결정방향/표면층, 공구·테이프 조합 및 실제 시험으로 입증한 입력 공간.
- calibration_support: 실제 관측 자료가 있는 연속 입력 조합과 상태 범위.
- production_acceptance: 제품 도면/고객 검사 요구를 만족하는 영역.

qualified_envelope 밖에서 양호한 치핑을 자동 예측하지 않고 out_of_domain으로 표시한다. 독립적으로 공개된 Si 치핑 분포 계수의 유효 수치 경계와 파괴가 시작되는 범용 Q, n, v: not found.

### 4.2 블레이드 농도와 마모를 상태로 만들 수 있는가?

DISCO ZH05 자료에서는 농도 100을 연마부 다이아몬드 체적분율 25%라고 정의한다. 이 공급사 척도의 선형 환산 C/400을 사용하면 농도 50,70,90,110,130은 각각 12.5%,17.5%,22.5%,27.5%,32.5%의 명목 체적분율에 대응한다(100의 정의를 선형 눈금으로 해석한 계산이며 실제 활성 입자 비율 아님). https://www.disco.co.jp/eg/products/blade/zh05.html

마모 차트의 y축은 µm/1000 line이다. 제안되는 상태 갱신:

$$
e_{j+1}=e_j-r_e\Delta n_{\rm line}/1000 .
$$

e[µm]는 노출량, Δn_line은 해당 protocol에서 누적한 절삭 line 수, r_e[µm/1000 line]는 직접 측정 마모율. 다만 그래프의 blade wear가 반경 감소인지 외경 감소인지 상세 계측 정의가 공개되지 않았으므로 e에 그대로 대입하지 않는다. 실제로 OD를 측정할 경우 Δe=ΔD/2(동일 hub/척 기준, 반경 노출 정의)이고 D와 e의 단위를 통일한다. line 길이가 제품마다 다르면 line을 거리와 치환할 때 실제 각 line 길이를 필요로 한다.

초기/정상 상태 차이를 나타내는 선택적 모델(D):

$$
y_3(L)=y_\infty+A\exp(-L/L_c).
$$

y_3,y_inf,A[µm], L,L_c[mm], L_c>0. y_3는 vendor chart와 같은 집계량을 재현할 때만 사용한다. 양수 A를 강제하지 않고 초기 안정화 구간 자료로 확인한다. 근거: ZH05 pre-cut 그래프 https://www.disco.co.jp/eg/products/blade/img/zh05_3.png 와 fine-grit의 막힘/자생작용에 대한 https://www.disco.co.jp/eg/solution/library/dicing/dicing_thin.html . 공구별 L_c/A/y_inf의 실제 측정 계수: not found. 이 식은 마모·clogging·새 블레이드·드레싱을 하나의 실험적 상태로 축약하는 후보일 뿐이다. 완만한 회귀가 실제 sudden blade failure를 표현할 수 없으므로 별도 고장 상태가 필요하다.

### 4.3 실제 테이프 성적값: 서로 다른 지지계의 입력 범위

LINTEC Adwill의 Si blade dicing standard 제품 페이지(발행 연도 not found, 열람일 2026-11-29):

| 제품 | backing/adhesive/total [µm] | UV 전 [mN/25 mm] | UV 후 [mN/25 mm] | 환산 전/후 [N/m] |
|---|---:|---:|---:|---:|
| D-175D | 80/10/90 PVC | 580 | 80 | 23.2/3.2 |
| D-174D | 80/10/90 PVC | 740 | 80 | 29.6/3.2 |
| D-485H | 80/5/85 PO | 4900 | 80 | 196/3.2 |

공급사 측정 조건: Si mirror wafer, 180° 박리, 300 mm/min; UV 강도 230 mW/cm², dose 190 mJ/cm², 약 365 nm. 이 수치는 보증값이 아닌 측정값이라는 단서가 있다. 출처: https://www.adwill-global.com/en/tape/dicing-d-detail.html . 공급사가 제품별 치핑 분포, 복수 lot의 산포, 시험 불확도를 공개한 자료: not found.

Furukawa Electric UC series for silicon wafers(발행 연도 not found):

| 제품 | backing/adhesive [µm] | Si wafer UV 전/후 [N/25 mm] | #280-SUS UV 전/후 [N/25 mm] |
|---|---:|---:|---:|
| UC3044M-110E | 100/10 | 1.8/0.1 | 5.1/0.3 |
| UC3044M-110B | 100/10 | 1.1/0.1 | 2.5/0.2 |
| UC3139M-85 | 80/5 | 2.2/0.1 | 4.9/0.5 |
| UC-334EP-85 | 80/5 | 1.1/0.2 | 1.5/0.3 |

Si wafer 기준 전 44–88 N/m, 후 4–8 N/m(환산). 해당 표는 전형값이지 보증값이 아니며 표에 박리각/속도/온도/UV dose는 not found. 따라서 LINTEC의 동일 박리조건으로 측정된 값이라고 가정하지 않는다. 출처: https://www.furukawaelectric.com/uvtape/en/technology/dicing.html

위 표의 두께 및 박리력은 모델 입력 또는 별도 물성의 관측값이지 치핑 생성계수의 공개 범위가 아니다.

**특허에서 찾은 독립 물성 후보(P):** 洋介 大河原, 伸一 石渡, 泰正 盛島, 賢二 喜多(Furukawa Electric), 일본 특허 JP4550680B2(2010-09-22; 공개 A 2007-02-01). DAF 부착 wafer용 tape 청구항에서 60–100°C의 G'가 6.0×10^4 Pa 이상, 1.0×10^6 Pa 미만인 접착제, backing 50–200 µm, 접착제 25 µm 이상을 명시한다. 실시예는 80 µm backing, 20/30 µm 접착제, 40 µm polyimide 계 DAF를 사용하고 ARES 전단 측정(1 Hz, 5°C/min)으로 70°C G'를 Table 1에 보고한다. 해당 표의 개별 실측값 이미지는 접근 실패로 not found. 이 범위는 특허 청구 범위이며 실제 모든 상용 tape의 실측 분포나 Si에서의 치핑 계수 범위가 아니다. https://patents.google.com/patent/JP4550680B2/en

Denka의 WO2016111283A1(津久井 友也, 2016, PCT 특허)은 특정 조성의 3–7 µm 접착층 실시예와 비교예를 설명하며 지나치게 두꺼운 접착층의 비교예에서 치핑/픽업 성능 악화를 보고한다. 다른 비교예에서는 지나치게 얇은 접착층이 고정/픽업 과정의 다른 품질 항목을 해친다고 보고한다. 독립적인 전체 물성 실측치 및 각 계수는 not found. https://patents.google.com/patent/WO2016111283A1/en

따라서 테이프의 얇음/두꺼움, 접착력의 높음/낮음 하나를 품질의 보편 단조 레버로 선택하는 것은 근거가 부족하다.

## 5. (d) 공개 데이터 및 현미경·계측 불확도

### 5.1 신규 출처 D-P1: Si 블레이드 농도와 wear/chipping의 동시 관측

DISCO Corporation, ZH05 Series, 웹 제품 기술자료(연도 not found), Experimental Data > Relationship between Wheel Wear and Backside Chipping. 원본 그림: https://www.disco.co.jp/eg/products/blade/img/zh05_2.png ; 조건: https://www.disco.co.jp/eg/products/blade/zh05.html

Si+oxide 6 inch, full cut 깊이 400 µm, feed 60 mm/s, spindle 30,000 rpm. 이미지의 왼쪽 축 마모와 오른쪽 축 하면 치핑 Xbar+3s를 눈금으로 읽었다. 아래 값은 **육안으로 반올림한 도표 판독치**이며 원시 측정표가 아니고 통계적 오차 범위도 아니다.

| 블레이드/농도 | wear 대략 [µm/1000 line] | backside chipping Xbar+3s 대략 [µm] |
|---|---:|---:|
| NBC-ZH 1050 | 49 | 18 |
| NBC-ZH 2050 | 29 | 24 |
| ZH05 50 | 66 | 14.5 |
| ZH05 70 | 48 | 16 |
| ZH05 90 | 35 | 18.5 |
| ZH05 110 | 29 | 21 |
| ZH05 130 | 20 | 27 |

이 도표 내에서는 낮은 ZH05 농도가 작은 치핑 집계값과 큰 마모를 동반한다. 농도별 공구 비용 및 정비 주기를 치핑 품질과 함께 최적화해야 한다는 근거로 충분하다. 그러나 모든 blade에 같은 방향·수치를 적용하는 것은 불가하다. 블레이드 OD/폭/mesh/실제 냉각수, 표본수, 검사 길이, 영상 장비명·교정, Xbar와 s 각각, 원시 개별 값: not found. 이러한 집계량으로 다이 불량률을 산출하지 않는다.

D-P1은 보고서의 신규 empirical chart dataset이며 기존 일반 보고서의 실측 논문과 별개의 벤더 증거이다. 도표는 다운로드/보존하여 원본 hash와 digitization version을 기록할 수 있지만 여기서는 원시 데이터 파일을 획득하지 않았다.

### 5.2 신규 D-P2: Si 공구 초기 상태/속도 변경의 비교 그림

DISCO ZH05 > Precut Reduction Effect. 원본 그림: https://www.disco.co.jp/eg/products/blade/img/zh05_3.png ; 조건: https://www.disco.co.jp/eg/products/blade/zh05.html

6 inch Si, full cut 깊이 400 µm, 30,000 rpm. 공급사 feed 이력:

| 순서 | 속도 [mm/s] | 절삭 line 수 | 누적 line 범위 |
|---|---:|---:|---|
| 1 | 10 | 10 | 1–10 |
| 2 | 20 | 10 | 11–20 |
| 3 | 30 | 10 | 21–30 |
| 4 | 40 | 20 | 31–50 |
| 5 | 50 | 20 | 51–70 |
| 6 | 60 | 130 | 71–200 |

그림의 두 계열은 ZH05 농도 110과 NBC-ZH 2050이다. 축의 치핑 지표는 Xbar+3s [µm], x축은 measurement line. 초기에 NBC-ZH는 대략 70–80 µm 수준의 높은 지표를 보이고, 이후 변동하며 대략 10–20 µm 수준으로 접근한다. ZH05는 그래프 대부분에서 대략 5–15 µm의 낮은 수준이다(육안 판독, 정밀한 수치표 아님). 서로 다른 초기 상태가 feed 변화와 함께 나타나므로 이 실험 하나에서 feed 단독 지수 또는 wear 계수를 식별할 수 없다. line length, 원시 시계열, 개별 현미경 치핑 폭과 uncertainty: not found.

### 5.3 신규 D-P3: 초박형 Si 현미경 비교 사진

DISCO Corporation, Dicing Thin Wafers, Photos 1/2 및 Graph 1/2, 연도 not found. https://www.disco.co.jp/eg/solution/library/dicing/dicing_thin.html

25 µm 두께, 사전 dry-polish한 Si에서 #2000과 #4800 blade의 backside chipping을 비교한 사진과 그래프 설명이 공개되어 있다. 글은 미세 grit 사용시 개선을 보고한다. 해당 GIF 그래프 직접 열람은 지원 형식 제한으로 실패했다. 사진/그래프의 원시 폭 표, 유량/회전/이송의 전체 이력, 검교정 및 표본수는 not found. 이미지 비교는 가설 방향의 단서이며 실제 오차 단위 검증 데이터로 승격하지 않는다.

### 5.4 신규 D-P4: 테이프 및 DAF의 현미경 기반 특허 시험

| 발명자·연도·공개 venue | 절삭/관측 조건 | 원자료 위치와 제약 |
|---|---|---|
| 洋介 大河原 등, Furukawa, JP4550680B2(2010, 일본 특허) | 100 µm Si + 40 µm DAF, 40,000 rpm, 100 mm/s, 1.2 L/min, tape 30 µm, 5×5 mm. 무작위 50 die, 200배 현미경, 변별 최대 측면 결손/균열 깊이 평균 | Table 1 (Description, 평가방법 직후). 이미지 및 PDF 접근 실패. 실측 개별값/uncertainty not found. 본문은 비교예 1의 큰 치핑과 실시예 1의 개선을 설명. https://patents.google.com/patent/JP4550680B2/en |
| Yoshihiro Nomura, Furukawa, JP2006282794A (2006, 일본 공개특허) | 5 inch, 200 µm Au 증착 Si, #2000 연마 뒷면, DAD-340, 40,000 rpm, 100 mm/s, 1.2 L/min, 18°C, 1 mm square, 원문 cutting thickness 30 µm; 50 die의 4변 최대폭 평균 | Description (1) chipping evaluation 및 Table 1. <50 µm, 50 이상~70 미만, 71 이상 등급(70–71 경계 미정의). 원시값, 배율/불확도 not found. https://patents.google.com/patent/JP2006282794A/en |
| Naoki Taya, Masashi Ueda, Yosuke Sato, Masaharu Ito, LINTEC, US20140322528A1 (2014, 미국 공개특허) | 8 inch Si, 350 µm, DISCO 27HECC, 30,000 rpm, 80 mm/s, base film 표면 기준 20 µm, 5×5 mm. KEYENCE VHX-100 100배; 폭 또는 깊이 20 µm 이상 균열이면 NG | Exemplary Test 5, Table 1. 예 7/8/12의 치핑 NG, 예 1–6/9–11/13–15 및 비교예 1–3 Good. 유량, 실제 검사 개수, 개별 폭/깊이, uncertainty not found. https://patents.google.com/patent/US20140322528A1/en |
| 津久井 友也, Denka, WO2016111283A1 (2016, WIPO PCT) | DAD341, blade 55.56 mm OD×35 µm, 40,000 rpm, 100 mm/s, tape 30 µm, 25°C, 1.0 L/min, 1×1 mm die. 픽업 후 무작위 50 die 뒷면 4변, 500배, 중심 방향 최대 치핑 | §(2-3), Tables 1–3. 등급 <25, 25 이상~50 미만, 50 µm 이상. 표의 원본 이미지/PDF 재열람 실패; 개별 수치 및 uncertainty not found. https://patents.google.com/patent/WO2016111283A1/en |

특허들은 재료 지지/접착 조건을 바꾸고 일정한 cut recipe에서 비교한다. 일부는 최대폭 자체가 아니라 등급이나 복합 지표다. 특히 픽업된 다이만 대상으로 하는 데이터에서 픽업 실패/탈락 다이를 누락하면 전체 wafer 품질로 환산할 수 없다. 특허 실시예의 등급은 구간 검열(interval censoring)된 관측으로 보존하고, 구간 중앙값을 임의로 정답으로 생성하지 않는다.

### 5.5 신규 D-P5: 다른 재료의 vendor 기술 보고서 — 범위 외 검증 사례

DISCO Engineering R&D Division, T-Pro, “GaAs Wafer Dicing Technologies,” DISCO Technical Review, January 2026, pp.1–2, Fig.1–2. https://www.disco.co.jp/eg/solution/technical_review/doc/TR25-02_GaAs%20Wafer%20Dicing%20Technologies_20260123.pdf

150 mm GaAs, 100 µm 두께, 0.3×0.3 mm die, 10 mm/s. 일반 electroformed blade와 표면 특별처리 blade 비교에서 평균 surface chipping 약 32% 감소를 보고한다. p.2 Fig.1은 점 도표, Fig.2는 절삭 시작부터 종료까지 backside chipping의 변화이다. PDF p.2 이미지를 직접 확인했다. conventional blade의 초기에 약 19 µm, 특수 blade 약 8 µm로 읽히며(도표 판독 근사) 논문 본문도 초기의 두 배 이상 차이를 설명한다. 시간축의 실제 초/거리 및 회전수·물·테이프·불확도는 not found. 이 데이터는 GaAs의 공구 초기 상태 모델이 필요한 이유를 보이는 별도의 참고이며 Si 보정용으로 사용하지 않는다.

### 5.6 현장 검사 장비의 분해능은 uncertainty가 아니다

| 업체/장비 | 공개 기능/수치 | 주의점 |
|---|---|---|
| HU-BRAIN, wafer chips after dicing visual inspection | image sampling 약 0.8–2.0 µm/pixel, micro inspection 0.2–2.0 µm resolution, 옵션으로 앞/뒤면 동시 검사 | 치핑 폭 측정의 uncertainty, 검출확률 또는 false-reject 수치가 아님. https://hu-brain.co.jp/en/products/visual-inspection-equipment-for-wafer-chips-after-dicing/ |
| Camtek Eagle backside inspection | micro mode 0.5 µm 결함 탐지 표기, 앞/뒤면 결과 병합 | 최소 검출 크기 홍보 사양을 치수 정확도로 변환 금지. https://www.camtek.com/innovations/backside-inspection/ |
| Camtek post dicing 및 ICI | chip-in/out, kerf, sidewall/inner crack, die alignment | 광학 치핑과 내부 균열은 다른 검출 경로. https://www.camtek.com/solution/post-dicing/ ; https://www.camtek.com/innovations/inner-crack-imaging/ |
| DISCO DIS100 | tape frame 200/300 mm, die 2×2 mm 이상, 측면 치핑/두께, 뒷면 거칠기, 3점 굽힘 평가 | 제품 공개 페이지에서 측면/뒷면은 옵션. 1×1 mm 특허 표본을 이 장비의 지원 범위라고 가정하지 않음. https://www.disco.co.jp/eg/products/inspection/dis100.html |
| KLA ICOS F260 | diced bare die/WLP sorting, short-wave IR 및 groove crack 검사 옵션 | 잠복 균열은 광학 폭 모델의 대체 관측량 아님. https://ask.kla-tencor.com/products/packaging-manufacturing/die-sorting-and-inspection |

제조사 사양표에서 사용 목적에 맞는 치핑 폭의 불확도 U[µm]와 신뢰수준, 표준편 교정 성적서, 실제 검출한계에 따른 재현율: not found. 업체의 검출 성능 광고를 실제 생산 검사기 적격성 증거로 사용하지 않는다.

### 5.7 직접 계측 시 권장 불확도 예산

ASTM E1951은 추적 가능한 stage micrometer 등으로 광학 배율과 레티클을 교정하는 방법을 다룬다. ISO 22514-7:2026은 측정 업무 목적에 맞는 계측 능력의 평가, ISO 10012:2026은 측정 관리 시스템, JCGM 106:2012는 측정 불확도를 고려한 적합성 판단을 다룬다. https://store.astm.org/standards/e1951 ; https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/10012 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

구체적인 측정 모델(D):

$$
w=s_xd_{\rm px}+b_{\rm cal}+b_{\rm seg}+b_{\rm edge}.
$$

s_x[µm/pixel]는 실제 광학 배율의 scale, d_px[pixel]은 두 영상 기준 위치 간 수직 거리, b_cal,b_seg,b_edge[µm]는 교정/분할/기준선 보정. 단순 독립 성분의 1차 불확도 전파 예:

$$
u_c^2(w)=d_{\rm px}^2 u^2(s_x)+s_x^2u^2(d_{\rm px})
+u^2(b_{\rm cal})+u^2(b_{\rm seg})+u^2(b_{\rm edge}).
$$

상관이 있으면 covariance 항 2Σ c_i c_j cov(x_i,x_j)를 추가하고 이중계산하지 않는다. u_c[µm]는 합성 표준불확도, U=k u_c[µm]는 coverage factor k의 확대불확도. k와 coverage는 실제 분포/자유도에 따라 명시한다. 현미경 image sampling s_x만 알고 불확도 u_c를 확정하지 않는다.

실험 절차 제안:
1. 실제 광학계의 모든 사용 배율/화면 위치에서 추적성 있는 길이 표준을 측정한다.
2. 동일 치핑의 반복 초점/조명/방향·작업자·날짜·분할 재현성을 확인한다.
3. 높은 해상도의 참조 관측과 AOI 결과를 대응하여 검출 확률/오경보 및 폭 오차를 크기 bin별로 산출한다. AOI가 아닌 참조 관측도 불확도가 있다.
4. μm와 pixel뿐 아니라 mm 검사길이, 면, mask, 횟수, 시점의 추적성을 확보한다.
5. 실제 폭을 확인할 수 없는 검사 제외 영역은 missing, 검출폭 이하인 영역은 censored, 실제 접촉하지 않은 곳은 not applicable로 구분한다.

이는 표준의 원칙에 근거한 자체 MSA 설계이며 각 표준이 이 다이싱 절차를 명시한 것은 아니다.

## 6. (e) 독립 검증 사례와 결과 보기 전 판정 계약

### 6.1 공개자료의 재현 시험과 진정한 holdout의 차이

D-P1의 농도 차트에서 ZH05 90만 제외하고 나머지 농도 데이터에 국소 선형 회귀를 적합하는 retrospective 테스트는 가능하다. 하지만 이미 그림을 보았고 원자료/불확도 및 실제 입력 이력이 없다. 그러므로 그 결과는 코드/도표 재현 검토이지 블라인드 생산 검증이 아니다. D-P2의 속도 진행은 공구 상태와 속도가 혼재된 공개 회귀 재현용 후보이다. https://www.disco.co.jp/eg/products/blade/zh05.html

공개 독립 검증에서 모든 실제 입력 이력·개별 치핑 원시 관측·측정 불확도·결과 공개 전 고정된 오차 기준이 동시에 제공되는 사례: not found.

### 6.2 현장 holdout H-P1 — Si recipe 전향적 계획

목표: 기존 적격 레시피 범위 안의 신규 wafer/tape/blade lot에서 backside 검사 지표와 다이 불량률을 검증한다. D-P2의 공개 조건을 장비별 시험절삭의 시작 후보로 사용한다. 아래의 기종/조건 조합 전체가 생산 승인된 것은 아니다. 실제 적용 전에 제조사 및 사내 작업 표준과 안전 인터록 확인이 전제이다.

| 항목 | 사전에 기록할 값 |
|---|---|
| 물질 | 6 inch Si, 동일 oxide/TEG 구조, 방향/두께 지도와 wafer lot; 400 µm full-cut depth와 실제 tape penetration이 합치하는 승인 시편만 사용. 실제 T_w와 p는 별도 계측 |
| blade | ZH05 농도 110의 실제 승인 SKU, mesh·bond·외경·폭·노출량·lot; baseline은 동일 공구계열의 학습 lot. 동일 농도라고 같은 공구라 가정하지 않음 |
| tape | 사전 승인 tape SKU 및 신규 lot, t_f,t_a, 실제 박리력/G'·UV 상태 및 척 조건 |
| 회전수 및 이송 | n 목표 30,000 rpm; 10/20/30 mm/s 각 10 lines, 40/50 mm/s 각 20 lines, 60 mm/s 130 lines. D-P2의 계획을 차용. 실제 속도, 위치, n, a의 시간 이력 저장 |
| 절단수 | D-P2 실제 유량은 not found. H-P1에서는 사내 검증된 setpoint Q_H, 온도·압력·노즐을 시험 전 수치로 동결. 승인 시 참고 후보 1.2 L/min은 다른 Furukawa 특허 사례 값일 뿐, 동일 레시피의 근거는 아님. Q_H가 확정되지 않으면 H-P1 실행/승격 보류 |
| 입력 시간 이력 | t<0: setup, warm-up, water stabilization, approved dress/precut; cut start/end와 line ID마다 실제 접촉 시작/종료 기록. line 길이는 CAD 및 encoder에서 L_i[mm]로 확정. 정상 속도에서의 명령 접촉시간 L_i/v_i[s]; 가감속·비접촉은 실제 로그로 별도 |
| 관측 protocol | 일정한 검사 길이 L_0와 기준선 정의, 동일 검출 recipe, 각 die 4변의 backside 최대폭 M_js, 사전에 지정한 대표 구간. 관측 가능 시 on-tape와 post-pick 같은 die의 이미지 대응 |
| holdout 분리 | 서로 다른 wafer/tape/blade lot 블록을 학습에서 전부 제외; 독립 작업자가 참조 측정 결과 봉인, 실제 입력 이력만 모델 담당자에게 제공 |
| predicted observable | 각 구간 최대폭 분포, 평균 네 변 최대치 y[µm], 별도로 선택한 검출 bin 사건수/mm 및 제품 기준 초과 다이 비율. Xbar+3s를 추가할 때는 계산 규칙을 명시 |
| 재현 저장 | 코드 commit, 모델 parameter hash, seed, 실제 입력 이력 hash, calibration/validation 목록, 영상 처리 버전, tolerance 및 판정 규칙을 결과 공개 전에 기록 |

기초 조건의 출처: https://www.disco.co.jp/eg/products/blade/zh05.html ; https://patents.google.com/patent/JP4550680B2/en . 제안한 순서와 holdout 동결은 본 보고서의 설계 결정이다. 실제 제품별 Q_H, L_i, 반복 wafer 수, tape 물성, 판정기준 및 측정 결과는 제공받지 않았고 not found.

두 번째 holdout H-P2는 사내 승인 tape 대 신규 승인 tape의 쌍 비교로 설계한다. 절단 깊이/실제 관입 기준, blade/wafer lot·속도·급수 및 검사 방식을 고정하고 tape만 바꾼다. 이후 UV/expand/pickup은 별도 평가한다. Denka 및 Furukawa의 실시예는 이런 대조 시험의 가능성을 뒷받침하나 기존 tape의 정확한 물성/치핑 회귀계수를 제공하는 것은 아니다. https://patents.google.com/patent/WO2016111283A1/en ; https://patents.google.com/patent/JP4550680B2/en

### 6.3 예측 오차의 단위, 사전 허용오차 선정 및 판정

구체적 오차 정의(D). B개 독립 검증 wafer/lot 블록에서 같은 관측량 y_b(예: 각 다이 네 변 최대치의 평균)를 대응한다.

$$
e_b=\widehat y_b-y_b\;[\mu m],\quad
MAE=\frac{\sum_b|e_b|}{B},\quad
RMSE=\sqrt{\frac{\sum_b e_b^2}{B}},\quad
Bias=\frac{\sum_b e_b}{B}.
$$

MAE, RMSE, Bias 단위 µm. 사건 밀도의 오차는 개/mm, 불량률 차이는 percentage point(100×비율차), 분위수 오차는 µm. 분포의 경우 검출 bin별 관측과 예측 건수 비교 및 동일 검사길이의 초과 비율 비교를 사전 등록한다. 두 표면/크기 bin/레시피에서 사후 가장 잘 맞는 항목만 골라 판정하지 않는다.

**품질 규격과 모델 허용오차를 분리한다.** ST의 4 µm guard band나 LINTEC의 20 µm 특허 판정, Denka 25/50 µm 등급은 제품/실험 검사 기준이다. 모델 예측 RMSE 합격선이 아니다. https://www.st.com/resource/en/technical_note/tn1497-reconstructed-wafer-specifications-for-visual-inspection-and-packing-stmicroelectronics.pdf ; https://patents.google.com/patent/US20140322528A1/en ; https://patents.google.com/patent/WO2016111283A1/en

사전 판정 방법:

1. 제품 품질 담당자가 측정량 y와 제품 허용경계 W_spec, 검사 mask 및 결함 규칙을 확정한다.
2. 공정 담당자가 모델 사용 목적(레시피 변경, 공구 교체, 출하 위험 경보 등)을 확정하고, 의사결정을 뒤집지 않는 최소 차이 Δ_dec[µm] 또는 불량률 차이 Δ_p[pp]를 제시한다.
3. 모델 담당자가 실제 요구에 맞춘 δ_model을 사전에 고정한다. 예를 들어 두 후보의 허용 가능한 각 예측 오차를 δ_model로 제한한다면 두 후보 간 오차 차이는 최대 2δ_model이므로, Δ_dec보다 작게 되도록 δ_model<Δ_dec/2를 제안할 수 있다. 이는 단순한 오차 상한 논리이며 산업 표준 수치가 아니다.
4. calibration/pilot에서 측정불확도, wafer간 분산 및 집계량의 표본오차를 먼저 추정한다. 검증 데이터는 표본수 산정에 사용하지 않는다. 사전 신뢰구간 목표 반폭 h, 파일럿 독립 블록 표준편차 σ를 쓰는 단순 근사는 B≈(z_{1−α/2}σ/h)^2이며 계층구조 및 여러 비교를 계획에 반영한다.
5. 검증 오차의 합성 불확도 u_e는 측정·예측·수치 계산 성분(및 공유 상관)을 평가하여 얻는다. 선택한 coverage k에서 보수적으로 |e|+k u_e≤δ_model이면 합격, |e|−k u_e>δ_model이면 실패, 그 사이면 불확실. 집계량에는 해당 집계량의 불확도를 쓰며 과도한 u_e를 이유로 허용오차를 완화하지 않는다. JCGM 106 및 ISO 14253-1의 위험을 고려한 판정 취지를 차용한 모델 검증 제안이다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.iso.org/standard/70137.html ; https://www.iso.org/standard/89276.html

6. 실제 제품에서의 δ_model, Δ_dec, 허용 불량률 및 요구 검출 성능 수치가 아직 제공되지 않았으므로 이번 보고서에서는 정하지 않는다(not found). 실제 결과도 not found. 따라서 H-P1과 H-P2의 상태는 planned/unvalidated이며 검증 PASS가 아니다.

## 7. 현장 실무와 학술 모델의 차이, 모델의 실패 경계

| 쟁점 | 현장에서 확인되는 증거 | 시뮬레이터 판정 |
|---|---|---|
| 입력 공간 | 시험절삭에 의해 공구와 물·이송·회전·고정 조건의 조합을 정함. https://www.disco.co.jp/eg/ir/library/doc/dar/dar2020.pdf | 보편 함수로 전 조건을 최적화하기보다 승인 조합 안에서 후보 생성 |
| 정상/초기 상태 | 농도, 마모, precut 진행에 따른 backside 지표 변화. https://www.disco.co.jp/eg/products/blade/zh05.html | 누적 거리/line·공구 교체·드레싱 상태를 저장/복원; 정상상태 데이터로 초기 상태를 덮지 않음 |
| 미세 grit | 얇은 Si에서 치핑 감소 사례, 표면층에서 clogging 가능성. https://www.disco.co.jp/eg/solution/library/dicing/dicing_thin.html | 작은 grit·낮은 feed가 항상 좋다는 가설 금지; step cut을 다른 레시피로 관리 |
| tape | peel과 두께가 다른 실제 제품군, UV 전후 분리; 특허 실시예의 복합 품질 변화. https://www.adwill-global.com/en/tape/dicing-d-detail.html ; https://patents.google.com/patent/WO2016111283A1/en | 독립 물성과 empirical tape effect 분리; 독립 식별이 안 되면 범주별 실측만 사용 |
| 지표 | Xbar+3s, 4변 평균 최대, 최대 크기 등급, guard 침입 등 혼재. https://www.disco.co.jp/eg/products/blade/img/zh05_2.png ; https://patents.google.com/patent/JP2006282794A/en ; https://www.st.com/resource/en/technical_note/tn1497-reconstructed-wafer-specifications-for-visual-inspection-and-packing-stmicroelectronics.pdf | protocol_id마다 다른 목표 변수; 평균으로 최대/수율 역산 금지 |
| 검사 | kerf 인식 오류, AOI의 위치/조명 의존, 내부 균열용 별도 검사. https://www.disco.co.jp/eg/products/manual_dl/book_kerfcheck.html ; https://www.camtek.com/innovations/inner-crack-imaging/ | 물리 상태와 관측 및 판정 상태 별도 |
| 허용치 | ST의 제품별 guard와 MIL의 회로/균열 기준. https://www.st.com/resource/en/technical_note/tn1497-reconstructed-wafer-specifications-for-visual-inspection-and-packing-stmicroelectronics.pdf ; https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf | 기하학·제품 등급별 규칙. 보편적인 10 µm/20 µm 절삭 불량 기준 not found |

모델 실패/보류 조건(D): 미확인 material stack, grain/bond·테이프의 범주 변경, 회전 정지/급수 중단, nozzle 막힘 또는 과열, 공구 파손, 새 블레이드의 초기 안정화 미보정, 미관통 cut을 full cut으로 간주한 경우, 샘플 관측 길이/검출한계가 달라진 경우, 픽업/팽창 후 손상을 절삭 중 손상에 합친 경우. 시험절삭과 검사 조건 의존의 근거는 위 DISCO·Camtek·특허 자료이다. 각 실패 조건의 universal numeric threshold는 not found.

**검증 라이브러리 상태 추천:**

- recipe/계측/검사 schema: implementable.
- D-P1/D-P2 원도표의 집계량 재현: candidate, 보정용으로 한정.
- tape datasheet 물성: supplier-typical/claim/measurement를 유형 분리, 공급사 자체 수치이며 독립 양산 확인 전 unqualified.
- 치핑 폭 bin별 또는 고정길이 최대치 empirical model: 측정 데이터 부족, proposed.
- 독립 tape 치핑 전달계수 및 모든 재료에 적용 가능한 파괴 분포: not found.
- H-P1/H-P2: proposed/unvalidated. 실제 시험을 수행하지 않았다.

권고하는 데이터 레코드 최소 필드(D): material_stack, wafer_id, wafer_thickness_map_id, street_id, die_id, face, edge_id, pass_id, blade_id/lot, blade_geometry_measured, tape_id/lot, UV_state, depth_datum, recipe_id/version, timestamp_s, position_mm, feed_mm_s, spindle_rpm, actual_Q_L_min, coolant_temp_C, load_signal, accumulated_cut_mm, dressing_state, observation_stage, protocol_id, observed_length_mm, pixel_scale, detection_limit, uncertainty, chipout_geometry, crack_geometry, inspection_result, product_spec_id, provenance_url, evidence_type. 전후 공정에 넘기는 것은 실제 결손 형상/균열/다이 식별자이며 검사기 판정과 혼용하지 않는다. 예측 때 모든 필드가 없으면 신뢰 범위를 줄이고 결측을 표시한다.

## 8. 출처 및 열람 범위 정리

신규 주요 원문을 아래에 다시 명시한다. 회사 웹자료의 저자·연도가 확인되지 않는 것은 조직명과 연도 not found를 사용하였다. 일반 보고서와 겹치는 IEC/SEMI 두께/ASTM 박리 표준은 직접 접점을 설명할 때만 제한적으로 재사용했다. 논문 위주의 일반 조사를 새로 반복하지 않았다.

- DISCO Corporation (2020), Corporate Report, “Test Cuts Leading to Optimal Processing Results with Various Elements” — https://www.disco.co.jp/eg/ir/library/doc/dar/dar2020.pdf
- DISCO Corporation (2002-05), Technical Reference Automatic Dicing Saw DAD341/DAD381, software 5.4 series, DAD341 A-4/A-8 — https://disco.co.jp/eg/support/manual_dl/shopping/sample/UHFSTEA054A__.PDF
- DISCO Corporation (연도 not found), ZH05 Series product and experimental data — https://www.disco.co.jp/eg/products/blade/zh05.html ; https://www.disco.co.jp/eg/products/blade/img/zh05_2.png ; https://www.disco.co.jp/eg/products/blade/img/zh05_3.png
- DISCO Corporation (연도 not found), Dicing Thin Wafers, Photos 1/2, Graph 1/2 — https://www.disco.co.jp/eg/solution/library/dicing/dicing_thin.html
- DISCO Corporation (연도 not found), Basic Processes Using Blade Dicing Saws — https://disco.co.jp/eg/solution/library/dicing/basic.html
- DISCO Corporation (연도 not found), DFD6340, DTU162, DIS100, NBC-ZH, Kerf Check — https://disco.co.jp/eg/products/dicer/dfd6340.html ; https://disco.co.jp/eg/products/accessory/dtu162.html ; https://www.disco.co.jp/eg/products/inspection/dis100.html ; https://www.disco.co.jp/eg/products/blade/nbczh.html ; https://www.disco.co.jp/eg/products/manual_dl/book_kerfcheck.html
- DISCO Engineering R&D Division, T-Pro (2026), GaAs Wafer Dicing Technologies, DISCO Technical Review January 2026, Fig.1/2, p.2 — https://www.disco.co.jp/eg/solution/technical_review/doc/TR25-02_GaAs%20Wafer%20Dicing%20Technologies_20260123.pdf
- Fraunhofer ENAS (연도 not found), System Packaging / Dicing — https://www.enas.fraunhofer.de/en/departments/SP/services/dicing.html
- KU Nanofabrication Facility (2022-03-25), Standard Operating Procedure for Disco DAD-3221, §3 — https://nanofab.ku.edu/sites/nanofab/files/files/SOPs/Wafer%20Dicer%20SOP%20v.1.pdf
- STMicroelectronics (2024), TN1497 Rev.3, Reconstructed wafer specifications for visual inspection and packing, p.2 Table 1 — https://www.st.com/resource/en/technical_note/tn1497-reconstructed-wafer-specifications-for-visual-inspection-and-packing-stmicroelectronics.pdf
- US Department of Defense (2022), MIL-STD-883-2 Change 1; Method 2010.14 (2014), §3.1.3 — https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf
- LINTEC Corporation (연도 not found), Adwill UV Curable Dicing Tape D series — https://www.adwill-global.com/en/tape/dicing-d-detail.html
- Furukawa Electric (연도 not found), Dicing tape for silicon, glass and mold resin — https://www.furukawaelectric.com/uvtape/en/technology/dicing.html
- 洋介 大河原, 伸一 石渡, 泰正 盛島, 賢二 喜多 (2010), Furukawa Electric, JP4550680B2, Japanese patent, Table 1 — https://patents.google.com/patent/JP4550680B2/en
- Yoshihiro Nomura (2006), Furukawa Electric, JP2006282794A, Japanese patent publication, Table 1 — https://patents.google.com/patent/JP2006282794A/en
- Naoki Taya, Masashi Ueda, Yosuke Sato, Masaharu Ito (2014), LINTEC, US20140322528A1, US patent publication, Exemplary Test 5/Table 1 — https://patents.google.com/patent/US20140322528A1/en
- 津久井 友也 (2016), Denka, WO2016111283A1, WIPO PCT publication, §2-3/Tables 1–3 — https://patents.google.com/patent/WO2016111283A1/en
- Camtek (연도 not found), Post Dicing / Backside Inspection / Inner Crack Imaging — https://www.camtek.com/solution/post-dicing/ ; https://www.camtek.com/innovations/backside-inspection/ ; https://www.camtek.com/innovations/inner-crack-imaging/
- HU-BRAIN (연도 not found), Visual inspection equipment for wafer chips after dicing — https://hu-brain.co.jp/en/products/visual-inspection-equipment-for-wafer-chips-after-dicing/
- KLA (연도 not found), Die Sorting and Inspection ICOS F260 — https://ask.kla-tencor.com/products/packaging-manufacturing/die-sorting-and-inspection
- Micross (연도 not found), Visual Inspection — https://micross-2023-wf.luxson.com/die-and-wafer-solutions/wafer-processing/visual-inspection
- SEMI M20-0215 (reapproved 0421) — https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system
- SEMI MF1530-0707 (reapproved 0824) — https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning
- IEC TR 62258-3:2010 — https://webstore.iec.ch/en/publication/6666
- ASTM E1951-14(2019) — https://store.astm.org/standards/e1951
- ASTM D3330/D3330M — https://store.astm.org/standards/d3330_d3330m
- ISO 10012:2026, 2nd edition — https://www.iso.org/standard/10012
- ISO 22514-7:2026, 3rd edition — https://www.iso.org/standard/89276.html
- ISO 14253-1:2017 — https://www.iso.org/standard/70137.html
- JCGM 106:2012, DOI 10.59161/JCGM106-2012 — https://www.bipm.org/en/doi/10.59161/JCGM106-2012

**한계 및 연구자 결정 공개:** 실제 설비·제품은 미지정되어 Si 기계식 절단을 기준으로 가정했다. 공개 벤더 그래프의 값은 육안 판독의 근사값으로 구분했고 원시 현미경 데이터나 측정 불확도인 것처럼 사용하지 않았다. ST 원문의 하면 부등호 문제, 특허 표 이미지 및 일부 PDF screenshot 접근 실패를 숨기지 않았다. 공개 표준 전문을 확인하지 못한 경우 공개 적용 범위만 사용했다. 물성-치핑 전달계수·검증 허용오차·완전한 독립 holdout 실측은 not found. 보고서의 경험분포 구조와 전향적 실험 계약은 연구자 제안이며 기존 제품에서 검증된 정확도가 아니다.

## 9. 최종 대응표 — 현장 실무 시각이 우리 경우 바꾸는 것

| 권고 ID | TAKT에서 바꿀 점 | 근거 원문 URL | 판정 |
|---|---|---|---|
| S113-P01 | 공정별 승인 레시피/실물 test cut을 보정 단위로 삼고 입력가능 범위와 적격 범위를 분리 | https://www.disco.co.jp/eg/ir/library/doc/dar/dar2020.pdf ; https://disco.co.jp/eg/support/manual_dl/shopping/sample/UHFSTEA054A__.PDF | 실무·사양 근거 |
| S113-P02 | 웨이퍼 좌표-스트리트-다이-결손 map의 정합과 실제 물리시간·계측 로그 보존 | https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system ; https://www.enas.fraunhofer.de/en/departments/SP/services/dicing.html | 표준/실무 |
| S113-P03 | full/half/step cut 및 픽업 이후 손상 분리 | https://disco.co.jp/eg/solution/library/dicing/basic.html ; https://www.disco.co.jp/eg/solution/library/dicing/dicing_thin.html ; https://www.disco.co.jp/eg/products/inspection/dis100.html | 현장 장비 근거 |
| S113-P04 | 공구 농도·마모·초기 precut 상태를 물리 상태로 저장, 품질-수명 동시 평가 | https://www.disco.co.jp/eg/products/blade/zh05.html ; https://www.disco.co.jp/eg/products/blade/img/zh05_2.png ; https://www.disco.co.jp/eg/products/blade/img/zh05_3.png | 벤더 비교 실측; 동적 계수 미확립 |
| S113-P05 | tape UV 상태, 기판별 박리력, 두께, G'를 독립 입력으로 등록 | https://www.adwill-global.com/en/tape/dicing-d-detail.html ; https://www.furukawaelectric.com/uvtape/en/technology/dicing.html ; https://patents.google.com/patent/JP4550680B2/en ; https://patents.google.com/patent/WO2016111283A1/en | 공급사 수치/특허; 전달계수 not found |
| S113-P06 | 고정 길이 최대폭/치핑 bin empirical 모델부터, 서로 다른 집계량은 protocol_id로 분리 | https://patents.google.com/patent/JP2006282794A/en ; https://patents.google.com/patent/US20140322528A1/en ; https://www.disco.co.jp/eg/products/blade/img/zh05_2.png | 실측 지표 근거, 모델은 제안 |
| S113-P07 | 회로 guard 기반 제품별 판정과 내부 균열/치핑 및 불량률 분리 | https://www.st.com/resource/en/technical_note/tn1497-reconstructed-wafer-specifications-for-visual-inspection-and-packing-stmicroelectronics.pdf ; https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf ; https://www.camtek.com/solution/post-dicing/ | 규격 사례; ST 하면 부등호 확인 필요 |
| S113-P08 | 검사기의 pixel scale, 검출한계, calibration/uncertainty 및 missing/censored 상태를 별도 관리 | https://store.astm.org/standards/e1951 ; https://www.iso.org/standard/10012 ; https://www.iso.org/standard/89276.html ; https://hu-brain.co.jp/en/products/visual-inspection-equipment-for-wafer-chips-after-dicing/ | 표준과 장비 사양, 실제 uncertainty not found |
| S113-P09 | 실제 입력 이력 동결 후 신규 lot holdout, 사전 목적기반 오차 판정과 불확실 상태 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.iso.org/standard/70137.html ; https://www.disco.co.jp/eg/products/blade/zh05.html | 전향적 계획, 실제 검증 not found |
