---
id: Q113-webgpt
question_id: Q113
domain: logistics
source: webgpt
title: 유한 지평 시뮬레이션의 끝 효과 — 열린 주문 · 재공 · 기말 재고를 장부에 넣는 법
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q113 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 유한기간 자동차 인바운드 물류 시뮬레이션의 종료 효과: 미완료 작지, 재공품, 기말재고 및 미래비용 처리

조사일: 2026-11-28. 일반 채팅에서 직접 웹 검색 및 원문 확인. 딥리서치 미사용.

## 0. 결론 및 근거의 구분

**최우선 권고: 지각 비용을 완료 시점에만 기록하는 현행 장부를 발생주의 장부로 교체하고, 그다음 종료 상태의 미래비용을 별도로 평가한다.** 종료 시각에 미완료된 작지는 비용이 0인 것이 아니라 그 시각까지 발생한 지각 비용을 부담해야 한다. 이는 현행 프로젝트의 가중 지각 비용 정의에서 수학적으로 도출되는 결과다. 표준 가중 지각 목적함수의 근거: J. E. Beasley의 OR-Library, https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html .

그것만으로 모든 종료 효과를 제거할 수는 없다. 아직 납기가 도래하지 않은 작지, 종료 직전의 미완료 작지, 자재 부족, 운송 중 트럭, 다음 교대에 쓸 재고의 미래 효과가 남는다. 유한기간 비용에 종료 가치함수를 더하는 것은 동적계획법의 표준 구성이고, 기말재고의 가치를 반영하지 않은 단기 생산계획과 재고경로계획의 왜곡은 실제 연구 대상이다. 근거: D. P. Bertsekas (2012, MIT OCW에 게시된 강의자료, 2015 강좌), https://ocw.mit.edu/courses/6-231-dynamic-programming-and-stochastic-control-fall-2015/db48c4c688ca3da7867385939cbacf02_MIT6_231F15_lec01_short.pdf ; Fisher, Ramdas & Zheng (2001), Management Science, https://doi.org/10.1287/mnsc.47.5.679.10485 ; Ben Ahmed 외 (2022), International Transactions in Operational Research, https://doi.org/10.1111/itor.12998 .

| 판정 | 항목 | 이번 프로젝트 적용 |
|---|---|---|
| 확립된 수학적 결과 | 가중 지각의 시간 적분, 유한기간 목적함수와 종료비용, 상태 및 비용의 보존 | 구현 및 단위시험 필수 |
| 확립된 방법론 | 종료형/정상상태 시뮬레이션 구분, 독립 반복, 공통난수 및 짝 비교 | 평가 계약에 명시 |
| 문헌의 조건부 실증 | 기말재고 가치/제약, 더 긴 계획기간의 효과 | 자동차 다단계 네트워크에 직접 전이 금지 |
| 실무적 설계 선택 | 코호트 완료까지 후속 실행, 공통 후속 정책, 일정 길이의 후속 실행, 부족분 기반 종료비용 근사 | 아래 재현시험으로 비교 |
| 미확인 | 자동차 6개 지역에 보편적으로 적용되는 종료 단가, 잔존가치율, 워밍업/쿨다운 길이 | not found; 독립 보정 필요 |

프로젝트에 대한 전제: 사용자 질문과 프로젝트 첨부 00-PROJECT-BRIEF.md를 내부 자료로 사용했다(외부 공개 URL: not found). 해당 문서의 실험 수치는 잠정 내부 결과이며 공개 문헌의 수치가 아니다. 본 연구는 실제 BMW/Škoda/Toyota/Hyundai 공장의 장부나 차량 데이터를 열람한 것이 아니며, TAKT 코드를 수정하거나 판을 직접 재실행하지 않았다.

검색 범위: terminating simulation, initialization bias, right censoring, total weighted tardiness, ending inventory valuation, capacitated lot sizing, inventory routing end effects, finite horizon dynamic programming, common random numbers, inventory salvage 및 공개 benchmark/implementation. 학술지 원문 HTML, 저자 원고, 학회 튜토리얼 PDF, 표준기관과 개발자 문서를 우선했다. 체계적 문헌고찰의 완전성을 주장하지 않는다. 일부 PDF의 화면 캡처는 캐시 실패했으나 추출 본문을 열어 읽었다. 유료 원문의 경우 확인된 초록 범위만 근거로 사용했다.

## 1. (a) 문제의 조작적 정의와 의사결정 시점 정보

### 1.1 평가 대상과 세 개의 시간축

내부 자료: 자동차 부품 공급사-허브-부품공장-조립공장, 트럭 운행, 도크, 생산 배치, 작지의 납기. Leipzig 기준판의 길이는 24,780틱, 1틱=30초이므로 743,400초=약 8.604일이다(내부 00-PROJECT-BRIEF.md 및 단위 환산; 공개 원천 URL: not found).

다음을 서로 구별한다.

- 관측/채점 종료 H: 사용자에게 제시할 기본 성과를 집계하는 시각.
- 정책 예측기간 L: 현재 배차 결정을 내릴 때 미래를 추정하는 기간. H와 같을 필요가 없다.
- 후속 평가기간 K: H에서 남은 상태의 결과를 측정하기 위한 별도 기간. 실제 폐업 시나리오인지 계속운영 시나리오인지에 따라 정의가 달라진다.

Ben Ahmed, M., Okoronkwo, O. L., Okoronkwo, E. C., Hvattum, L. M. (2022; 온라인 2021), “Long-term effects of short planning horizons for inventory routing problems”, International Transactions in Operational Research 29(5), 2995–3030. 결정의 계획기간과 실제 평가 시뮬레이션 기간을 분리한 연구다. 원문: https://onlinelibrary.wiley.com/doi/full/10.1111/itor.12998 .

프로젝트 기본 가정(제안): 8.6일은 공장 영구폐쇄 시점이 아니라 실험의 인위적인 관측 종료다. 그러므로 H 이후의 자재와 작지가 무가치해지는 가정은 기본값으로 부적합하다. 실제 계약 종료·생산 종료 이벤트를 명시한 판에 한해서 폐쇄형 장부를 별도 사용한다.

### 1.2 상태, 조치, 관측 정보

정책을 \(\pi\), 현재 틱을 \(t\), 상태를 \(S_t\), 조치를 \(a_t\), 외생 사건을 \(\xi_{t+1}\)라 놓으면,

$$
a_t=\pi_t(\mathcal F_t),\qquad S_{t+1}=f(S_t,a_t,\xi_{t+1}).
$$

\(\mathcal F_t\)는 그때 실제 관측할 수 있는 정보 집합이다. 이 표는 TAKT에 대한 설계 제안이며, 일반적인 동적계획법의 상태/조치/외생변수 구조가 근거다: Bertsekas (2012), https://ocw.mit.edu/courses/6-231-dynamic-programming-and-stochastic-control-fall-2015/db48c4c688ca3da7867385939cbacf02_MIT6_231F15_lec01_short.pdf .

| 상태군 | 최소 필드 | 정책이 시점 t에 사용하는 범위 |
|---|---|---|
| 작지 | 불변 id, 공장, 품목, release, due, 총량 q, 완료량, 상태, 완료시각 | 공개된 작지와 공개된 미래 발주계획 |
| 재고 | 노드·품목별 가용량, 예약량, 품질·가용시각 | 당시 관측 상태 |
| 재공품(WIP) | 공정, 배치 id, 투입량, 잔여 공정시간/필요량, 예약 | 당시 관측 및 공정시간 예측 |
| 운송 | 차량 위치, 적재 품목·수량, 도착예정, 도크 대기, 남은 운전·휴식 의무 | 현재 위치/시간/실현 이력과 추정 |
| 자원 | 가동 여부, 생산능력, 교대 달력, 공장별 BOM | 현재 공개된 설정 |
| 평가용 | 외생 사건 시드, 종료 스냅샷, 계정 누적액 | 평가기에만 허용; 미래 난수 실현값은 정책에 금지 |

평가기에서 H 이후 사건을 실행할 수 있는 것과 H 이전 정책에 실제 미래를 알려주는 것은 다르다. 공통 후속 정책 및 가치함수는 현재 상태를 입력으로 받아야 하고, 학습·평가에서 동일한 미래 정보 제한을 적용한다. 이 구분은 위 상태 기반 목적함수로부터 도출한 설계다.

### 1.3 기존 비용과 서비스율

\(r_i,d_i,C_i\): 각각 작지 i의 발행, 납기, 완전 완료 시각(틱). \(q_i\): 작지 총수량(개), \(p_i\): 단위 지각 요율(비용단위/개/틱). \(w_i=p_iq_i\): 비용단위/틱. \(x^+=\max(0,x)\). 취소되지 않은 작지를 기본 대상으로 한다.

기존 장부(초기 미납 없음으로 단순화):

$$
J_{\rm old}(H)=C_{\rm other}(H)+
  \sum_{i:C_i\le H}w_i(C_i-d_i)^+ .
$$

여기서 \(C_{\rm other}\)는 라인 정지·운송·재고보유 등 나머지 기간 비용의 합. 미완료 작지는 \(C_i>H\) 또는 미정으로 표시한다. 이는 사용자 제공 현행 정의이며 외부 실제 회계 제도의 정의가 아니다.

일반 가중 지각 목적함수는 \(\sum_i w_i(C_i-d_i)^+\)로 모든 대상 작업의 완료를 전제한다. Beasley (OR-Library, 원 문헌 1990, Journal of the Operational Research Society 41(11):1069–1072): https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; https://doi.org/10.1057/jors.1990.166 . 기존 장부의 문제는 이 목적함수를 완료된 부분집합에만 적용한다는 것이다.

실험 구간을 경계 시각 0부터 H까지로 표기하고, 비용 구간은 (0,H]까지 진행된 H개 틱 간격으로 정의한다. H 경계의 완료 사건은 포함한다고 제안한다(기존 엔진 경계 규약은 확인 필요). 이때 납기도래 코호트 \(\mathcal D_H=\{i:0<d_i\le H\}\)를 외생 주문 원장으로 고정한다.

$$
OTIF_H=\frac{\sum_{i\in\mathcal D_H}{\bf1}\{C_i\le d_i,\ \text{전량 완료}\}}{|\mathcal D_H|}.
$$

\(\mathcal D_H=\varnothing\)이면 NA, 100%로 간주하지 않는다. \(d_i=0\)인 주문은 시작 시점의 별도 의무로 보고한다. 부분 완료·정책에 의한 취소·작지 분할로 분모를 바꾸지 않는다. 이 식은 사용자가 정의한 정시율의 구체화이며, 산업 전반의 단일 OTIF 표준이라고 주장하지 않는다. 실제 OEM별 동일 OTIF 정의: not found.

추가 지표(제안): 납기도래 미완료율, 종료 시 미완료 총량, 종료 시 납기초과 수량, 지각 중량, 완료되지 않은 최대 연체기간, 차후 납기 예정 물량, 취소량, 공장별 재고/재공/운송 중 물량. 작업 완료시간을 H에서 알 수 없는 것은 통계적으로 우측 검열과 유사하다. NIST/SEMATECH e-Handbook, “Censoring”, https://itl.nist.gov/div898/handbook/apr/section1/apr131.htm . 그러나 H 이전 납기에 실패했다는 사실과 H까지 발생한 지각 시간은 관측 가능하므로, 이를 검열을 이유로 제외할 필요가 없다.

## 2. (b) 표준 방법 1: 지각 비용의 발생주의화

### 2.1 정확한 수식: 완료 시 부과 방식과 매 틱 부과 방식의 동등성

기존의 주문 전체 수량을 완료 시점까지 가중하는 계약을 보존한다. 발행이 납기보다 앞서며 \(q_i,p_i\ge0\)인 경우,

$$
w_i(C_i-d_i)^+
=\int_{0}^{C_i}w_i{\bf1}\{d_i\le u<C_i\}\,du
$$

(초기 납기 0 이상, 시간단위는 틱). 이산 시간으로 동일한 관계는

$$
w_i(C_i-d_i)^+
=\sum_{t=0}^{C_i-1} w_i{\bf1}\{d_i\le t<C_i\}.
$$

따라서 H까지의 발생 비용은

$$
A_i(0,H)=w_i\big[(\min(C_i,H)-d_i)^+-(-d_i)^+\big],
$$

단 초기 시점에 이미 완료된 작지는 별도 제외한다. 완료 미관측 작지는 \(\min(C_i,H)=H\)로 계산한다. 초기 미납작지의 경우 \((-d_i)^+\)를 차감하므로 이전 구간에서 발생한 비용을 이번 실험에 다시 부과하지 않는다.

일반적인 구간 \([a,b)\)의 경우, \(\bar C_i=\min(C_i,b)\)로 놓고 초기 이전에 완료된 건의 결과를 0으로 정의하면,

$$
A_i(a,b)=w_i\left[(\min(C_i,b)-d_i)^+
                   -(\min(C_i,a)-d_i)^+\right].
$$

이 수식은 표준 tardiness 정의에서 본 연구가 전개한 항등식이며 외부 문헌에서 TAKT용 수식을 복사한 것이 아니다. 기준: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html .

정정된 장부는

$$
J_{\rm accrued}(H)=C_{\rm other}(H)+\sum_i A_i(0,H).
$$

초기 미납 및 초기완료가 없고 이미 완료된 작지에 대한 원래의 요율·수량 계약이 같다면,

$$
J_{\rm accrued}(H)-J_{\rm old}(H)
=\sum_{i:C_i>H}w_i(H-d_i)^+\ge0.
$$

이는 장부의 누락분을 정확히 복원한 값이다. 초기 미납을 전체 생애비용으로 기록한 기존 장부에는 별도 초기이월 정정이 필요하다.

### 2.2 반례: 늦은 작지를 마치는 정책이 불리한 경우

아래 수치는 외부 실험이 아닌 수학적 합성 예시. H=100, d=80, q=10, p=2 비용단위/(개·틱), 따라서 w=20 비용단위/틱. 다른 비용과 의무는 같다고 한다.

| 정책 | 완료 C | 기존 장부 H 시 지각비 | 발생주의 H 시 지각비 | 전 생애 지각비 |
|---|---:|---:|---:|---:|
| A: 늦었지만 완료 | 90 | 200 | 200 | 200 |
| B: 종료 직후 완료 | 101 | 0 | 400 | 420 |
| C: 더 늦게 완료 | 120 | 0 | 400 | 800 |
| D: 미완료 영속 | 미정/무한 | 0 | 400 | 무한(양의 요율이 계속 적용되는 가정) |

A는 B보다 11틱 먼저 마치지만 현행 지각 비용만 보면 200만큼 손해다. 발생주의는 H까지의 순서를 올바르게 복구한다. 그러나 B와 C를 구분하지 못하며 d=H인 미완료 건은 H까지 발생한 지각비가 0이다. 이 때문에 미래비용 또는 추가 실행이 필요하다. 모든 행은 위 항등식에 의한 계산이며, 근거가 되는 표준 정의: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html .

### 2.3 부분 완료와 취소: 계약을 몰래 바꾸지 말 것

계약 A(현행 의미 유지): 완전 완료까지 \(w_i=p_iq_i\) 고정. 일부 수량 생산을 마쳐도 완전 완료 전까지 총량을 가중한다.

계약 B(수량별 지각): \(R_i(t)\)를 t에서 아직 인도하지 않은 수량으로 정의한다. 부분 납품이 가치 있는 계약이라면

$$
A_i^{\rm unit}(0,H)=p_i\sum_{t=0}^{H-1}{\bf1}\{t\ge d_i\}R_i(t).
$$

각 단위 k의 완료시각을 \(C_{ik}\)라 하면 위 식은 \(\sum_{k=1}^{q_i}p_i(\min(C_{ik},H)-d_i)^+\)의 초기 미납 정정 형태와 일치한다. 계약 B는 A와 일반적으로 다르다. 먼저 A로 장부 버그만 고치고 B는 별도의 비즈니스 계약 개정으로 평가한다. 산업계의 OEM별 부분 납품 지각비 요율: not found. 수식은 가중 지각 정의의 단위별 확장이며 참조: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html .

취소, 폐기, 대체 발주, 분할, 병합을 완료 이벤트로 위장해서는 안 된다. 외생 취소는 사전 정의한 취소 비용과 사유로 별도 분류, 정책 선택 취소는 lost sale/계약 위반/불이행으로 분류한다. 기존 OEM 계약에서 적용할 정확한 위약금: not found. 취소를 무한 비용으로 정할 것인지도 계약 선택이다.

### 2.4 구현 방식: 매 틱 또는 종료 정산

두 방식 모두 동일한 수학을 구현할 수 있다.

1. 실제 발생 장부: 미완료이며 납기 이후인 작지의 \(w_i\)를 각 틱 간격에 기록한다. 완료 시 총 생애 지각비를 다시 더하지 않는다.
2. 효율적 사건 기반 장부: 기존 완료 기반 비용을 유지하고 관측 종료에서 미완료의 H까지의 지각비를 더한다. 구간 시작 이월 차감도 적용한다. 연속 실행에서 정산액은 메모 계정/증분 발생액으로 관리하고 다음 종료나 완료에서 중복 부과하지 않는다.

상태별 활성 지각 요율 합 \(W_t=\sum_i w_i{\bf1}\{d_i\le t<C_i\}\)를 유지하면 각 틱에 전 작지를 순회하지 않고 사건에서 가중합을 변경할 수 있다. 이는 제안 구현으로, 위 수식에서 도출된다.

주의: 폐쇄 시점에만 붙인 보정은 최종 평가에 충분할 수 있지만, 배차 점수가 중간 시점의 do-vs-hold 비용을 비교하는 경우 그 비교 구간에도 같은 정의를 써야 한다.

## 3. (b) 표준 방법 2: 종료 가치 및 재공·재고·트럭 상태

### 3.1 유한기간 동적계획법의 정확한 형식

Bertsekas (2012), “Approximate Dynamic Programming”, MIT OpenCourseWare 6.231 강의 1, slide 17: https://ocw.mit.edu/courses/6-231-dynamic-programming-and-stochastic-control-fall-2015/db48c4c688ca3da7867385939cbacf02_MIT6_231F15_lec01_short.pdf .

$$
J^\pi(S_0)=\mathbb E_\pi\!\left[
 \sum_{t=0}^{H-1}\gamma^t g(S_t,a_t,\xi_{t+1})
 +\gamma^H\Phi_H(S_H)\right].
$$

\(g\): 해당 간격의 비용단위, \(\gamma\): 틱당 할인인자(무차원), \(\Phi_H\): H 시점 종료 상태 가치(비용단위, 양수는 부담). 평가 종료 후 미래 부담을 포함한 함수다. 단기 운영비 장부 비교에는 \(\gamma=1\)을 기본 제안한다. 할인율은 실제 경제 평가 목적이 있을 때만 별도 계약으로 적용하며, OEM에 맞는 할인율: not found.

최적 제어의 Bellman 식(동일 근거, 표기를 변환):

$$
V_H(s)=\Phi_H(s),\qquad
V_t(s)=\min_{a\in A_t(s)}\mathbb E[g(s,a,\xi)+\gamma V_{t+1}(f(s,a,\xi))].
$$

유한기간이 물리적 최종 시점이면 실제 폐쇄/처분 가치가 \(\Phi_H\)다. 계속 운영의 일부분이면 이후의 운영 비용에 대한 조건부 기댓값 또는 근사가 \(\Phi_H\)다. 현재 프로젝트에서는 두 해석을 혼합하지 않는 것을 권고한다.

### 3.2 실제 후속 실행으로 종료가치를 평가하는 방법

정책 A와 B가 H까지 다른 결정을 하여 \(S_H^A,S_H^B\)를 남겼다면, 공통 후속 정책 \(\rho\) 및 동일한 외생 입력 시나리오 아래 H부터 H+K까지 실행한다.

$$
F_K^\rho(s)=\mathbb E\!\left[
 \sum_{\ell=0}^{K-1}\gamma^\ell
 g(S_{H+\ell},\rho(S_{H+\ell}),\xi_{H+\ell+1})
 +\gamma^K\Psi(S_{H+K})\mid S_H=s\right].
$$

\(K\)는 후속 틱 수, \(\Psi\)는 후속 실행 뒤에도 남은 의무의 비용이다. \(g\)에는 발생주의 지각비를 넣고, H 이전 비용을 다시 넣지 않는다.

$$
J_{\rm handoff}^{\pi}(H,K)=J_{\rm accrued}^{\pi}(H)+F_K^\rho(S_H^\pi)
$$

(할인 없는 경우). 공통 정책의 차이는 초기에 정책들이 남긴 상태를 통해 발생한다. 이는 본 연구의 구체화이며 유한기간 종료함수 및 장기간 정책 평가의 근거는 Bertsekas 강의(위 URL)와 Ben Ahmed 외, https://doi.org/10.1111/itor.12998 이다.

두 가지 실험 목적을 구분한다.

- 공통 후속 정책: H에서 다른 팀에게 인계될 때 어느 상태가 경제적으로 좋은지 평가한다.
- 각자의 정책을 계속 적용: 장기 운용 자체에서 어느 정책이 좋은지 평가한다.

공통 정책의 종료가치가 곧 각각의 장기 최적 가치라는 보장은 없다. 공통 정책이 특정 상태에서 지나치게 비효율적이면 순위가 달라질 수 있으므로 후보 정책 지속 실행도 별도 검증한다.

추가 실행만으로 모든 종료 효과가 자동으로 사라지지는 않는다. H+K에서도 의무가 남을 수 있다. H+K에서 동일한 무보정 절단을 반복하지 말고 발생주의 비용, 미결 상태, K 증가 시 순위/차이의 안정성, 필요시 보수적 종료 가치 또는 미해결 판정을 함께 기록한다.

### 3.3 간략 종료 비용: 재고·부족분 및 재공품

공개 구현 Stockpyl의 유한기간 재고 모형은 순재고 \(x\)에 대해 다음 종료함수를 지원한다.

$$
\theta_{T+1}(x)=h_T x^+ + p_T x^-,
\qquad x^-=\max(-x,0).
$$

여기서 \(h_T,p_T\)는 종료 시 품목 단위당 비용이며 매 기간 보유/부족 요율과 구별된다. Snyder & Shen (2019), Fundamentals of Supply Chain Theory, 2판, §§4.3.3, 4.4.3 기반 구현: https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html .

다단계 TAKT에 대한 **후보 근사식**:

$$
\begin{aligned}
\widehat\Phi(S_H)=&
\sum_{n,k} \left[
 a^-_{nk}(I^*_{nk}-I^{\rm eff}_{nk})^+
 +a^+_{nk}(I^{\rm eff}_{nk}-I^*_{nk})^+
\right]\\
&+\sum_{i\ {\rm open}} w_i \widehat R^{\rm late}_i
 +\Phi_{\rm WIP,res}+\Phi_{\rm fleet,res}.
\end{aligned}
$$

| 변수 | 정의 / 단위 |
|---|---|
| \(n,k\) | 공장/허브 노드 및 품목 |
| \(I^*_{nk}\) | 후속 생산계획을 위한 기준 가용재고(개) |
| \(I^{\rm eff}_{nk}\) | 가용 재고+관련 시점까지 도착 가능한 물량−기존 예약/의무(개), 음수 허용 |
| \(a^-_{nk},a^+_{nk}\) | 기준 재고 대비 부족·과잉의 종료 비용단위/개 |
| \(\widehat R^{\rm late}_i\) | H 이후 새로 발생할 지각 틱의 조건부 추정 |
| \(\Phi_{\rm WIP,res}\) | WIP의 추가 부담/편익 중 다른 항에 아직 반영되지 않은 부분 |
| \(\Phi_{\rm fleet,res}\) | 위치, 적재, 도크 대기, 법정 휴식 의무 등 추가 잔여 부담/편익 |

지각의 잔여시간은 단순 \(C_i-H\)가 아니라

$$
R_i^{\rm late}=(C_i-d_i)^+-(H-d_i)^+,\quad C_i>H,
$$

를 추정해야 아직 납기가 오지 않은 작지에 대해 조기 비용을 부과하지 않는다.

위 근사식을 쓰는 경우, 합산 항목 사이의 중복을 제거해야 한다. 특히 재고 부족으로 인한 라인 정지·지각을 이미 미래 실행에서 추정했다면, 동일 원인에 대해 부족 패널티를 또 더하지 않는다. 계수에 일괄적인 표준값은 없다(not found). 가능한 방법은 명시한 공통 후속 실행의 비용 차이를 회귀/유한차분으로 추정하고, 별도의 검증 시드에서 시험하는 것이다.

문헌상의 근거 범위: Stockpyl은 단일 재고 상태의 종료함수를 실제 구현하고 있고, Fisher 외 (2001)는 종료재고의 가치항을 생산계획에 도입했다. TAKT의 다품목 BOM 상호작용, 트럭 및 WIP 항은 연구자가 제안한 확장이다. https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html ; https://doi.org/10.1287/mnsc.47.5.679.10485 .

### 3.4 BOM, WIP, 트럭 상태를 평가할 때의 주의점

프로젝트 내부 규칙상 조립 배치는 필요한 모든 부품이 있어야 시작된다. 따라서 부품별 가치를 독립적으로 더하는 방식은 조립 가능성과 불일치할 수 있다. 공장 n의 단일 배치 제품 j에 대해 BOM \(b_{njk}>0\) (부품 개/배치)라면 다른 제약을 무시한 순간 조립 가능 배치수는

$$
M_{nj}(S_H)=\min_{k:b_{njk}>0}
\left\lfloor\frac{I^{\rm available}_{nk}}{b_{njk}}\right\rfloor.
$$

이 관계는 프로젝트의 배치 시작 규칙에서 도출된다. 여러 제품이 부품을 공유하는 경우 동일 재고를 각각의 배치 가능수에 중복 배분하면 안 된다. WIP 수량은 완료재고가 아니므로 남은 공정, 생산능력, 소재 및 품질 조건을 충족해야 사용 가능하다. 운송 중 수량은 목적지에서 실제로 하역될 때까지 현장 가용 재고로 잡지 않는다.

장부에 원장 보존 검사 추가(제안). 품목별 각 노드의 가용량:

$$
I_{nk}(t+1)=I_{nk}(t)+R_{nk}(t)+P_{nk}(t)
            -D_{nk}(t)-U_{nk}(t)-L_{nk}(t).
$$

R=하역/입고, P=생산 완료, D=출고, U=공정 투입, L=폐기(모두 개/틱 간격). 출고된 물량은 운송 중 계정으로 이전, 공정 투입물은 WIP 계정으로 이전하고, 품목 전환은 BOM과 수율로 별도 검증한다. 예약량은 물리적 추가 재고가 아니라 가용량의 속성이다. 동일 물량을 출발지·운송 중·도착지의 가용량에 동시에 더하지 않는다. 이는 회계적 보존 관계와 프로젝트 입력에 따른 제안이다.

WIP와 차량 비용의 공통 후속 실행 평가가 단일 단가보다 직접적이다. 잔여 하역시간, 현재 위치, 연료 사용, 차량 임금 및 휴식 상태가 이후 비용에 영향을 줄 수 있기 때문이다(프로젝트 규칙에서 도출; 외부에서 검증된 해당 보드의 WIP/차량 잔존가치율: not found).

### 3.5 기말재고 목표와 경계 조건

Fisher, M., Ramdas, K., Zheng, Y.-S. (2001), “Ending Inventory Valuation in Multiperiod Production Scheduling”, Management Science 47(5):679–692. 논문 초록에서 기말재고 가치항을 EOQ 및 동적 로트 크기 결정에 적용하고, 일정한 수요 조건에서 단기 최적해와 장기 최적 주문정책이 일치하는 결과를 제시한다. 다만 이번 조사에서는 출판사 초록을 확인했고 전체 수치표는 not found. https://pubsonline.informs.org/doi/10.1287/mnsc.47.5.679.10485 .

Charles, M., Dauzère-Pérès, S., Kedad-Sidhoum, S., Mazhoud, I. (2022; 온라인 2021), “Motivations and analysis of the capacitated lot-sizing problem with setup times and minimum and maximum ending inventories”, European Journal of Operational Research 302(1):203–220. 용량 제약 로트 크기 계획에 대해 품목별 기말 최대재고와 전체 최소재고를 고려한다. 출판사: https://doi.org/10.1016/j.ejor.2021.12.017 . 공개 저자 최종원고: https://biopen.bi.no/bi-xmlui/bitstream/handle/11250/2976699/MinimumAndMaximumEndingInventories-Charles-DauzerePeres-KedadSidhoum-Mazhoud.pdf?isAllowed=y&sequence=4 .

응용안(문헌 공식을 그대로 복제하는 것이 아니라 TAKT용 예시):

$$
0\le I_{nk}(H)\le U_{nk},\qquad
\sum_{nk}\alpha_{nk}I_{nk}(H)\ge M.
$$

\(U_{nk}\): 품목별 상한(개), \(\alpha_{nk}\): 다른 품목을 같은 기준으로 변환하기 위한 단위계수, \(M\): 전체 기준량. 공장별 핵심 부품의 결품을 다른 공장의 불필요한 과잉재고로 가리지 않도록 BOM, 장소 및 시간별 하한/제약을 별도로 두는 것이 좋다. 수요가 종료 후 계속된다면 리드타임 동안 필요한 재고의 기준량을 외생 주문 계획에서 정할 수 있으나, 실제 해당 6개 판의 권장 안전재고/일수: not found.

강제 기말재고=0은 폐쇄 상황에만 적합할 수 있다. 반대로 무조건 초기재고 수준을 복원하도록 하면 정상적인 수요·위치·제품 변경까지 손해로 볼 수 있다. 동일 재고 목표는 실험 설계 선택이며 강제하기 전에 실행가능성을 검증한다.

### 3.6 잔존가치(salvage), 재무회계와 운영비 장부

IAS 2 Inventories의 재무보고 기준은 재고를 원가와 순실현가능가치 중 낮은 금액으로 측정하고, 순실현가능가치는 예상 판매가에서 완료 및 판매 비용을 차감한다. IFRS Foundation/IASB, IAS 2 공식 페이지: https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/ .

$$
NRV_k=P_k^{\rm sell}-c_k^{\rm finish}-c_k^{\rm sell}.
$$

모든 변수는 비용단위/개. 위 NRV는 재무회계의 측정 기준이지 운영 시뮬레이션의 최적 종료 가치와 동의어가 아니다.

실제 폐쇄가 모델링된 상황이라면 다음과 같은 종료 계정이 가능하다(설계 예시):

$$
\Phi_{\rm close}(S_H)
=C_{\rm cancel/fulfill}+C_{\rm disposal}
-\sum_{nk}s_{nk}I_{nk}(H)-V_{\rm WIP,sale}-V_{\rm asset,sale}.
$$

\(s_{nk}\): 실제 순처분 단가(비용단위/개), \(V\): 처분 가능한 대상의 순현금 유입. 계약 이행비/취소비와 처분비를 중복해서 더하지 않는다. WIP 순판매 가치에는 필요한 후속 완료 비용을 반영하고, 이미 포함된 비용을 다시 반영하지 않는다.

계속 운영 판에서는 재고의 가치는 미래 배송/생산·정지·지각 비용을 얼마나 줄이는지로 평가하는 것이 더 적절하다(Fisher 외, https://doi.org/10.1287/mnsc.47.5.679.10485 ). 기존 장부가 구매 원가를 포함하지 않고 내부 물류/보유비만 포함한다면, 재고 전체 구매원가를 음의 비용으로 차감할 경우 일관되지 않는 목적함수가 된다. 원가를 자산으로 조정하는 새 회계 체계를 만들 경우에는 시작·종료 자산 차이를 동일 경계와 원가 기준으로 처리해야 한다. 예시로 실제 구매 원가를 비용에 포함한 장부에서는 \(J_{\rm flow}+A_0-A_H\)라는 재고 자산 변동 조정 형태를 검토할 수 있다(실제 폐기·판매·소비/제조 원가 인식과의 중복을 점검할 것). 이는 비용 범위에 따라 적용할 수 있는 설계이지 IAS 2가 TAKT에 이 식을 의무화한다는 뜻이 아니다.

트럭 감가상각을 운행 비용에 이미 포함하면서 동일 자산의 원가를 매회 전체 잔존가치로 차감하지 않는다. H에 차량을 매각하지 않는 판에는 매각 현금흐름을 만들지 않는다. 자동차 부품·WIP·트럭의 공통 처분율/할인율: not found.

## 4. (b) 표준 방법 3: 워밍업과 쿨다운 및 종료 시점의 통계

### 4.1 종료형과 정상상태는 다른 질문이다

Averill M. Law (2015), “Statistical Analysis of Simulation Output Data: The Practical State of the Art”, Proceedings of the 2015 Winter Simulation Conference, §§3–5. 원문: https://informs-sim.org/wsc15papers/188.pdf .

Law는 종료형 실험에서 사전에 정의된 종료 사건과 대표적인 초기 상태의 중요성을 설명한다. 예로 영업 마감 전 들어온 마지막 고객까지 서비스를 끝낸 후 종료하는 은행 모형을 들며, 장기 정상상태 성과를 추정하는 문제와 구분한다. Marvin K. Nakayama (2002), “Simulation Output Analysis”, Proceedings of the 2002 Winter Simulation Conference: https://informs-sim.org/wsc02papers/004.pdf .

| 실제 평가 목적 | 초기 조건 | 종료 처리 |
|---|---|---|
| 주어진 상태에서 앞으로 8.6일의 운영 평가 | 동일 초기 스냅샷; 초기일부터 채점 | H까지 발생 비용 + 종료 의무/가치 |
| 유한 주문 집합의 수행 능력 | 동일 초기 상태 및 주문 목록 | 새 대상 주문 발행 중단 후 대상 코호트 완료까지 |
| 계속 운용되는 공장의 평상시 성과 | 대표 초기 상태 또는 예열 후 측정 시작 | 장기 측정, 필요한 경우 추가 관측 및 잔여 상태 보정 |
| 실제 셧다운/계약 종료 | 해당 시작 상태 | 실제 폐쇄·미결 의무 정리 및 순처분가치 |

이 표는 위 Law와 본 연구의 평가 설계를 결합한 적용안이다.

### 4.2 워밍업(warm-up)

확립된 방법론: 정상상태를 추정하려는데 초기 조건이 대표적이지 않으면 예열 후 통계를 수집할 수 있다. 그러나 대표 초기 상태가 확보되어 있거나 실제 초기 과도응답 자체가 목표이면 기계적으로 시작 데이터를 제거하는 것은 부적절할 수 있다. Law (2015, WSC), https://informs-sim.org/wsc15papers/188.pdf ; W. K. Grassmann (2008), “Warm-up periods in simulation can be detrimental”, Probability in the Engineering and Informational Sciences, https://www.cambridge.org/core/journals/probability-in-the-engineering-and-informational-sciences/article/abs/warmup-periods-in-simulation-can-be-detrimental/395C5FB4DFCF5ACE1124EBEEA4BF8C70 .

Welch 형태의 이동 평균 예열 판정(프로젝트용 표기):

$$
\bar Y_t=\frac1m\sum_{j=1}^m Y_{jt},
\qquad
\widetilde Y_t(w)=\frac1{2w+1}\sum_{k=-w}^{w}\bar Y_{t+k}.
$$

\(Y_{jt}\): 반복 j의 t에서의 관측량, \(m\): 독립 반복 수, \(w\): 반창 길이(틱), \(\bar Y_t,\widetilde Y_t\)는 관측량과 동일 단위. 자료 경계에서는 대칭창을 줄이거나 해당 영역을 제외한다. 복수 지표의 안정화 그래프를 비교하는 방법으로 제안한다. Law (2015, WSC), https://informs-sim.org/wsc15papers/188.pdf .

TAKT에 대한 선택: 실제 기준판의 초기재고·작지·도크·차량 위치를 보존할 수 있다면 8.6일의 성과 평가에서 시작 비용을 버리지 않는다. 정상 운용의 대표 상태가 필요하나 초기값을 알 수 없다면 과거 수요와 교대·운송 일정으로 예열하고, 모든 실험 팔을 같은 초기 스냅샷에서 분기한다. 만약 목표가 각 정책의 장기 정상상태 자체라면 각 정책의 초기 과도 상태를 제거한 뒤 비교하는 별도 실험도 필요하다. 예열 중 발생했던 미납·예약·미완료·운전시간·휴식시간은 상태로 이월한다. 비용 통계만 리셋하며 물리 상태를 리셋하지 않는다.

교대와 일주기가 있는 시뮬레이션은 같은 시간대/요일의 비교, 여러 주기의 패턴 확인을 제안한다. 단일 평균 그래프에 의한 안정화만으로 충분하다는 보장은 없다. 해당 6개 자동차 판의 적정 예열 길이: not found.

### 4.3 쿨다운(cool-down) / 주문 코호트 완료

Law (2015)의 은행 예시와 같은 원칙을 주문 시스템에 응용한다. 코호트 \(\mathcal C\)는 정책과 무관하게 사전에 외생적으로 정의한다. 예를 들어 H까지 발행된 모든 주문 또는 H까지 납기가 도래하는 모든 주문. 두 집합은 다르므로 같은 평가에 섞지 않는다. 근거: https://informs-sim.org/wsc15papers/188.pdf .

$$
\tau_{\rm drain}=\inf\{t\ge H:\text{모든 }i\in\mathcal C
\text{가 완료 또는 명시된 계약 종료 상태}\}.
$$

비용 구간이 정책마다 달라질 수 있으므로 다음과 같은 구분을 권한다.

- 코호트 생애 지각비: 고정 주문 집합의 최종 \(C_i\)를 기록하여 전체 지각을 계산한다.
- 코호트 drain 운영비: 모든 작업이 끝날 때까지 필요한 증분 운행/정지/보유 비용. 이때 필수 보충 발주·하역·공정은 계속 허용한다. 불필요한 신규 독립 주문은 발행하지 않는다.
- 계속 운영 평가: 이후 외생 수요도 계속 발생시키고, 모든 팔의 H+K를 동일하게 고정한다.

drain에서는 새 외생 주문을 중지하므로 평상시 미래의 정체와 재고 가치를 완전히 재현하지는 않는다. 또한 영구 교착/차량 불능/원자재 고갈 때문에 \(\tau_{\rm drain}\)이 유한하지 않을 수 있다. 사전 시간 상한에서 미해결로 판정하고, 임의의 작은 비용을 부과해 성공으로 처리하지 않는다. 위 응용은 종료 사건 정의와 우측 검열에 관한 근거에 따른 설계다. https://informs-sim.org/wsc15papers/188.pdf ; https://itl.nist.gov/div898/handbook/apr/section1/apr131.htm .

H 이후 완료된 주문은 H의 OTIF를 소급 개선하지 않는다. H 이후 발생한 지각비와 tail OTIF/총완료량은 별도 열로 기록한다. H 직전까지 성과와 H 이후 성과의 목적 차이를 보존한다.

### 4.4 검열 데이터: 완료된 주문만 평균을 내지 않기

종료 시 미완료 상태의 \(C_i\)는 우측 검열값이다. \(\min(C_i,H)\)와 완료 여부 지시변수 \(\delta_i={\bf1}\{C_i\le H\}\)를 기록한다. NIST/SEMATECH e-Handbook의 고정 시점 우측 검열 설명: https://itl.nist.gov/div898/handbook/apr/section1/apr131.htm .

이때 H까지의 지각비는 위 식으로 정확히 관측 가능하지만, H 이후의 지각비는 별도 가정 없이는 관측할 수 없다. 완료된 작지만으로 전 생애 평균 지각을 계산하는 것은 전체 코호트의 지각과 동일하지 않다(집합이 다르므로 산술적으로 성립하지 않음). 정책별 주문 혼합, 자원 경합, 시점별 부하가 다르면 단순한 생존곡선 외삽으로 미래지각비를 보정하는 것에도 주의한다. 실제 OEM 지각기간 분포 및 독립 검열 가정의 검증 자료: not found.

## 5. 비용별 처리 계약 (TAKT 적용 명세)

다음 표는 사용자 제공 비용 정의, 위의 동적계획법 및 종료형 시뮬레이션 근거를 적용한 권고다. 근거: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; https://doi.org/10.1111/itor.12998 ; https://informs-sim.org/wsc15papers/188.pdf ; https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html .

| 비용/상태 | H까지 채점 | H 이후 정산/검증 | 금지 |
|---|---|---|---|
| 자재부족 라인 정지 | 실제 정지 구간의 단가 누적 | 같은 정책 또는 공통 정책 하에서 발생할 추가 정지 | 미래 정지시간을 이미 포함한 경우 다시 부과 |
| 지각 | 전체 활성 작지 발생액 | 새로 생길 지각 틱만 | 완료 시 총액 다시 부과 |
| 작업 미완료 | 작지 id 및 수량·연체시간 보고 | 완료까지 tail, 불이행 계약 | 무상 소멸 |
| 재공품 | 가용 자재와 별도 추적; 발생 비용 기록 | 잔여 공정·자재·처리비용 및 편익 | 완제품으로 중복 계상 |
| 노드 재고 | 실보유 시간×요율 | 가용성/미래 비용 또는 실제 처분가 | 임의의 일괄 양/음 잔존단가 |
| 운송 중 재고 | 위치·수량·보유비 범위 명시 | 실제 이후 도착·하역·운송비 | 출고·입고에 동시 가용 계상 |
| 차량 임금·감가·연료·통행료 | 발생/약정된 비용만 | 추가 운행, 약정 및 회수 | 종료 시 의무/운전시간 리셋 |
| OTIF | 고정 납기 코호트 | 별도 후속 지표 | 미완료 제외 또는 납기 변경으로 분모 조작 |

정지 비용과 지각 비용은 본 프로젝트에서 의도적으로 서로 다른 성과 손실을 평가한다면 둘 다 존치한다. 다만 실제 동일 생산손실을 금액으로 두 번 환산하는 구조인지 독립적으로 감사한다. 해당 비용 요율의 독립적 OEM 실측 검증: not found. 이 조사는 기존의 두 계정을 합치는 것을 권고하지 않는다.

비용 장부 버전 제안: legacy_close_only, accrued_to_H, accrued_plus_tail, accrued_plus_terminal_proxy. 각 결과의 cost scope와 stop condition을 함께 기록한다.

## 6. (c) 문헌의 수치 범위, 적용 조건 및 전이 한계

### 6.1 직접 관련 수치

| 문헌 및 조건 | 원문 수치 | 해석 및 전이 가능성 |
|---|---|---|
| Ben Ahmed 외 (2022), ITOR, §5/Table 2. 고정 수요의 결정론적 IRP, 30일 평가, 1일 단위 재계획 | 계획기간 1–8기간; 고객별 수요 10–100, 보유비 0.1–0.5(원문 모형 단위), Table 2의 TC: H=1에서 50,295, H=8에서 41,002 | 해당 예의 총비용 차이 약 -18.48% = (41,002−50,295)/50,295. 다른 H에서 단조 감소하지도 않는다. 계획기간과 평가기간 분리의 실증이지 TAKT 비용 절감률 또는 8일 정답이 아니다. https://onlinelibrary.wiley.com/doi/full/10.1111/itor.12998 |
| 같은 연구, §5.2 | 일부 짧은 계획기간/경로 제약 조합에서 실행 불가능 | 종료 효과가 재고 고갈과 미래 제약을 유발할 수 있다는 예. 동일 공장/트럭 법규 모델의 검증은 아님. https://doi.org/10.1111/itor.12998 |
| Charles 외 (2022), EJOR, 저자원고 §6.3 Tables 6–8, 품목 N=30, 계획기간 T=5,10,20 | T=5에서 최소 기말재고 제약 전/후 평균 lost sales 비율: Table 6 6.47%→0.77%; Table 7 4.81%→0.52%; Table 8 1.55%→0.31% | 원문이 보고한 비율(원문의 lost sales 집계). 용량/셋업이 있는 생산계획에서 종료재고 제약의 효과. TAKT의 OTIF 포인트 개선과 같지 않다. https://biopen.bi.no/bi-xmlui/bitstream/handle/11250/2976699/MinimumAndMaximumEndingInventories-Charles-DauzerePeres-KedadSidhoum-Mazhoud.pdf?isAllowed=y&sequence=4 |
| Charles 외 (2022), Table 2 및 본문 | 새 인스턴스의 평균 용량 이용률이 95% 초과, 대부분 약 98% 이상; 기존 인스턴스의 일부 분류에서 74.4% | 기말 및 초기 상태가 벤치마크 부하의 대표성에도 영향을 준다는 예. 해당 프로젝트의 트럭 이용률 수치로 전용 금지. https://doi.org/10.1016/j.ejor.2021.12.017 |
| OR-Library, weighted tardiness | 작업 40/50/100개, 각 125 인스턴스; 처리시간 정수 1–100, 가중치 정수 1–10, RDD·TF 각각 0.2/0.4/0.6/0.8/1.0 | 산술 및 알고리즘 검증 범위. 자동차 실제 지각 요율이나 운송시간 범위가 아님. https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html |
| Fisher 외 (2001), Management Science | 초록에서 장기 평균 수요와 동일한 수요 조건의 결과 및 수치 실험을 확인. 전체 수치표/개별 계수 범위: not found | 단순 로트 크기 모형의 결과를 BOM·다단계·확률적 차량 경합에 바로 적용할 수 없음. https://doi.org/10.1287/mnsc.47.5.679.10485 |

Charles 논문 표의 lost sales 분모에 관한 독립적인 원시 데이터와 재계산: not found. 위 비율은 저자 보고값으로만 인용했다. IRP 연구의 Table 2의 TC 감소율은 위 두 공개 수치에 대한 산술 계산이며 실차 실측이 아니다.

### 6.2 프로젝트에 직접 필요한 실측 파라미터의 발견 여부

| 요구된 값 | 공개 근거의 결과 | 권장 취득 방법 |
|---|---|---|
| 해당 OEM/공장별 지각비 단가(비용단위/개/틱) | not found | 계약/기존 원장의 요율 보존, 생산관리 및 회계 검증 |
| 부품별 종료 시 재고 가치 및 WIP 잔존율 | not found | 같은 종료 상태에서 재고/WIP만 바꾼 적법한 짝 실험, 후속비용으로 추정 |
| 자동차 물류 공통 warm-up 길이 | not found | 초기 상태를 독립 확보하거나 교대별 안정화 관측 |
| 자동차 물류 공통 cool-down 길이 | not found | 고정 코호트 잔여 완료시간 분포 및 장기 실행 민감도 |
| 단일 \(\Phi\) 가 모든 판에서 통용되는 가중치 | not found | 판별 검증, 미사용 판에서 일반화 시험 |
| 실제 6개 지역 공장들의 종단 상태 및 작지·트럭 연계 원시 로그 | not found | 프로젝트 내부 원장 및 운영 자료 |
| 표준 종료 정산으로 반드시 확보되는 비용 절감률 | not found | 동일 이벤트 경로 재채점 후 별도의 정책 실험 |
| 실제 공장 폐쇄 시 부품/설비 처분가율 | not found | 실제 계약과 처분/폐기 견적; IAS 2는 보편적 처분율을 제공하지 않음: https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/ |

### 6.3 내부 결과에 대한 해석(가설, 확정 아님)

프로젝트 브리프의 Leipzig 29대, 15시드 짝, 빈 복귀 제거 실험에는 OTIF +3.06%p [2.07, 4.11], 총비용 +3.27% [-2.31, 8.82]라는 잠정 결과가 있다. 기존 Leipzig 장부에서 정지/지각 비중도 각각 약 54%/32%로 보고되어 있다. 내부 00-PROJECT-BRIEF.md; 공개 URL: not found. 원시 작지별 비용 및 종료 상태를 확인하지 않았으므로 이 결과가 종료효과 때문이라고 단정할 수 없다. 총비용 신뢰구간이 0을 가로지른다는 관찰은 비용이 증가했다고 확정하기 어렵다는 것을 의미한다.

고정 경로의 차이에서 \(\Delta=J_{\rm candidate}-J_{\rm baseline}\)로 놓으면 초기 미납 정정이 없는 경우 다음을 정확히 확인할 수 있다.

$$
\Delta_{\rm accrued}
=\Delta_{\rm old}+A^{\rm open}_{\rm candidate}(H)
-A^{\rm open}_{\rm baseline}(H),
$$

$$
A^{\rm open}(H)=\sum_{i:C_i>H} w_i(H-d_i)^+.
$$

이 두 항을 원본 기준판과 후보판에서 뽑으면 누락분 때문에 비용 차이가 얼마나 바뀌었는지 확인할 수 있다. 방향은 데이터가 결정하며 반드시 후보에 유리해진다고 주장하지 않는다.

## 7. (d) 공개 데이터, 벤치마크, 구현 및 접근 조건

| 자원 | 사용 가능한 내용/목적 | 접근·재사용 조건 및 URL |
|---|---|---|
| OR-Library: weighted tardiness, J. E. Beasley | 375개 합성 인스턴스, 처리시간·가중치·납기. 단일기계 가중지각 산술 기준 | 공개 다운로드, 사이트의 MIT 조건 및 저작권 고지 보존. 데이터 설명 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; 법적 조건 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/legal.html |
| Archetti 계열 IRP 벤치마크 | 단일 차량·품목 인스턴스 및 다차량 솔루션, 재고/거리/배송 검증 | 연구자 페이지 다운로드 링크 제공. 데이터셋 별 명시적 상업적 재배포 라이선스: not found. https://www.leandro-coelho.com/instances/inventory-routing/ |
| Skålnes, J., Ben Ahmed, M., Hvattum, L. M., Stålhane, M. (2024), EJOR 313(3):992–1014 | 270개의 현실 유사 인스턴스, 고객 10–200, 최대 12기간, 비정상 수요를 포함하는 IRP | 출판사 초록 확인. 이번 조사에서 원시 데이터 직접 다운로드 주소/재배포 라이선스: not found. https://doi.org/10.1016/j.ejor.2023.08.010 ; https://www.sciencedirect.com/science/article/pii/S037722172300615X |
| Stockpyl, Lawrence V. Snyder (2023), INFORMS TutORials in Operations Research, pp.156–197, 공개 Python 패키지 | finite_horizon_dp, 종료 부족비/보유비, 상태 공간 절단 및 비용 행렬. 소형 순재고 DP와의 대조 | MIT. https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html ; https://pypi.org/project/stockpyl/ |
| SimPy, Ontje Lünsdorf & Stefan Scherfke 외 | 이벤트 기반 경계·종료 이벤트 재현. 공식 문서는 숫자로 지정한 until 시각의 사건은 실행되지 않는다는 의미를 명시 | MIT, 고지 유지. https://simpy.readthedocs.io/en/stable/topical_guides/environments.html ; https://simpy.readthedocs.io/en/stable/about/license.html ; https://gitlab.com/team-simpy/simpy |
| Charles 외 (2022) 저자 원고 | 로트 크기 제약과 종료재고, 실험표 | 기관 저장소 무료 열람; Elsevier 저자원고 정책 명시. 데이터/코드의 재배포 허가는 별도 확인(not found). https://biopen.bi.no/bi-xmlui/bitstream/handle/11250/2976699/MinimumAndMaximumEndingInventories-Charles-DauzerePeres-KedadSidhoum-Mazhoud.pdf?isAllowed=y&sequence=4 |

이 자원들은 전체 TAKT 모델을 대체하는 것이 아니다. OR-Library는 지각 함수만, Stockpyl은 단순 재고 가치만, IRP는 차량-재고 결합 구조만, SimPy는 종료 사건 의미만 독립적으로 확인하는 데 사용한다. 이번 조사에서 완전한 OEM 실차 운영 데이터 및 작지별 원가·종료상태 벤치마크: not found.

OR-Library의 추가 재현 정의: \(P=\sum_j p^{\rm proc}_j\), 납기 \(d_j\)는 정수 균등분포 \([P(1-TF-RDD/2),P(1-TF+RDD/2)]\)에서 생성한다. \(TF\)는 평균 지각 인자, \(RDD\)는 상대 납기 범위(무차원), \(p^{\rm proc}\)는 처리시간(프로젝트 지각요율 \(p_i\)와 다른 변수). 공식 설명: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html .

공개 데이터 최소 검증법(제안): 각 인스턴스에 동일한 결정적 순서(예: 입력 순서)를 고정한 다음 모든 작업이 완료된 시점의 가중 지각을 직접 합산한다. H를 전체 처리시간 P의 25%, 50%, 75%, 100%에 놓고, 구간 발생주의 합의 연결이 전체 지각비와 정확히 같은지 확인한다. 이 비율은 실험 설계값이지 문헌 추천 범위가 아니다.

## 8. (e) 재현 가능한 TAKT 검증 실험

### 8.1 사전등록할 가정 및 기준

다음은 실제 실험 수행 결과가 아니라 구현자가 그대로 실행할 수 있도록 제안한 판정 계약이다. 기준판: EU-LEIPZIG, 29대 차량, H=24,780틱. 후보 정책: 기존 강제 빈 복귀 제거/머무름 정책. 이미 내부 15짝 결과가 있으므로 그 데이터는 개발/재채점 전용으로 분류하며 독립 검증으로 다시 세지 않는다. 출처: 내부 00-PROJECT-BRIEF.md(공개 URL: not found).

- 개발용 새 시드 ID 10001–10030, 잠금 검증용 20001–20030, 판 외 검증용 Škoda 판과 30001–30030을 예시로 지정한다. 실제 사용 이력에서 중복이면 실행 전 새 범위를 고정한다. 30은 제안 초기 반복수이지 통계적 충분성의 보증이 아니다.
- 모든 팔의 외생 발행 목록, 원래 due, 수량, 시작 상태, 교대/법규 및 비용율을 고정한다. 정책의 조치로 난수 호출 횟수가 달라질 수 있으므로 입력 난수는 가능한 한 (seed, stochastic source, entity, occurrence)로 주소화하고 외생 사건을 공유한다.
- 원래 기준판 버전, 정책/설정 해시, seed, event log 해시, H 경계 우선순위, 비용율, 종료함수 버전, 후속 정책 \(\rho\)의 버전과 시간 상한을 등록한다.
- 정책이 미래의 실제 난수·후속 실행 결과를 조회하지 못하도록 한다.
- 실제 정책 승인 마진(비용 및 OTIF)은 기존 프로젝트 판정 계약을 재사용하고 본 연구에서 새 경제적 허용치를 임의 생성하지 않는다. 승인 마진의 수치: not found.

통계 근거: Nakayama (2002, WSC), 공통난수 및 시뮬레이션 출력분석, https://informs-sim.org/wsc02papers/004.pdf ; Law (2015, WSC), https://informs-sim.org/wsc15papers/188.pdf . 난수 주소화와 시드 분할은 재현성을 위한 프로젝트 설계 제안이다.

### 8.2 1단계: 물리 동작 변경 없이 기존 경로 재채점

현행 정책/후보 정책의 동일 이벤트 로그로 legacy와 accrued 비용을 나란히 계산한다. 이벤트 파일에 다음 필드를 보존한다: tick, event_type, order_id, original_release, original_due, quantity, remaining_quantity, completion_tick, rate, reason, node, item, batch_id, truck_id, ledger_component, amount, seed. 시작 상태와 종료 상태의 미완료 작지 및 재고/재공/적재 물량도 저장한다.

A0: legacy 원장. A1: 완료액+종료 누락분, 초기이월 정정. A2: 매 틱 발생 원장. 동일 경로에서 A1=A2여야 하며, 다른 비용·물리 상태·OTIF·실행 사건 순서 및 횟수는 바뀌면 안 된다. 운영 비용 부과 시각이 바뀌어 정책의 판단에 영향을 미친다면 처음에는 shadow ledger로 계측한다.

단위 시험 코드(독립적인 Python 3.9 예시; 프로젝트 엔진을 실행한 것이 아님):

~~~python
def pos(x):
    return max(x, 0)

def interval_late(d, c, q, p, a, b):
    # c=None: b까지 완료 관측 없음
    c = b if c is None else c
    assert a <= b and q >= 0 and p >= 0
    return q * p * (pos(min(c, b) - d) - pos(min(c, a) - d))

def by_tick(d, c, q, p, a, b):
    return q * p * sum(
        d <= t and (c is None or t < c)
        for t in range(a, b)
    )

assert interval_late(80, 90, 10, 2, 0, 100) == 200
assert interval_late(80, None, 10, 2, 0, 100) == 400
assert interval_late(80, 101, 10, 2, 0, 100) == 400
assert interval_late(80, 101, 10, 2, 100, 101) == 20
assert interval_late(100, 100, 10, 2, 0, 100) == 0
assert interval_late(100, 101, 10, 2, 0, 100) == 0
assert interval_late(100, 101, 10, 2, 100, 101) == 20
assert interval_late(-5, 3, 2, 1, 0, 10) == 6
assert interval_late(5, 4, 2, 1, 0, 10) == 0
assert interval_late(5, 5, 2, 1, 0, 10) == 0

for d in range(-5, 16):
    for c in [None, *range(0, 21)]:
        for h in range(0, 21):
            assert interval_late(d, c, 3, 2, 0, h) == by_tick(d, c, 3, 2, 0, h)
            a = h // 2
            assert interval_late(d, c, 3, 2, 0, a) + interval_late(d, c, 3, 2, a, h) == interval_late(d, c, 3, 2, 0, h)
~~~

이 코드는 표준 가중 지각에서 유도한 테스트 설계로, 비교 근거는 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html 이다. 실제 TypeScript 코드는 동일 의미로 이식한다. 정수 비용/요율 또는 고정소수점이면 정확 일치, 부동소수점이면 실행 전 수치오차 기준을 지정한다. 부분 완료 B 계약, 취소, 분할, 중복 id 등은 별도 테스트를 추가한다.

경계 회귀시험: 완료가 H−1, H, H+1인 경우, 납기가 H인 경우, 초기 미납, 미래 납기, 중복 완료, 분모 0, 취소가 각각 올바르게 처리되어야 한다. H 시각의 사건을 처리한 뒤 평가하는지 명시하고 기존 엔진 관행을 확인한다. SimPy의 숫자 until은 H 사건을 처리하지 않는 예로, 같은 H 숫자라도 종료 semantics가 다를 수 있다. https://simpy.readthedocs.io/en/stable/topical_guides/environments.html .

**무효화 기준 1:** 동일 로그에 대한 A1-A2 차이가 허용 수치오차를 넘거나, 미완료 누락분 항등식이 깨지거나, 정지·운송·재고·OTIF가 회계 변경 때문에 달라진다면 도입 보류. 초기 이월을 제외한 수학적 계약 자체의 실패는 허용하지 않는다.

### 8.3 2단계: 의도적으로 종료를 악용하는 반증 실험

아래 합성 팔은 연구 설계값이다. 어떤 실제 공장 수치도 아니다.

| 케이스 | 기준/정상 조치 | 악용/대안 조치 | 필요한 기대 결과 |
|---|---|---|---|
| 완료 미루기 | H 이전 지각 완료 | 동일 주문을 H+1 이후 완료 | A1은 H까지의 증가분을 계산; tail은 전체 비용 차이 구분 |
| 마지막 납기 | d=H에 맞추어 완료 | d=H, 종료 시 미완료 | 발생주의 지각비 동률 가능; OTIF 하락, tail 지각비 양수 |
| 자재 고갈 | 동일 초기 상태에서 필수 재고 보충 | 종료 직전에 보충 생략 | H 비용만 유리할 수 있으나 후속 수요에서 정지/배송비 차이를 측정 |
| WIP 착시 | 완료품/정상 공정 진행 | 동일 투입량을 미완료 상태로 적치 | WIP를 완제품으로 가산하지 않음, 잔여 완료 비용 및 편익 평가 |
| 트럭 경계 | 하역/휴식을 정상 수행 | H 전에 출발만 하고 이후 운송/휴식 의무 이월 | 트럭 비용·법규 상태가 이어지고 화물 중복 없음 |
| 취소/분할 | 원 주문 불변 | 종료 전에 임의 취소/분할 또는 납기 변경 | 코호트 분모·의무 보존, 불이행 별도 기록 |

테스트에서는 연기 이외의 실질적 비용 절감이 없도록 고정하거나, 차이가 있을 경우 모든 비용을 포함한 독립적 장기 oracle과 비교한다. 실제로 늦게 수행하는 것이 경제적으로 타당한 경우까지 무조건 금지하는 것이 목표는 아니다. 동일한 의무와 서비스 요구 아래 단순히 장부 밖으로 옮긴 비용을 이득으로 인정하지 않는 것이 목표다.

**무효화 기준 2:** 고정된 주문과 자원 조건에서 실질적으로 단순 연기만 하는 정책이, 미래 비용까지 포함한 독립 기준보다 유리한 것으로 계속 판정되면 종료 평가방법이 실패한 것으로 판정한다.

### 8.4 3단계: 후속 실행을 기준으로 종료 근사값 검증

개발판의 A/B 양팔에 대해 H 스냅샷을 저장하고, 고정 \(\rho\)로 같은 미래 외생 입력을 적용한다. \(\rho\)는 기존 기준 배차정책으로 시작하고 추가 실행도 같은 운전·휴식 제약과 도크 규칙을 유지한다.

후속 길이 후보(연구자가 정한 실험 격자):

| K (틱) | 실제 시간 | 역할 |
|---:|---:|---|
| 0 | 0 | 발생주의 장부 자체 |
| 2,880 | 1일 | 짧은 후속 효과 |
| 5,760 | 2일 | 후속 효과 민감도 |
| 11,520 | 4일 | 긴 후속 효과 |
| 23,040 | 8일 | 추가 길이 민감도 |
| 46,080 | 16일 | 계산 한도 내의 장기 기준 후보 |

1일=2,880틱은 사용자 입력 30초에 의한 단위 변환이다. 길이 격자는 문헌상의 권장 일수가 아닌 제안값. 실제 종료 상태 차이가 남으면 더 긴 실행이 필요할 수 있다. 각각 동일 시드·동일 시작 상태와 H를 사용하며 장기 기준이라고 하여 미래 정보를 H 이전 정책에 공개하지 않는다.

추가로 H 자체를 하루 또는 몇 교대씩 이동한 판, 동일 초기 상태에서 2H/4H까지 운영하는 판을 평가하여 끝자락에만 나타나는 순위 변경을 탐지한다. H를 변경하면 납기 코호트도 외생 주문 기준으로 재정의한다. 서로 다른 H의 총비용을 직접 비교하지 말고 동일 H 안에서의 짝 차이, 동일 기간당 비용 또는 고정 코호트의 성과로 비교한다.

종료 상태 근사는 실제 후속 시뮬레이션을 교사로 이용한다.

$$
e_j=\big(\widehat\Phi(S^B_{H,j})-\widehat\Phi(S^A_{H,j})\big)
-\big(\widehat F_K^\rho(S^B_{H,j})-\widehat F_K^\rho(S^A_{H,j})\big).
$$

$$
MAE_\Delta=\frac1m\sum_{j=1}^m |e_j|,
\qquad
bias_\Delta=\frac1m\sum_{j=1}^m e_j.
$$

\(j\): 시드 짝, \(m\): 짝 수. 모든 값은 비용단위. 절대 상태값의 오차뿐 아니라 정책 사이의 차이를 보존하는지 검사한다. 재고/WIP/차량 상태 특징량의 계수는 개발 시드에서만 추정하고, 이후 완전히 동결한다. 동일한 종료 시점의 baseline 상태 값을 빼는 것은 같은 시드의 비교에는 상수 제거 역할을 할 뿐, 누락비용 자체의 제거는 아니다.

운영비를 일부 구간만 재실행하는다면 경합·상류/하류 결합을 누락하지 않도록 전체 네트워크를 기본 참조로 사용한다. 단순 분리 근사는 전체 재실행과 대조한다. 이 제안은 Bertsekas의 종료 비용과 Ben Ahmed 외 장기 평가의 구조를 적용한 것이다. https://ocw.mit.edu/courses/6-231-dynamic-programming-and-stochastic-control-fall-2015/db48c4c688ca3da7867385939cbacf02_MIT6_231F15_lec01_short.pdf ; https://doi.org/10.1111/itor.12998 .

**무효화 기준 3:** 후속 길이를 늘려도 정책 차이가 안정화되지 않거나 잔여 미납/재고 부족 상태가 지속되면 해당 K를 충분한 미래 평가 길이라고 인정하지 않는다. 공통 후속 정책 및 각자 정책 지속 실행의 결과가 의미 있게 다르면 어떤 목적을 평가할지 다시 명시한다. 근사모형이 사전등록 경제 마진보다 큰 오차를 보이거나 장기 기준에서 명확하게 열등한 정책을 우월하다고 평가하면 근사모형을 반려하고 전체 tail 평가로 복귀한다. 경제 마진이 아직 없으면 승인 결론은 보류한다.

### 8.5 4단계: 독립 시드 및 판 외 검증

개발: Leipzig의 과거 15짝 및 새 개발 시드. 독립 검증: 기존 실험/학습에서 보지 않은 Leipzig 시드, 그리고 Škoda 판을 사전 선택한 판 외 검증으로 사용한다. 다른 지역 Mikawa, Asan, Spartanburg, Regensburg의 외부 검증은 후속 확장 대상이다. 이 순서는 연구자가 정한 선택이며 해당 판들이 실제 공장과 동일함을 보증하지 않는다.

각 시드에서 기준·후보 정책의 절대 비용 차이를 계산한다.

$$
D_j=J^B_j-J^A_j,\quad
\bar D=\frac1m\sum_{j=1}^m D_j,\quad
s_D^2=\frac1{m-1}\sum_{j=1}^m(D_j-\bar D)^2.
$$

짝 간 독립 및 짝 차이의 정규성 또는 충분한 근사 조건에서 양측 95% Student-t 신뢰구간:

$$
\bar D\pm t_{m-1,0.975}\frac{s_D}{\sqrt m}.
$$

비용 감소가 좋으므로 음의 차이가 후보에 유리하다. OTIF는 \(D_j^{\rm OTIF}=100(OTIF^B_j-OTIF^A_j)\)를 %p 단위로 분석한다. 외생 난수가 같은 짝에 대해 \({\rm Var}(D)={\rm Var}(B)+{\rm Var}(A)-2{\rm Cov}(A,B)\)이고, 양의 공분산이 있는 경우 공통난수로 차이의 분산을 줄일 수 있다. Nakayama (2002, WSC), https://informs-sim.org/wsc02papers/004.pdf ; Law (2015, WSC), https://informs-sim.org/wsc15papers/188.pdf . 같은 시드를 썼다는 것만으로 양의 공분산이나 난수 정렬을 보장하지 않으므로 입력 해시와 결과를 검사한다.

상대 비용을 사용할 경우 평균 짝 상대차 \(\frac1m\sum_j (J^B_j-J^A_j)/J^A_j\)와 평균 비용의 상대차 \((\bar J^B-\bar J^A)/\bar J^A\)를 서로 혼동하지 않는다. 기준 비용이 0인 짝에서는 상대비용이 정의되지 않으므로 절대차를 기본으로 사용한다. 30짝에서 정밀도가 부족하면 고정 추가 표본수 또는 별도 예비 표본수 결정 규칙을 등록하고, 유리할 때까지 반복한 결과를 고정 표본 신뢰구간으로 해석하지 않는다.

**무효화 기준 4:** 보류 시드·판에서 단순 연기 팔을 정확하게 걸러내지 못하거나, 장기 기준과의 순위 역전이 사전등록한 경제·통계 마진을 넘어가거나, 새 법규 위반/교착/미완료 누락이 생기면 해당 종료모형을 일반화하지 않는다. 비용 차이가 불확실한 결과는 개선 또는 악화로 확정하지 않는다.

### 8.6 결과 레코드와 최종 판정

| 기록 필드 | 의미 |
|---|---|
| board, seed, policy, initial_state_hash, external_events_hash | 짝 비교 식별 및 외생 입력 일치 확인 |
| H, K, warmup, cohort_rule, boundary_rule, terminal_policy_hash | 관측/후속 기간, 경계 정의 |
| legacy, accrued_late, open_late_adjustment, other_cost | 원래 장부 및 누락 차이 |
| cost_tail, residual_obligation, terminal_value, adjusted_total | 기간 이후 비용 분해 |
| due_count, ontime_count, overdue_open_qty, open_count, WIP, transit | 서비스 및 물리 잔여 상태 |
| terminal_proxy_error, paired_delta, CI, unresolved, legal_violations | 검증 및 기각 판단 |

판정 순서 제안: 먼저 회계 항등식 및 경계 시험 통과 → 같은 로그에 대한 비용 정정 → 악용 반례 차단 → 고정 미래 실행 기준에 대한 근사 검증 → 독립 시드/판에 대한 정책 순위 검증 → 기존 프로젝트의 비용/OTIF/법규/교착 판정 계약으로 최종 채택. 검증되지 않은 미래가치는 아직 참고 지표로만 사용한다.

## 9. 해석의 한계 및 의사결정 사항

1. 현재 수학적 오류 수정은 프로젝트 정의를 기준으로 증명했다. 실제 코드가 설명과 동일한지, 어느 시각에 비용 이벤트가 발생하는지, 초기 미납이 있는지, 작지 취소 경로가 있는지는 소스코드 및 원시 로그를 이번 요청에서 열람하지 않았으므로 not found.
2. 문헌의 종료재고/IRP 사례는 일반적 근거이지만 해당 자동차 공장과 동일한 제약, 단가, 단일 자재 배치 규칙을 검증한 것은 아니다. 특히 일률적인 salvage율이나 단일 terminal multiplier는 찾지 못했다.
3. 본 연구에서 선택한 H 경계 포함, \(\gamma=1\), 공통 후속 정책, K 후보, 시드 범위, hold-out 판은 프로젝트 오너가 아직 승인하지 않은 설계 제안이다.
4. 본 조사는 공개 원문 및 권위 자료에 기반하지만, 일부 출판사는 초록만 접근 가능했고 Law/Nakayama/Charles PDF 화면 캡처는 실패했다(열린 텍스트 추출 본문은 확인). 제시된 식 중 프로젝트 특화 식과 검증 실험은 본 연구의 도출 및 제안이며 출판 논문에서 검증된 TAKT 결과로 표시하지 않았다.
5. 공개 벤치마크는 접근 조건을 명시했지만 전체 다운로드·실행·원본 수치 재현은 수행하지 않았다. 실제 시뮬레이션 실행 결과는 not found.
6. 이 보고서의 반증 시험을 수행하기 전에 정책 승인을 확정해서는 안 된다. 특히 지각 누락 수정으로 빈 복귀 제거의 총비용이 반드시 줄어들 것이라는 주장에는 근거가 없다.

## 10. 최종 권고 → 근거 URL

| 우리 사례의 권고 | 근거 |
|---|---|
| Q113-1. 기존 가중 지각 계약을 유지하면서 완료 여부와 무관하게 H까지 발생액을 계산; 초기 이월 차감 | Beasley, OR-Library 가중 지각 정의, https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html |
| Q113-2. 고정 납기 코호트 OTIF, 미완료 및 우측 검열 별도 보고 | NIST/SEMATECH, https://itl.nist.gov/div898/handbook/apr/section1/apr131.htm ; Law (2015), https://informs-sim.org/wsc15papers/188.pdf |
| Q113-3. 8.6일 기본 평가와 추가 운영 비용을 분리하고 공통 후속 정책으로 상태가치 비교 | Bertsekas (2012), https://ocw.mit.edu/courses/6-231-dynamic-programming-and-stochastic-control-fall-2015/db48c4c688ca3da7867385939cbacf02_MIT6_231F15_lec01_short.pdf ; Ben Ahmed 외 (2022), https://doi.org/10.1111/itor.12998 |
| Q113-4. 기말재고·WIP·운송 중 재고를 소멸시키지 않고 미래 필요량과 가용시점을 평가 | Fisher 외 (2001), https://doi.org/10.1287/mnsc.47.5.679.10485 ; Charles 외 (2022), https://doi.org/10.1016/j.ejor.2021.12.017 |
| Q113-5. 비용 근사함수는 후속 실행으로 보정하고 부품별 단가/공통 잔존율을 임의 지정하지 않음 | Stockpyl 문서, https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html ; Bertsekas 강의, https://ocw.mit.edu/courses/6-231-dynamic-programming-and-stochastic-control-fall-2015/db48c4c688ca3da7867385939cbacf02_MIT6_231F15_lec01_short.pdf |
| Q113-6. 실제 폐쇄에서만 처분가치 적용, 운영비와 재무회계 구별 | IAS 2, https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/ ; Fisher 외 (2001), https://doi.org/10.1287/mnsc.47.5.679.10485 |
| Q113-7. 초기 스냅샷/예열 및 코호트 drain/계속 운영 쿨다운을 목적별로 구분 | Law (2015), https://informs-sim.org/wsc15papers/188.pdf ; Grassmann (2008), https://www.cambridge.org/core/journals/probability-in-the-engineering-and-informational-sciences/article/abs/warmup-periods-in-simulation-can-be-detrimental/395C5FB4DFCF5ACE1124EBEEA4BF8C70 |
| Q113-8. 종료 이벤트 경계의 off-by-one 및 계속 실행 중 이중 정산 검증 | SimPy 공식 종료 규약, https://simpy.readthedocs.io/en/stable/topical_guides/environments.html ; OR-Library, https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html |
| Q113-9. 동일 시드 짝, 독립 반복, 잠금 검증, 장기 기준 반증 시험 | Nakayama (2002), https://informs-sim.org/wsc02papers/004.pdf ; Law (2015), https://informs-sim.org/wsc15papers/188.pdf ; Ben Ahmed 외 (2022), https://doi.org/10.1111/itor.12998 |
