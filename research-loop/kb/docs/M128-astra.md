---
id: M128-astra
question_id: M128
domain: manufacturing-processes
source: astra
title: 도장 층간 플래시오프·세팅의 잔류 용매
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_FLASH_A,SENSOR_PAINT_FLASH_B,SENSOR_PAINT_SETTING 행의 공정 모델·실측 연결 한계
---
# M128 · 도장 층간 플래시오프·세팅의 잔류 용매
- 조사: gpt-6.2-astra(high) · 2026-11-28 12:08 KST
- 질문 문서: queue/M128-paint-flashoff.md

## 요약

[관행·모델 제안] 플래시오프(flash-off)는 도포 종료부터 다음 도막 또는 본 건조 진입까지로 잡고, 다음 단계에 넘길 값은 도장 면적당 잔류 용매 질량(g/m²)으로 정한다.[1–4]
[확립] 표면이 마르면서 내부의 용매가 늦게 빠질 수 있다.[2,3,5] 질량감소 곡선은 총량을, 깊이별 분광 측정은 내부 농도 기울기를 검증한다.[2,3,5]
[관행] 다층 도막 결함은 같은 배합의 재도장 시험으로 연결한다.[4,6] 잔류 용매량 하나로 모든 배합의 핀홀 수를 결정할 근거는 찾지 못함.[4,6]

## (a) 입구 상태와 유틸리티 측정

| 입력·관측량 | 현장 기록 방법 |
|---|---|
| 도포량과 두께 | [관행] 수평·수직·오목한 곳에 면적 A(m²)을 아는 동반 시편을 두고 기재 질량 b, 분사 직후 질량 m₀, 기준 건조 후 질량 m∞(kg)를 잰다. 노치 게이지(notch gage)로 별도 시편의 습도막 두께 L₀(µm)를 재고 두께 구간과 위치를 남긴다.[1,4,7] |
| 용매와 온도 | [관행] 배합·로트별 초기 휘발분과 용매 종을 기록한다. 필름 표면온도 T(K)에서 성분별 포화증기압을 구한다. 예컨대 톨루엔은 log₁₀(p*/bar)=4.08245−1346.382/(T−53.508), 303–343 K인 NIST 표의 Gaw–Swinton(1968) 행을 쓸 수 있다.[2,8] |
| 풍속과 체류 | [관행·제안] 국소 풍속계로 부품 면 위 풍속(m/s)을 재고 공기 온도·습도, 가능하면 용매 배경분압을 동기화한다. 분사 종료, 대기, 송풍 구간 진입·이탈, 재도포 시각을 찍어 각 체류(s)를 계산한다. 차체 위치별 풍속 측정 예는 특허 그림 4–9에 있다.[2,4] |
| 참값의 분모 | [관행·정의] 반응·분해·기재 흡습이 무시될 때 잔류량 s=(m(t)−m∞)/A, 초기량 s₀=(m₀−m∞)/A(kg/m²)이다. s/s₀는 초기 용매 기준, (m(t)−m∞)/(m∞−b)는 건조 고형분 기준이다. ASTM D2369-24의 일반 휘발분 조건은 110±5 °C, 60 min이며 배합의 열분해·반응 여부를 확인한다.[1,3,4] |

## (b) 표면 증발과 표피 내부 수송

[확립] 등온의 단일 용매·단면 건조에서 기상 전달 플럭스는 Jg=k_g(cg,s−cg,∞)이다.[2,8] Jg 단위는 kg/(m²·s), k_g는 기상 물질전달계수(m/s), cg는 기체 중 용매 농도(kg/m³)다.[2,8] 이상기체 근사에서 계면값 cg,s=M·a·p*(T)/(R·T)이며 M은 몰질량(kg/mol), a는 용액에서의 용매 활성도, R은 기체상수, p*는 Pa이다.[2,8] 순용매 레퍼런스의 p*와 배합의 a를 구분한다.[2,8]

[확립] 필름 깊이 z(m)를 기재에서 바깥으로 잡으면 Fick 확산 플럭스 Jf=−D(c,T)∂c/∂z이고 c는 막 안의 용매 농도(kg/m³), D는 상호확산계수(m²/s)다.[2,3,5] 정지 좌표·고정 두께 근사에서 ∂c/∂t=∂(D∂c/∂z)/∂z이며 기재에서 무유속, 표면에서 기상으로 나가는 플럭스와 연속이다.[2,3,5] 막이 크게 수축하면 움직이는 경계 또는 고형분 질량 좌표가 필요하다.[2,3,5]

[관행·축약] 한 시간 스텝에서 내부 대표농도 cb와 표면농도 cs를 두고, 유효 표피 두께 δ(m)에 대해 D_eff(cb−cs)/δ=k_g(cg,eq(cs,T)−cg,∞)를 만족하는 cs를 푼다.[2,3,5] 그 공통 J로 s다음=s현재−JΔt를 갱신한다.[2,3,5] 충분히 젖은 초기에는 cs≈cb로 시작하고, 고형분이 농축되면 D_eff/δ가 작아져 공급이 제한된다.[2,3,5] 이는 두 저항의 단위와 기·액 농도 기준을 맞춘 준정상 근사다.[2,3,5]

[관행·수치 처리] 한 구간의 방출량은 가용 용매까지로 제한하고, 증기 재흡수가 가능한 조건에서는 부호 있는 플럭스와 흡착 평형을 따로 검증한다.[2,3,5] 기류를 바꾼 초기 질량곡선으로 k_g를, 두께를 바꾼 후기 곡선으로 D_eff/δ를 추정한다.[2,3,5] 총질량만 있으면 D_eff와 δ를 독립적으로 식별하기 어려우므로 라만 농도 분포가 있을 때만 둘을 분리한다.[2,3,5]

## (c) 발표 계수와 적용 경계

| 계수 또는 관찰 | 실험 조건과 적용 범위 |
|---|---|
| 외부 k_g=2.6–12.5 mm/s | [확립·측정 기반] Doumenc 등(2004)의 실온 후드, 폴리이소부틸렌–톨루엔, 초기 용매 질량분율 85–98%, 초기 깊이 1–24 mm 범위다. 풍속 변화에 따른 장치 계수이며 자동차 박막의 기본값으로 옮길 수 없다.[2] |
| 후기 D=4.1×10⁻¹² 및 6.5×10⁻¹² m²/s | [확립·적합값] Asoltanei 등(2024) §4.1.2의 폴리비닐알코올–물, 약한 통풍, 두께 125–250 µm를 고려한 모델이다. 본문 온도는 각각 303, 333 K이다. 그림 7b 캡션은 323 K로 본문과 불일치하므로 고온 곡선을 기준점으로 채택하기 전 원기록 확인이 필요하다.[3] |
| 표피와 농도 기울기 | [확립·관찰] 폴리비닐아세테이트–톨루엔에서 40 °C, 0.2 m/s 조건의 그림 3은 150 µm 막이 60 s 후 약 50 µm로 줄어드는 예다. 그림 4의 깊이별 측정은 표면에서 내부 잔류량을 바로 읽을 수 없는 이유를 보여 준다.[5] |

[관행·한계] 증발냉각으로 표면온도가 변하거나 다성분 휘발, 수지 유리화·라텍스 융합, 다음 도막의 재용해가 지배하면 단일 용매·고정 δ 모델의 예측 범위를 벗어난다.[2,3,5,6] 이때 질량만으로 성분을 분리할 수 없으며, 배합별 계수 또는 성분 분석과 두께별 검증이 필요하다.[2,3,5,6]

## (d) 공개 중량곡선과 층간 결함

| 원자료 위치 | 관측량 및 불확도 |
|---|---|
| Asoltanei 등 §3, §4.1.2 그림 7b,c | [확립] 건조 중 필름 질량의 실험점과 계산선이 있다. PVA–물용 분석저울 감도는 0.1 mg이다. 이 수치는 질량차·도포면적·이송 중 증발을 합친 잔류량의 확장불확도를 뜻하지 않는다.[3] |
| Doumenc 등 그림 1·2 | [확립] 질량 기록을 미분한 증발 플럭스이다. 그림 1의 초기 깊이 12.7 mm, 용매 95 질량%, k_g=3 mm/s이며 저자는 저울 정밀도를 0.1 mg로 기재했다. 질량 그 자체와 미분 곡선은 다른 관측량이다.[2] |
| JP4171226B2 표 2 | [확립·출원인 측정] 차체 알루미늄박의 플래시오프 전후 중량으로 고형분을 구했다. 실시예 1 출구의 여덟 위치가 78.9–85.2 질량%이므로 휘발분은 젖은 도막 질량 기준 14.8–21.1%이다. 용매별 성분 분석은 아니다.[4] |
| US20110318495A1 문단 0095–0097, 표 3 | [확립·출원인 측정] 30×50 cm 강판에 쐐기형 베이스코트를 만들고 실온 1 min, 70 °C 10 min 후 투명 도장했다. 실온 20 min 후 140 °C 20 min 공동 경화했을 때 C3/I2의 핀홀 발생 한계는 각각 19/21 µm, 육안 계수는 시험판당 34/5개였다. 동일 시간표에서 배합을 바꾼 비교이므로 시간 단축의 효과량으로 해석할 수 없다.[6] |

[관행·자료 공백] 동일 시편에서 재도장 직전 성분별 잔류 질량, 재도장 후 결함, 검사자 반복성과 교정 불확도를 모두 짝지은 공개 원시표는 찾지 못함. 생산 기준을 정할 때는 건조 전후 중량용 시편과 결함용 인접 시편을 같은 이력으로 묶어야 한다.[3,4,6]

## (e) 보류할 검증 이력과 판정

[관행·제안] 한 배합에서 여러 두께와 일정 풍속 시험만으로 계수를 정한다.[2–6] 다른 날 같은 배합으로 생산 두께 상단의 시험판을 도포하고 ‘정체 대기→강제 송풍→재도장’ 이력 전체를 보류한다.[2–6] 검증 입력은 실측 L₀,s₀, 표면온도, 풍속, 배경 습도·분압, 전환 시각이다.[2–6] 종료 때 동반 시편으로 s를 재고, 인접 판은 정해 둔 투명 도장·본 건조까지 마친다.[2–6]

[관행·사전 허용차] 재도장 직전 오차는 1000(s예측−s실측) g/m², 결함은 사전에 정한 검사 면적당 핀홀 수(개/m²)와 최초 발생 두께(µm)로 보고한다.[1,3,4,6] 시험 전에 별도 배합 승인 시험으로 얻은 잔류량 상한과 정상 공정 목표의 차이에서 중량·면적 측정 불확도를 빼고 허용 오차를 고정한다.[1,3,4,6] 여유가 없으면 수치 판정을 유보한다.[1,3,4,6] 잔류량의 예측 오차와 독립적인 외관 합격을 모두 기록한다.[1,3,4,6]

## 출처

1. ASTM International · D2369-24, Standard Test Method for Volatile Content of Coatings · 2024 · <https://store.astm.org/standards/d2369>
2. F. Doumenc, B. Guerrier, C. Allain · Surface Undulations Formed during Polymer Solution Drying · 2004 · <https://www.fast.u-psud.fr/~guerrier/publis/iupac_2004.pdf>
3. A. M. Asoltanei 외 · Mathematical Models for Estimating Diffusion Coefficients in Concentrated Polymer Solutions from Experimental Data · 2024 · <https://www.mdpi.com/2227-9717/12/6/1266>
4. Taikisha·Nissan Motor · Flash-off device for water-based painting, JP4171226B2 · 2008 · <https://patents.google.com/patent/JP4171226B2/en>
5. W. Schabel 외 · Concentration profile measurements in polymeric coatings during drying by means of Inverse-Micro-Raman-Spectroscopy (IMRS) · 발행연도 확인 못 함 · <https://www.horiba.com/fileadmin/uploads/Scientific/Documents/Raman/Application_Notes/Concentration_profile_measurements_in_polymeric_coatings_during_drying_by_means_of_Inverse-Micro-Raman-Spectroscopy__IMRS_.pdf>
6. B. Steinmetz 외 · Aqueous Coating Material, Its Preparation and Use, US20110318495A1 · 2011 · <https://patentimages.storage.googleapis.com/3c/d9/40/f4a22bc56bf77f/US20110318495A1.pdf>
7. ASTM International · D4414-25, Standard Practice for Measurement of Wet Film Thickness by Notch Gages · 2025 · <https://store.astm.org/d4414-25.html>
8. NIST · Chemistry WebBook, Toluene, Antoine Equation Parameters · 인용 계수의 원측정 1968 · <https://webbook.nist.gov/cgi/cbook.cgi?ID=C108883&Mask=F&Plot=on&Type=ANTOINE>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| [관행] 기류와 두께를 따로 바꾼 시험으로 외부·내부 전달을 식별한다. | [2](https://www.fast.u-psud.fr/~guerrier/publis/iupac_2004.pdf), [3](https://www.mdpi.com/2227-9717/12/6/1266), [5](https://www.horiba.com/fileadmin/uploads/Scientific/Documents/Raman/Application_Notes/Concentration_profile_measurements_in_polymeric_coatings_during_drying_by_means_of_Inverse-Micro-Raman-Spectroscopy__IMRS_.pdf) |
| [관행] 차체 위치별 시편의 g/m²와 고형분 질량%를 분모와 함께 보존한다. | [1](https://store.astm.org/standards/d2369), [4](https://patents.google.com/patent/JP4171226B2/en), [7](https://store.astm.org/d4414-25.html) |
| [관행] 재도장 문턱을 배합별 결함 시험에서 정한다. | [4](https://patents.google.com/patent/JP4171226B2/en), [6](https://patentimages.storage.googleapis.com/3c/d9/40/f4a22bc56bf77f/US20110318495A1.pdf) |
