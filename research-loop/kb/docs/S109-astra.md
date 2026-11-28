---
id: S109-astra
question_id: S109
domain: semiconductor-processes
source: astra
title: 이온 주입의 누적 선량과 깊이 분포
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ION_IMPLANT 행의 공정 모델·실측 연결 한계
---
# S109 · 이온 주입의 누적 선량과 깊이 분포
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:43 KST
- 질문 문서: queue/S109-implant-depth.md

## 요약

- **확립** — 빔 전하 적분으로 입사 면선량(fluence)을 구하고, 독립된 잔류 선량과 깊이 모멘트로 고체 속 도펀트 분포를 평가할 수 있다. [1–3]
- **관행** — 비정질 또는 채널링이 약한 재료의 1차 근사에는 에너지별 평균 깊이와 표준편차를 쓰는 가우스 분포가 적합하다. 결정 방향으로 깊이 들어간 꼬리에는 별도 검증이 필요하다. [2,3]
- **확립·재계산** — NIST 표 1의 20–320 nm 구간에서 구한 평균 깊이는 170.7 nm, 표준편차는 50.0 nm다. 문헌이 보고한 최고 농도 깊이는 188 nm다. [1]

## (a) 경계와 계측

**관행·제안** — 공정의 끝을 열처리 전으로 둔다. 질량분석 자석과 분리 슬릿의 선택 이온(m/z), 전하수 z, 실제 가속 전위차, 주입각과 결정 방향을 기록한다. 단일 가속단에서는 에너지 증가가 zeΔV(J), 또는 zΔV(eV)이다. 다단 가속기에서는 각 단의 전하 상태와 에너지 변화를 합산한다. 다중 전하 이온의 전하 교환 때문에 Oosterhoff 실험은 가속관 뒤에 추가 분리기를 사용했다. [2,3]

**확립·계측** — 패러데이 컵(Faraday cup)으로 2차 전자 이탈을 억제한 빔 전류 I(t)(A)를 재고, 주사 궤적·시편 투영·빔이 시편 밖에 있던 시간을 기록한다. 균일하게 조사한 실제 면적 A(cm²)에 도달한 전류를 I_hit라 하면 ΔΦ입사=∫I_hit dt/(zeA)(ions/cm²)이다. 원형 웨이퍼보다 큰 직사각형을 주사한 경우 총빔 전하 전체를 웨이퍼 면적으로 나누면 선량을 과대평가한다. [3]

**관행·제안** — 면적이 일정하지 않은 주사는 픽셀별 전하를 픽셀 실면적으로 나눈다. 화합물 이온은 입자당 도펀트 원자 수를 곱하고, 표면에서 반사·손실된 분율을 제외한 잔류 선량만 깊이 분포에 적산한다. 입사 전류 적분과 표면 아래 잔류량은 독립 출력으로 남긴다. [1–3]

## (b) 평균 깊이·분산과 이산 주입

**확립·정의** — 초기 배경을 뺀 농도를 C(x)(atoms/cm³), 표면 수직 깊이를 x(cm)라 놓는다. Φᵣ=∫₀∞Cdx, 투영 비정(projected range) Rₚ=∫xCdx/Φᵣ, 산포(range straggle) σₚ²=∫(x−Rₚ)²Cdx/Φᵣ이다. 두 모멘트의 단위는 각각 길이와 길이 제곱이다. 기울여 주입한 시편은 빔 방향 거리와 표면 수직 깊이를 구분한다. [1–3]

**관행·근사** — 벌크 가우스 커널 G=exp[−(x−µ)²/(2s²)]/(√(2π)s)로 두고 스텝마다 ΔC=ΔΦᵣG를 더한다. 표면 바깥 가우스 면적이 무시될 때 µ≈Rₚ, s≈σₚ다. 표면에 가까우면 x≥0 구간 적분으로 G를 재정규화하고 절단 후 모멘트가 목표치와 맞는지도 검산한다. 깊이 격자에는 중심점 농도 대신 각 셀에 들어오는 커널 면적을 나눠 담으면 격자 간격을 바꿔도 총 선량이 보존된다. [1–3]

**관행·한계** — 결정 채널링(channeling)은 격자 방향과 정렬된 경로로 일부 이온이 더 깊게 들어가는 현상이다. 비대칭 꼬리·별도 봉우리가 보이면 에너지별 비대칭 피어슨(Pearson IV) 분포 또는 결정 방향별 실측 커널을 사용하고 꼬리 적분량을 따로 비교한다. 기울기만 줘도 채널링이 모두 사라진다는 가정은 실험과 맞지 않는다. [2,3]

## (c) 측정된 모멘트와 유효 범위

| 확립·측정 사례 | B의 Rₚ / σₚ (µm) | P의 Rₚ / σₚ (µm) |
|---|---:|---:|
| 100 keV | 0.311 / 0.099 [2] | 0.137 / 0.057 [2] |
| 200 keV | 0.594 / 0.131 [2] | 0.248 / 0.087 [2] |
| 400 keV | 0.879 / 0.141 [2] | 0.475 / 0.142 [2] |

**확립·조건** — 위 값은 1988년 연구 표 1의 이차이온질량분석(secondary ion mass spectrometry, SIMS) 열이다. (100) 단결정 Si를 7° 기울이고 약 27° 회전했으며, SIMS·핵반응 분석 시편의 대표 주입량은 2×10¹⁴와 10¹⁵ ions/cm²였다. 정전용량–전압(capacitance–voltage) 열은 활성화 열처리와 전기적 추출을 포함하므로 주입 직후 화학 농도 보정에 혼용하지 않는다. [2]

**관행·적용 한계** — 종·재료·주입각·기존 손상이 일치하는 구간에서만 측정 모멘트를 보간한다. 특히 위 단결정 표의 최저 에너지 아래로 외삽해 50 keV 비정질화 시편의 독립 예측값으로 사용하는 것은 정당화되지 않는다. 기하만으로 정해지는 보편적인 ‘채널링 제거 각도’는 **찾지 못함**. [1–3]

## (d) 독립 잔류 선량과 공개 깊이표

**확립** — NIST SRM 2137은 Si 이온으로 표면을 무질서화한 뒤 ¹⁰B를 명목 50 keV, 1×10¹⁵ atoms/cm²로 주입했다. 중성자 깊이분석(neutron depth profiling)이 인증한 잔류 선량은 (1.018±0.035)×10¹⁵ atoms/cm²다. 인증 범위는 물질 간 편차까지 포함한 95% 포함·95% 신뢰 허용구간이며, 각 깊이의 SIMS 농도는 비인증 참고값이다. [1]

**확립·재계산** — 그림 1은 두 웨이퍼에서 얻은 여덟 프로파일, 표 1은 보간·평균한 수치다. 좌우 열 쌍을 하나의 깊이축으로 정렬하고 20–320 nm의 61개 지점에서 C, xC, x²C를 사다리꼴 적분하면 부분 선량 1.0134×10¹⁵ atoms/cm², 구간 평균 170.7 nm, 산포 50.0 nm다. 이들은 같은 구간에서 코드를 점검할 참고량이며 최고 농도 위치와 평균을 구분하게 해 준다. [1]

**관행·불확도** — NIST는 표면 15 nm 이내의 과도효과와 10¹⁶ atoms/cm³ 아래의 배경을 경고한다. 깊이점별 기기 확장불확도와 원래의 빔 전류 시간열은 **찾지 못함**. 표의 면적을 다시 인증 선량에 강제로 맞춘 뒤 선량이 일치했다고 판정하면 독립성이 사라진다. [1]

## (e) 보류 검증

**관행·제안** — Oosterhoff 표에서 P 300 keV를 제외한 뒤, 같은 장비·방향의 200·400 keV 두 점만으로 직선 보간을 고정한다. 보류점의 사전 모델값은 Rₚ=361.5 nm, σₚ=114.5 nm다. 동일 조건의 새 300 keV 시편을 추가 보류하고, 전류·시간은 새 실행에서 기록해 픽셀 선량도 독립 검증한다. 에너지·회전·총 선량만 알려진 문헌 사례에서는 시간별 빔 안정성까지 평가할 수 없다. [2,3]

**관행·제안** — 평가 지표는 평균 깊이와 산포의 절대 오차(nm), 잔류 선량의 상대 오차(%), 사전 지정 깊이 너머의 꼬리 선량(atoms/cm²)이다. 보류 결과 공개 전 제품 해상도·교정판 반복성으로 양별 허용치와 포함 구간을 정한다. NIST의 선량 허용구간을 깊이 오차로 전용하지 않고, 깊이 교정이 누락된 자료에는 모멘트 잔차만 보고한다. [1,2,4]

## 출처

[1] NIST · SRM 2137, Boron Implant in Silicon Standard for Calibration of Concentration in a Depth Profile · 2010년 증명서 · <https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf>
[2] S. Oosterhoff · Range distributions of 0.1–1.5 MeV B and P in Si · 1988 · <https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf>
[3] City University of Hong Kong · Ion Implantation, Chapter 9 · 연도 확인 못 함 · <https://www.cityu.edu.hk/phy/appkchu/AP6120/9.PDF>
[4] NIST · Expanded uncertainty and coverage factor · 연도 확인 못 함 · <https://physics.nist.gov/cuu/Uncertainty/coverage.html>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 입사 전하·실제 조사 면적에서 선량을 구하고 잔류량을 별도 비교한다. | [1](https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf), [3](https://www.cityu.edu.hk/phy/appkchu/AP6120/9.PDF) |
| 재료·방향별 모멘트로 커널을 보정하고 깊은 꼬리를 따로 평가한다. | [2](https://ris.utwente.nl/ws/portalfiles/portal/6880431/Oosterhoff88distributions.pdf), [3](https://www.cityu.edu.hk/phy/appkchu/AP6120/9.PDF) |
| SRM 표는 정해진 깊이 구간에서 적분하고 선량 인증 범위를 명시한다. | [1](https://tsapps.nist.gov/srmext/certificates/archives/2137.pdf), [4](https://physics.nist.gov/cuu/Uncertainty/coverage.html) |
