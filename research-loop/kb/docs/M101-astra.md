---
id: M101-astra
question_id: M101
domain: manufacturing-processes
source: astra
title: 차체 패널 점용접의 너깃 크기와 접합 품질
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_BODY_JOIN 행의 공정 모델·실측 연결 한계
---
# M101 · 차체 패널 점용접의 너깃 크기와 접합 품질

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:55 KST
- 질문 문서: queue/M101-spot-weld.md

## 요약

관행·모델 제안 — 저항 점용접(resistance spot welding)의 각 통전 구간에서 전류·전압으로 에너지를 적분하고, 같은 판재 적층과 전극 상태에서 보정한 관계로 용융부(nugget)의 접합면 직경을 예측한다. 가압력 변화는 접촉 면적과 전류 밀도를 통해 반영한다. [1–4]  
확립·관측 — 2상강(dual-phase steel) DP600 시험에서는 전류를 높일 때 직경이 커지는 구간과 용융 금속 날림(expulsion)으로 기계적 성능이 저하되는 구간이 모두 관측됐다. 단면 직경, 최대 인장전단 하중, 파괴 양식을 각각 출력해야 한다. [2,3]

## (a) 판재 투입부터 응고·파괴시험까지

| 관행·제안 기록 | 측정 및 정의 |
|---|---|
| 적층(stack-up) | 상·하판 재질·두께(mm), 코팅과 접착층 유무, 겹침 폭, 전극 선단 직경(mm), 마모·연마 이력을 기록한다. 동일 강판끼리의 접합과 이종 금속·접착제 병용 접합을 따로 구분한다. [2,3] |
| 공정 이력 | 무전류 가압(squeeze), 통전(weld), 가압 유지·냉각(hold), 개방 순으로 구간을 나눈다. 전극 하중계 F(t)(N), 동기화한 용접 전류 I(t)(A), 전극 간 전압 U(t)(V), 변위와 냉각수 조건을 기록한다. 공압 설정과 실제 전극력을 별도 필드로 둔다. [1–4,6] |
| 전기 계측 | 전류 분로기의 교정 저항 Rs(Ω)에 걸린 전압 Us(V)에서 I=Us/Rs를 얻거나 교정된 용접 모니터를 쓴다. 순저항 성분에서 R=U/I이므로 교류 영점에서는 나누지 않고 주기 내 유효전력과 실효전류를 사용한다. 주기의 길이는 전원 주파수로 환산한다. [1,2,4] |
| 결과 라벨 | 중심을 지나는 금속조직 단면에서 판–판 계면 용융 폭 d(mm)와 용입 높이를 읽는다. 이 직경, 박리시험 후 뜯겨 나온 버튼 직경, 외부 전극 자국 직경은 관측 정의가 다르다. 같은 설정의 별도 쿠폰으로 겹침 인장전단(lap-shear)의 최대 하중 Fmax(kN)과 계면/뽑힘 파괴를 기록한다. [1–5] |

## (b) 접촉 면적과 에너지로 직경을 갱신하는 식

확립·전기 항 — 시간칸 Δt(s)의 저항 발열 ΔQ=∫I²Rdt(J)다. 전극 사이 측정 전력으로 계산할 때는 리드·유도 성분을 보정한 ∫UIdt를 사용한다. 교류 한 주기의 등가저항은 R_eq=∫UIdt/∫I²dt(Ω)다. 저항에는 판재 벌크와 전극–판, 판–판 접촉이 들어 있으므로 전체 투입 J를 모두 계면 용융열로 놓으면 과대평가한다. [1,2,4]

관행·접촉 축약 — 조건별 전류 통과 면적 A(F,T,변위)(m²)를 가압 흔적과 중단 시험 단면으로 보정한다. 유효 벌크 두께 l(m), 전기비저항 ρₑ(T)(Ω·m), 등가 면적당 접촉저항 r_c(F,T)(Ω·m²)를 사용한 근사는 R_bulk=ρₑl/A, R_contact=r_c/A다. 균일 전류일 때 J=I/A(A/m²), 체적 발열률은 ρₑJ²(W/m³)다. 다중 접점·전류 집중이 심하면 해당 수식의 A는 측정으로 정한 유효 면적이고 육안상 전극 면적과 다를 수 있다. [1,2,4]

관행·최소 구현 — 실제 전압도 관측되는 재생 모드에서는 Eₖ₊₁=Eₖ+∫UIdt로 누적하고, 일정한 힘·판 두께·전극 조건의 성장 구간에서 d̂ₖ=max(0,a+bEₖ)로 조회한다. a는 mm, b는 mm/J이며 별도의 중단시간 쿠폰을 여러 개 절단해 추정한다. Shriver의 에너지–직경 선형 근사는 버튼 지름 실험이므로 계면 단면을 목표로 하면 계수를 다시 적합한다. 용융 개시 전에는 0, 통전 종료 후에는 검증된 최대 용융 폭을 응고 후 라벨로 전달한다. [1–3]

관행·설정값만 있는 예측 — U가 없을 때에는 적층별 R_bulk와 각 계면의 R_contact를 합해 ∫I²Rdt를 계산한다. A와 r_c를 동일 단자 저항 하나로 동시에 역추정하면 비율만 결정된다. 가압 흔적·하중별 저전류 접촉 시험 또는 분리 전압 탭을 독립 입력으로 확보하고, 계수를 고정한 뒤 양산 단면에 적용한다. [1,2,4]

확립·시험 기준 — ISO 14273:2016은 겹친 금속판 점용접의 인장전단 시험편 치수·절차를 다루며 공개 범위는 판 두께 0.5–10 mm 및 최대 용접 직경 7√t(t는 mm)다. 이 상한을 제품 최소 합격 직경으로 쓰지 않는다. 하중은 kN, 파단까지 또는 최대 하중까지의 에너지는 적분 종료점과 함께 J로 표기한다. [2,3,5]

## (c) 적용할 수 있는 계수와 공정창

| 출처의 조건 | 수치와 적용 범위 |
|---|---|
| 확립·공급사 물성, 2025년 연구 표 2 | DP600과 AISI 316의 20 °C 전기비저항은 각각 0.284·0.74 µΩ·m, 20–100 °C 열전도율은 각각 57·14.6 W/(m·K)다. 실온 재료 입력으로 쓰고 용융 직전까지 상수 연장하지 않는다. [3] |
| 확립·Wan 등(2014) | 1.7+1.7 mm DP600, 선단 6 mm 수냉 전극, 50 Hz 교류에서 6–12 kA, 2.0–4.0 kN, 8–17주기(160–340 ms)의 조건군을 시험했다. 3.5 kN·14주기에서 10 kA 초과 시 날림을 관찰했다. 한 논문의 개별 변화 시험을 전 조합이 안정한 직사각형 운전창으로 해석할 수 없다. [2] |
| 확립·Arumugam 등(2025) | 1.4+1.4 mm DP600, 접착제 없는 접합, 2.8 kN·0.8 s에서 표 5의 평균 직경은 7 kA에서 2.23 mm, 10 kA에서 4.89 mm다. 같은 전류 양 끝에서 접착제를 쓴 경우 1.89·5.39 mm였다. [3] |
| 확립·독립 저항 측정의 비교 사례 | Tan 등(2004)은 0.2 mm 니켈판, 51 N에서 두 시험편의 초기 계면 저항 0.27·0.29 mΩ를 계측했다. 분리 계측법을 참고할 수 있으나 니켈의 수치를 DP600에 대입할 근거는 없다. [4] |

논쟁·한계 — 누적 에너지 하나로 직경을 예측하는 관계는 날림·전극 마모·접착층·분기 전류나 펄스 시간 분포가 달라지면 달라진다. 열이 빠져나가는 시간이 달라 같은 총 J라도 단면이 같다고 보장할 수 없다. 위 DP600 조건에서 독립 계측된 계면 비저항 r_c(F,T), 유효 면적 성장 곡선 및 전 조건에 공통인 a,b는 찾지 못함. 보정창 밖에는 예측 보류 표시를 둔다. [1–4]

## (d) 공개 단면, 전단 하중과 불확도

확립·위치 — Wan 등의 그림 2는 단면, 그림 3은 8주기와 17주기의 조직, 그림 5는 파괴 형태, 그림 6은 하중–변위, 그림 7은 직경·최대 하중·흡수 에너지다. 조건당 6회 반복 평균이며 인장기 속도는 10 mm/min였다. Arumugam 등의 그림 7·8은 접합 단면 직경, 그림 10·11은 동종·이종 접합 하중 곡선, 표 5·6은 평균 직경과 파괴 양식이다. 이 실험의 인장기 용량 50 kN은 교정 불확도와 다른 양이다. [2,3]

확립·데이터 위치 — Domínguez Molina의 Mendeley Data v3 레코드는 시편의 전류·힘·시간·재료 조건과 직경·기계적 저항, 열화상 및 디지털 사진을 함께 제공한다고 설명한다. 이 조사에서는 공개 레코드의 설명을 확인했다. 그 사진이 중심 연마 단면이라는 보장은 없어 단면 근거는 위 논문 그림에서 취한다. [2,3,6]

관행·계측 공백 — 같은 로트의 동기화 전류·전압·힘 파형, 광학 길이 교정과 단면의 중심 빗나감, 하중계 교정의 확장불확도까지 연결한 공개 원표는 찾지 못함. 반복 시편의 산포에 계측 오차와 실제 용접 간 변동이 함께 들어가므로 길이 표준과 하중 표준의 교정을 별도 기록한다. [2–6]

## (e) 보류 조건과 판정

관행·사전 설계 — 새 전극 연마 주기의 1.4+1.4 mm DP600 무접착 쿠폰 묶음을 통째로 보류한다. [3]의 일정에서 가압 30주기, 통전 40주기, 유지 35주기(50 Hz), 2.8 kN과 중간 전류 8.5 kA를 명목 입력으로 지정한다. 실제 F·I·U 이력을 독립 계측해 넣고, 모델 계수와 판정 규칙을 보류 단면 공개 전에 동결한다. [1–4]

관행·판정 — 중단시간별 단면 폭과 최종 직경의 편향·절대오차(mm), 짝지은 별도 전단 시편의 최대하중 오차(kN), 날림·파괴양식 누락(개/해당 실측 개수)을 보고한다. 직경에서 하중을 추정하려면 동일 적층·파괴양식의 별도 힘–직경 보정이 필요하다. 그 보정이 없으면 직경만 예측하고 하중은 독립 검증 관측으로 보존한다. 허용치는 제품 도면의 직경 여유와 전단시험 최소하중 여유에서 각각 먼저 정하고, 독립 교정·반복 오차가 허용폭을 분간할 수 있을 때만 판정한다. [1–5]

## 출처

[1] J. Shriver 등 · Control of Resistance Spot Welding · 1999 · <https://huei.engin.umich.edu/wp-content/uploads/sites/186/2015/02/ACC1999_Shriver.pdf>

[2] X. Wan, Y. Wang, P. Zhang · Effects of Welding Schedules on Resistance Spot Welding of DP600 Steel · 2014 · <https://www.jstage.jst.go.jp/article/isijinternational/54/10/54_2375/_html/-char/ja>

[3] A. Arumugam 등 · An Experimental and Simulation Study on the Effect of Adhesive in Weld Bonded Spot Weld Joints · 2025 · <https://www.mdpi.com/2075-4701/15/9/938>

[4] W. Tan 등 · A study of dynamic resistance during small scale resistance spot welding of thin Ni sheets · 2004 · <https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/j-appl-phys-d-2004_tan.pdf>

[5] ISO · ISO 14273, Resistance welding — Destructive testing of welds — Specimen dimensions and procedure for tensile shear testing resistance spot and embossed projection welds · 2016 · <https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/06/12/61273.html?browse=tc>

[6] L. A. Domínguez Molina · Resistance Spot Welding Insights: A Dataset Integrating Process Parameters, Infrared, and Surface Imaging · 2025, v3 · <https://data.mendeley.com/datasets/rwh8kjzdch/3>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 적층·전극별 전력 이력과 중단 시험 단면으로 성장 계수를 보정한다. | [1](https://huei.engin.umich.edu/wp-content/uploads/sites/186/2015/02/ACC1999_Shriver.pdf), [2](https://www.jstage.jst.go.jp/article/isijinternational/54/10/54_2375/_html/-char/ja), [4](https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/j-appl-phys-d-2004_tan.pdf) |
| 날림·접착층·이종재를 별도 상태로 기록한다. | [2](https://www.jstage.jst.go.jp/article/isijinternational/54/10/54_2375/_html/-char/ja), [3](https://www.mdpi.com/2075-4701/15/9/938) |
| 단면과 전단 시험을 같은 조건의 독립 시편에서 대조한다. | [2](https://www.jstage.jst.go.jp/article/isijinternational/54/10/54_2375/_html/-char/ja), [3](https://www.mdpi.com/2075-4701/15/9/938), [5](https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/06/12/61273.html?browse=tc), [6](https://data.mendeley.com/datasets/rwh8kjzdch/3) |
