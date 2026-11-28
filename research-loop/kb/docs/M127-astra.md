---
id: M127-astra
question_id: M127
domain: manufacturing-processes
source: astra
title: 부품 제전의 전위 감쇠와 이온 균형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_IONIZE 행의 공정 모델·실측 연결 한계
---
# M127 · 부품 제전의 전위 감쇠와 이온 균형
- 조사: gpt-6.2-astra(high) · 2026-11-28 12:06 KST
- 질문 문서: queue/M127-static-decay.md

## 요약

[관행·모델 제안] 도장 직전의 관측값은 부품 표면의 위치별 잔류 전위(V)로 둔다.[1–4] 대전판 모니터(charged plate monitor, CPM)로 얻은 양·음 감쇠 시간과 평형 전위를 출발값으로 쓰고, 부품의 노출면과 가려진 면에서 다시 식별한다.[1–4]
[확립·측정] 같은 송풍기에서도 고속 중심선과 그 옆의 감쇠 시간 차이가 크며, 접지망을 넣은 별도 실험에서는 중화 전류밀도와 전기장이 함께 감소했다.[2,4]
[관행·적용 한계] 표준판 시험은 제전기 성능 비교용이다.[1] 인화성 물질과 함께 사용하는 설비의 적합성 판정은 IEC 시험 범위 밖이다.[1]

## (a) 제전 구간과 측정 좌표

| 기록할 값 | 측정 방법 및 경계 |
|---|---|
| 입구와 출구 | [관행·제안] 마지막 마찰·박리 후, 이온 기류에 들어가기 직전을 입구로 잡고 분사 직전 동일한 표면점을 출구로 잡는다. 부품 이송 중 뒤집힘, 접지 접촉, 새 마찰 발생 시각은 별도 사건으로 표시한다.[1,2,5] |
| 초기 전위 | [관행·제안] 비접촉 정전계 측정기(noncontact fieldmeter)를 영점 조정하고 고정 지그로 센서 거리·각도·배경 도체 위치를 재현한다. 각 면에서 부호 있는 초기 지시값과 기기 범위를 남긴다. 실제 부품의 지시 전위와 표준판 전위를 각각 보관한다.[1,3,5] |
| 거리와 풍속 | [관행·제안] 송풍기 출구에서 측정점까지 축방향 거리와 횡방향 변위(m), 표면 방향, 가림물·행거 배치를 기록한다. 해당 위치에서 풍속계로 풍속(m/s)을 측정하고 송풍 단계, 온도(°C), 상대습도(% RH)를 함께 저장한다. 제조사 시험도 같은 팬 단계 안에서 위치별 풍속이 달랐다.[2,4] |
| 시간 | [관행·제안] 진입·이탈 검출기의 시각 차이(s)를 체류시간으로 쓴다. 정속 구간만 유효 길이(m)를 이송 속도(m/s)로 나눈다. CPM은 각 극성의 시작·종료 전위 교차를 따로 기록하고, 무충전 상태에서 오프셋(offset voltage)과 변동도 읽는다.[1–3] |

## (b) 전하 수지, 감쇠 시간, 이온 균형

[확립] IEC 61340-4-7:2025는 규정된 배치에서 감쇠 시간과 이온 균형을 측정한다.[1,2] Simco-Ion은 ANSI/ESD STM3.1 배치에서 +1000→+100 V와 −1000→−100 V 시간을 발표했다.[1,2]

[확립] 정전용량 C(F)이 일정한 도체의 전하 Q(C)에 대해 Q=CV이고, 면적 A(m²)에 입사하는 순전류밀도 J(A/m²)의 부호를 전하 유입 방향으로 잡으면 C·dV/dt=A·J이다.[4] Okano는 감쇠곡선의 국소 기울기에서 중화 전류밀도를 구했다.[4]

[관행·모델 제안] 위치·풍속·차폐·극성이 일정한 한 구간에서 순전류를 −G(V−B)로 근사한다.[1–4] B(V)는 안정된 평균 오프셋, G(S)는 그 조건에서 식별한 유효 컨덕턴스, k=G/C(s⁻¹)이다.[1–4] 한 스텝 Δt(s)의 해는 V다음=B+(V현재−B)exp(−kΔt)이다.[1–4] 계단 입력은 바뀐 시점에 나누어 적분한다.[1–4]

[관행·식별] 같은 쪽에 있는 시작·종료 전위 Vi,Vf에 대해 k=ln(|Vi−B|/|Vf−B|)/t감쇠이다.[1,2,4] 평형이 종료 문턱에 있거나 그 전에 도달하면 유한 교차시간을 반환하지 않는다.[1,2,4] B≈0이고 문턱 비가 10일 때만 k≈ln(10)/t감쇠이다.[1,2,4] 한 쌍의 문턱으로 확인되는 것은 평균 감쇠율이며, 중간 시각의 지수 형상은 별도 전압 곡선에서 검증해야 한다.[1,2,4]

[관행·차폐] 노출/가림 상태마다 B와 양·음 k를 별도로 적합한다.[2,4] 같은 초기 전위와 풍속에서 측정한 k가림/k노출은 그 지그의 무차원 감쇠율 비다.[2,4] 가림물은 전기장과 이온 수송을 함께 바꿀 수 있으므로 이 비나 평균 오프셋을 면적 가림률 하나로 정하지 않는다.[2,4]

## (c) 계수의 근거와 유효 범위

[확립·측정] minION2의 2024년 시험은 26 °C, 43 % RH, 두 팬 단계, 출구 거리 12–48 in(0.305–1.219 m)의 격자에서 이루어졌다.[2] 고속 중심선 TP2와 TP5의 풍속은 각각 2.53, 1.53 m/s였고 두 극성의 감쇠 시간 쌍은 각각 0.9/1.0 s, 2.2/3.0 s였다.[2] TP11은 7.5/9.5 s였다.[2]

[관행·계산] 위 중심선 고속 측정의 양끝 0.9–9.5 s에 B≈0을 적용하면 유효 k는 약 0.24–2.56 s⁻¹이다.[2] 이는 발표된 시간에서 환산한 범위다.[2] 실제 적합에는 같은 위치의 부호 있는 B를 넣는다.[2] 일부 비중심 위치의 >60 s는 우측 검열(right censoring)로 입력한다.[2] 같은 근사에서 k<0.0384 s⁻¹라는 상한만 준다.[2]

[확립·실험 범위] Okano의 교류 제전기와 접지망 시험에서 주파수 1–20 Hz에 걸쳐 차폐로 전류밀도와 전기장이 줄었다.[2,4] 이 배치의 결과를 블라인드 홀의 전달계수로 사용할 근거, 그리고 실제 도장 부품의 재질·곡률·접지별 범용 차폐계수는 찾지 못함.[2,4]

## (d) 공개 측정값과 불확도

| 공개 자료 위치 | 읽을 수 있는 값과 한계 |
|---|---|
| minION2 성능 시험 그림 1–4와 마지막 배치도 | [확립] 그림 1·2는 팬 단계별 감쇠, 그림 3·4는 같은 좌표의 오프셋이다. 고속 TP2의 오프셋 표기 세 값은 도면 순서대로 −3.0, +0.6, −7.5 V이다. TP1에는 고속 감쇠 >60 s와 수치 없는 오프셋 칸이 함께 있다. 빈칸에 0 V를 대입하지 않는다.[2] |
| 280A 사양표 | [확립·기기 사양] 판 정전용량 20 pF ±5%(부유용량 제외), 시간 지시 정확도 ±(판독의 0.1%+최하위 한 자리), 1000 s 미만 분해능 0.1 s이다. 전압 지시 정확도 ±(판독의 0.1%+최하위 세 자리), 100 V 미만 분해능 0.1 V이다. 시작·종료 문턱 설정 정확도는 설정의 0.3%와 2.5 V 항을 별도로 가진다.[3] |
| 오차 해석 | [관행·계산] 1.0 s 판독의 시간 표시 사양만 적용하면 약 ±0.101 s이다. 여기에 문턱 오차, 위치 재현성, 반복 편차가 더해진다. 해당 시험기의 교정성적서, 점별 반복 원시파일, 합성 확장불확도는 찾지 못함.[2,3] |
| Okano 그림 2–4 | [확립] 그림 2는 판 전압의 시간곡선과 국소 기울기를, 그림 3·4는 차폐 유무에 따른 중화 전류밀도와 전기장을 제공한다. 판형 부품에서 지수 근사의 모양을 대조할 자료다.[4] |

## (e) 결과를 가린 검증 설계

[관행·제안] 기준 지그의 노출 위치와 가림 위치에서 각각 B,k를 식별한 뒤 계수를 고정한다.[1–5] 독립 생산일에 같은 지그의 새 부품을 써서 노출→가림→노출 이동 전체를 보류한다.[1–5] 입구 전위, 위치별 체류시간, 실제 풍속, 팬 단계, 온습도와 접지 상태만 모델에 입력한다.[1–5] 양·음 초기 조건은 따로 평가한다.[1–5]

[관행·판정] 부품별 출구 전위의 오차 e=V예측−V관측(V), 보류 부품 N개에 대한 MAE=Σ|e|/N(V), 가장 큰 |e|와 극성별 편향을 보고한다.[1–4] 별도 CPM 검증에서는 같은 문턱의 시간 오차(s)를 보고하며 검열값은 부등식으로 평가한다.[1–4]

[관행·사전 허용차] 검증 전 공정 담당자가 다음 단계의 허용 잔류 전위와 판정 경계까지 확보할 여유 M(V)를 정한다.[1–3,5] 독립 반복 및 계기 사양으로 정한 측정 불확도 U(V)를 빼고 ε=M−U를 동결한 뒤 각 면에서 |e|≤ε를 확인한다.[1–3,5] ε≤0이면 합격 판정을 보류한다.[1–3,5] 이 공정 고유의 허용 전위 자료는 찾지 못함.[1–3,5]

## 출처

1. IEC · IEC 61340-4-7, Electrostatics — Ionization · 2025 · <https://webstore.iec.ch/en/publication/68397>
2. Simco-Ion · Performance Test, minION2 Benchtop Ionizing Blower · 2024 · <https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1979&PortalId=0&TabId=145&language=en-US>
3. Simco-Ion · Model 280A Charge Plate Monitor, Specifications · 2022 · <https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?PortalId=0&TabId=145&command=core_download&entryid=58&language=en-US>
4. M. Okano · Effects of operating frequency on the neutralization characteristics of a corona ionizer with electric field shield · 2022 · <https://ijpest.com/Contents/16/2/PDF/2022-16-e02002.pdf>
5. Advanced Energy · Monroe 282 Series · 웹페이지 발행연도 확인 못 함 · <https://www.advancedenergy.com/en-us/products/sense-and-measurement/esd-instrumentation/portable-fieldmeters-and-voltmeters/monroe-282-series/>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| [관행] 판 시험과 실제 부품 좌표의 잔류 전위를 짝지어 기록한다. | [1](https://webstore.iec.ch/en/publication/68397), [2](https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1979&PortalId=0&TabId=145&language=en-US), [5](https://www.advancedenergy.com/en-us/products/sense-and-measurement/esd-instrumentation/portable-fieldmeters-and-voltmeters/monroe-282-series/) |
| [관행] 가림·극성별 k와 B를 식별하고 검열 관측을 보존한다. | [2](https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?Command=Core_Download&EntryId=1979&PortalId=0&TabId=145&language=en-US), [4](https://ijpest.com/Contents/16/2/PDF/2022-16-e02002.pdf) |
| [관행] 사전 허용차에 전압·시간 계기의 분해능과 문턱 오차를 반영한다. | [1](https://webstore.iec.ch/en/publication/68397), [3](https://technology-ionization.simco-ion.com/DesktopModules/Bring2mind/DMX/API/Entries/Download?PortalId=0&TabId=145&command=core_download&entryid=58&language=en-US) |
