---
id: T107-webgpt-practice
question_id: T107
domain: quality-metrology-maintenance
source: webgpt-practice
title: 도장 색차의 기준 시편과 허용 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COLOR 행의 공정 모델·실측 연결 한계
---
# T107 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T107 — 도장 부품 색상 합격 판정: 현장 승인, 계측 시스템 관리, 정비 및 독립 검증

조사 기준일: 2026-11-29. 조사 범위는 산업 표준, OEM 공급망 품질 요구, 계측기 및 도료 관련 산업 자료, 국가계측기관과 산업계 공동 프로젝트이다. Deep Research는 사용하지 않았다.

선행 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T107/webgpt.md (master에서 직접 읽음, blob SHA d9776d08cd41cb1a7a88bc1eef06a8abe6759dbd). 선행 보고서의 CIEDE2000 전개, AUDI2000 적합 논문 비교, NCCA·Gómez 등의 관찰자 실험, NIST SP 250-71 예제는 반복하지 않고 필요한 연결점만 남긴다. 본 편의 핵심 추가 자료는 Ford 2026 PPAP, DIN 6175:2019, SAE J361/J1545, ROUSH 외관 규격, BYK/X-Rite/Datacolor의 실무 자료, EURAMET xD-Reflect 산업 계측 자료이다.

## 0. 결론과 범위

**추천: 제품의 광학 상태 → 계측 관측값 → 계약별 색차·외관 판정 → 독립 육안/승인 결과 → 검사·정비 자원 점유를 순차 결합하는 프로파일 기반 축약 모델.** 핵심은 색차 공식 하나를 선택하는 것이 아니라 어떤 계약에서, 어느 시점에, 누구의 어떤 기준판을 대상으로 그 공식을 적용하는지를 저장하는 것이다.

특히 Ford의 2026년 6월 PPAP 고객별 요구사항 §2.2.13(p.21)은 외관 승인(AAR)에 기준판과의 육안 일치를 요구하고, 육안 수용 가능한 제품이 확보된 뒤 수치 평가를 지속적 SPC에 이용하도록 한다. 이는 산업계에서 수치 색차와 승인 자체를 구분하는 직접적 근거이다. 해당 요구는 Ford의 AAR에 관한 것이지 모든 OEM의 일상 출하 검사 방식이 동일하다는 뜻은 아니다. 출처: Ford Motor Company (2026), *Ford Specifics for PPAP*, https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf ; IATF 공식 OEM별 요구사항 목록 https://www.iatfglobaloversight.org/oem-requirements/customer-specific-requirements/

| 구분 | 현장 모델의 선택 | 근거 |
|---|---|---|
| 단색 불투명 도장 | 계약에서 정한 기하/조명체의 Lab, signed ΔL*, Δa*, Δb*와 ΔE₀₀ 또는 고객 지정 공식 | https://saemobilus.sae.org/standards/j1545_202112-instrumental-color-difference-measurement-exterior-finishes-textiles-colored-trim ; https://store.astm.org/d2244-23.html |
| 고광택 금속/간섭 효과 도장 | 각도별 색좌표, 색차, 효과 지표를 유지; DIN 6175 계약이면 해당 공식 및 한계 별도 로드 | https://www.dinmedia.de/en/standard/din-6175/306720112 ; https://www.byk-instruments.com/en-GB/support/knowledge/white-papers/color/effect-finishes |
| 승인·육안 | 실제 부품/기준판/인접 부품의 독립 판단, 승인 상태 버전 관리 | https://www.iso.org/standard/64819.html ; https://saemobilus.sae.org/standards/j361_202210-procedure-visual-evaluation-interior-exterior-automotive-trim ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf |
| 계측 변경 | 기준 타일 측정, 편향/재현성/반복성, 교정 유효기간, 점유시간을 별도 상태로 기록 | https://www.xrite.com/-/media/xrite/files/literature/l10/l10-600_l10-699/l10-633-ma-5-qc-sell-sheet-for-automotive/ma-5qc-sellsheet-automotive-en.pdf ; https://www.aiag.org/expertise-areas/quality/quality-core-tools |
| 미검사·판정 변경 | 미검사는 미관측. 양품률의 독립 표본 감사와 분리; 강화된 검사는 불량 검출을 늘릴 수 있음 | 본 보고서의 식별 설계; 측정 시스템 분석·SPC의 산업적 분리 근거 https://www.aiag.org/expertise-areas/quality/quality-core-tools |

이하 표기: **[확립]** 공개 표준의 정의·명시적 요구 또는 조건이 명시된 측정 결과. **[관행]** 특정 고객·벤더·산업의 방식이며 보편 규칙 아님. **[조건부/논쟁]** 특정 방식의 우수성, 지각과의 일치 정도, 다른 마감으로의 이전 가능성. **[제안]** TAKT의 설계 선택 또는 명시적 가상 시험 설정. **not found**는 이번 검색으로 검증 가능한 근거를 확보하지 못했다는 뜻이며 존재하지 않는다는 주장이 아니다.

가정: 완전히 경화되어 검사 가능한 도장 부품의 표면 반사 외관을 대상으로 하고, 생산 공정의 색 생성 물리는 별도 모듈이 제공한다. 틱 길이는 Δt 초로 설정 가능하며 자동차 물류판의 30초를 도장 검사 시간에 일률 적용하지 않는다. 형광/반투명/다층 광간섭을 처음부터 예측하는 물리 모델은 범위 밖이다. 실부품 및 기준판의 물리 색 변화와 검사 결과의 변화는 별도 원인으로 취급한다. 범위 설정 근거: https://www.iso.org/standard/64819.html ; https://store.astm.org/d3134-15r24.html ; https://www.dinmedia.de/en/standard/din-6175/306720112

## 1. (a) 생산·검사의 실제 경계: 승인 상태와 기준판부터 정의한다

### 1.1 표준/산업 문서의 역할

| 기관·판본 | 문서와 역할 | TAKT의 필수 계약 항목 | 원문 URL |
|---|---|---|---|
| ISO, 3668:2017 | 도료 색상 육안 비교, 표준화된 인공조명 부스. 특수 효과는 관찰·조명 조건에 사전 합의가 필요 | 부스/조명/관찰 조건 ID 및 마감 | https://www.iso.org/standard/64819.html |
| ISO, 1514:2024 | 도료 시험용 표준 패널 | 기재, 전처리, 도장/경화 기록; 패널과 부품 구별 | https://www.iso.org/standard/85309.html |
| ISO, 2813:2014 | 비텍스처 평면 불투명 도막의 20°, 60°, 85° 광택 측정 | gloss 측정 기하와 단위, 곡면 적용 적합성 | https://www.iso.org/standard/56807.html |
| SAE International, J361_202210 | 자동차 내·외장 재료의 육안 평가 절차; 색각 적합한 관찰자 | 평가자 자격/부스/판정 버전 | https://saemobilus.sae.org/standards/j361_202210-procedure-visual-evaluation-interior-exterior-automotive-trim |
| SAE International, J1545_202112 | 자동차 외장 마감 및 트림의 계측 색차 | 계기/측정법/기준색 | https://saemobilus.sae.org/standards/j1545_202112-instrumental-color-difference-measurement-exterior-finishes-textiles-colored-trim |
| ASTM International, D3134-15(2024) | 비형광 불투명 시편의 색/광택 허용차 설정 지침 | 고객·공급자 승인 한계 | https://store.astm.org/d3134-15r24.html |
| ASTM, E1499-16(2023) | 육안 색 평가자 선정·훈련·자격 | 색각 및 교육 이력 | https://store.astm.org/e1499-16r23.html |
| ASTM, D4086-18(2023) | 조명체·관찰자 메타머리즘의 육안 평가; 각도 의존 효과 시편 및 계측 인덱스 산출은 범위 밖 | 조명 변경 시험, 별도의 효과 마감 절차 | https://store.astm.org/d4086-18r23.html |
| DIN, 6175:2019-07 | 고광택 자동차 단색·효과 도장 허용차; 종전 6175-1/-2 통합 | 공식/각도/목적/허용차 버전, 외관 보충 평가 | https://www.dinmedia.de/en/standard/din-6175/306720112 |
| ASTM, D2244-23 | 작은 계측 색차 및 허용차; 여러 색차 공식, 고객·공급자 합의 | method_id, tolerance_id, 광학 조건 | https://store.astm.org/d2244-23.html |
| ASTM, E2194-14(2025), E2539-25 | 금속 플레이크 및 간섭 플레이크의 다각도 계측 | pigment_class, 각도/방위각 세트 | https://store.astm.org/e2194-14r25.html ; https://store.astm.org/e2539-25.html |
| IATF/AIAG, 자동차 품질 Core Tools | PPAP, MSA, SPC 등; 하위 공급자 요구에도 측정 시스템·교정·변경 관리 항목 존재 | 품질 승인, 측정 시스템 능력, 변경 이력 | https://www.aiag.org/expertise-areas/quality/quality-core-tools ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2016/12/Minimum-Automotive-Quality-Management-System-Requirements-for-Sub-tier-suppliers-2ndEd-rev2.pdf |

[확립] 위 문서의 적용 범위 및 공개된 요지를 확인했다. 일부 표준은 유료라 정밀도 부록·전체 조문은 not found(공개 원문 미확보). 공개 초록만으로 인증 준수 판정을 내리지 않는다. IEC/SEMI/VDA/VDI 이름으로 이 자동차 도장 색상 문제에 직접 적용할 추가 공개 수치 규격은 이번 조사에서 not found. ISO/IEC 17025의 시험실 품질 요구는 Ford 문서 §2.2.12에서 참조되나 색차 한계 자체를 정하는 표준은 아니다. 출처: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf

### 1.2 OEM 승인, 기준판, 라인 검사, 실제 조립의 구별

[관행] Ford의 AAR은 Design Quality 승인 및 전자 문서/실부품 라벨로 관리하며 최종 승인에는 재료 색상·내구 관련 MCDCC도 관련된다. 공급자용 GDCAP의 세부 체크리스트는 공개 PPAP에서 언급하나 본 조사에서 전체 원문과 차종별 색상 한계표는 not found. 출처: Ford (2026), PPAP §2.2.13, p.21, https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf

[관행] BYK의 smart-process 자료는 생산 라인과 차종/색상에 맞춘 측정 조직화, 부품별 검사 위치와 인접 부품 매치, 기준값/한계 관리 및 측정 이력의 소프트웨어 구현 예를 제시한다. p.2 Fig.1의 허용 구간/경고, Fig.2의 organizer, p.3 최근 20개 측정 이력, p.4 Fig.4/5의 색 이동 및 인접 부품 비교를 확인했다. 실제 공장의 행 단위 측정표는 아니다. 출처: BYK-Gardner (2024, 파일 버전 20241031), *smart-process BYK-mac i*, https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_smart-process_BYK-mac_i_EN_20241031.pdf

[제안] 따라서 다음 다섯 객체를 분리한다.

| 객체 | 데이터 및 단위 | 변경의 의미 |
|---|---|---|
| 설계 기준(approved master) | master ID, revision, 소유자/승인 날짜, 도료/마감, 패널 기재/두께 μm, 위치별 스펙트럼·각도별 Lab·외관 한계, 보관 이력 | 승인된 색의 정의가 변경됨. 과거 판정은 소급 수정하지 않는다 |
| 작업 기준(working master) | master와의 연결, 별도 교정/검증 이력, 손상·퇴색·오염 여부, 유효기간 | 기준판 자체의 오차 또는 변경; 제품 변화가 아님 |
| 계측 교정 기준(reference tile) | 인증서, 표준 반사율/좌표 및 U, 계기/기하, as-found/as-left | 계측계 상태를 관찰하는 기준. OEM 고객 합격판과 다름 |
| 생산 부품 | part ID, batch, paint recipe, 기재, 경화 완료, 측정 위치, 인접 부품 ID, 도장 설비 | 부품의 물리 색과 외관 |
| 승인/검사 이벤트 | AAR 상태, 수치 SPC/일상 검사/재검/육안 심사 구분, 판정 규칙 및 당시 버전 | 관측·판정 또는 disposition만 변화; 재도장 시만 새로운 물리 상태 |

표는 모델 제안이다. 산업적 근거: https://www.iso.org/standard/85309.html ; https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_smart-process_BYK-mac_i_EN_20241031.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf

### 1.3 측정 계약: illuminant / observer / viewing geometry / coordinates

| 필드 | 현장 수집 방법(제안) | 적용 근거 |
|---|---|---|
| 계산 조명체 s | D65 등 계약상의 S_s(λ), 상대 분광분포, 버전; 기기 설정 덤프 | https://www.iso.org/standard/77215.html ; https://cie.co.at/datatable/cie-standard-illuminant-d65 |
| 물리 조명 | 라이트부스/광원 ID, 시험편 위치에서 분광복사계로 SPD, 조도계 lx, 시각·램프 상태; 두 위치의 차이 포함. CCT(K)만 저장하지 않음 | https://www.iso.org/standard/64819.html ; https://saemobilus.sae.org/standards/j361_202210-procedure-visual-evaluation-interior-exterior-automotive-trim |
| 표준 관측자 o | CIE 1931 2° 또는 1964 10° 등색함수 지정; 실제 평가자 ID와 다른 필드 | https://www.iso.org/standard/74164.html |
| 단색 기하 g | 계약에 맞는 45:0/0:45 또는 d:8, SCI/SCE; 정반사 성분 포함 여부, 구경(mm), 평면/곡면 및 위치 | https://saemobilus.sae.org/standards/j1545_202112-instrumental-color-difference-measurement-exterior-finishes-textiles-colored-trim ; https://sensing.konicaminolta.eu/mi-en/solutions/automotive/coatings |
| 효과 기하 | 입사각 θ_i, 관찰각 θ_v, 상대 방위각 φ, 정반사 기준각 γ(°), 부품 법선과 헤드 방향. 동일 γ라도 다른 입사조건이면 다른 키 | https://store.astm.org/e2194-14r25.html ; https://store.astm.org/e2539-25.html ; https://www.byk-instruments.com/en-GB/support/knowledge/white-papers/color/effect-finishes |
| 색좌표 | 원 분광반사율 계수 R(λ,g), 백색 참조, 파장 격자(nm), 적분법; 계산 XYZ/Lab 및 signed Δ | https://www.iso.org/standard/74165.html ; https://www.iso.org/standard/74166.html |
| 육안 조건 | 표준/시험편 배치, 표면 방향, 관찰 거리(mm), 조도(lx), 배경/순응, 평가자 교육·색각, 관찰 시작/끝 | https://www.iso.org/standard/64819.html ; https://store.astm.org/e1499-16r23.html |
| 추가 외관 | gloss(GU 및 기하), DOI, orange peel, sparkle/graininess(계기 고유 지표/버전), 필요 시 실제 인접 부품 간격(mm) | https://www.iso.org/standard/56807.html ; https://www.byk-instruments.com/en-GB/support/knowledge/white-papers/color/effect-finishes |

[관행: 실제 수치] ROUSH Quality Assurance, *Paint Appearance Standard AS-100-1*, Rev.0, 2004-06, §3 및 Table 1은 부품의 노출도에 따라 외관 구역 A/B/C/D를 나누며, 육안 검사 거리 600 mm, 조도 80–125 foot-candle(환산 약 861–1345 lx), SAE J361 조명 및 평가자 자격을 사용한다. 색상 결함 기준은 가시 구역에 따라 달라진다. 이 자료는 오래된 개별 회사 표준으로 현재 모든 OEM에 적용되는 수치는 아니다. 구역별 수치 색차는 프로그램 및 도면 계약에 맡겨야 한다. 출처: https://cdn.mediavalet.com/usva/roush/9r7jHdno4EOHoSfrNbraLQ/bPR6fH3Rh0-_Z_9xDhah4Q/Original/Roush%20Paint%20Appearance%20Standard%20AS-100-1.pdf

[제안] CAD의 표면 영역과 검사 위치·가시 등급을 연결한다. 구역 A의 불합격이 구역 D의 평균값에 가려지지 않게 한다. 샘플링 단위는 부품, 위치, 부품쌍을 구별한다. 검사를 시행하지 않은 위치에는 NULL을 남기고 0 ΔE를 채우지 않는다. 실험실 평면 패널 합격과 실제 조립 곡면의 승인도 별개로 저장한다.

## 2. (b) 지배식과 현장에 맞는 축약

### 2.1 표준 계산의 공통 인터페이스

[확립] 동일 광학 조건에서 시험편과 기준편의 분광반사율로 XYZ를 계산하고 백색 기준을 사용해 CIELAB로 변환한다. 출처: ISO/CIE 11664-3:2019 https://www.iso.org/standard/74165.html ; ISO/CIE 11664-4:2019 https://www.iso.org/standard/74166.html

$$
k=\frac{100}{\sum_\lambda S_s(\lambda)\bar y_o(\lambda)\Delta\lambda},
\quad
(X,Y,Z)=k\sum_\lambda S_s(\lambda)R(\lambda,g)
(\bar x_o,\bar y_o,\bar z_o)(\lambda)\Delta\lambda.
$$

λ는 파장(nm), Δλ는 간격(nm), S_s는 상대 조명체 SPD, R은 무차원 반사율 계수(기기에서 %이면 100으로 나눔), 등색함수는 표준 관측자 o에 따라 선택한다. XYZ는 Y_n=100 상대 척도이다. (X_n,Y_n,Z_n)은 동일 설정의 완전 확산 백색(R=1). 효과 마감 방향성 반사율 계수에 대해 무조건 [0,1]로 잘라서는 안 된다. 예: X-Rite MA-5 QC 자료의 반사율 범위는 0–600%이다. 출처: https://www.iso.org/standard/74165.html ; https://www.xrite.com/-/media/xrite/files/literature/l10/l10-600_l10-699/l10-633-ma-5-qc-sell-sheet-for-automotive/ma-5qc-sellsheet-automotive-en.pdf

$$
f(q)=\begin{cases}q^{1/3}&q>(6/29)^3\\
q/[3(6/29)^2]+4/29&\text{otherwise}\end{cases}
$$
$$
L^*=116f(Y/Y_n)-16,\quad a^*=500[f(X/X_n)-f(Y/Y_n)],
\quad b^*=200[f(Y/Y_n)-f(Z/Z_n)].
$$

L* 명도, a* 적-녹, b* 황-청 좌표, 무차원 색도 척도. 비교 방향을 시험편 2−기준편 1로 고정한다.

$$
\Delta E_{ab}^*=\sqrt{\Delta L^{*2}+\Delta a^{*2}+\Delta b^{*2}},
\quad C_i^*=\sqrt{a_i^{*2}+b_i^{*2}},\quad
\Delta C^*=C_2^*-C_1^*,\quad
\Delta H^{*2}=\max(0,\Delta a^{*2}+\Delta b^{*2}-\Delta C^{*2}).
$$

색상각 h=atan2(b*,a*)를 도(°)로 환산해 [0,360)에서 표현한다. ΔH*는 각도가 아니라 색도 거리 성분이다. 표준 좌표 정의 근거: https://www.iso.org/standard/74166.html ; 실무 벤더 설명: https://www.datacolor.com/wp-content/uploads/2022/03/color_differencestolerances.pdf

### 2.2 기존 고객 규격을 존중하는 공식 어댑터

[확립] ASTM D2244-23은 여러 색차 척도를 다루며 구매·판매 당사자의 허용차 및 계산법 합의를 요구한다. 공식이 달라지면 같은 숫자의 허용차가 같은 색을 의미하지 않는다. 출처: https://store.astm.org/d2244-23.html

기본 신규 단색 프로파일은 CIEDE2000을 추천한다. 선행 보고서 §2.2에 상세 가중함수 및 분기 조건이 있으므로 그대로 재사용하고, 여기서는 수식 인터페이스만 적는다.

$$
D_{00}=\sqrt{\left(\frac{\Delta L'}{k_L S_L}\right)^2+
\left(\frac{\Delta C'}{k_C S_C}\right)^2+
\left(\frac{\Delta H'}{k_H S_H}\right)^2+
R_T\frac{\Delta C'}{k_C S_C}\frac{\Delta H'}{k_H S_H}}.
$$

ΔL', ΔC', ΔH'는 CIEDE2000 정의의 보정된 명도·채도·색상 차이, S_L,S_C,S_H는 위치 의존 가중함수, R_T는 회전 교차항, k_L,k_C,k_H는 무차원 파라메트릭 인자이며 기준 조건에서 1. D는 ΔE₀₀ 척도 단위이며 SI 길이와 다르다. 근거: ISO/CIE 11664-6:2022 https://www.iso.org/standard/82662.html ; 기존 상세 구현 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T107/webgpt.md

[관행] 기존 공장의 CMC/CIE94 방식도 어댑터로 지원할 이유가 있다. Datacolor의 산업용 DataFacts (연도 미기재), *Color Differences & Tolerances—Commercial Color Acceptability*, PDF p.3은 도료·플라스틱에 CMC의 l≈1.4, c=1이라는 사용 예를 제공한다. 섬유의 l=2와 구별한다. 이는 벤더의 관행 설명으로 자동차 OEM별 승인치가 아니다. 해당 벤더 자료와 표준 목록: https://www.datacolor.com/wp-content/uploads/2022/03/color_differencestolerances.pdf ; https://store.astm.org/d2244-23.html

$$
D_{CMC(l:c)}=\sqrt{(\Delta L^*/(lS_L))^2+
(\Delta C^*/(cS_C))^2+(\Delta H^*/S_H)^2},
$$
$$
D_{94}=\sqrt{(\Delta L^*/(k_LS_L))^2+
(\Delta C^*/(k_CS_C))^2+(\Delta H^*/(k_HS_H))^2},
$$
$$
S_L^{94}=1,\quad S_C^{94}=1+0.045C_1^*,\quad
S_H^{94}=1+0.015C_1^*.
$$

CMC의 S_L,S_C,S_H는 CIE94의 것과 다른 기준색 의존 함수이다. l,c는 무차원 명도·채도 배율. CIE94는 위 기준 가중함수 및 k_L=k_C=k_H=1인 조건을 설명한다. Datacolor PDF 이미지에서 D65/10°, 1000 lx, 회색 배경, 인접 배치, 균질 시편, ΔE*ab 0–5, 정상 색각의 기준 조건을 확인했다(텍스트 추출의 100 lx는 이미지와 불일치하므로 사용하지 않음). 출처: https://www.datacolor.com/wp-content/uploads/2022/03/color_differencestolerances.pdf

주의: CMC의 상세 가중함수는 해당 벤더 자료가 제공하지 않으므로 본 보고서에서 인증 구현으로 완성했다고 주장하지 않는다. 실제 계약 규격 구현으로 연결한다. CIE94 및 CMC는 기준편의 위치에 의존하므로 인자 순서를 유지한다. 기존 ΔE94의 허용차를 ΔE00으로 단순 변환하지 않는다. 출처: https://store.astm.org/d2244-23.html ; https://www.datacolor.com/wp-content/uploads/2022/03/color_differencestolerances.pdf

### 2.3 효과 도장: DIN 6175 및 flop/텍스처

[확립] DIN 6175:2019-07은 고광택 단색과 효과 도장 자동차 색차를 함께 다루며, 도료 배치와 차체·부착 부품·보수 도장 등 비교 목적을 구분한다. 공개 미리보기 목차에서 §4(p.5, Table 1 측정 기하), §5.1(p.6, 색차 가중), §5.2(p.8, 각도별 색차 및 Table 2), §5.3(p.9, 목적별 기준), Annex A(p.10, 3각도 경우)를 확인했다. 본문 전체 가중계수/판정 한계는 미리보기가 제공하지 않아 **not found**. 비공식 재판매 사이트의 숫자를 정식 DIN 값으로 입력하지 않는다. 출처: DIN Media https://www.dinmedia.de/en/standard/din-6175/306720112 ; 공개 미리보기 https://www.normsplash.com/Samples/DIN/144348367/DIN-6175-2019-en.pdf

[관행] BYK는 효과 마감에 45° 입사, 정반사 기준 -15°,15°,25°,45°,75°,110°를 측정하는 구성을 소개하며 정반사 근방과 flop 쪽의 차이를 중간각과 구분한다. 간섭색은 -15° 등 추가 기하가 유용하지만 모든 입사각 의존 효과의 측정이 완결된다는 뜻은 아니다. 직접조명 sparkle과 확산조명 graininess도 별도로 측정한다. 출처: BYK-Gardner, *Effect Finishes*, https://www.byk-instruments.com/en-GB/support/knowledge/white-papers/color/effect-finishes ; https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_Multi_angle_Color_Measurement_EN_20221019.pdf

[확립/조건부] 대표적인 산업 flop index는 다각도 명도의 변화를 하나의 지표로 표현한다. 영국 NPL의 산업 공동계측 보고서 Michael R. Pointer (2003), *Measuring Visual Appearance—A Framework for the Future*, NPL COAM 19, §4.3.1, 인쇄 pp.38–40, Figs.22–25에서 Alman의 지표를 설명한다.

$$
FI=2.69\frac{(L^*_{15}-L^*_{110})^{1.11}}{(L^*_{45})^{0.86}}.
$$

각 L*는 해당 정반사 기준각(°)의 CIELAB 명도이고 FI는 수치 지표(무차원). 2.69,1.11,0.86은 해당 경험식의 고정 계수이지 도료 물성값이 아니다. 보고서는 단색의 0, 큰 metallic flop의 15–17, Fig.24의 금속 도장 사례 약 14를 예시한다. 이 범위는 합격 허용차가 아니며, L*45≤0 또는 L*15<L*110이면 해당 실수식은 정의되지 않거나 부적합하므로 OOD로 반환한다. 간섭색의 hue 변화와 텍스처 전체는 FI로 설명할 수 없다. 출처: https://eprintspublications.npl.co.uk/2792/1/COAM19.pdf ; 산업 적용 예: EP4423200A1 (2024 공개), https://patents.google.com/patent/EP4423200A1/en

[제안] 계약에 독립 각도별 한계가 있으면 다음만으로 실행 가능한 축약 게이트를 사용한다. DIN 고유 공식이라고 명명하지 않는다.

$$
D_{i,s,g,z}=F_{\text{contract}}(Lab_{i,s,g,z},Lab_{\text{ref},s,g,z}),
\qquad
r_i=\max_{(s,g,z)\in J_f}D_{i,s,g,z}/\tau_{f,s,g,z}.
$$
$$
A_{\text{inst},i}=\mathbf1(r_i\le1)\prod_{j=1}^{m}\mathbf1(q_{ij}\in I_{fj}).
$$

f는 고객/색/마감/부품/목적 프로파일, z는 측정 구역, J_f는 계약이 요구하는 조명체·기하·구역 집합, τ는 양수 허용차(선택된 색차 척도 단위), r은 무차원. q는 별도 gloss, texture, FI, signed Δ 등의 지표, I는 그 단위로 정의한 허용 집합, m은 별도 조건 수. 누락된 필수 데이터가 있으면 합격 대신 not evaluated. 인접 부품 비교에서는 reference를 master가 아닌 승인된 실제 부품 ID로 바꿔 별도 행을 만든다. 두 부품이 각각 master에 합격해도 그 부품쌍에 대한 판정은 따로 계산한다.

계약에서 하나의 DIN 집계점수를 쓰면 위 max 규칙 대신 공식 및 집계 계약을 그대로 로드한다. 근거: https://www.dinmedia.de/en/standard/din-6175/306720112 ; https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_smart-process_BYK-mac_i_EN_20241031.pdf

### 2.4 육안 합격률은 수치 색차의 단순 변환이 아니다

[제안] 현장형 최소 모델은 학술 지각 공식에 대한 추가 적합보다 먼저 승인된 경계판을 포함한 독립 이항 라벨을 확보하는 것이다. 프로파일 f, 조명/부스 c, 계측 특징 벡터 구간 b에서 다음 경험 확률을 추정한다.

$$
\hat p_{f,c,b}=\frac{k_{f,c,b}+\alpha}{n_{f,c,b}+\alpha+\beta},
\qquad
V_{ij}\sim \operatorname{Bernoulli}(p_{f,c,b,j}).
$$

k는 훈련에서 육안 수용 응답 수, n은 해당 구간의 유효 응답 전체 수, α,β는 선택적 평활 사전계수(무차원 가상 카운트), j는 관찰자 ID, V는 개별 수용 여부(0/1). 데이터 없으면 미평가; α=β=1을 쓸 경우 이는 가정일 뿐 실측 계수가 아니다. n=0을 임의 50%의 검증값으로 등록하지 않는다. 동일 부품의 반복 관찰은 독립 제품 수가 아니다. 편향된 평가자와 색각/환경 조건은 층화하고 반복·군집 변동을 모델링한다.

이항 수용, 차이 크기, 최종 승인, 측정 시스템의 오판은 서로 다른 목표 변수로 저장한다. FMEA/AMS에 사용할 관찰자 혼동행렬은 독립 판정 기준에 대해 다음으로 산출한다.

$$
P(\hat A=1\mid A_{\rm ref}=0)=N_{01}/(N_{00}+N_{01}),
\quad
P(\hat A=0\mid A_{\rm ref}=1)=N_{10}/(N_{10}+N_{11}).
$$

첫 첨자는 독립 기준(0=불합격,1=합격), 둘째는 검사 결과. 첫째는 false acceptance(FA), 둘째는 false rejection(FR), 각각 조건부 비율이다. HOLD는 별도 범주로 기록하고 확정 disposition과 1차 판정을 구별한다. 불명확한 실제 외관 경계는 독립 전문가 집단의 사전 합의/불확실 상태를 기록한다. 산업 근거: Ford 2026 PPAP pp.13–14 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf ; Minitab Attribute Agreement Analysis https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/attribute-agreement-analysis/what-is-an-attribute-agreement-analysis-also-called-attribute-gage-r-r-study/

## 3. (c) 산업에서 공개한 계수·기기 수치·운전 한계

### 3.1 실무 수치의 종류를 구별한다

| 수치/계수 | 공개 값 및 조건 | 이식할 때의 한계 | 출처 |
|---|---|---|---|
| CMC l,c | 도료·플라스틱 l≈1.4,c=1; 섬유 l=2,c=1이라는 벤더 설명 | 색·마감별 검증 필요, OEM 규격 아님 | https://www.datacolor.com/wp-content/uploads/2022/03/color_differencestolerances.pdf |
| CIE94 | k_L,k_C,k_H=1 기준 조건, S_C=1+0.045C*, S_H=1+0.015C* | ΔE00 값으로 변환 금지. 섬유 예의 k_L=2를 도장 기본값으로 쓰지 않음 | https://www.datacolor.com/wp-content/uploads/2022/03/color_differencestolerances.pdf |
| DIN 6175:2019 실제 계수·고객 한계 | not found(정본 Table 2와 관련 한계 미확보) | 공개 목차만으로 수치 구현 금지 | https://www.dinmedia.de/en/standard/din-6175/306720112 ; https://www.normsplash.com/Samples/DIN/144348367/DIN-6175-2019-en.pdf |
| flop index | 2.69, 1.11, 0.86; 단색 0, 강한 금속 효과 사례 15–17 | 방향성 명도 경험식; 펄의 색상 변화/합격확률 아님 | https://eprintspublications.npl.co.uk/2792/1/COAM19.pdf |
| ROUSH 조명·거리 | 80–125 fc, 600 mm; 2004 특정 표준 | 현장 부스 실측, 다른 고객 조건에 적용하지 않음 | https://cdn.mediavalet.com/usva/roush/9r7jHdno4EOHoSfrNbraLQ/bPR6fH3Rh0-_Z_9xDhah4Q/Original/Roush%20Paint%20Appearance%20Standard%20AS-100-1.pdf |
| Ford 변수 Gauge R&R 기준 | %Tolerance <10% 수용, 10–30% STA 협의, >30% 불수용 및 개선 | PPAP 적용 맥락; ΔE 허용차가 아님 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf pp.12–13 |
| Ford 시험 최소 규모 | 변수형 10부품×3작업자×3회; 속성형 50부품×3작업자×3회 | 대표성/경계/독립 참조 확보 필요; 색상별 전체 모집단 성능 아님 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf pp.13–14 |
| Ford 속성 Gauge R&R | 계측 가능한 특성의 κ>0.75 요구/권고 문맥, guard band로 양품 배제 시 예외 검토 | 외관 전문가 합의와 동일 척도라고 단정하지 않음; 처리량 손실 같이 평가 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf p.13 |
| 도료 배치/분무→색 상태 변화의 시간상수, 마감별 판정 확률 계수, 타일 노화·계기 드리프트/정비 회복계수 | not found(독립 제품·계기·개입이 동시에 측정된 공개 자료) | 공장 자체 교차 실험으로 식별해야 함 | https://www.aiag.org/expertise-areas/quality/quality-core-tools ; https://www.byk-instruments.com/en-GB/support/knowledge/white-papers/color/effect-finishes |

### 3.2 계측 벤더 사양은 검사 정책의 비용과 유효영역에 연결한다

| 항목 | X-Rite MA-5 QC (자동차용 자료) | BYK-mac i COLOR / 23 mm 계열 | 해석 |
|---|---|---|---|
| 광학 구경 | 12 mm | 23 mm 모델 | 표면 곡률 및 검사 위치에 맞는 선택 |
| 파장·간격 | 400–700 nm, 10 nm | 400–700 nm, 10 nm | 기기 내부 계산과 표준 적분 그리드 구별 |
| 측정시간 | 2.5 s | <4 s | 센서의 단일 측정 사양, 전체 takt/검사 서비스 시간 아님 |
| 백색 반복성 | 0.02 ΔE* 단기 | 0.01 ΔE* (연속 10회 백색 타일) | 실제 작업자/재배치/곡면 포함 분산 아님 |
| 기기 간 일치 | 평균 0.18 ΔE* (BCRA 타일) | 평균 회색 BCRA II <0.10 ΔE*, 유색 <0.25 ΔE* | 서로 다른 검증 표본·통계량; 일치 성능의 직접 순위 금지 |
| 운영 환경 | 10–40°C, 35°C에서 RH 85% 비응축 | COLOR 모델 10–42°C 운전, 35°C에서 RH 85% 비응축; 10–40°C 범위의 온도 독립성 벤더 주장 | 응축/허용범위 밖은 INVALID; 측정 전 조건 기록 |
| 교정 관련 간격 | 내부/외부 백색 교정 21일 | COLOR 모델 교정 간격 3개월 사양 | 해당 모델의 지침, 드리프트 주기 또는 정비 소요시간의 실측값이 아님 |

표의 모든 수치는 제조사 공개 기술 자료에 한정한다. X-Rite (2019, 자동차용 MA-5 QC sell sheet, pp.1–2), https://www.xrite.com/-/media/xrite/files/literature/l10/l10-600_l10-699/l10-633-ma-5-qc-sell-sheet-for-automotive/ma-5qc-sellsheet-automotive-en.pdf ; BYK-Gardner 제품 페이지(발행일 미기재), https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2 ; https://www.byk-instruments.com/product/bykmac-i-23-mm/01t5I0000023DAIQA2

X-Rite 자료 p.1의 단색/메탈릭/펄 혼합 196 도장색 시험에서 0.16 dE 안의 반복성 95% 초과라는 제조사 성능 주장이 있다. 마감별 표본 분포, 독립 인증값, 개별 반복 횟수 및 마감별 오차 원시표는 **not found**. 이를 0.16의 표준편차 또는 실제 불량 검출률로 해석하지 않는다. 출처: 위 MA-5 QC 기술 자료 p.1.

[관행] X-Rite NetProfiler 지원 문서는 연간 인증 사이 월별 확인을 설명한다. 이것은 그 서비스가 지원하는 계기/운영 계약의 사례로, MA-5 QC를 비롯한 모든 모델에 자동 적용되는 의무가 아니다. 출처: https://www.xrite.com/service-support/product-support/scanning-instruments/categories/training/categories/formulation-and-quality-assurance-software/netprofiler-software

[제안] 공통 엔진에서는 check, clean, calibration, adjustment, repair를 서로 다른 event_type으로 둔다. 교정 전 검사 잔차(as-found), 작업 내역, 교정 후 잔차(as-left), 사용 중지 시작/완료, 재검해야 할 과거 lot 범위를 기록한다. 교정 주기 도래는 상태 전이 트리거일 뿐, 편향을 임의 증가시키거나 0으로 초기화할 근거가 아니다. 해당 기기의 정비 소요시간과 실제 후속 불량 감소의 일반값: **not found**.

### 3.3 측정 시스템을 별도로 추정하는 최소식

[제안] 한 부품 i, 위치 z, 기하 g, 계기 q, 작업자 j, 반복 r의 Lab 관측을 다음처럼 둔다.

$$
\mathbf y_{izgqjr,t}=\mathbf x_{izg,t}
+\mathbf b_{qg,t}+\mathbf a_{jg}
+\mathbf p_{izgqjr}+\boldsymbol\epsilon_{qg,r}.
$$

x는 독립 기준 조건에서의 잠재 색좌표, y는 관측, b는 기기의 시간가변 편향, a는 작업자 관련 효과, p는 재배치·기하 불일치, ε는 동일 위치 단기 반복오차. 각각 Lab 3차원 좌표 단위. 위치 간 실제 제품 변화는 x에 속하며 p와 구분한다. 같은 master/타일을 여러 계기로, 같은 부품을 작업자·반복 교차로 측정해 식별한다.

독립·영평균 오차를 가정한 단일 signed 좌표에 대해서만 다음 합산을 적용한다.

$$
\sigma_{\rm GRR}^2=\sigma_{\rm repeat}^2+\sigma_{\rm appraiser}^2+
\sigma_{\rm interaction}^2,\qquad
\sigma_{\rm obs}^2=\sigma_{\rm part}^2+\sigma_{\rm GRR}^2.
$$
$$
\%GRR_{\rm tol}=100\frac{6\sigma_{\rm GRR}}{USL-LSL},\quad
\%GRR_{\rm study}=100\frac{\sigma_{\rm GRR}}{\sigma_{\rm obs}}.
$$

σ는 동일 측정 특성의 표준편차, USL/LSL은 양측 규격한계, 분모는 허용 폭 또는 총 연구 표준편차. 작업자와 부품 교호작용, 시간/계기 차이를 추정 대상에 추가할 경우 교차/중첩 설계에 맞춘다. %Tolerance와 %Study variation을 섞지 않는다. Ford 문서는 둘 다 보고하도록 하고 단측 허용차의 기하 치수(0 하한)와 진정한 한쪽 규격(평균과 한계 차이)을 서로 다른 분모로 취급한다(pp.12–13). 따라서 ΔE≥0인 색차 지표에 어떤 공식을 적용하는지는 측정 시스템 계약에 명시한다. 위 식의 근거: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf ; https://www.aiag.org/expertise-areas/quality/quality-core-tools

편향이 있으면 GRR만 작아도 부정확할 수 있다. 시간 상태 b의 예시 모델:

$$
b_{q,t+1}=b_{q,t}+v_q\Delta t+\eta_{q,t},
\qquad b_{q,t_m^+}=b_{q,t_m^-}-\delta_m .
$$

v는 좌표 단위/s, η는 해당 틱의 무작위 변동, δ_m은 실제 정비 후 확인된 편향 변화, t_m은 정비 완료시점. Δt는 s. 공통 v 또는 δ_m 분포는 **not found**이며 정비 라벨과 기준 타일 이력으로 추정한다. 산출물의 실제 색 변화 x에는 계기 교정 δ_m을 넣지 않는다. 도장 설비 정비는 반대로 이후 생산품의 x 생성 과정에 영향을 줄 수 있는 별도 개입이다.

### 3.4 가드밴드의 실무 근거와 위험

[관행] Ford PPAP의 공정능력 관련 100% 검사 보상 예에서는 한쪽 한계에 GRR 표준편차의 3배를 가감하고, 양측 허용에서는 양쪽에서 각각 GRR 허용폭의 절반을 좁힌다(pp.19–20). 이는 지정된 공정능력/선별 맥락이지 자동차 색상 전체에 3σ를 의무화하는 규정이 아니다. 출처: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf

[제안] 한쪽 색차 한계 τ에 대해 측정 불확도 U_D와 적용 고객의 의사결정 규칙을 입력한다.

$$
\text{PASS}: \hat D+U_D\le\tau;\qquad
\text{FAIL}: \hat D-U_D>\tau;\qquad
\text{HOLD}: \text{otherwise}.
$$

D, τ, U_D는 동일 색차 척도. 이 규칙은 명시적으로 선택한 보수적 예이며 법정 유일 규칙은 아니다. 불확도에는 기준판·계기·측정조건 영향을 포함해야 하며 D는 비선형이므로 Lab 공분산을 이용한 불확도 전파/Monte Carlo 또는 독립 반복 비교를 사용한다. 여러 각도에서 각각 95%라고 해서 전체 판정이 95%라는 뜻은 아니므로 합동 분포 또는 보수적인 공동 위험 예산을 사용한다. 근거: JCGM 106:2012 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; Ford 위 문서.

### 3.5 적용 중지·재검증 조건

| 조건 | 처리 |
|---|---|
| 기준판 개정, 고객 계약 또는 공식 변경 | 새 profile revision. 과거 데이터와 계약 구분. https://store.astm.org/d2244-23.html |
| 계기 유효 교정·환경 벗어남, 비정상 접촉/곡률, 헤드 방향 오류 | invalid 또는 별도 검증 후 사용. https://www.xrite.com/-/media/xrite/files/literature/l10/l10-600_l10-699/l10-633-ma-5-qc-sell-sheet-for-automotive/ma-5qc-sellsheet-automotive-en.pdf |
| 조명 변경 및 메타머리즘 | 스펙트럼으로 재계산하고 필요한 육안 시험. ASTM D4086은 gonioapparent를 제외. https://store.astm.org/d4086-18r23.html |
| 높은 방향성·간섭색·텍스처 | 기하/광택/효과 측정 추가, 단일 ΔE에서 육안 확률 외삽 금지. https://www.dinmedia.de/en/standard/din-6175/306720112 ; https://www.byk-instruments.com/en-GB/support/knowledge/white-papers/color/effect-finishes |
| 표준 CIE94 조건과 크게 다른 큰 색차, 비균일 시편 | 공식 계산값과 수용 확률의 검증 범위 분리. https://www.datacolor.com/wp-content/uploads/2022/03/color_differencestolerances.pdf |
| 단색용 구경/적분구 방식에서 효과 도장 다각도로 전환 | 별도 기기·기하에 대해 MSA 및 참조 실험 재실행. https://sensing.konicaminolta.eu/mi-en/solutions/automotive/coatings ; https://store.astm.org/e2539-25.html |

## 4. (d) 공개 참조판, 관찰자 합의, 독립 불확도 및 원자료의 실제 위치

중요한 구분: 교정용 타일의 반사율 인증값, 도료 벤더가 표시한 효과 시편의 색차, OEM이 승인한 실물 기준판, 동일 시편에 대한 독립 육안 투표는 다른 종류의 자료이다. 아래는 어떤 자료가 실제 공개되어 있고 어떤 검증에 쓸 수 있는지의 목록이다.

### 4.1 산업계와 국가계측기관의 공개 자원

| 자료/저자·연도·발행처 | 실제 표·그림/파일 위치 | 확보 가능한 값과 한계 | 원문 URL |
|---|---|---|---|
| Michael R. Pointer (2003), NPL COAM 19 | §4.3.1 Figs.22–25, 특히 Fig.23 단색·metallic·pearl의 hue 대 정반사 기준각, Fig.24 금속 명도/flop | 방향성 변화 비교, 숫자 원표/패널 ID/관찰자 개인투표/시편별 U not found | https://eprintspublications.npl.co.uk/2792/1/COAM19.pdf |
| EURAMET EMRP xD-Reflect IND52, 컨소시엄 최종 공개 요약(2017) | final summary p.5, objectives 10,12 등 | 간섭 안료 측정 기하 최적화, 세라믹/광택/효과 참조 시편의 개발 및 산업계 협력. 실제 구매/대여 및 각 표준판 인증서 공개 경로 not found | https://www.euramet.org/Media/docs/EMRP/JRP/JRP_Summaries_2012/Industry_JRPs/IND52_Publishable_JRP_Summary.pdf |
| xD-Reflect BRDF data, 산업계/계측 프로젝트 공개 사이트 | 목록의 interference 및 metallic-effect XLSX 링크 | 목록 기준 간섭 5개, 금속 효과 10개. 제공자는 예시용이며 U를 제공하지 않는다고 명시. 보편 참조값 아님 | https://www.xdreflect.eu/brdf-data/ |
| ChromaFlair 330 Magenta-Gold | 간섭 효과 XLSX 링크 | 각도/파장별 BRDF 파일 후보; 파일 직접 조회 실패, 셀/단위/값 확인 not found | https://www.xdreflect.eu/wp-content/uploads/2016/05/Chromaflair-330-Magenta-Gold..xlsx |
| Stapa IL Hydrolan 2154 Silver Dollar | metallic-effect XLSX 링크 | 위와 동일, 원 파일 바이트 확보 못함 | https://www.xdreflect.eu/wp-content/uploads/2016/05/Stapa-IL-Hydrolan-2154-Silver-Dollar..xlsx |
| Strothkämper, Ferrero, Koo 등 (2017), *Applied Optics* 56(7), 1996–2006 | 논문 및 Data File 1 (CSV, 111 KB 표기) | 6 국가계측기관+2 대학의 확산 세라믹 분광반사율 계수 및 불확도 비교, 380–780 nm; 파일 다운로드 조회 실패. 도장 부품/육안 라벨 아님 | https://doi.org/10.1364/AO.56.001996 ; https://opg.optica.org/ao/abstract.cfm?uri=ao-56-7-1996 ; https://opg.optica.org/ao/viewmedia.cfm?seq=d001&uri=ao-56-7-1996 |
| Cooksey, Nadal, Allen, Hauer, Höpe (2015), *Applied Optics* 54(13), 4006–4015, NIST/PTB | Tables 2–3, 0:45 분광반사율 불확도 성분 | 백색 무광 세라믹·PTFE에 관한 독립 계측, 도장 효과 패널의 U와는 다름 | https://opg.optica.org/ao/abstract.cfm?uri=ao-54-13-4006 |
| BYK-Gardner (2022, 파일 버전), effect finishes | PDF p.3의 signed 색차와 효과 지표 표, 사례 사진 | 동일 자료의 색과 효과 차이 비교; 절대 Lab, 개별 투표, U, 시편별 원스펙트럼 not found | https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_Multi_angle_Color_Measurement_EN_20221019.pdf |
| BYK-Gardner (2024, 파일 버전), smart-process | pp.2–4, Figs.1,2,4,5 | 측정 위치/인접 부품 및 생산 데이터 관리 사례; 전체 행 단위 현장 SPC/정비 데이터 not found | https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_smart-process_BYK-mac_i_EN_20241031.pdf |
| Ford Design Quality, eAAR/GCMS | Ford PPAP §2.2.13 p.21, GCMS 경로 | 승인 라벨과 기준판 제도, 실물 고객 마스터의 인증값과 개별 투표는 공개 확인 not found | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf ; https://www.gcms.ford.com/GCMSUiWeb/authenticatePre.do |

BRDF f_r의 표준적인 정의를 모델 인터페이스에 넣으면 입사 방향의 미소 조도 dE_i로부터 반사 방향의 복사휘도 dL_r에 대한 비율 f_r=dL_r/dE_i, 단위 sr⁻¹이다. 분광반사율 계수 R과 BRDF를 동일 수치로 취급하지 않는다. 완전 확산 반사체 기준에 대한 방향 반사율 계수와의 변환은 데이터 파일의 정의와 조명/검출 입체각에 맞춰야 한다. 파일의 메타데이터와 단위를 확인하기 전에는 직접 변환하지 않는다. 근거: https://www.xdreflect.eu/brdf-data/ ; https://eprintspublications.npl.co.uk/2792/1/COAM19.pdf

[확립: 별도 계측 불확도] Cooksey 등(2015) Tables 2–3에서 예시로 PTB의 입사·검출 각도 불확도 0.2°씩, 파장 0.2 nm, NIST STARR의 입사·검출 각도 0.06°씩, 파장 1 nm 등 계기별 불확도 성분이 보고된다. STARR의 백색 세라믹 반사율 계수 확장불확도 예 0.0039(450–1100 nm), PTFE 0.0041(405–1100 nm), k=2이다. 이는 상대 %나 ΔE가 아닌 절대 반사율 계수의 무차원 불확도이며 전체 도장 색의 반복성 숫자로 사용하면 안 된다. 원문: https://opg.optica.org/ao/abstract.cfm?uri=ao-54-13-4006

### 4.2 실제 벤더 숫자를 사용하는 작은 회귀 시험

BYK effect finishes PDF p.3 표의 일부 signed 성분을 전사하면 중간각 45°의 (ΔL*,Δa*,Δb*)=(-0.10,+0.05,0.00), 110°의 (+0.69,-0.11,-0.89)이다. 이 값에서 본 보고서가 독립적으로 계산한 ΔE*ab은 각각 0.1118, 1.1315(반올림)이다. 두 각도의 벡터와 크기를 모두 저장하는 회귀 시험으로 사용할 수 있다. 같은 표에 15° sparkle 차이 7.85, diffuse graininess 차이 3.81이 표시된다. 효과 지표와 ΔE를 합산하지 않는다. 절대 Lab가 없어 이 signed 값만으로 ΔE00을 구할 수 없고, 실제 고객 합격/불합격 및 불확도도 **not found**. 이미 값을 본 사례이므로 held-out 물리 검증으로 부르지 않는다. 출처: https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_Multi_angle_Color_Measurement_EN_20221019.pdf (p.3, 페이지 이미지 확인).

### 4.3 마감별 관찰자 합의: 확보된 것과 미확보된 것

| 마감 | 이번 산업계 조사에서 확인한 측정·승인 자료 | 독립 관찰자 이항 합의/실제 수용률·표본별 U |
|---|---|---|
| 단색 | NPL Fig.23, ROUSH 외관 구역 및 Ford 전문가 합의 절차 | 동일 시편의 개별 원투표와 색좌표/추적성 U가 결합된 공개 원표 not found |
| metallic | NPL Fig.24, xD-Reflect metallic 자료 목록, BYK 각도별 벤더 예제 | 마감별 평가자 내/간 κ, FA/FR 및 패널별 U not found |
| pearl/interference | NPL Fig.23, xD-Reflect interference 목록, 다각도 기하 절차 | 다조명·다각도·개별 이항 투표 및 패널별 U not found |

근거: https://eprintspublications.npl.co.uk/2792/1/COAM19.pdf ; https://www.xdreflect.eu/brdf-data/ ; https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_Multi_angle_Color_Measurement_EN_20221019.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf

교차 확인: 선행 일반 보고서에서 이미 분석한 Gómez 등(2016), *Color Research & Application* 41(4), 384–391은 전체 마감 합산 관찰자 내 STRESS 23.65, 관찰자 간 28.25, 공개 원고 Fig.6의 마감별 대표 사례를 제공한다. 이는 지각 차이의 척도 일치 지표이며 이항 합의율/κ가 아니다. 마감별 전체 이항 합의표 부재라는 결론을 바꾸지 않는다. 출처: https://doi.org/10.1002/col.21964 ; https://upcommons.upc.edu/server/api/core/bitstreams/adf7de5b-6c29-482c-a83b-0d80b0495f1b/content ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T107/webgpt.md

### 4.4 MSA 소프트웨어의 실무 방식과 정확한 분모

[관행] Minitab의 Attribute Agreement Analysis 공개 교육 예제는 인쇄 직물 50개, 평가자 4명, 무작위 순서 2회 반복 및 표준 판정을 갖춘 데이터(TextilePrintQuality.MWX)와 결과를 제공한다. 각 평가자의 반복 일치 86–100%, 표준과 일치 82–94%, 전체 평가자 일치 37/50=74% 등의 결과를 보여 준다. 도장 부품 자료가 아니라 분석 도구와 분모의 시험용이다. 출처: Minitab (발행일 미기재), 공식 소프트웨어 도움말의 Example 및 결과 표, https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/attribute-agreement-analysis/before-you-start/example/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/attribute-agreement-analysis/what-is-an-attribute-agreement-analysis-also-called-attribute-gage-r-r-study/

[제안] N개 고유 부품을 J명 평가자가 R회 판정하는 설계에서 반복/평가자간/참조 일치의 분모를 따로 명시한다.

$$
W_j=\frac{1}{N}\sum_{i=1}^N\mathbf1(V_{ij1}=\cdots=V_{ijR}),
$$
$$
B=\frac{1}{N}\sum_{i=1}^N\mathbf1(\text{모든 }J R\text{ 판정이 동일}),
\quad
C_j=\frac{1}{N}\sum_{i=1}^N\mathbf1(\forall r,\ V_{ijr}=A_{{\rm ref},i}).
$$

W_j는 평가자 내 반복성, B는 모든 평가자 및 반복의 일치, C_j는 해당 평가자의 모든 반복이 독립 기준과 일치한 부품의 비율. 부분 결측은 분모를 변경하고 건수를 같이 제시한다. 평가자쌍 일치율과 다르며 독립 부품 수 N을 J×R만큼 부풀리지 않는다. 두 평가자/표준의 우연보정 κ=(p_o−p_e)/(1−p_e)에서 p_o는 동일 판정의 비율, p_e는 각 평가의 주변범주 비율 곱의 합; 이항이면 p_e=p_1p_2+(1−p_1)(1−p_2). p_e=1이면 NA이다. 다평가자 및 반복에 대해 적용하는 κ 변형은 도구 및 계산 버전을 명시한다.

Ford의 양측 한계 MSA 도식은 정상 분포를 그대로 무작위 추출하기보다 경계 및 외측 시편을 의도적으로 포함한다(p.14). 외관처럼 연속 참값으로 정의할 수 없는 경계는 전문가 합의로 정할 수 있다. 따라서 이 MSA 자료에서 얻는 agreement와 실제 생산 결함률은 별개이다. 출처: Ford (2026), PPAP p.14, https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf

## 5. (e) Held-out 검증: 입출력, 사전 계약 및 정비 시간

### 5.1 공개 자료를 이용한 두 수준의 독립 검증

현재 검색에서 제조 현장의 전체 입력 시간 이력(도장/계기/검사 정책 개입), 독립 참조 계측 및 마감별 육안 승인 라벨까지 결합한 공개 데이터는 **not found**. 그러므로 공개 숫자 검증과 현장 전향 검증을 별도로 정의한다.

**검증 H0 — 독립 계측의 스펙트럼 참조 데이터**

- 자료: Strothkämper 등(2017) Data File 1 CSV, https://opg.optica.org/ao/viewmedia.cfm?seq=d001&uri=ao-56-7-1996 ; 논문 https://doi.org/10.1364/AO.56.001996 . 실제 CSV 바이트를 읽지 못했으므로 이하 프로토콜은 조건부이다. 데이터 열/랩 ID/U 정의를 확인해야 한다.
- 입력 이력: 데이터 담당자가 독립 실험실 한 곳의 전체 결과를 은닉하고 나머지 실험실의 동일 세라믹·기하·파장 반사율 및 불확도를 입력한다. 파장별 값은 한 측정 이벤트의 스펙트럼이며 파장 순서를 물리 시간으로 해석하지 않는다. 시뮬레이터에는 시편 ID를 순차 주입한다.
- 예측 관측량: holdout 실험실의 R(λ)와 합성 XYZ/Lab(계약 조명체 및 관측자), 불확도. 비교 실험실의 측정값을 훈련에 섞지 않는다. 가중 평균을 사용할 경우 랩간 상관/공통 참조를 확인한다.
- 오차: RMSE_R(절대 반사율 계수, 무차원), MAE_Lab(좌표 단위), ΔE00 오차(ΔE00 단위). 공통 색 계산 검증이며 자동차 합격/정비 검증이 아니다.
- 사전 허용: 독립성 및 같은 coverage factor가 확인될 때 예측 및 참조의 확장불확도 U_pred,U_ref로 E_n=(pred−ref)/sqrt(U_pred²+U_ref²) 정의, |E_n|≤1을 호환성의 예비 목표로 계약한다. 상관 c가 있으면 분모 제곱에 −2c(확장척도로 일치시킨 공분산)를 포함한다. R 범위·파장별 기준을 사전 고정하고, 잘 맞는 파장만 사후 선택하지 않는다. 색차 정확도 목표는 측정 용도와 별도 계약한다. 적합성 위험 근거 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; 실험실 비교 근거 https://doi.org/10.1364/AO.56.001996 .
- 결과: not found(원 파일 미확보, 예측 미실행). 확산 세라믹의 결과를 광택 도장의 검증 완료로 승격하지 않는다.

**검증 H1 — 효과 마감 각도 보간의 독립 holdout**

- 자료: xD-Reflect BRDF 목록의 금속 효과 및 간섭 효과 XLSX, https://www.xdreflect.eu/brdf-data/ . 다운로드 및 메타데이터 판독이 선행조건. 예시용이며 U 미제공이라는 명시를 유지한다.
- 입력 이력: 각 마감별로 원자료 파일에 존재하는 입사/측정 기하 중 일부만 모델에 제공한다. 사전에 각 시편 또는 안료 계열 전체를 홀드아웃 그룹으로 분리하고, 그 내부에서도 미리 지정한 관측 기하의 결과를 은닉한다. 임의 γ 정렬을 실제 시간 변화라고 부르지 않는다. 예측은 누락된 기하에 대한 f_r 또는 R, 계산 가능한 경우 Lab/색차.
- 제안 모델: 관측 기하 간 단조성은 강제하지 않는 구간별 선형 보간을 baseline으로 하고, 효과 도장 모델 후보가 이를 개선하는지 비교. 간섭 안료에서 스펙트럼 이동이 있는 경우 보간이 실패할 수 있으므로 외삽을 막는다.
- 오차 단위: BRDF의 MAE(sr⁻¹, 파일 정의 확인 후), 반사율 MAE(무차원), 각도별 ΔE00 오차(변환에 필요한 참조/조명/관측자가 확인된 경우). 허용차 ε는 실제 구매자 각도 허용차 τ_g와 모델 오차 예산으로 사전에 설정한다. U 미제공이면 공학적 재현 오차만 평가할 수 있고 독립 계측 추적성/합격 보증은 불가하다.
- 결과: not found(파일 직접 조회 실패, 실물 패널 인증서 및 U 미제공, 미실행). BYK p.3의 이미 알려진 표는 단위·방향의 회귀 시험이지 이 holdout이 아니다.

### 5.2 현장용 전향적 holdout H2 — 진짜 제품 변화와 검사 변화의 분리

[제안] Ford의 변수·속성 MSA 최소 시험 규모를 출발점으로, 단색/metallic/pearl을 서로 다른 층으로 모집한다. 실제 공장 승인 책임자가 기준판 및 경계판을 먼저 지정하고, 모델 팀과 독립인 계측팀/육안 평가팀이 결과를 보관한다. 단색/효과를 섞은 총 κ가 아니라 각 층의 지표를 기록한다. 출처: Ford (2026) PPAP pp.12–14, https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf

**사전등록 데이터 계약**

1. 훈련 시편/날짜/도료 배치/계기와 holdout의 그룹을 분리하고 master revision을 고정한다. 서로 같은 판에서 잘라낸 조각이 다른 팔로 흩어지지 않게 한다.
2. 훈련에서 계기 편향/분산, 재배치 효과, 육안 경계 및 실제 서비스 시간을 추정한다. 실제 생산 감사 표본의 포함 확률 π_i와 MSA용 경계판 표본은 구분한다.
3. Holdout 모델 입력에 노출되는 것은 사전에 알고 있는 레시피, 생산 이벤트, 계기 상태, 교정 예정/시행 라벨, 자원, 승인 프로파일, 운영 계측값(정책상 이용 가능할 경우)이다. 참조 계측 및 독립 라벨은 예측 종료 후 해제한다.
4. 다음 두 시험을 분리한다. A: 계기 측정 예측 시험(해당 미래 운영계측 결과도 은닉); B: 검사 의사결정 시험(운영계측을 입력으로 허용하되 독립 실제 품질/승인 결과는 은닉). 같은 색을 입력·출력으로 삼는 항등 회귀를 막는다.
5. 정비 개입은 안전 승인된 교정/교체 또는 계획된 도장 정비를 사용한다. 시험만을 위해 승인된 생산에 결함을 발생시키지 않는다. 같은 보관 시편 재측정은 계기 개입 효과를 식별하는 통제 사례이다.

| 사건/예시 입력 시점(아래 시간은 설계안) | 모델이 받는 입력 역사 | 은닉 참조 결과 | 예측 관측량 |
|---|---|---|---|
| t=0 s | 승인 master M1, 정상 레시피, 계기 q1, 검사 계획 P0, 가용 자원 | M1의 독립 검증 및 기록 | 유효 상태, 좌표/기하, 검사 가능 |
| t=600 s | 같은 보관 시편들의 반복·재배치, 평가자/계기 변경 | 독립 분광계 결과 및 반복 육안판정 | y, D, 반복/재현 차이, κ/FA/FR |
| t=1200 s | q1 check 경고(운영 계측값은 B에서만 입력), 도장 조건 유지 | 기준 타일 as-found 및 독립 부품 재측정 | drift/invalid 및 재검 큐 |
| t=1500–1800 s | 예시 300 s 계기 정비 자원 예약, 작업 종류 라벨 | 실제 시작/완료·as-left, 보관 패널의 독립값 | 점유 s, 대기, 계기 편향 변화, 실제 제품 불변 |
| t=2400 s | 계획된 도장 설비 작업 또는 대조군 이벤트 | 작업 전후 독립 생산 표본/레시피와 실제 점유 | 이후 부품 x 및 D의 변화, 처리량 |
| t=3600 s | 검사 계획 P1 적용(포함 확률/가드밴드 변경), 나머지 조건 고정 또는 명시 | 무작위 독립 감사, 실제 출하/재작업 | 검사율·FA/FR·품질과 비용 |
| t=7200 s | 시험 종료, 모든 자원/WIP/미완료 기록 | 독립 감사 최종 결과·실제 승인 | 양품 및 출하, WIP, 유지보수 효과 |

모든 시간은 실측이 아니라 입력 이력을 설명하는 가상 테스트 계약이다. 실제 H2에서는 현장 이벤트 로그의 시작/끝을 사용한다. 300초는 정비 벤더 표준값이 아니다. 시간 히스토리와 관측이 없는 현재 실행 결과는 not found.

### 5.3 예측 오차와 합격 목표를 결과 전에 정한다

| 평가 목표 | 정의, 단위 및 분모 | 사전 계약(제안, 규격 수치 아님) |
|---|---|---|
| 계측 좌표 | RMSE_L=sqrt(Σ(yhat_L−y_L^ref)²/N), a,b 동일; N 독립 유효 부품-위치-기하 수, Lab 좌표 단위 | 마감/기하별 좌표 오차 예산 및 U_ref 설정 |
| 색차 예측 | MAE_D=Σ(abs(Dhat_i−D_i^ref))/N, 선택 ΔE 척도 단위 | 예를 들어 ε_D=0.2τ_g를 공학적 설계 목표로 계약; 실제 구매자 위험/오차예산이 우선. U_ref>ε_D/2면 참조법 개선·보류 논의 |
| 계기 정비 효과 | Δb=(평균 운영값−참조값)_post−(평균 운영값−참조값)_pre, 좌표 단위 | 독립 계기로 동일 보관 시편이 실제 변하지 않았음 확인; 전후 교차계측 |
| 실제 도장 효과 | ΔD_ref=D_ref,post−D_ref,pre, ΔE 단위; 배치·색·마감 층화 | 독립 참조로 사전 목표 및 생산 용량의 tradeoff |
| 육안 확률 | Brier=Σ(p_i−V_i)²/M, M 유효 독립 라벨 응답 수, 무차원 | 훈련에서 동결한 기준모델보다 나은지 및 마감별 calibration 확인 |
| 오판 | FA 및 FR §2.4, 분모는 독립 불합격/합격 수 | 허용 상한 및 단측 신뢰수준 고객 합의; HOLD 별도 |
| 검사 대기·정비 시간 | MAE_T=Σ(abs(That−T_obs))/K, s/이벤트, K 유효 작업 수 | 시간 기록 분해능과 공장 takt 기준으로 ε_T 사전 정의 |
| 양품 처리량 | 독립 합격 후 완료 수 / 시간(h), 부품/h; 미검사 추정은 표본 설계 명시 | 정책 비교 시 실제 불량률 개선 및 처리량 감소의 허용 마진을 사전 계약 |

참조 불확도가 너무 크거나 조건 범위를 벗어난 경우 PASS 대신 INCONCLUSIVE. 예시 ε_D=0.2τ_g, U_ref≤ε_D/2는 이 연구에서 제안한 설계 목표이지 ISO/Ford의 도장 의무 허용치가 아니다. 불확도와 적합성 판정의 근거: https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; 고객 색차 합의 근거 https://store.astm.org/d2244-23.html

[제안] FA의 상한을 5%, 단측 신뢰수준 95%로 선택했다고 가정하면 독립 불합격 부품 n개에서 FA=0인 경우 이항 모델의 정확 상한은 1−0.05^(1/n)이다. 이 상한이 0.05 이하이려면 n≥59(식으로 직접 계산). 이 수치는 단순 독립 이항·0사건의 예시이며 Ford 50개 속성 MSA 기준과 별개이고 반복판정 수를 독립 부품 수로 세지 않는다. 배치/관찰자 군집이 있으면 적합한 설계·불확도 방법을 별도로 사전 선택한다. 원인/목적이 다른 마감별 표본은 무단 합산하지 않는다.

### 5.4 생산 capacity와 정비의 기회손실

[제안] 이벤트 서비스 시간을 실제 초 단위로 관리한다. 기기 사양의 2.5초 또는 4초를 전체 검사 시간으로 대입하지 않고 다음으로 분해한다.

$$
T_{\rm inspect}=T_{\rm setup}+T_{\rm handle}+
\sum_{\ell=1}^{n_{\rm readings}}T_{{\rm read},\ell}+
T_{\rm visual}+T_{\rm disposition}.
$$

n_readings는 검사에 요구된 실제 측정 횟수, 모든 T는 s, 겹치면 자원별 실제 점유 구간의 합집합으로 계산한다. 벤더 읽기 사양 근거: https://www.xrite.com/-/media/xrite/files/literature/l10/l10-600_l10-699/l10-633-ma-5-qc-sell-sheet-for-automotive/ma-5qc-sellsheet-automotive-en.pdf ; https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2

틱이 긴 경우 이벤트의 잔여 시간 또는 서브틱 점유를 저장한다. 예를 들어 2.5초 측정을 30초짜리 틱의 전체 생산 정지로 매번 계산하면 실제 자원 점유를 과대 모델링하게 된다. 자원 r의 시간 점유는 검사/정비/생산 집합의 합집합으로 구한다.

$$
T_{r,M}=\sum_t I_{r,M}(t)\Delta t,\qquad
C_M=\sum_r c_{r,M}T_{r,M}+\sum_m c_{{\rm parts},m}.
$$

I는 해당 자원의 정비 점유(서브틱을 쓰면 점유 비율 0–1), Δt 초, c는 비용/s, 부품 비용은 화폐 단위. 계기/작업자/도장기 정비가 겹친다고 전체 라인 시간을 모두 더하지 않는다. 실제 병목/대체 자원 여부에 따라 기회손실을 따로 계산한다.

검사 정책별 독립 표본의 제품 합격률을 추정할 때 포함 확률 π_i가 다르면 제안된 가중 비율:

$$
\hat Q=\frac{\sum_{i\in\mathcal A} A_i^{ref}/\pi_i}{\sum_{i\in\mathcal A}1/\pi_i}.
$$

A는 검사 정책과 독립적으로 선택한 감사 대상 집합, A_i^ref는 독립 참조 합격(0/1), π_i>0, Q는 무차원 비율. MSA의 경계판 과대표집 자료 또는 P1의 선택적 재검 표본만으로 전체 생산 양품률을 추정하지 않는다. 동시기 생산/배치 변화 및 개입의 혼동을 피하기 위해 가능하면 대조군, 짝 비교를 사용한다. 독립 기준 측정과 처리량을 함께 검토하는 산업적 근거는 Ford PPAP pp.13–14의 속성 MSA 및 경계판 요구이다: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf

## 6. 산업 사례와 학술 방법의 간극

| 실무 자료 | 실제 의미 | 학술 성능을 바로 이식할 수 없는 이유 |
|---|---|---|
| Ford 2026 AAR | 승인 시점과 SPC 운영의 분리 | ΔE와 관찰자 차이의 높은 상관만으로 실제 승인 요구 충족을 증명할 수 없음. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf |
| BYK smart-process | 기준/허용차 및 측정 위치, 인접 부품 비교와 제조 모니터링 | 실험실 평면 시편의 평균 색차만으로 실제 차체 구역이나 이웃 부품의 매치를 설명하지 못함. https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_smart-process_BYK-mac_i_EN_20241031.pdf |
| Datacolor BMW 고객사 사례 | 디지털 색 데이터/표준 개발 협업으로 마스터 색상 시편 개발 시간 50% 감소를 벤더가 보고. 개발 기간 통상 약 2년, 평균 5회 수정 과정 사례 | 주로 내장 색 개발의 작업 흐름 사례. 생산 takt나 정비 개선율로 환산 금지. 통제군, 표본 수, 원자료, 실부품 독립 양품률 not found. https://www.datacolor.com/customer-stories/bmw-reduces-time-to-develop-master-color-samples-2/ |
| Konica Minolta 자동차 코팅 솔루션 | 내장 및 외장에 다른 광학 기하/다각도 기기를 제공하고 외관·조화 평가 도구를 소개 | 벤더의 디지털 appearance score가 곧 구매자의 실제 승인 라벨은 아니다. https://sensing.konicaminolta.eu/mi-en/solutions/automotive/coatings |
| xD-Reflect 계측 데이터 | 효과 마감에서 방향별 정보를 확보하려는 산업 공동 계측 | 스펙트럼/BRDF 자료는 유용하지만 U와 독립 관찰자 라벨이 없다면 최종 합격 확률의 참값이 될 수 없음. https://www.xdreflect.eu/brdf-data/ |

[조건부/논쟁] CMC, CIE94, CIEDE2000, DIN 6175, 벤더 전용 지표 간 상대적 우수성을 모든 고객·색·마감에서 순위화할 독립 공개 산업 자료는 not found. 학술 적합 성능(STRESS 등)과 공장의 허용차 만족·오판·승인·재작업·처리량은 목적 함수가 다르다. 따라서 새 공식을 자동 채택하지 말고 같은 기준판/측정 장비/검사 위치/육안 승인/실제 자원 소비를 고정해 비교한다. 근거: https://store.astm.org/d2244-23.html ; https://www.dinmedia.de/en/standard/din-6175/306720112 ; https://doi.org/10.1002/col.21964

## 7. 엔진 및 AMS에 적용하는 구현 명세

[제안] 이 모듈은 제품 생성기와 검사 서비스 사이의 어댑터이다. 최소 상태 및 데이터:

| 엔티티/상태 | 필수 값 |
|---|---|
| color_contract | OEM, revision, approval_stage, product/finish, region_id, master_id, illuminant/observer, geometry_set, formula ID/version, thresholds, guard rule, visual rule |
| master_asset | approved/working/tile 구분, 물리 자산 ID, 스펙트럼/Lab/효과 지표, 교정 인증 및 U, 보관/검증 이력 |
| physical_part | part/batch/recipe ID, cure history, actual surface region state, latent spectra/Lab 및 effect state, neighbor ID |
| gauge | 기기 모델/시리얼, 환경 및 구경/기하, last calibration/check, as-found/as-left, bias/covariance, maintenance/invalid 상태 |
| inspection_job | 부품 ID, 계획 ID 및 포함 확률, 자원, 측정 위치/시각/반복, raw spectrum/Lab, Δ, 判定, HOLD 사유 및 재검 |
| visual_approval | 독립 관찰자/전문가 집단, 부스/조건, 비교판, 승인 라벨/확정 시각, 불일치와 합의 버전 |
| maintenance_job | target_type=paint/gauge/booth, action, 계획/실제 시작·끝, 비용, pre/post reference IDs, 영향받은 lot |
| validation_case | 독립 그룹, source URL, artifact hash, input chronology, predicted observable, error/unit/denominator, frozen tolerance, uncertainty, seed, execution/status |

상태 전이 규칙:

- 경화 완료 이벤트 → 제품 x를 확정한다. 레시피/도장 설비가 이후 부품을 생성할 때만 해당 효과를 반영한다.
- 검사 예약 → 실제 자원 배정 후 y를 측정, 해당 계약의 D를 계산한다. 부품이 미검사이면 독립 x는 유지되고 관측은 NULL.
- 기준판 검증 실패/교정 만료 → 해당 계기의 관측 유효성 또는 계약상 HOLD. 정비 후 기준 타일 결과를 확인한 뒤 재가동한다.
- 계약상 필요한 독립 육안/승인 → 별도 큐와 평가시간을 발생시킨다. 운영 계측 PASS와 최종 승인 PASS를 덮어쓰지 않는다.
- 정비 → paint/gauge/booth의 자원과 상태만 해당 대상에 따라 변경한다. 정비 후의 효과는 독립 outcome ID에 연결한다.
- 저장/복원 → master/contract revision, 광학 상태, 검사 및 정비의 잔여 시간, 난수 스트림, 재검 큐와 참조 데이터까지 함께 복원한다.

근거는 현장 절차와 계측 및 측정시스템 분석: https://www.aiag.org/expertise-areas/quality/quality-core-tools ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf ; https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_smart-process_BYK-mac_i_EN_20241031.pdf

AMS가 D 또는 불합격률의 이상을 검출했을 때 반드시 도장 설비, 계측기, 조명/관찰자, 검사계획/허용차 개정, master 변경을 서로 다른 원인 후보로 구분한다. 검사 변경 후 관측 불량이 증가했더라도 독립 감사에서 제품 상태가 개선/악화되었는지 확인한다. 레버는 실제 개입 가능한 항목 및 비용에 연결하며 독립 결과 없는 가상 개선은 채택하지 않는다.

## 8. 조사 한계, 검증 상태

- 확립: 계약별 색차·광학 조건, 자동차 외관 승인 절차, 변수/속성 MSA 및 경계판 선정의 산업 근거, 정반사 방향별 측정 필요.
- 관행: Ford PPAP의 수치와 승인 방식, ROUSH의 구역 및 조명 사례, 벤더별 구경·측정시간·교정 간격, CMC l≈1.4의 벤더 설명. 타 고객/현장 적용은 승인 및 검증 필요.
- 조건부: flop 지표나 전용 외관 지표의 합격판정 대체, 특정 공식이 모든 마감에서 최적이라는 주장, 디지털 개발기간 절감의 생산 현장 일반화.
- not found: DIN 6175:2019 정본의 세부 가중계수/한계, Ford 차종별 색상 한계 및 GDCAP 전체, 현대 OEM 실물 기준판과 인증 U·마감별 개인 투표·실제 정비 개입 이력의 결합 공개 데이터. xD-Reflect와 Optica의 데이터 링크는 확인했으나 해당 XLSX/CSV 직접 조회에 실패해 행·셀을 읽지 못했다. 유료 규격은 공개 범위만 확인. Ford의 관련 페이지 및 BYK 예시·Datacolor 계수 페이지 이미지 등을 확인했고 일부 원문 PDF의 페이지 이미지 요청은 캐시 오류였으므로 해당 자료는 공개 텍스트/목차 수준으로 사용했다.
- 검증: BYK 표 일부의 ΔEab 계산 예제를 제공했으나 실제 TAKT 코드 실행, 독립 실험 데이터 H0–H2, 현장 모델 적합/합격 판정은 미실행(not found). 이 문서는 채택 권고 및 검증 계약이지 실증 완료 보고가 아니다.

## 9. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| ID | TAKT에서 바꿀 사항 | 근거 URL |
|---|---|---|
| T107-P01 | 초기 외관 승인과 지속 SPC를 분리; 독립 육안 라벨/승인 master를 보존 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf |
| T107-P02 | CIEDE2000 기본값과 고객 지정 CMC/CIE94/DIN 어댑터 구분, DIN 미확보 계수 임의 입력 금지 | https://store.astm.org/d2244-23.html ; https://www.datacolor.com/wp-content/uploads/2022/03/color_differencestolerances.pdf ; https://www.dinmedia.de/en/standard/din-6175/306720112 |
| T107-P03 | 부스·조명체·관측자·CAD 검사 구역·인접 부품·기하를 각각 기록 | https://www.iso.org/standard/64819.html ; https://saemobilus.sae.org/standards/j361_202210-procedure-visual-evaluation-interior-exterior-automotive-trim ; https://media.byk-instruments.com/shop/Misc/Whitepaper/White_Paper_smart-process_BYK-mac_i_EN_20241031.pdf |
| T107-P04 | 효과 도장은 다각도, FI, gloss/sparkle/graininess 별도. 색차 평균으로 상쇄하지 않음 | https://eprintspublications.npl.co.uk/2792/1/COAM19.pdf ; https://www.byk-instruments.com/en-GB/support/knowledge/white-papers/color/effect-finishes |
| T107-P05 | 실제 모델별 운전조건/교정 주기/단기 측정시간을 장비 프로파일에 넣되 현장 반복성·정비시간 별도 추정 | https://www.xrite.com/-/media/xrite/files/literature/l10/l10-600_l10-699/l10-633-ma-5-qc-sell-sheet-for-automotive/ma-5qc-sellsheet-automotive-en.pdf ; https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2 |
| T107-P06 | 양산 전 변수/속성 MSA, 전문가 사전 경계판, 별도 분모의 FA/FR/κ, 가드밴드 및 HOLD | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/attribute-agreement-analysis/before-you-start/example/ |
| T107-P07 | 공개 BRDF/세라믹 자료는 H0/H1 계측·보간 검증 후보로만 등록하고 추적성/데이터 접근 한계 표시 | https://www.xdreflect.eu/brdf-data/ ; https://doi.org/10.1364/AO.56.001996 ; https://opg.optica.org/ao/abstract.cfm?uri=ao-54-13-4006 |
| T107-P08 | paint/gauge/booth 정비의 전후 독립 참조 및 실제 자원 점유, 감사 표본·검사 정책을 분리해 H2 사전등록 | https://www.aiag.org/expertise-areas/quality/quality-core-tools ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/Ford-Specifics-for-PPAP_June-2026-SCCAF-_-Final.pdf ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
