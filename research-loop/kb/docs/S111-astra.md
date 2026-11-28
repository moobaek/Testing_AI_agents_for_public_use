---
id: S111-astra
question_id: S111
domain: semiconductor-processes
source: astra
title: 평탄화 제거율과 슬러리 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CMP 행의 공정 모델·실측 연결 한계
---
# S111 · 평탄화 제거율과 슬러리 소모량
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:39:38 KST
- 질문 문서: queue/S111-cmp-removal.md

## 요약

- **관행** 산화막 화학기계적 평탄화(chemical mechanical polishing, CMP)의 첫 모델은 압력과 미끄럼 속도를 곱해 막 두께 감소를 적분하고, 웨이퍼당 슬러리 투입량은 펌프 유량을 별도로 적분하는 방식이다.[1–3]
- **확립·실험 범위** 실리콘 소편에서 유량을 올리면 제거율이 평탄해졌지만, 산화막 웨이퍼에서는 같은 유량에서도 주입 위치에 따라 제거율이 달랐다.[2,3]
- **논쟁·적용 한계** 한 가지 포화 유량이나 프레스턴 계수(Preston coefficient)를 재료·패드·주입기 사이에 옮길 근거가 부족하다.[1–4]

## (a) 경계와 측정

**관행·설계안** 입구를 연마 전 막 두께 지도와 컨디셔닝을 마친 패드로, 출구를 헤드 분리 시점의 잔류막 및 그 웨이퍼에 배정한 새 슬러리 부피로 정한다. 동일 좌표의 연마 전후 반사율 측정(reflectometry)으로 제거량을 구하고, 접촉 전 예비 주입과 세정수는 유량 기록에 별도 구간으로 표시한다.[2,4]

| 입력 | 작업 기록과 단위 |
|---|---|
| 공칭 접촉 압력 | **관행·제안** 수직 하중 센서의 힘 F [N]을 연마하는 공칭 면적 A [m²]로 나눠 P [Pa]로 기록한다. 구역별 압력이 있으면 구역 면적도 저장한다. 돌기 한 개의 실제 접촉응력과 구분한다.[1] |
| 상대 속도 | **관행·제안** 회전 인코더의 패드·헤드 각속도 [rad/s] 및 각 회전축으로부터 측정점까지의 위치 [m]로 두 표면 속도 벡터의 차의 크기 v [m/s]를 구한다. 헤드 이동이 있으면 그 병진속도도 포함한다.[1,2] |
| 유량과 시간 | **관행·제안** 노즐 출구에서 일정 시간 받은 슬러리 질량을 밀도와 채취 시간으로 나누어 유량 Q를 교정한다. 공급 밸브와 하중 신호를 같은 시계로 기록해 유량 적분 구간과 접촉 시간 Δt [s]을 재현한다.[2,3,5] |

## (b) 이산시간식과 포화

**관행** [1] 식 (1)–(2)의 기준식은 R=KₚPv이다. R은 제거 두께율 [m/s], Kₚ는 [Pa⁻¹]이다. 면적이 다른 구역 j의 두께 감소는 Δhⱼ=min(hⱼ, KₚPⱼvⱼ f(Q)Δt), 웨이퍼 평균은 ΣAⱼΔhⱼ/ΣAⱼ로 정의한다. 현재 층을 다 쓰면 다음 층의 계수를 적용할 때까지 적분을 끊는다.[1,2,4]

**관행·제안** 동일 재료·주입기의 정상상태에서 f(Q)=min(1,Q/Q*)를 가장 단순한 후보로 둔다. Q*는 포화 가지에 닿는 유량이며 Q와 같은 단위이다. [3] 그림 1이 뒷받침하는 것은 평탄 구간의 존재다. 직선 저유량 가지와 꺾이는 지점은 시험할 근사다. 고유량 자료로 Kₚ, 고정 하중·속도 유량 스윕으로 Q*를 따로 추정한다.[1–3]

**확립·정의** Q가 mL/min이면 한 장의 공급량 V=ΣQₖΔtₖ/60 [mL/wafer]이다. 접촉부 도달률은 계면을 통과한 부피/공급한 부피이며 펌프 출구 적산만으로 구할 수 없다. **논쟁** 잔류 세정수 교체 중의 과도 응답에 정상상태 f를 그대로 적용하면 패드 홈별 지연이 사라진다.[2,4]

## (c) 공개 계수와 유효 범위

| 출처와 조건 | 식에 옮길 수 있는 값과 한계 |
|---|---|
| **확립** 1997년 열산화막 1 µm, 지름 200 mm, IC1000/Suba IV, pH 약 10.3, 패드 20 rpm | 압력 4–11 psi, 캐리어 10–50 rpm에서 [1] 식 (8)은 압력 지수 5/6, 속도 지수 1/2이다. 표 I의 적합인자 M은 원문 표기 28.614–34.963으로 압력에 따라 달라졌다. 이 수치는 원문의 Å/min, psi, rpm 조합에서만 사용하고 SI형 Kₚ로 대입하지 않는다. 저압·고속에서 예측보다 제거율이 작았다.[1] |
| **확립** 2011년 Si(100) 20×15 mm 소편, 20 kPa, pH 7, 과산화수소 0.4 vol%, 연마재 2.5 vol% | 공급 20–100 mL/min 중 약 70 mL/min부터 평탄해졌다. 소편과 해당 조성의 Q* 초기값이다.[3] |
| **확립** 2017년 지름 300 mm 무패턴 SiO₂, IC-1000 K-groove, 27.6 kPa, 1.5 m/s, 60 s | 150·250 mL/min 비교에서 혼합 주입 150의 평균 제거율이 중앙 주입 250에 견줄 만했다. **찾지 못함** 이 조합에서 포화 유량과 독립적으로 측정하고 불확도까지 제시한 SI형 Kₚ 범위.[2] |

## (d) 공개 측정의 위치

| 자료 | 관측값, 계측 한계 |
|---|---|
| **확립** [1] 그림 1·2와 표 I | Nanospec으로 전후 17점을 측정한 평균 제거율 대 하중·속도다. 점별 두께 지도 원표는 찾지 못함.[1] |
| **확립** [3] 그림 1, 방법 절 | 유량별 질량 손실 기반 제거율, 시험당 3회 반복, 저울 분해능 10⁻⁵ g이다. 분해능은 두께의 확장불확도와 다르다.[3,5] |
| **확립** [4] 그림 11(a,b), 실험 절 | 300 mm 산화막의 동일 직선상 50점 반사계(ST5030-SL) 측정과 패드별 프로파일이다. 압력 21 kPa, 유량 160 mL/min 고정이므로 홈 형상 효과를 비교할 수 있다.[4] |
| **찾지 못함** | 같은 막·패드에서 하중과 유량을 교차 변화시킨 2차원 전후 두께 원표, 좌표별 교정불확도 및 웨이퍼별 펌프 이력을 함께 제공하는 공개 자료.[1–4] |

## (e) 보류 검증 설계

**관행·제안** [2]의 산화막·중앙 주입 구성을 복제하고 독립 웨이퍼 한 로트를 보류한다. 전후 지도와 실측 유량을 봉인하고, 고정한 Kₚ와 Q*로 입력 27.6 kPa, 1.5 m/s, 250 mL/min, 접촉 60 s의 평균 제거 두께 [nm]와 공급량 [mL/wafer]을 먼저 계산한다. 밸브가 접촉 중에만 열리면 후자의 이상값은 250 mL/wafer이다. 도달 지연과 펌프 오차는 유량계 및 수집 질량으로 따로 확인한다.[1,2,5]

**관행·제안** 결과 공개 전에 지도 좌표·가장자리 제외폭·면적 가중치·로트 분할을 고정한다. 두 출력 각각에 제품 두께 예산 Bₕ [nm]와 소모량 예산 Bᵥ [mL/wafer]를 지정하고 |예측−관측|+U≤B를 판정식으로 등록한다. U는 두께 차 또는 유량 적분의 교정·반복·공분산을 반영한 확장불확도다. B나 U가 없으면 수치 오차만 보고하고 합격 판정을 보류한다.[2,4,5]

## 출처

[1] W.-T. Tseng·Y.-L. Wang · Re-examination of Pressure and Speed Dependences of Removal Rate during Chemical-Mechanical Polishing Processes · 1997 · https://ir.lib.nycu.edu.tw/server/api/core/bitstreams/6b5c3bb4-0bdf-40b5-8e92-ab671e28c2af/content

[2] M. Bahr 외 · Slurry Injection Schemes on the Extent of Slurry Mixing and Availability during Chemical Mechanical Planarization · 2017 · https://www.mdpi.com/2072-666X/8/6/170

[3] Y. G. Wang 외 · Chemical effect on the material removal rate in the CMP of silicon wafers · 2011 · https://www.precision-manufacturing.unsw.edu.au/sites/pm/files/uploads/Publications/Ductile_Mach_of_Brittle_Mat/chemical_effect_on_the_material_removal_rate_in_the_cmp_of_silicon_wafers_1.pdf

[4] Y. Cho 외 · Simulation and Experimental Investigation of the Radial Groove Effect on Slurry Flow in Oxide Chemical Mechanical Polishing · 2022 · https://www.mdpi.com/2076-3417/12/9/4339

[5] JCGM / BIPM · JCGM 100 및 JCGM 106, 측정불확도와 적합성 판정 지침 목록 · 2008·2012 · https://www.bipm.org/en/committees/jc/jcgm/publications

## 우리 경우의 권고

| 권고 | 근거 출처 번호와 URL |
|---|---|
| 프레스턴 계수와 포화 유량을 별도 스윕으로 맞춘다. | [출처 1](https://ir.lib.nycu.edu.tw/server/api/core/bitstreams/6b5c3bb4-0bdf-40b5-8e92-ab671e28c2af/content), [출처 3](https://www.precision-manufacturing.unsw.edu.au/sites/pm/files/uploads/Publications/Ductile_Mach_of_Brittle_Mat/chemical_effect_on_the_material_removal_rate_in_the_cmp_of_silicon_wafers_1.pdf) |
| 주입기·패드 식별자와 공급량을 재료 제거량과 함께 저장한다. | [출처 2](https://www.mdpi.com/2072-666X/8/6/170), [출처 4](https://www.mdpi.com/2076-3417/12/9/4339) |
| 독립 웨이퍼의 두께와 공급량에 각각 허용오차를 정한다. | [출처 2](https://www.mdpi.com/2072-666X/8/6/170), [출처 4](https://www.mdpi.com/2076-3417/12/9/4339), [출처 5](https://www.bipm.org/en/committees/jc/jcgm/publications) |
