---
id: C104-webgpt-practice
question_id: C104
domain: environment-energy
source: webgpt-practice
title: 청정실 평균값을 국소 온습도 대신 쓸 수 있는 조건
origin: platform_all/factory_automation_mvp_web/claude/jena-laya-integration-20261010.md — 같은 시점의 실제 국소 관측만 공정에 연결
---
# C104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C104 · 클린룸 온습도 관측의 공간 대표성: 현장 적격성, 장비 인수 조건, 운영 계측

- 조사일: 2026-11-29
- 대상: TAKT 제조 시뮬레이터의 장비별 환경 노출, AMS의 환경 이상 탐지, 공통 물리 엔진의 국소 공기 및 공유 시설 서비스 모델.
- 시각: 현장 실무·표준·벤더. Deep Research 미사용.
- 결론: **방 센서의 장비 대리 사용은 인수시험으로 입증할 범위 제한적 가설이다. 중요 장비에는 독립적인 작업점 측정을 우선하고, 방-장비-장비 내부-시설 공급 경계를 분리해야 한다. 실가동 반도체 공장의 완전 공개 동시 참조 데이터는 not found.**

## 1. 기존 조사와 차별점, 결론

기존 일반 조사 [C104/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C104/webgpt.md)를 GitHub에서 직접 읽었다. 해당 보고서의 ISO 14644-3 시험, 열·수분 수지, Lin 등의 실규모 연구, 준공 시 분포 실측, 센서 시간상수, 일반 실내 공개 데이터, 동적 소구역 모델의 합성 시험을 재조사하는 대신, 이번에는 **구매자-공급자 계약, 실제 시설 공개 사양, 노광 장비의 자체 미세환경, 설치된 센서의 프로브 열전도, 적격성 매핑, 경보 지연, 유틸리티 계량 및 인수판정**을 중심으로 조사하였다. 필요한 연결을 위해 기존 표준과 기본 물리식은 제한적으로 재사용한다.

현장에 적용할 핵심 판단은 다음과 같다.

1. [확립: 규범의 적용 범위] 청정실 성능 시험과 생산 장비의 개별 환경 조건은 다른 계약이다. ISO 14644-4는 요구사항에서 설계·시공·시운전까지의 절차를 다루고, ISO 14644-5:2025는 운영 관리 프로그램을 다루지만 개별 산업의 장비·공정·제품 요구사항을 규정하지 않는다. SEMI E6의 설치 문서와 장비 제작사 매뉴얼이 이를 보완할 근거다. https://www.iso.org/standard/14644-4 ; https://www.iso.org/standard/88599.html ; https://store-us.semi.org/products/e00600-semi-e6-guide-for-semiconductor-equipment-installation-documentation
2. [확립: 특정 장비의 제작사 계약] Heidelberg MLA 150 매뉴얼은 장비 환경 챔버의 실제 온도와 목표 온도 차이 및 클린룸 온도와 챔버 온도의 차이에 서로 다른 허용조건을 제시한다. 즉 방과 장비를 동일 상태 변수로 두면 실제 장비 규격의 구분을 표현할 수 없다. https://www.bu.edu/photonics/files/2024/02/User_manual-MLA-150-01613.pdf
3. [관행] 중요 작업점과 위험 위치를 임시 로거로 다점 매핑하고, 그 결과로 상시 모니터의 위치를 정하며, 독립 기준계의 교정 상태를 시험 전후에 확인한다. 이 방법은 제약 저장·환경 챔버의 가이드에 명시적으로 나타난다. 반도체에 방법을 전이할 수 있으나 숫자나 GMP 의무를 전이하지 않는다. https://www.who.int/publications/m/item/Annex-9-g-trs-961 ; https://www.vaisala.com/en/application-note/5-frequently-asked-questions-about-temperature-and-humidity-validationmapping
4. [관행] 제조 현장은 공간의 온습도 제어뿐 아니라 장비의 냉각수, 배기, 환경제어기(ECU)의 서비스 성능을 구별한다. SEMI S23은 상태별 유틸리티 소비 및 등가 에너지 보고를 다룬다. 장비 열발생과 시설 전력 사이에는 계측할 경계가 존재한다. https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://www.semi.org/en/standards-watch-2021Dec/revisions-to-semi-s23-published
5. [제안] 방 센서 직접 사용, 방 센서 정적 보정, 국소 상시 센서 및 동적 물리 추정의 정확성과 경보 품질을 같은 보류 사건에서 비교한다. 어느 모델도 기준계보다 늦는 알람을 교정 상수 하나로 숨기지 않는다. 허용 편향, 시차 및 미검출은 개별 공정 계약으로 정한다. 경보 지연의 실제 구현 근거: https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-CFF20E9D-9454-4392-9B1D-EE549D04D37C/GUID-77907333-5154-4D2A-A4C9-25B3C857C04D ; 적합성 의사결정 근거: https://www.bipm.org/en/doi/10.59161/JCGM106-2012

### 1.1 조사 방법, 근거 등급 및 전제

검색 범위: ISO/IEC/SEMI 공식 카탈로그, ILAC/JCGM, WHO, 반도체 시설 공개 사양과 운전 공지, 노광·현미경 제작사 매뉴얼, 습도 측정·모니터링 벤더, 현장 계측이 포함된 공장 에너지 사례, 공개 저장소. 검색어 예: semiconductor equipment installation documentation E6 E76; lithography environmental chamber cleanroom temperature difference; semiconductor ECU temperature humidity control; cleanroom facility temperature humidity historical data; cleanroom probe thermal conduction; mapping temperature storage height; alarm delay; SEMI S23 measured fab energy conversion factor.

- [확립] 공식 표준의 확인 가능한 적용 범위, 물리적 관계, 특정 제품 문서의 명시된 요구조건. 제품의 규격 자체가 독립 실측 성능 보증이라는 뜻은 아니다.
- [관행] 시설 관리 사양, 업계 가이드, 장비 공급자 사례, 검교정·인수·매핑 방식.
- [사례] 특정 시설 또는 제품의 공개 실측·시험 보고. 표본 수, 운전 상태와 계측 조건의 범위 안에서만 사용한다. 벤더의 자기보고는 독립 입증보다 낮은 증거 등급이다.
- [제안] 시뮬레이터의 구현·시험·데이터 계약, 본 보고서에서 직접 설계한 수식 및 합성 예.
- [불확실/논쟁적] 한 시설의 값이 다른 시설·공정에 전이된다는 주장, 단순 평균으로 작업점 적합성을 보증한다는 주장, 벤더 절감·수율 효과의 인과 해석.
- not found: 이번 공개 자료 검색으로 검증 가능한 형태를 찾지 못했다는 뜻이다. 비공개 인수 기록의 존재 여부는 알 수 없다.

전제는 대기압 부근, 비응축 공기 및 반도체 제조 장비의 외부와 국소 공기이다. 진공 챔버 내부, 제품의 표면온도·수분 함량, 건조 질소·CDA의 압력 이슬점은 다른 측정량이다. 작업점 허용범위·허용 위험·실제 제조 틱은 장비 및 공정 소유자가 결정하며 본 요청에서 수치가 주어지지 않았다. 아래 시뮬레이터 시험의 모든 구체적인 한계값은 예시임을 명시한다.

표준의 유료 전문은 구매하지 않았다. 공식 요약과 공개 문서에 근거한 범위만 진술한다. WHO 매핑 원문 PDF의 위치·높이 그림 및 조항은 페이지 이미지로도 확인하였다. Heidelberg 공개 PDF의 관련 절 및 텍스트는 열람했으나 페이지 이미지 조회는 캐시 오류였다. 벤더 사례의 원시 측정 파일·교정 성적서에 접근하지 못했다. 새로 찾은 공개 현장 자료는 수치·그래프·절차 자료이지 완전한 장비 작업점 시간열이 아니다.

## 2. (a) 의사결정 정의: 시설 정상과 공정 가동 허가를 분리

### 2.1 현장 질문을 네 가지로 바꾼다

| 계약/결정 | 직접 관측할 양 | 관측 단위 | 근거 및 적용 |
|---|---|---|---|
| 방 또는 bay의 공조 성능 인수 | 실제 T, RH의 공간 및 시간 분포; 공조 제어 센서 | room/bay × xyz × 운전 상태 × 시험 기간 | ISO 14644-4, https://www.iso.org/standard/14644-4 |
| 장비 설치 인수 및 공정 가동 허가 | 장비 흡입·작업점·내부 환경의 T/RH, 목표값과 실제값, 안정화 여부 | tool × port/point × recipe/state × 시각 | SEMI E6, https://store-us.semi.org/products/e00600-semi-e6-guide-for-semiconductor-equipment-installation-documentation ; Heidelberg, https://www.bu.edu/photonics/files/2024/02/User_manual-MLA-150-01613.pdf |
| 생산 중 환경 이상 감시 | 실제 국소값, 경보 시작/해제, 통신·교정 상태 | location × variable × timestamp × alarm event | Vaisala viewLinc 5.2, https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-F8A8E22D-9FAC-4A0C-AA9B-CE70EA6543C0 |
| 공유 유틸리티 성능·비용 | 전력, 냉각수 유량·온도차, 급기·배기 서비스, 가동 모드 | equipment connection × facility meter × 기간 | SEMI S23, https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |

표는 표준의 데이터 스키마가 아니라 C104용 계약을 설계한 것이다. 같은 물리 공간에서도 요구되는 측정량과 허용조건이 다를 수 있으므로 센서에 "클린룸 정상"이라는 하나의 참/거짓을 부여하지 않는다.

### 2.2 작업점과 제어점의 차이

[제안] 기준 룸 센서 r, 장비 흡입구 a, 공정 작업점 p, 장비 내부 미세환경 m, 외부 시설 공급 경계 u를 구별한다. X는 T [°C] 또는 H [상대습도 %RH]로 둔다.

$$e_{r,p}(t)=y_r(t)-X^{ref}_p(t),\qquad e_{model,p}(t)=\widehat X_p(t)-X^{ref}_p(t).$$

y_r: 운영 방 센서 표시값; X_ref,p: 장비 작업점에 임시 설치한 독립 교정 기준계의 동시 관측값; X_hat,p: 가동 시점에 이용 가능한 데이터로 산출한 작업점 추정값. 온도 차이는 K, RH 차이는 percentage point(pp)로 표시한다. 기준계의 불확도를 따로 기록한다. 시험 범위는 특정 레시피·장비·좌표·설치 버전이다. 위 식은 C104의 판정 정의이다. 현장 장비 요구사항의 구별 근거: https://www.bu.edu/photonics/files/2024/02/User_manual-MLA-150-01613.pdf

실제 공정 가동 여부는 점 측정만이 아니라 제한 조건의 논리곱일 수 있다.

$$Ready_p(t)=Valid_p(t)\land[L_T\le\widehat T_p(t)\le U_T]\land[L_H\le\widehat H_p(t)\le U_H]\land Stable_p(t)\land ServiceOK_p(t).$$

L,U: 해당 장비 계약의 하·상한; Valid: 관측 유효성과 대표성 검증 범위; Stable: 별도의 온도 안정화/변화율 조건; ServiceOK: 냉각·공조 등 필요한 공급 조건. 단, 가동 허용의 안전 관련 실제 제어는 장비의 승인 절차 및 안전 인터록을 우선한다. 이 식은 물리·AMS 모형의 판정이며 실제 설비 인터록 구현 지시가 아니다.

### 2.3 장비 운전 정보와 시각

[제안] 의사결정 시각 t에 다음을 알 수 있다고 가정한다. 아직 수신되지 않은 값 및 시험용 참조 데이터는 운영 모델에 넣지 않는다.

| 정보 | 단위 및 구분 | 운영 시점 이용 |
|---|---|---|
| BMS 룸 및 급기 센서 | °C, %RH, 공급 유량 m³/s | 최신 유효 값, sample_time과 receive_time을 구별 |
| 장비 환경 제어기 | 온도 설정값/실제값, RH 또는 이슬점, 알람 | 읽을 수 있는 태그만 |
| 장비 활동 상태 | off, standby, process, startup, recovery 등 로컬 상태; 상태 시작·종료 [s] | 장비 이벤트에서 수신 |
| 전력 및 시설 서비스 | kW, L/min 또는 kg/s, °C, m³/h, Pa | 관측·사양·추정을 각각 표시 |
| 설치 문서 | 기준면, xyz [m], 센서 모델·필터, 위치 사진, 교정 날짜·범위 | 버전 관리된 설치 시점 정보 |
| 제품·레시피 환경 한계 | °C, %RH, K/h, K/min, 허용 지연 [s] | 승인된 문서 버전만 |
| 임시 독립 기준계 | 장비 작업점의 실제 T/RH 및 불확도 | 검증 전용, 예측 입력 금지 |

SEMI E10-0422는 기본 설비 상태를 상호 배타적인 6가지로 정의하여 이용률/RAM 측정에 공통 언어를 제공한다. S23은 사용 단계의 process/idle/rest/sleep 모드를 대상으로 한다. 서로 같은 분류가 아니므로 E10 상태와 열·전력 상태를 별도 필드로 유지하고 명시적 매핑을 둔다. 예를 들어 가동 대기 중에도 온도 제어가 유지될 수 있으므로 생산 여부를 열발생 여부로 사용하지 않는다. 출처: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; Heidelberg의 standby 온도 유지 설명 https://www.bu.edu/photonics/files/2024/02/User_manual-MLA-150-01613.pdf

## 3. (b) 표준·현장 가이드: 무엇을 실제로 요구하는가

### 3.1 적용 규범과 경계

| 기관·판·문서 | 확인한 적용 범위 | C104의 사용/제약 | 원문 URL |
|---|---|---|---|
| ISO 14644-4:2022, Design, construction and start-up | 신설·개조 청정실의 요구부터 설계·시공·시운전, 성능 및 에너지 관련 체크리스트 | 설계/시운전 인수 절차의 틀; 작업점 오차의 합격 숫자를 제공한다고 해석하지 않음 | https://www.iso.org/standard/14644-4 |
| ISO 14644-5:2025, Operations | 운영 관리 프로그램, 유지보수·모니터링 및 설비 도입 등 | 운영 모니터링을 유지하는 절차의 근거. 공정·제품·장비별 특정 요구는 범위 외 | https://www.iso.org/standard/88599.html |
| ISO 14644-7:2004 및 개정 DIS(2026) | clean air hoods, gloveboxes, isolators, mini-environments 등 분리 장치 | 국소 분리 환경의 별도 인수; 2026-11-29 조사에서 2판은 개발 중인 초안, 발행 완료로 취급 금지 | https://www.iso.org/standard/83609.html ; https://www.iso.org/committee/54874/x/catalogue/ |
| ISO 14644-16:2019, Energy efficiency | 기존/신설 청정실 및 분리 장치의 에너지 효율 | 절감과 서비스 유지의 동시 검증; 개별 장비의 열부하 추정 정확도 보증 아님 | https://www.iso.org/standard/66331.html |
| SEMI E6-0914, Guide for Semiconductor Equipment Installation Documentation | 장비 및 공급자 지원 설비의 시설 인터페이스, 설치용 데이터시트 | 현재 공식 페이지 표기는 Inactive(사용 가능)로 확인. 장비 설치 요구자료의 서식 근거; 현행 의무 규정이라고 과장하지 않음 | https://store-us.semi.org/products/e00600-semi-e6-guide-for-semiconductor-equipment-installation-documentation |
| SEMI E76-0299 (2013 재승인), 300 mm Process Equipment Points of Connection | 장비 EPOC/시설 UPOC의 위치·일관성, 배기·유체·지원 설비 등 | 공식 표기 Inactive. 300 mm 장비 연결점 설계 참고; 작업면 T/RH 센서 위치 규격은 아님 | https://store-us.semi.org/products/e07600-semi-e76-guide-for-300-mm-process-equipment-points-of-connection-to-facility-services |
| SEMI S23-1021E2, 2021 발행/2023 편집 수정, Guide for Conservation of Energy, Utilities and Materials | 장비 에너지, 유틸리티, 재료의 계측·등가 에너지·개선 목표; process/idle/rest/sleep | 실측 서비스와 소비량을 연결; 공용 에너지 배부의 기준. 현행 전문 수치 미열람 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| SEMI S6-0618, Exhaust Ventilation | 시설 배기에 연결하는 장비 배기의 안전 성능·시험 | 풍량 감소 등의 레버는 안전 성능 유지가 선행; 적정 배기를 온습도만으로 결정 금지 | https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment |
| SEMI E10-0422 | 설비 상태·신뢰성·가용성·이용률 | 상태별 열·습도 지도와 시험 사건 라벨. 2026 개정 활동은 발행 규격과 구분 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/02b3ade5fabf203a88258eaa006f4d18%21OpenDocument |
| ISO/IEC 17025:2017, testing and calibration laboratories | 시험·교정 기관의 역량·공정성·일관성 | 기준계의 실제 인정 범위 및 교정 결과 확인; 인증서 존재만으로 공간 대표성은 보증되지 않음 | https://www.iso.org/standard/17025 |
| ILAC G8:09/2019 및 JCGM 106:2012 | 측정불확도를 고려한 규격 적합성 판정과 위험 | 합격판정과 경보를 분리, guard band 선택을 기록 | https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| IEC 60068-3-6:2018 | 시료를 넣지 않은 온습도 시험 챔버 성능 확인 | 독립 챔버 시험·기기 확인의 유추 근거. 실제 제품 및 가동 장비 부하 시험을 대체하지 않음 | https://webstore.iec.ch/en/publication/29226 |
| ASTM E337, psychrometer | 건구/습구 온도로 대기 습도 측정 | 다른 측정 원리의 참조 방법 후보; 작업점 국소 RH 조건을 만족하는지 별도 검토 | https://store.astm.org/standards/e337 |

ISO 14644-3:2019의 온도/습도 시험은 기존 조사에 상세하므로 반복하지 않는다. 단 ISO 14644-3의 공간 시험과 공정 위치 검증은 별개로 유지한다. https://www.iso.org/standard/14644-3 . 모든 제조 장비의 설치 높이, 방-작업점 허용 편향 및 알람 지연을 직접 지정하는 공통 SEMI·IEC·ASTM·VDA·VDI·SAE 규정: **not found**. 이들 문서의 유료 전문에 해당 요건이 없다는 단정은 하지 않는다.

### 3.2 현장 인수 문서 구조(제안)

시설 사양, 장비 사양, 교정/배치/매핑 성적서, 운영 이력 및 변경 후 재검증은 서로 다른 문서로 저장한다. SEMI E6/E76의 시설 연결 문서화, ISO 14644-4의 시운전 및 Part 5의 운영 모니터링을 C104에 옮긴 구조이다. https://store-us.semi.org/products/e00600-semi-e6-guide-for-semiconductor-equipment-installation-documentation ; https://store-us.semi.org/products/e07600-semi-e76-guide-for-300-mm-process-equipment-points-of-connection-to-facility-services ; https://www.iso.org/standard/14644-4 ; https://www.iso.org/standard/88599.html

| 단계 | 담당·증거 | 시뮬레이터에 남길 값 |
|---|---|---|
| 요구정의/설계 | 공정 소유자 및 공급자의 설치·환경 조건 | location role, target, tolerance, stability window, mode |
| 설치 확인 | 장비·시설 도면, 실제 포트, 센서 설치·교정 기록 | 좌표·높이 기준·probe/port ID, 교정 성적서 |
| 무부하/정상부하 시험 | 시운전·독립 로거 매핑, 공조 상태 | 공간 분포, 동시 기준계, 공급 조건 |
| 실제 운영 시험 | 정상 생산·기동·정지·부하 변경 등 | 열원 상태, 센서 지연, 조건별 판정 |
| 운영/변경관리 | BMS/EMS 이력, 장비 유지보수, 변경 기록 | 데이터 품질, 알람, 재검증 요구조건 |

이는 제조업 공통 법적 DQ/IQ/OQ/PQ 절차라고 주장하지 않는다. 제약 환경에서 설치/운전 적격성 매핑을 수행하는 실제 관행을 참고한 프로젝트 설계다. https://www.vaisala.com/en/application-note/5-frequently-asked-questions-about-temperature-and-humidity-validationmapping

### 3.3 매핑 위치, 높이와 위험점

[관행/전이 제한] WHO Expert Committee on Specifications for Pharmaceutical Preparations, Temperature mapping of storage areas, Supplement 8의 공개 PDF는 창고 평면과 기류 장애를 반영한 위험 기반 배치 및 제품 실제 저장 위치의 수직 배열을 제안한다. WHO 웹 카탈로그는 TRS 961 Annex 9(2011) 항목이지만 연결된 PDF는 TRS 992 Annex 5 Supplement 8(2015)로 표시된다. 본 보고서는 PDF 표기를 우선한다. PDF 인쇄 페이지 15–16에서 위치 및 그림을 확인했다. https://www.who.int/publications/m/item/Annex-9-g-trs-961 ; https://cdn.who.int/media/docs/default-source/medicines/norms-and-standards/guidelines/distribution/trs961-annex9-supp8.pdf?download=true&sfvrsn=fb423ff8_2

[관행] Vaisala의 환경 챔버 매핑 가이드는 임시 로거를 균등 배치하되 열손실/공기 이동의 최악점, 개구, 제어 프로브 및 경보 프로브 주변을 포함하고, 외부 환경도 별도 측정하며, 위치별 최솟값·최댓값·평균을 보고하도록 안내한다. https://www.vaisala.com/en/application-note/8-steps-validatingmapping-chamber

[제안] 반도체 공간에 전이할 것은 정해진 창고 거리나 높이가 아니라 다음 절차이다.

- 시설 공급 센서와 상시 룸 센서는 고정 기준점으로 유지한다. 독립 매핑 로거 한 대를 룸 센서에 가능한 공위치시켜 계측 오프셋을 확인한다.
- 장비별 측정 위치는 실제 웨이퍼 취급면, 공기 흡입부, 작업점, 배출 주변, 장비 전자장치 및 히터 인접 공기의 위험점으로 정한다. 프로브를 공정에 설치해도 안전하고 청정도·기류에 영향이 허용되는 위치인지 장비 소유자가 승인해야 한다.
- 수직 위치는 바닥의 기준(raised floor 또는 구조 바닥)을 선언하고 실제 작업면 높이 및 그 상하부를 우선한다. 좌표를 저장하며, 동일 x,y의 여러 z에서 동시 샘플을 취득한다. 동일 높이의 수평 격자만으로 수직 대표성을 증명하지 않는다.
- 매핑을 as-built 또는 at-rest와 정상 생산, high-load, startup/recovery 등으로 분리하고 생산 부하·개구부·기류 변화가 포함된 검증 날짜를 별도로 확보한다. 영구 센서 선택은 매핑 결과에 근거하되 별도 날짜에서 다시 확인한다.
- 룸 센서 위치를 옮겼거나 FFU, 배기, 칸막이, 장비 배치·열원, 설치 프로브/필터가 바뀌면 영향을 받는 범위의 대표성 판정을 재개한다.

전이 근거: WHO 및 Vaisala 매핑 문서(위 URL); 현장 장비 자체 챔버 사례 https://heidelberg-instruments.com/product/mla150/ ; ISO 운영·설치 관리 https://www.iso.org/standard/88599.html . 위의 배치·재검증 규칙은 제안이며, 반도체 공통 센서 밀도/간격/높이의 검증된 숫자는 not found.

같은 x,y에서 높이 z1,z2 [m]의 구배와 위험 위치 편차를 다음처럼 계산한다.

$$g_{X,z}(t)=\frac{X_2(t)-X_1(t)}{z_2-z_1},\qquad R_X(t)=\max_{p\in P}X_p(t)-\min_{p\in P}X_p(t).$$

P: 미리 등록된 매핑 점 집합; g의 단위는 K/m 또는 pp/m, R은 K 또는 pp. R은 관측한 점 사이 범위이지 미관측 위치까지 보장하는 상한이 아니다. 추가 작업점과 열원 주변을 보류해 이를 검증한다. 이 식은 위 매핑 절차를 수량화한 정의이다.

### 3.4 프로브 온도와 공기 온도를 구분한다

[확립: 계측 원리/제작사 설치 조건] Vaisala HMM170 가이드는 20°C, 포화에 가까운 100%RH에서 프로브와 환경 사이의 온도차 ±1°C가 약 ±6 pp 습도오차를 일으킬 수 있음을 설명한다. HM70 설명의 90%RH 사례는 약 ±5.4 pp이다. 이 숫자는 공간의 온도 구배가 아닌 프로브와 측정 환경의 온도 불일치에 따른 계측오차다. 벽/케이블을 통한 열전도 문제를 줄이기 위해 프로브 전체와 케이블 일부를 측정 환경에 두는 설치 방식이 제안된다. HMT120/TMT120의 벽 설치 가이드 역시 프로브 전체를 측정 환경에 두는 방법을 권한다. https://docs.vaisala.com/r/M212260EN-D/en-US/GUID-2E897297-4E95-428D-B9E3-382A31AF7685/GUID-9669B101-33E9-4074-8E76-8F2AEB76FCEB ; https://docs.vaisala.com/r/M210297EN-G/en-US/GUID-9D273B5F-99DE-4C66-B8C9-644EED6833B6 ; https://docs.vaisala.com/r/M211244EN-E/en-US/GUID-5E810C37-70A8-4E15-9ABE-DAB2B2AB7D1F

[유도] 수증기 부분압이 같고 결로 및 센서 고유 오차가 없다는 근사에서

$$RH_a=100\,p_v/p_{ws}(T_a),\qquad RH_{probe}=RH_a\frac{p_{ws}(T_a)}{p_{ws}(T_{probe})}.$$

$$\Delta RH\approx-RH_a \frac{d\ln p_{ws}}{dT}\,(T_{probe}-T_a).$$

T_a, T_probe: 공기와 프로브의 온도 [°C]; p_v, p_ws: 수증기 부분압과 포화수증기압 [Pa]; RH는 %RH 값, 차이는 pp. ASHRAE의 습공기 정의와 제작사 계측 설명을 조합한 근사식이다. https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx ; 위 HMM170 가이드.

[제안] 설치에 의한 프로브 온도 차이를 모델에 드러내기 위해 다음의 열저항 축약을 고려한다.

$$C_s\dot T_{probe}=hA(T_a-T_{probe})+G_{mount}(T_{mount}-T_{probe})+P_{self}.$$

C_s [J/K]: 프로브 유효 열용량; h [W/(m² K)] 및 A [m²]: 공기와 프로브 열전달계수·면적; G_mount [W/K]: 벽·브래킷·케이블 유효 열전달; T_mount [°C]: 고정부 온도; P_self [W]: 계측기 자체 발열의 유효값. 정상상태에서

$$T_{probe}-T_a=\frac{G_{mount}(T_{mount}-T_a)+P_{self}}{hA+G_{mount}}.$$

이 모델은 제작사가 언급한 열전도 효과를 설명하는 제안이며 HMM170의 실제 내부 구조를 재현하거나 계수가 공개된 것이 아니다. C_s, hA, G_mount, P_self의 장비별 독립 계측값: not found. 과도응답·복사 영향이 크거나 결로 상태인 경우 단순 근사를 중단한다. 근거: https://www.vaisala.com/en/application-note/humidity-measurement-test-chambers-questions-and-answers ; https://docs.vaisala.com/r/M212260EN-D/en-US/GUID-2E897297-4E95-428D-B9E3-382A31AF7685/GUID-9669B101-33E9-4074-8E76-8F2AEB76FCEB

설치가 바뀌었을 때 현장 공간 편향을 다시 학습하기 전에 같은 공기의 독립 기준계와 비교하여 계측 자체 오차를 분리한다. 센서의 카탈로그 정밀도는 실장된 대표성 정확도의 대체값이 아니다.

### 3.5 동특성·시계·알람의 구분

[제안] 계측 응답시간과 제어 판단을 세 가지 다른 시간으로 저장한다.

$$\tau_s\dot y_f=X-y_f,\qquad y_k=y_f(t_k)+b+\epsilon_k.$$

τ_s [s]: 실장 상태에서 독립 시험으로 식별할 센서 시간상수; y_f: 센서 내부 지연 상태; b: 정적 계측 오프셋; ε: 잡음; X: 실제 공기 값. 1차 모델은 기존 보고서의 최소 모델을 유지한 것이며 실제 장비 응답은 별도 확인한다. https://www.iso.org/standard/78238.html ; https://docs.vaisala.com/r/M212260EN-D/en-US/GUID-2E897297-4E95-428D-B9E3-382A31AF7685/GUID-9669B101-33E9-4074-8E76-8F2AEB76FCEB

$$d_{total}=t_{notified}-t^{ref}_{cross}=(t_{sample,cross}-t^{ref}_{cross})+(t_{received,cross}-t_{sample,cross})+(t_{alarm}-t_{received,cross})+(t_{notified}-t_{alarm}).$$

각 항은 s. 첫 항에는 물리 위치차, 센서 응답 및 샘플링이 포함되며, 나머지는 전송, 지속 조건/경보 판단, 알림 전달이다. 일부 시스템은 뒤늦게 받은 기록으로 과거 사건의 경보를 재평가하므로 운영 시각과 사후 기록은 별도로 둔다. Vaisala viewLinc의 임계값 경보 설정은 지속시간 지연, 잠정 경보 및 수신 지연을 실제 소프트웨어 기능으로 다룬다. https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-CFF20E9D-9454-4392-9B1D-EE549D04D37C?contentId=~dSoTqXR4R7DJGaJkeZcAA ; https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-CFF20E9D-9454-4392-9B1D-EE549D04D37C/GUID-77907333-5154-4D2A-A4C9-25B3C857C04D

실무용 변화율 정의의 예: viewLinc 5.2는 변화량을 1분 기준으로 정규화한다.

$$v_k=60\frac{y_k-y_{k-1}}{t_k-t_{k-1}}\quad [K/min\ \text{or}\ pp/min].$$

t_k는 s이고 유효한 서로 다른 샘플의 시각이다. 1분 정규화된 차분과 1분 전체의 실제 평균 변화가 동일한 것은 아니다. 같은 문서는 변화율 경보에 지속 지연을 결합하면 중요한 변화가 사라질 수 있다고 주의한다. https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-CFF20E9D-9454-4392-9B1D-EE549D04D37C?contentId=~dSoTqXR4R7DJGaJkeZcAA

제안: 샘플링 주기, 센서 변환 주기, 데이터 수신/서버 갱신 주기, 경보 지속조건, 경보 통지 지연을 따로 시험한다. 실제 클린룸의 모든 장비에 적용되는 권장 주기, 경보 지연, 실장 응답시간 범위: not found. 시뮬레이터의 시간 스텝을 그대로 센서 샘플링 주기로 강제하지 않는다.

### 3.6 불확도와 guard band

[확립: 적합성 계측 지침] ISO/IEC 17025의 적합성 진술과 관련하여 ILAC G8은 고객과 판정 규칙을 명시하는 접근을 제공하며 JCGM 106은 측정불확도와 오판 위험을 고려한 적합성 평가를 다룬다. https://www.iso.org/standard/17025 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

[제안] 공정 한계 [L,U]와 검증된 추정값 x 및 그 포함 구간 [x-u_e,x+u_e]를 사용하는 보수적 3상태 판정의 예:

$$\text{certain-pass if }L\le x-u_e\ \land\ x+u_e\le U.$$
$$\text{certain-out if }x-u_e>U\ \lor\ x+u_e<L.$$

나머지는 uncertain으로 분류한다. u_e는 명시한 포함 확률 또는 보수적 오차 한계의 반폭 [K 또는 pp]이다. 단순히 센서의 최대 정밀도에 공간 편차를 더한 것을 통계적 신뢰구간으로 부르지 않는다. 미검증 공간 모델의 u_e를 0으로 놓지 않는다. 이 예는 특정 확률의 false accept를 자동 보장하지 않으며 제품별 수용 위험과 불확도 모델이 필요하다. guard band g를 설정한다면 수용구간 [L+g_L,U-g_U]를 사용하고, 원래 공정 한계와 혼동하지 않는다. g_L,g_U [K 또는 pp]의 선정은 공정 소유자의 사전 계약이다.

실제 경보의 조기 경고/조치 한계와 장비 수용 시험의 적합 판정은 별도의 결과이다. uncertain을 normal로 숨기면 안 되며, 모든 uncertain을 공정 불량으로 판정하는 것도 안 된다.

## 4. (c) 현장 사양 및 보고 수치: 시설별, 장비별, 계측기별 차이

다음 표는 범위를 한 개의 분포로 합치지 않는다. 목표값과 허용차, 안정도, 속도 한계, 실측 범위, 제작사 사양, 설계 용량은 각각 다른 의미이다. 온도 단위 변환은 T_C=(T_F-32)×5/9, 차이 및 변화율은 ΔT_C=ΔT_F×5/9이다.

### 4.1 실제 연구·제조 시설과 장비 계약 사례

| 기관/장비·연도·문서 | 원문 수치와 종류 | 조건/분모 및 이전 한계 | URL |
|---|---|---|---|
| MIT.nano, 시설 기술 사양(웹, 날짜 미표기) | 청정실 68±2°F = 20±1.11°C; RH 44±5 pp. EM 6–8 suite 70±2°F(21.11±1.11°C), 안정도 0.36°F/h=0.20 K/h, 0.09°F/min=0.05 K/min, RH 40±5 pp | 시설 공개 성능 사양. 특정 점의 실측 편향이나 웨이퍼 온도 아님. EM suite의 숫자를 DUV 기준으로 복사 금지 | https://mitnano.mit.edu/facilities-technical-specs |
| Vanderbilt VINSE, 시설 사양(웹) | 68±2°F(20±1.11°C), RH 44±4 pp. 청정실 전용 make-up air, 중앙 냉각수·CDA·배기 등 제공 | 노광·증착·식각·계측 bay가 있는 연구시설의 공개 제어 사양. 각 장비 작업점의 값은 미공개 | https://www.vanderbilt.edu/vinse/cleanroom/ |
| University of Waterloo QNFCF, Main cleanroom(웹) | 일반 공간 온도 제어 1°C 이내, RH 3%RH 이내, e-beam lithography bay 온도 0.1°C 이내 | 기관이 사용하는 표현을 그대로 구별; 평균 오차, 전체 범위, 시간창 등 세부 통계 정의 not found. 제어 능력의 시설별 차이 | https://uwaterloo.ca/quantum-nano-fabrication-and-characterization-facility/qnc-lab-equipment |
| Heidelberg Instruments, MLA 150 Operator’s Guide, HI-01613-UG03 Rev.4 (2023), §3.2–3.4 | 장비 환경 챔버 목표-실제 차 ±0.1°C, 클린룸-환경 챔버 차 ±1°C. 외부 온도 1°C/24 h 이내의 안정성, 초기 최종 교정 전 1–2일 열평형 | 특정 장비와 운전 지침. 목표 차이와 공간 차이, 구조 열평형 시간을 별도로 모델링. 환경 챔버와 냉각기를 갖춘 maskless aligner이며 DUV 전체 일반 규격 아님 | https://www.bu.edu/photonics/files/2024/02/User_manual-MLA-150-01613.pdf ; https://heidelberg-instruments.com/product/mla150/ |
| Heidelberg Instruments, MLA150 User Guide DWL-HI-062 Rev.8 (2019), Environmental adjustment | 온도가 허용범위 밖에 있던 기간 이상을 복구 안정화 시간으로 안내; 습도가 규격 범위 안에 들어온 후 사용 | 해당 매뉴얼의 운영 지침; 보편적인 열시정수 법칙 아님. 장비 구성 및 매뉴얼 버전 확인 | https://nanofab.sites.olt.ubc.ca/files/2021/04/MLA150-User-Guide.pdf |
| JEOL, JEM-ARM installation guidance(웹) | 실내 15–25°C, drift ≤0.2 K/h, fluctuation ≤0.05 K/min, 공기속도 ≤100 mm/s | 원자 분해능 전자현미경용 설치 조건. 다른 노광/식각 장비로 직접 전이 금지. 벤더의 복사 냉각 패널 비교 그래프는 원시 데이터 없음 | https://www.jeol.com/service_support/installation_room/installaitonroom-03.php |
| Air Innovations, Custom Clean Room Temperature Control for Lithography Tool(웹 사례) | 출력 설정 68–74°F 범위에서 ±0.36°F(±0.2°C), 1 h에 2°F(1.11 K) 이하 변화 요구; 공급기 2500–4000 CFM, 재열기 5 kW | 제작사 프로젝트 자기보고, 일회통과식 ECU의 출력 조건 및 재열기 정격. 실제 공기 교환율·실제 평균 전력과 다름. CFM=ft³/min | https://airinnovations.com/resources/case-studies/custom-clean-room-temperature-control-for-lithography-tool/ |
| Air Innovations, Environmental Control Units For Semiconductor Producer(웹 사례) | 20°C ±0.03°C, 40%RH ±1 pp를 목표로 제작·시험했다고 보고 | 익명 고객의 특수 mask lithography ECU, 재열·냉동제어·DI 가습. 독립 참조 측정 시계열 및 불확도 not found; 일반 클린룸 합격 조건 아님 | https://airinnovations.com/resources/case-studies/environmental-control-units-for-semiconductor-producer-redefining-precision-temperature-and-humidity-tolerances-for-the-semiconductor-industry/ |

특히 Heidelberg의 §3.2에 따르면 장비 표시 온도와 장비 목표의 차이가 허용 범위인지, 외부 방 온도와 챔버 온도 차이가 허용 범위인지 서로 다른 시험이다. §3.3.1에서는 큰 열질량을 갖는 구조의 안정화를 별도로 언급한다. 따라서 방 센서가 정상이어도 내부 환경이나 구조가 안정되지 않았을 수 있다. 반대로 장비 내부 제어가 별도로 정상일 수도 있다. 이는 해당 장비의 설계·운전 조건에서의 추론이며 모든 장비의 과도응답을 입증한 것은 아니다. https://www.bu.edu/photonics/files/2024/02/User_manual-MLA-150-01613.pdf

### 4.2 매핑 및 계측 장비 숫자

| 근거 | 값 | 해석 및 조건 | URL |
|---|---|---|---|
| WHO, TRS 992 Annex 5 Supplement 8 (2015), 인쇄 p.15–16 | 창고 수평 5–10 m 격자; 천장 ≤3.6 m의 수직 배열 예: 바닥, 1.2 m, 3.0 m; 6 m 높이 창고 예: 0.3, 1.8, 3.6, 5.4 m | 위험기반으로 조정하는 의약품 저장 온도 매핑 예. 반도체 작업 높이 및 센서 간격으로 사용 금지 | https://cdn.who.int/media/docs/default-source/medicines/norms-and-standards/guidelines/distribution/trs961-annex9-supp8.pdf?download=true&sfvrsn=fb423ff8_2 |
| Vaisala, 5 Frequently Asked Questions (2020경 웹 가이드, ISPE 2011 참조) | 보관 챔버 <2 m³의 9개, 2–20 m³의 15개 로거; 제어 프로브 옆 추가 센서, 작은 비사용 공간에 48 h 시험 예; 정확도 예 ±0.25°C, ±3 pp | 저장공간 사례 및 벤더 권고. 큰 공간에는 단순 센서 개수 규칙을 제시하지 않음. 좁은 허용범위의 노광 장비는 별도 불확도 검증 | https://www.vaisala.com/en/application-note/5-frequently-asked-questions-about-temperature-and-humidity-validationmapping |
| Vaisala HMM170 설치 가이드 | 20°C, 100%RH, 프로브-공기 차이 ±1 K일 때 약 ±6 pp | 실제 공간 오차가 아닌 계측기 열평형 오류 사례. 해당 온도 및 습도 조건 | https://docs.vaisala.com/r/M212260EN-D/en-US/GUID-2E897297-4E95-428D-B9E3-382A31AF7685/GUID-9669B101-33E9-4074-8E76-8F2AEB76FCEB |
| Vaisala HM70 사용자 가이드 | 20°C, 90%RH, 프로브-공기 차이 ±1 K에서 약 ±5.4 pp | 응축과 열전도 주의, 공간 차이와 분리 | https://docs.vaisala.com/r/M210297EN-G/en-US/GUID-9D273B5F-99DE-4C66-B8C9-644EED6833B6 |
| Vaisala Semiconductor cleanroom/HVAC application | 제품군 측정 정확도 홍보 ±0.8%RH / ±0.1°C 수준부터 | 설치 후 공간 대표성 검증이 아님; 특정 모델·온도범위·교정/불확도 확인 필요 | https://www.vaisala.com/en/industries-applications/semiconductor/monitoring-semiconductor-manufacturing-cleanrooms |

정밀 장비에서 공간 기준과 센서 정확도 간 관계를 검토해야 한다. 예를 들어 ±0.1°C의 장비 제어 허용폭과 ±0.1°C 센서 홍보 사양의 숫자가 같아도, 그 사양만으로 ±0.1°C의 공정 대표성 판정을 정당화할 수 없다. 계측/설치 오차, 불확도, 위치차 및 시간 지연을 포함한 계약이 필요하다. 이는 위의 장비 사양·계측기 사양 및 ILAC/JCGM의 적합성 원칙을 결합한 판단이다. https://heidelberg-instruments.com/product/mla150/ ; https://www.vaisala.com/en/industries-applications/semiconductor/monitoring-semiconductor-manufacturing-cleanrooms ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

### 4.3 반도체 운영 시 실제 공간 대표성 수치의 공백

| 요구된 수치 | 결과 |
|---|---|
| 방과 실제 장비 작업점의 동시 실측 편향 분포, 상태별 T [K] 및 RH [pp] | not found |
| 가동 반도체 장비의 동일 x,y에서 높이별 동시 T/RH 구배와 분산 | not found |
| 장비 환경 챔버/룸의 동시 추적성 기준계 기반 응답시간 분포 | not found |
| 공통 센서 밀도와 임계값 오류 관계 | not found |
| 설치 프로브 전도·복사 효과의 범용 보정계수 | not found |
| 공정별 알람 허용 지연, 독립적인 품질·수율 영향 계수 | not found |

정밀 제어 가능 범위, 센서 사양, 특정 장비의 구매 사양을 공장 일반 공간 편향의 확률분포로 변환하는 것은 근거가 없다.

## 5. (d) 공개 현장 검증 자료와 접근 조건

### 5.1 공개된 측정 자료 및 실무 사례

| 자료(저자/기관, 연도, 매체) | 확인된 자료와 활용 | 공개 접근 및 제한 | 원문 URL |
|---|---|---|---|
| MIT.nano staff (2021-07-06), Facility Updates, Stable conditions reported in MIT.nano during summer heat | Building 12의 1층·3층 lithography bay의 14일 온도·습도·이슬점 비교 그래프 공개. 외기 고온다습 기간에 실내 안정성을 점검한 실제 시설 운영 기록 | 페이지와 그래프 무료 열람; 파일 단위 원시 시계열·센서 xyz/높이·교정 성적서·장비 작업점 독립 참조·재배포 라이선스 not found. 방/층 단위 운영 사례이지 장비 대표성 실증 아님 | https://mitnano.mit.edu/facility-updates/stable-conditions-reported-mitnano-during-summer-heat |
| Vaisala (2023-04-18), CEFOC/BJMT 반도체 청정실 customer case | 2021년 BJMT 청정실에 HMT330, HMT370EX, HMT120을 설치한 실제 프로젝트라는 벤더 보고 | 공개 사례 페이지; 배치 도면, 실측 T/RH, 비교 기준, 교정·불확도 및 원자료 not found. 정확도 개선 홍보 숫자를 실측 공간 오차로 채택 금지 | https://www.vaisala.com/en/case/exceeding-high-precision-demands-integrated-circuit-manufacturing-role-vaisalas-instruments-cleanrooms |
| Vaisala/Airtho/University of New Hampshire (2026-02-25), Olson Center case | 연결된 두 ISO 7 공유 청정실에 여러 DMP 프로브 배치, T/RH/이슬점 연속 기록 및 환경 균일성 확인을 설명 | 벤더 사례 페이지 공개; 연구시설 접근 가능과 원시 로그 공개는 다름. 수치, 각 센서 위치, 기준계·장비 동시 원자료, 데이터 라이선스 not found | https://www.vaisala.com/en/case/building-trust-shared-cleanroom-airtho-and-vaisala-unhs-olson-center |
| JEOL, Room Temperature / Airflow Countermeasure | 일반 공조와 복사 냉각의 온도 변화 비교 그림, 전자현미경의 열원 제거 사례 | 제작사 공개 웹 자료. 도표의 원시 시간열 및 RH와 작업점 동시 검증 데이터 not found | https://www.jeol.com/service_support/installation_room/installaitonroom-03.php |
| Air Innovations, 두 노광 ECU 제작 사례 | 다른 방의 공기를 입력으로 하는 장비 전용 ECU 및 정밀 T/RH 제어, 서비스 구성과 테스트 목표 | 무료 설명 페이지; 실제 입력-출력의 동시 T/RH 측정 로그·시험 장비 보정·고객 정보·독립 수용 결과·이용 라이선스 not found | https://airinnovations.com/resources/case-studies/custom-clean-room-temperature-control-for-lithography-tool/ ; https://airinnovations.com/resources/case-studies/environmental-control-units-for-semiconductor-producer-redefining-precision-temperature-and-humidity-tolerances-for-the-semiconductor-industry/ |
| Sauermann/Kimo (2021-06-11), Clean Room Environmental Monitoring System | 제약 포장 클린룸에 벽·기둥 매립형 센서, 소프트웨어의 지속 폴링·기록 구현 사례 | 공개 벤더 페이지; 장비 작업점의 실측 T/RH 및 독립 기준 비교 not found. 반도체 공정과는 다른 적용 | https://www.kimo-instruments.com/en-GB/insights/case-study-clean-room-environmental-monitoring-system |
| Industrial Shields, Semiconductor clean room monitoring with a PLC | 웨이퍼 저장 공간의 다점 모니터링 제안 사례 | 페이지가 결과를 발표하지 않았고 화면 수치가 예시임을 명시. 운영 검증 자료로 채택 금지 | https://www.industrialshields.com/case-study-semiconductor-clean-room-monitoring-arduino-plc |
| Hu, Lin, Fu, Chang, Cheng (2019), International Journal of Low-Carbon Technologies 14(4), 508–515 | 실제 대만 Hsinchu fab의 연간 시설 운전·에너지 자료를 사용한 FES 검증, 공장 규모 및 공조 설정과 서비스 모델 | Open Access 논문 본문 및 표 열람 가능. 장비 작업점 동시 T/RH 및 독립 기준계의 원시 시간열·파일 재사용 라이선스 not found. 에너지 계층 검증 후보 | https://doi.org/10.1093/ijlct/ctz041 ; https://academic.oup.com/ijlct/article/14/4/508/5547016 |

이 표에서 벤더 및 기관의 공개 웹페이지는 읽을 수 있다는 의미이며 원시 자료를 자유롭게 재배포할 수 있다는 뜻이 아니다. 파일·라이선스가 제공되지 않으면 링크와 근거 요약만 보존한다. 설치 후 정확도 개선 및 비용 절감 등 마케팅 진술은 비교 기준·측정방법이 없으면 수치 모델 보정에 사용하지 않는다.

### 5.2 공개 대체 데이터(기존 조사의 공백 재확인)

기존 일반 조사에서 실내 다점 센서 공개 데이터를 상세히 정리했으므로 재열거하지 않는다. 새로 검색한 자료 중 공학적 비교 절차에는 다음을 참고할 수 있다.

- Henrichs, Stoll, Krupitzer (2025), IEEE ACSOS-C, pp.85–90, Towards Self-Adaptive Monitoring of Storage Environments with Distributed Sensor Systems. Zenodo v1 레코드 검색 결과에는 냉장 보관실 9개 DHT22의 원시 CSV와 전처리 자료가 설명되어 있다. 레코드 직접 열람은 HTTP 429로 실패했으므로 파일·라이선스 확인은 not found; 본 조사에서 재계산하지 않았다. 냉장실은 반도체 클린룸이 아니며 추적성 기준계도 확인되지 않았다. https://zenodo.org/records/15130001 ; https://doi.org/10.1109/ACSOS-C66519.2025.00033
- Noah Everett (2021), South Dakota Mines cleanroom monitoring system, 공개 저장소의 설치·코드·샘플 그래프 설명. 실측시스템 재현에 참고할 수 있으나 방-장비 기준계 시간열 및 라이선스 확인 not found. 이 저장소는 이번 조사에서 코드 실행하지 않았다. https://github.com/Noah-Everett/Cleanroom-Monitoring-System

**요구 조건을 모두 충족하는 데이터셋: not found.** 조건은 가동하는 반도체 클린룸, 같은 시각의 룸 기준 센서 및 장비 작업점 독립 기준 T/RH, 좌표·높이, 센서 교정·응답, 장비 활동 및 서비스 입력·가동 상태, 원자료 접근과 사용 권한이다. 실내 사무공간/냉장실, 두 층의 시설 기록, 장비 카탈로그, CFD 등은 각각 부분 검증에만 사용한다. 현재 확보한 자료에서 실제 장비 작업점 편향·경보 지연을 계산한 결과: not found.

### 5.3 최소 현장 기록 인수 조건(제안)

공급자에게 공개 가능한 형태의 anonymized CSV/Parquet 또는 실제 시험 성적서 제공을 요청할 때 다음 필드를 요구한다. 시설 및 장비의 비공개 도면·레시피 등은 현장 보안 정책 및 계약에 따른다.

| 테이블 | 최소 필드 |
|---|---|
| Point | room_id, tool_id, coordinate_frame, x_m,y_m,z_m, point_role, sensor_serial, filter, install_version |
| Calibration | sensor_serial, calibration_date, reference_id, quantity, range, offset, expanded_uncertainty, coverage_factor, as_found/as_left |
| Sample | point_id, quantity, unit, sample_time_utc, receive_time_utc, value, quality, reference_flag |
| EquipmentMode | tool_id, mode_schema, mode, recipe_alias, start/end, power, change_event |
| Service | connection_id, meter_id, sample_time, flow, supply/return values, pressure, power, measurement_or_estimate |
| Acceptance | contract_version, location, variable, limits, rate/window, persistence, lag_limit, applicable_mode, provenance |
| Alarm | point_id, alarm_rule_version, measured_cross, received_cross, raised, notified, cleared, missing/history_flag |

기준계가 검증에만 쓰이는지 실제 운영 입력인지 구별하고 원시 데이터를 가공하지 않은 형태로 버전·해시·수집 시각과 함께 보존한다. 설치 문서 및 모니터링의 근거: SEMI E6/E76 https://store-us.semi.org/products/e00600-semi-e6-guide-for-semiconductor-equipment-installation-documentation ; https://store-us.semi.org/products/e07600-semi-e76-guide-for-300-mm-process-equipment-points-of-connection-to-facility-services ; 매핑 보고 및 로거 보존 https://www.vaisala.com/en/application-note/8-steps-validatingmapping-chamber ; 수신 데이터 품질 및 경보 https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-F8A8E22D-9FAC-4A0C-AA9B-CE70EA6543C0

## 6. (e) 재현 가능한 현장 비교: 룸 센서와 국소 상시 센서, 알람의 차이

기존 보고서에서 동적 열수지 후보를 비교했으므로 이번 보고서는 실제 현장에서 구입·배치할 수 있는 상시 로거와 정적 보정 및 알람 지연의 비교를 추가한다.

### 6.1 기준판/후보와 학습·보류

| 팔 | 운영 입력 | 설명 |
|---|---|---|
| B0 | 기존 방 센서 r | 현행 방 센서 직접 사용 |
| B1 | B0 + 교정/매핑용 훈련 사건의 평균 룸-작업점 차 | 일정한 위치 편차로 보정 |
| P | 장비 작업점에 새로 설치한 상시 모니터(독립 기준계와 다른 기기) | 실장 보정 후 현재 수신값 사용. 센서 및 통신 지연 포함 |
| M (선택, 이번 수치 비교 미실행) | B0 + 장비 상태, 공급 및 열원 계측 | 기존 보고서의 소구역 물리 모델. P와 비용·검출 품질을 비교 |
| Ref | 장비 작업점 독립 참조 센서 | 평가용 정답지, 추론 모델 입력 금지 |

실제 프로토콜의 제안:
- 먼저 공위치 시험으로 기기 오프셋 및 시간 응답을 측정한다. 생산 위험이 없는 범위에서 장비 소유자 승인하에 상태 변화 및 정상 복구를 관측한다.
- 훈련은 최초 매핑 날짜와 선택된 정상/부하 상태; 보류는 다른 날짜·가동 사건·가능하면 다른 장비 또는 다른 높이. 보류 위치에서 P를 사용하려면 실제 상시 센서 설치를 전제로 하므로 설치 비용과 가용성을 함께 보고한다.
- B0/B1/P/M의 예측값을 같은 시간쌍에서 비교한다. 기준계 데이터를 사용해 운영 시각 이후의 미래 보정을 하거나 최적 시차로 다시 정렬하지 않는다.
- 각 변수별·장비별·운전상태별 판정, 임계 근처 불확도 및 실패율, 데이터 결측률 및 비용을 별도로 산출한다.
- 최소 검출시간, 물리 한계, 지속 조건, 조치 한계, 표본 간격, 불확도 판정 및 이벤트 매칭 방식은 시험 전에 고정한다.

관련 현장 근거: https://www.vaisala.com/en/application-note/8-steps-validatingmapping-chamber ; https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-CFF20E9D-9454-4392-9B1D-EE549D04D37C/GUID-77907333-5154-4D2A-A4C9-25B3C857C04D ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 . 위 팔 설계는 C104의 제안이다.

### 6.2 지표와 분모

시간 k에서 유효 쌍 N개, e_k=y_hat,k−z_ref,k [K 또는 pp].

$$Bias=\frac{1}{N}\sum e_k,\quad MAE=\frac{1}{N}\sum|e_k|,\quad RMSE=\sqrt{\frac{1}{N}\sum e_k^2}.$$

위치는 각각 평가한다. 서로 반대인 편향을 통합 평균으로 상쇄하지 않는다. 데이터 가용성은

$$Coverage=N_{valid}/N_{scheduled}.$$

N_scheduled: 사전 예정된 평가 샘플 수, N_valid: 시간 정렬·품질 조건을 충족한 유효 동시 쌍 수. 전 구간 결측 시 적합이 아니라 평가불가다.

임계값의 예는 상한 초과로 정의하되 실제 시험은 승인된 양측 한계를 적용한다. A_k=1[z_ref,k>U], B_k=1[y_hat,k>U]. 이산 판정 지표:

$$FNR=\frac{\sum A_k(1-B_k)}{\sum A_k},\quad FPR=\frac{\sum(1-A_k)B_k}{\sum(1-A_k)},\quad TCE=\frac{\sum 1[A_k\ne B_k]}{N}.$$

각 분모는 참 초과, 참 정상, 전체 유효 쌍 수; 0이면 NA. FNR/FPR/TCE는 무차원이고 ×100하면 %. 미검출 지속 시간:

$$D_{miss}=\sum_{k=0}^{N-2}(t_{k+1}-t_k)A_k(1-B_k)\ [s].$$

샘플 사이 상태가 일정하다는 예제 가정이며, 결측 구간을 임의 정상으로 채우지 않는다.

사건 j의 기준 시작과 예측 시작을 미리 정한 대응 규칙으로 짝지어

$$lag_j=t^{hat}_{start,j}-t^{ref}_{start,j}\ [s].$$

경보 지속조건 d_p의 예: 초과 상태를 처음 관측한 시각 t0부터 초과 샘플이 중간에 끊기지 않고 이어지고 t_k−t0≥d_p일 때 경보를 발생시킨다. 이는 이번 예제의 sampled hold 조건이다. 실제 제품의 알고리즘·시계와 동일하다고 주장하지 않는다. 초과가 해제될 때까지 지속조건이 충족되지 않으면 해당 사건은 경보가 없었다고 기록한다.

교차 누락은 lag=0으로 대체하지 않고 event miss로 기록한다. 알림 시각과 물리적 초과 시작시각의 지연을 각각 별도로 계산한다. 기존 일반 보고서의 지표를 유지하되, 추가된 핵심은 **운영 장비의 지연 설정을 켜고 끈 두 결과 및 동일 지표로 상태별 평가**한다는 점이다. 벤더 경보 설정 근거 https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-CFF20E9D-9454-4392-9B1D-EE549D04D37C/GUID-77907333-5154-4D2A-A4C9-25B3C857C04D ; 측정 적합성 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 . 위 지표는 연구 설계 정의이지 표준 공통 합격 숫자가 아니다.

### 6.3 직접 계산한 합성 운영 보류 시험 — 실제 공장 데이터가 아님

목적: 정적 보정이 낮은 평균 오차에도 경보를 놓칠 수 있고, 현장 국소 센서를 설치해도 지연·지속 조건 때문에 짧은 이상이 사라질 수 있음을 재현한다. 이것은 물리장 생성이나 센서 성능 추정이 아니라 시험 코드의 회귀 테스트다. 가정된 로컬 T/RH 시계열은 열·습기 변화의 임의 스트레스 입력으로, 실제 열수지의 해나 같은 수분량의 RH 변환 결과라고 주장하지 않는다.

- 학습 케이스는 가상의 공위치/안정 상태. 방 T=20.0°C, 작업점=20.2°C; 방 RH=45%, 작업점=44%. 학습 차이로 B1 오프셋 +0.2 K, -1 pp 고정. 이는 학습값을 예시로 지정한 것이며 실험으로 추정하지 않았다.
- 국소 상시 센서 P의 정적 오프셋은 별도 공위치 시험으로 완전히 제거되었다고 가정하고 보류에서는 1샘플(10 s) 순수 지연을 남긴다. 실제 센서의 시간상수·응답을 의미하지 않는다. 초기 샘플의 이전 상태는 첫 샘플과 같다고 가정한다.
- 보류: t=0,10,…,150 s의 16개 샘플; T 상한 21°C, RH 상한 49%RH. 모두 임의 값이며 실제 장비 계약이 아니다. 초과 지속조건 0 s 또는 20 s를 비교.
- B0와 B1은 방 센서만, P는 독립 설치 국소 센서의 수신값만 이용한다. 참조와 P의 합성값이 같은 원천으로 만들어진 것은 코드 시험의 한계이며 현장 검증에서 같은 센서를 참조/후보로 사용하면 안 된다.

보류 데이터를 포함한 완전한 실행 코드(Python 3 + NumPy). 배열 순서는 위 t에 대응한다. 직접 계산했다.

    import numpy as np
    dt = 10
    rT = np.array([20,20,20.1,20.1,20.2,20.2,20.1,20,20,20,20.1,20.1,20,20,20,20.])
    zT = np.array([20.2,20.2,20.3,21.2,21.5,21.4,21.1,20.5,20.3,20.2,21.2,21.1,20.5,20.3,20.2,20.2])
    rH = np.array([45,45,45,45,45,45,46,46,46,45,45,45,46,46,45,45.])
    zH = np.array([44,44,44,41,40,40,50,51,50,46,42,42,50,51,50,44.])
    def starts(a):
        return (np.flatnonzero(a & ~np.r_[False,a[:-1]])*dt).tolist()
    def persist(a, d):
        out = np.zeros(len(a), dtype=bool)
        start = None
        for i, bit in enumerate(a):
            if not bit:
                start = None
            else:
                if start is None:
                    start = i
                out[i] = (i-start)*dt >= d
        return out
    for v, r, z, off, lim in [
        ('T', rT, zT, .2, 21),
        ('RH', rH, zH, -1, 49)
    ]:
        a = z > lim
        for name,y in [('B0',r),('B1',r+off),('P',np.r_[z[0],z[:-1]])]:
            b = y > lim
            e = y-z
            print(v,name,'bias',e.mean(),'mae',abs(e).mean(),
                  'rmse',np.sqrt((e*e).mean()),
                  'FN',sum(a&~b),'FP',sum(~a&b),
                  'Npositive',sum(a),'N',len(a),
                  'starts',starts(a),starts(b),
                  'miss_s',sum((a&~b)[:-1])*dt,
                  'alarm_20s',starts(persist(b,20)))

결과(반올림). 참 초과가 변수별 6/16개, 참 정상 10/16개, 유효율 16/16, 지속시간 계산 구간 15개이다.

| 변수 | 팔 | Bias | MAE | RMSE | FNR | FPR | TCE | 미검출 s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| T [K] | B0 | -0.594 | 0.594 | 0.728 | 6/6 | 0/10 | 6/16 | 60 |
| T [K] | B1 | -0.394 | 0.394 | 0.576 | 6/6 | 0/10 | 6/16 | 60 |
| T [K] | P | 0.000 | 0.288 | 0.421 | 2/6 | 2/10 | 4/16 | 20 |
| RH [pp] | B0 | -0.250 | 3.250 | 3.640 | 6/6 | 0/10 | 6/16 | 60 |
| RH [pp] | B1 | -1.250 | 3.125 | 3.841 | 6/6 | 0/10 | 6/16 | 60 |
| RH [pp] | P | 0.000 | 2.500 | 3.921 | 2/6 | 2/10 | 4/16 | 20 |

| 변수 | 참 초과 시작 [s] | B0/B1 시작 | P 교차 시작 (지속 0 s) | P 교차 지연 | P 알람 시작 (지속 20 s) | 참 초과 시작 대비 P 알람 |
|---|---|---|---|---|---|---|
| T | 30,100 | 없음 | 40,110 | +10,+10 s | 60 | +30 s, 두 번째 미검출 |
| RH | 60,120 | 없음 | 70,130 | +10,+10 s | 90,150 | +30,+30 s, 두 사건 모두 이미 참 초과가 해제된 샘플 시각 |

지속 20 s는 원래 T의 두 번째 물리적 초과 사건에도 짧기 때문에 해당 정책 자체가 짧은 사건을 놓친다는 의미가 있다. 이 표는 물리 임계값 교차를 정답으로 두었으며 지속조건을 적용한 별도의 운영 알람 적합성 평가는 기준계에도 같은 조건을 적용해 다시 보고해야 한다. RH 알람은 늦게 수신된 상태에서 발생한 것으로 볼 수 있으며 실제 시각에서는 이미 정상 복귀했다.

이 예에서 정적 보정 B1은 T의 RMSE를 개선하지만 두 사건을 모두 놓친다. P는 RH 편향과 MAE 및 임계값 오류를 개선하지만, 빠르게 변하는 합성 입력 때문에 RH의 RMSE는 B0보다 오히려 악화된다. P의 평균 편향 0은 오차가 없다는 뜻이 아니다. 즉 비용과 위험에 따라 지표 순위가 다르므로 평균 오차만으로 상시 센서나 물리 모델을 승격시키면 안 된다. 이는 오직 위 가상 데이터의 결과이다. 경보 지속조건 실무의 참고 URL: https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-CFF20E9D-9454-4392-9B1D-EE549D04D37C/GUID-77907333-5154-4D2A-A4C9-25B3C857C04D

### 6.4 반증 및 인수 조건

[제안] 모든 수치 계약은 시험 전에 고정한다. 허용 편향 B_max [K/pp], 허용 MAE 또는 절대오차 분위수 E_max [K/pp], 지연 L_max [s], FNR/FPR 한계 [%], 최대 미검출시간 D_max [s], 최소 가용성 C_min [%] 및 운영 상태를 각각 명시한다. 다음 중 하나라도 발생하면 해당 위치·상태에서 방 센서 대리 또는 후보 모델을 채택하지 않는다.

- 독립 보류 사건에서 허용 오차/지연/누락 한계 초과, 기준판 대비 개선이 재현되지 않음.
- 훈련한 상태는 합격하지만 기동·고부하·복구·다른 높이의 중요 위치는 실패.
- 센서 오프셋과 설치 열전도, 실제 공간 차이를 구별할 수 없거나 참조 불확도가 너무 큼. 이 경우는 실패 또는 미확정으로 분류하여 추가 계측.
- 새 장비·개조 후 동일 대표성의 범위를 주장하나 독립 데이터가 없음.
- 적정 시간 안에 검출되더라도 실제 경보/통지가 늦거나 위험한 짧은 이벤트가 누락됨.
- 유효시간이 매우 적거나 참 초과 사건이 없는데 FNR을 0%로 보고함.

특정 장비 계약에 합당한 숫자와 충분한 보류 사건 수가 필요하다. 사건/날짜 단위 통계와 신뢰구간을 쓰며 인접 시간점 16개 또는 수천 개를 독립 장비 수로 세지 않는다. 실측 검증에서 B1/P/M이 어느 정도 개선되는지: not found. 합성 코드와 표의 결과만 검증했다. 판정 규칙 근거 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; 장비 계약 및 알람 근거 https://www.bu.edu/photonics/files/2024/02/User_manual-MLA-150-01613.pdf ; https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-F8A8E22D-9FAC-4A0C-AA9B-CE70EA6543C0

## 7. 장비 공기 상태와 공유 시설 서비스 및 에너지의 연결

### 7.1 실제 실무에서의 계량 경계

[확립: 업계 가이드] SEMI S23-1021E2는 유틸리티 사용량 및 등가 에너지 보고와 운전 모드를 다룬다. Kevin Nguyen (2021), SEMI Standards Watch의 개정 안내는 냉동기 기반 PCW-C 외에 냉각탑 기반 PCW-T 및 이중 방식 PCW-D를 구별한다. 냉각수 서비스가 같은 양이어도 시설의 공급 방식이 다르면 전력 관계가 달라질 수 있다. https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://www.semi.org/en/standards-watch-2021Dec/revisions-to-semi-s23-published

[관행/산업 자료] World Semiconductor Council 공동 백서(2005), 공급자가 전력, 배기 및 냉각수 소비의 견적 시 정보를 제공하는 방향을 제시했다. 장비 작업 모드·측정 프로토콜, 시간 또는 웨이퍼/배치당 소비, 유량 및 온도차라는 분모를 명시하는 관행의 역사적 근거이다. 공개 PDF 검색 발췌를 확인했으며 전문 페이지 이미지 열람은 하지 않아 구체 수치는 인용하지 않는다. https://www.semiconductorcouncil.org/wp-content/uploads/2016/07/semi_joint_wp_2005.pdf

[제안] 구체적인 장비 에너지 장부:

$$\dot Q_{PCW}=\dot m_w c_{p,w}(T_{return}-T_{supply}) \quad[W],$$

$$\dot Q_{air}=\dot m_{da}(h_{return}-h_{supply})\quad[W],$$

$$E_{meter}=\frac{\sum_k P_k\Delta t_k}{3.6\times10^6}\quad[kWh].$$

dot m_w [kg/s], c_p,w [J/(kg K)], T_return,T_supply [°C]; dot m_da [kg_dry_air/s], h [J/kg_dry_air]; P_k [W], Δt_k [s]. 양의 Q는 물/공기에 전달되어 제거되는 냉각부하를 위와 같이 정의한 경우이다. 측정 경계를 선언하고 해당 질량/엔탈피 흐름을 사용한다. 같은 열이 로컬 chiller 전력 및 냉각수 장부로 둘 다 나타날 수 있으므로 열량과 전력의 중복 합산을 금지한다. 수지 근거: https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx ; SEMI 계량 범위 https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment

공유 냉각기 등의 시설 에너지를 개별 장비에 배부하려면

$$E_i^{eq}=E_{i,direct}+\sum_u V_{i,u}ECF_u,$$

V_i,u: 해당 기간 장비 i가 사용한 서비스 u의 양(m³ 등); ECF_u: 시설 서비스 단위당 등가 전기 에너지(kWh/m³ 등); E_i,direct [kWh]: 직접 측정된 전기 에너지. 실제로는 서비스에 따라 질량·열량 등의 다른 단위를 사용하므로 ECF의 분모 일치 여부를 확인한다. 이는 S23의 등가 에너지 접근을 C104에서 표현한 식이며 현행 S23 공식 전체 산식의 재현을 의미하지 않는다. 개별 장비 배부 추정과 시설 전력계의 실측은 서로 다른 증거 등급으로 저장한다.

기간 생산량 n_wafer가 확보될 때 kWh/wafer=E/n_wafer로 보고한다. n_wafer는 처리량/완료량/양품량 중 사전에 명시한 분모이며 0일 때 NA. 가동하지 않아도 공급과 대기 전력이 존재할 수 있으므로 대기 에너지는 삭제하지 않는다. 근거: S23 모드 및 소비 보고 https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; 시설 사양/연결점 https://store-us.semi.org/products/e07600-semi-e76-guide-for-300-mm-process-equipment-points-of-connection-to-facility-services

### 7.2 현장 에너지 수치와 이전 한계

Hu, Shih-Cheng; Lin, Tee; Fu, Ben-Ran; Chang, Cheng-Kung; Cheng, I-Yun (2019), “Analysis of energy efficiency improvement of high-tech fabrication plants”, International Journal of Low-Carbon Technologies, 14(4), 508–515, DOI 10.1093/ijlct/ctz041. 실제 대만 반도체 공장 연간 운영 데이터로 에너지 시뮬레이터(FES)를 검증한 현장 연계 사례. 논문은 에너지 변환 계수가 실제 설비 운전조건에 따라 달라지고 계측 체계 부족으로 이를 얻기 어렵다고 설명한다. 연간 전기 에너지 시뮬레이션 오차는 실측 대비 -0.73%로 보고한다. 이 숫자는 연간 합계의 일치도이며 장비별 작업점 온습도 대표성이나 국소/순간 에너지 추정 정확도는 아니다. https://doi.org/10.1093/ijlct/ctz041 ; https://academic.oup.com/ijlct/article/14/4/508/5547016

| 수치/사례 | 종류 및 분모 | C104 사용 한계 |
|---|---|---|
| Hsinchu 공장 전체 바닥면적 13,812 m², 층고 3.5 m, 정상 시 약 150명, FFU 5300대, MAU 6대, 클린룸 23°C/45%RH, MAU 급기 14°C | Hu 등의 특정 실제 fab 운전·설비 설명 | 규모, 기후, 생산 조건이 다르면 전이 불가. 작업점 시계열 아님 |
| 과거 SEMI S23-0813 참조 ECF: 배기 0.0037 kWh/m³, 배기 압력 2 kPa; 냉동기로 냉각된 물 1.56 kWh/m³(ΔT=5 K, 공급압 490 kPa); 냉각탑 0.260 kWh/m³(공급압 490 kPa) | Hu 등의 Table 1에 인용된 과거 표준의 조건부 등가 전력 계수. 분모는 각 유체 체적 m³ | 현행 S23-1021E2의 값이라고 주장하지 않으며 대만 실제 fab의 실측 계수라고도 주장하지 않음. 시설별 실측 대체 필요 |
| 연간 FES 계산 전기 소비 -0.73% | (모델 연간 kWh−실측 연간 kWh)/실측 연간 kWh ×100 | 시설 연간 검증 결과, 국소 시간열 정확도 아님 |

위 표의 원문: https://academic.oup.com/ijlct/article/14/4/508/5547016 ; https://academic.oup.com/view-large/186515217 ; https://doi.org/10.1093/ijlct/ctz041

SEMI Standards Watch (2025-08, Mige Lab 기고), “Discussion on Energy-Saving Design of Semiconductor Equipment Based on SEMI S23”는 냉각수(약 5–40%), heat burden(약 2–20%), 배기(약 2–10%) 등 장비 에너지 총량을 구성하는 비율을 제시한다. 이 수치는 동일 공장 전력계로 검증된 범위가 아니라 기고문에 제시된 등가 에너지 관련 구성 비율이다. 열부하는 외부 공조의 에너지 사용을 고려한 값이며 화학반응열 등 포함·제외를 명시할 필요가 있다고 설명한다. 장비 전력 중 실내 공기로 방출되는 열의 비율로 해석하면 안 된다. 표본 수, 장비 목록, 분포와 계측 불확도는 not found. https://www.semi.org/en/standards-watch-2025-aug/discussion-on-energy-saving-design-of-semiconductor-equipment-based-on-semi-s23

Yin, Jiawen; Liu, Xiaohua; Guan, Bowen; Zhang, Tao (2020), Energy and Buildings, article 110294, 여름철 4개 반도체 공장 현장 계측 연구의 공개 초록·발췌는 냉동기 및 팬의 소비가 총 공조 에너지의 80–90%라고 보고한다. 원문 본문 열람은 403 오류였으므로 그 외 세부 분모·기간·위치 수치의 확인은 not found. 이는 시설 에너지 구성 사례이지 센서 위치 최적화의 절감 효과가 아니다. https://doi.org/10.1016/j.enbuild.2020.110294 ; https://www.sciencedirect.com/science/article/pii/S0378778820304874

**확인되지 않은 것:** 실제 장비 작업점 T/RH, 열수요, 시설 공급 서비스 및 시설 전기 소비를 동시 기록하고 경계별 수지를 공개한 데이터셋은 not found. 따라서 특정 센서 배치가 공조 전력 또는 수율을 얼마나 개선하는지 C104의 검증 결과로 주장하지 않는다.

### 7.3 실측 가능한 데이터 구조와 안전 제약

| 경계 | 입력/계량 | 출력/비교 |
|---|---|---|
| 공정 장비 | recipe/mode, 전력계, PCW 유량 및 온도, 배기 유량·온도 | 장비가 서비스에 요청하는 양과 받은 양, 장비 직접 kWh |
| 장비 미세환경/ECU | 국소 T/RH, 입출구 공기 유량, ECU 전력 및 가습/냉각 서비스 | 작업점 상태, 국소 서비스 부하, 독립 제어 안정성 |
| 방/BMS | 급기/환류 T/RH, 유량, 제어값, 룸 기준 센서 | 방 성능, 공조 부하와 공간 범위 |
| 공유 시설 | 냉각기·펌프·팬 전력, 시설 PCW·배기 서비스 계측 | 시설 실측 kWh 및 장비별 배부 모델의 차이 |

이 표는 위 SEMI E76/S23 및 실제 장비 ECU 사례에 따른 제안이다. https://store-us.semi.org/products/e07600-semi-e76-guide-for-300-mm-process-equipment-points-of-connection-to-facility-services ; https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://airinnovations.com/resources/case-studies/environmental-control-units-for-semiconductor-producer-redefining-precision-temperature-and-humidity-tolerances-for-the-semiconductor-industry/

배기 감소나 공급온도 변경은 비용 후보일 수 있으나 장비의 안전 배기 성능 및 오염관리, 공정 환경 계약과 서비스 보장을 함께 확인해야 한다. SEMI S6은 안전 성능 시험을 다루므로 온습도 모델만으로 배기 안전을 입증할 수 없다. https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment

## 8. 현장 관행과 학술 방법 사이의 간극 및 TAKT/AMS 적용

| 학술적/계산적 접근 | 실무에서 필요한 추가 | C104 판정 |
|---|---|---|
| 평균 편향, RMSE로 모델 비교 | 공정 승인 한계, 변화율·안정화, 경보 발생/알림 시각 및 누락 | 점수 개선과 계약 충족을 둘 다 요구 |
| 위치 보간·CFD·축약 열모델 | 장비 업체 설치도, 실제 작업면, 독립 냉각·배기 및 실장 프로브 열전도 | 물리장 검증과 계측 검증 분리 |
| 공간 전체 온습도 균일화 | 국소 미세환경 자체 제어, 장비 내부·외부 별도 계약 | room/point/chamber를 별도 경계로 모델링 |
| 센서 사양으로 정확도 추정 | 실제 설치 상태 교정·매핑과 로거 이력, 수신 지연 | 센서 accuracy와 대표성 accuracy 분리 |
| 전체 시설 kWh 보정 | 장비 서비스 수요, 전달값, 시설 전력계 및 중복 방지 | 에너지 배부와 실측 분리 |
| 최적 센서 수 산정 | 접근 가능한 포트, 장비 승인, 정비/재검증, 비용·시간 | 센서 증설 vs 모델의 현장 비교 |

표의 제안 근거: https://www.bu.edu/photonics/files/2024/02/User_manual-MLA-150-01613.pdf ; https://docs.vaisala.com/r/M212260EN-D/en-US/GUID-2E897297-4E95-428D-B9E3-382A31AF7685/GUID-9669B101-33E9-4074-8E76-8F2AEB76FCEB ; https://www.vaisala.com/en/application-note/8-steps-validatingmapping-chamber ; https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-CFF20E9D-9454-4392-9B1D-EE549D04D37C/GUID-77907333-5154-4D2A-A4C9-25B3C857C04D ; https://doi.org/10.1093/ijlct/ctz041

### 8.1 모델 라이브러리 및 판정 객체(제안)

- RoomEnvironment 및 ToolMicroEnvironment: 방과 장비 작업점, 내부 ECU의 상태 T, 습도비, 공급·배출 연결을 별도로 갖는다. 직접 측정한 값을 추정값과 혼용하지 않는다.
- InstallationContract: 포트/좌표/기준 높이, 장비 및 문서 버전, 작업점, 허용 범위, 안정화·변화율·지속시간, 운전 모드, 출처와 권한.
- SensorMount: 측정점과 실제 설치점, 센서 모델, 설치 재료·보호 필터·차폐·응답계수, 교정 오프셋, 불확도, time base 및 유효 범위.
- MappingCampaign: 계획, 배치, as-built/at-rest/operational 상태, 훈련/보류 사건, 기준계 및 계측 이력, 원시 파일의 해시.
- AlarmPolicy: 물리 임계값, guard band, 경고/조치 한계, 지속조건, 누락/통신/교정 알람, 표본 시작·수신·발생·통지 시각.
- FacilityUtilityService: EPOC/UPOC 연결, 요구/전달량, 측정 또는 추정, 상태별 소비, 에너지 배부계수 버전과 시설 계측 전력.
- RepresentativenessVerdict: location × variable × mode × install_version × model_version, 유효 쌍 수, bias/MAE/RMSE, lag, FN/FP, 지속시간, 불확도, 출처 및 판정.

상태 분류의 예: requirement_known, commissioning_mapped, calibrated, operational_validation_pending, validated_local_scope, invalidated_after_change, out_of_scope. 이 상태 및 객체는 제안한 스키마이며 표준의 원문 필드가 아니다. 근거: https://www.iso.org/standard/14644-4 ; https://www.iso.org/standard/88599.html ; https://store-us.semi.org/products/e00600-semi-e6-guide-for-semiconductor-equipment-installation-documentation ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

AMS는 룸 센서 이상과 작업점 이상을 구분하고, 룸 센서가 정상일 때 작업점 대표성이 아직 검증되지 않은 경우 unknown을 반환한다. 장비 고장이 발열을 유발한 것인지, 센서 설치 문제인지, 실제 시설 공급 문제인지 분리할 계측이 없다면 단일 레버를 원인으로 확정하지 않는다. 공통 물리 엔진은 저장/복원 시 실제 환경 T,w, 장비 상태, 센서 내부 상태, 수신 버퍼, 경보 지속 타이머, 판정 계약 및 계수 버전까지 보존한다. 이는 위 장비 경계·실제 운영 경보 사례에 근거한 프로젝트 적용안이다.

### 8.2 실무적 우선순위와 미확인 항목

1. 장비별 환경 조건을 먼저 수집하고 시설-장비-공정 계약을 분리한다.
2. 시운전/운영 매핑을 통해 고정 센서, 실제 작업점, 독립 기준계의 동시 데이터를 수집한다. 즉시 모델 계수를 정하기보다 초기 실측을 확보한다.
3. 설치 오차, 공간 오차, 물리 수송 지연, 계측 지연 및 알람 지연을 분리한다.
4. 기존 룸 센서 기준판과 새 국소 상시 센서, 정적·동적 후보를 보류 사건에서 비교하고 비용과 위험의 계약을 함께 적용한다.
5. 국소 공기 상태만이 아니라 장비의 실제 유틸리티 전달과 시설 계량을 연결한다. 단, 검증되지 않은 에너지 배부 계수를 공용 기본값으로 승격하지 않는다.

[확립] 특정 장비의 서로 다른 내부·외부 온도 계약, 계측 프로브 열평형 오류, 시설 서비스와 등가 에너지 계량의 구분. [관행] 독립 기준계와 위험 위치 매핑, 장비 업체 인수 문서 및 운영 모니터링. [불확실/논쟁적] 모든 공정에 대한 단일 센서 대표성, 보편 오차 한계, 다른 시설로의 계수 전이, 모델을 통한 수율/절감의 인과 효과. 출처: 위 각 해당 섹션의 원문 URL.

한계: 유료 표준 전문 및 일부 현장 논문 전문은 직접 열람하지 못했다. Heidelberg 매뉴얼 관련 텍스트는 확인했지만 페이지 이미지 조회는 실패했다. 공개된 시설 실측 그래프의 원시 파일, 작업점 동시 독립 기준계, 센서 설치 계수, 실제 공정 기준 및 데이터 이용권한은 not found. 합성 비교는 임의 T/RH 배열, 지연 및 한계값으로 실시했고 실제 데이터 검증이 아니다. 동적 모델 M의 수치 비교는 기존 일반 조사에 있고 이번에는 실행하지 않았다. 보류 시험의 실제 결과가 없으므로 공간 대표성의 물리적 정확도는 **미검증**으로 유지한다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| ID | 현장 실무 관점에서 바꿀 것 | 원문 URL 및 채택 조건 |
|---|---|---|
| C104-P01 | 시설 정상, 작업점 적합, 장비 내부 안정화를 별도 계약으로 분리 | https://www.iso.org/standard/14644-4 ; https://www.bu.edu/photonics/files/2024/02/User_manual-MLA-150-01613.pdf — 장비별 계약 확보 |
| C104-P02 | 시설 연결점과 설치 문서 및 상태별 계측을 모델의 입력으로 등록 | https://store-us.semi.org/products/e00600-semi-e6-guide-for-semiconductor-equipment-installation-documentation ; https://store-us.semi.org/products/e07600-semi-e76-guide-for-300-mm-process-equipment-points-of-connection-to-facility-services ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization — 현재 장비 계약과 상태 매핑 |
| C104-P03 | 고위험 작업면·높이·열원 및 제어센서 공위치 매핑 → 상시 센서 결정 | https://www.who.int/publications/m/item/Annex-9-g-trs-961 ; https://www.vaisala.com/en/application-note/8-steps-validatingmapping-chamber — 반도체 위치 자체의 보류 검증 |
| C104-P04 | 프로브 설치 전도·열평형에 의한 RH 오차를 공간 편향과 분리 | https://docs.vaisala.com/r/M212260EN-D/en-US/GUID-2E897297-4E95-428D-B9E3-382A31AF7685/GUID-9669B101-33E9-4074-8E76-8F2AEB76FCEB ; https://docs.vaisala.com/r/M211244EN-E/en-US/GUID-5E810C37-70A8-4E15-9ABE-DAB2B2AB7D1F — 실장 교정 및 동특성 시험 |
| C104-P05 | 제조 틱과 센서 수신·알람 지속조건·통지 지연 분리 | https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-CFF20E9D-9454-4392-9B1D-EE549D04D37C?contentId=~dSoTqXR4R7DJGaJkeZcAA — 짧은 이벤트와 지연 시험 |
| C104-P06 | 적합·부적합·미확정의 불확도 계약, 단순 평균으로 합격 금지 | https://www.iso.org/standard/17025 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 — 실제 공정의 수용위험 명시 |
| C104-P07 | 공개 시설 사양·그래프와 장비 국소 실측의 증거 등급을 나눔 | https://mitnano.mit.edu/facility-updates/stable-conditions-reported-mitnano-during-summer-heat ; https://mitnano.mit.edu/facilities-technical-specs ; https://www.vaisala.com/en/case/building-trust-shared-cleanroom-airtho-and-vaisala-unhs-olson-center — 동시 작업점 원자료 not found |
| C104-P08 | 센서 추가 비용을 고려한 B0/B1/P/M 보류 비교 및 실제 알람 누락 반증 | https://www.vaisala.com/en/application-note/5-frequently-asked-questions-about-temperature-and-humidity-validationmapping ; https://docs.vaisala.com/r/M212933EN-C/en-US/GUID-0C793793-7767-410D-B5C0-215C976B404D/GUID-CFF20E9D-9454-4392-9B1D-EE549D04D37C/GUID-77907333-5154-4D2A-A4C9-25B3C857C04D — 동일 독립 기준계 및 데이터 계약 |
| C104-P09 | 장비 직접 전력과 냉각수/배기 전달량 및 시설 등가 에너지 분리 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://doi.org/10.1093/ijlct/ctz041 — 시설별 ECF 계측, 과거 표준값은 참고 |
| C104-P10 | 안전 배기·환경 한계를 유지하면서만 에너지 레버 평가 | https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment ; https://www.iso.org/standard/66331.html — 안전 및 공정 계약 독립 확인 |
| C104-P11 | 시설/장비/센서 변경 시 대표성 판정을 범위별 재검증 | https://www.iso.org/standard/88599.html ; https://www.vaisala.com/en/application-note/8-steps-validatingmapping-chamber — 변경 후 현장 매핑 |
