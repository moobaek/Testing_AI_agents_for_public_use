---
id: M127-webgpt-practice
question_id: M127
domain: manufacturing-processes
source: webgpt-practice
title: 부품 제전의 전위 감쇠와 이온 균형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_IONIZE 행의 공정 모델·실측 연결 한계
---
# M127 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M127 현장 실무·표준·벤더 연구보고서 — 도장 전 이온화 후 잔류 정전하

- 조사 기준일: 2026-11-29.
- 연구 대상: 배터리, 금속 가공, 플라스틱·코팅, 조립·취급 공정을 연결하는 이산시간 제조 시뮬레이터의 도장 전 제전 공정.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M127/webgpt.md (master, 확인한 blob SHA 6c885d837cbaacef21f295db7771911cfafadab8).
- 조사 방식: 위 기존 파일을 GitHub로 확인하고 일반 웹 검색을 수행했다. 기존 Crowley·Ohsawa·Bae 등의 이론 및 학술 실험을 재정리하기보다는 실제 자동차 도장 생산 사례, 장비 제조사의 시험 성적·성능표·설치 및 유지보수 매뉴얼, 산업 표준의 정기 검증 체계를 추가한다. 단, 모델과 표준 정의의 연결에 필요한 기존 문헌은 최소한으로 재인용한다.
- 표기: **확립** = 표준 시험 정의 또는 수학적·물리적 관계; **관행** = 현장 시험·관리 방법; **벤더** = 제조사 공개 자료에 제시된 조건부 성능 또는 사례; **현장 관측** = 실제 라인에서 보고한 결과; **조건부/논쟁** = 직접 전이할 수 없거나 인과가 입증되지 않은 주장; **제안/계산** = 이 보고서의 구현 및 검증 설계; **not found** = 공개 자료에서 요청한 수준의 증거를 찾지 못함. 카탈로그의 사양과 실제 장치 교정 성적서는 구분한다.

## 0. 결론: 장치별 성능표 기반 잔류전위 모델을 먼저 구현하라

권장 기본형은 **극성별 감쇠율과 위치별 오프셋을 가진 1차 모델 + 장비/노즐/풍량/거리/지그별 교정표 + 설치 후 정기 성능검증**이다. 이는 학술 모델을 대체하는 새로운 법칙이 아니라 일반 보고서의 M1을 공장에 설치하고 운영할 수 있도록 구체화한 것이다. 근거: IEC 61340-4-7:2025 https://webstore.iec.ch/en/publication/68397 ; SMC IZT 기술 데이터 https://ca01.smcworld.com/catalog/SNE-en/mpv/SNE-Ionizer-IZT40_en/data/SNE-Ionizer-IZT40_en.pdf ; ANSI/ESD SP3.3-2026 https://www.esda.org/store/standards/product/465/ansiesd-sp3-3-2026/ .

| 이번 관점에서 추가되는 실무 증거 | 시뮬레이터의 결정 |
|---|---|
| 제전기의 감쇠시간과 오프셋은 현장 위치마다 측정한다 | 제품명만으로 보편 감쇠율을 부여하지 않는다 |
| 공급 공기, 실제 부품 위치의 풍속, 노즐 형상, 방출 모드가 서로 다른 입력이다 | 유틸리티 원장과 유효 중화율을 분리한다 |
| 동일 제전기도 설치 장애물, 외부 유동, 방출기 오염 등에 영향을 받는다 | CAD 차폐 구역별 보정표 및 장비 상태를 추가한다 |
| 전위가 낮아져도 먼지 불량률이 악화된 실제 생산 사례가 있다 | 잔류전위와 먼지·도장 불량을 독립 관측량으로 유지한다 |
| 정기 검증 표준과 좁은 공간용 시험법이 따로 있다 | 자산별 성능 교정 버전, 유지보수 전후 시험을 보존한다 |

표의 근거: SMC IZS51 Operation Manual, DOC1092338-1, §2 및 Troubleshooting https://www.smcworld.com/upfiles/manual/en-jp/files/DOC1092338.pdf ; Yosri·Muhamad·Mohd Yatim(2019), Journal of Advanced Research in Fluid Mechanics and Thermal Sciences 59(1), 29–37 https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf ; ANSI/ESD SP3.4-2026 https://www.esda.org/store/standards/product/466/ansiesd-sp3-4-2026/ .

**채택 수준:** CPM(Charged Plate Monitor, 대전판 모니터) 대리 측정의 수치 모델 및 검증 계약은 채택 후보. 카탈로그 수치는 장비 선정·초기 탐색에만 사용한다. 실제 도장품을 대상으로 초기·최종 전위, 국소 풍속, 이온화 거리, 시간 이력, 차폐 및 측정 불확도를 동시에 공개한 데이터는 이번 조사에서 **not found**이다. 실제 도장품의 독립 검증 완료라고 판정할 수 없다.

## 1. (a) 실제 공정 경계와 계측

### 1.1 자동차 도장라인에서의 위치

조사에서 발견한 가장 직접적인 사례는 Yosri, Muhammad Hafizan; Muhamad, Pauziah; Mohd Yatim, Norfazrina Hayati(2019), *Application of Air Ionizer to Remove Electrostatic Discharge (ESD) Dust for Plastics Material in Automotive Painting Process*, Journal of Advanced Research in Fluid Mechanics and Thermal Sciences 59(1), 29–37이다. 실제 플라스틱 도장라인의 수작업 전처리 구간에 KEYENCE SJ-H108A를 적용했다. 원문 pp. 33–36, Fig. 4(지그와 부품), Fig. 5(공정 순서), Tables 1–2(생산율과 전기적 값). https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf

| 현장 조건 | 논문에 보고된 값 | 모델에서의 해석 |
|---|---:|---|
| 연구 대상 | 9종 부품, 550개 표본 | 제품군별 분석; 550개 원시 레코드가 공개된 것은 아님 |
| 설치 각도 | 45° | 특정 지그의 방향 변수; 다른 형상에 일반화 금지 |
| 도장면 처리 범위 | 약 98% | 저자가 보고한 피복 범위. 남은 숨은 면의 k나 B는 아님 |
| ASU 공급 풍속 | 0.20 m/s | 부품 표면 모든 점의 국소 풍속으로 간주하지 않음 |
| 환경 | 27.1°C, 85% RH | 연구의 현장 환경 |
| 닦기와 후속 구간 관련 거리 | 2 m 미만 | 이온화기와 부품 사이 거리로 사용하지 않음 |
| 컨베이어 캐리어 간 주기 | 60 s | 제전 유효 노출 시간으로 사용하지 않음 |

전 행 출처: Yosri 등(2019), pp. 33, 35, https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf . 해당 연구의 실제 부품별 이온화기 이격거리, 순간 풍속 이력, 부품별 유효 체류시간, 계측기 모델과 교정 불확도는 **not found**. Fig. 4의 사진은 기하 조건의 증거이지 각 구역의 이온 전달률을 결정하는 정량 데이터가 아니다.

공정 경계의 제안:

    성형/박리/취급 → 닦기 → [제전 및 별도 공기 세정] → 운반/대기 → 도장 시작

제전 시작의 입구 관측값과 도장 직전 출구 관측값을 분리하고, 제전기 출구와 도장 직전 사이에 재접촉·재대전 이벤트가 있으면 별도 상태 변화를 기록한다. 실제 이온화 공기 분사와 물리적 먼지 탈착은 동시 발생할 수 있지만 서로 다른 출력으로 저장한다. 근거가 되는 현장 구성: Yosri 등 Fig. 5 https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf ; KEYENCE 자동차 도장 사례 https://www.keyence.com/ss/products/static/static-casestudy/automobile/painting.jsp .

### 1.2 계측 계약: 표준판, 실제 부품, 유틸리티

IEC TC101의 IEC 61340-4-7:2025 및 EOS/ESD Association의 ANSI/ESD STM3.1-2024는 이온화기의 감쇠시간과 오프셋을 측정하는 시험법이다. 표준판 150 mm × 150 mm, 명목 정전용량 20 pF에 해당하는 장비를 기준으로 양·음 극성을 시험한다. 표준 시험의 ±1000 V → ±100 V는 성능 비교용 경계이며 도장 합격 기준은 아니다. 표준의 공개 범위/미리보기 및 SMC의 표준판 시험 설명: https://webstore.iec.ch/en/publication/68397 ; https://www.esda.org/store/standards/product/264/ansiesd-stm3-1-2024/ ; https://www.iteh.us/catalog/standards/iec/6a2f1ca7-c424-4e18-acc3-72b5f77dcfc7/iec-61340-4-7-2025 ; https://ca01.smcworld.com/catalog/SNE-en/mpv/SNE-Ionizer-IZT40_en/data/SNE-Ionizer-IZT40_en.pdf .

| 필드 | 기호 및 단위 | 권장 실측 방법/기록(제안) |
|---|---|---|
| 실제 부품 초기·최종 전기적 관측값 | V_in,j, V_out,j [V] 또는 E_in,j, E_out,j [V/m] | 교정된 전위계 또는 전계계로 동일한 면·기준 거리·자세에서 부호 포함 기록. 센서별 관측 종류를 명시 |
| 판의 극성별 감쇠 | D_+, D_- [s] | CPM으로 +1000→+100 V, −1000→−100 V 각각 첫 통과 시각 |
| 판의 밸런스 | B [V], B_min, B_max [V] | 판 영점 확인 뒤 안정 구간 측정. 펄스이면 최대·최소도 보존 |
| 이온화 거리 | d_j [m] | 방출 기준면과 표면 구역 j 사이 이격 및 방향. 센서-부품 거리는 별도 |
| 국소 풍속/배경 유동 | u_j [m/s], 방향 | 이온화기 ON/OFF 각각 풍속계로 같은 측정점의 속도·방향 기록. ASU·팬의 명목값과 별도 |
| 압축공기 | p [Pa], Q_ref [m³/s] | 장비 유입 압력 및 유량계의 값, 압력 종류·유량 기준 상태 기록 |
| 노출 이력 | t [s], v_line [m/s], h_j(t) | 컨베이어 위치, 장치 ON/OFF, 회전·지그 통과 시간; h_j는 개방/차폐 상태 ID |
| 환경 | T [°C 또는 K], RH [%] | 시험점 환경, 측정기 ID, 교정 상태 |
| 기기/설정 | asset_id, nozzle_id, mode, f [Hz] | 방출 모드·주파수·노즐·밸런스 조절·알람·청소 후 시간 |
| 전력 | P_el [W] | 실입력 전력계 또는 DC 전압/전류 동시 측정. 컴프레서 비용 별도 |
| 불확도 | U_V [V], U_D [s], U_u [m/s], U_d [m] | 성적서, 분해능, 반복 편차, 설치 재현성 및 시각 동기 |

근거: IEC 시험 위치와 동일 환경 요구 https://www.iteh.us/catalog/standards/iec/6a2f1ca7-c424-4e18-acc3-72b5f77dcfc7/iec-61340-4-7-2025 ; SHISHIDO ELECTROSTATIC 계측 안내(전계계 DZ4의 규정 거리 30 mm 및 CPM301 등 용도 구분; 검색 색인으로 확인, 직접 페이지 열기는 실패) https://www.shishido-esd.co.jp/en/products-etc/measures-howto/ ; SMC IZS51 매뉴얼 https://www.smcworld.com/upfiles/manual/en-jp/files/DOC1092338.pdf ; Advanced Energy Monroe 288C 데이터시트 https://www.advancedenergy.com/getmedia/f5f8e42f-927d-42f1-b558-f0f366ef541d/en-esd-monroe-288c-data-sheet.pdf . 표 자체는 현장 측정 계약 제안이다.

절연성 도장품에서 전계계 표시 kV를 실제 총전하 C로 직접 변환하지 않는다. 센서가 어느 형상/거리에서 전압으로 환산하는지와 외부 전기장의 영향을 먼저 확인해야 한다. 고정 형상의 고립 도체만 C를 독립 계측하고 q=CV를 적용한다. IEC 61340-2-1:2015+AMD1:2022는 서로 다른 전하 감쇠 측정 방법을 규정한다. https://webstore.iec.ch/en/publication/76893 .

### 1.3 유틸리티와 처리량을 연결하는 최소 수식

다음은 시뮬레이터 원장 정의(제안)이다.

$$t_{exp,j}=\int_{t_0}^{t_1} a_j(t)\,dt,\qquad E_{el}=\sum_n P_{el,n}\Delta t_n,\qquad W_{air}=\sum_n Q_{ref,n}\Delta t_n.$$

- a_j(t)는 구역 j가 교정된 노출 조건 안에 있는지를 나타내는 0/1 지시함수(모델 선택용; 부분 차폐율과 다름).
- t_exp [s], E_el [J], W_air [m³, 지정 기준 상태].
- 부품당 에너지 e=E_el/N [J/part], 공기량 w=W_air/N [m³/part]. N은 그 원장 구간의 실제 처리 완료 부품 수이며 N=0이면 정의하지 않는다. 공동 사용 제전기의 설비 가동 원장과 부품 배부 원장을 구분한다.
- 일정 속도 v_line 및 유효 구간 길이 L이면 t_exp=L/v_line. 장비가 상시 ON인 경우 부품이 없던 시간의 에너지까지 실제 원장에는 포함한다.

Panasonic ER-VW 사례에서 명목 24 V DC, 소비전류 120 mA 이하, 공급 공기 60 L/min(ANR) 이하를 제시한다. 명목 전압에서 단순 계산한 전력 상계 예시는 2.88 W, 60 L/min이 실제 1초 동안 유지된다면 기준 공기량 1 L이다. 실제 전력량·압축기 효율이나 이온 전류의 관측값은 아니다. https://industry.panasonic.com/global/en/products/fasys/staticsys/staticsys/er-vw (Specifications, Notes).

**not found:** 소비전력 또는 압축공기 유량만으로 제품군 독립적인 중화율을 얻는 보편 계수. 현장에서는 아래처럼 교정 성능표를 연결하는 편이 근거에 맞는다.

## 2. (b) 실무 표준의 역할과 최소 방정식

### 2.1 설치 전·설치 후·운전 중 표준을 분리

| 발행기관·연도·문서 | 이 공정의 실제 활용과 제한 |
|---|---|
| IEC TC101, IEC 61340-4-7:2025 | 이온화 장비 평가/선정용 감쇠·오프셋 시험; 공개 Scope, §5 및 표 1 참조. 폭발성·인화성 물질 관련 사용은 범위 밖. https://webstore.iec.ch/en/publication/68397 |
| EOS/ESD Association, ANSI/ESD STM3.1-2024 | 위 IEC 시험과 기술적으로 동등하다고 ESDA가 설명하는 표준시험. https://www.esda.org/store/standards/product/264/ansiesd-stm3-1-2024/ |
| EOS/ESD Association, ANSI/ESD SP3.3-2026 | 공기 이온화기 성능 정기검증. 최신 공개 설명을 추가 확인했다. https://www.esda.org/store/standards/product/465/ansiesd-sp3-3-2026/ |
| EOS/ESD Association, ANSI/ESD SP3.4-2026 | 기존 시험판 배치가 어려운 좁은 공간에서 작은 시험 지그를 이용한 정기검증. https://www.esda.org/store/standards/product/466/ansiesd-sp3-4-2026/ |
| EOS/ESD Association, ANSI/ESD SP3.5-2020 | 에어 어시스트 바 등 일반 시험에서 충분히 다루지 않는 장비의 적격성 및 정기검증. https://www.esda.org/store/standards/product/304/ansiesd-sp3-5-2020/ |
| EOS/ESD Association, ANSI/ESD S20.20-2021 | 전기·전자 민감 부품의 ESD 관리 프로그램. IEC 61340-5-1과 기술적으로 동등하다는 발행기관 설명. https://www.esda.org/store/search/product/314/ansiesd-s20-20-2021?l=en_US |
| IEC TC31, IEC TS 60079-32-1:2013+AMD1:2017 | 폭발성 분위기에서 원하지 않는 정전기로 인한 점화/감전 위험 관리 지침. 도장 설비의 의도된 대전과 별개. https://webstore.iec.ch/en/publication/651 |
| OSHA, 미국 29 CFR 1910.107 | 미국 도장 설비의 안전·접지·환기 규정 예. 국내 현장 안전 법규의 대체 아님. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.107 |

S20.20의 전자산업 기준과 도장 품질 기준을 섞지 않는다. 공개된 ESDA 기술 포럼의 2025-05-30 답변은 에어건의 경우에도 S20.20 Table 3의 감쇠시간은 사용자 정의이고 오프셋 허용이 ±35 V라고 안내한다. 이는 기술 포럼의 설명이며 본문 조항 전체를 직접 확인한 것으로 취급하지 않는다. https://forum.esda.org/t/ionizer-air-gun/1123 . 2014년판 공개 표에서도 같은 구조를 확인할 수 있다. https://www.esda.org/downloadfile/1559-71526492a8e8a814e22d1821b02ad720020545a0/ . 도장 품질에 특화된 보편 잔류전압 한계 또는 특정 ISO/VDA/VDI/SEMI/ASTM/SAE 문서에서 규정한 보편 감쇠계수는 **not found**.

공개 IEC 미리보기 §5에서는 측정 위치별 감쇠와 오프셋을 같은 설정에서 취득하고 환경을 기록하도록 설명한다. 장치 유형에 따라 오프셋 관측 창이 다르고, 펄스 방식은 피크를 기록한다. https://www.iteh.us/catalog/standards/iec/6a2f1ca7-c424-4e18-acc3-72b5f77dcfc7/iec-61340-4-7-2025 . SP3.3/3.4 최신 전문과 세부 합격 규칙은 **not found**(발행처 공개 소개까지만 확인). 작은 지그 시험값을 20 pF 표준판과 같은 값으로 사용할 수 있다는 보편 전환계수도 **not found**.

### 2.2 장치 교정표 기반 1차 모델 (제안 및 유도)

기존 보고서의 M1을 현장용 계수 추출 형태로 정리한다. 전하 보존 및 고정 C의 RC 등가회로 근거: Crowley, Leri, Dahlhoff, Levit(2004), Journal of Electrostatics 61(2), 71–83, https://doi.org/10.1016/j.elstat.2003.11.006 . 산업 적용 예: Advanced Energy, Balancing of Pulsed DC Air Ionizers Made Quick and Easy, application note, Fig. 2, https://www.advancedenergy.com/getmedia/f2efb190-80e0-4ab3-9c0f-56598f9aa81a/en-esd-balancing-pulsed-ionizers-application-note.pdf .

$$q=CV,\qquad \dot V=-k_s(V-B).$$

$$V_{n+1}=B_n+(V_n-B_n)\exp(-k_{s,n}\Delta t_n).$$

- q [C]: 자유전하; C [F]: 고정 전기적 형상의 등가 정전용량; V [V]: 접지 기준 전위 또는 해당 구역에 대해 교정된 대리 전위.
- B [V]: 안정 오프셋 전위; k_s [s⁻¹]: 유효 감쇠율; s는 V−B의 부호로 구분한 가지; Δt [s]: 입력 조건이 일정한 시간구간.
- 등가 전도 G_s=Ck_s [S], R_s=1/G_s [Ω]. 실제 부품 C가 불명확한 경우 V 모델을 유효 대리 모델로만 쓰고 q 또는 R를 물리적으로 식별했다고 주장하지 않는다.
- 양극 초기 전위에는 음이온의 효과, 음극 초기 전위에는 양이온의 효과가 주로 나타난다. 동일 k를 강제하지 않는다.

표준시험의 부호 s=+1,−1에 대해:

$$D_s=\frac{1}{k_s}\ln\left(\frac{|s1000-B|}{|s100-B|}\right),\qquad k_s=\frac{\ln(|s1000-B|/|s100-B|)}{D_s}.$$

위 식은 목표 전압이 초기값과 B 사이에 있을 때만 성립한다. B가 목표와 같거나 그 바깥이면 유한 도달시간이 없을 수 있다. B≈0이라는 가정의 선별용 근사:

$$k_s^{(0)}=\ln(10)/D_s,\quad \tau_s=D_s/\ln(10),\quad \bar I=C(1000-100)/D_s.$$

τ [s], 평균 전류 크기 Ī [A]. C=20 pF의 시험판에서 제거된 전하 크기는 18 nC. Ī=18/D_s [nA]. 이는 구간 평균 순중화 전류로서 이온화기의 총 발생 전류, 초기 전류 또는 포화전류가 아니다.

### 2.3 설치 차폐를 교정 상태로 취급하는 방법

SMC IZS51 매뉴얼의 Troubleshooting(p.61, Poor neutralizing performance)은 초기 성능 저하의 가능한 원인으로 큰 이격거리, 외부 기류 간섭, 장애물에 의한 이온화 공기의 차단·흡수, 인접 이온화기와의 상호 간섭 등을 열거한다. 실제로 가까이 이동시키거나 방해물과 주변 장치를 비교하는 점검을 제안한다. https://www.smcworld.com/upfiles/manual/en-jp/files/DOC1092338.pdf . SMC IZT43 기술자료 p.93의 공간 성능 등고선도 거리 하나가 아닌 높이와 폭 방향 위치에 따라 도달시간을 표시한다. https://ca01.smcworld.com/catalog/SNE-en/mpv/SNE-Ionizer-IZT40_en/data/SNE-Ionizer-IZT40_en.pdf .

따라서 제안하는 장치별 교정 함수는 다음과 같다.

$$k_{s,j}=F_s(\mathrm{asset},\mathrm{mode},\mathrm{nozzle},d_j,u_j,\theta_j,p,Q_{ref},T,RH,h_j,m),$$

$$B_j=F_B(\mathrm{asset},\mathrm{mode},\mathrm{nozzle},d_j,u_j,\theta_j,p,Q_{ref},T,RH,h_j,m).$$

j: 표면 구역 ID, θ [rad 또는 °, 반드시 단위 기록]: 방향, h: 지그/차폐 클래스, m: 청소·마모·알람 상태. F_s와 F_B는 별도 다차원 lookup/interpolation 함수이고 보편 수송 방정식이라고 주장하지 않는다.

동일 기기·판·풍량·거리에서 개방 상태 o와 차폐 상태 h의 계수 비:

$$S_{k,s,j}=\frac{k_{s,h,j}}{k_{s,o,j}},\quad \Delta B_j=B_{h,j}-B_{o,j}.$$

S_k는 무차원, ΔB [V]. k_open>0일 때만 정의. B가 두 상태에서 충분히 작고 감쇠 임계가 같으면 S_k≈D_open/D_shield로 계산할 수 있다. 차폐의 효과가 늘 S_k≤1이라는 보편 법칙은 가정하지 않는다. 기류 재배치나 상호 간섭까지 포함한 유효 비이기 때문이다. 차폐 면적률 2%를 k의 2% 또는 98%로 변환하지 않는다. CAD는 측정점/면 역할을 결정하는 자료이지 교정 데이터의 대체가 아니다.

이온화기 OFF 및 유틸리티 공급 OFF도 구분한다. 접지/자연 누설과 재대전을 별도 입력으로 포함하는 확장:

$$C\dot V=-G_i(V-B_i)-G_gV+I_{gen}.$$

G_i, G_g [S], B_i [V], I_gen [A]. 같은 C와 환경의 OFF 시험으로 G_g/C를 구한다. 기하가 바뀌면 전하 보존식을 사용하거나 관측모델을 갱신한다. 공급 공기가 없어도 제전되는 장비가 존재하므로 Q=0을 언제나 k=0으로 치환하면 안 된다(SMC IZT 카탈로그 p.48). https://ca01.smcworld.com/catalog/SNE-en/mpv/SNE-Ionizer-IZT40_en/data/SNE-Ionizer-IZT40_en.pdf . 방출 상태와 공기 상태를 독립 이벤트로 보존하는 것은 본 보고서의 제안이다.

### 2.4 펄스 모드에서 평균 B와 순간 피크를 분리

Advanced Energy의 벤더 기술노트 *Balancing of Pulsed DC Air Ionizers Made Quick and Easy* (개별 저자/최초 발행연도 not found, 공개 application note), pp.1–3는 CPM-이온화기 회로의 계산 예제를 제시한다. Fig.2의 예시 회로에는 공기 저항 약 10^12 Ω, 이온화기-CPM 사이 용량 약 0.1 pF, CPM 20 pF가 표시되어 있다. 이 값은 사례 회로이지 모든 이온화기의 측정 범위가 아니다. https://www.advancedenergy.com/getmedia/f2efb190-80e0-4ab3-9c0f-56598f9aa81a/en-esd-balancing-pulsed-ionizers-application-note.pdf .

해당 노트 p.2, Tables 1–2 및 Figs.3–4의 비교(계산 예, 원시 실측 아님):

| 비교 | 예제 1 최대/평균/최소 [V] | 예제 2 최대/평균/최소 [V] |
|---|---|---|
| 초기 과도 구간 포함 | 117.1 / 5.0 / −68.6 | 68.6 / −5.0 / −117.1 |
| 초기 몇 주기 제외 | 68.8 / 0.6 / −68.6 | 68.6 / −0.6 / −68.8 |

출처: https://www.advancedenergy.com/getmedia/f2efb190-80e0-4ab3-9c0f-56598f9aa81a/en-esd-balancing-pulsed-ionizers-application-note.pdf (p.2 스크린샷으로 표 확인). 평균이 거의 0이어도 피크는 수십 V 이상일 수 있다는 모델 예이며, 위 숫자를 실제 도장라인의 오프셋 측정으로 인용하지 않는다.

제안: 느린 시뮬레이션에서는 평균 B와 별도로 B_min, B_max, 피크 측정 창을 저장한다. 펄스 위상이 중요한 짧은 노출에는 입력 B(t), k(t)를 실제 위상별 구간으로 나누거나 모델 범위 밖으로 표시한다. 단순 위상별 RC 업데이트로 설명되지 않는 정전용량 결합은 별도 회로 모델이 필요하다. 원리 근거: 위 Fig.2 및 IEC 61340-4-7 §5.1의 펄스 피크 정의 https://www.iteh.us/catalog/standards/iec/6a2f1ca7-c424-4e18-acc3-72b5f77dcfc7/iec-61340-4-7-2025 .

## 3. (c) 카탈로그 계수 범위와 적용 한계

### 3.1 실제 도장 사례 장비와 소형 노즐 장비의 차이

| 장비/발행기관 | 공개 사양과 측정 조건 | 자료에서 도출할 수 있는 범위 |
|---|---|---|
| KEYENCE SJ-H108A(바, Yosri 사례의 모델) | 설치거리 50–2000 mm; 밸런스 ±30 V는 300 mm/22 Hz, 600 mm/10 Hz, 1500 mm/1 Hz, 0.3 m/s 하향풍, 0–40°C, 35–65% RH의 주석 조건. 허용 주변 RH는 35–85%, 비응축 | B에 대한 조건부 사양. 전 거리·전 습도 동일 ±30 V 보증으로 사용 금지. 해당 자료의 감쇠시간 원시 표 not found. https://www.keyence.com/products/static/ionizer/sj-h/models/sj-h108a/ |
| Panasonic ER-VW(스폿, 고주파 AC) | D≤1 s, 밸런스 ±10 V: 24 V, 노즐 전면 100 mm, 압력 0.25 MPa, RH≤65%에서 24 h 이상 보관한 전형 표본. 사용 공기압 0.05–0.5 MPa, 공급량 ≤60 L/min(ANR), 주변 0–55°C/35–65% RH 비응축 | 가정한 1차식에서 양·음 모두 k≥약 2.217 s⁻¹라는 조건부 하한(§3.3). 상한·반복 분산 not found. https://industry.panasonic.com/global/en/products/fasys/staticsys/staticsys/er-vw |
| Botron B486110(벤치형) | STM3.1-2000 기준이라고 표시한 양·음 감쇠시간 300/600/900 mm, 밸런스 ±5 V; 허용 0–40°C/20–70% RH 비응축, 팬 유량 16–41.7 CFM | 아래 §4.1 참조. 시험 시 정확한 풍량·온습도·거리별 실제 B not found. https://support.botron.com/user-manual/b486110-high-frequency-air-ionizer-user-manual/ |
| SHISHIDO BF-2MA-LV(송풍형, SSD 자료 Quatek 배포본) | 300 mm 중심에서 풍속 1.8–3.8 m/s, 공기량 1.2–3.2 m³/min, factory test 밸런스 ±1 V 미만, 환경 의존 명시; 0–40°C/15–85% RH 비응축 | §4.2의 두 감쇠 종료 전압 표로 모델 형태 점검 가능. 정확한 각 측정점 풍속·B 불확도 not found. https://www.quatek.com.hk/Public/Uploads/uploadfile2/files/20190313/20190313110459_5c88735b0159c.pdf |

비교의 핵심: Yosri 도장 사례는 85% RH, ASU 0.20 m/s를 보고했지만 KEYENCE의 ±30 V 사양의 명시 조건은 35–65% RH와 0.3 m/s 하향풍이다. 허용 운전 범위와 성능을 입증한 시험 범위는 다르며, 해당 실제 공장에 ±30 V를 그대로 부여할 증거는 없다. 출처: https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf ; https://www.keyence.com/products/static/ionizer/sj-h/models/sj-h108a/ .

### 3.2 공급 공기량별 성능: SMC IZT43

SMC Corporation, IZT40/41/42/43 series 카탈로그(발행연도 확정 not found), 인쇄 p.93, Technical Data → Static Neutralization Characteristics → ① Installation Distance and Discharge Time. 표준판 150×150 mm, 20 pF, 1000→100 V 시험. 다음은 공개 그래프의 판독 텍스트에서 추출한 근사값이며 원시 데이터가 아니다. 스크린샷 재확인에 실패했으므로 보간용 확정값으로 승격하지 않는다. https://ca01.smcworld.com/catalog/SNE-en/mpv/SNE-Ionizer-IZT40_en/data/SNE-Ionizer-IZT40_en.pdf .

| 거리 [mm] | 고속 카트리지 20 L/min D [s] | 60 L/min D [s] | 180 L/min D [s] | 250 L/min D [s] |
|---:|---:|---:|---:|---:|
| 500 | 약 4.5 | 약 1.0 | 약 0.6 | 약 0.4 |
| 1000 | 약 10 | 약 2.8 | 약 1.3 | 약 0.9 |
| 1500 | 그래프 범위 밖 | 약 5.5 | 약 1.8 | 약 1.3 |

동일 페이지에는 에너지 절약형 카트리지의 별도 그래프와 공기 퍼지가 없는 카트리지의 별도 곡선도 있다. 이를 혼합 적합하지 않는다. B=0으로 놓은 예시 계산에서 500 mm 조건의 k^(0)는 20 L/min에서 약 0.51 s⁻¹, 250 L/min에서 약 5.76 s⁻¹이다. 1000 mm에서 60 L/min이면 약 0.82 s⁻¹. 단순 근사치로서 이 표의 양·음 개별 값, 각 점의 실제 B, 원시 판 전압 시계열, 표본 수, 계측기 불확도는 **not found**. 공급 유량의 압축기 기준 상태 및 현장 부품의 국소 풍속을 별도 확인해야 한다.

### 3.3 계수 범위의 의미

Panasonic의 D≤1 s 및 |B|≤10 V 사양을 M1에 조건부로 넣으면 가장 작은 로그 인자는 ln(1010/110)≈2.217이다. 따라서 양·음 가지에서 k≥2.217 s⁻¹라는 선별용 하한을 얻는다. D의 하한이 없으므로 k의 유한 상한은 얻지 못한다. B=0 가정에서는 k≥2.303 s⁻¹이다. 이 값은 표준판/해당 장치의 전형 표본 데이터에 따른 계산이지 독립 측정한 도장 부품 계수가 아니다. https://industry.panasonic.com/global/en/products/fasys/staticsys/staticsys/er-vw .

Botron의 공개 D=1.4–6.3 s에서 B=0 근사 k^(0)=0.365–1.645 s⁻¹, τ=0.608–2.736 s, 명목 C=20 pF라면 R=τ/C≈30.4–136.8 GΩ, 구간 평균 순중화 전류 2.86–12.86 nA. 이 범위는 한 제품의 세 거리와 두 극성에 대한 역산이며 이온화기 일반의 R 또는 I_sat 범위가 아니다. https://support.botron.com/user-manual/b486110-high-frequency-air-ionizer-user-manual/ ; 표준판 용량 https://webstore.iec.ch/en/publication/68397 .

**not found:** 위 제품군의 도장용 3D 형상에서 독립 I–V 측정으로 얻은 R 및 I_sat의 원시값, 정량 차폐율, 방출기 수명에 따른 k(t), B(t)의 통계 분포, 유량-전력-전하 전달 효율. 이 값이 필요하면 신규 시험으로 보완해야 한다.

### 3.4 적용 범위 이탈을 판정할 조건

| 이탈 조건 | 근거 및 권장 처리 |
|---|---|
| 기하·지그·노즐 변경, 장애물 추가, 횡류 변화 | SMC IZS51 고장진단에 근거해 다른 교정 셀을 요구. https://www.smcworld.com/upfiles/manual/en-jp/files/DOC1092338.pdf |
| 사용 가능 온습도 범위 내이지만 성능 시험 조건 밖 | 위 KEYENCE 사례처럼 성능 보증과 사용 가능 여부를 별도 관리. https://www.keyence.com/products/static/ionizer/sj-h/models/sj-h108a/ |
| 높은 전위에서 이온 공급 포화 또는 낮은 전위에서 비단일 감쇠 | 일반 보고서의 비선형 회로를 후보로 두고 추가 독립 전류 측정; 아래 두 임계 시험도 확인. https://doi.org/10.1016/j.elstat.2003.11.006 ; https://www.quatek.com.hk/Public/Uploads/uploadfile2/files/20190313/20190313110459_5c88735b0159c.pdf |
| 펄스·빠른 ON/OFF에서 평균만 알고 피크 불명 | 위상별 검증 또는 unknown. Panasonic ER-VW는 반복 정지 입력 1 Hz 이하, CHECK 안정 검출에 연속 방전 2 s 이상이라는 장비별 조건을 명시한다. https://industry.panasonic.com/global/en/products/fasys/staticsys/staticsys/er-vw |
| 전극 오염, 송풍 실패, 유지보수 후 | 성능 교정 버전 변경. Botron 매뉴얼은 방출기 청소 예시로 100 운전시간마다를, Panasonic ER-VW는 약 주 1회를 제시한다. 서로 다른 장비의 관리 주기를 보편 수명으로 이식하지 않는다. https://support.botron.com/user-manual/b486110-high-frequency-air-ionizer-user-manual/ ; https://industry.panasonic.com/global/en/products/fasys/staticsys/staticsys/er-vw |
| 인화성/폭발성 환경 | 일반 벤치·노즐형 사양으로 도장부스 설치 안전성을 판단하지 않음. https://webstore.iec.ch/en/publication/651 ; https://support.botron.com/user-manual/b486110-high-frequency-air-ionizer-user-manual/ |

## 4. (d) 공개 데이터의 위치, 계측 불확도, 실무 결과

### 4.1 데이터 P1 — Botron B486110 양·음 CPM 공개표

Botron Company Inc., B486110 High Frequency Air Ionizer User Manual, 웹 매뉴얼(문서 발행일 not found; 사이트 ©2026), 제목 **Ionization Performance**의 표 및 그 아래 Ion Balance 문구. https://support.botron.com/user-manual/b486110-high-frequency-air-ionizer-user-manual/ .

| 거리 [mm] | D_+ [s] | D_- [s] | k_+^(0) [s⁻¹, 역산] | k_-^(0) [s⁻¹, 역산] |
|---:|---:|---:|---:|---:|
| 300 | 1.4 | 1.6 | 1.645 | 1.439 |
| 600 | 2.9 | 3.5 | 0.794 | 0.658 |
| 900 | 5.4 | 6.3 | 0.426 | 0.365 |

전 행의 원시 공개 표는 위 URL에 있고 오른쪽 두 열은 본 보고서 계산이다. 매뉴얼이 같은 절에서 제시하는 밸런스는 0±5 V 범위이다. 거리별 부호 있는 실제 B가 각각 +5 V 또는 −5 V였다는 뜻이 아니다. 시험 표준으로 EOS/ESD-STM3.1-2000을 명시하지만 사용 CPM, 계측 오차, 시험 시 팬 설정, 반복별 시계열 및 온습도는 **not found**. 표는 장비 성능 자료이지 독립 현장 성적서가 아니다.

### 4.2 데이터 P2 — SHISHIDO 두 종료 전압과 이온밸런스 그래프

SHISHIDO ELECTROSTATIC(SSD) WINSTAT BF-2MA-LV, *Sustainable ESD Solutions and New Technology / Ultra Low Ion-Balanced Ionizer* 자료, Quatek 배포 PDF, **Decay Performance & Ion Balance (Reference data)** 페이지의 두 표 및 밸런스 그래프. 정확한 원본 발행연도 not found. https://www.quatek.com.hk/Public/Uploads/uploadfile2/files/20190313/20190313110459_5c88735b0159c.pdf . 국내 JNJ Tech 카탈로그에도 동일한 300–900 mm 표가 재수록되어 있다. https://www.jnjtech.kr/pdf/2023_product_catalog.pdf . 동일 값의 반복 게재를 독립 재현이라고 세지 않는다.

명목 150 mm, 20 pF CPM. 괄호 안 수치는 음극 시간이며, 아래 표에서는 +/− 두 값을 슬래시로 표시한다.

| 팬 설정 | 거리 [mm] | ±1000→±100 V D_+/D_- [s] | ±1000→±10 V T_+/T_- [s] |
|---|---:|---|---|
| 최대 풍속 | 300 | 0.6 / 0.8 | 1.4 / 1.5 |
| 최대 풍속 | 600 | 1.2 / 1.6 | 2.4 / 3.2 |
| 최대 풍속 | 900 | 2.1 / 2.8 | 3.9 / 5.4 |
| 최소 풍속 | 300 | 1.3 / 1.6 | 2.4 / 3.1 |
| 최소 풍속 | 600 | 2.5 / 3.6 | 4.7 / 6.4 |
| 최소 풍속 | 900 | 4.6 / 7.0 | 8.4 / 11.6 |

전 행 출처: https://www.quatek.com.hk/Public/Uploads/uploadfile2/files/20190313/20190313110459_5c88735b0159c.pdf ; 동일 표 확인 https://www.jnjtech.kr/pdf/2023_product_catalog.pdf . 제조사 자료는 참고용 성능이라고 명시한다. 밸런스 그래프 및 공장 시험의 ±1 V 미만 설명은 있으나 각 표 셀의 부호 있는 오프셋 원시 샘플, 측정기 모델/불확도, 시계열 CSV는 **not found**. 그래프의 정확한 수치 판독은 스크린샷 실패로 보류한다.

두 임계 전압의 자료를 이용하면 B=0 가정에서 구간별 유효 감쇠율을 비교할 수 있다(본 보고서 유도).

$$k_{hi,s}=\ln(10)/D_s,\qquad k_{lo,s}=\ln(10)/(T_s-D_s).$$

예: 최소 풍속 900 mm의 음극 가지에서 k_hi=2.302585/7.0≈0.329 s⁻¹, k_lo=2.302585/4.6≈0.501 s⁻¹. 동일 상수 k 가정과 다른 거동을 시사한다. 단, 각 임계 시험이 동일 반복의 연속 측정인지 명시되지 않아 차이를 순수 물리 비선형성으로 확정하지 않는다. 위 자료의 B 사양과 환경 및 정확도에 대한 한계도 남는다.

### 4.3 데이터 P3 — 거리·오프셋·감쇠곡선을 공개한 Panasonic

Panasonic Industry ER-VW, 공식 제품 페이지 **Specifications** 및 **Charge removal characteristics**. https://industry.panasonic.com/global/en/products/fasys/staticsys/staticsys/er-vw .

- 측정 방식: 150 mm 정사각형 CPM 중심.
- 공개 위치: *Correlation between charge removal distance and ion balance*, *Correlation between charge removal distance and charge removal time*, *Charge removal field (0.50 MPa)*, *Air flow*의 그림.
- 수치 기준점: 100 mm, 0.25 MPa, 24 V에서 전형 표본 D≤1 s, |B|≤10 V. 이는 개별 signed B 측정값과 D의 원자료가 아니다.
- 위 그래프 이미지 직접 열기 시 cache miss가 발생하여 상세 그래프 숫자는 **not found**(수치 추출 보류); 원시 CSV/교정 불확도 **not found**.

이 데이터는 Q, d, B, D 사이를 교정표로 묶는 실무적 근거이며, 수치 적합은 원자료 확보 후 해야 한다.

### 4.4 계측기 사양에서 오차 예산 산정

Advanced Energy Industries, Inc.(2023), Monroe 288C Data Sheet p.2, *Technical Data*, https://www.advancedenergy.com/getmedia/f5f8e42f-927d-42f1-b558-f0f366ef541d/en-esd-monroe-288c-data-sheet.pdf . 아래는 독립적으로 선택할 수 있는 CPM의 제조사 사양 예시다. P1–P3에 이 기기가 실제 사용됐다는 증거는 없다.

| 항목 | 데이터시트 명세 |
|---|---|
| 전압 표시 정확도 | ±(판독값의 0.1% + 3 V) |
| 표시 분해능 | 일반 1 V; Balance 150 V 미만 0.1 V |
| 시간 정확도 | 판독값의 0.1% ±1 최하위 자리 |
| 시간 분해능 | 1000 s 미만 0.1 s |
| 시작/정지 전압 설정 정확도 | 설정값의 0.3% ±2.5 V |
| Electrometer 범위 | ±1200 V |
| 응답 시간 | 1 kV→0 V, 90→10% 기준 10 ms 미만 |
| 표준판 정전용량 | 20±2 pF |
| 판 자체 방전 | 200 mV/s 미만 |
| 온습도 센서 | 온도 ±2°C typical, 습도 ±5% typical; 습도 측정 범위 25°C에서 10–80% RH |

전 행 동일 데이터시트 p.2. 85% RH의 Yosri 사례 환경에는 이 계측기의 내장 RH 측정 범위가 충분하지 않다는 점에 주의한다. 별도 적합한 교정 환경 센서 및 CPM 자체 사용조건 확인 필요. 출처: https://www.advancedenergy.com/getmedia/f5f8e42f-927d-42f1-b558-f0f366ef541d/en-esd-monroe-288c-data-sheet.pdf ; https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf .

계산 예시: 100 V에서 표시 정확도 명세의 크기는 3.1 V, 1000 V에서는 4 V, 10 V에서는 3.01 V이다. 1.0 s 시간 표시의 명세를 절대 항 합산으로 읽으면 약 0.101 s이며, 0.1 s 구간의 빠른 제전 평가에는 표시 시간 분해능만으로 충분하다고 볼 수 없다. 전압 시작/정지 트리거의 오차도 별도다. 표시 분해능이 0.1 V여도 오프셋 측정 정확도가 ±0.1 V인 것은 아니다. 데이터시트의 사양 한계와 실제 교정 확대불확도 U는 구분한다.

공개 계측기 설명은 온습도, 날짜, 위치, 시험 프로토콜, 양극·음극 감쇠, 밸런스 및 피크 기록을 지원한다고 명시한다. https://www.advancedenergy.com/en-us/products/sense-and-measurement/esd-instrumentation/charge-plate-monitors/monroe-288c/ . 현장 측정에 이와 유사한 전자 기록 체계를 적용할 수 있으나 특정 모델의 구매가 요구되는 것은 아니다.

불확도 결합은 NIST Technical Note 1297(1994), §5–6을 참고한다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

$$u_c^2(y)=\sum_i\left(\frac{\partial y}{\partial x_i}\right)^2u_i^2+2\sum_{i<j}\frac{\partial y}{\partial x_i}\frac{\partial y}{\partial x_j}\mathrm{cov}(x_i,x_j),\qquad U=K u_c.$$

여기서 x_i는 입력량, u_i는 표준불확도, K는 포함인자. k의 불확도에는 D뿐 아니라 B와 시작·정지 전압의 기여가 있다. 표시 정확도 사양을 표준편차로 바로 사용하지 않으며, 반복 측정 및 설치 변동을 별도 항으로 둔다. M1에서 목표 전압에 대한 도달시간의 민감도 크기는 1/(k|V_f−B|) [s/V]이다. B가 목표에 접근하면 불확도 증폭이 커진다.

**증거 결측:** P1–P3 자체의 계측기 교정 성적서, 날짜, 소급성, 반복별 분산, 실제 기하 차폐 데이터의 불확도 **not found**. 다른 CPM의 성능 명세를 해당 데이터의 실측 불확도로 대입하지 않는다.

### 4.5 데이터 P4 — 실제 도장 품질과 잔류전위가 동일 지표가 아님

Yosri 등(2019), Journal of Advanced Research in Fluid Mechanics and Thermal Sciences 59(1), 29–37, Table 1(p.34)에서 인용한 연도별 집계값. https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf .

| 지표(논문의 백분율 표기) | Ave 2015 [%] | Ave 2016 [%] | 차이 [percentage point, 계산] |
|---|---:|---:|---:|
| Production pass rate | 91.36 | 91.21 | −0.15 |
| Dust | 3.21 | 4.13 | +0.92 |
| Fibre | 1.25 | 0.91 | −0.34 |

2016년 표에는 1–11월 값이 포함된다. 논문 본문의 1–8월 설명과 연도 집계 및 필터 교체 시점 서술이 일부 달라 표의 연도 평균을 우선 인용했다. 각 월의 검사 총수와 불량 건수, 표본별 인과 대조, 무작위 처리, 분모 정의의 상세 원자료는 **not found**. 위 표의 평균 차이를 통계적으로 유의한 인과 효과로 해석하지 않는다. 논문 Table 2(p.36)에는 PP 범퍼의 제전 전 표시 +1.5/−2.0 kV, 통과율 49.3%, ABS Back Door의 +6.4/−5.6 kV, 통과율 88.4% 등이 보고된다. 그룹 통합된 Ionizer Value 열은 동일 부품의 후처리 개별 값으로 해석하기 어려워 paired 데이터로 사용하지 않는다. 원문은 대부분의 제전 후 값이 0으로 나타났다고 서술하지만 개별 전후 수치·시간·불확도는 not found이다. 따라서 제전기 장착 전후에 먼지와 섬유 불량이 같은 방향으로 움직인다는 단순 가정에는 근거가 부족하다. 출처: 동일 논문 pp.34–36, Tables 1–2.

다른 산업 사례와 대비:

| 출처 | 벤더가 보고한 결과 | 근거의 한계 |
|---|---|---|
| KEYENCE 자동차 도장 사례(발행일 not found) | 불량률 3%→1.5%, −1.5 percentage point, 상대 50% 감소(계산) | 라인 ID, 표본 수, 분모, 전후 잔류전압 및 통제군 not found. https://www.keyence.com/ss/products/static/static-casestudy/automobile/painting.jsp |
| TRINC, 자동차 차체 도장 전 사례(발행일 not found) | 먼지 부착량 74% 감소 보고 | 수치 측정법, 분모, 전하/전위 및 교란 변수 not found. https://www.trinc.co.jp/english/solution/detail/43 |
| Yosri 등(2019) 실제 라인 | 섬유 지표 감소, 먼지 지표 증가, 평균 합격률 소폭 하락 | 관측 연구; 필터 교체 및 환경 등 동시 변화. https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf |

위 표의 목적은 실무에서 도장 불량을 함께 본다는 점과 성과가 조건 의존적임을 설명하는 것이다. 다른 회사의 성과를 시뮬레이션 불량률 개선계수로 이식하지 않는다. 제안 지표는 D_dust=N_dust/N_inspected, D_fibre=N_fibre/N_inspected, Yield=N_pass/N_inspected, 분자·분모의 건수 및 중복 불량 집계 방법을 명시한다. 잔류전위와 불량 지표 사이의 인과 전달 함수는 이번 조사에서 **not found**.

## 5. (e) 독립 검증 사례 및 사전 허용오차

### 5.1 공개 벤더표를 이용한 held-out 구조의 사후 재현 — 거리 보간

P1 Botron의 300 mm와 900 mm 행만 교정용으로 간주하고 600 mm 행을 평가용으로 분리한다. 이 보고서 작성 과정에서 이미 전체 표를 읽었으므로 진정한 블라인드 검증은 아니다. 절차를 보여주는 사후 재현 예시이다. 출처: https://support.botron.com/user-manual/b486110-high-frequency-air-ionizer-user-manual/ .

입력 이력: t=0부터 고정 d=0.600 m, 동일 모델 및 동일 시험 설정이라고 가정, V(0)=±1000 V, 최초 ±100 V 통과까지 ON. B=0을 명목 가정, 실제 |B|≤5 V라는 장비 표기는 조건부 참고. 시험 당시 정확한 팬 설정·시간이력 및 환경은 not found이다.

제안 보간: 거리의 로그 감쇠율을 선형 보간한다. 중앙점에서는 D_hat=√(D_300 D_900). 이 식을 선택한 것은 물리적 보편 법칙이 아니라 양수 계수의 보간 예시다.

| 관측량 | 예측 [s] | 공개 평가값 [s] | 예측−관측 [s] |
|---|---:|---:|---:|
| D_+ | 2.7495 | 2.9 | −0.1505 |
| D_- | 3.1749 | 3.5 | −0.3251 |

두 값의 MAE 약 0.238 s; RMSE 약 0.253 s. 계산은 공개 표에서 유도한 것이다. 거리별 signed B 평가값 not found, 따라서 오프셋 정확도 검증은 불가. 사전 합격 오차 예산과 해당 시험의 계측 불확도가 없으므로 이 표로 검증 합격을 선언하지 않는다.

### 5.2 두 임계 시험: 학술적 1차 모델이 실제 벤더 데이터에서 유지되는지 점검

P2 SHISHIDO의 ±100 V 도달시간만 모델 교정 입력, ±10 V 도달시간을 평가 출력으로 분리한다. B=0인 1차 모델은 같은 한 자리 감쇠 시간이 반복되므로 T_hat=2D이다. 출처: https://www.quatek.com.hk/Public/Uploads/uploadfile2/files/20190313/20190313110459_5c88735b0159c.pdf .

| 900 mm 조건 | D_100 [s] | T_hat,10 [s] | 공개 T_10 [s] | 예측−관측 [s] |
|---|---:|---:|---:|---:|
| 최대풍 + | 2.1 | 4.2 | 3.9 | +0.3 |
| 최대풍 − | 2.8 | 5.6 | 5.4 | +0.2 |
| 최소풍 + | 4.6 | 9.2 | 8.4 | +0.8 |
| 최소풍 − | 7.0 | 14.0 | 11.6 | +2.4 |

같은 거리의 다른 풍량에서 단일 감쇠율의 전압 구간 간 전이가 잘 맞지 않을 수 있다는 진단이다. 본 표 또한 사후 분석이며 B=0 가정, 반복 분리, 측정 불확도 및 표 작성 방법의 한계가 있다. 오차를 설명하기 위해 임의로 포화전류를 추가 적합하지 않는다. 독립적으로 측정한 전압–전류 데이터 또는 별도 다중 임계 시험이 요구된다.

### 5.3 진정한 held-out 현장 검증 계약: M127-PRACTICE-H1

다음은 새 시험 설계(제안), 공개 관측 결과는 **not found**. 장비를 실제로 구매하거나 위험 환경에 설치하라는 지시가 아니며 안전이 확보된 시험 환경에 한정한다. 공정 소유자가 목적과 안전을 승인한 뒤 시행한다.

| 항목 | 사전 봉인 내용 |
|---|---|
| 장비 선정 | 실제 라인 모델/노즐, 고립 CPM 및 안전한 시험 구역; 장비 교정·사용 가능 환경 확인 |
| 교정 세트 | 양·음 극성, 동일 모델의 개방 및 지정 지그 차폐 조건; 예시 거리 0.3/0.6/0.9 m, 팬 두 설정, 환경 고정. 각 조합에서 D_+, D_-, signed B, 피크 및 OFF 누설을 독립 측정. 장비 사양이 맞지 않으면 결과 열람 전 계약 수정 |
| 독립 평가 배치 | 별도 날짜·재설치된 같은 지그의 다른 CPM 위치(예: 0.45 m), 교정 도중 사용하지 않은 대표품; 조건별 계수 보간은 봉인 |
| 입력 이력 예시 | t=0, V=±1000 V의 CPM; 안정된 이온화기 유동에 0–2 s 개방 노출, 2–5 s 사전 교정된 차폐 상태 노출, 5–7 s 비노출/자연 감쇠, 7–10 s 다시 개방. 장비는 가능한 경우 상시 안정 운전, 부품 이동으로 노출 구간 변경. 실제 d(t), u(t), 자세 및 이벤트 시각 입력 |
| 예측 관측량 | 두 극성 V(t) [V], V(2), V(5), V(7), V(10), D_100 [s] 최초 도달 또는 미도달, 별도 판의 B_mean/B_min/B_max [V] |
| 시간 계측 | 예시 0.1 s 이하 비교 간격; 실제 계측 대역폭, 타임스탬프 및 이벤트 오차를 먼저 검토. 더 빠른 공정은 충분한 대역폭의 로거 필요 |
| 반복 | 각 극성과 배치별 독립 반복을 사전에 정함(예: 10회는 설계 예시, 표준 필수 횟수 아님). 반복 수와 결측 처리, 결과 공개 담당을 고정 |
| 봉인 | 모델 코드/계수표/설비 상태/유효 범위/데이터 분할/오차 예산/비교 시각을 해시로 고정. 평가 V(t)는 측정 담당만 보관. 재적합 후에는 새 holdout 필요 |

근거: IEC 동일 조건의 감쇠 및 오프셋 측정 https://webstore.iec.ch/en/publication/68397 ; SP3.3-2026 정기검증 https://www.esda.org/store/standards/product/465/ansiesd-sp3-3-2026/ ; SMC 장애물·기류 진단 https://www.smcworld.com/upfiles/manual/en-jp/files/DOC1092338.pdf ; Advanced Energy 계측 기록 사양 https://www.advancedenergy.com/en-us/products/sense-and-measurement/esd-instrumentation/charge-plate-monitors/monroe-288c/ . 수치 스케줄과 시험 설계는 본 보고서 제안이다.

오차의 단위와 분모:

$$e_{V,j,i}=\widehat V_j(t_i)-V_{obs,j}(t_i),\qquad RMSE_{V,j}=\sqrt{\frac{1}{N_j}\sum_{i=1}^{N_j}e_{V,j,i}^2}.$$

$$e_D=\widehat D-D_{obs}\ [s],\quad e_B=\widehat B-B_{obs}\ [V],\quad E_{exit,j}=|\widehat V_j(t_{exit})-V_{obs,j}(t_{exit})|\ [V].$$

N_j는 사전에 정한 공통 비교 시각 중 유효한 관측 수이다. 예정된 전체 시각수와 결측수를 함께 저장한다. 미도달은 검열로 기록하고 0초로 대체하지 않는다. 관측값이 0 근방일 때 상대오차 백분율로 판정하지 않는다. 극성 및 차폐면마다 오차를 남기고 평균 하나로 숨기지 않는다.

사전 허용오차를 선택하는 순서(제안):

1. 실제 품질 소유자에게 허용 잔류전위/전계 등 관측량의 단위와 한계를 받는다. 도장 합격 한계는 not found이며 CPM의 ±100 V, S20.20 ±35 V를 자동 전용하지 않는다.
2. 모델이 제어에 쓸 변수의 최소 변화(이동 시간, 속도, 노즐 설정)를 정하고 공정 결정을 뒤집지 않을 수치 오차 예산을 할당한다.
3. 계측기의 독립 교정 및 반복 측정으로 U_diff를 산출한다. 입력·모델 계수 불확도와 관측 불확도의 상관도 고려한다. 측정이 오차 예산보다 부정확하면 계측기를 개선하거나 보류한다.
4. 예시 개발 계약으로 Δ_exit=20 V, Δ_RMSE=30 V, Δ_D=0.3 s, Δ_B=10 V를 가정할 수 있다. 이는 사용자가 미리 승인할 예시일 뿐 이번 공개 데이터로 사후 합격을 정하는 기준도, 산업 규격값도 아니다.
5. 보수적 예시 판정: |e|+U_diff≤Δ이면 합격, |e|−U_diff>Δ이면 불합격, 그 사이 불확정. RMSE와 피크도 그 지표에 맞는 불확도 계산이 필요하다. 공개 데이터의 U_diff가 없는 경우 결과는 수치 재현 오차만 제시하고 합격을 주장하지 않는다.

불확도 방법의 근거: NIST TN1297(1994) §5–6 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

### 5.4 실제 제품 승격: M127-PRACTICE-H2

CPM 교정 후 독립 제품군 시험을 별도로 둔다. 같은 전위계/전계계와 센서 거리에서 개방면, 뒤쪽, 모서리, 지그 뒤 면 등 사전에 지정한 구역을 입구 및 도장 직전에 측정한다. 절연체의 국소 관측과 고립 금속의 자유전하는 다른 측정 계약을 적용한다. CPM에 맞춘 R을 실제 제품 C에 무조건 대입하지 않는다. 제품 이동 구간에서 재대전이 의심되면 제전기 출구와 도장 입구를 따로 평가한다.

평가 대상은 두 가지: (i) 실제 V_out,j 또는 E_out,j의 오차, (ii) 별도로 계측한 먼지·섬유·도막 결함 수와 검사 총수. 동일 물질/지그/풍속 및 실제 유효 처리시간이 확보되지 않으면 P1/P2의 k를 직접 전이하지 않는다. 근거: IEC 61340-2-1 https://webstore.iec.ch/en/publication/76893 ; Yosri 등(2019) 도장 지그 및 실제 생산 관측 https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf . 해당 방식의 독립 블라인드 실측 결과는 **not found**.

## 6. 공통 물리 엔진 및 AMS에 도입할 실무 설계

### 6.1 공정 어댑터(제안)

| 데이터 계층 | 최소 필드 |
|---|---|
| 기기 자산 | asset_id, model_id, nozzle_id, firmware, mode, frequency, alarm, maintenance_history |
| 측정 지그/부품 | object_type(CPM/coupon/part), material, fixture_id, grounding, geometry_revision, surface_region_id |
| 입력 이력 | physical_time_s, emitter_on, airflow_on, distance_m, local_air_speed_m_s, flow_direction, pressure_Pa, flow_ref_m3_s, RH, temperature, shielding_class |
| 교정/근거 | D_pos_s, D_neg_s, B_signed_V, B_min_V, B_max_V, k_pos_s_inv, k_neg_s_inv, coefficient_source, source_url, table_or_figure, measurement_uncertainty, valid_domain |
| 결과/원장 | V_out, observable_type, q_if_identified, exposure_s, energy_J, air_volume_ref_m3, uncertainty, domain_flag |
| 유지관리 | qualification_status, verification_date, calibration_version, clean_before_after, drift_alert, failed_test_id |

운용 의사코드:

    for interval in split_at_physical_events(history):
        if outside_calibration_domain(interval):
            flag_unknown()
            continue_or_stop_by_declared_policy()
        params = lookup_by_asset_fixture_region_and_settings(interval)
        for region in regions:
            update_signed_state_with_exact_exponential(params, dt)
            record_offset_peak_envelope_if_available()
        accumulate_measured_utilities()
    export_final_observable_and_validation_status()

이벤트 기준으로 Δt를 분할하며, 교정 범위를 벗어나면 자동으로 0 V를 넣지 않는다. 상태를 저장하고 재개할 때에는 현재 V, 필요한 경우 q와 용량 상태, 교정 버전, 시각, 위상/장비 상태 및 미적용 이벤트를 함께 복원한다. 구현 비용 또는 실행 시간 실측은 **not found**. 원리 근거: IEC 시험 구조 https://webstore.iec.ch/en/publication/68397 ; SMC PLC/IO-Link 상태 및 밸런스 모니터링 자료 https://ca01.smcworld.com/catalog/SNE-en/mpv/SNE-Ionizer-IZT40_en/data/SNE-Ionizer-IZT40_en.pdf ; Panasonic CHECK/ERROR/DSC 신호 https://industry.panasonic.com/global/en/products/fasys/staticsys/staticsys/er-vw .

### 6.2 현장 고장 분류에 연결할 수 있는 관측

| 증상 | 우선 분리할 원인 후보 | 모델/계측 조치 |
|---|---|---|
| 양·음 D 모두 증가 | 거리 변화, 막힘, 외부 유동, 오염, 송풍 불량 | 두 극성 D 재측정, 장비·배치 확인 |
| 한 극성만 느려짐 또는 B 이동 | 균형 조정, 극성별 방출 상태 변화 | 양·음 계수와 signed B를 각각 측정 |
| 평균 B 양호하지만 피크 큼 | 펄스 모드, 시작 과도, 측정창 | 위상·관측창 및 peak 확인 |
| CPM은 양호, 실제 제품 일부 면만 높은 전위 | 차폐, 지그, 외부 전하/측정기하 | 작은 지그 또는 실제 구역 측정; 교정 셀 추가 |
| 전위 낮아짐에도 도장 불량 증가 | 공기 오염, 필터·작업환경, 형상 등 별도 요인 | 제전 원인으로 단정하지 않고 품질 원장 별도 분석 |

이 표는 진단 후보 매핑이지 특정 증상이 원인을 확정하는 법칙이 아니다. 근거: SMC IZS51 Troubleshooting https://www.smcworld.com/upfiles/manual/en-jp/files/DOC1092338.pdf ; Advanced Energy 펄스 노트 https://www.advancedenergy.com/getmedia/f2efb190-80e0-4ab3-9c0f-56598f9aa81a/en-esd-balancing-pulsed-ionizers-application-note.pdf ; SP3.4-2026 https://www.esda.org/store/standards/product/466/ansiesd-sp3-4-2026/ ; Yosri 등(2019) https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf .

### 6.3 안전 및 규제 경계

실무에서 도장 전 정전기를 제거하는 장비와 도장 과정에서 의도적으로 전기장을 사용하는 장비는 구별한다. 일반 CPM 시험과 품질 모델은 점화 위험 평가의 대체가 아니다. IEC TS 60079-32-1의 적용 및 현지 방폭 규정에 맞는 전문 검토가 필요하다. https://webstore.iec.ch/en/publication/651 . SHISHIDO DC-ESR-CL-S2 매뉴얼은 비방폭 제품을 가연성 가스나 용제가 있는 도장부스에 설치하지 말라고 명시한다. https://www.staticclean.com/wp-content/uploads/2018/05/DC-ESR-C-Ionizer-Manual.pdf . Panasonic도 인화성 물질 근처 사용을 금지한다. https://industry.panasonic.com/global/en/products/fasys/staticsys/staticsys/er-vw . 사용자의 특정 공장의 위험 구역, 실제 방폭 인증, 국내 규정 적합성은 **not found**(정보 미제공).

## 7. 근거의 판정, 조사 한계 및 미해결 과제

| 증거 항목 | 상태 |
|---|---|
| 감쇠시간·오프셋의 표준적 구분 | 확립. IEC/ESDA 공개 표준 설명 및 미리보기 |
| 설치 후 반복 정기검증, 좁은 공간용 지그 | 관행/표준. 2026년 SP3.3/SP3.4 공개 발행처 |
| 거리/풍량별 벤더 감쇠 데이터 | 조건부 참고자료. SMC, Botron, SHISHIDO, Panasonic |
| 감쇠 2구간 모델 형태의 체크 | SHISHIDO 공개 자료 기반 사후 수치 비교. 독립 검증 합격 아님 |
| 실제 도장 환경과 전후 생산율 | Yosri 등(2019) 현장 관측. 벤더 사례는 별도 자기보고 |
| 실제 부품의 완전한 paired 전위·풍속·시간·차폐 원시 데이터 | not found |
| 벤더별 signed offset의 거리별 원시 시계열 및 동일 시험 계측불확도 | not found |
| 실제 공장 도장 합격 전압 및 전위→불량 인과식 | not found |
| 정량 차폐율의 형상 일반화 및 유틸리티→이온 전달 효율 | not found |
| 진정한 사전등록 블라인드 검증 결과 | not found |

조사 접근 한계: IEC/ANSI/ESD 표준 전문은 확보하지 못했고 공개 범위 및 미리보기를 확인했다. 최신 SP3.4 소개의 직접 열기와 SHISHIDO 계측 안내 직접 열기는 실패하여 검색 색인의 범위만 사용했다. Yosri PDF p.33 및 Advanced Energy 펄스 노트 p.2는 실제 페이지 스크린샷을 확인했으나 Yosri의 Tables 1–2 페이지, SMC 카탈로그 그래프, SMC 고장진단, Monroe 데이터시트, SHISHIDO 카탈로그·매뉴얼의 일부 스크린샷은 cache miss가 발생해 PDF 추출 텍스트로 확인했다. Panasonic 그래프의 직접 이미지 접근도 실패했다. 따라서 SMC 그래프 판독은 근사/잠정, Panasonic 상세 그래프 숫자는 not found로 남긴다. 다른 시험의 계측기 명세로 원자료 불확도를 대체하지 않았다. 제안한 보간 규칙·노출 스케줄·허용오차는 공정 소유자 승인 없이 선택한 연구 설계 예시임을 명시한다. 공개 평가값은 이미 읽었으므로 두 사후 검증 예시는 독립 사전등록 실험이 아니다.

현장 실무 관점의 최종 결론: 이 공정의 우선 구현은 저차 상태식 하나에 모든 물리현상을 압축하는 것이 아니라, 장비별 CPM 성능 데이터와 실제 부품의 관측 계약 사이를 연결하는 것이다. 벤더 성능표는 초기값, 독립 적격성 시험은 교정, 주기적 검증은 drift 감시, 실제 제품 held-out은 최종 채택 근거로 역할을 분리한다.

## 8. 우리 사례에서 바뀌는 사항 → 근거 URL (최종 표)

| ID | 무엇이 바뀌는가 | 출처 URL |
|---|---|---|
| P-R1 | CPM 감쇠와 오프셋의 장치 적격성 시험을 설치 후 정기검증과 분리 | https://webstore.iec.ch/en/publication/68397 ; https://www.esda.org/store/standards/product/465/ansiesd-sp3-3-2026/ |
| P-R2 | 좁은 홈/지그는 작은 시험 지그와 실제 부품 관측을 별도 교정 | https://www.esda.org/store/standards/product/466/ansiesd-sp3-4-2026/ ; https://webstore.iec.ch/en/publication/76893 |
| P-R3 | 극성별 D/B에서 지수 감쇠 계수 역산, 거리·풍량 lookup 및 범위 이탈 표시 | https://support.botron.com/user-manual/b486110-high-frequency-air-ionizer-user-manual/ ; https://ca01.smcworld.com/catalog/SNE-en/mpv/SNE-Ionizer-IZT40_en/data/SNE-Ionizer-IZT40_en.pdf ; https://doi.org/10.1016/j.elstat.2003.11.006 |
| P-R4 | 장비 사용 가능 조건과 성능 확인 조건을 분리; 현장 RH/국소 풍속을 기록 | https://www.keyence.com/products/static/ionizer/sj-h/models/sj-h108a/ ; https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf |
| P-R5 | 공급 유량·실입력 전력·방출 ON/OFF를 독립 원장 및 입력으로 관리 | https://industry.panasonic.com/global/en/products/fasys/staticsys/staticsys/er-vw ; https://ca01.smcworld.com/catalog/SNE-en/mpv/SNE-Ionizer-IZT40_en/data/SNE-Ionizer-IZT40_en.pdf |
| P-R6 | 차폐/인접 장비/오염을 교정 상태로 추가하고 청소·점검 후 다시 측정 | https://www.smcworld.com/upfiles/manual/en-jp/files/DOC1092338.pdf ; https://support.botron.com/user-manual/b486110-high-frequency-air-ionizer-user-manual/ |
| P-R7 | 평균 B와 피크·과도 구간을 별도 보존 | https://www.advancedenergy.com/getmedia/f2efb190-80e0-4ab3-9c0f-56598f9aa81a/en-esd-balancing-pulsed-ionizers-application-note.pdf ; https://www.iteh.us/catalog/standards/iec/6a2f1ca7-c424-4e18-acc3-72b5f77dcfc7/iec-61340-4-7-2025 |
| P-R8 | 100 V 및 10 V 두 임계 데이터를 이용한 모델 구조 검증; 비선형성 단정 금지 | https://www.quatek.com.hk/Public/Uploads/uploadfile2/files/20190313/20190313110459_5c88735b0159c.pdf ; https://www.jnjtech.kr/pdf/2023_product_catalog.pdf |
| P-R9 | 불확도와 분해능을 분리; 모델·관측 오차 예산 및 독립 holdout 사전등록 | https://www.advancedenergy.com/getmedia/f5f8e42f-927d-42f1-b558-f0f366ef541d/en-esd-monroe-288c-data-sheet.pdf ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
| P-R10 | 실제 도장 불량 예측은 잔류전위 모델과 별도 검증 | https://www.akademiabaru.com/doc/ARFMTSV59_N1_P29_37.pdf ; https://www.keyence.com/ss/products/static/static-casestudy/automobile/painting.jsp ; https://www.trinc.co.jp/english/solution/detail/43 |
| P-R11 | 방폭·접지·점화위험 적합성을 별도 판정하고 품질 모델로 안전 승인 금지 | https://webstore.iec.ch/en/publication/651 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.107 ; https://www.staticclean.com/wp-content/uploads/2018/05/DC-ESR-C-Ionizer-Manual.pdf |
