---
id: S121-webgpt-practice
question_id: S121
domain: semiconductor-processes
source: webgpt-practice
title: 패키지 마킹 가독률과 트레이 추적 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MARK_PACK 행의 공정 모델·실측 연결 한계
---
# S121 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S121 — Mark & Pack 현장 실무에서의 마크 판독성과 트레이 식별 연속성

- 조사 기준일: 2026-11-29 (한국 시간).
- 관점: 산업 표준·제품별 적용 지침·검사기 및 핸들러 매뉴얼·현장 도입 사례. 학술 알고리즘의 일반 조사나 논문 수치 재수집은 이번 보고서의 주목적이 아니다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S121/webgpt.md (master에서 읽은 blob SHA 33e4bd54e870674c61952de62c869c880c495347). 선행 보고서의 광학 모델, 실제/장부 맵 분리, ISO 등급식, Axicon 성적서, 논문 비교 및 기본 검증 설계는 유지한다. 이번에는 기존 출처와 겹치지 않는 제품 실무와 설비 통합 조건을 우선한다.
- 증거 구분: **확립** = 공개 규격의 명시적 범위·정의 또는 해당 문서에서 확인한 수치; **실무** = 제조사 설계/사용 지침과 사례 보고(독립 검증과 구별); **미확립/논쟁** = 그러한 수치를 다른 장비나 양산 품목에 일반화하는 주장; **제안** = 우리 시뮬레이터의 모델, 검증 계약, 계산 예. **not found** = 이번 공개 조사에서 필요한 수준의 근거를 확보하지 못함.
- 적용 가정(연구자가 선택): 단일 완성 패키지, 개별 식별자와 Data Matrix ECC 200을 기본으로 하며, 트레이에 한 포켓당 최대 한 품목이 들어간다. 스트립 마킹, 멀티다이, tape & reel 및 모듈 조립 계보는 별도 어댑터에 연결한다. 공장 시뮬레이터의 물리 시간은 초로 유지하고 물류 판의 30초 틱을 이 공정에 강제하지 않는다. 본 문서의 예시 숫자는 제품 요구사항이 아니다.

## 0. 결론: 현장에서 가장 위험한 것은 '읽었다'와 '정확히 연결했다'를 동일시하는 것

선행 연구의 광학 관측과 식별 원장을 결합하는 방향은 유지한다. 그러나 실무 구현에서는 **마크 품질, 생산 판독, 설비 통신, 위치 배정, 물리 이송, 대조 승인**을 별도 사건으로 계측해야 한다. 실제 생산용 판독기의 결과 상태에는 읽기 성공 외에 트리거 초과·버퍼 초과·검증 상태 등이 있고, 트레이 내 복수 코드 판독은 부분 성공을 허용할 수 있다. 트레이 포켓에 제대로 안착했는지 검사하는 작업과 ID 문자열을 읽는 작업도 별개이다. 근거: Cognex 산업 통신 매뉴얼 https://docs.cognex.com/dmst_2330/web/EN/Industrial_Protocols_Manual/Content/Topics/PDF/DIPM/ObjectModelPROFINET.htm?TocPath=Industrial+Network+Protocols%7CPROFINET+Protocol%7C_____2 ; 다중 코드 옵션 https://docs.cognex.com/dmst_625/web/EN/DMST_QANDA/Content/Topics/idp10153992720.htm?TocPath=Code+Details%7C_____45 ; KEYENCE 반도체 이송 검사 사례 https://www.keyence.com.sg/solutions/case-studies/sg_inventit_xg-x.jsp .

| 현장 관측에서 도출한 변경 | 채택 판정 |
|---|---|
| 제품별 payload 파서, 발행자·lot·serial의 유일성 범위 | 채택. 단순 serial 문자열을 전역 ID로 가정하지 않는다. |
| 판독기와 독립 verifier 분리, 장비 설정의 revision 관리 | 채택. grade는 확률이 아니다. |
| 트리거/결과 상관키, timeout, 버퍼 overflow, ACK, 멱등성 | 채택. 광학 실패와 통신 실패를 분리한다. |
| 복수 코드 판독의 위치 좌표, 부분 판독, 중복·누락·불확실 슬롯 | 채택. 문자열 배열 순서만으로 포켓을 할당하지 않는다. |
| 트레이 형상·chamfer·pose·포켓 안착 및 이송 후 확인 | 채택. 규격 명목치·공차와 실제 이송 분포를 분리한다. |
| 실제 반도체 패키지의 독립 실패확률·오배정 계수 | not found. 수치 검증 보류. |
| 공개 검증기 화면 및 현장 사례 | 제한 채택. 인터페이스/운영 계약의 증거이며 양산 통계적 검증은 아님. |

## 1. (a) 공정 경계: 마크와 트레이가 각각 무엇을 보증하는가

### 1.1 현장 사건의 경계

TAKT의 Mark & Pack에는 아래 사건을 넣는다. 어느 장비에서 일어나는지는 공정 레시피와 장비 구성에 따라 다르게 설정한다. 실제 Cohu MH-3300은 스트립 상태의 레이저 마킹 핸들러로 2D ID 판독, 마킹 검사, 맵 연계를 지원하는 구성이다. 따라서 개별 소자 검사→마킹→트레이 적재가 유일한 산업 순서라는 가정은 하지 않는다. Cohu, MH-3300 제품 자료(문서 식별자 20230912), https://www.cohu.com/mh-3300-strip-laser-mark-handler-20230912/ ; Cohu InCarrier https://www.cohu.com/incarrier .

| 사건 경계 | 계측 입력 | 관측 출력 | 우리 시스템에서의 실패 코드(제안) |
|---|---|---|---|
| E1 검사결과·개별 ID 인계 | 발행자, product, lot, serial, bin, 검사 결과, 원래 맵 | 승인된 마킹 payload와 대상 위치 | ID_CONFLICT, WRONG_PAYLOAD |
| E2 마킹 완료 | 표면·레시피·실제 장비·마킹 위치 | 실제 표면 및 내용, 마크 위치 | MISSING_MARK, WRONG_MARK, MARK_OFFSET |
| E3 독립 품질 검사 | 조명·aperture·파장·기기 교정과 실물 | CC, MR, CM, grade 및 reference decode | GRADE_LOW, INVALID_MEASUREMENT |
| E4 생산 판독과 통신 | 트리거 ID, reader 설정, pose, 이미지 ROI | 결과 문자열·좌표·획득/전송 상태·ACK | NO_READ, WRONG_DECODE, ACQ_OVERRUN, RESULT_LOST |
| E5 트레이 이송 | 원래 맵, destination 명령, tray ID, pose, 슬롯 | 실제 이동·점유·안착, 핸들러 결과, 기록 commit | MISPLACE, DROPPED, UNSEATED, WRONG_MAP, STALE_EVENT |
| E6 출하 대조 | 계획된 ID와 수량, 물리 감사·기록 맵·예외 | 승인/격리/재판독/수정 사건 | UNRESOLVED, DUPLICATE, ESCAPE |

이 사건 코드는 제안이며 표준의 고유 코드가 아니다. 근거: Cohu 제품 문서 위 URL; Cognex PROFINET 매뉴얼 위 URL; SEMI T23 https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; SEMI E142 https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping .

### 1.2 제조사가 공개한 실제 payload의 유일성 범위

**실무: Infineon PSOC 4 HV.** Infineon 커뮤니티의 직원 CCY9, 2026-02-26, 'PSOC 4 HV: How to read the Data Matrix Code Marking', Figure 1. QFN32L 6×6 mm의 예에서 18자리 숫자 Data Matrix가 제시된다. 문자열 예는 612508479041352513이다. 처음 9자리는 assembly lot, 다음 5자리는 그 lot 내부 serial, 마지막 4자리는 날짜 코드이다. 따라서 이 제품에서 serial 04135 자체만으로 모든 lot에 걸쳐 유일하다고 판단하면 안 된다. 출처: https://community.infineon.com/t5/Knowledge-Base-Articles/PSOC-4-HV-How-to-read-the-Data-Matrix-Code-Marking/ta-p/1188051 .

| 필드 | 예시 | 제안하는 처리 |
|---|---|---|
| assembly lot | 612508479 | 문자열, 앞자리 0을 보존 |
| serial within lot | 04135 | 문자열, lot와 함께 유일성 검사 |
| date | 2513 (2025년 13주) | 시간/생산 정보; 단독 품목 ID 아님 |
| 전체 payload | 612508479041352513 | 원본 보존, 파서 revision 연결 |

**실무: Infineon 전력 모듈과 트레이.** Infineon, AN-G2-ASSEMBLY rev. 1.0, 2024-02-20, 제품 조립 응용 문서. Figure 36/Table 13에는 모듈 DMC의 23자리 구조(예: serial 00007, material 049704, production order 81592881, year 22, week 34)가 나오며 module ID와 inverter ID 연결을 권장한다. Figure 37은 6개 모듈이 있는 트레이를, Figure 38은 트레이 라벨을 보여준다. Tray Serial 2에 백엔드 정보·생산 lot·트레이 serial·날짜·수량을 넣은 예가 있고, 쌓인 트레이에서 트레이 DMX가 보이지 않을 수 있어 라벨의 판독 가능성을 따로 고려한다. 엔지니어링용 모듈은 동일한 완전 추적성을 전제할 수 없다. Figure 39에는 센서 DMX와 칩 ID를 구별하는 정보가 있다. 출처: https://documentation.infineon.com/atv-high-power/docs/gjm1752292322331 .

위 사례에서 품목 마크, 트레이 라벨, 내부 칩 ID, 상위 조립체 ID는 서로 다른 개체 또는 연결 관계이다. 이를 근거로 다음 키를 제안한다.

$$
I_i=(namespace_i,product_i,lot_i,serial_i),\qquad S=(trayId,layoutRev,r,c).
$$

$I_i$는 물리 품목의 정답 키(문자열 튜플), $S$는 슬롯 키, $r,c$는 무차원 정수이다. product의 포함 여부와 serial 유일성 범위는 제품 계약으로 결정한다. 원본 payload는 별도 저장한다. 문법이 맞는 payload라고 정답 품목을 보증하지 않으며, 트레이 ID와 수량만으로 슬롯별 ID를 재구성하지 않는다. 위 두 제품에서 공개된 것은 실제 코드 형식·라벨 예시와 연결 지침이다. 개별 슬롯의 독립 before/after 대조 기록, 오배정률, 코드 검증 등급, 불확도는 **not found**. 출처: 위 Infineon 두 URL.

### 1.3 마크 대비, 모듈 크기, 판독각의 측정 계약

**확립:** ISO/IEC 15415:2024는 2D 심벌 품질, ISO/IEC 29158:2025는 직접 마킹(DPM)의 품질 측정·보고, ISO/IEC 16022:2024는 Data Matrix 심벌 및 복호화를 다룬다. 각각 https://www.iso.org/standard/76876.html ; https://www.iso.org/standard/87123.html ; https://www.iso.org/standard/80926.html . 기존 보고서와 같은 정의는 유지하되, 현장 데이터 수집 시 아래 계측 경계를 추가한다.

$$
SC=R_{\max}-R_{\min},\qquad CC=\frac{M_{Ltarget}-M_D}{M_{Ltarget}} .
$$

$R_{\max},R_{\min}$는 일반 심벌 반사율 극값의 분율, $M_{Ltarget},M_D$는 DPM 측정 절차에서 정의하는 밝은/어두운 반사 신호이다. $SC,CC$는 무차원으로 100을 곱하면 %가 된다. 임의 카메라의 8-bit 흑백 이미지 최대·최소값을 표준의 교정 반사 신호로 간주하지 않는다. 분모 0은 invalid이다. 출처: ISO/IEC 29158:2025 공개 설명 및 식 https://www.standards.iteh.ai/catalog/standards/iso/c13642b8-21cd-495d-85b8-a155eb111424/iso-iec-29158-2025 ; ISO/IEC 15415:2024 https://www.iso.org/standard/76876.html .

| 측정 필드 | 기호/단위 | 현장 수집 방법(제안) |
|---|---|---|
| 대비 | $SC,CC$ 분율 또는 % | 별도 verifier, 참조 반사율, 밝고 어두운 집단의 통계, 판본·조명 보존 |
| 밝은 셀 반사 신호·최소 반사 특성 | $M_L,R_{target}$; 기기가 명시한 척도와 단위 | 장비 보고서의 원래 척도 보존, 임의 0~100 절단 금지 |
| 모듈 크기 | $X,Y$ µm/module | 보정된 verifier 또는 길이 계측기에서 cell 중심 간격 |
| 모듈 영상 해상도 | $r_x,r_y$ px/module | 생산 영상 내 grid 또는 homography에 의해 측정 |
| 카메라 자세 | $\theta_x,\theta_y,\psi$ degree | pitch/skew와 면내 tilt를 구분, 정상면 기준과 부호 명시 |
| 조사 자세 | $\alpha,\lambda$ degree, nm | 검증기 보고서의 45Q/30Q 등 조명 형상 및 파장; 카메라 기울기와 혼동 금지 |
| 초점·거리·노출 | $z$ mm, $t_e$ µs, gain·focus setting | reader 모델, 렌즈, firmware, ROI, 노출·조명 로그 |
| 안착·위치 | $(x,y,z)$ mm, angle degree | 트레이 fiducial 기준 실물 중심·높이, code center와 패키지 중심의 offset |
| grade | $G$ grade point | 개별 항목과 종합 등급, 기기 serial 및 calibration ID |

생산 판독기의 자체 quality score를 표준 verifier의 grade로 변환할 수 있다는 일반 보증은 **not found**. OMRON Barcode Verifier Technical Guide Q341은 생산 판독기의 판정과 표준 조건에 따른 검증을 구별한다. 출처: https://assets.omron.eu/downloads/latest/manual/en/q341_barcode_verifier_technical_manual_en.pdf?v=1 (p.3, p.16–17); Cognex DataMan 8072 verifier reference manual, rev. 6.1.6SR1.7, 2020-04-14, p.17–18 https://docs.cognex.com/dmst_616SR1/EN/DM8072_Verifier_Reference_Manual.pdf .

### 1.4 트레이 위치 계측: JEITA 공차와 장비 좌표는 별개다

**확립(공개 구판 규격):** EIAJ ED-7614, 2001-01, 'Tray for Integrated Circuits', §4.3 Table 1, §4.4 Table 2. 이 규격은 해당 트레이의 명목 형상·치수를 다루며 모든 현대 트레이의 실제 포켓 중심 측정값이나 오배정 분포는 아니다. 출처: https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf .

| 기하 항목 | 규격 표의 값(mm) | 의미 |
|---|---:|---|
| 전체 폭 | 135.9 ±0.4 (권장 ±0.25) | 외형 치수, 포켓 위치 오차와 다름 |
| 길이, tab 제외 | 315 ±0.4 | 외형 |
| 길이, tab 포함 | 322.6 ±0.4 | loadport 기준면 확인 필요 |
| stack clearance | 0.13~0.89 | W3−W2, L4−L3; 품목 안착 허용치가 아님 |
| warpage | 최대 1.0, 권장 0.8 | 트레이 외형 관련 공차; 픽앤플레이스 편차의 σ 아님 |
| LQFP/TQFP 10×10 예: 포켓 수 | 폭 방향 8, 길이 방향 20 | 160포켓, 무차원 |
| 동일 행 포켓 pitch | $e_W=15.70,\ e_L=15.20$ | mm |
| 최초 포켓 중심의 규격 기준 거리 | $ZW1=13.00,\ ZL2=13.10$ (tab 제외 기준); $ZL1=16.90$ (tab 포함 기준) | 서로 다른 기준 원점 |
| Table 2 표기 공차 | 위 5개 치수 각 ±0.13 | 설계 공차이며 독립 정규분포가 아님 |

같은 10×10 mm라도 QFP와 LQFP/TQFP 행의 배열과 pitch는 다르다. QFP 예는 6×16, pitch 19.86×18.70 mm이다. 제품·레이아웃 revision 없이 단순히 외형이 JEDEC 트레이라는 이유로 160포켓을 적용해서는 안 된다. 출처: 동일 ED-7614 Table 2. PDF의 §4.3 치수 표와 단면 도해는 이미지로 확인했고 Table 2의 수치는 공개 추출 텍스트에서 확인했다(Table 2 이미지 조회는 실패).

관련 공개 설계 가이드 EIAJ EDR-7602, 2000-06, §4.6, §5–6은 패키지 nominal dimension, 포켓 간격, 외형으로 포켓 배열을 설계하는 방법 및 pin1 방향·chamfer 등의 기준을 설명한다. 출처: https://home.jeita.or.jp/tsc/std-pdf/EDR-7602.pdf . 구판이며 현재 제품용 계약 도면의 대체물이 아니다. 최신 제품별 포켓 실제 공차와 robot teach 반복 측정표는 **not found**.

위 Table 2 예를 이용한 좌표 어댑터(제안):

$$
\mathbf x_{rc}=\mathbf t+Q(\psi_T)
\begin{bmatrix}13.00+15.70c\\13.10+15.20r\end{bmatrix},
\quad c=0,\ldots,7,\quad r=0,\ldots,19.
$$

$Q$는 2D 회전행렬, $\psi_T$는 트레이의 자세, $\mathbf t$는 해당 기준 원점의 장비 좌표(mm), $\mathbf x$는 포켓 중심(mm)이다. 표의 폭/길이 축을 각각 첫째/둘째 축에 둔 예이다. 변환 전 $(c,r)=(7,19)$ 중심은 (122.90,301.90) mm이다(표 값으로 계산). 180° 뒤집기/회전, 반대면 관찰, 실제 원점 기준 차이를 동일한 수치로 처리하지 않는다. code center는 다음처럼 별도 offset을 가진다.

$$
\mathbf x_{code}=\mathbf x_{part}+Q(\psi_i)\mathbf o_i+\boldsymbol\epsilon_{obs}.
$$

$\mathbf o_i$는 품목 중심으로부터 마크 중심의 offset(mm), $\epsilon_{obs}$는 관측오차(mm)이다. 포켓 중심, 실제 품목 중심, 마크 중심은 서로 다른 관측량이다. 규격 공차에서 $\epsilon$의 정규분포를 임의로 만들지 않는다.

**현행 산업 방향:** SEMI TFOF의 2023년 백엔드 자동화 관련 활동은 공정 장비 사이 수동 물류 문제를 지적하고, 2024년 Document 7332 SNARF는 JEDEC 트레이 loadport의 기준면·clearance·정렬 및 robot teaching 등을 다룬다. 이후 공개 발행된 SEMI E200-0626은 large JEDEC tray stack load port의 물리적 인터페이스에 관한 규격이다. 트레이 물리 호환성이 개별 ID 매핑을 자동 보증하는 것은 아니다. 출처: https://downloads.semi.org/web/wstdsbal.nsf/b8865fa87d9e7b57882579fb005c3cd7/d5297d877c6dc1d888258a9a000e942d%21OpenDocument ; https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/0a22db772eb0e7f988258c30002ae2f5%21OpenDocument ; https://store-us.semi.org/products/e20000-semi-e200-specification-for-large-jedec%E2%84%A2-tray-stack-load-port . E200 전문의 치수별 적합성 한계 및 위치 오차 실측분포는 **not found**.

## 2. (b) 표준·설비 프로토콜에 맞춘 축약식

### 2.1 표준과 실무 지침의 역할을 섞지 않는 표

| 발행기관·자료 | 범위 및 적용 판단 | URL |
|---|---|---|
| ISO/IEC 16022:2024, 15415:2024, 29158:2025 | 심벌·참조 복호화·품질 평가. 기본 규격. 판독 확률은 지정하지 않음 | https://www.iso.org/standard/80926.html ; https://www.iso.org/standard/76876.html ; https://www.iso.org/standard/87123.html |
| ISO/IEC 15426-2:2023 | 2D verifier 적합성, 보정·시험. 계측기 실제 불확도 증명은 별도 | https://www.iso.org/standard/82440.html |
| SEMI T19, T23, E142 | 반도체 마킹, 개별 추적성, 맵 교환. 기존 보고서의 기준 | https://store-us.semi.org/products/t01900-semi-t19-specification-for-device-marking ; https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping |
| SEMI E200-0626 | large JEDEC tray stack loadport 물리 인터페이스. 좌표 정렬의 전제 조건이지 매핑의 오류율 아님 | https://store-us.semi.org/products/e20000-semi-e200-specification-for-large-jedec%E2%84%A2-tray-stack-load-port |
| EIAJ ED-7614 (2001), EDR-7602 (2000) | 공개 트레이 형상·배열·치수 설계 예. 현 제품 도면으로 대체 필요 | https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf ; https://home.jeita.or.jp/tsc/std-pdf/EDR-7602.pdf |
| GS1 General Specifications release 26, 2026-01 | GS1 적용 분야의 X-dimension, quiet zone, 품질 기준; 반도체 공통 최소 규격으로 전용 금지 | https://ref.gs1.org/standards/genspecs/ |
| GS1 EPCIS 2.0, 2022 | 컨테이너 연계·분리·관측·정정 이벤트 교환; 위치별 맵은 별도 데이터 | https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/epcis/AggregationEvent |
| SAE AS9132B (2015 개정, 2022 재확인) | 항공우주용 금속 직접 마킹 품질, laser/dot peen/electrochemical 등. 반도체 몰드 표면에 직접 적용하지 않음 | https://saemobilus.sae.org/standards/as9132b-data-matrix-quality-requirements-parts-marking |
| VDA QMC VDA 5 제3판(2021) 백서, 2022 | 위험에 따른 측정·검사 프로세스 능력, 불확도 및 속성 검사 고려 | https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf |
| AIAG MSA 4th (2010), Attribute Gage R&R 교육 | 속성 검사 시스템의 반복성·재현성 평가를 설계하는 실무 참고 | https://www.aiag.org/training-and-resources/manuals ; https://www.aiag.org/training-and-resources/elearning/details/ELMS |
| ILAC G8:2019 | 적합성 선언에서 decision rule과 guard band를 미리 정하는 가이드 | https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |

유료 규격 전문에 접근하지 못한 경우 공개 초록과 공급자 공개 해설의 범위에서만 판단했다. 표준·판본에 명시된 모든 항목을 구현했다는 적합성 인증은 아니다. ASTM·VDI 중 이 특정 반도체 패키지 DPM/트레이 맵의 확률계수와 검증 원자료까지 제시하는 적용 규격은 **not found**. 인접 산업 규격을 억지로 채택하지 않는다.

### 2.2 판독 성공과 시스템 수신 성공 사이의 간극

**실무 근거:** Cognex DataMan Setup Tool 2023, Industrial Protocols Manual, PROFINET Object Model, Result Data Module. Result ID와 Trigger ID 연계, read/validated/verified 상태, acquisition trigger overrun 및 buffer overflow 상태가 존재한다. EtherNet/IP 매뉴얼도 결과 ID 및 ResultsAck 등의 handshake를 설명한다. NoRead 문자열은 설정할 수 있지만 기본값에서 NoRead 결과 데이터가 없을 수 있다. 즉 PLC에서 빈 문자열을 보았다는 사실만으로 마크 불량이라고 결론 내릴 수 없다. 출처: https://docs.cognex.com/dmst_2330/web/EN/Industrial_Protocols_Manual/Content/Topics/PDF/DIPM/ObjectModelPROFINET.htm?TocPath=Industrial+Network+Protocols%7CPROFINET+Protocol%7C_____2 ; https://docs.cognex.com/dmst_2430/web/EN/Industrial_Protocols_Manual/Content/Topics/PDF/DMCAP/objectModel.htm?TocPath=Industrial+Network+Protocols%7CEtherNet%2FIP%7C_____1 ; https://docs.cognex.com/dmst_632/web/EN/DMST_QANDA/Content/Topics/idp10156019920.htm?TocPath=Inputs+%2F+Outputs%7C_____41 .

제안: 각 트리거 $e$와 기대 품목 $i$에 대해 acquisition $A_e$, 광학 결과 $Y_{ei}$, 수신·상관 성공 $B_e$의 계층을 둔다. $A_e,B_e$는 0/1, $Y$는 문자열 또는 NO_READ이다. $M_i$는 실제 마크의 문자열, $I_i$는 물리 품목의 정답 ID이다. 정상 복호화는 $Y=M_i$, 품목 identity 정합은 제품 파서로 얻은 키가 $I_i$와 같다는 별도 조건이다.

$$
p_a=P(A=0),\quad q_U=P(Y=NO\_READ\mid A=1),\quad
q_W=P(Y\ne M_i\mid A=1,Y\ne NO\_READ).
$$

$$
p_b=P(B=0\mid A=1,Y\ne NO\_READ).
$$

모든 확률은 조건별 무차원 분율이다. 단일 기대 코드·재시도 없는 예에서, PLC가 사용할 수 있는 결과를 받지 못할 확률은 조건부 확률의 연쇄법칙으로

$$
P(\text{usable result 없음})=p_a+(1-p_a)[q_U+(1-q_U)p_b].
$$

이는 광학적으로 틀린 문자열도 전송에 성공하면 '결과 있음'으로 센다는 정의이며 correctness 판정은 별도이다. $B=0$은 stale ID, overflow, timeout, 누락 등으로 세분한다. 실제 $Y$를 알기 위해 reader 내부 로그를 수집하지 못하면 $q_U$와 $p_b$는 PLC 빈 결과만으로 식별되지 않는다. 수식은 위 매뉴얼의 상태 구분을 사용한 연구자 제안이며 Cognex의 보증 확률식이 아니다.

권장 계측 카운터:

| 관측량 | 정의와 분모 | 단위 |
|---|---|---|
| acquisition fail | $N_{a0}/N_{trigger}$ | trigger당 분율 |
| first-pass no-read | $N_U/N_{acquired,expected}$, 정상 획득에서 기대한 점유 품목만 | 품목-시도당 분율 |
| wrong-decode conditional | $N_W/N_{decoded}$, 독립 실제 마크 참조와 비교 | 비공백 복호화당 분율 |
| communication failure | $N_{b0}/N_{expected,decoded}$ | 기대 decoded result당 분율 |
| no usable result (end-to-end) | $N_{unusable}/N_{planned,expected}$ | 계획된 기대 품목-시도당 분율 |
| duplicate/stale event | 고유 사건키 기준 반복 또는 부적합 결과/수신 사건 수 | 사건당 분율 |
| latency | 결과 accepted 시간−trigger 시간 | s |

단일 트리거가 복수 품목을 포함할 때는 트리거 단위와 품목 단위의 집계를 분리하고 위 단일 기대 코드 식을 그대로 적용하지 않는다. 초 단위 시간은 실제 완료 event에 따라 반영한다. 동일 tick에서 여러 사건이 발생하는 경우 (timestamp, station, sequence, event ID)로 순서를 정하고 상태 snapshot과 통신 큐를 저장한다. 장비 핸드셰이크의 의미는 위 Cognex 매뉴얼, 시간 및 상태 계약은 우리 제안이다.

### 2.3 트레이 일괄 판독의 부분 성공과 좌표 배정

**실무:** Cognex DataMan MultiCode 문서에는 부분 판독 허용과 결과 정렬 옵션(영상 중심 좌표 기반 순서)이 있다. 결과 문자열을 이어 붙이는 기능도 별도로 설명한다. KEYENCE는 트레이에 담긴 여러 코드의 일괄 판독 적용 사례를 소개한다. 이러한 기능은 모든 기대 코드의 판독 및 각 코드의 포켓 정합을 보증한다는 뜻이 아니다. 출처: https://docs.cognex.com/dmst_625/web/EN/DMST_QANDA/Content/Topics/idp10153992720.htm?TocPath=Code+Details%7C_____45 ; https://docs.cognex.com/dmst_2322/web/EN/DMST_QANDA/Content/Topics/idp10155721216.htm?TocPath=Result+History%7C_____5 ; https://www.keyence.com/solutions/application-selecting/?case_id=1323 .

제안하는 간소화된 배정 모형:

- 트레이의 기대 점유 집합 $\mathcal S_{exp}$는 맵·품목 명령으로 먼저 정해 둔다. 관측 가능한 실제 점유와 다를 수 있다.
- 읽힌 각 코드 $j$는 원문 $y_j$, 영상 좌표 $\mathbf u_j$, 상관키 $k_j$를 가진다. 독립 보정한 $H$로 물체면 좌표 $\mathbf x_j=H(\mathbf u_j)$를 구하고, 마크 offset을 보정한다.
- 후보 포켓 $s$마다 거리 잔차 $d_{js}=\|\mathbf x_j-\mathbf x_s\|_2$ (mm)를 계산한다. $d_{js}\le g_s$를 만족하는 후보만 허용한다. $g_s$는 실제 fixture·pose·마크 offset 불확도와 제품 안착 요구를 바탕으로 실측 설정하는 gate(mm)이다.
- 한 코드에 두 슬롯이 모두 가능하거나 중복 코드가 하나의 포켓을 요구할 경우 자동으로 참값을 결정하지 않는다. UNKNOWN 또는 CONFLICT로 보류한다. 안전한 경우에만 1:1 배정한다. 포켓별 결과가 제공되지 않는 판독기는 일괄 출하 대조를 위한 단독 계측기로 사용하지 않는다.

배정 가능한 부분에 대한 축약 최적화 예(제안):

$$
\min_{z_{js}}\sum_{js}d_{js}z_{js}+\lambda\sum_j(1-\sum_s z_{js}),\qquad
z_{js}\in\{0,1\},\ 
\sum_s z_{js}\le1,\ 
\sum_j z_{js}\le1.
$$

$d_{js}>g_s$이면 $z_{js}=0$. $\lambda$는 미배정 비용을 거리와 같은 단위(mm)로 놓은 계산상 가중치이며 물리계수가 아니다. 비용 최적해가 동일하거나 pose가 확인되지 않으면 승인하지 않는다. 최초 구현에서는 최적화 대신 유일 후보만 배정해도 된다. 최적화가 identity truth를 증명하는 것은 아니다.

ED-7614의 LQFP/TQFP 예에서 최소 pitch는 15.20mm이므로 이상적인 정규격자에서 인접 중심 간의 경계까지 절반은 7.60mm이다(계산). 이는 이론적 중심 분할의 거리이며 실제 허용 gate가 아니다. 실제 포켓 치수·안착·offset·좌표계 불확도 때문에 더 작은 gate가 필요할 수 있다. 게이트 수치의 공통 규격은 **not found**. 근거: https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf ; MultiCode 문서 위 URL.

### 2.4 실제 이동과 장부 갱신, reconciliation

제안: $P_t(s)$ = 계획된 품목 키, $A_t(s)$ = 실제 품목 키, $B_t(s)$ = 장부 키, $O_t(s)$ = 독립 관측 키. 빈 슬롯 EMPTY와 판독하지 못한 UNKNOWN을 구별한다. 물리 이동 사건은 실제 원장 $A$만 먼저 갱신하며, 장부 변경 $B$는 승인된 결과 사건이 있을 때만 기록한다. 재시도와 통신 재전송은 동일 사건의 물리 이동을 다시 발생시키지 않는다.

실제 이동의 정확도와 소프트웨어 배정의 정확도를 따로 정의한다.

$$
p_{phys}=\frac{\#\{\text{감사한 이동 중 의도한 포켓 아닌 위치에 완료}\}}
{N_{audited,commanded\ moves}},
\quad
p_{assign}=\frac{\#\{\text{승인한 코드 관측 중 실제 아닌 슬롯에 배정}\}}
{N_{assigned\ observations}} .
$$

실제 이동 누락은 $p_{missing}=N_{missing}/N_{audited,commanded\ moves}$로 별도 집계한다. 분모를 전체 명령으로 할지 완료 명령만으로 할지 계약에서 고정하며 위 식은 전체 감사 명령을 사용한다. 점유와 미확인도 함께 집계한다.

$$
C_{obs}=\frac{\#\{s\in\mathcal S_{exp}:O_t(s)\text{가 유효한 ID로 확인}\}}{|\mathcal S_{exp}|},
\qquad
D_{map}=\sum_{s\in\mathcal S_{audit}}\mathbf1[A_t(s)\ne B_t(s)].
$$

$C_{obs}$는 기대 점유 중 관측 coverage(분율), $D_{map}$은 독립 감사한 모든 슬롯(빈 슬롯 포함)의 mismatch count(슬롯 개), 비율은 $D_{map}/|\mathcal S_{audit}|$. 독립 감사가 UNKNOWN인 경우 mismatch로 임의 단정하지 않고 미감사 상태로 별도 표시한다. $D_{plan}$은 $A$와 $P$를 비교한 같은 형태의 거리이고, 잘못된 장부를 실제에 맞추더라도 계획에서 벗어난 물리 오적재가 사라지지는 않는다.

출하 승인 오류율은 $p_{escape}=N_{wrong\ identity\ released}/N_{released}$로 별도 집계한다. 승인하지 않은 UNKNOWN은 escape로 계산하지 않지만 보류 비용과 coverage 저하에 반드시 반영한다.

**표준과의 연결:** SEMI E142는 맵 교환의 기반이며 오류 확률 모델을 주지 않는다. GS1 EPCIS 2.0은 aggregation/association 관계의 추가, 관측, 삭제 등 사건 구조를 제공한다. AggregationEvent의 childEPCs는 슬롯 순서 그 자체가 아니고, 부분 관측을 완전 목록으로 해석할 수 없다. 따라서 컨테이너에 속한 ID 집합과 E142형 포켓 위치 맵을 따로 저장하고, 정정 기록을 원래 사건에 연결한다. GS1 공식 예제 목록의 aggregation 및 error declaration/corrective event 자료는 인터페이스 fixture 후보이나 이번 조사에서 실행하지 않았다. 출처: https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/epcis/AggregationEvent ; https://ref.gs1.org/docs/epcis/2.0.0/examples/ .

**실무와 학술적 단순화의 차이:** 품목별 독립 Bernoulli 실패는 시뮬레이터 구현을 단순화하지만 동일 트레이의 공통 조명, 좌표 원점 오차, PLC 결과 누락 같은 공통 상태에 대해 독립성을 가정하면 위험을 작게 계산할 수 있다. 이를 피하려고 트레이 공통 상태 $H_T$(정상, 미정렬, 조명 변경, 통신 오류 등)를 별도 보관한다.

$$
P(U_i)=\sum_hP(H_T=h)q_U(\mathbf z_i,h),\qquad E[N_U]=\sum_iP(U_i).
$$

$q_U$는 조건부 no-read 확률/획득 시도, $\mathbf z_i$는 광학 측정 특성과 reader 설정이다. 조건별 독립성이 확인되면 그 조건 내에서만 독립 샘플링한다. 공통 원인을 이용한 모형은 제안이며 실제 분포 및 각 상태 확률은 **not found**. 근거의 현장 상황: Cognex PROFINET 및 MultiCode 위 URL, KEYENCE 트레이 이송 사례 https://www.keyence.com.sg/solutions/case-studies/sg_inventit_xg-x.jsp .

## 3. (c) 현장에서 공개한 수치: 무엇이 계수이고 무엇이 장비 사양인가

### 3.1 제품·응용별 치수 및 등급 요구의 예

GS1 General Specifications release 26, 2026-01, §5.12.3.7 Table 5-53 (pp.422–423)의 공개 표에서 직접 마킹 응용별 X-dimension 및 최소 quality specification 예를 확인했다. 수치는 표의 mm 단위이며 반도체 패키지 공통 표준값이 아니다. 출처: https://ref.gs1.org/standards/genspecs/ .

| 해당 GS1 표의 응용 예 | 최소/목표/최대 X(mm) | quiet zone | 품질 예시 |
|---|---:|---|---|
| non-medical direct marking | 0.254 / 0.300 / 0.615 | 각 변 1X | 1.5/06/660 |
| medical DPM A | 0.100 / 0.200 / 0.300 | 각 변 1X | DPM 1.5/04-12/650 및 표의 허용 조명 방식 |
| medical DPM B | 0.200 / 0.300 / 0.495 | 각 변 1X | DPM 1.5/08-20/650 및 표의 허용 조명 방식 |

A/B는 마킹 형태 구분의 적용 조건이 있다. 문서의 예외 조건과 응용 규칙이 있으며 1.5라는 숫자를 모든 반도체의 출하 합격 기준으로 복사해서는 안 된다. 45Q, 30Q, 30T, 30S, 90 같은 조명 표기는 카메라 pitch 허용각과 다르다. 표의 숫자는 공개 텍스트를 확인한 것이며 PDF 이미지 조회는 성공하지 못했다. 반도체 제품별 고객 acceptance grade와 정확한 최소 X: **not found**.

### 3.2 생산용 판독기·핸들러 명목 운전 영역

| 공급자·문서 | 공개 수치 | 측정/사양 조건과 사용 한계 | URL |
|---|---|---|---|
| KEYENCE SR-5000 series, 모델별 사양표, 열람 2026-11 | SR-5000: 2448×2048 pixel, 최소 resolution 0.060mm, 판독거리 100–2000mm | 장비 명목 사양. 최소 모듈과 최대 거리를 동시에 만족한다는 보증 아님 | https://www.keyence.com/products/barcode/barcode-readers/sr-5000/specs/ |
| 같은 시리즈 W | 4096×2160, 0.080mm, 200–3000mm | 광학 구성별 사양; DPM 표면과 설치 환경별 시험 필요 | https://www.keyence.com/products/barcode/barcode-readers/sr-5000/specs/ |
| 같은 시리즈 X | 5456×3076, 0.080mm, 300–4000mm | 동일 | https://www.keyence.com/products/barcode/barcode-readers/sr-5000/specs/ |
| OMRON MicroHAWK V320-F/V330-F/V420-F/V430-F User's Manual Z432-E-04, Appendix A-2 | 해당 조건의 pitch/skew ±30°, tilt ±180°; 노출 50–100000µs | 중심 FOV, 매뉴얼의 각도 정의, 평면 대상 등 조건을 확인해야 함. 모듈 크기별 확률곡선 아님 | https://assets.omron.com/m/208b27269b6ebdeb/original/MicroHAWK-V320-F-V330-F-V420-F-V430-F-Barcode-Reader-User-s-Manual.pdf |
| Cohu MH-3300 strip laser mark handler 제품자료 20230912, p.2 사양표 | 2D 0.5–1.0 s/strip, final mark 3–12 s/strip | 제품/레이저 의존. 개별 소자당 시간이나 확률 아님 | https://www.cohu.com/mh-3300-strip-laser-mark-handler-20230912/ |
| 같은 Cohu 사양표 | standard mark accuracy ±50µm; jam <1/1000 strips; strip warp ≤3mm | accuracy의 통계적 정의와 불확도 not found. Jam 분모는 strip이며 슬롯 오배정과 다름 | https://www.cohu.com/mh-3300-strip-laser-mark-handler-20230912/ |
| 같은 Cohu 사양표 | body thickness 800–5000µm; strip L 50–300mm, W 23–100mm | 해당 문서판의 처리 대상. singulated tray 품목 사양으로 전용 금지 | https://www.cohu.com/mh-3300-strip-laser-mark-handler-20230912/ |
| Cohu InCarrier, 제품 소개 | singulated device 0.8×0.8mm까지의 지원 예 | 캐리어 사용 제품 구성에서의 주장; 독립 수율 자료 없음 | https://www.cohu.com/incarrier |

위 표에서 Cohu의 PDF 제품 자료와 OMRON 매뉴얼은 텍스트로 수치를 확인했고 PDF 이미지 호출에는 실패했다. Cohu 별도 웹 제품 페이지에는 서로 다른 범위/시간을 가진 설명도 있으므로 문서 revision을 고정한다(https://www.cohu.com/mh3300). 제조사의 marketing 문구(예: InCarrier의 0 PPM 표방)는 시도별 오류 기록과 분모·신뢰구간이 없으면 확률 0으로 입력하지 않는다.

**공간 해상도의 실무 계산(제안):** 실제 가로 FOV를 $W$ mm, 가로 영상 픽셀 수를 $N_x$, 모듈 물리 길이를 $X$ mm/module이라고 하면, 평면 정면과 국소적으로 균일한 scale의 근사에서

$$
r_x=\frac{N_xX}{W}\quad[\mathrm{px/module}].
$$

$W=315$ mm의 가상 단일 트레이 FOV, $X=0.100$ mm/module인 설계 예를 위 KEYENCE 센서 명목 해상도에 대입하면 2448 pixel 장비의 $r_x\approx0.777$, 5456 pixel 장비의 $r_x\approx1.732$이다. 3 px/module을 가상의 설계 목표로 선택했을 때 같은 모듈에 필요한 $W\le81.6$mm 또는 $181.87$mm이다. 이것은 장비의 실제 렌즈/FOV나 성공률 보증이 아니며 3 px/module 또한 보편적인 합격 기준이 아니다. 모듈이 작으면 트레이 전체를 단일 영상으로 읽기보다는 영역 분할·이동 촬영·다중 카메라를 실측 비교할 필요가 있다. 명목 해상도와 트레이 길이의 근거: https://www.keyence.com/products/barcode/barcode-readers/sr-5000/specs/ ; https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf .

정면 투영에서 한 축만 기울어진 단순 근사의 경우 $r_{\theta}\simeq r_0|\cos\theta|$이고 30°의 예에서는 정면의 약 0.866배이다. 이는 기하 계산이고 표면 반사·조명·초점·심도·원근의 효과는 반영하지 않는다. OMRON의 ±30° 명목 조건을 다른 reader의 보증으로 쓰지 않는다. 큰 기울기, 표면 곡률, 불균일 FOV에서는 실제 grid를 계측하고 새 운영 영역으로 표시한다.

### 3.3 현장 사례에서 나온 안착 검사의 수치

**실무 사례(벤더 자기보고):** KEYENCE Singapore, iNVENTiT 사례(인터뷰 Calvin Chua, 게시일 not found). 반도체 트레이 간 이송과 reflow 전후 검사에 관한 사례이다. 얇은 약 1mm 반도체를 JEDEC 트레이와 reflow 트레이 사이에 옮기고 트레이가 180° 뒤집히는 작업에서 2D 검사가 포켓 안착 결함의 약 40–50%를 놓쳤다고 보고한다. Pattern projection으로 안착 검사 검출률 약 95%를 보고하며 검사 시간은 약 4–5초에서 약 1초로 감소했다고 설명한다. 트레이 작업 cycle 약 25초라는 설명도 있다. 출처: https://www.keyence.com.sg/solutions/case-studies/sg_inventit_xg-x.jsp (사례 본문의 문제 및 도입 결과; 직접 페이지 재열람 제한으로 검색 인덱스의 상세 서술 확인).

이 수치로 정의 가능한 조건부 지표는 다음과 같다.

$$
Se_{seat}=\frac{TP_{seat}}{TP_{seat}+FN_{seat}},\qquad
FNR_{seat}=1-Se_{seat}.
$$

$TP_{seat}$는 실제 안착 결함을 검출한 품목/포켓 수, $FN_{seat}$는 결함을 놓친 수이다. 두 수치는 비율(%) 또는 분율로 표현한다. 해당 보고에서 기존 FNR 40–50%를 해석하면 sensitivity 50–60%, 새 검사 sensitivity 약 95%라면 FNR 약 5%가 된다(조건부 계산). 해당 값은 실제 결함에 한정된 것이며 전체 생산품에서 5%가 불량이라는 뜻도, 트레이 오배정률이라는 뜻도 아니다.

실제 $TP,FN,TN,FP$ 건수, 결함 유병률, independent ground truth, 시험 도구 불확도, 기간·sample 수, ID mismatch, tray별 원기록은 **not found**. 절대 성능 검증에 이 수치를 넣지 않는다. 다만 안착 실패와 식별 실패의 레버를 분리하고 이송 전후 검사 사건·처리시간을 별도로 모델링해야 한다는 실무 근거는 된다. 4–5초에서 1초로 감소했다는 수치를 사용하면 개별 검사 작업 기준 약 3–4초 절감(계산)이나 병렬 검사·25초 cycle과의 관계를 측정하기 전에는 생산 takt가 정확히 그만큼 줄었다고 주장할 수 없다.

### 3.4 독립 계수 등록부

| 필요한 계수 또는 범위 | 단위/조건 | 현장 자료에서의 결론 |
|---|---|---|
| $q_U(CC,r,\theta,\ell,m,reader)$ 및 logit 계수 | 무차원 / 획득된 기대 mark 시도 | not found. 사양표의 거리·각도와 혼동 금지 |
| $q_W$ | 무차원 / 비공백 decoded result | not found. 실제 mark 문자열과 비교한 원데이터 필요 |
| $p_a,p_b$ 및 stale/overflow별 발생률 | trigger당 / 결과당 | not found. 통신 매뉴얼에 상태 정의만 있음 |
| $p_{phys},p_{missing},p_{assign}$ | 감사한 명령 또는 배정 관측당 | not found. 안착 검출 민감도와 별개 |
| $p_{book},p_{escape}$ | 감사 슬롯당 / 출하 품목당 | not found |
| $\Sigma_{pose},\Sigma_{place}$ | mm², 필요 시 degree² 및 공분산 | not found. 외형·pitch 공차 또는 mark accuracy ≠ 확률분포 |
| $p_{retry\mid history}$ | 조건부 시도당 | not found |
| $p(H_T=h)$ 및 intra-tray 상관 | tray당 / 무차원 | not found |
| 열화·오염 속도 | s⁻¹ 등 정의한 물리 단위 | not found |
| $u(CC),u(X),u(\theta),u(x_s)$ | pp, µm, degree, mm | 해당 개별 instrument 및 fixture의 교정 증빙 not found |

조사 근거: https://www.keyence.com/products/barcode/barcode-readers/sr-5000/specs/ ; https://assets.omron.com/m/208b27269b6ebdeb/original/MicroHAWK-V320-F-V330-F-V420-F-V430-F-Barcode-Reader-User-s-Manual.pdf ; https://www.cohu.com/mh-3300-strip-laser-mark-handler-20230912/ ; https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf ; https://www.keyence.com.sg/solutions/case-studies/sg_inventit_xg-x.jsp ; https://docs.cognex.com/dmst_2330/web/EN/Industrial_Protocols_Manual/Content/Topics/PDF/DIPM/ObjectModelPROFINET.htm?TocPath=Industrial+Network+Protocols%7CPROFINET+Protocol%7C_____2 .

### 3.5 운전영역 밖에서는 무조건 확률을 반환하지 않는다

| 영역 전이 | 실패·비교 불가의 이유 | 시뮬레이터 조치 |
|---|---|---|
| 일반 인쇄 라벨→몰드 DPM, 금속 laser→플라스틱 | grade 방식, 반사 및 마크 형상이 달라짐 | 표준과 소재별 프로파일 분리 |
| 트레이 FOV 확대/reader 변경 | px/module, decoder, 광학계가 변경 | 보정 범위 밖 OOD |
| 검증 조명과 생산 조명 변경, 각도·초점 이탈 | 광학 결과가 동일 grade에서 달라질 수 있음 | 설정 revision 확인, 재보정 |
| 장비 jam·trigger 초과·buffer overflow | 유효 영상 또는 결과가 사라짐 | optical U와 분리한 사건, 재시도/보류 |
| 트레이 전체 rotation/원점·tab 기준 변경 | 공통 위치 오류 | fiducial 및 orientation interlock |
| 포켓 안착 불량/이송 후 미확인 | 코드 위치와 물리 배치 분리 | 독립 안착 검사, 높이 계측, 대조 |
| 미표기/중복 ID, 다른 제품 parser | 정상 복호화도 잘못된 identity | namespace 계약 및 release hold |

근거: ISO DPM 범위 https://www.iso.org/standard/87123.html ; OMRON 판독기 매뉴얼 위 URL; Cognex PROFINET 위 URL; JEITA https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf ; KEYENCE 안착 사례 위 URL; Infineon 제품별 코드 지침 위 두 URL. 표의 조치는 연구자 제안이며 실제 공통 실패 경계 수치는 확보되지 않았다.

## 4. (d) 공개 검증기 grade 및 reconciliation 자료: 사용할 수 있는 원본과 사용할 수 없는 원본

### 4.1 새로 확인한 검증기 공개 출력 사례

**자료 A: OMRON, Barcode Verifier Technical Guide Q341, p.14, Example 3 (DPM 검증 화면).** 저자는 기관 OMRON이며 정확한 화면 생성 일자 및 실제 부품 소재는 not found. 원본 위치는 Example 3 화면의 항목별 등급 표이다. 출처: https://assets.omron.eu/downloads/latest/manual/en/q341_barcode_verifier_technical_manual_en.pdf?v=1 .

| 공개 화면의 항목 | 표시값 |
|---|---:|
| 종합 grade 표기 | 1.3/28/660/D |
| Cell contrast | 65%, grade 4 |
| Minimum reflectance | 화면 표기 193.8%, grade 4 |
| Cell modulation | grade 3.9 |
| Axial non-uniformity | 0.8%, grade 4 |
| Grid non-uniformity | 11%, grade 4 |
| UEC | 29%, grade 1.3 |
| Fixed pattern damage | grade 4.0 |

표시된 193.8%는 기기 보고의 원래 상대 척도/표기이다. 이를 절대 물리 반사율 분율로 단정하지 않으며, 기기의 상세 교정 및 계산 규칙 확인 전에는 단순 100% 상한으로 절단하지 않는다. 대비가 4점이어도 UEC에 의해 종합 grade가 1.3이 되는 보고 예이다. 표준 판본, 이 샘플의 실물 및 독립 재측정, 반복 영상, 참조 카드 성적서, $u_G$는 **not found**. PDF 화면 이미지 조회는 실패해 공개 텍스트 추출에 근거했다. 따라서 숫자 전사와 인터페이스 테스트는 가능하나 실물 검증 완료로 채택할 수 없다.

**자료 B: Cognex, DataMan 8072 Verifier Reference Manual, rev. 6.1.6SR1.7, 2020-04-14, p.17의 DPM 결과 예, p.18 ROI 안내.** 출처: https://docs.cognex.com/dmst_616SR1/EN/DM8072_Verifier_Reference_Manual.pdf .

| 화면 항목 | 표시 예 |
|---|---:|
| 종합 DPM grade | 4.0 |
| Cell contrast | 93% |
| ANU | 1.6% |
| GNU | 3.7% |
| UEC | 100% |
| FPD | grade 4.0 |

ROI는 finder pattern과 quiet zone을 포함하도록 한다는 안내가 있다. 예시는 장비 사용법을 설명하기 위한 화면이며 독립 양산 통계가 아니다. 원래 보고 suffix의 세부 숫자는 추출 텍스트가 모호하므로 전사하지 않았다. 실제 패키지/반복 실험/독립 표준불확도는 **not found**. PDF 이미지 조회 실패로 공개 텍스트를 사용했다.

이 두 추가 예시와 기존 Axicon 성적서(선행 보고서 §4.1, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S121/webgpt.md )를 구분해서 보관한다. 독립된 원시 데이터 세트로 오인하지 않는다. 서로 다른 장비·판본의 등급을 수치로 단순 평균하지 않는다.

### 4.2 트레이 대조 원자료 탐색 결과

| 공개 자료 | 원본 위치·측정 내용 | 증거 수준 / 누락 |
|---|---|---|
| Infineon PSOC4 HV, CCY9 (2026) | Fig.1, 18자리 실제 형식 예 | 품목 ID parser fixture; grade/slot audit not found. https://community.infineon.com/t5/Knowledge-Base-Articles/PSOC-4-HV-How-to-read-the-Data-Matrix-Code-Marking/ta-p/1188051 |
| Infineon AN-G2-ASSEMBLY (2024) | Fig.36/Table13의 module code, Fig.37~38의 tray·라벨, Fig.39의 sensor | 제품 및 트레이 키의 관계; 개별 포켓 truth, before/after reconciliation 기록과 불확도 not found. https://documentation.infineon.com/atv-high-power/docs/gjm1752292322331 |
| EIAJ ED-7614 (2001) | §4.3 Table1, §4.4 Table2, tray 단면 및 위치 규칙 | 명목 형상 및 설계 공차; 실제 tray의 CMM 측정 및 independent ID audit not found. https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf |
| KEYENCE iNVENTiT | 사례의 검사 시간과 안착 결함 검출률 | 현장 사례 요약, 독립 raw table/figure 및 혼동행렬 not found. https://www.keyence.com.sg/solutions/case-studies/sg_inventit_xg-x.jsp |
| Cohu MH-3300 | p.2 제품 사양; pre/post 2D ID 확인 및 mapping 연결 | 장비 능력과 설정. 개별 사건 원자료 not found. https://www.cohu.com/mh-3300-strip-laser-mark-handler-20230912/ |
| GS1 EPCIS 2.0 예시 | examples 목록에서 aggregation, error declaration/corrective event | 공개 문법/이벤트 fixture 후보; 실제 반도체 슬롯 감사 아님. https://ref.gs1.org/docs/epcis/2.0.0/examples/ |
| 실제 반도체 package/tray paired record | 각 시도별 raw image, verified grade, 독립 ID, 좌표, trigger/ACK, move before/after, MES revision, release | **not found** |
| 독립 계측 불확도 포함한 양산 검증기의 grade와 tray reconciliation 연결 자료 | 원시 CSV/XML/figure 또는 원 교정 성적서 | **not found** |

**판정:** 공개된 제품 형식, 규격 치수와 예시 grade로 데이터 어댑터 검증은 가능하다. 이번 관점에서 사용자가 요구한 실제 반도체 패키지의 independently verified code grade와 tray-level identity record를 동일 품목으로 연결한 자료는 확보하지 못했다. 벤더의 대외 사례·홍보 문구·샘플 화면이 있다는 사실을 실측 원자료가 있다는 사실로 바꾸지 않는다.

### 4.3 불확도와 측정시스템 평가

VDA QMC, 2022 White Paper VDA 5, 2021년 제3판 설명, p.4는 측정·검사 과정의 능력 및 위험을 고려하는 방향을 설명한다. AIAG MSA(2010, 4th edition)와 Attribute Gage R&R 교육 자료는 속성 검사 시스템을 평가하는 참고 자료이다. ILAC G8:2019는 적합성 판단의 decision rule을 다룬다. 출처: https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf ; https://www.aiag.org/training-and-resources/manuals ; https://www.aiag.org/training-and-resources/elearning/details/ELMS ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ . VDA 백서 p.4의 PDF 화면 확인 성공. 해당 유료 전문의 정확한 능력 지수 문턱을 확보하지 못했으므로 보편적인 10%/30% 기준 등을 이 보고서에서 강제하지 않는다.

제안하는 계측 예산:

| 측정량 | 독립 참조/교정 | 불확도 단위 |
|---|---|---|
| CC, SC, MR | 추적 가능한 교정 표준물, 독립 verifier, 원 반사율과 반복성 | pp 또는 기기 척도의 단위 |
| 모듈 크기 | calibration grid·현미경 scale, 위치별 왜곡·반복 장착 | µm/module |
| 카메라 pitch/skew/tilt | 각도계, calibration target, 장착 편차 | degree |
| 포켓 중심·안착 | CMM/길이 표준·높이 계측·fixture 반복성 | mm |
| 판독 분류 | 생산 reader와 독립된 실제 마크 참조, 블라인드 반복 분류 | 오분류 건수 및 분율 |
| ID/슬롯 대조 | 제품 계보 또는 독립 표시, 실제 위치에 고정된 독립 감사 | 오배정 건수 및 분율 |
| 이벤트 시간·순서 | 독립 시각 동기 및 timestamp resolution 확인 | s |

연속량의 표준불확도 합성 및 확대 불확도는 선행 보고서에서 다룬 GUM 방식(https://doi.org/10.59161/JCGM100-2008E )을 따른다. 독립인 성분에 대해서만 다음의 단순 형태가 된다.

$$
u_c^2(y)=\sum_k c_k^2 u^2(x_k),\quad U_y=k_cu_c(y).
$$

$c_k=\partial y/\partial x_k$는 감도계수, $u_c,U_y$는 측정량과 동일 단위, $k_c$는 합의된 coverage factor이다. 동일 교정이나 트레이 pose가 공통 영향을 주면 공분산을 포함한다. 설계 공차 ±0.13mm, 표준 verifier의 MPE, Cohu ±50µm 사양을 그대로 $u_c$라고 두지 않는다. 실제 기기에 대한 calibration certificate 및 uncertainty budget은 별도로 확보해야 한다.

속성 검사(예: 안착 이상 여부)에서 참조와의 일치율을 계산할 때 다음을 함께 보고한다.

$$
Agreement=(TP+TN)/(TP+TN+FP+FN),\quad
Se=TP/(TP+FN),\quad Sp=TN/(TN+FP).
$$

모든 값은 무차원이고 분모는 해당 독립 참조 결과가 확정된 감사 집합이다. 동일 부품의 반복 판독은 반복성 자료이며 서로 다른 독립 품목 수로 세지 않는다. UNKNOWN 참조와 결측은 별도 보고한다. 드문 실제 불량만 있는 자료에서 높은 전체 일치율을 능력으로 단정하지 않는다. 이는 VDA/AIAG의 실무 방향에 맞춘 제안 측정 계약이다. 정확한 대상 장비의 MSA 성적은 **not found**.

## 5. (e) 사전 등록한 홀드아웃 검증: 상태 보존과 실제 예측의 두 계약

### 5.1 먼저 소프트웨어 계약 H-PRACTICE-FIXTURE-01

이 시험은 공개 ED-7614의 160포켓 형상, Cognex MultiCode/trigger 연계 및 Infineon의 ID 구별에서 만든 **가상 시험**이다. 실제 공장 자료를 사용하지 않으므로 물리 정확도의 홀드아웃은 아니다. 구현의 조건 처리만 검증한다. 근거: https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf ; https://docs.cognex.com/dmst_625/web/EN/DMST_QANDA/Content/Topics/idp10153992720.htm?TocPath=Code+Details%7C_____45 ; https://docs.cognex.com/dmst_2330/web/EN/Industrial_Protocols_Manual/Content/Topics/PDF/DIPM/ObjectModelPROFINET.htm?TocPath=Industrial+Network+Protocols%7CPROFINET+Protocol%7C_____2 ; https://community.infineon.com/t5/Knowledge-Base-Articles/PSOC-4-HV-How-to-read-the-Data-Matrix-Code-Marking/ta-p/1188051 .

입력은 ED-7614 LQFP/TQFP 예의 길이/폭 좌표 어댑터로 정의한 트레이 T1, 첫 6개 포켓 $s_1,\ldots,s_6$, 실제와 계획 및 장부의 초기값 [A,B,C,D,E,F], 나머지 빈 포켓이다. A~F는 가상 고유 ID이다. $\Delta t$는 공장 설정이며 아래 timestamp는 가상 입력 사건의 초이다. gate는 fixture의 정확한 중심 관측에서만 만족하도록 설정한다. 실제 gate 수치로 채택하지 않는다.

| 시간(s) | 입력 사건 | 사전 고정 예상 결과 |
|---:|---|---|
| 0 | T1 pose와 revision 확인, 물리/장부 맵 적재 | 6개 정상, revision r0 |
| 1 | trigger 100, 6개 기대. 결과 [A,C,D,E,F]와 정확한 슬롯 좌표, B no-read, 정상 acquisition | U=1/6, coverage=5/6, valid assignment 5/5, B는 UNKNOWN 관측. 장부 B를 삭제하지 않음 |
| 2 | trigger 99의 이전 결과가 늦게 도착 | stale 1, 이번 결과에 적용하지 않음 |
| 3 | trigger 101, B의 재판독 정상, 올바른 좌표/ACK | first pass는 변경하지 않음; 최신 coverage=6/6 |
| 4 | 트레이 180° 면내 회전 명령, 실제 pose의 새 독립 확인 입력 | 확인된 새 transform을 적용할 때 6개 일치. 미확인 분기에서는 hold |
| 5 | 실물 이동 오류로 B,C가 swap되었다는 가상 truth 사건, 장부 갱신 없음 | $D_{map}=2$, $D_{plan}=2$; 올바른 복호화가 물리 오적재를 숨기지 않음 |
| 6 | 독립 감사 결과 제출 및 correction 승인 | 장부를 실물에 맞추면 $D_{map}=0$; $D_{plan}=2$ 유지, 제품 정책상 hold |
| 7 | 승인된 물리 재배치 후 재대조와 승인 기록 | $D_{map}=D_{plan}=0$; 모든 조건 충족 시 release |

t=1에서 읽힌 문자열 배열을 슬롯 순서대로 단순 zip하는 잘못된 구현은 A만 맞고 C,D,E,F가 앞 슬롯으로 밀리므로 오배정 4/5=80%이다(가상 계산). 좌표에 기반한 유일 배정의 기대값은 0/5이다. 이 차이는 실제 오배정률이 아니라 소프트웨어의 명백한 반례이다.

시험 전 합격 조건: 이 결정론적 fixture에서 mismatch count·stale count·unknown count의 오류 허용치 0건, 승인 분기 오류 0건, 물리 ID의 중복/소실 0건. 동일 snapshot, 입력 event, seed로 replay한 결과가 정확히 동일해야 한다. 값들은 연구자 제안이며 실제 공장 불량률 허용치가 아니다. 함수가 no-read 때 장부 ID를 지우거나 stale result를 현재 트레이에 배정하면 즉시 실패시킨다.

### 5.2 실제 홀드아웃 H-PRACTICE-LINE-01

실제 독립 생산 홀드아웃 자료는 **not found**. 다음은 결과 확인 이전에 현장 실험을 실행할 수 있는 계약의 제안이다. 논문/벤더의 이미 공개된 숫자를 정답으로 보고 사후 맞춤한 시험을 홀드아웃으로 부르지 않는다.

**훈련/보정:**

- 장비 reader, 렌즈, firmware, 조명, 검증기 및 교정 상태, 제품 마킹 recipe, 소재 lot, 트레이 revision의 조합을 먼저 기록한다.
- 생산 판독 내부 로그와 PLC 결과 및 독립 mark/ID 참조를 동시에 수집한다. 위치/pose 계수는 fiducial 및 CMM/기하 계측으로 독립 측정한다. 이동·통신 계수는 각각의 사건 분모로 보정한다. 결과를 보지 않은 트레이/lot/day 집단을 holdout으로 봉인한다.
- 조도나 초점 같은 입력을 학습했을 때는 외삽을 제한하고, 새 장비나 소재 검증은 별도의 OOD 시험으로 선언한다.
- 기준: 제품 지침, 장비 및 트레이 설정 문서, 교정 revision, 데이터 hash, 계수 hash를 저장한다. 실무 근거는 Infineon 코드 지침, Cognex 매뉴얼, ED-7614, VDA 5의 위 URL이다.

**입력 이력 및 정답 수집:** 한 검증 cohort는 보정과 겹치지 않는 실제 tray/lot/day 집단이다. 예를 들어 6개 전력 모듈 트레이를 선택하면 트레이 1개가 6개의 기대 품목을 갖는다는 형상 예는 Infineon Fig.37에 근거하되, 실제 실험 트레이 수와 표본은 사전 power/precision 계약으로 결정한다. 또 다른 160포켓 LQFP/TQFP를 비교하려면 새 profile을 선언한다. 출처: https://documentation.infineon.com/atv-high-power/docs/gjm1752292322331 ; https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf .

| 순서 | 모델에 제공하는 입력 | 모델에서 가리는 실제 관측 정답 |
|---|---|---|
| 0 | 제품 ID 형식, 초기 genealogy, 계획 및 초기 독립 확인 맵, fixture 설정 | 이후 실물 및 장부 변화 |
| 1 | 마킹 recipe, 독립 길이/대비 계측 또는 초기 상태, 제품 표면·마크 위치 | 생산 reader 실제 결과, 이후 열화 및 검증용 반복 grade |
| 2 | 실제 reader 설정, 촬영 pose와 예정된 trigger history, 기대 점유 수 | acquisition outcome, raw code result, ACK/overflow, 실제 시간 |
| 3 | 예정 retry 명령, tray pose 변경, source/destination 명령 | retry outcome, 실제 물리 이동 결과, 안착 결함 및 기록 오류 |
| 4 | 대조 정책, planned map revision 및 독립 감사 수행 명령 | 최종 독립 실물·장부 비교, 보류/출하 오류, 처리시간 |

모델이 이미 관측된 grade를 입력으로 사용하면 그 동일 grade를 예측 성공으로 점수화하지 않는다. grade 생성 모델을 검증할 경우 마킹 recipe/독립 계측 입력에서 예측한 grade를 별도 verifier의 보류된 결과와 비교한다. 전송 성공률 예측 시 실제 ACK 결과를 입력하지 않는다. 제어 정책이 관측된 ACK를 필요로 하는 replay 시험과 발생률 예측 시험을 분리한다.

### 5.3 예측 관측량과 오차 단위

| 관측값 | 예측과 관측의 비교 | 오차 단위 |
|---|---|---|
| CC, module size, pose | $\hat C-C,\ \hat X-X,\ \hat\theta-\theta$ | pp(100을 곱한 대비 분율 차), µm, degree |
| grade | $\hat G-G$, 합격 기준을 양쪽에서 다르게 넘는 건수 | grade point, 건 |
| trigger acquisition failure | 기대 실패 건수와 실제 실패 | 건, pp/trigger |
| first-pass no-read | $\hat N_U=\sum_iq_{U,i}$와 $N_U$; 분율 차 | 건, pp/획득 기대 품목-시도 |
| wrong-decode | 비공백 시도 중 실제 마크와 불일치 | 건, ppm 또는 pp/decoded |
| 시스템 결과 실패 | usable result 미수신 | 건, pp/계획된 기대 시도 |
| wrong physical placement | 의도한 포켓과 실제의 불일치 | 건, pp/감사 명령 |
| wrong observation assignment | 유효하게 배정했으나 실제 슬롯이 아님 | 건, pp/배정 관측 |
| map mismatch 및 coverage | $D_{map}, D_{plan}, C_{obs}$ | 슬롯 건수, pp |
| 정확한 tray reconciliation | 독립 감사 슬롯 전체의 일치/불일치, 승인/hold | tray 건수와 confusion counts |
| 처리시간 | 실제 사건 elapsed time, tray 완료시간 | s, MAE |
| escape | 독립 출하 감사의 실제 잘못된 identity | 건, ppm/출하 품목 |

분율 오차는 예측과 실측의 동일 분모로 계산한다. 특정 예측의 분모가 조건부로만 정의되어 있으면 대응하는 관측 집합에서 검증하고 end-to-end 지표도 별도로 보고한다. $q_U$의 모델 확률 자체와 한번의 난수 샘플을 비교하기보다 예측 평균·예측구간과 실측을 비교한다.

### 5.4 합격 허용치를 결과 보기 전에 고정하는 절차

1. 제품/고객과 합의한 최소 grade, ID 허용 기준, 잘못된 출하의 위험, 허용된 rework 용량을 먼저 정한다. 대상 공장의 실제 기준값은 **not found**. GS1의 인접 응용 1.5 등급이나 vendor 사양을 그대로 복사하지 않는다.
2. 시간당 재판독 여유가 $B_U$건, 평가 기간의 계획된 시도수가 $N$이고 운영상 허용할 모델 오차에 대한 재작업 여유를 별도로 할당했다면, 그 할당량을 $B_{err}$건으로 두고 $\delta_U=100 B_{err}/N$ pp로 사전 설정할 수 있다. 이는 설계식이며 실제 $B_U,B_{err}$는 현장 협의값이다. 같은 방식으로 map 감사·보류 비용에 맞춘 $\delta_A$ pp와 $\delta_t$ s를 정한다. 단순 계산 예: $N=1000$, $B_{err}=5$를 선택했다면 $\delta_U=0.5$ pp. **예시일 뿐 승인된 규격 아님.**
3. 계측 불확도가 있으면 위험 기반 decision rule을 미리 지정한다. 보수적 연속량 판정 예: $|\hat y-y|+U_e\le\delta_y$. $\delta_y,U_e$는 같은 단위, $U_e$는 비교 오차의 합의된 확대 불확도이다. 구간이 경계를 가로지르면 inconclusive, 명백한 이탈은 fail로 한다. 근거: ILAC G8 https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; JCGM 106 https://doi.org/10.59161/JCGM106-2012 ; VDA 5 백서 https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf .
4. rare error는 0건 관측이라도 상한을 보고한다. 독립 동일 확률을 가정한 $N$개 기회에서 0건 관측 시 단측 $1-\alpha$ 상한 $1-\alpha^{1/N}$이다. 같은 트레이에 공통 failure가 있으면 품목 수를 독립 tray 수 대신 쓰지 않는다. 트레이/lot 집단 단위의 예측 차 신뢰구간을 설계하고 사전 $\pm\delta$ 범위 안에 전체가 들어오는지 확인한다. 계산 근거: 정확 이항 신뢰구간 https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm . 독립 단위와 실제 표본 수는 현장 자료가 없어서 미정이다.
5. 결정론적 ID 보존·멱등성·금지된 출하 조건은 허용오차 0건의 구조적 계약으로 별도 시험한다. 실제 확률 상한과 혼동하지 않는다. 사후 결과에 따라 허용치를 조정하면 새 validation revision으로 기록하고 같은 집합을 새 홀드아웃으로 부르지 않는다.

이 계약은 아직 실행하지 않았다. 실제 공장 holdout prediction error, 독립 계측 불확도, 최종 합격 여부는 모두 **not found**.

## 6. 실무와 일반 연구의 간극: 엔진에 무엇을 추가할지

선행 보고서의 확률 모형을 폐기할 이유는 없으나, 모델이 실제 생산 사건의 손실을 설명하려면 해당 확률의 분모와 관측시점을 위처럼 나눠야 한다. 다음은 이번 문서에서만 추가 제안하는 어댑터 계약이다.

| 추가 모듈 | 상태 및 사건 필드(제안) | 연결 |
|---|---|---|
| ProductIdentityProfile | namespace, parserRev, lotSerialScope, originalPayload, requiredFields | Infineon 제품별 payload; BOM/genealogy 연결 |
| ReaderTransportState | station, triggerId, resultId, epoch, acquisitionStatus, readStatus, bufferStatus, ACK, eventTime | PLC 프로토콜; 광학 no-read와 분리 |
| MultiCodeObservation | expectedCount, observedCode, imageCenter, transformedCenter, matchStatus, partialAllowed, unknownSlots | 부분 판독 및 좌표 배정 |
| TrayFixture | layoutRev, originConvention, tabReference, fiducial, pose, slotCenter, markOffset, seatingObservation | JEITA 도면 및 실제 교정 |
| MoveAndMapTransaction | physicalEventId, plannedFrom/To, actualFrom/To(truth), recordCommit, revision, retryKey | 상태 보존, 멱등성, event replay |
| ReleaseEvidence | truthAuditRef, coverage, planMismatch, bookMismatch, unresolved, discrepancyDisposition, gradeRuleRev | 출하 보류/허용 근거 |

제안하는 실행 흐름:

~~~text
on acquire_trigger:
  reserve epoch/trigger id; check readiness and expected tray/map revision
on reader_result:
  log acquisition, optical outcome, raw payload and code-center observations
  correlate result id, epoch and trigger id; stale/overflow/timeout are transport events
  do not change physical identity or occupancy
on associate:
  check product parser + tray transform + mark offset + unique slot gate
  maintain UNKNOWN for missing results; keep partial results independent
  reject duplicate/ambiguous assignments; never zip a partial sorted list to all slots
on transfer:
  apply actual physical movement once; record seating and outcome separately
  commit map transaction only under allowed revision and idempotency key
on reconcile:
  compare planned map, actual independent audit and book map separately
  do not infer empty from no-read or successful movement from ACK
  quarantine unresolved identity, pose or occupancy; record corrections and release
on snapshot:
  persist poses, map revision, in-flight trigger/result/ack, pending events and RNG
~~~

조건부 빈도표 기반 모델을 첫 단계로 채택한다. 필요한 경우 기존 보고서의 logistic 광학 모델로 확장하되 계수 없이 수치 모델이 완성되었다고 표시하지 않는다. 독립 측정·검증된 계수와 적용 영역이 없으면 parameter status=unvalidated, OOD=unknown/outside로 기록한다. 실제 계수와 구분된 synthetic fault injection 모드는 AMS의 상태 구분 및 레버 실험에만 활용한다.

| AMS 증상 | 우선 구별할 원인 | 레버의 의미 |
|---|---|---|
| 낮은 grade와 광학 no-read 증가 | 마커 소재·레시피·조명·focus | 마킹 또는 판독 조건 |
| grade 정상인데 acquisition/ACK 실패 증가 | trigger 초과·buffer 초과·통신 지연 | 통신/처리 부하 및 설정 |
| 일괄 판독에서 일부 성공 후 대량 슬롯 mismatch | partial result 처리 또는 pose 오류 | 좌표 배정 gate, 트레이 정렬, 결과 상관키 |
| ID 판독 성공인데 실제 위치가 계획과 불일치 | 이송·안착·handler recipe | 실제 이송/픽업/안착 검사 |
| 실물 맵 정상인데 장부 mismatch | commit/retry/map revision | 기록·대조 레버 |

이 표는 원인 분리 가설이다. AMS의 실제 진단·해결률을 입증하지 않는다. 출처: Cohu https://www.cohu.com/mh-3300-strip-laser-mark-handler-20230912/ ; Cognex https://docs.cognex.com/dmst_2330/web/EN/Industrial_Protocols_Manual/Content/Topics/PDF/DIPM/ObjectModelPROFINET.htm?TocPath=Industrial+Network+Protocols%7CPROFINET+Protocol%7C_____2 ; KEYENCE https://www.keyence.com.sg/solutions/case-studies/sg_inventit_xg-x.jsp ; Infineon https://documentation.infineon.com/atv-high-power/docs/gjm1752292322331 .

## 7. 확립/실무/미확립을 구별한 최종 판단 및 조사 한계

**확립:** ISO 규격이 심벌/품질/검증기 적합성을 구별한다. JEITA 공개 구판에서 제품별 트레이 배열·명목 치수 및 공차를 확인할 수 있다. SEMI E200의 물리 인터페이스와 E142 맵 교환은 별개이다. GS1의 응용별 표는 응용별 요구를 보여 준다. 출처: https://www.iso.org/standard/87123.html ; https://www.iso.org/standard/82440.html ; https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf ; https://store-us.semi.org/products/e20000-semi-e200-specification-for-large-jedec%E2%84%A2-tray-stack-load-port ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; https://ref.gs1.org/standards/genspecs/ .

**실무:** 제품별 ID 발행 범위, 트레이 라벨과 개별 모듈 ID, 부분 판독 및 PLC 결과 상태, 이송 전후의 안착 검사, 별도 grade 검증기 및 measurement-system evaluation은 문서와 사례로 확인했다. 출처: https://community.infineon.com/t5/Knowledge-Base-Articles/PSOC-4-HV-How-to-read-the-Data-Matrix-Code-Marking/ta-p/1188051 ; https://documentation.infineon.com/atv-high-power/docs/gjm1752292322331 ; https://docs.cognex.com/dmst_625/web/EN/DMST_QANDA/Content/Topics/idp10153992720.htm?TocPath=Code+Details%7C_____45 ; https://docs.cognex.com/dmst_2330/web/EN/Industrial_Protocols_Manual/Content/Topics/PDF/DIPM/ObjectModelPROFINET.htm?TocPath=Industrial+Network+Protocols%7CPROFINET+Protocol%7C_____2 ; https://www.keyence.com.sg/solutions/case-studies/sg_inventit_xg-x.jsp ; https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf .

**미확립/논쟁:** grade를 판독률로 직접 환산하는 보편 계수, 카메라 각도 사양에서 유도한 확률 보증, 트레이 외형 공차에서 유도한 이동 오차분포, 안착 검출률을 오배정률로 바꾸는 주장, vendor의 0 PPM을 확률 0으로 사용하는 주장은 필요한 독립 근거가 없다. 해당 공정의 실제 불확도·계수·paired audit와 held-out validation 결과는 **not found**. 위 장비 문서의 공개 사양과 사례는 이런 일반화의 근거가 아니다.

**조사 한계:** 일부 유료 표준은 공개 초록 및 공개 설명 범위만 확인했다. PDF를 분석할 때 화면 조회를 시도했으며 JEITA 일부 도해 및 치수표, VDA 백서 일부 화면은 확인했지만 여러 제품 자료·가이드·등급 화면 및 일부 JEITA 표의 화면 조회가 실패하여 텍스트 추출에 의존했다. KEYENCE 사례는 직접 재열람 제약으로 검색 인덱스의 본문 서술을 확인했다. 공개 예제 XML/JSON-LD와 vendor verifier 화면은 실험 재실행·독립 교정을 수행하지 않았다. 독립 양산 원기록이 없어 확률 모델을 보정하거나 실제 holdout 정확도를 평가하지 못했다. 기기·제품의 선정, 가상의 검증 이력, 오차 계약 및 초기 상태 전이 구조는 연구자 선택이며 사용자 승인이나 제품 spec이 아니다.

**최종 판정:** 공정 독립 엔진의 상태·단위·이벤트·계측 계약 및 구조적 검증에는 채택할 수 있다. 수치적 공정 정확도의 독립 검증은 보류한다. 기존 일반 보고서의 결론과 상충하기보다는 실제 장비 운영의 실패 경로를 추가한 것이다.

## 8. 이 관점이 우리 사례에 바꾸는 것 → 근거 URL

| 권고 | 바뀌는 구현/판정 | 근거 URL |
|---|---|---|
| R1 제품별 ID 범위 고정 | lot+serial 등 namespace parser 및 tray/item ID 분리 | https://community.infineon.com/t5/Knowledge-Base-Articles/PSOC-4-HV-How-to-read-the-Data-Matrix-Code-Marking/ta-p/1188051 ; https://documentation.infineon.com/atv-high-power/docs/gjm1752292322331 |
| R2 광학 품질과 생산 판독 구별 | grade·CC·MR 원척도, 판본·조명·교정 ID를 보존 | https://www.iso.org/standard/87123.html ; https://assets.omron.eu/downloads/latest/manual/en/q341_barcode_verifier_technical_manual_en.pdf?v=1 ; https://docs.cognex.com/dmst_616SR1/EN/DM8072_Verifier_Reference_Manual.pdf |
| R3 통신 실패 분리 | trigger/result/ACK 상관, overflow, timeout, stale를 optical U와 별도 계측 | https://docs.cognex.com/dmst_2330/web/EN/Industrial_Protocols_Manual/Content/Topics/PDF/DIPM/ObjectModelPROFINET.htm?TocPath=Industrial+Network+Protocols%7CPROFINET+Protocol%7C_____2 ; https://docs.cognex.com/dmst_2430/web/EN/Industrial_Protocols_Manual/Content/Topics/PDF/DMCAP/objectModel.htm?TocPath=Industrial+Network+Protocols%7CEtherNet%2FIP%7C_____1 |
| R4 부분 판독 위치 배정 | missing=UNKNOWN, 좌표와 유일 gate 필요, 문자열 zip 금지 | https://docs.cognex.com/dmst_625/web/EN/DMST_QANDA/Content/Topics/idp10153992720.htm?TocPath=Code+Details%7C_____45 ; https://www.keyence.com/solutions/application-selecting/?case_id=1323 |
| R5 실제 포켓·원점·pose 독립 측정 | 제품별 layoutRev, tab 기준, fiducial, 안착 상태 및 공차 출처 기록 | https://home.jeita.or.jp/tsc/std-pdf/ED-7614.pdf ; https://home.jeita.or.jp/tsc/std-pdf/EDR-7602.pdf ; https://store-us.semi.org/products/e20000-semi-e200-specification-for-large-jedec%E2%84%A2-tray-stack-load-port |
| R6 장비 사양을 조건부 입력으로 | FOV/모듈 해상도/각도/처리시간의 적용 범위를 장비별 등록, 확률계수로 대입 금지 | https://www.keyence.com/products/barcode/barcode-readers/sr-5000/specs/ ; https://assets.omron.com/m/208b27269b6ebdeb/original/MicroHAWK-V320-F-V330-F-V420-F-V430-F-Barcode-Reader-User-s-Manual.pdf ; https://www.cohu.com/mh-3300-strip-laser-mark-handler-20230912/ |
| R7 안착과 신원 불량 분리 | 물리 위치·안착 검사·ID 판독·장부 commit의 서로 다른 관측 및 비용 | https://www.keyence.com.sg/solutions/case-studies/sg_inventit_xg-x.jsp ; https://www.cohu.com/mh-3300-strip-laser-mark-handler-20230912/ |
| R8 계획/실물/장부/관측 맵 분리 | E142형 포켓 관계와 컨테이너 membership 이벤트 구별, 정정·보류·멱등성 | https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/epcis/AggregationEvent |
| R9 사전 계측 및 판정 계약 | attribute agreement, uncertainty, guard band, 집단 단위 홀드아웃 | https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf ; https://www.aiag.org/training-and-resources/elearning/details/ELMS ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |
| R10 독립 실제 데이터 전 수치 검증 보류 | 공개 grade·트레이 도면·사례는 인터페이스 fixture/설계 근거만; paired reconciliation 및 계수는 not found | https://assets.omron.eu/downloads/latest/manual/en/q341_barcode_verifier_technical_manual_en.pdf?v=1 ; https://documentation.infineon.com/atv-high-power/docs/gjm1752292322331 ; https://www.keyence.com.sg/solutions/case-studies/sg_inventit_xg-x.jsp |
