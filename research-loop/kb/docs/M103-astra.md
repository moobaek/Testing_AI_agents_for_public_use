---
id: M103-astra
question_id: M103
domain: manufacturing-processes
source: astra
title: 구동계 탑재의 정렬 오차와 조립 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_POWERTRAIN_FIT 행의 공정 모델·실측 연결 한계
---
# M103 · 구동계 탑재의 정렬 오차와 조립 시간
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:49:48 KST
- 질문 문서: queue/M103-powertrain-fit.md

## 요약

**관행·제안** 접근, 정렬 탐색, 접촉 삽입, 안착, 복구를 서로 다른 시간 상태로 둔다. 실제 엔진·변속기 결합에서는 작업자가 축을 돌려 맞추기도 하므로 위치 오차만으로 시간을 정할 수 없다. [1][2]  
**확립** 공개 핀 삽입 시험에서는 같은 위치 명령이라도 간극과 좌표 등록 방법에 따라 성공률이 달라졌다. 이 자료로 위치 판정은 검증할 수 있지만 차량 조립시간을 초 단위로 보정하려면 현장 이력이 필요하다. [3][4]

## (a) 공정 경계와 계측

**관행·제안** 지그에 고정한 엔진에 변속기가 접근 기준면을 통과할 때부터 규정 깊이·면 접촉이 확인될 때까지를 한 시도로 한다. 실패 시 후퇴와 재정렬 시간은 포함하되 최종 볼트 체결은 다음 공정으로 기록한다. 실제 파일럿에서도 손 유도 결합과 후속 체결은 다른 작업이다. [1]

| 측정 | 관행·제안하는 기준 |
|---|---|
| 치수와 기준계 | 같은 온도 조건에서 핀 외경 Dₚ, 구멍 내경 Dₕ(mm), 두 기준축의 위치·기울기, 지그 재장착 전후 편차를 기록한다. 반경 간극 c=(Dₕ−Dₚ)/2(mm)에 도면의 직경 간극을 그대로 넣지 않는다. [3][4][5] |
| 반복성(repeatability) | 같은 하중·접근 방향·속도로 재접근해 공구끝의 횡위치 평균 편향(mm)과 반복 산포(mm)를 나누고, 지그를 다시 물린 반복은 별도 집단으로 보존한다. 평균 위치가 잘못되어도 산포는 작을 수 있다. [3][4][6] |
| 접촉 사건 | 축깊이(mm), 횡위치(mm), 자세(rad), 힘(N), 모멘트(N·m), 명령·실제 시각(s), 성공·중단 사유를 공통 시계에 남긴다. 무부하 영점 및 실제 탑재 중력에 의한 오프셋도 기록한다. [1][2][3] |

## (b) 공차 누적과 순응 삽입

**확립·선형화** 한 횡방향에서 e=b+Σaᵢxᵢ로 놓는다. b는 기준계 편향(mm), xᵢ는 공차 사슬의 편차, aᵢ는 변위 환산 감도다. 각 |xᵢ|≤tᵢ이면 최악 편차는 |b|+Σ|aᵢ|tᵢ이다. 통계적 산포는 σₑ²=aᵀΣa이며 Σ는 편차의 공분산 행렬이다. 독립이면 대각항만 남지만 도면 한계 tᵢ를 그대로 표준편차로 대입할 수는 없다. ISO 286-1의 끼워맞춤 등급은 선형 치수 체계이고, NIST 불확도 전파식은 공분산을 포함한다. [5][6]

**관행·제안** 직선 원통의 좁은 간극과 작은 기울기에서 깊이 z(mm)의 횡편차를 e(z)=e₀+zθ로 근사한다(e₀는 평면 벡터 mm, θ는 횡방향 기울기 벡터 rad). 입구에서 목표 깊이까지 max‖e(z)‖≤c이면 비접촉 통과 후보로 분기한다. 모따기, 테이퍼, 이빨 위상, 여러 가이드의 동시 접촉은 별도 형상 조건이다. [1][2][5]

**관행·제안** 접촉 뒤에는 보정 변위 Δx=C·F로 두고 횡강성 k=1/C(N/mm), 미끄럼 마찰의 크기 |Fₜ|=μFₙ(μ 무차원)을 사용한다. 정지 접촉에서는 |Fₜ|≤μFₙ이다. 방향 간 결합과 회전이 크면 힘·모멘트에 대한 순응 행렬을 사용한다. 두 점 접촉에서 걸림(jamming)이나 쐐기 고착(wedging)이 생기면 축방향 전진을 멈추고 복구 상태로 전이한다. 선형 스프링만으로 안착 시간을 결정하지 않는다. [2]

**관행·제안** 틱 Δt(s)마다 자유 전진은 Δz=vΔt(v는 mm/s), 탐색·걸림 중 전진량은 관측한 탐색 정책으로 결정한다. 총시간은 접근 시간+탐색 틱 수×Δt+전진·후퇴 시간+안착 확인 시간이다. 축 회전과 손 유도를 쓰는 작업에는 위상 정렬·작업자 조치 이력을 추가한다. [1][2]

## (c) 공개 조건과 적용 한계

**확립·특정 실험** NIST 실험 2의 평단 핀 외경은 12.675 mm였으며 직경 간극은 0.076~0.101 mm, 실험 3은 0.025~0.050 mm였다(2021년 논문 표 1). 고정 각도 첫 실행에서 좌표 보정 전후의 실패율은 실험 2가 15%→1%, 실험 3이 37%→10%였다. 분모는 해당 조건에서 시도한 표적이며 이 수치가 양산 차량의 결합확률은 아니다. [4]

**확립·경계 사례** 별도 터보차저 모사 시험의 로봇 위치 반복성 사양은 ±60 µm였다. 직경 간극 97 µm에서 구멍 탐색은 학습했지만 끝까지 삽입하지 못했고, 33 µm에서는 탐색도 실패했다(2020년). 탐색 성공과 완전 안착은 따로 채점할 필요가 있다. [7]

**찾지 못함** 해당 엔진·변속기 파일럿에서 함께 식별한 μ, 횡강성(N/mm), 재정렬 1회 시간(s)의 공개 범위. 해당 조합은 접촉 방향별 소변위 하중 실험과 작업 기록으로 추정한다. [1][2]

## (d) 힘과 성공률의 공개 근거

| 자료 | 직접 볼 수 있는 값 | 해석 한계 |
|---|---|---|
| 확립·NIST | 데이터 페이지 Data의 Exp-2_Runs1-7.xlsx 등에 위치·자세가 있고 Fail_Locations.xlsx에 표적별 0(통과)·1(실패)이 있다. 완전 삽입과 공구끝 힘 17 N 미만을 동시에 요구한 80구멍 시험이다. [3][4] | 17 N은 판정 임계값이며 실제 각 시도의 최대 힘과 다르다. [3] |
| 확립·힘 곡선 | Whitney의 강의 자료 ‘Insertion Force History’에 깊이(mm)에 대한 축력(N)이 그려져 있고 접촉 상태의 변화를 함께 설명한다. [2] | **찾지 못함** 동일 엔진·변속기 시도별 힘 원시표, 성공·실패 및 힘 센서의 교정 불확도(N)를 연결한 공개 자료. [1][2][3] |

## (e) 보류 검증

**관행·제안** NIST 실험 2에서 마지막 실행 전체를 보류하고, 앞 실행에서 좌표 보정 종류·표적별 위치 편차와 성공의 관계를 정한다. 보류 실행에서는 입력 파일의 명령 좌표·핀·간극·자세만 투입하고, 이후 결과표와 비교한다. 성공률 오차는 퍼센트포인트, 잘못 통과시킨 표적은 개수/시도 수로 집계한다. [3][4]

**관행·제안** 시간 검증은 차종·지그 재장착 회차 하나를 통째로 보류해 접근 자세·속도·회전 명령 이력을 재생한다. 출력은 안착까지의 시간(s/대), 시간초과율, 최대 축력(N)이며 실패품도 시간초과 사건으로 센다. 결과 열람 전에 허용 시간 오차를 공정의 잔여 택트 여유(s/대), 힘 오차를 승인된 부품 하중 여유(N) 이내로 정하고 위치·힘·시각 계측의 불확도보다 판정 폭이 작은 경우 판정을 유보한다. [1][2][4][6]

## 출처

[1] A. Ibarguren 외 · Human-Centric Robotic Solution for Motor and Gearbox Assembly · 2025 · <https://www.mdpi.com/2218-6581/14/5/56>

[2] D. E. Whitney · Rigid Part Mating · MIT 2.875, 2004 강의 · <https://ocw.mit.edu/courses/2-875-mechanical-assembly-and-its-role-in-product-development-fall-2004/6abbc6934125042e12e9d153f87f9278_cls3_rgd_prt_mn4.pdf>

[3] NIST · Peg-in-Hole Data · 2018 · <https://www.nist.gov/el/intelligent-systems-division-73500/peg-hole-data>

[4] G. S. Cheok 외 · Improving Automated Insertion Task in Robotics by Reducing Registration Error · 2021 · <https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925450>

[5] ISO · ISO 286-1, Basis of tolerances, deviations and fits · 2010 · <https://committee.iso.org/standard/45975.html>

[6] NIST · Technical Note 1297, Appendix A, Law of Propagation of Uncertainty · 1994판 · <https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty>

[7] F. Aschersleben 외 · Reinforcement learning for robotic assembly of fuel cell turbocharger parts with tight tolerances · 2020 · <https://link.springer.com/article/10.1007/s11740-020-00968-7>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 도면 간극, 재장착 편향, 반복 산포를 따로 보정한다. | [3](https://www.nist.gov/el/intelligent-systems-division-73500/peg-hole-data) · [4](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925450) · [5](https://committee.iso.org/standard/45975.html) · [6](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty) |
| 탐색과 삽입을 따로 판정하고 고착 뒤 복구 시간을 기록한다. | [1](https://www.mdpi.com/2218-6581/14/5/56) · [2](https://ocw.mit.edu/courses/2-875-mechanical-assembly-and-its-role-in-product-development-fall-2004/6abbc6934125042e12e9d153f87f9278_cls3_rgd_prt_mn4.pdf) · [7](https://link.springer.com/article/10.1007/s11740-020-00968-7) |
| 핀 데이터로 성공 판정을 시험하고 시간은 구동계 자체에서 검증한다. | [1](https://www.mdpi.com/2218-6581/14/5/56) · [3](https://www.nist.gov/el/intelligent-systems-division-73500/peg-hole-data) · [4](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925450) |
