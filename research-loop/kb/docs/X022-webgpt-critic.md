---
id: X022-webgpt-critic
question_id: X022
domain: simulation-evaluation
source: webgpt-critic
title: 동일 틱 사건 순서의 편향
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #22 — 30초 틱에서 같은 시각의 하역과 생산 착수 순서가 배차 성능 차이로 잘못 계측되는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X022 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 30초 틱의 동시 사건 순서는 물류 정책 개선을 위조할 수 있는가 — 반대 증거와 실패 조건

조사 기준일: 2026-11-28 (KST). 조사 방법: 일반 채팅에서 공개 학술 원문·기관 초록·공식 문서·공개 소스 검색 및 열람. Deep Research 미사용.

## 0. 결론과 이 문서의 위치

**그럴 수 있다. 그러나 현재 TAKT에서 실제로 발생했다는 증거는 아직 없다.** 더 중요한 반대 증거는 결정론적 재현성, 무작위 순서, 원자 갱신, 더 작은 시간 간격, 많은 짝 시드 중 어느 것도 단독으로 정책 순위의 정확성을 보증하지 못한다는 것이다. 반대로 동시 사건이 존재한다고 반드시 편향이 있는 것도 아니다. 비교불가능한 모든 사건이 관측·예약·원장·미래 사건까지 포함하여 교환 가능하거나 실제 업무 규칙이 선후를 확정하면, 임의의 엔진 순서가 정책 우위를 바꾸지 않을 수 있다.

기존 일반 조사 X022 webgpt.md를 GitHub master에서 읽었다(읽은 blob SHA 20fadb3da24edf7cd533b099726ece5f075aaf56). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md . 이미 조사한 ROSS, MOOSE, DEVS의 기본 방법과 표준 실험 설계를 반복하지 않고, 그 방법들이 실패하는 조건, 반례, 무효과의 범위 및 이를 구별할 반증 기준을 확장한다. 사용자가 지정한 세 자료는 대조 근거로 다시 확인했다.

핵심 판정:

- **확립**: 동일 기록 시각의 사건이 비가환이고 선후가 임의라면, 상태 및 결과가 순서에 의존할 수 있다. 많은 반복은 잘못 정한 모형의 구조적 오차를 제거하지 못한다. McGlohon & Carothers (2021), WSC, https://informs-sim.org/wsc21papers/005.pdf ; Buss & Al Rowaie (2010), WSC, https://www.informs-sim.org/wsc10papers/135.pdf .
- **조건부 반대 증거**: 동시성 처리 규칙을 달리해도 특정 대기시간 분포 또는 거시 결과가 달라지지 않는 모형이 있다. 이를 일반 물류의 안전성 증거로 전용할 수 없다. El-Taha (2023), Advances in Operations Research, https://doi.org/10.1155/2023/6620393 ; Piccione & Pellegrini (2023), DS-RT, https://www.alessandropellegrini.it/publications/Pic23c.pdf .
- **관행**: FIFO, 우선순위, 논리적 microstep, confluent transition, 독립 난수 스트림은 엔진이 제공하는 메커니즘이지 현장 선후의 증거가 아니다. https://simpy.readthedocs.io/en/latest/api_reference/simpy.events.html ; https://www2.nsnam.org/docs/release/3.45/manual/html/events.html ; https://ross-org.github.io/announcement/release-8.0.0.html .
- **미확인**: TAKT의 실제 순서 comparator, 충돌 빈도, 정확한 현장 하역·재고 사용 승인 시각, 현재 개선 주장의 순서별 부호, 독립 검증 결과: not found. 본 문서는 코드 수정·물류 실행 결과가 아닌 반증 설계다.

가장 먼저 할 일은 개선 정책을 더 돌리는 것이 아니다. **동일 상태·외생 입력·이미 결정한 행동을 고정한 채 비교불가능 사건 두 개만 교환하여 최초의 차이를 찾고, 그 차이가 진짜 업무 경합인지 엔진 인공 차단인지 판정하는 것**이다. 그다음에만 정책을 다시 실행하는 짝 비교를 실시한다.

## 1. 조사 대상과 기존 계약

프로젝트 내부 입력: 00-PROJECT-BRIEF.md, 2026-11-28, 5–25행(잠정 측정 및 설계 요약, 공개 URL: not found). 외부 자료로 가장하지 않는다. 일반 조사에도 동일 조건이 정리되어 있다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md .

| 항목 | 이번 조사에서 고정하는 사항 |
|---|---|
| 시간 | 30초/tick, Leipzig 예시 24,780 tick = 743,400초 ≈ 8.604일(산술 도출) |
| 정책 | 기존 A와 개선 후보 B의 투어 묶음/보충·배차 규칙; 정책마다 동일 물리적 의사결정 기회와 관측 계약 |
| 외생 | 동일 판, 작업 지시·수요·초기 재고, 외생 고장과 잠재 난수, 거리 및 운행/처리시간 모형 |
| 생산 | 수요와 라인 가용, 모든 BOM 품목 확보 시에만 배치 개시 |
| 법적 제약 | 기존 운전·휴식·차량/도크/적재 제약 및 기존 판정 유지. 법규의 외부 적법성 자체를 새로 검증하지 않음 |
| 원장 | 기존 정지 비용, 작지 종료 시 1회 지각 비용, 차량 비용 및 재고 보유 등 유지. 미종료 작지 지각 비용 누락 문제는 별도 연구 |
| 비교 | 같은 외생 시드 짝, 기존 비용 한계·정시율 마진·새 법규 위반/blocked 금지 계약 |

현재 원장, 판정 마진, 실제 정책 코드의 세부 해시: not found. 따라서 정량 개선값을 보고하거나 기존 정책에 오류가 있다고 단정하지 않는다. 아래 숫자는 명시한 논문 보고값 또는 가상 반례·산술 도출이다.

근거 구분: [확립/도출] 주어진 가정에서 증명되거나 직접 계산됨; [문헌 실험] 논문의 특정 조건에서의 관측; [관행] 문서화된 도구의 동작; [논쟁/미정] 모집단·현장 의미·표집 법칙이 미확정; [제안] TAKT 실험을 위한 선택; [not found] 이번 조사에서 근거를 확보하지 못함. 문헌을 못 찾았다고 현상이 없다고 주장하지 않는다.

## 2. 새로 확인한 부정적·무효과 증거

### 2.1 가장 강한 추가 반례: 1,000회 반복해도 시간 이산화 편향은 없어지지 않았다

Arnold Buss & Ahmed Al Rowaie, 2010, “A Comparison of the Accuracy of Discrete Event and Discrete Time Simulation,” Proceedings of the Winter Simulation Conference. 공개 원문 Table 1–2: https://www.informs-sim.org/wsc10papers/135.pdf .

[문헌 실험] 저자들은 대기행렬을 DES와 이산시간 시뮬레이션(DTS)으로 비교했다. M/M/2 예에서 도착률 7/min, 서버당 서비스율 4/min, 이용률 7/8=0.875, 1,000회 반복, 실행 길이 3,000 시간단위라는 조건에서 다음 결과를 제시한다. 원문의 빈 시스템 시작 및 유한 관측도 별도 오차 원인이 될 수 있다.

| 방법 | 시간 간격 [min] | 시스템 평균 고객 수 [명] 및 보고 95% CI | 평균 시스템 체류시간 [min] 및 보고 95% CI |
|---|---:|---|---|
| 대기행렬 이론값 | 연속 | 7.466 | 1.066 |
| DES | 사건 시간 | 7.449 [7.374, 7.524] | 1.065 [1.064, 1.067] |
| DTS | 0.02 | 8.088 [8.037, 8.139] | 1.157 [1.150, 1.164] |
| DTS | 0.002 | 7.470 [7.426, 7.514] | 1.068 [1.062, 1.074] |

출처: 위 원문 Table 1, https://www.informs-sim.org/wsc10papers/135.pdf . 표의 CI는 논문에 표시된 정밀도로 적었다.

[산술 도출] 0.02분 DTS의 평균 고객 수 상대 오차는 $100(8.088-7.466)/7.466\approx8.33\%$, 체류시간은 $100(1.157-1.066)/1.066\approx8.54\%$다. 두 CI 모두 이론값을 포함하지 않는다. 해당 조건에서 반복 수가 많아도 모형 오차는 남았다. 이 결과는 표본 오차와 이산화에 의한 오차를 구별해야 한다는 직접 사례다.

[문헌 실험] Table 2는 정확도와 시간의 상충도 보고한다. k는 서버 수, $\rho$는 이용률이다. 아래 error는 원문 Err%이며 runtime은 같은 표의 값으로, TAKT wall time으로 전용하지 않는다.

| k, $\rho$ | 방법 | 원문 Err% | 원문 runtime |
|---|---|---:|---:|
| 5, 0.1 | DES | 0.0 | 0.28 |
| 5, 0.1 | DTS 0.05 min | 97.4 | 0.025 |
| 5, 0.1 | DTS 0.0002 min | 0.2 | 4.8 |
| 3, 0.95 | DES | 0.5 | 1.58 |
| 3, 0.95 | DTS 0.05 min | 19.2 | 0.05 |
| 3, 0.95 | DTS 0.002 min | 8.2 | 9.22 |
| 3, 0.95 | DTS 0.0002 min | 3.2 | 24.5 |

출처: https://www.informs-sim.org/wsc10papers/135.pdf , Table 2. 예컨대 첫 조건의 미세 DTS runtime/DES runtime은 $4.8/0.28\approx17.1$배(산술 도출). 반면 거친 DTS는 훨씬 빠르나 오차가 크다. 동일 표에서 k=5, $\rho=0.9$의 DTS 0.05, 0.02, 0.002, 0.0002분의 Err%는 각각 3.8, 11.9, 8.1, 0.7로 보고되어 관찰된 오차가 단조 감소한다고도 할 수 없다.

**주의**: 이 논문은 순서만 바꾼 통제 실험이 아니다. 연속시간 과정과 이산시간 근사를 비교하여 도착·서비스 분포 근사와 시간 해상도 효과가 함께 포함될 수 있다. 따라서 8.33%를 TAKT의 배차 편향으로 환산하거나, 이 논문으로 30초가 부적절하다고 판정하는 것은 오용이다. 정확한 자동차 인바운드 대응 계수: not found.

### 2.2 반대로 순서 선택이 대기시간을 바꾸지 않는 경우도 있다

Muhammad El-Taha, 2023, “A Review of the Discrete-Time Queueing Theory,” Advances in Operations Research, article 6620393. https://doi.org/10.1155/2023/6620393 ; https://onlinelibrary.wiley.com/doi/10.1155/2023/6620393 . 검색으로 색인된 본문과 표를 확인했으며 출판사 직접 열기 제한이 있었다.

[문헌/조건부] 저자는 이산시간 단일 서버 대기행렬에서 도착과 출발을 처리하는 다섯 가지 규약과 서로 다른 관측 시점을 구별한다. 특정 Bernoulli 도착·geometric 서비스 모형에서 다섯 규약의 고객 대기시간 분포가 같아지는 결과를 제시한다. 그러나 시점별 시스템 내 고객 수/빈 상태 확률은 동일하지 않을 수 있다. 이는 “동시 사건이 있으니 반드시 모든 KPI가 변한다”는 주장에 대한 반례다. 같은 원문 Table 1과 결론 참조.

예를 들어 도착확률 $\alpha$ [1/slot이 아닌 무차원 확률], 서비스 완료확률 $\beta$ [무차원/slot의 사건 확률], $0<\alpha<\beta<1$, $\rho=\alpha/\beta$, $\gamma=\alpha(1-\beta)/[\beta(1-\alpha)]$를 두면 early arrival system에서 관측 정의에 따라 빈 상태 확률 $1-\gamma$와 $1-\rho$가 달라진다. $\alpha=0.2,\beta=0.4$를 대입하는 합성 예에서는 $\rho=0.5,\gamma=0.375$이므로 각각 0.625, 0.5다. [도출, 실제 관측 아님]. 출처: https://doi.org/10.1155/2023/6620393 .

물류에서의 경고: 평균 대기시간이 그대로여도 가용 트럭 수, 라인 기아, 후보 집합, blocked 작지 또는 원장 관측 시점은 달라질 수 있다. 대기시간 일치만으로 스냅숏이 올바른지 판정하지 않는다.

Rein Nobel, 2016(온라인 2015), Annals of Operations Research 247, pp.37–63, https://link.springer.com/article/10.1007/s10479-015-1904-7 . [문헌] 이산시간 retrial queue에서 한 슬롯 안의 도착과 서비스 종료 순서가 중요한 이유를 설명한다. 도착 처리 후 서비스 종료라면 도착 고객이 이미 점유된 서버를 보고 재시도 궤도로 갈 수 있고, 종료를 먼저 처리하면 같은 슬롯에 유휴 서버를 이용할 수 있다. 이는 가용 트럭/도크 해제 경계와 구조적으로 유사하다. 반면 실무의 재시도 간격과 현장 우선권이 다르면 정량 대응은 불가능하다. 본 프로젝트에는 early/late arrival라는 명칭을 그대로 붙이지 않고 '누가 언제 무엇을 볼 수 있는가'를 명세해야 한다.

### 2.3 2021 ROSS 실험: 재현 실패는 분명하지만 무편향성의 범위는 좁다

Neil McGlohon & Christopher D. Carothers, 2021, WSC, “Toward Unbiased Deterministic Total Orderings of Parallel Simulations with Simultaneous Events.” 지정 출처 https://ieeexplore.ieee.org/abstract/document/9715459 ; 공개 원문 https://informs-sim.org/wsc21papers/005.pdf ; 상세 기술보고서 https://arxiv.org/abs/2105.00069 및 https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf .

[문헌 실험] 일반 조사에서 이미 제시한 Event-Ties Table 2를 새로운 관점에서 해석한다. 처리 net events가 39,190,528로 같지만 tie-break가 없으면 rank 1,32,128의 LP1 값은 각각 35.0814, 34.4111, 34.4010, tie-break가 있으면 34.7264로 일치한다. 단위는 물리량이 아닌 벤치마크 상태값이다. 출처: 기술보고서 Table 2. 이 사례에서 **처리한 사건 수가 같다는 것, 입력 시드가 같다는 것, 상태가 같다는 것은 서로 다른 주장**이다.

[문헌 실험] 네트워크 workload에서 모델 난수는 고정하고 순서 난수만 바꾼 1,000회 실행이 지연 분포의 변동을 보였다. 이 표본은 서로 다른 배포 외생 세계 1,000개가 아니다. 같은 네트워크/외생 설정에서 순서 선택의 조건부 변동을 측정하는 것이다. 출처: WSC §6.1, https://informs-sim.org/wsc21papers/005.pdf .

[한계] 위 논문의 unbiased는 엔진이 임의로 낮은 식별자 등에 우선권을 주는 문제를 대상으로 한다. 이것이 실제 고객·도크의 FCFS, 예약, 운전자 규칙에 대해 무편향이라는 뜻은 아니다. 독립 순서 키와 영지연 인과의 보존이 전제다. 독립적인 제3자의 동일 벤치마크 재현 실패 연구: not found. 출처 논문 자체에서 수정 전 rank별 재현 실패가 관찰되었다는 사실과 독립 replication failure를 구별한다.

### 2.4 2023 tie-break 연구의 '차이 없음'을 과대 해석하면 안 된다

Andrea Piccione & Alessandro Pellegrini, 2023, IEEE/ACM 27th DS-RT, pp.74–83, “Practical Tie-Breaking for Parallel/Distributed Simulations.” DOI https://doi.org/10.1109/DS-RT58998.2023.00018 ; 지정 https://ieeexplore.ieee.org/abstract/document/10305602 ; 저자 공개 원문 https://www.alessandropellegrini.it/publications/Pic23c.pdf .

[문헌 실험] TBC 모델은 동시 사건 처리 순서의 영향을 견뎌 tie-break 없이도 실행 가능한 응용 사례로 선택되었다. Fig. 9에서 거시 결과는 눈에 띄게 다르지 않았으나 같은 PRNG 시드에서도 일부 궤적 차이가 있었다. Table 1의 TBC 설정은 16,384 LP, 200만 agents, 1,000 simulated days, 약 7.39억 committed events다. 이 수백만 agents나 수억 사건은 독립 정책 검증 표본 수가 아니다. 출처: https://www.alessandropellegrini.it/publications/Pic23c.pdf , §5/Table 1/Fig. 9.

이 결과의 비판적 읽기:
- 순서 충돌에 강한 모델에서 거시 지표가 비슷한 것은 충돌에 취약한 모델에서도 그럴 것이라는 근거가 아니다.
- 눈에 보이는 거시 궤적 유사성은 통계적 동등성 검정이나 현장 타당성 검증을 대신하지 않는다.
- payload 비교의 결정론은 payload 값, 직렬화 규약, 의미 없는 식별자 이름을 물리적 우선권으로 바꾸지 않는다.
- 성능은 tie 발생 밀도에 의존한다. PHOLD/TBC처럼 tie가 적은 경우와 E-TIES에서 큐 추출 비용이 커지는 경우가 달랐다. 저자들은 E-TIES의 성능 차이를 rollback 증가만으로 설명할 수 없다고 보고했다. 대안적인 재정렬 시도도 rollback 때문에 성능이 나빠질 수 있음을 기술한다. 같은 논문 결과 절과 Figs.5–9 참조.

정밀한 그래프별 수치·원시 실험 데이터: not found(이번 원문 그림 screenshot 요청 실패, 본문과 표를 사용). 2021/2023 연구 모두 정확한 단일 스레드 TAKT 오버헤드나 비용 효과를 보고하지 않는다.

### 2.5 AFIT 논문: 제목에 끌려 수치를 채워 넣지 말아야 한다

John M. Carboni, 2019, Air Force Institute of Technology 석사학위 논문, “The Effect of Modeling Simultaneous Events on Simulation Results,” AFIT-ENG-MS-19-M-014. https://scholar.afit.edu/etd/2249/ .

기관 초록은 동시 사건의 명시적인 처리 순서 모형이 결과에 중요할 수 있다고 설명하며 Classic DEVS와 PythonPDEVS를 대상으로 한다. 원문 다운로드 https://scholar.afit.edu/cgi/viewcontent.cgi?article=3250&context=etd 는 접근 제한으로 실패했다. 실험별 효과 크기, 표, 무효과 조건, 소스, 독립 재현: **not found**. 이 연구를 방향성 참고로만 사용한다.

### 2.6 원자 갱신과 무작위화 자체의 실패: 자원 충돌 연구

Mingyu Yang, Philipp Andelfinger, Wentong Cai & Alois Knoll, 2018, ACM SIGSIM-PADS, pp.129–132. https://doi.org/10.1145/3200921.3200940 ; 저자 공개 원문 https://philipp-andelfinger.net/pdfs/yang2018evaluation.pdf .

[문헌 실험] 공간 자원에 대한 agent 이동 충돌 연구는 고정된 처리 순서가 공간 방향의 편향으로 나타나는 사례를 다룬다(Fig.2). 초기화에서 한 번만 순서를 무작위화해도 고정 우선권이 이후 반복에서 지속될 수 있다. 경쟁에서 atomic operation으로 하나의 승자를 확보하는 것과 동등한 우선권을 보장하는 것은 다르다. 특정 GPU segregation 실험에서 전역 후보 탐색 접근의 성능 비용은 다른 방식보다 약 2,000배 큰 사례가 보고되었다. 이것은 해당 구현과 공간 탐색의 사례이지 TAKT 원자 갱신 비용의 추정치가 아니다. 논문 모형의 가용 위치와 이동 agent 수의 관계 같은 전제 또한 차량 부족 상황으로 그대로 옮길 수 없다. 출처: 동일 원문.

Wen Jun Tan, Philipp Andelfinger, Yadong Xu, Wentong Cai, Alois Knoll & David Eckhoff, 2020, WSC, pp.182–193. https://doi.org/10.1109/WSC48552.2020.9383962 ; https://informs-sim.org/wsc20papers/015.pdf .

[문헌 실험] agent 기반 시뮬레이션의 동기적/비동기적 상태 갱신 비교는 순차 갱신의 혼합 시점 상태, 고정 차선 순서에 따른 우선권, 동기적 갱신 후 충돌 해결의 부담을 보여준다. 상태를 일괄 읽더라도 동일 자원에 대한 여러 제안이 충돌할 수 있고, 반복적인 충돌 해결이 다른 충돌을 발생시킬 수 있다. 혼잡도·스레드 수에 따라 비용/확장성의 상충이 나타나며 동기화가 항상 빠르거나 느린 것은 아니다. 원문 결과 절 참조. 정확한 그래프별 수치는 그림 확인 실패로 not found.

**적용상의 반대 결론**: "원자 단계로 바꾸면 편향이 제거된다"는 주장을 승인하지 않는다. 원자 갱신과 자원 배정(누가 이기는가), 정보 공개(언제 보는가), 갈등 해결의 종료 조건을 각각 검증해야 한다. 이는 위 연구의 물류 적용에 대한 제안이다.

## 3. 같은 틱·인과·관측 시점의 숨은 가정

### 3.1 진짜 동시 사건과 양자화 동시 사건

[정의/제안] $\tau_e$는 사건 e의 물리 시각 [s], $\Delta$는 틱 간격 [s/tick], $Q_\Delta$는 기록 시각 양자화 함수. 예를 들어 바닥 규약이면

$$k_e=\lfloor\tau_e/\Delta\rfloor,\qquad \tau_e\in[k_e\Delta,(k_e+1)\Delta).$$

같은 $k$는 같은 $\tau$를 뜻하지 않는다. 엔진이 올림·반올림 또는 완료 경계 기준을 사용하면 의미가 바뀐다. SimPy 공식 설명 또한 시간 해상도로 구별되는 사건이 같은 시각에 모일 수 있음을 다룬다. https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html . 실제 TAKT 양자화 방식은 not found.

같은 물리 시각 안의 인과는 논리적 microstep $\mu$ [무차원]로 표현할 수 있다. $(\tau,\mu)$의 사전식 순서는 물리 지연을 추가하지 않는다. 그러나 $\mu$로 모델의 실제 물리 선후가 증명되는 것은 아니다. 실용적 영지연 코드의 예: https://github.com/smiz/adevs/blob/main/test/sd_time_test_2.cpp .

**실패 조건**: 모든 동일 틱 사건에 작은 임의 jitter를 붙여 실제 시간으로 밀어내면 운행 제한, due 시각, 동일 틱 도착을 전제로 한 거래와 원장 샘플링 자체가 바뀔 수 있다. ROSS 논문에서도 시간에 noise를 추가하는 관행을 대안으로 논의하지만 편향 가능성을 지적한다. https://informs-sim.org/wsc21papers/005.pdf . 순서 실험에서 논리 키 대신 물리 시각을 수정하지 않는다.

### 3.2 부분순서는 업무 제약이지 프로그램의 호출 순서가 아니다

[확립/적용 도출] $P_k=(E_k,\prec)$, $E_k$는 경계 k에서 처리할 사건(영지연 자식은 동적 추가), $e\prec f$는 증거가 있는 필수 선후. 인과 부분순서와 가능한 총순서의 구별: Leslie Lamport, 1978, Communications of the ACM 21(7), pp.558–565, https://lamport.org/pubs/time-clocks.pdf .

| 사건 쌍 | 필수 간선의 근거가 있을 때 | 근거 없을 때의 주의 |
|---|---|---|
| 하역 완료→재고 게시 | 해당 화물이 실제 사용 승인돼야 게시 가능 | 별개 입고나 품목 사이에는 자동 간선 금지 |
| 트럭/도크 해제→해당 자원 사용 commit | 작업 완료 및 합법적인 가용 상태가 필요 | 다른 차량의 release와 단순 후보 계산은 별개 |
| 모든 BOM 확보/예약→배치 시작 | 부분 소비·재고 음수 금지 | 두 작지의 공유 재고 경합을 기존 배열 순서로 '인과' 확정하지 말 것 |
| 관측→결정→commit | 동일 정책의 입력과 출력 계약 | release가 snapshot 이후 유효해지는 것이 정상일 수 있음 |
| 실제 운전·휴식 종료→합법적 운행 | 기존 물리적·법적 제한 | tick 내 임의 순서 때문에 휴식 시간을 단축하지 말 것 |
| 작지 close→지각 원장 | 기존 1회 청구 규칙 | 새로운 미종료 청구를 끼워 넣지 말 것 |

표는 TAKT 적용 제안이며 실제 업무 SOP의 검증 결과가 아니다. 이론·구현 근거: https://informs-sim.org/wsc21papers/005.pdf ; https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/p716-chow.pdf .

비교불가능 $e\parallel f$는 $e\not\prec f$ 그리고 $f\not\prec e$다. **비교불가능과 독립은 다르다.** 공유 재고에 쓰는 두 사건이 서로 경쟁해도 물리적 선후가 미정일 수 있다. 반대로 동일 품목에 대한 독립 입고 합계가 교환 가능할 수도 있다. 모든 read/write 충돌에 기존 순서 방향의 간선을 추가하면 검증 대상인 임의 순서를 DAG 속에 숨겨 버린다.

허용 선형 확장 집합:

$$\mathcal L(P_k)=\{\sigma\in\mathrm{Perm}(E_k):e\prec f\Rightarrow \mathrm{pos}_\sigma(e)<\mathrm{pos}_\sigma(f)\}.$$

실제 물리 선후가 알려져 있으면 바꿀 수 없다. 자원 경합에 따라 한 행동이 불가능해지는 경우는 선후 규칙 위반과 구별하여 실행가능성의 결과로 기록한다. 부모가 자식의 사건을 생성하는 영지연 상황에서 초기 이벤트 목록만 shuffle하면 누락·선행 실행이 생길 수 있다. ROSS의 영지연 문제 및 일반 조사 참조: https://informs-sim.org/wsc21papers/005.pdf .

### 3.3 순서가 무의미한 조건을 먼저 증명할 수 있는가

[수학적 도출] $S$는 모든 관련 상태, $F_e$는 사건 전이 함수다. 사건 순서가 영향을 주지 않는 충분조건은 각 도달 가능한 공통 시작 상태에서 비교불가능한 인접 사건 쌍에 대해

$$F_f(F_e(S))=F_e(F_f(S))$$

이고 양쪽의 전제조건, 관측된 출력, 예약, 법적 상태, 원장, 생성/취소 사건, 난수 대응까지 동등하다는 것이다. 고정 유한 DAG의 임의 두 선형 확장은 비교불가능 인접 원소 교환으로 연결할 수 있다(첫 원소를 앞으로 이동하는 귀납적 구성). 따라서 각 교환에서 동일성을 유지하면 모든 확장의 결과가 같다. 동적으로 생성되는 사건에는 해당 도달 상태와 동적 DAG에도 같은 조건이 필요하다.

공유 상태가 전혀 없는 두 사건은 검증 가능한 충분조건 후보지만 외부 출력, 전역 난수, 미래 사건이 공유되면 성립하지 않을 수 있다. 마지막 재고 합계만 일치한다고 병합하면 안 된다. 다음은 알고리즘적 경계다.

Sheldon H. Jacobson & Enver Yücesan, 1999, Operations Research 47(3), pp.476–481, https://doi.org/10.1287/opre.47.3.476 ; 관련 1995 RAIRO 29(3), pp.353–369, https://www.numdam.org/item/RO_1995__29_3_353_0.pdf . [문헌] 사건 순서에 관련한 도달 가능성/정렬 문제의 계산 복잡성을 다룬다. 모든 실제 대규모 모형에 대해 자동으로 순서 안전성을 판정할 수 있다고 가정하지 않는다. 유한한 국소 반례의 완전 탐색까지 불가능하다는 뜻은 아니다.

Cormac Flanagan & Patrice Godefroid, 2005, POPL, pp.110–121, “Dynamic Partial-Order Reduction for Model Checking Software,” https://doi.org/10.1145/1040305.1040315 . [문헌/전용 한계] 실행 중 발견한 상호작용을 통해 대체 스케줄을 탐색하는 방법을 제공한다. TAKT에서 이를 사용하려면 교환성과 의존성 추출이 정확하다는 증거가 별도로 필요하다. 순서 민감 사건만 탐색하는 최적화가 실제로 전체를 커버한다는 proof 및 비용: not found.

### 3.4 같은 decision snapshot도 항상 공정한 것은 아니다

[제안] 의사결정 경계를 $g$ [물리 시각과 논리 단계], 정책 a의 상태를 $S^a_g$라 하자.

$$A^a_g=\pi_a(\operatorname{observe}(S^a_g,\mathcal F_g),U^a_g),\quad A^a_g\in\mathcal A(S^a_g).$$

$\mathcal F_g$는 공개 가능한 정보의 규칙, $U^a_g$는 정책 난수, $\mathcal A$는 실행가능 후보 집합. 두 정책이 과거 다른 결정을 했다면 상태 $S^A_g,S^B_g$가 다른 것은 정상이다. **같아야 할 것은 스냅숏을 제공하는 규칙과 기회이지 강제로 동일한 상태는 아니다.**

실패 사례(합성):
1. 후보 B만 하역 완료 후 재고를 보고 A는 하역 전 재고를 보면, 더 좋은 예측처럼 보이는 정보 특혜가 생긴다.
2. 정해진 판단 시점 이후의 하역 완료를 모든 정책에 먼저 보여주어도 미래 정보 이용이라는 오류가 남는다.
3. 이미 트럭 해제가 유효한 경계에서 이전 스냅숏을 강제로 고정하면 모든 정책이 공통으로 인공 지연을 겪을 수 있다. '모두에게 같은 오류'는 상대 효과까지 항상 상쇄하지 않는다.
4. 관측 시점과 commit 시점 사이에 다른 작지가 같은 재고를 예약하면 stale snapshot이 된다. 재검증 실패의 처리 방식에 따라서도 정책 차이가 발생할 수 있다.

출처(동기 갱신과 경쟁의 구조적 선례): Tan et al., 2020, WSC, https://informs-sim.org/wsc20papers/015.pdf ; Yang et al., 2018, SIGSIM-PADS, https://philipp-andelfinger.net/pdfs/yang2018evaluation.pdf . 위 물류 사례는 본 보고서의 도출이다.

## 4. 널리 쓰는 tie-break와 원자 처리의 실패 모드

### 4.1 FIFO를 전제로 해도 숨은 우선순위가 존재할 수 있다

[관행/오용] SimPy 가이드는 같은 시각에 등록된 사건을 FIFO로 설명한다. 하지만 API에는 URGENT=0(프로세스 초기화 및 interrupt)과 NORMAL=1 우선순위가 있다. https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html ; https://simpy.readthedocs.io/en/latest/api_reference/simpy.events.html . GitLab issue #122에서는 사용자가 초기화 우선순위 문제를 제기했다: https://gitlab.com/team-simpy/simpy/-/issues/122 . 이 이슈는 재현된 동료평가 연구가 아니라 사용자 문제 제기이며, 해당 도구의 오류라는 판정이 아니다. 이슈의 정확한 게시 연도: not found.

ns-3 공식 문서도 동일 시간에는 증가하는 unique ID로 FIFO를 정의하고, 사건 실행 자체는 시뮬레이션 시간 0을 소비한다고 설명한다. 시간이 필요한 작업은 후속 사건으로 표현해야 한다. https://www2.nsnam.org/docs/release/3.45/manual/html/events.html . 단순 FIFO에 실제 작업 시간·도크 점유를 맡겨서는 안 된다는 구조적 선례다.

[제안] TAKT의 결정론 팔은 현재 ready set에 있는 사건 중에서 문서화된 의미 우선순위와 안정 ID를 비교한다. 같은 물리·논리 규약에서 단지 이름, 배열 인덱스, 생성 순번, 객체 등록 순서를 역전해도 (그 값이 업무적 의미를 갖지 않는다면) 결과가 불변인지 검사한다. 이름이 실제 우선순위라면 이 검사는 해당 ID 의미를 바꾸는 잘못된 개입이다. 비교함수 자체의 추이성, 반대칭성, 동일 입력의 안정성도 검사한다. 비교할 때마다 난수를 새로 뽑아 두 원소의 우선권을 정하면 순환 가능성이 있어 정렬의 총순서 조건을 깨뜨린다. ROSS 접근과 비교: https://informs-sim.org/wsc21papers/005.pdf .

### 4.2 무작위 ready set 선택은 전체 순열 균일 표집이 아니다

[수학적 반례] $A\prec B,A\prec C$이고 D가 독립인 4사건 DAG를 보자. A부터 시작하면 남은 B,C,D의 가능한 순서가 6개, D부터 시작하면 A 다음에 B,C를 고르는 2개, 총 8개다. 전체 선형 확장의 균일 표집이면 첫 사건 A의 확률은 6/8, D는 2/8이어야 한다. 그러나 각 ready set에서 동전처럼 균일 선택하면 첫 사건 A,D 각각 1/2다. 두 방식은 다르다.

$$P_{\mathrm{ready}}(\sigma)=\prod_{j=1}^{m}\frac{1}{|R_j(\sigma)|}.$$

$m$은 사건 수, $R_j$는 j번째 처리 직전 준비된 사건 집합. 일반적으로 이 값은 $1/|\mathcal L(P)|$가 아니다. 정확히 균일하게 뽑으려면 (작은 정적 DAG의 경우) 각 선택 이후 남은 확장 수 $N(P\setminus e)$를 세어 확률 $N(P\setminus e)/N(P)$로 선택할 수 있다. 무제약 사건에 i.i.d. 연속 난수 키를 한 번 부여해 정렬하면 모든 순열이 균일하지만 인과 제약이 추가될 때 그러한 단순한 결론을 가져올 수 없다. [도출] 기존 일반 조사 및 ROSS의 제한 조건과 대조: https://informs-sim.org/wsc21papers/005.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md .

**실패 조건**:
- 전체 확장의 균일성, 각 시점 ready 사건의 동등 확률, 각 자원 경쟁자의 공정성, 현장의 실제 빈도는 네 가지 다른 목표다.
- 한 번 무작위화한 고정 ID는 반복 기회에서 특정 트럭에 지속 우선권을 줄 수 있다(Yang et al. 2018, https://philipp-andelfinger.net/pdfs/yang2018evaluation.pdf).
- 물리적 예약·선착순·안전 우선권을 무작위화하면 오히려 유효한 규칙을 파괴한다.
- 미지의 실제 순서 분포를 균일이라고 가정하여 평균 효과를 곧 배포 효과로 부르면 안 된다. 실제 조건부 순서 분포: not found.

[권고] 적은 충돌은 전수 열거, 큰 충돌은 정의한 스트레스 분포 아래 표집하고 최악 witness를 보존한다. 균일성의 종류와 조건을 명시하며 결과를 구분한다.

### 4.3 원자적인 단계 갱신이 오류를 숨기는 경우

[제안/가상 반례] 재고 $I=1$개, 같은 경계에서 두 작지 j=1,2가 각각 한 개씩 예약하려 한다. 둘 다 immutable snapshot에서 $I\ge1$을 확인한다. '읽기 분리'만으로는 둘 다 승인될 수 있다. 동시 승인 결과 $1-1-1=-1$개로 음수다. 나중에 max(0,I)로 보정하면 물량 보존을 깨뜨리거나 실제 경쟁 탈락을 숨긴다.

원자 자원 승인 변수 $x_j\in\{0,1\}$, 필요 수량 $b_{ji}$ [개/작지] 및 현재 사용 가능 재고 $I_i^{avail}$ [개]에 대하여

$$\sum_j b_{ji}x_j\le I_i^{avail}\quad\forall i,\qquad \sum_{j:v\in j}x_j\le1\quad\forall v.$$

둘째 식은 해당 순간 한 차량을 동시에 사용하는 상호배타 행동에 적용한다. 전체 BOM·도크·운전자 시간·예약 조건도 함께 승인해야 한다. 제약을 만족하는 여러 해 중 ID가 작은 작지만 고르는 것은 여전히 정책이다. 어떤 일괄 최적화기로 선택할지는 기존 정책을 유지하는 비교와 구별되는 변경이다.

단계 후보(명시적 대안): (i) 실제 발생 및 유효성이 확인된 해제/입고/외생 release 수집, (ii) 동일 스냅숏에서 생산·배차 의도 생성, (iii) 승인/충돌 해결 및 모든 제약 재검증, (iv) 원자 commit, (v) 기존 원장 관측. 이 순서는 예시이고 실제 현장 정보 유효 시각을 승인받지 않은 가정이다. 실제 하역 승인 전에 이 단계를 적용하면 look-ahead가 된다. 집합으로 모아 netting하는 방식도 중간 재고 용량·승인·점유의 실제 전제조건을 지워서는 안 된다.

같은 물리 시각 안에 처리하는 재시도 연쇄는 최대 논리 깊이, 진전 조건 및 cycle 검출을 가져야 한다. 모든 갱신이 멱등·단조라는 증거 없이 '고정점에 도달할 때까지' 반복하면 영지연 무한 루프 또는 기존보다 많은 재시도 기회를 만들 수 있다. 동기/비동기 충돌 해결의 실증 근거: https://informs-sim.org/wsc20papers/015.pdf ; https://philipp-andelfinger.net/pdfs/yang2018evaluation.pdf . DEVS confluence의 형식적 선례: Alex ChungHen Chow & Bernard P. Zeigler, 1994, WSC, https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/p716-chow.pdf . confluence 함수가 존재한다는 것만으로 공정한 경합이 정의된 것은 아니다.

## 5. TAKT에서 실제로 찾아야 할 최소 반례

이 절의 모든 숫자는 **합성 witness**이며 실제 물류 결과가 아니다. 구조의 문헌 근거는 Peschlow & Martini, 2007, NSTools, https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; Nobel, 2016, https://link.springer.com/article/10.1007/s10479-015-1904-7 ; ROSS, https://informs-sim.org/wsc21papers/005.pdf .

### 5.1 순서 하나로 정책의 상대 비용이 반전되는 구체적 예

라인 P,Q는 한 개의 부품이 필요하고 수요가 이미 존재한다. 기준 A는 P의 입고와 배치 검사 시각이 같은 틱으로 기록되며 Q의 재고는 충분하다. 후보 B는 반대로 Q의 입고와 배치 검사가 같은 틱에 있고 P의 재고는 충분하다. 이 차이는 앞선 고정 배차 의도가 야기한 정상적인 내생 상태 차이로 둔다. 다른 비용은 두 정책에 동일한 K [비용단위], 부족 상태가 다음 30초 검사까지 유지될 때 발생하는 정지 비용은 $c>0$ [비용단위/라인/tick]로 둔다.

동일한 위치별 순서 규칙 r1,r2를 A와 B 모두에 적용한다. 예시에서는 두 라인의 실제 선후를 확정할 물리 정보가 없으며 하역 게시와 배치 검사 모두 같은 기록 시각이라고 가정한다.

| 처리 규칙 | P에서의 순서 | Q에서의 순서 | A 비용 | B 비용 | 개선량 A−B |
|---|---|---|---:|---:|---:|
| r1 | 입고→검사 | 검사→입고 | K | K+c | −c |
| r2 | 검사→입고 | 입고→검사 | K+c | K | +c |

다른 외생 수요와 이미 선택한 행동을 고정했는데 정책 효과가 반전된다. 두 규칙의 실물적 타당성이 동일하다는 보장이 없으므로 이는 실측 효과가 아니라 **순서에 독립적인 정책 우위라는 보편 명제가 깨지는 구성**이다. 해당 경계에서 입고가 이미 사용 가능해야 한다는 실제 계약이 있으면 검사 선행은 허용 순서가 아니라 구현 오류다. 반대로 입고 유효 시점이 검사 이후라면 대기는 정상이다. 실제 계약이 없으면 편향의 방향을 판정할 수 없다.

### 5.2 반대 방향: 작은 틱·일괄 갱신에서 오히려 기존 개선이 사라지는 예

가용 트럭이 0대인 시점에 배차 스냅숏과 법적으로 가용한 트럭 해제가 같은 틱으로 기록된다. 현재 B의 호출 순서는 해제 이후 스냅숏, A는 해제 이전이라고 가정하면 B가 빠르다는 결과가 나온다. 그러나 동일 관측 계약을 적용하면 두 정책 모두 후보가 같아져 해당 우위가 사라질 수 있다.

반대로 현장 의사결정이 항상 해제 이전에 이뤄지는 경우에는 일괄 해제를 먼저 적용한 모형이 부당하게 두 정책에 차량을 보여주는 오류다. 또는 B만 미래 도크 슬롯을 예약하는 이점이 사라지지 않을 수 있다. 따라서 **어떤 결론도 실제 정보 계약 없이 확정하지 않는다.**

### 5.3 경계 내 잠깐의 실패와 진짜 기아를 구별

[제안] 단일 tick 중에 검사 실패가 기록되었더라도 동일 관측 계약 아래 실제로 다음 작업이 지연되지 않았고 원장 비용도 발생하지 않았다면, 이것을 곧바로 새로운 blocked 작지나 물리 정지로 세지 않는다. 반대로 마지막 재고가 같아도 작업 시작 지연, 추가 정지 charge, 다음 도크 예약이 달라졌다면 중요한 witness다.

$B_p(t)$를 원래 계약에서 라인 p의 부족에 의한 정지 여부(0/1), $B'_p(t)$를 대체 허용 순서의 같은 의미에서의 여부라 하자. 원인 분류의 예:

$$S_{\mathrm{only}}=\sum_p\int_0^T \mathbf1[B_p(t)=1,B'_p(t)=0,\ \text{당시 물리적 사용 가능 증명}]\,dt.$$

단위 line-seconds. 이 지표는 별도 진단이며 원장을 대체하지 않는다. 실제 물리적 사용 가능 증명이 없으면 order-sensitive block으로만 분류한다. 여러 원인에 동시에 해당하면 같은 정지 구간을 중복 합산하지 않는다.

## 6. 난수의 독립성과 짝 시드의 매칭을 혼동하지 말 것

Glasserman & Yao, 1992, Management Science 38(6), pp.884–908, “Some Guidelines and Guarantees for Common Random Numbers,” https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf . ROSS 분리 사례: https://ross-org.github.io/announcement/release-8.0.0.html .

[확립] 기준/후보 출력 $Y_A,Y_B$의 짝 차이 분산은

$$\operatorname{Var}(Y_A-Y_B)=\operatorname{Var}(Y_A)+\operatorname{Var}(Y_B)-2\operatorname{Cov}(Y_A,Y_B).$$

동일한 물리 세계를 매칭해 공분산이 양수가 되는 경우 CRN은 정밀도에 도움이 된다. 공분산 부호가 항상 양수라는 보장은 없으며 CRN은 시뮬레이터 자체의 편향을 수정하지 않는다.

[제안] 난수 키를 외생 세계 $K_X$, 정책 내부 $K_P$, 사건 tie $K_R$로 도메인 분리한다. 순서 실험에서는 $K_X,K_P$ 및 고정된 행동 테이프를 보존하고 $K_R$만 변화시킨다. 의미상 대응되는 사건에 stable ID로 순서 키를 연결한다.

$$u_e=\operatorname{PRNG}(K_R,\operatorname{semanticId}(e)),\quad K_R\ \text{실험 설계상}\ \perp (K_X,K_P).$$

$u_e$는 무차원 우선권. 의사난수의 이론적 독립성 증명이 아니라 실험 키 분리와 소비 순서 격리라는 구현 조건이다. 생성 순번으로 semantic ID를 만들면 정책·순서 변경이 ID와 미래 난수를 재배치할 수 있으므로 근본 문제가 남는다. 서로 다른 정책에서 추가로 발생한 내생 서비스는 의미상 같은 기회일 때만 매칭한다. 누적 사용시간에 의존하는 고장 등을 강제 동일 시각에 발생시키지 말고 같은 잠재 난수와 위험모형을 사용한다. 순서만 비교하는 국소 replay에서는 이미 존재하는 사건의 payload와 행동을 고정할 수 있다.

난수 오용의 진단:
- 외생 입력 hash가 다르면 순서 단독 개입이 아니다.
- 같은 seed 숫자라도 RNG 소비 순서가 바뀌면 같은 외생 실현이라는 주장이 실패한다.
- tie 난수로 실제 시각을 흔들거나 정책 난수 소비량을 바꾸면 순서 외 개입이다.
- 한 외생 세계에서 1,000개 tie seed를 실행해도 배포 세계의 1,000개 독립 표본은 아니다.
- 별도 난수 스트림만으로 공유 baseline 비교 사이의 통계 의존성이 사라지지 않는다.

근거: McGlohon & Carothers, 2021, https://informs-sim.org/wsc21papers/005.pdf ; Glasserman & Yao, 1992, 위 원문. ROSS의 실제 코드 근거는 다음 절 참조.

## 7. 공개 구현·벤치마크에서 무엇을 검증하지 못하는가

아래는 이번에 공개 소스·디렉터리를 확인한 참조 구현이다. 실행·성능 재현·TAKT 이식은 하지 않았다. 라이선스/빌드 버전의 최종 배포 적합성: not found.

| 구현·경로 | 확인 내용 | 남은 실패 위험/검증 범위 |
|---|---|---|
| ROSS v8.0.0, core/tw-event.c | 실제 소스의 rollback 분기에 core_rng의 tie-break 난수 소비를 되돌리는 tw_rand_reverse_unif 호출(265행 부근)을 확인 | rollback 후 RNG 복원까지 필요함을 보여준다. 코드 한 줄이 전체 정책 공정성·정확성을 보증하지 않음 |
| ROSS v8.0.0 PHOLD | 공개 models/phold | tie가 희소한 설정의 성능만 측정하면 동시 경쟁의 정확성·오버헤드가 가려질 수 있음 |
| Adevs, test/sd_time_test_2.cpp | 소스 열람. sd_time<int>, 양의 시간과 0 시간 전이 반복, A→B 출력 연결, listener 및 예상 시각에 대한 assert | 실제 superdense 시간 회귀시험 출발점. 업무 경쟁·법규·재고 원장 검증은 없음 |
| Adevs, test/atomic_test.cpp | 소스 열람. 10회 내부 전이 및 분리된 output/state 호출 검사; delta_conf 함수 존재. test5는 예정된 내부 사건 이전에 외부 입력 | confluence 함수가 있거나 기본 atomic test가 통과해도 같은 경계 충돌 규칙의 전수 검증이 아님 |
| Adevs, test/zero_time 및 sched_benchmark1.cpp | 공개 경로 확인 | 구체적 zero-time 성능·커버리지 미측정 |
| Cadmium v2, test/devstone 및 test/core_modeling/test_atomic.cpp | GitHub API 디렉터리/파일 확인 | 모델 계층/성능 벤치마크를 공장 기아·동등성의 검증으로 간주하면 안 됨 |

출처:
- ROSS 공개 코어: https://github.com/ROSS-org/ROSS/blob/v8.0.0/core/tw-event.c ; 릴리스 https://ross-org.github.io/announcement/release-8.0.0.html ; PHOLD https://github.com/ROSS-org/ROSS/tree/v8.0.0/models/phold .
- Adevs: James Nutaro의 도구, https://web.ornl.gov/~nutarojj/adevs/ ; https://github.com/smiz/adevs ; https://github.com/smiz/adevs/blob/main/test/sd_time_test_2.cpp (읽은 blob 7e6b0df88331cce2ccc281c502d2d4e5c1e456a3); https://github.com/smiz/adevs/blob/main/test/atomic_test.cpp (blob a6ae94c4e11688bcc445c30916b58cb39dffcc77); https://github.com/smiz/adevs/tree/main/test/zero_time ; https://github.com/smiz/adevs/blob/main/test/sched_benchmark1.cpp .
- Cadmium: https://github.com/SimulationEverywhere/cadmium_v2/tree/main/test/devstone ; https://github.com/SimulationEverywhere/cadmium_v2/blob/main/test/core_modeling/test_atomic.cpp . 경로 확인만, 해당 테스트의 실제 결과 not found.

기존 일반 조사에 있던 Event-Ties/Stress 원본 소스와 Carboni의 실험 코드: 이번에도 not found. ROSS PHOLD로 이를 대체했다고 주장하지 않는다. 논문의 영지연 사슬·트리 설정을 독자 구현하여 비교할 수 있지만 그것은 원래 연구의 독립적 정확 재현과는 다르다. https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf .

### 7.1 반례 지향 벤치마크 요구사항

아래는 제안하는 최소 입력과 실패 오라클이다. 원문 모델의 복제라고 하지 않는다.

| ID | 시험 조건 | 반증/실패 판정 |
|---|---|---|
| N1 | 상태를 공유하지 않는 두 사건의 인접 교환 | 원장·미래 이벤트·난수 의미까지 달라지면 숨은 공통 부작용 |
| N2 | 하역→게시 유효한 경계, 재고 0, 검사 1회 | 이미 사용 가능해야 하는데 정지/재시도/비용이 생기면 인공 기아 |
| N3 | 실제 검사 이후 입고 유효 | atomic 팔에서 먼저 입고를 보여주면 look-ahead |
| N4 | 두 작지, 하나의 공통 부품, 서로 다른 BOM | 둘 다 승인 또는 부분 BOM 소비·음수 재고·clamp 보정이면 실패 |
| N5 | 트럭 휴식 종료 직전/경계/직후, 배차 commit | 기존 운전·휴식 조건 위반 또는 불합리한 가용 제외 |
| N6 | FIFO와 숨은 urgent, 등록 순서 반전 | 의미 없는 우선순위 또는 ID 변경만으로 판정 변경 |
| N7 | A→B,A→C,D 독립 DAG | 필수 간선 위반 0; '균일 확장' 주장 시 정확한 8개 확장 확률과 대조 |
| N8 | 영지연 사슬·fan-in·cycle, 상태 restore | 자식 선행·원장 중복·난수 복원 실패·무한 루프 |
| N9 | 같은 horizon 경계의 due/close | 기존 due 포함 규칙·정시율 분모·지각 1회 청구 보존 |
| N10 | 5.1의 두 라인 sign-flip 입력 | 동일한 의미 규칙으로 상대 비용 부호 반전 검출 |
| N11 | 이름/객체 등록/배열 인덱스 치환 | 의미 없는 이름 치환으로 선택 결과가 변하는지 검출 |
| N12 | 저밀도 tie와 고밀도 tie, 동일 물리 horizon | 정확성·시간·메모리를 분리; 저밀도 성능을 일반화 금지 |

설계 근거: ROSS https://informs-sim.org/wsc21papers/005.pdf ; Piccione & Pellegrini https://www.alessandropellegrini.it/publications/Pic23c.pdf ; Adevs 위 소스; Yang et al. https://philipp-andelfinger.net/pdfs/yang2018evaluation.pdf . 실제 통과/실패 결과는 not found.

## 8. 더 작은 틱도 반증 실험이지 정답은 아니다

### 8.1 충돌 수가 줄어든다는 주장에 필요한 가정

[도출] 설명용으로 두 독립 Poisson 외생 스트림의 발생률을 각각 $\lambda,\nu$ [1/s]라 하면 한 길이 $\Delta$의 슬롯에 두 종류가 각각 한 번 이상 발생할 확률은

$$p_\Delta=(1-e^{-\lambda\Delta})(1-e^{-\nu\Delta}).$$

$T$가 $\Delta$의 정수배일 때 두 종류가 함께 있는 슬롯의 기대 개수는 $(T/\Delta)p_\Delta$. $\lambda\Delta,\nu\Delta\ll1$이면 $\lambda\nu T\Delta$에 근사한다. 이는 독립 Poisson 가정의 직접 산술 도출이다. 따라서 그 조건에서만 해상도 개선으로 aliasing이 대략 간격에 비례하여 줄어드는 예를 들 수 있다. 실제 TAKT 도착·작업·배차 과정이 독립 Poisson인지: not found.

배치 release, 법정 휴식 종료, 정책 polling, 정해진 교대나 배송 창처럼 동일 물리 경계에 맞춰진 사건은 위 독립 가정을 만족하지 않을 수 있다. 모두 원래 30초 정수 경계에 놓여 있는 입력은 15/5/1초 격자로 단순 변환해도 동시성이 남는다. 더 작은 틱이 숨겨진 실제 sub-tick 시각을 복원하지 않는다. 시간 근사와 비단조 오차의 문헌 사례: Buss & Al Rowaie, 2010, https://www.informs-sim.org/wsc10papers/135.pdf .

### 8.2 틱을 줄이면서 다른 정책을 만들지 않는 실험

[제안] 30, 15, 5, 1초(설계자가 정한 시험점이지 권위 있는 표준이 아님). Leipzig $T=743400$초 예에서 30/15/5/1초 tick 수는 각각 24,780/49,560/148,680/743,400(산술 도출). 아래를 지켜야 원래 질문에 대한 해상도 민감도를 해석할 수 있다.

- 동일 물리 horizon, 수요, 경로, 초기 재고, 기존 법규의 실제 초 단위 제한, 하역/운행/생산 시간을 보존.
- 원래 30초마다 판단/재시도했다면 세밀한 격자에서도 30초마다 판단/재시도. 기존 event-driven 승인 규칙이 있다면 동일하게 보존. 1초마다 배차를 다시 호출하는 팔은 별도 정책 변경 실험이다.
- 실제 sub-tick 시각이 기록되어 있으면 그것을 사용한다. 없다면 경계 보존 팔과 사전 선언한 가능한 offset의 민감도 팔을 구별한다. offset을 실측 시간이라고 부르지 않는다.
- 원래 장부의 30초 관측 경계, 반올림, close 시 지각 비용을 유지하는 엄격 비교를 우선한다. 미종료 지각 추가 charge는 도입하지 않는다.
- 시간적분 방식의 별도 진단을 추가할 수 있으나 장부 자체를 재정의한다면 명시적인 대안 팔이다. 이벤트별 통행료·거리 기반 연료와 시간 비례 항목을 구별한다.
- 작은 틱에서 실제 법규 제한을 tick 수로 그대로 두면 물리 시간이 변경된다. 내부 규칙 540,1080,90,1320 ticks를 그대로 사용해야 한다는 뜻이 아니라 각각 16,200,32,400,2,700,39,600초에 해당하는 기존 내부 계약을 보존한다(산술 변환; 법률의 독립 검증 아님).

30초 안전성에 대한 공개 자동차 물류 연구, 적정 최소 틱, sub-tick 관측 분포: not found. 시간 이산화의 정확도/성능 비교 근거: https://www.informs-sim.org/wsc10papers/135.pdf .

## 9. 순서만 교환하는 반사실과 실제 정책 비교는 별개다

### 9.1 실험 A: 고정 행동의 국소 반증

[제안] 먼저 기존 실행과 계측 실행을 일치시킨다. 기준판 커밋, 전체 상태, 예정 사건 큐, 난수 상태·키, 장부, 법규 카운터, 정책 결정 및 후보 정보, 외생 테이프를 hash로 봉인한다. 단순한 최종 비용 일치보다 trace가 의미상 일치하는지 확인한다. 프로젝트에 snapshot/restore 및 COW 분기 구조가 있다는 내부 입력은 있으나 이번 실험에서 검증하지 않았다(공개 URL not found).

1. 첫 충돌 직전 동일 체크포인트를 restore한다.
2. 물리·법규·업무 계약이 강제하는 간선과 증거를 기록한다.
3. 비교불가능 인접 쌍만 교환한다. 우선 두 사건의 한 쌍부터 조사하며, 작은 DAG는 전수 열거한다.
4. 외생 payload·발생 경계·이미 예정된 행동의 내용과 시각을 동일하게 재생한다. 이 단계에서는 정책의 다음 결정을 새로 호출하지 않는다.
5. 고정 행동이 다른 순서에서 불가능해졌다면 ACTION_INFEASIBLE과 첫 차이, 누락된 전제조건을 기록하고 강제 commit하지 않는다. 공통 실행가능 prefix 이후의 전체 비용은 같은 행동 효과로 해석하지 않는다.
6. 첫 차이의 state, queue, ledger, blocked 원인, availability와 승인 여부를 비교한다. 실제 관측 규칙 위반인지 단순한 경쟁 결과인지 판정한다.

MOOSE의 분기/공유 상태 연구: Patrick Peschlow & Peter Martini, 2007, NSTools, https://eudl.eu/pdf/10.4108/nstools.2007.2019 . 위 실험은 해당 도구를 사용했다는 뜻이 아니라 분기 원리를 물류에 적용한 제안이다.

국소 상태에서 발견한 차이는 인과적 메커니즘 증거일 수 있지만 전체 배포 정책 효과의 추정은 아니다. 외생 테이프까지 달라졌거나 고정 행동이 위법해진 경우는 따로 기록한다.

### 9.2 실험 B: 전체 정책을 다시 실행하는 짝 비교

| 팔 | 틱 | 순서/의미 | 무엇을 반증하는가 |
|---|---:|---|---|
| B0 | 30 s | 기존 comparator와 원장 | 기존 결과가 재현되지 않는다면 나머지 비교 해석 중지 |
| B1 | 30 s | 업무 인과 보존, 의미 없는 ID/등록순 치환 | ID에 기댄 우위 |
| B2 | 30 s | 인과 보존, 별도 순서 seed의 여러 스트레스 순서 | 순서 강건성 |
| B3 | 30 s | 원자 갱신 및 명시적 충돌 해결 대안 | 기존 의미의 결함 후보; 의미가 달라지는 팔로 구별 |
| B4 | 15 s | B0/B2와 같은 의미, 같은 판단 주기 | 시간 양자화 민감도 |
| B5 | 5 s | 동일 | 동일 |
| B6 | 1 s 또는 유효한 사건시간 참조 | 동일 | 해상도 차이의 잔여 영향, 정확성 보증 아님 |

모든 팔 안에서 A/B를 같은 외생 세계와 가능한 경우 같은 의미의 순서 난수로 매칭한다. B1/B2에서는 업무 선후를 바꾸지 않는다. B3은 재고 사용 승인과 snapshot 계약 자체가 바뀔 수 있어 대안 모형으로 보고해야 한다. 순서와 해상도의 효과를 분리할 수 있도록 자원이 허락하면 교차 설계를 실시하며 누락된 셀을 공개한다.

각 정책의 현재 실제 결과를 얻으려면 이 단계에서는 정책 결정을 다시 계산한다. 고정 행동 replay와 전체 정책 재실행을 뒤섞지 않는다. 같은 순서 분포를 두 팔에 적용하되 정책에만 생기는 내생 사건은 강제로 삽입하지 않는다.

### 9.3 순서 효과와 정책 효과의 분해

$\ell$은 기존 원장 비용 함수, a는 정책, h는 시나리오 층, s는 독립 외생 세계, r은 순서 규칙 또는 seed, $\Delta$는 해상도. 원장 출력 $C_{a,h,s,r,\Delta}=\ell(\mathrm{run})$ [비용단위]. 다음은 프로젝트 지표의 도출이다.

$$D^C_{hsr\Delta}=C_{A,hsr\Delta}-C_{B,hsr\Delta},\quad D^O_{hsr\Delta}=100(O_{B,hsr\Delta}-O_{A,hsr\Delta}).$$

양수는 후보 개선, $D^O$는 percentage point. 두 순서 $r_0,r_1$을 비교한 interaction:

$$I_{\rm order}=(C_{A,r_1}-C_{A,r_0})-(C_{B,r_1}-C_{B,r_0})=D^C_{r_1}-D^C_{r_0}.$$

다른 첨자는 고정. 이것은 두 정책에 공통으로 생긴 원장 변화가 반드시 상쇄되지 않는다는 차이의 차이다. 해상도 interaction도 $J_\Delta=D^C_\Delta-D^C_{30}$로 계산한다. 하나의 물리 세계에서 여러 순서를 평가했으면

$$L_{hs\Delta}=\min_{r\in R}D^C_{hsr\Delta},\quad U_{hs\Delta}=\max_{r\in R}D^C_{hsr\Delta}.$$

$R$은 **양쪽 정책에 동일한 의미의 순서 규칙을 적용한** 비교 집합. A에 가장 나쁜 순서, B에 가장 좋은 순서를 독립적으로 골라 짝 차이를 만들면 공정한 정책 비교가 아니다. 전수 조사한 경우에만 전체 허용 순서의 극값이라고 부른다. 표집했다면 관찰한 표본의 범위다. 실제 순서 분포가 미확정이면 $[L,U]$를 부분 식별/스트레스 범위로 제시하고 알려진 배포 확률인 것처럼 평균 내지 않는다.

근거: ROSS의 순서만 바꾸는 연구 https://informs-sim.org/wsc21papers/005.pdf ; 분기 연구 https://eudl.eu/pdf/10.4108/nstools.2007.2019 . 산식 자체는 본 보고서 도출.

### 9.4 기존 장부와 분모

프로젝트 제공 정의에 따른 표기이며 구체적인 구현 수식의 독립 검증은 not found.

$$C=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm inventory}+\cdots,$$
$$C_{\rm idle}=\sum_{p,k}c_p B_{pk},\qquad C_{\rm late}=\sum_{j:\,close_j\le H}r_jq_j\max(0,close_j-due_j).$$

$k,close_j,due_j,H$는 기존 30초 원장 tick, $c_p$는 비용단위/(라인·tick), $B_{pk}$는 기존 정의에 따른 수요 존재·재료 부족으로 시작 불가 여부, $q_j$는 작지 수량 [개], $r_j$는 비용단위/(개·tick). 종료 경계 포함 여부는 실제 구현 계약으로 고정한다. 점들은 임금, 연료, 감가, 통행료 등 다른 기존 항목이며 삭제하지 않는다.

$$O=\frac{\#\{j:due_j\in\mathcal H,\ close_j\le due_j\}}{\#\{j:due_j\in\mathcal H\}}.$$

$\mathcal H$는 기존 실행 horizon의 due 포함 규칙, 미종료 작지도 due 안이면 분모에 포함한다. 분모 0이면 not applicable로 표시, 100%로 만들지 않는다. 외생적으로 같은 작지 집합을 유지할 때 A/B 분모가 같다. 작지 생성 자체가 정책 내생인 경우 분모의 구성 차이를 공개하고 별도 공통 모집단 진단을 설계해야 한다.

진단 지표:
- 고유하게 새로 생긴 blocked 작지 ID 및 이유, due-in-run 미종료 수·수량(원장 변경 없음).
- 인공 기아 line-seconds 및 영향받은 고유 작지/라인. 모든 수요 존재 라인-초를 분모로 하는 비율과 충돌 기회 조건부 비율을 별도 기록.
- 트럭·도크 해제 지연 seconds, 배차 후보 제외 건수. 분모는 동일 외생 기준 기회 및 정책별 기회 수를 구별.
- 비교불가능하고 의미상 비가환인 쌍 수, 전체 동시 충돌 집합 수, 교환한 쌍의 수, 검사하지 않은 범위.
- 실행 실패, 합법성, 수량 보존, 로그 on/off 차이, 전체 상태 hash 및 첫 차이.

원래 미완료 작지가 지각 비용을 내지 않는 구조 때문에 결과의 비용·정시율 방향이 상충할 수 있다는 내부 의심은 보조 진단으로 표시한다. X022에서 별도의 terminal penalty를 삽입해 기존 원장 결과를 '수정'하지 않는다. 프로젝트 출처: 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md 및 내부 brief(공개 URL not found).

## 10. 불확실성 설계가 실패하는 경우

### 10.1 배포 모집단이 아닌 스트레스 표본을 평균 내는 오류

[제안] 목표는 '실제 사용될 판·부하·고장·수요·관측 조건에서의 정책 차이'다. 배포 대상 층 h의 비중을 $w_h$, $\sum_h w_h=1$로 둔다. 시험 판이 고정된 사례이고 대표성을 입증하지 않았다면 결론은 그 판의 조건부 성과다. 고장 유형을 과대표집하여 가장 취약한 경계를 찾는 일은 바람직할 수 있지만 시험 비중 $n_h/\sum n_h$를 현실 발생률로 사용할 근거는 없다.

예시로 희귀 고장 스트레스 세트를 많이 실행했더라도 현실에서 그것이 얼마나 자주 발생하는지에 대한 분포가 없다면 배포 평균을 주장하지 않는다. 층별 결과 및 사전 선언한 동일 가중 benchmark와 stress 결과를 분리한다. 배포 가중치, board별 실측 혼합비, 조건부 tie 분포: not found.

층화 추정의 기본: https://online.stat.psu.edu/stat506/Lesson06 . 검증과 의도된 적용 범위의 구별: Robert G. Sargent, 2013, Journal of Simulation 7, pp.12–24, https://doi.org/10.1057/jos.2012.20 ; 공개 원문 https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf .

### 10.2 독립 단위가 틱이나 작업 지시가 아니다

[제안] 동일한 독립 외생 세계 s에서 r개의 순서를 시험하면 nested replicate다. 각 층의 s개 세계마다 정책 A와 B의 짝 차이를 계산하고, 순서 분포를 사전 지정한 경우 순서 평균으로 묶는다.

$$Z_{hs}=\frac1{m_{hs}}\sum_{r=1}^{m_{hs}}D_{hsr},\quad \bar Z_h=\frac1{n_h}\sum_{s=1}^{n_h}Z_{hs}.$$
$$\hat\theta=\sum_h w_h\bar Z_h,\quad
\widehat{\mathrm{Var}}(\hat\theta)=\sum_h w_h^2\frac{s_h^2}{n_h}.$$

$m_{hs}$는 해당 세계의 tie 반복 수, $n_h$는 독립 외생 세계 수, $s_h^2$는 그 세계 단위 Z의 표본 분산 [효과 단위 제곱]. 마지막 식은 층 간 독립, 고정 가중치 및 독립 세계 반복을 가정한 경우에만 적용한다. 같은 세계를 여러 판/층에 공유했다면 공분산 또는 공통 세계 cluster/block을 반영해야 한다. 동일한 tie seed 집합을 여러 세계에 사용하면 그것을 고정 조건부 분석으로 볼지 교차 랜덤 요인으로 볼지 사전 명시한다. 적응적으로 어려운 사례에 tie 반복을 더 배정해도 세계별 가중치를 자동으로 늘리지 않는다.

독립 짝 차이의 정규 근사가 적절한 경우 한 층의 CI 예:

$$\bar Z_h\pm t_{1-\alpha/2,n_h-1}\,s_h/\sqrt{n_h}.$$

$n_h<2$이면 해당 표본에서 세계 간 분산을 추정할 수 없다. 표본이 적고 비대칭이면 세계 단위 paired bootstrap을 보조로 쓰되 그 한계를 보고한다. 틱·차량·작지·고장 발생 건수를 독립 n으로 세어 CI를 좁히지 않는다.

근거: NIST/SEMATECH https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; Glasserman & Yao https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf . 위 식은 명시한 가정 아래 도출이며 실제 CI는 not found.

### 10.3 공유 기준판과 반복 검색의 오용

동일한 A 결과를 B1, B2 비교에 재사용하면 독립 비교라고 가정할 수 없다. 확률변수 $X=C_A$, $Y=C_{B1}$, $Z=C_{B2}$에 대해

$$\operatorname{Cov}(X-Y,X-Z)=\operatorname{Var}(X)-\operatorname{Cov}(X,Z)-\operatorname{Cov}(Y,X)+\operatorname{Cov}(Y,Z).$$

[확립/공분산 선형성에서 도출] 공유 baseline을 여러 번 출력했다고 표본 수가 늘지 않는다. 공통 세계마다 모든 팔을 함께 저장/재표집하고 후보 선정용 시드와 확인 시드를 분리한다. 여러 순서·해상도·fault type을 검색해 가장 유리한 조합만 보고하는 것은 확인적 주장에 적합하지 않다. Bonferroni $\alpha/M$을 M개 사전 지정 비교의 예로 쓸 수 있지만, 독립군을 가정하는 Dunnett 구현을 짝 시드 자료에 그대로 적용하면 안 된다. Charles W. Dunnett, 1955, JASA, https://doi.org/10.1080/01621459.1955.10501294 ; SciPy 가정 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html .

### 10.4 관측된 위반 0은 위반 위험 0이 아니다

J. A. Hanley & A. Lippman-Hand, 1983, JAMA 249(13), pp.1743–1745, “If Nothing Goes Wrong, Is Everything All Right? Interpreting Zero Numerators,” https://doi.org/10.1001/jama.1983.03330370053031 ; 저자 공개 원문 https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf .

[확립/도출] 동일한 위반 확률 p를 가지며 독립 Bernoulli 시험 n회에서 위반이 0개라면 $P(X=0)=(1-p)^n$. 일측 $1-\alpha$ 정확 상한은

$$p_U=1-\alpha^{1/n}.$$

$\alpha=0.05$를 예시로 하면 n=15에서 약 18.1%, n=100에서 약 2.95%, n=299에서 1% 미만이다(산술 도출, 실제 TAKT 측정값 아님). 하나의 세계에서 tie seed만 299번 바꿨다고 299개 독립 배포 세계에 대한 상한으로 해석할 수 없다. 순서를 의도적으로 선택해 반례를 찾는 시험도 iid 표본이 아니므로 이 식으로 실제 위반 확률을 추정하면 안 된다.

그러므로 기존 no-new-blocked 규칙이 전수 무위반을 요구하는 경우, 표본에서 관측 0이라는 사실은 전수 증명과 별개다. 실패 witness 하나는 보편 안전 명제를 반증할 수 있지만 성공 사례만 누적하여 보편 안전을 주장하려면 충분한 범위 또는 형식 증명이 필요하다.

## 11. 무엇을 발견하면 개선 주장을 폐기하거나 축소하는가

[제안] 프로젝트의 기존 마진은 그대로 사용하고 통계 또는 업무 마진을 임의로 새로 정하지 않는다. 비용 차이 기준 후보 개선이 양수라는 부호를 사용했다. 실제 비용 한계·OTIF 마진 값: not found.

| 발견 | 판정 |
|---|---|
| 같은 물리 관측 계약, 같은 고정 행동, 허용 순서 교환에서 이미 가용한 재고/차량이 누락되어 신규 blocked/원장 비용 발생 | 엔진 의미론 결함 witness; 해당 기준판의 일반 정책 개선 주장을 반증/보류 |
| 실제 선후가 알려진 사건을 교환한 경우 | 허용 순서 실험이 아님; 반례로 사용하지 말 것 |
| 실제 경쟁 규칙 미정인데 서로 다른 허용 순서로 결과 차이 | 순서 민감 확인; 어느 쪽이 현장 오류인지는 미정 |
| 같은 세계와 의미 규칙에서 A−B 비용 또는 B−A 정시율 부호가 실질적으로 반전 | 순서 불변의 우위 주장 반증. 특정 분포 평균 우위는 별도 검증 |
| 순서 변경 후 강제된 행동이 불가능 | 첫 전제조건 차이까지의 메커니즘 증거, 이후 전체 고정 행동 비용을 추정하지 않음 |
| 해상도만 보존 조건 아래 변경했을 때 부호·마진 변화 | 30초 정책 우위의 해상도 강건성 실패 또는 미확정 |
| 무작위화 후 평균이 개선이지만 실제 분포 미확정, 최악 witness가 계약 위반 | 무조건 배포 우위 승인 금지. 스트레스 분포 조건부 결과로만 기록 |
| 모든 관찰 순서 동일 방향, CI가 기존 마진을 넘지 못함 | 근거 부족. 우월/동등성 모두 자동 승인 금지 |
| 모든 표본·모든 검사 범위에서 계약 통과 | 선언된 모집단과 검사 범위에 한해 승격 검토. 전수 검증이라 부르지 않음 |

출처 및 논리적 근거: ROSS https://informs-sim.org/wsc21papers/005.pdf ; MOOSE https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; Buss & Al Rowaie https://www.informs-sim.org/wsc10papers/135.pdf ; Sargent https://doi.org/10.1057/jos.2012.20 ; Hanley & Lippman-Hand https://doi.org/10.1001/jama.1983.03330370053031 .

주의: 사용자 요구의 "부호가 바뀌면 반증"은 무엇의 부호인가를 명세해야 한다. 한 개 seed의 엄밀한 sign-flip은 모든 seed·순서에서 개선한다는 보편 주장에는 반례다. 미리 지정한 현실 분포에서 평균적으로 개선한다는 주장 전체를 자동 반증하지는 않는다. 그러나 새 blocked/위법 금지처럼 기존 계약이 보편적인 경우 해당 witness는 승격을 막는다. 관찰한 음의 차이가 수치 허용 오차 또는 실질 마진 이내인지도 별도로 판정한다. 표본 전체의 평균과 국소 witness를 별개의 증거 카드로 저장한다.

## 12. 성능 때문에 검증을 중단할 때의 함정

[문헌 실험] 일반 보고서의 MOOSE 36가지 분기 비용은 동기화 방식에 따라 크게 달랐다. Peschlow & Martini, 2007, NSTools, https://eudl.eu/pdf/10.4108/nstools.2007.2019 §4.4 . ROSS/ROOT-Sim의 tie가 드문 benchmark와 많은 benchmark 사이도 성능 특성이 다르다: https://informs-sim.org/wsc21papers/005.pdf ; https://www.alessandropellegrini.it/publications/Pic23c.pdf . Buss & Al Rowaie의 17.1배 계산 사례 및 Yang et al.의 특정 탐색 비용 사례와 함께 볼 때, 어떤 일정 배수의 오버헤드를 TAKT에 적용할 근거는 없다.

[제안] 벤치마크에서 시간만 줄이려다 바로 그 순서 충돌의 검출을 생략하지 않도록 다음을 기록한다.

$$\mathrm{slowdown}=W_{\rm arm}/W_0,\qquad \mathrm{throughput}=N_{\rm committed}/W_{\rm arm}.$$

$W$는 wall seconds/run, N은 commit 사건 수, throughput은 events/s. 동일 물리 horizon과 동일 의미를 가진 팔에서 비교한다. peak memory bytes, checkpoint 복원 시간, queue, sort, 원자 승인, RNG, 로그 시간 및 실패한 branch도 보고한다. 계측 off/on 비교를 둔다. '실행한 가지 수/알려진 총 허용 가지 수'는 총수를 알 때만 coverage로 제시한다. 총수가 미확정이면 실제 검사한 pair 수, 충돌 집합, 미검사 영역을 공개한다.

시간 예산이 적을 경우, 전수 주장 대신 다음 순서로 범위를 좁힌다: 첫 차이 재현 → 최소 충돌 집합 → 작은 DAG의 모든 확장 → 고밀도 충돌 스트레스 → 새 외생 시드 확인. 공통 상태 hash 병합과 partial-order reduction에는 숨은 난수/예약/미래 큐의 동등성 확인이 선행한다. 분기가 적다는 이유만으로 정책이 강건하다고 판정하지 않는다.

실행된 TAKT 또는 ROSS/Adevs 성능값: not found. 제안한 검증 단계의 비용 한계도 프로젝트에서 측정해야 한다.

## 13. 지식 베이스의 증거 카드에 추가할 반대 증거 필드

일반 조사 카드에 다음 실패 지향 필드를 추가한다(제안).

| 필드 묶음 | 저장할 내용 |
|---|---|
| claim_scope | 모든 허용 순서 / 지정 분포 평균 / 현재 comparator에 조건부 중 무엇인지 |
| ordering_witness | 첫 차이, 같은 초기 상태 hash, 고정 행동/외생 입력 hash, 두 순서, 동적 부모 간선, 실제 업무 근거 |
| observation_contract | release 및 재고 게시 유효 시각, 의사결정 스냅숏 단계, commit 검증, cadence |
| ambiguity | 선후가 실제로 알려짐/양자화로 상실/실제 동시/모형 경합/모름 |
| sampling_contract | 외생 세계 단위, strata 및 w_h, rare fault stress 여부, nested tie 반복, 공유 baseline ID |
| comparison | 기존 장부 및 법규 hash, 동일 물리 horizon, 원래 due 집합, 상대 비용/정시율, 표본 순서 범위, sign flip |
| negative_evidence | 새 차단·위법·실행불가, 예측 반례와 실제 관찰 구분, null/negative/replication 결과 구분 |
| uncertainty | CI의 단위와 분모, 실제 순서 분포 미상 여부, 탐색/확인 분리, 검사하지 않은 범위 |
| performance | wall time, 사건 수, 메모리, 분기 수, 로그·restore·충돌 해결 시간 |
| source_access | 전체 원문/색인 본문/초록/코드/디렉터리/접근 실패, 저자·연도·venue·완전한 URL |

실패 카드가 생겼다고 바로 기준판을 덮어쓰지 않는다. 새 사건 의미론 버전, 기존 기준판과의 차이, 어떤 기존 claim이 어느 범위에서 무효인지 남긴다. 외부 타당성과 검증 범위의 근거: Sargent, 2013, https://doi.org/10.1057/jos.2012.20 .

## 14. 수행 범위·반대 증거의 한계·not found

| 요청한 증거 | 조사 결과 |
|---|---|
| 지정 2021 ROSS 원문 | 공개 WSC 및 기술보고서 확인. IEEE 지정 페이지 대조. 본문/표 기반 |
| 지정 2023 DS-RT 원문 | 저자 공개 원문 확인. IEEE 페이지 접근 제한; 그림의 정밀 수치 not found |
| 지정 Carboni AFIT 2019 | 기관 초록 확인. 원문 403. 실험별 수치 및 원본 코드 not found |
| 시간 이산화 실패/정확도·비용 상충 | Buss & Al Rowaie 2010 Table 1–2 확인. 자동차 물류 순서 단독 효과가 아님 |
| 순서가 결과를 바꾸지 않는 반례 | El-Taha 2023의 특정 대기시간 분포 일치, Piccione & Pellegrini 2023의 순서에 강한 모델에서 거시 유사성. 일반화 불가 |
| 독립 제3자의 ROSS/DEVS 지정 실험 replication failure | not found. 원 저자 연구 내부의 rank별 재현 실패 및 비슷한 궤적의 차이와 구별 |
| 공개 엔진 코드 | ROSS v8.0.0 rollback 난수 소스, Adevs 테스트 소스, Cadmium 공개 경로 확인. 실행은 하지 않음 |
| ROSS Event-Ties/Stress 전용 원본 코드 및 Carboni 원본 모형 | not found |
| 실제 TAKT의 comparator, snapshot, 현장 선후, 인공 기아 비율, 정책별 순서 interaction | not found; 엔진·원시 로그를 조사하거나 실행하지 않음 |
| 30초 자동차 인바운드 순서 편향의 직접 효과 크기와 보편적 안전 해상도 | not found |
| 실제 배포층 비중, 순서 확률, 판정 마진, 검정력·효과 CI | not found |

PDF의 본문 및 텍스트 표는 공개된 범위에서 확인했다. 일부 PDF screenshot 요청이 실패하여 그래프를 눈대중으로 수치화하지 않았다. El-Taha 자료는 검색 색인 본문/표 확인 수준으로 제한했다. 이 조사에서는 공개 자료와 GitHub 파일을 직접 읽었지만 논문 저자에게 연락하거나 독립 재현 실험을 수행하지 않았다. 검색 주제: simultaneous event order bias, DES/DTS accuracy, arrival/departure order, retrial queue, synchronous/asynchronous state update, random conflict resolution, partial-order reduction, superdense time, SimPy priority, ROSS rollback, Adevs/Cadmium tests, zero-event uncertainty. 체계적 문헌고찰의 완전성을 주장하지 않는다.

본 보고서에서 연구자가 선택한 15/5/1초 격자, 합성 반례, 단위별 진단, 실험 팔과 우선순위, 순서 분포 후보는 사용자 승인된 현장 규칙이나 검증된 상수가 아닌 제안이다. 기존 원장, 법규, 외생 수요와 프로젝트 판정 계약을 수정하지 않았다.

## 15. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 반대 증거에 따른 최종 권고 | 뒷받침하는 출처 URL |
|---|---|
| 1. 같은 seed 및 사건 수를 재현성/무편향의 증명으로 삼지 않는다. 고정 행동에서 순서만 교환한 witness를 먼저 찾는다. | https://informs-sim.org/wsc21papers/005.pdf ; https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf ; https://eudl.eu/pdf/10.4108/nstools.2007.2019 |
| 2. 실제 인과·업무 우선순위와 숨은 엔진 ID/urgent를 구분하고 명칭 치환·비교불가능 쌍 교환 시험을 둔다. | https://lamport.org/pubs/time-clocks.pdf ; https://simpy.readthedocs.io/en/latest/api_reference/simpy.events.html ; https://gitlab.com/team-simpy/simpy/-/issues/122 ; https://doi.org/10.1145/1040305.1040315 |
| 3. 무작위 tie seed를 외생·정책 RNG와 분리하며 공정한 경쟁/균일 확장/현장 확률을 혼동하지 않는다. | https://informs-sim.org/wsc21papers/005.pdf ; https://github.com/ROSS-org/ROSS/blob/v8.0.0/core/tw-event.c ; https://philipp-andelfinger.net/pdfs/yang2018evaluation.pdf ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf |
| 4. snapshot+atomic만으로 충분하다고 보지 말고 재고 사용 유효 시점, 경쟁 원자 승인 및 look-ahead를 검사한다. | https://informs-sim.org/wsc20papers/015.pdf ; https://philipp-andelfinger.net/pdfs/yang2018evaluation.pdf ; https://link.springer.com/article/10.1007/s10479-015-1904-7 |
| 5. 동시성이 있어도 일부 KPI가 불변일 수 있으므로 null을 숨기지 않고 정시율·정지·blocked·후보 집합을 별도로 검증한다. | https://doi.org/10.1155/2023/6620393 ; https://www.alessandropellegrini.it/publications/Pic23c.pdf |
| 6. 더 작은 틱과 많은 반복의 정확성 보증을 거부한다. 기존 물리 시간·cadence·법규·장부·수요 보존 아래 해상도 민감도를 별도로 측정한다. | https://www.informs-sim.org/wsc10papers/135.pdf ; https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md |
| 7. 저밀도 PHOLD·기본 atomic 테스트만 통과한 것을 승인 근거로 삼지 않는다. 영지연·실제 경쟁·인공 기아 미세 benchmark를 만든다. | https://github.com/ROSS-org/ROSS/tree/v8.0.0/models/phold ; https://github.com/smiz/adevs/blob/main/test/sd_time_test_2.cpp ; https://github.com/smiz/adevs/blob/main/test/atomic_test.cpp ; https://github.com/SimulationEverywhere/cadmium_v2/tree/main/test/devstone |
| 8. 외생 세계를 독립 단위로 하며 tie 반복·공유 기준판·희귀 고장 과표집을 독립 n 또는 배포 비중으로 오인하지 않는다. 0 위반도 상한을 가진다. | https://online.stat.psu.edu/stat506/Lesson06 ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; https://doi.org/10.1080/01621459.1955.10501294 ; https://doi.org/10.1001/jama.1983.03330370053031 |
| 9. 허용 순서 부호 반전/임의 순서만의 신규 차단으로 강건 개선을 반증하고 평균 개선은 선언된 분포의 별도 주장으로 남긴다. | https://informs-sim.org/wsc21papers/005.pdf ; https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; https://doi.org/10.1057/jos.2012.20 |
