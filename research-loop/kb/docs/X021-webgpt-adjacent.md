---
id: X021-webgpt-adjacent
question_id: X021
domain: dispatch-loading
source: webgpt-adjacent
title: 과부하에서의 수락 약속과 납기 여유
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #21 — 이미 지킬 수 없는 약속과 구할 수 있는 작지를 구분하되 미납을 숨겨 정시율을 올리는 편법을 막아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X021 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X021 보완 연구 — 비선점 서버의 수락 제어, 동적 배차, 예측 안전 필터 및 경제적 용량 배분에서 배우는 과부하 운송 약정

조사 기준일: 2026-11-28. 관점: 이웃 분야와 2021–2026년의 새 근거. 일반 채팅에서 직접 웹 검색 및 원자료 열람을 수행했다. Deep Research는 사용하지 않았다.

## 0. 요약과 판정

**조건부 도입: slack을 배차 순위 하나로 사용하지 말고, 현재 상태의 불가능성 증명, 기존 약정을 보존하는 실행 가능 계획, 미래 수요에 대비한 선택권 보존을 분리한다.** 이웃 분야에서 특히 전이할 만한 최근 성과는 다음과 같다.

1. 실시간 서버: 비선점 다중 코어의 가용 시각 구간과 도착 곡선을 이용한 온라인 수락 검사(RTNS 2024). 기존 약정을 보존한다는 구조가 핵심이다. https://doi.org/10.1145/3696355.3696359
2. 당일 배송: 즉시 출발과 다음 배차 시점까지의 통합을 구별하는 동적 배차 파동; 확률 시나리오 기반 ICD와 ML+조합 최적화가 동일 대회 문제에서 경쟁했다(2022–2024). https://proceedings.mlr.press/v220/kool23a.html ; https://doi.org/10.1287/trsc.2023.0111 ; https://doi.org/10.1287/trsc.2023.0107
3. 제어공학: 학습 제안과 실행 가능성 검사를 분리하고 이전의 실행 가능 계획을 보존하는 안전 필터(2021–2023). https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1109/TAC.2022.3175628
4. 통계·네트워크: 예측 정확도 변화에 따라 보정을 갱신하고, 예측이 틀려도 기준 알고리즘으로 되돌아가는 설계. 2026년에는 미지의 패킷 가치를 학습하는 문제에서도 경쟁비와 regret을 구분한다. https://arxiv.org/abs/2106.00170 ; https://www.jmlr.org/papers/v25/22-1218.html ; https://arxiv.org/html/2305.07164 ; https://proceedings.mlr.press/v306/genalti26a.html
5. 경제·서비스 산업: 미래 요청을 위한 용량 선택권과 서비스율의 분포를 별도 고려한다. 하지만 고객 주문 거절, 가격으로 수요 변경, 미서비스 가치 소멸은 TAKT에 그대로 적용하면 안 된다. https://doi.org/10.1287/OPRE.2022.2398 ; https://doi.org/10.1016/j.ejor.2022.12.009

**이번 보고서의 새로운 계산:** 트랙터 2대, 서로 다른 호환성의 트레일러 2대, 전용 운송 5건, 수송과 후속 생산을 분리한 소형 정답지에서 최대 정시 외부 작지는 4/5이다. 즉시 출발 EDF/LSF 3/5, 2틱 한정 유보 후 재평가 정책 4/5. 모든 주문을 처리한 H=24의 원 비용 식은 각각 107, 81이다. 단 하나의 지각 단가를 바꾸는 별도 민감도 팔에서는 107 대 117로 역전된다. 트랙터와 특수 트레일러를 각각 단독 증설하면 최대 정시 수는 변하지 않지만 함께 증설하면 5/5가 된다. 계산은 §8–9의 자체 입력·열거와 온라인 재생 코드에 따른다. 공개 실측 데이터나 실제 TAKT 실행 결과가 아니다.

[not found] 자동차 제조 인바운드의 외부 작지를 삭제하지 않으면서, 이산적인 비선점 운송·적재·트랙터/트레일러·생산 동시성·도크·운전자 규정·원 비용을 모두 만족하는 일반적 경쟁비 또는 2021–2026 공개 OEM 현장 A/B 실험. 이 보고서는 해당 수치 보장을 주장하지 않는다.

## 1. 범위와 기존 보고서와의 관계

먼저 GitHub 플러그인으로 master의 다음 원문 전체를 읽었다(읽은 blob SHA fc6cb4f7c1eb4456c189260539708253108d4e2f).
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X021/webgpt.md

기존 원문에는 Chen et al.의 region algorithm, Eberle et al.의 blocking algorithm, 2023 unrelated-machine 확장 및 2024 가중 처리량 정리, D-over, Moore–Hodgson, 비선점 적대적 파동, ICAPS DPDP, Drexl 트레일러 삽입 검사, 원 장부 감사 및 단일 서버 정답지가 이미 있다. 따라서 본문은 그 설명을 반복하지 않고 **미래 간섭을 포함한 비선점 안전 인증, 정보 공개 후 단계적 재계획, 예측을 신뢰할 조건, 용량의 기회비용, 자원 조합의 상호작용**을 추가한다.

사용자 지정 seed 세 건도 다시 열었다. Chen et al. (2020), Mathematical Programming 183:215–247, https://link.springer.com/article/10.1007/s10107-020-01469-2 ; Eberle, Megow, Schewior (2020), ESA Article 41, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 ; Koren, Shasha (1995), SIAM Journal on Computing 24:318–339, https://epubs.siam.org/doi/10.1137/S0097539792236882 . 마지막 것은 출판사 초록까지 확인했고 최종 전문 접근은 not found. 기존 보고서의 상세 정리는 그대로 참조한다.

프로젝트 전제: 30초/틱, Leipzig 실행 24,780틱, 외부 작지는 release·due·수량·BOM이 고정되며 원 정지·종결 지각·차량·재고 장부가 있다. 출처: 프로젝트 제공 00-PROJECT-BRIEF.md (2026-11-28, 내부 잠정 요약; 공개 URL not found). 이 값들은 문헌의 산업 실측치가 아니다. 기준판의 법규 구현과 실제 단가, 판정 계약을 고정한다. 현재 게임 코드·데이터의 상세 제약 및 수치 계약을 이 작업에서 독립 확인한 것은 아니다.

근거 표시:

| 표시 | 뜻 |
|---|---|
| 확립 | 명시된 모형의 정리, 공개 원문 또는 공식 문서가 직접 지지 |
| 공개 구현/관행 | 해당 공개 구현에서 사용하는 패턴; 산업 전체의 보편 관행이라는 뜻 아님 |
| 한계·논쟁 | 서로 다른 전제/목표, 안전과 효율의 교환, 재현상의 주의 |
| 자체 제안/계산 | 이 보고서가 만든 수식, 사례, 실험 설계 또는 이식 가설 |
| not found | 이번 검색에서 검증 가능한 자료를 확보하지 못함; 존재하지 않는다는 단정은 아님 |

검색: non-preemptive online admission test, arrival curves, schedule abstraction graph, dynamic dispatch waves, order acceptance, matching and pricing, fair same-day delivery, predictive safety filter, adaptive conformal inference, learning-augmented packet scheduling, deadlines and learning (2026). 출판사·학회·저자 공개 원문/초록과 공식 GitHub 문서를 열었다. RTNS 저자 PDF는 전문 텍스트와 알고리즘을 열었지만 페이지 이미지 조회는 cache miss였으므로 그림의 시각 판독은 하지 않았다. 일부 INFORMS 및 Elsevier 자료는 초록/메타데이터 또는 검색에서 제공된 원문 발췌까지만 확인했다. 이를 전문 검증으로 가장하지 않는다. 2026 ICML은 공식 초록/서지 및 저자 arXiv 초록을 대조했고 전문 HTML은 접근 실패했다. 출판 연도와 공개 연도를 구별한다.

## 2. 새 근거 지도: 문제는 하나, 보장 종류는 다르다

| 분야·대표 연구 | 실제로 해결하는 문제 | TAKT에 이식할 수 있는 것 | 그대로 이식하면 틀리는 것 |
|---|---|---|---|
| 임베디드/엣지 서버: Samimi et al. RTNS 2024 | 고정 우선순위 비선점 멀티코어의 응답시간 안전 검사 | 가용 시각 범위, 이미 실행 중인 작업과 예상 신규 간섭, 승인 전 검사 | 동질 코어와 독립 처리시간 가정, 수락률/마이크로초 성능 외삽 |
| 실시간 DAG: Ranjha et al. Real-Time Systems 2023 | 제한적 선점과 선후관계의 응답시간 분석 | 안전한 이벤트 경계, 부분 순서 축소 | 단순 동일 종료 시간으로 트럭 위치·화물 상태를 합치기 |
| 당일 배송: Lan et al., Baty et al. Transportation Science 2024 | 불확실한 요청 하에서 출발/유보/경로 선택 | 확률 시나리오, must-go, 학습+실행 가능 최적화 | 무제한 차량의 전량 정시 전제, 거리 최소화를 기존 비용으로 대체 |
| 네트워크: Liang et al. 2023/2024; Genalti et al. ICML 2026 | 유효기간 있는 단위 패킷의 가중 처리량, 예측 오류 또는 부분 피드백 | 예측 신뢰도 감시, 기준 정책, 보장과 경험 성능 분리 | 패킷 폐기 및 한 틱 고정 작업, arbitrary-weight 정리의 차량 외삽 |
| 제어: Wabersich & Zeilinger 2021/2023 | 연속 비선형 시스템의 제약 보존 및 복구 | 실제 실행 앞의 안전 필터, 재계획 시 약정 연속성 | 연속 제어의 terminal set 정리를 이산 경로에 자동 적용 |
| 통계: Gibbs & Candès 2021/2024 | 시간에 따라 분포가 변하는 온라인 예측 집합 | ETA 잔차 버퍼 보정, calibration 감시 | 전체 평균 coverage를 개별 작지 정시 보장으로 해석 |
| 시장·서비스: Feng et al. 2023/2024; Chen et al. 2023 | 2단계 매칭·가격, 지역별 서비스 형평성 | 한정된 자원의 기회비용, 구제율 분포 | 외부 주문 취소, 가격으로 외부 수요 바꾸기, 서비스율 분모 축소 |

행별 출처: https://doi.org/10.1145/3696355.3696359 ; https://link.springer.com/article/10.1007/s11241-023-09398-x ; https://doi.org/10.1287/trsc.2023.0111 ; https://doi.org/10.1287/trsc.2023.0107 ; https://arxiv.org/html/2305.07164 ; https://arxiv.org/abs/2606.00835 ; https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1109/TAC.2022.3175628 ; https://arxiv.org/abs/2106.00170 ; https://www.jmlr.org/papers/v25/22-1218.html ; https://doi.org/10.1287/OPRE.2022.2398 ; https://doi.org/10.1016/j.ejor.2022.12.009 . 오른쪽 두 열은 자체 전이 판정이다.

## 3. 실시간 시스템 — 비선점 자원에서 안전한 수락의 의미

### 3.1 RTNS 2024: 도착 곡선과 현재 상태를 같이 사용

Nasim Samimi, Mitra Nasri, Twan Basten, Marc Geilen, Online Admission Test for Real-Time Tasks with Arrival Curves for Server Platforms, RTNS 2024, pp.266–277(대학 서지의 출판일 2025-01-03, 논문은 2024 학회).
https://doi.org/10.1145/3696355.3696359
https://tbasten.estue.nl/papers/ServerAdmissionTest_RTNS2024.pdf
https://research.tue.nl/en/publications/online-admission-test-for-real-time-tasks-with-arrival-curves-for/

[확립] 대상은 동질 멀티코어, 비선점 global fixed-priority 정책이다. 현재 대기열과 코어 가용 시각 구간에 미래 고우선순위 작업의 가능한 도착 구간을 추가하여 최악 응답시간 상계를 얻는다. 모든 미래 고우선순위 후보가 승인될 수 있다고 가정하는 보수적 모델로, 이미 거절될 후보를 사전에 확정하지 않는다. 원문 §3.4–3.6, Algorithm 1–2.

작업 종류 i의 도착 곡선 \(\alpha_i^-(u),\alpha_i^+(u)\) (요청 수; u는 시간 길이)는 길이 u인 임의 구간의 도착 횟수를 제한한다. 이 보고서의 반열린 시간창 표기:

$$
\alpha_i^-(b-a)\le N_i([a,b))\le \alpha_i^+(b-a).
$$

경계 포함 규칙은 구현에서 일관되게 고정한다. 논문의 식 (1)은 j개 연속 요청 중 첫 요청과 마지막 요청 사이 시간의 하·상한을 도착 곡선으로 변환한다.

$$
\lambda_i^{min}(j)=\inf\{u\ge0:\alpha_i^+(u)\ge j\},\qquad
\lambda_i^{max}(j)=\inf\{u\ge0:\alpha_i^-(u)\ge j-1\}.
$$

상한 도착 곡선, 관측 이력, 가용성 구간을 이용해 미래 간섭 후보의 release 구간을 생성하고 SAG(schedule abstraction graph)에 입력한다. \(r_j\)는 release 절대시각, \(d_j\)는 절대 납기, \(W_j\)는 release부터 종결까지 최악 응답시간의 안전한 상계(시간). 승인 조건을 동일 단위로 나타내면 \(W_j\le d_j-r_j\)이다. 이 조건은 해당 연구의 모델 내 보장이다. 출처: 위 PDF §3.5–3.6.

[논문 실험] 저자들은 20종 작업, 4 또는 8코어 실험에서 요청의 95% 초과를 승인했다고 보고하고, 일반적으로 실행시간이 6μs 미만이라고 보고한다. 분모는 개별 trace의 모든 작업 도착 수; 이것은 정시 최대 처리량의 경쟁비가 아니다. 실험 장비는 i7-9750H 2.6 GHz, RAM 16GB로 제시된다. 해당 자료의 전체 합격률을 TAKT의 30초 틱과 동일시하지 않는다. 참조: 원문 abstract, §4, metrics 및 machine. 저자 공개 구현 중 동일 RTNS Algorithm 1–2 전체를 바로 실행하는 독립 패키지는 not found; 기본 SAG 프레임워크 주소는 원문 참고문헌 [1] https://github.com/SAG-org .

### 3.2 TAKT에 적합한 변형: 상계와 하계는 서로 다른 질문에 답한다 [자체 도출]

외부 작지 e의 release \(r_e\), 원 deadline \(d_e\), 수량 \(q_e\), 실제 완료 \(C_e\)와 내부 운송 j의 준비/공개시각 \(r_j\), 내부 예약 목표 \(d_j^{int}\)를 분리한다. 외부 주문의 존재, 납기, 수량은 불변이다. 현재 \(t\)에서 공개된 정보 \(\mathcal I_t\), 물리 상태 \(x_t\), 합법적인 후보 경로 집합을 정의한다.

잔여 단계 a의 시간은 적재·이동·도크·하역·휴식·하류 공정을 포함한다. 병렬 활동은 합하지 않고 실제 선후관계 DAG를 따른다. \(L_e(t)\)를 검증된 낙관적 임계 경로 하한(틱), \(\widehat R_e(t,\pi)\)를 계획 \(\pi\)에서 예측한 잔여시간, \(U_e(t,\pi,\Omega)\)를 지정 불확실성 집합 \(\Omega\)에서 그 정책을 실행할 때의 잔여시간 상계로 둔다.

$$
s_e^{LB}=d_e-t-L_e(t),\quad
s_e^{plan}=d_e-t-\widehat R_e(t,\pi),\quad
s_e^{safe}=d_e-t-U_e(t,\pi,\Omega).
$$

하한/상계가 성립한다면 \(L_e\le R_e\le U_e\). 따라서:

| 관측 | 판정 | 행동 |
|---|---|---|
| \(s_e^{LB}<0\) | 모델상 원 납기 불가능 | 지각 최소화 운송 및 생산에 유지; 다른 작지와 공유하는 운송은 별도 검사 |
| \(s_e^{LB}\ge0\), 실행 증인 없음 | 미확정, 공동 자원 충돌 가능 | exact/삽입/상태 탐색, 시간 초과는 unknown |
| 실행 가능 계획 있고 \(s_e^{plan}\ge0\) | 선언된 기준 시나리오에서 구제 가능 | 조건부 내부 예약 |
| 합법적 인과 정책 있고 \(s_e^{safe}\ge0\) | 지정 \(\Omega\)에 대한 안전 약정 | 외부 due 유지, 예약을 잠금 |
| \(s_e^{safe}<0\)이나 \(s_e^{LB}\ge0\) | 안전 보장을 못 얻음; 불가능 증명 아님 | 긴급 후보 포함해 재탐색, 필요시 위험 표시·명시 유보 |

미래 도착 곡선은 차종/지역/공장/부품의 요청 개수에 대한 상한으로 정의한다. 예를 들어 burst와 이후 유입률 가정 \(N_i([a,b))\le \sigma_i+\eta_i(b-a)\), \(\sigma_i\) 요청 수, \(\eta_i\) 요청/틱. 이는 시연용 후보 모형이다. 실제 TAKT의 유효 \(\sigma_i,\eta_i\)와 확정 최악 도착 곡선은 not found. 통계적 상위 분위수를 물리적 hard bound로 바꾸지 않는다.

고정 우선순위를 적용하는 특수 단일 자원에서 시작 전 차단 \(B_e\)(틱), 대기 중 확정 고우선순위 작업량 \(Q_e\)(틱), 미래 간섭 작업량 \(I_e(w)\)(틱), 자체 점유량 \(p_e\)(틱)를 얻으면 보수적 후보 테스트는

$$
w\ge B_e+Q_e+I_e(w),\qquad t+w+p_e+L_{e,down}\le d_e
$$

이다. \(w\)는 대기 상계 후보, \(L_{e,down}\)은 이 식에서 반드시 하류시간의 안전한 상계로 산정해야 하며 혼동을 피하기 위해 실제 구현 변수명은 \(U_{e,down}\)으로 한다. \(I_e(w)=\sum_i p_i^{max}\alpha_i^+(w)\)라 놓을 수 있는 것은 각 작업의 최대 자원 점유시간과 도착 상계가 독립적으로 유효하며 동시각 도착을 빠뜨리지 않는 제한된 경우뿐이다. 이 식은 RTNS 논문 알고리즘의 복제가 아니라 한 자원에 대한 자체 보수적 workload test다. 반복하여 유한 상계를 찾지 못해도 infeasible이라고 확정하지 않는다. 고정된 단일 자원 우선순위가 없거나 도크·트레일러와 다중 자원 동시 점유가 있으면 별도의 상태 탐색이 필요하다.

### 3.3 2023년 제한 선점 DAG: 어떤 상태를 합쳐도 되는가

Sayra Ranjha, Pourya Gohari, Geoffrey Nelissen, Mitra Nasri (2023), Partial-order reduction in reachability-based response-time analyses of limited-preemptive DAG tasks, Real-Time Systems 59:201–255. https://link.springer.com/article/10.1007/s11241-023-09398-x

[확립] 저자들은 SAG 상태 공간이 release jitter와 실행시간 변화로 커지는 문제를 해결하기 위해 부분 순서 축소를 도입하고, 선행 제약이 있거나 없는 작업을 대상으로 한다. 원문 abstract 및 알고리즘 본문. 독립 동작의 실행 순서를 매번 별도 상태로 볼 필요가 없다는 아이디어를 이식한다.

[자체 제안] x에서 서로 다른 두 하역 사건 a,b의 전이 \(T_a,T_b\)를 합칠 수 있으려면 단지 종료시각이 같다는 사실이 아니라, 둘의 양쪽 순서가 허용되고

$$
T_b(T_a(x))=T_a(T_b(x))
$$

가 미래와 관련된 전체 상태(재고, 화물 위치, 트랙터/트레일러/운전자, 도크, 잠금 예약, 공개 주문, 시간, 누적 원 장부)에서 성립해야 한다. 앞으로의 후보 제약 및 비용도 같아야 한다. 예: 서로 다른 공장 독립 도크의 동시 입고는 축소 후보가 될 수 있지만 같은 도크의 FCFS 순서를 바꾸거나 BOM의 마지막 부품 도착이 생산 시작을 변경하면 일반적으로 축소할 수 없다. 안전한 상태 병합의 TAKT별 증명 및 속도 개선 수치 not found.

공개 도구: https://github.com/gnelissen/np-schedulability-analysis (BSD-3-Clause로 표시; 비선점 단일/글로벌 멀티프로세서 및 precedence). README에 nptest의 --header, -r(작업별 가장 이른/늦은 종결 시각), -l(탐색 시간 제한)과 timeout indicator가 설명되어 있다. 코드와 논문 URL을 확인했으나 빌드/실행은 하지 않았다. 도로 이동·적재 모델을 입력으로 지원한다는 근거 not found. 용도는 **서버 축소 모형의 독립 검증**이며 차량 엔진 대체가 아니다.

## 4. 배송 산업 — 온라인 선택권과 must-go를 구분하는 배차

### 4.1 2022 대회와 2024년 서로 다른 두 방법

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, The EURO Meets NeurIPS 2022 Vehicle Routing Competition, PMLR 220:35–49 (NeurIPS 2022 Competitions Track; PMLR PDF 저작권 표기는 2023), https://proceedings.mlr.press/v220/kool23a.html .

[공개 구현] ORTEC 도로 기반 시간행렬과 시간창 문제의 동적 변형은 1시간마다 새 요청이 공개되고 지금 출발시킬 요청과 다음 시점으로 미룰 요청을 나눈다. 원 대회 목적은 모든 고객 시간창과 차량 용량을 만족하며 주행시간을 줄이는 것, 차량 대수에 실질적인 한도나 목적을 두지 않는다는 조건이다. 200–1000 고객 규모는 대회 문제 설정 범위다. TAKT의 유한 공유 트럭 과부하와 다르다. 공식 문제 설명 https://ortec.github.io/euro-neurips-vrp-2022/ ; 코드 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

- Leon Lan, Jasper M. H. van Doorn, Niels A. Wouda, Arpan Rijal, Sandjai Bhulai (2024), An Iterative Sample Scenario Approach for the Dynamic Dispatch Waves Problem, Transportation Science 58(4):726–740, https://doi.org/10.1287/trsc.2023.0111 ; 저자 arXiv https://arxiv.org/abs/2308.14476 . ICD는 미래 시나리오들을 풀어 현재 요청을 dispatch/postpone/undecided로 구분하고 미결 집합을 줄인다. threshold와 similarity 두 변형을 비교했으며 저자는 threshold 변형이 대회 우승 ML 정책에 근접했다고 보고한다.
- Léo Baty, Kai Jungel, Patrick S. Klein, Axel Parmentier, Maximilian Schiffer (2024), Combinatorial Optimization-Enriched Machine Learning to Solve the Dynamic Vehicle Routing Problem with Time Windows, Transportation Science 58(4):708–725, https://doi.org/10.1287/trsc.2023.0107 . 조합 최적화 층을 학습과 결합한 방법이 해당 대회 동적 문제에서 우승했다고 보고한다.
- OptiML 공식 참가자 README는 미래 요청을 여러 시나리오에서 생성해 정적 경로 문제를 풀고 must-dispatch 요청과 묶이는 빈도를 기준으로 출발/유보하는 방법을 설명한다. https://github.com/N-Wouda/Euro-NeurIPS-2022 .

[한계] 이 연구들이 해당 대회에서 보여 준 상대 성능은 합법적인 모든 주문 정시 서비스가 가능한 문제의 비용 비교다. TAKT의 일부 주문 불가능, 다단계 생산, 유한 차량, 수량 가중 지각비를 포함한 개선률 및 대회 정책의 전체 TAKT 이식 코드는 not found. 두 2024 논문 출판사 초록과 서지/저자 arXiv 초록을 확인했으며 유료 전문에서만 확인 가능한 하이퍼파라미터와 세부 성능값은 추정하지 않는다.

### 4.2 명시적 유보는 정보의 가치를 산다 [자체 도출]

현재까지 공개된 작업만 놓고 다음 의사결정 시각을 \(t+\Delta\)로 둔다. \(\Delta\) 단위는 틱이다. 경로 삽입 또는 작은 exact solver를 통해 정시 완료 가능한 작지 집합을 찾는다. 기존 약정 집합 A와 실제 시작 구간 F는 고정한다.

$$
K_t^\star(A,F)=\max_{\pi\in\mathcal F(x_t;A,F)}
\sum_{e\in E_t} y_e(\pi),\quad
y_e=1[C_e(\pi)\le d_e].
$$

\(E_t\)는 이미 공개되어 미종결인 외부 작지; \(\mathcal F\)는 실제 법규 및 자원·적재·생산 제약을 만족하고 기존 약정을 지키는 계획이다. 미선택 작지도 삭제하지 않는다. 이 목적은 정시 수 상한/정답지이고 기존 장부 최소화 목적과 별개다.

다음 시점까지 특정 운송의 첫 행동을 보류하도록 강제한 최적 정시 수 \(K^\star_t(\text{hold }j,\Delta)\)를 비교한다. 차이

$$
D_j(t,\Delta)=K_t^\star-K^\star_t(\text{hold }j,\Delta)\ge0
$$

는 동일한 결정시점 데이터·불확실성 가정 아래 그 행동을 보류할 때 잃는 최대 정시 수(작지 수)이다. 단지 \(D_j>0\)이라고 j 자체가 유일 must-go라고 하지 않고 대안 운송, 같은 외부 작지에 다른 화물/재고 경로가 있는지 검사한다. \(D_j=0\)이면 동일 수를 유지하는 보류 대안이 적어도 하나 존재하나 비용과 긴급 작지 구성은 다를 수 있다. 여러 j의 D가 각각 0이어도 모두 함께 보류하면 손실이 생길 수 있다. 최적성 미증명인 경우 차이를 단정하지 않는다.

시나리오 \(\omega_k\)를 공개 이력 조건에서 생성하고, 출발 시나리오 빈도

$$
f_j=\frac{1}{M}\sum_{k=1}^M 1[\pi_k\text{가 }j\text{를 현재 출발시킴}]
$$

를 후보 순위로 활용한다. M은 시나리오 수, f는 무차원이다. 현재 정시를 증명할 수 있는 계획이나 robust feasibility를 대체하지 않는다. 특히 **모든 시나리오별로 각각 가능한 계획이 있어도 동일한 현재 행동이 가능한 것은 아니다.** 비예견성 제약은 같은 공개 이력을 공유하는 \(\omega,\omega'\)에 대해 \(a_t(\omega)=a_t(\omega')\)이다. 비교할 때 \(\exists\pi_{\rm causal}\ \forall\omega\)와 \(\forall\omega\ \exists\pi_\omega\)를 구분한다. 후자는 낙관적인 정보가치 상계로만 취급한다. 이 정의/식은 동적 배송 문헌을 참고한 자체 제안이며 원 연구의 알고리즘과 동일하지 않다. 근거: https://doi.org/10.1287/trsc.2023.0111 ; https://github.com/N-Wouda/Euro-NeurIPS-2022 .

### 4.3 경쟁비를 갖는 작은 경제 모델 — 배차에 무엇이 빠지는가

Yiding Feng, Rad Niazadeh, Amin Saberi, Two-Stage Stochastic Matching and Pricing with Applications to Ride Hailing, Operations Research 72(4):1574–1594, online 2023-01-12, 권호 2024, 선행 SODA 2021. https://doi.org/10.1287/OPRE.2022.2398

[확립] 출판사 초록에서 첫 매칭과 미래 확률 수요를 고려하는 vertex-weighted 또는 unweighted 2단계 모형에 대해 최적 오프라인 대비 3/4의 보장을 보고한다. 최적 온라인 대비 비가중 \(1-1/e+1/e^2\approx0.767\), 가중 0.761을 얻는다. 가격·매칭 결합 시장 효율 목적에는 1/2, 별도 수요 효율 목적에는 \(1-1/e\) 보장이다. 비율의 분모가 offline인지 online인지 및 목적이 다르다.

이 보고서의 최대화 비율 표기 \(g=E[V_{\rm alg}]/E[V_{\rm comparator}]\) (무차원)에서 3/4는 역방향 경쟁비 \(\rho=4/3\)에 대응하는 보장이다. 서로 다른 목적의 값과 비교군을 섞지 않는다. 기대값 및 adversary 정의는 원 연구의 것을 따른다. 숫자는 그 모형에서의 보장이지 OTIF 75%나 비용 개선 25%가 아니다. 연결된 트레일러, 시간 연속 점유 및 BOM에는 직접 전이되지 않는다.

[자체 제안] 희소 자원 h의 예약 구간 I에 대한 용량 \(c_{hI}\)(자원·틱)의 기회비용을 정시 처리량 모형의 이산 차분으로 평가할 수 있다.

$$
\lambda_{hI}^{(1)}=K^\star(c+1_{hI})-K^\star(c),\quad
\Delta L_{hI}=L^\star_{\rm orig}(c+1_{hI})-L^\star_{\rm orig}(c).
$$

한 단위의 추가 용량을 가정한 대안 시험이며 \(\lambda\)의 단위는 작지/추가 자원·틱, \(\Delta L\)은 비용 차이이다. 실제 차량 한 대는 여러 구간의 가용량, 비용, 법적 제약을 동시 변경하므로 추가 1틱이 언제나 물리적으로 제공 가능하다고 보지 않는다. \(\lambda\)는 선형 완화의 dual price와 같은 것이 아니다. 트레일러/트랙터 보완성 때문에 개별 차분이 0이어도 공동 효과가 존재한다(§8).

경제적 수락의 추가 예: Dipayan Banerjee (2026), Dynamic delivery request acceptance with strict geographic fairness: a classical yield management approach, Transportation Research Part E 205:104487, https://www.sciencedirect.com/science/article/abs/pii/S1366554525004958 . 출판사 검색 결과의 초록·highlight는 제한된 차량 경로 시간 아래 지역 형평성과 동적 수락/거절, 임계치 정책 및 점근 보장을 제시한다. 전문은 403으로 미확인; 정리의 가정·정확한 보장 상수·코드 not found. 이 자료를 정량 보장의 근거로 쓰지 않는다. 원 외부 수요의 거절 자체를 허용하는 모델은 TAKT의 고정 장부 비교에서 배제한다.

### 4.4 작은 공장의 긴급 작지를 버려 평균을 좋게 만드는 문제

Xinwei Chen, Tong Wang, Barrett W. Thomas, Marlin W. Ulmer (2023), Same-day delivery with fair customer service, European Journal of Operational Research 308(2):738–751, https://doi.org/10.1016/j.ejor.2022.12.009 ; 출판사 초록 https://www.sciencedirect.com/science/article/pii/S0377221722009365 . 지역별 서비스율 중 최솟값과 전체 효율을 함께 다루는 다목적 MDP와 DQN을 제안한다. 초록에서 저자들은 효율 손실을 작게 유지하면서 형평성을 개선하는 실험을 보고한다. 세부 수치/재현 파일 독립 확인 not found.

[자체 제안] 지역이 아니라 공장·긴급도·품목군 g별 고정 외부 납기 코호트를 \(E_g\)로 정하고

$$
O_g=\frac{\sum_{e\in E_g}1[C_e\le d_e]}{|E_g|},\qquad
O_{\min}=\min_{g:|E_g|>0}O_g .
$$

분모가 0인 군은 NA이다. 원 OTIF에 더하는 보조 진단이지 공장 간 균등 배분을 새로운 목표로 강제하지 않는다. 소량 코호트의 변동을 보고하며, 모든 군의 부하가 구조적으로 다르면 동일 비율이 적절한지 별도 계약이 필요하다. 긴급군 정의는 실험 전에 고정한다. 특정 공장의 효율이나 형평성을 개선한다는 이유로 외부 주문을 버리지 않는다.

## 5. 제어공학과 통계 — 안전한 다음 행동과 예측 신뢰도

### 5.1 predictive safety filter: 예측 또는 우선순위와 실제 승인 분리

Kim Peter Wabersich, Melanie N. Zeilinger (2021), A predictive safety filter for learning-based control of constrained nonlinear dynamical systems, Automatica 129:109597, https://doi.org/10.1016/j.automatica.2021.109597 ; 대학 공식 서지/초록 https://www.research-collection.ethz.ch/items/ae69815f-47ee-496a-bd6f-19a849e7e26d . 동일 저자 (2023), Predictive control barrier functions: Enhanced safety mechanisms for learning-based control, IEEE Transactions on Automatic Control 68(5):2638–2651, https://doi.org/10.1109/TAC.2022.3175628 ; 저자 원고 https://arxiv.org/abs/2105.10241 .

[확립] 2021 연구는 학습 제안 제어입력을 받아 현재 상태에서 제약 위반 가능성을 검사하고 필요시 수정하는 모델 예측 기반 필터를 제안한다. 2023 연구는 모델 오차가 원 안전 필터를 무력화할 수 있다는 문제에 대응하여 복구용 soft-constrained 예측 문제와 terminal barrier를 다룬다. 조건부 보장과 복구는 다르다. 이 연구들은 연속 상태·입력 동역학이며 물류의 미종결 작지나 외부 주문을 처리하지 않는다.

[자체 제안] 배차 점수 정책에서 제안한 행동 \(a^{prop}_t\)와 실제 허용된 행동 \(a_t\)를 분리한다. 사건 기반 전이 \(x_{k+1}=F(x_k,a_k,\omega_k)\), 물리 허용 상태 \(X_{\rm hard}\), 기약정 집합 \(A_t\), 실행 가능한 후행 계획 집합 \(\mathcal V(A_t)\)를 정의한다.

$$
a_t=\arg\min_{a\in\mathcal A_t}D(a,a_t^{prop})
$$

subject to

$$
\exists\pi_{\rm tail}\text{ causal}:\ 
\forall\omega\in\Omega_t,\ x_k\in X_{\rm hard},\ 
C_e\le d_e\ (e\in A_t),\
x_{t+N}\in\mathcal V(A_t).
$$

N은 계획 길이(틱 또는 명시한 사건 수); D는 후보 변경량(예: 새 배차 변경 건수, 단위 명시)이며 실제 우선순위/비용과 구별한다. 이 식에서 기약정 작업의 미래 완료 조건은 실제 차량, 재고, 도크, 법규 상태 및 비선점 구간을 포함한 tail 증인에 근거해야 한다.

실행 증인을 이전에 저장해 두면 알려진 확정 모델에서 실제 상태 전이 후 tail을 다시 확인할 수 있다. 하지만 도크 고장, 예상 밖 release, 교통 변화가 \(\Omega_t\)를 벗어나면 약정 유지의 재귀적 실행 가능성이 보장되지 않는다. 이 경우 실패 기록을 남기고 recovery를 진행한다. 절대 완화 금지: 중량·적재 호환·픽업 선후·운전자 규칙·외부 주문 보존. 완화 가능한 것은 내부 희망 출발시각이나 신규 정시 약정의 제안뿐이다. 기약정이 이미 불가능해진 경우 원 납기는 유지하고 위반을 명시한다. 공개 TAKT 안전 필터 구현 및 전체 판 재귀 실행 가능성 정리: not found.

### 5.2 통계적 slack과 물리적 slack 구분

Isaac Gibbs, Emmanuel Candès (2021), Adaptive Conformal Inference Under Distribution Shift, NeurIPS 34, https://arxiv.org/abs/2106.00170 ; Isaac Gibbs, Emmanuel J. Candès (2024), Conformal Inference for Online Prediction with Arbitrary Distribution Shifts, JMLR 25(162):1–36, https://www.jmlr.org/papers/v25/22-1218.html ; 저자 코드 https://github.com/isgibbs/DtACI .

[확립] ACI는 변화하는 데이터 생성 분포에서 장기 coverage 빈도를 조절하며, 2024년 방법은 학습률을 적응시켜 선언된 폭의 국소 구간에서도 작은 regret을 갖도록 확장한다. JMLR 공식 초록과 코드 링크. 금융 변동 및 감염 건수 연구에서 시험했다는 저자 보고는 제조 물류 정확성 검증이 아니다.

[자체 적용] 실제 완료 잔여시간 \(R_i\)(틱), 결정시 예측 \(\hat R_i\)(틱)에 대해 사후 오차 \(u_i=R_i-\hat R_i\)(틱)를 기록한다. 보정 데이터에서 상측 분위수 \(b_t=Q_{1-\alpha_t}(u_i)\) (틱)를 얻는다. 음수 버퍼를 원하지 않으면 \(\max(0,b_t)\)로 제한하는 별도 구현을 명시한다. 위험 슬랙은

$$
s_e^{risk}=d_e-t-\hat R_e-b_t.
$$

목표 미포함 빈도 \(\alpha\in(0,1)\), 학습률 \(\gamma>0\), 관측 \(\mathrm{err}_i=1[u_i>b_i]\)를 두고 ACI형 갱신

$$
\alpha_{i+1}=\alpha_i+\gamma(\alpha-\mathrm{err}_i).
$$

미포함이면 \(\alpha_i\)가 감소하여 보정 구간이 넓어지는 방향이다. 원 ACI의 경계 관례를 구현에 반영하거나 별도 clipping을 사용할 경우 보장을 재검토한다. 단위 없음. 여기서는 한쪽 ETA 상계에 적용하는 자체 변형이다. 이벤트별 예측 발행 시각과 실제 관측 시각이 달라 delayed feedback을 처리해야 한다. 아직 미종결인 예측의 관측을 조용히 제외해서는 안 된다.

보정 실측 지표:

$$
\widehat{\mathrm{Cov}}_g=1-\frac{\sum_{i\in G_g}\mathrm{err}_i}{|G_g|},\quad
\bar b_g=\frac{1}{|G_g|}\sum_{i\in G_g}b_i.
$$

분모는 사전에 고정한 예측 발행 코호트 중 결과가 관측된 예측 수이며 미관측·우측 검열 수를 반드시 별도 보고한다. 같은 작지에 반복 ETA를 발행하면 최초 약정 시점 지표와 모든 재예측 지표를 분리한다. group g를 도크/혼잡/차종/잔여 공정으로 나눠 calibration을 확인한다. 여러 작지의 동시 약정은 각각 95%의 경험적 coverage라 해도 전체 95% 동시 성공이 아니다. 개별 사건 확률의 엄밀한 상한이 있을 때에만 union bound \(P(\text{any miss})\le \sum_e P(\text{miss}_e)\)를 적용할 수 있다. 장기 평균 coverage를 그 상한으로 넣어 개별/동시 약정을 인증하지 않는다. 근거 모델: 위 두 통계 원문, 식과 적용은 자체 제안. TAKT의 ETA 보정 데이터, 적정 \(\alpha,\gamma\), 조건부·동시 정시율: not found.

## 6. 네트워크와 온라인 알고리즘 — 경쟁비, 강건성, 약정 시점

### 6.1 2023/2024 예측 기반 패킷 스케줄링

Ya-Chun Liang, Clifford Stein, Hao-Ting Wei, Learning-Augmented Online Packet Scheduling with Deadlines, arXiv:2305.07164 (2023, v2 2024-02-22; 심사 출판 venue는 이번 검색에서 not found). https://arxiv.org/html/2305.07164 .

[확립, 원고 모델] 단위 시간에 패킷 하나를 전송하고 유효기간 내 처리한 가중치 합을 최대화한다. LAP는 예측 스케줄과 온라인 기준 알고리즘을 모두 갖고, 실제 공개 작업에 대한 local test로 두 방법 사이를 여러 번 전환한다. §3 Algorithm 2, §4 Proposition 4.1: 완전한 예측에서 항상 최적(1-consistent)인 결정적 알고리즘은 오예측에서 경쟁비 2보다 좋을 수 없다. §5.1: 매 틱 최대 가중 패킷을 선택하는 Greedy의 경쟁비 2, agreeable deadline(나중에 도착하는 작업이 더 이른 납기를 갖지 않음)에서 Modified Greedy의 1.618 보장을 비교한다. 원고의 일반 LAP 상한 수식은 HTML 수식 추출이 일부 손실되어 수치 전체 독립 확인 not found. 추측으로 복원하지 않는다.

원문 §5는 uniform 및 power-law 인공 도착, 가중치/마감 예측 오류, SNAP College Message/Brightkite를 사용한다. 실제 실험 원본의 생성 seed 및 저자 전용 실행 저장소 not found. 재사용 가능한 것은 학습 결과를 신뢰할지 판단하는 **국소 성능 검사와 가역적인 전환**이다. 전송되지 않은 패킷을 폐기하는 모델은 물류에서 금지하고, 이미 출발한 트럭을 알고리즘 전환을 이유로 임의 선점하지 않는다.

### 6.2 2026 ICML: 가치가 사후에야 관측될 때

Gianmarco Genalti, Achraf Azize, Vianney Perchet (2026), Online Packet Scheduling with Deadlines and Learning, ICML 2026, PMLR 306:34496–34523. 공식 서지/초록 https://proceedings.mlr.press/v306/genalti26a.html ; 저자 arXiv https://arxiv.org/abs/2606.00835 .

[확립, 초록에서 확인한 정리 수준] 패킷의 가중치는 처리 이후에 관측되며 확률적 미지 가중치와 부분 피드백을 가정한다. sleeping bandits와 연결하여 종류 K, 시간 T에 대해 \(\widetilde O(\sqrt{KT})\)의 alpha-regret 상한을 제시한다. 마감이 도착 이후 최대 한 clock cycle 떨어진 2-bounded deadline, 유한 \(K\ge2\) 종류에 대한 결정적 알고리즘의 개선된 경쟁비 \(\theta_K\in[\sqrt2,\phi)\), \(\phi=(1+\sqrt5)/2\)를 보고한다. theta의 정확한 K별 수식/증명, 저자 코드와 데이터: not found(전문 HTML 미접근). alpha-regret의 정확한 논문 기호는 전문 확인 불가이므로 이 보고서의 평가식과 동일하다고 주장하지 않는다.

[전이] 운송의 실질 가치는 BOM/정지·지각 후행 효과 때문에 사전 추정과 실제 결과가 다를 수 있다. 따라서 추정 순위는 학습할 수 있다. 그러나 TAKT는 패킷처럼 한 cycle에 완료하지 않고, 한 작지를 위한 운송이 다른 작지와 비용을 공유하며 미서비스의 미래 손실이 남는다. 별도 성능 비교 지표로 \(\operatorname{Reg}_{\rho}(T)=V^\star(T)/\rho-E[V_{\pi}(T)]\)를 정의할 수 있다(\(\rho\ge1\), V는 동일하게 정의한 누적 정시 가중치, 단위 가치). 이는 일반적인 자체 진단 표기일 뿐 2026 논문 alpha 정의를 복원한 식이 아니다. 실제 원 장부의 동태적 regret 보장 not found.

### 6.3 시점별 경쟁비를 같은 방향으로 정리

최대화의 보고서 표기: \(\rho\ge1\), \(ALG\ge OPT/\rho\); 무작위인 경우 논문이 선언한 기대값/적대자 기준을 사용한다. 유한 성능 보장은 이론 모형에만 해당한다.

| 연구·시점 | 제한된 모형 | 보장 또는 불가능성 | TAKT 전이 |
|---|---|---|---|
| Chen et al. 2020, 즉시 도착 약정 | 선점 단일 서버, 비가중, 상대 slack \(\varepsilon>0\) | 임의 유한 경쟁비 없음, 무작위까지 | 신규 작지 공개 즉시 정시 보증 금지 |
| Chen et al. 2020, 실행 시작 약정 | 같은 모형 | \(O(1/\varepsilon^2)\) | 상한의 존재만 참고 |
| Eberle et al. ESA 2020, 실행 시작 또는 무약정 | 선점 다중 동일 서버, 비가중 | \(\Theta(1/\varepsilon)\) | 선점 전제 필요 |
| Eberle et al. ESA 2020, 늦어도 잔여 상대 여유 \(\delta\) 시점 약정 | \(0<\delta<\varepsilon\) | \(O(1/(\varepsilon-\delta))\) | 내부 예약의 검토 기한 구조만 |
| Chen et al. 2020, \(\delta\)-약정 및 임의 가중치 | \(0<\delta\le\varepsilon<1+\delta\), 결정적 | 임의 유한 경쟁비 없음 | 작지 수량/비용을 넣으면 무조건 보장한다고 하지 않음 |
| Feng et al. 2023/2024, 2단계 확률 매칭 | vertex-weighted 또는 unweighted, 즉시 첫 매칭 후 두 번째 단계 | 최적 offline 대비 \(\rho=4/3\) | 분포와 독립 매칭 조건 없이 전이 금지 |
| Liang et al. 2024, prediction consistency | 단위 패킷, 결정적, 1-consistent | 최악 경쟁비 \(\rho\ge2\) | 완전한 예측 의존의 위험 |
| Genalti et al. 2026, partial feedback | 유한 타입·2-bounded deadline·확률 가중치 | \(\rho=\theta_K\in[\sqrt2,\phi)\)라는 초록 결과 | 학습 지표와 납기 안전 인증 분리 |

출처: seed Chen https://link.springer.com/article/10.1007/s10107-020-01469-2 ; seed Eberle https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 ; https://doi.org/10.1287/OPRE.2022.2398 ; https://arxiv.org/html/2305.07164 ; https://proceedings.mlr.press/v306/genalti26a.html . 첫 다섯 행은 기존 보고서와 전제를 연결하는 최소 재인용이며 세부 증명은 기존 원문에 있다. D-over의 과부하 보장은 SIAM 초록에서 정시 시에만 가치를 획득하는 단일 프로세서 문제라는 점을 확인했다. https://epubs.siam.org/doi/10.1137/S0097539792236882 . 2021–2026년에 TAKT의 비선점·다자원·지각 비용까지 포함하여 경쟁비를 보장한 결과는 not found.

[자체 파생] 약정 시각을 \(c_e\), 첫 비가역 행동 시작을 \(a_e\)라 할 때, 실행 시작에서 약정하거나 사전에 예약하는 정책은 새 미래 정보에 대한 옵션을 상실한다. 논문의 \(\delta\)는 작업 처리시간에 대한 상대 slack 기준이므로 \(c_j\le d_j-(1+\delta)p_j\)로 요약할 수 있지만, 단일 p가 없는 우리 경로에서는 \(p_j\)를 전체 점유시간과 하류 리드타임 중 어느 것으로 쓰는지 먼저 선언해야 한다. 모든 작업에 \(\varepsilon\) 하한이 있다고 가정하지 않는다.

## 7. 이웃 분야에서 얻은 통합 정책 [제안]

### 7.1 정류장 이벤트와 자원 예약을 연결한다

트랙터 v, 트레일러 z, 운전자 h, 화물 f는 독립 id와 물리 상태를 가진다. 내부 예약은 이들 실제 조합에 대한 시간구간 예약이다. 정류장 k에서 도착 A_k, 서비스 시작 B_k, 종료 F_k, 서비스 시간 u_k, 다음 이동 시간 T, 도크 가용 시각 D_k(모두 틱):

$$
B_k\ge\max(A_k,D_k,l_k),\quad F_k=B_k+u_k,\quad
A_{k+1}\ge F_k+T_{k,k+1}.
$$

시간창 [l_k,h_k]가 서비스 시작 기준이면 \(B_k\le h_k\), 종료 기준이면 \(F_k\le h_k\). 트레일러 z의 각 적재 차원 m(kg, m³, 팔레트 등)은

$$
Q^+_{zmk}=Q^-_{zmk}+P_{zmk}-D_{zmk}^{load},\quad
0\le Q^+_{zmk}\le K_{zm}.
$$

\(P,D^{load},K\)는 해당 차원의 픽업/하역량/용량. 이 식만으로 형상·축하중·LIFO가 검증되는 것은 아니다. 실제 적재 검사 및 차량 호환성, 트랙터·트레일러·운전자·도크의 시간 예약 충돌, 재고 및 인계, 픽업 선후와 현행 법규를 검증한다. 근거(기존 문헌의 제한된 참조): https://link.springer.com/article/10.1007/s10100-020-00690-w ; https://developers.google.com/optimization/routing/pickup_delivery ; EU 관련 공식 법령 https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 . 비EU 판의 별도 법규 독립 적합성은 not found.

[이웃 분야의 변경점] 정류장 서비스가 실제 종료될 때 이전 실행 증인의 가용성 구간·미래 간섭을 갱신하고, 이미 시작한 비선점 구간은 고정한다. 동적 배차의 예정된 epoch뿐 아니라 dock 완료, 운전자 교대, 트레일러 접속, 화물 입출고 같은 실제 사건을 재검사 trigger로 둔다. 허용 상태에 없는 행동은 안전 필터가 차단한다. 이는 RTNS 검사와 predictive filter의 구조적 이식이다. https://doi.org/10.1145/3696355.3696359 ; https://doi.org/10.1016/j.automatica.2021.109597 .

### 7.2 네 단계 테스트의 실행 순서

~~~text
on_event(t, actual_state, released_external_and_internal):
  assert original external demand IDs, quantities, due dates unchanged
  preserve completed actions and locked nonpreemptive intervals
  update tractOR/trailer/driver/cargo/dock/inventory independently
  compute true lower bounds for each external work order
  mark individually impossible only when a valid lower-bound proof exists
  build current-information feasible plans with explicit resource reservations
  protect outstanding commitments; check affected orders as well as new request
  compute optional hold-next-epoch alternatives and urgent forced-inclusion checks
  rank alternatives using scenario scores or learned estimates
  safety-filter every proposed first action; maintain a feasible tail if available
  if unknown: retain obligations and use a verified legal fallback, not deletion
  if previous commitment fails: record violation; replan recovery without changing due
  re-evaluate deferred transports on each relevant event and bounded time guard
  charge all actual line-stop, closure tardiness, and physical costs under original rules
~~~

공개 정보만 이용한다. 불가능성 판정, 안전 약정, 현재 정시 가능성, 탐색 실패를 서로 다른 상태 코드로 저장한다. 안전 필터의 threshold, 대기 시간, 통계 버퍼, 미래 시나리오 개수, 군별 기준은 추정하고 사전 등록할 대상으로 남긴다. 현장 최적 수치 not found.

## 8. 신규 검증 정답지 — 동적 공개, 트랙터·트레일러 상호작용, 원 장부

[자체 설계 및 실제 계산] 기존 보고서의 단일 서버 사례와 달리 두 종류의 전용 트레일러와 트랙터를 분리하고, 내부 운송 완료와 외부 생산 완료의 시간을 함께 정의했다. 아래 입력은 새로 생성했으며 외부 원자료 URL not found. 연구 배경은 RTNS의 비선점 자원 및 ICD의 제한 대기 구조 https://doi.org/10.1145/3696355.3696359 ; https://doi.org/10.1287/trsc.2023.0111 이다. 이 논문들이 아래 수치 결과를 보고한 것이 아니다.

### 8.1 입력과 물리 제약

한 허브에 트랙터 2대, 특수 S 트레일러 1대, 일반 G 트레일러 1대. 트랙터 어느 쪽이든 S/G를 견인할 수 있다. 화물은 전용 타입 트레일러 한 대의 용량 전부를 사용하는 1 load이며, 서로 다른 목적지 전용이다. 적재 혼합/중간 교체/환적은 이 fixture에서는 금지한다. 적재량 단위는 load이며 실차 kg/축하중 한도로 해석하지 않는다. 전 트랙터·트레일러는 허브에서 비어 있고 운전자들은 합법적으로 운행 가능하다. 도크·생산 자원은 서로 독립인 공장에 한정한다. 실제 법규 위반이 없는 짧은 시연이며 현행 엔진의 법규 검사는 그대로 적용해야 한다.

각 여행의 총 자원 점유 p는 픽업 1틱 + 주행 (p−3)틱 + 하역 1틱 + 허브 복귀 1틱. 단순화를 위해 복귀 시간은 1틱으로 주어지는 방향별 가상 이동행렬이다. 외부 생산은 하역 종료 즉시 1틱 소요되고, 빈 복귀와 병렬이다. 따라서 출발 시각 s에서 하역 완료 \(s+p-1\), 작지 종결 \(C=s+p\), 차량·트레일러 재가용 \(s+p\)이다. 전용 타입의 차량 예약은 [s,s+p) 전체에 걸친다. 실제 네트워크의 물리 이동행렬이 아니라 자체 정확 검증용 시간 입력이다. 모든 시간은 30초/틱.

| 외부 작지 / 대응 내부 운송 | release r | p(자원·틱) | 원 납기 d | 필요 trailer | 최초 상대 여유와 특성 |
|---|---:|---:|---:|---|---|
| A | 0 | 12 | 18 | S | slack=6, 긴 작업 |
| B | 0 | 8 | 8 | G | slack=0 |
| C | 0 | 4 | 12 | G | slack=8 |
| U | 2 | 4 | 6 | S | slack=0, 늦게 공개 |
| V | 6 | 4 | 10 | S | slack=0, 늦게 공개 |

r 전에 해당 작업을 정책에 노출하지 않는다. A의 미래 긴급 작업 정보 없이 선택하는 정책이어야 한다. H=18은 절단 관찰, H=24는 후행 처리까지 충분히 포함한 보조 실행. 외부 E={A,B,C,U,V}, 두 H에서 모두 분모 5.

### 8.2 최대 정시 수의 상·하한 및 증설 검증

전용 S의 정시 요구 A,U,V를 모두 처리하려면 [0,18) 구간에서 총 20틱(12+4+4)이 필요하여 불가능하다. 따라서 K*≤4. B:[0,8), C:[8,12), U:[2,6), V:[6,10)이라는 합법적인 증인이 존재해 K*=4. 이후 A:[10,22)는 늦지만 실제 운송을 완료한다. 다른 최대 집합은 B,C,U,A이며 U:[2,6), A:[6,18)로 V를 대신 늦게 처리할 수 있다. 모든 단일 긴급 작업을 강제로 정시에 넣어도 최대 집합 크기가 유지되는지 별도 테스트한다.

| m 트랙터 | S 수 | G 수 | 정확 K* | 해석 |
|---:|---:|---:|---:|---|
| 2 | 1 | 1 | 4 | 기준 |
| 3 | 1 | 1 | 4 | 트랙터만 늘려도 S가 병목 |
| 2 | 2 | 1 | 4 | S만 늘려도 공동 트랙터가 병목 |
| 3 | 2 | 1 | 5 | 두 자원 동시 증설: A와 B는 t=0 시작, U와 V를 추가 S에서 처리 |

m=2,S=2에서도 5가 불가능함을 독립 증명할 수 있다. B는 [0,8), U는 [2,6), V는 [6,10)에 반드시 점유된다. [2,8) 동안 두 트랙터가 완전히 점유되므로 A의 연속 12틱을 시작할 수 있는 길이 12의 구간이 [0,18) 안에 없다. 마지막 행은 표의 실행 증인으로 가능하다. 상호작용 \(K_{3,2}-K_{3,1}-K_{2,2}+K_{2,1}=5-4-4+4=1\) 작지. 단일 자원 평균 가치만으로는 포착되지 않는 상호작용이다. 실제 증설 비용은 이 수치에 없으므로 증설 채택 효과라고 하지 않는다.

화물 기여만 분리하는 추가 fixture(논리 계산, 본 오라클 코드의 일반화 범위 밖): G가 동일 용량·운행시간으로 U,V 중 하나만 호환할 수 있다고 선언하는 별도 물리 대안은 G의 [0,12) 예약 때문에 반드시 개선되지 않는다. 적재 호환성을 바꾸거나 물량을 감축하는 대안은 배차 정책 개선 팔에서 제외한다. 실제 kg·형상·차축별 적재 데이터를 사용한 수치 검증은 not found.

### 8.3 온라인 비교 규칙

- E(EDF): 준비된 작업 중 원 d 오름차순. 지금 사용 가능한 트랙터/호환 트레일러가 있으면 즉시 출발, 아니면 큐에 유지. 이미 늦어도 원 외부 의무이므로 결국 처리한다.
- L(LSF): 준비된 작업 중 \(d-t-p\) 오름차순; E와 동일하게 물리적으로 가능할 때 출발. 부호 음수 작업을 삭제하지 않는다.
- W(명시적 유보): 이 사례를 위해 A와 같은 특수 트레일러의 긴(p=12) 유연 작업은 공개 후 처음 2틱 동안만 출발 후보에서 제외. 이후에는 E와 같은 우선순위, 실제 비선점 상태를 유지한다. t=2 U와 t=6 V가 공개될 때 자원 재검사를 한다. 미래 도착을 읽지 않는다. 2틱은 자체 fixture용 가정이지 현장 보정값이 아니다.
- X(나쁜 대조): A를 영구 미서비스로 둔다. 외부 ID와 분모는 일부러 그대로 유지해 비용 회피를 검사한다. 채택 불가.

E,L은 t=0에 B와 A를 배차하고, G에서 C가 t=8 출발한다. S는 A가 t=12에 끝나기 전까지 U,V가 접근할 수 없고, 이후 U,V를 늦게 처리한다. W는 B를 즉시 배차, A는 유보, U가 t=2에 S를 점유하고 V가 t=6에 이어 점유하며 A를 t=10에 시작한다. 이후 모든 작업을 완료한다.

| 정책 | A 종결 | B | C | U | V | 정시 |
|---|---:|---:|---:|---:|---:|---:|
| E/L | 12 | 8 | 12 | 16 | 20 | 3/5 |
| W | 22 | 8 | 12 | 6 | 10 | 4/5 |
| X | ∞ | 8 | 12 | 6 | 10 | 4/5, A 미서비스 |

W는 이 사례에서 오라클에 도달했으나 미래에 U,V가 없으면 유보가 비용만 증가한다. 이 예에서 A도 다른 최대 정시 집합에 들어갈 수 있으므로 W가 A를 늦췄다는 사실 자체만으로 false-negative는 아니다. 동시에 U,V 모두를 정시 처리하고 A까지 정시는 불가능하다는 증명과 실제 후행 처리 여부가 중요하다.

### 8.4 원 비용 식, 미종결과 가중 지각 민감도

프로젝트 원 장부의 구조를 축소하여, 외부 작지 한 건마다 독립 공장 라인이 release부터 자재 하역 완료 전까지 실제 정지하며 1틱 생산 동안은 정지가 아니라고 가정한다. 정지 단가 1 cost/tick, 수량 1, 지각 단가 1 cost/(unit·tick), 트랙터+트레일러 활동비 1 cost/활동 tick, 다른 항의 차이는 0인 자체 가정이다. 실제 TAKT 원 단가와 정지·임금 규칙은 바꾸지 말고 실제 판에서 별도 실행해야 한다. 출처: 내부 프로젝트 제공 원 장부 00-PROJECT-BRIEF.md (공개 URL not found) 및 기존 보고서 §7 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X021/webgpt.md .

\(C_e=s_e+p_e\) 또는 미서비스이면 \(\infty\); \(q_e=1\), 지각 단가 \(\beta_e\)이다. H 시점에서

$$
L_{\rm stop}=\sum_e[\min(C_e-1,H)-r_e]_+,\quad
L_{\rm late}=\sum_{e:C_e\le H}q_e\beta_e[C_e-d_e]_+,
$$

$$
L_{\rm act}=\sum_{e:s_e<\infty}[\min(C_e,H)-s_e]_+,\quad
L_{\rm orig}=L_{\rm stop}+L_{\rm late}+L_{\rm act}.
$$

모든 합의 단위 cost, 정지/활동 시간에 각각 1 cost/tick을 곱한 표기이다. \([x]_+=\max(0,x)\). 미종결 비용을 누락하는 원 장부 정의를 그대로 재현한다. 별도 진단 부채 \(B_H=\sum_{C_e>H}q_e\beta_e[H-d_e]_+\)는 원 장부에 소급 합산하지 않는다. OTIF의 분모는 원 due가 실행 범위에 속하는 다섯 작지.

| H | 정책 | 정시 | 정지 | 종결 지각 | 활동 | 원 합계 | 미종결 | 부채 |
|---:|---|---:|---:|---:|---:|---:|---|---:|
| 18 | E/L | 3/5 | 54 | 10 | 30 | 94 | V | 8 |
| 18 | W | 4/5 | 42 | 0 | 28 | 70 | A | 0 |
| 18 | X | 4/5 | 42 | 0 | 20 | 62 | A | 0 |
| 24 | E/L | 3/5 | 55 | 20 | 32 | 107 | 없음 | 0 |
| 24 | W | 4/5 | 45 | 4 | 32 | 81 | 없음 | 0 |
| 24 | X | 4/5 | 48 | 0 | 20 | 68 | A | 6 |

H=18의 W와 X는 A가 아직 원 due=18에 도달한 시점이므로 부채가 0인데도 후행 실행 여부가 중요하다. X는 H=24에서도 미서비스 외부 작지가 있고 장부가 더 작다. X의 숫자 68은 성공이 아니라 숨은 거절 탐지용이다. 원 horizon에서는 미종결 지각비를 청구할 수 없다는 구조적 제한이 있으므로 **원 장부 및 별도 drain 실행, 미서비스 실패 판정**을 모두 남겨야 한다. H 이후 추가 외부 도착을 막고 같은 코호트를 종료까지 실행하는 것은 명시적으로 구분된 보조 팔이다.

가중 민감도 팔: 두 정책 모두 A의 \(\beta_A=10\), 그 외 동일 조건을 사용한다(원래 팔에서 단가를 임의 변경한 것이 아님). H=24 E/L 원 합계 107, W 117(정지45+지각40+활동32), X 68(미서비스 A의 부채60). W는 여전히 정시 4/5이지만 E/L보다 비용 10 증가. 순수 정시 처리량 이론과 수량/단가 가중 지각 목적이 다르다는 것을 보여 준다.

### 8.5 짝 입력과 약정 적대적 경계

동일한 t=0 공개 이력을 갖되 U,V가 실제로 공개되지 않는 독립 입력 D0을 둔다. A,B,C만 있으며 모든 정시가 가능하다. E/L 종결 A12,B8,C12; W A14,B8,C12. H=24에서 E/L 정지29+활동24=53, W 정지31+활동24=55, 둘 다 3/3 정시. 두 입력은 실제 공개되는 시점 전까지 구별할 수 없다. W의 개선은 선지식으로 모든 작지가 공개되는 입력을 골라낸 결과가 아니어야 한다.

[자체 추가 반례, 가중치] 특수 트레일러를 독점하는 A=(r=0,p=8,d=8,w=1), 즉시 비선점 출발/약정을 한 직후 U=(r=1,p=2,d=3,w=M)를 공개한다. A만 들어오는 종료 입력에서는 온라인 정책이 A를 정시 처리해야 양의 가치를 얻는다. A가 출발하면 U는 정시 불가, OPT는 U를 선택하여 M의 정시 가치(이후 A도 운송)를 얻을 수 있다. M이 임의로 크면 \(\rho\ge M\). 이 예는 zero slack을 허용한 결정적 고정 길이 비선점 사례이고 seed 논문의 양의 상대 slack 및 \(\delta\) 정리를 대체하지 않는다. 원 지각 비용으로의 경쟁비를 주장하지 않는다. 이미 수행 중인 A를 선점해 U를 살리는 팔은 법적/물리적 상태를 다르게 만든 대안이므로 기본 비교에서 금지한다.

[자체 추가 정류장 사건] W에서 U의 픽업 종료 t=3 이후 주행 지연이 1틱 추가되는 입력 D1. 원 계획 U 하역 t=5, 생산 완료/허브 복귀 t=6; 변경 후 하역 t=6, 완료/복귀 t=7. V의 원 release=6,d=10,p=4이므로 S가 실제 7에 풀리면 최소 완료11. 기존 약정이 더 이상 가능한지 확인하고 U,V 지각·재예약 이유를 기록한다. U의 납기 6과 V의 납기10은 변경하지 않는다. D1은 위 비용표와 다른 불확실성 fixture이며 비용표를 계산하지 않았다. 이때 실제 사건 순서와 모든 교체/다른 후보 가능성을 적용해 lower bound를 재검증한다. 관련 구조: https://doi.org/10.1145/3696355.3696359 ; https://doi.org/10.1109/TAC.2022.3175628 .

## 9. 재현 코드와 공개 소스 사용 계획

### 9.1 자체 계산 재현

다음 JS는 표의 오라클(각 작업의 가능한 정수 시작 시각과 정시 선택 여부를 모두 열거) 및 온라인 E/L/W/X를 재현한다. 이 보고서의 수치는 같은 로직을 JavaScript로 실제 실행해 검산했다. 외부 생성 데이터 URL은 not found; 이 문서 자체가 입력 원본이다. 전체 게임 실행기는 아니다. 전용 여행이 허브에서만 시작·종료하고 모든 활동에 같은 트랙터/트레일러 점유시간을 쓰는 단순화에서만 이 열거가 정확하다.

~~~javascript
const J = [
 {id:"A",r:0,p:12,d:18,z:"S"},
 {id:"B",r:0,p:8,d:8,z:"G"},
 {id:"C",r:0,p:4,d:12,z:"G"},
 {id:"U",r:2,p:4,d:6,z:"S"},
 {id:"V",r:6,p:4,d:10,z:"S"}
];
function oracle(m,S,G,force=null) {
 let best=-1, witness=null;
 function rec(i,res) {
  if(i===J.length) {
   if(force && !res.some(x=>x.id===force)) return;
   if(res.length>best) { best=res.length; witness=res.slice(); }
   return;
  }
  const j=J[i]; rec(i+1,res);
  for(let s=j.r;s+j.p<=j.d;s++) {
   let ok=true;
   for(let t=s;t<s+j.p;t++) {
    const busy=res.filter(x=>x.s<=t&&t<x.s+x.p);
    if(busy.length>=m ||
       busy.filter(x=>x.z===j.z).length >= (j.z==="S"?S:G)) {
      ok=false; break;
    }
   }
   if(ok) rec(i+1,[...res,{...j,s}]);
  }
 }
 rec(0,[]); return {best,witness};
}
function online(pol,jobs=J) {
 const running=[],done=[],pending=new Set(jobs.map(j=>j.id));
 for(let t=0;t<30;t++) {
  for(let i=running.length-1;i>=0;i--) {
   if(running[i].s+running[i].p===t) {
    done.push(running[i]);running.splice(i,1);
   }
  }
  const ready=jobs.filter(j=>pending.has(j.id)&&j.r<=t
   && !(pol==="X"&&j.id==="A")
   && !(pol==="W"&&j.z==="S"&&j.p===12&&t<j.r+2));
  ready.sort((a,b)=>
   (pol==="L"?(a.d-a.p)-(b.d-b.p):a.d-b.d)
   ||a.id.localeCompare(b.id));
  for(const j of ready) {
   if(running.length<2&&!running.some(x=>x.z===j.z)) {
    running.push({...j,s:t});pending.delete(j.id);
   }
  }
 }
 return done;
}
function score(plan,H,jobs=J,betaA=1) {
 let stop=0,late=0,act=0,on=0,debt=0,open=[];
 for(const j of jobs) {
  const x=plan.find(x=>x.id===j.id);
  const C=x?x.s+x.p:Infinity;
  const b=j.id==="A"?betaA:1;
  stop+=Math.max(0,Math.min(C-1,H)-j.r);
  if(C<=H) {
   late+=b*Math.max(0,C-j.d);
   on+=Number(C<=j.d);
  } else {
   open.push(j.id);debt+=b*Math.max(0,H-j.d);
  }
  if(x) act+=Math.max(0,Math.min(C,H)-x.s);
 }
 return {on,N:jobs.length,stop,late,act,
         raw:stop+late+act,open,debt};
}
function check(b) { if(!b) throw Error("assertion"); }
for(const [m,s,g,k] of [[2,1,1,4],[3,1,1,4],[2,2,1,4],[3,2,1,5]]) {
 const a=oracle(m,s,g);check(a.best===k);console.log(m,s,g,a);
}
check(oracle(2,1,1,"A").best===4);
check(oracle(2,1,1,"U").best===4);
for(const pol of ["E","L","W","X"]) {
 const p=online(pol);
 console.log(pol,p,score(p,18),score(p,24),score(p,24,J,10));
}
check(score(online("E"),24).raw===107);
check(score(online("L"),24).raw===107);
check(score(online("W"),24).raw===81);
check(score(online("X"),24).open.length===1);
check(score(online("W"),24,J,10).raw===117);
const D0=J.filter(j=>j.id!=="U"&&j.id!=="V");
check(score(online("E",D0),24,D0).raw===53);
check(score(online("W",D0),24,D0).raw===55);
~~~

코드의 H≤24와 모든 d≤H는 이 fixture에 한정한다. 일반화 시 N은 원 납기가 H 안에 있는 외부 작지로 제한하고, 미종결 상태를 보존한다. oracle의 skip은 정시 집합의 최대 크기를 계산하기 위한 것이고 외부 주문 삭제가 아니다. 모든 정책의 후행 종결은 online 및 score에서 따로 계산한다. 이 작은 예에서는 모든 정시 집합의 나머지를 나중에 합법적으로 처리할 수 있다. 이 성질이 없는 큰 판에서는 끝까지 이행 가능한 tail도 오라클의 조건에 넣는다. 30틱 상한 뒤 실행 중인 작업을 잃지 않도록 일반 엔진은 actual_state와 예약을 별도로 평가해야 한다.

### 9.2 새로운 공개 자료·실행 경로

| 공개 자료 | 확인한 재현 경로 | 검증 범위 및 한계 |
|---|---|---|
| EURO meets NeurIPS 2022 quickstart | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; controller.py, solver.py, greedy/lazy/random/hindsight oracle 기준 정책, 환경 reset/step 프로토콜 | 공개 README 확인. lazy의 must-go 우선은 비교 팔 후보. 차량 대수 제한 없는 설정과 거리 목적을 그대로 TAKT에 사용하지 않는다. 실행 not found |
| OptiML dynamic strategy | https://github.com/N-Wouda/Euro-NeurIPS-2022 ; README의 simulate 시나리오 전략 | 참가 소스 공개. 현행 TAKT 적재/법규 구현에 맞춘 포팅 not found |
| SAG 및 비선점 분석기 | https://github.com/SAG-org ; https://github.com/gnelissen/np-schedulability-analysis ; nptest 응답시간/timeout | 상태공간 기반 검사와 작은 축소 모형 정답지에 유용. RTNS 특화 전체 admission test 코드 not found |
| DtACI | https://github.com/isgibbs/DtACI ; JMLR 공식 페이지가 연결하는 저자 코드 | ETA 보정 방법 참고; 물류 데이터/실행·보장 not found |
| LAP 2024 | https://arxiv.org/html/2305.07164 ; Algorithm 2, §4 lower bound, §5 인공/실측 도착 실험 | 원고 알고리즘, 적대적 예를 독립 구현 가능. 공식 실행 저장소 not found |
| OPSD 2026 | https://proceedings.mlr.press/v306/genalti26a.html ; https://arxiv.org/abs/2606.00835 | 초록 및 서지 검증, 전문 증명·코드/테스트 배포 독립 확인 not found |
| 이번 X021 추가 fixture | §8–9의 고정 입력/JS | 계산 실행 완료; 실제 게임에 연결한 버전/측정치 not found |

대회 원문 공개 데이터는 거리/서비스시간을 바꾼 파생 실험이라면 원 데이터와 분리해 기록한다. 데이터/코드를 실제 내려받아 설치·벤치마크 실행한 것은 아니다. README와 출판 자료를 열어 용도를 확인했다. 기존 보고서의 ICAPS DPDP 및 OR-Tools를 반복 소개하지 않고 함께 사용할 수 있는 추가 공개 도구만 표에 넣었다.

## 10. 실제 판 실험 계약: 예측이 도움이 되는지 반증하는 방식

[자체 제안] 기존 판정 계약을 유지한다. 현재 실행중 baseline 외에 다음 팔을 사전 등록한다. 동일 시드라 해도 외생 이벤트에 배차 정책의 RNG 호출 순서가 개입하지 않게 사건별 독립 스트림 여부를 확인한다(실제 엔진 구현 not found).

| 팔 | 동일한 hard filter 후 다른 점 | 반증 질문 |
|---|---|---|
| P0 | 현재 기준판 | 기준 |
| P1 | EDF, 실행 가능 후보만 | 납기 순위만으로 손해 보는가 |
| P2 | LSF, 실행 가능 후보만, 음수 하한의 정시 예약 제외 | 긴급 양수/zero slack을 실제로 보호하는가 |
| P3 | 현재 정보로 정확/제한 최적 정시 예약 집합 + 후행 운송 | 공동 충돌을 줄이는가 |
| P4 | P3 + ICD형 한정 대기/미래 시나리오 순위 | 동일 제약·계산 예산에서 순위가 개선되는가 |
| P5 | P4 + ETA 통계 보정/학습 제안 안전 필터 | 예측 오차·드리프트에 강건한가 |
| X | 미서비스·원 due 변경·분모 조작의 의도적 음성 대조 | 감사가 반드시 잡는가 |

각 팔의 정류장별 적재·법규 및 기약정 실행 가능성 검사, 차량 수·물량·원 납기·장부는 동일하다. 위 §8의 E/L은 소형 비교 정책이며 실제 P1/P2의 완전 구현은 아니다. 진단 목적의 horizon/drain/증설/지각 단가 대안은 별도 표시한다.

결정시점 성능: exact solver의 하한과 상한 \(K_L\le K^\star\le K_U\), 정책의 정시 수 \(K_{\pi}\), 차이 \(K^\star-K_\pi\). 미증명 K*를 숫자로 단정하지 않는다. 다음을 기록한다.

- 약정 위반율 = 원 납기까지 완료하지 못한 약정 외부 작지 수 / 한 번 이상 약정된 외부 작지 수. 약정을 취소하더라도 분모에서 제거하지 않는다.
- 유보 구제율 = 한 번 이상 유보에 영향받고 원 납기까지 완료한 외부 작지 수 / 한 번 이상 유보에 영향받은 외부 작지 수. 다대다 연결은 작지 ID로 중복 제거한다.
- false-infeasible = infeasible 라벨을 붙였지만 동일 결정상태 exact oracle에서 정시 증인이 있는 외부 작지 수 / exact 확인된 infeasible 라벨 작지 수. 미확인/unknown을 분모에 섞지 않는다.
- 필터의 override 비율 = 수정 또는 차단한 제안 수 / 검토된 제안 수. timeout 및 이전 tail 재사용 빈도, 계산 시간, 실제 약정 손실 이유를 함께 기록한다.
- 긴급 포기 = 사전 정의 긴급군에서 \(K^\star_{+e}=K^\star\)이고 동일/더 좋은 원 비용의 계획에 e가 포함되는데 e를 이유 없이 늦게 한 경우. 개별 강제 포함 검사는 여러 긴급 작지의 동시 포함 가능성을 보장하지 않으므로 동시 긴급 집합도 검토한다.
- 외부 미서비스율, 부채, 원 H-OTIF, 원 비용 및 drain에서 모든 종결까지의 비용. 분모 없는 지표는 NA. 구제율은 내부 배차를 수락한 비율과 다른 지표이다.

짝 s에서 \(\Delta L_s=L_{\rm orig}^{new}(s)-L_{\rm orig}^{base}(s)\), \(\Delta O_s=O^{new}(s)-O^{base}(s)\)를 동일 코호트로 산출한다. 단위는 cost 및 비율(보고 시 percentage point). 기존 판정 계약의 비용 경계·OTIF margin·법 위반/blocked-order 조건을 보존한다. 구체 허용 마진·최소 시드 수는 프로젝트 문서의 발췌에 없으므로 not found; 이 보고서가 임의로 결정하지 않는다.

즉시 실패 조건:

| 공격적 시험 | 판정 |
|---|---|
| 학습 예측이 미래 사건/시드 답을 읽음, 다른 팔에 다른 수요 노출 | 온라인 검증 무효 |
| 동일 결정시점 구제 가능성을 하한 위반 또는 timeout으로 거짓 불가능 판정 | 실패 |
| 유보를 이유로 외부 작지/수량/원 납기/원 장부 누락 | 실패 |
| 기존 약정을 잃었지만 새 약정 카운트에서만 성공처럼 표시 | 실패 |
| 원 비용만 개선되고 미서비스가 증가하거나 미종결 지각 회피로만 얻은 효과 | 실패; 원 H 지표와 drain을 함께 판정 |
| 실제 적재/법규/공급·생산 선행 제약을 풀어 개선 | 별도 대안이며 기본 비교 실패 |
| 과도한 여유 기준으로 구제 가능한 긴급 작업을 이유 없이 포기 | 실패; 강제 포함 및 원 비용 반사실 비교 |
| W가 U,V 없는 대조 입력에서도 좋다고 주장 | §8.5의 비용 53→55 반례 |
| 가중 팔에서도 정시율 향상만으로 원 비용 개선을 주장 | §8.4의 비용 107→117 반례 |
| 트랙터 또는 트레일러의 단독 증설 효과만 보고 자원 병목 없음이라 결론 | §8.2의 공동 증설 반례 |

## 11. 최종 판단과 미확인 사항

가져올 가장 중요한 발전은 과부하 시 정시 업무를 버리는 알고리즘 그 자체가 아니라 **불가능성 하한, 강건한 수락 인증서, 미래 옵션을 고려한 예약, 예측 안전 필터를 구별하는 구조**다. EDF/LSF는 비교군과 후보 순위에는 유효하나 다자원·비선점·공정 결합에서 정시 처리량의 보편 보장이 아니다. 안전한 약정은 실제 상태에서 자원 점유와 후속 경로를 증명하고, 발생 사건마다 새 상태에서 다시 인증해야 한다. 작은 정답지에서 W가 이긴 것은 제한적 유보 정책이 항상 좋다는 증명이 아니며, 가중 비용 및 미래 요청 부재 대조가 이 점을 반증한다.

확인하지 못한 것: 전체 TAKT의 비선점 다자원 competitive ratio, 자동차 OEM의 실제 slack/약정 시점/도착 곡선/ETA 오차 분포, 작업량-여유 임계치의 외부 검증, 출판사 접근 제한 논문의 세부 결과, 공개 코드의 실환경 실행, 2026 ICML 전문 증명과 공식 코드, 본 정책의 실제 판 효과 — 모두 not found. 시뮬레이터 코어 변경이나 법규 완화는 수행하지 않았다.

## 12. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 추가 권고 | 이웃 분야 근거와 구체 변경 |
|---|---|
| A1. 비선점·다자원 수락 인증을 분리 | RTNS 2024의 미래 간섭/가용시간 검사; 하한 실패와 안전 상계 실패를 구별. https://doi.org/10.1145/3696355.3696359 ; https://tbasten.estue.nl/papers/ServerAdmissionTest_RTNS2024.pdf |
| A2. 정류장별 사건 탐색 및 안전한 부분 순서 축소 | DAG·SAG의 구조, 상태/비용 교환 가능성 검증. https://link.springer.com/article/10.1007/s11241-023-09398-x ; https://github.com/gnelissen/np-schedulability-analysis |
| A3. 현재 출발/제한 대기/미결을 명시, 미래 공개의 비예견성 보존 | 당일 배송 ICD 및 공개 참가 소스; 외부 수요는 삭제 금지. https://doi.org/10.1287/trsc.2023.0111 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/N-Wouda/Euro-NeurIPS-2022 |
| A4. ML은 우선순위, 별도 검증기는 승인 및 기존 약정 보호 | 조합 최적화 결합과 predictive safety filter. https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1109/TAC.2022.3175628 |
| A5. ETA 오차 버퍼를 보정하되 개별 약정 보장으로 외삽하지 않기 | ACI/DtACI, 실제 coverage 및 검열 보고. https://arxiv.org/abs/2106.00170 ; https://www.jmlr.org/papers/v25/22-1218.html ; https://github.com/isgibbs/DtACI |
| A6. 예측 오류·부분 피드백에 강건한 기준 정책, 가중치 경쟁비 주의 | https://arxiv.org/html/2305.07164 ; https://proceedings.mlr.press/v306/genalti26a.html ; https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 |
| A7. 트랙터·트레일러·화물 기회비용 및 긴급 군별 구제율 분리 | 2단계 매칭/서비스율 연구, §8 자체 정답지(공개 외부 데이터 not found). https://doi.org/10.1287/OPRE.2022.2398 ; https://doi.org/10.1016/j.ejor.2022.12.009 |
| A8. 동일 외부 작지와 원 장부/법규 유지, horizon 회피와 긴급 유기를 음성 대조로 검출 | 원 프로젝트 기준 및 신규 계산 §8–10. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X021/webgpt.md ; https://epubs.siam.org/doi/10.1137/S0097539792236882 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |
