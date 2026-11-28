---
id: T109-webgpt-data
question_id: T109
domain: quality-metrology-maintenance
source: webgpt-data
title: 배치 간 피드백의 지연과 과보정
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — R2R 관련 두 핀 후속
---
# T109 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T109 보완 연구보고서 — 지연 계측 R2R 제어를 검증할 수 있는 공개 증거 자산

- 조사일: 2026-11-29
- 범위: 실제 계측 데이터, 공개 실험, 벤치마크 인스턴스, 대회, 실행 가능한 제어·상태추정·생산능력 시뮬레이터, 재현 패키지에 국한한다.
- 기존 총론: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T109/webgpt.md 를 GitHub 플러그인으로 읽었다(읽은 blob SHA: b137040662606d8b92d17781b3843035709ca868). 기존 총론의 EWMA 특성근 도출, 논문 비교, PHM CMP/BOSCH/SECOM 자체 설명 및 Kalman 합성 실험을 반복하지 않는다. 해당 데이터의 새로운 파생 코드와 다른 자료를 우선한다.
- 증거 표기: **[실측]** 원제공자가 실측이라고 명시한 데이터, **[확립]** 명시된 모형의 수학적 결과 또는 공식 데이터 정의, **[관행]** 기관의 분석 절차·재현 관행, **[조건부]** 논문/프로젝트가 특정 사례에서 보고한 결과 또는 전이 불확실성, **[제안]** TAKT용 실험 계약, **[자체 실행]** 이 보고서에서 새로 실행한 합성 시험. **not found**는 해당 수준의 자료를 이번 조사에서 확인하지 못했다는 의미이며 부존재를 증명하지 않는다.
- 가정: 동일 제품/챔버/공정 스트림의 1 lot = 1 run, 입력 한 개와 연속 품질 한 개를 시작점으로 삼는다. 외부 데이터가 wafer 단위이면 wafer 단위 검증만 수행하며 lot 단위라고 바꾸지 않는다. 실제 TAKT 공정 코드·승인된 품질 규격·계측기 제원은 이번 조사에서 검증하지 않았다.

## 0. 요약: 검증 라이브러리를 하나의 데이터셋으로 만들지 말 것

실제 생산에서 지연 계측을 받아 레시피를 보정한 이력, 결과 공개시각, 기준계측, 정비 개입과 손실 용량을 한꺼번에 공개하는 완전한 벤치마크는 **not found**. 그러나 세 가지 부분 검증을 결합하면 지금보다 훨씬 강한 증거를 만들 수 있다.

1. **실제 계측 오차의 정답지:** NIST 실리콘 웨이퍼 비저항 게이지 연구 MPC61 및 check-standard MPC62. 같은 표준 웨이퍼를 반복 관측한 실측 데이터로 반복성·날짜 효과·장기 변화의 검증을 가능하게 한다. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm
2. **실제 공정 결과의 정답지:** Infineon 장비시험 PVD AlCu/WTi 데이터(2025 v1 및 2026 v2), FBK 광트랜지스터 정규화 레시피/GAIN 패키지(2026, 원고 심사 중). 생산순서와 측정 위치 또는 공정 run별 그룹 분할을 검증하는 데 유용하지만 실제 제어 명령·지연·절대 감도는 확인되지 않는다. https://zenodo.org/records/16881338 ; https://zenodo.org/records/23442538 ; https://github.com/mahshid-amirabgir/phototransistor-virtual-metrology
3. **공개 제어/용량 벤치마크:** Stone Soup의 역순 계측 예제, PC-Gym의 폐루프 환경, SMT2020 및 PySCFabSim의 생산 시뮬레이션, 공개 Tennessee Eastman 외란/세트포인트 자료. 이들은 검증 코드를 재실행하는 데 쓰되 반도체 실물과 혼동하지 않는다. https://stonesoup.readthedocs.io/en/latest/auto_examples/oosm/example_simple_oosm.html ; https://github.com/MaximilianB2/pc-gym ; https://doi.org/10.1109/TSM.2020.3001933 ; https://doi.org/10.11583/DTU.13385936.v1

**새로운 실험 결과:** 이 보고서의 순수 JavaScript 시험에서 불규칙 지연·감도 불일치 홀드아웃은 사건시간 재생+제한된 추세 외삽이 단일 EWMA의 OOS 566/6,000을 365/6,000으로 줄였지만, 반대 방향 과도응답과 입력 변경량을 증가시켰다. 독립 기준 시편을 이용한 별도 후보는 계측기만 변한 경우 OOS 5,388/6,000(기준) 대비 3/6,000이었다. 그러나 이 수치는 임의로 설계한 합성 환경 결과이지, 실물 제품 개선율도 현장 교정 성공률도 아니다. 기준 시편 측정과 정비의 자원 비용을 포함하지 않았으므로 자동 채택은 보류한다. 아래 6절에 재현 코드를 전부 포함한다.

## 1. (a) 데이터 중심 조작적 정의: 어느 시점에 어떤 자산이 정답을 제공하는가

### 1.1 판정 단위와 관측 계약

[제안] R2R의 검증 단위는 데이터 행이 아니라 의사결정 대상 run이다. 다수 wafer/site의 측정은 동일 run에 속한 하위 관측이다. 외부 PVD 데이터가 wafer마다 17개 위치의 측정과 lot/wafer ID를 제공하는 것, 광트랜지스터 자료가 공정 run 내 여러 wafer를 묶는 것이 이 구분의 실례다. https://zenodo.org/records/23442538 ; https://github.com/mahshid-amirabgir/phototransistor-virtual-metrology

| 자산/테이블 | 필수 키와 값 | 단위 | 검증 역할 |
|---|---|---|---|
| process_run | stream_id, epoch, lot_id, run_index, start, finish, recipe_requested, recipe_applied | 시간 s, 레시피별 물리단위 | 그 제품을 실제 만든 입력 |
| control_decision | decision_id, at, snapshot_id, controller_version, consumed_measurement_ids, proposed/applied_delta | 시간 s, 입력 단위 | 제어 정책 재생 |
| metrology | measurement_id, lot/wafer/site, request, acquired, released, valid, instrument, calibration_id, observed | 시간 s, 품질 단위 U | 당시 관측 가능 정보 |
| check_standard | artifact_id, certified_value, uncertainty, instrument_id, repeat, acquired, released, value | 품질 단위 U, 시간 s | 계측기 편향 및 불확도 독립 확인 |
| evaluation_reference | lot/wafer/site, reference_instrument, reference_value, uncertainty, method, disposition | U | 정책 자체 관측으로 채점하는 오류 방지 |
| intervention | event_id, affected_entity, type, start, end, reset, qualification | 시간 s, 상태·원인 ID | 실제 공정/계측기 개입 구별 |
| resource_interval | resource_id, state, interval_start/end, capacity, lot_id | s, resource-hour | 측정·정비로 줄어든 용량 |

위 필드 자체는 제안이다. NIST의 check standard에 기록된 시각, 표준 시편, probe, operator, 환경, 평균/반복 표준편차 및 PVD 공개 메타데이터를 참고했다. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm ; https://zenodo.org/records/23442538

결정 $k$의 시간 $s_k$에서 이용 가능한 집합을

$$\mathcal A_k=\{j:t^a_j\le s_k,\ valid_j=1,\ stream_j=stream_k\},\quad u_k=\pi(\mathcal A_k,\text{당시 승인된 상태와 과거 적용 입력})$$

로 둔다. $t^a_j$는 계측값 공개시각(s), $u_k$는 로트 k에 적용되는 입력, $j$는 과거 run ID. $t^m_j$는 계측 취득시각, $f_j$는 공정 종료시각. 계측기 자체 지연 $t^a_j-t^m_j$, 전체 지연 $L_j=t^a_j-f_j$를 구분한다. $A_j=\min\{k>j:s_k\ge t^a_j\}$, 추가 run 지연 $d_j=A_j-j-1$. 아직 도착하지 않았으면 censored 또는 missing으로 기록한다. 시각이 같은 결과 공개와 레시피 확정의 우선순위는 사전에 동결한다.

이 모델에서 처리 시각만 있는 공개 PVD 파일로는 $L_j,d_j$를 구할 수 없다. 공개 생산 레시피/보정 이력이 아니라 공정 센서의 집계값이면 actual_recipe를 채웠다고 간주하지 않는다. 출처: https://zenodo.org/records/23442538 ; 사건시간/도착시간 구분의 구현 참고 https://stonesoup.readthedocs.io/en/latest/auto_examples/oosm/KalmanFilterOOSMExample.html

### 1.2 공개 자산의 판정 등급

| 등급 | 통과 가능한 주장 | 필요 증거 |
|---|---|---|
| E0 | 코드가 재생되고 모형 가정하에 계산이 맞음 | 실행 가능한 합성 fixture, deterministic seed, expected result |
| E1-M | 계측기 산포·시각·반복/일간 성분을 재현 | 실제 표준 시편의 반복계측 |
| E1-P | 공정 출력, 공간 샘플링, 예측 오차를 독립 데이터로 점검 | 레시피/센서와 실제 제품 결과의 paired 관측 |
| E1-C | 정비/검사 자원 대기로 처리량이 감소하는지 확인 | 명시적 자원 모델과 downtime benchmark |
| E2 | 원래의 생산 R2R 정책과 지연을 당시 정보로 재현 | 적용된 명령·레시피·공개시각·실제 측정 연결 |
| E3 | 새 제어기가 실제로 OOS/overshoot/비용을 개선 | 독립 결과, 실제 또는 검증된 반사실 실험, 승인된 비교 설계 |

[제안] 서로 다른 E1 자산을 결합했다고 E2/E3로 승격하지 않는다. E1-M은 계측계, E1-P는 제품 관측, E1-C는 자원 검증에 한정한다. E2와 E3의 전체 요구를 충족하는 공개 반도체 lot 로그는 **not found**. 위 분류는 공개 자료의 결손을 감추지 않기 위한 TAKT용 판정이다. 비교 근거: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc61.htm ; https://zenodo.org/records/23442538 ; https://doi.org/10.1109/TSM.2020.3001933

## 2. (c,d) 실측 데이터 — 계측 오류와 제품 산포를 별도로 검증

### 2.1 NIST MPC61: 같은 실리콘 웨이퍼에 대한 게이지 교차 연구 [실측, E1-M, 최우선]

Carroll M. Croarkin(2003), NIST/SEMATECH Engineering Statistics Handbook, Chapter 2, Measurement Process Characterization. 원시 사례 제공처:
- https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm
- https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm
- 다운로드 가능한 ASCII: https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT (이번 웹 조사에서 본문과 데이터 파일 링크를 열어 확인)
- 분석 결과: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm
- 전체 다운로드 목록: https://www.itl.nist.gov/div898/handbook/datasets.htm
- 이용 조건: https://www.nist.gov/copyrights-disclaimers ; 별도 저작권 표시가 없는 NIST 웹 자료는 복사·배포 가능하다는 기관 일반 조건. 출처 표기를 유지하고 개별 예외를 확인한다. 별도의 SPDX 식별 데이터 라이선스는 **not found**.

규모 및 스키마: nominal 100 Ω·cm 인을 도핑한 실리콘 웨이퍼에서 표준 시편 5개, 4-point probe 5개, 두 차수(run, 약 한 달 간격), 각 조합 6일, 매일 중심 위치 6번 반복 측정. 설계상 $5\times5\times2\times6=300$ 집계 레코드 및 $300\times6=1,800$ 개별 측정에 대응한다. 실제 공개 파일은 개별 1,800개의 값이 아니라 평균과 표준편차를 담은 집계 데이터다. 열은 run/wafer/probe/month/day/operator/temp/average/stddev로 정의된다. 설계 크기 계산은 본 보고서의 산술이며 다운로드 후 실제 파싱된 행 수와 바이트 크기는 **not found**. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm

[확립/기관 분석] 이 데이터가 주는 제어 관련 정보는 반복 오차와 시간변화 성분의 구분이다. NIST가 probe #2362에 대해 보고한 수치는 다음과 같다(비저항 단위 Ω·cm).

| 값 | 추정치 | 자유도 | 의미 |
|---|---:|---:|---|
| $s_1$ | 0.0729 | 300 | 동일 측정 조건 내 단기 반복 수준 |
| $s_2$ | 0.0362 | 50 | 일 평균의 수준 |
| $s_3$ | 0.0197 | 5 | 차수 평균의 수준 |
| $s_{days}$ | 0.0217 | 별도 성분 자유도 | 6회 반복 오차를 제거한 일간 성분 |
| $s_{runs}$ | 0.0130 | 별도 성분 자유도 | 6일 평균 오차를 제거한 차수 성분 |

출처: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm

$$s_1^2=\frac{\sum_i (J_i-1)s_i^2}{\sum_i(J_i-1)},\qquad
s_{days}=\sqrt{s_2^2-s_1^2/6},\qquad
s_{runs}=\sqrt{s_3^2-s_2^2/6}.$$

$s_i$는 집계행의 반복 표준편차(Ω·cm), $J_i$는 반복수(이 경우 6), $s_1,s_2,s_3$의 정확한 pooling 범위는 해당 probe/시편 및 기관의 계층설계와 동일해야 한다. 부호가 음인 분산 성분을 무조건 실수 제곱근으로 처리하지 말고 음의 추정치/0으로 절단 여부를 기록한다. NIST 예의 양수 성분을 자체 구현의 회귀 시험에 사용한다. 출처: https://itl.nist.gov/div898/handbook/mpc/section4/mpc442.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm

**알려진 제한/주의**: NIST 사례는 operator 효과를 별도로 식별하기 위한 설계가 아니며 날짜를 계층 요인으로 다룬다. 원파일 설명의 표준 표기와 HTML 설명(일부 페이지 F4, 원파일 ASTM F84)은 일관되지 않으므로 표준판본 자체를 이 데이터에서 확정하지 않는다. 기관 분석 페이지의 certified-value 식에는 반복 분산에 마이너스 부호로 표시된 줄이 있으므로, 그 줄을 검증 없이 구현하지 않는다. 위 개별 분산 성분과 뒤의 민감도 계수 표를 분리해서 읽어야 한다. 반복 측정 평균의 오차는 독립 가정이면 양의 $s_1^2/N$ 항을 포함한다(자체 분산 합산). https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm

검증 가능: 같은 시편을 여러 probe로 바꿔 측정했을 때 제품 상태가 바뀐 것으로 오인하지 않는지; 반복 오차와 날짜/차수 효과를 독립 상태로 추정하는지. 검증 불가: 실제 식각 깊이 nm, 노광 CD, 실제 정비 효과, 레시피 감도, 지연 제어 안정성. 해당 비저항 오차를 nm 표준편차로 그대로 이식하면 안 된다. 계측 오차 모델 구조의 이식은 권고, 계수의 물리적 이식은 기각.

### 2.2 NIST MPC62: 시간순 check standard 재생 [실측, E1-M]

같은 연구기관의 독립 데이터. 웨이퍼 #137(130장 중 한 장), probe #2362, 한 시점당 중심 6회 반복, 자료의 명목 설계는 K=25일로 설명되어 있다. 공개 표에는 날짜가 같은 여러 관측과 시간순이 아닌 행이 있다(3/25 14:59가 3/30 이후 표기). 설계 문구의 25일을 25개의 서로 다른 날짜라고 기계적으로 해석하면 안 된다. 실제 HTML에 25개 집계행이 있으며, 집계행마다 자유도 5. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc621.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm

- 취득: 위 HTML의 Download text file 또는 https://www.itl.nist.gov/div898/handbook/datasets.htm 에서 MPC62.DAT. 기관 제공 Dataplot 스크립트(precision/Shewhart chart): https://itl.nist.gov/div898/handbook/mpc/section6/mpc626.htm . 라이선스는 MPC61과 같은 기관 일반 조건 https://www.nist.gov/copyrights-disclaimers . 파일 바이트와 실제 재현 실행은 **not found**.
- 열: crystal, check standard, 월/일/시간/분, operator, humidity, probe, temperature, 평균, 단기 표준편차, 자유도. 기준시편에서 시간차가 불규칙하고 행 순서가 시간순이 아닐 수 있다는 테스트의 근거로 유용하다.
- 원자료 취득시각이 공개시각과 같은지는 **not found**. 이 자료의 행 순서를 실제 metrology release delay로 간주하지 않는다. 별도의 합성 release schedule을 씌워 테스트하되 원래 날짜를 보존한다.
- 측정값의 평균 변화는 동일 시편의 안정성 가정하에서 measurement-system 변화 후보가 된다. 인증값 및 독립 reference의 절대 편향, 계측 교정 이벤트 라벨은 이번에 확인되지 않았으므로 **not found**. 실제 공정 drift와 동시 발생하는 계측 drift 식별을 이 데이터만으로 보장할 수 없다.

[제안] check standard의 알려진 기준값 $r_c$ 및 동일 계측기의 관측 $c_j$가 존재하면 $z_j=c_j-r_c$를 편향 추정의 관측으로 쓴다. $r_c,c_j,z_j$는 동일 단위(이 자료는 Ω·cm). 기준값 불확도 $u_c$를 별도 저장한다. 인증값이 확인되지 않을 때 개발 초기 기간 평균을 동결하고 이후 상대 편차만 채점한다. 계산된 오프셋을 실제 절대 편향으로 보고하지 않는다.

### 2.3 Infineon AlCu/WTi APC-SPC PVD [실측, E1-P, 신규 우선 자료]

Amina Mević, Andreas Laber, Senka Krivić(2025), Application of Multi-Output Regression and Feature Selection Methods in Semiconductor Manufacturing, ECAI 2025, PAIS track, IOS Press. https://doi.org/10.3233/FAIA251482
- v1(2025-08-15) 원제공처 https://zenodo.org/records/16881338 ; https://doi.org/10.5281/zenodo.16881338
- v2(2026-10 생성, 11월 수정) 원제공처 https://zenodo.org/records/23442538 ; https://doi.org/10.5281/zenodo.23442538

[실측/제공자 설명] v1은 AlCu 및 WTi의 공정 중 sensor 통계량 X와 후공정 17-point 두께 Y를 분리해 제공한다. v2 AlCu는 lot/wafer/batch 및 equipment/machine ID, run/batch start/end, wafer slot, 설명 가능한 sensor 명칭, 두께/면저항/파생 비저항, 품질 라벨을 하나의 CSV에 결합했다. 시험 장비에서 얻은 실제 자료라는 제공자 설명이지 제어기를 운전한 실험이라는 증거가 아니다.

| 공개 버전 | 파일 및 크기(제공처 표시) | 독립 결과 및 관측 단위 |
|---|---|---|
| v1 | X_pvd_AlCu.csv 9.1 MB, Y_pvd_AlCu.csv 1.6 MB; X_pvd_WTi.csv 3.6 MB, Y_pvd_WTi.csv 560.7 kB; 총 14.8 MB | wafer별 입력 통계와 두께 17점 |
| v2 | apc_spc_AlCu_inputs_outputs.csv 15.3 MB, MD5 e62fe8e15a1fa330588ef1b30765c5fa | wafer 및 lot ID, 처리시각, 3 종류의 품질 특성(각 17점), 불합격 라벨 |

파일 크기 및 스키마 출처: https://zenodo.org/records/16881338 ; https://zenodo.org/records/23442538 . v2 레코드에는 WTi가 v1 그대로라고 설명되어 있으나 열람한 파일 목록은 AlCu 단일 파일이므로 WTi는 v1의 X/Y를 사용한다. 다운로드는 record의 Files → Download. 정확한 행 수와 컬럼 수, 실제 파일 다운로드/MD5 확인, 명시적 재사용 라이선스의 명칭은 **not found**(레코드의 검색 색인 내용은 확인했으나 상세 페이지 재열기 및 DataCite/Zenodo API 직접 열기는 실패했다). 공개 접근 자체를 상업적 재배포 허가로 해석하지 않는다.

**특히 중요한 공개 결함 및 제약:**
- 입력의 변수별 무작위 곱셈 스케일링. 제공자가 서로 다른 통계량에 별도 스케일을 적용했으므로 maximum − minimum = range의 원래 항등식이 익명화 후 불성립할 수 있다고 밝힌다. 따라서 절대 물리 단위, 감도 nm/W, 오차 공분산의 원래 단위는 **not found**.
- 같은 순번의 두께와 면저항 측정은 인접하지만 정확히 같은 공간 위치가 아니다. 비저항은 두 값의 곱으로 계산된 파생 산출물이며 제3의 독립 측정으로 세지 않는다. 실제 측정 좌표·각도·거리 미공개.
- v1과 v2 AlCu의 wafer ID는 직접 join할 수 없다고 명시되어 있다. 버전 간 단순 결합 금지.
- stable_state 라벨은 deposition target power의 비공개 threshold 초과 여부이지 폐루프 점근 안정 또는 OOS-free 생산의 레이블이 아니다. 품질 기준의 절대 허용값은 **not found**.
- 실제 적용 correction command, metrology acquisition/release, 정비 시작/종료, 독립 계측기 교정 이력, 생산 전체 표본 프레임은 **not found**.

모든 항목 출처: https://zenodo.org/records/23442538

[제안] 17점 관측 $y_{wi}$에서 wafer 평균 $\bar y_w=\sum_{i=1}^{17}y_{wi}/17$, 17점 이탈 분율 $p_{w}=17^{-1}\sum_i1[y_{wi}\notin[LSL,USL]]$을 정의한다. 단위는 원데이터 제공 척도, 분율은 무차원. 공식 quality_thickness의 Bad는 그 wafer의 적어도 한 측정점이 허용범위를 위반한다는 정의이므로 다음과 같이 독립 이진 OOS를 사용 가능하다.

$$OOS_{\rm wafer}=\frac{\sum_{w\in W}1[quality\_thickness_w=\mathrm{Bad}]}{|W|}.$$

명시적인 제품 기준값이 없으면 공개 quality 라벨만 사용하고 임의 3σ를 규격으로 바꾸지 않는다. 17점은 전체 웨이퍼 표면의 완전한 참값이 아니며, 미측정 위치의 결함률은 **not found**. 동일 wafer를 17개의 독립 표본으로 늘리지 않는다.

**검증 과제:** lot/시간/장비 그룹 홀드아웃에서 가상 계측(virtual metrology) 예측, 센서 명칭/익명화 해석, 부분 검사(예: 가운데 1점, 고정 5점, 17점 전체)의 관측 오차. 서로 다른 샘플 수가 낳는 실제 17점 라벨 대비 false negative를 비교할 수 있으나 17점 자체의 불확도 및 17점 바깥에 대한 검증은 별도다. 새로운 레시피를 입력했을 때의 반사실 결과, 지연 제어의 실제 안정성 검증은 불가능하다.

### 2.4 FBK 광트랜지스터 gain, wafer-level 레시피 재현 패키지 [실측, E1-P, 저자 공개/심사 중]

Mahshid Amirabgir, Lorenza Ferrario, Paolo Conci, Mahdieh Amirabgir, Giancarlo Orengo(2026), Forward and Inverse Virtual Metrology for Phototransistor Gain: A Hierarchical, Uncertainty-Aware Approach for Small Production Datasets. 원고는 저장소에서 심사 중으로 명시. 저널/학회 확정 venue **not found**. 원제공자 코드/데이터 https://github.com/mahshid-amirabgir/phototransistor-virtual-metrology ; 고정 아카이브 v1.1.0(저장소의 명시) https://doi.org/10.5281/zenodo.21379925

| arm | 크기 | 사용 |
|---|---:|---|
| A strict | 260 wafer / 13 process run | 주 검증군 |
| B inclusive | 285 wafer / 14 process run | 민감도 검증군 |

두 arm은 포함관계와 정규화 기준 차이가 있는 민감도 구성이지 545개 독립 wafer라고 합산할 데이터가 아니다. 원시 die 측정 약 930만 건과 정규화 원래 기준값은 미공개. 제공 파일은 wafer 집계 GAIN, implantation recipe, emitter sheet resistivity, screen-oxide thickness, wafer position, run ID 등의 정규화 값이다. 데이터·문서 CC BY 4.0, src/ MIT라고 README에 명시되어 있다. Git clone 또는 archive 접근을 통해 데이터 및 분석 코드를 받는다. 아카이브 바이트 크기, 실제 원본 Zenodo의 다운로드 성공 및 코드 독립 실행은 **not found**. 원문 상세 GitHub open 및 DOI 재열기에 실패했으므로 해당 설명은 제공자 README의 검색 색인 수준이다. https://github.com/mahshid-amirabgir/phototransistor-virtual-metrology

정규화 $x'_{wi}=x_{wi}/\operatorname{median}_{arm}(x_i)$에서 $x'_{wi}$는 무차원. 기준값이 비공개이므로 $x'$에 대한 회귀 기울기를 실제 implant dose 등의 물리적 기울기로 역변환할 수 없다. GAIN의 절대 단위/실제 규격과 보정 명령/공개시각은 **not found**. 소수 run의 계층 구조를 시험하기에 좋지만, 일괄 제조 데이터로 실제 지연 폐루프 안정성이나 유지보수의 생산능력 손실을 입증할 수 없다.

[제안] leave-one-run-out 및 별도의 최종 시간 홀드아웃을 비교한다. 테스트 run에 대한 특징 전처리, 정규화 기준과 모델 튜닝이 train 외부 정보를 사용하지 않게 한다. 공개 arm별 고정 정규화 자체는 이미 전체 arm에 의존하므로 완전한 미래정보 배제의 실험은 원시 값 없이 어렵다. 상대 스케일 자료라는 제한을 평가 카드에 기록한다.

### 2.5 기존 조사 자산의 새로운 재현 코드: BOSCH 파생 패키지와 SECOM 교육 코드

기존 총론에서 데이터 본체를 다뤘으므로 여기서는 재사용 코드만 점검한다.

| 파생 자산 | 취득/크기 | 라이선스 | 검증 가능 및 결함 |
|---|---|---|---|
| ryanlai666/Plasma_Etch_VM (2026 저장소, 학술 venue not found) | https://github.com/ryanlai666/Plasma_Etch_VM ; README의 pevm download 및 scripts/run_campaign.py. 저자 보고 96 wafer 중 88 labeled, 10 lot; 1,304 features/wafer; 33 tests | 원데이터 CC BY 4.0; 코드 명시 라이선스 not found(열람한 파일목록에는 LICENSE 없음). 저장소 전체 bytes not found | MD5 검증, netCDF→Parquet, leave-one-lot-out, interval 평가가 재현 구조 참고. lot=day=conditioning recipe가 얽히며, 외부 테스트셋 없고 hybrid 결과 본 후 선택했다고 제공자가 명시. 보정 명령/지연 없음 |
| yeshudanbora/Secom-Wafer-Analytics (2026 저장소, 학술 venue not found) | https://github.com/yeshudanbora/Secom-Wafer-Analytics ; SparkSQL, PCA/FDC, EWMA 시뮬레이션, 출력 파일 목록. 원데이터 1,567 entities; 개발자 설명 590 sensor columns, 정리 frame 354 columns; bytes not found | SECOM 데이터 CC BY 4.0 https://archive.ics.uci.edu/dataset/179/secom ; 코드 라이선스 not found | SPC/FDC 및 sensor trajectory 교육 예제. 통계적 ±3σ 범위를 제품 규격으로 사용하는 방식 및 익명 sensor에 대한 모의 제어는 실제 레시피/OOS 검증 아님. 실제 감도/지연/independent product outcome not found |

BOSCH 원저자: Sayyed, Seifert, Zieger, Schwarzenberg, Deshmukh, Haase, Langer(2025), Zenodo https://doi.org/10.5281/zenodo.17122442. 파생 코드 보고 수치는 제3자 README의 자체 주장이고 본 조사에서 실행/감사를 하지 않았다. 코드 라이선스 확인 전에는 구조와 테스트 전략 참고만 한다.

기존 PHM Society 2016 CMP 대회(https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/)는 제거율 예측의 공개 대회이지 보정 안정성 대회가 아니다. 대회 train/test/validation 자료의 분할 구조만 검증 설계에 참고한다. 실제 R2R 지연·OOS·overshoot·정비 용량을 공동 채점하는 공개 반도체 대회와 공개 정답지: **not found**. 기존 PHM 원공고의 자료 출처/보호 스케일: https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf

## 3. (b) 실행 가능한 코드 및 벤치마크 — 안정성 시험과 시간축 회귀 검증

### 3.1 Stone Soup: out-of-sequence measurements (OOSM) [E0, 우선 코드]

Dstl Stone Soup 개발팀, 상태추정/추적 프로젝트(오픈소스, Zenodo DOI https://doi.org/10.5281/zenodo.4663993 ; 별도 논문 venue not found). MIT license: https://github.com/dstl/Stone-Soup ; https://github.com/dstl/Stone-Soup/blob/main/README.md

| 예제 | 크기/조건 | 재현 경로 |
|---|---|---|
| Kalman filter with Out-of-Sequence measurements | 50 simulation steps, 두 센서, 지연 센서 5 s, seed 2000 | https://stonesoup.readthedocs.io/en/latest/auto_examples/oosm/KalmanFilterOOSMExample.html |
| fixed lag storage | 65 simulation steps, seed 1908, buffer로 시간 재정렬 | https://stonesoup.readthedocs.io/en/latest/auto_examples/oosm/example_simple_oosm.html |
| particle filter OOSM | 공개 예제 332 lines(페이지의 표시), simulation-based | https://github.com/dstl/Stone-Soup/blob/main/docs/examples/oosm/PF_OOSM_example.py |

취득은 git clone 또는 예제 문서 하단 Download Python source/Binder. 문서와 코드의 검색/열람을 수행했고 설치 및 실행은 **not found**. 개발 버전 문서의 소스 commit을 고정하고 README/라이선스/의존성 lock을 보존한다. Git checkout 크기는 **not found**.

방법의 전이: 이전 총론의 Kalman 수식을 다시 전개하는 대신, 공정에서 도착 순서와 물리 발생 순서를 분리하는 독립 테스트 하네스를 가져온다. 공개 Kalman 예제의 첫 arm은 도착 시점 기준 처리, 두 번째는 고정 지연만큼 늦은 재생, 세 번째는 지연 센서 무시. 지연된 결과를 과거 시점에 맞춰 계산했다고 해서 그 결과가 과거 레시피 결정에 이미 알려져 있던 것은 아니다. fixed-lag 버퍼는 추가 대기를 만들어 내고 데이터량 증가에 따른 저장/계산 부담이 있다고 문서가 설명한다. 단순 예제의 known fixed delay 5초는 반도체 계측 지연 추정값이 아니다. 실제 임의 지연·정비·게이지 편향 및 폐루프 레시피 안정성 입증은 **not found**. 위 두 예제 URL 참조.

[제안] TAKT 검증용으로 1) 순차 도착, 2) 역순 도착, 3) 동시 도착, 4) 중복 ID, 5) 버퍼 밖 late arrival, 6) 결과 미도착, 7) 정비 epoch를 건너온 과거 결과를 각각 테스트한다. 입력 payload에 원래 run ID와 당시 적용 레시피를 유지한다. fixed-lag estimator는 과거 추정 상태만 재생하고 이미 확정한 명령은 수정하지 않는다는 테스트가 필요하다.

### 3.2 Nanodevo plasmafab: 직접적인 교육용 EWMA/정비 레퍼런스 [E0, 조건부]

https://github.com/Nanodevo/plasma-process-toolkit ; 공개 개발자 프로젝트, 2026년 조사시 README 공개, 논문/학술 검증 venue **not found**, MIT license라고 명시. 소스 clone 및 requirements.txt 설치, examples/run_apc.py를 실행하는 구조. plasmafab/apc.py (EWMA, deadband, qualified-window clamp), doe.py (DOE response surface), simulate.py (불완전 PM, MFC calibration event) 등을 제공한다고 설명한다. 3가지 질적 장비 모델(PECVD/RIE/sputter); 생성 이력 row 수/실제 코드 byte 규모 **not found**. 저자 README는 실제 장비 교정이 아닌 합성 모형이라고 명시한다. 이번 조사에서는 README 검색 색인을 열람했으나 직접 페이지 재열기와 소스 독립 실행은 못했다.

용도: 장비 상태/DOE 기울기/제어기/개입/레버를 서로 분리하는 최소 구조, 소프트웨어의 과도응답 및 포화 fixture 설계. README가 보고한 post-PM open loop Cpk -0.03 등의 결과는 자체 데모이며 실제 반도체 공정 수치가 아니다. 계산 정의·규격·분포를 독립 확인하지 않았으므로 채택 수치로 사용하지 않는다. 불규칙 계측 공개 큐, 기준 시편 측정 및 대기 자원, 실제 정비 손실을 포함한 별도 증거는 **not found**. 이 저장소의 목적 설명 및 한계: 위 URL.

### 3.3 PC-Gym: 외란·관측잡음·제약의 제어기 비교 [E0, 확장용]

Maximilian Bloor, José Torraca, Ilya Orson Sandoval, Akhil Ahmed, Martha White, Mehmet Mercangöz, Calvin Tsay, Ehecatl Antonio Del Rio Chanona, Max Mowbray(2026), PC-Gym: Benchmark environments for process control problems, Computers & Chemical Engineering, article 109363. https://doi.org/10.1016/j.compchemeng.2025.109363 ; 공개 preprint(2024) https://arxiv.org/abs/2410.22093

- 취득: https://github.com/MaximilianB2/pc-gym 또는 pip install pcgym; MIT https://github.com/MaximilianB2/pc-gym/blob/main/LICENSE.
- 규모: 논문/README가 명시하는 기본 네 환경(CSTR, first-order, multistage extraction, nonsmooth); 문서에는 추가 환경도 있으므로 특정 버전의 environment 목록을 고정한다. README quick start는 100 steps, 25 시간척도(해당 코드 환경의 단위 정의를 확인해야 함). 바이트 크기/실제 설치 실행은 **not found**. 문서 https://github.com/MaximilianB2/pc-gym/blob/main/docs/index.md
- 장점: 합성 외란, 관측 잡음, 제약, reward 및 NMPC oracle 비교. 논문에서 완벽한 상태추정 oracle과 noisy observation 비교를 언급한다. 이 oracle은 알고리즘이 볼 수 있는 값이 아니라 성능 상한 비교용으로만 유지해야 한다. 출처: 위 논문 DOI.
- 한계: 연속 화학 공정의 모델이지 반도체 lot 제어가 아니다. OOS·overshoot·비동기 지연을 측정하려면 별도 wrapper가 필요하다. 저장소에 Control-Club-Challenge 디렉터리가 있으나 규칙, 독립 평가 방식 및 대회 결과의 구체 내용은 **not found**. https://github.com/MaximilianB2/pc-gym
- 적용: first-order 환경으로 제어기 adapter의 기본 안정성 테스트, CSTR의 비선형·제약 위반 시험. 실제 품질 계측/레시피 감도를 PC-Gym 값으로 교정하지 않는다.

### 3.4 모델 불일치/지연을 위한 최소 수학 검문과 코드 fixture

[확립/자체 유도] 총론의 지연 EWMA 방식을 벤치마크 판정기로만 요약한다. 실제 산출물 $y_j=B u_j+a_j$ (품질 단위 U), 모형 감도 $\hat B$ (U/input-unit), 계측 $m_j=y_j+g_j+v_j$, $a$ 공정 오프셋, $g$ 계측 편향, $v$ 측정 오차. $z_j=m_j-\hat B u_j$에 대해 $\hat a\leftarrow(1-\lambda)\hat a+\lambda z_j$ 후 $u=(r-\hat a)/\hat B$. $\lambda$ 무차원, $r$ 품질 목표(U).

고정 지연 $d$에서 $\rho=B/\hat B$이면 무잡음 평형 주변 특성다항식

$$p_d(z)=z^{d+1}-(1-\lambda)z^d-\lambda(1-\rho).$$

모든 근 $|z|<1$이면 해당 선형 동차계 점근 안정. 지연 없는 경우 $0<\lambda\rho<2$. 이 계산은 합성 회귀 정답을 만드는 것이지 외부 데이터의 실측 계수는 아니다. 원리의 표준 참조(총론과 중복하는 필수 수학 근거만): Good & Qin(2006), IEEE Transactions on Semiconductor Manufacturing 19(1), 78–86, https://doi.org/10.1109/TSM.2005.863211 ; Ingolfsson & Sachs(1993), Journal of Quality Technology 25(4), 271–287, https://doi.org/10.1080/00224065.1993.11979473

[제안] 고정 지연 근 검문 → 지연 모드 sequence replay → 유한 horizon 외란 OOS 검문의 세 테스트를 구분한다. 순서가 불규칙하거나 다수 결과가 동시 도착하는 경우를 이 단일 특성식만으로 안정 판정하지 않는다. Ai 등(2011), IFAC Proceedings Volumes 44(1), 12354–12359, 확률적 지연 안정성 참조 https://doi.org/10.3182/20110828-6-IT-1002.01041 ; Stone Soup 실행 구조 https://stonesoup.readthedocs.io/en/latest/auto_examples/oosm/example_simple_oosm.html

## 4. 정비와 검사 용량 — 독립 자원 모델 벤치마크

### 4.1 SMT2020 / PySCFabSim [E1-C(모의), 우선]

Denny Kopp, Michael Hassoun, Adar Kalir, Lars Mönch(2020), SMT2020—A Semiconductor Manufacturing Testbed, IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531, https://doi.org/10.1109/TSM.2020.3001933 ; 기관 저자 정보 및 초록 https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/

- 취득: FernUniversität in Hagen의 공식 다운로드 페이지 https://p2schedgen.fernuni-hagen.de/downloads/simulation (SMT2020 Datasets 항목 확인). 4개 합성 fab 모델: HV/LM, LV/HM, 각각 engineering lot이 추가된 버전. 원래 데이터 파일의 명시적 재배포 라이선스 및 압축 크기 **not found**; 논문은 공개 사용이라고 명시하지만 이를 MIT로 해석하지 않는다.
- 코드: Research Group Production Systems, https://github.com/prosysscience/PySCFabSim-release (master). README의 requirements.txt 설치 및 reproduce_dispatcher_experiments.sh (FIFO/CR 비교), datasets/와 simulation/ 포함. 코드 라이선스 MIT(2026 저작권 문구) https://github.com/prosysscience/PySCFabSim-release/blob/master/LICENSE . 코드 라이선스와 데이터 권리는 별개. 실제 패키지 설치/재생 및 clone byte 크기 **not found**.
- 검증 가능: 생산 lot 및 engineering lot의 자원 경쟁, reentrant route, 가용성·downtime, 기준 디스패칭 비교. 원저자들은 engineering lot이 포함된 모델에 대해 통합 디스패칭 사례를 보고했다. 수치형 전체 라우팅/PM 파라미터는 이번에 내려받아 확인하지 않았으며 **not found**.
- 검증 불가: 레시피가 CD/두께를 어떻게 바꾸는지, metrology 장비 bias, 실제 lot별 correction/측정 공개시각, 실제 유지보수로 공정 감도가 회복되는 양. 합성 모델의 PM과 실제 PM을 동일하지 않게 취급한다.
- 사용 방법: tool/resource ID 및 상태 interval을 먼저 TAKT adapter로 매핑한다. production/engineering lot 처리량, WIP, cycle time 재현을 따로 시험한 후 inspection requests, qualification wafers와 결과 release queue를 자체 확장한다. 실제 데이터 정의가 제공하지 않은 품질·계측 상태는 추가 모델임을 표기한다.

출처: 위 DOI, 공식 다운로드 및 PySCFabSim README.

### 4.2 Tennessee Eastman extended reference data [E0, 비반도체 비교 자료]

Christopher Reinartz, Murat Kulahci, Ole Ravn(2021), An extended Tennessee Eastman simulation dataset for fault-detection and decision support systems, Computers & Chemical Engineering, article 107281. https://doi.org/10.1016/j.compchemeng.2021.107281

원기관 데이터 https://doi.org/10.11583/DTU.13385936.v1 ; https://data.dtu.dk/articles/dataset/Tennessee_Eastman_Reference_Data_for_Fault-Detection_and_Decision_Support_Systems/13385936 . CC0, 기관 페이지 총 132.96 GB. 28 fault × 6 modes × 500 seeds = 84,000 fault simulations(산술), 각 100 h, 3 min sampling; 별도의 setpoint change 및 mode transition simulations도 있음. 따라서 84,000은 전체 파일의 모든 scenario 수가 아니라 해당 조합의 수이다. zip 전체를 받지 말고 README와 사전 선택된 fault/mode/seed subset을 받는다. 실제 원파일 다운로드/재생은 **not found**. 출처: 위 DTU 원 레코드.

동적 제어 코드 pyTEP, Reinartz 및 Enevoldsen(2021), 프로젝트 https://github.com/ccreinartz11/pytep ; Python API로 운전 조건을 바꾸고 데이터를 저장할 수 있다고 README 명시. 공개 소스 LICENSE의 구체 명칭은 이번 확인에서 **not found**. MATLAB/Simulink 라이선스 및 Python 3.7/MATLAB engine 요구가 명시되어 있어 완전 무료 독립 실행으로 간주할 수 없다. 시험 조건은 README의 2019a/2020b. 전체 코드 byte 규모, 최신 환경 호환 및 실제 재현 실행은 **not found**.

판정: 주어진 외란 label에 대한 AMS 원인 탐지 및 setpoint-change 후 결과 판정 코드의 검증. 원래 TEP logs의 입력·출력에 새로운 정책을 끼워넣어 반사실 제품 값을 만들 수는 없다. 실제 폐루프 정책 비교에는 실행 가능한 플랜트와 별도 지연 wrapper 필요. 화학공정의 fault magnitude/time을 반도체 장비의 실제 drift나 maintenance 기간으로 복사하지 않는다.

### 4.3 비용/생산능력 지표의 분모를 데이터 계약으로 만들기

[제안] SMT2020 및 공정 벤치마크는 다음과 같이 별도의 자원 회귀 시험에 쓴다. 지연과 계측률을 서로 독립인 상수로 무조건 취급하지 말고 검사 자원을 바꾸는 실험에서 큐가 바뀌게 한다. 근거 모델: https://doi.org/10.1109/TSM.2020.3001933

$$L_j=t_j^a-f_j,\qquad f_{sample}=\frac{N_{unique\ sampled\ production\ lots}}{N_{processed\ production\ lots}}.$$

$$H_{lost}=\sum_h \left|\bigcup_\ell [s_{h\ell},e_{h\ell})\right|/3600,\qquad
R_{good}=\frac{N_{accepted\ production\ lots}}{T/3600}.$$

$h$는 장비, $\ell$은 가공 불가 interval, 시간은 초(s); $H_{lost}$는 tool-hour, $R_{good}$는 good lots/h, $T$는 고정 평가기간 초. 자원 불가 시간이 실제 병목 생산손실과 같다고 가정하지 않는다. 계측에 투입한 test wafer와 생산 wafer는 따로 센다. 대기만 길어진 경우, 정비/교정 중 실제 장비가 중단된 경우, hold, 재자격검사를 상태별로 따로 저장한다.

[제안] 모든 팔에서 같은 horizon에 시작·완료·미완·rework·scrap 수량을 각각 보고한다. 완료한 로트 중 OOS만으로 판정하면 생산을 덜 한 정책이 좋아 보일 수 있다. 최종 통과 조건은 품질 비열등성과 자원 용량/비용 검문을 동시에 통과하는 것. 실제 장비별 교정/정비 지속시간, 회복계수 및 비용의 보편적 수치 **not found**. 모델의 공통 용량 판정 계약일 뿐 외부 자료의 실측 손실 추정값은 아니다.

## 5. (c,d) 자료의 이식 가능성, 접근권, 결손 매트릭스

| 자료 | 실제 입력·제품 결과 | 공개된 시간/원인/명령 | 허용된 재사용 또는 미확인 | 검증 등급 |
|---|---|---|---|---|
| NIST MPC61/62 | 같은 비저항 시편의 반복 관측; 실제 공정 레시피 없음 | 날짜·probe·환경, 교정 개입/공개시각 not found | NIST 일반 이용 조건, 별도 SPDX not found | E1-M |
| AlCu/WTi v1/v2 | 실제 공정 센서 통계, wafer 측정 | v2 lot/wafer 및 처리시각; 보정·공개·정비 not found | record 공개, 라이선스 명칭 not found | E1-P |
| FBK phototransistor | 정규화 wafer 레시피, GAIN | run ID; 보정·공개·정비 not found | data CC BY 4.0, code MIT(README) | E1-P |
| BOSCH 파생 코드 | 실제 정답 측정 기반 VM | lot grouping; 실제 보정·공개 not found | data CC BY 4.0, code not found | E1-P 조건부 |
| Stone Soup | 추적 합성 ground truth | 지연/관측 도착 시나리오 | MIT | E0 |
| plasmafab | 교육 합성 공정/품질 | 합성 PM/MFC 사건, 불규칙 공개 큐 not found | MIT(README) | E0 |
| PC-Gym | 합성 상태/입력/외란 | 시뮬레이터 step·제약 | MIT | E0 |
| SMT2020/PySCFabSim | 합성 생산 routing 및 용량 | 자원/downtime, 실제 품질 correction not found | 코드 MIT; 데이터 명시 라이선스 not found | E1-C(모의) |
| Extended TEP/pyTEP | 합성 화학공정 로그 | fault/seed/setpoint/mode; wafer 제어 아님 | 데이터 CC0; pyTEP 코드 license 명칭 not found; MATLAB 의존 | E0 |

각 행의 원제공처 URL: NIST https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm ; https://www.nist.gov/copyrights-disclaimers ; AlCu https://zenodo.org/records/23442538 ; https://zenodo.org/records/16881338 ; FBK https://github.com/mahshid-amirabgir/phototransistor-virtual-metrology ; BOSCH https://github.com/ryanlai666/Plasma_Etch_VM ; Stone Soup https://github.com/dstl/Stone-Soup ; plasmafab https://github.com/Nanodevo/plasma-process-toolkit ; PC-Gym https://github.com/MaximilianB2/pc-gym ; SMT2020 https://p2schedgen.fernuni-hagen.de/downloads/simulation ; https://github.com/prosysscience/PySCFabSim-release/blob/master/LICENSE ; TEP https://doi.org/10.11583/DTU.13385936.v1 ; https://github.com/ccreinartz11/pytep

[제안] 공개성의 등급과 과학적 검증의 등급은 서로 다르다. 자료 레코드마다 원저자·version·record URL·license URL·download URL·download date·byte size·sha256·데이터 schema/unit·group split manifest·known gaps·allowed claim을 함께 저장한다. 실제로 해시를 검증하기 전에는 checksum status=unverified로 둔다. 라이선스 미확인 자산을 공개 저장소에 복제하거나 배포하지 않는다.

## 6. (e) 새 재현 패키지 — 계측 순서와 독립 기준 관측의 효과

### 6.1 실험 계약 및 설정

[제안/자체 실행] 기존 총론의 Kalman 실험을 반복하지 않고, 실행이 아주 가벼운 **event-time replay + clipped trend + check-standard correction**을 추가한다. Stone Soup의 OOSM 예제에서 영감을 받은 재생 구조와 NIST의 표준 시편 방식이 근거다. 그러나 아래 코드는 해당 프로젝트 소스의 복제도 실측 계수의 적합도 아니며 이 보고서의 독립 합성 시험이다. 근거 링크: https://stonesoup.readthedocs.io/en/latest/auto_examples/oosm/example_simple_oosm.html ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm

모든 run의 품질 편차를 정규화된 단위 U, 입력을 정규화 단위 V로 둔다. 실제 nm·W·초로 해석하지 않는다. 모형 감도 $\hat B=1$ U/V, 실제 감도 $\rho=1$ 또는 1.25 U/V. 목표 0 U, 규격 [-1.5,1.5] U. 공정 noise $\epsilon^p\sim Uniform(-0.3,0.3)$ U, 계측 noise $\epsilon^m\sim Uniform(-0.4,0.4)$ U, 기준 시편 noise $\epsilon^c\sim Uniform(-0.1,0.1)$ U. 이는 자체 설계값이며 출판된 수치 범위가 아니다.

$$y_k^*=\rho u_k+a_k+\epsilon_k^p,\quad m_k=y_k^*+b_k+\epsilon_k^m,\quad c_k=b_k+\epsilon_k^c.$$

$c$는 알려진 기준값을 0으로 놓은 같은 계측기의 별도 기준 시편 관측값이다. 이것은 제품 참값을 제어기에 공개하는 oracle가 아니다. 제어기는 실제 도착한 $m,c$와 자기 과거 입력만 사용하며 판정기는 $y^*$를 읽는다. 기준 시편은 5 run마다 측정되고 2 run 뒤 공개된다. 세 팔 모두 동일 check schedule을 생성하지만 D만 그 값을 사용한다. check 비용 및 자원점유를 아직 모형화하지 않았으므로 경제성 비교는 제외한다.

| 케이스 | 외란(20번 run부터) | 실제 감도 | 추가 지연 d / 결측 | seed |
|---|---|---:|---|---|
| dev | 공정 shift +3 U, 이후 drift +0.02 U/run | 1 | 고정 d=1, 결측 없음 | 1–100 |
| held | 공정 shift +3 U, drift +0.04 U/run | 1.25 | d=0/2/7 확률 .25/.40/.35, 요청 결과 누락 .2 | 1001–1100 |
| gauge | 제품 외란 0, 계측 bias +3 U | 1 | held와 동일 | 2001–2100 |

80 run(0–79), 20–79의 60 run을 평가. $A_j=j+1+d_j$, 관측이 실제 공개될 때만 사용한다. 팔별 random seed와 run당 난수 소비를 동일하게 유지하여 외생 noise/지연/결측을 대응시킨다. 고정 $\lambda=.35$, 입력 범위 [-8,8] V, 추세 기울기 ±0.2 U/run, 예측 최대 5 run. 파라미터는 임의 선정한 예시이며 사전 등록된 실제 현장 기준이 아니다. 개발/홀드아웃 seed와 지연 조건을 코딩 단계에서 분리했고 held 결과로 튜닝하지 않았다. 단, 외부 검증기관에 의해 봉인된 holdout은 아니다.

### 6.2 세 정책

- **B baseline:** 도착 순서로 각 새 결과를 1회 EWMA 처리. 같은 공개시각 내 run ID 오름차순. 과거 실제 입력을 뺀다. 결과가 없으면 유지.
- **C:** 매 결정시점 현재까지 공개된 관측만 물리 run ID 순으로 EWMA 재생. 최근 두 단계의 평활 상태 변화량/물리 run 간격을 추세로 추정하고, 위 제한 내에서 현재까지 외삽. 과거 이미 적용된 레시피는 고정.
- **D:** C와 동일하되 각 과거 측정 j에 대해, 현재까지 공개되고 그 run 이전/동시에 취득된 최신 기준 시편 측정값 $c_\ell$을 빼고 재생. 이 조작은 현재 결정에만 반영한다.

C,D에서 event-time EWMA update $\tilde a_j=(1-\lambda)\tilde a_{prev}+\lambda(m_j-\hat B u_j-\hat b_j)$, $\hat b_j=0$(C) 또는 유효 기준 관측(D). 마지막 두 관측의 차를 이용한 $\hat v=\operatorname{clip}((\tilde a_j-\tilde a_{prev})/(j-j_{prev}),-.2,.2)$, $\hat a_k=\tilde a_j+\min(k-j,5)\hat v$; $u_k=\operatorname{clip}(-\hat a_k,-8,8)$. 단위: $\tilde a,\hat b,\hat a$ U, $\hat v$ U/run, $u$ V. 재생으로 필터 상태가 바뀌어도 이미 적용된 input은 바꾸지 않는다.

주의: 단순 추세 차분은 step을 drift로 오인할 수 있고 고정 update weight는 실제 시간 간격에 따라 최적이라는 보장이 없다. 기준 시편이 같은 gauge bias를 보지 못하거나 artifact 자체가 변하면 D도 실패할 수 있다. 이 후보의 확률적 안정성 증명은 **not found**. 이번 비교는 유한 run 범위의 반례 검출용이며, ordered replay 단독/추세 단독 ablation은 후속 작업이다.

### 6.3 채점식

$$N_{\rm OOS}=\sum_{k=20}^{79}1[|y_k^*|>1.5],\quad p_{\rm OOS}=N_{\rm OOS}/60.$$

$$O_-=\max(0,\max_{20\le k<80}(-y_k^*)),\qquad E_{\max}=\max_{20\le k<80}|y_k^*|.$$

$$TV_u=\sum_{k=20}^{79}|u_k-u_{k-1}|.$$

$O_-$는 양의 외란을 보정한 뒤 반대 방향 최대 편차(U); gauge 케이스의 경우 공정 외란이 없으므로 과잉 보정의 음의 편차라고 해석한다. $E_{\max}$ U, $TV_u$ V. 팔별 100 seed의 OOS 분모 6,000 lot(60×100), 나머지는 seed별 지표 평균. paired 차이는 동일 seed의 C 또는 D − B. 아래 95% 근사 구간은 $ \bar\Delta\pm1.984s_\Delta/\sqrt{100}$; 이는 합성 seed의 기술적 t 구간, 실제 현장 추론 또는 다중지표 동시보장은 아니다.

### 6.4 완전한 실행 코드(추가 파일 없이 본 Markdown에서 복사 가능)

Node.js 등 현대 JavaScript 실행 환경에서 다음 코드를 하나의 .js 파일로 저장하여 node로 실행한다. 이 보고서의 작성 중 JS 실행 환경에서 동일 코드를 실행했다. 외부 의존성 없음. Math.imul 기반 32-bit 난수 발생기를 명시했으며 정수 seed의 순서·난수 소비를 바꾸지 않는다. 다른 언어로 옮길 경우 동일 LCG를 구현하고 출력표와 비교한다.

~~~javascript
function rng(s){
  return ()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296)
}
const clamp=(x,l,h)=>Math.max(l,Math.min(h,x));
function run(seed,caseId,arm){
 const rnd=rng(seed), obs=[],checks=[],y=[],u=[];
 const w=.35, rho=caseId==="held"?1.25:1;
 let a=0,est=0;
 for(let k=0;k<80;k++){
   const batch=obs.filter(o=>o.A===k).sort((a,b)=>a.j-b.j);
   if(arm==="B"){
     for(const o of batch) est=(1-w)*est+w*(o.m-o.u)
   }else{
     let p=0,last=-1,trend=0;
     for(const o of obs.filter(o=>o.A<=k).sort((a,b)=>a.j-b.j)){
       const c=arm==="D"?checks.filter(c=>c.A<=k&&c.j<=o.j).at(-1):undefined;
       const q=(1-w)*p+w*(o.m-o.u-(c?c.z:0));
       trend=last<0?0:clamp((q-p)/(o.j-last),-.2,.2);
       p=q;last=o.j;
     }
     est=p+(last<0?0:Math.min(k-last,5)*trend);
   }
   const v=clamp(-est,-8,8);u.push(v);
   a=k<20||caseId==="gauge"?0:3+(caseId==="held"?.04:.02)*(k-20);
   const bias=caseId==="gauge"&&k>=20?3:0;
   const pnoise=.6*(rnd()-.5),mnoise=.8*(rnd()-.5),
         cnoise=.2*(rnd()-.5),r1=rnd(),r2=rnd();
   y.push(rho*v+a+pnoise);
   if(k%5===0)checks.push({j:k,A:k+2,z:bias+cnoise});
   const d=caseId==="dev"?1:(r1<.25?0:r1<.65?2:7);
   if(caseId==="dev"||r2>=.2)
     obs.push({j:k,A:k+1+d,m:y[k]+bias+mnoise,u:v});
 }
 const ys=y.slice(20);
 return [
   ys.filter(z=>Math.abs(z)>1.5).length,
   Math.max(0,...ys.map(z=>-z)),
   Math.max(...ys.map(Math.abs)),
   u.slice(20).reduce((sum,z,i)=>sum+Math.abs(z-u[19+i]),0)
 ];
}
for(const c of ["dev","held","gauge"]){
 const start=c==="dev"?1:c==="held"?1001:2001;
 const N=100, rows={};
 for(const a of ["B","C","D"]){
   let vals=Array.from({length:N},(_,i)=>run(start+i,c,a));
   rows[a]=vals;
   console.log({case:c,arm:a,
     means:vals[0].map((_,j)=>vals.reduce((s,r)=>s+r[j],0)/N),
     oos:vals.reduce((s,r)=>s+r[0],0)});
 }
 for(const a of ["C","D"]){
   let d=rows[a].map((r,i)=>r.map((v,j)=>v-rows.B[i][j]));
   console.log({case:c,delta:a,
     means:d[0].map((_,j)=>d.reduce((s,r)=>s+r[j],0)/N),
     ci:d[0].map((_,j)=>{
       let m=d.reduce((s,r)=>s+r[j],0)/N;
       let se=Math.sqrt(d.reduce((s,r)=>s+(r[j]-m)**2,0)/(N-1)/N);
       return [m-1.984*se,m+1.984*se]
     })});
 }
}
~~~

### 6.5 실제 실행 결과(합성, 외부 실측 아님)

| 케이스 | 팔 | OOS lots/6,000 | OOS % | 평균 $O_-$ U | 평균 $E_{max}$ U | 평균 $TV_u$ V |
|---|---|---:|---:|---:|---:|---:|
| dev | B | 317 | 5.283 | 0.3692 | 3.1102 | 7.8882 |
| dev | C | 261 | 4.350 | 0.6610 | 3.1928 | 21.8181 |
| dev | D | 265 | 4.417 | 0.6732 | 3.1943 | 21.8631 |
| held | B | 566 | 9.433 | 0.2992 | 3.1894 | 6.6982 |
| held | C | 365 | 6.083 | 0.9995 | 3.2934 | 13.8115 |
| held | D | 366 | 6.100 | 1.0064 | 3.2935 | 13.8494 |
| gauge | B | 5,388 | 89.800 | 3.4249 | 3.4249 | 6.3504 |
| gauge | C | 5,621 | 93.683 | 3.8152 | 3.8152 | 12.5885 |
| gauge | D | 3 | 0.050 | 0.9215 | 1.0324 | 10.9260 |

출처: 위 자체 실행 코드. 모든 값은 해당 합성 모형에 대한 계산이며 외부 논문 결과로 인용하지 않는다.

| 케이스 | paired contrast | OOS 차이 lots/seed [95% 근사 CI] | $O_-$ 차이 U [CI] | $TV_u$ 차이 V [CI] |
|---|---|---|---|---|
| dev | C−B | -0.56 [-0.670,-0.450] | +0.292 [0.277,0.306] | +13.930 [13.606,14.254] |
| dev | D−B | -0.52 [-0.627,-0.413] | +0.304 [0.288,0.320] | +13.975 [13.663,14.287] |
| held | C−B | -2.01 [-2.418,-1.602] | +0.700 [0.653,0.748] | +7.113 [6.639,7.588] |
| held | D−B | -2.00 [-2.417,-1.583] | +0.707 [0.659,0.755] | +7.151 [6.685,7.617] |
| gauge | C−B | +2.33 [1.952,2.708] | +0.390 [0.346,0.434] | +6.238 [5.804,6.672] |
| gauge | D−B | -53.85 [-54.248,-53.452] | -2.503 [-2.557,-2.450] | +4.576 [4.097,5.054] |

해석:
- held에서 C의 OOS는 B보다 201/6,000, 3.35 percentage points 낮다. 그러나 과도응답과 레시피 변경량은 모두 증가했다. D도 같은 tradeoff가 있다. 최대 절대편차도 소폭 악화한다.
- gauge의 제품 참값은 입력을 변경하지 않으면 항상 ±0.3 U 안에 있다(자체 모형의 bounded product noise). 따라서 B/C의 OOS는 측정기 변화에 대한 불필요한 조치에서 발생한다. D는 대부분 방지했으나 3개 lot 이탈은 남았다. 이 실험은 bias만 변할 때 독립 시편 관측이 도움이 될 수 있음을 보여준다.
- D와 C의 차이는 기준 시편 correction이지만 C와 B의 차이는 사건시간 재생과 추세 외삽이 함께 바뀐 결과다. 사건시간 재생만으로 개선되었다고 인과 분리할 수 없다.
- clipping은 레시피 폭을 제한할 뿐 공정 안정성 증명이 아니다. 실제 기준 시편의 bias 전이성/교정 정확도/측정 자원경쟁을 가정했으므로 이를 만족하지 않는 실제 생산에 결과를 일반화하지 않는다.

### 6.6 반증 및 최종 판정 기준

[제안] 다음 조건 중 하나라도 발생하면 해당 후보의 자동 제어 채택을 기각한다.
- future data leakage: 결과 공개 이전 의사결정에 영향을 주거나 과거 actual_recipe를 소급 변경.
- 고정 지연 모드에서 근 검문 실패 또는 stress horizon을 늘릴 때 입력/품질 진폭 발산 및 지속 포화. 확률 지연은 별도 분석.
- holdout paired OOS 차이 구간 상한이 허용 마진보다 큼. 개선이라고 주장하려면 상한 <0. overshoot 및 $TV_u$ 안전 마진, 장기 회복 실패도 별도로 제한.
- 표준 시편이 변하지 않고 제품이 정상인데 측정기만 변한 경우, 불필요한 물리 보정이 실제 품질을 악화.
- 정비/검사 계획 변경으로 좋은 로트 처리율과 승인된 비용/납기 조건이 악화.
- 데이터 출처/라이선스/단위/원본 체크섬 또는 평가 분모가 불분명한 상황에서 실제 공정 개선 주장.

이번 후보 C: OOS 개선과 반대편 overshoot 악화가 공존하고 gauge 반례 실패. **무조건 채택 기각**. D: gauge 반례는 크게 개선하지만 overshoot/입력 변경량/잔여 OOS 및 비용을 고려하면 **검증 후보에 한정**. 외부 실측 기반 delayed-metrology 폐루프 비교 및 현행 TAKT 정책 대비 비교는 **not found**. 실제 현장 허용 마진은 규격·품질 손실과 설비제약으로 결정해야 하며 이 보고서에서 임의 확정하지 않는다.

## 7. 실행 순서 및 빠진 증거

### 7.1 권장 자산 도입 순서(제안)

| 단계 | 입력 증거 | 완료 조건 |
|---|---|---|
| D0 | NIST MPC61/MPC62 | 출처·해시·라이선스 및 반복/일간/차수 오차 회귀 시험; 관측 시각 정렬 |
| D1 | PVD v2, FBK, 기존 BOSCH | 그룹 홀드아웃, 품질 라벨의 분모와 부분 샘플링 오차, 단위/스케일 한계 기록 |
| D2 | Stone Soup / 6절 코드 | 지연/누락/중복/역순/정비 epoch의 causal replay test, 기준 팔 고정 |
| D3 | SMT2020/PySCFabSim | 자원 가용성 및 기준 디스패칭 결과 재현; inspection/maintenance/qualification queue 추가 |
| D4 | PC-Gym/TEP(선택) | 모델 불일치, 외란 유형, 비선형·제약 조건을 추가한 스트레스 테스트 |
| D5 | 별도 확보할 실제 로그 | 동일 제품/챔버, 실제 recipe correction, release timestamp, 교차 계측, 독립 기준, 정비 용량의 paired 실험 |

D0–D4는 서로 보완하는 검증이지 D5를 대체하지 못한다. D5의 공개 데이터는 **not found**. 원천 URL은 각각 아래 최종 권고 매핑 표에 기재한다.

### 7.2 조사에서 확인하지 못한 사항

- 실제 반도체 양산 lot 수준의 전체 recipe command + controller correction history + acquisition/release timestamp + independent reference + maintenance capacity를 동시에 담은 공개 원본: **not found**.
- 실측 지연 분포, 실제 R2R EWMA/dEWMA 튜닝값의 재현 가능한 원시 생산 로그, 실제 공정별 물리 감도 및 독립 검증 계수의 공통 수치: **not found**.
- 공개 PVD의 명시 라이선스 이름, PVD의 raw time-series와 절대 물리척도, 실제 lot별 보정 이력, 다수 파생 GitHub 프로젝트의 명시 코드 라이선스 및 원자료 byte 해시: 위 각 항목에서 **not found**로 표시.
- 자료의 접근 범위: NIST 웹 본문 및 MPC61 ASCII, 대학 SMT2020 공식 페이지/초록, DTU 레코드, Stone Soup 예제 문서, PySCFabSim 페이지를 직접 열었다. PVD v1/v2와 FBK/일부 GitHub 자료는 원제공자 검색 색인으로 읽었으나 재열기/API 실패가 있었다. Elsevier의 PC-Gym 및 TEP 논문 전문 재열기는 403이었다. 유료 전문 확보, 공개 ZIP/CSV의 전체 다운로드와 실측 파일 재추정, 외부 패키지 설치 실행은 수행하지 않았다.
- 6절의 JS는 실제 실행했지만 데이터는 합성이며 실물 환경과 별개다. D가 사용하는 기준 시편의 정밀도 및 주기, 3개 시나리오의 외란·지연·noise·튜닝·규격은 본 보고서의 임의 설계다. 순서 재생과 추세 외삽은 한 팔에서 함께 변화했으며 자원 및 유지보수 동적 비용을 구현하지 않았다.
- 폐루프 안정성의 수학적 검문, 과도응답 성능, 실제 품질, 자원 비용, 실제 외부 공정 전이를 각각 다른 판정으로 보관한다.

## 8. 최종 권고 — 이 시각에서 우리 사례에 바뀌는 것

| 우리 사례에서 바뀌는 결정 | 근거 수준 | 출처 URL(전체 주소) |
|---|---|---|
| 참값과 계측 상태를 독립 객체로 두고 실제 반복·일간 오차 회귀 시험을 추가 | NIST 실측; 다른 공정으로 수치 직접 전이 금지 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm |
| 제품 없이도 계측계의 변화를 감시하는 check-standard stream 및 별도 공개시각 추가 | NIST 실측 사례와 본 보고서 합성 반례 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm ; https://itl.nist.gov/div898/handbook/mpc/section6/mpc626.htm |
| 실제 PVD 결과를 이용해 부분 샘플링/OOS 관측과 wafer·lot 분모 검증 | 실측, 익명화, 명시 라이선스 미확인 | https://zenodo.org/records/23442538 ; https://zenodo.org/records/16881338 ; https://doi.org/10.3233/FAIA251482 |
| 계층 run 그룹 홀드아웃 및 정규화 감도 검증을 별도로 도입 | FBK 실측 집계, 심사 중; BOSCH 파생 코드 | https://github.com/mahshid-amirabgir/phototransistor-virtual-metrology ; https://github.com/ryanlai666/Plasma_Etch_VM |
| 물리 발생시각/공개시각 분리, 역순·누락·중복 재생을 자동 검문 | 독립 상태추정 코드, 합성 시험 | https://stonesoup.readthedocs.io/en/latest/auto_examples/oosm/example_simple_oosm.html ; https://stonesoup.readthedocs.io/en/latest/auto_examples/oosm/KalmanFilterOOSMExample.html |
| EWMA/DOE/PM 이벤트의 저비용 합성 fixture와 별도 안정성 검문 | 교육용 코드 및 선형 안정성 원리 | https://github.com/Nanodevo/plasma-process-toolkit ; https://doi.org/10.1109/TSM.2005.863211 |
| 비교에 검사 큐·정비·engineering lot의 용량 경쟁을 포함 | 공개 fab 인스턴스 및 DES 코드 | https://doi.org/10.1109/TSM.2020.3001933 ; https://p2schedgen.fernuni-hagen.de/downloads/simulation ; https://github.com/prosysscience/PySCFabSim-release |
| 외란/제약/감도 불일치에 대한 재현 시나리오를 확대 | 비반도체 벤치마크, 전이 제한 | https://doi.org/10.1016/j.compchemeng.2025.109363 ; https://github.com/MaximilianB2/pc-gym ; https://doi.org/10.11583/DTU.13385936.v1 |
| 예측 대회 점수를 R2R 안정성 인증으로 오인하지 않음 | 공개 대회의 제거율 예측 목적 및 데이터 제한 | https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; https://zenodo.org/records/23442538 |
| 자동 보정 승격 전 OOS·overshoot·입력 변경량·독립 기준·용량 동시 검문. 실측 전체 로그를 별도 확보 | 본 보고서 6절 자체 실행 + 외부 부분 증거(완전 실측 비교 not found) | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc61.htm ; https://doi.org/10.1109/TSM.2005.863211 ; https://doi.org/10.1109/TSM.2020.3001933 |

