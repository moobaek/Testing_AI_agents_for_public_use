---
id: S117-astra
question_id: S117
domain: semiconductor-processes
source: astra
title: 패키지 개별 분리의 절단 손실과 박리
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_SINGULATION 행의 공정 모델·실측 연결 한계
---
# S117 · 패키지 개별 분리의 절단 손실과 박리

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:45 KST
- 질문 문서: queue/S117-package-singulation.md

## 요약

관행·모델 제안 — 이송 한 구간마다 절단 위치와 폭을 갱신하고, 제품 가장자리에서 허용 치수 침범과 계면 박리(delamination)를 별개 사건으로 누적한다. 최종 손실은 두 사건의 합집합에 든 고유 제품 수로 센다. [1–4]  
확립·관측 — 에폭시 몰딩재(epoxy molding compound, EMC)와 구리의 계면 파괴 저항은 도금과 열 이력에 따라 달랐다. 절단 후 측면 영상의 자동 불합격에는 정상품도 포함됐다. [2–4]

## (a) 투입 어레이에서 개별 제품까지

| 관행·제안 측정 | 기록 방법과 단위 |
|---|---|
| 경계 | 경화가 끝난 어레이의 절단 전 지도에서 시작해 마지막 직교 절단 후 세척·검사한 개체에서 끝낸다. 선행 박리를 음향 현미경(acoustic microscope)의 같은 깊이 영상으로 표시해 새 손상과 구별한다. [1,4,5] |
| 절단 폭(kerf)과 편심 | 동일 절단선의 시작·중앙·끝에서 교정 눈금으로 상면 폭과 연마 단면의 상·하단 폭(µm)을 읽는다. 설계 중심선에 대한 실제 중심 변위도 부호를 붙여 남긴다. 블레이드 공칭 두께를 실측 폭으로 간주하면 측면 마모를 놓친다. [1,2] |
| 지지·이송 | 테이프 또는 진공 지그의 종류, 지지 경계와 절단선 사이 거리(mm), 흡착 차압(kPa), 블레이드 식별자·누적 거리(m)를 기록한다. 실제 위치 차/시간 차로 이송 속도(mm/s)를 구해 정속부와 진입부를 구분한다. 이는 제조사 지지 방식에 맞춘 계측 제안이다. [1] |
| 적층과 산출물 | 단면에서 EMC·구리·도금의 순서와 두께(µm), 절단 경로가 금속을 지나는 구간을 표시한다. 모서리 깨짐 길이, 계면 박리 길이(µm), 측면 금속 돌기 및 완성 치수는 개체 ID와 네 변의 방향에 연결한다. [1–4] |

## (b) 치수 손실과 계면 파괴의 계산

관행·기하 모델 — 시간 간격 Δt(s) 동안 절단 위치는 xₖ₊₁=xₖ+vₖΔt(mm)다. 대칭 절단 폭 w와 설계 절단 여유 폭 s, 중심 오차 e를 모두 µm로 쓰면 양쪽 중 작은 잔여 여유는 m=(s−w)/2−|e|다. m<0이면 해당 쪽 설계 경계를 침범한다. 비대칭 단면은 실측 좌·우 끝으로 각각 비교한다. 이 식은 치수 규격을 위치·폭으로 환산한 제안이다. [1,2]

확립·파괴역학 — 계면 균열 면적 A(m²)가 증가할 때 가용 에너지 방출률은 G=−∂Π/∂A(J/m²)이고 Π는 주어진 경계조건에서의 총 퍼텐셜 에너지(J)다. 혼합 모드(mode mixity) ψ와 환경에 맞춘 임계값 Gc(ψ)에서 전파 개시를 평가한다. Lakhera 등은 기존 균열 끝의 힘과 변위로 G를 계산하고 별도 4점 굽힘(four-point bending) 시편에서 Gc를 측정했다. [2,3]

관행·축약 — 지지·적층·초기 균열 길이별로 선형 탄성 해석의 단위 하중 응답 H를 미리 구하면 Gₖ=H Fₖ²로 조회할 수 있다. Fₖ는 같은 하중 방향의 실측 절단력(N), H의 단위는 J/(m²·N²)다. 하중 방향이나 접촉 위치가 변하면 표를 다시 만든다. G≥Gc는 전파 개시 지표이므로 제품 폐기에는 별도의 허용 길이 또는 금지 구역 기준을 결합한다. [2,3,5]

관행·수율 — 투입 전 적합하고 추적 가능한 N개 중 새로 규격을 넘은 고유 제품 수를 D라 하면 분리 수율은 1−D/N이다. 한 절단선을 공유하는 두 개체를 각각 판정하되 같은 제품의 다중 손상은 한 번만 센다. 미회수 제품은 별도 집계해 선택 편향을 드러낸다. [1,4]

## (c) 독립 계수와 유효 범위

| 확립·해당 실험에서 관측한 값 | 계산에 쓰는 범위 |
|---|---|
| 2017년 EMC-A/무도금 Cu, 그림 9의 Gc는 초기 78.2, 150 °C에서 504 h 노화 후 61.7, 175 °C에서 504 h 후 49 J/m²였다. [2] | 노화 온도는 시편의 전처리 조건이다. 측정은 노화 후 시행했다. 이를 절단 중 순간 온도에 대한 재료 곡선으로 보간하지 않는다. [2] |
| 같은 논문 그림 11의 다른 EMC에서 초기 무도금 Cu 115, 은도금 Cu 20.4 J/m²였다. 그림 3 시편의 EMC와 금속 두께는 1.524와 0.254 mm, 시험 변위 속도는 0.5 mm/min였다. [2] | 도금·경화·파괴면이 일치하는 경우의 비교 기준이다. 실제 절단의 하중 속도·구속·초기 흠집이 다르면 제품용 Gc와 H를 따로 확인한다. [2,3] |

논쟁·적용 한계 — 생산 시편에서 순수 계면 분리와 EMC 내부 균열이 섞인 파면이 모두 관측됐다. 후자의 임계 하중을 전부 계면 저항으로 배정하면 모델이 예측하는 파괴 경로가 달라진다. 공급사·지지 방식에 공통인 ‘이송 속도→박리 확률’ 계수는 찾지 못함. [1–3]

## (d) 공개 관측의 위치와 빠진 연결

| 공개 위치 | 확인 가능한 관측과 한계 |
|---|---|
| Lakhera 등 그림 3·4·6, 표 II | 톱으로 만든 시편 노치 폭 약 285 µm, 잔존 EMC 약 100 µm의 단면, 전파 사진, 하중–변위 곡선과 전처리 조건이 있다. 완제품 절단 단면과 구별해야 한다. [2] |
| Serapio 등 그림 2·3·9 | 단계 절단한 QFN(quad flat no-lead) 측면과 돌기·금속 번짐 사진이 있다. 그림 9는 검사법별 30개 관측의 오거부율 요약이다. 측면 패드 방식 평균은 표에서 약 0.52%, 본문에서는 0.37%로 서로 다르다. 실제 박리 제품 수 추정에는 쓰지 않는다. [4] |
| 계측 불확도와 개체 원표 | 양산 절단 이력, 절단 전후 정합 단면, 교정된 길이 불확도, 참결함 개수/전체 투입 개수를 동일 어레이에서 연결한 공개 원표는 찾지 못함. 그림의 눈금과 로트 간 산포는 서로 다른 정보다. [2,4,5] |

## (e) 보류 어레이 검증안

관행·사전 설계 — 동일 적층의 다른 어레이 전체와 그 절단 순서를 보류한다. 학습 어레이와 별도 쿠폰으로 H, Gc와 허용 오차를 동결한 뒤, 보류품의 지지 지도·블레이드 누적 거리·실측 위치/힘 이력을 시간순으로 재생한다. 예측 출력은 변별 잔여 여유(µm), 박리 개시 변, 신규 불합격 수(개)다. [1–5]

관행·판정 — 블라인드 단면과 음향 평면 영상에서 치수 오차(µm), 박리 개시의 누락/오경보(변 수), 수율 오차(퍼센트포인트)를 낸다. 허용치는 보류 결과 공개 전에 제품 도면이 허용하는 오차와 로트당 허용 추가 손실로 정한다. 반복 측정 불확도나 어레이 수가 이 차이를 판별하기에 부족하면 판정을 보류한다. 한 어레이 안의 네 변을 독립 반복으로 세지 않는다. [2,4,5]

## 출처

[1] DISCO · QFN Package Processing · 발행연도 확인 못 함 · <https://www.discousa.com/eg/solution/library/dicing/qfn.html>

[2] N. Lakhera 등 · Adhesion Characteristics of Epoxy Molding Compound and Copper Leadframe Interface: Impact of Environmental Reliability Stresses · 2017 · <https://imapsource.org/api/v1/articles/55861-adhesion-characteristics-of-epoxy-molding-compound-and-copper-leadframe-interface-impact-of-environmental-reliability-stresses.pdf>

[3] A. Xiao 등 · Delamination and combined compound cracking of EMC-copper interfaces · 2010 · <https://research.tudelft.nl/en/publications/delamination-and-combined-compound-cracking-of-emc-copper-interfa/>

[4] R. K. L. Serapio 등 · Comparative Study of Two Scanning Techniques in Automatic Side Visual Inspection of Wettable Flank QFN Packages · 제32회 ASEMEP, 발행연도 확인 못 함 · <https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf>

[5] IPC/JEDEC · J-STD-035, Acoustic Microscopy for Non-Hermetic Encapsulated Electronic Components · 1999년판 공개 발췌 · <https://www.ipc.org/TOC/J-STD-035.pdf>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 지지 방식별 실제 절단 폭·힘 이력을 기록한다. | [1](https://www.discousa.com/eg/solution/library/dicing/qfn.html), [2](https://imapsource.org/api/v1/articles/55861-adhesion-characteristics-of-epoxy-molding-compound-and-copper-leadframe-interface-impact-of-environmental-reliability-stresses.pdf) |
| 파괴면과 재료 이력이 일치하는 쿠폰으로 임계를 정한다. | [2](https://imapsource.org/api/v1/articles/55861-adhesion-characteristics-of-epoxy-molding-compound-and-copper-leadframe-interface-impact-of-environmental-reliability-stresses.pdf), [3](https://research.tudelft.nl/en/publications/delamination-and-combined-compound-cracking-of-emc-copper-interfa/) |
| 실제 제품 손실과 검사 오거부를 개체 단위로 대조한다. | [4](https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf), [5](https://www.ipc.org/TOC/J-STD-035.pdf) |
