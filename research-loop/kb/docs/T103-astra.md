---
id: T103-astra
question_id: T103
domain: quality-metrology-maintenance
source: astra
title: 접촉식 길이 검사의 측정력과 변형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LENGTH_CONTACT_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T103 · 접촉식 길이 검사의 측정력과 변형

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:24 KST
- 질문 문서: queue/T103-contact-length.md

## 요약

[관행·제안] 기준 블록과 시편을 번갈아 읽는 비교측정(comparative gauging)을 모델 경계로 삼는다. 각 판독에는 온도에 따른 길이 변화와 접촉점의 탄성 압축을 반영하고, 같은 조건의 반복 산포는 별도로 측정한다. [1–4]
[확립] 같은 측정력에서도 강과 초경의 압입량이 달라 영점을 맞춘 뒤에도 재료 간 편향이 남는다. 양쪽에 측정자가 있는 비교기는 위·아래 접촉의 힘을 각각 써야 한다. [1]

## (a) 무엇을 입력하고 어떻게 재는가

| 입력 | 정의와 확인 방법 |
|---|---|
| 길이 기준 | [관행] 무하중 기준 온도 20 °C에서의 중앙 길이 L₂₀를 목표로 정하고, 같은 공칭 치수의 간섭계 교정 기준 블록과 비교한다. 기준물 인증값·불확도·접촉면과 시편 ID를 함께 보관한다. [1,4] |
| 팁과 힘 | [관행·제안] 선단의 실제 접촉 부위를 확대 관찰하고 구면 반지름 R(m)을 교정 형상 또는 프로파일로 확인한다. 접촉 위치에서 위·아래 힘 F(N)을 개별 측정한다. 선단 직경을 반지름으로 입력하지 않도록 성적서의 치수 종류도 남긴다. [1–3] |
| 재료 | [관행·제안] 팁과 시편 각각의 영률(Young’s modulus) E(Pa), 푸아송비(Poisson ratio) ν(무차원), 열팽창계수 α(K⁻¹)를 재질·열처리와 연결한다. 값이 불확실하면 기지 치수의 동종 및 이종 재료 블록으로 힘 변화에 대한 판독 차를 직접 확인한다. [1–3,5] |
| 온도·시간 | [관행] 블록 표면 온도 T(°C)를 각각 기록한다. 시간 순서, 접근·안착·판독 시점과 기준 재판독을 보존해야 장비 영점 이동과 제품 변화의 원인을 구분할 수 있다. [1,4] |

## (b) 접촉 변형과 반복성

[확립] 구면–평면의 헤르츠 접촉(Hertz contact)에서 1/E*=(1−νₚ²)/Eₚ+(1−νₛ²)/Eₛ, 접촉 반지름 a=(3FR/4E*)^(1/3), 두 물체의 총 접근량 δ=a²/R이다. p,s는 팁과 시편을 뜻한다. SI 입력이면 a와 δ는 m이며, 평균 평면을 기준으로 두 물체가 다가간 양이므로 팁과 시편에 δ를 각각 부과하지 않는다. [2,3]

[관행·제안] 실제 길이가 커지면 판독도 커지는 부호를 정하고 j번째 블록의 원판독을 yⱼ=L₂₀,ⱼ[1+αⱼ(Tⱼ−20 °C)]−Σδⱼ+z(t)+εⱼ로 생성한다. 합은 측정 루프에 포함된 접촉, z는 영점, ε는 안착 후의 평균 0인 반복 잔차다. 비교기는 y시편−y기준을 관측한다. 온도가 같아도 α가 다르면 열항의 차가 남고, 두 블록을 같은 힘으로 눌러도 E*가 다르면 압축 차가 남는다. [1–4]

[관행·제안] 기준 A와 시편 B를 등시간격 A–B–B–A로 읽을 때 Δ=(y₂+y₃−y₁−y₄)/2는 B−A를 추정하며 선형 영점 이동을 소거한다. 반복성은 같은 조건의 차이값 표준편차로 추정하고, 날짜 간 점검 블록 산포를 따로 보관한다. 접촉 변형의 계수 오차는 반복 측정 내내 공유된다. [1,4,5]

## (c) 계수와 유효 범위

[확립] NIST 핸드북 표 3.4는 지름 6 mm 다이아몬드 구면과 평면의 **계산 예**를 제시한다. 힘을 0.25→0.50→0.75 N으로 바꿀 때 접촉 하나당 δ(µm)는 강 0.07→0.11→0.14, 텅스텐카바이드 0.04→0.06→0.08, 용융 실리카 0.13→0.21→0.28이다. δ가 F^(2/3)에 비례하므로 이 범위 전체에 일정한 µm/N 기울기를 둘 근거가 없다. [1,2]

[확립] 같은 핸드북은 공칭 길이 100 mm 미만 강 블록 대부분의 α가 (11.5±0.5)×10⁻⁶ K⁻¹ 안에 있다고 기술한다. 개별 강종과 긴 블록에는 자체 값을 쓴다. 표 4.3의 25 mm 미만 NIST 공정에서 접촉 변형 보정의 표준불확도 기여는 0.002 µm다. 변형 자체보다 작은 값이며 해당 비교계 조건에 한정된다. [1]

[확립·한계] 접촉 모델은 평활하고 균질한 선형 탄성체, 무시할 수 있는 마찰을 가정한다. 표면 마감이 나쁘거나 작은 접촉면에 높은 힘을 가해 탄성 한계를 넘으면 계산 보정을 적용할 수 없다. [관행] 실제 선단의 마모·형상과 재료 물성 때문에 계산치로 충분한지는 장비별로 확인하며, NIST는 별도 블록 세트를 이용하는 현장 교정도 보고했다. [2,3,5]

## (d) 공개 반복 자료와 불확도

| 위치 | 무엇을 비교할 수 있는가 |
|---|---|
| [확립] 핸드북 표 4.1 | 비교측정의 단기/장기 표준편차가 2.50–10 mm 그룹에서 5/5 nm, 60–100 mm 그룹에서 8/18 nm였다. 여러 회차의 점검 기록을 집계한 반복성 자료다. [1] |
| [확립] 핸드북 표 4.3 | 25 mm 미만에서 길이 L을 m로 넣을 때 반복성 표준불확도는 (0.004+0.12L) µm, 기준 블록 항은 (0.012+0.08L) µm이다. 이는 전체 확장불확도와 다른 개별 예산 항목이다. [1] |
| [확립] 핸드북 식 (5.6a–c) | 50 mm 텅스텐카바이드와 강 기준 블록의 판독 예는 1.25, 1.06 µm이며 온도·압축 보정 후 길이는 50.00084 mm다. 식과 부호를 검산할 수 있다. 표 3.4와 예제의 팁 치수 표기는 각각 직경과 반지름이므로 섞지 않는다. [1] |

[관행·자료 한계] 위 표 4.1의 **모든 개별 판독값과 각 행의 힘·온도·인증서가 결합된 원표**는 찾지 못함. 공개 집계는 반복 산포 검산에, 식 (5.6)은 한 번의 계산 검산에 사용한다. [1,4]

## (e) 보류 검증

[관행·제안] 힘 보정은 한 블록 세트로 추정하고, 다른 일련번호의 간섭계 교정 강·초경 블록 쌍과 다른 날의 전체 회차를 보류한다. 고정 위치에서 A–B–B–A를 수행하며 각 접촉의 시각, 실측 F, R, 두 온도, 안착 시간과 재료를 넣는다. 예측량은 비교기의 원차 Δ(µm)와 보정 후 L₂₀(mm)이고 독립 기준과의 잔차는 µm로 낸다. [1–5]

[관행·제안] 허용 편향 E는 생산 길이 공차에서 이 측정 단계에 배정한 값으로 정하고 보류값을 열기 전 문서화한다. 각 재료·힘에서 |평균 잔차|+U잔차≤E를 검사하고, 반복 산포는 사전에 정한 독립 상한과 비교한다. U잔차에 인증 길이·열·힘·재료 및 반복 평균을 포함하되 동일 기준에서 생기는 공분산을 유지한다. [1,4,6]

## 출처

1. T. Doiron, J. Beers · The Gauge Block Handbook, NIST Monograph 180 · 1995 · <https://emtoolbox.nist.gov/Publications/NISTMonograph180.pdf>
2. M. J. Puttock, E. G. Thwaite · Elastic Compression of Spheres and Cylinders at Point and Line Contact · 1969 · <https://emtoolbox.nist.gov/Publications/NationalStandardsLaboratoryTechnicalPaperNo25.pdf>
3. J. A. Stone, J. H. Zimmerman / NIST · Engineering Metrology Toolbox, Elastic Compression Documentation · 발행연도 확인 못 함 · <https://emtoolbox.nist.gov/elastic/Documentation.asp>
4. NIST/SEMATECH · e-Handbook of Statistical Methods §2.3.4.2, Drift-elimination designs for gauge blocks · 페이지 발행연도 확인 못 함 · <https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc342.htm>
5. T. D. Doiron, E. S. Stanfield, D. S. Everett · Deformation of Gauge Blocks · 2002 · <https://www.nist.gov/publications/deformation-gauge-blocks>
6. JCGM · JCGM 100 및 106 · 2008, 2012 · <https://www.bipm.org/en/committees/jc/jcgm/publications>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 접촉점별 압축과 두 블록의 온도 효과를 비교값에 전파한다. | [1](https://emtoolbox.nist.gov/Publications/NISTMonograph180.pdf), [2](https://emtoolbox.nist.gov/Publications/NationalStandardsLaboratoryTechnicalPaperNo25.pdf), [3](https://emtoolbox.nist.gov/elastic/Documentation.asp) |
| 마모된 팁은 독립 기준 블록으로 확인하고 재료·날짜별 보류 오차를 평가한다. | [1](https://emtoolbox.nist.gov/Publications/NISTMonograph180.pdf), [4](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc342.htm), [5](https://www.nist.gov/publications/deformation-gauge-blocks), [6](https://www.bipm.org/en/committees/jc/jcgm/publications) |
