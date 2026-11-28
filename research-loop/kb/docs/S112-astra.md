---
id: S112-astra
question_id: S112
domain: semiconductor-processes
source: astra
title: 뒷면 연삭의 두께 편차와 냉각수 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_BACKGRIND 행의 공정 모델·실측 연결 한계
---
# S112 · 뒷면 연삭의 두께 편차와 냉각수 부하
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:41:24 KST
- 질문 문서: queue/S112-backgrind-tolerance.md

## 요약

- **관행·제안** 평균 제거 깊이는 실제 축 이송에 대한 지연으로, 반경별 잔류 두께는 연삭 휠과 척의 기울기가 만드는 형상으로 계산한다. 두께 총편차(total thickness variation, TTV)의 출력은 검사 영역의 최대 두께와 최소 두께의 차 [µm]다.[1–4]
- **확립·실험 범위** 300 mm급 실리콘 뒷면 연삭에서 척 각도를 보정하여 TTV 0.86 µm를 얻은 공개 지도가 있다. 표면 아래 균열 깊이는 별도 단면 측정으로 검증할 수 있다.[1,5]
- **논쟁·적용 한계** 장비 탄성만으로 반경 형상의 부호를 결정할 수 없다. 냉각수 사용량은 노즐 유량을 적산하고 열부하는 온도차까지 계측한 경우에 산출한다.[1,3,4]

## (a) 경계와 측정

**관행·설계안** 입구에는 척(chuck)에 흡착하기 전 웨이퍼의 양면 두께 지도, 앞면 보호 테이프 유무, 연삭 휠(grinding wheel)의 식별자를 둔다. 접촉 시작부터 황삭·정삭·무이송 연삭(spark-out)·퇴피까지는 장비 이력을, 출구에서는 흡착 해제 후 세정·건조한 동일 좌표의 두께를 기록한다. 척 위 한 면의 높이와 웨이퍼 두께는 서로 다른 관측량이다.[1–3]

| 입력 | 측정 방법 제안 |
|---|---|
| 축 이송·회전 | **관행** 축 위치 z [µm]의 시간차로 실제 이송 [µm/s]을 구하고 지령값도 보존한다. 휠과 척 인코더 회전수 [rpm], 두 축 사이 각도, 접촉과 퇴피 시각을 동기화한다.[1,4,5] |
| 휠·지지 상태 | **관행** 입도, 결합재, 드레싱(dressing) 직후 형상, 그 뒤 가공한 장수, 척의 중심–끝 높이차를 저장한다. 정삭 중 힘 [N] 또는 축 동력의 변화는 마모 상태를 식별할 보조 관측량으로 둔다.[1,3,4] |
| 냉각수 | **관행·제안** 노즐 출구 유량계의 Q [L/min]를 시간당 채취량과 대조하고 노즐 위치, 공급·회수 수온, 유량이 켜진 시점을 기록한다. 한 장의 부하는 ΣQΔt/60 [L/wafer], Δt는 초다. 열량이 필요하면 회수 질량유량과 비열 및 공급·회수 온도차를 함께 측정하는 경계를 정한다.[1,5,6] |

## (b) 제거와 탄성의 계산

**확립·측정 정의** 두께 hⱼ는 같은 위치의 앞뒷면 간 거리 [µm]다. 같은 검사 마스크 안에서 TTV=maxⱼhⱼ−minⱼhⱼ이며, 반경 평균을 먼저 내면 방위각 방향의 극값을 잃을 수 있다. SEMI MF1530 공개 범위는 깨끗하고 건조한 웨이퍼, 지름 50 mm 이상, 두께 약 100 µm 이상이다.[1,2]

**관행·제안** 접촉 원점에서 아래로 향한 실제 축 진입량 u [µm], 평균 제거 깊이 x [µm], 탄성 처짐 d=u−x [µm]를 둔다. 작은 운전 구간에서 Fₙ=k d, ẋ=Fₙ/c로 선형화하면 τ=c/k [s], ẋ=(u−x)/τ가 된다. k [N/µm]는 고정 위치 하중–변위 시험, c [N·s/µm]는 안정 이송에서 힘/실제 제거속도로 독립 추정한다. 하중이 풀려 접촉이 끊긴 구간에서는 제거를 멈춘다.[3,4]

**관행·유도** 시간 간격 Δt 동안 축을 uₖ에서 속도 f [µm/s]로 움직이고 접촉이 유지되면 xₖ₊₁=uₖ+fΔt−fτ+(xₖ−uₖ+fτ)exp(−Δt/τ)이다. f=0인 스파크아웃에서는 미제거 잔량 d만 지수적으로 줄어든다. 목표 두께에 강제로 값을 맞추면 실제 과연삭이나 미달이 검증 결과에서 사라진다.[3,4]

**관행·제안** 균일한 입구 두께의 축대칭 로트에서는 h(r)=h̄+g(r)로 두고 g의 면적가중 평균을 0으로 맞춘다. 중심–끝 두께차와 그 두 점을 이은 직선에서 가장 크게 벗어난 잔차를 별도 계수로 적합한다. 입구가 불균일하면 h₀(r,θ)에서 지역 제거량을 빼고, 제거 부피는 ΣAⱼ(h₀ⱼ−hⱼ)로 계산한다. A가 mm²이고 두께가 µm이면 결과에 10⁻³을 곱해 mm³로 환산한다.[1,2]

## (c) 계수와 운전 범위

| 측정 조건 | 사용할 수 있는 근거 |
|---|---|
| **확립** Liu 외, 2022년, 두께 775→약 100 µm, 황삭 #325·정삭 #2000, 휠/척 3000/280 rpm, 최종 이송 0.3 µm/s, 탈이온수 20±0.5 °C | 기준 웨이퍼 중심–끝 성분 2.85 µm, 직선 잔차 성분 0.21 µm, 전체 TTV 3.19 µm였다. 그림 17로 동일 장비에서 기울기 변화에 대한 형상 감도를 적합할 수 있다.[1] |
| **확립** DISCO, 2025년, 무테이프 실험 | 그림 3에서 가공 조건과 척 기울기 조정 전후 TTV가 약 1.3 및 0.3 µm였다. 두 요인을 함께 바꾼 결과라서 어느 한 요인의 단독 계수로 쓸 수 없다.[3] |
| **논쟁** 지연 계수 이전 | 플런지 연삭(plunge grinding) 실험은 접촉 강성이 하중에 따라 달라짐을 보였다. **찾지 못함** 위 실리콘 웨이퍼·정삭 휠 조합에 대해 온도·테이프·하중별로 독립 실측한 k, c, τ의 수치 범위. 원통 연삭값은 이 장비의 초기화에 사용하지 않는다.[1,3,4] |

## (d) 공개 반경 측정과 손상

- **확립** [1] 그림 16(a–f)는 웨이퍼 두께 등고선, 그림 17(a)는 중심부터 반경 147 mm까지의 8개 반경 평균이다. 그림 14의 F50 적외선 간섭계는 실리콘 범위 7–1000 µm, 정확도 0.4% 풀스케일로 기재됐다. 같은 장비의 두 점 차에서는 공통 오차가 상쇄될 수 있어 이 사양 하나로 TTV의 불확도를 정할 수 없다.[1,6]
- **확립** [5] 표 1·그림 10은 2019년 8인치 Si(100), 휠/척 2399/120 rpm, #400·#600, 90 µm/min 이송 후 스파크아웃 10 s 조건이다. 반경별 시편 A–D 및 결정방향별 균열 깊이는 그림 판독으로 #400 약 10–13 µm, #600 약 4–6 µm이다. 손상 깊이를 남은 기판 두께에서 일괄 차감하지 않는다.[5]
- **찾지 못함** 두 논문의 동일 웨이퍼에 대응하는 반경별 두께·균열 깊이 원표와 각 위치의 확장불확도. [5] 그림의 오차막대와 [1]의 계기 정확도는 각각 출처가 다른 정보다.[1,5,6]

## (e) 보류 검증 설계

**관행·제안** 그림 16의 기울기 스윕을 참조하여 별도 웨이퍼에 α 보정 −0.0006°를 지정한다. 나머지 각도에서 형상 계수를 정하고 동일 정삭 휠·척·냉각 조건에서 실제 접촉 원점, 진입 z(t), 힘, 퇴피 시각을 기록한다. 스파크아웃은 별도 지정한 시간 동안 이송 0을 유지한다. 초기 두께와 입력 기록만 열어 예측 지도를 동결한 뒤 결과 지도를 비교한다.[1,4]

**관행·제안** 점별 제곱평균제곱근오차(RMSE)=√[Σ(h예측−h측정)²/N] [µm], TTV 절대오차 [µm], 평균 두께 편향 [µm]을 함께 보고한다. N은 동일 마스크의 유효 좌표 수다. 제품 도면과 다음 공정의 잔류 두께 예산으로 각 한계를 먼저 정하고 반복 장착·교정으로 구한 확장불확도를 차감한 폭 안에서 판정한다. 불확도보다 좁은 허용폭은 미판정으로 둔다.[1,2,6]

## 출처

[1] Y. Liu 외 · An Investigation on the Total Thickness Variation Control and Optimization in the Wafer Backside Grinding Process · 2022 · https://www.mdpi.com/1996-1944/15/12/4230

[2] SEMI · MF1530, Test Method for Measuring Flatness, Thickness, and Total Thickness Variation on Silicon Wafers by Automated Noncontact Scanning · 2007·2024 재승인 · https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning

[3] DISCO · Governing Factors of Processing Quality for the Silicon Wafer Thinning Process · 2025 · https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf

[4] F. Hashimoto·H. Iwashita · The Effect of Grinding Wheel Contact Stiffness on Plunge Grinding Cycle · 2020 · https://www.mdpi.com/2411-5134/5/4/62

[5] J. Yin 외 · Subsurface Damage Detection on Ground Silicon Wafers Using Polarized Laser Scattering · 2019 · https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022121414181650.pdf

[6] JCGM / BIPM · JCGM 100 및 JCGM 106, 측정불확도와 적합성 판정 지침 목록 · 2008·2012 · https://www.bipm.org/en/committees/jc/jcgm/publications

## 우리 경우의 권고

| 권고 | 근거 출처 번호와 URL |
|---|---|
| 평균 두께·반경 형상·전면 TTV를 각각 검증한다. | [출처 1](https://www.mdpi.com/1996-1944/15/12/4230), [출처 2](https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning) |
| 실제 연삭기의 하중 이력에서 지연을 교정한다. | [출처 3](https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf), [출처 4](https://www.mdpi.com/2411-5134/5/4/62) |
| 균열 깊이와 냉각수 계량값에 별도의 관측 단위를 둔다. | [출처 1](https://www.mdpi.com/1996-1944/15/12/4230), [출처 5](https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022121414181650.pdf), [출처 6](https://www.bipm.org/en/committees/jc/jcgm/publications) |
