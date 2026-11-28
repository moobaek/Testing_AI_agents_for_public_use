---
id: S115-astra
question_id: S115
domain: semiconductor-processes
source: astra
title: 와이어 본딩의 접합 강도와 공정창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WIRE_BOND 행의 공정 모델·실측 연결 한계
---
# S115 · 와이어 본딩의 접합 강도와 공정창
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:47:27 KST
- 질문 문서: queue/S115-wire-bond-strength.md

## 요약

- **관행·제안** 열초음파 볼 본딩(thermosonic ball bonding)의 첫 접합에는 계면 마찰 일, 수직력, 온도로 전단력을 예측하고, 과도 변형과 패드 손상은 별도 출력으로 둔다. 완성된 루프의 인장력은 파단 위치와 함께 검증한다.[1–5]
- **확립·실험 범위** 25 µm 금·구리 와이어의 알루미늄 패드 접합에서 초음파계 순응도와 계면 미끄럼 에너지가 독립 신호로 추정됐다. 장비 표시의 초음파 백분율만으로 계면에 전달된 일을 정할 수 없다.[1,2]
- **논쟁** 전단력이 커지는 구간과 패드 손상 위험이 커지는 구간은 겹칠 수 있다. 합격 공정창에는 두 응답에 대한 독립 기준이 필요하다.[1,3,5]

## (a) 공정 경계와 계측

**관행·제안** 입구에 자유공기볼(free-air ball) 지름, 와이어 합금·선경, 패드 금속·두께·하부 구조, 실제 칩 온도와 모세관 공구(capillary) 식별자를 기록한다. 첫 접촉, 충격, 하중 유지와 초음파 인가, 공구 이탈을 나눈다. 루프 인장을 모사할 때는 제2 접합과 루프 형상까지 경계를 연장한다.[1,3–5]

| 입력 | 측정과 해석 |
|---|---|
| 수직력 Fₙ(t) [N] | **관행** 접촉 센서와 교정된 힘 신호로 충격 최고값과 유지 구간을 별도로 구한다. Shah 외 그림 3에서 지령 충격/유지 비와 실측 비가 달랐다.[1] |
| 초음파 | **관행** 주파수 f [Hz], 전류 또는 장비 설정, 무부하 공구 변위와 하중 상태의 전달 관계를 구분한다. 패드 옆 압저항 센서로 접선력, 공구 진동 교정으로 상대 미끄럼을 추정할 수 있다. 편진폭·첨두간 진폭을 기록해야 거리의 두 배 오류를 피한다.[1,2] |
| 체류·재료 | **관행** 실제 초음파 시작–끝 시간 [ms]과 전체 클램프 시간을 구분한다. 패드 재료·두께는 로트 단면, 와이어 지름과 볼 지름은 현미경, 가열 온도는 칩에서 확인한다. [1]에서는 히터 설정 125 °C에 실제 칩 약 110 °C였다.[1,3] |

## (b) 형성 대 손상 모델과 시험 정의

**확립·정의** 계면에서 소산한 미끄럼 일 W=∫|Fₜvₛ|dt [J]는 운동을 방해하는 접선 마찰력 Fₜ [N]과 실제 상대 미끄럼 속도 vₛ [m/s]로 정의한다. 이상적인 정현 운동에서 편진폭 A의 한 주기 왕복 거리는 4A이므로, 대표 마찰력 Fᶠ가 일정한 미끄럼 구간에서 평균 동력은 약 4fAFᶠ [W]이다. 붙어서 움직이는 탄성 구간은 상대 미끄럼 계산에서 제외한다.[2]

**관행·제안** 시뮬레이터 한 단계에서 Wₖ₊₁=Wₖ+PᶠΔt를 누적한다. 단위 접합면적당 일 e=W/Aᵦ [J/m²]를 구할 때 Aᵦ는 관측 가능한 동일 정의의 면적을 사용한다. 예로 원형 투영에 Aᵦ=πd²/4를 쓰면 d가 공구 자국 지름인지 실제 접합 지름인지 먼저 고정한다. 기하 면적과 실제 용착 면적이 다를 때 측정 정의가 바뀌면 계수를 다시 정한다.[1,2]

**관행·제안** 한 금속쌍과 하중·온도 범위에서 형성 분율 후보 g=1−exp(−e/e₀), 예측 전단력 S=τ∞Aᵦg를 시험한다. e₀ [J/m²]와 포화 응력 τ∞ [Pa]는 별도 시간 스윕에서 적합한다. 손상은 여기서 자동 차감하지 않고, 같은 조건의 단면에서 크레이터·패드 박리·과도한 금속 밀림을 판독한 확률 pᴅ=n손상/n검사로 추정한다. 관측이 충분할 때만 고여기 구간의 전단 응답을 별도 측정 곡선으로 확장한다.[1–3]

**확립·시험 정의** 볼 전단(ball shear)은 정해진 높이에서 옆으로 밀어 측정한 파괴 하중 [N]이고, 겉보기 전단응력은 그 힘/지정한 접합면적 [Pa]이다. 루프 인장(wire pull)은 훅에서의 힘 [N]과 파단 부위의 조합이다. 두 다리의 장력이 같고 각 다리가 수평선과 θ를 이루는 대칭 형상에서는 수직 평형으로 F훅=2T sinθ이다. 목·와이어·제2 접합 중 하나가 먼저 끊어지면 훅 하중만으로 첫 계면 접합 강도를 식별할 수 없다.[4,5]

## (c) 측정 계수와 유효 범위

| 재료·시험 조건 | 공개 수치와 해석 |
|---|---|
| **확립** 2010년 Au/Al·Cu/Al, 와이어 25 µm | 저진폭 비미끄럼 구간으로 추정한 초음파 기계 순응도는 금 8.2±0.5 µm/N, 구리 7.7±0.5 µm/N이다. 대표 공정에서 총 미끄럼 일은 각각 48.5, 49.4 µJ였다. 순응도는 장비–공구–와이어 조합 값이다.[2] |
| **확립** 2008년 128 kHz, 표 4 및 그림 5–9 | 유지 시간 25 ms에서 금은 충격/유지 800/266 mN·초음파 24–65%, 경질 구리는 1200/400 mN·40–80%였다. 변환기의 지정 위치에서 1%당 첨두간 26.6 nm였으며 다른 장비의 백분율에 적용할 수 없다. 이 범위에는 미접합 경계와 과도 변형 탐색이 포함된다.[1] |
| **확립** 2013년 0.65 µm Al 패드의 구리 와이어 | 표 3의 초기력·유지력·초음파 조합을 비교했다. 그림 5의 강도와 그림 6의 단면을 함께 봤을 때 저자들은 균일한 잔류 Al과 작은 금속 밀림을 보인 조합을 선택했다.[3] |

**논쟁** 금속쌍, 와이어 열처리, 볼 지름, 패드 적층, 온도 및 공구가 바뀌면 같은 e가 같은 손상률을 뜻하지 않는다. **찾지 못함** 같은 장치에서 파단 위치까지 조건화하여 독립 추정한 e₀·τ∞·손상 개시 에너지의 보편 수치 범위. 위의 48.5·49.4 µJ는 최적화한 공정의 관측 에너지이며 손상 개시값이 아니다.[1–3]

## (d) 공개 인장·전단 자료와 불확도

- **확립** [3] 그림 4에는 인장 시 목 파단(neck break), 전단 시 본드 들뜸(bond lift)이라는 위치 정보가 있다. 그림 5는 하중 프로파일별 전단·인장 결과, 그림 6은 잔류 Al과 밀림이다. 이 논문의 ‘high/low’ 장비 설정은 절대 N·W 값으로 복원할 수 없다.[3]
- **확립** NASA 2023년 보고서 부록 C.3, 표 C.3-4·5는 부품·조건별 인장 파단 분류와 누적 분포, 표 C.3-6·7·8은 전단 파손 정의·코드·강도다. 수령 상태와 환경 노출 뒤 측정이 함께 있어 조건별로 추출해야 한다. 제조 시계열이 없는 부품은 공정계수 적합에 쓸 수 없다.[5]
- **확립** MIL-STD-883-2 방법 2011.10 §2는 파괴 인장 하중 계기의 정확도로 ±5% 또는 ±0.3 gf 중 큰 허용폭을 규정한다. 이는 시험기 요건이다. **찾지 못함** [3] 각 인장·전단 점의 실제 교정성적, 훅 위치·전단 높이를 포함한 측정별 확장불확도.[3–5]

## (e) 보류 검증 설계

**관행·제안** [1]의 Au/Al 구성에서 독립 칩 로트를 보류한다. 128 kHz, 칩 약 110 °C, 충격 800 mN 뒤 유지 266 mN, 초음파 25 ms, 해당 장비의 45%를 미리 지정한 내삽 조건으로 삼고 실제 하중·진폭 이력으로 W를 계산한다. 45%는 이 검증의 선택값이다. 동일 로트의 자매 본드를 무작위로 전단, 루프 인장, 패드 단면 검사에 배정한다.[1–5]

**관행·제안** 검증 전에 전단/인장 하중 오차 [mN], 면적 정규화 전단응력 오차 [MPa], 패드 손상률과 목 파단률 오차 [퍼센트포인트]의 허용폭을 각각 정한다. 하중은 제품 규격 대비 공정 여유와 실제 계기 불확도로, 모드 비율은 허용 불량률과 독립 칩 수로 정한다. 미접합도 발생 건수에 포함해 강한 본드만 남는 선택 편향을 막고, 보류 로트의 결과를 본 뒤에는 기준을 변경하지 않는다.[3–6]

## 출처

[1] A. Shah 외 · In situ ultrasonic force signals during low-temperature thermosonic copper wire bonding · 2008 · https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf

[2] A. Shah 외 · Ultrasonic friction power during thermosonic Au and Cu ball bonding · 2010 · https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf

[3] S. Srikamonsirisak 외 · Parameters Optimization of Copper Wire Bonding on Thin Small Outline Package · 2013 · https://www.jmmm.material.chula.ac.th/index.php/jmmm/article/download/79/46/176

[4] 미국 DLA · MIL-STD-883-2 w/Change 2, Method 2011.10 · 2026 · https://quicksearch.dla.mil/Transient/3FF45370DF074BAD9FFED31220591B57.pdf

[5] NASA Engineering and Safety Center · Assessment of Electrical, Electronic, and Electromechanical (EEE) Parts Copper Wire Bonds for Space Programs · 2023 · https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf

[6] JCGM / BIPM · JCGM 100 및 JCGM 106, 측정불확도와 적합성 판정 지침 목록 · 2008·2012 · https://www.bipm.org/en/committees/jc/jcgm/publications

## 우리 경우의 권고

| 권고 | 근거 출처 번호와 URL |
|---|---|
| 교정한 초음파 신호·수직력으로 접합 시간 이력을 만든다. | [출처 1](https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf), [출처 2](https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf) |
| 강도와 패드 손상을 함께 측정해 운전창을 정한다. | [출처 1](https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf), [출처 3](https://www.jmmm.material.chula.ac.th/index.php/jmmm/article/download/79/46/176) |
| 전단과 루프 인장은 파단 위치와 함께 검증한다. | [출처 4](https://quicksearch.dla.mil/Transient/3FF45370DF074BAD9FFED31220591B57.pdf), [출처 5](https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf), [출처 6](https://www.bipm.org/en/committees/jc/jcgm/publications) |
