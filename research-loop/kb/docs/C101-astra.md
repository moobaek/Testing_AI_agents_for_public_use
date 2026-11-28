---
id: C101-astra
question_id: C101
domain: environment-energy
source: astra
title: 압축기 부하·무부하 사이클의 비에너지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AIR_COMPRESSOR 행의 공정 모델·실측 연결 한계
---
# C101 · 압축기 부하·무부하 사이클의 비에너지

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:27 KST
- 질문 문서: queue/C101-compressed-air.md

## 요약

관행 · 고정속도 부하·무부하(load/unload) 압축기는 실측 전부하·무부하 패키지 전력과 각 상태 점유시간으로 전력을 적산한다. 수요와 생산 유량 사이에는 수신 탱크 재고를 둔다. [1–3]
확립 · 같은 100 psig에서 두 기종의 무부하/전부하 전력비는 0.265와 0.316이다. 현장 유량 이력에 이 비율 하나만 곱해서 전력 절감량을 확정할 수 없다. [2–5]

## (a) 분모가 되는 공기와 계측 경계

확립 · 자유공기 토출량(free-air delivery, FAD)은 패키지 출구에서 공급한 공기를 지정 흡입 조건의 체적으로 표현한다. [2,3]의 ACFM은 흡입 조건의 ft³/min이다. 배관 내부 실제 체적, 유량계의 표준상태 체적, 제조사 흡입상태 체적의 기준 온도·절대압·습도를 기록해야 한다. [1–3]

관행 · 같은 시간축으로 흡입 절대압·온도·습도, 토출 게이지압, 탱크 압력, 패키지 유효전력(kW), 패키지 출구 유량, 사용점 유량을 모은다. 압력비에는 절대압을 쓴다. 마른 공기의 이상기체 근사에서 Qref=Qline(pabs,line/pref)(Tref/Tline)이며 온도는 K, 두 압력은 같은 단위다. 수분의 응축이나 기준 습도가 다르면 건공기 질량으로 환산한 뒤 같은 기준으로 맞춘다. [1–3]

관행 · 분모를 패키지 출구로 정하면 발생 비에너지, 수요처 계량기로 정하면 전달 비에너지(specific energy consumption, SEC)다. 후자에서는 누설·퍼지·저장량 변화가 두 체적의 차이를 만든다. 전력계가 압축기만 보거나 건조기·냉각기까지 보는지 태그로 남긴다. [1,4,5]

## (b) 부분 부하와 무부하 전력을 계산하는 식

관행 · 틱 길이를 Δt(h), 부하·무부하·정지 상태 점유분율을 fL,fU,fO, 그 합을 1로 둔다. 틱 평균전력은 P̄=fL PL+fU PU+fO PO(kW), 발생 체적은 Vgen=60Δt fL QL(m³, QL은 m³/min)이다. 무부하 토출을 0으로 보는 고정속도기의 근사이며 정지 부대전력이 확인되면 PO에 넣는다. [1–4]

관행 · 운전 중 정지 없이 충분히 긴 구간에서 저장량 변화가 작으면 부하율 x=Q̄gen/QL≈fL, P̄/PL≈r+(1−r)x, r=PU/PL이다. 총량의 비 SEC=Σ(P̄Δt)/ΣVdel(kWh/기준 m³)를 쓴다. 무수요 구간 전력은 분자에 포함하고 기간 전체 전달량이 0이면 SEC를 미정의로 남긴다. [1–4]

관행 · 탱크의 등가 자유공기 재고 S(m³)는 Sₖ₊₁=Sₖ+Vgen−Vdel−Vloss로 갱신한다. 일정 탱크 온도에서 S는 절대압에 비례한다. 하한 압력에서 부하, 상한에서 무부하로 전환하고 중간 압력에서는 직전 상태를 유지한다. 짧은 사이클이면 감압(blowdown) 중 전력이 정상 무부하 값까지 떨어지기 전에 재부하될 수 있어 상태 전환 직후의 전력을 따로 측정한다. [1–3]

## (c) 기종별 계수와 적용 한계

| 2023 CAGI 양식, 100 psig 정격점 | 전부하 FAD | 전부하 / 영유량 전력 | 유도한 r | 정격 비동력 |
|---|---:|---:|---:|---:|
| 확립 · GA18-100 [2] | 128 ACFM | 24.9 / 6.6 kW | 0.265 | 19.5 kW/(100 cfm) [2] |
| 확립 · GA7-100 [3] | 45.8 ACFM | 9.8 / 3.1 kW | 0.316 | 21.5 kW/(100 cfm) [3] |

관행 · 손계산 점검 예로 GA18을 1 h 중 절반 부하·절반 정상 무부하로 두면 평균 15.75 kW, 생산 3,840 ft³(흡입상태), 비에너지 약 0.145 kWh/m³다. 누설과 저장량 차가 0이고 감압 과도가 짧다는 가정에서만 발생량과 전달량이 같다. [1,2]

확립 · 두 점의 범위 0.265–0.316은 두 공랭 모델 사양으로 계산한 무차원 비다. 정격에서 두 양식의 최대 전유량 운전압은 107 psig이며 이는 검증된 모든 압력의 전력 지도라는 뜻이 아니다. 다른 연구의 CAER는 실전력/모터 명목 기계출력으로 분모가 달라 r과 직접 비교할 수 없다. [2–4]

관행 · 가변속, 흡입 조절, 다중기 순차제어, 급격한 탱크 충방전, 다른 설정압에서는 각 기종의 전력–유량–압력 지도를 따로 둔다. DOE 그림 2.5는 저장용량이 부하·무부하 곡선에 미치는 효과를 보여주므로 두 끝점의 직선은 정상 운전 근사로 제한한다. [1–4]

## (d) 공개 지도·수요 이력과 불확도

확립 · [2,3]의 1쪽 항목 3·4·10·11·12에는 정격 유량·압력, 영유량·정격 전력, 비동력이 있다. 하단 ISO 1217 Annex C 허용차 표는 사양 검증용이며 현장 계측기 교정성적서와 역할이 다르다. [1] 그림 2.5는 사이클 저장량 효과, [4]는 계측된 고정·가변속 기기의 부하·압력비별 전력을 제공한다. [1–4]

확립 · 단일 생산 설비의 누설 정비 전·후 연구는 각각 7일간 2 s 간격의 유량·압력을 수집했다. [5] §2.7은 유량계 범위 20–2,000 L/min, 표시 사양 ±3% 풀스케일(±60 L/min)을 제시한다. 공정 변화의 신뢰구간과 표시 정확도는 다른 양이다. 원자료 위치는 논문 ‘Data Availability Statement’의 Zenodo DOI 10.5281/zenodo.22255804이며 상대시각을 쓴다. [5]

확립 · 해당 연구는 압축실 SEC를 측정하지 않았다. 이 수요 이력과 시간 동기화된 패키지 전력 원표·전력계 확장불확도는 찾지 못함(not found). 따라서 수요 재생의 입력으로 쓰되 같은 설비의 절전량 검증에는 독립 전력 이력이 필요하다. [5]

## (e) 보류 교대조와 사전 허용오차

관행 · 독립 시험안은 기종·설정압·탱크가 같은 라인에서 한 교대조 전체를 보류한다. 초기 압력, 수요계 유량, 누설·퍼지 경계, 흡입 상태와 제어 설정을 입력으로 준다. 보류 교대의 패키지 전력과 상태 접점은 예측 후 비교용으로 잠근다. 정상 부하뿐 아니라 무수요 운전과 짧은 반복 사이클을 포함한다. [1–5]

관행 · 비교량은 누적 전력량 차 Epred−Emeter(kWh), 전달 비에너지 차(kWh/기준 m³), 탱크 압력 오차(kPa)다. 전력량·체적 계측의 독립 표준불확도 uE,uV가 있으면 uSEC≈SEC√[(uE/E)²+(uV/V)²]로 전파한다. 상관된 환산 오차는 공분산을 포함하고 제조사 최대 허용차를 표준편차로 대입하지 않는다. [1–3,5]

관행 · 보류값을 열기 전 교정 자료·훈련 교대 반복 산포·필요한 절감 구분폭을 이용해 허용대와 최소 전달량을 기록한다. 압력대는 맞지만 짧은 주기에서만 kWh가 지속 과소예측되면 감압 과도상태를 추가한다. 사용점 이력만 있는 [5]에 대해 해당 전력 오차의 실측값은 찾지 못함(not found). [1,4,5]

## 출처

[1] 미국 DOE·Compressed Air Challenge · Improving Compressed Air System Performance: A Sourcebook for Industry · 2003 · <https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/compressed_air_sourcebook.pdf>

[2] Atlas Copco · GA18-100 Rotary Compressor: Fixed Speed, CAGI 양식 · 2023 · <https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga15-30/GA18-100%20-%20100%20psi%20-%20Air%20Cooled.pdf>

[3] Atlas Copco · GA7-100 CAGI Data Sheet · 2023 · <https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-100%20CAGI%20Data%20Sheet.pdf>

[4] Hummel, Radgen, Ülker, Schelle · Findings from Measurements of the Electric Power Demand of Air Compressors · 2021 · <https://www.mdpi.com/1996-1073/14/24/8395>

[5] Titova, Kosturkov · LEADI: Operating-Mode-Aware Machine Condition Monitoring for Leak-Related Energy Anomalies · 2026 · <https://www.mdpi.com/2075-1702/14/9/1063>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 고정속도기는 기종별 부하·무부하 전력점과 탱크 상태로 계산한다. | [1](https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/compressed_air_sourcebook.pdf) · [2](https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga15-30/GA18-100%20-%20100%20psi%20-%20Air%20Cooled.pdf) · [3](https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-100%20CAGI%20Data%20Sheet.pdf) |
| 사용점 유량과 압축실 전력을 같은 시간축과 경계에서 검증한다. | [1](https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/compressed_air_sourcebook.pdf) · [4](https://www.mdpi.com/1996-1073/14/24/8395) · [5](https://www.mdpi.com/2075-1702/14/9/1063) |
| 계측 정확도와 수요의 일별 변동을 따로 낸다. | [2](https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga15-30/GA18-100%20-%20100%20psi%20-%20Air%20Cooled.pdf) · [3](https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-100%20CAGI%20Data%20Sheet.pdf) · [5](https://www.mdpi.com/2075-1702/14/9/1063) |
