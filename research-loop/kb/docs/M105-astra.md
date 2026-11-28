---
id: M105-astra
question_id: M105
domain: manufacturing-processes
source: astra
title: 전지 권취 장력과 층 정렬 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CELL_WINDING 행의 공정 모델·실측 연결 한계
---
# M105 · 전지 권취 장력과 층 정렬 오차
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:53:28 KST
- 질문 문서: queue/M105-web-winding.md

## 요약

**관행·제안** 권취 반경, 자유 구간의 탄성 신장, 롤과 웹의 견인 한계, 가장자리의 이송 지연을 별도 상태로 둔다. 장력 이력만으로 양극과 음극의 층별 정렬 오차를 식별하기 어렵다. [1][2][3][4]  
**확립·자료 범위** 전극의 입력 가장자리 실측과 일반 권취기의 장력 실측은 공개되어 있다. 완성 권취체의 단층촬영으로 내부·외부 층의 돌출량 차이도 확인할 수 있다. [2][3][7]

## (a) 경계, 단위와 계측

**관행·제안** 마지막 구동·가이드 구간부터 코어에 웹(web)이 닿는 권입점까지를 잡는다. 배치의 시작은 빈 코어 반경 R₀와 초기 장력이 정해진 때, 끝은 감속·정지 후 마지막 층이 안착한 때다. 전극과 분리막 각각의 경로, 댄서 롤(dancer roll) 이동, 닙(nip) 접촉 여부를 기록한다. [1][2]

| 채널 | 관행·제안하는 계측 |
|---|---|
| 속도·반경 | 축 엔코더로 각속도 ω(rad/s), 별도 계량 롤로 웹 선속도 v(m/s), 거리계 또는 실측 외경으로 R(m)를 얻는다. 미끄럼을 검사할 때는 같은 ωR로 v를 대체하지 않는다. [1][2][4] |
| 토크·장력 | 권취축 토크 τ(N·m)는 토크 센서 또는 전류–토크 보정으로, 장력 F(N)은 감김각이 알려진 계측 롤의 로드셀로 측정한다. 폭 w(m)당 장력 F/w(N/m), 단면당 응력 F/(wh)(Pa)을 구별하며 h는 장력 계산에 쓰는 단면 두께다. [1][2] |
| 정렬 | 같은 가로 좌표계에서 두 가장자리를 읽어 폭 w와 중심 y를 산출한다. 양극·음극 센서에서 권입점까지의 경로 길이와 엔코더 길이 표식을 남겨 같은 층·둘레의 위치를 비교한다. [3][7] |

## (b) 반경 증가, 장력, 미끄럼, 측면 정렬

**확립·원형 권취의 기하** 두께 hₑ(m)가 일정하고 공극·압축을 이 유효 두께에 포함하면 R²ₖ₊₁=R²ₖ+hₑΔℓ/π이다. Δℓ은 실제 감긴 길이(m)이며, 여러 겹을 한꺼번에 감을 때 hₑ는 한 바퀴에 쌓이는 두께다. 원형·무미끄럼이면 v=ωR이다. 편평한 심이나 편심이 크면 순간 유효반경을 축각의 함수로 둔다. [1][2]

**확립·저속 근사** 정상 권취에서는 τ≈FR+τ손실이므로 같은 축 토크를 유지하면 반경 증가와 함께 장력이 줄어든다. 가감속 구간에는 관성 토크를 분리한다. 각 틱에서 반경을 고정하는 국소 근사라면 τ≈J(R)Δω/Δt+FR+τ손실이고 J는 kg·m²이다. 반경이 빨리 변하면 유입 웹의 각운동량을 포함한 원 모델의 회전 수지를 사용한다. [1][2]

**관행·제안** 길이 L(m)의 팽팽한 단일 탄성 구간에서 F=EAε이다(E는 유효 탄성률 Pa, A는 m²). 짧은 시간 동안 변동을 볼 때 유입 변형률과 이송항을 무시할 수 있으면 ΔF≈(EA/L)(v출−v입)Δt이다. 장시간 같은 속도로 이송할 때는 유입 장력이 이동해 나가는 항을 포함한 구간 수지 또는 실측 응답을 쓴다. 느슨해지거나 댄서 위치가 달라지면 고정 L 근사가 깨진다. [1][2]

**확립·이상화** 닙 없는 원통의 캡스턴(capstan) 한계는 F큰/F작은≤exp(μθ)이다. 두 장력 모두 양수이며 θ는 접촉각(rad), μ는 해당 접촉의 유효 마찰계수다. 초과하면 무미끄럼 운동 구속을 해제하며 이 식 하나로 미끄럼 속도까지 정할 수는 없다. 공기 유입으로 속도에 따라 견인이 달라진 종이 웹 실험도 있다. [4][5]

**관행·제안** 센서–권입점 거리 Lᵧ에 대해 ∫v dt=Lᵧ가 되는 지연을 적용한 입력 가장자리와 가이드 응답으로 y를 예측한다. 같은 층에서 음극 양쪽 돌출량은 중심의 양의 방향을 오른쪽으로 잡으면 o왼=(w음−w양)/2−(y음−y양), o오=(w음−w양)/2+(y음−y양)이다. 작은 쪽을 품질값(mm)으로 저장한다. 가이드 직후 위치와 완성 층의 위치 차이는 별도 관측량이다. [3][7]

## (c) 계수와 운전 범위

**확립·재료별 사례** Chen의 권취 시제품은 평균 폭 72 mm, 두께 0.20 mm, 탄성률 3.79 GPa인 전극을 사용했다(2025년, §2 실험). Husseini 등의 음극 적층 모델 표 1은 탄성률 40 GPa, 단면 23.76 mm², 목표 12 N 및 12 mm/s를 썼다(2024년). 두 값은 재료·공정이 다른 사례이므로 통합한 탄성률 허용범위로 쓸 수 없다. [1][3]

**관행·표준의 범위** ISO 8295:1995는 플라스틱 필름의 정지·미끄럼 마찰 시험법이다. **찾지 못함** 해당 전극 코팅–권취 롤 및 전극–분리막 접촉의 속도·압력별 μ 범위. 해당 롤로 접촉각과 두 장력을 재고 미끄럼 개시점에서 μ=ln(F큰/F작은)/θ를 구해 적용 구간을 제한한다. [4][5][6]

## (d) 공개 이력과 불확도

| 공개 자료 | 실측량과 한계 |
|---|---|
| 확립·장력 | Kim 등 그림 11의 0.1 m/s 시험은 목표 장력을 48 N에서 20 s 동안 28 N으로 낮춘 뒤 10 s 유지하고 38 N으로 올렸다. 추종 오차 약 ±0.3 N은 제어 성능이다. 그림 10의 최종 반경 실측은 78.37 mm다(2022년). [2] |
| 확립·가장자리 | Husseini 등 그림 6은 적외선 센서로 읽은 제어 전 입력 가장자리 변위다. 같은 연구의 가이드 출력은 모델 결과이므로 동시에 실측한 권취 층 위치로 간주하지 않는다. [3] |
| 확립·완성품 | Rigaku 사례 ‘Verification of Winding Misalignment…’ 그림 2에서 X선 단층촬영(CT)으로 음극 돌출량을 확인한다. [7] |
| 자료 공백 | **찾지 못함** 한 전지 권취 사이클의 장력·양극/음극 가장자리 공통 시각 원시표, 완성품의 층 번호 대응표, 그리고 각 센서의 교정 불확도(N, mm)를 함께 제공하는 자료. [1][2][3][7] |

## (e) 보류 검증

**관행·제안** 초기 반경과 재료 로트가 알려진 코일 하나를 통째로 보류한다. 장력·가이드 설정, 속도·토크 명령, 제어 전 가장자리, 초기 장력·폭을 입력으로 재생한다. 시간별 예측 장력은 로드셀과, 양쪽 돌출량은 권입 후 센서나 동일 층 CT와 대조한다. 가이드 입력을 다시 정답으로 쓰지 않는다. [1][2][3][7]

**관행·제안** 장력 평균절대오차(N), 가감속 피크 오차(N), 최종 R 오차(mm), 층별 최소 돌출량 오차(mm)와 규격 미달을 놓친 층 수를 낸다. 결과를 열기 전 재료 허용 장력 창과 도면의 양측 최소 돌출 규격에서 남는 예측 오차 예산을 각각 고정한다. 측정 불확도와 길이–층 매칭 오차를 뺀 여유가 없으면 해당 판정을 보류한다. [1][2][3][7]

## 출처

[1] H. Chen · Modeling and Control of Roll-to-roll Winding Machine in Li-ion Battery Manufacturing · 2025 · <https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1>

[2] J. Kim 외 · Experimental Validation of High Precision Web Handling for a Two-Actuator-Based Roll-to-Roll System · 2022 · <https://www.mdpi.com/1424-8220/22/8/2917>

[3] K. Husseini 외 · Model-Based Exploration of Web Guiding Behavior for a Novel Battery Cell Stacking Process · 2024 온라인 · <https://publikationen.bibliothek.kit.edu/1000176836/155847193>

[4] T. J. Walker · Web Lines: Walker on Web Handling · 2003~2014 글 모음 · <https://www.webhandling.com/wp-content/uploads/TJWA-WOW8-Web-Lines-2003-2014.pdf>

[5] M. Sasaki 외 · Traction Force Between Rotating Rolls and Moving Web Considering the Effect of Air-entrainment · 2006 · <https://www.jstage.jst.go.jp/article/kikaic1979/72/718/72_718_1943/_article/-char/en>

[6] ISO · ISO 8295, Plastics — Film and sheeting — Determination of the coefficients of friction · 1995 · <https://committee.iso.org/standard/20760.html?browse=tc>

[7] Rigaku · Battery Application eBook, Verification of Winding Misalignment and Anode Overhang Analysis · 발행 연도 확인 못 함 · <https://resources.rigaku.com/hubfs/2024%20Rigaku%20Global%20Site/Resource%20Hub/Knowledge%20Library/Brochures/Rigaku%20Battery%20Application%20eBook.pdf?hsLang=en>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 실제 웹 속도와 권취축 속도를 독립적으로 측정한다. | [1](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1) · [2](https://www.mdpi.com/1424-8220/22/8/2917) · [4](https://www.webhandling.com/wp-content/uploads/TJWA-WOW8-Web-Lines-2003-2014.pdf) |
| 센서 지연을 보정하고 층별 양쪽 돌출량을 검증한다. | [3](https://publikationen.bibliothek.kit.edu/1000176836/155847193) · [7](https://resources.rigaku.com/hubfs/2024%20Rigaku%20Global%20Site/Resource%20Hub/Knowledge%20Library/Brochures/Rigaku%20Battery%20Application%20eBook.pdf?hsLang=en) |
| 정지 마찰과 운전 중 견인 한계를 별도로 식별한다. | [4](https://www.webhandling.com/wp-content/uploads/TJWA-WOW8-Web-Lines-2003-2014.pdf) · [5](https://www.jstage.jst.go.jp/article/kikaic1979/72/718/72_718_1943/_article/-char/en) · [6](https://committee.iso.org/standard/20760.html?browse=tc) |
