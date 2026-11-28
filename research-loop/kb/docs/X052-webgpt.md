---
id: X052-webgpt
question_id: X052
domain: environment-energy
source: webgpt
title: 재이용수 오염 축적과 막 성능
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #29 — 재이용률을 높여도 오염물 축적이나 막 성능 저하가 발생할 수 있어 물 수지와 품질을 함께 계산해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X052 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 용수 재이용 루프: 취수 절감, 오염물질 축적, 처리용량 및 에너지의 동시 검증

- 조사일: 2026-11-28.
- 목적: 제조 시뮬레이터에서 장비별 물 수요와 공장 공동 유틸리티의 공급 능력, 수질, 막 상태 및 전력 사용을 연결하는 축약 모델의 설계 근거 및 검증 자료 확보.
- 방법: 일반 웹 검색으로 지정 문헌 3건, 관련 반도체 실험·파일럿·실증 연구, SEMI/ASTM 안내, 싱가포르 PUB, 장비 제조사 DuPont, 대학 실증 포스터와 사업자 공시를 조사했다. 직접 열람 가능한 본문, 표, 그림 설명 및 PDF 페이지를 확인했다. 일부 ScienceDirect 원문은 403, MDPI/PMC 직접 접속은 429 또는 CAPTCHA였으나 검색 색인의 출판사 본문·표 및 기관 저장소에서 확인된 범위는 별도로 표시한다. 전 원문의 직접 열람을 완료한 것은 아니다. 원시 파일을 내려받지 못한 경우 이를 실측 재현 완료로 간주하지 않는다.
- 판정 표기: **확립** = 보존법칙 또는 명시적 정의, **관행/지침** = 표준·운영 가이드, **측정** = 해당 연구 조건에서의 측정 또는 저자 보고, **사례** = 기관·기업 보고(독립 검증과 구별), **논쟁/조건부** = 기작·일반화·비용 비교에 제한이 있음, **제안** = 본 보고서의 모델·판정 계약으로 아직 제품에서 검증되지 않음. 검색에서 확인하지 못한 자료는 **not found**.
- 가정: 액상 물을 밀도 일정인 비압축성 유체로 우선 모델링하고 시간에 따라 변하는 유량·수질·막 성능을 다룬다. 개별 팹의 공정별 허용 농도, 배관, 막 모델, 전력계 데이터, 방류 허가 조건은 제공되지 않았으므로 임의의 실제 값으로 채우지 않는다. 외부 재생수와 현장 내부 재순환을 분리한다. 공통 물리 엔진의 상태 저장/복원 방식과 호환되는 설계안을 제시하되 현재 구현 완료를 의미하지 않는다.

## 0. 요약 및 채택 판정

**결론: 회수율 최대화 모델이 아니라, 수질·물질수지·처리용량에 의해 제한되는 다중 등급의 물 네트워크 모델을 채택한다.** 공정 장비가 요구하는 물의 양, 품질, 공급 시점을 먼저 충족시키고, 실제로 사용할 수 있는 회수수를 공급한 뒤 남는 수요를 신수로 충당한다. 오염물질을 막에서 없애는 대신 농축수, 슬러지, 흡착제, 분해 생성물 등으로 이동시켜 계량한다. 막의 유량 성능과 오염물질별 제거 성능은 독립 상태로 관리한다.

근거: SEMI F98-0326은 재이용 목적과 수질·규제에 따른 경로 선택을 다루고, DuPont은 수리적 회수율과 화학적 회수율을 구분한다. https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf

정량 근거의 핵심:
- Jonghun Lee 등(2025)의 실제 반도체 폐수 UF+2단 RO 파일럿은 75% 초과의 회수율과 DOC 0.5 mgC/L를 보고했다. 후속 실험실 UPW 제조에서 비저항 18.2 MΩ·cm 이상, DOC 1 ppb 미만을 얻었지만 요소 및 금속-유기물 복합체가 남을 수 있었다. 원시 자료는 요청 제공이다. https://doi.org/10.1016/j.desal.2025.119115
- Juyoung Lee 등(2023)의 실제 반도체 폐수 벤치 실험에서는 90% 회수에서 RO 제품수의 TMAH가 3.0 mg/L, TOC 5.6 mg/L, TDS 23.9 mg/L였다. 90%라는 동일 회수율이라도 NF 제품수는 TMAH 9.1 mg/L였다. 회수율은 수질 보증이 아니다. https://www.mdpi.com/2077-0375/13/3/336
- Deokhwan Kim 등(2026)은 실제 폐수에 오염물질을 첨가한 실험에서 500 mg/L 첨가 조건의 최종 TMAH 1.4 mg/L, Ca 4.1 mg/L, B 4.3 mg/L를 보고했다. 원시 데이터는 요청 제공이며, 팹 POU 수질 충족을 의미하지 않는다. https://doi.org/10.1016/j.dwt.2026.101772
- 싱가포르 Micron 스크러버 배수 실증의 연구팀 포스터에는 0.734 kWh/m³, 운영비 S$0.96/m³가 보고되어 있다. 냉각탑 보충수 경계이며 UPW 제조까지의 소비전력이 아니다. https://www.ntu.edu.sg/docs/librariesprovider88/newri-domains/aebc/4-aebc-poster_water-saving-solutions-for-wafer-fab-and-semi-con-ind.pdf

**현 단계 채택:** 보존형 네트워크와 경로별 품질 게이트, 막의 유효 계수 및 처리용량, 전력 계측은 채택 권고. 특정 팹의 절감률·최적 회수율·고장시 수질 예측 정확도는 미확정. 실측 시계열을 사용한 독립 replay의 성공 여부는 not found/미실시.

## 1. 경계 및 라우팅에 필요한 데이터

### 1.1 물 네트워크

제안하는 방향 그래프:

    외부 신수 ───────┐
    외부 재생수 ─────┼→ 원수/UPW 전처리 → RO → EDI/혼상수지/UV 등 → UPW 저장·분배 → 공정 장비
    승인된 내부 회수수 ┘                                                         │
                                                                                ↓
    스크러버/냉각탑/기타 ← 적합한 저등급 회수수 ← 품질 분류·저장 ← 분리 배수 ← 공정별 배출
                                  ↑                     │
                                  └── MF/UF/ACF/IX/RO ──┤
                                                        └→ 농축수/폐수처리/슬러지/외부 배출

실제 선택지는 유입수의 성상과 목적에 따라 다르다. 위 설비 배열을 모든 팹의 고정 순서로 사용하지 않는다. RO 농축수의 재처리와 RO 투과수를 다시 처리하는 2-pass는 다른 연결이다. 2단 농축수 회수, 2-pass, 농축수의 일부 재순환, UF 역세척수를 각자 독립 간선으로 표현한다. 근거: SEMI F98 https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; PUB 2022 가이드 pp. 13–17 https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf ; DuPont Tech Fact pp. 6–7 https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf

| 경계 | 유입 및 수요 | 유출 및 서비스 | 반드시 별도 계측(제안) |
|---|---|---|---|
| 장비/레시피 | 요구 유량, 시간, 수질 등급, 압력, 온도 | 실제 공급량, 완료된 세정/공정량, 배출수 | 장비 ID, recipe step, 공급/배출 적산, 시각, 배수 계통 ID, 화학물 투입 |
| 저장조/배수 헤더 | 원수·회수수·다른 배수 | 처리설비 feed, 우회, 넘침 | 탱크 수위/부피, 교반 여부, 유입/출 농도, 체류시간, 분석 결과의 지연 |
| 개별 처리장치 | feed, 세정수, 약품, 전력 | permeate, reject, 역세척수, 폐수, 슬러지 | 유입/투과/농축 유량·농도, 압력, 온도, 막 면적, 전력계, 모드 |
| UPW 생산/분배 | 원수 및 승인된 회수수 | 적합 UPW, reject, 순환 반환 | 실제 공급 및 순환 유량 분리, POD/POU 품질, 저장수량, UV/펌프/EDI 전력 |
| 공장 경계 | 외부 신수, 외부 재생수, 약품으로 들어오는 물 | 방류, 외부 위탁, 증발, 제품·폐기물에 포함된 물 | 모든 외부 계량기 및 기말 재고, 생산량, 유틸리티 전력, 외부 수원 종류 |

제안의 출처: SEMI F61/F63/F75/F98 개요 https://www.semi.org/en/products-services/standards/standardsfaq ; PUB 가이드 https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf

장비에서는 공급된 유량뿐 아니라 적합한 품질의 공급량을 기록해야 한다. 예를 들어 1 m³가 물리적으로 전달되었으나 특정 오염물질 한도를 위반했다면 수요 충족으로 계상하지 않는다. 유틸리티의 공통 펌프 전력을 각 장비에 전량 중복 청구하지 않는다. 공유분 배분은 별도 회계로 두고 공장 총계와 일치시킨다. [제안]

### 1.2 라우팅 시점의 최소 상태 스키마

| 필드 묶음 | 필수 항목(권고) | 단위·주의점 |
|---|---|---|
| 흐름 식별 | source/destination ID, stream ID, 밸브 상태, recipe, 시간, 경계 | 라우팅 전후 ID 유지 |
| 물량 | Q, 누적 V, 사용 가능량, 탱크 V/Vmax, 유량 상한·하한 | m³/h, m³ |
| 유기물 | TMAH/TMA⁺, 요소(urea), DOC/TOC, 필요시 IPA, PFAS 개별물질 | mg/L 또는 μg/L; 탄소질량 mgC/L와 화합물 질량 구별 |
| 무기물 | F⁻, Ca²⁺, Mg²⁺, Na⁺, Cl⁻, SO₄²⁻, NH₄⁺/NH₃, NO₃⁻, B, 용존/총 SiO₂, 금속 및 착물 | mg/L, μg/L; N 기준과 이온 기준 별도, 총량과 용존형 별도 |
| 분산상 | 입자 크기별 개수, TSS, 탁도, 미생물 | counts/L, mg/L, NTU, CFU 또는 MPN/부피; 상호 대체 금지 |
| 일반 수질 | pH, 온도, 전기전도도, 비저항, 알칼리도, 산화제 잔류, 필요시 용존 산소 | pH 무차원; °C, μS/cm, MΩ·cm; 측정온도 및 보정기준 |
| 막·전처리 상태 | 막 종류·면적·사용 시간, 정상화 flux, salt passage, feed/concentrate/permeate P, 차압, TMP, 오염 부하, 세척 상태, 수지 용량, 파과 | LMH, bar, kg 또는 등가량; 각각 별도 기록 |
| 품질 관측 | measured_at, available_at, sample location, 방법, LOD/LOQ, 불확실성, 검교정 및 센서 상태 | 결과 도착 전 값을 미래 정보로 사용하지 않음 |
| 에너지·비용 | 전력 kW/kWh, 약품·막 교체, 배출/위탁 처리량, 수원별 단가 | 전기와 열 에너지 구별, 비용 통화·기준연도 |

물질 선택 근거: Jonghun Lee 등 2025 https://doi.org/10.1016/j.desal.2025.119115 ; Juyoung Lee 등 2023 https://www.mdpi.com/2077-0375/13/3/336 ; Deokhwan Kim 등 2026 https://doi.org/10.1016/j.dwt.2026.101772 ; SEMI F75의 품질감시 목적 https://www.semi.org/en/products-services/standards/standardsfaq ; DuPont 세척/정상화 지침 https://www.dupont.com/content/dam/dupont/amer/us/en/water-solutions/public/documents/en/RO-NF-FilmTec-Cleaning-Procedures-Manual-Exc-45-D01696-en.pdf

TOC, TDS, 전도도, 탁도는 각각 별도의 지표다. TOC를 개별 유기물 질량에 더해 오염물질 총 질량을 계산하지 않는다. 전도도만으로 요소·TMAH·PFAS·금속 모두를 검증할 수 없으므로 분석에 없는 항목을 0으로 간주하지 않는다. pH 혼합은 수소이온 활동도/알칼리도 및 화학 평형을 고려하고 pH 숫자를 유량 가중 평균하지 않는다. [제안 및 화학적 모델 가정; 근거: 위 2025/2023 논문의 서로 다른 유기물 제거 결과 및 F75]

### 1.3 품질별 목적지

싱가포르 PUB, Best Practice Guide in Water Efficiency – Wafer Fabrication and Semiconductor Sector, v2, 2022, Table 3 및 pp. 13–17에는 공정 배수를 원천 분리하여 유입 성상에 맞추어 재이용하는 예가 제시된다. 아래는 그 표의 일부 수치를 이용한 독자적 경로 분류이며 **유입 분류의 예시이지 POU 허용농도가 아니다.** 원문 PDF 13, 16, 24쪽을 직접 확인했다. https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf

| 배수 유형 | PUB 유입 분류의 예 | 가능한 처리·목적지(설계 예시) |
|---|---|---|
| 비교적 깨끗한 린스 회수 | 전도도 <10 μS/cm, TOC <0.5 ppm | MF/UF 이후 적합한 DI 계통·냉각·스크러버 |
| CEDI 2차 루프 reject | 전도도 <10 μS/cm, B <100 ppb | 붕소 전용 수지 및 활성탄 후 UPW 제조계통 |
| 일반 회수 폐수 | 전도도 <800 μS/cm, TOC <1 ppm | UF/RO 후 용도별 탱크 |
| CMP 배수 | 단일 보편 농도값 not found | 입자 제거 후 활성탄/IX/RO 등을 용도에 맞게 선택 |
| 농축 산성·불소·유기성 배수 | 세부 허용치는 시설마다 확인 | 분리 처리 또는 폐수처리 경로, 무조건 재이용 금지 |

SEMI F98-0326(2026년 3월 개정, 공식 페이지 현행 표기)은 냉각계통·스크러버·UPW 전단·POU abatement 등을 구분한다. F63-1224(2024년 12월 개정, 공식 페이지 현행 표기)는 32 nm 이하 제조용 UPW 품질 지침과 POU까지의 관리 목적을 설명한다. F61/F75와 함께 적용한다. 표준의 전체 최신 수치표는 공개 페이지에서 확보하지 못했다: not found. https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; https://store-us.semi.org/products/f06300-semi-f63-guide-for-ultrapure-water-used-in-semiconductor-processing ; https://www.semi.org/en/products-services/standards/standardsfaq

ASTM D5127-13(2018)은 공정 및 선폭에 따른 POD(분배점) 수질 가이드이며, POU에 그대로 대입하거나 현재 개별 팹의 구매사양으로 간주해서는 안 된다. 공개된 2013판의 일부 예시: E-1.3 비저항 18.2 MΩ·cm(25°C), TOC 1 μg/L, 총 silica 0.5 μg/L. 이는 오래된 분류의 참고값이고 최신 첨단 노드나 재이용 원수의 한도를 정하는 수치가 아니다. https://store.astm.org/d5127-13.html ; https://store.astm.org/standards/d5127

## 2. 물 및 오염물질의 지배방정식

다음 수식은 물질수지와 공학적 축약 모델을 구분하여 제시한다. 모든 Q는 별도 언급이 없으면 m³/h, V는 m³, C는 mg/L, 시간 t 및 Δt는 h이다. 이 단위계에서는 1 mg/L = 1 g/m³이므로 QC의 단위는 g/h이다. kg/h가 필요하면 1,000으로 나눈다. 모든 회수율과 제거율은 수식에서 0–1의 비율이다.

### 2.1 저장조, 공정 및 전체 공장

[확립: 보존식; 구현은 제안] 완전혼합 저장조 j, 화학종 i에 대해 질량 M_{ji}=V_j C_{ji} [g].

$$
\frac{dV_j}{dt}=\sum_a Q_{aj}-\sum_b Q_{jb}+Q_{\mathrm{chem},j}-Q_{\mathrm{evap},j}
$$

$$
\frac{dM_{ji}}{dt}=\sum_a Q_{aj}C_{ai}-\sum_b Q_{jb}C_{ji}+G_{ji}-D_{ji}
$$

G [g/h]는 공정 첨가, 용출, 화학반응에 의한 생성 등으로 구분하며 D [g/h]는 반응 소비·흡착·침전·휘발 등이다. D의 각 항은 별도 상태 또는 다른 물질/경계 유출로 기록한다. 순수 증발은 비휘발성 물질의 질량을 줄이지 않는다. 휘발성 물질이면 기상 간선이 필요하다. 흡착된 질량을 지워서는 안 된다. 반응물 종 자체의 보존이 성립하지 않는 경우 생성물과 원소 수지를 사용한다.

이산 틱의 예:

$$
V_j^{k+1}=V_j^k+\Delta t(\sum Q_{\mathrm{in}}-\sum Q_{\mathrm{out}}+Q_{\mathrm{chem}}-Q_{\mathrm{evap}})
$$

$$
M_{ji}^{k+1}=M_{ji}^k+\Delta t(\sum Q_{\mathrm{in}}C_{\mathrm{in},i}-\sum Q_{\mathrm{out}}C_{ji}^k+G_{ji}-D_{ji})
$$

$$
C_{ji}^{k+1}=M_{ji}^{k+1}/V_j^{k+1}\quad(V_j^{k+1}>0)
$$

부피가 0인 경우 농도는 undefined, 잔존 고형물은 별도 상태로 보존한다. 틱 중 방출가능량과 탱크 공간을 초과할 때 실제 간선 유량을 제한하거나 내부 하위스텝으로 계산한다. 음수 재고를 사후 0으로 잘라 보존오차를 숨기지 않는다.

공장 경계 H기간 전체의 물 장부:

$$
\epsilon_V=V_F+V_X+V_{\mathrm{chem}}-V_{\mathrm{dis}}-V_{\mathrm{evap}}-V_{\mathrm{export}}-V_{\mathrm{product}}-(V_{\mathrm{end}}-V_{\mathrm{start}})
$$

F는 외부 신수, X는 외부 재생수, dis는 외부 방류, export는 위탁폐수/슬러지 수분 등, product는 제품이 반출하는 물이다. 겹치지 않는 경계를 정의한다. 내부 재이용은 유입과 유출에서 상쇄되므로 전체 신수로 두 번 계상하지 않는다.

$$
\epsilon_i=M_{\mathrm{ext},i}+M_{\mathrm{generated},i}-M_{\mathrm{out},i}-M_{\mathrm{reacted},i}-\Delta M_{\mathrm{stored},i}
$$

여기에는 농축·고체·수지·가스·배관/탱크 등 모든 저장량이 포함된다. 원소 수지라면 내부 반응항이 상쇄되어야 한다. 막 농축수/폐수 경계에서 물 및 용질의 수지에 사용하는 권위 있는 참고: DuPont Tech Fact p. 7 https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; 실증에서 feed/permeate/concentrate를 각각 측정한 Huang 등(2025) https://www.mdpi.com/2071-1050/17/8/3388

### 2.2 RO/NF의 회수와 rejection(배제율)

[확립: 정상상태 수지와 정의] 막 내부 저장량·반응·흡착이 없는 짧은 준정상 구간의 단일 RO 모듈/단:

$$
Q_f=Q_p+Q_c,\quad Q_f C_{f,i}=Q_pC_{p,i}+Q_c C_{c,i}
$$

$$
y=Q_p/Q_f,\quad R_i=1-C_{p,i}/C_{f,i},\quad s_i=1-R_i
$$

$$
C_{p,i}=s_iC_{f,i},\qquad
C_{c,i}=\frac{1-y(1-R_i)}{1-y}C_{f,i}
$$

f, p, c는 각각 feed, permeate, concentrate. y는 물의 부피 회수율, R_i는 해당 경계와 샘플에 대한 겉보기 농도 기준 배제율, s_i는 passage. 부하 기준 투과량 비율은 y s_i이고 농축수로 보내는 질량 비율은 1-y s_i이다. R_i를 물의 회수율로 혼동하지 않는다. C_f=0이면 R_i 미정의, y=1은 농축 출구가 없는 별도 특이 경우. 분석오차/혼합/탈착으로 겉보기 음의 rejection이 나타나면 강제 보정하기보다 원인을 표시한다.

완전 배제 R_i=1이고 y<1인 경우 농축계수 CF_i=C_c/C_f=1/(1-y). y=0.75/0.90/0.95에서 각각 4/10/20(계산값)이다. 출처: DuPont Tech Fact pp. 6–7, https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; Huang 등 2025, https://www.mdpi.com/2071-1050/17/8/3388

[제안: 2단 구성] 제1단 농축수를 제2단에 보내 두 투과수를 합칠 경우, 중간 손실·저장 없음의 조건에서:

$$
y_{\mathrm{total}}=y_1+(1-y_1)y_2,\qquad C_{\mathrm{mix},i}=\frac{Q_{p1}C_{p1,i}+Q_{p2}C_{p2,i}}{Q_{p1}+Q_{p2}}
$$

두 번째 pass가 첫 투과수를 다시 처리하고 reject를 회송하지 않는 구조라면 최종 투과수 회수율은 y_1 y_2이며, 독립 고정 배제율 가정에서 최종 C_p=C_f(1-R_1)(1-R_2)이다. 실제 내부 재순환은 해당 간선의 수지로 풀어야 한다. 회수율을 단순 합산하지 않는다. 참고: DuPont의 pass/system recovery 구별, 위 링크.

### 2.3 농축수 재순환과 오염 축적의 명시적 모형

[확립: 수지에서 유도, 제안: 정책 비교용 축약] 일정 y, R의 RO 농축수 중 비율 r을 유입으로 돌리고 나머지 (1-r)을 폐수처리로 보낸다. 외부에서 새로 들어오는 해당 재이용 루프 feed를 Q_e,C_e라 하고 R, y, r은 같은 물질과 같은 운전조건에서 정의한다.

$$
Q_f=\frac{Q_e}{1-r(1-y)},\qquad y_{\mathrm{net}}=\frac{y}{1-r(1-y)}
$$

$$
\frac{C_{f,i}}{C_{e,i}}=\frac{1-r(1-y)}{1-r[1-y(1-R_i)]}
$$

따라서 재순환을 높이면 외부 feed 기준 회수율이 개선될 수 있으나 RO의 내부 처리량과 막이 받는 농도가 함께 달라진다. r=1 및 R_i=1, C_e>0이면 용질의 배출경로가 없어 유한 정상상태가 성립하지 않는다. 무방류는 물의 외부 배출을 줄이는 전략이지 용질 소멸이 아니다.

공정 전체의 간단한 닫힌 루프에서도 유사하다. 공정 수요 D [m³/h], 배수의 물손실이 없고 배수에 G_i [g/h]가 첨가되며 처리 유입 전량 D, 회수율 y, 신수 C_{F,i}, 재이용 투과수 배제율 R_i라 가정한다. 공급 농도 C_{d,i}의 정상상태는

$$
C_{d,i}=(1-y)C_{F,i}+y(1-R_i)(C_{d,i}+G_i/D)
$$

$$
C_{d,i}=\frac{(1-y)C_{F,i}+y(1-R_i)G_i/D}{1-y(1-R_i)}.
$$

실제 복수 공정과 증발, 배수 분리, 반응이 있으면 그래프의 비정상 수지로 계산한다. 이 예의 고정 y,R은 교육용이며 모든 공정에 동일하게 적용하지 않는다. 근거: DuPont 물질수지, 위 링크; 재순환 충격부하 연구 Kim 등 2026 https://doi.org/10.1016/j.dwt.2026.101772

냉각탑도 물량 및 비휘발성 물질 수지를 갖는다. 보충수 Q_m, 증발 E, 블로다운 B, 비산/드리프트 W라 하면 정상상태 Q_m=E+B+W, Q_m C_m≈(B+W)C_{\mathrm{tower}} (반응/약품 투입이 없는 보존성 물질). 농축배수 COC=C_tower/C_m≈Q_m/(B+W). 냉각탑 보충수 재이용으로 블로다운이 증가하면 신수 절감이 예상보다 작을 수 있다. PUB 냉각탑 권고와 반도체 RO reject 사례 You, Tseng, Guo(2001), Resources, Conservation and Recycling 32, 73–81, 참고: https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf ; https://doi.org/10.1016/S0921-3449(00)00096-3

### 2.4 Flux, 삼투압, 농도분극 및 막 상태

[관행/논쟁] 공학적 유효 계수 모델:

$$
J_w=A_{\mathrm{eff}}(T,z)\max(0,\Delta P-\Delta\pi),\quad Q_p=S_m J_w
$$

$$
J_{s,i}=B_i(T,pH,z)(C_{m,i}-C_{p,i}),\quad J_w C_{p,i}=J_{s,i}
$$

$$
C_{p,i}=\frac{B_i}{J_w+B_i}C_{m,i},\quad
\frac{C_{m,i}-C_{p,i}}{C_{b,i}-C_{p,i}}=\exp(J_w/k_i).
$$

J_w [m/h]는 막 투과 물 flux, A_eff [m/(h·bar)]는 유효 투수계수, ΔP 및 Δπ [bar]는 공급측-투과측 압력과 삼투압 차이, S_m [m²]는 막 면적, B_i [m/h]는 물질별 유효 투과계수, J_s [g/(m²·h)], C_m/C_b/C_p [g/m³]는 막 표면/벌크/투과 농도, k_i [m/h]는 막 표면 물질전달계수, z는 상태벡터. 마지막 식은 정상 경계층의 film model 근사이며 k_i와 막 표면 농도는 현장 유량·유동 상태에 맞춘다. J_w=0이면 제품수를 공급하지 않는다. LMH를 m/h로 변환할 때 1 LMH=0.001 m/h.

희석 용액의 이상적 삼투압 근사:

$$
\pi \simeq R_g T\sum_i c_i
$$

R_g=8.314 Pa·m³/(mol·K), T [K], c_i [mol/m³]는 실제 용존 입자 종의 몰농도(해리 고려); 결과 Pa를 bar로 환산한다(1 bar=100,000 Pa). 고농도·비이상성·혼합 전해질은 활동도 모델 또는 공급사 검증 계산이 필요하다. 전도도에서 임의의 동일 환산계수를 써서 모든 feed의 삼투압을 계산하지 않는다.

출처: J.G. Wijmans, R.W. Baker (1995), The solution-diffusion model: a review, Journal of Membrane Science 107, 1–21, https://doi.org/10.1016/0376-7388(95)00102-I ; DuPont 2026 Tech Fact p.1 https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf

논쟁을 분리한다. Li Wang, Jinlong He, Mohammad Heiranian, Hanqing Fan, Lianfa Song, Ying Li, Menachem Elimelech(2023), Science Advances 9, eadf8488은 분자동역학 및 투과 실험으로 고전적 용해-확산의 물 이동 기작에 이의를 제기했다. Fan, Heiranian, Elimelech(2024), Desalination 580, 117575도 압력 구배와 pore flow/solution-friction을 논한다. 위 유효 A/B 모델은 사용 가능한 운전구간에서 예측을 위한 매개변수화로 채택하며 분자 기작이 확정되었다고 주장하지 않는다. https://doi.org/10.1126/sciadv.adf8488 ; https://doi.org/10.1016/j.desal.2024.117575

[제안: 최소 fouling 동역학] UF/막의 수리 저항 또는 RO 유효 A 저하를 다음과 같이 표현할 수 있다.

$$
A_{\mathrm{eff}}=\frac{A_0(T)}{1+F_{\mathrm{rev}}+F_{\mathrm{irr}}},\qquad
B_i=B_{i,0}(T,pH)(1+d_i)
$$

$$
\frac{dF_{\mathrm{rev}}}{dt}=\sum_i a_i L_i+\sum_\ell b_\ell[\max(0,\mathrm{SI}_\ell)]^{n_\ell}-k_{\mathrm{wash}}u_{\mathrm{wash}}F_{\mathrm{rev}}
$$

$$
\frac{dF_{\mathrm{irr}}}{dt}=\sum_i a'_i L_i,\qquad
L_i=J_w C_{m,i}
$$

F_rev, F_irr는 무차원 가역/비가역 유효 오염 저항, d_i는 물질별 salt passage 관련 열화 상태(무차원), L_i는 표면을 향하는 대류성 부하의 대리 지표 [g/(m²·h)], a_i,a'_i [m²/g], b_l,k_wash [1/h], n_l 무차원, u_wash는 세정 모드(0/1). SI는 포화지수(아래). 이는 정량 기작이 확립되었다는 뜻이 아니라 상태 보존 및 회복/열화 시험을 위한 현상론적 형태다. 실제 침적 질량은 별도로 적분하고 해당 질량만 액상에서 차감한다. 농도분극과 오염층의 순간/지속 상태를 구분한다. B_i가 항상 F에 비례한다는 가정은 채택하지 않는다. 막 손상, seal leakage, 산화, 세정으로 permeability와 rejection이 서로 다른 방향으로 변할 수 있는 상태를 허용한다.

세정 시 F_rev^+=(1-η_clean)F_rev^- 등으로 갱신하되 η_clean은 장비별로 실측한다. CIP 동안 해당 장치는 공급 불가 또는 제한, 세정수 및 폐수와 에너지를 장부에 넣는다. 독립적으로 측정한 반도체 폐수별 a_i,b_l,k_wash, k_i, B_i 장기간 열화 계수와 신뢰구간: **not found**. 위 수식을 임의 계수로 채워 검증 완료 처리하지 않는다.

DuPont FilmTec 세척 지침(2022 Rev.12)은 정상화 투과유량 10% 하락, 정상화 salt passage 5–10% 상대 증가, 정상화 feed–concentrate 압력손실 10–15% 증가 중 하나 이상을 세정 검토 기준으로 제시한다. 이 수치는 그 막 제품군의 유지보수 지침이며 POU 품질 위반 허용치가 아니다. 온도·회수율·전처리 문제를 먼저 구별한다. https://www.dupont.com/content/dam/dupont/amer/us/en/water-solutions/public/documents/en/RO-NF-FilmTec-Cleaning-Procedures-Manual-Exc-45-D01696-en.pdf

제3 지정 논문 Lee, iiyama, Kang(2026)의 현장 자료 역시 flux 회복과 rejection을 함께 선별하는 이유를 뒷받침한다(4.3 참조). https://www.sciencedirect.com/science/article/pii/S2214714426000395

### 2.5 화학적 및 수리적 회수 제한

[확립/관행] 각 염의 포화지수의 개념:

$$
\mathrm{SI}_\ell=\log_{10}(\mathrm{IAP}_\ell/K_{sp,\ell}(T)).
$$

IAP는 해당 이온들의 활동도곱, K_sp는 온도 의존 용해도곱. 용존 silica 등에는 적절한 용해도·중합 모델을 적용한다. 농축수 벌크와 막 표면의 과포화는 동일하지 않다. 허용 과포화/유도시간은 pH, 온도, 이온 조성, antiscalant 및 막 제품별로 검증되어야 한다. 임의의 SI 경계가 모든 염의 실제 스케일 생성시점을 정한다는 주장은 하지 않는다.

특정 물질의 허용 농축 농도 C_max와 R_i>0, C_max>C_f가 주어질 때 2.2의 수지를 풀면

$$
y\le \frac{C_{\max}-C_f}{C_{\max}-C_f(1-R_i)}.
$$

이 제약은 고정 겉보기 R_i와 무침전의 해당 단계에만 적용한다. C_f가 이미 C_max 이상이면 해당 경로를 재검토한다. 별도로 최소 농축수 유량, 최대 유입 유량, 막별 최대 압력과 최대 flux, 최소 NDP, 각 전처리장치의 최대 오염부하, 후단 농축수 처리 능력을 충족해야 한다. DuPont 2026 p.7에는 100 m³/h 유입, silica 80 mg/L, 허용 농축 230 mg/L, 완전 배제라는 계산용 예로 최대 회수율 65.22%가 제시된다. 해당 농도 한도는 보편적 실측 기준이 아니다. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf

### 2.6 처리용량 및 에너지

[제안] 수요 D_j(t)와 공급 service_j(t)를 분리한다. 처리 가능 유량:

$$
0\le Q_{\mathrm{feed},u}\le Q^{\max}_u(z,T,C),\quad
Q_{p,u}\le S_{m,u}J_{w,u},\quad
Q_{\mathrm{reject},u}\le Q^{\max}_{\mathrm{waste}}
$$

$$
\sum_{a\in\mathrm{in}(j)}Q_{aj}^{\mathrm{qualified}}\le D_j,\qquad
U_j=D_j-\sum_aQ_{aj}^{\mathrm{qualified}}\ge0.
$$

U는 미충족 수요(m³/h), u는 처리장치. 탱크의 Vmax, 유효 체류시간 V/Q, 필터 역세척, 수지 용량도 함께 검사한다. 농축수 설비의 유입 수리부하와 화학종 질량부하(kg/h)의 상한을 모두 둔다. GAC/IX는 순간 제거율만으로 운전하지 않고 남은 유효 용량과 breakthrough를 상태로 둔다. MCDI/수지의 흡착 용량은 흡착된 질량을 추적하고 재생폐수로 이동시킨다. TMAH 생물학적 전처리는 부하와 체류시간을 따로 검증한다(4.5 참조).

펌프의 전력은 물리적 일률 정의로부터

$$
P_{\mathrm{pump}}[\mathrm{kW}]=\frac{Q[\mathrm{m^3/h}]\Delta P[\mathrm{bar}]}{36\eta},
\quad
E=\int_H P_{\mathrm{total}}(t)\,dt.
$$

η는 전동기·펌프 등을 포함하도록 명시한 0–1 효율. E [kWh]. 예를 들어 가정 Q=100 m³/h, ΔP=10 bar, η=0.8이면 34.72 kW이고 y=0.75에서 펌프만의 SEC=0.463 kWh/m³ 투과수다(산술 예제, 실측 아님). 실제 총전력은 순환·UV·UF·EDI·제어·공기공급·세정 등 시스템 경계에서 계량하고 에너지 회수장치가 있다면 실제 순전력을 사용한다. 열은 별도 kWh_th로 기록한다. 물과 압력에 따른 운전의 근거: DuPont Tech Fact https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; 실제 실증 전력의 근거: NTU 연구팀 포스터 https://www.ntu.edu.sg/docs/librariesprovider88/newri-domains/aebc/4-aebc-poster_water-saving-solutions-for-wafer-fab-and-semi-con-ind.pdf

## 3. 품질 제약과 최적화/장부의 판정 계약

### 3.1 품질 게이트

[제안] 오염물질마다 목적지 j의 품질 사양 L_{ij}, 분석 불확실성 u_i 및 센서 갱신시간 제한 τ_i를 둔다. upper bound는 예측 및 분석오차를 포함하는 보수적 상한이다.

$$
C^{U}_{ij}(t)\le L_{ij}\quad\forall i,\qquad
\mathrm{age}_i\le\tau_i,\qquad
\rho^L_j\ge\rho_{\min,j}.
$$

비저항은 하한, pH/온도 등은 양방향 범위, 입자 수는 크기별 상한을 적용한다. 공급 압력/유량도 만족한다. LOD 이상을 요구하는 분석에서는 불검출(ND)을 농도 0으로 처리하지 않는다. LOD/LOQ와 사양 관계가 불명확하면 격리·확인시험·다른 용도로 전환한다. 온라인 전도도/TOC로 즉시 경보하되 해당 센서가 검출하지 못하는 위험종의 지연 분석을 대체하지 않는다. 혼합 희석을 허용하는 수신자의 경우에만 실제 혼합 후 농도

$$
C_{\mathrm{mix},i}=\frac{\sum_a Q_a C_{a,i}}{\sum_a Q_a}
$$

를 평가한다. 위험 배수의 금지 경로는 희석해도 허용하지 않으며, 실제 수질·배출 규정을 우선 적용한다. POU와 POD에 각각 정책을 둔다. 수질이 충족되지 않는 후보는 비용절감과 상관없이 탈락시킨다.

근거: SEMI F98/F63/F75, https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; https://store-us.semi.org/products/f06300-semi-f63-guide-for-ultrapure-water-used-in-semiconductor-processing ; https://www.semi.org/en/products-services/standards/standardsfaq ; ASTM https://store.astm.org/standards/d5127 ; 잔류 유기물 결과 https://doi.org/10.1016/j.desal.2025.119115

### 3.2 KPI의 분모를 고정

| 지표 | 본 보고서의 정의(제안) | 해석 제한 |
|---|---|---|
| 막 회수율 | V_p/V_f | 장치 경계, 역세척·재순환 외부 경계와 구분 |
| 순 재생수 생산율 | V_qualified,out/V_external,feed | CIP 및 손실 포함한 동일 기간 전체 처리 경계 |
| 배제율 | 1−C_p,i/C_f,i | 해당 물질 및 채취 시점 |
| 공장 신수 절감량 | F_base−F_policy [m³] | 동일 생산·기간·초기/기말 재고·외부 재생수 회계 |
| 신수 절감률 | (F_base−F_policy)/F_base | F_base>0 |
| 내부 회수수 서비스율 | V_internal,reuse,qualified/(V_all,qualified delivered) | 수요 서비스 연결에서만 계상; 순환펌프 유량 제외 |
| 외부 재생수 대체율 | X/(F+X) | 외부 취수 경계에 한정; 내부 재이용률과 다름 |
| 수요 미충족률 | ∫U dt / ∫D dt | 수질 불합격 공급은 충족량 아님 |
| 수질 위반량 | ∫ Q_bad,delivered dt | 실제 잘못 공급한 물; 단위 m³ |
| 수질 위반시간 | ∫1(any critical spec violated while supplying) dt | 목적지별 h 및 물질별 사유 |
| SEC_feed | E/V_feed [kWh/m³] | 처리장치 feed 분모 |
| SEC_qualified | E/V_qualified [kWh/m³] | 실제 적합수, 기동/대기/CIP 포함 |
| SEC_freshsaved | (E_policy−E_base)/(F_base−F_policy) | 순 신수절감 양수일 때만; 음수도 가능 |
| 물 원단위 | F/완료 양품 wafer-equivalent | wafer 또는 mask layer 기준을 혼용하지 않음 |

지표 정의의 근거 및 비교자료: DuPont 장치/pass/system 회수율 구분 https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; PUB 업종 원단위와 재이용 벤치마크 https://www.pub.gov.sg/Public/WaterLoop/Water-Conservation/Resources-on-Water-Efficiency-Measures/Sectoral-Water-Efficiency-Benchmark ; TSMC 연차보고서 제품 원단위 https://investor.tsmc.com/static/annualReports/2024/english/ebook/files/basic-html/page159.html

서로 다른 기업의 재활용 수치가 동일 분모인지 확인하기 전에는 숫자 순위를 매기지 않는다. 공장 전체 회수율과 장치 회수율, 외부 재생수 사용률을 단일 퍼센트로 합치지 않는다.

### 3.3 다목적 비용 및 제약

$$
\min J=c_F F+c_X X+\int_H c_e(t)P(t)dt+C_{\mathrm{chem}}+C_{\mathrm{mem}}+C_{\mathrm{CIP}}+C_{\mathrm{disposal}}+C_{\mathrm{unserved}}+C_{\mathrm{capital}}
$$

F,X [m³], c_F,c_X [통화/m³], c_e [통화/kWh], P [kW], 각 C는 기간 H의 실제 통화 기준 비용이다. 비교 시 장치 구입비의 기간 배분과 감가/연간화 방식 중 하나를 선택해 이중계상하지 않는다. 배출량이 적더라도 고농도 위탁처리 비용이 커질 수 있으므로 부피와 오염부하별 단가를 분리한다. 환경목표는 물, 전기, 화학물, 폐기물 및 필요시 탄소를 각각 보고한다.

목적함수의 우선순위: (i) 물 및 용질 수지 통과 (ii) 안전·수질·방류·운전 제약 (iii) 기준 생산 서비스 유지 (iv) 신수 절감·총비용·에너지·잔여 처리능력의 Pareto 비교. 위반을 비용으로 상쇄하지 않는다. 비용이 중요한 경우 운전 가능 영역 내에서만 최적화한다. 프로젝트의 현재 물/전력 요금과 실제 폐수처리비는 not found. 공장마다 가중치가 달라야 한다.

근거: Zhang, Li, Yao 등(2024), Chemical Engineering Journal 155777의 사례별 LCA/LCC 결과 https://doi.org/10.1016/j.cej.2024.155777 ; PUB 산업사례 https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf ; Eng 등(2019) https://doi.org/10.2166/wpt.2019.020

## 4. 파일럿·실증·막의 측정 근거와 이전 한계

### 4.1 회수율, 잔류 수질, 에너지·비용

다음 수치는 같은 공정의 일반화된 범위가 아니라 **각각 별개의 feed/운전조건/서비스 경계에서 보고된 결과**다. 금액은 논문의 보고 통화와 당시 명목 기준을 보존했다. 연구마다 OPEX, 절감액, 생산단가의 정의가 다르다.

| 연구(저자, 연도, 학술지/기관) | 규모·feed 및 공정 | 결과 | 전이 제한 및 출처 |
|---|---|---|---|
| Jonghun Lee, Deokhwan Kim, Sangwon Kim, Sungju Im, Chang-Kyu Lee, Kwang-Duck Park, Myungchan Kim, Kangmin Chon, Yun Chul Woo, Hojung Rho (2025), Desalination 613, 119115 | 반도체 폐수 UF+2단 RO; 간헐적 2단 운전; 별도 실험실 UPW 제조 | RO 회수 >75%; DOC 0.5 mgC/L; 후속 UPW ≥18.2 MΩ·cm, DOC <1 ppb. 요소와 Cr/Ni-휴믹 복합체 잔류 보고 | 최종 UPW는 별도 후처리의 실험실 결과. feed 범위, 막 모델, 절대 CAPEX/OPEX, SEC, 전체 원시 시계열 not found. https://www.sciencedirect.com/science/article/pii/S0011916425005910 ; https://scholarworks.gnu.ac.kr/item/d46e229f-0684-4419-bb10-8ba2d74039ad |
| C.J. Huang, B.M. Yang, K.S. Chen, C.C. Chang, C.M. Kao (2011), Desalination 278, 203–210 | 대만 산업단지 처리장 방류수(주로 반도체 공장), 5 m³/day 파일럿; 섬유볼 여과, UF, RO | 전처리 SS 최대 95.8% 제거; UF 탁도 30→<0.6 NTU; RO 이후 전도도 <69.2 μS/cm, 탁도 <0.06 NTU, TDS <53.5 mg/L | UPW POU가 아님. 회수율/SEC/농축수 농도 원표 not found. https://doi.org/10.1016/j.desal.2011.05.032 |
| Ming Wu, Darren Sun, Joo Hwa Tay (2004), Resources, Conservation and Recycling 41, 119–132 | 웨이퍼 backgrinding·sawing 폐수, UF+polishing loop; 후공정 도금·마킹 등에 공급 | 4.5 m³/h 저등급 HPW, 90% 전체 회수, 당시 재생수 US$0.85/m³ 대 HPW US$2.38–5.28/m³; 저자 보고 연속 2년 품질 문제 없음 | 고농도 현상/식각 배수나 첨단 전공정 UPW와 다름. 개별 농도 및 SEC 원자료 not found. https://doi.org/10.1016/j.resconrec.2003.09.003 |
| Chin Yee Eng, Dongning Yan, Nipuna Withanage, Qiyi Liang, Yan Zhou (2019), Water Practice and Technology 14(2), 371–379 | 싱가포르 1,000 m³/day 실증 규모; CEDI reject, scrubber/CDO 배수; B 전용 수지·ACF 또는 ACF/UF/고pH RO | 두 경로 목표 수질 달성 보고; 평균 절감 S$0.91/m³ 재생수 | 비용 절감이지 단위 생산원가가 아니다. 개별 농도/회수율/SEC 원표 not found. https://doi.org/10.2166/wpt.2019.020 |
| NTU AEBC/NEWRI 연구팀 Zhou Yan, Yan Dongning, Eng Chin Yee, Nipuna Withanage, Liang Qiyi, 실증 포스터(게시 연도 명시 not found) | Micron local scrubber wastewater; pH/환원 전처리·기계여과·UF·RO; 설계 1,050 m³/day | 냉각탑 보충수 적합 보고; 0.734 kWh/m³, OPEX S$0.96/m³ | 실증 연구팀 보고이며 계량 경계의 자세한 내역과 개별 수질, 실제 회수율 및 원시 전력 시계열 not found. https://www.ntu.edu.sg/docs/librariesprovider88/newri-domains/aebc/4-aebc-poster_water-saving-solutions-for-wafer-fab-and-semi-con-ind.pdf |
| Sen Zhang, Dingyi Li, Peifan Yao, Ganping Huang, Zhuo Zhang, Zhiwei Wang, Yuqing Shi, Jun Zhao, Guangren Qian (2024), Chemical Engineering Journal, 155777 | 중국 IC 기업 폐수 재이용·부산물 회수 파일럿 기반 시나리오 평가 | 파일럿 잠재 재이용 92.3%; 기준 대비 모델링 비용 −43.99%, 탄소 +15.58% | LCA/LCC 시나리오 결과, 공장 전체의 실측 연간 비용/탄소가 아님; SEC·개별 농도 raw not found. https://doi.org/10.1016/j.cej.2024.155777 |

### 4.2 실제 반도체 폐수 벤치 실험: 같은 물, 다른 막/공정

Juyoung Lee, Song Lee, Yongjun Choi, Sangho Lee (2023), Treatment of Semiconductor Wastewater Containing Tetramethylammonium Hydroxide (TMAH) Using Nanofiltration, Reverse Osmosis, and Membrane Capacitive Deionization, Membranes 13(3), 336. 한국 Nepes의 실제 폐수 한 채취일, 교반 셀, 초기 200 mL, 20±1°C, 90% 회수까지 운전(RO/NF), 최소 3회 반복. Table 2, Table 3, Fig.3, Fig.5, Fig.7 및 본문을 출판사 색인에서 확인했다. https://doi.org/10.3390/membranes13030336 ; https://www.mdpi.com/2077-0375/13/3/336 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10051574/

| 항목 (mg/L, TOC는 탄소 기준) | 원수 Table 3 | RO 90% | NF 90% | MCDI 48% | MCDI 90% |
|---|---:|---:|---:|---:|---:|
| TMAH | 39.8 | 3.0 | 9.1 | 3.1 | 3.3 |
| TOC | 12.7 | 5.6 | 6.0 | 1.7 | 2.7 |
| TDS | 181 | 23.9 | 59.8 | 15 | 38.1 |
| Na⁺ | 44.1 | 개별 숫자 not found | not found | not found | not found |
| Ca²⁺ | 13.4 | not found | not found | not found | not found |
| Cl⁻ | 26.3 | not found | not found | not found | not found |
| SO₄²⁻ | 23.2 | not found | not found | not found | not found |

수치는 위 논문 표 및 본문 보고값을 재배열했다. 저자가 보고한 RO TMAH 제거는 약 92%, TOC 56%이며, TDS 88%는 표의 원수·제품 농도로 계산한 약 86.8%와 약간 차이가 있다. 반올림, 반복별 평균, 샘플 정의 등 원인을 확인하지 못했으므로 수치 차이를 명시하고 농도 원값을 우선 보존한다.

같은 논문 Table 2의 막 특성: RO Toray/CSM RE4040-BE, polyamide, 15 bar에서 48 LMH 및 NaCl 배제 99.7%; NF CSM NE2540-70, poly-piperazine amide, 5 bar에서 21.6 LMH 및 NaCl 배제 40–70%. 제시된 운전 pH는 둘 다 3–10이다. 이는 막 특성 표의 시험점이지 실제 폐수의 각 시점 flux나 TMAH 배제율이 아니다. 단순 48/15=3.2 LMH/bar 같은 값은 삼투압 보정 전 겉보기 비율일 뿐 A_0로 확정하지 않는다. NaCl 99.7%를 TMAH, 요소, DOC에 적용할 수 없다. MCDI는 회수율을 올렸을 때 일부 2가 이온 제거가 감소했다는 보고가 있다. https://www.mdpi.com/2077-0375/13/3/336

### 4.3 지정 제3 논문: 노후 RO 막 재생은 별도 상태 검증이다

Chulmin Lee, Masamitsu iiyama, Seong Min Kang (2026), Extreme-pH, high-temperature regeneration of end-of-life RO membranes for semiconductor ultrapure water production: Performance recovery and full-scale field assessment, Journal of Water Process Engineering 86 또는 해당 출판사 권호 표기(권 번호 직접 확인 not found), article 109481, DOI 10.1016/j.jwpe.2026.109481. 지정 URL은 동일 논문이다. https://www.sciencedirect.com/science/article/pii/S2214714426000395 ; https://www.sciencedirect.com/science/article/abs/pii/S2214714426000395

공개된 초록/본문 일부에 따르면:
- 한국 반도체 UPW 계통의 수명 말기 RO 요소 대상, 원수는 팔당호 공급계통. 실험실 재생 시험에서 60°C의 화학 세정을 사용하여 원래 투수성의 ≥95%를 회복했고 염 배제율 손실을 2.8% 이내로 보고했다.
- 12개 실물 요소 중 8개가 저자의 재사용 선별 기준을 충족했다(투과 회복 ≥95%, 배제 손실 <3%).
- 214일 현장 평가에서 재생 요소의 TMP 증가 0.85 bar(7.71%), 신품은 0.93–1.02 bar였다. 재생 요소의 salt rejection 98.8→98.9%; 신품은 약 99.5% 부근을 보고했다. 초록의 수치와 표현에 따르며 개별 원표와 시험 위치·분모 확인은 not found.
- 2.8% 손실이 상대비율인지 percentage point인지 원표 없이 단정하지 않는다. 같은 초록의 여러 반올림 수치 또한 별개로 보존한다.

이 논문은 폐수의 회수율이나 신수 절감량을 검증한 것이 아니다. 막의 이전 운전 이력, 투수성 회복과 염 배제 성능, 장기간 차압을 따로 보존하는 근거로 활용한다. 특수한 수명 말기 막 재생을 보편적 CIP 레시피로 자동 실행하지 않는다. 동일하게 폐수 막에 전이 가능한 열화 및 세척 회복 계수, 개별 물질 rejection 변화 원자료: not found. 출처 위 DOI/URL.

### 4.4 지정 외 관련 논문: 충격부하 시험

Deokhwan Kim, Jonghun Lee, Jeonghoo Sim, Yuying Liu, Byung-Moon Jun, June-Seok Choi, Hojung Rho (2026), Spiking test-based evaluation of semiconductor wastewater reuse process under shock-loading conditions: Removal of TMAH and metal(loid) contaminants, Desalination and Water Treatment 326, 101772. https://doi.org/10.1016/j.dwt.2026.101772 ; https://www.sciencedirect.com/science/article/pii/S1944398626001463

실제 반도체 폐수에 5, 50, 500 mg/L 수준의 첨가 실험, 응집·플록(CF), GAC, CEX, AEX, UF, 2단 RO의 실험실 구성. TMAH에 CF/GAC/AEX/UF 단독 효과는 작고 CEX와 RO가 효과적이었다. 붕소는 이온교환 단계에서 제한적 제거가 보고되었다. 아래는 500 mg/L 첨가 조건의 최종 잔류 보고값이다.

| 항목 | 첨가 목표 (mg/L) | 최종 잔류 (mg/L) | 해석 |
|---|---:|---:|---|
| TMAH | 500 | 1.4 | 실제 원수 배경농도와 구분해야 함 |
| Ca | 500 | 4.1 | 경도 및 스케일 위험의 별도 입력 |
| B | 500 | 4.3 | 붕소 전용 제거 장치 및 후단 품질 판단 필요 |

두 번 RO 순환 시 모든 대상 <0.8 mg/L, GAC+CEX 3회 순환 구성은 <0.5 mg/L로 예측했다는 보고가 있다. 초록에서 순환 결과의 실측/예측 구분을 완전히 복원할 수 없으므로 이를 연속 파일럿의 직접 측정 시계열이나 막 하나의 배제율로 사용하지 않는다. 5/50 mg/L 조건의 물질별 전후 원표, spike 지속시간, feed 배경 농도, 수리학적 체류시간, 재순환율 및 실제 에너지 원시값은 not found. 저자 데이터 제공은 요청 방식이다.

### 4.5 공개 파일럿의 표·그림: 반도체 전처리와 비교용 비반도체 RO

**반도체 전처리 파일럿.** V. Innocenzi, S.B. Zueva, I. De Michelis, F. Vegliò(2021), Pilot-Scale Experiences with Aerobic Treatment and Chemical Processes of Industrial Wastewaters from Electronics and Semiconductor Industry, Energies 14(17), 5340. 이탈리아 LFoundry/LIFE BITMAPS 현장 이동식 파일럿, 2018년 실험. 공개 본문 Table 1, Fig. 3–4 및 §3.1–3.2. https://www.mdpi.com/1996-1073/14/17/5340 ; https://doi.org/10.3390/en14175340

| 항목 | 파일럿 원수 또는 처리조건 | 결과 |
|---|---|---|
| TMAH 원수 | 2,161–3,200 mg/L, pH 12(Table 1) | 5 L/h 및 저자 보고 처리시간 192 h에서 99% 분해; 유량을 10→20 L/h로 증가시 성능 악화; 후기 출구 약 2.5 g/L |
| SEZ 불소 배수 | F 18,200±1,200 mg/L | 처리 후 약 7.5±2.5 mg/L |
| BOE 불소 배수 | F 22.3±2.3 g/L | 처리 후 약 9 mg/L |

이 데이터는 고농도 폐수 전처리의 부하/용량 경계 검증에 적합하다. 막 회수율이나 최종 UPW 품질 자료가 아니다. 99%를 고정 처리효율로 쓰면 높은 유량에서의 성능 악화를 놓친다. TMAH 반응 생성물과 미생물 biomass, 불소 침전 고형물 및 수분을 별도 상태로 관리할 근거다. 원시 CSV는 not found; 논문의 Data Availability는 not applicable 표기.

**비반도체 대조 파일럿.** Jian Huang, Simeng Li, Saied Dalagah, Shaun Stone, David Ahles, Joe Mouawad, Mohamadali Sharbatmaleki (2025), Closed-Circuit Reverse Osmosis Performance Evaluation in a High-Recovery-Rate Water Reclamation Pilot Project, Sustainability 17(8), 3388. 미국 EMWD San Jacinto 시설의 생활하수 3차 처리수, UF+CCRO, 2020–2021. RO 면적 약 929 m², feed 약 15.9 m³/h, flux 16.6 LMH, 회수율 90–95%의 조건. 공개 Tables 1–5 및 보충자료 S1(분석 방법), 원시자료는 요청 제공. https://www.mdpi.com/2071-1050/17/8/3388 ; https://www.mdpi.com/article/10.3390/su17083388/s1 ; https://doi.org/10.3390/su17083388

공개 Table 3의 일부(90% 회수 조건; 농도 mg/L, 질산은 N 기준):

| 물질 | CCRO feed | permeate | concentrate |
|---|---:|---:|---:|
| TDS | 590 | 29 | 5,500 |
| TOC | 4.7 | 0.35 | 47 |
| Cl⁻ | 120 | 4.4 | 1,200 |
| NO₃⁻-N | 9.3 | 1.9 | 75 |
| SO₄²⁻ | 180 | 0.5 | 1,800 |
| Ca²⁺ | 50.7 | 0.133 | 503 |
| total SiO₂ | 23 | NS | 210 |

NS는 미채취로 0이 아니다. Table 5의 대표 비교: 2020-12-02(회수 90%) Cl⁻ 배제 96.3%, 질산-N 79.6%; 2021-02-17(회수 95%) Cl⁻ 90.7%, 질산-N 56.3%. SO₄는 각각 99.7%, 99.5%. 저자의 데이터에서 회수 상승과 함께 일부 이온의 배제가 낮아지는 관측이 있으며 다른 2가 이온에서는 상대적으로 유지되었다. 날짜·feed 변동 등이 있어 단일 인과 효과로 해석하지 않는다. 이 자료는 재이용 엔진의 구조 및 보존 잔차 검사에만 사용하고 반도체 TMAH/PFAS/요소용 계수를 가져오지 않는다.

## 5. 산업 적용과 데이터 이용 가능성

### 5.1 산업 사례

| 기관/기업, 자료 연도 | 직접 확인된 사례 수치 | 구별해야 할 경계/한계 | URL |
|---|---|---|---|
| Glen Sundstrom, Xylem, 2024-11-14, 지정 사례 | 미국 Ohio Silfex의 RO reject 및 청정 배수 회수; 선택한 UPW 폐수 흐름 15% 감소, 배출 대상 물의 최대 80% 재이용 가능 보고 | 최대치·공급사 사례이며 전 팹 연간 신수 절감률이나 RO 막 회수율이 아님. Silfex는 반도체 제조용 정밀 부품 업체; 실측 유량·수질·SEC 시계열 not found | https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/ |
| PUB, 2022 가이드, Hoya Electronics Singapore | 2017년 96 m³/day 처리시설 설치; 2018년 재이용률 80%; 회수 설비 단순 회수기간 1년 미만 보고 | 마스크 블랭크 사업장/전체 절수 활동의 보고 지표. 개별 처리 train 회수율이 아님. 원시 데이터 not found | https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf |
| PUB, 2022 가이드, GlobalFoundries Singapore | 두 회수 시스템의 물 절감 약 2,000 m³/day; 별도 사업 설계 회수 용량 1,680 m³/day | 실제 절감과 설계 용량 분리, 합산 금지. 원시 데이터 not found | https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf |
| TSMC 2024 Annual Report, 물 관리 항목 | 타이난 팹 재생수 19.65 million m³, 시수 사용 31% 감소 보고; 2024년 물 사용 원단위 161.0 L/12-inch wafer equivalent mask layer | 공급 외부 재생수를 포함하는 기업 공시. 내부 막 회수율, 개별 장비 사용량 아님; 원시 농도 및 SEC not found | https://investor.tsmc.com/static/annualReports/2024/english/ebook/files/basic-html/page159.html |
| PUB Sectoral Water Efficiency Benchmark, 2025년 12월 | 웨이퍼 팹 평균 재이용률 46%, 웨이퍼 팹 제외 반도체 29% | 싱가포르 집계값으로 개별 설비 회수율/막 상한 아님 | https://www.pub.gov.sg/Public/WaterLoop/Water-Conservation/Resources-on-Water-Efficiency-Measures/Sectoral-Water-Efficiency-Benchmark |

Xylem의 80%, PUB의 80%, 2025 연구의 75% 초과는 동일 지표가 아니므로 이를 묶어서 '일반적인 반도체 RO 회수율 75–80%'라고 보고하지 않는다. TSMC의 외부 재생수는 내부 재이용과 별도 회계 처리한다.

### 5.2 데이터 레지스트리: 공개 표, 요청 제공, 접근 제한

| ID | 데이터 및 출처 | 실제 열람 상태/가용성 | 검증에 쓸 수 있는 수준 |
|---|---|---|---|
| D1 | Lee 등 2025, UF+RO 파일럿 https://www.sciencedirect.com/science/article/pii/S0011916425005910 ; 기관 저장소 https://scholarworks.gnu.ac.kr/item/d46e229f-0684-4419-bb10-8ba2d74039ad | 출판사 초록·핵심 결과 및 기관 저장소 확인, 직접 전체 본문 403. Data available on request | 회수율·최종 DOC·후속 UPW의 점검용 범위. 전후 모든 농도표/시계열 not found |
| D2 | Lee 등 2023, Table 2/3 및 Figs.3/5/7 https://www.mdpi.com/2077-0375/13/3/336 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10051574/ | 공개 본문 및 표가 검색 색인에 제공; 직접 페이지 접속 제한. 별도 raw/replicate CSV not found | 실제 반도체 폐수 정적 paired feed/product 벤치마크; 파일럿 아님 |
| D3 | Kim 등 2026, spike https://doi.org/10.1016/j.dwt.2026.101772 | 출판사 초록, 일부 방법 확인. raw 요청 제공; 별도 다운로드 파일 not found | 500 mg/L 첨가 조건 잔류농도 목표; 5/50 및 연속 시계열 not found |
| D4 | Lee/iiyama/Kang 2026, 노후 막 https://www.sciencedirect.com/science/article/pii/S2214714426000395 | 공개 초록·본문 일부, 직접 본문 403. 현장 개별 모듈 원시 데이터 및 명시적인 공개 저장소 not found | 장기 flux·salt rejection·차압의 상태 테스트, 실제 폐수 운전계수 아님 |
| D5 | Huang 등 2011, 5 m³/day https://doi.org/10.1016/j.desal.2011.05.032 | 초록 및 Table 1에 대한 설명 일부; 원문 전체 표·raw not found | 파일럿 전처리 전후 및 RO 유출 지표 |
| D6 | Innocenzi 등 2021, Table 1/Figs.3–4 https://www.mdpi.com/1996-1073/14/17/5340 | 공개 표·본문/그림 설명 색인 확인. Data Availability not applicable; raw not found | 고농도 반도체 폐수 부하 변화/처리용량 비교 |
| D7 | Huang 등 2025, Tables 1–5/S1 https://www.mdpi.com/2071-1050/17/8/3388 ; https://www.mdpi.com/article/10.3390/su17083388/s1 | 공개 파일럿 표 및 보충 분석방법 링크 확인; 원시 데이터는 요청 제공 | 일반 RO/CCRO 구조 검증용 양/농도 표(비반도체) |
| D8 | NTU Eng 등 및 Micron 실증 https://doi.org/10.2166/wpt.2019.020 ; https://www.ntu.edu.sg/docs/librariesprovider88/newri-domains/aebc/4-aebc-poster_water-saving-solutions-for-wafer-fab-and-semi-con-ind.pdf | 논문 초록, 대학 공개 포스터 PDF 텍스트 열람(포스터 스크린샷 렌더 실패); 원시 데이터 not found | 처리용량과 전력·운영비의 경계별 단일 보고값 |
| D9 | PUB 2022 / Xylem 2024 / TSMC 2024 | 기관 PDF 표/사례 페이지 및 기업 공시 확인. 원시 장비 로그 not found | 배수 분리 및 공장 집계 지표; 막 계수 교정 금지. https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf ; https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/ ; https://investor.tsmc.com/static/annualReports/2024/english/ebook/files/basic-html/page159.html |
| D10 | 김명찬, 이춘식, 임승주 (2025), 한국환경기술학회지 26(5), 306–313 | KCI 초록 확인, 파일럿 기반 MassFlow3/ASM2d 및 상관 보정, 저자 보고 평균 절대 오차 0.2 mg/L 및 상대오차 최대 23%; full dataset not found | 모델 존재 근거, 자체 시뮬레이터의 허용오차 또는 재현 실적이 아님. https://doi.org/10.26511/JKSET.26.5.6 ; https://www.kci.go.kr/kciportal/mobile/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003264823 |

공개 논문과 공개 원시 데이터는 구별한다. 공개 표에서 옮긴 수치는 저자 보고/전사 관측이며, 그림을 디지타이즈할 경우 추출오차와 좌표축·표본 시각을 기록해야 한다. 본 보고서는 보이지 않는 표를 임의 복원하지 않았다. 특히 반도체 막 재이용 파일럿에서 시간별 Q_f/Q_p/Q_c, 종별 C_f/C_p/C_c, 전력, 세정이력, 수질 검출한계를 모두 동시 제공하는 다운로드 가능한 완전 원시 데이터: **not found**. 저자 요청이 가능하다는 설명은 데이터 획득을 의미하지 않는다.

## 6. 검증: spike 및 rejection 저하, 보존 위반 거부

### 6.1 독립 검증 데이터 계약

[제안] 같은 장비와 물 조건의 정상화 막 투과계수/물질별 배제율을 calibration 구간에서 추정한 뒤 고정하고, 이후 독립 농도 급등·막 열화 사건을 replay한다. 정상 상태에서 A와 막 면적은 Q_p, P, T, 삼투압으로 식별하고 B_i는 물질별 C_f/C_p와 J_w 및 필요시 k_i로 식별한다. feed 변화와 막 손상이 동시에 발생하면 관측이 더 필요하다. 정상화 flux 저하로 모든 물질의 rejection 저하를 추정하지 않는다.

추천 데이터 열(시간별 공통 단위, 분석 지연 별도):

    run_id, stream_id, timestamp, sample_time, available_time,
    Q_feed_m3h, Q_perm_m3h, Q_conc_m3h, V_tank_m3,
    species_id, concentration_basis, Cf_mgL, Cp_mgL, Cc_mgL,
    detection_limit, uncertainty, censor_flag,
    pressure_feed_bar, pressure_perm_bar, pressure_conc_bar, temp_C,
    membrane_id, membrane_area_m2, mode, CIP_event,
    power_kW, meter_id, quality_limit, service_demand_m3h, delivered_qualified_m3h

실측 입력 및 결과는 따로 저장한다. 농도 결과 도착 시각 이전에는 예측과 당시의 관측만 이용한다. 압력/유량/화학종의 서로 다른 표본 주기를 유지한다. 정상·spike·저하·세정 전후·고회수·저회수·기동 종료에 대한 사건 단위 hold-out을 권고한다. 근거: 실제 반도체 spike 연구 https://doi.org/10.1016/j.dwt.2026.101772 ; 막 재생 현장평가 https://doi.org/10.1016/j.jwpe.2026.109481 ; 시계열 표 구조의 참고 https://www.mdpi.com/2071-1050/17/8/3388

### 6.2 공개 수치로 재계산한 정적 수지 검산 — 반도체 실제 폐수

[계산, 독립 예측 검증 아님] D2의 실제 feed/product 농도 및 90% batch 회수를 사용한다. 제품수가 기간 적산 평균이고 폐수량 10% 전량을 잔류 농축수로 볼 수 있다는 조건에서 물질수지로 암시되는 농축 농도를 계산한다. 실제 실험의 종료 농축수 측정값을 확보한 것이 아니므로 '예측에 대한 검증값'이라고 표시할 수 없다. 원문에서 순간 rejection과 batch 평균을 혼합하지 말아야 한다.

| 물질 | feed mg/L | 제품 실측 보고 mg/L | 유효 겉보기 R=1−Cp/Cf | 수지로 계산한 잔류 Cc mg/L |
|---|---:|---:|---:|---:|
| TMAH | 39.8 | 3.0 | 92.46% | 371.0 |
| TOC | 12.7 | 5.6 | 55.91% | 76.6 |
| TDS | 181 | 23.9 | 86.80% | 1,594.9 |

출처 및 입력: https://www.mdpi.com/2077-0375/13/3/336 ; 2.2의 수식. R은 배치 관측으로부터 역산한 유효값이다. 원수 농도와 R을 이용해 같은 Cp를 되돌리는 것은 항등식이지 독립 검증이 아니다. TOC/TDS는 측정 지표로서 반응/분석법 영향도 있어 개별 분자 보존을 대체할 수 없다.

### 6.3 공개 파일럿의 세 흐름 잔차 계산 — 비교용 생활하수

[계산] D7 Table 3의 보고된 평균/대표 농도와 y=0.90을 동일 경계의 적산 평균이라고 잠정 가정하고 다음 상대잔차를 계산한다.

$$
e_i=C_f-yC_p-(1-y)C_c,\quad e_i^{rel}=e_i/C_f.
$$

| 물질 | e_i (mg/L feed 상당량) | 상대잔차 | 의미 |
|---|---:|---:|---|
| TDS | 13.90 | 2.36% | feed와 product/reject의 동시 적산 검증 필요 |
| TOC | −0.315 | −6.70% | 대표 시료·분석·저장/오염 영향 확인 |
| Cl⁻ | −3.96 | −3.30% | 보존성 이온의 계측 점검 |
| NO₃⁻-N | 0.09 | 0.97% | 같은 질량 기준에서 계산 |
| SO₄²⁻ | −0.45 | −0.25% | 반올림/측정오차 고려 |
| Ca²⁺ | 0.2803 | 0.55% | 침전 및 채취 조건 확인 |

출처: https://www.mdpi.com/2071-1050/17/8/3388 (Table 3). 잔차가 0이 아니므로 이를 강제로 닫힌 수지의 완벽한 정답으로 사용하지 않는다. 원자료의 sampling/cycle boundary와 계량 불확실성 확인 전 모델 합격 여부는 보류한다. 특히 Table 2의 concentrate flow는 90% 회수와 단순 외부 reject로 해석하면 유량이 맞지 않으므로 장치 순환 또는 모드별 계측 경계를 원저자 데이터로 확인하고, 외부 배출로 임의 사용하지 않는다.

### 6.4 Feed spike와 배제 저하의 합성 스트레스 테스트

[계산/제안, 측정 아님] 다음의 수치는 오직 수식과 라우팅 판정의 시험용이다. 1 h 동안 feed 100 m³/h, 회수율 y=0.75, 보존성 물질 정상 feed 10 mg/L, 배제율 R=99%, 가상 제품수 허용 1 mg/L. 장치 처리 상한은 100 m³/h로 가정한다. 별도의 가상 농축수 허용치 100 mg/L를 적용한다. 실제 법규/반도체 UPW 사양이 아니다.

| 시나리오 | feed mg/L | R | y | Cp mg/L | Cc mg/L | 판정(품질·농축 제약) |
|---|---:|---:|---:|---:|---:|---|
| 정상 | 10 | 99% | 75% | 0.10 | 39.70 | 통과 |
| feed spike | 50 | 99% | 75% | 0.50 | 198.50 | 제품 적합, 농축수 한도 초과 → 탈락 |
| 배제 저하 | 10 | 95% | 75% | 0.50 | 38.50 | 두 한도 통과 |
| spike+배제 저하 | 50 | 95% | 75% | 2.50 | 192.50 | 두 한도 초과 → 탈락 |
| 정상수 고회수 | 10 | 99% | 95% | 0.10 | 198.10 | 농축수 한도 초과 → 탈락 |
| spike 저회수 | 50 | 99% | 50% | 0.50 | 99.50 | 두 한도 통과, 단 공급 부족 검사 별도 |

마지막 경우 제품수 50 m³/h로 정상 75 m³/h보다 적으므로 25 m³/h의 적합 대체수 공급 또는 수요 제한이 필요하다. feed spike에서는 Qp=75, Qc=25인 상태에서 배출 질량 75×0.5+25×198.5=5,000 g/h가 유입 질량 100×50=5,000 g/h와 일치한다. 합격 후보는 수리적 용량까지 만족해야 한다. 근거 수식: DuPont https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; spike에 관한 실험적 동기 https://doi.org/10.1016/j.dwt.2026.101772

### 6.5 측정 농도를 기준으로 하는 다음 replay의 사전 등록 계약

| 시험 | 입력/고정 조건 | 비교할 실제 관측치 | 현재 판정 |
|---|---|---|---|
| 정상막/반도체 폐수 | D2 동일 샘플 조건과 회수, RO 및 NF 별도 계수; 독립 반복/시간은 필요 | TMAH/TOC/TDS 제품수 3.0/5.6/23.9 mg/L(RO), 9.1/6.0/59.8(NF) | 공개 정적 검산 가능; held-out 반복 데이터 not found |
| feed spike | D3 실제 배경 농도와 +5/+50/+500 mg/L 첨가량, 체류시간, 처리 용량, 초기 상태 | +500 mg/L 시험의 TMAH 1.4, Ca 4.1, B 4.3 mg/L 및 각 단계 농도 | 목표값 확보, 연속 replay 및 나머지 원표 not found |
| 막 배제 저하 | D4의 정상화 flux, feed와 salt passage 경계; 시간별 상태 고정 후 예측 | 재생막 rejection 98.8→98.9%, 장기 TMP 0.85 bar 증가 등 | 현장 집계 목표 확보; 실제 feed와 동시 농도 시계열 not found |
| 회수율 변화 | D7의 CCRO 주기별 feed, 물질, y=90–95%, 압력, 유량·온도; 정상 구간으로 보정 | Cl⁻·질산-N의 90/95% 배제 변화 및 표의 C_f/C_p/C_c | 공개 비교용 표 확보; 비반도체, 고회수의 별도 효과 검증만 가능 |
| 처리용량 스트레스 | D6의 실제 TMAH 고농도 폐수 및 유량 증가, biomass/체류 | 저유량에서 제거, 고유량에서 출구 TMAH 증가 | 표/그림 목표 확보; 원시 시계열 not found |
| 에너지/비용 | NTU Micron과 동등 feed·처리·출구 경계, 전력계, 유량·가동률 | 보고 SEC 0.734 kWh/m³ 및 OPEX S$0.96/m³ | 단일 기준값 확보, 동일 경계 계측 로그 not found |

각 시험의 출처는 5.2의 D2–D8 URL과 동일하다. 이 표에서 '목표 확보'는 예측 합격을 뜻하지 않는다. 추가 데이터가 없으면 실제 spike 및 reduced rejection의 동적 측정 replay는 **not found/미실행**으로 남긴다. 회수율·배제율과 제품 농도를 동시에 측정하는 것이 핵심이다.

정량 판정 지표(제안):

$$
\mathrm{MAE}_i=\frac1{n_i}\sum_{k=1}^{n_i}|\hat C_{ik}-C_{ik}|,\quad
\mathrm{RMSE}_i=\sqrt{\frac1{n_i}\sum_{k=1}^{n_i}(\hat C_{ik}-C_{ik})^2}
$$

$$
\mathrm{peak\ error}_i=|\max_k\hat C_{ik}-\max_k C_{ik}|,\quad
\mathrm{AUC\ error}_i=\left|\sum_k(\hat C_{ik}-C_{ik})\Delta t_k\right|
$$

n_i는 유효 관측의 개수, MAE/RMSE/peak 단위는 해당 농도 단위, AUC는 농도×시간. ND/LOQ 자료는 구간 검열로 처리하고, 농도 기준(mg/L as N, mgC/L, μg/L)을 섞지 않는다. 오염부하도 ∑Q C Δt로 별도 비교한다. 막의 flux, 차압, 전력은 각각 시간 정렬된 RMSE/MAE로 비교한다. 농도 예측 평균오차만 작고 peak 시점 오차가 큰 모델은 라우팅에 부적합할 수 있다. 미래 관측을 쓰지 않는다.

실측 허용오차는 분석 불확실성, 샘플링 간격, 사용 목적 및 제품 사양에 따라 사전 등록한다. 실측 허용오차의 보편 수치: not found. 합성 테스트는 내부 부동소수 수치오차를 제외하고 물/용질 보존이 닫혀야 하며, 실측과의 물질수지 잔차는 계량 불확실성과 저장변동을 포함해 별도 보고한다.

### 6.6 절수 거짓 양성 거부 규칙

1. 공급수 수질 한도 초과(미측정·기한 경과 포함): 적합수 계상 금지.
2. 음수 부피/질량, 유입 부하와 유출/재고/반응 수지 불일치: 구현 실패.
3. 농축수 처리용량 초과, 저장조 넘침, 최소 농축수 유량 미달, 압력·막 flux 제한 위반: 운전 불가능.
4. 농축/흡착된 오염물질을 삭제하거나 단순히 물만 재순환해 무한 정상상태를 가정: 실패.
5. 틱 종료/실험 기말에 농축수·폐수 탱크가 차 있는 경우 처리부채와 미래 처리용량을 표시. 유한 시간에 재고를 소진하거나 폐수처리를 미루어 얻은 절감은 종료조건을 맞추지 않으면 불인정.
6. 같은 생산량·품질·서비스 수준 또는 명시적 비교 마진을 충족하지 않는 절감: 별도 시나리오일 뿐 정책 개선 아님.
7. 계측 경계가 다른 자료를 전이한 경우(냉각탑 보충수 에너지로 UPW 전체 전력 대체, NaCl 배제율로 TMAH 대체 등): 해당 결과 보류.
8. 흡착재/막 신규 상태와 열화 상태의 성능을 무조건 동일시하지 않음.

이 규칙은 본 보고서의 시뮬레이터 판정 계약 제안이다. 근거: SEMI F98 https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; DuPont https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; D2 https://www.mdpi.com/2077-0375/13/3/336 ; D3 https://doi.org/10.1016/j.dwt.2026.101772 ; D4 https://doi.org/10.1016/j.jwpe.2026.109481

## 7. 시뮬레이터 구현 순서 및 범위

[제안] 공통 물리 엔진과 연결할 때 저장조, 처리장치, 펌프, 공정 수요, 관측기 및 routing controller를 별도 모델로 둔다. 단일 장치 상세 CFD보다 먼저 유량·화학종 보존·운전 모드 및 service 경계를 구현한다.

| 단계 | 구현 및 산출물 | 통과조건 |
|---|---|---|
| M0 | water/solute state, 단위계, 외부 및 내부 간선, 공급·배수·재고 ledger | 물/보존성 종의 합성 수지, 초기/기말 재고, 비음수 |
| M1 | 수요 등급, 배수 분류, 탱크 품질, 오프라인 분석지연, 격리 경로 | 잘못된 배수의 POU 공급 불가, 용량 초과 거부 |
| M2 | RO/UF y,R_i,A_eff, 막 상태 및 CIP, 수지/흡착 처리 용량 | D2 정적 점검 및 합성 spike, 양/품질 독립 검산 |
| M3 | 펌프 전력, UPW/회수/폐수처리별 전력계, 수원/약품/폐기비 | 계측 경계 및 SEC 분모 확인; NTU 값은 규모 참고 |
| M4 | 농도분극, 활동도, scaling, 종별 passage 열화 및 전처리 파과 | 공급사와 실측으로 운전영역·계수 보정; 미확보 계수 명시 |
| M5 | snapshot + restore, 동일 demand/feed replay, 라우팅/회수율 탐색 | 저장 상태에 탱크 물질질량, 막 이력, 수지 용량, 분석 이벤트, 세정, 누적 계량 포함; 복원 이후 동일 입력 재현 |
| M6 | 독립 검증과 판정 계약 | D1/D3/D4 요청자료 및 현장 계측 확보 후 hold-out, 품질 위반 0과 서비스 충족 하에서만 Pareto 비교 |

이 구현은 제안이며 실제 GitHub 코드나 실험 실행을 수행한 것이 아니다. 스냅샷 정책은 공통 물리 엔진의 검증에 맞추어 독립적으로 시험한다. 운영자가 조정할 수 있는 레버(분리 밸브, 재순환율, 신수 blend, 막 열차 운전수, 저장조 목표, 회수율, CIP 일정)를 표시하고 막 재질 고정·규제 한도 같은 조건을 제어 가능 레버로 오인하지 않는다.

필요한 최소 추가 자료:
- 대상 팹의 실제 물수지(P&ID 및 경계별 적산유량), 장비별 공정 단계와 유량/수질/시간 수요, 배출 chemistry.
- 대상 수신 경로별 승인 수질 규격, 분석 방법·LOQ, 허용 분석 지연과 검교정.
- D1/D3/D4의 동시 유량/농도/압력/온도/막 ID/운전모드/전력/약품 및 세정 이력 원자료; 요청만 가능한 자료는 실제 접근 및 재사용 권한 확보.
- 최소 정상, spike, fouling, CIP, 막 손상, 재생수원 전환 구간의 paired 데이터, 농축수·슬러지 외부 처리 실측, 단가와 처리능력.
- 현재 대상으로 하는 특정 제품/공정에 대한 물질별 A/B/k/침전 및 열화 계수와 독립 검증 허용오차: not found.

## 8. 최종 권고와 출처 매핑

| 권고 | 판정 | 근거 URL(원문, 표준 또는 현장 보고) |
|---|---|---|
| R01. 장비 사용점, 재이용 처리장치, 공장 경계의 물·수질·전력 장부를 분리하고 내부 간선은 전체 경계에서 상쇄 | 채택 | https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf |
| R02. 깨끗한 린스/CEDI reject/CMP/고농도 화학배수의 원천 분리 및 목적지별 품질 게이트 | 채택, 실제 팹 사양 보정 필요 | https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf ; https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/ |
| R03. UPW 전단 재이용수와 최종 UPW의 구별; 별도 잔류 요소/금속 착물 확인 | 채택 | https://doi.org/10.1016/j.desal.2025.119115 ; https://store-us.semi.org/products/f06300-semi-f63-guide-for-ultrapure-water-used-in-semiconductor-processing ; https://store.astm.org/standards/d5127 |
| R04. 종별 water/solute mass balance와 농축수·흡착·슬러지의 상태 보존 | 채택 | https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; https://www.mdpi.com/2071-1050/17/8/3388 ; https://www.mdpi.com/1996-1073/14/17/5340 |
| R05. 회수율·배제율·농축계수 구분, hydraulic/chemical/후단 처리능력 중 가장 제한적인 영역 적용 | 채택 | https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; https://www.mdpi.com/2071-1050/17/8/3388 |
| R06. A/B 기반 compact RO 모델은 현상론적 보정 모델로 사용, 분자 기작 확정 주장 금지 | 조건부 | https://doi.org/10.1016/0376-7388(95)00102-I ; https://doi.org/10.1126/sciadv.adf8488 ; https://doi.org/10.1016/j.desal.2024.117575 |
| R07. 정상화 flux, salt passage, 차압, 세정 이력 및 막별 독립 열화 상태 | 채택; 일반 동역학 계수 not found | https://www.dupont.com/content/dam/dupont/amer/us/en/water-solutions/public/documents/en/RO-NF-FilmTec-Cleaning-Procedures-Manual-Exc-45-D01696-en.pdf ; https://doi.org/10.1016/j.jwpe.2026.109481 |
| R08. TMAH·B·Ca 등 개별 물질의 부하 급등/막 성능 저하를 재생하고 기준농도와 비교 | 시험 계약 채택, 연속 실측 replay 미완 | https://doi.org/10.1016/j.dwt.2026.101772 ; https://www.mdpi.com/2077-0375/13/3/336 ; https://doi.org/10.1016/j.jwpe.2026.109481 |
| R09. 전처리 생물 반응·침전/흡착의 처리용량과 용질 이동을 독립 모델링 | 채택 | https://doi.org/10.3390/en14175340 ; https://doi.org/10.1016/j.dwt.2026.101772 ; https://doi.org/10.1016/j.desal.2011.05.032 |
| R10. kWh/m³의 분모와 전력 경계를 명시하고 CAPEX·OPEX·절감비 구별, 물·에너지 Pareto 보고 | 채택 | https://www.ntu.edu.sg/docs/librariesprovider88/newri-domains/aebc/4-aebc-poster_water-saving-solutions-for-wafer-fab-and-semi-con-ind.pdf ; https://doi.org/10.2166/wpt.2019.020 ; https://doi.org/10.1016/j.cej.2024.155777 |
| R11. 부피/오염종/시간/전력을 동시 측정한 독립 데이터가 없으면 검증 승인 보류; 공개 표와 request-only raw를 구별 | 채택 | https://doi.org/10.1016/j.desal.2025.119115 ; https://doi.org/10.1016/j.dwt.2026.101772 ; https://www.mdpi.com/2071-1050/17/8/3388 |
| R12. 공장 총 취수와 외부 재생수 대체율, 내부 재사용 서비스율 및 막 회수율을 별도 표시 | 채택 | https://investor.tsmc.com/static/annualReports/2024/english/ebook/files/basic-html/page159.html ; https://www.pub.gov.sg/Public/WaterLoop/Water-Conservation/Resources-on-Water-Efficiency-Measures/Sectoral-Water-Efficiency-Benchmark ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf |
| R13. 동일 공정 서비스 및 초기·기말 물/오염 재고, 적합수 조건에서만 신수 절감 인정 | 채택; 본 보고서의 보존형 판정 계약 | https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; https://doi.org/10.1016/j.resconrec.2003.09.003 |
