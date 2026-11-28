---
id: M117-astra
question_id: M117
domain: manufacturing-processes
source: astra
title: 정량 충전의 차단 지연과 충전량 분산
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LIQUID_FILLING 행의 공정 모델·실측 연결 한계
---
# M117 · 정량 충전의 차단 지연과 충전량 분산
- 조사: gpt-6.2-astra(high) · 2026-11-28 12:01:42 KST
- 질문 문서: queue/M117-fill-shutoff.md

## 요약

- **확립**. 차단 명령 시각의 용기 내 실제 순질량과, 차단 후 용기에 도달하는 질량을 더하면 안정 후 충전량이 된다. 낙하 중인 액체와 저울의 진동 때문에 명령 순간의 표시값만으로 두 항을 나눌 수 없다. [1][2]
- **관행·제안**. 동일 유체·노즐·유량에서는 평균 잔류량을 선행 차단 보정값으로 쓰고, 공급 수두나 느린 충전 유량이 바뀌면 유량과 유효 차단시간의 곱으로 바꾼다. [1][2][3]

## (a) 충전 경계와 계측

**관행**. 한 건은 빈 용기 영점부터 마지막 방울이 들어가고 저울이 안정한 시각까지다. 같은 시계에 개방·차단 명령, 밸브 출구 압력 또는 실제 움직임, 노즐 유량, 용기 저울값을 기록한다. 질량 m(kg)은 안정 총질량−해당 용기 빈 질량, 체적유량 Q(m³/s)를 사용할 때 밀도 ρ(kg/m³)는 같은 온도 시료의 질량/교정 체적이다. [1][3][4]

**관행·분리 측정안**. 차단 전의 정상 질량유량 q₀(kg/s)는 일정 시간 받은 순질량/시간으로 구한다. 명령에서 출구 유량 감소 시작까지가 순지연 t_d(s), 그 뒤 유량이 줄어드는 구간이 폐쇄 과도다. 노즐 하류에 남은 배출량은 차단 시점에 수집 용기를 바꾸어 따로 계량하되 공중에 이미 있던 양이 어느 용기에 들어갔는지 기록한다. 전기 명령·출구 압력·최종 방울은 서로 다른 사건이다. [1][2][3][5]

## (b) 일정 보정과 과도유량 모델

**확립**. 용기 경계에서 실제 도달 유량을 q_arr(t)라 하면 `m_final = m(t_c)+∫[t_c,t_end] q_arr(t)dt`이다. t_c는 명령 시각, t_end는 낙하·배액이 끝난 시각이다. 이산시간에서는 도달한 구간 질량 q_arr,k Δt_k를 더하고 구간 중간에 차단되면 그 시각에서 적분 구간을 나눈다. [1][2][3]

**관행·기준모델**. 반복시험에서 b=평균(m_final−m_read,c)를 g/충전으로 구하고 표시값이 `목표−b`에 닿으면 닫는다. b에는 낙하, 계기 필터 지연과 동적 계량 오차까지 섞인다. 유량 또는 제품별로 b가 이동하는지는 보정에 사용하지 않은 조건에서 확인한다. [1][2]

**관행·축소식**. 출구 단면을 기준으로, 차단 전 유량이 q₀, 명령 뒤 t_d 동안 일정하고 다음 t_r s 동안 직선으로 0까지 감소한다고 가정하면 `Δm = m_air + q₀(t_d+t_r/2) + m_drain`이다. m_air는 명령 순간 노즐과 용기 사이 질량, m_drain은 모델링한 출구 유량에 포함되지 않은 별도 하류 배액(kg)이다. 같은 물방울을 두 번 더하지 않으려면 유량 단면과 배액 수집 경계를 명시한다. 실측 꼬리 유량이 있으면 이 근사 대신 그대로 적분한다. [1][2][3]

**확립·분산 산출**. 같은 설정으로 n회 충전한 순질량 m_i에서 평균 m̄, 표본분산 s²=Σ(m_i−m̄)²/(n−1), 평균 편향 m̄−m_target을 계산한다. 질량을 g로 썼다면 분산은 g², 표준편차와 편향은 g다. q₀와 차단시간이 동시에 흔들리는 시험에서는 각 회차의 짝을 유지해 Δm을 예측해야 두 값의 공변동이 보존된다. OIML R 61-1은 자동 중량식 충전기의 계량 요구사항을 찾는 기준이다. [3][4]

## (c) 사용 가능한 계수와 적용 한계

| 분류 | 수치·조건 | 모델에 넣을 때 |
|---|---|---|
| 관행·제조사 시험 | Bürkert Type 0330 표준형(2026)은 AC 폐쇄 8–15 ms, DC 10–20 ms를 제시한다. 시험은 약 20 °C, 87 psi에서 출구 압력이 초기값의 100%에서 10%로 감소하는 시간이다. [5] | 이를 실제 충전 노즐의 마지막 방울 시각이나 t_d 단독 값으로 대입하지 않는다. [1][5] |
| 관행·산업 기기 사례 | 2020년 자동 충전기 실험 그림 6(a)는 개방 1.35 s, 폐쇄 3.35 s에서 공압 스풀 충격과 저울 진동을 관찰했다. [1] | 차단 직후 저울 미분값을 실제 유량으로 쓰면 진동이 잔류량으로 반영될 수 있다. [1] |
| 관행·재식별 범위 | 공급 압력·유체 점도·노즐을 바꾸면 같은 개방시간에도 투여 질량이 달라진다는 실험이 있다. [3] | 수두 변화, 기포, 거품, 흡입복귀·역류, 마지막 방울이 다음 용기로 넘어가는 조건에서는 상수 보정을 다시 식별한다. [1][2][3] |

**찾지 못함** — 서로 다른 충전 노즐·점도·수두에서 그대로 쓸 수 있는 보편 배액 질량 또는 액체 유량 감쇠시간 범위. 밸브 제조사의 압력응답과 액체 질량유량 응답은 별도 관측으로 둔다. [1][3][5]

## (d) 여러 투여 설정에서의 공개 반복 계량

**확립·실측**. Sahay 등(2013)은 개방시간을 바꾸며 각 조건에서 100회 펄스를 한 번의 투여량으로 묶고, 각 조건을 10회 반복했다. 그림 7은 여러 액체의 개방시간별 누적 질량, 그림 8은 개방시간별 상대 표준편차(RSD=100s/m̄, %)다. 개방시간 30 ms 초과 영역에서 RSD가 평탄해졌고, 연구진은 해당 장치의 투여량 RSD가 대체로 1% 미만이라고 보고했다. [3]

**관행·해석**. 이 자료의 설정축은 밸브 개방시간이며 관측 단위는 펄스 100회의 합이다. 그림 7–8에서 1회 차단의 g 단위 잔류 분산을 분리할 수 없다. 계량 모듈 WXSS205DU의 동적 취득 간격은 250 ms다. **찾지 못함** — 이 다중 설정 자료의 교정 확장불확도와 회차별 최종 원시 질량표, 같은 형식의 산업용 단일 병 다중 목표중량 시험에서 차단 명령과 잔류유량을 연결한 원자료. [1][3]

## (e) 보류한 설정에서의 판정

**관행·검증안**. 같은 물·노즐·용기에서 보정용으로 낮은 목표와 높은 목표의 반복 충전을 사용한다. 중간의 다른 목표 순질량과 수두가 내려가는 한 연속 배치를 보류한다. 각 회차의 지령, 차단 직전 유량, 압력·온도, 빈 용기 질량은 입력한다. 안정 최종 순질량은 기준 저울로 별도 기록하고, 상수형과 과도형 모두 동일 입력에 적용한다. [1][2][3]

**관행·채점안**. 최종량 평균 편향(g), 회차별 절대오차 평균(g), 예측·관측 표준편차 차이(g)를 보고한다. 검증 전에 상품 충전 허용폭에서 평균 편향 한계 T_b와 산포 한계 T_s를 정하고, 기준 저울 교정·반복성으로 판정 여유를 정한다. 평균은 |편향|+U_b≤T_b, 산포는 추정 표준편차의 사전 지정 신뢰상한≤T_s로 판정한다. 작은 평균 오차가 큰 충전 간 산포를 가리지 않게 두 조건을 모두 요구한다. [3][4][6]

## 출처

[1] Electronics · Experimental and Model-Based Study of the Vibrations in the Load Cell Response of Automatic Weight Fillers · 2020 · https://www.mdpi.com/2079-9292/9/6/995
[2] 일본 특허 JP3520644B2 · Control device for gravimetric filling equipment · 2004 · https://patents.google.com/patent/JP3520644B2/en
[3] A. Sahay 등 · Automated Drop-on-Demand System with Real-Time Gravimetric Control for Precise Dosage Formulation · 2013 · https://journals.sagepub.com/doi/10.1177/2211068211433398
[4] OIML · R 61-1, Automatic gravimetric filling instruments — Metrological and technical requirements · 2017 · https://www.oiml.org/en/publications/recommendations/61/2017/1/
[5] Bürkert · Type 0330 data sheet, Standard US en version H · 2026 · https://www.burkert.com/en/Media/plm/DTS/DS/ds0330-standard-us-en.pdf?id=DTS0000000000000001000598012ENB
[6] S. Phillips·M. Krystek · Assessment of Conformity, Decision Rules and Risk Analysis · 2014 · https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 동일 조건의 기준으로 일정 보정을 저장하고 유량 변화 시 과도 적분과 비교한다. | [1](https://www.mdpi.com/2079-9292/9/6/995) · [2](https://patents.google.com/patent/JP3520644B2/en) · [3](https://journals.sagepub.com/doi/10.1177/2211068211433398) |
| 출구 압력응답, 공중 액체, 잔류 배액의 측정 경계를 기록한다. | [1](https://www.mdpi.com/2079-9292/9/6/995) · [5](https://www.burkert.com/en/Media/plm/DTS/DS/ds0330-standard-us-en.pdf?id=DTS0000000000000001000598012ENB) |
| 미사용 배치의 편향과 산포를 별도로 판정한다. | [3](https://journals.sagepub.com/doi/10.1177/2211068211433398) · [4](https://www.oiml.org/en/publications/recommendations/61/2017/1/) · [6](https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis) |
