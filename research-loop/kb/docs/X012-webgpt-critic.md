---
id: X012-webgpt-critic
question_id: X012
domain: logistics
source: webgpt-critic
title: 운송 부하를 반영한 작지 투입 제어
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #12 — 트럭을 두고 경쟁하는 내부 작업을 언제 실행 가능 상태로 내보낼지 별도 제어할 필요가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X012 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X012 비판 연구 보고서 — 반도체 투입 제어를 공유 차량 물류로 옮기면 언제 실패하는가

- 조사일: 2026-11-28 (KST)
- 비교 대상: 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md (master에서 GitHub 플러그인으로 읽음, 당시 blob a09086e25392793d8bc80f9a37529a700d1bc5a5).
- 방법: 일반 웹 검색, 시드 논문 및 추가 원문·저자 보관 원고·공개 코드 목록 확인. Deep Research 미사용. 일반 조사에서 이미 다룬 긍정적 결론·구현 전체를 되풀이하지 않고 반대 증거, 무효과, 순위 역전, 이식 실패 및 반증 시험에 집중한다.
- 표기: [문헌 실험] 해당 시뮬레이션에서 보고된 결과; [문헌 현장] 실제 도입 관련 보고; [정의/유도] 주어진 전제에서 성립하는 항등식 또는 반례; [가설/제안] TAKT 검증 후보; [not found] 조사에서 직접 확인되지 않은 자료. not found는 부존재의 증명이 아니다.

## 0. 판정 요약: 투입 제어가 없어서 문제가 생겼다는 가설부터 공격하라

**판정: 실행 허가의 도입은 시험할 만하지만 WLC 우월성을 전제로 채택하면 안 된다. 특히 29대에서 극심한 차량 부족이 실제 병목이라면, 생산까지 동시에 억제하는 WLC는 기존 배차만 사용하는 정책보다 나쁠 수 있다.** 지금 필요한 것은 더 정교한 투입 제어가 아니라, 그것이 필요 없는 조건 및 작동하면 안 되는 조건을 명시하는 시험이다.

일반 조사에 추가하는 네 가지 핵심 증거:

| 추가 근거 | 일반적인 기대가 깨지는 조건 | TAKT 반증 포인트 |
|---|---|---|
| Thürer, Qu, Stevenson, Maschek & Godinho Filho (2014), IJPR | 같은 연속 투입 방식의 상대 순위가 사전 대기열 정렬에 따라 달라진다. 큰 작업은 상한형 제어에서 불리하다. | 긴 거리·큰 묶음·희귀 부품 운송이 작은 작업에 밀리는가? https://doi.org/10.1080/00207543.2014.907514 |
| Allgeier et al. (2020), WSC, Infineon Dresden | 고 WIP에서 개방/폐루프 성능 차이가 줄고 CONWIP의 늦은 lot 지연 및 변동성이 더 나빠지는 구간이 있다. | 29대가 심하게 포화되면 제어 이익이 사라지는가? https://www.informs-sim.org/wsc20papers/166.pdf |
| Thürer, Stevenson, Silva & Qu (2017), IJPE | 강한 병목이면 DBR이 병목 지향 WLC까지 앞서는 조건이 있다. | 복잡한 이중 상한보다 단일 병목 보호가 낫지 않은가? https://doi.org/10.1016/j.ijpe.2017.03.025 |
| Haeussler, Neuner & Thürer (2023), FSMJ | 항상 납기창을 제한하면 조기완료는 줄지만 지각은 악화한다. 어떤 동적 정책은 사실상 정적 정책과 동일하게 행동한다. | guard가 실제 작동했는가? 작동한다면 재고 절감이 납기 손실을 보상하는가? https://doi.org/10.1007/s10696-021-09440-9 |

이 네 근거는 서로 다른 모형과 목적함수의 증거다. 동일한 TAKT 비용표에서 얻은 결과가 아니며, 실제 29대 정책 우위는 아직 not found이다.

### 0.1 내부 위험 신호 (외부 실증 아님)

프로젝트 브리프의 Leipzig는 24,780틱(30초/틱), 29대 복귀→머무름 비교 15짝에서 정시율 +3.06%p [2.07, 4.11], 총비용 +3.27% [−2.31, +8.82], 가용 idle 차량이 0인 틱의 비중 90.35%→90.16%, 도크 대기 약 1.7배라고 보고했다. 기존 정지 비용 비중 약 54%, 지각 약 32%. 현행 작지 지각료는 종료된 작지만 계산한다. 이 수치는 내부 잠정 측정으로, 외부 공장 실측 또는 WLC 시험 결과가 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

idle 차량 0이라는 관측은 모든 시간에 모든 차량이 생산적으로 움직였다는 뜻이 아니다. 법정 휴식, 도크 점유, 빈 이동, 예약 때문에 일을 할 수 없을 수도 있다. 이 관측만으로 물류 병목의 원인이 과잉 허가인지, 위치 불균형인지, 도크인지, 단순 용량 부족인지 판별할 수 없다. [가설] WLC가 허가된 요청을 줄여도 물리적 차량 가용량이 늘지 않으면 비용과 완료량의 개선은 없을 수 있다.

## 1. 부정적·무효과 증거의 계보

### 1.1 상한이 일을 막아 기아를 만들 수 있다는 초기 반대 논지

John J. Kanet (1988), Load-limited order release in job shop scheduling systems, Journal of Operations Management 7(3–4), 44–58. https://doi.org/10.1016/0272-6963(81)90003-6 ; 출판사 초록 https://www.sciencedirect.com/science/article/pii/0272696381900036 ; 서지 및 초록 https://www.iaorifors.com/paper/3595 .

[문헌의 이론적 주장] 단일 대기행렬 해석과 선행 다기계 시뮬레이션을 종합하여, 상한 때문에 인위적 유휴시간이 생기는 만큼 시스템 체류시간·재고·지각이 악화할 수 있다고 주장한다. 첫 작업센터가 아닌 하류 센터의 부하로 입구를 막을 때 특히 신중해야 한다는 경고다. 저자도 보다 직접적인 통제 실험이 필요하다고 밝혔다. 이 논문의 새로운 다기계 수치 실험을 직접 확인한 것은 아니다(전문 접근 실패). 따라서 이것을 모든 WLC의 불가능성 정리로 읽지 않는다.

Martin J. Land & Gerard J.C. Gaalman (1998), The performance of workload control concepts in job shops: Improving the release method, International Journal of Production Economics 56–57, 347–364. https://doi.org/10.1016/S0925-5273(98)00052-8 . [문헌 실험/초록] 초기 norm 기반 투입 규칙의 나쁜 납기 성능을 문제로 삼고 그 이유를 분석해 수정안을 제시했다. 본문 전체와 수치표는 이번 조사에서 접근하지 못했다.

후속 Thürer et al. (2012), Production and Operations Management 21(5), 939–953, https://doi.org/10.1111/j.1937-5956.2011.01307.x 은 연속 기아 예외와 주기형 투입을 결합한 LUMS-COR로 이 문제를 완화했다고 보고한다. 이것은 초기 비판을 없던 일로 만들지 않는다. 해당 모형에서는 수정 규칙이 나았다는 조건부 결과이며 예외를 구현할 수 없는 순수 상한이나 실제 합류·이동 네트워크에 대한 반증은 남는다.

### 1.2 기존 연구끼리 결론이 달랐던 이유와 큰 작업 차별

Matthias Thürer, Ting Qu, Mark Stevenson, Thomas Maschek, Moacir Godinho Filho (2014), Continuous workload control order release revisited: an assessment by simulation, International Journal of Production Research, pp. 6664–6680. https://doi.org/10.1080/00207543.2014.907514 ; 저자 원고 https://eprints.lancs.ac.uk/id/eprint/68845/1/Thurer_et_al_IJPR_2014_Cont_OR.pdf .

[문헌 실험] 앞선 Melnyk & Ragatz/Hendry & Wong의 전체 부하 우위와 Sabuncuoglu & Karapinar의 작업센터 부하 우위라는 상반된 결과를 같은 모형에서 비교하였다. 사전 pool 순서가 중요한 설명 요인이었다. 상한형 UBR/UBRLB가 일부 성능을 높인 이유에는 작은 작업을 더 쉽게 통과시키는 선택 효과가 있다. 전체 평균을 개선하면서 큰 작업을 늦출 수 있으며, 부하 균형을 추가한 UBRLB는 일부 긴 경로 작업을 돕지만 전체적인 추가 개선이 유의하지 않은 경우가 보고되었다. 이 연구는 원 논문들의 코드를 정확히 복제했다는 주장이 아니라 결과 불일치의 원인을 통제한 비교 연구다.

저자 원고 Table 6에서 SPT 현장 배차와 PRD pool 순서를 사용한 일부 결과만 뽑았다. 시간 단위는 해당 모형의 추상 time unit이다. IMM은 즉시 투입, CorrWLT는 corrected workload trigger, UBR은 upper bound release. 아래는 같은 표의 비교이지 TAKT 값이 아니다.

| 설정 | 투입 후 체류 | pool 포함 체류 | 지각 작업 % | 평균 지각 |
|---|---:|---:|---:|---:|
| IMM | 13.5 | 13.5 | 5.4 | 2.4 |
| CorrWLT WLT2 | 8.6 | 25.6 | 19.5 | 5.3 |
| UBR N5 | 10.1 | 14.7 | 6.1 | 2.1 |

출처: 위 원고 Table 6. 첫 비교는 현장 체류 4.9 감소에도 전체 체류 12.1 증가, 지각률 14.1%p 증가이다(표의 값에서 차이 계산). UBR N5도 즉시 투입에 비해 평균 지각이 감소하지만 지각률은 증가한다. 한 KPI로 결론을 내리면 정책의 승패가 바뀐다.

또한 원고 Table 8의 PRD 정렬, operation due date 배차, UBR N5에서 routing length 1인 작은 작업은 pool 대기 0.2, 큰 작업은 11.2 time units였다. 큰/작은 분류의 평균 처리시간 기준은 각각 1.4 초과와 0.6 미만이다. 이 결과를 그대로 truck-tick으로 환산하면 안 된다. 출처: 같은 원고 §4.2 및 Table 8.

[TAKT 가설] 가까운 배송·소량·짧은 가공은 한도에 들어오지만 장거리·복합 순회·긴 생산 배치는 계속 빠질 수 있다. 긴 작업이 마지막 누락 부품을 공급하는 경우에는 작은 작업을 여러 개 처리해도 조립 전체 출력이 감소한다. 따라서 전체 평균 이외에 거리/부하 분위수, 목적지, BOM criticality, 공급원, 납기 여유별로 결과를 층화한다. pool 순서와 실제 배차 순서를 구분하고, 상한형의 skip-on-fail과 head-of-line blocking도 별도 시험한다.

### 1.3 극심한 단일 병목에서는 WLC가 DBR보다 나쁠 수 있다

Matthias Thürer, Mark Stevenson, Cristovao Silva & Ting Qu (2017), Drum-buffer-rope and workload control in high-variety flow and job shops with bottlenecks: an assessment by simulation, International Journal of Production Economics 188, 116–127. https://doi.org/10.1016/j.ijpe.2017.03.025 ; 저자 원고 https://eprints.lancs.ac.uk/id/eprint/85646/1/Thurer_et_al_IJPE_2017.pdf .

[문헌 실험] 병목 이용률을 90%로 설계하고 비병목 작업시간을 각각 5%, 20%, 35% 단축하여 병목 강도를 변화시켰다. WLC norm 4–10 time units와 DBR buffer 9–15 jobs의 성능 곡선을 비교했다. 약한 병목에서는 WLC의 부하 균형 장점이 나타나지만 매우 강한 병목에서는 이 기능의 가치가 사라져 DBR이 유리해진다. 특히 최선으로 나타난 MPST 배차에서 매우 강한 병목의 DBR 지각 지표가 더 나았다(§3, §4.2). 전체 실험을 합친 평균 지각에서는 DBR과 LUMS-COR가 통계적으로 구분되지 않은 비교도 있다(§4, Table 2). 조건별 결론을 합산 평균으로 지우면 안 된다.

이 논문의 job shop은 재진입을 허용하지 않는 단순 경로이고, 병목 강도는 비병목 처리시간 변경으로 만들었다. 차량의 위치·적재 조합·운전 가능 시간·합류가 있는 TAKT에 5/20/35%를 직접 대입하지 않는다. 해당 논문의 병목 정의를 그대로 수용하기보다 실측 offered load와 보호 용량 차이를 기록한다. 차량군이 유일한 심한 병목이라면 생산 상한과 모든 도크 상한을 추가한 규칙의 이득이 사라질 수 있다는 반증 가설을 둔다.

[TAKT 제안] 단일 병목을 보호하는 간단한 대조군을 둔다. 특정 시점 실제 병목이 고정됐다는 진단이 있어야 하며, 기존 차량·생산 능력을 늘리지 않는다. DBR-inspired 규칙은 병목의 계획 시작시각 s^B_j에서 보호 버퍼 b_j를 뺀 시점 이후 필요한 선행작업을 허가하는 대안이다.

$$
u_j^{target}=s^B_j-b_j.
$$

여기서 시각 단위는 tick이고 b_j는 선행 생산·운송에 필요한 시간 여유다. 이는 이 논문의 DBR 전체 구현을 뜻하지 않는다. DBR의 정확한 비교는 원문의 buffer 및 dispatch 규칙으로 별도 수행하며, 단순 대조군은 이름에 inspired를 붙인다. 출처: 위 논문; DBR timing 원리 관련 Thürer & Stevenson (2018), IJPR 56(9), 3294–3305, https://doi.org/10.1080/00207543.2017.1401245 .

### 1.4 다단 조립에서는 제어 위치가 중요하다

Thürer, Stevenson, Silva, Land & Godinho Filho (2013), Workload control and order release in two-level multi-stage job shops: an assessment by simulation, International Journal of Production Research 51(3), 869–882. https://doi.org/10.1080/00207543.2012.676685 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2012.676685 .

[문헌 실험/초록] 여러 하위조립을 최종 조립으로 합치는 모형에서 첫 하위조립이 완료될 때 level 2 허가 대상으로 고려하는 것이 모두 완료될 때까지 기다리는 것보다 나았다. level 1만 제어하기보다 level 2 제어가 지각 작업 비율을 더 줄인 결과도 보고한다. 전문 수치표 not found. 주의: 허가를 앞당기는 것과 BOM이 충족되기 전에 최종 조립을 실제 시작하는 것은 별개다.

[TAKT 가설] 현재까지 미허가 상태인 부품을 downstream WIP 계산에서 전부 빼면 최종 조립을 과소 준비한다. 반대로 입고 예정 전체를 당장 사용 가능한 재고로 더하면 너무 늦게 허가한다. 합류를 보호하려고 모든 부품이 준비될 때까지 운송 허가까지 막는 방식은 부품을 이동해야 준비되는 경우 순환 대기를 만든다. 이 연구는 생산/물류 이중 gate의 필요성을 직접 입증하지 않으며, 제어점의 선택을 검증해야 한다는 근거다.

### 1.5 정적 납기창: 과거 문헌에서 많이 버려진 이유

Stefan Haeussler, Philipp Neuner & Matthias Thürer (온라인 2022, 권호 2023), Balancing earliness and tardiness within workload control order release: an assessment by simulation, Flexible Services and Manufacturing Journal 35, 487–508. https://doi.org/10.1007/s10696-021-09440-9 ; 공개 본문 https://link.springer.com/article/10.1007/s10696-021-09440-9 .

[문헌 실험] 납기창 Never/Always/Underload/Overload를 비교했다. 조기 생산의 비용과 지각 간 상충 때문에, 납기창을 항상 쓰는 것은 지각률과 평균 지각에 가장 불리하고, 전혀 쓰지 않는 것은 조기 완료에 가장 불리했다. adaptive Overload 정책이 균형 측면에서 나았지만, norm이 작아 실제 switching 조건에 잘 도달하지 않는 조합은 Never 또는 Always와 사실상 같아졌다. (§4.1–4.2)

탐색 설정(이 모형 time unit): 부하 구분 기준 15–35, 납기창 10–30, workload norm 4–10. 예정 투입일 PRD는

$$
PRD_j=d_j-\left(\sum_k p_{jk}+k_0 n_j\right),\quad k_0=2
$$

이며 p는 처리시간, n은 공정 수, k_0는 공정당 시간 여유, d는 원래 납기다. 후보는 PRD가 현재 시각+창 이내인지 검사한다. 모든 재료와 경로·처리시간 정보가 가용하다는 모형 가정이 명시되어 있다. 출처: 위 논문 §3.2–3.5. 이 숫자는 차량 시간이나 TAKT 공장별 권장값이 아니다.

관련 공개 데이터는 Neuner, Haeussler & Thuerer (2020), Adaptive Workload Control, Mendeley Data V2, https://data.mendeley.com/datasets/4n83dt4tzm/2 , https://doi.org/10.17632/4n83dt4tzm.2 . 라이선스 CC BY-NC 3.0으로 표시된다. 파일 목록 자체는 이번 접근에서 표시되지 않았다. 실행 코드/원 난수·원 입력의 포함 여부: not found.

[TAKT 함의] 정지·지각 중심 장부에서는 조기 생산 억제가 우선 목표가 아닐 수 있다. 현재 재고 보유비가 이미 계산되는 조건에서 gate를 별도로 붙일 때 조기 생산을 줄인 효과와 정지 증가를 같은 장부에서 비교해야 한다. 실질적으로 작동하지 않는 adaptive guard는 성공으로 부르지 않는다.

### 1.6 시뮬레이션 성공 후 실제 시스템에서 중단된 사례

Stevenson, Huang, Hendry & Soepenberg (2011), The theory and practice of workload control: A research agenda and implementation strategy, International Journal of Production Economics 131(2), 689–700. https://doi.org/10.1016/j.ijpe.2011.02.018 ; 출판사 초록 https://www.sciencedirect.com/science/article/abs/pii/S0925527311000764 .

[문헌 현장/연구자 종합] Hendry et al. (1993), Stevenson (2006) 등의 프로젝트가 상당한 어려움으로 지연 또는 중단된 사례를 든다. 단순 모형과 실제 긴급 주문·순서 의존 setup 간 불일치 및 구체적인 구현 전략 부족을 지적한다. Hutter, Haeussler & Missbauer (2018), IJPR 56(4), 1565–1580의 문헌 검토도 두 도입 사례가 시간이 지나면서 방치되었다고 명시한다. https://doi.org/10.1080/00207543.2017.1369598 ; 출판사 색인 PDF https://www.tandfonline.com/doi/pdf/10.1080/00207543.2017.1369598 . 이는 후속 저자 보고에서 확인한 실제 지속 운영 실패 증거이며 두 원래 프로젝트의 독립적 원장·중단 원인별 수치까지 직접 확인한 것은 아니다. 정확한 중단일·비용 손실률: not found.

Hendry, Land, Stevenson & Gaalman (2008), Investigating implementation issues for workload control (WLC): A comparative case study analysis, IJPE 112, 452–469, https://doi.org/10.1016/j.ijpe.2007.05.012 ; 원문 https://eprints.lancs.ac.uk/44812/1/10.pdf . 두 회사 비교에서 17개 도입 문제를 분류하고 이론과 구현의 추가 검증을 요구했다. 실증의 수가 제한적이라는 점을 지적한다. 현장 실패와 수학적인 규칙 실패를 구분해야 한다.

[TAKT 제안] 엔진에 통합할 때는 실제 상태의 가시성 부족, 기존 동적 보충 요청, 갑작스러운 긴급 운송, gate 우회 여부를 계측한다. 과거 생산/배차 규칙을 모른 채 new gate가 동일 목적의 기존 제한과 중복하면 개선의 원인도 판별할 수 없다.

## 2. 반도체 팹 자체에서 확인되는 제한적 우위와 무효과

### 2.1 추가 원문: 실데이터 기반 Infineon Dresden pre-assembly

Henriette Allgeier, Christian Flechsig, Jacob Lohmer, Rainer Lasch, Germar Schneider & Benjamin Zettler (2020), Simulation-based evaluation of lot release policies in a power semiconductor facility – a case study, Proceedings of the 2020 Winter Simulation Conference, 1503–1514. https://doi.org/10.1109/WSC48552.2020.9384094 ; 원문 https://www.informs-sim.org/wsc20papers/166.pdf ; 동일 내용 접근본 https://www.anylogic.kr/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf .

[문헌 실험] 실제 요구량과 생산자료를 이용했지만 모형은 결정론적이다. RAND 정책만 확률적이며 200회 반복, warm-up 336h, 전체 2016h. 수요·제품 믹스·WIP 수준에 따른 정책별 차이를 비교했다. §3–5의 반증 관련 결과:

| 조건 | 저자들이 보고한 제한 또는 역전 |
|---|---|
| WIP 550 lot 미만 | 해당 비교에서는 CONWIP가 RAND/CONST보다 유리 |
| WIP 550 lot 초과 | OTD와 tardiness 이외에는 정책 차이가 대부분 수렴한다. 고 WIP에서 이미 늦은 lot의 지각 및 CT 표준편차는 CONWIP가 오히려 나쁜 구간이 있다. |
| high-mix/high-workload, 낮은 WIP | CONWIP의 처리량과 병목 이용률이 WR/CONSTWL보다 높다. |
| high-mix/high-workload, 중·고 WIP | 세 폐루프 정책의 처리량/병목 이용률 차이가 크지 않다. WR/CONSTWL이 일부 납기 관련 지표에서는 유리하다. |
| 고 WIP 전체 | 더 쌓이는 lot가 CT를 늘리지만 처리량이나 병목 이용률은 증가하지 않는 구간이 있다. |
| 확률적인 후단 교란·가변 병목 | 저자가 추가 검증이 필요하다고 명시. 기본 WR은 안정적인 결정론적 병목에 유리한 조건부 선택이다. |

출처: 같은 WSC 원문 §4.1–4.2, §5–6. 논문의 WR은 병목 workload regulation, CONSTWL은 전체 부하 기반 제어로, Rose의 CONLOAD와 동일하다고 간주하지 않는다.

[반대 증거의 품질] 결정론적 팔의 수렴을 실제 현장의 통계적 동등성으로 확대 해석하지 않는다. 논문은 RAND 외의 확률변동을 제거했고 공정간 이동시간은 평균으로 설정했다. 고장도 MTBF/MTTR 역사 평균을 이용한 결정론적 입력이다. 운송 시스템 자체가 물리적인 WIP 제한을 만들어 open-loop와 closed-loop가 수렴할 수 있다는 해석을 §3.3에서 제시한다. 또한 납기 관련 지표의 경계는 lot start date + target CT로 설명된다. 그 start date가 비교에서 얼마나 독립적으로 봉인되었는지, 기존 TAKT due cohort와 동일한지: not found. 기밀로 세부 경로·실제 원시 데이터가 공개되지 않았다. 위 원문의 결과는 운영 실험이 아니라 실데이터 기반 시뮬레이션이다.

**핵심:** TAKT에서도 이미 운송·도크의 물리적 제한, 기존 보충·배차 규칙이 사실상의 gate 역할을 한다면, 명시적 상한을 더 추가하는 것은 무효과 또는 손실일 수 있다. 동일 수요가 존재하더라도 현실적 하류 고장 때문에 global WIP credit이 반환되지 않는다면 다른 경로의 긴급 생산까지 막힌다.

### 2.2 요청된 시드 논문의 반증 관점 재검토

Philipp Neuner, Stefan Haeussler & Quirin Ilmer (2020), Periodic Workload Control: A Viable Alternative for Semiconductor Manufacturing, WSC 1765–1776, https://informs-sim.org/wsc20papers/189.pdf ; https://doi.org/10.1109/WSC48552.2020.9384083 . 시드 PDF는 직접 열어 읽었다(화면 렌더링 시도는 실패). 일반 조사에 전체 표를 실었으므로 여기서는 지배적 성능 주장의 약점을 보여주는 Table 4의 일부만 인용한다.

| Tight due-date 설정 | BO | WIP | FGI | 총비용 |
|---|---:|---:|---:|---:|
| COLA 1900 / 8640분 | 8,705.66 | 89,020.65 | 23,610.51 | 121,336.82 |
| COLA 2000 / 7200분 | 11,818.59 | 92,407.57 | 17,438.26 | 121,664.42 |
| COLA 2100 / 5760분 | 22,888.80 | 92,195.51 | 9,752.48 | 124,836.78 |

출처: 같은 PDF p.1772, Table 4. 원문은 두 후자의 총비용에 별표를 달아 유의 차이가 없음을 표시한다. 표 각주의 문구와 p 표기가 어색하므로 정확한 검정의 의미는 별표 및 §4 서술 범위에서만 사용한다. 2번째 설정은 1번째보다 총비용 차이가 작지만 BO 비용은 높다. 세 번째는 조기 재고 비용이 크게 낮아지는데 BO가 커진다. 실질적으로 가장 좋은 점 하나를 선택해도 다른 norm이나 창과 통계적으로 구분되지 않을 수 있고, 제어의 목표가 납기라면 총비용만으로 선택할 수 없다.

[정의/유도] 기존 fab 목적함수를 C=ωW+πF+κB(기간 누적 상태량 W,F,B)로 두자. 두 정책 G(강한 gate)와 R(비교군)의 차이가 ΔF<0, ΔB>0라면,
$$
\Delta C=\omega\Delta W+\pi\Delta F+\kappa\Delta B.
$$
G가 더 나은 필요충분조건은, ΔB>0인 경우
$$
\kappa<-\frac{\omega\Delta W+\pi\Delta F}{\Delta B}.
$$
분자가 양의 절감이 아니면 양의 κ에서 우위가 성립할 수 없다. ω,π,κ는 비용/상태량·기간 단위. 이 부등식은 같은 정책 궤적과 비용계수만 바꿀 때의 산술적 조건이다. 비용계수 변화에 따라 정책 자체를 다시 최적화하는 결과와는 다르다. 논문의 BO·FGI 비용 계정을 TAKT 정지·종료 시 지각 계정으로 바꾸면 동일 순위가 보장되지 않는 이유다.

시드 1: Philipp Neuner & Stefan Haeussler (2021), Rule based workload control in semiconductor manufacturing revisited, IJPR 59(19), 5972–5991. https://doi.org/10.1080/00207543.2020.1797208 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2020.1797208 . 출판사 직접 열기는 403. 색인 본문과 기존 일반 조사의 접근 기록은 확인했다. 일반 조사 Table 4의 병목 경유 제품만 제어하는 LUMS-COR 변형은 제품 혼합에 따라 BO를 SA보다 크게 높인다. 모든 작업센터에 대한 제어 및 긴 고장 조건에 따라 norm을 재탐색해야 했다. 상세 수치와 접근 한계는 일반 조사 §3.2에 이미 있어 반복하지 않는다. 원문 직접 검증이 실패한 상세 Table 2 범위는 not found.

두 시드의 범위는 축소된 재진입 팹의 비용과 납기 편차 비교이다. 즉시 내부 허가 대조군에서 외부 수요 고정, 동일 OTIF 분모, 종단 미완료 포함, 29대 이동 차량, 동일 도크 및 법규를 모두 만족한 직접 실험: not found. 따라서 COLA/LUMS-COR가 단순 운송 허가보다 우수하다는 결론은 보류한다.

### 2.3 추가 팹 실험의 설계상 함정: 배치와 서로 다른 비교 지표

Simulation-Based Analysis on Operational Control of Batch Processors in Wafer Fabrication, Applied Sciences 2020, 10(17), 5936. https://doi.org/10.3390/app10175936 ; https://www.mdpi.com/2076-3417/10/17/5936 . [문헌 실험/색인 본문] 52-step 단일 제품 경로, 최대 6 lot 동시 배치, CONTIME 1h 간격(병목 이용률 95% 설정), CONWIP 70 lot(대략 같은 처리량을 내도록 사전 조정)으로 배치 규칙을 평가한다. 대기시간이 낮은 이용률의 batch processor에서도 병목 설비보다 길 수 있으며, 높은 배치 이용률에서는 minimum batch size를 바꿔도 효과가 작은 구간이 있었다(§4.2). CONTIME은 lead time 중심, CONWIP는 처리량 중심으로 비교한다. 출판사 직접 열기 429, 저자 명단/원문 표 전체를 이 조사에서는 확정하지 못했으므로 수치적 정책 우위의 증거로 쓰지 않는다. 저자 직접 검증: not found. 단순 count cap이 합류/배치 대기를 표현하지 못한다는 시험 설계 참고용이다.

주의: 동일 WIP, 동일 평균 처리량, 동일 외부 도착률, 동일 실현 완료량은 서로 다른 통제 조건이다. 한 제어를 고정 WIP로 운전하고 다른 제어를 고정 투입률로 운전해 더 좋은 지표만 비교하면 공정하지 않다. TAKT는 외부 주문 테이프를 고정하고 물리적 출력 차이 자체를 관찰해야 한다.

## 3. 형식적 반례: 요구 보존, 부하 정의, 불필요하거나 위험한 제어

이 절은 새로 제안하는 검증 모형이며 문헌의 숫자를 가져와 실제 결과인 것처럼 주장하지 않는다. 기존 일반 조사의 정의를 최소한으로 가져오고 깨지는 경우에 초점을 둔다.

### 3.1 외부 작지와 허가를 분리하지 않으면 반증 자체가 불가능

외부 demand release는 a_j(외부 공개 tick), q_j(수량), d_j(원래 납기 tick), 품종·공장·ID로 정의한다. 변경 불가. 내부 실행 authorization u_x는 동적으로 발생하는 생산 또는 운송 의무 x를 기존 실행 후보에 포함시키는 시각이다. 준비시각 e_x와 실제 시작 s_x, 완료 c_x를 분리한다. pre-shop pool은 발생했으나 아직 허가되지 않은 의무, 준비 대기와 정책 보류를 별도 표시한다. 하류 관측 WIP는 실제 재고/예약/이동 중/예상 완료/합류 준비 상태의 벡터이지 하나의 lot count가 아니다.

외부 작지의 일부 충족량 y_j(t)와 외부 backlog B_q(t):

$$
B_q(t)=\sum_{j:a_j\le t}(q_j-y_j(t)).
$$

초기 작지는 집합에 a_j≤0으로 포함하며 중복 계산하지 않는다. 미허가·허가·실행 중이라는 내부 상태가 q_j를 바꾸지 못한다. 신규 보충 의무는 부모 외부 주문과 일대일 대응하지 않을 수 있으므로 내부 의무의 ID 보존은 별도 원장에 둔다. 부품 재고의 개수 보존(공장 p, 품목 i):

$$
I_{pi}(t+1)=I_{pi}(t)+A_{pi}(t)+P_{pi}(t)-S_{pi}(t)-U_{pi}(t)-L_{pi}(t)
$$

A 입고, P 생산, S 출하, U 사용, L 기존 규칙상 폐기; 모두 개수/tick. 재고를 gate pool로 옮겼다고 물리 재고를 삭제하거나 소비된 것으로 치지 않는다. 출처: 프로젝트 정의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; input control이 외부 도착을 변경하지 않고 변동을 pool로 옮길 수 있다는 문헌 설명 Thürer, Stevenson & Land (2016), IJPE 174, 43–53, https://doi.org/10.1016/j.ijpe.2016.01.005 . 식은 정의에서 유도한 TAKT 원장 계약이다.

### 3.2 CONLOAD를 잔여 차량시간과 혼동하면 안 된다

Oliver Rose (1999), CONLOAD – A New Lot Release Rule for Semiconductor Wafer Fabs, WSC, 850–855, https://www.informs-sim.org/wsc99papers/123.PDF ; https://doi.org/10.1109/WSC.1999.823297 . 일반 조사 §2.1 참조.

제품 h(j)의 기준 평균 투입 후 체류시간 F_h(시간), 병목 B에서의 전체 표준 처리시간 b_jB(machine-time)로,
$$
w_{jB}=b_{jB}/F_{h(j)},\quad L_B=\sum_{j\in\text{active}}w_{jB}.
$$
비교는 L_B+w_iB<θ_B이며 θ_B=m_B ρ*로 설정하는 원전 버전을 기준으로 한다. 투입 시 기여량 가산, lot 전체 완료 시 제거한다. trigger형 CONLOAD 및 실제 잔여 처리량형과 구분한다. 다음 반례는 이 고정 기여량의 의미에서 나온다.

- 이미 차량의 마지막 배송을 끝낸 작지가 조립·검사를 기다리면, whole-order completion 시까지 CONLOAD 차량 credit을 잡아두는 방식은 실제 차량이 비어도 허가를 막을 수 있다.
- 반대로 배송마다 credit을 반환하는 방식은 조립에 필수인 이후 운송의 수요를 예고하지 못할 수 있다.
- 정책 적용 후 실측 F가 2배 늘었을 때 분모를 즉시 재학습하면 같은 활성 작지와 표준 시간이더라도 L이 절반이 된다. 실제 용량의 증가는 없다. 즉 유한 구간 동적 분모는 congestion을 숨기는 방향으로 작동할 수도 있다.

[TAKT 제안] F를 pilot에서 고정한 원전형 CONLOAD와 remaining workload guard를 각각 구현해 비교한다. 후보 x를 승인할 때 차량군 T의 실제 예상 잔여 일량 W_T(차량·틱), 생산군 g의 W_Pg(설비·틱)를 구분한다.

$$
W_T(t)=\widehat{w}(\mathcal A_T(t),\,z(t)),\quad
W_{P,g}(t)=\sum_{x\in\mathcal A_P(t)} \hat p^{rem}_{xg}(t).
$$

z(t)는 차량 위치·도크·법적 가용성·이미 확정된 순회. w는 공유 순회의 공차/적재 주행·상하차·점유 대기를 중복 없이 합산한 추정치. T와 P의 시간 단위를 섞지 않는다. h 창에서 가용 용량 예측:

$$
K_T(t,h)=\sum_{v=1}^{29}\sum_{\ell=t}^{t+h-1}e_v(\ell),\quad
K_{P,g}(t,h)=\sum_{m\in g}\sum_{\ell=t}^{t+h-1}e_m(\ell).
$$

e는 해당 시점의 물리·법률적 가용 비율(0~1); 예측치이지 미래 실제 난수를 읽은 값이 아니다. 휴식을 일량에 포함할지 가용 용량에서 제외할지 한 규약만 사용한다. 기존 할당 작업 시간을 용량과 잔여 일량 양쪽에서 다시 차감하지 않는다. 운송 한도 N_T=β_T K_T, 생산 한도 N_Pg=β_Pg K_Pg. 후보 추가 후 해당 한도를 모두 만족해야 일반 허가한다. β는 무차원. 병목 보호 규칙 및 oversize 예외는 별도 팔이다. 직접 실측된 29대 β와 h의 최적값: not found.

### 3.3 Corrected aggregate load / LUMS-COR: 예측 점수이지 물리량 보존식이 아니다

Oosterman, Land & Gaalman (2000), IJPE, https://doi.org/10.1016/S0925-5273(99)00141-3 ; Thürer et al. (2012), POM, https://doi.org/10.1111/j.1937-5956.2011.01307.x ; https://www.workloadcontrol.com/workload-control/order-release .

선형 경로의 k번째 작업에 예상 표준 설비시간 p_jk를 두면 corrected contribution은 p_jk/k. 일반적인 주기형 COLA/LUMS-COR에서 미완료 작업의 부하 합은

$$
L_g^{corr}(t)=\sum_{j\in\mathcal A}\sum_{k:r_{jk}=g,\;k\ \mathrm{unfinished}}\frac{p_{jk}}{k}.
$$

k는 원래 경로 위치이고 잔여 순번으로 매번 다시 정규화하는 별도의 변형이 아니다. 완료 시 해당 기여량을 제거한다. 주기형 허가는 L_g^{corr}+Δ_g(i)≤N_g인 모든 관련 작업센터에서만 한다. LUMS-COR는 주기적 상한과 direct-load 부족에 따른 연속 기아 예외를 결합한다.

[반례] k=5인 100 truck-tick 운송의 보정부하는 20, k=1인 20 truck-tick 운송도 20이다. 이 점수는 같지만 운송 물리량은 5배 다르다. 두 하류 배송이 거의 동시에 가능해지면 실제 자원 부하가 갑자기 쏠릴 수 있다. 병렬 BOM 경로에서 k=5라는 선형 위치 자체가 유일하지 않을 수 있다. 경로 깊이로 나누는 가설은 원전에서 검증한 직렬 경로의 효과와 동일하지 않다.

[TAKT 제안] T/P corrected score의 norm을 각 자원 단위로 분리하더라도 원래 truck-tick/machine-tick 잔여량을 동시에 보고한다. 경로 깊이 보정, 예상 도착 창 기반 보정 및 무보정 세 후보를 분리한다. 간접 부하 추정이 비뚤어질 때 correction이 정말 개선되는지 확인한다. 단순 p/k를 합계 차량 workload라고 부르지 않는다. DAG correction의 일반적으로 유효한 실증계수: not found.

### 3.4 SA 하한의 잘못된 일반화: 낮은 workload가 곧 굶주림은 아니다

Glassey & Resende (1988), Closed-Loop Job Release Control for VLSI Circuit Manufacturing, IEEE Transactions on Semiconductor Manufacturing 1(1), 36–46, https://www.resende.info/mauricio/doc/sa-ieee.pdf . 고정 병목 B, 병목 이전 가까운 공정의 lot를 포함한 병목 근접 부하 W_B^{near}를 계산하고, 첫 병목 방문까지의 시간 L과 병목 설비 수 및 안전계수에 따른 하한과 비교하는 원리다. 원전의 상세 위치 집합과 수리 보정은 일반 조사 §2.4에 있으며, 아래 식은 이동 자원용 가설로 별도 정의한다.

$$
W_B^{near}(t)=\sum_{x:\ ETA_x-t\le h_B}\hat p_{xB},\qquad
W_B^{near}<\alpha_B\,\hat m_B L_B.
$$

p는 machine-tick 또는 해당 자원 점유량, L_B는 예측 선행 리드타임(tick), m_B는 가용 자원 수 추정치, α는 여유계수. ETA가 낙관적으로 편향되면 아직 도착할 수 없는 물량을 근접 부하에 넣어 허가하지 않는 거짓 음성이 생긴다. 반대 편향이면 과도한 override가 발생한다.

실제 하류 조립에는 각 품목 i의 유효 가용량 I_i−R_i 및 배치당 BOM b_i가 필요하다. 현재 시작 가능한 완전한 kit 수:

$$
K^{now}_p(t)=\min_{i:b_{pi}>0}\left\lfloor\frac{\max(0,I_{pi}(t)-R_{pi}(t))}{b_{pi}}\right\rfloor .
$$

R은 다른 작업에 적법하게 할당된 예약량이다. ETA 도착은 예측 kit에만 반영한다. 동일 부품 재고를 두 작지에 동시에 귀속시키지 않는다. 실제 lot identity가 없는 현재 원장에서는 수량 배분으로만 추적한다(내부 브리프).

[반례] A 부품 100개, B 부품 0개, 각각 1개/배치이면 총 재고 100이나 kit=0이다. WIP 총량이 높다는 이유로 B 배송을 막으면 조립은 정지한다. 반대로 운송군 idle이 1대라는 이유만으로 필요 없는 A 추가 배송을 허가해도 B의 부족은 해결되지 않는다. 두 누락 부품을 각각 따로 평가하면 하나의 배송도 즉각 kit를 늘리지 못해 둘 다 거절하는 문제도 생긴다.

[TAKT 제안] kit 결핍과 예측 소진 시각, 후보 배송의 도착 가능성 및 합류의 최소 필요 묶음을 사용한 예외가 필요한지 반증한다. 그러나 실제 작업 시작의 재고/BOM/설비 검사와 법규를 예외가 우회하면 무조건 탈락한다. 모든 제어를 매번 우회한다면 상한형의 실질 효과가 없다는 결론을 내린다. SA의 하한을 무조건 최대 상한으로도 사용하거나 고정 cap과 같은 것으로 취급하지 않는다.

### 3.5 상한·하한 자체가 충돌하는 경계 및 간단한 교착 반례

[정의/유도] 후보 x의 필요 일량 p_x>N_T라면 prospective cap W+p_x≤N_T는 빈 시스템에서도 참이 될 수 없다. 이 상태의 정상적인 물리적 실행이 가능한 경우에도 무한히 pool에 남는다. 특히 긴 순회를 단위 작업으로 취급하면 발생한다. 대응은 법적·물리적으로 가능한 작업만 분할하거나, 사전등록된 단독 oversize release를 허용하고 초과량을 기록하는 것이다. cap의 의미를 바꾸므로 별도의 팔로 분리한다.

더 일반적으로, 하류 기아를 피하기 위해 근접 부하를 최소 S 이상 유지하면서 최대 N 이하를 동시에 요구할 때 S>N이면 두 조건은 양립 불가능하다. S≤N이어도 하나의 분할 불가능한 작업이 N−W보다 크면 추가 허가가 불가능하다. 이것은 조정 가능한 β가 부족한 것이 아니라 규칙의 feasibility 문제다. 다음은 최소 수작업 검증 사례(가상, 문헌 수치 아님).

| 구성 | 상태 | 실패 |
|---|---|---|
| 1개의 긴 배송 p=12, cap=10 | W=0 | 영구 미허가 |
| 1대 차량, 상류 생산 필요 | 생산 허가가 후속 배송 credit을 요구하고 배송 허가가 생산 완료를 요구 | 상호 대기 |
| A/B 두 부품, 각각 다른 배송 | 한 배송만으로 kit 증가=0 | 단일 후보 SA 평가가 둘 다 배제 |
| 하류 도크가 찼고 공장 가동에 다른 부품 필요 | 이미 출발한 차량이 도크를 점유하며 대기 | 상한 축소가 물리적 교착을 해소하지 못함 |

정상적인 작업이 있는데 해당 상태가 장기간 유지되면 blocked work order 조항 및 출력 guard에 의해 탈락시킨다. 자동으로 차량·재고·운전 제약을 삭제하여 복구하지 않는다.

### 3.6 근본적으로 개선 여지가 없는 경우

[정의/유도] 단일 자원, 동일 단위 처리시간, 알려진 준비 상태, 비선점, setup·운송 결합 없음, 무한 버퍼, 같은 순서의 work-conserving 실행이라는 축소 문제를 생각하자. 원래 수요 공개에서 곧바로 허가하는 정책의 j번째 시작/완료가
$$
s_j^A=\max(a_j,C_{j-1}^A),\qquad C_j^A=s_j^A+p_j
$$
이고 gated 정책은
$$
s_j^G=\max(a_j,u_j,C_{j-1}^G),\qquad C_j^G=s_j^G+p_j,\quad u_j\ge a_j
$$
이면 귀납적으로 C_j^G≥C_j^A이다. 고정 납기·비음수 지각 비용에서 실제 최종 총지각은 감소할 수 없다. 물리 WIP의 대기 위치만 바뀌거나 산출량이 감소한다. 재고가 다른 장소에 저장되어 서로 다른 물리 보유비를 부담하는 경우에는 전체 비용 결론이 별개다. 엔진의 종료 시점 미완료 0원이라는 결함은 이 정리와 반대로 보이는 계산 결과를 만들 수 있으므로 보조 장부가 필요하다.

[확장 논리] 즉시 허가가 단지 dispatcher가 선택할 수 있는 후보를 늘리는 것이고 dispatcher가 임의의 합법적인 후보를 선택하거나 보류할 수 있다면, gated 정책이 생성한 실행 스케줄도 그 후보집합에서 선택 가능하다. 이 이상적인 최적 dispatcher에 대한 gate의 우월성은 일반적으로 성립하지 않는다. 실제 고정 heuristic은 그런 선택을 못할 수 있으며, 예약의 비가역성·순회 묶음·도크 blocking 등 후보가 보인다는 사실이 물리적 행동을 바꾸면 포함 관계가 깨진다. 이것이 실제로 관찰해야 할 개선 메커니즘이다.

따라서 A/A0의 즉시 내부 허가와 gate 정책만 비교할 뿐 아니라, 동일 후보의 지연을 단순히 dispatch 의사결정에서 구현한 shadow-filter 팔을 별도 진단으로 비교한다. shadow-filter가 같은 행동과 비용을 만든다면 독립 WLC 계층이 성능상 필수라는 주장은 기각한다. 운영 설명성 및 계산량은 별도 문제다.

## 4. 공유 이동 차량에서 팹 가정이 깨지는 구체적 메커니즘

### 4.1 총 차량시간이 같아도 기한 내 배차 가능성이 다르다

[정의/유도] 시간창 [t,t+h]에 반드시 수행해야 하는 작업 집합 X의 각 작업 x가 가능한 차량 집합 E_x를 갖는다고 하자. 특정 차량 부분집합 V'만 수행 가능한 의무에 대해

$$
\sum_{x\in X:E_x\subseteq V'}p_x\le \sum_{v\in V'}K_v(t,h)
$$

가 모든 V'에 성립하는 것은 가용 시간 안에 완료하기 위한 필요조건이다(개별 점유시간이 독립·가산이라고 가정). 도크/순회 연속성·정수성·시간창·차량 위치 때문에 충분조건은 아니다. 차량별 가용시간 K_v는 truck-tick. 전체 T 상한만 검사하면 V'가 작은 경우의 불가능성을 발견하지 못한다.

가상 반례: 29대가 각 10틱 가용이면 총 290 truck-tick. 긴급 작업 2건이 같은 위치에 있는 동일 1대만 10틱 안에 수행 가능하고 각 6틱이 필요하다면 전체 12≤290이나 해당 차량 12>10이다. 전체 사용률이 낮아도 기한을 놓친다. 단순 작업수나 평균 truck-tick 예산을 병목 보호와 동일시할 수 없다. 제약의 실제 분포는 TAKT 엔진에서 계측해야 한다.

### 4.2 이동 시간은 고정 p가 아닐 수 있다: 추가 공개 OHT 반례/무효과

Jungwoo Ahn, Jihoon Bae, Hyojin Ahn, Seongjun Yu, In-Beom Park & Kwanho Kim (2026), Schedule-Informed Empty-Vehicle Dispatching for OHT Systems in Semiconductor Manufacturing, Systems 14(11), 1336. https://doi.org/10.3390/systems14111336 ; https://www.mdpi.com/2079-8954/14/11/1336 .

[문헌 실험/출판사 색인 본문 및 연구자 공개 README] 이동과 생산을 연결한 SOMOS에서 선제 위치 재배치(SEVD)의 결과는 다음과 같다. 24h, 120 OHT, 20짝, 동일 계획을 사용했다. 이는 release가 아니라 dispatch/repositioning 연구로 WLC의 직접 실증은 아니다.

| 지표 | Hungarian | SEVD | 해석 |
|---|---:|---:|---|
| 배정 후 공차 접근 평균 | 96.82 s | 71.23 s | 선택한 국소 지표 감소 |
| 출발지 대기 p90 | 428.74 s | 399.34 s | 상위 꼬리 지표 감소 |
| 전체 공차 이동 | 기준 | +17.8% | 대기 개선과 반대 방향 |
| 전체 주행거리 | 기준 | +6.8% | 국소 절감≠전체 절감 |

출처: 위 논문 초록/결론. 연구의 중요한 null finding은 schedule-derived 정보의 추가 기여가 통계적으로 확인되지 않았다는 점이다. spatial repositioning 자체가 주된 이득으로 해석되었다. 연구자는 완료된 운송에 대해서만 출발지 대기 통계를 만들고 미완료 운송을 제외했음을 밝힌다(§5). 따라서 통계의 검열 한계도 우리 실험에 매우 유사하다. 산업 실데이터 외부 검증이 없고 교착 회복 규칙도 없다. 직접 원문 페이지 열기는 cache miss였으나 출판사 색인 본문과 다음 공개 저장소를 읽었다.

소스 및 공개 입력: https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS- . GitHub 플러그인으로 실제 README 및 Dataset/SOMOS 디렉터리 목록을 확인했다. README는 고정된 생산계획, 방향성 레일 및 실제 차량 이동을 기술한다. 기존 testbed의 bay간 시간분포만 사용하면 차량간 간섭을 직접 모델링하지 못한다는 차이도 설명한다. TAKT 도로 트럭에 rail merge rules를 그대로 사용할 수 없고, 자료 공개가 상업 재사용 허용을 뜻하지 않는다(README는 All rights reserved 표기). 공개 데이터 실행·논문 수치 재현: not found/미실행.

### 4.3 배송의 결합 가능성을 gate가 제거할 수 있다

[TAKT 가설/수작업 반례] 두 부품 배송의 단독 왕복 소요가 각각 10틱, 동시에 묶은 순회가 13틱이라고 가정한다. 한도가 12 truck-tick이면 각 배송은 허용되지만 묶음의 정확한 13틱은 거절된다. 먼저 한 건을 실행한 뒤 두 번째를 수행하여 20틱을 쓰는 결과가 가능하다. 작업당 단독 10틱을 더하는 부하 모델은 묶음 자체를 보지 못해 더 강한 차단을 만들 수도 있다. 반대로 기존 순회에서 추가 배송이 차를 사실상 더 오래 점유하지 않는다면 신규 허가의 marginal workload는 작을 수 있다.

$$
\Delta W_T(x\mid A,t)=\widehat W_T(A\cup\{x\},t)-\widehat W_T(A,t).
$$

이 식은 후보 집합과 상태에 의존하며 단독 운송 p_x와 같지 않다. 추정된 순회가 재최적화되면 추정치 자체가 내려갈 수도 있다. 그러므로 gate 효과를 비교하는 팔에서 경로 생성·묶음 알고리즘을 함께 변경하면 원인 귀속이 불가능하다. 묶음이 파괴된 횟수, 단독 대 합승 추정 및 실제 차량 점유시간을 따로 기록한다.

### 4.4 수요 과부하를 낮은 WIP로 해결했다는 착시

[정의/유도] 같은 자원에 대해 새로 공개된 순수 처리 의무가 A(t), 실제 소진량이 S(t), 남은 총 일량(미허가 포함)이 B(t)라면 단위 일량 보존이 가능한 축소 문제에서
$$
B(t+1)=B(t)+A(t)-S(t),\quad S(t)\le K(t).
$$
따라서
$$
B(H)\ge B(0)+\sum_{t<H}A(t)-\sum_{t<H}K(t).
$$
하한이 양수라면 그 일량을 보존하는 어떤 gate도 전체 백로그를 0으로 만들지 못한다. 실제 네트워크에서는 A와 K가 동적으로 달라지고 공유 운송 p가 가산적이지 않으므로 이 식을 계측상 독립적인 자원/작업 부분집합에만 적용한다. 외부 수요 충족의 수량 보존은 항상 별도로 유지한다.

제어가 낮추는 것은 허가된 WIP이지 외부 offered load가 아닐 수 있다. 이 문제는 input/output 통합의 차이를 설명한 Thürer, Stevenson & Land (2016), https://doi.org/10.1016/j.ijpe.2016.01.005 와도 일치한다. 29대 실험에 차량 증설이나 외주를 몰래 섞지 않는다. 실제 용량이 모자라는 경우에는 capacity 부족이라는 결과를 남기는 것이 맞다.

## 5. 공개 팹 벤치마크의 재현성과 함정

일반 조사가 SMT2020/PySCFabSim, SMAT2022 및 시드 1 연관 데이터 후보를 정리했으므로 이 절은 독립 재현 여부를 묻는다. 공개 파일 존재, 원문 알고리즘 공개, 원문 수치 재현, 실제 자동차 공급망 타당성은 서로 다른 검증 단계다.

| 자료 | 실제 접근/검증한 것 | 할 수 없는 주장 |
|---|---|---|
| SMT2020, Kopp et al. (2020), IEEE TSM 33(4), 522–531, https://doi.org/10.1109/TSM.2020.3001933 ; https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets | 기존 보고서에서 HVLM/LVHM 파일 목록 확인 | 이 데이터가 시드 논문의 원본 실행 입력이거나 차량 경합을 재현한다는 주장 |
| SMAT2022, Lee et al. (2022), WSC, https://informs-sim.org/wsc22papers/339.pdf ; https://github.com/kwoo-lee/SMAT2022 | 일반 조사에서 AMHS용 입력 및 일부 파일 확인 | 공장간 복합 트럭 순회, EU 휴식, BOM 합류를 그대로 모델링한다는 주장 |
| Adaptive Workload Control, Mendeley Data, https://data.mendeley.com/datasets/4n83dt4tzm/2 | 이번 조사에서 V2·서지·CC BY-NC 3.0 확인 | 개별 실행 파일 및 입력·난수·재현 가능 여부 not found |
| SOMOS, Ahn et al. (2026), https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS- | README와 실제 디렉터리 목록 확인, 고정 plan/물리 이동 모델/실험 실행 스크립트 | 원전 CONLOAD/SA/LUMS-COR 알고리즘을 포함한다는 주장, 도로 실증, 상업 사용권 |
| Neuner & Haeussler (2020), Mendeley V3, https://data.mendeley.com/datasets/jhrzc4wgf5/3 | 일반 보고서의 서지 정보 확인 | 개별 파일 이름 및 두 시드의 exact replication not found |

추가로 SOMOS에서 확인한 공개 파일 목록(링크는 실제 GitHub 플러그인이 반환한 경로):

| 파일 | 사용 후보 및 제한 | 직접 URL |
|---|---|---|
| ProcessStepInfo.txt | 공정 경로·처리시간 입력(README 설명) | https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS-/blob/main/Dataset/ProcessStepInfo.txt |
| MachineInfo.txt | 설비 위치/군 입력 | https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS-/blob/main/Dataset/MachineInfo.txt |
| MachineTypeInfo.txt | 설비군 WIP/정책 관련 입력 | https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS-/blob/main/Dataset/MachineTypeInfo.txt |
| TravelTimeInfo.txt | 계획용 bay간 이동시간, 실제 차량 경합과 구별 | https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS-/blob/main/Dataset/TravelTimeInfo.txt |
| layout_oht.csv | 이동 그래프 관련 입력 | https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS-/blob/main/SOMOS/layout_oht.csv |
| gantt_final | 고정 계획 디렉터리(하위 파일 미검증) | https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS-/tree/main/SOMOS/gantt_final |
| Simulation_Main.py | README상 CONWIP 및 이벤트/KPI 조정 위치 | https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS-/blob/main/SOMOS/Simulation_Main.py |
| Decision_Maker_OHT.py | 차량 배차/위치 제어 구현 위치 | https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS-/blob/main/SOMOS/Decision_Maker_OHT.py |
| main_exp_run.py, abl_run.py, sweep_run.py | 반복/제거/차량 수 민감도 실행 스크립트 | https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS-/tree/main/SOMOS |

위 파일의 바이트 내용을 전부 읽거나 실행한 것은 아니다. 알고리즘 재구현은 Rose(1999) https://www.informs-sim.org/wsc99papers/123.PDF , Glassey & Resende(1988) https://www.resende.info/mauricio/doc/sa-ieee.pdf , Neuner et al.(2020) https://informs-sim.org/wsc20papers/189.pdf , Thürer et al.(2012) https://doi.org/10.1111/j.1937-5956.2011.01307.x 에 명시된 원전 규칙과 전용 규칙을 분리해 검증한다. 시드 두 논문의 코드 및 정확한 데이터·난수·초기조건을 포함한 독립 end-to-end 재현 패키지와 실패한 독립 재현 결과: not found. 논문 결과 불일치(§1.2), 저자 자신의 null finding(§4.2), 현장 도입 중단(§1.6)은 확인했지만 이것들을 독립 exact replication failure라고 부르지 않는다.

[TAKT 제안] 같은 고정 수요에서 물리적 이동을 무한/고정 평균/실제 공유 차량 세 가지로 바꾸는 명시적 sensitivity arm을 별도로 둘 수 있다. 단, 실제 TAKT 채택 판단은 원래 차량·도로·도크·법률이 있는 팔에서만 한다. 원래 물리 모델을 단순화해 gate가 이긴 결과를 채택 근거로 삼지 않는다. 공개 벤치마크의 입력·버전·해시·실행 설정 및 출력 비교를 함께 보존한다.

## 6. 29대 스트레스 반증 시험: 성공하는 조건보다 실패하는 조건을 먼저 봉인

### 6.1 대조군과 대립 가설

다음 팔은 연구 설계 제안이지 실행 결과가 아니다. 기존 일반 조사와 공통되는 A/B/C/D를 사용하되 비판용 대조군을 추가한다. 모든 본 비교의 차량 수=29, 원래 외부 수요 테이프, 모든 due tick, 기존 운송 경로 생성, 생산 BOM/처리시간, 법정 운전·휴식, 초기 재고, 실제 cost ledger를 유지한다. 동일 stress층 안에서만 비교한다.

| 팔 | 내부 허가 정책 | 무엇을 반증하는가 |
|---|---|---|
| A | 기존 즉시 내부 허가 | 현행 기준 |
| A0 | 계측 및 새 허가 모듈 연결, cap=∞, 예외 비활성 | 모듈 삽입 자체가 결과를 바꾸지 않는가 |
| B | 차량 잔여부하 상한만 | 생산 gate 없이도 충분한가 |
| C | 운송·생산 분리 상한 | 생산 cap이 추가 이득보다 기아를 만드는가 |
| D | C + SA 최소 예외 | 기아 감소 또는 cap 무력화인가 |
| E | corrected aggregate load 방식 | 경로 보정의 이득이 물리량 과소계상인가 |
| F | 원전형 CONLOAD 투입/완료 credit | 잔여 부하와 고정 credit 중 무엇이 실제로 맞는가 |
| G | DBR-inspired 단일 병목 보호, 기존 배차 | 강한 병목에서 단순 보호가 더 좋은가 |
| R | gate 없이 배차 후보에 같은 보류 조건을 적용하는 shadow-filter | 독립 제어 계층이 필요한가 |
| P | 오직 pool 정렬/selection의 차이만 교차 시험 | 알고리즘 우위가 정렬 우위로 바뀌는가 |

G/R/P는 대안 팔이며 주 평가에서 몰래 바꾸지 않는다. 동일 seed와 같은 초기 상태에서 paired 비교한다. A0가 기존 A의 외부 수요, 이벤트, 물리 상태, 완료·원장을 재현하지 못하면 나머지 결과는 무효. 새 계측 원장의 로그 차이 자체는 허용하되 동작 차이는 허용하지 않는다. 연구 근거: Thürer et al. (2014) https://doi.org/10.1080/00207543.2014.907514 ; Thürer et al. (2017) https://doi.org/10.1016/j.ijpe.2017.03.025 ; 기존 실험 원칙 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

대립 가설을 미리 나눈다.

- H1(과다 허가): 미리 너무 많은 비긴급 의무를 실행 후보에 넣어서 기존 heuristic의 물리적 자원 선택을 왜곡한다. gate로 줄일 수 있다.
- H2(용량 부족): 허가 집합 크기가 아니라 실제 가용 차량/도크/공급 부족이 원인이다. gate는 물리 소진량을 늘리지 못한다.
- H3(선택 편향): 상한형 개선은 쉬운 작업 선택 효과이며, 장거리/큰 작업·조립 핵심 부품이 굶는다.
- H4(종단 검열): 비용 개선은 완료를 H 밖으로 이동시킨 데서 생긴다.
- H5(무효): 기존 배차·보충의 자연 제약으로 gate를 추가해도 실질적인 후보/행동 차이가 없다.
- H6(반대): 즉시 허가 또는 단일 병목 보호가 복합 제어보다 낫다.

### 6.2 스트레스층: 29대 고정, 외부 수요를 정책이 변경할 수 없음

층을 만드는 것은 사전에 정의된 외생 시나리오 차이이지 정책 효과가 아니다. 이미 프로젝트에서 봉인된 29대 stress dataset이 있다면 그 정의를 그대로 사용한다. 정확한 stress별 입력 수치: not found. 아래는 기존 층이 없을 때의 비판용 설계 예시. 층별 외부 수요·납기를 모든 팔에서 동일하게 고정한다.

| 층 | 고정된 외생 조건 | 가장 먼저 의심할 실패 |
|---|---|---|
| S0 | Leipzig 기준 시나리오 | gate 추가 무효과 |
| S1 | 특정 지역 집중의 수요/부품 필요량 또는 도크 대기 증가 시나리오 | 위치별 부족, 전체 workload 상한 오류 |
| S2 | 일시적 차량 비가용/법정 휴식 집중/도크 병목 시나리오 | 실제 기아와 정보상 기아의 불일치 |
| S3 | 구조적 고부하·장거리 또는 제품 혼합 변동 시나리오 | oversize 무한 대기, 출력 하락, 장기 적체 |
| S4(기전 확인용 별도) | 높은 비병목 여유와 강한 단일 차량 병목 | DBR-inspired가 이중 cap보다 유리할 가능성 |
| S5(기전 확인용 별도) | 낮은 offered load와 많은 실제 여유 | 즉시 허가와 동일하거나 gate만 추가 지연 |

S4/S5는 기존 stress 시험을 바꾸지 않고 명시적 추가 대안으로만 실시한다. 모든 층에서 기본 물리 규칙·요율·법규는 동일하다. 스트레스 생성에 수요 변화를 쓸 경우 층별 원래 수요를 미리 정의하고 시험군이 수요를 재설정하지 못하게 한다. 정책별 관측 busy fraction으로 층을 사후 정의하면 선택 편향이 생긴다. 독립 pilot의 offered demand/가용 capacity 및 실제 상태 로그를 사용하여 강도를 설정한다.

### 6.3 튜닝 범위: 논문을 복사하지 말고 무효영역을 찾아라

| 문헌 | 확인된 설정 범위 및 전제 | 이식 금지 이유 |
|---|---|---|
| Neuner et al. (2020), WSC, Table 3, https://informs-sim.org/wsc20papers/189.pdf | SA α 2.5–4.5(loose), 3.5–5.5(tight); CONLOAD 2.0–2.4/2.3–2.7; COLA 1900–2100, 납기창 5760–12960분(납기별 부분범위) | 2대 고정 병목 중심 축소 팹, 해당 단위·경로와 비용, 긴 관측 |
| Haeussler et al. (2023), FSMJ, https://doi.org/10.1007/s10696-021-09440-9 | norm 4–10, time limit 10–30, load threshold 15–35 (모형 time units) | 모든 재료 가용, 순수 job shop |
| Thürer et al. (2017), IJPE, https://doi.org/10.1016/j.ijpe.2017.03.025 | WLC 4–10 time units, DBR 9–15 jobs; 병목 90%, 비병목 작업시간 −5/20/35% | 심한 병목의 상대 순위 역전 시험이지 29대 norm이 아님 |
| Thürer et al. (2014), IJPR, https://doi.org/10.1080/00207543.2014.907514 | UBR norm 5–10, UBRLB 4–9 (Table 6–8 해당 설정) | 큰 작업의 선택 불이익 및 pool 순서 영향 |
| TAKT 29대 | 실증된 threshold, α, review interval, horizon별 optimal 범위 | not found |

[TAKT 제안] β_T,β_P의 탐색은 일반 조사 후보(0.5, 0.75, 1, 1.5, 2, ∞)를 실측과 분리해 pilot로만 사용하고, 0 및 oversized case도 고의 실패 단위시험에 포함한다. 시간창은 baseline의 actual service/lead time 분포로부터 미리 설정하고 h가 너무 작거나 긴 경우를 포함한다. 주기 1/10/30/60 tick과 event-based를 구분한다. β_T,β_P의 독립 효과와 override 조합을 분리하고, 모든 후보의 원시 결과를 기록한다. 이 수치는 문헌 추천이 아니라 자체 설정 후보이다. 서로 다른 알고리즘 norm은 단위가 다르므로 동일 숫자에서 맞대결하지 않고 성능 곡선 및 관측된 출력·WIP 영역에서 비교한다.

gate가 실제 차단한 eligible 후보수, 보류시간, SA 초과횟수, 재검토 횟수, 최종 실행 선택 변경횟수, 실제 승인 vs 후보 순서의 차이를 기록한다. 예외 비중이 커지면 cap이 실질적으로 꺼졌는지 조사한다. parameter plateau에서 개선이 없다는 결과도 보고한다. 특정 seed·특정 norm의 우연한 최저 비용만 채택하지 않는다.

### 6.4 현행 장부를 변경하지 않고 유한구간 착시를 공격

기존 총비용 C_legacy는 정지·완료 시 지각·차량 임금/유류/감가 및 재고/기타 비용의 합이다. 원래 정지 조건은 외부 수요가 있으나 자재 부족 등 기존 판정의 배치 불가 조건에 연결되어야 한다. guard가 수요 없음으로 바꾸지 못한다. 준비된 설비와 완전한 kit가 있는데 guard가 실행을 금지하면 별도 guard-idle로 계측한다. 실제 엔진 장부의 정지 조건은 변경하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

$$
C^{legacy}_{late}=\sum_{j:C_j\le H} r_j q_j [C_j-d_j]_+,
\quad H=24780\ \text{(Leipzig)}.
$$

r_j는 cost/(unit·tick), q_j는 주문 수량, C_j는 완료 tick(미완료 ∞), d_j는 원래 납기. [x]_+=max(0,x). 원 장부의 종료 경계 규약을 따른다.

[정의/유도] 보조적인 이미 발생한 지각료 하한은
$$
C^{acc}=C^{legacy}+\sum_{j:a_j\le H,\;C_j>H} r_jq_j[H-d_j]_+ .
$$
이것은 H 이후 비용을 추정하지 않고, 완료 시 주문 전체 q_j를 과금한다는 기존 규약에 일치시키는 보조 장부이다. 부분 납품 수량별 연체의 backlog area는 이와 별도이며 이중 과금하지 않는다. 원 비용 계약을 덮어쓰지 않는다.

가상 반례(모든 숫자는 산술 예시): 두 주문 j1,j2의 due=100, H=120, 각 q=10, r=1. 다른 비용은 같다고 가정.

| 정책 | C1 | C2 | legacy late | 미완료 보조 | accrued late | 정시율 | 실제 충족 수량 |
|---|---|---|---:|---:|---:|---:|---:|
| A | 110 | 115 | 250 | 0 | 250 | 0% | 20 |
| G | 99 | 미완료 | 0 | 200 | 200 | 50% | 10 |

이 예에서는 accrued까지 더해도 G가 비용과 정시율상 이기지만 출력은 반토막이다. 즉 accrued만으로 충분하지 않고 output guard도 독립적으로 필요하다. 또 G에서 C1=110, C2=미완료라면 legacy late=100으로 A보다 낮으나 accrued late=300으로 A보다 높아 순위가 역전된다. 주어진 장부 정의로부터의 직접 산술 반례이지 실험 결과가 아니다.

기존 OTIF(프로젝트 용어)는
$$
OTIF(H)=\frac{\sum_{j:d_j\in \mathcal H}1(C_j\le d_j)}
{\#\{j:d_j\in\mathcal H\}}.
$$
분모는 원래 판 내 납기 집합으로 고정하며, 미허가·미완료는 실패로 남는다. 빈 cohort는 N/A. 납기 변경, 작지 재발급을 이용한 ID/분모 변경, 종료 이후로 미룬 작지 제외는 무효 처리한다. OTIF의 order count와 quantity-weighted 완성률은 별개다.

추가로 고정된 모든 외부 작지를 포함하는 생존/검열 관측 및 backlog 면적을 사용한다.
$$
A_B=\sum_{t=0}^{H-1}\sum_j1(a_j\le t<C_j)
=\sum_{j:a_j<H}[\min(C_j,H)-\max(a_j,0)]_+ .
$$
단위는 order·tick. 시작 당시 open인 주문 및 tick 경계는 양 팔 동일하게 맞춘다. 완료 주문만의 C_j−u_j 평균을 주 지표로 사용하지 않는다. 미완료 pool 대기 관측값은 H−e_x의 하한과 검열 표시를 같이 보존한다. run-off를 실행할 경우 H 이후 동일한 외부 테이프 또는 동일한 신규 수요 차단과 공통 사후 정책을 명시한다. H 이후 추가 비용은 원래 장부가 아니라 민감도 결과다. run-off에도 잔여 작업이 있으면 공개한다. SOMOS에서 완료된 운송만 대기시간에 포함한 실제 유사 위험: https://doi.org/10.3390/systems14111336 .

### 6.5 법규, 재고, 출력 손실을 하드하게 검증

EU 운전 제약은 기존 코드 규칙을 유지한다. 프로젝트 브리프에 540틱 연속운전, 1080틱 일 운전, 90틱 휴식, 1320틱 일 휴식이 기록되나 이 숫자를 모든 국가 실제 법규의 완전한 표현이라고 주장하지 않는다. 외부 법규 재해석이나 지역별 규칙 변경은 이 조사 범위 밖이다. 출처: 위 내부 브리프.

| 진단 | 원래 상태에서의 정확한 관측 | 반증 |
|---|---|---|
| gate-induced transport idle | 합법적으로 이용 가능한 차량과 준비된 후보 및 실행 가능 순회가 존재하지만 승인 때문에 선택 불가인 tick | 단순 busy fraction 하락을 개선이라 부르지 않음 |
| guard-induced production idle | 외부 수요와 모든 BOM 부품 및 설비가 준비됐으나 승인만 없음 | guard가 출력 감소를 만들면 탈락 |
| downstream starvation | 원래 수요 존재·부품 부족 조건 및 누락 품목 | 정지비가 왜 변화하는지 원인 분리 |
| upstream blocking | 하류 공간/도크가 없어 출하/완료 못 한 작업과 시간 | WIP가 다른 위치로 옮겨졌는지 |
| physical output | 완성 배치 및 외부 실제 충족 수량, 품종별 완료, 종료 backlog | 가드가 산출량을 낮추면 비용과 무관하게 실패 |
| long-job discrimination | fixed baseline estimate 기준 부하 상위 분위수, age, 지각, 목적지/품종 | 전체 평균과 큰 작업 결과가 반대인지 |
| legal/new blocked | 기존 판정 계약의 법규 위반 및 신규 막힌 작지 | 위반 즉시 거절 |
| bypass/no-op | 승인 예외, 상한 초과 기간/량, 실제 dispatch 변경 | 작동하지 않은 제어의 성과 귀속 불가 |

기아 측정은 반사실적인 계산이 필요할 수 있다. 한 시점의 기존 dispatcher를 동일 상태에서 guard on/off로 호출하여 가능한 후보와 선택 차이를 기록하되, 이후 전체 궤적의 차이와 동일시하지 않는다. 계측이 난수·예약·차량 상태를 변경하지 않는지 A0에서 확인한다. 실제 도크 blocking 및 법적 휴식은 guard-induced idle과 분리한다.

### 6.6 짝 비교가 오히려 잘못된 결론을 내는 경우

Gordon M. Clark (1990), Use of Common Random Numbers in Comparing Alternatives, WSC, https://informs-sim.org/wsc90papers/1990_0066.pdf ; Samuel M. T. Ehrlichman & Shane G. Henderson (2008), Comparing Two Systems: Beyond Common Random Numbers, WSC, https://informs-sim.org/wsc08papers/027.pdf . 일반 조사에 이미 있는 난수법의 반증 포인트를 사용한다.

$$
D_s=Y_{G,s}-Y_{A,s},\qquad
Var(D_s)=Var(Y_G)+Var(Y_A)-2Cov(Y_G,Y_A).
$$

동일 seed라는 숫자가 동일 외생 이벤트를 보장하지 않으며, 정책이 이벤트 수/순서를 바꾸면 난수 호출이 달라진다. 양의 공분산이 없으면 짝 비교의 분산 절감도 보장되지 않는다. 외부 수요/납기/고장/외생 교란 tape, 개별 ID keyed RNG/분리된 stream, 초기 state hash를 양 팔에서 대조한다. 내부 행동에 따라 생성되는 사건은 같은 미래 실현을 강제하지 않는다.

n개의 독립 seed pair에서 평균 차이와 분산:
$$
\bar D=n^{-1}\sum_sD_s,\quad s_D^2=(n-1)^{-1}\sum_s(D_s-\bar D)^2.
$$
근사가 적절하다면 양측 95% 구간은 \bar D±t_{n-1,0.975}s_D/\sqrt n. 이때 반복 단위는 seed pair이지 tick이나 배송 개수가 아니다. 고부하 꼬리와 collapse 사례가 있으면 전체 짝 차이와 seed-pair bootstrap 민감도를 함께 보고한다. CI가 0을 포함한다는 것은 우월성을 입증하지 못했다는 뜻이지 두 정책의 동등성 증명이 아니다.

비용 하락과 출력 비열등을 분리해서 판정한다. 예를 들어 ΔC=G−A, ΔQ=G−A라 할 때 개선 주장에는 비용 차이의 상한이 기존 계약을 만족하고, Q 차이의 하한이 사전에 고정한 −ε_Q 이상이어야 한다. 출력 감소가 guard에 의해 발생하면 ε_Q를 이용해 덮지 않는다. 원래 계약의 정확한 비용/OTIF margin 및 별도의 ε_Q는 not found이므로 임의로 정하지 않는다. 여러 stress·norm·팔을 본 뒤 유리한 것만 발표하는 선택을 막기 위해 pilot과 holdout을 분리하고 최종 비교·다중 비교 규약을 사전등록한다. 기존 15짝은 이전 연구의 탐색/연결 자료이며 WLC 검정력이 보장된 샘플 수가 아니다. WLC 짝차이의 분산과 필요한 반복수: not found.

### 6.7 판정표(현재 값은 미실행)

실제 엔진에서 29대 workload-gated 정책을 실행할 수 있는 완전한 실험 입력·실행 결과는 이번 조사에서 제공되거나 실행되지 않았다. 아래는 요청된 fixed demand 비교의 등록 양식이다. 문헌의 결과로 빈 칸을 채우지 않는다.

| 스트레스층 | B−A 비용/정시율/출력 | C−A | D−A | G−A | R−A | 결론 |
|---|---|---|---|---|---|---|
| S0 기준 | not found | not found | not found | not found | not found | 미실행 |
| S1 지역·도크 | not found | not found | not found | not found | not found | 미실행 |
| S2 일시 비가용 | not found | not found | not found | not found | not found | 미실행 |
| S3 고부하 | not found | not found | not found | not found | not found | 미실행 |
| S4 강한 단일 병목(추가) | not found | not found | not found | not found | not found | 미실행 |
| S5 저부하(추가) | not found | not found | not found | not found | not found | 미실행 |

각 셀은 paired n, seed IDs/tape hashes, 원 비용 Δ%, accrued 비용 Δ, OTIF Δ%p, 외부 완료량 Δ, 전체/연체 backlog 면적 Δ, pool 검열시간, guard-idle, 장거리 꼬리, 도크 대기, 예외/초과, 법규 및 신규 막힘, CI와 사전 판정 사유를 포함한다. E/F/P의 추가 상세표도 같은 필드를 사용한다.

**기각 우선순위:** (1) 수요·납기·법규·원장 불일치면 실험 무효. (2) 물리적으로 가능한 작업이 gate 때문에 영구 보류되거나 신규 blocked가 생기면 탈락. (3) guard가 출력 감소를 만들면 탈락. (4) legacy 이득이 미허가 및 종단 비용을 포함하면 없어지면 성능 개선 주장을 기각. (5) 장거리/큰 작업의 심각한 악화가 평균에 가려지면 원래 판정 계약과 별도로 문제를 기록하고 채택 보류. (6) 대조군과 실행 행동이 같거나 실제 차이가 불확실하면 무효과/판정 보류. (7) R 또는 G가 동등하거나 우수하면 복잡한 WLC를 필수라고 주장하지 않는다. 어느 층에서만 유효한지 공개하고 다른 판에 외삽하지 않는다.

## 7. 근거의 한계 및 최종 반대 판정

- 시드 두 편과 일반 조사, 추가 공개 연구 원문/저자 원고·서지·코드 목록을 확인했다. 출판사 접근 오류(시드 IJPR 403, 일부 ScienceDirect 403/429, MDPI cache miss/429)가 있었고 PDF screenshot은 여러 차례 cache miss로 실패했다. 접근 가능한 본문과 텍스트 표를 우선했고, 세부 정보가 없으면 not found로 남겼다. Kanet/Land, 두 단계 조립 연구, 실제 도입 중단의 원 프로젝트는 전문 직접 검증이 제한적이었다.
- 명시적인 독립적인 exact replication 실패 논문(시드 두 편의 같은 입력/코드를 독립 실행하여 실패), 원 논문 전체 실행 코드, 산업 현장의 공유 트럭 WLC 대조 실험, BMW/Škoda/Toyota/Hyundai 적용 여부, 29대 최적 norm 및 실측 성능: not found.
- Allgeier et al.의 무효과·역전은 고부하 결정론적 모델, Thürer et al.의 상한 편향 및 DBR 우위는 job-shop 모형, Haeussler et al.의 창 trade-off는 조기 재고가 비용인 모형, SOMOS는 이동 자원 dispatch 모델이다. 서로 다른 증거를 합쳐 하나의 실증적 효과량으로 계산하지 않았다. SOMOS 논문의 국소/전체 이동 trade-off 및 null finding은 출판사 검색 색인 본문 및 저자 README까지 확인했고 직접 원문 페이지는 열리지 않았다.
- 논문들의 재현 코드는 실행하지 않았고 TAKT에 구현하거나 시뮬레이션을 실제 수행하지 않았다. 신규 실험 팔·부하 모델·수작업 반례·출력 보존 조건은 비판을 위한 자체 설계다. 기존 프로젝트 계약의 수치나 운송/생산 물리 규칙을 변경하지 않는다.
- 반대 관점에서의 권고: **WLC 자체는 보류하고, 수요/허가 분리의 계측 모듈과 반증 시험을 먼저 허용한다.** 기존 배차가 사실상 gate 역할을 하는지, 고부하에서 비용 우위가 사라지는지, 강한 병목에서 단순 보호가 더 좋은지 확인한 뒤에만 정책을 채택한다. 실패가 발생하면 norm을 계속 조절해 성공 사례만 골라내지 말고 실패 조건을 판정 계약과 함께 남긴다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 우리 사례의 변경/권고 | 근거 URL |
|---|---|
| 즉시 내부 허가를 반드시 기준으로 두고 pool 포함 전체 체류와 지각 비교 | https://doi.org/10.1016/0272-6963(81)90003-6 ; https://doi.org/10.1080/00207543.2014.907514 |
| 상한이 큰 작업을 차별하는지, pool 정렬 및 실제 배차를 분리 검증 | https://eprints.lancs.ac.uk/id/eprint/68845/1/Thurer_et_al_IJPR_2014_Cont_OR.pdf ; https://doi.org/10.1080/00207543.2015.1047978 |
| 강한 차량 병목층에 DBR-inspired 대조군, 약한 병목층과 분리 | https://doi.org/10.1016/j.ijpe.2017.03.025 |
| 고부하에서 무효과·이미 늦은 작지 악화를 인정, 이동시간·고장 가정 확인 | https://www.informs-sim.org/wsc20papers/166.pdf |
| 합류와 실제 BOM 준비를 지키되 허가와 실제 시작 분리 | https://doi.org/10.1080/00207543.2012.676685 ; https://www.resende.info/mauricio/doc/sa-ieee.pdf |
| 창 제한의 납기 역효과 및 사실상 no-op인 adaptive rule 검사 | https://doi.org/10.1007/s10696-021-09440-9 ; https://informs-sim.org/wsc20papers/189.pdf |
| 차량 위치·이동 간섭 및 완료 운송만의 KPI 검열을 확인 | https://doi.org/10.3390/systems14111336 ; https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS- |
| 원장 불변, 미완료 연체 보조원장 및 실제 출력 하락 탈락 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://doi.org/10.1016/j.ijpe.2016.01.005 |
| 공개 코드/입력과 논문 수치 재현·실제 검증 구분, 실패 이력 보존 | https://data.mendeley.com/datasets/4n83dt4tzm/2 ; https://doi.org/10.1016/j.ijpe.2011.02.018 ; https://doi.org/10.1016/j.ijpe.2007.05.012 |
