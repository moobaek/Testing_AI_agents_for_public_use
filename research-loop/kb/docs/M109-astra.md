---
id: M109-astra
question_id: M109
domain: manufacturing-processes
source: astra
title: 4단 압연의 패스별 하중과 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — FOUR_HIGH_ROLLING 행의 공정 모델·실측 연결 한계
---
# M109 · 4단 압연의 패스별 하중과 두께

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:55:00 KST
- 질문 문서: queue/M109-rolling-load.md

## 요약

**관행 · 권고** 4단 압연기(four-high mill)는 두 작업 롤과 두 백업 롤로 구성된다. 패스 수는 스케줄에서 정한다. 각 패스에서 롤 분리력(roll separating force)과 하중을 받은 간극을 함께 풀고, 계산된 출구 두께와 온도를 다음 패스에 넘긴다.[1–3]
**확립** 저탄소강 산업시험 그림 9에서 패스별 출구 두께와 분리력을 같은 점으로 대조할 수 있다. 계측 불확도가 필요한 합격 판정에는 추가 교정 기록이 필요하다.[1,6]

## (a) 패스의 경계와 입력

**관행 · 제안** 한 소재 조각이 작업 롤에 물리는 시점부터 빠져나올 때까지를 패스로 잡는다. 입구 두께 H와 출구 두께 h는 동일한 폭 위치에서 동기화한 두께계(gauge)로, 무부하 간극 S는 영점 교정한 압하 위치계로, 좌우 분리력의 합 F는 하중계로 취득한다. 틈새 설정값·위치 피드백·소재 실측 두께를 서로 다른 열에 저장한다.[1–3]

**관행** 작업 롤 원주속도 u=Rω(m/s)는 회전 인코더로, 소재 출구 속도 v는 레이저 속도계로 구할 수 있다. 선진율(forward slip) f=(v−u)/u를 독립적으로 구하면 계면 조건을 추정할 단서가 된다. 루퍼 각도·연속 질량유량으로 추정한 선진율에는 추정 표시를 붙인다.[4]

**확립 · 재료시험** 열간 유동응력(hot flow stress)은 같은 강종의 열간 압축시험에서 온도 T, 진변형률 ε, 변형률속도 ε̇별 응력(Pa)을 얻는다. 패스 평균은 변형률 구간의 응력 적분을 해당 변형률 폭으로 나눈 값이다. 등방 von Mises 가정에서 단축 압축응력을 평면변형 저항으로 바꿀 때 2/√3을 적용한다. 이미 평면변형 저항으로 제공된 표에는 중복 적용하지 않는다.[1,2]

## (b) 분리력·편평화·냉각의 결합

**관행 · 계산식** 폭 b, 작업 롤 반지름 R, 압하량 Δh=H−h를 m로 통일한다. 평면변형·소각도에서 접촉 투영길이 L≈√(R′Δh), 분리력 F=b∫₀ᴸp(x)dx=bL·K̄·Q이다. p는 국소 압력(Pa), K̄는 패스 평균 평면변형 저항(Pa), Q는 평균압력/K̄이다. 구현은 장력조건을 넣은 슬래브 평형(slab equilibrium) 해의 Q를 압하율, L/h, 마찰, 전후방 장력별로 표화해 사용할 수 있다.[1,2,5]

**관행 · 닫힘식** Hitchcock 등가 반지름 R′=R[1+16(1−νᵣ²)F/(πEᵣbΔh)]에서 Eᵣ는 롤 탄성계수(Pa), νᵣ는 푸아송비다. 압연기 신장(mill stretch)을 선형화하면 h≈S+F/M이며 M은 해당 폭·하중에서 교정한 유효 밀 강성(N/m)이다. R′는 접촉길이를 바꾸고 M은 하중으로 벌어진 간극을 정한다. 강성 교정에 포함된 탄성변위를 별도로 다시 더하면 중복된다.[2,3,5]

**관행 · 마찰** 쿨롱 마찰 한계 μp를 쓰되 끌림 방향은 중립점에서 바뀐다. 단순 혼합 모델에서는 접선응력 크기를 min(μp,k)로 제한할 수 있다. k는 소재의 전단 유동응력(Pa)이다. 완전 고착을 가정한 Sims식으로 Q를 얻었으면 μ 효과를 다시 곱하지 않는다.[1,4,5]

**관행 · 열수지** 양면이 같은 공기에 노출되고 두께 방향 온도를 하나로 근사하면 ρcₚh·dT/dt=−2[hₐ(T−Tₐ)+εᵣσ(T⁴−Tₛᵤᵣ⁴)]이다. ρ(kg/m³), cₚ(J/kg/K), 대류계수 hₐ(W/m²/K), 방사율 εᵣ, 복사상수 σ(W/m²/K⁴)를 쓰고 복사 온도는 K다. 패스 출구에서 다음 물림까지 실제 경과시간을 적분한다. 물분사·롤 접촉 구간에는 해당 열유속을 적용하고, 소성일의 발열은 패스 내부 항으로 처리한다.[1,2]

**관행 · 실행** 0<h<H에서 F와 h를 반복 계산한다. 두 잔차가 수렴한 뒤에만 다음 패스 상태를 갱신한다. 무압하·비접촉 상태에는 Δh가 분모에 들어가는 편평화식을 적용할 수 없다. 큰 폭 퍼짐, 강한 온도 구배, 극박재에서 비원형 접촉이 지배하면 폭·두께 방향 해상도를 높인다.[1,2,5]

## (c) 계수의 출처와 범위

| 조건 | 사용할 수 있는 근거 |
|---|---|
| 탄소강·미세합금강, Usiminas 6개 사상 스탠드, 2012년 | **확립 · 역산 결과** 표 1의 평균 μ는 F1부터 0.43, 0.35, 0.28, 0.26, 0.24, 0.26이다. 총 16,383코일에서 구했고 마지막 스탠드는 유효 역산 비율이 약 35%였다. 독립적인 마찰시험 범위로 취급하면 안 된다.[4] |
| 이중상강 열간 압축, 2025년 | **확립 · 시험 범위** 800–1200 °C, 0.01–100 s⁻¹, 목표 진변형률 0.8. 그림 22–23과 표 2에 곡선·적합계수가 있다. 중심 열전대의 온도 정확도는 ±1 °C로 보고했다.[2] |
| 건조 노출 스트립 표면, 2025년 계산 조건 | **관행 · 설정값** hₐ=10 W/(m²·K), εᵣ=0.65를 사용했다. 수분사 열전달계수와 재결정 속도에는 개별 조건이 필요하다.[2] |

**논쟁 · 모델 선택** 분리력만으로 마찰 감소와 재결정 연화를 유일하게 분리하기 어렵다. 선진율·온도·강종별 압축곡선이 갖춰진 구간에서 후보 모델을 비교할 수 있다.[1,2,4]

## (d) 공개 패스 데이터

**확립** Zambrano 등의 저탄소강 시험은 최종 1.06–2.68 mm로 압연했다. 표 1은 최종 치수·조성, 그림 3은 출구 두께별 속도, 그림 9는 패스별 출구 두께에 대한 분리력이다. 그림 9의 두 축을 한 점으로 읽어야 한다.[1]

**확립** Guo 등의 2023년 Q345B 사례 표 5는 스탠드 평균을 제공한다. 예컨대 F3의 열은 속도 3.53 m/s, 입구 두께 0.0056 m, 힘 22,130 kN, 간극 0.0061 m다. 표 2의 규격별 패스 스케줄과 표 5의 집계평균은 동일 코일의 시계열로 이어 붙일 수 없다. 수집 간격 20–50 ms는 시간 간격이다.[3]

**관행 · 증거 한계** 위 그림의 하중계와 패스별 독립 두께계 교정 불확도, 같은 코일에서 동기화된 원시 수치표는 찾지 못함. 압축시험의 ±1 °C를 압연 하중이나 두께 오차에 전용할 수 없다.[1–3]

## (e) 보류 코일의 전 패스 검증

**관행 · 제안** 같은 강종에서 독립 코일 하나와 그 패스 스케줄 전체를 보류한다. 최초 H·폭·입구 온도, 이후 실제 간극 설정·속도·전후방 장력·분사·패스 간 대기 이력만 입력한다. 각 패스 출구 예측을 연쇄시키고 실측 중간 두께를 입력에 다시 넣지 않는다. 그림 9는 부하 규모를 점검하는 별도 비교에 쓴다.[1–4]

**관행 · 판정 설계** 패스별 힘 오차 (F예측−F실측)/1000 kN(F는 N)와 두께 오차 1000(h예측−h실측) mm(h는 m)를 보고한다. 코일 결과를 열기 전에 패스 하중 여유와 최종 제품 두께 허용차에서 모델 오차 예산을 각각 정하고, 계기의 확장불확도와 정렬 오차를 반영한 가드밴드를 뺀다. 두 채널의 최대 절대오차가 각각의 허용폭 안에 들 때 통과한다. 이 설비의 승인된 허용폭은 찾지 못함.[1,3,6]

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 패스마다 밀 강성과 편평화를 반영하여 힘·두께를 같이 계산한다. | [2](https://oulurepo.oulu.fi/bitstream/handle/10024/53703/nbnfioulu-202412187446.pdf%3Bjsessionid%3D392E4D3451648B7C306D8FF6FA87860B?sequence=1) · [3](https://www.mdpi.com/1424-8220/23/13/6038) · [5](https://link.springer.com/article/10.1007/s12289-024-01860-w) |
| 마찰 범위는 스탠드·선진율, 유동응력은 강종별 압축시험에 묶는다. | [2](https://oulurepo.oulu.fi/bitstream/handle/10024/53703/nbnfioulu-202412187446.pdf%3Bjsessionid%3D392E4D3451648B7C306D8FF6FA87860B?sequence=1) · [4](https://www.gorni.eng.br/e/Gorni_TMM_Abr2012.pdf) |
| 힘과 두께를 독립 관측으로 검증하고 허용폭을 사전 등록한다. | [1](https://www.jstage.jst.go.jp/article/isijinternational1989/43/7/43_7_1030/_pdf/-char/en) · [3](https://www.mdpi.com/1424-8220/23/13/6038) · [6](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1659083025736&version=1.7) |

## 출처

[1] Zambrano 외 · Hot Rolling of Light Gauge Steel Strip · 2003 · <https://www.jstage.jst.go.jp/article/isijinternational1989/43/7/43_7_1030/_pdf/-char/en>

[2] Joonas Ilmola · Modeling of a thermo-mechanically controlled virtual finishing rolling mill and coil cooling processes · 2025 · <https://oulurepo.oulu.fi/bitstream/handle/10024/53703/nbnfioulu-202412187446.pdf%3Bjsessionid%3D392E4D3451648B7C306D8FF6FA87860B?sequence=1>

[3] Guo 외 · Quality-Related Process Monitoring and Diagnosis of Hot-Rolled Strip Based on Weighted Statistical Feature KPLS · 2023 · <https://www.mdpi.com/1424-8220/23/13/6038>

[4] Gorni·Silva · Characterization of the friction conditions in the finishing stands of a hot strip mill · 2012 · <https://www.gorni.eng.br/e/Gorni_TMM_Abr2012.pdf>

[5] Mimoune 외 · Generalisation of the hydrodynamics model method for hot and cold strip rolling application · 2024 · <https://link.springer.com/article/10.1007/s12289-024-01860-w>

[6] JCGM · Evaluation of measurement data — The role of measurement uncertainty in conformity assessment (JCGM 106) · 2012 · <https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1659083025736&version=1.7>
