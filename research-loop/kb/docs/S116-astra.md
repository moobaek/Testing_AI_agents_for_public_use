---
id: S116-astra
question_id: S116
domain: semiconductor-processes
source: astra
title: 봉지재 충전과 경화 중 유동 정지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MOLD 행의 공정 모델·실측 연결 한계
---
# S116 · 봉지재 충전과 경화 중 유동 정지
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:49:38 KST
- 질문 문서: queue/S116-encapsulation-fill.md

## 요약

- **관행·제안** 에폭시 봉지재(epoxy molding compound, EMC)의 유로를 구간으로 나누고 각 구간의 온도·경화도·점도로 유량을 갱신한다. 연결된 유로로 마지막 공동까지 재료가 들어가는 시각과 공급 경로가 겔화(gelation)로 막히는 시각을 비교한다.[1–4]
- **확립·실험 범위** 전력 모듈용 한 재료에서는 겔 경화도 0.278, 175 °C 등온 환산시간 약 34 s가 보고됐다. 같은 연구가 66%와 80% 부분 충전 시편을 공개해 재료 계수와 충전 검증을 같은 출처에서 추적할 수 있다.[1]
- **논쟁** 등온 겔 시간은 금형 전체의 가용 충전 시간과 다를 수 있다. 예열된 러너의 국소 정체, 충전재 발포와 배기 경로에 따라 같은 총 주입량에서도 전선 형상이 달라진다.[1–4]

## (a) 공정 경계와 측정

**관행·제안** 트랜스퍼 성형(transfer molding)에서 펠릿 예열, 포트, 러너·게이트, 제품 공동(cavity)을 경계 안에 둔다. 주입 시작을 t=0으로 정하고 예열 중 진행된 초기 경화도 α₀를 넘겨받는다. 충전 완료, 겔화, 보압 종료와 탈형 가능 시각은 각각 기록한다.[1,2,4]

| 입력 | 측정 정의와 단위 |
|---|---|
| 온도 이력 | **관행** 금형·포트 설정값, 게이트와 원거리 공동 벽의 열전대, 가능하면 재료 접촉온도 T(t)를 따로 기록한다. 센서 위치와 응답 지연을 보관한다. [3] 도식 2는 슬릿 공동 입구의 유전 센서와 K형 열전대 배치를 제시한다.[3,4] |
| 형상 | **관행·제안** 가공 도면과 실측 단면으로 폭 w, 간격 h, 유로 길이 L [m], 다이·리드프레임 차폐 영역, 배기구 위치를 정한다. 상·하부 간극은 나누고 제품 안의 유효 빈 부피 Vc [m³]에서 삽입물 부피를 제외한다.[1,2,4] |
| 압력과 공급 | **관행·제안** 플런저 힘/단면적은 포트 압력의 근사다. 게이트와 공동 압력 센서로 러너 손실을 확인하고 플런저 위치–시간으로 공급 유량을 구한다. 주입 후 보압을 별도 구간으로 저장한다.[1,4] |
| 경화와 겔 | **확립·방법** 시차주사열량측정(differential scanning calorimetry, DSC)의 누적 반응열/완전 반응열로 경화도를 구한다. 동일 열 이력의 레오미터 시험에서 정한 겔 판정법으로 αg를 대응시킨다. 유전 분석(dielectric analysis, DEA)의 이온 이동성 지표는 별도 교정한다.[1,3] |

## (b) 이산시간 지배식

**관행** 각 재료 요소의 경화도 0≤α≤1은 Kamal–Sourour 식 dα/dt=(k₁+k₂αᵐ)(1−α)ⁿ, kᵢ=Aᵢ exp[−Eᵢ/(RT)]로 전진시킨다. Aᵢ [s⁻¹], Eᵢ [J/mol], R [J/(mol·K)], T [K], m,n은 무차원이다. 시뮬레이터에서는 유입 재료의 체류 이력을 보존하고 겔 도달이 시간 간격 중간이면 그 시점에서 간격을 나눈다.[1,3,4]

**관행** [1]의 Cross–Castro–Macosko 식은 η=η₀(T)·[αg/(αg−α)]^(c₁+c₂α)/[1+(η₀(T)γ̇/τ*)^(1−q)], η₀=η* exp[Eη/(RT)]이다. η,η*,η₀는 [Pa·s], γ̇는 전단률 [s⁻¹], τ*는 [Pa], q,c₁,c₂는 무차원이다. 이 식을 α<αg에서만 쓰고, 겔화된 구간의 유동 전도도는 0으로 둔다.[1]

**관행·유도** 폭에 비해 간격이 좁은 슬릿의 얇은 틈 근사(Hele–Shaw approximation)에서 이미 채워진 길이 ℓ의 유압저항은 ℛ=12ηℓ/(wh³) [Pa·s/m³]이다. 같은 경로의 저항을 더해 Q=Δp/Σℛ [m³/s]를 구한다. 비뉴턴 유체는 γ̇≈6Q/(wh²)로 겉보기 점도를 반복 갱신하는 근사부터 시험한다. 입구에서는 실측한 게이트 저항을 포함해 ℓ=0에서 발산하는 유량을 피한다.[1,2,4]

**관행·설계안** 채워진 부피는 Vₖ₊₁=Vₖ+QΔt, 직선 전선의 이동은 Δx=QΔt/(wh)이다. 병렬 가지에서는 유량 보존과 공통 압력으로 배분하고 남은 공동 체적에서 단계를 끊는다. 속도 제어 주입에서는 공급 유량이 요구하는 압력과 장비 한계를 대조한다. 실제 공급은 둘 중 가능한 범위에 둔다.[1,2,4]

**확립·정의** 충전율은 V채움/Vc이며 분모에 러너 부피를 포함하지 않는다. 단일 경로의 여유 M=t겔−t충전 [s]는 같은 열 이력과 시간 원점에서 계산한다. 분기에서는 국소 겔이 잔여 공동에 통하는 모든 경로를 막았는지 판정한다. 금형 모서리 하나가 먼저 겔화했다고 곧바로 전체 실패로 분류하면 우회 충전을 누락한다.[1,2,4]

## (c) 출판 계수와 운전 범위

| 재료·측정 | 수치와 적용 조건 |
|---|---|
| **확립** Thomas 외의 전력 모듈용 봉지재, 2020년 표 II | m=0.634, n=1.462, E₁=24.346, E₂=76.723 kJ/mol, 총반응열 29,612 J/kg이다. 표 II의 A₁ 약 0.0222 s⁻¹와 A₂ 약 4.738×10⁷ s⁻¹를 같은 세트로 사용한다.[1] |
| **확립** 같은 재료, 표 III·그림 6–7 | 경화도 αg=0.278, c₁=5, c₂=0, q=0.2796, τ*=8.294 Pa, Eη=277.754 kJ/mol, η*≈2.683×10⁻³⁰ Pa·s이다. 판–판 유변 시험은 80·90·100·110 °C에서 진행됐다. 그림 7의 175 °C 점도 곡선은 모델 응답이므로 같은 온도에서의 독립 실측값으로 재사용하지 않는다.[1] |
| **확립** 별도 고유리전이온도 봉지재, Franieck 외 2021년 | DSC 적합 표 2는 E₁/E₂=67.91/67.34 kJ/mol, m/n=1.09/1.06이다. 165–185 °C 등온 DEA 표 3은 69.34/69.12 kJ/mol, 1.07/0.74이다. 두 추정법의 차이는 같은 재료에서 관측법이 달라질 때의 민감도이며 [1]과 혼합할 계수 범위가 아니다.[3] |

**논쟁·한계** 큰 삽입물 뒤의 공기 포획, 벽면의 국소 경화, 발포, 두꺼운 공동의 두께 방향 온도차가 있을 때 일차원 평균 점도 하나로 유동을 재현하기 어렵다. 나선 유동(spiral flow) 시험 ASTM D3123-25는 저압 열경화성 재료를 비교할 기준 시험이다. 여기서 얻은 길이를 제품 공동의 겔 시간으로 바로 환산하지 않는다.[1,2,4,5]

## (d) 부분 충전 시편과 열 데이터

- **확립** [1] 그림 9는 플런저 공급 프로파일, 그림 10은 66%·80%에서 멈춘 쇼트숏(short shot) 시편과 계산 결과다. 저자는 보압이 없는 부분 충전 시편이 발포한 영역을 따로 표시했다. 그림 6은 계산된 등온 경화 곡선이며 표 II·III에서 계수까지 추적 가능하다.[1]
- **확립** [2] 그림 3–5는 Hitachi CEL-9200-XU, 공동 약 22.22×10.16×1.00 mm, 벽 175 °C, 이송 시간 10.2 s에서 1/3·2/3·9/10 샷의 전선을 비교한다. 그림 6은 공기 포획 위치다. 샷 분율은 정지시킨 주입량의 분율로 기록하고 가변 속도에서 곧바로 같은 시간 분율로 변환하지 않는다.[2]
- **확립** [3] 표 1과 그림 3은 DSC의 시료·반응열 자료와 실험/적합 곡선이다. 시료 질량 20.2±0.6 mg, 20–220 °C, 승온 2·5·10·15·20 °C/min, 각 3회 반복이다. 시료 질량 산포는 온도 센서나 유동 전선의 계측 불확도와 다르다.[3]
- **찾지 못함** 같은 샷의 원시 압력·수지 온도·플런저 시계열, 좌표 보정된 전선 마스크와 겔 시각 교정불확도를 함께 제공하는 표. [4] 그림 3처럼 보압 없이 정지시킨 시편은 발포와 정지 이후 유동 때문에 연속 주입 순간의 완전한 기준 영상이 되기 어렵다.[1–4]

## (e) 보류 검증 설계

**관행·제안** [1]의 형상과 재료를 대상으로 그림 9의 공급 이력, 실측 초기 온도·경화도, 금형 175 °C를 입력으로 둔다. 66% 샷은 형상·입구 손실 점검에 쓰고 80% 정지 샷은 별도 로트에서 보류한다. 독립 DSC·유변 시험만으로 재료 계수를 동결하고 80% 시점의 전선, 마지막 도달 시각과 최종 미충전 여부를 예측한다. 부분 샷만으로 마지막 도달 시각을 검증할 수 없어 완전 충전 대응 샷의 원거리 센서도 사용한다.[1,3,4]

**관행·제안** 좌표 정합 후 관측 전선에서 예측 전선까지 거리의 95백분위 [mm]를 양방향으로 구해 큰 쪽을 보고한다. 충전 완료 시간 절대오차 [s]와 미충전 판정도 별도로 낸다. 금형 최협부 치수와 공정의 가용 시간 여유에서 각각 허용오차를 배정하고, 사진 위치 교정·발포 경계 판독·센서 응답 지연을 평가한 뒤 결과 공개 전에 고정한다. 재료 계수가 다른 문헌의 34 s와 10.2 s를 빼서 검증 여유로 쓰지 않는다.[1–4,6]

## 출처

[1] T. Thomas 외 · Ferrites in Transfer-Molded Power SiPs: Challenges in Packaging · 2020 · https://jmep.scholasticahq.com/api/v1/articles/40191-ferrites-in-transfer-molded-power-sips-challenges-in-packaging.pdf

[2] H.-L. Lee 외 · Computer-Aided Design of a TSOP II LOC Package Using Taguchi’s Parameter Design Method to Optimize Mold-Flow Balance · 2003 · https://nckur.lib.ncku.edu.tw/bitstream/987654321/90693/2/3010203301018.pdf

[3] E. Franieck 외 · Cure Kinetics Modeling of a High Glass Transition Temperature Epoxy Molding Compound (EMC) Based on Inline Dielectric Analysis · 2021 · https://www.mdpi.com/2073-4360/13/11/1734

[4] C. Kocher 외 · Simulation and Validation of Transfer Molding Process of Large-scale Power Semiconductor Module · 2025 · https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf

[5] ASTM International · D3123-25, Standard Test Method for Spiral Flow of Low-Pressure Thermosetting Molding Compounds · 2025 · https://store.astm.org/d3123-25.html

[6] JCGM / BIPM · JCGM 100 및 JCGM 106, 측정불확도와 적합성 판정 지침 목록 · 2008·2012 · https://www.bipm.org/en/committees/jc/jcgm/publications

## 우리 경우의 권고

| 권고 | 근거 출처 번호와 URL |
|---|---|
| DSC·유변 자료로 같은 재료의 경화·점도 계수를 정한다. | [출처 1](https://jmep.scholasticahq.com/api/v1/articles/40191-ferrites-in-transfer-molded-power-sips-challenges-in-packaging.pdf), [출처 3](https://www.mdpi.com/2073-4360/13/11/1734) |
| 러너·공동의 열 이력과 마지막까지 열린 경로를 추적한다. | [출처 1](https://jmep.scholasticahq.com/api/v1/articles/40191-ferrites-in-transfer-molded-power-sips-challenges-in-packaging.pdf), [출처 2](https://nckur.lib.ncku.edu.tw/bitstream/987654321/90693/2/3010203301018.pdf), [출처 4](https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf) |
| 부분 샷 전선과 완전 충전 시각을 독립적으로 검증한다. | [출처 1](https://jmep.scholasticahq.com/api/v1/articles/40191-ferrites-in-transfer-molded-power-sips-challenges-in-packaging.pdf), [출처 2](https://nckur.lib.ncku.edu.tw/bitstream/987654321/90693/2/3010203301018.pdf), [출처 4](https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf), [출처 6](https://www.bipm.org/en/committees/jc/jcgm/publications) |
