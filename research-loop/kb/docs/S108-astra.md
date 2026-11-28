---
id: S108-astra
question_id: S108
domain: semiconductor-processes
source: astra
title: 원자층 증착의 사이클별 전구체·퍼지 가스 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ALD 행의 공정 모델·실측 연결 한계
---
# S108 · 원자층 증착의 사이클별 전구체·퍼지 가스 소모량
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:42 KST
- 질문 문서: queue/S108-ald-cycle-balance.md

## 요약

- **관행** — 열 원자층 증착(atomic layer deposition, ALD)의 공장 소모량은 사이클별 입구 몰 유량 적분으로, 제품 편입량은 웨이퍼 면적·실측 성장량·밀도로 구한다. 두 측정의 경계가 다르다. [1–3]
- **확립** — 트라이메틸알루미늄(trimethylaluminum, TMA)과 물을 사용한 실험에서 잔류 물·메탄의 시간 신호와 같은 공정의 막 성장량이 공개됐다. 배기 신호에는 벽면 반응도 들어간다. [1]
- **관행·제안** — 알루미늄 원소 수지, 질소 퍼지 사용량, 처리장치 전단의 화학종별 배출량을 각각 기록한다. [1–3]

## (a) 공급·퍼지·기판 경계

**관행·제안** — 사이클 k의 시작을 TMA 밸브의 열림, 끝을 다음 TMA 밸브의 열림 직전으로 둔다. TMA 펄스, 첫 질소 퍼지(purge), 물 펄스, 두 번째 질소 퍼지, 펌프 배기 시간을 실측 트리거로 나눈다. 계량 경계는 전구체 용기의 출고, 반응기 입구, 배기 처리장치 전단 중 어디인지 채널마다 명시한다. 배관에 머문 재료는 사이클 간 재고로 이월한다. [1–3]

**관행·계측** — 질량유량제어기(mass flow controller)의 가스별 유량, 밸브 시간, 유량계 기준 온도·압력을 기록한다. 기화기 운반가스 유량만 알려진 경우 광학적으로 측정한 전구체 농도와 계측 지점의 압력으로 전구체 유량을 독립 평가할 수 있다. 노출량 ∫pᵢdt(Pa·s)만으로 입구 몰수를 결정할 수 없다. [1,3]

**관행·제안** — 제품 면적은 막을 계상할 실제 코팅 면적의 합이다. 평판 한 면은 πr², 양면은 실제 노출된 면만 더하고 배치에서는 웨이퍼별로 합산한다. 지그·벽·배관은 제품 밖의 별도 표면이다. 기판 단위 결과에는 기판 수와 면적 분모를 함께 붙인다. [1,2]

## (b) 전달·편입·배출의 사이클 수지

| 판정 | 계산식 | 양과 단위 |
|---|---|---|
| 확립·정의 | nᵢ,in=∫ₖ yᵢ p₀Q₀/(R T₀) dt, mᵢ,in=Mᵢnᵢ,in | 혼합물의 표준체적유량 Q₀(m³/s), 표준압 p₀(Pa), 표준온도 T₀(K), 몰분율 yᵢ, 몰질량 Mᵢ(kg/mol). 순수 채널이면 yᵢ=1이다. [2,3] |
| 확립·정의 | GPC=(h끝−h시작)/N, Δm막=ΣρⱼAⱼΔhⱼ | 사이클당 성장(growth per cycle, GPC)은 m/cycle, N은 같은 조건의 완료 사이클 수다. 각 영역의 밀도(kg/m³), 면적(m²), 증분(m)에서 kg/cycle을 얻는다. [1,2] |
| 확립·원소 수지 | nAl,웨이퍼=2Δm막/M(Al₂O₃), η웨이퍼=nAl,웨이퍼/nTMA,in | 화학양론적 Al₂O₃와 TMA 단량체 당량 기준이다. 막의 산소까지 포함한 질량을 TMA 투입 질량으로 나누면 이 Al 이용률이 되지 않는다. [1,2] |
| 확립·보존식 | nAl,out=nAl,in−nAl,웨이퍼−nAl,벽·지그−ΔnAl,재고 | 단위 mol-Al/cycle. 벽막은 반응기 경계에 남고 배기 라인으로 나간 물질은 종별 Al 원자 수로 환산한다. 분자별 배출에는 별도 조성 측정이 필요하다. [1,2] |

**관행·화학량론** — 이상화한 총괄식 2Al(CH₃)₃+3H₂O→Al₂O₃+6CH₄는 원소 수지 검산에 쓸 수 있다. 배기단에서 측정한 몰분율 yᵢ,out과 총 몰 유량을 함께 적분하면 mᵢ,out=Mᵢ∫yᵢ,out ṅout dt다. 표면에 남은 리간드나 물, 기상에 남은 TMA가 있으면 이상식만으로 그 사이클의 메탄·물 배출량을 정하지 않는다. [1,2]

## (c) 문헌 계수와 유효 범위

**확립·측정** — Morales 등의 안정화 후 평균은 0.9±0.1 Å/cycle이다. 초기 수 사이클에는 기판별 성장률 차이가 있고, 얇은 막의 분광타원계(spectroscopic ellipsometry) 결과는 연속막과 고정 광학상수 가정에 의존한다. 200 °C에서 관측된 약 1.6 Å/cycle에는 장비 내 잔류 물의 영향이 의심됐다. [1]

**관행·산정값** — Yuan·Dornfeld의 물질흐름 분석은 600·800·1000 mTorr, TMA와 물의 부분압을 각각 공정압의 15%와 30%로 놓았을 때 웨이퍼 이용률을 TMA 12–20%, 물 8–15%로 산정했다. 이는 특정 장비 면적과 투입 조건에 의존하는 계산 결과다. 다른 장비에서는 막 밀도·벽 면적·입출구 유량을 새로 측정한다. [2]

**논쟁·기작 해석** — 고온 실험의 물 신호를 벽의 잔류·탈착으로 설명한 것은 저자의 해석이다. 기체 신호에서 Al 종이 검출되지 않았더라도 검출한계 이하, 벽 소비, 웨이퍼 소비를 구분할 수 없다. 이 측정에 사용할 독립적인 절대 벽 부착률은 **찾지 못함**. [1,2]

## (d) 공개 시간 신호와 불확도

**확립** — Morales 등의 그림 1에는 Si 기판의 성장, 그림 2(a,b)에는 상온 및 200 °C에서 물 m/z 18과 메탄 m/z 16의 사중극자 질량분석기(quadrupole mass spectrometer, QMS) 신호가 시간별로 있다. 방법 절의 0.5 s씩 네 단계와 사이클 사이 15 s 펌핑을 신호 판독 기준으로 쓸 수 있다. 이 그림은 같은 레시피의 짝 자료이며 매 사이클의 절대 배기 질량 원시표는 **찾지 못함**. [1]

**관행·불확도 구분** — 논문이 보고한 GPC의 ±0.1 Å/cycle과 QMS 분자 신호의 감도는 서로 다른 양이다. 해당 신호의 mol/s 변환 계수·기기 확장불확도는 **찾지 못함**. 배기 질량을 검증하려면 표준 혼합가스로 응답·배경·파편 간섭을 정하고 펌프 배출 유량과 신호 시간 지연을 함께 측정한다. [1,3,4]

## (e) 보류 시험

**관행·제안** — 독립된 상온 Si 기판에서 정상 성장에 들어간 뒤의 연속 20사이클을 보류한다. [1]의 TMA/질소/물/질소 각 0.5 s, 추가 배기 15 s, 퍼지 질소 60 sccm을 입력한다. 질소가 두 번의 퍼지 동안에만 이 유량으로 흐른다는 조건에서 명목 사용량은 1 표준 cm³/cycle, 20사이클에 20 표준 cm³다. 펌핑 15 s의 배경 질소가 별도 실측되면 더한다. 실제 밸브 과도응답은 유량계 적분과 비교한다. [1,3]

**관행·제안** — 독립 보정에서 얻은 GPC로 20사이클 두께 증가(nm), 입구 펄스로 공급량(µmol/cycle), 배기 교정 후 Al 수지 잔차(µmol-Al/cycle)를 예측한다. 사용 목적의 최대 오차를 결과 공개 전 양별로 정하고, 잔차의 절댓값과 확장불확도의 합이 각 허용치 안인지 평가한다. 절대 배기 교정이 없는 공개 그림에서는 펄스 순서와 지연만 검증 대상으로 둔다. [1–4]

## 출처

[1] C. Morales 외 · Combination of Multiple Operando and In-Situ Characterization Techniques in a Single Cluster System for Atomic Layer Deposition · 2023 · <https://www.mdpi.com/2304-6740/11/12/477>
[2] C. Y. Yuan·D. A. Dornfeld · Integrated Sustainability Analysis of Atomic Layer Deposition for Microelectronics Manufacturing · 2010 · <https://escholarship.org/content/qt4w89d0m2/qt4w89d0m2.pdf>
[3] J. Maslar·W. Kimes·B. Sperling · Apparatus for Characterizing Gas-Phase Chemical Precursor Delivery for Thin Film Deposition Processes · 2019 · <https://www.nist.gov/publications/apparatus-characterizing-gas-phase-chemical-precursor-delivery-thin-film-deposition>
[4] NIST · Expanded uncertainty and coverage factor · 연도 확인 못 함 · <https://physics.nist.gov/cuu/Uncertainty/coverage.html>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 운반가스·기화 전구체·질소 퍼지를 서로 다른 입구 채널로 적분한다. | [1](https://www.mdpi.com/2304-6740/11/12/477), [3](https://www.nist.gov/publications/apparatus-characterizing-gas-phase-chemical-precursor-delivery-thin-film-deposition) |
| 웨이퍼 이용률은 Al 원자 기준으로 계산하고 벽·재고를 별도 계상한다. | [1](https://www.mdpi.com/2304-6740/11/12/477), [2](https://escholarship.org/content/qt4w89d0m2/qt4w89d0m2.pdf) |
| 막 두께, 퍼지 사용량, 절대 배출량에 각각 독립된 측정과 허용치를 둔다. | [1](https://www.mdpi.com/2304-6740/11/12/477), [3](https://www.nist.gov/publications/apparatus-characterizing-gas-phase-chemical-precursor-delivery-thin-film-deposition), [4](https://physics.nist.gov/cuu/Uncertainty/coverage.html) |
