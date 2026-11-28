---
id: S106-astra
question_id: S106
domain: semiconductor-processes
source: astra
title: 기상 증착의 반응·수송 지배 영역과 전구체 수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CVD 행의 공정 모델·실측 연결 한계
---
# S106 · 기상 증착의 반응·수송 지배 영역과 전구체 수지
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:38 KST
- 질문 문서: queue/S106-cvd-growth.md

## 요약

- **관행** — 열 화학기상증착(chemical vapor deposition, CVD)의 첫 모델은 경계층 수송과 표면 반응을 직렬로 놓고, 계산한 몰 플럭스를 막 두께와 전구체 소비량으로 각각 변환하는 것이다. [1]
- **확립** — 트리클로로실란(trichlorosilane, TCS)을 쓰는 Si 성장에서는 입구 농도를 높여도 표면 흡착 포화로 속도가 비선형이 된다. SiC에서는 탄소 공급과 결정형까지 달라질 수 있다. [2–4]
- **관행·제안** — 재료마다 계수 묶음을 따로 두고 기판 전체에 들어간 Si 원자 수를 입구로 들어온 Si 원자 수로 나눠 이용률을 검산한다. [1–4]

## (a) 경계와 독립 입력

**관행·제안** — 경계는 전구체 계량점에서 반응기 출구까지, 제품은 면적 A(m²)의 기판 전면에 증가한 막으로 정한다. 예열·수소 전처리·증착·냉각 시간을 나누고 막 성장은 전구체가 도달한 구간에서 적분한다. 지지대·벽에 붙은 막은 제품 밖의 소비다. [2,3]

| 측정량 | 기록할 값과 해석 |
|---|---|
| 기판 온도 Tₛ(K) | 기판 뒷면에 댄 열전대(thermocouple)로 지지대 센서를 교정한 이력을 둔다. 원문은 질소 중 기판 뒷면과 수소 증착 중 지지대 측정을 구분한다. 성장률로 역산한 온도를 같은 성장률 검증의 독립 입력으로 쓰면 순환한다. [2] |
| 입구 부분압 pᵢ(Pa) | 기체별 보정 유량과 총압 P로 몰분율 yᵢ를 구해 pᵢ=yᵢP로 환산한다는 이상 혼합 가정을 명시한다. 입구와 기판 위 국소 농도를 별도 상태로 두고 sccm의 기준 온도와 압력을 저장한다. [1,3,4] |
| 두께 h(m) | 증착 전 표면과 막 상면 사이를 단면 주사전자현미경(scanning electron microscopy, SEM)으로 재고 유동 방향 위치를 기록한다. 면적 평균에는 각 위치가 대표하는 면적을 가중한다. [3] |

## (b) 반응 속도, 물질 전달 및 투입량당 성장

**확립·가정식** — 정상 경계층과 비가역 1차 표면 반응에서는 J=hᵍ(Cᵦ−Cₛ)=kₛCₛ, 따라서 J=Cᵦ/(1/hᵍ+1/kₛ)이다. J는 제한 전구체 기준 mol m⁻² s⁻¹, Cᵦ와 Cₛ는 경계층 바깥과 표면의 mol/m³, hᵍ와 kₛ는 m/s이다. 이상기체라면 Cᵦ=pᵢ,local/(R Tᵍ)로 두며 기체 온도 Tᵍ와 표면 온도를 구분한다. [1,4]

**관행** — hᵍ≈Dᵍ/δ(기체 확산계수 m²/s, 경계층 두께 m), kₛ=k₀ exp[−Eₐ/(R Tₛ)]로 놓으면 kₛ/hᵍ≪1에서 표면 반응이, ≫1에서 기체 수송이 속도를 제한한다. 한 온도·한 유량에서 얻은 속도 하나는 두 저항의 합만 정한다. 유량을 바꿀 때 기판 온도도 변하는 장비에서는 온도를 따로 측정해야 두 저항을 분리할 수 있다. [1,2]

**관행·모델 제안** — ηᵣ mol의 고체 화학식 단위가 제한 전구체 1 mol의 표면 반응으로 생긴다면 Δh=Δt JηᵣM𝒇/ρ𝒇다. M𝒇(kg/mol)와 ρ𝒇(kg/m³)는 해당 막의 몰질량과 밀도다. 각 셀의 AΔhρ𝒇/M𝒇를 더해 고체 몰수를 얻는다. TCS 1분자와 Si 또는 SiC 1화학식 단위는 각각 Si 원자 1개를 가지므로 이 경우 웨이퍼 이용률 ηʷ=ΣAΔhρ𝒇/(M𝒇∫ṅ_TCS,in dt)이다. 분모는 총 혼합가스가 아닌 투입 TCS 몰수다. [1–3]

**관행·구현 검사** — ηʷ가 1을 넘으면 면적·표준유량·단위·입구 고갈부터 검토한다. 유동 방향으로 기판을 나눌 때 각 구간에서 소비한 Si 몰 유량을 다음 구간 공급량에서 뺀다. 배출구 조성이나 벽막 측정이 없으면 남은 양은 ‘배출+벽부착+재고 변화’로 합산한다. [1–4]

## (c) 독립 계수와 유효 범위

**확립·문헌 적합값** — 소형 Si 반응기 자료의 식 (8)은 TCS 농도 1% 초과, 기판 온도 1000 °C 미만인 반응 지배 구간에 v=1.95×10⁹ exp(−26100/Tₛ) µm/min을 제시한다(Tₛ는 K). 기울기 26100 K는 Eₐ/R에 해당하며 약 217 kJ/mol로 환산된다. 앞 인자는 성장 속도의 계수여서 단위가 m/s인 표면 반응 상수의 앞 인자와 직접 호환되지 않는다. [2]

**확립·적용 한계** — 대기압 냉벽식 Si 연구는 1073–1398 K에서 흡착 포화와 수송이 모두 응답을 바꾼다고 보고했다. 별도의 고온 열벽식 SiC 연구에서는 1650 °C에서 다른 결정형인 3C가 관측됐다. Si의 식 (8)을 SiC에 적용할 근거와 해당 SiC 장비에서 독립 측정한 hᵍ·k₀의 범위는 **찾지 못함**. [2–4]

## (d) 다온도·다유량 자료와 불확도

**확립** — Ji 등의 표 1은 1500, 1600, 1650 °C에서 TCS와 에틸렌 유량을, 표 2는 시료별 속도 범위와 결정형을 제시한다. 그림 4는 1600 °C, 에틸렌 2.5 sccm에서 TCS 6·12 sccm 두 조건을 유동 방향 2 mm 간격으로 비교한다. 본문이 보고한 범위는 각각 4.3–21.4와 10.6–23.2 µm/h다. 원문 표 2와 그림 4 설명 사이에 범위 표기의 차이가 있으므로 위치별 검증에는 그림 4의 시료 기호를 기준으로 삼는다. [3]

**관행·자료 한계** — 위치별 속도 범위는 막의 불균일도다. 단면 SEM의 교정 불확도와 원시 좌표별 전자표는 **찾지 못함**. 그림 3의 원자힘현미경(atomic force microscopy, AFM) 거칠기를 두께의 표준불확도로 쓰지 않는다. 온도와 조성이 동시에 바뀐 표의 여섯 시료만으로 독립 활성화에너지를 회귀하지 않는다. [3,5]

## (e) 보류 검증

**관행·제안** — 독립 검증은 그림 4와 동일한 조건의 새 시료 한 장으로 사전 등록한다. 10×10 mm² 4H-SiC, H₂ 1350 °C 30 min 전처리 후 40 Torr, H₂ 3 slm, TCS 12 sccm, 에틸렌 2.5 sccm, 1600 °C에서 60 min을 입력한다. 같은 형상의 별도 보정판에서 정한 수송·반응 계수와 막 밀도를 고정하고 새 시료의 다섯 위치 두께(µm)와 입구 공급 몰당 편입량을 예측한다. 기존 그림은 설계 근거이며 검증 실행 결과는 없다. [1,3]

**관행·제안** — 위치 오차 eᵢ=h예측−h관측(µm), 지표는 최대 절대 오차로 고정한다. 제품이 허용하는 두께 편차 Δₕ와 위치별 교정·반복 측정의 확장불확도 Uᵢ를 측정 전 정해 모든 위치에서 |eᵢ|+Uᵢ≤Δₕ를 요구한다. 조성·면적 평균·밀도까지 독립 측정한 경우에만 이용률 잔차도 백분율점으로 판정한다. [3,5]

## 출처

[1] MIT · Thin Film Processes: MEMS and Microelectronics · 2025 · <https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2025/mit2_008_s25_lec22.pdf>
[2] IntechOpen · Silicon Epitaxial Reactor for Minimal Fab · 2017 · <https://www.intechopen.com/chapters/56305>
[3] Ji Gang 외 · Epitaxial growth on 4H-SiC by TCS as a silicon precursor · 2009 · <https://www.jos.ac.cn/fileBDTXB/oldPDF/09022503.pdf>
[4] H. Habuka · Numerical Approach for Modeling and Designing Silicon Epitaxial Growth · 1998 · <https://www.jstage.jst.go.jp/article/kakoronbunshu1975/24/4/24_4_527/_article/-char/en>
[5] NIST · Expanded uncertainty and coverage factor · 연도 확인 못 함 · <https://physics.nist.gov/cuu/Uncertainty/coverage.html>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 기판 온도와 공급 몰수를 독립 계측한 뒤 직렬 저항을 보정한다. | [1](https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2025/mit2_008_s25_lec22.pdf), [2](https://www.intechopen.com/chapters/56305), [4](https://www.jstage.jst.go.jp/article/kakoronbunshu1975/24/4/24_4_527/_article/-char/en) |
| Si와 SiC의 계수·결정형·적용 구간을 별도로 저장한다. | [2](https://www.intechopen.com/chapters/56305), [3](https://www.jos.ac.cn/fileBDTXB/oldPDF/09022503.pdf) |
| 위치별 두께와 웨이퍼 Si 이용률을 각각 검증한다. | [1](https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2025/mit2_008_s25_lec22.pdf), [3](https://www.jos.ac.cn/fileBDTXB/oldPDF/09022503.pdf), [5](https://physics.nist.gov/cuu/Uncertainty/coverage.html) |
