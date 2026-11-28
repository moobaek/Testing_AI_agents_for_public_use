---
id: Q113-webgpt-adjacent
question_id: Q113
domain: logistics
source: webgpt-adjacent
title: 유한 지평 시뮬레이션의 끝 효과 — 열린 주문 · 재공 · 기말 재고를 장부에 넣는 법
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q113 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q113 보완 연구: 이웃 분야가 해결하는 유한기간의 경계 왜곡 — 에너지, 제어, 차량 운영, 임상통계, 경제성 평가

조사일: 2026-11-29. 문헌 범위: 2021–2026년 중심, 필요한 경우 이전 기초 연구 및 표준 포함. 일반 채팅에서 웹 검색과 원문 열람을 실시했으며 Deep Research는 사용하지 않았다.

기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md (master, 읽은 blob SHA 4e45a22bbb6251abdcff0b8f77bd96b738b752b2). 기존 보고서가 다룬 가중 지각의 발생주의 항등식, 일반적 동적계획법, 재고경로계획, 로트 크기 결정, IAS 2, 표준 DES 출력분석, OR-Library, Stockpyl, SimPy는 다시 조사하지 않았다. 이하에서 그 결과를 기초 계약으로만 사용하고, 신규 출처와 타 분야에서 얻는 추가 설계 판단을 중심으로 기술한다.

## 0. 결론: 다른 분야에서 배울 것은 종료 벌금의 크기가 아니라 경계의 의미와 미래 가치의 검증법이다

| 우선순위 | 신규 관점 | TAKT에 추가되는 것 | 근거 수준 |
|---|---|---|---|
| P0 | 강화학습 환경 API | 인위적 채점 중단(truncation)과 실제 과업 종료(termination)를 타입으로 구분. 중단을 상태 소멸로 취급 금지 | 이론 및 실제 API: Pardo 외(2018), Farama(2023), https://proceedings.mlr.press/v80/pardo18a.html ; https://farama.org/Gymnasium-Terminated-Truncated-Step-API |
| P0 | 항공 운항 성과 | 정시 도착·지연·취소·회항을 구분하는 것처럼 주문 상태의 상호배타적 분해, 취소에 의한 분모 조작 방지 | 정부 공개 통계: https://www.transtats.bts.gov/ot_delay/ |
| P1 | 전력망 ESS와 수력 | 기말 보유량 자체가 아니라 다음 시점에 사용할 수 있는 자원의 조건부 한계가치. 고정 잔량, overlap, 동적 가치함수를 구분해 비교 | 공개 구현·조건부 실증: https://docs.pypsa.org/v1.0.1/examples/rolling-horizon/ ; https://docs.pypsa.org/v1.2.2/examples/water-value/ ; https://doi.org/10.1016/j.apenergy.2025.126785 |
| P1 | 승차공유·전기차 배차 | 트럭이 남겨진 위치·잔여 운행 가능 시간·화물·향후 수요의 가치. 실제 미래를 알고 하는 비교와 실시간 정책 분리 | Kullman 외(2022), Pouls 외(2025), https://doi.org/10.1287/trsc.2021.1042 ; https://doi.org/10.1007/s10479-022-04560-3 |
| P1 | 의료 임상통계 | 완료된 작지만의 평균 대신 고정 추적길이의 미완료 시간 곡선과 경쟁 사건별 분해. 예측 없이 측정할 수 있는 구간과 외삽을 분리 | Mozumder 외(2021), Gao 외(2025), https://doi.org/10.1186/s12874-021-01213-0 ; https://doi.org/10.1002/sim.70012 |
| P1 | 경제 MPC | 종료 비용과 법적·물리적 후속 실행 가능성의 분리. 끝에서 안전하게 이어갈 수 없는 상태를 싼 상태로 보지 않음 | McAllister(2024), 충분조건의 정리: https://doi.org/10.1016/j.ifacol.2024.09.029 |
| P1 | 의료 DES | 초기 상태 이력의 재구성(preloading)과 워밍업을 구분. 주기적으로 변하는 수요에 맞춰 비교 | ISPOR-SMDM(2012) 지침, https://www.valueinhealthjournal.com/article/S1098-3015(12)01658-0/fulltext |
| P2 | 공공투자 경제성 평가 | 잔존 편익·부채·폐쇄 비용을 포함하되 계속운영 가치, 자산 처분 수입, 이미 차감된 감가를 중복 합산하지 않음 | HM Treasury(2026), USDOT(2023/2024), https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026 ; https://www.transportation.gov/sites/dot.gov/files/2023-12/Benefit%20Cost%20Analysis%20Guidance%202024%20Update.pdf |

핵심 구분: (i) 이미 발생한 비용의 정정은 필수이며 학습의 문제가 아니다. (ii) 경계 이후 아직 발생하지 않은 비용·편익은 별도 추정 대상이다. (iii) 운영 자체가 끝나는 계약과 계속운영을 평가하기 위해 잠깐 멈춘 실험의 종료 상태는 다른 가치를 가진다. (iv) 추가 비용을 통해 모든 정책의 순위를 언제나 올바르게 복원할 수 있다는 보장은 없다. 어떤 이후 운영을 가정했는지 명확해야 하고, 정확한 미래가치를 모르므로 독립 후속 실행에 대해 반증 가능한 방법을 선택해야 한다. 이는 위 문헌을 본 프로젝트에 연결한 설계 판단이다.

실제 자동차 OEM의 종료비용 단가, 부품별 salvage율, 적정 워밍업·쿨다운 일수, 새 정책에 대한 실험 결과는 not found. 내부 00-PROJECT-BRIEF.md의 수치는 프로젝트 내부 잠정치이며 공개 URL은 not found. 이 연구에서는 코드 수정, 실제 판 실행, 새 비용 개선율 측정을 하지 않았다.

## 1. (a) 의사결정 대상과 정보 경계: 실제 종료인지 측정 종료인지 먼저 정한다

### 1.1 같은 시각에 세 가지 질문을 혼합하지 않는다

사용자 조건: 공급사–허브–부품공장–조립공장 네트워크, 시간 간격 30초, Leipzig의 H=24,780틱(8.604일, 내부 자료와 단위 환산). 비용 최소화, 정시율 및 법규 제약을 비교하는 짝 실험이다. 내부 자료 외 공개 URL: not found.

| 평가 질문 | 정보와 경계 | 옳은 종료 가치 |
|---|---|---|
| 8.6일 동안 실제 공장 운영이 영구 종료되는 경우 | 폐쇄일을 정책도 알 수 있음. 계약 잔여 의무, 처분 시장, 복구 비용이 있음 | 실현 가능한 처분수입 차감 + 정리·불이행 비용 |
| 계속운영 공장을 8.6일 관찰한 경우(기본 가정) | 채점 H는 외부 평가기의 정지 신호. 근무교대·발주 달력은 관측 가능하나 인위적인 H는 정책에 넘기지 않음 | H 이후 조건부 운영 부담 또는 편익 |
| 다음 배차 결정을 내리기 위한 짧은 lookahead L | 지금의 공장·차량 상태와 알려진 작지, 공개된 예보만 이용 | 예상 미래가치, 미래 실행 가능성 및 예측 오차 포함 |

근거: Pardo, Tavakoli, Levdik, Kormushev(2018), ICML, PMLR 80:4045–4054, https://proceedings.mlr.press/v80/pardo18a.html ; Farama Foundation(2023), https://farama.org/Gymnasium-Terminated-Truncated-Step-API ; McAllister(2024), https://arxiv.org/html/2408.15743v1 . 첫 행의 폐쇄가 실제인지 여부는 연구자가 단정할 수 없으므로 TAKT의 기본값을 둘째 행으로 제안한다.

정책의 선택 \(a_t=\pi(\mathcal F_t)\)에서 \(\mathcal F_t\)는 시각 t까지 관측 가능한 작업·설비·자재·트럭·교대 정보 및 당시 생성된 예보를 포함한다. 시뮬레이터 내부에서 미리 생성한 난수열, 평가 종료 시각의 실제 주문 성과, 이후 실제 수요는 \(\mathcal F_t\)에 포함하지 않는다. 완전예지 벤치마크에는 의도적으로 더 많은 정보를 주되 결과와 실행정책을 별도 표시한다. 실제 수요에 대한 정보 우위로 얻은 점수를 정책 실력으로 계산하면 안 된다는 설계는 전력망과 차량 운영의 비교 방법에서 도출했다. https://docs.pypsa.org/v1.0.1/examples/rolling-horizon/ ; https://doi.org/10.1287/trsc.2021.1042 .

### 1.2 신규 종료 상태 스키마

TAKT에 대한 제안. 실제 현행 필드 존재 여부는 not found. 프로젝트 브리프에 따르면 재고는 노드·품목별 단일 수량으로 관리하므로 물리적 로트 식별자를 임의로 요구하지 않는다.

| 그룹 | 평가기에서 필요한 최소 정보 | 필요한 이유/참고 |
|---|---|---|
| boundary | reason, terminated, truncated, boundary_tick, business_calendar, known_schedule_version | 종료 이유와 남은 물리 상태 분리; https://farama.org/Gymnasium-Terminated-Truncated-Step-API |
| order | original_order_id, release, due, q, completed, remaining, completion_tick, cancellation_reason | 고정 코호트와 경쟁 사건; https://doi.org/10.1186/s12874-021-01213-0 |
| inventory | plant/item, free, reserved, accessible_at, known_future_receipts | 물리량과 이용 가능한 자원의 가치 차이; https://docs.pypsa.org/v1.2.2/examples/water-value/ |
| WIP | batch_id, process_stage, remaining_work, next_required_inputs, expected_release | 미래 가용량의 시점·완료 의무; https://www.valueinhealthjournal.com/article/S1098-3015(12)01658-0/fulltext (환자 경로 유추) |
| trucks | location, route, payload, dock queue, residual trip, legal driving/rest counters | 위치와 이후 서비스 가능량; https://doi.org/10.1287/trsc.2021.1042 (자동차 화물 법규는 내부 조건) |
| ledger | opening accrued debt, observed operating cost, observed late cost, tail estimate, realized tail, salvage/capital account | 실현 비용과 미래가치 분리; https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026 |
| reproducibility | snapshot_hash, policy_hash, demand stream id, cutoff reason, RNG state / source keys | 관측 시점 변경에도 동일 경로의 실험 가능; https://arxiv.org/abs/2407.17032 (API 재현성 취지) |

## 2. (b) 기계학습: 종료를 API 차원에서 구별하고 가치를 이어 붙인다

### 2.1 기초 이론에서 2022–2025년 구현 표준으로

Pardo 외(2018)의 공헌은 고정 길이 에피소드가 언제 실제 MDP의 일부인지, 언제 훈련 편의를 위한 중단인지 구별한 것이다. 실제 기간이 문제의 일부라면 남은 시간도 상태가 되어야 한다. 계속운영 과업의 중단이라면 중단 시점 상태에서 미래 가치 추정을 이어야 한다. https://proceedings.mlr.press/v80/pardo18a.html .

Gym 0.26부터 Gymnasium으로 계승된 step API는 과거의 done 하나를 terminated와 truncated로 분리했다. Farama Foundation, 2023-10-27, 기술 설명과 구현 규약: https://farama.org/Gymnasium-Terminated-Truncated-Step-API ; https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ . Towers, M. 외(2024), arXiv:2407.17032, “Gymnasium: A Standard Interface for Reinforcement Learning Environments”, https://arxiv.org/abs/2407.17032 ; 소프트웨어 v1.2.3(2025-12-18) 보존본 https://zenodo.org/records/17979831 . 논문/프리프린트와 실제 라이브러리 규약을 구별한다.

비용 최소화 표기로 변환한 1단계 목표식:

$$
y_t=c_t+\gamma(1-e_t)V_\rho(s_{t+1}),
\qquad e_t=\mathbf1\{\text{true terminal}\}.
$$

\(c_t\): 단계 비용(비용단위), \(\gamma\): 단계당 할인인자, \(V_\rho\): 기준 후속 정책 \(\rho\)의 조건부 미래 비용(비용단위). 실제 마지막 물리적 종료에서 지불해야 할 비용은 \(c_t\)에 포함하거나 별도 종료값으로 추가하며, 이후 미래비용은 0이다. 외부 중단 \(z_t=1\)에서 \(e_t=0\)이면 상태 가치가 남는다. RL에서 보상 최대화로 쓰던 원래 식을 비용 최소화에 맞춰 바꿨다. 최적 Q를 학습한다면 다음 상태에서 허용 조치에 대한 min을 취할 수 있으나, 정책 비교에는 같은 \(\rho\)의 값이 더 해석하기 쉽다. 근거: 위 Gymnasium 문서와 ICML 논문.

### 2.2 누락의 전파를 보는 합성 시험

다음은 출판 실험 수치가 아니라 차이를 보이기 위한 계산 예시. \(\gamma=1\), H 직전 1틱에 각 정책이 5의 비용을 쓴다. A는 H에서 실제로 완료한 상태이며 이후 부담이 0, B는 H에서 미완료 상태를 남기며 기준 후속 비용이 30이다.

| 팔 | 직전 비용 | 잘못된 done 처리 | 올바른 상태 구분 |
|---|---:|---:|---:|
| A | 5 | 5 | 5 |
| B | 5 | 5 | 35 |

이 값은 실제 TAKT 단가가 아니다. 비용 차이가 이전 결정까지 역전파되므로 잘못된 종료 처리는 채점뿐 아니라 이후 배차 점수 학습에도 영향을 줄 수 있다. 가치를 이어 붙인다고 정확한 미래가치가 자동으로 생성되는 것은 아니다. https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ .

### 2.3 전이의 한계

- 환경 API의 분리는 그대로 전이 가능하다. 인위적으로 H를 변경한 동일 이벤트 로그에서 terminated 상태가 생기면 실패로 본다.
- RL 도입 자체는 필요 없다. 이미 발생한 지각비의 누락은 장부 항등식으로 고친다. RL은 이후의 부담만 추정한다.
- 고정 H가 계약에 실제 포함되면 잔여시간을 숨기는 것이 오히려 잘못이다. 게임의 진짜 목표가 유한기간인 경우에도 계약 종료 후 정산 의무가 있다면 그것을 명시해야 한다.
- 신경망의 값은 검증된 비용이 아니다. 학습 데이터가 기준정책의 정상 상태에 편중되면 고갈·대량 미결·교착 상태의 값은 별도 검증해야 한다. 직접적인 TAKT 추정오차의 실측 범위: not found.

근거: Pardo 외(2018), https://proceedings.mlr.press/v80/pardo18a.html ; Farama(2023), https://farama.org/Gymnasium-Terminated-Truncated-Step-API ; 다음 절의 Han & Heo(2025), https://doi.org/10.1016/j.apenergy.2025.126785 . 위 네 항목은 전이 판단이다.

## 3. 전력·수력: 기말 재고의 그림자가격은 미래 부족 회피 가치다

### 3.1 저장된 에너지의 기말 고갈 문제

전력 배차의 저장장치 상태에 관한 단순 모델:

$$
E_{k+1}=\eta_{\rm stand}^{\Delta h}E_k+
\Delta h(\eta_c P^c_k-P^d_k/\eta_d),
\qquad 0\le E_k\le \bar E.
$$

\(E\): MWh, \(P^c,P^d\): 충전·방전 MW, \(\Delta h\): 시간(h), \(\eta_c,\eta_d\): 변환효율, \(\eta_{\rm stand}\): 시간당 잔류 비율. 이는 PyPSA 저장장치 형태를 단순화한 식으로 유입·spill은 생략했다. 참조: https://docs.pypsa.org/v1.0.1/user-guide/optimization/storage/ ; 공개 재현 예제 https://docs.pypsa.org/v1.0.1/examples/rolling-horizon/ .

비용 최소화에서 기말 에너지의 가치가 \(v_H\)(비용단위/MWh)라면 다음과 같이 모델링할 수 있다.

$$
\min \sum_{k=0}^{H-1}g_k-\underbrace{v_HE_H}_{\text{잔존 사용가치}},
$$

또는 \(E_H\ge E^*\)라는 종료 제약을 사용한다. 음의 terminal cost는 추가 저장량이 향후 비용을 절감하는 경우의 부호다. 실제 물리적 한계와 용량, 저장비를 포함해야 한다. 같은 양의 저장량도 미래 가격·시각에 따라 가치가 달라진다. 출처: Han & Heo(2025), https://doi.org/10.1016/j.apenergy.2025.126785 ; PyPSA의 water value 예제 https://docs.pypsa.org/v1.2.2/examples/water-value/ .

### 3.2 2025년 공개 예제: horizon을 늘린 것만으로 문제가 해결되지 않는다

PyPSA contributors, v1.0.1 공식 문서, 2025-08-18/2025-10-10 표기. https://docs.pypsa.org/v1.0.1/examples/rolling-horizon/ . 제한된 예측기간의 전력 공급 최적화이며 미래 예측 오차는 넣지 않은 예제다. 다음 값은 문서의 공급량 표와 추가 grid 운영비 표를 발췌·반올림한 것이며, 자동차 물류 개선율이 아니다. 추가 비용의 단위는 문서에서 운영비 차이를 1,000으로 나눈 값(통화 천 단위)이다.

| 방법 (horizon h, overlap h) | 외부 grid 공급량(MWh) | 완전예지 대비 추가 grid OPEX(천 통화단위) |
|---|---:|---:|
| 완전예지 | 323.81 | 0 |
| (12,0) | 486.27 | 24.37 |
| (24,0) | 377.01 | 7.98 |
| (24,2) | 395.41 | 10.74 |
| (28,4) | 365.57 | 6.26 |
| (36,12) | 365.57 | 6.26 |
| (48,24) | 365.57 | 6.26 |

동일 자료 안에서도 24시간 창에 2시간 overlap을 넣었을 때 0시간 overlap보다 추가 비용이 증가했다. 따라서 overlap이 커지면 어떤 시스템에서도 무조건 좋아진다는 일반화는 불가하다. 마지막 세 방법은 이 지표에서 같지만 완전예지보다 여전히 열등하다. TAKT에서 L을 늘리는 실험은 종료가치 함수와 별도 팔로 평가한다. 완전예지와 실시간 가능한 기준은 별도 이름으로 기록한다. 출처 동일: https://docs.pypsa.org/v1.0.1/examples/rolling-horizon/ .

### 3.3 2025–2026년 직접적 진전: 학습 종료가치와 수력의 한계가치

Dongho Han, Seongmin Heo(2025), “End-effect mitigation in renewable energy systems with energy storage using value function approximation of terminal energy level”, Applied Energy 401, 126785, 2025-12-15. 출판사: https://doi.org/10.1016/j.apenergy.2025.126785 ; 저자 소속기관: https://pure.kaist.ac.kr/en/publications/end-effect-mitigation-in-renewable-energy-systems-with-energy-sto/ .

논문이 보고한 구조: 두 단계 확률계획(2SSP)에서 재생에너지·가격 변동을 고려하고 선형/신경망 가치함수 근사를 순차적으로 갱신한다. 고정 종료 제약, rolling horizon, 정적 가격과 비교했다. 저자들은 테스트에서 이익 개선을 보고했다. 다만 이번 열람에서 출판사 전문은 403이었고 초록과 검색에 노출된 본문 일부만 확인했으므로 월별 이익 증가율·학습 횟수·모형 계수·코드 공개 조건은 not found. 실험은 한 달 단위 평균 일일 이익을 평가하고 8월·10월을 사례로 사용한 것으로 공개 발췌에서 확인된다. https://www.sciencedirect.com/science/article/pii/S0306261925015156 . TAKT는 방법의 비교 구조만 채택할 후보이며 정량 성과를 인용해 보장하지 않는다.

2026년 PyPSA v1.2.2 water value 공개 예제(문서 표기 2026-02-05/06)에서는 3시간 간격의 1년 전력망, 15일씩의 근시안 운영 창, 단일 bus, 고정 용량, 수소 저장장치, 가스 발전을 구성한다. 초기 수소 에너지 500,000 MWh, 용량 2,000,000 MWh, 가스 한계비용 \(80+0.01g\) €/MWh, \(g\)는 발전 MW. 예제 코드의 발전 운영비 출력(백만 유로)을 정리했다. https://docs.pypsa.org/v1.2.2/examples/water-value/ .

| 팔 | 연간 발전 운영비(백만 EUR) | 정보 가정 |
|---|---:|---|
| 1년 완전예지 | 1160.081 | 전체 실제 입력을 안다 |
| 15일 근시안 | 1337.338 | 짧은 창 |
| 근시안 + 시간별 water value | 1160.081 | 완전예지 해에서 도출한 가치 |
| 근시안 + 평균 water value | 1179.384 | 예제에서 연간 완전예지 평균값 사용 |

위 표는 해당 공개 예제의 계산 결과다. 15일 창의 추가 비용은 완전예지 대비 약 15.28%, 평균 water value 팔은 약 1.66%이다(표의 값에서 직접 계산). 평균값 역시 같은 연간 완전예지 해에서 유래했으므로 새 연도에 대한 순수한 외부 예측 성능을 입증하는 실험은 아니다. TAKT에서는 교사(oracle)를 훈련 시드에만 사용하고 보류 판의 실제 미래를 가치 추정에 쓰지 않아야 한다. 해당 예제의 Gurobi 사용 설정과 데이터 의존성 때문에 공개 문서만으로 무조건 동일 실행 가능한 환경이라고 단정할 수 없다. 출처 동일.

### 3.4 수력발전의 SDDP: 상태의 단위별 가치, 이산 물류에 바로 적용할 수 없는 이유

Oscar Dowson, Lea Kapelevich(2021, 온라인 2020), “SDDP.jl: A Julia Package for Stochastic Dual Dynamic Programming”, INFORMS Journal on Computing 33(1):27–33, https://doi.org/10.1287/ijoc.2020.0987 . Oscar Dowson(2020), Networks 76(1):3–23, policy graph 방법, https://doi.org/10.1002/net.21932 . 공식 설명 https://sddp.dev/ . SDDP의 핵심은 볼록 다단계 확률문제의 후속 비용에 대한 절단평면 근사다.

$$
\widehat V_h(x)=\max_{j\in\mathcal C_h}(\alpha_{hj}+\beta_{hj}^{\top}x).
$$

\(h\): 단계 또는 계절/교대, \(x\): 단계 사이에 보존되는 자원 상태 벡터, \(\alpha\): 비용단위, \(\beta\): 상태 단위당 비용 기울기. 비용 최소화에서 적절한 볼록성·쌍대 조건 아래 유효한 지지 평면으로 미래 비용의 하계 근사를 만든다. 하나의 재고에 대한 \(-\partial V/\partial x\)는 추가 재고가 절약하는 한계비용을 의미할 수 있다. 근거: https://sddp.dev/stable/examples/Hydro_thermal/ ; https://sddp.dev/ . 비볼록 정수 문제 전체에 동일한 하계/수렴 보장을 적용하지 않는다.

공식 수력 예제(2026-07-27 생성 문서): 3계절 순환, 수량 상태 5–15 단위, 단계 할인인자 0.95, 유입·수요 3개 조합 동확률. 100회 정책 시뮬레이션의 첫 단계 화력 평균 1.76 단위, \(x=10\)에서 값 233.55198 및 기울기 −0.66027을 출력한다. 이것은 합성 교육 예제의 수치로, 수력 시장 실측값도 아니고 자동차 부품 가치도 아니다. https://sddp.dev/stable/examples/Hydro_thermal/ .

TAKT에서 전이할 수 있는 것은 여러 품목·노드·교대별 후속 비용을 구조화하고 상태 변경의 경제적 가치를 계산하는 방식이다. 바로 전이할 수 없는 것은 단일 연속 저장량의 볼록 가치 및 할인율이다. TAKT에는 BOM의 동시 필요조건, 정수 배치, 도크 경합, 운전·휴식 제한이 있으므로 원래 DES의 가치함수가 볼록이거나 미분 가능하다고 가정할 수 없다. 제한된 유체화/선형화 물류 모형을 만들면 SDDP나 LP 쌍대값을 후보로 사용할 수 있지만 원래 DES에 대한 보장 여부는 not found.

### 3.5 TAKT에 맞는 한계가치 및 BOM 상호작용의 실험식

다음 수식은 이웃 분야에서 영감을 얻은 신규 제안으로 실제 계산 결과가 아니다. 상태 s에서 합법적으로 추가된 품목 k의 재고량 \(\delta_k\)개를 가진 일관된 상태를 \(s+\delta_k\)라고 쓰고, 공통 후속 정책의 미래비용 \(F^\rho\)를 사용한다.

$$
v_k(s;\delta_k)=\frac{F^\rho(s)-F^\rho(s+\delta_k)}{\delta_k}.
$$

단위: 비용단위/개. 품목 하나를 외부에서 무상 생성하는 실행은 정책 비용 비교가 아니다. 이는 한계가치 계측용 반사실이며 실제 조치의 구매·운송·보유 비용은 따로 포함한다. 물리적으로 일관된 스냅샷에서 해당 물량이 어디에서 왔는지 명시한다. \(\delta_k\)는 배치 또는 현실적으로 가능한 수량 변화이며 임의로 미분을 가정하지 않는다.

두 품목의 보완성을 측정:

$$
D_{ab}(s)=F^\rho(s+\delta_a)+F^\rho(s+\delta_b)
-F^\rho(s+\delta_a+\delta_b)-F^\rho(s).
$$

단위: 비용단위. 양수이면 함께 추가할 때 개별 절감액의 합보다 더 큰 절감이 발생한다. 합성 예: A와 B가 모두 1개 있어야 배치가 시작되고, 둘 다 없으면 미래 정지 비용 100, 한 쪽만 추가해도 100, 양쪽을 추가하면 0이라고 가정한다. \(D_{ab}=100+100-0-100=100\). 두 개별 한계가치는 0인데 결합 가치가 100이다. 반대로 중복 대체 가능한 품목·차량에는 음수 상호작용도 가능하다. 단일 품목 salvage 합산으로 완전히 해결할 수 없다는 반례다. 수치는 합성 예이며 근거가 되는 한계가치 개념: https://docs.pypsa.org/v1.2.2/examples/water-value/ ; https://sddp.dev/stable/examples/Hydro_thermal/ . BOM 제약은 내부 프로젝트 조건.

추천 특징량은 현 재고 외에 다음 배치에 대한 완비 kit 수, 가용시각을 고려한 kit 수, 미납의 age별 가중 수량, 예약 재고, WIP 잔여시간, 도착예정 운송량과 부족 노드의 차량 공급을 포함한다. 완비 kit의 단순 상한:

$$
K_{n,j}(s)=\min_{k:b_{jk}>0}\left\lfloor \frac{I^{\rm free}_{n,k}}{b_{jk}}\right\rfloor.
$$

\(j\): 제품/배치 종류, \(b_{jk}\): 배치당 필요한 부품 개수, \(I^{\rm free}\): 예약을 제외하고 실제 이용 가능한 개수. 공통 재고를 공유하는 여러 제품에 대해 각 \(K_{n,j}\)를 합산하면 가용량을 이중 계산할 수 있다. 정확한 다품종 계획은 물량 배정 제약을 가져야 한다. 이 식은 내부 BOM 가정의 직접 유도이며 해당 차량 공장용 공인 식은 not found.

## 4. 차량 서비스 운영: 남은 트럭의 위치와 준비 상태를 자산으로 평가한다

### 4.1 2021–2025년의 실증

Nicholas D. Kullman, Martin Cousineau, Justin C. Goodson, Jorge E. Mendoza(2022, 온라인 2021), “Dynamic Ride-Hailing with Electric Vehicles”, Transportation Science 56(3):775–794, https://doi.org/10.1287/trsc.2021.1042 ; 저자 페이지 https://martincousi.github.io/publication/dynamic-ridehailing/ . 실시간 배차·충전·재배치의 미래 가치를 신경망 Q로 근사하고, 재최적화 정책 및 Benders 기반 완전정보 상계와 비교했다. Manhattan 실제 데이터 유래 인스턴스의 성능 우위 및 규모 확대 가능성을 보고했으나 전문 정량 표를 확인하지 못했으므로 효과 크기는 not found. 출처의 범위는 초록 수준이며 완전정보 비교를 실제 운용정책으로 혼동하지 않는다.

Martin Pouls, Nitin Ahuja, Katharina Glock, Anne Meyer(2025, 온라인 2022-02-16), “Adaptive forecast-driven repositioning for dynamic ride-sharing”, Annals of Operations Research 350:235–268, https://doi.org/10.1007/s10479-022-04560-3 . 이 연구는 현재 차량 배치·수요 예보를 받아 빈 차량을 재배치하는 혼합정수계획을 제안하고, Hamburg/New York City/Manhattan/Chengdu 데이터 기반 시뮬레이션에서 반응형 기준 REACT보다 요청 거절률을 평균 약 3.5%p 낮췄다고 보고한다. 완전 예보와 단순 예보를 구별한다. 해당 수치가 실제 화물 OTIF의 개선량이라는 의미는 아니다.

추가 최근 논문: Yunping Huang, Nan Zheng, Zheng Huang, Enming Liang, Shu-Chien Hsu, Renxin Zhong(2025), Transportation Research Part C 178, 105217, “Data-driven optimization for ride-sourcing vehicle dispatching and relocation under demand and travel time uncertainty”, https://doi.org/10.1016/j.trc.2025.105217 . 교통량에 따른 이동시간 추정과 데이터 기반 ADP를 연계한다는 공개 초록·하이라이트를 확인했다. 전문 및 수치 재현은 not found. 운행시간의 조건부 미래 분포가 가치 계산의 입력이라는 연구 방향의 근거로만 사용한다.

### 4.2 후결정 상태(post-decision state)를 설계한다

우리 사례용 유도식:

$$
s_t^a=f_{\rm commit}(s_t,a_t),\quad
Q^\rho(s_t,a_t)=c_{\rm commit}(s_t,a_t)+
\mathbb E[c_{\rm later}+V^\rho(s_{t+1})\mid s_t^a].
$$

\(s_t^a\): 트럭에 노선·화물·자원 예약을 확정한 직후, 그 이후 불확실 사건을 알기 전의 상태. 비용 항목 \(c_{\rm commit}\)과 \(c_{\rm later}\)는 서로 겹치지 않으며 후자는 다음 상태까지 실제 실행 비용이다. 이 식은 차량 배차 미래 가치의 프로젝트용 분해다. 출처: https://doi.org/10.1287/trsc.2021.1042 ; https://doi.org/10.1007/s10479-022-04560-3 .

스냅샷 평가에서 모든 트럭이 같은 1대라고 가정하지 말고, 상태 벡터 \(z_{m}=(l_m,\tau_m^{drive},\tau_m^{rest},q_{mk},ETA_m,\mathrm{dock}_m)\)를 사용한다. \(l_m\): 위치, \(\tau\): 틱 단위의 운전가능시간·휴식 상태, \(q_{mk}\): 적재 개수, ETA: 도착예정 틱, dock: 대기·예약 상태. 다음 배치의 법적 출발 가능시각과 필요한 운행을 함께 계산한다. 법규 수치 자체는 이번 보고서의 외부 연구 대상이 아니며 기존 엔진 제약을 그대로 유지한다.

유한한 미래 시나리오 \(\omega\)에 대해 두 스냅샷 비용을 비교할 때 실제 운행할 수 있는 정책의 값과 전체 미래를 미리 아는 최적 계획을 구별한다. 비용 최소화 문제에서 동일한 물리 제약·기간·종료 계약을 가지며 미래정보만 추가된 경우, 다음 부등식은 허용 정책집합의 포함관계에서 도출된다.

$$
\mathbb E_\omega[\min_{a\in\mathcal A_{\rm clairvoyant}(\omega)} C(a,\omega)]
\le \min_{\pi\ {\rm nonanticipating}}\mathbb E_\omega[C(\pi,\omega)]
\le \mathbb E_\omega[C(\rho,\omega)].
$$

완전예지 해를 실제로 최적화했을 경우 왼쪽은 비용 하계다. 시간제한 내 얻은 임의 해의 비용은 하계가 아니며, 최적화기가 제공하는 유효 하계를 별도 확인해야 한다. 또한 A/B 상태 각각에 대한 하계를 빼면 A/B 비용 차이의 하계가 자동으로 되지 않는다. A의 비용 구간 \([L_A,U_A]\), B의 비용 구간 \([L_B,U_B]\)을 알고 있다면 차이의 유효 구간은 \([L_B-U_A,U_B-L_A]\)이다(대수적 유도). 근거가 되는 비교 구조: Kullman 외, https://doi.org/10.1287/trsc.2021.1042 .

이 방법은 전역 최적 DES oracle이 없더라도 장기 정책 기준과 명확히 구별되는 낙관적 비교선을 제공한다. 다만 차량 인원수·수익 구조·승객 거절 여부와 달리 자동차 부품의 납품 효과는 여러 단계에 걸쳐 나타나고 특정 품목이 없으면 배치 전체를 멈출 수 있으므로 승객당 수익, 차량당 단순 보상, 위치 단독 가치함수를 그대로 복제하지 않는다.

## 5. 제어공학: 기말 값과 기말 실행가능성은 별개다

### 5.1 경제 모델예측제어의 terminal ingredients

Robert D. McAllister(2024), “Inherently Robust Economic Model Predictive Control Without Dissipativity”, IFAC-PapersOnLine 58(18):188–193, NMPC 2024, https://doi.org/10.1016/j.ifacol.2024.09.029 ; 읽은 저자 원문 HTML https://arxiv.org/html/2408.15743v1 . 특정 정상상태와 연속 동역학·비용, 닫힌/유계 집합 등에 관한 조건 아래 terminal set과 terminal cost를 설계하여 작은 외란에 대한 반복 실행 가능성과 경제적 강건성을 보인다. 엄격한 dissipativity를 요구하지 않는 충분조건 연구라는 점이 최근 진전이다.

설계 원리의 단순화: \(x_{t+1}=f(x_t,u_t)\), \(X_f\)는 안전한 종료 영역, \(\kappa_f\)는 그 안에서 허용되는 후속 제어. 특정 기준상태의 평균 단계비용 \(\ell_s\)를 빼면 다음 형태의 감소조건을 검토할 수 있다.

$$
x\in X_f\Rightarrow f(x,\kappa_f(x))\in X_f,
$$
$$
V_f(f(x,\kappa_f(x)))-V_f(x)
\le -\ell(x,\kappa_f(x))+\ell_s.
$$

\(V_f\): 미래 경제비용의 함수, \(\ell\): 단계당 비용, \(\ell_s\): 기준 운용의 단계당 비용. 출처: 위 저자 원문 3–4절의 terminal design. 논문의 완전한 강건성 정리에는 추가 제약·연속성·Lyapunov 함수 조건이 있다. 위 두 식만으로 TAKT의 안정성을 증명했다고 해서는 안 된다.

### 5.2 물류에서는 안전 영역을 복구가능성 검사로 대체한다

우리 DES에 대한 제안. 종료 시 모든 작지를 반드시 완료하거나 모든 차량을 허브로 복귀시키는 제약은 정상 운영을 훼손할 수 있다. 실제 금지해야 할 상태(법적 운행 불가를 무시함, 물리 재고 음수, 모순된 예약, 회복 불가능 교착)와 정상적이지만 다음 교대에 부담을 남기는 상태를 구별한다.

$$
\mathcal R_{K,\rho}(s)=\mathbf1\{\rho\text{로 }K\text{틱까지 법규·물량 보존·안전 제약을 만족하고, 사전 정의된 복구 기준 충족}\}.
$$

\(\rho\): 합법적인 기준 후속 정책. 유한 K의 검사 실패가 물리적으로 모든 정책에서 복구 불가능하다는 증명은 아니다. 기준정책 한계인지, 실제 교착인지 따로 분류한다. 반복 가능한 복구 판정은 다음 세 상태로 기록한다.

| 결과 | 장부 처리 |
|---|---|
| 법규 위반 또는 상태 불변량 파손 | 점수와 독립된 유효성 실패 |
| 기준 후속 정책에서 회복 가능 | 미래비용을 측정하고 나머지 지표와 비교 |
| K 내 미해결이나 다른 합법적 정책 가능성 미확인 | 미해결, 경제 승인을 보류. 임의 무한 비용이나 0으로 대체하지 않음 |

MPC 이론의 invariant set을 실제 이산 사건 네트워크에 바로 적용할 수 있는 검증법, 고정 K로 전 판의 복구를 보장하는 값: not found. 차용할 것은 지속가능한 후속 정책이 존재하는가라는 질문이다. https://arxiv.org/html/2408.15743v1 .

## 6. 통계와 의료: 미완료 시간을 관측 가능한 방식으로 비교하고 시작 상태를 복원한다

### 6.1 임상시험의 제한평균 생존시간(RMST)

Sarwar I. Mozumder, Mark J. Rutherford, Paul C. Lambert(2021), BMC Medical Research Methodology 21:52, “Estimating restricted mean survival time and expected life-years lost in the presence of competing risks within flexible parametric survival models”, https://doi.org/10.1186/s12874-021-01213-0 ; 원문 https://link.springer.com/article/10.1186/s12874-021-01213-0 (식 6, 8, 11).

원래 시간-사건 문제에서 사건까지 시간 T의 생존함수를 \(S(u)=\Pr(T>u)\)라 하면,

$$
\mu(\tau)=\mathbb E[\min(T,\tau)]=\int_0^\tau S(u)\,du.
$$

\(\tau\)는 사전 고정 추적길이, 단위는 원래 시간단위다. 비례위험을 가정하지 않아도 해석 가능한 제한기간 요약량이다. 서로 배타적인 종결 사건 \(k\)의 누적발생함수 \(F_k(u)\)가 있으면 \(S(u)=1-\sum_kF_k(u)\), 사건별 적분량은 \(\int_0^\tau F_k(u)du\). 의료의 생명년 손실과 제조의 지각비는 동일한 가치판단이 아니며 수학적 구조만 전이한다.

Xiyuan Gao, Tianmeng Lyu, Menghao Xu, Lisa V. Hampson, Yan Du, Renxin Lin, Nigel Yateman, Lu Tian, Jianguo Sun(2025), “RMST for Interval-Censored Data in Oncology Clinical Trials”, Statistics in Medicine 44(5):e70012, https://doi.org/10.1002/sim.70012 ; https://pubmed.ncbi.nlm.nih.gov/39921572/ . 혼합된 우측 및 구간 검열을 고려하는 RMST 추정 연구다. 공개 초록에서는 정기 관측 사이에 실제 진행 시점이 존재한다는 점을 모델링하여 단순 관측구간 우단 대입보다 정확한 추정 사례를 보고한다. 전문 정량 범위는 not found. TAKT는 30초 틱의 실제 이벤트가 남아 있다면 구간 검열 추정기를 쓰지 않아도 된다. 주기별 센서 스냅샷만 있을 때에는 이벤트 구간을 기록하는 것이 전이 가능한 아이디어다.

### 6.2 새로운 보조 지표: 동일한 추적 시간으로 코호트의 미완료 부담을 비교

기존 보고서의 절대 H까지 발생한 지각비와는 별개의 진단 지표다. 기준 외생 주문 목록에서 납기 집합 \(\mathcal D\)를 사전에 고정하고, 모든 주문을 납기 후 동일한 \(\tau\)틱까지 관측할 수 있는 경우를 먼저 생각한다. \(T_i=(C_i-d_i)^+\), \(w_i=q_ip_i\) 또는 비용과 무관한 주문 수/수량 가중치. 취소 주문은 서비스 완료가 아니므로 이 지표의 C를 무한으로 취급(또는 계약상 취소 상태 별도 보고)하고, 실제 계약 위약금에 이 지표를 그대로 대입하지 않는다.

$$
\widehat S_w(u)=
\frac{\sum_{i\in\mathcal D}w_i\mathbf1(T_i>u)}
{\sum_{i\in\mathcal D}w_i},\quad
M_w(\tau)=\sum_{u=0}^{\tau-1}\widehat S_w(u).
$$

정수틱에서 \(M_w=\sum_i w_i\min(T_i,\tau)/\sum_iw_i\). 단위는 틱(평균 미완료 시간), \(\widehat S_w\)는 무차원이다. 분모 0이면 NA. 비용 가중치를 사용하면 \(M_w\sum_iw_i\)는 고정 추적 구간에 대한 제한 지각 부담(비용단위)과 대응한다. 다만 이 구간은 각각 납기 \(d_i\)부터 시작하므로 모든 주문을 H에서 동시에 절단한 기간 장부와 같지 않으며 두 값을 중복 더하면 안 된다. 근거가 되는 제한평균 식: https://doi.org/10.1186/s12874-021-01213-0 .

모든 납기 후 추적이 H에서 불가능하면 두 가지 방안이 있다. (1) \(d_i\le H-\tau\)인 사전 고정 코호트만 쓴다고 명시하며 최종 구간의 주문을 별도 보고, (2) 원래 \(\mathcal D\) 전체를 H 이후까지 추적하여 동일 \(\tau\) 확보. 완료한 주문만으로 평균을 내거나 H 직전 주문의 부족한 추적을 0으로 채우는 방법은 비교 대상을 바꾼다. 실제 병원 데이터에서 Kaplan–Meier 또는 경쟁위험 모형으로 추정하는 경우 검열 독립성/관측 과정의 조건이 필요하며, 정책에 따른 주문 구성 변화나 취소가 있는 경우 단순 독립 검열 가정을 검증해야 한다. DES에서 후속 실행이 가능하면 측정을 우선하고 추정은 선택적 진단으로 둔다. https://link.springer.com/article/10.1186/s12874-021-01213-0 ; https://doi.org/10.1002/sim.70012 .

추가 진단: 고정 외생 납기 코호트에 대한 상태 분해를 정시완료, 지각완료, 미완료, 취소/불이행으로 정의한다. H에서 납기 미도래인 주문은 별도 표에 분리한다. \(\sum_k n_k=N\)이어야 한다. 정책에 따른 취소/분할은 원래 order ID 기준 집계. 이 방식은 항공 공개 통계에서도 운영·지연·취소·회항 분리라는 유사 구조를 찾을 수 있다. https://www.transtats.bts.gov/ot_delay/ .

### 6.3 워밍업: 의료 DES 지침의 이력 재구성

ISPOR-SMDM Modeling Good Research Practices Task Force-4(2012), “Modeling using Discrete Event Simulation”, Value in Health, 공식 원문 https://www.valueinhealthjournal.com/article/S1098-3015(12)01658-0/fulltext , IV-22. 현재 진행 중인 환자 등 기존 시스템의 실체를 모델 초기화할 때, 과거 주요 입력이 일정하거나 역사 입력을 재현할 수 있다면 워밍업을 사용하고 그렇지 않으면 기존 이력을 가진 실체를 미리 생성하는 방안을 인정한다. 이 구분은 가동 중 공장의 스냅샷에 직접 유용하다.

2022년 온라인 논문 “Improving uptake of simulation in healthcare: User-driven development of an open-source tool for modelling patient flow”, Journal of Simulation, https://doi.org/10.1080/17477778.2022.2081521 . 검색 색인에 나타난 본문은 PathSimR의 고정 달력 종료 및 워밍업, 반복실행을 설명한다. 코드 공개 주소 https://github.com/nhs-bnssg-analytics/PathSimR . 이번 환경에서 출판사 전문은 403, 정확한 저자 목록·릴리스/라이선스·워밍업 기간은 not found이며 본문 전체를 읽은 것으로 표시하지 않는다.

TAKT의 신규 실험 설계: (i) 같은 가동 중 스냅샷으로 정책을 시작하는 인계 시나리오, (ii) 동일 기준정책으로 채점 전 워밍업 후 갈라지는 시나리오, (iii) 각 정책 자체가 긴 기간에 형성하는 상태를 비교하는 지속운영 시나리오. 셋은 동일 estimand가 아니다. 주간 달력의 동일한 위상 \(h\)에서 재고·WIP·미납·차량 위치·운전시간 분포를 비교하도록 한다. 예시 지표:

$$
\Delta_{\rm phase}(m,h)=
\left|\bar X_{m,h}-\bar X_{m-1,h}\right|,
$$

\(m\): 연속 주기 번호, \(h\): 교대/요일 위상, \(X\): 특정 물리적 상태량(개 또는 틱 등), \(\bar X\): 독립 시드 평균. 변화가 작더라도 정상상태 증명은 아니며 미납이 계속 증가하는 경우 안정화된 상태라는 가정을 기각한다. 임계값은 해당 지표의 의사결정 허용오차와 변동으로 사전에 설정한다. OEM 8.6일 판의 검증된 워밍업 일수: not found. 근거: 위 IV-22의 초기 상태 취지와 프로젝트 달력 조건.

### 6.4 쿨다운: 항공과 의료에서 얻는 종료 사건 분류

미국 DOT BTS 공식 통계는 정시·지연·취소·회항을 별도 추적하며 raw data를 공개한다. 지연 기준은 예정 도착시각보다 15분 이상 늦은 도착이다. https://www.transtats.bts.gov/ot_delay/ . 제조 OTIF의 정시 기준을 15분으로 완화하라는 뜻은 아니다. 완수하지 않은 운항을 단순히 지연 시간이 0인 운항으로 처리하지 않는 분류 관점이 유효하다.

원장에는 다음 종료 유형을 명시한다(설계 제안).

| 평가 종료 유형 | H 이후 새 수요 | 비용 및 지표 |
|---|---|---|
| 관측 절단 후 이어서 운영 | 계속 입력 | 실제 미래비용으로 상태 가치 평가. 주 평가 H의 OTIF는 고정 |
| 고정 코호트만 추적 | 다른 수요를 정상적으로 발생시키거나, 제거한 경우 별도 조건을 명시 | 코호트별 제한평균·완료시점. 새 수요를 없애면 경쟁 환경이 달라지는 만큼 별도 팔 |
| 계약/시설 폐쇄 | 실제 계약에 따른 종료 | 처분·정리·취소 책임 및 반환 비용. 법적 불이행과 정상 완료 분리 |
| 한도 내 회복 실패 | 평가 상한 도달 | 미해결 잔여 상태와 발생 비용을 기록. 성공으로 간주하지 않음 |

의료 competing risks와 항공 상태 분류는 이러한 계측을 위한 유추다. 출처: https://doi.org/10.1186/s12874-021-01213-0 ; https://www.transtats.bts.gov/ot_delay/ . 실제 8.6일 공장의 종료 이후 의무를 소멸시키는 근거는 not found.

## 7. 경제성 평가: 잔존 가치에는 자산의 부채도 포함된다

### 7.1 2023–2026년 공공사업의 경계 처리

HM Treasury, The Green Book(2026), 제8장 §8.32, https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026 ; 공식 PDF https://assets.publishing.service.gov.uk/media/6ae0ba897b7111c482d80a3b/The_Green_Book_2026.pdf . 종료 시 실제 매각하지 않더라도 자산의 다른 사용기회 가치와 잔여 책임을 포함하도록 한다. 지침의 평가기간은 개발·운영·정리까지 제안의 생애를 포괄하려는 목적을 가진다. 이는 공공부문의 사회적 비용편익 지침이지 OEM 원가장부 규격은 아니다.

USDOT, “Benefit-Cost Analysis Guidance for Discretionary Grant Programs”, December 2023(2024 update), §6.3, pp.33–34, https://www.transportation.gov/sites/dot.gov/files/2023-12/Benefit%20Cost%20Analysis%20Guidance%202024%20Update.pdf . 긴 내구연한을 가진 자산이 평가기간 이후에도 사용 가능하면 잔존가치를 계산할 수 있고, 간편법으로 직선 감가 예를 든다. 60년 수명 자산은 30년 사용 뒤 1/2, 45년 수명 자산은 30년 사용 뒤 1/3. 원문 추출 텍스트를 확인했으며 두 공식 PDF의 화면 캡처는 캐시 오류였다.

직선형 예시 공식(정리):

$$
RV_H=C_0\max(0,1-H/L_{\rm life}),\qquad
PV(RV_H)=(1+r)^{-H}RV_H.
$$

\(C_0\): 자산의 초기 가치, \(L_{\rm life}\): 경제 수명(년), H: 사용기간(년), \(r\): 연 할인율, \(RV,PV\): 통화단위. H가 틱이면 단위 환산을 먼저 해야 한다. 이 식은 자산의 매입/자본비를 생애 경제 평가에 포함하는 경우의 간편법이지 부품 재고나 트럭 운행 의무의 일괄 가치 산정식이 아니다. https://www.transportation.gov/sites/dot.gov/files/2023-12/Benefit%20Cost%20Analysis%20Guidance%202024%20Update.pdf .

### 7.2 TAKT 계정의 차이를 명확히

다음 식은 프로젝트용 회계 설계안이다. \(A(0,H)\): 실현된 모든 운영비, \(F_{\rho}(S_H)\): 후속 운영비의 조건부 예측, \(D_H\): 실제 폐쇄 의무 비용, \(R_H\): 그때 실현 가능한 처분 편익.

$$
J_{\rm continue}=A(0,H)+F_\rho(S_H),\qquad
J_{\rm shutdown}=A(0,H)+D_H-R_H.
$$

실제 후속 운영에서 회수할 가치가 이미 \(F_\rho\)에 들어 있다면 같은 \(R_H\)를 추가 차감하지 않는다. 주행 감가가 비용에 포함되어 있고 모든 팔의 초기 차량 소유가 동일한 단기 운영비 비교에서 차량 전액의 기말 시가를 임의 차감하지 않는다. 차량 대수가 다르면 매입·임대·자본비의 포함 방식과 초기·기말 자산 회계의 단위를 맞춘 후 평가한다. 물량 차이가 있는 비교에서도 초기 재고를 무상으로 제공한 팔의 이득을 종료 편익과 혼동하지 않는다.

자산 비교에 쓰일 수 있는 또 하나의 계정 형태(동일한 회계 범위·단위 가정):

$$
C_{\rm use}=C_{\rm running}+B_0-B_H+C_{\rm netpurchase}
$$

\(B_0,B_H\): 초기·기말 자산 가치(비용단위), \(C_{\rm netpurchase}\): 기간 중 순매입 비용(매각수입은 음수), \(C_{\rm running}\): 자본 가치 감소가 아직 들어 있지 않은 운영비. 별도 감가비가 이미 \(C_{\rm running}\)에 들어 있으면 이 식을 그대로 더하지 않는다. 재고 소비/사용가치와 구매원가를 서로 다른 가격으로 평가하는 상황에는 위 식을 그대로 적용할 수 없다. 이는 자산회계 선택을 설명하기 위한 대수식이다. 근거: HM Treasury(2026) §8.32 및 USDOT §6.3 위 URL. 프로젝트의 정확한 감가·자본비 포함 범위와 실제 부품 처분률은 not found.

결론: 공공투자 사례의 시간 범위(수십 년), 할인율, 직선 감가 비율을 8.6일 자동차 운송 정책의 잔존가치에 전이할 근거는 없다. 전이할 것은 비용편익 평가의 범위 정의와 누락·중복 방지다.

## 8. (c) 수치 범위의 검증 및 2021–2026년 변화

다음 표의 수치는 출판·공개 문서의 명시된 값만 사용하고, 없는 것은 not found로 표시한다. 정책의 경제적 채택 기준이나 OEM 보정 범위로 사용하지 않는다.

| 연도 | 근거 및 원래 실험 조건 | 보고된 값/범위 | TAKT 전이 판단 |
|---|---|---|---|
| 2021 | Dowson & Kapelevich, IJOC; 2026 공개 SDDP 예제 | 교육 모형 x=5–15, 3계절, 할인 0.95; x=10에서 기울기 −0.66027 | 알고리즘 검증만; 단가·할인 전이 금지. https://doi.org/10.1287/ijoc.2020.0987 ; https://sddp.dev/stable/examples/Hydro_thermal/ |
| 2021 | Mozumder 외, BMC; colorectal 자료 | 진단 이후 최대 10년 또는 2013-12-31까지 추적, 표본의 연령 45–90세 | 고정 추적 길이 개념만; 생존기간 전이 금지. https://link.springer.com/article/10.1186/s12874-021-01213-0 |
| 2022 | Kullman 외, Transportation Science; Manhattan EV | 성과 수치 not found(전문 미확인) | 재배치 가치 및 완전정보 경계 구분. https://doi.org/10.1287/trsc.2021.1042 |
| 2022–2023 | Gym 0.26 / Farama 기술 문서 | 종료 신호 2개, 보정 비용률 not found | API 수준 직접 전이. https://farama.org/Gymnasium-Terminated-Truncated-Step-API |
| 2023/2024 | USDOT 장기 인프라 경제 평가 예 | 30년 평가, 45–60년 수명 예제에서 1/3–1/2 잔존 | 단기 재고/차량 비율 전이 금지. https://www.transportation.gov/sites/dot.gov/files/2023-12/Benefit%20Cost%20Analysis%20Guidance%202024%20Update.pdf |
| 2024 | McAllister, IFAC-PapersOnLine, 경제 MPC | 강건성 충분조건; 자동차 DES 복구 기간 not found | 후속 실행가능성 검사 아이디어만. https://doi.org/10.1016/j.ifacol.2024.09.029 |
| 2025 | Pouls 외, Annals of OR, 4개 도시 데이터 | 반응형 대비 거절률 평균 약 −3.5%p | 효과량을 OTIF에 적용 금지. https://doi.org/10.1007/s10479-022-04560-3 |
| 2025 | PyPSA v1.0.1 저장장치 예제 | 창 12–48h, overlap 0–24h; 추가 grid OPEX 6.26–24.37천 단위 | 파라미터 민감도 및 비단조성 검증. https://docs.pypsa.org/v1.0.1/examples/rolling-horizon/ |
| 2025 | Han & Heo, Applied Energy 401 | 한 달 테스트 평균 일 이익, 8월·10월; 정확한 개선율 not found | 학습 미래가치와 정적 대안의 비교 팔. https://doi.org/10.1016/j.apenergy.2025.126785 |
| 2025 | Gao 외, Statistics in Medicine | 구간 검열 추정의 정확도 개선 사례; 세부 수치 not found | 미완료/관측구간 분리. https://doi.org/10.1002/sim.70012 |
| 2026 | PyPSA v1.2.2 공개 예제 | 1년, 3h 해상도, 15일 창; 발전 OPEX 1160.081–1337.338백만 EUR | 기말 가치 추정과 완전예지 비교. https://docs.pypsa.org/v1.2.2/examples/water-value/ |
| 2026 | HM Treasury Green Book | 수명 전체 평가 및 기말 자산·부채의 기회가치 반영 | 종료 의무·잔존 편익 항목 명확화, 금액 전이 금지. https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026 |

2026년 9월에 공개된 Juan Manuel Alemany(2026), “Terminal energy valuation and end-of-horizon effects in battery arbitrage scheduling”, Academia Green Energy 3(3), https://doi.org/10.20935/AcadEnergy8488 ; 출판 페이지 https://www.academia.edu/2998-3665/3/3/10.20935/AcadEnergy8488 도 검색되었다. 공개 초록/색인에 2024년 이탈리아와 핀란드 가격, 1,000개 궤적, 30일 rolling horizon, terminal coefficient \(\kappa\in\{0,0.85,1\}\)이라는 비교 설계가 나타났으나 본문 재열람이 캐시 실패했고 결과의 독립 재현·계수 정의의 전체 문맥은 not found. 따라서 2026년 추가 연구 후보로만 남기며 위 권고의 정량 근거로 채택하지 않는다.

추세 판정: 이 기간의 신규 자료에서 확인되는 공통 방향은 미래를 무시한 단순 고정 경계 대신 정보 경계를 명시하고, 가치의 함수화·실행 가능성·대안 대비 검증·공개 재현으로 옮겨가는 것이다. 이는 위 선별 문헌의 종합 해석이며 전체 분야를 대표하는 메타분석은 아니다.

| 직접 필요한 실측/파라미터 | 발견 여부 |
|---|---|
| BMW Leipzig/Regensburg, Škoda, Mikawa, Asan, Spartanburg의 기말 미완료 부담 단가 및 WIP salvage | not found |
| BOM 조합의 실측 교차 가치 및 차량 휴식 상태의 한계 비용 | not found |
| 동일 산업에서 8.6일, 30초 tick에 적절한 K·L·overlap 및 warm-up | not found |
| 종료 가치 오차가 실제 OTIF/원가 순위에 미치는 독립 실측 범위 | not found |
| 실제 정책의 불이행 위약금, 취소 금액, 구매·자본비/감가의 중복 여부 | not found |

## 9. (d) 공개 구현·벤치마크·데이터와 접근 조건

기존 보고서의 OR-Library, Stockpyl, SimPy는 반복하지 않고 별도 교차분야 검증 도구를 정리한다. 실제 저장소 clone·환경 설치·다운로드 데이터 실행은 하지 않았으므로 그 결과는 not found. 링크의 접근성과 공개 자료의 존재를 확인한 수준이다.

| 자료 | 접근 및 라이선스 | 검증 활용 | 검증하지 못하는 것 |
|---|---|---|---|
| Gymnasium 2023 API 문서, 2025 v1.2.3 보존본, https://github.com/Farama-Foundation/Gymnasium ; https://github.com/Farama-Foundation/Gymnasium/blob/main/LICENSE ; https://zenodo.org/records/17979831 | 공개 MIT, 보존된 릴리스 | terminated/truncated 플래그 회귀 테스트; TimeLimit 예제 | OEM의 정확한 비용·미래가치 |
| PyPSA rolling horizon 및 water value, https://docs.pypsa.org/v1.0.1/examples/rolling-horizon/ ; https://docs.pypsa.org/v1.2.2/examples/water-value/ ; https://github.com/PyPSA/PyPSA | 코드 MIT, 문서 CC-BY-4.0(https://github.com/PyPSA/PyPSA/blob/master/README.md); water-value 예제 Gurobi 설정, 해당 solver 조건 별도 | 기말 잔량·추가 창·정적/동적 value 비교. 노트북과 버전 고정 | 실제 자동차 네트워크의 비볼록 값 |
| SDDP.jl, https://github.com/odow/SDDP.jl ; https://sddp.dev/stable/examples/Hydro_thermal/ ; https://github.com/INFORMSJoc/2020.0987 | MPL 2.0(공식 https://sddp.dev/); 예제 HiGHS와 Julia, .jl/.ipynb 다운로드 | 순환 운영, 상태별 가치/기울기, 절단평면 | 이산 전체 DES의 볼록성 |
| 미국 BTS 운항 성과 https://www.transtats.bts.gov/ot_delay/ ; https://www.transtats.bts.gov/Marketing_Annual.aspx | 공공 요약/원자료 열람, 데이터별 명시적 재배포 라이선스는 not found | 취소·회항을 포함한 고정 분모의 상태 계측, 동일 출발 코호트의 종료 구분 | 부품 지각비율 및 OEM 계약 |
| NYC Taxi & Limousine Commission Trip Record Data https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://www.nyc.gov/site/tlc/about/request-data.page | 월별 Parquet 공개 직접 다운로드, FOIL 불필요; 특정 재배포 라이선스 명시 not found | 위치·시간의 수요/이동 특징, 차량 재배치 상태값의 합성 환경 생성 | 관측되지 않은 전체 요청·거절, 트럭 적재/BOM |
| MIMIC-IV-ED v2.0 (2022), https://www.physionet.org/content/mimic-iv-ed/2.0/ ; https://doi.org/10.13026/as7t-c445 | 자격 승인, CITI Data or Specimens Only Research 교육, DUA 서명, PhysioNet Credentialed Health Data License 1.5.0 | 사건 시간·진행 중 상태의 모형 연구(승인된 사용자 한정) | 즉시 무조건 접근·재배포 가능한 공개 데이터가 아님; 데이터 미열람 |
| 의료 PathSimR, https://github.com/nhs-bnssg-analytics/PathSimR | 공개 코드 주소는 논문 검색 색인으로 확인, 라이선스 세부 not found, clone하지 않음 | 진료 경로 DES, 워밍업 사례 후보 | 코드 재사용 조건을 추가 확인하기 전 통합 금지 |

BTS의 월별 요약은 정시·지연·취소 등 상태를 검증할 수 있는 공개 외부 자료이나, 실제 취소 주문의 계약 비용과는 독립이다. TLC 기록만으로 거절률을 계산하지 않는다. MIMIC 데이터는 공개적으로 설명된 자격 제한 데이터이지 공개 무제한 데이터가 아니다. 각 접근 조건의 근거는 위 기관 공식 URL이다.

## 10. (e) 재현 가능한 TAKT 신규 실험: 경계 이동, 상태 가치, 미해결 분해를 하나의 비교계약으로

기존 보고서가 제안한 발생주의 비용 단위시험·동일 로그 재채점·공통 tail·짝 신뢰구간을 전제로 한다. 다음은 추가 실험이다. 실제 실행값 및 승인 마진은 not found. 프로젝트가 선택한 비용·OTIF·법규·교착 판정 계약을 우선하고 임의 개선 목표를 설정하지 않는다.

### 10.1 기준과 데이터 분리

내부 기준: Leipzig, 29대, H=24,780틱, 기존 빈 복귀와 머무름 정책의 과거 15짝은 개발/기존 경로 재채점 전용. 출처: 내부 00-PROJECT-BRIEF.md(공개 URL not found) 및 기존 Q113 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md .

새 설계에서는 기존 Q113의 개발용/보류용 시드 구분을 재사용하되 다른 연구 팔과 중복되지 않는지 사전 확인한다. 판 외 독립 검증은 이번 관점에서는 Asan을 추가 대상으로 제안한다(기존 보고서의 Škoda 판 외 검증과 다른 지역). 나머지 판을 탐색한 뒤 좋은 것만 선택하지 않는다. 각 판의 실제 생성기, 시드 범위 및 비용 허용오차는 엔진 담당자 승인 전에는 확정이 아니다.

- 모델 훈련: Leipzig의 개발 시드와 개발용 경계들. 상태 가치 계수 및 특징을 학습한다.
- 검증: 학습되지 않은 Leipzig 시드와 달력 위상/수요 충격을 평가한다.
- 판 외: Asan의 독립 시드. 새 판의 실현 미래를 학습에 사용하지 않는다.
- 같은 시드의 모든 팔은 같은 외생 주문 목록 및 동일한 공개 가능한 예보를 받는다. 가능한 경우 키별 외생 난수 주소화. 실제 미래를 보는 oracle은 평가 전용이다.
- 후보의 원래 운영 제약, 주문 ID·수량·납기 및 비용률을 고정. 최적화 경계 H가 다른 것 외에는 입력을 변경하지 않는다.

이 설계의 참조 방법: https://doi.org/10.1287/trsc.2021.1042 ; https://docs.pypsa.org/v1.2.2/examples/water-value/ ; https://arxiv.org/abs/2407.17032 .

### 10.2 경계 스냅샷과 정보 누출 검증

동일한 장기 이벤트 경로를 먼저 생성한 뒤 가상 채점 경계를 잘라 비교한다. 제안 예: \(H-2880,H-1440,H,H+1440,H+2880\), 하루=2880틱, 12시간=1440틱. 이 격자는 사용자 조건의 환산과 연구자 선택이지 문헌 권장값이 아니다. H를 움직여도 정책 입력에 H가 없으면 그 이전 공통 경로와 조치가 일치해야 한다. 절단이 실제 정책 변경 이벤트가 아니라는 가정을 먼저 검증한다.

각 절단에서 전체 상태를 저장한다. 이후 같은 스냅샷으로 이어서 실행해 이벤트 로그의 연속성과 이전 시점 비용의 불변성을 확인한다. 다음은 상태 분류 의사코드(프로젝트 소스가 아닌 제안):

~~~text
function markBoundary(state, reason):
    if reason == measurement_limit:
        truncated = true
        terminated = false
        preserve state and all obligations
    else if reason == genuine_shutdown:
        terminated = true
        calculate actual outstanding obligations and liquidation
    else:
        classify invalid or other boundary explicitly
    return boundary metadata and immutable snapshot
~~~

무효화: 관측 한도 때문에 주문 상태가 완료/취소로 바뀌거나, 재고/운행 제약이 초기화되거나, 정책이 숨겨진 H·미래 시드를 조회할 수 있거나, H 이전 이벤트가 절단 설정만으로 달라진다면 이 방식을 중단한다. 근거: https://farama.org/Gymnasium-Terminated-Truncated-Step-API .

### 10.3 독립 후속 실행과 근사 후보의 비교 팔

발생주의 원장은 공통 기반(legacy는 버그 진단용으로만 유지). 아래 모든 방법에서 실제 발생한 비용은 동일 정의로 집계하며, B1 이후는 이전 비용을 다시 더하지 않는다.

| 방법 | 기말 추가 평가 | 역할 |
|---|---|---|
| B0 legacy | 0, 완료된 작지에만 지각비 | 음성 대조, 운영 승인 금지 |
| B1 accrued | 0, 이미 발생한 미완료 지각만 정정 | 정확 회계의 최소 기준, 미래 의무의 값은 없음 |
| B2 목표/선형 가치 | 교대·품목별 개발 자료에서 고정한 선형 가치/비용 또는 완비 kit 기반 부족비용 | 에너지 정적 water value 유추 |
| B3 구간연장/overlap | 배차 결정 창에 L 추가, 첫 구간 조치만 실행, 평가 자체는 고정 | lookahead 개선과 장부 평가를 구별 |
| B4 상태 가치 | kit, 미납 age, WIP 잔여, 차량 가용성을 포함한 선형/구간별/상호작용 특징 | 값 함수 근사의 최소 후보 |
| B5 비선형 가치 | 필요할 때에만 신경망 등으로 B4의 보류 오차와 비교 | 추가 복잡도가 가치 있는지 검정 |
| REF | H 스냅샷을 공통 \(\rho\)로 동일 미래 시나리오 아래 후속 실행, residual 상태까지 확인 | handoff 평가의 참조. 전역 최적해가 아님 |
| CF | 각 후보 정책을 H 이후에도 계속 적용 | 실제 계속운영 정책 순위의 참조 |
| PI | 작은 완화문제의 완전예지 최적해/검증된 하계 | 낙관적 비교선. 실행 가능한 정책 성과가 아님 |

근거: https://docs.pypsa.org/v1.0.1/examples/rolling-horizon/ ; https://doi.org/10.1016/j.apenergy.2025.126785 ; https://doi.org/10.1287/trsc.2021.1042 . B3는 예측 정책 자체가 달라지는 팔이고 B2/B4/B5를 처음에는 동일 경로에 대한 shadow scoring으로 비교한다. 두 효과를 합쳐 기존 정책이 변경된 것처럼 해석하지 않는다.

후속 시나리오를 \(\omega_{jr}\) (j는 본 실험 시드 짝, r은 미래 시나리오)라 하고,

$$
Y_{jr}^{\pi}=C^\rho_{\omega_{jr}}[H,H+K;s_{H,j}^\pi]+\Psi(s_{H+K,jr}^\pi).
$$

비용단위. \(\Psi\)는 미해결 종료 상태에 대한 별도 잔여 가치 또는 계산 불능 표시다. 계산 불능을 0으로 대입하지 않는다. 미래 시나리오 수 R과 K는 계산예산과 독립적인 예비실험의 불확실성으로 사전 고정한다. 기존 Q113의 K 민감도 격자를 그대로 시작점으로 사용할 수 있으나 2026년 문헌이 보장하는 값은 아니다.

값 근사는 같은 후속 정책과 같은 가치 범위를 예측해야 한다. 장기 지속 운영의 무할인 누적 비용은 계속 양의 비용이 발생하는 시스템에서 발산할 수 있으므로 무한 미래비용 자체를 단기 장부에 그대로 추가하지 않는다. 공통 유한 K, 또는 동일 기준 경로에 대한 비용 차이와 후속 잔여 상태를 평가한다. 이 구분은 다음 실험의 대수적 정의다.

### 10.4 경계 이동에 대한 상태 가치의 연결 항등식

이 관점에서 기존 보고서에 추가할 가장 중요한 단위시험이다. 기간 원장 \(A(a,b)\)는 실현된 실제 발생 비용이며, \(V_t(s)\)는 동일한 종점 T까지 공통 후속 정책으로 남은 비용을 나타내는 가치다. \(V_T=0\)은 T에 모든 비용·잔여 의무가 정산되었거나 그 종점에 추가 의무가 없을 때만 사용한다. 그렇지 않으면 적절한 \(\Psi_T\)를 넣는다.

$$
G(a,b)=A(a,b)+V_b(S_b)-V_a(S_a).
$$

그러면 동일 경로, 동일한 함수 버전 및 절단 상태에서 \(a<b<c\)일 때 항상

$$
G(a,b)+G(b,c)=G(a,c).
$$

이는 값의 차를 더했을 때 중간 항이 소거되는 대수적 항등식으로, 값이 정확하다는 증명은 아니다. 정책 사이의 초기 상태가 같다면 \(V_a\)는 비교에서 상수로 소거되지만 서로 다른 초기 재고/WIP에는 무조건 소거되지 않는다. 이 식은 평가용 정산을 매 구간 새 비용으로 중복 기록하지 않는 감사 규칙으로 사용한다.

추가적인 품질 조건(같은 \(\rho\), 같은 정보, 같은 종료 계약):

$$
R_{a,b}=
\widehat V_a(S_a)
-\left(A^\rho(a,b)+\widehat V_b(S_b)\right).
$$

정확한 조건부 기대값이라면 \(\mathbb E[R_{a,b}\mid S_a]=0\)이다. 한 개 경로에서는 미래 불확실성 때문에 0이 아니어도 정상이다. 여러 독립 후속 시나리오로 잔차 평균/구간을 평가한다. 채점 끝을 연속으로 옮겼을 때 특정 시간대에서만 잔차가 커지는지 조사한다. 전이 근거: Gymnasium의 value bootstrap(https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/), 수력의 상태 가치(https://sddp.dev/stable/examples/Hydro_thermal/), 경제 MPC의 단계 비용 및 종료값(https://arxiv.org/html/2408.15743v1). 위 두 식은 본 연구의 적용 유도다.

합성 계산: T까지의 실제 총 비용 100, 0–a가 30, a–b가 20, b–T가 50인 결정적 경로에서 정확 가치 \(V_a=70,V_b=50\). \(A(a,b)+V_b=70\)으로 어느 경계에서 재평가해도 같은 남은 총 부담을 얻는다. 반면 \(V_a=V_b=0\)이면 연결 항등식 자체는 성립해도 미래 예측 잔차는 −20이다. 그러므로 두 시험이 모두 필요하다. 수치는 합성 예시다.

### 10.5 상태 쌍의 반례: ML이나 선형 값의 편향을 드러내는 held-out 시험

| 보류 상태 | 통제 변수 | 무효화할 결과 |
|---|---|---|
| 보완품 A/B 각각 부족 | 같은 총 재고, 같은 미래 BOM | 한 품목만 많아도 배치 완비 상태보다 우월하다고 판단하고 REF에서 반대 |
| WIP 잔여 가공시간 차이 | 같은 투입량/공정 위치 | 긴 잔여 시간의 상태를 무조건 완제품과 동등 평가 |
| 차량 위치·휴식 의무 차이 | 같은 차량 대수와 적재량 | 미래 합법적 출발 불가능 상태에 동일 또는 높은 가치 부여, REF에서 비용 증가 |
| H 직전 도착·지연 후 완료 | 같은 작지·납기·실제 의무 | 단순 연기 정책이 더 싼 상태로 남음 |
| 수요 충격·도크 적체 | 같은 기말 물량, 다른 다음 교대 수요·자원 | 정적 잔량 가치가 뚜렷한 장기 열등 정책을 개선으로 분류 |
| 초기 주기 위상 | 동일 교대/요일과 외생 입력 비교 | 초기 상태 불일치 또는 비용 절단만으로 순위 변동 |
| 임의 취소/작지 분할 | 원래 ID와 총수량 동일 | 정시율 분모 감소 또는 취소가 정상완료로 바뀜 |
| 후속 정책 교체 | 동일 경계 스냅샷 | \(\rho\)와 후보 지속 정책에서 경제 방향이 다름에도 한 가지 결론으로 보고 |

이 표는 이웃 분야를 TAKT에 옮겨 만든 반증 설계이지 검증된 실제 판 결과가 아니다. 근거: https://docs.pypsa.org/v1.2.2/examples/water-value/ ; https://doi.org/10.1007/s10479-022-04560-3 ; https://arxiv.org/html/2408.15743v1 ; https://doi.org/10.1186/s12874-021-01213-0 ; https://www.transtats.bts.gov/ot_delay/ .

### 10.6 평가 지표와 기각 조건

정책 비교에서 \(J_{\rm pred}=A+\widehat V\), \(J_{\rm ref}=A+\bar Y\) (초기 상태 같음, 비용 중복 없음)라 한다. \(\bar Y\)는 R개 미래 시나리오의 평균이다. 짝마다 다음을 계산한다.

$$
D_j^{p}=J_{\rm pred,j}^{B}-J_{\rm pred,j}^{A},\quad
D_j^{r}=J_{\rm ref,j}^{B}-J_{\rm ref,j}^{A},\quad
e_j=D_j^p-D_j^r.
$$

단위: 비용단위, 양수는 후보가 비쌈. 평균 절대오차, 평균 편향, 기준 정책 차이의 부호 일치뿐 아니라 실질 마진에서의 오류를 기록한다. 예를 들어 다음 비율은 합성 판정 계약의 제안이다.

$$
P_{\rm false\ improve}=
\frac{\#\{j:D_j^p<-\epsilon,\ D_j^r>\epsilon\}}
{\#\{j:D_j^r>\epsilon\}}.
$$

\(\epsilon\)은 프로젝트가 사전에 승인하는 경제 마진(비용단위). 분모 0이면 NA이며 실패율 0으로 기록하지 않는다. 참조 차이 자체가 시뮬레이션 잡음으로 모호하면 명확한 역전으로 세지 않고 판정 보류한다. 짝 실험의 통계 분석은 기존 보고서의 짝 차이 신뢰구간을 유지한다. 미래 시나리오 r이나 한 시드 내의 여러 경계가 독립적인 본 실험 짝인 것처럼 표본수를 부풀리지 않는다. 대조 근거: https://doi.org/10.1287/trsc.2021.1042 ; https://doi.org/10.1186/s12874-021-01213-0 . 수식과 지표는 본 연구 제안이다.

승인 전 기각 조건:

1. truncation에서 물리 상태가 사라지거나 비용 연결 항등식이 깨짐 → 계측·원장 오류, 즉시 반려.
2. 정상 종료/폐쇄 상태의 실제 의무와 잔존자산을 반영하지 못함 → 종료 모형 불완전.
3. 발생주의 정정 후에도 단순 연기 팔이 독립 미래 기준의 명확한 비용·서비스 열등에도 불구하고 우월로 판정됨 → 해당 가치모형 반려.
4. 키트/차량/WIP 보류 상태에서 오류가 정책 승인 마진을 초과하거나, 보류 판에서 명확한 거짓 개선을 재현 → 모형 확장 또는 full tail 평가 유지.
5. 합법적인 후속 실행을 확인할 수 없거나 K를 늘려도 미결 상태가 계속 증가 → 해당 K 및 종료평가법의 충분성 미확인.
6. 동일한 \(\rho\) 평가와 후보의 계속운영 결과가 다름 → 목적을 따로 보고, 하나의 점수로 승인하지 않음.
7. 보류 데이터가 학습·변수 선택·보정에 쓰임, 완전예지 값을 실시간 정책에 전달함 → 검증 무효.
8. 미래 비용·잔존가치·감가의 계정 중복, 취소 주문을 분모에서 제거함 → 점수 폐기.

실제 false-improve 허용률, \(\epsilon\), 상태 가치 허용오차, tail 안정화 임계값은 프로젝트 소유자가 고정해야 한다. 현재 승인된 수치는 not found. 신규 모형을 자동 채택하지 말고 B1+검증된 REF를 운영 기준으로 유지한다.

### 10.7 구현 우선순위와 기록 형식

| 작업 | 변경 대상(개념명, 실제 소스 경로 not found) | 출력 |
|---|---|---|
| T1 | boundary metadata / 원장 | 실제 종료와 절단, 관측 비용·잔여 부담 분리 |
| T2 | cohort diagnostic | 상태 카운트 보존, 납기 기준 제한평균, 미결 age 곡선 |
| T3 | snapshot audit | 구간 정산 연결, 같은 후속 정책의 가치잔차 |
| T4 | terminal evaluator | 선형/키트·차량 특징·후속 시나리오 비교, 복구 가능 여부 |
| T5 | verification runner | 보류 판/시드, 단순 연기·결합품목 반례, 장기 기준 순위 오류 |

제안 레코드 필드: board, seed_pair, policy_hash, snapshot_hash, cutoff_reason, calendar_phase, H, K, L, overlap, continuation_policy, future_scenario_key, accrued_cost, predicted_tail, realized_tail, residual_obligations, actual_salvage, terminal_status, feasible_continuation, due_cohort_hash, ontime, late_closed, open_overdue, canceled, restricted_followup_ticks, weighted_open_time, prediction_error, reference_pair_delta. 원장 및 가치 모형의 버전이 바뀌면 과거 정책을 같은 계약으로 재채점한다. 근거: 위 각 절의 API 분리, 임상 통계, 에너지 가치, MPC 및 차량 가치 문헌; 기록 형식 자체는 프로젝트 설계다.

## 11. 근거 수준, 검색 한계 및 적용 결정

- 확립: 실제 종료와 인위적 중단의 구분 및 bootstrap 원리, 제한평균의 적분 항등식, 조건부 MPC/SDDP 이론, 자산의 잔존 편익과 책임을 평가하는 공공 지침. 각 수학적 주장은 해당 조건에서만 유효하다.
- 사례 의존: PyPSA 예제의 수치, 승차공유의 거절률, 학습 종료 가치의 성과. 이 산업에 보고된 성능이 TAKT에서 재현된 것은 아니다.
- 제안/미검증: 비용 최소화의 후결정 상태, BOM 교차 가치, 키트 기반 특징, 법적 복구 검사, 제한평균 미완료 진단, 경계 이동 잔차, 새로운 Asan 보류 판. 사용자가 정하지 않은 설계 선택이므로 검증 후 채택해야 한다.
- 논문 접근 한계: Han & Heo(2025), Kullman 외(2022), Gao 외(2025), Huang 외(2025), PathSimR 논문 및 Alemany(2026)는 공개 초록/색인 범위를 넘는 전문 결과 또는 코드·정량 세부를 확인하지 못했다. 공식 Green Book 및 USDOT PDF는 추출 본문을 열어 확인했으나 화면 캡처는 cache miss. 원문 확인 가능한 공개 HTML(예: McAllister, Pouls, Mozumder, Gymnasium, PyPSA, SDDP)을 핵심 근거로 우선했다.
- 검색어: terminal energy valuation, rolling horizon end effect, water value, policy graph stochastic dual dynamic programming, time limit truncation termination, dynamic ride-hailing repositioning value functions, economic MPC terminal region, restricted mean survival time competing risks, health simulation preloading, flight cancellation on-time performance, residual value infrastructure appraisal. 2021–2026년을 중심으로 찾았으나 완전한 체계적 문헌고찰이나 전수 검색은 아니다.
- 실제 OEM 자료, 운영 로그, 사업 계약, 코드 및 시뮬레이션 실행값은 이번 연구에서 확인하지 않았다. 모든 미확인 실제 계수와 결과: not found. 공개 사례 숫자와 합성 계산은 서로 구분했다.

## 12. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고 | 지원하는 신규 출처 |
|---|---|
| 관측 종료를 truncation으로 명시하고 실제 폐쇄와 다른 계약 적용 | Pardo 외(2018), https://proceedings.mlr.press/v80/pardo18a.html ; Farama(2023), https://farama.org/Gymnasium-Terminated-Truncated-Step-API |
| 정적 잔량 조건, lookahead/overlap, 상태별 미래 가치의 효과를 분리 비교 | Han & Heo(2025), https://doi.org/10.1016/j.apenergy.2025.126785 ; PyPSA(2025–2026), https://docs.pypsa.org/v1.0.1/examples/rolling-horizon/ ; https://docs.pypsa.org/v1.2.2/examples/water-value/ |
| BOM·WIP·수송 가용 시점의 결합 가치를 반사실로 계측하고 수력의 단가나 볼록성은 그대로 가져오지 않음 | Dowson & Kapelevich(2021), https://doi.org/10.1287/ijoc.2020.0987 ; https://sddp.dev/stable/examples/Hydro_thermal/ |
| 차량 위치·준비시간을 가치에 반영, 완전예지 하계와 실행가능 정책 분리 | Kullman 외(2022), https://doi.org/10.1287/trsc.2021.1042 ; Pouls 외(2025), https://doi.org/10.1007/s10479-022-04560-3 |
| 기말 상태의 합법적 복구 가능 여부를 비용과 별도로 검사 | McAllister(2024), https://doi.org/10.1016/j.ifacol.2024.09.029 ; https://arxiv.org/html/2408.15743v1 |
| 제한 추적기간의 미완료 시간 곡선, 고정 주문 코호트 및 취소 분리 | Mozumder 외(2021), https://doi.org/10.1186/s12874-021-01213-0 ; Gao 외(2025), https://doi.org/10.1002/sim.70012 ; BTS, https://www.transtats.bts.gov/ot_delay/ |
| 워밍업과 이력이 있는 초기 상태 복원을 분리, 같은 달력 위상에서 검증 | ISPOR-SMDM Task Force-4(2012), IV-22, https://www.valueinhealthjournal.com/article/S1098-3015(12)01658-0/fulltext |
| 실제 폐쇄의 salvage/부채, 계속운영 가치, 감가/구매비의 중복 방지 | HM Treasury(2026), https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026 ; USDOT(2023/2024), https://www.transportation.gov/sites/dot.gov/files/2023-12/Benefit%20Cost%20Analysis%20Guidance%202024%20Update.pdf |
| 동일 스냅샷 경계 이동의 정산 항등식과 조건부 가치잔차 검증, 보류 상태·판으로 반증 | Farama(2023), https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ ; PyPSA(2026), https://docs.pypsa.org/v1.2.2/examples/water-value/ ; SDDP.jl, https://sddp.dev/stable/examples/Hydro_thermal/ |
